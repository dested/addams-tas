"""Search guided by a reference run of the same room."""
from sbeam import *
class Ref:
    def __init__(self, full, inputs):
        F.f_load(full); F.f_dead(); self.inp = list(inputs); r = []; self.keys = {}
        for i, b in enumerate(inputs):
            F.f_frame(b); f = feat(); r.append((f[0], f[1], f[2], f[3], int(f[7] != 0), int(f[28] == 2), f[4], 0)); self.keys[(int(f[16]), int(f[17]))] = i
        self.r = np.ascontiguousarray(np.array(r, np.int32)); self.T = len(r)
    def left(self, f, t=None, back=25, ahead=45, vx=0.25, vy=0.25, wv=1.5, wf=1.0):
        lo, hi = (0, self.T) if t is None else (min(max(0, t - back), self.T - 5), min(self.T, t + ahead))
        f = np.ascontiguousarray(f); o = np.zeros(len(f), np.float32); a = np.zeros(len(f), np.int32); r = np.ascontiguousarray(self.r[lo:hi])
        F.c_ref(r.ctypes.data_as(ctypes.c_void_p), len(r), f.ctypes.data_as(ctypes.c_void_p), len(f), ctypes.c_float(vx), ctypes.c_float(vy), ctypes.c_float(wv), ctypes.c_float(wf), o.ctypes.data_as(ctypes.c_void_p), a.ctypes.data_as(ctypes.c_void_p)); return o + (self.T - hi)
def lost(f):
    """frames he still loses to acceleration at the current speed and counter (the later counters taken as full)"""
    cap = f[:, 11].astype(float); v = np.abs(f[:, 2]).astype(float); c = f[:, 31].astype(float); full = np.array([0.0, 8, 16, 24, 32, 0, 0, 0, 0]); out = np.zeros(len(f))
    for u in range(4): out += np.where((v <= u) & (u < cap), np.where(v == u, c, full[u]) * (1 - u / cap), 0)
    return out

def lost2(f, cap=None):
    """frames still lost to acceleration, with the counters he really has (each speed's counter keeps what is already paid)"""
    cap = f[:, 11].astype(float) if cap is None else float(cap); v = np.abs(f[:, 2]).astype(float); out = np.where(v < 1, 1.0, 0.0)
    for u in (1, 2, 3): out += np.where((v <= u) & (u < cap), f[:, 31 + u] * (1 - u / cap), 0)
    return out

def follow(R, front, t):
    """how the best of the beam stands against the reference at the same time (diagnosis)"""
    b = front[0]; q = R.r[min(t, R.T) - 1]; return f'{t}: ({b[0]},{b[1]} v{b[2]} st{b[4]}) ref ({q[0]},{q[1]} v{q[2]} st{q[6]})'
