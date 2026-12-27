"""cross.py <movie> <control> <target> <A tags> <camera rows> <nmax> <maxf> <tmax> <k> <cap> <seed> <procs>: from the clip straight through the right wall and down outside the map"""
import pickle; from explore import *; from st import snap; from ref import lost2
a=sys.argv; mv,fr,tgt,tags,cr,nmax,maxf,tm,k,cap,seed,pr=a[1],int(a[2]),int(a[3],16),a[4].split(','),a[5].split(','),int(a[6]),int(a[7]),float(a[8]),int(a[9]),int(a[10]),int(a[11]),int(a[12])
s=snap(mv,[fr]); F.f_load(s[fr]); c0=int(fram[0x84]); st=[]
for tg in tags:
    for n,q,f in pickle.load(open(f"out/A_{tg}.pkl","rb")):
        if (cr==['all'] or str(int(f[24])>>4) in cr) and n<=nmax: F.f_load(s[fr]); F.f_dead(); [F.f_frame(b) for b in q]; st.append((csave(),tuple(q)))
print(len(st),'starts',min(len(q) for _,q in st),flush=True); X=Explorer(cap,12,pr); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','D','U')]; hot=lambda f:((f[:,15]+16)&255)<32; T=[0]
X1=int(os.environ.get('X1','300')); N1=int(os.environ.get('N1','12'))
def prune(f):
    T[0]+=1; t=T[0]*k; p=(f[:,11]<c0)|(f[:,1]>224*16)|(f[:,0]<0)|(f[:,0]>420)|(~hot(f)&(f[:,28]!=2)&(f[:,1]<200*16)&(f[:,1]>150))
    if t>N1: p|=(f[:,0]<X1)
    return p
out=X.run(s[fr],A,maxf=maxf,k=k,tmax=tm,seed=seed,prune=prune,goals=30,starts=st,target=(tgt,2),prefer=lambda g:-np.where(g[:,1]>200*16,15,0)-np.where(((g[:,15]+16)&255)<32,4,0),quiet=True)
ok=[(len(o[2]),o[2],o[3]) for o in out if o[1]==(tgt,2)]; ok.sort(key=lambda z:z[0]+lost2(z[2][None])[0]*0.5); print('seed',seed,'k',k,{o[1]:len(o[2]) for o in reversed(out)},X.T,'frames'); 
if ok: print('best',ok[0][0],'at frame',fr+ok[0][0],ok[0][2][[0,1,2,32,33,34]].tolist()); pickle.dump(ok,open(f'out/cross_{fr}_{seed}.pkl','wb'))
else:
    rows={}; [rows.setdefault(q&0xfff,{}).__setitem__(q>>12,X.hotf[q][0]) for q in X.hotf]; print(' | '.join(f'{r} '+' '.join(f'{c}:{t}' for c,t in sorted(rows[r].items()) if c>=18) for r in sorted(rows) if r<4000 and max(rows[r])>=18)[:900])
X.bm.close(); sys.stdout.flush(); os._exit(0)
