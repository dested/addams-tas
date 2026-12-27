"""Beam search over real states of the fast engine. Workers are forked; compact states live in shared memory, the full machine state of the start is loaded once per search."""
import mmap, os, time, ctypes, sys
import multiprocessing as mp
import numpy as np
from fa import *
NF = 36; CS = F.c_size(); STRIDE = (CS + 63) & ~63
N = {n: i for i, n in enumerate('x y v vy st jc sk face area room door cap hearts inv sx sy k0 k1 ice skd plat died end cx cy slope lag dead e0 e1 e2 e3'.split())}
def _addr(m): return ctypes.addressof(ctypes.c_char.from_buffer(m))
def csave(): b = ctypes.create_string_buffer(CS); F.c_save(b); return b
def cload(b): F.c_load(b)
def feat(): f = np.zeros(NF, np.int32); F.c_feat(f.ctypes.data_as(ctypes.c_void_p)); return f
class Beam:
    def __init__(self, width=1000, nact=16, procs=6, extra=(0, 0, 0, 0)):
        self.width, self.nact, self.procs = width, nact, procs; cap = width * nact
        self.pm = mmap.mmap(-1, width * STRIDE); self.cm = mmap.mmap(-1, width * STRIDE); self.fm = mmap.mmap(-1, cap * NF * 4); self.full = mmap.mmap(-1, SZ)
        self.P, self.C, self.FA, self.B = map(_addr, (self.pm, self.cm, self.fm, self.full)); self.feat = np.frombuffer(self.fm, np.int32).reshape(cap, NF)
        self.ex = (ctypes.c_int * 4)(*extra); F.c_extra(self.ex); self.pipes = []; self.ps = []; ctx = mp.get_context('fork')
        for w in range(procs):
            a, b = ctx.Pipe(); p = ctx.Process(target=self._work, args=(b,), daemon=True); p.start(); self.pipes.append(a); self.ps.append(p)
        self.frames = 0
    def _work(self, pipe):
        ctypes.CDLL(None).prctl(1, 9); vp = ctypes.c_void_p; st = ctypes.c_uint64(STRIDE)
        while True:
            m = pipe.recv()
            if m is None: os._exit(0)
            if m[0] == 'b': F.f_load(vp(self.B)); pipe.send(1); continue
            if m[0] == 'c': _, src, dst, arr, k = m; F.c_commit(vp(src), vp(dst), st, arr.ctypes.data_as(vp), len(arr), k); pipe.send(1); continue
            _, lst, acts, k, src = m; ac = (ctypes.c_uint16 * len(acts))(*acts)
            for i in lst: F.c_expand(vp(src + i * STRIDE), ac, len(acts), k, vp(self.FA + i * len(acts) * NF * 4))
            pipe.send(1)
    def close(self):
        for p in self.pipes: p.send(None)
        for p in self.ps: p.join()
    def base(self, full):
        ctypes.memmove(self.B, full, SZ)
        for p in self.pipes: p.send(('b',))
        for p in self.pipes: p.recv()
        F.f_load(full)
    def states(self, m=None):
        """the beam as it stands after a run without a goal: [(compact state, inputs)], best first"""
        return [(ctypes.string_at(self.P + i * STRIDE, CS), self.paths(i)) for i in range(min(self.n, m or self.n))]
    def expand(self, n, acts, k):
        ch = max(1, n // (self.procs * 4)); q = [list(range(w, n, self.procs)) for w in range(self.procs)]
        for w in range(self.procs): self.pipes[w].send(('e', q[w], list(acts), k, self.P))
        for p in self.pipes: p.recv()
        self.frames += n * len(acts) * k; return self.feat[:n * len(acts)]
    def commit(self, lst, k):
        a = np.array(lst, np.int32).reshape(-1, 3); used = []
        for w in range(self.procs):
            part = a[w::self.procs]
            if len(part): self.pipes[w].send(('c', self.P, self.C, np.ascontiguousarray(part), k)); used.append(w)
        for w in used: self.pipes[w].recv()
        self.P, self.C = self.C, self.P; self.frames += len(a) * k
    def run(self, full, acts, score, goal, maxsteps=300, k=1, width=None, prune=None, bucket=None, starts=None, collect=0, linger=5, verbose=0, check=None, seen_every=6, tmax=None, inject=None):
        """starts: list of (compact state, inputs) or None (= the full state). Returns [(inputs, features)] of goals, best first, or []"""
        width = width or self.width; self.base(full); starts = starts or [(csave(), ())]
        for i, (b, _) in enumerate(starts): ctypes.memmove(self.P + i * STRIDE, b, CS)
        hist = [tuple(h) for _, h in starts]; n = len(starts); na = len(acts); back = []; found = []; left = None; seen = set(); t0 = time.time(); ks = set(); self.last = None; ri = 0 if inject is not None else None
        def path(c):
            p = [(c // na, c % na)]; q = c // na
            for bp, ba in reversed(back): p.append((int(bp[q]), int(ba[q]))); q = int(bp[q])
            return hist[p[-1][0]] + tuple(acts[a] for _, a in reversed(p) for _ in range(k))
        def paths(i):
            p=[]; q=i
            for bp, ba in reversed(back): p.append(int(ba[q])); q = int(bp[q])
            return hist[q] + tuple(acts[a] for a in reversed(p) for _ in range(k))
        self.paths = paths; self.n = n
        for step in range(maxsteps):
            if tmax and time.time() - t0 > tmax: break
            if (seen_every and step % seen_every == 0) or step == 0: F.c_seen_clear()
            f = self.expand(n, acts, k); self.t = (step + 1) * k + len(hist[0])
            if check and not check(step, f): break
            g = goal(f) & (f[:, 27] == 0)
            if g.any():
                idx = np.nonzero(g)[0]; sc = score(f)[idx]
                for j in np.argsort(-sc, kind='stable'):
                    c = int(idx[j]); key = (int(f[c, 16]), int(f[c, 17]))
                    if key in ks: continue
                    ks.add(key); found.append((path(c), f[c].copy()))
                    if not collect or len(found) >= collect: break
                if not collect or len(found) >= collect: return found
                if left is None: left = linger
            if left is not None:
                left -= 1
                if left <= 0: return found
            s = score(f).astype(np.float64); s[g] = -1e18; s[f[:, 27] != 0] = -1e18
            if prune is not None: s[prune(f)] = -1e18
            if ri is not None and step < len(inject):
                ci = ri * na + acts.index(inject[step])
                if g[ci] or f[ci, 27]: ri = None
                else: s[ci] = 1e17
            else: ri = None
            order = np.argsort(-s, kind='stable').astype(np.int64); kk = f[:, 16].astype(np.uint32).astype(np.uint64) << np.uint64(32) | f[:, 17].astype(np.uint32).astype(np.uint64); bb = np.ascontiguousarray(bucket(f)).astype(np.int64) if bucket else None
            kp = np.zeros(width, np.int32); vp = ctypes.c_void_p; m = F.c_select(order.ctypes.data_as(vp), s.ctypes.data_as(vp), kk.ctypes.data_as(vp), bb.ctypes.data_as(vp) if bb is not None else None, len(order), width, bucket.cap if bucket else 0, kp.ctypes.data_as(vp)); keep = kp[:m].tolist()
            if ri is not None: ri = 0 if keep and keep[0] == ci else None
            if not keep:
                if verbose: print('beam died at step', step)
                break
            self.last = (f[keep[0]].copy(), path(keep[0])); fk = f[keep].copy(); self.front = fk
            ka = kp[:m].copy(); self.commit(np.stack([np.arange(m), ka // na, np.array(acts)[ka % na]], 1), k); back.append((ka // na, ka % na)); n = len(keep); self.n = n
            if verbose and step % verbose == 0: b = fk[0]; print(f'  step {step} n {n} best {s[keep[0]]:.0f} x {b[0]} y {b[1]} v {b[2]},{b[3]} st {b[4]} {self.frames/(time.time()-t0):.0f} fps', flush=True)
        return found
