"""sched.py <mv> <control> <pool|-> <target hex> <goal x> <seed> <procs> <tag> <schedule steps:k:W,...> [previous target]
A cave crossed from left to right; the beam's width changes on the way. With a pool the start is the previous room: every end in the pool (same length) is a start of its own, so the hand-over is chosen by what comes after."""
import pickle; from ref import *; from st import snap
mv,c,pool,tgt,gx,sd,pr,tag=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4],16),int(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7]),sys.argv[8]; SC=[tuple(map(int,q.split(':'))) for q in sys.argv[9].split(',')]
s=snap(mv,[c])[c]; F.f_load(s); st=[]; full=s; RES=os.environ.get('RESUME')
if RES: full,st=pickle.load(open(RES,'rb'))[:2]; full=ctypes.create_string_buffer(full,len(full))
elif pool!='-':
    D=pickle.load(open(f'out/{pool}.pkl','rb')); G={}
    for i,z in enumerate(D):
        F.f_load(s); F.f_dead()
        for x in z[1]: F.f_frame(int(x))
        k=0
        while (fram[0x89] or k<30) and k<130: F.f_frame(0); k+=1
        G.setdefault(len(z[1])+k,[]).append((csave(),(i,),feat().copy(),fsave()))
    T=min(G); print({t:len(v) for t,v in G.items()},'first control',c+T); full=G[T][0][3]; st=[(a,b) for a,b,_,_ in G[T]]
F.f_load(full); room=int(fram[0x8a])<<4|int(fram[0x8b]); cap=int(fram[0x84]); rng=np.random.default_rng(sd); nz=[1.0,2.5,0.4,1.5][sd%4]; A=[mask(q) for q in os.environ.get('ACTS','R,RB,.,B,L,LB,U,RU,DR').split(',')]
sgn=lambda f:np.where(f[:,2]<0,-f[:,2]*6.0+20,0)
def score(f): return -np.maximum(0,gx-f[:,0])*0.25-np.where(f[:,2]<0,sgn(f),lost2(f))+rng.random(len(f))*nz
rm=lambda f:f[:,8]<<4|f[:,9]
def goal(f): return (rm(f)==tgt)&(f[:,11]==cap)
def prune(f): return (f[:,4]==15)|(f[:,11]<cap)|((rm(f)!=room)&(rm(f)!=tgt))
b=lambda f:((f[:,1]+64)>>3)*4096*16+(f[:,0]>>4)*16+(f[:,2]+8)
bm=Beam(max([w for _,_,w in SC]+[len(st)]),len(A),pr); t=time.time(); starts=st or None; r=[]
for n,k,W in SC:
    b.cap=max(3,W//[60,30,100,40][sd%4]); r=bm.run(full,A,score,goal,maxsteps=n,k=k,width=W,prune=prune,bucket=b,starts=starts,collect=40,linger=max(1,4//k))
    if r: break
    f=bm.front; o=np.argsort(np.maximum(0,gx-f[:,0])*0.25+lost2(f)); g=f[o[0]]; m=len(bm.paths(0)); TOT=m+(gx-g[0])/4+lost2(g[None])[0]; print(f'  t {m-(1 if st else 0)} best x {g[0]} y {g[1]} v {g[2]} y-to-go {(gx-g[0])/4+lost2(g[None])[0]:.1f} total {m+(gx-g[0])/4+lost2(g[None])[0]:.1f}  {time.time()-t:.0f}s',flush=True); starts=bm.states()
if os.environ.get('SAVE'): pickle.dump((bytes(full),starts,int(sys.argv[2]),None if r else float(TOT)),open(os.environ['SAVE']+f'_{sd}.pkl','wb'))
if r:
    r.sort(key=lambda z:(len(z[0]),z[1][31])); q,f=r[0]; print(f'{tag} {room:02x} seed {sd}: {len(q)-(1 if st else 0)} frames, {len(r)} ways {time.time()-t:.0f}s','start',q[0] if st else '',flush=True); o=1 if st else 0; pickle.dump([(len(z[0])-o,z[0][o:],z[1],z[0][0] if o else None) for z in r],open(f'out/sch_{tag}_{sd}.pkl','wb'))
else: print(tag,'seed',sd,'nothing')
bm.close(); sys.stdout.flush(); os._exit(0)
