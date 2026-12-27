"""thru.py <mv> <control> <pool of inputs> <out tag> <procs> [max start frame]: c.5: from the landing in the rock at row 84 through the right wall and out above row 72.
Exact breadth-first search inside the rock; keeps every state that comes out at x >= 322 with its time."""
import pickle; from legs import *; from st import snap
mv,c,pool,tag,pr=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4],int(sys.argv[5]); s=snap(mv,[c])[c]; Q=pickle.load(open(f'out/{pool}.pkl','rb')); S={}
for z in Q:
    q=z if not hasattr(z[-1],'__len__') else next(w for w in z if hasattr(w,'__len__')); F.f_load(s); F.f_dead()
    for i,x in enumerate(q):
        F.f_frame(int(x)); g=feat()
        if g[1]>1300:
            k=tuple(g[[0,1,2,15,24]].tolist()); 
            if i+1<S.get(k,(999,))[0]: S[k]=(i+1,csave(),tuple(int(b) for b in q[:i+1]))
            break
L=sorted(S.items(),key=lambda z:z[1][0]); print(len(L),'landings',[(v[0],k) for k,v in L[:8]])
T0=min(v[0] for _,v in L); bm=Beam(6000,8,pr); A=[mask(q) for q in ('R','D','.','DR','RB','L','DB','U')]; out=[]
bm.base(s)
for n0 in sorted({v[0] for _,v in L})[:6]:
    st=[(v[1],v[2]) for _,v in L if v[0]==n0]; seen={}
    def score(f): return -np.abs(f[:,0]-326)/12.0-np.maximum(0,f[:,1]-1104)/16.0
    def goal(f): return (f[:,0]>=322)&(f[:,28]!=2)&(f[:,1]<1190)
    def prune(f): return (f[:,4]==15)|(f[:,0]<226)|((f[:,28]!=2)&(f[:,0]<322))|(f[:,1]<1000)
    b=lambda f:(f[:,1].astype(np.int64)*4096+f[:,0])*16+(f[:,4]&3)*2+(f[:,18]!=0); b.cap=2
    r=bm.run(s,A,score,goal,maxsteps=36,k=1,prune=prune,bucket=b,starts=st,collect=4000,linger=10)
    for q,f in r: out.append((len(q),tuple(q),f))
    print('start',n0,len(st),'->',len(r),min([len(q) for q,_ in r],default=None),'last',None if r else bm.last[0][:6].tolist(),flush=True)
out.sort(key=lambda z:z[0]); D={}
for z in out: D.setdefault((int(z[2][1]),int(z[2][15])&255),z)
print([(z[0],z[2][[0,1,2,4,24]].tolist(),k[1]) for k,z in sorted(D.items(),key=lambda w:w[1][0])[:16]]); pickle.dump(out,open(f'out/A_{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
