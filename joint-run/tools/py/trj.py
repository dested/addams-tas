"""trj.py <mv> <from> <to> <step>: the judge's own trace"""
from jsnap import *; from jd import *
M=load(sys.argv[1]); a,b,k=map(int,sys.argv[2:5]); jinit(); s8=lambda v:int(v)-256*(v>127); s16=lambda l,h:(int(l)|int(h)<<8)-65536*(h>127)
for i in range(b):
    J.j_frame(M[i] if i<len(M) else 0)
    if i+1>=a and (i+1-a)%k==0:
        r=wram(); x=s16(r[0x6e],r[0x6f])+s16(r[0x9b],r[0x9c]); sy=s16(r[0x70],r[0x71]); cy=s16(r[0x9d],r[0x9e]); print(f'{i+1}{name(M[i])}({x},{sy+cy} s{sy} c{cy>>4}.{cy&15} v{s8(r[0x7f])},{s8(r[0x81])} st{r[0x74]} rm{r[0x8a]:x}.{r[0x8b]:x})',end=' ')
print(); sys.stdout.flush(); os._exit(0)
