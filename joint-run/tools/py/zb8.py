"""zb8.py <mv:control> <wall x> <y lo> <y hi> <seed> <width> <steps> <tag> [pkl idx xfrom]: earliest ways into a wall (his centre in rock, right of the face)"""
import pickle,collections; from legs import *; from st import snap
a=sys.argv; MV,C0=a[1].split(':'); C0=int(C0); WX,YL,YH,sd,W,N=map(int,a[2:8]); tag=a[8]; s=snap(MV,[C0])[C0]; F.f_load(s); F.f_dead(); hp=int(fram[0xc3]); room=int(fram[0x8a])*16+int(fram[0x8b]); p=[]
if len(a)>9:
    for x in sorted(pickle.load(open(f'out/{a[9]}.pkl','rb')),key=lambda z:z[0])[int(a[10])][1]:
        F.f_frame(int(x)); p.append(int(x))
        if feat()[0]>=int(a[11]): break
if os.environ.get('FROM'): # own movie for the first frames
    from ref import load
    for x in load(MV)[C0:C0+int(os.environ['FROM'])]: F.f_frame(int(x)); p.append(int(x))
st=[(csave(),tuple(p))]; print('from',len(p),feat()[:7].tolist(),flush=True); rng=np.random.default_rng(sd); T=time.time(); face=WX-28; VW=float(os.environ.get('VW','6'))
A=[mask(z) for z in ('R','.','L','RB','B','LB','LR','D')]; bm=Beam(W,9,int(os.environ.get('PR','3')))
prune=lambda f:(f[:,12]<hp)|(f[:,11]<4)|(f[:,4]==15)|((f[:,8]*16+f[:,9])!=room)|(f[:,0]>WX+60)
goal=lambda f:(f[:,28]==2)&(f[:,0]>=face)&(f[:,1]>=YL-8)&(f[:,1]<=YH)
def score(f):
    x,y,v=f[:,0].astype(float),f[:,1].astype(float),f[:,2]; near=np.clip((x-(face-150))/150,0,1); dy=np.maximum(0,y-YH)+np.maximum(0,YL-y)
    return np.minimum(x,face)*0.6-dy*near*1.2+v*VW*near+rng.random(len(f))*[8,25,50][sd%3]-np.maximum(0,x-face-6)*3
b=lambda f:((((((f[:,1]+64)).astype(np.int64)*4096+(f[:,0]))*16+(f[:,2]+8))*16+(f[:,3]+8))*8+np.minimum(f[:,31]>>2,7))*2+(f[:,7]!=0); b.cap=1
r=bm.run(s,A,score,goal,maxsteps=N,k=1,width=W,prune=prune,bucket=b,collect=400,linger=10,tmax=int(os.environ.get('TM','90')),starts=st) or []; r.sort(key=lambda z:len(z[0]))
C=collections.Counter((len(q),int(f[0]),int(f[1]),int(f[2]),int(f[3]),int(f[4])) for q,f in r); print(tag,len(r),sorted(C.items())[:8],f'{time.time()-T:.0f}s')
if not r: f=bm.front; o=np.argsort(-score(f)); print(bm.t,[f[i][:5].tolist() for i in o[:5]])
pickle.dump([(len(q),tuple(q),f.tolist()) for q,f in r],open(f'out/zb8_{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
