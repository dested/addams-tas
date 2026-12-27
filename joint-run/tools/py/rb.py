"""rb.py <movie> <control> <target hex> <seed> <W> <procs> <tag> [ref: movie:control:end] [slack]: room search guided by a reference run of the same room; value = frames + acceleration still unpaid"""
import pickle; from ref import *; from st import snap
mv,fr,tgt,sd,W,procs,tag=sys.argv[1],int(sys.argv[2]),int(sys.argv[3],16),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),sys.argv[7]
rm,rc,re_=(sys.argv[8].split(':') if len(sys.argv)>8 and ':' in sys.argv[8] else ('/w/lab/new/any.bk2',None,None)); slack=int(sys.argv[9]) if len(sys.argv)>9 else 6
PK=rm=='pkl'
if PK: s=snap(mv,[fr])[fr]; s0=s; ref=[int(q) for q in pickle.load(open(f'out/{rc}.pkl','rb'))[int(re_)][1]]
else: rc,re_=int(rc),int(re_); s=snap(mv,[fr])[fr]; s0=snap(rm,[rc])[rc]; ref=load(rm)[rc:re_]; ref+= [0]*(re_-rc-len(ref))
R=Ref(s0,ref[:-1]); F.f_load(s); cap=int(fram[0x84]); room=int(fram[0x8a])<<4|int(fram[0x8b]); hp=int(fram[0xc3])
A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','U','D','UR','UL')] if sd%4!=3 else [mask(q) for q in ('R','L','.','LR','RB','LB','B','U','D','l','r')]
A+=[a for a in dict.fromkeys(ref) if a not in A]; same=PK or (rm==mv and rc==fr); bm=Beam(W,len(A),procs)
rng=np.random.default_rng(sd); nz=[1.0,3.0,0.4,1.5,2.0,0.7,4.0,1.0][sd%8]; back,ah=[(15,10),(20,16),(10,8),(20,20),(30,25),(12,12),(15,20),(8,14)][sd%8]; w2=[0.7,0.5,1.0,0.3,0.7,0.7,0.5,1.0][sd%8]
low=lambda f:(f[:,15].astype(np.int64)&255)
def bucket(f): return ((f[:,1].astype(np.int64)+512)>>2)*(1<<22)+((f[:,0].astype(np.int64)+64)>>2)*(1<<8)+(f[:,2]+8)*8+(f[:,4]&3)*2+(((low(f)+16)&255)<32)
bucket.cap=[3,5,2,4,6,3,8,3][sd%8]
rmf=lambda f:f[:,8]<<4|f[:,9]
TRIG=int(os.environ.get('TRIG','0')) # wanted kind of door ($89: 1 animated, 2 quick), 0 = any
def bad(f): return (rmf(f)==tgt)&(f[:,10]!=TRIG) if TRIG else np.zeros(len(f),bool)
def goal(f): return (rmf(f)==tgt)&(f[:,11]>=cap)&~bad(f)
def prune(f): return bad(f)|(f[:,4]==15)|(f[:,11]<cap)|((rmf(f)!=room)&(rmf(f)!=tgt))|(f[:,21]!=0)&(rmf(f)==room)
def score(f): return -R.left(f,bm.t,back=back,ahead=ah)-lost2(f)*w2+rng.random(len(f))*nz
chk=(lambda step,f:(print(follow(R,bm.front,step),flush=True) if step and step%12==0 else None) or True) if os.environ.get('CHK') else None
t=time.time(); r=bm.run(s,A,score,goal,maxsteps=len(ref)+slack,k=1,prune=prune,bucket=bucket,collect=60,linger=8,check=chk,inject=ref if same else None)
if r:
    v=lambda z:len(z[0])+float(lost2(z[1][None],4 if cap==4 else cap)[0]); r.sort(key=v); q,f=r[0]; m=min(len(z[0]) for z in r)
    print(f'{tag} {room:02x}>{tgt:02x} seed {sd} w{W}: best value {v(r[0]):.1f} ({len(q)} frames, counters {f[32]},{f[33]},{f[34]} v {f[2]}), shortest {m}; reference {len(ref)}  {time.time()-t:.0f}s',flush=True); pickle.dump([(len(z[0]),z[0],z[1]) for z in r],open(f'out/rb_{tag}_{sd}.pkl','wb'))
else: print(f'{tag} {room:02x}>{tgt:02x} seed {sd} w{W}: nothing within {len(ref)+slack}, last',bm.last and bm.last[0][:6].tolist(),f'{time.time()-t:.0f}s',flush=True)
bm.close(); sys.stdout.flush(); os._exit(0)
