"""omap.py <mv> <frame> <r0> <r1>: map as the program sees it past the right wall (column w+c = column c one row lower)"""
from legs import *; from st import snap
mv,fr,r0,r1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); F.f_load(snap(mv,[fr])[fr]); w=int(fram[0x93]); T=fram[0x400:0x500]; print('w',w,'h',int(fram[0x99])+14)
ch=lambda v:'#' if v==2 else '-' if v==1 else '/' if v>=0x80 else '.' if v==0 else '^' if v in(3,4) else 'D' if 0x18<=v<0x20 else 'Q' if 0x20<=v<0x24 else 'T' if 0x24<=v<0x28 else '|' if 0x10<=v<0x18 else '?'
for r in range(r0,r1): print(f'{r:3d} {r*16:4d} '+''.join((lambda q:'D' if 0x18<=q<0x20 else 'Q' if 0x20<=q<0x24 else 'T' if 0x24<=q<0x28 else ch(int(T[q])))(int(fram[0x3000+r*w+c])) for c in range(w+14)))
sys.stdout.flush(); os._exit(0)
