"""zb9.py <mv:control> <pkl of zb8> <row y of the slide> <x min> <goal x> <seed> <width> <steps> <tag>: from the states in the rock: up (or down) to the row, Down, let go, slide"""
import pickle,collections; from legs import *; from st import snap
a=sys.argv; MV,C0=a[1].split(':'); C0=int(C0); SY,XM,GX,sd,W,N=map(int,a[3:9]); tag=a[9]; s=snap(MV,[C0])[C0]; F.f_load(s); hp=int(fram[0xc3]); room=int(fram[0x8a])*16+int(fram[0x8b]); D=pickle.load(open(f'out/{a[2]}.pkl','rb')); D.sort(key=lambda z:z[0]); m=D[0][0]; best=None
rng=np.random.default_rng(sd); T=time.time(); A=[mask(z) for z in ('.','D','R','B','DR','DB','RB','L')]; bm=Beam(W,9,int(os.environ.get('PR','3')))
prune=lambda f:(f[:,12]<hp)|(f[:,11]<4)|(f[:,4]==15)|((f[:,8]*16+f[:,9])!=room)|(f[:,1]<SY-20)|(f[:,0]<XM)
def score(f):
    sl=(f[:,1]==SY); return np.where(sl,2000+f[:,0]+(f[:,4]==3)*30,np.where(f[:,28]==2,1000-np.abs(f[:,1]-SY)*2.0+f[:,0]*0.2,f[:,0]*0.3-np.abs(f[:,1]-SY)))+rng.random(len(f))*[4,15,40][sd%3]
b=lambda f:((((((f[:,1]+64)).astype(np.int64)*8192+(f[:,0]))*16+(f[:,2]+8))*16+(f[:,3]+8))*8+np.minimum(f[:,4],7))*2+(f[:,7]!=0); b.cap=1
goal=lambda f:(f[:,0]>=GX)&(f[:,1]==SY)
out=[]
for n0 in sorted({z[0] for z in D})[:int(os.environ.get('NG','3'))]:
    st=[]; seen=set()
    for z in D:
        if z[0]!=n0: continue
        F.f_load(s); F.f_dead(); [F.f_frame(int(x)) for x in z[1]]; k=tuple(feat()[:8].tolist())
        if k not in seen: seen.add(k); st.append((csave(),tuple(z[1])))
    r=bm.run(s,A,score,goal,maxsteps=N,k=1,width=W,prune=prune,bucket=b,collect=300,linger=3,tmax=40,starts=st) or []; r.sort(key=lambda z:len(z[0]))
    C=collections.Counter((len(q),int(f[0]),int(f[1]),int(f[4]),tuple(int(v) for v in f[32:35])) for q,f in r); print(tag,n0,len(st),len(r),sorted(C.items())[:5],f'{time.time()-T:.0f}s',flush=True); out+=[(len(q),tuple(q),f.tolist()) for q,f in r]
    if not r: f=bm.front; o=np.argsort(-score(f)); print(bm.t,[f[i][:5].tolist() for i in o[:4]])
out.sort(key=lambda z:z[0]); pickle.dump(out,open(f'out/zb9_{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
