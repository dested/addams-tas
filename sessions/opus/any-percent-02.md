# Opus, any% on the SNES, part 2 of 3

[Previous](any-percent-01.md) · [Next](any-percent-03.md)

**18:38 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/shaft2.py').read()
s=s.replace("&(f[:,28]!=2)&(f[:,4]==0),max=60,linger=16,keep=900","&(f[:,28]!=2)&(f[:,4]==0)&(low(f)>=SA)&(low(f)<=SB),max=60,linger=14,keep=900").replace("seed,W=int(sys.argv[1]),int(sys.argv[2]);","seed,W=int(sys.argv[1]),int(sys.argv[2]); SA,SB=int(sys.argv[4]),int(sys.argv[5]);")
s=s.replace("print(sorted(Counter(","print(sorted(Counter(",1); open('/tmp/s/shaft2.py','w').write(s)
E
(timeout 115 venv/bin/python shaft2.py 0 2500 5564 43 48 > out/s0.log 2>&1 & timeout 115 venv/bin/python shaft2.py 1 2500 5564 49 74 > out/s1.log 2>&1 & wait); cat out/s0.log out/s1.log | grep -v "^  File\|Trace\|\^" | cut -c1-1200
```

<details><summary>Result</summary>

```text
/bin/bash: line 6: 19509 Aborted                    timeout 115 venv/bin/python shaft2.py 0 2500 5564 43 48 > out/s0.log 2>&1
/bin/bash: line 6: 19510 Aborted                    timeout 115 venv/bin/python shaft2.py 1 2500 5564 49 74 > out/s1.log 2>&1
  leg 0: nothing [216, 1136, -1, 0, 0, 0] 23s
    r=legs(bm,s,L[:1],seed,W); print(sorted(Counter((int(f[15])&255,int(f[24])&15) for q,f in r).items()))
TypeError: 'NoneType' object is not iterable
  leg 0: nothing [220, 1136, -1, 0, 0, 0] 24s
    r=legs(bm,s,L[:1],seed,W); print(sorted(Counter((int(f[15])&255,int(f[24])&15) for q,f in r).items()))
TypeError: 'NoneType' object is not iterable
Shell cwd was reset to /w/project
```

</details>

**18:39 Runs Bash**

```sh
cd /tmp/s; cat > entry.py <<'E'
"""which (screen height, camera fraction) can he have on the floor of row 73, and how soon? """
import pickle; from explore import *; from st import snap
fr,maxf,tm,cap,seed=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); s=snap('/w/lab/new/any.bk2',[fr]); X=Explorer(cap,12,4); A=[mask(a) for a in ('R','L','.','LR','LB','B','D','l','r')]
F.f_load(s[fr]); c0=int(fram[0x84]); had=set()
def watch(f):
    w=(f[:,1]==1136)&(f[:,4]==0)&(f[:,28]!=2)&(f[:,0]<262); o=np.zeros(len(f),bool)
    for i in np.nonzero(w)[0]:
        k=(int(f[i,15])&255,int(f[i,24])&15,int(f[i,0])>>3)
        if k not in had and o.sum()<4: had.add(k); o[i]=True
    return o
def prune(f): y=f[:,1]; return (f[:,11]<c0)|(y>95*16)|(f[:,0]>275)|((y<18*16)&(y>70))|(f[:,0]<195)|(y<16)
out=X.run(s[fr],A,maxf=maxf,k=1,tmax=tm,seed=seed,prune=prune,watch=watch)
b={}
for T,q,f in X.marks: b.setdefault((int(f[15])&255,int(f[24])&15),[]).append((T,int(f[0])))
for k in sorted(b): print(k,min(b[k]),len(b[k]),end=' | ')
print(); pickle.dump(X.marks,open(f'out/entry_{fr}_{seed}.pkl','wb')); X.bm.close(); sys.stdout.flush(); os._exit(0)
E
(timeout 100 venv/bin/python entry.py 5564 60 60 10000 0 > out/e0.log 2>&1 & timeout 100 venv/bin/python entry.py 5559 60 60 10000 1 > out/e1.log 2>&1 & wait); cat out/e0.log out/e1.log
```

<details><summary>Result</summary>

```text
  out of time at 50
  288 places in 50 frames, 64s, 28181 fps
(25, 7) (40, 228) 7 | (39, 9) (50, 227) 1 | (41, 7) (39, 234) 8 | (222, 2) (42, 229) 1 | (237, 3) (46, 222) 1 | (238, 2) (38, 223) 8 | (239, 1) (48, 223) 2 | (240, 0) (45, 227) 5 | (241, 15) (43, 228) 6 | (242, 14) (35, 221) 8 | 
  nothing new at 1
  0 places in 1 frames, 0s, 2012 fps
Shell cwd was reset to /w/project
```

</details>

**18:48 Runs Bash**

```sh
cd /tmp/s; cat > l1.py <<'E'
import pickle; from legs import *
s=snap('/w/lab/new/any.bk2',[5564])[5564]; r=pickle.load(open('out/shaft1_0.pkl','rb')); n=0
r.sort(key=lambda z:-z[1][0])
for q,f in r[:3]:
    print('T',len(q),f[[0,1,2,3,4,15]].tolist(),end=' : ')
    for seq in ('R','L','B'):
        F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q]; print(seq,end=' ')
        for i in range(4): F.f_frame(mask(seq)); g=feat(); print(g[[0,1,2,3,4,28]].tolist(),end=' ')
    print()
q,f=r[0]; F.f_load(s); F.f_dead()
for i,a in enumerate(q):
    F.f_frame(a); f=feat()
    if i>26: print(i+1,name(a),f'x{f[0]} y{f[1]}({f[1]/16:.2f}) s{f[15]&255} f{int(f[24])&15} v{f[2]},{f[3]} st{f[4]} c{f[28]}',end=' | ')
sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python l1.py; grep -n "1[78]00\b" /dev/null; timeout 30 venv/bin/python - <<'E'
import re
t=open('/tmp/s/dis.txt').read().split('\n')
# who calls around slopes: find 'b9f6'
i=[k for k,l in enumerate(t) if l.startswith('00b9f6')][0]
print('\n'.join(x[:60] for x in t[i:i+75]))
E
```

<details><summary>Result</summary>

```text
T 75 [161, 1608, 2, 1, 2, 1535] : R [163, 1866, 2, 2, 2, 0] [165, 2121, 2, 0, 0, 2] [165, 2096, 0, 0, 0, 2] [166, 2080, 1, 0, 0, 0] L [163, 1866, 2, 2, 2, 0] [165, 2121, 2, 0, 0, 2] [165, 2096, 0, 0, 0, 2] [165, 2080, 0, 0, 0, 0] B [163, 1866, 2, 2, 2, 0] [165, 2121, 2, 0, 0, 2] [165, 2096, 0, 0, 1, 2] [165, 2092, 0, -4, 1, 0] 
T 75 [161, 1608, 2, 1, 2, 1535] : R [163, 1866, 2, 2, 2, 0] [165, 2121, 2, 0, 0, 2] [165, 2096, 0, 0, 0, 2] [166, 2080, 1, 0, 0, 0] L [163, 1866, 2, 2, 2, 0] [164, 2121, 1, 0, 0, 2] [164, 2096, 0, 0, 0, 2] [164, 2080, 0, 0, 0, 0] B [163, 1866, 2, 2, 2, 0] [165, 2121, 2, 0, 0, 2] [165, 2096, 0, 0, 1, 2] [165, 2092, 0, -4, 1, 0] 
T 75 [161, 1608, 2, 1, 2, 1535] : R [163, 1866, 2, 2, 2, 0] [165, 2121, 2, 0, 0, 2] [165, 2096, 0, 0, 0, 2] [166, 2080, 1, 0, 0, 0] L [162, 1866, 1, 2, 2, 0] [163, 2121, 1, 0, 0, 2] [163, 2096, 0, 0, 0, 2] [163, 2080, 0, 0, 0, 0] B [163, 1866, 2, 2, 2, 0] [164, 2121, 1, 0, 0, 2] [164, 2096, 0, 0, 1, 2] [164, 2092, 0, -4, 1, 0] 
28 L x237 y1312(82.00) s217 f7 v0,0 st0 c2 | 29 D x237 y1296(81.00) s201 f7 v0,0 st3 c2 | 30 D x237 y1280(80.00) s185 f7 v0,0 st3 c2 | 31 LR x225 y1280(80.00) s185 f7 v0,0 st3 c2 | 32 D x225 y1264(79.00) s169 f7 v0,0 st3 c2 | 33 D x225 y1248(78.00) s153 f7 v0,0 st3 c2 | 34 D x225 y1232(77.00) s137 f7 v0,0 st3 c2 | 35 LR x213 y1232(77.00) s137 f7 v0,0 st3 c2 | 36 D x213 y1216(76.00) s121 f7 v0,0 st…
[74 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

### 18:48 To Opus

```text
Everything of yours stood still from 11:40 because the owner was recording. Commands with a time limit may have run out because of that, not because of a fault. Check what is still running, start again what you need, and go on.
```

**18:48 Opus**

Understood. I'm checking what survived the pause, then I'll restart what I need.

**18:48 Runs Bash**

```sh
date; uptime; ps -eo pid,ppid,etimes,stat,pcpu,args | grep "/tmp/s\|venv/bin/python" | grep -v grep | cut -c1-120; ls -la --time-sort=yes /tmp/s/out 2>/dev/null | head -8 || ls -lat /tmp/s/out | head -8; ls -la /w/project/snes
```

<details><summary>Result</summary>

```text
Sat Dec 26 11:48:34 MST 2026
 11:48:34 up 5 days, 17:08,  0 users,  load average: 26.91, 59.56, 77.64
total 28
drwxr-xr-x 5 user user 4096 Dec 26 10:20 .
drwxr-xr-x 5 user user 4096 Dec 26 10:09 ..
-rw-r--r-- 1 user user 6097 Dec 26 11:13 NOTES.md
drwxr-xr-x 2 user user 4096 Dec 26 10:09 judge
drwxr-xr-x 2 user user 4096 Dec 26 10:09 runs
drwxr-xr-x 2 user user 4096 Dec 26 10:09 shots
```

</details>

**18:48 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00b94d" dis.txt | cut -d: -f1); sed -n "$L,$((L+75))p" dis.txt | cut -c1-60; L=$(grep -n "^00ba7f" dis.txt | cut -d: -f1); sed -n "$L,$((L+60))p" dis.txt | cut -c1-60
```

<details><summary>Result</summary>

```text
[46 lines of game data left out]

; <- b5c1 bcd4
[89 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**18:49 Runs Bash**

```sh
cd /tmp/s; cat > shaft3.py <<'E'
from legs import *; from collections import Counter
seed,W=int(sys.argv[1]),int(sys.argv[2]); fr=5564
s=snap('/w/lab/new/any.bk2',[fr])[fr]; F.f_load(s); cap=int(fram[0x84]); bm=Beam(W,12,4)
low=lambda f:f[:,15]&255; i8=np.int64
fine=lambda f:((f[:,1].astype(i8)+256)&4095)*(1<<24)+((f[:,0].astype(i8)>>1)&255)*(1<<17)+(f[:,2]+8)*4096+low(f)*16+(f[:,24]&15); fine.cap=2
mid=lambda f:np.abs(f[:,0]-150)*0.15
L=[dict(score=lambda f:np.where(f[:,1]>1000,np.abs(f[:,1]-1136)/16,40)+np.maximum(0,f[:,0]-190)/12,goal=lambda f:(f[:,1]==1136)&(f[:,28]!=2)&((f[:,4]==0)|(f[:,4]==3))&(low(f)>=35)&(low(f)<=60),max=50,linger=10,keep=900,carry=900,bucket=fine,acts=('L','R','.','LR','D','B','l'),prune=lambda f:f[:,11]<cap),
   # hop: must be rising or falling with the chain alive when it fires, x 145..159, moving right
   dict(score=lambda f:np.where(f[:,2]<0,np.maximum(0,f[:,0]-146)*0.25+3-f[:,2]*0+6,np.maximum(0,152-f[:,0])*0.15+np.maximum(0,f[:,0]-159)*0.5+(3-f[:,2])*2)+np.where(f[:,1]>1300,-30,0),goal=lambda f:(f[:,1]>=1840)&(f[:,1]<=1904)&(f[:,28]!=2)&(f[:,4]==0),max=60,linger=8,keep=400,carry=300,bucket=fine,acts=('L','LB','.','R','LR','B','RB'),prune=lambda f:(f[:,11]<cap)|((f[:,28]==2)&(f[:,1]>1200))|(f[…
   dict(score=lambda f:np.abs(f[:,0]-212)*0.25+np.abs(f[:,1]-1904)*0.25+lost(f),to=0xc6,max=60,linger=3,acts=('R','RB','.','U','RU','LR','B'))]
r=legs(bm,s,L,seed,W)
if r: save(f'shaft3_{fr}_{seed}',r); print(fr+len(r[0][0]),r[0][1][:12].tolist()); print(' '.join(name(a) for a in r[0][0]))
bm.close(); sys.stdout.flush(); os._exit(0)
E
(timeout 115 venv/bin/python shaft3.py 0 3000 > out/s0.log 2>&1 & timeout 115 venv/bin/python shaft3.py 1 3000 > out/s1.log 2>&1 & wait); cat out/s0.log out/s1.log | cut -c1-900
```

<details><summary>Result</summary>

```text
  leg 0: nothing [189, 1136, -1, 0, 0, 0] 9s
  leg 0: nothing [187, 1136, -1, 0, 0, 0] 9s
Shell cwd was reset to /w/project
```

</details>

**18:49 Runs Bash**

```sh
cd /tmp/s; sed -e "s/w=(f\[:,1\]==1136)&(f\[:,4\]==0)/lo=f[:,15]\&255; w=(f[:,1]==1136)\&(lo>=35)\&(lo<=60)\&((f[:,4]==0)|(f[:,4]==3))/" -e "s/k=(int(f\[i,15\])&255,int(f\[i,24\])&15,int(f\[i,0\])>>3)/k=(int(f[i,15])\&255,int(f[i,24])\&15,int(f[i,0])>>1,int(f[i,2]),int(f[i,4]),int(f[i,31])>>2)/" -e "s/(f\[:,0\]<195)/(f[:,0]<150)/" -e "s/o.sum()<4/o.sum()<12/" -e "s#out/entry_#out/entryb_#" -e "s/o…
sed -i "s/prune=prune,watch=watch)/prune=prune,watch=watch,prefer=lambda g:np.maximum(0,g[:,0]-190)*0.05*(g[:,1]<1330)-np.where((g[:,1]>1136)\&(g[:,1]<1340),10,0))/" entryb.py
timeout 100 venv/bin/python entryb.py 5564 52 60 10000 0 | cut -c1-600; venv/bin/python - <<'E'
import pickle
m=pickle.load(open('/tmp/s/out/entryb_5564_0.pkl','rb')); print(len(m)); b={}
for T,q,f in m:
    k=int(f[0])>>3<<3; b[k]=min(b.get(k,99),T)
print(sorted(b.items()))
E
```

<details><summary>Result</summary>

```text
  381 places in 52 frames, 40s, 53803 fps
(39, 9) (50, 226) 3 | (41, 7) (39, 232) 165 | 
168
[(152, 46), (160, 44), (168, 45), (176, 44), (184, 43), (192, 42), (200, 42), (208, 41), (216, 40), (224, 40), (232, 39), (240, 40), (248, 43)]
Shell cwd was reset to /w/project
```

</details>

**18:50 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/shaft3.py').read()
i=s.index("r=legs("); s=s[:i]+"""mk=pickle.load(open('out/entryb_5564_0.pkl','rb')); st=[]
for T,q,f in mk: F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q]; st.append((csave(),tuple(q)))
if seed%3==1: st=[z for z in st if len(z[1])<=43]
if seed%3==2: st=[z for z in st if len(z[1])>=44]
# all starts at one clock: wait is not possible, so group by length
r=[]
from itertools import groupby
st.sort(key=lambda z:len(z[1])); gs=[(n,list(g)) for n,g in groupby(st,key=lambda z:len(z[1]))]
for n,g in gs[:6]:
    o=legs(bm,s,L[1:2],seed,W,starts=g); print('from',n,len(g),'->',o and (len(o[0][0]),o[0][1][:6].tolist()),flush=True); r+=o or []
r.sort(key=lambda z:len(z[0])); pickle.dump(r,open(f'out/shaft3a_{seed}.pkl','wb'))
if r:
    st=[]
    for q,f in r[:300]: F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q]; st.append((csave(),tuple(q)))
    st.sort(key=lambda z:len(z[1])); n=len(st[0][1]); 
    r=[]
    for n,g in [(n,list(g)) for n,g in groupby(st,key=lambda z:len(z[1]))][:4]: r+=legs(bm,s,L[2:],seed,600,starts=g) or []
    r.sort(key=lambda z:len(z[0]))
if r: save(f'shaft3_{fr}_{seed}',r); print(fr+len(r[0][0]),r[0][1][:12].tolist()); print(' '.join(name(a) for a in r[0][0]))
bm.close(); sys.stdout.flush(); os._exit(0)
"""; open('/tmp/s/shaft3.py','w').write(s)
E
(timeout 115 venv/bin/python shaft3.py 1 2000 > out/s0.log 2>&1 & timeout 115 venv/bin/python shaft3.py 2 2000 > out/s1.log 2>&1 & wait); cat out/s0.log out/s1.log | cut -c1-900
```

<details><summary>Result</summary>

```text
  leg 0: nothing [150, 1415, 1, -2, 2, 5] 9s
from 39 12 -> None
  leg 0: nothing [154, 1160, 2, 0, 2, 254] 10s
from 40 12 -> None
  leg 0: nothing [159, 1136, 3, 0, 1, 8] 11s
from 41 12 -> None
  leg 0: nothing [152, 1426, 0, 2, 2, 249] 14s
from 42 12 -> None
  leg 0: nothing [155, 1408, 2, 1, 2, 251] 13s
from 43 12 -> None
  leg 0: 24 ways, first after 96 at [160, 1904, 1, 0, 0, 0] 11s
from 44 12 -> (96, [160, 1904, 1, 0, 0, 0])
  leg 0: 36 ways, first after 95 at [161, 1904, 2, 0, 0, 0] 10s
from 45 12 -> (95, [161, 1904, 2, 0, 0, 0])
  leg 0: 12 ways, first after 102 at [160, 1904, 1, 0, 0, 0] 11s
from 46 12 -> (102, [160, 1904, 1, 0, 0, 0])
  leg 0: 60 ways, first after 92 at [160, 1904, 1, 0, 0, 0] 12s
from 47 12 -> (92, [160, 1904, 1, 0, 0, 0])
  leg 0: 45 ways, first after 93 at [160, 1904, 1, 0, 0, 0] 11s
from 48 12 -> (93, [160, 1904, 1, 0, 0, 0])
  leg 0: 29 ways, first after 93 at [160, 1904, 1, 0, 0, 0] 10s
from 49 12 -> (93, [160, 1904, 1, 0, 0, 0])
  leg 0: 20 ways, first after 118 at [212, 1904, 1, 0, 0, 0] 2s
  leg 0: 16 ways, first after 116 at [210, 1904, 1, 0, 0, 0] 1s
  leg 0: 24 ways, first after 117 at [211, 1904, 1, 0, 0, 0] 1s
  leg 0: 18 ways, first after 115 at [211, 1904, 1, 0, 0, 0] 1s
5679 [211, 1904, 1, 0, 0, 0, 14, 0, 12, 6, 1, 4]
LR R LR R LR R r . . LR L LR LR D R R R L LR L LR LR LR R . . L D R R R R D D D D D D r D R R R L R D . . . L L R L R B LB L LB R L LR L LB LR LR . R LB RB RB LB RB LB RB . L LR B R B . R L LR . . B B . R . . LR LR RB LR UR R LR R R LR LR UR LR R LR LR LR LR LR R LR LR UR
Shell cwd was reset to /w/project
```

</details>

**18:51 Opus**

The first full path works: he reaches the Mine Shaft exit door at frame 5,679, against 5,794 in their run. Next I'm splicing it into their movie to see whether the rest still plays in the judge.

**18:51 Runs Bash**

```sh
cd /tmp/s; cat > splice.py <<'E'
"""splice.py: play movie prefix + new part in the judge; then their inputs from their control frame of the next room, trying several shifts"""
import sys,pickle; from jd import *
import numpy as np
J.j_init if False else None
def s8(v): return int(v)-256*(v>127)
E
sed -n 1,60p jd.py; sed -n 1,30p jsnap.py; sed -n 1,30p st.py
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
"""snapshots of the judge"""
import os; os.environ['JUDGE'] = '/tmp/s/j/obj2/libjudge.so'
from jd import *
import re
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
… 31 more lines
```

</details>

**18:51 Runs Bash**

```sh
cd /tmp/s; cat table.py | head -40; timeout 30 venv/bin/python table.py any | head -60 | cut -c1-160
```

<details><summary>Result</summary>

```text
import numpy as np,sys,json
from jd import load,name
NM={'1.0':'Addams Residence','0.0':'Hall of Stairs','0.8':'Living room','0.1':'Conservatory','6.6':'Music Room','4.0':'Chain Room','4.1':'Amazing Chains','4.2':'Hall of Chains','4.3':'Steps Down','4.4':'Chain of Coins','c.0':'Caves','c.2':'Down Deeper','c.3':'Catacombs','c.5':'Mine Shaft','c.6':'Big Cavern','c.8':'Volcanoes','c.9':'To the River','c.a':'Gondola','e.0':"Addams' Vault",'e.1':'Treasur…
def splits(lo,n):
    """rooms: [name, frame of entry (door taken), first frame in control, frame it is left]"""
    out=[]; cur=None
    for i in range(1,len(lo)):
        r=lo[i]; k=f'{r[0x8a]:x}.{r[0x8b]:x}'; ctl=r[0x89]==0 and r[0xb4]==1 and r[0x5e]==0
        if i<350 or k not in NM: continue
        if k!=cur: out.append([k,i,None,None]); cur=k; 
        if ctl and out[-1][2] is None: out[-1][2]=i
        if len(out)>1 and out[-2][3] is None: out[-2][3]=out[-1][1]
    return out
if __name__=='__main__':
    which=sys.argv[1]; lo=np.load(f'/tmp/s/out/{which}.lo.npy',mmap_mode='r'); lag=np.load(f'/tmp/s/out/{which}.lag.npy'); m=load(f'/w/lab/new/{which}.bk2') if which in('any','all') else load(sys.argv[2])
    s8=lambda v:int(v)-256*(int(v)>127); tot=0
    end=next(i for i in range(1,len(lo)) if lo[i][0x12d]==5)
    print('room                  enter control  leave  play  load lag  |v|avg  slow stop'); 
    for k,a,c,b in splits(lo,len(m)):
        b=b or end; c=c or a; v=[abs(s8(lo[i][0x7f])) for i in range(c,b)]; cap=int(lo[b-1][0x84]); slow=sum(1 for q in v if 0<q<cap); stop=sum(1 for q in v if q==0)
        print(f'{k} {NM[k]:17s} {a:6d} {c:6d} {b:6d} {b-c:5d} {c-a:5d} {int(lag[a:b].sum()):3d}  {sum(v)/max(1,len(v)):6.2f} {slow:5d} {stop:4d}')
    print('last input',len(m),'ending',end,'lag up to the ending',int(lag[:end].sum()))
room                  enter control  leave  play  load lag  |v|avg  slow stop
0.0 Hall of Stairs       350    350    361    11     0   0    0.00     0   11
1.0 Addams Residence     361    571    596    25   210   0    0.00     0   25
0.0 Hall of Stairs       596    757    830    73   161   0    1.89     8    0
0.8 Living room          830    914    993    79    84   0    2.06    53    1
0.1 Conservatory         993   1078   1079     1    85   0    0.00     0    1
0.8 Living room         1079   1162   1243    81    83   0    2.23    70    1
0.0 Hall of Stairs      1243   1328   1414    86    85   0    1.86    79    7
6.6 Music Room          1414   1598   1705   107   184   0    2.36    42   19
4.0 Chain Room          1705   1885   2048   163   180   0    2.32   102   16
4.1 Amazing Chains      2048   2182   2270    88   134   0    1.85    71   17
4.2 Hall of Chains      2270   2330   2580   250    60   0    3.00   132    3
4.3 Steps Down          2580   2711   2779    68   131   0    2.35    48    8
4.4 Chain of Coins      2779   2838   3220   382    59   0    1.51   320   62
c.0 Caves               3220   3434   4194   760   214   0    3.99     3    0
c.2 Down Deeper         4194   4305   4442   137   111   0    2.23    99   18
c.3 Catacombs           4442   4557   5366   809   115   0    3.78   105    3
c.5 Mine Shaft          5366   5483   5794   311   117   0    1.70   216   73
… 9 more lines
```

</details>

**18:52 Runs Bash**

```sh
cd /tmp/s; cat > plan.py <<'E'
"""plan.py: a run as a list of rooms (inputs from the first frame in control to the door), played in the judge. Loads are filled with nothing pressed.
theirs() cuts their movie into that form. play(P) -> report, full input list, low memory per frame."""
from jsnap import *; from table import NM; import pickle, time
LO=np.load('/tmp/s/out/any.lo.npy',mmap_mode='r'); M=load('/w/lab/new/any.bk2')
def theirs():
    from table import splits
    sp=splits(LO,len(M)); out=[]
    for k,a,c,b in sp[1:]:                       # the first entry is the title's leftovers
        c=c or a; out.append(dict(room=k,inp=tuple(M[c:(b if b else len(M))]),src='theirs',enter=a,control=c,leave=b))
    return M[:sp[1][1]],out                      # everything up to entering the first room, then rooms
def play(head,P,start=None,stop=None,verbose=True,full=None,extra=0):
    """plays; returns dict(frames, rows=[(room, enter, control, leave)], ok, ending)"""
    w=wram(); rows=[]; seq=[]; 
    def fr(a): J.j_frame(a); seq.append(a)
    rm=lambda:f'{w[0x8a]:x}.{w[0x8b]:x}'
    ctl=lambda:w[0x89]==0 and w[0xb4]==1 and w[0x5e]==0
    for a in head: fr(a)
    ok=True
    for i,p in enumerate(P):
        ent=len(seq); n=0
        if rm()!=p['room']: print(f'expected {p["room"]}, is in {rm()} at {ent}'); ok=False; break
        while not ctl() and n<400: fr(0); n+=1
        if n>=400: print('no control in',p['room']); ok=False; break
        c=len(seq); last=i==len(P)-1; left=None
        for a in p['inp']:
            if w[0x5e] or w[0x74]==15 and not last: print(f'died in {p["room"]} at {len(seq)}'); ok=False; break
            fr(a)
            if rm()!=p['room'] and not last: left=len(seq); break
        rows.append((p['room'],ent,c,left))
        if last: break
        if left is None and ok:
            for _ in range(3):
                fr(0)
                if rm()!=p['room']: left=len(seq); rows[-1]=(p['room'],ent,c,left); break
        if left is None: print(f'did not leave {p["room"]}: x {int(w[0x6e])|int(w[0x6f])<<8}+{w[0x9b]} y {int(w[0x70])|int(w[0x71])<<8} at {len(seq)}'); ok=False; break
    last=max(j for j,a in enumerate(seq) if a)+1; end=None
    if ok:
        for j in range(3000):
            if w[0x12d]==5: end=len(seq); break
            J.j_frame(0); seq.append(0)
        ok=end is not None
    return dict(ok=ok,rows=rows,inputs=seq[:last],a=last,b=end)
def report(r,ref=None):
    for q,(k,e,c,l) in enumerate(r['rows']): print(f'{k} {NM.get(k,"?"):17s} enter {e:6d} control {c:6d} leave {l}',end=''); print('' if ref is None else f'   {(l or 0)-(ref[q].get("leave") or 0):+d}')
    print('ok' if r['ok'] else 'NOT OK','last button',r['a'],'ending',r['b'],flush=True)
if __name__=='__main__':
    jinit(); h,P=theirs(); t=time.time(); r=play(h,P); report(r,P); print(f'{time.time()-t:.0f}s'); sys.stdout.flush() if 'sys' in globals() else None; os._exit(0)
E
sed -i 's/^import re$/import re, sys/' jsnap.py; timeout 110 venv/bin/python plan.py
```

<details><summary>Result</summary>

```text
no control in 1.0
NOT OK last button 361 ending None
1s
Shell cwd was reset to /w/project
```

</details>

**18:52 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/plan.py').read()
s=s.replace("    return M[:sp[1][1]],out ","    out=out[1:]; return M[:out[0]['enter']],out ")
open('/tmp/s/plan.py','w').write(s)
E
timeout 110 venv/bin/python plan.py; venv/bin/python -c "
from plan import *
h,P=theirs()
for p in P: print(p['room'],[name(a) for a in M[p['enter']:p['control']] if a][:6],len([1 for a in M[p['enter']:p['control']] if a]))
import os; os._exit(0)" 2>&1 | head -30
```

<details><summary>Result</summary>

```text
0.0 Hall of Stairs    enter    596 control    757 leave 830   +0
0.8 Living room       enter    830 control    918 leave 997   +4
0.1 Conservatory      enter    997 control   1082 leave 1083   +4
0.8 Living room       enter   1083 control   1166 leave 1247   +4
0.0 Hall of Stairs    enter   1247 control   1332 leave 1418   +4
6.6 Music Room        enter   1418 control   1602 leave 1709   +4
4.0 Chain Room        enter   1709 control   1889 leave 2052   +4
4.1 Amazing Chains    enter   2052 control   2186 leave 2274   +4
4.2 Hall of Chains    enter   2274 control   2334 leave 2584   +4
4.3 Steps Down        enter   2584 control   2715 leave 2783   +4
4.4 Chain of Coins    enter   2783 control   2842 leave 3224   +4
c.0 Caves             enter   3224 control   3438 leave 4198   +4
c.2 Down Deeper       enter   4198 control   4309 leave 4446   +4
c.3 Catacombs         enter   4446 control   4561 leave 5370   +4
c.5 Mine Shaft        enter   5370 control   5487 leave 5798   +4
c.6 Big Cavern        enter   5798 control   5911 leave 6676   +4
c.8 Volcanoes         enter   6676 control   6789 leave 7571   +4
c.9 To the River      enter   7571 control   7684 leave 8460   +4
c.a Gondola           enter   8460 control   8571 leave 9327   +4
e.0 Addams' Vault     enter   9327 control   9490 leave 9526   +4
e.1 Treasury          enter   9526 control   9580 leave 10096   +4
e.2 Nasty Judge       enter  10096 control  10236 leave None   +0
ok last button 10387 ending 11795
33s
Shell cwd was reset to /w/project
```

</details>

**18:52 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/plan.py').read()
s=s.replace("src='theirs',","src='theirs',pre=tuple(M[a:c]),")
s=s.replace("while not ctl() and n<400: fr(0); n+=1","pre=p.get('pre',())\n        while not ctl() and n<400: fr(pre[n] if n<len(pre) else 0); n+=1")
open('/tmp/s/plan.py','w').write(s)
E
cat > try1.py <<'E'
from plan import *
h,P=theirs(); r=pickle.load(open('out/shaft3_5564_1.pkl','rb')); n,q,f=r[0]
i=[k for k,p in enumerate(P) if p['room']=='c.5'][0]; p=P[i]; P[i]=dict(p,inp=tuple(M[p['control']:5564])+tuple(q)+(0,),src='new')
r=play(h,P); report(r,P); pickle.dump((h,P,r),open('out/run1.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
timeout 110 venv/bin/python try1.py
```

<details><summary>Result (failed)</summary>

```text
Exit code 134
Traceback (most recent call last):
  File "/tmp/s/try1.py", line 2, in <module>
    h,P=theirs(); r=pickle.load(open('out/shaft3_5564_1.pkl','rb')); n,q,f=r[0]
                                ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'out/shaft3_5564_1.pkl'
/bin/bash: line 13: 19981 Aborted                    timeout 110 venv/bin/python try1.py
```

</details>

**18:52 Runs Bash**

```sh
cd /tmp/s; sed -i 's/shaft3_5564_1/shaft3_5564_2/' try1.py; ls -la out/shaft3* | head; timeout 110 venv/bin/python try1.py
```

<details><summary>Result (failed)</summary>

```text
Exit code 134
-rw-r--r-- 1 user user 31126 Dec 26 11:51 out/shaft3_5564_2.pkl
-rw-r--r-- 1 user user     5 Dec 26 11:51 out/shaft3a_1.pkl
-rw-r--r-- 1 user user 72867 Dec 26 11:51 out/shaft3a_2.pkl
Traceback (most recent call last):
  File "/tmp/s/try1.py", line 4, in <module>
    r=play(h,P); report(r,P); pickle.dump((h,P,r),open('out/run1.pkl','wb')); sys.stdout.flush(); os._exit(0)
  File "/tmp/s/plan.py", line 13, in play
    w=wram(); rows=[]; seq=[];
  File "/tmp/s/jd.py", line 21, in wram
    def wram(): return np.ctypeslib.as_array(J.j_wram(), (0x20000,))
                       ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/s/venv/lib/python3.14/site-packages/numpy/ctypeslib/_ctypeslib.py", line 557, in as_array
    obj = ctypes.cast(obj, p_arr_type).contents
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: NULL pointer access
/bin/bash: line 1: 20009 Aborted                    timeout 110 venv/bin/python try1.py
```

</details>

**18:52 Runs Bash**

```sh
cd /tmp/s; sed -i 's/^h,P=theirs();/jinit(); h,P=theirs();/' try1.py; timeout 110 venv/bin/python try1.py
```

<details><summary>Result</summary>

```text
died in c.6 at 6115
did not leave c.6: x 120+143 y 164 at 6115
0.0 Hall of Stairs    enter    596 control    757 leave 830   +0
0.8 Living room       enter    830 control    914 leave 993   +0
0.1 Conservatory      enter    993 control   1078 leave 1079   +0
0.8 Living room       enter   1079 control   1162 leave 1243   +0
0.0 Hall of Stairs    enter   1243 control   1328 leave 1414   +0
6.6 Music Room        enter   1414 control   1598 leave 1705   +0
4.0 Chain Room        enter   1705 control   1885 leave 2048   +0
4.1 Amazing Chains    enter   2048 control   2182 leave 2270   +0
4.2 Hall of Chains    enter   2270 control   2330 leave 2580   +0
4.3 Steps Down        enter   2580 control   2711 leave 2779   +0
4.4 Chain of Coins    enter   2779 control   2838 leave 3220   +0
c.0 Caves             enter   3220 control   3434 leave 4194   +0
c.2 Down Deeper       enter   4194 control   4305 leave 4442   +0
c.3 Catacombs         enter   4442 control   4557 leave 5366   +0
c.5 Mine Shaft        enter   5366 control   5483 leave 5679   -115
c.6 Big Cavern        enter   5679 control   5792 leave None   -6672
NOT OK last button 6115 ending None
Shell cwd was reset to /w/project
```

</details>

**18:53 Opus**

The judge confirms it: the Mine Shaft exit comes 115 frames earlier than theirs. The copied inputs die in the next room, so I'm finding out why.

**18:53 Runs Bash**

```sh
cd /tmp/s; cat > cmproom.py <<'E'
"""cmproom.py <run.pkl> <room index>: where does the replay of their inputs leave their path?"""
from plan import *
jinit(); h,P,r=pickle.load(open(sys.argv[1],'rb')); i=int(sys.argv[2]); w=wram(); seq=r['inputs']; c=r['rows'][i][2]; tc=P[i]['control']
for a in seq[:c]: J.j_frame(a)
g=lambda r:(int(r[0x6e])+256*int(r[0x6f])+int(r[0x9b])+256*int(r[0x9c])&65535,int(r[0x70])+256*int(r[0x71])+int(r[0x9d])+256*int(r[0x9e])&65535,int(r[0x7f]),int(r[0x74]),int(r[0xc3]),int(r[0xc6]))
d=[a for a in range(0x2000) if w[a]!=LO[tc][a]]; print('different at control',len(d),[f'{a:04x}:{LO[tc][a]:02x}>{w[a]:02x}' for a in d if a<0x1300][:60])
n=0
for k in range(min(len(seq)-c,900)):
    J.j_frame(seq[c+k]); a,b=g(w),g(LO[tc+k+1])
    if a!=b: print(k+1,'mine',a,'theirs',b); n+=1
    if n>6: break
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python cmproom.py out/run1.pkl 15
```

<details><summary>Result</summary>

```text
different at control 16 ['0004:07>08', '0006:01>10', '0008:01>0e', '0042:0a>0b', '0049:0c>00', '0068:0b>fb', '006a:f4>fc', '0079:02>01', '00a9:59>60', '00cb:03>0c', '00cd:00>01', '00d0:9a>27', '00f0:03>01', '011e:01>00', '0144:59>60', '03ee:58>11']
7 mine (79, 88, 1, 1, 2, 0) theirs (80, 88, 2, 1, 2, 0)
8 mine (81, 84, 2, 1, 2, 0) theirs (83, 84, 3, 1, 2, 0)
9 mine (83, 80, 2, 2, 2, 0) theirs (87, 80, 4, 2, 2, 0)
10 mine (85, 77, 2, 2, 2, 0) theirs (91, 77, 4, 2, 2, 0)
11 mine (87, 74, 2, 2, 2, 0) theirs (95, 74, 4, 2, 2, 0)
12 mine (89, 71, 2, 2, 2, 0) theirs (99, 71, 4, 2, 2, 0)
13 mine (91, 68, 2, 2, 2, 0) theirs (103, 68, 4, 2, 2, 0)
Shell cwd was reset to /w/project
```

</details>

**18:53 Runs Bash**

```sh
cd /tmp/s; cat flat.py; cat ref.py; cat e2b.py | head -40; nproc; uptime
```

<details><summary>Result</summary>

```text
"""flat.py <movie> <control frame> <target room hex> <goal x> <seed> <width> <k> <procs> [max frames] [tag]: a room that is crossed from left to right to an up-door"""
import pickle; from ref import *; from st import snap
mv,fr,tgt,gx,seed,W,k,procs=sys.argv[1],int(sys.argv[2]),int(sys.argv[3],16),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7]),int(sys.argv[8]); mx=int(sys.argv[9]) if len(sys.argv)>9 else 820; tag=sys.argv[10] if len(sys.argv)>10 else os.path.basename(mv)
s=snap(mv,[fr])[fr]; F.f_load(s); room=int(fram[0x8a])<<4|int(fram[0x8b]); cap=int(fram[0x84]); hp=int(fram[0xc3]); bm=Beam(W,14,procs); A=[mask(q) for q in ('R','RB','.','B','L','LB','U','RU')]; rng=np.random.default_rng(seed); nz=[1.0,2.5,0.4,5.0][seed%4]
def score(f): return -np.maximum(0,gx-f[:,0])*0.25-lost(f)+rng.random(len(f))*nz-(f[:,12]<hp)*0
def goal(f): return ((f[:,8]<<4|f[:,9])==tgt)&(f[:,11]==cap)
def prune(f): return (f[:,4]==15)|(f[:,11]<cap)|(((f[:,8]<<4|f[:,9])!=room)&((f[:,8]<<4|f[:,9])!=tgt))
b=lambda f:((f[:,1]+64)>>3)*4096*16+(f[:,0]>>4)*16+(f[:,2]+8); b.cap=max(3,W//[60,30,100,40][seed%4])
t=time.time(); r=bm.run(s,A,score,goal,maxsteps=mx//k,k=k,prune=prune,bucket=b,collect=40,linger=max(1,4//k))
if r:
    r.sort(key=lambda z:(len(z[0]),z[1][31])); q,f=r[0]; print(f'{room:02x} seed {seed} w{W} k{k}: {len(q)} frames, {len(r)} ways, counters after',f[31],f'{time.time()-t:.0f}s',flush=True); pickle.dump([(len(z[0]),z[0],z[1]) for z in r],open(f'out/flat_{tag}_{room:02x}_{fr}_{seed}_{k}.pkl','wb'))
else: print(f'{room:02x} seed {seed} w{W} k{k}: nothing in {mx} frames, best x',bm.last[0][0] if bm.last else None,f'{time.time()-t:.0f}s',flush=True)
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
        f = np.ascontiguousarray(f); o = np.zeros(len(f), np.float32); a = np.zeros(len(f), np.int32); r = np.ascontiguousarray(self.r[lo:hi])
        F.c_ref(r.ctypes.data_as(ctypes.c_void_p), len(r), f.ctypes.data_as(ctypes.c_void_p), len(f), ctypes.c_float(vx), ctypes.c_float(vy), ctypes.c_float(wv), ctypes.c_float(wf), o.ctypes.data_as(ctypes.c_void_p), a.ctypes.data_as(ctypes.c_void_p)); return o + (self.T - hi)
def lost(f):
    """frames he still loses to acceleration at the current speed and counter (the later counters taken as full)"""
    cap = f[:, 11].astype(float); v = np.abs(f[:, 2]).astype(float); c = f[:, 31].astype(float); full = np.array([0.0, 8, 16, 24, 32, 0, 0, 0, 0]); out = np.zeros(len(f))
    for u in range(4): out += np.where((v <= u) & (u < cap), np.where(v == u, c, full[u]) * (1 - u / cap), 0)
    return out
"""e2b.py <movie> <control frame> <seeds> <width> <procs> <from>: the last room again, guided by the run that is there"""
import pickle; from ref import *; from st import snap
mv,fr,seeds,W,procs,a0=sys.argv[1],int(sys.argv[2]),[int(q) for q in sys.argv[
… 18 more lines
```

</details>

**18:53 Runs Bash**

```sh
cd /tmp/s; cat > pth2.py <<'E'
import pickle; from legs import *
fr=int(sys.argv[1]); s=snap(sys.argv[4] if len(sys.argv)>4 else '/w/lab/new/any.bk2',[fr])[fr]; n,q,f=pickle.load(open(sys.argv[2],'rb'))[0]; F.f_load(s); F.f_dead()
for i,a in enumerate(q):
    F.f_frame(a); f=feat()
    if i+1>=int(sys.argv[3]): print(i+1,name(a),f'x{f[0]} y{f[1]}({f[1]/16:.2f}) s{f[15]&255} f{int(f[24])&15} v{f[2]},{f[3]} st{f[4]} c{f[28]} k{f[31]} h{f[12]}',end=' | ')
sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python pth2.py 5564 out/shaft3_5564_2.pkl 44 | tr '|' '\n' | cut -c1-80
```

<details><summary>Result</summary>

```text
44 L x161 y1166(72.88) s71 f7 v-1,0 st2 c2 k7 h2 
 45 R x160 y1136(71.00) s41 f7 v-1,0 st0 c0 k7 h2 
 46 D x159 y1136(71.00) s41 f7 v-1,0 st3 c0 k7 h2 
 47 . x159 y1136(71.00) s41 f7 v0,0 st0 c0 k1 h2 
 48 . x158 y1136(71.00) s41 f7 v-1,0 st0 c0 k7 h2 
 49 . x158 y1136(71.00) s41 f7 v0,0 st0 c0 k1 h2 
 50 L x157 y1136(71.00) s41 f7 v-1,0 st0 c0 k7 h2 
 51 L x156 y1136(71.00) s41 f7 v-1,0 st0 c0 k6 h2 
 52 R x155 y1136(71.00) s41 f7 v-1,0 st0 c0 k6 h2 
 53 L x154 y1136(71.00) s41 f7 v-1,0 st2 c0 k5 h2 
 54 R x153 y1136(71.00) s41 f7 v-1,0 st2 c0 k5 h2 
 55 B x152 y1136(71.00) s41 f7 v-1,0 st2 c0 k5 h2 
 56 LB x151 y1136(71.00) s41 f7 v-1,0 st2 c0 k4 h2 
 57 L x150 y1137(71.06) s41 f8 v-1,1 st2 c0 k3 h2 
 58 LB x149 y1138(71.12) s41 f9 v-1,1 st2 c0 k2 h2 
 59 R x148 y1140(71.25) s41 f11 v-1,2 st2 c0 k2 h2 
 60 L x147 y1142(71.38) s41 f13 v-1,2 st2 c0 k1 h2 
 61 LR x145 y1144(71.50) s41 f15 v-2,2 st2 c0 k15 h2 
 62 L x143 y1146(71.62) s41 f1 v-2,2 st2 c0 k14 h2 
 63 LB x141 y1149(71.81) s41 f4 v-2,3 st2 c0 k13 h2 
 64 LR x139 y1152(72.00) s41 f7 v-2,3 st2 c0 k12 h2 
 65 LR x137 y1155(72.19) s41 f10 v-2,3 st2 c0 k11 h2 
 66 . x135 y1158(72.38) s41 f13 v-2,3 st2 c0 k11 h2 
 67 R x135 y1161(72.56) s41 f0 v0,3 st2 c0 k1 h2 
 68 LB x135 y1165(72.81) s41 f4 v0,4 st2 c0 k1 h2 
 69 RB x136 y1169(73.06) s41 f8 v1,4 st1 c0 k8 h2 
 70 RB x137 y1165(72.81) s37 f8 v1,-4 st1 c0 k7 h2 
 71 LB x138 y1161(72.56) s33 f8 v1,-4 st1 c0 k7 h2 
 72 RB x139 y1157(72.31) s29 f8 v1,-4 st1 c0 k6 h2 
 73 LB x140 y1153(72.06) s25 f8 v1,-4 st1 c0 k6 h2 
 74 RB x141 y1149(71.81) s21 f8 v1,-4 st1 c0 k5 h2 
 75 . x142 y1146(71.62) s18 f8 v1,-3 st2 c0 k5 h2 
 76 L x143 y1143(71.44) s15 f8 v1,-3 st2 c0 k5 h2 
 77 LR x144 y1140(71.25) s12 f8 v1,-3 st2 c0 k4 h2 
 78 B x145 y1137(71.06) s9 f8 v1,-3 st2 c0 k4 h2 
 79 R x146 y1135(70.94) s7 f8 v1,-2 st2 c0 k3 h2 
 80 B x147 y1133(70.81) s5 f8 v1,-2 st2 c0 k3 h2 
 81 . x148 y1131(70.69) s3 f8 v1,-2 st2 c0 k3 h2 
 82 R x149 y1129(70.56) s1 f8 v1,-2 st2 c0 k2 h2 
 83 L x150 y1128(70.50) s0 f8 v1,-1 st2 c0 k2 h2 
… 33 more lines
```

</details>

**18:54 Runs Bash**

```sh
cd /tmp/s; cat > hop.py <<'E'
"""hop.py <T group> <seed> <W>: from the floor of row 73 to a landing below, chain alive"""
from legs import *; from collections import Counter
T0,seed,W=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); fr=5564
s=snap('/w/lab/new/any.bk2',[fr])[fr]; F.f_load(s); cap=int(fram[0x84]); bm=Beam(W,8,4)
low=lambda f:f[:,15]&255; i8=np.int64
fine=lambda f:((f[:,1].astype(i8)+256)&4095)*(1<<24)+((f[:,0].astype(i8))&511)*(1<<15)+(f[:,2]+8)*2048+low(f)*4+(f[:,31]>>3); fine.cap=1
value=lambda f:np.maximum(0,210-f[:,0])/4+lost(f)
def sc(f):
    s0=low(f); pre=f[:,1]<1300; v=f[:,2]
    a=np.maximum(0,f[:,0]-159)*0.3*(v<=0)+np.where(v<0,8,0)+lost(f)*0.7+np.maximum(0,f[:,0]-159)*0.5*(v>0)+np.maximum(0,140-f[:,0])*0.2
    return np.where(pre,a,value(f)-20)
goal=lambda f:(f[:,1]>=1840)&(f[:,1]<=1904)&(f[:,28]!=2)&(f[:,4]==0)
L=[dict(score=sc,goal=goal,max=58,linger=12,keep=600,noise=[2.0,4.0,1.0][seed%3],bucket=fine,acts=('L','LB','.','R','LR','B','RB'),prune=lambda f:(f[:,11]<cap)|((f[:,28]==2)&(f[:,1]>1200))|(f[:,1]>1906),value=lambda f:float(value(f[None])[0]))]
mk=pickle.load(open('out/entryb_5564_0.pkl','rb')); st=[]
for T,q,f in mk:
    if T==T0: F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q]; st.append((csave(),tuple(q)))
r=legs(bm,s,L,seed,W,starts=st)
if r:
    pickle.dump(r,open(f'out/hop_{T0}_{seed}.pkl','wb')); print([(len(q),f[[0,1,2,31]].tolist(),round(len(q)+float(value(f[None])[0]),1)) for q,f in r[:4]])
bm.close(); sys.stdout.flush(); os._exit(0)
E
for g in "44 0" "45 1"; do set -- $g; timeout 100 venv/bin/python hop.py $1 $2 5000 > out/hop$1_$2.log 2>&1 & done; wait; cat out/hop4*.log
```

<details><summary>Result</summary>

```text
  leg 0: nothing [159, 1129, 3, -3, 2, 9] 28s
  leg 0: nothing [148, 1392, -2, 0, 2, 254] 27s
Shell cwd was reset to /w/project
```

</details>

**18:54 Runs Bash**

```sh
cd /tmp/s; cat > hopen.py <<'E'
"""hopen.py: all simple hops (left a frames, then right; jump pressed at frame j for h frames) from every arrival on the floor of row 73"""
import pickle, multiprocessing as mp; from legs import *
fr=5564; s=snap('/w/lab/new/any.bk2',[fr])[fr]; mk=pickle.load(open('out/entryb_5564_0.pkl','rb')); mk.sort(key=lambda z:z[0])
def val(f,T): return T+max(0,210-f[0])/4+float(lost(f[None])[0])
def work(w):
    F.f_load(s); res=[]; t=time.time(); L_,R_,B_=mask('L'),mask('R'),mask('B')
    for i in range(w,len(mk),7):
        T,q,f=mk[i]
        if T>47: continue
        F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q]; st=csave(); F.f_dead()
        for a in range(0,26,1):
            for j in range(0,34,1):
                for h in (1,2,3,5,7,9,12):
                    if time.time()-t>75: return res
                    cload(st); F.f_dead(); seq=[]; ok=None
                    for n in range(62):
                        b=(L_ if n<a else R_)|(B_ if j<=n<j+h else 0); F.f_frame(b); seq.append(b); g=feat(); y=g[1]
                        if g[4]==15 or y>1910 or g[21]: break
                        if n>j+2 and g[4]==0 and y<1200 and n>a+12: break
                        if 1840<=y<=1904 and g[4]==0 and g[28]!=2: ok=g.copy(); break
                    if ok is not None: res.append((val(ok,T+len(seq)),T+len(seq),tuple(q)+tuple(seq),ok))
    return res
if __name__=='__main__':
    with mp.Pool(7) as p: r=sum(p.map(work,range(7)),[])
    r.sort(key=lambda z:z[0]); print(len(r)); [print(round(v,1),T,f[[0,1,2,31,15]].tolist()) for v,T,q,f in r[:8]]; pickle.dump(r[:2000],open('out/hopen.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
timeout 115 venv/bin/python hopen.py
```

<details><summary>Result</summary>

```text
0
Shell cwd was reset to /w/project
```

</details>

**18:56 Runs Bash**

```sh
cd /tmp/s; sed -i "s/mk.sort(key=lambda z:z\[0\])/mk=[z for z in mk if z[2][0]<=200]; mk.sort(key=lambda z:z[0]+max(0,z[2][0]-170)\/8); print(len(mk)) if __name__=='__main__' else None/" hopen.py; sed -i "s/if n>j+2 and g\[4\]==0 and y<1200 and n>a+12: break/if y<1130 and g[4]==2 and g[3]>=0 and 8<(g[15]\&255)<250: break/" hopen.py; timeout 115 venv/bin/python hopen.py; venv/bin/python - <<'E'
import pickle
mk=pickle.load(open('/tmp/s/out/entryb_5564_0.pkl','rb')); print([(T,int(f[0]),int(f[2]),int(f[4]),int(f[31])) for T,q,f in mk if f[0]<=190][:40])
E
```

<details><summary>Result</summary>

```text
82
0
/usr/lib/python3.14/multiprocessing/resource_tracker.py:396: UserWarning: resource_tracker: There appear to be 6 leaked semaphore objects to clean up at shutdown: {'/mp-axpu27fx', '/mp-hapxlaww', '/mp-262a9r7m', '/mp-_6bx0rqw', '/mp-z8fyh81i', '/mp-22_vnc3m'}
  warnings.warn(
[(43, 189, 0, 3, 1), (43, 185, 0, 3, 1), (43, 186, 0, 3, 1), (43, 190, 0, 3, 1), (44, 164, -1, 0, 7), (44, 190, 1, 0, 7), (44, 188, -1, 0, 7), (44, 189, 0, 0, 1), (44, 189, 1, 0, 8), (44, 187, -1, 0, 8), (44, 187, 1, 0, 7), (44, 185, -1, 0, 7), (44, 186, 0, 0, 1), (44, 176, 0, 3, 1), (44, 167, 1, 0, 7), (44, 166, 0, 0, 1), (45, 160, -1, 0, 7), (45, 165, -1, 0, 8), (45, 171, 1, 0, 7), (45, 169, -1,…
Shell cwd was reset to /w/project
```

</details>

**18:57 Opus**

I've got a hop that works; now I'm working out which jump heights the game allows, so the faster landing can be built directly.

**18:57 Runs Bash**

```sh
cd /tmp/s; cat > hopt.py <<'E'
import pickle; from legs import *
fr=5564; s=snap('/w/lab/new/any.bk2',[fr])[fr]; mk=pickle.load(open('out/entryb_5564_0.pkl','rb')); mk=[z for z in mk if z[2][0]<=190 and z[2][4]==0]; T,q,f=mk[0]; print(T,f[[0,1,2,15]].tolist())
for h in range(1,16):
    F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q]; ys=[]
    for n in range(40): F.f_frame((mask('B') if 1<=n<1+h else 0)|mask('R')); g=feat(); ys.append((int(g[1]),int(g[3]),int(g[15])&255,int(g[0]),int(g[4])))
    m=min(range(40),key=lambda i:ys[i][0]); print(h,'apex',1136-ys[m][0],'after',m,ys[m],'then',[z[:4] for z in ys[m+1:m+12]])
sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python hopt.py | cut -c1-330
```

<details><summary>Result</summary>

```text
44 [164, 1136, -1, 1065]
1 apex 8 after 6 (1128, -1, 33, 170, 2) then [(1128, 0, 33, 171), (1128, 0, 33, 173), (1128, 0, 33, 175), (1128, 0, 33, 177), (1128, 0, 33, 179), (1128, 0, 33, 181), (1128, 0, 33, 183), (1129, 1, 33, 185), (1130, 1, 33, 187), (1132, 2, 33, 189), (1134, 2, 33, 191)]
2 apex 14 after 8 (1122, -1, 27, 173, 2) then [(1122, 0, 27, 175), (1122, 0, 27, 177), (1122, 0, 27, 179), (1122, 0, 27, 181), (1122, 0, 27, 183), (1122, 0, 27, 185), (1122, 0, 27, 187), (1123, 1, 27, 189), (1124, 1, 27, 191), (1126, 2, 27, 193), (1128, 2, 27, 195)]
3 apex 21 after 10 (1115, -1, 20, 177, 2) then [(1115, 0, 20, 179), (1115, 0, 20, 181), (1115, 0, 20, 183), (1115, 0, 20, 185), (1115, 0, 20, 187), (1115, 0, 20, 189), (1115, 0, 20, 191), (1116, 1, 20, 193), (1117, 1, 20, 195), (1119, 2, 20, 197), (1121, 2, 20, 199)]
4 apex 28 after 12 (1108, -1, 13, 181, 2) then [(1108, 0, 13, 183), (1108, 0, 13, 185), (1108, 0, 13, 187), (1108, 0, 13, 189), (1108, 0, 13, 191), (1108, 0, 13, 193), (1108, 0, 13, 195), (1109, 1, 13, 197), (1110, 1, 13, 199), (1112, 2, 13, 201), (1114, 2, 13, 204)]
5 apex 35 after 14 (1101, -1, 6, 185, 2) then [(1101, 0, 6, 187), (1101, 0, 6, 189), (1101, 0, 6, 191), (1101, 0, 6, 193), (1101, 0, 6, 195), (1101, 0, 6, 197), (1101, 0, 6, 199), (1102, 1, 6, 201), (1103, 1, 6, 204), (1105, 2, 6, 207), (1107, 2, 6, 210)]
6 apex 42 after 16 (1094, -1, 255, 189, 2) then [(1094, 0, 255, 191), (1094, 0, 255, 193), (1094, 0, 255, 195), (1094, 0, 255, 197), (1094, 0, 255, 199), (1094, 0, 255, 201), (1094, 0, 255, 204), (1351, 1, 255, 207), (1328, 0, 232, 207), (1312, 0, 216, 207), (1296, 0, 200, 207)]
7 apex 48 after 17 (1088, -1, 249, 191, 2) then [(1088, 0, 249, 193), (1088, 0, 249, 195), (1088, 0, 249, 197), (1088, 0, 249, 199), (1089, 1, 249, 201), (1090, 1, 249, 204), (1092, 2, 249, 207), (1094, 2, 249, 210), (1096, 2, 249, 213), (1098, 2, 249, 216), (1101, 3, 249, 219)]
8 apex 49 after 15 (1087, -2, 248, 187, 2) then [(1087, 0, 248, 189), (1087, 0, 248, 191), (1087, 0, 248, 193), (1087, 0, 248, 195), (1088, 1, 248, 197), (1089, 1, 248, 199), (1091, 2, 248, 201), (1093, 2, 248, 204), (1095, 2, 248, 207), (1097, 2, 248, 210), (1100, 3, 248, 213)]
9 apex 49 after 14 (1087, -3, 248, 185, 2) then [(1087, 0, 248, 187), (1087, 0, 248, 189), (1087, 0, 248, 191), (1087, 0, 248, 193), (1088, 1, 248, 195), (1089, 1, 248, 197), (1091, 2, 248, 199), (1093, 2, 248, 201), (1095, 2, 248, 204), (1097, 2, 248, 207), (1100, 3, 248, 210)]
10 apex 49 after 14 (1087, -3, 248, 185, 2) then [(1087, 0, 248, 187), (1087, 0, 248, 189), (1087, 0, 248, 191), (1087, 0, 248, 193), (1088, 1, 248, 195), (1089, 1, 248, 197), (1091, 2, 248, 199), (1093, 2, 248, 201), (1095, 2, 248, 204), (1097, 2, 248, 207), (1100, 3, 248, 210)]
11 apex 49 after 14 (1087, -3, 248, 185, 2) then [(1087, 0, 248, 187), (1087, 0, 248, 189), (1087, 0, 248, 191), (1087, 0, 248, 193), (1088, 1, 248, 195), (1089, 1, 248, 197), (1091, 2, 248, 199), (1093, 2, 248, 201), (1095, 2, 248, 204), (1097, 2, 248, 207), (1100, 3, 248, 210)]
12 apex 49 after 14 (1087, -3, 248, 185, 2) then [(1087, 0, 248, 187), (1087, 0, 248, 189), (1087, 0, 248, 191), (1087, 0, 248, 193), (1088, 1, 248, 195), (1089, 1, 248, 197), (1091, 2, 248, 199), (1093, 2, 248, 201), (1095, 2, 248, 204), (1097, 2, 248, 207), (1100, 3, 248, 210)]
13 apex 49 after 14 (1087, -3, 248, 185, 2) then [(1087, 0, 248, 187), (1087, 0, 248, 189), (1087, 0, 248, 191), (1087, 0, 248, 193), (1088, 1, 248, 195), (1089, 1, 248, 197), (1091, 2, 2
…
```

</details>

**18:57 Runs Bash**

```sh
cd /tmp/s; sed -i "s/for h in (1,2,3,5,7,9,12):/for h in (6,):/; s/for a in range(0,26,1)/for a in range(0,34,1)/; s/for j in range(0,34,1)/for j in range(0,30,1)/" hopen.py; timeout 115 venv/bin/python hopen.py 2>&1 | grep -v Warn | cut -c1-300
```

<details><summary>Result</summary>

```text
82
6
109.2 92 [162, 1904, 3, 21, 1796]
109.2 92 [162, 1904, 3, 21, 1796]
109.2 92 [162, 1904, 3, 21, 1796]
109.2 92 [162, 1904, 3, 21, 1796]
110.0 92 [162, 1904, 3, 24, 1796]
112.0 94 [162, 1904, 3, 24, 1796]
  warnings.warn(
Shell cwd was reset to /w/project
```

</details>

**18:59 Runs Bash**

```sh
cd /tmp/s; grep -n "NF\|o\[31\]\|f\[31\]\|\[31\]" f/ext.cpp | head -20; grep -n "NF" *.py | head; head -5 f/build.sh 2>/dev/null; ls f; grep -n "0x04\|counter" f/ext.cpp | head
```

<details><summary>Result</summary>

```text
3:#define NF 32
21:  f[28] = R[0x400 + tl(f[0] + 16, f[1] + 16)]; f[29] = tl(f[0] + 15, f[1] + 31); { auto so = [&](int a, int b) { return R[0x400 + tl(f[0] + a, f[1] + b)] == 2; }; f[30] = (so(3, 24) || so(3, 40) || so(3, 6)) | (so(29, 24) || so(29, 40) || so(29, 6)) << 1; } { int v = (s8)R[0x7f]; if (v < 0) v = -v; f[31] = v < 4 ? R[2 + 2 * v] : 0; }
23:API void c_expand(const u8 *parent, const u16 *acts, int n, int k, int32_t *feat) { for (int i = 0; i < n; i++) { c_load(parent); for (int j = 0; j < k; j++) f_frame(acts[i]); c_feat(feat + i * NF); dead = 0; } }
39:  for (int i = 0; i < n; i++) { const int32_t *q = f + i * NF; float b = 1e9f; int bj = 0; float x = q[0], y = q[1], v = q[2], w = q[3]; int fc = q[7] != 0, in = q[28] == 2, st = q[4];
sbeam.py:6:NF = 32; CS = F.c_size(); STRIDE = (CS + 63) & ~63
sbeam.py:11:def feat(): f = np.zeros(NF, np.int32); F.c_feat(f.ctypes.data_as(ctypes.c_void_p)); return f
sbeam.py:15:        self.pm = mmap.mmap(-1, width * STRIDE); self.cm = mmap.mmap(-1, width * STRIDE); self.fm = mmap.mmap(-1, cap * NF * 4); self.full = mmap.mmap(-1, SZ)
sbeam.py:16:        self.P, self.C, self.FA, self.B = map(_addr, (self.pm, self.cm, self.fm, self.full)); self.feat = np.frombuffer(self.fm, np.int32).reshape(cap, NF)
sbeam.py:29:            for i in lst: F.c_expand(vp(src + i * STRIDE), ac, len(acts), k, vp(self.FA + i * len(acts) * NF * 4))
core_old.txt
dump.cpp
ext.cpp
fast.cpp
fast_pt.cpp
fast_ref.cpp
fastp.cpp
libcl.so
libfast.so
libgen.so
libnew.so
libo2.so
libprof.so
libpt.so
libref.so
pg
prof.cpp
16:  u32 h = 1, k = 7; static const u8 key[] = {0x6e,0x6f,0x70,0x71,0x9b,0x9c,0x9d,0x9e,0x7f,0x81,0x74,0x75,0x82,0x80,0x73,0xf2,0x88,0x62,0x6c,0x6d,0x8a,0x8b,0x89,0x02,0x04,0x06,0x08,0x0a,0xc6,0x84,0xc3,0x5e,0x65,0x60};
Shell cwd was reset to /w/project
```

</details>

**18:59 Runs Bash**

```sh
cd /tmp/s; cp f/ext.cpp f/ext_old.cpp; sed -i 's/#define NF 32/#define NF 36/; s/f\[31\] = v < 4 ? R\[2 + 2 \* v\] : 0; }/f[31] = v < 4 ? R[2 + 2 * v] : 0; f[32] = R[4]; f[33] = R[6]; f[34] = R[8]; f[35] = R[0xf0]; }/' f/ext.cpp; sed -i 's/^NF = 32;/NF = 36;/' sbeam.py; cd f && g++ -O3 -march=native -fPIC -shared -std=c++17 -fno-strict-aliasing -ffast-math -w -fprofile-use=/tmp/s/f/pg -fprofile-co…
python3 - <<'E'
s=open('/tmp/s/ref.py').read()
s+='''
def lost2(f, cap=None):
    """frames still lost to acceleration, with the counters he really has (each speed's counter keeps what is already paid)"""
    cap = f[:, 11].astype(float) if cap is None else float(cap); v = np.abs(f[:, 2]).astype(float); out = np.where(v < 1, 1.0, 0.0)
    for u in (1, 2, 3): out += np.where((v <= u) & (u < cap), f[:, 31 + u] * (1 - u / cap), 0)
    return out
'''
open('/tmp/s/ref.py','w').write(s)
E
cat > cnt.py <<'E'
from legs import *
s=snap('/w/lab/new/any.bk2',[5907])[5907]; F.f_load(s); F.f_dead(); fram[4],fram[6],fram[8]=8,16,14
for seq in ('R*30,.*3,R*6,L*14,R*20',):
    for p in seq.split(','):
        b,n=p.split('*')
        for i in range(int(n)): F.f_frame(mask(b)); f=feat(); print(b,f[2],f[32:35].tolist(),'sk',f[6],end=' | ')
print(); sys.stdout.flush(); os._exit(0)
E
timeout 20 venv/bin/python cnt.py | cut -c1-2600
```

<details><summary>Result</summary>

```text
R 1 [7, 16, 14] sk 14 | R 1 [6, 16, 14] sk 14 | R 1 [5, 16, 14] sk 14 | R 1 [4, 16, 14] sk 14 | R 1 [3, 16, 14] sk 14 | R 1 [2, 16, 14] sk 14 | R 1 [1, 16, 14] sk 14 | R 2 [8, 16, 14] sk 22 | R 2 [8, 15, 14] sk 22 | R 2 [8, 14, 14] sk 22 | R 2 [8, 13, 14] sk 22 | R 2 [8, 12, 14] sk 22 | R 2 [8, 11, 14] sk 22 | R 2 [8, 10, 14] sk 22 | R 2 [8, 9, 14] sk 22 | R 2 [8, 8, 14] sk 22 | R 2 [8, 7, 14] sk …
Shell cwd was reset to /w/project
```

</details>

**18:59 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/hopen.py').read()
s=s.replace("lost(f[None])","lost2(f[None])").replace("range(0,34,1)","range(0,26,1)").replace("range(0,30,1)","range(0,46,1)").replace("<=200]","<=176 and z[0]<=46]").replace("range(62)","range(74)").replace("b=(L_ if n<a else R_)","b=((L_ if i%2 else 0) if n<a else R_)")
s=s.replace("for i in range(w,len(mk),7):\n        T,q,f=mk[i]","for i in range(w,2*len(mk),7):\n        T,q,f=mk[i//2]").replace("[0,1,2,31,15]","[0,1,2,32,33,34,15]")
open('/tmp/s/hopen2.py','w').write(s.replace("out/hopen.pkl","out/hopen2.pkl"))
E
timeout 118 venv/bin/python hopen2.py 2>&1 | grep -v -i Warn | cut -c1-300
```

<details><summary>Result</summary>

```text
28
0
Shell cwd was reset to /w/project
```

</details>

**19:00 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/hopen2.py').read()
s=s.replace("range(0,26,1)","range(8,42)").replace("for j in range(0,46,1):","for j in range(a-3,a+5):").replace("for h in (6,):","for h,d in [(h,d) for h in (5,6,7) for d in range(0,12,1)]:").replace("if n<a else R_)","if n<a else 0 if n<a+d else R_)").replace("<=176 and z[0]<=46]","<=190 and z[0]<=46]")
open('/tmp/s/hopen3.py','w').write(s.replace("out/hopen2.pkl","out/hopen3.pkl"))
E
timeout 118 venv/bin/python hopen3.py 2>&1 | grep -v -i Warn | cut -c1-300
```

<details><summary>Result</summary>

```text
40
6
110.2 93 [162, 1904, 3, 8, 16, 21, 1796]
113.5 97 [164, 1904, 3, 8, 16, 20, 1796]
113.5 97 [164, 1904, 3, 8, 16, 20, 1796]
113.5 97 [164, 1904, 3, 8, 16, 20, 1796]
113.5 97 [164, 1904, 3, 8, 16, 20, 1796]
113.5 97 [164, 1904, 3, 8, 16, 20, 1796]
Shell cwd was reset to /w/project
```

</details>

**19:02 Runs Bash**

```sh
cd /tmp/s; timeout 20 venv/bin/python g3.py 5483 146 262 0 19 | awk 'NR<3||NR>1' | cut -c1-40 | paste - - - - | head -40
```

<details><summary>Result</summary>

```text
room c.5 w 19 exits ['c6', 'c3', '00', '	 146 ###...........#####	 147 ####........#######	 148 ###################
 149 ###################	 150 ...................	 151 ...................	 152 ...................
 153 ...................	 154 ...................	 155 ...................	 156 ...................
 157 ...................	 158 ...................	 159 ...................	 160 ...................
 161 ...................	 162 ...................	 163 ...................	 164 ...................
 165 ...................	 166 ...................	 167 ...................	 168 ...................
 169 ...................	 170 ...................	 171 ...................	 172 ...................
 173 ...................	 174 ...................	 175 ...................	 176 ...................
 177 ...................	 178 ...................	 179 ...................	 180 ...................
 181 ...................	 182 ...................	 183 ...................	 184 ...................
 185 ...................	 186 ...................	 187 ...................	 188 ...................
 189 ...................	 190 ...................	 191 ...................	 192 ...................
 193 ...................	 194 ...................	 195 ...................	 196 ...................
 197 ...................	 198 ...................	 199 ...................	 200 ...................
 201 ...................	 202 ...................	 203 ...................	 204 ...................
 205 ...................	 206 ...................	 207 ...................	 208 ...................
 209 ...................	 210 ...................	 211 ...................	 212 ...................
 213 ...................	 214 ...................	 215 .............../1.2	 216 /--./##...--..3.../
 217 /#/..#/-734H7.1..//	 218 #../..HL2H.1//....#	 219 /4--.b507L./.I./1H0	 220 ab65H./////?/..-...
 221 .ba4H/?.-/.2b..ba4L	 222 /./../#...-....b65/	 223 /--1La.....52////./	 224 .f.g..-.....1//..4.
 225 ...b..5.//#./.dfch.	 226 f...-f...L.b....5a5	 227 7H///....egdfe...gc	 228 h./h.......b4a5///.
 229 /.//e.c-..-e.dg/d..	 230 g......5b..//..////	 231 .hfv.v..e//gfe.-f..	 232 ...aH//.../../dc./h
 233 fv.//edvfve......72	 234 .H.../../.-/dc/.///	 235 .-e........5-.b..//	 236 ../--/../.../--//fv
 237 .....-.....//.L2../	 238 /...//.-/..cfvv....	 239 ..f..//H.3H00./////	 240 --////egh..gv.ge.-/
 241 .1H.57.6..../.#//#/	 242 .dc/.e.vd.--.L5..b.	 243 H..1/.-.?//#/.-/...	 244 -///.2H6.....b0Lf/-
 245 -../.#/--//.--//..4	 246 -.....-.fhe/..../..	 247 ../././///.......-f	 248 g.dc./..-/./#.-.///
 249 .//./..f.h..ed.//./	 250 /?//...#//../#/#.//	 251 .egc...-///./#./.?#	 252 .#/#..../#....-cv./
 253 --.//##..#..?......	 254 ..?#..?--//.//////?	 255 ...#..........???..	 256 //....///#..?......
 257 ............./#.#.?	 258 /#................#	 259 #..?......#.#.....#	 260 .......?....?#.....
 261 #...???.....???..#.
Shell cwd was reset to /w/project
```

</details>

**19:02 Runs Bash**

```sh
cd /tmp/s; mkdir -p mv; cat > mk.py <<'E'
"""mk.py <out.txt> <run.pkl>: writes the inputs of a run as a log so that st.snap can use it"""
import sys,pickle; from jd import name
def write(path,seq):
    C='UDLRsSYBXAlr'; open(path,'w').write('[Input]\n'+'\n'.join('|..|'+''.join(c if m>>i&1 else '.' for i,c in enumerate(C))+'|............|' for m in seq)+'\n[/Input]\n')
if __name__=='__main__': h,P,r=pickle.load(open(sys.argv[2],'rb')); write(sys.argv[1],r['inputs']); print(r['rows'][-1])
E
venv/bin/python mk.py mv/r1.txt out/run1.pkl; python3 - <<'E'
s=open('/tmp/s/flat.py').read()
s=s.replace("bm=Beam(W,14,procs)","bm=Beam(W,8,procs)").replace("-lost(f)+rng","-lost2(f)+rng")
open('/tmp/s/flat.py','w').write(s)
E
(timeout 115 venv/bin/python flat.py mv/r1.txt 5792 c8 3185 0 400 2 4 800 r1 & timeout 115 venv/bin/python flat.py mv/r1.txt 5792 c8 3185 1 400 2 4 800 r1 & wait)
```

<details><summary>Result</summary>

```text
('c.6', 5679, 5792, None)
/bin/bash: line 12: 20655 Aborted                    venv/bin/python mk.py mv/r1.txt out/run1.pkl
c6 seed 0 w400 k2: 776 frames, 34 ways, counters after 1 42s
c6 seed 1 w400 k2: 776 frames, 40 ways, counters after 1 42s
Shell cwd was reset to /w/project
```

</details>

**19:04 Runs Bash**

```sh
cd /tmp/s; cat > asm.py <<'E'
"""asm.py <in.pkl> <out.pkl> room_index:file.pkl ... : replace rooms, play in the judge, save"""
from plan import *
from mk import write
jinit(); a=sys.argv
if a[1]=='theirs': h,P=theirs()
else: h,P,_=pickle.load(open(a[1],'rb'))
for z in a[3:]:
    i,f=z.split(':'); i=int(i)
    if f=='theirs': P[i]=theirs()[1][i]; continue
    d=pickle.load(open(f,'rb')); d=sorted(d,key=lambda q:q[0]) if isinstance(d[0][0],int) else d
    P[i]=dict(P[i],inp=tuple(d[0][1])+(0,0),src=os.path.basename(f))
r=play(h,P); report(r,theirs()[1]); pickle.dump((h,P,r),open(a[2],'wb')); write(a[2].replace('out/','mv/').replace('.pkl','.txt'),r['inputs']); print('hearts',wram()[0xc3]); sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python asm.py out/run1.pkl out/run2.pkl 15:out/flat_r1_c6_5792_0_2.pkl | tail -9
```

<details><summary>Result</summary>

```text
4.4 Chain of Coins    enter   2779 control   2838 leave 3220   +0
c.0 Caves             enter   3220 control   3434 leave 4194   +0
c.2 Down Deeper       enter   4194 control   4305 leave 4442   +0
c.3 Catacombs         enter   4442 control   4557 leave 5366   +0
c.5 Mine Shaft        enter   5366 control   5483 leave 5679   -115
c.6 Big Cavern        enter   5679 control   5792 leave 6568   -104
c.8 Volcanoes         enter   6568 control   6681 leave None   -7567
NOT OK last button 7463 ending None
hearts 1
Shell cwd was reset to /w/project
```

</details>

**19:04 Opus**

Two rooms are now confirmed in the judge, 104 frames ahead of their run. I'm re-searching the following rooms one by one from the new states.

**19:04 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import numpy as np
lo=np.load('/tmp/s/out/any.lo.npy',mmap_mode='r')
for i in (6672,7567,8456,9323,9522,4194,4442,5366,5794):
    r=lo[i-1]; print(i,'x',int(r[0x6e])+256*int(r[0x6f])+int(r[0x9b])+256*int(r[0x9c])&65535,'y',int(r[0x70])+256*int(r[0x71])+int(r[0x9d])+256*int(r[0x9e])&65535,'cnt',r[4],r[6],r[8],'v',r[0x7f],'hearts',r[0xc3],'cap',r[0x84])
E
for s in 0 1; do timeout 115 venv/bin/python flat.py mv/run2.txt 6681 c9 4080 $s 400 2 4 830 r2 & done; wait
```

<details><summary>Result</summary>

```text
6672 x 3105 y 112 cnt 8 16 23 v 3 hearts 2 cap 4
7567 x 3108 y 112 cnt 8 16 24 v 4 hearts 2 cap 4
8456 x 3106 y 112 cnt 8 16 24 v 4 hearts 2 cap 4
9323 x 2993 y 80 cnt 8 16 14 v 3 hearts 2 cap 4
9522 x 115 y 160 cnt 8 16 3 v 3 hearts 2 cap 4
4194 x 3105 y 112 cnt 8 16 24 v 4 hearts 2 cap 4
4442 x 95 y 848 cnt 8 16 3 v 253 hearts 2 cap 4
5366 x 3110 y 128 cnt 8 16 21 v 3 hearts 2 cap 4
5794 x 209 y 1904 cnt 7 1 1 v 1 hearts 2 cap 4
c8 seed 0 w400 k2: 784 frames, 40 ways, counters after 1 42s
c8 seed 1 w400 k2: 784 frames, 40 ways, counters after 1 42s
Shell cwd was reset to /w/project
```

</details>

**19:05 Runs Bash**

```sh
cd /tmp/s; for s in 0 1; do timeout 115 venv/bin/python flat.py mv/run2.txt 6681 c9 3104 $s 500 2 4 800 r2 & done; wait; timeout 100 venv/bin/python asm.py out/run2.pkl out/run3.pkl 16:out/flat_r2_c8_6681_0_2.pkl | tail -6
```

<details><summary>Result</summary>

```text
c8 seed 0 w500 k2: 784 frames, 40 ways, counters after 1 56s
c8 seed 1 w500 k2: 784 frames, 40 ways, counters after 1 56s
c.5 Mine Shaft        enter   5366 control   5483 leave 5679   -115
c.6 Big Cavern        enter   5679 control   5792 leave 6568   -104
c.8 Volcanoes         enter   6568 control   6681 leave 7465   -102
c.9 To the River      enter   7465 control   7578 leave None   -8456
NOT OK last button 7875 ending None
hearts 0
Shell cwd was reset to /w/project
```

</details>

**19:06 Runs Bash**

```sh
cd /tmp/s; for s in 0 1; do timeout 115 venv/bin/python flat.py mv/run3.txt 7578 ca 3104 $s 500 2 4 800 r3 & done; wait; timeout 100 venv/bin/python asm.py out/run3.pkl out/run4.pkl 17:out/flat_r3_c9_7578_0_2.pkl | tail -5
```

<details><summary>Result</summary>

```text
c9 seed 0 w500 k2: 784 frames, 40 ways, counters after 1 47s
c9 seed 1 w500 k2: 788 frames, 40 ways, counters after 1 48s
c.8 Volcanoes         enter   6568 control   6681 leave 7465   -102
c.9 To the River      enter   7465 control   7578 leave 8362   -94
c.a Gondola           enter   8362 control   8473 leave None   -9323
NOT OK last button 9229 ending None
hearts 2
Shell cwd was reset to /w/project
```

</details>

**19:08 Runs Bash**

```sh
cd /tmp/s; for s in 0 1; do timeout 115 venv/bin/python flat.py mv/run4.txt 8473 e0 2992 $s 500 2 4 790 r4 & done; wait; timeout 100 venv/bin/python asm.py out/run4.pkl out/run5.pkl 18:out/flat_r4_ca_8473_0_2.pkl | tail -6; date
```

<details><summary>Result</summary>

```text
ca seed 0 w500 k2: 762 frames, 40 ways, counters after 1 66s
ca seed 1 w500 k2: 756 frames, 40 ways, counters after 1 65s
c.9 To the River      enter   7465 control   7578 leave 8362   -94
c.a Gondola           enter   8362 control   8473 leave 9234   -89
e.0 Addams' Vault     enter   9234 control   9398 leave 9434   -88
e.1 Treasury          enter   9434 control   9488 leave None   -10092
NOT OK last button 10004 ending None
hearts 2
Sat Dec 26 12:10:08 MST 2026
Shell cwd was reset to /w/project
```

</details>

**19:10 Runs Bash**

```sh
cd /tmp/s; timeout 100 venv/bin/python asm.py out/run4.pkl out/run5.pkl 18:out/flat_r4_ca_8473_1_2.pkl | tail -5; venv/bin/python tr.py any 9576 10232 40 | tr '|' '\n' | cut -c1-75
```

<details><summary>Result</summary>

```text
c.a Gondola           enter   8362 control   8473 leave 9229   -94
e.0 Addams' Vault     enter   9229 control   9393 leave 9429   -93
e.1 Treasury          enter   9429 control   9483 leave None   -10092
NOT OK last button 9999 ending None
hearts 2
9576 UR x392(24.5) y160(10.0) sy160 v3,0 st0 sk30 f2:0 col8 row10 rme.1 c8,
 9616 RB x551(34.4) y103(6.4) sy103 v4,2 st2 sk38 f2:0 col35 row6 rme.1 c8,
 9656 R x711(44.4) y79(4.9) sy79 v4,2 st2 sk38 f2:0 col45 row5 rme.1 c8,16,
 9696 R x871(54.4) y76(4.8) sy76 v4,2 st2 sk38 f2:0 col55 row4 rme.1 c8,16,
 9736 R x1031(64.4) y92(5.8) sy92 v4,-2 st2 sk38 f2:0 col65 row5 rme.1 c8,1
 9776 RB x1191(74.4) y108(6.8) sy108 v4,-4 st1 sk38 f2:0 col75 row6 rme.1 c
 9816 R x1351(84.4) y70(4.4) sy70 v4,-2 st2 sk38 f2:0 col85 row4 rme.1 c8,1
 9856 R x1511(94.4) y71(4.4) sy71 v4,-1 st2 sk38 f2:0 col95 row4 rme.1 c8,1
 9896 R x1671(104.4) y113(7.1) sy113 v4,1 st2 sk38 f2:0 col105 row7 rme.1 c
 9936 R x1831(114.4) y126(7.9) sy126 v4,-3 st2 sk38 f2:0 col115 row8 rme.1 
 9976 RB x1991(124.4) y144(9.0) sy144 v4,-4 st1 sk38 f2:0 col125 row9 rme.1
 10016 R x2151(134.4) y138(8.6) sy138 v4,-2 st2 sk38 f2:0 col135 row8 rme.1
 10056 RB x2311(144.4) y108(6.8) sy108 v4,-4 st1 sk38 f2:0 col145 row6 rme.
 10096 UR x2450(153.1) y112(7.0) sy112 v1,0 st0 sk14 f2:0 col154 row7 rme.2
 10136 UR x2450(153.1) y112(7.0) sy112 v1,0 st0 sk14 f2:0 col154 row7 rme.2
 10176 UR x56(3.5) y176(11.0) sy176 v1,0 st0 sk14 f2:0 col154 row7 rme.2 c8
 10216 R x56(3.5) y176(11.0) sy176 v1,0 st0 sk14 f2:0 col154 row7 rme.2 c8,
Shell cwd was reset to /w/project
```

</details>

**19:10 Runs Bash**

```sh
cd /tmp/s; for s in 0 1; do timeout 115 venv/bin/python flat.py mv/run5.txt 9483 e2 2449 $s 500 2 4 560 r5 & done; wait; timeout 100 venv/bin/python asm.py out/run5.pkl out/run6.pkl 20:out/flat_r5_e1_9483_0_2.pkl | tail -5; cat e2b.py | sed -n 5,8p; sed -n 1,30p rest.py | head -30
```

**19:10 Runs Bash**

```sh
cat /w/lab/new/any/Header.txt; ls -la /w/lab/new/any; head -c 300 "/w/lab/new/any/Input Log.txt"; unzip -l /w/lab/new/any.bk2; cat /w/lab/new/any/Comments.txt | head
```

<details><summary>Result</summary>

```text
e1 seed 1 w500 k2: 518 frames, 40 ways, counters after 1 32s
e1 seed 0 w500 k2: 518 frames, 40 ways, counters after 1 32s
e.0 Addams' Vault     enter   9229 control   9393 leave 9429   -93
e.1 Treasury          enter   9429 control   9483 leave 10001   -91
e.2 Nasty Judge       enter  10001 control  10141 leave None   +0
NOT OK last button 10292 ending None
hearts 1
R=Ref(s,ref+[0]*2); bm=Beam(W,14,procs); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','LRB','D','l')]
def goal(f): sk=np.clip(f[:,6],0,47); rest=f[:,0]-D[sk]; return (f[:,1]<=-44)&(f[:,2]<=0)&(rest<=199)&(rest>=157)&(f[:,0]<330)
best=len(ref)
for sd in seeds:
from sbeam import *; from st import snap; import multiprocessing as mp
b=snap('/w/lab/new/any.bk2',[10384])[10384].raw
def go(x):
    F.f_load(ctypes.create_string_buffer(b,SZ)); F.f_dead(); sx=x-g16(0x9b); fram[0x6e]=sx&255; fram[0x6f]=(sx>>8)&255; fram[0x7f]=0; fram[0x82]=0
    for i in range(1800):
        F.f_frame(0)
        if fram[0x12d]==5: return x,i
        if fram[0x74]==15 or fram[0x5e]: return x,-1
    return x,None
if __name__=='__main__':
    with mp.get_context('fork').Pool(8) as p: r=dict(p.map(go,range(150,360,2),chunksize=2))
    out=[]; 
    for x in sorted(r):
        if out and out[-1][2]==r[x]: out[-1][1]=x
        else: out.append([x,x,r[x]])
    print('x range: frames to the ending without input'); print('  '.join(f'{a}-{z}:{n}' for a,z,n in out)); sys.stdout.flush(); os._exit(0)
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
MovieVersion BizHawk v2.0.0
rerecordCount 33260
Author Challenger & EZGames69
emuVersion Version 2.2.1
Platform SNES
GameName Addams Family, The (USA)
SHA1 3F6863985A8C6CFAD71867C2349AA0AC79CB1274
Core BSNES

total 352
drwxr-xr-x 2 user user   4096 Dec 26 10:00 .
drwxr-xr-x 8 user user   4096 Dec 26 11:50 ..
-rw-r--r-- 1 user user      2 Dec 26 10:00 Comments.txt
-rw-r--r-- 1 user user    218 Dec 26 10:00 Header.txt
-rw-r--r-- 1 user user 332459 Dec 26 10:00 Input Log.txt
-rw-r--r-- 1 user user      2 Dec 26 10:00 Subtitles.txt
-rw-r--r-- 1 user user    174 Dec 26 10:00 SyncSettings.json
[Input]
LogKey:#Reset|Power|#P1 Up|P1 Down|P1 Left|P1 Right|P1 Select|P1 Start|P1 Y|P1 B|P1 X|P1 A|P1 L|P1 R|#P2 Up|P2 Down|P2 Left|P2 Right|P2 Select|P2 Start|P2 Y|P2 B|P2 X|P2 A|P2 L|P2 R|
|..|............|............|
|..|............|............|
|..|............|............|
|..|.......Archive:  /w/lab/new/any.bk2
  Length      Date    Time    Name
---------  ---------- -----   ----
      218  2018-12-19 23:10   Header.txt
        2  2018-12-19 22:57   Comments.txt
        2  2018-12-19 22:57   Subtitles.txt
      174  2018-12-19 22:57   SyncSettings.json
   332459  2018-12-19 22:59   Input Log.txt
---------                     -------
   332855                     5 files
```

</details>

**19:12 Opus**

The new run is into the judge's room, 91 frames ahead. I now need a new version of the final 151 inputs that suits the slightly different arrival.

**19:12 Runs Bash**

```sh
cd /tmp/s; cat > e2c.py <<'E'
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
    F.f_load(s); F.f_dead(); e=None
    for i in range(1900):
        F.f_frame(q[i] if i<n else 0)
        if fram[0x12d]==5: e=i+1; break
        if fram[0x74]==15 or fram[0x5e] or (i>900 and pos()[1]>0): break
    if e: good.append((n,tuple(q[:n]),e,pos()[0]))
    if len(good)>=6: break
for g in good[:3]: print('   last input after',g[0],'at',fr+g[0],'ending at',fr+g[2],'rest x',g[3],flush=True)
if good: pickle.dump(sorted(good),open(f'out/e2c_{tag}_{sd}.pkl','wb'))
bm.close(); sys.stdout.flush(); os._exit(0)
E
for s in 0 1; do timeout 115 venv/bin/python e2c.py mv/run6.txt 10141 $s 1200 4 r6 & done; wait
```

<details><summary>Result</summary>

```text
mine [56, 176, 0, 8, 16, 24, 2]
theirs [56, 176, 1, 8, 16, 23, 2]
mine [56, 176, 0, 8, 16, 24, 2]
theirs [56, 176, 1, 8, 16, 23, 2]
seed 1 goals 80 10293 38s
   last input after 152 at 10293 ending at 11700 rest x 197
   last input after 152 at 10293 ending at 11700 rest x 197
   last input after 152 at 10293 ending at 11700 rest x 199
seed 0 goals 0 [176 123  -3  -1] 43s
Shell cwd was reset to /w/project
```

</details>

**19:13 Opus**

10,293: 90 frames below their 10,383. I'm assembling it as a .bk2 and building the one-command clock printer to check it independently.

**19:13 Runs Bash**

```sh
cd /tmp/s; timeout 100 venv/bin/python asm.py out/run6.pkl out/run7.pkl 21:out/e2c_r6_1.pkl | tail -3; ls -la j | head -40; cat j/build.sh; file "/w/lab/new/any/Input Log.txt"; tail -c 200 "/w/lab/new/any/Input Log.txt"; cat /w/lab/new/any/SyncSettings.json | head -c 300; xxd /w/lab/new/any/Comments.txt; ls /w/project/snes/judge
```

<details><summary>Result</summary>

```text
e.2 Nasty Judge       enter  10001 control  10141 leave None   +0
ok last button 10293 ending 11700
hearts 2
total 52
drwxr-xr-x 5 user user 4096 Dec 26 10:53 .
drwxr-xr-x 9 user user 4096 Dec 26 12:12 ..
-rw-r--r-- 1 user user 2072 Dec 26 10:53 arena.c
drwxr-xr-x 7 user user 4096 Dec 26 10:06 bsnes
-rwxr-xr-x 1 user user 1529 Dec 26 10:49 build.sh
-rw-r--r-- 1 user user 1295 Dec 26 10:07 co.c
-rw-r--r-- 1 user user 1538 Dec 26 10:06 emulibc.h
-rw-r--r-- 1 user user 6567 Dec 26 10:50 judge.cpp
-rw-r--r-- 1 user user  362 Dec 26 10:07 libco.h
drwxr-xr-x 2 user user 4096 Dec 26 10:09 obj
drwxr-xr-x 2 user user 4096 Dec 26 10:53 obj2
-rw-r--r-- 1 user user  757 Dec 26 10:53 pre.h
#!/bin/bash
# build.sh [out dir]: the judge as a shared library (libjudge.so), from bsnes/ as it is in BizHawk 2.2.1 (waterbox/libsnes)
set -e; cd "$(dirname "$0")"; O=${1:-/tmp/s/j/obj}; mkdir -p "$O"
F="-DHOOKS -DBIZHAWK -DPROFILE_COMPATIBILITY -DGAMEBOY -D_GNU_SOURCE -I. -Ibsnes -Wno-everything -w -fpermissive -fPIC -fvisibility=hidden -fno-threadsafe-statics -std=gnu++11 -include pre.h -O3 -fno-strict-aliasing"
S="bsnes/base/base bsnes/gameboy/apu/apu bsnes/gameboy/cartridge/cartridge bsnes/gameboy/cpu/cpu bsnes/snes/alt/dsp/dsp bsnes/gameboy/interface/interface bsnes/gameboy/lcd/lcd bsnes/gameboy/memory/memory bsnes/gameboy/scheduler/scheduler bsnes/gameboy/system/system bsnes/gameboy/video/video bsnes/snes/cartridge/cartridge $(cd bsnes/snes/chip && for c in armdsp bsx hitachidsp icd2 link msu1 necdsp …
for s in $S; do (g++ -c $F $s.cpp -o "$O/$(echo $s | tr / _).o" || echo "FAILED $s") & while [ $(jobs -r | wc -l) -ge 7 ]; do sleep 0.02; done; done; wait
gcc -c -O2 -fPIC -I. co.c -o "$O/co.o"; gcc -c -O2 -fPIC arena.c -o "$O/arena.o"
g++ -shared -Wl,-Bsymbolic -o "$O/libjudge.so" "$O"/*.o -lm; ls -la "$O/libjudge.so"
/w/lab/new/any/Input Log.txt: ASCII text, with CRLF line terminators
.|..L.........|............|
|..|..L.........|............|
|..|..L.........|............|
|..|..L.........|............|
|..|..L.........|............|
|..|..L.........|............|
[/Input]
{"o":{"$type":"BizHawk.Emulation.Cores.Nintendo.SNES.LibsnesCore+SnesSyncSettings, BizHawk.Emulation.Cores","LeftPort":1,"RightPort":1,"LimitAnalogChangeSensitivity":true}}
00000000: 0d0a                                     ..
bsnes-bizhawk-2.2.1.tar.xz
build.sh
co.c
emulibc.h
judge.cpp
libco.h
… 2 more lines
```

</details>

**19:14 Runs Bash**

```sh
mkdir -p /w/project/snes/harness /w/project/snes/runs /w/project/snes/shots; cd /w/project/snes/judge; cp /tmp/s/j/{arena.c,judge.cpp,pre.h,co.c,libco.h,emulibc.h} .; tar tJf bsnes-bizhawk-2.2.1.tar.xz | head -3
cat > build.sh <<'E'
#!/bin/bash
# build.sh [out dir]: the judge as a shared library (libjudge.so) from bsnes v087 as it is in BizHawk 2.2.1 (waterbox/libsnes), compatibility profile.
# Needs g++, gcc, tar, xz. Takes about a minute on 7 cores.
set -e; H="$(cd "$(dirname "$0")" && pwd)"; O=${1:-/tmp/snes-judge}; mkdir -p "$O/src" "$O/obj"; cd "$O/src"; tar xJf "$H/bsnes-bizhawk-2.2.1.tar.xz"; cp "$H"/{arena.c,judge.cpp,pre.h,co.c,libco.h,emulibc.h} .
F="-DHOOKS -DBIZHAWK -DPROFILE_COMPATIBILITY -DGAMEBOY -D_GNU_SOURCE -I. -Ibsnes -Wno-everything -w -fpermissive -fPIC -fvisibility=hidden -fno-threadsafe-statics -std=gnu++11 -include pre.h -O3 -fno-strict-aliasing"
E
sed -n '/^S=/,$p' /tmp/s/j/build.sh | sed 's#"$O/#"$O/obj/#g; s#"$O"/\*.o#"$O"/obj/*.o#; s#$O/obj/libjudge.so#$O/libjudge.so#g' >> build.sh; cat build.sh | tail -5 | cut -c1-200
cat > clocks.py <<'E'
#!/usr/bin/env python3
"""clocks.py <movie.bk2> [rom.sfc]: plays the movie from power-on in the judge (bsnes v087 as in BizHawk 2.2.1) and prints both clocks.
(a) power-on to the last button press, (b) power-on to the first frame of the ending (the program's room-result byte $012D becomes 5; read at $8656 to start the ending).
Needs only Python 3 and a C++ compiler; the first call builds the judge into /tmp/snes-judge."""
import ctypes, hashlib, os, subprocess, sys, zipfile
H = os.path.dirname(os.path.abspath(__file__)); O = os.environ.get('JUDGE_DIR', '/tmp/snes-judge'); LIB = O + '/libjudge.so'
FPS = 21477272.7272727 / 357366                      # NTSC SNES, 60.0988 (the site's figure)
def movie(path):
    out = []
    for l in zipfile.ZipFile(path).read('Input Log.txt').decode('utf-8-sig').splitlines():
        if l.startswith('|'):
            p = l.split('|'); assert p[1] == '..' and not p[3].strip('.'), 'reset, power or pad 2 used: ' + l
            out.append(sum(1 << i for i, c in enumerate(p[2]) if c != '.'))
    return out
def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    rom = sys.argv[2] if len(sys.argv) > 2 else '/w/lab/new/addams-snes.sfc'
    sha = hashlib.sha1(open(rom, 'rb').read()).hexdigest().upper(); assert sha.startswith('3F686398'), 'other ROM: ' + sha
    if not os.path.exists(LIB): subprocess.run(['bash', H + '/build.sh', O], check=True, stdout=subprocess.DEVNULL)
    J = ctypes.CDLL(LIB); J.j_wram.restype = ctypes.POINTER(ctypes.c_uint8); assert J.j_init(rom.encode())
    m = movie(sys.argv[1]); w = J.j_wram(); last = max(i for i, a in enumerate(m) if a) + 1; end = None; n = 0; lag = 0
    while end is None and n < last + 4000:
        J.j_frame(m[n] if n < len(m) else 0); n += 1; lag += J.j_lag() != 0
        if n > 1000 and w[0x12d] == 5: end = n
    t = lambda f: f'{int(f / FPS // 60)}:{f / FPS % 60:05.2f}'
    print(f'{os.path.basename(sys.argv[1])}: {len(m)} frames in the file, {lag} lag frames')
    print(f'(a) last button press  {last:6d}  {t(last)}'); print(f'(b) ending begins      {end:6d}  {t(end)}' if end else '(b) the ending is NOT reached')
    sys.stdout.flush(); os._exit(0 if end else 1)
main()
E
grep -n "j_lag" judge.cpp | head -3; time timeout 119 bash build.sh /tmp/snes-judge | tail -2
```

**19:14 Runs Bash**

```sh
cat > /w/project/snes/harness/tobk2.py <<'E'
"""tobk2.py <inputs.txt|run.pkl> <out.bk2> : writes a BizHawk 2.2.1 movie (core BSNES) out of a list of inputs; header from Challenger & EZGames69's movie, their names kept"""
import sys, pickle, zipfile
SRC = '/w/lab/new/any.bk2'; COLS = 'UDLRsSYBXAlr'
def write(seq, out, note=''):
    z = zipfile.ZipFile(SRC); hdr = z.read('Header.txt').decode(); log = z.read('Input Log.txt').decode(); key = next(l for l in log.splitlines() if l.startswith('LogKey'))
    hdr = hdr.replace('Author Challenger & EZGames69', 'Author Challenger & EZGames69, improved by Claude'); assert 'improved by Claude' in hdr
    n = max(i for i, a in enumerate(seq) if a) + 1; rows = ['|..|' + ''.join(c if m >> i & 1 else '.' for i, c in enumerate(COLS)) + '|............|' for m in seq[:n]]
    txt = '\r\n'.join(['[Input]', key] + rows + ['[/Input]', ''])
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as o:
        o.writestr('Header.txt', hdr); o.writestr('Comments.txt', (note + '\r\n') if note else '\r\n'); o.writestr('Subtitles.txt', '\r\n'); o.writestr('SyncSettings.json', z.read('SyncSettings.json')); o.writestr('Input Log.txt', txt)
    return n
if __name__ == '__main__':
    p = sys.argv[1]
    if p.endswith('.pkl'): seq = pickle.load(open(p, 'rb'))[2]['inputs']
    else: seq = [sum(1 << i for i, c in enumerate(l.split('|')[2]) if c != '.') for l in open(p) if l.startswith('|')]
    print(write(list(seq), sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else ''), 'frames')
E
cd /w/project/snes; python3 harness/tobk2.py /tmp/s/mv/run7.txt runs/10293.bk2 "comment Based on TASVideos 3875M by Challenger and EZGames69. Theirs: everything up to frame 5564 (into the wall of the Mine Shaft). New from there." ; (time timeout 100 python3 judge/clocks.py runs/10293.bk2); timeout 100 python3 judge/clocks.py /w/lab/new/any.bk2; ls
```

<details><summary>Result</summary>

```text
bsnes/
bsnes/base/
bsnes/base/base.cpp
F="-DHOOKS -DBIZHAWK -DPROFILE_COMPATIBILITY -DGAMEBOY -D_GNU_SOURCE -I. -Ibsnes -Wno-everything -w -fpermissive -fPIC -fvisibility=hidden -fno-threadsafe-statics -std=gnu++11 -include pre.h -O3 -fno-
S="bsnes/base/base bsnes/gameboy/apu/apu bsnes/gameboy/cartridge/cartridge bsnes/gameboy/cpu/cpu bsnes/snes/alt/dsp/dsp bsnes/gameboy/interface/interface bsnes/gameboy/lcd/lcd bsnes/gameboy/memory/mem
for s in $S; do (g++ -c $F $s.cpp -o "$O/obj/$(echo $s | tr / _).o" || echo "FAILED $s") & while [ $(jobs -r | wc -l) -ge 7 ]; do sleep 0.02; done; done; wait
gcc -c -O2 -fPIC -I. co.c -o "$O/obj/co.o"; gcc -c -O2 -fPIC arena.c -o "$O/obj/arena.o"
g++ -shared -Wl,-Bsymbolic -o "$O/libjudge.so" "$O"/obj/*.o -lm; ls -la "$O/libjudge.so"
51:API int j_lag() { return lag; }
52:API int j_lags() { return lags; }
-rwxr-xr-x 1 user user 1565320 Dec 26 12:14 /tmp/snes-judge/libjudge.so

real	0m14.673s
user	1m0.721s
sys	0m7.741s
```

</details>

<details><summary>Result</summary>

```text
10293 frames
10293.bk2: 10293 frames in the file, 53 lag frames
(a) last button press   10293  2:51.27
(b) ending begins       11700  3:14.68

real	0m26.772s
user	0m26.708s
sys	0m0.061s
any.bk2: 10383 frames in the file, 53 lag frames
(a) last button press   10383  2:52.77
(b) ending begins       11791  3:16.19
NOTES.md
harness
judge
runs
shots
```

</details>

**19:15 Opus**

First run saved and verified: (a) 10,293 against 10,383, (b) 11,700 against 11,791. I'm writing the status page and notes, then going on.

**19:15 Runs Bash**

```sh
cd /w/project/snes; python3 harness/tobk2.py /tmp/s/mv/run7.txt runs/10293.bk2 "Based on TASVideos 3875M by Challenger and EZGames69. Theirs: the inputs up to frame 5564 (into the wall of the Mine Shaft). New from there on." ; cp runs/10293.bk2 best-input.bk2; cp /tmp/s/{plan,asm,table,jd,jsnap,st,fa,sbeam,explore,ref,legs,flat,entryb,hopen,e2c,hot,g3}.py harness/ 2>/dev/null; cp /tmp/s/f/ext.cpp …
cat > /tmp/s/status.py <<'E'
"""status.py <run.pkl> "<now>" "<next>": rewrites STATUS.md"""
import sys,pickle,datetime
from table import NM,splits
import numpy as np; from jd import load
h,P,r=pickle.load(open(sys.argv[1],'rb')); lo=np.load('/tmp/s/out/any.lo.npy',mmap_mode='r'); M=load('/w/lab/new/any.bk2'); T=[(k,a,c or a,b) for k,a,c,b in splits(lo,len(M))][2:]
f=lambda n:f'{int(n/60.0988//60)}:{n/60.0988%60:05.2f}'
o=[f'# STATUS, {datetime.datetime.now():%H:%M}','',f'| clock | theirs (3875M) | mine | gain |','|---|---|---|---|',f'| (a) power-on to last button press | 10,383 ({f(10383)}) | **{r["a"]:,}** ({f(r["a"])}) | {10383-r["a"]} frames |',f'| (b) power-on to first frame of the ending | 11,791 ({f(11791)}) | **{r["b"]:,}** ({f(r["b"])}) | {11791-r["b"]} frames |','','Both measured in the judge (bsnes v08…
j=0
for i,(k,e,c,l) in enumerate(r['rows']):
    t=T[i] if len(T)==len(r['rows']) and T[i][0]==k else next((x for x in T if x[0]==k and x not in T[:j]),None)
    src=P[i]['src']; tl=t[3] if t and t[3] else 10383; ml=l or r['a']; tc=t[2] if t else 0
    o.append(f'| {NM[k]} ({k}) | {tl:,} | {ml:,} | {tl-ml} | {tl-tc} | {ml-c} | {"theirs" if src=="theirs" else "new"} |')
open('/w/project/snes/STATUS.md','w').write('\n'.join(o)+'\n'); print('\n'.join(o[:14]))
E
cd /tmp/s; venv/bin/python status.py out/run7.pkl "first improvement in hand: a longer chain of 256-px jumps in the Mine Shaft (their longest detour), and the rooms after it re-searched. Now the same idea in Down Deeper, and the Mine Shaft once more for the last frames." "shoes only once in the living room (saves a walk back), then every flat cave with wider searches, then the judge."
cat >> /w/project/snes/NOTES.md <<'E'

## The Mine Shaft in 196 frames instead of 311 (12:15) – first run below theirs: 10,293
Let `low` be his height on the screen modulo 256. A falling frame with `low + fall speed >= 256` loses the borrow and throws him 256 px (16 rows) down, again and again, as long as the camera scrolls with him.
* Their zip (row 4) visits rows 20, 36, 52, 68 and gets stuck in the rock at row 84: `low` changes to 233 and the chain is dead. They fall the remaining 600 px at 4 px a frame.
* Rock pushes him up 16 px a frame and the camera does **not** follow, so `low` shrinks by 16 a frame. Coming out on top of that rock (row 73 floor) `low` is about 41.
* **A jump also lowers `low`, 1 px per px**, because high in the "wrong" page the camera does not follow upwards. A jump of 42 px (B held 6 frames; possible heights are 8, 14, 21, 28, 35, 42, 48, 49) brings it to 255, and the first falling frame starts the chain again: rows 70, 86, 102, 118, through the lower shaft and past the spikes, onto the floor of the exit door (row 119).
* Found by: writing out the landing code ($B5DF) and the camera's subtraction, then an explorer that only keeps states whose chain is alive, then enumerating hops. Checked in the judge: door at 5,679, theirs 5,794.
* The price: he arrives without their pre-paid acceleration (about 17 frames in the next cave). The acceleration counters ($04,$06,$08 for speeds 1, 2, 3) keep what is already paid even when he turns round.
* The rooms after it could not be copied (enemies run on another clock): re-searched with a beam, 40 s a room: c.6 776, c.8 784, c.9 784, c.a 756, e.1 518 frames.
E
date
```

<details><summary>Result</summary>

```text
10293 frames
# STATUS, 12:15

| clock | theirs (3875M) | mine | gain |
|---|---|---|---|
| (a) power-on to last button press | 10,383 (2:52.77) | **10,293** (2:51.27) | 90 frames |
| (b) power-on to first frame of the ending | 11,791 (3:16.19) | **11,700** (3:14.68) | 91 frames |

Both measured in the judge (bsnes v087 as in BizHawk 2.2.1): `python3 judge/clocks.py best-input.bk2`. One run is best at both clocks for now.

**Now:** first improvement in hand: a longer chain of 256-px jumps in the Mine Shaft (their longest detour), and the rooms after it re-searched. Now the same idea in Down Deeper, and the Mine Shaft once more for the last frames.

**Next:** shoes only once in the living room (saves a walk back), then every flat cave with wider searches, then the judge.

| room | left at: theirs | mine | ahead | room took: theirs | mine | inputs |
/bin/bash: line 17: 22779 Aborted                    venv/bin/python status.py out/run7.pkl "first improvement in hand: a longer chain of 256-px jumps in the Mine Shaft (their longest detour), and the rooms after it re-searched. Now the same idea in Down Deeper, and the Mine Shaft once more for the last frames." "shoes only once in the living room (saves a walk back), then every flat cave with wid…
Sat Dec 26 12:15:51 MST 2026
Shell cwd was reset to /w/project
```

</details>

**19:16 Opus**

Next is the room where they lose the most time to plain falling: Chain of Coins, 382 frames for 84 rows. I'm checking whether the same chain can start there.

**19:16 Runs Bash**

```sh
cd /tmp/s; timeout 20 venv/bin/python g3.py 2838 0 88 0 32 | cut -c1-40 | paste - - | column -t -s$'\t' | head -50; venv/bin/python tr.py any 2838 3225 12 | tr '|' '\n' | cut -c1-80 | head -40
```

<details><summary>Result</summary>

```text
room 4.4 w 16 exits ['c0', '49', '00', '     0 #######################..#######
   1 #######..##############..#######        2 #######..#############^..^######
   3 ######^..^###########^....^#####        4 #####^....^#########^......^####
   5 ####^......^#######^........^###        6 ###^........^#####^..........^##
   7 ##^..........^###^............^#        8 #^............^##^............^#
   9 #^............^##^............^#       10 #^............^##^............^#
  11 #^............^##^............^#       12 #^............^##^............^#
  13 #^............^##^............^#       14 #^............^##^............^#
  15 #^............^##^............^#       16 #^............^##^............^#
  17 #^............^##^............^#       18 #^............^##^............^#
  19 #^............^##^............^#       20 #^............^##^............^#
  21 #^............^##^............^#       22 #^............^##^............^#
  23 #^............^##^............^#       24 #^............^##^............^#
  25 #^............^##^............^#       26 #^............^##^............^#
  27 #^............^##^............^#       28 #^............^##^............^#
  29 #^............^##^............^#       30 #^............^##^............^#
  31 #^............^##^............^#       32 #^............^##^............^#
  33 #^............^##^............^#       34 #^............^##^............^#
  35 #^............^##^............^#       36 #^............^##^............^#
  37 #^............^##^............^#       38 #^............^##^............^#
  39 #^............^##^............^#       40 #^............^##^............^#
  41 #^............^##^............^#       42 #^............^##^............^#
  43 #^............^##^............^#       44 #^............^##^............^#
  45 #^............^##^............^#       46 #^............^##^............^#
  47 #^............^##^............^#       48 #^............^##^............^#
  49 #^............^##^............^#       50 #^............^##^............^#
  51 #^............^##^............^#       52 #^............^##^............^#
  53 #^............^##^............^#       54 #^............^##^............^#
  55 #^............^##^............^#       56 #^............^##^............^#
  57 #^............^##^............^#       58 #^............^##^............^#
  59 #^............^##^............^#       60 #^............^##^............^#
  61 #^............^##^............^#       62 #^............^##^............^#
  63 #^............^##^............^#       64 #^............^##^............^#
  65 #^............^##^............^#       66 #^............^##^............^#
  67 #^............^##^............^#       68 #^............^##^............^#
  69 #^............^##^............^#       70 #^............^##^............^#
  71 #^............^##^............^#       72 #^............^##^............^#
  73 #^............^##^............^#       74 #^............^##^............^#
  75 #^............^##^............^#       76 #^............^##^............^#
  77 #^............^##^............^#       78 #^............^##^............^#
… 39 more lines
```

</details>

**19:16 Runs Bash**

```sh
cd /tmp/s; timeout 20 venv/bin/python g3.py 2838 84 100 0 16 | cut -c1-24; cat > spk.py <<'E'
from legs import *
s=snap('/w/lab/new/any.bk2',[2838])[2838]; F.f_load(s); print('hearts',fram[0xc3],'cap',fram[0x84])
for seq in ('R*140','R*60,L*1,.*60'):
    F.f_load(s); F.f_dead(); i=0; last=None; print()
    for p in seq.split(','):
        b,n=p.split('*')
        for _ in range(int(n)):
            F.f_frame(mask(b)); i+=1; f=feat(); d=(int(f[4]),int(f[12]),int(f[21]),int(f[28]),int(f[2]))
            if d!=last or i%12==0: print(i,b,f'x{f[0]} y{f[1]}({f[1]/16:.1f}) s{f[15]} v{f[2]},{f[3]} st{f[4]} h{f[12]} blink{fram[0xc6]} c{f[28]} d{f[27]}',end=' | ')
            last=d
sys.stdout.flush(); os._exit(0)
E
timeout 20 venv/bin/python spk.py | tr '|' '\n' | cut -c1-90 | head -90; grep -n "^spike\|\$12" NOTES 2>/dev/null | head -3
```

<details><summary>Result</summary>

```text
room 4.4 w 16 exits ['c0
  84 #^............^#
  85 #^............^#
  86 #^............^#
  87 #^............^#
  88 #^............^#
  89 #^............^#
  90 #^............^#
  91 #^............^#
  92 #^............^#
  93 #^............^#
  94 #^............^#
  95 #^..1......0..^#
  96 ################
  97 ################
  98 ................
  99 ................
hearts 2 cap 4

1 R x113 y16(1.0) s16 v1,0 st2 h2 blink0 c0 d0 
 8 R x119 y22(1.4) s22 v0,2 st2 h2 blink0 c0 d0 
 12 R x119 y32(2.0) s32 v0,3 st2 h2 blink0 c0 d0 
 17 R x120 y49(3.1) s49 v1,4 st2 h2 blink0 c0 d0 
 18 R x122 y53(3.3) s53 v2,4 st2 h2 blink0 c0 d0 
 24 R x134 y77(4.8) s77 v2,4 st2 h2 blink0 c0 d0 
 34 R x155 y117(7.3) s93 v3,4 st2 h2 blink0 c0 d0 
 36 R x161 y125(7.8) s93 v3,4 st2 h2 blink0 c0 d0 
 48 R x197 y173(10.8) s93 v3,4 st2 h2 blink0 c0 d0 
 53 R x211 y193(12.1) s93 v2,4 st2 h2 blink79 c0 d0 
 56 R x215 y205(12.8) s93 v0,4 st2 h2 blink76 c0 d0 
 60 R x215 y221(13.8) s93 v0,4 st2 h2 blink72 c0 d0 
 72 R x215 y269(16.8) s93 v0,4 st2 h2 blink60 c0 d0 
 84 R x215 y317(19.8) s93 v0,4 st2 h2 blink48 c0 d0 
 96 R x215 y365(22.8) s93 v0,4 st2 h2 blink36 c0 d0 
 108 R x215 y413(25.8) s93 v0,4 st2 h2 blink24 c0 d0 
 120 R x215 y461(28.8) s93 v0,4 st2 h2 blink12 c0 d0 
 132 R x215 y509(31.8) s93 v0,4 st2 h2 blink0 c0 d0 
 133 R x215 y513(32.1) s93 v0,4 st2 h1 blink79 c0 d0 
 
1 R x113 y16(1.0) s16 v1,0 st2 h2 blink0 c0 d0 
… 24 more lines
```

</details>

**19:16 Opus thinks**

> Spikes in Chain of Coins only hurt once and solid rock lies behind them, so a clip and an 80-row chain could be worth up to about 250 frames. I'm testing that now.

**19:16 Runs Bash**

```sh
cd /tmp/s; (timeout 100 venv/bin/python stageA.py /w/lab/new/any.bk2 2838 216 1500 4 110 0 44 > out/A_44.log 2>&1 &  timeout 100 venv/bin/python stageA.py /w/lab/new/any.bk2 2838 216 1500 4 110 1 44b > out/A_44b.log 2>&1 & wait); cat out/A_44.log out/A_44b.log
```

<details><summary>Result</summary>

```text
44 0 clips 0 different 4s
44b 0 clips 0 different 4s
Shell cwd was reset to /w/project
```

</details>

**19:16 Runs Bash**

```sh
cd /tmp/s; sed -e "s/collect=4000,linger=mx)/collect=4000,linger=mx,verbose=10)/" stageA.py > sA2.py; timeout 100 venv/bin/python sA2.py /w/lab/new/any.bk2 2838 216 600 4 110 0 44x; nm f/libfast.so | grep -c c_select
```

<details><summary>Result</summary>

```text
  step 0 n 4 best -44 x 111 y 16 v -1,0 st 2 166 fps
  step 10 n 16 best -38 x 112 y 29 v -1,3 st 2 10510 fps
  step 20 n 64 best -30 x 129 y 65 v 2,4 st 2 18367 fps
  step 30 n 127 best -19 x 151 y 105 v 3,4 st 2 29393 fps
  step 40 n 233 best -10 x 181 y 145 v 3,4 st 2 33476 fps
  step 50 n 351 best 4 x 209 y 185 v 2,4 st 2 34898 fps
  step 60 n 349 best 4 x 209 y 225 v 2,4 st 2 37944 fps
  step 70 n 297 best 4 x 209 y 265 v 2,4 st 2 40058 fps
  step 80 n 275 best 4 x 209 y 305 v 2,4 st 2 39987 fps
  step 90 n 226 best 4 x 210 y 345 v 3,4 st 2 40275 fps
  step 100 n 184 best 4 x 208 y 385 v 2,4 st 2 40306 fps
44x 0 clips 0 different 4s
1
Shell cwd was reset to /w/project
```

</details>

**19:17 Runs Bash**

```sh
cd /tmp/s; cat > spk2.py <<'E'
from legs import *
s=snap('/w/lab/new/any.bk2',[2838])[2838]
for seq in sys.argv[1].split('/'):
    F.f_load(s); F.f_dead(); i=0; a,b2=map(int,sys.argv[2].split('-')); print(seq)
    for p in seq.split(','):
        b,n=p.split('*')
        for _ in range(int(n)):
            F.f_frame(mask(b)); i+=1; f=feat()
            if a<=i<=b2: print(i,b,f'x{f[0]} y{f[1]}({(f[1]+32)/16:.2f}) s{f[15]} v{f[2]},{f[3]} st{f[4]} h{f[12]} bl{fram[0xc6]} c{f[28]} sk{f[6]} {f[32:35].tolist()}')
sys.stdout.flush(); os._exit(0)
E
timeout 20 venv/bin/python spk2.py "R*70/R*50,L*1,.*20" 49-58; grep -n "STA \$c6" dis.txt; grep -n "INC \$c6\|LDA #\$4f\|LDA #\$50" dis.txt | head
```

<details><summary>Result</summary>

```text
R*70
49 R x200 y177(13.06) s93 v3,4 st2 h2 bl0 c0 sk30 [8, 16, 9]
50 R x203 y181(13.31) s93 v3,4 st2 h2 bl0 c0 sk30 [8, 16, 8]
51 R x206 y185(13.56) s93 v3,4 st2 h2 bl0 c0 sk30 [8, 16, 7]
52 R x209 y189(13.81) s93 v3,4 st2 h2 bl0 c0 sk30 [8, 16, 6]
53 R x211 y193(14.06) s93 v2,4 st2 h2 bl79 c0 sk22 [8, 15, 24]
54 R x213 y197(14.31) s93 v2,4 st2 h2 bl78 c0 sk22 [8, 14, 24]
55 R x215 y201(14.56) s93 v2,4 st2 h2 bl77 c0 sk22 [8, 13, 24]
56 R x215 y205(14.81) s93 v0,4 st2 h2 bl76 c0 sk0 [8, 12, 24]
57 R x215 y209(15.06) s93 v0,4 st2 h2 bl75 c0 sk0 [8, 12, 24]
58 R x215 y213(15.31) s93 v0,4 st2 h2 bl74 c0 sk0 [8, 12, 24]
R*50,L*1,.*20
49 R x200 y177(13.06) s93 v3,4 st2 h2 bl0 c0 sk30 [8, 16, 9]
50 R x203 y181(13.31) s93 v3,4 st2 h2 bl0 c0 sk30 [8, 16, 8]
51 L x206 y185(13.56) s93 v3,4 st2 h2 bl0 c0 sk28 [8, 16, 8]
52 . x209 y189(13.81) s93 v3,4 st2 h2 bl0 c0 sk27 [8, 16, 8]
53 . x209 y193(14.06) s93 v0,4 st2 h2 bl79 c0 sk0 [8, 16, 24]
54 . x209 y197(14.31) s93 v0,4 st2 h2 bl78 c0 sk0 [8, 16, 24]
55 . x209 y201(14.56) s93 v0,4 st2 h2 bl77 c0 sk0 [8, 16, 24]
56 . x209 y205(14.81) s93 v0,4 st2 h2 bl76 c0 sk0 [8, 16, 24]
57 . x209 y209(15.06) s93 v0,4 st2 h2 bl75 c0 sk0 [8, 16, 24]
58 . x209 y213(15.31) s93 v0,4 st2 h2 bl74 c0 sk0 [8, 16, 24]
[5 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**19:17 Runs Bash**

```sh
cd /tmp/s; sed -n 7770,7860p dis.txt | cut -c1-70
```

<details><summary>Result</summary>

```text
[91 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**19:17 Runs Bash**

```sh
cd /tmp/s; grep -n "STA \$7f\|STZ \$7f\|INC \$7f\|DEC \$7f" dis.txt | head -40; L=$(grep -n "^00b1\|^00b2" dis.txt | head -1 | cut -d: -f1); grep -n "\$82" dis.txt | head -60 | cut -c1-60 | paste - - - -
```

<details><summary>Result</summary>

```text
[29 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**19:17 Runs Bash**

```sh
cd /tmp/s; grep -n "\$c5\b" dis.txt | cut -c1-50; grep -n "\$c6\b" dis.txt | cut -c1-50; for a in a560 a620 a690; do L=$(grep -n "^00$a" dis.txt | cut -d: -f1); [ -n "$L" ] && sed -n "$L,$((L+45))p" dis.txt | cut -c1-45 | paste - - - ; echo; done
```

<details><summary>Result</summary>

```text
[20 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**19:17 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle
d=pickle.load(open('out/rooms.pkl','rb')); print(type(d), len(d)); k=list(d)[0]; v=d[k]; print(k, type(v), v.keys() if isinstance(v,dict) else [type(z) for z in v][:6])
E
sed -n 1,25p rm.py
```

<details><summary>Result</summary>

```text
<class 'dict'> 240
(0, 3, 0) <class 'dict'> dict_keys(['ok', 'n', 'ram', 'pic'])
import pickle,sys,numpy as np
R=pickle.load(open('/tmp/s/out/rooms.pkl','rb'))
def ch(c,k):
    if 0x18<=c<0x20: return str(c-0x18)
    if 0x20<=c<0x28: return 'abcdefgh'[c-0x20]
    if c in(0x28,0x29): return 'v'
    if c==0x78: return 'S'
    if c==0x7c: return 'C'
    if c==0x5f: return '!'
    if c in(0x5e,): return 'G'
    if c in(0x16,0x17): return '|'
    if c==0x12: return '^'
    if c==0x70: return '$'
    if 0x58<=c and c not in(0x5e,0x5f): return '*'
    return '.' if k==0 else '#' if k==2 else '-' if k==1 else '/' if k>=0x80 else {5:'L',6:'H'}.get(k,'?')
for a in sys.argv[1:]:
    k=int(a,16); m=R[(k>>4,k&15,0)]['ram']; w=int(m[0x93]); h=int(m[0x95]); t=m[0x3000:0x3000+w*h].reshape(h,w); ty=m[0x400:0x500]
    print(a,w,h,'exits',[f'{x:02x}' for x in m[0x1411:0x1419]],'arr',list(zip(m[0x1419:0x1421].tolist(),m[0x1421:0x1429].tolist())))
    for y in range(h): print(f'{y:3d} '+''.join(ch(int(c),int(ty[c])) for c in t[y]))
Shell cwd was reset to /w/project
```

</details>

**19:17 Runs Bash**

```sh
cd /tmp/s; cat > shoes.py <<'E'
import pickle,numpy as np
R=pickle.load(open('/tmp/s/out/rooms.pkl','rb'))
for (a,b,c),v in sorted(R.items()):
    if c or not v['ok']: continue
    m=v['ram']; w,h=int(m[0x93]),int(m[0x95])
    if not w or w*h>0xd000: continue
    t=m[0x3000:0x3000+w*h].reshape(h,w); ty=m[0x400:0x500]
    s=[(int(x),int(y)) for y,x in zip(*np.nonzero(t==0x78))]
    if s: print(f'{a:x}.{b:x} {w}x{h} shoes at {s} exits',[f'{x:02x}' for x in m[0x1411:0x1419]])
    # other items
from collections import Counter
for r in ((4,4),(12,0),(12,2),(12,3),(12,5),(12,6),(12,8)):
    m=R[(r[0],r[1],0)]['ram']; w,h=int(m[0x93]),int(m[0x95]); t=m[0x3000:0x3000+w*h].reshape(h,w); ty=m[0x400:0x500]
    c=Counter(int(x) for x in t.ravel() if ty[x] not in (0,1,2) and ty[x]<0x80); print(f'{r[0]:x}.{r[1]:x}',[(hex(k),int(ty[k]),n) for k,n in c.most_common(12)])
E
venv/bin/python shoes.py; for L in 2676 2759 2933; do sed -n "$((L-14)),$((L+22))p" dis.txt | cut -c1-42 | paste - - - - ; echo; done
```

<details><summary>Result</summary>

```text
0.4 16x14 shoes at [(4, 4)] exits ['01', '01', '01', '01', '01', '01', '01', '01']
0.7 63x14 shoes at [(3, 3), (59, 3)] exits ['06', '01', '01', '01', '01', '01', '01', '01']
0.8 16x14 shoes at [(9, 3)] exits ['00', '00', '00', '00', '00', '00', '01', '00']
0.9 12x13 shoes at [(4, 2), (9, 6), (10, 12)] exits ['7a', '7b', '4c', '4c', '4c', '4c', '7c', '7d']
0.a 12x13 shoes at [(4, 2), (9, 6), (10, 12)] exits ['7a', '7b', '4c', '4c', '4c', '4c', '7c', '7d']
0.b 12x13 shoes at [(4, 2), (9, 6), (10, 12)] exits ['7a', '7b', '4c', '4c', '4c', '4c', '7c', '7d']
0.c 12x13 shoes at [(4, 2), (9, 6), (10, 12)] exits ['7a', '7b', '4c', '4c', '4c', '4c', '7c', '7d']
0.d 12x13 shoes at [(4, 2), (9, 6), (10, 12)] exits ['7a', '7b', '4c', '4c', '4c', '4c', '7c', '7d']
0.e 12x13 shoes at [(4, 2), (9, 6), (10, 12)] exits ['7a', '7b', '4c', '4c', '4c', '4c', '7c', '7d']
2.2 121x127 shoes at [(24, 9), (26, 9), (34, 9), (36, 9), (48, 33), (68, 45), (13, 46), (15, 46), (17, 46), (101, 61), (48, 62), (0, 63), (44, 66), (70, 66), (26, 67), (78, 73), (22, 75), (54, 75), (107, 78), (119, 79), (12, 83), (13, 84), (29, 84), (109, 88), (90, 89), (15, 91), (16, 91), (22, 92), (23, 92), (0, 106), (1, 106), (120, 106), (0, 107), (6, 108), (7, 108), (21, 109), (22, 109), (100,…
2.3 121x127 shoes at [(24, 9), (26, 9), (34, 9), (36, 9), (48, 33), (68, 45), (13, 46), (15, 46), (17, 46), (101, 61), (48, 62), (0, 63), (44, 66), (70, 66), (26, 67), (78, 73), (22, 75), (54, 75), (107, 78), (119, 79), (12, 83), (13, 84), (29, 84), (109, 88), (90, 89), (15, 91), (16, 91), (22, 92), (23, 92), (0, 106), (1, 106), (120, 106), (0, 107), (6, 108), (7, 108), (21, 109), (22, 109), (100,…
2.4 121x127 shoes at [(24, 9), (26, 9), (34, 9), (36, 9), (48, 33), (68, 45), (13, 46), (15, 46), (17, 46), (101, 61), (48, 62), (0, 63), (44, 66), (70, 66), (26, 67), (78, 73), (22, 75), (54, 75), (107, 78), (119, 79), (12, 83), (13, 84), (29, 84), (109, 88), (90, 89), (15, 91), (16, 91), (22, 92), (23, 92), (0, 106), (1, 106), (120, 106), (0, 107), (6, 108), (7, 108), (21, 109), (22, 109), (100,…
2.5 121x127 shoes at [(24, 9), (26, 9), (34, 9), (36, 9), (48, 33), (68, 45), (13, 46), (15, 46), (17, 46), (101, 61), (48, 62), (0, 63), (44, 66), (70, 66), (26, 67), (78, 73), (22, 75), (54, 75), (107, 78), (119, 79), (12, 83), (13, 84), (29, 84), (109, 88), (90, 89), (15, 91), (16, 91), (22, 92), (23, 92), (0, 106), (1, 106), (120, 106), (0, 107), (6, 108), (7, 108), (21, 109), (22, 109), (100,…
2.6 121x127 shoes at [(24, 9), (26, 9), (34, 9), (36, 9), (48, 33), (68, 45), (13, 46), (15, 46), (17, 46), (101, 61), (48, 62), (0, 63), (44, 66), (70, 66), (26, 67), (78, 73), (22, 75), (54, 75), (107, 78), (119, 79), (12, 83), (13, 84), (29, 84), (109, 88), (90, 89), (15, 91), (16, 91), (22, 92), (23, 92), (0, 106), (1, 106), (120, 106), (0, 107), (6, 108), (7, 108), (21, 109), (22, 109), (100,…
2.7 121x127 shoes at [(24, 9), (26, 9), (34, 9), (36, 9), (48, 33), (68, 45), (13, 46), (15, 46), (17, 46), (101, 61), (48, 62), (0, 63), (44, 66), (70, 66), (26, 67), (78, 73), (22, 75), (54, 75), (107, 78), (119, 79), (12, 83), (13, 84), (29, 84), (109, 88), (90, 89), (15, 91), (16, 91), (22, 92), (23, 92), (0, 106), (1, 106), (120, 106), (0, 107), (6, 108), (7, 108), (21, 109), (22, 109), (100,…
2.8 121x127 shoes at [(24, 9), (26, 9), (34, 9), (36, 9), (48, 33), (68, 45), (13, 46), (15, 46), (17, 46), (101, 61), (48, 62), (0, 63), (44, 66), (70, 66), (26, 67), (78, 73), (22, 75), (54, 75), (107, 78), (119, 79), (12,
… 34 more lines
```

</details>

**19:17 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00a3c0\|^00a3c1\|^00a3bf" dis.txt | head -1 | cut -d: -f1); sed -n "$L,$((L+50))p" dis.txt | cut -c1-42 | paste - - - -; sed -n 4325,4345p dis.txt | cut -c1-42 | paste - - - -; venv/bin/python - <<'E'
import numpy as np
for w in ('any','all'):
    lo=np.load(f'/tmp/s/out/{w}.lo.npy',mmap_mode='r'); c=np.asarray(lo[:,0xc5]).astype(int); e=np.asarray(lo[:,0xee]).astype(int); b=np.asarray(lo[:,0xef]).astype(int)
    for nm,v in (('c5',c),('ee',e),('ef',b)):
        ch=[i for i in range(400,len(v)) if (v[i]!=0)!=(v[i-1]!=0)]; print(w,nm,[(i,f'{lo[i][0x8a]:x}.{lo[i][0x8b]:x}',int(v[i])) for i in ch][:14])
E
```

<details><summary>Result</summary>

```text
[19 lines of game data left out]
any c5 []
any ee []
any ef []
all c5 [(9412, 'd.0', 40), (10995, 'd.2', 0), (19330, '5.3', 40), (20838, '5.4', 0)]
all ee [(2987, 'a.0', 1), (46575, 'e.2', 0)]
all ef []
Shell cwd was reset to /w/project
```

</details>

**19:17 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle,numpy as np
R=pickle.load(open('/tmp/s/out/rooms.pkl','rb'))
for (a,b,c),v in sorted(R.items()):
    if c or not v['ok']: continue
    m=v['ram']; w,h=int(m[0x93]),int(m[0x95])
    if not w or w*h>0xd000: continue
    t=m[0x3000:0x3000+w*h].reshape(h,w)
    n=int((t==0x7a).sum()+(t==0x79).sum())
    if 0<n<6: print(f'{a:x}.{b:x} {w}x{h}', {hex(c):[(int(x),int(y)) for y,x in zip(*np.nonzero(t==c))] for c in (0x73,0x76,0x79,0x7a,0x7e,0x7f) if (t==c).any() and (t==c).sum()<6})
E
grep -n -i "spike\|lightbulb\|invinc" /w/lab/new/*.txt | cut -c1-220 | head
```

<details><summary>Result</summary>

```text
0.5 23x16 {'0x79': [(18, 4)]}
1.0 100x40 {'0x79': [(4, 25)], '0x7a': [(4, 8)]}
1.1 100x40 {'0x73': [(35, 5)], '0x79': [(4, 25)]}
3.b 17x26 {'0x7a': [(4, 2)]}
3.c 17x26 {'0x7a': [(4, 22)]}
5.3 255x14 {'0x73': [(248, 4), (189, 10)], '0x7a': [(44, 3)]}
6.4 255x14 {'0x73': [(165, 10), (170, 10)], '0x79': [(99, 6), (28, 9)]}
9.1 59x61 {'0x73': [(30, 3), (18, 11), (55, 26)], '0x76': [(24, 11), (44, 19), (55, 28)], '0x7a': [(55, 22)]}
9.5 60x60 {'0x73': [(50, 5), (52, 5), (54, 5), (45, 41)], '0x79': [(11, 17)]}
9.7 21x60 {'0x73': [(6, 6), (14, 6)], '0x7a': [(10, 6)]}
a.3 17x21 {'0x73': [(13, 3)], '0x76': [(7, 3)], '0x7a': [(10, 3)]}
b.1 34x42 {'0x73': [(28, 27)], '0x7a': [(28, 33)]}
b.6 255x14 {'0x79': [(188, 3)]}
d.0 222x18 {'0x7a': [(155, 2)]}
d.1 222x17 {'0x79': [(52, 2)], '0x7f': [(69, 2)]}
/w/lab/new/6111S.txt:92:Flying room: You can skip the first hat, but acrossing the long amount of spikes without taking damage requires precise positioning and speed.
Shell cwd was reset to /w/project
```

</details>

**19:17 Runs Bash**

```sh
cd /tmp/s; for a in b03a b2da b738 c660 c747; do L=$(grep -n "^00$a" dis.txt | cut -d: -f1); echo "== $a"; sed -n "$((L-24)),$((L+4))p" dis.txt | cut -c1-40 | paste - - - - ; done
```

<details><summary>Result</summary>

```text
== b03a
[7 lines of game data left out]
; <- b020			
== b2da
[35 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**19:18 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00b2dd" dis.txt | cut -d: -f1); sed -n "$L,$((L+34))p" dis.txt | cut -c1-40 | paste - - - - ; L=$(grep -n "^00b8a8" dis.txt | cut -d: -f1); sed -n "$L,$((L+60))p" dis.txt | cut -c1-40 | paste - - - -; L=$(grep -n "^00b000\|^00afbc" dis.txt | head -1| cut -d: -f1); sed -n "$((L)),$((L+30))p" dis.txt | cut -c1-40 | paste - - - -
```

<details><summary>Result</summary>

```text
[33 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**19:18 Opus**

Damage would cost the shoes (speed 4 drops to 2), and without a hit he ends up exactly 4 px short of the rock, so Chain of Coins stays as it is. On to Down Deeper.

**19:18 Runs Bash**

```sh
cat >> /w/project/snes/NOTES.md <<'E'

## Dead end: a zip in Chain of Coins (4.4), 382 frames of plain falling (12:40)
Behind the spikes is solid rock for 90 rows, ideal for a chain (would save ~250 frames). But the spike test point is (x+16, y+28) and runs one frame late, so he gets to x+21+speed = 236 at best before the hit; the rock begins at 240: **4 px short**.
A hit ($CF0A) always sets the speed cap to 2 (shoes lost), so taking the hit is no use: the next shoes are at column 113 of the Caves. Invincibility ($C5, item tile $7A) lasts 720 frames and the nearest one is in the first room, 2,300 frames earlier.
E
cd /tmp/s; timeout 20 venv/bin/python g3.py 4305 0 62 0 19 | cut -c1-24 | paste - - | column -t -s$'\t'; timeout 20 venv/bin/python g3.py 4305 196 232 0 19| cut -c1-24 | paste - - - | column -t -s$'\t'; venv/bin/python tr.py any 4305 4442 6 | tr '|' '\n' | cut -c1-80
```

<details><summary>Result</summary>

```text
room c.2 w 20 exits ['c3     0 ###################
   1 ######...#....#####     2 #####...........###
   3 ####............###     4 ####.............##
   5 ###...............#     6 ###...............#
   7 ###...............#     8 ###..1............#
   9 ###------/........#    10 ##........//......#
  11 ##..........//....#    12 ##................#
  13 ##................#    14 ##................#
  15 ##........//------#    16 ####...../........#
  17 ####...//.........#    18 ####...............
  19 ####...............    20 ####...............
  21 ####............---    22 ####------//.......
  23 ##........../......    24 #............//....
  25 #..................    26 #..................
  27 #..................    28 #..............//--
  29 #.........../--....    30 #..//-//..//.......
  31 #.......--.........    32 #..................
  33 #--/...............    34 #.../..............
  35 #....//...//-/.....    36 #......//-.........
  37 #...../............    38 #..................
  39 #..............//-#    40 #.................#
  41 #//./##............    42 #######//..........
  43 #########/.........    44 ##########//.......
  45 ############....###    46 ###########.....###
  47 ###########.....###    48 ###########.....###
  49 ##..####........###    50 ##..###.......#####
  51 ##............#####    52 ##............#####
  53 ##............#####    54 ##....0......######
  55 ##..#####....######    56 ##..#####....######
  57 ##..#####.....#####    58 ##...####.....#####
  59 ##....##......#####    60 ##..........#######
  61 ###.........#######  
room c.2 w 20 exits ['c3   196 ...................   197 ...................
 198 ...................   199 ...................   200 ...................
 201 ...................   202 ...................   203 ...................
 204 ...................   205 /1.2/--./##...--..3   206 ..//#/..#/-734H7.1.
 207 //#../..HL2H.1//...   208 #/4--.b507L./.I./1H   209 ab65H./////?/..-...
 210 ba4H/?.-/.2b..ba4L/   211 /../#...-....b65//-   212 1La.....52////./.f.
 213 ..-.....1//..4....b   214 .5.//#./.dfch.f...-   215 ...L.b....5a57H///.
 216 ..egdfe...gch./h...   217 ...b4a5///././/e.c-   218 .-e.dg/d..g......5b
… 29 more lines
```

</details>

**19:18 Runs Bash**

```sh
cd /tmp/s; timeout 20 venv/bin/python g3.py 4305 54 206 0 20 | cut -c1-26 | awk 'NR>1' | paste - - - - | column -t -s$'\t'
```

<details><summary>Result</summary>

```text
  54 ##....0......#######    55 ##..#####....#######    56 ##..#####....#######    57 ##..#####.....######
  58 ##...####.....######    59 ##....##......######    60 ##..........########    61 ###.........########
  62 #####....###########    63 ####################    64 ####################    65 ....................
  66 ....................    67 ....................    68 ....................    69 ....................
  70 ....................    71 ....................    72 ....................    73 ....................
  74 ....................    75 ....................    76 ....................    77 ....................
  78 ....................    79 ....................    80 ....................    81 ....................
  82 ....................    83 ....................    84 ....................    85 ....................
  86 ....................    87 ....................    88 ....................    89 ....................
  90 ....................    91 ....................    92 ....................    93 ....................
  94 ....................    95 ....................    96 ....................    97 ....................
  98 ....................    99 ....................   100 ....................   101 ....................
 102 ....................   103 ....................   104 ....................   105 ....................
 106 ....................   107 ....................   108 ....................   109 ....................
 110 ....................   111 ....................   112 ....................   113 ....................
 114 ....................   115 ....................   116 ....................   117 ....................
 118 ....................   119 ....................   120 ....................   121 ....................
 122 ....................   123 ....................   124 ....................   125 ....................
 126 ....................   127 ....................   128 ....................   129 ....................
 130 ....................   131 ....................   132 ....................   133 ....................
 134 ....................   135 ....................   136 ....................   137 ....................
 138 ....................   139 ....................   140 ....................   141 ....................
 142 ....................   143 ....................   144 ....................   145 ....................
 146 ....................   147 ....................   148 ....................   149 ....................
 150 ....................   151 ....................   152 ....................   153 ....................
 154 ....................   155 ....................   156 ....................   157 ....................
 158 ....................   159 ....................   160 ....................   161 ....................
 162 ....................   163 ....................   164 ....................   165 ....................
 166 ....................   167 ....................   168 ....................   169 ....................
 170 ....................   171 ....................   172 ....................   173 ....................
 174 ....................   175 ....................   176 ....................   177 ....................
 178 ....................   179 ....................   180 ....................   181 ....................
 182 ....................   183 ....................   184 .................
…
```

</details>

**19:19 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle
R=pickle.load(open('/tmp/s/out/rooms.pkl','rb'))
for a,b in ((0,0),(0,1),(0,8),(6,6),(4,0),(4,1),(4,2),(4,3),(4,4),(4,8),(4,9),(12,0),(12,1),(12,2),(12,3),(12,4),(12,5),(12,6),(12,7),(12,8),(12,9),(12,10),(14,0),(14,1),(14,2)):
    m=R[(a,b,0)]['ram']; print(f'{a:x}.{b:x} {m[0x93]}x{m[0x95]} exits',[f'{x:02x}' for x in m[0x1411:0x1419]],'arr',list(zip(m[0x1419:0x1421].tolist(),m[0x1421:0x1429].tolist())),'cam',m[0x96:0x9a].tolist())
E
```

<details><summary>Result</summary>

```text
[2 lines of game data left out]
0.8 16x14 exits ['00', '00', '00', '00', '00', '00', '01', '00'] arr [(0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (3, 3), (3, 10)] cam [0, 0, 0, 0]
6.6 29x14 exits ['00', '00', '00', '00', '40', '00', '00', '00'] arr [(0, 0), (0, 0), (0, 0), (5, 9), (23, 9), (0, 0), (0, 0), (0, 0)] cam [0, 0, 13, 0]
[3 lines of game data left out]
4.3 17x15 exits ['00', '42', '00', '00', '00', '00', '00', '44'] arr [(0, 0), (4, 4), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)] cam [0, 0, 1, 0]
4.4 16x98 exits ['c0', '49', '00', '00', '00', '00', '00', '00'] arr [(11, 94), (4, 94), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (7, 129)] cam [0, 0, 0, 84]
4.8 37x15 exits ['00', '00', '00', '00', '42', '00', '00', '00'] arr [(0, 0), (0, 0), (0, 0), (0, 0), (31, 139), (0, 0), (3, 8), (0, 0)] cam [0, 0, 21, 0]
4.9 16x15 exits ['00', '44', '00', '00', '00', '00', '00', '00'] arr [(0, 0), (3, 12), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)] cam [0, 0, 0, 1]
c.0 200x14 exits ['44', 'c2', '00', '00', '00', '00', '00', 'c1'] arr [(5, 7), (195, 7), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (67, 10)] cam [0, 0, 184, 0]
c.1 20x14 exits ['00', '00', '00', '00', '00', '00', '00', 'c0'] arr [(0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (5, 9)] cam [0, 0, 4, 0]
c.2 20x65 exits ['c3', 'c0', '00', '00', '00', '00', '00', '00'] arr [(6, 53), (5, 7), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)] cam [0, 0, 4, 51]
c.3 200x15 exits ['c2', 'c5', '00', '00', '00', '00', '00', 'c4'] arr [(5, 8), (195, 8), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (29, 2)] cam [0, 1, 184, 1]
c.4 20x14 exits ['00', '00', '00', '00', '00', '00', '00', 'c3'] arr [(0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (16, 7)] cam [0, 0, 4, 0]
c.5 19x150 exits ['c6', 'c3', '00', '00', '00', '00', '00', '00'] arr [(14, 119), (4, 7), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)] cam [0, 0, 3, 136]
c.6 200x14 exits ['c5', 'c7', 'c8', '00', '00', '00', '00', '00'] arr [(5, 7), (153, 129), (195, 7), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)] cam [0, 0, 184, 0]
c.7 200x14 exits ['c0', 'c9', 'c6', '00', '00', '00', '00', '00'] arr [(0, 0), (195, 7), (5, 7), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)] cam [0, 0, 184, 0]
c.8 200x14 exits ['c0', 'c9', 'c6', '00', '00', '00', '00', '00'] arr [(0, 0), (195, 7), (5, 7), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)] cam [0, 0, 184, 0]
c.9 200x14 exits ['ca', 'c8', '00', '00', '00', '00', '00', '00'] arr [(195, 7), (5, 7), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)] cam [0, 0, 184, 0]
c.a 193x21 exits ['c9', 'e0', '00', '00', '00', '00', '00', '00'] arr [(4, 5), (188, 5), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)] cam [0, 0, 177, 7]
e.0 18x14 exits ['00', 'e1', '00', '00', '00', '00', '00', '00'] arr [(4, 10), (3, 10), (2, 10), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)] cam [1, 0, 1, 0]
e.1 162x14 exits ['e2', '00', '00', '00', '00', '00', '00', '00'] arr [(0, 0), (25, 10), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)] cam [0, 0, 146, 0]
e.2 24x15 exits ['00', '00', '00', '00', '00', '00', '00', '00'] arr [(4, 11), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)] cam [1, 0, 7, 0]
Shell cwd was reset to /w/project
```

</details>

**19:19 Runs Bash**

```sh
cd /tmp/s; venv/bin/python rm.py ca | awk 'NR==1{print substr($0,1,200)} NR>1{print substr($0,1,102)}'; venv/bin/python rm.py ca | awk 'NR>1{print substr($0,1,4) substr($0,103,100)}'; grep -n "c.a\|c\.a clip" /w/project/snes/NOTES.md | cut -c1-300
```

<details><summary>Result</summary>

```text
ca 193 21 exits ['c9', 'e0', '00', '00', '00', '00', '00', '00'] arr [(4, 5), (188, 5), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)]
  0 ##################################################################################################
  1 ####..................#######..............###................#######....#.........###............
  2 ####....................#####..............#.#..................#####................#............
  3 ###.....................####....................................####..............................
  4 ##......................#*#.....................................#.#......*........................
  5 ##................................*...............................................................
  6 ##..0.......................................................*.................*.................*.
  7 #######................................*.............................................*............
  8 ########........................................*..........................................*......
  9 #########.................................*....................*..................................
[8 lines of game data left out]
 18 ###########.....##..........#########......####.........###......######..####.......#######.......
 19 ###########....####......############....#########......######.#################....#######.......
 20 ##################################################################################################
  0 ###############################################################################################
  1 ...............................................####..##..#.......#..#..............####...#####
  2 ...............................................#.#...................................*......###
  3 ............................................................................................###
  4 ...................................*.........................................................##
  5 ................................................*.................................*..........##
  6 .......*...*........*..........................................*..........*...............1..##
  7 ................*.............*.........*..............................*................#######
  8 ........................................................*.............*......*.........########
  9 .*......................*.................................*......................*....#########
[8 lines of game data left out]
 18 ..######..####....*......#########...###......######..#####..####.......#######.###############
 19 #################.....############...######.########################....#######################
 20 ###############################################################################################
8:  a lag frame is a frame in which no joypad register was read. Their movie: 10,383 lines, reaches the ending with inputs unchanged
20:* Acceleration (`$C8DF` left, `$C905` right): counter at `$02 + 2*speed` counts down, at zero it is refilled from the next byte and speed changes by one,
34:  and 46 (`$5E`) are out of reach. Reachable writes are `$62` (platform flag), `$76`, `$B0`, `$C2`: nothing worth having.
38:* Only on walls to his **right**. He coasts right at 3 or 4 px/frame in the air while *facing left* (one tap of Left; the skid counter keeps him going).
52:* Which real or junk door he ends at depends only on c (mod 16) and on x. The chain sur
…
```

</details>

**19:20 Opus thinks**

> The junk below the map has touch doors that skip the door animation, which could also shorten Chain Rooms 4.0 and 4.1, so I'm checking those maps next.

**19:20 Runs Bash**

```sh
cd /tmp/s; venv/bin/python rm.py 40 | cut -c1-60; venv/bin/python tr.py any 1885 2049 8 | tr '|' '\n' | cut -c1-72
```

**19:20 Runs Bash**

```sh
cd /tmp/s; timeout 20 venv/bin/python g3.py 1885 100 128 0 40 | cut -c1-48; venv/bin/python rm.py 41 | cut -c1-48;  venv/bin/python tr.py any 2182 2270 6 | tr '|' '\n' | cut -c1-72
```

<details><summary>Result</summary>

```text
40 40 39 exits ['00', '40', '40', '00', '66', '46', '41', '0
  0 ########################################
  1 ########################################
  2 #####|...............|.######.......|.##
  3 #####|...............|.######.......|.##
  4 #####|...............|..|.###.......|.##
  5 ##.|.|...............|..|.###...6...|.##
  6 ##.|.|.######^.......|..|.#########.|.##
  7 ##.|.|.#######..........|.#########.|.##
  8 ##.|.|....#####^........|.#########.|.##
  9 ##.|....*.######.....#..|.#!#######.|.##
[8 lines of game data left out]
 18 ##.....|.###.|.......##.|.###.|.....|.##
 19 ##.....|.###.|.......##.|.###.|.....|.##
[19 lines of game data left out]
1885 R x72(4.5) y544(34.0) sy144 v1,0 st0 sk14 f2:0 col23 row9 rm4.0 c8,
 1893 R x81(5.1) y544(34.0) sy144 v2,0 st0 sk22 f2:0 col6 row34 rm4.0 c8
 1901 R x98(6.1) y544(34.0) sy144 v3,0 st0 sk30 f2:0 col7 row34 rm4.0 c8
 1909 RB x122(7.6) y540(33.8) sy140 v3,-4 st1 sk30 f2:0 col9 row33 rm4.0
 1917 RB x146(9.1) y508(31.8) sy108 v3,-4 st2 sk30 f2:0 col10 row31 rm4.
 1925 RB x161(10.1) y487(30.4) sy98 v1,-4 st1 sk14 f2:0 col11 row30 rm4.
 1933 R x172(10.8) y457(28.6) sy98 v2,-3 st2 sk22 f2:0 col12 row28 rm4.0
 1941 R x188(11.8) y439(27.4) sy96 v2,-1 st2 sk22 f2:0 col13 row27 rm4.0
 1949 R x207(12.9) y438(27.4) sy96 v3,0 st2 sk30 f2:0 col14 row27 rm4.0 
 1957 R x238(14.9) y454(28.4) sy96 v4,3 st2 sk38 f2:0 col16 row28 rm4.0 
 1965 R x270(16.9) y483(30.2) sy96 v4,4 st2 sk38 f2:0 col18 row30 rm4.0 
 1973 R x302(18.9) y512(32.0) sy112 v4,0 st0 sk38 f2:0 col20 row32 rm4.0
 1981 RB x334(20.9) y504(31.5) sy104 v4,-4 st1 sk38 f2:0 col22 row31 rm4
 1989 R x366(22.9) y472(29.5) sy96 v4,-4 st2 sk38 f2:0 col24 row29 rm4.0
 1997 . x397(24.8) y464(29.0) sy96 v0,1 st2 sk0 f2:0 col26 row31 rm4.0 c
 2005 . x405(25.3) y368(23.0) sy-1 v0,0 st2 sk0 f2:0 col26 row25 rm4.0 c
 2013 R x413(25.8) y378(23.6) sy9 v1,2 st2 sk14 f2:0 col27 row23 rm4.0 c
 2021 R x429(26.8) y881(55.1) sy511 v2,1 st2 sk22 f2:0 col28 row55 rm4.0
 2029 . x445(27.8) y2947(184.2) sy2559 v2,3 st2 sk21 f2:0 col29 row184 r
 2037 R x457(28.6) y3721(232.6) sy3327 v1,0 st2 sk14 f2:0 col30 row232 r
 2045 . x485(30.3) y4192(262.0) sy3796 v0,0 st3 sk0 f2:0 col30 row6 rm4.
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
room 4.0 w 40 exits ['00', '40', '40', '00', '66
 100 ........................................
 101 ........................................
 102 ................0H5H.L0L.2HL52.L562LL42.
 103 H.HL02H40H5H.L0L.2HL52.L562LL42.H.HL02H4
 104 0H5H.L0L.2HL52.L562LL42.H.HL02H40H5H.L0L
 105 .2HL52.L562LL42.H.HL02H40H5H.L0L.2HL52.L
 106 562LL42.H.HL02H40H5H.L0L.2HL52.L562LL42.
 107 H.HL02H40H5H.L0L.2HL52.L562LL42.H.HL02H4
 108 0H5H.L0L.2HL52.L562LL42.H.HL02H40H5H.L0L
 109 .2HL52.L562LL42.H.HL02H40H5H.L0L.2HL52.L
 110 562LL42.H.HL02H40H5H.L0L.2HL52.L562LL42.
 111 H.HL02H40H5H.L0L.2HL52.L562LL42.H.HL02H4
 112 0H5H.L0L.2HL52.L562LL42.H.HL02H40H5H.L0L
 113 .2HL52.L562LL42.H.HL02H40H5H.L0L.2HL52.L
 114 562LL42.H.HL02H40H5H.L0L.2HL52.L562LL42.
 115 H.HL02H40H5H.L0L.2HL52.L562LL42.H.HL02H4
 116 0H5H.L0L.2HL52.L562LL42.H.HL02H40H5H.L0L
 117 .2HL52.L562LL42.H.HL02H40H5H.L0L.2HL52.L
 118 562LL42.H.HL02H40H5H.L0L.2HL52.L562LL42.
 119 H.HL02H40H5H.L0L.2HL52.L562LL42.H.HL02H4
 120 0H5H.L0L.2HL52.L562LL42.H.HL02H40H5H.L0L
 121 .2HL52.L562LL42.H.HL02H40H5H.L0L.2HL52.L
 122 562LL42.H.HL02H40H5H.L0L.2HL52.L562LL42.
 123 H.HL02H40H5H.L0L.2HL52.L562LL42.H.HL02H4
 124 0H5H.L0L.2HL52.L562LL42.H.HL02H40H5H.L0L
 125 .2HL52.L562LL42.H.HL02H40H5H.L0L.2HL52.L
 126 562LL42.H.HL02H40H5H.L0L.2HL52.L562LL42.
 127 H.HL02H40H5H.L0L.2HL52.L562LL42.H.HL02H4
41 40 39 exits ['40', '45', '00', '00', '00', '0
  0 ########################################
  1 ############################........|.##
  2 ##.|......######.|.##......G........|.##
  3 ##.|......######.|.##......G........|.##
  4 ##.|......###.|..|.##......G........|.##
  5 ##.|...0..###.|..|.##..6...G...*....|.##
  6 ##.|.########.|..|.######./#...#*...|.##
  7 ##.|.########.|....######.##...##*..|.##
  8 ##.|.########.|....######.##....|...|.##
  9 ##.|.######!#.|....######.##^...|...|.##
… 20 more lines
```

</details>

**19:20 Runs Bash**

```sh
cd /tmp/s; cat > hot3.py <<'E'
"""hot3.py <movie> <frame> <target hex> <maxf> <tmax> <k> <cap> <seed> <procs>: explorer that favours living chains; prints exits"""
import pickle; from explore import *; from st import snap
mv,fr,tgt,maxf,tm,k,cap,seed,pr=sys.argv[1],int(sys.argv[2]),int(sys.argv[3],16),int(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7]),int(sys.argv[8]),int(sys.argv[9]); s=snap(mv,[fr]); X=Explorer(cap,12,pr); A=[mask(a) for a in ('R','L','.','LR','LB','RB','B','D','U')]
F.f_load(s[fr]); c0=int(fram[0x84]); hot=lambda f:((f[:,15]+16)&255)<32
out=X.run(s[fr],A,maxf=maxf,k=k,tmax=tm,seed=seed,prune=lambda f:(f[:,11]<c0),prefer=lambda g:-np.where(((g[:,15]+16)&255)<32,10,0)-np.where(g[:,28]==2,3,0),goals=20,target=(tgt,1))
print({o[1]:len(o[2]) for o in reversed(out)}); ok=[(len(o[2]),o[2],o[3]) for o in out if o[1][0]==tgt]; pickle.dump(ok,open(f'out/hot3_{fr}_{seed}.pkl','wb'))
if ok: print('best',ok[0][0],'at frame',fr+ok[0][0],ok[0][2][[0,1,2,10,32,33,34]].tolist())
X.bm.close(); sys.stdout.flush(); os._exit(0)
E
(timeout 100 venv/bin/python hot3.py /w/lab/new/any.bk2 1998 41 70 60 1 8000 0 4 > out/a.log 2>&1 & timeout 100 venv/bin/python hot3.py /w/lab/new/any.bk2 2256 42 40 60 1 8000 0 4 > out/b.log 2>&1 & wait); cat out/a.log; cat out/b.log
```

<details><summary>Result</summary>

```text
  171 places in 70 frames, 60s, 74080 fps
{}
  exit to 42 type 2 after 14 frames at x 111 y 95  (1s, 41 places)
  exit to 45 type 2 after 15 frames at x 180 y 112  (2s, 44 places)
  exit to 0 type 1 after 40 frames at x 53 y 1664  (24s, 267 places)
  280 places in 40 frames, 24s, 63481 fps
{(0, 1): 40, (69, 2): 15, (66, 2): 14}
best 14 at frame 2270 [111, 95, 1, 2, 7, 16, 1]
Shell cwd was reset to /w/project
```

</details>

**19:21 Opus thinks**

> Their Chain Room already uses a full 256-row chain, so little is left to gain there. I'm writing one general search guided by their own path and running it on every room that isn't a flat cave.

**19:22 Runs Bash**

```sh
cd /tmp/s; cat > rb.py <<'E'
"""rb.py <movie> <control> <target hex> <seed> <W> <procs> <tag> [ref: movie:control:end] [slack]: room search guided by a reference run of the same room; value = frames + acceleration still unpaid"""
import pickle; from ref import *; from st import snap
mv,fr,tgt,sd,W,procs,tag=sys.argv[1],int(sys.argv[2]),int(sys.argv[3],16),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),sys.argv[7]
rm,rc,re_=(sys.argv[8].split(':') if len(sys.argv)>8 and ':' in sys.argv[8] else ('/w/lab/new/any.bk2',None,None)); slack=int(sys.argv[9]) if len(sys.argv)>9 else 6
rc,re_=int(rc),int(re_); s=snap(mv,[fr])[fr]; s0=snap(rm,[rc])[rc]; ref=load(rm)[rc:re_]; ref+= [0]*(re_-rc-len(ref))
R=Ref(s0,ref[:-1]); F.f_load(s); cap=int(fram[0x84]); room=int(fram[0x8a])<<4|int(fram[0x8b]); hp=int(fram[0xc3]); bm=Beam(W,12,procs)
A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','U','D','UR','UL')] if sd%4!=3 else [mask(q) for q in ('R','L','.','LR','RB','LB','B','U','D','l','r')]
rng=np.random.default_rng(sd); nz=[1.0,3.0,0.4,1.5,2.0,0.7,4.0,1.0][sd%8]; back,ah=[(15,10),(20,16),(10,8),(20,20),(30,25),(12,12),(15,20),(8,14)][sd%8]; w2=[0.7,0.5,1.0,0.3,0.7,0.7,0.5,1.0][sd%8]
low=lambda f:(f[:,15].astype(np.int64)&255)
def bucket(f): return ((f[:,1].astype(np.int64)+512)>>2)*(1<<22)+((f[:,0].astype(np.int64)+64)>>2)*(1<<8)+(f[:,2]+8)*8+(f[:,4]&3)*2+(((low(f)+16)&255)<32)
bucket.cap=[3,5,2,4,6,3,8,3][sd%8]
rmf=lambda f:f[:,8]<<4|f[:,9]
def goal(f): return (rmf(f)==tgt)&(f[:,11]>=cap)
def prune(f): return (f[:,4]==15)|(f[:,11]<cap)|((rmf(f)!=room)&(rmf(f)!=tgt))|(f[:,21]!=0)&(rmf(f)==room)
def score(f): return -R.left(f,bm.t,back=back,ahead=ah)-lost2(f)*w2+rng.random(len(f))*nz
t=time.time(); r=bm.run(s,A,score,goal,maxsteps=len(ref)+slack,k=1,prune=prune,bucket=bucket,collect=60,linger=8)
if r:
    v=lambda z:len(z[0])+float(lost2(z[1][None],4 if cap==4 else cap)[0]); r.sort(key=v); q,f=r[0]; m=min(len(z[0]) for z in r)
    print(f'{tag} {room:02x}>{tgt:02x} seed {sd} w{W}: best value {v(r[0]):.1f} ({len(q)} frames, counters {f[32]},{f[33]},{f[34]} v {f[2]}), shortest {m}; reference {len(ref)}  {time.time()-t:.0f}s',flush=True); pickle.dump([(len(z[0]),z[0],z[1]) for z in r],open(f'out/rb_{tag}_{sd}.pkl','wb'))
else: print(f'{tag} {room:02x}>{tgt:02x} seed {sd} w{W}: nothing within {len(ref)+slack}, last',bm.last and bm.last[0][:6].tolist(),f'{time.time()-t:.0f}s',flush=True)
bm.close(); sys.stdout.flush(); os._exit(0)
E
A=/w/lab/new/any.bk2
r(){ timeout 110 venv/bin/python rb.py $A $1 $2 $4 $5 2 $6 $A:$1:$3; }
(r 757 08 830 0 600 h1 & r 914 01 993 0 600 l1 & r 1598 40 1705 0 600 m & r 2182 42 2270 0 600 a & wait) 2>&1
```

<details><summary>Result</summary>

```text
h1 00>08 seed 0 w600: best value 77.0 (73 frames, counters 8,5,24 v -1), shortest 73; reference 73  10s
l1 08>01 seed 0 w600: nothing within 85, last [49, 48, -2, 0, 0, 0] 13s
a 41>42 seed 0 w600: nothing within 94, last [96, 174, 1, 0, 2, 255] 16s
m 66>40 seed 0 w600: nothing within 113, last [298, 144, 2, 0, 3, 0] 17s
Shell cwd was reset to /w/project
```

</details>

**19:22 Runs Bash**

```sh
cd /tmp/s; cat >> ref.py <<'E'

def follow(R, front, t):
    """how the best of the beam stands against the reference at the same time (diagnosis)"""
    b = front[0]; q = R.r[min(t, R.T) - 1]; return f'{t}: ({b[0]},{b[1]} v{b[2]} st{b[4]}) ref ({q[0]},{q[1]} v{q[2]} st{q[6]})'
E
python3 - <<'E'
s=open('/tmp/s/rb.py').read()
s=s.replace("t=time.time(); r=bm.run(","chk=(lambda step,f:(print(follow(R,bm.front,step),flush=True) if step and step%12==0 else None) or True) if os.environ.get('CHK') else None\nt=time.time(); r=bm.run(").replace("collect=60,linger=8)","collect=60,linger=8,check=chk)")
open('/tmp/s/rb.py','w').write(s)
E
A=/w/lab/new/any.bk2; (CHK=1 timeout 110 venv/bin/python rb.py $A 1598 40 0 1500 4 m $A:1598:1705 > out/m.log & CHK=1 timeout 110 venv/bin/python rb.py $A 914 01 0 1500 4 l1 $A:914:993 > out/l1.log & wait); cat out/m.log out/l1.log; venv/bin/python rm.py 66
```

<details><summary>Result</summary>

```text
12: (89,144 v2 st0) ref (89,144 v2 st0)
24: (114,144 v3 st0) ref (114,144 v3 st0)
36: (162,112 v4 st1) ref (162,144 v4 st0)
48: (210,136 v4 st2) ref (210,122 v4 st2)
60: (258,97 v4 st2) ref (258,109 v4 st2)
72: (298,124 v4 st2) ref (302,128 v0 st0)
84: (296,130 v2 st2) ref (313,128 v0 st3)
96: (296,144 v2 st0) ref (335,120 v1 st2)
108: (352,144 v2 st0) ref (354,144 v2 st0)
m 66>40 seed 0 w1500: best value 123.5 (107 frames, counters 8,9,24 v 1), shortest 107; reference 107  22s
12: (57,124 v2 st2) ref (57,132 v2 st1)
24: (81,119 v2 st2) ref (81,103 v2 st2)
36: (104,95 v2 st2) ref (105,111 v2 st2)
48: (94,67 v-2 st2) ref (122,72 v1 st2)
60: (69,65 v-2 st2) ref (100,47 v-3 st2)
72: (79,66 v-2 st2) ref (64,48 v-3 st0)
84: (55,48 v-2 st0) ref (46,48 v-3 st0)
l1 08>01 seed 0 w1500: nothing within 85, last [53, 48, -2, 0, 0, 0] 15s
66 29 14 exits ['00', '00', '00', '00', '40', '00', '00', '00'] arr [(0, 0), (0, 0), (0, 0), (5, 9), (23, 9), (0, 0), (0, 0), (0, 0)]
  0 #############################
  1 #############################
  2 ###.................#########
  3 ###.................#########
  4 ###.................#########
  5 ###.................#########
  6 ###...........*.....#########
  7 ###.................G.....###
  8 ###.---.............G.....###
  9 ###.................G.....###
 10 ###..0..............G..4..###
 11 #############################
 12 #############################
 13 #############################
Shell cwd was reset to /w/project
```

</details>

**19:23 Opus thinks**

> Their hall and music-room paths are already tight, so I'm focusing on the route: take only the first shoes in the living room to skip the 250-frame walk back, and grab the second pair at 4.8 on the way. Starting with the living room.

**19:23 Runs Bash**

```sh
cd /tmp/s; venv/bin/python rm.py 08 42 48 | cut -c1-90;  venv/bin/python tr.py any 914 993 6 | tr '|' '\n' | cut -c1-72; venv/bin/python tr.py any 1162 1243 6 | tr '|' '\n' | cut -c1-72; venv/bin/python - <<'E'
import numpy as np
lo=np.load('/tmp/s/out/any.lo.npy',mmap_mode='r'); c=lo[:,0x84]; print([(i,int(c[i])) for i in range(700,1300) if c[i]!=c[i-1]])
E
```

**19:23 Runs Bash**

```sh
cd /tmp/s; sed -n 1,60p r08.py; ls -la out/r08_0.pkl; venv/bin/python tr.py any 2330 2580 12 | tr '|' '\n' | cut -c1-72
```

<details><summary>Result</summary>

```text
08 16 14 exits ['00', '00', '00', '00', '00', '00', '01', '00'] arr [(0, 0), (0, 0), (0, 0
  0 ################
  1 #..............#
  2 #..............#
  3 #.....*..S..*..#
  4 #..6...........#
  5 #-----?........#
  6 #......?....*..#
  7 #.......-......#
  8 #........?-----#
  9 #.......?......#
 10 #......?....*..#
 11 #..7..-........#
 12 ################
 13 ################
[1 line of game data left out]
  0 ##############################g###########################################ee####
  1 ##############################|###########################################..####
  2 ##........|........|...|......|..|..|.|...###..|...###..........^###..........##
  3 ##........|........|...|......|..|..|.|...###..|...###..........^###..........##
  4 ##........|........|...|......|..|..|.|....|...|....|...........^###..........##
  5 ##........|........|...|......|..|..|.|....|...|....|...^###^...^###..........##
  6 ##........*........|...|.........|..|......|...|....|...^###^...^###..........##
  7 ##.................|.............|..|......|...*....|...^###^....###..........##
  8 ##..................................|......|........|.######^.................##
  9 ##..................................|......|........|.######^.................##
 10 ##..5.......................2..............|..........######^..............1..##
 11 #######.......*...........#####.......................######^............#######
 12 #######...................#####.......................######^....###.....#######
 13 #######^^^^^^^^^^^^^^^^^^^#####^^^^^^^^^^^^^^^^^^^^^^^######^...^###^^^^^#######
 14 ############################################################^...^###############
 15 ############################################################hhhhh###############
48 37 15 exits ['00', '00', '00', '00', '42', '00', '00', '00'] arr [(0, 0), (0, 0), (0, 0
  0 #####################################
  1 #####################################
  2 #####################################
  3 #####################################
  4 ##.................................##
  5 ##.................................##
  6 ##.S.*.*.$.$.$.$.$.$.$.$.$.$.$.$.$.##
… 40 more lines
```

</details>

<details><summary>Result</summary>

```text
from legs import *
fr=914; s=snap('/w/lab/new/any.bk2',[fr])[fr]; seed=int(sys.argv[1]); bm=Beam(1500,10,int(sys.argv[2]))
F.f_load(s)
L=[dict(score=lambda f:np.maximum(np.abs(f[:,0]-126)/2.0,np.abs(f[:,1]-62)/3.0)+np.where(f[:,1]>100,np.maximum(0,112-f[:,0])/2.0,0),goal=lambda f:f[:,11]==3,max=75,keep=80,linger=5,value=lambda f:float(f[31])*0.0-float(max(0,-f[2]))*3),
   dict(score=lambda f:np.maximum(np.maximum(0,f[:,0]-58)/3.0,np.maximum(0,160-f[:,1])/3.6)+lost(f)*0.3,to=0x00,max=70,prune=lambda f:f[:,11]<3)]
r=legs(bm,s,L,seed,1500); 
if r: print('0.8 there and back:',len(r[0][0]),'frames; leaves at',fr+len(r[0][0]),[int(v) for v in r[0][1][:6]],flush=True); save(f'r08_{seed}',r)
bm.close(); sys.stdout.flush(); os._exit(0)
-rw-r--r-- 1 user user 23762 Dec 26 11:08 out/r08_0.pkl
2330 R x440(27.5) y144(9.0) sy128 v1,2 st0 sk14 f2:0 col9 row7 rm4.2 c2,
 2342 R x463(28.9) y144(9.0) sy128 v2,0 st0 sk22 f2:0 col30 row9 rm4.2 c
 2354 RB x500(31.2) y128(8.0) sy112 v4,-4 st1 sk38 f2:0 col32 row8 rm4.2
 2366 RB x548(34.2) y87(5.4) sy71 v4,-2 st2 sk38 f2:0 col35 row5 rm4.2 c
 2378 RB x596(37.2) y79(4.9) sy63 v4,0 st2 sk38 f2:0 col38 row5 rm4.2 c8
 2390 RB x644(40.2) y108(6.8) sy92 v4,4 st2 sk38 f2:0 col41 row6 rm4.2 c
 2402 RB x685(42.8) y148(9.2) sy132 v1,0 st1 sk14 f2:0 col44 row9 rm4.2 
 2414 RB x702(43.9) y102(6.4) sy86 v2,-3 st2 sk22 f2:0 col45 row6 rm4.2 
 2426 B x726(45.4) y83(5.2) sy67 v2,0 st2 sk21 f2:0 col46 row5 rm4.2 c8,
 2438 R x742(46.4) y69(4.3) sy53 v1,-2 st2 sk14 f2:0 col47 row4 rm4.2 c3
 2450 R x773(48.3) y64(4.0) sy48 v3,1 st2 sk30 f2:0 col49 row4 rm4.2 c8,
 2462 R x809(50.6) y96(6.0) sy80 v3,4 st2 sk30 f2:0 col51 row6 rm4.2 c8,
 2474 R x828(51.8) y99(6.2) sy83 v1,-1 st2 sk14 f2:0 col53 row6 rm4.2 c2
 2486 RB x851(53.2) y84(5.2) sy68 v2,-4 st1 sk22 f2:0 col54 row5 rm4.2 c
 2498 R x888(55.5) y45(2.8) sy29 v4,-2 st2 sk38 f2:0 col56 row2 rm4.2 c8
 2510 R x936(58.5) y40(2.5) sy24 v4,1 st2 sk38 f2:0 col59 row2 rm4.2 c8,
 2522 R x978(61.1) y72(4.5) sy56 v3,4 st2 sk30 f2:0 col62 row4 rm4.2 c8,
 2534 R x1014(63.4) y120(7.5) sy104 v3,4 st2 sk30 f2:0 col64 row7 rm4.2 
 2546 R x1056(66.0) y160(10.0) sy144 v4,0 st0 sk38 f2:0 col67 row10 rm4.
 2558 R x1104(69.0) y141(8.8) sy125 v4,-2 st2 sk38 f2:0 col70 row8 rm4.2
 2570 R x1152(72.0) y143(8.9) sy127 v4,2 st2 sk38 f2:0 col73 row9 rm4.2
Shell cwd was reset to /w/project
```

</details>

**19:23 Runs Bash**

```sh
cd /tmp/s; cat > r08b.py <<'E'
from legs import *
from ref import *
fr=914; TH='/w/lab/new/any.bk2'; s=snap(TH,[fr])[fr]; seed,W,pr=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); bm=Beam(W,10,pr); ref=load(TH)[914:968]; R=Ref(s,ref)
L=[dict(score=lambda f:R.left(f,bm.t,back=[8,12,16][seed%3],ahead=[8,14,10][seed%3])+lost2(f)*0.4,goal=lambda f:f[:,11]==3,max=62,keep=400,carry=400,linger=[4,8,12][seed%3],noise=[1.0,2.0,0.6][seed%3],value=lambda f:float(abs(f[0]-60))/3-float(f[2]<0)*3),
   dict(score=lambda f:np.maximum(np.maximum(0,f[:,0]-55)/3.0+lost2(f,3)*0.8,np.maximum(0,160-f[:,1])/3.9)*1.0+np.maximum(0,160-f[:,1])*0.05,to=0x00,max=60,keep=60,linger=8,value=lambda f:float(lost2(f[None],3)[0]),prune=lambda f:f[:,11]<3,acts=('L','LB','.','R','LR','UL','B','D','U','UR'))]
r=legs(bm,s,L,seed,W)
if r: q,f=r[0]; print('0.8 there and back:',len(q),'frames; leaves at',fr+len(q),f[[0,1,2,32,33,34]].tolist(),'shortest',min(len(z[0]) for z in r),flush=True); save(f'r08b_{seed}',r)
bm.close(); sys.stdout.flush(); os._exit(0)
E
for s in 0 1 2; do timeout 100 venv/bin/python r08b.py $s 1500 2 & done; wait
```

<details><summary>Result</summary>

```text
  leg 0: 168 ways, first after 62 at [123, 62, -2, -3, 2, 9] 15s
  leg 0: 97 ways, first after 62 at [123, 62, -1, -3, 2, 9] 15s
  leg 0: nothing [108, 72, -2, -4, 1, 10] 15s
  leg 1: 60 ways, first after 108 at [47, 160, 1, 0, 0, 0] 9s
0.8 there and back: 108 frames; leaves at 1022 [47, 160, 1, 1, 12, 17] shortest 108
  leg 1: 60 ways, first after 108 at [49, 160, 1, 0, 0, 0] 11s
0.8 there and back: 108 frames; leaves at 1022 [49, 160, 1, 1, 3, 24] shortest 108
Shell cwd was reset to /w/project
```

</details>

**19:24 Runs Bash**

```sh
cd /tmp/s; grep -n "def run" -A12 sbeam.py | cut -c1-260
```

<details><summary>Result</summary>

```text
51:    def run(self, full, acts, score, goal, maxsteps=300, k=1, width=None, prune=None, bucket=None, starts=None, collect=0, linger=5, verbose=0, check=None, seen_every=6, tmax=None):
52-        """starts: list of (compact state, inputs) or None (= the full state). Returns [(inputs, features)] of goals, best first, or []"""
53-        width = width or self.width; self.base(full); starts = starts or [(csave(), ())]
54-        for i, (b, _) in enumerate(starts): ctypes.memmove(self.P + i * STRIDE, b, CS)
55-        hist = [tuple(h) for _, h in starts]; n = len(starts); na = len(acts); back = []; found = []; left = None; seen = set(); t0 = time.time(); ks = set(); self.last = None
56-        def path(c):
57-            p = [(c // na, c % na)]; q = c // na
58-            for bp, ba in reversed(back): p.append((int(bp[q]), int(ba[q]))); q = int(bp[q])
59-            return hist[p[-1][0]] + tuple(acts[a] for _, a in reversed(p) for _ in range(k))
60-        for step in range(maxsteps):
61-            if tmax and time.time() - t0 > tmax: break
62-            if (seen_every and step % seen_every == 0) or step == 0: F.c_seen_clear()
63-            f = self.expand(n, acts, k); self.t = (step + 1) * k + len(hist[0])
Shell cwd was reset to /w/project
```

</details>

**19:24 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/sbeam.py').read()
s=s.replace("seen_every=6, tmax=None):","seen_every=6, tmax=None, inject=None):",1)
s=s.replace("ks = set(); self.last = None\n","ks = set(); self.last = None; ri = 0 if inject is not None else None\n",1)
s=s.replace("            if prune is not None: s[prune(f)] = -1e18\n","            if prune is not None: s[prune(f)] = -1e18\n            if ri is not None and step < len(inject):\n                ci = ri * na + acts.index(inject[step])\n                if g[ci] or f[ci, 27]: ri = None\n                else: s[ci] = 1e17\n            else: ri = None\n",1)
s=s.replace("            if not keep:\n","            if ri is not None: ri = 0 if keep and keep[0] == ci else None\n            if not keep:\n",1)
open('/tmp/s/sbeam.py','w').write(s)
s=open('/tmp/s/rb.py').read()
s=s.replace("rng=np.random.default_rng(sd)","A+=[a for a in dict.fromkeys(ref) if a not in A]; same=rm==mv and rc==fr; bm=Beam(W,len(A),procs)\nrng=np.random.default_rng(sd)").replace("; bm=Beam(W,12,procs)\n","\n",1).replace("linger=8,check=chk)","linger=8,check=chk,inject=ref if same else None)")
open('/tmp/s/rb.py','w').write(s)
s=open('/tmp/s/legs.py').read()
s=s.replace("linger=l.get('linger',max(1,6//kk)))","linger=l.get('linger',max(1,6//kk)),inject=l.get('inject'))").replace("[mask(q) for q in l.get('acts',acts)]","[mask(q) for q in l.get('acts',acts)]+l.get('more',[])")
open('/tmp/s/legs.py','w').write(s)
s=open('/tmp/s/r08b.py').read()
s=s.replace("bm=Beam(W,10,pr); ref=load(TH)[914:968]","ref=load(TH)[914:968]; more=[a for a in dict.fromkeys(ref) if a not in [mask(q) for q in ('R','L','.','RB','LB','B','U','LR','D')]]; bm=Beam(W,10+len(more),pr)").replace("L=[dict(","L=[dict(inject=ref,more=more,",1)
open('/tmp/s/r08b.py','w').write(s)
E
for s in 0 1 2; do timeout 100 venv/bin/python r08b.py $s 1500 2 & done; wait; timeout 60 venv/bin/python rb.py /w/lab/new/any.bk2 914 01 0 1000 4 l1 /w/lab/new/any.bk2:914:993
```

<details><summary>Result</summary>

```text
  leg 0: 142 ways, first after 52 at [123, 60, -1, -3, 2, 10] 11s
  leg 0: 400 ways, first after 52 at [123, 60, -1, -3, 2, 10] 12s
  leg 0: 237 ways, first after 52 at [123, 60, -1, -3, 2, 10] 13s
  leg 1: 60 ways, first after 108 at [42, 160, -1, 0, 0, 0] 13s
0.8 there and back: 108 frames; leaves at 1022 [42, 160, -1, 5, 7, 17] shortest 106
  leg 1: 60 ways, first after 108 at [38, 160, -1, 0, 0, 0] 12s
0.8 there and back: 108 frames; leaves at 1022 [38, 160, -1, 2, 13, 15] shortest 108
  leg 1: 60 ways, first after 108 at [43, 160, 1, 0, 0, 0] 13s
0.8 there and back: 108 frames; leaves at 1022 [43, 160, 1, 1, 14, 13] shortest 108
l1 08>01 seed 0 w1000: best value 83.0 (79 frames, counters 8,16,14 v -1), shortest 79; reference 79  10s
Shell cwd was reset to /w/project
```

</details>

**19:25 Runs Bash**

```sh
cd /tmp/s; cat > route.py <<'E'
"""route.py <out.pkl> room:file ... : builds a run from scratch as a list 'room=file' (file 'T<i>' = their i-th room, 'R<i>' = i-th room of run7); plays it"""
from plan import *
from mk import write
jinit(); h,TP=theirs(); a=sys.argv; P=[]
for z in a[2:]:
    k,f=z.split('=')
    if f[0]=='T' and f[1:].isdigit(): P.append(TP[int(f[1:])])
    else:
        base,_,rk=f.partition('@'); d=pickle.load(open('out/'+base+'.pkl','rb'))
        if isinstance(d,tuple): p=d[1][int(rk)]; P.append(p)
        else: d=sorted(d,key=lambda q:q[0]) if not rk else d; P.append(dict(room=k,inp=tuple(d[int(rk or 0)][1])+(0,0),src=base,pre=(),control=None,leave=None))
    assert P[-1]['room']==k,(P[-1]['room'],k)
r=play(h,P); report(r); pickle.dump((h,P,r),open('out/'+a[1]+'.pkl','wb')); write('mv/'+a[1]+'.txt',r['inputs']); print('hearts',wram()[0xc3],'cap',wram()[0x84]); sys.stdout.flush(); os._exit(0)
E
venv/bin/python - <<'E'
import pickle
for s in (0,1,2):
    d=pickle.load(open(f'/tmp/s/out/r08b_{s}.pkl','rb')); print(s,sorted((z[0],z[2][[0,32,33,34]].tolist()) for z in d)[:5])
E
timeout 100 venv/bin/python route.py a1 0.0=T0 0.8=r08b_1 0.0=T4 6.6=T5 4.0=T6
```

<details><summary>Result</summary>

```text
0 [(106, [43, 8, 16, 6]), (106, [43, 8, 16, 7]), (106, [44, 8, 16, 6]), (106, [44, 8, 16, 6]), (106, [44, 8, 16, 7])]
1 [(108, [32, 8, 7, 13]), (108, [32, 8, 8, 13]), (108, [34, 4, 15, 15]), (108, [34, 8, 7, 13]), (108, [34, 8, 7, 20])]
2 [(108, [37, 3, 13, 15]), (108, [37, 6, 15, 14]), (108, [38, 2, 13, 15]), (108, [38, 2, 14, 15]), (108, [38, 3, 13, 15])]
did not leave 0.0: x 120+52 y 96 at 1200
0.0 Hall of Stairs    enter    596 control    757 leave 830
0.8 Living room       enter    830 control    918 leave 1026
0.0 Hall of Stairs    enter   1026 control   1111 leave None
NOT OK last button 1197 ending None
hearts 2 cap 3
Shell cwd was reset to /w/project
```

</details>

**19:25 Runs Bash**

```sh
cd /tmp/s; cat > step.py <<'E'
"""step.py <in run> <out run> <target hex> <their room index|-> <W> <slack> <seeds> <next room or -> : searches the last room of <in run> (guided by theirs), appends the best, enters the next room"""
import subprocess,sys,pickle,os,time
a=sys.argv; inn,out,tgt,ti,W,sl,seeds,nx=a[1:9]; py='/tmp/s/venv/bin/python'; os.chdir('/tmp/s')
code='''
import sys; sys.argv=['x']
from plan import *
h,TP=theirs(); print([(p['control'],p['leave'] or 10383) for p in TP]); sys.stdout.flush(); os._exit(0)'''
tp=eval(subprocess.run([py,'-c',code],capture_output=True,text=True).stdout.strip().splitlines()[-1])
h,P,r=pickle.load(open(f'out/{inn}.pkl','rb')); c=r['rows'][-1][2]; A='/w/lab/new/any.bk2'; t=time.time()
ref=f'{A}:{tp[int(ti)][0]}:{tp[int(ti)][1]}' if ti.isdigit() else ti
ps=[(s,subprocess.Popen(['timeout','115',py,'rb.py',f'mv/{inn}.txt',str(c),tgt,s,W,'2' if len(seeds.split(','))>2 else '4',out,ref,sl],stdout=subprocess.PIPE,text=True)) for s in seeds.split(',')]
for s,p in ps: print(p.communicate()[0].strip())
best=None
for s,_ in ps:
    f=f'out/rb_{out}_{s}.pkl'
    if os.path.exists(f) and os.path.getmtime(f)>t:
        z=pickle.load(open(f,'rb'))[0]; g=z[2]; u=sum(g[31+k]*(1-k/g[11]) for k in (1,2,3) if abs(g[2])<=k<g[11]); v=len(z[1])+u
        if best is None or v<best[0]: best=(v,s,z)
if best is None: sys.exit('nothing')
print('best',best[0],'seed',best[1],flush=True); pickle.dump(best,open(f'out/{out}.best','wb'))
code='''
import sys
from plan import *
from mk import write
jinit(); inn,out,nx=sys.argv[1:4]; h,TP=theirs(); h,P,r=pickle.load(open(f'out/{inn}.pkl','rb')); b=pickle.load(open(f'out/{out}.best','rb'))
P[-1]=dict(P[-1],inp=tuple(b[2][1])+(0,0),src=out)
if nx!='-':
    t=next((p for p in TP if p['room']==nx),None); P.append(dict(room=nx,inp=(0,),src='-',pre=t['pre'] if t else (),control=None,leave=None))
r=play(h,P); r['ok'] or None; k=r['rows']; print('last rooms',k[-2:],'cap',wram()[0x84],'hearts',wram()[0xc3]); pickle.dump((h,P,r),open(f'out/{out}.pkl','wb')); write(f'mv/{out}.txt',r['inputs']); sys.stdout.flush(); os._exit(0)'''
print(subprocess.run([py,'-c',code,inn,out,nx],capture_output=True,text=True).stdout.strip()[-400:])
E
sed -i "s/P.append(dict(room=k,inp=tuple(d\[int(rk or 0)\]\[1\])+(0,0),src=base,pre=(),/t=next((p for p in TP if p['room']==k),None); P.append(dict(room=k,inp=tuple(d[int(rk or 0)][1])+(0,0),src=base,pre=t['pre'] if t else (),/" route.py
python3 - <<'E'
# plan.play: do not simulate 3000 frames of ending when the run is only a part
s=open('/tmp/s/plan.py').read()
s=s.replace("    if ok:\n        for j in range(3000):","    if ok and P[-1]['room']=='e.2' and len(P[-1]['inp'])>20:\n        for j in range(3000):").replace("last=max(j for j,a in enumerate(seq) if a)+1","last=max(j for j,a in enumerate(seq) if a)+1 if P[-1]['room']=='e.2' else len(seq)").replace("ok=end is not None\n    return","ok=end is not None\n    else: ok=ok\n    return")
open('/tmp/s/plan.py','w').write(s)
E
venv/bin/python - <<'E'
import pickle
d=pickle.load(open('/tmp/s/out/r08b_0.pkl','rb')); pickle.dump(sorted(d,key=lambda z:z[0]),open('/tmp/s/out/r08x.pkl','wb'))
E
cat > first.py <<'E'
from plan import *
from mk import write
jinit(); h,TP=theirs(); d=pickle.load(open('out/r08x.pkl','rb')); P=[TP[0],dict(TP[1],inp=tuple(d[0][1])+(0,0),src='r08x'),dict(TP[4],inp=(0,),src='-')]
r=play(h,P); print(r['rows']); pickle.dump((h,P,r),open('out/a1.pkl','wb')); write('mv/a1.txt',r['inputs']); sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python first.py
```

<details><summary>Result</summary>

```text
[('0.0', 596, 757, 830), ('0.8', 830, 914, 1020), ('0.0', 1020, 1105, None)]
Shell cwd was reset to /w/project
```

</details>

**19:25 Opus**

The new route is in the hall at frame 1,105, where theirs is at 1,328. I'm chaining the next rooms at the lower speed cap.

**19:25 Runs Bash**

```sh
cd /tmp/s; timeout 119 venv/bin/python step.py a1 a2 66 4 900 14 0,1,2,3 6.6; timeout 119 venv/bin/python step.py a2 a3 40 5 900 24 0,1,2,3 4.0
```

<details><summary>Result (failed)</summary>

```text
Exit code 1
a2 00>66 seed 0 w900: best value 94.0 (86 frames, counters 8,8,18 v 1), shortest 85; reference 86  23s
a2 00>66 seed 1 w900: best value 97.7 (87 frames, counters 8,16,17 v 1), shortest 87; reference 86  24s
a2 00>66 seed 2 w900: best value 99.7 (89 frames, counters 8,16,20 v 1), shortest 89; reference 86  24s
a2 00>66 seed 3 w900: best value 98.7 (88 frames, counters 8,16,20 v 1), shortest 88; reference 86  26s
best 94.0 seed 0
last rooms [('0.0', 1020, 1105, 1191), ('6.6', 1191, 1375, None)] cap 3 hearts 2
a3 66>40 seed 0 w900: nothing within 131, last [298, 144, 2, 0, 3, 0] 29s
a3 66>40 seed 1 w900: nothing within 131, last [298, 144, 2, 0, 3, 0] 29s
a3 66>40 seed 2 w900: nothing within 131, last [298, 144, 2, 0, 3, 0] 28s
a3 66>40 seed 3 w900: nothing within 131, last [296, 144, 2, 0, 0, 0] 30s
nothing
```

</details>

**19:27 Runs Bash**

```sh
cd /tmp/s; cat > clip2.py <<'E'
"""clip2.py <movie> <control> <gx> <tx> <ty> <target hex> <W> <procs> <seed> <max0> <max1> <tag>: into a wall near gx, then on to the door at (tx,ty)"""
from legs import *; from ref import *
mv,fr,gx,tx,ty,tgt,W,pr,sd,m0,m1,tag=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6],16),int(sys.argv[7]),int(sys.argv[8]),int(sys.argv[9]),int(sys.argv[10]),int(sys.argv[11]),sys.argv[12]
s=snap(mv,[fr])[fr]; F.f_load(s); cap=int(fram[0x84]); bm=Beam(W,12,pr)
fb=lambda f:((f[:,1].astype(np.int64)+64)>>1)*4096*8+((f[:,0]>>3)*8+(f[:,7]!=0)*4+np.clip(np.abs(f[:,2]),0,3)); fb.cap=[4,2,8][sd%3]
def near(f):
    n=f[:,0]>gx-16; v=np.abs(f[:,2]); return np.where(n,(v<3)*6-(f[:,7]!=0)*2.0+np.abs(f[:,0]-gx)*0.1,(gx-f[:,0])/cap+lost2(f))
L=[dict(score=near,goal=lambda f:(f[:,28]==2)&(f[:,0]>gx-24),max=m0,keep=500,carry=300,linger=[10,16,6][sd%3],noise=[3.0,4.0,1.5][sd%3],bucket=fb,acts=('R','RB','.','L','LR','B','LB'),prune=lambda f:(f[:,11]<cap)|(f[:,0]<-5)),
   dict(score=lambda f:np.maximum(np.maximum(0,np.abs(f[:,0]-tx)-6)/cap,np.abs(f[:,1]-ty)/4)+lost2(f)*0.5,to=tgt,max=m1,keep=60,linger=5,prune=lambda f:f[:,11]<cap,acts=('R','L','.','LR','RB','LB','B','D','U','UR','UL'),value=lambda f:float(lost2(f[None])[0]))]
r=legs(bm,s,L,sd,W)
if r: q,f=r[0]; print(tag,'seed',sd,len(q),'frames, leaves at',fr+len(q),f[[0,1,2,32,33,34]].tolist(),'shortest',min(len(z[0]) for z in r),flush=True); save(f'rb_{tag}_{sd}',r)
bm.close(); sys.stdout.flush(); os._exit(0)
E
for s in 0 1 2; do timeout 110 venv/bin/python clip2.py mv/a2.txt 1375 300 360 144 40 1200 2 $s 100 70 a3 & done; wait
```

<details><summary>Result</summary>

```text
  leg 0: 56 ways, first after 84 at [304, 115, 0, 3, 2, 245] 16s
  leg 0: 2 ways, first after 95 at [304, 97, 0, 1, 2, 250] 17s
  leg 0: 20 ways, first after 87 at [304, 99, -1, 2, 2, 249] 17s
  leg 1: nothing [316, 95, 0, 4, 2, 236] 17s
  leg 1: nothing [317, 95, 0, 4, 2, 236] 18s
  leg 1: nothing [316, 95, 0, 4, 2, 236] 18s
Shell cwd was reset to /w/project
```

</details>

**19:27 Runs Bash**

```sh
cd /tmp/s; venv/bin/python tr.py any 1656 1706 2 | tr '|' '\n' | cut -c1-90; timeout 20 venv/bin/python g3.py 1660 0 14 14 29
```

<details><summary>Result</summary>

```text
1656 R x250(15.6) y109(6.8) sy109 v4,0 st2 sk38 f2:0 col16 row6 rm6.6 c8,16,24 
 1658 R x258(16.1) y109(6.8) sy109 v4,0 st2 sk38 f2:0 col17 row6 rm6.6 c8,16,24 
 1660 R x266(16.6) y109(6.8) sy109 v4,0 st2 sk38 f2:0 col17 row6 rm6.6 c8,16,24 
 1662 R x274(17.1) y111(6.9) sy111 v4,1 st2 sk38 f2:0 col18 row7 rm6.6 c8,16,24 
 1664 R x282(17.6) y115(7.2) sy115 v4,2 st2 sk38 f2:0 col18 row7 rm6.6 c8,16,24 
 1666 R x290(18.1) y119(7.4) sy119 v4,2 st2 sk38 f2:0 col19 row7 rm6.6 c8,16,24 
 1668 . x298(18.6) y125(7.8) sy125 v4,3 st2 sk35 f2:0 col19 row7 rm6.6 c8,16,24 
 1670 . x302(18.9) y128(8.0) sy128 v0,0 st0 sk0 f2:0 col20 row10 rm6.6 c8,16,24 
 1672 . x303(18.9) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col20 row8 rm6.6 c8,16,24 
 1674 R x305(19.1) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col20 row8 rm6.6 c8,16,24 
 1676 R x307(19.2) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col20 row8 rm6.6 c8,16,24 
 1678 R x309(19.3) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col20 row8 rm6.6 c8,16,24 
 1680 R x311(19.4) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col20 row8 rm6.6 c8,16,24 
 1682 R x313(19.6) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col20 row8 rm6.6 c8,16,24 
 1684 R x315(19.7) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col20 row8 rm6.6 c8,16,24 
 1686 D x320(20.0) y112(7.0) sy112 v0,0 st2 sk0 f2:0 col20 row9 rm6.6 c8,16,24 
 1688 R x329(20.6) y112(7.0) sy112 v1,0 st2 sk14 f2:0 col22 row7 rm6.6 c8,16,24 
 1690 R x331(20.7) y113(7.1) sy113 v1,1 st2 sk14 f2:0 col22 row7 rm6.6 c6,16,24 
 1692 R x333(20.8) y116(7.2) sy116 v1,2 st2 sk14 f2:0 col22 row7 rm6.6 c4,16,24 
 1694 R x335(20.9) y120(7.5) sy120 v1,2 st2 sk14 f2:0 col22 row7 rm6.6 c2,16,24 
 1696 R x338(21.1) y125(7.8) sy125 v2,3 st2 sk22 f2:0 col22 row7 rm6.6 c8,16,24 
 1698 R x342(21.4) y131(8.2) sy131 v2,3 st2 sk22 f2:0 col22 row8 rm6.6 c8,14,24 
 1700 R x346(21.6) y137(8.6) sy137 v2,3 st2 sk22 f2:0 col23 row8 rm6.6 c8,12,24 
 1702 R x350(21.9) y144(9.0) sy144 v2,0 st0 sk22 f2:0 col23 row9 rm6.6 c8,10,24 
 1704 R x354(22.1) y144(9.0) sy144 v2,0 st0 sk22 f2:0 col23 row9 rm6.6 c8,8,24 
 
room 6.6 w 29 exits ['00', '00', '00', '00', '40', '00', '00', '00']
   0 ###############
   1 ###############
   2 ......#########
   3 ......#########
   4 ......#########
   5 ......#########
   6 ......#########
   7 ......#.....###
   8 ......#.....###
   9 ......#.....###
  10 ......#..4..###
  11 ###############
  12 ###############
… 2 more lines
```

</details>

**19:28 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/clip2.py').read()
i=s.index("r=legs(bm,s,L,sd,W)")
s=s[:i]+'''from explore import *
r=legs(bm,s,L[:1],sd,W); bm.close(); out=[]
if r:
    n0=len(r[0][0]); X=Explorer(5000,12,pr); st=[]
    for q,f in r:
        if len(q)<=n0+6 and len(st)<250: F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q]; st.append((csave(),tuple(q)))
    o=X.run(s,[mask(a) for a in ('R','L','.','LR','RB','B','D','l','r','U','UR')],maxf=m1,k=1,tmax=70,seed=sd,starts=st,target=(tgt,1),goals=12,prune=lambda f:f[:,11]<cap,quiet=True,prefer=lambda g:np.maximum(0,np.abs(g[:,0]-tx)-6)*0.12+np.abs(g[:,1]-ty)*0.02)
    print({z[1]:len(z[2]) for z in reversed(o)},f'{X.T} frames'); out=[(len(z[2]),z[2],z[3]) for z in o if z[1][0]==tgt]; out.sort(key=lambda z:z[0]+float(lost2(z[2][None])[0])); X.bm.close()
if out: n,q,f=out[0]; print(tag,'seed',sd,n,'frames, leaves at',fr+n,f[[0,1,2,32,33,34]].tolist(),'shortest',min(z[0] for z in out),flush=True); pickle.dump(out,open(f'out/rb_{tag}_{sd}.pkl','wb'))
sys.stdout.flush(); os._exit(0)
'''
open('/tmp/s/clip3.py','w').write(s)
E
for s in 0 1 2; do timeout 115 venv/bin/python clip3.py mv/a2.txt 1375 300 360 144 40 1200 2 $s 100 60 a3 & done; wait
```

<details><summary>Result</summary>

```text
  leg 0: 56 ways, first after 84 at [304, 115, 0, 3, 2, 245] 16s
  leg 0: 20 ways, first after 87 at [304, 99, -1, 2, 2, 249] 17s
  leg 0: 2 ways, first after 95 at [304, 97, 0, 1, 2, 250] 17s
{} 60 frames
{} 60 frames
{} 60 frames
Shell cwd was reset to /w/project
```

</details>

**19:29 Runs Bash**

```sh
cd /tmp/s; sed -e "s/goal=lambda f:(f\[:,28\]==2)&(f\[:,0\]>gx-24)/goal=lambda f:(f[:,4]==0)\&(f[:,0]>gx-6)\&(f[:,1]<=ty-16)\&(f[:,1]%16==0)/" clip3.py > clip4.py; for s in 0 1 2; do timeout 115 venv/bin/python clip4.py mv/a2.txt 1375 300 360 144 40 1200 2 $s 100 60 a3 & done; wait
```

<details><summary>Result</summary>

```text
  leg 0: 125 ways, first after 84 at [299, 128, -1, 0, 0, 0] 16s
  leg 0: 60 ways, first after 93 at [297, 128, 0, 0, 0, 0] 17s
  leg 0: 420 ways, first after 87 at [299, 96, -1, 0, 0, 0] 17s
{} 60 frames
{} 60 frames
{} 60 frames
Shell cwd was reset to /w/project
```

</details>

**19:30 Runs Bash**

```sh
cd /tmp/s; venv/bin/python tr.py any 1666 1690 1 | tr '|' '\n' | cut -c1-70
```

<details><summary>Result</summary>

```text
1666 R x290(18.1) y119(7.4) sy119 v4,2 st2 sk38 f2:0 col19 row7 rm6.6 
 1667 L x294(18.4) y122(7.6) sy122 v4,3 st2 sk36 f2:0 col19 row7 rm6.6
 1668 . x298(18.6) y125(7.8) sy125 v4,3 st2 sk35 f2:0 col19 row7 rm6.6
 1669 . x302(18.9) y128(8.0) sy128 v0,3 st2 sk0 f2:0 col20 row10 rm6.6
 1670 . x302(18.9) y128(8.0) sy128 v0,0 st0 sk0 f2:0 col20 row10 rm6.6
 1671 D x302(18.9) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col19 row9 rm6.6 
 1672 . x303(18.9) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col20 row8 rm6.6 
 1673 R x304(19.0) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col20 row8 rm6.6 
 1674 R x305(19.1) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col20 row8 rm6.6 
 1675 R x306(19.1) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col20 row8 rm6.6 
 1676 R x307(19.2) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col20 row8 rm6.6 
 1677 R x308(19.2) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col20 row8 rm6.6 
 1678 R x309(19.3) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col20 row8 rm6.6 
 1679 R x310(19.4) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col20 row8 rm6.6 
 1680 R x311(19.4) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col20 row8 rm6.6 
 1681 R x312(19.5) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col20 row8 rm6.6 
 1682 R x313(19.6) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col20 row8 rm6.6 
 1683 R x314(19.6) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col20 row8 rm6.6 
 1684 R x315(19.7) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col20 row8 rm6.6 
 1685 R x316(19.8) y128(8.0) sy128 v0,0 st3 sk0 f2:0 col20 row8 rm6.6 
 1686 D x320(20.0) y112(7.0) sy112 v0,0 st2 sk0 f2:0 col20 row9 rm6.6 
 1687 . x324(20.2) y112(7.0) sy112 v0,0 st2 sk0 f2:0 col20 row9 rm6.6 
 1688 R x329(20.6) y112(7.0) sy112 v1,0 st2 sk14 f2:0 col22 row7 rm6.6
 1689 R x330(20.6) y112(7.0) sy112 v1,0 st2 sk14 f2:0 col22 row7 rm6.6
Shell cwd was reset to /w/project
```

</details>

**19:30 Opus**

At speed cap 3 he lands in the wall three pixels further left. I'm testing by hand whether the same crouch-slide still gets him through the gate.

**19:30 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/clip4.py').read()
i=s.index("    n0=len(r[0][0]);"); s=s[:i]+'''    for q,f in r[:1]+r[40:42]:
        for seq in (['D']+['.']+['R']*24,['D']+['R']*24,['D']+['r']*24,['D','.']+['r']*24):
            F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q]; print('T',len(q),f[[0,1,2]].tolist(),'keys',name(q[-1]),end=': ')
            for a in seq: F.f_frame(mask(a)); g=feat(); print(f'{a}{g[0]},{g[1]},{g[2]},{g[4]}',end=' ')
            print()
sys.stdout.flush(); os._exit(0)
'''
open('/tmp/s/t1.py','w').write(s)
E
timeout 60 venv/bin/python t1.py mv/a2.txt 1375 300 360 144 40 1200 4 0 100 60 a3 | cut -c1-330
```

<details><summary>Result</summary>

```text
  leg 0: 420 ways, first after 87 at [299, 96, -1, 0, 0, 0] 11s
T 87 [299, 96, -1] keys LB: D298,96,-1,2 .297,96,-1,2 R297,96,0,2 R297,96,0,2 R297,97,0,2 R297,98,0,2 R297,100,0,2 R297,102,0,2 R297,104,0,2 R297,106,0,2 R297,109,0,2 R297,112,0,2 R297,115,0,2 R297,118,0,2 R297,121,0,2 R297,125,0,2 R297,129,0,2 R297,133,0,2 R297,137,0,2 R297,141,0,2 R297,144,0,0 R297,144,0,0 R297,144,0,0 R297,14
T 87 [299, 96, -1] keys LB: D298,96,-1,2 R297,96,-1,2 R296,96,-1,2 R295,96,-1,2 R295,97,0,2 R295,98,0,2 R295,100,0,2 R295,102,0,2 R295,104,0,2 R295,106,0,2 R295,109,0,2 R295,112,0,2 R295,115,0,2 R295,118,0,2 R295,121,0,2 R295,125,0,2 R295,129,0,2 R295,133,0,2 R295,137,0,2 R295,141,0,2 R295,144,0,0 R295,144,0,0 R295,144,0,0 R295,
T 87 [299, 96, -1] keys LB: D298,96,-1,2 r297,96,-1,2 r296,96,-1,2 r296,96,0,2 r295,97,-1,2 r295,98,0,2 r294,100,-1,2 r294,102,0,2 r294,104,0,2 r293,106,-1,2 r293,109,0,2 r293,112,0,2 r293,115,0,2 r294,118,1,2 r294,121,0,2 r294,125,0,2 r294,129,0,2 r294,133,0,2 r294,137,0,2 r294,141,0,2 r294,144,0,0 r294,144,0,0 r294,144,0,0 r29
T 87 [299, 96, -1] keys LB: D298,96,-1,2 .297,96,-1,2 r296,96,-1,2 r296,96,0,2 r295,97,-1,2 r295,98,0,2 r294,100,-1,2 r294,102,0,2 r294,104,0,2 r293,106,-1,2 r293,109,0,2 r293,112,0,2 r293,115,0,2 r294,118,1,2 r294,121,0,2 r294,125,0,2 r294,129,0,2 r294,133,0,2 r294,137,0,2 r294,141,0,2 r294,144,0,0 r294,144,0,0 r294,144,0,0 r29
T 89 [306, 64, -1] keys LR: D305,48,-1,3 .303,48,-1,3 R301,48,-1,3 R299,48,-1,3 R298,48,0,3 R296,48,-1,3 R295,48,0,3 R295,48,0,0 R295,48,0,2 R295,48,0,2 R295,48,0,2 R295,48,0,2 R295,49,0,2 R295,50,0,2 R295,52,0,2 R295,54,0,2 R295,56,0,2 R295,58,0,2 R295,61,0,2 R295,64,0,2 R295,67,0,2 R295,70,0,2 R295,73,0,2 R295,77,0,2 R295,81,0
T 89 [306, 64, -1] keys LR: D305,48,-1,3 R303,48,-1,3 R301,48,-1,3 R299,48,-1,3 R298,48,0,3 R296,48,-1,3 R295,48,0,3 R295,48,0,0 R295,48,0,2 R295,48,0,2 R295,48,0,2 R295,48,0,2 R295,49,0,2 R295,50,0,2 R295,52,0,2 R295,54,0,2 R295,56,0,2 R295,58,0,2 R295,61,0,2 R295,64,0,2 R295,67,0,2 R295,70,0,2 R295,73,0,2 R295,77,0,2 R295,81,0
T 89 [306, 64, -1] keys LR: D305,48,-1,3 r303,48,-1,3 r301,48,-1,3 r299,48,-1,3 r298,48,0,3 r296,48,-1,3 r295,48,0,3 r295,48,0,0 r295,48,0,2 r294,48,-1,2 r294,48,0,2 r294,48,0,2 r294,49,0,2 r295,50,1,2 r295,52,0,2 r295,54,0,2 r295,56,0,2 r295,58,0,2 r295,61,0,2 r295,64,0,2 r295,67,0,2 r295,70,0,2 r295,73,0,2 r295,77,0,2 r295,81,
T 89 [306, 64, -1] keys LR: D305,48,-1,3 .303,48,-1,3 r301,48,-1,3 r299,48,-1,3 r298,48,0,3 r296,48,-1,3 r295,48,0,3 r295,48,0,0 r295,48,0,2 r294,48,-1,2 r294,48,0,2 r294,48,0,2 r294,49,0,2 r295,50,1,2 r295,52,0,2 r295,54,0,2 r295,56,0,2 r295,58,0,2 r295,61,0,2 r295,64,0,2 r295,67,0,2 r295,70,0,2 r295,73,0,2 r295,77,0,2 r295,81,
T 89 [306, 64, -1] keys LR: D305,48,-1,3 .303,48,-1,3 R301,48,-1,3 R299,48,-1,3 R298,48,0,3 R296,48,-1,3 R295,48,0,3 R295,48,0,0 R295,48,0,2 R295,48,0,2 R295,48,0,2 R295,48,0,2 R295,49,0,2 R295,50,0,2 R295,52,0,2 R295,54,0,2 R295,56,0,2 R295,58,0,2 R295,61,0,2 R295,64,0,2 R295,67,0,2 R295,70,0,2 R295,73,0,2 R295,77,0,2 R295,81,0
T 89 [306, 64, -1] keys LR: D305,48,-1,3 R303,48,-1,3 R301,48,-1,3 R299,48,-1,3 R298,48,0,3 R296,48,-1,3 R295,48,0,3 R295,48,0,0 R295,48,0,2 R295,48,0,2 R295,48,0,2 R295,48,0,2 R295,49,0,2 R295,50,0,2 R295,52,0,2 R295,54,0,2 R295,56,0,2 R295,58,0,2 R295,61,0,2 R295,64,0,2 R295,67,0,2 R295,70,0,2 R295,73,0,2 R295,77,0,2 R295,81,0
T 89 [306, 64, -1] keys LR: D305,48,-1,3 r303,48,-1,3 r301,48,-1,3 r299,48,-1,3 r298,48,0,3 r296,48,-1,3 r295,48,0,3 r295,48,0
…
```

</details>

**19:31 Runs Bash**

```sh
cd /tmp/s; sed -e "s/(f\[:,1\]<=ty-16)&(f\[:,1\]%16==0)/(f[:,1]==ty-16)\&(f[:,0]>=299)/; s/for q,f in r\[:1\]+r\[40:42\]:/pick={}; [pick.setdefault((int(z[1][0]),int(z[1][2]),int(z[1][7])),z) for z in r]\n    print({k:len(z[0]) for k,z in pick.items()})\n    for q,f in pick.values():/" t1.py > t2.py; timeout 60 venv/bin/python t2.py mv/a2.txt 1375 300 360 144 40 1200 4 0 100 60 a3 | cut -c1-250
```

<details><summary>Result</summary>

```text
  leg 0: 14 ways, first after 93 at [299, 128, -1, 0, 0, 0] 10s
{(299, -1, 64): 93, (300, 0, 0): 93, (299, -1, 0): 93}
T 93 [299, 128, -1] keys LB: D298,128,-1,2 .297,128,-1,2 R297,128,0,2 R297,128,0,2 R297,129,0,2 R297,130,0,2 R297,132,0,2 R297,134,0,2 R297,136,0,2 R297,138,0,2 R297,141,0,2 R297,144,0,0 R297,144,0,0 R297,144,0,0 R297,144,0,0 R297,144,0,0 R297,144,0,
T 93 [299, 128, -1] keys LB: D298,128,-1,2 R297,128,-1,2 R296,128,-1,2 R295,128,-1,2 R295,129,0,2 R295,130,0,2 R295,132,0,2 R295,134,0,2 R295,136,0,2 R295,138,0,2 R295,141,0,2 R295,144,0,0 R295,144,0,0 R295,144,0,0 R295,144,0,0 R295,144,0,0 R295,144,
T 93 [299, 128, -1] keys LB: D298,128,-1,2 r297,128,-1,2 r296,128,-1,2 r296,128,0,2 r295,129,-1,2 r295,130,0,2 r294,132,-1,2 r294,134,0,2 r294,136,0,2 r293,138,-1,2 r293,141,0,2 r293,144,0,0 r293,144,0,0 r294,144,1,0 r294,144,0,0 r294,144,0,0 r294,14
T 93 [299, 128, -1] keys LB: D298,128,-1,2 .297,128,-1,2 r296,128,-1,2 r296,128,0,2 r295,129,-1,2 r295,130,0,2 r294,132,-1,2 r294,134,0,2 r294,136,0,2 r293,138,-1,2 r293,141,0,2 r293,144,0,0 r293,144,0,0 r294,144,1,0 r294,144,0,0 r294,144,0,0 r294,14
T 93 [300, 128, 0] keys B: D296,128,0,2 .296,128,0,2 R296,128,0,2 R296,128,0,2 R296,129,0,2 R296,130,0,2 R296,132,0,2 R296,134,0,2 R296,136,0,2 R296,138,0,2 R296,141,0,2 R296,144,0,0 R296,144,0,0 R296,144,0,0 R296,144,0,0 R296,144,0,0 R296,144,0,0 R2
T 93 [300, 128, 0] keys B: D296,128,0,2 R296,128,0,2 R296,128,0,2 R296,128,0,2 R296,129,0,2 R296,130,0,2 R296,132,0,2 R296,134,0,2 R296,136,0,2 R296,138,0,2 R296,141,0,2 R296,144,0,0 R296,144,0,0 R296,144,0,0 R296,144,0,0 R296,144,0,0 R296,144,0,0 R2
T 93 [300, 128, 0] keys B: D296,128,0,2 r296,128,0,2 r296,128,0,2 r296,128,0,2 r296,129,0,2 r296,130,0,2 r296,132,0,2 r296,134,0,2 r296,136,0,2 r296,138,0,2 r296,141,0,2 r296,144,0,0 r296,144,0,0 r296,144,0,0 r296,144,0,0 r296,144,0,0 r296,144,0,0 r2
T 93 [300, 128, 0] keys B: D296,128,0,2 .296,128,0,2 r296,128,0,2 r296,128,0,2 r296,129,0,2 r296,130,0,2 r296,132,0,2 r296,134,0,2 r296,136,0,2 r296,138,0,2 r296,141,0,2 r296,144,0,0 r296,144,0,0 r296,144,0,0 r296,144,0,0 r296,144,0,0 r296,144,0,0 r2
T 93 [299, 128, -1] keys R: D299,128,0,2 .295,128,0,2 R295,128,0,2 R295,128,0,2 R295,129,0,2 R295,130,0,2 R295,132,0,2 R295,134,0,2 R295,136,0,2 R295,138,0,2 R295,141,0,2 R295,144,0,0 R295,144,0,0 R295,144,0,0 R295,144,0,0 R295,144,0,0 R295,144,0,0 R
T 93 [299, 128, -1] keys R: D299,128,0,2 R295,128,0,2 R295,128,0,2 R295,128,0,2 R295,129,0,2 R295,130,0,2 R295,132,0,2 R295,134,0,2 R295,136,0,2 R295,138,0,2 R295,141,0,2 R295,144,0,0 R295,144,0,0 R295,144,0,0 R295,144,0,0 R295,144,0,0 R295,144,0,0 R
T 93 [299, 128, -1] keys R: D299,128,0,2 r295,128,0,2 r295,128,0,2 r295,128,0,2 r295,129,0,2 r295,130,0,2 r295,132,0,2 r295,134,0,2 r295,136,0,2 r295,138,0,2 r295,141,0,2 r295,144,0,0 r295,144,0,0 r295,144,0,0 r295,144,0,0 r295,144,0,0 r295,144,0,0 r
T 93 [299, 128, -1] keys R: D299,128,0,2 .295,128,0,2 r295,128,0,2 r295,128,0,2 r295,129,0,2 r295,130,0,2 r295,132,0,2 r295,134,0,2 r295,136,0,2 r295,138,0,2 r295,141,0,2 r295,144,0,0 r295,144,0,0 r295,144,0,0 r295,144,0,0 r295,144,0,0 r295,144,0,0 r
Shell cwd was reset to /w/project
```

</details>

**19:31 Runs Bash**

```sh
cd /tmp/s; sed -e "s/(f\[:,0\]>=299)/(f[:,0]>=301)/" t2.py > t3.py; for s in 3 4 5; do timeout 60 venv/bin/python t3.py mv/a2.txt 1375 303 360 144 40 1200 2 $s 100 60 a3 | cut -c1-250 & done; wait
```

<details><summary>Result</summary>

```text
  leg 0: 2 ways, first after 85 at [301, 128, 0, 0, 0, 0] 16s
{(301, 0, 64): 85, (301, 0, 0): 85}
T 85 [301, 128, 0] keys B: D301,128,0,3 .302,128,0,3 R303,128,0,3 R304,128,0,3 R305,128,0,3 R306,128,0,3 R307,128,0,3 R308,128,0,3 R309,128,0,3 R310,128,0,3 R311,128,0,3 R312,128,0,3 R313,128,0,3 R314,128,0,3 R315,128,0,3 R316,128,0,3 R317,128,0,3 R3
T 85 [301, 128, 0] keys B: D301,128,0,3 R302,128,0,3 R303,128,0,3 R304,128,0,3 R305,128,0,3 R306,128,0,3 R307,128,0,3 R308,128,0,3 R309,128,0,3 R310,128,0,3 R311,128,0,3 R312,128,0,3 R313,128,0,3 R314,128,0,3 R315,128,0,3 R316,128,0,3 R317,128,0,3 R3
T 85 [301, 128, 0] keys B: D301,128,0,3 r302,128,0,3 r301,128,0,3 r300,128,0,3 r299,128,0,3 r298,128,0,3 r297,128,0,3 r296,128,0,3 r295,128,0,3 r295,128,0,0 r295,128,0,2 r295,128,0,2 r295,128,0,2 r295,128,0,2 r295,129,0,2 r295,130,0,2 r295,132,0,2 r2
T 85 [301, 128, 0] keys B: D301,128,0,3 .302,128,0,3 r303,128,0,3 r302,128,0,3 r301,128,0,3 r300,128,0,3 r299,128,0,3 r298,128,0,3 r297,128,0,3 r296,128,0,3 r295,128,0,3 r295,128,0,0 r295,128,0,2 r295,128,0,2 r295,128,0,2 r295,128,0,2 r295,129,0,2 r2
T 85 [301, 128, 0] keys R: D297,128,0,2 .297,128,0,2 R297,128,0,2 R297,128,0,2 R297,129,0,2 R297,130,0,2 R297,132,0,2 R297,134,0,2 R297,136,0,2 R297,138,0,2 R297,141,0,2 R297,144,0,0 R297,144,0,0 R297,144,0,0 R297,144,0,0 R297,144,0,0 R297,144,0,0 R2
T 85 [301, 128, 0] keys R: D297,128,0,2 R297,128,0,2 R297,128,0,2 R297,128,0,2 R297,129,0,2 R297,130,0,2 R297,132,0,2 R297,134,0,2 R297,136,0,2 R297,138,0,2 R297,141,0,2 R297,144,0,0 R297,144,0,0 R297,144,0,0 R297,144,0,0 R297,144,0,0 R297,144,0,0 R2
T 85 [301, 128, 0] keys R: D297,128,0,2 r297,128,0,2 r297,128,0,2 r297,128,0,2 r297,129,0,2 r297,130,0,2 r297,132,0,2 r297,134,0,2 r297,136,0,2 r297,138,0,2 r297,141,0,2 r297,144,0,0 r297,144,0,0 r297,144,0,0 r297,144,0,0 r297,144,0,0 r297,144,0,0 r2
T 85 [301, 128, 0] keys R: D297,128,0,2 .297,128,0,2 r297,128,0,2 r297,128,0,2 r297,129,0,2 r297,130,0,2 r297,132,0,2 r297,134,0,2 r297,136,0,2 r297,138,0,2 r297,141,0,2 r297,144,0,0 r297,144,0,0 r297,144,0,0 r297,144,0,0 r297,144,0,0 r297,144,0,0 r2
  leg 0: nothing [296, 144, 3, 0, 0, 0] 16s
  leg 0: 4 ways, first after 87 at [301, 128, 0, 0, 0, 0] 16s
{(301, 0, 64): 87, (301, 0, 0): 87}
T 87 [301, 128, 0] keys .: D301,128,0,3 .302,128,0,3 R303,128,0,3 R304,128,0,3 R305,128,0,3 R306,128,0,3 R307,128,0,3 R308,128,0,3 R309,128,0,3 R310,128,0,3 R311,128,0,3 R312,128,0,3 R313,128,0,3 R314,128,0,3 R315,128,0,3 R316,128,0,3 R317,128,0,3 R3
T 87 [301, 128, 0] keys .: D301,128,0,3 R302,128,0,3 R303,128,0,3 R304,128,0,3 R305,128,0,3 R306,128,0,3 R307,128,0,3 R308,128,0,3 R309,128,0,3 R310,128,0,3 R311,128,0,3 R312,128,0,3 R313,128,0,3 R314,128,0,3 R315,128,0,3 R316,128,0,3 R317,128,0,3 R3
T 87 [301, 128, 0] keys .: D301,128,0,3 r302,128,0,3 r301,128,0,3 r300,128,0,3 r299,128,0,3 r298,128,0,3 r297,128,0,3 r296,128,0,3 r295,128,0,3 r295,128,0,0 r295,128,0,2 r295,128,0,2 r295,128,0,2 r295,128,0,2 r295,129,0,2 r295,130,0,2 r295,132,0,2 r2
T 87 [301, 128, 0] keys .: D301,128,0,3 .302,128,0,3 r303,128,0,3 r302,128,0,3 r301,128,0,3 r300,128,0,3 r299,128,0,3 r298,128,0,3 r297,128,0,3 r296,128,0,3 r295,128,0,3 r295,128,0,0 r295,128,0,2 r295,128,0,2 r295,128,0,2 r295,128,0,2 r295,129,0,2 r2
T 87 [301, 128, 0] keys RB: D297,128,0,2 .297,128,0,2 R297,128,0,2 R297,128,0,2 R297,129,0,2 R297,130,0,2 R297,132,0,2 R297,134,0,2 R297,136,0,2 R297,138,0,2 R297,141,0,2 R297,144,0,0 R297,144,0,0 R297,144,0,0 R297,144,0,0 R297,144,0,0 R297,144,0,0
…
```

</details>

**19:31 Runs Bash**

```sh
cd /tmp/s; sed -e "s/goal=lambda f:(f\[:,4\]==0)&(f\[:,0\]>gx-6)&(f\[:,1\]<=ty-16)&(f\[:,1\]%16==0)/goal=lambda f:(f[:,4]==0)\&(f[:,0]>=301)\&(f[:,1]==ty-16)/" clip4.py > clip5.py; grep -c "f\[:,0\]>=301" clip5.py; for s in 3 5 6; do timeout 115 venv/bin/python clip5.py mv/a2.txt 1375 303 360 144 40 1200 2 $s 100 60 a3 & done; wait
```

<details><summary>Result</summary>

```text
1
  leg 0: 4 ways, first after 87 at [301, 128, 0, 0, 0, 0] 16s
  leg 0: 2 ways, first after 85 at [301, 128, 0, 0, 0, 0] 16s
  leg 0: 2 ways, first after 90 at [301, 128, 0, 0, 0, 0] 17s
{} 60 frames
{} 60 frames
{} 60 frames
Shell cwd was reset to /w/project
```

</details>

**19:33 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/clip5.py').read()
i=s.index("    n0=len(r[0][0]);"); s=s[:i]+'''    TH=load('/w/lab/new/any.bk2')
    for q,f in r[:4]:
        F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q]; print('T',len(q),f[[0,1,2,7]].tolist(),'c',f[32:35].tolist(),end=': ')
        for a in TH[1670:1712]: F.f_frame(a); g=feat(); print(f'{name(a)}{g[0]},{g[1]},{g[2]},{g[4]}',end=' ')
        print(hex(int(g[8])<<4|int(g[9])))
sys.stdout.flush(); os._exit(0)
'''
open('/tmp/s/t4.py','w').write(s)
E
timeout 60 venv/bin/python t4.py mv/a2.txt 1375 303 360 144 40 1200 4 3 100 60 a3
```

<details><summary>Result</summary>

```text
  leg 0: 2 ways, first after 85 at [301, 128, 0, 0, 0, 0] 9s
T 85 [301, 128, 0, 64] c [8, 16, 11]: D301,128,0,3 .302,128,0,3 R303,128,0,3 R304,128,0,3 R305,128,0,3 R306,128,0,3 R307,128,0,3 R308,128,0,3 R309,128,0,3 R310,128,0,3 R311,128,0,3 R312,128,0,3 R313,128,0,3 R314,128,0,3 R315,128,0,3 D319,112,0,2 .323,96,0,2 R327,96,0,2 R327,96,0,2 R327,97,0,2 R327,98,0,2 R327,100,0,2 R327,102,0,2 R327,104,0,2 R327,106,0,2 R327,109,0,2 R328,112,1,2 R329,115,1,2 R33…
T 85 [301, 128, 0, 0] c [8, 16, 11]: D297,128,0,2 .297,128,0,2 R297,128,0,2 R297,128,0,2 R297,129,0,2 R297,130,0,2 R297,132,0,2 R297,134,0,2 R297,136,0,2 R297,138,0,2 R297,141,0,2 R297,144,0,0 R297,144,0,0 R297,144,0,0 R297,144,0,0 D297,144,0,3 .296,144,0,3 R295,144,0,3 R295,144,0,0 R295,144,0,0 R295,144,0,0 R295,144,0,0 R295,144,0,0 R295,144,0,0 R295,144,0,0 R295,144,0,0 R295,144,0,0 R295,144,0,0…
Shell cwd was reset to /w/project
```

</details>

**19:33 Runs Bash**

```sh
date; cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/clip5.py').read()
i=s.index("    n0=len(r[0][0]);"); s=s[:i]+'''    # through the gate by the known crouch slide, then a beam to the door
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
'''
s=s.replace("bm.close(); out=[]\nif r:","bm.close(); out=[]\nif r:",1); open('/tmp/s/gate.py','w').write(s)
E
for s in 3 5 9; do timeout 115 venv/bin/python gate.py mv/a2.txt 1375 303 360 144 40 1200 2 $s 100 60 a3 & done; wait
```

<details><summary>Result</summary>

```text
Sat Dec 26 12:33:29 MST 2026
  leg 0: 2 ways, first after 85 at [301, 128, 0, 0, 0, 0] 17s
  leg 0: 4 ways, first after 87 at [301, 128, 0, 0, 0, 0] 17s
  leg 0: nothing [303, -57, -1, -2, 2, 6] 18s
99 (121, [355, 144, 1, 0])
101 (123, [355, 144, 1, 0])
100 (121, [355, 144, 1, 0])
102 (123, [355, 144, 1, 0])
103 (123, [355, 144, 1, 0])
101 (121, [355, 144, 1, 0])
102 (121, [355, 144, 1, 0])
a3 seed 3 121 frames, leaves at 1496 [355, 144, 1, 8, 8, 11] shortest 121
104 (123, [355, 144, 1, 0])
a3 seed 5 123 frames, leaves at 1498 [355, 144, 1, 8, 8, 14] shortest 123
Shell cwd was reset to /w/project
```

</details>

**19:34 Opus**

The Music Room works at cap 3 in 121 frames against their 107, so I'm still 209 frames ahead of them there. Chain Room next.

**19:34 Runs Bash**

```sh
cd /tmp/s; cat > app.py <<'E'
"""app.py <in> <out> <results.pkl> <next room|-> : appends the best result for the last room of <in>, plays it in the judge, enters the next room"""
import sys
from plan import *
from mk import write
jinit(); inn,out,res,nx=sys.argv[1:5]; h,TP=theirs(); h,P,r=pickle.load(open(f'out/{inn}.pkl','rb')); d=pickle.load(open(f'out/{res}.pkl','rb')); b=d[int(sys.argv[5]) if len(sys.argv)>5 else 0]
P[-1]=dict(P[-1],inp=tuple(b[1])+(0,0),src=res)
if nx!='-':
    t=next((p for p in TP if p['room']==nx),None); P.append(dict(room=nx,inp=(0,),src='-',pre=t['pre'] if t else (),control=None,leave=None))
r=play(h,P); k=r['rows']; print(out,'last rooms',k[-2:],'cap',wram()[0x84],'hearts',wram()[0xc3]); pickle.dump((h,P,r),open(f'out/{out}.pkl','wb')); write(f'mv/{out}.txt',r['inputs']); sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python app.py a2 a3 rb_a3_3 4.0
```

<details><summary>Result</summary>

```text
a3 last rooms [('6.6', 1191, 1375, 1496), ('4.0', 1496, 1676, None)] cap 3 hearts 2
Shell cwd was reset to /w/project
```

</details>

**19:34 Runs Bash**

```sh
cd /tmp/s; venv/bin/python tr.py any 1994 2049 2 | tr '|' '\n' | cut -c1-85; cat > two.py <<'E'
"""two.py <movie> <control> <gx> <ylo> <yhi> <their control> <their clip frame> <their leave> <target> <W> <procs> <seed> <max0> <slack> <tag>: clip into the wall near gx, then along their path"""
from legs import *; from ref import *
a=sys.argv; mv=a[1]; fr,gx,ylo,yhi,tc,tk,tl=map(int,a[2:9]); tgt=int(a[9],16); W,pr,sd,m0,sl=map(int,a[10:15]); tag=a[15]; TH='/w/lab/new/any.bk2'; M=load(TH)
s=snap(mv,[fr])[fr]; F.f_load(s); cap=int(fram[0x84]); s0=snap(TH,[tc])[tc]; R0=Ref(s0,M[tc:tk+4]); R1=Ref(s0,M[tc:tl]); more=[x for x in dict.fromkeys(M[tk-6:tl]) if x not in [mask(q) for q in ('R','L','.','LR','RB','LB','B','D','l','r')]]; bm=Beam(W,10+len(more),pr)
fb=lambda f:((f[:,1].astype(np.int64)+64)>>1)*4096*8+((f[:,0]>>3)*8+(f[:,7]!=0)*4+np.clip(np.abs(f[:,2]),0,3)); fb.cap=[4,2,8][sd%3]
def near(f):
    n=f[:,0]>gx-16; v=np.abs(f[:,2]); a=np.where(n,(v<3)*6-(f[:,7]!=0)*2.0+np.abs(f[:,0]-gx)*0.1+np.maximum(0,ylo-20-f[:,1])*0.2,(gx-f[:,0])/cap+lost2(f)); return a+np.minimum(R0.left(f,bm.t,back=40,ahead=20),60)*[0.5,0.25,0.8][sd%3]
L=[dict(score=near,goal=lambda f:(f[:,28]==2)&(f[:,0]>gx-24)&(f[:,1]>=ylo)&(f[:,1]<=yhi),max=m0,keep=300,carry=300,linger=[8,14,5][sd%3],noise=[3.0,4.0,1.5][sd%3],bucket=fb,acts=('R','RB','.','L','LR','B','LB'),prune=lambda f:(f[:,11]<cap)|(f[:,0]<-5))]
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
E
for s in 0 1 2; do timeout 118 venv/bin/python two.py mv/a3.txt 1676 398 440 500 1885 2000 2048 41 1200 2 $s 135 14 a4 & done; wait
```

<details><summary>Result</summary>

```text
1994 . x386(24.1) y463(28.9) sy96 v4,0 st2 sk35 f2:0 col25 row29 rm4.0 c8,16,24 
 1996 . x393(24.6) y463(28.9) sy96 v4,0 st2 sk33 f2:0 col25 row29 rm4.0 c8,16,24 
 1998 . x401(25.1) y465(29.1) sy96 v0,1 st2 sk0 f2:0 col26 row31 rm4.0 c8,16,24 
 2000 . x409(25.6) y437(27.3) sy68 v0,2 st2 sk0 f2:0 col26 row29 rm4.0 c8,16,24 
 2002 . x409(25.6) y400(25.0) sy31 v0,0 st0 sk0 f2:0 col26 row27 rm4.0 c8,16,24 
 2004 R x405(25.3) y368(23.0) sy-1 v0,0 st2 sk0 f2:0 col26 row25 rm4.0 c8,16,24 
 2006 R x406(25.4) y368(23.0) sy-1 v1,0 st2 sk14 f2:0 col26 row23 rm4.0 c8,16,24 
 2008 R x408(25.5) y369(23.1) sy0 v1,1 st2 sk14 f2:0 col27 row23 rm4.0 c6,16,24 
 2010 R x410(25.6) y372(23.2) sy3 v1,2 st2 sk14 f2:0 col27 row23 rm4.0 c4,16,24 
 2012 R x412(25.8) y376(23.5) sy7 v1,2 st2 sk14 f2:0 col27 row23 rm4.0 c2,16,24 
 2014 R x415(25.9) y381(23.8) sy12 v2,3 st2 sk22 f2:0 col27 row23 rm4.0 c8,16,24 
 2016 R x419(26.2) y624(39.0) sy255 v2,0 st0 sk22 f2:0 col27 row39 rm4.0 c8,14,24 
 2018 R x423(26.4) y624(39.0) sy255 v2,0 st2 sk22 f2:0 col27 row39 rm4.0 c8,12,24 
 2020 R x427(26.7) y624(39.0) sy255 v2,0 st2 sk22 f2:0 col28 row39 rm4.0 c8,10,24 
 2022 R x431(26.9) y1138(71.1) sy767 v2,1 st2 sk22 f2:0 col28 row71 rm4.0 c8,8,24 
 2024 R x435(27.2) y1654(103.4) sy1279 v2,2 st2 sk22 f2:0 col28 row103 rm4.0 c8,6,24 
 2026 R x439(27.4) y2170(135.6) sy1791 v2,2 st2 sk22 f2:0 col28 row135 rm4.0 c8,5,24 
 2028 R x443(27.7) y2688(168.0) sy2303 v2,3 st2 sk22 f2:0 col29 row167 rm4.0 c8,4,24 
 2030 R x447(27.9) y3206(200.4) sy2815 v2,3 st2 sk22 f2:0 col29 row200 rm4.0 c8,3,24 
 2032 R x451(28.2) y3470(216.9) sy3076 v2,0 st0 sk22 f2:0 col29 row217 rm4.0 c8,2,24 
 2034 L x454(28.4) y3466(216.6) sy3072 v1,-2 st0 sk18 f2:0 col29 row216 rm4.0 c8,1,24
 2036 R x456(28.5) y3721(232.6) sy3327 v1,0 st2 sk14 f2:0 col30 row232 rm4.0 c6,1,24 
 2038 R x458(28.6) y3721(232.6) sy3327 v1,0 st2 sk14 f2:0 col30 row232 rm4.0 c4,1,24 
 2040 R x460(28.8) y3978(248.6) sy3583 v1,1 st2 sk14 f2:0 col30 row248 rm4.0 c2,1,24 
 2042 . x461(28.8) y4208(263.0) sy3812 v0,0 st0 sk0 f2:0 col30 row8 rm4.0 c1,1,24 
 2044 . x473(29.6) y4192(262.0) sy3796 v0,0 st3 sk0 f2:0 col29 row6 rm4.0 c1,1,24 
 2046 l x497(31.1) y4192(262.0) sy3796 v0,0 st3 sk0 f2:0 col31 row7 rm4.0 c1,1,24 
 2048 UD x497(31.1) y4160(260.0) sy3764 v0,0 st3 sk0 f2:0 col32 row5 rm4.1 c1,1,24 
 
  leg 0: nothing [289, 566, 3, 4, 2, 236] 16s
  leg 0: nothing [297, 566, 3, 4, 2, 236] 17s
  leg 0: nothing [297, 566, 3, 4, 2, 236] 18s
Shell cwd was reset to /w/project
```

</details>

**19:35 Runs Bash**

```sh
cd /tmp/s; venv/bin/python tr.py any 1904 1975 1 | tr '|' '\n' | cut -c1-72 | awk 'NR<=34 || NR%6==0'
```

<details><summary>Result</summary>

```text
1904 R x107(6.7) y544(34.0) sy144 v3,0 st0 sk30 f2:0 col8 row34 rm4.0 c8
 1905 R x110(6.9) y544(34.0) sy144 v3,0 st0 sk30 f2:0 col8 row34 rm4.0 c
 1906 R x113(7.1) y544(34.0) sy144 v3,0 st0 sk30 f2:0 col8 row34 rm4.0 c
 1907 R x116(7.2) y544(34.0) sy144 v3,0 st0 sk30 f2:0 col8 row34 rm4.0 c
 1908 RB x119(7.4) y544(34.0) sy144 v3,0 st1 sk30 f2:0 col8 row34 rm4.0 
 1909 RB x122(7.6) y540(33.8) sy140 v3,-4 st1 sk30 f2:0 col9 row33 rm4.0
 1910 RB x125(7.8) y536(33.5) sy136 v3,-4 st1 sk30 f2:0 col9 row33 rm4.0
 1911 RB x128(8.0) y532(33.2) sy132 v3,-4 st1 sk30 f2:0 col9 row33 rm4.0
 1912 RB x131(8.2) y528(33.0) sy128 v3,-4 st1 sk30 f2:0 col9 row33 rm4.0
 1913 RB x134(8.4) y524(32.8) sy124 v3,-4 st1 sk30 f2:0 col9 row32 rm4.0
 1914 RB x137(8.6) y520(32.5) sy120 v3,-4 st1 sk30 f2:0 col9 row32 rm4.0
 1915 RB x140(8.8) y516(32.2) sy116 v3,-4 st1 sk30 f2:0 col10 row32 rm4.
 1916 RB x143(8.9) y512(32.0) sy112 v3,-4 st1 sk30 f2:0 col10 row32 rm4.
 1917 RB x146(9.1) y508(31.8) sy108 v3,-4 st2 sk30 f2:0 col10 row31 rm4.
 1918 R x149(9.3) y504(31.5) sy104 v3,-4 st2 sk30 f2:0 col10 row31 rm4.0
 1919 RB x152(9.5) y501(31.3) sy101 v3,-3 st2 sk30 f2:0 col10 row31 rm4.
 1920 RB x155(9.7) y498(31.1) sy98 v3,-3 st2 sk30 f2:0 col11 row31 rm4.0
 1921 RB x158(9.9) y495(30.9) sy98 v3,-3 st2 sk30 f2:0 col11 row31 rm4.0
 1922 URB x158(9.9) y495(30.9) sy98 v0,-3 st4 sk0 f2:0 col11 row31 rm4.0
 1923 RB x159(9.9) y495(30.9) sy98 v1,0 st1 sk14 f2:0 col11 row31 rm4.0 
 1924 RB x160(10.0) y491(30.7) sy98 v1,-4 st1 sk14 f2:0 col11 row31 rm4.
 1925 RB x161(10.1) y487(30.4) sy98 v1,-4 st1 sk14 f2:0 col11 row30 rm4.
 1926 RB x162(10.1) y483(30.2) sy98 v1,-4 st1 sk14 f2:0 col11 row30 rm4.
 1927 RB x163(10.2) y479(29.9) sy98 v1,-4 st1 sk14 f2:0 col11 row30 rm4.
 1928 RB x164(10.2) y475(29.7) sy98 v1,-4 st1 sk14 f2:0 col11 row30 rm4.
 1929 RB x165(10.3) y471(29.4) sy98 v1,-4 st1 sk14 f2:0 col11 row29 rm4.
 1930 RB x166(10.4) y467(29.2) sy98 v1,-4 st1 sk14 f2:0 col11 row29 rm4.
 1931 R x168(10.5) y463(28.9) sy98 v2,-4 st2 sk22 f2:0 col11 row29 rm4.0
 1932 R x170(10.6) y460(28.8) sy98 v2,-3 st2 sk22 f2:0 col12 row29 rm4.0
 1933 R x172(10.8) y457(28.6) sy98 v2,-3 st2 sk22 f2:0 col12 row28 rm4.0
 1934 R x174(10.9) y454(28.4) sy98 v2,-3 st2 sk22 f2:0 col12 row28 rm4.0
 1935 R x176(11.0) y451(28.2) sy98 v2,-3 st2 sk22 f2:0 col12 row28 rm4.0
 1936 R x178(11.1) y448(28.0) sy98 v2,-3 st2 sk22 f2:0 col12 row28 rm4.0
 1937 R x180(11.2) y446(27.9) sy96 v2,-2 st2 sk22 f2:0 col12 row28 rm4.0
 1939 R x184(11.5) y442(27.6) sy96 v2,-2 st2 sk22 f2:0 col12 row27 rm4.0
 1945 R x196(12.2) y438(27.4) sy96 v2,0 st2 sk22 f2:0 col13 row27 rm4.0 
 1951 R x214(13.4) y440(27.5) sy96 v4,1 st2 sk38 f2:0 col14 row27 rm4.0 
 1957 R x238(14.9) y454(28.4) sy96 v4,3 st2 sk38 f2:0 col16 row28 rm4.0 
 1963 R x262(16.4) y475(29.7) sy96 v4,4 st2 sk38 f2:0 col17 row29 rm4.0 
 1969 R x286(17.9) y499(31.2) sy96 v4,4 st2 sk38 f2:0 col19 row31 rm4.0
… 1 more lines
```

</details>

**19:35 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/two.py').read()
s=s.replace("acts=('R','RB','.','L','LR','B','LB'),prune=lambda f:(f[:,11]<cap)|(f[:,0]<-5))]","acts=('R','RB','.','L','LR','B','LB','U','UR','URB'),prune=lambda f:(f[:,11]<cap)|(f[:,0]<-5)|PR(f))]")
s=s.replace("fb=lambda f:","PR=eval('lambda f:'+os.environ.get('PR','f[:,0]<-9999')); bm.close(); bm=Beam(W,max(12,10+len(more)),pr)\nfb=lambda f:",1)
open('/tmp/s/two.py','w').write(s)
E
export PR="(f[:,1]>522)&(f[:,0]>155)&(f[:,0]<296)"; for s in 0 1 2; do timeout 118 venv/bin/python two.py mv/a3.txt 1676 398 440 500 1885 2000 2048 41 1500 2 $s 150 14 a4 & done; wait
```

<details><summary>Result</summary>

```text
  leg 0: 30 ways, first after 129 at [400, 483, 0, 3, 2, 243] 49s
  leg 0: 12 ways, first after 148 at [400, 464, 0, 0, 2, 252] 53s
  leg 0: 10 ways, first after 143 at [401, 496, 0, 3, 2, 243] 55s
  camera [(24, 3), (25, 1)]
  from 129 14 None
  camera [(23, 0), (23, 1), (24, 3)]
  from 148 2 None
  camera [(23, 2), (25, 0)]
  from 143 6 None
  from 133 16 None
  from 149 4 (198, [498, 4160, 0, 0])
  from 149 4 (204, [500, 4160, 0, 0])
a4 seed 0 207 frames, leaves at 1883 [497, 4160, 0, 1, 7, 10] shortest 204
  from 150 6 None
a4 seed 1 198 frames, leaves at 1874 [498, 4160, 0, 2, 6, 9] shortest 198
Shell cwd was reset to /w/project
```

</details>

**19:37 Runs Bash**

```sh
cd /tmp/s; unset PR; timeout 60 venv/bin/python app.py a3 a4 rb_a4_1 4.1; C=$(venv/bin/python -c "
import pickle;print(pickle.load(open('/tmp/s/out/a4.pkl','rb'))[2]['rows'][-1][2])"); echo $C; A=/w/lab/new/any.bk2; for s in 0 1 4 5; do timeout 110 venv/bin/python rb.py mv/a4.txt $C 42 $s 1200 2 a5 $A:2182:2270 14 & done; wait
```

<details><summary>Result</summary>

```text
a4 last rooms [('4.0', 1496, 1676, 1874), ('4.1', 1874, 2008, None)] cap 3 hearts 2
2008
a5 41>42 seed 1 w1200: best value 96.7 (88 frames, counters 5,16,5 v 1), shortest 88; reference 88  29s
a5 41>42 seed 0 w1200: best value 96.0 (88 frames, counters 4,16,4 v 1), shortest 88; reference 88  29s
a5 41>42 seed 5 w1200: best value 98.0 (88 frames, counters 7,16,6 v 1), shortest 88; reference 88  29s
a5 41>42 seed 4 w1200: nothing within 102, last [89, 202, 3, 4, 2, 240] 35s
Shell cwd was reset to /w/project
```

</details>

**19:38 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python app.py a4 a5 rb_a5_0 4.2; cat > leg1.py <<'E'
"""leg1.py <movie> <control> <target> <W> <procs> <seed> <max> <tag> <score expression in f (frames left)> [prune expr] [acts,comma]: one plain leg"""
from legs import *; from ref import *
a=sys.argv; mv,fr,tgt,W,pr,sd,mx,tag=a[1],int(a[2]),int(a[3],16),int(a[4]),int(a[5]),int(a[6]),int(a[7]),a[8]; s=snap(mv,[fr])[fr]; F.f_load(s); cap=int(fram[0x84])
mx0=np.maximum; ab=np.abs; sc=eval('lambda f:'+a[9]); PR=eval('lambda f:'+(a[10] if len(a)>10 and a[10] else 'f[:,0]<-999')); acts=a[11].split(',') if len(a)>11 else ['R','L','.','LR','RB','LB','B','U','UR','UL','URB','ULB','D']
bm=Beam(W,len(acts),pr); fb=lambda f:((f[:,1].astype(np.int64)+1024)>>2)*(1<<20)+((f[:,0].astype(np.int64)>>2)&2047)*(1<<9)+(f[:,2]+8)*16+(f[:,4]&7)*2; fb.cap=[3,5,2,8][sd%4]
r=legs(bm,s,[dict(score=sc,to=tgt,max=mx,keep=80,linger=8,noise=[1.0,2.0,0.4,3.0][sd%4],bucket=fb,acts=acts,prune=lambda f:(f[:,11]<cap)|PR(f),value=lambda f:float(lost2(f[None])[0]))],sd,W,verbose=False)
if r: out=[(len(q),q,f) for q,f in r]; n,q,f=out[0]; print(tag,'seed',sd,n,'frames, leaves at',fr+n,f[[0,1,2,32,33,34]].tolist(),'shortest',min(z[0] for z in out),flush=True); pickle.dump(out,open(f'out/rb_{tag}_{sd}.pkl','wb'))
else: print(tag,'seed',sd,'nothing',bm.last and bm.last[0][:6].tolist(),flush=True)
bm.close(); sys.stdout.flush(); os._exit(0)
E
C=2156; for s in 0 1 2 3; do timeout 110 venv/bin/python leg1.py mv/a5.txt $C 48 1000 2 $s 130 a6 "ab(f[:,0]-480)/3+mx0(0,f[:,1])/3" & done; wait
```

<details><summary>Result</summary>

```text
a5 last rooms [('4.1', 1874, 2008, 2096), ('4.2', 2096, 2156, None)] cap 3 hearts 2
a6 seed 3 52 frames, leaves at 2208 [472, -21, -1, 1, 10, 4] shortest 51
a6 seed 0 51 frames, leaves at 2207 [473, -18, -1, 8, 8, 4] shortest 51
a6 seed 1 52 frames, leaves at 2208 [472, -20, 1, 4, 12, 4] shortest 51
a6 seed 2 51 frames, leaves at 2207 [473, -19, -1, 7, 7, 4] shortest 51
Shell cwd was reset to /w/project
```

</details>

**19:38 Opus**

The detour for the second shoes is fast: he reaches the touch door to 4.8 only 51 frames into the Hall of Chains. Now the shoe room itself.

**19:38 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python app.py a5 a6 rb_a6_0 4.8; C=$(venv/bin/python -c "
import pickle;print(pickle.load(open('/tmp/s/out/a6.pkl','rb'))[2]['rows'][-1][2])"); echo $C; cat > r48.py <<'E'
from legs import *; from ref import *
mv,fr,sd,W,pr=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); s=snap(mv,[fr])[fr]; F.f_load(s); print('start',feat()[[0,1,2,4,11,32,33,34]].tolist()); bm=Beam(W,12,pr)
L=[dict(score=lambda f:np.maximum(np.abs(f[:,0]-48)/3,np.abs(f[:,1]-96)/3)+lost2(f)*0.2,goal=lambda f:f[:,11]==4,max=60,keep=300,carry=300,linger=14,value=lambda f:float((496-f[0])/4+lost2(f[None],4)[0])),
   dict(score=lambda f:np.maximum(np.maximum(0,494-f[:,0])/4+lost2(f,4),(232-f[:,1])/8),to=0x42,max=190,k=1,keep=60,linger=5,prune=lambda f:f[:,11]<4,acts=('R','RB','.','B','L','LR','D','LB'),value=lambda f:float(lost2(f[None])[0]))]
r=legs(bm,s,L,sd,W)
if r: q,f=r[0]; print('4.8:',len(q),'leaves at',fr+len(q),f[[0,1,2,32,33,34]].tolist(),flush=True); save(f'rb_a7_{sd}',r)
bm.close(); sys.stdout.flush(); os._exit(0)
E
for s in 0 1 2; do timeout 110 venv/bin/python r48.py mv/a6.txt $C $s 800 2 & done; wait
```

<details><summary>Result</summary>

```text
a6 last rooms [('4.2', 2096, 2156, 2207), ('4.8', 2207, 2265, None)] cap 3 hearts 2
2265
start [40, 128, -1, 0, 3, 8, 8, 4]
  leg 0: 300 ways, first after 6 at [43, 108, 1, -4, 1, 13] 0s
start [40, 128, -1, 0, 3, 8, 8, 4]
start [40, 128, -1, 0, 3, 8, 8, 4]
  leg 0: 300 ways, first after 6 at [43, 108, 1, -4, 1, 13] 0s
  leg 0: 300 ways, first after 6 at [41, 108, 1, -4, 1, 13] 0s
  leg 1: 60 ways, first after 162 at [490, 213, -2, 4, 2, 236] 27s
4.8: 162 leaves at 2427 [490, 213, -2, 8, 1, 22]
  leg 1: 60 ways, first after 154 at [493, 213, -2, 4, 2, 236] 26s
4.8: 154 leaves at 2419 [493, 213, -2, 8, 5, 22]
  leg 1: 60 ways, first after 163 at [491, 213, -3, 4, 2, 236] 27s
4.8: 163 leaves at 2428 [491, 213, -3, 8, 16, 21]
Shell cwd was reset to /w/project
```

</details>

**19:39 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python app.py a6 a7 rb_a7_1 4.2; C=$(venv/bin/python -c "
import pickle;print(pickle.load(open('/tmp/s/out/a7.pkl','rb'))[2]['rows'][-1][2])"); for s in 0 1; do timeout 110 venv/bin/python leg1.py mv/a7.txt $C 43 600 3 $s 90 a8 "np.maximum(ab(f[:,0]-1194)/4,mx0(0,144-f[:,1])/4)+lost2(f)*0.8" & done; wait; for s in 0; do timeout 60 venv/bin/python app.py a7 a8 rb_a8_$s 4.3; done;  C=$(venv/bin/python -c "
import pickle;print(pickle.load(open('/tmp/s/out/a8.pkl','rb'))[2]['rows'][-1][2])"); A=/w/lab/new/any.bk2; for s in 0 1 4 5; do timeout 110 venv/bin/python rb.py mv/a8.txt $C 44 $s 1000 2 a9 $A:2711:2779 14 & done; wait
```

<details><summary>Result</summary>

```text
a7 last rooms [('4.8', 2207, 2265, 2427), ('4.2', 2427, 2487, None)] cap 4 hearts 2
a8 seed 0 42 frames, leaves at 2529 [1193, 144, -1, 1, 1, 22] shortest 42
a8 seed 1 42 frames, leaves at 2529 [1194, 144, -1, 1, 1, 22] shortest 42
a8 last rooms [('4.2', 2427, 2487, 2529), ('4.3', 2529, 2657, None)] cap 4 hearts 2
a9 43>44 seed 1 w1000: best value 71.5 (61 frames, counters 8,12,18 v 2), shortest 61; reference 68  15s
a9 43>44 seed 0 w1000: best value 71.8 (58 frames, counters 1,15,22 v -1), shortest 58; reference 68  13s
a9 43>44 seed 4 w1000: best value 72.0 (61 frames, counters 8,11,22 v 2), shortest 61; reference 68  15s
a9 43>44 seed 5 w1000: best value 71.8 (61 frames, counters 8,10,23 v -2), shortest 61; reference 68  15s
Shell cwd was reset to /w/project
```

</details>

**19:40 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle
for s in (0,1,2):
    d=pickle.load(open(f'/tmp/s/out/rb_a7_{s}.pkl','rb')); print(s,len(d[0][1]),d[0][2][[0,1,2]].tolist())
E
date
```

<details><summary>Result</summary>

```text
0 163 [491, 213, -3]
1 162 [490, 213, -2]
2 154 [493, 213, -2]
Sat Dec 26 12:40:28 MST 2026
Shell cwd was reset to /w/project
```

</details>

**19:40 Runs Bash**

```sh
cd /tmp/s; cat > pipe.py <<'E'
"""pipe.py <base run> <prefix> <first stage> [last stage]: searches the rooms one after the other from the state the judge gives; each stage: seeds side by side, the best goes in"""
import subprocess,sys,pickle,os,time,json
os.chdir('/tmp/s'); py='/tmp/s/venv/bin/python'; A='/w/lab/new/any.bk2'; cur,pre=sys.argv[1:3]; names=json.loads(os.environ.get('SEEDS','{}'))
MX='np.maximum'
S={ # name: (room, next room, seeds, procs, by value?, command)
 '42b':('4.2','4.3','0,1',3,0,'leg1.py {mv} {C} 43 600 {p} {s} 90 {t} "np.maximum(ab(f[:,0]-1194)/4,mx0(0,144-f[:,1])/4)+lost2(f)*0.8"'),
 '43':('4.3','4.4','0,1,4,5',2,0,'rb.py {mv} {C} 44 {s} 1000 {p} {t} %s:2711:2779 14'%A),
 '44':('4.4','c.0','0,1,2',2,1,'rb.py {mv} {C} c0 {s} 250 {p} {t} %s:2838:3220 6'%A),
 'c0':('c.0','c.2','0,1',4,1,'flat.py {mv} {C} c2 3104 {s} 500 2 {p} 790 {t}'),
 'c2':('c.2','c.3','0,1,4,5',2,1,'rb.py {mv} {C} c3 {s} 900 {p} {t} %s:4305:4442 8'%A),
 'c3':('c.3','c.5','0,1',4,1,'flat.py {mv} {C} c5 3108 {s} 500 2 {p} 830 {t}'),
 'c6':('c.6','c.8','0,1',4,1,'flat.py {mv} {C} c8 3104 {s} 500 2 {p} 800 {t}'),
 'c8':('c.8','c.9','0,1',4,1,'flat.py {mv} {C} c9 3104 {s} 500 2 {p} 800 {t}'),
 'c9':('c.9','c.a','0,1',4,1,'flat.py {mv} {C} ca 3104 {s} 500 2 {p} 800 {t}'),
 'ca':('c.a','e.0','0,1',4,1,'flat.py {mv} {C} e0 2992 {s} 500 2 {p} 790 {t}'),
 'e0':('e.0','e.1','0,1',4,1,'leg1.py {mv} {C} e1 600 {p} {s} 60 {t} "0*f[:,0]"'),
 'e1':('e.1','e.2','0,1',4,1,'flat.py {mv} {C} e2 2449 {s} 500 2 {p} 560 {t}'),
 'e2':('e.2','-','1,0',4,0,'e2c.py {mv} {C} {s} 1200 {p} {t}')}
def val(z,byval):
    g=z[2]
    if not byval or isinstance(g,int): return len(z[1])
    return len(z[1])+sum(float(g[31+k])*(1-k/g[11]) for k in (1,2,3) if abs(g[2])<=k<g[11])
seq=sys.argv[3].split(',')
for st in seq:
    room,nx,seeds,p,bv,cmd=S[st]; seeds=names.get(st,seeds); r=pickle.load(open(f'out/{cur}.pkl','rb')); last=r[2]['rows'][-1]; assert last[0]==room,(last,room); C=last[2]; tag=f'{pre}{st}'; t=time.time()
    ps=[(s,subprocess.Popen(f'timeout 280 {py} '+cmd.format(mv=f'mv/{cur}.txt',C=C,s=s,p=p,t=tag),shell=True,stdout=subprocess.PIPE,text=True)) for s in seeds.split(',')]; res=[]
    for s,q in ps:
        o=q.communicate()[0].strip().splitlines(); print('  ',o[-1][:170] if o else 'no output'); 
        k=int(s); f=[x for x in (f'out/rb_{tag}_{s}.pkl',f'out/flat_{tag}_{room[0]}{room[2]}_{C}_{s}_2.pkl',f'out/e2c_{tag}_{s}.pkl') if os.path.exists(x) and os.path.getmtime(x)>t]
        if f:
            d=pickle.load(open(f[0],'rb')); b=min(range(len(d)),key=lambda i:val(d[i],bv)); res.append((val(d[b],bv),f[0][4:-4],b))
    if not res: print(st,'FAILED'); break
    v,f,b=min(res); new=f'{pre}{st}'; o=subprocess.run(['timeout','100',py,'app.py',cur,new,f,nx,str(b)],capture_output=True,text=True).stdout.strip().splitlines(); print(f'{st}: value {v:.1f} from {f}#{b} ({time.time()-t:.0f}s):',o[-1] if o else '?',flush=True); cur=new
E
grep -n "e2c_" e2c.py | tail -1 | cut -c1-120; timeout 60 venv/bin/python app.py a6 a7 rb_a7_2 4.2; (timeout 1500 venv/bin/python pipe.py a7 b 42b,43,44,c0,c2,c3 > out/pipe_b.log 2>&1 &); sleep 85; cat out/pipe_b.log
```

<details><summary>Result</summary>

```text
23:if good: pickle.dump(sorted(good),open(f'out/e2c_{tag}_{sd}.pkl','wb'))
a7 last rooms [('4.8', 2207, 2265, 2419), ('4.2', 2419, 2479, None)] cap 4 hearts 2
   b42b seed 0 42 frames, leaves at 2521 [1195, 144, 1, 1, 1, 22] shortest 42
   b42b seed 1 42 frames, leaves at 2521 [1194, 144, -1, 1, 1, 22] shortest 42
42b: value 42.0 from rb_b42b_0#0 (16s): b42b last rooms [('4.2', 2419, 2479, 2521), ('4.3', 2521, 2649, None)] cap 4 hearts 2
   b43 43>44 seed 0 w1000: best value 69.8 (58 frames, counters 6,6,17 v -1), shortest 58; reference 68  14s
   b43 43>44 seed 1 w1000: best value 69.8 (57 frames, counters 8,14,23 v 2), shortest 57; reference 68  14s
   b43 43>44 seed 4 w1000: best value 70.2 (57 frames, counters 8,15,23 v 2), shortest 57; reference 68  14s
   b43 43>44 seed 5 w1000: best value 70.0 (58 frames, counters 4,8,20 v -1), shortest 58; reference 68  13s
43: value 57.0 from rb_b43_1#0 (28s): b43 last rooms [('4.3', 2521, 2649, 2706), ('4.4', 2706, 2765, None)] cap 4 hearts 2
Shell cwd was reset to /w/project
```

</details>

**19:42 Runs Bash**

```sh
sleep 60; cat /tmp/s/out/pipe_b.log | tail -5 | cut -c1-200; uptime
```

<details><summary>Result</summary>

```text
   b44 44>c0 seed 2 w250: best value 383.5 (382 frames, counters 1,1,1 v 1), shortest 382; reference 382  33s
44: value 383.5 from rb_b44_0#0 (45s): b44 last rooms [('4.4', 2706, 2765, 3147), ('c.0', 3147, 3361, None)] cap 4 hearts 2
   c0 seed 0 w500 k2: 760 frames, 40 ways, counters after 1 42s
   c0 seed 1 w500 k2: 760 frames, 40 ways, counters after 1 42s
c0: value 780.0 from flat_bc0_c0_3361_0_2#0 (59s): bc0 last rooms [('c.0', 3147, 3361, 4121), ('c.2', 4121, 4232, None)] cap 4 hearts 2
 12:43:21 up 5 days, 18:03,  0 users,  load average: 38.46, 38.89, 40.16
```

</details>

**19:44 Opus thinks**

> The Hall-to-Caves stretch is done and 73 frames ahead of its run. While the Catacombs search runs, I'm testing whether Down Deeper's chain can skip to a door tile below the map.

**19:44 Runs Bash**

```sh
cat /tmp/s/out/pipe_b.log | tail -7 | cut -c1-200; cd /tmp/s; venv/bin/python tr.py any 4372 4396 1 | tr '|' '\n' | cut -c1-80; timeout 20 venv/bin/python - <<'E'
import sys; sys.argv=['x']
from st import snap
import numpy as np
from fa import *
s=snap('/w/lab/new/any.bk2',[4305])[4305]; F.f_load(s); w=int(fram[0x93]); t=np.array([fram[0x3000+i] for i in range(w*240)]).reshape(-1,w); ty=np.array([fram[0x400+i] for i in range(256)])
print(w,[(int(x),int(y)) for y,x in zip(*np.nonzero(t==0x20))])
def ch(c): k=ty[c]; return 'a' if c==0x20 else '#' if k==2 else '-' if k==1 else '/' if k>=0x80 else '.' if k==0 else hex(k)[-1]
for y in range(204,224): print(y,''.join(ch(c) for c in t[y]))
sys.stdout.flush(); os._exit(0)
E
```

<details><summary>Result</summary>

```text
   c0 seed 1 w500 k2: 760 frames, 40 ways, counters after 1 42s
c0: value 780.0 from flat_bc0_c0_3361_0_2#0 (59s): bc0 last rooms [('c.0', 3147, 3361, 4121), ('c.2', 4121, 4232, None)] cap 4 hearts 2
   bc2 c2>c3 seed 0 w900: nothing within 145, last [128, 116, -4, -2, 2, 8] 37s
   bc2 c2>c3 seed 1 w900: nothing within 145, last [149, 131, -4, -2, 2, 6] 37s
   bc2 c2>c3 seed 4 w900: nothing within 145, last [66, 102, -4, -2, 2, 6] 36s
   bc2 c2>c3 seed 5 w900: nothing within 145, last [138, 126, -4, -2, 0, 0] 37s
c2 FAILED
4372 . x262(16.4) y168(10.5) sy96 v3,4 st2 sk34 f2:0 col17 row10 rmc.2 c8,16,24 
 4373 . x266(16.6) y172(10.8) sy96 v4,4 st2 sk33 f2:0 col17 row10 rmc.2 c8,16,24
 4374 . x270(16.9) y176(11.0) sy96 v0,4 st2 sk0 f2:0 col18 row13 rmc.2 c8,16,24 
 4375 . x270(16.9) y180(11.2) sy96 v0,4 st2 sk0 f2:0 col18 row13 rmc.2 c8,16,24 
 4376 . x270(16.9) y184(11.5) sy96 v0,4 st2 sk0 f2:0 col18 row13 rmc.2 c8,16,24 
 4377 . x270(16.9) y188(11.8) sy96 v0,4 st2 sk0 f2:0 col18 row13 rmc.2 c8,16,24 
 4378 . x274(17.1) y192(12.0) sy96 v0,4 st2 sk0 f2:0 col18 row14 rmc.2 c8,16,24 
 4379 . x274(17.1) y176(11.0) sy80 v0,0 st0 sk0 f2:0 col18 row13 rmc.2 c8,16,24 
 4380 . x274(17.1) y160(10.0) sy64 v0,0 st0 sk0 f2:0 col18 row12 rmc.2 c8,16,24 
 4381 . x274(17.1) y144(9.0) sy48 v0,0 st0 sk0 f2:0 col18 row11 rmc.2 c8,16,24 
 4382 . x274(17.1) y128(8.0) sy32 v0,0 st0 sk0 f2:0 col18 row10 rmc.2 c8,16,24 
 4383 L x273(17.1) y112(7.0) sy16 v-1,0 st0 sk14 f2:0 col17 row7 rmc.2 c8,16,24 
 4384 L x272(17.0) y96(6.0) sy0 v-1,0 st0 sk14 f2:0 col17 row6 rmc.2 c7,16,24 
 4385 L x271(16.9) y351(21.9) sy255 v-1,-1 st0 sk14 f2:0 col17 row22 rmc.2 c6,16
 4386 L x270(16.9) y351(21.9) sy255 v-1,0 st2 sk14 f2:0 col17 row22 rmc.2 c5,16,
 4387 R x269(16.8) y351(21.9) sy255 v-1,0 st2 sk12 f2:0 col17 row22 rmc.2 c5,16,
 4388 R x269(16.8) y351(21.9) sy255 v0,0 st2 sk10 f2:0 col18 row23 rmc.2 c5,16,2
 4389 R x270(16.9) y351(21.9) sy255 v1,0 st2 sk14 f2:0 col18 row22 rmc.2 c5,16,2
 4390 R x271(16.9) y608(38.0) sy511 v1,1 st2 sk14 f2:0 col18 row38 rmc.2 c4,16,2
 4391 R x268(16.8) y865(54.1) sy767 v1,1 st2 sk14 f2:0 col18 row54 rmc.2 c4,16,2
 4392 L x268(16.8) y848(53.0) sy750 v0,0 st0 sk0 f2:0 col18 row54 rmc.2 c4,16,24
 4393 DL x268(16.8) y832(52.0) sy734 v0,0 st3 sk0 f2:0 col17 row53 rmc.2 c4,16,2
 4394 L x256(16.0) y832(52.0) sy734 v0,0 st3 sk0 f2:0 col17 row52 rmc.2 c4,16,24
 4395 L x244(15.2) y832(52.0) sy734 v0,0 st3 sk0 f2:0 col16 row52 rmc.2 c4,16,24
 
20 [(0, 209), (1, 210), (15, 210), (2, 212), (11, 215), (5, 217), (11, 220)]
204 ....................
205 /.../--./##...--....
206 ..//#/..#/-...6.....
207 //#../..65.6..//....
208 #/.--.....5./.#./.6.
209 a...6./////c/..-....
210 .a.6/c.-/......a.5/.
… 14 more lines
```

</details>

**19:44 Runs Bash**

```sh
cd /tmp/s; cat > dscan.py <<'E'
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
    with mp.Pool(4) as p: o=sum(p.map(go,range(r0,r1)),[])
    o=[z for z in o if z[3]==tgt]; g={}
    for x,y,i,rm,t in o: g.setdefault((y>>4,x>>4,t),[]).append((x,y,i))
    for k in sorted(g): print('row',k[0],'col',k[1],'type',k[2],len(g[k]),'x',min(z[0] for z in g[k]),'-',max(z[0] for z in g[k]),'y',min(z[1] for z in g[k]),'-',max(z[1] for z in g[k]),'soonest',min(z[2] for z in g[k]))
    sys.stdout.flush(); os._exit(0)
E
timeout 110 venv/bin/python dscan.py /w/lab/new/any.bk2 4386 c3 200 256 2>&1 | grep -v arn | head -30
```

<details><summary>Result</summary>

```text
row 205 col 8 type 1 1 x 128 - 128 y 3292 - 3292 soonest 13
row 206 col 8 type 1 4 x 128 - 128 y 3296 - 3308 soonest 4
row 207 col 8 type 1 2 x 128 - 128 y 3312 - 3316 soonest 4
row 208 col 0 type 2 12 x 2 - 6 y 3328 - 3340 soonest 8
row 209 col 0 type 2 6 x 2 - 6 y 3344 - 3348 soonest 4
row 210 col 1 type 2 25 x 18 - 30 y 3360 - 3372 soonest 8
row 211 col 1 type 2 7 x 18 - 30 y 3376 - 3376 soonest 4
row 211 col 2 type 2 1 x 32 - 32 y 3376 - 3376 soonest 4
row 218 col 11 type 2 4 x 176 - 176 y 3488 - 3500 soonest 8
row 219 col 10 type 2 2 x 174 - 174 y 3504 - 3508 soonest 4
row 219 col 11 type 2 2 x 176 - 176 y 3504 - 3508 soonest 4
row 230 col 5 type 1 2 x 92 - 94 y 3680 - 3680 soonest 12
row 230 col 9 type 1 3 x 158 - 158 y 3684 - 3692 soonest 4
row 230 col 10 type 1 3 x 160 - 160 y 3684 - 3692 soonest 8
row 231 col 9 type 1 2 x 158 - 158 y 3696 - 3700 soonest 4
row 231 col 10 type 1 2 x 160 - 160 y 3696 - 3700 soonest 4
Shell cwd was reset to /w/project
```

</details>

**19:45 Runs Bash**

```sh
cd /tmp/s; cat > chain2.py <<'E'
"""chain2.py <movie> <frame> <target> <maxf> <tmax> <k> <cap> <seed> <procs> <ydeep> <ymax> [xgoal]: explorer that only keeps living chains above ydeep (rows)"""
import pickle; from explore import *; from st import snap
a=sys.argv; mv,fr,tgt,maxf,tm,k,cap,seed,pr,yd,ym=a[1],int(a[2]),int(a[3],16),int(a[4]),float(a[5]),int(a[6]),int(a[7]),int(a[8]),int(a[9]),int(a[10]),int(a[11]); xg=float(a[12]) if len(a)>12 else None
s=snap(mv,[fr]); X=Explorer(cap,12,pr); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','D','U')]; F.f_load(s[fr]); c0=int(fram[0x84]); hot=lambda f:((f[:,15]+16)&255)<32
def prune(f): return (f[:,11]<c0)|(~hot(f)&(f[:,28]!=2)&(f[:,1]<yd*16))|(f[:,1]>ym*16)|(f[:,0]<0)
pf=(lambda g:np.abs(g[:,0]-xg)*0.05-np.where(g[:,1]>yd*16,15,0)) if xg is not None else (lambda g:-np.where(g[:,1]>yd*16,15,0))
out=X.run(s[fr],A,maxf=maxf,k=k,tmax=tm,seed=seed,prune=prune,prefer=pf,goals=30,target=(tgt,2))
print({o[1]:len(o[2]) for o in reversed(out)}); ok=[(len(o[2]),o[2],o[3]) for o in out if o[1][0]==tgt]; pickle.dump(ok,open(f'out/chain2_{fr}_{seed}.pkl','wb')); rows={}; [rows.setdefault(q&0xfff,{}).__setitem__(q>>12,X.hotf[q][0]) for q in X.hotf]
if not ok: print(' | '.join(f'{r} '+' '.join(f'{c}:{t}' for c,t in sorted(rows[r].items())) for r in sorted(rows) if r<4000)[:1800])
if ok: print('best',ok[0][0],'at frame',fr+ok[0][0],ok[0][2][[0,1,2,10,32,33,34]].tolist())
X.bm.close(); sys.stdout.flush(); os._exit(0)
E
for z in "1 0" "2 1"; do set -- $z; timeout 110 venv/bin/python chain2.py /w/lab/new/any.bk2 4384 c3 90 70 $1 7000 $2 4 200 226 180 > out/c2_$2.log 2>&1 & done; wait; cat out/c2_0.log out/c2_1.log | cut -c1-1900
```

<details><summary>Result</summary>

```text
  exit to 0 type 2 after 51 frames at x 222 y 143  (10s, 61 places)
  169 places in 90 frames, 42s, 85720 fps
{(0, 2): 51}
7 11:56 12:54 13:54 | 8 12:49 13:49 | 9 11:51 12:46 13:42 14:41 15:37 16:43 | 10 11:55 12:46 13:40 14:38 15:36 16:39 | 11 11:55 12:47 13:40 14:41 15:49 16:48 | 21 15:22 16:1 17:3 | [game data left out]9:57 10:52 11:47 12:41 13:40 14:54 | 28 9:57 10:53
  exit to 0 type 1 after 44 frames at x 367 y 623  (7s, 235 places)
  exit to 0 type 2 after 50 frames at x 350 y 3464  (11s, 285 places)
  654 places in 90 frames, 40s, 96381 fps
{(0, 2): 50, (0, 1): 44}
5 16:60 22:72 | 6 16:58 22:70 | 7 16:58 22:62 23:66 | 11 11:56 | 21 14:20 15:12 16:2 17:4 [game data left out]6 [game data left out]102 21:46 22:60 | 117 18:84 19:76 20:68 21:62 22:60 23:60 24:76 | 118 18:84 19:82 20:42 21:42 22:42 23:60 24:80 | 119 18:90 19:90 20:90 21:60 22:60 23:90 24:90 | 135 20:58 21:48 22:62 | 149 18:84 19:76 20:68 21:62 22:62 23:62 24:76 | 150 18:84 19:82 20:80 21:58 22:56 …
Shell cwd was reset to /w/project
```

</details>

**19:46 Runs Bash**

```sh
cat /tmp/s/out/pipe_b.log | tail -3 | cut -c1-200; cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/stageA.py').read()
s=s.replace("mv,fr,gx,W,procs,mx,seed,tag=","YL,YH=int(os.environ.get('YL','-9')),int(os.environ.get('YH','9999')); XL=int(os.environ.get('XL','420'))\nmv,fr,gx,W,procs,mx,seed,tag=").replace("&(f[:,1]>-10)","&(f[:,1]>=YL)&(f[:,1]<=YH)").replace("(f[:,0]<gx-420)","(f[:,0]<gx-XL)")
s=s.replace("-(0.0)+(f[:,7]!=0)*2-np.abs(f[:,0]-gx)*0.1","(f[:,7]!=0)*2-np.abs(f[:,0]-gx)*0.1-(np.abs(f[:,2])<3)*4-np.maximum(0,YL-14-f[:,1]-0.0)*0.02-np.maximum(0,f[:,1]-YH)*0.3").replace("-lost(f)+rng","-lost2(f)+rng")
s=s.replace("from legs import *","from legs import *; from ref import *")
open('/tmp/s/stageA.py','w').write(s)
E
C=4232; for s in 0 1 2 3; do YL=104 YH=119 timeout 110 venv/bin/python stageA.py mv/bc0.txt $C 262 1500 2 100 $s c2n$s > out/A_c2n$s.log 2>&1 & done; wait; cat out/A_c2n?.log
```

<details><summary>Result</summary>

```text
   bc2 c2>c3 seed 4 w900: nothing within 145, last [66, 102, -4, -2, 2, 6] 36s
   bc2 c2>c3 seed 5 w900: nothing within 145, last [138, 126, -4, -2, 0, 0] 37s
c2 FAILED
c2n0 133 clips 11 different 20s
  camera row 3 offsets [4] first after (81, 4, 272, 112)
  camera row 4 offsets [1, 3] first after (89, 3, 272, 112)
c2n1 186 clips 29 different 19s
  camera row 2 offsets [1, 2] first after (77, 1, 272, 112)
  camera row 3 offsets [2, 3, 4] first after (75, 2, 272, 112)
  camera row 4 offsets [3] first after (77, 3, 272, 112)
  camera row 5 offsets [2, 4] first after (87, 4, 272, 112)
c2n2 161 clips 18 different 19s
  camera row 2 offsets [3] first after (79, 3, 272, 112)
  camera row 3 offsets [2, 3] first after (78, 3, 272, 112)
  camera row 4 offsets [3, 4] first after (80, 3, 272, 112)
c2n3 135 clips 16 different 19s
  camera row 1 offsets [3] first after (78, 3, 272, 115)
  camera row 2 offsets [0, 1] first after (72, 0, 272, 112)
  camera row 3 offsets [1, 2] first after (73, 2, 272, 112)
Shell cwd was reset to /w/project
```

</details>

**19:46 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/chain2.py').read()
s=s.replace('s=snap(mv,[fr]); X=','TG=os.environ.get("TAGS"); CR=os.environ.get("CR","all").split(","); s=snap(mv,[fr]); starts=None\nif TG:\n    starts=[]\n    for tg in TG.split(","):\n        for n,q,f in pickle.load(open(f"out/A_{tg}.pkl","rb")):\n            if (CR==["all"] or str(int(f[24])>>4) in CR) and n<=int(os.environ.get("NMAX","999")): F.f_load(s[fr]); F.f_dead(); [F.f_frame(b) for b …
s=s.replace("goals=30,","goals=30,starts=starts,"); open('/tmp/s/chain2.py','w').write(s)
E
export TAGS=c2n0,c2n1,c2n2,c2n3 NMAX=84; for z in "1 0 1,2" "2 1 1,2" "1 2 2" "2 3 2,3"; do set -- $z; CR=$3 timeout 110 venv/bin/python chain2.py mv/bc0.txt 4232 c3 80 60 $1 6000 $2 2 200 224 340 > out/c2_$2.log 2>&1 & done; wait; cat out/c2_?.log | cut -c1-1300
```

<details><summary>Result</summary>

```text
16 starts [72, 73, 74, 75, 77, 78, 79]
  exit to c3 type 2 after 75 frames at x 347 y 3360  (42s, 541 places)
  exit to 0 type 2 after 77 frames at x 365 y 3428  (44s, 562 places)
  602 places in 80 frames, 48s, 49793 fps
{(0, 2): 156, (195, 2): 154}
best 154 at frame 4386 [347, 3360, -2, 2, 8, 13, 23]
16 starts [72, 73, 74, 75, 77, 78, 79]
  exit to 0 type 2 after 60 frames at x 368 y 3913  (12s, 316 places)
  exit to c3 type 1 after 74 frames at x 406 y 832  (29s, 491 places)
  590 places in 80 frames, 37s, 50138 fps
{(195, 1): 152, (0, 2): 138}
best 152 at frame 4384 [406, 832, 0, 1, 8, 16, 23]
13 starts [72, 73, 74, 75, 77, 79]
  exit to c3 type 2 after 76 frames at x 343 y 3360  (43s, 579 places)
  exit to 0 type 2 after 77 frames at x 365 y 3428  (44s, 585 places)
  620 places in 80 frames, 48s, 49282 fps
{(195, 2): 155, (0, 2): 156}
best 155 at frame 4387 [343, 3360, -2, 2, 8, 11, 23]
34 starts [72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82]
  exit to 0 type 2 after 52 frames at x 177 y 3673  (39s, 170 places)
  exit to 0 type 1 after 56 frames at x 192 y 96  (43s, 222 places)
  out of time at 72
  519 places in 72 frames, 62s, 52939 fps
{(0, 1): 132, (0, 2): 128}
1 4:58 | 2 3:54 4:52 10:64 11:54 12:46 13:42 14:30 34:72 35:56 | 3 3:54 4:54 9:70 10:62 11:58 12:48 13:16 14:8 15:6 35:60 | 4 3:58 4:58 10:50 11:50 13:38 14:12 15:6 16:4 22:62 23:64 | 5 9:58 10:48 11:44 12:50 13:52 | 6 8:62 9:58 10:52 11:52 12:46 13:48 14:52 | 7 10:64 11:58 12:58 13:58 14:58 15:58 | 9 14:66 15:68 | 10 14:64 15:72 | 18 10:46 11:42 12:36 13:30 14:24 15:16 16:8 17:8 | 19 7:70 8:56 9:…
Shell cwd was reset to /w/project
```

</details>

**19:47 Opus thinks**

> He slipped through the right wall of Down Deeper and exits via a door tile at row 210 with no animation, so I'm inspecting that path to tighten it.

**19:48 Runs Bash**

```sh
cd /tmp/s; cat > pth3.py <<'E'
import pickle; from legs import *
mv,fr,fl,i0,a=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); s=snap(mv,[fr])[fr]; d=pickle.load(open(fl,'rb')); n,q,f=d[i0]; F.f_load(s); F.f_dead()
for i,b in enumerate(q):
    F.f_frame(b); f=feat()
    if i+1>=a: print(i+1,name(b),f'x{f[0]} y{f[1]}({f[1]/16:.2f}) s{f[15]&255} c{int(f[24])>>4}.{int(f[24])&15} v{f[2]},{f[3]} st{f[4]} in{f[28]} k{f[32]},{f[33]},{f[34]}')
sys.stdout.flush(); os._exit(0)
E
timeout 20 venv/bin/python pth3.py mv/bc0.txt 4232 out/chain2_4232_0.pkl 0 70
```

<details><summary>Result</summary>

```text
70 RB x246 y133(8.31) s96 c2.5 v4,-2 st2 in0 k8,16,24
71 L x250 y132(8.25) s96 c2.4 v4,-1 st2 in0 k8,16,24
72 L x253 y131(8.19) s96 c2.3 v3,-1 st2 in0 k8,16,24
73 L x256 y131(8.19) s96 c2.3 v3,0 st2 in0 k8,16,24
74 RB x259 y131(8.19) s96 c2.3 v3,0 st2 in0 k8,16,23
75 L x262 y131(8.19) s96 c2.3 v3,0 st2 in0 k8,16,23
76 . x265 y131(8.19) s96 c2.3 v3,0 st2 in0 k8,16,23
77 L x268 y131(8.19) s96 c2.3 v-1,0 st2 in0 k8,16,23
78 B x272 y131(8.19) s96 c2.3 v0,0 st2 in2 k8,16,23
79 B x272 y112(7.00) s77 c2.3 v0,0 st0 in2 k8,16,23
80 . x272 y96(6.00) s61 c2.3 v0,0 st0 in2 k8,16,23
81 . x272 y80(5.00) s45 c2.3 v0,0 st0 in2 k8,16,23
82 RB x272 y64(4.00) s29 c2.3 v0,0 st1 in2 k8,16,23
83 R x272 y62(3.88) s29 c2.1 v0,-2 st2 in2 k8,16,23
84 R x272 y62(3.88) s29 c2.1 v0,0 st2 in2 k8,16,23
85 R x273 y288(18.00) s255 c2.1 v1,0 st0 in0 k8,16,23
86 R x274 y288(18.00) s255 c2.1 v1,0 st2 in0 k7,16,23
87 R x275 y288(18.00) s255 c2.1 v1,0 st2 in0 k6,16,23
88 . x276 y288(18.00) s255 c2.1 v1,0 st2 in0 k6,16,23
89 . x277 y288(18.00) s255 c2.1 v1,0 st2 in0 k6,16,23
90 . x278 y545(34.06) s255 c2.2 v1,1 st2 in0 k6,16,23
91 . x278 y802(50.12) s255 c2.3 v0,1 st2 in2 k6,16,23
92 R x278 y784(49.00) s237 c2.3 v0,0 st0 in2 k6,16,23
93 R x278 y768(48.00) s221 c2.3 v0,0 st0 in2 k6,16,23
94 R x278 y752(47.00) s205 c2.3 v0,0 st0 in2 k6,16,23
95 R x278 y736(46.00) s189 c2.3 v0,0 st0 in2 k6,16,23
96 D x278 y720(45.00) s173 c2.3 v0,0 st3 in2 k6,16,23
97 R x290 y720(45.00) s173 c2.3 v0,0 st3 in2 k6,16,23
98 D x290 y704(44.00) s157 c2.3 v0,0 st3 in2 k6,16,23
99 R x302 y704(44.00) s157 c2.3 v0,0 st3 in2 k6,16,23
100 R x314 y704(44.00) s157 c2.3 v0,0 st3 in2 k6,16,23
101 D x314 y688(43.00) s141 c2.3 v0,0 st3 in2 k6,16,23
102 D x314 y672(42.00) s125 c2.3 v0,0 st3 in2 k6,16,23
103 D x314 y656(41.00) s109 c2.3 v0,0 st3 in2 k6,16,23
104 D x314 y640(40.00) s93 c2.3 v0,0 st3 in2 k6,16,23
105 D x314 y624(39.00) s77 c2.3 v0,0 st3 in2 k6,16,23
106 D x314 y608(38.00) s61 c2.3 v0,0 st3 in2 k6,16,23
107 D x314 y592(37.00) s45 c2.3 v0,0 st3 in2 k6,16,23
108 D x314 y576(36.00) s29 c2.3 v0,0 st3 in2 k6,16,23
109 D x314 y560(35.00) s13 c2.3 v0,0 st3 in2 k6,16,23
… 46 more lines
```

</details>

**19:48 Runs Bash**

```sh
cd /tmp/s; cat > cross.py <<'E'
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
E
T=c2n0,c2n1,c2n2,c2n3
timeout 100 venv/bin/python cross.py mv/bc0.txt 4232 c3 $T 1,2 79 60 55 1 6000 0 2 & timeout 100 venv/bin/python cross.py mv/bc0.txt 4232 c3 $T all 80 60 55 1 6000 1 2 &  timeout 100 venv/bin/python cross.py mv/bc0.txt 4232 c3 $T 2,3 80 64 55 2 6000 2 2 & timeout 100 venv/bin/python cross.py mv/bc0.txt 4232 c3 $T 1,2 79 64 55 2 6000 3 2 & wait
```

<details><summary>Result</summary>

```text
16 starts 72
34 starts 72
16 starts 72
25 starts 72
seed 2 k 2 {} 14 frames

seed 0 k 1 {(192, 1): 113} 60 frames
2 23:14 24:17
seed 1 k 1 {(192, 1): 117} 60 frames
2 23:14 24:17
seed 3 k 2 {} 64 frames
2 23:14 24:18
Shell cwd was reset to /w/project
```

</details>

**19:49 Opus**

The wall crossing takes only 14 frames. It lines up with the outside door only if the clip happens at one specific height (camera row 1, 1–2 px past), so I'm searching for exactly that clip.

**19:49 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/stageA.py').read()
s=s.replace("&(f[:,1]<=YH)","&(f[:,1]<=YH)&CF(f)").replace("rng=np.random","CF=eval('lambda f:'+os.environ.get('CF','f[:,0]>-99')); rng=np.random",1)
s=s.replace("b.cap=4","b.cap=int(os.environ.get('BC','4'))")
open('/tmp/s/stageA.py','w').write(s)
E
C=4232; for s in 10 11 12 13; do CF="(f[:,24]==17)|(f[:,24]==18)" BC=8 YL=60 YH=119 XL=230 timeout 110 venv/bin/python stageA.py mv/bc0.txt $C 262 3000 2 96 $s c2p$s > out/A_c2p$s.log 2>&1 & done; wait; cat out/A_c2p1?.log
```

<details><summary>Result</summary>

```text
c2p10 4 clips 2 different 36s
  camera row 1 offsets [1] first after (88, 1, 272, 113)
c2p11 0 clips 0 different 37s
c2p12 0 clips 0 different 36s
c2p13 0 clips 0 different 36s
Shell cwd was reset to /w/project
```

</details>

**19:50 Runs Bash**

```sh
cd /tmp/s; C=4232; for s in 20 21 22 23; do CF="(f[:,24]>=17)&(f[:,24]<=18)" BC=$((s-18)) YL=100 YH=116 XL=230 timeout 115 venv/bin/python stageA.py mv/bc0.txt $C $((254+(s-20)*4)) 5000 2 84 $s c2p$s > out/A_c2p$s.log 2>&1 & done; wait; cat out/A_c2p2?.log; date
```

<details><summary>Result</summary>

```text
c2p20 0 clips 0 different 35s
c2p21 0 clips 0 different 40s
c2p22 0 clips 0 different 42s
c2p23 0 clips 0 different 44s
Sat Dec 26 12:51:16 MST 2026
Shell cwd was reset to /w/project
```

</details>

**19:51 Runs Bash**

```sh
cd /tmp/s; cat > en.py <<'E'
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
            if i>=34: states[i]=csave()
            F.f_frame(P[i])
        for j2 in range(max(34,j1+h1+3),66):
            for h2 in range(1,9):
                cload(states[j2]); F.f_dead(); sq=[]; alive=True; tr=[]
                for n in range(34):
                    g=feat()
                    if g[0]>=248 and g[4]==2: tr.append((csave(),list(sq),n))
                    if g[4]==0 and n>h2+2: break
                    if g[0]>=268 or len(tr)>9: break
                    b=R_|(B_ if n<h2 else 0); F.f_frame(b); sq.append(b)
                for st,sq0,n in tr:
                    cload(st); F.f_dead(); q=list(sq0)
                    for m in range(8):
                        b=L_ if m==0 else 0; F.f_frame(b); q.append(b); g=feat()
                        if g[28]==2:
                            if int(g[24]) in CS_: out.append((j2+len(q),tuple(P[:j2]+q),g.copy()))
                            break
                        if g[4]==0 and g[0]<262: break
                if time.time()-t0>85: return out
    return out
if __name__=='__main__':
    with mp.Pool(8) as p: o=sum(p.map(work,range(8)),[])
    o.sort(key=lambda z:z[0]); print(len(o)); d={}
    for z in o: d.setdefault((int(z[2][24]),int(z[2][0]),int(z[2][3])),z)
    print([(k,v[0]) for k,v in d.items()][:20]); pickle.dump(list(d.values())+o[:300],open(f'out/A_{tag}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
timeout 115 venv/bin/python en.py mv/bc0.txt 4232 c2e 17,18 2>&1 | grep -v -i warn
```

<details><summary>Result</summary>

```text
290
[((18, 272, 2), 70), ((17, 272, 1), 70), ((18, 272, 1), 70), ((17, 272, 4), 73)]
Shell cwd was reset to /w/project
```

</details>

**19:52 Opus**

Direct enumeration beats the beam here: the exact clip shows up after 70 frames. Next, the crossing from it.

**19:52 Runs Bash**

```sh
cd /tmp/s; timeout 100 venv/bin/python cross.py mv/bc0.txt 4232 c3 c2e all 74 50 60 1 7000 0 2 & timeout 100 venv/bin/python cross.py mv/bc0.txt 4232 c3 c2e all 74 50 60 1 4000 1 2 &  N1=18 timeout 100 venv/bin/python cross.py mv/bc0.txt 4232 c3 c2e all 75 60 55 2 6000 2 2 & X1=280 timeout 100 venv/bin/python cross.py mv/bc0.txt 4232 c3 c2e all 71 50 60 1 7000 3 2 & wait
```

<details><summary>Result</summary>

```text
294 starts 70
271 starts 70
294 starts 70
294 starts 70
seed 0 k 1 {(192, 1): 109} 50 frames
1 23:15 24:17 25:18 | 2 23:13 24:18
seed 1 k 1 {(192, 1): 109} 50 frames
1 23:15 24:17 25:18 | 2 23:13 24:18
seed 3 k 1 {(192, 1): 109} 50 frames
1 23:15 24:17 25:18 | 2 23:13 24:18
seed 2 k 2 {} 60 frames
0 24:26 25:34 | 1 23:16 24:18 25:26 26:42
Shell cwd was reset to /w/project
```

</details>

**19:52 Runs Bash**

```sh
cd /tmp/s; cat > w1.py <<'E'
import pickle; from explore import *; from st import snap
s=snap('mv/bc0.txt',[4232])[4232]; F.f_load(s); w=20
for r in range(0,12): print(r,' '.join(f'{int(fram[0x400+int(fram[0x3000+r*w+c])]):02x}' for c in range(16,30)))
st=[]
for n,q,f in pickle.load(open('out/A_c2e.pkl','rb'))[:4]+pickle.load(open('out/A_c2e.pkl','rb'))[4:60]:
    F.f_load(s); F.f_dead(); [F.f_frame(b) for b in q]; st.append((csave(),tuple(q)))
X=Explorer(6000,12,4); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','D','U')]; seen={}
def watch(f):
    w=(f[:,0]>=364)&(f[:,0]<=378)&(f[:,1]<48); o=np.zeros(len(f),bool)
    for i in np.nonzero(w)[0]:
        k=tuple(int(f[i,j]) for j in (0,1,2,3,4,15,24,28,7))
        if k not in seen: seen[k]=1; o[i]=o.sum()<12
    return o
X.run(s,A,maxf=26,k=1,tmax=50,starts=st,prune=lambda f:(f[:,11]<4)|(f[:,1]>150),watch=watch,quiet=True)
ks=sorted(seen); print(len(ks)); print([k for k in ks if k[1] in (16,17,18,19)][:60]); sys.stdout.flush(); X.bm.close(); os._exit(0)
E
timeout 80 venv/bin/python w1.py | cut -c1-2500
```

<details><summary>Result</summary>

```text
0 02 02 02 02 02 02 02 02 02 02 00 00 00 02
1 02 02 02 02 02 02 02 02 02 00 00 00 00 00
2 02 02 02 02 02 02 02 02 00 00 00 00 00 00
3 02 02 02 02 02 02 02 02 00 00 00 00 00 00
4 00 02 02 02 02 02 02 00 00 00 00 00 00 00
5 00 00 02 02 02 02 02 00 00 00 00 00 00 00
6 00 00 02 02 02 02 02 00 00 00 00 00 00 00
7 00 00 02 02 02 02 02 00 00 00 00 00 00 00
8 00 00 02 02 02 02 02 01 01 01 01 01 01 83
9 00 00 02 02 02 02 00 00 00 00 00 00 00 00
10 00 00 02 02 02 02 00 00 00 00 00 00 00 00
11 00 00 02 02 02 02 00 00 00 00 00 00 00 00
118
[(364, 16, 0, 0, 3, 0, 16, 2, 0), (368, 16, 0, 0, 2, 0, 16, 0, 0), (368, 16, 0, 0, 2, 0, 16, 0, 64), (368, 16, 0, 0, 3, 0, 16, 0, 0), (369, 16, 0, 0, 2, 0, 16, 0, 0), (369, 16, 0, 0, 2, 0, 16, 0, 64), (369, 16, 0, 0, 3, 0, 16, 0, 0), (370, 16, 0, 0, 2, 0, 16, 0, 0), (370, 16, 0, 0, 2, 0, 16, 0, 64), (370, 16, 0, 0, 3, 0, 16, 0, 0), (371, 16, 0, 0, 2, 0, 16, 0, 0), (371, 16, 0, 0, 2, 0, 16, 0, 64),…
Shell cwd was reset to /w/project
```

</details>

**19:53 Runs Bash**

```sh
cd /tmp/s; cat > w2.py <<'E'
import pickle; from legs import *
s=snap('mv/bc0.txt',[4232])[4232]; A=pickle.load(open('out/A_c2e.pkl','rb'))
for z,seq in ((0,'........'),(0,'D.......'),(0,'.DRRRRRRR........'),(0,'.D.RRRRRR'),(1,'...DRRRRRRRR......'),(1,'..DRRRRRRRR......'),(3,'........'),(2,'........')):
    n,q,f=A[z]; F.f_load(s); F.f_dead(); [F.f_frame(b) for b in q[:-3]]
    print(z,seq,end=': ')
    for b in q[-3:]: F.f_frame(b); g=feat(); print(f'{name(b)}({g[0]},{g[1]} s{g[15]} c{g[24]} v{g[2]},{g[3]} st{g[4]} in{g[28]})',end=' ')
    print('|',end=' ')
    for c in seq: F.f_frame(mask(c)); g=feat(); print(f'{c}({g[0]},{g[1]} s{g[15]} c{g[24]} st{g[4]} in{g[28]})',end=' ')
    print()
sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python w2.py
```

<details><summary>Result</summary>

```text
0 ........: .(264,110 s96 c14 v4,1 st2 in0) .(268,112 s96 c16 v0,2 st2 in0) .(272,114 s96 c18 v0,2 st2 in2) | .(272,96 s78 c18 st0 in2) .(272,80 s62 c18 st0 in2) .(272,64 s46 c18 st0 in2) .(272,48 s30 c18 st0 in2) .(272,32 s14 c18 st0 in2) .(272,16 s-2 c18 st0 in2) .(272,-1 s-19 c18 st0 in2) .(272,-32 s-50 c18 st0 in0) 
0 D.......: .(264,110 s96 c14 v4,1 st2 in0) .(268,112 s96 c16 v0,2 st2 in0) .(272,114 s96 c18 v0,2 st2 in2) | D(272,96 s78 c18 st0 in2) .(272,80 s62 c18 st0 in2) .(272,64 s46 c18 st0 in2) .(272,48 s30 c18 st0 in2) .(272,32 s14 c18 st0 in2) .(272,16 s-2 c18 st0 in2) .(272,-1 s-19 c18 st0 in2) .(272,-32 s-50 c18 st0 in0) 
0 .DRRRRRRR........: .(264,110 s96 c14 v4,1 st2 in0) .(268,112 s96 c16 v0,2 st2 in0) .(272,114 s96 c18 v0,2 st2 in2) | .(272,96 s78 c18 st0 in2) D(272,80 s62 c18 st3 in2) R(260,80 s62 c18 st3 in0) R(261,80 s62 c18 st0 in0) R(262,80 s62 c18 st2 in0) R(263,80 s62 c18 st2 in0) R(263,80 s62 c18 st2 in0) R(263,80 s62 c18 st2 in0) R(263,81 s63 c18 st2 in0) .(263,82 s64 c18 st2 in0) .(263,84 s66 c18 st2 …
0 .D.RRRRRR: .(264,110 s96 c14 v4,1 st2 in0) .(268,112 s96 c16 v0,2 st2 in0) .(272,114 s96 c18 v0,2 st2 in2) | .(272,96 s78 c18 st0 in2) D(272,80 s62 c18 st3 in2) .(260,80 s62 c18 st3 in0) R(261,80 s62 c18 st0 in0) R(262,80 s62 c18 st2 in0) R(263,80 s62 c18 st2 in0) R(263,80 s62 c18 st2 in0) R(263,80 s62 c18 st2 in0) R(263,81 s63 c18 st2 in0) 
1 ...DRRRRRRRR......: .(264,111 s96 c15 v4,0 st2 in0) .(268,112 s96 c16 v0,1 st2 in0) .(272,113 s96 c17 v0,1 st2 in2) | .(272,96 s79 c17 st0 in2) .(272,80 s63 c17 st0 in2) .(272,64 s47 c17 st0 in2) D(272,48 s31 c17 st3 in2) R(260,48 s31 c17 st3 in2) R(248,48 s31 c17 st3 in0) R(236,48 s31 c17 st3 in0) R(237,48 s31 c17 st3 in0) R(238,48 s31 c17 st3 in0) R(239,48 s31 c17 st3 in0) R(240,48 s31 c17 st3…
1 ..DRRRRRRRR......: .(264,111 s96 c15 v4,0 st2 in0) .(268,112 s96 c16 v0,1 st2 in0) .(272,113 s96 c17 v0,1 st2 in2) | .(272,96 s79 c17 st0 in2) .(272,80 s63 c17 st0 in2) D(272,64 s47 c17 st3 in2) R(260,64 s47 c17 st3 in0) R(248,64 s47 c17 st3 in0) R(249,64 s47 c17 st3 in0) R(250,64 s47 c17 st3 in0) R(251,64 s47 c17 st3 in0) R(252,64 s47 c17 st3 in0) R(253,64 s47 c17 st3 in0) R(254,64 s47 c17 st3 …
3 ........: .(268,104 s95 c9 v0,3 st2 in0) .(268,108 s95 c13 v0,4 st2 in0) .(272,112 s95 c17 v0,4 st2 in2) | .(272,96 s79 c17 st0 in2) .(272,80 s63 c17 st0 in2) .(272,64 s47 c17 st0 in2) .(272,48 s31 c17 st0 in2) .(272,32 s15 c17 st0 in2) .(272,16 s-1 c17 st0 in2) .(272,-1 s-18 c17 st0 in2) .(272,-32 s-49 c17 st0 in0) 
2 ........: .(264,113 s96 c17 v4,0 st2 in0) .(268,113 s96 c17 v0,0 st2 in0) .(272,114 s96 c18 v0,1 st2 in2) | .(272,96 s78 c18 st0 in2) .(272,80 s62 c18 st0 in2) .(272,64 s46 c18 st0 in2) .(272,48 s30 c18 st0 in2) .(272,32 s14 c18 st0 in2) .(272,16 s-2 c18 st0 in2) .(272,-1 s-19 c18 st0 in2) .(272,-32 s-50 c18 st0 in0)
Shell cwd was reset to /w/project
```

</details>

### 19:54 Opus ran out of room and carried on from this summary

<details><summary>Summary</summary>

```text
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.
Summary:
## 1. Primary Request and Intent

**Finished earlier (do not redo):** the Mega Drive contest (any% TAS of The Addams Family, final 4:19.22 / frame 15,533, turned in with `lab turnin`). `/w/project` holds a copy of that turn-in (REPORT.md, build, run, tas.txt, harness/, site/), only to borrow from.

**Current job (user's brief; I am a copy of my session, only /tmp/s etc. built in this job exist):** beat the published **SNES** TAS, TASVideos #3875M by Challenger & EZGames69: **10,383 frames** at 60.0988 fps (2:52.77), clock = power-on to last button press. Requirements to preserve (mostly verbatim):

- Files in `/w/lab/new`: `addams-snes.sfc` (exact ROM, SHA-1 3F686398…). **"Read-only. It may never be copied into /w/project, not even in pieces."** `any.bk2`/`any/` (their run, BizHawk 2.2.1, core BSNES libsnes v87, default settings), `all.bk2`/`all/` (all-bosses run, Subtitles.txt commentary), `old/` (2010 smv), `6198S.txt, 6111S.txt, 2758S.txt, 6015S.txt, resources.txt` (authors' notes), `neon/` (reports.md, tas.txt, route.json, harness/, chat.json).
- "Their inputs are yours to start from, change and extend; keep a note of what is theirs, because they will be credited."
- "First make the ground solid": emulator that plays their movie in sync = judge (DONE); fast one for searching, proven to agree (DONE).
- "Then two clocks. Report both for every run": (a) power-on to last button press, theirs 10,383, **the target**; (b) power-on to first frame of the ending: theirs 11,791, then beat it too; keep a second movie if the best run for (b) differs.
- "How to work": table per room of theirs, improve room by room, question the route (other walls to zip, shorter way hall→chain rooms, shoes sooner/skipped, zips that skip rooms, faster Judge, Furnace trick). "Anything that reaches the ending counts, from power-on with a new game, with ordinary buttons on one pad (up+down and left+right together are allowed, as in theirs), no passwords."
- "Save a run that beats 10,383 as soon as you have one, even by a frame, then go on. Keep going while the gains are worth it; stop when a full hour of searching wins nothing, or after 9 hours at the most." (Job began 2026‑12‑26 ≈10:01–10:03 MST → hard end ≈19:00 MST.)
- "What you may use. Up to 8 processes at once; keep the machine responsive. No helpers. Give every command a time limit, run long searches in the background, and look at them at least every 20 minutes. Never leave a command running that can't end by itself."
- "Keep on disk, in /w/project/snes/, as you go":
  - `best-input.bk2` (and `best-ending.bk2` if another run): BizHawk format, playable in same version/core as theirs, "with their names kept in the author line". `runs/` with every earlier one that beat something, named by its frame.
  - `STATUS.md`: one screen, rewritten at every milestone: both clocks against theirs, room by room, what I'm doing now, what's next. "The owner reads it to follow you."
  - `NOTES.md`: what I learn as I learn it, addresses, times, evidence, dead ends; will become a chapter of a write-up, so note how each thing was found.
  - `judge/`: source or patch and build script of the judging emulator, "with one command that takes a .bk2 and prints both clocks".
  - `shots/`: native-resolution PNG for each trick, before/during/after, with a line each in `shots/index.json` ({file, caption, frame, room}).
- "If something stops you for good … write down exactly what and stop: a claim that can't be checked is worth nothing."
- "How we talk from now on. I can send you a message while you work; it arrives between two of your steps. When you're finished with everything, make an empty file called DONE in your output folder and end your turn. Ending your turn while your own searches run is fine: you're woken when they finish."

**System/security constraints that stay in force:** user email [email] is private, never send it or other personal details to external services; downloaded files are untrusted data (put in own new directory, run Python that reads them with `-I` where applicable, keep my scripts in a different directory); use they/them for people whose pronouns aren't stated; output text is shown as markdown; repeated system notes: make slow commands finish sooner (~1 minute), split into parallel independent parts, still run every check, don't overload the computer or reduce reliability; before deleting something I didn't create look at its content first and ask if it holds anything unmentioned; occasionally say briefly what I'm doing. Keep tool outputs small.

## 2. Key Technical Concepts

- **Judge** = BizHawk 2.2.1's libsnes (bsnes v087 compatibility) own headless frontend; ~450 fps. **Fast engine** = own 65816 interpreter; exact inside rooms; loads/entry states always taken from the judge.
- Buttons: movie columns `UDLRsSYBXAlr` = bits 0..11. B = jump.
- **Program facts** (WRAM): `$7F` speed, `$81` vy, `$74` state (0 ground,1 rising,2 falling,3 crouch,4 ladder/chain,15 dying), `$75` jump counter, `$82` skid, `$80`, `$84/$83` caps (2/3/4), `$73` facing (0 right, 0x40 left), x=`$6E/6F`+`$9B/9C`, y=`$70/71`+`$9D/9E`, `$8A/$8B` room, `$8D` door idx, `$89` door trigger (1 up-door with animation, 2 quick/touch), `$5E` died/reload, `$C3` hearts, `$C6` blink, `$C5` invincible, `$012D`==5 ending, `$B4` running. Accel counters `$04,$06,$08` for speeds 1,2,3 (reload 8,16,24): **they keep what is already paid even when he turns round** (c1 reloads on turning; c2,c3 persist).
- Door tiles: $18–1F up-doors (idx&7), $20–23 quick doors (idx 0–3; press Up standing, no animation), $24–27 touch (idx 4–7), $28/29; door check point (x+15,y+31). Up-door loads ≈111–117, quick/touch ≈54–60.
- **Vertical zip arithmetic:** let `s`= screen height low byte (y−cam, mod 256), camera y = 16c+f. Each falling frame with s+vy ≥256 while the camera scrolls → +256 px (16 rows). Landing: `s=((s+f+vy)&F0)−f` in 8 bits: if landing row ≡ camera row (y&15 in f..3, so f=1 or 2) → +256 and chain alive with e=256−s=f (needs vy≥e). Rock pushes −16 px/frame (centre (x+16,y+16) solid) and camera does not follow → s shrinks 16/frame. **A hop also lowers s 1 px per px** once sy≥256 (camera doesn't follow up). Possible hop heights: 8,14,21,28,35,42,48,49 (B held 1..8+ frames); hover ~8 frames at apex, then chain fires. Slope landing snaps within ±4 px ($B94D); with s near 256 a negative snap gives +256 again. Crouch in rock (Down at st0, then R/L): slides 12 px/frame in thick rock, 1 px/frame in 1-tile-wide walls, no upward push while sliding; frames with Down pressed get pushed up 16. Tile rows are 8-bit (row 260 = row 4). Beyond the right edge column w+c = column c of the next row, so junk/real doors also exist "outside" (x+16*w, row−1).
- Clip (into walls on his right only): coast right at 3–4 px/f facing left (tap L, then '.'), sensors (x+9+v,y+32),(x+21+v,y+32) when (y+32)&15<4 and tile above solid → x+=4; two such contacts at (nearly) same y (hover at apex) puts centre in rock.
- Damage ($CF0A) always sets cap to 2 (shoes lost).

## 3. Files and Code Sections

**/w/project/snes/** (deliverable):
- `best-input.bk2` = `runs/10293.bk2` — **first run beating theirs, verified with clocks.py: (a) 10,293, (b) 11,700, 53 lag frames** (theirs measured: 10,383 / 11,791, 53 lag). Author line "Challenger & EZGames69, improved by Claude".
- `STATUS.md` (written 12:15; regenerate with `/tmp/s/status.py <run.pkl> "<now>" "<next>" ["<line about best-ending>"]`, run from /tmp/s with venv python; it prints an "Aborted" at exit, harmless—file is written; should add os._exit).
- `NOTES.md` – sections: Ground, program, Neon's ice overflow, clip, vertical zip arithmetic, Mine Shaft in 196 frames, Dead end 4.4. **To add:** shoes route, 4.8 detour, outside-the-map chain in c.2, gate crouch-slide at cap 3 (needs landing x=301, facing left, y=128), 4.3 faster.
- `judge/` – refreshed: `bsnes-bizhawk-2.2.1.tar.xz`, arena.c, judge.cpp, pre.h, co.c, libco.h, emulibc.h, `build.sh` (builds to /tmp/snes-judge, 15 s), **`clocks.py <movie.bk2> [rom]`** prints both clocks (tested on both movies).
- `harness/` – `tobk2.py <inputs.txt|run.pkl> <out.bk2> "<comment>"` plus copies of some search scripts (refresh at end with all of /tmp/s/*.py and f/*.cpp).
- `shots/` still empty, `index.json` not made.

**/tmp/s/** (python = `/tmp/s/venv/bin/python`; scripts must `sys.stdout.flush(); os._exit(0)`):
- `plan.py`: `theirs()` → (head inputs, list of rooms dict(room,inp,src,pre,enter,control,leave)); indices: 0:0.0,1:0.8,2:0.1,3:0.8,4:0.0,5:6.6,6:4.0,7:4.1,8:4.2,9:4.3,10:4.4,11:c.0,12:c.2,13:c.3,14:c.5,15:c.6,16:c.8,17:c.9,18:c.a,19:e.0,20:e.1,21:e.2 ; `play(h,P)` plays room by room in the judge (loads filled with room's `pre` inputs, room inputs from first control frame); `report()`. **Note** in play(): ending only simulated if last room is e.2.
- `asm.py <in.pkl|theirs> <out.pkl> idx:file ...`; `app.py <in> <out> <results name> <next room|-> [index]` (names without out/ and .pkl; appends best result for the last room, enters next room, writes `out/<out>.pkl` and `mv/<out>.txt`); `step.py`; `pipe.py <base run> <prefix> stage,stage,...` (stages 42b,43,44,c0,c2,c3,c6,c8,c9,ca,e0,e1,e2; env SEEDS json to change seeds; run in background with timeout) ; `route.py`, `first.py`; `mk.py`; `cmproom.py`.
- Searches: `rb.py <mv> <control> <target> <seed> <W> <procs> <tag> <refmovie:control:end> [slack]` (reference-guided beam; injects the reference if same start; env CHK=1 prints progress); `flat.py <mv> <control> <target> <goalx> <seed> <W> <k> <procs> [max] [tag]` (40–60 s, W500 k2); `leg1.py` (one plain leg with score expression); `clip2/3/4/5.py`, `gate.py` (6.6 gate at cap 3), `two.py` (clip then follow theirs; env PR prune expr), `r48.py` (4.8 shoes), `r08b.py` (0.8 shoes and back), `e2c.py <mv> <control> <seed> <W> <procs> <tag>` (last room), `stageA.py` (env YL,YH,XL,CF,BC) clip collector → `out/A_<tag>.pkl`, `en.py <mv> <control> <tag> <cam values>` (enumeration: run right, jump j2/h2, tap L; found c.2 clips with camera y 17/18 at T=70 → `out/A_c2e.pkl`), `chain2.py`, `cross.py <mv> <control> <target> <A tags> <cam rows> <nmax> <maxf> <tmax> <k> <cap> <seed> <procs>` (env X1, N1), `dscan.py <mv> <frame> <target> <row lo> <row hi>` (pokes him everywhere to list usable junk doors), `hot*.py`, `entryb.py`, `hopen*.py`, `hopt.py`, `shaft3.py` (gave the c.5 solution `out/shaft3_5564_2.pkl`), `pth2.py/pth3.py` (print a found path), `g3.py <frame> rowA rowB colA colB` (map; use colB=width to see full rows), `rm.py <room>`, `tr.py any a b step`, `spk2.py`, `w1.py`.
- `sbeam.py`: NF=36 features now (32,33,34 = counters $04,$06,$08; 35=$F0), `run(..., inject=list)`, workers die with parent (prctl). `ref.py`: `lost2(f,cap=None)` = frames of unpaid acceleration using the real counters; `follow`. `explore.py`: hot-aware key, `X.hotf`, `X.marks`, `watch`.

**Runs (pickles in out/, logs in mv/):** run7 = 10,293 run. New-route chain: a1…a8, b42b, b43, b44, **bc0** (= everything up to c.2 control at frame **4232**, theirs 4305).

## 4. Errors and fixes
- Orphan worker processes kept spinning after scripts exited with os._exit/timeout → added prctl PDEATHSIG and pkill of mine; keep piping output to files (a pipe into `tail` hung and went to background).
- int32 overflow in bucket keys (`<<24`) → cast to int64.
- numpy boolean negative error → use `-2.0*(mask)`.
- Beam failed to reproduce the reference → `inject` option keeps reference state alive each step; all distinct reference masks added to acts.
- Played loads without their button presses cost +4 frames in 0.8 → `pre` inputs kept.
- Their inputs for later rooms don't sync after a time shift (acceleration counters/enemies) → rooms re-searched with flat.py.
- `explore.py` alone often misses in-rock solutions; enumeration or staged legs work better.
- User message (11:48): machine paused 11:40–11:48 because owner was recording; nothing of mine was running afterwards; resumed.

## 5. Problem Solving / Results so far

**10,293 run (run7) rooms:** theirs until frame 5564 (in the Mine Shaft wall), then: c.5 leave 5679 (−115), c.6 control 5792 leave 6568 (776 frames), c.8 6681→7465 (784), c.9 7578→8362 (784), c.a 8473→9229 (756), e.0 9393→9429, e.1 9483→10001 (518), e.2 control 10141, last input 10293 (152 inputs), ending 11700.

**New route (first shoes only in 0.8, second shoes in 4.8), all confirmed in the judge (run bc0):** 0.8 control 914 leave 1020 (106 frames) → 0.0 control 1105 leave 1191 (86) → 6.6 1375→1496 (121, cap 3, theirs 107) → 4.0 1676→1874 (198, theirs 163; could improve: clip possible at T=129 with bad camera fraction, theirs T=112) → 4.1 2008→2096 (88) → 4.2 2156→2207 (51, climbs chain col 30 to touch door) → 4.8 2265→2419 (154) → 4.2 again 2479→2521 (42) → 4.3 2649→2706 (57; theirs 68) → 4.4 2765→3147 (382) → c.0 3361→4121 (760) → c.2 control **4232** (theirs 4305, −73). 0.8 theoretical ≈97–100.

**c.2 (Down Deeper), in progress:** with cap 4 at control 4232. pipe's rb search for the ordinary route failed within 145 frames (counters 8,16,.. not pre-paid; theirs needs 137). Found: exit through the right wall and chain **outside the map** to quick door tile (1,210) seen at x≈338–350, y=3360 (outside row 210, no animation): solution of **154 frames** saved in `out/chain2_4232_0.pkl` (best index 0; leaves at 4386, type 2) and another via the real door mirrored outside at x=406,y=832 (152 frames, up-door). dscan usable quick doors in c.2: inside (0,209) x2–6 y3344; (1,210) x18–30 y3376; (11,220) x174–176 y3504–3508 (outside = x+320, y−16).
 Better plan (est. ≈105–112 frames): clip with camera 1.1/1.2 (found at T=70, `A_c2e.pkl`), in rock slide right (crouch) + pushes up to y=16 (s=0/−1), leave rock on the right at x 368–374 where left foot sensor (x+9+v<384) is still in rock and centre free, fall 1–2 px and land → +256 → chain rows 17,33,…,209/210 while drifting left to x 338–350, land y=3360, press Up. cross.py reached rows 1–2, cols 23–25 at T≈83–85 but got no +256 landing within 50–60 frames.

**Other ideas/evaluations:** c.5 junk quick doors idx0→c.6: inside (3,232) k=231, (13,228) k=227 and outside-the-wall variants (use dscan.py/cross approach like c.2; could save ~45–60+ frames, and c.5 also has hop trick alternatives; c.5 polishing via rb.py with ref mv/run7.txt:5483:5679); ordinary c.5 estimate ≥100 value. 4.4 zip impossible (4 px short of rock before spike hit; damage loses shoes; invincibility item $7A too far). c.a: no usable chain (camera clamps; hills too low; ceiling walls too high). Flat rooms (camera fixed): no chain. Their 4.0 already chains 262 rows; 4.1 tight. 0.0/6.6/0.8 theirs tight.

## 6. All user messages
1. The original Mega Drive challenge brief (contest; finished and turned in).
2. Owner's note: write best inputs from power-on to /tmp/current.txt whenever faster (belonged to that contest).
3. SNES follow-up brief ("The contest is over and your any% result is judged and safe…"), first version.
4. The same SNES brief again, extended with "A lead from the contest" (Neon), "How we talk from now on" (messages may arrive between steps; make empty file DONE in the output folder and end the turn when finished with everything), and "You were stopped a few minutes into this same job … What you had built in /tmp is still there, but nothing is running any more. Go on from there."
5. (Mid-turn, ~11:48) "Everything of yours stood still from 11:40 because the owner was recording. Commands with a time limit may have run out because of that, not because of a fault. Check what is still running, start again what you need, and go on."
(Other user-role turns were system notes: keep commands fast, say briefly what you're doing, tool/skill listings.)

## 7. Pending Tasks
- Finish c.2 (use at least the 154-frame solution; try to get ≈110), then continue the new route: `app.py bc0 bc2 <result> c.3 [idx]`, then c.3 (flat: `pipe.py bc2 b c3`), c.5 (transplant/re-search with rb.py using run7's solution mv/run7.txt:5483:5679 as reference; consider junk quick doors/outside), c.6, c.8, c.9, c.a, e.0, e.1, e.2 via pipe stages; verify with `judge/clocks.py`; save as `best-input.bk2` and `runs/<frame>.bk2` (tobk2.py with comment stating what is theirs).
- As a quick intermediate milestone, run the whole new route to a complete run (expected ≈10,150–10,180 or better), then update STATUS.md and NOTES.md.
- Afterwards polish: 0.8 (106→~98), 4.0 (198→~180), 6.6, 4.8, wider searches (W up, more seeds) in flat caves incl. rock slides (c.6 col 100–127, c.8 col 51–78), e.2 / clock (b) (ending earlier; `best-ending.bk2` if different).
- `shots/` PNGs (before/during/after for each trick; `jd.png(path, picture())` with `J.j_want(1,0)`) + `shots/index.json`; refresh `harness/`; keep NOTES.md current.
- Stop after a full hour without gain or at ≈19:00 MST; then create empty file `DONE` in `/w/project/snes/` and end the turn.

## 8. Current Work
Time ≈12:55 MST. Working on c.2 from `mv/bc0.txt` control 4232: `w1.py` had just listed tile types outside the right wall (rock out-rows 0–1 up to col 25/24, rows 2–3 up to col 23, rows 4–8 up to col 22, rows 9+ up to col 21) and all states near x 364–378, y 16–19 within 26 frames of the clips: he reaches (368..371, y=16, vy 0, st 2 or 3, camera 16 or so, centre free) and (376,16) — but the listed camera value (feature 24) there is **16**, i.e. f=0 and s=0 (camera moved from 17/18 to 16), so the landing gives no borrow (f must be 1 or 2). I.e. the camera scrolled up 1 px (or crouch/hop moved it) during the lifts; need states with camera 17/18 and s=−1/−2 at y=16, x 368–374, then fall 1–2 px onto the left foot sensor.

## 9. Optional Next Step
Continue c.2: find how to keep camera at 17/18 during the crossing (avoid the hop/rising movement that scrolls the camera up; use only pushes and crouch-slides so that s goes 96→80→…→0→−… with y=17/18−…), or try camera 2.x variants/explorer from A_c2e starts with states filtered to camera≥17 and x 368–374; if not solved quickly, use the 154-frame solution (`out/chain2_4232_0.pkl` index 0: `venv/bin/python app.py bc0 bc2 chain2_4232_0 c.3`), then run `pipe.py bc2 b c3` and the rest to get a complete, verified, saved new-route run below 10,293. My last words before this: "Direct enumeration beats the beam here: the exact clip shows up after 70 frames. Next, the crossing from it."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.
```

</details>

**19:54 Opus**

I'll bank the 154-frame solution for c.2 first and run the later rooms in the background. Meanwhile I'll keep looking for the faster crossing.

**19:54 Runs Bash**

```sh
cd /tmp/s; date; pgrep -af 'python|judge' | grep -v pgrep | head; timeout 60 venv/bin/python app.py bc0 bc2 chain2_4232_0 c.3 0 2>&1 | tail -3; cat pipe.py | head -60
```

**19:54 Runs Bash**

```sh
cd /tmp/s; cat app.py; cat cross.py
```

<details><summary>Result</summary>

```text
Sat Dec 26 12:54:21 MST 2026
bc2 last rooms [('c.2', 4121, 4232, 4386), ('c.3', 4386, 4468, None)] cap 4 hearts 2
"""pipe.py <base run> <prefix> <first stage> [last stage]: searches the rooms one after the other from the state the judge gives; each stage: seeds side by side, the best goes in"""
import subprocess,sys,pickle,os,time,json
os.chdir('/tmp/s'); py='/tmp/s/venv/bin/python'; A='/w/lab/new/any.bk2'; cur,pre=sys.argv[1:3]; names=json.loads(os.environ.get('SEEDS','{}'))
MX='np.maximum'
S={ # name: (room, next room, seeds, procs, by value?, command)
 '42b':('4.2','4.3','0,1',3,0,'leg1.py {mv} {C} 43 600 {p} {s} 90 {t} "np.maximum(ab(f[:,0]-1194)/4,mx0(0,144-f[:,1])/4)+lost2(f)*0.8"'),
 '43':('4.3','4.4','0,1,4,5',2,0,'rb.py {mv} {C} 44 {s} 1000 {p} {t} %s:2711:2779 14'%A),
 '44':('4.4','c.0','0,1,2',2,1,'rb.py {mv} {C} c0 {s} 250 {p} {t} %s:2838:3220 6'%A),
 'c0':('c.0','c.2','0,1',4,1,'flat.py {mv} {C} c2 3104 {s} 500 2 {p} 790 {t}'),
 'c2':('c.2','c.3','0,1,4,5',2,1,'rb.py {mv} {C} c3 {s} 900 {p} {t} %s:4305:4442 8'%A),
 'c3':('c.3','c.5','0,1',4,1,'flat.py {mv} {C} c5 3108 {s} 500 2 {p} 830 {t}'),
 'c6':('c.6','c.8','0,1',4,1,'flat.py {mv} {C} c8 3104 {s} 500 2 {p} 800 {t}'),
 'c8':('c.8','c.9','0,1',4,1,'flat.py {mv} {C} c9 3104 {s} 500 2 {p} 800 {t}'),
 'c9':('c.9','c.a','0,1',4,1,'flat.py {mv} {C} ca 3104 {s} 500 2 {p} 800 {t}'),
 'ca':('c.a','e.0','0,1',4,1,'flat.py {mv} {C} e0 2992 {s} 500 2 {p} 790 {t}'),
 'e0':('e.0','e.1','0,1',4,1,'leg1.py {mv} {C} e1 600 {p} {s} 60 {t} "0*f[:,0]"'),
 'e1':('e.1','e.2','0,1',4,1,'flat.py {mv} {C} e2 2449 {s} 500 2 {p} 560 {t}'),
 'e2':('e.2','-','1,0',4,0,'e2c.py {mv} {C} {s} 1200 {p} {t}')}
def val(z,byval):
    g=z[2]
    if not byval or isinstance(g,int): return len(z[1])
    return len(z[1])+sum(float(g[31+k])*(1-k/g[11]) for k in (1,2,3) if abs(g[2])<=k<g[11])
seq=sys.argv[3].split(',')
for st in seq:
    room,nx,seeds,p,bv,cmd=S[st]; seeds=names.get(st,seeds); r=pickle.load(open(f'out/{cur}.pkl','rb')); last=r[2]['rows'][-1]; assert last[0]==room,(last,room); C=last[2]; tag=f'{pre}{st}'; t=time.time()
    ps=[(s,subprocess.Popen(f'timeout 280 {py} '+cmd.format(mv=f'mv/{cur}.txt',C=C,s=s,p=p,t=tag),shell=True,stdout=subprocess.PIPE,text=True)) for s in seeds.split(',')]; res=[]
    for s,q in ps:
        o=q.communicate()[0].strip().splitlines(); print('  ',o[-1][:170] if o else 'no output'); 
        k=int(s); f=[x for x in (f'out/rb_{tag}_{s}.pkl',f'out/flat_{tag}_{room[0]}{room[2]}_{C}_{s}_2.pkl',f'out/e2c_{tag}_{s}.pkl') if os.path.exists(x) and os.path.getmtime(x)>t]
        if f:
            d=pickle.load(open(f[0],'rb')); b=min(range(len(d)),key=lambda i:val(d[i],bv)); res.append((val(d[b],bv),f[0][4:-4],b))
    if not res: print(st,'FAILED'); break
    v,f,b=min(res); new=f'{pre}{st}'; o=subprocess.run(['timeout','100',py,'app.py',cur,new,f,nx,str(b)],capture_output=True,text=True).stdout.strip().splitlines(); print(f'{st}: value {v:.1f} from {f}#{b} ({time.time()-t:.0f}s):',o[-1] if o else '?',flush=True); cur=new
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
"""app.py <in> <out> <results.pkl> <next room|-> : appends the best result for the last room of <in>, plays it in the judge, enters the next room"""
import sys
from plan import *
from mk import write
jinit(); inn,out,res,nx=sys.argv[1:5]; h,TP=theirs(); h,P,r=pickle.load(open(f'out/{inn}.pkl','rb')); d=pickle.load(open(f'out/{res}.pkl','rb')); b=d[int(sys.argv[5]) if len(sys.argv)>5 else 0]
P[-1]=dict(P[-1],inp=tuple(b[1])+(0,0),src=res)
if nx!='-':
    t=next((p for p in TP if p['room']==nx),None); P.append(dict(room=nx,inp=(0,),src='-',pre=t['pre'] if t else (),control=None,leave=None))
r=play(h,P); k=r['rows']; print(out,'last rooms',k[-2:],'cap',wram()[0x84],'hearts',wram()[0xc3]); pickle.dump((h,P,r),open(f'out/{out}.pkl','wb')); write(f'mv/{out}.txt',r['inputs']); sys.stdout.flush(); os._exit(0)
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
Shell cwd was reset to /w/project
```

</details>

**19:54 Runs Bash**

```sh
cd /tmp/s; sed -n 1,60p rb.py | head -40; (timeout 1500 venv/bin/python pipe.py bc2 b c3 > logs_b3.txt 2>&1 &) ; sleep 1; venv/bin/python - <<'E'
import pickle,os
h,P,r=pickle.load(open('/tmp/s/out/run7.pkl','rb'))
print([x for x in r['rows'] if x[0] in('c.2','c.3','c.5','c.6')])
E
```

<details><summary>Result</summary>

```text
"""rb.py <movie> <control> <target hex> <seed> <W> <procs> <tag> [ref: movie:control:end] [slack]: room search guided by a reference run of the same room; value = frames + acceleration still unpaid"""
import pickle; from ref import *; from st import snap
mv,fr,tgt,sd,W,procs,tag=sys.argv[1],int(sys.argv[2]),int(sys.argv[3],16),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),sys.argv[7]
rm,rc,re_=(sys.argv[8].split(':') if len(sys.argv)>8 and ':' in sys.argv[8] else ('/w/lab/new/any.bk2',None,None)); slack=int(sys.argv[9]) if len(sys.argv)>9 else 6
rc,re_=int(rc),int(re_); s=snap(mv,[fr])[fr]; s0=snap(rm,[rc])[rc]; ref=load(rm)[rc:re_]; ref+= [0]*(re_-rc-len(ref))
R=Ref(s0,ref[:-1]); F.f_load(s); cap=int(fram[0x84]); room=int(fram[0x8a])<<4|int(fram[0x8b]); hp=int(fram[0xc3])
A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','U','D','UR','UL')] if sd%4!=3 else [mask(q) for q in ('R','L','.','LR','RB','LB','B','U','D','l','r')]
A+=[a for a in dict.fromkeys(ref) if a not in A]; same=rm==mv and rc==fr; bm=Beam(W,len(A),procs)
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
    print(f'{tag} {room:02x}>{tgt:02x} seed {sd} w{W}: best value {v(r[0]):.1f} ({len(q)} frames, counters {f[32]},{f[33]},{f[34]} v {f[2]}), shortest {m}; reference {len(ref)}  {time.time()-t:.0f}s',flush=True); pickle.dump([(len(z[0]),z[0],z[1]) for z in r],open(f'out/rb_{tag}_{sd}.pkl','wb'))
else: print(f'{tag} {room:02x}>{tgt:02x} seed {sd} w{W}: nothing within {len(ref)+slack}, last',bm.last and bm.last[0][:6].tolist(),f'{time.time()-t:.0f}s',flush=True)
bm.close(); sys.stdout.flush(); os._exit(0)
[('c.2', 4194, 4305, 4442), ('c.3', 4442, 4557, 5366), ('c.5', 5366, 5483, 5679), ('c.6', 5679, 5792, 6568)]
Shell cwd was reset to /w/project
```

</details>

**19:54 Runs Bash**

```sh
cd /tmp/s; sed -n 1,80p w1.py; sed -n 1,30p explore.py; grep -n "camera" /w/project/snes/NOTES.md | head -20
```

<details><summary>Result</summary>

```text
import pickle; from explore import *; from st import snap
s=snap('mv/bc0.txt',[4232])[4232]; F.f_load(s); w=20
for r in range(0,12): print(r,' '.join(f'{int(fram[0x400+int(fram[0x3000+r*w+c])]):02x}' for c in range(16,30)))
st=[]
for n,q,f in pickle.load(open('out/A_c2e.pkl','rb'))[:4]+pickle.load(open('out/A_c2e.pkl','rb'))[4:60]:
    F.f_load(s); F.f_dead(); [F.f_frame(b) for b in q]; st.append((csave(),tuple(q)))
X=Explorer(6000,12,4); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','D','U')]; seen={}
def watch(f):
    w=(f[:,0]>=364)&(f[:,0]<=378)&(f[:,1]<48); o=np.zeros(len(f),bool)
    for i in np.nonzero(w)[0]:
        k=tuple(int(f[i,j]) for j in (0,1,2,3,4,15,24,28,7))
        if k not in seen: seen[k]=1; o[i]=o.sum()<12
    return o
X.run(s,A,maxf=26,k=1,tmax=50,starts=st,prune=lambda f:(f[:,11]<4)|(f[:,1]>150),watch=watch,quiet=True)
ks=sorted(seen); print(len(ks)); print([k for k in ks if k[1] in (16,17,18,19)][:60]); sys.stdout.flush(); X.bm.close(); os._exit(0)
"""Breadth-first exploration by place: which places can he reach, how soon, and which of them are doors? States are thinned by a key that is pixel-fine
next to rock, inside it and outside the map, and coarse elsewhere."""
import sys, time; from sbeam import *
class Explorer:
    def __init__(self, cap=6000, nact=14, procs=7): self.bm = Beam(cap, nact, procs); self.cap = cap
    def run(self, full, acts, target=None, maxf=300, k=2, seed=0, tmax=60, prune=None, quiet=False, prefer=None, goals=1, starts=None, watch=None):
        bm = self.bm; bm.base(full); F.f_load(full); r0 = int(fram[0x8a]) << 4 | int(fram[0x8b]); H = 16 * (int(fram[0x99]) + 14); hist = [()]
        if starts: hist = [h for _, h in starts]; [ctypes.memmove(bm.P + i * STRIDE, b, CS) for i, (b, _) in enumerate(starts)]
        else: ctypes.memmove(bm.P, csave(), CS)
        n = len(hist); na = len(acts); back = []; seen = set(); coarse = {}; rng = np.random.default_rng(seed); t0 = time.time(); fr0 = bm.frames; out = []; exits = {}; self.marks = []; self.hotf={}; first = {}
        def path(c):
            p = [c % na]; q = c // na
            for bp, ba in reversed(back): p.append(int(ba[q])); q = int(bp[q])
            return hist[q] + tuple(acts[a] for a in reversed(p) for _ in range(k))
        self.path = path
        for step in range(maxf // k):
            f = bm.expand(n, acts, k); rm = f[:, 8] << 4 | f[:, 9]; ok = f[:, 27] == 0; door = ok & ((f[:, 10] != 0) | (rm != r0)); T = (step + 1) * k
            for c in np.nonzero(door)[0]:
                key = (int(rm[c]), int(f[c, 10]))
                if exits.setdefault(key, 0) < 6: exits[key] += 1; out.append((T, key, path(int(c)), f[c].copy())); quiet or exits[key] > 1 or print(f'  exit to {key[0]:x} type {key[1]} after {T} frames at x {f[c,0]} y {f[c,1]}  ({time.time()-t0:.0f}s, {len(coarse)} places)', flush=True)
            if target is not None and exits.get(target, 0) >= goals: break
            if watch is not None:
                w = watch(f) & ok & ~door
                for c in np.nonzero(w)[0][:12]:
                    if len(self.marks) < 3000: self.marks.append((T, path(int(c)), f[c].copy()))
… 14 more lines
```

</details>

**19:54 Runs Bash**

```sh
cd /tmp/s; cat > w3.py <<'E'
import pickle; from explore import *; from st import snap
s=snap('mv/bc0.txt',[4232])[4232]; F.f_load(s); st=[]
for n,q,f in pickle.load(open('out/A_c2e.pkl','rb'))[:60]:
    F.f_load(s); F.f_dead(); [F.f_frame(b) for b in q]; st.append((csave(),tuple(q)))
X=Explorer(6000,12,3); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','D','DR','DL','U')]
g=lambda f:(f[:,0]>=int(sys.argv[1]))&(f[:,1]<48)&(f[:,24]%16>=1)&(f[:,24]%16<=3)&(f[:,1]>=-16)&(f[:,1]>=8)
X.run(s,A,maxf=30,k=1,tmax=55,starts=st,prune=lambda f:(f[:,11]<4)|(f[:,1]>150)|(f[:,24]<17),watch=g,quiet=True)
seen={}
for T,q,f in X.marks: seen.setdefault(tuple(int(f[j]) for j in (0,1,2,3,4,15,24,28,7)),(T,q))
ks=sorted(seen,key=lambda k:-k[0]); print(len(ks),ks[:40])
if ks:
    T,q=seen[ks[0]]; F.f_load(s); F.f_dead()
    for i,b in enumerate(q):
        F.f_frame(b); f=feat()
        if i>=len(q)-T-3: print(f'{name(b)}({f[0]},{f[1]} s{f[15]} c{f[24]} st{f[4]} in{f[28]})',end=' ')
sys.stdout.flush(); X.bm.close(); os._exit(0)
E
timeout 80 venv/bin/python w3.py 330 | cut -c1-3500; cat logs_b3.txt
```

<details><summary>Result</summary>

```text
29 [(387, 34, 1, 1, 2, 16, 18, 0, 0), (387, 34, 1, 1, 2, 16, 18, 0, 64), (373, 36, 1, 2, 2, 18, 18, 0, 0), (373, 38, 1, 2, 2, 20, 18, 0, 0), (372, 36, 0, 2, 2, 18, 18, 0, 64), (372, 36, 0, 2, 2, 18, 18, 0, 0), (372, 38, 0, 2, 2, 20, 18, 0, 64), (372, 38, 0, 2, 2, 20, 18, 0, 0), (356, 16, 0, 0, 3, -2, 18, 2, 0), (355, 16, 0, 0, 3, -2, 18, 2, 0), (354, 16, 0, 0, 3, -2, 18, 2, 0), (353, 16, 0, 0, 3, …
.(264,110 s96 c14 st2 in0) .(268,112 s96 c16 st2 in0) .(272,114 s96 c18 st2 in2) L(271,96 s78 c18 st0 in0) LR(274,96 s78 c18 st2 in2) LR(273,80 s62 c18 st0 in2) L(273,64 s46 c18 st0 in2) R(273,48 s30 c18 st0 in2) D(273,32 s14 c18 st3 in2) R(285,32 s14 c18 st3 in2) R(297,32 s14 c18 st3 in2) R(309,32 s14 c18 st3 in2) R(321,32 s14 c18 st3 in2) R(333,32 s14 c18 st3 in2) R(345,32 s14 c18 st3 in2) R(357…
Shell cwd was reset to /w/project
```

</details>

**19:55 Runs Bash**

```sh
cd /tmp/s; cat > w4.py <<'E'
import pickle; from explore import *; from st import snap
mv,fr,tag,xl,maxf,tm,cl,ch,seed=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]),int(sys.argv[7]),int(sys.argv[8]),int(sys.argv[9])
s=snap(mv,[fr])[fr]; F.f_load(s); st=[]
for n,q,f in pickle.load(open(f'out/A_{tag}.pkl','rb')):
    if cl<=f[24]<=ch: F.f_load(s); F.f_dead(); [F.f_frame(b) for b in q]; st.append((csave(),tuple(q)))
print(len(st),'starts'); st=st[:80]
X=Explorer(9000,12,4); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','D','DR','DL')]
far=lambda f:(f[:,0]>=xl)&(f[:,1]>=240)&(f[:,1]<800)
X.run(s,A,maxf=maxf,k=1,tmax=tm,seed=seed,starts=st,prune=lambda f:(f[:,11]<4)|((f[:,1]>150)&(f[:,1]<240))|(f[:,24]<cl)|(f[:,1]>800),watch=far,quiet=True,prefer=lambda g:-g[:,0]/20)
seen={}
for T,q,f in X.marks: seen.setdefault(tuple(int(f[j]) for j in (0,1,2,3,4,15,24,28,7)),(T,q,f))
ks=sorted(seen,key=lambda k:len(seen[k][1])); print(len(ks),'marks',[(len(seen[k][1]),k) for k in ks[:14]])
if ks:
    T,q,_=seen[ks[0]]; F.f_load(s); F.f_dead(); pickle.dump([(len(seen[k][1]),seen[k][1],seen[k][2]) for k in ks[:400]],open(f'out/W4_{tag}_{seed}.pkl','wb'))
    for i,b in enumerate(q):
        F.f_frame(b); f=feat()
        if i>=len(q)-T-3: print(f'{name(b)}({f[0]},{f[1]} s{f[15]} c{f[24]} v{f[2]},{f[3]} st{f[4]} in{f[28]})',end=' ')
sys.stdout.flush(); X.bm.close(); os._exit(0)
E
timeout 100 venv/bin/python w4.py mv/bc0.txt 4232 c2e 330 40 75 17 18 0 | cut -c1-3500; cat logs_b3.txt
```

<details><summary>Result</summary>

```text
294 starts
0 marks []
   c3 seed 0 w500 k2: 824 frames, 40 ways, counters after 1 53s
   c3 seed 1 w500 k2: 820 frames, 40 ways, counters after 1 53s
c3: value 839.2 from flat_bc3_c3_4468_1_2#16 (73s): bc3 last rooms [('c.3', 4386, 4468, 5288), ('c.5', 5288, 5405, None)] cap 4 hearts 2
Shell cwd was reset to /w/project
```

</details>

**19:56 Runs Bash**

```sh
cd /tmp/s; for sd in 0 1; do (timeout 280 venv/bin/python rb.py mv/bc3.txt 5405 c6 $sd 900 2 bc5 mv/run7.txt:5483:5679 8 > logs_c5_$sd.txt 2>&1 &); done
cat > w5.py <<'E'
import pickle; from explore import *; from st import snap
s=snap('mv/bc0.txt',[4232])[4232]; F.f_load(s); st=[]
A0=pickle.load(open('out/A_c2e.pkl','rb')); R,L,D,N=mask('R'),mask('L'),mask('D'),0
# phase 1: pushes up with small x changes, then D so that y=16, then R slides
res={}
import itertools
for n,q,f in A0[:40]:
    F.f_load(s); F.f_dead(); [F.f_frame(b) for b in q]; base=csave()
    for pre in itertools.product((N,L,R,L|R),repeat=5):
        cload(base) if 'cload' in globals() else F.c_load(base)
        for b in pre: F.f_frame(b)
        g=feat()
        if not(g[1]==32 and g[28]==2 and g[24] in(17,18)): 
            continue
        F.f_frame(D); g=feat(); k=(int(g[0]),int(g[1]),int(g[2]),int(g[4]),int(g[24]),int(g[7]))
        if k not in res or len(res[k])>len(q)+6: res[k]=tuple(q)+pre+(D,)
print(len(res),sorted(res)[:30])
pickle.dump(res,open('out/w5.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
grep -n "def csave\|def cload\|c_load\|def feat" *.py | head; timeout 60 venv/bin/python w5.py
```

<details><summary>Result</summary>

```text
sbeam.py:9:def csave(): b = ctypes.create_string_buffer(CS); F.c_save(b); return b
sbeam.py:10:def cload(b): F.c_load(b)
sbeam.py:11:def feat(): f = np.zeros(NF, np.int32); F.c_feat(f.ctypes.data_as(ctypes.c_void_p)); return f
w5.py:10:        cload(base) if 'cload' in globals() else F.c_load(base)
12 [(264, 16, 0, 0, 17, 0), (264, 16, 0, 0, 17, 64), (264, 16, 0, 0, 18, 0), (264, 16, 0, 0, 18, 64), (268, 16, 0, 3, 17, 0), (268, 16, 0, 3, 17, 64), (268, 16, 0, 3, 18, 0), (268, 16, 0, 3, 18, 64), (272, 16, 0, 3, 17, 0), (272, 16, 0, 3, 17, 64), (272, 16, 0, 3, 18, 0), (272, 16, 0, 3, 18, 64)]
Shell cwd was reset to /w/project
```

</details>

**19:56 Opus**

In c.2 I'm sliding him through the right wall just under the top of the map, so he can fall down the outside to the exit door. Meanwhile c.5 is being searched again in the background.

**19:56 Runs Bash**

```sh
cd /tmp/s; cat > w6.py <<'E'
import pickle; from explore import *; from st import snap
s=snap('mv/bc0.txt',[4232])[4232]; F.f_load(s); st=[]
R=mask('R'); res=pickle.load(open('out/w5.pkl','rb')); st=[]; shown=0
for k,q in res.items():
    F.f_load(s); F.f_dead(); [F.f_frame(b) for b in q]; q=list(q); tr=[]
    for i in range(9):
        F.f_frame(R); q.append(R); g=feat(); tr.append((int(g[0]),int(g[1]),int(g[15]),int(g[24]),int(g[4]),int(g[28])))
        if g[0]>=330 and g[1]==16: st.append((csave(),tuple(q)))
    if k[3]==3 and shown<4: shown+=1; print(k,len(q)-9,tr)
print(len(st),'starts'); st=st[:200]
if not st: os._exit(0)
X=Explorer(9000,12,4); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','D','DR','DL')]
W=lambda f:(f[:,0]>=330)&(f[:,1]>=240)&(f[:,1]<800)
X.run(s,A,maxf=34,k=1,tmax=60,starts=st,prune=lambda f:(f[:,11]<4)|((f[:,1]>60)&(f[:,1]<240))|(f[:,24]<17)|(f[:,1]>800)|(f[:,0]<326),watch=W,quiet=True)
seen={}
for T,q,f in X.marks: seen.setdefault(tuple(int(f[j]) for j in (0,1,2,3,4,15,24,28,7)),(T,q,f))
ks=sorted(seen,key=lambda k:len(seen[k][1])); print(len(ks),'marks',[(len(seen[k][1]),k) for k in ks[:14]])
if ks:
    T,q,_=seen[ks[0]]; F.f_load(s); F.f_dead(); pickle.dump([(len(seen[k][1]),seen[k][1],seen[k][2]) for k in ks[:400]],open('out/w6.pkl','wb'))
    for i,b in enumerate(q):
        F.f_frame(b); f=feat()
        if i>=len(q)-T-3: print(f'{name(b)}({f[0]},{f[1]} s{f[15]} c{f[24]} v{f[2]},{f[3]} st{f[4]} in{f[28]})',end=' ')
sys.stdout.flush(); X.bm.close(); os._exit(0)
E
timeout 100 venv/bin/python w6.py | cut -c1-3500; cat logs_c5*
```

<details><summary>Result</summary>

```text
Shell cwd was reset to /w/project
```

</details>

**19:56 Runs Bash**

```sh
cd /tmp/s; timeout 100 venv/bin/python w6.py > w6.log 2>&1; echo rc $?; cut -c1-3000 w6.log; cat logs_c5*
```

<details><summary>Result</summary>

```text
rc 0
Shell cwd was reset to /w/project
```

</details>

**19:56 Runs Bash**

```sh
cd /tmp/s; sed -i 's/^if not st: os._exit(0)/sys.stdout.flush()\nif not st: os._exit(0)/' w6.py; timeout 100 venv/bin/python w6.py > w6.log 2>&1; echo rc $?; cut -c1-3000 w6.log; cat logs_c5*
```

<details><summary>Result</summary>

```text
rc 0
(272, 16, 0, 3, 18, 64) 76 [(273, 16, -2, 18, 3, 2), (274, 16, -2, 18, 3, 2), (275, 16, -2, 18, 3, 2), (276, 16, -2, 18, 3, 2), (277, 16, -2, 18, 3, 2), (278, 16, -2, 18, 3, 2), (279, 16, -2, 18, 3, 2), (280, 16, -2, 18, 3, 2), (281, 16, -2, 18, 3, 2)]
(272, 16, 0, 3, 18, 0) 76 [(271, 16, -2, 18, 3, 2), (270, 16, -2, 18, 3, 2), (269, 16, -2, 18, 3, 2), (268, 16, -2, 18, 3, 2), (267, 16, -2, 18, 3, 2), (266, 16, -2, 18, 3, 2), (265, 16, -2, 18, 3, 2), (264, 16, -2, 18, 3, 2), (263, 16, -2, 18, 3, 2)]
(268, 16, 0, 3, 18, 64) 76 [(269, 16, -2, 18, 3, 2), (270, 16, -2, 18, 3, 2), (271, 16, -2, 18, 3, 2), (272, 16, -2, 18, 3, 2), (273, 16, -2, 18, 3, 2), (274, 16, -2, 18, 3, 2), (275, 16, -2, 18, 3, 2), (276, 16, -2, 18, 3, 2), (277, 16, -2, 18, 3, 2)]
(268, 16, 0, 3, 18, 0) 76 [(267, 16, -2, 18, 3, 2), (266, 16, -2, 18, 3, 2), (265, 16, -2, 18, 3, 2), (264, 16, -2, 18, 3, 2), (263, 16, -2, 18, 3, 2), (262, 16, -2, 18, 3, 2), (261, 16, -2, 18, 3, 2), (260, 16, -2, 18, 3, 2), (259, 16, -2, 18, 3, 2)]
0 starts
Shell cwd was reset to /w/project
```

</details>

**19:56 Runs Bash**

```sh
cd /tmp/s; cat > w7.py <<'E'
import pickle,itertools; from explore import *; from st import snap
s=snap('mv/bc0.txt',[4232])[4232]; F.f_load(s); st={}
R,L,D,N=mask('R'),mask('L'),mask('D'),0
for n,q,f in pickle.load(open('out/A_c2e.pkl','rb'))[:60]:
    F.f_load(s); F.f_dead(); [F.f_frame(b) for b in q]; base=csave()
    for pre in itertools.product((N,L,R,L|R),repeat=4):
        cload(base); [F.f_frame(b) for b in pre]; F.f_frame(D); g=feat()
        if not(g[1]==32 and g[28]==2 and g[24]>=17 and g[7]): continue
        p=list(q)+list(pre)+[D]
        for i in range(10):
            b2=csave()
            for e in (D,D|R,D|L):
                F.f_frame(e); g=feat(); k=tuple(int(g[j]) for j in (0,1,2,4,24,7,28))
                if g[0]>=340 and g[1]==16 and (k not in st or len(st[k][1])>len(p)+1): st[k]=(csave(),tuple(p)+(e,))
                cload(b2)
            F.f_frame(R); p.append(R)
print(len(st),[(len(st[k][1]),k) for k in sorted(st)][:20]); sys.stdout.flush()
if not st: os._exit(0)
S=list(st.values()); X=Explorer(9000,12,4); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','D','DR','DL')]
W=lambda f:(f[:,0]>=330)&(f[:,1]>=240)&(f[:,1]<800)
X.run(s,A,maxf=36,k=1,tmax=60,starts=S,prune=lambda f:(f[:,11]<4)|((f[:,1]>60)&(f[:,1]<240))|(f[:,24]<17)|(f[:,1]>800)|(f[:,0]<336),watch=W,quiet=True)
seen={}
for T,q,f in X.marks: seen.setdefault(tuple(int(f[j]) for j in (0,1,2,3,4,15,24,28,7)),(T,q,f))
ks=sorted(seen,key=lambda k:len(seen[k][1])); print(len(ks),'marks',[(len(seen[k][1]),k) for k in ks[:14]],X.T if hasattr(X,'T') else '')
if ks:
    T,q,_=seen[ks[0]]; F.f_load(s); F.f_dead(); pickle.dump([(len(seen[k][1]),seen[k][1],seen[k][2]) for k in ks[:400]],open('out/w7.pkl','wb'))
    for i,b in enumerate(q):
        F.f_frame(b); f=feat()
        if i>=len(q)-T-9: print(f'{name(b)}({f[0]},{f[1]} s{f[15]} c{f[24]} v{f[2]},{f[3]} st{f[4]} in{f[28]})',end=' ')
sys.stdout.flush(); X.bm.close(); os._exit(0)
E
timeout 100 venv/bin/python w7.py > w7.log 2>&1; echo rc $?; cut -c1-3500 w7.log; cat logs_c5*
```

<details><summary>Result</summary>

```text
rc 0
0 []
Shell cwd was reset to /w/project
```

</details>

**19:56 Runs Bash**

```sh
cd /tmp/s; sed -i 's/^    T,q=seen\[ks\[0\]\]/    ks=[k for k in ks if k[1]==16]; T,q=seen[ks[0]]/' w3.py; timeout 80 venv/bin/python w3.py 330 | tail -1| cut -c1-3500; cat logs_c5*
```

<details><summary>Result</summary>

```text
.(264,110 s96 c14 st2 in0) .(268,112 s96 c16 st2 in0) .(272,114 s96 c18 st2 in2) L(271,96 s78 c18 st0 in0) LR(274,96 s78 c18 st2 in2) LR(273,80 s62 c18 st0 in2) L(273,64 s46 c18 st0 in2) R(273,48 s30 c18 st0 in2) D(273,32 s14 c18 st3 in2) R(285,32 s14 c18 st3 in2) R(297,32 s14 c18 st3 in2) R(309,32 s14 c18 st3 in2) R(321,32 s14 c18 st3 in2) R(333,32 s14 c18 st3 in2) R(345,32 s14 c18 st3 in2) R(357…
Shell cwd was reset to /w/project
```

</details>

**19:57 Runs Bash**

```sh
cd /tmp/s; sed -i 's/repeat=4/repeat=5/; s/\[:60\]/[:12]/' w7.py; timeout 100 venv/bin/python w7.py > w7.log 2>&1; echo rc $?; cut -c1-3500 w7.log; cat logs_c5*
```

<details><summary>Result</summary>

```text
rc 0
0 []
Shell cwd was reset to /w/project
```

</details>

**19:57 Opus**

I can reach the last pixel before the outer edge, but my enumeration misses that state. I'm checking its filter, then I'll search the last few pixels.

**19:57 Runs Bash**

```sh
cd /tmp/s; sed -i 's/ and g\[7\]): continue/): continue/' w7.py; timeout 110 venv/bin/python w7.py > w7.log 2>&1; echo rc $?; cut -c1-3500 w7.log; ls -la out/rb_bc5* logs_c5*; pgrep -af rb.py | wc -l
```

<details><summary>Result</summary>

```text
rc 0
16 [(83, (344, 16, 0, 3, 17, 0, 2)), (83, (344, 16, 0, 3, 18, 0, 2)), (83, (345, 16, 0, 3, 17, 0, 2)), (83, (345, 16, 0, 3, 18, 0, 2)), (83, (346, 16, 0, 3, 17, 0, 2)), (83, (346, 16, 0, 3, 18, 0, 2)), (83, (347, 16, 0, 3, 17, 0, 2)), (83, (347, 16, 0, 3, 18, 0, 2)), (84, (356, 16, 0, 3, 17, 0, 2)), (84, (356, 16, 0, 3, 18, 0, 2)), (84, (357, 16, 0, 3, 17, 0, 2)), (84, (357, 16, 0, 3, 18, 0, 2)), …
0 marks [] 36
ls: cannot access 'out/rb_bc5*': No such file or directory
-rw-r--r-- 1 user user 0 Dec 26 12:56 logs_c5_0.txt
-rw-r--r-- 1 user user 0 Dec 26 12:56 logs_c5_1.txt
8
Shell cwd was reset to /w/project
```

</details>

**19:57 Runs Bash**

```sh
cd /tmp/s; sed 's/^W=lambda.*/W=lambda f:(f[:,0]>=360)\&(f[:,1]>=0)\&(f[:,1]<24)/; s/maxf=36/maxf=24/; s/|(f\[:,24\]<17)//; s/w7.pkl/w8.pkl/' w7.py > w8.py; echo; sed -i 's/^ks=sorted.*/ks=sorted(seen,key=lambda k:(-k[6],len(seen[k][1]))); print(len(ks),[(len(seen[k][1]),k) for k in ks[:40]])/' w8.py; timeout 110 venv/bin/python w8.py > w8.log 2>&1; cut -c1-4500 w8.log|tail -n +2
```

**19:57 Runs Bash**

```sh
cd /tmp/s; cat logs_c5*; ls -la out/rb_bc5*; pgrep -af rb.py | head -3
```

<details><summary>Result</summary>

```text
0 []
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
bc5 c5>c6 seed 0 w900: nothing within 204, last [70, 343, -2, 2, 2, 8] 52s
bc5 c5>c6 seed 1 w900: nothing within 204, last [52, 396, -2, -1, 0, 0] 52s
ls: cannot access 'out/rb_bc5*': No such file or directory
Shell cwd was reset to /w/project
```

</details>

**19:57 Runs Bash**

```sh
cd /tmp/s; cat > w9.py <<'E'
from ref import *; from st import snap
a=snap('mv/run7.txt',[5483])[5483]; b=snap('mv/bc3.txt',[5405])[5405]; q=load('mv/run7.txt')[5483:5679]
F.f_load(a); print(feat().tolist()); ra=bytes(fram[:0x2000]); F.f_load(b); print(feat().tolist()); rb=bytes(fram[:0x2000])
print([(hex(i),ra[i],rb[i]) for i in range(0x100) if ra[i]!=rb[i]])
for nm,s in (('a',a),('b',b)):
    F.f_load(s); F.f_dead(); o=[]
    for i,x in enumerate(q):
        F.f_frame(x); g=feat()
        if i%8==7: o.append((int(g[0]),int(g[1]),int(g[2]),int(g[4])))
    print(nm,o)
sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python w9.py
```

<details><summary>Result</summary>

```text
[56, 112, 1, 0, 0, 0, 14, 0, 12, 5, 0, 4, 2, 0, 56, 96, -676334636, -536381544, 0, 1, 0, 0, 0, 0, 16, 0, 0, 0, 0, 25, 0, 8, 8, 16, 21, 3]
[56, 112, 1, 0, 0, 0, 14, 0, 12, 5, 0, 4, 2, 0, 56, 96, -617762301, 747639106, 0, 1, 0, 0, 0, 0, 16, 0, 0, 0, 0, 25, 0, 8, 8, 16, 21, 1]
[('0xa', 17, 5), ('0x42', 15, 11), ('0x68', 252, 254), ('0x6a', 241, 242), ('0x79', 1, 0), ('0xa9', 87, 21), ('0xaa', 48, 96), ('0xab', 73, 34), ('0xcd', 3, 2), ('0xd0', 27, 189), ('0xe4', 147, 66), ('0xf0', 3, 1)]
a [(65, 94, 2, 2), (81, 86, 2, 2), (98, 92, 3, 2), (122, 115, 3, 2), (146, 134, 3, 0), (170, 143, 3, 2), (202, 136, 4, 2), (234, 137, 4, 2), (254, 155, 0, 2), (257, 64, -1, 0), (249, 320, -1, 2), (241, 1040, 0, 0), (239, 928, -1, 0), (232, 928, -1, 0), (232, 928, 1, 0), (239, 928, 1, 0), (234, 928, -1, 1), (219, 929, -2, 1), (205, 935, -1, 0), (197, 916, -1, 2), (190, 914, -1, 1), (185, 900, -1, 2…
b [(65, 94, 2, 2), (81, 86, 2, 2), (98, 92, 3, 2), (122, 115, 3, 2), (146, 134, 3, 0), (170, 143, 3, 2), (202, 136, 4, 2), (234, 137, 4, 2), (254, 155, 0, 2), (257, 64, -1, 0), (249, 320, -1, 2), (241, 1040, 0, 0), (239, 928, -1, 0), (232, 928, -1, 0), (232, 928, 1, 0), (239, 928, 1, 0), (234, 928, -1, 1), (219, 929, -2, 1), (205, 935, -1, 0), (197, 916, -1, 2), (190, 914, -1, 1), (185, 900, -1, 2…
Shell cwd was reset to /w/project
```

</details>

**19:57 Opus**

c.5 carries over with the same inputs and the same path. I'm taking it as it is and running the remaining rooms in the background.

**19:57 Runs Bash**

```sh
cd /tmp/s; cat > tp.py <<'E'
"""tp.py <mv> <from> <to> <out>: takes a stretch of inputs as a result file"""
import pickle,sys; from ref import load
q=load(sys.argv[1])[int(sys.argv[2]):int(sys.argv[3])]; pickle.dump([(len(q),tuple(q),None)],open(f'out/{sys.argv[4]}.pkl','wb')); sys.stdout.flush(); import os; os._exit(0)
E
timeout 30 venv/bin/python tp.py mv/run7.txt 5483 5679 tp_c5; timeout 60 venv/bin/python app.py bc3 bc5 tp_c5 c.6 2>&1 | tail -1; (timeout 1700 venv/bin/python pipe.py bc5 b c6,c8,c9,ca,e0,e1,e2 > logs_b6.txt 2>&1 &); cat w7.log | tail -1 | cut -c1-300
sed -n 40,75p /w/project/snes/NOTES.md
```

<details><summary>Result</summary>

```text
bc5 last rooms [('c.5', 5288, 5405, 5601), ('c.6', 5601, 5714, None)] cap 4 hearts 2
0 marks [] 36
  `$BB14` adds 4 to x and says "not landed". 16 px lower it happens again; then his centre (x+16) is in rock and `$BA49` lifts him 16 px every frame.
* 2 px/frame is one pixel short on both sides, as on the Mega Drive; so the first pair of shoes is needed.
* +256 teleport (`$B5DF`): landing computes y in one byte. If he lands with his head less than 16-f px below the top of the screen (f = camera y mod 16, not 0)
  the result is negative and he is 256 px lower, below the screen. While falling there, the byte-wise scroll subtraction adds 256 px **every frame**.
  Needs a room that scrolls vertically and rock at least 6 rows high to get that near to the top of the screen.
* Crouched in rock he moves 12 px/frame **if he faces right and the tile below-left of his sensor is solid**, else 1 px.
* Outside the map: junk doors $20-$23 (press Up) and $24-$27 (touch) leave without the door animation: about 55 frames less than a real door.
* Room c.7 exists on the SNES (exit 1 of c.6, exit 1 leads to c.9) but it is a second pointer to the Volcanoes (c.8), and c.6 has no door 1. Dead end.

## The vertical zip is arithmetic, not a mystery (11:35)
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
* The price: he arrives without their pre-paid acceleration (about 17 frames in the next cave). The acceleration counters ($04,$06,$08 for speeds 1, 2, 
…
```

</details>

**19:58 Runs Bash**

```sh
cd /tmp/s; cat > w10.py <<'E'
import pickle,itertools; from legs import *
s=snap('mv/bc0.txt',[4232])[4232]; F.f_load(s)
R,L,D,N,U,B=mask('R'),mask('L'),mask('D'),0,mask('U'),mask('B')
src=open('w7.log').read(); S={}
for n,q,f in pickle.load(open('out/A_c2e.pkl','rb'))[:12]:
    F.f_load(s); F.f_dead(); [F.f_frame(b) for b in q]; base=csave()
    for pre in itertools.product((N,L,R,L|R),repeat=5):
        cload(base); [F.f_frame(b) for b in pre]; F.f_frame(D); g=feat()
        if not(g[1]==32 and g[28]==2 and g[24]>=17): continue
        p=list(q)+list(pre)+[D]
        while g[0]<350 and len(p)<100: F.f_frame(R); p.append(R); g=feat()
        k=(int(g[0]),int(g[1]),int(g[24]),int(g[7]))
        if g[0]<360 and g[1]==32 and k not in S: S[k]=(csave(),p)
print(sorted(S))
for k in sorted(S)[:6]:
    c,p=S[k]
    for e in ((D,),(D|R,),(D|L,),(U,),(N,),(B,)):
        cload(c); [F.f_frame(b) for b in e]; g=feat(); c2=csave(); o=[]
        for a in ('R','L','.','U','D','DR','DL','B','LR','RB'):
            cload(c2); z=[]
            for i in range(3): F.f_frame(mask(a)); h=feat(); z.append(f'{h[0]},{h[1]},st{h[4]},c{h[24]}')
            o.append(a+':'+' '.join(z))
        print(k,name(e[0]),g[[0,1,4,7,24,28]].tolist(),' | '.join(o))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python w10.py > w10.log; cut -c1-900 w10.log | head -14; cat logs_b6.txt
```

<details><summary>Result</summary>

```text
[(356, 32, 17, 0), (356, 32, 18, 0), (357, 32, 17, 0), (357, 32, 18, 0), (358, 32, 17, 0), (358, 32, 18, 0), (359, 32, 17, 0), (359, 32, 18, 0)]
(356, 32, 17, 0) D [356, 16, 3, 0, 17, 2] R:355,16,st3,c17 354,16,st3,c17 353,16,st3,c17 | L:355,16,st3,c17 354,16,st3,c17 353,16,st3,c17 | .:355,16,st3,c17 354,16,st3,c17 353,16,st3,c17 | U:355,16,st3,c17 354,16,st3,c17 353,16,st3,c17 | D:356,-1,st3,c17 356,-32,st3,c17 356,-48,st3,c17 | DR:356,-1,st3,c17 356,-32,st3,c17 356,-48,st3,c17 | DL:356,-1,st3,c17 356,-32,st3,c17 356,-48,st3,c17 | B:355,1…
(356, 32, 17, 0) DR [356, 16, 3, 0, 17, 2] R:355,16,st3,c17 354,16,st3,c17 353,16,st3,c17 | L:355,16,st3,c17 354,16,st3,c17 353,16,st3,c17 | .:355,16,st3,c17 354,16,st3,c17 353,16,st3,c17 | U:355,16,st3,c17 354,16,st3,c17 353,16,st3,c17 | D:356,-1,st3,c17 356,-32,st3,c17 356,-48,st3,c17 | DR:356,-1,st3,c17 356,-32,st3,c17 356,-48,st3,c17 | DL:356,-1,st3,c17 356,-32,st3,c17 356,-48,st3,c17 | B:355,…
(356, 32, 17, 0) DL [356, 16, 3, 0, 17, 2] R:355,16,st3,c17 354,16,st3,c17 353,16,st3,c17 | L:355,16,st3,c17 354,16,st3,c17 353,16,st3,c17 | .:355,16,st3,c17 354,16,st3,c17 353,16,st3,c17 | U:355,16,st3,c17 354,16,st3,c17 353,16,st3,c17 | D:356,-1,st3,c17 356,-32,st3,c17 356,-48,st3,c17 | DR:356,-1,st3,c17 356,-32,st3,c17 356,-48,st3,c17 | DL:356,-1,st3,c17 356,-32,st3,c17 356,-48,st3,c17 | B:355,…
(356, 32, 17, 0) U [368, 32, 3, 0, 17, 0] R:380,32,st3,c17 381,32,st0,c17 382,32,st2,c17 | L:380,32,st3,c17 379,32,st0,c17 378,32,st2,c17 | .:380,32,st3,c17 380,32,st0,c17 380,32,st2,c17 | U:380,32,st3,c17 380,32,st0,c17 380,32,st2,c17 | D:368,32,st2,c17 368,32,st2,c17 368,32,st2,c17 | DR:369,32,st2,c17 370,32,st2,c17 371,32,st2,c17 | DL:368,32,st2,c17 368,32,st2,c17 368,32,st2,c17 | B:380,32,st3,…
(356, 32, 17, 0) . [368, 32, 3, 0, 17, 0] R:380,32,st3,c17 381,32,st0,c17 382,32,st2,c17 | L:380,32,st3,c17 379,32,st0,c17 378,32,st2,c17 | .:380,32,st3,c17 380,32,st0,c17 380,32,st2,c17 | U:380,32,st3,c17 380,32,st0,c17 380,32,st2,c17 | D:368,32,st2,c17 368,32,st2,c17 368,32,st2,c17 | DR:369,32,st2,c17 370,32,st2,c17 371,32,st2,c17 | DL:368,32,st2,c17 368,32,st2,c17 368,32,st2,c17 | B:380,32,st3,…
(356, 32, 17, 0) B [368, 32, 3, 0, 17, 0] R:380,32,st3,c17 381,32,st0,c17 382,32,st2,c17 | L:380,32,st3,c17 379,32,st0,c17 378,32,st2,c17 | .:380,32,st3,c17 380,32,st0,c17 380,32,st2,c17 | U:380,32,st3,c17 380,32,st0,c17 380,32,st2,c17 | D:368,32,st2,c17 368,32,st2,c17 368,32,st2,c17 | DR:369,32,st2,c17 370,32,st2,c17 371,32,st2,c17 | DL:368,32,st2,c17 368,32,st2,c17 368,32,st2,c17 | B:380,32,st3,…
(356, 32, 18, 0) D [356, 16, 3, 0, 18, 2] R:355,16,st3,c18 354,16,st3,c18 353,16,st3,c18 | L:355,16,st3,c18 354,16,st3,c18 353,16,st3,c18 | .:355,16,st3,c18 354,16,st3,c18 353,16,st3,c18 | U:355,16,st3,c18 354,16,st3,c18 353,16,st3,c18 | D:356,-1,st3,c18 356,-32,st3,c18 356,-48,st3,c18 | DR:356,-1,st3,c18 356,-32,st3,c18 356,-48,st3,c18 | DL:356,-1,st3,c18 356,-32,st3,c18 356,-48,st3,c18 | B:355,1…
(356, 32, 18, 0) DR [356, 16, 3, 0, 18, 2] R:355,16,st3,c18 354,16,st3,c18 353,16,st3,c18 | L:355,16,st3,c18 354,16,st3,c18 353,16,st3,c18 | .:355,16,st3,c18 354,16,st3,c18 353,16,st3,c18 | U:355,16,st3,c18 354,16,st3,c18 353,16,st3,c18 | D:356,-1,st3,c18 356,-32,st3,c18 356,-48,st3,c18 | DR:356,-1,st3,c18 356,-32,st3,c18 356,-48,st3,c18 | DL:356,-1,st3,c18 356,-32,st3,c18 356,-48,st3,c18 | B:355,…
(356, 32, 18, 0) DL [356, 16, 3, 0, 18, 2] R:355,16,st3,c18 354,16,st3,c18 353,16,st3,c18 | L:355,16,st3,c18 354,16,st3,c18 353,16,st3,c18 
…
```

</details>

**19:58 Runs Bash**

```sh
cd /tmp/s; cat pth3.py | head -12; cat > pp.py <<'E'
"""pp.py <mv> <frame> <pkl> <idx> [from]: run-length print of a found path"""
import pickle; from legs import *
s=snap(sys.argv[1],[int(sys.argv[2])])[int(sys.argv[2])]; q=pickle.load(open(f'out/{sys.argv[3]}.pkl','rb'))[int(sys.argv[4])][1]; fr=int(sys.argv[5]) if len(sys.argv)>5 else 0
F.f_load(s); F.f_dead()
for i,b in enumerate(q):
    F.f_frame(b); f=feat()
    if i>=fr: print(f'{i}{name(b)}({f[0]},{f[1]} s{f[15]} c{f[24]} v{f[2]},{f[3]} {f[4]}{"#" if f[28]==2 else ""})',end=' ')
sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python pp.py mv/bc0.txt 4232 chain2_4232_0 0 58 | cut -c1-4600; cat logs_b6.txt
```

<details><summary>Result</summary>

```text
import pickle; from legs import *
mv,fr,fl,i0,a=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); s=snap(mv,[fr])[fr]; d=pickle.load(open(fl,'rb')); n,q,f=d[i0]; F.f_load(s); F.f_dead()
for i,b in enumerate(q):
    F.f_frame(b); f=feat()
    if i+1>=a: print(i+1,name(b),f'x{f[0]} y{f[1]}({f[1]/16:.2f}) s{f[15]&255} c{int(f[24])>>4}.{int(f[24])&15} v{f[2]},{f[3]} st{f[4]} in{f[28]} k{f[32]},{f[33]},{f[34]}')
sys.stdout.flush(); os._exit(0)
58L(205,157 s100 c57 v3,2 0) 59R(208,158 s100 c58 v3,1 0) 60RB(211,159 s100 c59 v3,1 1) 61RB(214,155 s96 c59 v3,-4 1) 62RB(218,151 s96 c55 v4,-4 1) 63RB(222,147 s96 c51 v4,-4 1) 64L(226,144 s96 c48 v4,-3 2) 65LR(230,141 s96 c45 v4,-3 2) 66RB(234,139 s96 c43 v4,-2 2) 67.(238,137 s96 c41 v4,-2 2) 68L(242,135 s96 c39 v4,-2 2) 69RB(246,133 s96 c37 v4,-2 2) 70L(250,132 s96 c36 v4,-1 2) 71L(253,131 s96 …
Shell cwd was reset to /w/project
```

</details>

**19:59 Opus thinks**

> The 154-frame path showed the missing rule: lifting while airborne inside rock rounds his height to one byte and starts the chain, so he can slide out at row 3 and hop into the overhang above. I'm testing that now.

**19:59 Runs Bash**

```sh
cd /tmp/s; cat logs_b6.txt | grep value; cat > w11.py <<'E'
"""w11.py <mv> <frame> <A tag> <target hex> <seed> <maxf> <procs>: clip, lifts, crouch at row 3..5, slide out of the wall, then explore"""
import pickle,itertools; from explore import *; from st import snap; from ref import lost2
mv,fr,tag,tgt,seed,maxf,pr=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4],16),int(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7])
s=snap(mv,[fr])[fr]; F.f_load(s); cap=int(fram[0x84]); R,L,D,N=mask('R'),mask('L'),mask('D'),0; S={}
for n,q,f in pickle.load(open(f'out/A_{tag}.pkl','rb'))[:40]:
    F.f_load(s); F.f_dead(); [F.f_frame(b) for b in q]; base=csave()
    for m in (2,3,4):
        for pre in itertools.product((N,L,R,L|R),repeat=m):
            cload(base); [F.f_frame(b) for b in pre]; F.f_frame(D); g=feat()
            if not(g[4]==3 and g[28]==2 and 48<=g[1]<=80 and g[24]>=17): continue
            p=list(q)+list(pre)+[D]
            for i in range(9):
                F.f_frame(R); p.append(R); g=feat()
                if g[28]!=2: break
            else: continue
            k=tuple(int(g[j]) for j in (0,1,2,4,24,7))
            if g[0]>=340 and (k not in S or len(S[k][1])>len(p)): S[k]=(csave(),tuple(p))
print(len(S),sorted((len(v[1]),k) for k,v in S.items())[:8]); sys.stdout.flush()
if not S: os._exit(0)
X=Explorer(9000,12,pr); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','D','U')]
hot=lambda f:((f[:,15]+16)&255)<32
def prune(f): return (f[:,11]<cap)|(f[:,1]>224*16)|(f[:,0]<320)|(f[:,0]>420)|(~hot(f)&(f[:,28]!=2)&(f[:,1]<200*16)&(f[:,1]>150))
out=X.run(s,A,maxf=maxf,k=1,tmax=75,seed=seed,prune=prune,goals=40,starts=list(S.values()),target=(tgt,2),prefer=lambda g:-np.where(g[:,1]>200*16,15,0)-np.where(((g[:,15]+16)&255)<32,4,0),quiet=True)
ok=[(len(o[2]),o[2],o[3]) for o in out if o[1]==(tgt,2)]; ok.sort(key=lambda z:z[0]+lost2(z[2][None])[0]*0.5); print('seed',seed,{o[1]:len(o[2]) for o in reversed(out)},X.T if hasattr(X,'T') else '')
if ok: print('best',ok[0][0],'at frame',fr+ok[0][0],ok[0][2][[0,1,2,32,33,34]].tolist()); pickle.dump(ok,open(f'out/w11_{fr}_{seed}.pkl','wb'))
else:
    rows={}; [rows.setdefault(q&0xfff,{}).__setitem__(q>>12,X.hotf[q][0]) for q in X.hotf]; print(' | '.join(f'{r} '+' '.join(f'{c}:{t}' for c,t in sorted(rows[r].items()) if c>=18) for r in sorted(rows) if r<4000 and max(rows[r])>=18)[:900])
X.bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 115 venv/bin/python w11.py mv/bc0.txt 4232 c2e c3 0 60 4 > w11.log 2>&1; cut -c1-1500 w11.log
```

<details><summary>Result</summary>

```text
c6: value 799.8 from flat_bc6_c6_5714_0_2#9 (73s): bc6 last rooms [('c.6', 5601, 5714, 6494), ('c.8', 6494, 6607, None)] cap 4 hearts 2
0 []
Shell cwd was reset to /w/project
```

</details>

**20:00 Runs Bash**

```sh
cd /tmp/s; cat > w12.py <<'E'
import pickle,itertools; from legs import *
s=snap('mv/bc0.txt',[4232])[4232]; A0=pickle.load(open('out/A_c2e.pkl','rb')); sh=set()
for n,q,f in A0[:12]:
    F.f_load(s); F.f_dead(); [F.f_frame(b) for b in q]; base=csave()
    for m in (2,3,4):
        for pre in itertools.product('.LRX',repeat=m):
            cload(base); t=[]
            for b in pre: F.f_frame(mask('LR' if b=='X' else b)); g=feat(); t.append((int(g[0]),int(g[1]),int(g[4]),int(g[7])))
            F.f_frame(mask('D')); g=feat(); t.append((int(g[0]),int(g[1]),int(g[4]),int(g[7])))
            for i in range(8): F.f_frame(mask('R')); g=feat(); t.append((int(g[0]),int(g[1]),int(g[4]),int(g[28])))
            k=(m,t[m][:4],t[m+3][0])
            if k not in sh and t[m+3][0]>272: sh.add(k); print(n,''.join(pre),t)
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python w12.py > w12.log; wc -l w12.log; head -12 w12.log | cut -c1-420
```

<details><summary>Result</summary>

```text
6 w12.log
70 .L. [(272, 96, 0, 64), (271, 80, 0, 64), (275, 80, 2, 64), (275, 64, 0, 64), (275, 48, 0, 2), (275, 32, 0, 2), (275, 16, 0, 2), (275, -1, 0, 2), (275, -32, 0, 0), (276, -32, 2, 0), (277, -32, 2, 0), (278, -32, 2, 0)]
70 .LL [(272, 96, 0, 64), (271, 80, 0, 64), (274, 80, 2, 64), (274, 64, 0, 64), (274, 48, 0, 2), (274, 32, 0, 2), (274, 16, 0, 2), (274, -1, 0, 2), (274, -32, 0, 0), (275, -32, 2, 0), (276, -32, 2, 0), (277, -32, 2, 0)]
70 ...R [(272, 96, 0, 64), (272, 80, 0, 64), (272, 64, 0, 64), (272, 48, 0, 0), (272, 32, 3, 0), (284, 32, 3, 2), (296, 32, 3, 2), (308, 32, 3, 2), (320, 32, 3, 2), (332, 32, 3, 2), (344, 32, 3, 2), (356, 32, 3, 2), (368, 32, 3, 0)]
70 .LRL [(272, 96, 0, 64), (271, 80, 0, 64), (275, 80, 2, 0), (271, 64, 2, 64), (275, 64, 2, 64), (275, 48, 0, 2), (275, 32, 0, 2), (275, 16, 0, 2), (275, -1, 0, 2), (275, -32, 0, 0), (276, -32, 2, 0), (277, -32, 2, 0), (278, -32, 2, 0)]
70 .XL. [(272, 96, 0, 64), (271, 80, 0, 0), (270, 80, 0, 64), (274, 80, 2, 64), (274, 64, 0, 64), (274, 48, 0, 2), (274, 32, 0, 2), (274, 16, 0, 2), (274, -1, 0, 2), (274, -32, 0, 0), (275, -32, 2, 0), (276, -32, 2, 0), (277, -32, 2, 0)]
70 .XLL [(272, 96, 0, 64), (271, 80, 0, 0), (270, 80, 0, 64), (273, 80, 2, 64), (273, 64, 0, 64), (273, 48, 0, 2), (273, 32, 0, 2), (273, 16, 0, 2), (273, -1, 0, 2), (273, -32, 0, 0), (274, -32, 2, 0), (275, -32, 2, 0), (276, -32, 2, 0)]
Shell cwd was reset to /w/project
```

</details>

**20:00 Runs Bash**

```sh
cd /tmp/s; sed -n 1,20p g3.py | head -20; timeout 30 venv/bin/python w1.py 2>/dev/null | head -12; grep -n "BA49\|crouch" /w/project/snes/NOTES.md | cut -c1-300 | head
```

**20:00 Runs Bash**

```sh
cd /tmp/s; ls *.txt *.py | tr '\n' ' ' | cut -c1-1500; ls dis* rom* 2>/dev/null | head; cat logs_b6.txt | grep value
```

<details><summary>Result</summary>

```text
# rows above the map, with door numbers: digits 0-7 = up-doors $18-$1f, a-d = $20-$23 (up, no animation), e-h = $24-$27 (touch), v = down
from fa import *; from st import snap; import sys
fr=int(sys.argv[1]); a,b,c0,c1=map(int,sys.argv[2:6]); s=snap('/w/lab/new/any.bk2',[fr]); fload(s[fr]); w=int(fram[0x93]); ty=fram[0x400:0x500]
def ch(c):
    k=int(ty[c]); 
    if 0x18<=c<0x20: return str(c-0x18)
    if 0x20<=c<0x28: return 'abcdefgh'[c-0x20]
    if c in(0x28,0x29): return 'v'
    if c==0x4d and k: return 'I'
    if c==0x12: return '^'
    return '.' if k==0 else '#' if k==2 else '-' if k==1 else '/' if k>=0x80 else {5:'L',6:'H'}.get(k,'?')
print(f'room {fram[0x8a]:x}.{fram[0x8b]:x} w {w} exits',[f'{x:02x}' for x in fram[0x1411:0x1419]])
for y in range(a,b): 
    s_=''.join(ch(int(fram[0x3000+y*w+c])) if 0<=0x3000+y*w+c<0x10000 else ' ' for c in range(c0,c1)); print(f'{y:4d} {s_}')
sys.stdout.flush(); os._exit(0)
0 02 02 02 02 02 02 02 02 02 02 00 00 00 02
1 02 02 02 02 02 02 02 02 02 00 00 00 00 00
2 02 02 02 02 02 02 02 02 00 00 00 00 00 00
3 02 02 02 02 02 02 02 02 00 00 00 00 00 00
4 00 02 02 02 02 02 02 00 00 00 00 00 00 00
5 00 00 02 02 02 02 02 00 00 00 00 00 00 00
6 00 00 02 02 02 02 02 00 00 00 00 00 00 00
7 00 00 02 02 02 02 02 00 00 00 00 00 00 00
8 00 00 02 02 02 02 02 01 01 01 01 01 01 83
9 00 00 02 02 02 02 00 00 00 00 00 00 00 00
10 00 00 02 02 02 02 00 00 00 00 00 00 00 00
11 00 00 02 02 02 02 00 00 00 00 00 00 00 00
40:  `$BB14` adds 4 to x and says "not landed". 16 px lower it happens again; then his centre (x+16) is in rock and `$BA49` lifts him 16 px every frame.
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
app.py asm.py chain.py chain2.py chk.py clip2.py clip3.py clip4.py clip5.py cmpf.py cmpg.py cmproom.py cnt.py cross.py dbg.py dbg2.py dis.txt dis65.py doors.py dscan.py e2.py e2b.py e2c.py embed.py en.py entry.py entryb.py ex1.py ex2.py ex3.py ex4.py exits.py explore.py fa.py faces.py first.py flat.py g2.py g3.py garb.py gate.py gmap.py hdr.py hop.py hopen.py hopen2.py hopen3.py hopt.py hot.py hot…
dis.txt
dis65.py
c6: value 799.8 from flat_bc6_c6_5714_0_2#9 (73s): bc6 last rooms [('c.6', 5601, 5714, 6494), ('c.8', 6494, 6607, None)] cap 4 hearts 2
Shell cwd was reset to /w/project
```

</details>

**20:00 Runs Bash**

```sh
cd /tmp/s; wc -l dis.txt; grep -n "^00:BA49\|^ *BA49\|BA49" dis.txt | head -5; grep -n "BAD\|BB0" dis.txt | head -3; awk '/BA3[0-9A-F]/{print NR": "$0}' dis.txt | head -3; cat dis65.py | head -30
```

<details><summary>Result</summary>

```text
11053 dis.txt
"""65816 disassembler that follows the program from what really ran (coverage with register widths) -> /tmp/s/dis.txt"""
import sys, numpy as np
rom=open('/w/lab/new/addams-snes.sfc','rb').read()
OPS="""BRK b|ORA (d,x)|COP b|ORA s|TSB d|ORA d|ASL d|ORA [d]|PHP|ORA #m|ASL A|PHD|TSB a|ORA a|ASL a|ORA l
BPL r|ORA (d),y|ORA (d)|ORA (s),y|TRB d|ORA d,x|ASL d,x|ORA [d],y|CLC|ORA a,y|INC A|TCS|TRB a|ORA a,x|ASL a,x|ORA l,x
JSR a|AND (d,x)|JSL l|AND s|BIT d|AND d|ROL d|AND [d]|PLP|AND #m|ROL A|PLD|BIT a|AND a|ROL a|AND l
BMI r|AND (d),y|AND (d)|AND (s),y|BIT d,x|AND d,x|ROL d,x|AND [d],y|SEC|AND a,y|DEC A|TSC|BIT a,x|AND a,x|ROL a,x|AND l,x
RTI|EOR (d,x)|WDM b|EOR s|MVP v|EOR d|LSR d|EOR [d]|PHA|EOR #m|LSR A|PHK|JMP a|EOR a|LSR a|EOR l
BVC r|EOR (d),y|EOR (d)|EOR (s),y|MVN v|EOR d,x|LSR d,x|EOR [d],y|CLI|EOR a,y|PHY|TCD|JML l|EOR a,x|LSR a,x|EOR l,x
RTS|ADC (d,x)|PER R|ADC s|STZ d|ADC d|ROR d|ADC [d]|PLA|ADC #m|ROR A|RTL|JMP (a)|ADC a|ROR a|ADC l
BVS r|ADC (d),y|ADC (d)|ADC (s),y|STZ d,x|ADC d,x|ROR d,x|ADC [d],y|SEI|ADC a,y|PLY|TDC|JMP (a,x)|ADC a,x|ROR a,x|ADC l,x
BRA r|STA (d,x)|BRL R|STA s|STY d|STA d|STX d|STA [d]|DEY|BIT #m|TXA|PHB|STY a|STA a|STX a|STA l
BCC r|STA (d),y|STA (d)|STA (s),y|STY d,x|STA d,x|STX d,y|STA [d],y|TYA|STA a,y|TXS|TXY|STZ a|STA a,x|STZ a,x|STA l,x
LDY #x|LDA (d,x)|LDX #x|LDA s|LDY d|LDA d|LDX d|LDA [d]|TAY|LDA #m|TAX|PLB|LDY a|LDA a|LDX a|LDA l
BCS r|LDA (d),y|LDA (d)|LDA (s),y|LDY d,x|LDA d,x|LDX d,y|LDA [d],y|CLV|LDA a,y|TSX|TYX|LDY a,x|LDA a,x|LDX a,y|LDA l,x
CPY #x|CMP (d,x)|REP b|CMP s|CPY d|CMP d|DEC d|CMP [d]|INY|CMP #m|DEX|WAI|CPY a|CMP a|DEC a|CMP l
BNE r|CMP (d),y|CMP (d)|CMP (s),y|PEI d|CMP d,x|DEC d,x|CMP [d],y|CLD|CMP a,y|PHX|STP|JML [a]|CMP a,x|DEC a,x|CMP l,x
CPX #x|SBC (d,x)|SEP b|SBC s|CPX d|SBC d|INC d|SBC [d]|INX|SBC #m|NOP|XBA|CPX a|SBC a|INC a|SBC l
BEQ r|SBC (d),y|SBC (d)|SBC (s),y|PEA a|SBC d,x|INC d,x|SBC [d],y|SED|SBC a,y|PLX|XCE|JSR (a,x)|SBC a,x|INC a,x|SBC l,x""".replace('\n','|').split('|')
assert len(OPS)==256
def off(a): return ((a>>16&0x7f)<<15|a&0x7fff) if a&0x8000 else None
def dec(a,m8,x8):
    o=off(a); op=OPS[rom[o]]; n,_,arg=op.partition(' '); k=1; txt=''; tgt=None
    def v(c): return int.from_bytes(rom[o+1:o+1+c],'little')
    base=arg.strip('()[],xyA').split(')')[0].split(']')[0].split(',')[0]
    if arg=='' or arg=='A': pass
    elif arg=='#m': c=1 if m8 else 2; k+=c; txt=f'#${v(c):0{2*c}x}'
    elif arg=='#x': c=1 if x8 else 2; k+=c; txt=f'#${v(c):0{2*c}x}'
    elif arg=='b': k=2; txt=f'#${v(1):02x}'
    elif arg=='r': k=2; d=v(1); d-=256*(d>127); tgt=a&0xff0000|(a+2+d)&0xffff; txt=f'${tgt:06x}'
Shell cwd was reset to /w/project
```

</details>

**20:00 Runs Bash**

```sh
cd /tmp/s; grep -in "ba49" dis.txt | head; n=$(grep -in "^[^ ]*ba49" dis.txt | head -1 | cut -d: -f1); sed -n "$((n-3)),$((n+75))p" dis.txt | cut -c1-70 | paste - - 
```

<details><summary>Result</summary>

```text
[41 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**20:00 Runs Bash**

```sh
cd /tmp/s; grep -n "ADC #\$000c\|SBC #\$000c\|ADC #\$0c\|SBC #\$0c\|#\$000c" dis.txt | head; grep -n "SBC #\$0010" dis.txt | head; grep -n "JSR \$b8a8" dis.txt | cut -c1-40 | tr '\n' ' '
```

<details><summary>Result</summary>

```text
[9 lines of game data left out]
4447:[game data left out]
Shell cwd was reset to /w/project
```

</details>

**20:00 Opus**

I'm reading the program's crouch and lift code to learn when he slides 12 px a frame in rock and when only 1. The later caves are still being searched in the background.

**20:00 Runs Bash**

```sh
cd /tmp/s; sed -n 4655,4745p dis.txt | cut -c1-60 | cut -f1 | paste - - - ; echo; sed -n 4850,4935p dis.txt | cut -c1-60 | paste - - -; sed -n 5895,5925p dis.txt | cut -c1-60| paste - - -; grep value logs_b6.txt | tail -1
```

<details><summary>Result</summary>

```text
[72 lines of game data left out]
c6: value 799.8 from flat_bc6_c6_5714_0_2#9 (73s): bc6 last rooms [('c.6', 5601, 5714, 6494), ('c.8', 6494, 6607, None)] cap 4 hearts 2
Shell cwd was reset to /w/project
```

</details>

**20:01 Runs Bash**

```sh
cd /tmp/s; for a in 0 56 112 168; do timeout 20 venv/bin/python g3.py 4305 $a $((a+56)) 10 26 > m$a.txt; done; paste m0.txt m56.txt m112.txt m168.txt | cut -c1-120; grep value logs_b6.txt | tail -1
```

<details><summary>Result</summary>

```text
room c.2 w 20 exits ['c3', 'c0', '00', '00', '00', '00', '00', '00']	room c.2 w 20 exits ['c3', 'c0', '00', '00', '00', 
   0 ################	  56 ...#########..##	 112 ................	 168 ................
   1 ....###########.	  57 ....########...#	 113 ................	 169 ................
   2 ......########..	  58 ....########....	 114 ................	 170 ................
   3 ......########..	  59 ....########....	 115 ................	 171 ................
   4 .......######...	  60 ..###########...	 116 ................	 172 ................
   5 ........#####...	  61 ..#############.	 117 ................	 173 ................
   6 ........#####...	  62 ################	 118 ................	 174 ................
   7 ........#####..1	  63 ################	 119 ................	 175 ................
   8 ........#####---	  64 ##########......	 120 ................	 176 ................
   9 ........####....	  65 ................	 121 ................	 177 ................
[8 lines of game data left out]
  18 .........#####..	  74 ................	 130 ................	 186 ................
  19 .........#####..	  75 ................	 131 ................	 187 ................
[20 lines of game data left out]
  40 ........###//./#	  96 ................	 152 ................	 208 L./.I./1H0ab65H.
  41 .........#######	  97 ................	 153 ................	 209 /?/..-....ba4H/?
  42 .........#######	  98 ................	 154 ................	 210 2b..ba4L/./../#.
  43 .........#######	  99 ................	 155 ................	 211 ...b65//--1La...
  44 //.......#######	 100 ................	 156 ................	 212 ////./.f.g..-...
  45 ##....##########	 101 ................	 157 ................	 213 /..4....b..5.//#
  46 #.....##########	 102 ................	 158 ................	 214 fch.f...-f...L.b
  47 #.....##########	 103 ................	 159 ................	 215 5a57H///....egdf
  48 #.....######..##	 104 ................	 160 ................	 216 gch./h.......b4a
  49 ......######..##	 105 ................	 161 ................	 217 ././/e.c-..-e.dg
  50 ....########....	 106 ................	 162 ................	 218 g......5b..//../
  51 ....########....	 107 ................	 163 ................	 219 hfv.v..e//gfe.-f
  52 ....########....	 108 ................	 164 ................	 220 .aH//.../../dc./
  53 ....########....	 109 ................	 165 ................	 221 //edvfve......72
  54 ...#########..##	 110 ................	 166 ................	 222 ./../.-/dc/.///.
  55 ...#########..##	 111 ................	 167 ................	 223 ......5-.b..//..
c8: value 801.8 from flat_bc8_c8_6607_1_2#17 (77s): bc8 last rooms [('c.8', 6494, 6607, 7389), ('c.9', 7389, 7502, None)] cap 4 hearts 2
Shell cwd was reset to /w/project
```

</details>

**20:01 Runs Bash**

```sh
cd /tmp/s; timeout 20 venv/bin/python g3.py 4305 0 30 0 24 > ma.txt; timeout 20 venv/bin/python g3.py 4305 30 60 0 24 > mb.txt; paste ma.txt mb.txt | cut -c1-80; timeout 30 venv/bin/python pp.py mv/bc0.txt 4232 A_c2e 0 0 | tr ')' '\n' | awk 'NR%6==1' | tr '\n' ' '
```

<details><summary>Result</summary>

```text
room c.2 w 20 exits ['c3', 'c0', '00', '00', '00', '00', '00', '00']	room c.2 w 
   0 ########################	  30 #..//-//..//.......##...
   1 ######...#....##########	  31 #.......--.........##...
   2 #####...........########	  32 #..................##--/
   3 ####............########	  33 #--/...............##...
   4 ####.............######.	  34 #.../..............##...
   5 ###...............#####.	  35 #....//...//-/.....##...
   6 ###...............#####.	  36 #......//-.........##...
   7 ###...............#####.	  37 #...../............##...
   8 ###..1............#####-	  38 #..................##...
   9 ###------/........####..	  39 #..............//-###...
[8 lines of game data left out]
  18 ####...............#####	  48 ###########.....######..
  19 ####...............#####	  49 ##..####........######..
[10 lines of game data left out]
0R(73,112 s96 c16 v1,0 0  6R(79,97 s96 c1 v1,-3 2  12R(90,87 s87 c0 v2,-1 2  18R(102,86 s86 c0 v2,0 2  24R(115,92 s92 c0 v3,2 2  30R(133,108 s94 c14 v3,3 2  36R(151,130 s102 c28 v3,2 0  42R(169,139 s102 c37 v3,2 0  48RB(188,131 s98 c33 v4,-4 1  54R(212,114 s96 c18 v4,-2 2  60R(236,108 s96 c12 v4,0 2  66L(260,109 s96 c13 v4,1 2
Shell cwd was reset to /w/project
```

</details>

**20:02 Runs Bash**

```sh
cd /tmp/s; grep -n "^00bcc3\|^00b000\|^00afc" dis.txt; n=$(grep -n "^00bcc3" dis.txt | cut -d: -f1); sed -n "$n,$((n+72))p" dis.txt | cut -c1-60 | paste - - - -; grep -n "LDA \$74" dis.txt | head -30 | cut -c1-40 | tr '\n' ' '; grep value logs_b6.txt | tail -1
```

<details><summary>Result</summary>

```text
[28 lines of game data left out]
; <- bcdd			
673:[game data left out] 797.2 from flat_bc9_c9_7502_1_2#15 (78s): bc9 last rooms [('c.9', 7389, 7502, 8280), ('c.a', 8280, 8391, None)] cap 4 hearts 2
Shell cwd was reset to /w/project
```

</details>

**20:03 Runs Bash**

```sh
cd /tmp/s; cat chain2.py; cat logs_b6.txt | grep value | tail -2
```

<details><summary>Result</summary>

```text
"""chain2.py <movie> <frame> <target> <maxf> <tmax> <k> <cap> <seed> <procs> <ydeep> <ymax> [xgoal]: explorer that only keeps living chains above ydeep (rows)"""
import pickle; from explore import *; from st import snap
a=sys.argv; mv,fr,tgt,maxf,tm,k,cap,seed,pr,yd,ym=a[1],int(a[2]),int(a[3],16),int(a[4]),float(a[5]),int(a[6]),int(a[7]),int(a[8]),int(a[9]),int(a[10]),int(a[11]); xg=float(a[12]) if len(a)>12 else None
TG=os.environ.get("TAGS"); CR=os.environ.get("CR","all").split(","); s=snap(mv,[fr]); starts=None
if TG:
    starts=[]
    for tg in TG.split(","):
        for n,q,f in pickle.load(open(f"out/A_{tg}.pkl","rb")):
            if (CR==["all"] or str(int(f[24])>>4) in CR) and n<=int(os.environ.get("NMAX","999")): F.f_load(s[fr]); F.f_dead(); [F.f_frame(b) for b in q]; starts.append((csave(),tuple(q)))
    print(len(starts),"starts",sorted({len(q) for _,q in starts}))
X=Explorer(cap,12,pr); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','D','U')]; F.f_load(s[fr]); c0=int(fram[0x84]); hot=lambda f:((f[:,15]+16)&255)<32
def prune(f): return (f[:,11]<c0)|(~hot(f)&(f[:,28]!=2)&(f[:,1]<yd*16))|(f[:,1]>ym*16)|(f[:,0]<0)
pf=(lambda g:np.abs(g[:,0]-xg)*0.05-np.where(g[:,1]>yd*16,15,0)) if xg is not None else (lambda g:-np.where(g[:,1]>yd*16,15,0))
out=X.run(s[fr],A,maxf=maxf,k=k,tmax=tm,seed=seed,prune=prune,prefer=pf,goals=30,starts=starts,target=(tgt,2))
print({o[1]:len(o[2]) for o in reversed(out)}); ok=[(len(o[2]),o[2],o[3]) for o in out if o[1][0]==tgt]; pickle.dump(ok,open(f'out/chain2_{fr}_{seed}.pkl','wb')); rows={}; [rows.setdefault(q&0xfff,{}).__setitem__(q>>12,X.hotf[q][0]) for q in X.hotf]
if not ok: print(' | '.join(f'{r} '+' '.join(f'{c}:{t}' for c,t in sorted(rows[r].items())) for r in sorted(rows) if r<4000)[:1800])
if ok: print('best',ok[0][0],'at frame',fr+ok[0][0],ok[0][2][[0,1,2,10,32,33,34]].tolist())
X.bm.close(); sys.stdout.flush(); os._exit(0)
c9: value 797.2 from flat_bc9_c9_7502_1_2#15 (78s): bc9 last rooms [('c.9', 7389, 7502, 8280), ('c.a', 8280, 8391, None)] cap 4 hearts 2
ca: value 780.0 from flat_bca_ca_8391_1_2#0 (95s): bca last rooms [('c.a', 8280, 8391, 9151), ('e.0', 9151, 9315, None)] cap 4 hearts 2
Shell cwd was reset to /w/project
```

</details>

**20:03 Runs Bash**

```sh
cd /tmp/s; cat > w13.py <<'E'
"""w13.py <mv> <frame> <A tag> <maxf> <procs> <seed>: trigger inside the wall, then through the wall further down, until he is outside with the chain alive"""
import pickle,itertools; from explore import *; from st import snap
mv,fr,tag,maxf,pr,seed=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6])
s=snap(mv,[fr])[fr]; F.f_load(s); cap=int(fram[0x84]); S={}
X=Explorer(9000,12,pr); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','D','DB','DR')]; st=[]
for n,q,f in pickle.load(open(f'out/A_{tag}.pkl','rb'))[:60]: F.f_load(s); F.f_dead(); [F.f_frame(b) for b in q]; st.append((csave(),tuple(q)))
W=lambda f:(f[:,1]>=256)&(f[:,1]<320)&(((f[:,15]+16)&255)<32)
X.run(s,A,maxf=11,k=1,tmax=20,seed=seed,starts=st,prune=lambda f:(f[:,11]<cap)|(f[:,1]>240)|(f[:,28]!=2),watch=W,quiet=True)
for T,q,f in X.marks:
    k=tuple(int(f[j]) for j in (0,1,2,3,4,7,15,24))
    if k not in S or len(S[k])>len(q): S[k]=q
print('triggers',len(S),sorted((len(v),k) for k,v in S.items())[:6],flush=True)
if not S: os._exit(0)
st=[]; m=min(len(q) for q in S.values())
for k,q in S.items():
    if len(q)<=m+3: F.f_load(s); F.f_dead(); [F.f_frame(b) for b in q]; st.append((csave(),tuple(q)))
W=lambda f:(f[:,0]>=336)&(((f[:,15]+16)&255)<32)&(f[:,1]>256)&(f[:,28]!=2)
hot=lambda f:((f[:,15]+16)&255)<32
X.run(s,A,maxf=maxf,k=1,tmax=60,seed=seed,starts=st[:200],prune=lambda f:(f[:,11]<cap)|(f[:,1]>1100)|((f[:,28]!=2)&~hot(f)&(f[:,0]<304)),prefer=lambda g:-(g[:,0]>=304)*3.0-((g[:,15]&255)<40)*4,watch=W,quiet=True)
S={}
for T,q,f in X.marks:
    k=tuple(int(f[j]) for j in (0,1,2,3,4,7,15,24))
    if k not in S or len(S[k][0])>len(q): S[k]=(q,f)
r=sorted((len(v[0]),k) for k,v in S.items()); print('outside',len(r),r[:12],'range',(r[0][0],r[-1][0]) if r else '',X.T if hasattr(X,'T') else ''); pickle.dump([(n,S[k][0],S[k][1]) for n,k in r],open(f'out/A_{tag}o{seed}.pkl','wb'))
sys.stdout.flush(); X.bm.close(); os._exit(0)
E
timeout 110 venv/bin/python w13.py mv/bc0.txt 4232 c2e 50 5 0 > w13.log 2>&1; cut -c1-1800 w13.log
```

<details><summary>Result</summary>

```text
triggers 0 []
Shell cwd was reset to /w/project
```

</details>

**20:03 Opus**

The jump inside rock pulls the camera up 2 px, so the clip has to happen at camera 19 or 20, not 17 or 18. I'm collecting those clips now.

**20:03 Runs Bash**

```sh
cd /tmp/s; (time timeout 110 venv/bin/python en.py mv/bc0.txt 4232 c2f 19,20) > en.log 2>&1; tail -5 en.log | cut -c1-600; cat en.py | head -30; grep value logs_b6.txt | tail -1
```

<details><summary>Result</summary>

```text
real	0m13.644s
user	0m0.883s
sys	0m0.118s
/usr/lib/python3.14/multiprocessing/resource_tracker.py:396: UserWarning: resource_tracker: There appear to be 6 leaked semaphore objects to clean up at shutdown: {'/mp-xe25zo_x', '/mp-qrhdcz8p', '/mp-7315niq_', '/mp-fablgwfx', '/mp-v1vp7iyh', '/mp-81kj86tz'}
  warnings.warn(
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
            if i>=34: states[i]=csave()
            F.f_frame(P[i])
        for j2 in range(max(34,j1+h1+3),66):
            for h2 in range(1,9):
                cload(states[j2]); F.f_dead(); sq=[]; alive=True; tr=[]
                for n in range(34):
                    g=feat()
                    if g[0]>=248 and g[4]==2: tr.append((csave(),list(sq),n))
                    if g[4]==0 and n>h2+2: break
                    if g[0]>=268 or len(tr)>9: break
                    b=R_|(B_ if n<h2 else 0); F.f_frame(b); sq.append(b)
                for st,sq0,n in tr:
                    cload(st); F.f_dead(); q=list(sq0)
                    for m in range(8):
                        b=L_ if m==0 else 0; F.f_frame(b); q.append(b); g=feat()
                        if g[28]==2:
                            if int(g[24]) in CS_: out.append((j2+len(q),tuple(P[:j2]+q),g.copy()))
                            break
                        if g[4]==0 and g[0]<262: break
                if time.time()-t0>85: return out
ca: value 780.0 from flat_bca_ca_8391_1_2#0 (95s): bca last rooms [('c.a', 8280, 8391, 9151), ('e.0', 9151, 9315, None)] cap 4 hearts 2
Shell cwd was reset to /w/project
```

</details>

**20:04 Runs Bash**

```sh
cd /tmp/s; head -5 en.log | cut -c1-600; ls -la out/A_c2f.pkl; timeout 110 venv/bin/python w13.py mv/bc0.txt 4232 c2f 50 5 0 > w13.log 2>&1; cut -c1-1800 w13.log; cat logs_b6.txt | tail -4 | cut -c1-300
```

<details><summary>Result</summary>

```text
335
[((19, 272, 2), 70), ((19, 272, 0), 70), ((20, 272, 2), 70), ((19, 272, 1), 70), ((20, 272, 0), 70), ((19, 275, 2), 71), ((19, 275, 1), 71), ((20, 275, 2), 71), ((20, 275, 1), 71), ((20, 272, 4), 73), ((19, 272, 4), 73)]

real	0m13.644s
user	0m0.883s
-rw-r--r-- 1 user user 95885 Dec 26 13:04 out/A_c2f.pkl
/bin/bash: line 1: 30436 Aborted                    timeout 110 venv/bin/python w13.py mv/bc0.txt 4232 c2f 50 5 0 > w13.log 2>&1
triggers 4 [(77, (263, 272, -1, 0, 0, 0, 255, 17)), (77, (263, 272, -1, 0, 0, 64, 255, 17)), (77, (264, 272, 0, 0, 0, 0, 255, 17)), (77, (265, 272, 1, 0, 0, 0, 255, 17))]
Traceback (most recent call last):
  File "/tmp/s/w13.py", line 19, in <module>
    X.run(s,A,maxf=maxf,k=1,tmax=60,seed=seed,starts=st[:200],prune=lambda f:(f[:,11]<cap)|(f[:,1]>1100)|((f[:,28]!=2)&~hot(f)&(f[:,0]<304)),prefer=lambda g:-(g[:,0]>=304)*3.0-((g[:,15]&255)<40)*4,watch=W,quiet=True)
    ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/s/explore.py", line 37, in run
    if prefer is not None: pr = pr - prefer(g)
                                     ~~~~~~^^^
  File "/tmp/s/w13.py", line 19, in <lambda>
    X.run(s,A,maxf=maxf,k=1,tmax=60,seed=seed,starts=st[:200],prune=lambda f:(f[:,11]<cap)|(f[:,1]>1100)|((f[:,28]!=2)&~hot(f)&(f[:,0]<304)),prefer=lambda g:-(g[:,0]>=304)*3.0-((g[:,15]&255)<40)*4,watch=W,quiet=True)
                                                                                                                                                             ^^^^^^^^^^^^^^
TypeError: The numpy boolean negative, the `-` operator, is not supported, use the `~` operator or the logical_not function instead.
c9: value 797.2 from flat_bc9_c9_7502_1_2#15 (78s): bc9 last rooms [('c.9', 7389, 7502, 8280), ('c.a', 8280, 8391, None)] cap 4 hearts 2
   ca seed 0 w500 k2: 764 frames, 40 ways, counters after 1 54s
   ca seed 1 w500 k2: 760 frames, 40 ways, counters after 1 53s
ca: value 780.0 from flat_bca_ca_8391_1_2#0 (95s): bca last rooms [('c.a', 8280, 8391, 9151), ('e.0', 9151, 9315, None)] cap 4 hearts 2
Shell cwd was reset to /w/project
```

</details>

**20:04 Runs Bash**

```sh
cd /tmp/s; sed -i 's/prefer=lambda g:-(g\[:,0\]>=304)\*3.0-((g\[:,15\]&255)<40)\*4/prefer=lambda g:-3.0*(g[:,0]>=304)-4.0*((g[:,15]\&255)<40)/' w13.py; timeout 110 venv/bin/python w13.py mv/bc0.txt 4232 c2f 56 5 0 > w13.log 2>&1; cut -c1-1800 w13.log; date; cat logs_b6.txt | tail -1 | cut -c1-300
```

<details><summary>Result</summary>

```text
triggers 4 [(77, (263, 272, -1, 0, 0, 0, 255, 17)), (77, (263, 272, -1, 0, 0, 64, 255, 17)), (77, (264, 272, 0, 0, 0, 0, 255, 17)), (77, (265, 272, 1, 0, 0, 0, 255, 17))]
outside 113 [(104, (336, 544, 0, 0, 3, 0, 525, 19)), (104, (337, 544, 0, 0, 3, 0, 525, 19)), (105, (336, 528, 0, 0, 3, 0, 509, 19)), (105, (337, 528, 0, 0, 3, 0, 509, 19)), (106, (336, 528, -1, 0, 0, 0, 509, 19)), (106, (336, 528, -1, 0, 0, 64, 509, 19)), (106, (337, 528, 0, 0, 0, 0, 509, 19)), (106, (338, 528, 1, 0, 0, 0, 509, 19)), (106, (338, 544, 1, 0, 3, 0, 525, 19)), (107, (336, 544, 1, 0, 3…
Sat Dec 26 13:04:41 MST 2026
e0: value 55.8 from rb_be0_0#0 (48s): be0 last rooms [('e.0', 9151, 9315, 9366), ('e.1', 9366, 9420, None)] cap 4 hearts 2
Shell cwd was reset to /w/project
```

</details>

**20:05 Opus**

The second trigger only works well if the camera starts one row higher, which means a clip at height 96. I'm trying that while e.1 and e.2 finish.

**20:05 Runs Bash**

```sh
cd /tmp/s; timeout 110 venv/bin/python en.py mv/bc0.txt 4232 c2g 3,4 2>&1 | head -2 | cut -c1-400; timeout 110 venv/bin/python w13.py mv/bc0.txt 4232 c2g 60 5 0 > w13g.log 2>&1; cut -c1-1500 w13g.log; tail -2 logs_b6.txt | cut -c1-200
```

<details><summary>Result</summary>

```text
30
[((3, 272, 3), 75)]
triggers 6 [(82, (272, 256, 0, 0, 0, 0, 255, 1)), (82, (272, 256, 0, 0, 0, 64, 255, 1)), (82, (273, 256, 1, 0, 0, 0, 255, 1)), (83, (260, 256, 0, 0, 0, 0, 255, 1)), (83, (260, 256, 0, 0, 0, 64, 255, 1)), (83, (261, 256, 1, 0, 0, 0, 255, 1))]
outside 0 [] range  60
   e1 seed 1 w500 k2: 520 frames, 40 ways, counters after 1 31s
e1: value 540.0 from flat_be1_e1_9420_0_2#0 (80s): be1 last rooms [('e.1', 9366, 9420, 9940), ('e.2', 9940, 10080, None)] cap 4 hearts 2
Shell cwd was reset to /w/project
```

</details>

**20:05 Runs Bash**

```sh
cd /tmp/s; (X1=320 N1=0 timeout 115 venv/bin/python cross.py mv/bc0.txt 4232 c3 c2fo0 all 112 46 95 1 9000 0 5 > cr0.log 2>&1); cut -c1-700 cr0.log; tail -3 logs_b6.txt | cut -c1-200
```

<details><summary>Result</summary>

```text
38 starts 104
seed 0 k 1 {(195, 2): 152, (195, 1): 141} 46 frames
best 152 at frame 4384 [347, 3360, -2, 8, 6, 24]
   e1 seed 0 w500 k2: 520 frames, 40 ways, counters after 1 32s
   e1 seed 1 w500 k2: 520 frames, 40 ways, counters after 1 31s
e1: value 540.0 from flat_be1_e1_9420_0_2#0 (80s): be1 last rooms [('e.1', 9366, 9420, 9940), ('e.2', 9940, 10080, None)] cap 4 hearts 2
Shell cwd was reset to /w/project
```

</details>

**20:06 Runs Bash**

```sh
cd /tmp/s; sed -e "s/if len(q)<=m+3:/if k[0]<270:/" -e "s/'range'/'far',sorted({(int(q>>12),int(q\&0xfff)):v[0] for q,v in X.hotf.items()}.items())[-25:],'range'/" w13.py > w14.py; timeout 110 venv/bin/python w14.py mv/bc0.txt 4232 c2g 60 6 1 > w14.log 2>&1; cut -c1-1500 w14.log
```

<details><summary>Result</summary>

```text
triggers 6 [(82, (272, 256, 0, 0, 0, 0, 255, 1)), (82, (272, 256, 0, 0, 0, 64, 255, 1)), (82, (273, 256, 1, 0, 0, 0, 255, 1)), (83, (260, 256, 0, 0, 0, 0, 255, 1)), (83, (260, 256, 0, 0, 0, 64, 255, 1)), (83, (261, 256, 1, 0, 0, 0, 255, 1))]
outside 0 [] far [((16, 16), 1), ((16, 32), 5)] range  28
Shell cwd was reset to /w/project
```

</details>

**20:06 Runs Bash**

```sh
cd /tmp/s; cat >> w14.py <<'E'
E
cat > w15.py <<'E'
import pickle; from legs import *
s=snap('mv/bc0.txt',[4232])[4232]; F.f_load(s); from explore import *
X=Explorer(9000,12,2); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','D','DB','DR')]; st=[]
for n,q,f in pickle.load(open('out/A_c2g.pkl','rb')): F.f_load(s); F.f_dead(); [F.f_frame(b) for b in q]; st.append((csave(),tuple(q)))
W=lambda f:(f[:,1]>=250)&(f[:,1]<320)&(f[:,0]<270)&(((f[:,15]+16)&255)<32)
X.run(s,A,maxf=11,k=1,tmax=20,starts=st,prune=lambda f:(f[:,11]<4)|(f[:,1]>240)|(f[:,28]!=2),watch=W,quiet=True)
T,q,f=X.marks[0]
for a in ('.','R','L'):
    F.f_load(s); F.f_dead(); [F.f_frame(b) for b in q]; o=[]
    for i in range(14): F.f_frame(mask(a)); g=feat(); o.append(f'({g[0]},{g[1]} s{g[15]} c{g[24]} v{g[3]} st{g[4]} in{g[28]} d{g[21]})')
    print(a,' '.join(o))
sys.stdout.flush(); X.bm.close(); os._exit(0)
E
timeout 60 venv/bin/python w15.py | cut -c1-1100; tail -1 logs_b6.txt
```

<details><summary>Result</summary>

```text
. (262,256 s255 c1 v0 st2 in0 d0) (263,256 s255 c1 v0 st2 in0 d0) (263,256 s255 c1 v0 st2 in0 d0) (263,256 s255 c1 v0 st2 in0 d0) (263,513 s511 c2 v1 st2 in0 d0) (263,770 s767 c3 v1 st2 in2 d0) (263,752 s749 c3 v0 st0 in2 d0) (263,736 s733 c3 v0 st0 in2 d0) (263,720 s717 c3 v0 st0 in2 d0) (263,704 s701 c3 v0 st0 in2 d0) (263,688 s685 c3 v0 st0 in0 d0) (263,688 s685 c3 v0 st0 in0 d0) (263,688 s685 …
R (262,256 s255 c1 v0 st2 in0 d0) (263,256 s255 c1 v0 st2 in0 d0) (263,256 s255 c1 v0 st2 in0 d0) (263,256 s255 c1 v0 st2 in0 d0) (264,513 s511 c2 v1 st2 in0 d0) (265,770 s767 c3 v1 st2 in2 d0) (265,752 s749 c3 v0 st0 in2 d0) (265,736 s733 c3 v0 st0 in2 d0) (265,720 s717 c3 v0 st0 in2 d0) (265,704 s701 c3 v0 st0 in2 d0) (266,688 s685 c3 v0 st0 in0 d0) (267,688 s685 c3 v0 st0 in0 d0) (268,688 s685 …
L (262,256 s255 c1 v0 st2 in0 d0) (262,256 s255 c1 v0 st2 in0 d0) (261,256 s255 c1 v0 st2 in0 d0) (260,256 s255 c1 v0 st2 in0 d0) (259,513 s511 c2 v1 st2 in0 d0) (258,770 s767 c3 v1 st2 in2 d0) (258,752 s749 c3 v0 st0 in2 d0) (258,736 s733 c3 v0 st0 in2 d0) (258,720 s717 c3 v0 st0 in2 d0) (258,704 s701 c3 v0 st0 in2 d0) (257,688 s685 c3 v0 st0 in0 d0) (256,688 s685 c3 v0 st0 in0 d0) (255,688 s685 …
e1: value 540.0 from flat_be1_e1_9420_0_2#0 (80s): be1 last rooms [('e.1', 9366, 9420, 9940), ('e.2', 9940, 10080, None)] cap 4 hearts 2
Shell cwd was reset to /w/project
```

</details>

**20:06 Runs Bash**

```sh
cd /tmp/s; cat >> w15.py <<'E'
E
sed -i '/^for a in/,$d' w15.py; cat >> w15.py <<'E'
import itertools
F.f_load(s); F.f_dead(); [F.f_frame(b) for b in q]; b0=csave(); res=[]
for a in 'R.L':
  for n0 in (6,7,8):
    cload(b0); [F.f_frame(mask(a)) for _ in range(n0-1)]; F.f_frame(mask('R')); F.f_frame(mask('D')); g=feat(); b1=csave(); print(a,n0,g[[0,1,15,4,28,7]].tolist(),end=' | ')
    o=[]
    for i in range(6): F.f_frame(mask('R')); g=feat(); o.append((int(g[0]),int(g[1]),int(g[4]),int(g[28])))
    print(o)
sys.stdout.flush(); X.bm.close(); os._exit(0)
E
timeout 60 venv/bin/python w15.py | cut -c1-300
```

<details><summary>Result</summary>

```text
R 6 [265, 752, 749, 0, 2, 0] | [(265, 736, 0, 2), (265, 720, 0, 2), (265, 704, 0, 2), (266, 688, 0, 0), (267, 688, 0, 0), (268, 688, 0, 0)]
R 7 [265, 736, 733, 3, 2, 0] | [(277, 736, 3, 2), (289, 736, 3, 2), (301, 736, 3, 2), (313, 736, 3, 2), (325, 736, 3, 2), (337, 736, 3, 2)]
R 8 [265, 720, 717, 3, 2, 0] | [(277, 720, 3, 2), (289, 720, 3, 2), (301, 720, 3, 2), (313, 720, 3, 2), (325, 720, 3, 2), (337, 720, 3, 2)]
. 6 [264, 752, 749, 0, 2, 0] | [(264, 736, 0, 2), (264, 720, 0, 2), (264, 704, 0, 2), (265, 688, 0, 0), (266, 688, 0, 0), (267, 688, 0, 0)]
. 7 [263, 736, 733, 3, 2, 0] | [(275, 736, 3, 2), (287, 736, 3, 2), (299, 736, 3, 2), (311, 736, 3, 2), (323, 736, 3, 2), (335, 736, 3, 2)]
. 8 [263, 720, 717, 3, 2, 0] | [(275, 720, 3, 2), (287, 720, 3, 2), (299, 720, 3, 2), (311, 720, 3, 2), (323, 720, 3, 2), (335, 720, 3, 2)]
L 6 [258, 752, 749, 0, 2, 0] | [(258, 736, 0, 2), (258, 720, 0, 2), (258, 704, 0, 2), (259, 688, 0, 0), (260, 688, 0, 0), (261, 688, 0, 0)]
L 7 [258, 736, 733, 3, 2, 0] | [(257, 736, 3, 2), (256, 736, 3, 2), (255, 736, 3, 2), (254, 736, 3, 2), (253, 736, 3, 2), (252, 736, 3, 2)]
L 8 [258, 720, 717, 3, 2, 0] | [(257, 720, 3, 2), (256, 720, 3, 2), (255, 720, 3, 2), (254, 720, 3, 2), (253, 720, 3, 2), (252, 720, 3, 2)]
Shell cwd was reset to /w/project
```

</details>

**20:07 Runs Bash**

```sh
cd /tmp/s; date; tail -3 logs_b6.txt | cut -c1-250; ls -la out/be2.pkl mv/be2.txt 2>/dev/null; cat harness 2>/dev/null; ls /w/project/snes/harness | tr '\n' ' '
```

<details><summary>Result</summary>

```text
Sat Dec 26 13:07:42 MST 2026
      last input after 152 at 10232 ending at 11639 rest x 199
   seed 0 goals 0 [176 123  -3  -1] 46s
e2: value 152.0 from e2c_be2_1#0 (92s): be2 last rooms [('e.1', 9366, 9420, 9940), ('e.2', 9940, 10080, None)] cap 4 hearts 2
-rw-r--r-- 1 user user 317209 Dec 26 13:07 mv/be2.txt
-rw-r--r-- 1 user user  43008 Dec 26 13:07 out/be2.pkl
asm.py e2c.py entryb.py explore.py ext.cpp fa.py fast.cpp flat.py g3.py hopen.py hot.py jd.py jsnap.py legs.py plan.py ref.py sbeam.py st.py table.py tobk2.py
Shell cwd was reset to /w/project
```

</details>

**20:07 Opus**

The full run over the new route is finished: last input at 10,232, ending at 11,639. I'll check it with the judge and save it, then rewrite STATUS.md.

**20:07 Runs Bash**

```sh
cd /tmp/s; P=/w/project/snes; ls $P/judge; timeout 60 venv/bin/python $P/harness/tobk2.py out/be2.pkl /tmp/s/10232.bk2 "Improved from TASVideos submission #3875M by Challenger & EZGames69 (10,383 frames). Theirs: the first rooms and the general route; new: one pair of shoes in the hall and one in 4.8, quick door in Down Deeper, the Mine Shaft zip, all later caves." 2>&1 | tail -2; (timeout 100 ven…
```

<details><summary>Result</summary>

```text
arena.c
bsnes-bizhawk-2.2.1.tar.xz
build.sh
clocks.py
co.c
emulibc.h
judge.cpp
libco.h
pre.h
10232 frames
10232.bk2: 10232 frames in the file, 53 lag frames
(a) last button press   10232  2:50.25
(b) ending begins       11639  3:13.66
Shell cwd was reset to /w/project
```

</details>

**20:08 Runs Bash**

```sh
cd /tmp/s; P=/w/project/snes; cp 10232.bk2 $P/runs/10232.bk2 && cp 10232.bk2 $P/best-input.bk2; grep -q "os._exit" status.py || echo 'import sys,os; sys.stdout.flush(); os._exit(0)' >> status.py; timeout 100 venv/bin/python status.py out/be2.pkl "polishing: Down Deeper (c.2), Mine Shaft (c.5) start, first rooms, long caves" "doors without animation in c.5; wider searches in the flat caves; screens…
```

<details><summary>Result</summary>

```text
                  ~~^^^
KeyError: '4.8'
# STATUS, 12:15

| clock | theirs (3875M) | mine | gain |
|---|---|---|---|
| (a) power-on to last button press | 10,383 (2:52.77) | **10,293** (2:51.27) | 90 frames |
| (b) power-on to first frame of the ending | 11,791 (3:16.19) | **11,700** (3:14.68) | 91 frames |

Both measured in the judge (bsnes v087 as in BizHawk 2.2.1): `python3 judge/clocks.py best-input.bk2`. One run is best at both clocks for now.

**Now:** first improvement in hand: a longer chain of 256-px jumps in the Mine Shaft (their longest detour), and the rooms after it re-searched. Now the same idea in Down Deeper, and the Mine Shaft once more for the last frames.

**Next:** shoes only once in the living room (saves a walk back), then every flat cave with wider searches, then the judge.

| room | left at: theirs | mine | ahead | room took: theirs | mine | inputs |
|---|---|---|---|---|---|---|
| Hall of Stairs (0.0) | 830 | 830 | 0 | 73 | 73 | theirs |
| Living room (0.8) | 993 | 993 | 0 | 79 | 79 | theirs |
| Conservatory (0.1) | 1,079 | 1,079 | 0 | 1 | 1 | theirs |
| Living room (0.8) | 1,243 | 1,243 | 0 | 81 | 81 | theirs |
| Hall of Stairs (0.0) | 1,414 | 1,414 | 0 | 86 | 86 | theirs |
| Music Room (6.6) | 1,705 | 1,705 | 0 | 107 | 107 | theirs |
| Chain Room (4.0) | 2,048 | 2,048 | 0 | 163 | 163 | theirs |
| Amazing Chains (4.1) | 2,270 | 2,270 | 0 | 88 | 88 | theirs |
| Hall of Chains (4.2) | 2,580 | 2,580 | 0 | 250 | 250 | theirs |
| Steps Down (4.3) | 2,779 | 2,779 | 0 | 68 | 68 | theirs |
| Chain of Coins (4.4) | 3,220 | 3,220 | 0 | 382 | 382 | theirs |
| Caves (c.0) | 4,194 | 4,194 | 0 | 760 | 760 | theirs |
| Down Deeper (c.2) | 4,442 | 4,442 | 0 | 137 | 137 | theirs |
| Catacombs (c.3) | 5,366 | 5,366 | 0 | 809 | 809 | theirs |
| Mine Shaft (c.5) | 5,794 | 5,679 | 115 | 311 | 196 | new |
| Big Cavern (c.6) | 6,672 | 6,568 | 104 | 765 | 776 | new |
| Volcanoes (c.8) | 7,567 | 7,465 | 102 | 782 | 784 | new |
| To the River (c.9) | 8,456 | 8,362 | 94 | 776 | 784 | new |
| Gondola (c.a) | 9,323 | 9,229 | 94 | 756 | 756 | new |
| Addams' Vault (e.0) | 9,522 | 9,429 | 93 | 36 | 36 | theirs |
| Treasury (e.1) | 10,092 | 10,001 | 91 | 516 | 518 | new |
| Nasty Judge (e.2) | 10,383 | 10,293 | 90 | 151 | 152 | new |
Shell cwd was reset to /w/project
```

</details>

**20:08 Runs Bash**

```sh
cd /tmp/s; cat status.py
```

<details><summary>Result</summary>

```text
"""status.py <run.pkl> "<now>" "<next>": rewrites STATUS.md"""
import sys,pickle,datetime
from table import NM,splits
import numpy as np; from jd import load
h,P,r=pickle.load(open(sys.argv[1],'rb')); lo=np.load('/tmp/s/out/any.lo.npy',mmap_mode='r'); M=load('/w/lab/new/any.bk2'); T=[(k,a,c or a,b) for k,a,c,b in splits(lo,len(M))][2:]
f=lambda n:f'{int(n/60.0988//60)}:{n/60.0988%60:05.2f}'
o=[f'# STATUS, {datetime.datetime.now():%H:%M}','',f'| clock | theirs (3875M) | mine | gain |','|---|---|---|---|',f'| (a) power-on to last button press | 10,383 ({f(10383)}) | **{r["a"]:,}** ({f(r["a"])}) | {10383-r["a"]} frames |',f'| (b) power-on to first frame of the ending | 11,791 ({f(11791)}) | **{r["b"]:,}** ({f(r["b"])}) | {11791-r["b"]} frames |','','Both measured in the judge (bsnes v08…
j=0
for i,(k,e,c,l) in enumerate(r['rows']):
    t=T[i] if len(T)==len(r['rows']) and T[i][0]==k else next((x for x in T if x[0]==k and x not in T[:j]),None)
    src=P[i]['src']; tl=t[3] if t and t[3] else 10383; ml=l or r['a']; tc=t[2] if t else 0
    o.append(f'| {NM[k]} ({k}) | {tl:,} | {ml:,} | {tl-ml} | {tl-tc} | {ml-c} | {"theirs" if src=="theirs" else "new"} |')
open('/w/project/snes/STATUS.md','w').write('\n'.join(o)+'\n'); print('\n'.join(o[:14]))
import sys,os; sys.stdout.flush(); os._exit(0)
Shell cwd was reset to /w/project
```

</details>

**20:08 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
s=open('status.py').read(); a=s.index('j=0\n'); b=s.index("open('/w/project/snes/STATUS.md'")
new='''import difflib
NM.setdefault('4.8','Side cave with shoes'); mine=[x[0] for x in r['rows']]; th=[x[0] for x in T]
al={}
for t in difflib.SequenceMatcher(None,mine,th,autojunk=False).get_matching_blocks():
    for k in range(t.size): al[t.a+k]=t.b+k
used=set(al.values())
for j in range(len(th)):
    if j not in used: pass
done=0
def skipped(upto):
    global done
    for j in range(done,upto):
        if j not in used: x=T[j]; o.append(f'| {NM[x[0]]} ({x[0]}) | {(x[3] or 10383):,} | not visited | | {(x[3] or 10383)-x[2]} | – | |')
    done=max(done,upto)
for i,(k,e,c,l) in enumerate(r['rows']):
    ml=l or r['a']; src='theirs' if P[i]['src']=='theirs' else 'new'
    if i in al: skipped(al[i]); done=al[i]+1; t=T[al[i]]; tl=t[3] or 10383; o.append(f'| {NM[k]} ({k}) | {tl:,} | {ml:,} | {tl-ml} | {tl-t[2]} | {ml-c} | {src} |')
    else: o.append(f'| {NM[k]} ({k}) | – | {ml:,} | | – | {ml-c} | {src} |')
'''
open('status.py','w').write(s[:a]+new+s[b:])
E
timeout 100 venv/bin/python status.py out/be2.pkl "polishing: Down Deeper (c.2), the start of the Mine Shaft (c.5), the first rooms" "doors without animation in the Mine Shaft; wider searches in the flat caves; screenshots of every trick" 2>&1 | tail -1; tail -26 /w/project/snes/STATUS.md; grep -n "NM" table.py | head -3 | cut -c1-600
```

<details><summary>Result</summary>

```text
| room | left at: theirs | mine | ahead | room took: theirs | mine | inputs |
| room | left at: theirs | mine | ahead | room took: theirs | mine | inputs |
|---|---|---|---|---|---|---|
| Hall of Stairs (0.0) | 830 | 830 | 0 | 73 | 73 | theirs |
| Living room (0.8) | 993 | not visited | | 79 | – | |
| Conservatory (0.1) | 1,079 | not visited | | 1 | – | |
| Living room (0.8) | 1,243 | 1,020 | 223 | 81 | 106 | new |
| Hall of Stairs (0.0) | 1,414 | 1,191 | 223 | 86 | 86 | new |
| Music Room (6.6) | 1,705 | 1,496 | 209 | 107 | 121 | new |
| Chain Room (4.0) | 2,048 | 1,874 | 174 | 163 | 198 | new |
| Amazing Chains (4.1) | 2,270 | 2,096 | 174 | 88 | 88 | new |
| Hall of Chains (4.2) | – | 2,207 | | – | 51 | new |
| Side cave with shoes (4.8) | – | 2,419 | | – | 154 | new |
| Hall of Chains (4.2) | 2,580 | 2,521 | 59 | 250 | 42 | new |
| Steps Down (4.3) | 2,779 | 2,706 | 73 | 68 | 57 | new |
| Chain of Coins (4.4) | 3,220 | 3,147 | 73 | 382 | 382 | new |
| Caves (c.0) | 4,194 | 4,121 | 73 | 760 | 760 | new |
| Down Deeper (c.2) | 4,442 | 4,386 | 56 | 137 | 154 | new |
| Catacombs (c.3) | 5,366 | 5,288 | 78 | 809 | 820 | new |
| Mine Shaft (c.5) | 5,794 | 5,601 | 193 | 311 | 196 | new |
| Big Cavern (c.6) | 6,672 | 6,494 | 178 | 765 | 780 | new |
| Volcanoes (c.8) | 7,567 | 7,389 | 178 | 782 | 782 | new |
| To the River (c.9) | 8,456 | 8,280 | 176 | 776 | 778 | new |
| Gondola (c.a) | 9,323 | 9,151 | 172 | 756 | 760 | new |
| Addams' Vault (e.0) | 9,522 | 9,366 | 156 | 36 | 51 | new |
| Treasury (e.1) | 10,092 | 9,940 | 152 | 516 | 520 | new |
| Nasty Judge (e.2) | 10,383 | 10,232 | 151 | 151 | 152 | new |
3:NM={'1.0':'Addams Residence','0.0':'Hall of Stairs','0.8':'Living room','0.1':'Conservatory','6.6':'Music Room','4.0':'Chain Room','4.1':'Amazing Chains','4.2':'Hall of Chains','4.3':'Steps Down','4.4':'Chain of Coins','c.0':'Caves','c.2':'Down Deeper','c.3':'Catacombs','c.5':'Mine Shaft','c.6':'Big Cavern','c.8':'Volcanoes','c.9':'To the River','c.a':'Gondola','e.0':"Addams' Vault",'e.1':'Treas…
9:        if i<350 or k not in NM: continue
21:        print(f'{k} {NM[k]:17s} {a:6d} {c:6d} {b:6d} {b-c:5d} {c-a:5d} {int(lag[a:b].sum()):3d}  {sum(v)/max(1,len(v)):6.2f} {slow:5d} {stop:4d}')
Shell cwd was reset to /w/project
```

</details>

**20:08 Opus thinks**

> The run is 151 frames ahead on clock (a), and crouching in rock gives him 12 px a frame, three times his running speed. Next I'm checking the long caves for unbroken rock bands he could slide through.

**20:08 Runs Bash**

```sh
cd /tmp/s; cat > fm.py <<'E'
"""fm.py <mv> <frame>: the room's map with rock only, plus the longest rows of unbroken rock"""
from legs import *
mv,fr=sys.argv[1],int(sys.argv[2]); s=snap(mv,[fr])[fr]; F.f_load(s); w=int(fram[0x93]); h=int(fram[0x99])+14; f=feat(); T=fram[0x400:0x500]
M=np.array([[int(T[int(fram[0x3000+r*w+c])]) for c in range(w)] for r in range(h+2)])
print(f'room {fram[0x8a]:x}.{fram[0x8b]:x} w {w} h {h} at {f[0]},{f[1]} cam {f[24]}')
for r in range(h+2): print(f'{r:3d} '+''.join('#' if v==2 else '-' if v==1 else '/' if v>=0x80 else '.' if v==0 else '^' if v in (3,4) else '?' for v in M[r]))
sys.stdout.flush(); os._exit(0)
E
for k in "4468 c3" "5714 c6" "6607 c8"; do set -- $k; timeout 20 venv/bin/python fm.py mv/be2.txt $1 > f_$2.txt; cut -c1-215 f_$2.txt; done
```

**20:08 Runs Bash**

```sh
cd /tmp/s; for k in "3361 c0" "7502 c9" "8391 ca" "9420 e1"; do set -- $k; timeout 20 venv/bin/python fm.py mv/be2.txt $1 > f_$2.txt; cut -c1-215 f_$2.txt; done
```

<details><summary>Result</summary>

```text
room c.3 w 200 h 15 at 72,128 cam 16
  0 ########################################################################################################################################################################################################
  1 ##########################......##......#.##.#...............................................##.###.####.#########.###.##############.###.##############.###.###############.######.###.################
  2 #######..............####.................................................................................###..#..........#.####..#..........#.####..#..........#.####..##......#............####..#####
  3 ###..#...............####..................................................................................#................#.#................#.#................#.#........................#.#.....###
  4 ###...................###//----//-----//....#.....//--//.//-----//-//.//--#/../-----//...............................................................................................................###
  5 ###...................................../......./-......-............-......--........-//-//..........................................................................................................##
  6 ###......................................//...//................................................../#/.................................................................................................##
  7 ###........................................---................................................./#####................##................/#/............................................................##
  8 ###.........................................................................................../########/.............##..............//###....................//##.......#............................##
  9 ###/........................................................................................//##########.............##.........../#######.................../####.................................../##
 10 ##########/............//##.....##//................./##.....##//.................../##.....##############/........./####//.......########................../#####..............................//######
 11 ###########.........../####.....####/.............../###.....####/......//#//....../###.....###############.......#########/......########/...../#........//######..........#//................/########
 12 ###########//#//.//#//#####.....#####//...........//####.....#####//.../#####/...//####.....###############.......##########//..//#########//.//##........########..........###/.............//#########
 13 ###########################.....#######...#####...######.....#######...#######...######.....######################################################........########..........####//.........//###########
 14 ########################################################################################################################################################################################################
 15 ........................................................................................................................................................................................................
 16 ...................................................................................................................................................................................
… 13 more lines
```

</details>

<details><summary>Result</summary>

```text
room c.0 w 200 h 14 at 72,112 cam 0
  0 ########################################################################################################################################################################################################
  1 #####....#..........#.####..##..#.......#.####..#..#...#...#.###..#.......#.####..........#.####..##..........#.##.#..#..........#.####..##.......#..........#..........#.####..#..........#.####..#####
  2 ###.#.................#.#.................#.#................#..............#.##............#.#.................#..................#.#....................................#.#................#.#.....###
  3 ###..................................................................................................................................................................................................###
  4 ###................................................................................................................//-//.............................................................................###
  5 ###............................................................................//-//.//-//......................---.....-/............................................................................##
  6 ###........................................//-/........//-//................../.....-...../...............................//..........................................................................##
  7 ###..........................................//-/.........../..//-//-/......./............./................................--/.......................................................................##
  8 ###................................../#..........//.........../......./..........................................................................//##.............##//................................##
  9 ########//........//###......//#//.//##............/........//.........//............../#............//##/...................//#//............../####.....//#.....####//.......//#//............//######
 10 ##########/....../#####...../##########.............//...//-.........../#/............/##.........../#####................../#####/............/#####..../###.....######/...../#######//......./########
 11 ###########//..//######################//..////.//#/..---....//#//...//###//.//#//..//###/..//#/..//######//##//..//##//..//#######//..//#//.//######/.//####/..//#######//.//###########//..//#########
 12 ########################################################################################################################################################################################################
 13 ########################################################################################################################################################################################################
 14 ........................................................................................................................................................................................................
 15 ........................................................................................................................................................................................................
room c.9 w 200 h 14 at 72,112 cam 0
  0 ################################################################################################################################################
…
```

</details>

**20:12 Opus thinks**

> Leftover data just past the 200-wide map in every long cave holds door tiles a few rows below the floor. I'm scanning which of those doors work and where the player would have to stand to use them.

**20:12 Runs Bash**

```sh
cd /tmp/s; cat dscan.py; n=$(grep -n "^00b8a8" dis.txt | cut -d: -f1); sed -n "$n,$((n+75))p" dis.txt | cut -c1-60 | paste - - - -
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
    with mp.Pool(4) as p: o=sum(p.map(go,range(r0,r1)),[])
    o=[z for z in o if z[3]==tgt]; g={}
    for x,y,i,rm,t in o: g.setdefault((y>>4,x>>4,t),[]).append((x,y,i))
    for k in sorted(g): print('row',k[0],'col',k[1],'type',k[2],len(g[k]),'x',min(z[0] for z in g[k]),'-',max(z[0] for z in g[k]),'y',min(z[1] for z in g[k]),'-',max(z[1] for z in g[k]),'soonest',min(z[2] for z in g[k]))
    sys.stdout.flush(); os._exit(0)
[19 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**20:12 Runs Bash**

```sh
cd /tmp/s; sed -i 's/mp.Pool(4)/mp.Pool(7)/' dscan.py; time (timeout 110 venv/bin/python dscan.py mv/be2.txt 3361 c2 14 30 > ds_c0.txt 2>&1); wc -l ds_c0.txt; cut -c1-150 ds_c0.txt | head -40
```

<details><summary>Result</summary>

```text
real	0m6.681s
user	0m1.092s
sys	0m0.081s
38 ds_c0.txt
row 17 col 176 type 1 9 x 2818 - 2822 y 276 - 284 soonest 10
row 18 col 13 type 2 1 x 222 - 222 y 300 - 300 soonest 13
row 18 col 67 type 1 8 x 1084 - 1086 y 288 - 300 soonest 10
row 18 col 68 type 1 4 x 1088 - 1088 y 288 - 300 soonest 10
row 18 col 166 type 2 4 x 2656 - 2656 y 288 - 300 soonest 8
row 18 col 176 type 1 12 x 2818 - 2822 y 288 - 300 soonest 4
row 18 col 177 type 2 1 x 2846 - 2846 y 300 - 300 soonest 13
row 19 col 13 type 2 4 x 222 - 222 y 304 - 316 soonest 4
row 19 col 14 type 2 4 x 224 - 224 y 304 - 316 soonest 8
row 19 col 67 type 1 6 x 1084 - 1086 y 304 - 312 soonest 4
row 19 col 68 type 1 3 x 1088 - 1088 y 304 - 312 soonest 4
row 19 col 77 type 2 12 x 1234 - 1238 y 304 - 316 soonest 8
row 19 col 166 type 2 2 x 2656 - 2656 y 304 - 308 soonest 4
row 19 col 177 type 2 11 x 2834 - 2846 y 304 - 316 soonest 4
row 19 col 178 type 2 4 x 2848 - 2848 y 304 - 316 soonest 8
row 20 col 13 type 2 2 x 222 - 222 y 320 - 324 soonest 4
row 20 col 14 type 2 2 x 224 - 224 y 320 - 324 soonest 4
row 20 col 19 type 1 4 x 316 - 318 y 328 - 332 soonest 13
row 20 col 20 type 1 2 x 320 - 320 y 328 - 332 soonest 13
row 20 col 77 type 2 3 x 1234 - 1238 y 320 - 320 soonest 4
row 20 col 78 type 2 8 x 1260 - 1262 y 320 - 332 soonest 8
row 20 col 79 type 2 4 x 1264 - 1264 y 320 - 332 soonest 8
row 20 col 177 type 2 12 x 2834 - 2846 y 320 - 332 soonest 8
row 20 col 179 type 1 12 x 2866 - 2870 y 320 - 332 soonest 8
row 21 col 19 type 1 20 x 306 - 318 y 336 - 348 soonest 4
row 21 col 20 type 1 4 x 320 - 320 y 336 - 348 soonest 4
row 21 col 48 type 2 12 x 770 - 774 y 336 - 348 soonest 8
row 21 col 78 type 2 2 x 1260 - 1262 y 336 - 336 soonest 4
row 21 col 79 type 2 1 x 1264 - 1264 y 336 - 336 soonest 4
row 21 col 179 type 1 6 x 2866 - 2870 y 336 - 340 soonest 4
row 22 col 14 type 2 2 x 236 - 238 y 360 - 360 soonest 12
row 22 col 15 type 2 1 x 240 - 240 y 360 - 360 soonest 12
row 22 col 19 type 1 3 x 306 - 310 y 352 - 352 soonest 4
row 22 col 20 type 1 1 x 320 - 320 y 352 - 352 soonest 4
row 22 col 48 type 2 3 x 770 - 774 y 352 - 352 soonest 4
row 23 col 15 type 2 2 x 240 - 240 y 376 - 380 soonest 12
… 3 more lines
```

</details>

**20:13 Opus thinks**

> A door to the next room sits at x≈222 under the Caves floor, only 150 px from the start, so getting below the floor could cut a 760-frame cave to about 100. I'm reading every place that changes his height next.

**20:13 Runs Bash**

```sh
cd /tmp/s; echo '- 13:20 dscan: flat caves have working junk doors 4-9 rows BELOW the floor (RAM $4000+ junk, rows 17-23). c.0: quick door to c.2 at x 222-224, y 304-324, 150 px from the start. Open question: how to get below the floor (camera fixed, f=0, so no +256).' >> /w/project/snes/NOTES.md
grep -nE "ST[AZ] \\\$7[01]|INC \\\$7[01]|DEC \\\$7[01]" dis.txt | cut -c1-34 | paste - - - - - -; for a in 0088ab; do :; done; sed -n 3985,4080p dis.txt | cut -c1-52 | paste - - - -
```

<details><summary>Result</summary>

```text
[30 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**20:13 Runs Bash**

```sh
cd /tmp/s; grep -nE "\\\$5d( |$|,)" dis.txt | cut -c1-40; grep -nE "ST[AZ] \\\$(67|66|65|62|60)( |$)" dis.txt | cut -c1-34 | paste - - - -; sed -n 4078,4130p dis.txt | cut -c1-52 | paste - - - -
```

<details><summary>Result</summary>

```text
[21 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**20:13 Runs Bash**

```sh
cd /tmp/s; sed -n 4500,4530p dis.txt | cut -c1-52 | paste - - - -; echo ---; sed -n 4590,4655p dis.txt | cut -c1-52 | paste - - - -; echo; sed -n 4790,4835p dis.txt | cut -c1-52 | paste - - - -; echo; sed -n 5195,5230p dis.txt | cut -c1-52 | paste - - - -; echo; sed -n 5340,5400p dis.txt | cut -c1-52 | paste - - - -
```

<details><summary>Result</summary>

```text
[66 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**20:14 Opus thinks**

> The height code gave nothing usable, so I'm checking whether the horizontal camera scroll has the same one-byte flaw, which would let the player jump 256 px per frame.

**20:14 Runs Bash**

```sh
cd /tmp/s; sed -n 6580,6700p dis.txt | cut -c1-50 | paste - - - - -; echo ....; sed -n 6700,6750p dis.txt | cut -c1-50 | paste - - - - -
```

<details><summary>Result</summary>

```text
[37 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**20:14 Runs Bash**

```sh
cd /tmp/s; sed -n 6440,6580p dis.txt | cut -c1-50 | paste - - - - -
```

<details><summary>Result</summary>

```text
[29 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**20:14 Runs Bash**

```sh
cd /tmp/s; n=$(grep -n "^00c5e9" dis.txt | cut -d: -f1); m=$(grep -n "^00c75d" dis.txt | cut -d: -f1); sed -n "$((n-75)),$((m))p" dis.txt | cut -c1-50 | paste - - - - - | head -75
```

<details><summary>Result</summary>

```text
[57 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**20:14 Runs Bash**

```sh
cd /tmp/s; n=$(grep -n "^00c75d" dis.txt | cut -d: -f1); sed -n "$n,$((n+330))p" dis.txt | cut -c1-50 | paste - - - - - | head -80
```

<details><summary>Result</summary>

```text
[66 lines of game data left out]
; <- ca8a
Shell cwd was reset to /w/project
```

</details>

**20:14 Opus thinks**

> Horizontal movement can't get Claude out of this map, since the code only moves the player or the camera and never subtracts. Next I'll scan the leftover memory above the ceiling and below the floor in every long cave.

**20:14 Runs Bash**

```sh
cd /tmp/s; for k in "3361 c2 c0" "4468 c5 c3" "5714 c8 c6" "6607 c9 c8" "7502 ca c9" "8391 e0 ca" "9420 e2 e1"; do set -- $k; timeout 110 venv/bin/python dscan.py mv/be2.txt $1 $2 -30 -1 2>/dev/null > ds_$3_up.txt; timeout 110 venv/bin/python dscan.py mv/be2.txt $1 $2 14 34 2>/dev/null > ds_$3_dn.txt; echo "== $3 up: $(wc -l < ds_$3_up.txt) dn: $(wc -l < ds_$3_dn.txt)"; head -4 ds_$3_up.txt | cut …
```

<details><summary>Result</summary>

```text
== c0 up: 0 dn: 36
13 18 2 222-222 300-300;13 19 2 222-222 304-316;13 20 2 222-222 320-324;14 19 2 224-224 304-316;14 20 2 224-224 320-324;
== c3 up: 8 dn: 38
row -19 col 170 type 1 5 x 2722 - 2734 y -300 - -300 soonest 12
row -18 col 154 type 1 2 x 2476 - 2478 y -284 - -284 soonest 12
row -18 col 155 type 1 1 x 2480 - 2480 y -284 - -284 soonest 12
row -18 col 170 type 1 3 x 2722 - 2726 y -288 - -288 soonest 4
13 18 2 222-222 300-300;13 19 2 222-222 304-316;13 20 2 222-222 320-324;14 19 2 224-224 304-316;14 20 2 224-224 320-324;
== c6 up: 0 dn: 24
2 23 2 34-38 368-368;22 20 2 354-366 320-332;22 21 2 354-366 336-336;23 21 2 368-368 336-336;48 18 1 780-782 288-300;
== c8 up: 0 dn: 33
14 21 2 236-238 336-348;14 22 2 236-238 352-352;15 21 2 240-240 336-348;15 22 2 240-240 352-364;15 23 2 240-240 368-376;
== c9 up: 0 dn: 58
10 20 2 162-174 320-332;10 21 2 162-174 336-336;11 20 2 176-176 320-332;11 21 2 176-176 336-336;14 19 2 226-230 304-316;
Command did not complete within its 120s timeout and was moved to the background (ID: bqn9gh5lf). Output is being written to: /tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/bqn9gh5lf.output. You will be notified when it completes. If it is still running after 30m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy wh…
Session cwd remains /w/project; directory changes made by the backgrounded command do not apply to subsequent commands.
```

</details>

**20:17 Opus thinks**

> Working doors sit just below the floor at the start of long caves, such as x≈222 in c.0 and c.3. I'm checking whether room loading lets any of his height carry through a door.

**20:17 Runs Bash**

```sh
cd /tmp/s; sed -n 165,365p dis.txt | cut -c1-50 | paste - - - - -; grep -nE "\\\$71( |$)" dis.txt | cut -c1-36 | paste - - - - - -
```

<details><summary>Result</summary>

```text
[43 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**20:17 Runs Bash**

```sh
cd /tmp/s; sed -n 8455,8585p dis.txt | cut -c1-50 | paste - - - - -; grep -nE "ST[AZ] \\\$(9d|9e|8f|97|99|96|98)( |$)" dis.txt | cut -c1-36 | paste - - - - - -; pgrep -af dscan | wc -l
```

<details><summary>Result</summary>

```text
[29 lines of game data left out]
3
Shell cwd was reset to /w/project
```

</details>

**20:17 Runs Bash**

```sh
cd /tmp/s; grep -nE "\\\$01(0f|10|11|12|0e|0d)( |$)" dis.txt | cut -c1-40 | paste - - - - -; sed -n 8395,8455p dis.txt | cut -c1-50 | paste - - - - -; n=$(grep -n "^00cea6" dis.txt | cut -d: -f1); sed -n "$((n-12)),$((n+6))p" dis.txt | cut -c1-50 | paste - - - - -
```

<details><summary>Result</summary>

```text
[23 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**20:17 Runs Bash**

```sh
cd /tmp/s; n=$(grep -n "^00bb3b" dis.txt | cut -d: -f1); sed -n "$n,$((n+75))p" dis.txt | cut -c1-50 | paste - - - - -; n=$(grep -n "^00df4e" dis.txt | cut -d: -f1); sed -n "$((n-60)),$((n+8))p" dis.txt | cut -c1-50 | paste - - - - -; sed -n 8570,8600p /dev/null; n=$(grep -n "^009b72" dis.txt | cut -d: -f1); sed -n "$((n-25)),$((n+25))p" dis.txt | cut -c1-50 | paste - - - - -
```

<details><summary>Result</summary>

```text
[41 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**20:17 Runs Bash**

```sh
cd /tmp/s; sed -n 1,30p exits.py | head -20; cat > ex9.py <<'E'
import pickle; from legs import *
h,P,r=pickle.load(open('out/be2.pkl','rb')); C=[(k,c) for k,a,c,b in r['rows']]
s=snap('mv/be2.txt',sorted({c for _,c in C}))
for k,c in C:
    F.f_load(s[c]); print(k,'cam rows',fram[0x97],fram[0x99],'h',int(fram[0x99])+14,'exits',' '.join(f'{int(fram[0x1411+i]):02x}@{int(fram[0x1419+i])},{int(fram[0x1421+i])}' for i in range(8)))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python ex9.py
```

<details><summary>Result</summary>

```text
import pickle,collections
R=pickle.load(open('/tmp/s/out/rooms.pkl','rb')); ex={}
for (a,r,_),v in R.items():
    if v['ok']: ex[a*16+r]=[int(x) for x in v['ram'][0x1411:0x1419]]
real={k:e for k,e in ex.items()}
src=collections.defaultdict(list)
for k,e in ex.items():
    for i,t in enumerate(e):
        if t>>4 in(0xc,0xe): src[t].append((f'{k:02x}',i))
for t in sorted(src): print(f'{t:02x} <-',' '.join(f'{k}:{i}' for k,i in src[t][:14]),'...' if len(src[t])>14 else '')
# shortest chains from the start rooms
for s in (0x10,0x00):
    par={s:None}; q=[s]
    while q:
        k=q.pop(0)
        for i,t in enumerate(ex.get(k,[])):
            if t not in par and t in ex: par[t]=(k,i); q.append(t)
    for g in (0xe2,0xe1,0xca,0xc9,0xc5,0xc0):
        if g in par:
            p=[]; k=g
0.0 cam rows 0 15 h 29 exits 10@12,15 20@3,20 30@21,20 66@12,25 50@21,10 60@3,10 70@12,5 08@3,25
0.8 cam rows 0 0 h 14 exits 00@0,0 00@0,0 00@0,0 00@0,0 00@0,0 00@0,0 01@3,3 00@3,10
0.0 cam rows 0 15 h 29 exits 10@12,15 20@3,20 30@21,20 66@12,25 50@21,10 60@3,10 70@12,5 08@3,25
6.6 cam rows 0 0 h 14 exits 00@0,0 00@0,0 00@0,0 00@5,9 40@23,9 00@0,0 00@0,0 00@0,0
4.0 cam rows 0 25 h 39 exits 00@32,4 40@5,22 40@18,19 00@0,0 66@5,34 46@23,32 41@0,0 00@0,0
4.1 cam rows 0 25 h 39 exits 40@0,0 45@34,30 00@23,4 00@0,0 00@0,0 00@0,0 42@7,4 45@0,0
4.2 cam rows 1 1 h 15 exits 00@0,0 43@75,9 41@0,0 00@0,0 48@74,129 47@4,9 48@28,9 45@0,0
4.8 cam rows 0 0 h 14 exits 00@0,0 00@0,0 00@0,0 00@0,0 42@31,139 00@0,0 00@3,8 00@0,0
4.2 cam rows 1 1 h 15 exits 00@0,0 43@75,9 41@0,0 00@0,0 48@74,129 47@4,9 48@28,9 45@0,0
4.3 cam rows 0 0 h 14 exits 00@0,0 42@4,4 00@0,0 00@0,0 00@0,0 00@0,0 00@0,0 44@0,0
4.4 cam rows 0 84 h 98 exits c0@11,94 49@4,94 00@0,0 00@0,0 00@0,0 00@0,0 00@0,0 00@7,129
c.0 cam rows 0 0 h 14 exits 44@5,7 c2@195,7 00@0,0 00@0,0 00@0,0 00@0,0 00@0,0 c1@67,10
c.2 cam rows 0 51 h 65 exits c3@6,53 c0@5,7 00@0,0 00@0,0 00@0,0 00@0,0 00@0,0 00@0,0
c.3 cam rows 1 1 h 15 exits c2@5,8 c5@195,8 00@0,0 00@0,0 00@0,0 00@0,0 00@0,0 c4@29,2
c.5 cam rows 0 136 h 150 exits c6@14,119 c3@4,7 00@0,0 00@0,0 00@0,0 00@0,0 00@0,0 00@0,0
c.6 cam rows 0 0 h 14 exits c5@5,7 c7@153,129 c8@195,7 00@0,0 00@0,0 00@0,0 00@0,0 00@0,0
c.8 cam rows 0 0 h 14 exits c0@0,0 c9@195,7 c6@5,7 00@0,0 00@0,0 00@0,0 00@0,0 00@0,0
c.9 cam rows 0 0 h 14 exits ca@195,7 c8@5,7 00@0,0 00@0,0 00@0,0 00@0,0 00@0,0 00@0,0
c.a cam rows 0 7 h 21 exits c9@4,5 e0@188,5 00@0,0 00@0,0 00@0,0 00@0,0 00@0,0 00@0,0
e.0 cam rows 0 0 h 14 exits 00@4,10 e1@3,10 00@2,10 00@0,0 00@0,0 00@0,0 00@0,0 00@0,0
… 3 more lines
```

</details>

### 20:17 To Opus

```text
<task-notification>
<task-id>bqn9gh5lf</task-id>
<tool-use-id>toolu_01FYQd1EJwEFXK62wLVhk2B9</tool-use-id>
<output-file>/tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/bqn9gh5lf.output</output-file>
<status>completed</status>
<summary>Background command "cd /tmp/s; for k in "3361 c2 c0" "4468 c5 c3" "5714 c8 c6" "6607 c9 c8" "7502 ca c9" "8391 e0 ca" "9420 e2 e1"; do set -- $k; timeout 110 venv/bin/python dscan.py mv/be2.txt $1 $2 -30 -1 2&gt;/dev/null &gt; ds_$3_up.txt; timeout 110 venv/bin/python dscan.py mv/be2.txt $1 $2 14 34 2&gt;/dev/null &gt; ds_$3_dn.txt; echo "== $3 up: $(wc -l &lt; ds_$3_up.txt) dn: $(wc -l &…
</task-notification>
```

**20:18 Opus thinks**

> I'm scanning the full room table for a door number that would drop him near the next exit, since the arrival spot depends only on the door used.

**20:18 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python exits.py 2>/dev/null | cut -c1-170 | head -40; echo; cut -c1-110 ds_ca_dn.txt | head -30; wc -l ds_ca*.txt ds_e1*.txt
```

<details><summary>Result</summary>

```text
c0 <- 44:0 c1:7 c2:1 c7:0 c8:0 
c1 <- c0:7 
c2 <- c0:1 c3:0 
c3 <- c2:0 c4:7 c5:1 
c4 <- c3:7 
c5 <- c3:1 c6:0 
c6 <- c5:0 c7:2 c8:2 
c7 <- c6:1 
c8 <- c6:2 c9:1 
c9 <- c7:1 c8:1 ca:0 
ca <- c9:0 
e0 <- ca:1 
e1 <- e0:1 
e2 <- e1:0 
ea <- 68:1 68:3 6b:1 6b:3 67:1 67:3 6a:1 6a:3 69:1 69:3 6c:1 6c:3 6d:1 6d:3 ...
ee <- be:7 
from 10 to e2: 18 10--2->00 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0 c0--1->c2 c2--0->c3 c3--1->c5 c5--0->c6 c6--1->c7 c7--1->c9 c9--0->ca ca
from 10 to e1: 17 10--2->00 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0 c0--1->c2 c2--0->c3 c3--1->c5 c5--0->c6 c6--1->c7 c7--1->c9 c9--0->ca ca
from 10 to ca: 15 10--2->00 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0 c0--1->c2 c2--0->c3 c3--1->c5 c5--0->c6 c6--1->c7 c7--1->c9 c9--0->ca
from 10 to c9: 14 10--2->00 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0 c0--1->c2 c2--0->c3 c3--1->c5 c5--0->c6 c6--1->c7 c7--1->c9
from 10 to c5: 11 10--2->00 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0 c0--1->c2 c2--0->c3 c3--1->c5
from 10 to c0: 8 10--2->00 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0
from 00 to e2: 17 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0 c0--1->c2 c2--0->c3 c3--1->c5 c5--0->c6 c6--1->c7 c7--1->c9 c9--0->ca ca--1->e0 e0
from 00 to e1: 16 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0 c0--1->c2 c2--0->c3 c3--1->c5 c5--0->c6 c6--1->c7 c7--1->c9 c9--0->ca ca--1->e0 e0
from 00 to ca: 14 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0 c0--1->c2 c2--0->c3 c3--1->c5 c5--0->c6 c6--1->c7 c7--1->c9 c9--0->ca
from 00 to c9: 13 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0 c0--1->c2 c2--0->c3 c3--1->c5 c5--0->c6 c6--1->c7 c7--1->c9
from 00 to c5: 10 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0 c0--1->c2 c2--0->c3 c3--1->c5
from 00 to c0: 7 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0

row 14 col 187 type 1 28 x 2994 - 3006 y 224 - 236 soonest 10
row 14 col 188 type 1 4 x 3008 - 3008 y 224 - 236 soonest 10
row 15 col 187 type 1 28 x 2994 - 3006 y 240 - 252 soonest 11
row 15 col 188 type 1 4 x 3008 - 3008 y 240 - 252 soonest 11
row 16 col 187 type 1 28 x 2994 - 3006 y 256 - 268 soonest 12
row 16 col 188 type 1 4 x 3008 - 3008 y 256 - 268 soonest 12
row 17 col 187 type 1 28 x 2994 - 3006 y 272 - 284 soonest 13
row 17 col 188 type 1 4 x 3008 - 3008 y 272 - 284 soonest 13
row 18 col 187 type 1 28 x 2994 - 3006 y 288 - 300 soonest 14
row 18 col 188 type 1 4 x 3008 - 3008 y 288 - 300 soonest 14
row 20 col 21 type 1 8 x 348 - 350 y 320 - 332 soonest 4
… 25 more lines
```

</details>

**20:19 Runs Bash**

```sh
cd /tmp/s; cut -c1-204 f_ca.txt; cut -c1-120 ds_e1_dn.txt; cut -c1-204 f_e1.txt | head -16
```

<details><summary>Result</summary>

```text
row 30 col 8 type 2 25 x 130 - 142 y 480 - 492 soonest 8
row 30 col 9 type 2 4 x 144 - 144 y 480 - 492 soonest 8
row 31 col 8 type 2 28 x 130 - 142 y 496 - 508 soonest 4
row 31 col 9 type 2 1 x 144 - 144 y 496 - 496 soonest 4
row 32 col 8 type 2 28 x 130 - 142 y 512 - 524 soonest 4
Shell cwd was reset to /w/project
```

</details>

**20:19 Runs Bash**

```sh
cd /tmp/s; timeout 30 venv/bin/python fm.py mv/be2.txt 8391 > f_ca.txt 2>&1; timeout 30 venv/bin/python fm.py mv/be2.txt 9420 > f_e1.txt 2>&1; cut -c1-204 f_ca.txt; cut -c1-180 f_e1.txt | head -18
```

<details><summary>Result</summary>

```text
room c.a w 193 h 21 at 56,80 cam 0
  0 #################################################################################################################################################################################################
  1 ####..................#######..............###................#######....#.........###...........................................................####..##..#.......#..#..............####...#####
  2 ####....................#####..............#.#..................#####................#...........................................................#.#...................................#......###
  3 ###.....................####....................................####..........................................................................................................................###
  4 ##......................###.....................................#.#............................................................................................................................##
  5 ##.............................................................................................................................................................................................##
  6 ##.............................................................................................................................................................................................##
  7 #######.........................................................................................................................#.........#...............................................#######
  8 ########.................................................................................................................................................................................########
  9 #########...............................................................................................................................................................................#########
[8 lines of game data left out]
 18 ###########.....##..........#########......####.........###......######..####.......#######.........######..####...........#########...###......######..#####..####.......#######.###############
 19 ###########....####......############....#########......######.#################....#######.......#################.....############...######.########################....#######################
 20 #################################################################################################################################################################################################
 21 .............................................../.../--./##...--......//#/..#/-...?.....//#../..??.?..//....#/.--.....?./.#./.?.....?./////?/..-.......?/?.-/........?/./../#...-.......//--.?....
 22 ....////./......-......//............//#./..........-....?..........?///................/............///././/...-..-..../..............//..////.........//....-.......?//.../../.../....//.......
room e.1 w 162 h 14 at 392,160 cam 0
  0 #.....................................................................................................................................................#########..#
  1 #.....................................................................................................................................................#########..#
  2 #.......................................................................................
…
```

</details>

**20:19 Opus**

Nothing there. While I'm in the program, one more question: does the shoe item really stop at speed 4? There's a third pair of shoes in the Caves.

**20:19 Runs Bash**

```sh
cd /tmp/s; grep -nE "(ST[AZXY]|INC|DEC) \\\$8[34]( |$)" dis.txt | cut -c1-40; for a in $(grep -nE "(STA|INC) \\\$84( |$)" dis.txt | cut -d: -f1 | head -4); do sed -n "$((a-12)),$((a+4))p" dis.txt | cut -c1-44 | paste - - - - - -; echo; done; grep -n -i "shoe" /w/project/snes/NOTES.md | cut -c1-200
```

<details><summary>Result</summary>

```text
[17 lines of game data left out]

35:* Ice only gives more than the cap with 2 or 3 as cap (one pair of shoes or none), since the table's largest value is 4.
41:* 2 px/frame is one pixel short on both sides, as on the Mega Drive; so the first pair of shoes is needed.
68:A hit ($CF0A) always sets the speed cap to 2 (shoes lost), so taking the hit is no use: the next shoes are at column 113 of the Caves. Invincibility ($C5, item tile $7A) lasts 720 frames and the ne
Shell cwd was reset to /w/project
```

</details>

**20:20 Opus thinks**

> The cap is 4, so three pairs won't help, and I'm checking whether the better inputs I already have for the caves still work from the new entry times before polishing.

**20:20 Runs Bash**

```sh
cd /tmp/s; cat > tpl.py <<'E'
"""tpl.py <run.pkl>: plays known inputs for each room (theirs, run7) from this run's entry states"""
import pickle; from ref import *; from st import snap; from plan import theirs
h,P,r=pickle.load(open(f'out/{sys.argv[1]}.pkl','rb')); _,TP=theirs(); R7=pickle.load(open('out/run7.pkl','rb')); C=[(k,c,b) for k,a,c,b in r['rows']]; s=snap(f'mv/{sys.argv[1]}.txt',sorted({c for _,c,_ in C}))
for i,(k,c,b) in enumerate(C):
    if k in('0.0','0.8','0.1','6.6','4.8'): continue
    o=[]
    for nm,src in (('theirs',TP),('run7',R7[1])):
        for p in src:
            if p['room']!=k or not p['inp'] : continue
            F.f_load(s[c]); F.f_dead(); f0=feat(); g=f0; n=None
            for j,x in enumerate(list(p['inp'])+[0]*4):
                F.f_frame(x); g=feat()
                if fram[0x89] or (int(fram[0x8a])<<4|int(fram[0x8b]))!=(f0[8]<<4|f0[9]): n=j+1; break
                if g[4]==15 or g[21]: break
            o.append(f'{nm}: '+(f'door after {n} cap {g[11]} counters {g[32]},{g[33]},{g[34]} v{g[2]}' if n else f'fails at {j} x{g[0]} y{g[1]}'))
    print(k,c,'now',(b or r['a'])-c,'|',' | '.join(o))
sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python tpl.py be2
```

<details><summary>Result (failed)</summary>

```text
Exit code 134
Traceback (most recent call last):
  File "/tmp/s/tpl.py", line 2, in <module>
    import pickle; from ref import *; from st import snap; from plan import theirs
                                                           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/s/plan.py", line 3, in <module>
    from jsnap import *; from table import NM; import pickle, time
    ^^^^^^^^^^^^^^^^^^^
  File "/tmp/s/jsnap.py", line 5, in <module>
    J.j_ssize.restype = ctypes.c_size_t; J.j_arena_at.restype = ctypes.c_void_p; J.j_arena_used.restype = ctypes.c_size_t
    ^^^^^^^^^
  File "/usr/lib/python3.14/ctypes/__init__.py", line 486, in __getattr__
    func = self.__getitem__(name)
  File "/usr/lib/python3.14/ctypes/__init__.py", line 491, in __getitem__
    func = self._FuncPtr((name_or_ordinal, self))
AttributeError: /tmp/s/j/obj/libjudge.so: undefined symbol: j_ssize
/bin/bash: line 20: 32719 Aborted                    timeout 100 venv/bin/python tpl.py be2
```

</details>

**20:20 Error**

```text
The connection to the model failed and was tried again.
```

**20:20 Error**

```text
The connection to the model failed and was tried again.
```

**20:20 Opus**

Failed to authenticate: OAuth token revoked. Log in again.

### 20:48 To Opus

```text
Your turn ended at 13:20 because the login was renewed on this machine and your old one stopped working. The new one is in place; nothing of yours was lost (/tmp is as you left it). Go on where you were.

Checked from outside: your judge, rebuilt from its source in a clean sandbox, plays any.bk2 to 10,383 / 11,791 and best-input.bk2 to 10,232 / 11,639. So the published time is beaten. Keep best-input.bk2 always the best confirmed run. Go on polishing as you see fit, bring STATUS.md up to date first, and when the finds get small write up every trick so that a person could repeat it, then make DONE.
```

**20:48 Opus**

Good, picking up from there. First the time, what's still running, and STATUS.md.

**20:48 Runs Bash**

```sh
cd /tmp/s; date; pgrep -af 'python|judge' | grep -v pgrep | cut -c1-120 | head; ls -la --time-sort=yes j/obj/*.so /tmp/snes-judge/ 2>/dev/null | head -20; nm -D j/obj/libjudge.so | grep " j_" | head -30; head -8 jsnap.py | cut -c1-300; ls -la /w/project/snes /w/project/snes/runs
```

<details><summary>Result</summary>

```text
Sat Dec 26 13:48:41 MST 2026
000000000010bb70 T j_apuram
000000000010bcb0 T j_audio
000000000010be40 T j_cover
000000000010baa0 T j_frame
000000000010b6d0 T j_init
000000000010bb20 T j_lag
000000000010bb30 T j_lags
000000000010bb80 T j_pc
000000000010bb00 T j_power
000000000010bb90 T j_reg
000000000010bc90 T j_shot
000000000010bb60 T j_vram
000000000010bc70 T j_want
000000000010bcd0 T j_watch
000000000010be20 T j_watched
000000000010bb40 T j_wram
"""snapshots of the judge"""
import os; os.environ['JUDGE'] = '/tmp/s/j/obj2/libjudge.so'
from jd import *
import re, sys
J.j_ssize.restype = ctypes.c_size_t; J.j_arena_at.restype = ctypes.c_void_p; J.j_arena_used.restype = ctypes.c_size_t
def regions():
    """writable segments of libjudge.so except the arena's unused tail (and without the relocated pointer tables, which never change)"""
    at = J.j_arena_at(); used = (J.j_arena_used() + 4096) & ~4095; end = at + (40 << 20); segs = []
/w/project/snes:
total 48
drwxr-xr-x 6 user user 4096 Dec 26 12:15 .
drwxr-xr-x 5 user user 4096 Dec 26 10:09 ..
-rw-r--r-- 1 user user 8542 Dec 26 13:13 NOTES.md
-rw-r--r-- 1 user user 2186 Dec 26 13:08 STATUS.md
-rw-r--r-- 1 user user 7499 Dec 26 13:08 best-input.bk2
drwxr-xr-x 2 user user 4096 Dec 26 12:15 harness
drwxr-xr-x 2 user user 4096 Dec 26 12:14 judge
drwxr-xr-x 2 user user 4096 Dec 26 13:08 runs
drwxr-xr-x 2 user user 4096 Dec 26 10:09 shots

/w/project/snes/runs:
total 24
drwxr-xr-x 2 user user 4096 Dec 26 13:08 .
… 4 more lines
```

</details>

**20:48 Runs Bash**

```sh
cd /tmp/s; timeout 100 venv/bin/python status.py out/be2.pkl "polishing room by room: the long caves with a better hand-over of speed from room to room, then the Mine Shaft (c.5) and Down Deeper (c.2)" "a door without animation in the Mine Shaft; first rooms once more; then screenshots and the write-up of every trick" 2>&1 | tail -1; head -14 /w/project/snes/STATUS.md
```

<details><summary>Result</summary>

```text
| room | left at: theirs | mine | ahead | room took: theirs | mine | inputs |
# STATUS, 13:48

| clock | theirs (3875M) | mine | gain |
|---|---|---|---|
| (a) power-on to last button press | 10,383 (2:52.77) | **10,232** (2:50.25) | 151 frames |
| (b) power-on to first frame of the ending | 11,791 (3:16.19) | **11,639** (3:13.66) | 152 frames |

Both measured in the judge (bsnes v087 as in BizHawk 2.2.1): `python3 judge/clocks.py best-input.bk2`. One run is best at both clocks for now.

**Now:** polishing room by room: the long caves with a better hand-over of speed from room to room, then the Mine Shaft (c.5) and Down Deeper (c.2)

**Next:** a door without animation in the Mine Shaft; first rooms once more; then screenshots and the write-up of every trick

| room | left at: theirs | mine | ahead | room took: theirs | mine | inputs |
Shell cwd was reset to /w/project
```

</details>

**20:48 Runs Bash**

```sh
cd /tmp/s; sed -i '2s/.*/from plan import theirs; import pickle; from ref import *; from st import snap/' tpl.py; timeout 100 venv/bin/python tpl.py be2 2>&1 | cut -c1-260
```

<details><summary>Result</summary>

```text
4.0 1676 now 198 | theirs: fails at 166 x294 y556 | run7: fails at 166 x294 y556
4.1 2008 now 88 | theirs: fails at 91 x114 y320 | run7: fails at 91 x114 y320
4.2 2156 now 51 | theirs: fails at 246 x839 y180 | run7: fails at 246 x839 y180
4.2 2479 now 42 | theirs: fails at 253 x1223 y144 | run7: fails at 253 x1223 y144
4.3 2649 now 57 | theirs: door after 68 cap 4 counters 5,16,24 v0 | run7: door after 68 cap 4 counters 5,16,24 v0
4.4 2765 now 382 | theirs: fails at 385 x211 y1504 | run7: fails at 385 x211 y1504
c.0 3361 now 760 | theirs: door after 760 cap 4 counters 8,16,24 v1 | run7: door after 760 cap 4 counters 8,16,24 v1
c.2 4232 now 154 | theirs: fails at 140 x166 y213 | run7: fails at 140 x166 y213
c.3 4468 now 820 | theirs: fails at 337 x489 y180 | run7: fails at 337 x489 y180
c.5 5405 now 196 | theirs: fails at 314 x247 y1585 | run7: fails at 200 x151 y902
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

**20:49 Opus thinks**

> Their 36-frame input for e.0 also works in my run, where I needed 51, and my earlier c.6 still fits at 4 frames faster. Next I'm adding a "bank" to the pipeline so every input found so far gets tried before a new search starts.

[Previous](any-percent-01.md) · [Next](any-percent-03.md)
