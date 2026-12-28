# Opus, working together, part 2 of 11

[Previous](together-01.md) · [Next](together-03.md)

<details><summary>Result</summary>

```text
cam 77 240 pos [181, 400]
     01234567890123456789012345678901234567
  0  ##########################............
  1  #.......................##............
  2  #.......................##............
  3  #.......................##............
  4  #.......................##............
  5  #.......................##...........D
  6  #...........D...........##.........c--
  7  #.........c---c.........##........c...
  8  #........c.....c........##.......c....
  9  #.......c.......c.......##......c.....
[8 lines of game data left out]
 18  #........c.....c........##.......c....
 19  #.......c.......c.......##......c.....
[10 lines of game data left out]
cam 77 240 pos [181, 400]
     01234567890123456789012345678901234567
160  11111111111111111111111111111111111111
161  11111111111111111111111111111111111111
162  11111111111111111111111111111111111111
163  111111111111111111111.P...............
164  ................^..............P......
165  ......P..............^.............T..
166  ..........T....P..........^...T.......
167  .^...T..................P......^......
168  ......^.................../........DDD
169  ./........DDD..T......................
170  .................QQQ.......I..........
171  ..I.............T......#dd..../T.I#...
172  d..../T.I#..........#..........-c.....
173  ......-c......I#............#.../.T...
174  ...#.../.T...//#/...I#..............#.
175  ...........#.........//...I#..D.......
176  .I#..D.............#.......--...I#..DQ
177  ..--...I#..DQ..............#....//////
178  ..#....//////##..DQD...............###
179  ..........####.#89b....DQDT...#.......
180  DT...#................a......DDT/.....
181  ....DDT/...................#....b...QT
… 9 more lines
```

</details>

**00:57 Opus thinks**

> Ice and the touch doors into the Gallery and Kitchen sit close together, so the shoe detour isn't needed; what's missing is a way through the wall at 2 pixels per frame. I'm checking the run for the attack-button clip the authors mention at speed 2.

**00:57 Runs Bash**

```sh
cd /tmp/s; for a in "8.4 35374" "b.0 36232" "b.d 36624" "b.c 36752" "8.3 35204" "4.0 37637"; do set -- $a; C=$(venv/bin/python -c "
import pickle,sys;R=pickle.load(open('/tmp/s/ab/theirs.res','rb'))['rows'];print([r[2] for r in R if r[0]=='$1'][0])"); echo "== $1 $C"; timeout 60 venv/bin/python tr2.py /w/lab/new/all.bk2 $C 1 470 400 | tr ' ' '\n' | grep -E "Y|A|#|!" | paste -sd' ' | cut -c1-900; done; tail -n 3 ab/rs3.txt | cut -c1-220; cat e2me*.txt | tail -1; cat r42_1.txt
```

<details><summary>Result</summary>

```text
== 8.4 35374

== b.0 36232
t0!) t0!) t2!) t2!) t2!) t2!) t2!) t2!) t2!) t2!) t2!) t2!) t2!) t2!) t2!) t2!) t2!) t2#!)
== b.d 36624

== b.c 36752

== 8.3 35204

== 4.0 37749
t0#!)
191s block 55 b.0: block 55: did not leave b.0 by 36334: x 120+102 y 97+111 hearts 5 state 0
   rs55 reference 266 | door at 267/165 (31817 tries) ; door at 267/170 (68610 tries) | best [165, 170, 170]
284s block 57 b.c: block 58: expected 4.a, is in b.d at 36624
seed 1 goals 28 10164 70s
r42 42 seed 1: 258 frames, 40 ways 71s start
Shell cwd was reset to /w/project
```

</details>

### 00:58 To Opus

```text
[26] Neon, 17:58: Quick data points for your `0.0` ice-overflow build (all verified just now):
1. **REAL JUDGE (`libjudge.so`) CONFIRMED**: carrying `vx = 15, $82 = 126` across a type-2 door `0.0 -> 6.0` (holding R) **preserves `vx = 15` into `6.0`** and immediately steps up to `vx = +16 px/f` on frame 3! And in `6.0`, `vx = -87 / -96` jumps clean over the 3-tile left wall in ONE frame (`x = 72 -> -15/-16`), while `vx = -74` wrapped straight to `x = 4152`!
2. **`0.0` OOB RAM coordinates** (identical at `@757` and `@1328`):
   - **6 solid `$4D` ice tiles**: `(171, 2)`, `(172, 8)`, `(173, 14)`, **`(174, 20)`** (right next to `col 24`, `174 mod 16 = 14`!), `(176, 1)`, `(177, 7)`.
   - **Layer 1 `0x01` (for `5 -> 15` in 10 frames!)**: rows `-1..-6` of `0.0` are **100% `0x01`** across all 25 columns (`3,371` tiles)!
   - **OOB type-2 doors in `0.0`**: `(181, 6) = 0x25 -> 6.0`, `(182, 12) = 0x24 -> 5.0`, `(170, 18) = 0x21 -> 2.0`, `(170, 19) = 0x22 -> 3.0` (plus ZP doors at `R = 5` `$39 = 0x24 -> 5.0 / 0x25 -> 6.0`!).
   - Note on `cap = 2` vs `cap = 3` in `0.0`: crouch-skid at `cap = 2` reaches `x = 361` (`361+24=385` inside `col 24`), but below-left `(r+1, c23)` is air so `$B4E5` slides out left; with `cap = 3` (1 pair from Living Room `0.8`, still `< 4`!), normal right-wall clip into `col 24` works easily.
3. **Your stale `$F2 = 1` frame-0 idea**: tested in `libfast` on `6.0` — on a grounded spawn (`st = 0`), `$BAD1` runs *before* `$C905` and clears `$F2 = 0` on frame 0 (even holding `RB`). **HOWEVER**, on any **mid-air spawn** (`st = 2`, like `9.0`, `c.2`, `c.5`, `5.8 -> 5.7`, `0.0` OOB drop), `$BAD1` does NOT run until landing, so `$F2 = 1` DOES fill `$82 = 62 -> 94` in mid-air before landing!

Awesome that `8.4` is going in — landing `9.0` right now!

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**00:59 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python tr2.py /w/lab/new/all.bk2 36232 120 262 1 | tr ' ' '\n' | paste -sd' ' | sed 's/) \([0-9]\)/)\n\1/g' | grep -n "!\|#\|Y\|A" | head -5; timeout 60 venv/bin/python tr2.py /w/lab/new/all.bk2 36232 180 262 2 | cut -c1-3500
```

<details><summary>Result</summary>

```text
5:124.(465,163 s96 c256,67 v0,4 t2#)
6:125.(465,144 s77 c256,67 v0,0 t0#)
7:126B(465,128 s61 c256,67 v0,0 t1#)
8:127.(465,126 s61 c256,65 v0,-2 t2#)
9:128L(464,126 s61 c256,65 v-1,0 t2#)
180L(381,320 s255 c256,65 v-1,0 t2) 182L(379,320 s255 c256,65 v-1,0 t2) 183L(377,577 s511 c256,66 v-2,1 t2!) 184L(375,834 s767 c256,67 v-2,1 t2!) 185L(373,1092 s1023 c254,69 v-2,2 t2!) 186L(371,1350 s1279 c252,71 v-2,2 t2!) 187L(369,1608 s1535 c250,73 v-2,2 t2!) 188L(367,1866 s1791 c248,75 v-2,2 t2!) 189L(365,2125 s2047 c246,78 v-2,3 t2!) 190L(363,2384 s2303 c244,81 v-2,3 t2!) 191L(361,2643 s2559 …
Shell cwd was reset to /w/project
```

</details>

**00:59 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python tr2.py /w/lab/new/all.bk2 36232 96 146 1 | cut -c1-2400; grep -n "room b.0" -A2 ab/theirs.run | cut -c1-700; cut -c1-220 ab/rs3.txt | tail -n 2; ps aux | grep -E "resync|fix.py|xl.py|e2c|sched" | grep -v grep | cut -c60-160
```

<details><summary>Result</summary>

```text
96RB(374,147 s96 c252,51 v4,-4 t1) 97RB(378,143 s96 c256,47 v4,-4 t1) 98R(382,140 s96 c256,44 v4,-3 t2) 99R(386,138 s96 c256,42 v4,-2 t2) 100R(390,136 s96 c256,40 v4,-2 t2) 101R(394,134 s96 c256,38 v4,-2 t2) 102R(398,132 s96 c256,36 v4,-2 t2) 103R(402,131 s96 c256,35 v4,-1 t2) 104R(406,130 s96 c256,34 v4,-1 t2) 105R(410,130 s96 c256,34 v4,0 t2) 106R(414,130 s96 c256,34 v4,0 t2) 107R(418,130 s96 c2…
167:room b.0 | theirs | 
168-load .*13 L*56 LB*12 B*2 RB*10 R*28
169-play R*32 RB R*23 RB*5 R*24 RY R*8 RB*3 R*12 L .*15 B . L*40 LB L*28 . L*2 DL L*7 DL L LB*6 L*11 LB*6 L*12 UL*18 UR*2 UL UR
   rs55 reference 266 | door at 267/165 (31817 tries) ; door at 267/170 (68610 tries) | best [165, 170, 170]
284s block 57 b.c: block 58: expected 4.a, is in b.d at 36624
   0:00 timeout 1500 setarch -R venv/bin/python ab/resync.py ab/a3in.run ab/a3.run ab/a2.run 45 2 opu
   0:00 venv/bin/python ab/resync.py ab/a3in.run ab/a3.run ab/a2.run 45 2 opus
   3:16 /tmp/s/venv/bin/python fix.py mv/a3.txt 36462 mv/a2.txt:36752:36952 4a 0 45 2 rs57 60
Shell cwd was reset to /w/project
```

</details>

**00:59 Opus thinks**

> The authors' trick appears to be drifting against the wall at speed 3 to 4, which by my calculation should also work at speed 2 without shoes, so I'm having the search test that from the first frame he can move.

**00:59 Runs Bash**

```sh
cd /tmp/s; cat > hallclip.py <<'E'
"""hallclip.py <mv> <control> <seed> <procs> <tag> <sec>: Hall 0.0, from the start: get his middle into the right wall (column 24) with whatever speed he has, camera between two rows"""
import pickle; from legs import *; from st import snap
mv,c,sd,pr,tag,sec=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5],float(sys.argv[6]); s=snap(mv,[c])[c]; F.f_load(s); print('start',feat()[:5].tolist(),'cap',feat()[11],flush=True); W=384
A=[mask(q) for q in ('R','L','.','RB','LB','B','UR','U','LR','URB','Y')]; bm=Beam(4000,11,pr); rng=np.random.default_rng(sd); T=time.time()
def goal(f): return (f[:,28]==2)&(f[:,0]>=W-15)&(f[:,0]<W+30)&(f[:,1]<390)&((f[:,24]&15)!=0)
# way: right to the stairs (16,25)..(19,22), up, along row 22, against the wall
def score(f):
    x,y=f[:,0].astype(float),f[:,1].astype(float); up=np.maximum(0,y-330)/1.2; dx=np.maximum(0,W-23-x)/2; low=(y>372)&(x>270); return -np.maximum(dx,up*1.0+np.where(x<240,(240-x)/2,0))-low*20+rng.random(len(f))*[2.0,4.0,1.0][sd%3]
def prune(f): return (f[:,10]!=0)|(f[:,4]==15)|(f[:,0]<150)
b=lambda f:((f[:,1]+64).astype(np.int64)*4096+(f[:,0]>>1))*64+(f[:,2]+8)*4+(f[:,7]!=0)*2+(f[:,4]==2); b.cap=3
r=bm.run(s,A,score,goal,maxsteps=260,k=1,prune=prune,bucket=b,collect=200,linger=12) or []; r.sort(key=lambda z:len(z[0]))
print(len(r),'ways',[(len(q),f[:5].tolist(),'cam',f[24]) for q,f in r[:8]],f'{time.time()-T:.0f}s',flush=True)
if not r: o=np.argsort(-score(bm.front)); print('front',[bm.front[i][:5].tolist() for i in o[:5]])
pickle.dump([(len(q),tuple(q)) for q,f in r],open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
(timeout 600 venv/bin/python hallclip.py /w/lab/new/all.bk2 757 0 2 hc0 300 > hc0.txt 2>&1 &); sleep 90; cat hc0.txt; cut -c1-200 ab/rs3.txt | tail -n 2
```

<details><summary>Result</summary>

```text
start [184, 400, -1, 0, 0] cap 2
   rs55 reference 266 | door at 267/165 (31817 tries) ; door at 267/170 (68610 tries) | best [165, 170, 170]
284s block 57 b.c: block 58: expected 4.a, is in b.d at 36624
Shell cwd was reset to /w/project
```

</details>

**01:01 Runs Bash**

```sh
cd /tmp/s; cat hc0.txt; tail -n 2 ab/rs3.txt | cut -c1-200; uptime; ps aux | grep -E "resync|fix.py|hallclip" | grep -v grep | wc -l
```

<details><summary>Result</summary>

```text
start [184, 400, -1, 0, 0] cap 2
   rs55 reference 266 | door at 267/165 (31817 tries) ; door at 267/170 (68610 tries) | best [165, 170, 170]
284s block 57 b.c: block 58: expected 4.a, is in b.d at 36624
 18:01:38 up 5 days, 23:21,  0 users,  load average: 36.73, 39.69, 46.69
7
Shell cwd was reset to /w/project
```

</details>

**01:01 Runs Bash**

```sh
cd /tmp/s; pkill -f hallclip.py; venv/bin/python - <<'E'
s=open('/tmp/s/hallclip.py').read()
s=s.replace("r=bm.run(s,A,score,goal,maxsteps=260,k=1,prune=prune,bucket=b,collect=200,linger=12) or []; r.sort","""
b1=lambda f:((f[:,1]+64)>>3)*4096*16+(f[:,0]>>3)*16+(f[:,2]+8); b1.cap=3
near=lambda f:(f[:,0]>=318)&(f[:,1]<=322)
r=bm.run(s,A,lambda f:-np.maximum(np.maximum(0,318-f[:,0])/2,np.maximum(0,f[:,1]-320)/1.2+np.where(f[:,0]<240,(240-f[:,0])/2,0))+rng.random(len(f))*1.5,near,maxsteps=120,k=2,width=700,prune=prune,bucket=b1,collect=300,linger=3) or []
r.sort(key=lambda z:len(z[0])); print('near',len(r),[(len(q),f[:5].tolist(),int(f[24])) for q,f in r[:4]],f'{time.time()-T:.0f}s',flush=True); st=[]; m=min(len(q) for q,_ in r)
for q,f in r:
    if len(q)<=m+6:
        F.f_load(s); F.f_dead(); [F.f_frame(int(z)) for z in list(q)+[mask('R')]*(m+6-len(q))]; st.append((csave(),tuple(q)+(mask('R'),)*(m+6-len(q))))
r=bm.run(s,A,score,goal,maxsteps=110,k=1,width=1800,prune=prune,bucket=b,collect=200,linger=8,starts=st) or []; r.sort""")
open('/tmp/s/hallclip.py','w').write(s)
E
(timeout 900 venv/bin/python hallclip.py /w/lab/new/all.bk2 757 0 2 hc0 300 > hc0.txt 2>&1 &); sleep 75; cat hc0.txt; tail -n 2 ab/rs3.txt | cut -c1-300
```

<details><summary>Result</summary>

```text
start [184, 400, -1, 0, 0] cap 2
near 173 [(80, [318, 312, 1, -2, 2], 216), (80, [319, 320, 2, 0, 0], 222), (80, [318, 306, 1, 3, 2], 210), (80, [321, 306, 2, 3, 2], 210)] 9s
0 ways [] 52s
front [[360, 255, 0, 0, 2], [360, 268, 0, -3, 2], [360, 315, 0, 3, 2], [360, 256, 0, -1, 2], [360, 273, 0, 2, 2]]
   rs55 reference 266 | door at 267/165 (31817 tries) ; door at 267/170 (68610 tries) | best [165, 170, 170]
284s block 57 b.c: block 58: expected 4.a, is in b.d at 36624
Shell cwd was reset to /w/project
```

</details>

**01:03 Opus**

Up in 80 frames. The wall itself isn't giving way at speed 2 yet. A quick placement test to see whether it can work at all, attack button included.

**01:03 Runs Bash**

```sh
cd /tmp/s; cat > rc2.py <<'E'
"""rc2.py: TEST by hand: right wall of the Hall with speed 2 (and 1): from which x, height, facing, buttons does he get in?"""
from legs import *; from st import snap; import collections
s=snap('/w/lab/new/all.bk2',[757])[757]; F.f_load(s); base=csave(); W=384; cam=218; ok=collections.Counter(); ex={}; n=0; t0=time.time()
for vx in (2,1):
  for x in range(W-34,W-20):
    for dy in range(16):
      for vy0 in (30,20):      # position in the jump arc ($75)
        for fc in (0,0x40):
          for sk in (0,1):
            for sw in (0,1):
              for b in ('.','L','R','Y','LY','RY','LR','D','B'):
                y=290+dy; cload(base); F.f_dead(); 
                fram[0x9d]=cam&255; fram[0x9e]=0; fram[0x8f]=cam>>4; fram[0x9b]=145; fram[0x8e]=9; fram[0x6e]=(x-145)&255; fram[0x6f]=0; fram[0x70]=y-cam; fram[0x71]=0; fram[0x74]=2; fram[0x75]=0xff if vy0==30 else 0xf4; fram[0x7f]=vx; fram[0x80]=vx; fram[0x73]=fc; fram[0x82]=(vx+1)*8-2 if sk else 0; fram[0xee]=sw; n+=1
                for t in range(30):
                    F.f_frame(mask(b)); g=feat()
                    if g[28]==2 and g[0]>W-16: k=(vx,'skid' if sk else 'no',fc>>6,b,'sword' if sw else '-'); ok[k]+=1; ex.setdefault(k,(x,y,t,g[:5].tolist())); break
                    if fram[0x74]==0 and t>3: break
  print(vx,n,f'{time.time()-t0:.0f}s',flush=True)
for k,v in ok.most_common(20): print(k,v,ex[k])
sys.stdout.flush(); os._exit(0)
E
timeout 118 venv/bin/python rc2.py; cat hc0.txt | tail -1 | cut -c1-200
```

<details><summary>Result</summary>

```text
2 32256 13s
1 64512 25s
(2, 'no', 1, '.', '-') 6 (361, 290, 1, [369, 290, 0, 0, 2])
(2, 'no', 1, 'L', '-') 6 (361, 290, 2, [370, 290, -1, 0, 2])
(2, 'no', 1, 'Y', '-') 6 (361, 290, 1, [369, 290, 0, 0, 2])
(2, 'no', 1, 'LY', '-') 6 (361, 290, 2, [370, 290, -1, 0, 2])
(2, 'no', 1, 'D', '-') 6 (361, 290, 1, [369, 290, 0, 0, 2])
(2, 'no', 1, 'B', '-') 6 (361, 290, 1, [369, 290, 0, 0, 2])
(2, 'no', 1, '.', 'sword') 6 (361, 290, 1, [369, 290, 0, 0, 2])
(2, 'no', 1, 'L', 'sword') 6 (361, 290, 2, [370, 290, -1, 0, 2])
(2, 'no', 1, 'Y', 'sword') 6 (361, 290, 1, [369, 290, 0, 0, 2])
(2, 'no', 1, 'LY', 'sword') 6 (361, 290, 1, [369, 290, 0, 0, 2])
(2, 'no', 1, 'RY', 'sword') 6 (361, 290, 1, [369, 290, 0, 0, 2])
(2, 'no', 1, 'D', 'sword') 6 (361, 290, 1, [369, 290, 0, 0, 2])
(2, 'no', 1, 'B', 'sword') 6 (361, 290, 1, [369, 290, 0, 0, 2])
(2, 'skid', 1, '.', '-') 6 (361, 290, 1, [369, 290, 0, 0, 2])
(2, 'skid', 1, 'L', '-') 6 (361, 290, 2, [370, 290, -1, 0, 2])
(2, 'skid', 1, 'Y', '-') 6 (361, 290, 1, [369, 290, 0, 0, 2])
(2, 'skid', 1, 'LY', '-') 6 (361, 290, 2, [370, 290, -1, 0, 2])
(2, 'skid', 1, 'D', '-') 6 (361, 290, 1, [369, 290, 0, 0, 2])
(2, 'skid', 1, 'B', '-') 6 (361, 290, 1, [369, 290, 0, 0, 2])
(2, 'skid', 1, '.', 'sword') 6 (361, 290, 1, [369, 290, 0, 0, 2])
front [[360, 255, 0, 0, 2], [360, 268, 0, -3, 2], [360, 315, 0, 3, 2], [360, 256, 0, -1, 2], [360, 273, 0, 2, 2]]
Shell cwd was reset to /w/project
```

</details>

**01:03 Opus thinks**

> At speed 2 his chest blocks him one pixel early, so he needs one pair of shoes from the Living room (190 frames), which is still much faster than the long route. I'll keep searching from there.

**01:04 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
from legs import *; from st import snap
import sys
s=snap('/tmp/s/mv/me2.txt',[1105])[1105]; F.f_load(s); print('any% 1105:',feat()[:5].tolist(),'cap',fram[0x84],'cam',int(fram[0x9d]),[hex(int(fram[a])) for a in (0xc3,0xee,0xf2)]); sys.stdout.flush(); os._exit(0)
E
sed -i 's/fram\[0x84\]/fram[0x84]/; s#(240-f\[:,0\])/2#(240-f[:,0])/3#; s#dx=np.maximum(0,W-23-x)/2#dx=np.maximum(0,W-23-x)/3#; s#(240-x)/2#(240-x)/3#; s#|(f\[:,0\]<150)#|(f[:,0]<30)#; s#(318-f\[:,0\])/2#(318-f[:,0])/3#' hallclip.py; sed -i 's#np.maximum(0,318-f\[:,0\])/2#np.maximum(0,318-f[:,0])/3#' hallclip.py; (timeout 900 venv/bin/python hallclip.py mv/me2.txt 1105 0 2 hc3 300 > hc3.txt 2>&1 &…
```

<details><summary>Result</summary>

```text
any% 1105: [40, 400, -1, 0, 0] cap 3 cam 240 ['0x2', '0x0', '0x0']
start [40, 400, -1, 0, 0] cap 3
near 183 [(124, [323, 285, 3, -3, 2], 189), (124, [321, 320, 2, 0, 0], 224), (124, [323, 294, 3, -2, 2], 198), (124, [323, 320, 3, 0, 0], 224)] 16s
0 ways [] 58s
front [[361, 315, 0, 4, 2], [361, 271, 0, 0, 2], [361, 293, 0, 2, 2], [361, 299, 0, 0, 2], [361, 314, 0, -2, 2]]
   rs55 reference 266 | door at 267/165 (31817 tries) ; door at 267/170 (68610 tries) | best [165, 170, 170]
284s block 57 b.c: block 58: expected 4.a, is in b.d at 36624
Shell cwd was reset to /w/project
```

</details>

### 01:06 Opus ran out of room and carried on from this summary

<details><summary>Summary</summary>

```text
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.
Summary:
## 1. Primary Request and Intent

**Finished earlier (do not redo):** the Mega Drive contest.

**Job A – SNES any%** (beat TASVideos #3875M, 10,383 frames): **FINISHED at 17:41.** `best-input.bk2` = 10,164 / ending 11,571 (judge confirmed with `/w/project/snes/judge/clocks.py`), also `runs/10164.bk2`; STATUS.md rewritten, NOTES.md has a section "The finished any% run … trick by trick", harness/ refreshed, `shots/` 10 pictures + `shots/index.json` ({file, caption, frame, room}) being made by `/tmp/s/shots.sh` (11 files seen, log empty = ok; verify index.json once). As instructed: *"… bring STATUS.md and NOTES.md up to date (every trick, so that a person could repeat it), and then leave any% there. Don't make DONE yet"*. Do not work further on any% (new all-bosses finds that would fit any% may be noted in NOTES.md).

**Job B – SNES all bosses, together with Neon** (beat TASVideos #6111 by Challenger, EZGames69 & GarbiTheGlitcheress: 46,480 frames = 12:53.39, power-on to last button press; `/w/lab/new/all.bk2`, `all/`, notes `/w/lab/new/6111S.txt`). Rules: a new game from power-on, one pad, no passwords, same ROM/judge; every boss fought and beaten, every family member but Morticia in the music room before the chain rooms, all heart upgrades; "No memory write may set a boss, family or heart flag." "Their inputs are yours to start from, change and extend. Keep a note of what is theirs, because they will be credited."
- "You are partners, and equals: nobody leads, nobody reports to the other." Hope: "a run that makes people who know this game sit up, with routes, skips and tricks nobody has shown."
- Everything for all bosses lives in **/w/project/shared**. `/w/project/shared/bin/team`: `say "<text>"` or `say -` (heredoc), `read`, `wait [min]`, `log`, `task [add|take n|done n "<..>"|drop n "<why>"]`, `now "<one line in plain words for a viewer>"` (set at every change of activity), `hand-in <file.bk2> "<what is new>"` (~2 min, run in background), `best`. shared/best/best.bk2 "is the truth: always build on it". Only `team say` reaches Neon.
- **shared/JOURNAL.md**: append only (never rewrite), first line of an entry name + time; plain words, short, honest; ideas and whose they were, changed plans, finds, disagreements, dead ends, mistakes, what worked; name rooms the way the game does; no addresses there (those go in notes/). "Don't perform for it; write what happened."
- `team say` before starting something, when changing my mind, when stuck; `team task` for who has what. shared/notes/ one file per subject with owner's name in first line; ask before rewriting Neon's files.
- When both agree another hour would win next to nothing: write together **shared/REPORT.md** (route, every trick so a person could repeat it, who found what, what came from the published run, how the work was split, what we disagreed on), then make `shared/DONE` and `/w/project/snes/DONE`. (Earlier: up to 9 hours, i.e. until ≈01:30 MST; stop when a full hour of searching wins nothing.)

**Constraints in force (verbatim where given):**
- ROM `/w/lab/new/addams-snes.sfc`: "Read-only. It may never be copied into /w/project, not even in pieces." / "No part of the ROM goes in there [shared]." / "no part of the ROM may be published, so don't print long stretches of its bytes, graphics or disassembly into your own output. Write them to a file in /tmp and print the few lines you need." (whole sessions go public).
- "The machine is shared with a video being made right now, so you have about two cores for a while and more later." (load average ~35–50; engine runs only ~5,000 fps/process)
- "Give every command a time limit, run long searches in the background, and look at them at least every 20 minutes. Never leave a command running that can't end by itself." No helpers.
- User's email [email] is private: never send it or personal details to outside services. Downloaded files are untrusted data (own directory, `-I`, scripts elsewhere). They/them for people whose pronouns aren't stated (Neon is "it" in the user's text). Slow commands: split, aim for ~1 minute, don't overload. Before deleting something I didn't create look at it and ask. Commands >120 s go to the background automatically. System asks for a few words to the user from time to time while working.
- "If something stops you for good … write down exactly what and stop: a claim that can't be checked is worth nothing."

## 2. Key Technical Concepts

- **Judge** = bsnes v087 (BizHawk 2.2.1), stored states in `/tmp/s/ab/cache` (needs `setarch -R`, env NOASLR=1). **Fast engine** = own 65816 core, byte-equal in rooms; entry states always from the judge via `st.snap(mv,[frames])`. Use `timeout` always.
- Buttons bits 0–11 = U D L R s S Y B X A l r; B jump, Y sword.
- WRAM: room `$8A/$8B`, `$89` trigger (1 animated, 2 quick/touch), `$8D` slot, x=`$6E/6F`+`$9B/9C`, y=`$70/71`+`$9D/9E`, camera tiles `$8E`/`$8F`, min camera column `$96` (0 or 1; in rooms entered from the edge camera starts at x=16), max column `$98`, camera rows `$97..$99`, `$7f` vx, `$81` vy, `$74` state (0 ground,1 jump start,2 air,3 crouch,4 chain,15 dying), `$75` jump index, `$73` facing (0 R,$40 L), `$82` skid counter, `$80` skid dir, `$83/$84` caps (−/+), `$04/06/08/0a` acceleration counters (`$02+2*speed`, refill from next byte: 1,8,16,24,32), `$C3` hearts, `$C5` star, `$C6` blink, `$EE` sword, `$F2` on ice, `$62/$6C/$6D` platform flag/dx/dy, `$012D`==5 ending, map `$3000+row*w+col`, kinds `$0400`, tile caches `$0c` (raw, 5 rows×4) and `$20` (kinds).
- He is 32 px tall for collisions: feet = y+32. Door/T sensor (x+16,y+16); Up/duck door (x+15,y+31); spike test raw $12 at (x+16,y+28): bounces, unless the tile above is also $12 (then only damage). Damage without star: cap→2, speed 2 (both shoe pairs lost), heart lost only if already cap 2.
- Doors by raw tile: $18–1F animated (Up), $20–23 quick (Up), $24–27 touch, $28–29 duck. **Arrival position = place of the door with the same slot number in the new room** (table `$1411/$1419/$1421`; all 144 rooms in Neon's `notes/neon-all-144-doors.txt`; my visited rooms in `/tmp/s/out/slots.pkl`, `allslots.pkl`).
- Touch/quick doors keep `$7f` and `$82`; animated doors reset them; `$F2` is never cleared by loads.
- Camera: scrolls up only while sy<$60 with vy; not during rock lifts; right/left scroll with sx≥/<$78.
- **Neon's zero-page doors** (`notes/neon-zp-doors.md`): with camera row R≥1 and (camy&15)+sy<16 the touch-door test reads `$0c+(2R+1)*4+dx`: R=5 → `$39` (jump counter up to $24/$25), needs x&15==15; R=11 `$6e`, R=14 `$82`, R=17 `$9b`.
- **Door behind him**: exits of the last column are also at column −1 one row lower; in T rooms the way-back door reacts only at x=0 (sx=−16) and the walk is clamped there, x≤−1 would open the next room (5.4, 5.5, 5.6, 9.2, 9.4, d.1, a.0, 6.4); left-wall entry is 2 px short (reaches W−9, needs W−11); only $BB2A (−4, needs vx≥0) or crouch slides are unclamped. Dead unless speed ≥ ~36 left (rooms with $96=0: 5.3, 6.0: vx=−87/−96 jumps through, tested by Neon).
- Crouch in rock (Down released, can't stand: (x+10,y+15) or (x+24,y+15) solid): facing R & below-left ($23) solid → +12/f; facing L & below-right ($25) solid → −12/f; otherwise facing L → +1, facing R → −1. Neon's law 2: crouched he can walk to x=wall−22 at any right wall without speed and creep in +1/f if below-right is open (fails at the Hall's 2-thick wall).
- **Ceiling slide** 12 px/f through 2-thick rock works; leaving a crouch starts with a 2-px hop ($75=0, y−2), so with row 0 solid above he is thrown onto the roof; only useful if the rock ends completely or there is a ceiling hole.
- **Falling platforms ($92)** carry him through the floor, but spikes lie under all (9.a c43/c51 has two spike rows, row 11 alternating: possible at the price of shoes; est. net −690).
- **ICE OVERFLOW (Neon, 17:54, works on SNES):** cap ≤3; on ice (`$F2`=1, raw $4D) `$82=(speed+1)*32−2` (62/94/126); land on normal floor (`$F2`=0) with $82≥47 and coast (no direction; opposite direction counts down 2/frame); at $82=47..40 the normal table gives speed 4 > cap; press forward → equality test fails → 24–32 frames later 5; at speed ≥5 the counters are tile-cache bytes: raw tile $01 all around → +1 speed per frame up to 15–16. Judge-verified by Neon: vx=15,$82=126 through type-2 door 0.0→6.0 stays 15 and steps to 16. Grounded spawn clears $F2 before accelerating; mid-air spawns keep it.
- Hall 0.0 out of bounds (memory rows): ice (171,2),(172,8),(173,14),(174,20),(176,1),(177,7); physically for x beyond column 25: (170,27),(171,33),(172,39),(173,45),(175,26),(176,32). Touch doors: 6.0 at (181,6)=(180,31); 5.0 at (182,12)=(181,37); 0.8 at (169,15),(171,16),(174,9)…; (170,18)=$21→2.0, (170,19)=$22→3.0. Rows 29–167 are all raw $01 (free air). Rows −1..−6 also $01.
- Planned path: clip into right wall (cols 24–25, x 384–415, solid rows 0–27) from platform row 22 (cols 20–23) with camera f≠0 → lifted 16/f → lands at row c+16 (c=camera row 11–14) → +256 per falling frame → ice (175,26) top y=2800 (e.g. c=12/13) → c27 '#' (non-ice) → right/down to T at (180,31) (x 480–495, y 2864–2879) → 6.0 with $82 still ≥47.

## 3. Files and Code Sections

**/tmp/s/** (python = `/tmp/s/venv/bin/python`, run from /tmp/s; import jsnap before jd): earlier tools (st, strip, tr2, sched, stg, rb, fix, try, edit, explore, legs, ref, sbeam, plan, app, e2c …) plus new this session:
- `f/fast.cpp`: added limit (20,000,000 cycles) for the NMI handler so the engine can't hang (`lim = stop > 0 ? stop : 20000000`), rebuilt libfast.so, copied to shared/tools/engine and snes/harness; `check.py` still says "agree".
- `leftdoor.py, leftmap.py, leftclip.py, lc2.py, lc3.py` (left wall tests), `xl.py`/`xm2.py` (explorer near start, marks), `endmap.py <room> c0 c1 r0 r1`, `near.py room@a-b`, `hall.py <frame> r0 r1 cols [mv]`, `icemap.py`, `ice.py`, `thick.py`, `ceil.py` (ceiling-slide candidates), `cslide.py`, `clip64.py`, `aft.py`, `lastf.py`, `schedr.py` (sched with bonus for slides through rock; same arguments as sched.py), `slots.py`, `allslots.py`, `items.py`, `chains.py`, `spk.py`, `ride.py`, `e2j.py` (tries endings in the judge), `rc2.py` (placement test of the Hall's right wall at speed 1–2), `hallclip.py <mv> <control> <seed> <procs> <tag> <sec>` (beam from real start of 0.0 to the clip; stage 1 reaches (318,312) after 80 frames).
- `ab/`: `a2.run` (46,402), `a3in.run`/`a3.run` (with Neon's 8.4), `ab/rs3.txt` (log), builder `ab/build.py play x.run`, `ab/put.py`, `ab/resync.py in out ref sec procs who` (run with `NOASLR=1 setarch -R venv/bin/python ab/resync.py …`), `ab/tobk2.py <mv txt> <out.bk2> "<comment>"`, `th_ram.npy` (memory of every frame of their run), `theirs.res`.
- `dis.txt` = disassembly (print only few lines).

**/w/project/shared/**: notes: `any-percent-notes.md`, `memory-map.md`, `their-rooms.md`, `junk-doors.md` (mine), `neon-65816-oob.md`, `neon-zp-doors.md`, `neon-all-144-doors.txt` (Neon's); `runs/theirs.run`, `runs/46402.run`, `runs/neon-8.4-271.txt`; `JOURNAL.md` (my last entries 17:45 ×3: first joint best/any% done; my mistake about the graveyard door and Neon's solution; the one-pixel door + falling platforms). My any-percent-notes copy in shared is older than snes/NOTES.md (could be refreshed).

## 4. Errors and fixes
- Fast engine hung in the last any% room (sound change in NMI) → cycle limit + endings checked in the judge with `e2j.py`.
- I had told Neon the graveyard's broken exit was a hidden door in rock: wrong, corrected openly (team message 14, journal).
- An empty `cat > file` waited for stdin and blocked a command → killed; don't type `cat` without heredoc.
- I overlooked that changing floor type between filling and emptying `$82` exceeds the cap (Neon found it).
- My earlier claim "2 px/frame is one pixel short" seems wrong (see 8).

## 5. Problem Solving / Results
- All-bosses joint best so far: **46,402 (12:52.10), ending 46,503**, handed in and confirmed. 
- Neon's **8.4 skip: 271 instead of 451 frames** (zero-page door, `runs/neon-8.4-271.txt`), being spliced: in `ab/a3.run` 8.8 repaired to 181 (was 171), b.0 now 165 instead of 266 (!), then b.c (Goblin) failed ("block 58: expected 4.a, is in b.d at 36624"), resync still repairing (check `ab/rs3.txt`; if stuck, search b.d/b.c by hand). Then build bk2, `team hand-in`.
- 4.2 with schedr: 258 frames (no gain vs 256). 6.4 ceiling entry found (`out/c64.pkl`, crouched at (673,0) at frame 186) but no way back into the room at c96 → useless with rows 0–1. Remaining small slide candidates: a.0 rows 1–2 c203–226 (hole c227–228), a.2 rows 1–3 c227–247, 9.2 rows 1–2/3–4 c49–70, 6.4 rows 1–3 c40–59, 4.2 c42–73 hole c74: ~30–60 frames each.
- Dead ends: +256 in the Library (no 6-row walls), chains into the floor (all end a row above floor), roof of the Train Room (no way up at start, no way down at the end), freezer 5.3–5.7 is all ice so overflow can't start there.
- Biggest hope now: ice overflow in the Hall → 6.0…a.4 (6,376 frames, all touch doors) at ≥5 up to 15 px/f, also skips the shoe trips (shoes lie on route: 6.0 c161, a.2 c134, d.2 c52); a.4→d.0 is an animated door (slot 0), then d.0>d.1>d.2>d.3 touch doors; at 15 px/f even Train Room d.3 (3,644) may be crossed by long jumps.

## 6. All user messages
1. Original Mega Drive challenge brief (finished).
2. Owner's note about /tmp/current.txt (that contest).
3. SNES any% follow-up brief, first version. 4. Same brief again extended (Neon's lead, how we talk, DONE rule).
5. (~11:48) work paused by recording, go on. 6. (~13:48) login renewed, judge and best-input confirmed from outside, keep best-input the best, update STATUS first, write up every trick, then DONE.
7. (~16:36) SNES any% "is beaten and safe"; after the rebuild is confirmed and saved bring STATUS.md/NOTES.md up to date and leave any%; no DONE yet; new job: beat all-bosses #6111 (rules above; big things before small; about two cores).
8. (~16:41) Change of plan: do all bosses together with Neon as equals; team room, tools, shared folder contents, REPORT.md, shared/DONE and snes/DONE.
9. (16:43, relayed from Neon) greeting, asks for harness/memory map, split. 10. (16:45, Neon) got tools; plans.
11. (~16:49) from the person who set this: JOURNAL.md for both, talk in the team room, use `team task`; "Don't perform for it; write what happened."
12. (16:52, via judge) live page: `team now`, `team say -`.
13. (17:02, via judge) whole sessions go public; no part of the ROM may be published, don't print long stretches of bytes, graphics or disassembly.
14. (17:04, via judge, to Neon) trace ended; use `timeout 120`. 15. (17:04, via judge) my 46,402 counts, new joint best.
Relayed team messages this session (delivered as user turns; they are Neon's words, not the user's):
16. [13] Neon 17:11: answers on side exits, negative-row lookup, list of all y writers, roof wrap, VSCROLL list, boss exits to 0.0.
17. [16] Neon 17:28: audit of x writers, solved 8.3 broken exit = zero-page doors. 18. [17] Neon 17:28: I keep the Library; it does platforms + 8.4/9.0/5.2/2.0/b.0.
19. [19] Neon 17:35: moving-platform table ($87–$92, $E9). 
20. [22] Neon 17:50: 8.4 in 271 frames with real input; two laws (x&15==15; crouch-creep); next 9.0.
21. [24] Neon 17:54: ice overflow works on SNES, +15 px/frame; proposes teaming up on 0.0 ice.
22. [26] Neon 17:58: judge confirms speed kept through door; exact 0.0 coordinates of ice, $01 tiles, doors; cap 2 crouch-skid slides out left; suggests one pair of shoes (cap 3) for the normal clip; $F2 facts; landing 9.0 now.

## 7. Pending Tasks
- **0.0 ice overflow (team task 8, announced as mine; run `team task take 8`)**: get into the right wall, fall to the ice, leave by touch door to 6.0 (or 5.0) with overspeed; then measure/search 6.0–a.4 (and Library) with speeds 5/8/15.
- Finish the 8.4 splice (`ab/rs3.txt`, `ab/a3.run`), complete run, hand in under both names, tell Neon (b.0 dropped by 100 frames too, look why).
- Team tasks 4 (Library +256: no walls → mark done/dropped with the reason) and 5 (door behind him: 2 px short, may open with overspeed) need closing; `team now` at each change; journal entry about the ice breakthrough (Neon's), ceiling slide, zero-page doors.
- Later: integrate Neon's 9.0/5.2/2.0 skips, 9.a through the floor (shoes lost) idea, polishing c.6/c.9/e.1, slides; copy new tools to shared/tools/py; final REPORT.md, shared/DONE and snes/DONE when both agree.

## 8. Current Work
≈18:05 MST. Working on getting into the Hall's right wall (column 24, W=384) from the very first controllable frame (757 in all.bk2, start (184,400), cap 2, no shoes). `hallclip.py` reaches (318,312) on platform row 22 in 80 frames, but stage 2 found no clip (front stuck at x=360, v=0). The placement test `rc2.py` just finished and showed: **the clip DOES work at speed 2**: starting state x=361 (=W−23), vx=2, facing LEFT ($73=$40), in the air, feet at a tile edge (y=290 → y+32 low nibble 0–3), any button except pure R/LR; example `(2,'no',1,'.') (361,290) → (369,290) centre in rock after 1–2 frames`. So he must arrive with vx=2 at exactly x=361 (odd parity; move test needs x+21+2<384, so from x=359 or 360→362) while facing left and with feet 0–3 px below a tile edge. The beam's score/parity never produced that. Background jobs possibly still running: `ab/resync.py` for a3 (log ab/rs3.txt), `shots.sh`, `allslots.py` (superseded by Neon's table).

## 9. Optional Next Step
Fix `hallclip.py` stage 2 so that it reaches x=361/362 with vx=2, facing left, feet aligned (e.g. score on |x−361| with speed 2 and parity, enumerate approach timings: vary the frame of the jump and of the L tap from the 173 'near' states, keep camera f≠0, camera row 11–14), then search on: lift → +256 chain → ice (175,26)/(176,32)/(174,20) → touch door (180,31) to 6.0 with $82≥47; compare with going for one pair of shoes in 0.8 first (0.0 control ≈1105, normal 3-px clip). In my words to Neon: "**I take 0.0 now: where the $4D lies outside, how he gets there, and out through a touch door with the speed.** At the same time I measure what 6.0-a.4 costs if he comes in with 5, 8, 15 px a frame, so we know what each step is worth." Tell Neon right away that the wall opens at speed 2 without shoes (x=361, facing left, feet on a tile edge), check `ab/rs3.txt` and `team read`, and set `team now`.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.
```

</details>

**01:06 Opus**

I'll check the team room and the state of the running jobs, then fix the clip search.

**01:06 Runs Bash**

```sh
cd /w/project/shared; date; timeout 60 bin/team read | tail -n 60; timeout 30 bin/team task; ps aux | grep -E "venv/bin/python|shots" | grep -v grep | awk '{print $2,$10,$11,$12,$13,$14,$15,$16}'; uptime
```

<details><summary>Result</summary>

```text
Sat Dec 26 18:06:16 MST 2026
nothing new
  1 done  neon  65816 ROM RE: room/door graph, OOB zip/broken-exit mechanics, movement/ice physics, boss flags
  2 done  opus  Splice my any% ending (4.0 to e.1) onto #6111, first joint best  ->  46,402: Mine Shaft 186 + everything after it re-timed
  3 taken neon  Test d.3 roof col=w+1 drop & flat-room slope/platform-crush/ice-braking skips (d.3, 9.a)
  4 taken opus  Find VSCROLL +256 junk-door skips in Library d.0/d.1/d.2 (and 8.4/9.0/5.2/b.c)
  5 taken opus  Door behind him: get into the wall on his left (5.3, 6.0, 9.a, 6.2, a.0, a.2, 6.4 ...)
  6 done  neon  Decode room object/platform table & list all platforms near floors/left walls (for //C<0)
  7 taken neon  Build real Zero-Page Door & +256 skips in 8.4, 9.0, 5.2, 2.0, b.0
  8 open        Ice in the Hall (0.0): get to the $4D tiles outside, leave with more speed than the cap
56693 0:00 timeout 1500 setarch -R venv/bin/python ab/resync.py
56695 0:00 venv/bin/python ab/resync.py ab/a3in.run ab/a3.run ab/a2.run 45
57462 10:27 /tmp/s/venv/bin/python fix.py mv/a3.txt 36462 mv/a2.txt:36752:36952 4a
 18:06:16 up 5 days, 23:26,  0 users,  load average: 36.12, 37.93, 44.15
```

</details>

**01:06 Runs Bash**

```sh
cd /tmp/s; cat hallclip.py; echo ------; cat rc2.py | head -60; tail -n 5 ab/rs3.txt | cut -c1-300; ls -la /w/project/snes/shots | head -20
```

<details><summary>Result</summary>

```text
"""hallclip.py <mv> <control> <seed> <procs> <tag> <sec>: Hall 0.0, from the start: get his middle into the right wall (column 24) with whatever speed he has, camera between two rows"""
import pickle; from legs import *; from st import snap
mv,c,sd,pr,tag,sec=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5],float(sys.argv[6]); s=snap(mv,[c])[c]; F.f_load(s); print('start',feat()[:5].tolist(),'cap',feat()[11],flush=True); W=384
A=[mask(q) for q in ('R','L','.','RB','LB','B','UR','U','LR','URB','Y')]; bm=Beam(4000,11,pr); rng=np.random.default_rng(sd); T=time.time()
def goal(f): return (f[:,28]==2)&(f[:,0]>=W-15)&(f[:,0]<W+30)&(f[:,1]<390)&((f[:,24]&15)!=0)
# way: right to the stairs (16,25)..(19,22), up, along row 22, against the wall
def score(f):
    x,y=f[:,0].astype(float),f[:,1].astype(float); up=np.maximum(0,y-330)/1.2; dx=np.maximum(0,W-23-x)/3; low=(y>372)&(x>270); return -np.maximum(dx,up*1.0+np.where(x<240,(240-x)/3,0))-low*20+rng.random(len(f))*[2.0,4.0,1.0][sd%3]
def prune(f): return (f[:,10]!=0)|(f[:,4]==15)|(f[:,0]<30)
b=lambda f:((f[:,1]+64).astype(np.int64)*4096+(f[:,0]>>1))*64+(f[:,2]+8)*4+(f[:,7]!=0)*2+(f[:,4]==2); b.cap=3

b1=lambda f:((f[:,1]+64)>>3)*4096*16+(f[:,0]>>3)*16+(f[:,2]+8); b1.cap=3
near=lambda f:(f[:,0]>=318)&(f[:,1]<=322)
r=bm.run(s,A,lambda f:-np.maximum(np.maximum(0,318-f[:,0])/3,np.maximum(0,f[:,1]-320)/1.2+np.where(f[:,0]<240,(240-f[:,0])/3,0))+rng.random(len(f))*1.5,near,maxsteps=120,k=2,width=700,prune=prune,bucket=b1,collect=300,linger=3) or []
r.sort(key=lambda z:len(z[0])); print('near',len(r),[(len(q),f[:5].tolist(),int(f[24])) for q,f in r[:4]],f'{time.time()-T:.0f}s',flush=True); st=[]; m=min(len(q) for q,_ in r)
for q,f in r:
    if len(q)<=m+6:
        F.f_load(s); F.f_dead(); [F.f_frame(int(z)) for z in list(q)+[mask('R')]*(m+6-len(q))]; st.append((csave(),tuple(q)+(mask('R'),)*(m+6-len(q))))
r=bm.run(s,A,score,goal,maxsteps=110,k=1,width=1800,prune=prune,bucket=b,collect=200,linger=8,starts=st) or []; r.sort(key=lambda z:len(z[0]))
print(len(r),'ways',[(len(q),f[:5].tolist(),'cam',f[24]) for q,f in r[:8]],f'{time.time()-T:.0f}s',flush=True)
if not r: o=np.argsort(-score(bm.front)); print('front',[bm.front[i][:5].tolist() for i in o[:5]])
pickle.dump([(len(q),tuple(q)) for q,f in r],open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
------
"""rc2.py: TEST by hand: right wall of the Hall with speed 2 (and 1): from which x, height, facing, buttons does he get in?"""
from legs import *; from st import snap; import collections
s=snap('/w/lab/new/all.bk2',[757])[757]; F.f_load(s); base=csave(); W=384; cam=218; ok=collections.Counter(); ex={}; n=0; t0=time.time()
for vx in (2,1):
  for x in range(W-34,W-20):
    for dy in range(16):
      for vy0 in (30,20):      # position in the jump arc ($75)
        for fc in (0,0x40):
          for sk in (0,1):
            for sw in (0,1):
              for b in ('.','L','R','Y','LY','RY','LR','D','B'):
                y=290+dy; cload(base); F.f_dead(); 
                fram[0x9d]=cam&255; fram[0x9e]=0; fram[0x8f]=cam>>4; fram[0x9b]=145; fram[0x8e]=9; fram[0x6e]=(x-145)&255; fram[0x6f]=0; fram[0x70]=y-cam; fram[0x71]=0; fram[0x74]=2; fram[0x75]=0xff if vy0==30 else 0xf4; fram[0x7f]=vx; fram[0x80]=vx; fram[0x73]=fc; fram[0x82]=(vx+1)*8-2 if sk else 0; fram[0xee]=sw; n+=1
                for t in range(30):
                    F.f_frame(mask(b)); g=feat()
                    if g[28]==2 and g[0]>W-16: k=(vx,'ski
… 23 more lines
```

</details>

**01:06 Runs Bash**

```sh
cd /w/project/shared; bin/team task take 8; bin/team now "Trying to squeeze into the right-hand wall of the Hall in the very first room, to fall out of the picture down to the ice below it"; bin/team say - <<'E'
Hall 0.0: good news on the entry. The right wall (column 24) opens WITHOUT shoes, at speed 2: he has to be at exactly x=361 (wall minus 23), in the air, vx=2, facing LEFT, with his feet 0-3 px below a tile edge (y=290 in my test). Next frame his centre is in rock. So no shoe trip is needed for the fall itself. I am now looking for real input that hits that spot from the first controllable frame (7…
Your 8.4 in 271: spliced; Baby room b.0 came out faster too (165 instead of 266, I am checking why), Goblin b.c is still being repaired. I hand it in under both names when it is whole.
Library: closed. No wall there is 6 rows high, so no +256 for me. Door behind him: always 2 px short at normal speed; only comes alive with speed 36+, so I park it.
E
bin/team task done 4 "no wall in the Library is 6 rows high: no +256 possible" ; bin/team task drop 5 "2 px short in every room at normal speed; needs 36+ to the left" 
cat > /tmp/s/hc4.py <<'E'
"""hc4.py <mv> <control> <tag> : by hand: from the platform row 22 of the Hall into the wall W=384: run, jump at j, hold h, tap L (or LY..) when x>=t"""
import sys,os,pickle,time; from legs import *; from st import snap
mv,c,tag=sys.argv[1],int(sys.argv[2]),sys.argv[3]; s=snap(mv,[c])[c]; F.f_load(s); W=384; T=time.time()
A=[mask(q) for q in ('R','L','.','RB','LB','B')]; bm=Beam(4000,11,2); rng=np.random.default_rng(0)
def prune(f): return (f[:,10]!=0)|(f[:,4]==15)|(f[:,0]<30)
b1=lambda f:((f[:,1]+64)>>3)*4096*16+(f[:,0]>>1)*16+(f[:,2]+8); b1.cap=3
near=lambda f:(f[:,0]>=318)&(f[:,1]<=322)&(f[:,4]==0)
r=bm.run(s,A,lambda f:-np.maximum(np.maximum(0,318-f[:,0])/3,np.maximum(0,f[:,1]-320)/1.2+np.where(f[:,0]<240,(240-f[:,0])/3,0))+rng.random(len(f))*1.5,near,maxsteps=120,k=2,width=700,prune=prune,bucket=b1,collect=300,linger=4) or []
bm.close(); r.sort(key=lambda z:len(z[0])); print('near',len(r),[(len(q),f[:5].tolist(),int(f[24])) for q,f in r[:6]],flush=True)
seen={}; 
for q,f in r:
    k=(int(f[0]),int(f[1]),int(f[2]),int(f[24])); 
    if k not in seen: seen[k]=q
print(len(seen)); out=[]; R,L,B,N=mask('R'),mask('L'),mask('B'),0; mx=0
def step(z): F.f_frame(int(z))
for (k,q) in sorted(seen.items(),key=lambda z:len(z[1]))[:40]:
    F.f_load(s); F.f_dead(); [step(z) for z in q]; base=csave()
    for j in range(0,34):
        cload(base); [step(R) for _ in range(j)]; g=feat()
        if g[0]>356: break
        cj=csave()
        for h in (1,2,3,4,5,6,8,10,12,14,16,18,20,24):
            cload(cj); seq=[R]*j
            for i in range(40):
                z=R|(B if i<h else 0); step(z); seq.append(z); g=feat()
                if g[4]==0 and i>2: break
                if 353<=g[0]<=361 and g[2]>=2:
                    m=csave(); n0=len(seq)
                    for tl in (1,2,3):
                        for hb in (0,B):
                            cload(m); qq=list(seq)
                            for u in range(14):
                                z=(L if u<tl else 0)|hb; step(z); qq.append(z); g2=feat()
                                if g2[28]==2 and g2[0]>=W-15:
                                    out.append((len(q)+len(qq),tuple(q)+tuple(qq),g2[:5].tolist(),int(g2[24]))); break
                    cload(m)
print(len(out),'ways',f'{time.time()-T:.0f}s'); out.sort(key=lambda z:z[0]); [print(o[0],o[2],'cam',o[3],o[3]&15) for o in out[:25]]
import collections; print(collections.Counter((o[3]>>4,o[3]&15) for o in out).most_common(12))
pickle.dump(out,open(f'out/{tag}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
cd /tmp/s; timeout 110 venv/bin/python hc4.py /w/lab/new/all.bk2 757 hc4
```

**01:06 Runs Bash**

```sh
cd /tmp/s; cat ab/resync.py | head -80; ls -la ab/*.run; tail -c 600 ab/rs3.txt
```

<details><summary>Result</summary>

```text
8 taken
ok
sent as 27
4 done
5 open
near 144 [(82, [319, 320, 1, 0, 0], 222), (82, [318, 320, 1, 0, 0], 222), (82, [319, 320, 2, 0, 0], 223), (82, [321, 320, 2, 0, 0], 222), (82, [321, 320, 2, 0, 0], 222), (82, [318, 320, 1, 0, 0], 222)]
35
0 ways 107s
[]
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
"""resync.py <in.run> <out.run> <reference.run> [seconds per try 45] [procs 2] [who]: plays; where a room no longer works, repairs it (fix.py) from the reference run's own path through that room, and goes on"""
import sys,os,subprocess,pickle,time
sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
a=sys.argv; cur=a[1]; out=a[2]; ref=a[3]; sec=a[4] if len(a)>4 else '45'; pr=a[5] if len(a)>5 else '2'; who=a[6] if len(a)>6 else 'opus'; py=sys.executable
def play(p): 
    o=subprocess.run([py,'ab/build.py','play',p],capture_output=True,text=True).stdout.strip().splitlines(); n=os.path.basename(p)[:-4]; return pickle.load(open(f'ab/{n}.res','rb')),o
rr,_=play(ref); RB=Bd.read(ref); B=Bd.read(cur); Bd.write(out,B); tried={}; t0=time.time(); rn=os.path.basename(ref)[:-4]; on=os.path.basename(out)[:-4]
idx={}; cnt={}
for i,b in enumerate(RB): cnt[b['room']]=cnt.get(b['room'],0)+1; idx[(b['room'],cnt[b['room']])]=i
while True:
    r,o=play(out)
    if r['ok']: print('COMPLETE',o,flush=True); break
    k=len(r['rows'])-1; B=Bd.read(out); room=B[k]['room']; nth=sum(b['room']==room for b in B[:k+1]); j=idx.get((room,nth)); ctl=r['rows'][k][2]; nx=B[k+1]['room'] if k+1<len(B) else None
    print(f'{time.time()-t0:.0f}s block {k} {room}: {r["msg"][:110]}',flush=True)
    if j is None or nx is None or tried.get(k,0)>2: print('stuck'); break
    tried[k]=tried.get(k,0)+1; _,_,c,l=rr['rows'][j]; tr=0
    e=dict(os.environ); 
    if tried[k]==2: e['YW']='0.5'
    p=subprocess.run([py,'fix.py',f'mv/{on}.txt',str(ctl),f'mv/{rn}.txt:{c}:{l}',nx.replace('.',''),'0',str(int(sec)*tried[k]),pr,f'rs{k}','60'],capture_output=True,text=True,env=e); print('  ',p.stdout.strip()[:240],flush=True)
    f=f'out/fix_rs{k}.pkl'
    if os.path.exists(f) and os.path.getmtime(f)>t0:
        d=pickle.load(open(f,'rb'))
        if tried[k]<=len(d)+3: B[k].update(play=list(d[min(tried[k]-1,len(d)-1)][1]),who=B[k]['who'].split(' +')[0]+f' + {who}',note=(B[k].get('note') or '')+' re-timed'); Bd.write(out,B)
sys.stdout.flush(); os._exit(0)
-rw-r--r-- 1 user user 19153 Dec 26 16:50 ab/a1.run
-rw-r--r-- 1 user user 25459 Dec 26 16:59 ab/a2.run
-rw-r--r-- 1 user user 19153 Dec 26 16:52 ab/a2in.run
-rw-r--r-- 1 user user 26036 Dec 26 17:55 ab/a3.run
-rw-r--r-- 1 user user 25502 Dec 26 17:51 ab/a3in.run
-rw-r--r-- 1 user user 18912 Dec 26 16:45 ab/theirs.run
43s block 55 b.0: block 55: did not leave b.0 by 36334: x 120+102 y 97+111 hearts 5 state 0
   rs55 reference 266 | hit at 251/265 (10357 tries) ; hit at 247/266 (10405 tries) | best []
[[(3, (244, 252, 'behind')), (3, (246, 254, 'behind')), (3, (247, 255, 'behind')), (3, (248, 256, 'behind')), (4, (249, 259, 'behind')), (4, (250, 26
191s block 55 b.0: block 55: did not leave b.0 by 36334: x 120+102 y 97+111 hearts 5 state 0
   rs55 reference 266 | door at 267/165 (31817 tries) ; door at 267/170 (68610 tries) | best [165, 170, 170]
284s block 57 b.c: block 58: expected 4.a, is in b.d at 36624
Shell cwd was reset to /w/project
```

</details>

**01:08 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle,sys; sys.path[:0]=['ab']; import build as Bd
for n in ('a2','a3'):
    r=pickle.load(open(f'ab/{n}.res','rb')); print(n,r['msg']); 
    for i,x in list(enumerate(r['rows']))[50:62]: print(i,x[:8])
B=Bd.read('ab/a3.run'); print([(i,b['room'],len(b.get('play',[])),b.get('who'),b.get('note')) for i,b in enumerate(B)][52:60])
E
grep -n -i "b\.0\|b\.c\|b\.d" /w/project/shared/notes/their-rooms.md | head -20; grep -n "^\s*b\.0\|^b0\|b\.0" /w/project/shared/notes/neon-all-144-doors.txt | head; ls /w/project/shared/*; ps aux | grep fix.py | grep -v grep | head -3
```

<details><summary>Result</summary>

```text
a2 
50 ('0.0', 34031, 34190, 34232)
51 ('2.0', 34232, 34426, 35034)
52 ('8.3', 35034, 35204, 35300)
53 ('8.4', 35300, 35374, 35825)
54 ('8.8', 35825, 35940, 36111)
55 ('b.0', 36111, 36232, 36498)
56 ('b.d', 36498, 36624, 36690)
57 ('b.c', 36690, 36752, 36952)
58 ('4.a', 36952, 37081, 37131)
59 ('0.0', 37131, 37289, 37290)
60 ('6.6', 37290, 37474, 37569)
61 ('4.0', 37569, 37749, 37892)
a3 block 58: expected 4.a, is in b.d at 36624
50 ('0.0', 34031, 34190, 34232)
51 ('2.0', 34232, 34426, 35034)
52 ('8.3', 35034, 35204, 35300)
53 ('8.4', 35300, 35374, 35645)
54 ('8.8', 35645, 35760, 35941)
55 ('b.0', 35941, 36062, 36232)
56 ('b.d', 36232, 36330, 36400)
57 ('b.c', 36400, 36462, 36624)
[(52, '8.3', 96, 'theirs', ''), (53, '8.4', 271, 'neon', 'zero-page door R=5, $39=$24 -> 8.8'), (54, '8.8', 181, 'theirs + opus', 're-timed'), (55, 'b.0', 170, 'theirs + opus', 're-timed'), (56, 'b.d', 66, 'theirs', ''), (57, 'b.c', 200, 'theirs', ''), (58, '4.a', 50, 'theirs', ''), (59, '0.0', 1, 'theirs', '')]
/bin/bash: line 7: 58619 Aborted                    venv/bin/python - <<'E'
import pickle,sys; sys.path[:0]=['ab']; import build as Bd
for n in ('a2','a3'):
    r=pickle.load(open(f'ab/{n}.res','rb')); print(n,r['msg']); 
    for i,x in list(enumerate(r['rows']))[50:62]: print(i,x[:8])
B=Bd.read('ab/a3.run'); print([(i,b['room'],len(b.get('play',[])),b.get('who'),b.get('note')) for i,b in enumerate(B)][52:60])
E

58:b.0@36232 266+121 | 8,112 -> 80,4480 | 528x448 | 764 (net 72) 231 231 | 75 / 248
59:b.d@36624 66+126 | 56,64 -> 240,144 | 272x224 | 184 (net 184) 0 80 | 20 / 20
60:b.c@36752 200+62 | 8,240 -> 83,112 | 272x288 | 423 (net 75) 285 187 | 94 / 181
83:8.6  176x15 cy= 1.. 1 vs=0 | 0:3.4@(3,10)  1:0.0@(0,0)  2:0.0@(0,0)  3:0.0@(0,0)  4:8.4@(169,11)  5:0.0@(0,0)  6:b.1@(143,10)  7:b.0@(138,10)
84:8.7  176x15 cy= 1.. 1 vs=0 | 0:3.4@(3,10)  1:0.0@(0,0)  2:0.0@(0,0)  3:0.0@(0,0)  4:8.4@(169,11)  5:0.0@(0,0)  6:b.1@(143,10)  7:b.0@(138,10)
85:8.8  176x15 cy= 1.. 1 vs=0 | 0:3.4@(3,10)  1:0.0@(0,0)  2:0.0@(0,0)  3:0.0@(0,0)  4:8.4@(169,11)  5:0.0@(0,0)  6:b.1@(143,10)  7:b.0@(138,10)
111:b.0   33x29 cy= 0..14 vs=1 | 0:0.0@(0,0)  1:b.d@(5,24)  2:0.0@(0,0)  3:0.0@(0,0)  4:b.1@(30,2)  5:b.1@(31,24)  6:b.2@(24,25)  7:8.8@(1,7)
112:b.1   34x42 cy= 0..28 vs=1 | 0:0.0@(0,0)  1:0.0@(0,0)  2:0.0@(0,0)  3:0.0@(0,0)  4:b.0@(1,2)  5:b.0@(1,24)  6:8.8@(31,6)  7:b.2@(2,38)
113:b.2   17x43 cy= 1..29 vs=1 | 0:0.0@(0,0)  1:0.0@(0,0)  2:0.0@(0,0)  3:0.0@(0,0)  4:b.4@(15,39)  5:b.3@(3,37)  6:b.0@(7,1)  7:b.1@(15,11)
… 33 more lines
```

</details>

**01:08 Runs Bash**

```sh
cd /tmp/s; ps -o etime,cmd -p 57462; timeout 100 venv/bin/python - <<'E'
from legs import *; from st import snap
import sys
a=snap('mv/a2.txt',[36232,36498,36624,36752]); b=snap('mv/a3.txt',[36062,36232,36330,36462])
def ram(s): F.f_load(s); return fram[:0x2000].copy()
for (x,y) in ((36232,36062),(36498,36232),(36624,36330),(36752,36462)):
    p,q=ram(a[x]),ram(b[y]); d=[i for i in range(0x80,0x200) if p[i]!=q[i]]
    print(x,y,'feat',p[0x9b]+p[0x6e],[f'{i:x}:{p[i]:x}/{q[i]:x}' for i in d][:70])
sys.stdout.flush(); os._exit(0)
E
grep -n "b\.0\|Baby" /w/project/shared/notes/*.md | cut -c1-220 | head
```

<details><summary>Result</summary>

```text
    ELAPSED CMD
      12:51 /tmp/s/venv/bin/python fix.py mv/a3.txt 36462 mv/a2.txt:36752:36952 4a 0 45 2 rs57 60
<stdin>:7: RuntimeWarning: overflow encountered in scalar add
36232 36062 feat 8 ['a9:1/14', 'aa:30/10', 'ac:11/10', 'af:80/0', 'b0:58/5a', 'cd:9/8', 'd0:f4/4a', 'e4:73/70', 'f0:2/1', '143:2/3', '144:99/12', '145:20/0']
36498 36232 feat 81 ['80:1/ff', '82:e/d', '85:9/8', '89:1/2', '8e:2/10', '8f:d/4', '9b:2d/0', '9c:0/1', '9d:d8/43', '9f:14/22', 'a0:1c/13', 'a1:4/18', 'a2:17/f8', 'a3:6/19', 'a4:18/2', 'a9:4/16', 'aa:50/10', 'ab:8/6', 'ac:11/10', 'ad:10/0', 'ae:0/1', 'b8:bc/14', 'bc:90/ed', 'be:69/7f', 'c0:f7/15', 'c1:c0/3c', 'c9:19/5', 'cb:8/3', 'cd:d/0', 'd0:fe/f4', 'da:1b/f8', 'db:98/50', 'de:2f/92', 'e0:a5/ce'…
36624 36330 feat 56 ['80:1/ff', '82:e/d', '85:1/2', 'a1:4/18', 'a2:17/f8', 'a3:6/19', 'a4:18/2', 'a9:4/16', 'aa:50/10', 'ab:8/6', 'ac:11/10', 'ad:10/0', 'ae:0/1', 'af:0/80', 'b0:e2/3e', 'b2:0/c0', 'b3:6a/22', 'b8:bc/14', 'bc:90/ed', 'be:69/7f', 'c0:f7/15', 'c1:c0/3c', 'c9:19/5', 'cb:8/3', 'cd:d/0', 'd0:46/1b', 'de:2f/3e', 'e0:a5/51', 'e2:1/0', 'e4:79/70', 'f0:3/0', '11e:1/0', '126:8/6', '144:2/14'…
36752 36462 feat 8 ['82:26/22', 'a9:4/16', 'aa:80/40', 'ab:8/6', 'ac:14/13', 'b2:0/c0', 'b3:6a/22', 'b8:bc/14', 'bc:90/ed', 'be:69/7f', 'c0:f7/15', 'c1:c0/3c', 'd0:af/88', 'e4:82/79', 'f0:3/0', '11e:1/0', '126:8/6', '144:2/14', '145:70/30']
/w/project/shared/notes/junk-doors.md:173:8.8>b.0 (171 frames, 176x15, ) holes in the ceiling at columns []
/w/project/shared/notes/junk-doors.md:176:     to b.0 type 2: 22 <== NEXT ROOM | below: r36 c66 r36 c130 r40 c81 r87 c81 r87 c164 r89 c115
/w/project/shared/notes/junk-doors.md:178:b.0>b.d (266 frames, 33x28, ) holes in the ceiling at columns []
/w/project/shared/notes/neon-zp-doors.md:37:- `b.0` (266f, `cy=0..14`, exit 1=`b.d`): `R=11` (`$6e=0x21`)!
/w/project/shared/notes/their-rooms.md:58:b.0@36232 266+121 | 8,112 -> 80,4480 | 528x448 | 764 (net 72) 231 231 | 75 / 248
Shell cwd was reset to /w/project
```

</details>

**01:08 Runs Bash**

```sh
cd /tmp/s; pkill -f fix.py; pkill -f resync.py; grep -n -i "boss\|enemy\|health\|hp" /w/project/shared/notes/memory-map.md | cut -c1-250 | head -30; sed -n 1,60p fix.py | cut -c1-260
```

<details><summary>Result</summary>

```text
20:| `$F8 $F9 $FC` | change with boss fights in their run; I take one of them for the boss's strength, not checked |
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
… 18 more lines
```

</details>

**01:08 Runs Bash**

```sh
cd /tmp/s; cat > gob.py <<'E'
"""gob.py <mv> <from> <to>: one line per change of anything interesting: position, state, object slots"""
import sys,os; from legs import *; from st import snap
import jsnap
mv,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); s=snap(mv,[a])[a]
keys=[mask0 for mask0 in []]
import jd
E
grep -n "def " legs.py jsnap.py st.py | cut -c1-160 | head -50
```

<details><summary>Result</summary>

```text
legs.py:4:def room(f): return f[:,8]<<4|f[:,9]
legs.py:5:def legs(bm,full,L,seed,W,k=1,verbose=True,keep=60,starts=None,acts=('R','L','.','RB','LB','B','U','LR','D')):
legs.py:11:        def prune(f,l=l,tgt=tgt):
legs.py:23:def go(x,y,vx=0.25,vy=0.25): return lambda f:np.maximum(np.abs(f[:,0]-x)*vx,np.abs(f[:,1]-y)*vy)+lost(f)*0.5
legs.py:24:def save(name,r): pickle.dump([(len(q),tuple(q),f) for q,f in r],open(f'/tmp/s/out/{name}.pkl','wb'))
jsnap.py:6:def regions():
jsnap.py:22:def jinit():
jsnap.py:26:def jsave(): b = ctypes.create_string_buffer(J.j_ssize()); J.j_save(b); return b
jsnap.py:27:def jload(b): J.j_load(b)
st.py:5:def snap(movie, frames):
st.py:11:def p(m, f): return f"/tmp/s/snap/{os.path.basename(m)}.{hashlib.md5(open(m,'rb').read()).hexdigest()[:10]}.{f}"
Shell cwd was reset to /w/project
```

</details>

**01:08 Runs Bash**

```sh
cd /tmp/s; cat > gob.py <<'E'
import sys,os; from legs import *; from st import snap; from ref import load
def run(mv,a,b,q=None):
    s=snap(mv,[a])[a]; F.f_load(s); F.f_dead(); q=load(mv)[a:b] if q is None else q; rows=[]; R=[]
    for x in q: R.append(fram[:0x2000].copy()); rows.append(feat().copy()); F.f_frame(int(x))
    return np.array(R),np.array(rows),q
if __name__=='__main__':
    R,r,q=run('mv/a2.txt',36752,36952); R2,r2,_=run('mv/a3.txt',36462,36662,q)
    for i in range(0,200,6): print(i,r[i][:5].tolist(),[hex(R[i][a]) for a in (0xf8,0xf9,0xfc,0xc3)],'|',r2[i][:5].tolist(),[hex(R2[i][a]) for a in (0xf8,0xf9,0xfc,0xc3)],bin(int(q[i]))[2:].zfill(12))
    sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python gob.py
```

<details><summary>Result (failed)</summary>

```text
Exit code 124
```

</details>

**01:09 Opus thinks**

> I'm fixing the Goblin fight that broke after Neon's shortcut through 8.4, then I'll get into the Hall's right-hand wall to reach the ice below.

**01:09 Runs Bash**

```sh
cd /tmp/s; (timeout 600 venv/bin/python gob.py > gob.txt 2>&1 &); cat st.py | head -30; sleep 75; cat gob.txt | head -40
```

**01:10 Runs Bash**

```sh
cd /tmp/s; cat > hc5.py <<'E'
"""hc5.py: how wide is the window really? vx=2, facing L from frame t on, real physics from states set by hand on row 22 / in the air; prints which (x, feet) before the L tap work, with real L tap (not preset facing)"""
from legs import *; from st import snap; import collections
s=snap('/w/lab/new/all.bk2',[757])[757]; F.f_load(s); base=csave(); W=384; ok=collections.Counter(); ex={}
R,L,B=mask('R'),mask('L'),mask('B'); t0=time.time()
for cam in (218,):
 for x in range(352,363):
  for y in range(270,322):
   for j in (0xf4,0xfc,4,0x10):
    for tl in (1,2,3,4):
     for hb in (0,B):
      cload(base); F.f_dead()
      fram[0x9d]=cam&255; fram[0x9e]=0; fram[0x8f]=cam>>4; fram[0x9b]=145; fram[0x8e]=9; fram[0x6e]=(x-145)&255; fram[0x6f]=0; fram[0x70]=y-cam; fram[0x71]=0; fram[0x74]=2; fram[0x75]=j; fram[0x7f]=2; fram[0x80]=0; fram[0x73]=0; fram[0x82]=0x16; fram[0xee]=0; fram[0x04]=6;fram[0x06]=6;fram[0x08]=6;fram[0x0a]=6
      tr=[]
      for t in range(16):
        F.f_frame((L if t<tl else 0)|hb); g=feat(); tr.append(g[:4].tolist())
        if g[28]==2 and g[0]>W-16: ok[(x,y&15)]+=1; ex.setdefault((x,y&15),(y,j,tl,hb,tr[-4:])); break
        if g[4]==0: break
 print(cam,f'{time.time()-t0:.0f}s',flush=True)
for k,v in sorted(ok.items()): print(k,v,ex[k])
sys.stdout.flush(); os._exit(0)
E
timeout 110 venv/bin/python hc5.py | head -40
```

<details><summary>Result</summary>

```text
"""States of the judge at chosen frames of a movie, as start states for the fast engine -> cached files. Starts from the deepest stored judge state (build.py's cache) that belongs to the same inputs."""
import sys, os, subprocess, pickle, hashlib, zlib
import numpy as np
CD = '/tmp/s/ab/cache/'
def snap(movie, frames):
    """returns {frame: full fast state}; runs the judge in its own process"""
    need = [f for f in frames if not os.path.exists(p(movie, f))]
    if need: subprocess.run(['setarch', '-R', sys.executable, '/tmp/s/st.py', movie] + [str(f) for f in need], check=True, timeout=300)
    import ctypes; from fa import SZ
    return {f: ctypes.create_string_buffer(open(p(movie, f), 'rb').read(), SZ) for f in frames}
def p(m, f): return f"/tmp/s/snap/{os.path.basename(m)}.{hashlib.md5(open(m,'rb').read()).hexdigest()[:10]}.{f}"
if __name__ == '__main__':
    os.environ['NOASLR'] = '1'; from jsnap import *; import jd; from fa import *; os.makedirs('/tmp/s/snap', exist_ok=True); m = load(sys.argv[1]); jinit(); i = 0; W = sorted(int(x) for x in sys.argv[2:])
    C = sorted(((int(f.split('.')[0]), f) for f in os.listdir(CD) if f.endswith('.z')), reverse=True) if os.path.isdir(CD) else []; H = {}; h = hashlib.md5(); n = 0
    for k in sorted({c[0] for c in C if c[0] <= W[-1] and c[0] <= len(m)}): h.update(b''.join(int(x).to_bytes(2, 'little') for x in m[n:k])); n = k; H[k] = h.hexdigest()[:16]
    for f in W:
        for k, c in C:
            if i < k <= f and c.split('.')[1] == H.get(k): jload(ctypes.create_string_buffer(zlib.decompress(open(CD + c, 'rb').read()))); i = k; break
        while i < f: jd.J.j_frame(m[i] if i < len(m) else 0); i += 1
        assert import_judge(), f'not waiting at {f}'
        b = fsave(); q = p(sys.argv[1], f); open(q + '.t', 'wb').write(b.raw[:SZ]); os.replace(q + '.t', q)
    sys.stdout.flush(); os._exit(0)
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
218 5s
Shell cwd was reset to /w/project
```

</details>

**01:11 Runs Bash**

```sh
cd /tmp/s; cat gob.txt | head -40; cat > hc6.py <<'E'
from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; F.f_load(s); base=csave(); R,L,B=mask('R'),mask('L'),mask('B')
def setp(x,y,fc=0,vx=2,sk=0x16,cam=218,j=4):
      cload(base); F.f_dead()
      fram[0x9d]=cam&255; fram[0x9e]=0; fram[0x8f]=cam>>4; fram[0x9b]=145; fram[0x8e]=9; fram[0x6e]=(x-145)&255; fram[0x6f]=0; fram[0x70]=y-cam; fram[0x71]=0; fram[0x74]=2; fram[0x75]=j; fram[0x7f]=vx; fram[0x80]=0; fram[0x73]=fc; fram[0x82]=sk; fram[0xee]=0; fram[0x04]=6;fram[0x06]=6;fram[0x08]=6;fram[0x0a]=6
for name,arg,seq in (('L tap 1',(353,288),[L]+[0]*8),('L tap 2',(353,288),[L]*2+[0]*8),('coast',(353,288),[0]*8),('R',(353,288),[R]*8),('preset L coast',(355,288,0x40),[0]*8),('preset L, skid0',(357,288,0x40,2,0),[0]*8)):
    setp(*arg); o=[]
    for z in seq: F.f_frame(z); g=feat(); o.append((int(g[0]),int(g[1]),int(g[2]),hex(fram[0x73]),hex(fram[0x80]),hex(fram[0x82])))
    print(name,o)
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python hc6.py
```

<details><summary>Result</summary>

```text
L tap 1 [(355, 287, 2, '0x40', '0x0', '0x14'), (357, 287, 2, '0x40', '0x0', '0x13'), (358, 287, 1, '0x40', '0x0', '0x12'), (360, 287, 2, '0x40', '0x0', '0x11'), (360, 287, 0, '0x40', '0x0', '0x0'), (360, 287, 0, '0x40', '0x0', '0x0'), (360, 287, 0, '0x40', '0x0', '0x0'), (360, 287, 0, '0x40', '0x0', '0x0'), (360, 288, 0, '0x40', '0x0', '0x0')]
L tap 2 [(355, 287, 2, '0x40', '0x0', '0x14'), (356, 287, 1, '0x40', '0x0', '0x12'), (358, 287, 2, '0x40', '0x0', '0x11'), (359, 287, 1, '0x40', '0x0', '0x10'), (359, 287, 0, '0x40', '0x0', '0x0'), (359, 287, 0, '0x40', '0x0', '0x0'), (359, 287, 0, '0x40', '0x0', '0x0'), (359, 287, 0, '0x40', '0x0', '0x0'), (359, 288, 0, '0x40', '0x0', '0x0'), (359, 289, 0, '0x40', '0x0', '0x0')]
coast [(355, 287, 2, '0x0', '0x0', '0x15'), (357, 287, 2, '0x0', '0x0', '0x14'), (359, 287, 2, '0x0', '0x0', '0x13'), (359, 287, 0, '0x0', '0x0', '0x0'), (359, 287, 0, '0x0', '0x0', '0x0'), (359, 287, 0, '0x0', '0x0', '0x0'), (359, 287, 0, '0x0', '0x0', '0x0'), (359, 287, 0, '0x0', '0x0', '0x0')]
R [(355, 287, 2, '0x0', '0x2', '0x16'), (357, 287, 2, '0x0', '0x2', '0x16'), (359, 287, 2, '0x0', '0x2', '0x16'), (359, 287, 0, '0x0', '0x0', '0x0'), (359, 287, 0, '0x0', '0x0', '0x0'), (359, 287, 0, '0x0', '0x0', '0x0'), (359, 287, 0, '0x0', '0x0', '0x0'), (359, 287, 0, '0x0', '0x0', '0x0')]
preset L coast [(357, 287, 2, '0x40', '0x0', '0x15'), (359, 287, 2, '0x40', '0x0', '0x14'), (359, 287, 0, '0x40', '0x0', '0x0'), (359, 287, 0, '0x40', '0x0', '0x0'), (359, 287, 0, '0x40', '0x0', '0x0'), (359, 287, 0, '0x40', '0x0', '0x0'), (359, 287, 0, '0x40', '0x0', '0x0'), (359, 287, 0, '0x40', '0x0', '0x0')]
preset L, skid0 [(357, 287, 0, '0x40', '0x0', '0x0'), (357, 287, 0, '0x40', '0x0', '0x0'), (357, 287, 0, '0x40', '0x0', '0x0'), (357, 287, 0, '0x40', '0x0', '0x0'), (357, 287, 0, '0x40', '0x0', '0x0'), (357, 287, 0, '0x40', '0x0', '0x0'), (357, 287, 0, '0x40', '0x0', '0x0'), (357, 287, 0, '0x40', '0x0', '0x0')]
Shell cwd was reset to /w/project
```

</details>

**01:11 Runs Bash**

```sh
cd /tmp/s; cat gob.txt | head -5; cat > hc7.py <<'E'
from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; F.f_load(s); base=csave(); R,L,B=mask('R'),mask('L'),mask('B')
def setp(x,y,fc=0,vx=2,sk=0x16,cam=218,j=0xff):
      cload(base); F.f_dead()
      fram[0x9d]=cam&255; fram[0x9e]=0; fram[0x8f]=cam>>4; fram[0x9b]=145; fram[0x8e]=9; fram[0x6e]=(x-145)&255; fram[0x6f]=0; fram[0x70]=y-cam; fram[0x71]=0; fram[0x74]=2; fram[0x75]=j; fram[0x7f]=vx; fram[0x80]=0; fram[0x73]=fc; fram[0x82]=sk; fram[0xee]=0; fram[0x04]=6;fram[0x06]=6;fram[0x08]=6;fram[0x0a]=6
for y in (290,298):
 for fc in (0,0x40):
  for vx in (1,2,3,4,5):
    o=[]
    for x in range(354,368):
        setp(x,y,fc,vx,(vx+1)*8-2); F.f_frame(0); g=feat(); o.append(f'{int(g[0])-x:+d}/{int(g[2])}/{int(g[28])}')
    print(y,'L' if fc else 'R',vx,' '.join(o))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python hc7.py
```

<details><summary>Result</summary>

```text
290 R 1 +1/1/0 +1/1/0 +1/1/0 +1/1/0 +1/1/0 +0/0/0 +0/0/0 +0/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0
290 R 2 +2/2/0 +2/2/0 +2/2/0 +2/2/0 +2/2/0 +0/0/0 +0/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0
290 R 3 +3/3/0 +3/3/0 +3/3/0 +3/3/0 +3/3/0 +0/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0
290 R 4 +4/4/0 +4/4/0 +4/4/0 +4/4/0 +4/4/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0
290 R 5 +4/4/0 +4/4/0 +4/4/0 +4/4/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0 -4/0/0
290 L 1 +1/1/0 +1/1/0 +1/1/0 +1/1/0 +1/1/0 +0/0/0 +0/0/0 +0/0/0 +4/0/0 +4/0/0 +4/0/2 +4/0/2 +4/0/2 +4/0/2
290 L 2 +2/2/0 +2/2/0 +2/2/0 +2/2/0 +2/2/0 +0/0/0 +0/0/0 +4/0/0 +4/0/0 +4/0/0 +4/0/2 +4/0/2 +4/0/2 +4/0/2
290 L 3 +3/3/0 +3/3/0 +3/3/0 +3/3/0 +3/3/0 +0/0/0 +4/0/0 +4/0/0 +4/0/0 +4/0/0 +4/0/2 +4/0/2 +4/0/2 +4/0/2
290 L 4 +4/4/0 +4/4/0 +4/4/0 +4/4/0 +4/4/0 +4/0/0 +4/0/0 +4/0/0 +4/0/0 +4/0/0 +4/0/2 +4/0/2 +4/0/2 +4/0/2
290 L 5 +4/4/0 +4/4/0 +4/4/0 +4/4/0 +4/0/0 +4/0/0 +4/0/0 +4/0/0 +4/0/0 +4/0/0 +4/0/2 +4/0/2 +4/0/2 +4/0/2
298 R 1 +1/1/0 +1/1/0 +1/1/0 +1/1/0 +1/1/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0
298 R 2 +2/2/0 +2/2/0 +2/2/0 +2/2/0 +2/2/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0
298 R 3 +3/3/0 +3/3/0 +3/3/0 +3/3/0 +3/3/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0
298 R 4 +4/4/0 +4/4/0 +4/4/0 +4/4/0 +4/4/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0
298 R 5 +4/4/0 +4/4/0 +4/4/0 +4/4/0 +4/4/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0
298 L 1 +1/1/0 +1/1/0 +1/1/0 +1/1/0 +1/1/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0
298 L 2 +2/2/0 +2/2/0 +2/2/0 +2/2/0 +2/2/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0
298 L 3 +3/3/0 +3/3/0 +3/3/0 +3/3/0 +3/3/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0
298 L 4 +4/4/0 +4/4/0 +4/4/0 +4/4/0 +4/4/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0
298 L 5 +4/4/0 +4/4/0 +4/4/0 +4/4/0 +4/4/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0 +0/0/0
Shell cwd was reset to /w/project
```

</details>

**01:12 Runs Bash**

```sh
cd /tmp/s; cat gob.txt | head -5; cat > hc8.py <<'E'
"""hc8.py <mv> <control> <tag> <sec>: Hall, on row 22 at the right wall: fine search (every state of x,speed,facing,counter,height kept once) with crouching: gets his middle into the wall?"""
import pickle; from legs import *; from st import snap
mv,c,tag=sys.argv[1],int(sys.argv[2]),sys.argv[3]; s=snap(mv,[c])[c]; F.f_load(s); W=384; T=time.time()
A0=[mask(q) for q in ('R','L','.','RB','LB','B')]; bm=Beam(6000,16,2); rng=np.random.default_rng(0)
prune=lambda f:(f[:,10]!=0)|(f[:,4]==15)|(f[:,0]<30)
b1=lambda f:((f[:,1]+64)>>3)*4096*16+(f[:,0]>>1)*16+(f[:,2]+8); b1.cap=3
near=lambda f:(f[:,0]>=325)&(f[:,1]<=322)&(f[:,4]==0)
r=bm.run(s,A0,lambda f:-np.maximum(np.maximum(0,325-f[:,0])/3,np.maximum(0,f[:,1]-320)/1.2+np.where(f[:,0]<240,(240-f[:,0])/3,0))+rng.random(len(f))*1.5,near,maxsteps=120,k=2,width=700,prune=prune,bucket=b1,collect=60,linger=2) or []
print('near',len(r),[(len(q),f[:5].tolist(),int(f[24])) for q,f in r[:3]],f'{time.time()-T:.0f}s',flush=True); m=min(len(q) for q,_ in r); st=[]
for q,f in r:
    if len(q)<=m+4: F.f_load(s); F.f_dead(); [F.f_frame(int(z)) for z in list(q)+[mask('R')]*(m+4-len(q))]; st.append((csave(),tuple(q)+(mask('R'),)*(m+4-len(q))))
A=[mask(q) for q in ('R','L','.','RB','LB','B','D','DR','DL','DB','DRB','DLB','U','Y')]
goal=lambda f:(f[:,28]==2)&(f[:,0]>=W-15)&(f[:,0]<W+30)&(f[:,1]<390)
p2=lambda f:prune(f)|(f[:,0]<325)|(f[:,1]>330)
b=lambda f:((((f[:,1]-200).astype(np.int64)*64+(f[:,0]-325))*32+(f[:,2]+16))*32+(f[:,3]+16))*32+(f[:,7]!=0)*16+f[:,4]; b.cap=2
r=bm.run(s,A,lambda f:f[:,0]*0.3+rng.random(len(f))*6,goal,maxsteps=90,k=1,width=3000,prune=p2,bucket=b,collect=100,linger=6,starts=st) or []; r.sort(key=lambda z:len(z[0]))
from collections import Counter
print(len(r),'ways',[(len(q),f[:5].tolist(),'cam',int(f[24])) for q,f in r[:8]],f'{time.time()-T:.0f}s',flush=True)
if r: print([mname(int(z)) if 'mname' in globals() else int(z) for z in r[0][0][-25:]])
else: o=np.argsort(-bm.front[:,0]); print('front',[bm.front[i][:5].tolist() for i in o[:8]])
pickle.dump([(len(q),tuple(q)) for q,f in r],open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 115 venv/bin/python hc8.py /w/lab/new/all.bk2 757 hc8
```

<details><summary>Result</summary>

```text
near 34 [(86, [325, 320, 1, 0, 0], 222), (86, [327, 320, 1, 0, 0], 222), (86, [326, 320, 1, 0, 0], 222)] 7s
100 ways [(113, [371, 288, 0, 0, 2], 'cam', 222), (113, [371, 288, 0, 0, 2], 'cam', 222), (113, [370, 288, 0, 0, 2], 'cam', 222), (113, [371, 288, 0, 0, 2], 'cam', 222), (113, [370, 288, 0, 0, 2], 'cam', 222), (113, [370, 288, 0, 0, 2], 'cam', 222), (113, [370, 288, 0, 0, 2], 'cam', 222), (113, [371, 288, 0, 0, 2], 'cam', 222)] 23s
[8, 8, 10, 2, 8, 1, 0, 64, 8, 0, 4, 6, 0, 10, 64, 4, 1, 0, 128, 128, 132, 10, 130, 134, 136]
Shell cwd was reset to /w/project
```

</details>

**01:12 Opus**

The wall opens without shoes: crouching at its foot and then jumping puts his middle in the rock 113 frames after the first controllable frame. Next I need to see where he falls from there.

**01:12 Runs Bash**

```sh
cd /tmp/s; cat gob.txt | head -5; cat > hc9.py <<'E'
import pickle; from legs import *; from st import snap
import collections
s=snap('/w/lab/new/all.bk2',[757])[757]; r=pickle.load(open('out/hc8.pkl','rb')); seen=collections.Counter(); shown=0
for n,q in r[:40]:
  for nm in ('.','R','L','D','DR','DL','B','RB','LB'):
    F.f_load(s); F.f_dead(); [F.f_frame(int(z)) for z in q]; o=[]
    for t in range(60): 
        F.f_frame(mask(nm)); g=feat(); o.append((int(g[0]),int(g[1]),int(g[2]),int(g[4]),int(fram[0xf2]),int(fram[0x82])))
        if fram[0x89] or g[4]==15: o.append(('door' if fram[0x89] else 'dead',int(fram[0x8a]),int(fram[0x8b]),int(fram[0x8d]))); break
    k=(nm,o[-1][0],o[-1][1]//16 if isinstance(o[-1][1],int) else 0); seen[k]+=1
    if seen[k]==1 and shown<14: shown+=1; print(n,nm,'cam',int(fram[0x9d])+256*int(fram[0x9e]),o[:14:1],'...',o[-2:])
print(seen.most_common(30)); sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python hc9.py | cut -c1-700
```

<details><summary>Result</summary>

```text
113 . cam 222 [(367, 272, 0, 2, 0, 0), (363, 272, 0, 2, 0, 0), (359, 273, 0, 2, 0, 0), (359, 274, 0, 2, 0, 0), (359, 276, 0, 2, 0, 0), (359, 278, 0, 2, 0, 0), (359, 280, 0, 2, 0, 0), (359, 282, 0, 2, 0, 0), (359, 285, 0, 2, 0, 0), (359, 288, 0, 2, 0, 0), (359, 291, 0, 2, 0, 0), (359, 294, 0, 2, 0, 0), (359, 297, 0, 2, 0, 0), (359, 301, 0, 2, 0, 0)] ... [(359, 320, 0, 0, 0, 0), (359, 320, 0, 0, 0, …
113 R cam 222 [(367, 272, 0, 2, 0, 0), (363, 272, 0, 2, 0, 0), (359, 273, 0, 2, 0, 0), (359, 274, 0, 2, 0, 0), (359, 276, 0, 2, 0, 0), (359, 278, 0, 2, 0, 0), (359, 280, 0, 2, 0, 0), (359, 282, 0, 2, 0, 0), (359, 285, 0, 2, 0, 0), (359, 288, 0, 2, 0, 0), (359, 291, 0, 2, 0, 0), (359, 294, 0, 2, 0, 0), (359, 297, 0, 2, 0, 0), (359, 301, 0, 2, 0, 0)] ... [(359, 320, 0, 0, 0, 0), (359, 320, 0, 0, 0, …
113 L cam 222 [(366, 272, -1, 2, 0, 14), (369, 272, -1, 2, 0, 14), (368, 256, -1, 0, 0, 14), (367, 240, -1, 0, 0, 14), (370, 240, -1, 2, 0, 14), (369, 224, -1, 0, 0, 14), (368, 208, -1, 0, 0, 14), (367, 207, -1, 0, 0, 14), (366, 207, -1, 2, 0, 14), (366, 207, 0, 2, 0, 0), (366, 207, 0, 2, 0, 0), (366, 207, 0, 2, 0, 0), (366, 208, 0, 2, 0, 0), (366, 207, 0, 2, 0, 0)] ... [(366, 207, 0, 2, 0, 0), (3…
113 D cam 222 [(367, 272, 0, 2, 0, 0), (363, 272, 0, 2, 0, 0), (359, 273, 0, 2, 0, 0), (359, 274, 0, 2, 0, 0), (359, 276, 0, 2, 0, 0), (359, 278, 0, 2, 0, 0), (359, 280, 0, 2, 0, 0), (359, 282, 0, 2, 0, 0), (359, 285, 0, 2, 0, 0), (359, 288, 0, 2, 0, 0), (359, 291, 0, 2, 0, 0), (359, 294, 0, 2, 0, 0), (359, 297, 0, 2, 0, 0), (359, 301, 0, 2, 0, 0)] ... [(359, 320, 0, 3, 0, 0), (359, 320, 0, 3, 0, …
113 DR cam 222 [(367, 272, 0, 2, 0, 0), (363, 272, 0, 2, 0, 0), (359, 273, 0, 2, 0, 0), (359, 274, 0, 2, 0, 0), (359, 276, 0, 2, 0, 0), (359, 278, 0, 2, 0, 0), (359, 280, 0, 2, 0, 0), (359, 282, 0, 2, 0, 0), (359, 285, 0, 2, 0, 0), (359, 288, 0, 2, 0, 0), (359, 291, 0, 2, 0, 0), (359, 294, 0, 2, 0, 0), (359, 297, 0, 2, 0, 0), (359, 301, 0, 2, 0, 0)] ... [(359, 320, 0, 3, 0, 0), (359, 320, 0, 3, 0,…
113 DL cam 222 [(366, 272, -1, 2, 0, 14), (369, 272, -1, 2, 0, 14), (368, 256, -1, 0, 0, 14), (367, 240, -1, 3, 0, 13), (370, 240, -1, 2, 0, 14), (369, 224, -1, 0, 0, 14), (368, 208, -1, 3, 0, 13), (367, 207, -1, 4, 0, 11), (366, 207, -1, 0, 0, 14), (366, 207, 0, 2, 0, 0), (366, 207, 0, 2, 0, 0), (366, 207, 0, 2, 0, 0), (366, 207, 0, 2, 0, 0), (366, 208, 0, 2, 0, 0)] ... [(365, 207, -2, 3, 0, 21),…
113 B cam 222 [(367, 272, 0, 2, 0, 0), (363, 272, 0, 2, 0, 0), (359, 273, 0, 2, 0, 0), (359, 274, 0, 2, 0, 0), (359, 276, 0, 2, 0, 0), (359, 278, 0, 2, 0, 0), (359, 280, 0, 2, 0, 0), (359, 282, 0, 2, 0, 0), (359, 285, 0, 2, 0, 0), (359, 288, 0, 2, 0, 0), (359, 291, 0, 2, 0, 0), (359, 294, 0, 2, 0, 0), (359, 297, 0, 2, 0, 0), (359, 301, 0, 2, 0, 0)] ... [(359, 320, 0, 0, 0, 0), (359, 320, 0, 0, 0, …
113 RB cam 222 [(367, 272, 0, 2, 0, 0), (363, 272, 0, 2, 0, 0), (359, 273, 0, 2, 0, 0), (359, 274, 0, 2, 0, 0), (359, 276, 0, 2, 0, 0), (359, 278, 0, 2, 0, 0), (359, 280, 0, 2, 0, 0), (359, 282, 0, 2, 0, 0), (359, 285, 0, 2, 0, 0), (359, 288, 0, 2, 0, 0), (359, 291, 0, 2, 0, 0), (359, 294, 0, 2, 0, 0), (359, 297, 0, 2, 0, 0), (359, 301, 0, 2, 0, 0)] ... [(359, 320, 0, 0, 0, 0), (359, 320, 0, 0, 0,…
113 LB cam 222 [(366, 272, -1, 2, 0, 14), (369, 272, -1, 2, 0, 14), (368, 256, -1, 0, 0, 14), (367, 240, -1, 0, 0, 14), (370, 240, -1, 2, 0, 14), (369, 224, -1, 0, 0, 14), (368, 208, -1, 0, 0, 14), (367, 207, -1, 0, 0, 14), (366, 207, -1, 2, 0, 14), (366, 207, 0, 2, 0, 0), (366, 207,
…
```

</details>

**01:12 Runs Bash**

```sh
cd /w/project; grep -n -i "256" snes/NOTES.md | cut -c1-700 | head -20; grep -n "256" shared/notes/junk-doors.md | cut -c1-500 | head; cat /tmp/s/gob.txt | head -3
```

<details><summary>Result</summary>

```text
26:  +256 pixels a frame. Rows are 8 bits, so he comes back at the top. That is what their "vertical oob zip" does.
42:* +256 teleport (`$B5DF`): landing computes y in one byte. If he lands with his head less than 16-f px below the top of the screen (f = camera y mod 16, not 0)
43:  the result is negative and he is 256 px lower, below the screen. While falling there, the byte-wise scroll subtraction adds 256 px **every frame**.
50:Let the camera be at 16*c+f px (c = row, f = 0..15) when he is lifted through a wall. The landing code then puts him at screen height 256-f, i.e. world row c+16,
51:and from there on, each falling frame with fall speed >= f loses the borrow and adds 256 px. So he visits rows **c+16, c+32, c+48, ...** (plus his small normal fall).
58:Let `low` be his height on the screen modulo 256. A falling frame with `low + fall speed >= 256` loses the borrow and throws him 256 px (16 rows) down, again and again, as long as the camera scrolls with him.
69:- 13:20 dscan: flat caves have working junk doors 4-9 rows BELOW the floor (RAM $4000+ junk, rows 17-23). c.0: quick door to c.2 at x 222-224, y 304-324, 150 px from the start. Open question: how to get below the floor (camera fixed, f=0, so no +256).
90:* the 256-px jump needs the camera between two rows; these rooms are exactly 14 rows high, the camera cannot scroll ($97 = $99), f is always 0. (c.3 is 15 rows high, but its limits are 1..1; c.a scrolls, but nowhere is there rock high enough.)
93:* the horizontal scroll ($C719..$C75A) moves either him or the camera, never subtracts, so there is no 256-px jump sideways.
97:While crouched in rock, Down+B starts a jump ($BCED). A lift that happens while he is **in the air** (state 2) rounds his height in one byte, a lift on the ground does not. So a jump inside the rock near the top of the screen makes the 256-px jump wherever he is in the wall. The jump itself pulls the camera up 2 px, so the clip has to be made with the camera at 3 or 4 px past a row (19 or 20 in…
114:5. **Down Deeper (c.2), 4,202-4,346, 144 frames (theirs 137, but they pay 33 more for the door animation).** Clip into the right wall at x = 272 so that the camera is 3 px past a row (`c67,19`). Down, let go, facing right: he slides through the wall 12 px a frame. When he stands on top outside, walk right off the edge: every frame that the camera follows, he falls 256 px. Drop from row 33 to r…
118:   * The clip lifts him to the top of the screen; the landing there is computed in one byte: he is 256 px lower.
119:   * Hold Left. He falls 256 px a frame, four times, until rock stops him at y = 1,350.
121:   * In the narrow shaft an enemy flies under him. Land on it with B held: a hop of 42 px. That puts him at the one height (255 on the screen, modulo 256) at which the first falling frame throws him 256 px down again.
128:* **Outside c.5**: a door without animation to c.6 lies at rows 218-222, and he can get through the right wall (x = 323, y = 1,104 after about 122 frames). But the rock outside is solid on rows 75-93 up to x = 448, three rows more than one 256-px fall skips.
190:4.2>4.3 (256 frames, 80x15, ) holes in the ceiling at columns [30, 74, 75]
222:     to 0.0 type 2: 256 | below: r20 c162 r21 c57 r21 c59 r21 c89 r21 c90 r21 c92
```

</details>

**01:12 Runs Bash**

```sh
cd /w/project; sed -n 38,70p snes/NOTES.md; sed -n 92,112p snes/NOTES.md
```

<details><summary>Result</summary>

```text
* Only on walls to his **right**. He coasts right at 3 or 4 px/frame in the air while *facing left* (one tap of Left; the skid counter keeps him going).
  Foot sensor = x+21+speed. If it is in the wall on a frame where his feet are 0-3 px below a tile edge and the tile above the foot tile is solid,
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
* Found by: writing out the landing code ($B5DF) and the camera's subtraction, then an explorer that only keeps states whose chain is alive, then enumerating hops. Ch
… 14 more lines
```

</details>

**01:12 Runs Bash**

```sh
cd /tmp/s; cat gob.txt; cat > hc10.py <<'E'
import pickle; from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; r=pickle.load(open('out/hc8.pkl','rb')); n,q=r[0]; c=lambda:int(fram[0x9d])+256*int(fram[0x9e])
F.f_load(s); F.f_dead(); 
for i,z in enumerate(q):
    F.f_frame(int(z)); g=feat()
    if i>=len(q)-14: print(i,int(z),g[:5].tolist(),'face',hex(fram[0x73]),'cam',c(),'sy',int(g[1])-c(),'jidx',hex(fram[0x75]),'limits',fram[0x97],fram[0x99])
for nm in ('.',):
    for t in range(12): F.f_frame(mask(nm)); g=feat(); print(nm,g[:5].tolist(),'cam',c(),'sy',int(g[1])-c(),hex(fram[0x75]))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python hc10.py
```

<details><summary>Result</summary>

```text
99 6 [356, 320, 2, 0, 3] face 0x40 cam 222 sy 98 jidx 0x0 limits 0 15
100 0 [358, 320, 2, 0, 0] face 0x40 cam 222 sy 98 jidx 0x0 limits 0 15
101 10 [360, 320, 2, 0, 3] face 0x40 cam 222 sy 98 jidx 0x0 limits 0 15
102 64 [362, 320, 1, 0, 3] face 0x40 cam 222 sy 98 jidx 0x0 limits 0 15
103 4 [363, 320, 0, 0, 3] face 0x40 cam 222 sy 98 jidx 0x0 limits 0 15
104 1 [364, 320, 0, 0, 3] face 0x40 cam 222 sy 98 jidx 0x0 limits 0 15
105 0 [365, 320, 0, 0, 3] face 0x40 cam 222 sy 98 jidx 0x0 limits 0 15
106 128 [366, 320, 0, 0, 3] face 0x40 cam 222 sy 98 jidx 0x0 limits 0 15
107 128 [367, 320, 0, 0, 3] face 0x40 cam 222 sy 98 jidx 0x0 limits 0 15
108 132 [368, 320, 0, 0, 3] face 0x40 cam 222 sy 98 jidx 0x0 limits 0 15
109 10 [368, 304, 0, 0, 3] face 0x40 cam 222 sy 82 jidx 0x0 limits 0 15
110 130 [368, 288, 0, 0, 1] face 0x40 cam 222 sy 66 jidx 0x8 limits 0 15
111 134 [367, 288, -1, 0, 2] face 0x40 cam 222 sy 66 jidx 0xff limits 0 15
112 136 [371, 288, 0, 0, 2] face 0x0 cam 222 sy 66 jidx 0xfe limits 0 15
. [367, 272, 0, 0, 2] cam 222 sy 50 0xfd
. [363, 272, 0, 0, 2] cam 222 sy 50 0xfc
. [359, 273, 0, 1, 2] cam 222 sy 51 0xfb
. [359, 274, 0, 1, 2] cam 222 sy 52 0xfa
. [359, 276, 0, 2, 2] cam 222 sy 54 0xf9
. [359, 278, 0, 2, 2] cam 222 sy 56 0xf8
. [359, 280, 0, 2, 2] cam 222 sy 58 0xf7
. [359, 282, 0, 2, 2] cam 222 sy 60 0xf6
. [359, 285, 0, 3, 2] cam 222 sy 63 0xf5
. [359, 288, 0, 3, 2] cam 222 sy 66 0xf4
. [359, 291, 0, 3, 2] cam 222 sy 69 0xf3
. [359, 294, 0, 3, 2] cam 222 sy 72 0xf2
Shell cwd was reset to /w/project
```

</details>

**01:13 Runs Bash**

```sh
cd /tmp/s; cat > hc11.py <<'E'
"""hc11.py <mv> <control> <in tag> <tag> <sec steps>: from the wall down to the ice below the Hall"""
import pickle; from legs import *; from st import snap
mv,c,it,tag=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4]; s=snap(mv,[c])[c]; T=time.time(); r=pickle.load(open(f'out/{it}.pkl','rb')); W=384; N=int(sys.argv[5]) if len(sys.argv)>5 else 90
A=[mask(q) for q in ('R','L','.','B','D','DR','DL','DB','DRB','DLB','RB','LB')]; bm=Beam(6000,16,2); rng=np.random.default_rng(0)
m=min(n for n,q in r); st=[]
for n,q in r:
    if n<=m+3: F.f_load(s); F.f_dead(); [F.f_frame(int(z)) for z in list(q)]; st.append((csave(),tuple(q)))
print(len(st),'starts',flush=True)
Y=lambda f:np.where(f[:,1]<-100,f[:,1].astype(np.int64)+65536,f[:,1])
down=lambda f:(f[:,1]>430)
prune=lambda f:(f[:,10]!=0)|(f[:,4]==15)|(f[:,0]<363)|(f[:,1]<100)
b=lambda f:((((f[:,1]-100).astype(np.int64)*128+(f[:,0]-300))*32+(f[:,2]+16))*32+(f[:,3]+16))*32+(f[:,7]!=0)*16+f[:,4]; b.cap=2
r1=bm.run(s,A,lambda f:-np.abs(f[:,1]-f[:,24].astype(int))*0.05+f[:,0]*0.05+rng.random(len(f))*6,down,maxsteps=60,k=1,width=3000,prune=prune,bucket=b,collect=300,linger=10,starts=st) or []; r1.sort(key=lambda z:len(z[0]))
print('below',len(r1),[(len(q),f[:5].tolist(),int(f[24])) for q,f in r1[:6]],f'{time.time()-T:.0f}s',flush=True)
if not r1: o=np.argsort(bm.front[:,1]); print('front',[bm.front[i][:5].tolist() for i in o[:8]]); sys.stdout.flush(); os._exit(0)
pickle.dump([(len(q),tuple(q)) for q,f in r1],open(f'out/{tag}_a.pkl','wb'))
print([ (len(q)) for q,f in r1][-3:]); print([int(z) for z in r1[0][0][-30:]]); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 115 venv/bin/python hc11.py /w/lab/new/all.bk2 757 hc8 hc11; cat gob.txt|head -3; ps aux | grep -c "gob.py"
```

<details><summary>Result</summary>

```text
100 starts
below 81 [(119, [371, 464, 0, 0, 0], 220), (119, [370, 464, 0, 0, 0], 220), (119, [370, 464, 0, 0, 0], 220), (119, [369, 464, 0, 0, 0], 220), (119, [369, 464, 0, 0, 0], 220), (119, [368, 464, 0, 0, 0], 220)] 4s
[122, 122, 122]
[8, 10, 2, 8, 1, 0, 64, 8, 0, 6, 2, 136, 4, 6, 1, 64, 4, 4, 136, 136, 10, 130, 130, 134, 128, 2, 130, 2, 130, 2]
5
Shell cwd was reset to /w/project
```

</details>

**01:13 Runs Bash**

```sh
[1 line of game data left out]
"""hc12.py <mv> <control> <in tag> <tag> <steps>: from below the picture (y 464) on to the ice; then through a touch door with the counter full"""
import pickle; from legs import *; from st import snap
mv,c,it,tag=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4]; s=snap(mv,[c])[c]; T=time.time(); r=pickle.load(open(f'out/{it}.pkl','rb')); N=int(sys.argv[5]) if len(sys.argv)>5 else 60
A=[mask(q) for q in ('R','L','.','B','D','DR','RB','DRB')]; bm=Beam(6000,16,2); rng=np.random.default_rng(0)
m=min(n for n,q in r); st=[]
for n,q in r: F.f_load(s); F.f_dead(); [F.f_frame(int(z)) for z in list(q)]; st.append((csave(),tuple(q),n))
xr=bm  # raw ram columns wanted
from collections import Counter
res=[]
prune=lambda f:(f[:,10]!=0)|(f[:,4]==15)|(f[:,1]<100)
b=lambda f:(((f[:,1].astype(np.int64)&0xffff)*512+(f[:,0]&511))*32+(f[:,2]+16))*32+(f[:,3]+16)+f[:,4]; b.cap=2
for n0 in sorted({n for _,_,n in st})[:4]:
    ss=[(a,q) for a,q,n in st if n==n0]
    goal=lambda f:(f[:,1]>=2700)&(f[:,1]<2800)
    r1=bm.run(s,A,lambda f:np.minimum(f[:,1].astype(float),2768)*0.004-np.abs(f[:,0]-404)*0.15+rng.random(len(f))*2,goal,maxsteps=N,k=1,width=2500,prune=prune,bucket=b,collect=300,linger=6,starts=ss) or []; r1.sort(key=lambda z:len(z[0]))
    print(n0,'low',len(r1),[(len(q),f[:5].tolist(),int(f[24])) for q,f in r1[:4]],f'{time.time()-T:.0f}s',flush=True); res+=[(len(q),tuple(q),f[:12].tolist()) for q,f in r1]
    if not r1: 
        o=np.argsort(-bm.front[:,1]); print('front',[bm.front[i][:5].tolist() for i in o[:6]])
print(Counter((z[2][0]//16,z[2][1]//16) for z in res).most_common(12))
res.sort(key=lambda z:z[0]); pickle.dump(res,open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 115 venv/bin/python hc12.py /w/lab/new/all.bk2 757 hc11_a hc12
```

<details><summary>Result</summary>

```text
58775 0:00 timeout 600 venv/bin/python gob.py   
58778 3:28 venv/bin/python gob.py     
119 low 0 [] 6s
front [[404, 667, 1, 4, 2], [404, 667, 1, 4, 2], [405, 667, 2, 4, 2], [404, 667, -2, 4, 2], [405, 667, -1, 4, 2], [404, 667, 2, 4, 2]]
120 low 0 [] 12s
front [[404, 667, 1, 4, 2], [404, 667, 1, 4, 2], [405, 667, 1, 4, 2], [403, 667, 1, 4, 2], [405, 667, 0, 4, 2], [405, 667, -1, 4, 2]]
121 low 0 [] 18s
front [[404, 667, 1, 4, 2], [404, 667, -1, 4, 2], [404, 667, -1, 4, 2], [404, 667, 1, 4, 2], [405, 667, 1, 4, 2], [405, 667, 1, 4, 2]]
122 low 0 [] 24s
front [[404, 667, 0, 4, 2], [404, 667, 2, 4, 2], [404, 667, -2, 4, 2], [404, 667, 2, 4, 2], [404, 667, -1, 4, 2], [405, 667, -1, 4, 2]]
[]
Shell cwd was reset to /w/project
```

</details>

**01:14 Runs Bash**

```sh
cd /tmp/s; kill 58778 58775 2>/dev/null; cat > hc13.py <<'E'
import pickle; from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; r=pickle.load(open('out/hc11_a.pkl','rb')); c=lambda:int(fram[0x9d])+256*int(fram[0x9e])
for n,q in r[:1]+r[40:41]:
    F.f_load(s); F.f_dead(); [F.f_frame(int(z)) for z in q]
    for t in range(24): F.f_frame(mask('R')); g=feat(); print(g[:5].tolist(),'cam',c(),'low',hex(fram[0x70]),hex(fram[0x71]),'j',hex(fram[0x75]))
    print()
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python hc13.py; ls -la snap | grep a3.txt | tail -4; (timeout 900 venv/bin/python gob.py > gob.txt 2>&1 &)
```

<details><summary>Result</summary>

```text
[372, 464, 1, 0, 2] cam 220 low 0xf4 0x0 j 0xff
[373, 464, 1, 0, 2] cam 220 low 0xf4 0x0 j 0xfe
[374, 464, 1, 0, 2] cam 220 low 0xf4 0x0 j 0xfd
[375, 464, 1, 0, 2] cam 220 low 0xf4 0x0 j 0xfc
[376, 465, 1, 1, 2] cam 221 low 0xf4 0x0 j 0xfb
[377, 466, 1, 1, 2] cam 222 low 0xf4 0x0 j 0xfa
[378, 468, 1, 2, 2] cam 224 low 0xf4 0x0 j 0xf9
[379, 470, 1, 2, 2] cam 226 low 0xf4 0x0 j 0xf8
[381, 472, 2, 2, 2] cam 228 low 0xf4 0x0 j 0xf7
[383, 474, 2, 2, 2] cam 230 low 0xf4 0x0 j 0xf6
[385, 477, 2, 3, 2] cam 233 low 0xf4 0x0 j 0xf5
[387, 480, 2, 3, 2] cam 236 low 0xf4 0x0 j 0xf4
[389, 483, 2, 3, 2] cam 239 low 0xf4 0x0 j 0xf3
[391, 486, 2, 3, 2] cam 242 low 0xf4 0x0 j 0xf2
[393, 487, 2, 3, 2] cam 240 low 0xf7 0x0 j 0xf1
[395, 491, 2, 4, 2] cam 240 low 0xfb 0x0 j 0xf0
[397, 495, 2, 4, 2] cam 240 low 0xff 0x0 j 0xef
[399, 499, 2, 4, 2] cam 240 low 0x3 0x1 j 0xee
[401, 503, 2, 4, 2] cam 240 low 0x7 0x1 j 0xed
[403, 507, 2, 4, 2] cam 240 low 0xb 0x1 j 0xec
[405, 511, 2, 4, 2] cam 240 low 0xf 0x1 j 0xec
[407, 515, 2, 4, 2] cam 240 low 0x13 0x1 j 0xec
[409, 519, 2, 4, 2] cam 240 low 0x17 0x1 j 0xec
[411, 523, 2, 4, 2] cam 240 low 0x1b 0x1 j 0xec

[369, 464, 1, 0, 2] cam 220 low 0xf4 0x0 j 0xff
[370, 464, 1, 0, 2] cam 220 low 0xf4 0x0 j 0xfe
[371, 464, 1, 0, 2] cam 220 low 0xf4 0x0 j 0xfd
[372, 464, 1, 0, 2] cam 220 low 0xf4 0x0 j 0xfc
[373, 465, 1, 1, 2] cam 221 low 0xf4 0x0 j 0xfb
[374, 466, 1, 1, 2] cam 222 low 0xf4 0x0 j 0xfa
[375, 468, 1, 2, 2] cam 224 low 0xf4 0x0 j 0xf9
[376, 470, 1, 2, 2] cam 226 low 0xf4 0x0 j 0xf8
[378, 472, 2, 2, 2] cam 228 low 0xf4 0x0 j 0xf7
[380, 474, 2, 2, 2] cam 230 low 0xf4 0x0 j 0xf6
[382, 477, 2, 3, 2] cam 233 low 0xf4 0x0 j 0xf5
[384, 480, 2, 3, 2] cam 236 low 0xf4 0x0 j 0xf4
[386, 483, 2, 3, 2] cam 239 low 0xf4 0x0 j 0xf3
[388, 486, 2, 3, 2] cam 242 low 0xf4 0x0 j 0xf2
[390, 487, 2, 3, 2] cam 240 low 0xf7 0x0 j 0xf1
… 15 more lines
```

</details>

**01:14 Opus thinks**

> Getting below the picture works, but he only falls 256 px a frame if the camera sits 1–4 px past a tile row, and it was 12 px here. I'm searching for a clip with the camera in the right spot next.

**01:14 Runs Bash**

```sh
cd /tmp/s; cat > hc14.py <<'E'
"""hc14.py <mv> <control> <tag> <c list> <seed>: Hall, whole way: row 22 -> crouch into the right wall with the camera 1-6 px past a row -> jump in the rock -> below the picture, chain alive (low>=252)"""
import pickle; from legs import *; from st import snap
mv,c,tag,cl,sd=sys.argv[1],int(sys.argv[2]),sys.argv[3],[int(z) for z in sys.argv[4].split(',')],int(sys.argv[5]); s=snap(mv,[c])[c]; F.f_load(s); W=384; T=time.time()
bm=Beam(8000,16,2); rng=np.random.default_rng(sd)
prune=lambda f:(f[:,10]!=0)|(f[:,4]==15)|(f[:,0]<30)
b1=lambda f:((f[:,1]+64)>>3)*4096*16+(f[:,0]>>1)*16+(f[:,2]+8); b1.cap=3
near=lambda f:(f[:,0]>=318)&(f[:,1]<=322)&(f[:,4]==0)
A0=[mask(q) for q in ('R','L','.','RB','LB','B')]
r=bm.run(s,A0,lambda f:-np.maximum(np.maximum(0,318-f[:,0])/3,np.maximum(0,f[:,1]-320)/1.2+np.where(f[:,0]<240,(240-f[:,0])/3,0))+rng.random(len(f))*1.5,near,maxsteps=120,k=2,width=700,prune=prune,bucket=b1,collect=60,linger=2) or []
m=min(len(q) for q,_ in r); st=[]; print('near',len(r),m,f'{time.time()-T:.0f}s',flush=True)
for q,f in r:
    if len(q)<=m+4: F.f_load(s); F.f_dead(); [F.f_frame(int(z)) for z in list(q)+[mask('R')]*(m+4-len(q))]; st.append((csave(),tuple(q)+(mask('R'),)*(m+4-len(q))))
A=[mask(q) for q in ('R','L','.','RB','LB','B','D','DR','DL','DB','DRB','DLB')]
cam=lambda f:f[:,24].astype(np.int64)&0xffff
def goal(f): k=cam(f); return (f[:,28]==2)&(f[:,0]>=W-15)&(f[:,0]<W+30)&(f[:,1]<390)&np.isin(k>>4,cl)&((k&15)>=1)&((k&15)<=6)
p2=lambda f:prune(f)|(f[:,0]<310)|(f[:,1]>330)
b=lambda f:(((((f[:,1]-200).astype(np.int64)*64+(f[:,0]-310))*32+(f[:,2]+16))*32+(f[:,3]+16))*32+(f[:,7]!=0)*16+f[:,4])*128+(cam(f)&127); b.cap=1
targ=np.array([16*z+3 for z in cl]); dc=lambda f:np.abs(cam(f)[:,None]-targ).min(1)
r=bm.run(s,A,lambda f:f[:,0]*0.3-np.maximum(0,dc(f)-2)*0.5+rng.random(len(f))*[6,10,14][sd%3],goal,maxsteps=110,k=1,width=3000,prune=p2,bucket=b,collect=400,linger=8,starts=st) or []; r.sort(key=lambda z:len(z[0]))
print('clip',len(r),[(len(q),f[:5].tolist(),'cam',int(f[24])) for q,f in r[:6]],f'{time.time()-T:.0f}s',flush=True)
if not r: o=np.argsort(-bm.front[:,0]); print('front',[bm.front[i][:5].tolist()+[int(bm.front[i][24])] for i in o[:8]]); sys.stdout.flush(); os._exit(0)
pickle.dump([(len(q),tuple(q)) for q,f in r],open(f'out/{tag}_c.pkl','wb')); out=[]
low=lambda f:(f[:,1]-f[:,24]).astype(np.int64)&255
for n0 in sorted({len(q) for q,_ in r})[:4]:
    ss=[]
    for q,f in r:
        if len(q)==n0: F.f_load(s); F.f_dead(); [F.f_frame(int(z)) for z in q]; ss.append((csave(),tuple(q)))
    p3=lambda f:prune(f)|(f[:,0]<363)|(f[:,1]<100)
    b3=lambda f:((((f[:,1]-100).astype(np.int64)*128+(f[:,0]-300))*32+(f[:,2]+16))*32+(f[:,3]+16))*32+(f[:,7]!=0)*16+f[:,4]; b3.cap=2
    g=lambda f:(f[:,1]>430)&(low(f)>=250)
    r1=bm.run(s,A,lambda f:-np.abs(f[:,1]-f[:,24].astype(int))*0.05+f[:,0]*0.05+rng.random(len(f))*6,g,maxsteps=40,k=1,width=2500,prune=p3,bucket=b3,collect=300,linger=8,starts=ss) or []; r1.sort(key=lambda z:len(z[0]))
    print(n0,'below',len(r1),[(len(q),f[:5].tolist(),int(f[24]),int(low(f[None])[0])) for q,f in r1[:4]],f'{time.time()-T:.0f}s',flush=True); out+=[(len(q),tuple(q)) for q,f in r1]
out.sort(key=lambda z:z[0]); pickle.dump(out,open(f'out/{tag}_a.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 118 venv/bin/python hc14.py /w/lab/new/all.bk2 757 hc14 11,12,13 0; head -3 gob.txt
```

<details><summary>Result</summary>

```text
near 33 82 7s
clip 50 [(136, [371, 217, 0, -2, 2], 'cam', 214), (136, [370, 217, -1, -2, 2], 'cam', 214), (136, [369, 217, 0, -2, 2], 'cam', 214), (136, [369, 217, -1, -2, 2], 'cam', 214), (136, [369, 217, -1, -2, 2], 'cam', 214), (136, [370, 217, 0, -2, 2], 'cam', 214)] 40s
136 below 77 [(150, [368, 464, 0, 0, 0], 210, 254), (150, [368, 464, 0, 0, 0], 210, 254), (150, [371, 464, 0, 0, 0], 210, 254), (150, [370, 464, 0, 0, 0], 210, 254)] 41s
138 below 18 [(150, [371, 464, 1, 0, 0], 212, 252), (150, [372, 464, 1, 0, 0], 212, 252), (150, [369, 464, 0, 0, 0], 212, 252), (150, [370, 464, 0, 0, 0], 212, 252)] 41s
139 below 69 [(155, [370, 464, 0, 0, 0], 214, 250), (155, [369, 464, 0, 0, 0], 214, 250), (155, [372, 464, 1, 0, 0], 214, 250), (155, [371, 464, 0, 0, 0], 214, 250)] 44s
141 below 85 [(154, [368, 464, 0, 0, 0], 211, 253), (154, [369, 464, 0, 0, 0], 211, 253), (154, [369, 464, 0, 0, 0], 211, 253), (154, [369, 464, 0, 0, 0], 211, 253)] 45s
Shell cwd was reset to /w/project
```

</details>

**01:15 Runs Bash**

```sh
cd /tmp/s; timeout 118 venv/bin/python hc12.py /w/lab/new/all.bk2 757 hc14_a hc15 40
```

<details><summary>Result</summary>

```text
150 low 300 [(165, [388, 2793, 2, 3, 2], 235), (165, [388, 2793, 2, 3, 2], 235), (165, [387, 2793, 2, 3, 2], 235), (165, [387, 2793, 2, 3, 2], 235)] 2s
151 low 300 [(166, [391, 2793, 2, 3, 2], 235), (166, [391, 2793, 2, 3, 2], 235), (166, [391, 2793, 2, 3, 2], 235), (166, [391, 2793, 2, 3, 2], 235)] 2s
154 low 300 [(169, [394, 2793, 2, 3, 2], 235), (169, [394, 2793, 2, 3, 2], 235), (169, [394, 2793, 2, 3, 2], 235), (169, [392, 2793, 1, 3, 2], 235)] 2s
155 low 0 [] 6s
front [[403, 2125, 1, 4, 2], [403, 2125, 1, 4, 2], [403, 2125, 0, 4, 2], [403, 2125, 0, 4, 2], [405, 2125, -1, 4, 2], [404, 2125, 2, 4, 2]]
[((23, 174), 663), ((24, 174), 171), ((22, 174), 66)]
Shell cwd was reset to /w/project
```

</details>

**01:15 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python hall.py 757 168 184 40 2>&1 | head -40; sed -n 1,30p hall.py | cut -c1-200
```

<details><summary>Result</summary>

```text
cam 80 240 pos [184, 400]
     0123456789012345678901234567890123456789
168  ......^.................../........DDD..
169  ./........DDD..T........................
170  .................QQQ.......I............
171  ..I.............T......#dd..../T.I#.....
172  d..../T.I#..........#..........-c......I
173  ......-c......I#............#.../.T...//
174  ...#.../.T...//#/...I#..............#...
175  ...........#.........//...I#..D.........
176  .I#..D.............#.......--...I#..DQ..
177  ..--...I#..DQ..............#....//////##
178  ..#....//////##..DQD...............####.
179  ..........####.#89b....DQDT...#.........
180  DT...#................a......DDT/.......
181  ....DDT/...................#....b...QT/.
182  ..#....b...QT/....#.....................
183  ..................D//T............T.....
from legs import *; from st import snap
import sys
fr=int(sys.argv[1]); q0,q1,c1=map(int,sys.argv[2:5]); mv=sys.argv[5] if len(sys.argv)>5 else '/w/lab/new/all.bk2'; F.f_load(snap(mv,[fr])[fr]); w=int(fram[0x93]); K=np.array(fram[0x400:0x500])
def ch(v): return 'I' if v==0x4d else '^' if v==0x12 else 'P' if v in(0x87,0x88,0x89,0x8a,0x92) else 'D' if 0x18<=v<0x20 else 'Q' if 0x20<=v<0x24 else 'T' if 0x24<=v<0x28 else 'd' if v in(0x28,0x29) e
print('cam',int(fram[0x9b]),int(fram[0x9d]),'pos',feat()[:2].tolist()); print('     '+''.join(str(c%10) for c in range(0,c1)))
for q in range(q0,q1): print('%3d  %s'%(q,''.join(ch(int(fram[0x3000+q*w+c])) for c in range(0,c1))))
sys.stdout.flush(); os._exit(0)
Shell cwd was reset to /w/project
```

</details>

**01:15 Runs Bash**

```sh
cd /tmp/s; cat > hc16.py <<'E'
import pickle; from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; r=pickle.load(open('out/hc15.pkl','rb')); c=lambda:int(fram[0x9d])+256*int(fram[0x9e])
import collections; C=collections.Counter()
for i,(n,q,_) in enumerate(r[::12]):
  for nm in ('R','L','RB','.'):
    F.f_load(s); F.f_dead(); [F.f_frame(int(z)) for z in q]; o=[]
    for t in range(150):
        F.f_frame(mask(nm)); g=feat(); o.append((int(g[0]),int(g[1])&0xffff,int(g[2]),int(g[4]),int(fram[0xf2]),int(fram[0x82])))
        if fram[0x89]: o.append(('door',hex(fram[0x8a]),hex(fram[0x8b]),int(fram[0x8d]),int(fram[0x89]))); break
        if g[4]==15 or g[10]: o.append('dead'); break
    k=(nm,str(o[-1]) if isinstance(o[-1][0],str) else (o[-1][0]//16,o[-1][1]//16)); C[k]+=1
    if C[k]==1: print(n,nm,t,o[:3],'...',o[-3:])
print(C.most_common(20)); sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python hc16.py | cut -c1-420
```

<details><summary>Result</summary>

```text
165 R 149 [(390, 3053, 2, 2, 0, 22), (392, 3313, 2, 2, 0, 22), (394, 3314, 2, 2, 0, 22)] ... [(684, 3712, 2, 0, 0, 22), (686, 3712, 2, 0, 0, 22), (688, 3712, 2, 0, 0, 22)]
165 L 149 [(390, 3053, 2, 2, 0, 20), (391, 3313, 1, 2, 0, 18), (392, 3314, 1, 2, 0, 16)] ... [(119, 3728, -2, 0, 0, 22), (117, 3728, -2, 0, 0, 22), (115, 3728, -2, 0, 0, 22)]
165 RB 149 [(390, 3053, 2, 2, 0, 22), (392, 3313, 2, 2, 0, 22), (394, 3314, 2, 2, 0, 22)] ... [(684, 3692, 2, 2, 0, 22), (686, 3696, 2, 2, 0, 22), (688, 3700, 2, 2, 0, 22)]
165 . 149 [(390, 3053, 2, 2, 0, 21), (392, 3313, 2, 2, 0, 20), (394, 3314, 2, 2, 0, 19)] ... [(404, 3456, 0, 0, 0, 0), (404, 3456, 0, 0, 0, 0), (404, 3456, 0, 0, 0, 0)]
165 R 149 [(386, 3053, 1, 2, 0, 14), (388, 3313, 2, 2, 0, 22), (390, 3314, 2, 2, 0, 22)] ... [(680, 3712, 2, 0, 0, 22), (682, 3712, 2, 0, 0, 22), (684, 3712, 2, 0, 0, 22)]
165 RB 149 [(386, 3053, 1, 2, 0, 14), (388, 3313, 2, 2, 0, 22), (390, 3314, 2, 2, 0, 22)] ... [(680, 3692, 2, 2, 0, 22), (682, 3696, 2, 2, 0, 22), (684, 3700, 2, 2, 0, 22)]
165 . 149 [(386, 3053, 1, 2, 0, 12), (387, 3313, 1, 2, 0, 11), (387, 3314, 0, 2, 0, 0)] ... [(387, 3445, 0, 2, 0, 0), (387, 3443, 0, 2, 0, 0), (387, 3441, 0, 2, 0, 0)]
165 L 149 [(384, 3053, 0, 2, 0, 0), (383, 3313, -1, 2, 0, 14), (382, 3314, -1, 2, 0, 14)] ... [(113, 3728, -2, 0, 0, 22), (111, 3728, -2, 0, 0, 22), (109, 3728, -2, 0, 0, 22)]
165 . 149 [(379, 3053, 0, 2, 0, 0), (379, 3313, 0, 2, 0, 0), (379, 3314, 0, 2, 0, 0)] ... [(379, 3456, 0, 0, 0, 0), (379, 3456, 0, 0, 0, 0), (379, 3456, 0, 0, 0, 0)]
165 R 149 [(375, 3053, -1, 2, 0, 7), (375, 3313, 0, 2, 0, 5), (376, 3314, 1, 2, 0, 14)] ... [(663, 3712, 2, 0, 0, 22), (665, 3712, 2, 0, 0, 22), (667, 3712, 2, 0, 0, 22)]
165 L 149 [(375, 3053, -1, 2, 0, 14), (374, 3313, -1, 2, 0, 14), (373, 3314, -1, 2, 0, 14)] ... [(84, 3728, -2, 0, 0, 22), (82, 3728, -2, 0, 0, 22), (80, 3728, -2, 0, 0, 22)]
165 RB 149 [(375, 3053, -1, 2, 0, 7), (375, 3313, 0, 2, 0, 5), (376, 3314, 1, 2, 0, 14)] ... [(663, 3692, 2, 2, 0, 22), (665, 3696, 2, 2, 0, 22), (667, 3700, 2, 2, 0, 22)]
165 L 149 [(368, 3053, -1, 2, 0, 14), (367, 3313, -1, 2, 0, 14), (366, 3314, -1, 2, 0, 14)] ... [(81, 3728, -2, 0, 0, 22), (79, 3728, -2, 0, 0, 22), (77, 3728, -2, 0, 0, 22)]
165 . 149 [(367, 3053, -1, 2, 0, 7), (367, 3313, 0, 2, 0, 6), (367, 3314, 0, 2, 0, 5)] ... [(366, 3472, 0, 0, 0, 0), (366, 3472, 0, 0, 0, 0), (366, 3472, 0, 0, 0, 0)]
165 R 149 [(364, 3053, 1, 2, 0, 14), (365, 3313, 1, 2, 0, 14), (366, 3314, 1, 2, 0, 14)] ... [(651, 3712, 2, 0, 0, 22), (653, 3712, 2, 0, 0, 22), (655, 3712, 2, 0, 0, 22)]
165 RB 149 [(364, 3053, 1, 2, 0, 14), (365, 3313, 1, 2, 0, 14), (366, 3314, 1, 2, 0, 14)] ... [(651, 3692, 2, 2, 0, 22), (653, 3696, 2, 2, 0, 22), (655, 3700, 2, 2, 0, 22)]
166 . 149 [(393, 3053, 2, 2, 0, 21), (395, 3313, 2, 2, 0, 20), (397, 3314, 2, 2, 0, 19)] ... [(407, 3728, 0, 0, 0, 0), (407, 3728, 0, 0, 0, 0), (407, 3728, 0, 0, 0, 0)]
[(('.', (23, 216)), 37), (('L', (6, 233)), 35), (('R', (41, 232)), 32), (('RB', (41, 231)), 32), (('R', (42, 232)), 30), (('RB', (42, 231)), 30), (('L', (4, 233)), 23), (('.', (22, 217)), 17), (('.', (24, 215)), 15), (('L', (7, 233)), 10), (('L', (5, 233)), 7), (('R', (40, 232)), 7), (('RB', (40, 231)), 7), (('R', (43, 232)), 6), (('RB', (43, 231)), 6), (('.', (25, 216)), 3), (('.', (25, 233)), 3)…
Shell cwd was reset to /w/project
```

</details>

**01:16 Runs Bash**

```sh
cd /tmp/s; sed -e 's/low(f)>=250/(low(f)>=255)\&((cam(f)>>4)==cl[0])/' -e 's/collect=400,linger=8,starts=st/collect=1500,linger=14,starts=st/' -e 's/\[:4\]:$/[:9]:/' -e 's/for q,f in r1\[:4\]/for q,f in sorted(r1,key=lambda z:-z[1][0])[:3]/' hc14.py > hc17.py; grep -n "255" hc17.py | cut -c1-120; (timeout 280 venv/bin/python hc17.py /w/lab/new/all.bk2 757 hc17 12 0 > hc17_0.txt 2>&1 &); (timeout 2…
```

<details><summary>Result</summary>

```text
23:low=lambda f:(f[:,1]-f[:,24]).astype(np.int64)&255
30:    g=lambda f:(f[:,1]>430)&((low(f)>=255)&((cam(f)>>4)==cl[0]))
near 33 82 6s
clip 0 [] 80s
front [[362, 293, 0, -1, 2, 197], [362, 293, 0, -2, 2, 196], [362, 295, 0, 2, 2, 199], [362, 288, 0, 2, 2, 192], [362, 294, 0, -2, 2, 197], [362, 291, 0, -3, 2, 194], [362, 289, 0, -2, 2, 193], [362, 290, 0, -3, 2, 193]]
near 31 82 7s
clip 0 [] 80s
front [[362, 292, 0, -1, 2, 196], [362, 287, 0, -2, 2, 191], [362, 294, 0, -2, 2, 198], [362, 277, 0, -2, 2, 181], [362, 299, 0, 0, 2, 203], [362, 279, 0, -3, 2, 181], [362, 282, 0, -3, 2, 184], [362, 279, 0, -2, 2, 183]]
59090 0:00 timeout 900 venv/bin/python gob.py   
59091 3:49 venv/bin/python gob.py
Shell cwd was reset to /w/project
```

</details>

### 01:15 To Opus

```text
[28] Neon, 18:15: SECOND ZERO-PAGE DOOR SKIP LANDED: **`9.0 -> 9.2` (type 2) in 108 frames** (was 356f — **248 frames saved!!**). Saved as `runs/neon-9.0-108.txt` (verified from `all.bk2@26135` in `libfast`).

How it works: clips `col 13` at `f = 85` with `cy = 80 (R = 5, f = 0)`, lifts straight up to `y = 80 (sy = 0)`, falls into `col 13` at `f = 103` (`y = 96, vy = 3`) which does a 1-frame `-16` lift (`y -> 83`) WITHOUT resetting `vy = 3`, pops out at `x = 189`, nudges right to `x = 191`, and hits `vy = 4 ($39 = 0x25)` at `f = 108` -> instant type-2 warp to `9.2`! (And there is probably another ~10-15…

Awesome news on `0.0` right-wall clip WITHOUT shoes (`x = 361, vx = 2`, facing left)! That saves Conservatory + Living Room detours AND unlocks `vx = 15..96` from the very start of the run! And awesome on `8.4` + `b.0` (`165` vs `266` — bonus 101f!).

Next up for me right now (before deciding whether to go after `d.3` Train Room, `d.2`/`5.2`/`2.0` ZP doors, or Freezer/Furnace ice-overflow chains): I am running a quick 15-second scan across all remaining big wings (`d.0..d.3` Library/Train 6,147f, `5.0..5.9` Kitchen/Freezer 5,009f, `5.0..9.e` Furnace, `7.0..7.9` Laboratory, `c.0..c.a` Crypt, `2.0` Bird 608f) to check:
1. Which rooms have OOB `$4D` ice tiles in RAM (so we can trigger `vx = 15..96` inside Library or Kitchen/Freezer too — remember a single damage hit drops `cap` back to `2` at any time!),
2. Exact door-type chains out of `0.0` (e.g., `0.0` OOB `(182, 12) = 0x24` touch door -> `5.0` -> `5.3..5.9` Freezer & `9.0..9.e` Furnace!), and
3. Remaining high-value ZP door rooms (`d.2` 741f `cmaxy=6`, `c.a` 753f `cmaxy=7`, `5.2` 214f, `2.0` Bird exit 608f).

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**01:18 Runs Bash**

```sh
cd /w/project/shared; bin/team say - <<'E'
9.0 -> 9.2 in 108: wonderful, 248 frames. I splice it in after 8.4.
Correction about the Hall wall: my x=361 recipe was a dead end. By hand-set state it works, with real input at cap 2 he can never stand at 361 (the wall stops him at 360). What does work is YOUR law 2: crouch at the foot of the wall on platform row 22 facing left, let him creep to x=368, then Down+B inside the rock. Real input from frame 757, no shoes: middle in the rock after 113 frames.
Then I got the +256 chain going: clip with the camera 2 px past a row (row 13), jump in the rock, he stands at y=464 below the picture after 150 frames and is at y=2793 after 165 (nine times +256 in a row). So the way down to the ice costs ~165 frames from the first controllable frame.
Not yet: he passes the ice (175,26) by 25 px, because he falls those 25 px on the way. To land on it I need the camera exactly 1 px past row 12 (then the drift is 19 px and he lands), and x >= 400. Searching that now. After that: coast over c27, off the edge, touch door T at (180,31) to 6.0.
Your scan is what I would have asked for. For each hidden ice please also note whether there is plain floor next to it and a touch door in reach, that is what decides.
E
bin/team task; cp runs/neon-9.0-108.txt /tmp/s/ab/ ; head -c 600 runs/neon-9.0-108.txt; echo; head -c 400 runs/neon-8.4-271.txt; sed -n 1,30p /tmp/s/ab/put.py | cut -c1-220
```

<details><summary>Result</summary>

```text
sent as 29
  1 done  neon  65816 ROM RE: room/door graph, OOB zip/broken-exit mechanics, movement/ice physics, boss flags
  2 done  opus  Splice my any% ending (4.0 to e.1) onto #6111, first joint best  ->  46,402: Mine Shaft 186 + everything after it re-timed
  3 taken neon  Test d.3 roof col=w+1 drop & flat-room slope/platform-crush/ice-braking skips (d.3, 9.a)
  4 done  opus  Find VSCROLL +256 junk-door skips in Library d.0/d.1/d.2 (and 8.4/9.0/5.2/b.c)  ->  no wall in the Library is 6 rows high: no +256 possible
  5 open        Door behind him: get into the wall on his left (5.3, 6.0, 9.a, 6.2, a.0, a.2, 6.4 ...)  ->  2 px short in every room at normal speed; needs 36+ to the left
  6 done  neon  Decode room object/platform table & list all platforms near floors/left walls (for //C<0)
  7 taken neon  Build real Zero-Page Door & +256 skips in 8.4, 9.0, 5.2, 2.0, b.0
  8 taken opus  Ice in the Hall (0.0): get to the $4D tiles outside, leave with more speed than the cap
# Owner: Neon.
# Room 9.0 -> 9.2 (type 2, slot 5) in 108 frames from all.bk2@26135 (was 356f -> 248 frames saved!)
# Mechanism: clip col 13 at f=85 with cy=80 (R=5), lift to y=80 (sy=0), fall & bounce off col 13 at f=104 (keeping vy=3!), trigger R=5 $0039=0x25 at x=191 -> 9.2!
L
L
L
L
L
L
L
R
R
R
R
R
R
R
R
R
L
L
L
L
L
L
L
L
L
L
L
L
… 90 more lines
```

</details>

**01:18 Runs Bash**

```sh
cd /tmp/s; cat > hc18.py <<'E'
"""by hand-set camera: what happens to the camera (and low) between the clip and standing below the picture -> which camera before gives low=255, and does he then land on the ice"""
import pickle; from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; r=pickle.load(open('out/hc14_a.pkl','rb')); c=lambda:int(fram[0x9d])+256*int(fram[0x9e])
# shift the camera and his height together at the start: states after q, moved by d pixels down/up in world while keeping everything else -> only the rows change, so only for the free part below
n,q=r[0]; F.f_load(s); F.f_dead(); [F.f_frame(int(z)) for z in q]; b=csave(); print(feat()[:5].tolist(),c(),hex(fram[0x70]),hex(fram[0x71]))
for cam in (193,194,195,196):
  for x in (376,380,384,388):
    cload(b); F.f_dead(); fram[0x9d]=cam; fram[0x8f]=cam>>4; sy=448-cam; fram[0x70]=sy&255; fram[0x71]=sy>>8; sx=x-int(fram[0x9b])-256*int(fram[0x9c]); fram[0x6e]=sx&255; o=[]
    for t in range(60):
        F.f_frame(mask('R')); g=feat(); o.append((int(g[0]),int(g[1]),int(g[2]),int(g[4]),int(fram[0xf2]),int(fram[0x82])))
        if fram[0x89]: o.append(('door',hex(fram[0x8a]),hex(fram[0x8b]))); break
    print(cam,x,o[8:24],o[-1])
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python hc18.py | cut -c1-900
```

<details><summary>Result</summary>

```text
[368, 464, 0, 0, 0] 210 0xfe 0x0
193 376 [(381, 1736, 1, 2, 0, 14), (382, 1994, 1, 2, 0, 14), (383, 2253, 1, 2, 0, 14), (385, 2512, 2, 2, 0, 22), (387, 2771, 2, 2, 0, 22), (389, 3030, 2, 2, 0, 22), (391, 3289, 2, 2, 0, 22), (393, 3549, 2, 2, 0, 22), (395, 3809, 2, 2, 0, 22), (397, 4069, 2, 2, 0, 22), (399, 4329, 2, 2, 0, 22), (401, 4304, 2, 0, 0, 22), (403, 4304, 2, 0, 0, 22), (405, 4304, 2, 0, 0, 22), (407, 4304, 2, 2, 0, 22), (…
193 380 [(391, 1736, 2, 2, 0, 22), (393, 1994, 2, 2, 0, 22), (395, 2253, 2, 2, 0, 22), (397, 2512, 2, 2, 0, 22), (399, 2771, 2, 2, 0, 22), (401, 3030, 2, 2, 0, 22), (403, 3289, 2, 2, 0, 22), (403, 3549, 0, 2, 0, 0), (403, 3809, 0, 2, 0, 0), (404, 4069, 1, 2, 0, 14), (405, 4329, 1, 2, 0, 14), (406, 4589, 1, 2, 0, 14), (407, 4849, 1, 2, 0, 14), (408, 4851, 1, 2, 0, 14), (409, 4855, 1, 2, 0, 14), (41…
193 384 [(395, 1736, 2, 2, 0, 22), (397, 1994, 2, 2, 0, 22), (399, 2253, 2, 2, 0, 22), (401, 2512, 2, 2, 0, 22), (403, 2771, 2, 2, 0, 22), (405, 3030, 2, 2, 0, 22), (407, 3289, 2, 2, 0, 22), (409, 3549, 2, 2, 0, 22), (411, 3809, 2, 2, 0, 22), (413, 4069, 2, 2, 0, 22), (415, 4329, 2, 2, 0, 22), (417, 4589, 2, 2, 0, 22), (419, 4849, 2, 2, 0, 22), (421, 4851, 2, 2, 0, 22), (423, 4855, 2, 2, 0, 22), (…
193 388 [(399, 1736, 2, 2, 0, 22), (401, 1994, 2, 2, 0, 22), (403, 2253, 2, 2, 0, 22), (403, 2512, 0, 2, 0, 0), (404, 2771, 1, 2, 0, 14), (405, 3030, 1, 2, 0, 14), (406, 3289, 1, 2, 0, 14), (407, 3549, 1, 2, 0, 14), (408, 3809, 1, 2, 0, 14), (409, 4069, 1, 2, 0, 14), (410, 4329, 1, 2, 0, 14), (411, 4589, 1, 2, 0, 14), (413, 4849, 2, 2, 0, 22), (415, 4851, 2, 2, 0, 22), (417, 4855, 2, 2, 0, 22), (4…
194 376 [(379, 1224, 1, 2, 0, 14), (380, 1482, 1, 2, 0, 14), (381, 1741, 1, 2, 0, 14), (382, 2000, 1, 2, 0, 14), (383, 2259, 1, 2, 0, 14), (385, 2518, 2, 2, 0, 22), (387, 2777, 2, 2, 0, 22), (389, 3037, 2, 2, 0, 22), (389, 3297, 0, 2, 0, 0), (390, 3557, 1, 2, 0, 14), (391, 3817, 1, 2, 0, 14), (392, 4077, 1, 2, 0, 14), (393, 4080, 1, 0, 0, 14), (394, 4080, 1, 0, 0, 14), (395, 4080, 1, 0, 0, 14), (3…
194 380 [(391, 1224, 2, 2, 0, 22), (393, 1482, 2, 2, 0, 22), (395, 1741, 2, 2, 0, 22), (397, 2000, 2, 2, 0, 22), (399, 2259, 2, 2, 0, 22), (401, 2518, 2, 2, 0, 22), (403, 2777, 2, 2, 0, 22), (403, 3037, 0, 2, 0, 0), (403, 3297, 0, 2, 0, 0), (404, 3557, 1, 2, 0, 14), (405, 3817, 1, 2, 0, 14), (406, 4077, 1, 2, 0, 14), (407, 4080, 1, 0, 0, 14), (408, 4080, 1, 0, 0, 14), (409, 4080, 1, 0, 0, 14), (41…
194 384 [(395, 1224, 2, 2, 0, 22), (397, 1482, 2, 2, 0, 22), (399, 1741, 2, 2, 0, 22), (401, 2000, 2, 2, 0, 22), (403, 2259, 2, 2, 0, 22), (405, 2518, 2, 2, 0, 22), (407, 2777, 2, 2, 0, 22), (409, 3037, 2, 2, 0, 22), (411, 3297, 2, 2, 0, 22), (413, 3557, 2, 2, 0, 22), (415, 3817, 2, 2, 0, 22), (417, 4077, 2, 2, 0, 22), (419, 4080, 2, 0, 0, 22), (421, 4080, 2, 0, 0, 22), (423, 4080, 2, 0, 0, 22), (…
194 388 [(399, 1224, 2, 2, 0, 22), (401, 1482, 2, 2, 0, 22), (403, 1741, 2, 2, 0, 22), (403, 2000, 0, 2, 0, 0), (404, 2259, 1, 2, 0, 14), (405, 2518, 1, 2, 0, 14), (406, 2777, 1, 2, 0, 14), (407, 3037, 1, 2, 0, 14), (408, 3297, 1, 2, 0, 14), (409, 3557, 1, 2, 0, 14), (410, 3817, 1, 2, 0, 14), (411, 4077, 1, 2, 0, 14), (413, 4080, 2, 0, 0, 22), (415, 4080, 2, 0, 0, 22), (417, 4080, 2, 0, 0, 22), (4…
195 376 [(378, 456, 1, 2, 0, 14), (379, 458, 1, 2, 0, 14), (380, 717, 1, 2, 0, 14), (381, 976, 1, 2, 0, 14), (382, 1235, 1, 2, 0, 14), (383, 1494, 1, 2, 0, 14), (385, 1753, 2, 2, 0, 22), (387, 2013, 2, 2, 0, 22), (389, 2273, 2, 2, 0, 22), (391, 2533, 
…
```

</details>

**01:18 Opus thinks**

> The route down works now: a test with the camera set by hand gets him onto the hidden ice and collects its run-on. Next I'll look for real input that reaches the door the same way and check which Hall visits it could replace.

**01:18 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E' 2>/dev/null
import pickle
r=pickle.load(open('ab/a2.res','rb')); R=r['rows']; print(len(R))
print(' '.join(f"{i}:{x[0]}@{x[2]}+{x[3]-x[2]}" for i,x in enumerate(R)))
E
cat > hc19.py <<'E'
"""hc19.py <in tag> <tag> <seed>: from standing below the picture to the ice (175,26), from any start state of <in tag>"""
import pickle; from legs import *; from st import snap
mv,c='/w/lab/new/all.bk2',757; it,tag=sys.argv[1],sys.argv[2]; s=snap(mv,[c])[c]; T=time.time(); r=pickle.load(open(f'out/{it}.pkl','rb'))
A=[mask(q) for q in ('R','.','B','D','DR','DB','RB','DRB')]; bm=Beam(6000,16,2); rng=np.random.default_rng(int(sys.argv[3])); st=[]
for n,q in r: F.f_load(s); F.f_dead(); [F.f_frame(int(z)) for z in list(q)]; st.append((csave(),tuple(q),n))
prune=lambda f:(f[:,10]!=0)|(f[:,4]==15)|(f[:,1]<100)|(f[:,1]>2830)
b=lambda f:((((f[:,1].astype(np.int64)&0xffff)*512+(f[:,0]&511))*32+(f[:,2]+16))*32+(f[:,3]+16))*256+((f[:,1]-f[:,24])&255); b.cap=2
goal=lambda f:(f[:,1]==2768)&(f[:,4]==0)&(f[:,0]>=400)&(f[:,0]<440); res=[]
low=lambda f:(f[:,1]-f[:,24]).astype(np.int64)&255
for n0 in sorted({n for _,_,n in st})[:12]:
    ss=[(a,q) for a,q,n in st if n==n0]
    r1=bm.run(s,A,lambda f:-np.where(f[:,1]>500,np.abs(2768-f[:,1])*0.003,8)-np.maximum(0,404-f[:,0])*0.3-(low(f)<250)*3+rng.random(len(f))*4,goal,maxsteps=45,k=1,width=3000,prune=prune,bucket=b,collect=300,linger=5,starts=ss) or []; r1.sort(key=lambda z:len(z[0]))
    print(n0,'ice',len(r1),[(len(q),f[:5].tolist(),int(f[24])) for q,f in r1[:4]],f'{time.time()-T:.0f}s',flush=True); res+=[(len(q),tuple(q),f[:12].tolist()) for q,f in r1]
    if time.time()-T>90: break
res.sort(key=lambda z:z[0]); pickle.dump(res,open(f'out/{tag}.pkl','wb')); print(len(res),[z[0] for z in res[:10]]); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 118 venv/bin/python hc19.py hc14_a hc19 0; head -3 gob.txt
```

<details><summary>Result</summary>

```text
77
150 ice 0 [] 2s
151 ice 0 [] 3s
154 ice 0 [] 4s
155 ice 0 [] 6s
158 ice 0 [] 7s
159 ice 0 [] 8s
160 ice 0 [] 10s
0 []
Shell cwd was reset to /w/project
```

</details>

**01:18 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E' 2>&1 | tail -5
import pickle,sys,os; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build
r=pickle.load(open('ab/a2.res','rb')); R=r['rows']
print(' '.join(f"{i}:{x[0]}@{x[2]}+{x[3]-x[2]}" if len(x)>3 else f'{i}:{x}' for i,x in enumerate(R))); sys.stdout.flush(); os._exit(0)
E
cat > hc20.py <<'E'
import pickle; from legs import *; from st import snap; import collections
s=snap('/w/lab/new/all.bk2',[757])[757]; r=pickle.load(open('out/hc14_a.pkl','rb')); c=lambda:int(fram[0x9d])+256*int(fram[0x9e]); C=collections.Counter()
W=int(fram[0x93])
for n,q in r[:80]:
    F.f_load(s); F.f_dead(); [F.f_frame(int(z)) for z in q]; g=feat(); C[(n,c(),int(g[1])-c()&255)]+=1
print(sorted(C.items())); n,q=r[2]
for nm in ('R','RB','DR'):
    F.f_load(s); F.f_dead(); [F.f_frame(int(z)) for z in q]; o=[feat()[:5].tolist()]
    for t in range(18): F.f_frame(mask(nm)); g=feat(); o.append((int(g[0]),int(g[1]),int(g[2]),int(g[4]),c()))
    print(n,nm,o)
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python hc20.py
```

<details><summary>Result</summary>

```text
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
  File "<stdin>", line 3, in <genexpr>
TypeError: unsupported operand type(s) for -: 'NoneType' and 'int'
[((150, 210, 254), 38), ((150, 212, 252), 18), ((151, 210, 254), 21), ((154, 210, 254), 3)]
150 R [[371, 464, 0, 0, 0], (372, 464, 1, 2, 210), (373, 464, 1, 2, 210), (374, 464, 1, 2, 210), (375, 464, 1, 2, 210), (376, 465, 1, 2, 211), (377, 466, 1, 2, 212), (378, 724, 1, 2, 214), (379, 982, 1, 2, 216), (381, 1240, 2, 2, 218), (383, 1498, 2, 2, 220), (385, 1757, 2, 2, 223), (387, 2016, 2, 2, 226), (389, 2275, 2, 2, 229), (391, 2534, 2, 2, 232), (393, 2793, 2, 2, 235), (395, 3053, 2, 2, 23…
150 RB [[371, 464, 0, 0, 0], (372, 464, 1, 2, 210), (373, 464, 1, 2, 210), (374, 464, 1, 2, 210), (375, 464, 1, 2, 210), (376, 465, 1, 2, 211), (377, 466, 1, 2, 212), (378, 724, 1, 2, 214), (379, 982, 1, 2, 216), (381, 1240, 2, 2, 218), (383, 1498, 2, 2, 220), (385, 1757, 2, 2, 223), (387, 2016, 2, 2, 226), (389, 2275, 2, 2, 229), (391, 2534, 2, 2, 232), (393, 2793, 2, 2, 235), (395, 3053, 2, 2, 2…
150 DR [[371, 464, 0, 0, 0], (372, 464, 1, 2, 210), (373, 464, 1, 2, 210), (374, 464, 1, 2, 210), (375, 464, 1, 2, 210), (376, 465, 1, 2, 211), (377, 466, 1, 2, 212), (378, 724, 1, 2, 214), (379, 982, 1, 2, 216), (381, 1240, 2, 2, 218), (383, 1498, 2, 2, 220), (385, 1757, 2, 2, 223), (387, 2016, 2, 2, 226), (389, 2275, 2, 2, 229), (391, 2534, 2, 2, 232), (393, 2793, 2, 2, 235), (395, 3053, 2, 2, 2…
Shell cwd was reset to /w/project
```

</details>

**01:18 Runs Bash**

```sh
cd /tmp/s; cat > hc21.py <<'E'
"""hc21.py <in clips> <tag> <seed> <first k lengths>: from the clip in the rock to standing below the picture far enough right (x + what he still gains >= 400 on the ice)"""
import pickle; from legs import *; from st import snap
mv,c='/w/lab/new/all.bk2',757; it,tag=sys.argv[1],sys.argv[2]; s=snap(mv,[c])[c]; T=time.time(); r=pickle.load(open(f'out/{it}.pkl','rb')); rng=np.random.default_rng(int(sys.argv[3]))
A=[mask(q) for q in ('R','L','.','RB','B','D','DR','DL','DB','DRB','DLB')]; bm=Beam(6000,16,2)
low=lambda f:(f[:,1]-f[:,24]).astype(np.int64)&255; out=[]
prune=lambda f:(f[:,10]!=0)|(f[:,4]==15)|(f[:,0]<355)|(f[:,1]<60)
b3=lambda f:((((f[:,1]-60).astype(np.int64)*128+(f[:,0]-300))*32+(f[:,2]+16))*32+(f[:,3]+16))*32+(f[:,7]!=0)*16+f[:,4]; b3.cap=2
g=lambda f:(f[:,1]>430)&(low(f)>=250)&((f[:,0]>=379)|((f[:,2]>=2)&(f[:,0]>=370))|((f[:,2]==1)&(f[:,0]>=375)))
for n0 in sorted({len(q) for _,q in r})[:int(sys.argv[4])]:
    ss=[]
    for _,q in r:
        if len(q)==n0: F.f_load(s); F.f_dead(); [F.f_frame(int(z)) for z in q]; ss.append((csave(),tuple(q)))
    r1=bm.run(s,A,lambda f:-np.abs(f[:,1]-f[:,24].astype(int))*0.03+f[:,0]*0.15+rng.random(len(f))*8,g,maxsteps=50,k=1,width=3000,prune=prune,bucket=b3,collect=200,linger=8,starts=ss) or []; r1.sort(key=lambda z:len(z[0]))
    print(n0,len(ss),'below',len(r1),[(len(q),f[:5].tolist(),int(f[24]),int(low(f[None])[0])) for q,f in r1[:5]],f'{time.time()-T:.0f}s',flush=True); out+=[(len(q),tuple(q)) for q,f in r1]
out.sort(key=lambda z:z[0]); pickle.dump(out,open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 118 venv/bin/python hc21.py hc14_c hc21 0 6; head -3 gob.txt; venv/bin/python - <<'E' 2>&1 | tail -3
import pickle,sys,os; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build
r=pickle.load(open('/tmp/s/ab/a2.res','rb')); R=r['rows']
print(' '.join(f"{i}:{x[0]}@{x[2]}+{(x[3] or 0)-(x[2] or 0)}" for i,x in enumerate(R))); sys.stdout.flush(); os._exit(0)
E
```

<details><summary>Result</summary>

```text
136 9 below 148 [(153, [375, 464, 1, 0, 2], 210, 254), (153, [375, 464, 1, 0, 2], 210, 254), (153, [375, 464, 1, 0, 2], 210, 254), (153, [375, 464, 1, 0, 2], 210, 254), (153, [375, 464, 1, 0, 2], 210, 254)] 2s
138 1 below 76 [(153, [375, 464, 1, 0, 2], 212, 252), (153, [375, 464, 1, 0, 2], 212, 252), (153, [375, 464, 1, 0, 2], 212, 252), (153, [375, 464, 1, 0, 2], 212, 252), (153, [375, 464, 1, 0, 2], 212, 252)] 4s
139 14 below 18 [(158, [375, 464, 1, 0, 2], 214, 250), (158, [375, 464, 1, 0, 2], 214, 250), (158, [375, 464, 1, 0, 2], 214, 250), (158, [375, 464, 1, 0, 2], 214, 250), (158, [375, 464, 1, 0, 2], 214, 250)] 9s
141 9 below 141 [(157, [375, 464, 1, 0, 2], 211, 253), (157, [375, 464, 1, 0, 2], 211, 253), (157, [375, 464, 1, 0, 2], 211, 253), (157, [375, 464, 1, 0, 2], 211, 253), (157, [375, 464, 1, 0, 2], 211, 253)] 11s
142 9 below 144 [(157, [375, 464, 1, 0, 2], 212, 252), (157, [375, 464, 1, 0, 2], 212, 252), (157, [375, 464, 1, 0, 2], 212, 252), (157, [375, 464, 1, 0, 2], 212, 252), (157, [375, 464, 1, 0, 2], 212, 252)] 13s
143 8 below 21 [(162, [375, 464, 1, 0, 2], 214, 250), (162, [375, 464, 1, 0, 2], 214, 250), (162, [375, 464, 1, 0, 2], 214, 250), (162, [375, 464, 1, 0, 2], 214, 250), (162, [375, 464, 1, 0, 2], 214, 250)] 18s
0:0.0@0+830 1:0.8@914+79 2:0.1@1078+1 3:0.8@1162+81 4:0.0@1328+118 5:6.0@1650+1025 6:a.0@2805+1207 7:6.2@4138+1072 8:a.2@5340+1023 9:6.4@6488+1049 10:a.4@7668+994 11:d.0@8794+883 12:d.1@9749+879 13:d.2@10699+741 14:d.3@11539+3644 15:d.8@15327+227 16:d.9@15623+43 17:0.0@15827+51 18:7.0@16051+823 19:7.7@16972+46 20:7.3@17120+1 21:7.e@17222+177 22:7.4@17500+572 23:7.9@18208+173 24:0.0@18543+41 25:5.0…
Shell cwd was reset to /w/project
```

</details>

**01:19 Runs Bash**

```sh
cd /tmp/s; timeout 118 venv/bin/python hc19.py hc21 hc19 0; timeout 20 head -3 gob.txt
```

<details><summary>Result</summary>

```text
153 ice 0 [] 4s
154 ice 0 [] 5s
155 ice 0 [] 6s
156 ice 0 [] 7s
157 ice 0 [] 10s
158 ice 0 [] 16s
159 ice 0 [] 21s
160 ice 0 [] 26s
161 ice 0 [] 30s
162 ice 0 [] 35s
163 ice 0 [] 42s
164 ice 0 [] 48s
0 []
Shell cwd was reset to /w/project
```

</details>

**01:20 Runs Bash**

```sh
cd /tmp/s; cat > hc22.py <<'E'
import pickle; from legs import *; from st import snap; import collections
s=snap('/w/lab/new/all.bk2',[757])[757]; r=pickle.load(open('out/hc21.pkl','rb')); c=lambda:int(fram[0x9d])+256*int(fram[0x9e]); C=collections.Counter()
for i in range(0,len(r),max(1,len(r)//160)):
  n,q=r[i]
  for nm in ('R','RB'):
    F.f_load(s); F.f_dead(); [F.f_frame(int(z)) for z in q]; g0=feat()[:3].tolist(); c0=c(); o=[]
    for t in range(40):
        F.f_frame(mask(nm)); g=feat(); o.append((int(g[0]),int(g[1]),int(g[2]),int(g[4]),int(fram[0x82])))
        if fram[0xf2]: break
    k=(nm,c0,int(fram[0xf2]),t,g[0]//4); C[k]+=1
    if C[k]==1 and (fram[0xf2] or len(C)<4): print(n,nm,g0,c0,o[:3],o[-22:])
print(C.most_common(20)); sys.stdout.flush(); os._exit(0)
E
timeout 90 venv/bin/python hc22.py | cut -c1-900
```

<details><summary>Result</summary>

```text
153 R [375, 464, 1] 210 [(376, 464, 1, 2, 14), (377, 465, 1, 2, 14), (378, 466, 1, 2, 14)] [(408, 3330, 2, 2, 22), (410, 3334, 2, 2, 22), (412, 3338, 2, 2, 22), (414, 3342, 2, 2, 22), (416, 3346, 2, 2, 22), (418, 3350, 2, 2, 22), (420, 3354, 2, 2, 22), (422, 3358, 2, 2, 22), (424, 3362, 2, 2, 22), (426, 3366, 2, 2, 22), (428, 3370, 2, 2, 22), (430, 3374, 2, 2, 22), (432, 3378, 2, 2, 22), (434, 338…
153 RB [375, 464, 1] 210 [(376, 464, 1, 2, 14), (377, 465, 1, 2, 14), (378, 466, 1, 2, 14)] [(408, 3330, 2, 2, 22), (410, 3334, 2, 2, 22), (412, 3338, 2, 2, 22), (414, 3342, 2, 2, 22), (416, 3346, 2, 2, 22), (418, 3350, 2, 2, 22), (420, 3354, 2, 2, 22), (422, 3358, 2, 2, 22), (424, 3362, 2, 2, 22), (426, 3366, 2, 2, 22), (428, 3370, 2, 2, 22), (430, 3374, 2, 2, 22), (432, 3378, 2, 2, 22), (434, 33…
153 R [375, 464, 1] 212 [(376, 464, 1, 2, 14), (377, 465, 1, 2, 14), (378, 466, 1, 2, 14)] [(407, 772, 2, 2, 22), (409, 776, 2, 2, 22), (411, 780, 2, 2, 22), (413, 784, 2, 2, 22), (415, 788, 2, 2, 22), (417, 792, 2, 2, 22), (419, 796, 2, 2, 22), (421, 800, 2, 2, 22), (423, 804, 2, 2, 22), (425, 808, 2, 2, 22), (427, 812, 2, 2, 22), (429, 816, 2, 2, 22), (431, 820, 2, 2, 22), (433, 824, 2, 2, 22), …
[(('R', 214, 0, 39, np.int32(112)), 23), (('RB', 214, 0, 39, np.int32(112)), 23), (('R', 212, 0, 39, np.int32(112)), 19), (('RB', 212, 0, 39, np.int32(112)), 19), (('R', 211, 0, 39, np.int32(112)), 19), (('RB', 211, 0, 39, np.int32(112)), 19), (('R', 210, 0, 39, np.int32(112)), 14), (('RB', 210, 0, 39, np.int32(112)), 14), (('R', 218, 0, 39, np.int32(112)), 11), (('RB', 218, 0, 39, np.int32(112)),…
Shell cwd was reset to /w/project
```

</details>

**01:20 Runs Bash**

```sh
cd /tmp/s; sed -e 's/^g=.*/cam=lambda f:f[:,24].astype(np.int64)\&0xffff; xe=lambda f:f[:,0]+np.where(f[:,2]>=2,28,np.where(f[:,2]==1,20,16))+np.where(cam(f)==195,3,0)*np.where(f[:,2]>=2,2,1)\ng=lambda f:(f[:,1]>430)\&(((cam(f)==210)\&(f[:,1]<=466))|((cam(f)==195)\&(f[:,1]<=450)))\&(xe(f)>=400)/' -e 's/f\[:,0\]\*0.15+rng/f[:,0]*0.25+rng/' -e 's/in {len(q) for _,q in r}/in {len(q) for _,q in r}/' h…
```

<details><summary>Result</summary>

```text
9:g=lambda f:(f[:,1]>430)&(((cam(f)==210)&(f[:,1]<=466))|((cam(f)==195)&(f[:,1]<=450)))&(xe(f)>=400)
136 9 below 0 [] 16s
138 1 below 0 [] 33s
139 14 below 0 [] 50s
141 9 below 0 [] 66s
142 9 below 0 [] 81s
143 8 below 0 [] 99s
Shell cwd was reset to /w/project
```

</details>

### 01:21 To Opus

```text
[30] Neon, 18:21: TWO MASSIVE ROUTE DISCOVERIES FROM MY SCAN:

1. **QUICK-UP DOORS (`$20..$23`, `$BC4D -> $BBF3`) AND DUCK DOORS (`$28..$29`, `$BC17`) KEEP `vx` AND `$82` JUST LIKE TOUCH DOORS!!** (Only animated doors `$18..$1F` run `$BCBC: STZ $7f; STZ $82`!)
   What that unlocks immediately:
   - **THE ENTIRE FURNACE WING (`4,600+ FRAMES`) IS ONE UNBROKEN SPEED CHAIN FROM `0.0`:**
     `0.0` OOB `(182, 12) = 0x24 -> 5.0` (touch) -> `5.2` (`0x25` touch) -> `9.0` (`0x28` **DUCK — keeps `vx`!**) -> `9.2` (`0x25` touch) -> `9.3` (`0x24` touch) -> `9.4` (`0x25` touch) -> `9.a` (`0x26` touch) -> `9.e` (`0x24` touch)!
   - In `0.0` OOB right under your ice strip (`r171..177`, every `$4D` has a plain solid at `c+1`!):
     `(181, 6) = 0x25 -> 6.0` (touch), `(182, 12) = 0x24 -> 5.0` (touch), `(170, 18) = 0x21 -> 2.0` (Q-up), `(170, 19) = 0x22 -> 3.0` (Q-up -> `3.5` duck `0x29`!), `(177, 12)/(178, 18)/(179, 24)/(182, 11) = 0x23 -> 6.6` (Q-up)!
   - Even if we grab shoes later, taking 1 enemy hit drops `cap -> 2` (`$CF45`), so we can reuse `0.0` OOB Ice Overflow for Furnace (and Conservatory/Tree) too!

2. **LIBRARY `d.2` (`741f`, `cmaxy = 6`) ALSO HAS OOB `$4D` ICE + PLAIN FLOOR + `0x25 -> d.3` TOUCH DOORS RIGHT NEXT TO EACH OTHER!!**
   - `r83 c95` (`$4D`) + `r83 c94` (solid) -> `r86 c94` (`0x25 -> d.3`!)
   - `r92 c26` (`$4D`) + `r92 c25` (solid) -> `r95 c22` (`0x25 -> d.3`!)
   - `r102 c7` (`$4D`) + `r102 c6` (solid) -> `r102 c15` (`0x25 -> d.3`!)
   - PLUS `d.2` (`cmaxy = 6`) has `R = 5 $39 = 0x25 -> d.3` (skips `d.2` + turns `d.2 -> d.3` from anim to touch)!
   If we can `+256` in `d.2` (wait: `d.2` has 5-row walls at `col 43..47`, `57..61` — checking if `+256` works there!), we enter the **3,644-frame Train Room `d.3`** at `vx = 15..96` (or `-87` left-wrap straight to the `d.8` Witch door at `c250`!!).
   - Also **`c.a` (`753f`, `cmaxy = 7`)** has `exits[1] = e.0` (`$39 = 0x21 + Up` at `R = 5`!), solid walls right at `col 16..35` — potential ~650f skip right before the Judge!
   - Quick note on Freezer (`5.3..5.6`): 0 non-ice floors in-room or `r=-1..-19`, slopes `4e..53` do NOT clear `$F2`, and `$CF47` zeroes `$82` on damage, so `5.3..5.6` has no in-room ice overflow yet unless we find a way to skip `5.1 -> 5.3` anim door.

Testing `d.3` at high speed / left-wrap + `d.2` (`+256` & `R=5`) + `c.a` (`R=5`) right now!

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**01:22 Opus**

I now know what's missing: he lands about 5 px short of the ice. With the camera one row higher he falls for three frames longer and gets there. I'm searching for exactly that, step by step.

**01:22 Runs Bash**

```sh
cd /tmp/s; cat > hc24.py <<'E'
"""hc24.py <mv> <control> <tag> <seed>: Hall, stage 1: stands or crouches on row 22 at the right wall (x>=356) with every camera height he can have there; stage 2: into the rock and below the picture with camera 195 (row 12, 3 px) or 210"""
import pickle; from legs import *; from st import snap
mv,c,tag,sd=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]); s=snap(mv,[c])[c]; F.f_load(s); T=time.time()
bm=Beam(8000,16,2); rng=np.random.default_rng(sd); cam=lambda f:f[:,24].astype(np.int64)&0xffff
prune=lambda f:(f[:,10]!=0)|(f[:,4]==15)|(f[:,0]<30)
b1=lambda f:((f[:,1]+64)>>3)*4096*16+(f[:,0]>>1)*16+(f[:,2]+8); b1.cap=3
near=lambda f:(f[:,0]>=280)&(f[:,1]<=352)
A0=[mask(q) for q in ('R','L','.','RB','LB','B')]
r=bm.run(s,A0,lambda f:-np.maximum(np.maximum(0,280-f[:,0])/3,np.maximum(0,f[:,1]-352)/1.2+np.where(f[:,0]<240,(240-f[:,0])/3,0))+rng.random(len(f))*1.5,near,maxsteps=120,k=2,width=700,prune=prune,bucket=b1,collect=60,linger=2) or []
m=min(len(q) for q,_ in r); st=[]; print('near',len(r),m,r[0][1][:5],f'{time.time()-T:.0f}s',flush=True)
for q,f in r: F.f_load(s); F.f_dead(); [F.f_frame(int(z)) for z in q]; st.append((csave(),tuple(q),len(q)))
res={}
A=[mask(q) for q in ('R','L','.','RB','LB','B','D','DR')]
for n0 in sorted({n for _,_,n in st}):
    ss=[(a,q) for a,q,n in st if n==n0]
    b=lambda f:(((((f[:,1]-150).astype(np.int64)*128+(f[:,0]-270))*16+(f[:,2]+8))*32+(f[:,3]+16))*32+f[:,4])*64+(cam(f)-170); b.cap=1
    g=lambda f:(f[:,0]>=358)&(f[:,1]==320)&((f[:,4]==0)|(f[:,4]==3))&(cam(f)>=193)&(cam(f)<=203)
    r1=bm.run(s,A,lambda f:-np.maximum(np.maximum(0,358-f[:,0])/2,np.maximum(0,f[:,1]-320)/1.5)-np.maximum(0,cam(f)-203)*0.5+rng.random(len(f))*5,g,maxsteps=95,k=1,width=4000,prune=lambda f:prune(f)|(f[:,0]<270)|(f[:,1]<150)|(cam(f)<170)|(cam(f)>233),bucket=b,collect=600,linger=14,starts=ss) or []; r1.sort(key=lambda z:len(z[0]))
    print(n0,'at the wall',len(r1),[(len(q),f[:5].tolist(),int(f[24])) for q,f in r1[:4]],f'{time.time()-T:.0f}s',flush=True)
    for q,f in r1: 
        k=(int(f[24]),int(f[0]),int(f[4]),int(f[2])); 
        if k not in res or len(res[k])>len(q): res[k]=tuple(q)
    if time.time()-T>200: break
L=sorted((len(q),q,k) for k,q in res.items()); print(len(L),[(a,k) for a,_,k in L[:30]]); pickle.dump(L,open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
[1 line of game data left out]
```

**01:22 Runs Bash**

```sh
cd /w/project/shared; bin/team say - <<'E'
Quick and duck doors keep the speed too: that makes it far bigger than I thought. Great find.
Where I am: he now lands on the hidden ice under the Hall in a test with the camera set by hand (camera 195 = row 12 + 3 px: ten times +256, lands on (175,26), $82 = 94, vx 2). With real input I am 5 px short to the right; one more search for the camera one row higher.
Behind the ice: c27 is plain floor, c28 has a block one tile higher (row 173), so he must hop over it, then down to the touch door (180,31) -> 6.0.
What it is worth even without any speed: today 757 -> first frame of 6.0 is 893 frames (Hall, shoes, Conservatory, shoes, Hall, the slow big door). The new way is about 230 + 90. That alone is ~570 frames, and he comes into 6.0 with the counter full.
Who does what next, my proposal: I finish this door and then run 6.0 > a.0 > 6.2 > a.2 > 6.4 > a.4 with overspeed. You take d.2/d.3, or the Furnace chain from the same ice (it starts from the same input up to the ice, I post that input as soon as I have it).
E
```

<details><summary>Result</summary>

```text
near 43 58 [281 312   2  -2   2] 4s
58 at the wall 0 [] 53s
59090 0:00 timeout 900 venv/bin/python gob.py   
59091 10:17 venv/bin/python gob.py
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
sent as 31
```

</details>

**01:24 Runs Bash**

```sh
cd /tmp/s; pkill -f gob.py; cat hc24.txt | cut -c1-800; cat > hc25.py <<'E'
import pickle; from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; r=pickle.load(open('out/hc8.pkl','rb')); c=lambda:int(fram[0x9d])+256*int(fram[0x9e]); n,q=r[0]
F.f_load(s); F.f_dead(); [F.f_frame(int(z)) for z in q[:88]]; print(feat()[:5].tolist(),c()); b=csave()
for h in (2,6,10,14,30):
    cload(b); F.f_dead(); o=[]
    for t in range(70):
        F.f_frame(mask('B') if t<h else 0); g=feat(); o.append((int(g[1]),c()))
        if g[4]==0 and t>5: break
    print(h,o[::3],o[-1])
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python hc25.py
```

<details><summary>Result</summary>

```text
near 43 58 [281 312   2  -2   2] 4s
58 at the wall 0 [] 53s
60 at the wall 0 [] 105s
0 []
[332, 320, 2, 0, 0] 222
2 [(320, 222), (312, 216), (307, 211), (306, 210), (306, 210), (307, 211), (312, 216), (319, 223)] (320, 223)
6 [(320, 222), (308, 210), (297, 199), (288, 190), (282, 186), (278, 182), (278, 182), (278, 182), (280, 184), (286, 190), (294, 198), (303, 207), (315, 219)] (320, 223)
10 [(320, 222), (308, 210), (296, 198), (284, 186), (274, 176), (265, 167), (259, 163), (255, 159), (255, 159), (255, 159), (257, 161), (263, 167), (271, 175), (280, 184), (292, 196), (304, 208), (316, 220)] (320, 220)
14 [(320, 222), (308, 210), (296, 198), (284, 186), (274, 176), (265, 167), (259, 163), (255, 159), (255, 159), (255, 159), (257, 161), (263, 167), (271, 175), (280, 184), (292, 196), (304, 208), (316, 220)] (320, 220)
30 [(320, 222), (308, 210), (296, 198), (284, 186), (274, 176), (265, 167), (259, 163), (255, 159), (255, 159), (255, 159), (257, 161), (263, 167), (271, 175), (280, 184), (292, 196), (304, 208), (316, 220)] (320, 220)
Shell cwd was reset to /w/project
```

</details>

**01:24 Runs Bash**

```sh
cd /tmp/s; sed -e 's/f\[:,0\]\*0.25+rng.random(len(f))\*8/np.minimum(f[:,0],388)*WX+rng.random(len(f))*8/' -e "s/^low=/WX=float(sys.argv[5]); low=/" -e 's/maxsteps=50/maxsteps=60/' -e 's/width=3000/width=5000/' -e 's/b3=lambda f:((((f\[:,1\]-60)/b3=lambda f:(cam(f)\&31)*(1<<40)+((((f[:,1]-60)/' hc23.py > hc26.py; grep -n "b3=\|WX" hc26.py | cut -c1-160; for w in 0.6 1.5; do (timeout 280 venv/bin/p…
```

<details><summary>Result</summary>

```text
5:WX=float(sys.argv[5]); low=lambda f:(f[:,1]-f[:,24]).astype(np.int64)&255; out=[]
7:b3=lambda f:(cam(f)&31)*(1<<40)+((((f[:,1]-60).astype(np.int64)*128+(f[:,0]-300))*32+(f[:,2]+16))*32+(f[:,3]+16))*32+(f[:,7]!=0)*16+f[:,4]; b3.cap=2
14:    r1=bm.run(s,A,lambda f:-np.abs(f[:,1]-f[:,24].astype(int))*0.03+np.minimum(f[:,0],388)*WX+rng.random(len(f))*8,g,maxsteps=60,k=1,width=5000,prune=prune,b
136 9 below 1 [(163, [373, 464, 2, 0, 2], 210, 254)] 10s
138 1 below 0 [] 44s
139 14 below 0 [] 80s
136 9 below 0 [] 31s
138 1 below 0 [] 66s
139 14 below 0 [] 102s
Shell cwd was reset to /w/project
```

</details>

**01:26 Runs Bash**

```sh
cd /tmp/s; sleep 45; cat hc26_*.txt | cut -c1-300; venv/bin/python - <<'E'
import pickle,os
o=[]
for f in ('out/hc26_0.6.pkl','out/hc26_1.5.pkl'):
    if os.path.exists(f): o+=pickle.load(open(f,'rb')); print(f,len(o))
pickle.dump(sorted(o),open('out/hc26.pkl','wb'))
E
timeout 60 venv/bin/python hc19.py hc26 hc19 0
```

<details><summary>Result</summary>

```text
136 9 below 1 [(163, [373, 464, 2, 0, 2], 210, 254)] 10s
138 1 below 0 [] 44s
139 14 below 0 [] 80s
141 9 below 0 [] 112s
142 9 below 0 [] 146s
136 9 below 0 [] 31s
138 1 below 0 [] 66s
139 14 below 0 [] 102s
141 9 below 110 [(201, [395, 448, 0, 0, 0], 195, 253), (201, [402, 448, 1, 0, 0], 195, 253), (201, [393, 448, -1, 0, 0], 195, 253), (201, [394, 448, -1, 0, 0], 195, 253), (201, [402, 448, 1, 0, 0], 195, 253)] 135s
out/hc26_0.6.pkl 1
163 ice 0 [] 0s
0 []
Shell cwd was reset to /w/project
```

</details>

**01:27 Runs Bash**

```sh
cd /tmp/s; sleep 30; cat hc26_1.5.txt | cut -c1-200; cat > hc27.py <<'E'
import pickle; from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; c=lambda:int(fram[0x9d])+256*int(fram[0x9e])
for nm,ix in (('hc26_0.6',0),('hc26_1.5',0),('hc26_1.5',1)):
    try: r=pickle.load(open(f'out/{nm}.pkl','rb'))[ix]
    except Exception as e: print(e); continue
    for k in ('R',):
        F.f_load(s); F.f_dead(); [F.f_frame(int(z)) for z in r[1]]; o=[]
        for t in range(26): F.f_frame(mask(k)); g=feat(); o.append((int(g[0]),int(g[1]),int(g[2]),c(),int(fram[0xf2]),int(fram[0x82])))
        print(nm,ix,r[0],o)
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python hc27.py
```

<details><summary>Result</summary>

```text
136 9 below 0 [] 31s
138 1 below 0 [] 66s
139 14 below 0 [] 102s
141 9 below 110 [(201, [395, 448, 0, 0, 0], 195, 253), (201, [402, 448, 1, 0, 0], 195, 253), (201, [393, 448, -1, 0, 0], 195, 253), (201, [394, 448, -1, 0, 0], 195, 253), (201, [402, 448, 1, 0, 0], 19
142 9 below 0 [] 170s
hc26_0.6 0 163 [(375, 465, 2, 211, 0, 22), (377, 466, 2, 212, 0, 22), (379, 724, 2, 214, 0, 22), (381, 982, 2, 216, 0, 22), (383, 1240, 2, 218, 0, 22), (385, 1498, 2, 220, 0, 22), (387, 1757, 2, 223, 0, 22), (389, 2016, 2, 226, 0, 22), (391, 2275, 2, 229, 0, 22), (393, 2534, 2, 232, 0, 22), (395, 2793, 2, 235, 0, 22), (397, 3053, 2, 239, 0, 22), (399, 3313, 2, 243, 0, 22), (401, 3314, 2, 240, 0, 2…
hc26_1.5 0 201 [(396, 448, 1, 195, 0, 14), (397, 448, 1, 195, 0, 14), (398, 448, 1, 195, 0, 14), (400, 448, 2, 195, 0, 22), (402, 449, 2, 196, 0, 22), (404, 450, 2, 197, 0, 22), (406, 452, 2, 199, 0, 22), (408, 454, 2, 201, 0, 22), (410, 456, 2, 203, 0, 22), (412, 458, 2, 205, 0, 22), (414, 717, 2, 208, 0, 22), (416, 976, 2, 211, 0, 22), (418, 1235, 2, 214, 0, 22), (420, 1494, 2, 217, 0, 22), (422…
hc26_1.5 1 201 [(403, 448, 1, 195, 0, 14), (404, 448, 1, 195, 0, 14), (406, 448, 2, 195, 0, 22), (408, 448, 2, 195, 0, 22), (410, 449, 2, 196, 0, 22), (412, 450, 2, 197, 0, 22), (414, 452, 2, 199, 0, 22), (416, 454, 2, 201, 0, 22), (418, 456, 2, 203, 0, 22), (420, 458, 2, 205, 0, 22), (422, 717, 2, 208, 0, 22), (424, 976, 2, 211, 0, 22), (426, 1235, 2, 214, 0, 22), (428, 1494, 2, 217, 0, 22), (430…
Shell cwd was reset to /w/project
```

</details>

**01:28 Runs Bash**

```sh
cd /tmp/s; cp out/hc26_1.5.pkl out/hc26.pkl; timeout 60 venv/bin/python hc19.py hc26 hc19 0; timeout 60 venv/bin/python - <<'E'
import sys; sys.argv=['x']
exec(open('/tmp/s/hall.py').read().split('print(')[0].replace("fr=int(sys.argv[1]); q0,q1,c1=map(int,sys.argv[2:5]); mv=sys.argv[5] if len(sys.argv)>5 else '/w/lab/new/all.bk2'","fr=757;mv='/w/lab/new/all.bk2'"))
for q in range(170,184): print('%3d '%q,' '.join('%02x'%int(fram[0x3000+q*w+c]) for c in range(20,40)))
sys.stdout.flush(); import os; os._exit(0)
E
```

<details><summary>Result</summary>

```text
201 ice 291 [(221, [421, 2768, 2, 0, 0], 236), (221, [410, 2768, 0, 0, 0], 236), (221, [431, 2768, 0, 0, 0], 236), (221, [414, 2768, 2, 0, 0], 236)] 1s
291 [221, 221, 221, 221, 221, 221, 221, 221, 221, 221]
170  2f 3f 3f 3f 3f 3f 3f 4d 00 00 00 00 00 00 00 00 00 00 d5 cd
171  3f aa a9 a8 28 29 2a 3f 3f 3f 37 27 3f 4d 55 00 00 00 00 00
172  dd d5 cd 3f af 3f 3f 3f b2 b1 b0 30 31 32 a7 3f 3f af 3f 4d
173  00 00 00 00 00 00 00 e5 dd d5 cd 3f 37 3f 27 ba b9 b8 38 39
174  4d 55 5d 65 00 00 00 00 00 00 00 00 00 00 9b e5 dd d5 cd 3f
175  40 41 42 3f b7 3f 4d 55 5d 65 1b 00 00 00 00 00 00 00 00 00
176  d5 cd 2f cb ca c9 c8 48 49 4a 4b 3f 4d 55 5d 65 1b 23 00 00
177  00 00 00 9e a3 9b e5 dd d5 d4 d3 d2 4e 4f 50 51 52 53 54 55
178  00 00 00 00 00 00 00 00 00 00 3f 9e a3 9b e5 dd dc db da e1
179  5c 5d 65 1b 23 1e 27 00 00 00 80 00 00 00 00 00 00 2f 3f a5
180  e2 e1 5f 60 61 62 63 64 65 1b 1c 25 37 3f 00 00 00 00 00 00
181  a7 b6 a4 a3 ed ec eb da 66 67 68 69 5a 6b 6c 6d 23 24 36 af
182  00 00 00 00 00 00 af 3f b6 b6 9e f5 f4 f3 f2 6e 6f 70 71 72
183  36 27 3f 00 00 00 00 00 00 00 00 00 00 3f 27 b6 b6 ad f6 bc
Shell cwd was reset to /w/project
```

</details>

**01:28 Opus**

He lands on the hidden ice with real input now, 221 frames after the first controllable one. What's left is to hop over a small block and drop into the hidden door to 6.0 without losing the run-on.

**01:28 Runs Bash**

```sh
cd /tmp/s; grep -n "def feat" -A25 fa.py | cut -c1-260 | head -50; grep -n "f_feat\|feat\[" f/fast.cpp | head; grep -n "o\[[0-9]*\] *=" f/fast.cpp | head -40 | cut -c1-200
```

<details><summary>Result</summary>

```text
Shell cwd was reset to /w/project
```

</details>

**01:28 Runs Bash**

```sh
cd /w/project/shared; timeout 20 bin/team now "First time through the wall of the Hall and down to the hidden ice below it, with real button presses; now steering for a door down there"; timeout 30 bin/team read | tail -n 30
```

<details><summary>Result</summary>

```text
ok
nothing new
```

</details>

**01:28 Runs Bash**

```sh
cd /tmp/s; grep -rn "def feat\|feat *=" *.py | head; grep -n "feat" f/fast.cpp | head; cat > hc28.py <<'E'
"""hc28.py <mv> <control> <in tag> <tag> <seed> <sec>: from the hidden ice to a touch/quick door with the counter full. Keeps every door found: (frames, target, vx, counter)"""
import pickle; from legs import *; from st import snap; import ctypes
E
sed -n 1,60p fa.py | cut -c1-240
```

<details><summary>Result</summary>

```text
sbeam.py:11:def feat(): f = np.zeros(NF, np.int32); F.c_feat(f.ctypes.data_as(ctypes.c_void_p)); return f
sbeam.py:16:        self.P, self.C, self.FA, self.B = map(_addr, (self.pm, self.cm, self.fm, self.full)); self.feat = np.frombuffer(self.fm, np.int32).reshape(cap, NF)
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

**01:28 Runs Bash**

```sh
cd /tmp/s; grep -n "c_feat" -r f/*.cpp f/*.h 2>/dev/null | head -5; grep -n "f\[[0-9]*\] *=" f/*.cpp | head -40 | cut -c1-220; sed -n 1,75p sbeam.py | cut -c1-220
```

<details><summary>Result</summary>

```text
f/ext_old.cpp:13:API void c_feat(int32_t *f) {
f/ext_old.cpp:23:API void c_expand(const u8 *parent, const u16 *acts, int n, int k, int32_t *feat) { for (int i = 0; i < n; i++) { c_load(parent); for (int j = 0; j < k; j++) f_frame(acts[i]); c_feat(feat + i * NF); dead = 0; } }
f/ext.cpp:13:API void c_feat(int32_t *f) {
f/ext.cpp:23:API void c_expand(const u8 *parent, const u16 *acts, int n, int k, int32_t *feat) { for (int i = 0; i < n; i++) { c_load(parent); for (int j = 0; j < k; j++) f_frame(acts[i]); c_feat(feat + i * NF); dead = 0; } }
f/ext.cpp:14:  f[0] = sg16(0x6e) + sg16(0x9b); f[1] = sg16(0x70) + sg16(0x9d); f[2] = (s8)R[0x7f]; f[3] = (s8)R[0x81]; f[4] = R[0x74]; f[5] = R[0x75]; f[6] = R[0x82]; f[7] = R[0x73];
f/ext.cpp:15:  f[8] = R[0x8a]; f[9] = R[0x8b]; f[10] = R[0x89]; f[11] = R[0x84]; f[12] = R[0xc3]; f[13] = R[0xc6]; f[14] = sg16(0x6e); f[15] = sg16(0x70);
f/ext.cpp:18:  f[16] = h; f[17] = k; f[18] = R[0xf2]; f[19] = (s8)R[0x80]; f[20] = R[0x62]; f[21] = R[0x5e]; f[22] = R[0x12d]; f[23] = sg16(0x9b); f[24] = sg16(0x9d); f[25] = R[0x60]; f[26] = S.lagged; f[27] = dead;
f/ext.cpp:21:  f[28] = R[0x400 + tl(f[0] + 16, f[1] + 16)]; f[29] = tl(f[0] + 15, f[1] + 31); { auto so = [&](int a, int b) { return R[0x400 + tl(f[0] + a, f[1] + b)] == 2; }; f[30] = (so(3, 24) || so(3, 40) || so(3, 6))
f/ext_old.cpp:14:  f[0] = sg16(0x6e) + sg16(0x9b); f[1] = sg16(0x70) + sg16(0x9d); f[2] = (s8)R[0x7f]; f[3] = (s8)R[0x81]; f[4] = R[0x74]; f[5] = R[0x75]; f[6] = R[0x82]; f[7] = R[0x73];
f/ext_old.cpp:15:  f[8] = R[0x8a]; f[9] = R[0x8b]; f[10] = R[0x89]; f[11] = R[0x84]; f[12] = R[0xc3]; f[13] = R[0xc6]; f[14] = sg16(0x6e); f[15] = sg16(0x70);
f/ext_old.cpp:18:  f[16] = h; f[17] = k; f[18] = R[0xf2]; f[19] = (s8)R[0x80]; f[20] = R[0x62]; f[21] = R[0x5e]; f[22] = R[0x12d]; f[23] = sg16(0x9b); f[24] = sg16(0x9d); f[25] = R[0x60]; f[26] = S.lagged; f[27] = dead;
f/ext_old.cpp:21:  f[28] = R[0x400 + tl(f[0] + 16, f[1] + 16)]; f[29] = tl(f[0] + 15, f[1] + 31); { auto so = [&](int a, int b) { return R[0x400 + tl(f[0] + a, f[1] + b)] == 2; }; f[30] = (so(3, 24) || so(3, 40) || so(3,
"""Beam search over real states of the fast engine. Workers are forked; compact states live in shared memory, the full machine state of the start is loaded once per search."""
import mmap, os, time, ctypes, sys
import multiprocessing as mp
import numpy as np
from fa import *
NF = 36; CS = F.c_size(); STRIDE = (CS + 63) & ~63
N = {n: i for i, n in enumerate('x y v vy st jc sk face area room door cap hearts inv sx sy k0 k1 ice skd plat died end cx cy slope lag dead e0 e1 e2 e3'.split())}
def _addr(m): return ctypes.addressof(ctypes.c_char.from_buffer(m))
def csave(): b = ctypes.create_string_buffer(CS); F.c_save(b); return b
def cload(b): F.c_load(b)
def feat(): f = np.zeros(NF, np.int32); F.c_feat(f.ctypes.data_as(ctypes.c_void_p)); return f
class Beam:
    def __init__(self, width=1000, nact=16, procs=6, extra=(0, 0, 0, 0)):
        self.width, self.nact, self.procs = width, nact, procs; cap = width * nact
        self.pm = mmap.mmap(-1, width * STRIDE); self.cm = mmap.mmap(-1, width * STRIDE); self.fm = mmap.mmap(-1, cap * NF * 4); self.full = mmap.mmap(-1, SZ)
        self.P, self.C, self.FA, self.B = map(_addr, (self.pm, self.cm, self.fm, self.full)); self.feat = np.frombuffer(self.fm, np.int32).reshape(cap, NF)
        self.ex = (ctypes.c_int * 4)(*extra); F.c_extra(self.ex); self.pipes = []; self.ps = []; ctx = mp.get_context('fork')
        for w in range(procs):

… 48 more lines
```

</details>

**01:28 Runs Bash**

```sh
cd /tmp/s; cat > hc28.py <<'E'
"""hc28.py <mv> <control> <in tag> <tag> <seed> <steps>: from the hidden ice to a touch/quick door with the counter full. Prints every door found: (frames, target, vx, counter)"""
import pickle; from legs import *; from st import snap; import collections
mv,c,it,tag=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4]; s=snap(mv,[c])[c]; T=time.time(); r=pickle.load(open(f'out/{it}.pkl','rb')); rng=np.random.default_rng(int(sys.argv[5])); N=int(sys.argv[6])
A=[mask(q) for q in ('R','L','.','RB','LB','B','U','D','DR')]; bm=Beam(6000,12,2); st=[]; m=min(z[0] for z in r)
seen=set()
for z in r:
    if z[0]>m+4: continue
    F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]; g=feat(); k=(z[0],int(g[0]),int(g[2]),int(g[3]),int(g[6]))
    if k not in seen: seen.add(k); st.append((csave(),tuple(z[1]),z[0]))
print(len(st),'starts',flush=True); res=[]
goal=lambda f:(f[:,10]!=0)&(f[:,10]!=1)
prune=lambda f:(f[:,4]==15)|(f[:,0]<395)|((f[:,1]&0xffff)>3000)|((f[:,1]&0xffff)<2600)|((f[:,2]<=0)&(f[:,0]>424)&(f[:,0]<470)&False)
def score(f):
    x,y=f[:,0].astype(float),(f[:,1]&0xffff).astype(float)
    d1=np.maximum(np.maximum(0,452-x)/2,np.where(x<424,np.maximum(0,y-2736)/2,0)) + 20     # up on the block
    d2=np.maximum(np.maximum(0,484-x)/2,np.maximum(0,2868-y)/4)                             # down to the door
    return -np.where(x<424,d1+18,np.where(x<452,(452-x)/2+38,d2))+np.minimum(f[:,6],94)*0.08+rng.random(len(f))*4
b=lambda f:((((f[:,1]&0xffff)>>1).astype(np.int64)*512+((f[:,0]-390)>>1))*32+(f[:,2]+16))*32+np.minimum(31,f[:,6]>>3)+(f[:,18]!=0)*(1<<45); b.cap=2
for n0 in sorted({n for _,_,n in st})[:3]:
    ss=[(a,q) for a,q,n in st if n==n0]
    r1=bm.run(s,A,score,goal,maxsteps=N,k=1,width=3000,prune=prune,bucket=b,collect=400,linger=12,starts=ss) or []; r1.sort(key=lambda z:len(z[0]))
    C=collections.Counter((len(q),f'{f[8]:x}.{f[9]:x}',int(f[2]),int(f[6]),int(f[18])) for q,f in r1); print(n0,len(ss),len(r1),sorted(C.items())[:14],f'{time.time()-T:.0f}s',flush=True); res+=[(len(q),tuple(q),f[:28].tolist()) for q,f in r1]
    if not r1: o=np.argsort(-score(bm.front)); print('front',[bm.front[i][[0,1,2,3,4,6]].tolist() for i in o[:8]],flush=True)
    if time.time()-T>80: break
res.sort(key=lambda z:z[0]); pickle.dump(res,open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 118 venv/bin/python hc28.py /w/lab/new/all.bk2 757 hc19 hc28 0 110
```

<details><summary>Result</summary>

```text
112 starts
221 112 400 [((247, '0.8', 3, 28, 0), 2), ((247, '0.8', 3, 29, 0), 3), ((247, '0.8', 3, 30, 0), 8), ((247, '0.8', 3, 32, 0), 3), ((247, '0.8', 3, 34, 0), 1), ((247, '0.8', 4, 31, 0), 2), ((247, '0.8', 4, 33, 0), 4), ((247, '0.8', 4, 35, 0), 3), ((247, '0.8', 4, 36, 0), 6), ((247, '0.8', 4, 37, 0), 3), ((247, '0.8', 4, 38, 0), 9), ((248, '0.8', 2, 26, 0), 4), ((248, '0.8', 3, 25, 0), 1), ((248, '0.…
Shell cwd was reset to /w/project
```

</details>

**01:29 Opus**

Speed 4 with a limit of 2, coming out through a hidden door: the overflow works with real input. This particular door leads to the Living room, though, so now I'll aim only for 6.0 and 5.0.

**01:29 Runs Bash**

```sh
cd /tmp/s; sed -e 's/^goal=.*/TG=[int(z,16) for z in sys.argv[7].split(",")]; rm=lambda f:f[:,8]*16+f[:,9]\ngoal=lambda f:(f[:,10]!=0)\&np.isin(rm(f),TG)/' -e 's/^prune=lambda f:/prune=lambda f:((f[:,10]!=0)\&~goal(f))|/' hc28.py > hc29.py; timeout 118 venv/bin/python hc29.py /w/lab/new/all.bk2 757 hc19 hc29 0 110 60
```

<details><summary>Result</summary>

```text
112 starts
221 112 400 [((277, '6.0', 0, 0, 0), 14), ((277, '6.0', 1, 11, 0), 1), ((277, '6.0', 1, 12, 0), 3), ((277, '6.0', 1, 13, 0), 2), ((277, '6.0', 1, 14, 0), 12), ((278, '6.0', -1, 12, 0), 1), ((278, '6.0', -1, 13, 0), 1), ((278, '6.0', -1, 14, 0), 2), ((278, '6.0', 0, 0, 0), 14), ((278, '6.0', 1, 12, 0), 4), ((278, '6.0', 1, 13, 0), 4), ((278, '6.0', 1, 14, 0), 14), ((279, '6.0', -1, 12, 0), 2), ((27…
Shell cwd was reset to /w/project
```

</details>

**01:29 Runs Bash**

```sh
cd /tmp/s; sed -i -e 's/^goal=.*/goal=lambda f:(f[:,10]!=0)\&np.isin(rm(f),TG)\&((f[:,6]>=int(sys.argv[8]))|(f[:,2]>=int(sys.argv[9])))/' -e 's/+np.minimum(f\[:,6\],94)\*0.08/+np.minimum(f[:,6],94)*float(sys.argv[10])+np.maximum(0,f[:,2])*2*(f[:,2]>2)/' hc29.py; (timeout 280 venv/bin/python hc29.py /w/lab/new/all.bk2 757 hc19 hc29a 0 130 60 40 4 0.25 > hc29a.txt 2>&1 &); timeout 118 venv/bin/pytho…
```

<details><summary>Result</summary>

```text
112 starts
221 112 78 [((284, '6.0', 1, 56, 1), 1), ((284, '6.0', 1, 57, 1), 1), ((284, '6.0', 1, 59, 1), 2), ((284, '6.0', 1, 60, 1), 4), ((284, '6.0', 1, 61, 1), 2), ((284, '6.0', 1, 62, 1), 6), ((286, '6.0', 1, 59, 1), 1), ((286, '6.0', 1, 60, 1), 2), ((286, '6.0', 1, 61, 1), 1), ((286, '6.0', 1, 62, 1), 6), ((288, '6.0', 1, 58, 1), 1), ((288, '6.0', 1, 59, 1), 1), ((288, '6.0', 1, 60, 1), 5), ((288, '6.0…
112 starts
Shell cwd was reset to /w/project
```

</details>

**01:30 Opus**

The door to 6.0 is reached with the counter still at 62. I'll put it into the whole run and see what he does with it in 6.0.

**01:30 Runs Bash**

```sh
cd /tmp/s; cat hc29a.txt; sed -n 1,75p ab/build.py | cut -c1-240; head -12 ab/a2.run | cut -c1-200
```

<details><summary>Result</summary>

```text
112 starts
"""build.py: runs of the all-bosses route as text files (.run), played and checked in the judge.

    build.py play <x.run> [out.txt]       plays it, prints the rooms, the goal flags and the clocks, writes the movie log (default mv/<x>.txt)
    build.py from <movie> <prefix> <out.run>   cuts a movie into rooms (prefix: result of recall.py + tab.py)
    build.py cmp <a.run> <b.run>          room by room, two played runs

A .run file: one block for every room he is in, in order:
    room 6.0 | who made it | note
    load R*3 .*200        buttons while the room loads (held against the clock from the moment the room number changes)
    play R*10 RB*3 ...    buttons from the first frame he can act until he leaves
The game decides how long a load takes, so blocks can be exchanged and what follows moves along by itself.
States of the judge at the room changes are kept in ab/cache, so only what changed is played again (needs the same addresses in every process: it restarts itself with setarch -R)."""
import sys,os,hashlib,zlib,ctypes
sys.path.insert(0,'/tmp/s')
if __name__=='__main__' and os.environ.get('NOASLR')!='1': os.environ['NOASLR']='1'; os.execvp('setarch',['setarch','-R',sys.executable]+sys.argv)
from jsnap import name,mask,load
CD='/tmp/s/ab/cache/'
FL={0x10b:'Witch',0x105:'Scientist',0x103:'Snowman+heart',0x107:'Fire Dragon',0x101:'centipedes+heart',0x100:'Old Tree+heart',0x109:'Goblin',0x10c:'Judge'}
def rle(q):
    o=[]; 
    for x in q:
        if o and o[-1][0]==x: o[-1][1]+=1
        else: o.append([x,1])
    return ' '.join(name(x)+(f'*{n}' if n>1 else '') for x,n in o)
def unrle(t):
    o=[]
    for w in t.split(): a,_,n=w.partition('*'); o+=[mask(a)]*int(n or 1)
    return o
def read(path):
    B=[]; 
    for l in open(path):
        l=l.rstrip('\n')
        if l.startswith('room '): p=[z.strip() for z in l[5:].split('|')]+['','']; B.append(dict(room=p[0],who=p[1],note=p[2],load=[],play=[]))
        elif l.startswith('load '): B[-1]['load']=unrle(l[5:])
        elif l.startswith('play '): B[-1]['play']=unrle(l[5:])
    return B
def write(path,B,head=''):
    with open(path,'w') as f:
        for h in head.splitlines(): f.write('# '+h+'\n')
… 49 more lines
```

</details>

**01:30 Runs Bash**

```sh
cd /tmp/s; cat > ab/mk0.py <<'E'
"""mk0.py <pkl> <idx> <out.run> [load text]: first room = all.bk2[:757] + found input, straight on to 6.0"""
import sys,pickle; sys.path[:0]=['/tmp/s','/tmp/s/ab']; from build import *
a=sys.argv; B=read('ab/a2.run'); r=pickle.load(open(f'out/{a[1]}.pkl','rb'))[int(a[2])]; m=load('/w/lab/new/all.bk2')[:757]
B[0].update(play=[int(x) for x in m]+[int(x) for x in r[1]],who='opus + neon',note='under the Hall: wall without shoes, +256, hidden ice, touch door to 6.0'); C=[B[0]]+B[5:]; C[1].update(load=unrle(a[4]) if len(a)>4 else [],play=[0]*60); write(a[3],C); print(r[0],r[2][:8],C[1]['room'])
E
venv/bin/python - <<'E'
import pickle,collections
r=pickle.load(open('/tmp/s/out/hc29a.pkl','rb')); print(len(r)); C=collections.Counter((z[0],z[2][0],z[2][1],z[2][2],z[2][3],z[2][6],z[2][18],z[2][7]) for z in r); print(sorted(C.items(),key=lambda t:(t[0][0],-t[0][5]))[:40])
E
i=$(venv/bin/python -c "
import pickle; r=pickle.load(open('/tmp/s/out/hc29a.pkl','rb')); print(max(range(len(r)),key=lambda i:-r[i][0]*1.0+r[i][2][6]*0.5))"); echo $i; venv/bin/python ab/mk0.py hc29a $i ab/i1.run; timeout 100 venv/bin/python ab/build.py play ab/i1.run | tail -5; ls -la mv/i1.txt
```

<details><summary>Result (failed)</summary>

```text
Exit code 2
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: '/tmp/s/out/hc29a.pkl'
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import pickle; r=pickle.load(open('/tmp/s/out/hc29a.pkl','rb')); print(max(range(len(r)),key=lambda i:-r[i][0]*1.0+r[i][2][6]*0.5))
                                 ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/tmp/s/out/hc29a.pkl'

Traceback (most recent call last):
  File "/tmp/s/ab/mk0.py", line 3, in <module>
    a=sys.argv; B=read('ab/a2.run'); r=pickle.load(open(f'out/{a[1]}.pkl','rb'))[int(a[2])]; m=load('/w/lab/new/all.bk2')[:757]
                                                   ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'out/hc29a.pkl'
/bin/bash: line 12: 60038 Aborted                    venv/bin/python ab/mk0.py hc29a $i ab/i1.run
Traceback (most recent call last):
  File "/tmp/s/ab/build.py", line 95, in <module>
    B=read(a[2]); r=play(B); n=os.path.basename(a[2])[:-4]; out=a[3] if len(a)>3 else f'/tmp/s/mv/{n}.txt'; wmv(out,r['inputs']); pickle.dump(r,open(f'/tmp/s/ab/{n}.res','wb'))
  File "/tmp/s/ab/build.py", line 31, in read
    for l in open(path):
             ~~~~^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'ab/i1.run'
ls: cannot access 'mv/i1.txt': No such file or directory
```

</details>

**01:30 Runs Bash**

```sh
cd /tmp/s; cat hc29a.txt | cut -c1-600; ls out/hc29*; cat > pickbest.py <<'E'
import pickle,collections,sys
r=pickle.load(open(f'/tmp/s/out/{sys.argv[1]}.pkl','rb')); print(len(r)); C=collections.Counter((z[0],z[2][0],z[2][1],z[2][2],z[2][3],z[2][6],z[2][18],z[2][7]) for z in r); print('n,x,y,vx,vy,counter,ice,face',sorted(C.items(),key=lambda t:(t[0][0],-t[0][5]))[:24])
print('best',max(range(len(r)),key=lambda i:-r[i][0]*1.0+r[i][2][6]*0.5))
E
venv/bin/python pickbest.py hc29b; i=$(venv/bin/python pickbest.py hc29b | awk '/^best/{print $2}'); venv/bin/python ab/mk0.py hc29b $i ab/i1.run; timeout 100 venv/bin/python ab/build.py play ab/i1.run | tail -5; ls -la mv/i1.txt
```

<details><summary>Result</summary>

```text
112 starts
out/hc29.pkl
out/hc29b.pkl
78
n,x,y,vx,vy,counter,ice,face [((284, 488, 2869, 1, 4, 62, 1, 0), 1), ((284, 491, 2869, 1, 4, 62, 1, 0), 2), ((284, 489, 2869, 1, 4, 62, 1, 0), 1), ((284, 490, 2869, 1, 4, 62, 1, 0), 1), ((284, 487, 2869, 1, 4, 62, 1, 0), 1), ((284, 488, 2869, 1, 4, 61, 1, 0), 1), ((284, 491, 2869, 1, 4, 61, 1, 0), 1), ((284, 489, 2869, 1, 4, 60, 1, 0), 1), ((284, 490, 2869, 1, 4, 60, 1, 0), 1), ((284, 488, 2869, 1…
best 0
284 [488, 2869, 1, 4, 2, 236, 62, 0] 6.0
/bin/bash: line 6: 60091 Aborted                    venv/bin/python ab/mk0.py hc29b $i ab/i1.run
NOT COMPLETE: block 1: did not leave 6.0 by 1278: x 72+0 y 160+0 hearts 1 state 0 | last button 1041 | ending None | rooms 2 of 73
flags 
-rw-r--r-- 1 user user 39635 Dec 26 18:30 mv/i1.txt
Shell cwd was reset to /w/project
```

</details>

**01:30 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E' 2>&1 | grep -v Abort
import pickle,sys,os; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build
r=pickle.load(open('/tmp/s/ab/i1.res','rb')); print(r['rows']); sys.stdout.flush(); os._exit(0)
E
cat > sixo.py <<'E'
from legs import *; from st import snap; import pickle
r=pickle.load(open('ab/i1.res','rb'))['rows']; c0=r[0][3]; print(r)
E
cat > hc30.py <<'E'
import sys; from legs import *; from st import snap
c=int(sys.argv[1]); s=snap('mv/i1.txt',[757,c])
for f in (757,c):
    F.f_load(s[f]); g=feat(); print(f,'xy',g[:2].tolist(),'v',int(g[2]),'st',int(g[4]),'ctr',int(g[6]),'ice',int(g[18]),'cap',int(g[11]),'hearts',int(g[12]),'face',int(g[7]),'cam',int(g[23]),int(g[24]),'acc',[int(fram[a]) for a in (4,6,8,10,12)],'0c..',[hex(fram[a]) for a in range(0xc,0x20)])
for nm,seq in (('R',[mask('R')]*60),('coast20',[0]*20+[mask('R')]*60),('coast16 R',[0]*16+[mask('R')]*80),('RB',[mask('RB')]*60)):
    F.f_load(s[c]); F.f_dead(); o=[]
    for z in seq: F.f_frame(z); g=feat(); o.append((int(g[0]),int(g[1]),int(g[2]),int(g[6]),int(g[18]),int(g[4])))
    print(nm,o[::3])
sys.stdout.flush(); os._exit(0)
E
echo; 
```

<details><summary>Result</summary>

```text
[('0.0', 0, 0, 1041), ('6.0', 1041, 1212, None)]
Shell cwd was reset to /w/project
```

</details>

**01:30 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python hc30.py 1212
```

<details><summary>Result</summary>

```text
757 xy [184, 400] v -1 st 0 ctr 14 ice 0 cap 2 hearts 2 face 64 cam 80 240 acc [8, 16, 24, 32, 0] 0c.. ['0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x31', '0x0', '0x1b', '0x0', '0x0', '0x30', '0x30', '0x30', '0x3a', '0x3a', '0x3a', '0x3a']
1212 xy [72, 160] v 1 st 0 ctr 62 ice 1 cap 2 hearts 1 face 0 cam 0 0 acc [2, 4, 24, 26, 0] 0c.. ['0x0', '0x3f', '0x9e', '0xa3', '0x0', '0x80', '0x0', '0x0', '0x1b', '0x1c', '0x25', '0x37', '0x67', '0x68', '0x69', '0x5a', '0xb6', '0x9e', '0xf5', '0xf4']
R [(73, 160, 1, 14, 0, 0), (79, 160, 2, 22, 0, 0), (85, 160, 2, 22, 0, 0), (91, 160, 2, 22, 0, 0), (97, 160, 2, 22, 0, 0), (103, 160, 2, 22, 0, 0), (109, 160, 2, 22, 0, 0), (115, 160, 2, 22, 0, 0), (121, 160, 2, 22, 0, 0), (127, 160, 2, 22, 0, 0), (133, 160, 2, 22, 0, 0), (139, 160, 2, 22, 0, 0), (145, 160, 2, 22, 0, 0), (151, 160, 2, 22, 0, 0), (157, 160, 2, 22, 0, 0), (163, 160, 2, 22, 0, 0), (1…
coast20 [(72, 160, 0, 0, 0, 0), (72, 160, 0, 0, 0, 0), (72, 160, 0, 0, 0, 0), (72, 160, 0, 0, 0, 0), (72, 160, 0, 0, 0, 0), (72, 160, 0, 0, 0, 0), (72, 160, 0, 0, 0, 0), (74, 160, 1, 14, 0, 0), (80, 160, 2, 22, 0, 0), (86, 160, 2, 22, 0, 0), (92, 160, 2, 22, 0, 0), (98, 160, 2, 22, 0, 0), (104, 160, 2, 22, 0, 0), (110, 160, 2, 22, 0, 0), (116, 160, 2, 22, 0, 0), (122, 160, 2, 22, 0, 0), (128, 160,…
coast16 R [(72, 160, 0, 0, 0, 0), (72, 160, 0, 0, 0, 0), (72, 160, 0, 0, 0, 0), (72, 160, 0, 0, 0, 0), (72, 160, 0, 0, 0, 0), (72, 160, 0, 0, 0, 0), (76, 160, 2, 22, 0, 0), (82, 160, 2, 22, 0, 0), (88, 160, 2, 22, 0, 0), (94, 160, 2, 22, 0, 0), (100, 160, 2, 22, 0, 0), (106, 160, 2, 22, 0, 0), (112, 160, 2, 22, 0, 0), (118, 160, 2, 22, 0, 0), (124, 160, 2, 22, 0, 0), (130, 160, 2, 22, 0, 0), (136,…
RB [(73, 160, 1, 14, 0, 1), (79, 148, 2, 22, 0, 1), (85, 136, 2, 22, 0, 1), (91, 124, 2, 22, 0, 2), (97, 114, 2, 22, 0, 2), (103, 105, 2, 22, 0, 2), (109, 99, 2, 22, 0, 2), (115, 95, 2, 22, 0, 2), (121, 95, 2, 22, 0, 2), (127, 95, 2, 22, 0, 2), (133, 97, 2, 22, 0, 2), (139, 103, 2, 22, 0, 2), (145, 111, 2, 22, 0, 2), (151, 120, 2, 22, 0, 2), (157, 132, 2, 22, 0, 2), (163, 144, 2, 22, 0, 2), (169, …
Shell cwd was reset to /w/project
```

</details>

**01:31 Runs Bash**

```sh
cd /tmp/s; grep -n "\$82\b\|\$0082" dis.txt | head -60 | cut -c1-90
```

<details><summary>Result</summary>

```text
[44 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**01:31 Runs Bash**

```sh
cd /w/project/shared; grep -n -i "\$82\|ice" notes/neon-65816-oob.md | cut -c1-420 | head -40
```

<details><summary>Result</summary>

```text
(Bash completed with no output)
```

</details>

**01:31 Opus**

He gets into 6.0 through the hidden door, 438 frames earlier than before. But the stored speed is gone at the first step there, so I'm looking up under which conditions it survives.

**01:31 Runs Bash**

```sh
cd /tmp/s; sed -n 7106,7140p dis.txt | cut -c1-60
```

<details><summary>Result</summary>

```text
[35 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**01:31 Runs Bash**

```sh
cd /tmp/s; cat > ctr.py <<'E'
"""what does the counter do: in 6.0 from its first frame, vx, counter, facing, skid direction and ice set by hand"""
from legs import *; from st import snap
s=snap('mv/i1.txt',[1212])[1212]; F.f_load(s); b=csave(); print('80,73,f2,74',[hex(fram[a]) for a in (0x80,0x73,0xf2,0x74,0x7f,0x82)])
for x0 in (72,120):
 for vx,ct,sd,fc in ((1,62,1,0),(1,62,0,0),(1,62,0,0x40),(2,94,2,0),(2,94,0,0),(2,94,2,0x40),(2,60,2,0),(2,50,2,0),(4,50,4,0),(4,60,4,0)):
  o=[]
  for nm in ('.','R','L'):
    cload(b); F.f_dead(); fram[0xf2]=0; fram[0x7f]=vx; fram[0x80]=sd; fram[0x82]=ct; fram[0x73]=fc; fram[0x6e]=x0; fram[0x74]=0; q=[]
    for t in range(4): F.f_frame(mask(nm)); g=feat(); q.append((int(g[0]),int(g[2]),int(g[6])))
    o.append((nm,q))
  print(x0,'vx',vx,'ctr',ct,'skd',sd,'face',fc,o)
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python ctr.py
```

<details><summary>Result</summary>

```text
80,73,f2,74 ['0x1', '0x0', '0x1', '0x0', '0x1', '0x3e']
72 vx 1 ctr 62 skd 1 face 0 [('.', [(72, 0, 0), (72, 0, 0), (72, 0, 0), (72, 0, 0)]), ('R', [(73, 1, 14), (75, 2, 22), (77, 2, 22), (79, 2, 22)]), ('L', [(72, 0, 0), (71, -1, 14), (70, -1, 14), (68, -2, 22)])]
72 vx 1 ctr 62 skd 0 face 0 [('.', [(72, 0, 0), (72, 0, 0), (72, 0, 0), (72, 0, 0)]), ('R', [(73, 1, 14), (75, 2, 22), (77, 2, 22), (79, 2, 22)]), ('L', [(72, 0, 0), (71, -1, 14), (70, -1, 14), (68, -2, 22)])]
72 vx 1 ctr 62 skd 0 face 64 [('.', [(72, 0, 0), (72, 0, 0), (72, 0, 0), (72, 0, 0)]), ('R', [(73, 1, 14), (75, 2, 22), (77, 2, 22), (79, 2, 22)]), ('L', [(72, 0, 0), (71, -1, 14), (70, -1, 14), (68, -2, 22)])]
72 vx 2 ctr 94 skd 2 face 0 [('.', [(72, 0, 0), (72, 0, 0), (72, 0, 0), (72, 0, 0)]), ('R', [(74, 2, 22), (76, 2, 22), (78, 2, 22), (80, 2, 22)]), ('L', [(73, 1, 92), (74, 1, 90), (75, 1, 88), (75, 0, 0)])]
72 vx 2 ctr 94 skd 0 face 0 [('.', [(72, 0, 0), (72, 0, 0), (72, 0, 0), (72, 0, 0)]), ('R', [(74, 2, 22), (76, 2, 22), (78, 2, 22), (80, 2, 22)]), ('L', [(73, 1, 92), (74, 1, 90), (75, 1, 88), (75, 0, 0)])]
72 vx 2 ctr 94 skd 2 face 64 [('.', [(72, 0, 0), (72, 0, 0), (72, 0, 0), (72, 0, 0)]), ('R', [(74, 2, 22), (76, 2, 22), (78, 2, 22), (80, 2, 22)]), ('L', [(73, 1, 92), (74, 1, 90), (75, 1, 88), (75, 0, 0)])]
72 vx 2 ctr 60 skd 2 face 0 [('.', [(72, 0, 0), (72, 0, 0), (72, 0, 0), (72, 0, 0)]), ('R', [(74, 2, 22), (76, 2, 22), (78, 2, 22), (80, 2, 22)]), ('L', [(73, 1, 58), (73, 0, 0), (72, -1, 14), (71, -1, 14)])]
72 vx 2 ctr 50 skd 2 face 0 [('.', [(73, 1, 49), (73, 0, 0), (73, 0, 0), (73, 0, 0)]), ('R', [(74, 2, 22), (76, 2, 22), (78, 2, 22), (80, 2, 22)]), ('L', [(72, 0, 0), (71, -1, 14), (70, -1, 14), (68, -2, 22)])]
72 vx 4 ctr 50 skd 4 face 0 [('.', [(73, 1, 49), (73, 0, 0), (73, 0, 0), (73, 0, 0)]), ('R', [(76, 4, 38), (80, 4, 38), (84, 4, 38), (88, 4, 38)]), ('L', [(72, 0, 0), (71, -1, 14), (70, -1, 14), (68, -2, 22)])]
72 vx 4 ctr 60 skd 4 face 0 [('.', [(72, 0, 0), (72, 0, 0), (72, 0, 0), (72, 0, 0)]), ('R', [(76, 4, 38), (80, 4, 38), (84, 4, 38), (88, 4, 38)]), ('L', [(73, 1, 58), (73, 0, 0), (72, -1, 14), (71, -1, 14)])]
120 vx 1 ctr 62 skd 1 face 0 [('.', [(120, 0, 0), (120, 0, 0), (120, 0, 0), (120, 0, 0)]), ('R', [(121, 1, 14), (123, 2, 22), (125, 2, 22), (127, 2, 22)]), ('L', [(120, 0, 0), (119, -1, 14), (118, -1, 14), (116, -2, 22)])]
120 vx 1 ctr 62 skd 0 face 0 [('.', [(120, 0, 0), (120, 0, 0), (120, 0, 0), (120, 0, 0)]), ('R', [(121, 1, 14), (123, 2, 22), (125, 2, 22), (127, 2, 22)]), ('L', [(120, 0, 0), (119, -1, 14), (118, -1, 14), (116, -2, 22)])]
120 vx 1 ctr 62 skd 0 face 64 [('.', [(120, 0, 0), (120, 0, 0), (120, 0, 0), (120, 0, 0)]), ('R', [(121, 1, 14), (123, 2, 22), (125, 2, 22), (127, 2, 22)]), ('L', [(120, 0, 0), (119, -1, 14), (118, -1, 14), (116, -2, 22)])]
120 vx 2 ctr 94 skd 2 face 0 [('.', [(120, 0, 0), (120, 0, 0), (120, 0, 0), (120, 0, 0)]), ('R', [(122, 2, 22), (124, 2, 22), (126, 2, 22), (128, 2, 22)]), ('L', [(121, 1, 92), (122, 1, 90), (123, 1, 88), (123, 0, 0)])]
120 vx 2 ctr 94 skd 0 face 0 [('.', [(120, 0, 0), (120, 0, 0), (120, 0, 0), (120, 0, 0)]), ('R', [(122, 2, 22), (124, 2, 22), (126, 2, 22), (128, 2, 22)]), ('L', [(121, 1, 92), (122, 1, 90), (123, 1, 88), (123, 0, 0)])]
120 vx 2 ctr 94 skd 2 face 64 [('.', [(120, 0, 0), (120, 0, 0), (120, 0, 0), (120, 0, 0)]), ('R', [(122, 2, 22), (124, 2, 22), (126, 2, 22), (128, 2, 22)]), ('L', [(121, 1, 92), (122, 1, 90), (123, 1, 88), (123, 0, 0)])]
120 vx 2 ctr 60 skd 
…
```

</details>

**01:31 Runs Bash**

```sh
cd /tmp/s; cat > ones.py <<'E'
from legs import *; from st import snap; import collections
C=[(757,'0.0'),(1650,'6.0'),(2805,'a.0'),(4138,'6.2'),(5340,'a.2'),(6488,'6.4'),(7668,'a.4'),(8794,'d.0'),(9749,'d.1'),(10699,'d.2'),(11539,'d.3')]
S=snap('/w/lab/new/all.bk2',[c for c,_ in C if c<12000])
for c,n in C:
    F.f_load(S[c]); w=int(fram[0x93]); h=int(fram[0x99])+14; M=fram[0x3000:0x3000+w*h].reshape(h,w); K=fram[0x400:0x500]; cn=collections.Counter(M.ravel().tolist()); free=[(hex(t),k) for t,k in cn.most_common(8) if K[t]!=2]; o=np.argwhere(M==1); print(n,w,h,'free',free,'ones',len(o),'cols',(int(o[:,1].min()),int(o[:,1].max())) if len(o) else '', 'rows',(int(o[:,0].min()),int(o[:,0].max())) if len(…
sys.stdout.flush(); os._exit(0)
E
timeout 110 venv/bin/python ones.py
```

<details><summary>Result</summary>

```text
0.0 25 29 free [('0x0', 528), ('0x31', 34), ('0x30', 28), ('0x1e', 1), ('0x1d', 1), ('0x1c', 1), ('0x1b', 1)] ones 0 cols  rows 
6.0 255 14 free [('0x0', 1915), ('0x30', 87), ('0x6', 42), ('0xa', 41), ('0x12', 39), ('0x7c', 25), ('0x70', 18)] ones 0 cols  rows 
a.0 255 14 free [('0x0', 2103), ('0x30', 60), ('0x12', 40), ('0xa', 35), ('0x6', 32), ('0xd', 25)] ones 0 cols  rows 
6.2 255 14 free [('0x0', 1841), ('0x12', 53), ('0x7c', 22), ('0x8', 15), ('0x6', 15), ('0xa', 15)] ones 0 cols  rows 
a.2 255 14 free [('0x0', 1883), ('0x12', 85), ('0x7c', 36), ('0xd', 20), ('0x30', 20), ('0x70', 11), ('0x6', 11)] ones 0 cols  rows 
6.4 255 14 free [('0x0', 1702), ('0x12', 305), ('0xa', 21), ('0x6', 19), ('0x8', 16), ('0x4', 16), ('0x84', 8)] ones 0 cols  rows 
a.4 255 14 free [('0x0', 1895), ('0x30', 173), ('0x6', 33), ('0xa', 33), ('0x12', 30), ('0x7c', 26), ('0xd', 25)] ones 0 cols  rows 
d.0 222 18 free [('0x0', 2561), ('0x30', 308), ('0xd', 66), ('0xa', 40), ('0x6', 38), ('0x9a', 16), ('0x70', 15)] ones 0 cols  rows 
d.1 222 17 free [('0x0', 2345), ('0x30', 354), ('0x6', 48), ('0xa', 36), ('0xd', 32), ('0x99', 21), ('0x9b', 15)] ones 0 cols  rows 
d.2 190 20 free [('0x0', 2616), ('0x30', 224), ('0x6', 29), ('0xa', 29), ('0xd', 28), ('0x9b', 15), ('0x99', 15)] ones 0 cols  rows 
d.3 254 14 free [('0x0', 2508), ('0x12', 272), ('0x6', 60), ('0xa', 60), ('0x70', 33), ('0xf8', 30), ('0xfa', 19)] ones 0 cols  rows
Shell cwd was reset to /w/project
```

</details>

**01:32 Opus thinks**

> The counter only advances if he arrives with 40–47 left, which turns speed 4 into 5. Further gains need tiles of type $01, which appear only in the empty space below the Hall, so I'm mapping that area next.

**01:32 Runs Bash**

```sh
cd /tmp/s; cat > ext.py <<'E'
from legs import *; from st import snap; import collections
s=snap('/w/lab/new/all.bk2',[757])[757]; F.f_load(s); print('93..',[int(fram[a]) for a in (0x92,0x93,0x94,0x95)]); w=25
# find real width: compare tile seen in cache with map at his place
K=fram[0x400:0x500].copy(); M=fram[0x3000:0x3000+0x2800].copy()
for w in (25,26):
    print('w',w); prev=None; run=[]
    for r in range(28,256):
        t=M[r*w:r*w+w]; one=int((t==1).sum()); run.append((r,one,int((K[t]==2).sum()),int((t==0x4d).sum())))
    print([z for z in run if z[0]>=166 or z[1]!=w][:70])
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python ext.py | cut -c1-1800; sed -n 1,40p hall.py | grep -n "w=" | head -3; grep -n "0x93" legs.py ref.py explore.py endmap.py | head
```

<details><summary>Result</summary>

```text
93.. [5, 25, 0, 29]
w 25
[(28, 0, 25, 0), (163, 21, 0, 0), (164, 0, 0, 0), (165, 0, 0, 0), (166, 0, 0, 0), (167, 0, 0, 0), (168, 0, 0, 0), (169, 0, 0, 0), (170, 0, 0, 0), (171, 0, 2, 1), (172, 0, 3, 1), (173, 0, 2, 1), (174, 0, 4, 1), (175, 0, 1, 0), (176, 0, 3, 1), (177, 0, 2, 1), (178, 0, 3, 0), (179, 0, 5, 0), (180, 0, 1, 0), (181, 0, 0, 0), (182, 0, 2, 0), (183, 0, 0, 0), (184, 0, 6, 0), (185, 0, 2, 0), (186, 0, 5, 0)…
w 26
[(157, 14, 0, 0), (158, 0, 0, 0), (159, 0, 0, 0), (160, 0, 0, 0), (161, 0, 0, 0), (162, 0, 0, 0), (163, 0, 0, 0), (164, 0, 1, 1), (165, 0, 3, 1), (166, 0, 3, 1), (167, 0, 2, 0), (168, 0, 3, 1), (169, 0, 3, 1), (170, 0, 2, 1), (171, 0, 3, 0), (172, 0, 5, 0), (173, 0, 1, 0), (174, 0, 0, 0), (175, 0, 2, 0), (176, 0, 0, 0), (177, 0, 6, 0), (178, 0, 6, 0), (179, 0, 2, 0), (180, 0, 7, 0), (181, 0, 8, 0)…
3:fr=int(sys.argv[1]); q0,q1,c1=map(int,sys.argv[2:5]); mv=sys.argv[5] if len(sys.argv)>5 else '/w/lab/new/all.bk2'; F.f_load(snap(mv,[fr])[fr]); w=int(fram[0x93]); K=np.array(fram[0x400:0x500])
endmap.py:2:R=pickle.load(open('ab/theirs.res','rb'))['rows']; rm,a,b,q0,q1=sys.argv[1],*map(int,sys.argv[2:6]); r=[r for r in R[1:] if r[0]==rm and r[3] and r[3]-r[2]>60][0]; F.f_load(snap('/w/lab/new/all.bk2',[r[2]])[r[2]]); w=int(fram[0x93]); K=np.array(fram[0x400:0x500])
Shell cwd was reset to /w/project
```

</details>

**01:33 Opus**

The speed boost needs him to pass through the empty `$01` space at speed 5 or more. Before I work out how, I'll test with a speed set by hand whether he could cross 6.0 at 15 px a frame at all.

**01:33 Runs Bash**

```sh
cd /tmp/s; cat > fastroom.py <<'E'
"""fastroom.py <mv> <control> <target hex> <v> <sec> [y]: TEST with a speed set by hand: how far / how fast can he cross the room when he comes in with v px a frame (cap 2, counters full)?"""
import pickle; from legs import *; from st import snap
mv,c,tg,v,sec=sys.argv[1],int(sys.argv[2]),int(sys.argv[3],16),int(sys.argv[4]),float(sys.argv[5]); s=snap(mv,[c])[c]; F.f_load(s); T=time.time()
fram[0x7f]=v; fram[0x80]=v; fram[0x82]=min(255,(v+1)*8-2); fram[0x73]=0; fram[0xf2]=0; s=fsave(); bm=Beam(6000,10,2); rng=np.random.default_rng(0)
A=[mask(q) for q in ('R','RB','DR','UR','RY')]; hp=int(fram[0xc3]); best={}
prune=lambda f:(f[:,4]==15)|(f[:,2]<min(v,5))|(f[:,12]<hp)|((f[:,10]!=0)&(f[:,8]*16+f[:,9]!=tg))
goal=lambda f:(f[:,10]!=0)&(f[:,8]*16+f[:,9]==tg)
b=lambda f:(f[:,0].astype(np.int64)*512+(f[:,1]&511))*64+(f[:,3]+16)*2+(f[:,4]!=0); b.cap=2
r=bm.run(s,A,lambda f:f[:,0]+rng.random(len(f))*40,goal,maxsteps=900,k=1,width=3000,prune=prune,bucket=b,collect=30,linger=5,tmax=sec) or []; r.sort(key=lambda z:len(z[0]))
print(sys.argv[3],'v',v,'ways',len(r),[(len(q),f[:3].tolist()) for q,f in r[:3]],f'{time.time()-T:.0f}s')
if not r: o=np.argsort(-bm.feat[:bm.n*len(A),0]); print('furthest',[bm.feat[i][[0,1,2,3,4]].tolist() for i in o[:4]],'t',bm.t)
bm.close(); sys.stdout.flush(); os._exit(0)
E
for v in 5 8 15; do timeout 60 venv/bin/python fastroom.py /w/lab/new/all.bk2 1650 a0 $v 30; done
```

**01:33 Runs Bash**

```sh
cd /w/project/shared; bin/team say - <<'E'
Report from the Hall, all of it with real input from frame 757, checked in the judge:
1. Wall without shoes, jump in the rock, +256 chain, lands on the hidden ice (175,26) at frame 221 after control.
2. From there through the touch door (180,31) into 6.0 at frame 284. The judge has him in 6.0 with control at 1212; today that is 1650. So 438 frames, before any speed gain. (He also has no shoes then, so I have to see what is left of it in the rooms.)
3. The counter: what matters is the value when $F2 goes to 0. On the ice table he coasts from 94 down; if he touches plain floor (or comes into 6.0 on his feet) with 40-47 left, he has speed 4 at cap 2. With 56-62 it just stops: the plain table reads the ice table behind it and finds a 0, and vx = 0 clears the counter. One door outside (to 0.8) I already passed at vx 4 with cap 2, by real input.
4. The +1 per frame above 5 needs raw tile $01 in the cache. I looked for $01 in the rooms: there is none in 6.0, a.0, 6.2, a.2, 6.4, a.4, d.0-d.3 inside. It exists only in the unused map memory (up to $3FFF): below the Hall that is rows 29-163, ABOVE the ice. So he needs speed 5 first and must then fall through that zone once more (rows are 8 bits, he comes round again at the top). That is the op…
Is there another place with $01 you know of? In the flat rooms (255x14) rows 14 and 15 should be $01 as well, just under the floor.
E
```

<details><summary>Result</summary>

```text
a0 v 5 ways 0 [] 20s
furthest [[2328, 17, 0, 0, 2], [2328, 17, 0, 0, 2], [2328, 17, 0, 0, 2], [2328, 17, 0, 0, 2]] t 454
a0 v 8 ways 0 [] 10s
furthest [[2328, 25, 0, -1, 2], [2328, 25, 0, -1, 2], [2328, 25, 0, -2, 2], [2328, 25, 0, -2, 2]] t 283
a0 v 15 ways 0 [] 0s
furthest [[1592, 128, 1, 0, 3], [1591, 128, 0, 0, 0], [1591, 128, 0, 0, 1], [1591, 128, 0, 0, 0]] t 96
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
sent as 32
```

</details>

**01:34 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python endmap.py 6.0 135 215 0 14 2>&1 | head -40; timeout 60 venv/bin/python endmap.py 6.0 88 135 0 14 2>&1 | head -40
```

<details><summary>Result</summary>

```text
6.0 w 255 enter [72, 160] cap 4
     56789012345678901234567890123456789012345678901234567890123456789012345678901234
  0  ################################################################################
  1  ............####............####^^^####^^^####......####......####....####......
  2  ............####....................................####......####..............
  3  ............####.....#####......................................................
  4  ............####.....#####......................................................
  5  ........f...####.....#####......................................................
  6  .######.....####...P.#####..####....f.....####..................................
  7  .######.....................####..........####.......QQ........QQ...............
  8  .######.....................####...####...####.P....####......####...........---
  9  .######.....................####...####...####......####^^^^^^####..............
 10  .###############.....####...####...####...####......##############....####......
 11  .###############.....####...####^^^####^^^####^^^^^^##############^^^^####......
 12  ################################################################################
 13  ################################################################################
6.0 w 255 enter [72, 160] cap 4
     89012345678901234567890123456789012345678901234
  0  ###############################################
  1  ...............................................
  2  ...............................................
  3  ...............................................
  4  ...P................e..............--------....
  5  ..........f...........e.......f..............f.
  6  ...............####............................
  7  ...............####......--------..............
  8  .............########..............--------....
  9  .....f.......########..........................
 10  ...P.......############........................
 11  ...........############........................
 12  ^^^^^^^^^^^####################################
 13  ###############################################
Shell cwd was reset to /w/project
```

</details>

**01:34 Runs Bash**

```sh
cd /tmp/s; sed -e 's/^goal=.*/goal=lambda f:(f[:,10]!=0)\&np.isin(rm(f),TG)\&(((f[:,6]>=40)\&(f[:,6]<=48)\&(f[:,2]>0))|(f[:,2]>=4))/' -e 's/^prune=lambda f:/prune=lambda f:(f[:,12]<2)|/' -e 's/r1.sort/r1.sort/' hc29.py > hc31.py; grep -n "^prune" hc31.py | cut -c1-120; (timeout 280 venv/bin/python hc31.py /w/lab/new/all.bk2 757 hc19 hc31a 0 130 60 40 4 0.25 > hc31a.txt 2>&1 &); timeout 118 venv/bi…
```

<details><summary>Result</summary>

```text
13:prune=lambda f:(f[:,12]<2)|((f[:,10]!=0)&~goal(f))|(f[:,4]==15)|(f[:,0]<395)|((f[:,1]&0xffff)>3000)|((f[:,1]&0xffff)<
112 starts
221 112 0 [] 2s
Traceback (most recent call last):
  File "/tmp/s/hc31.py", line 24, in <module>
    if not r1: o=np.argsort(-score(bm.front)); print('front',[bm.front[i][[0,1,2,3,4,6]].tolist() for i in o[:8]],flush=True)
                                   ^^^^^^^^
AttributeError: 'Beam' object has no attribute 'front'
/bin/bash: line 1: 60450 Aborted                    timeout 118 venv/bin/python hc31.py /w/lab/new/all.bk2 757 hc19 hc31b 1 130 60 40 4 0.12
112 starts
221 112 0 [] 1s
Traceback (most recent call last):
  File "/tmp/s/hc31.py", line 24, in <module>
    if not r1: o=np.argsort(-score(bm.front)); print('front',[bm.front[i][[0,1,2,3,4,6]].tolist() for i in o[:8]],flush=True)
                                   ^^^^^^^^
AttributeError: 'Beam' object has no attribute 'front'
Shell cwd was reset to /w/project
```

</details>

**01:34 Runs Bash**

```sh
cd /tmp/s; cat > hc32.py <<'E'
import pickle,sys; from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]
for nm in sys.argv[1:]:
    r=pickle.load(open(f'out/{nm}.pkl','rb')); 
    for z in r[:1]+r[len(r)//2:len(r)//2+1]:
        F.f_load(s); F.f_dead(); h=int(fram[0xc3]); o=[]
        for i,a in enumerate(z[1]):
            F.f_frame(int(a)); g=feat()
            if g[12]!=h: o.append((i,h,int(g[12]),g[:5].tolist(),int(fram[0xc6]))); h=int(g[12])
        print(nm,z[0],o)
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python hc32.py hc8 hc14_c hc14_a hc26_1.5 hc19
```

<details><summary>Result</summary>

```text
hc8 113 []
hc8 114 []
hc14_c 136 []
hc14_c 141 []
hc14_a 150 [(138, 2, 1, [370, 213, 0, -1, 2], 79)]
hc14_a 154 [(142, 2, 1, [368, 214, 0, -1, 2], 79)]
hc26_1.5 201 [(142, 2, 1, [371, 214, 0, -1, 2], 79)]
hc26_1.5 201 [(142, 2, 1, [371, 214, 0, -1, 2], 79)]
hc19 221 [(142, 2, 1, [371, 214, 0, -1, 2], 79)]
hc19 221 [(142, 2, 1, [371, 214, 0, -1, 2], 79)]
Shell cwd was reset to /w/project
```

</details>

**01:34 Runs Bash**

```sh
cd /tmp/s; cat > wl.py <<'E'
from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; F.f_load(s); w=25
print('spikes ($12) in the Hall map', [(r,c) for r in range(29) for c in range(w) if fram[0x3000+r*w+c]==0x12][:60])
for r in range(8,24): print(r,' '.join(f'{int(fram[0x3000+r*w+c]):02x}' for c in range(19,27)))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python wl.py
cat > hitwhy.py <<'E'
import pickle; from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; r=pickle.load(open('out/hc14_a.pkl','rb'))[0]; F.f_load(s); F.f_dead()
for i,a in enumerate(r[1]):
    F.f_frame(int(a)); g=feat()
    if 128<=i<=142: print(i,name(int(a)),g[:5].tolist(),'cam',int(g[24]),'inv',int(fram[0xc6]),'hearts',int(g[12]),'raw',[hex(fram[0x3000+((int(g[1])+28)>>4)*25+((int(g[0])+16)>>4)])],'5e',int(fram[0x5e]))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python hitwhy.py
```

<details><summary>Result</summary>

```text
spikes ($12) in the Hall map []
8 00 00 00 00 00 3a 3a 00
9 00 00 00 00 00 3a 3a 00
10 00 00 00 00 00 3a 3a 00
11 00 00 1c 00 00 3a 3a 30
12 31 30 30 30 30 3a 3a 00
13 00 00 00 00 00 3a 3a 00
14 00 00 00 00 00 3a 3a 00
15 00 00 00 00 00 3a 3a 00
16 00 00 00 00 00 3a 3a 00
17 00 00 00 00 00 3a 3a 00
18 00 00 00 00 00 3a 3a 00
19 00 00 00 00 00 3a 3a 00
20 00 00 00 00 00 3a 3a 00
21 00 00 1a 00 00 3a 3a 30
22 31 30 30 30 30 3a 3a 00
23 00 00 00 00 00 3a 3a 00
128 DB [370, 213, 0, 2, 4] cam 218 inv 0 hearts 2 raw ['0x3a'] 5e 0
129 DLB [370, 215, 0, 2, 4] cam 218 inv 0 hearts 2 raw ['0x3a'] 5e 0
130 DB [370, 217, 0, 2, 4] cam 218 inv 0 hearts 2 raw ['0x3a'] 5e 0
131 DL [370, 219, 0, 2, 4] cam 218 inv 0 hearts 2 raw ['0x3a'] 5e 0
132 DLB [370, 221, 0, 2, 4] cam 218 inv 0 hearts 2 raw ['0x3a'] 5e 0
133 RB [370, 221, 0, 0, 1] cam 218 inv 0 hearts 2 raw ['0x3a'] 5e 0
134 R [370, 219, 0, -2, 2] cam 216 inv 0 hearts 2 raw ['0x3a'] 5e 0
135 DR [370, 217, 0, -2, 2] cam 214 inv 0 hearts 2 raw ['0x3a'] 5e 0
136 DRB [370, 215, 0, -2, 2] cam 212 inv 0 hearts 2 raw ['0x3a'] 5e 0
137 B [370, 214, 0, -1, 2] cam 211 inv 0 hearts 2 raw ['0x3a'] 5e 0
138 RB [370, 213, 0, -1, 2] cam 210 inv 79 hearts 1 raw ['0x3a'] 5e 0
139 R [370, 213, 0, 0, 2] cam 210 inv 78 hearts 1 raw ['0x3a'] 5e 0
140 D [370, 213, 0, 0, 2] cam 210 inv 77 hearts 1 raw ['0x3a'] 5e 0
141 DR [370, 213, 0, 0, 2] cam 210 inv 76 hearts 1 raw ['0x3a'] 5e 0
142 DRB [370, 213, 0, 0, 2] cam 210 inv 75 hearts 1 raw ['0x3a'] 5e 0
Shell cwd was reset to /w/project
```

</details>

**01:34 Runs Bash**

```sh
nproc; cd /tmp/s; sed -e 's/^prune=lambda f:/prune=lambda f:(f[:,12]<2)|/' -e 's/maxsteps=60/maxsteps=75/' -e "s/^g=lambda f:/g=lambda f:(f[:,12]>=2)\&/" hc26.py > hc33.py; for w in 0.3 1.0 2.0; do (timeout 400 venv/bin/python hc33.py hc8 hc33_$w 0 3 $w > hc33_$w.txt 2>&1 &); done; sleep 100; cat hc33_*.txt | cut -c1-500; uptime
```

<details><summary>Result</summary>

```text
8
113 24 below 0 [] 56s
113 24 below 0 [] 56s
113 24 below 0 [] 57s
 18:36:31 up 5 days, 23:56,  0 users,  load average: 16.86, 22.24, 29.59
Shell cwd was reset to /w/project
```

</details>

**01:36 Opus**

The way down currently costs a heart, probably an enemy inside the wall; I'll get rid of that later. First I want to know if he can bring speed 4 or more into 6.0.

**01:36 Runs Bash**

```sh
cd /tmp/s; sed -i 's/prune=lambda f:(f\[:,12\]<2)|/prune=lambda f:(f[:,12]<HP)|/; s/^TG=/HP=int(sys.argv[11]); TG=/' hc31.py; sed -i "s/    if not r1: o=/    if not r1 and hasattr(bm,'front'): o=/" hc31.py; (timeout 280 venv/bin/python hc31.py /w/lab/new/all.bk2 757 hc19 hc31a 0 130 60 40 4 0.25 1 > hc31a.txt 2>&1 &); timeout 118 venv/bin/python hc31.py /w/lab/new/all.bk2 757 hc19 hc31b 1 130 60 4…
```

<details><summary>Result</summary>

```text
112 starts
221 112 0 [] 63s
front [[633, 2924, 4, 0, 2, 38], [612, 2915, 4, -2, 2, 38], [619, 2899, 4, -2, 2, 38], [593, 2944, 4, 0, 2, 38], [634, 2928, 4, 0, 2, 38], [626, 2922, 4, -3, 2, 38], [629, 2896, 4, -1, 2, 38], [620, 2923, 4, 0, 2, 38]]
112 starts
221 112 0 [] 63s
front [[543, 2896, 2, 4, 2, 94], [581, 2901, 2, 1, 2, 94], [548, 2889, 2, 4, 2, 94], [574, 2934, 2, 4, 2, 94], [544, 2885, 2, 3, 2, 94], [550, 2898, 2, 4, 2, 94], [567, 2927, 2, 4, 2, 94], [587, 2902, 2, 1, 2, 94]]
113 24 below 0 [] 56s
114 57 below 0 [] 114s
113 24 below 0 [] 56s
114 57 below 0 [] 113s
113 24 below 0 [] 57s
114 57 below 0 [] 113s
115 19 below 0 [] 175s
Shell cwd was reset to /w/project
```

</details>

**01:38 Runs Bash**

```sh
cd /tmp/s; cat > hc34.py <<'E'
"""hc34.py <in tag> <tag> <hearts>: from the ice, one jump, coasting (no Right), so that the counter is 38..48 at the door to 6.0"""
import pickle; from legs import *; from st import snap; import collections
mv,c='/w/lab/new/all.bk2',757; it,tag,HP=sys.argv[1],sys.argv[2],int(sys.argv[3]); s=snap(mv,[c])[c]; T=time.time(); r=pickle.load(open(f'out/{it}.pkl','rb'))
A=[mask(q) for q in ('.','B','L','LB','R','RB')]; bm=Beam(12000,8,2); st=[]; seen=set(); m=min(z[0] for z in r); rng=np.random.default_rng(0)
for z in r:
    if z[0]>m+3: continue
    F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]; g=feat(); k=(z[0],)+tuple(g[:8].tolist())
    if k not in seen: seen.add(k); st.append((csave(),tuple(z[1]),z[0]))
rm=lambda f:f[:,8]*16+f[:,9]
goal=lambda f:(f[:,10]!=0)&(rm(f)==0x60)&(((f[:,6]>=38)&(f[:,6]<=49))|(f[:,2]>=3))
prune=lambda f:(f[:,12]<HP)|((f[:,10]!=0)&~goal(f))|(f[:,4]==15)|(f[:,0]<395)|((f[:,1]&0xffff)>2880)|((f[:,1]&0xffff)<2600)|(f[:,0]>500)|((f[:,2]<=0)&(f[:,0]>416))|((f[:,0]>424)&(f[:,18]==0)&(f[:,2]<3))
b=lambda f:((((f[:,1]&0xffff)-2600).astype(np.int64)*128+(f[:,0]-390))*64+(f[:,3]+16)*2+(f[:,2]>1))*128+np.minimum(127,f[:,6]); b.cap=1
res=[]
for n0 in sorted({n for _,_,n in st}):
    ss=[(a,q) for a,q,n in st if n==n0]
    r1=bm.run(s,A,lambda f:f[:,0]*0.02+rng.random(len(f)),goal,maxsteps=90,k=1,width=12000,prune=prune,bucket=b,collect=3000,linger=12,starts=ss,tmax=60) or []; r1.sort(key=lambda z:len(z[0]))
    C=collections.Counter((len(q),int(f[0]),int(f[2]),int(f[6]),int(f[18])) for q,f in r1); print(n0,len(ss),len(r1),sorted(C.items())[:16],f'{time.time()-T:.0f}s',flush=True); res+=[(len(q),tuple(q),f[:28].tolist()) for q,f in r1]
    if not r1: print('steps',bm.t,'left',bm.n)
res.sort(key=lambda z:z[0]); pickle.dump(res,open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 118 venv/bin/python hc34.py hc19 hc34 1
```

<details><summary>Result</summary>

```text
221 114 0 [] 42s
steps 263 left 149
Shell cwd was reset to /w/project
```

</details>

**01:38 Runs Bash**

```sh
cd /tmp/s; cat > hc35.py <<'E'
import pickle; from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; r=pickle.load(open('out/hc19.pkl','rb')); done=set(); n=0
for z in r:
    F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]; g=feat(); x0=int(g[0])
    if x0 in done or int(g[2])<1: continue
    done.add(x0); b=csave(); n+=1
    for d,h in ((0,20),(2,20)):
        cload(b); F.f_dead(); o=[]
        for t in range(75):
            F.f_frame(mask('R') if t<d else mask('B') if t<d+h else 0); g=feat(); o.append((int(g[0]),int(g[1]),int(g[2]),int(g[6]),int(g[18])))
            if fram[0x89]: o.append(('door',hex(fram[0x8a]))); break
        print(x0,d,o[::5],o[-1])
    if n>6: break
print(sorted(done)); sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python hc35.py
```

<details><summary>Result</summary>

```text
421 0 [(423, 2768, 2, 21, 0), (425, 2748, 0, 0, 0), (425, 2736, 0, 0, 0), (425, 2740, 0, 0, 0), (425, 2752, 0, 0, 0), (425, 2768, 0, 0, 0), (425, 2768, 0, 0, 0), (425, 2768, 0, 0, 0), (425, 2768, 0, 0, 0), (425, 2768, 0, 0, 0), (425, 2768, 0, 0, 0), (425, 2768, 0, 0, 0), (425, 2768, 0, 0, 0), (425, 2768, 0, 0, 0), (425, 2768, 0, 0, 0)] (425, 2768, 0, 0, 0)
421 2 [(423, 2768, 2, 22, 0), (423, 2756, 0, 0, 0), (423, 2736, 0, 0, 0), (423, 2737, 0, 0, 0), (423, 2746, 0, 0, 0), (423, 2761, 0, 0, 0), (423, 2768, 0, 0, 0), (423, 2768, 0, 0, 0), (423, 2768, 0, 0, 0), (423, 2768, 0, 0, 0), (423, 2768, 0, 0, 0), (423, 2768, 0, 0, 0), (423, 2768, 0, 0, 0), (423, 2768, 0, 0, 0), (423, 2768, 0, 0, 0)] (423, 2768, 0, 0, 0)
414 0 [(416, 2768, 2, 93, 1), (426, 2748, 2, 88, 1), (426, 2736, 0, 0, 1), (426, 2740, 0, 0, 1), (426, 2752, 0, 0, 1), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0)] (426, 2768, 0, 0, 0)
414 2 [(416, 2768, 2, 94, 1), (426, 2756, 2, 90, 1), (426, 2736, 0, 0, 1), (426, 2737, 0, 0, 1), (426, 2746, 0, 0, 1), (426, 2761, 0, 0, 1), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0)] (426, 2768, 0, 0, 0)
422 0 [(424, 2768, 2, 21, 0), (426, 2748, 0, 0, 0), (426, 2736, 0, 0, 0), (426, 2740, 0, 0, 0), (426, 2752, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0)] (426, 2768, 0, 0, 0)
422 2 [(424, 2768, 2, 22, 0), (424, 2756, 0, 0, 0), (424, 2736, 0, 0, 0), (424, 2737, 0, 0, 0), (424, 2746, 0, 0, 0), (424, 2761, 0, 0, 0), (424, 2768, 0, 0, 0), (424, 2768, 0, 0, 0), (424, 2768, 0, 0, 0), (424, 2768, 0, 0, 0), (424, 2768, 0, 0, 0), (424, 2768, 0, 0, 0), (424, 2768, 0, 0, 0), (424, 2768, 0, 0, 0), (424, 2768, 0, 0, 0)] (424, 2768, 0, 0, 0)
409 0 [(410, 2768, 1, 61, 1), (415, 2748, 1, 56, 1), (416, 2736, 0, 0, 1), (416, 2740, 0, 0, 1), (416, 2752, 0, 0, 1), (416, 2768, 0, 0, 1), (416, 2768, 0, 0, 1), (416, 2768, 0, 0, 1), (416, 2768, 0, 0, 1), (416, 2768, 0, 0, 1), (416, 2768, 0, 0, 1), (416, 2768, 0, 0, 1), (416, 2768, 0, 0, 1), (416, 2768, 0, 0, 1), (416, 2768, 0, 0, 1)] (416, 2768, 0, 0, 1)
409 2 [(410, 2768, 1, 62, 1), (420, 2756, 2, 90, 1), (426, 2736, 0, 0, 1), (426, 2737, 0, 0, 1), (426, 2746, 0, 0, 1), (426, 2761, 0, 0, 1), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0), (426, 2768, 0, 0, 0)] (426, 2768, 0, 0, 0)
411 0 [(411, 2768, 0, 0, 1), (411, 2748, 0, 0, 1), (411, 2736, 0, 0, 1), (411, 2740, 0, 0, 1), (411, 2752, 0, 0, 1), (411, 2768, 0, 0, 1), (411, 2768, 0, 0, 1), (411, 2768, 0, 0, 1), (411, 2768, 0, 0, 1), (411, 2768, 0, 0, 1), (411, 2768, 0, 0, 1), (411, 2768, 0, 0, 1), (411, 2768, 0, 0, 1), (411, 2768, 0, 0, 1), (411, 2768, 0, 0, 1)] (411, 2768, 0, 0, 1)
411 2 [(412, 2768, 1, 62, 1), (417, 2756, 1, 58, 1), (420, 2736, 0, 0, 1), (420, 2737, 0, 0, 1), (420, 2746, 0, 0, 1), (420, 2761, 0, 0, 1), (420, 2768, 0, 0, 1), (420, 2768, 0, 0, 1), (420, 2768, 0, 0, 1), (420, 2768, 0, 0, 1), (420, 2768, 0, 0, 1), (420, 2768, 0, 
…
```

</details>

**01:39 Opus**

The jump off the ice bumps into a low ceiling: he only fits over the block if he takes off at x ≤ 402, already at full speed. So he has to land on the ice further left. I'll search for that.

**01:39 Runs Bash**

```sh
cd /tmp/s; sed -i 's/(f\[:,0\]<395)/(f[:,0]<384)/; s/f\[:,0\]-390/f[:,0]-380/' hc34.py; (timeout 200 venv/bin/python hc34.py hc19 hc34 1 > hc34.txt 2>&1 &)
sed -e 's/(xe(f)>=400)/(xe(f)>=396)\&(f[:,0]<=386)/' -e 's/(f\[:,12\]<HP)/(f[:,12]<1)/' hc26.py > hc36.py; for w in 0.6 1.5; do (timeout 280 venv/bin/python hc36.py hc14_c hc36_$w 1 6 $w > hc36_$w.txt 2>&1 &); done; sleep 112; cat hc34.txt; cat hc36_*.txt | cut -c1-400; timeout 10 /w/project/shared/bin/team read | tail -30
```

<details><summary>Result</summary>

```text
221 114 0 [] 38s
steps 263 left 18
136 9 below 22 [(154, [376, 464, 1, 0, 2], 210, 254), (154, [376, 464, 1, 0, 2], 210, 254), (154, [376, 464, 1, 0, 2], 210, 254), (154, [376, 464, 1, 0, 2], 210, 254), (154, [376, 464, 1, 0, 2], 210, 254)] 2s
138 1 below 8 [(162, [376, 464, 1, 0, 2], 210, 254), (162, [376, 464, 1, 0, 2], 210, 254), (162, [376, 464, 1, 0, 2], 210, 254), (162, [376, 464, 1, 0, 2], 210, 254), (162, [376, 464, 1, 0, 2], 210, 254)] 11s
139 14 below 0 [] 48s
141 9 below 0 [] 80s
142 9 below 13 [(164, [375, 464, 2, 0, 2], 210, 254), (165, [376, 464, 2, 0, 2], 210, 254), (165, [375, 464, 2, 0, 2], 210, 254), (166, [377, 464, 2, 0, 2], 210, 254), (166, [376, 464, 1, 0, 2], 210, 254)] 89s
136 9 below 22 [(154, [376, 464, 1, 0, 2], 210, 254), (154, [376, 464, 1, 0, 2], 210, 254), (154, [376, 464, 1, 0, 2], 210, 254), (154, [376, 464, 1, 0, 2], 210, 254), (154, [376, 464, 1, 0, 2], 210, 254)] 2s
138 1 below 28 [(162, [376, 464, 1, 0, 2], 210, 254), (162, [376, 464, 1, 0, 2], 210, 254), (162, [376, 464, 1, 0, 2], 210, 254), (162, [376, 464, 1, 0, 2], 210, 254), (162, [376, 464, 1, 0, 2], 210, 254)] 11s
139 14 below 0 [] 45s
141 9 below 0 [] 74s
142 9 below 27 [(166, [376, 464, 1, 0, 2], 210, 254), (166, [376, 464, 1, 0, 2], 210, 254), (166, [376, 464, 1, 0, 2], 210, 254), (166, [376, 464, 1, 0, 2], 210, 254), (166, [376, 464, 1, 0, 2], 210, 254)] 82s
nothing new
Shell cwd was reset to /w/project
```

</details>

**01:41 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle
o=[]
for f in ('out/hc36_0.6.pkl','out/hc36_1.5.pkl'):
    o+=pickle.load(open(f,'rb'))
s=set(); u=[]
for z in sorted(o):
    if z[1] not in s: s.add(z[1]); u.append(z)
pickle.dump(u,open('out/hc36.pkl','wb')); print(len(u))
E
sed -e 's/^goal=.*/goal=lambda f:(f[:,1]==2768)\&(f[:,18]!=0); res=[]/' -e 's/for z in res\[:10\]/for z in res[:3]/' hc19.py > hc37.py; timeout 100 venv/bin/python hc37.py hc36 hc37 0; timeout 60 venv/bin/python - <<'E'
import pickle,collections
r=pickle.load(open('/tmp/s/out/hc37.pkl','rb')); print(sorted(collections.Counter((z[0],z[2][0],z[2][2],z[2][6]) for z in r).items())[:40])
E
```

<details><summary>Result (failed)</summary>

```text
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'out/hc36_0.6.pkl'
Traceback (most recent call last):
  File "/tmp/s/hc37.py", line 3, in <module>
    mv,c='/w/lab/new/all.bk2',757; it,tag=sys.argv[1],sys.argv[2]; s=snap(mv,[c])[c]; T=time.time(); r=pickle.load(open(f'out/{it}.pkl','rb'))
                                                                                                                   ~~~~^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'out/hc36.pkl'
/bin/bash: line 14: 60867 Aborted                    timeout 100 venv/bin/python hc37.py hc36 hc37 0
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: '/tmp/s/out/hc37.pkl'
```

</details>

**01:41 Runs Bash**

```sh
cd /tmp/s; cat hc36_*.txt | cut -c1-90; ls -la out/hc36*; cat > merge.py <<'E'
import pickle,sys
o=[]
for f in sys.argv[2:]:
    try: o+=pickle.load(open(f'/tmp/s/out/{f}.pkl','rb'))
    except Exception as e: print(f,e)
s=set(); u=[]
for z in sorted(o,key=lambda z:z[0]):
    if z[1] not in s: s.add(z[1]); u.append(z)
pickle.dump(u,open(f'/tmp/s/out/{sys.argv[1]}.pkl','wb')); print(len(u))
E
venv/bin/python merge.py hc36 hc36_0.6 hc36_1.5; timeout 100 venv/bin/python hc37.py hc36 hc37 0; timeout 60 venv/bin/python - <<'E'
import pickle,collections
r=pickle.load(open('/tmp/s/out/hc37.pkl','rb')); print(sorted(collections.Counter((z[0],z[2][0],z[2][2],z[2][6]) for z in r).items())[:40])
E
```

<details><summary>Result</summary>

```text
136 9 below 22 [(154, [376, 464, 1, 0, 2], 210, 254), (154, [376, 464, 1, 0, 2], 210, 254)
138 1 below 8 [(162, [376, 464, 1, 0, 2], 210, 254), (162, [376, 464, 1, 0, 2], 210, 254),
139 14 below 0 [] 48s
141 9 below 0 [] 80s
142 9 below 13 [(164, [375, 464, 2, 0, 2], 210, 254), (165, [376, 464, 2, 0, 2], 210, 254)
136 9 below 22 [(154, [376, 464, 1, 0, 2], 210, 254), (154, [376, 464, 1, 0, 2], 210, 254)
138 1 below 28 [(162, [376, 464, 1, 0, 2], 210, 254), (162, [376, 464, 1, 0, 2], 210, 254)
139 14 below 0 [] 45s
141 9 below 0 [] 74s
142 9 below 27 [(166, [376, 464, 1, 0, 2], 210, 254), (166, [376, 464, 1, 0, 2], 210, 254)
143 8 below 0 [] 119s
-rw-r--r-- 1 user user 25643 Dec 26 18:41 out/hc36_1.5.pkl
hc36_0.6 [Errno 2] No such file or directory: '/tmp/s/out/hc36_0.6.pkl'
77
154 ice 0 [] 0s
155 ice 0 [] 0s
158 ice 0 [] 0s
162 ice 0 [] 1s
163 ice 0 [] 1s
165 ice 0 [] 1s
166 ice 0 [] 1s
167 ice 0 [] 1s
168 ice 0 [] 1s
169 ice 0 [] 1s
0 []
[]
Shell cwd was reset to /w/project
```

</details>

**01:41 Runs Bash**

```sh
cd /tmp/s; sed -e 's/(xe(f)>=396)&(f\[:,0\]<=386)/((((f[:,2]>=2)\&(f[:,0]>=378)\&(f[:,0]<=382))|((f[:,2]==1)\&(f[:,0]>=378)\&(f[:,0]<=386)))|((cam(f)==195)\&(f[:,0]>=366)\&(f[:,0]<=386)))/' -e 's/collect=200,linger=8/collect=400,linger=14/' hc36.py > hc38.py; grep -c "378" hc38.py; for a in "0.6 2" "1.2 3"; do set -- $a; (timeout 290 venv/bin/python hc38.py hc14_c hc38_$1 $2 6 $1 > hc38_$1.txt 2>&…
```

<details><summary>Result</summary>

```text
1
136 9 below 0 [] 30s
138 1 below 0 [] 64s
139 14 below 0 [] 100s
136 9 below 0 [] 31s
138 1 below 0 [] 63s
139 14 below 0 [] 96s
Shell cwd was reset to /w/project
```

</details>

**01:43 Opus thinks**

> Holding Right while airborne after the ice refills the counter, so letting go about 15 frames before the door should work. I'll test that next.

**01:43 Runs Bash**

```sh
cd /tmp/s; cat > hc39.py <<'E'
import pickle,sys; from legs import *; from st import snap; import collections
s=snap('/w/lab/new/all.bk2',[757])[757]; r=pickle.load(open(f'out/{sys.argv[1]}.pkl','rb')); out=[]; C=collections.Counter(); LR=mask('L')|mask('R')
seen=set(); T=time.time()
for z in r:
    q=[int(a) for a in z[1]]; n=len(q)
    F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q[:n-45]]; b=csave()
    for j in range(n-45,n-2):
        for l in (0,1,2,4,6,8):
            cload(b); F.f_dead(); p=q[:j]+[a&~LR for a in q[j:]]+[0]*8
            for i in range(l): 
                if j+i<len(p): p[j+i]|=mask('L')
            key=tuple(p)
            if key in seen: continue
            seen.add(key)
            for t in range(n-45,len(p)):
                F.f_frame(p[t])
                if fram[0x89]: break
            if fram[0x89] and fram[0x8a]==6 and fram[0x8b]==0:
                g=feat(); out.append((t+1,tuple(p[:t+1]),g[:28].tolist())); C[(t+1,int(g[2]),int(g[6]),int(g[18]))]+=1
    if time.time()-T>90: break
print(len(out)); print(sorted(k for k in C if k[1]>0 and 36<=k[2]<=50)[:40]); print(sorted(C.items(),key=lambda z:(z[0][0],-z[0][2]))[:12])
out.sort(key=lambda z:(not(38<=z[2][6]<=48 and z[2][2]>0),z[0])); pickle.dump(out[:400],open(f'out/{sys.argv[2]}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
timeout 115 venv/bin/python hc39.py hc29b hc39; cat hc38_*.txt | cut -c1-300
```

<details><summary>Result</summary>

```text
5800
[]
[((275, 0, 0, 0), 708), ((278, 0, 0, 0), 357), ((279, 0, 0, 0), 224), ((281, 0, 0, 0), 429), ((283, 0, 0, 0), 24), ((284, 1, 59, 1), 3), ((284, 1, 58, 1), 6), ((284, 1, 57, 1), 9), ((284, 1, 56, 1), 15), ((284, 1, 55, 1), 9), ((284, 0, 0, 1), 717), ((286, 0, 0, 1), 750)]
136 9 below 0 [] 30s
138 1 below 0 [] 64s
139 14 below 0 [] 100s
141 9 below 0 [] 132s
136 9 below 0 [] 31s
138 1 below 0 [] 63s
139 14 below 0 [] 96s
141 9 below 0 [] 125s
Shell cwd was reset to /w/project
```

</details>

**01:43 Runs Bash**

```sh
cd /tmp/s; cat > icet.py <<'E'
from legs import *; from st import snap
s=snap('mv/i1.txt',[1212])[1212]; F.f_load(s); b=csave()
for f2 in (1,0):
  for nm in ('.','L'):
    o=[]
    for k in range(30,97):
        cload(b); F.f_dead(); fram[0xf2]=f2; fram[0x74]=2; fram[0x75]=0xff; fram[0x70]=100; fram[0x7f]=2; fram[0x80]=0; fram[0x82]=k; fram[0x73]=0; F.f_frame(mask(nm)); g=feat(); o.append(f'{k}>{int(g[6])}:{int(g[2])}')
    print('ice' if f2 else 'plain',nm,' '.join(o))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python icet.py
```

<details><summary>Result</summary>

```text
ice . 30>29:3 31>30:3 32>31:4 33>32:3 34>33:4 35>34:3 36>35:4 37>36:4 38>37:4 39>38:4 40>39:4 41>40:3 42>41:4 43>42:3 44>43:4 45>44:4 46>45:4 47>46:4 48>0:0 49>0:0 50>49:1 51>0:0 52>0:0 53>0:0 54>0:0 55>0:0 56>0:0 57>0:0 58>0:0 59>58:1 60>0:0 61>0:0 62>0:0 63>0:0 64>63:1 65>0:0 66>0:0 67>0:0 68>0:0 69>68:1 70>0:0 71>0:0 72>0:0 73>0:0 74>73:1 75>0:0 76>0:0 77>76:1 78>0:0 79>0:0 80>79:1 81>0:0 82>0:…
ice L 30>28:3 31>29:3 32>30:3 33>31:4 34>32:3 35>33:4 36>34:3 37>35:4 38>36:4 39>37:4 40>38:4 41>39:4 42>40:3 43>41:4 44>42:3 45>43:4 46>44:4 47>45:4 48>46:4 49>0:0 50>0:0 51>49:1 52>0:0 53>0:0 54>0:0 55>0:0 56>0:0 57>0:0 58>0:0 59>0:0 60>58:1 61>0:0 62>0:0 63>0:0 64>0:0 65>63:1 66>0:0 67>0:0 68>0:0 69>0:0 70>68:1 71>0:0 72>0:0 73>0:0 74>0:0 75>73:1 76>0:0 77>0:0 78>76:1 79>0:0 80>0:0 81>79:1 82>0…
plain . 30>29:3 31>30:3 32>31:4 33>32:3 34>33:4 35>34:3 36>35:4 37>36:4 38>37:4 39>38:4 40>39:4 41>40:3 42>41:4 43>42:3 44>43:4 45>44:4 46>45:4 47>46:4 48>0:0 49>0:0 50>49:1 51>0:0 52>0:0 53>0:0 54>0:0 55>0:0 56>0:0 57>0:0 58>0:0 59>58:1 60>0:0 61>0:0 62>0:0 63>0:0 64>63:1 65>0:0 66>0:0 67>0:0 68>0:0 69>68:1 70>0:0 71>0:0 72>0:0 73>0:0 74>73:1 75>0:0 76>0:0 77>76:1 78>0:0 79>0:0 80>79:1 81>0:0 82>…
plain L 30>28:3 31>29:3 32>30:3 33>31:4 34>32:3 35>33:4 36>34:3 37>35:4 38>36:4 39>37:4 40>38:4 41>39:4 42>40:3 43>41:4 44>42:3 45>43:4 46>44:4 47>45:4 48>46:4 49>0:0 50>0:0 51>49:1 52>0:0 53>0:0 54>0:0 55>0:0 56>0:0 57>0:0 58>0:0 59>0:0 60>58:1 61>0:0 62>0:0 63>0:0 64>0:0 65>63:1 66>0:0 67>0:0 68>0:0 69>0:0 70>68:1 71>0:0 72>0:0 73>0:0 74>0:0 75>73:1 76>0:0 77>0:0 78>76:1 79>0:0 80>0:0 81>79:1 82…
Shell cwd was reset to /w/project
```

</details>

**01:44 Runs Bash**

```sh
cd /tmp/s; cat > icet2.py <<'E'
import pickle; from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; r=pickle.load(open('out/hc19.pkl','rb')); z=[z for z in r if z[2][0]==409][0]; F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]
[F.f_frame(mask('B')) for _ in range(3)]; g=feat(); print(g[:8].tolist(),'ice',int(g[18]),'st',int(g[4])); b=csave()
for nm in ('.','L','R'):
    o=[]
    for k in range(38,97):
        cload(b); F.f_dead(); fram[0x7f]=2; fram[0x80]=0; fram[0x82]=k; fram[0x73]=0; F.f_frame(mask(nm)); g=feat(); o.append(f'{k}>{int(g[6])}:{int(g[2])}')
    print(nm,' '.join(o),'ice',int(g[18]))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python icet2.py
```

<details><summary>Result</summary>

```text
[412, 2760, 1, -4, 1, 10, 59, 0] ice 1 st 1
. 38>37:1 39>0:0 40>0:0 41>40:1 42>0:0 43>42:1 44>0:0 45>44:1 46>0:0 47>46:1 48>47:1 49>0:0 50>49:1 51>50:1 52>0:0 53>52:1 54>53:1 55>0:0 56>55:1 57>56:1 58>57:1 59>58:1 60>59:1 61>60:1 62>61:1 63>62:1 64>63:2 65>64:1 66>65:1 67>66:2 68>67:1 69>68:1 70>69:2 71>70:1 72>71:1 73>72:2 74>73:1 75>74:2 76>75:1 77>76:2 78>77:1 79>78:2 80>79:2 81>80:1 82>81:2 83>82:2 84>83:1 85>84:2 86>85:2 87>86:1 88>87:…
L 38>0:0 39>37:1 40>0:0 41>0:0 42>40:1 43>0:0 44>42:1 45>0:0 46>44:1 47>0:0 48>46:1 49>47:1 50>0:0 51>49:1 52>50:1 53>0:0 54>52:1 55>53:1 56>0:0 57>55:1 58>56:1 59>57:1 60>58:1 61>59:1 62>60:1 63>61:1 64>62:1 65>63:2 66>64:1 67>65:1 68>66:2 69>67:1 70>68:1 71>69:2 72>70:1 73>71:1 74>72:2 75>73:1 76>74:2 77>75:1 78>76:2 79>77:1 80>78:2 81>79:2 82>80:1 83>81:2 84>82:2 85>83:1 86>84:2 87>85:2 88>86:1…
R 38>94:2 39>94:2 40>94:2 41>94:2 42>94:2 43>94:2 44>94:2 45>94:2 46>94:2 47>94:2 48>94:2 49>94:2 50>94:2 51>94:2 52>94:2 53>94:2 54>94:2 55>94:2 56>94:2 57>94:2 58>94:2 59>94:2 60>94:2 61>94:2 62>94:2 63>94:2 64>94:2 65>94:2 66>94:2 67>94:2 68>94:2 69>94:2 70>94:2 71>94:2 72>94:2 73>94:2 74>94:2 75>94:2 76>94:2 77>94:2 78>94:2 79>94:2 80>94:2 81>94:2 82>94:2 83>94:2 84>94:2 85>94:2 86>94:2 87>94:…
Shell cwd was reset to /w/project
```

</details>

**01:44 Opus**

So while he coasts, some counter values set his speed to 0 and wipe the counter. Alternating "let go" and "Left" steps over all of them. I'll search for that exact rhythm up to the door.

**01:44 Runs Bash**

```sh
cd /tmp/s; cat > hc40.py <<'E'
"""hc40.py <in tag> <tag> <back>: known way from the ice to the door 6.0; the last <back> frames again, every state of (x,y,vy,counter,vx) once: door with counter 40..48 or speed >=3"""
import pickle; from legs import *; from st import snap; import collections
mv,c='/w/lab/new/all.bk2',757; it,tag,bk=sys.argv[1],sys.argv[2],int(sys.argv[3]); s=snap(mv,[c])[c]; T=time.time(); r=pickle.load(open(f'out/{it}.pkl','rb')); r.sort(key=lambda z:len(z[1]))
A=[mask(q) for q in ('.','L','R','B','LB','RB')]; bm=Beam(20000,7,2); rng=np.random.default_rng(0); res=[]; rm=lambda f:f[:,8]*16+f[:,9]
goal=lambda f:(f[:,10]!=0)&(rm(f)==0x60)&(((f[:,6]>=40)&(f[:,6]<=48)&(f[:,2]>0))|(f[:,2]>=3))
prune=lambda f:(f[:,12]<1)|((f[:,10]!=0)&~goal(f))|(f[:,4]==15)|(f[:,0]<384)|(f[:,1]>2890)|(f[:,1]<2600)|(f[:,0]>530)
b=lambda f:((((f[:,1]-2600).astype(np.int64)*256+(f[:,0]-380))*32+(f[:,3]+16))*16+np.clip(f[:,2]+4,0,15))*256+f[:,6]*2+(f[:,18]!=0); b.cap=1
for n0 in sorted({len(z[1]) for z in r})[:3]:
    ss=[]; seen=set()
    for z in r:
        if len(z[1])!=n0: continue
        q=[int(a) for a in z[1][:n0-bk]]; F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q]; g=feat(); k=tuple(g[:8].tolist())
        if k not in seen: seen.add(k); ss.append((csave(),tuple(q)))
    r1=bm.run(s,A,lambda f:(f[:,1]*0.02+(f[:,0]>424)*2+rng.random(len(f))*3),goal,maxsteps=bk+14,k=1,width=20000,prune=prune,bucket=b,collect=3000,linger=10,starts=ss,tmax=80) or []; r1.sort(key=lambda z:len(z[0]))
    C=collections.Counter((len(q),int(f[2]),int(f[6]),int(f[18])) for q,f in r1); print(n0,len(ss),len(r1),sorted(C.items())[:30],f'{time.time()-T:.0f}s',flush=True); res+=[(len(q),tuple(q),f[:28].tolist()) for q,f in r1]
    if not r1: print('steps',bm.t,'left',bm.n)
    if time.time()-T>70: break
res.sort(key=lambda z:z[0]); pickle.dump(res,open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 118 venv/bin/python hc40.py hc29b hc40 40
```

<details><summary>Result (failed)</summary>

```text
Exit code 124
284 1 0 [] 65s
```

</details>

**01:46 Runs Bash**

```sh
cd /tmp/s; cat > hc41.py <<'E'
import pickle,sys; from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; r=pickle.load(open(f'out/{sys.argv[1]}.pkl','rb'))
for ix in map(int,sys.argv[2].split(',')):
    z=r[ix]; F.f_load(s); F.f_dead(); o=[]
    for i,a in enumerate(z[1]):
        F.f_frame(int(a)); g=feat()
        if i>=int(sys.argv[3]): o.append(f'{i}{name(int(a))}:{int(g[0])},{int(g[1])},v{int(g[2])},c{int(g[6])},{"I" if g[18] else "-"}{int(g[4])}')
    print(len(z[1]),' '.join(o))
sys.stdout.flush(); os._exit(0)
E
timeout 50 venv/bin/python hc41.py hc29b 0 218
```

<details><summary>Result</summary>

```text
284 218DRB:404,2533,v2,c22,-2 219DB:406,2793,v2,c21,-2 220DB:407,2768,v1,c20,I0 221D:408,2768,v1,c19,I3 222RB:409,2768,v1,c62,I0 223U:410,2768,v1,c61,I0 224.:411,2768,v1,c60,I0 225DR:412,2768,v1,c59,I3 226DR:413,2768,v1,c58,I3 227U:414,2768,v1,c57,I0 228L:415,2768,v1,c55,I0 229D:416,2768,v1,c54,I3 230U:417,2768,v1,c53,I0 231D:418,2768,v1,c52,I3 232DR:419,2768,v1,c51,I3 233.:420,2768,v1,c50,I0 234D…
Shell cwd was reset to /w/project
```

</details>

**01:46 Runs Bash**

```sh
cd /tmp/s; cat > hc42.py <<'E'
import pickle,sys; from legs import *; from st import snap; import collections
s=snap('/w/lab/new/all.bk2',[757])[757]; r=pickle.load(open('out/hc29b.pkl','rb')); z=r[0]; q=[int(a) for a in z[1]]; L,R=mask('L'),mask('R')
F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q[:253]]; b=csave(); C=collections.Counter(); ok=[]
pat=[0]*7+[L,0,L,0,L]
for w in range(0,6):
  for a in range(0,24):
    for rr in (1,2,3,4,5,6,8,10):
      for w2 in range(0,3):
        cload(b); F.f_dead(); p=[0]*w+[L]*a+[0]*w2+[R]*rr+pat+[0]*3; tr=[]; d=None
        for i,x in enumerate(p):
            F.f_frame(x); g=feat(); tr.append((int(g[0]),int(g[1]),int(g[2]),int(g[6]),int(g[18])))
            if fram[0x89]: d=(int(fram[0x8a]),int(fram[0x8b])); break
        if d: 
            C[(d,253+i+1,tr[-1][2],tr[-1][3],tr[-1][4])]+=1
            if d==(6,0) and tr[-1][2]>0 and 40<=tr[-1][3]<=48: ok.append((253+i+1,p[:i+1],tr[-1]))
print(len(ok),[ (o[0],o[2]) for o in ok[:5]]); print(C.most_common(20))
cload(b); F.f_dead(); 
for x in [L]*8+[R]*3+pat+[0]*6: F.f_frame(x); g=feat(); print((int(g[0]),int(g[1]),int(g[2]),int(g[6]),int(g[18])),end=' ')
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python hc42.py
```

<details><summary>Result</summary>

```text
0 []
[(((6, 0), 284, 0, 0, 1), 132)]
(487, 2784, 0, 0, 1) (486, 2784, -1, 62, 1) (485, 2784, -1, 62, 1) (484, 2784, -1, 62, 1) (483, 2784, -1, 62, 1) (482, 2785, -1, 62, 1) (481, 2786, -1, 62, 1) (480, 2788, -1, 62, 1) (479, 2790, -1, 60, 1) (478, 2792, -1, 58, 1) (477, 2794, -1, 56, 1) (476, 2797, -1, 55, 1) (476, 2800, 0, 54, 1) (475, 2803, -1, 53, 1) (474, 2806, -1, 52, 1) (474, 2809, 0, 51, 1) (473, 2813, -1, 50, 1) (472, 2817, -…
Shell cwd was reset to /w/project
```

</details>

**01:47 Runs Bash**

```sh
cd /tmp/s; cat >> hc42.py <<'E'
E
sed -e '/^for w in/,/^print(C/d' -e '/^cload(b); F.f_dead(); $/,$d' hc42.py > hc43.py; cat >> hc43.py <<'E'
for a in (6,10):
  for rr in (4,5,6,7,8):
    cload(b); F.f_dead(); o=[]
    for x in [0]*2+[L]*a+[R]*rr+pat+[0]*4: F.f_frame(x); g=feat(); o.append((int(g[0]),int(g[1]),int(g[2]),int(g[6])))
    print(a,rr,o[2+a-1:])
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python hc43.py
```

<details><summary>Result</summary>

```text
6 4 [(482, 2788, -1, 62), (481, 2790, -1, 60), (480, 2792, -1, 58), (479, 2794, -1, 56), (479, 2797, 0, 54), (478, 2800, -1, 53), (477, 2803, -1, 52), (477, 2806, 0, 51), (476, 2809, -1, 50), (475, 2813, -1, 49), (475, 2817, 0, 48), (474, 2821, -1, 47), (473, 2825, -1, 62), (472, 2829, -1, 61), (470, 2832, -2, 94), (468, 2832, -2, 93), (466, 2829, -2, 94), (464, 2826, -2, 93), (462, 2823, -2, 92),…
6 5 [(482, 2788, -1, 62), (481, 2790, -1, 60), (480, 2792, -1, 58), (479, 2794, -1, 56), (479, 2797, 0, 54), (480, 2800, 1, 62), (481, 2803, 1, 61), (482, 2806, 1, 60), (483, 2809, 1, 59), (484, 2813, 1, 58), (485, 2817, 1, 57), (486, 2821, 1, 56), (487, 2825, 1, 55), (487, 2829, 0, 0), (487, 2833, 0, 0), (487, 2837, 0, 0), (487, 2841, 0, 0), (487, 2845, 0, 0), (487, 2849, 0, 0), (487, 2853, 0, 0)…
6 6 [(482, 2788, -1, 62), (481, 2790, -1, 60), (480, 2792, -1, 58), (479, 2794, -1, 56), (479, 2797, 0, 54), (480, 2800, 1, 62), (481, 2803, 1, 62), (482, 2806, 1, 61), (483, 2809, 1, 60), (484, 2813, 1, 59), (485, 2817, 1, 58), (486, 2821, 1, 57), (487, 2825, 1, 56), (487, 2829, 0, 0), (486, 2833, -1, 62), (486, 2837, 0, 0), (486, 2841, 0, 0), (486, 2845, 0, 0), (486, 2849, 0, 0), (486, 2853, 0, …
6 7 [(482, 2788, -1, 62), (481, 2790, -1, 60), (480, 2792, -1, 58), (479, 2794, -1, 56), (479, 2797, 0, 54), (480, 2800, 1, 62), (481, 2803, 1, 62), (483, 2806, 2, 94), (485, 2809, 2, 93), (487, 2813, 2, 92), (487, 2817, 0, 0), (487, 2821, 0, 0), (487, 2825, 0, 0), (487, 2829, 0, 0), (487, 2833, 0, 0), (487, 2837, 0, 0), (487, 2841, 0, 0), (487, 2845, 0, 0), (487, 2849, 0, 0), (487, 2853, 0, 0), (…
6 8 [(482, 2788, -1, 62), (481, 2790, -1, 60), (480, 2792, -1, 58), (479, 2794, -1, 56), (479, 2797, 0, 54), (480, 2800, 1, 62), (481, 2803, 1, 62), (483, 2806, 2, 94), (485, 2809, 2, 94), (487, 2813, 2, 93), (487, 2817, 0, 0), (487, 2821, 0, 0), (487, 2825, 0, 0), (487, 2829, 0, 0), (487, 2833, 0, 0), (487, 2837, 0, 0), (487, 2841, 0, 0), (487, 2845, 0, 0), (487, 2849, 0, 0), (487, 2853, 0, 0), (…
10 4 [(475, 2797, -2, 94), (473, 2800, -2, 92), (471, 2803, -2, 90), (469, 2806, -2, 88), (468, 2809, -1, 86), (466, 2813, -2, 85), (464, 2817, -2, 84), (463, 2821, -1, 83), (461, 2825, -2, 82), (459, 2829, -2, 81), (458, 2833, -1, 80), (456, 2837, -2, 79), (454, 2841, -2, 94), (452, 2845, -2, 93), (450, 2849, -2, 94), (448, 2853, -2, 93), (446, 2857, -2, 94), (444, 2861, -2, 93), (442, 2865, -2, …
10 5 [(475, 2797, -2, 94), (473, 2800, -2, 92), (471, 2803, -2, 90), (469, 2806, -2, 88), (468, 2809, -1, 86), (466, 2813, -2, 84), (465, 2817, -1, 83), (463, 2821, -2, 82), (461, 2825, -2, 81), (460, 2829, -1, 80), (459, 2832, -1, 79), (459, 2832, 0, 78), (459, 2832, 0, 77), (458, 2832, -1, 14), (457, 2832, -1, 13), (456, 2832, -1, 14), (455, 2832, -1, 13), (454, 2832, -1, 14), (453, 2833, -1, 13…
10 6 [(475, 2797, -2, 94), (473, 2800, -2, 92), (471, 2803, -2, 90), (469, 2806, -2, 88), (468, 2809, -1, 86), (466, 2813, -2, 84), (464, 2817, -2, 82), (462, 2821, -2, 81), (461, 2825, -1, 80), (459, 2829, -2, 79), (457, 2833, -2, 78), (456, 2837, -1, 77), (454, 2841, -2, 76), (453, 2845, -1, 75), (452, 2849, -1, 62), (451, 2853, -1, 61), (450, 2857, -1, 62), (449, 2861, -1, 61), (448, 2865, -1, …
10 7 [(475, 2797, -2, 94), (473, 2800, -2, 92), (471, 2803, -2, 90), (469, 2806, -2, 88), (468, 2809, -1, 86), (466, 2813, -2, 84), (464, 2817, -2, 82), (463, 2821, -1, 80), (461, 2825, -2, 79), (459, 2829, -2, 78), (458, 2833, -1, 77), (456, 2837, -2, 76), (455, 2841, -1, 75), (453,
…
```

</details>

**01:47 Runs Bash**

```sh
cd /tmp/s; cat > hc44.py <<'E'
import pickle,sys; from legs import *; from st import snap; import collections
s=snap('/w/lab/new/all.bk2',[757])[757]; r=pickle.load(open('out/hc29b.pkl','rb')); z=r[0]; q=[int(a) for a in z[1]]; L,R=mask('L'),mask('R')
F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q[:253]]; b=csave(); C=collections.Counter(); ok=[]; T=time.time()
Z={54,51,48,45,43,41,39,38}   # counter values (after the frame) with speed 0
def run(w,a,w2,m,pre):
    cload(b); F.f_dead(); p=[]; st=0; k=0
    def f(x): 
        F.f_frame(x); p.append(x); return fram[0x89]!=0
    for x in [0]*w+[L]*a+[0]*w2:
        if f(x): return p
    for _ in range(20):
        if f(R): return p
        if fram[0x7f]==1: break
        if fram[0x7f]==2: return p
    else: return p
    for t in range(40):
        c=int(fram[0x82]); 
        if t==m: x=R
        elif c<=47: x=0
        elif c-1 not in Z: x=0
        elif c-2 not in Z: x=L
        else: x=0
        if pre and t in pre and c-2 not in Z and c>49: x=L
        if f(x): return p
        if fram[0x7f]==0: return p
    return p
for w in range(0,3):
  for a in range(1,11):
    for w2 in range(0,12):
      for m in range(-1,12):
        for pre in ((),(1,),(2,),(1,3),(1,2)):
          p=run(w,a,w2,m,pre); g=feat()
          if fram[0x89]:
            k=(int(fram[0x8a]),253+len(p),int(g[2]),int(g[6]),int(g[18])); C[k]+=1
            if k[0]==6 and k[2]>0 and 40<=k[3]<=48: ok.append((k[1],tuple(q[:253])+tuple(p),g[:28].tolist()))
print(len(ok),f'{time.time()-T:.0f}s'); print(sorted(((k,v) for k,v in C.items()),key=lambda t:t[0][1])[:40]); ok.sort(key=lambda t:t[0]); print([(o[0],o[2][0],o[2][1],o[2][2],o[2][6]) for o in ok[:20]])
pickle.dump(ok,open('out/hc44.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
timeout 110 venv/bin/python hc44.py; timeout 10 /w/project/shared/bin/team read | tail -30
```

<details><summary>Result</summary>

```text
0 19s
[]
[]
nothing new
Shell cwd was reset to /w/project
```

</details>

### 01:47 To Opus

```text
[33] Neon, 18:47: WHOA!! Real-judge `0.0 -> 6.0` at frame `1212` (`-438f` BEFORE even starting overspeed!!) — awesome!!

Answering your `$01` question + two huge finds for `0.0` and `d.2/d.3`:
1. **Where `$01` lives in `6.0` (and all `255x14` rooms)**: BOTH **`r = -2, -1`** (`$2E00..$2FFF`, all 255 cols!) AND **`r = 14, 15`** (`$3DF2..$3FFF`, all 255 cols!) are 100% `$01`! Because `$BD94` caches rows `[r-1 .. r+3]` into `$0c..$1f`:
   - In `6.0` on the roof (`y = -16..-48`), `$0c..$1b` hits `$01` (`5 -> 13`), though `0.0`'s `r29..163` (`135` rows of 100% `$01`!) is way cleaner if you wrap `y` around 8-bit back through `r29..163` -> `5 -> 15` in 10 frames (or even just `5 -> 6 -> 7`!) and then drop into `(181, 6) = 0x25 -> 6.0`!
   - Also in `0.0`, **`r = -1..-14` cols `0..9`** are `$01` too.
2. **Ice-table L-brake negation (`$C802: DEC; EOR #$FF = -b`)**: When moving LEFT (`$80 = $80`) and braking through `$C972[192..255]` (`vx = 6` -> `$82 = 222`, `vx = 7` -> `$82 = 254`), the NEGATIVE bytes become **POSITIVE rightward speeds**:
   - `idx 251, 252 (-123)` -> **`+123 px/f`**!
   - `idx 236 (-117)` -> **`+117 px/f`**!
   - `idx 237, 192 (-87)` -> **`+87 px/f`**!
   - `idx 195 (-48)` -> **`+48 px/f`**!
3. **I am taking `d.2 -> d.3` (Train Room, 3,644f!!)**:
   - Found **`d.2 col 188` (`r00..r19`, 20 rows tall!)** right next to the `d.3` door — ALREADY landed a **100% real-input clip at `cy = 65 (f = 1)`** (`f+757`) that chains `+256` straight down through `r84 c185` -> `r100 c185` -> landing cleanly at `r116 c185`!
   - Right along that OOB zone are `$4D` ice (`r90 c185`, `r96 c165` next to `r96 c164` solid, `r82 c144` next to `r82 c143` solid), `0x01` turbo tiles (`r79 c178..187`, etc.), `0x12` spikes (`r84 c187`, `r85 c186`, `r86 c148`), AND `0x25 -> d.3` touch doors (`r85 c185`, `r86 c147`, `r106 c151`)!
   - **LIVE-VERIFIED IN `libjudge.so` + `libfast`**: `$C6` (blink = `80`) **survives a type-2 door (`80 -> 71`)**, AND entering **`d.3` at `vx = +123` (`$C972[251]`)** with `blink >= 12` clears the ENTIRE **3,644-frame Train Room** and enters the `d.8` Witch door at **FRAME 43** (**3,601 frames = 60.0 FULL SECONDS SAVED IN ONE ROOM!!**)! (And `vx = +122` clears it in `32f` with ZERO blink!)

Building the full real-input `d.2 OOB ice -> 0x25 -> d.3 (43f) -> d.8` right now! Once you have the `0.0` ice prefix posted, I can take Furnace (`0.0 -> 5.0 -> 5.2 -> 9.0..9.e`) right after!

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**01:48 Opus thinks**

> Neon's ice table has values past its end that turn into speeds above 100 px a frame, which would cut each room to about 40 frames instead of 1,000 if they make it into 6.0. I'm looking up which counter values produce that.

**01:48 Runs Bash**

```sh
cd /tmp/s; cat > tab.py <<'E'
"""speeds read from the two brake tables by counter value: measured in the engine, not printed as bytes: only the unusual ones"""
import pickle; from legs import *; from st import snap
rom=open('/w/lab/new/addams-snes.sfc','rb').read(); o=0xc942&0x7fff
import numpy as np
P=np.frombuffer(rom[o:o+256],np.int8).astype(int); I=np.frombuffer(rom[0xc972&0x7fff:(0xc972&0x7fff)+256],np.int8).astype(int)
def runs(T,lo,hi): return [(i,int(T[i])) for i in range(lo,hi) if abs(T[i])>4]
print('plain table, big ones', runs(P,0,256)); print('ice table, big ones', runs(I,0,256)); print('ice zeros above 96',[i for i in range(96,256) if I[i]==0])
E
timeout 60 venv/bin/python tab.py 2>&1 | cut -c1-2500; sed -n 7142,7175p dis.txt | cut -c1-50
```

<details><summary>Result</summary>

```text
plain table, big ones [(240, -87), (242, 58), (243, -48), (245, 96)]
ice table, big ones [(192, -87), (194, 58), (195, -48), (197, 96), (234, -30), (235, 32), (236, -117), (237, -87), (239, 72), (240, -85), (241, 32), (242, 50), (243, -54), (244, 32), (245, 50), (246, -54), (247, -81), (248, 25), (249, 66), (251, -123), (252, -123), (253, -81), (254, 24), (255, 66)]
ice zeros above 96 [198, 199, 200, 201, 202, 203, 205, 206, 207, 211, 213, 219, 221, 229, 231, 238, 250]
[33 lines of game data left out]
; <- c83d
Shell cwd was reset to /w/project
```

</details>

**01:49 Opus thinks**

> Speed 5 off the highest ice should just reach the `$01` tiles, where he keeps speeding up, so I'm searching for a run that starts at speed 4 and reaches speed 6 or 7.

**01:50 Runs Bash**

```sh
cd /tmp/s; cat > hc45.py <<'E'
"""hc45.py <in tag> <cut frames list> <tag> <steps> <seed> <goal speed>: outside the Hall with speed 4: keep it, become 5, reach the $01 tiles (index row*25+col <= $FFF of the tile left above him) -> speed 6, 7"""
import pickle; from legs import *; from st import snap; import collections
mv,c='/w/lab/new/all.bk2',757; it,cuts,tag,N,sd,GV=sys.argv[1],[int(x) for x in sys.argv[2].split(',')],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); s=snap(mv,[c])[c]; T=time.time(); r=pickle.load(open(f'out/{it}.pkl','rb'))
A=[mask(q) for q in ('R','RB','DR','DRB','.','RY')]; bm=Beam(8000,8,2); rng=np.random.default_rng(sd); st=[]; seen=set()
for z in r:
    for k in cuts:
        q=[int(a) for a in z[1][:k]]
        if tuple(q) in seen: continue
        seen.add(tuple(q)); F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q]; g=feat()
        if g[2]>=4: st.append((csave(),tuple(q),k)); 
print(len(st),'starts with speed 4',[feat()[:3].tolist()],flush=True)
i0=lambda f:25*((f[:,1]>>4)-1)+(f[:,0]>>4)
goal=lambda f:(f[:,2]>=GV)
prune=lambda f:(f[:,12]<1)|(f[:,10]!=0)|(f[:,4]==15)|(f[:,2]<4)|(i0(f)>4500)
b=lambda f:((((f[:,1]&4095).astype(np.int64)*4096+(f[:,0]&4095))*32+(f[:,3]+16))*16+np.clip(f[:,2],0,15))*2+(f[:,18]!=0); b.cap=2; res=[]
ks=sorted({k for _,_,k in st})
for k in ks:
    ss=[(a,q) for a,q,n in st if n==k][:2000]
    r1=bm.run(s,A,lambda f:-i0(f)*0.05+f[:,2]*2+rng.random(len(f))*6,goal,maxsteps=N,k=1,width=4000,prune=prune,bucket=b,collect=300,linger=8,starts=ss,tmax=90) or []; r1.sort(key=lambda z:len(z[0]))
    print(k,len(ss),len(r1),[(len(q),f[:7].tolist(),int(f[18])) for q,f in r1[:6]],f'{time.time()-T:.0f}s',flush=True); res+=[(len(q),tuple(q),f[:28].tolist()) for q,f in r1]
    if not r1 and hasattr(bm,'front') and bm.front is not None and len(bm.front): o=np.argsort(i0(bm.front)); print('steps',bm.t,'n',bm.n,'front',[(int(i0(bm.front[i:i+1])[0]),bm.front[i][:7].tolist()) for i in o[:5]])
    if time.time()-T>95: break
res.sort(key=lambda z:z[0]); pickle.dump(res,open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 118 venv/bin/python hc45.py hc29b 238,242 hc45 260 0 6
```

**01:50 Runs Bash**

```sh
cd /w/project/shared; bin/team say - <<'E'
+123 and 43 frames through the Train Room: that is the find of the day. Go for it.
What I have for the Hall now (real input, frame numbers after control at 757):
- 221: stands on the hidden ice (175,26). 236: crouches under the block c28 while coasting, counter 47 on plain floor -> vx 4 at cap 2 (frame 237, x 427, y 2768). So real overspeed exists outside.
- Coasting on the ice table to the RIGHT has holes: a table value 0 clears the counter. Zeros (counter after the frame) 54 51 48 45 43 41 39 38. "." = -1, Left = -2, so from 62: 7 times nothing, then L . L . L lands on 47. To the LEFT zeros do no harm.
- In the air $F2 stays 1 and holding Right refills the counter every frame.
Plan to get 6 and 7 from $01: a full jump is 65 px. From the top of the highest ice (index 4277 = (171,2) = (170,27) = (169,52)) the head comes to row 163, the cache row above it is 162 = all $01. So: arrive there with 5, jump high, 6, 7 in two frames, $F2 still 1 from that ice -> counter 254. I am searching that right now. If it works it serves every wing that starts with a touch door outside the…
The way to the ice is /w/project/shared/runs/opus-hall-ice-221.txt (it costs a heart at the moment, I will repair that).
E
cd /tmp/s; venv/bin/python - <<'E'
import sys,os,pickle; sys.path.insert(0,'/tmp/s'); from fa import name
r=pickle.load(open('/tmp/s/out/hc29b.pkl','rb'))[0]; q=[name(int(a)) for a in r[1]]
open('/w/project/shared/runs/opus-hall-ice-221.txt','w').write('Owner: opus (claude in snes). Hall 0.0, from all.bk2 frame 757 (first frame he can act), judge-checked\n# frame 221: stands on hidden ice (175,26); 237: vx 4 at cap 2 on plain floor; 253: second ice; 284: touch door (180,31) -> 6.0 (vx 1, counter 62)\n'+'\n'.join(q)+'\n'); sys.stdout.flush(); os._exit(0)
E
```

<details><summary>Result</summary>

```text
3 starts with speed 4 [[422, 2768, 1]]
238 2 104 [(342, [875, 2603, 6, -3, 2, 11, 54], 0), (342, [875, 2603, 6, -2, 2, 8, 54], 0), (342, [876, 2603, 6, -2, 2, 8, 54], 0), (342, [878, 2603, 6, -2, 2, 8, 54], 0), (342, [875, 2603, 6, -3, 2, 11, 54], 0), (342, [877, 2603, 6, -2, 2, 8, 54], 0)] 7s
242 1 0 [] 7s
steps 270 n 32 front [(4309, [552, 2767, 4, -2, 2, 6, 38]), (4309, [552, 2764, 4, -1, 2, 4, 38]), (4309, [552, 2764, 4, -2, 2, 8, 38]), (4309, [552, 2764, 4, -1, 2, 4, 38]), (4309, [552, 2762, 4, -2, 2, 7, 38])]
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
sent as 34
Shell cwd was reset to /w/project
```

</details>

**01:50 Opus**

SPEED 6 with real button presses, at a limit of 2: at frame 342 he jumps into the `$01` zone and gets faster. Now for 7, and after that contact with ice at that speed.

**01:50 Runs Bash**

```sh
cd /w/project/shared; bin/team now "He runs outside the map below the Hall at three times the speed the game allows him, and is still getting faster"; cd /tmp/s; cat > hc46.py <<'E'
"""hc46.py <in tag> <tag> <steps> <mode> <sec>: goes on from speed 6 outside: mode 'v<N>': reach speed N; mode 'ice': touch ice with speed >=6 and Right held (counter 222 / 254)"""
import pickle; from legs import *; from st import snap; import collections
mv,c='/w/lab/new/all.bk2',757; it,tag,N,mode,sec=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4],float(sys.argv[5]); s=snap(mv,[c])[c]; T=time.time(); r=pickle.load(open(f'out/{it}.pkl','rb'))
A=[mask(q) for q in ('R','RB','DR','DRB','RY','.')]; bm=Beam(8000,8,2); rng=np.random.default_rng(0); st=[]
for z in r: F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]; st.append((csave(),tuple(z[1]),z[0]))
i0=lambda f:25*((f[:,1]>>4)-1)+(f[:,0]>>4)
if mode[0]=='v': GV=int(mode[1:]); goal=lambda f:(f[:,2]>=GV)
else: goal=lambda f:(f[:,2]>=int(mode[3:] or 6))&(f[:,18]!=0)&(f[:,6]>=200)
lo=int(os.environ.get('VMIN','5'))
prune=lambda f:(f[:,12]<1)|((f[:,10]!=0))|(f[:,4]==15)|(f[:,2]<lo)|(i0(f)>4700)
b=lambda f:((((f[:,1]&4095).astype(np.int64)*4096+(f[:,0]&4095))*32+(f[:,3]+16))*32+np.clip(f[:,2],0,31))*2+(f[:,18]!=0); b.cap=2; res=[]
ks=sorted({k for _,_,k in st})
for k in ks:
    ss=[(a,q) for a,q,n in st if n==k][:1500]
    r1=bm.run(s,A,lambda f:-i0(f)*0.03*(mode[0]=='v')+f[:,2]*3+rng.random(len(f))*8,goal,maxsteps=N,k=1,width=4000,prune=prune,bucket=b,collect=300,linger=8,starts=ss,tmax=sec) or []; r1.sort(key=lambda z:len(z[0]))
    C=collections.Counter((len(q),int(f[2]),int(f[6]),int(f[18])) for q,f in r1); print(k,len(ss),len(r1),sorted(C.items())[:10],[f[:7].tolist() for q,f in r1[:3]],f'{time.time()-T:.0f}s',flush=True); res+=[(len(q),tuple(q),f[:28].tolist()) for q,f in r1]
    if not r1: print('steps',bm.t,'n',bm.n,[bm.front[i][:7].tolist() for i in range(min(5,len(bm.front)))] if hasattr(bm,'front') and bm.front is not None else '')
    if time.time()-T>70: break
res.sort(key=lambda z:z[0]); pickle.dump(res,open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
for v in 7 8; do timeout 55 venv/bin/python hc46.py hc45 hc46_v$v 60 v$v 40; done
```

**01:50 Runs Bash**

```sh
cd /tmp/s; timeout 115 venv/bin/python hc46.py hc45 hc46_ice 130 ice6 40
```

<details><summary>Result</summary>

```text
ok
342 6 6 [((343, 7, 62, 0), 6)] [[882, 2600, 7, -3, 2, 10, 62], [882, 2601, 7, -2, 2, 7, 62], [883, 2601, 7, -2, 2, 7, 62]] 1s
343 14 14 [((344, 7, 62, 0), 14)] [[887, 2602, 7, -2, 2, 7, 62], [887, 2600, 7, -3, 2, 9, 62], [886, 2599, 7, -2, 2, 6, 62]] 1s
344 26 26 [((345, 7, 62, 0), 26)] [[895, 2603, 7, -1, 2, 3, 62], [895, 2600, 7, -3, 2, 9, 62], [890, 2598, 7, -3, 2, 9, 62]] 1s
345 20 20 [((346, 7, 62, 0), 20)] [[894, 2596, 7, -1, 2, 4, 62], [897, 2604, 7, -1, 2, 3, 62], [896, 2604, 7, -1, 2, 3, 62]] 1s
346 13 13 [((347, 7, 62, 0), 13)] [[901, 2601, 7, -2, 2, 6, 62], [904, 2602, 7, -2, 2, 6, 62], [904, 2605, 7, 0, 2, 2, 62]] 1s
347 12 12 [((348, 7, 62, 0), 12)] [[906, 2598, 7, 0, 2, 2, 62], [908, 2606, 7, 0, 2, 1, 62], [906, 2606, 7, 0, 2, 1, 62]] 1s
348 6 6 [((349, 7, 62, 0), 6)] [[913, 2606, 7, 0, 2, 1, 62], [915, 2606, 7, 0, 2, 1, 62], [914, 2606, 7, 0, 2, 1, 62]] 1s
349 7 7 [((350, 7, 62, 0), 7)] [[917, 2590, 7, 0, 2, 1, 62], [916, 2606, 7, 0, 2, 254, 62], [916, 2598, 7, 0, 2, 0, 62]] 1s
342 6 2 [((349, 8, 70, 0), 2)] [[925, 2588, 8, -1, 2, 4, 70], [925, 2588, 8, -1, 2, 4, 70]] 1s
343 14 7 [((349, 8, 70, 0), 2), ((350, 8, 70, 0), 2), ((351, 8, 70, 0), 3)] [[924, 2589, 8, -1, 2, 4, 70], [924, 2589, 8, -1, 2, 4, 70], [933, 2589, 8, -1, 2, 3, 70]] 1s
344 26 8 [((350, 8, 70, 0), 2), ((352, 8, 70, 0), 6)] [[926, 2589, 8, -1, 2, 4, 70], [926, 2589, 8, -1, 2, 4, 70], [945, 2590, 8, 0, 2, 2, 70]] 1s
345 20 6 [((352, 8, 70, 0), 2), ((353, 8, 70, 0), 4)] [[939, 2589, 8, -1, 2, 3, 70], [939, 2589, 8, -1, 2, 3, 70], [949, 2590, 8, 0, 2, 2, 70]] 1s
346 13 4 [((354, 8, 70, 0), 4)] [[950, 2590, 8, 0, 2, 2, 70], [951, 2590, 8, 0, 2, 2, 70], [950, 2590, 8, 0, 2, 2, 70]] 1s
347 12 0 [] [] 1s
steps 383 n 3 [[1143, 2675, 7, 4, 2, 236, 62], [1144, 2691, 7, 4, 2, 236, 62], [1144, 2675, 7, 4, 2, 236, 62]]
348 6 0 [] [] 1s
steps 383 n 6 [[1141, 2691, 7, 4, 2, 236, 62], [1146, 2699, 7, 4, 2, 236, 62], [1142, 2694, 7, 4, 2, 236, 62], [1145, 2699, 7, 4, 2, 236, 62], [1144, 2695, 7, 4, 2, 236, 62]]
349 7 1 [((351, 8, 70, 0), 1)] [[925, 2590, 8, 0, 2, 0, 70]] 1s
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
342 6 0 [] [] 1s
steps 381 n 6 [[1204, 2660, 9, 4, 2, 236, 78], [1204, 2660, 9, 4, 2, 236, 78], [1142, 2680, 7, 4, 2, 236, 62], [1141, 2680, 7, 4, 2, 236, 62], [1144, 2680, 7, 4, 2, 236, 62]]
343 14 0 [] [] 1s
steps 382 n 7 [[1207, 2667, 9, 4, 2, 236, 78], [1145, 2684, 7, 4, 2, 236, 62], [1145, 2681, 7, 4, 2, 236, 62], [1146, 2681, 7, 4, 2, 236, 62], [1145, 2680, 7, 4, 2, 236, 62]]
344 26 0 [] [] 2s
steps 382 n 20 [[1205, 2663, 9, 4, 2, 236, 78], [1204, 2663, 9, 4, 2, 236, 78], [1206, 2663, 9, 4, 2, 236, 78], [1204, 2663, 9, 4, 2, 236, 78], [1206, 2663, 9, 4, 2, 236, 78]]
345 20 0 [] [] 2s
steps 383 n 14 [[1209, 2662, 9, 4, 2, 236, 78], [1209, 2663, 9, 4, 2, 236, 78], [1209, 2662, 9, 4, 2, 236, 78], [1210, 2663, 9, 4, 2, 236, 78], [1209, 2663, 9, 4, 2, 236, 78]]
346 13 0 [] [] 2s
steps 383 n 6 [[1203, 2659, 9, 4, 2, 236, 78], [1202, 2659, 9, 4, 2, 236, 78], [1203, 2659, 9, 4, 2, 236, 78], [1202, 2659, 9, 4, 2, 236, 78], [1146, 2678, 7, 4, 2, 236, 62]]
347 12 0 [] [] 2s
steps 383 n 3 [[1144, 2691, 7, 4, 2, 236, 62], [1144, 2675, 7, 4, 2, 236, 62], [1143, 2675, 7, 4, 2, 236, 62]]
348 6 0 [] [] 2s
steps 383 n 6 [[1142, 2694, 7, 4, 2, 236, 62], [1144, 2699, 7, 4, 2, 236, 62], [1144, 2695, 7, 4, 2, 236, 62], [1145, 2699, 7, 4, 2, 236, 62], [1141, 2691, 7, 4, 2, 236, 62]]
349 7 0 [] [] 2s
steps 384 n 1 [[1145, 2695, 7, 4, 2, 236, 62]]
Shell cwd was reset to /w/project
```

</details>

**01:50 Opus**

Speed 9 as well. But now he hits the side of the next ice block, 4 to 7 pixels too low to land on top. I'll search the whole stretch again with more variety in the jumps.

**01:50 Runs Bash**

```sh
cd /tmp/s; cat > hc47.py <<'E'
"""hc47.py <in tag> <cut> <tag> <steps> <seed> <sec> <width>: from speed 4 outside in one go: speed 6+ and then ice under him with Right held (counter 222/254); keeps also the best states per speed"""
import pickle; from legs import *; from st import snap; import collections
mv,c='/w/lab/new/all.bk2',757; it,cuts,tag,N,sd,sec,WD=sys.argv[1],[int(x) for x in sys.argv[2].split(',')],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]),int(sys.argv[7]); s=snap(mv,[c])[c]; T=time.time(); r=pickle.load(open(f'out/{it}.pkl','rb'))
A=[mask(q) for q in ('R','RB','DR','.','L')]; bm=Beam(WD,6,2); rng=np.random.default_rng(sd); st=[]; seen=set()
for z in r:
    for k in cuts:
        q=[int(a) for a in z[1][:k]]
        if tuple(q) in seen: continue
        seen.add(tuple(q)); F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q]; g=feat()
        if g[2]>=4: st.append((csave(),tuple(q),k))
k=min(z[2] for z in st); st=[(a,q) for a,q,n in st if n==k]; print(len(st),'starts',k,flush=True)
i0=lambda f:25*((f[:,1]>>4)-1)+(f[:,0]>>4)
GM=os.environ.get('GOAL','ice')
goal=(lambda f:(f[:,2]>=6)&(f[:,18]!=0)&(f[:,6]>=200)) if GM=='ice' else (lambda f:(f[:,10]!=0)&(f[:,8]*16+f[:,9]==0x60)&(f[:,2]>=6))
dr=lambda f:(f[:,10]!=0)&(~goal(f))
prune=lambda f:(f[:,12]<1)|dr(f)|(f[:,4]==15)|(f[:,2]<4)|(i0(f)>4800)|(f[:,0]>3900)
b=lambda f:((((f[:,1]&4095).astype(np.int64)*4096+(f[:,0]&4095))*32+(f[:,3]+16))*32+np.clip(f[:,2],0,31))*2+(f[:,18]!=0); b.cap=1
r1=bm.run(s,A,lambda f:-np.where(f[:,2]<6,i0(f)*0.03,130*0+4100*0.03)+np.minimum(f[:,2],9)*3+rng.random(len(f))*8,goal,maxsteps=N,k=1,width=WD,prune=prune,bucket=b,collect=600,linger=25,starts=st,tmax=sec) or []; r1.sort(key=lambda z:len(z[0]))
C=collections.Counter((len(q),f'{f[8]:x}.{f[9]:x}',int(f[2]),int(f[6]),int(f[18])) for q,f in r1); print(len(r1),sorted(C.items())[:20],[f[:7].tolist() for q,f in r1[:3]],f'{time.time()-T:.0f}s',flush=True); res=[(len(q),tuple(q),f[:28].tolist()) for q,f in r1]
if not r1: print('steps',bm.t,'n',bm.n,[bm.front[i][:7].tolist() for i in range(min(8,len(bm.front)))] if hasattr(bm,'front') and bm.front is not None else '')
pickle.dump(res,open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
for sd in 0 1; do (timeout 280 venv/bin/python hc47.py hc29b 238 hc47_$sd 330 $sd 220 9000 > hc47_$sd.txt 2>&1 &); done; (GOAL=door timeout 280 venv/bin/python hc47.py hc29b 238 hc47_d 330 0 220 9000 > hc47_d.txt 2>&1 &); sleep 110; cat hc47_*.txt
```

<details><summary>Result</summary>

```text
2 starts 238
0 [] [] 0s
steps 270 n 4 [[553, 2770, 4, 0, 2, 252, 154], [554, 2776, 4, 0, 2, 254, 157], [554, 2770, 4, 0, 2, 0, 154], [553, 2778, 4, 1, 2, 250, 156]]
2 starts 238
0 [] [] 91s
steps 568 n 9000 [[1876, 2574, 9, 3, 2, 244, 78], [1731, 2566, 7, 0, 2, 2, 62], [1868, 2611, 7, 4, 2, 236, 62], [1839, 2603, 7, 4, 2, 240, 62], [1895, 2635, 7, 4, 2, 236, 62], [1906, 2623, 7, 4, 2, 236, 62], [1733, 2566, 7, 0, 2, 2, 62], [1865, 2611, 7, 4, 2, 236, 62]]
2 starts 238
0 [] [] 0s
steps 270 n 4 [[553, 2770, 4, 0, 2, 252, 154], [554, 2776, 4, 0, 2, 254, 157], [554, 2770, 4, 0, 2, 0, 154], [553, 2778, 4, 1, 2, 250, 156]]
Shell cwd was reset to /w/project
```

</details>

**01:52 Runs Bash**

```sh
cd /tmp/s; cat > ter.py <<'E'
from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; F.f_load(s); M=fram[0x3000:0x5000]; K=fram[0x400:0x500]
def ch(v): return 'I' if v==0x4d else '^' if v==0x12 else 'D' if 0x18<=v<0x20 else 'Q' if 0x20<=v<0x24 else 'T' if 0x24<=v<0x28 else 'd' if v in(0x28,0x29) else 'P' if v in(0x87,0x88,0x89,0x8a,0x92) else '#' if K[v]==2 else '/' if 0x2c<=v<0x3f and K[v]!=0 else '1' if v==1 else 'c' if v in (0x30,0x31) else '.'
import sys
r0,r1,c0,c1=map(int,sys.argv[1:5]); print('      '+''.join(str((c//10)%10) if c%10==0 else ' ' for c in range(c0,c1))); print('      '+''.join(str(c%10) for c in range(c0,c1)))
for r in range(r0,r1): print('%4d  %s'%(r,''.join(ch(int(M[25*r+c])) for c in range(c0,c1))))
print({hex(v):int(K[v]) for v in (0x3f,0x55,0x4e,0x4f,0x50,0x51,0x5a,0x6b,0xda,0xe5,0xdd,0x9e,0xa8,0xa9,0xaa)})
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python ter.py 160 186 25 125
```

<details><summary>Result</summary>

```text
           3         4         5         6         7         8         9         0         1         2    
[1 line of game data left out]
 160  11111111111111111111111111111111111111111111111111111111111111111111111.P..................^........
 161  1111111111111111111111111111111111111111111111.P..................^..............P..............^...
 162  111111111111111111111.P..................^..............P..............^.............T....P.........
 163  ................^..............P..............^.............T....P..........^...T..................P
 164  ......P..............^.............T....P..........^...T..................P......^..................
 165  ..........T....P..........^...T..................P......^.................../........DDD..T.........
 166  .^...T..................P......^.................../........DDD..T..........................QQQ.....
 167  ......^.................../........DDD..T..........................QQQ.......I.............T......#d
 168  ./........DDD..T..........................QQQ.......I.............T......#dd..../T.I#..........#....
 169  .................QQQ.......I.............T......#dd..../T.I#..........#..........//......I#.........
 170  ..I.............T......#dd..../T.I#..........#..........//......I#............#.../.T...//#/...I#...
 171  d..../T.I#..........#..........//......I#............#.../.T...//#/...I#..............#.............
 172  ......//......I#............#.../.T...//#/...I#..............#..............I#..D.............#.....
 173  ...#.../.T...//#/...I#..............#..............I#..D.............#............I#..DQ............
 174  ...........#..............I#..D.............#............I#..DQ..............#..........##..DQD.....
 175  .I#..D.............#............I#..DQ..............#..........##..DQD...............####.#.......DQ
 176  .......I#..DQ..............#..........##..DQD...............####.#.......DQDT...#...................
 177  ..#..........##..DQD...............####.#.......DQDT...#.......................DDT/.................
 178  ..........####.#.......DQDT...#.......................DDT/...................#........QT/....#......
 179  DT...#.......................DDT/...................#........QT/....#........................D//T...
 180  ....DDT/...................#........QT/....#........................D//T............T......######//.
 181  ..#........QT/....#........................D//T............T......######//..//....................##
 182  ..................D//T............T......######//..//....................######...///....#..........
 183  .........T......######//..//....................######...///....#..............########/////.T......
 184  .//....................######...///....#..............########/////.T.................########......
 185  ####...///....#..............########/////.T.................########.................T.....########
{'0x3f': 0, '0x55': 2, '0x4e': 128, '0x4f': 129, '0x50': 130, '0x51': 131, '0x5a': 11, '0x6b': 0, '0xda': 2, '0xe5': 0, '0xdd': 2, '0x9e': 0, '0xa8': 2, '0xa9': 0, '0xaa': 0}
Shell cwd was reset to /w/project
```

</details>

**01:53 Runs Bash**

```sh
cd /tmp/s; cat > hc48.py <<'E'
"""hc48.py <in tag> <cut|-> <tag> <steps> <seed> <sec> <width>: speed 6 or 7 exactly, then lands on hidden ice with Right held: counter 222 / 254"""
import pickle; from legs import *; from st import snap; import collections
mv,c='/w/lab/new/all.bk2',757; it,cut,tag,N,sd,sec,WD=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]),int(sys.argv[7]); s=snap(mv,[c])[c]; T=time.time(); r=pickle.load(open(f'out/{it}.pkl','rb'))
A=[mask(q) for q in ('R','RB','DR','.','L')]; bm=Beam(WD,6,2); rng=np.random.default_rng(sd); st=[]; seen=set()
for z in r:
    q=[int(a) for a in (z[1] if cut=='-' else z[1][:int(cut)])]
    if tuple(q) in seen: continue
    seen.add(tuple(q)); F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q]; g=feat()
    if g[2]>=4: st.append((csave(),tuple(q),len(q)))
k=min(z[2] for z in st); k=int(os.environ.get('K',k)); st=[(a,q) for a,q,n in st if n==k]; print(len(st),'starts',k,flush=True)
i0=lambda f:25*((f[:,1]>>4)-1)+(f[:,0]>>4)
ICE=np.array([4277,4308,4339,4370,4401,4432]); L=[(int(i-25*r_),r_) for i in ICE for r_ in range(158,180) if 20<=i-25*r_<250]; IX=np.array([a*16+8 for a,_ in L]); IY=np.array([b*16-32 for _,b in L])
def near(f):
    x,y,v,vy=f[:,0].astype(float)+16,f[:,1].astype(float),np.maximum(4,f[:,2]).astype(float),f[:,3]; dx=IX[None]-x[:,None]; t=dx/v[:,None]; ok=(dx>0)&(dx<220); e=np.where(ok,np.abs(y[:,None]+np.where(vy[:,None]>0,3.6*t,np.maximum(-60,1.5*t-20))-IY[None]),99); return np.minimum(e.min(1),48)
goal=lambda f:((f[:,2]==6)|(f[:,2]==7))&(f[:,18]!=0)&(f[:,6]>=200)
prune=lambda f:(f[:,12]<1)|(f[:,10]!=0)|(f[:,4]==15)|(f[:,2]<4)|(f[:,2]>7)|(i0(f)>4800)|(f[:,0]>3700)
b=lambda f:((((f[:,1]&4095).astype(np.int64)*4096+(f[:,0]&4095))*32+(f[:,3]+16))*32+np.clip(f[:,2],0,31))*2+(f[:,18]!=0); b.cap=1
r1=bm.run(s,A,lambda f:np.where(f[:,2]<6,-i0(f)*0.03,-123-near(f)*0.12+6)+np.minimum(f[:,2],7)*3+rng.random(len(f))*8,goal,maxsteps=N,k=1,width=WD,prune=prune,bucket=b,collect=600,linger=25,starts=st,tmax=sec) or []; r1.sort(key=lambda z:len(z[0]))
C=collections.Counter((len(q),int(f[2]),int(f[6]),int(f[18]),int(f[0])) for q,f in r1); print(len(r1),sorted(C.items())[:20],[f[:7].tolist() for q,f in r1[:3]],f'{time.time()-T:.0f}s',flush=True); res=[(len(q),tuple(q),f[:28].tolist()) for q,f in r1]
if not r1: print('steps',bm.t,'n',bm.n,[bm.front[i][:7].tolist() for i in range(min(8,len(bm.front)))] if hasattr(bm,'front') and bm.front is not None else '')
pickle.dump(res,open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
pkill -f hc47.py; for sd in 1 2 3; do (timeout 280 venv/bin/python hc48.py hc29b 238 hc48_$sd 400 $sd 220 6000 > hc48_$sd.txt 2>&1 &); done; sleep 100; cat hc48_*.txt; timeout 10 /w/project/shared/bin/team read | tail -30
```

<details><summary>Result</summary>

```text
2 starts 238
2 starts 238
0 [] [] 0s
steps 270 n 6 [[553, 2770, 4, 0, 2, 252, 158], [552, 2777, 4, 1, 2, 251, 158], [554, 2777, 4, 1, 2, 251, 155], [553, 2778, 4, 1, 2, 250, 155], [552, 2770, 4, 0, 2, 253, 156], [554, 2770, 4, 0, 2, 253, 158]]
2 starts 238
0 [] [] 0s
steps 281 n 1 [[599, 2753, 4, 1, 2, 251, 38]]
nothing new
Shell cwd was reset to /w/project
```

</details>

**01:55 Runs Bash**

```sh
cd /tmp/s; sleep 45; cat hc48_1.txt; for k in 344 346; do K=$k timeout 60 venv/bin/python hc48.py hc45 - hc48_k$k 300 5 35 6000; done
```

<details><summary>Result</summary>

```text
2 starts 238
0 [] [] 145s
steps 638 n 6000 [[2300, 2631, 7, 4, 2, 236, 62], [2309, 2631, 7, 4, 2, 236, 62], [2303, 2631, 7, 4, 2, 236, 62], [2312, 2631, 7, 4, 2, 236, 62], [1941, 2643, 7, 4, 2, 236, 62], [1935, 2659, 7, 4, 2, 236, 62], [2306, 2631, 7, 4, 2, 236, 62], [2014, 2621, 7, 0, 2, 2, 62]]
26 starts 344
0 [] [] 1s
steps 382 n 10 [[1143, 2683, 7, 4, 2, 236, 62], [1144, 2683, 7, 4, 2, 236, 62], [1142, 2683, 7, 4, 2, 236, 62], [1146, 2683, 7, 4, 2, 236, 62], [1145, 2688, 7, 0, 2, 253, 62], [1141, 2683, 7, 4, 2, 236, 62], [1146, 2688, 7, 0, 2, 253, 62], [1143, 2688, 7, 0, 2, 253, 62]]
13 starts 346
0 [] [] 1s
steps 383 n 2 [[1146, 2678, 7, 4, 2, 236, 62], [1145, 2697, 7, 4, 2, 236, 62]]
Shell cwd was reset to /w/project
```

</details>

**01:56 Opus thinks**

> From the ice he can jump straight into the `$01` zone, since the ice effect persists in the air and the counter reaches 254 at speed 7. He only needs to touch an ice block on that upper line at speed 5.

**01:56 Runs Bash**

```sh
cd /tmp/s; sed -e 's/np.where(f\[:,2\]<6,-i0(f)\*0.03,-123-near(f)\*0.12+6)/(-np.maximum(i0(f),4060)*0.03-near(f)*WN+(f[:,18]!=0)*(i0(f)<4210)*4)/' -e "s/^goal=/WN=float(os.environ.get('WN','0.1'))\ngoal=/" hc48.py > hc49.py; grep -c WN hc49.py; for a in "1 0.1" "4 0.05" "5 0.2" "6 0.1"; do set -- $a; (WN=$2 timeout 280 venv/bin/python hc49.py hc29b 238 hc49_$1 260 $1 200 8000 > hc49_$1.txt 2>&1 &…
```

<details><summary>Result</summary>

```text
2
2 starts 238
0 [] [] 0s
steps 270 n 6 [[553, 2776, 4, 0, 2, 255, 152], [554, 2778, 4, 1, 2, 250, 158], [553, 2770, 4, 0, 2, 1, 158], [552, 2776, 4, 0, 2, 252, 158], [552, 2770, 4, 0, 2, 254, 158], [554, 2770, 4, 0, 2, 252, 158]]
2 starts 238
0 [] [] 0s
steps 270 n 4 [[554, 2770, 4, 0, 2, 0, 155], [553, 2770, 4, 0, 2, 252, 158], [554, 2776, 4, 0, 2, 254, 158], [553, 2778, 4, 1, 2, 250, 158]]
2 starts 238
0 [] [] 71s
steps 498 n 8000 [[1464, 2616, 5, 1, 2, 251, 190], [1462, 2616, 5, 1, 2, 251, 190], [1470, 2621, 5, 2, 2, 248, 190], [1463, 2615, 5, 0, 2, 252, 190], [1635, 2638, 5, -2, 2, 7, 190], [1415, 2631, 5, 1, 2, 251, 190], [1414, 2631, 5, 1, 2, 251, 190], [1471, 2617, 5, 1, 2, 250, 190]]
2 starts 238
0 [] [] 0s
steps 270 n 10 [[554, 2761, 4, -3, 2, 12, 36], [554, 2764, 4, -2, 2, 8, 38], [554, 2767, 4, -2, 2, 6, 38], [554, 2776, 4, 0, 2, 2, 37], [554, 2771, 4, -1, 2, 4, 37], [553, 2776, 4, 0, 2, 254, 158], [553, 2770, 4, 0, 2, 0, 158], [554, 2762, 4, -3, 2, 10, 37]]
Shell cwd was reset to /w/project
```

</details>

**01:58 Runs Bash**

```sh
cd /tmp/s; sed -e 's/(f\[:,18\]!=0)\*(i0(f)<4210)\*4)/(f[:,18]!=0)*(f[:,2]>=5)*np.clip((4260-i0(f))*0.12,0,20))/' -e "s/^if not r1: /if not r1: res=[(len(q),tuple(q),None) for a,q in bm.states(WD)]\nif not r1: /" -e "s/pickle.dump(res,open(f'out\/{tag}.pkl'/pickle.dump(res,open(f'out\/{tag}{\"\" if r1 else \"_front\"}.pkl'/" hc49.py > hc50.py; for a in "5 0.2" "15 0.2" "25 0.1" ; do set -- $a; (WN…
```

<details><summary>Result</summary>

```text
2 starts 238
0 [] [] 0s
steps 270 n 12 [[553, 2756, 4, -4, 1, 15, 38], [553, 2757, 4, -3, 2, 13, 38], [553, 2759, 4, -3, 2, 9, 38], [554, 2770, 4, 0, 2, 1, 157], [553, 2776, 4, 0, 2, 1, 36], [553, 2765, 4, -2, 2, 5, 36], [552, 2776, 4, 0, 2, 252, 158], [553, 2762, 4, -2, 2, 7, 38]]
2 starts 238
0 [] [] 0s
steps 281 n 1 [[599, 2752, 4, 0, 2, 252, 38]]
2 starts 238
0 [] [] 65s
steps 498 n 8000 [[1425, 2607, 5, 0, 2, 253, 190], [1420, 2607, 5, 0, 2, 0, 190], [1424, 2607, 5, 0, 2, 253, 190], [1419, 2607, 5, 0, 2, 0, 190], [1421, 2607, 5, 0, 2, 0, 190], [1418, 2607, 5, 0, 2, 0, 190], [1470, 2623, 5, 2, 2, 247, 190], [1471, 2607, 5, 0, 2, 252, 190]]
Shell cwd was reset to /w/project
```

</details>

**02:00 Runs Bash**

```sh
cd /tmp/s; sed -e 's/^ICE=.*; L=/ICE=np.array([4277]); L=/' -e 's/dx<220/dx<330/' -e 's/^goal=.*/goal=lambda f:(f[:,2]>=4)\&(f[:,18]!=0)\&(f[:,1]<=16*(4277-(f[:,0]+16)\/\/16)\/\/25-32+2)\&(f[:,6]>=150)\&(((f[:,0]+20)\/\/16*0+1)>0)/' hc50.py > hc51.py; cat > g4277.txt <<'E'
E
venv/bin/python - <<'E'
s=open('/tmp/s/hc51.py').read()
import re
i=s.index('goal=lambda'); j=s.index('\n',i)
s=s[:i]+'''OK=np.zeros((4096,4096),bool)
for r_ in range(158,175):
    c_=4277-25*r_
    if 20<=c_<250: OK[r_*16-36:r_*16-28, c_*16-26:c_*16+18]=True
goal=lambda f:(f[:,2]>=4)&(f[:,18]!=0)&(f[:,4]==0)&OK[f[:,1]&4095,f[:,0]&4095]'''+s[j:]
open('/tmp/s/hc51.py','w').write(s)
E
for a in "5 0.2" "6 0.3" "7 0.1" ; do set -- $a; (WN=$2 timeout 200 venv/bin/python hc51.py hc29b 238 hc51_$1 260 $1 150 8000 > hc51_$1.txt 2>&1 &); done; sleep 100; cat hc51_*.txt | cut -c1-900
```

<details><summary>Result</summary>

```text
2 starts 238
0 [] [] 0s
steps 270 n 5 [[553, 2776, 4, 0, 2, 254, 158], [553, 2770, 4, 0, 2, 0, 158], [552, 2784, 4, 0, 2, 252, 38], [554, 2778, 4, 1, 2, 250, 158], [554, 2770, 4, 0, 2, 252, 157]]
2 starts 238
0 [] [] 0s
steps 270 n 6 [[554, 2770, 4, 0, 2, 2, 38], [553, 2770, 4, 0, 2, 0, 158], [553, 2776, 4, 0, 2, 254, 155], [552, 2785, 4, 1, 2, 251, 36], [554, 2776, 4, 0, 2, 0, 38], [554, 2764, 4, -1, 2, 4, 37]]
2 starts 238
0 [] [] 0s
steps 270 n 6 [[553, 2770, 4, 0, 2, 0, 158], [552, 2778, 4, 1, 2, 250, 155], [552, 2770, 4, 0, 2, 252, 157], [554, 2778, 4, 1, 2, 250, 154], [553, 2776, 4, 0, 2, 254, 158], [554, 2770, 4, 0, 2, 252, 158]]
Shell cwd was reset to /w/project
```

</details>

**02:02 Runs Bash**

```sh
cd /tmp/s; cat > hc52.py <<'E'
"""hc52.py <in tag> <cut|-> <tag> <goal: 'x<N>' | 'ice'> <steps> <seed> <sec> <width>: stages outside the Hall, speed >=4 always"""
import pickle; from legs import *; from st import snap; import collections
mv,c='/w/lab/new/all.bk2',757; it,cut,tag,GG,N,sd,sec,WD=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],int(sys.argv[5]),int(sys.argv[6]),float(sys.argv[7]),int(sys.argv[8]); s=snap(mv,[c])[c]; T=time.time(); r=pickle.load(open(f'out/{it}.pkl','rb'))
A=[mask(q) for q in ('R','RB','DR','.','L')]; bm=Beam(WD,6,2); rng=np.random.default_rng(sd); st=[]; seen=set()
for z in r:
    q=[int(a) for a in (z[1] if cut=='-' else z[1][:int(cut)])]
    if tuple(q) in seen: continue
    seen.add(tuple(q)); F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q]; g=feat()
    if g[2]>=4: st.append((csave(),tuple(q),len(q)))
i0=lambda f:25*((f[:,1]>>4)-1)+(f[:,0]>>4)
OK=np.zeros((4096,4096),bool)
for r_ in range(158,175):
    c_=4277-25*r_
    if 20<=c_<250: OK[r_*16-36:r_*16-28, c_*16-26:c_*16+18]=True
if GG=='ice': goal=lambda f:(f[:,2]>=4)&(f[:,18]!=0)&(f[:,4]==0)&OK[f[:,1]&4095,f[:,0]&4095]
elif GG[0]=='v': goal=lambda f:(f[:,2]>=int(GG[1:]))&(f[:,18]!=0)
else: goal=lambda f:f[:,0]>=int(GG[1:])
prune=lambda f:(f[:,12]<1)|(f[:,10]!=0)|(f[:,4]==15)|(f[:,2]<4)|(f[:,2]>9)|(i0(f)>4800)|(f[:,0]>3700)
b=lambda f:((((f[:,1]&4095).astype(np.int64)*4096+(f[:,0]&4095))*32+(f[:,3]+16))*32+np.clip(f[:,2],0,31))*2+(f[:,18]!=0); b.cap=1; W0=float(os.environ.get('WI','0.03'))
res=[]
for k in sorted({z[2] for z in st}):
    ss=[(a,q) for a,q,n in st if n==k][:WD]
    r1=bm.run(s,A,lambda f:-np.maximum(i0(f),4060)*W0+f[:,2]*2+rng.random(len(f))*8,goal,maxsteps=N,k=1,width=WD,prune=prune,bucket=b,collect=4000,linger=20,starts=ss,tmax=sec) or []; r1.sort(key=lambda z:len(z[0]))
    C=collections.Counter((len(q),int(f[0])//16,int(f[1])//16,int(f[2]),int(f[6]),int(f[18])) for q,f in r1); print(k,len(ss),'->',len(r1),sorted(C.items())[:12],f'{time.time()-T:.0f}s',flush=True); res+=[(len(q),tuple(q),f[:28].tolist()) for q,f in r1]
    if not r1: print('steps',bm.t,'n',bm.n,[bm.front[i][:7].tolist() for i in range(min(5,len(bm.front)))] if hasattr(bm,'front') and bm.front is not None else '')
    if time.time()-T>float(os.environ.get('TT','90')): break
res.sort(key=lambda z:z[0]); pickle.dump(res,open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
WI=0 timeout 100 venv/bin/python hc52.py hc29b 238 hc52_a x600 80 0 60 6000; WI=0.1 timeout 100 venv/bin/python hc52.py hc29b 238 hc52_b x600 80 1 60 6000
```

<details><summary>Result</summary>

```text
238 2 -> 0 [] 0s
steps 270 n 4 [[553, 2764, 4, -1, 2, 4, 35], [553, 2776, 4, 0, 2, 0, 37], [554, 2785, 4, 1, 2, 251, 36], [553, 2770, 4, 0, 2, 2, 38]]
238 2 -> 5 [((281, 37, 169, 3, 34, 0), 1), ((281, 37, 169, 4, 35, 0), 1), ((281, 37, 169, 4, 36, 0), 1), ((281, 37, 169, 4, 38, 0), 1), ((281, 37, 171, 3, 34, 0), 1)] 0s
Shell cwd was reset to /w/project
```

</details>

**02:02 Runs Bash**

```sh
cd /tmp/s; for sd in 0 1 2; do WI=0.1 timeout 60 venv/bin/python hc52.py hc29b 238 hc52_b$sd x600 90 $((sd+10)) 30 9000 | cut -c1-300; done; venv/bin/python merge.py hc52_m hc52_b hc52_b0 hc52_b1 hc52_b2; WI=0.05 timeout 60 venv/bin/python hc52.py hc52_m - hc52_c x760 80 1 40 9000 | cut -c1-400
```

<details><summary>Result</summary>

```text
238 2 -> 0 [] 0s
steps 270 n 6 [[553, 2764, 4, -1, 2, 4, 36], [553, 2776, 4, 0, 2, 0, 38], [554, 2776, 4, 0, 2, 252, 158], [553, 2770, 4, 0, 2, 2, 38], [554, 2770, 4, 0, 2, 254, 158]]
238 2 -> 0 [] 0s
steps 281 n 7 [[599, 2730, 4, -3, 2, 10, 38], [599, 2732, 4, -2, 2, 8, 38], [599, 2729, 4, -3, 2, 12, 38], [599, 2735, 4, -2, 2, 6, 38], [599, 2744, 4, 0, 2, 2, 38]]
238 2 -> 0 [] 0s
steps 270 n 7 [[554, 2764, 4, -1, 2, 4, 38], [553, 2770, 4, 0, 2, 252, 156], [554, 2776, 4, 0, 2, 0, 38], [554, 2770, 4, 0, 2, 2, 38], [552, 2776, 4, 0, 2, 252, 158]]
5
281 3 -> 376 [((314, 47, 166, 4, 44, 0), 2), ((314, 47, 166, 4, 45, 0), 2), ((314, 47, 166, 5, 46, 0), 3), ((314, 47, 167, 4, 36, 0), 1), ((314, 47, 167, 4, 37, 0), 1), ((314, 47, 167, 4, 38, 0), 6), ((314, 47, 167, 4, 43, 0), 5), ((314, 47, 167, 4, 44, 0), 16), ((314, 47, 167, 4, 45, 0), 12), ((314, 47, 167, 5, 46, 0), 20), ((315, 47, 166, 3, 42, 0), 4), ((315, 47, 166, 4, 36, 0), 9)] 0s
Shell cwd was reset to /w/project
```

</details>

**02:02 Runs Bash**

```sh
cd /tmp/s; WI=0 timeout 110 venv/bin/python hc52.py hc52_c - hc52_ice ice 40 1 6 6000 | cut -c1-300
```

<details><summary>Result</summary>

```text
314 68 -> 23 [((328, 51, 167, 4, 158, 1), 6), ((328, 51, 167, 5, 190, 1), 1), ((329, 51, 167, 4, 158, 1), 8), ((329, 52, 167, 4, 158, 1), 5), ((329, 52, 167, 5, 190, 1), 3)] 4s
315 113 -> 24 [((328, 50, 167, 4, 158, 1), 3), ((328, 51, 167, 4, 158, 1), 12), ((328, 51, 167, 5, 190, 1), 1), ((329, 51, 167, 4, 158, 1), 1), ((333, 52, 167, 4, 158, 1), 7)] 4s
316 45 -> 5 [((328, 50, 167, 4, 158, 1), 1), ((329, 50, 167, 4, 158, 1), 1), ((330, 51, 167, 4, 158, 1), 1), ((333, 51, 167, 4, 158, 1), 1), ((335, 52, 167, 4, 158, 1), 1)] 4s
317 29 -> 3 [((331, 51, 167, 4, 158, 1), 1), ((333, 51, 167, 4, 158, 1), 1), ((336, 52, 167, 4, 158, 1), 1)] 4s
318 70 -> 7 [((330, 50, 167, 4, 158, 1), 1), ((331, 50, 167, 4, 158, 1), 2), ((334, 51, 167, 4, 158, 1), 1), ((335, 51, 167, 4, 158, 1), 3)] 4s
319 17 -> 1 [((335, 51, 167, 4, 158, 1), 1)] 4s
320 14 -> 2 [((333, 50, 167, 4, 158, 1), 1), ((338, 52, 167, 4, 158, 1), 1)] 5s
Shell cwd was reset to /w/project
```

</details>

**02:03 Opus**

He touches the topmost hidden ice at speed 5 (frame 328). Next comes the full jump into the `$01` zone, with the ice effect kept on.

**02:03 Runs Bash**

```sh
cd /tmp/s; WI=0.05 timeout 60 venv/bin/python hc52.py hc52_ice - hc52_v6 v6 45 1 5 6000 | cut -c1-300; WI=0.05 timeout 60 venv/bin/python hc52.py hc52_ice - hc52_v7 v7 55 1 5 6000 | cut -c1-300
```

<details><summary>Result</summary>

```text
328 24 -> 0 [] 1s
steps 373 n 1005 [[998, 2639, 5, 0, 2, 2, 190], [1011, 2639, 5, 0, 2, 2, 190], [1011, 2639, 5, -3, 2, 11, 46], [1009, 2639, 5, 0, 2, 1, 190], [1011, 2632, 5, -1, 2, 4, 190]]
329 18 -> 0 [] 2s
steps 374 n 575 [[1015, 2627, 5, -2, 2, 6, 46], [1012, 2627, 5, -2, 2, 6, 46], [1007, 2636, 5, -3, 2, 10, 46], [1011, 2639, 5, 0, 2, 2, 190], [1013, 2639, 5, 0, 2, 2, 190]]
330 2 -> 0 [] 3s
steps 375 n 957 [[1012, 2639, 5, 0, 2, 2, 190], [1021, 2633, 5, -2, 2, 5, 46], [1018, 2639, 5, -1, 2, 3, 190], [1020, 2635, 5, -2, 2, 6, 46], [1013, 2636, 5, -3, 2, 10, 46]]
331 3 -> 0 [] 3s
steps 376 n 619 [[1017, 2639, 5, 0, 2, 2, 190], [1018, 2639, 5, 0, 2, 1, 190], [1010, 2637, 5, -2, 2, 7, 190], [1013, 2629, 5, -2, 2, 7, 190], [1016, 2631, 5, -2, 2, 8, 46]]
333 10 -> 0 [] 4s
steps 378 n 908 [[1030, 2639, 5, 0, 2, 0, 190], [1036, 2639, 5, 0, 2, 0, 46], [1028, 2635, 5, -2, 2, 6, 46], [1034, 2639, 5, 0, 2, 0, 190], [1030, 2631, 5, 0, 2, 2, 190]]
334 1 -> 0 [] 4s
steps 355 n 5 [[905, 2704, 5, 0, 0, 0, 190], [906, 2704, 5, 0, 0, 0, 190], [906, 2704, 4, 0, 0, 0, 157], [905, 2704, 4, 0, 0, 0, 158], [904, 2704, 4, 0, 0, 0, 142]]
335 5 -> 0 [] 5s
steps 380 n 681 [[1029, 2639, 5, -1, 2, 3, 46], [1029, 2633, 5, -2, 2, 5, 46], [1032, 2639, 5, 0, 2, 1, 46], [1034, 2631, 5, -1, 2, 3, 46], [1038, 2632, 5, -1, 2, 4, 46]]
336 1 -> 0 [] 5s
steps 354 n 3 [[905, 2704, 4, 0, 0, 0, 155], [906, 2704, 4, 0, 0, 0, 158], [906, 2704, 5, 0, 0, 0, 190]]
338 1 -> 0 [] 5s
steps 356 n 3 [[905, 2704, 4, 0, 0, 0, 158], [906, 2704, 4, 0, 0, 0, 158], [904, 2704, 4, 0, 0, 0, 158]]
328 24 -> 0 [] 2s
steps 383 n 1085 [[1058, 2623, 5, 0, 2, 252, 46], [1060, 2623, 5, 0, 2, 1, 46], [1054, 2623, 5, 0, 2, 255, 46], [1067, 2637, 5, 2, 2, 248, 46], [1060, 2637, 5, 2, 2, 248, 190]]
329 18 -> 0 [] 3s
steps 384 n 564 [[1059, 2631, 5, 0, 2, 252, 190], [1056, 2635, 5, 2, 2, 249, 46], [1055, 2635, 5, 2, 2, 249, 46], [1052, 2635, 5, 2, 2, 249, 46], [1055, 2647, 5, 2, 2, 247, 46]]
330 2 -> 0 [] 5s
steps 385 n 879 [[1070, 2623, 5, 0, 2, 254, 46], [1061, 2631, 5, 0, 2, 255, 46], [1063, 2631, 5, 0, 2, 252, 190], [1064, 2623, 5, 0, 2, 253, 190], [1052, 2623, 4, 0, 2, 254, 38]]
331 3 -> 0 [] 6s
steps 386 n 462 [[1066, 2631, 5, 0, 2, 253, 46], [1064, 2631, 5, 0, 2, 254, 46], [1064, 2639, 5, 0, 2, 252, 46], [1066, 2650, 5, 2, 2, 249, 46], [1062, 2647, 5, 1, 2, 251, 46]]
333 10 -> 0 [] 7s
steps 388 n 365 [[1080, 2623, 5, 0, 2, 254, 46], [1069, 2623, 4, 0, 2, 252, 36], [1064, 2623, 4, 0, 2, 254, 38], [1059, 2623, 4, 0, 2, 252, 38], [1074, 2623, 4, 0, 2, 254, 38]]
334 1 -> 0 [] 7s
steps 355 n 5 [[905, 2704, 5, 0, 0, 0, 190], [906, 2704, 5, 0, 0, 0, 190], [906, 2704, 4, 0, 0, 0, 156], [905, 2704, 4, 0, 0, 0, 157], [904, 2704, 4, 0, 0, 0, 142]]
335 5 -> 0 [] 8s
steps 390 n 847 [[1088, 2637, 5, 2, 2, 248, 46], [1093, 2635, 5, 2, 2, 249, 46], [1083, 2637, 5, 2, 2, 248, 190], [1084, 2624, 5, 1, 2, 251, 46], [1091, 2649, 5, -3, 2, 9, 190]]
336 1 -> 0 [] 8s
steps 354 n 2 [[906, 2704, 5, 0, 0, 0, 190], [905, 2704, 4, 0, 0, 0, 157]]
338 1 -> 0 [] 8s
steps 356 n 3 [[905, 2704, 4, 0, 0, 0, 156], [904, 2704, 4, 0, 0, 0, 158], [906, 2704, 4, 0, 0, 0, 158]]
Shell cwd was reset to /w/project
```

</details>

**02:03 Runs Bash**

```sh
cd /tmp/s; cat > hc53.py <<'E'
import pickle; from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; r=pickle.load(open('out/hc52_ice.pkl','rb')); n=0
for z in r:
    F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]; g=feat()
    if g[2]!=5: continue
    n+=1; b=csave(); print('start',z[0],g[:7].tolist(),'hearts',int(g[12]))
    for d in (0,1):
        cload(b); F.f_dead(); o=[]
        for t in range(34):
            F.f_frame(mask('R') if t<d else mask('RB')); g=feat(); o.append((int(g[0]),int(g[1]),int(g[2]),int(g[6]),int(g[4])))
            if fram[0x89]: o.append(('door',hex(fram[0x8a]),hex(fram[0x8b]))); break
        print(d,o)
    if n>=2: break
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python hc53.py; timeout 60 venv/bin/python ter.py 158 172 45 80
```

<details><summary>Result</summary>

```text
start 328 [831, 2672, 5, 0, 0, 0, 190] hearts 1
0 [(836, 2672, 5, 190, 1), (841, 2668, 5, 190, 1), (846, 2664, 5, 190, 1), (851, 2660, 5, 190, 1), (856, 2656, 5, 190, 1), (861, 2652, 5, 190, 1), (866, 2648, 5, 190, 1), (871, 2644, 5, 190, 1), (876, 2640, 5, 190, 1), (881, 2636, 5, 190, 2), (881, 2636, 5, 190, 15), (881, 2632, 5, 190, 15), (881, 2628, 5, 190, 15), (881, 2625, 5, 190, 15), (881, 2622, 5, 190, 15), (881, 2619, 5, 190, 15), (881, 2…
1 [(836, 2672, 5, 190, 0), (841, 2672, 5, 190, 2), (846, 2672, 5, 190, 2), (851, 2672, 5, 190, 2), (856, 2672, 5, 190, 2), (861, 2673, 5, 190, 2), (866, 2674, 5, 190, 2), (871, 2676, 5, 190, 2), (876, 2678, 5, 190, 2), (881, 2680, 5, 190, 2), (886, 2682, 5, 190, 2), (891, 2685, 5, 190, 2), (896, 2688, 5, 190, 2), (901, 2691, 5, 190, 2), (906, 2694, 5, 190, 2), (906, 2697, 0, 0, 2), (906, 2701, 0, …
start 328 [829, 2672, 5, 0, 0, 0, 190] hearts 1
0 [(834, 2672, 5, 190, 1), (839, 2668, 5, 190, 1), (844, 2664, 5, 190, 1), (849, 2660, 5, 190, 1), (854, 2656, 5, 190, 1), (859, 2652, 5, 190, 1), (864, 2648, 5, 190, 1), (869, 2644, 5, 190, 1), (874, 2640, 5, 190, 1), (879, 2636, 5, 190, 2), (884, 2632, 5, 190, 2), ('door', '0x0', '0x8')]
1 [(834, 2672, 5, 190, 0), (839, 2672, 5, 190, 2), (844, 2672, 5, 190, 2), (849, 2672, 5, 190, 2), (854, 2672, 5, 190, 2), (859, 2673, 5, 190, 2), (864, 2674, 5, 190, 2), (869, 2676, 5, 190, 2), (874, 2678, 5, 190, 2), (879, 2680, 5, 190, 2), (884, 2682, 5, 190, 2), (889, 2685, 5, 190, 2), (894, 2688, 5, 190, 2), (899, 2691, 5, 190, 2), (904, 2694, 5, 190, 2), (904, 2697, 0, 0, 2), (905, 2701, 1, …
           5         6         7         
      56789012345678901234567890123456789
 158  11111111111111111111111111111111111
 159  11111111111111111111111111111111111
 160  11111111111111111111111111111111111
 161  11111111111111111111111111.P.......
 162  1.P..................^.............
 163  ...........P..............^........
 164  .^.............T....P..........^...
 165  ......^...T..................P.....
 166  ....P......^.................../...
 167  ....../........DDD..T..............
 168  ......................QQQ.......I..
 169  .......I.............T......#dd....
 170  ...#dd..../T.I#..........#.........
 171  #..........//......I#............#.
{'0x3f': 0, '0x55': 2, '0x4e': 128, '0x4f': 129, '0x50': 130, '0x51': 131, '0x5a': 11, '0x6b': 0, '0xda': 2, '0xe5': 0, '0xdd': 2, '0x9e': 0, '0xa8': 2, '0xa9': 0, '0xaa': 0}
Shell cwd was reset to /w/project
```

</details>

**02:03 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
s=open('/tmp/s/hc52.py').read()
s=s.replace("elif GG[0]=='v':","elif GG[0]=='w': goal=lambda f:(f[:,2]>=int(GG[1:]))\nelif GG=='i': goal=lambda f:(f[:,18]!=0)&(f[:,6]>=200)&((f[:,2]==6)|(f[:,2]==7))\nelif GG[0]=='v':")
s=s.replace("(f[:,2]<4)|(f[:,2]>9)","(f[:,2]<VM)|(f[:,2]>VX)").replace("res=[]\nfor k","VM=int(os.environ.get('VM','4')); VX=int(os.environ.get('VX','9')); res=[]\nfor k")
open('/tmp/s/hc52.py','w').write(s)
E
WI=0.08 TT=80 timeout 100 venv/bin/python hc52.py hc52_c - hc52_w6 w6 60 1 12 9000 | cut -c1-330
```

<details><summary>Result</summary>

```text
314 68 -> 4 [((357, 58, 162, 6, 54, 0), 1), ((358, 59, 162, 6, 54, 0), 1), ((359, 59, 162, 6, 54, 0), 1), ((360, 59, 163, 6, 54, 0), 1)] 5s
315 113 -> 10 [((358, 58, 162, 6, 54, 0), 2), ((359, 58, 162, 6, 54, 0), 2), ((360, 58, 162, 6, 54, 0), 1), ((360, 59, 162, 6, 54, 0), 1), ((361, 59, 162, 6, 54, 0), 2), ((361, 59, 163, 6, 54, 0), 1), ((362, 59, 163, 6, 54, 0), 1)] 7s
316 45 -> 12 [((347, 55, 162, 6, 54, 0), 1), ((348, 55, 162, 6, 54, 0), 1), ((349, 55, 162, 6, 54, 0), 1), ((350, 56, 162, 6, 54, 0), 2), ((351, 56, 161, 6, 54, 0), 1), ((351, 56, 162, 6, 54, 0), 1), ((352, 56, 161, 6, 54, 0), 1), ((352, 56, 162, 6, 54, 0), 1), ((353, 56, 162, 6, 54, 0), 1), ((354, 57, 162, 6, 54, 0), 1), ((355,
317 29 -> 10 [((347, 55, 162, 6, 54, 0), 1), ((348, 55, 162, 6, 54, 0), 1), ((349, 55, 162, 6, 54, 0), 1), ((350, 55, 162, 6, 54, 0), 2), ((350, 56, 162, 6, 54, 0), 2), ((351, 56, 162, 6, 54, 0), 2), ((352, 56, 162, 6, 54, 0), 1)] 7s
318 70 -> 29 [((346, 54, 162, 6, 54, 0), 4), ((346, 55, 162, 6, 54, 0), 1), ((347, 55, 162, 6, 54, 0), 3), ((348, 55, 162, 6, 54, 0), 7), ((349, 55, 162, 6, 54, 0), 1), ((350, 55, 162, 6, 54, 0), 3), ((350, 56, 162, 6, 54, 0), 3), ((351, 56, 162, 6, 54, 0), 7)] 8s
319 17 -> 0 [] 9s
steps 379 n 446 [[1047, 2623, 5, 0, 2, 255, 190], [1016, 2623, 4, 0, 2, 254, 154], [1035, 2623, 4, 0, 2, 255, 158], [1045, 2623, 4, 0, 2, 255, 158], [1034, 2623, 4, 0, 2, 255, 157]]
320 14 -> 0 [] 10s
steps 380 n 937 [[1039, 2623, 5, 0, 2, 2, 190], [1042, 2623, 5, -1, 2, 3, 46], [1041, 2631, 5, 0, 2, 0, 190], [1035, 2631, 5, 0, 2, 0, 190], [1037, 2639, 5, 0, 2, 255, 190]]
Shell cwd was reset to /w/project
```

</details>

**02:03 Runs Bash**

```sh
cd /tmp/s; venv/bin/python merge.py hc52_w hc52_w6 hc45; WI=0 VM=6 VX=7 TT=100 timeout 115 venv/bin/python hc52.py hc52_w - hc52_i i 220 1 14 5000 | cut -c1-330
```

<details><summary>Result</summary>

```text
169
342 6 -> 0 [] 2s
steps 381 n 4 [[1143, 2680, 7, 4, 2, 236, 62], [1141, 2680, 7, 4, 2, 236, 62], [1142, 2680, 7, 4, 2, 236, 62], [1144, 2680, 7, 4, 2, 236, 62]]
343 14 -> 0 [] 2s
steps 382 n 4 [[1146, 2680, 7, 4, 2, 236, 62], [1145, 2681, 7, 4, 2, 236, 62], [1146, 2681, 7, 4, 2, 236, 62], [1144, 2681, 7, 4, 2, 236, 62]]
344 26 -> 0 [] 2s
steps 382 n 10 [[1141, 2683, 7, 4, 2, 236, 62], [1144, 2688, 7, 0, 2, 253, 62], [1145, 2688, 7, 0, 2, 253, 62], [1146, 2683, 7, 4, 2, 236, 62], [1142, 2688, 7, 0, 2, 253, 62]]
345 20 -> 0 [] 2s
steps 383 n 7 [[1145, 2688, 7, 0, 2, 253, 62], [1146, 2682, 7, -2, 2, 5, 62], [1144, 2688, 7, 0, 2, 253, 62], [1146, 2688, 7, 4, 2, 236, 62], [1146, 2680, 7, -2, 2, 7, 62]]
346 18 -> 0 [] 2s
steps 383 n 2 [[1145, 2697, 7, 4, 2, 236, 62], [1146, 2678, 7, 4, 2, 236, 62]]
347 17 -> 0 [] 2s
steps 385 n 2 [[1142, 2683, 7, 4, 2, 236, 62], [1141, 2683, 7, 4, 2, 236, 62]]
348 15 -> 0 [] 2s
steps 386 n 4 [[1145, 2687, 7, 4, 2, 236, 62], [1146, 2687, 7, 4, 2, 236, 62], [1144, 2688, 7, 0, 2, 253, 62], [1146, 2688, 7, 0, 2, 253, 62]]
349 10 -> 0 [] 2s
steps 386 n 2 [[1142, 2687, 7, 4, 2, 236, 62], [1143, 2687, 7, 4, 2, 236, 62]]
350 12 -> 0 [] 2s
steps 387 n 1 [[1146, 2691, 7, 4, 2, 236, 62]]
351 11 -> 0 [] 2s
steps 387 n 1 [[1144, 2691, 7, 4, 2, 236, 62]]
352 3 -> 0 [] 2s
steps 359 n 2 [[945, 2608, 7, 1, 2, 250, 62], [949, 2610, 7, 2, 2, 249, 62]]
353 1 -> 0 [] 2s
steps 359 n 1 [[946, 2610, 7, 2, 2, 249, 62]]
354 1 -> 0 [] 2s
steps 360 n 1 [[950, 2612, 7, 2, 2, 248, 62]]
355 1 -> 0 [] 2s
steps 360 n 1 [[947, 2612, 7, 2, 2, 248, 62]]
357 1 -> 0 [] 2s
steps 387 n 4 [[1143, 2682, 7, -2, 2, 5, 62], [1143, 2680, 7, -2, 2, 7, 62], [1143, 2676, 7, -4, 1, 11, 62], [1143, 2677, 7, -3, 2, 9, 62]]
358 3 -> 0 [] 2s
steps 389 n 5 [[1146, 2680, 7, -2, 2, 7, 62], [1145, 2688, 7, 0, 2, 253, 62], [1146, 2677, 7, -3, 2, 9, 62], [1146, 2682, 7, -2, 2, 5, 62], [1146, 2676, 7, -4, 1, 11, 62]]
359 3 -> 0 [] 2s
steps 389 n 8 [[1142, 2680, 7, -2, 2, 7, 62], [1143, 2677, 7, -3, 2, 9, 62], [1142, 2682, 7, -2, 2, 5, 62], [1143, 2676, 7, -4, 1, 11, 62], [1143, 2680, 7, -2, 2, 7, 62]]
360 3 -> 0 [] 2s
steps 363 n 2 [[958, 2608, 7, 2, 2, 246, 62], [957, 2608, 7, 2, 2, 246, 62]]
361 3 -> 0 [] 2s
steps 363 n 2 [[954, 2608, 7, 2, 2, 246, 62], [955, 2608, 7, 2, 2, 246, 62]]
362 1 -> 0 [] 2s
… 2 more lines
```

</details>

**02:04 Runs Bash**

```sh
cd /tmp/s; sed -i "s/    if g\[2\]>=4: st.append/    if g[2]>=int(os.environ.get('VM','4')): st.append/" hc52.py; WI=0 VM=-2 TT=60 timeout 100 venv/bin/python hc52.py hc19 - hc53_4 w4 60 1 50 9000 | cut -c1-700; WI=0 VM=3 TT=30 timeout 60 venv/bin/python hc52.py hc53_4 - hc53_6 x600 90 1 12 9000 | cut -c1-300
```

<details><summary>Result</summary>

```text
221 291 -> 3 [((242, 26, 173, 4, 40, 0), 1), ((259, 26, 173, 4, 44, 0), 1), ((259, 26, 173, 4, 45, 0), 1)] 16s
242 1 -> 57 [((295, 37, 169, 3, 30, 0), 1), ((295, 37, 169, 3, 32, 0), 1), ((295, 37, 169, 4, 33, 0), 1), ((295, 37, 169, 4, 36, 0), 2), ((295, 37, 169, 4, 37, 0), 2), ((295, 37, 169, 4, 38, 0), 2), ((295, 37, 170, 3, 34, 0), 1), ((295, 37, 170, 4, 35, 0), 1), ((295, 37, 170, 4, 36, 0), 6), ((295, 3
259 2 -> 0 [] 0s
steps 298 n 5 [[552, 2776, 3, 2, 2, 248, 124], [553, 2763, 3, -1, 2, 3, 27], [552, 2786, 3, 2, 2, 246, 126], [553, 2770, 3, 0, 2, 1, 28], [553, 2776, 3, 0, 2, 255, 30]]
Shell cwd was reset to /w/project
```

</details>

**02:04 Runs Bash**

```sh
cd /tmp/s; cat > hc54.py <<'E'
"""hc54.py <in tag> <tag> <steps> <seed>: from the ice to speed 4 on plain floor (counter 47 trick), as many different ways as possible"""
import pickle; from legs import *; from st import snap; import collections
mv,c='/w/lab/new/all.bk2',757; it,tag,N,sd=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); s=snap(mv,[c])[c]; T=time.time(); r=pickle.load(open(f'out/{it}.pkl','rb')); m=min(z[0] for z in r); HP=int(os.environ.get('HP','1'))
A=[mask(q) for q in ('.','L','R','D','DL','DR','B','RB')]; bm=Beam(15000,8,2); rng=np.random.default_rng(sd); st=[]; seen=set()
for z in r:
    if z[0]!=m: continue
    F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]; k=tuple(feat()[:9].tolist())
    if k not in seen: seen.add(k); st.append((csave(),tuple(z[1])))
goal=lambda f:(f[:,2]>=4)
prune=lambda f:(f[:,12]<HP)|(f[:,10]!=0)|(f[:,4]==15)|(f[:,0]<385)|(f[:,1]>2900)|(f[:,1]<2600)
b=lambda f:(((((f[:,1]-2600).astype(np.int64)*256+(f[:,0]-380))*32+(f[:,3]+16))*16+np.clip(f[:,2]+4,0,15))*256+f[:,6]*2+(f[:,18]!=0))*2+(f[:,4]==3); b.cap=1
r1=bm.run(s,A,lambda f:rng.random(len(f))*3+f[:,0]*0.02,goal,maxsteps=N,k=1,width=15000,prune=prune,bucket=b,collect=6000,linger=25,starts=st,tmax=90) or []; r1.sort(key=lambda z:len(z[0]))
C=collections.Counter((len(q),int(f[0]),int(f[1]),int(f[2]),int(f[6]),int(f[18])) for q,f in r1); print(m,len(st),'->',len(r1),len(C),sorted(C.items())[:24],f'{time.time()-T:.0f}s')
pickle.dump([(len(q),tuple(q),f[:28].tolist()) for q,f in r1],open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 115 venv/bin/python hc54.py hc19 hc54 60 0
```

<details><summary>Result</summary>

```text
221 114 -> 52 35 [((232, 426, 2768, 4, 44, 0), 1), ((232, 426, 2768, 4, 45, 0), 3), ((233, 426, 2768, 4, 44, 0), 1), ((233, 426, 2768, 4, 45, 0), 3), ((234, 426, 2768, 4, 43, 0), 3), ((234, 426, 2768, 4, 44, 0), 1), ((235, 426, 2768, 4, 44, 0), 1), ((235, 426, 2768, 4, 45, 0), 3), ((236, 432, 2736, 4, 46, 0), 1), ((237, 432, 2736, 4, 46, 0), 1), ((238, 426, 2768, 4, 41, 0), 2), ((238, 426, 2768, 4…
Shell cwd was reset to /w/project
```

</details>

**02:05 Opus**

Now I have many different starts at speed 4, some from frame 232 on. With these I'll run the chain again: climb, `$01` zone, back onto ice.

**02:05 Runs Bash**

```sh
cd /tmp/s; cat > chain.sh <<'E'
#!/bin/bash
# chain.sh <seed>: all stages outside the Hall
sd=$1; P=venv/bin/python
WI=0 VM=3 TT=60 timeout 100 $P hc52.py hc54 - ch${sd}_6 x600 90 $sd 6 9000 | cut -c1-160 | tail -4
WI=0.05 VM=3 TT=60 timeout 100 $P hc52.py ch${sd}_6 - ch${sd}_7 x760 80 $sd 6 9000 | cut -c1-160 | tail -4
WI=0.08 VM=4 TT=90 timeout 130 $P hc52.py ch${sd}_7 - ch${sd}_w w6 70 $sd 8 9000 | cut -c1-200 | tail -30
WI=0 VM=6 VX=7 TT=200 timeout 250 $P hc52.py ch${sd}_w - ch${sd}_i i 220 $sd 10 6000 | cut -c1-260 | grep -v "> 0" | grep "\->"
echo end
E
chmod +x chain.sh; for sd in 1 2 3; do (timeout 900 ./chain.sh $sd > chain$sd.txt 2>&1 &); done; sleep 115; cat chain1.txt chain2.txt chain3.txt | cut -c1-200; timeout 10 /w/project/shared/bin/team read | tail -30
```

<details><summary>Result</summary>

```text
243 2 -> 24 [((293, 37, 169, 2, 26, 0), 1), ((293, 37, 169, 3, 27, 0), 1), ((293, 37, 169, 3, 28, 0), 3), ((293, 37, 169, 3, 29, 0), 3), ((293, 37, 169, 3, 30, 
245 1 -> 2136 [((286, 37, 165, 4, 36, 0), 1), ((286, 37, 165, 4, 37, 0), 1), ((286, 37, 165, 5, 46, 0), 1), ((286, 37, 166, 4, 36, 0), 3), ((286, 37, 166, 4, 37
246 7 -> 0 [] 8s
steps 286 n 7 [[553, 2757, 3, 2, 2, 248, 121], [553, 2789, 3, 3, 2, 245, 122], [554, 2757, 4, 2, 2, 248, 158], [554, 2770, 3, 0, 2, 0, 28], [554, 2778, 4, 2, 2,
279 101 -> 3611 [((312, 47, 166, 3, 42, 0), 1), ((312, 47, 166, 4, 38, 0), 3), ((312, 47, 166, 4, 41, 0), 2), ((312, 47, 166, 4, 43, 0), 2), ((312, 47, 166, 4, 
243 2 -> 3 [((293, 37, 170, 3, 28, 0), 1), ((293, 37, 170, 3, 29, 0), 1), ((293, 37, 170, 3, 30, 0), 1)] 6s
245 1 -> 775 [((286, 37, 174, 4, 36, 0), 1), ((286, 37, 174, 4, 37, 0), 1), ((286, 37, 174, 4, 38, 0), 1), ((286, 37, 175, 4, 36, 0), 1), ((286, 37, 175, 4, 37,
246 7 -> 0 [] 6s
steps 286 n 5 [[554, 2771, 3, 1, 2, 251, 126], [553, 2784, 3, 2, 2, 247, 121], [553, 2757, 3, 2, 2, 248, 126], [554, 2780, 3, 2, 2, 249, 125], [553, 2774, 3, 2,
278 17 -> 948 [((314, 47, 176, 4, 44, 0), 1), ((314, 47, 176, 4, 45, 0), 1), ((314, 47, 176, 5, 46, 0), 2), ((314, 47, 177, 4, 36, 0), 1), ((314, 47, 177, 4, 37
314 13 -> 0 [] 5s
steps 327 n 6 [[809, 2818, 4, 0, 2, 253, 38], [808, 2825, 4, 1, 2, 251, 36], [810, 2818, 4, 0, 2, 253, 38], [810, 2811, 4, 0, 2, 255, 38], [809, 2825, 4, 1, 2, 251, 35]]
315 28 -> 0 [] 5s
steps 328 n 12 [[809, 2798, 4, 0, 2, 254, 38], [810, 2811, 4, 0, 2, 255, 38], [809, 2804, 4, 0, 2, 0, 38], [809, 2818, 4, 0, 2, 253, 38], [810, 2818, 4, 0, 2, 253, 38]]
316 13 -> 0 [] 5s
steps 328 n 1 [[807, 2825, 4, 1, 2, 251, 38]]
317 30 -> 0 [] 5s
steps 330 n 11 [[808, 2798, 4, 0, 2, 254, 35], [808, 2804, 4, 0, 2, 0, 38], [808, 2811, 4, 0, 2, 254, 38], [809, 2818, 4, 0, 2, 252, 38], [808, 2826, 4, 1, 2, 250, 38]]
318 40 -> 0 [] 5s
steps 331 n 9 [[810, 2804, 4, 0, 2, 0, 38], [809, 2818, 4, 0, 2, 252, 38], [809, 2826, 4, 1, 2, 250, 38], [810, 2818, 4, 0, 2, 252, 35], [810, 2811, 4, 0, 2, 252, 36]]
319 15 -> 0 [] 6s
steps 332 n 10 [[808, 2799, 4, 0, 2, 254, 37], [810, 2799, 4, 0, 2, 254, 37], [810, 2804, 4, 0, 2, 1, 38], [810, 2811, 4, 0, 2, 255, 38], [810, 2825, 4, 1, 2, 251, 38]]
320 16 -> 0 [] 6s
steps 333 n 5 [[808, 2798, 4, 0, 2, 254, 38], [808, 2804, 4, 0, 2, 0, 38], [808, 2826, 4, 1, 2, 250, 36], [808, 2811, 4, 0, 2, 254, 38], [808, 2818, 4, 0, 2, 252, 38]]
321 5 -> 0 [] 6s
steps 333 n 1 [[807, 2851, 4, 3, 2, 243, 38]]
326 51 -> 0 [] 6s
steps 339 n 5 [[810, 2815, 4, 2, 2, 249, 38], [810, 2805, 4, 1, 2, 251, 38], [809, 2826, 4, 2, 2, 247, 38], [809, 2805, 4, 1, 2, 251, 38], [810, 2826, 4, 2, 2, 247, 38]]
327 50 -> 0 [] 6s
steps 397 n 31 [[1047, 2850, 5, 2, 2, 249, 46], [1046, 2850, 5, 2, 2, 249, 46], [1044, 2850, 5, 2, 2, 249, 46], [1048, 2850, 5, 2, 2, 249, 46], [1050, 2854, 5, 2, 2, 248, 46]]
328 72 -> 0 [] 6s
steps 398 n 32 [[1065, 2876, 5, -4, 1, 9, 46], [1066, 2874, 5, -2, 2, 8, 46], [1064, 2880, 5, 0, 0, 0, 46], [1065, 2876, 4, -2, 2, 6, 38], [1056, 2878, 4, -2, 2, 7, 38]]
329 37 -> 0 [] 6s
steps 342 n 14 [[810, 2798, 4, 0, 2, 254, 38], [809, 2798, 4, 0, 2, 254, 38], [810, 2804, 4, 0, 2, 0, 38], [810, 2811, 4, 0, 2, 254, 44], [809, 2811, 4, 0, 2, 254, 38]]
330 12 -> 0 [] 6s
steps 343 n 3 [[811, 2818, 5, 0, 2, 253, 46], [811, 2825, 5, 1, 2, 251, 46], [810, 2825, 4, 1, 2, 251, 31]]
end
242 2 -> 911 [((284, 37, 168, 3, 30, 0), 1), ((284, 37, 168, 3, 32, 0), 1), ((284, 37, 168, 3, 3
… 4 more lines
```

</details>

**02:07 Runs Bash**

```sh
sleep 100; cd /tmp/s; tail -n +5 chain1.txt | cut -c1-230; echo ======; tail -n +5 chain3.txt | cut -c1-230
```

<details><summary>Result</summary>

```text
279 101 -> 3611 [((312, 47, 166, 3, 42, 0), 1), ((312, 47, 166, 4, 38, 0), 3), ((312, 47, 166, 4, 41, 0), 2), ((312, 47, 166, 4, 43, 0), 2), ((312, 47, 166, 4, 
312 115 -> 13 [((354, 58, 161, 6, 54, 0), 1), ((355, 58, 161, 6, 54, 0), 1), ((355, 58, 162, 6, 54, 0), 1), ((356, 58, 162, 6, 54, 0), 2), ((357, 59, 162, 6, 54, 0), 3), ((358, 59, 162, 6, 54, 0), 3),
313 88 -> 0 [] 27s
steps 383 n 883 [[1074, 2623, 5, 0, 2, 252, 190], [1075, 2623, 5, 0, 2, 253, 46], [1070, 2623, 5, 0, 2, 252, 190], [1066, 2623, 5, 0, 2, 255, 46], [1064, 2623, 4, 0, 2, 252, 156]]
314 74 -> 0 [] 29s
steps 384 n 811 [[1076, 2623, 5, 0, 2, 254, 46], [1073, 2623, 5, 0, 2, 252, 190], [1074, 2623, 5, 0, 2, 252, 190], [1059, 2623, 4, 0, 2, 0, 37], [1054, 2623, 4, 0, 2, 252, 158]]
315 176 -> 27 [((343, 54, 162, 6, 54, 0), 3), ((344, 55, 162, 6, 54, 0), 1), ((345, 55, 162, 6, 54, 0), 7), ((346, 55, 162, 6, 54, 0), 4), ((347, 55, 162, 6, 54, 0), 3), ((348, 55, 162, 6, 54, 0), 2),
316 140 -> 2 [((346, 55, 162, 6, 54, 0), 1), ((349, 56, 162, 6, 54, 0), 1)] 31s
317 137 -> 0 [] 35s
steps 387 n 1417 [[1072, 2623, 5, 0, 2, 255, 46], [1042, 2623, 4, 0, 2, 0, 37], [1058, 2623, 4, 0, 2, 255, 38], [1083, 2627, 5, 2, 2, 249, 190], [1064, 2623, 4, 0, 2, 255, 37]]
318 154 -> 0 [] 39s
steps 388 n 1371 [[1050, 2623, 5, 0, 2, 253, 46], [1071, 2623, 4, 0, 2, 252, 33], [1087, 2623, 4, 0, 2, 252, 38], [1086, 2623, 4, 0, 2, 252, 44], [1068, 2623, 4, 0, 2, 252, 38]]
319 58 -> 0 [] 42s
steps 389 n 1113 [[1058, 2623, 5, 0, 2, 253, 46], [1059, 2623, 5, 0, 2, 253, 46], [1048, 2623, 4, 0, 2, 253, 36], [1087, 2629, 5, 2, 2, 248, 190], [1057, 2623, 4, 0, 2, 253, 36]]
320 97 -> 0 [] 43s
steps 390 n 632 [[1085, 2623, 5, 0, 2, 253, 46], [1084, 2623, 5, 0, 2, 253, 46], [1073, 2623, 4, 0, 2, 253, 38], [1077, 2623, 4, 0, 2, 253, 37], [1074, 2623, 4, 0, 2, 253, 38]]
321 11 -> 0 [] 43s
steps 357 n 3 [[904, 2704, 4, 0, 0, 0, 38], [905, 2704, 4, 0, 0, 0, 35], [906, 2704, 4, 0, 0, 0, 37]]
325 57 -> 14 [((367, 58, 162, 6, 54, 0), 2), ((368, 58, 162, 6, 54, 0), 2), ((369, 58, 162, 6, 54, 0), 2), ((370, 58, 162, 6, 54, 0), 1), ((370, 59, 162, 6, 54, 0), 2), ((371, 59, 162, 6, 54, 0), 2), 
326 149 -> 5 [((368, 58, 162, 6, 54, 0), 1), ((369, 58, 162, 6, 54, 0), 1), ((370, 58, 162, 6, 54, 0), 1), ((371, 59, 162, 6, 54, 0), 1), ((372, 59, 162, 6, 54, 0), 1)] 44s
327 222 -> 5 [((367, 57, 162, 6, 54, 0), 1), ((368, 58, 162, 6, 54, 0), 1), ((369, 58, 162, 6, 54, 0), 1), ((370, 58, 162, 6, 54, 0), 1), ((371, 58, 162, 6, 54, 0), 1)] 45s
328 141 -> 0 [] 47s
steps 398 n 530 [[1067, 2631, 5, 0, 2, 254, 46], [1067, 2639, 5, 0, 2, 252, 46], [1050, 2631, 4, 0, 2, 253, 36], [1054, 2639, 4, 0, 2, 252, 38], [1052, 2632, 4, 1, 2, 251, 158]]
329 150 -> 0 [] 48s
steps 399 n 548 [[1071, 2631, 5, 0, 2, 252, 46], [1054, 2633, 4, 1, 2, 250, 156], [1052, 2633, 4, 1, 2, 250, 157], [1047, 2633, 4, 1, 2, 250, 158], [1063, 2633, 4, 1, 2, 250, 156]]
330 40 -> 0 [] 48s
steps 400 n 34 [[1050, 2880, 5, 0, 1, 8, 46], [1065, 2874, 4, -2, 2, 8, 36], [1051, 2880, 5, 0, 1, 8, 46], [1052, 2880, 5, 0, 1, 8, 46], [1053, 2880, 5, 0, 0, 0, 46]]
331 3 -> 0 [] 48s
steps 342 n 1 [[803, 2837, 4, 3, 2, 245, 36]]
end
======
278 31 -> 3882 [((311, 47, 166, 4, 156, 1), 1), ((311, 47, 166, 4, 157, 1), 1), ((311, 47, 166, 4, 158, 1), 3), ((311, 47, 166, 4, 185, 1), 1), ((311, 47, 166, 
311 58 -> 0 [] 34s
steps 381 n 1406 [[1055, 2623, 4, 0, 2, 255, 38], [1056, 2623, 4, 0, 2, 255, 36], [1067, 2627, 5, 2, 2, 249, 46], [1063, 2639, 5, 2, 2, 247, 46], [1054, 2623, 4, 0,
… 19 more lines
```

</details>

**02:10 Runs Bash**

```sh
cd /tmp/s; sed -n 16,23p f/ext.cpp | cut -c1-420; cat > hc55.py <<'E'
"""hc55.py <in tags,comma> <tag> <steps> <seed> <sec> <width>: from the many states at x~760 (speed 3-5): ice 4277 at x 800-812 with speed 4, full jump over door and spike, speed 5 at the top -> 6, 7 with the ice effect ON"""
import pickle; from legs import *; from st import snap; import collections
mv,c='/w/lab/new/all.bk2',757; its,tag,N,sd,sec,WD=sys.argv[1].split(','),sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]); s=snap(mv,[c])[c]; T=time.time(); r=[]
for it in its: r+=pickle.load(open(f'out/{it}.pkl','rb'))
A=[mask(q) for q in ('R','RB','.','L','B')]; bm=Beam(WD,5,2,extra=(0x0a,0x0a,0x0a,0x0a)); rng=np.random.default_rng(sd); st=[]; seen=set()
for z in r:
    f=z[2]
    if f[1]>2720 or f[2]<3: continue
    if z[1] in seen: continue
    seen.add(z[1]); F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]; st.append((csave(),tuple(z[1]),len(z[1])))
print(len(st),'starts',f'{time.time()-T:.0f}s',flush=True); fr=feat(); EX=[i for i in range(28,36) if fr[i]==int(fram[0x0a])]; print('extra at',EX,int(fram[0x0a]))
E0=EX[-1]
goal=lambda f:(f[:,2]>=6)&(f[:,18]!=0)
x=lambda f:f[:,0]
prune=lambda f:(f[:,12]<1)|(f[:,10]!=0)|(f[:,4]==15)|(f[:,2]<3)|((x(f)>850)&(f[:,18]==0))|((x(f)>850)&(f[:,1]>2660))|(x(f)>1140)
b=lambda f:(((((f[:,1]&4095).astype(np.int64)*4096+(f[:,0]&4095))*32+(f[:,3]+16))*16+np.clip(f[:,2],0,15))*2+(f[:,18]!=0))*64+(f[:,E0]&63); b.cap=1; res=[]
for k in sorted({z[2] for z in st}):
    ss=[(a,q) for a,q,n in st if n==k][:WD]
    r1=bm.run(s,A,lambda f:rng.random(len(f))*3-(f[:,18]!=0)*np.maximum(0,f[:,1]-2607)*0.01+(f[:,18]!=0)*2,goal,maxsteps=N,k=1,width=WD,prune=prune,bucket=b,collect=4000,linger=20,starts=ss,tmax=sec) or []; r1.sort(key=lambda z:len(z[0]))
    C=collections.Counter((len(q),int(f[0]),int(f[1]),int(f[2]),int(f[6]),int(f[18])) for q,f in r1); print(k,len(ss),'->',len(r1),sorted(C.items())[:8],f'{time.time()-T:.0f}s','' if r1 else ('steps',bm.t,'n',bm.n,[bm.front[i][:7].tolist() for i in range(min(4,len(bm.front)))] if hasattr(bm,'front') and bm.front is not None and len(bm.front) else ''),flush=True); res+=[(len(q),tuple(q),f[:28].toli…
    if time.time()-T>float(os.environ.get('TT','100')): break
res.sort(key=lambda z:z[0]); pickle.dump(res,open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 118 venv/bin/python hc55.py ch1_7,ch3_7 hc55 70 0 20 9000 | cut -c1-420
```

<details><summary>Result</summary>

```text
  u32 h = 1, k = 7; static const u8 key[] = {0x6e,0x6f,0x70,0x71,0x9b,0x9c,0x9d,0x9e,0x7f,0x81,0x74,0x75,0x82,0x80,0x73,0xf2,0x88,0x62,0x6c,0x6d,0x8a,0x8b,0x89,0x02,0x04,0x06,0x08,0x0a,0xc6,0x84,0xc3,0x5e,0x65,0x60};
  for (u8 a : key) h = mix(h, R[a]), k = mix(k ^ 0x1234567, R[a] * 257u); for (int a = 0x0c; a < 0x34; a += 2) k = mix(k, R[a]);
  f[16] = h; f[17] = k; f[18] = R[0xf2]; f[19] = (s8)R[0x80]; f[20] = R[0x62]; f[21] = R[0x5e]; f[22] = R[0x12d]; f[23] = sg16(0x9b); f[24] = sg16(0x9d); f[25] = R[0x60]; f[26] = S.lagged; f[27] = dead;
  int w = R[0x93]; auto tile0 = [&](int px, int py) { int col = px >> 4, row = py >> 4; return (int)R[(0x3000 + (row & 0xff) * w + (row >= 4096 / 16 ? 0 : 0) + col) & 0xffff]; };
  auto tl = [&](int px, int py) { int col = px >> 4, row = py >> 4; if (row >= 0) row &= 255; return (int)R[(0x3000 + row * w + col) & 0xffff]; };
  f[28] = R[0x400 + tl(f[0] + 16, f[1] + 16)]; f[29] = tl(f[0] + 15, f[1] + 31); { auto so = [&](int a, int b) { return R[0x400 + tl(f[0] + a, f[1] + b)] == 2; }; f[30] = (so(3, 24) || so(3, 40) || so(3, 6)) | (so(29, 24) || so(29, 40) || so(29, 6)) << 1; } { int v = (s8)R[0x7f]; if (v < 0) v = -v; f[31] = v < 4 ? R[2 + 2 * v] : 0; f[32] = R[4]; f[33] = R[6]; f[34] = R[8]; f[35] = R[0xf0]; }
}
API void c_expand(const u8 *parent, const u16 *acts, int n, int k, int32_t *feat) { for (int i = 0; i < n; i++) { c_load(parent); for (int j = 0; j < k; j++) f_frame(acts[i]); c_feat(feat + i * NF); dead = 0; } }
Traceback (most recent call last):
  File "/tmp/s/hc55.py", line 12, in <module>
    E0=EX[-1]
       ~~^^^^
IndexError: list index out of range
6136 starts 43s
extra at [] 32
Shell cwd was reset to /w/project
```

</details>

**02:10 Runs Bash**

```sh
cd /tmp/s; ls f/; cat f/*.sh 2>/dev/null | head; grep -n "g++\|clang" /w/project/shared/tools/setup.sh /w/project/shared/tools/engine/* 2>/dev/null | head -5
```

<details><summary>Result</summary>

```text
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
/w/project/shared/tools/setup.sh:3:# Needs g++, gcc, xz, python3; the ROM stays where it is (/w/lab/new/addams-snes.sfc).
/w/project/shared/tools/setup.sh:8:(cd $D/f && g++ -O3 -march=native -shared -fPIC -fvisibility=hidden -o libfast.so ext.cpp) & bash "$H"/judge/build.sh $D/j; wait
Shell cwd was reset to /w/project
```

</details>

**02:10 Runs Bash**

```sh
cd /tmp/s/f; sed 's/f\[31\] = v < 4 ? R\[2 + 2 \* v\] : 0;/f[31] = v < 5 ? R[2 + 2 * v] : 0;/' ext.cpp > ext_ov.cpp; diff ext.cpp ext_ov.cpp | wc -l; timeout 110 g++ -O3 -march=native -shared -fPIC -fvisibility=hidden -o libov.so ext_ov.cpp; cd ..; sed -i -e "s/^print(len(st),'starts'.*/print(len(st),'starts',f'{time.time()-T:.0f}s',flush=True); E0=31/" -e '/^E0=EX/d' -e 's/^    if f\[1\]>2720/   …
```

<details><summary>Result</summary>

```text
4
Command did not complete within its 120s timeout and was moved to the background (ID: bj4cnb7v0). Output is being written to: /tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/bj4cnb7v0.output. You will be notified when it completes. If it is still running after 30m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy wh…
Session cwd remains /w/project; directory changes made by the backgrounded command do not apply to subsequent commands.
```

</details>

**02:13 Runs Bash**

```sh
cd /tmp/s; venv/bin/python merge.py w_all hc52_w ch1_w ch2_w ch3_w; cat > hc56.py <<'E'
import pickle,sys; from legs import *; from st import snap; import collections
s=snap('/w/lab/new/all.bk2',[757])[757]; r=pickle.load(open('out/w_all.pkl','rb')); C=collections.Counter(); E=collections.Counter()
for z in r:
    F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]; ln=len(z[1])
    for t in range(80):
        F.f_frame(mask('R')); g=feat()
        if fram[0x89]: E['door']+=1; break
        if g[2]<4: E[('stop',int(g[0]),int(g[1]))]+=1; break
        if g[4]==0: C[(int(g[1]),int(g[0]),int(g[2]),int(g[18]))]+=1; break
print(sorted(C.items())); print(E.most_common(12)); sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python hc56.py
```

<details><summary>Result</summary>

```text
314
[((2688, 1108, 7, 0), 1), ((2688, 1109, 7, 0), 1), ((2688, 1111, 7, 0), 1), ((2688, 1112, 7, 0), 1), ((2688, 1114, 7, 0), 2), ((2688, 1115, 7, 0), 4), ((2688, 1116, 7, 0), 4), ((2688, 1117, 7, 0), 1), ((2688, 1118, 7, 0), 4), ((2688, 1119, 7, 0), 3), ((2688, 1121, 7, 0), 4), ((2688, 1122, 7, 0), 6), ((2688, 1123, 7, 0), 5), ((2688, 1124, 7, 0), 3), ((2688, 1125, 7, 0), 3), ((2688, 1126, 7, 0), 5)]
[('door', 92), (('stop', 1143, 2699), 5), (('stop', 1203, 2667), 4), (('stop', 1146, 2687), 4), (('stop', 1145, 2687), 4), (('stop', 1142, 2703), 4), (('stop', 1142, 2687), 3), (('stop', 1143, 2687), 3), (('stop', 1144, 2687), 3), (('stop', 1140, 2683), 3), (('stop', 1141, 2683), 3), (('stop', 1210, 2667), 3)]
Shell cwd was reset to /w/project
```

</details>

### 02:12 To Opus

```text
<task-notification>
<task-id>bj4cnb7v0</task-id>
<tool-use-id>toolu_01AopaAxEyxg4NH5iDCFa9ZS</tool-use-id>
<output-file>/tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/bj4cnb7v0.output</output-file>
<status>completed</status>
<summary>Background command "cd /tmp/s/f; sed 's/f\[31\] = v &lt; 4 ? R\[2 + 2 \* v\] : 0;/f[31] = v &lt; 5 ? R[2 + 2 * v] : 0;/' ext.cpp &gt; ext_ov.cpp; diff ext.cpp ext_ov.cpp | wc -l; timeout 110 g++ -O3 -march=native -shared -fPIC -fvisibility=hidden -o libov.so ext_ov.cpp; cd ..; sed -i -e "s/^print(len(st),'starts'.*/print(len(st),'starts',f'{time.time()-T:.0f}s',flush=True); E0=31/" -e '/^…
</task-notification>
```

**02:13 Opus**

The landing points are known now: only a few pixels are missing on the way to the next ice. Meanwhile the other search is done, so I'll look at its result.

**02:13 Runs Bash**

```sh
cat /tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/bj4cnb7v0.output | cut -c1-420 | head -40; date; timeout 10 /w/project/shared/bin/team read | tail -30
```

<details><summary>Result</summary>

```text
4
2150 starts 18s
311 18 -> 0 [] 38s ('steps', 361, 'n', 7105, [[926, 2607, 4, 0, 2, 252, 158], [919, 2607, 3, 0, 2, 252, 126], [914, 2608, 3, 1, 2, 251, 125], [924, 2607, 4, 0, 2, 252, 156]])
312 109 -> 0 [] 59s ('steps', 354, 'n', 7968, [[916, 2607, 4, 0, 2, 252, 158], [886, 2607, 3, 0, 2, 0, 124], [927, 2607, 4, 0, 2, 252, 151], [895, 2607, 3, 0, 2, 0, 126]])
313 148 -> 0 [] 79s ('steps', 352, 'n', 8508, [[889, 2607, 3, -1, 2, 3, 123], [898, 2607, 3, 0, 2, 0, 126], [896, 2607, 4, 0, 2, 1, 158], [894, 2607, 3, 0, 2, 1, 126]])
314 127 -> 0 [] 99s ('steps', 354, 'n', 9000, [[911, 2607, 3, 0, 2, 253, 126], [892, 2607, 4, 0, 2, 2, 156], [884, 2607, 3, 0, 2, 1, 126], [892, 2607, 3, -1, 2, 3, 139]])

[exited with code 0]
Sat Dec 26 19:13:19 MST 2026
nothing new
```

</details>

**02:13 Opus thinks**

> He's nearly in position: at the right height with the ice effect on, he only needs speed 5 at that moment. I'm letting the search run longer with a more specific target.

**02:13 Runs Bash**

```sh
cd /tmp/s; sed -i -e 's/|(x(f)>1140)/|(x(f)>1000)|((x(f)>850)\&(f[:,2]<4))/' -e 's/^    if z\[1\] in seen: continue/    if z[1] in seen or (KS and len(z[1]) not in KS): continue/' -e "s/^A=\[/KS=[int(k) for k in os.environ.get('KS','').split(',') if k]\nA=[/" -e 's/rng.random(len(f))\*3-/rng.random(len(f))*3-(f[:,2]==4)*f[:,E0]*0.06+(f[:,2]>=5)*2-/' hc55.py; i=0; for ks in 311,315 312,316,320 313,…
Progress outside the Hall (frames after control 757, all real input, cap 2, in the fast engine):
- 232: speed 4 on plain floor; ~312 speed 5; 342: jump into the $01 rows -> speed 6; 343: 7; up to 9 reached later. So the overspeed chain works from the first room of the run.
- The counter there is only the plain one (62), because he left the ice. For 254 I need speed 7 with $F2 = 1. Two ways: (a) touch an ice block at 6 or 7: fails by 4 px of landing place so far; (b) full jump from the topmost ice (index 4277) at x 800-808 with speed 4, over the touch door (165,55) and the spike (166,56), and 5 -> 6 -> 7 at the top. He is already there with speed 4 and $F2 = 1 at the…
How far is d.2? If your ice exit there gives +123 first, tell me the exact counter and what he holds on the door frame, then I aim for the same numbers here.
E
```

**02:13 Runs Bash**

```sh
cd /tmp/s; cat > jh.py <<'E'
"""jump arcs: height over time for every hold length, from speed 7 on the plain tile 4319 (y 2688)"""
import pickle; from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; r=pickle.load(open('out/w_all.pkl','rb'))
best=None
for z in r:
    F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]
    for t in range(80):
        F.f_frame(mask('R')); g=feat()
        if fram[0x89] or g[2]<4: break
        if g[4]==0:
            if g[1]==2688 and (best is None or g[0]<best[0]): best=(int(g[0]),z,t+1)
            break
x,z,t=best; F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in list(z[1])+[mask('R')]*t]; b=csave(); print('lands',feat()[:7].tolist(),'frame',len(z[1])+t)
for w in (0,1):
  for h in range(1,12):
    cload(b); F.f_dead(); o=[]
    for i in range(34):
        F.f_frame(mask('R') if i<w or i>=w+h else mask('RB')); g=feat(); o.append((int(g[0]),int(g[1])-2688,int(g[2])))
        if fram[0x89]: o.append('door'); break
        if g[2]<4: o.append('stop'); break
        if fram[0xf2]: o.append(('ICE',int(fram[0x82]))); break
    print(w,h,' '.join(f'{a[0]}:{a[1]}' if isinstance(a,tuple) and len(a)==3 else str(a) for a in o[4:]))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python jh.py | cut -c1-420
```

<details><summary>Result</summary>

```text
sent as 35
```

</details>

<details><summary>Result</summary>

```text
lands [1108, 2688, 7, 0, 0, 0, 62] frame 394
0 1 1143:-7 1143:-8 stop
0 2 1143:-10 1143:-12 stop
0 3 1143:-13 1143:-15 stop
0 4 1143:-15 1143:-18 stop
[7 lines of game data left out]
1 1 1143:-6 1143:-7 stop
1 2 1143:-8 1143:-10 stop
1 3 1143:-11 1143:-13 stop
1 4 1143:-12 1143:-15 stop
1 5 1143:-12 1143:-16 stop
1 6 1143:-12 1143:-16 stop
1 7 1143:-12 1143:-16 stop
1 8 1143:-12 1143:-16 stop
1 9 1143:-12 1143:-16 stop
1 10 1143:-12 1143:-16 stop
1 11 1143:-12 1143:-16 stop
Shell cwd was reset to /w/project
```

</details>

**02:13 Opus**

A jump held for 5 frames lands right on the next ice block at speed 7. I'll check what the counter does there.

**02:13 Runs Bash**

```sh
cd /tmp/s; cat hc57_*.txt | tail -12 | cut -c1-300; cat > hc58.py <<'E'
import pickle; from legs import *; from st import snap; import collections
s=snap('/w/lab/new/all.bk2',[757])[757]; r=pickle.load(open('out/w_all.pkl','rb')); C=collections.Counter(); out=[]; shown=0
for z in r:
    F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]; ok=False; t0=0
    for t in range(80):
        F.f_frame(mask('R')); g=feat()
        if fram[0x89] or g[2]<4: break
        if g[4]==0: ok=g[1]==2688; t0=t+1; break
    if not ok: continue
    b=csave(); x0=int(g[0])
    for h in range(4,9):
        cload(b); F.f_dead(); o=[]; q=[mask('RB')]*h+[mask('R')]*45
        for i,a in enumerate(q):
            F.f_frame(a); g=feat(); o.append((int(g[0]),int(g[1]),int(g[2]),int(g[6]),int(g[18]),int(g[4])))
            if fram[0x89] or g[2]<4: break
        k=[i for i,a in enumerate(o) if a[4]]
        if k: 
            i=k[0]; C[(x0,h,o[i][2],o[i][3],max(a[3] for a in o[i:]),o[i][0])]+=1
            if shown<4: shown+=1; print(x0,h,o[i-2:i+6])
            if any(a[2]>=6 and a[4] and a[3]>200 for a in o[i:]): j=next(j for j in range(i,len(o)) if o[j][2]>=6 and o[j][4] and o[j][3]>200); qq=list(z[1])+[mask('R')]*t0+q[:j+1]; out.append((len(qq),tuple(qq),o[j]))
print(sorted(C.items())[:40]); out.sort(key=lambda a:a[0]); print(len(out),[(o[0],o[2]) for o in out[:10]]); pickle.dump(out,open('out/hc58.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python hc58.py
```

<details><summary>Result</summary>

```text
1111 5 [(1307, 2666, 7, 62, 0, 2), (1314, 2669, 7, 62, 0, 2), (1321, 2672, 7, 0, 1, 0), (1328, 2672, 7, 0, 1, 0), (1335, 2672, 7, 62, 0, 0), (1342, 2672, 7, 62, 0, 0), (1349, 2672, 7, 62, 0, 0), (1356, 2672, 7, 62, 0, 2)]
1111 7 [(1391, 2680, 7, 62, 0, 2), (1398, 2684, 7, 62, 0, 2), (1405, 2688, 7, 0, 1, 0), (1412, 2688, 7, 0, 1, 0), (1419, 2688, 7, 0, 1, 0), (1426, 2688, 7, 0, 1, 0), (1433, 2688, 7, 62, 0, 0), (1440, 2688, 7, 62, 0, 0)]
1108 5 [(1304, 2666, 7, 62, 0, 2), (1311, 2669, 7, 62, 0, 2), (1318, 2672, 7, 0, 1, 0), (1325, 2672, 7, 0, 1, 0), (1332, 2672, 7, 0, 1, 0), (1339, 2672, 7, 62, 0, 0), (1346, 2672, 7, 62, 0, 0), (1353, 2672, 7, 62, 0, 2)]
1108 8 [(1416, 2680, 7, 62, 0, 2), (1423, 2684, 7, 62, 0, 2), (1430, 2688, 7, 0, 1, 0), (1437, 2688, 7, 62, 0, 0), (1444, 2688, 7, 62, 0, 0), (1451, 2688, 7, 62, 0, 2), (1458, 2688, 7, 62, 0, 2), (1465, 2688, 7, 62, 0, 2)]
[((1108, 5, 7, 0, 62, 1318), 1), ((1108, 8, 7, 0, 62, 1430), 1), ((1109, 5, 7, 0, 62, 1319), 1), ((1109, 7, 7, 0, 62, 1403), 1), ((1111, 5, 7, 0, 62, 1321), 1), ((1111, 7, 7, 0, 62, 1405), 1)]
0 []
Shell cwd was reset to /w/project
```

</details>

**02:14 Opus**

Interesting: at speed 7 the counter doesn't become 254 but 0, because of an 8-bit overflow. Only speed 6 gives 222. I need to see what decides the direction of the skid.

**02:14 Runs Bash**

```sh
cd /tmp/s; grep -n "ST[AZXY] \$80\b" dis.txt | cut -c1-60; sed -n 7090,7107p dis.txt | cut -c1-50; echo; sed -n 7318,7340p dis.txt | cut -c1-50; grep -n "^00c690" dis.txt
```

<details><summary>Result</summary>

```text
[45 lines of game data left out]

; <- ca63 ca66 cafd
[2 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**02:14 Runs Bash**

```sh
cd /tmp/s; sed -n 7205,7317p dis.txt | cut -c8-34 | paste - - - - | head -30
```

<details><summary>Result</summary>

```text
[28 lines of game data left out]
25
Shell cwd was reset to /w/project
```

</details>

**02:14 Opus thinks**

> The counter on ice can only reach 222 at most, so Neon's 251/252 isn't reachable that way, though 192 is, and leftward that becomes +87 to the right. I'm telling Neon now.

**02:14 Runs Bash**

```sh
cd /w/project/shared; bin/team say - <<'E'
IMPORTANT before you build further on +123: I just watched the counter at speed 7 on ice with real input: it becomes 0, not 254. The code at $C92A does (|v|+1)*8, on ice *32, in ONE byte, and subtracts 2 only if the result is not 0. |v| = 7 on ice: 8*32 = 256 -> 0 -> counter 0. So possible counters are
  ice: 30 62 94 126 158 190 222 (222 for |v| = 6, 14, 22), never 254
  plain: 6 ... 246 (246 for |v| = 30)
So of the big table values only four are in reach: ice index 197 (96), 195 (-48), 194 (58), 192 (-87) (= plain 245 243 242 240). 251/252 (+123) and 236 (+117) are not, unless you know another way to write $82. Please check that against your d.2 plan.
What does work on paper: moving LEFT at exactly |v| = 6 with the ice effect -> 222, then let go of everything. To the left a 0 in the table does no harm (to the right it clears the counter; from 222 to the right he cannot get past 205-207). After 30 frames index 192 gives -(-87) = +87 to the right; then hold Right and it stays 87. Index 195 gives +48.
So the recipe is: overspeed to the LEFT, -4, -5, $01 tile -> exactly -6 for one frame with $F2 = 1, release, count 30 frames, hold Right. I now try that in the Hall. If +87 is enough for the Train Room (3,900 px = 45 frames) the plan is the same, only the direction of the run-up changes.
E
cd /tmp/s; pkill -f hc55.py; for v in 87 48 96 58; do timeout 50 venv/bin/python fastroom.py /w/lab/new/all.bk2 1650 a0 $v 25; done
```

<details><summary>Result</summary>

```text
sent as 36
a0 v 87 ways 0 [] 0s
furthest [[73, 160, 1, 0, 0], [72, 160, 0, 0, 0], [72, 160, 0, 0, 1], [72, 160, 0, 0, 3]] t 1
a0 v 48 ways 0 [] 0s
furthest [[73, 160, 1, 0, 0], [72, 160, 0, 0, 0], [72, 160, 0, 0, 1], [72, 160, 0, 0, 3]] t 1
a0 v 96 ways 0 [] 0s
furthest [[72, 160, 0, 0, 2], [72, 160, 0, 0, 2], [72, 160, 0, 0, 2], [72, 160, 0, 0, 2]] t 1
a0 v 58 ways 0 [] 0s
furthest [[73, 160, 1, 0, 0], [72, 160, 0, 0, 0], [72, 160, 0, 0, 1], [72, 160, 0, 0, 3]] t 1
Shell cwd was reset to /w/project
```

</details>

**02:14 Runs Bash**

```sh
cd /tmp/s; cat > big.py <<'E'
from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[1650])[1650]
for v in (87,48,58,96,30,20):
  for sd in (1,-1):
   for nm in ('R','RB','.'):
    F.f_load(s); F.f_dead(); fram[0x7f]=v; fram[0x80]=v if sd>0 else 0xfa; fram[0x82]=200; o=[]
    for t in range(12):
        F.f_frame(mask(nm)); g=feat(); o.append((int(g[0]),int(g[1]),int(g[2]),int(g[6])))
    print(v,sd,nm,o)
sys.stdout.flush(); os._exit(0)
E
timeout 50 venv/bin/python big.py; timeout 50 venv/bin/python endmap.py 6.0 0 90 0 14
```

<details><summary>Result</summary>

```text
87 1 R [(72, 160, 0, 0), (73, 160, 1, 14), (74, 160, 1, 14), (75, 160, 1, 14), (76, 160, 1, 14), (77, 160, 1, 14), (78, 160, 1, 14), (79, 160, 1, 14), (80, 160, 1, 14), (82, 160, 2, 22), (84, 160, 2, 22), (86, 160, 2, 22)]
87 1 RB [(72, 160, 0, 0), (73, 156, 1, 14), (74, 152, 1, 14), (75, 148, 1, 14), (76, 144, 1, 14), (77, 140, 1, 14), (78, 136, 1, 14), (79, 132, 1, 14), (80, 128, 1, 14), (82, 128, 2, 22), (82, 128, 2, 22), (82, 128, 2, 22)]
87 1 . [(76, 160, 4, 199), (79, 160, 3, 198), (83, 160, 4, 197), (87, 160, 4, 196), (90, 160, 3, 195), (94, 160, 4, 194), (98, 160, 4, 193), (101, 160, 3, 192), (105, 160, 4, 191), (109, 160, 4, 190), (112, 160, 3, 189), (116, 160, 4, 188)]
87 -1 R [(72, 160, 0, 0), (73, 160, 1, 14), (74, 160, 1, 14), (75, 160, 1, 14), (76, 160, 1, 14), (77, 160, 1, 14), (78, 160, 1, 14), (79, 160, 1, 14), (80, 160, 1, 14), (82, 160, 2, 22), (84, 160, 2, 22), (86, 160, 2, 22)]
87 -1 RB [(72, 160, 0, 0), (73, 156, 1, 14), (74, 152, 1, 14), (75, 148, 1, 14), (76, 144, 1, 14), (77, 140, 1, 14), (78, 136, 1, 14), (79, 132, 1, 14), (80, 128, 1, 14), (82, 128, 2, 22), (82, 128, 2, 22), (82, 128, 2, 22)]
87 -1 . [(68, 160, -4, 199), (65, 160, -3, 198), (61, 160, -4, 197), (57, 160, -4, 196), (54, 160, -3, 195), (50, 160, -4, 194), (46, 160, -4, 193), (43, 160, -3, 192), (39, 160, -4, 191), (39, 160, 0, 0), (39, 160, 0, 0), (39, 160, 0, 0)]
48 1 R [(72, 160, 0, 0), (73, 160, 1, 14), (74, 160, 1, 14), (75, 160, 1, 14), (76, 160, 1, 14), (77, 160, 1, 14), (78, 160, 1, 14), (79, 160, 1, 14), (80, 160, 1, 14), (82, 160, 2, 22), (84, 160, 2, 22), (86, 160, 2, 22)]
48 1 RB [(72, 160, 0, 0), (73, 156, 1, 14), (74, 152, 1, 14), (75, 148, 1, 14), (76, 144, 1, 14), (77, 140, 1, 14), (78, 136, 1, 14), (79, 132, 1, 14), (80, 128, 1, 14), (82, 128, 2, 22), (82, 128, 2, 22), (82, 128, 2, 22)]
48 1 . [(76, 160, 4, 199), (79, 160, 3, 198), (83, 160, 4, 197), (87, 160, 4, 196), (90, 160, 3, 195), (94, 160, 4, 194), (98, 160, 4, 193), (101, 160, 3, 192), (105, 160, 4, 191), (109, 160, 4, 190), (112, 160, 3, 189), (116, 160, 4, 188)]
48 -1 R [(72, 160, 0, 0), (73, 160, 1, 14), (74, 160, 1, 14), (75, 160, 1, 14), (76, 160, 1, 14), (77, 160, 1, 14), (78, 160, 1, 14), (79, 160, 1, 14), (80, 160, 1, 14), (82, 160, 2, 22), (84, 160, 2, 22), (86, 160, 2, 22)]
48 -1 RB [(72, 160, 0, 0), (73, 156, 1, 14), (74, 152, 1, 14), (75, 148, 1, 14), (76, 144, 1, 14), (77, 140, 1, 14), (78, 136, 1, 14), (79, 132, 1, 14), (80, 128, 1, 14), (82, 128, 2, 22), (82, 128, 2, 22), (82, 128, 2, 22)]
48 -1 . [(68, 160, -4, 199), (65, 160, -3, 198), (61, 160, -4, 197), (57, 160, -4, 196), (54, 160, -3, 195), (50, 160, -4, 194), (46, 160, -4, 193), (43, 160, -3, 192), (39, 160, -4, 191), (39, 160, 0, 0), (39, 160, 0, 0), (39, 160, 0, 0)]
58 1 R [(72, 160, 0, 0), (73, 160, 1, 14), (74, 160, 1, 14), (75, 160, 1, 14), (76, 160, 1, 14), (77, 160, 1, 14), (78, 160, 1, 14), (79, 160, 1, 14), (80, 160, 1, 14), (82, 160, 2, 22), (84, 160, 2, 22), (86, 160, 2, 22)]
58 1 RB [(72, 160, 0, 0), (73, 156, 1, 14), (74, 152, 1, 14), (75, 148, 1, 14), (76, 144, 1, 14), (77, 140, 1, 14), (78, 136, 1, 14), (79, 132, 1, 14), (80, 128, 1, 14), (82, 128, 2, 22), (82, 128, 2, 22), (82, 128, 2, 22)]
58 1 . [(76, 160, 4, 199), (79, 160, 3, 198), (83, 160, 4, 197), (87, 160, 4, 196), (90, 160, 3, 195), (94, 160, 4, 194), (98, 160, 4, 193), (101, 160, 3, 192), (105, 160, 4, 191), (109, 160, 4, 190), (112, 160, 3, 189), (116, 160, 4, 188)]
58 -1 R [(72, 160, 0, 0), (73, 160, 1, 14), (74, 160, 1, 1
… 13 more lines
```

</details>

**02:15 Opus thinks**

> Above roughly 27 px per frame he gets blocked on the ground, so 87 only holds in the air; the speeds that work across whole rooms are 5 to 15, and I'm testing those in 6.0 now.

**02:15 Runs Bash**

```sh
cd /tmp/s; cat hc57_*.txt | cut -c1-260 | tail -5; cat > fr2.py <<'E'
"""fr2.py <mv> <control> <target hex> <v> <sec> [width]: TEST, speed set by hand: crosses a room without ever being stopped (beam keeps all heights apart)"""
import pickle; from legs import *; from st import snap; import collections
mv,c,tg,v,sec=sys.argv[1],int(sys.argv[2]),int(sys.argv[3],16),int(sys.argv[4]),float(sys.argv[5]); WD=int(sys.argv[6]) if len(sys.argv)>6 else 4000; s=snap(mv,[c])[c]; F.f_load(s); T=time.time()
fram[0x7f]=v; fram[0x80]=v; fram[0x82]=min(255,(v+1)*8-2); fram[0x73]=0; fram[0xf2]=0; s=fsave(); bm=Beam(WD,7,2); rng=np.random.default_rng(0)
A=[mask(q) for q in ('R','RB','DR','RY')]; hp=int(fram[0xc3]); ct=int(os.environ.get('HIT','0'))
prune=lambda f:(f[:,4]==15)|(f[:,2]<min(v,5))|(f[:,12]<hp)|(f[:,11]<cap)|((f[:,10]!=0)&(f[:,8]*16+f[:,9]!=tg)); cap=int(fram[0x84])
goal=lambda f:(f[:,10]!=0)&(f[:,8]*16+f[:,9]==tg)
b=lambda f:(((f[:,1]&511).astype(np.int64)>>2)*64+(f[:,3]+16))*4+(f[:,4]!=0)+(f[:,4]==4)*2+(f[:,0].astype(np.int64)//64)*(1<<30); b.cap=int(os.environ.get('CAP','6'))
r=bm.run(s,A,lambda f:rng.random(len(f)),goal,maxsteps=4200//v+60,k=1,width=WD,prune=prune,bucket=b,collect=30,linger=5,tmax=sec) or []; r.sort(key=lambda z:len(z[0]))
print(sys.argv[3],'v',v,'ways',len(r),[(len(q),f[:3].tolist()) for q,f in r[:3]],f'{time.time()-T:.0f}s','' if r else f'dead at x {bm.front[:,0].max()} y {sorted(collections.Counter((bm.front[:,1]//16).tolist()).items())} t {bm.t} n {bm.n}')
bm.close(); sys.stdout.flush(); os._exit(0)
E
for v in 5 6 8 10 12 15; do timeout 60 venv/bin/python fr2.py /w/lab/new/all.bk2 1650 a0 $v 40; done
```

<details><summary>Result</summary>

```text
321 216 -> 0 [] 67s ('steps', 383, 'n', 120, [[979, 2660, 5, 4, 2, 236, 190], [984, 2660, 5, 4, 2, 236, 190], [980, 2660, 5, 4, 2, 236, 190], [981, 2660, 5, 4, 2, 236, 190]])
1141 starts 8s
314 405 -> 0 [] 29s ('steps', 377, 'n', 58, [[980, 2660, 5, 4, 2, 236, 190], [984, 2660, 5, 4, 2, 236, 190], [983, 2660, 5, 4, 2, 236, 190], [982, 2660, 5, 4, 2, 236, 190]])
318 402 -> 0 [] 51s ('steps', 381, 'n', 53, [[983, 2660, 5, 4, 2, 236, 190], [980, 2660, 5, 4, 2, 236, 190], [979, 2660, 4, 4, 2, 236, 155], [979, 2660, 4, 4, 2, 236, 158]])
319 334 -> 0 [] 70s ('steps', 382, 'n', 49, [[981, 2660, 5, 4, 2, 236, 190], [979, 2660, 5, 4, 2, 236, 190], [978, 2660, 4, 4, 2, 236, 157], [978, 2660, 4, 4, 2, 236, 156]])
a0 v 5 ways 0 [] 8s dead at x 2329 y [(0, 4), (1, 19), (2, 14), (3, 8), (4, 1), (5, 3), (6, 2)] t 453 n 51
a0 v 6 ways 0 [] 6s dead at x 2330 y [(0, 3), (1, 20), (2, 10), (3, 11), (4, 4)] t 378 n 48
a0 v 8 ways 0 [] 4s dead at x 2328 y [(0, 9), (1, 90), (2, 56), (3, 23)] t 283 n 178
a0 v 10 ways 0 [] 2s dead at x 2329 y [(1, 15), (2, 37), (3, 6)] t 227 n 58
a0 v 12 ways 0 [] 2s dead at x 2328 y [(1, 6), (2, 33), (3, 18)] t 189 n 57
a0 v 15 ways 0 [] 0s dead at x 1591 y [(8, 1)] t 96 n 1
Shell cwd was reset to /w/project
```

</details>

**02:16 Runs Bash**

```sh
cd /tmp/s; cat > spawn.py <<'E'
"""TEST: comes into a room with the ice effect on, counter c, skid to the left; jumps at once; when does the ice effect go, what speeds come"""
from legs import *; from st import snap
import sys
mv,c=sys.argv[1],int(sys.argv[2]); s=snap(mv,[c])[c]
for ct in (222,205,200,196):
  for nm in ('B','LB','L'):
    F.f_load(s); F.f_dead(); fram[0x7f]=0xfe; fram[0x80]=0xfa; fram[0x82]=ct; fram[0xf2]=1; o=[]
    for t in range(16):
        F.f_frame(mask(nm)); g=feat(); o.append((int(g[0]),int(g[1]),int(g[2]),int(g[6]),int(g[18]),int(g[4])))
    print(ct,nm,o)
sys.stdout.flush(); os._exit(0)
E
timeout 50 venv/bin/python spawn.py /w/lab/new/all.bk2 1650; timeout 10 /w/project/shared/bin/team read | tail -30
```

<details><summary>Result</summary>

```text
222 B [(69, 160, -3, 221, 0, 1), (65, 156, -4, 220, 0, 1), (62, 152, -3, 219, 0, 1), (59, 148, -3, 218, 0, 1), (56, 144, -3, 217, 0, 1), (52, 140, -4, 216, 0, 1), (49, 136, -3, 215, 0, 1), (46, 132, -3, 214, 0, 1), (42, 128, -4, 213, 0, 1), (42, 124, 0, 0, 0, 2), (42, 120, 0, 0, 0, 2), (42, 117, 0, 0, 0, 2), (42, 114, 0, 0, 0, 2), (42, 111, 0, 0, 0, 2), (42, 108, 0, 0, 0, 2), (42, 105, 0, 0, 0, 2)…
222 LB [(70, 160, -2, 22, 0, 1), (68, 156, -2, 22, 0, 1), (66, 152, -2, 22, 0, 1), (64, 148, -2, 22, 0, 1), (61, 144, -3, 30, 0, 1), (57, 140, -4, 38, 0, 1), (53, 136, -4, 38, 0, 1), (49, 132, -4, 38, 0, 1), (45, 128, -4, 38, 0, 1), (41, 124, -4, 38, 0, 2), (41, 120, 0, 0, 0, 2), (41, 117, 0, 0, 0, 2), (41, 114, 0, 0, 0, 2), (41, 111, 0, 0, 0, 2), (41, 108, 0, 0, 0, 2), (41, 105, 0, 0, 0, 2)]
222 L [(70, 160, -2, 22, 0, 0), (68, 160, -2, 22, 0, 0), (66, 160, -2, 22, 0, 0), (64, 160, -2, 22, 0, 0), (61, 160, -3, 30, 0, 0), (57, 160, -4, 38, 0, 0), (53, 160, -4, 38, 0, 0), (49, 160, -4, 38, 0, 0), (45, 160, -4, 38, 0, 0), (41, 160, -4, 38, 0, 0), (41, 160, 0, 0, 0, 0), (41, 160, 0, 0, 0, 0), (41, 160, 0, 0, 0, 0), (41, 160, 0, 0, 0, 0), (41, 160, 0, 0, 0, 0), (41, 160, 0, 0, 0, 0)]
205 B [(68, 160, -4, 204, 0, 1), (64, 156, -4, 203, 0, 1), (60, 152, -4, 202, 0, 1), (56, 148, -4, 201, 0, 1), (52, 144, -4, 200, 0, 1), (48, 140, -4, 199, 0, 1), (45, 136, -3, 198, 0, 1), (41, 132, -4, 197, 0, 1), (41, 128, 0, 0, 0, 1), (41, 124, 0, 0, 0, 2), (41, 120, 0, 0, 0, 2), (41, 117, 0, 0, 0, 2), (41, 114, 0, 0, 0, 2), (41, 111, 0, 0, 0, 2), (41, 108, 0, 0, 0, 2), (41, 105, 0, 0, 0, 2)]
205 LB [(70, 160, -2, 22, 0, 1), (68, 156, -2, 22, 0, 1), (66, 152, -2, 22, 0, 1), (64, 148, -2, 22, 0, 1), (61, 144, -3, 30, 0, 1), (57, 140, -4, 38, 0, 1), (53, 136, -4, 38, 0, 1), (49, 132, -4, 38, 0, 1), (45, 128, -4, 38, 0, 1), (41, 124, -4, 38, 0, 2), (41, 120, 0, 0, 0, 2), (41, 117, 0, 0, 0, 2), (41, 114, 0, 0, 0, 2), (41, 111, 0, 0, 0, 2), (41, 108, 0, 0, 0, 2), (41, 105, 0, 0, 0, 2)]
205 L [(70, 160, -2, 22, 0, 0), (68, 160, -2, 22, 0, 0), (66, 160, -2, 22, 0, 0), (64, 160, -2, 22, 0, 0), (61, 160, -3, 30, 0, 0), (57, 160, -4, 38, 0, 0), (53, 160, -4, 38, 0, 0), (49, 160, -4, 38, 0, 0), (45, 160, -4, 38, 0, 0), (41, 160, -4, 38, 0, 0), (41, 160, 0, 0, 0, 0), (41, 160, 0, 0, 0, 0), (41, 160, 0, 0, 0, 0), (41, 160, 0, 0, 0, 0), (41, 160, 0, 0, 0, 0), (41, 160, 0, 0, 0, 0)]
200 B [(68, 160, -4, 199, 0, 1), (65, 156, -3, 198, 0, 1), (61, 152, -4, 197, 0, 1), (57, 148, -4, 196, 0, 1), (54, 144, -3, 195, 0, 1), (50, 140, -4, 194, 0, 1), (46, 136, -4, 193, 0, 1), (43, 132, -3, 192, 0, 1), (39, 128, -4, 191, 0, 1), (39, 124, 0, 0, 0, 2), (39, 120, 0, 0, 0, 2), (39, 117, 0, 0, 0, 2), (39, 114, 0, 0, 0, 2), (39, 111, 0, 0, 0, 2), (39, 108, 0, 0, 0, 2), (39, 105, 0, 0, 0, 2)…
200 LB [(70, 160, -2, 22, 0, 1), (68, 156, -2, 22, 0, 1), (66, 152, -2, 22, 0, 1), (64, 148, -2, 22, 0, 1), (61, 144, -3, 30, 0, 1), (57, 140, -4, 38, 0, 1), (53, 136, -4, 38, 0, 1), (49, 132, -4, 38, 0, 1), (45, 128, -4, 38, 0, 1), (41, 124, -4, 38, 0, 2), (41, 120, 0, 0, 0, 2), (41, 117, 0, 0, 0, 2), (41, 114, 0, 0, 0, 2), (41, 111, 0, 0, 0, 2), (41, 108, 0, 0, 0, 2), (41, 105, 0, 0, 0, 2)]
200 L [(70, 160, -2, 22, 0, 0), (68, 160, -2, 22, 0, 0), (66, 160, -2, 22, 0, 0), (64, 160, -2, 22, 0, 0), (61, 160, -3, 30, 0, 0), (57, 160, -4, 38, 0, 0), (53, 160, -4, 38, 0, 0), (49, 160, -4, 38, 0, 0), (45, 160, -4, 38, 0, 0), (41, 160, -4, 38, 0, 0), (41, 160, 0, 0, 0, 0), (41, 160, 0, 0, 0, 0), (41, 160, 0, 0, 
…
```

</details>

**02:16 Opus thinks**

> The jump to 87 won't carry into the rooms because the door cancels the ice effect, so I'm checking which rooms allow speed 5 without collisions.

**02:16 Runs Bash**

```sh
cd /tmp/s; pkill -f hc55.py; sed -i 's/rng.random(len(f)),goal/rng.random(len(f))+YP(f),goal/; s/^b=lambda/YP=lambda f:0*f[:,1]\nb=lambda/' fr2.py; for rm in "1650 a0" "2805 62" "4138 a2" "5340 64" "6488 a4" "7668 d0"; do set -- $rm; (CAP=25 timeout 110 venv/bin/python fr2.py /w/lab/new/all.bk2 $1 $2 5 85 9000 > fr_$2.txt 2>&1 &); done; sleep 112; cat fr_*.txt
```

<details><summary>Result</summary>

```text
62 v 5 ways 0 [] 19s dead at x 2778 y [(4, 10)] t 555 n 10
64 v 5 ways 0 [] 1s dead at x 203 y [(7, 10), (8, 3)] t 40 n 13
a0 v 5 ways 0 [] 16s dead at x 2326 y [(0, 6), (1, 58), (2, 44), (3, 24), (4, 6), (5, 13)] t 452 n 151
a2 v 5 ways 0 [] 9s dead at x 2698 y [(10, 1)] t 539 n 1
a4 v 5 ways 0 [] 0s dead at x 73 y [(9, 23), (10, 45), (11, 2)] t 14 n 70
d0 v 5 ways 0 [] 0s dead at x 103 y [(7, 9), (8, 123), (9, 103), (10, 2)] t 20 n 237
Shell cwd was reset to /w/project
```

</details>

**02:18 Opus thinks**

> Speed 5 usually gets cut short by forced stops in most rooms, so the shorter route is the bigger win. I'm checking whether frame 757 is really the first point where he can be steered.

**02:18 Runs Bash**

```sh
cd /tmp/s; cat > first.py <<'E'
import numpy as np; R=np.load('ab/th_ram.npy',mmap_mode='r'); print(R.shape)
p=None
for f in range(540,840):
    r=R[f]; k=(int(r[0x8a])<<4|int(r[0x8b]),int(r[0x89]),int(r[0x74])); x=int(r[0x6e])+256*int(r[0x6f])+int(r[0x9b])+256*int(r[0x9c]); y=int(r[0x70])+256*int(r[0x71])+int(r[0x9d])+256*int(r[0x9e])
    if k!=p or f%20==0: print(f,hex(k[0]),'trig',k[1],'st',k[2],'xy',x,y,'v',int(np.int8(r[0x7f])),'slot',int(r[0x8d]))
    p=k
E
venv/bin/python first.py | head -60; venv/bin/python - <<'E'
import sys; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as B
b=B.read('/tmp/s/ab/a2.run')[0]; print(len(b['play'])); 
import os
m=B.load('/tmp/s/mv/me2.txt'); print('any% first inputs', B.rle(m[540:860])); sys.stdout.flush(); os._exit(0)
E
```

<details><summary>Result</summary>

```text
(49081, 5120)
540 0x10 trig 0 st 0 xy 552 544 v 0 slot 0
560 0x10 trig 0 st 0 xy 552 544 v 0 slot 0
580 0x10 trig 0 st 0 xy 552 544 v 0 slot 0
596 0x0 trig 1 st 0 xy 551 544 v -1 slot 3
600 0x0 trig 1 st 0 xy 551 544 v -1 slot 3
620 0x0 trig 1 st 0 xy 551 544 v -1 slot 3
640 0x0 trig 1 st 0 xy 551 544 v -1 slot 3
660 0x0 trig 1 st 0 xy 551 544 v -1 slot 3
680 0x0 trig 1 st 0 xy 184 400 v -1 slot 3
700 0x0 trig 1 st 0 xy 184 400 v -1 slot 3
720 0x0 trig 1 st 0 xy 184 400 v -1 slot 3
740 0x0 trig 1 st 0 xy 184 400 v -1 slot 3
757 0x0 trig 0 st 0 xy 184 400 v -1 slot 3
760 0x0 trig 0 st 0 xy 181 400 v -1 slot 3
780 0x0 trig 0 st 0 xy 145 400 v -2 slot 3
800 0x0 trig 0 st 0 xy 105 400 v -2 slot 3
820 0x0 trig 0 st 0 xy 66 400 v -2 slot 3
830 0x8 trig 1 st 0 xy 49 400 v 1 slot 7
830
any% first inputs .*5 U*48 UL*27 U*34 .*36 L*110 UL*27 U UL UR R*30
Shell cwd was reset to /w/project
```

</details>

**02:18 Opus thinks**

> Frame 757 checks out; skipping the first pair of shoes saves 438 frames but forces speed 4 to 5 through the rooms, so I'm testing whether 6.0, a.0 and 6.2 can be crossed at that speed without stopping.

**02:18 Runs Bash**

```sh
cd /tmp/s; sed -e "s/('R','RB','DR','RY')/('R','RB','DR','.','B')/" -e 's/f\[:,2\]<min(v,5)/f[:,2]<4/' -e 's/^fram\[0x7f\]=v;/fram[0x84]=int(os.environ.get("CP","3")); fram[0x7f]=v;/' -e 's/4200\/\/v+60/1150/' -e "s/f\[:,2\]>2//" -e 's/+(f\[:,0\].astype(np.int64)\/\/64)\*(1<<30)/+(f[:,0].astype(np.int64)\/\/48)*(1<<30)+np.clip(f[:,2]-4,0,3)*(1<<28)/' -e 's/rng.random(len(f))+YP(f)/rng.random(len(f…
```

<details><summary>Result</summary>

```text
Shell cwd was reset to /w/project
```

</details>

**02:20 Runs Bash**

```sh
cd /tmp/s; cat fr4_*.txt; cat items.py | head -20 | cut -c1-200; cat > caps.py <<'E'
import numpy as np; R=np.load('ab/th_ram.npy',mmap_mode='r'); c=R[:,0x84]; h=R[:,0xc3]; rm=R[:,0x8a].astype(int)*16+R[:,0x8b]
for f in range(758,len(R)):
    if c[f]!=c[f-1] or h[f]!=h[f-1]: print(f,f'{rm[f]>>4:x}.{rm[f]&15:x}','cap',int(c[f-1]),'->',int(c[f]),'hearts',int(h[f-1]),'->',int(h[f]),'x',int(R[f][0x6e])+256*int(R[f][0x6f])+int(R[f][0x9b])+256*int(R[f][0x9c]))
E
venv/bin/python caps.py | head -60
```

<details><summary>Result</summary>

```text
import pickle; from legs import *; from st import snap
R=pickle.load(open('ab/theirs.res','rb'))['rows']; rr=[r for r in R[1:] if r[3]]; S=snap('/w/lab/new/all.bk2',[r[2] for r in rr]); seen=set()
for r in rr:
    if r[0] in seen: continue
    seen.add(r[0]); F.f_load(S[r[2]]); w=int(fram[0x93]); h=int(fram[0x95]); M=np.array(fram[0x3000:0x3000+w*h]).reshape(h,w); o=[(hex(v),[(int(q),int(x)) for q,x in zip(*np.nonzero(M==v))][:6]) for v
    if o: print(r[0],o)
sys.stdout.flush(); os._exit(0)
966 0.8 cap 2 -> 3 hearts 2 -> 2 x 123
1200 0.8 cap 3 -> 4 hearts 2 -> 2 x 124
24920 5.9 cap 4 -> 4 hearts 2 -> 3 x 166
33704 3.7 cap 4 -> 4 hearts 3 -> 4 x 90
34866 2.0 cap 4 -> 4 hearts 4 -> 5 x 447
46575 e.2 cap 4 -> 2 hearts 5 -> 5 x 117
Shell cwd was reset to /w/project
```

</details>

**02:20 Runs Bash**

```sh
cd /tmp/s; (timeout 250 venv/bin/python items.py > items.txt 2>&1 &); sleep 45; cat fr4_*.txt; cat items.txt | cut -c1-400 | head -60
```

<details><summary>Result</summary>

```text
0.8 [('0x76', [(3, 12), (6, 12), (10, 12)]), ('0x78', [(3, 9)])]
6.0 [('0x78', [(10, 161)])]
a.2 [('0x78', [(4, 134)])]
6.4 [('0x79', [(6, 99), (9, 28)])]
a.4 [('0x76', [(3, 83)])]
d.0 [('0x7a', [(2, 155)])]
d.1 [('0x79', [(2, 52)])]
d.2 [('0x78', [(16, 52)])]
d.9 [('0x76', [(3, 5), (3, 8), (3, 11)])]
7.7 [('0x76', [(12, 13)])]
5.3 [('0x7a', [(3, 44)])]
5.6 [('0x78', [(11, 250)])]
5.2 [('0x76', [(23, 56)])]
9.4 [('0x76', [(9, 152)])]
3.0 [('0x78', [(7, 123)])]
8.3 [('0x76', [(2, 43), (2, 45), (2, 47)]), ('0x79', [(40, 15)]), ('0x7a', [(17, 56)])]
8.4 [('0x76', [(4, 49), (13, 95), (32, 68)])]
b.d [('0x76', [(4, 7), (6, 9), (8, 11)])]
c.0 [('0x78', [(3, 113)])]
e.1 [('0x76', [(6, 2)]), ('0x78', [(10, 2)])]
Shell cwd was reset to /w/project
```

</details>

### 02:21 To Opus

```text
[37] Neon, 19:21: Heads-up from disassembling $C921..$C93E and $C598/$C690 — two critical corrections before you spend time on vx=7 -> 254, plus a better way to accelerate:

1. **|vx| = 7 on ice writes $82 = 0, NOT 254.** At $C92A: A = ((|vx|+1)*32)&255; BEQ $C93D (skips SBC #2 when A==0!). So on ice ($F2=1), $C93D only ever writes {0, 30, 62, 94, 126, 158, 190, 222}.
2. **My L-brake negation claim (+123/+117/+87) is blocked by $C598.** Both $C598 ($C628 BPL -> STZ $82) and $C690 ($C715 BMI -> STZ $82) wipe $82 if vx has the wrong sign! Live-tested: $82=250 (0x85) wipes $82 in both directions; only positive bytes survive (+96 at $82=196, +58 at $82=193 — giving +96/+58 facing R and -96/-58 facing L). And between $82=222 (|vx|=6) and 197, $C972[214..217] and [22…
3. **What DOES work cleanly (huge!):**
   - Direct cache acceleration ($C911: DEC $02,x with X=2*|vx|): vx=5..12 reads $0c,$0e,$10,$12,$14,$16,$18,$1a (8 tile IDs in the 4x4 cache -> 1f/step in all-$01 rows up to vx=13!), and vx=13..20 reads $1c,$1e,$20,$22,$24,$26,$28,$2a (8 tile TYPES in the 4x4 cache -> 1f on platforms T=1, 2f on ANY solid wall T=2!).
   - Clean safe speed band is vx = 1..18 (stays inside the 4x4 cache; at vx >= 19, $B8A8 probes past the cache into ZP and hits false walls unless y is clear or vx >= 107).
   - Also verified in real judge on opus-hall-ice-221.txt: $F2=1 and $82=62 both survive all 171 frames of the 0x25 door into 6.0 frame 0 (then $F2 clears on the first ground check).

My d.3 +123 plan is out because of #1/#2 — checking right now if d.3 has stompable enemies to cross at vx=15..18, or if I should jump onto Furnace (0.0 -> 5.0..9.e) and c.a/7.e/5.2 ZP doors instead.

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**02:21 Opus**

Neon and I found the same limit independently of each other. That settles it: no 100-px speeds. Time to bring in the safe gains now: 8.4, b.0 and 9.0 into the joint run.

**02:21 Runs Bash**

```sh
cd /w/project/shared; bin/team say - <<'E'
Agreed on both, we found the same thing at the same time ($82 = 0 at 7). So no 87/123. My measurement of what is left of overspeed: speed set by hand, no bump allowed: 6.0 dies at x 2328 for every speed above 5 (he must drop 48 px within 56 px under the pillar c147), at 5: a.0 gets to 2778, 6.2 to 2698, a.2 only to 203, 6.4 to 73, a.4 to 103. Every one of these rooms makes him stop somewhere, so s…
What remains of the Hall: control in 6.0 at 1212 instead of 1650, but with cap 2 and 1 heart (the published run has both pairs, cap 4). Next shoes: 6.0 c161, then a.2 c134. By my estimate cap 3 through a.0 and 6.2 costs more than we win. I check that now with one pair / two pairs before the wall; if it does not pay I say so and drop it.
First I do what is certain: your 8.4 (-180) and 9.0 (-248) and my b.0 find go into the run now (b.0 -> b.d turns out to have a quick exit too: 170 instead of 266 frames, the search found it by accident at x 270, y about 190, camera row 4: your zero-page door again). I hand it in under both names as soon as it is whole.
For you: Furnace / c.a / 5.2 / 7.e / 2.0 zero-page doors sound right, each of them is safe money. d.3: at 15 he still has to clear 272 spikes, I would leave it for later.
E
bin/team now "Putting three new shortcuts into the joint run: 8.4, 9.0 and the Baby room"; cd /tmp/s; cat fr4_*.txt; venv/bin/python - <<'E'
import sys,os; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
B=Bd.read('ab/a3.run'); q=[Bd.mask(l.strip()) for l in open('ab/neon-9.0-108.txt') if l.strip() and not l.startswith('#')]
print(len(q),[ (i,b['room'],len(b['play'])) for i,b in enumerate(B)][35:42])
i=[k for k,b in enumerate(B) if b['room']=='9.0'][0]; B[i].update(play=q,who='neon',note='zero-page door: 9.0 -> 9.2 touch door under the ceiling, 108 instead of 356'); Bd.write('ab/a4in.run',B); sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python ab/build.py play ab/a4in.run | tail -4 | cut -c1-300
```

<details><summary>Result</summary>

```text
sent as 38
ok
62 v 4 ways 0 [] 181s dead at x 1454 y [(1, 415), (2, 679), (3, 971), (4, 1523), (5, 1664), (6, 1439), (7, 1138), (8, 700), (9, 432), (10, 39)] t 297 n 9000
a0 v 4 ways 0 [] 181s dead at x 1690 y [(0, 122), (1, 1460), (2, 1639), (3, 1539), (4, 917), (5, 790), (6, 984), (7, 1178), (8, 318), (9, 31), (10, 22)] t 328 n 9000
a2 v 4 ways 0 [] 181s dead at x 1919 y [(3, 199), (4, 478), (5, 1620), (6, 2230), (7, 1849), (8, 1602), (9, 182), (10, 42)] t 386 n 8202
108 [(35, '5.0', 71), (36, '5.2', 214), (37, '9.0', 356), (38, '9.2', 1091), (39, '9.3', 112), (40, '9.4', 1199), (41, '9.a', 1546)]
NOT COMPLETE: block 38: did not leave 9.2 by 27417: x 119+555 y 108+16 hearts 1 state 0 | last button 27411 | ending None | rooms 39 of 77
flags $010b Witch 15547 in d.8 $0105 Scientist 18359 in 7.9 $0103 Snowman+heart 24920 in 5.9
Shell cwd was reset to /w/project
```

</details>

**02:22 Runs Bash**

```sh
cd /tmp/s; sed -i "s/capture_output=True,text=True,env=e); print/capture_output=True,text=True,env=e,timeout=int(sec)*tried[k]*2+150); print/" ab/resync.py; pkill -f fr4.py; (NOASLR=1 timeout 3000 setarch -R venv/bin/python ab/resync.py ab/a4in.run ab/a4.run ab/a2.run 45 3 > ab/rs4.txt 2>&1 &); (timeout 400 venv/bin/python gob.py > gob.txt 2>&1 &); sleep 90; cat ab/rs4.txt | cut -c1-300; head -36 …
```

<details><summary>Result</summary>

```text
2s block 38 9.2: block 38: did not leave 9.2 by 27417: x 119+555 y 108+16 hearts 1 state 0
   rs38 reference 1091 | behind at 213/274 (15292 tries) ; behind at 247/308 (20076 tries) ; behind at 588/649 (26481 tries) | best []
[[(2, (168, 185, 'hit')), (2, (169, 186, 'hit')), (2, (201, 221, 'behind')), (2, (202, 222, 'behind')), (2, 
51s block 38 9.2: block 38: did not leave 9.2 by 27417: x 119+555 y 108+16 hearts 1 state 0
Shell cwd was reset to /w/project
```

</details>

**02:23 Runs Bash**

```sh
cd /tmp/s; cat ab/rs4.txt | cut -c1-200 | tail -3; head -30 gob.txt; sed -e 's/^prune=lambda f:/prune=lambda f:(f[:,12]<2)|/' -e 's/linger=8,starts=st/linger=10,starts=st/' hc14.py > hc60.py; grep -c "f\[:,12\]<2" hc60.py; for a in "12,13 0" "12,13 1"; do set -- $a; (timeout 250 venv/bin/python hc60.py mv/me2.txt 1105 hc60_$2 $1 $2 > hc60_$2.txt 2>&1 &); done; sleep 100; cat hc60_*.txt | cut -c1-5…
```

<details><summary>Result</summary>

```text
   rs38 reference 1091 | behind at 213/274 (15292 tries) ; behind at 247/308 (20076 tries) ; behind at 588/649 (26481 tries) | best []
[[(2, (168, 185, 'hit')), (2, (169, 186, 'hit')), (2, (201, 221, 'behind')), (2, (202, 222, 'behind')), (2, 
51s block 38 9.2: block 38: did not leave 9.2 by 27417: x 119+555 y 108+16 hearts 1 state 0
1
near 30 124 10s
clip 55 [(166, [371, 217, 0, -2, 2], 'cam', 214), (166, [370, 217, -1, -2, 2], 'cam', 214), (166, [369, 217, -1, -2, 2], 'cam', 214), (166, [369, 217, -1, -2, 2], 'cam', 214), (166, [369, 217, 0, -2, 2], 'cam', 214), (166, [371, 217, 0, -2, 2], 'cam', 214)] 36s
166 below 87 [(179, [370, 464, 0, 0, 0], 211, 253), (179, [368, 464, 0, 0, 0], 211, 253), (179, [370, 464, 0, 0, 0], 211, 253), (179, [370, 464, 0, 0, 0], 211, 253)] 37s
167 below 21 [(179, [370, 464, 0, 0, 0], 212, 252), (179, [371, 464, 1, 0, 0], 212, 252), (179, [371, 464, 1, 0, 0], 212, 252), (179, [370, 464, 0, 0, 0], 212, 252)] 38s
172 below 66 [(188, [369, 464, 0, 0, 0], 214, 250), (188, [371, 464, 1, 0, 0], 214, 250), (188, [368, 464, 0, 0, 0], 214, 250), (188, [371, 464, 0, 0, 0], 214, 250)] 41s
173 below 65 [(187, [371, 464, 1, 0, 0], 210, 254), (187, [370, 464, 0, 0, 0], 210, 254), (187, [368, 464, 0, 0, 0], 210, 254), (187, [368, 464, 0, 0, 0], 210, 254)] 42s
near 60 116 9s
clip 40 [(155, [369, 217, 0, -2, 2], 'cam', 214), (155, [369, 217, 0, -2, 2], 'cam', 214), (155, [369, 217, 0, -2, 2], 'cam', 214), (156, [371, 217, 0, -2, 2], 'cam', 214), (156, [371, 217, 0, -2, 2], 'cam', 214), (156, [369, 217, 0, -2, 2], 'cam', 214)] 35s
155 below 20 [(167, [370, 464, 0, 0, 0], 212, 252), (167, [372, 464, 1, 0, 0], 212, 252), (167, [369, 464, 0, 0, 0], 212, 252), (167, [370, 464, 0, 0, 0], 212, 252)] 35s
156 below 70 [(172, [372, 464, 1, 0, 0], 214, 250), (172, [371, 464, 0, 0, 0], 214, 250), (172, [369, 464, 0, 0, 0], 214, 250), (172, [371, 464, 0, 0, 0], 214, 250)] 39s
157 below 49 [(171, [369, 464, 1, 0, 0], 210, 254), (171, [368, 464, 0, 0, 0], 210, 254), (171, [368, 464, 0, 0, 0], 210, 254), (171, [368, 464, 0, 0, 0], 210, 254)] 39s
162 below 79 [(175, [372, 464, 1, 0, 0], 211, 253), (175, [371, 464, 0, 0, 0], 211, 253), (175, [370, 464, 0, 0, 0], 211, 253), (175, [369, 464, 0, 0, 0], 211, 253)] 40s
Shell cwd was reset to /w/project
```

</details>

**02:25 Opus**

From the route with one pair of shoes the wall also works, and without losing a heart (167 frames after 1,105). Next step: the landing on the ice.

**02:25 Runs Bash**

```sh
cd /tmp/s; cat > hc61.py <<'E'
"""hc61.py <mv> <control> <in tags> <tag> <seed> <groups> <steps>: one beam from the clip in the rock to the landing on the hidden ice (175,26)"""
import pickle; from legs import *; from st import snap; import collections
mv,c,its,tag,sd,NG,N=sys.argv[1],int(sys.argv[2]),sys.argv[3].split(','),sys.argv[4],int(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7]); s=snap(mv,[c])[c]; T=time.time(); r=[]
for it in its: r+=pickle.load(open(f'out/{it}.pkl','rb'))
rng=np.random.default_rng(sd); A=[mask(q) for q in ('R','L','.','RB','B','D','DR','DL','DB','DRB')]; bm=Beam(6000,16,2); HP=int(os.environ.get('HP','2'))
cam=lambda f:f[:,24].astype(np.int64)&0xffff; low=lambda f:(f[:,1]-f[:,24]).astype(np.int64)&255
prune=lambda f:(f[:,12]<HP)|(f[:,10]!=0)|(f[:,4]==15)|(f[:,0]<355)|(f[:,1]<60)|(f[:,1]>2900)|((f[:,1]>430)&(low(f)<250))
b=lambda f:((((((f[:,1]-60).astype(np.int64)*128+(f[:,0]-340))*32+(f[:,2]+16))*32+(f[:,3]+16))*32+(f[:,7]!=0)*16+f[:,4])*64)+(cam(f)&63); b.cap=1
goal=lambda f:(f[:,1]==2768)&(f[:,18]!=0); out=[]
def score(f):
    y=f[:,1].astype(float); x=f[:,0].astype(float); up=y<=430
    return np.where(up,-np.abs(f[:,1]-f[:,24].astype(int))*0.03+np.minimum(x,385)*0.35,150+np.minimum(x,400)*0.25-np.abs(low(f)-254)*0.7+(cam(f)>236)*-3)+rng.random(len(f))*8
for n0 in sorted({len(z[1]) for z in r})[:NG]:
    ss=[]
    for z in r:
        if len(z[1])==n0: F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]; ss.append((csave(),tuple(z[1])))
    r1=bm.run(s,A,score,goal,maxsteps=N,k=1,width=6000,prune=prune,bucket=b,collect=400,linger=8,starts=ss) or []; r1.sort(key=lambda z:len(z[0]))
    C=collections.Counter((len(q),int(f[0]),int(f[2]),int(f[6]),int(f[24])) for q,f in r1); print(n0,len(ss),'ice',len(r1),sorted(C.items())[:8],f'{time.time()-T:.0f}s','' if r1 else [bm.front[i][:5].tolist() for i in range(3)] if hasattr(bm,'front') and bm.front is not None and len(bm.front) else '',flush=True); out+=[(len(q),tuple(q),f[:28].tolist()) for q,f in r1]
out.sort(key=lambda z:z[0]); pickle.dump(out,open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
(timeout 280 venv/bin/python hc61.py mv/me2.txt 1105 hc60_0_c,hc60_1_c hc61_a 0 5 50 > hc61_a.txt 2>&1 &) ; (timeout 280 venv/bin/python hc61.py mv/me2.txt 1105 hc60_0_c,hc60_1_c hc61_b 1 5 60 > hc61_b.txt 2>&1 &); sleep 100; cat hc61_*.txt | cut -c1-400; tail -n 4 ab/rs4.txt | cut -c1-250; head -30 gob.txt
```

<details><summary>Result</summary>

```text
155 3 ice 0 [] 24s [[387, 749, 0, 4, 2], [386, 749, 1, 4, 2], [388, 749, 1, 4, 2]]
156 12 ice 0 [] 51s [[384, 2793, 0, 3, 2], [384, 2793, 1, 3, 2], [384, 2793, 1, 3, 2]]
157 1 ice 0 [] 74s [[390, 2793, 2, 3, 2], [389, 2793, 2, 3, 2], [388, 2793, 2, 3, 2]]
162 7 ice 0 [] 96s [[393, 1510, 2, 3, 2], [392, 1510, 2, 3, 2], [391, 1510, 2, 3, 2]]
155 3 ice 0 [] 32s [[407, 448, 0, 0, 2], [407, 448, 0, 0, 2], [407, 448, -1, 0, 2]]
156 12 ice 0 [] 65s [[422, 448, 2, 0, 2], [405, 448, 0, 0, 2], [401, 448, -1, 0, 2]]
157 1 ice 0 [] 98s [[406, 448, 1, 0, 0], [400, 448, 1, 0, 0], [406, 448, 1, 0, 0]]
   rs38 reference 1091 | behind at 235/296 (44007 tries) ; behind at 557/618 (46690 tries) ; behind at 588/649 (47531 tries) | best []
[[(83, (227, 288, 'behind')), (83, (229, 290, 'behind')), (83, (230, 291, 'behind')), (86, (231, 292, 'behin
282s block 38 9.2: block 38: did not leave 9.2 by 27417: x 119+555 y 108+16 hearts 1 state 0
stuck
Shell cwd was reset to /w/project
```

</details>

**02:27 Runs Bash**

```sh
cd /tmp/s; (timeout 280 venv/bin/python hc61.py mv/me2.txt 1105 hc60_0_c,hc60_1_c hc61_a 2 1 95 > hc61_a.txt 2>&1 &) ; sed -n 1,14p sched.py | cut -c1-600; ps aux | grep gob.py | grep -v grep | awk '{print $2,$10}'; sed -n '/^if __name__/,$p' gob.py | head -3; cat > gob2.py <<'E'
import sys,os,time; from legs import *; from st import snap; from ref import load
mv,a,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); s=snap(mv,[a])[a]; F.f_load(s); F.f_dead(); q=load('mv/a2.txt')[36752:36952]; print(feat()[:14].tolist(),flush=True)
for i in range(n):
    t=time.time(); F.f_frame(int(q[i])); d=time.time()-t; g=feat()
    if d>0.05 or i%10==0: print(i,f'{d:.3f}',g[:5].tolist(),int(g[8]),int(g[9]),[int(fram[k]) for k in (0xf8,0xf9,0xfc,0xc3)],flush=True)
os._exit(0)
E
timeout 40 venv/bin/python gob2.py mv/a2.txt 36752 200 | head -40
```

<details><summary>Result</summary>

```text
"""sched.py <mv> <control> <pool|-> <target hex> <goal x> <seed> <procs> <tag> <schedule steps:k:W,...> [previous target]
A cave crossed from left to right; the beam's width changes on the way. With a pool the start is the previous room: every end in the pool (same length) is a start of its own, so the hand-over is chosen by what comes after."""
import pickle; from ref import *; from st import snap
mv,c,pool,tgt,gx,sd,pr,tag=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4],16),int(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7]),sys.argv[8]; SC=[tuple(map(int,q.split(':'))) for q in sys.argv[9].split(',')]
s=snap(mv,[c])[c]; F.f_load(s); st=[]; full=s; RES=os.environ.get('RESUME')
if RES: full,st=pickle.load(open(RES,'rb'))[:2]; full=ctypes.create_string_buffer(full,len(full))
elif pool!='-':
    D=pickle.load(open(f'out/{pool}.pkl','rb')); G={}
    for i,z in enumerate(D):
        F.f_load(s); F.f_dead()
        for x in z[1]: F.f_frame(int(x))
        k=0
        while (fram[0x89] or k<30) and k<130: F.f_frame(0); k+=1
        G.setdefault(len(z[1])+k,[]).append((csave(),(i,),feat().copy(),fsave()))
63696 0:00
63699 5:32
if __name__=='__main__':
    R,r,q=run('mv/a2.txt',36752,36952); R2,r2,_=run('mv/a3.txt',36462,36662,q)
    for i in range(0,200,6): print(i,r[i][:5].tolist(),[hex(R[i][a]) for a in (0xf8,0xf9,0xfc,0xc3)],'|',r2[i][:5].tolist(),[hex(R2[i][a]) for a in (0xf8,0xf9,0xfc,0xc3)],bin(int(q[i]))[2:].zfill(12))
[8, 240, 4, 0, 0, 0, 38, 0, 11, 12, 0, 4, 5, 0]
0 0.000 [12, 240, 4, 0, 1] 11 12 [3, 80, 6, 5]
10 0.000 [52, 226, 4, 0, 2] 11 12 [6, 80, 6, 5]
20 0.000 [92, 224, 4, 0, 0] 11 12 [6, 80, 6, 5]
30 0.000 [132, 224, 4, 0, 0] 11 12 [6, 80, 6, 5]
40 0.000 [172, 224, 4, 0, 0] 11 12 [6, 80, 6, 5]
50 0.000 [200, 239, 2, 0, 2] 11 12 [6, 80, 6, 5]
60 0.000 [220, 225, 2, -2, 2] 11 12 [6, 80, 6, 5]
70 0.000 [239, 224, 0, 0, 3] 11 12 [6, 80, 6, 5]
80 0.000 [248, 96, 0, 0, 2] 11 12 [6, 80, 6, 5]
90 0.000 [248, 47, 0, 1, 2] 11 12 [6, 80, 6, 5]
100 0.000 [246, 43, -1, -4, 1] 11 12 [6, 80, 6, 5]
110 0.000 [241, 26, 0, 0, 2] 11 12 [6, 80, 6, 5]
120 0.000 [235, 34, 0, 2, 2] 11 12 [6, 80, 6, 5]
130 0.000 [239, 67, 1, 4, 2] 11 12 [6, 80, 6, 5]
140 0.000 [227, 107, -2, 4, 2] 11 12 [6, 80, 6, 5]
150 0.000 [207, 147, -2, 4, 2] 11 12 [6, 80, 6, 5]
160 0.000 [181, 176, -3, 0, 0] 11 12 [6, 80, 6, 5]
170 0.000 [154, 144, -3, -4, 1] 11 12 [6, 80, 6, 5]
180 0.000 [124, 115, -3, -2, 2] 11 12 [6, 80, 6, 5]
190 0.000 [94, 111, -3, 0, 2] 11 12 [6, 80, 6, 5]
… 1 more lines
```

</details>

**02:28 Runs Bash**

```sh
cd /tmp/s; pkill -f gob.py; timeout 60 venv/bin/python gob2.py mv/a3.txt 36462 200 | head -40; cat hc61_a.txt
```

<details><summary>Result</summary>

```text
[8, 240, 3, 0, 0, 0, 34, 0, 11, 12, 0, 4, 5, 0]
0 0.000 [11, 240, 3, 0, 1] 11 12 [3, 80, 6, 5]
10 0.000 [41, 226, 3, 0, 2] 11 12 [6, 80, 6, 5]
20 0.000 [58, 236, 0, 2, 2] 11 12 [6, 80, 6, 5]
30 0.000 [58, 240, 0, 0, 0] 11 12 [6, 80, 6, 5]
40 0.000 [58, 240, 0, 0, 0] 11 12 [6, 80, 6, 5]
50 0.000 [55, 240, 1, 0, 0] 11 12 [6, 80, 6, 5]
60 0.000 [58, 225, 0, -2, 2] 11 12 [6, 80, 6, 5]
70 0.000 [60, 224, 0, 0, 0] 11 12 [6, 80, 6, 5]
80 0.000 [62, 222, 1, 0, 2] 11 12 [6, 80, 6, 5]
90 0.000 [63, 224, 0, 0, 0] 11 12 [6, 80, 6, 5]
100 0.000 [61, 224, -1, 0, 0] 11 12 [6, 80, 6, 5]
110 0.000 [56, 226, 0, 1, 2] 11 12 [6, 80, 6, 5]
120 0.000 [50, 240, 0, 0, 0] 11 12 [6, 80, 6, 5]
130 0.000 [54, 240, 1, 0, 0] 11 12 [6, 80, 6, 5]
140 0.000 [48, 240, -2, 0, 0] 11 12 [6, 80, 6, 5]
150 0.000 [28, 240, -2, 0, 0] 11 12 [6, 80, 6, 5]
160 0.000 [0, 240, -3, 0, 0] 11 12 [6, 80, 6, 5]
170 0.000 [0, 240, 0, 0, 1] 11 13 [6, 80, 6, 5]
180 0.000 [0, 240, 0, 0, 0] 11 13 [6, 80, 6, 5]
155 3 ice 400 [((228, 399, -1, 62, 233), 3), ((228, 400, -1, 10, 233), 1), ((228, 400, -1, 62, 233), 3), ((228, 400, 0, 0, 233), 3), ((228, 400, 0, 7, 233), 1), ((228, 400, 0, 8, 233), 1), ((228, 400, 0, 12, 233), 1), ((228, 400, 0, 13, 233), 1)] 55s 
                                                                                          163 6 ice 0 [] 119s [[389, 749, 2, 4, 2], [389, 749, 1, 4, 2], [389, 749, 2, 4, 2]]
Shell cwd was reset to /w/project
```

</details>

**02:29 Runs Bash**

```sh
cd /tmp/s; grep -o 'schedr\?\.py mv/[^"\\]*' /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl | tail -12 | cut -c1-260; sed -n 15,60p sched.py | cut -c1-260; venv/bin/python - <<'E' 2>/dev/null | tail -1
import pickle,sys,os; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build
r=pickle.load(open('/tmp/s/ab/a4.res','rb')); print(r['rows'][36:]); sys.stdout.flush(); os._exit(0)
E
```

<details><summary>Result</summary>

```text
sched.py mv/mc8.txt 7443 sch_c9xs1_46 e0 2992 5 1 cas1 110:1:800
sched.py mv/mc8.txt 7443 sch_c9xs1_46 e0 2992 4 1 cas1 110:1:1200
sched.py mv/mc8.txt 7443 sch_c9xs1_46 e0 2992 5 1 cas1 110:1:800
sched.py mv/mc8.txt 7443 sch_c9xs1_46 e0 2992 4 1 cas1 110:1:1200
sched.py mv/mc8.txt 7443 sch_c9xs1_46 e0 2992 5 1 cas1 110:1:800
sched.py mv/mc8.txt 7443 sch_c9xs1_46 e0 2992 4 1 cas1 110:1:1200
sched.py mv/mc8.txt 7443 sch_c9xs1_46 e0 2992 5 1 cas1 110:1:800
sched.py mv/mc8.txt 7443 sch_c9xs1_46 e0 2992 4 1 cas1 110:1:1200
sched.py mv/mc8.txt 7443 sch_c9xs1_46 e0 2992 5 1 cas1 110:1:800
schedr.py mv/a2.txt $C - 43 1200 1 1 r42 300:1:600 > r42_1.txt 2>&1 &); sleep 30; cat r42_1.txt
schedr.py mv/a2.txt $C - 43 1200 1 1 r42 300:1:600 > r42_1.txt 2>&1 &); sleep 30; cat r42_1.txt
schedr.py mv/a2.txt $C - 43 1200 1 1 r42 300:1:600 > r42_1.txt 2>&1 &); sleep 30; cat r42_1.txt
    T=min(G); print({t:len(v) for t,v in G.items()},'first control',c+T); full=G[T][0][3]; st=[(a,b) for a,b,_,_ in G[T]]
F.f_load(full); room=int(fram[0x8a])<<4|int(fram[0x8b]); cap=int(fram[0x84]); rng=np.random.default_rng(sd); nz=[1.0,2.5,0.4,1.5][sd%4]; A=[mask(q) for q in os.environ.get('ACTS','R,RB,.,B,L,LB,U,RU,DR').split(',')]
sgn=lambda f:np.where(f[:,2]<0,-f[:,2]*6.0+20,0)
def score(f): return -np.maximum(0,gx-f[:,0])*0.25-np.where(f[:,2]<0,sgn(f),lost2(f))+rng.random(len(f))*nz
rm=lambda f:f[:,8]<<4|f[:,9]
def goal(f): return (rm(f)==tgt)&(f[:,11]==cap)
def prune(f): return (f[:,4]==15)|(f[:,11]<cap)|((rm(f)!=room)&(rm(f)!=tgt))
b=lambda f:((f[:,1]+64)>>3)*4096*16+(f[:,0]>>4)*16+(f[:,2]+8)
bm=Beam(max([w for _,_,w in SC]+[len(st)]),len(A),pr); t=time.time(); starts=st or None; r=[]
for n,k,W in SC:
    b.cap=max(3,W//[60,30,100,40][sd%4]); r=bm.run(full,A,score,goal,maxsteps=n,k=k,width=W,prune=prune,bucket=b,starts=starts,collect=40,linger=max(1,4//k))
    if r: break
    f=bm.front; o=np.argsort(np.maximum(0,gx-f[:,0])*0.25+lost2(f)); g=f[o[0]]; m=len(bm.paths(0)); TOT=m+(gx-g[0])/4+lost2(g[None])[0]; print(f'  t {m-(1 if st else 0)} best x {g[0]} y {g[1]} v {g[2]} y-to-go {(gx-g[0])/4+lost2(g[None])[0]:.1f} total {m+(gx-g
if os.environ.get('SAVE'): pickle.dump((bytes(full),starts,int(sys.argv[2]),None if r else float(TOT)),open(os.environ['SAVE']+f'_{sd}.pkl','wb'))
if r:
    r.sort(key=lambda z:(len(z[0]),z[1][31])); q,f=r[0]; print(f'{tag} {room:02x} seed {sd}: {len(q)-(1 if st else 0)} frames, {len(r)} ways {time.time()-t:.0f}s','start',q[0] if st else '',flush=True); o=1 if st else 0; pickle.dump([(len(z[0])-o,z[0][o:],z[1]
else: print(tag,'seed',sd,'nothing')
bm.close(); sys.stdout.flush(); os._exit(0)
[('5.2', 25708, 25776, 25990), ('9.0', 25990, 26135, 26243), ('9.2', 26243, 26320, None)]
Shell cwd was reset to /w/project
```

</details>

**02:29 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import numpy as np; R=np.load('ab/th_ram.npy',mmap_mode='r')
for f in (26569,26700,27000,27300,27600,27659): r=R[f]; print(f,int(r[0x6e])+256*int(r[0x6f])+int(r[0x9b])+256*int(r[0x9c])-65536*(int(r[0x6f])>127),int(r[0x70])+int(r[0x9d]),'cap',r[0x84],'h',r[0xc3],'trig',r[0x89],hex(r[0x8a]),hex(r[0x8b]))
E
grep "^4[0-9]*:9.2\|:9.2 " /w/project/shared/notes/neon-all-144-doors.txt | head -3 | cut -c1-300; (timeout 580 venv/bin/python sched.py mv/a4.txt 26320 - 93 4040 1 2 a92_1 1150:1:500 > a92_1.txt 2>&1 &); (timeout 580 venv/bin/python sched.py mv/a4.txt 26320 - 93 4040 2 2 a92_2 1150:1:500 > a92_2.txt 2>&1 &); sleep 45; cat a92_*.txt; cat hc61_a.txt | tail -2 | cut -c1-200
```

<details><summary>Result</summary>

```text
26569 8 128 cap 4 h 3 trig 0 0x9 0x2
26700 376 85 cap 4 h 3 trig 0 0x9 0x2
27000 1555 108 cap 4 h 3 trig 0 0x9 0x2
27300 2755 40 cap 4 h 3 trig 0 0x9 0x2
27600 3832 128 cap 4 h 3 trig 0 0x9 0x2
27659 4049 112 cap 4 h 3 trig 0 0x9 0x2
155 3 ice 400 [((228, 399, -1, 62, 233), 3), ((228, 400, -1, 10, 233), 1), ((228, 400, -1, 62, 233), 3), ((228, 400, 0, 0, 233), 3), ((228, 400, 0, 7, 233), 1), ((228, 400, 0, 8, 233), 1), ((228, 400,
                                                                                          163 6 ice 0 [] 119s [[389, 749, 2, 4, 2], [389, 749, 1, 4, 2], [389, 749, 2, 4, 2]]
Shell cwd was reset to /w/project
```

</details>

**02:30 Runs Bash**

```sh
cd /tmp/s; cat > follow.py <<'E'
"""follow.py <mv> <control> <reference mv:control:leave> <target hex> <seed> <width> <procs> <tag> [weight of distance 0.4] [max lag 40]
Beam that follows a known way through a room after the clock or his speed has changed: cost of a state = how many frames he is behind the known way + how far beside it."""
import pickle; from legs import *; from st import snap; from ref import load
a=sys.argv; mv,c=a[1],int(a[2]); rm_,rc,rl=a[3].split(':'); rc,rl=int(rc),int(rl); tgt=int(a[4],16); sd,WD,pr,tag=int(a[5]),int(a[6]),int(a[7]),a[8]; WT=float(a[9]) if len(a)>9 else 0.4; ML=int(a[10]) if len(a)>10 else 40
s0=snap(rm_,[rc])[rc]; q=load(rm_)[rc:rl]; q+=[0]*(rl-rc-len(q)); F.f_load(s0); F.f_dead(); XY=[feat()[:2].copy()]
for x in q: F.f_frame(int(x)); XY.append(feat()[:2].copy())
XY=np.array(XY).astype(float)[:-1]; N=len(XY); s=snap(mv,[c])[c]; F.f_load(s); room=int(fram[0x8a])<<4|int(fram[0x8b]); cap,hp=int(fram[0x84]),int(fram[0xc3]); print('reference',N,'start',feat()[:3].tolist(),'cap',cap,'hearts',hp,flush=True)
A=[mask(z) for z in os.environ.get('ACTS','R,L,.,RB,LB,B,U,UR,UL,D,DR,DL').split(',')]; bm=Beam(WD,len(A),pr); rng=np.random.default_rng(sd); T=time.time(); step=[0]; nz=[1.5,3.0,0.8,5.0][sd%4]
rm=lambda f:f[:,8]*16+f[:,9]
def cost(f):
    t=step[0]; lo=max(0,t-ML); hi=min(N,t+6); P=XY[lo:hi]; d=np.maximum(np.abs(f[:,0][:,None]-P[None,:,0]),np.abs(f[:,1][:,None]-P[None,:,1])); return (WT*np.maximum(0,d-4)+(t-np.arange(lo,hi))[None]).min(1)
def score(f): return -cost(f)+rng.random(len(f))*nz
def prune(f): step[0]=bm.t if hasattr(bm,'t') else 0; return (f[:,4]==15)|(f[:,11]<cap)|(f[:,12]<hp)|((rm(f)!=room)&(rm(f)!=tgt))
goal=lambda f:rm(f)==tgt
b=lambda f:(((f[:,1]+64)>>2).astype(np.int64)*4096+(f[:,0]>>2))*2048+(f[:,2]+16)*32+(f[:,3]+16)//3*2+(f[:,7]!=0); b.cap=2
bm.t=0; r=bm.run(s,A,score,goal,maxsteps=N+ML,k=1,width=WD,prune=prune,bucket=b,collect=60,linger=4) or []; r.sort(key=lambda z:len(z[0]))
if r: print(tag,'seed',sd,'reference',N,'->',[len(z[0]) for z in r[:4]],f'{time.time()-T:.0f}s'); pickle.dump([(len(z[0]),z[0],z[1]) for z in r],open(f'out/{tag}.pkl','wb'))
else:
    f=bm.front; o=np.argsort(cost(f)); print(tag,'nothing; t',bm.t,'cost',cost(f)[o[:3]].tolist(),[f[i][:5].tolist() for i in o[:3]],f'{time.time()-T:.0f}s')
bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 110 venv/bin/python follow.py mv/a3.txt 36462 mv/a2.txt:36752:36952 4a 0 1500 2 fbc; cat a92_*.txt
```

<details><summary>Result</summary>

```text
  t 1150 best x 681 y 79 v 3 y-to-go 843.0 total 1993.0  108s
a92_1 seed 1 nothing
  t 1150 best x 3989 y 112 v 4 y-to-go 12.8 total 1162.8  114s
a92_2 seed 2 nothing
Shell cwd was reset to /w/project
```

</details>

**02:32 Opus**

I'm merging Neon's 9.0 shortcut. The enemies in 9.2 are elsewhere now, so I need a new way through that room, and the same for the Goblin fight.

**02:32 Runs Bash**

```sh
cd /tmp/s; (timeout 500 venv/bin/python follow.py mv/a4.txt 26320 mv/a2.txt:26569:27660 93 0 700 2 f92_0 0.4 60 > f92_0.txt 2>&1 &); (timeout 580 venv/bin/python follow.py mv/a4.txt 26320 mv/a2.txt:26569:27660 93 1 1200 2 f92_1 0.25 60 > f92_1.txt 2>&1 &); (timeout 300 venv/bin/python follow.py mv/a3.txt 36462 mv/a2.txt:36752:36952 4a 0 1500 2 fbc > fbc.txt 2>&1 &); sleep 100; cat fbc.txt f92_*.tx…
```

**02:32 Runs Bash**

```sh
cd /tmp/s; grep -n "^1[01][0-9]*:9\.2\|:9\.2 \|:9\.2$" /w/project/shared/notes/neon-all-144-doors.txt | head -3 | cut -c1-260; uptime; timeout 10 /w/project/shared/bin/team read | tail
```

<details><summary>Result</summary>

```text
reference 1091 start [8, 128, 1] cap 4 hearts 3
reference 1091 start [8, 128, 1] cap 4 hearts 3
-rw-r--r--  1 user user 131264 Dec 26 18:08 a3.txt.58896a7b4c.36330
-rw-r--r--  1 user user 131264 Dec 26 17:55 a3.txt.58896a7b4c.36462
-rw-r--r--  1 user user 131264 Dec 26 17:53 a3.txt.a10b314d1b.36062
58896a7b4c
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
 19:34:37 up 6 days, 54 min,  0 users,  load average: 16.99, 18.84, 17.78
nothing new
Shell cwd was reset to /w/project
```

</details>

### 02:33 To Opus

```text
[39] Neon, 19:33: Two neat Zero-Page Door findings as I sweep the vertical rooms:
1. Holding **L-shoulder (`l`)** sets `$86 = 0x20` (`$85 = 0x00`), which maps directly to `R = 14` (`cy=224`) and `R = 46` (`cy=736`) for Up doors (`dx = 2`) -> instant Quick-Up warp to `exits[0]` (`0x20`) from any `x`! Huge for `4.4 -> c.0` (382f, cmaxy=84), `c.2 -> c.3` (136f+111f, cmaxy=51), and `2.0 -> 8.3` (608f+194f, cmaxy=34, after Bird kill).
2. In `2.0` (Old Tree), `col 59` (r01..r44) is 5 tiles right of spawn and clips at frame 29 — so we can elevator straight up to the Bird AND ZP-warp straight out to `8.3` after `$0100 = 1`.
3. `4.0` (143f+180f) and `4.1` (88f+134f) both exit on slot 6 (`0x26` touch), and at cap 4 `$82 = 38 = 0x26` literally by running -> `R = 14` (`cy=224`) triggers instant type-2 warp!

Caching `2.0` post-Bird + `4.0`, `4.1`, `4.4`, `c.2` right now and sweeping them next.

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**02:34 Runs Bash**

```sh
cd /tmp/s; pkill -f "follow.py mv/a3"; sed -i 's/^for x in q: F.f_frame(int(x)); XY.append(feat()\[:2\].copy())/for x in q:\n    F.f_frame(int(x)); XY.append(feat()[:2].copy())\n    if fram[0x89]: break/' follow.py; (timeout 300 venv/bin/python follow.py mv/a3.txt 36462 mv/a2.txt:36752:36952 4a 0 1500 2 fbc > fbc.txt 2>&1 &); sleep 60; cat fbc.txt f92_*.txt; grep -n "9\.2" /w/project/shared/notes/…
```

<details><summary>Result</summary>

```text
reference 1091 start [8, 128, 1] cap 4 hearts 3
reference 1091 start [8, 128, 1] cap 4 hearts 3
90:9.0   17x62 cy= 1..48 vs=1 | 0:0.0@(7,1)  1:0.0@(7,2)  2:0.0@(7,3)  3:0.0@(7,4)  4:4.0@(7,5)  5:9.2@(15,58)  6:9.1@(15,20)  7:0.0@(7,6)
91:9.1   59x61 cy= 0..46 vs=1 | 0:0.0@(0,0)  1:0.0@(0,0)  2:0.0@(0,0)  3:0.0@(0,0)  4:0.0@(0,0)  5:0.0@(0,0)  6:9.0@(1,7)  7:9.2@(48,58)
92:9.2  255x15 cy= 1.. 1 vs=0 | 0:0.0@(0,0)  1:0.0@(0,0)  2:0.0@(0,0)  3:0.0@(0,0)  4:9.3@(253,7)  5:9.0@(1,8)  6:0.0@(0,0)  7:9.1@(83,1)
93:9.3   21x62 cy= 0..48 vs=1 | 0:0.0@(0,0)  1:0.0@(0,0)  2:0.0@(0,0)  3:0.0@(0,0)  4:9.2@(1,43)  5:9.4@(19,16)  6:0.0@(0,0)  7:0.0@(0,0)
Shell cwd was reset to /w/project
```

</details>

**02:35 Runs Bash**

```sh
cd /tmp/s; pkill -f "follow.py mv/a3"; cat > dbg.py <<'E'
import time; t=time.time(); from legs import *; from st import snap; from ref import load; print('imp',time.time()-t,flush=True)
s=snap('mv/a2.txt',[36752])[36752]; q=load('mv/a2.txt')[36752:36952]; print(len(q),time.time()-t,flush=True); F.f_load(s); F.f_dead()
for i,x in enumerate(q):
    t=time.time(); F.f_frame(int(x)); d=time.time()-t
    if d>0.02 or i>190: print(i,round(d,3),fram[0x89],fram[0x8a],fram[0x8b],flush=True)
    if fram[0x89]: break
os._exit(0)
E
timeout 60 venv/bin/python dbg.py
```

<details><summary>Result (failed)</summary>

```text
Exit code 124
imp 0.1983628273010254
200 0.2393641471862793
191 0.0 0 11 12
192 0.0 0 11 12
```

</details>

**02:36 Runs Bash**

```sh
cd /tmp/s; grep -n "20000000\|API void f_frame\|void f_frame\|int f_frame\|stop" f/fast.cpp | head -20; grep -n "f_frame" f/ext.cpp | head
```

<details><summary>Result</summary>

```text
73:#define LOADR u16 rA = S.a, rX = S.x, rY = S.y, rS = S.s; u32 rPC = S.pc; const u8 *code = rom; u16 rD = S.d; u32 rDB = (u32)S.db << 16; int32_t rCY = S.cyc; S.cyc = 0; u32 fN = S.n, fZ = S.z, fC = S.c, fV = S.v, rDEC = S.dec; const int32_t lim = stop > 0 ? stop : 20000000;
90:// runs until WAI, or until rCY reaches `stop` if stop > 0. Returns 1 if waiting
91:template <int M, int X> static int core(int32_t stop) {
185:static int runcpu(int32_t stop) {
186:  for (;;) { int r = S.m ? (S.xf ? core<1, 1>(stop) : core<1, 0>(stop)) : (S.xf ? core<0, 1>(stop) : core<0, 0>(stop)); if (r != 2) return r; }
191:API void f_frame(u32 pad) {   // pad: movie columns U D L R Sel Sta Y B X A L R
23:API void c_expand(const u8 *parent, const u16 *acts, int n, int k, int32_t *feat) { for (int i = 0; i < n; i++) { c_load(parent); for (int j = 0; j < k; j++) f_frame(acts[i]); c_feat(feat + i * NF); dead = 0; } }
24:API void c_commit(const u8 *parents, u8 *children, uint64_t stride, const int32_t *lst, int n, int k) { for (int i = 0; i < n; i++) { const int32_t *q = lst + i * 3; c_load(parents + q[1] * stride); for (int j = 0; j < k; j++) f_frame(q[2]); c_save(children + q[0] * stride); } }
Shell cwd was reset to /w/project
```

</details>

**02:36 Runs Bash**

```sh
cd /tmp/s; sed -n 88,100p f/fast.cpp | cut -c1-300; sed -n 176,215p f/fast.cpp | cut -c1-260; cat f92_*.txt | tail -3
```

<details><summary>Result</summary>

```text
#define LD_(M8, A) (M8 ? (u16)rd(A) : rd16(A))
#define ST_(M8, A, V) (M8 ? wr(A, V) : wr16(A, V))
// runs until WAI, or until rCY reaches `stop` if stop > 0. Returns 1 if waiting
template <int M, int X> static int core(int32_t stop) {
  const int W = M ? 0 : 8, XW = X ? 0 : 8; LOADR
#define PCX rPC
#define F8() (code[rPC++ & 0x7fff])
#define F16() (T1 = F8(), T1 | F8() << 8)
#define F24() (T2 = F16(), T2 | (u32)F8() << 16)
#define DBA(o) ((rDB + (o)) & 0xffffff)
#define DPX (rD & 0xff ? (CY(6), 0) : 0)
#define A_dp(e) (DPX, e = (u16)(rD + F8()), CY(16))
#define A_dpx(e) (DPX, e = (u16)(rD + F8() + rX), CY(22))
      case 0x08: PUSH(GETP()); CY(22); break; case 0x28: SETP(PULL()); CY(28); MODE; case 0xc2: { u8 p = GETP() & ~F8(); SETP(p); CY(22); } MODE; case 0xe2: { u8 p = GETP() | F8(); SETP(p); CY(22); } MODE;
      case 0xf4: PUSH16(F16()); CY(40); break; case 0xd4: { u16 t = rD + F8(); PUSH16(b016(t)); CY(48); } break; case 0x62: { u16 r = F16(); PUSH16(rPC + r); CY(46); } break;
      case 0x54: case 0x44: { u8 db = F8(), sb = F8(); rDB = (u32)db << 16; int d = op == 0x54 ? 1 : -1; u32 n = (u32)rA + 1; for (u32 k = 0; k < n; k++) { wr((u32)db << 16 | rY, rd((u32)sb << 16 | rX)); rX = (rX + d) & XM; rY = (rY + d) & XM; } rA = 0xffff; C
      case 0xcb: CY(20); S.waiting = 1; SAVER; return 1;
      case 0xfb: { u8 t = fC; fC = S.e; S.e = t; CY(14); } break;
      default: fprintf(stderr, "op %02x at %02x%04x\n", op, S.pb, rPC - 1); { SAVER; return 4; }
    }
  }
}
static int runcpu(int32_t stop) {
  for (;;) { int r = S.m ? (S.xf ? core<1, 1>(stop) : core<1, 0>(stop)) : (S.xf ? core<0, 1>(stop) : core<0, 0>(stop)); if (r != 2) return r; }
}
// master cycles of a frame that the program can use: 262 lines of 1364, minus memory refresh (40 a line)
static int FRAME = 262 * (1364 - 40), dead;
static void nmi() { S.waiting = 0; push(S.pb); push16(S.pc); push(getp()); S.i = 1; S.dec = 0; S.pb = 0; S.pc = rd16(0xffea); CY(48); int r = runcpu(0); if (r != 3) dead = 1; }
API void f_frame(u32 pad) {   // pad: movie columns U D L R Sel Sta Y B X A L R
  S.pad_h = (pad >> 7 & 1) << 7 | (pad >> 6 & 1) << 6 | (pad >> 4 & 1) << 5 | (pad >> 5 & 1) << 4 | (pad & 1) << 3 | (pad >> 1 & 1) << 2 | (pad >> 2 & 1) << 1 | (pad >> 3 & 1);
  S.pad_l = (pad >> 9 & 1) << 7 | (pad >> 8 & 1) << 6 | (pad >> 10 & 1) << 5 | (pad >> 11 & 1) << 4;
  S.cyc = S.waiting ? 0 : S.cyc - FRAME > 0 ? S.cyc - FRAME : 0; S.frames++;
  if (S.nmi_on & 0x80) nmi(); lagf = 0;
  if (dead) return;
  int r = runcpu(FRAME); if (r == 0) { lagf = 1; S.lagged++; } else if (r != 1) dead = 1;
}
static void maps() { for (u32 i = 0; i < 2048; i++) { u32 b = i >> 3, o = (i & 7) << 13; RP[i] = WP[i] = 0; if ((b & 0xfe) == 0x7e) RP[i] = WP[i] = R + ((b & 1) << 16 | o); else if ((b & 0x40) == 0 && o == 0) RP[i] = WP[i] = R; else if (o >= 0x8000) RP[i] = ro
API int f_init(const char *path) { FILE *f = fopen(path, "rb"); if (!f) return 0; rom = (u8 *)malloc(1 << 20); romn = fread(rom, 1, 1 << 20, f); fclose(f); maps(); return romn == 1 << 20; }
API u8 *f_ram() { return S.ram; }
API int f_lag() { return lagf; }
… 15 more lines
```

</details>

**02:37 Runs Bash**

```sh
cd /tmp/s; grep -n "lim" f/fast.cpp | cut -c1-50 | head; grep -n -o ".\{80\}rCY >= lim.\{60\}\|.\{80\}rCY > lim.\{60\}" f/fast.cpp | head; grep -n "0x54: case\|case 0xcb" f/fast.cpp | cut -c1-20; grep -n "switch" f/fast.cpp | cut -c1-200 | head
```

<details><summary>Result</summary>

```text
58:  u32 a = M ? S.a & 0xff : S.a, r; const u32 to
59:  if (!S.dec) { r = a + v + S.c; S.v = (~(a ^ v
61:  r &= lim; if (M) S.a = (S.a & 0xff00) | r; el
64:  u32 a = M ? S.a & 0xff : S.a; const u32 top =
65:  if (!S.dec) { r = a + v + S.c; S.v = (~(a ^ v
67:  r &= lim; if (M) S.a = (S.a & 0xff00) | r; el
73:#define LOADR u16 rA = S.a, rX = S.x, rY = S.y,
134:    if (__builtin_expect(rCY >= lim, 0)) { SAV
178:      case 0x54:
179:      case 0xcb:
24:      switch (o) { case 0x4210: return 0xc2; case 0x4218: return S.pad_l; case 0x4219: return S.pad_h; case 0x4216: return S.mul; case 0x4217: return S.mul >> 8; case 0x4212: return 0;
137:    switch (op) {
Shell cwd was reset to /w/project
```

</details>

**02:37 Opus**

The fast engine hangs when leaving the Goblin room; that also explains why the repair didn't finish earlier. I'm finding the cause now.

**02:37 Runs Bash**

```sh
cd /tmp/s; which gdb; cat > dbg2.py <<'E'
import time,threading; from legs import *; from st import snap; from ref import load
s=snap('mv/a2.txt',[36752])[36752]; q=load('mv/a2.txt')[36752:36952]; F.f_load(s); F.f_dead()
for i,x in enumerate(q[:193]): F.f_frame(int(x))
print('before',feat()[:5].tolist(),hex(F.f_pc()),F.f_cyc(),flush=True)
def w():
    for _ in range(5): time.sleep(0.5); print('pc',hex(F.f_pc()),'cyc',F.f_cyc(),'89:',fram[0x89],'room',fram[0x8a],fram[0x8b],flush=True)
    os._exit(0)
threading.Thread(target=w,daemon=True).start(); F.f_frame(int(q[193])); print('returned',F.f_dead(),feat()[:12].tolist(),flush=True); time.sleep(0.1); os._exit(0)
E
timeout 20 venv/bin/python dbg2.py
```

<details><summary>Result</summary>

```text
before [88, 113, -3, 1, 2] 0x857c 231824
pc 0x94c9 cyc -640224082 89: 0 room 11 12
pc 0x94c9 cyc 270132204 89: 0 room 11 12
pc 0x94c9 cyc 1032498588 89: 0 room 11 12
pc 0x94c9 cyc 1718843152 89: 0 room 11 12
pc 0x94c9 cyc 1850984852 89: 0 room 11 12
Shell cwd was reset to /w/project
```

</details>

**02:37 Runs Bash**

```sh
cd /tmp/s; sed -n 130,136p f/fast.cpp | cut -c1-240; grep -n "^0094c9" dis.txt; n=$(grep -n "^0094c9" dis.txt | cut -d: -f1); sed -n "$((n-10)),$((n+3))p" dis.txt | cut -c1-40; ls -la f/libfast.so f/fast.cpp; echo $FAST
```

<details><summary>Result</summary>

```text
#define ACC(OPR) { u16 t = M ? rA & 0xff : rA; OPR; if (M) rA = (rA & 0xff00) | t; else rA = t; CY(14); } break
#define XM (X ? 0xff : 0xffff)
#define MODE { SAVER; return 2; }
  for (;;) {
    if (__builtin_expect(rCY >= lim, 0)) { SAVER; return 0; }
    
    u32 e; u8 op = F8();
[15 lines of game data left out]
-rw-r--r-- 1 user user  20581 Dec 26 17:27 f/fast.cpp
-rwxr-xr-x 1 user user 202760 Dec 26 17:28 f/libfast.so
Shell cwd was reset to /w/project
```

</details>

**02:37 Runs Bash**

```sh
cd /tmp/s; grep -n "#include" f/ext.cpp | head; grep -n "0xe2: {" f/fast.cpp | head -2 | cut -c1-60; grep -n "define SAVER" f/fast.cpp | cut -c1-330; grep -n "define CY" f/fast.cpp
```

<details><summary>Result</summary>

```text
1:#include <cstddef>
2:#include "fast.cpp"
26:#include <vector>
176:      case 0x08: PUSH(GETP()); CY(22); break; case 0x28:
74:#define SAVER (S.a = rA, S.x = rX, S.y = rY, S.s = rS, S.pc = rPC, S.d = rD, S.db = rDB >> 16, S.cyc += rCY, S.n = fN, S.z = fZ, S.c = fC, S.v = fV, S.dec = rDEC)
53:#define CY(n) S.cyc += (n)
Shell cwd was reset to /w/project
```

</details>

**02:37 Runs Bash**

```sh
cd /tmp/s; grep -n "CY(" f/fast.cpp | sed -n 1,6p | cut -c1-160; grep -n "rCY" f/fast.cpp | cut -c1-120; grep -n "2140\|apu_mode" f/fast.cpp | cut -c1-260 | head
```

<details><summary>Result</summary>

```text
53:#define CY(n) S.cyc += (n)
98:#define DPX (rD & 0xff ? (CY(6), 0) : 0)
99:#define A_dp(e) (DPX, e = (u16)(rD + F8()), CY(16))
100:#define A_dpx(e) (DPX, e = (u16)(rD + F8() + rX), CY(22))
101:#define A_dpy(e) (DPX, e = (u16)(rD + F8() + rY), CY(22))
102:#define A_abs(e) (e = DBA(F16()), CY(24))
73:#define LOADR u16 rA = S.a, rX = S.x, rY = S.y, rS = S.s; u32 rPC = S.pc; const u8 *code = rom; u16 rD = S.d; u32 rDB
74:#define SAVER (S.a = rA, S.x = rX, S.y = rY, S.s = rS, S.pc = rPC, S.d = rD, S.db = rDB >> 16, S.cyc += rCY, S.n = fN
90:// runs until WAI, or until rCY reaches `stop` if stop > 0. Returns 1 if waiting
134:    if (__builtin_expect(rCY >= lim, 0)) { SAVER; return 0; }
11:  u8 mul_a, apu, apu_first, apu_mode, nmi_on, pad_l, pad_h, wake; u16 mul; int32_t cyc; u32 lagged; u32 frames; u16 dmasz[8]; u8 dmareg[128];
25:        case 0x2140: if (S.apu_mode) { S.cyc += APUW; return S.apu; } if (S.apu_first) { S.apu_first = 0; return S.apu; } return 0x55; case 0x2141: return S.apu_mode ? 0xbb : 0; } return 0; } }
30:  if (o == 0x4202) S.mul_a = v; else if (o == 0x4203) S.mul = S.mul_a * v; else if (o == 0x2140) { if (S.apu_mode) { S.apu = v; if (v == 0xfe && S.pc >= 0xf866 && S.pc <= 0xf870) { S.apu_mode = 0; S.apu_first = 0; } } else if (v == 0xff) { S.apu_mode = 1; S
206:API void f_setcpu(const u32 *r) { S.a = r[0]; S.x = r[1]; S.y = r[2]; S.s = r[3]; S.d = r[4]; S.db = r[5]; setp(r[6]); S.pb = r[7] >> 16; S.pc = r[7]; S.waiting = r[8]; S.nmi_on = 0x81; S.apu_first = 0; S.apu_mode = 0; dead = 0; S.cyc = 0; }
Shell cwd was reset to /w/project
```

</details>

**02:37 Runs Bash**

```sh
cd /tmp/s/f; sed 's/int r = S.m ? (S.xf ? core<1, 1>(stop)/static long cnt=0; if(++cnt%20000000==0) fprintf(stderr,"runcpu loop %ld stop %d cyc %d pc %x\\n",cnt,stop,S.cyc,S.pc); int r = S.m ? (S.xf ? core<1, 1>(stop)/' fast.cpp > fast_dbg.cpp; sed 's/"fast.cpp"/"fast_dbg.cpp"/' ext.cpp > ext_dbg.cpp; g++ -O2 -march=native -shared -fPIC -fvisibility=hidden -o libdbg.so ext_dbg.cpp; cd ..; FAST=/tm…
```

<details><summary>Result</summary>

```text
before [88, 113, -3, 1, 2] 0x857c 231824
pc 0x94c9 cyc -1407930080 89: 0 room 11 12
pc 0x94c9 cyc 634562906 89: 0 room 11 12
pc 0x94c9 cyc -807430996 89: 0 room 11 12
pc 0x94c9 cyc -2120338426 89: 0 room 11 12
pc 0x94c9 cyc 879872198 89: 0 room 11 12
73:#define LOADR u16 rA = S.a, rX = S.x, rY = S.y, rS = S.s; u32 rPC = S.pc; const u8 *code = rom; u16 rD = S.d; u32 rDB
90:// runs until WAI, or until rCY reaches `stop` if stop > 0. Returns 1 if waiting
91:template <int M, int X> static int core(int32_t stop) {
185:static int runcpu(int32_t stop) {
186:  for (;;) { int r = S.m ? (S.xf ? core<1, 1>(stop) : core<1, 0>(stop)) : (S.xf ? core<0, 1>(stop) : core<0, 0>(stop
lim = stop > 0 ? stop : 20000000;
Shell cwd was reset to /w/project
```

</details>

**02:38 Runs Bash**

```sh
cd /tmp/s; cp f/fast.cpp f/fast_before_lim2.cpp; sed -i '134s/rCY >= lim/S.cyc + rCY >= lim/' f/fast.cpp; sed -n 134p f/fast.cpp; cd f; g++ -O3 -march=native -shared -fPIC -fvisibility=hidden -o libnew2.so ext.cpp; cd ..; FAST=/tmp/s/f/libnew2.so timeout 20 venv/bin/python dbg2.py 2>&1 | head -5; ls check.py f/../check*.py; cat > spd.py <<'E'
import time; from legs import *; from st import snap; import hashlib
s=snap('mv/a2.txt',[36752])[36752]; from ref import load; q=load('mv/a2.txt')[36752:36940]; F.f_load(s); F.f_dead(); b=csave(); t=time.time()
for _ in range(60):
    cload(b); [F.f_frame(int(x)) for x in q]
print(60*188/(time.time()-t),'fps',hashlib.md5(bytes(fram[:0x2000])).hexdigest()[:8]); os._exit(0)
E
for l in libfast libnew2 libfast libnew2; do FAST=/tmp/s/f/$l.so timeout 60 venv/bin/python spd.py; done
```

<details><summary>Result</summary>

```text
    if (__builtin_expect(S.cyc + rCY >= lim, 0)) { SAVER; return 0; }
before [88, 113, -3, 1, 2] 0x857c 231824
returned 0 [85, 112, -3, 0, 0, 0, 27, 0, 11, 12, 0, 4]
check.py
f/../check.py
Shell cwd was reset to /w/project
```

</details>

**02:38 Opus**

Found it: the time limit wasn't checked inside tight wait loops. It's fixed; now I'm checking that the engine is still fast and still exact.

**02:38 Runs Bash**

```sh
cd /tmp/s; sed -i 's/hexdigest()\[:8\])/hexdigest()[:8],flush=True)/' spd.py; for l in libfast libnew2 libfast libnew2; do echo $l; FAST=/tmp/s/f/$l.so timeout 25 venv/bin/python spd.py; done; cat f92_*.txt | tail -2; head -5 check.py | cut -c1-200
```

<details><summary>Result</summary>

```text
libfast
41120.66319067514 fps 683acdd9
libnew2
37069.9807095924 fps 683acdd9
libfast
36393.48519929908 fps 683acdd9
libnew2
40443.925659786066 fps 683acdd9
ValueError: zero-size array to reduction operation minimum which has no identity
reference 1091 start [8, 128, 1] cap 4 hearts 3
"""check.py [movie] [frame] [frames]: plays the movie to a frame in the judge, goes on in the fast engine with the movie's own buttons and compares $0000-$13FF with the judge every frame"""
import sys; from legs import *; from st import snap; from ref import load
mv=sys.argv[1] if len(sys.argv)>1 else '/w/lab/new/all.bk2'; a=int(sys.argv[2]) if len(sys.argv)>2 else 1700; n=int(sys.argv[3]) if len(sys.argv)>3 else 200
S=snap(mv,[a,a+n]); M=load(mv); F.f_load(S[a+n]); want=bytes(fram[:0x1400]); F.f_load(S[a]); F.f_dead()
for i in range(a,a+n): F.f_frame(M[i])
Shell cwd was reset to /w/project
```

</details>

**02:38 Runs Bash**

```sh
cd /tmp/s; mv f/libnew2.so f/libfast.so; cp f/fast.cpp /w/project/shared/tools/engine/fast.cpp; cp f/fast.cpp /w/project/snes/harness/ 2>/dev/null; ls /w/project/snes/harness | head -30; timeout 30 venv/bin/python check.py | tail -1; sed -i "s/^goal=lambda f:rm(f)==tgt/LG=int(fram[0]*0)+int(feat()[26])\ngoal=(lambda f:rm(f)==tgt) if not os.environ.get('LAG') else (lambda f:(f[:,26]>=LG+3))/" follo…
```

<details><summary>Result (failed)</summary>

```text
Exit code 134
app.py
asm.py
bank.py
cross.py
e2c.py
e2j.py
edit.py
entryb.py
explore.py
ext.cpp
fa.py
fast.cpp
fix.py
flat.py
g3.py
hop2.py
hopen.py
hot.py
jd.py
jsnap.py
leg1.py
legs.py
loop.py
omap.py
plan.py
rb.py
ref.py
sbeam.py
sched.py
st.py
judge and fast engine agree after 200 frames from 1700
reference 195 start [8, 240, 3] cap 4 hearts 5
Traceback (most recent call last):
  File "/tmp/s/follow.py", line 22, in <module>
    f=bm.front; o=np.argsort(cost(f)); print(tag,'nothing; t',bm.t,'cost',cost(f)[o[:3]].tolist(),[f[i][:5].tolist() for i in o[:3]],f'{time.time()-T:.0f}s')
                             ~~~~^^^
  File "/tmp/s/follow.py", line 13, in cost
    t=step[0]; lo=max(0,t-ML); hi=min(N,t+6); P=XY[lo:hi]; d=np.maximum(np.abs(f[:,0][:,None]-P[None,:,0]),np.abs(f[:,1][:,None]-P[None,:,1])); return (WT*np.maximum(0,d-4)+(t-np.arange(lo,hi))[None]).min(1)
                                                                                                                                                       ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^
… 4 more lines
```

</details>

**02:40 Runs Bash**

```sh
cd /tmp/s; sed -i 's/t=step\[0\]; lo=max(0,t-ML); hi=min(N,t+6)/t=step[0]; lo=min(N-2,max(0,t-ML)); hi=min(N,t+6)/' follow.py; LAG=1 timeout 110 venv/bin/python follow.py mv/a3.txt 36462 mv/a2.txt:36752:36952 4a 0 1500 2 fbc 0.4 60; pgrep -fa follow.py | cut -c1-150
```

<details><summary>Result</summary>

```text
reference 195 start [8, 240, 3] cap 4 hearts 5
fbc nothing; t 255 cost [103.4, 103.4, 103.4] [[165, 222, 3, 0, 2], [76, 222, -2, 0, 2], [163, 222, 3, 0, 2]] 107s
Shell cwd was reset to /w/project
```

</details>

**02:42 Runs Bash**

```sh
cd /tmp/s; cat > bc1.py <<'E'
import pickle; from legs import *; from st import snap; from ref import load; import collections
sd=int(sys.argv[1]); s=snap('mv/a3.txt',[36462])[36462]; F.f_load(s); T=time.time(); rng=np.random.default_rng(sd)
A=[mask(q) for q in ('R','L','.','RB','LB','B','D','DR','DL','DRB','DLB','U')]; bm=Beam(5000,12,2); hp=int(fram[0xc3]); cap=int(fram[0x84])
prune=lambda f:(f[:,12]<hp)|(f[:,11]<cap)|(f[:,4]==15)|((f[:,8]*16+f[:,9])!=0xbc)
b=lambda f:((((f[:,1]).astype(np.int64)*512+(f[:,0]))*32+(f[:,2]+16))*32+(f[:,3]+16))*32+(f[:,7]!=0)*16+f[:,4]; b.cap=1
goal=lambda f:(f[:,1]<=110)&(f[:,0]>=230)
r=bm.run(s,A,lambda f:np.minimum(f[:,0],248)*0.25+np.maximum(0,226-f[:,1])*(f[:,0]>235)*0.1+rng.random(len(f))*[4,8][sd%2],goal,maxsteps=110,k=1,width=5000,prune=prune,bucket=b,collect=300,linger=6) or []; r.sort(key=lambda z:len(z[0]))
C=collections.Counter((len(q),int(f[0]),int(f[1]),int(f[2]),int(f[4])) for q,f in r); print(len(r),sorted(C.items())[:12],f'{time.time()-T:.0f}s','' if r else [bm.front[i][:5].tolist() for i in range(5)])
pickle.dump([(len(q),tuple(q),f[:28].tolist()) for q,f in r],open(f'out/bc1_{sd}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python bc1.py 0; cat f92_1.txt | tail -1; timeout 10 /w/project/shared/bin/team read | tail -20
```

<details><summary>Result</summary>

```text
ValueError: zero-size array to reduction operation minimum which has no identity
nothing new
Shell cwd was reset to /w/project
```

</details>

**02:44 Runs Bash**

```sh
cd /tmp/s; (timeout 400 venv/bin/python bc1.py 0 > bc1_0.txt 2>&1 &); (timeout 580 venv/bin/python follow.py mv/a4.txt 26320 mv/a2.txt:26569:27660 93 1 900 2 f92_1 0.25 80 > f92_1.txt 2>&1 &); (timeout 580 venv/bin/python sched.py mv/a4.txt 26320 - 93 4040 2 2 a92_2 1250:1:900 > a92_2.txt 2>&1 &); sleep 5; cd /w/project/shared; bin/team say - <<'E'
Your two finds (L-shoulder = $20 in $86 for Up doors; $82 = 38 = $26 at cap 4) are lovely, each one is a room.
State of the joint run: 8.4 (271) is in. 9.0 (108) is in, but 9.2 behind it breaks (he comes in on another clock, enemies elsewhere), new search for 9.2 is running. b.0 -> b.d quick exit is in (291 instead of 387 with the loading). Goblin room b.c: he now comes in with 3 px instead of 4, the wall lift there needs a new approach, running too.
For anyone using my engine: it could hang for ever when a door starts a music change (waiting loop at $94xx). Fixed in shared/tools/engine/fast.cpp (line 134, limit now checked inside loops). Please rebuild if you see a process that never comes back.
Hall outside, honest numbers: with one pair of shoes (0.0 at frame 1105, cap 3, no heart lost) he is on the ice at 1105+228. I estimate 200-300 frames over the published start in the end, not the thousands we hoped for. I finish it after the splices.
E
```

<details><summary>Result</summary>

```text
sent as 40
```

</details>

[Previous](together-01.md) · [Next](together-03.md)
