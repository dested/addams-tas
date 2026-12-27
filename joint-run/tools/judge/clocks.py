#!/usr/bin/env python3
"""clocks.py <movie.bk2> [rom.sfc]: plays the movie from power-on in the judge (bsnes v087 as in BizHawk 2.2.1) and prints both clocks.
(a) power-on to the last button press, (b) power-on to the first frame of the ending (the program's room-result byte $012D becomes 5; read at $8656 to start the ending).
Needs only Python 3 and a C++ compiler; the first call builds the judge into /tmp/snes-judge."""
import ctypes, hashlib, os, subprocess, sys, zipfile
H = os.path.dirname(os.path.abspath(__file__)); O = os.environ.get('JUDGE_DIR', '/tmp/snes-judge'); LIB = O + '/libjudge.so'
FPS = 21477272.7272727 / 357366                      # NTSC SNES, 60.0988 (the site's figure)
def movie(path):
    out = []
    for l in zipfile.ZipFile(path).read('Input Log.txt').decode('utf-8-sig').splitlines():
        if l.startswith('|'):
            p = l.split('|'); assert p[1] == '..' and not p[3].strip('.'), 'reset, power or pad 2 used: ' + l
            out.append(sum(1 << i for i, c in enumerate(p[2]) if c != '.'))
    return out
def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    rom = sys.argv[2] if len(sys.argv) > 2 else '/w/lab/new/addams-snes.sfc'
    sha = hashlib.sha1(open(rom, 'rb').read()).hexdigest().upper(); assert sha.startswith('3F686398'), 'other ROM: ' + sha
    if not os.path.exists(LIB): subprocess.run(['bash', H + '/build.sh', O], check=True, stdout=subprocess.DEVNULL)
    J = ctypes.CDLL(LIB); J.j_wram.restype = ctypes.POINTER(ctypes.c_uint8); assert J.j_init(rom.encode())
    m = movie(sys.argv[1]); w = J.j_wram(); last = max(i for i, a in enumerate(m) if a) + 1; end = None; n = 0; lag = 0
    while end is None and n < last + 4000:
        J.j_frame(m[n] if n < len(m) else 0); n += 1; lag += J.j_lag() != 0
        if n > 1000 and w[0x12d] == 5: end = n
    t = lambda f: f'{int(f / FPS // 60)}:{f / FPS % 60:05.2f}'
    print(f'{os.path.basename(sys.argv[1])}: {len(m)} frames in the file, {lag} lag frames')
    print(f'(a) last button press  {last:6d}  {t(last)}'); print(f'(b) ending begins      {end:6d}  {t(end)}' if end else '(b) the ending is NOT reached')
    sys.stdout.flush(); os._exit(0 if end else 1)
main()
