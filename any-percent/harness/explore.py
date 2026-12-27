"""Breadth-first exploration by place: which places can he reach, how soon, and which of them are doors? States are thinned by a key that is pixel-fine
next to rock, inside it and outside the map, and coarse elsewhere."""
import sys, time; from sbeam import *
class Explorer:
    def __init__(self, cap=6000, nact=14, procs=7): self.bm = Beam(cap, nact, procs); self.cap = cap
    def run(self, full, acts, target=None, maxf=300, k=2, seed=0, tmax=60, prune=None, quiet=False, prefer=None, goals=1, starts=None, watch=None):
        bm = self.bm; bm.base(full); F.f_load(full); r0 = int(fram[0x8a]) << 4 | int(fram[0x8b]); H = 16 * (int(fram[0x99]) + 14); hist = [()]
        if starts: hist = [h for _, h in starts]; [ctypes.memmove(bm.P + i * STRIDE, b, CS) for i, (b, _) in enumerate(starts)]
        else: ctypes.memmove(bm.P, csave(), CS)
        n = len(hist); na = len(acts); back = []; seen = set(); coarse = {}; rng = np.random.default_rng(seed); t0 = time.time(); fr0 = bm.frames; out = []; exits = {}; self.marks = []; self.hotf={}; first = {}
        def path(c):
            p = [c % na]; q = c // na
            for bp, ba in reversed(back): p.append(int(ba[q])); q = int(bp[q])
            return hist[q] + tuple(acts[a] for a in reversed(p) for _ in range(k))
        self.path = path
        for step in range(maxf // k):
            f = bm.expand(n, acts, k); rm = f[:, 8] << 4 | f[:, 9]; ok = f[:, 27] == 0; door = ok & ((f[:, 10] != 0) | (rm != r0)); T = (step + 1) * k
            for c in np.nonzero(door)[0]:
                key = (int(rm[c]), int(f[c, 10]))
                if exits.setdefault(key, 0) < 6: exits[key] += 1; out.append((T, key, path(int(c)), f[c].copy())); quiet or exits[key] > 1 or print(f'  exit to {key[0]:x} type {key[1]} after {T} frames at x {f[c,0]} y {f[c,1]}  ({time.time()-t0:.0f}s, {len(coarse)} places)', flush=True)
            if target is not None and exits.get(target, 0) >= goals: break
            if watch is not None:
                w = watch(f) & ok & ~door
                for c in np.nonzero(w)[0][:12]:
                    if len(self.marks) < 3000: self.marks.append((T, path(int(c)), f[c].copy()))
            good = ok & ~door & (f[:, 4] != 15) & (f[:, 21] == 0)
            if prune is not None: good &= ~prune(f)
            idx = np.nonzero(good)[0]; g = f[idx].astype(np.int64); solid = g[:, 28] == 2; oob = (g[:, 1] < -16) | (g[:, 1] > H); fine = solid | oob | (g[:, 30] != 0)
            xq = np.where(fine, g[:, 0], g[:, 0] >> 3 << 3); yq = np.where(fine|((((g[:,15]+16)&255)<32)), g[:, 1], g[:, 1] >> 3 << 3)
            key = ((xq & 0xffff) << 40) | ((yq & 0xffff) << 24) | ((g[:, 2] & 0xff) << 16) | (((g[:, 3] + 16) >> 1 & 31) << 8) | ((g[:, 4] & 15) << 4) | (g[:, 18] != 0) << 3 | (g[:, 7] != 0) << 2 | (g[:, 13] != 0) << 1 | ((g[:, 31] & 31) >> 1) << 56
            hot=((g[:,15]+16)&255)<32; key ^= np.where(hot,((g[:,15]+16)&31)*0x9E3779B97F4A7+1,0)
            _, u = np.unique(key, return_index=True); new = u[[int(q) not in seen for q in key[u]]] if len(u) else u; idx, key, g, solid, oob = idx[new], key[new], g[new], solid[new], oob[new]
            if not len(idx): quiet or print('  nothing new at', T); break
            cc = ((g[:, 0] >> 4) & 0xfff) << 12 | ((g[:, 1] >> 4) & 0xfff)
            if len(idx) > self.cap:
                cnt = np.array([coarse.get(int(q), 0) for q in cc]); pr = np.minimum(cnt, 60) * 0.25 + rng.random(len(idx)) * 8 - 12 * solid - 25 * oob - 0.8 * np.abs(g[:, 2])
                if prefer is not None: pr = pr - prefer(g)
                o = np.argsort(pr, kind='stable')[:self.cap]; idx, key, cc, g = idx[o], key[o], cc[o], g[o]
            seen.update(key.tolist()); hh=(((g[:,15]+16)&255)<32)&(g[:,28]!=2)
            for j in np.nonzero(hh)[0]:
                q=int(cc[j]); 
                if q not in self.hotf: self.hotf[q]=(T,path(int(idx[j])),g[j].copy())
            for q in cc.tolist():
                if q not in coarse: first[q] = T
                coarse[q] = coarse.get(q, 0) + 1
            bm.commit([(i, int(c) // na, acts[int(c) % na]) for i, c in enumerate(idx)], k); back.append((idx // na, idx % na)); n = len(idx)
            if time.time() - t0 > tmax: quiet or print('  out of time at', T); break
        self.first = first; self.coarse = coarse; self.T = T; quiet or print(f'  {len(coarse)} places in {T} frames, {time.time()-t0:.0f}s, {(bm.frames-fr0)/(time.time()-t0):.0f} fps', flush=True); return out
