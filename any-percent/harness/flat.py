"""flat.py <movie> <control frame> <target room hex> <goal x> <seed> <width> <k> <procs> [max frames] [tag]: a room that is crossed from left to right to an up-door"""
import pickle; from ref import *; from st import snap
mv,fr,tgt,gx,seed,W,k,procs=sys.argv[1],int(sys.argv[2]),int(sys.argv[3],16),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7]),int(sys.argv[8]); mx=int(sys.argv[9]) if len(sys.argv)>9 else 820; tag=sys.argv[10] if len(sys.argv)>10 else os.path.basename(mv)
s=snap(mv,[fr])[fr]; F.f_load(s); room=int(fram[0x8a])<<4|int(fram[0x8b]); cap=int(fram[0x84]); hp=int(fram[0xc3]); bm=Beam(W,8,procs); A=[mask(q) for q in ('R','RB','.','B','L','LB','U','RU')]; rng=np.random.default_rng(seed); nz=[1.0,2.5,0.4,5.0][seed%4]
def score(f): return -np.maximum(0,gx-f[:,0])*0.25-lost2(f)+rng.random(len(f))*nz-(f[:,12]<hp)*0
def goal(f): return ((f[:,8]<<4|f[:,9])==tgt)&(f[:,11]==cap)
def prune(f): return (f[:,4]==15)|(f[:,11]<cap)|(((f[:,8]<<4|f[:,9])!=room)&((f[:,8]<<4|f[:,9])!=tgt))
b=lambda f:((f[:,1]+64)>>3)*4096*16+(f[:,0]>>4)*16+(f[:,2]+8); b.cap=max(3,W//[60,30,100,40][seed%4])
t=time.time(); r=bm.run(s,A,score,goal,maxsteps=mx//k,k=k,prune=prune,bucket=b,collect=40,linger=max(1,4//k))
if r:
    r.sort(key=lambda z:(len(z[0]),z[1][31])); q,f=r[0]; print(f'{room:02x} seed {seed} w{W} k{k}: {len(q)} frames, {len(r)} ways, counters after',f[31],f'{time.time()-t:.0f}s',flush=True); pickle.dump([(len(z[0]),z[0],z[1]) for z in r],open(f'out/flat_{tag}_{room:02x}_{fr}_{seed}_{k}.pkl','wb'))
else: print(f'{room:02x} seed {seed} w{W} k{k}: nothing in {mx} frames, best x',bm.last[0][0] if bm.last else None,f'{time.time()-t:.0f}s',flush=True)
bm.close(); sys.stdout.flush(); os._exit(0)
