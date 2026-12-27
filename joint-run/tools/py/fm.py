"""fm.py <mv> <frame>: the room's map with rock only, plus the longest rows of unbroken rock"""
from legs import *
mv,fr=sys.argv[1],int(sys.argv[2]); s=snap(mv,[fr])[fr]; F.f_load(s); w=int(fram[0x93]); h=int(fram[0x99])+14; f=feat(); T=fram[0x400:0x500]
M=np.array([[int(T[int(fram[0x3000+r*w+c])]) for c in range(w)] for r in range(h+2)])
print(f'room {fram[0x8a]:x}.{fram[0x8b]:x} w {w} h {h} at {f[0]},{f[1]} cam {f[24]}')
for r in range(h+2): print(f'{r:3d} '+''.join('#' if v==2 else '-' if v==1 else '/' if v>=0x80 else '.' if v==0 else '^' if v in (3,4) else '?' for v in M[r]))
sys.stdout.flush(); os._exit(0)
