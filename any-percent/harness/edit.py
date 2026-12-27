"""edit.py <mv> <control> <ref mv:control:end | pkl:name:idx@mv:control> <next hex> <trig> <seconds> <procs> <tag> [max extra]: makes a known input work from another entry state by small edits (insert, remove, change frames).
Progress = how far along the reference's path he still is at the same screen height and nearly the same x."""
import pickle, multiprocessing as mp, random; from ref import *; from st import snap
a=sys.argv; mv,c=a[1],int(a[2]); tgt,trig=int(a[4],16),int(a[5]); sec,pr,tag=float(a[6]),int(a[7]),a[8]; MXE=int(a[9]) if len(a)>9 else 8
if a[3].startswith('pkl:'): p,m=a[3].split('@'); _,nm,ix=p.split(':'); rm,rc=m.split(':'); rc=int(rc); q=[int(x) for x in pickle.load(open(f'out/{nm}.pkl','rb'))[int(ix)][1]]
else: rm,rc,e=a[3].split(':'); rc,e=int(rc),int(e); q=load(rm)[rc:e]; q+=[0]*(e-rc-len(q))
s0=snap(rm,[rc])[rc]; s=snap(mv,[c])[c]; F.f_load(s0); F.f_dead(); T=[feat().copy()]
for x in q: F.f_frame(x); T.append(feat().copy())
T=np.array(T); N=len(q); F.f_load(s); room=int(fram[0x8a])<<4|int(fram[0x8b]); base=csave(); A=[mask(z) for z in ('R','L','.','LR','RB','LB','B','D','U','DB','UR','UL','DR')]
TOL=float(os.environ.get("TOL","12"))
ST=np.zeros(N+1,bool)
for z in filter(None,os.environ.get('STRICT','').split(',')): u,v=map(int,z.split('-')); ST[u:v+1]=True
def run(p):
    """(reached index, door frame or None)"""
    cload(base); F.f_dead(); i=0; miss=0
    for t,x in enumerate(list(p)+[0,0]):
        F.f_frame(int(x)); m=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x5e] or fram[0x74]==15 or fram[0x84]<4: return i,None
        if fram[0x89]: return (N+1,t+1) if m==tgt and fram[0x89]==trig else (i,None)
        g=feat(); lo,hi=max(0,i-1),min(N,t+4)+1; d=np.abs(T[lo:hi,1]-g[1])+np.abs(T[lo:hi,15]-g[15])*1.0+np.maximum(0,np.abs(T[lo:hi,0]-g[0])-3)*0.5+np.abs(T[lo:hi,2]-g[2])*0.5+np.abs(T[lo:hi,3]-g[3])*0.5
        d=d+np.where((ST[lo:hi])&((g[15]-T[lo:hi,15]>0)|(g[15]-T[lo:hi,15]<-3)|(np.abs(g[3]-T[lo:hi,3])>1)),99,0); k=np.nonzero(d<=TOL)[0]; k=k[k+lo>=t+1-MXE]
        if len(k): i=max(i,lo+int(k[-1])); miss=0
        else:
            miss+=1
            if miss>24: return i,None
    return i,None
INIT=[list(q)]
if os.environ.get('INIT'):
    I=[list(map(int,z)) for z in pickle.load(open(os.environ['INIT'],'rb'))]; I=[(run(z),z) for z in I]; m=max(z[0][0] for z in I); INIT=[z for r,z in I if r[0]==m]; print('init',m,len(INIT))
def mut(p,i,R):
    p=list(p)
    for _ in range(R.choice((1,1,2,3))):
        j=max(0,min(len(p)-1,int(i+R.choice((-1,1))*R.expovariate(1/12)))) ; k=R.random()
        if k<0.3: p[j:j]=[p[j] if R.random()<.5 else R.choice(A)]*R.choice((1,1,2,3))
        elif k<0.55: del p[j:j+R.choice((1,1,2,3))]
        elif k<0.85: n=R.choice((1,1,2,3,5)); p[j:j+n]=[R.choice(A)]*n
        else: j2=max(0,j+R.randint(-6,6)); p[j],p[min(j2,len(p)-1)]=p[min(j2,len(p)-1)],p[j]
    return p[:N+MXE]
FOC=[tuple(map(int,z.split('-'))) for z in filter(None,os.environ.get('FOCUS','').split(','))]
def mutf(p,R):
    p=list(p); lo,hi=R.choice(FOC)
    for _ in range(R.choice((1,1,2,3,4))):
        j=R.randint(lo,hi); k=R.random(); n=R.choice((1,1,2,3,4,6,8))
        if k<0.25: p[j:j]=[R.choice(A)]*R.choice((1,1,2,3))
        elif k<0.55: del p[j:j+R.choice((1,1,2,3,4))]
        elif k<0.75: p[j:j+n]=[R.choice(A)]*n
        elif k<0.9: p[j:j+n]=[x|mask('B') if R.random()<.95 else x for x in p[j:j+n]]
        else: p[j:j+n]=[x&~mask('B') for x in p[j:j+n]]
    return p[:N+MXE]
def work(sd):
    R=random.Random(sd); t0=time.time(); best=list(INIT[sd%len(INIT)]); b=run(best); top=(b,best); n=0; last=0; res={}
    key=lambda b:(b[0],-(b[1] or 999))
    while time.time()-t0<sec:
        p=mutf(best,R) if FOC else mut(best,b[0] if b[0]<N-1 else R.randrange(100,N+MXE) if R.random()<.7 else R.randrange(N),R); r=run(p); n+=1
        if key(r)>=key(b):
            if key(r)>key(b): last=n
            b,best=r,p
            if r[1]: res[r[1]]=p[:r[1]]
        if key(b)>key(top[0]): top=(b,best)
        if n-last>2500: best=list(top[1]) if R.random()<.6 else list(INIT[sd%len(INIT)]); b=run(best); last=n
    return top[0],res,n,top[1]
with mp.get_context('fork').Pool(pr) as P: o=P.map(work,range(pr))
al={}; [al.setdefault(k,v) for _,r,_,_ in o for k,v in r.items()]; print(tag,'best',sorted([x[0] for x in o],key=lambda b:(-b[0],b[1] or 999))[:8],'of',N,sum(x[2] for x in o),'tries')
if os.environ.get('SHOW') or not al:
    b=max((x[0] for x in o),key=lambda b:b[0]); 
    for x in o[:3]:
        F.f_load(s); F.f_dead(); l=[]
        for t,y in enumerate(x[3]):
            F.f_frame(int(y)); g=feat()
            if x[0][0]-8<=t+1<=x[0][0]+16: l.append(f'{t+1}{name(y)}({g[0]},{g[1]} v{g[2]},{g[3]} s{g[15]} st{g[4]} c{g[24]&15})')
        print(' '.join(l))
    print('REF',' '.join(f'{i}{name(q[i-1])}({T[i][0]},{T[i][1]} v{T[i][2]},{T[i][3]} s{T[i][15]} st{T[i][4]} c{T[i][24]&15})' for i in range(o[0][0][0]-8,min(N,o[0][0][0]+16))))
    pickle.dump([x[3] for x in o],open(f'out/edp_{tag}.pkl','wb'))
if al:
    out=[]
    for k in sorted(al): F.f_load(s); F.f_dead(); [F.f_frame(int(x)) for x in al[k]]; out.append((k,tuple(int(x) for x in al[k]),feat().copy()))
    pickle.dump(out,open(f'out/ed_{tag}.pkl','wb')); print([(z[0],z[2][[0,2,32,33,34]].tolist()) for z in out[:4]])
sys.stdout.flush(); os._exit(0)
