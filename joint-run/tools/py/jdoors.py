"""jdoors.py <movie> <run .res> <out.txt>: every door-like tile outside the map (rows above and below), in every room of a run, and where it really leads (he is placed on it by hand: a map of possibilities, not a run)"""
import pickle; from legs import *; from st import snap
mv=sys.argv[1]; R=pickle.load(open(sys.argv[2],'rb'))['rows']; S=snap(mv,[r[2] for r in R[1:]]); out=open(sys.argv[3],'w'); U=mask('U')
def pr(*a): print(*a,flush=True); print(*a,file=out,flush=True)
for i,(r,e,c,l) in enumerate(R[1:],1):
    if not l or l-c<60: continue
    s=S[c]; F.f_load(s); st=csave(); w=int(fram[0x93]); h=int(fram[0x99])+14; W=w*16; cy=int(fram[0x9d])|int(fram[0x9e])<<8; T=np.array(fram[0x400:0x500]); nx=R[i+1][0]; G={}
    row0=[k for k in range(w) if T[int(fram[0x3000+k])]!=2]; 
    for q in list(range(-20,0))+list(range(h,min(h+160,(0xffff-0x3000)//w))):
        if 0x3000+q*w<0x100: continue
        K=np.array(fram[0x3000+q*w:0x3000+q*w+w])
        for k in np.nonzero((K>=0x18)&(K<0x28))[0]:
            for dx in (0,):
                x=int(k)*16-2; y=q*16-7; cload(st); F.f_dead(); cx=min(max(0,x-120),max(0,W-256)); fram[0x9b]=cx&255; fram[0x9c]=cx>>8; fram[0x8e]=(cx>>4)&255; fram[0x6e]=(x-cx)&255; fram[0x6f]=((x-cx)>>8)&255; sy=y-cy; fram[0x70]=sy&255; fram[0x71]=(sy>>8)&255; fram[0x74]=2; fram[0x75]=0; fram[0x7f]=0; fram[0x81]=0; fram[0x82]=0; r0=int(fram[0x8a]),int(fram[0x8b])
                for t in range(8):
                    F.f_frame(U if t%2 or t>4 else 0)
                    if fram[0x89] or (int(fram[0x8a]),int(fram[0x8b]))!=r0: G.setdefault((f'{fram[0x8a]:x}.{fram[0x8b]:x}',int(fram[0x89])),[]).append((q,int(k),int(K[k]))); break
                    if fram[0x74]==15 or fram[0x5e]: break
    pr(f'{r}>{nx} ({l-c} frames, {w}x{h}, he starts at column {int(feat()[0])//16 if 0 else ""}) holes in the ceiling at columns {row0[:12]}{"..." if len(row0)>12 else ""}')
    for (d,ty),v in sorted(G.items()):
        v.sort(key=lambda z:(abs(z[0]) if z[0]<0 else z[0]-h)); mark=' <== NEXT ROOM' if d==nx else ''; up=[z for z in v if z[0]<0]; dn=[z for z in v if z[0]>=h]
        pr(f'     to {d} type {ty}: {len(v)}'+mark+(' | above: '+' '.join(f'r{z[0]} c{z[1]}' for z in up[:6]) if up else '')+(' | below: '+' '.join(f'r{z[0]} c{z[1]}' for z in dn[:6]) if dn else ''))
sys.stdout.flush(); os._exit(0)
