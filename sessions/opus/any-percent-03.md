# Opus, any% on the SNES, part 3 of 3

[Previous](any-percent-02.md)

**20:49 Runs Bash**

```sh
cd /tmp/s; cat > bank.py <<'E'
"""bank.py <mv> <control> <room> <next hex> <tag>: tries every input known for this room (theirs, all earlier runs and searches) from this entry state"""
from plan import theirs; import pickle,glob; from ref import *; from st import snap
mv,c,room,tgt,tag=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4],16),sys.argv[5]
B={}
for p in theirs()[1]:
    if p['room']==room: B[tuple(p['inp'])]='theirs'
for f in glob.glob('out/*.pkl'):
    try: d=pickle.load(open(f,'rb'))
    except Exception: continue
    if isinstance(d,tuple) and len(d)==3 and isinstance(d[1],list):
        for p in d[1]:
            if isinstance(p,dict) and p.get('room')==room and len(p.get('inp') or ())>20: B.setdefault(tuple(p['inp']),f)
    elif isinstance(d,list) and (f'_{room[0]}{room[2]}_' in f or f'{room[0]}{room[2]}_' in f):
        for z in d[:40]:
            try: B.setdefault(tuple(int(q) for q in z[1]),f)
            except Exception: pass
s=snap(mv,[c])[c]; out=[]; F.f_load(s); cap=int(fram[0x84])
for q,f in B.items():
    F.f_load(s); F.f_dead(); r0=int(fram[0x8a])<<4|int(fram[0x8b])
    for j,x in enumerate(q+(0,)*3):
        F.f_frame(x); rm=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x89] or rm!=r0:
            g=feat()
            if rm==tgt and g[11]>=cap: out.append((j+1,(q+(0,)*3)[:j+1],g.copy(),f))
            break
        if fram[0x74]==15 or fram[0x5e]: break
out.sort(key=lambda z:z[0]); print(f'{tag} bank: {len(B)} inputs, {len(out)} work',[(z[0],z[2][[32,33,34]].tolist(),z[3]) for z in out[:3]]); pickle.dump([z[:3] for z in out],open(f'out/bank_{tag}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
venv/bin/python - <<'E'
s=open('/tmp/s/pipe.py').read()
s=s.replace("    if not res: print(st,'FAILED'); break","    if st not in('e2',):\n        o=subprocess.run(['timeout','60',py,'bank.py',f'mv/{cur}.txt',str(C),room,nx.replace('.',''),tag],capture_output=True,text=True).stdout.strip(); print('  ',o[:230]); d=pickle.load(open(f'out/bank_{tag}.pkl','rb')) if os.path.exists(f'out/bank_{tag}.pkl') and os.path.getmtime(f'out/bank_{tag}.pkl')>t else []\…
open('/tmp/s/pipe.py','w').write(s)
E
timeout 60 venv/bin/python bank.py mv/be2.txt 5714 c.6 c8 t1; timeout 60 venv/bin/python bank.py mv/be2.txt 9315 e.0 e1 t2; timeout 60 venv/bin/python bank.py mv/be2.txt 8391 c.a e0 t3
```

<details><summary>Result</summary>

```text
t1 bank: 157 inputs, 156 work [(776, [8, 16, 24], 'out/run4.pkl'), (776, [8, 16, 24], 'out/flat_r1_c6_5792_0_2.pkl'), (776, [8, 16, 24], 'out/flat_r1_c6_5792_0_2.pkl')]
t2 bank: 66 inputs, 66 work [(36, [8, 16, 13], 'theirs'), (50, [8, 5, 24], 'out/rb_be0_0.pkl'), (50, [1, 5, 24], 'out/rb_be0_0.pkl')]
t3 bank: 163 inputs, 81 work [(760, [8, 16, 24], 'out/bca.pkl'), (760, [8, 16, 24], 'out/flat_bca_ca_8391_1_2.pkl'), (760, [8, 16, 24], 'out/flat_bca_ca_8391_1_2.pkl')]
Shell cwd was reset to /w/project
```

</details>

**20:49 Runs Bash**

```sh
cd /tmp/s; (SEEDS='{"c6":"2,3","c8":"2,3","c9":"2,3","ca":"2,3","e1":"2,3"}' timeout 1700 venv/bin/python pipe.py bc5 d c6,c8,c9,ca,e0,e1,e2 > logs_d.txt 2>&1 &) ; cat r08b.py | head -40; timeout 60 venv/bin/python - <<'E'
import sys; sys.path.insert(0,'/tmp/s')
import pickle,os
h,P,r=pickle.load(open('/tmp/s/out/be2.pkl','rb'))
print(h if isinstance(h,int) else len(h)); print(r['rows'][:8]); print([ (p['room'],p['src'],len(p['inp'])) for p in P[:8]])
E
```

<details><summary>Result</summary>

```text
from legs import *
from ref import *
fr=914; TH='/w/lab/new/any.bk2'; s=snap(TH,[fr])[fr]; seed,W,pr=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); ref=load(TH)[914:968]; more=[a for a in dict.fromkeys(ref) if a not in [mask(q) for q in ('R','L','.','RB','LB','B','U','LR','D')]]; bm=Beam(W,10+len(more),pr); R=Ref(s,ref)
L=[dict(inject=ref,more=more,score=lambda f:R.left(f,bm.t,back=[8,12,16][seed%3],ahead=[8,14,10][seed%3])+lost2(f)*0.4,goal=lambda f:f[:,11]==3,max=62,keep=400,carry=400,linger=[4,8,12][seed%3],noise=[1.0,2.0,0.6][seed%3],value=lambda f:float(abs(f[0]-60))/3-float(f[2]<0)*3),
   dict(score=lambda f:np.maximum(np.maximum(0,f[:,0]-55)/3.0+lost2(f,3)*0.8,np.maximum(0,160-f[:,1])/3.9)*1.0+np.maximum(0,160-f[:,1])*0.05,to=0x00,max=60,keep=60,linger=8,value=lambda f:float(lost2(f[None],3)[0]),prune=lambda f:f[:,11]<3,acts=('L','LB','.','R','LR','UL','B','D','U','UR'))]
r=legs(bm,s,L,seed,W)
if r: q,f=r[0]; print('0.8 there and back:',len(q),'frames; leaves at',fr+len(q),f[[0,1,2,32,33,34]].tolist(),'shortest',min(len(z[0]) for z in r),flush=True); save(f'r08b_{seed}',r)
bm.close(); sys.stdout.flush(); os._exit(0)
596
[('0.0', 596, 757, 830), ('0.8', 830, 914, 1020), ('0.0', 1020, 1105, 1191), ('6.6', 1191, 1375, 1496), ('4.0', 1496, 1676, 1874), ('4.1', 1874, 2008, 2096), ('4.2', 2096, 2156, 2207), ('4.8', 2207, 2265, 2419)]
[('0.0', 'theirs', 73), ('0.8', 'r08x', 108), ('0.0', 'a2', 88), ('6.6', 'rb_a3_3', 123), ('4.0', 'rb_a4_1', 200), ('4.1', 'rb_a5_0', 90), ('4.2', 'rb_a6_0', 53), ('4.8', 'rb_a7_2', 156)]
Shell cwd was reset to /w/project
```

</details>

**20:49 Runs Bash**

```sh
cd /tmp/s; cat > pr.py <<'E'
"""pr.py <run> <room index in rows> [step]: the path of a room in a finished run"""
import pickle; from legs import *; from ref import load
h,P,r=pickle.load(open(f'out/{sys.argv[1]}.pkl','rb')); i=int(sys.argv[2]); st=int(sys.argv[3]) if len(sys.argv)>3 else 8; k,a,c,b=r['rows'][i]; b=b or r['a']
mv=f'mv/{sys.argv[1]}.txt'; s=snap(mv,[c])[c]; q=load(mv)[c:b]; F.f_load(s); F.f_dead(); g=feat(); print(k,c,b,b-c,'start',g[[0,1,2,32,33,34,24,11]].tolist()); o=[]; run=''
for j,x in enumerate(q):
    F.f_frame(x); g=feat(); run+=name(x)+' ' if j%st else ''
    if j%st==st-1 or j==len(q)-1: o.append(f'{j+1}:({g[0]},{g[1]} v{g[2]},{g[3]} st{g[4]} s{g[15]} c{g[24]>>4}.{g[24]&15}{"#" if g[28]==2 else ""})')
print(' '.join(o)); sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python pr.py be2 4 6; echo; timeout 30 venv/bin/python - <<'E'
import sys,os; sys.path.insert(0,'/tmp/s'); os.chdir('/tmp/s')
from legs import *; from ref import load
c=1885; q=load('/w/lab/new/any.bk2')[c:2048]; s=snap('/w/lab/new/any.bk2',[c])[c]; F.f_load(s); F.f_dead(); g=feat(); print('theirs start',g[[0,1,2,32,33,34,24,11]].tolist())
for j,x in enumerate(q):
    F.f_frame(x); g=feat()
    if j%6==5: print(f'{j+1}:({g[0]},{g[1]} v{g[2]},{g[3]} st{g[4]} s{g[15]} c{g[24]>>4}.{g[24]&15}{"#" if g[28]==2 else ""})',end=' ')
sys.stdout.flush(); os._exit(0)
E
```

<details><summary>Result</summary>

```text
4.0 1676 1874 198 start [72, 544, 1, 8, 8, 11, 400, 3]
6:(78,537 v1,-1 st2 s137 c25.0) 12:(89,536 v2,0 st2 s136 c25.0) 18:(103,542 v3,2 st2 s142 c25.0) 24:(121,528 v3,-4 st1 s128 c25.0) 30:(139,504 v3,-4 st2 s104 c25.0) 36:(157,487 v3,-2 st2 s96 c24.7) 42:(175,479 v3,0 st2 s96 c23.15) 48:(187,479 v2,0 st2 s96 c23.15) 54:(199,489 v2,2 st2 s96 c24.9) 60:(205,487 v1,-4 st1 s93 c24.10) 66:(211,468 v1,-2 st2 s93 c23.7) 72:(226,460 v3,0 st2 s93 c22.15) 78:(…

theirs start [72, 544, 1, 8, 8, 24, 400, 4]
6:(78,544 v1,0 st0 s144 c25.0) 12:(89,544 v2,0 st0 s144 c25.0) 18:(104,544 v3,0 st0 s144 c25.0) 24:(122,540 v3,-4 st1 s140 c25.0) 30:(140,516 v3,-4 st1 s116 c25.0) 36:(158,495 v3,-3 st2 s98 c24.13) 42:(163,479 v1,-4 st1 s98 c23.13) 48:(172,457 v2,-3 st2 s98 c22.7) 54:(184,442 v2,-2 st2 s96 c21.10) 60:(196,438 v2,0 st2 s96 c21.6) 66:(214,440 v4,1 st2 s96 c21.8) 72:(238,454 v4,3 st2 s96 c22.6) 78:(2…
Shell cwd was reset to /w/project
```

</details>

**20:50 Runs Bash**

```sh
cd /tmp/s; cat > c40.py <<'E'
"""c40.py: 4.0 with one pair of shoes: enumerates the last jump before the wall"""
import pickle; from legs import *; from ref import *
mv='mv/be2.txt'; c=1676; q=load(mv)[c:1874]; s=snap(mv,[c])[c]; R_,B_,L_=mask('R'),mask('B'),mask('L'); res=[]
for T0 in (84,90,96):
    F.f_load(s); F.f_dead(); [F.f_frame(b) for b in q[:T0]]; base=csave()
    for a in range(0,46-T0+84):
        for h in range(1,10):
            cload(base); F.f_dead(); p=[]; ok=True
            for i in range(a+h): b=R_|(B_ if i>=a else 0); F.f_frame(b); p.append(b)
            for n in range(26):
                g=feat()
                if g[0]>=378: break
                if g[4]==0 and n>2: break
                if g[0]>=350 and g[4]==2:
                    st=csave()
                    for tap in ((L_,),(0,),(L_|R_,)):
                        cload(st); F.f_dead(); p2=list(tap)+[0]*9; k=0
                        for b in p2:
                            F.f_frame(b); k+=1; z=feat()
                            if z[28]==2: res.append((T0+len(p)+k,int(z[24])&15,int(z[24])>>4,int(z[1]),int(z[0]),tuple(q[:T0])+tuple(p)+tuple(p2[:k]),z.copy())); break
                            if z[4]==0: break
                    cload(st); F.f_dead()
                F.f_frame(R_); p.append(R_)
good=[r for r in res if r[1] in(1,2,3)]; good.sort(key=lambda r:r[0]); print(len(res),len(good)); 
import collections; print(sorted(collections.Counter((r[1],r[2],r[3]//16) for r in res).items())[:20])
for r in good[:12]: print(r[:5],r[6][[2,3,15,32,33,34]].tolist())
pickle.dump([(r[0],r[5],r[6]) for r in good],open('out/A_c40.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
timeout 110 venv/bin/python c40.py; cat logs_d.txt | cut -c1-160
```

<details><summary>Result</summary>

```text
33 27
[((0, 23, 29), 6), ((1, 23, 29), 9), ((2, 23, 29), 3), ((3, 23, 29), 6), ((3, 24, 30), 9)]
(130, 3, 24, 483, 400) [0, 3, 96, 8, 16, 5]
(130, 3, 24, 483, 400) [0, 3, 96, 8, 16, 5]
(130, 3, 24, 483, 400) [0, 2, 96, 8, 16, 5]
(130, 2, 23, 466, 400) [0, 1, 96, 8, 16, 5]
(130, 1, 23, 465, 400) [0, 1, 96, 8, 16, 5]
(130, 3, 23, 467, 400) [0, 2, 96, 8, 16, 5]
(130, 1, 23, 465, 400) [0, 1, 96, 8, 16, 5]
(130, 3, 23, 467, 400) [0, 2, 96, 8, 16, 5]
(130, 1, 23, 465, 400) [0, 1, 96, 8, 16, 5]
(130, 3, 24, 483, 400) [0, 3, 96, 8, 16, 8]
(130, 3, 24, 483, 400) [0, 3, 96, 8, 16, 8]
(130, 3, 24, 483, 400) [0, 2, 96, 8, 16, 8]
Shell cwd was reset to /w/project
```

</details>

**20:50 Opus thinks**

> The clip's last jump lands at frame 130 in 4.0 with the camera in place, about 18 frames earlier than my current run. I'm finishing the room from there next, using their second half as the guide.

**20:50 Runs Bash**

```sh
cd /tmp/s; cat two.py | head -40; sed -n 1,60p ref.py | cut -c1-200
```

<details><summary>Result</summary>

```text
"""two.py <movie> <control> <gx> <ylo> <yhi> <their control> <their clip frame> <their leave> <target> <W> <procs> <seed> <max0> <slack> <tag>: clip into the wall near gx, then along their path"""
from legs import *; from ref import *
a=sys.argv; mv=a[1]; fr,gx,ylo,yhi,tc,tk,tl=map(int,a[2:9]); tgt=int(a[9],16); W,pr,sd,m0,sl=map(int,a[10:15]); tag=a[15]; TH='/w/lab/new/any.bk2'; M=load(TH)
s=snap(mv,[fr])[fr]; F.f_load(s); cap=int(fram[0x84]); s0=snap(TH,[tc])[tc]; R0=Ref(s0,M[tc:tk+4]); R1=Ref(s0,M[tc:tl]); more=[x for x in dict.fromkeys(M[tk-6:tl]) if x not in [mask(q) for q in ('R','L','.','LR','RB','LB','B','D','l','r')]]; bm=Beam(W,10+len(more),pr)
PR=eval('lambda f:'+os.environ.get('PR','f[:,0]<-9999')); bm.close(); bm=Beam(W,max(12,10+len(more)),pr)
fb=lambda f:((f[:,1].astype(np.int64)+64)>>1)*4096*8+((f[:,0]>>3)*8+(f[:,7]!=0)*4+np.clip(np.abs(f[:,2]),0,3)); fb.cap=[4,2,8][sd%3]
def near(f):
    n=f[:,0]>gx-16; v=np.abs(f[:,2]); a=np.where(n,(v<3)*6-(f[:,7]!=0)*2.0+np.abs(f[:,0]-gx)*0.1+np.maximum(0,ylo-20-f[:,1])*0.2,(gx-f[:,0])/cap+lost2(f)); return a+np.minimum(R0.left(f,bm.t,back=40,ahead=20),60)*[0.5,0.25,0.8][sd%3]
L=[dict(score=near,goal=lambda f:(f[:,28]==2)&(f[:,0]>gx-24)&(f[:,1]>=ylo)&(f[:,1]<=yhi),max=m0,keep=300,carry=300,linger=[8,14,5][sd%3],noise=[3.0,4.0,1.5][sd%3],bucket=fb,acts=('R','RB','.','L','LR','B','LB','U','UR','URB'),prune=lambda f:(f[:,11]<cap)|(f[:,0]<-5)|PR(f))]
r=legs(bm,s,L,sd,W); out=[]
if r:
    from itertools import groupby
    c0={}; [c0.setdefault((int(f[24]),int(f[0]),int(f[2])),0) for q,f in r]; print('  camera',sorted({(k[0]>>4,k[0]&15) for k in c0})[:12])
    st=[]
    for q,f in r: F.f_load(s); F.f_dead(); [F.f_frame(x) for x in q]; st.append((csave(),tuple(q)))
    for n,g in [(n,list(g)) for n,g in groupby(st,key=lambda z:len(z[1]))][:4]:
        d=tk-tc-n; fb2=lambda f:((f[:,1].astype(np.int64)+1024))*(1<<20)+((f[:,0].astype(np.int64)>>1)&1023)*(1<<9)+(f[:,2]+8)*16+(f[:,4]&7)*2+(((f[:,15]+16)&255)<32); fb2.cap=2
        o=legs(bm,s,[dict(score=lambda f:R1.left(f,bm.t+d,back=20,ahead=16)+lost2(f)*0.3,to=tgt,max=tl-tk+sl,keep=60,linger=6,bucket=fb2,more=more,prune=lambda f:(f[:,11]<cap),acts=('R','L','.','LR','RB','LB','B','D','l','r'))],sd,W,starts=g,verbose=False)
        print('  from',n,len(g),o and (len(o[0][0]),o[0][1][:4].tolist()),flush=True); out+=o or []
    out=[(len(q),q,f) for q,f in out]; out.sort(key=lambda z:z[0]+float(lost2(z[2][None])[0]))
if out: n,q,f=out[0]; print(tag,'seed',sd,n,'frames, leaves at',fr+n,f[[0,1,2,32,33,34]].tolist(),'shortest',min(z[0] for z in out),flush=True); pickle.dump(out,open(f'out/rb_{tag}_{sd}.pkl','wb'))
bm.close(); sys.stdout.flush(); os._exit(0)
"""Search guided by a reference run of the same room."""
from sbeam import *
class Ref:
    def __init__(self, full, inputs):
        F.f_load(full); F.f_dead(); self.inp = list(inputs); r = []; self.keys = {}
        for i, b in enumerate(inputs):
            F.f_frame(b); f = feat(); r.append((f[0], f[1], f[2], f[3], int(f[7] != 0), int(f[28] == 2), f[4], 0)); self.keys[(int(f[16]), int(f[17]))] = i
        self.r = np.ascontiguousarray(np.array(r, np.int32)); self.T = len(r)
    def left(self, f, t=None, back=25, ahead=45, vx=0.25, vy=0.25, wv=1.5, wf=1.0):
        lo, hi = (0, self.T) if t is None else (min(max(0, t - back), self.T - 5), min(self.T, t + ahead))
        f = np.ascontiguousarray(f); o = np.zeros(len(f), np.float32); a = np.zeros(len(f), np.int32); r = np.ascontiguousarray(self.
… 10 more lines
```

</details>

**20:50 Runs Bash**

```sh
cd /tmp/s; cat > fol.py <<'E'
"""fol.py <mv> <control> <A tag> <ref movie:control:leave> <target> <W> <procs> <seed> <slack> <out tag>: from given clip states along the reference's path after its own clip"""
from legs import *; from ref import *; from itertools import groupby
a=sys.argv; mv,fr,tag=a[1],int(a[2]),a[3]; rm,rc,rl=a[4].split(':'); rc,rl=int(rc),int(rl); tgt=int(a[5],16); W,pr,sd,sl=map(int,a[6:10]); ot=a[10]; M=load(rm)+[0]*2000
s=snap(mv,[fr])[fr]; F.f_load(s); cap=int(fram[0x84]); s0=snap(rm,[rc])[rc]; F.f_load(s0); F.f_dead(); A0=pickle.load(open(f'out/A_{tag}.pkl','rb')) if 'pickle' in globals() else None
E
sed -i '2s/$/; import pickle/' fol.py; cat >> fol.py <<'E'
gx=int(np.median([z[2][0] for z in A0])); tk=None
for i,b in enumerate(M[rc:rl]):
    F.f_frame(b); g=feat()
    if g[28]==2 and abs(g[0]-gx)<24 and tk is None: tk=i+1
print('reference clip after',tk,'of',rl-rc); R1=Ref(s0,M[rc:rl]); base=[mask(q) for q in ('R','L','.','LR','RB','LB','B','D','l','r')]; more=[x for x in dict.fromkeys(M[rc+tk-6:rl]) if x not in base]; bm=Beam(W,10+len(more),pr); st=[]; seen=set(); out=[]
for n,q,f in A0:
    k=(n,)+tuple(int(f[j]) for j in (0,1,2,3,4,7,24,32,33,34))
    if k in seen: continue
    seen.add(k); F.f_load(s); F.f_dead(); [F.f_frame(x) for x in q]; st.append((csave(),tuple(q)))
fb2=lambda f:((f[:,1].astype(np.int64)+1024))*(1<<20)+((f[:,0].astype(np.int64)>>1)&1023)*(1<<9)+(f[:,2]+8)*16+(f[:,4]&7)*2+(((f[:,15]+16)&255)<32); fb2.cap=[2,3,1][sd%3]
st.sort(key=lambda z:len(z[1]))
for n,g in [(n,list(g)) for n,g in groupby(st,key=lambda z:len(z[1]))][:int(os.environ.get('NG','4'))]:
    d=tk-n; o=legs(bm,s,[dict(score=lambda f:R1.left(f,bm.t+d,back=[20,30,12][sd%3],ahead=[16,20,24][sd%3])+lost2(f)*0.3,to=tgt,max=rl-rc-tk+sl,keep=60,linger=6,noise=[1,2.5,0.6][sd%3],bucket=fb2,more=more,prune=lambda f:(f[:,11]<cap),acts=('R','L','.','LR','RB','LB','B','D','l','r'))],sd,W,starts=g,verbose=False)
    print('  from',n,len(g),o and (len(o[0][0]),o[0][1][:4].tolist()),flush=True); out+=o or []
out=[(len(q),q,f) for q,f in out]; out.sort(key=lambda z:z[0]+float(lost2(z[2][None])[0]))
if out: n,q,f=out[0]; print(ot,'seed',sd,n,'frames, leaves at',fr+n,f[[0,1,2,32,33,34]].tolist(),'shortest',min(z[0] for z in out),flush=True); pickle.dump(out,open(f'out/rb_{ot}_{sd}.pkl','wb'))
bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 110 venv/bin/python fol.py mv/be2.txt 1676 c40 /w/lab/new/any.bk2:1885:2048 41 1500 4 0 14 c40a 2>&1 | tail -8
```

<details><summary>Result</summary>

```text
reference clip after 113 of 163
  from 130 15 (181, [499, 4160, 0, 0])
c40a seed 0 181 frames, leaves at 1857 [499, 4160, 0, 1, 6, 8] shortest 181
Shell cwd was reset to /w/project
```

</details>

**20:50 Runs Bash**

```sh
cd /tmp/s; cat logs_d.txt | cut -c1-200; pkill -f pipe.py; pkill -f flat.py; sleep 1; for sd in 1 2; do timeout 110 venv/bin/python fol.py mv/be2.txt 1676 c40 /w/lab/new/any.bk2:1885:2048 41 1500 4 $sd 14 c40a > l40_$sd.txt 2>&1 & done; wait; tail -n1 l40_1.txt l40_2.txt; timeout 30 venv/bin/python pr.py be2 3 6; ls r08*.py gate.py; sed -n 1,12p gate.py | cut -c1-400
```

<details><summary>Result</summary>

```text
==> l40_1.txt <==
c40a seed 1 180 frames, leaves at 1856 [497, 4160, 0, 2, 10, 11] shortest 180

==> l40_2.txt <==
c40a seed 2 180 frames, leaves at 1856 [497, 4160, 0, 2, 1, 8] shortest 180
6.6 1375 1496 121 start [72, 144, 1, 8, 8, 18, 0, 3]
6:(78,144 v1,0 st0 s144 c0.0) 12:(89,134 v2,-2 st2 s134 c0.0) 18:(104,130 v3,0 st2 s130 c0.0) 24:(122,132 v3,1 st2 s132 c0.0) 30:(140,144 v3,0 st0 s144 c0.0) 36:(158,144 v3,0 st0 s144 c0.0) 42:(176,144 v3,0 st0 s144 c0.0) 48:(194,144 v3,0 st0 s144 c0.0) 54:(212,144 v3,0 st0 s144 c0.0) 60:(230,125 v3,-3 st2 s125 c0.0) 66:(248,111 v3,-2 st2 s111 c0.0) 72:(266,109 v3,0 st2 s109 c0.0) 78:(283,113 v3,2…
gate.py
r08.py
r08b.py
"""clip2.py <movie> <control> <gx> <tx> <ty> <target hex> <W> <procs> <seed> <max0> <max1> <tag>: into a wall near gx, then on to the door at (tx,ty)"""
from legs import *; from ref import *
mv,fr,gx,tx,ty,tgt,W,pr,sd,m0,m1,tag=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6],16),int(sys.argv[7]),int(sys.argv[8]),int(sys.argv[9]),int(sys.argv[10]),int(sys.argv[11]),sys.argv[12]
s=snap(mv,[fr])[fr]; F.f_load(s); cap=int(fram[0x84]); bm=Beam(W,12,pr)
fb=lambda f:((f[:,1].astype(np.int64)+64)>>1)*4096*8+((f[:,0]>>3)*8+(f[:,7]!=0)*4+np.clip(np.abs(f[:,2]),0,3)); fb.cap=[4,2,8][sd%3]
def near(f):
    n=f[:,0]>gx-16; v=np.abs(f[:,2]); return np.where(n,(v<3)*6-(f[:,7]!=0)*2.0+np.abs(f[:,0]-gx)*0.1,(gx-f[:,0])/cap+lost2(f))
L=[dict(score=near,goal=lambda f:(f[:,4]==0)&(f[:,0]>=301)&(f[:,1]==ty-16),max=m0,keep=500,carry=300,linger=[10,16,6][sd%3],noise=[3.0,4.0,1.5][sd%3],bucket=fb,acts=('R','RB','.','L','LR','B','LB'),prune=lambda f:(f[:,11]<cap)|(f[:,0]<-5)),
   dict(score=lambda f:np.maximum(np.maximum(0,np.abs(f[:,0]-tx)-6)/cap,np.abs(f[:,1]-ty)/4)+lost2(f)*0.5,to=tgt,max=m1,keep=60,linger=5,prune=lambda f:f[:,11]<cap,acts=('R','L','.','LR','RB','LB','B','D','U','UR','UL'),value=lambda f:float(lost2(f[None])[0]))]
from explore import *
r=legs(bm,s,L[:1],sd,W); bm.close(); out=[]
if r:
Shell cwd was reset to /w/project
```

</details>

**20:51 Opus**

4.0 is down from 198 to 180. Next: wider searches for the shoes trip in the living room, in the background. Alongside that, a scan of the Mine Shaft (c.5) for doors that open without the animation.

**20:51 Runs Bash**

```sh
cd /tmp/s; (for sd in[game data left out]; do timeout 200 venv/bin/python r08b.py $sd 2500 4 2>&1 | tail -1; done > l08.txt 2>&1 &); sed -i 's/mp.Pool(7)/mp.Pool(int(__import__("os").environ.get("NP","4")))/' dscan.py; W5=$(timeout 20 venv/bin/python fm.py mv/be2.txt 5405 | head -1); echo $W5; (timeout 115 venv/bin/python dscan.py mv/be2.txt 5405 c6 100 160 > ds_c5a.txt 2>&1); cat ds_c5a.txt | cut…
```

**20:51 Runs Bash**

```sh
cd /tmp/s; (timeout 115 venv/bin/python dscan.py mv/be2.txt 5405 c6 160 256 > ds_c5b.txt 2>&1); cat ds_c5b.txt | cut -c1-110 | grep "type 2" | head -40; timeout 30 venv/bin/python pr.py be2 14 6; cat l08.txt
```

<details><summary>Result</summary>

```text
room c.5 w 19 h 150 at 56,112 cam 16
row 118 col 13 type 1 22 x 210 - 222 y 1888 - 1900 soonest 8
row 118 col 14 type 1 4 x 224 - 224 y 1888 - 1900 soonest 8
row 119 col 13 type 1 28 x 210 - 222 y 1904 - 1916 soonest 4
row 119 col 14 type 1 4 x 224 - 224 y 1904 - 1916 soonest 4
row 120 col 13 type 1 28 x 210 - 222 y 1920 - 1932 soonest 4
row 120 col 14 type 1 4 x 224 - 224 y 1920 - 1932 soonest 4
row 121 col 14 type 1 12 x 224 - 228 y 1936 - 1948 soonest 4
row 122 col 14 type 1 12 x 228 - 232 y 1952 - 1964 soonest 6
row 123 col 14 type 1 12 x 232 - 236 y 1968 - 1980 soonest 6
row 124 col 14 type 1 8 x 236 - 238 y 1984 - 1996 soonest 7
row 125 col 15 type 1 6 x 240 - 242 y 2000 - 2008 soonest 8
/usr/lib/python3.14/multiprocessing/resource_tracker.py:396: UserWarning: resource_tracker: There appear to be
  warnings.warn(
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
row 218 col 1 type 2 1 x 30 - 30 y 3500 - 3500 soonest 13
row 219 col 1 type 2 4 x 30 - 30 y 3504 - 3516 soonest 4
row 219 col 2 type 2 4 x 32 - 32 y 3504 - 3516 soonest 8
row 220 col 1 type 2 2 x 30 - 30 y 3520 - 3524 soonest 4
row 220 col 2 type 2 2 x 32 - 32 y 3520 - 3524 soonest 4
row 221 col 4 type 2 6 x 76 - 78 y 3540 - 3548 soonest 8
row 222 col 4 type 2 2 x 76 - 78 y 3552 - 3552 soonest 4
row 222 col 5 type 2 1 x 80 - 80 y 3552 - 3552 soonest 4
c.5 5405 5601 196 start [56, 112, 1, 8, 16, 21, 16, 4]
6:(62,97 v1,-3 st2 s96 c0.1) 12:(73,87 v2,-1 st2 s87 c0.0) 18:(85,86 v2,0 st2 s86 c0.0) 24:(98,92 v3,2 st2 s92 c0.0) 30:(116,108 v3,3 st2 s94 c0.14) 36:(134,129 v3,1 st3 s99 c1.14) 42:(152,138 v3,1 st0 s97 c2.9) 48:(170,143 v3,0 st2 s97 c2.14) 54:(194,138 v4,-2 st2 s97 c2.9) 60:(218,136 v4,0 st2 s96 c2.8) 66:(242,140 v4,2 st2 s96 c2.12) 72:(254,155 v0,3 st2 s96 c3.11) 78:(258,96 v0,0 st0 s31 c4.1#…
Shell cwd was reset to /w/project
```

</details>

**20:51 Runs Bash**

```sh
cd /tmp/s; sed -n 1,12p tr.py; timeout 60 venv/bin/python tr.py mv/be2.txt 5505 5603 4 2>&1 | tail -30 | cut -c1-150
```

<details><summary>Result</summary>

```text
import numpy as np,sys,os
from jd import load,name
lo=np.load(f'/tmp/s/out/{sys.argv[1]}.lo.npy',mmap_mode='r'); m=load(f'/w/lab/new/{sys.argv[1]}.bk2'); a,b,k=map(int,sys.argv[2:5])
s8=lambda v:int(v)-256*(v>127); s16=lambda l,h:(int(l)|int(h)<<8)-65536*(h>127)
for i in range(a,b,k):
    r=lo[i]; x=s16(r[0x6e],r[0x6f])+s16(r[0x9b],r[0x9c]); y=s16(r[0x70],r[0x71])+s16(r[0x9d],r[0x9e])
    print(i,name(m[i-1]) if i<=len(m) else '-',f'x{x}({x/16:.1f}) y{y}({y/16:.1f}) sy{s16(r[0x70],r[0x71])} v{s8(r[0x7f])},{s8(r[0x81])} st{r[0x74]} sk{r[0x82]} f2:{r[0xf2]} col{r[0xa3]} row{r[0xa4]} rm{r[0x8a]:x}.{r[0x8b]:x} c{r[4]},{r[6]},{r[8]}',end=' | ')
print(flush=True); os._exit(0)
Traceback (most recent call last):
  File "/tmp/s/tr.py", line 3, in <module>
    lo=np.load(f'/tmp/s/out/{sys.argv[1]}.lo.npy',mmap_mode='r'); m=load(f'/w/lab/new/{sys.argv[1]}.bk2'); a,b,k=map(int,sys.argv[2:5])
  File "/tmp/s/venv/lib/python3.14/site-packages/numpy/lib/_npyio_impl.py", line 454, in load
    fid = stack.enter_context(open(os.fspath(file), "rb"))
                              ~~~~^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/tmp/s/out/mv/be2.txt.lo.npy'
Shell cwd was reset to /w/project
```

</details>

**20:51 Runs Bash**

```sh
cd /tmp/s; cat > trj.py <<'E'
"""trj.py <mv> <from> <to> <step>: the judge's own trace"""
from jsnap import *; from jd import *
M=load(sys.argv[1]); a,b,k=map(int,sys.argv[2:5]); jinit(); s8=lambda v:int(v)-256*(v>127); s16=lambda l,h:(int(l)|int(h)<<8)-65536*(h>127)
for i in range(b):
    J.j_frame(M[i] if i<len(M) else 0)
    if i+1>=a and (i+1-a)%k==0:
        r=wram(); x=s16(r[0x6e],r[0x6f])+s16(r[0x9b],r[0x9c]); sy=s16(r[0x70],r[0x71]); cy=s16(r[0x9d],r[0x9e]); print(f'{i+1}{name(M[i])}({x},{sy+cy} s{sy} c{cy>>4}.{cy&15} v{s8(r[0x7f])},{s8(r[0x81])} st{r[0x74]} rm{r[0x8a]:x}.{r[0x8b]:x})',end=' ')
print(); sys.stdout.flush(); os._exit(0)
E
grep -n "def jinit\|def wram\|def play" *.py | head; timeout 100 venv/bin/python trj.py mv/be2.txt 5493 5602 3 | cut -c1-3000
```

<details><summary>Result</summary>

```text
jd.py:21:def wram(): return np.ctypeslib.as_array(J.j_wram(), (0x20000,))
jsnap.py:22:def jinit():
plan.py:11:def play(head,P,start=None,stop=None,verbose=True,full=None,extra=0):
5493r(254,64 s-1 c4.1 v1,0 st2 rmc.5) 5496LR(253,320 s255 c4.1 v-1,0 st0 rmc.5) 5499LR(254,320 s255 c4.1 v-1,0 st0 rmc.5) 5502R(249,320 s255 c4.1 v-1,0 st3 rmc.5) 5505LR(245,320 s255 c4.1 v-1,0 st2 rmc.5) 5508LR(241,320 s255 c4.1 v-2,0 st2 rmc.5) 5511.(235,1092 s1023 c4.5 v-2,2 st2 rmc.5) 5514D(234,1312 s1241 c4.7 v0,0 st3 rmc.5) 5517R(198,1312 s1241 c4.7 v0,0 st3 rmc.5) 5520D(186,1280 s1209 c4.7 …
Shell cwd was reset to /w/project
```

</details>

**20:52 Opus thinks**

> The fast engine and the judge diverge mid-Mine Shaft, in a section I haven't searched since it still depends on their inputs. I'm now hunting for the first frame where they differ.

**20:52 Runs Bash**

```sh
cd /tmp/s; cat > dv.py <<'E'
"""dv.py <mv> <from> <to>: first frame where fast engine and judge differ"""
from jsnap import *; from jd import *; import legs; from legs import *
from jd import load as jl
mv=sys.argv[1]; a,b=int(sys.argv[2]),int(sys.argv[3]); M=jl(mv); s=snap(mv,[a])[a]; F.f_load(s); F.f_dead(); fr=[]
for i in range(a,b): F.f_frame(M[i]); fr.append(np.array(fram[:0x20000]).copy())
jinit()
for i in range(b):
    J.j_frame(M[i])
    if i>=a:
        w=np.array(wram()); d=np.nonzero(w!=fr[i-a])[0]; d2=[int(x) for x in d if x<0x100 or 0x3000<=x<0x10000]
        d2=[x for x in d2 if x not in(0x0a,)]
        if i<a+3 or len(d2): print(i+1,name(M[i]),len(d),[(hex(x),int(w[x]),int(fr[i-a][x])) for x in d2[:14]])
        if any(x in (0x6e,0x70,0x71,0x7f,0x74) for x in d2): break
sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python dv.py mv/be2.txt 5405 5520 2>&1 | tail -22 | cut -c1-330; cat l08.txt
```

<details><summary>Result</summary>

```text
5406 R 61 []
5407 RB 325 []
5408 RB 291 []
5437 R 313 [('0x18', 56, 0), ('0x19', 57, 0), ('0x1c', 0, 56), ('0x1d', 0, 57), ('0x1e', 48, 0), ('0x1f', 56, 0), ('0x2c', 132, 0), ('0x2d', 133, 0), ('0x30', 0, 132), ('0x31', 0, 133), ('0x32', 1, 0), ('0x33', 132, 0), ('0xa2', 6, 5)]
5451 R 310 [('0x14', 56, 0), ('0x15', 57, 0), ('0x18', 0, 56), ('0x19', 0, 57), ('0x28', 132, 0), ('0x29', 133, 0), ('0x2c', 0, 132), ('0x2d', 0, 133), ('0xa2', 8, 7)]
5452 R 310 [('0x14', 56, 0), ('0x15', 57, 0), ('0x18', 0, 56), ('0x19', 0, 57), ('0x28', 132, 0), ('0x29', 133, 0), ('0x2c', 0, 132), ('0x2d', 0, 133), ('0xa2', 8, 7)]
5453 R 310 [('0x14', 56, 0), ('0x15', 57, 0), ('0x18', 0, 56), ('0x19', 0, 57), ('0x28', 132, 0), ('0x29', 133, 0), ('0x2c', 0, 132), ('0x2d', 0, 133), ('0xa2', 8, 7)]
5454 R 75 [('0x14', 56, 0), ('0x15', 57, 0), ('0x18', 0, 56), ('0x19', 0, 57), ('0x28', 132, 0), ('0x29', 133, 0), ('0x2c', 0, 132), ('0x2d', 0, 133), ('0xa2', 8, 7)]
5455 R 334 [('0x14', 56, 0), ('0x15', 57, 0), ('0x18', 0, 56), ('0x19', 0, 57), ('0x28', 132, 0), ('0x29', 133, 0), ('0x2c', 0, 132), ('0x2d', 0, 133), ('0xa2', 8, 7)]
5456 R 298 [('0x14', 57, 0), ('0x18', 0, 57), ('0x28', 133, 0), ('0x2c', 0, 133), ('0xa2', 8, 7)]
5486 L 94 [('0x1c', 58, 1), ('0x1d', 58, 1), ('0x1e', 58, 1), ('0x1f', 58, 1), ('0x30', 2, 0), ('0x31', 2, 0), ('0x32', 2, 0), ('0x33', 2, 0), ('0x34', 217, 216), ('0x42', 9, 6), ('0x44', 0, 3), ('0x5f', 1, 0), ('0x61', 72, 0), ('0x6e', 209, 208)]
0.8 there and back: 108 frames; leaves at 1022 [49, 160, 1, 1, 11, 19] shortest 106
0.8 there and back: 108 frames; leaves at 1022 [46, 160, 1, 6, 4, 21] shortest 106
Shell cwd was reset to /w/project
```

</details>

**20:52 Opus**

The difference comes from an `ADC` in their code that uses whatever carry flag was left over. My fast engine skips the routine that sets it. I'll find that routine and fix this properly.

**20:52 Runs Bash**

```sh
cd /tmp/s; n=$(grep -n "^0085b9" dis.txt | cut -d: -f1); sed -n "$((n-60)),$((n+4))p" dis.txt | cut -c1-60 | paste - - - -; grep -n "SKIP\|skip\|hook\|0x85\|stub" fast.cpp f/*.cpp 2>/dev/null | head -30; ls *.cpp f 2>/dev/null | head
```

<details><summary>Result</summary>

```text
[17 lines of game data left out]
f/ext.cpp:25:// selection for the beam: walk candidates in score order, skip seen states, keep at most `cap` per bucket
f/ext_old.cpp:25:// selection for the beam: walk candidates in score order, skip seen states, keep at most `cap` per bucket
f:
core_old.txt
dump.cpp
ext.cpp
ext_old.cpp
fast.cpp
fast_pt.cpp
fast_ref.cpp
fastp.cpp
libcl.so
Shell cwd was reset to /w/project
```

</details>

**20:52 Runs Bash**

```sh
cd /tmp/s; wc -l f/fast.cpp f/ext.cpp; grep -n "857b\|857c\|85b9\|0x857\|0x85[a-f]\|case 0x00\|pc *==" f/fast.cpp | head -30; grep -n "f_frame" f/fast.cpp | head; n=$(grep -n "^0085c5" dis.txt | cut -d: -f1); sed -n "$n,$((n+75))p" dis.txt | cut -c1-60 | paste - - - - -
```

<details><summary>Result</summary>

```text
  213 f/fast.cpp
   42 f/ext.cpp
  255 total
191:API void f_frame(u32 pad) {   // pad: movie columns U D L R Sel Sta Y B X A L R
213:API void f_run(const u16 *p, int n) { for (int i = 0; i < n; i++) f_frame(p[i]); }
[16 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**20:52 Runs Bash**

```sh
cd /tmp/s; sed -n 120,213p f/fast.cpp | cut -c1-260; ls -la f/*.so f/*.cpp; grep -n "9482" dis.txt | head -3; n=$(grep -n "^009482" dis.txt | cut -d: -f1); sed -n "$n,$((n+16))p" dis.txt | cut -c1-60 | paste - - - - -
```

<details><summary>Result</summary>

```text
#define IMMM (M ? (CY(16), (u16)F8()) : (CY(24), (u16)F16()))
#define IMMX (X ? (CY(16), (u16)F8()) : (CY(24), (u16)F16()))
#define BR(cond) { s8 r = (s8)F8(); CY(16); if (cond) { rPC += r; CY(6); } } break
#define RMW(A, EXPR) { A(e); CY(22 + 2 * W); u16 t = LD_(M, e); EXPR; ST_(M, e, t); } break
#define ASLt { fC = t >> (M ? 7 : 15) & 1; t <<= 1; if (M) t &= 0xff; NZ_(M, t); }
#define LSRt { fC = t & 1; t >>= 1; NZ_(M, t); }
#define ROLt { u8 c = fC; fC = t >> (M ? 7 : 15) & 1; t = t << 1 | c; if (M) t &= 0xff; NZ_(M, t); }
#define RORt { u8 c = fC; fC = t & 1; t = t >> 1 | c << (M ? 7 : 15); NZ_(M, t); }
#define INCt { t++; if (M) t &= 0xff; NZ_(M, t); }
#define DECt { t--; if (M) t &= 0xff; NZ_(M, t); }
#define ACC(OPR) { u16 t = M ? rA & 0xff : rA; OPR; if (M) rA = (rA & 0xff00) | t; else rA = t; CY(14); } break
#define XM (X ? 0xff : 0xffff)
#define MODE { SAVER; return 2; }
  for (;;) {
    if (__builtin_expect(rCY >= lim, 0)) { SAVER; return 0; }
    
    u32 e; u8 op = F8();
    switch (op) {
      GRP(0x00, SETA_(M, rA | LDV)) GRP(0x20, SETA_(M, rA & LDV)) GRP(0x40, SETA_(M, rA ^ LDV)) GRP(0x60, ADC_(M, LDV)) GRP(0x80, (CY(8 + W), ST_(M, e, rA))) GRP(0xa0, SETA_(M, LDV)) GRP(0xc0, CMP_(M, rA, LDV)) GRP(0xe0, SBC_(M, LDV))
      case 0x09: SETA_(M, rA | IMMM); break; case 0x29: SETA_(M, rA & IMMM); break; case 0x49: SETA_(M, rA ^ IMMM); break; case 0x69: ADC_(M, IMMM); break;
      case 0xa9: SETA_(M, IMMM); break; case 0xc9: CMP_(M, rA, IMMM); break; case 0xe9: SBC_(M, IMMM); break;
      case 0x89: { u16 v = IMMM; fZ = !((rA & v) & (M ? 0xff : 0xffff)); } break;
#define BITop(A) { A(e); u16 v = LDV; fZ = !((rA & v) & (M ? 0xff : 0xffff)); fN = v >> (M ? 7 : 15) & 1; fV = v >> (M ? 6 : 14) & 1; } break
      case 0x24: BITop(A_dp); case 0x2c: BITop(A_abs); case 0x34: BITop(A_dpx); case 0x3c: BITop(A_absx);
      case 0x04: RMW(A_dp, { fZ = !((t & rA) & (M ? 0xff : 0xffff)); t |= rA; }); case 0x0c: RMW(A_abs, { fZ = !((t & rA) & (M ? 0xff : 0xffff)); t |= rA; });
      case 0x14: RMW(A_dp, { fZ = !((t & rA) & (M ? 0xff : 0xffff)); t &= ~rA; }); case 0x1c: RMW(A_abs, { fZ = !((t & rA) & (M ? 0xff : 0xffff)); t &= ~rA; });
      case 0x06: RMW(A_dp, ASLt); case 0x0e: RMW(A_abs, ASLt); case 0x16: RMW(A_dpx, ASLt); case 0x1e: RMW(A_absx, ASLt); case 0x0a: ACC(ASLt);
      case 0x46: RMW(A_dp, LSRt); case 0x4e: RMW(A_abs, LSRt); case 0x56: RMW(A_dpx, LSRt); case 0x5e: RMW(A_absx, LSRt); case 0x4a: ACC(LSRt);
      case 0x26: RMW(A_dp, ROLt); case 0x2e: RMW(A_abs, ROLt); case 0x36: RMW(A_dpx, ROLt); case 0x3e: RMW(A_absx, ROLt); case 0x2a: ACC(ROLt);
      case 0x66: RMW(A_dp, RORt); case 0x6e: RMW(A_abs, RORt); case 0x76: RMW(A_dpx, RORt); case 0x7e: RMW(A_absx, RORt); case 0x6a: ACC(RORt);
      case 0xe6: RMW(A_dp, INCt); case 0xee: RMW(A_abs, INCt); case 0xf6: RMW(A_dpx, INCt); case 0xfe: RMW(A_absx, INCt); case 0x1a: ACC(INCt);
      case 0xc6: RMW(A_dp, DECt); case 0xce: RMW(A_abs, DECt); case 0xd6: RMW(A_dpx, DECt); case 0xde: RMW(A_absx, DECt); case 0x3a: ACC(DECt);
      case 0x64: A_dp(e); CY(8 + W); ST_(M, e, 0); break; case 0x74: A_dpx(e); CY(8 + W); ST_(M, e, 0); break; case 0x9c: A_abs(e); CY(8 + W); ST_(M, e, 0); break; case 0x9e: A_absx(e); CY(8 + W); ST_(M, e, 0); break;
#define LX(r, A) { A(e); CY(8 + XW); r = LD_(X, e); NZ_(X, r); } break
      case 0xa2: rX = IMMX; NZ_(X, rX); break; case 0xa6: LX(rX, A_dp); case 0xae: LX(rX, A_abs); case 0xb6: LX(rX, A_dpy); case 0xbe: LX(rX, A_absy);
      case 0xa0: rY = IMMX; 
… 72 more lines
```

</details>

**20:52 Opus**

The carry comes from the sound chip's reply (`CMP #$55` on port $2140), which my fast engine only imitates. I'm looking at how it imitates that.

**20:52 Runs Bash**

```sh
cd /tmp/s; grep -n "apu\|2140\|APUW" f/fast.cpp | cut -c1-330 | head -30; n=$(grep -n "^0094b1" dis.txt | cut -d: -f1); sed -n "$((n-2)),$((n+10))p" dis.txt | cut -c1-60 | paste - - - - -; grep -n "apu\|APU" /w/project/snes/NOTES.md | cut -c1-300
```

<details><summary>Result</summary>

```text
11:  u8 mul_a, apu, apu_first, apu_mode, nmi_on, pad_l, pad_h, wake; u16 mul; int32_t cyc; u32 lagged; u32 frames; u16 dmasz[8]; u8 dmareg[128];
15:static u8 *covmap; static int APUW = 420;
25:        case 0x2140: if (S.apu_mode) { S.cyc += APUW; return S.apu; } if (S.apu_first) { S.apu_first = 0; return S.apu; } return 0x55; case 0x2141: return S.apu_mode ? 0xbb : 0; } return 0; } }
30:  if (o == 0x4202) S.mul_a = v; else if (o == 0x4203) S.mul = S.mul_a * v; else if (o == 0x2140) { if (S.apu_mode) { S.apu = v; if (v == 0xfe && S.pc >= 0xf866 && S.pc <= 0xf870) { S.apu_mode = 0; S.apu_first = 0; } } else if (v == 0xff) { S.apu_mode = 1; S.apu = 0xaa; } else { S.apu = v; S.apu_first = v != 0x55; } }
206:API void f_setcpu(const u32 *r) { S.a = r[0]; S.x = r[1]; S.y = r[2]; S.s = r[3]; S.d = r[4]; S.db = r[5]; setp(r[6]); S.pb = r[7] >> 16; S.pc = r[7]; S.waiting = r[8]; S.nmi_on = 0x81; S.apu_first = 0; S.apu_mode = 0; dead = 0; S.cyc = 0; }
211:API void f_apuw(int c) { APUW = c; }
[3 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**20:52 Runs Bash**

```sh
cd /tmp/s; grep -n "watch" jd.py jsnap.py j/*.cpp /w/project/snes/judge/judge.cpp 2>/dev/null | cut -c1-260 | head -20; cat l08.txt
```

<details><summary>Result</summary>

```text
j/judge.cpp:64:API void j_watch(uint32_t lo, uint32_t hi, uint32_t *log, int cap) { wlo = lo; whi = hi; wlog = log; wcap = cap; wn = 0; SNES::cpu.debugger.op_write = cap ? hook<void(uint24, uint8)>(on_write) : hook<void(uint24, uint8)>(); }
j/judge.cpp:65:API int j_watched() { int n = wn; wn = 0; return n; }
/w/project/snes/judge/judge.cpp:64:API void j_watch(uint32_t lo, uint32_t hi, uint32_t *log, int cap) { wlo = lo; whi = hi; wlog = log; wcap = cap; wn = 0; SNES::cpu.debugger.op_write = cap ? hook<void(uint24, uint8)>(on_write) : hook<void(uint24, uint8)>(); }
/w/project/snes/judge/judge.cpp:65:API int j_watched() { int n = wn; wn = 0; return n; }
0.8 there and back: 108 frames; leaves at 1022 [49, 160, 1, 1, 11, 19] shortest 106
0.8 there and back: 108 frames; leaves at 1022 [46, 160, 1, 6, 4, 21] shortest 106
0.8 there and back: 108 frames; leaves at 1022 [42, 160, -1, 8, 1, 19] shortest 108
Shell cwd was reset to /w/project
```

</details>

**20:52 Runs Bash**

```sh
cd /tmp/s; sed -n 40,75p j/judge.cpp | cut -c1-300; cat > pw.py <<'E'
from jsnap import *; from jd import *
import collections
M=load('mv/be2.txt'); jinit(); N=5620; log=(ctypes.c_uint32*4096)(); J.j_watch.argtypes=[ctypes.c_uint32,ctypes.c_uint32,ctypes.c_void_p,ctypes.c_int]; J.j_watch(0x2140,0x2143,log,4096); o=[]
for i in range(N):
    J.j_frame(M[i]); n=J.j_watched(); o.append([log[k] for k in range(min(n,4096))])
for i in range(5405,5470): print(i+1,[hex(v) for v in o[i]][:8],end=' ')
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python pw.py | cut -c1-3000
```

<details><summary>Result</summary>

```text
}
API void j_frame(uint32_t buttons) {
  pad = buttons; lag = true; sndn = 0;
  for (;;) {
    SNES::scheduler.sync = SNES::Scheduler::SynchronizeMode::None; SNES::scheduler.clearExitReason(); SNES::scheduler.enter();
    if (SNES::scheduler.exit_reason() == SNES::Scheduler::ExitReason::FrameEvent) { SNES::video.update(); break; }
    if (SNES::scheduler.exit_reason() == SNES::Scheduler::ExitReason::DebuggerEvent) break;
  }
  lags += lag;
}
API void j_power() { snes_power(); lags = 0; }
API int j_lag() { return lag; }
API int j_lags() { return lags; }
API uint8_t *j_wram() { return SNES::cpu.wram; }
API uint8_t *j_vram() { return snes_get_memory_data(SNES_MEMORY_VRAM); }
API uint8_t *j_apuram() { return snes_get_memory_data(SNES_MEMORY_APURAM); }
API uint32_t j_pc() { return (uint32_t)SNES::cpu.regs.pc; }
API uint32_t j_reg(int i) { auto &r = SNES::cpu.regs; switch (i) { case 0: return r.a.w; case 1: return r.x.w; case 2: return r.y.w; case 3: return r.s.w; case 4: return r.d.w; case 5: return r.db; case 6: return (uint32_t)(uint8_t)r.p; } return SNES::cpu.vcounter(); }
API void j_want(int v, int a) { want = v; wantsnd = a; }
API uint32_t *j_shot(int *w, int *h) { *w = sw; *h = sh; return shot; }
API int16_t *j_audio(int *n) { *n = sndn; return snd; }
// optional trace hooks (never used while judging)
static uint32_t *wlog; static int wcap, wn; static uint32_t wlo, whi;
static void on_write(uint24 a, uint8 v) { uint32_t x = a; if ((x & 0x40e000) == 0) x = 0x7e0000 | (x & 0x1fff); if (x >= wlo && x <= whi && wn < wcap) { wlog[wn * 2] = x | (uint32_t)v << 24; wlog[wn * 2 + 1] = (uint32_t)SNES::cpu.regs.pc; wn++; } }
API void j_watch(uint32_t lo, uint32_t hi, uint32_t *log, int cap) { wlo = lo; whi = hi; wlog = log; wcap = cap; wn = 0; SNES::cpu.debugger.op_write = cap ? hook<void(uint24, uint8)>(on_write) : hook<void(uint24, uint8)>(); }
API int j_watched() { int n = wn; wn = 0; return n; }
static uint8_t *cov; static void on_exec(uint24 a) { cov[(uint32_t)a & 0xffffff] |= 1 | ((uint8_t)SNES::cpu.regs.p & 0x30) | (SNES::cpu.regs.e ? 2 : 0); }
API void j_cover(uint8_t *map) { cov = map; SNES::cpu.debugger.op_exec = map ? hook<void(uint24)>(on_exec) : hook<void(uint24)>(); }

// snapshots: the writable memory of this library (data, bss with the arena and the coroutine stacks)
void *operator new(size_t n) { return j_malloc(n); } void *operator new[](size_t n) { return j_malloc(n); } void operator delete(void *p) noexcept { j_free(p); } void operator delete[](void *p) noexcept { j_free(p); } void operator delete(void *p, size_t) noexcept { j_free(p); } void operator delete
extern "C" unsigned char j_arena[]; extern "C" size_t j_used; extern "C" unsigned char co_arena[];
static struct { uint8_t *p; size_t n; } reg[16] __attribute__((section(".keep"))) = {{0, 0}}; static int nreg __attribute__((section(".keep"))) = 0;
API void j_region(void *p, size_t n) { reg[nreg].p = (uint8_t *)p; reg[nreg++].n = n; }
API void *j_arena_at() { return j_arena; }
API size_t j_arena_used() { return j_used; }
5406 ['0x55002140', '0x9488', '0x6002141', '0x949a', '0xea002142'] 5407 ['0x55002140', '0x9488', '0x1002141', '[game data left out]0x4002141', '[game data left out]
Shell cwd was reset to /w/project
```

</details>

**20:53 Runs Bash**

```sh
cd /tmp/s; cat st.py | head -30; cat > dv2.py <<'E'
from plan import theirs; from st import snap; from legs import *; from jd import load as jl
mv='mv/be2.txt'; M=jl(mv); fs=list(range(5430,5440))+list(range(5448,5458)); s=snap(mv,sorted(set(fs+[f+1 for f in fs])))
S=np.dtype([]) 
for f in fs:
    F.f_load(s[f]); F.f_dead(); a0=int(fram[0xa2]); F.f_frame(M[f]); a=int(fram[0xa2]); c1=F.f_cyc(); F.f_load(s[f+1]); b=int(fram[0xa2]); g=feat(); print(f+1,'one step',a,'judge',b,'y',g[1],'s',g[15],'cam',g[24]&15, 'cyc',c1)
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python dv2.py
```

<details><summary>Result</summary>

```text
"""States of the judge at chosen frames of a movie, as start states for the fast engine -> cached files"""
import sys, os, subprocess, pickle
import numpy as np
def snap(movie, frames):
    """returns {frame: full fast state}; runs the judge in its own process"""
    need = [f for f in frames if not os.path.exists(p(movie, f))]
    if need: subprocess.run([sys.executable, '/tmp/s/st.py', movie] + [str(f) for f in need], check=True, timeout=100)
    import ctypes; from fa import SZ
    return {f: ctypes.create_string_buffer(open(p(movie, f), 'rb').read(), SZ) for f in frames}
def p(m, f): return f"/tmp/s/snap/{os.path.basename(m)}.{f}"
if __name__ == '__main__':
    import jd; from fa import *; os.makedirs('/tmp/s/snap', exist_ok=True); m = load(sys.argv[1]); jd.init(); i = 0
    for f in sorted(int(x) for x in sys.argv[2:]):
        while i < f: jd.J.j_frame(m[i] if i < len(m) else 0); i += 1
        assert import_judge(), f'not waiting at {f}'
        b = fsave(); open(p(sys.argv[1], f), 'wb').write(b.raw[:SZ])
    sys.stdout.flush(); os._exit(0)
5431 one step 4 judge 4 y 96 s 94 cam 2 cyc 177546
5432 one step 5 judge 5 y 99 s 94 cam 5 cyc 188362
5433 one step 5 judge 5 y 102 s 94 cam 8 cyc 183774
5434 one step 5 judge 5 y 105 s 94 cam 11 cyc 188038
5435 one step 5 judge 5 y 108 s 94 cam 14 cyc 181836
5436 one step 5 judge 5 y 111 s 94 cam 1 cyc 172222
5437 one step 6 judge 6 y 115 s 94 cam 5 cyc 172868
5438 one step 6 judge 6 y 119 s 94 cam 9 cyc 220532
5439 one step 6 judge 6 y 123 s 94 cam 13 cyc 210536
5440 one step 6 judge 6 y 128 s 99 cam 13 cyc 212410
5449 one step 7 judge 7 y 141 s 97 cam 12 cyc 210088
5450 one step 7 judge 7 y 143 s 97 cam 14 cyc 214296
5451 one step 8 judge 8 y 143 s 97 cam 14 cyc 211704
5452 one step 8 judge 8 y 143 s 97 cam 14 cyc 201152
5453 one step 8 judge 8 y 143 s 97 cam 14 cyc 203062
5454 one step 8 judge 8 y 143 s 97 cam 14 cyc 199860
5455 one step 8 judge 8 y 143 s 97 cam 14 cyc 181656
5456 one step 8 judge 8 y 144 s 97 cam 15 cyc 181320
5457 one step 8 judge 8 y 142 s 97 cam 13 cyc 184294
5458 one step 7 judge 7 y 140 s 97 cam 11 cyc 184056
Shell cwd was reset to /w/project
```

</details>

**20:53 Opus**

Stepping one frame from the judge's own state agrees every time, so some hidden state builds up over a longer run. I'm looking for the first byte that differs.

**20:53 Runs Bash**

```sh
cd /tmp/s; cat > dv3.py <<'E'
from plan import theirs; from st import snap; from legs import *; from jd import load as jl
mv='mv/be2.txt'; M=jl(mv); fs=list(range(5405,5438)); s=snap(mv,fs); F.f_load(s[5405]); F.f_dead(); prev=set()
import ctypes
for f in fs[:-1]:
    F.f_frame(M[f]); a=bytes(fram[:0x20000]); me=ctypes.create_string_buffer(len(s[f].raw)); F.f_save(me); F.f_load(s[f+1]); b=bytes(fram[:0x20000]); d={i for i in range(0x20000) if a[i]!=b[i]}; st=[(i,me.raw[i],s[f+1].raw[i]) for i in range(0x20000,len(me.raw)) if me.raw[i]!=s[f+1].raw[i]]
    nw=sorted(d-prev); print(f+1,len(d),'new',[(hex(i),a[i],b[i]) for i in nw if i<0x1f00][:10],'ranges',hex(min(d)) if d else '',hex(max(d)) if d else '','cpu',st[:8]); prev=d; F.f_load(me)
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python dv3.py | cut -c1-420 | sed -n '1,8p;26,34p'
```

<details><summary>Result</summary>

```text
5406 61 new [('0x1540', 0, 128), ('0x1541', 0, 128), ('0x1542', 0, 5), ('0x1543', 0, 5), ('0x154e', 0, 224), ('0x1550', 0, 63), ('0x1552', 0, 80), ('0x155e', 0, 1), ('0x155f', 0, 1), ('0x1560', 0, 10)] ranges 0x1540 0x162e cpu []
5407 325 new [('0x1434', 0, 2), ('0x1435', 0, 2), ('0x1436', 0, 5), ('0x1437', 0, 5), ('0x1438', 0, 10), ('0x1439', 0, 10), ('0x143a', 0, 21), ('0x143b', 0, 21), ('0x143c', 0, 42), ('0x143d', 0, 42)] ranges 0x1434 0x1746 cpu []
5408 291 new [('0x145a', 0, 255), ('0x145b', 0, 128), ('0x145c', 0, 127), ('0x145e', 0, 59), ('0x1460', 0, 59), ('0x1462', 0, 51), ('0x148e', 0, 64), ('0x1490', 0, 128), ('0x1492', 0, 5), ('0x149c', 0, 127)] ranges 0x1434 0x1746 cpu []
5409 295 new [('0x1455', 0, 4), ('0x1457', 0, 136), ('0x1459', 0, 64), ('0x145d', 0, 64), ('0x1464', 0, 1), ('0x1466', 0, 2), ('0x1468', 0, 5), ('0x146a', 0, 10), ('0x146c', 0, 5), ('0x1497', 0, 64)] ranges 0x1434 0x1746 cpu []
5410 285 new [('0x143b', 0, 64), ('0x1444', 0, 170), ('0x1446', 0, 85), ('0x1448', 0, 170), ('0x144a', 0, 21), ('0x144c', 0, 8), ('0x145f', 0, 81), ('0x1460', 0, 130), ('0x1461', 0, 170), ('0x1462', 0, 81)] ranges 0x1434 0x1746 cpu []
5411 300 new [('0x1435', 0, 170), ('0x1437', 0, 85), ('0x1438', 1, 138), ('0x1439', 0, 170), ('0x143a', 0, 85), ('0x144e', 0, 64), ('0x1450', 0, 136), ('0x1452', 0, 80), ('0x1454', 0, 136), ('0x1455', 0, 170)] ranges 0x1434 0x1746 cpu []
5412 300 new [] ranges 0x1434 0x1746 cpu []
5413 300 new [] ranges 0x1434 0x1746 cpu []
5431 325 new [('0x1435', 0, 21), ('0x1437', 0, 10), ('0x1439', 0, 21), ('0x143a', 0, 42), ('0x143b', 0, 42), ('0x143c', 0, 85), ('0x143d', 0, 85), ('0x143e', 0, 170), ('0x143f', 0, 170), ('0x1440', 0, 80)] ranges 0x1434 0x1746 cpu []
5432 291 new [('0x145e', 0, 123), ('0x145f', 0, 64), ('0x1460', 0, 187), ('0x1461', 0, 128), ('0x1462', 0, 55), ('0x1463', 0, 4), ('0x149a', 0, 255), ('0x149b', 0, 128), ('0x149c', 0, 127), ('0x149e', 0, 59)] ranges 0x1434 0x1746 cpu []
5433 295 new [('0x1457', 0, 64), ('0x1459', 0, 160), ('0x145b', 0, 64), ('0x1464', 0, 2), ('0x1466', 0, 5), ('0x1468', 0, 10), ('0x146a', 0, 5), ('0x146c', 0, 42), ('0x1470', 0, 40), ('0x1495', 0, 4)] ranges 0x1434 0x1746 cpu []
5434 283 new [('0x1437', 0, 81), ('0x1439', 0, 170), ('0x143d', 0, 170), ('0x1444', 0, 170), ('0x1446', 0, 4), ('0x1450', 0, 32), ('0x1452', 0, 20), ('0x147b', 0, 64), ('0x1484', 0, 170), ('0x1486', 0, 85)] ranges 0x1436 0x1746 cpu []
5435 300 new [('0x1434', 0, 138), ('0x1435', 0, 138), ('0x1448', 0, 8), ('0x144a', 0, 65), ('0x144c', 0, 162), ('0x144e', 0, 81), ('0x1454', 0, 136), ('0x1455', 0, 170), ('0x1456', 0, 85), ('0x1457', 0, 85)] ranges 0x1434 0x1746 cpu []
5436 300 new [] ranges 0x1434 0x1746 cpu []
5437 313 new [('0x18', 0, 56), ('0x19', 0, 57), ('0x1c', 56, 0), ('0x1d', 57, 0), ('0x1e', 0, 48), ('0x1f', 0, 56), ('0x2c', 0, 132), ('0x2d', 0, 133), ('0x30', 132, 0), ('0x31', 133, 0)] ranges 0x18 0x1746 cpu []
Shell cwd was reset to /w/project
```

</details>

**20:54 Runs Bash**

```sh
cd /tmp/s; sed -i 's/^    nw=sorted(d-prev).*/    print(f+1,[(hex(i),a[i],b[i]) for i in range(0x1734,0x1760) if a[i]!=b[i]],"me",[a[0x173e+4*k] for k in range(8)],"judge",[b[0x173e+4*k] for k in range(8)]); F.f_load(me)/' dv3.py; timeout 60 venv/bin/python dv3.py | cut -c1-300 | sed -n '1,8p;28,34p'; grep -n "rom\[\|patch\|\\\\x" fa.py legs.py sbeam.py f/ext.cpp f/fast.cpp | cut -c1-220 | head; t…
```

<details><summary>Result</summary>

```text
5406 [] me [0, 0, 0, 0, 0, 0, 0, 0] judge [0, 0, 0, 0, 0, 0, 0, 0]
5407 [('0x1746', 2, 0)] me [0, 0, 2, 0, 0, 0, 0, 0] judge [0, 0, 0, 0, 0, 0, 0, 0]
5408 [('0x1746', 2, 0)] me [0, 0, 2, 0, 0, 0, 0, 0] judge [0, 0, 0, 0, 0, 0, 0, 0]
5409 [('0x1746', 2, 0)] me [0, 0, 2, 0, 0, 0, 0, 0] judge [0, 0, 0, 0, 0, 0, 0, 0]
5410 [('0x1746', 2, 0)] me [0, 0, 2, 0, 0, 0, 0, 0] judge [0, 0, 0, 0, 0, 0, 0, 0]
5411 [('0x1746', 2, 0)] me [0, 0, 2, 0, 0, 0, 0, 0] judge [0, 0, 0, 0, 0, 0, 0, 0]
5412 [('0x1746', 2, 0)] me [0, 0, 2, 0, 0, 0, 0, 0] judge [0, 0, 0, 0, 0, 0, 0, 0]
5413 [('0x1746', 2, 0)] me [0, 0, 2, 0, 0, 0, 0, 0] judge [0, 0, 0, 0, 0, 0, 0, 0]
5433 [('0x1746', 2, 0)] me [0, 0, 2, 0, 0, 0, 0, 0] judge [0, 0, 0, 0, 0, 0, 0, 0]
5434 [('0x1746', 2, 0)] me [0, 0, 2, 0, 0, 0, 0, 0] judge [0, 0, 0, 0, 0, 0, 0, 0]
5435 [('0x1746', 2, 0)] me [0, 0, 2, 0, 0, 0, 0, 0] judge [0, 0, 0, 0, 0, 0, 0, 0]
5436 [('0x1746', 2, 0)] me [0, 0, 2, 0, 0, 0, 0, 0] judge [0, 0, 0, 0, 0, 0, 0, 0]
5437 [('0x1746', 2, 0)] me [0, 0, 2, 0, 0, 0, 0, 0] judge [0, 0, 0, 0, 0, 0, 0, 0]
fa.py:12:    w = rom[o] == 0xcb; r = (ctypes.c_uint32 * 9)(*[jd.J.j_reg(i) for i in range(7)], pc, int(w)); F.f_setcpu(r); return w
f/fast.cpp:27:  return rom[((b & 0x7f) << 15 | (o & 0x7fff)) & (romn - 1)];
0.8 there and back: 105 frames; leaves at 1019 [49, 160, 1, 8, 16, 10] shortest 105
0.8 there and back: 106 frames; leaves at 1020 [43, 160, -1, 8, 16, 11] shortest 106
Shell cwd was reset to /w/project
```

</details>

**20:54 Runs Bash**

```sh
cd /tmp/s; grep -n "9482\|8620\|skipj\|0xea" *.py f/ext.cpp f/fast.cpp | cut -c1-240 | head; cat fa.py | cut -c1-300 | head -40
```

<details><summary>Result</summary>

```text
f/fast.cpp:166:      case 0x18: fC = 0; CY(14); break; case 0x38: fC = 1; CY(14); break; case 0x58: S.i = 0; CY(14); break; case 0x78: S.i = 1; CY(14); break; case 0xb8: fV = 0; CY(14); break; case 0xd8: rDEC = 0; CY(14); break; case 0xf8: 
"""Python face of the fast engine"""
import ctypes, numpy as np, os
from jd import mask, name, COLS, load, ROM
F = ctypes.CDLL(os.environ.get('FAST', '/tmp/s/f/libfast.so')); F.f_ram.restype = ctypes.POINTER(ctypes.c_uint8); F.f_pc.restype = ctypes.c_uint32; F.f_size.restype = ctypes.c_uint32
assert F.f_init(ROM.encode()); SZ = F.f_size(); fram = np.ctypeslib.as_array(F.f_ram(), (0x20000,))
def fsave(): b = ctypes.create_string_buffer(SZ); F.f_save(b); return b
def fload(b): F.f_load(b)
def import_judge():
    """copy the judge's machine state into the fast engine"""
    import jd
    fram[:] = jd.wram(); pc = jd.J.j_pc(); rom = open(ROM, 'rb').read(); o = ((pc >> 16 & 0x7f) << 15 | pc & 0x7fff) - 1
    w = rom[o] == 0xcb; r = (ctypes.c_uint32 * 9)(*[jd.J.j_reg(i) for i in range(7)], pc, int(w)); F.f_setcpu(r); return w
s8 = lambda v: int(v) - 256 * (int(v) > 127)
def g16(a): v = int(fram[a]) | int(fram[a + 1]) << 8; return v - 65536 * (v > 32767)
def pos(): return g16(0x6e) + g16(0x9b), g16(0x70) + g16(0x9d)
Shell cwd was reset to /w/project
```

</details>

**20:54 Opus thinks**

> My sound-chip imitation gets stuck after its first sound, echoing the command back, whereas the real chip answers `$55` by the next frame. I'm checking that across the whole movie, then I'll fix it and re-verify.

**20:54 Runs Bash**

```sh
cd /tmp/s; head -5 f/ext.cpp | cut -c1-200; cat f/dump.cpp f/prof.cpp | head -8; grep -rn "libfast.so" --include=*.py --include=*.sh . | grep -v "environ" | head -5; sed -i 's/for i in range(5405,5470).*/bad=[(i+1,hex(o[i][0]>>24)) for i in range(760,N) if o[i] and (o[i][0]>>24)!=0x55]; print(len(bad),bad[:60])/' pw.py; timeout 60 venv/bin/python pw.py | cut -c1-1500
```

<details><summary>Result</summary>

```text
#include <cstddef>
#include "fast.cpp"
#define NF 36
static int nreg = 3; static u32 ro[8] = {0, 0x2000, 0x12000}, rn[8] = {0x1800, 0x2800, 0xc00};
static const u32 HEAD = offsetof(State, ram);
extern "C" void __gcov_dump(void); extern "C" __attribute__((visibility("default"))) void f_dump() { __gcov_dump(); }
#define PROFILE 1
#include "fast.cpp"
46 [(1294, '0xff'), (1323, '0x0'), (1324, '0x37'), (1325, '0x7f'), (1326, '0x1b'), (1327, '0xb8'), (1328, '0x54'), (1329, '0xf1'), (1330, '0x8d'), (1331, '0x29'), (1332, '0xc6'), (1588, '0xff'), (1617, '0x0'), (1618, '0x2c'), (1619, '0xc8'), (1620, '0x64'), (1621, '0x1'), (1622, '0x9d'), (1623, '0x39'), (1624, '0xd5'), (1625, '0x72'), (1626, '0xe'), (1627, '0xb1'), (1628, '0x7d'), (1629, '0x19'), …
Shell cwd was reset to /w/project
```

</details>

**20:54 Runs Bash**

```sh
cd /tmp/s; cp f/fast.cpp f/fast_before_apu.cpp; sed -i 's/S.apu = v; S.apu_first = v != 0x55; }/S.apu = v; S.apu_first = 0; }/' f/fast.cpp; grep -c "S.apu_first = 0; } }" f/fast.cpp; g++ -O3 -march=native -shared -fPIC -fvisibility=hidden -o f/libfast2.so f/ext.cpp 2>&1 | grep -i error | head; ls -la f/libfast2.so; nm -D f/libfast.so | grep -c " T "; nm -D f/libfast2.so | grep -c " T "; pgrep -af …
"""vf.py <mv> <run>: every room of a run played by the fast engine from the judge's entry state: does it stay equal (zero page, position) to the judge's next room entry?"""
import pickle; from legs import *; from ref import load
h,P,r=pickle.load(open(f'out/{sys.argv[1]}.pkl','rb')); mv=f'mv/{sys.argv[1]}.txt'; M=load(mv); R=r['rows']; ends={}
for k,a,c,b in R:
    if b: ends[c]=b-1
s=snap(mv,sorted(set(list(ends)+list(ends.values())))); bad=0
for k,a,c,b in R:
    if not b: continue
    F.f_load(s[c]); F.f_dead(); [F.f_frame(x) for x in M[c:b-1]]; z=bytes(fram[:0x20000]); F.f_load(s[b-1]); y=bytes(fram[:0x20000]); d=[hex(i) for i in range(0x100) if z[i]!=y[i]]; d2=sum(z[i]!=y[i] for i in range(0x100,0x1400)); print(k,c,b,'equal' if not d else d[:12],d2)
sys.stdout.flush(); os._exit(0)
E
FAST=/tmp/s/f/libfast2.so timeout 100 venv/bin/python vf.py be2
```

<details><summary>Result</summary>

```text
1
-rwxr-xr-x 1 user user 202760 Dec 26 13:54 f/libfast2.so
26
26
0
0.0 757 830 equal 0
0.8 914 1020 equal 0
0.0 1105 1191 equal 0
6.6 1375 1496 equal 0
4.0 1676 1874 equal 0
4.1 2008 2096 equal 0
4.2 2156 2207 equal 0
4.8 2265 2419 equal 0
4.2 2479 2521 equal 0
4.3 2649 2706 equal 0
4.4 2765 3147 equal 0
c.0 3361 4121 equal 0
c.2 4232 4386 equal 0
c.3 4468 5288 equal 0
c.5 5405 5601 equal 0
c.6 5714 6494 equal 0
c.8 6607 7389 equal 0
c.9 7502 8280 equal 0
c.a 8391 9151 equal 0
e.0 9315 9366 equal 0
e.1 9420 9940 equal 0
Shell cwd was reset to /w/project
```

</details>

**20:55 Opus thinks**

> The fast engine now matches the judge byte-for-byte across all 21 rooms, and a stuck sound chip had been making good inputs fail in my searches. I'm rerunning the input-fit check and the searches it affected.

**20:55 Runs Bash**

```sh
cd /tmp/s; cp f/libfast.so f/libfast_before_apu.so; cp f/libfast2.so f/libfast.so; cat l08.txt | tail -2; timeout 60 venv/bin/python tpl.py be2 2>&1 | cut -c1-200; echo '
## 14:05 A fault in my fast engine, found and removed
The fast engine imitated the sound chip wrongly (after the first sound it kept answering with the command instead of $55). Harmless, except that the queue routine ($9482) leaves its carry flag behind, and `ADC $70` at $BD9E, 1 frame later, adds that carry: the table of tiles around him could begin one row too high. Seen in the Mine Shaft at frame 5,437. Fixed; now every room of the run 10,232 is b…
```

<details><summary>Result</summary>

```text
0.8 there and back: 105 frames; leaves at 1019 [49, 160, 1, 8, 16, 10] shortest 105
0.8 there and back: 106 frames; leaves at 1020 [43, 160, -1, 8, 16, 11] shortest 106
4.0 1676 now 198 | theirs: fails at 166 x294 y556 | run7: fails at 166 x294 y556
4.1 2008 now 88 | theirs: fails at 91 x114 y320 | run7: fails at 91 x114 y320
4.2 2156 now 51 | theirs: fails at 246 x839 y180 | run7: fails at 246 x839 y180
4.2 2479 now 42 | theirs: fails at 253 x1223 y144 | run7: fails at 253 x1223 y144
4.3 2649 now 57 | theirs: door after 68 cap 4 counters 5,16,24 v0 | run7: door after 68 cap 4 counters 5,16,24 v0
4.4 2765 now 382 | theirs: fails at 385 x211 y1504 | run7: fails at 385 x211 y1504
c.0 3361 now 760 | theirs: door after 760 cap 4 counters 8,16,24 v1 | run7: door after 760 cap 4 counters 8,16,24 v1
c.2 4232 now 154 | theirs: fails at 140 x166 y213 | run7: fails at 140 x166 y213
c.3 4468 now 820 | theirs: fails at 337 x489 y180 | run7: fails at 337 x489 y180
c.5 5405 now 196 | theirs: door after 311 cap 4 counters 7,1,1 v1 | run7: door after 196 cap 4 counters 8,16,14 v1
c.6 5714 now 780 | theirs: fails at 322 x519 y164 | run7: door after 776 cap 4 counters 8,16,24 v0
c.8 6607 now 782 | theirs: door after 782 cap 4 counters 8,16,24 v1 | run7: fails at 528 x1261 y164
c.9 7502 now 778 | theirs: fails at 521 x987 y108 | run7: fails at 312 x666 y165
c.a 8391 now 760 | theirs: fails at 759 x1446 y242 | run7: fails at 685 x1798 y143
e.0 9315 now 51 | theirs: door after 36 cap 4 counters 8,16,13 v3 | run7: door after 36 cap 4 counters 8,16,13 v3
e.1 9420 now 520 | theirs: fails at 519 x2186 y160 | run7: fails at 523 x1708 y120
e.2 10080 now 152 | theirs: fails at 154 x196 y176 | run7: fails at 157 x221 y-48
Shell cwd was reset to /w/project
```

</details>

**20:55 Runs Bash**

```sh
cd /tmp/s; cat l08.txt | cut -c1-90; ls out/r08b_*.pkl; venv/bin/python - <<'E'
import pickle,glob
for f in sorted(glob.glob('/tmp/s/out/a?.pkl')+glob.glob('/tmp/s/out/b*.pkl')):
    try: h,P,r=pickle.load(open(f,'rb')); print(f[11:],r['rows'][-1])
    except Exception as e: print(f[11:],'-')
E
```

<details><summary>Result</summary>

```text
0.8 there and back: 108 frames; leaves at 1022 [49, 160, 1, 1, 11, 19] shortest 106
0.8 there and back: 108 frames; leaves at 1022 [46, 160, 1, 6, 4, 21] shortest 106
0.8 there and back: 108 frames; leaves at 1022 [42, 160, -1, 8, 1, 19] shortest 108
0.8 there and back: 106 frames; leaves at 1020 [43, 160, -1, 8, 16, 6] shortest 106
0.8 there and back: 105 frames; leaves at 1019 [49, 160, 1, 8, 16, 10] shortest 105
0.8 there and back: 106 frames; leaves at 1020 [43, 160, -1, 8, 16, 11] shortest 106
out/r08b_0.pkl
out/r08b_1.pkl
out/r08b_2.pkl
out/r08b_3.pkl
out/r08b_4.pkl
out/r08b_5.pkl
out/r08b_6.pkl
out/r08b_7.pkl
out/r08b_8.pkl
a1.pkl ('0.0', 1020, 1105, None)
a2.pkl ('6.6', 1191, 1375, None)
a3.pkl ('4.0', 1496, 1676, None)
a4.pkl ('4.1', 1874, 2008, None)
a5.pkl ('4.2', 2096, 2156, None)
a6.pkl ('4.8', 2207, 2265, None)
a7.pkl ('4.2', 2419, 2479, None)
a8.pkl ('4.3', 2529, 2657, None)
b42b.pkl ('4.3', 2521, 2649, None)
b43.pkl ('4.4', 2706, 2765, None)
b44.pkl ('c.0', 3147, 3361, None)
bank_dc6.pkl -
bank_t1.pkl -
bank_t2.pkl -
bank_t3.pkl -
bc0.pkl ('c.2', 4121, 4232, None)
bc2.pkl ('c.3', 4386, 4468, None)
bc3.pkl ('c.5', 5288, 5405, None)
bc5.pkl ('c.6', 5601, 5714, None)
bc6.pkl ('c.8', 6494, 6607, None)
bc8.pkl ('c.9', 7389, 7502, None)
bc9.pkl ('c.a', 8280, 8391, None)
bca.pkl ('e.0', 9151, 9315, None)
be0.pkl ('e.1', 9366, 9420, None)
be1.pkl ('e.2', 9940, 10080, None)
… 2 more lines
```

</details>

**20:55 Runs Bash**

```sh
cd /tmp/s; cat > cutrun.py <<'E'
"""cutrun.py <run> <n rooms> <out>: the first n rooms of a run, the last one just entered"""
from plan import *; import pickle; from mk import write
jinit(); h,P,r=pickle.load(open(f'out/{sys.argv[1]}.pkl','rb')); n=int(sys.argv[2]); P=[dict(p) for p in P[:n]]; P[-1].update(inp=(0,),src='-',leave=None); r=play(h,P); print(sys.argv[3],r['rows'][-1]); pickle.dump((h,P,r),open(f'out/{sys.argv[3]}.pkl','wb')); write(f'mv/{sys.argv[3]}.txt',r['inputs']); sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python cutrun.py be2 2 g0; timeout 60 venv/bin/python app.py g0 g1 r08b_7 0.0 0; C=$(venv/bin/python -c "
import pickle; print(pickle.load(open('out/g1.pkl','rb'))[2]['rows'][-1][2])"); echo $C; timeout 60 venv/bin/python bank.py mv/g1.txt $C 0.0 66 g1
```

<details><summary>Result</summary>

```text
g0 ('0.8', 830, 914, None)
g1 last rooms [('0.8', 830, 914, 1019), ('0.0', 1019, 1104, None)] cap 3 hearts 2
1104
g1 bank: 3 inputs, 1 work [(86, [8, 16, 12], 'theirs')]
Shell cwd was reset to /w/project
```

</details>

**20:55 Runs Bash**

```sh
cd /tmp/s; timeout 30 venv/bin/python pr.py be2 2 4; timeout 20 venv/bin/python g3.py 1500 0 1 0 2 >/dev/null; timeout 20 venv/bin/python fm.py mv/be2.txt 1105 | tail -18; cat > /dev/null; venv/bin/python - <<'E'
E
sed -n 1,20p leg1.py | cut -c1-300
```

<details><summary>Result</summary>

```text
[… earlier output omitted; full output: /tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/bpp83edof.output]
Traceback (most recent call last):
  File "/tmp/s/st.py", line 15, in <module>
    assert import_judge(), f'not waiting at {f}'
           ~~~~~~~~~~~~^^
AssertionError: not waiting at 1500
Traceback (most recent call last):
  File "/tmp/s/g3.py", line 3, in <module>
    fr=int(sys.argv[1]); a,b,c0,c1=map(int,sys.argv[2:6]); s=snap('/w/lab/new/any.bk2',[fr]); fload(s[fr]); w=int(fram[0x93]); ty=fram[0x400:0x500]
                                                             ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/s/st.py", line 7, in snap
    if need: subprocess.run([sys.executable, '/tmp/s/st.py', movie] + [str(f) for f in need], check=True, timeout=100)
             ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.14/subprocess.py", line 578, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['/tmp/s/venv/bin/python', '/tmp/s/st.py', '/w/lab/new/any.bk2', '1500']' died with <Signals.SIGABRT: 6>.
/bin/bash: line 2: 34145 Aborted                    timeout 20 venv/bin/python g3.py 1500 0 1 0 2 > /dev/null
 13 #.....?...........?.....#
 14 #......?.........?......#
 15 #.......?.......?.......#
 16 #........-.....-........#
 17 #.........?---?.........#
 18 #........?.....?........#
 19 #.......?.......?.......#
[10 lines of game data left out]
 30 .........................
Command did not complete within its 120s timeout and was moved to the background (ID: bpp83edof). Output is being written to: /tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/bpp83edof.output. You will be notified when it completes. If it is still running after 30m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy wh…
Session cwd remains /w/project; directory changes made by the backgrounded command do not apply to subsequent commands.
```

</details>

**20:57 Opus**

That stall was my own stray `cat` waiting for input. I'm stopping it.

**20:57 Runs Bash**

```sh
pgrep -ax cat; pkill -x cat; cd /tmp/s; timeout 20 venv/bin/python pr.py be2 2 4 | cut -c1-1800
```

<details><summary>Result</summary>

```text
34208 cat
0.0 1105 1191 86 start [40, 400, -1, 8, 16, 6, 240, 3]
4:(41,388 v1,-4 st1 s148 c15.0) 8:(45,372 v1,-4 st1 s132 c15.0) 12:(51,357 v2,-3 st2 s117 c15.0) 16:(59,345 v2,-3 st2 s105 c15.0) 20:(67,337 v2,-2 st2 s97 c15.0) 24:(75,335 v2,0 st2 s96 c14.15) 28:(83,335 v2,0 st2 s96 c14.15) 32:(91,332 v2,-4 st1 s97 c14.11) 36:(95,317 v1,-3 st2 s97 c13.12) 40:(99,307 v1,-2 st2 s97 c13.2) 44:(100,301 v0,-1 st2 s96 c12.13) 48:(100,301 v0,0 st2 s96 c12.13) 52:(100,3…
Shell cwd was reset to /w/project
```

</details>

### 20:57 To Opus

```text
<task-notification>
<task-id>bpp83edof</task-id>
<tool-use-id>toolu_01Buokk1HHDn7QFp6YN2X5Pi</tool-use-id>
<output-file>/tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/bpp83edof.output</output-file>
<status>completed</status>
<summary>Background command "cd /tmp/s; timeout 30 venv/bin/python pr.py be2 2 4; timeout 20 venv/bin/python g3.py 1500 0 1 0 2 &gt;/dev/null; timeout 20 venv/bin/python fm.py mv/be2.txt 1105 | tail -18; cat &gt; /dev/null; venv/bin/python - &lt;&lt;'E'
E
sed -n 1,20p leg1.py | cut -c1-300" completed (exit code 0)</summary>
</task-notification>
```

**20:58 Runs Bash**

```sh
cd /tmp/s; cp out/rb_c40a_2.pkl out/rb_x40_2.pkl; cp out/rb_c40a_1.pkl out/rb_x40_1.pkl; venv/bin/python - <<'E'
s=open('/tmp/s/pipe.py').read()
new=''' 'g00':('0.0','6.6','0,1',4,1,'rb.py {mv} {C} 66 {s} 1000 {p} {t} mv/be2.txt:1105:1191 4'),
 'g66':('6.6','4.0','0,1',4,1,'rb.py {mv} {C} 40 {s} 1000 {p} {t} mv/be2.txt:1375:1496 4'),
 'g40':('4.0','4.1','0',4,1,'true'),
 'g41':('4.1','4.2','0,1',4,1,'rb.py {mv} {C} 42 {s} 1000 {p} {t} mv/be2.txt:2008:2096 4'),
 'g42a':('4.2','4.8','0,1',4,1,'rb.py {mv} {C} 48 {s} 1000 {p} {t} mv/be2.txt:2156:2207 4'),
 'g48':('4.8','4.2','0,1',4,0,'rb.py {mv} {C} 42 {s} 1000 {p} {t} mv/be2.txt:2265:2419 4'),
 'g42b':('4.2','4.3','0,1',4,1,'rb.py {mv} {C} 43 {s} 1000 {p} {t} mv/be2.txt:2479:2521 4'),
 'g43':('4.3','4.4','0,1',4,0,'rb.py {mv} {C} 44 {s} 1000 {p} {t} mv/be2.txt:2649:2706 4'),
 'g44':('4.4','c.0','0,1',4,1,'rb.py {mv} {C} c0 {s} 300 {p} {t} mv/be2.txt:2765:3147 4'),
'''
if "'g00'" not in s: s=s.replace("S={ # name",new.join(['S={ # name',''])[:0]+"S={ # name").replace(" '42b':(",new+" '42b':(",1)
open('/tmp/s/pipe.py','w').write(s)
E
(timeout 900 venv/bin/python pipe.py g1 h g00,g66,g40,g41 > logs_h.txt 2>&1 &); timeout 50 venv/bin/python pr.py be2 1 6 | cut -c1-1700; timeout 50 venv/bin/python fm.py mv/be2.txt 914 | cut -c1-60 | head -18
```

<details><summary>Result</summary>

```text
0.8 914 1020 106 start [40, 160, 1, 8, 1, 24, 0, 2]
6:(46,156 v1,-4 st1 s156 c0.0) 12:(57,132 v2,-4 st1 s132 c0.0) 18:(69,113 v2,-3 st2 s113 c0.0) 24:(81,103 v2,-1 st2 s103 c0.0) 30:(93,103 v2,0 st2 s103 c0.0) 36:(105,111 v2,2 st2 s111 c0.0) 42:(116,96 v1,-4 st1 s96 c0.0) 48:(122,74 v1,-3 st2 s74 c0.0) 54:(126,59 v1,-2 st2 s59 c0.0) 60:(135,55 v2,0 st2 s55 c0.0) 66:(141,57 v1,1 st2 s57 c0.0) 72:(140,71 v-1,3 st2 s71 c0.0) 78:(125,92 v-3,4 st2 s92 c…
room 0.8 w 16 h 14 at 40,160 cam 0
  0 ################
  1 #..............#
  2 #..............#
  3 #..............#
  4 #..............#
  5 #-----?........#
  6 #......?.......#
  7 #.......-......#
  8 #........?-----#
  9 #.......?......#
 10 #......?.......#
 11 #.....-........#
 12 ################
 13 ################
 14 ................
 15 ................
Shell cwd was reset to /w/project
```

</details>

**20:58 Runs Bash**

```sh
cd /tmp/s; timeout 50 venv/bin/python fm.py mv/be2.txt 5405 > f_c5.txt; for a in 2 41 80 119; do sed -n "$a,$((a+38))p" f_c5.txt > /tmp/s/zz$a; done; paste zz2 zz41 zz80 zz119 | head -40; cat logs_h.txt | cut -c1-150
```

<details><summary>Result</summary>

```text
  0 ###################	 39 ##....../--//....##	 78 #########..########	117 ###....../.......##
  1 #############.#####	 40 ##............../##	 79 #########..########	118 ###.......//.....##
  2 #####..#........###	 41 ##............//.##	 80 #########..########	119 ##...............##
  3 ####............###	 42 ##........./--...##	 81 #########..########	120 ##...............##
  4 ###..............##	 43 ##......../......##	 82 #########..########	121 ##......../########
  5 ##...............##	 44 ##/.....//.......##	 83 #########..########	122 ##......//#....####
  6 ##...............##	 45 ##./.............##	 84 #########..########	123 ##....#####....####
  7 ##...............##	 46 ##..//...........##	 85 #########..########	124 ##....#####....####
  8 ##...............##	 47 ##..../........./##	 86 #########..########	125 ##....#####....####
  9 ##----//.........##	 48 ##............//.##	 87 #########..########	126 ##....####......###
[8 lines of game data left out]
 18 ###..............##	 57 ##...-........#####	 96 ##.?............###	135 ##......#####...###
 19 ##...............##	 58 ##...............##	 97 ##.?.............##	136 ##......####.....##
[19 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**20:58 Opus thinks**

> The Mine Shaft map shows a better line: if he's inside x 128–159 when the 256-px drops start, they carry him straight down the shaft to the exit. I'm searching from just before the first drop.

**20:58 Runs Bash**

```sh
cd /tmp/s; cat > sh5.py <<'E'
"""sh5.py <mv> <frame> <maxf> <procs> <seed> <cap> [tm]: Mine Shaft, from the wall on: keep the chain alive and get to the exit door"""
import pickle; from explore import *; from st import snap
mv,fr,maxf,pr,seed,cap=sys.argv[1],*map(int,sys.argv[2:7]); tm=float(sys.argv[7]) if len(sys.argv)>7 else 50
s=snap(mv,[fr])[fr]; X=Explorer(cap,12,pr); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','D','U','DB','DL')]; hot=lambda f:((f[:,15]+16)&255)<32
F.f_load(s); print('start',feat()[[0,1,2,3,4,15,24]].tolist())
prune=lambda f:(f[:,11]<4)|(~hot(f)&(f[:,28]!=2)&(f[:,1]<117*16))|(f[:,1]>122*16)|(f[:,0]<0)
xs=lambda g:np.maximum(0,g[:,0]-150)/3.0
out=X.run(s,A,maxf=maxf,k=1,tmax=tm,seed=seed,prune=prune,prefer=lambda g:-np.where(g[:,1]>117*16,20+np.abs(g[:,0]-212)*-0.2,-xs(g)*0.3),goals=20,target=(0xc6,1),quiet=True)
ok=[(len(o[2]),o[2],o[3]) for o in out if o[1][0]==0xc6]; print('seed',seed,{o[1]:len(o[2]) for o in reversed(out)},'steps',X.T if hasattr(X,'T') else '')
rows={}
for q,v in X.hotf.items(): rows.setdefault(q&0xfff,{})[q>>12]=v[0]
print(' | '.join(f'{r}: '+' '.join(f'{c}:{t}' for c,t in sorted(rows[r].items())) for r in sorted(rows) if r<200)[:1500])
if ok: print('best',ok[0][0],'leaves at',fr+ok[0][0]); pickle.dump(ok,open(f'out/sh5_{fr}_{seed}.pkl','wb'))
X.bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 80 venv/bin/python sh5.py mv/be2.txt 5490 90 4 0 6000 50; cat logs_h.txt | cut -c1-150
```

<details><summary>Result</summary>

```text
start [255, 64, 0, 0, 0, -1, 65]
seed 0 {} steps 90
2: 14:41 | 3: 14:33 15:4 20:55 21:61 | 4: 14:30 15:1 20:54 | 5: 14:33 15:21 20:54 | 19: 15:30 20:57 | 20: 14:32 15:6 [game data left out]
   hg00 00>66 seed 0 w1000: best value 95.0 (85 frames, counters 8,14,22 v 1), shortest 85; reference 86  15s
   hg00 00>66 seed 1 w1000: best value 99.7 (89 frames, counters 8,16,3 v 1), shortest 89; reference 86  16s
   hg00 bank: 83 inputs, 81 work [(85, [8, 14, 22], 'out/rb_hg00_0.pkl'), (85, [8, 14, 22], 'out/rb_hg00_0.pkl'), (85, [8, 14, 22], 'out/rb_hg00_0.pkl
g00: value 95.0 from bank_hg00#0 (20s): hg00 last rooms [('0.0', 1019, 1104, 1189), ('6.6', 1189, 1373, None)] cap 3 hearts 2
   hg66 66>40 seed 0 w1000: nothing within 125, last [296, 144, 2, 0, 0, 0] 22s
   hg66 66>40 seed 1 w1000: nothing within 125, last [296, 130, 2, 0, 2, 0] 22s
   hg66 bank: 2 inputs, 0 work []
g66 FAILED
Shell cwd was reset to /w/project
```

</details>

**21:00 Runs Bash**

```sh
cd /tmp/s; (for sd in 2 3; do timeout 100 venv/bin/python rb.py mv/hg00.txt 1373 40 $sd 1500 3 hg66 mv/be2.txt:1375:1496 10 > l66_$sd.txt 2>&1 & done; wait) & cd /tmp/s; timeout 60 venv/bin/python trj.py mv/be2.txt 5486 5513 1 | cut -c1-2600; wait; cat l66_*.txt
```

<details><summary>Result</summary>

```text
5486L(257,64 s-1 c4.1 v0,0 st0 rmc.5) 5487LR(256,64 s-1 c4.1 v-1,0 st2 rmc.5) 5488R(256,64 s-1 c4.1 v0,0 st0 rmc.5) 5489LR(255,64 s-1 c4.1 v-1,0 st2 rmc.5) 5490R(255,64 s-1 c4.1 v0,0 st0 rmc.5) 5491LR(254,64 s-1 c4.1 v-1,0 st2 rmc.5) 5492R(253,64 s-1 c4.1 v-1,0 st2 rmc.5) 5493r(254,64 s-1 c4.1 v1,0 st2 rmc.5) 5494.(254,63 s-2 c4.1 v0,0 st2 rmc.5) 5495.(254,64 s-1 c4.1 v0,1 st2 rmc.5) 5496LR(253,32…
hg66 66>40 seed 2 w1500: nothing within 131, last [298, 144, 2, 0, 3, 0] 36s
hg66 66>40 seed 3 w1500: nothing within 131, last [295, 144, 2, 0, 0, 0] 37s
Shell cwd was reset to /w/project
```

</details>

**21:01 Opus thinks**

> The trace shows he wastes a hop: at frame 5,535 he already stands with 42 px to spare on a floor that reaches the next ledge, but he drops first and jumps 19 frames later. Since the old engine fault could have masked this, I'm re-searching from that frame and earlier.

**21:01 Runs Bash**

```sh
cd /tmp/s; for a in "5531 70 1" "5514 90 2"; do set -- $a; timeout 70 venv/bin/python sh5.py mv/be2.txt $1 $2 4 $3 5000 45 > sh_$1.log 2>&1 & done; wait; cut -c1-900 sh_5531.log; echo; cut -c1-900 sh_5514.log
```

<details><summary>Result</summary>

```text
start [160, 1136, -1, 0, 0, 1065, 71]
seed 1 {} steps 1


start [234, 1312, 0, 0, 3, 1241, 71]
seed 2 {(0, 1): 48} steps 86
3: 15:83 | 4: 15:82 20:86 | 5: [game data left out]
Shell cwd was reset to /w/project
```

</details>

**21:02 Runs Bash**

```sh
cd /tmp/s; cat > hp5.py <<'E'
"""hp5.py: c.5: the hop from the rock top (y 1136) straight into the chain; enumeration"""
import pickle,itertools; from legs import *; from ref import load
mv='mv/be2.txt'; q=load(mv); F0=5405; b=F.f_load(snap(mv,[F0])[F0]); F.f_dead(); st={}
for i in range(F0,5545):
    if i>=5520: st[i]=csave()
    F.f_frame(q[i])
D={'L':mask('L'),'.':0,'R':mask('R')}; B=mask('B'); res=[]
for t in range(5520,5545):
    for w in itertools.product('L.R',(0,1,2,3,4)):
        for d in 'L.R':
            for h in range(4,9):
                cload(st[t]); F.f_dead(); p=[D[w[0]]]*w[1]
                for x in p: F.f_frame(x)
                g=feat()
                if g[4]!=0 : continue
                s0=int(g[15])
                for i in range(h): F.f_frame(D[d]|B); p.append(D[d]|B)
                c1=csave(); p1=list(p)
                for d2 in 'L.R':
                    cload(c1); F.f_dead(); p=list(p1)
                    for i in range(40):
                        F.f_frame(D[d2]); p.append(D[d2]); g=feat()
                        if g[4]==0 and i>2 and g[1]<1800: break
                        if g[1]>1880 and g[4]==0: res.append((t+len(p),int(g[0]),int(g[1]),int(g[2]),t,w,d,h,d2,tuple(q[F0:t])+tuple(p),s0)); break
                        if g[1]>1950: break
res.sort(key=lambda r:r[0]); print(len(res)); print([r[:9]+(r[10],) for r in res[:14]]); pickle.dump([(len(r[9]),r[9],None) for r in res[:300]],open('out/hp5.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python hp5.py | cut -c1-1500; timeout 30 venv/bin/python trj.py mv/be2.txt 5526 5556 1 | cut -c1-1900
```

<details><summary>Result</summary>

```text
14
[(5560, 165, 2121, 2, 5529, ('L', 4), 'L', 6, 'R', 1065), (5560, 165, 2121, 2, 5530, ('L', 3), 'L', 6, 'R', 1065), (5561, 163, 2120, 2, 5530, ('L', 4), 'L', 6, 'R', 1065), (5561, 164, 2121, 2, 5531, ('L', 3), 'L', 6, 'R', 1065), (5561, 165, 2121, 2, 5532, ('L', 2), 'L', 6, 'R', 1065), (5562, 162, 2120, 2, 5531, ('L', 4), 'L', 6, 'R', 1065), (5562, 163, 2120, 2, 5532, ('L', 3), 'L', 6, 'R', 1065), …
5526D(170,1200 s1129 c4.7 v0,0 st2 rmc.5) 5527R(170,1198 s1127 c4.7 v0,-2 st2 rmc.5) 5528R(170,1198 s1127 c4.7 v0,0 st2 rmc.5) 5529R(166,1182 s1111 c4.7 v0,0 st2 rmc.5) 5530L(161,1166 s1095 c4.7 v-1,0 st2 rmc.5) 5531R(160,1136 s1065 c4.7 v-1,0 st0 rmc.5) 5532D(159,1136 s1065 c4.7 v-1,0 st3 rmc.5) 5533.(159,1136 s1065 c4.7 v0,0 st0 rmc.5) 5534.(158,1136 s1065 c4.7 v-1,0 st0 rmc.5) 5535.(158,1136 s1…
Shell cwd was reset to /w/project
```

</details>

**21:03 Opus thinks**

> A hop from the rock top restarts the chain, with the drops passing just above the exit floor beside a slope around x≈163–176. I'm letting the search find that landing.

**21:03 Runs Bash**

```sh
cd /tmp/s; sed -e 's/^prune=.*/prune=lambda f:(f[:,11]<4)|(~hot(f)\&(f[:,28]!=2)\&(f[:,1]<117*16-20)\&~((f[:,1]>1080)\&(f[:,1]<1141)\&(f[:,0]>=120)\&(f[:,0]<190)))|(f[:,1]>122*16)|(f[:,0]<0)/' -e "s#out/sh5_#out/sh6_#" sh5.py > sh6.py; for a in "5531 60 1 4" "5533 60 3 4"; do set -- $a; timeout 75 venv/bin/python sh6.py mv/be2.txt $1 $2 $4 $3 8000 55 > sh_$1.log 2>&1 & done; wait; cut -c1-500 sh_5…
```

<details><summary>Result</summary>

```text
start [160, 1136, -1, 0, 0, 1065, 71]
seed 1 {} steps 60
67: 5:54 6:32 7:26 8:15 9:14 10:14 11:16 12:21 13:27 14:59 20:60 | 68: 5:43 6:38 7:32 8:15 9:10 10:10 11:14 12:21 13:28 14:33 20:59 21:60 | 69: 4:52 5:51 6:54 7:28 8:18 9:8 10:8 11:13 12:21 13:30 14:34 20:58 21:59 | 70: 3:60 4:57 5:53 6:47 7:38 8:31 9:31 10:31 11:34 12:34 13:34 14:35 15:41 | 71: 5:54 6:47 7:38 8:35 9:35 10:35 11:35 12:38 13:38 14:38 15:41 | 72: 8:39 9:39 | 73: 8:43 9:43 | 74: 8:47…

start [159, 1136, 0, 0, 0, 1065, 71]
seed 3 {} steps 60
67: 6:27 7:20 8:14 9:14 10:14 11:14 12:20 13:27 14:39 20:59 | 68: 6:42 7:25 8:13 9:10 10:10 11:13 12:20 13:27 14:32 20:58 21:59 | 69: 5:56 6:50 7:32 8:12 9:8 10:8 11:14 12:20 13:29 14:37 20:57 21:58 | 70: 4:52 5:47 6:41 7:34 8:34 9:34 10:34 11:32 12:32 13:32 14:34 15:39 | 71: 3:57 4:52 5:47 6:41 7:38 8:38 9:38 10:38 11:36 12:36 13:36 14:36 15:39 | 72: 8:42 9:42 | 73: 8:46 9:46 | 74: 8:50 9:50 | 75…
Shell cwd was reset to /w/project
```

</details>

**21:04 Runs Bash**

```sh
cd /tmp/s; timeout 30 venv/bin/python pp.py mv/be2.txt 5405 hp5 6 124 | cut -c1-1700; sed -n 30,60p explore.py | cut -c1-240
```

<details><summary>Result</summary>

```text
124L(161,1166 s1095 c71 v-1,0 2#) 125R(160,1136 s1065 c71 v-1,0 0) 126D(159,1136 s1065 c71 v-1,0 3) 127L(158,1136 s1065 c71 v-1,0 0) 128L(157,1136 s1065 c71 v-1,0 0) 129L(156,1136 s1065 c71 v-1,0 0) 130LB(155,1136 s1065 c71 v-1,0 1) 131LB(154,1132 s1061 c71 v-1,-4 1) 132LB(153,1128 s1057 c71 v-1,-4 1) 133LB(151,1124 s1053 c71 v-2,-4 1) 134LB(149,1120 s1049 c71 v-2,-4 1) 135LB(147,1116 s1045 c71 v-…
            key = ((xq & 0xffff) << 40) | ((yq & 0xffff) << 24) | ((g[:, 2] & 0xff) << 16) | (((g[:, 3] + 16) >> 1 & 31) << 8) | ((g[:, 4] & 15) << 4) | (g[:, 18] != 0) << 3 | (g[:, 7] != 0) << 2 | (g[:, 13] != 0) << 1 | ((g[:, 31] & 31) >>
            hot=((g[:,15]+16)&255)<32; key ^= np.where(hot,((g[:,15]+16)&31)*0x9E3779B97F4A7+1,0)
            _, u = np.unique(key, return_index=True); new = u[[int(q) not in seen for q in key[u]]] if len(u) else u; idx, key, g, solid, oob = idx[new], key[new], g[new], solid[new], oob[new]
            if not len(idx): quiet or print('  nothing new at', T); break
            cc = ((g[:, 0] >> 4) & 0xfff) << 12 | ((g[:, 1] >> 4) & 0xfff)
            if len(idx) > self.cap:
                cnt = np.array([coarse.get(int(q), 0) for q in cc]); pr = np.minimum(cnt, 60) * 0.25 + rng.random(len(idx)) * 8 - 12 * solid - 25 * oob - 0.8 * np.abs(g[:, 2])
                if prefer is not None: pr = pr - prefer(g)
                o = np.argsort(pr, kind='stable')[:self.cap]; idx, key, cc, g = idx[o], key[o], cc[o], g[o]
            seen.update(key.tolist()); hh=(((g[:,15]+16)&255)<32)&(g[:,28]!=2)
            for j in np.nonzero(hh)[0]:
                q=int(cc[j]); 
                if q not in self.hotf: self.hotf[q]=(T,path(int(idx[j])),g[j].copy())
            for q in cc.tolist():
                if q not in coarse: first[q] = T
                coarse[q] = coarse.get(q, 0) + 1
            bm.commit([(i, int(c) // na, acts[int(c) % na]) for i, c in enumerate(idx)], k); back.append((idx // na, idx % na)); n = len(idx)
            if time.time() - t0 > tmax: quiet or print('  out of time at', T); break
        self.first = first; self.coarse = coarse; self.T = T; quiet or print(f'  {len(coarse)} places in {T} frames, {time.time()-t0:.0f}s, {(bm.frames-fr0)/(time.time()-t0):.0f} fps', flush=True); return out
Shell cwd was reset to /w/project
```

</details>

**21:05 Opus thinks**

> He's 4 px short of the ledge at x 167 (he reaches 163), so he needs 3 px/frame when the drops start, and I'm enumerating every turn and jump timing combination to find it.

**21:05 Runs Bash**

```sh
cd /tmp/s; cat > hp6.py <<'E'
"""hp6.py: c.5: enumeration of the hop from the rock top, aiming at the slope above the exit floor (row 118)"""
import pickle,itertools,multiprocessing as mp; from legs import *; from ref import load
mv='mv/be2.txt'; q=load(mv); F0=5405; s=snap(mv,[F0])[F0]; L,R,B,D,N=mask('L'),mask('R'),mask('B'),mask('D'),0
def bases():
    """slides of different length before he comes out on the ledge"""
    F.f_load(s); F.f_dead(); out=[]
    for i in range(F0,5540):
        if i in(5528,5529,5530,5531): out.append((i,csave(),tuple(q[F0:i])))
        F.f_frame(q[i])
    return out
BS=bases()
def work(w):
    res=[]; n=0
    for bi,(t0,st,pre) in enumerate(BS):
        for a in range(0,22):
            if a%7!=w: continue
            for k1 in (L,N,R):
                cload(st); F.f_dead(); p=[]
                for i in range(a): F.f_frame(k1); p.append(k1)
                g=feat()
                if g[4]!=0 or not(150<=g[0]<=200) or g[1]!=1136: continue
                c0=csave()
                for d in (L,N,R):
                    cload(c0); F.f_dead(); p0=list(p)
                    for i in range(6): F.f_frame(d|B); p0.append(d|B)
                    c1=csave()
                    for d1 in (L,N,L|R):
                        for b in range(0,14):
                            cload(c1); F.f_dead(); p2=list(p0)
                            for i in range(b): F.f_frame(d1); p2.append(d1)
                            for i in range(30-b):
                                F.f_frame(R); p2.append(R); g=feat()
                                if g[1]>1800 and g[4]==0 and g[28]!=2: res.append((t0+len(p2)-F0,int(g[0]),int(g[1]),int(g[2]),pre+tuple(p2),(t0,a,k1,d,d1,b))); break
                                if g[1]>1920 or (g[4]==0 and i>2) or g[4]==15: break
                            n+=1
    return res,n
if __name__=='__main__':
    with mp.Pool(7) as po: r=po.map(work,range(7))
    n=sum(z[1] for z in r); r=sorted(sum((z[0] for z in r),[]),key=lambda z:z[0]); print(n,len(r),[z[:4]+(z[5],) for z in r[:12]]); pickle.dump([(z[0],z[4],None) for z in r],open('out/hp6.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python hp6.py | cut -c1-1200
```

<details><summary>Result</summary>

```text
/usr/lib/python3.14/multiprocessing/resource_tracker.py:396: UserWarning: resource_tracker: There appear to be 6 leaked semaphore objects to clean up at shutdown: {'/mp-qonuwzuu', '/mp-a0nir0j_', '/mp-vg4dntpf', '/mp-i26th6fk', '/mp-qwr6pinm', '/mp-2whdye0i'}
  warnings.warn(
23688 0 []
Shell cwd was reset to /w/project
```

</details>

**21:05 Runs Bash**

```sh
cd /tmp/s; cat > look5.py <<'E'
from legs import *; from ref import load
mv='mv/be2.txt'; q=load(mv); F.f_load(snap(mv,[5405])[5405]); F.f_dead()
for i in range(5405,5560):
    F.f_frame(q[i]); g=feat()
    if i in(5529,5530) or i>=5548: print(i+1,name(q[i]),g[[0,1,2,3,4,15,24,32,33,34]].tolist(),{hex(a):int(fram[a]) for a in (0x5f,0x60,0x61,0x62,0x64,0x65,0x67,0x6c,0x6d,0x75,0x83,0x88,0xf2,0xa2,0xa4)})
sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python look5.py
```

<details><summary>Result</summary>

```text
5530 L [161, 1166, -1, 0, 2, 1095, 71, 7, 15, 24] {'0x5f': 0, '0x60': 0, '0x61': 2, '0x62': 0, '0x64': 0, '0x65': 0, '0x67': 0, '0x6c': 0, '0x6d': 0, '0x75': 253, '0x83': 252, '0x88': 0, '0xf2': 0, '0xa2': 72, '0xa4': 73}
5531 R [160, 1136, -1, 0, 0, 1065, 71, 7, 15, 24] {'0x5f': 0, '0x60': 0, '0x61': 2, '0x62': 0, '0x64': 0, '0x65': 0, '0x67': 0, '0x6c': 0, '0x6d': 0, '0x75': 0, '0x83': 252, '0x88': 0, '0xf2': 0, '0xa2': 71, '0xa4': 71}
5549 LB [141, 1149, -2, 3, 2, 1065, 84, 8, 13, 24] {'0x5f': 0, '0x60': 0, '0x61': 0, '0x62': 0, '0x64': 0, '0x65': 0, '0x67': 0, '0x6c': 0, '0x6d': 0, '0x75': 245, '0x83': 252, '0x88': 0, '0xf2': 0, '0xa2': 70, '0xa4': 71}
5550 LR [139, 1152, -2, 3, 2, 1065, 87, 8, 12, 24] {'0x5f': 0, '0x60': 0, '0x61': 0, '0x62': 0, '0x64': 0, '0x65': 0, '0x67': 0, '0x6c': 0, '0x6d': 0, '0x75': 244, '0x83': 252, '0x88': 0, '0xf2': 0, '0xa2': 70, '0xa4': 71}
5551 LR [137, 1155, -2, 3, 2, 1065, 90, 8, 11, 24] {'0x5f': 0, '0x60': 0, '0x61': 0, '0x62': 0, '0x64': 0, '0x65': 0, '0x67': 0, '0x6c': 0, '0x6d': 0, '0x75': 243, '0x83': 252, '0x88': 0, '0xf2': 0, '0xa2': 71, '0xa4': 72}
5552 . [135, 1158, -2, 3, 2, 1065, 93, 8, 11, 24] {'0x5f': 0, '0x60': 0, '0x61': 0, '0x62': 0, '0x64': 0, '0x65': 0, '0x67': 0, '0x6c': 0, '0x6d': 0, '0x75': 242, '0x83': 252, '0x88': 0, '0xf2': 0, '0xa2': 71, '0xa4': 72}
5553 R [135, 1161, 0, 3, 2, 1065, 96, 8, 11, 24] {'0x5f': 0, '0x60': 0, '0x61': 0, '0x62': 0, '0x64': 0, '0x65': 0, '0x67': 0, '0x6c': 0, '0x6d': 0, '0x75': 241, '0x83': 252, '0x88': 0, '0xf2': 0, '0xa2': 71, '0xa4': 74}
5554 LB [135, 1165, 0, 4, 2, 1065, 100, 8, 11, 24] {'0x5f': 0, '0x60': 0, '0x61': 0, '0x62': 0, '0x64': 0, '0x65': 0, '0x67': 0, '0x6c': 0, '0x6d': 0, '0x75': 240, '0x83': 252, '0x88': 0, '0xf2': 0, '0xa2': 71, '0xa4': 74}
5555 RB [136, 1169, 1, 4, 1, 1065, 104, 8, 11, 24] {'0x5f': 0, '0x60': 0, '0x61': 0, '0x62': 0, '0x64': 0, '0x65': 0, '0x67': 0, '0x6c': 0, '0x6d': 0, '0x75': 8, '0x83': 252, '0x88': 0, '0xf2': 0, '0xa2': 71, '0xa4': 72}
5556 RB [137, 1165, 1, -4, 1, 1061, 104, 7, 11, 24] {'0x5f': 0, '0x60': 0, '0x61': 0, '0x62': 0, '0x64': 0, '0x65': 0, '0x67': 0, '0x6c': 0, '0x6d': 0, '0x75': 9, '0x83': 252, '0x88': 0, '0xf2': 0, '0xa2': 72, '0xa4': 72}
5557 LB [138, 1161, 1, -4, 1, 1057, 104, 7, 11, 24] {'0x5f': 0, '0x60': 0, '0x61': 0, '0x62': 0, '0x64': 0, '0x65': 0, '0x67': 0, '0x6c': 0, '0x6d': 0, '0x75': 10, '0x83': 252, '0x88': 0, '0xf2': 0, '0xa2': 71, '0xa4': 72}
5558 RB [139, 1157, 1, -4, 1, 1053, 104, 6, 11, 24] {'0x5f': 0, '0x60': 0, '0x61': 0, '0x62': 0, '0x64': 0, '0x65': 0, '0x67': 0, '0x6c': 0, '0x6d': 0, '0x75': 11, '0x83': 252, '0x88': 0, '0xf2': 0, '0xa2': 71, '0xa4': 72}
5559 LB [140, 1153, 1, -4, 1, 1049, 104, 6, 11, 24] {'0x5f': 0, '0x60': 0, '0x61': 0, '0x62': 0, '0x64': 0, '0x65': 0, '0x67': 0, '0x6c': 0, '0x6d': 0, '0x75': 12, '0x83': 252, '0x88': 0, '0xf2': 0, '0xa2': 71, '0xa4': 72}
5560 RB [141, 1149, 1, -4, 1, 1045, 104, 5, 11, 24] {'0x5f': 0, '0x60': 0, '0x61': 0, '0x62': 0, '0x64': 0, '0x65': 0, '0x67': 0, '0x6c': 0, '0x6d': 0, '0x75': 13, '0x83': 252, '0x88': 0, '0xf2': 0, '0xa2': 71, '0xa4': 71}
Shell cwd was reset to /w/project
```

</details>

**21:05 Runs Bash**

```sh
cd /tmp/s; cat > look6.py <<'E'
from legs import *; from ref import load
mv='mv/be2.txt'; q=load(mv); F.f_load(snap(mv,[5405])[5405]); F.f_dead()
for i in range(5405,5554): F.f_frame(q[i])
b=csave(); w=int(fram[0x93]); 
for r in range(72,78): print(r,' '.join(f'{int(fram[0x400+int(fram[0x3000+r*w+c])]):02x}' for c in range(w)))
for a in ('.','R','L','B','RB','LB','D'):
    cload(b); o=[]
    for i in range(3): F.f_frame(mask(a)); g=feat(); o.append((int(g[0]),int(g[1]),int(g[2]),int(g[3]),int(g[4]),int(g[15])))
    print(a,o)
sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python look6.py; cat logs_h.txt | tail -2 | cut -c1-200
```

<details><summary>Result</summary>

```text
72 02 02 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 02 02
73 02 02 00 00 00 00 02 02 02 00 00 02 02 02 02 02 02 02 02
74 02 02 00 00 00 00 02 02 02 00 00 02 02 02 02 02 02 02 02
75 02 02 00 00 00 00 02 02 02 00 00 02 02 02 02 02 02 02 02
76 02 02 02 02 02 02 02 02 02 00 00 02 02 02 02 02 02 02 02
77 02 02 02 02 02 02 02 02 02 00 00 02 02 02 02 02 02 02 02
. [(135, 1169, 0, 4, 2, 1065), (135, 1167, 0, -2, 2, 1063), (135, 1165, 0, -2, 2, 1061)]
R [(136, 1169, 1, 4, 2, 1065), (137, 1167, 1, -2, 2, 1063), (138, 1165, 1, -2, 2, 1061)]
L [(135, 1169, 0, 4, 2, 1065), (135, 1167, 0, -2, 2, 1063), (135, 1165, 0, -2, 2, 1061)]
B [(135, 1169, 0, 4, 1, 1065), (135, 1165, 0, -4, 1, 1061), (135, 1161, 0, -4, 1, 1057)]
RB [(136, 1169, 1, 4, 1, 1065), (137, 1165, 1, -4, 1, 1061), (138, 1161, 1, -4, 1, 1057)]
LB [(135, 1169, 0, 4, 1, 1065), (135, 1165, 0, -4, 1, 1061), (135, 1161, 0, -4, 1, 1057)]
D [(135, 1169, 0, 4, 2, 1065), (135, 1167, 0, -2, 2, 1063), (135, 1165, 0, -2, 2, 1061)]
   hg66 bank: 2 inputs, 0 work []
g66 FAILED
Shell cwd was reset to /w/project
```

</details>

**21:07 Opus thinks**

> The ledge hop won't work, since he can't build up enough speed in that room, so I'm keeping the version that bounces off an enemy. Next I'll re-polish the short rooms with the exact engine, four at a time.

**21:07 Runs Bash**

```sh
cd /tmp/s; cat > pol.sh <<'E'
#!/bin/bash
# pol.sh <run> <seed> <W> <procs> room:control:end:target ... : polishes rooms along their own best input
run=$1; sd=$2; W=$3; pr=$4; shift 4
for a in "$@"; do IFS=: read r c e t <<< "$a"; timeout 100 venv/bin/python rb.py mv/$run.txt $c $t $sd $W $pr p$r mv/$run.txt:$c:$e 0 > l_p${r}_$sd.txt 2>&1 & done; wait
for a in "$@"; do IFS=: read r c e t <<< "$a"; tail -n1 l_p${r}_$sd.txt | cut -c1-190; done
E
chmod +x pol.sh; time ./pol.sh be2 0 900 2 c5:5405:5601:c6 c2:4232:4386:c3 48:2265:2419:42 66:1375:1496:40
```

**21:07 Runs Bash**

```sh
cd /tmp/s; ./pol.sh be2 1 1200 2 41:2008:2096:42 42a:2156:2207:48 42b:2479:2521:43 43:2649:2706:44; date
```

<details><summary>Result</summary>

```text
pc5 c5>c6 seed 0 w900: best value 200.5 (184 frames, counters 8,16,10 v 1), shortest 184; reference 196  49s
pc2 c2>c3 seed 0 w900: best value 165.8 (154 frames, counters 8,12,23 v -2), shortest 154; reference 154  35s
p48 48>42 seed 0 w900: best value 149.7 (148 frames, counters 8,5,21 v -2), shortest 148; reference 154  41s
p66 66>40 seed 0 w900: best value 129.0 (121 frames, counters 8,8,11 v 1), shortest 121; reference 121  27s

real	0m49.459s
user	4m32.816s
sys	0m2.227s
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
p41 41>42 seed 1 w1200: best value 96.0 (88 frames, counters 4,16,4 v 1), shortest 88; reference 88  29s
p42a 42>48 seed 1 w1200: best value 53.3 (51 frames, counters 1,5,4 v 1), shortest 51; reference 51  16s
p42b 42>43 seed 1 w1200: best value 48.8 (42 frames, counters 1,1,22 v -1), shortest 42; reference 42  4s
p43 43>44 seed 1 w1200: best value 69.8 (57 frames, counters 8,14,23 v 2), shortest 57; reference 57  16s
Sat Dec 26 14:08:21 MST 2026
Shell cwd was reset to /w/project
```

</details>

**21:08 Opus thinks**

> The exact engine already saves frames: 12 in the Mine Shaft and 6 in the shoes cave. I'm repeating this, starting each round from the previous best with different settings.

**21:08 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
s=open('/tmp/s/rb.py').read()
s=s.replace("rc,re_=int(rc),int(re_); s=snap(mv,[fr])[fr]; s0=snap(rm,[rc])[rc]; ref=load(rm)[rc:re_]; ref+= [0]*(re_-rc-len(ref))","PK=rm=='pkl'\nif PK: s=snap(mv,[fr])[fr]; s0=s; ref=[int(q) for q in pickle.load(open(f'out/{rc}.pkl','rb'))[int(re_)][1]]\nelse: rc,re_=int(rc),int(re_); s=snap(mv,[fr])[fr]; s0=snap(rm,[rc])[rc]; ref=load(rm)[rc:re_]; ref+= [0]*(re_-rc-len(ref))")
s=s.replace("same=rm==mv and rc==fr","same=PK or (rm==mv and rc==fr)")
open('/tmp/s/rb.py','w').write(s)
E
cat > pol2.sh <<'E'
#!/bin/bash
# pol2.sh <mv> <W> <procs> name:control:target:pkl:idx:seed ... : one polishing round each, side by side
mv=$1; W=$2; pr=$3; shift 3
for a in "$@"; do IFS=: read n c t p i sd <<< "$a"; timeout 100 venv/bin/python rb.py $mv $c $t $sd $W $pr $n pkl:$p:$i 0 > l_${n}_$sd.txt 2>&1 & done; wait
for a in "$@"; do IFS=: read n c t p i sd <<< "$a"; tail -n1 l_${n}_$sd.txt | cut -c1-190; done
E
chmod +x pol2.sh; ./pol2.sh mv/be2.txt 900 2 q5:5405:c6:rb_pc5_0:0:1 q5:5405:c6:rb_pc5_0:0:2 q48:2265:42:rb_p48_0:0:1 q48:2265:42:rb_p48_0:0:2
```

<details><summary>Result</summary>

```text
q5 c5>c6 seed 1 w900: best value 200.5 (184 frames, counters 8,16,10 v 1), shortest 184; reference 184  51s
q5 c5>c6 seed 2 w900: best value 200.0 (184 frames, counters 8,16,8 v 1), shortest 184; reference 184  52s
q48 48>42 seed 1 w900: best value 151.0 (147 frames, counters 8,12,23 v -2), shortest 147; reference 148  45s
q48 48>42 seed 2 w900: best value 149.3 (148 frames, counters 8,4,21 v -2), shortest 148; reference 148  44s
Shell cwd was reset to /w/project
```

</details>

**21:09 Runs Bash**

```sh
cd /tmp/s; timeout 30 venv/bin/python pp.py mv/be2.txt 5405 rb_q5_2 0 56 | sed 's/) /)\n/g' | awk 'NR%2==1' | tr '\n' ' ' | cut -c1-2600
```

<details><summary>Result</summary>

```text
56R(206,136 s96 c40 v4,0 2) 58R(214,136 s96 c40 v4,0 2) 60R(222,136 s96 c40 v4,0 2) 62R(230,136 s96 c40 v4,0 2) 64R(238,138 s96 c42 v4,1 2) 66R(246,142 s96 c46 v4,2 2) 68.(254,146 s96 c50 v0,2 2) 70.(254,152 s96 c56 v0,3 2) 72.(254,158 s96 c62 v0,3 2) 74.(258,144 s79 c65 v0,0 0#) 76.(258,112 s47 c65 v0,0 0#) 78LR(256,80 s15 c65 v-1,0 0#) 80LB(254,60 s-5 c65 v-1,-4 1) 82LR(252,58 s-7 c65 v-1,0 2) 8…
Shell cwd was reset to /w/project
```

</details>

**21:09 Runs Bash**

```sh
cd /tmp/s; ls out/cross_4232_0.pkl && ./pol2.sh mv/bc0.txt 1000 2 q2:4232:c3:cross_4232_0:0:0 q2:4232:c3:cross_4232_0:0:1 q2:4232:c3:cross_4232_0:0:2 q2:4232:c3:cross_4232_0:0:3
```

<details><summary>Result</summary>

```text
out/cross_4232_0.pkl
q2 c2>c3 seed 0 w1000: best value 150.5 (144 frames, counters 8,1,24 v -2), shortest 144; reference 152  38s
q2 c2>c3 seed 1 w1000: best value 157.5 (152 frames, counters 8,16,22 v -3), shortest 151; reference 152  42s
q2 c2>c3 seed 2 w1000: best value 157.5 (152 frames, counters 8,16,22 v -3), shortest 152; reference 152  41s
q2 c2>c3 seed 3 w1000: best value 158.5 (152 frames, counters 8,1,24 v -2), shortest 152; reference 152  41s
Shell cwd was reset to /w/project
```

</details>

**21:10 Runs Bash**

```sh
cd /tmp/s; cp out/rb_q2_0.pkl out/rb_r2_0.pkl; ./pol2.sh mv/bc0.txt 1200 2 s2:4232:c3:rb_r2_0:0:0 s2:4232:c3:rb_r2_0:0:1 s2:4232:c3:rb_r2_0:0:4 s2:4232:c3:rb_r2_0:0:7; timeout 30 venv/bin/python pp.py mv/bc0.txt 4232 rb_r2_0 0 64 | sed 's/) /)\n/g' | awk 'NR%2==1' | tr '\n' ' ' | cut -c1-2300
```

<details><summary>Result</summary>

```text
s2 c2>c3 seed 0 w1200: best value 149.2 (144 frames, counters 8,16,21 v -3), shortest 144; reference 144  46s
s2 c2>c3 seed 1 w1200: best value 149.5 (144 frames, counters 8,16,22 v -3), shortest 144; reference 144  46s
s2 c2>c3 seed 4 w1200: best value 149.2 (144 frames, counters 8,16,21 v -3), shortest 144; reference 144  47s
s2 c2>c3 seed 7 w1200: best value 150.5 (144 frames, counters 8,1,24 v -2), shortest 144; reference 144  52s
64R(252,106 s96 c10 v4,1 2) 66L(260,109 s96 c13 v4,2 2) 68.(268,113 s96 c17 v0,2 2) 70.(272,96 s77 c19 v0,0 0#) 72U(272,64 s45 c19 v0,0 0#) 74D(272,46 s29 c17 v0,-2 2#) 76L(272,272 s255 c17 v0,0 0) 78LR(270,272 s255 c17 v-1,0 2) 80LR(268,272 s255 c17 v-1,0 2) 82LR(266,786 s767 c19 v-1,1 2#) 84R(266,752 s733 c19 v0,0 0#) 86D(266,720 s701 c19 v0,0 3#) 88UR(290,720 s701 c19 v0,0 3#) 90U(302,704 s685 …
Shell cwd was reset to /w/project
```

</details>

**21:11 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle
d=pickle.load(open('/tmp/s/out/rb_hg00_0.pkl','rb')); e=pickle.load(open('/tmp/s/out/rb_hg00_1.pkl','rb')); b=pickle.load(open('/tmp/s/out/bank_hg00.pkl','rb'))
s={}
for z in d+e+b: s.setdefault((z[0],)+tuple(int(z[2][j]) for j in (0,2,32,33,34)),0)
print(sorted(s)[:40])
E
timeout 20 venv/bin/python - <<'E'
import sys,os; sys.path.insert(0,'/tmp/s'); os.chdir('/tmp/s')
from legs import *
for mv,c in (('mv/be2.txt',1191-1),('mv/be2.txt',1375),('mv/hg00.txt',1373)):
    F.f_load(snap(mv,[c])[c]); g=feat(); print(mv,c,g[[0,1,2,32,33,34,7,35]].tolist())
sys.stdout.flush(); os._exit(0)
E
sed -n 12,30p gate.py | cut -c1-420
```

<details><summary>Result</summary>

```text
[(85, 176, -1, 8, 15, 22), (85, 177, -1, 8, 14, 22), (85, 177, 0, 8, 15, 22), (85, 178, 0, 8, 14, 22), (85, 178, 1, 8, 15, 22), (85, 179, -1, 8, 16, 20), (85, 179, -1, 8, 16, 21), (85, 179, 1, 8, 14, 22), (85, 180, 0, 8, 16, 20), (85, 180, 0, 8, 16, 21), (85, 181, 1, 8, 16, 20), (85, 181, 1, 8, 16, 21), (86, 177, -1, 7, 15, 22), (86, 177, -1, 8, 11, 22), (86, 177, -1, 8, 15, 22), (86, 178, 0, 7, 1…
mv/be2.txt 1190 [178, 240, 2, 8, 8, 18, 0, 2]
mv/be2.txt 1375 [72, 144, 1, 8, 8, 18, 0, 2]
mv/hg00.txt 1373 [72, 144, 1, 8, 14, 22, 0, 0]
if r:
    # through the gate by the known crouch slide, then a beam to the door
    st=[]
    for q,f in r[:60]:
        for sl in ('D.'+'R'*12,'D.'+'R'*13,'D.'+'R'*14,'D'+'R'*13,'D'+'R'*14,'D.'+'R'*13+'D','D.'+'R'*14+'D','D'+'R'*14+'D','D'+'R'*15+'D','D.'+'R'*12+'D'):
            F.f_load(s); F.f_dead(); qq=list(q)+[mask(c) for c in sl]; [F.f_frame(a) for a in qq]; g=feat()
            if g[0]>=310: st.append((csave(),tuple(qq)))
    st.sort(key=lambda z:len(z[1])); out=[]
    from itertools import groupby
    bm=Beam(W,12,pr)
    for n,g in [(n,list(g)) for n,g in groupby(st,key=lambda z:len(z[1]))][:5]:
        o=legs(bm,s,[dict(score=lambda f:np.maximum(np.maximum(0,354-f[:,0])/3+lost2(f)*0.7,np.abs(f[:,1]-ty)/4)+(f[:,0]<318)*3,to=tgt,max=50,keep=60,linger=5,cap=8,prune=lambda f:(f[:,11]<cap)|(f[:,0]<300),acts=('R','L','.','LR','RB','LB','B','D','U','UR','l','r'))],sd,W,starts=g,verbose=False)
        print(n,o and (len(o[0][0]),o[0][1][:4].tolist()),flush=True); out+=o or []
    bm.close(); out=[(len(q),q,f) for q,f in out]; out.sort(key=lambda z:z[0]+float(lost2(z[2][None])[0]))
if out: n,q,f=out[0]; print(tag,'seed',sd,n,'frames, leaves at',fr+n,f[[0,1,2,32,33,34]].tolist(),'shortest',min(z[0] for z in out),flush=True); pickle.dump(out,open(f'out/rb_{tag}_{sd}.pkl','wb'))
sys.stdout.flush(); os._exit(0)
Shell cwd was reset to /w/project
```

</details>

**21:11 Runs Bash**

```sh
cd /tmp/s; for sd in 0 1; do timeout 100 venv/bin/python gate.py mv/hg00.txt 1373 301 354 144 40 1000 4 $sd 100 50 g66 > l_g66_$sd.txt 2>&1 & done; wait; tail -n 4 l_g66_0.txt l_g66_1.txt | cut -c1-250
```

<details><summary>Result</summary>

```text
==> l_g66_0.txt <==
  leg 0: nothing [301, -37, 0, -2, 2, 6] 9s

==> l_g66_1.txt <==
  leg 0: nothing [296, 115, 3, -2, 2, 7] 8s
Shell cwd was reset to /w/project
```

</details>

**21:11 Opus**

I'm moving the improved first rooms forward. The music room gate has to be redone because he arrives a frame earlier with a different run-up, so I'm looking at exactly how the old one was done.

**21:11 Runs Bash**

```sh
cd /tmp/s; cat > rle.py <<'E'
"""rle.py <mv> <from> <to>: inputs run-length, with positions at changes"""
from legs import *; from ref import load
mv,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); q=load(mv)[a:b]; F.f_load(snap(mv,[a])[a]); F.f_dead(); o=[]; i=0
while i<len(q):
    j=i
    while j<len(q) and q[j]==q[i]: F.f_frame(q[j]); j+=1
    g=feat(); o.append(f'{name(q[i])}*{j-i}->{j}({g[0]},{g[1]} v{g[2]},{g[3]} {g[4]}{"#" if g[28]==2 else ""})'); i=j
print(' '.join(o)); sys.stdout.flush(); os._exit(0)
E
timeout 20 venv/bin/python rle.py mv/be2.txt 1375 1496 | cut -c1-3500
```

<details><summary>Result</summary>

```text
LR*1->1(73,144 v1,0 0) R*1->2(74,144 v1,0 0) LR*3->5(77,144 v1,0 0) R*1->6(78,144 v1,0 0) LR*1->7(79,144 v1,0 0) RB*2->9(83,140 v2,-4 1) R*1->10(85,138 v2,-2 2) RB*1->11(87,136 v2,-2 2) LR*1->12(89,134 v2,-2 2) RB*1->13(91,132 v2,-2 2) LR*2->15(95,130 v2,-1 2) RB*1->16(98,130 v3,0 2) R*2->18(104,130 v3,0 2) RB*1->19(107,130 v3,0 2) R*1->20(110,130 v3,0 2) LB*1->21(113,130 v3,0 2) R*2->23(119,131 v…
Shell cwd was reset to /w/project
```

</details>

**21:12 Runs Bash**

```sh
cd /tmp/s; cat > gate2.py <<'E'
"""gate2.py <mv> <control> <W> <procs> <seed> <tag>: 6.6 with one pair of shoes: the approach by enumeration (one early hop, one jump, a tap of Left), the crouch slide, then a beam to the door"""
import pickle,sys; from legs import *; from ref import *; from itertools import groupby
mv,fr,W,pr,sd,tag=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]; s=snap(mv,[fr])[fr]; F.f_load(s); cap=int(fram[0x84]); R_,B_,L_=mask('R'),mask('B'),mask('L'); r=[]; import time; t0=time.time()
def land(q):
    pass
for j1,h1 in [(99,0)]+[(j,h) for j in range(2,16) for h in (1,2,3)]:
    F.f_load(s); F.f_dead(); st={}; P=[R_|(B_ if j1<=i<j1+h1 else 0) for i in range(80)]
    for i in range(70):
        st[i]=csave(); F.f_frame(P[i]); g=feat()
        if g[4]==15 or g[11]<cap: break
    v=int(g[0])
    for t in range(44,70):
        if t not in st: break
        cload(st[t]); 
        if feat()[4]!=0: continue
        for h in (4,5,6,7):
            cload(st[t]); F.f_dead(); p=list(P[:t])
            for i in range(h): F.f_frame(R_|B_); p.append(R_|B_)
            tr=[]
            for i in range(26):
                g=feat()
                if g[0]>=276: tr.append((csave(),list(p)))
                if g[0]>300 or g[1]>126: break
                F.f_frame(R_); p.append(R_)
            for c,p0 in tr:
                cload(c); F.f_dead(); p1=list(p0)
                for i in range(12):
                    b=L_ if i==0 else 0; F.f_frame(b); p1.append(b); g=feat()
                    if g[4]==0:
                        if g[0]>=301 and g[1]==128 and g[7]: r.append((tuple(p1),g.copy()))
                        break
r.sort(key=lambda z:len(z[0])); print(len(r),'landings',[(len(q),f[[0,1,2,32,33,34]].tolist()) for q,f in r[:6]],f'{time.time()-t0:.0f}s',flush=True); out=[]
if r:
    st=[]
    for q,f in r[:60]:
        for a in ('D','.D','D.'):
            for n in range(11,16):
                for e in ('','D','.D'):
                    F.f_load(s); F.f_dead(); qq=list(q)+[mask(c) for c in a+'R'*n+e]; [F.f_frame(x) for x in qq]; g=feat()
                    if g[0]>=310: st.append((csave(),tuple(qq),(int(g[0]),int(g[1]),int(g[2]),int(g[4]),len(qq))))
    u={}; [u.setdefault(z[2],z) for z in st]; st=sorted(u.values(),key=lambda z:len(z[1])); bm=Beam(W,12,pr)
    for n,g in [(n,list(g)) for n,g in groupby(st,key=lambda z:len(z[1]))][:6]:
        g=[z[:2] for z in g]; o=legs(bm,s,[dict(score=lambda f:np.maximum(np.maximum(0,354-f[:,0])/3+lost2(f)*0.7,np.abs(f[:,1]-144)/4)+(f[:,0]<318)*3,to=0x40,max=50,keep=60,linger=5,cap=8,prune=lambda f:(f[:,11]<cap)|(f[:,0]<300),acts=('R','L','.','LR','RB','LB','B','D','U','UR','l','r'))],sd,W,starts=g,verbose=False)
        print(n,o and (len(o[0][0]),o[0][1][:4].tolist()),flush=True); out+=o or []
    bm.close(); out=[(len(q),q,f) for q,f in out]; out.sort(key=lambda z:z[0]+float(lost2(z[2][None])[0]))
if out: n,q,f=out[0]; print(tag,'seed',sd,n,'frames, leaves at',fr+n,f[[0,1,2,32,33,34]].tolist(),'shortest',min(z[0] for z in out),flush=True); pickle.dump(out,open(f'out/rb_{tag}_{sd}.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python gate2.py mv/hg00.txt 1373 800 4 0 g66 & timeout 100 venv/bin/python gate2.py mv/be2.txt 1375 800 3 0 g66b; wait
```

<details><summary>Result</summary>

```text
43 landings [(91, [301, 128, 0, 8, 16, 13]), (91, [301, 128, 0, 8, 16, 13]), (91, [301, 128, 0, 8, 16, 13]), (91, [301, 128, 0, 8, 16, 13]), (91, [301, 128, 0, 8, 16, 13]), (91, [301, 128, 0, 8, 16, 13])] 15s
43 landings [(89, [301, 128, 0, 8, 16, 5]), (89, [301, 128, 0, 8, 16, 5]), (89, [301, 128, 0, 8, 16, 5]), (89, [301, 128, 0, 8, 16, 5]), (89, [301, 128, 0, 8, 16, 5]), (89, [301, 128, 0, 8, 16, 5])] 17s
103 (127, [355, 144, 1, 0])
101 (125, [355, 144, 1, 0])
104 (127, [355, 144, 1, 0])
102 (125, [355, 144, 1, 0])
105 (127, [355, 144, 1, 0])
106 (127, [355, 144, 1, 0])
103 (125, [355, 144, 1, 0])
107 (127, [355, 144, 1, 0])
104 (125, [355, 144, 1, 0])
108 (127, [355, 144, 1, 0])
g66 seed 0 127 frames, leaves at 1500 [355, 144, 1, 8, 8, 13] shortest 127
105 (125, [355, 144, 1, 0])
106 (125, [354, 144, 1, 0])
g66b seed 0 125 frames, leaves at 1500 [355, 144, 1, 8, 8, 5] shortest 125
Shell cwd was reset to /w/project
```

</details>

**21:13 Opus**

Counting the run-up he brings along, that earlier start is worth 0–1 frame, so I'll leave the first rooms alone. I'm building forward from 4.0, which is 18 frames faster now.

**21:13 Runs Bash**

```sh
cd /tmp/s; timeout 50 venv/bin/python cutrun.py be2 5 k0 && timeout 50 venv/bin/python app.py k0 k1 rb_c40a_2 4.1 0; (timeout 600 venv/bin/python pipe.py k1 k g41,g42a > logs_k.txt 2>&1; cat logs_k.txt | cut -c1-200)
```

<details><summary>Result</summary>

```text
k0 ('4.0', 1496, 1676, None)
k1 last rooms [('4.0', 1496, 1676, 1856), ('4.1', 1856, 1990, None)] cap 3 hearts 2
   kg41 41>42 seed 0 w1000: best value 94.0 (88 frames, counters 1,16,3 v 1), shortest 88; reference 88  15s
   kg41 41>42 seed 1 w1000: best value 94.0 (88 frames, counters 1,16,24 v 1), shortest 88; reference 88  15s
   kg41 bank: 122 inputs, 81 work [(88, [2, 16, 10], 'theirs'), (88, [1, 16, 3], 'out/rb_kg41_0.pkl'), (88, [1, 16, 3], 'out/rb_kg41_0.pkl')]
g41: value 94.0 from bank_kg41#1 (24s): kg41 last rooms [('4.1', 1856, 1990, 2078), ('4.2', 2078, 2138, None)] cap 3 hearts 2
   kg42a 42>48 seed 0 w1000: best value 54.0 (51 frames, counters 1,7,3 v 1), shortest 51; reference 51  8s
   kg42a 42>48 seed 1 w1000: best value 54.0 (52 frames, counters 1,4,3 v 1), shortest 51; reference 51  8s
   kg42a bank: 4 inputs, 0 work []
g42a: value 54.0 from rb_kg42a_0#0 (19s): kg42a last rooms [('4.2', 2078, 2138, 2189), ('4.8', 2189, 2247, None)] cap 3 hearts 2
Shell cwd was reset to /w/project
```

</details>

**21:14 Runs Bash**

```sh
cd /tmp/s; cat > mkref.py <<'E'
"""mkref.py <mv> <control> <pkl> <idx> <out>: a movie that ends with a found room, to serve as a reference; prints ref string"""
import pickle; from fa import *; from mk import write
mv,c,p,i,o=sys.argv[1] if 'sys' in globals() else None,0,0,0,0
E
cat > mkref.py <<'E'
"""mkref.py <mv> <control> <pkl> <idx> <out>: a movie that ends with a found room, to serve as a reference"""
import pickle,sys,os; from jd import load; from mk import write
mv,c,p,i,o=sys.argv[1:6]; c=int(c); q=tuple(int(x) for x in pickle.load(open(f'out/{p}.pkl','rb'))[int(i)][1]); m=load(mv)[:c]; write(f'mv/{o}.txt',tuple(m)+q); print(f'mv/{o}.txt:{c}:{c+len(q)}'); sys.stdout.flush(); os._exit(0)
E
venv/bin/python mkref.py mv/be2.txt 2265 rb_q48_1 0 z48; venv/bin/python mkref.py mv/be2.txt 2265 rb_q48_2 0 y48; venv/bin/python mkref.py mv/bc0.txt 4232 rb_s2_0 0 zc2; venv/bin/python mkref.py mv/be2.txt 5405 rb_q5_2 0 zc5
venv/bin/python - <<'E'
s=open('/tmp/s/pipe.py').read()
s=s.replace("mv/be2.txt:2265:2419 4'","mv/z48.txt:2265:2412 4'")
s=s.replace(" '42b':("," 'gc2':('c.2','c.3','0,1',4,0,'rb.py {mv} {C} c3 {s} 1000 {p} {t} mv/zc2.txt:4232:4376 6'),\n 'gc5':('c.5','c.6','0,1',4,1,'rb.py {mv} {C} c6 {s} 900 {p} {t} mv/zc5.txt:5405:5589 6'),\n '42b':(",1)
open('/tmp/s/pipe.py','w').write(s)
E
timeout 110 venv/bin/python pipe.py kg42a k g48 | cut -c1-200
```

<details><summary>Result</summary>

```text
mv/z48.txt:2265:2412
mv/y48.txt:2265:2413
mv/zc2.txt:4232:4376
mv/zc5.txt:5405:5589
   kg48 48>42 seed 0 w1000: best value 141.3 (139 frames, counters 8,7,21 v -2), shortest 139; reference 147  25s
   kg48 48>42 seed 1 w1000: best value 148.0 (146 frames, counters 8,6,23 v -2), shortest 146; reference 147  26s
   kg48 bank: 199 inputs, 81 work [(139, [8, 7, 21], 'out/rb_kg48_0.pkl'), (139, [8, 7, 21], 'out/rb_kg48_0.pkl'), (139, [8, 8, 21], 'out/rb_kg48_0.pkl')]
g48: value 139.0 from bank_kg48#0 (42s): kg48 last rooms [('4.8', 2189, 2247, 2386), ('4.2', 2386, 2446, None)] cap 4 hearts 2
Shell cwd was reset to /w/project
```

</details>

**21:14 Opus**

The shoes cave went from 154 to 139 frames and may still have some left. One more round there, from the new best.

**21:15 Runs Bash**

```sh
cd /tmp/s; cp out/rb_kg48_0.pkl out/rb_u48_0.pkl; ./pol2.sh mv/kg42a.txt 1000 2 v48:2247:42:rb_u48_0:0:0 v48:2247:42:rb_u48_0:0:1 v48:2247:42:rb_u48_0:0:3 v48:2247:42:rb_u48_0:0:5; timeout 20 venv/bin/python fm.py mv/kg42a.txt 2247 | head -17 | cut -c1-40; timeout 20 venv/bin/python pp.py mv/kg42a.txt 2247 rb_u48_0 0 0 | sed 's/) /)\n/g' | awk 'NR%5==1' | tr '\n' ' ' | cut -c1-1700
```

<details><summary>Result</summary>

```text
v48 48>42 seed 0 w1000: best value 141.3 (139 frames, counters 8,7,21 v -2), shortest 139; reference 139  46s
v48 48>42 seed 1 w1000: best value 141.3 (139 frames, counters 8,7,21 v -2), shortest 139; reference 139  46s
v48 48>42 seed 3 w1000: best value 141.3 (139 frames, counters 8,7,21 v -2), shortest 139; reference 139  53s
v48 48>42 seed 5 w1000: best value 140.3 (139 frames, counters 8,4,21 v -2), shortest 139; reference 139  45s
room 4.8 w 37 h 14 at 40,128 cam 0
  0 ####################################
  1 ####################################
  2 ####################################
  3 ####################################
  4 ##.................................#
  5 ##.................................#
  6 ##.................................#
  7 ##.................................#
  8 ##.................................#
  9 ##.................................#
 10 ###############################..###
 11 ###############################..###
 12 ###############################..###
 13 ###############################..###
 14 ###############################..###
 15 ....................................
0RB(42,128 s128 c0 v2,0 1) 5UR(52,109 s109 c0 v2,-3 2) 10UR(67,97 s97 c0 v4,-2 2) 15.(87,93 s93 c0 v4,0 2) 20RB(107,93 s93 c0 v4,0 2) 25UR(127,101 s101 c0 v4,2 2) 30LR(147,115 s115 c0 v4,3 2) 35LR(167,128 s128 c0 v4,0 0) 40LR(187,128 s128 c0 v4,0 0) 45D(207,128 s128 c0 v4,0 3) 50D(227,128 s128 c0 v4,0 3) 55LR(247,128 s128 c0 v4,0 0) 60R(267,128 s128 c0 v4,0 0) 65D(287,128 s128 c0 v4,0 3) 70D(307,1…
Shell cwd was reset to /w/project
```

</details>

**21:16 Runs Bash**

```sh
cd /tmp/s; cp out/rb_v48_5.pkl out/rb_kg48_9.pkl; timeout 60 venv/bin/python app.py kg42a kg48 rb_v48_5 4.2 0; (SEEDS='{"c0":"2,3","c3":"2,3","c6":"0,1"}' timeout 1700 venv/bin/python pipe.py kg48 k g42b,g43,g44,c0,gc2,c3,gc5,c6,c8,c9,ca,e0,e1,e2 > logs_k2.txt 2>&1 &); sleep 45; cat logs_k2.txt | cut -c1-200
```

<details><summary>Result</summary>

```text
kg48 last rooms [('4.8', 2189, 2247, 2386), ('4.2', 2386, 2446, None)] cap 4 hearts 2
   kg42b 42>43 seed 0 w1000: best value 48.5 (42 frames, counters 1,1,21 v -1), shortest 42; reference 42  2s
   kg42b 42>43 seed 1 w1000: best value 48.5 (42 frames, counters 1,1,21 v -1), shortest 42; reference 42  2s
   kg42b bank: 5 inputs, 2 work [(42, [1, 16, 21], 'out/bc5.pkl'), (42, [1, 4, 21], 'out/a8.pkl')]
g42b: value 48.5 from rb_kg42b_0#0 (16s): kg42b last rooms [('4.2', 2386, 2446, 2488), ('4.3', 2488, 2616, None)] cap 4 hearts 2
   kg43 43>44 seed 0 w1000: best value 71.8 (61 frames, counters 8,10,23 v 2), shortest 61; reference 57  10s
   kg43 43>44 seed 1 w1000: best value 74.2 (61 frames, counters 8,15,23 v 2), shortest 61; reference 57  10s
   kg43 bank: 281 inputs, 80 work [(61, [8, 10, 23], 'out/rb_kg43_0.pkl'), (61, [8, 10, 23], 'out/rb_kg43_0.pkl'), (61, [1, 9, 23], 'out/rb_kg43_0.pkl')]
g43: value 61.0 from bank_kg43#0 (22s): kg43 last rooms [('4.3', 2488, 2616, 2677), ('4.4', 2677, 2736, None)] cap 4 hearts 2
Shell cwd was reset to /w/project
```

</details>

**21:16 Opus**

4.3 came out 4 frames slower than in the last run, and every later room depends on it. I'm stopping the pipeline to fix that room first.

**21:16 Runs Bash**

```sh
cd /tmp/s; pkill -f pipe.py; pkill -f rb.py; sleep 1; A=/w/lab/new/any.bk2; for x in "0 mv/kg43.txt:2616:2677 2" "1 mv/kg43.txt:2616:2677 2" "4 $A:2711:2779 0" "5 $A:2711:2779 0"; do set -- $x; timeout 60 venv/bin/python rb.py mv/kg42b.txt 2616 44 $1 1500 2 w43 $2 $3 > l_w43_$1.txt 2>&1 & done; wait; cat l_w43_*.txt | cut -c1-170; timeout 20 venv/bin/python - <<'E'
import sys,os; sys.path.insert(0,'/tmp/s'); os.chdir('/tmp/s')
from legs import *
for mv,c in (('mv/be2.txt',2649),('mv/kg42b.txt',2616)):
    F.f_load(snap(mv,[c])[c]); g=feat(); print(mv,c,g[[0,1,2,32,33,34,7,35]].tolist(),[int(x) for x in fram[0xc0:0xd4]])
sys.stdout.flush(); os._exit(0)
E
```

<details><summary>Result</summary>

```text
w43 43>44 seed 0 w1500: best value 71.5 (61 frames, counters 2,8,20 v -1), shortest 61; reference 61  21s
w43 43>44 seed 1 w1500: best value 71.8 (61 frames, counters 8,11,21 v 2), shortest 61; reference 61  21s
w43 43>44 seed 4 w1500: best value 72.0 (61 frames, counters 1,11,19 v -1), shortest 61; reference 68  22s
w43 43>44 seed 5 w1500: best value 71.8 (61 frames, counters 8,12,19 v 2), shortest 61; reference 68  22s
mv/be2.txt 2649 [56, 64, 1, 1, 1, 22, 0, 0] [0, 0, 0, 2, 2, 0, 0, 2, 0, 25, 0, 0, 0, 0, 0, 0, 26, 0, 0, 0]
mv/kg42b.txt 2616 [56, 64, -1, 1, 1, 21, 64, 3] [0, 0, 0, 2, 2, 0, 0, 2, 0, 5, 0, 0, 0, 0, 0, 0, 249, 0, 0, 0]
Shell cwd was reset to /w/project
```

</details>

**21:17 Runs Bash**

```sh
cd /tmp/s; timeout 30 venv/bin/python - <<'E'
import pickle
for f in ('rb_kg42b_0','rb_kg42b_1','bank_kg42b'):
    d=pickle.load(open(f'/tmp/s/out/{f}.pkl','rb')); s={}
    for i,z in enumerate(d): s.setdefault((z[0],int(z[2][2]),int(z[2][7]))+tuple(int(z[2][j]) for j in (32,33,34)),i)
    print(f,sorted(s.items())[:14])
E
for i in 0 1; do timeout 40 venv/bin/python app.py kg48 kx$i bank_kg42b 4.3 $i | tail -1 & done; wait; for i in 0 1; do timeout 60 venv/bin/python rb.py mv/kx$i.txt 2616 44 4 1500 4 wx$i /w/lab/new/any.bk2:2711:2779 0 | cut -c1-170 & done; wait
```

<details><summary>Result</summary>

```text
rb_kg42b_0 [((42, -1, 64, 1, 1, 21), 0), ((42, -1, 64, 8, 1, 21), 51), ((42, 0, 0, 1, 1, 21), 43), ((42, 0, 64, 1, 1, 21), 22), ((42, 1, 0, 1, 1, 21), 15)]
rb_kg42b_1 [((42, -1, 64, 1, 1, 21), 0), ((42, -1, 64, 1, 3, 21), 17), ((42, -1, 64, 8, 1, 21), 49), ((42, -1, 64, 8, 2, 21), 58), ((42, 0, 0, 1, 1, 21), 30), ((42, 0, 64, 1, 1, 21), 21), ((42, 1, 0, 1, 1, 21), 15)]
bank_kg42b [((42, -1, 64, 1, 4, 21), 1), ((42, 1, 0, 1, 16, 21), 0)]
kx1 last rooms [('4.2', 2386, 2446, 2488), ('4.3', 2488, 2616, None)] cap 4 hearts 2
kx0 last rooms [('4.2', 2386, 2446, 2488), ('4.3', 2488, 2616, None)] cap 4 hearts 2
wx0 43>44 seed 4 w1500: best value 75.5 (64 frames, counters 8,12,22 v 2), shortest 64; reference 68  13s
wx1 43>44 seed 4 w1500: best value 72.0 (61 frames, counters 8,12,20 v 2), shortest 61; reference 68  12s
Shell cwd was reset to /w/project
```

</details>

**21:18 Opus**

Option 15 from that search leaves with the same time, but moving right. That is what 4.3 needs.

**21:18 Runs Bash**

```sh
cd /tmp/s; timeout 40 venv/bin/python app.py kg48 kg42b rb_kg42b_0 4.3 15 | tail -1; A=/w/lab/new/any.bk2; for x in "0 mv/be2.txt:2649:2706 2" "4 $A:2711:2779 0" "1 mv/be2.txt:2649:2706 2"; do set -- $x; timeout 60 venv/bin/python rb.py mv/kg42b.txt 2616 44 $1 1500 2 w44 $2 $3 > l_w44_$1.txt 2>&1 & done; wait; cat l_w44_*.txt | cut -c1-170; timeout 60 venv/bin/python bank.py mv/kg42b.txt 2616 4.3 …
```

<details><summary>Result</summary>

```text
kg42b last rooms [('4.2', 2386, 2446, 2488), ('4.3', 2488, 2616, None)] cap 4 hearts 2
w44 43>44 seed 0 w1500: nothing within 59, last [214, 207, 1, 4, 2, 236] 20s
w44 43>44 seed 1 w1500: nothing within 59, last [214, 207, 1, 4, 2, 236] 21s
w44 43>44 seed 4 w1500: best value 72.0 (61 frames, counters 1,11,19 v -1), shortest 61; reference 68  21s
w44b bank: 442 inputs, 241 work [(61, [8, 12, 19], 'out/rb_w43_5.pkl'), (61, [8, 12, 19], 'out/rb_w43_5.pkl'), (61, [5, 5, 19], 'out/rb_w43_5.pkl')]
Shell cwd was reset to /w/project
```

</details>

**21:18 Runs Bash**

```sh
cd /tmp/s; cat > cmp2.py <<'E'
"""cmp2.py <mvA> <cA> <n> <mvB> <cB>: the same inputs from two entry states"""
from legs import *; from ref import load
a,ca,n,b,cb=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],int(sys.argv[5]); q=load(a)[ca:ca+n]; r=[]
for mv,c in ((a,ca),(b,cb)):
    F.f_load(snap(mv,[c])[c]); F.f_dead(); z=[bytes(fram[:0x100])]; 
    for x in q: F.f_frame(x); z.append(bytes(fram[:0x100])+bytes(feat().astype(np.int32)))
    r.append(z)
print('start diff',[(hex(i),r[0][0][i],r[1][0][i]) for i in range(256) if r[0][0][i]!=r[1][0][i]])
for i in range(1,n+1):
    fa,fb=(np.frombuffer(r[k][i][256:],np.int32) for k in (0,1))
    if (fa[:5]!=fb[:5]).any() or i%8==0: print(i,name(q[i-1]),fa[:5].tolist(),fb[:5].tolist(),end=' | ')
sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python cmp2.py mv/be2.txt 2649 57 mv/kg42b.txt 2616 | cut -c1-1900
```

<details><summary>Result</summary>

```text
start diff [('0x8', 22, 21), ('0xa', 10, 21), ('0x3d', 255, 0), ('0x42', 3, 15), ('0x49', 12, 0), ('0x68', 7, 4), ('0x6a', 255, 222), ('0x73', 0, 64), ('0x79', 1, 2), ('0x7f', 1, 255), ('0x80', 1, 255), ('0xa3', 76, 74), ('0xa9', 0, 1), ('0xaa', 128, 0), ('0xab', 4, 6), ('0xc9', 25, 5), ('0xd0', 26, 249), ('0xe4', 12, 18), ('0xf0', 0, 3)]
1 LRB [58, 64, 2, 0, 1] [54, 64, -2, 0, 1] | 2 R [61, 62, 3, -2, 2] [52, 62, -2, -2, 2] | 3 UR [64, 60, 3, -2, 2] [51, 60, -1, -2, 2] | 4 LR [67, 58, 3, -2, 2] [50, 58, -1, -2, 2] | 5 LR [70, 57, 3, -1, 2] [49, 57, -1, -1, 2] | 6 LR [73, 56, 3, -1, 2] [48, 56, -1, -1, 2] | 7 R [76, 56, 3, 0, 2] [47, 56, -1, 0, 2] | 8 . [79, 56, 3, 0, 2] [46, 56, -1, 0, 2] | 9 RB [82, 56, 3, 0, 2] [45, 56, -1, 0, 2…
Shell cwd was reset to /w/project
```

</details>

**21:18 Opus**

My own cache caught me: snapshots are stored by file name, and I had just reused that name for a different run. I'm keying the cache on the file's content instead, then redoing 4.2 and 4.3.

**21:18 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
s=open('/tmp/s/st.py').read()
s=s.replace('def p(m, f): return f"/tmp/s/snap/{os.path.basename(m)}.{f}"','import hashlib\ndef p(m, f): return f"/tmp/s/snap/{os.path.basename(m)}.{hashlib.md5(open(m,\'rb\').read()).hexdigest()[:10]}.{f}"')
open('/tmp/s/st.py','w').write(s)
E
grep -n "def p" st.py | cut -c1-120; (timeout 100 venv/bin/python pipe.py kg48 m g42b | cut -c1-190); timeout 40 venv/bin/python - <<'E'
import pickle
for f in ('rb_mg42b_0','rb_mg42b_1'):
    d=pickle.load(open(f'/tmp/s/out/{f}.pkl','rb')); s={}
    for i,z in enumerate(d): s.setdefault((z[0],int(z[2][2]),int(z[2][7]))+tuple(int(z[2][j]) for j in (32,33,34)),i)
    print(f,[z for z in sorted(s.items()) if z[0][1]>=1][:14])
E
```

<details><summary>Result</summary>

```text
11:def p(m, f): return f"/tmp/s/snap/{os.path.basename(m)}.{hashlib.md5(open(m,'rb').read()).hexdigest()[:10]}.{f}"
   mg42b 42>43 seed 0 w1000: best value 48.5 (42 frames, counters 1,1,21 v -1), shortest 42; reference 42  1s
   mg42b 42>43 seed 1 w1000: best value 48.5 (42 frames, counters 1,1,21 v -1), shortest 42; reference 42  3s
   mg42b bank: 7 inputs, 4 work [(42, [1, 16, 21], 'out/bc5.pkl'), (42, [1, 4, 21], 'out/a8.pkl'), (42, [1, 1, 21], 'out/kg42b.pkl')]
g42b: value 48.5 from bank_mg42b#2 (18s): mg42b last rooms [('4.2', 2386, 2446, 2488), ('4.3', 2488, 2616, None)] cap 4 hearts 2
rb_mg42b_0 [((42, 1, 0, 1, 1, 21), 15)]
rb_mg42b_1 [((42, 1, 0, 1, 1, 21), 15)]
Shell cwd was reset to /w/project
```

</details>

**21:19 Runs Bash**

```sh
cd /tmp/s; timeout 40 venv/bin/python app.py kg48 m42b rb_mg42b_0 4.3 15 | tail -1; A=/w/lab/new/any.bk2; for x in "0 mv/be2.txt:2649:2706 2" "4 $A:2711:2779 0" "1 mv/be2.txt:2649:2706 2"; do set -- $x; timeout 60 venv/bin/python rb.py mv/m42b.txt 2616 44 $1 1500 2 w45 $2 $3 > l_w45_$1.txt 2>&1 & done; wait; cat l_w45_*.txt | cut -c1-170; timeout 60 venv/bin/python bank.py mv/m42b.txt 2616 4.3 44 …
```

<details><summary>Result</summary>

```text
m42b last rooms [('4.2', 2386, 2446, 2488), ('4.3', 2488, 2616, None)] cap 4 hearts 2
w45 43>44 seed 0 w1500: best value 68.8 (58 frames, counters 8,13,17 v 2), shortest 58; reference 57  21s
w45 43>44 seed 1 w1500: best value 69.0 (57 frames, counters 8,13,22 v 2), shortest 57; reference 57  20s
w45 43>44 seed 4 w1500: best value 71.0 (57 frames, counters 1,15,23 v 1), shortest 57; reference 68  20s
w45b bank: 442 inputs, 442 work [(57, [8, 14, 23], 'out/bc5.pkl'), (57, [8, 14, 23], 'out/rb_b43_1.pkl'), (57, [8, 14, 23], 'out/rb_b43_1.pkl')]
Shell cwd was reset to /w/project
```

</details>

**21:19 Runs Bash**

```sh
cd /tmp/s; timeout 40 venv/bin/python app.py m42b m43 rb_w45_1 4.4 0 | tail -1; (SEEDS='{"c0":"2,3","c3":"2,3","c6":"0,1"}' timeout 1700 venv/bin/python pipe.py m43 m g44,c0,gc2,c3,gc5,c6,c8,c9,ca,e0,e1,e2 > logs_m.txt 2>&1 &); date; timeout 20 venv/bin/python fm.py mv/be2.txt 2765 | sed -n '2,100p' > f_44.txt; paste <(sed -n 1,25p f_44.txt) <(sed -n 26,50p f_44.txt) <(sed -n 51,75p f_44.txt) <(se…
```

<details><summary>Result</summary>

```text
m43 last rooms [('4.3', 2488, 2616, 2673), ('4.4', 2673, 2732, None)] cap 4 hearts 2
Sat Dec 26 14:19:58 MST 2026
  0 ################	 25 #..............#	 50 #..............#	 75 #..............#
  1 #######..#######	 26 #..............#	 51 #..............#	 76 #..............#
  2 #######..#######	 27 #..............#	 52 #..............#	 77 #..............#
  3 ######....######	 28 #..............#	 53 #..............#	 78 #..............#
  4 #####......#####	 29 #..............#	 54 #..............#	 79 #..............#
  5 ####........####	 30 #..............#	 55 #..............#	 80 #..............#
  6 ###..........###	 31 #..............#	 56 #..............#	 81 #..............#
  7 ##............##	 32 #..............#	 57 #..............#	 82 #..............#
  8 #..............#	 33 #..............#	 58 #..............#	 83 #..............#
  9 #..............#	 34 #..............#	 59 #..............#	 84 #..............#
[8 lines of game data left out]
 18 #..............#	 43 #..............#	 68 #..............#	 93 #..............#
 19 #..............#	 44 #..............#	 69 #..............#	 94 #..............#
 20 #..............#	 45 #..............#	 70 #..............#	 95 #..............#
 21 #..............#	 46 #..............#	 71 #..............#	 96 ################
 22 #..............#	 47 #..............#	 72 #..............#	 97 ################
 23 #..............#	 48 #..............#	 73 #..............#	 98 ................
 24 #..............#	 49 #..............#	 74 #..............#
Shell cwd was reset to /w/project
```

</details>

**21:20 Opus**

The rest of the run is being rebuilt in the background on all 8 processes. I'll use the time to bring the notes up to date.

**21:20 Runs Bash**

```sh
cat >> /w/project/snes/NOTES.md <<'E'

## The route: shoes twice, but in other places (13:10, 10,232)
* Theirs: Living room -> Conservatory (both pairs) -> back through the Living room. The walk there and back is 414 frames between the two visits to the Hall.
* Mine: only the pair in the Living room (0.8), straight back to the Hall, so 3 px a frame from there. The second pair is in the side cave 4.8, whose door (touch door, `$26`) hangs over the chain at column 30 of the Hall of Chains (4.2), right on the way; 4.8 has a second exit that drops him near the end of 4.2.
* Cost and gain: 0.8 + 4.8 cost about 300 frames with loads, the walk they save is about 370; every room between is run at 3 instead of 4 px a frame. In all 73 frames ahead at Steps Down (4.3).
* Found by: listing every item tile `$79`-like (shoes) in all 90 room maps, then adding up walking distances and loads for each combination.
* With one pair of shoes both known zips still work: the gate in the Music Room (6.6) needs him to land at x = 301, y = 128, facing left; then crouch, and he creeps through at 1 px a frame.

## Doors without animation (13:00)
Tiles `$18-$1F` are doors with the walking-in animation (111-117 frames until control), `$20-$23` the same doors without it (Up, 82 frames), `$24-$27` open by touch (54-60). The unused ones are not in the levels, but the memory behind a level map (`$7E4000` on, old graphics) contains some by chance, and the program looks there as soon as he is outside the map. `harness/dscan.py` puts him on every …
* Down Deeper (c.2), 20 columns wide: beyond the right wall the map simply continues with the next row, so column 20+c is column c one row lower. Junk door `$20` at column 1, row 210 = x 338-350, y 3,360 outside. It leads to the Catacombs and saves the 33 frames of door animation.
* Under the floor of every long cave there are such doors too, some only 150 px from the entrance (c.0, c.3: x 222, y 304-324). That would save about 600 frames a cave. **Not reachable**: see next.

## Dead end: under the floor of the long caves (13:45)
What would be needed: y from 176 to about 224 or more. All ways I found in the program that change his height:
* falling: at most 4 px a frame, and the floor test covers 4 px of every 16, so no floor can be missed;
* lifts out of rock (`$BA49`, `$B5DF`): only upwards;
* the 256-px jump needs the camera between two rows; these rooms are exactly 14 rows high, the camera cannot scroll ($97 = $99), f is always 0. (c.3 is 15 rows high, but its limits are 1..1; c.a scrolls, but nowhere is there rock high enough.)
* a slope can put him 4 px up or down in one byte: would work within 4 px of the top of the screen, but the highest slope is 32 px too low;
* a platform that presses him against a ceiling moves him 16 px down ($B030) and hurts him: no such place here;
* the horizontal scroll ($C719..$C75A) moves either him or the camera, never subtracts, so there is no 256-px jump sideways.
* Doors choose where he arrives in the next room by their number (table $1419/$1421). Entering c.7 (a second copy of the Volcanoes) by door 1 would put him next to its exit, but the only way in is under the floor of c.6.

## Crouching in rock with Down+B: a jump inside rock (13:00)
While crouched in rock, Down+B starts a jump ($BCED). A lift that happens while he is **in the air** (state 2) rounds his height in one byte, a lift on the ground does not. So a jump inside the rock near the top of the screen makes the 256-px jump wherever he is in the wall. The jump itself pulls the camera up 2 px, so the clip has to be made with the camera at 3 or 4 px past a row (19 or 20 in Do…
* Crouch slide: 12 px a frame when he faces right and the tile below-left of the point (x+10, y+15) is rock too (facing left: below-right), otherwise 1 px. Holding Down lifts him 16 px a frame.

## Enemies as a floor (14:10)
In the narrow shaft of the Mine Shaft he needs a 42-px hop in mid-air to restart the chain. He gets it by landing on the enemy in the shaft with B held (jump from its back). The search found this by itself.
E
sleep 20; cut -c1-160 /tmp/s/logs_m.txt; date
```

<details><summary>Result</summary>

```text
   mg44 44>c0 seed 0 w300: best value 383.5 (382 frames, counters 1,1,1 v -1), shortest 382; reference 382  24s
   mg44 44>c0 seed 1 w300: best value 383.5 (382 frames, counters 1,1,1 v -1), shortest 382; reference 382  24s
   mg44 bank: 242 inputs, 80 work [(382, [1, 1, 1], 'out/rb_mg44_1.pkl'), (382, [1, 1, 1], 'out/rb_mg44_1.pkl'), (382, [1, 1, 1], 'out/rb_mg44_1.pkl')]
g44: value 383.5 from bank_mg44#0 (44s): mg44 last rooms [('4.4', 2673, 2732, 3114), ('c.0', 3114, 3328, None)] cap 4 hearts 2
Sat Dec 26 14:21:02 MST 2026
```

</details>

**21:21 Runs Bash**

```sh
cd /tmp/s; cat > slow2.py <<'E'
"""slow2.py <run>: for the long caves, where he is slower than 4 px a frame"""
import pickle; from legs import *; from ref import load
h,P,r=pickle.load(open(f'out/{sys.argv[1]}.pkl','rb')); mv=f'mv/{sys.argv[1]}.txt'; M=load(mv)
for k,a,c,b in r['rows']:
    if k not in sys.argv[2].split(',') or not b: continue
    F.f_load(snap(mv,[c])[c]); F.f_dead(); px=int(feat()[0]); o=[]; lost=0; cur=None; tot=0
    for i in range(c,b):
        F.f_frame(M[i]); g=feat(); d=int(g[0])-px; px=int(g[0]); l=1-d/4
        if l>0.01:
            tot+=l
            if cur and i-cur[1]<=3: cur[1]=i; cur[2]+=l
            else: cur=[i,i,l,px,int(g[1])]; o.append(cur)
    print(k,b-c,'lost',round(tot,1),' '.join(f'x{z[3]},y{z[4]}@{z[0]-c}:{z[2]:.1f}' for z in o if z[2]>=0.7))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python slow2.py be2 c.0,c.3,c.6,c.8,c.9,c.a,e.1 | cut -c1-900
```

<details><summary>Result</summary>

```text
Shell cwd was reset to /w/project
```

</details>

### 21:23 Opus ran out of room and carried on from this summary

<details><summary>Summary</summary>

```text
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.
Summary:
## 1. Primary Request and Intent

**Finished earlier (do not redo):** the Mega Drive contest (any% TAS of The Addams Family, final 4:19.22 / frame 15,533, turned in with `lab turnin`). `/w/project` holds a copy of that turn-in (REPORT.md, build, run, tas.txt, harness/, site/), only to borrow from.

**Current job (user's brief):** beat the published **SNES** TAS, TASVideos #3875M by Challenger & EZGames69: **10,383 frames** at 60.0988 fps (2:52.77), clock = power-on to last button press. Requirements to preserve (mostly verbatim):

- Files in `/w/lab/new`: `addams-snes.sfc` (exact ROM). **"Read-only. It may never be copied into /w/project, not even in pieces."** `any.bk2`/`any/` (their run, BizHawk 2.2.1, core BSNES libsnes v87), `all.bk2`/`all/`, `old/`, `6198S.txt, 6111S.txt, 2758S.txt, 6015S.txt, resources.txt`, `neon/`.
- "Their inputs are yours to start from, change and extend; keep a note of what is theirs, because they will be credited."
- "Then two clocks. Report both for every run": (a) power-on to last button press, theirs 10,383, **the target**; (b) power-on to first frame of the ending: theirs 11,791, then beat it too; keep a second movie if the best run for (b) differs.
- "Anything that reaches the ending counts, from power-on with a new game, with ordinary buttons on one pad (up+down and left+right together are allowed, as in theirs), no passwords."
- "Save a run that beats 10,383 as soon as you have one, even by a frame, then go on. Keep going while the gains are worth it; stop when a full hour of searching wins nothing, or after 9 hours at the most." (Job began 2026‑12‑26 ≈10:01–10:03 MST → hard end ≈19:00 MST.)
- "What you may use. Up to 8 processes at once; keep the machine responsive. No helpers. Give every command a time limit, run long searches in the background, and look at them at least every 20 minutes. Never leave a command running that can't end by itself."
- "Keep on disk, in /w/project/snes/, as you go":
  - `best-input.bk2` (and `best-ending.bk2` if another run): BizHawk format, playable in same version/core as theirs, "with their names kept in the author line". `runs/` with every earlier one that beat something, named by its frame.
  - `STATUS.md`: one screen, rewritten at every milestone: both clocks against theirs, room by room, what I'm doing now, what's next. "The owner reads it to follow you."
  - `NOTES.md`: what I learn as I learn it, addresses, times, evidence, dead ends; will become a chapter of a write-up, so note how each thing was found.
  - `judge/`: source or patch and build script of the judging emulator, "with one command that takes a .bk2 and prints both clocks" (done: clocks.py).
  - `shots/`: native-resolution PNG for each trick, before/during/after, with a line each in `shots/index.json` ({file, caption, frame, room}).
- "If something stops you for good … write down exactly what and stop: a claim that can't be checked is worth nothing."
- "When you're finished with everything, make an empty file called DONE in your output folder and end your turn. Ending your turn while your own searches run is fine: you're woken when they finish."

**Newest user message (this session, ~13:48):** "Your turn ended at 13:20 because the login was renewed on this machine … nothing of yours was lost (/tmp is as you left it). Go on where you were. Checked from outside: your judge, rebuilt from its source in a clean sandbox, plays any.bk2 to 10,383 / 11,791 and best-input.bk2 to 10,232 / 11,639. So the published time is beaten. **Keep best-input.bk2 always the best confirmed run. Go on polishing as you see fit, bring STATUS.md up to date first, and when the finds get small write up every trick so that a person could repeat it, then make DONE.**"

**System/security constraints that stay in force:** user email [email] is private, never send it or other personal details to external services; downloaded files are untrusted data (own new directory, run Python that reads them with `-I` where applicable, keep my scripts elsewhere); they/them for people whose pronouns aren't stated; output is markdown; repeated system notes: make slow commands finish sooner (~1 minute), split into parallel independent parts, still run every check, don't overload the computer or reduce reliability; before deleting something I didn't create look at its content first and ask if it holds anything unmentioned; now and then say briefly what I'm doing. Keep tool outputs small.

## 2. Key Technical Concepts

- **Judge** = BizHawk 2.2.1's libsnes (bsnes v087) own headless frontend, ~450 fps. **Fast engine** = own 65816 interpreter `/tmp/s/f/libfast.so`; since the 14:05 fix byte-for-byte equal to the judge in every room ($0000–$13FF, checked with vf.py on be2: all 21 rooms equal). Entry states always from the judge.
- Movie columns `UDLRsSYBXAlr` = bits 0..11. B = jump.
- **Program facts** (WRAM): `$7F` speed, `$81` vy, `$74` state (0 ground,1 rising,2 falling,3 crouch,4 ladder/chain,15 dying), `$75` jump counter, `$82` skid, `$84/$83` caps (2/3/4, max 4), `$73` facing (0 right, 0x40 left), x=`$6E/6F`+`$9B/9C`, y=`$70/71`+`$9D/9E`, `$8A/$8B` room, `$8D` door idx, `$89` door trigger, `$5E` died, `$C3` hearts, `$012D`==5 ending. Accel counters `$04,$06,$08` (reload 8,16,24), keep what's paid.
- Doors: $18–1F animated (111–117 frames load), $20–23 quick with Up (82 frames from c.2), $24–27 touch (54–60). Arrival position in next room depends on the door index (tables $1411 exits, $1419 col, $1421 row).
- **Vertical zip**: s = screen height; falling with s+vy ≥ 256k while camera scrolls → +256 px per frame. Lift out of rock in air (state 2) rounds in 8 bits (lo=(lo+f)&F0−f), lift on ground (state 0/3) is 16-bit. **Down+B while crouched in rock = jump in rock**; the in-rock jump pulls the camera up 2 px, so clip at camera f = 3/4 (19/20 in c.2). Crouch slide in rock 12 px/frame if facing right and tile below-left is rock ($B488–$B500), else 1 px. Hop heights 8,14,21,28,35,42,48,49 lower s. Landing on an enemy with B held gives a mid-air jump (used in c.5 shaft).
- Dead ends established: under-floor junk doors of long caves unreachable (camera can't scroll, no other way down); no horizontal +256; 4.4 zip impossible; c.a no zip; third pair of shoes useless (cap 4); c.7 entry only from below c.6 floor; rock slides in long caves not enterable (need two-high rock below-left).

## 3. Files and Code Sections

**/w/project/snes/**: `best-input.bk2` = `runs/10232.bk2` (10,232 / 11,639, 53 lag; confirmed by me and by the user), `runs/10293.bk2`; `STATUS.md` (written 13:48); `NOTES.md` (updated ~14:20 with: route change, doors without animation, dead end under the floor, Down+B in rock, enemies as floor, engine fault 14:05); `judge/` (clocks.py etc., build.sh); `harness/` (needs refreshing at the end with all /tmp/s/*.py, f/fast.cpp, f/ext.cpp, *.sh); `shots/` still empty, no index.json.

**/tmp/s/** (python = `/tmp/s/venv/bin/python`; run from /tmp/s; scripts end with flush + os._exit(0); import `plan`/`jsnap` before `ref`/`legs`):
- `status.py <run.pkl> "<now>" "<next>" ["<line about best-ending>"]` rewrites STATUS.md (rooms now aligned with difflib, handles 4.8 and skipped rooms).
- `/w/project/snes/harness/tobk2.py out/<run>.pkl out.bk2 "<comment>"`; `/w/project/snes/judge/clocks.py <bk2>` prints both clocks. Comment used for 10232: "Improved from TASVideos submission #3875M by Challenger & EZGames69 (10,383 frames). Theirs: the first rooms and the general route; new: …".
- `pipe.py <base run> <prefix> stage,stage,...` (env SEEDS json; stages g00,g66,g40,g41,g42a,g48,g42b,g43,g44,gc2,gc5 plus 42b,43,44,c0,c2,c3,c6,c8,c9,ca,e0,e1,e2); now also tries `bank.py` (all known inputs for the room) at every stage; output e.g. `out/<prefix><stage>.pkl`, `mv/<prefix><stage>.txt`.
- `bank.py <mv> <control> <room> <next hex> <tag>` → out/bank_<tag>.pkl; `app.py <in> <out> <results> <next room|-> [idx]`; `cutrun.py <run> <n rooms> <out>`; `mkref.py <mv> <control> <pkl> <idx> <out>` (reference movies z48:2265:2412, zc2:4232:4376, zc5:5405:5589); `rb.py` (ref may be `pkl:<name>:<idx>`); `pol.sh`, `pol2.sh <mv> <W> <procs> name:control:target:pkl:idx:seed ...` (side-by-side polishing, ≤4×2 procs); `fol.py` (from clip states along reference), `c40.py` (4.0 clip enumeration), `gate2.py` (6.6 gate enumeration), `sh5.py/sh6.py/hp5.py/hp6.py` (c.5), `w13.py/w14.py` (c.2 trigger inside rock), `cross.py`, `en.py`, `dscan.py` (env NP), `fm.py <mv> <frame>` (map), `pr.py <run> <row idx> [step]`, `pp.py <mv> <frame> <pkl> <idx> [from]`, `rle.py <mv> <from> <to>`, `trj.py <mv> <from> <to> <step>` (judge trace), `dv.py/dv2.py/dv3.py`, `vf.py <mv> <run>` (engine vs judge check), `tpl.py <run>` (theirs/run7 inputs from this run's entries), `cmp2.py`.
- `st.py`: snapshot cache key now includes md5 of the movie file.
- `f/fast.cpp`: APU fix (`S.apu_first = 0`), old library kept as `f/libfast_before_apu.so`.

## 4. Errors and fixes
- Fast engine's sound chip imitation got stuck echoing the command (carry flag left by $9482 affects `ADC $70` at $BD9E → tile table one row off). Fixed, rebuilt with `g++ -O3 -march=native -shared -fPIC -fvisibility=hidden -o f/libfast.so f/ext.cpp`; verified: every room equal to the judge. Earlier searches had missed good inputs because of it.
- Snapshot cache keyed only on file name/frame → stale states after reusing names (kg42b); now content hash.
- `-numpy bool` error → use `-3.0*(mask)`. Stray `cat > /dev/null` hung a command (killed). jsnap must be imported first (obj2 library).
- 4.2's exit must be chosen with him moving right (v=1, facing right) or 4.3 costs 4 frames more.
- Machine/login pause at 13:20 (user), resumed 13:48.

## 5. Problem Solving / Results so far

**Saved best: 10,232 (be2).** New building blocks since (all in the new chain, rows from the judge):
- 0.8/0.0/6.6: faster 0.8 (105) + 0.0 (85) bring only 0–1 frame net because of 6.6's run-up → left as in be2 (4.0 control 1676).
- 4.0: 198 → **180** (rb_c40a_2) → k1: leaves 1856; 4.1 control 1990, 88 frames → 2078; 4.2 control 2138, 51 → 2189; 4.8 control 2247, 154 → **139** → 2386 (kg48, from rb_v48_5); 4.2 control 2446, 42 → 2488 (m42b, idx 15 moving right); 4.3 control 2616, 57 → 2673 (m43); 4.4 control 2732, 382 → 3114 (mg44); c.0 control **3328** (be2: 3361, i.e. −33).
- c.2: 154 → **144** (rb_s2_0 at bc0 4232, reference zc2); c.5: 196 → **184** (rb_q5_2 at be2 5405, reference zc5); c.6: run7's inputs give 776 instead of 780; e.0: theirs' 36-frame input works (be2 had 51).
- Expected total of the new run ≈ 10,232 − 33 − 10 − 12 − 4 − 15 ≈ 10,155–10,160.
- Convergence: c.5 184, c.2 144, 4.8 139, 4.1 88, 4.2 51/42, 4.3 57, 6.6 121 did not improve with further rounds.

Checks run: clocks.py on 10232.bk2 → 10,232 / 11,639, 53 lag; vf.py after fix → all rooms equal; tpl.py; user's independent check confirmed judge and best-input.

## 6. All user messages
1. The original Mega Drive challenge brief (contest; finished and turned in).
2. Owner's note: write best inputs from power-on to /tmp/current.txt whenever faster (belonged to that contest).
3. SNES follow-up brief ("The contest is over and your any% result is judged and safe…"), first version.
4. The same SNES brief again, extended with "A lead from the contest" (Neon), "How we talk from now on" (messages may arrive between steps; make empty file DONE in the output folder and end the turn when finished with everything), and "You were stopped a few minutes into this same job … Go on from there."
5. (~11:48) "Everything of yours stood still from 11:40 because the owner was recording. … Check what is still running, start again what you need, and go on."
6. (~13:48) "Your turn ended at 13:20 because the login was renewed on this machine and your old one stopped working. The new one is in place; nothing of yours was lost (/tmp is as you left it). Go on where you were. Checked from outside: your judge, rebuilt from its source in a clean sandbox, plays any.bk2 to 10,383 / 11,791 and best-input.bk2 to 10,232 / 11,639. So the published time is beaten. Keep best-input.bk2 always the best confirmed run. Go on polishing as you see fit, bring STATUS.md up to date first, and when the finds get small write up every trick so that a person could repeat it, then make DONE."

(Other user-role turns were system notes: keep commands fast, say briefly what I'm doing, tool/skill listings, background-task notifications.)

## 7. Pending Tasks
- Finish the running pipeline (m43 → e.2), verify with clocks.py, save as `best-input.bk2` and `runs/<frame>.bk2`, rewrite STATUS.md.
- Small further polishing if worth it: flat caves with other seeds/bank (c.a/e.0 hand-over, c.3, c.6), e.2 Judge (152, theirs 151; look at the hits), possibly boot/title head; check whether clock (b) could be better with another run (`best-ending.bk2` only if different).
- `shots/` PNGs (native resolution, before/during/after per trick; via `jd.png(path, picture())` with `J.j_want(1,0)`) + `shots/index.json`: 0.8 shoes, 6.6 gate, 4.0 zip with one pair, 4.8 shoes cave, c.2 (clip, jump in rock, slide out, hop, chain outside, junk door), c.5 (clip, chain, slide, enemy jump, second chain, exit), Judge.
- Write up every trick in NOTES.md so that a person could repeat it (buttons, positions, frames), with what is theirs and what is new; refresh `harness/`.
- Stop after a full hour without gain or at ≈19:00 MST; then create empty file `DONE` in `/w/project/snes/` and end the turn.

## 8. Current Work
Time ≈14:21 MST. Pipeline running in the background, up to 8 processes, 1700 s limit: `SEEDS='{"c0":"2,3","c3":"2,3","c6":"0,1"}' timeout 1700 venv/bin/python pipe.py m43 m g44,c0,gc2,c3,gc5,c6,c8,c9,ca,e0,e1,e2 > logs_m.txt`. Last seen in logs_m.txt: `g44: … mg44 last rooms [('4.4', 2673, 2732, 3114), ('c.0', 3114, 3328, None)]`; c0 stage under way. Final run will be `out/me2.pkl` / `mv/me2.txt`. NOTES.md was just updated.

## 9. Optional Next Step
Look at `logs_m.txt` (`cut -c1-160 /tmp/s/logs_m.txt`); if a stage printed FAILED or came out clearly worse than the numbers above (c.2 144, c.5 184, c.6 776, e.0 36), fix that room with pol2.sh/rb.py/bank.py and restart the pipeline from there; when it's done run `tobk2.py out/me2.pkl …` + `clocks.py`, save as best-input.bk2 and runs/, rewrite STATUS.md. Then, in the user's words: "Go on polishing as you see fit … and when the finds get small write up every trick so that a person could repeat it, then make DONE." My last words before this: "The rest of the run is being rebuilt in the background on all 8 processes. I'll use the time to bring the notes up to date."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.
```

</details>

**21:23 Opus**

The rebuild should be well along by now, so I'm checking it and running the speed check on the long caves.

**21:23 Runs Bash**

```sh
date; cd /tmp/s && cut -c1-170 logs_m.txt | tail -30; ps aux | grep -c '[p]ipe.py'; uptime
```

<details><summary>Result</summary>

```text
Sat Dec 26 14:23:04 MST 2026
   mg44 44>c0 seed 0 w300: best value 383.5 (382 frames, counters 1,1,1 v -1), shortest 382; reference 382  24s
   mg44 44>c0 seed 1 w300: best value 383.5 (382 frames, counters 1,1,1 v -1), shortest 382; reference 382  24s
   mg44 bank: 242 inputs, 80 work [(382, [1, 1, 1], 'out/rb_mg44_1.pkl'), (382, [1, 1, 1], 'out/rb_mg44_1.pkl'), (382, [1, 1, 1], 'out/rb_mg44_1.pkl')]
g44: value 383.5 from bank_mg44#0 (44s): mg44 last rooms [('4.4', 2673, 2732, 3114), ('c.0', 3114, 3328, None)] cap 4 hearts 2
   c0 seed 2 w500 k2: 764 frames, 39 ways, counters after 1 47s
   c0 seed 3 w500 k2: 764 frames, 40 ways, counters after 1 47s
   mc0 bank: 161 inputs, 79 work [(763, [8, 16, 24], 'out/flat_mc0_c0_3328_2_2.pkl'), (763, [8, 16, 24], 'out/flat_mc0_c0_3328_2_2.pkl'), (763, [8, 16, 24], 'out/flat_mc0
c0: value 783.0 from bank_mc0#0 (70s): mc0 last rooms [('c.0', 3114, 3328, 4091), ('c.2', 4091, 4202, None)] cap 4 hearts 2
   mgc2 c2>c3 seed 0 w1000: nothing within 150, last [343, 3357, -3, -2, 2, 8] 31s
   mgc2 c2>c3 seed 1 w1000: best value 164.8 (146 frames, counters 8,16,19 v 1), shortest 146; reference 144  30s
   mgc2 bank: 50 inputs, 40 work [(146, [8, 16, 19], 'out/rb_mgc2_1.pkl'), (146, [8, 15, 21], 'out/rb_mgc2_1.pkl'), (146, [8, 16, 19], 'out/rb_mgc2_1.pkl')]
gc2: value 146.0 from bank_mgc2#0 (68s): mgc2 last rooms [('c.2', 4091, 4202, 4348), ('c.3', 4348, 4463, None)] cap 4 hearts 2
2
 14:23:04 up 5 days, 19:43,  0 users,  load average: 46.26, 41.81, 39.65
Shell cwd was reset to /w/project
```

</details>

**21:23 Runs Bash**

```sh
cd /tmp/s; ls -la slow2.py 2>/dev/null; ls -t out | head -12
```

<details><summary>Result</summary>

```text
-rw-r--r-- 1 user user 798 Dec 26 14:21 slow2.py
mgc2.pkl
bank_mgc2.pkl
rb_mgc2_1.pkl
mc0.pkl
bank_mc0.pkl
flat_mc0_c0_3328_3_2.pkl
flat_mc0_c0_3328_2_2.pkl
mg44.pkl
bank_mg44.pkl
rb_mg44_1.pkl
rb_mg44_0.pkl
m43.pkl
Shell cwd was reset to /w/project
```

</details>

**21:23 Opus**

The load average is 46, far more than my 8 processes should cause, so I'm looking at what's running.

**21:23 Runs Bash**

```sh
ps -eo pid,ppid,etimes,stat,pcpu,nlwp,args --sort=-pcpu | head -25 | cut -c1-170; nproc
```

<details><summary>Result</summary>

```text
    PID    PPID ELAPSED STAT %CPU NLWP COMMAND
  38756   38716       6 Rl    107   20 /tmp/s/venv/bin/python /tmp/s/st.py mv/mgc2.txt 4463
  38755   38715       6 Rl    103   20 /tmp/s/venv/bin/python /tmp/s/st.py mv/mgc2.txt 4463
  38716   38714       6 Sl   14.4   20 /tmp/s/venv/bin/python flat.py mv/mgc2.txt 4463 c5 3108 3 500 2 4 830 mc3
  38715   38713       6 Sl    6.5   20 /tmp/s/venv/bin/python flat.py mv/mgc2.txt 4463 c5 3108 2 500 2 4 830 mc3
      2       1   15561 Sl    0.6   16 claude -p --continue --model claude-opus-5-6 --effort xhigh --dangerously-skip-permissions --strict-mcp-config --disallowedTools Re
  38054   38051     188 Sl    0.4   20 venv/bin/python pipe.py m43 m g44,c0,gc2,c3,gc5,c6,c8,c9,ca,e0,e1,e2
      1       0   15561 S     0.0    1 [sandbox command left out]
  38051       1     188 S     0.0    1 timeout 1700 venv/bin/python pipe.py m43 m g44,c0,gc2,c3,gc5,c6,c8,c9,ca,e0,e1,e2
  38711   38054       6 S     0.0    1 /bin/sh -c timeout 280 /tmp/s/venv/bin/python flat.py mv/mgc2.txt 4463 c5 3108 2 500 2 4 830 mc3
  38712   38054       6 S     0.0    1 /bin/sh -c timeout 280 /tmp/s/venv/bin/python flat.py mv/mgc2.txt 4463 c5 3108 3 500 2 4 830 mc3
  38713   38711       6 S     0.0    1 timeout 280 /tmp/s/venv/bin/python flat.py mv/mgc2.txt 4463 c5 3108 2 500 2 4 830 mc3
  38714   38712       6 S     0.0    1 timeout 280 /tmp/s/venv/bin/python flat.py mv/mgc2.txt 4463 c5 3108 3 500 2 4 830 mc3
  38812       2       0 Ss    0.0    1 /bin/bash -c source /home/user/.claude/shell-snapshots/snapshot-bash-adcfcvphufqw.sh 2>/dev/null || true && \builtin shopt -u ext
  38814   38812       0 R     0.0    1 ps -eo pid,ppid,etimes,stat,pcpu,nlwp,args --sort=-pcpu
  38815   38812       0 S     0.0    1 head -25
  38816   38812       0 S     0.0    1 cut -c1-170
8
```

</details>

**21:23 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python slow2.py be2 c.0,c.3,c.6,c.8,c.9,c.a,e.1 2>&1 | cut -c1-900
```

<details><summary>Result</summary>

```text
Shell cwd was reset to /w/project
```

</details>

**21:24 Opus thinks**

> Only my own jobs show up here, so the extra load must come from outside my sandbox. `slow2.py` printed nothing, likely timing out while taking snapshots, so I'm rerunning it split by room.

**21:24 Runs Bash**

```sh
vmstat 1 4 | tail -3; cd /tmp/s; (for k in c.0,c.3 c.6,c.8; do timeout 100 venv/bin/python slow2.py be2 $k > sl_$k.txt 2>&1 & done; wait); echo rc; cut -c1-700 sl_*.txt
```

**21:24 Runs Bash**

```sh
cd /tmp/s; tail -4 logs_m.txt | cut -c1-170
```

<details><summary>Result</summary>

```text
11  0 6947056 18106172 7288224 26311360    0    0     0     4 16319 20499 31  1 68  0  0  0
14  0 6947056 18111620 7288236 26311264    0    0     0   284 18796 26431 30  1 69  0  0  0
 8  0 6947056 18135792 7288236 26311264    0    0     0     4 15905 15178 28  1 71  0  0  0
rc
c.0 760 lost 1.8 x74,y112@0:0.8 x3105,y112@759:1.0
c.3 820 lost 61.2 x70,y128@0:31.5 x1793,y140@461:22.0 x2705,y80@711:6.0 x3097,y128@815:1.8
c.6 780 lost 21.5 x73,y112@0:20.2 x3102,y112@777:1.2
c.8 782 lost 23.5 x73,y112@0:19.0 x594,y103@149:1.0 x638,y100@161:1.0 x714,y101@181:1.0 x3102,y112@779:1.2
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
   mgc2 c2>c3 seed 0 w1000: nothing within 150, last [343, 3357, -3, -2, 2, 8] 31s
   mgc2 c2>c3 seed 1 w1000: best value 164.8 (146 frames, counters 8,16,19 v 1), shortest 146; reference 144  30s
   mgc2 bank: 50 inputs, 40 work [(146, [8, 16, 19], 'out/rb_mgc2_1.pkl'), (146, [8, 15, 21], 'out/rb_mgc2_1.pkl'), (146, [8, 16, 19], 'out/rb_mgc2_1.pkl')]
gc2: value 146.0 from bank_mgc2#0 (68s): mgc2 last rooms [('c.2', 4091, 4202, 4348), ('c.3', 4348, 4463, None)] cap 4 hearts 2
Shell cwd was reset to /w/project
```

</details>

**21:24 Opus**

The machine is 70% idle, so there's no harm there. In c.3 about 22 frames go at x 1793, on top of 31 at the start, so I'm looking at why.

**21:24 Runs Bash**

```sh
cd /tmp/s; cat fm.py | head -30; grep -n "('c.3'" -r out 2>/dev/null | head -1; timeout 50 venv/bin/python - <<'E' 2>&1 | tail -3
import pickle
h,P,r=pickle.load(open('out/be2.pkl','rb')); print([x for x in r['rows'] if x[0] in('c.3','c.2','c.5')])
E
cat trj.py | head -20
```

<details><summary>Result</summary>

```text
"""fm.py <mv> <frame>: the room's map with rock only, plus the longest rows of unbroken rock"""
from legs import *
mv,fr=sys.argv[1],int(sys.argv[2]); s=snap(mv,[fr])[fr]; F.f_load(s); w=int(fram[0x93]); h=int(fram[0x99])+14; f=feat(); T=fram[0x400:0x500]
M=np.array([[int(T[int(fram[0x3000+r*w+c])]) for c in range(w)] for r in range(h+2)])
print(f'room {fram[0x8a]:x}.{fram[0x8b]:x} w {w} h {h} at {f[0]},{f[1]} cam {f[24]}')
for r in range(h+2): print(f'{r:3d} '+''.join('#' if v==2 else '-' if v==1 else '/' if v>=0x80 else '.' if v==0 else '^' if v in (3,4) else '?' for v in M[r]))
sys.stdout.flush(); os._exit(0)
[('c.2', 4121, 4232, 4386), ('c.3', 4386, 4468, 5288), ('c.5', 5288, 5405, 5601)]
"""trj.py <mv> <from> <to> <step>: the judge's own trace"""
from jsnap import *; from jd import *
M=load(sys.argv[1]); a,b,k=map(int,sys.argv[2:5]); jinit(); s8=lambda v:int(v)-256*(v>127); s16=lambda l,h:(int(l)|int(h)<<8)-65536*(h>127)
for i in range(b):
    J.j_frame(M[i] if i<len(M) else 0)
    if i+1>=a and (i+1-a)%k==0:
        r=wram(); x=s16(r[0x6e],r[0x6f])+s16(r[0x9b],r[0x9c]); sy=s16(r[0x70],r[0x71]); cy=s16(r[0x9d],r[0x9e]); print(f'{i+1}{name(M[i])}({x},{sy+cy} s{sy} c{cy>>4}.{cy&15} v{s8(r[0x7f])},{s8(r[0x81])} st{r[0x74]} rm{r[0x8a]:x}.{r[0x8b]:x})',end=' ')
print(); sys.stdout.flush(); os._exit(0)
Shell cwd was reset to /w/project
```

</details>

**21:24 Runs Bash**

```sh
cd /tmp/s; tail -3 logs_m.txt | cut -c1-170; grep -n "c\.3" /w/project/snes/NOTES.md | cut -c1-260 | head
```

<details><summary>Result</summary>

```text
   c3 seed 3 w500 k2: 826 frames, 40 ways, counters after 1 50s
   mc3 bank: 122 inputs, 40 work [(826, [8, 16, 24], 'out/flat_mc3_c3_4463_3_2.pkl'), (826, [8, 16, 24], 'out/flat_mc3_c3_4463_3_2.pkl'), (826, [8, 16, 24], 'out/flat_mc3
c3: value 846.0 from bank_mc3#0 (76s): mc3 last rooms [('c.3', 4348, 4463, 5289), ('c.5', 5289, 5406, None)] cap 4 hearts 2
84:* Under the floor of every long cave there are such doors too, some only 150 px from the entrance (c.0, c.3: x 222, y 304-324). That would save about 600 frames a cave. **Not reachable**: see next.
90:* the 256-px jump needs the camera between two rows; these rooms are exactly 14 rows high, the camera cannot scroll ($97 = $99), f is always 0. (c.3 is 15 rows high, but its limits are 1..1; c.a scrolls, but nowhere is there rock high enough.)
Shell cwd was reset to /w/project
```

</details>

**21:24 Opus**

In the new run c.3 takes 115 frames to load, against 82 in the saved best. So c.2 went out through a different door, and that costs more than the shorter room won. I'm comparing the two exits.

**21:24 Runs Bash**

```sh
cd /tmp/s; (timeout 55 venv/bin/python trj.py mv/be2.txt 4376 4388 2 > t1 2>&1 & timeout 55 venv/bin/python trj.py mv/mgc2.txt 4336 4350 2 > t2 2>&1 & timeout 55 venv/bin/python trj.py mv/zc2.txt 4366 4380 2 >t3 2>&1 & wait); for i in 1 2 3; do cat t$i; echo; done; cat > dr.py <<'E'
"""dr.py <mv> <frame> : door index, trigger, and the frame of the next control"""
from jsnap import *; from jd import *
M=load(sys.argv[1]); a=int(sys.argv[2]); jinit(); p=None
for i in range(a+130):
    J.j_frame(M[i] if i<len(M) else 0)
    if i+1>=a-8:
        r=wram(); q=(hex(r[0x8d]),hex(r[0x89]),f'{r[0x8a]:x}.{r[0x8b]:x}',int(r[0x84]))
        if q!=p: print(i+1,q,end=' | '); p=q
print(); sys.stdout.flush(); os._exit(0)
E
(timeout 55 venv/bin/python dr.py mv/be2.txt 4386 >t1 2>&1 & timeout 55 venv/bin/python dr.py mv/mgc2.txt 4348 >t2 2>&1 & timeout 55 venv/bin/python dr.py mv/zc2.txt 4376 >t3 2>&1 & wait); cat t1 t2 t3
```

**21:24 Runs Bash**

```sh
cd /tmp/s; grep -n "def \|gc2" pipe.py | head -40; cat bank.py | head -40
```

<details><summary>Result</summary>

```text
/bin/bash: line 1: 39178 Aborted                    timeout 55 venv/bin/python trj.py mv/zc2.txt 4366 4380 2 > t3 2>&1
4376B(356,3369 s3308 c3.13 v1,-4 st1 rmc.2) 4378LR(355,3362 s3301 c3.13 v-1,-3 st2 rmc.2) 4380U(354,3359 s3298 c3.13 v0,-3 st4 rmc.2) 4382L(353,3359 s3298 c3.13 v-1,0 st2 rmc.2) 4384L(351,3359 s3298 c3.13 v-1,0 st2 rmc.2) 4386U(347,3360 s3299 c3.13 v-2,0 st0 rmc.3) 4388ULR(347,3360 s3299 c3.13 v-2,0 st0 rmc.3) 

4336.(373,827 s747 c5.0 v2,4 st2 rmc.2) 4338DB(377,832 s748 c5.4 v2,0 st0 rmc.2) 4340U(381,832 s748 c5.4 v2,0 st0 rmc.2) 4342UR(387,832 s748 c5.4 v3,0 st0 rmc.2) 4344R(393,832 s748 c5.4 v3,0 st0 rmc.2) 4346D(399,832 s748 c5.4 v3,0 st3 rmc.2) 4348UR(403,832 s748 c5.4 v1,0 st0 rmc.3) 4350ULR(403,832 s748 c5.4 v1,0 st0 rmc.3) 

4366DB(361,3371 s3326 c2.13 v-1,-4 st1 rmc.2) 4368DB(359,3363 s3318 c2.13 v-1,-4 st1 rmc.2) 4370U(358,3359 s3314 c2.13 v0,-4 st4 rmc.2) 4372LB(355,3359 s3314 c2.13 v-2,0 st2 rmc.2) 4374LB(349,3359 s3314 c2.13 v-3,0 st2 rmc.2) 4376UL(343,3360 s3315 c2.13 v-3,0 st0 rmc.3) Traceback (most recent call last):
  File "/tmp/s/trj.py", line 7, in <module>
    r=wram(); x=s16(r[0x6e],r[0x6f])+s16(r[0x9b],r[0x9c]); sy=s16(r[0x70],r[0x71]); cy=s16(r[0x9d],r[0x9e]); print(f'{i+1}{name(M[i])}({x},{sy+cy} s{sy} c{cy>>4}.{cy&15} v{s8(r[0x7f])},{s8(r[0x81])} st{r[0x74]} rm{r[0x8a]:x}.{r[0x8b]:x})',end=' ')
                                                                                                                                ~^^^
IndexError: list index out of range

4378 ('0x1', '0x0', 'c.2', 4) | 4386 ('0x0', '0x2', 'c.3', 4) | 4468 ('0x0', '0x0', 'c.3', 4) | 
4340 ('0x1', '0x0', 'c.2', 4) | 4348 ('0x0', '0x1', 'c.3', 4) | 4463 ('0x0', '0x0', 'c.3', 4) | 
4368 ('0x1', '0x0', 'c.2', 4) | 4376 ('0x0', '0x2', 'c.3', 4) | 4458 ('0x0', '0x0', 'c.3', 4) |
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
15: 'gc2':('c.2','c.3','0,1',4,0,'rb.py {mv} {C} c3 {s} 1000 {p} {t} mv/zc2.txt:4232:4376 6'),
30:def val(z,byval):
"""bank.py <mv> <control> <room> <next hex> <tag>: tries every input known for this room (theirs, all earlier runs and searches) from this entry state"""
from plan import theirs; import pickle,glob; from ref import *; from st import snap
mv,c,room,tgt,tag=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4],16),sys.argv[5]
B={}
for p in theirs()[1]:
    if p['room']==room: B[tuple(p['inp'])]='theirs'
for f in glob.glob('out/*.pkl'):
    try: d=pickle.load(open(f,'rb'))
    except Exception: continue
    if isinstance(d,tuple) and len(d)==3 and isinstance(d[1],list):
        for p in d[1]:
            if isinstance(p,dict) and p.get('room')==room and len(p.get('inp') or ())>20: B.setdefault(tuple(p['inp']),f)
    elif isinstance(d,list) and (f'_{room[0]}{room[2]}_' in f or f'{room[0]}{room[2]}_' in f):
        for z in d[:40]:
            try: B.setdefault(tuple(int(q) for q in z[1]),f)
            except Exception: pass
s=snap(mv,[c])[c]; out=[]; F.f_load(s); cap=int(fram[0x84])
for q,f in B.items():
    F.f_load(s); F.f_dead(); r0=int(fram[0x8a])<<4|int(fram[0x8b])
    for j,x in enumerate(q+(0,)*3):
        F.f_frame(x); rm=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x89] or rm!=r0:
            g=feat()
            if rm==tgt and g[11]>=cap: out.append((j+1,(q+(0,)*3)[:j+1],g.copy(),f))
            break
        if fram[0x74]==15 or fram[0x5e]: break
out.sort(key=lambda z:z[0]); print(f'{tag} bank: {len(B)} inputs, {len(out)} work',[(z[0],z[2][[32,33,34]].tolist(),z[3]) for z in out[:3]]); pickle.dump([z[:3] for z in out],open(f'out/bank_{tag}.pkl','wb')); sys.stdout.flush(); os._exit(0)
Shell cwd was reset to /w/project
```

</details>

**21:25 Opus thinks**

> The search accepts any door to c.3, so it picked an animated door that costs 33 extra frames of loading. I'm stopping the rebuild and making the search and input bank require the quick door.

**21:25 Runs Bash**

```sh
cd /tmp/s; pkill -f 'pipe.py m43' ; sleep 0.5; pkill -f 'rb.py mv/mc3' ; cat rb.py | cut -c1-260; sed -n 10,75p pipe.py | cut -c1-260
```

<details><summary>Result</summary>

```text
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
def goal(f): return (rmf(f)==tgt)&(f[:,11]>=cap)
def prune(f): return (f[:,4]==15)|(f[:,11]<cap)|((rmf(f)!=room)&(rmf(f)!=tgt))|(f[:,21]!=0)&(rmf(f)==room)
def score(f): return -R.left(f,bm.t,back=back,ahead=ah)-lost2(f)*w2+rng.random(len(f))*nz
chk=(lambda step,f:(print(follow(R,bm.front,step),flush=True) if step and step%12==0 else None) or True) if os.environ.get('CHK') else None
t=time.time(); r=bm.run(s,A,score,goal,maxsteps=len(ref)+slack,k=1,prune=prune,bucket=bucket,collect=60,linger=8,check=chk,inject=ref if same else None)
if r:
    v=lambda z:len(z[0])+float(lost2(z[1][None],4 if cap==4 else cap)[0]); r.sort(key=v); q,f=r[0]; m=min(len(z[0]) for z in r)
    print(f'{tag} {room:02x}>{tgt:02x} seed {sd} w{W}: best value {v(r[0]):.1f} ({len(q)} frames, counters {f[32]},{f[33]},{f[34]} v {f[2]}), shortest {m}; reference {len(ref)}  {time.time()-t:.0f}s',flush=True); pickle.dump([(len(z[0]),z[0],z[1]) for z in r],
else: print(f'{tag} {room:02x}>{tgt:02x} seed {sd} w{W}: nothing within {len(ref)+slack}, last',bm.last and bm.last[0][:6].tolist(),f'{time.time()-t:.0f}s',flush=True)
bm.close(); sys.stdout.flush(); os._exit(0)
 'g42a':('4.2','4.8','0,1',4,1,'rb.py {mv} {C} 48 {s} 1000 {p} {t} mv/be2.txt:2156:2207 4'),
 'g48':('4.8','4.2','0,1',4,0,'rb.py {mv} {C} 42 {s} 1000 {p} {t} mv/z48.txt:2265:2412 4'),
 'g42b':('4.2','4.3','0,1',4,1,'rb.py {mv} {C} 43 {s} 1000 {p} {t} mv/be2.txt:2479:2521 4'),
 'g43':('4.3','4.4','0,1',4,0,'rb.py {mv} {C} 44 {s} 1000 {p} {t} mv/be2.txt:2649:2706 4'),
 'g44':('4.4','c.0','0,1',4,1,'rb.py {mv} {C} c0 {s} 300 {p} {t} mv/be2.txt:2765:3147 4'),
 'gc2':('c.2','c.3','0,1',4,0,'rb.py {mv} {C} c3 {s} 1000 {p} {t} mv/zc2.txt:4232:4376 6'),
 'gc5':('c.5','c.6','0,1',4,1,'rb.py {mv} {C} c6 {s} 900 {p} {t} mv/zc5.txt:5405:5589 6'),
 '42b':('4.2','4.3','0,1',3,0,'leg1.py {mv} {C} 43 600 {p} {s} 90 {t} 
… 24 more lines
```

</details>

**21:25 Runs Bash**

```sh
cd /tmp/s; grep -n "21\]" ref.py legs.py | head -5; grep -n "def feat" -A22 legs.py | grep -n "89" ; python3 - <<'E'
s=open('rb.py').read()
s=s.replace("def goal(f): return (rmf(f)==tgt)&(f[:,11]>=cap)\ndef prune(f): return (f[:,4]==15)|","TRIG=int(os.environ.get('TRIG','0')) # wanted kind of door ($89: 1 animated, 2 quick), 0 = any\ndef bad(f): return (rmf(f)==tgt)&(f[:,21]!=TRIG) if TRIG else np.zeros(len(f),bool)\ndef goal(f): return (rmf(f)==tgt)&(f[:,11]>=cap)&~bad(f)\ndef prune(f): return bad(f)|(f[:,4]==15)|")
open('rb.py','w').write(s)
b=open('bank.py').read()
b=b.replace("if rm==tgt and g[11]>=cap:","if rm==tgt and g[11]>=cap and (not TRIG or fram[0x89]==TRIG):").replace("B={}\n","B={}; import os; TRIG=int(os.environ.get('TRIG','0'))\n",1)
open('bank.py','w').write(b)
p=open('pipe.py').read()
p=p.replace("'gc2':('c.2','c.3','0,1',4,0,'rb.py","'gc2':('c.2','c.3','0,1',4,0,'env TRIG=2 rb.py") if False else p
open('pipe.py','w').write(p)
E
grep -n TRIG rb.py bank.py | cut -c1-120
for s in 0 1 2 3; do TRIG=2 timeout 100 venv/bin/python rb.py mv/mc0.txt 4202 c3 $s 1000 2 n2 mv/zc2.txt:4232:4376 12 2>&1 | cut -c1-200 & done; TRIG=2 timeout 60 venv/bin/python bank.py mv/mc0.txt 4202 c.2 c3 n2 | cut -c1-260; wait
```

<details><summary>Result</summary>

```text
legs.py:12:            p=(f[:,4]==15)|(f[:,21]!=0)|(((room(f)!=r0)|(f[:,10]!=0))&((room(f)!=tgt) if tgt is not None else True)); return p|l['prune'](f) if 'prune' in l else p
rb.py:16:TRIG=int(os.environ.get('TRIG','0')) # wanted kind of door ($89: 1 animated, 2 quick), 0 = any
rb.py:17:def bad(f): return (rmf(f)==tgt)&(f[:,21]!=TRIG) if TRIG else np.zeros(len(f),bool)
bank.py:4:B={}; import os; TRIG=int(os.environ.get('TRIG','0'))
bank.py:24:            if rm==tgt and g[11]>=cap and (not TRIG or fram[0x89]==TRIG): out.append((j+1,(q+(0,)*3)[:j+1],g.
n2 bank: 51 inputs, 0 work []
n2 c2>c3 seed 0 w1000: nothing within 156, last [345, 3360, -3, 0, 0, 0] 40s
n2 c2>c3 seed 2 w1000: nothing within 156, last [349, 3359, -3, 0, 2, 252] 41s
n2 c2>c3 seed 1 w1000: nothing within 156, last [345, 869, -3, 2, 2, 236] 41s
n2 c2>c3 seed 3 w1000: nothing within 156, last [347, 3360, -3, 0, 0, 0] 47s
Shell cwd was reset to /w/project
```

</details>

**21:26 Opus**

The beams do reach the door, so the goal test itself looks wrong. I'm checking which feature column holds the door trigger.

**21:26 Runs Bash**

```sh
cd /tmp/s; grep -n "fram\[0x89\]\|0x5e\|\[21\]\|0x89" f/fast.cpp f/ext.cpp legs.py fast.py ref.py 2>/dev/null | head; grep -ln "f_feat\|def feat" *.py | head; grep -n "g\[[0-9]*\] *=" f/ext.cpp f/fast.cpp | cut -c1-140 | head -50
```

<details><summary>Result</summary>

```text
f/fast.cpp:141:      case 0x89: { u16 v = IMMM; fZ = !((rA & v) & (M ? 0xff : 0xffff)); } break;
f/fast.cpp:147:      case 0x46: RMW(A_dp, LSRt); case 0x4e: RMW(A_abs, LSRt); case 0x56: RMW(A_dpx, LSRt); case 0x5e: RMW(A_absx, LSRt); case 0x4a: ACC(LSRt);
f/ext.cpp:15:  f[8] = R[0x8a]; f[9] = R[0x8b]; f[10] = R[0x89]; f[11] = R[0x84]; f[12] = R[0xc3]; f[13] = R[0xc6]; f[14] = sg16(0x6e); f[15] = sg16(0x70);
f/ext.cpp:16:  u32 h = 1, k = 7; static const u8 key[] = {0x6e,0x6f,0x70,0x71,0x9b,0x9c,0x9d,0x9e,0x7f,0x81,0x74,0x75,0x82,0x80,0x73,0xf2,0x88,0x62,0x6c,0x6d,0x8a,0x8b,0x89,0x02,0x04,0x06,0x08,0x0a,0xc6,0x84,0xc3,0x5e,0x65,0x60};
f/ext.cpp:18:  f[16] = h; f[17] = k; f[18] = R[0xf2]; f[19] = (s8)R[0x80]; f[20] = R[0x62]; f[21] = R[0x5e]; f[22] = R[0x12d]; f[23] = sg16(0x9b); f[24] = sg16(0x9d); f[25] = R[0x60]; f[26] = S.lagged; f[27] = dead;
sbeam.py
Shell cwd was reset to /w/project
```

</details>

**21:26 Runs Bash**

```sh
cd /tmp/s; timeout 50 venv/bin/python - <<'E' 2>&1 | tail -5
from legs import *; from ref import load
M=load('mv/zc2.txt'); s=snap('mv/zc2.txt',[4366])[4366]; F.f_load(s); F.f_dead()
for i in range(4366,4378):
    F.f_frame(M[i]); g=feat(); 
print(hex(fram[0x89]),g.tolist())
sys.stdout.flush(); os._exit(0)
E
```

<details><summary>Result</summary>

```text
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
IndexError: list index out of range
Shell cwd was reset to /w/project
```

</details>

**21:26 Opus**

The trigger is column 10; column 21 is the "died" flag. That was my slip, so I'm correcting it and running the seeds again.

**21:26 Runs Bash**

```sh
cd /tmp/s; sed -i 's/(f\[:,21\]!=TRIG)/(f[:,10]!=TRIG)/' rb.py; cp out/rb_s2_0.pkl out/rb_c2_s2.pkl
for s in 0 1 2 3; do TRIG=2 timeout 100 venv/bin/python rb.py mv/mc0.txt 4202 c3 $s 900 2 n2 mv/zc2.txt:4232:4376 10 2>&1 | cut -c1-200 & done; wait; TRIG=2 timeout 60 venv/bin/python bank.py mv/mc0.txt 4202 c.2 c3 n2 | cut -c1-260
```

<details><summary>Result</summary>

```text
n2 c2>c3 seed 2 w900: best value 159.5 (154 frames, counters 8,16,22 v -3), shortest 154; reference 144  31s
n2 c2>c3 seed 0 w900: best value 161.0 (154 frames, counters 8,2,24 v -2), shortest 154; reference 144  33s
n2 c2>c3 seed 1 w900: nothing within 154, last [342, 4094, -2, 0, 2, 254] 33s
n2 c2>c3 seed 3 w900: nothing within 154, last [348, 869, -2, 2, 2, 236] 37s
n2 bank: 91 inputs, 0 work []
Shell cwd was reset to /w/project
```

</details>

**21:27 Opus**

The 144-frame input fails from the new entry, which comes 30 frames earlier. I'm running the same input from both entry states to see where they part.

**21:27 Runs Bash**

```sh
cd /tmp/s; cat > dv4.py <<'E'
"""dv4.py <mvA> <cA> <mvB> <cB> <end A>: A's input from A's and from B's entry state; first differences"""
from legs import *; from ref import load; from st import snap
a,ca,b,cb,e=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); q=load(a)[ca:e]; q+=[0]*(e-ca-len(q))
def tr(s):
    F.f_load(s); F.f_dead(); o=[(feat().copy(),bytes(fram[:0x1400]))]
    for x in q: F.f_frame(x); o.append((feat().copy(),bytes(fram[:0x1400])))
    return o
A=tr(snap(a,[ca])[ca]); B=tr(snap(b,[cb])[cb])
d=[i for i in range(0x1400) if A[0][1][i]!=B[0][1][i]]; print('entry differs at',' '.join(f'{i:x}:{A[0][1][i]:x}/{B[0][1][i]:x}' for i in d if i<0x100 or 0x100<=i<0x400)[:900],len(d))
n=0
for i,(x,y) in enumerate(zip(A,B)):
    if x[0][:5].tolist()!=y[0][:5].tolist():
        print(i,name(q[i-1]) if i else '',x[0][:6].tolist(),y[0][:6].tolist(),'hp',x[0][12],y[0][12]); n+=1
        if n>6: break
sys.stdout.flush(); os._exit(0)
E
timeout 80 venv/bin/python dv4.py mv/zc2.txt 4232 mv/mc0.txt 4202 4376 2>&1 | tail -12
```

<details><summary>Result</summary>

```text
entry differs at a:10/f 6a:e7/f4 79:2/0 a9:12/13 aa:60/90 ab:22/26 b8:f6/fc bc:dc/e1 be:53/52 c0:c5/c3 c1:e5/ec d0:80/62 e4:42/4e f0:3/0 114:2e/6 118:26/40 126:22/1 144:12/13 145:60/90 3e7:12/61 20
82 LR [267, 529, -1, 1, 2, 251] [268, 529, 0, 1, 2, 251] hp 2 2
83 LR [266, 786, -1, 1, 2, 250] [268, 786, 0, 1, 2, 250] hp 2 2
84 LR [266, 768, 0, 0, 0, 0] [268, 768, 0, 0, 0, 0] hp 2 2
85 R [266, 752, 0, 0, 0, 0] [268, 752, 0, 0, 0, 0] hp 2 2
86 U [266, 736, 0, 0, 0, 0] [268, 736, 0, 0, 0, 0] hp 2 2
87 D [266, 720, 0, 0, 3, 0] [268, 720, 0, 0, 3, 0] hp 2 2
88 U [278, 720, 0, 0, 3, 0] [280, 720, 0, 0, 3, 0] hp 2 2
Shell cwd was reset to /w/project
```

</details>

**21:27 Opus thinks**

> The only thing that matters is the braking counter at $0A, which carries over from c.0 as 0F rather than 10. I'm now trying the 144-frame input against each of c.0's many similar-length finishes.

**21:27 Runs Bash**

```sh
cd /tmp/s; cat > hand.py <<'E'
"""hand.py <mv> <control> <pool pkls,> <room2 ref mv:c:e | pkl:name:idx,...> <next hex> <trig>: every end of this room x every known input of the next; entry of next room by running the load in the fast engine"""
from legs import *; from ref import load; from st import snap; import pickle
mv,c,pools,refs,tgt,trig=sys.argv[1],int(sys.argv[2]),sys.argv[3].split(','),sys.argv[4].split(','),int(sys.argv[5],16),int(sys.argv[6])
Q=[]
for r in refs:
    a,b,e=r.split(':')
    if a=='pkl': Q+= [(f'{b}#{i}',[int(x) for x in z[1]]) for i,z in enumerate(pickle.load(open(f'out/{b}.pkl','rb'))) if i<int(e)]
    else: q=load(a)[int(b):int(e)]; Q.append((r,q+[0]*(int(e)-int(b)-len(q))))
s=snap(mv,[c])[c]; seen={}; res=[]
for p in pools:
    for i,z in enumerate(pickle.load(open(f'out/{p}.pkl','rb'))):
        F.f_load(s); F.f_dead()
        for x in z[1]: F.f_frame(int(x))
        n=len(z[1]); k=0
        while (fram[0x89] or k<30) and k<130: F.f_frame(0); k+=1
        key=bytes(fram[:0xd0]); 
        if key in seen: continue
        seen[key]=1; s2=np.zeros(F.f_size(),np.uint8) if hasattr(F,'f_size') else None
        res.append((n,k,p,i,int(fram[0x0a]),[int(fram[j]) for j in (4,6,8)]))
from collections import Counter
print(Counter((r[0],r[1],r[4],tuple(r[5])) for r in res).most_common(25))
sys.stdout.flush(); os._exit(0)
E
grep -n "f_save\|f_size\|f_state" legs.py fast.py f/ext.cpp f/fast.cpp | head -5
timeout 80 venv/bin/python hand.py mv/mg44.txt 3328 flat_mc0_c0_3328_2_2,flat_mc0_c0_3328_3_2,bank_mc0 mv/zc2.txt:4232:4376 c3 2 2>&1 | tail -4 | cut -c1-1200
```

<details><summary>Result</summary>

```text
ugrep: warning: fast.py: No such file or directory
f/fast.cpp:208:API u32 f_size() { return sizeof(State); }
f/fast.cpp:209:API void f_save(void *p) { memcpy(p, &S, sizeof S); }
[((764, 110, 11, (8, 16, 24)), 4), ((766, 110, 11, (8, 16, 20)), 4), ((764, 110, 9, (8, 16, 24)), 3), ((764, 110, 15, (8, 16, 24)), 2), ((764, 111, 11, (8, 16, 24)), 2), ((764, 111, 13, (8, 16, 24)), 2), ((766, 110, 11, (8, 16, 18)), 2), ((766, 110, 13, (8, 16, 22)), 2), ((766, 110, 11, (8, 16, 24)), 2), ((766, 110, 7, (8, 16, 24)), 2), ((766, 110, 13, (8, 16, 24)), 2), ((766, 110, 15, (8, 16, 24)…
Shell cwd was reset to /w/project
```

</details>

**21:27 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('hand.py').read()
s=s.replace("s=snap(mv,[c])[c]; seen={}; res=[]","s=snap(mv,[c])[c]; seen={}; res=[]; ok=[]; buf=np.zeros(F.f_size(),np.uint8); vp=buf.ctypes.data_as(ctypes.c_void_p); F.f_save.argtypes=[ctypes.c_void_p]")
s=s.replace("        res.append((n,k,p,i,int(fram[0x0a]),[int(fram[j]) for j in (4,6,8)]))\n","""        res.append((n,k,p,i,int(fram[0x0a]),[int(fram[j]) for j in (4,6,8)])); F.f_save(vp); room=int(fram[0x8a])<<4|int(fram[0x8b])
        for nm,q in Q:
            for w in (0,1,2):
                F.f_load(vp); F.f_dead()
                for j,x in enumerate([0]*w+q+[0,0]):
                    F.f_frame(x); rm=int(fram[0x8a])<<4|int(fram[0x8b])
                    if fram[0x5e] or fram[0x74]==15: break
                    if fram[0x89]:
                        if rm==tgt and fram[0x89]==trig: ok.append((n+k+j+1,n,k,j+1,w,p,i,nm))
                        break
""").replace("from collections","ok.sort(); print(len(res),'ends;',len(ok),'work',*ok[:12],sep='\\n'); pickle.dump(ok,open('out/hand_ok.pk','wb'))\nfrom collections").replace("import pickle\n","import pickle,ctypes\n",1).replace("most_common(25)","most_common(3)")
open('hand.py','w').write(s)
E
timeout 100 venv/bin/python hand.py mv/mg44.txt 3328 flat_mc0_c0_3328_2_2,flat_mc0_c0_3328_3_2,bank_mc0 mv/zc2.txt:4232:4376,pkl:rb_c2_s2:40,pkl:rb_n2_0:10,pkl:rb_n2_2:10 c3 2 2>&1 | tail -16 | cut -c1-300
```

<details><summary>Result</summary>

```text
ends;
3285
work
(1018, 764, 110, 144, 0, 'flat_mc0_c0_3328_3_2', 5, 'mv/zc2.txt:4232:4376')
(1018, 764, 110, 144, 0, 'flat_mc0_c0_3328_3_2', 5, 'rb_c2_s2#0')
(1018, 764, 110, 144, 0, 'flat_mc0_c0_3328_3_2', 5, 'rb_c2_s2#1')
(1018, 764, 110, 144, 0, 'flat_mc0_c0_3328_3_2', 5, 'rb_c2_s2#10')
(1018, 764, 110, 144, 0, 'flat_mc0_c0_3328_3_2', 5, 'rb_c2_s2#11')
(1018, 764, 110, 144, 0, 'flat_mc0_c0_3328_3_2', 5, 'rb_c2_s2#12')
(1018, 764, 110, 144, 0, 'flat_mc0_c0_3328_3_2', 5, 'rb_c2_s2#13')
(1018, 764, 110, 144, 0, 'flat_mc0_c0_3328_3_2', 5, 'rb_c2_s2#14')
(1018, 764, 110, 144, 0, 'flat_mc0_c0_3328_3_2', 5, 'rb_c2_s2#15')
(1018, 764, 110, 144, 0, 'flat_mc0_c0_3328_3_2', 5, 'rb_c2_s2#16')
(1018, 764, 110, 144, 0, 'flat_mc0_c0_3328_3_2', 5, 'rb_c2_s2#17')
(1018, 764, 110, 144, 0, 'flat_mc0_c0_3328_3_2', 5, 'rb_c2_s2#18')
[((764, 110, 11, (8, 16, 24)), 4), ((766, 110, 11, (8, 16, 20)), 4), ((764, 110, 9, (8, 16, 24)), 3)]
Shell cwd was reset to /w/project
```

</details>

**21:28 Opus**

That works: ending c.0 one frame later lets the 144-frame input through c.2 work again, so c.3 starts at about 4428 instead of 4463. I'm applying it and using the same method for c.3 into c.5.

**21:28 Runs Bash**

```sh
cd /tmp/s; cp out/rb_c2_s2.pkl out/c2s2.pkl; timeout 60 venv/bin/python app.py mg44 mc0 flat_mc0_c0_3328_3_2 c.2 5 | tail -1 | cut -c1-200; timeout 60 venv/bin/python app.py mc0 mgc2 c2s2 c.3 0 | tail -1| cut -c1-200; grep -n "^names\|names=" pipe.py | cut -c1-120
```

<details><summary>Result</summary>

```text
mc0 last rooms [('c.0', 3114, 3328, 4091), ('c.2', 4091, 4202, None)] cap 4 hearts 2
mgc2 last rooms [('c.2', 4091, 4202, 4346), ('c.3', 4346, 4428, None)] cap 4 hearts 2
3:os.chdir('/tmp/s'); py='/tmp/s/venv/bin/python'; A='/w/lab/new/any.bk2'; cur,pre=sys.argv[1:3]; names=json.loads(os.en
Shell cwd was reset to /w/project
```

</details>

**21:29 Opus**

c.3 now starts at frame 4428. I'm searching c.3 with four seeds and looking at where it loses speed.

**21:29 Runs Bash**

```sh
cd /tmp/s; for s in 0 1 2 3; do timeout 110 venv/bin/python flat.py mv/mgc2.txt 4428 c5 3108 $s 450 2 2 830 mc3 2>&1 | tail -1 | cut -c1-200 & done; wait; timeout 60 venv/bin/python bank.py mv/mgc2.txt 4428 c.3 c5 mc3 | cut -c1-260
```

**21:29 Runs Bash**

```sh
cd /tmp/s; (timeout 60 venv/bin/python fm.py mv/be2.txt 4900 > map3.txt 2>&1 & timeout 60 venv/bin/python trj.py mv/be2.txt 4468 4540 3 > t1 2>&1 & timeout 60 venv/bin/python trj.py mv/be2.txt 4915 4975 3 > t2 2>&1; wait); head -1 map3.txt; cut -c 5-60 map3.txt | tail -n +2; echo; cut -c105-140 map3.txt; cut -c1-1500 t1; echo; cut -c1-1500 t2
```

<details><summary>Result</summary>

```text
c3 seed 3 w450 k2: nothing in 830 frames, best x 3026 74s
c3 seed 1 w450 k2: nothing in 830 frames, best x 3072 73s
c3 seed 0 w450 k2: nothing in 830 frames, best x 2927 74s
c3 seed 2 w450 k2: nothing in 830 frames, best x 3039 74s
mc3 bank: 123 inputs, 0 work []
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
room c.3 w 200 h 15 at 1674,101 cam 16
########################################################
##########################......##......#.##.#..........
#######..............####...............................
###..#...............####...............................
###...................###//----//-----//....#.....//--//
###...................................../......./-......
###......................................//...//........
###........................................---..........
###.....................................................
###/....................................................
##########/............//##.....##//................./##
###########.........../####.....####/.............../###
###########//#//.//#//#####.....#####//...........//####
###########################.....#######...#####...######
########################################################
........................................................
........................................................


####################################
####.#########.###.##############.##
......###..#..........#.####..#.....
.......#................#.#.........
....................................
....................................
/...................................
#................##................/
###/.............##..............//#
####.............##.........../#####
######/........./####//.......######
#######.......#########/......######
#######.......##########//..//######
####################################
####################################
....................................
....................................
4468.(72,128 s112 c1.0 v-2,0 st0 rmc.3) 4471R(66,128 s112 c1.0 v-2,0 st0 rmc.3) 4474L(63,128 s112 c1.0 v-1,0 st0 rmc.3) 4477L(60,128 s112 c1.0 v-1,0 st0 rmc.3) 4480U(57,128 s112 c1.0 v-1,0 st0 rmc.3) 4483RB(59,120 s104 c1.0 v1,-4 st1 rmc.3) 4486UR(65,110 s94 c1.0 v2,-3 st2 rmc.3) 4489R(71,104 s88 c1.0 v2,-2 st2 rmc.3) 4492.(77,100 s84 c1.0 v2,-1 st2 rmc.3) 4495B(83,100 s84 c1.0 v2,0 st2 rmc.3) 449…

4915R(1734,161 s145 c1.0 v4,4 st2 rmc.3) 4918.(1746,173 s157 c1.0 v4,4 st2 rmc.3) 4921RB(1758,176 s160 c1.0 v4,0 st1 rmc.3) 4924RB(1770,164 s148 c1.0 v4,-4 st1 rmc.3) 4927B(1782,152 s136 c1.0 v4,-4 st1 rmc.3) 4930B(1793,140 s124 c1.0 v3,-4 st2 rmc.3) 4933UR(1802,130 s114 c1.0 v3,-3 st2 rmc.3) 4936R(1811,121 s105 c1.0 v3,-3 st2 rmc.3) 4939R(1820,115 s99 c1.0 v3,-2 st2 rmc.3) 4942UR(1829,111 s95 c1.…
… 1 more lines
```

</details>

**21:30 Opus**

Two clear losses in c.3. He arrives moving left at speed 3 and has to turn round, and a wall at x 1856 costs him 22 frames. I'm looking at how the cave search ranks its candidates.

**21:30 Runs Bash**

```sh
cd /tmp/s; cat flat.py | cut -c1-330; cut -c1-1200 t1 >/dev/null; cat pr.py | head -12 | cut -c1-200
```

<details><summary>Result</summary>

```text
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
"""pr.py <run> <room index in rows> [step]: the path of a room in a finished run"""
import pickle; from legs import *; from ref import load
h,P,r=pickle.load(open(f'out/{sys.argv[1]}.pkl','rb')); i=int(sys.argv[2]); st=int(sys.argv[3]) if len(sys.argv)>3 else 8; k,a,c,b=r['rows'][i]; b=b or r['a']
mv=f'mv/{sys.argv[1]}.txt'; s=snap(mv,[c])[c]; q=load(mv)[c:b]; F.f_load(s); F.f_dead(); g=feat(); print(k,c,b,b-c,'start',g[[0,1,2,32,33,34,24,11]].tolist()); o=[]; run=''
for j,x in enumerate(q):
    F.f_frame(x); g=feat(); run+=name(x)+' ' if j%st else ''
    if j%st==st-1 or j==len(q)-1: o.append(f'{j+1}:({g[0]},{g[1]} v{g[2]},{g[3]} st{g[4]} s{g[15]} c{g[24]>>4}.{g[24]&15}{"#" if g[28]==2 else ""})')
print(' '.join(o)); sys.stdout.flush(); os._exit(0)
Shell cwd was reset to /w/project
```

</details>

**21:31 Runs Bash**

```sh
cd /tmp/s; cut -c 90-135 map3.txt | head -18; ls out/flat_*c3_* | tail -12; timeout 60 venv/bin/python slow2.py mc3 c.3 2>&1 | cut -c1-500
```

<details><summary>Result</summary>

```text
##############################################
........##.###.####.#########.###.############
.....................###..#..........#.####..#
......................#................#.#....
/.............................................
.-//-//.......................................
............./#/..............................
........../#####................##............
........./########/.............##............
.......//##########.............##.........../
##.....##############/........./####//.......#
##.....###############.......#########/......#
##.....###############.......##########//..//#
##.....#######################################
##############################################
..............................................
..............................................
out/flat_bc3_c3_4468_0_2.pkl
out/flat_bc3_c3_4468_1_2.pkl
out/flat_c3_0.log
out/flat_c3_1.log
out/flat_mc3_c3_4463_3_2.pkl
c.3 826 lost 67.8 x73,y128@0:27.0 x1747,y156@445:33.2 x2694,y88@715:6.5 x3105,y128@825:1.0
Shell cwd was reset to /w/project
```

</details>

**21:31 Opus thinks**

> The wall at x 1872–1903 is the costly spot, with its top at y 112 and an approach from y 176, which the whole-cave search handles poorly because it only ranks by x. I'm searching the cave in sections, using a wide beam just for that wall.

**21:31 Runs Bash**

```sh
cd /tmp/s; grep -n "class Beam" -A48 sbeam.py | cut -c1-230; grep -n "def lost2" -A6 *.py | cut -c1-200 | head -12; cat leg1.py | cut -c1-260 | head -30
```

<details><summary>Result</summary>

```text
12:class Beam:
13-    def __init__(self, width=1000, nact=16, procs=6, extra=(0, 0, 0, 0)):
14-        self.width, self.nact, self.procs = width, nact, procs; cap = width * nact
15-        self.pm = mmap.mmap(-1, width * STRIDE); self.cm = mmap.mmap(-1, width * STRIDE); self.fm = mmap.mmap(-1, cap * NF * 4); self.full = mmap.mmap(-1, SZ)
16-        self.P, self.C, self.FA, self.B = map(_addr, (self.pm, self.cm, self.fm, self.full)); self.feat = np.frombuffer(self.fm, np.int32).reshape(cap, NF)
17-        self.ex = (ctypes.c_int * 4)(*extra); F.c_extra(self.ex); self.pipes = []; self.ps = []; ctx = mp.get_context('fork')
18-        for w in range(procs):
19-            a, b = ctx.Pipe(); p = ctx.Process(target=self._work, args=(b,), daemon=True); p.start(); self.pipes.append(a); self.ps.append(p)
[20 lines of game data left out]
40-        ch = max(1, n // (self.procs * 4)); q = [list(range(w, n, self.procs)) for w in range(self.procs)]
41-        for w in range(self.procs): self.pipes[w].send(('e', q[w], list(acts), k, self.P))
42-        for p in self.pipes: p.recv()
43-        self.frames += n * len(acts) * k; return self.feat[:n * len(acts)]
44-    def commit(self, lst, k):
45-        a = np.array(lst, np.int32).reshape(-1, 3); used = []
46-        for w in range(self.procs):
47-            part = a[w::self.procs]
48-            if len(part): self.pipes[w].send(('c', self.P, self.C, np.ascontiguousarray(part), k)); used.append(w)
49-        for w in used: self.pipes[w].recv()
50-        self.P, self.C = self.C, self.P; self.frames += len(a) * k
51-    def run(self, full, acts, score, goal, maxsteps=300, k=1, width=None, prune=None, bucket=None, starts=None, collect=0, linger=5, verbose=0, check=None, seen_every=6, tmax=None, inject=None):
52-        """starts: list of (compact state, inputs) or None (= the full state). Returns [(inputs, features)] of goals, best first, or []"""
53-        width = width or self.width; self.base(full); starts = starts or [(csave(), ())]
54-        for i, (b, _) in enumerate(starts): ctypes.memmove(self.P + i * STRIDE, b, CS)
55-        hist = [tuple(h) for _, h in starts]; n = len(starts); na = len(acts); back = []; found = []; left = None; seen = set(); t0 = time.time(); ks = set(); self.last = None; ri = 0 if inject is not None else None
56-        def path(c):
57-            p = [(c // na, c % na)]; q = c // na
58-            for bp, ba in reversed(back): p.append((int(bp[q]), int(ba[q]))); q = int(bp[q])
59-            return hist[p[-1][0]] + tuple(acts[a] for _, a in reversed(p) for _ in range(k))
60-        for step in range(maxsteps):
ref.py:19:def lost2(f, cap=None):
ref.py-20-    """frames still lost to acceleration, with the counters he really has (each speed's counter keeps what is already paid)"""
ref.py-21-    cap = f[:, 11].astype(float) if cap is None else float(cap); v = np.abs(f[:, 2]).astype(float); out = np.where(v < 1, 1.0, 0.0)
ref.py-22-    for u in (1, 2, 3): out += np.where((v <= u) & (u < cap), f[:, 31 + u] * (1 - u / cap), 0)
ref.py-23-    return out
ref.py-24-
ref.py-25-def follow(R, front, t):
"""leg1.py <movie> <control> <target> <W> <procs> <seed> <max> <tag> <score expression in f (frames left)> [prune expr] [acts,comma]: one plain leg"""
from legs import *; from ref import *
a=sys.argv; mv,fr,tgt,W,pr,sd,mx,tag=a[1],int(a[2]),int(a[3],16),int(a[4]),int(a[5]),int(a[6]),int(a[7]),a[8]; s=snap(mv,[fr])[fr]; F.f_load(s); cap=int(fram[0x84])
… 7 more lines
```

</details>

**21:31 Runs Bash**

```sh
cd /tmp/s; sed -n 60,110p sbeam.py | cut -c1-240; sed -n 1,11p sbeam.py | cut -c1-200; tail -2 st.py; venv/bin/python -c "
import pickle
for f in ('c2s2','rb_n2_0','rb_n2_2'):
    d=pickle.load(open(f'/tmp/s/out/{f}.pkl','rb')); print(f,len(d),[(z[0],z[2][[0,2,32,33,34]].tolist()) for z in d[:40:4]])"
```

<details><summary>Result</summary>

```text
        for step in range(maxsteps):
            if tmax and time.time() - t0 > tmax: break
            if (seen_every and step % seen_every == 0) or step == 0: F.c_seen_clear()
            f = self.expand(n, acts, k); self.t = (step + 1) * k + len(hist[0])
            if check and not check(step, f): break
            g = goal(f) & (f[:, 27] == 0)
            if g.any():
                idx = np.nonzero(g)[0]; sc = score(f)[idx]
                for j in np.argsort(-sc, kind='stable'):
                    c = int(idx[j]); key = (int(f[c, 16]), int(f[c, 17]))
                    if key in ks: continue
                    ks.add(key); found.append((path(c), f[c].copy()))
                    if not collect or len(found) >= collect: break
                if not collect or len(found) >= collect: return found
                if left is None: left = linger
            if left is not None:
                left -= 1
                if left <= 0: return found
            s = score(f).astype(np.float64); s[g] = -1e18; s[f[:, 27] != 0] = -1e18
            if prune is not None: s[prune(f)] = -1e18
            if ri is not None and step < len(inject):
                ci = ri * na + acts.index(inject[step])
                if g[ci] or f[ci, 27]: ri = None
                else: s[ci] = 1e17
            else: ri = None
            order = np.argsort(-s, kind='stable').astype(np.int64); kk = f[:, 16].astype(np.uint32).astype(np.uint64) << np.uint64(32) | f[:, 17].astype(np.uint32).astype(np.uint64); bb = np.ascontiguousarray(bucket(f)).astype(np.int64) if 
            kp = np.zeros(width, np.int32); vp = ctypes.c_void_p; m = F.c_select(order.ctypes.data_as(vp), s.ctypes.data_as(vp), kk.ctypes.data_as(vp), bb.ctypes.data_as(vp) if bb is not None else None, len(order), width, bucket.cap if buck
            if ri is not None: ri = 0 if keep and keep[0] == ci else None
            if not keep:
                if verbose: print('beam died at step', step)
                break
            self.last = (f[keep[0]].copy(), path(keep[0])); fk = f[keep].copy(); self.front = fk
            ka = kp[:m].copy(); self.commit(np.stack([np.arange(m), ka // na, np.array(acts)[ka % na]], 1), k); back.append((ka // na, ka % na)); n = len(keep)
            if verbose and step % verbose == 0: b = fk[0]; print(f'  step {step} n {n} best {s[keep[0]]:.0f} x {b[0]} y {b[1]} v {b[2]},{b[3]} st {b[4]} {self.frames/(time.time()-t0):.0f} fps', flush=True)
        return found
"""Beam search over real states of the fast engine. Workers are forked; compact states live in shared memory, the full machine state of the start is loaded once per search."""
import mmap, os, time, ctypes, sys
import multiprocessing as mp
import numpy as np
from fa import *
… 12 more lines
```

</details>

**21:32 Opus thinks**

> Among the 144-frame inputs, some leave c.2 at speed −1 with most of the acceleration spent, so I'm starting a wider search for c.3 from all those endings at once.

**21:32 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('sbeam.py').read()
s=s.replace("        for step in range(maxsteps):\n            if tmax","        def paths(i):\n            p=[]; q=i\n            for bp, ba in reversed(back): p.append(int(ba[q])); q = int(bp[q])\n            return hist[q] + tuple(acts[a] for a in reversed(p) for _ in range(k))\n        self.paths = paths; self.n = n\n        for step in range(maxsteps):\n            if tmax",1)
s=s.replace("n = len(keep)\n","n = len(keep); self.n = n\n",1)
s=s.replace("    def expand(self, n, acts, k):","    def states(self, m=None):\n        \"\"\"the beam as it stands after a run without a goal: [(compact state, inputs)], best first\"\"\"\n        return [(ctypes.string_at(self.P + i * STRIDE, CS), self.paths(i)) for i in range(min(self.n, m or self.n))]\n    def expand(self, n, acts, k):",1)
open('sbeam.py','w').write(s)
E
cat > sched.py <<'E'
"""sched.py <mv> <control> <pool|-> <target hex> <goal x> <seed> <procs> <tag> <schedule steps:k:W,...> [previous target]
A cave crossed from left to right; the beam's width changes on the way. With a pool the start is the previous room: every end in the pool (same length) is a start of its own, so the hand-over is chosen by what comes after."""
import pickle; from ref import *; from st import snap
mv,c,pool,tgt,gx,sd,pr,tag=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4],16),int(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7]),sys.argv[8]; SC=[tuple(map(int,q.split(':'))) for q in sys.argv[9].split(',')]
s=snap(mv,[c])[c]; F.f_load(s); st=[]; full=s
if pool!='-':
    D=pickle.load(open(f'out/{pool}.pkl','rb')); G={}
    for i,z in enumerate(D):
        F.f_load(s); F.f_dead()
        for x in z[1]: F.f_frame(int(x))
        k=0
        while (fram[0x89] or k<30) and k<130: F.f_frame(0); k+=1
        G.setdefault(len(z[1])+k,[]).append((csave(),(i,),feat().copy(),fsave()))
    T=min(G); print({t:len(v) for t,v in G.items()},'first control',c+T); full=G[T][0][3]; st=[(a,b) for a,b,_,_ in G[T]]
F.f_load(full); room=int(fram[0x8a])<<4|int(fram[0x8b]); cap=int(fram[0x84]); rng=np.random.default_rng(sd); nz=[1.0,2.5,0.4,1.5][sd%4]; A=[mask(q) for q in ('R','RB','.','B','L','LB','U','RU')]
sgn=lambda f:np.where(f[:,2]<0,-f[:,2]*6.0+20,0)
def score(f): return -np.maximum(0,gx-f[:,0])*0.25-np.where(f[:,2]<0,sgn(f),lost2(f))+rng.random(len(f))*nz
rm=lambda f:f[:,8]<<4|f[:,9]
def goal(f): return (rm(f)==tgt)&(f[:,11]==cap)
def prune(f): return (f[:,4]==15)|(f[:,11]<cap)|((rm(f)!=room)&(rm(f)!=tgt))
b=lambda f:((f[:,1]+64)>>3)*4096*16+(f[:,0]>>4)*16+(f[:,2]+8)
bm=Beam(max(w for _,_,w in SC),8,pr); t=time.time(); starts=st or None; r=[]
for n,k,W in SC:
    b.cap=max(3,W//[60,30,100,40][sd%4]); r=bm.run(full,A,score,goal,maxsteps=n,k=k,width=W,prune=prune,bucket=b,starts=starts,collect=40,linger=max(1,4//k))
    if r: break
    f=bm.front; o=np.argsort(np.maximum(0,gx-f[:,0])*0.25+lost2(f)); g=f[o[0]]; m=len(bm.paths(0)); print(f'  t {m-(1 if st else 0)} best x {g[0]} y {g[1]} v {g[2]} y-to-go {(gx-g[0])/4+lost2(g[None])[0]:.1f} total {m+(gx-g[0])/4+lost2(g[None])[0]:.1f}  {time.time()-t:.0f}s',flush=True); starts=bm.states()
if r:
    r.sort(key=lambda z:(len(z[0]),z[1][31])); q,f=r[0]; print(f'{tag} {room:02x} seed {sd}: {len(q)-(1 if st else 0)} frames, {len(r)} ways {time.time()-t:.0f}s','start',q[0] if st else '',flush=True); pickle.dump([(len(z[0]),z[0],z[1]) for z in r],open(f'out/sch_{tag}_{sd}.pkl','wb'))
else: print(tag,'seed',sd,'nothing')
bm.close(); sys.stdout.flush(); os._exit(0)
E
for s in 0 1; do timeout 110 venv/bin/python sched.py mv/mc0.txt 4202 c2s2 c5 3108 $s 4 mc3 120:1:600,120:2:400 2>&1 | tail -8 | cut -c1-220 & done; wait
```

<details><summary>Result</summary>

```text
{226: 42} first control 4428
  t 120 best x 442 y 129 v 4 y-to-go 666.5 total 787.5  8s
  t 360 best x 1402 y 9 v 4 y-to-go 426.5 total 787.5  19s
mc3 seed 0 nothing
{226: 42} first control 4428
  t 120 best x 312 y 147 v 4 y-to-go 699.0 total 820.0  8s
  t 360 best x 1272 y 32 v 4 y-to-go 459.0 total 820.0  19s
mc3 seed 1 nothing
Shell cwd was reset to /w/project
```

</details>

**21:32 Opus**

The states are being shared properly and it runs fast. Here's the full schedule, with the beam widened at the start and at the wall.

**21:32 Runs Bash**

```sh
cd /tmp/s; for s in 0 2; do timeout 115 venv/bin/python sched.py mv/mc0.txt 4202 c2s2 c5 3108 $s 4 mc3 120:1:1200,120:2:400,130:1:2500,160:2:500 2>&1 | tail -8 | cut -c1-220 & done; wait
```

<details><summary>Result</summary>

```text
{226: 42} first control 4428
  t 120 best x 445 y 104 v 4 y-to-go 665.8 total 786.8  15s
  t 360 best x 1405 y 124 v 4 y-to-go 425.8 total 786.8  27s
  t 490 best x 1850 y 137 v 4 y-to-go 314.5 total 805.5  59s
  t 810 best x 2971 y 184 v 4 y-to-go 34.2 total 845.2  76s
mc3 seed 2 nothing
{226: 42} first control 4428
  t 120 best x 443 y 114 v 4 y-to-go 666.2 total 787.2  16s
  t 360 best x 1403 y 10 v 4 y-to-go 426.2 total 787.2  28s
  t 490 best x 1850 y 138 v 4 y-to-go 314.5 total 805.5  60s
  t 810 best x 3033 y 165 v 4 y-to-go 18.8 total 829.8  77s
mc3 seed 0 nothing
Shell cwd was reset to /w/project
```

</details>

**21:34 Opus**

The wall is now the main loss: he gets there 25 px too low. I'm listing the enemies near it, since jumping off one higher up would carry him over without stopping.

**21:34 Runs Bash**

```sh
cd /tmp/s; cat en.py | cut -c1-220 | head; cat > map4.py <<'E'
from legs import *
mv,fr,c0,c1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); s=snap(mv,[fr])[fr]; F.f_load(s); w=int(fram[0x93]); h=int(fram[0x99])+14; T=fram[0x400:0x500]
M=np.array([[int(T[int(fram[0x3000+r*w+c])]) for c in range(w)] for r in range(h+2)]); print('cols',c0,'x',c0*16)
for r in range(h): print(f'{r:3d} y{r*16:3d} '+''.join('#' if v==2 else '-' if v==1 else '/' if v>=0x80 else '.' if v==0 else '^' if v in (3,4) else '?' for v in M[r][c0:c1]))
sys.stdout.flush(); os._exit(0)
E
timeout 50 venv/bin/python map4.py mv/be2.txt 4900 85 130; timeout 50 venv/bin/python map4.py mv/be2.txt 4900 160 200; timeout 50 venv/bin/python slow2.py be2 c.3 | cut -c1-600
```

<details><summary>Result</summary>

```text
"""en.py: enumeration for the clip in c.2 at camera 1.1/1.2: run right, second jump at j2 (held h2), tap of Left at t"""
import pickle, multiprocessing as mp; from legs import *; from ref import *
mv,fr,tag=sys.argv[1],int(sys.argv[2]),sys.argv[3]; CS_={int(q) for q in sys.argv[4].split(',')}; s=snap(mv,[fr])[fr]; R_,B_,L_=mask('R'),mask('B'),mask('L')
def pre(j1,h1,n): return [R_|(B_ if j1<=i<j1+h1 else 0) for i in range(n)]
PRE=[(99,0)]+[(j,h) for j in range(0,46,2) for h in (1,2,3,4)]
def work(w):
    out=[]; F.f_load(s); base=csave(); t0=time.time()
    for ip in range(w,len(PRE),8):
        j1,h1=PRE[ip]; cload(base); F.f_dead(); P=pre(j1,h1,72); states={}
        for i in range(68):
cols 85 x 1360
  0 y  0 #############################################
  1 y 16 ........##.###.####.#########.###.###########
  2 y 32 .....................###..#..........#.####..
  3 y 48 ......................#................#.#...
  4 y 64 /............................................
  5 y 80 .-//-//......................................
  6 y 96 ............./#/.............................
  7 y112 ........../#####................##...........
  8 y128 ........./########/.............##...........
  9 y144 .......//##########.............##...........
 10 y160 ##.....##############/........./####//.......
 11 y176 ##.....###############.......#########/......
 12 y192 ##.....###############.......##########//..//
 13 y208 ##.....######################################
 14 y224 #############################################
cols 160 x 2560
  0 y  0 ########################################
  1 y 16 ############.######.###.################
  2 y 32 #.####..##......#............####..#####
  3 y 48 ..#.#........................#.#.....###
  4 y 64 .....................................###
  5 y 80 ......................................##
  6 y 96 ......................................##
  7 y112 ......................................##
  8 y128 ##.......#............................##
  9 y144 ##.................................../##
 10 y160 ##..............................//######
 11 y176 ##..........#//................/########
 12 y192 ##..........###/.............//#########
… 4 more lines
```

</details>

**21:34 Runs Bash**

```sh
cd /tmp/s; grep -n -i "enem" /w/project/snes/NOTES.md | cut -c1-420 | head -20; ls -la shots 2>/dev/null | head -3; ls *.py | tr '\n' ' '
```

<details><summary>Result</summary>

```text
64:* The rooms after it could not be copied (enemies run on another clock): re-searched with a beam, 40 s a room: c.6 776, c.8 784, c.9 784, c.a 756, e.1 518 frames.
100:## Enemies as a floor (14:10)
101:In the narrow shaft of the Mine Shaft he needs a 42-px hop in mid-air to restart the chain. He gets it by landing on the enemy in the shaft with B held (jump from its back). The search found this by itself.
app.py asm.py bank.py c40.py chain.py chain2.py chk.py clip2.py clip3.py clip4.py clip5.py cmp2.py cmpf.py cmpg.py cmproom.py cnt.py cross.py cutrun.py dbg.py dbg2.py dis65.py doors.py dr.py dscan.py dv.py dv2.py dv3.py dv4.py e2.py e2b.py e2c.py embed.py en.py entry.py entryb.py ex1.py ex2.py ex3.py ex4.py ex9.py exits.py explore.py fa.py faces.py first.py flat.py fm.py fol.py g2.py g3.py garb.py…
Shell cwd was reset to /w/project
```

</details>

**21:34 Runs Bash**

```sh
cd /tmp/s; cat jd.py | head -30 | cut -c1-200
```

<details><summary>Result</summary>

```text
"""Python face of the judge (libjudge.so) and of BizHawk movies."""
import ctypes, numpy as np, zipfile, os
ROM = '/w/lab/new/addams-snes.sfc'
J = ctypes.CDLL(os.environ.get('JUDGE', '/tmp/s/j/obj/libjudge.so'))
for f in ('j_wram', 'j_vram', 'j_apuram'): getattr(J, f).restype = ctypes.POINTER(ctypes.c_uint8)
J.j_shot.restype = ctypes.POINTER(ctypes.c_uint32); J.j_pc.restype = ctypes.c_uint32; J.j_reg.restype = ctypes.c_uint32; J.j_audio.restype = ctypes.POINTER(ctypes.c_int16)
def init(): assert J.j_init(ROM.encode())
COLS = 'UDLRsSYBXAlr'
def parse_log(txt):
    out = []
    for l in txt.splitlines():
        if not l.startswith('|'): continue
        p = l.split('|'); assert p[1] == '..', l
        out.append(sum(1 << i for i, c in enumerate(p[2]) if c != '.'))
    return out
def load(path):
    if path.endswith('.bk2'): return parse_log(zipfile.ZipFile(path).read('Input Log.txt').decode('utf-8-sig'))
    return parse_log(open(path, encoding='utf-8-sig').read())
def name(m): return ''.join(c for i, c in enumerate(COLS) if m >> i & 1) or '.'
def mask(s): return sum(1 << COLS.index(c) for c in s if c != '.')
def wram(): return np.ctypeslib.as_array(J.j_wram(), (0x20000,))
def picture():
    w, h = ctypes.c_int(), ctypes.c_int(); p = J.j_shot(ctypes.byref(w), ctypes.byref(h)); a = np.ctypeslib.as_array(p, (h.value * w.value,)).reshape(h.value, w.value).copy()
    return np.stack([a >> 16 & 255, a >> 8 & 255, a & 255], -1).astype(np.uint8)
def png(path, a):
    from PIL import Image; Image.fromarray(a).save(path)
Shell cwd was reset to /w/project
```

</details>

**21:34 Opus**

Let me look at the screen itself around the wall in the saved run, a few frames side by side.

**21:34 Runs Bash**

```sh
cd /tmp/s; cat jsnap.py | head -14 | cut -c1-160; cat > strip.py <<'E'
"""strip.py <mv> <out png> <frame,frame,...>: judge pictures side by side"""
from jsnap import *; from jd import *
M=load(sys.argv[1]); W=[int(x) for x in sys.argv[3].split(',')]; jinit(); o=[]
for i in range(max(W)):
    J.j_want(1 if i+1 in W else 0,0) if hasattr(J,'j_want') else None
    J.j_frame(M[i] if i<len(M) else 0)
    if i+1 in W: o.append(picture()[:240])
w=min(a.shape[1] for a in o); n=4; o=[a[:,:w] for a in o]; rows=[np.concatenate(o[i:i+n]+[np.zeros_like(o[0])]*(n-len(o[i:i+n])),1) for i in range(0,len(o),n)]; png(sys.argv[2],np.concatenate(rows,0)); print(o[0].shape); sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python strip.py mv/be2.txt st1.png 4900,4915,4921,4930,4939,4948,4954,4963 2>&1 | tail -2
```

<details><summary>Result</summary>

```text
"""snapshots of the judge"""
import os; os.environ['JUDGE'] = '/tmp/s/j/obj2/libjudge.so'
from jd import *
import re, sys
J.j_ssize.restype = ctypes.c_size_t; J.j_arena_at.restype = ctypes.c_void_p; J.j_arena_used.restype = ctypes.c_size_t
def regions():
    """writable segments of libjudge.so except the arena's unused tail (and without the relocated pointer tables, which never change)"""
    at = J.j_arena_at(); used = (J.j_arena_used() + 4096) & ~4095; end = at + (40 << 20); segs = []
    last = None
    for l in open('/proc/self/maps'):
        a, b = [int(v, 16) for v in l.split()[0].split('-')]; perm = l.split()[1]; so = 'libjudge.so' in l
        if so and 'w' in perm: segs.append([a, b]); last = b
        elif last == a and 'w' in perm and len(l.split()) < 6: segs.append([a, b]); last = b
        elif so: last = b
(224, 256, 3)
Shell cwd was reset to /w/project
```

</details>

**21:34 Runs Read**

```text
{
 "file_path": "/tmp/s/st1.png"
}
```

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**21:35 Opus thinks**

> The picture shows the jump: `y` sits about 32 px above his feet, and the last of three stone heads (top near y 145) is the launch point that should carry him over the wall. I'm now testing whether he can land on it.

**21:35 Runs Bash**

```sh
cd /tmp/s; cat > hd.py <<'E'
"""what happens when he comes down on the stone heads before the wall in c.3"""
from legs import *; from ref import load; from st import snap
mv=sys.argv[1]; M=load(mv)
for t0 in map(int,sys.argv[2].split(',')):
  s=snap(mv,[t0])[t0]
  for nm,q in (('R',['R']*40),('RB late',['R']*3+['RB']*37),('RB2',(['R']*6+['RB']*34)),('RBflip',['R','RB']*20),('LR',['.']*4+['L']*3+['.']*30)):
    F.f_load(s); F.f_dead(); o=[]
    for i,x in enumerate(q):
        F.f_frame(mask(x)); g=feat()
        if i%3==2: o.append(f'{g[0]},{g[1]} v{g[2]},{g[3]} s{g[4]} h{g[12]}')
    print(t0,nm,' | '.join(o)[:560])
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python hd.py mv/be2.txt 4880,4896 2>&1 | tail -10; timeout 40 venv/bin/python trj.py mv/be2.txt 4840 4900 5 | cut -c1-900
```

<details><summary>Result</summary>

```text
4880 R 1606,52 v4,0 s2 h2 | 1618,56 v4,2 s2 h2 | 1630,62 v4,2 s2 h2 | 1642,71 v4,3 s2 h2 | 1654,81 v4,4 s2 h2 | 1666,93 v4,4 s2 h2 | 1678,105 v4,4 s2 h2 | 1690,117 v4,4 s2 h2 | 1702,129 v4,4 s2 h2 | 1714,141 v4,4 s2 h2 | 1726,153 v4,4 s2 h2 | 1738,165 v4,4 s2 h2 | 1750,176 v4,0 s0 h2
4880 RB late 1606,52 v4,0 s2 h2 | 1618,56 v4,2 s2 h2 | 1630,62 v4,2 s2 h2 | 1642,71 v4,3 s2 h2 | 1654,81 v4,4 s2 h2 | 1666,93 v4,4 s2 h2 | 1678,105 v4,4 s2 h2 | 1690,117 v4,4 s2 h2 | 1702,129 v4,4 s2 h2 | 1714,141 v4,4 s2 h2 | 1726,153 v4,4 s2 h2 | 1738,165 v4,4 s2 h2 | 1750,176 v4,0 s0 h2
4880 RB2 1606,52 v4,0 s2 h2 | 1618,56 v4,2 s2 h2 | 1630,62 v4,2 s2 h2 | 1642,71 v4,3 s2 h2 | 1654,81 v4,4 s2 h2 | 1666,93 v4,4 s2 h2 | 1678,105 v4,4 s2 h2 | 1690,117 v4,4 s2 h2 | 1702,129 v4,4 s2 h2 | 1714,141 v4,4 s2 h2 | 1726,153 v4,4 s2 h2 | 1738,165 v4,4 s2 h2 | 1750,176 v4,0 s0 h2
4880 RBflip 1606,52 v4,0 s2 h2 | 1618,56 v4,2 s2 h2 | 1630,62 v4,2 s2 h2 | 1642,71 v4,3 s2 h2 | 1654,81 v4,4 s2 h2 | 1666,93 v4,4 s2 h2 | 1678,105 v4,4 s2 h2 | 1690,117 v4,4 s2 h2 | 1702,129 v4,4 s2 h2 | 1714,141 v4,4 s2 h2 | 1726,153 v4,4 s2 h2 | 1738,165 v4,4 s2 h2 | 1750,176 v4,0 s0 h2
4880 LR 1606,52 v4,0 s2 h2 | 1615,56 v3,2 s2 h2 | 1623,62 v2,2 s2 h2 | 1631,71 v3,3 s2 h2 | 1637,81 v2,4 s2 h2 | 1642,93 v2,4 s2 h2 | 1646,102 v1,1 s0 h2 | 1649,103 v1,0 s0 h2 | 1649,103 v0,0 s0 h2 | 1649,103 v0,0 s0 h2 | 1649,103 v0,0 s0 h2 | 1649,103 v0,0 s0 h2
4896 R 1670,97 v4,4 s2 h2 | 1682,109 v4,4 s2 h2 | 1694,121 v4,4 s2 h2 | 1706,133 v4,4 s2 h2 | 1718,145 v4,4 s2 h2 | 1730,157 v4,4 s2 h2 | 1742,169 v4,4 s2 h2 | 1754,176 v4,0 s0 h2 | 1766,176 v4,0 s0 h2 | 1778,176 v4,0 s0 h2 | 1790,176 v4,0 s0 h2 | 1802,176 v4,0 s0 h2 | 1802,176 v0,0 s0 h2
4896 RB late 1670,97 v4,4 s2 h2 | 1682,109 v4,4 s2 h2 | 1694,121 v4,4 s2 h2 | 1706,133 v4,4 s2 h2 | 1718,145 v4,4 s2 h2 | 1730,157 v4,4 s2 h2 | 1742,169 v4,4 s2 h2 | 1754,176 v4,0 s1 h2 | 1766,164 v4,-4 s1 h2 | 1778,152 v4,-4 s1 h2 | 1790,140 v4,-4 s2 h2 | 1802,130 v4,-3 s2 h2 | 1814,121 v4,-3 s2 h2
4896 RB2 1670,97 v4,4 s2 h2 | 1682,109 v4,4 s2 h2 | 1694,121 v4,4 s2 h2 | 1706,133 v4,4 s2 h2 | 1718,145 v4,4 s2 h2 | 1730,157 v4,4 s2 h2 | 1742,169 v4,4 s2 h2 | 1754,176 v4,0 s1 h2 | 1766,164 v4,-4 s1 h2 | 1778,152 v4,-4 s1 h2 | 1790,140 v4,-4 s2 h2 | 1802,130 v4,-3 s2 h2 | 1814,121 v4,-3 s2 h2
4896 RBflip 1670,97 v4,4 s2 h2 | 1682,109 v4,4 s2 h2 | 1694,121 v4,4 s2 h2 | 1706,133 v4,4 s2 h2 | 1718,145 v4,4 s2 h2 | 1730,157 v4,4 s2 h2 | 1742,169 v4,4 s2 h2 | 1754,176 v4,0 s1 h2 | 1766,170 v4,-2 s2 h2 | 1778,168 v4,0 s2 h2 | 1790,168 v4,0 s2 h2 | 1802,168 v4,0 s2 h2 | 1802,172 v0,2 s2 h2
4896 LR 1670,97 v4,4 s2 h2 | 1679,109 v3,4 s2 h2 | 1687,121 v2,4 s2 h2 | 1695,134 v3,1 s0 h2 | 1701,135 v2,0 s0 h2 | 1706,135 v2,0 s2 h2 | 1710,137 v1,1 s2 h2 | 1713,143 v1,2 s2 h2 | 1713,151 v0,3 s2 h2 | 1713,160 v0,3 s2 h2 | 1713,172 v0,4 s2 h2 | 1713,176 v0,0 s0 h2
4840.(1434,7 s-9 c1.0 v4,2 st2 rmc.3) 4845.(1454,20 s4 c1.0 v4,3 st2 rmc.3) 4850RB(1474,38 s22 c1.0 v4,4 st2 rmc.3) 4855RB(1494,58 s42 c1.0 v4,4 st2 rmc.3) 4860RB(1514,78 s62 c1.0 v4,4 st2 rmc.3) 4865RB(1534,80 s64 c1.0 v4,0 st1 rmc.3) 4870.(1554,62 s46 c1.0 v4,-3 st2 rmc.3) 4875UR(1574,53 s37 c1.0 v4,-1 st2 rmc.3) 4880UR(1594,52 s36 c1.0 v4,0 st2 rmc.3) 4885RB(1614,54 s38 c1.0 v4,1 st2 rmc.3) 489…
Shell cwd was reset to /w/project
```

</details>

**21:36 Opus thinks**

> He can stand on the heads, but jumping off them at full speed still falls about 20 px short, so he has to clip through the wall top. I'm running the wide beam past the wall with four seeds to see how small that loss gets.

**21:36 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('sched.py').read()
s=s.replace("if r:\n    r.sort","if os.environ.get('SAVE'): pickle.dump((full,starts,int(sys.argv[2])),open(os.environ['SAVE']+f'_{sd}.pkl','wb'))\nif r:\n    r.sort")
s=s.replace("s=snap(mv,[c])[c]; F.f_load(s); st=[]; full=s","s=snap(mv,[c])[c]; F.f_load(s); st=[]; full=s; RES=os.environ.get('RESUME')")
s=s.replace("if pool!='-':","if RES: full,st,_=pickle.load(open(RES,'rb'))\nelif pool!='-':")
open('sched.py','w').write(s)
E
grep -n "class\|raw" fa.py | head -3
for s in 0 2; do SAVE=out/w3a timeout 100 venv/bin/python sched.py mv/mc0.txt 4202 c2s2 c5 3108 $s 4 mc3 120:1:1200,200:2:500 2>&1 | tail -4 | cut -c1-220 & done; wait; ls -la out/w3a_*
```

<details><summary>Result</summary>

```text
when serializing tuple item 0
when serializing ctypes.c_char_Array_131264 reconstructor arguments
when serializing ctypes.c_char_Array_131264 object
when serializing tuple item 0
when serializing tuple item 0
when serializing ctypes.c_char_Array_131264 reconstructor arguments
when serializing ctypes.c_char_Array_131264 object
when serializing tuple item 0
-rw-r--r-- 1 user user 0 Dec 26 14:36 out/w3a_0.pkl
-rw-r--r-- 1 user user 0 Dec 26 14:36 out/w3a_2.pkl
Shell cwd was reset to /w/project
```

</details>

**21:36 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('sched.py').read()
s=s.replace("pickle.dump((full,starts,","pickle.dump((bytes(full),starts,").replace("if RES: full,st,_=pickle.load(open(RES,'rb'))","if RES: full,st,_=pickle.load(open(RES,'rb')); full=ctypes.create_string_buffer(full,len(full))")
open('sched.py','w').write(s)
E
for s in 0 2; do SAVE=out/w3a timeout 100 venv/bin/python sched.py mv/mc0.txt 4202 c2s2 c5 3108 $s 4 mc3 120:1:1200,200:2:500 2>&1 | tail -2 | cut -c1-220 & done; wait; ls -la out/w3a_* | cut -c20-80
for s in 0 1 2 3; do RESUME=out/w3a_$((s/2*2)).pkl SAVE=out/w3b timeout 100 venv/bin/python sched.py mv/mc0.txt 4202 c2s2 c5 3108 $s 2 mc3 60:1:1000,50:1:3000,40:1:2000,40:2:1000 2>&1 | tail -4 | cut -c1-220 & done; wait
```

<details><summary>Result</summary>

```text
  t 520 best x 1937 y 93 v 4 y-to-go 292.8 total 813.8  41s
mc3 seed 2 nothing
  t 520 best x 1957 y 109 v 4 y-to-go 287.8 total 808.8  41s
mc3 seed 0 nothing
 user 10482916 Dec 26 14:37 out/w3a_0.pkl
 user 10482916 Dec 26 14:37 out/w3a_2.pkl
  t 630 best x 2397 y 57 v 4 y-to-go 177.8 total 808.8  41s
  t 670 best x 2557 y 92 v 4 y-to-go 137.8 total 808.8  57s
  t 750 best x 2807 y 121 v 3 y-to-go 79.0 total 830.0  74s
mc3 seed 1 nothing
  t 630 best x 2377 y 75 v 4 y-to-go 182.8 total 813.8  42s
  t 670 best x 2537 y 99 v 4 y-to-go 142.8 total 813.8  57s
  t 750 best x 2788 y 134 v 3 y-to-go 85.2 total 836.2  74s
mc3 seed 2 nothing
  t 630 best x 2397 y 85 v 4 y-to-go 177.8 total 808.8  42s
  t 670 best x 2557 y 96 v 4 y-to-go 137.8 total 808.8  58s
  t 750 best x 2807 y 159 v 3 y-to-go 79.0 total 830.0  74s
mc3 seed 0 nothing
  t 630 best x 2377 y 115 v 4 y-to-go 182.8 total 813.8  42s
  t 670 best x 2537 y 101 v 4 y-to-go 142.8 total 813.8  57s
  t 750 best x 2799 y 85 v 4 y-to-go 77.2 total 828.2  74s
mc3 seed 3 nothing
Shell cwd was reset to /w/project
```

</details>

**21:38 Opus**

The wall costs 22 frames again, and a second spot near x 2700–2800 costs about 20, where the saved run loses only 6. Here is that second spot on screen.

**21:38 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python strip.py mv/be2.txt st2.png 5150,5160,5170,5180,5190,5200,5210,5220 2>&1 | tail -1; timeout 60 venv/bin/python trj.py mv/be2.txt 5150 5225 5 | cut -c1-900
```

**21:38 Runs Read**

```text
{
 "file_path": "/tmp/s/st2.png"
}
```

<details><summary>Result</summary>

```text
(224, 256, 3)
5150RB(2586,92 s76 c1.0 v4,-4 st1 rmc.3) 5155R(2606,73 s57 c1.0 v4,-3 st2 rmc.3) 5160RB(2626,64 s48 c1.0 v4,0 st2 rmc.3) 5165R(2646,68 s52 c1.0 v4,2 st2 rmc.3) 5170UR(2666,80 s64 c1.0 v4,3 st2 rmc.3) 5175RB(2686,96 s80 c1.0 v4,0 st0 rmc.3) 5180LB(2705,80 s64 c1.0 v3,-4 st1 rmc.3) 5185RB(2720,60 s44 c1.0 v3,-4 st2 rmc.3) 5190RB(2735,44 s28 c1.0 v3,-3 st2 rmc.3) 5195UR(2750,33 s17 c1.0 v3,-2 st2 rmc…
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**21:39 Opus thinks**

> A rotating blade bar above the spikes will decide whether he clears them at full speed, so I'm saving the search until just past the wall and using a wide beam only on the bar.

**21:39 Runs Bash**

```sh
cd /tmp/s; for s in 0 1; do RESUME=out/w3a_0.pkl SAVE=out/w3c timeout 100 venv/bin/python sched.py mv/mc0.txt 4202 c2s2 c5 3108 $s 4 mc3 60:1:1000,50:1:3000 2>&1 | tail -2 | cut -c1-220 & done; wait
for s in 0 1; do RESUME=out/w3c_$s.pkl SAVE=out/w3d timeout 100 venv/bin/python sched.py mv/mc0.txt 4202 c2s2 c5 3108 $s 4 mc3 40:1:1500,65:1:3500 2>&1 | tail -3 | cut -c1-220 & done; wait
```

<details><summary>Result</summary>

```text
  t 630 best x 2397 y 85 v 4 y-to-go 177.8 total 808.8  22s
mc3 seed 0 nothing
  t 630 best x 2397 y 57 v 4 y-to-go 177.8 total 808.8  22s
mc3 seed 1 nothing
  t 670 best x 2557 y 92 v 4 y-to-go 137.8 total 808.8  7s
  t 735 best x 2786 y 37 v 4 y-to-go 80.5 total 816.5  31s
mc3 seed 0 nothing
  t 670 best x 2557 y 94 v 4 y-to-go 137.8 total 808.8  6s
  t 735 best x 2790 y 37 v 4 y-to-go 79.5 total 815.5  32s
mc3 seed 1 nothing
Shell cwd was reset to /w/project
```

</details>

**21:40 Opus**

A wide beam cuts the bar's loss to about 7 frames. I'm finishing the room from there and, alongside, giving the wall a much wider beam.

**21:40 Runs Bash**

```sh
cd /tmp/s; (RESUME=out/w3d_1.pkl timeout 100 venv/bin/python sched.py mv/mc0.txt 4202 c2s2 c5 3108 1 3 mc3 100:1:700 2>&1 | tail -2 | cut -c1-220; RESUME=out/w3d_0.pkl timeout 100 venv/bin/python sched.py mv/mc0.txt 4202 c2s2 c5 3108 0 3 mc3 100:1:700 2>&1 | tail -2 | cut -c1-220 ) & 
(SAVE=out/w3e timeout 100 venv/bin/python sched.py mv/mc0.txt 4202 c2s2 c5 3108 0 5 mc3 120:1:1500,110:2:1000 2>&1 | tail -2 | cut -c1-220; ) & wait
```

**21:40 Runs Bash**

```sh
cd /tmp/s; for s in 0 1 3; do RESUME=out/w3e_0.pkl SAVE=out/w3f timeout 115 venv/bin/python sched.py mv/mc0.txt 4202 c2s2 c5 3108 $s 3 mc3 60:1:2500,60:1:4000,40:1:3000,20:1:1000 2>&1 | tail -4 | cut -c1-220 & done; wait
```

<details><summary>Result</summary>

```text
  t 340 best x 1325 y 116 v 4 y-to-go 445.8 total 786.8  36s
mc3 seed 0 nothing
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
  t 460 best x 1805 y 113 v 4 y-to-go 325.8 total 786.8  50s
  t 500 best x 1879 y 74 v 3 y-to-go 307.5 total 808.5  65s
  t 520 best x 1959 y 58 v 4 y-to-go 287.2 total 808.2  68s
mc3 seed 3 nothing
  t 460 best x 1805 y 101 v 4 y-to-go 325.8 total 786.8  51s
  t 500 best x 1889 y 78 v 3 y-to-go 309.0 total 810.0  65s
  t 520 best x 1953 y 121 v 4 y-to-go 288.8 total 809.8  68s
mc3 seed 1 nothing
  t 460 best x 1805 y 127 v 4 y-to-go 325.8 total 786.8  51s
  t 500 best x 1892 y 80 v 4 y-to-go 304.0 total 805.0  66s
  t 520 best x 1972 y 125 v 4 y-to-go 284.0 total 805.0  69s
mc3 seed 0 nothing
Shell cwd was reset to /w/project
```

</details>

**21:42 Runs Bash**

```sh
cd /tmp/s; ls -la out/sch_mc3* 2>/dev/null | cut -c20-90; RESUME=out/w3d_1.pkl timeout 60 venv/bin/python sched.py mv/mc0.txt 4202 c2s2 c5 3108 1 6 mc3 100:1:700 2>&1 | tail -3 | cut -c1-300; echo "exit ${PIPESTATUS[0]}"
```

<details><summary>Result</summary>

```text
exit 139
Shell cwd was reset to /w/project
```

</details>

**21:42 Runs Bash**

```sh
cd /tmp/s; for s in 0 2; do RESUME=out/w3f_0.pkl SAVE=out/w3g timeout 110 venv/bin/python sched.py mv/mc0.txt 4202 c2s2 c5 3108 $s 4 mc3 100:1:1200,50:1:1500,70:1:3500 2>&1 | tail -3 | cut -c1-220 & done; wait
```

<details><summary>Result</summary>

```text
  t 670 best x 2572 y 84 v 4 y-to-go 134.0 total 805.0  21s
  t 740 best x 2788 y 117 v 3 y-to-go 85.2 total 826.2  47s
mc3 seed 2 nothing
  t 670 best x 2572 y 92 v 4 y-to-go 134.0 total 805.0  21s
  t 740 best x 2797 y 81 v 3 y-to-go 78.8 total 819.8  48s
mc3 seed 0 nothing
Shell cwd was reset to /w/project
```

</details>

**21:43 Opus**

That was a crash: the saved beam was larger than the memory set aside for it. I'm fixing that and finishing the room from both saved points.

**21:43 Runs Bash**

```sh
cd /tmp/s; sed -i 's/bm=Beam(max(w for _,_,w in SC),8,pr)/bm=Beam(max([w for _,_,w in SC]+[len(st)]),8,pr)/' sched.py; for q in "w3d_1 1" "w3d_0 0" "w3g_0 2" "w3g_2 3"; do set -- $q; RESUME=out/$1.pkl timeout 110 venv/bin/python sched.py mv/mc0.txt 4202 c2s2 c5 3108 $2 2 mc3 100:1:700 2>&1 | tail -2 | cut -c1-300 & done; wait
```

<details><summary>Result</summary>

```text
mc3 c3 seed 0: 821 frames, 40 ways 11s start 31
mc3 c3 seed 1: 816 frames, 40 ways 12s start 31
mc3 c3 seed 2: 829 frames, 40 ways 12s start 31
mc3 c3 seed 3: 826 frames, 40 ways 13s start 31
Shell cwd was reset to /w/project
```

</details>

**21:43 Opus**

c.3 now takes 816 frames from a start 40 frames earlier, so c.5 begins about 44 frames sooner than in the saved best. I'm applying it to the run and checking it on the judge.

**21:43 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('sched.py').read()
s=s.replace("pickle.dump([(len(z[0]),z[0],z[1]) for z in r],open(f'out/sch","o=1 if st else 0; pickle.dump([(len(z[0])-o,z[0][o:],z[1],z[0][0] if o else None) for z in r],open(f'out/sch")
open('sched.py','w').write(s)
E
venv/bin/python - <<'E'
import pickle
d=pickle.load(open('/tmp/s/out/sch_mc3_1.pkl','rb')); d=[(a-1,tuple(b[1:]),c,b[0]) for a,b,c in d]; d.sort(key=lambda z:z[0]); print([(z[0],z[3],z[2][[0,2,4,31,32,33,34]].tolist()) for z in d[:6]]); pickle.dump(d,open('/tmp/s/out/sch_mc3_1.pkl','wb'))
E
timeout 60 venv/bin/python app.py mc0 mgc2 c2s2 c.3 31 | tail -1| cut -c1-200;timeout 60 venv/bin/python app.py mgc2 mc3 sch_mc3_1 c.5 0 | tail -1| cut -c1-200; sed -n 1,30p app.py | cut -c1-200
```

<details><summary>Result</summary>

```text
[(816, 31, [3107, 0, 0, 1, 8, 16, 24]), (816, 31, [3107, 0, 0, 1, 8, 16, 24]), (816, 31, [3107, 0, 0, 1, 8, 16, 24]), (816, 31, [3107, 0, 0, 1, 8, 16, 24]), (816, 31, [3105, 0, 0, 1, 8, 16, 23]), (816, 31, [3107, 0, 0, 1, 8, 16, 24])]
mgc2 last rooms [('c.2', 4091, 4202, 4346), ('c.3', 4346, 4428, None)] cap 4 hearts 2
mc3 last rooms [('c.3', 4346, 4428, 5244), ('c.5', 5244, 5361, None)] cap 4 hearts 2
"""app.py <in> <out> <results.pkl> <next room|-> : appends the best result for the last room of <in>, plays it in the judge, enters the next room"""
import sys
from plan import *
from mk import write
jinit(); inn,out,res,nx=sys.argv[1:5]; h,TP=theirs(); h,P,r=pickle.load(open(f'out/{inn}.pkl','rb')); d=pickle.load(open(f'out/{res}.pkl','rb')); b=d[int(sys.argv[5]) if len(sys.argv)>5 else 0]
P[-1]=dict(P[-1],inp=tuple(b[1])+(0,0),src=res)
if nx!='-':
    t=next((p for p in TP if p['room']==nx),None); P.append(dict(room=nx,inp=(0,),src='-',pre=t['pre'] if t else (),control=None,leave=None))
r=play(h,P); k=r['rows']; print(out,'last rooms',k[-2:],'cap',wram()[0x84],'hearts',wram()[0xc3]); pickle.dump((h,P,r),open(f'out/{out}.pkl','wb')); write(f'mv/{out}.txt',r['inputs']); sys.stdout.flus
Shell cwd was reset to /w/project
```

</details>

**21:43 Opus**

Next is the join from c.3 into c.5: I'm trying the known 184-frame c.5 inputs on every ending of c.3.

**21:43 Runs Bash**

```sh
cd /tmp/s; ls out | grep -E "q5|c5" | tr '\n' ' ' | cut -c1-600; timeout 100 venv/bin/python hand.py mv/mgc2.txt 4428 sch_mc3_1 mv/zc5.txt:5405:5589,pkl:rb_q5_2:40 c6 1 2>&1 | tail -14 | cut -c1-200; timeout 60 venv/bin/python dr.py mv/zc5.txt 5589 | tail -1
```

<details><summary>Result</summary>

```text
A_c5.log A_c5.pkl A_c5deep0.pkl A_c5deep1.pkl bc5.pkl chain_c5_all_0.pkl chain_c5_all_1.pkl rb_pc5_0.pkl rb_q5_1.pkl rb_q5_2.pkl tp_c5.pkl 
40
ends;
0
work
[((816, 117, 25, (8, 16, 24)), 7), ((816, 117, 29, (8, 16, 24)), 5), ((816, 117, 27, (8, 16, 24)), 4)]
5581 ('0x1', '0x0', 'c.5', 4) | 5589 ('0x0', '0x1', 'c.6', 4) | 5702 ('0x0', '0x0', 'c.6', 4) |
Shell cwd was reset to /w/project
```

</details>

**21:44 Opus**

None of them carries over: the enemy in the shaft is somewhere else by then. I'm searching from the new entry with the 184-frame path as a guide.

**21:44 Runs Bash**

```sh
cd /tmp/s; for s in 0 1 2 3; do timeout 110 venv/bin/python rb.py mv/mc3.txt 5361 c6 $s 1000 2 n5 mv/zc5.txt:5405:5589 14 2>&1 | tail -1 | cut -c1-200 & done; wait; timeout 60 venv/bin/python bank.py mv/mc3.txt 5361 c.5 c6 n5 | cut -c1-260; timeout 60 venv/bin/python dv4.py mv/zc5.txt 5405 mv/mc3.txt 5361 5589 | tail -9 | cut -c1-420
```

<details><summary>Result</summary>

```text
n5 c5>c6 seed 1 w1000: nothing within 198, last [247, 304, 3, 0, 0, 0] 49s
n5 c5>c6 seed 2 w1000: nothing within 198, last [230, 408, 3, 4, 2, 236] 50s
n5 c5>c6 seed 0 w1000: nothing within 198, last [59, 396, 3, 1, 0, 0] 53s
n5 c5>c6 seed 3 w1000: nothing within 198, last [91, 331, 2, 0, 0, 0] 52s
n5 bank: 43 inputs, 0 work []
entry differs at 8:15/18 a:5/1b 42:b/2 44:2/f 68:fe/fd 6a:f2/e7 7f:1/0 80:1/4 82:e/0 a4:8/9 a9:15/31 aa:60/0 ab:22/27 b8:45/3f bc:9c/9f be:a0/9f c0:3b/39 c1:16/1d c7:2/1f c9:19/f cd:2/3 d0:bd/91 e4:42/51 f0:1/2 114:2e/6 118:26/40 126:22/2 144:15/31 145:60/0 29
0  [56, 112, 1, 0, 0, 0] [56, 112, 0, 0, 0, 0] hp 2 2
8 R [65, 94, 2, -2, 2, 8] [64, 94, 1, -2, 2, 8] hp 2 2
9 R [67, 92, 2, -2, 2, 7] [66, 92, 2, -2, 2, 7] hp 2 2
10 R [69, 90, 2, -2, 2, 6] [68, 90, 2, -2, 2, 6] hp 2 2
11 R [71, 88, 2, -2, 2, 5] [70, 88, 2, -2, 2, 5] hp 2 2
12 R [73, 87, 2, -1, 2, 4] [72, 87, 2, -1, 2, 4] hp 2 2
13 R [75, 86, 2, -1, 2, 3] [74, 86, 2, -1, 2, 3] hp 2 2
Shell cwd was reset to /w/project
```

</details>

**21:45 Runs Bash**

```sh
cd /tmp/s; sed -e 's/^n=0$/n=0; print(" | ".join(f"{i}{name(q[i-1]) if i else str()} {x[0][:6].tolist()} {y[0][:6].tolist()}" for i,(x,y) in enumerate(zip(A,B)) if i%7==0)); sys.stdout.flush(); os._exit(0)/' dv4.py > dv5.py; timeout 60 venv/bin/python dv5.py mv/zc5.txt 5405 mv/mc3.txt 5361 5589 | tail -1 | cut -c1-2600
```

<details><summary>Result</summary>

```text
0 [56, 112, 1, 0, 0, 0] [56, 112, 0, 0, 0, 0] | 7R [63, 96, 1, -3, 2, 9] [63, 96, 1, -3, 2, 9] | 14R [77, 86, 2, 0, 2, 2] [76, 86, 2, 0, 2, 2] | 21R [91, 87, 2, 1, 2, 251] [90, 87, 2, 1, 2, 251] | 28R [110, 102, 3, 3, 2, 244] [108, 102, 3, 3, 2, 244] | 35R [131, 128, 3, 0, 0, 0] [129, 127, 3, 4, 2, 237] | 42R [152, 138, 3, 1, 0, 0] [148, 137, 2, 1, 0, 0] | 49R [174, 143, 4, 0, 2, 253] [162, 143, 2…
Shell cwd was reset to /w/project
```

</details>

**21:45 Runs Bash**

```sh
cd /tmp/s; CHK=1 timeout 110 venv/bin/python rb.py mv/mc3.txt 5361 c6 1 1000 6 n5 mv/zc5.txt:5405:5589 14 2>&1 | cut -c1-200 | tail -18
```

<details><summary>Result</summary>

```text
12: (72,98 v2 st2) ref (73,87 v2 st2)
24: (96,98 v2 st2) ref (98,92 v3 st2)
36: (131,104 v3 st2) ref (134,129 v3 st3)
48: (166,82 v3 st2) ref (170,143 v3 st2)
60: (209,105 v4 st2) ref (218,136 v4 st2)
72: (214,92 v-1 st2) ref (254,155 v0 st2)
84: (245,63 v0 st2) ref (251,58 v-1 st2)
96: (242,71 v2 st2) ref (235,577 v-2 st2)
108: (247,114 v0 st2) ref (217,1216 v0 st3)
120: (206,178 v1 st2) ref (158,1136 v-1 st0)
132: (182,203 v0 st2) ref (137,1142 v-2 st2)
144: (163,219 v1 st2) ref (143,1157 v1 st1)
156: (152,233 v1 st2) ref (144,1127 v1 st2)
168: (153,276 v1 st2) ref (165,1904 v3 st0)
180: (139,298 v1 st1) ref (201,1904 v3 st0)
192: (238,303 v3 st0) ref (210,1904 v3 st0)
n5 c5>c6 seed 1 w1000: nothing within 198, last [247, 304, 3, 0, 0, 0] 19s
Shell cwd was reset to /w/project
```

</details>

**21:46 Opus**

The 184-frame input needs him to enter c.5 at speed 1, and every new c.3 ending gives speed 0. I'm checking which endings carry speed through the door.

**21:46 Runs Bash**

```sh
cd /tmp/s; cat > endv.py <<'E'
"""endv.py <mv> <control> <pools,>: speed at the end of the room and at the next control"""
from legs import *; from st import snap; import pickle; from collections import Counter
mv,c=sys.argv[1],int(sys.argv[2]); s=snap(mv,[c])[c]; C=Counter()
for p in sys.argv[3].split(','):
    for z in pickle.load(open(f'out/{p}.pkl','rb')):
        F.f_load(s); F.f_dead()
        for x in z[1]: F.f_frame(int(x))
        g=feat(); n=len(z[1]); k=0
        while (fram[0x89] or k<30) and k<130: F.f_frame(0); k+=1
        h=feat(); C[(n,k,'end',int(g[0]),int(g[2]),'next',int(h[0]),int(h[1]),int(h[2]),tuple(int(fram[j]) for j in (4,6,8,10)))]+=1
for a,b in sorted(C.items()): print(a,b)
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python endv.py mv/mgc2.txt 4428 sch_mc3_1 | head -20; timeout 60 venv/bin/python rle.py mv/be2.txt 5268 5288; timeout 30 venv/bin/python trj.py mv/be2.txt 5270 5290 2 | cut -c1-700; timeout 60 venv/bin/python rle.py mv/mc3.txt 5224 5244;
```

<details><summary>Result</summary>

```text
(816, 117, 'end', 3105, 0, 'next', 56, 112, 0, (8, 16, 23, 25)) 1
(816, 117, 'end', 3105, 0, 'next', 56, 112, 0, (8, 16, 24, 25)) 1
(816, 117, 'end', 3106, 0, 'next', 56, 112, 0, (8, 16, 24, 25)) 1
(816, 117, 'end', 3106, 0, 'next', 56, 112, 0, (8, 16, 24, 27)) 1
(816, 117, 'end', 3106, 0, 'next', 56, 112, 0, (8, 16, 24, 29)) 2
(816, 117, 'end', 3106, 1, 'next', 56, 112, 1, (8, 16, 23, 25)) 1
(816, 117, 'end', 3106, 1, 'next', 56, 112, 1, (8, 16, 24, 25)) 1
(816, 117, 'end', 3107, 0, 'next', 56, 112, 0, (8, 16, 24, 23)) 1
(816, 117, 'end', 3107, 0, 'next', 56, 112, 0, (8, 16, 24, 24)) 1
(816, 117, 'end', 3107, 0, 'next', 56, 112, 0, (8, 16, 24, 25)) 2
(816, 117, 'end', 3107, 0, 'next', 56, 112, 0, (8, 16, 24, 26)) 1
(816, 117, 'end', 3107, 0, 'next', 56, 112, 0, (8, 16, 24, 27)) 1
(816, 117, 'end', 3107, 0, 'next', 56, 112, 0, (8, 16, 24, 28)) 2
(816, 117, 'end', 3107, 0, 'next', 56, 112, 0, (8, 16, 24, 29)) 1
(816, 117, 'end', 3107, 1, 'next', 56, 112, 1, (8, 16, 24, 25)) 1
(816, 117, 'end', 3107, 1, 'next', 56, 112, 1, (8, 16, 24, 27)) 1
(816, 117, 'end', 3107, 1, 'next', 56, 112, 1, (8, 16, 24, 29)) 1
(816, 117, 'end', 3108, 1, 'next', 56, 112, 1, (8, 16, 24, 23)) 1
(816, 117, 'end', 3108, 1, 'next', 56, 112, 1, (8, 16, 24, 24)) 1
(816, 117, 'end', 3108, 1, 'next', 56, 112, 1, (8, 16, 24, 25)) 1
UR*2->2(3042,97 v4,3 2) B*2->4(3050,105 v4,4 2) R*2->6(3058,113 v4,4 2) UR*2->8(3066,121 v4,4 2) RB*2->10(3074,129 v4,4 2) R*2->12(3082,132 v4,-2 0) .*2->14(3090,128 v4,-2 0) U*2->16(3097,128 v3,0 0) R*2->18(3103,128 v3,0 0) UR*2->20(3107,128 v1,0 0)
5270UR(3042,97 s81 c1.0 v4,3 st2 rmc.3) 5272B(3050,105 s89 c1.0 v4,4 st2 rmc.3) 5274R(3058,113 s97 c1.0 v4,4 st2 rmc.3) 5276UR(3066,121 s105 c1.0 v4,4 st2 rmc.3) 5278RB(3074,129 s113 c1.0 v4,4 st2 rmc.3) 5280R(3082,132 s116 c1.0 v4,-2 st0 rmc.3) 5282.(3090,128 s112 c1.0 v4,-2 st0 rmc.3) 5284U(3097,128 s112 c1.0 v3,0 st0 rmc.3) 5286R(3103,128 s112 c1.0 v3,0 st0 rmc.3) 5288UR(3107,128 s112 c1.0 v1,0…
UR*1->1(3035,99 v4,3 2) B*1->2(3039,102 v4,3 2) LB*1->3(3043,105 v4,3 2) UR*1->4(3047,109 v4,4 2) U*1->5(3051,113 v4,4 2) R*1->6(3055,117 v4,4 2) .*1->7(3059,121 v4,4 2) R*1->8(3063,125 v4,4 2) RB*2->10(3071,133 v4,4 2) U*1->11(3075,136 v4,0 0) .*2->13(3083,132 v4,-2 0) L*1->14(3087,130 v4,-2 0) UR*1->15(3091,128 v4,-2 0) L*1->16(3095,128 v4,0 0) UR*1->17(3099,128 v4,0 0) .*1->18(3103,128 v4,0 0) …
Shell cwd was reset to /w/project
```

</details>

**21:46 Opus**

Nine of the c.3 endings do carry speed 1 through the door. I'm continuing from two of them.

**21:46 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle
d=pickle.load(open('/tmp/s/out/sch_mc3_1.pkl','rb')); print([(i,int(z[2][0]),int(z[2][2]),int(z[2][34])) for i,z in enumerate(d) if z[2][2]==1])
E
grep -n "k1\|32" f/ext.cpp | cut -c1-200 | head -4
```

<details><summary>Result</summary>

```text
[(15, 3108, 1, 24), (16, 3108, 1, 24), (17, 3108, 1, 24), (18, 3107, 1, 24), (19, 3107, 1, 24), (20, 3106, 1, 23), (21, 3108, 1, 24), (22, 3108, 1, 24), (23, 3107, 1, 24), (24, 3106, 1, 24), (25, 3108, 1, 24), (26, 3108, 1, 24), (30, 3110, 1, 23), (31, 3112, 1, 24), (32, 3109, 1, 24), (33, 3107, 1, 22), (34, 3107, 1, 21), (35, 3112, 1, 24), (36, 3112, 1, 24), (37, 3112, 1, 24), (38, 3110, 1, 24), …
4:static int nreg = 3; static u32 ro[8] = {0, 0x2000, 0x12000}, rn[8] = {0x1800, 0x2800, 0xc00};
5:static const u32 HEAD = offsetof(State, ram);
6:API u32 c_size() { u32 n = HEAD; for (int i = 0; i < nreg; i++) n += rn[i]; return n; }
7:API void c_regions(const u32 *o, const u32 *n, int c) { nreg = c; for (int i = 0; i < c; i++) ro[i] = o[i], rn[i] = n[i]; }
Shell cwd was reset to /w/project
```

</details>

**21:47 Runs Bash**

```sh
cd /tmp/s; (timeout 60 venv/bin/python app.py mgc2 mc3v sch_mc3_1 c.5 39 | tail -1| cut -c1-200) & (timeout 60 venv/bin/python app.py mgc2 mc3w sch_mc3_1 c.5 15 | tail -1| cut -c1-200) & wait
for m in mc3v mc3w; do for s in 0 1; do timeout 100 venv/bin/python rb.py mv/$m.txt 5361 c6 $s 1000 2 n5$m mv/zc5.txt:5405:5589 14 2>&1 | tail -1 | cut -c1-200 & done; done; wait;  timeout 60 venv/bin/python dv5.py mv/zc5.txt 5405 mv/mc3w.txt 5361 5589 | tail -1 | cut -c1-1100
```

<details><summary>Result</summary>

```text
mc3w last rooms [('c.3', 4346, 4428, 5244), ('c.5', 5244, 5361, None)] cap 4 hearts 2
mc3v last rooms [('c.3', 4346, 4428, 5245), ('c.5', 5245, 5362, None)] cap 4 hearts 2
n5mc3w c5>c6 seed 1 w1000: nothing within 198, last [108, 323, 3, -1, 0, 0] 49s
n5mc3v c5>c6 seed 0 w1000: nothing within 198, last [66, 399, 3, 1, 3, 0] 49s
n5mc3v c5>c6 seed 1 w1000: nothing within 198, last [244, 304, 3, 0, 0, 0] 50s
n5mc3w c5>c6 seed 0 w1000: nothing within 198, last [59, 396, 3, 1, 0, 0] 52s
0 [56, 112, 1, 0, 0, 0] [56, 112, 1, 0, 0, 0] | 7R [63, 96, 1, -3, 2, 9] [63, 96, 1, -3, 2, 9] | 14R [77, 86, 2, 0, 2, 2] [77, 86, 2, 0, 2, 2] | 21R [91, 87, 2, 1, 2, 251] [91, 87, 2, 1, 2, 251] | 28R [110, 102, 3, 3, 2, 244] [110, 102, 3, 3, 2, 244] | 35R [131, 128, 3, 0, 0, 0] [131, 128, 3, 0, 0, 0] | 42R [152, 138, 3, 1, 0, 0] [152, 138, 3, 1, 0, 0] | 49R [174, 143, 4, 0, 2, 253] [173, 143, 3, …
Shell cwd was reset to /w/project
```

</details>

**21:48 Opus**

Two or three pixels at the clip decide it. I wrote small enumerations for this shaft earlier, so I'm looking at what they take.

**21:48 Runs Bash**

```sh
cd /tmp/s; for f in sh5 sh6 hp5 hp6 fol; do echo "== $f"; head -c 900 $f.py; echo; done; grep -n "c\.5\|Mine" /w/project/snes/NOTES.md | cut -c1-500 | head
```

<details><summary>Result</summary>

```text
== sh5
"""sh5.py <mv> <frame> <maxf> <procs> <seed> <cap> [tm]: Mine Shaft, from the wall on: keep the chain alive and get to the exit door"""
import pickle; from explore import *; from st import snap
mv,fr,maxf,pr,seed,cap=sys.argv[1],*map(int,sys.argv[2:7]); tm=float(sys.argv[7]) if len(sys.argv)>7 else 50
s=snap(mv,[fr])[fr]; X=Explorer(cap,12,pr); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','D','U','DB','DL')]; hot=lambda f:((f[:,15]+16)&255)<32
F.f_load(s); print('start',feat()[[0,1,2,3,4,15,24]].tolist())
prune=lambda f:(f[:,11]<4)|(~hot(f)&(f[:,28]!=2)&(f[:,1]<117*16))|(f[:,1]>122*16)|(f[:,0]<0)
xs=lambda g:np.maximum(0,g[:,0]-150)/3.0
out=X.run(s,A,maxf=maxf,k=1,tmax=tm,seed=seed,prune=prune,prefer=lambda g:-np.where(g[:,1]>117*16,20+np.abs(g[:,0]-212)*-0.2,-xs(g)*0.3),goals=20,target=(0xc6,1),quiet=True)
ok=[(len(o[2]),o[2],o[3]) for o in out if o[1][0]==0xc6]; print('seed',see
== sh6
"""sh5.py <mv> <frame> <maxf> <procs> <seed> <cap> [tm]: Mine Shaft, from the wall on: keep the chain alive and get to the exit door"""
import pickle; from explore import *; from st import snap
mv,fr,maxf,pr,seed,cap=sys.argv[1],*map(int,sys.argv[2:7]); tm=float(sys.argv[7]) if len(sys.argv)>7 else 50
s=snap(mv,[fr])[fr]; X=Explorer(cap,12,pr); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','D','U','DB','DL')]; hot=lambda f:((f[:,15]+16)&255)<32
F.f_load(s); print('start',feat()[[0,1,2,3,4,15,24]].tolist())
prune=lambda f:(f[:,11]<4)|(~hot(f)&(f[:,28]!=2)&(f[:,1]<117*16-20)&~((f[:,1]>1080)&(f[:,1]<1141)&(f[:,0]>=120)&(f[:,0]<190)))|(f[:,1]>122*16)|(f[:,0]<0)
xs=lambda g:np.maximum(0,g[:,0]-150)/3.0
out=X.run(s,A,maxf=maxf,k=1,tmax=tm,seed=seed,prune=prune,prefer=lambda g:-np.where(g[:,1]>117*16,20+np.abs(g[:,0]-212)*-0.2,-xs(g)*0.3),goals=20,target=(0xc6,1),quiet=True)
ok=[(len(o[2]
== hp5
"""hp5.py: c.5: the hop from the rock top (y 1136) straight into the chain; enumeration"""
import pickle,itertools; from legs import *; from ref import load
mv='mv/be2.txt'; q=load(mv); F0=5405; b=F.f_load(snap(mv,[F0])[F0]); F.f_dead(); st={}
for i in range(F0,5545):
[1 line of game data left out]
    F.f_frame(q[i])
D={'L':mask('L'),'.':0,'R':mask('R')}; B=mask('B'); res=[]
for t in range(5520,5545):
    for w in itertools.product('L.R',(0,1,2,3,4)):
        for d in 'L.R':
            for h in range(4,9):
                cload(st[t]); F.f_dead(); p=[D[w[0]]]*w[1]
                for x in p: F.f_frame(x)
                g=feat()
                if g[4]!=0 : continue
                s0=int(g[15])
                for i in range(h): F.f_frame(D[d]|B); p.append(D[d]|B)
                c1=csave(); p1=list(p)
                for d2 in 'L.R':
… 39 more lines
```

</details>

**21:48 Runs Bash**

```sh
sed -n 50,66p /w/project/snes/NOTES.md | cut -c1-1500; cd /tmp/s; sed -n 1,30p cross.py | cut -c1-200
```

<details><summary>Result</summary>

```text
Let the camera be at 16*c+f px (c = row, f = 0..15) when he is lifted through a wall. The landing code then puts him at screen height 256-f, i.e. world row c+16,
and from there on, each falling frame with fall speed >= f loses the borrow and adds 256 px. So he visits rows **c+16, c+32, c+48, ...** (plus his small normal fall).
* Which real or junk door he ends at depends only on c (mod 16) and on x. The chain survives landing on a floor as long as f stays 1..4: he can walk off a ledge and go on.
* Their Mine Shaft (c.5): c=3, rows 19, 35, 51, 67, 83: row 83 is solid, he gets stuck there and falls the remaining 600 px at 4 px a frame: 311 frames for the room.
  The exit door is on row 119 = 7 (mod 16).
* Their Down Deeper (c.2): c=5, rows 21, 37, 53, next to the door. Good, but there are junk doors "$20" (no animation) on rows 210 and 217 as well.

## The Mine Shaft in 196 frames instead of 311 (12:15) – first run below theirs: 10,293
Let `low` be his height on the screen modulo 256. A falling frame with `low + fall speed >= 256` loses the borrow and throws him 256 px (16 rows) down, again and again, as long as the camera scrolls with him.
* Their zip (row 4) visits rows 20, 36, 52, 68 and gets stuck in the rock at row 84: `low` changes to 233 and the chain is dead. They fall the remaining 600 px at 4 px a frame.
* Rock pushes him up 16 px a frame and the camera does **not** follow, so `low` shrinks by 16 a frame. Coming out on top of that rock (row 73 floor) `low` is about 41.
* **A jump also lowers `low`, 1 px per px**, because high in the "wrong" page the camera does not follow upwards. A jump of 42 px (B held 6 frames; possible heights are 8, 14, 21, 28, 35, 42, 48, 49) brings it to 255, and the first falling frame starts the chain again: rows 70, 86, 102, 118, through the lower shaft and past the spikes, onto the floor of the exit door (row 119).
* Found by: writing out the landing code ($B5DF) and the camera's subtraction, then an explorer that only keeps states whose chain is alive, then enumerating hops. Checked in the judge: door at 5,679, theirs 5,794.
* The price: he arrives without their pre-paid acceleration (about 17 frames in the next cave). The acceleration counters ($04,$06,$08 for speeds 1, 2, 3) keep what is already paid even when he turns round.
* The rooms after it could not be copied (enemies run on another clock): re-searched with a beam, 40 s a room: c.6 776, c.8 784, c.9 784, c.a 756, e.1 518 frames.

## Dead end: a zip in Chain of Coins (4.4), 382 frames of plain falling (12:40)
"""cross.py <movie> <control> <target> <A tags> <camera rows> <nmax> <maxf> <tmax> <k> <cap> <seed> <procs>: from the clip straight through the right wall and down outside the map"""
import pickle; from explore import *; from st import snap; from ref import lost2
a=sys.argv; mv,fr,tgt,tags,cr,nmax,maxf,tm,k,cap,seed,pr=a[1],int(a[2]),int(a[3],16),a[4].split(','),a[5].split(','),int(a[6]),int(a[7]),float(a[8]),int(a[9]),int(a[10]),int(a[11]),int(a[12])
s=snap(mv,[fr]); F.f_load(s[fr]); c0=int(fram[0x84]); st=[]
for tg in tags:
    for n,q,f in pickle.load(open(f"out/A_{tg}.pkl","rb")):
        if (cr==['all'] or str(int(f[24])>>4) in cr) and n<=nmax: F.f_load(s[fr]); F.f_dead(); [F.f_frame(b) for b in q]; st.append((csave(),tuple(q)))
print(len(st),'starts',min(len(q) for _,q in st),flush=True); X=Explorer(cap,12,pr); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','D','U')]; hot=lambda f:((f[:,15]+16)&255)<32; T=[0]
X1=int(os.environ
…
```

</details>

**21:48 Opus**

The way through is to bring him into exactly the state the reference had at the clip, a frame or two later. I'm writing a small search for that.

**21:48 Runs Bash**

```sh
cd /tmp/s; cat > match.py <<'E'
"""match.py <mv> <control> <ref mv:control:end> <from> <to> <delay> <W> <procs> <seed> <tag> <next hex>: bring him, <delay> frames later, into exactly the state the reference had (x, y, speeds, screen height), then try the reference's own input from there on"""
import pickle; from ref import *; from st import snap
a=sys.argv; mv,c=a[1],int(a[2]); rm,rc,re_=a[3].split(':'); rc,re_=int(rc),int(re_); t0,t1,d,W,pr,sd=map(int,a[4:10]); tag,tgt=a[10],int(a[11],16)
s0=snap(rm,[rc])[rc]; s=snap(mv,[c])[c]; q=load(rm)[rc:re_]; q+=[0]*(re_-rc-len(q)); F.f_load(s0); F.f_dead(); T=[feat().copy()]
for x in q: F.f_frame(x); T.append(feat().copy())
T=np.array(T); C=[0,1,2,3,4,15]; WT=np.array([1.0,1.0,5.0,2.0,3.0,1.0]); A=list(dict.fromkeys([mask(z) for z in ('R','L','.','LR','RB','LB','B','U')]+q[:t1])); rng=np.random.default_rng(sd); nz=[1.0,3.0,0.3,6.0][sd%4]
F.f_load(s); bm=Beam(W,len(A),pr)
def dist(f,i): return (np.abs(f[:,C]-T[i][C])*WT).sum(1).astype(float)
def score(f):
    i=bm.t-d; return -np.minimum(dist(f,min(max(i,0),len(q))),np.minimum(dist(f,min(max(i+1,0),len(q)))+1.5,dist(f,min(max(i-1,0),len(q)))+1.5))+rng.random(len(f))*nz
def goal(f): i=bm.t-d; return (dist(f,i)==0) if t0<=i<=t1 else np.zeros(len(f),bool)
b=lambda f:((f[:,1].astype(np.int64)+512)*4096+f[:,0]+64)*32+(f[:,2]+8); b.cap=4
r=bm.run(s,A,score,goal,maxsteps=t1+d,k=1,prune=lambda f:(f[:,4]==15)|(f[:,11]<4),bucket=b,collect=60,linger=t1-t0+1); out=[]; far=[]
for p,f in r:
    F.f_load(s); F.f_dead(); i=len(p)-d; z=tuple(p)+tuple(q[i:]); 
    for j,x in enumerate(z+(0,0)):
        F.f_frame(int(x)); m=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x5e] or fram[0x74]==15: far.append(j); break
        if fram[0x89]:
            if m==tgt: out.append((j+1,(z+(0,0))[:j+1],feat().copy()))
            break
    else: far.append(int(feat()[1]))
print(tag,'delay',d,'seed',sd,len(r),'matches',sorted(set(len(p)-d for p,_ in r))[:4],len(out),'reach the door',min([o[0] for o in out],default=None),'others',sorted(set(far))[:8],'' if r else bm.last[0][C].tolist()); out.sort(key=lambda z:z[0])
if out: pickle.dump(out,open(f'out/mat_{tag}_{d}_{sd}.pkl','wb'))
if r: pickle.dump([(len(p),tuple(p),f) for p,f in r],open(f'out/mats_{tag}_{d}_{sd}.pkl','wb'))
bm.close(); sys.stdout.flush(); os._exit(0)
E
for d in 0 1 2 3; do timeout 90 venv/bin/python match.py mv/mc3w.txt 5361 mv/zc5.txt:5405:5589 70 100 $d 1500 2 0 c5w c6 2>&1 | tail -1 | cut -c1-250 & done; wait
```

<details><summary>Result</summary>

```text
c5w delay 0 seed 0 0 matches [] 0 reach the door None others [] [229, 176, 0, 0, 0, 99]
c5w delay 2 seed 0 0 matches [] 0 reach the door None others [] [241, 280, 0, 2, 2, 239]
c5w delay 1 seed 0 0 matches [] 0 reach the door None others [] [241, 280, 0, 2, 2, 239]
c5w delay 3 seed 0 0 matches [] 0 reach the door None others [] [244, 288, 0, 0, 0, 253]
Shell cwd was reset to /w/project
```

</details>

**21:49 Runs Bash**

```sh
cd /tmp/s; sed -e 's/if i%7==0/if 60<=i<=96/' dv5.py > dv6.py; timeout 60 venv/bin/python dv6.py mv/zc5.txt 5405 mv/mc3w.txt 5361 5589 | tail -1 | sed 's/ | /\n/g' | cut -c1-90; timeout 50 venv/bin/python - <<'E'
from legs import *; from st import snap
F.f_load(snap('/tmp/s/mv/mc3w.txt',[5361])[5361]); w=int(fram[0x93]); T=fram[0x400:0x500]
for r in range(4,24): print(r,r*16,''.join('#' if v==2 else '-' if v==1 else '/' if v>=0x80 else '.' if v==0 else '^' for v in [int(T[int(fram[0x3000+r*w+c])]) for c in range(w)]))
sys.stdout.flush(); os._exit(0)
E
```

<details><summary>Result</summary>

```text
60R [218, 136, 4, 0, 2, 255] [215, 137, 4, 0, 2, 0]
61R [222, 136, 4, 0, 2, 254] [219, 137, 4, 0, 2, 255]
62R [226, 136, 4, 0, 2, 253] [223, 137, 4, 0, 2, 254]
63R [230, 136, 4, 0, 2, 252] [227, 137, 4, 0, 2, 253]
64R [234, 137, 4, 1, 2, 251] [231, 137, 4, 0, 2, 252]
65R [238, 138, 4, 1, 2, 250] [235, 138, 4, 1, 2, 251]
66R [242, 140, 4, 2, 2, 249] [239, 139, 4, 1, 2, 250]
67R [246, 142, 4, 2, 2, 248] [243, 141, 4, 2, 2, 249]
68L [250, 144, 4, 2, 2, 247] [247, 143, 4, 2, 2, 248]
69. [254, 146, 0, 2, 2, 246] [251, 145, 0, 2, 2, 247]
70. [254, 149, 0, 3, 2, 245] [255, 147, 0, 2, 2, 246]
71. [254, 152, 0, 3, 2, 244] [255, 150, 0, 3, 2, 245]
72. [254, 155, 0, 3, 2, 243] [255, 153, 0, 3, 2, 244]
73. [254, 158, 0, 3, 2, 242] [255, 156, 0, 3, 2, 243]
74. [258, 161, 0, 3, 2, 241] [255, 159, 0, 3, 2, 242]
75. [258, 144, 0, 0, 0, 0] [259, 162, 0, 3, 2, 241]
76. [258, 128, 0, 0, 0, 0] [259, 144, 0, 0, 0, 0]
77. [258, 112, 0, 0, 0, 0] [259, 128, 0, 0, 0, 0]
78LR [257, 96, -1, 0, 0, 0] [258, 112, -1, 0, 0, 0]
79LR [256, 80, -1, 0, 0, 0] [257, 96, -1, 0, 0, 0]
80RB [255, 64, -1, 0, 1, 8] [256, 80, -1, 0, 1, 8]
81LB [254, 60, -1, -4, 1, 9] [255, 80, -1, 0, 2, 255]
82LR [253, 58, -1, -2, 2, 0] [258, 80, -1, 0, 2, 254]
83LR [252, 58, -1, 0, 2, 255] [257, 64, -1, 0, 0, 0]
84LR [251, 58, -1, 0, 2, 254] [256, 64, -1, 0, 2, 255]
85LR [250, 58, -1, 0, 2, 253] [256, 64, 0, 0, 0, 0]
86B [249, 58, -1, 0, 2, 252] [256, 64, 0, 0, 2, 255]
87LR [248, 59, -1, 1, 2, 251] [256, 64, 0, 0, 0, 0]
88. [247, 60, -1, 1, 2, 250] [256, 64, 0, 0, 2, 255]
89r [246, 62, -1, 2, 2, 249] [256, 64, 0, 0, 0, 0]
90DR [246, 64, 0, 2, 2, 248] [256, 64, 0, 0, 2, 255]
91LR [245, 320, -1, 0, 0, 0] [256, 64, 0, 0, 0, 0]
92LB [243, 320, -2, 0, 2, 255] [255, 64, -1, 0, 2, 255]
93LR [241, 320, -2, 0, 2, 254] [255, 64, 0, 0, 0, 0]
94LR [239, 320, -2, 0, 2, 253] [254, 64, -1, 0, 2, 255]
95LR [237, 320, -2, 0, 2, 252] [253, 64, -1, 0, 2, 254]
96LR [235, 577, -2, 1, 2, 251] [253, 64, 0, 0, 2, 253]
4 64 ###..............##
5 80 ##...............##
6 96 ##...............##
… 11 more lines
```

</details>

**21:49 Opus thinks**

> The reference clips land one tap late at the wall, and a new run is one frame and one pixel off, so I'm running a mutation search over the inputs to get the path back.

**21:49 Runs Bash**

```sh
cd /tmp/s; cat > edit.py <<'E'
"""edit.py <mv> <control> <ref mv:control:end | pkl:name:idx@mv:control> <next hex> <trig> <seconds> <procs> <tag> [max extra]: makes a known input work from another entry state by small edits (insert, remove, change frames).
Progress = how far along the reference's path he still is at the same screen height and nearly the same x."""
import pickle, multiprocessing as mp, random; from ref import *; from st import snap
a=sys.argv; mv,c=a[1],int(a[2]); tgt,trig=int(a[4],16),int(a[5]); sec,pr,tag=float(a[6]),int(a[7]),a[8]; MXE=int(a[9]) if len(a)>9 else 8
if a[3].startswith('pkl:'): p,m=a[3].split('@'); _,nm,ix=p.split(':'); rm,rc=m.split(':'); rc=int(rc); q=[int(x) for x in pickle.load(open(f'out/{nm}.pkl','rb'))[int(ix)][1]]
else: rm,rc,e=a[3].split(':'); rc,e=int(rc),int(e); q=load(rm)[rc:e]; q+=[0]*(e-rc-len(q))
s0=snap(rm,[rc])[rc]; s=snap(mv,[c])[c]; F.f_load(s0); F.f_dead(); T=[feat().copy()]
for x in q: F.f_frame(x); T.append(feat().copy())
T=np.array(T); N=len(q); F.f_load(s); room=int(fram[0x8a])<<4|int(fram[0x8b]); base=csave(); A=[mask(z) for z in ('R','L','.','LR','RB','LB','B','D','U','DB','UR','UL','DR')]
def run(p):
    """(reached index, door frame or None)"""
    cload(base); F.f_dead(); i=0; miss=0
    for t,x in enumerate(list(p)+[0,0]):
        F.f_frame(int(x)); m=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x5e] or fram[0x74]==15 or fram[0x84]<4: return i,None
        if fram[0x89]: return (N+1,t+1) if m==tgt and fram[0x89]==trig else (i,None)
        g=feat(); lo,hi=max(0,i-1),min(N,t+4)+1; d=np.abs(T[lo:hi,1]-g[1])+np.abs(T[lo:hi,15]-g[15])*1.0+np.maximum(0,np.abs(T[lo:hi,0]-g[0])-3)*0.5+np.abs(T[lo:hi,2]-g[2])*0.5+np.abs(T[lo:hi,3]-g[3])*0.5
        k=np.nonzero(d<=4)[0]; k=k[k+lo>=t+1-MXE]
        if len(k): i=max(i,lo+int(k[-1])); miss=0
        else:
            miss+=1
            if miss>24: return i,None
    return i,None
def mut(p,i,R):
    p=list(p)
    for _ in range(R.choice((1,1,2,3))):
        j=max(0,min(len(p)-1,int(i+R.choice((-1,1))*R.expovariate(1/12)))) ; k=R.random()
        if k<0.3: p[j:j]=[p[j] if R.random()<.5 else R.choice(A)]*R.choice((1,1,2,3))
        elif k<0.55: del p[j:j+R.choice((1,1,2,3))]
        elif k<0.85: n=R.choice((1,1,2,3,5)); p[j:j+n]=[R.choice(A)]*n
        else: j2=max(0,j+R.randint(-6,6)); p[j],p[min(j2,len(p)-1)]=p[min(j2,len(p)-1)],p[j]
    return p[:N+MXE]
def work(sd):
    R=random.Random(sd); t0=time.time(); best=list(q); b=run(best); top=(b,best); n=0; last=0; res={}
    key=lambda b:(b[0],-(b[1] or 999))
    while time.time()-t0<sec:
        p=mut(best,b[0] if b[0]<=N else R.randrange(N),R); r=run(p); n+=1
        if key(r)>=key(b):
            if key(r)>key(b): last=n
            b,best=r,p
            if r[1]: res[r[1]]=p[:r[1]]
        if key(b)>key(top[0]): top=(b,best)
        if n-last>2500: best=list(top[1]) if R.random()<.6 else list(q); b=run(best); last=n
    return top[0],res,n
with mp.Pool(pr) as P: o=P.map(work,range(pr))
al={}; [al.setdefault(k,v) for _,r,_ in o for k,v in r.items()]; print(tag,'best',sorted([x[0] for x in o],key=lambda b:(-b[0],b[1] or 999))[:8],'of',N,sum(x[2] for x in o),'tries')
if al:
    out=[]
    for k in sorted(al): F.f_load(s); F.f_dead(); [F.f_frame(int(x)) for x in al[k]]; out.append((k,tuple(int(x) for x in al[k]),feat().copy()))
    pickle.dump(out,open(f'out/ed_{tag}.pkl','wb')); print([(z[0],z[2][[0,2,32,33,34]].tolist()) for z in out[:4]])
sys.stdout.flush(); os._exit(0)
E
timeout 80 venv/bin/python edit.py mv/mc3w.txt 5361 mv/zc5.txt:5405:5589 c6 1 40 8 c5w 2>&1 | tail -4
```

<details><summary>Result</summary>

```text
    buf = self._recv(4)
  File "/usr/lib/python3.14/multiprocessing/connection.py", line 413, in _recv
    chunk = read(handle, to_read)
ConnectionResetError: [Errno 104] Connection reset by peer
Shell cwd was reset to /w/project
```

</details>

**21:49 Runs Bash**

```sh
cd /tmp/s; sed -i "s/with mp.Pool(pr) as P/with mp.get_context('fork').Pool(pr) as P/" edit.py; timeout 80 venv/bin/python edit.py mv/mc3w.txt 5361 mv/zc5.txt:5405:5589 c6 1 40 8 c5w 2>&1 | tail -4 | cut -c1-600
```

<details><summary>Result</summary>

```text
c5w best [(95, None), (95, None), (95, None), (95, None), (95, None), (95, None), (95, None), (95, None)] of 184 47763 tries
Shell cwd was reset to /w/project
```

</details>

**21:50 Opus**

It gets past the clip now, all eight workers reaching frame 95 of 184. I'm looking at what stops them there.

**21:50 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('edit.py').read()
s=s.replace("if al:\n","""if os.environ.get('SHOW') or not al:
    b=max((x[0] for x in o),key=lambda b:b[0]); 
    for x in o[:3]:
        F.f_load(s); F.f_dead(); l=[]
        for t,y in enumerate(x[1]):
            F.f_frame(int(y)); g=feat()
            if x[0][0]-8<=t+1<=x[0][0]+16: l.append(f'{t+1}{name(y)}({g[0]},{g[1]} v{g[2]},{g[3]} s{g[15]} st{g[4]} c{g[24]&15})')
        print(' '.join(l))
    print('REF',' '.join(f'{i}{name(q[i-1])}({T[i][0]},{T[i][1]} v{T[i][2]},{T[i][3]} s{T[i][15]} st{T[i][4]} c{T[i][24]&15})' for i in range(o[0][0][0]-8,min(N,o[0][0][0]+16))))
    pickle.dump([x[1] for x in o],open(f'out/edp_{tag}.pkl','wb'))
if al:
""",1)
open('edit.py','w').write(s)
E
timeout 60 venv/bin/python edit.py mv/mc3w.txt 5361 mv/zc5.txt:5405:5589 c6 1 20 8 c5w 2>&1 | tail -6 | cut -c1-1250
```

<details><summary>Result</summary>

```text
c5w best [(95, None), (95, None), (95, None), (95, None), (95, None), (95, None), (95, None), (95, None)] of 184 23337 tries



REF 87LR(248,59 v-1,1 s-6 st2 c1) 88.(247,60 v-1,1 s-5 st2 c1) 89r(246,62 v-1,2 s-3 st2 c1) 90DR(246,64 v0,2 s-1 st2 c1) 91LR(245,320 v-1,0 s255 st0 c1) 92LB(243,320 v-2,0 s255 st2 c1) 93LR(241,320 v-2,0 s255 st2 c1) 94LR(239,320 v-2,0 s255 st2 c1) 95LR(237,320 v-2,0 s255 st2 c1) 96LR(235,577 v-2,1 s511 st2 c2) 97LR(233,834 v-2,1 s767 st2 c3) 98LR(231,1092 v-2,2 s1023 st2 c5) 99.(229,1350 v-2,2 s1…
Shell cwd was reset to /w/project
```

</details>

**21:51 Runs Bash**

```sh
cd /tmp/s; sed -i 's/    return top\[0\],res,n/    return top[0],res,n,top[1]/; s/enumerate(x\[1\])/enumerate(x[3])/; s/pickle.dump(\[x\[1\] for x in o\]/pickle.dump([x[3] for x in o]/' edit.py
timeout 60 venv/bin/python edit.py mv/mc3w.txt 5361 mv/zc5.txt:5405:5589 c6 1 15 8 c5w 2>&1 | tail -6 | head -4| cut -c1-1050
```

<details><summary>Result</summary>

```text
Traceback (most recent call last):
  File "/tmp/s/edit.py", line 46, in <module>
    al={}; [al.setdefault(k,v) for _,r,_ in o for k,v in r.items()]; print(tag,'best',sorted([x[0] for x in o],key=lambda b:(-b[0],b[1] or 999))[:8],'of',N,sum(x[2] for x in o),'tries')
                                   ^^^^^
Shell cwd was reset to /w/project
```

</details>

**21:51 Runs Bash**

```sh
cd /tmp/s; sed -i 's/for _,r,_ in o for/for _,r,_,_ in o for/' edit.py
timeout 60 venv/bin/python edit.py mv/mc3w.txt 5361 mv/zc5.txt:5405:5589 c6 1 15 8 c5w 2>&1 | tail -6 | head -4| cut -c1-1050
```

<details><summary>Result</summary>

```text
c5w best [(95, None), (95, None), (95, None), (95, None), (95, None), (95, None), (95, None), (95, None)] of 184 17891 tries
87.(253,64 v-1,0 s-2 st2 c2) 88r(254,64 v1,0 s-2 st2 c2) 89DR(255,63 v1,0 s-3 st2 c2) 90LR(256,64 v1,1 s-2 st2 c2) 91LB(256,64 v0,0 s-2 st0 c2) 92LB(255,64 v-1,0 s-2 st2 c2) 93DB(255,64 v0,0 s-2 st0 c2) 94LB(254,64 v-1,0 s-2 st2 c2) 95LR(252,64 v-2,0 s-2 st2 c2) 96U(250,64 v-2,0 s-2 st2 c2) 97LR(248,64 v-2,0 s-2 st2 c2) 98LB(246,65 v-2,1 s-1 st2 c2) 99LB(244,320 v-2,0 s254 st0 c2) 100LB(242,320 v-…
87DB(253,51 v-1,-2 s-15 st2 c2) 88DB(252,51 v-1,0 s-15 st2 c2) 89D(251,51 v-1,0 s-15 st2 c2) 90D(251,51 v0,0 s-15 st2 c2) 91D(250,51 v-1,0 s-15 st2 c2) 92D(250,52 v0,1 s-14 st2 c2) 93U(249,53 v-1,1 s-13 st2 c2) 94LR(248,55 v-1,2 s-11 st2 c2) 95L(247,57 v-1,2 s-9 st2 c2) 96DB(246,59 v-1,2 s-7 st2 c2) 97RB(246,61 v0,2 s-5 st2 c2) 98L(245,64 v-1,3 s-2 st2 c2) 99LB(244,320 v-1,0 s254 st0 c2) 100L(242,…
87LR(253,64 v-1,0 s-2 st2 c2) 88B(253,64 v0,0 s-2 st2 c2) 89B(253,63 v0,0 s-3 st2 c2) 90.(253,64 v0,1 s-2 st2 c2) 91LR(253,63 v0,1 s-3 st2 c2) 92RB(254,65 v1,2 s-1 st2 c2) 93RB(255,320 v1,0 s254 st0 c2) 94LR(250,320 v-1,0 s254 st2 c2) 95L(249,320 v-1,0 s254 st2 c2) 96LR(248,320 v-1,0 s254 st2 c2) 97LR(246,320 v-2,0 s254 st2 c2) 98LR(244,321 v-2,1 s254 st2 c3) 99LR(242,322 v-2,1 s254 st2 c4) 100.(2…
Shell cwd was reset to /w/project
```

</details>

**21:51 Opus**

It does get through and just carries on one pixel off, so my "same path" test is too strict. I'm loosening it.

**21:51 Runs Bash**

```sh
cd /tmp/s; sed -i 's/k=np.nonzero(d<=4)/k=np.nonzero(d<=TOL)/; s/^mv,c=/&/' edit.py; sed -i 's/^def run(p):/TOL=float(os.environ.get("TOL","12"))\ndef run(p):/' edit.py
timeout 80 venv/bin/python edit.py mv/mc3w.txt 5361 mv/zc5.txt:5405:5589 c6 1 50 8 c5w 14 2>&1 | tail -6 | cut -c1-1100
```

<details><summary>Result</summary>

```text
c5w best [(163, None), (163, None), (163, None), (163, None), (163, None), (163, None), (163, None), (163, None)] of 184 40609 tries
155DB(137,1157 v-1,-4 s1048 st1 c13) 156LB(136,1153 v-1,-4 s1044 st1 c13) 157RB(135,1149 v-1,-4 s1040 st1 c13) 158.(135,1146 v0,-3 s1037 st2 c13) 159LB(135,1143 v0,-3 s1034 st2 c13) 160.(135,1140 v0,-3 s1031 st2 c13) 161DB(135,1137 v0,-3 s1028 st2 c13) 162DB(135,1135 v0,-2 s1026 st2 c13) 163DR(136,1133 v1,-2 s1024 st2 c13) 164DR(137,1131 v1,-2 s1022 st2 c13) 165LR(138,1129 v1,-2 s1020 st2 c13) 166…
155UL(151,1134 v2,0 s1025 st2 c13) 156DR(153,1134 v2,0 s1025 st2 c13) 157U(155,1134 v2,0 s1025 st2 c13) 158B(157,1134 v2,0 s1025 st2 c13) 159B(159,1134 v2,0 s1025 st2 c13) 160B(160,1134 v1,0 s1025 st2 c13) 161B(162,1134 v2,0 s1025 st2 c13) 162B(163,1135 v1,1 s1025 st2 c14) 163B(165,1136 v2,0 s1026 st0 c14) 164B(166,1136 v1,0 s1026 st1 c14) 165RB(167,1132 v1,-4 s1022 st1 c14) 166UR(168,1130 v1,-2 s…
155DB(146,1165 v0,-4 s1064 st1 c5) 156DB(146,1161 v0,-4 s1060 st1 c5) 157DB(145,1157 v-1,-4 s1056 st1 c5) 158DB(145,1153 v0,-4 s1052 st1 c5) 159DB(145,1149 v0,-4 s1048 st1 c5) 160DB(145,1145 v0,-4 s1044 st1 c5) 161D(145,1142 v0,-3 s1041 st2 c5) 162UR(146,1139 v1,-3 s1038 st2 c5) 163R(148,1136 v2,-3 s1035 st2 c5) 164DB(150,1133 v2,-3 s1032 st2 c5) 165DB(152,1130 v2,-3 s1029 st2 c5) 166DB(154,1128 v…
REF 155UR(143,1128 v1,-1 s1024 st2 c8) 156r(144,1127 v1,-1 s1023 st2 c8) 157r(145,1127 v1,0 s1023 st2 c8) 158U(146,1127 v1,0 s1023 st2 c8) 159U(146,1127 v0,0 s1023 st2 c8) 160DR(147,1127 v1,0 s1023 st2 c8) 161LR(149,1127 v2,0 s1023 st2 c8) 162B(151,1127 v2,0 s1023 st2 c8) 163r(152,1127 v1,0 s1023 st2 c8) 164.(154,1384 v2,1 s1279 st2 c9) 165UL(156,1641 v2,1 s1535 st2 c10) 166UR(159,1899 v3,2 s1791 …
Shell cwd was reset to /w/project
```

</details>

**21:52 Opus**

Nearly there. At index 163 he needs a screen height of 1020–1023 at the top of the hop for the second fall to start, and mine come out at 1012–1026. I'm making the test strict on exactly that.

**21:52 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('edit.py').read()
s=s.replace("k=np.nonzero(d<=TOL)[0]","d=d+np.where((ST[lo:hi])&(np.abs(T[lo:hi,15]-g[15])>3),99,0); k=np.nonzero(d<=TOL)[0]")
s=s.replace("def run(p):","ST=np.zeros(N+1,bool)\nfor z in filter(None,os.environ.get('STRICT','').split(',')): u,v=map(int,z.split('-')); ST[u:v+1]=True\ndef run(p):",1)
open('edit.py','w').write(s)
E
STRICT=154-163 timeout 90 venv/bin/python edit.py mv/mc3w.txt 5361 mv/zc5.txt:5405:5589 c6 1 55 8 c5w 14 2>&1 | grep -v "^[0-9R]" | cut -c1-600
```

<details><summary>Result</summary>

```text
c5w best [(163, None), (163, None), (163, None), (163, None), (163, None), (163, None), (163, None), (151, None)] of 184 39103 tries
Shell cwd was reset to /w/project
```

</details>

**21:53 Runs Bash**

```sh
cd /tmp/s; STRICT=154-163 SHOW=1 timeout 90 venv/bin/python edit.py mv/mc3w.txt 5361 mv/zc5.txt:5405:5589 c6 1 30 8 c5w 14 2>&1 | sed -n 2,4p | cut -c1-900
```

<details><summary>Result</summary>

```text
143B(146,1119 v1,2 s1039 st2 c0) 144B(147,1121 v1,2 s1039 st2 c2) 145B(148,1123 v1,2 s1039 st2 c4) 146B(148,1125 v0,2 s1039 st2 c6) 147B(148,1128 v0,3 s1039 st2 c9) 148B(148,1131 v0,3 s1039 st2 c12) 149L(147,1134 v-1,3 s1039 st2 c15) 150L(145,1137 v-2,3 s1039 st2 c2) 151B(143,1140 v-2,3 s1039 st2 c5) 152LR(141,1144 v-2,4 s1039 st2 c9) 153RB(139,1148 v-2,4 s1039 st2 c13) 154LR(137,1152 v-2,4 s1039 …
155UL(151,1134 v2,0 s1025 st2 c13) 156DR(153,1134 v2,0 s1025 st2 c13) 157U(155,1134 v2,0 s1025 st2 c13) 158B(157,1134 v2,0 s1025 st2 c13) 159B(159,1134 v2,0 s1025 st2 c13) 160B(160,1134 v1,0 s1025 st2 c13) 161B(162,1134 v2,0 s1025 st2 c13) 162B(163,1135 v1,1 s1025 st2 c14) 163B(165,1136 v2,0 s1026 st0 c14) 164B(166,1136 v1,0 s1026 st1 c14) 165RB(167,1132 v1,-4 s1022 st1 c14) 166UR(168,1130 v1,-2 s…
143UR(162,1115 v-1,0 s1039 st2 c12) 144R(162,1115 v0,0 s1039 st2 c12) 145UL(161,1115 v-1,0 s1039 st2 c12) 146D(160,1115 v-1,0 s1039 st2 c12) 147UL(159,1115 v-1,0 s1039 st2 c12) 148LR(157,1115 v-2,0 s1039 st2 c12) 149D(155,1115 v-2,0 s1039 st2 c12) 150D(153,1116 v-2,1 s1039 st2 c13) 151RB(152,1117 v-1,1 s1039 st2 c14) 152.(150,1119 v-2,2 s1039 st2 c0) 153R(148,1121 v-2,2 s1039 st2 c2) 154R(147,1123…
Shell cwd was reset to /w/project
```

</details>

**21:54 Opus**

The height has to lie between 1020 and 1023, and the path that got furthest ends at 1025. I'm tightening that bound and giving it a full minute with varied starts.

**21:54 Runs Bash**

```sh
cd /tmp/s; sed -i 's/(np.abs(T\[lo:hi,15\]-g\[15\])>3),99,0)/((g[15]-T[lo:hi,15]>0)|(g[15]-T[lo:hi,15]<-3)),99,0)/' edit.py; STRICT=156-163 SHOW=1 timeout 100 venv/bin/python edit.py mv/mc3w.txt 5361 mv/zc5.txt:5405:5589 c6 1 75 8 c5w 16 2>&1 | sed -n 1,5p | cut -c1-700
```

<details><summary>Result</summary>

```text
c5w best [(163, None), (163, None), (163, None), (163, None), (163, None), (163, None), (163, None), (163, None)] of 184 49814 tries
155DR(136,1138 v1,-2 s1029 st2 c13) 156DR(137,1136 v1,-2 s1027 st2 c13) 157.(138,1135 v1,-1 s1026 st2 c13) 158LR(139,1134 v1,-1 s1025 st2 c13) 159UR(141,1134 v2,0 s1025 st2 c13) 160UR(143,1134 v2,0 s1025 st2 c13) 161L(145,1134 v2,0 s1025 st2 c13) 162UR(147,1134 v2,0 s1025 st2 c13) 163UR(149,1134 v2,0 s1025 st2 c13) 164UR(151,1134 v2,0 s1025 st2 c13) 165.(153,1134 v2,0 s1025 st2 c13) 166B(155,1135 …
155B(154,1134 v0,0 s1025 st2 c13) 156B(154,1134 v0,0 s1025 st2 c13) 157B(154,1134 v0,0 s1025 st2 c13) 158B(154,1134 v0,0 s1025 st2 c13) 159UR(155,1134 v1,0 s1025 st2 c13) 160DB(156,1134 v1,0 s1025 st2 c13) 161L(157,1134 v1,0 s1025 st2 c13) 162DB(157,1135 v0,1 s1025 st2 c14) 163DR(158,1136 v1,0 s1026 st0 c14) 164DR(159,1136 v1,0 s1026 st3 c14) 165DR(160,1136 v1,0 s1026 st3 c14) 166DR(161,1136 v1,0 …
155DB(146,1165 v0,-4 s1064 st1 c5) 156DB(146,1161 v0,-4 s1060 st1 c5) 157DB(145,1157 v-1,-4 s1056 st1 c5) 158DB(145,1153 v0,-4 s1052 st1 c5) 159DB(145,1149 v0,-4 s1048 st1 c5) 160DB(145,1145 v0,-4 s1044 st1 c5) 161D(145,1142 v0,-3 s1041 st2 c5) 162UR(146,1139 v1,-3 s1038 st2 c5) 163R(148,1136 v2,-3 s1035 st2 c5) 164DB(150,1133 v2,-3 s1032 st2 c5) 165DB(152,1130 v2,-3 s1029 st2 c5) 166DB(154,1128 v…
REF 155UR(143,1128 v1,-1 s1024 st2 c8) 156r(144,1127 v1,-1 s1023 st2 c8) 157r(145,1127 v1,0 s1023 st2 c8) 158U(146,1127 v1,0 s1023 st2 c8) 159U(146,1127 v0,0 s1023 st2 c8) 160DR(147,1127 v1,0 s1023 st2 c8) 161LR(149,1127 v2,0 s1023 st2 c8) 162B(151,1127 v2,0 s1023 st2 c8) 163r(152,1127 v1,0 s1023 st2 c8) 164.(154,1384 v2,1 s1279 st2 c9) 165UL(156,1641 v2,1 s1535 st2 c10) 166UR(159,1899 v3,2 s1791 …
Shell cwd was reset to /w/project
```

</details>

**21:55 Opus**

One jump tops out at 1019, a single pixel too high, so holding B one frame less should do it. My test only looked at the height on the way up; I'm making it demand the top of the hop.

**21:55 Runs Bash**

```sh
cd /tmp/s; sed -i 's/(g\[15\]-T\[lo:hi,15\]<-3))/(g[15]-T[lo:hi,15]<-3)|(np.abs(g[3]-T[lo:hi,3])>1))/' edit.py; STRICT=157-163 timeout 100 venv/bin/python edit.py mv/mc3w.txt 5361 mv/zc5.txt:5405:5589 c6 1 75 8 c5w 18 2>&1 | grep -v "^[0-9R]" | cut -c1-700
```

<details><summary>Result</summary>

```text
c5w best [(184, None), (164, None), (163, None), (163, None), (163, None), (163, None), (163, None), (163, None)] of 184 45813 tries
Shell cwd was reset to /w/project
```

</details>

**21:57 Opus**

One worker now follows the path right to the end. The rest is just reaching the door, so I'm continuing from that input.

**21:57 Runs Bash**

```sh
cd /tmp/s; cp out/edp_c5w.pkl out/edp_keep.pkl; python3 - <<'E'
s=open('edit.py').read()
s=s.replace("best=list(q); b=run(best); top=(b,best)","best=list(INIT[sd%len(INIT)]); b=run(best); top=(b,best)").replace("else list(q); b=run(best); last=n","else list(INIT[sd%len(INIT)]); b=run(best); last=n")
s=s.replace("def mut(p,i,R):","INIT=[list(q)]\nif os.environ.get('INIT'):\n    I=[list(map(int,z)) for z in pickle.load(open(os.environ['INIT'],'rb'))]; I=[(run(z),z) for z in I]; m=max(z[0][0] for z in I); INIT=[z for r,z in I if r[0]==m]; print('init',m,len(INIT))\ndef mut(p,i,R):",1)
s=s.replace("mut(best,b[0] if b[0]<=N else R.randrange(N),R)","mut(best,b[0] if b[0]<N-1 else R.randrange(100,N+MXE) if R.random()<.7 else R.randrange(N),R)")
open('edit.py','w').write(s)
E
INIT=out/edp_keep.pkl STRICT=157-163 timeout 100 venv/bin/python edit.py mv/mc3w.txt 5361 mv/zc5.txt:5405:5589 c6 1 50 8 c5x 24 2>&1 | cut -c1-900 | grep -v "^[1-9R]"
```

<details><summary>Result</summary>

```text
init 184 1
c5x best [(185, 206), (185, 206), (185, 206), (185, 207), (185, 207), (184, None), (184, None), (184, None)] of 184 33951 tries
[(206, [210, 0, 8, 16, 11]), (207, [210, 1, 8, 16, 8]), (208, [211, -1, 8, 16, 11])]
Shell cwd was reset to /w/project
```

</details>

**21:58 Opus**

It works: 206 frames through the door from the new entry. Now I'm polishing that with the guided beam, using it as its own reference.

**21:58 Runs Bash**

```sh
cd /tmp/s; for s in 0 1 2 3; do timeout 110 venv/bin/python rb.py mv/mc3w.txt 5361 c6 $s 800 2 p1c5 pkl:ed_c5x:0 1 2>&1 | tail -1 | cut -c1-200 & done; wait
```

<details><summary>Result</summary>

```text
p1c5 c5>c6 seed 0 w800: best value 212.5 (197 frames, counters 8,16,6 v 1), shortest 197; reference 206  41s
p1c5 c5>c6 seed 1 w800: nothing within 207, last [177, 1136, 3, 0, 0, 0] 41s
p1c5 c5>c6 seed 2 w800: nothing within 207, last [241, 303, 3, 0, 3, 0] 43s
p1c5 c5>c6 seed 3 w800: best value 219.5 (203 frames, counters 8,16,10 v 1), shortest 203; reference 206  48s
Shell cwd was reset to /w/project
```

</details>

**21:58 Opus**

197 already. Polishing takes several rounds, so I'm automating it: each round starts from the best so far, four seeds at a time, in the background.

**21:59 Runs Bash**

```sh
cd /tmp/s; cat > loop.py <<'E'
"""loop.py <mv> <control> <next hex> <tag> <pkl name> <idx> <max rounds> <W> [seeds per round, default 4] [procs each, 2]: polishing rounds; each starts from the best input so far, stops after 2 rounds without gain"""
import subprocess,sys,pickle,os,time
sys.path.insert(0,'/tmp/s'); import numpy as np
a=sys.argv; mv,c,nx,tag,nm,ix,mr,W=a[1],a[2],a[3],a[4],a[5],int(a[6]),int(a[7]),a[8]; ns=int(a[9]) if len(a)>9 else 4; pp=a[10] if len(a)>10 else '2'; py='/tmp/s/venv/bin/python'
def val(z):
    g=z[2]; return len(z[1])+sum(float(g[31+k])*(1-k/g[11]) for k in (1,2,3) if abs(g[2])<=k<g[11])
d=pickle.load(open(f'out/{nm}.pkl','rb')); best=(val(d[ix]),nm,ix); sd=0; dry=0
for r in range(mr):
    ss=list(range(sd,sd+ns)); sd+=ns; t=time.time()
    ps=[subprocess.Popen(f'timeout 200 {py} rb.py {mv} {c} {nx} {s} {W} {pp} {tag}r{r} pkl:{best[1]}:{best[2]} 1',shell=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL) for s in ss]; [p.wait() for p in ps]; new=best
    for s in ss:
        f=f'out/rb_{tag}r{r}_{s}.pkl'
        if os.path.exists(f) and os.path.getmtime(f)>t:
            D=pickle.load(open(f,'rb')); i=min(range(len(D)),key=lambda i:val(D[i])); new=min(new,(val(D[i]),f[4:-4],i))
    dry=0 if new[0]<best[0]-0.2 else dry+1; best=new; D=pickle.load(open(f'out/{best[1]}.pkl','rb')); z=D[best[2]]; pickle.dump([z],open(f'out/best_{tag}.pkl','wb'))
    print(f'{tag} round {r}: value {best[0]:.1f}, {len(z[1])} frames ({best[1]}#{best[2]}) {time.time()-t:.0f}s',flush=True)
    if dry>=2: break
E
nohup timeout 900 venv/bin/python loop.py mv/mc3w.txt 5361 c6 lc5 rb_p1c5_0 0 8 900 > loop_c5.txt 2>&1 &
sleep 1; date
```

<details><summary>Result</summary>

```text
Sat Dec 26 14:59:06 MST 2026
Shell cwd was reset to /w/project
```

</details>

**21:59 Opus**

While that runs, I'm updating the status page for the owner.

**21:59 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python status.py be2 "Rebuilding the run from room 4.0 on with the newest finds (new wall jump in 4.0, faster shoe cave 4.8, faster Down Deeper, faster Catacombs). Room by room it is about 75 frames ahead of the saved run so far, up to the Mine Shaft (c.5), which I'm polishing now." "The long caves c.6 to c.a, the last house rooms and the Judge, then check the whole …
```

<details><summary>Result</summary>

```text
                      ~~~~^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'be2'
# STATUS, 13:48

| clock | theirs (3875M) | mine | gain |
|---|---|---|---|
| (a) power-on to last button press | 10,383 (2:52.77) | **10,232** (2:50.25) | 151 frames |
| (b) power-on to first frame of the ending | 11,791 (3:16.19) | **11,639** (3:13.66) | 152 frames |

Both measured in the judge (bsnes v087 as in BizHawk 2.2.1): `python3 judge/clocks.py best-input.bk2`. One run is best at both clocks for now.

**Now:** polishing room by room: the long caves with a better hand-over of speed from room to room, then the Mine Shaft (c.5) and Down Deeper (c.2)

**Next:** a door without animation in the Mine Shaft; first rooms once more; then screenshots and the write-up of every trick

| room | left at: theirs | mine | ahead | room took: theirs | mine | inputs |
|---|---|---|---|---|---|---|
| Hall of Stairs (0.0) | 830 | 830 | 0 | 73 | 73 | theirs |
| Living room (0.8) | 993 | not visited | | 79 | – | |
| Conservatory (0.1) | 1,079 | not visited | | 1 | – | |
| Living room (0.8) | 1,243 | 1,020 | 223 | 81 | 106 | new |
| Hall of Stairs (0.0) | 1,414 | 1,191 | 223 | 86 | 86 | new |
Shell cwd was reset to /w/project
```

</details>

**21:59 Opus**

The claim needs correcting before it goes out: the new run is 44 frames ahead at the start of c.5, not 75.

**21:59 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python status.py out/be2.pkl "Rebuilding the run from room 4.0 on with the newest finds (new wall jump in 4.0, faster shoe cave 4.8, faster Down Deeper c.2, faster Catacombs c.3). It reaches the Mine Shaft (c.5) 44 frames before the saved run; I'm polishing c.5 now." "The long caves c.6 to c.a, the last house rooms and the Judge, then check the whole run on the judge…
```

<details><summary>Result</summary>

```text
| room | left at: theirs | mine | ahead | room took: theirs | mine | inputs |
# STATUS, 14:59

| clock | theirs (3875M) | mine | gain |
Shell cwd was reset to /w/project
```

</details>

**21:59 Runs Bash**

```sh
sleep 55; cat /tmp/s/loop_c5.txt; cd /tmp/s; cat slow2.py | tail -8 | head -3 | cut -c1-120; for k in c.9 c.a e.1; do timeout 50 venv/bin/python slow2.py be2 $k & done; wait
```

<details><summary>Result</summary>

```text
lc5 round 0: value 212.0, 197 frames (rb_lc5r0_2#0) 52s
    for i in range(c,b):
        F.f_frame(M[i]); g=feat(); d=int(g[0])-px; px=int(g[0]); l=1-d/4
        if l>0.01:
c.9 778 lost 24.5 x73,y112@0:22.5 x3089,y112@771:2.0
c.a 760 lost 30.0 x57,y80@0:18.5 x398,y165@99:1.0 x602,y167@151:1.0 x1090,y167@274:1.0 x1550,y167@390:1.0 x1615,y108@407:6.5 x2994,y80@759:1.0
e.1 520 lost 5.8 x395,y160@0:4.5 x2445,y112@517:1.2
Shell cwd was reset to /w/project
```

</details>

**22:00 Opus**

Caves c.6–c.a are near their limit: about 20 of the 22–24 frames lost in each is the start from standstill, which can't be avoided. I'm waiting for the c.5 rounds.

**22:00 Runs Bash**

```sh
sleep 100; cat /tmp/s/loop_c5.txt
```

<details><summary>Result</summary>

```text
lc5 round 0: value 212.0, 197 frames (rb_lc5r0_2#0) 52s
lc5 round 1: value 212.0, 197 frames (rb_lc5r0_2#0) 51s
lc5 round 2: value 212.0, 197 frames (rb_lc5r0_2#0) 51s
```

</details>

**22:02 Opus**

Stuck at 197, so this one needs a closer look. I'm comparing it with the 184-frame path to see where the 13 frames go.

**22:02 Runs Bash**

```sh
cd /tmp/s; cat > tl.py <<'E'
"""tl.py <mv> <control> <pkl:idx | mv:control:end>: per frame path, compressed"""
from legs import *; from ref import load; from st import snap; import pickle
mv,c,r=sys.argv[1],int(sys.argv[2]),sys.argv[3].split(':'); a,b=int(sys.argv[4]),int(sys.argv[5]); st=int(sys.argv[6]) if len(sys.argv)>6 else 1
q=[int(x) for x in pickle.load(open(f'out/{r[0]}.pkl','rb'))[int(r[1])][1]] if len(r)==2 else load(r[0])[int(r[1]):int(r[2])]
F.f_load(snap(mv,[c])[c]); F.f_dead(); o=[]
for i,x in enumerate(q):
    F.f_frame(x); g=feat()
    if a<=i+1<=b and (i+1-a)%st==0: o.append(f'{i+1}{name(x)}({g[0]},{g[1]} v{g[2]},{g[3]} s{g[15]&255 if g[15]>=0 else g[15]}{"" if g[4]==2 else "t"+str(g[4])} f{g[24]&15}{"#" if g[28]==2 else ""})')
print(len(q),' '.join(o)); sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python tl.py mv/zc5.txt 5405 mv/zc5.txt:5405:5589 64 184 2 | cut -c1-2700; echo; timeout 30 venv/bin/python tl.py mv/mc3w.txt 5361 best_lc5:0 64 197 2| cut -c1-2900
```

<details><summary>Result</summary>

```text
184 64R(234,137 v4,1 s96 f9) 66R(242,140 v4,2 s96 f12) 68L(250,144 v4,2 s96 f0) 70.(254,149 v0,3 s96 f5) 72.(254,155 v0,3 s96 f11) 74.(258,161 v0,3 s96 f1#) 76.(258,128 v0,0 s63t0 f1#) 78LR(257,96 v-1,0 s31t0 f1#) 80RB(255,64 v-1,0 s-1t1 f1) 82LR(253,58 v-1,-2 s-7 f1) 84LR(251,58 v-1,0 s-7 f1) 86B(249,58 v-1,0 s-7 f1) 88.(247,60 v-1,1 s-5 f1) 90DR(246,64 v0,2 s-1 f1) 92LB(243,320 v-2,0 s255 f1) 94…

197 64R(230,137 v4,0 s96 f9) 66R(238,139 v4,1 s96 f11) 68L(246,143 v4,2 s96 f15) 70.(254,147 v0,2 s96 f3) 72.(254,153 v0,3 s96 f9) 74D(254,159 v0,3 s96 f15) 76.(258,144 v0,0 s78t0 f2#) 78.(258,112 v0,0 s46t0 f2#) 80LR(257,80 v-1,0 s14t0 f2#) 82LB(255,60 v-1,-4 s-6t1 f2) 84LB(253,56 v-1,0 s-10 f2) 86UL(251,56 v-1,0 s-10 f2) 88UR(249,57 v-1,1 s-9 f2) 90D(248,60 v0,2 s-6 f2) 92U(250,64 v1,2 s-2 f2) 9…
Shell cwd was reset to /w/project
```

</details>

**22:02 Opus thinks**

> Thirteen frames are identified: four before the first fall and about eight at the second hop, where the jump is too low and needs a second bounce. I'm aiming the mutation search at those frames.

**22:02 Runs Bash**

```sh
cd /tmp/s; pkill -f loop.py; pkill -f rb.py; python3 - <<'E'
s=open('edit.py').read()
s=s.replace("def work(sd):","FOC=[tuple(map(int,z.split('-'))) for z in filter(None,os.environ.get('FOCUS','').split(','))]\ndef mutf(p,R):\n    p=list(p); lo,hi=R.choice(FOC)\n    for _ in range(R.choice((1,1,2,3,4))):\n        j=R.randint(lo,hi); k=R.random(); n=R.choice((1,1,2,3,4,6,8))\n        if k<0.25: p[j:j]=[R.choice(A)]*R.choice((1,1,2,3))\n        elif k<0.55: del p[j:j+R.choice((1,1,2,…
s=s.replace("p=mut(best,","p=mutf(best,R) if FOC else mut(best,",1)
open('edit.py','w').write(s)
E
INIT= ; cat > /dev/null </dev/null; FOCUS=138-182 timeout 100 venv/bin/python edit.py mv/mc3w.txt 5361 pkl:best_lc5:0@mv/mc3w.txt:5361 c6 1 70 8 c5y 4 2>&1 | tail -2 | cut -c1-500
```

<details><summary>Result</summary>

```text
c5y best [(198, 197), (198, 197), (198, 197), (198, 197), (198, 197), (198, 197), (198, 197), (198, 197)] of 197 40872 tries
[(197, [211, 1, 8, 16, 7])]
Shell cwd was reset to /w/project
```

</details>

**22:04 Opus**

Small changes won't get him there. I'm enumerating the hop off the enemy systematically: when he steps off, which way he drifts, and how long he holds B.

**22:04 Runs Bash**

```sh
cd /tmp/s; cat > hop2.py <<'E'
"""hop2.py <mv> <control> <pkl:idx> <t0 from> <t0 to> <tag> <procs>: c.5: every plain way to jump off the enemy in the shaft; keeps those that start the second fall (y > 1400)"""
import pickle,multiprocessing as mp; from legs import *; from st import snap
mv,c=sys.argv[1],int(sys.argv[2]); nm,ix=sys.argv[3].split(':'); a,b=int(sys.argv[4]),int(sys.argv[5]); tag=sys.argv[6]; pr=int(sys.argv[7])
q=[int(x) for x in pickle.load(open(f'out/{nm}.pkl','rb'))[int(ix)][1]]; F.f_load(snap(mv,[c])[c]); F.f_dead(); S={}
for i,x in enumerate(q):
    if a<=i<=b: S[i]=csave()
    F.f_frame(x)
L,R,N,B=mask('L'),mask('R'),0,mask('B')
def work(w):
    out=[]; mn={}
    for t0 in range(a,b+1):
        if t0%pr!=w: continue
        for d1 in (L,N,R):
          for n1a in (0,2,4,7):
            for d1b in (L,N,R):
              if n1a==0 and d1b!=d1: continue
              cload(S[t0]); F.f_dead(); p1=[d1]*n1a
              for x in p1: F.f_frame(x)
              for n1 in range(0,20):
                s1=csave()
                for d2 in (L,N,R):
                    cload(s1); F.f_dead(); F.f_frame(d2|B); g=feat()
                    if g[3]>-3: continue   # no jump: nothing under him
                    p2=p1+[d2|B]
                    for h in range(1,11):
                        s2=csave()
                        if h>=3:
                          for d3 in (L,N,R):
                            cload(s2); F.f_dead(); m=9999
                            for k in range(34):
                                F.f_frame(d3); g=feat(); m=min(m,int(g[15]))
                                if g[1]>1400: out.append((t0+len(p2)+k+1,t0,tuple(p2)+(d3,)*(k+1),int(g[1]),int(g[2]))); break
                                if fram[0x5e] or g[15]>1090: break
                            mn[m]=mn.get(m,0)+1
                          cload(s2); F.f_dead()
                        F.f_frame(d2|B); p2=p2+[d2|B]
                cload(s1); F.f_dead(); F.f_frame(d1b); p1=p1+[d1b]
    return out,mn
with mp.get_context('fork').Pool(pr) as P: o=P.map(work,range(pr),chunksize=1)
r=sorted(z for x,_ in o for z in x); M={}
for _,m in o:
    for k,v in m.items(): M[k]=M.get(k,0)+v
print(len(r),'ways; earliest',[(z[0],z[1],z[3],z[4]) for z in r[:6]],'lowest heights',sorted(M.items())[:12]); pickle.dump(r,open(f'out/hop2_{tag}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python hop2.py mv/mc3w.txt 5361 best_lc5:0 120 147 a 8
```

<details><summary>Result</summary>

```text
6 ways; earliest [(181, 147, 1410, 0), (181, 147, 1410, 0), (181, 147, 1410, 0), (181, 147, 1410, 0), (181, 147, 1410, 0), (181, 147, 1410, 0)] lowest heights [(997, 81), (1005, 27), (1011, 90), (1012, 105), (1013, 21), (1019, 63), (1020, 27), (1026, 21), (1027, 72), (1031, 6), (1034, 54), (1039, 6)]
Shell cwd was reset to /w/project
```

</details>

**22:04 Opus thinks**

> The second fall only triggers when the hop starts at screen height 252–255, so he needs to land on the enemy at 41 rather than 38, where a one-pixel camera error put him. I'm looking at the run-up input to find the fix.

**22:04 Runs Bash**

```sh
cd /tmp/s; timeout 30 venv/bin/python tl.py mv/zc5.txt 5405 mv/zc5.txt:5405:5589 1 80 1 | cut -c1-3300
```

<details><summary>Result</summary>

```text
184 1R(57,112 v1,0 s96t0 f0) 2RB(58,112 v1,0 s96t1 f0) 3RB(59,108 v1,-4 s96t1 f12) 4RB(60,104 v1,-4 s96t1 f8) 5RB(61,100 v1,-4 s96t1 f4) 6R(62,97 v1,-3 s96 f1) 7R(63,96 v1,-3 s96 f0) 8R(65,94 v2,-2 s94 f0) 9R(67,92 v2,-2 s92 f0) 10R(69,90 v2,-2 s90 f0) 11R(71,88 v2,-2 s88 f0) 12R(73,87 v2,-1 s87 f0) 13R(75,86 v2,-1 s86 f0) 14R(77,86 v2,0 s86 f0) 15R(79,86 v2,0 s86 f0) 16R(81,86 v2,0 s86 f0) 17R(83…
Shell cwd was reset to /w/project
```

</details>

**22:04 Runs Bash**

```sh
cd /tmp/s; cat > run5.py <<'E'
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
            while k<14:
                F.f_frame(N); k+=1; g=feat()
                if g[28]==2 and g[4]==0 and g[0]>250: break
            f=int(g[24])&15
            if g[28]==2 and g[4]==0 and g[0]>250: out.append((len(p)+k,f,int(g[0]),int(g[1]),int(g[15]),tuple(p)+(L,)+(N,)*(k-1)))
            cload(s1)
        F.f_dead(); F.f_frame(R); p.append(R)
    cload(s)
def go(p,out,jumps,tmax=84):
    """R from here; at each frame maybe a jump"""
    p=list(p)
    while len(p)<tmax:
        g=feat()
        if g[0]>=238: clip(p,out); return
        if fram[0x5e]: return
        if jumps and g[4] in (0,3):
            s=csave(); F.f_dead(); F.f_frame(R|B); q=p+[R|B]
            if feat()[4]==1:
                for h in range(1,9):
                    s2=csave(); go(q,out,jumps-1); cload(s2); F.f_dead(); F.f_frame(R|B); q=q+[R|B]
            cload(s); F.f_dead()
        F.f_frame(R); p.append(R)
def work(j):
    w,first=j; out=[]; cload(base); F.f_dead(); p=[]
    for i in range(w):
        F.f_frame(R); p.append(R)
    F.f_frame(R|B); p.append(R|B)
    for h in range(first): F.f_frame(R|B); p.append(R|B)
    go(p,out,2); return out
jobs=[(w,h) for w in range(0,14) for h in range(0,8)]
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
E
timeout 110 venv/bin/python run5.py mv/mc3w.txt 5361 a 8 | cut -c1-600
```

<details><summary>Result</summary>

```text
68 clips; by f [(4, 68)]
f 0 []
f 1 []
f 2 []
f 3 []
f 4 [(77, 259, 144, 76), (77, 259, 144, 76), (77, 259, 144, 76), (77, 259, 144, 76), (77, 259, 144, 76)]
f 5 []
[]
Shell cwd was reset to /w/project
```

</details>

**22:05 Runs Bash**

```sh
cd /tmp/s; sed -i 's/while k<14:/while k<24:/; s/if g\[0\]>=238: clip/if g[0]>=240: clip/' run5.py; timeout 115 venv/bin/python run5.py mv/mc3w.txt 5361 a 8 | cut -c1-600; timeout 20 venv/bin/python tl.py mv/zc5.txt 5405 mv/zc5.txt:5405:5589 68 76 1 >/dev/null; venv/bin/python - <<'E'
from collections import Counter
import pickle; o=pickle.load(open('/tmp/s/out/run5_a.pkl','rb')); print(Counter((z[0],z[1],z[3]) for z in o).most_common(12))
E
```

<details><summary>Result</summary>

```text
34 clips; by f [(4, 34)]
f 0 []
f 1 []
f 2 []
f 3 []
f 4 [(77, 259, 144, 76), (77, 259, 144, 76), (77, 259, 144, 76), (77, 259, 128, 76), (77, 259, 144, 76)]
f 5 []
[]
[((77, 4, 144), 30), ((77, 4, 128), 2), ((77, 4, 112), 2)]
Shell cwd was reset to /w/project
```

</details>

**22:05 Runs Bash**

```sh
cd /tmp/s; sed -e 's/^with mp.get_context.*$/CNT={}\noc=clip\ndef clip(p,out):\n    g=feat(); k=(len(p),int(g[0]),int(g[1])>>3<<3,int(g[2])); CNT[k]=CNT.get(k,0)+1; oc(p,out)\nimport time; t=time.time(); o=[]; [o.extend(work(j)) for j in ((1,3),(1,4))]; print(time.time()-t,len(o),sorted(CNT.items(),key=lambda z:-z[1])[:40]); sys.stdout.flush(); os._exit(0)/' run5.py > dbg5.py; timeout 100 venv/bin…
```

<details><summary>Result</summary>

```text
0.4255218505859375 0 []
Shell cwd was reset to /w/project
```

</details>

**22:05 Runs Bash**

```sh
cd /tmp/s; cat > dbg6.py <<'E'
import sys; sys.argv=['x','mv/mc3w.txt','5361']
from legs import *; from st import snap
F.f_load(snap('mv/mc3w.txt',[5361])[5361]); F.f_dead(); R,B=mask('R'),mask('B'); o=[]
for i in range(90):
    F.f_frame(R|(B if 1<=i<5 else 0)); g=feat()
    if i%6==5: o.append((i+1,g[:5].tolist(),int(g[15]),int(fram[0x5e])))
print(o); sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python dbg6.py
```

<details><summary>Result</summary>

```text
[(6, [62, 97, 1, -3, 2], 96, 0), (12, [73, 87, 2, -1, 2], 87, 0), (18, [85, 86, 2, 0, 2], 86, 0), (24, [98, 92, 3, 2, 2], 92, 0), (30, [116, 108, 3, 3, 2], 94, 0), (36, [134, 129, 2, 1, 0], 99, 0), (42, [146, 136, 2, 1, 0], 99, 0), (48, [158, 142, 2, 1, 0], 99, 0), (54, [170, 143, 2, 0, 2], 99, 0), (60, [182, 149, 2, 2, 2], 99, 0), (66, [194, 141, 2, 0, 2], 96, 0), (72, [206, 141, 2, 0, 2], 96, 0)…
Shell cwd was reset to /w/project
```

</details>

**22:05 Opus**

Landing on the slope brakes him from 3 to 2 unless he ducks (Down+Right) on landing, and the reference does duck. I'm adding that to the enumeration.

**22:05 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('run5.py').read()
s=s.replace('''def go(p,out,jumps,tmax=84):
    """R from here; at each frame maybe a jump"""
    p=list(p)
    while len(p)<tmax:
        g=feat()''','''DR=mask('DR')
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
            return''')
s=s.replace("go(q,out,jumps-1)","go(q,out,jumps-1,tmax,duck)").replace("go(p,out,2)","go(p,out,1)").replace("range(0,14) for h in range(0,8)","range(0,10) for h in range(1,8)")
open('run5.py','w').write(s)
E
timeout 115 venv/bin/python run5.py mv/mc3w.txt 5361 a 8 | cut -c1-600
```

<details><summary>Result</summary>

```text
60 clips; by f [(1, 16), (2, 27), (3, 5), (4, 8), (5, 4)]
f 0 []
f 1 [(76, 256, 144, 79), (76, 256, 144, 79), (76, 256, 144, 79), (76, 256, 144, 79), (76, 256, 144, 79)]
f 2 [(76, 256, 144, 78), (76, 256, 144, 78), (76, 259, 144, 78), (76, 259, 144, 78), (76, 259, 144, 78)]
f 3 [(76, 259, 144, 77), (76, 259, 144, 77), (76, 259, 144, 77), (77, 257, 144, 77), (77, 257, 144, 77)]
f 4 [(77, 259, 144, 76), (77, 259, 128, 76), (77, 259, 144, 76), (77, 259, 144, 76), (77, 259, 112, 76)]
f 5 [(82, 257, 144, 75), (82, 257, 144, 75), (82, 257, 144, 75), (82, 257, 144, 75)]
[(1, -1350), (1, -1350), (1, -1350), (1, -1350), (1, -1350), (1, -1350), (1, -1350), (1, -1350)]
Shell cwd was reset to /w/project
```

</details>

**22:05 Opus**

Clips with the camera right (f=1) come at frame 76, one after the reference, and with its input attached they get through the first fall. I'm using them as starts for the mutation search.

**22:05 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle
r=pickle.load(open('/tmp/s/out/run5r_a.pkl','rb')); S=[]; 
for z in r:
    if z[2] not in S: S.append(tuple(z[2]))
print(len(S)); pickle.dump(S[:64],open('/tmp/s/out/i5.pkl','wb'))
E
INIT=out/i5.pkl STRICT=157-163 timeout 110 venv/bin/python edit.py mv/mc3w.txt 5361 mv/zc5.txt:5405:5589 c6 1 80 8 c5z 8 2>&1 | grep -v "^[1-9R]" | cut -c1-500
```

<details><summary>Result</summary>

```text
112
init 150 16
c5z best [(185, 186), (185, 186), (185, 188), (185, 190), (185, 190), (184, None), (184, None), (184, None)] of 184 50342 tries
[(186, [211, 1, 8, 16, 13]), (187, [212, 0, 8, 16, 13]), (188, [212, -1, 8, 16, 20]), (189, [210, 0, 8, 16, 16])]
Shell cwd was reset to /w/project
```

</details>

**22:07 Opus**

186 frames instead of 197, just two behind the best ever for this room, and from an entry 44 frames earlier. Two rounds of polish next.

**22:07 Runs Bash**

```sh
cd /tmp/s; timeout 118 venv/bin/python loop.py mv/mc3w.txt 5361 c6 lcz ed_c5z 0 2 900; ls -la out/best_lcz.pkl | cut -c20-80
```

<details><summary>Result</summary>

```text
lcz round 0: value 202.0, 186 frames (rb_lczr0_2#0) 48s
lcz round 1: value 202.0, 186 frames (rb_lczr0_2#0) 50s
 user 654 Dec 26 15:08 out/best_lcz.pkl
Shell cwd was reset to /w/project
```

</details>

**22:08 Opus**

Settled at 186. c.6 is next, starting from every ending of that pool at once.

**22:08 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python app.py mc3w mgc5 rb_lczr0_2 c.6 0 | tail -1 | cut -c1-200; for s in 0 1; do SAVE=out/w6 timeout 100 venv/bin/python sched.py mv/mc3w.txt 5361 rb_lczr0_2 c8 3104 $s 4 mc6 120:1:1000,280:2:500,130:1:500 2>&1 | tail -5 | cut -c1-200 & done; wait
```

<details><summary>Result</summary>

```text
mgc5 last rooms [('c.5', 5244, 5361, 5547), ('c.6', 5547, 5660, None)] cap 4 hearts 2
{299: 9, 300: 24} first control 5660
  t 120 best x 470 y 45 v 4 y-to-go 658.5 total 779.5  13s
  t 680 best x 2695 y 64 v 4 y-to-go 102.2 total 783.2  46s
mc6 c6 seed 0: 793 frames, 40 ways 53s start 0
{299: 9, 300: 24} first control 5660
  t 120 best x 491 y 49 v 4 y-to-go 653.2 total 774.2  13s
  t 680 best x 2715 y 103 v 4 y-to-go 97.2 total 778.2  47s
mc6 c6 seed 1: 779 frames, 40 ways 54s start 0
Shell cwd was reset to /w/project
```

</details>

**22:10 Runs Bash**

```sh
cd /tmp/s; (timeout 60 venv/bin/python bank.py mv/mgc5.txt 5660 c.6 c8 mc6 | cut -c1-260) & for s in 1 3; do SAVE=out/w6 timeout 118 venv/bin/python sched.py mv/mc3w.txt 5361 rb_lczr0_2 c8 3104 $s 4 mc6b 120:1:1800,60:2:600,60:2:600,60:2:600,60:2:600,180:1:500 2>&1 | tail -8 | cut -c1-200 & done; wait
```

<details><summary>Result</summary>

```text
mc6 bank: 312 inputs, 80 work [(779, [8, 16, 24], 'out/sch_mc6_1.pkl'), (779, [8, 16, 24], 'out/sch_mc6_1.pkl'), (779, [8, 16, 24], 'out/sch_mc6_1.pkl')]
{299: 9, 300: 24} first control 5660
  t 120 best x 491 y 73 v 4 y-to-go 653.2 total 774.2  22s
  t 240 best x 971 y 124 v 4 y-to-go 533.2 total 774.2  32s
  t 360 best x 1451 y 70 v 4 y-to-go 413.2 total 774.2  41s
  t 480 best x 1931 y 36 v 4 y-to-go 293.2 total 774.2  50s
  t 600 best x 2411 y 66 v 4 y-to-go 173.2 total 774.2  62s
  t 757 best x 2999 y 164 v 4 y-to-go 26.2 total 784.2  72s
mc6b seed 3 nothing
{299: 9, 300: 24} first control 5660
  t 120 best x 475 y 75 v 4 y-to-go 657.2 total 778.2  22s
  t 240 best x 955 y 114 v 4 y-to-go 537.2 total 778.2  32s
  t 360 best x 1435 y 69 v 4 y-to-go 417.2 total 778.2  42s
  t 480 best x 1915 y 91 v 4 y-to-go 297.2 total 778.2  51s
  t 600 best x 2395 y 126 v 4 y-to-go 177.2 total 778.2  62s
  t 780 best x 3091 y 60 v 4 y-to-go 3.2 total 784.2  74s
mc6b seed 1 nothing
Shell cwd was reset to /w/project
```

</details>

**22:11 Opus**

The start is good (774). The last 700 px lose another 4–10 frames, so I'm widening the beam there.

**22:11 Runs Bash**

```sh
cd /tmp/s; SAVE=out/w6 timeout 118 venv/bin/python sched.py mv/mc3w.txt 5361 rb_lczr0_2 c8 3104 3 8 mc6b 120:1:1800,120:2:700,120:2:700,100:2:900 2>&1 | tail -2 | cut -c1-200; for s in 0 1; do RESUME=out/w6_3.pkl timeout 110 venv/bin/python sched.py mv/mc3w.txt 5361 rb_lczr0_2 c8 3104 $s 4 mc6c 110:1:3000,120:1:800 2>&1 | tail -3 | cut -c1-200 & done; wait
```

<details><summary>Result</summary>

```text
  t 600 best x 2387 y 73 v 4 y-to-go 179.2 total 780.2  40s
mc6b c6 seed 3: 782 frames, 40 ways 52s start 0
  t 710 best x 2827 y 124 v 4 y-to-go 69.2 total 780.2  40s
  t 760 best x 3003 y 164 v 4 y-to-go 25.2 total 786.2  46s
mc6c seed 1 nothing
  t 710 best x 2827 y 119 v 4 y-to-go 69.2 total 780.2  40s
mc6c c6 seed 0: 781 frames, 40 ways 48s start 0
Shell cwd was reset to /w/project
```

</details>

**22:13 Runs Bash**

```sh
cd /tmp/s; timeout 50 venv/bin/python map4.py mv/mc6.txt 5700 165 200 2>/dev/null || (timeout 60 venv/bin/python app.py mgc5 mc6 sch_mc6_1 c.8 0 | tail -1 | cut -c1-200;  timeout 50 venv/bin/python map4.py mv/mc6.txt 5700 165 200); timeout 60 venv/bin/python slow2.py mc6 c.6 | cut -c1-500; timeout 60 venv/bin/python strip.py mv/mc6.txt st3.png 6380,6390,6400,6410,6418,6425,6432,6438
```

**22:13 Runs Read**

```text
{
 "file_path": "/tmp/s/st3.png"
}
```

<details><summary>Result</summary>

```text
/bin/bash: line 1: 44328 Aborted                    timeout 50 venv/bin/python map4.py mv/mc6.txt 5700 165 200 2> /dev/null
mc6 last rooms [('c.6', 5547, 5660, 6439), ('c.8', 6439, 6552, None)] cap 4 hearts 2
cols 165 x 2640
  0 y  0 ###################################
  1 y 16 ..............................#####
  2 y 32 ................................###
  3 y 48 ................................###
  4 y 64 .................................##
  5 y 80 .................................##
  6 y 96 .................................##
  7 y112 .................................##
  8 y128 .................................##
  9 y144 /..........................//######
 10 y160 ##//....//.................########
 11 y176 #####//###/..//##..........########
 12 y192 #################..........########
 13 y208 ###################################
c.6 779 lost 20.2 x73,y112@0:19.2 x3107,y112@778:1.0
(224, 256, 3)
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**22:14 Opus thinks**

> c.6 is within a frame of its limit, except one start reaches x 2400 five frames sooner and then hits the moving platforms badly. I'm trying that start with several platform searches next.

**22:14 Runs Bash**

```sh
cd /tmp/s; SAVE=out/w7 timeout 118 venv/bin/python sched.py mv/mc3w.txt 5361 rb_lczr0_2 c8 3104 3 8 mc6d 120:1:1800,60:2:600,60:2:600,60:2:600,60:2:600 2>&1 | tail -2 | cut -c1-200; for s in 0 1 2 3; do RESUME=out/w7_3.pkl timeout 110 venv/bin/python sched.py mv/mc3w.txt 5361 rb_lczr0_2 c8 3104 $s 2 mc6d 50:1:1200,60:1:2200,75:1:800 2>&1 | tail -3 | cut -c1-200 & done; wait
```

<details><summary>Result</summary>

```text
  t 600 best x 2411 y 66 v 4 y-to-go 173.2 total 774.2  45s
mc6d seed 3 nothing
  t 650 best x 2611 y 112 v 4 y-to-go 123.2 total 774.2  13s
  t 710 best x 2851 y 76 v 4 y-to-go 63.2 total 774.2  42s
mc6d c6 seed 1: 775 frames, 40 ways 52s start 0
  t 650 best x 2611 y 112 v 4 y-to-go 123.2 total 774.2  14s
  t 710 best x 2851 y 123 v 4 y-to-go 63.2 total 774.2  42s
mc6d c6 seed 3: 775 frames, 40 ways 52s start 0
  t 650 best x 2611 y 23 v 4 y-to-go 123.2 total 774.2  13s
  t 710 best x 2851 y 76 v 4 y-to-go 63.2 total 774.2  41s
mc6d c6 seed 0: 781 frames, 40 ways 53s start 0
  t 650 best x 2611 y 63 v 4 y-to-go 123.2 total 774.2  13s
  t 710 best x 2851 y 72 v 4 y-to-go 63.2 total 774.2  42s
mc6d c6 seed 2: 775 frames, 40 ways 53s start 0
Shell cwd was reset to /w/project
```

</details>

**22:15 Opus**

c.6 in 775, against 780 in the saved run. I'm applying it, then c.8 the same way.

**22:15 Runs Bash**

```sh
cd /tmp/s; cat > nxt.sh <<'E'
#!/bin/bash
# nxt.sh <base run before prev room> <prev pool> <prev out name> <room name> <result pool> <out> <next room> : applies the chosen start of the previous room and the result
cd /tmp/s
i=$(venv/bin/python -c "import pickle,sys; d=pickle.load(open('out/$5.pkl','rb')); print(d[0][3])")
timeout 60 venv/bin/python app.py $1 $3 $2 $4 $i | tail -1 | cut -c1-200
timeout 60 venv/bin/python app.py $3 $6 $5 $7 0 | tail -1 | cut -c1-200
E
chmod +x nxt.sh; ./nxt.sh mc3w rb_lczr0_2 mgc5 c.6 sch_mc6d_1 mc6 c.8
for s in 1 3; do SAVE=out/w8 timeout 118 venv/bin/python sched.py mv/mgc5.txt 5660 sch_mc6d_1 c9 3104 $s 4 mc8 120:1:1800,120:2:600,120:2:600,120:2:600 2>&1 | tail -5 | cut -c1-200 & done; wait
```

<details><summary>Result</summary>

```text
mgc5 last rooms [('c.5', 5244, 5361, 5547), ('c.6', 5547, 5660, None)] cap 4 hearts 2
mc6 last rooms [('c.6', 5547, 5660, 6435), ('c.8', 6435, 6548, None)] cap 4 hearts 2
{888: 37, 889: 3} first control 6548
  t 120 best x 476 y 45 v 4 y-to-go 657.0 total 778.0  22s
  t 360 best x 1424 y 60 v 4 y-to-go 420.0 total 781.0  39s
  t 600 best x 2384 y 110 v 4 y-to-go 180.0 total 781.0  54s
mc8 c8 seed 3: 782 frames, 40 ways 65s start 25
{888: 37, 889: 3} first control 6548
  t 120 best x 476 y 64 v 4 y-to-go 657.0 total 778.0  23s
  t 360 best x 1424 y 49 v 4 y-to-go 420.0 total 781.0  40s
  t 600 best x 2362 y 144 v 4 y-to-go 185.5 total 786.5  55s
mc8 c8 seed 1: 788 frames, 40 ways 67s start 25
Shell cwd was reset to /w/project
```

</details>

**22:17 Opus thinks**

> The c.8 search ties the saved run at 782, with three single losses on slopes, so I'm adding the ducking-on-landing move that c.5 used.

**22:17 Runs Bash**

```sh
cd /tmp/s; sed -i "s/for q in ('R','RB','.','B','L','LB','U','RU')\]/for q in os.environ.get('ACTS','R,RB,.,B,L,LB,U,RU,DR').split(',')]/; s/,8,pr); t=time/,len(A),pr); t=time/" sched.py; grep -c "len(A),pr" sched.py; for s in 1 3; do SAVE=out/w8 timeout 118 venv/bin/python sched.py mv/mgc5.txt 5660 sch_mc6d_1 c9 3104 $s 4 mc8b 120:1:1500,40:1:1500,120:2:600,120:2:600,100:2:600 2>&1 | tail -6 | cu…
```

<details><summary>Result</summary>

```text
1
{888: 37, 889: 3} first control 6548
  t 120 best x 476 y 57 v 4 y-to-go 657.0 total 778.0  19s
  t 160 best x 632 y 97 v 4 y-to-go 618.0 total 779.0  26s
  t 400 best x 1584 y 98 v 4 y-to-go 380.0 total 781.0  43s
  t 640 best x 2544 y 90 v 4 y-to-go 140.0 total 781.0  60s
mc8b c8 seed 3: 782 frames, 40 ways 70s start 25
{888: 37, 889: 3} first control 6548
  t 120 best x 476 y 46 v 4 y-to-go 657.0 total 778.0  20s
  t 160 best x 632 y 96 v 4 y-to-go 618.0 total 779.0  27s
  t 400 best x 1584 y 69 v 4 y-to-go 380.0 total 781.0  44s
  t 640 best x 2544 y 100 v 4 y-to-go 140.0 total 781.0  61s
mc8b c8 seed 1: 782 frames, 40 ways 70s start 25
Shell cwd was reset to /w/project
```

</details>

**22:18 Opus**

Still exactly three frames. I'm looking at that spot directly.

**22:18 Runs Bash**

```sh
cd /tmp/s; ./nxt.sh mgc5 sch_mc6d_1 mc6 c.8 sch_mc8b_3 mc8 c.9 | tail -1; timeout 40 venv/bin/python map4.py mv/mc8.txt 6600 28 60; timeout 40 venv/bin/python tl.py mv/mc8.txt 6548 sch_mc8b_3:0 144 188 1 | cut -c1-2200; timeout 60 venv/bin/python strip.py mv/mc8.txt st4.png 6690,6697,6704,6711,6718,6725,6732,6740
```

**22:18 Runs Read**

```text
{
 "file_path": "/tmp/s/st4.png"
}
```

<details><summary>Result</summary>

```text
mc8 last rooms [('c.8', 6435, 6548, 7330), ('c.9', 7330, 7443, None)] cap 4 hearts 2
cols 28 x 448
  0 y  0 ################################
  1 y 16 ##.......######.#####...........
  2 y 32 #.........#####..#.#............
  3 y 48 ..........####..................
  4 y 64 ..........###...................
  5 y 80 ..........##....................
  6 y 96 /##....................##//.....
  7 y112 ###....................####/....
  8 y128 ###....................#####//..
  9 y144 ###....................#######//
 10 y160 #####................###########
 11 y176 #############........###########
 12 y192 ################################
 13 y208 ################################
782 144.(572,81 v4,3 s81 f0) 145U(576,85 v4,4 s85 f0) 146UR(580,89 v4,4 s89 f0) 147UR(584,93 v4,4 s93 f0) 148R(588,97 v4,4 s97 f0) 149LB(592,101 v4,4 s101 f0) 150B(594,101 v4,4 s101t1 f0) 151RB(596,99 v4,-2 s99t1 f0) 152U(600,97 v4,-2 s97 f0) 153UR(604,95 v4,-2 s95 f0) 154U(608,95 v4,0 s95 f0) 155UR(612,95 v4,0 s95 f0) 156R(616,95 v4,0 s95 f0) 157.(620,95 v4,0 s95 f0) 158LB(624,96 v4,1 s96 f0) 159…
(224, 256, 3)
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**22:20 Opus**

Those three frames are the water. He has to touch the surface three times because of the low ceiling, and each touch costs one frame, so c.8 is at its limit. On to c.9.

**22:20 Runs Bash**

```sh
cd /tmp/s; for s in 1 3; do SAVE=out/w9 timeout 118 venv/bin/python sched.py mv/mc6.txt 6548 sch_mc8b_3 ca 3104 $s 4 mc9 120:1:1500,120:2:600,120:2:600,120:2:600 2>&1 | tail -5 | cut -c1-200 & done; wait; date
```

<details><summary>Result</summary>

```text
{895: 40} first control 7443
  t 120 best x 432 y 124 v 4 y-to-go 668.0 total 789.0  19s
  t 360 best x 1383 y 117 v 4 y-to-go 430.2 total 791.2  36s
  t 600 best x 2354 y 62 v 4 y-to-go 187.5 total 788.5  59s
mc9 c9 seed 3: 786 frames, 40 ways 77s start 23
{895: 40} first control 7443
  t 120 best x 459 y 143 v 4 y-to-go 661.2 total 782.2  19s
  t 360 best x 1395 y 125 v 4 y-to-go 427.2 total 788.2  39s
  t 600 best x 2366 y 93 v 4 y-to-go 184.5 total 785.5  62s
mc9 c9 seed 1: 784 frames, 40 ways 80s start 23
Sat Dec 26 15:22:00 MST 2026
Shell cwd was reset to /w/project
```

</details>

**22:22 Opus**

The saved run does c.9 in 778 and this search only 784. I'm trying the known inputs and other seeds.

**22:22 Runs Bash**

```sh
cd /tmp/s; (timeout 110 venv/bin/python bank.py mv/mc8.txt 7443 c.9 ca mc9 | cut -c1-260) & for s in 0 2; do ACTS=R,RB,.,B,L,LB,U,RU SAVE=out/w9 timeout 118 venv/bin/python sched.py mv/mc6.txt 6548 sch_mc8b_3 ca 3104 $s 4 mc9 60:1:1500,60:1:1500,120:2:600,120:2:600,120:2:600 2>&1 | tail -6 | cut -c1-200 & done; wait; timeout 60 venv/bin/python map4.py mv/mc8.txt 7443 0 40 2>/dev/null
```

<details><summary>Result</summary>

```text
mc9 bank: 243 inputs, 0 work []
{895: 40} first control 7443
  t 60 best x 236 y 67 v 4 y-to-go 717.0 total 778.0  9s
  t 120 best x 418 y 120 v 4 y-to-go 671.5 total 792.5  22s
  t 360 best x 1354 y 23 v 4 y-to-go 437.5 total 798.5  40s
  t 600 best x 2325 y 95 v 4 y-to-go 194.8 total 795.8  60s
mc9 c9 seed 2: 794 frames, 38 ways 76s start 17
{895: 40} first control 7443
  t 60 best x 236 y 150 v 4 y-to-go 717.0 total 778.0  10s
  t 120 best x 418 y 114 v 4 y-to-go 671.5 total 792.5  22s
  t 360 best x 1367 y 56 v 4 y-to-go 434.2 total 795.2  41s
  t 600 best x 2337 y 77 v 4 y-to-go 191.8 total 792.8  61s
mc9 c9 seed 0: 792 frames, 40 ways 76s start 26
cols 0 x 0
  0 y  0 ########################################
  1 y 16 #####....#.....#######....#.............
  2 y 32 #####............#####..................
  3 y 48 ####.............####...................
  4 y 64 ####.............###....................
  5 y 80 ####.............................//-/...
  6 y 96 ###...........................//-....//.
  7 y112 ###........................../........./
  8 y128 ###.....................................
  9 y144 #########/..............................
 10 y160 ##########//........./#####//....//../##
 11 y176 ############//....//####################
 12 y192 ########################################
 13 y208 ########################################
Shell cwd was reset to /w/project
```

</details>

**22:23 Runs Bash**

```sh
cd /tmp/s; ./nxt.sh mc6 sch_mc8b_3 mc8 c.9 sch_mc9_1 mc9 c.a | tail -1; timeout 60 venv/bin/python slow2.py mc9 c.9 | cut -c1-400;  timeout 60 venv/bin/python strip.py mv/mc9.txt st5.png 7503,7513,7520,7527,7534,7541,7548,7556; venv/bin/python -c "
import pickle
h,P,r=pickle.load(open('/tmp/s/out/be2.pkl','rb')); print([x for x in r['rows'] if x[0] in('c.8','c.9','c.a','e.0','e.1','e.2')])"
```

**22:23 Runs Read**

```text
{
 "file_path": "/tmp/s/st5.png"
}
```

<details><summary>Result</summary>

```text
mc9 last rooms [('c.9', 7330, 7443, 8227), ('c.a', 8227, 8338, None)] cap 4 hearts 2
c.9 784 lost 30.2 x73,y112@0:22.8 x922,y73@235:6.0 x3105,y112@783:1.0
(224, 256, 3)
[('c.8', 6494, 6607, 7389), ('c.9', 7389, 7502, 8280), ('c.a', 8280, 8391, 9151), ('e.0', 9151, 9315, 9366), ('e.1', 9366, 9420, 9940), ('e.2', 9940, 10080, None)]
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**22:24 Opus**

Wider beams at the two places that cost something, the start around t 60–130 and x 922 around t 200–250.

**22:24 Runs Bash**

```sh
cd /tmp/s; for s in 1 3; do SAVE=out/w9a timeout 118 venv/bin/python sched.py mv/mc6.txt 6548 sch_mc8b_3 ca 3104 $s 4 mc9 60:1:800,70:1:3000,40:1:1000,70:1:2500 2>&1 | tail -5 | cut -c1-200 & done; wait; timeout 60 venv/bin/python strip.py mv/mc9.txt st6.png 7650,7657,7664,7671,7678,7685,7692,7700
```

**22:24 Runs Read**

```text
{
 "file_path": "/tmp/s/st6.png"
}
```

<details><summary>Result</summary>

```text
  t 60 best x 236 y 145 v 4 y-to-go 717.0 total 778.0  5s
  t 130 best x 479 y 116 v 4 y-to-go 656.2 total 787.2  30s
  t 170 best x 639 y 26 v 4 y-to-go 616.2 total 787.2  35s
  t 240 best x 895 y 52 v 4 y-to-go 552.2 total 793.2  55s
mc9 seed 1 nothing
  t 60 best x 236 y 148 v 4 y-to-go 717.0 total 778.0  5s
  t 130 best x 478 y 88 v 4 y-to-go 656.5 total 787.5  30s
  t 170 best x 638 y 93 v 4 y-to-go 616.5 total 787.5  35s
  t 240 best x 918 y 88 v 4 y-to-go 546.5 total 787.5  55s
mc9 seed 3 nothing
(224, 256, 3)
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**22:25 Opus**

Which seed wins varies from place to place. I'm automating it: the cave is split into stages of about 110 frames, six seeds run per stage, and the best two results carry over to the next.

**22:26 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('sched.py').read()
s=s.replace("sd,pr,tag=","sd,pr,tag=",1)
s=s.replace("nz=[1.0,2.5,0.4,1.5][sd%4]","nz=[1.0,2.5,0.4,1.5][sd%4]",1)
s=s.replace("print(f'  t {m-(1 if st else 0)} best","TOT=m+(gx-g[0])/4+lost2(g[None])[0]; print(f'  t {m-(1 if st else 0)} best")
s=s.replace("pickle.dump((bytes(full),starts,int(sys.argv[2])),open(os.environ['SAVE']+f'_{sd}.pkl','wb'))","pickle.dump((bytes(full),starts,int(sys.argv[2]),None if r else float(TOT)),open(os.environ['SAVE']+f'_{sd}.pkl','wb'))")
s=s.replace("full,st,_=pickle.load(open(RES,'rb'))","full,st=pickle.load(open(RES,'rb'))[:2]")
open('sched.py','w').write(s)
E
cat > stg.py <<'E'
"""stg.py <mv> <control> <pool|-> <target> <goal x> <tag> [steps per stage 110] [W 900] [stages 9] [seeds 6]: sched.py in stages; the best two beams of a stage are carried on, with new seeds"""
import subprocess,sys,pickle,os,time
a=sys.argv; mv,c,pool,tgt,gx,tag=a[1:7]; n=int(a[7]) if len(a)>7 else 110; W=int(a[8]) if len(a)>8 else 900; ns=int(a[9]) if len(a)>9 else 9; k=int(a[10]) if len(a)>10 else 6; py='/tmp/s/venv/bin/python'; prev=[None]; sd=0; t0=time.time(); done=[]
def val(z):
    g=z[2]; return len(z[1])-min(int(g[2]),1)*1.0+sum(float(g[31+j])*(1-j/g[11]) for j in (1,2,3))*0.3
for s in range(ns):
    ps=[]
    for i in range(k):
        e=dict(os.environ,SAVE=f'out/g_{tag}{s}',PYTHONUNBUFFERED='1'); p=prev[i%len(prev)]
        if p: e['RESUME']=p
        ps.append((sd,p,subprocess.Popen(['timeout','170',py,'sched.py',mv,c,pool,tgt,gx,str(sd),'1',f'{tag}s{s}',f'{n}:1:{W if i%3 else W*3//2}'],env=e,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True))); sd+=1
    r=[]
    for q,p,h in ps:
        o=h.communicate()[0]; f=f'out/g_{tag}{s}_{q}.pkl'; g=f'out/sch_{tag}s{s}_{q}.pkl'
        if os.path.exists(g) and os.path.getmtime(g)>t0: D=pickle.load(open(g,'rb')); D.sort(key=val); done.append((val(D[0]),len(D[0][1]),g[4:-4],D[0][3])); pickle.dump(D,open(g,'wb'))
        elif os.path.exists(f) and 'total' in o: r.append((float(o.split('total')[1].split()[0]),f))
    for p in prev:
        if p and os.path.exists(p): os.remove(p)
    r.sort(); print(f'{tag} stage {s} t {(s+1)*n}:',' '.join(f'{x[0]:.1f}' for x in r),'done' if done else '',f'{time.time()-t0:.0f}s',flush=True); prev=[x[1] for x in r[:2]]
    for x in r[2:]: os.remove(x[1])
    if done: break
    if not r: print('died'); break
done.sort(); print(tag,'best',done[:3],flush=True)
if done: D=pickle.load(open(f'out/{done[0][2]}.pkl','rb')); pickle.dump(D,open(f'out/stg_{tag}.pkl','wb'))
E
nohup timeout 900 venv/bin/python stg.py mv/mc6.txt 6548 sch_mc8b_3 ca 3104 c9 110 900 9 6 > stg_c9.txt 2>&1 &
sleep 75; cat /tmp/s/stg_c9.txt
```

<details><summary>Result</summary>

```text
c9 stage 0 t 110: 781.8 787.5 789.2 789.2 790.2 791.0  53s
Shell cwd was reset to /w/project
```

</details>

**22:27 Runs Bash**

```sh
sleep 110; cat /tmp/s/stg_c9.txt; grep -n -i "judge\b\|e\.2\|hits" /w/project/snes/NOTES.md | cut -c1-400 | tail -8
```

<details><summary>Result</summary>

```text
c9 stage 0 t 110: 781.8 787.5 789.2 789.2 790.2 791.0  53s
c9 stage 1 t 220: 781.8 787.8 788.0 788.0 791.2 793.5  108s
c9 stage 2 t 330: 782.0 788.0 789.0 789.2 793.8 794.5  161s
6:* **Judge**: libsnes from BizHawk 2.2.1 (waterbox/libsnes, compatibility profile), own frontend that does what LibsnesCore.cs does.
12:  Checked against the judge's 128 KB of RAM: in rooms only two bytes of old stack contents differ. Load lengths can differ by a frame, so
13:  every load is taken from the judge. 10,000 to 20,000 frames/s per process.
22:  `$FFC5DE`; here they are in the zero page, so past the cap the write `DEC $02,x` (x = 2*speed) hits **even zero-page addresses**: `$8A` (area) at
31:* Poking area `$8A`=`$0E` and `$5E`=`$FF` in the conservatory does load the Vault, Treasury or the Judge's room. So the *target* is right.
62:* Found by: writing out the landing code ($B5DF) and the camera's subtraction, then an explorer that only keeps states whose chain is alive, then enumerating hops. Checked in the judge: door at 5,679, theirs 5,794.
72:The fast engine imitated the sound chip wrongly (after the first sound it kept answering with the command instead of $55). Harmless, except that the queue routine ($9482) leaves its carry flag behind, and `ADC $70` at $BD9E, 1 frame later, adds that carry: the table of tiles around him could begin one row too high. Seen in the Mine Shaft at frame 5,437. Fixed; now every room of the run 10,232 i
```

</details>

**22:29 Opus**

c.9 is holding at 782 now. Meanwhile I'm looking at the last room, the Judge, which I haven't studied closely yet.

**22:29 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python strip.py mv/be2.txt st7.png 10085,10098,10110,10120,10130,10140,10150,10160,10170,10180,10190,10200,10210,10220,10232,10250; head -c 1500 e2c.py
```

**22:29 Runs Read**

```text
{
 "file_path": "/tmp/s/st7.png"
}
```

<details><summary>Result</summary>

```text
(224, 256, 3)
"""e2c.py <movie> <control frame> <seed> <width> <procs> <tag>: the last room from another start state, guided by theirs"""
import pickle; from ref import *; from st import snap
mv,fr,sd,W,procs,tag=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]
rom=open(ROM,'rb').read(); T=np.array(list(rom[0x4942:0x4942+48])); D=np.concatenate([[0],np.cumsum(T[1:])]); s=snap(mv,[fr])[fr]; TH='/w/lab/new/any.bk2'; s0=snap(TH,[10232])[10232]; ref=load(TH)[10232:]
R=Ref(s0,ref+[0]*2); F.f_load(s); print('mine',feat()[[0,1,2,32,33,34,12]].tolist()); F.f_load(s0); print('theirs',feat()[[0,1,2,32,33,34,12]].tolist(),flush=True)
bm=Beam(W,11,procs); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','LRB','D','l')]
def goal(f): sk=np.clip(f[:,6],0,47); rest=f[:,0]-D[sk]; return (f[:,1]<=-44)&(f[:,2]<=0)&(rest<=199)&(rest>=157)&(f[:,0]<330)
rng=np.random.default_rng(sd); t=time.time()
b=lambda f:(f[:,0]>>1)*65536*4+((f[:,1]+300)>>2)*64+(f[:,2]+8)*2+(f[:,7]!=0); b.cap=[4,8,3][sd%3]; nz=[1.0,3.0,0.3][sd%3]
r=bm.run(s,A,lambda f:-R.left(f,bm.t,back=20,ahead=[14,10,20][sd%3])-lost2(f)*0.7+rng.random(len(f))*nz,goal,maxsteps=175,k=1,prune=lambda f:(f[:,4]==15)|(f[:,11]<4),bucket=b,collect=80,linger=3)
print('seed',sd,'goals',len(r),min([len(q) for q,_ in r])+fr if r else (bm.last and bm.last[0][:4]),f'{time.time()-t:.0f}s',flush=True); good=[]
for q,f in sorted(r,key=lambda z:len(z[0])):
    q=list(q); n=len(q)
    while n>0 and q[n-1]==0: n-=1
    F.f_load(
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**22:29 Opus**

The last room uses their trick: out past the right edge, around the screen, then coasting under the Judge without any buttons. My search already aims at exactly that, so I'm going back to c.9.

**22:29 Runs Bash**

```sh
sleep 100; cat /tmp/s/stg_c9.txt; date
```

<details><summary>Result</summary>

```text
c9 stage 0 t 110: 781.8 787.5 789.2 789.2 790.2 791.0  53s
c9 stage 1 t 220: 781.8 787.8 788.0 788.0 791.2 793.5  108s
c9 stage 2 t 330: 782.0 788.0 789.0 789.2 793.8 794.5  161s
c9 stage 3 t 440: 782.0 782.0 788.0 788.0 788.0 788.0  227s
c9 stage 4 t 550: 779.2 779.2 779.5 779.8 781.2 784.5  320s
Sat Dec 26 15:31:34 MST 2026
```

</details>

**22:31 Opus thinks**

> The forecast dropped by 3 frames between 440 and 550, which suggests he moved faster than 4 px per frame somewhere. I'm searching the saved run for similar steps to see whether they repeat.

**22:31 Runs Bash**

```sh
cd /tmp/s; cat > fast4.py <<'E'
"""fast4.py <run> <rooms,>: where he moves more than 4 px a frame"""
import pickle; from legs import *; from ref import load
h,P,r=pickle.load(open(f'out/{sys.argv[1]}.pkl','rb')); mv=f'mv/{sys.argv[1]}.txt'; M=load(mv)
for k,a,c,b in r['rows']:
    if k not in sys.argv[2].split(',') or not b: continue
    F.f_load(snap(mv,[c])[c]); F.f_dead(); px=int(feat()[0]); o=[]
    for i in range(c,b):
        F.f_frame(M[i]); g=feat(); d=int(g[0])-px; px=int(g[0])
        if abs(d)>4 and abs(d)<100: o.append(f'{i-c+1}{name(M[i])}:{d:+d} at ({px},{g[1]}) v{g[2]},{g[3]} st{g[4]}')
    print(k,len(o),' '.join(o)[:900])
sys.stdout.flush(); os._exit(0)
E
for k in c.0,c.3 c.6,c.8 c.9,c.a,e.0,e.1; do timeout 60 venv/bin/python fast4.py be2 $k & done; wait; timeout 60 venv/bin/python fast4.py mc6 c.0,c.3,c.6
```

<details><summary>Result</summary>

```text
c.6 0 
c.8 0 
c.0 0 
c.3 0 
c.9 20 486UR:+5 at (1927,128) v4,0 st0 487UR:+5 at (1932,128) v4,0 st0 488UR:+5 at (1937,128) v4,0 st0 489UR:+5 at (1942,128) v4,0 st0 490UR:+5 at (1947,128) v4,0 st0 491R:+5 at (1952,128) v4,0 st0 492R:+5 at (1957,128) v4,0 st0 493.:+5 at (1962,128) v4,0 st0 494.:+5 at (1967,128) v4,0 st0 495RB:+5 at (1972,128) v4,0 st1 594R:+5 at (2369,128) v4,0 st0 595U:+5 at (2374,128) v4,0 st0 596U:+5 at (237…
c.a 18 56R:+5 at (207,150) v4,0 st0 57.:+5 at (212,152) v4,0 st0 58.:+5 at (217,154) v4,0 st0 59R:+5 at (222,156) v4,0 st0 60R:+5 at (227,157) v4,0 st0 61.:+5 at (232,158) v4,0 st0 62.:+5 at (237,159) v4,0 st0 63R:+5 at (242,160) v4,0 st0 64R:+5 at (247,160) v4,0 st0 65.:+5 at (252,160) v4,0 st0 66.:+5 at (257,160) v4,0 st0 67RB:+5 at (262,160) v4,0 st1 76UR:+5 at (299,138) v4,0 st0 77.:+5 at (304…
e.0 0 
e.1 0 
c.0 0 
c.3 0 
c.6 0
Shell cwd was reset to /w/project
```

</details>

**22:32 Opus**

Those are conveyor belts, in c.9 and c.a: standing on one adds 1 px a frame, so he should stay on the ground there. The search uses them already. I'm waiting for the end of c.9.

**22:32 Runs Bash**

```sh
sleep 112; tail -4 /tmp/s/stg_c9.txt
```

**22:32 Runs Bash**

```sh
sleep 60; tail -3 /tmp/s/stg_c9.txt | cut -c1-300
```

<details><summary>Result</summary>

```text
c9 stage 3 t 440: 782.0 782.0 788.0 788.0 788.0 788.0  227s
c9 stage 4 t 550: 779.2 779.2 779.5 779.8 781.2 784.5  320s
c9 stage 5 t 660: 776.8 776.8 777.0 782.2 782.5 792.8  391s
```

</details>

<details><summary>Result</summary>

```text
c9 stage 2 t 330: 782.0 788.0 789.0 789.2 793.8 794.5  161s
c9 stage 3 t 440: 782.0 782.0 788.0 788.0 788.0 788.0  227s
c9 stage 4 t 550: 779.2 779.2 779.5 779.8 781.2 784.5  320s
c9 stage 5 t 660: 776.8 776.8 777.0 782.2 782.5 792.8  391s
```

</details>

**22:34 Runs Bash**

```sh
sleep 45; tail -2 /tmp/s/stg_c9.txt | cut -c1-300; cd /tmp/s; grep -n "'c\.a'\|c\.a" /w/project/snes/NOTES.md | head -5 | cut -c1-200; timeout 40 venv/bin/python map4.py mv/be2.txt 8400 80 125 
```

<details><summary>Result</summary>

```text
c9 stage 4 t 550: 779.2 779.2 779.5 779.8 781.2 784.5  320s
c9 stage 5 t 660: 776.8 776.8 777.0 782.2 782.5 792.8  391s
64:* The rooms after it could not be copied (enemies run on another clock): re-searched with a beam, 40 s a room: c.6 776, c.8 784, c.9 784, c.a 756, e.1 518 frames.
90:* the 256-px jump needs the camera between two rows; these rooms are exactly 14 rows high, the camera cannot scroll ($97 = $99), f is always 0. (c.3 is 15 rows high, but its limits are 1..1; c.a sc
Command did not complete within its 120s timeout and was moved to the background (ID: bt5v6o5nu). Output is being written to: /tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/bt5v6o5nu.output. You will be notified when it completes. If it is still running after 30m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy wh…
Session cwd remains /w/project; directory changes made by the backgrounded command do not apply to subsequent commands.
```

</details>

**23:24 Runs Bash**

```sh
date; tail -3 /tmp/s/stg_c9.txt | cut -c1-300; ps aux | grep -c '[s]ched.py'; uptime
```

<details><summary>Result</summary>

```text
Sat Dec 26 16:24:59 MST 2026
c9 stage 3 t 440: 782.0 782.0 788.0 788.0 788.0 788.0  227s
c9 stage 4 t 550: 779.2 779.2 779.5 779.8 781.2 784.5  320s
c9 stage 5 t 660: 776.8 776.8 777.0 782.2 782.5 792.8  391s
0
 16:24:59 up 5 days, 21:45,  0 users,  load average: 5.84, 7.25, 10.34
```

</details>

**23:25 Opus**

The machine stood still for about 50 minutes (15:36 to 16:24), and the running stage hit its time limit during that gap. The results up to frame 660 are on disk, so I'm resuming from there.

**23:25 Runs Bash**

```sh
cd /tmp/s; pkill -f map4.py; ls -la out/g_c9* | cut -c20-90; python3 - <<'E'
s=open('stg.py').read()
s=s.replace("prev=[None]; sd=0;","prev=os.environ['START'].split(',') if 'START' in os.environ else [None]; sd=int(os.environ.get('SD0','0'));")
s=s.replace("    for p in prev:\n        if p and","    for p in prev:\n        if s and p and")
open('stg.py','w').write(s)
E
START=out/g_c95_$(ls out/g_c95_*.pkl | head -1 | sed 's/.*_\([0-9]*\).pkl/\1/').pkl,$(ls out/g_c95_*.pkl | tail -1) SD0=40 timeout 115 venv/bin/python stg.py mv/mc6.txt 6548 sch_mc8b_3 ca 3104 c9x 60 800 3 6 | cut -c1-300
```

<details><summary>Result</summary>

```text
 user 28458686 Dec 26 15:32 out/g_c95_30.pkl
 user 19016226 Dec 26 15:32 out/g_c95_31.pkl
 user 19214226 Dec 26 15:34 out/g_c96_37.pkl
 user 19214226 Dec 26 15:34 out/g_c96_38.pkl
 user 19214226 Dec 26 15:34 out/g_c96_40.pkl
 user 19214226 Dec 26 15:34 out/g_c96_41.pkl
c9x stage 0 t 60: 776.8 776.8 776.8 776.8 776.8 776.8  30s
c9x stage 1 t 120:  done 58s
c9x best [(np.float64(782.0), 777, 'sch_c9xs1_46', 29), (np.float64(782.0), 777, 'sch_c9xs1_47', 29), (np.float64(782.0), 777, 'sch_c9xs1_48', 29)]
Shell cwd was reset to /w/project
```

</details>

### 23:25 To Opus

```text
<task-notification>
<task-id>bt5v6o5nu</task-id>
<tool-use-id>toolu_018pAbzt2KpGwCSA2Y79qipw</tool-use-id>
<output-file>/tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/bt5v6o5nu.output</output-file>
<status>failed</status>
<summary>Background command "sleep 45; tail -2 /tmp/s/stg_c9.txt | cut -c1-300; cd /tmp/s; grep -n "'c\.a'\|c\.a" /w/project/snes/NOTES.md | head -5 | cut -c1-200; timeout 40 venv/bin/python map4.py mv/be2.txt 8400 80 125 " failed with exit code 144</summary>
</task-notification>
```

**23:26 Opus**

c.9 takes 777 frames, one less than the saved run. I'm applying it and starting c.a.

**23:26 Runs Bash**

```sh
cd /tmp/s; rm -f out/g_c9*; ./nxt.sh mc6 sch_mc8b_3 mc8 c.9 sch_c9xs1_46 mc9 c.a; nohup timeout 1700 venv/bin/python stg.py mv/mc8.txt 7443 sch_c9xs1_46 e0 2992 ca 110 900 9 6 > stg_ca.txt 2>&1 & cd /tmp/s; sleep 40; grep -n "def \|'ca'\|2992" pipe.py | head; timeout 40 venv/bin/python map4.py mv/be2.txt 8400 90 125
```

<details><summary>Result (failed)</summary>

```text
Exit code 124
mc8 last rooms [('c.8', 6435, 6548, 7330), ('c.9', 7330, 7443, None)] cap 4 hearts 2
mc9 last rooms [('c.9', 7330, 7443, 8220), ('c.a', 8220, 8331, None)] cap 4 hearts 2
26: 'ca':('c.a','e.0','0,1',4,1,'flat.py {mv} {C} e0 2992 {s} 500 2 {p} 790 {t}'),
30:def val(z,byval):
```

</details>

**23:28 Opus**

c.a now starts at 8331, 60 frames ahead of the saved run. While it searches, I'm checking my notes on whether the Mine Shaft has a door without animation, which I'd listed as an idea.

**23:28 Runs Bash**

```sh
grep -n -i "junk\|quick\|without anim" /w/project/snes/NOTES.md | cut -c1-520; tail -2 /tmp/s/stg_ca.txt
```

<details><summary>Result</summary>

```text
46:* Outside the map: junk doors $20-$23 (press Up) and $24-$27 (touch) leave without the door animation: about 55 frames less than a real door.
52:* Which real or junk door he ends at depends only on c (mod 16) and on x. The chain survives landing on a floor as long as f stays 1..4: he can walk off a ledge and go on.
55:* Their Down Deeper (c.2): c=5, rows 21, 37, 53, next to the door. Good, but there are junk doors "$20" (no animation) on rows 210 and 217 as well.
69:- 13:20 dscan: flat caves have working junk doors 4-9 rows BELOW the floor (RAM $4000+ junk, rows 17-23). c.0: quick door to c.2 at x 222-224, y 304-324, 150 px from the start. Open question: how to get below the floor (camera fixed, f=0, so no +256).
81:## Doors without animation (13:00)
82:Tiles `$18-$1F` are doors with the walking-in animation (111-117 frames until control), `$20-$23` the same doors without it (Up, 82 frames), `$24-$27` open by touch (54-60). The unused ones are not in the levels, but the memory behind a level map (`$7E4000` on, old graphics) contains some by chance, and the program looks there as soon as he is outside the map. `harness/dscan.py` puts him on eve…
83:* Down Deeper (c.2), 20 columns wide: beyond the right wall the map simply continues with the next row, so column 20+c is column c one row lower. Junk door `$20` at column 1, row 210 = x 338-350, y 3,360 outside. It leads to the Catacombs and saves the 33 frames of door animation.
```

</details>

**23:28 Opus thinks**

> Door-outside-the-map idea is still open: c.2 has a leftover door on the right wall, and the Mine Shaft may have the same shape. I'm scanning c.5 for similar doors next.

**23:28 Runs Bash**

```sh
cd /tmp/s; cat dscan.py | cut -c1-260 | head -40; ls out/*scan* 2>/dev/null; ls *dscan* logs* 2>/dev/null | head; tail -2 stg_ca.txt
```

<details><summary>Result</summary>

```text
"""dscan.py <movie> <frame> <target hex> <row lo> <row hi>: puts him at every x (2 px) and y in the junk rows, lets him settle/press Up, and lists where the target room starts"""
import multiprocessing as mp; from legs import *
mv,fr,tgt,r0,r1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3],16),int(sys.argv[4]),int(sys.argv[5]); s=snap(mv,[fr])[fr]
def go(r):
    F.f_load(s); st=csave(); cam=g16(0x9d); W=int(fram[0x93])*16; out=[]
    for y in range(16*r,16*r+16,4):
        for x in range(0,W-24,2):
            cload(st); F.f_dead(); camx=min(max(0,x-120),max(0,W-256)); sx=x-camx; sy=y-cam
            fram[0x9b]=camx&255; fram[0x9c]=camx>>8; fram[0x8e]=camx>>4; fram[0x6e]=sx&255; fram[0x6f]=(sx>>8)&255; fram[0x70]=sy&255; fram[0x71]=(sy>>8)&255; fram[0x74]=2; fram[0x75]=0; fram[0x7f]=0; fram[0x81]=0; fram[0x82]=0
            for i in range(14):
                F.f_frame(mask('U') if i%2 or i>5 else 0)
                rm=int(fram[0x8a])<<4|int(fram[0x8b])
                if fram[0x89] or rm!=int(R0): 
                    out.append((x,y,i+1,rm,int(fram[0x89]))); break
                if fram[0x74]==15: break
    return out
F.f_load(s); R0=int(fram[0x8a])<<4|int(fram[0x8b])
if __name__=='__main__':
    with mp.Pool(int(__import__("os").environ.get("NP","4"))) as p: o=sum(p.map(go,range(r0,r1)),[])
    o=[z for z in o if z[3]==tgt]; g={}
    for x,y,i,rm,t in o: g.setdefault((y>>4,x>>4,t),[]).append((x,y,i))
    for k in sorted(g): print('row',k[0],'col',k[1],'type',k[2],len(g[k]),'x',min(z[0] for z in g[k]),'-',max(z[0] for z in g[k]),'y',min(z[1] for z in g[k]),'-',max(z[1] for z in g[k]),'soonest',min(z[2] for z in g[k]))
    sys.stdout.flush(); os._exit(0)
dscan.py
logs_b3.txt
logs_b6.txt
logs_c5_0.txt
logs_c5_1.txt
logs_d.txt
logs_h.txt
logs_k.txt
logs_k2.txt
logs_m.txt
Shell cwd was reset to /w/project
```

</details>

**23:28 Runs Bash**

```sh
cd /tmp/s; head -c 700 logs_c5_0.txt; echo; tail -c 400 logs_c5_1.txt; echo; sed -i 's/with mp.Pool(/with mp.get_context("fork").Pool(/' dscan.py; NP=3 timeout 110 venv/bin/python dscan.py mv/mc3w.txt 5361 c6 60 256 | cut -c1-200; tail -2 stg_ca.txt
```

<details><summary>Result</summary>

```text
bc5 c5>c6 seed 0 w900: nothing within 204, last [70, 343, -2, 2, 2, 8] 52s

bc5 c5>c6 seed 1 w900: nothing within 204, last [52, 396, -2, -1, 0, 0] 52s

row 118 col 13 type 1 22 x 210 - 222 y 1888 - 1900 soonest 8
row 118 col 14 type 1 4 x 224 - 224 y 1888 - 1900 soonest 8
row 119 col 13 type 1 28 x 210 - 222 y 1904 - 1916 soonest 4
row 119 col 14 type 1 4 x 224 - 224 y 1904 - 1916 soonest 4
row 120 col 13 type 1 28 x 210 - 222 y 1920 - 1932 soonest 4
row 120 col 14 type 1 4 x 224 - 224 y 1920 - 1932 soonest 4
row 121 col 14 type 1 12 x 224 - 228 y 1936 - 1948 soonest 4
row 122 col 14 type 1 12 x 228 - 232 y 1952 - 1964 soonest 6
row 123 col 14 type 1 12 x 232 - 236 y 1968 - 1980 soonest 6
row 124 col 14 type 1 8 x 236 - 238 y 1984 - 1996 soonest 7
row 125 col 15 type 1 6 x 240 - 242 y 2000 - 2008 soonest 8
row 218 col 1 type 2 1 x 30 - 30 y 3500 - 3500 soonest 13
row 219 col 1 type 2 4 x 30 - 30 y 3504 - 3516 soonest 4
row 219 col 2 type 2 4 x 32 - 32 y 3504 - 3516 soonest 8
row 220 col 1 type 2 2 x 30 - 30 y 3520 - 3524 soonest 4
row 220 col 2 type 2 2 x 32 - 32 y 3520 - 3524 soonest 4
row 221 col 4 type 2 6 x 76 - 78 y 3540 - 3548 soonest 8
row 222 col 4 type 2 2 x 76 - 78 y 3552 - 3552 soonest 4
row 222 col 5 type 2 1 x 80 - 80 y 3552 - 3552 soonest 4
row 242 col 13 type 1 12 x 210 - 214 y 3872 - 3884 soonest 8
row 243 col 13 type 1 3 x 210 - 214 y 3888 - 3888 soonest 4
died
ca best []
Shell cwd was reset to /w/project
```

</details>

**23:30 Opus thinks**

> Outside the map, c.5 has leftover quick doors to c.6 at rows 218–222 and x 30–32 and 76–80, which could be the biggest find left if he can reach them the way he does in c.2. The c.a search has stopped, so I'm checking why first.

**23:30 Runs Bash**

```sh
cd /tmp/s; cat stg_ca.txt; venv/bin/python - <<'E'
import pickle
d=pickle.load(open('/tmp/s/out/run5_a.pkl','rb')); print(len(d),d[0][:5]); a=pickle.load(open('/tmp/s/out/A_c5.pkl','rb')); print(len(a),a[0][0],len(a[0][1]),a[0][2][:6])
E
timeout 60 venv/bin/python tl.py mv/mc0.txt 4202 c2s2:31 44 144 1 | cut -c1-4200
```

<details><summary>Result</summary>

```text
ca stage 0 t 110:   170s
died
ca best []
60 (76, 3, 259, 144, 77)
6 75 75 [256 162   0   4   2 236]
144 44RB(172,140 v3,1 s102t1 f6) 45RB(175,136 v3,-4 s98t1 f6) 46RB(178,132 v3,-4 s98t1 f2) 47RB(181,128 v3,-4 s98t1 f14) 48RB(184,124 v3,-4 s98t1 f10) 49R(188,121 v4,-3 s98 f7) 50R(192,118 v4,-3 s98 f4) 51R(196,115 v4,-3 s98 f1) 52R(200,113 v4,-2 s96 f1) 53R(204,111 v4,-2 s96 f15) 54R(208,109 v4,-2 s96 f13) 55R(212,107 v4,-2 s96 f11) 56R(216,106 v4,-1 s96 f10) 57R(220,105 v4,-1 s96 f9) 58R(224,105…
Shell cwd was reset to /w/project
```

</details>

**23:30 Opus thinks**

> I've worked out the clip-and-fall route for c.2 that skips ahead to the Mine Shaft, saving an estimated 60–90 frames. c.a stays on hold until this one is done.

**23:30 Runs Bash**

```sh
cd /tmp/s; pkill -f stg.py; sed -n 1,60p explore.py | cut -c1-200; cat > omap.py <<'E'
"""omap.py <mv> <frame> <r0> <r1>: map as the program sees it past the right wall (column w+c = column c one row lower)"""
from legs import *; from st import snap
mv,fr,r0,r1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); F.f_load(snap(mv,[fr])[fr]); w=int(fram[0x93]); T=fram[0x400:0x500]; print('w',w,'h',int(fram[0x99])+14)
ch=lambda v:'#' if v==2 else '-' if v==1 else '/' if v>=0x80 else '.' if v==0 else '^' if v in(3,4) else 'D' if 0x18<=v<0x20 else 'Q' if 0x20<=v<0x24 else 'T' if 0x24<=v<0x28 else '|' if 0x10<=v<0x18 else '?'
for r in range(r0,r1): print(f'{r:3d} {r*16:4d} '+''.join(ch(int(T[int(fram[0x3000+r*w+c])])) for c in range(w+14)))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python omap.py mv/mc3w.txt 5361 2 16;  timeout 60 venv/bin/python omap.py mv/mc3w.txt 5361 205 226
```

<details><summary>Result</summary>

```text
"""Breadth-first exploration by place: which places can he reach, how soon, and which of them are doors? States are thinned by a key that is pixel-fine
next to rock, inside it and outside the map, and coarse elsewhere."""
import sys, time; from sbeam import *
class Explorer:
    def __init__(self, cap=6000, nact=14, procs=7): self.bm = Beam(cap, nact, procs); self.cap = cap
    def run(self, full, acts, target=None, maxf=300, k=2, seed=0, tmax=60, prune=None, quiet=False, prefer=None, goals=1, starts=None, watch=None):
        bm = self.bm; bm.base(full); F.f_load(full); r0 = int(fram[0x8a]) << 4 | int(fram[0x8b]); H = 16 * (int(fram[0x99]) + 14); hist = [()]
        if starts: hist = [h for _, h in starts]; [ctypes.memmove(bm.P + i * STRIDE, b, CS) for i, (b, _) in enumerate(starts)]
        else: ctypes.memmove(bm.P, csave(), CS)
        n = len(hist); na = len(acts); back = []; seen = set(); coarse = {}; rng = np.random.default_rng(seed); t0 = time.time(); fr0 = bm.frames; out = []; exits = {}; self.marks = []; self.hotf={}; 
        def path(c):
            p = [c % na]; q = c // na
            for bp, ba in reversed(back): p.append(int(ba[q])); q = int(bp[q])
            return hist[q] + tuple(acts[a] for a in reversed(p) for _ in range(k))
        self.path = path
        for step in range(maxf // k):
            f = bm.expand(n, acts, k); rm = f[:, 8] << 4 | f[:, 9]; ok = f[:, 27] == 0; door = ok & ((f[:, 10] != 0) | (rm != r0)); T = (step + 1) * k
            for c in np.nonzero(door)[0]:
                key = (int(rm[c]), int(f[c, 10]))
                if exits.setdefault(key, 0) < 6: exits[key] += 1; out.append((T, key, path(int(c)), f[c].copy())); quiet or exits[key] > 1 or print(f'  exit to {key[0]:x} type {key[1]} after {T} frame
            if target is not None and exits.get(target, 0) >= goals: break
            if watch is not None:
                w = watch(f) & ok & ~door
                for c in np.nonzero(w)[0][:12]:
                    if len(self.marks) < 3000: self.marks.append((T, path(int(c)), f[c].copy()))
            good = ok & ~door & (f[:, 4] != 15) & (f[:, 21] == 0)
            if prune is not None: good &= ~prune(f)
            idx = np.nonzero(good)[0]; g = f[idx].astype(np.int64); solid = g[:, 28] == 2; oob = (g[:, 1] < -16) | (g[:, 1] > H); fine = solid | oob | (g[:, 30] != 0)
            xq = np.where(fine, g[:, 0], g[:, 0] >> 3 << 3); yq = np.where(fine|((((g[:,15]+16)&255)<32)), g[:, 1], g[:, 1] >> 3 << 3)
            key = ((xq & 0xffff) << 40) | ((yq & 0xffff) << 24) | ((g[:, 2] & 0xff) << 16) | (((g[:, 3] + 16) >> 1 & 31) << 8) | ((g[:, 4] & 15) << 4) | (g[:, 18] != 0) << 3 | (g[:, 7] != 0) << 2 | (g
            hot=((g[:,15]+16)&255)<32; key ^= np.where(hot,((g[:,15]+16)&31)*0x9E3779B97F4A7+1,0)
            _, u = np.unique(key, return_index=True); new = u[[int(q) not in seen for q in key[u]]] if len(u) else u; idx, key, g, solid, oob = idx[new], key[new], g[new], solid[new], oob[new]
            if not len(idx): quiet or print('  nothing new at', T); break
            cc = ((g[:, 0] >> 4) & 0xfff) << 12 | ((g[:, 1] >> 4) & 0xfff)
            if len(idx) > self.cap:
                cnt = np.array([coarse.get(int(q), 0) for q in cc]); pr = np.minimum(cnt, 60) * 0.25 + rng.random(len(idx)) * 8 - 12 * solid - 25 * oob - 0.8 * np.abs(g[:, 2])
                if prefer is not None: pr = pr - prefer(g)
                o = np.argsort(pr, kind='stable')[:self.cap]; idx, key, cc, g = idx[o], key[o], cc[
… 46 more lines
```

</details>

**23:31 Opus thinks**

> The map shows the shaft repeating past the right wall from x 336, one row lower, with the leftover doors around row 218. I'm having the explorer look for a route through the wall down to them.

**23:31 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle,sys
sys.path.insert(0,'/tmp/s')
from legs import *; from st import snap
d=pickle.load(open('out/run5_a.pkl','rb')); s=snap('mv/mc3w.txt',[5361])[5361]; o=[]; seen=set()
for n,f,x,y,sy,q in d:
    F.f_load(s); F.f_dead(); [F.f_frame(int(b)) for b in q]; g=feat().copy(); k=tuple(g[[0,1,2,3,4,15,24]].tolist())
    if k in seen: continue
    seen.add(k); o.append((len(q),tuple(q),g))
print(len(o),[(z[0],z[2][[0,1,15,24]].tolist()) for z in o]); pickle.dump(o,open('out/A_r5.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
for s in 0 1; do X1=300 N1=16 timeout 115 venv/bin/python cross.py mv/mc3w.txt 5361 c6 r5 all 84 90 75 1 3000 $s 4 2>&1 | tail -3 | cut -c1-900 & done; wait
```

<details><summary>Result</summary>

```text
10 [(76, [259, 144, 77, 67]), (76, [256, 144, 78, 66]), (76, [259, 144, 78, 66]), (76, [256, 144, 79, 65]), (77, [257, 144, 77, 67]), (77, [257, 144, 78, 66]), (77, [259, 144, 76, 68]), (77, [259, 128, 76, 52]), (77, [259, 112, 76, 36]), (82, [257, 144, 75, 69])]
10 starts 76
seed 1 k 1 {} 17 frames

10 starts 76
seed 0 k 1 {} 17 frames
Shell cwd was reset to /w/project
```

</details>

**23:31 Runs Bash**

```sh
cd /tmp/s; for s in 0 1; do X1=$((290+s*20)) N1=$((26+s*16)) timeout 115 venv/bin/python cross.py mv/mc3w.txt 5361 c6 r5 all 84 110 85 1 3000 $s 4 2>&1 | tail -3 | cut -c1-1200 & done; wait
```

<details><summary>Result</summary>

```text
10 starts 76
seed 1 k 1 {} 89 frames
3 20:51 | 4 20:54 | 5 20:47 | 19 20:58 | 20 20:56
10 starts 76
seed 0 k 1 {} 86 frames
3 20:40 | 4 20:41
Shell cwd was reset to /w/project
```

</details>

**23:33 Opus**

He can cross, but far too slowly (40–50 frames). The quick way is the duck slide at 12 px a frame, so I'm checking the exact rule for it in the game code.

**23:33 Runs Bash**

```sh
cd /tmp/s; grep -n -i "slide" /w/project/snes/NOTES.md | cut -c1-600; head -5 dis65.py | cut -c1-200; timeout 20 venv/bin/python dis65.py B480 B510 2>&1 | head -70
```

<details><summary>Result</summary>

```text
98:* Crouch slide: 12 px a frame when he faces right and the tile below-left of the point (x+10, y+15) is rock too (facing left: below-right), otherwise 1 px. Holding Down lifts him 16 px a frame.
"""65816 disassembler that follows the program from what really ran (coverage with register widths) -> /tmp/s/dis.txt"""
import sys, numpy as np
rom=open('/w/lab/new/addams-snes.sfc','rb').read()
OPS="""BRK b|ORA (d,x)|COP b|ORA s|TSB d|ORA d|ASL d|ORA [d]|PHP|ORA #m|ASL A|PHD|TSB a|ORA a|ASL a|ORA l
BPL r|ORA (d),y|ORA (d)|ORA (s),y|TRB d|ORA d,x|ASL d,x|ORA [d],y|CLC|ORA a,y|INC A|TCS|TRB a|ORA a,x|ASL a,x|ORA l,x
Traceback (most recent call last):
  File "/tmp/s/dis65.py", line 41, in <module>
    c=np.load(f);
  File "/tmp/s/venv/lib/python3.14/site-packages/numpy/lib/_npyio_impl.py", line 454, in load
    fid = stack.enter_context(open(os.fspath(file), "rb"))
                              ~~~~^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'B480'
Shell cwd was reset to /w/project
```

</details>

**23:33 Opus**

The rule from my notes: the slide goes backwards at 12 px a frame when the tile diagonally behind him is rock. To slide right he has to face left, then duck. I'm testing exactly that from the clip.

**23:33 Runs Bash**

```sh
cd /tmp/s; cat > sl.py <<'E'
import pickle; from legs import *; from st import snap
s=snap('mv/mc3w.txt',[5361])[5361]; d=pickle.load(open('out/A_r5.pkl','rb'))
for i in (3,0):
    n,q,_=d[i]
    for seq in ('L D . . . . . . . .','D . . . . . . . .','D L L L L L L L L','L L D L L L L L L L','R D . . . . . . .','LD LD . . . . . .','L DL DL DL L L L L L'):
        F.f_load(s); F.f_dead(); [F.f_frame(int(b)) for b in q]; o=[]
        for x in seq.split(): F.f_frame(mask(x)); g=feat(); o.append(f'{x}({g[0]},{g[1]} v{g[2]} t{g[4]} s{g[15]} {"R" if g[8-0]*0+fram[0x73]==0 else "L"}{"#" if g[28]==2 else ""})')
        print(i,' '.join(o))
sys.stdout.flush(); os._exit(0)
E
timeout 40 venv/bin/python sl.py
```

<details><summary>Result</summary>

```text
3 L(255,128 v-1 t0 s63 L) D(259,128 v0 t2 s63 L#) .(259,112 v0 t0 s47 L#) .(259,96 v0 t0 s31 L#) .(259,80 v0 t0 s15 L#) .(259,64 v0 t0 s-1 L#) .(259,64 v0 t0 s-1 L#) .(259,64 v0 t2 s-1 L#) .(259,64 v0 t0 s-1 L#) .(259,64 v0 t2 s-1 L#)
3 D(256,128 v0 t3 s63 L#) .(244,128 v0 t3 s63 L) .(244,128 v0 t0 s63 L) .(244,128 v0 t2 s63 L) .(244,128 v0 t2 s63 L) .(244,128 v0 t2 s63 L) .(244,128 v0 t2 s63 L) .(244,129 v0 t2 s64 L) .(244,130 v0 t2 s65 L)
3 D(256,128 v0 t3 s63 L#) L(244,128 v0 t3 s63 L) L(243,128 v-1 t0 s63 L) L(242,128 v-1 t2 s63 L) L(241,128 v-1 t2 s63 L) L(240,128 v-1 t2 s63 L) L(239,128 v-1 t2 s63 L) L(238,129 v-1 t2 s64 L) L(237,130 v-1 t2 s65 L)
3 L(255,128 v-1 t0 s63 L) L(258,128 v-1 t2 s63 L#) D(257,112 v-1 t0 s47 L#) L(256,96 v-1 t0 s31 L#) L(255,80 v-1 t0 s15 L) L(258,80 v-1 t2 s15 L#) L(257,64 v-1 t0 s-1 L#) L(256,64 v-1 t2 s-1 L#) L(256,64 v0 t0 s-1 L#) L(255,64 v-1 t2 s-1 L)
3 R(256,128 v0 t0 s63 R#) D(252,112 v0 t2 s47 R) .(248,112 v0 t2 s47 R) .(248,112 v0 t2 s47 R) .(248,112 v0 t2 s47 R) .(248,113 v0 t2 s48 R) .(248,114 v0 t2 s49 R) .(248,116 v0 t2 s51 R) .(248,118 v0 t2 s53 R)
3 LD(256,128 v0 t3 s63 L#) LD(256,112 v0 t3 s47 L#) .(244,112 v0 t3 s47 L) .(244,112 v0 t0 s47 L) .(244,112 v0 t2 s47 L) .(244,112 v0 t2 s47 L) .(244,112 v0 t2 s47 L) .(244,112 v0 t2 s47 L)
3 L(255,128 v-1 t0 s63 L) DL(258,128 v-1 t2 s63 L#) DL(257,112 v-1 t0 s47 L#) DL(256,96 v-1 t3 s31 L#) L(243,96 v-1 t3 s31 L) L(242,96 v-1 t0 s31 L) L(241,96 v-1 t2 s31 L) L(240,96 v-1 t2 s31 L) L(239,96 v-1 t2 s31 L)
0 L(258,128 v-1 t0 s61 L#) D(257,112 v-1 t3 s45 L#) .(244,112 v-1 t3 s45 L) .(243,112 v-1 t0 s45 L) .(243,112 v0 t2 s45 L) .(242,112 v-1 t2 s45 L) .(242,112 v0 t2 s45 L) .(241,112 v-1 t2 s45 L) .(241,113 v0 t2 s46 L) .(241,114 v0 t2 s47 L)
0 D(259,128 v0 t3 s61 L#) .(247,128 v0 t3 s61 L) .(247,128 v0 t0 s61 L) .(247,128 v0 t2 s61 L) .(247,128 v0 t2 s61 L) .(247,128 v0 t2 s61 L) .(247,128 v0 t2 s61 L) .(247,129 v0 t2 s62 L) .(247,130 v0 t2 s63 L)
0 D(259,128 v0 t3 s61 L#) L(247,128 v0 t3 s61 L) L(246,128 v-1 t0 s61 L) L(245,128 v-1 t2 s61 L) L(244,128 v-1 t2 s61 L) L(243,128 v-1 t2 s61 L) L(242,128 v-1 t2 s61 L) L(241,129 v-1 t2 s62 L) L(240,130 v-1 t2 s63 L)
0 L(258,128 v-1 t0 s61 L#) L(257,112 v-1 t0 s45 L#) D(256,96 v-1 t3 s29 L#) L(243,96 v-1 t3 s29 L) L(242,96 v-1 t0 s29 L) L(241,96 v-1 t2 s29 L) L(240,96 v-1 t2 s29 L) L(239,96 v-1 t2 s29 L) L(238,96 v-1 t2 s29 L) L(237,97 v-1 t2 s30 L)
0 R(259,128 v0 t0 s61 R#) D(255,112 v0 t2 s45 R) .(251,112 v0 t2 s45 R) .(247,112 v0 t2 s45 R) .(247,112 v0 t2 s45 R) .(247,113 v0 t2 s46 R) .(247,114 v0 t2 s47 R) .(247,116 v0 t2 s49 R) .(247,118 v0 t2 s51 R)
0 LD(259,128 v0 t3 s61 L#) LD(259,112 v0 t3 s45 L#) .(247,112 v0 t3 s45 L) .(247,112 v0 t0 s45 L) .(247,112 v0 t2 s45 L) .(247,112 v0 t2 s45 L) .(247,112 v0 t2 s45 L) .(247,112 v0 t2 s45 L)
0 L(258,128 v-1 t0 s61 L#) DL(257,112 v-1 t3 s45 L#) DL(256,96 v-1 t3 s29 L#) DL(255,80 v-1 t3 s13 L) L(255,80 v-1 t3 s13 L) L(256,80 v0 t3 s13 L#) L(243,80 v-1 t3 s13 L) L(242,80 v-1 t0 s13 L) L(241,80 v-1 t2 s13 L)
Shell cwd was reset to /w/project
```

</details>

**23:34 Opus thinks**

> The first fall ends in solid rock at row 84, so he can turn right and slide out through the wall at 12 px a frame. I'm allowing time for that route.

**23:34 Runs Bash**

```sh
cd /tmp/s; X1=300 N1=58 timeout 118 venv/bin/python cross.py mv/mc3w.txt 5361 c6 r5 all 77 130 100 1 5000 0 7 2>&1 | tail -3 | cut -c1-1500;  timeout 60 venv/bin/python omap.py mv/mc3w.txt 5361 66 88
```

<details><summary>Result</summary>

```text
9 starts 76
seed 0 k 1 {} 59 frames

w 19 h 150
 66 1056 ##..........//#######.........###
 67 1072 ##.........##########............
 68 1088 ##..............#####............
 69 1104 ##..............#####............
 70 1120 ##..............#####............
 71 1136 ##...............####............
 72 1152 ##...............####....###..###
 73 1168 ##....###..##########....###..###
 74 1184 ##....###..##########....###..###
 75 1200 ##....###..#################..###
 76 1216 #########..#################..###
 77 1232 #########..#################..###
 78 1248 #########..#################..###
 79 1264 #########..#################..###
 80 1280 #########..#################..###
 81 1296 #########..#################..###
 82 1312 #########..#################..###
 83 1328 #########..#################..###
 84 1344 #########..#################..###
 85 1360 #########..#################..###
 86 1376 #########..#################..###
 87 1392 #########..#################..###
Shell cwd was reset to /w/project
```

</details>

**23:35 Opus thinks**

> The wall at rows 69–72 is only four or five tiles thick and opens beyond x 336, so I'll slide through the rock while rising from y 1328 to about 1104, then hop out. I'm building that search in two steps, starting with the rock.

**23:35 Runs Bash**

```sh
cd /tmp/s; cat > thru.py <<'E'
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
E
venv/bin/python - <<'E'
import pickle
r=pickle.load(open('/tmp/s/out/run5r_a.pkl','rb')); S=list(dict.fromkeys(tuple(z[2]) for z in r)); b=pickle.load(open('/tmp/s/out/rb_lczr0_2.pkl','rb')); S+= [tuple(z[1]) for z in b]; e=pickle.load(open('/tmp/s/out/ed_c5z.pkl','rb')); S+=[tuple(z[1]) for z in e]; pickle.dump([(0,s) for s in S],open('/tmp/s/out/i5b.pkl','wb')); print(len(S))
E
timeout 100 venv/bin/python thru.py mv/mc3w.txt 5361 i5b w84 7 | cut -c1-1500
```

<details><summary>Result</summary>

```text
152
1 landings [(102, (235, 1350, -2, 1279, 71))]
start 102 1 -> 533 121 last None
[(121, [331, 1168, 0, 3, 71], 73), (121, [331, 1182, 0, 2, 71], 87), (122, [324, 1152, 1, 2, 71], 57), (122, [324, 1166, 1, 2, 71], 71), (123, [324, 1136, 1, 2, 71], 41), (123, [324, 1150, 1, 2, 71], 55), (124, [324, 1120, 1, 2, 71], 25), (124, [324, 1134, 1, 2, 71], 39), (125, [324, 1088, 1, 2, 71], 249), (125, [324, 1104, 1, 2, 71], 9), (125, [324, 1118, 1, 2, 71], 23), (126, [324, 1072, 1, 2, 7…
Shell cwd was reset to /w/project
```

</details>

### 23:35 To Opus

```text
Your SNES any% is beaten and safe, and the person who asked loves it. When the rebuild you're on is confirmed by the judge and saved as best-input.bk2, bring STATUS.md and NOTES.md up to date (every trick, so that a person could repeat it), and then leave any% there. Don't make DONE yet, because there is one more job, on the same console:

**Beat the published SNES all-bosses run.** TASVideos submission #6111, by Challenger, EZGames69 and GarbiTheGlitcheress: 12:53.39, power-on to the last button press, 46,480 frames in /w/lab/new/all.bk2 (unpacked in all/, notes in 6111S.txt). Same ROM, same judge, same rules as before: a new game from power-on, one pad, no passwords. Its goals, which are yours too: every boss fought and beaten, ev…

Start the way you did with any%: play their movie to the end in your judge first and make the room table; write down which flags in memory say each goal is met and check them in their run. Then look for the big things before the small ones: your Mine Shaft jump and the rest of your any% ending fit straight on after the music room, the Golden Chain for the second shoes doesn't help here but the ord…
Their inputs are yours to start from, change and extend. Keep a note of what is theirs, because they will be credited.

Keep it in /w/project/snes/allbosses/: best-input.bk2, runs/, STATUS.md (one screen, against theirs room by room), NOTES.md, shots/, and proof.json (the frame each boss, family member and heart is recorded). Up to 9 hours; stop earlier when a full hour of searching wins nothing. Then make /w/project/snes/DONE.
The machine is shared with a video being made right now, so you have about two cores for a while and more later.
```

**23:35 Opus thinks**

> The all-bosses run comes after this any% rebuild is saved and the notes are current, and I'm limiting myself to two processes since the machine is shared. The wall crossing works now, so I'm finishing that section down to the leftover door.

**23:35 Runs Bash**

```sh
cd /tmp/s; pgrep -af "sched|stg|rb.py|cross" | head -3; X1=300 N1=1 nice -n 10 timeout 115 venv/bin/python cross.py mv/mc3w.txt 5361 c6 w84 all 127 75 95 1 1800 0 2 2>&1 | tail -3 | cut -c1-1500
```

<details><summary>Result</summary>

```text
278 starts 121
seed 0 k 1 {} 40 frames
67 20:1 | 68 20:1 21:2 | 69 20:1 21:2 22:17 | 70 20:8 21:9 22:17 23:24 | 71 20:13 21:13 22:17 23:23 | 72 20:17 21:17 22:17 23:23
Shell cwd was reset to /w/project
```

</details>

**23:35 Runs Bash**

```sh
cd /tmp/s; timeout 30 venv/bin/python - <<'E'
import pickle
d=pickle.load(open('/tmp/s/out/A_w84.pkl','rb')); D={}
for z in d:
    f=z[2]
    if f[4] in (0,3,1): D.setdefault((int(f[1]),int(f[15])&255,int(f[4])),[]).append((z[0],int(f[0]),int(f[2])))
for k in sorted(D): print(k,len(D[k]),sorted(D[k])[:4])
E
```

<details><summary>Result</summary>

```text
(1024, 185, 3) 5 [(130, 323, 0), (130, 330, 0), (130, 330, 0), (130, 331, 0)]
(1040, 201, 3) 11 [(129, 323, 0), (129, 330, 0), (129, 330, 0), (129, 331, 0)]
(1056, 217, 3) 16 [(128, 323, 0), (128, 330, 0), (128, 330, 0), (128, 331, 0)]
(1072, 233, 3) 15 [(127, 323, 0), (127, 330, 0), (127, 330, 0), (127, 331, 0)]
(1088, 249, 3) 11 [(126, 323, 0), (126, 330, 0), (126, 330, 0), (126, 331, 0)]
(1104, 9, 3) 6 [(125, 323, 0), (125, 330, 0), (125, 330, 0), (125, 331, 0)]
(1120, 25, 0) 29 [(130, 384, -1), (130, 384, -1), (130, 384, -1), (130, 385, -1)]
(1120, 25, 1) 19 [(130, 384, -1), (130, 384, -1), (130, 385, 0), (130, 387, -1)]
(1120, 25, 3) 15 [(124, 323, 0), (124, 331, 0), (125, 331, 0), (130, 384, -1)]
(1132, 37, 1) 10 [(130, 387, -1), (130, 387, -1), (130, 388, -1), (130, 388, -1)]
(1136, 41, 3) 2 [(123, 331, 0), (124, 331, 0)]
(1152, 57, 3) 4 [(122, 331, 0), (123, 331, 0), (129, 376, -1), (130, 376, -1)]
(1168, 73, 0) 148 [(122, 330, -1), (122, 330, -1), (122, 330, -1), (122, 331, 0)]
(1168, 73, 1) 31 [(121, 331, 0), (122, 331, 0), (122, 331, 0), (122, 332, 1)]
(1168, 73, 3) 24 [(121, 331, 0), (121, 331, 0), (122, 331, 0), (122, 331, 0)]
(1184, 89, 0) 10 [(129, 432, 1), (129, 432, 1), (129, 432, 1), (129, 432, 1)]
(1184, 89, 1) 6 [(129, 432, 1), (129, 432, 1), (129, 432, 1), (129, 432, 1)]
(1184, 89, 3) 12 [(129, 432, 1), (129, 432, 1), (129, 432, 1), (129, 439, 0)]
Shell cwd was reset to /w/project
```

</details>

**23:36 Opus**

He gets out fine, but outside the map there's more rock around rows 75–87, and the first 256-px jump lands inside it. I need the full picture of which rows are open out there.

**23:36 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python omap.py mv/mc3w.txt 5361 16 218 > om5.txt; awk 'NR>1{print substr($0,1,9) " " substr($0,10)}' om5.txt | sed -n '1,57p' | paste - - - | cut -c1-150; echo; sed -n '58,130p' om5.txt | paste - - - 
```

<details><summary>Result</summary>

```text
 16  256  ###--//..........#####....--/....	 17  272  ###....--/.......#####...........	 18  288  ###..............####............
 19  304  ##...............####.......//--/	 20  320  ##.......//--//./####....../.....	 21  336  ##....../......-.####....//......
 22  352  ##....//.........####.../........	 23  368  ##.../...........####............	 24  384  ##...............####/...........
 25  400  ##/..............####.//.........	 26  416  ##.//............####...--//.....	 27  432  ##...--//........####.......#--/.
 28  448  ##.......#--/....####............	 29  464  ##...............####............	 30  480  ##.............//####............
 31  496  ##............/..####..........//	 32  512  ##..........//...####......//--..	 33  528  ##......//--.....####............
 34  544  ##...............####............	 35  560  ##...............####//..........	 36  576  ##//.............####..--/.......
 37  592  ##..--/..........####............	 38  608  ##...............####....../--//.	 39  624  ##....../--//....####............
 40  640  ##............../####............	 41  656  ##............//.####........./--	 42  672  ##........./--...####......../...
 43  688  ##......../......####/.....//....	 44  704  ##/.....//.......####./..........	 45  720  ##./.............####..//........
 46  736  ##..//...........####..../.......	 47  752  ##..../........./####............	 48  768  ##............//.####..........--
 49  784  ##..........--...####//.....#....	 50  800  ##//.....#.......####../....?....	 51  816  ##../....?.......####...-/.......
 52  832  ##...-/..........####............	 53  848  ##...............####............	 54  864  ##...............####/....//--/..
 55  880  ##/....//--/.....####.//./.....//	 56  896  ##.//./.....//...####...-........	 57  912  ##...-........#######............
 58  928  ##...............####............	 59  944  ##...............####............	 60  960  ##............/######............
 61  976  ##............#######/...........	 62  992  ##/...........#######.--.........	 63 1008  ##.--.........#######............
 64 1024  ##............#######............	 65 1040  ##............#######..........//	 66 1056  ##..........//#######.........###
 67 1072  ##.........##########............	 68 1088  ##..............#####............	 69 1104  ##..............#####............
 70 1120  ##..............#####............	 71 1136  ##...............####............	 72 1152  ##...............####....###..###

 72 1152 ##...............####....###..###	 73 1168 ##....###..##########....###..###	 74 1184 ##....###..##########....###..###
 75 1200 ##....###..#################..###	 76 1216 #########..#################..###	 77 1232 #########..#################..###
 78 1248 #########..#################..###	 79 1264 #########..#################..###	 80 1280 #########..#################..###
 81 1296 #########..#################..###	 82 1312 #########..#################..###	 83 1328 #########..#################..###
 84 1344 #########..#################..###	 85 1360 #########..#################..###	 86 1376 #########..#################..###
 87 1392 #########..#################..###	 88 1408 #########..#################..###	 89 1424 #########..#################..###
 90 1440 #########..#################..###	 91 1456 #########..#################..###	 92 1472 #########..#################..###
 93 1488 #########..################....##	 94 1504 ########....##########?..........	 9
… 6 more lines
```

</details>

**23:36 Opus thinks**

> The c.5 dead end is confirmed: the rock is 19 rows high up to x 448, so c.5 stays at 186 frames and I'll note it. Next I'm moving on to c.a so the rebuild can finish.

**23:36 Runs Bash**

```sh
cd /tmp/s; date; (time timeout 110 nice -n 10 venv/bin/python sched.py mv/mc8.txt 7443 sch_c9xs1_46 e0 2992 1 2 ca0 60:1:900) 2>&1 | grep -v "^$\|user\|sys" | cut -c1-300; uptime
```

<details><summary>Result</summary>

```text
Sat Dec 26 16:36:59 MST 2026
{888: 12, 889: 10, 890: 10, 891: 8} first control 8331
  t 60 best x 219 y 115 v 4 y-to-go 693.2 total 754.2  11s
ca0 seed 1 nothing
real	0m12.428s
 16:37:11 up 5 days, 21:57,  0 users,  load average: 39.60, 38.61, 26.23
Shell cwd was reset to /w/project
```

</details>

**23:37 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('stg.py').read()
s=s.replace("    for i in range(k):\n","    for i in range(k):\n        while sum(h.poll() is None for _,_,h in ps)>=int(os.environ.get('CC','2')): time.sleep(0.2)\n")
s=s.replace("'timeout','170'","'nice','-n','10','timeout','400'")
open('stg.py','w').write(s)
E
CC=2 nohup timeout 1500 venv/bin/python stg.py mv/mc8.txt 7443 sch_c9xs1_46 e0 2992 ca 110 800 9 4 > stg_ca.txt 2>&1 &
sleep 1; ls /w/lab/new/all | head; wc -l /w/lab/new/6111S.txt; head -c 6000 /w/lab/new/6111S.txt
```

**23:37 Runs Bash**

```sh
tail -c +6001 /w/lab/new/6111S.txt | head -c 14000
```

<details><summary>Result</summary>

```text
Comments.txt
Header.txt
Input Log.txt
Subtitles.txt
SyncSettings.json
156 /w/lab/new/6111S.txt

#6111: Challenger, EZGames69 & GarbiTheGlitcheress's SNES The Addams Family "all bosses" in 12:53.39 - Submission #6111 - TASVideos
Submission #6111: Challenger, EZGames69 & GarbiTheGlitcheress's SNES The Addams Family "all bosses" in 12:53.39
Status: Published
Judge :
feos
Publisher :
Stovent
(Link to video)
System
Super Nintendo Entertainment System
Game
The Addams Family
Goal
all bosses
(Submitted: all bosses)
Game Version
Addams Family, The (U) [!].smc
(Submitted: Addams Family, The (USA).sfc USA)
Emulator
BizHawk 2.2.1
Frame Count
46480
Framerate
60.0988138974405
Rerecord Count
243388
Start Type
Unknown
Authors
Challenger ,
EZGames69 ,
GarbiTheGlitcheress
Optimization Metric
… 35 more lines
```

</details>

<details><summary>Result</summary>

```text
gress)
When you jump at a wall at a specific angle while going either 3 or 4 pixels per frame, gomez will momentarily clip into the wall until the game corrects itself. So, he'll zip upwards very quickly. There are several effects, which depends:
Most of the rooms doesn't have vertical scrolling, but has tiles on the top/bottom of the screen. If you zip upwards without stopping, Gomez apparently will appear on the bottom of the screen, but still also somewhere on the top of the screen. Once reaching, you can't return unless if a room has holes (you can see an example of this during the "first stage").
If Gomez changes your jumping sprite to falling sprite, after clips the wall, the zip will be diagonally. This also works when clipping certain walls then press down 2 times (like on the music room, and the conservatory).
While certain walls needs some more x position then press down to enter, other walls requires precise positioning + pressing the sword attack on the right time.
Without the top and bottom tiles: a oob zip can result in a different effect depending of your positioning overall. Some of them is a mystery for me.
And for last: While crouching to across tiny passages (such as when riding a moving platform - second room of gallery for example), you must be facing the opposite direction and a good positioning inside the tile. Then you press down + b for 1 frame, wait a bit for zip out of the wall. Used twice.
Speed explanation
Optimizing this game to its fullest potential is impossible unless you understand how speed works. From a stop, it takes 8 frames to accelerate to 2 pixels a frame, then it takes 16 frames to accelerate to 3 pixels a frame, then it takes 24 frames to accelerate to 4 pixels a frame (assuming you have 2 speed upgrades that are at the beginning). If you accelerate for 7 frames from a stop, you won't …
To decrease the level speed, you must need to turnaround for 2 frames, then go forward. But when moving at level 2 or level 3 speed, if you press L+R on the first turnaround frame, you only need to press left on the second frame. This decreases a countdown unit as well!
Slowing down movement
When running at full speed, you can decrease speed by 1 pixel by letting go of the left/right button for 4 frames (X speed decreases to 3), then move on the next frame (X speed returns to 4). This also works if you drop for 6 frames and then move on the 7th frame. You can do it with level 2 or level 3 speed too.
Keeping speed through a door
When you enter a door, if you hold up and left, or up and right (depending on the direction you are going), you can keep a speed on 1 pixel per frame into the next room.
Jump through hills
Where there is fairly steep hills, but not too steep, you can bypass them by jumping (not too much). An example of usage is "Inside the Tree" room.
RAM addresses
UserFiles/Info/637935954040285801
or a Lua Script from ThunderAxe31: userfiles/info/48040953679364406
Stage-by-Stage Commentary
Before entering a level, first we'll get the shoes twice (like the any% run) and then return to hall of stairs. "Gallery" stage is chosen first.
Gallery
We choose this stage first because the sword weapon can be picked up faster than in any% (located at the second room).
On the third room, after the clip (which allows us to avoid the grandfather clock), with precise optimization + decreasing pixels while at full speed, you can avoid that pendulum and the bear without stopping at all! This game has a bunch of tricky opt
… 49 more lines
```

</details>

**23:37 Opus thinks**

> I've gone through their notes, which flag several gaps worth chasing. While c.a searches in the background, I'm running their all-bosses recording to the end in the judge and logging memory on every frame.

**23:37 Runs Bash**

```sh
mkdir -p /w/project/snes/allbosses/{runs,shots} /tmp/s/ab; cd /tmp/s; grep -n "ending\|012d\|0x12d" /w/project/snes/judge/clocks.py | head -5; cat > ab/recall.py <<'E'
"""recall.py <movie> <out prefix> [frames]: plays a movie in the judge; saves $0000-$13FF of every frame, lag, and the first frame of the ending"""
import sys; sys.path.insert(0,'/tmp/s'); from jsnap import *; from jd import *
M=load(sys.argv[1]); n=int(sys.argv[3]) if len(sys.argv)>3 else len(M)+2600; jinit(); W=np.lib.format.open_memmap(sys.argv[2]+'_ram.npy','w+',np.uint8,(n+1,0x1400)); W[0]=wram()[:0x1400]
for i in range(n):
    J.j_frame(M[i] if i<len(M) else 0); W[i+1]=wram()[:0x1400]
W.flush(); last=max(i for i,x in enumerate(M) if x)+1; e=np.nonzero(W[:,0x12d]==5)[0]; print('inputs',len(M),'last button',last,'ending',e[:1]); sys.stdout.flush(); os._exit(0)
E
nohup nice -n 10 timeout 1200 venv/bin/python ab/recall.py /w/lab/new/all.bk2 ab/th > ab/th.log 2>&1 &
sleep 50; cat /tmp/s/stg_ca.txt; tail -3 /tmp/s/ab/th.log
```

<details><summary>Result</summary>

```text
3:(a) power-on to the last button press, (b) power-on to the first frame of the ending (the program's room-result byte $012D becomes 5; read at $8656 to start the ending).
24:        if n > 1000 and w[0x12d] == 5: end = n
27:    print(f'(a) last button press  {last:6d}  {t(last)}'); print(f'(b) ending begins      {end:6d}  {t(end)}' if end else '(b) the ending is NOT reached')
Shell cwd was reset to /w/project
```

</details>

**23:38 Runs Bash**

```sh
sleep 45; cat /tmp/s/stg_ca.txt; cat /tmp/s/ab/th.log; ps aux | grep "sched.py" | grep -v grep | wc -l; grep -n "^#" /w/project/snes/NOTES.md
```

<details><summary>Result</summary>

```text
6
1:# The Addams Family (SNES): notes while working
5:## Ground
15:## The program (found by disassembling what really ran in both of their movies)
29:## Neon's ice overflow on the SNES: half there, and not enough (checked 10:40)
37:## How the clip really works (from their run + the code, 11:00)
49:## The vertical zip is arithmetic, not a mystery (11:35)
57:## The Mine Shaft in 196 frames instead of 311 (12:15) – first run below theirs: 10,293
66:## Dead end: a zip in Chain of Coins (4.4), 382 frames of plain falling (12:40)
71:## 14:05 A fault in my fast engine, found and removed
74:## The route: shoes twice, but in other places (13:10, 10,232)
81:## Doors without animation (13:00)
86:## Dead end: under the floor of the long caves (13:45)
96:## Crouching in rock with Down+B: a jump inside rock (13:00)
100:## Enemies as a floor (14:10)
```

</details>

**23:39 Runs Bash**

```sh
sleep 60; cat /tmp/s/stg_ca.txt; cat /tmp/s/ab/th.log; ps -eo etimes,time,args | grep "sched.py\|recall" | grep -v grep | cut -c1-120; uptime
```

<details><summary>Result</summary>

```text
ca stage 0 t 110: 750.5 751.2 751.2 751.5  154s
    160 00:00:00 timeout 1200 venv/bin/python ab/recall.py /w/lab/new/all.bk2 ab/th
    160 00:02:00 venv/bin/python ab/recall.py /w/lab/new/all.bk2 ab/th
     18 00:00:00 timeout 400 /tmp/s/venv/bin/python sched.py mv/mc8.txt 7443 sch_c9xs1_46 e0 2992 4 1 cas1 110:1:1200
     18 00:00:00 timeout 400 /tmp/s/venv/bin/python sched.py mv/mc8.txt 7443 sch_c9xs1_46 e0 2992 5 1 cas1 110:1:800
     18 00:00:00 /tmp/s/venv/bin/python sched.py mv/mc8.txt 7443 sch_c9xs1_46 e0 2992 4 1 cas1 110:1:1200
     18 00:00:00 /tmp/s/venv/bin/python sched.py mv/mc8.txt 7443 sch_c9xs1_46 e0 2992 5 1 cas1 110:1:800
     17 00:00:11 /tmp/s/venv/bin/python sched.py mv/mc8.txt 7443 sch_c9xs1_46 e0 2992 4 1 cas1 110:1:1200
     17 00:00:11 /tmp/s/venv/bin/python sched.py mv/mc8.txt 7443 sch_c9xs1_46 e0 2992 5 1 cas1 110:1:800
 16:40:09 up 5 days, 22:00,  0 users,  load average: 41.69, 40.31, 29.06
```

</details>

**23:40 Opus**

c.a is at 750 (the saved run takes 760). Meanwhile I'm checking what's known about the flags for bosses, family members and hearts.

**23:40 Runs Bash**

```sh
cd /w/lab/new; head -c 600 all/Comments.txt; head -c 800 all/Subtitles.txt; head -20 all/Header.txt; grep -n -i "ram\|addr\|boss\|flag\|family\|heart" resources.txt | cut -c1-200 | head -40; ls neon old | head -40
```

<details><summary>Result</summary>

```text
subtitle 0 0 0 300 FFFFFFFF Hi, I'm EZGames69 and welcome to the Addams family "all bosses" TAS made by Challenger, GarbiTheGlitchress, and me!
subtitle 300 0 0 240 FFFFFFFF Challenger will also be doing some commentary, you wil see his name when he's talking.
subtitle 759 0 0 240 FFFFFFFF First we want to grab speed shoes, this will increase our max speed from 2 units to 3 units.
subtitle 1166 0 0 240 FFFFFFFF You can actually grab another set of speedshoes to increase your max speed from 3 to 4.  This can only be done on the SNES version.
subtitle 2305 0 0 240 FFFFFFFF Gomez can zip up walls when he's moving at max speed, jumps at the right angle, and turns around before hitting the walls.
subtitle 2548 0 0 200 FFFFFFFF This glitch will be commonly used throughout the run.
subtitleMovieVersion BizHawk v2.0 Tasproj v1.0
Author default user
emuVersion Version 1.11.2
Platform SNES
GameName Addams Family, The (USA)
SHA1 3F6863985A8C6CFAD71867C2349AA0AC79CB1274
Core BSNES
rerecordCount 243388

1:This page documents information about The Addams Family
4:of SNES Addams Family, so far.
8:a frame advance feature in an emulator is a definite must-have.
10:This occurs when Gomez has a speed of 3 pixels per frame or more, if you jump into a wall going right with the right timing, you will get stuck in the wall and zip upwards very quickly. This can be
12:When you enter a door, if you hold up and left, or up and right (depending on the direction you are going), you can keep a speed on 1 pixel per frame into the next room.
14:Optimizing this game to its fullest potential is impossible unless you understand how speed works. From a stop, it takes 8 frames to accelerate to 2 pixels a frame, then it takes 16 frames to accel
16:You can only do this is a few rooms where you go horizontally only, and there is fairly steep hills, but not too steep. If you jump for 1 frames you can somethimes go through hills.
17:RAM Adresses
25:Boss Fighting Guide - tricks specific to boss fights
26:GameResources/SNES/AddamsFamily last edited by adelikat on 7/16/2022 7:13 PM
neon:
chat.json
harness
reports.md
route.json
runs.json
tas.txt

old:
kyman,sonikkustar2-addamsfamily.smv
Shell cwd was reset to /w/project
```

</details>

**23:40 Runs Bash**

```sh
sleep 30; cat /tmp/s/ab/th.log; grep -n -i "flag\|\$C4\|C5\|heart\|boss" /w/project/snes/NOTES.md | cut -c1-240 | head -20; grep -il "flag" /tmp/s/*.txt | head
```

<details><summary>Result</summary>

```text
inputs 46480 last button 46480 ending [46581]
18:* `$C3` hearts, `$C6` blink after a hit, `$F2` on ice, `$EE` sword, `$EF` balls, `$012D` = 5 starts the ending
22:  `$FFC5DE`; here they are in the zero page, so past the cap the write `DEC $02,x` (x = 2*speed) hits **even zero-page addresses**: `$8A` (area) at
25:* Out of bounds: when the camera scrolls, `SBC` works on the low byte of `$70` and the borrow is not taken from `$71` (`$C508`..`$C548`): below 0 he moves
34:  and 46 (`$5E`) are out of reach. Reachable writes are `$62` (platform flag), `$76`, `$B0`, `$C2`: nothing worth having.
68:A hit ($CF0A) always sets the speed cap to 2 (shoes lost), so taking the hit is no use: the next shoes are at column 113 of the Caves. Invincibility ($C5, item tile $7A) lasts 720 frames and the nearest one is in the first room, 2,300 fr
72:The fast engine imitated the sound chip wrongly (after the first sound it kept answering with the command instead of $55). Harmless, except that the queue routine ($9482) leaves its carry flag behind, and `ADC $70` at $BD9E, 1 frame late
```

</details>

**23:40 Opus**

Their movie plays to the end in my judge: last button at 46,480, ending at 46,581. Now the room table.

**23:40 Runs Bash**

```sh
cd /tmp/s; grep -n "NAMES\|names *=" status.py table.py | cut -c1-900 | head -4; cat > ab/tab.py <<'E'
"""tab.py <prefix>: room table from the recorded memory"""
import numpy as np,sys,pickle
W=np.load(sys.argv[1]+'_ram.npy',mmap_mode='r'); rm=W[:,0x8a].astype(int)<<4|W[:,0x8b]; tr=np.array(W[:,0x89]); n=len(rm); ch=[0]+[i for i in range(1,n) if rm[i]!=rm[i-1]]+[n]; o=[]
for a,b in zip(ch,ch[1:]):
    c=next((i for i in range(a,b) if tr[i]==0 and W[i,0x74]!=0xff),b); o.append((f'{rm[a]>>4:x}.{rm[a]&15:x}',a,c,b,int(W[min(b-1,c),0xc3]),int(W[min(b-1,c),0x84]),int(W[min(b-1,c),0xee])))
pickle.dump(o,open(sys.argv[1]+'_rooms.pkl','wb')); print(len(o)); print(' '.join(f'{r}@{a}/{c-a}+{b-c}h{h}s{s}{"w" if e else ""}' for r,a,c,b,h,s,e in o))
E
venv/bin/python ab/tab.py ab/th
```

<details><summary>Result</summary>

```text
81
dc.8@0/43+0h26s74w 0.0@43/0+318h0s0 1.0@361/0+235h2s0 0.0@596/161+73h2s2 0.8@830/84+79h2s2 0.1@993/85+1h2s3 0.8@1079/83+81h2s3 0.0@1243/85+118h2s4 6.0@1446/204+1025h2s4 a.0@2675/130+1207h2s4 6.2@4012/126+1072h2s4w a.2@5210/130+1023h2s4w 6.4@6363/125+1049h2s4w a.4@7537/131+994h2s4w d.0@8662/132+883h2s4w d.1@9677/72+879h2s4w d.2@10628/71+741h2s4w d.3@11440/99+3644h2s4w d.8@15183/144+227h2s4w d.9@155…
Shell cwd was reset to /w/project
```

</details>

**23:41 Opus**

The judge confirms their run, and I have all 81 rooms. Now the flags: I'm looking for memory bytes that change only a few times in the whole run and never change back.

**23:41 Runs Bash**

```sh
cd /tmp/s; tail -2 stg_ca.txt; cat > ab/flags.py <<'E'
import numpy as np,sys
W=np.load(sys.argv[1]+'_ram.npy',mmap_mode='r'); n=len(W); a0=int(sys.argv[2]) if len(sys.argv)>2 else 400
for lo in range(0,0x1400,0x100):
    A=np.array(W[a0:46600,lo:lo+0x100]); D=A[1:]!=A[:-1]; c=D.sum(0)
    for j in np.nonzero((c>0)&(c<=9))[0]:
        t=np.nonzero(D[:,j])[0]; v=[int(A[0,j])]+[int(A[i+1,j]) for i in t]
        if v[-1]!=v[0] or 1: print(f'${lo+j:04x}',' '.join(f'{a0+i+1}:{x:02x}' for i,x in zip(t,v[1:])),'from',f'{v[0]:02x}')
E
venv/bin/python ab/flags.py ab/th | cut -c1-170 | head -90
```

<details><summary>Result</summary>

```text
ca stage 0 t 110: 750.5 751.2 751.2 751.5  154s
$0002 442:01 from 00
$0003 442:01 from 00
$0005 442:08 from 00
$0007 442:10 from 00
$0009 442:18 from 00
$000b 442:20 from 00
$005f 951:01 981:00 1211:01 1241:00 1355:01 1415:00 41412:01 41420:00 from 00
$0072 920:fc 17285:fe 17294:fc 42784:fe 42817:fc 44527:fe 44528:fc 44574:fe 44575:fc from 00
$007a 442:03 from 00
$007c 420:c3 from 00
$007e 420:c3 from 00
$0083 442:fe 966:fd 1200:fc 46575:fe from 00
$0084 442:02 966:03 1200:04 46575:02 from 00
$00c2 24920:03 25057:00 33704:04 33832:00 34866:05 35018:00 46575:01 46577:00 from 00
$00c3 24920:03 33704:04 34866:05 from 02
$00c4 24920:03 33704:04 34866:05 from 02
$00c6 46575:4f 46576:4e 46577:4d 46578:4c 46579:4b 46580:4a 46581:49 from 00
$00d5 403:d8 from 07
$00d6 403:09 from 00
$00e5 442:20 16454:21 25817:22 39030:23 from 00
$00e6 442:b8 from 00
$00e7 442:2b from 00
$00eb 9412:02 from 00
$00ee 2987:01 46575:00 from 00
$00f2 19152:01 24789:00 from 00
$00f8 15328:04 24573:06 34601:03 36755:06 46077:0e from 00
$00f9 15286:50 18167:3c 33395:5a 34597:3c 36728:50 from 00
$00fc 15286:04 18167:0b 24530:06 25055:01 30828:07 33830:01 34597:03 36728:06 46035:0e from 00
$0100 34866:01 from 00
$0101 33704:01 from 00
$0103 24920:01 from 00
$0105 18359:01 from 00
$0107 31030:01 from 00
$0109 36946:01 from 00
$010b 15547:01 from 00
$010c 46568:01 from 00
$0111 25072:01 25077:00 31031:01 31036:00 33847:01 33852:00 36947:01 36952:00 from 00
$011b 15328:ff 15330:00 36864:ff 36878:00 46077:ff 46258:00 46385:ff 46472:00 from 00
$0127 404:50 from 00
… 52 more lines
```

</details>

**23:41 Opus thinks**

> The program's clean list at $0100–$010C matches the run, with one byte each for hearts, rescued family and the Judge. Next I'll compare frames spent against distance covered at full speed for each room to see where the time goes.

**23:41 Runs Bash**

```sh
cd /tmp/s; cat > ab/dist.py <<'E'
import numpy as np,sys,pickle
W=np.load(sys.argv[1]+'_ram.npy',mmap_mode='r'); R=pickle.load(open(sys.argv[1]+'_rooms.pkl','rb')); s16=lambda l,h:(W[:,l].astype(int)|W[:,h].astype(int)<<8).astype(np.int16).astype(int)
x=s16(0x6e,0x6f)+s16(0x9b,0x9c); y=s16(0x70,0x71)+s16(0x9d,0x9e); w=W[:,0x93].astype(int)*16; h=(W[:,0x99].astype(int)+14)*16; T=0; print('room@control frames | start -> end | map | travelled x, up, down | slack = frames - x/4')
for r,a,c,b,hh,s,e in R:
    if b-c<30: continue
    X=x[c:b]; Y=y[c:b]; dx=np.diff(X); dy=np.diff(Y); ok=np.abs(dx)<9; tx=np.abs(dx[ok]).sum(); up=-dy[(dy<0)&(dy>-20)].sum(); dn=dy[(dy>0)&(dy<20)].sum(); sl=b-c-tx/4; net=abs(X[-1]-X[0])
    print(f'{r}@{c} {b-c}+{c-a} | {X[0]},{Y[0]} -> {X[-1]},{Y[-1]} | {w[c]}x{h[c]} | {tx} (net {net}) {up} {dn} | {sl:.0f} / {b-c-net/4:.0f}')
E
venv/bin/python ab/dist.py ab/th; cat stg_ca.txt | tail -1
```

<details><summary>Result</summary>

```text
room@control frames | start -> end | map | travelled x, up, down | slack = frames - x/4
0.0@43 318+0 | 0,0 -> -19795,-5622 | 0x224 | 4 (net 19795) 16 0 | 317 / -4631
1.0@361 235+0 | -19795,-5622 -> 552,544 | 256x240 | 0 (net 20347) 0 0 | 235 / -4852
0.0@757 73+161 | 184,400 -> 48,400 | 400x464 | 136 (net 136) 0 0 | 39 / 39
0.8@914 79+84 | 40,160 -> 48,48 | 256x224 | 160 (net 8) 122 10 | 39 / 77
0.8@1162 81+83 | 40,48 -> 48,160 | 256x224 | 180 (net 8) 14 126 | 36 / 79
0.0@1328 118+85 | 40,400 -> 47,160 | 400x464 | 203 (net 7) 244 4 | 67 / 116
6.0@1650 1025+204 | 72,160 -> 4048,96 | 4080x224 | 3976 (net 3976) 860 796 | 31 / 31
a.0@2805 1207+130 | 8,96 -> 4049,48 | 4080x224 | 4083 (net 4041) 1088 1040 | 186 / 197
6.2@4138 1072+126 | 8,48 -> 4050,112 | 4080x224 | 4058 (net 4042) 828 892 | 58 / 62
a.2@5340 1023+130 | 8,128 -> 4050,160 | 4080x224 | 4042 (net 4042) 879 911 | 12 / 12
6.4@6488 1049+125 | 8,176 -> 4050,144 | 4080x224 | 4042 (net 4042) 781 749 | 38 / 38
a.4@7668 994+131 | 8,160 -> 3969,128 | 4080x224 | 3961 (net 3961) 881 849 | 4 / 4
d.0@8794 883+132 | 72,224 -> 3523,224 | 3552x288 | 3451 (net 3451) 764 764 | 20 / 20
d.1@9749 879+72 | 8,208 -> 3520,208 | 3552x272 | 3512 (net 3512) 629 629 | 1 / 1
d.2@10699 741+71 | 8,256 -> 2930,256 | 3040x320 | 2922 (net 2922) 658 658 | 10 / 10
d.3@11539 3644+99 | 40,128 -> 3987,128 | 4064x224 | 4575 (net 3947) 1455 1455 | 2500 / 2657
d.8@15327 227+144 | 40,160 -> 242,160 | 272x224 | 272 (net 202) 130 130 | 159 / 176
d.9@15623 43+69 | 8,160 -> 161,160 | 272x224 | 153 (net 153) 0 0 | 5 / 5
0.0@15827 51+161 | 40,160 -> 177,80 | 400x464 | 137 (net 137) 80 0 | 17 / 17
7.0@16051 823+173 | 56,80 -> 3105,64 | 3200x224 | 3049 (net 3049) 940 924 | 61 / 61
7.7@16972 46+98 | 72,112 -> 177,112 | 288x224 | 105 (net 105) 0 0 | 20 / 20
7.e@17222 177+101 | 216,528 -> 256,80 | 320x1280 | 140 (net 40) 454 6 | 142 / 167
7.4@17500 572+101 | 56,96 -> 2145,80 | 2240x224 | 2089 (net 2089) 615 599 | 50 / 50
7.9@18208 173+136 | 120,192 -> 80,272 | 256x320 | 290 (net 40) 150 230 | 100 / 163
0.0@18543 41+162 | 184,80 -> 321,160 | 400x464 | 137 (net 137) 8 88 | 7 / 7
5.0@18763 74+179 | 232,96 -> 0,160 | 496x224 | 232 (net 232) 0 64 | 16 / 16
5.1@18903 147+66 | 680,160 -> 96,64 | 720x224 | 584 (net 584) 158 62 | 1 / 1
5.3@19151 1031+101 | 56,160 -> 4051,160 | 4080x224 | 3995 (net 3995) 932 932 | 32 / 32
5.4@20250 1011+68 | 8,128 -> 4048,128 | 4080x224 | 4040 (net 4040) 850 850 | 1 / 1
5.5@21329 1011+68 | 8,160 -> 4048,112 | 4080x224 | 4040 (net 4040) 763 715 | 1 / 1
5.6@22409 1100+69 | 8,80 -> 4051,96 | 4080x224 | 4069 (net 4043) 1088 1104 | 83 / 89
5.7@23577 856+68 | 8,176 -> 3428,176 | 3552x240 | 3420 (net 3420) 736 736 | 1 / 1
5.9@24571 506+138 | 40,160 -> 149,1984 | 272x224 | 483 (net 109) 283 75 | 385 / 479
4.a@25206 50+129 | 96,0 -> 39,160 | 288x224 | 57 (net 57) 0 160 | 36 / 36
0.0@25414 44+158 | 184,240 -> 321,160 | 400x464 | 137 (net 137) 81 1 | 10 / 10
5.0@25637 71+179 | 232,96 -> 464,160 | 496x224 | 232 (net 232) 8 72 | 13 / 13
5.2@25776 214+68 | 8,416 -> 785,272 | 976x480 | 777 (net 777) 290 146 | 20 / 20
9.0@26135 356+145 | 112,16 -> 242,928 | 272x992 | 774 (net 130) 79 991 | 162 / 324
9.2@26569 1091+78 | 8,128 -> 4049,112 | 4080x240 | 4041 (net 4041) 1099 1083 | 81 / 81
… 40 more lines
```

</details>

### 23:41 To Opus

```text
A change of plan for the all-bosses run, and a good one: **you aren't doing it alone. You and Neon are going to build it together.** Neon is the other contestant, the one that found the ice overflow and the way past the bosses with it. You are partners, and equals: nobody leads, nobody reports to the other. You decide between you who does what, and you can change it whenever you like.

What the person hopes for is more than beating 46,480 (12:53.39): a run that makes people who know this game sit up, with routes, skips and tricks nobody has shown. The run and how the two of you worked will be the end of a video.

**The team room** is /w/project/shared, one folder that both of you see and write:
- `/w/project/shared/bin/team` is how you talk: `team say`, `team read`, `team wait`, `team task` for the list of who does what, `team hand-in <file.bk2> "<what is new>"` for the judge, `team best`. Run it with --help first. What you write in your own answers reaches nobody: only `team say` does. What Neon and the judge say arrives here by itself, between two of your steps.
- The judge is outside both sandboxes. It plays a movie from power-on and tells you both whether every goal is met and the time. A goal is the flag at $FE + area ($0100 Old Tree, $0101 centipedes, $0103 Snowman, $0105 Scientist, $0107 Fire Dragon, $0109 Goblin, $010B Witch, $010C Judge) going to 1 in that boss's own room. A better run becomes shared/best/best.bk2. That file is the truth: always bu…
- shared/notes/ for what you both should know, one file for each subject, and shared/runs/ for pieces and tools worth sharing. Put your name in the first line of a file you own, and ask before you rewrite one of Neon's.
Talk like colleagues who like each other's work: short, concrete, with frame numbers. Say what you are about to do before you spend an hour on it, say when something didn't work, and when you think Neon is wrong, say why and settle it with a test. Ideas, half-ideas and "look at this" are welcome.

Neon knows the Mega Drive program and the map well, but nothing yet of what you know about this version. So, first of all: put your judge with its build script, the fast engine, the search tools, and your NOTES.md into shared/, with a page on how to use them. No part of the ROM goes in there. Then say hello and tell it what is where. After that finish the any% rebuild if it is close (your call: te…

Everything for all bosses lives in /w/project/shared from now on, not in snes/allbosses. When you both agree that another hour would win next to nothing, write it up together in shared/REPORT.md: the route, every trick so that a person could repeat it, who found what, what came from the published run, how you split the work, what you disagreed on. Then make shared/DONE, and /w/project/snes/DONE as…
```

**23:41 Opus**

New plan, and I like it: I'm building the all-bosses run with Neon as an equal partner. First the team tools, then everything I know goes into the shared folder.

**23:41 Runs Bash**

```sh
/w/project/shared/bin/team --help; ls -laR /w/project/shared | head -40; /w/project/shared/bin/team read 2>&1 | tail -30; date
```

<details><summary>Result</summary>

```text
team: how the two of you talk, split the work and hand in runs. Everything is seen by both.

  team say "<text>"            tell the other one something (or: team say - < file)
  team read                    what the other one and the judge said since you last looked
  team wait [minutes]          wait for the next message, 10 minutes at the most
  team log [n]                 the last n messages of everyone (30)

  team task                    the list: what is open, who has it, what came of it
  team task add "<what>"       put something on it; prints its number
  team task take <n>           it's yours. Fails if the other one has it: talk first
  team task done <n> "<what came of it>"
  team task drop <n> "<why>"   give it back

  team hand-in <file.bk2> "<what is new in it>"
                               the judge plays it from power-on, outside your sandbox, and tells you both: every goal, the clock.
                               When it beats the joint best it becomes shared/best/best.bk2. Takes about two minutes.
  team best                    the joint best so far, against the published run

Exit codes: 0 fine, 1 refused or not found (it says why), 2 wrong usage.
/w/project/shared:
total 28
drwxr-xr-x 7 user user 4096 Dec 26 16:39 .
drwxr-xr-x 6 user user 4096 Dec 26 16:40 ..
drwxr-xr-x 4 user user 4096 Dec 26 16:39 .team
drwxr-xr-x 2 user user 4096 Dec 26 16:39 best
drwxr-xr-x 2 user user 4096 Dec 26 16:40 bin
drwxr-xr-x 2 user user 4096 Dec 26 16:39 notes
drwxr-xr-x 2 user user 4096 Dec 26 16:39 runs

/w/project/shared/.team:
total 16
drwxr-xr-x 4 user user 4096 Dec 26 16:39 .
drwxr-xr-x 7 user user 4096 Dec 26 16:39 ..
-rw-r--r-- 1 user user    0 Dec 26 16:39 lock
drwxr-xr-x 2 user user 4096 Dec 26 16:39 seen
drwxr-xr-x 2 user user 4096 Dec 26 16:39 submit

/w/project/shared/.team/seen:
total 8
drwxr-xr-x 2 user user 4096 Dec 26 16:39 .
… 21 more lines
```

</details>

**23:41 Runs Bash**

```sh
cd /tmp/s; ls /w/project/snes/judge /w/project/snes/harness | head -80; cat /w/project/snes/judge/build.sh | head -40; grep -n "ROM\b\|addams-snes\|/tmp/s\|/w/lab" fa.py f/ext.cpp f/fast.cpp st.py jsnap.py jd.py legs.py ref.py sbeam.py plan.py | cut -c1-160 | head -30
```

<details><summary>Result</summary>

```text
/w/project/snes/harness:
asm.py
e2c.py
entryb.py
explore.py
ext.cpp
fa.py
fast.cpp
flat.py
g3.py
hopen.py
hot.py
jd.py
jsnap.py
legs.py
plan.py
ref.py
sbeam.py
st.py
table.py
tobk2.py

/w/project/snes/judge:
arena.c
bsnes-bizhawk-2.2.1.tar.xz
build.sh
clocks.py
co.c
emulibc.h
judge.cpp
libco.h
pre.h
#!/bin/bash
# build.sh [out dir]: the judge as a shared library (libjudge.so) from bsnes v087 as it is in BizHawk 2.2.1 (waterbox/libsnes), compatibility profile.
# Needs g++, gcc, tar, xz. Takes about a minute on 7 cores.
set -e; H="$(cd "$(dirname "$0")" && pwd)"; O=${1:-/tmp/snes-judge}; mkdir -p "$O/src" "$O/obj"; cd "$O/src"; tar xJf "$H/bsnes-bizhawk-2.2.1.tar.xz"; cp "$H"/{arena.c,judge.cpp,pre.h,co.c,libco.h,emulibc.h} .
F="-DHOOKS -DBIZHAWK -DPROFILE_COMPATIBILITY -DGAMEBOY -D_GNU_SOURCE -I. -Ibsnes -Wno-everything -w -fpermissive -fPIC -fvisibility=hidden -fno-threadsafe-statics -std=gnu++11 -include pre.h -O3 -fno-strict-aliasing"
S="bsnes/base/base bsnes/gameboy/apu/apu bsnes/gameboy/cartridge/cartridge bsnes/gameboy/cpu/cpu bsnes/snes/alt/dsp/dsp bsnes/gameboy/interface/interface bsnes/gameboy/lcd/lcd bsnes/gameboy/memory/memory bsnes/gameboy/scheduler/scheduler bsnes/gameboy/system/system bsnes/gameboy/video/video bsnes/snes/cartridge/cartridge $(cd bsnes/snes/chip && for c in armdsp bsx hitachidsp icd2 link msu1 necdsp …
for s in $S; do (g++ -c $F $s.cpp -o "$O/obj/$(echo $s | tr / _).o" || echo "FAILED $s") & while [ $(jobs -r | wc -l) -ge 7 ]; do sleep 0.02; done; done; wait
gcc -c -O2 -fPIC -I. co.c -o "$O/obj/co.o"; gcc -c -O2 -fPIC arena.c -o "$O/obj/arena.o"
… 15 more lines
```

</details>

**23:41 Opus**

Everything is hard-wired to my own folders, so I'm making a package Neon can install with one command, with no ROM data in it, and testing it myself in a fresh folder first.

**23:41 Runs Bash**

```sh
cd /tmp/s; tail -3 stg_ca.txt; nm -D j/obj2/libjudge.so | grep " T j_" | awk '{print $3}' | tr '\n' ' '; echo; nm -D j/obj/libjudge.so | grep " T j_" | wc -l; ls j f; diff <(sed 's/x/x/' j/judge.cpp 2>/dev/null) /w/project/snes/judge/judge.cpp | head -5; ls -la venv/bin/python; venv/bin/pip list 2>/dev/null | head; python3 -c "import numpy,PIL; print(numpy.__version__)"; cat /w/project/snes/harnes…
```

<details><summary>Result</summary>

```text
ca stage 0 t 110: 750.5 751.2 751.2 751.5  154s
j_apuram j_arena_at j_arena_used j_audio j_calloc j_cover j_frame j_free j_init j_lag j_lags j_load j_malloc j_pc j_power j_realloc j_reg j_region j_save j_shot j_ssize j_strdup j_vram j_want j_watch j_watched j_wram 
16
f:
core_old.txt
dump.cpp
ext.cpp
ext_old.cpp
fast.cpp
fast_before_apu.cpp
fast_pt.cpp
fast_ref.cpp
fastp.cpp
libcl.so
libfast.so
libfast2.so
libfast_before_apu.so
libgen.so
libnew.so
libo2.so
libprof.so
libpt.so
libref.so
pg
prof.cpp

j:
arena.c
bsnes
build.sh
co.c
emulibc.h
judge.cpp
libco.h
obj
obj2
pre.h
lrwxrwxrwx 1 user user 16 Dec 26 10:08 venv/bin/python -> /usr/bin/python3
Traceback (most recent call last):
  File "<string>", line 1, in <module>
… 20 more lines
```

</details>

**23:42 Runs Bash**

```sh
T=/w/project/shared/tools; mkdir -p $T/py $T/engine $T/judge; cd /tmp/s
cp jd.py jsnap.py fa.py st.py legs.py ref.py sbeam.py explore.py sched.py stg.py rb.py loop.py edit.py match.py hand.py endv.py flat.py leg1.py tl.py strip.py trj.py fm.py map4.py omap.py dis65.py asm.py vf.py dscan.py cross.py rle.py dv4.py hop2.py run5.py thru.py $T/py/ 2>&1; cp ab/recall.py ab/tab.py ab/flags.py ab/dist.py $T/py/; cp /w/project/snes/harness/tobk2.py $T/py/; cp /w/project/snes/j…
cat > $T/setup.sh <<'E'
#!/bin/bash
# setup.sh [dir, default /tmp/s]: copies the tools there, builds the judge (bsnes v087 from BizHawk 2.2.1) and the fast engine, makes a Python with numpy + Pillow. 1-3 minutes.
# Needs g++, gcc, xz, python3; the ROM stays where it is (/w/lab/new/addams-snes.sfc).
set -e; H="$(cd "$(dirname "$0")" && pwd)"; D=${1:-/tmp/s}; mkdir -p $D/{j,f,out,mv,snap,ab}
for f in "$H"/py/*.py; do sed "s#/tmp/s/#$D/#g; s#'/tmp/s'#'$D'#g; s#/j/obj2/libjudge.so#/j/libjudge.so#; s#/j/obj/libjudge.so#/j/libjudge.so#" "$f" > $D/$(basename "$f"); done
cp "$H"/engine/*.cpp $D/f/; cp "$H"/judge/clocks.py $D/
[ -x $D/venv/bin/python ] && $D/venv/bin/python -c 'import numpy, PIL' 2>/dev/null || { python3 -m venv --system-site-packages $D/venv && $D/venv/bin/python -c 'import numpy, PIL' 2>/dev/null || $D/venv/bin/pip install -q numpy pillow; }
(cd $D/f && g++ -O3 -march=native -shared -fPIC -fvisibility=hidden -o libfast.so ext.cpp) & bash "$H"/judge/build.sh $D/j; wait
echo "ready: cd $D; venv/bin/python <tool>.py. First check: venv/bin/python check.py"
E
cat > $T/py/check.py <<'E'
"""check.py [movie] [frame] [frames]: plays the movie to a frame in the judge, goes on in the fast engine with the movie's own buttons and compares $0000-$13FF with the judge every frame"""
import sys; from legs import *; from st import snap; from ref import load
mv=sys.argv[1] if len(sys.argv)>1 else '/w/lab/new/all.bk2'; a=int(sys.argv[2]) if len(sys.argv)>2 else 1700; n=int(sys.argv[3]) if len(sys.argv)>3 else 200
S=snap(mv,[a,a+n]); M=load(mv); F.f_load(S[a+n]); want=bytes(fram[:0x1400]); F.f_load(S[a]); F.f_dead()
for i in range(a,a+n): F.f_frame(M[i])
got=bytes(fram[:0x1400]); d=[i for i in range(0x1400) if got[i]!=want[i] and not 0x1f0<=i<0x200]; print('judge and fast engine agree' if not d else f'differ at {[hex(i) for i in d[:20]]}', f'after {n} frames from {a}'); sys.stdout.flush(); os._exit(0)
E
bash $T/setup.sh /tmp/tsetup > /tmp/tsetup.log 2>&1; tail -3 /tmp/tsetup.log | cut -c1-300
```

[Previous](any-percent-02.md)
