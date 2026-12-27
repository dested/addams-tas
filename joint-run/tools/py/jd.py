"""Python face of the judge (libjudge.so) and of BizHawk movies."""
import ctypes, numpy as np, zipfile, os
ROM = '/w/lab/new/addams-snes.sfc'
J = ctypes.CDLL(os.environ.get('JUDGE', '/tmp/s/j/obj/libjudge.so'))
for f in ('j_wram', 'j_vram', 'j_apuram'): getattr(J, f).restype = ctypes.POINTER(ctypes.c_uint8)
J.j_shot.restype = ctypes.POINTER(ctypes.c_uint32); J.j_pc.restype = ctypes.c_uint32; J.j_reg.restype = ctypes.c_uint32; J.j_audio.restype = ctypes.POINTER(ctypes.c_int16)
def init(): assert J.j_init(ROM.encode())
COLS = 'UDLRsSYBXAlr'
def parse_log(txt):
    out = []
    for l in txt.splitlines():
        if not l.startswith('|'): continue
        p = l.split('|'); assert p[1] == '..', l
        out.append(sum(1 << i for i, c in enumerate(p[2]) if c != '.'))
    return out
def load(path):
    if path.endswith('.bk2'): return parse_log(zipfile.ZipFile(path).read('Input Log.txt').decode('utf-8-sig'))
    return parse_log(open(path, encoding='utf-8-sig').read())
def name(m): return ''.join(c for i, c in enumerate(COLS) if m >> i & 1) or '.'
def mask(s): return sum(1 << COLS.index(c) for c in s if c != '.')
def wram(): return np.ctypeslib.as_array(J.j_wram(), (0x20000,))
def picture():
    w, h = ctypes.c_int(), ctypes.c_int(); p = J.j_shot(ctypes.byref(w), ctypes.byref(h)); a = np.ctypeslib.as_array(p, (h.value * w.value,)).reshape(h.value, w.value).copy()
    return np.stack([a >> 16 & 255, a >> 8 & 255, a & 255], -1).astype(np.uint8)
def png(path, a):
    from PIL import Image; Image.fromarray(a).save(path)
