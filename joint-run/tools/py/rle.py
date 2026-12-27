"""rle.py <mv> <from> <to>: inputs run-length, with positions at changes"""
from legs import *; from ref import load
mv,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); q=load(mv)[a:b]; F.f_load(snap(mv,[a])[a]); F.f_dead(); o=[]; i=0
while i<len(q):
    j=i
    while j<len(q) and q[j]==q[i]: F.f_frame(q[j]); j+=1
    g=feat(); o.append(f'{name(q[i])}*{j-i}->{j}({g[0]},{g[1]} v{g[2]},{g[3]} {g[4]}{"#" if g[28]==2 else ""})'); i=j
print(' '.join(o)); sys.stdout.flush(); os._exit(0)
