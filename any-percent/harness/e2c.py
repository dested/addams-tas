"""e2c.py <movie> <control frame> <seed> <width> <procs> <tag>: the last room from another start state, guided by theirs"""
import pickle; from ref import *; from st import snap
mv,fr,sd,W,procs,tag=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]
rom=open(ROM,'rb').read(); T=np.array(list(rom[0x4942:0x4942+48])); D=np.concatenate([[0],np.cumsum(T[1:])]); s=snap(mv,[fr])[fr]; TH='/w/lab/new/any.bk2'; s0=snap(TH,[10232])[10232]; ref=load(TH)[10232:]
R=Ref(s0,ref+[0]*2); F.f_load(s); print('mine',feat()[[0,1,2,32,33,34,12]].tolist()); F.f_load(s0); print('theirs',feat()[[0,1,2,32,33,34,12]].tolist(),flush=True)
bm=Beam(W,11,procs); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','LRB','D','l')]
def goal(f): sk=np.clip(f[:,6],0,47); rest=f[:,0]-D[sk]; return (f[:,1]<=-44)&(f[:,2]<=0)&(rest<=199)&(rest>=157)&(f[:,0]<330)
rng=np.random.default_rng(sd); t=time.time()
b=lambda f:(f[:,0]>>1)*65536*4+((f[:,1]+300)>>2)*64+(f[:,2]+8)*2+(f[:,7]!=0); b.cap=[4,8,3][sd%3]; nz=[1.0,3.0,0.3][sd%3]
r=bm.run(s,A,lambda f:-R.left(f,bm.t,back=20,ahead=[14,10,20][sd%3])-lost2(f)*0.7+rng.random(len(f))*nz,goal,maxsteps=175,k=1,prune=lambda f:(f[:,4]==15)|(f[:,11]<4),bucket=b,collect=80,linger=3)
pickle.dump([(len(q),tuple(q)) for q,_ in sorted(r or [],key=lambda z:len(z[0]))],open(f'out/e2g_{tag}_{sd}.pkl','wb')); print('seed',sd,'goals',len(r),min([len(q) for q,_ in r])+fr if r else (bm.last and bm.last[0][:4]),f'{time.time()-t:.0f}s',flush=True); good=[]
for q,f in sorted(r,key=lambda z:len(z[0])):
    q=list(q); n=len(q)
    while n>0 and q[n-1]==0: n-=1
    F.f_load(s); F.f_dead(); e=None
    for i in range(1900):
        F.f_frame(q[i] if i<n else 0)
        if F.f_dead(): print('   dead at',i,'of',n,flush=True); break
        if fram[0x12d]==5: e=i+1; break
        if fram[0x74]==15 or fram[0x5e] or (i>900 and pos()[1]>0): break
    if e: good.append((n,tuple(q[:n]),e,pos()[0]))
    if len(good)>=6: break
for g in good[:3]: print('   last input after',g[0],'at',fr+g[0],'ending at',fr+g[2],'rest x',g[3],flush=True)
if good: pickle.dump(sorted(good),open(f'out/e2c_{tag}_{sd}.pkl','wb'))
bm.close(); sys.stdout.flush(); os._exit(0)
