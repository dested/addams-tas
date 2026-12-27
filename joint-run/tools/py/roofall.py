"""roofall.py: TEST ONLY (places him by hand): in every room of the run, on the roof (y -48) at the entrance, hold right (or left): does he get out, where, how soon?"""
import pickle; from legs import *; from st import snap
R=pickle.load(open('theirs.res','rb'))['rows']; mv='/w/lab/new/all.bk2'; S=snap(mv,[r[2] for r in R[1:]])
def put(s,x,y,v):
    F.f_load(s); F.f_dead(); W=int(fram[0x93])*16; cy=int(fram[0x9d])|int(fram[0x9e])<<8; cx=min(max(0,x-120),max(0,W-256)); fram[0x9b]=cx&255; fram[0x9c]=cx>>8; fram[0x8e]=(cx>>4)&255; fram[0x6e]=(x-cx)&255; fram[0x6f]=((x-cx)>>8)&255; sy=y-cy; fram[0x70]=sy&255; fram[0x71]=(sy>>8)&255; fram[0x74]=2; fram[0x81]=0; fram[0x7f]=v&255; fram[0x73]=0x40 if v<0 else 0
for i,(r,e,c,l) in enumerate(R[1:],1):
    if not l or l-c<150: continue
    s=S[c]; F.f_load(s); x0=int(feat()[0]); W=int(fram[0x93])*16; H=(int(fram[0x99])+14)*16; nx=R[i+1][0]; o=[]
    for v,b in ((4,'R'),(-4,'L')):
        for x in ((x0,) if v>0 else (min(x0,W-40),)):
            put(s,x,-48,v); px=x; stop=None
            for t in range(1500):
                F.f_frame(mask(b)); g=feat()
                if fram[0x5e] or g[4]==15: o.append(f'{b}: dies {t} at {g[0]},{g[1]}'); break
                if fram[0x89]: o.append(f'{b}: OUT after {t+1} at {g[0]},{g[1]} to {fram[0x8a]:x}.{fram[0x8b]:x} type {fram[0x89]}'); break
                if g[0]!=px: stop=None
                elif stop is None: stop=(t,int(g[0]),int(g[1]))
                elif t-stop[0]>60: o.append(f'{b}: stuck {stop[0]} at {stop[1]},{stop[2]}'); break
                px=g[0]
            else: o.append(f'{b}: still going at {g[0]},{g[1]}')
    print(f'{r}>{nx} {l-c} frames {W}x{H} from {x0}: '+' | '.join(o),flush=True)
sys.stdout.flush(); os._exit(0)
