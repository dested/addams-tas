"""drop.py <mv> <run .res> <out>: TEST by hand: in every room, at every column, let him fall from several heights without buttons: where does he end below the floor, and what happens there"""
import pickle; from legs import *; from st import snap
mv=sys.argv[1]; R=pickle.load(open(sys.argv[2],'rb'))['rows']; S=snap(mv,[r[2] for r in R[1:]]); out=open(sys.argv[3],'w')
for i,(r,e,c,l) in enumerate(R[1:],1):
    if not l or l-c<90: continue
    F.f_load(S[c]); st=csave(); w=int(fram[0x93]); h=int(fram[0x99])+14; H=h*16; W=w*16; res={}
    for k in range(1,w-2):
        for y in (H-78,H-110,H-150):
            cload(st); F.f_dead(); x=k*16; cx=min(max(0,x-120),max(0,W-256)); lim=int(fram[0x99])*16; cy=min(max(0,y-100),lim)
            for a,v in ((0x9b,cx),(0x9d,cy)): fram[a]=v&255; fram[a+1]=v>>8
            fram[0x8e]=(cx>>4)&255; fram[0x8f]=(cy>>4)&255; fram[0x6e]=(x-cx)&255; fram[0x6f]=((x-cx)>>8)&255; fram[0x70]=(y-cy)&255; fram[0x71]=0; fram[0x74]=2; fram[0x75]=0; fram[0x7f]=0; fram[0x81]=0; fram[0x82]=0
            F.f_frame(0); g=feat()
            if g[28]==2: continue
            for t in range(90):
                F.f_frame(0); g=feat()
                if fram[0x89]: res.setdefault(f'door {fram[0x8a]:x}.{fram[0x8b]:x}',[]).append(k); break
                if fram[0x5e] or g[4]==15: res.setdefault('dies' if g[1]<H-20 else 'dies below',[]).append(k); break
                if g[1]>H+24: res.setdefault('FALLS THROUGH',[]).append(k); break
            break
    def rng(L):
        L=sorted(set(L)); o=[]; 
        for v in L:
            if o and v==o[-1][1]+1: o[-1][1]=v
            else: o.append([v,v])
        return ' '.join(f'{a}-{b}' if a!=b else str(a) for a,b in o)
    t=f'{r}>{R[i+1][0]} {w}x{h}: '+' | '.join(f'{k}: {rng(v)}' for k,v in res.items()); print(t[:300],file=out,flush=True)
    if any(k!='dies' for k in res): print(t[:260],flush=True)
sys.stdout.flush(); os._exit(0)
