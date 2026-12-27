"""match.py <mv> <control> <ref mv:control:end> <from> <to> <delay> <W> <procs> <seed> <tag> <next hex>: bring him, <delay> frames later, into exactly the state the reference had (x, y, speeds, screen height), then try the reference's own input from there on"""
import pickle; from ref import *; from st import snap
a=sys.argv; mv,c=a[1],int(a[2]); rm,rc,re_=a[3].split(':'); rc,re_=int(rc),int(re_); t0,t1,d,W,pr,sd=map(int,a[4:10]); tag,tgt=a[10],int(a[11],16)
s0=snap(rm,[rc])[rc]; s=snap(mv,[c])[c]; q=load(rm)[rc:re_]; q+=[0]*(re_-rc-len(q)); F.f_load(s0); F.f_dead(); T=[feat().copy()]
for x in q: F.f_frame(x); T.append(feat().copy())
T=np.array(T); C=[0,1,2,3,4,15]; WT=np.array([1.0,1.0,5.0,2.0,3.0,1.0]); A=list(dict.fromkeys([mask(z) for z in ('R','L','.','LR','RB','LB','B','U')]+q[:t1])); rng=np.random.default_rng(sd); nz=[1.0,3.0,0.3,6.0][sd%4]
F.f_load(s); bm=Beam(W,len(A),pr)
def dist(f,i): return (np.abs(f[:,C]-T[i][C])*WT).sum(1).astype(float)
def score(f):
    i=bm.t-d; return -np.minimum(dist(f,min(max(i,0),len(q))),np.minimum(dist(f,min(max(i+1,0),len(q)))+1.5,dist(f,min(max(i-1,0),len(q)))+1.5))+rng.random(len(f))*nz
def goal(f): i=bm.t-d; return (dist(f,i)==0) if t0<=i<=t1 else np.zeros(len(f),bool)
b=lambda f:((f[:,1].astype(np.int64)+512)*4096+f[:,0]+64)*32+(f[:,2]+8); b.cap=4
r=bm.run(s,A,score,goal,maxsteps=t1+d,k=1,prune=lambda f:(f[:,4]==15)|(f[:,11]<4),bucket=b,collect=60,linger=t1-t0+1); out=[]; far=[]
for p,f in r:
    F.f_load(s); F.f_dead(); i=len(p)-d; z=tuple(p)+tuple(q[i:]); 
    for j,x in enumerate(z+(0,0)):
        F.f_frame(int(x)); m=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x5e] or fram[0x74]==15: far.append(j); break
        if fram[0x89]:
            if m==tgt: out.append((j+1,(z+(0,0))[:j+1],feat().copy()))
            break
    else: far.append(int(feat()[1]))
print(tag,'delay',d,'seed',sd,len(r),'matches',sorted(set(len(p)-d for p,_ in r))[:4],len(out),'reach the door',min([o[0] for o in out],default=None),'others',sorted(set(far))[:8],'' if r else bm.last[0][C].tolist()); out.sort(key=lambda z:z[0])
if out: pickle.dump(out,open(f'out/mat_{tag}_{d}_{sd}.pkl','wb'))
if r: pickle.dump([(len(p),tuple(p),f) for p,f in r],open(f'out/mats_{tag}_{d}_{sd}.pkl','wb'))
bm.close(); sys.stdout.flush(); os._exit(0)
