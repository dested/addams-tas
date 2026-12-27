"""leg1.py <movie> <control> <target> <W> <procs> <seed> <max> <tag> <score expression in f (frames left)> [prune expr] [acts,comma]: one plain leg"""
from legs import *; from ref import *
a=sys.argv; mv,fr,tgt,W,pr,sd,mx,tag=a[1],int(a[2]),int(a[3],16),int(a[4]),int(a[5]),int(a[6]),int(a[7]),a[8]; s=snap(mv,[fr])[fr]; F.f_load(s); cap=int(fram[0x84])
mx0=np.maximum; ab=np.abs; sc=eval('lambda f:'+a[9]); PR=eval('lambda f:'+(a[10] if len(a)>10 and a[10] else 'f[:,0]<-999')); acts=a[11].split(',') if len(a)>11 else ['R','L','.','LR','RB','LB','B','U','UR','UL','URB','ULB','D']
bm=Beam(W,len(acts),pr); fb=lambda f:((f[:,1].astype(np.int64)+1024)>>2)*(1<<20)+((f[:,0].astype(np.int64)>>2)&2047)*(1<<9)+(f[:,2]+8)*16+(f[:,4]&7)*2; fb.cap=[3,5,2,8][sd%4]
r=legs(bm,s,[dict(score=sc,to=tgt,max=mx,keep=80,linger=8,noise=[1.0,2.0,0.4,3.0][sd%4],bucket=fb,acts=acts,prune=lambda f:(f[:,11]<cap)|PR(f),value=lambda f:float(lost2(f[None])[0]))],sd,W,verbose=False)
if r: out=[(len(q),q,f) for q,f in r]; n,q,f=out[0]; print(tag,'seed',sd,n,'frames, leaves at',fr+n,f[[0,1,2,32,33,34]].tolist(),'shortest',min(z[0] for z in out),flush=True); pickle.dump(out,open(f'out/rb_{tag}_{sd}.pkl','wb'))
else: print(tag,'seed',sd,'nothing',bm.last and bm.last[0][:6].tolist(),flush=True)
bm.close(); sys.stdout.flush(); os._exit(0)
