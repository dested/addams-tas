"""which (screen height, camera fraction) can he have on the floor of row 73, and how soon? """
import pickle; from explore import *; from st import snap
fr,maxf,tm,cap,seed=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); s=snap('/w/lab/new/any.bk2',[fr]); X=Explorer(cap,12,4); A=[mask(a) for a in ('R','L','.','LR','LB','B','D','l','r')]
F.f_load(s[fr]); c0=int(fram[0x84]); had=set()
def watch(f):
    lo=f[:,15]&255; w=(f[:,1]==1136)&(lo>=35)&(lo<=60)&((f[:,4]==0)|(f[:,4]==3))&(f[:,28]!=2)&(f[:,0]<262); o=np.zeros(len(f),bool)
    for i in np.nonzero(w)[0]:
        k=(int(f[i,15])&255,int(f[i,24])&15,int(f[i,0])>>1,int(f[i,2]),int(f[i,4]),int(f[i,31])>>2)
        if k not in had and o.sum()<12: had.add(k); o[i]=True
    return o
def prune(f): y=f[:,1]; return (f[:,11]<c0)|(y>95*16)|(f[:,0]>275)|((y<18*16)&(y>70))|(f[:,0]<150)|(y<16)
out=X.run(s[fr],A,maxf=maxf,k=1,tmax=tm,seed=seed,prune=prune,watch=watch,prefer=lambda g:np.maximum(0,g[:,0]-190)*0.05*(g[:,1]<1330)-np.where((g[:,1]>1136)&(g[:,1]<1340),10,0))
b={}
for T,q,f in X.marks: b.setdefault((int(f[15])&255,int(f[24])&15),[]).append((T,int(f[0])))
for k in sorted(b): print(k,min(b[k]),len(b[k]),end=' | ')
print(); pickle.dump(X.marks,open(f'out/entryb_{fr}_{seed}.pkl','wb')); X.bm.close(); sys.stdout.flush(); os._exit(0)
