"""fix.py <mv> <control> <reference: mv:control:leave | pkl:name:idx@mv:control> <next hex> <trig 0/1/2> <seconds> <procs> <tag> [most frames lost, 40]
Repairs a known input after the clock has moved (other enemies in the way): follows it, finds where he is hit, dies or falls behind, and tries small changes just before that spot only.
Progress = the furthest point of the reference's path he has reached; states along the way are kept, so only the part after a change is played."""
import pickle, multiprocessing as mp, random, bisect; from ref import *; from st import snap
a=sys.argv; mv,c=a[1],int(a[2]); tgt,trig=int(a[4],16),int(a[5]); sec,pr,tag=float(a[6]),int(a[7]),a[8]; MXL=int(a[9]) if len(a)>9 else 40
if a[3].startswith('pkl:'): p,m=a[3].split('@'); _,nm,ix=p.split(':'); rm,rc=m.split(':'); rc=int(rc); q=[int(x) for x in pickle.load(open(f'out/{nm}.pkl','rb'))[int(ix)][1]]
else: rm,rc,e=a[3].split(':'); rc,e=int(rc),int(e); q=load(rm)[rc:e]; q+=[0]*(e-rc-len(q))
s0=snap(rm,[rc])[rc]; s=snap(mv,[c])[c]; F.f_load(s0); F.f_dead(); T=[feat().copy()]
for x in q: F.f_frame(x); T.append(feat().copy())
T=np.array(T).astype(int); N=len(q); XR=T[:,0]; YR=T[:,1]; F.f_load(s); room=int(fram[0x8a])<<4|int(fram[0x8b]); hp,cap=int(fram[0xc3]),int(fram[0x84]); base=csave(); CK=12
A=[mask(z) for z in os.environ.get('ACTS','R,RB,.,B,L,LB,DR,LR,U').split(',')]; YW=float(os.environ.get('YW','0'))
TAIL=[mask('UR'),mask('U')]*8
def go(p,CP,j0,LM):
    """plays p from the kept state before frame j0; -> (index reached, frames used, 'door'|'hit'|'behind'|'end')"""
    k=j0//CK; k=min(k,len(CP)-1); st,i,bi=CP[k]; del CP[k+1:]; cload(st); F.f_dead(); t=k*CK; pp=p+TAIL
    while t<len(pp):
        F.f_frame(int(pp[t])); t+=1; m=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x5e] or fram[0x74]==15 or fram[0xc3]<hp or fram[0x84]<cap: return bi,t,'hit'
        if fram[0x89] or m!=room: return (N+1,t,'door') if m==tgt and trig in (0,int(fram[0x89])) else (bi,t,'other door')
        g=feat(); x,y=int(g[0]),int(g[1]); lo=max(0,i-2); hi=min(N,i+9); d=np.abs(XR[lo:hi+1]-x)+YW*np.abs(YR[lo:hi+1]-y); j=lo+int(np.argmin(d)); 
        if d[j-lo]<=24+40*(YW>0): i=max(i,j) if j<=t+2 else i
        bi=max(bi,i)
        if t-i>LM: return bi,t,'behind'
        if t%CK==0 and t//CK==len(CP): CP.append((csave(),i,bi))
    return bi,t,'end'
def work(sd):
    R=random.Random(sd); t0=time.time(); LM=3; p=list(q); CP=[(base,0,0)]; b=go(p,CP,0,LM); bestCP=list(CP); n=0; last=0; back=25.0; res=[]; lg=[(0,b)]
    while time.time()-t0<sec:
        c0=b[1]-1; r=list(p)
        for _ in range(R.choice((1,1,2,2,3))):
            j=max(0,min(len(r)-1,int(c0-R.expovariate(1/back)))) if b[2]!='door' else R.randrange(len(r)); k=R.random(); w=R.choice((1,1,2,3,5,8))
            if k<0.12: r[j:j]=[R.choice(A)]*R.choice((1,1,2))
            elif k<0.22: del r[j:j+R.choice((1,1,2))]
            elif k<0.55: r[j:j+w]=[R.choice(A)]*len(r[j:j+w])
            elif k<0.75: r[j:j+w]=[x|mask('B') for x in r[j:j+w]]
            elif k<0.9: r[j:j+w]=[x&~mask('B') for x in r[j:j+w]]
            else: j2=max(0,j+R.randint(-8,8)); z=r[j:j+w]; del r[j:j+w]; r[j2:j2]=z
        f=next((i for i in range(min(len(r),len(p))) if r[i]!=p[i]),min(len(r),len(p))); CP=list(bestCP[:f//CK+1]); v=go(r,CP,f,LM); n+=1
        better=(v[0]-0.7*v[1]*0>b[0]) if v[2]!='door' or b[2]!='door' else v[1]<=b[1]
        if v[0]==b[0] and v[2]!='door' and v[1]<=b[1] and R.random()<0.5: better=True
        if better:
            if v[0]>b[0] or (v[2]=='door' and v[1]<b[1]): last=n; back=25.0; lg.append((round(time.time()-t0),v))
            p,b,bestCP=r,v,CP
            if v[2]=='door': res.append((v[1],tuple((r+TAIL)[:v[1]])))
        if n-last>400: 
            last=n; back=min(back*1.4,120)
            if b[2]!='door': LM=min(LM+2,MXL); b=go(p,(CP:=[(base,0,0)]),0,LM); bestCP=CP
    return b,res[-5:],n,lg,p
with mp.get_context('fork').Pool(pr) as P: o=P.map(work,range(pr))
res=sorted({z for x in o for z in x[1]},key=lambda z:z[0]); print(tag,'reference',N,'|',' ; '.join(f'{x[0][2]} at {x[0][0]}/{x[0][1]} ({x[2]} tries)' for x in o),'| best',[z[0] for z in res[:3]])
if res:
    out=[]
    for n,z in res[:40]: F.f_load(s); F.f_dead(); [F.f_frame(int(x)) for x in z]; out.append((n,tuple(int(x) for x in z),feat().copy()))
    pickle.dump(out,open(f'out/fix_{tag}.pkl','wb'))
else: print([ (x[3][-6:]) for x in o][:2]); pickle.dump([(len(x[4]),tuple(x[4]),None) for x in o],open(f'out/fixp_{tag}.pkl','wb'))
sys.stdout.flush(); os._exit(0)
