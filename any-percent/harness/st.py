"""States of the judge at chosen frames of a movie, as start states for the fast engine -> cached files. Starts from the deepest stored judge state (build.py's cache) that belongs to the same inputs."""
import sys, os, subprocess, pickle, hashlib, zlib
import numpy as np
CD = '/tmp/s/ab/cache/'
def snap(movie, frames):
    """returns {frame: full fast state}; runs the judge in its own process"""
    need = [f for f in frames if not os.path.exists(p(movie, f))]
    if need: subprocess.run(['setarch', '-R', sys.executable, '/tmp/s/st.py', movie] + [str(f) for f in need], check=True, timeout=300)
    import ctypes; from fa import SZ
    return {f: ctypes.create_string_buffer(open(p(movie, f), 'rb').read(), SZ) for f in frames}
def p(m, f): return f"/tmp/s/snap/{os.path.basename(m)}.{hashlib.md5(open(m,'rb').read()).hexdigest()[:10]}.{f}"
if __name__ == '__main__':
    os.environ['NOASLR'] = '1'; from jsnap import *; import jd; from fa import *; os.makedirs('/tmp/s/snap', exist_ok=True); m = load(sys.argv[1]); jinit(); i = 0; W = sorted(int(x) for x in sys.argv[2:])
    C = sorted(((int(f.split('.')[0]), f) for f in os.listdir(CD) if f.endswith('.z')), reverse=True) if os.path.isdir(CD) else []; H = {}; h = hashlib.md5(); n = 0
    for k in sorted({c[0] for c in C if c[0] <= W[-1] and c[0] <= len(m)}): h.update(b''.join(int(x).to_bytes(2, 'little') for x in m[n:k])); n = k; H[k] = h.hexdigest()[:16]
    for f in W:
        for k, c in C:
            if i < k <= f and c.split('.')[1] == H.get(k): jload(ctypes.create_string_buffer(zlib.decompress(open(CD + c, 'rb').read()))); i = k; break
        while i < f: jd.J.j_frame(m[i] if i < len(m) else 0); i += 1
        assert import_judge(), f'not waiting at {f}'
        b = fsave(); q = p(sys.argv[1], f); open(q + '.t', 'wb').write(b.raw[:SZ]); os.replace(q + '.t', q)
    sys.stdout.flush(); os._exit(0)
