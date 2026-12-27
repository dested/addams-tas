# rows above the map, with door numbers: digits 0-7 = up-doors $18-$1f, a-d = $20-$23 (up, no animation), e-h = $24-$27 (touch), v = down
from fa import *; from st import snap; import sys
fr=int(sys.argv[1]); a,b,c0,c1=map(int,sys.argv[2:6]); s=snap('/w/lab/new/any.bk2',[fr]); fload(s[fr]); w=int(fram[0x93]); ty=fram[0x400:0x500]
def ch(c):
    k=int(ty[c]); 
    if 0x18<=c<0x20: return str(c-0x18)
    if 0x20<=c<0x28: return 'abcdefgh'[c-0x20]
    if c in(0x28,0x29): return 'v'
    if c==0x4d and k: return 'I'
    if c==0x12: return '^'
    return '.' if k==0 else '#' if k==2 else '-' if k==1 else '/' if k>=0x80 else {5:'L',6:'H'}.get(k,'?')
print(f'room {fram[0x8a]:x}.{fram[0x8b]:x} w {w} exits',[f'{x:02x}' for x in fram[0x1411:0x1419]])
for y in range(a,b): 
    s_=''.join(ch(int(fram[0x3000+y*w+c])) if 0<=0x3000+y*w+c<0x10000 else ' ' for c in range(c0,c1)); print(f'{y:4d} {s_}')
sys.stdout.flush(); os._exit(0)
