"""follow.py <mv> <control> <reference mv:control:leave> <target hex> <seed> <width> <procs> <tag> [weight of distance 0.4] [max lag 40]
Beam that follows a known way through a room after the clock or his speed has changed: cost of a state = how many frames he is behind the known way + how far beside it."""
import pickle; from legs import *; from st import snap; from ref import load
a=sys.argv; mv,c=a[1],int(a[2]); rm_,rc,rl=a[3].split(':'); rc,rl=int(rc),int(rl); tgt=int(a[4],16); sd,WD,pr,tag=int(a[5]),int(a[6]),int(a[7]),a[8]; WT=float(a[9]) if len(a)>9 else 0.4; ML=int(a[10]) if len(a)>10 else 40
s0=snap(rm_,[rc])[rc]; F.f_load(s0); s0lag=int(feat()[26]); q=load(rm_)[rc:rl]; q+=[0]*(rl-rc-len(q)); F.f_load(s0); F.f_dead(); XY=[feat()[:2].copy()]
for x in q:
    F.f_frame(int(x)); XY.append(feat()[:2].copy())
    if fram[0x89] or feat()[26]>=s0lag+3: break
XY=np.array(XY).astype(float)[:-1]; N=len(XY); s=snap(mv,[c])[c]; F.f_load(s); room=int(fram[0x8a])<<4|int(fram[0x8b]); cap,hp=int(fram[0x84]),int(fram[0xc3]); print('reference',N,'start',feat()[:3].tolist(),'cap',cap,'hearts',hp,flush=True)
A=[mask(z) for z in os.environ.get('ACTS','R,L,.,RB,LB,B,U,UR,UL,D,DR,DL').split(',')]; bm=Beam(WD,len(A),pr); rng=np.random.default_rng(sd); T=time.time(); step=[0]; nz=[1.5,3.0,0.8,5.0][sd%4]
rm=lambda f:f[:,8]*16+f[:,9]
def cost(f):
    t=step[0]; lo=min(N-2,max(0,t-ML)); hi=min(N,t+6); P=XY[lo:hi]; d=np.maximum(np.abs(f[:,0][:,None]-P[None,:,0]),np.abs(f[:,1][:,None]-P[None,:,1])); return (WT*np.maximum(0,d-4)+(t-np.arange(lo,hi))[None]).min(1)
def score(f): return -cost(f)+rng.random(len(f))*nz
YM=int(os.environ.get('YMIN','-9999'))
def prune(f): step[0]=bm.t if hasattr(bm,'t') else 0; return (f[:,1]<YM)|(f[:,4]==15)|(f[:,11]<cap)|(f[:,12]<hp)|((rm(f)!=room)&(rm(f)!=tgt))
LG=int(fram[0]*0)+int(feat()[26])
goal=(lambda f:rm(f)==tgt) if not os.environ.get('LAG') else (lambda f:(f[:,26]>=LG+3))
b=lambda f:(((f[:,1]+64)>>2).astype(np.int64)*4096+(f[:,0]>>2))*2048+(f[:,2]+16)*32+(f[:,3]+16)//3*2+(f[:,7]!=0); b.cap=2
bm.t=0; r=bm.run(s,A,score,goal,maxsteps=N+ML,k=1,width=WD,prune=prune,bucket=b,collect=60,linger=4) or []; r.sort(key=lambda z:len(z[0]))
if r: print(tag,'seed',sd,'reference',N,'->',[len(z[0]) for z in r[:4]],f'{time.time()-T:.0f}s'); pickle.dump([(len(z[0]),z[0],z[1]) for z in r],open(f'out/{tag}.pkl','wb'))
else:
    f=bm.front; o=np.argsort(cost(f)); print(tag,'nothing; t',bm.t,'cost',cost(f)[o[:3]].tolist(),[f[i][:5].tolist() for i in o[:3]],f'{time.time()-T:.0f}s')
bm.close(); sys.stdout.flush(); os._exit(0)
