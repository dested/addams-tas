"""tr2.py <mv> <control> <from> <to> <step>: his path in a room, compact (fast engine from the judge's entry)"""
from legs import *; from ref import load; from st import snap
mv,c,a,b,k=sys.argv[1],*map(int,sys.argv[2:6]); M=load(mv); F.f_load(snap(mv,[c])[c]); F.f_dead(); o=[]; pg=None; RA,RB=int(fram[0x8a]),int(fram[0x8b]); dl=0
for i in range(b):
    F.f_frame(M[c+i] if c+i<len(M) else 0); g=feat(); sy=int(fram[0x70])|int(fram[0x71])<<8; sy-=65536*(sy>32767); cy=int(fram[0x9d])|int(fram[0x9e])<<8; cx=int(fram[0x9b])|int(fram[0x9c])<<8; j=pg is not None and (abs(int(g[0])-pg[0])>20 or abs(int(g[1])-pg[1])>20)
    if i+1>=a and ((i+1-a)%k==0 or j or int(fram[0x89])!=dl): o.append(f'{i+1}{name(M[c+i])}({g[0]},{g[1]} s{sy} c{cx},{cy} v{g[2]},{g[3]} t{g[4]}{"#" if g[28]==2 else ""}{"!" if j else ""}{" DOOR%d %x.%x"%(fram[0x89],fram[0x8a],fram[0x8b]) if fram[0x89] else ""})')
    dl=int(fram[0x89]); pg=(int(g[0]),int(g[1]))
    if fram[0x8a]!=RA or fram[0x8b]!=RB: break
print(' '.join(o)); sys.stdout.flush(); os._exit(0)
