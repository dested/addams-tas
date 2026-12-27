"""run5.py <mv> <control> <tag> <procs> [ref mv:control:end:index]: c.5: every run-up with up to two jumps; keeps those that clip into the right wall with the camera at f=1, then plays the reference's input from its clip on"""
import pickle,multiprocessing as mp; from legs import *; from st import snap; from ref import load
mv,c,tag,pr=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]); rm,rc,re_,ri=(sys.argv[5] if len(sys.argv)>5 else 'mv/zc5.txt:5405:5589:75').split(':'); tail=load(rm)[int(rc):int(re_)]; tail+=[0]*(int(re_)-int(rc)-len(tail)); tail=tail[int(ri):]
F.f_load(snap(mv,[c])[c]); F.f_dead(); base=csave(); L,R,N,B=mask('L'),mask('R'),0,mask('B'); FW=set(map(int,os.environ.get('FW','1').split(',')))
def clip(p,out):
    """from here on R until the wall, one tap of L, then nothing"""
    s=csave(); p=list(p); 
    for t in range(6):
        s1=csave(); g=feat()
        if g[2]>=3 or 1:
            F.f_dead(); F.f_frame(L); k=1; y0=0
            while k<24:
                F.f_frame(N); k+=1; g=feat()
                if g[28]==2 and g[4]==0 and g[0]>250: break
            f=int(g[24])&15
            if g[28]==2 and g[4]==0 and g[0]>250: out.append((len(p)+k,f,int(g[0]),int(g[1]),int(g[15]),tuple(p)+(L,)+(N,)*(k-1)))
            cload(s1)
        F.f_dead(); F.f_frame(R); p.append(R)
    cload(s)
DR=mask('DR')
def go(p,out,jumps,tmax=78,duck=None):
    """R from here; at each frame maybe a jump; on the first landing he ducks for some frames"""
    p=list(p)
    while len(p)<tmax:
        g=feat()
        if g[4]==0 and duck is None and len(p)>8:
            for n in (0,2,3,4,5,6,8,11):
                s=csave(); q=list(p)
                for _ in range(n): F.f_frame(DR); q.append(DR)
                go(q,out,jumps,tmax,n); cload(s); F.f_dead()
            return
        if g[0]>=240: clip(p,out); return
        if fram[0x5e]: return
        if jumps and g[4] in (0,3):
            s=csave(); F.f_dead(); F.f_frame(R|B); q=p+[R|B]
            if feat()[4]==1:
                for h in range(1,9):
                    s2=csave(); go(q,out,jumps-1,tmax,duck); cload(s2); F.f_dead(); F.f_frame(R|B); q=q+[R|B]
            cload(s); F.f_dead()
        F.f_frame(R); p.append(R)
def work(j):
    w,first=j; out=[]; cload(base); F.f_dead(); p=[]
    for i in range(w):
        F.f_frame(R); p.append(R)
    F.f_frame(R|B); p.append(R|B)
    for h in range(first): F.f_frame(R|B); p.append(R|B)
    go(p,out,1); return out
jobs=[(w,h) for w in range(0,10) for h in range(1,8)]
with mp.get_context('fork').Pool(pr) as P: o=[z for x in P.imap_unordered(work,jobs) for z in x]
from collections import Counter
print(len(o),'clips; by f',sorted(Counter(z[1] for z in o).items())); o.sort(key=lambda z:z[0]); 
for f in range(6): print('f',f,[(z[0],z[2],z[3],z[4]) for z in o if z[1]==f][:5])
K=[z for z in o if z[1] in FW][:4000]; res=[]
for z in K:
    for sh in range(-3,4):
        q=z[5]+tuple(tail[max(0,sh):] if sh>=0 else [tail[0]]*(-sh)+tail); cload(base); F.f_dead(); m=0
        for i,x in enumerate(q):
            F.f_frame(int(x)); g=feat()
            if fram[0x5e]: break
            if fram[0x89]: res.append((0,i+1,q[:i+1])); break
            m=max(m,int(g[1]))
        else: res.append((1,-m,q))
        if fram[0x5e]: res.append((2,-m,q))
res.sort(key=lambda z:z[:2]); print([(z[0],z[1]) for z in res[:8]]); pickle.dump(o[:20000],open(f'out/run5_{tag}.pkl','wb')); pickle.dump(res[:200],open(f'out/run5r_{tag}.pkl','wb')); sys.stdout.flush(); os._exit(0)
