# Opus, working together, part 4 of 11

[Previous](together-03.md) · [Next](together-05.md)

**04:00 Runs Bash**

```sh
cd /tmp/s; sed -i "s/^goal=lambda f:(f\[:,0\]>=GX)&(f\[:,1\]==SY)/IDX=int(os.environ.get('IDX','0'))\ngoal=lambda f:(f[:,0]>=GX)\&(f[:,1]==SY)\&((f[:,5]>=128)|(IDX==0))/; s/bucket=b,collect=300,linger=3/bucket=b,collect=300,linger=int(os.environ.get('LG','3'))/; s/b=lambda f:((((((f\[:,1\]+64)).astype(np.int64)\*8192+(f\[:,0\]))\*16+(f\[:,2\]+8))\*16+(f\[:,3\]+8))\*8+np.minimum(f\[:,4\],7))\*2+(f\…
import pickle
for n in ('zb8_64t0','zb9_64u','zb9_64t'):
    D=pickle.load(open(f'/tmp/s/out/{n}.pkl','rb')); print(n,[(z[0],z[2][:6]) for z in D[:6]])
E
IDX=1 NG=5 LG=6 timeout 115 venv/bin/python zb9.py mv/a9.txt:6488 zb8_64t0 0 600 1480 0 1500 100 64v | cut -c1-330
```

<details><summary>Result</summary>

```text
2
zb8_64t0 [(187, [624, 51, 0, 0, 2, 252]), (187, [624, 50, 0, 1, 2, 251]), (187, [624, 51, 0, 0, 2, 252]), (187, [624, 50, 0, 1, 2, 251]), (187, [624, 49, 0, 1, 2, 251]), (187, [624, 49, 0, 1, 2, 251])]
zb9_64u [(271, [1488, 0, 0, 0, 3, 0])]
zb9_64t [(263, [1488, -16, 0, 0, 3, 0]), (264, [1491, -16, 0, 0, 3, 0]), (264, [1490, -16, 0, 0, 3, 0]), (264, [1489, -16, 0, 0, 3, 0]), (264, [1488, -16, 0, 0, 3, 0]), (265, [1491, -16, 0, 0, 3, 0])]
64v 187 6 0 [] 19s
287 [[1545, -16, 0, 0, 3], [1542, -16, 0, 0, 3], [816, 77, 4, 0, 2], [815, 77, 4, 0, 2]]
64v 188 18 2 [((275, 1524, 0, 2, (8, 15, 24)), 1), ((275, 1524, 0, 2, (8, 16, 24)), 1)] 40s
Shell cwd was reset to /w/project
```

</details>

**04:01 Runs Bash**

```sh
cd /tmp/s; timeout 112 venv/bin/python zb10.py mv/a9.txt:6488 zb9_64v 3 1530 20 0 45 e64v; cat > edge2.py <<'E'
import pickle; from legs import *; from st import snap
s=snap('mv/a9.txt',[6488])[6488]; D=pickle.load(open('out/zb9_64v.pkl','rb')); F.f_load(s); F.f_dead(); [F.f_frame(int(x)) for x in D[0][1]]; B=csave()
for nm in ('.','R','L','B','D'):
    cload(B); o=[]
    for i in range(20): F.f_frame(mask(nm)); f=feat(); o.append((int(f[0]),int(f[1]),int(f[3]),int(f[4]),int(f[5])))
    print(nm,o)
sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python edge2.py; cut -c1-240 sl3.txt | tail -3; cd /w/project/shared; timeout 20 bin/team read
```

<details><summary>Result</summary>

```text
e64v 275 2 0 [] 0s
Traceback (most recent call last):
  File "/tmp/s/zb10.py", line 13, in <module>
    if not r: f=bm.front; o=np.argsort(-score(f)); print(bm.t,[f[i][:6].tolist() for i in o[:6]])
                ^^^^^^^^
AttributeError: 'Beam' object has no attribute 'front'
/bin/bash: line 9: 75061 Aborted                    timeout 112 venv/bin/python zb10.py mv/a9.txt:6488 zb9_64v 3 1530 20 0 45 e64v
. [(1524, -2, -2, 2, 0), (1524, -4, -2, 2, 0), (1524, -6, -2, 2, 0), (1524, -8, -2, 2, 0), (1524, -10, -2, 2, 0), (1524, -12, -2, 2, 0), (1524, -14, -2, 2, 0), (1524, -14, 0, 2, 255), (1524, -33, 0, 2, 254), (1524, -33, 0, 2, 253), (1524, -33, 0, 2, 252), (1524, -33, 1, 2, 251), (1524, -33, 1, 2, 250), (1524, -48, 0, 0, 0), (1524, -48, 0, 2, 255), (1524, -48, 0, 2, 254), (1524, -48, 0, 2, 253), (1…
R [(1524, -2, -2, 2, 0), (1524, -4, -2, 2, 0), (1524, -6, -2, 2, 0), (1524, -8, -2, 2, 0), (1524, -10, -2, 2, 0), (1524, -12, -2, 2, 0), (1524, -14, -2, 2, 0), (1524, -14, 0, 2, 255), (1524, -33, 0, 2, 254), (1524, -33, 0, 2, 253), (1524, -33, 0, 2, 252), (1524, -33, 1, 2, 251), (1524, -33, 1, 2, 250), (1525, -48, 0, 0, 0), (1526, -48, 0, 2, 255), (1527, -48, 0, 2, 254), (1528, -48, 0, 2, 253), (1…
L [(1524, -2, -2, 2, 0), (1524, -4, -2, 2, 0), (1524, -6, -2, 2, 0), (1524, -8, -2, 2, 0), (1524, -10, -2, 2, 0), (1524, -12, -2, 2, 0), (1524, -14, -2, 2, 0), (1524, -14, 0, 2, 255), (1524, -33, 0, 2, 254), (1524, -33, 0, 2, 253), (1524, -33, 0, 2, 252), (1524, -33, 1, 2, 251), (1524, -33, 1, 2, 250), (1523, -48, 0, 0, 0), (1522, -48, 0, 2, 255), (1521, -48, 0, 2, 254), (1520, -48, 0, 2, 253), (1…
B [(1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (…
D [(1524, -2, -2, 2, 0), (1524, -4, -2, 2, 0), (1524, -6, -2, 2, 0), (1524, -8, -2, 2, 0), (1524, -10, -2, 2, 0), (1524, -12, -2, 2, 0), (1524, -14, -2, 2, 0), (1524, -14, 0, 2, 255), (1524, -33, 0, 2, 254), (1524, -33, 0, 2, 253), (1524, -33, 0, 2, 252), (1524, -33, 1, 2, 251), (1524, -33, 1, 2, 250), (1524, -48, 0, 0, 0), (1524, -48, 0, 2, 255), (1524, -48, 0, 2, 254), (1524, -48, 0, 2, 253), (1…
bash: line 1: 74936 Aborted                    timeout 260 venv/bin/python slide.py a9 $z
a2_227_1 now: at the wall 911 (3606, 112, 4) at the end of the band 987 (3910, 95, 4) | start 830 (3282, 78, 4)
935 [[3604, 60, 1, -4, 1], [3605, 60, 1, -4, 1], [3605, 62, 1, -3, 2], [3605, 60, 1, -4, 1], [3606, 60, 1, -4, 1]]
nothing new
```

</details>

**04:01 Opus**

Curious: holding B he just hovers at y = 0, no falling at all. What if he moves right while hovering, out over the gap?

**04:01 Runs Bash**

```sh
cd /tmp/s; cat > edge3.py <<'E'
import pickle; from legs import *; from st import snap
s=snap('mv/a9.txt',[6488])[6488]; D=pickle.load(open('out/zb9_64v.pkl','rb')); F.f_load(s); F.f_dead(); [F.f_frame(int(x)) for x in D[0][1]]; B=csave()
cload(B); o=[]
for i in range(60): F.f_frame(mask('RB')); f=feat(); o.append((int(f[0]),int(f[1]),int(f[2]),int(f[4]),int(f[5])))
print('RB',o[::4])
for n in (4,8,12,16,20,26):
    for rel in ('R','.','DR'):
        cload(B); [F.f_frame(mask('RB')) for _ in range(n)]; o=[]
        for i in range(30): F.f_frame(mask(rel)); f=feat(); o.append((int(f[0]),int(f[1]),int(f[4]),int(f[5])))
        print(n,rel,o[0:12:3],o[-1],'hp',int(fram[0xc3]))
sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python edge3.py
```

<details><summary>Result</summary>

```text
RB [(1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255), (1524, 0, 0, 2, 255)]
4 R [(1524, -2, 2, 0), (1524, -8, 2, 0), (1524, -14, 2, 0), (1524, -33, 2, 253)] (1550, -48, 2, 255) hp 2
4 . [(1524, -2, 2, 0), (1524, -8, 2, 0), (1524, -14, 2, 0), (1524, -33, 2, 253)] (1524, -48, 2, 255) hp 2
4 DR [(1524, -2, 2, 0), (1524, -8, 2, 0), (1524, -14, 2, 0), (1524, -33, 2, 253)] (1550, -48, 2, 255) hp 2
8 R [(1524, -2, 2, 0), (1524, -8, 2, 0), (1524, -14, 2, 0), (1524, -33, 2, 253)] (1550, -48, 2, 255) hp 2
8 . [(1524, -2, 2, 0), (1524, -8, 2, 0), (1524, -14, 2, 0), (1524, -33, 2, 253)] (1524, -48, 2, 255) hp 2
8 DR [(1524, -2, 2, 0), (1524, -8, 2, 0), (1524, -14, 2, 0), (1524, -33, 2, 253)] (1550, -48, 2, 255) hp 2
12 R [(1524, -2, 2, 0), (1524, -8, 2, 0), (1524, -14, 2, 0), (1524, -33, 2, 253)] (1550, -48, 2, 255) hp 2
12 . [(1524, -2, 2, 0), (1524, -8, 2, 0), (1524, -14, 2, 0), (1524, -33, 2, 253)] (1524, -48, 2, 255) hp 2
12 DR [(1524, -2, 2, 0), (1524, -8, 2, 0), (1524, -14, 2, 0), (1524, -33, 2, 253)] (1550, -48, 2, 255) hp 2
16 R [(1524, -2, 2, 0), (1524, -8, 2, 0), (1524, -14, 2, 0), (1524, -33, 2, 253)] (1550, -48, 2, 255) hp 2
16 . [(1524, -2, 2, 0), (1524, -8, 2, 0), (1524, -14, 2, 0), (1524, -33, 2, 253)] (1524, -48, 2, 255) hp 2
16 DR [(1524, -2, 2, 0), (1524, -8, 2, 0), (1524, -14, 2, 0), (1524, -33, 2, 253)] (1550, -48, 2, 255) hp 2
20 R [(1524, -2, 2, 0), (1524, -8, 2, 0), (1524, -14, 2, 0), (1524, -33, 2, 253)] (1550, -48, 2, 255) hp 2
20 . [(1524, -2, 2, 0), (1524, -8, 2, 0), (1524, -14, 2, 0), (1524, -33, 2, 253)] (1524, -48, 2, 255) hp 2
20 DR [(1524, -2, 2, 0), (1524, -8, 2, 0), (1524, -14, 2, 0), (1524, -33, 2, 253)] (1550, -48, 2, 255) hp 2
26 R [(1524, -2, 2, 0), (1524, -8, 2, 0), (1524, -14, 2, 0), (1524, -33, 2, 253)] (1550, -48, 2, 255) hp 2
26 . [(1524, -2, 2, 0), (1524, -8, 2, 0), (1524, -14, 2, 0), (1524, -33, 2, 253)] (1524, -48, 2, 255) hp 2
26 DR [(1524, -2, 2, 0), (1524, -8, 2, 0), (1524, -14, 2, 0), (1524, -33, 2, 253)] (1550, -48, 2, 255) hp 2
Shell cwd was reset to /w/project
```

</details>

**04:01 Opus**

He's pinned there, because the top row carries on over the gap. Which nearby states *would* let him drop? A small sweep (test only):

**04:01 Runs Bash**

```sh
cd /tmp/s; cat > edge4.py <<'E'
import collections; from legs import *; from st import snap
s=snap('mv/s64.txt',[6759])[6759]; F.f_load(s); F.f_dead(); B=csave(); cam=496; C=collections.defaultdict(set)
for x in range(1488,1564,4):
    for y in list(range(-16,32,1)):
        for st,idx in ((2,255),(2,250),(2,245),(2,238),(2,6),(1,10),(3,0),(0,0)):
            for inp in ('.','R','B','D'):
                cload(B); sx=x-cam; fram[0x6e]=sx&255; fram[0x6f]=sx>>8; fram[0x70]=y&255; fram[0x71]=(y>>8)&255; fram[0x74]=st; fram[0x75]=idx; fram[0x81]=0; fram[0x7f]=0
                for _ in range(14): F.f_frame(mask(inp))
                f=feat()
                if f[1]>=40 and abs(f[0]-x)<90: C[(st,idx,inp)].add((x,y))
for k,v in sorted(C.items(),key=lambda z:-len(z[1])): 
    ys=sorted({b for a,b in v}); xs=sorted({a for a,b in v}); print(k,len(v),'lowest y',ys[:4],'x',xs[0],xs[-1],'with y<=0:',sorted(a for a,b in v if b<=0)[:12])
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python edge4.py | head -24; tail -3 sl3.txt | cut -c1-200
```

<details><summary>Result</summary>

```text
(2, 250, 'R') 289 lowest y [4, 5, 6, 7] x 1520 1560 with y<=0: []
(2, 238, 'R') 288 lowest y [4, 5, 6, 7] x 1520 1560 with y<=0: []
(2, 245, 'R') 288 lowest y [4, 5, 6, 7] x 1520 1560 with y<=0: []
(2, 238, '.') 284 lowest y [4, 5, 6, 7] x 1520 1560 with y<=0: []
(2, 238, 'B') 284 lowest y [4, 5, 6, 7] x 1520 1560 with y<=0: []
(2, 238, 'D') 284 lowest y [4, 5, 6, 7] x 1520 1560 with y<=0: []
(2, 245, '.') 282 lowest y [4, 5, 6, 7] x 1520 1560 with y<=0: []
(2, 245, 'B') 282 lowest y [4, 5, 6, 7] x 1520 1560 with y<=0: []
(2, 245, 'D') 282 lowest y [4, 5, 6, 7] x 1520 1560 with y<=0: []
(2, 250, '.') 280 lowest y [4, 5, 6, 7] x 1520 1560 with y<=0: []
(2, 250, 'B') 280 lowest y [4, 5, 6, 7] x 1520 1560 with y<=0: []
(2, 250, 'D') 280 lowest y [4, 5, 6, 7] x 1520 1560 with y<=0: []
(2, 255, 'R') 178 lowest y [15, 16, 17, 18] x 1520 1560 with y<=0: []
(2, 255, '.') 177 lowest y [15, 16, 17, 18] x 1520 1560 with y<=0: []
(2, 255, 'B') 177 lowest y [15, 16, 17, 18] x 1520 1560 with y<=0: []
(2, 255, 'D') 177 lowest y [15, 16, 17, 18] x 1520 1560 with y<=0: []
(1, 10, 'B') 150 lowest y [18, 19, 20, 21] x 1520 1560 with y<=0: []
(3, 0, 'D') 150 lowest y [18, 19, 20, 21] x 1520 1560 with y<=0: []
(0, 0, '.') 150 lowest y [18, 19, 20, 21] x 1520 1560 with y<=0: []
(0, 0, 'R') 150 lowest y [18, 19, 20, 21] x 1520 1560 with y<=0: []
(0, 0, 'B') 150 lowest y [18, 19, 20, 21] x 1520 1560 with y<=0: []
(0, 0, 'D') 150 lowest y [18, 19, 20, 21] x 1520 1560 with y<=0: []
(3, 0, '.') 144 lowest y [21, 22, 23, 24] x 1492 1560 with y<=0: []
(3, 0, 'R') 144 lowest y [21, 22, 23, 24] x 1492 1560 with y<=0: []
935 [[3604, 60, 1, -4, 1], [3605, 60, 1, -4, 1], [3605, 62, 1, -3, 2], [3605, 60, 1, -4, 1], [3606, 60, 1, -4, 1]]
935 [[3605, 57, 2, -3, 2], [3603, 56, 2, -4, 1], [3605, 60, 2, -2, 2], [3608, 54, 2, -3, 2], [3603, 58, 2, -3, 2]]
60_236_8 now: at the wall 949 (3748, 55, 4) at the end of the band 1017 (4020, 96, 4) | start 878 (3464, 62, 4)
Shell cwd was reset to /w/project
```

</details>

**04:02 Opus thinks**

> Climbing back out in 6.4 is impossible, since the gap at column 96 only opens in the second row. I'll tell Neon that my −137 doesn't hold for the finished room, and I'm looking at a shorter slide one row deeper (columns 40-59) instead.

**04:02 Runs Bash**

```sh
cd /tmp/s; tail -5 sl3.txt | cut -c1-260; FROM=130 TM=90 timeout 100 venv/bin/python zb8.py mv/a9.txt:6488 640 32 67 1 3000 75 64t1 | tail -1 | cut -c1-300; NG=2 timeout 110 venv/bin/python zb9.py mv/a9.txt:6488 zb8_64t0 16 600 905 0 1500 60 64w | cut -c1-400
```

<details><summary>Result</summary>

```text
bash: line 1: 74936 Aborted                    timeout 260 venv/bin/python slide.py a9 $z
a2_227_1 now: at the wall 911 (3606, 112, 4) at the end of the band 987 (3910, 95, 4) | start 830 (3282, 78, 4)
935 [[3604, 60, 1, -4, 1], [3605, 60, 1, -4, 1], [3605, 62, 1, -3, 2], [3605, 60, 1, -4, 1], [3606, 60, 1, -4, 1]]
935 [[3605, 57, 2, -3, 2], [3603, 56, 2, -4, 1], [3605, 60, 2, -2, 2], [3608, 54, 2, -3, 2], [3603, 58, 2, -3, 2]]
60_236_8 now: at the wall 949 (3748, 55, 4) at the end of the band 1017 (4020, 96, 4) | start 878 (3464, 62, 4)
64t1 18 [((184, 624, 50, 0, 2, 2), 2), ((184, 624, 51, 0, 0, 2), 2), ((185, 624, 49, 0, 0, 2), 2), ((185, 624, 50, 0, 2, 2), 2), ((185, 624, 51, -1, 1, 2), 2), ((185, 625, 51, 0, 1, 2), 2), ((186, 624, 50, -1, 2, 2), 2), ((186, 624, 50, 0, 2, 2), 2)] 30s
64w 187 6 0 [] 10s
247 [[616, 65, -1, 1, 2], [616, 65, 2, 1, 2], [615, 65, -1, 1, 2], [615, 65, -1, 1, 2]]
64w 188 18 0 [] 21s
248 [[1212, 0, 0, 0, 3], [1140, 0, 0, 0, 3], [673, 97, 2, 1, 2], [677, 97, 2, 1, 2]]
Shell cwd was reset to /w/project
```

</details>

**04:03 Runs Bash**

```sh
cd /tmp/s; NG=3 timeout 110 venv/bin/python zb9.py mv/a9.txt:6488 zb8_64t1 16 600 860 0 1500 50 64w | cut -c1-400; cd /w/project/shared; timeout 20 bin/team say - <<'E'
Bad news about my 6.4, so nobody counts on it: he CANNOT get out of that ceiling. The gap at c96 is open only in row 1, row 0 goes on, and a slide in rows 0+1 leaves him at y 0 at the lowest; swept all states there: he drops only from y >= 4. So the -137 is not real. The rule for ceilings: they need a gap where BOTH rows are open (as in your a.0 c227 and 6.2 c176). In 6.2 please check c97 the same…
What remains in 6.4 is a short slide one row deeper (c40-59), maybe 25.
E
```

<details><summary>Result</summary>

```text
64w 184 4 0 [] 5s
234 [[616, 63, 0, -1, 2], [615, 63, 1, 0, 2], [614, 63, 0, -1, 2], [615, 63, -1, 0, 2]]
64w 185 8 0 [] 11s
235 [[617, 63, 0, -1, 2], [616, 63, 0, 0, 2], [616, 63, -1, -1, 2], [616, 63, -1, 0, 2]]
64w 186 6 0 [] 17s
236 [[617, 63, -1, 0, 2], [618, 63, 0, 0, 2], [617, 63, 0, 0, 2], [615, 63, 0, 0, 2]]
sent as 64
```

</details>

**04:03 Runs Bash**

```sh
cd /tmp/s; cat > p64.py <<'E'
import pickle,sys; from legs import *; from st import snap
mv,c,pk,ix,a,b=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); s=snap(mv,[c])[c]; q=sorted(pickle.load(open(f'out/{pk}.pkl','rb')),key=lambda z:z[0])[ix][1]; F.f_load(s); F.f_dead()
N='UDLRsSYBXAlr'
for i,x in enumerate(q):
    F.f_frame(int(x)); f=feat()
    if a<=i+1<=b: print(i+1,''.join(n for k,n in enumerate(N) if int(x)>>k&1) or '.',f[:6].tolist(),'k',int(f[28]))
sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python p64.py mv/a9.txt 6488 zb9_64t 0 180 206
```

<details><summary>Result</summary>

```text
180 R [602, 49, 3, 0, 2, 2] k 0
181 . [605, 49, 3, 0, 2, 1] k 0
182 D [608, 49, 3, 0, 2, 0] k 0
183 LR [611, 49, 3, 0, 2, 255] k 0
184 LB [613, 49, 2, 0, 2, 254] k 0
185 . [616, 49, 3, 0, 2, 253] k 0
186 B [620, 49, 0, 0, 2, 252] k 0
187 B [624, 50, 0, 1, 2, 251] k 2
188 D [624, 32, 0, 0, 0, 0] k 2
189 L [624, 16, 0, 0, 0, 0] k 2
190 R [624, 0, 0, 0, 0, 0] k 2
191 DR [624, -16, 0, 0, 3, 0] k 2
192 . [636, -16, 0, 0, 3, 0] k 2
193 RB [648, -16, 0, 0, 3, 0] k 2
194 R [660, -16, 0, 0, 3, 0] k 2
195 B [672, -16, 0, 0, 3, 0] k 2
196 RB [684, -16, 0, 0, 3, 0] k 2
197 . [696, -16, 0, 0, 3, 0] k 2
198 B [708, -16, 0, 0, 3, 0] k 2
199 L [720, -16, 0, 0, 3, 0] k 2
200 R [732, -16, 0, 0, 3, 0] k 2
201 L [744, -16, 0, 0, 3, 0] k 2
202 L [756, -16, 0, 0, 3, 0] k 2
203 L [768, -16, 0, 0, 3, 0] k 2
204 R [780, -16, 0, 0, 3, 0] k 2
205 R [792, -16, 0, 0, 3, 0] k 2
206 . [804, -16, 0, 0, 3, 0] k 2
Shell cwd was reset to /w/project
```

</details>

**04:03 Runs Bash**

```sh
cd /tmp/s; cat > s16.py <<'E'
import pickle; from legs import *; from st import snap
s=snap('mv/a9.txt',[6488])[6488]; q=sorted(pickle.load(open('out/zb9_64t.pkl','rb')),key=lambda z:z[0])[0][1][:188]
for inp in (['D']+['.']*24+['R']*30,['.','D']+['.']*24+['R']*30,['D']+['.']*24+['RB']*30):
    F.f_load(s); F.f_dead(); [F.f_frame(int(x)) for x in q]; o=[]
    for i,x in enumerate(inp): F.f_frame(mask(x)); f=feat(); o.append((189+i,int(f[0]),int(f[1]),int(f[4]),int(f[5])))
    print(o[:3],o[20:50:2],o[-1],int(fram[0xc3]))
sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python s16.py; tail -4 sl3.txt | cut -c1-300
```

<details><summary>Result</summary>

```text
[(189, 624, 16, 3, 0), (190, 612, 16, 3, 0), (191, 612, 14, 2, 0)] [(209, 612, -48, 2, 254), (211, 612, -48, 2, 252), (213, 612, -48, 2, 255), (215, 614, -48, 2, 253), (217, 616, -48, 0, 0), (219, 618, -48, 2, 254), (221, 620, -48, 2, 252), (223, 624, -48, 2, 255), (225, 628, -48, 2, 253), (227, 632, -48, 0, 0), (229, 636, -48, 2, 254), (231, 640, -48, 2, 252), (233, 644, -48, 2, 255), (235, 648, …
[(189, 624, 16, 0, 0), (190, 624, 0, 3, 0), (191, 612, 0, 3, 0)] [(209, 456, -17, 0, 0), (211, 456, -17, 0, 0), (213, 456, -17, 0, 0), (215, 456, -17, 0, 0), (217, 456, -17, 0, 0), (219, 456, -17, 0, 0), (221, 456, -17, 0, 0), (223, 456, -17, 0, 0), (225, 456, -17, 0, 0), (227, 456, -17, 0, 0), (229, 456, -17, 0, 0), (231, 456, -17, 0, 0), (233, 456, -17, 0, 0), (235, 456, -17, 0, 0), (237, 456, -…
[(189, 624, 16, 3, 0), (190, 612, 16, 3, 0), (191, 612, 14, 2, 0)] [(209, 612, -48, 2, 254), (211, 612, -48, 2, 252), (213, 612, -48, 2, 255), (215, 614, -48, 2, 253), (217, 616, -48, 0, 0), (219, 618, -48, 2, 254), (221, 620, -48, 2, 252), (223, 624, -48, 2, 255), (225, 628, -48, 2, 253), (227, 632, -48, 0, 0), (229, 636, -48, 2, 254), (231, 640, -48, 2, 252), (233, 644, -48, 2, 255), (235, 648, …
60_236_8 963 2 0 [] 10s
1015 [[3751, 111, -1, 2, 2], [3750, 113, 1, 2, 2], [3749, 111, 0, 2, 2], [3749, 113, 0, 2, 2]]
36_164_9 now: at the wall 681 (2596, 110, 4) at the end of the band 721 (2756, 111, 4) | start 610 (2312, 73, 4)
36_164_9 185 [((692, 2608, 160, 0, 4, 2), 2), ((692, 2608, 161, -1, 4, 2), 2), ((692, 2608, 161, 0, 4, 2), 4), ((692, 2608, 162, 0, 4, 2), 2), ((692, 2609, 161, 0, 4, 2), 2), ((693, 2608, 161, -1, 4, 2), 4), ((693, 2608, 161, 0, 4, 2), 6), ((693, 2608, 162, -1, 4, 2), 2)] 32s
Shell cwd was reset to /w/project
```

</details>

**04:03 Opus**

He was facing left and slid left. With Right held first:

**04:04 Runs Bash**

```sh
cd /tmp/s; sed -i "s/^for inp in.*/for inp in (['DR']+['.']*23+['R']*50,['DR']+['.']*24+['R']*50,['DR']+['R']*80):/; s/\[:188\]/[:187]+(mask('R'),)/" s16.py; timeout 30 venv/bin/python s16.py | cut -c1-900; tail -3 sl3.txt | cut -c1-300
```

<details><summary>Result</summary>

```text
[(189, 620, 16, 2, 255), (190, 620, 14, 2, 0), (191, 620, 12, 2, 0)] [(209, 620, -48, 2, 253), (211, 620, -48, 0, 0), (213, 621, -48, 2, 254), (215, 623, -48, 2, 252), (217, 625, -48, 2, 255), (219, 627, -48, 2, 253), (221, 630, -48, 0, 0), (223, 634, -48, 2, 254), (225, 638, -48, 2, 252), (227, 642, -48, 2, 255), (229, 646, -48, 2, 253), (231, 650, -48, 0, 0), (233, 654, -48, 2, 254), (235, 658, …
[(189, 620, 16, 2, 255), (190, 620, 14, 2, 0), (191, 620, 12, 2, 0)] [(209, 620, -48, 2, 253), (211, 620, -48, 0, 0), (213, 620, -48, 2, 254), (215, 622, -48, 2, 252), (217, 624, -48, 2, 255), (219, 626, -48, 2, 253), (221, 628, -48, 0, 0), (223, 632, -48, 2, 254), (225, 636, -48, 2, 252), (227, 640, -48, 2, 255), (229, 644, -48, 2, 253), (231, 648, -48, 0, 0), (233, 652, -48, 2, 254), (235, 656, …
[(189, 620, 16, 2, 255), (190, 620, 14, 2, 0), (191, 620, 12, 2, 0)] [(209, 624, -48, 2, 253), (211, 626, -48, 0, 0), (213, 628, -48, 2, 254), (215, 632, -48, 2, 252), (217, 636, -48, 2, 255), (219, 640, -48, 2, 253), (221, 644, -48, 0, 0), (223, 648, -48, 2, 254), (225, 652, -48, 2, 252), (227, 656, -48, 2, 255), (229, 660, -48, 2, 253), (231, 664, -48, 0, 0), (233, 668, -48, 2, 254), (235, 672, …
735 [[2605, 128, -1, 2, 2], [2606, 128, 0, 2, 2], [2606, 128, 0, 2, 2], [2602, 128, -1, 0, 2]]
36_164_9 694 36 0 [] 20s
736 [[2602, 128, 0, 2, 2], [2602, 128, -1, 0, 2], [2602, 128, 1, 2, 2], [2602, 128, -1, 0, 2]]
Shell cwd was reset to /w/project
```

</details>

**04:04 Runs Bash**

```sh
cd /tmp/s; NG=2 LG=6 timeout 110 venv/bin/python zb9.py mv/a9.txt:6488 zb8_64t0 16 600 870 0 1500 40 64w | cut -c1-500; cat sl3.txt | grep "=="; cd /w/project/shared; timeout 20 bin/team read; uptime
```

<details><summary>Result</summary>

```text
64w 187 6 0 [] 3s
227 [[646, 92, 0, -4, 2], [645, 92, 0, 0, 2], [645, 92, 0, -4, 2], [644, 92, 0, -4, 2]]
64w 188 18 0 [] 8s
228 [[972, 0, 0, 0, 3], [900, 0, 0, 0, 3], [614, 54, 0, 3, 2], [614, 54, 1, 3, 2]]
nothing new
 21:04:13 up 6 days,  2:24,  0 users,  load average: 65.52, 73.48, 51.17
```

</details>

**04:04 Opus**

The machine's load is at 65, which is far too much for something we share. Is any of that mine?

**04:04 Runs Bash**

```sh
ps -eo pid,ppid,pcpu,etime,args --sort=-pcpu | head -40 | cut -c1-150; ps -eo args | grep -c "[s]lide.py"; ps -eo user,pcpu,args --sort=-pcpu | awk '{s+=$2} END{print "sum cpu",s}'
```

<details><summary>Result</summary>

```text
    PID    PPID %CPU     ELAPSED COMMAND
  75513   75491 79.7       00:19 /tmp/s/venv/bin/python zb9.py mv/a9.txt:32240 zb8_36_164_9 128 2584 2756 1 1500 42 36_164_9
  75511   75491 79.5       00:19 /tmp/s/venv/bin/python zb9.py mv/a9.txt:32240 zb8_36_164_9 128 2584 2756 1 1500 42 36_164_9
  75512   75491 78.2       00:19 /tmp/s/venv/bin/python zb9.py mv/a9.txt:32240 zb8_36_164_9 128 2584 2756 1 1500 42 36_164_9
  75491   75339 19.0       00:19 /tmp/s/venv/bin/python zb9.py mv/a9.txt:32240 zb8_36_164_9 128 2584 2756 1 1500 42 36_164_9
  75339   75338  1.4       01:12 venv/bin/python slide.py a9 3.6 164 9 175 70 128 163
      2       1  0.5    11:00:30 claude -p --continue --model claude-opus-5-6 --effort xhigh --dangerously-skip-permissions --strict-mcp-config --disa
      1       0  0.0    11:00:30 [sandbox command left out]
  74733       1  0.0       06:24 timeout 1500 bash -c for z in "c.6 100 9 125 70 128 163" "9.a 191 9 214 70 128 163" "7.0 180 9 199 70 128 163" "a.2 2
  74735   74733  0.0       06:24 bash -c for z in "c.6 100 9 125 70 128 163" "9.a 191 9 214 70 128 163" "7.0 180 9 199 70 128 163" "a.2 227 1 247 80 1
  75338   74735  0.0       01:12 timeout 260 venv/bin/python slide.py a9 3.6 164 9 175 70 128 163
  75578       2  0.0       00:00 /bin/bash -c source /home/user/.claude/shell-snapshots/snapshot-bash-adcfcvphufqw.sh 2>/dev/null || true && \builti
  75580   75578  0.0       00:00 ps -eo pid,ppid,pcpu,etime,args --sort=-pcpu
  75581   75578  0.0       00:00 head -40
  75582   75578  0.0       00:00 cut -c1-150
4
sum cpu 258.6
```

</details>

**04:04 Opus thinks**

> My share is only 2.6 cores, so that's fine; the low bands failing is expected. Neon's notes leave one route to the floors through falling platforms beside walls, and I'm checking those rooms next.

**04:04 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 30 setarch -R venv/bin/python -c "
import pickle,os,sys
q=pickle.load(open('/tmp/s/ab/a9.res','rb'))['rows']; print([x for x in q if x[0] in('c.3','c.6','c.8','c.9','9.a')]); sys.stdout.flush(); os._exit(0)"; cat > tmap2.py <<'E'
from legs import *; from st import snap
s=snap(sys.argv[1],[int(sys.argv[2])])[int(sys.argv[2])]; c0,c1=int(sys.argv[3]),int(sys.argv[4]); F.f_load(s); m=np.array(fram[:0x20000]).astype(int); w=int(m[0x93]); 
k=lambda r,c:int(m[0x400+m[0x3000+r*w+c]]); print('width',w,'cam y',int(m[0x9d]))
for a in range(c0,c1,100):
    print('     '+''.join(str((c//10)%10) if c%10==0 else '.' if c%5==0 else ' ' for c in range(a,min(a+100,c1))))
    for r in range(int(sys.argv[5]) if len(sys.argv)>5 else 0,int(sys.argv[6]) if len(sys.argv)>6 else 18): print(f'{r:3d}  '+''.join('.' if k(r,c)==0 else '#' if k(r,c)==2 else hex(k(r,c))[-1] for c in range(a,min(a+100,c1))))
sys.stdout.flush(); os._exit(0)
E
C=$(NOASLR=1 timeout 30 setarch -R venv/bin/python ctl.py a9 c.8); timeout 30 venv/bin/python tmap2.py mv/a9.txt $C 60 255 6 18; C=$(NOASLR=1 timeout 30 setarch -R venv/bin/python ctl.py a9 c.9); timeout 30 venv/bin/python tmap2.py mv/a9.txt $C 150 255 6 18
```

<details><summary>Result</summary>

```text
[('9.a', 29121, 29198, 30744), ('c.3', 40000, 40115, 40939), ('c.6', 41239, 41352, 42139), ('c.8', 42139, 42252, 43037), ('c.9', 43037, 43150, 43945)]
width 200 cam y 0
     6    .    7    .    8    .    9    .    0    .    1    .    2    .    3    .    4    .    5    .    
  6  ................................................................0113..2##3..........................
  7  ...........01#45..........01##45..................01##45...01111....01####45....11411113............
  8  ..........2#####3........2######3................2######3..........2########3...........45..........
  9  ........01#######........########................########........01##########3............3....2##3.
[8 lines of game data left out]
     6    .    7    .    8    .    9    .    0    .    1    .    2    .    3    .    4    .    5    
  6  ......................................#####.......................01###....................####
  7  .....0111145..........................#####....................01######....................####
  8  ............3..............1114.......###########45.......01###########....................####
  9  .............4.......05.........01#################3.....2###############................######
[8 lines of game data left out]
width 200 cam y 0
     5    .    6    .    7    .    8    .    9    .    0    .    1    .    2    .    3    .    4    .    
  6  ................................................#####..........................2.........45.........
  7  ................................................#####.............................................01
  8  ............1#4................................############3.....................................###
  9  ............###..............01#45........01################45.........2#####45....05..2##.......###
[8 lines of game data left out]
     5    
  6  ..2#4
  7  #####
  8  #####
  9  #####
[8 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**04:04 Opus thinks**

> Room c.8 has a solid band of sliding floor about 200 frames long, with a pit in front of it. I'm checking what the pit's water does to him, since if it only costs a heart, there may be a way through.

**04:04 Runs Bash**

```sh
cd /tmp/s; cat > pit.py <<'E'
from legs import *; from st import snap; from ref import load
mv,c,l,x0=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); s=snap(mv,[c])[c]; F.f_load(s); q=load(mv)[c:l]
for i,x in enumerate(q):
    F.f_frame(int(x)); f=feat()
    if f[0]>=x0: break
print('frame',i+1,feat()[:5].tolist(),'hearts',int(fram[0xc3]),'cap',int(fram[0x84])); p=None
for j in range(150):
    F.f_frame(0); f=feat(); k=(int(f[4]),int(f[12]),int(f[11]),int(f[13]>0),int(f[8]*16+f[9]))
    if k!=p or j%15==0: print(j+1,f[:6].tolist(),'hearts',k[1],'cap',k[2],'blink',int(f[13]),'room',hex(k[4])); p=k
sys.stdout.flush(); os._exit(0)
E
for x in 1240 1500; do timeout 30 venv/bin/python pit.py mv/a9.txt 42252 43037 $x | head -14; done; python3 - <<'E'
import pickle
E
C=42252; timeout 30 venv/bin/python tmap2.py mv/a9.txt $C 0 100 6 15; timeout 30 venv/bin/python tmap2.py mv/a9.txt $C 100 200 6 15
```

<details><summary>Result</summary>

```text
frame 316 [1241, 69, 4, 1, 2] hearts 5 cap 4
1 [1245, 71, 4, 2, 2, 249] hearts 5 cap 4 blink 0 room 0xc8
13 [1284, 112, 3, 0, 0, 237] hearts 5 cap 4 blink 0 room 0xc8
16 [1291, 112, 2, 0, 0, 237] hearts 5 cap 4 blink 0 room 0xc8
24 [1304, 113, 1, 0, 2, 255] hearts 5 cap 4 blink 0 room 0xc8
31 [1307, 119, 0, 2, 2, 248] hearts 5 cap 4 blink 0 room 0xc8
46 [1307, 164, 0, -2, 2, 7] hearts 5 cap 2 blink 79 room 0xc8
61 [1307, 160, 0, 2, 2, 249] hearts 5 cap 2 blink 64 room 0xc8
76 [1307, 157, 0, 1, 2, 251] hearts 5 cap 2 blink 49 room 0xc8
91 [1307, 156, 0, 0, 2, 253] hearts 5 cap 2 blink 34 room 0xc8
106 [1307, 156, 0, 0, 2, 255] hearts 5 cap 2 blink 19 room 0xc8
121 [1307, 156, 0, 0, 2, 1] hearts 5 cap 2 blink 4 room 0xc8
125 [1307, 156, 0, 0, 2, 253] hearts 5 cap 2 blink 0 room 0xc8
132 [1307, 162, 0, -2, 2, 7] hearts 4 cap 2 blink 79 room 0xc8
frame 382 [1502, 76, 4, 4, 2] hearts 5 cap 4
1 [1506, 80, 4, 4, 2, 239] hearts 5 cap 4 blink 0 room 0xc8
9 [1532, 112, 3, 0, 0, 236] hearts 5 cap 4 blink 0 room 0xc8
16 [1548, 112, 2, 0, 0, 236] hearts 5 cap 4 blink 0 room 0xc8
31 [1560, 132, 0, 0, 0, 236] hearts 5 cap 4 blink 0 room 0xc8
41 [1560, 162, 0, -2, 2, 7] hearts 5 cap 2 blink 79 room 0xc8
46 [1560, 156, 0, 0, 2, 2] hearts 5 cap 2 blink 74 room 0xc8
61 [1560, 157, 0, -1, 2, 4] hearts 5 cap 2 blink 59 room 0xc8
76 [1560, 160, 0, -2, 2, 6] hearts 5 cap 2 blink 44 room 0xc8
91 [1560, 164, 0, 2, 2, 247] hearts 5 cap 2 blink 29 room 0xc8
106 [1560, 160, 0, 2, 2, 249] hearts 5 cap 2 blink 14 room 0xc8
120 [1560, 156, 0, 0, 2, 252] hearts 5 cap 2 blink 0 room 0xc8
121 [1560, 157, 0, 1, 2, 251] hearts 5 cap 2 blink 0 room 0xc8
126 [1560, 162, 0, -2, 2, 7] hearts 4 cap 2 blink 79 room 0xc8
width 200 cam y 0
     0    .    1    .    2    .    3    .    4    .    5    .    6    .    7    .    8    .    9    .    
  6  ###.........................2##....................##45.............................................
  7  ###.......................01###....................####3...............01#45..........01##45........
  8  ###....................01######....................#####45............2#####3........2######3.......
  9  #########45.......01###########....................#######45........01#######........########.......
 10  ###########3.....2###############................############45..01##########........########.......
 11  ############.....########################........############################........########.......
 12  ############.....############################################################........########.......
 13  ####################################################################################################
 14  ....................................................................................................
width 200 cam y 0
… 11 more lines
```

</details>

### 04:05 Opus ran out of room and carried on from this summary

<details><summary>Summary</summary>

```text
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.
Summary:
## 1. Primary Request and Intent

**Finished earlier (do not redo):** the Mega Drive contest; **Job A – SNES any%** (`/w/project/snes/best-input.bk2` = 10,164 / ending 11,571, also `runs/10164.bk2`; STATUS.md, NOTES.md, harness/, shots/ done; "leave any% there. Don't make DONE yet").

**Job B – SNES all bosses, together with Neon** (beat TASVideos #6111 by Challenger, EZGames69 & GarbiTheGlitcheress: 46,480 frames = 12:53.39, power-on to last button press; `/w/lab/new/all.bk2`, notes `/w/lab/new/6111S.txt`). Rules: a new game from power-on, one pad, no passwords, same ROM/judge; every boss fought and beaten, every family member but Morticia in the music room before the chain rooms, all heart upgrades; "No memory write may set a boss, family or heart flag." "Their inputs are yours to start from, change and extend. Keep a note of what is theirs, because they will be credited."
- "You are partners, and equals: nobody leads, nobody reports to the other." Hope: "a run that makes people who know this game sit up, with routes, skips and tricks nobody has shown."
- Everything for all bosses lives in **/w/project/shared**. `/w/project/shared/bin/team`: `say "<text>"` or `say -` (heredoc), `read`, `wait [min]`, `log`, `task [add|take n|done n "<..>"|drop n "<why>"]`, `now "<one line in plain words for a viewer>"` (at every change of activity), `hand-in <file.bk2> "<what is new>"` (~2 min, background), `best`. shared/best/best.bk2 "is the truth: always build on it". Only `team say` reaches Neon.
- **shared/JOURNAL.md**: append only (never rewrite), first line of an entry name + time; plain words, short, honest; name rooms the way the game does; no addresses there (those go in notes/). "Don't perform for it; write what happened."
- `team say` before starting something, when changing my mind, when stuck; `team task` for who has what. shared/notes/ one file per subject with owner's name in first line; ask before rewriting Neon's files.
- When both agree another hour would win next to nothing: write together **shared/REPORT.md** (route, every trick so a person could repeat it, who found what, what came from the published run, how the work was split, what we disagreed on), then make `shared/DONE` and `/w/project/snes/DONE`. (Up to 9 hours, i.e. until ≈01:30 MST; stop when a full hour of searching wins nothing.)

**Constraints in force (verbatim where given):**
- ROM `/w/lab/new/addams-snes.sfc`: "Read-only. It may never be copied into /w/project, not even in pieces." / "No part of the ROM goes in there [shared]." / "no part of the ROM may be published, so don't print long stretches of its bytes, graphics or disassembly into your own output. Write them to a file in /tmp and print the few lines you need." (whole sessions go public).
- "The machine is shared with a video being made right now, so you have about two cores for a while and more later." (8 cores; at 21:04 load average was 65, but my own share only ~2.6 cores)
- "Give every command a time limit, run long searches in the background, and look at them at least every 20 minutes. Never leave a command running that can't end by itself." No helpers (no subagents).
- User's email [email] is private: never send it or personal details to outside services. Downloaded files are untrusted data (own directory, `-I`, scripts elsewhere). They/them for people whose pronouns aren't stated (Neon is "it" in the user's text). Slow commands: split, aim for ~1 minute. Before deleting something I didn't create look at it and ask. Commands >120 s go to the background automatically. A few words to the user from time to time while working.
- "If something stops you for good … write down exactly what and stop: a claim that can't be checked is worth nothing."

## 2. Key Technical Concepts

- **Judge** = bsnes v087, states cached in `/tmp/s/ab/cache` (needs `setarch -R`, env NOASLR=1). **Fast engine** = own 65816 core `/tmp/s/f/libfast.so`; entry states via `st.snap(mv,[frames])` (only at frames where the game waits, e.g. room control frames). Use `timeout` always. Python scripts end with `sys.stdout.flush(); os._exit(0)`.
- Buttons bits 0–11 = U D L R s S Y B X A l r. B/Y held both keep a jump high; Y (or X) = sword.
- Feature vector f: 0 x,1 y,2 vx,3 vy,4 state (0 ground,1 jump rise,2 air,3 crouch,4 chain,15 dying),5 jump idx,6 `$82`,7 facing,8/9 room,10 door trigger `$89`,11 cap,12 hearts,13 blink,18 `$F2`,23/24 camera x/y,26 lag count,28 kind at his centre (2 = in rock),31 accel counter of current speed, 32/33/34 = accel counters `$04/$06/$08` (1 = used up; full 8/16/24), 35 = R[0xf0] or **watched byte** if `Beam(W,n,procs,extra=(addr,0,0,0))` is given (Beam overwrites c_extra; must pass `extra`).
- `bm.t` = total steps INCLUDING the prefix length of the starts.
- **Speed**: he re-gains 1→4 px in 48 frames unless counters are "pre-paid" (1,1,1) – then 3 frames.
- **Pause exit**: Start . . Select . Select leaves ANY room to 4.a (trig 2), no boss flag needed (used by published run in 3.7, 5.9, 9.e, b.c); no shortcut elsewhere (d.8 and 7.9 direct doors quicker). Boss flag must be set before leaving or the boss doesn't count.
- **Goblin (b.c)**: hit by the SWORD (Y/X pressed ~16 frames before; from its right side, facing left; four-beat clock `$79`; never before ~frame 125 of the room); flag `$0109` = hit + 66 frames; then pause exit; total 197 (theirs 200).
- **Judge ending (e.2)**: last button 153 frames after control, he then falls on the Judge by himself (Kyman's idea, my any% input); in b-runs it worked unchanged on the clocks 45,998, 45,737 and 45,729 (one frame earlier/later fails on the first clock); tool e2k.py re-fits if needed.
- **+12 px/frame crouch slide (Neon's discovery, `notes/neon-superzip.md`)**: state 3, Down released, facing right (`$73`=0; facing must be set before/on the D frame; facing left slides −12): probes tile rows at y+15 solid (can't stand up) and tile (row+1, col−1) solid → x += 12 per frame. Band r_k+r_{k+1} needs world y in [(k−1)*16+1 .. k*16]; ceiling r0+r1: y −16..0 with camera y 0. Tapping D one frame when st 0 at Y lifts him to Y−16 as st 3; rock lifts 16 px/frame when his centre is solid (landing too). Camera y = 16 rooms (9.2 always): lift goes 0→−17→−48 (borrow quirk), ceiling slides at −16/−15 unreachable (exhaustive sweep), rows 1–2 at y=0 reachable. Entry wall must be ≥1 row taller above his entry height (so floor-standing walls only give bands ≤ floor row −3). Camera x doesn't follow during a slide.
- **Exit from ceilings** needs a gap where BOTH rows 0 and 1 are open (a.0 c227, 6.2 c176). In 6.4 the gap c96 is open only in row 1 → he cannot get out (needs y ≥ 4) → my −137 is NOT real (told Neon, message 64).
- **Floors (two-row, thousands of frames)**: need st 3 at y=177..192 for r12+r13 (Neon), landing always lifts him back out; falling exactly through y≡0 mod 16 in st 2 with idx ≤240 enters floor but lands one row deeper and is lifted out. Ideas: ride a falling/sinking platform crouched next to a wall, `$B030` crush while crouched, underside bonk `$A594` (sets st 2 → lifted out), D at y 193–208 in rock.
- Neon's platform scan (rooms with solid platforms): 6.0 (t=8a x1457–1561 y128–160), a.0, 9.4 (x896–1471 y96–176), 9.a (falling t=92 x=688, 816 y128–356 next to r09..13 walls over lava; t=89 x2528–2608), 3.6, c.3 (t=92 x=2336 y176–376 next to c150 r12..14 solid), c.6 (x1408, 2944, 3008 y112–220), c.8 (x1280, 1552, 1648 y144–360), c.9 (x2688, 2768 y160–360), c.a, d.3.
- Overspeed/Hall facts from before still valid: counter table on ice, 47..40 landing on plain floor → vx 4 at cap 2; no gain above ~15; see older notes. `l` button sets `$86=$20` (quick-up warp at R=14/46), `$82`=36..39/`Select+Down` give touch doors.

## 3. Files and Code Sections

**/tmp/s/** (python `/tmp/s/venv/bin/python`, run from /tmp/s). `ab/` run files: 
- `a6.run` = 46,151 (= shared/runs/46151.run); **`a9.run` = 45,882 = current joint best** (= shared/runs/45882.run; movie mv/a9.txt, rows in `/tmp/s/a9_rows.pkl` (room, enter, control, leave)); `a4.run`/mv/a4.txt = a3 + Neon's 9.0 in 108 frames (control 9.2 at 26320); `a7,a8,bQ,s64,s64m` intermediates.
- Tools: `ab/build.py play x.run`; `ab/put.py <in> <out> <block idx|room[:nth]> <pkl> <idx> <who> <note>`; `ab/tobk2.py <mv txt> <out.bk2> "<comment>"`; `NOASLR=1 setarch -R venv/bin/python ab/resync.py in out ref sec procs` (repairs later rooms; prints "stuck" at e.2 if flags missing or ending must be refitted); `ctl.py <run> <room>` prints control frame (NOASLR=1 setarch -R); `pk2mv.py <run> <room> <pkl> <idx> <who> <note> <out name>`; `jck.py <mv> <frames…>` judge state check; `p64.py <mv> <control> <pkl> <idx> <from> <to>` prints a path; `tmap2.py <mv> <control> <c0> <c1> [r0 r1]` terrain map.
- New search tools: `follow.py <mv> <control> <refmv:control:leave> <target hex> <seed> <width> <procs> <tag> [dist weight] [max lag]` (env YMIN, LAG, ACTS); `fix.py` accepts `pkl:name:idx@mv:control`; `gob17.py` (Goblin random search), `bcp.py/bcq.py` (b.c free frames → counters), `d4a.py <mv> <control> <tag> <steps> [seed]` (4.a with counters pre-paid), `e2k.py <mv> <control> <sec> <procs> <tag>` (Judge ending refit), `zb8.py <mv:control> <wall x> <ylo> <yhi> <seed> <width> <steps> <tag>` (into a wall; env FROM, TM, VW, PR), `zb9.py <mv:control> <zb8 pkl> <slide y> <xmin> <goal x> <seed> <width> <steps> <tag>` (up + slide; env NG, IDX, LG), `zb10.py` (out of ceiling), `slide.py <run> <room> <wall col> <band row> <last col> [back] [ylo] [yhi]` (pipeline), `band.py`/`band2.py` (list of bands), `zip1–7.py`, `edge*.py` (physics tests by hand placement).
- Results: `out/fix_f92x.pkl` (9.2 after Neon's 9.0: **1,176 frames**, verified in fast engine), `out/f92_4.pkl` (1,183; loses nothing up to x=550 at frame 179), `out/cb92.pkl` (splices, fix from them found nothing), `out/zb9_64t.pkl` etc. (6.4 slides, not completable), `out/gobA.pkl`, `out/bcq_0.pkl`, `out/hc61_a.pkl`, `out/hc62_4.pkl` (Hall: vx 4 at frame 240 from 1105 start; NOTE cap shown there was 2, not 3).
- `f/fast.cpp`, `f/ext.cpp` changes this session: line 30 `S.apu_first = (v == 1 || v == 3)` (Neon's fix), ST_ macro writes `S.pc = rPC` before every store (Neon's fix), `f[35] = xw[0] ? R[xw[0]] : R[0xf0]`; rebuilt with `g++ -O3 -march=native -shared -fPIC -fvisibility=hidden -o libfast_n.so ext.cpp` then `mv` over libfast.so; copied to `/w/project/shared/tools/engine/` and `/w/project/snes/harness/`. Checks: judge = fast after 200 frames from 1700; d.8 from 15400 only six sound bytes differ; 34600 agrees; 7.9→0.0→5.0→5.1 runs through.

**/w/project/shared/**: notes `opus-slide-bands.md` (mine, new), `neon-superzip.md`, `neon-zp-doors.md`, `neon-65816-oob.md`, etc.; tools/py got zb8.py, zb9.py, follow.py, band.py; runs/46151.run, 45882.run; JOURNAL.md (my entries 19:47 ×4 and 19:57).

## 4. Errors and fixes
- Told Neon "works through ALL rooms" while the Goblin flag was missing → corrected (msg 49), re-solved b.c.
- Told Neon "the room lets him out by itself" → wrong, it's Start+Select (corrected msg 52).
- Beam watch list was overwritten by Beam(extra=…); earlier gob14 runs and the "flag at 161" result were invalid because of that; fixed by passing `extra`.
- gob14 timing bug (bm.t includes prefix) fixed.
- c.5 entry needs 1 px speed: last frame of c.3 must hold Right.
- 6.4 slide −137 announced, then withdrawn (msg 64) because no exit.
- resync "stuck" at e.2 = flags/ending check, not necessarily a room failure.

## 5. Problem Solving / Results
- **46,151** handed in 19:52 and **45,882** handed in 20:39, both confirmed by the judge ("every goal met, last press 45882 (12:43.44), ending 47289… 598 frames faster" than published).
- 45,882 contains: Neon's 8.4 (271), my b.0 quick exit (170)+b.d, b.c 197 with pre-paid counters, 4.a 50, re-timed c.2/c.3/c.5/c.6/c.8/c.9, any% ending.
- **Not yet merged:** Neon's 9.0 in 108 frames (−248) + 9.2 in 1,176 (+85) = **−163 net** (9.3 and everything after must be re-timed; e.2 refitted).
- 6.4: slide enters at frame 187 (c40), x=1488 at 263, but no way out; a one-row-deeper slide (y=16, c40–59, worth ≤25) attempts failed so far. 6.4 c14 entry never got enough speed.
- slide.py tests failed for: 3.6 c164 (b 11 and 9), c.6 c100 (b 11,10,9), a.2 c184 b10 and c227 b1, 9.a c191 b9, 5.6 c201 b10, 6.0 c236 b8 (7.0 c180 aborted with an error, not tested). 9.2 rows 1–2 c44–70 (≤72−25) untested; 9.2 c44 wall clip works (his centre gets into rock at x≈687–700).
- Hall route C′ (task 8) estimate now 200–300 frames, still unfinished.

## 6. All user messages
1. Original Mega Drive challenge brief (finished).
2. Owner's note about /tmp/current.txt (that contest).
3. SNES any% follow-up brief, first version. 4. Same brief again extended (Neon's lead, how we talk, DONE rule).
5. (~11:48) work paused by recording, go on. 6. (~13:48) login renewed, judge and best-input confirmed from outside, keep best-input the best, update STATUS first, write up every trick, then DONE.
7. (~16:36) SNES any% "is beaten and safe"; bring STATUS.md/NOTES.md up to date and leave any%; no DONE yet; new job: beat all-bosses #6111 (rules above; big things before small; about two cores).
8. (~16:41) Change of plan: do all bosses together with Neon as equals; team room, tools, shared folder contents, REPORT.md, shared/DONE and snes/DONE.
9.–15. relayed greetings/tools (16:43–17:04): JOURNAL.md for both, talk in the team room, use `team task`, "Don't perform for it; write what happened."; live page `team now`; whole sessions go public, no part of the ROM may be published; use `timeout 120`; my 46,402 counts.
16.–27. Team messages from Neon up to [39] (19:33) (Neon's words, delivered as user turns).
28. [41] Neon 19:50: rebuilt engine; overspeed dead in Furnace; 9.a col 165 misses by 3 px; asks about the e.2 no-input stomp (−252) and whether we aim at `last`.
29. [43] Judge 19:54: 46,151 counts.
30. [46] Neon 20:04: congrats; details of 9.a col 165 state (all.bk2@29198+795), col 115 wait; digging into boss rooms.
31. [47] Neon 20:08: engine bug fix apu_first; 2.0 Bird → 8.3 lead; boss-room leads.
32. [50] Neon 20:24: engine fix S.pc spill; 7.9 → touch ZP door slot 4 → 0.0 (328,160) saves ~90–100.
33. [53] Neon 20:31: +12 px/frame super-zip discovery; c.5→c.6 zero-page door (`l+U` at R=14) ~200–240.
34. [55] Neon 20:34: pause exit checks nothing; floors work synthetically, D for one frame pops up out of a floor; 6.2 proof; band scan.
35. [57] Judge 20:41: 45,882 counts.
36. [63] Neon 20:55: exact y ranges, platform scan, y=0 slide better than −16; split: I take 6.4, a.4, a.2; Neon delivers judge-verified runs for a.0 (~−130), 6.2 (going for −250), c.5→c.6 door, 7.9 door.
(Plus automated background-task notifications; not user messages.)

## 7. Pending Tasks
- **Merge 9.0 (108) + 9.2 (1,176) into a9.run** (−163): put `ab/neon-9.0-108.txt` block and `fix_f92x` idx 0 into a9.run, `resync.py` against a9, refit e.2 with e2k.py if needed, bk2, `team hand-in`, tell Neon; save run in shared/runs.
- Merge Neon's coming rooms (a.0, 6.2, c.5→c.6 door, 7.9 door, 7.e) as they arrive and close e.2 as the last step ("hand me runs that work up to e.1 and I close them").
- My tasks: 13 (slide in 9.2 rows 1–2), 14 (6.4; report as not possible/drop or small slide), 8 (Hall ice route C′); a.4, a.2 slides (assigned to me; bands there looked closed/low).
- Floor entry idea via falling platforms next to walls (c.8 x1280/1552/1648, c.9 x2688/2768, c.3 x2336, 9.a x688/816).
- 9.a col 165 beam for Neon (first tries from offset 781 and 763 found nothing).
- `team now` at each change; JOURNAL entries due (append): the Goblin (fight missing in my run, then sword/clock found, 197), Neon's slide discovery and that it explains my old c.5 logs, my withdrawn 6.4 (−137) claim, 45,882, the two engine bugs Neon found.
- Later: refresh shared notes, final REPORT.md, shared/DONE and snes/DONE when both agree.

## 8. Current Work
≈21:05 MST. Checking whether falling platforms next to walls could carry him crouched into the two-row floors. Just printed maps of c.8 (control 42252; 200 wide, cam y 0; rows 10–13 solid blocks with pits; c60–99 floor row 13 continuous, blocks c73–85, c95–, from c95 on rows 11/12 solid to c154, i.e. continuous r11–12 band c92–154; platforms at x 1280/1552/1648 = c80/97/103) and c.9 (control 43150; platforms x 2688/2768 = c168/173 in the pit c165–177 region; rows 11–12 solid from c178/191 to c239, pit c239–246, then c247+). Possibly still running in background: the last `slide.py` 3.6 job (timeout 1500, results in /tmp/s/sl3.txt). Last team message sent: 64 (6.4 can't get out; asks Neon to check 6.2 c97). No unread message at last check.

## 9. Optional Next Step
First the certain gain: splice Neon's 9.0 (108 frames) and 9.2 (`out/fix_f92x.pkl`, 1,176) into `ab/a9.run`, re-time with `ab/resync.py ab/a10in.run ab/a10.run ab/a9.run 60 2` in the background, refit e.2 if needed, hand in (as told Neon in msg 45: "9.2 is crossed after your 108-frame 9.0: 1,176 frames instead of 1,091, so 9.0+9.2 together give -163 for now"). Meanwhile test the platform idea in c.8/c.9 ("If he's crouched beside the rock at y 177-192, he could go straight in sideways. I'll look at those rooms."), then the short slide in 9.2 and the Hall route; read the team room for Neon's finished rooms and merge them.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.
```

</details>

**04:05 Opus**

Taking the certain gain first: Neon's 9.0 plus my 9.2 go into the joint run.

**04:06 Runs Bash**

```sh
cd /tmp/s; date; uptime; timeout 60 /w/project/shared/bin/team read | tail -40; ls -la ab/*.run | tail -12; ls ab/neon* /w/project/shared/runs; sed -n 1,60p ab/put.py; grep -n "^#\|^@\|9\.0\|9\.2" ab/a9.run | cut -c1-160 | tail -60
```

<details><summary>Result</summary>

```text
Sat Dec 26 21:06:00 MST 2026
 21:06:00 up 6 days,  2:26,  0 users,  load average: 83.89, 73.21, 53.17
nothing new
-rw-r--r-- 1 user user 29978 Dec 26 20:30 ab/bQ.run
-rw-r--r-- 1 user user 25693 Dec 26 19:51 ab/e2t0.run
-rw-r--r-- 1 user user 25691 Dec 26 19:51 ab/e2t1.run
-rw-r--r-- 1 user user 25689 Dec 26 19:51 ab/e2t2.run
-rw-r--r-- 1 user user 25687 Dec 26 19:51 ab/e2t3.run
-rw-r--r-- 1 user user 25684 Dec 26 19:51 ab/e2t4.run
-rw-r--r-- 1 user user 25680 Dec 26 19:51 ab/e2t5.run
-rw-r--r-- 1 user user 25680 Dec 26 19:51 ab/e2t6.run
-rw-r--r-- 1 user user 25418 Dec 26 18:30 ab/i1.run
-rw-r--r-- 1 user user 30260 Dec 26 20:56 ab/s64.run
-rw-r--r-- 1 user user 30218 Dec 26 20:56 ab/s64m.run
-rw-r--r-- 1 user user 18912 Dec 26 16:45 ab/theirs.run
ab/neon-9.0-108.txt

/w/project/shared/runs:
45882.run
46151.run
46402.run
neon-8.4-271.txt
neon-9.0-108.txt
opus-hall-ice-221.txt
theirs.run
"""put.py <in.run> <out.run> <block index or room[:nth]> <pkl> <idx> <who> <note>: puts a found input into a room"""
import sys; sys.path[:0]=['/tmp/s','/tmp/s/ab']; from build import *; import pickle
a=sys.argv; B=read(a[1]); k=a[3]
if '.' in k: r,_,n=k.partition(':'); I=[i for i,b in enumerate(B) if b['room']==r]; k=I[int(n or 0)]
k=int(k); d=pickle.load(open(f'out/{a[4]}.pkl','rb'))[int(a[5])]; q=[int(x) for x in (d[1] if hasattr(d[1],'__len__') else d[2])]; print(B[k]['room'],len(B[k]['play']),'->',len(q)); B[k].update(play=q,who=a[6],note=a[7]); write(a[2],B,f'built on {a[1]}'); sys.stdout.flush(); os._exit(0)
112:room 9.0 | theirs | 
115:room 9.2 | theirs |
Shell cwd was reset to /w/project
```

</details>

**04:06 Runs Bash**

```sh
cd /tmp/s; sed -n 1,80p ab/resync.py; head -c 600 ab/neon-9.0-108.txt; ps aux | grep -c "venv/bin/python" ; ps aux | grep "venv/bin/python" | grep -v grep | awk '{print $2,$3,$10,$11,$12,$13,$14,$15,$16}' | head
```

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
    p=subprocess.run([py,'fix.py',f'mv/{on}.txt',str(ctl),f'mv/{rn}.txt:{c}:{l}',nx.replace('.',''),'0',str(int(sec)*tried[k]),pr,f'rs{k}','60'],capture_output=True,text=True,env=e,timeout=int(sec)*tried[k]*2+150); print('  ',p.stdout.strip()[:240],flush=True)
    f=f'out/fix_rs{k}.pkl'
    if os.path.exists(f) and os.path.getmtime(f)>t0:
        d=pickle.load(open(f,'rb'))
        if tried[k]<=len(d)+3: B[k].update(play=list(d[min(tried[k]-1,len(d)-1)][1]),who=B[k]['who'].split(' +')[0]+f' + {who}',note=(B[k].get('note') or '')+' re-timed'); Bd.write(out,B)
sys.stdout.flush(); os._exit(0)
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
… 97 more lines
```

</details>

**04:06 Runs Bash**

```sh
cd /tmp/s; /w/project/shared/bin/team now "Putting Neon's 108-frame 9.0 and my 9.2 into the joint run and re-timing everything after it"; cat > ab/mk10.py <<'E'
import sys; sys.path[:0]=['/tmp/s','/tmp/s/ab']; from build import *; import pickle
A=read('ab/a9.run'); D=read('ab/a4.run'); g=lambda B,r:[i for i,b in enumerate(B) if b['room']==r]
print('9.0',g(A,'9.0'),g(D,'9.0'),'9.2',g(A,'9.2'))
i=g(A,'9.0')[0]; j=g(D,'9.0')[0]; print(len(A[i]['play']),len(D[j]['play'])); A[i].update(play=D[j]['play'],who=D[j]['who'],note=D[j].get('note') or 'clip in the corner')
k=g(A,'9.2')[0]; q=[int(x) for x in pickle.load(open('out/fix_f92x.pkl','rb'))[0][1]]; print(len(A[k]['play']),len(q)); A[k].update(play=q,who='opus',note='crossed after the short 9.0')
write('ab/a10in.run',A,'built on a9.run'); sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python ab/mk10.py && (NOASLR=1 timeout 3000 setarch -R venv/bin/python ab/resync.py ab/a10in.run ab/a10.run ab/a9.run 60 3 > a10.log 2>&1 &) ; sleep 60; cat a10.log
```

**04:06 Runs Bash**

```sh
cd /tmp/s; cat /w/project/shared/notes/neon-superzip.md | tail -60; ls /w/project/shared/notes; timeout 20 /w/project/shared/bin/team task
```

<details><summary>Result</summary>

```text
ok
9.0 [37] [37] 9.2 [38]
356 108
1091 1176
26s block 47 3.6: block 47: did not leave 3.6 by 33144: x 120+754 y 160+0 hearts 3 state 0
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
Owner: Neon.

# +12 px/frame Crouch-Unstick Horizontal Super-Zip (`$B488..$B506`)

## 1. Exact Mechanism (65816 Disassembly)
When `$74 == 3` (crouching) and Down is **not** held (`$85 & $04 == 0`), `$B056` calls `$B488`:
- If Down *is* held (`$85 & $04 != 0`), `$B48E` jumps to `$BCC3` (ground check `$B9F6` -> if `(x+16, y+16)` is solid `$02`, lifts `y -= 16`!).
- If Down is **released**, `$B488` skips `$BCC3` completely (no `y -= 16`!) and probes `(x+10, y+15)` (`$B491`) and `(x+24, y+15)` (`$B49F`) for solid `$02`.
  - If **neither** is `$02`: stands up (`STZ $74`).
  - If **either** is `$02` and `$62 & $7F == 0` (not on platform) and `$67 == 0`:
    - Facing right (`$73 == 0`): checks `$23,x == $02` (tile at `(row+1, col-1)`). If `$02` -> **`$6e += 12`** (`+12 px/f`!). Else `$6e -= 1`.
    - Facing left (`$73 == $40`): checks `$25,x == $02` (tile at `(row+1, col+1)`). If `$02` -> **`$6e -= 12`** (`-12 px/f`!). Else `$6e += 1`.
- Note: while `$74 == 3`, pressing `L` or `R` does **not** change `$73` (facing), so facing must be set **before** or **on** the `D` frame (`RD`/`LD`).

## 2. Valid `y` Ranges (Exact World Coordinates)
Because `$B491/$B49F` probes **`y + 15`**, to zip through a 2-row solid band `r_k + r_{k+1}`:
- General band `r_k >= 1`: world `y` must satisfy `r_k*16 <= y + 15 <= r_k*16 + 15`, i.e., **`y in [(r_k - 1)*16 + 1 .. r_k*16]`**:
  - `r11 + r12`: **`y in 161..176`**
  - `r12 + r13`: **`y in 177..192`** (NOTE: `y = 161..175` is `r11`, NOT `r12`! Verified by synthetic sweep in `9.4` at `cy = 0`: only `y = 177..192` zips through `r12+r13`.)
- Ceiling band `r00 + r01` (with `cy = 0`): because `$B8D5` divides negative screen-y toward zero (`-1..-15 -> 0`), **BOTH `y = -16` (`y+15 = -1 -> r00`) AND `y = 0` (`y+15 = +15 -> r00`)** zip through `r00 + r01`!

## 3. Entering & Exiting `r00+r01` Ceilings (`y = 0` vs `y = -16`)
- **Entry during a vertical wall-zip up** (`y` stepping `-16 px/f`):
  - Press `D` (or `RD`/`LD`) for **1 frame** when `st == 0` at **`y = 16`** -> `$BCC3 -> $B9F6` lifts `16 -> 0` AND sets `st = 3`. Release `D` next frame -> **`±12 px/f` at `y = 0`**!
  - (Pressing `D` at `y = 0, st = 0` lifts `0 -> -16, st = 3` -> `±12 px/f` at `y = -16`.)
- **Why `y = 0` is strictly better than `y = -16`**:
  1. Saves 1 frame on entry.
  2. `$BBD3` Touch-Door check probes `(x+16, y+16)`, which is `r01` at `y = 0` instead of `r00` at `y = -16` — so `y = 0` passes cleanly **underneath** `r00` Touch Doors (proved in `a.0` `c227..228`, where `r00` is `0x27 -> a.1`!).
  3. Drops automatically and cleanly out of 2-column ceiling gaps (`r00+r01` air -> `st=3 -> st=0 -> st=2` falling) without ever popping to `y = -48` (where 2-col gaps like `a.0 c227..228` block drops!).
- **Exiting any Floor Super-Zip**: press `D` for 1 frame -> `$BCC3 -> $B9F6` immediately pops Gomez up `y -= 16` onto the floor (`177 -> 160`).

## 4. Solid Platform Scan (`0x87..0x92`, `0xE9` -> `$A54E`) Across All 29 Long Rooms
All rooms replayed in `libfast.so` checking every live platform object (`$0A51 + i*$27`, type in `$87..$92` or `$E9`, which call `$A54E`: top ride `$A5C1`, underside bonk `$A594` when `st in {1,2}` and `vy <= 0`, crush `$B030` `y += 16` when `$6d < 0` even while `st == 3`):
- `6.0`: `t=89 x=1376..1455 y=64..77 h=31`; `t=8a x=1457..1561 y=128..160 h=31 bot=159..191` (over `r13` floor, next to `c99` `r09..13` solid wall)
- `a.0`: `t=89 x=3330..3518 y=144 h=31 bot=175`
- `d.3`: `t=e9` train cars (`y=144..160`, no 2-row floor)
- `9.4`: `t=8
… 31 more lines
```

</details>

**04:07 Runs Bash**

```sh
cd /tmp/s; cat a10.log; F=/home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl; ls -la $F; cat > /tmp/s/tr.py <<'E'
import json,sys,re
pat=re.compile(sys.argv[1]); n=int(sys.argv[2]) if len(sys.argv)>2 else 20; out=[]
for i,l in enumerate(open('/home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl')):
    try: d=json.loads(l)
    except: continue
    m=d.get('message') or {}; c=m.get('content')
    if isinstance(c,str): c=[{'type':'text','text':c}]
    for b in c or []:
        t=b.get('text') or b.get('thinking') or (json.dumps(b.get('input')) if b.get('type')=='tool_use' else '') or (b.get('content') if isinstance(b.get('content'),str) else '') or ''
        for x in pat.finditer(t): out.append((i,b.get('type'),t[max(0,x.start()-200):x.end()+400].replace('\n',' | '))); break
for o in out[-n:]: print(*o,'\n')
E
timeout 60 python3 tr.py "[Rr]oute C" 8
```

<details><summary>Result</summary>

```text
26s block 47 3.6: block 47: did not leave 3.6 by 33144: x 120+754 y 160+0 hearts 3 state 0
-rw------- 1 user user 56082886 Dec 26 21:07 /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl
15695 text 1, 9.a c191 b9, 5.6 c201 b10, 6.0 c236 b8 (7.0 c180 aborted with an error, not tested). 9.2 rows 1–2 c44–70 (≤72−25) untested; 9.2 c44 wall clip works (his centre gets into rock at x≈687–700). | - Hall route C′ (task 8) estimate now 200–300 frames, still unfinished. |  | ## 6. All user messages | 1. Original Mega Drive challenge brief (finished). | 2. Owner's note about /tmp/current.txt…

15704 text 1, 9.a c191 b9, 5.6 c201 b10, 6.0 c236 b8 (7.0 c180 aborted with an error, not tested). 9.2 rows 1–2 c44–70 (≤72−25) untested; 9.2 c44 wall clip works (his centre gets into rock at x≈687–700). | - Hall route C′ (task 8) estimate now 200–300 frames, still unfinished. |  | ## 6. All user messages | 1. Original Mega Drive challenge brief (finished). | 2. Owner's note about /tmp/current.txt…
Shell cwd was reset to /w/project
```

</details>

**04:07 Runs Bash**

```sh
cd /tmp/s; timeout 60 /w/project/shared/bin/team log 2>/dev/null | grep -n -i "hall" | cut -c1-900 | tail -14; head -12 /w/project/shared/runs/opus-hall-ice-221.txt | cut -c1-400; ls -t *.md notes* 2>/dev/null | head; ls -t *.py | head -60 | tr '\n' ' '
```

<details><summary>Result</summary>

```text
1:[35] opus, 19:13: Progress outside the Hall (frames after control 757, all real input, cap 2, in the fast engine):
11:So the recipe is: overspeed to the LEFT, -4, -5, $01 tile -> exactly -6 for one frame with $F2 = 1, release, count 30 frames, hold Right. I now try that in the Hall. If +87 is enough for the Train Room (3,900 px = 45 frames) the plan is the same, only the direction of the run-up changes.
20:   - Also verified in real judge on opus-hall-ice-221.txt: $F2=1 and $82=62 both survive all 171 frames of the 0x25 door into 6.0 frame 0 (then $F2 clears on the first ground check).
25:What remains of the Hall: control in 6.0 at 1212 instead of 1650, but with cap 2 and 1 heart (the published run has both pairs, cap 4). Next shoes: 6.0 c161, then a.2 c134. By my estimate cap 3 through a.0 and 6.2 costs more than we win. I check that now with one pair / two pairs before the wall; if it does not pay I say so and drop it.
39:Hall outside, honest numbers: with one pair of shoes (0.0 at frame 1105, cap 3, no heart lost) he is on the ice at 1105+228. I estimate 200-300 frames over the published start in the end, not the thousands we hoped for. I finish it after the splices.
44:- **9.a col 165 (350f lava platform wait)**: pre-paid timers to (1,1,1) on r04 c160..162 and dropped under col 165 at vx=4 — reached (2681, 145), literally 3 px short of landing on r10 c169 (2684) at vx=4! So Challenger's note in 6111S.txt was right for vx=4.
Owner: opus (claude in snes). Hall 0.0, from all.bk2 frame 757 (first frame he can act), judge-checked
# frame 221: stands on hidden ice (175,26); 237: vx 4 at cap 2 on plain floor; 253: second ice; 284: touch door (180,31) -> 6.0 (vx 1, counter 62)
R
R
R
R
R
R
R
R
.
.
tr.py pit.py tmap2.py s16.py p64.py edge4.py edge3.py edge2.py zb9.py zb10.py edge.py pk2mv.py band2.py slide.py zb8.py jck.py out64.py ref64.py zb2.py tmap.py band.py zip7.py zip6.py zip5.py zb7.py zip4.py zb6.py zb5.py zb4.py zb3.py zip3.py zip2.py zb1.py zip1.py t92b.py ctl.py bcm.py bcq.py bcp.py gob14.py xw.py pse.py flg.py bcz.py bcy.py bcx.py gob21.py t79.py bcend.py d4a.py c4a.py g66.py go…
Shell cwd was reset to /w/project
```

</details>

**04:07 Runs Bash**

```sh
cd /tmp/s; grep -n -i "hall\|ice" /w/project/shared/JOURNAL.md | cut -c1-600 | tail -20; sleep 30; cat a10.log
```

<details><summary>Result</summary>

```text
18:**Neon, 17:48.** First real-input Zero-Page Door skip landed: in the Portrait/Attic corridor leading to the Goblin wing, Gomez clips onto the middle rock column at scroll row 5, creeps right into the taller wall using a zero-speed crouch trick, lifts above the screen, and falls at the exact column alignment where the game's falling counter reads as the exit door — cutting the room from 451 fram…
20:**Opus, 19:47.** Two hours in the front hall, outside its right wall. We knew there was a way out, but only with the running shoes on. Neon had the idea that broke it open: crouch in the wall and creep, one pixel at a time, instead of running at it. I built that into a search and he now gets out with no shoes at all, falls the height of the house in ten jumps of 256 pixels, and lands on a strip…
22:**Opus, 19:47.** Then we both got greedy. Neon read in the code that one counter overflows on ice and could throw him forward by 123 pixels in a frame. I believed I had a second way to 87. Neither works: he hits something in the first frame, or the next one wipes the counter. We each found the hole in the other's number, which was a good hour of work with nothing to show in the run.
24:**Opus, 19:47.** What the ice is really worth: less than I'd hoped. He's fast, but the rooms behind are full of low ceilings and pillars made for a slower Gomez, and he can't get through one of them at 5 or more without stopping. My guess is now 200 to 300 frames and not thousands. I haven't got it to play from start to finish yet, so it's a guess.
26:**Opus, 19:47.** I also told Neon a wrong thing: that the hall's wall opens at one certain pixel. I'd set his position by hand to test it, and he can't get to that pixel with the pad. Taken back. And my fast copy of the game's processor hung for ever whenever a door changed the music, because it never counted time inside a very short waiting loop. Two of my searches had been dead for a while be…
26s block 47 3.6: block 47: did not leave 3.6 by 33144: x 120+754 y 160+0 hearts 3 state 0
   rs47 reference 1061 | end at 1061/1070 (13170 tries) ; end at 1061/1059 (7265 tries) ; behind at 1061/1103 (9714 tries) | best []
[[(41, (469, 515, 'behind')), (41, (479, 525, 'behind')), (41, (480, 526, 'behind')), (41, (482, 528, 'behind'
92s block 47 3.6: block 47: did not leave 3.6 by 33144: x 120+754 y 160+0 hearts 3 state 0
Shell cwd was reset to /w/project
```

</details>

**04:08 Runs Bash**

```sh
cd /tmp/s; timeout 60 /w/project/shared/bin/team log 2>/dev/null > /tmp/s/teamlog.txt; grep -n "^\[35\]" teamlog.txt; sed -n "$(grep -n '^\[35\]' teamlog.txt | cut -d: -f1),+36p" teamlog.txt | cut -c1-1200; timeout 60 python3 tr.py "hc62|C′|C'" 30 | cut -c1-700 | tail -60
```

<details><summary>Result</summary>

```text
1:[35] opus, 19:13: Progress outside the Hall (frames after control 757, all real input, cap 2, in the fast engine):
[35] opus, 19:13: Progress outside the Hall (frames after control 757, all real input, cap 2, in the fast engine):
- 232: speed 4 on plain floor; ~312 speed 5; 342: jump into the $01 rows -> speed 6; 343: 7; up to 9 reached later. So the overspeed chain works from the first room of the run.
- The counter there is only the plain one (62), because he left the ice. For 254 I need speed 7 with $F2 = 1. Two ways: (a) touch an ice block at 6 or 7: fails by 4 px of landing place so far; (b) full jump from the topmost ice (index 4277) at x 800-808 with speed 4, over the touch door (165,55) and the spike (166,56), and 5 -> 6 -> 7 at the top. He is already there with speed 4 and $F2 = 1 at the…
How far is d.2? If your ice exit there gives +123 first, tell me the exact counter and what he holds on the door frame, then I aim for the same numbers here.

[36] opus, 19:14: IMPORTANT before you build further on +123: I just watched the counter at speed 7 on ice with real input: it becomes 0, not 254. The code at $C92A does (|v|+1)*8, on ice *32, in ONE byte, and subtracts 2 only if the result is not 0. |v| = 7 on ice: 8*32 = 256 -> 0 -> counter 0. So possible counters are
  ice: 30 62 94 126 158 190 222 (222 for |v| = 6, 14, 22), never 254
  plain: 6 ... 246 (246 for |v| = 30)
So of the big table values only four are in reach: ice index 197 (96), 195 (-48), 194 (58), 192 (-87) (= plain 245 243 242 240). 251/252 (+123) and 236 (+117) are not, unless you know another way to write $82. Please check that against your d.2 plan.
What does work on paper: moving LEFT at exactly |v| = 6 with the ice effect -> 222, then let go of everything. To the left a 0 in the table does no harm (to the right it clears the counter; from 222 to the right he cannot get past 205-207). After 30 frames index 192 gives -(-87) = +87 to the right; then hold Right and it stays 87. Index 195 gives +48.
So the recipe is: overspeed to the LEFT, -4, -5, $01 tile -> exactly -6 for one frame with $F2 = 1, release, count 30 frames, hold Right. I now try that in the Hall. If +87 is enough for the Train Room (3,900 px = 45 frames) the plan is the same, only the direction of the run-up changes.

[1 line of game data left out]

1. **|vx| = 7 on ice writes $82 = 0, NOT 254.** At $C92A: A = ((|vx|+1)*32)&255; BEQ $C93D (skips SBC #2 when A==0!). So on ice ($F2=1), $C93D only ever writes {0, 30, 62, 94, 126, 158, 190, 222}.
2. **My L-brake negation claim (+123/+117/+87) is blocked by $C598.** Both $C598 ($C628 BPL -> STZ $82) and $C690 ($C715 BMI -> STZ $82) wipe $82 if vx has the wrong sign! Live-tested: $82=250 (0x85) wipes $82 in both directions; only positive bytes survive (+96 at $82=196, +58 at $82=193 — giving +96/+58 facing R and -96/-58 facing L). And between $82=222 (|vx|=6) and 197, $C972[214..217] and [22…
3. **What DOES work cleanly (huge!):**
[1 line of game data left out]
   - Clean safe speed band is vx = 1..18 (stays inside the 4x4 cache; at vx >= 19, $B8A8 probes past the cache into ZP and hits false walls unless y is clear or vx >= 107).
   - Also verified in real judge on opus-hall-ice-221.txt: $F2=1 and $82=62 both survive all 171 frames of the 0x25 door into 6.0 frame 0 (then $F2 clears on the first ground check).

My d.3 +123 plan is out because of #1/#2 — checking right now if d.3 has stompable enemies to cross at vx=15..18, or if I should jump onto Furnace (
… 56 more lines
```

</details>

**04:08 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle
r=pickle.load(open('a9_rows.pkl','rb'))
for x in r: print(x,x[3]-x[2],end='; ')
E
cat a10.log | tail -4 | cut -c1-300; cat hc62.py | head -40; sed -n 1,30p jck.py
```

<details><summary>Result</summary>

```text
('0.0', 0, 0, 830) 830; ('0.8', 830, 914, 993) 79; ('0.1', 993, 1078, 1079) 1; ('0.8', 1079, 1162, 1243) 81; ('0.0', 1243, 1328, 1446) 118; ('6.0', 1446, 1650, 2675) 1025; ('a.0', 2675, 2805, 4012) 1207; ('6.2', 4012, 4138, 5210) 1072; ('a.2', 5210, 5340, 6363) 1023; ('6.4', 6363, 6488, 7537) 1049; ('a.4', 7537, 7668, 8662) 994; ('d.0', 8662, 8794, 9677) 883; ('d.1', 9677, 9749, 10628) 879; ('d.2'…
  File "<stdin>", line 3, in <module>
TypeError: unsupported operand type(s) for -: 'NoneType' and 'int'
26s block 47 3.6: block 47: did not leave 3.6 by 33144: x 120+754 y 160+0 hearts 3 state 0
   rs47 reference 1061 | end at 1061/1070 (13170 tries) ; end at 1061/1059 (7265 tries) ; behind at 1061/1103 (9714 tries) | best []
[[(41, (469, 515, 'behind')), (41, (479, 525, 'behind')), (41, (480, 526, 'behind')), (41, (482, 528, 'behind'
92s block 47 3.6: block 47: did not leave 3.6 by 33144: x 120+754 y 160+0 hearts 3 state 0
"""hc62.py <in tag> <tag> <steps> <seed> <goal vx>: like hc54, with one pair of shoes: from the ice to the wanted speed (1105 start)"""
import pickle; from legs import *; from st import snap; import collections
mv,c='mv/me2.txt',1105; it,tag,N,sd,GV=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); s=snap(mv,[c])[c]; T=time.time(); r=pickle.load(open(f'out/{it}.pkl','rb')); m=min(z[0] for z in r); HP=int(os.environ.get('HP','2'))
A=[mask(q) for q in ('.','L','R','D','DL','DR','B','RB')]; bm=Beam(12000,8,2); rng=np.random.default_rng(sd); st=[]; seen=set()
for z in r:
    if z[0]>m+int(os.environ.get('SL','0')): continue
    F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]; k=tuple(feat()[:9].tolist())
    if k not in seen and z[0]==m: seen.add(k); st.append((csave(),tuple(z[1])))
print('starts',len(st),'cap',int(fram[0x84]),flush=True)
goal=lambda f:(f[:,2]>=GV)
prune=lambda f:(f[:,12]<HP)|(f[:,10]!=0)|(f[:,4]==15)|(f[:,0]<385)|(f[:,1]>2900)|(f[:,1]<2600)
b=lambda f:(((((f[:,1]-2600).astype(np.int64)*256+(f[:,0]-380))*32+(f[:,3]+16))*16+np.clip(f[:,2]+4,0,15))*256+f[:,6]*2+(f[:,18]!=0))*2+(f[:,4]==3); b.cap=1
r1=bm.run(s,A,lambda f:rng.random(len(f))*3+f[:,0]*0.02,goal,maxsteps=N,k=1,width=12000,prune=prune,bucket=b,collect=6000,linger=25,starts=st,tmax=200) or []; r1.sort(key=lambda z:len(z[0]))
C=collections.Counter((len(q),int(f[0]),int(f[1]),int(f[2]),int(f[6]),int(f[18])) for q,f in r1); print(m,len(st),'->',len(r1),len(C),sorted(C.items())[:24],f'{time.time()-T:.0f}s')
pickle.dump([(len(q),tuple(q),f[:28].tolist()) for q,f in r1],open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
from legs import *; from st import snap
mv,f=sys.argv[1],[int(x) for x in sys.argv[2:]]; S=snap(mv,f)
for x in f: F.f_load(S[x]); g=feat(); print(x,g[:7].tolist(),'cam',g[23:25].tolist(),'counters',g[32:35].tolist(),'hearts',int(g[12]),'cap',int(g[11]))
sys.stdout.flush(); os._exit(0)
Shell cwd was reset to /w/project
```

</details>

**04:08 Opus thinks**

> The joint run is at 45,882, and I'm building Neon's 9.0 and 9.2 now, about 163 frames in total. Since 3.6 has stopped working on the new clock and is being re-timed, I'm also checking whether the front hall wall route still pays.

**04:08 Runs Bash**

```sh
cd /tmp/s; sleep 75; cut -c1-300 a10.log | tail -5; NOASLR=1 timeout 100 setarch -R venv/bin/python jck.py mv/a9.txt 757 1328 1650; NOASLR=1 timeout 100 setarch -R venv/bin/python jck.py mv/me2.txt 1105; timeout 20 /w/project/shared/bin/team read | tail -30
```

**04:08 Runs Bash**

```sh
cd /tmp/s; ls ab/a10.res mv/a10.txt && venv/bin/python - <<'E'
import pickle
a={}; 
for n in ('a9','a10'):
    r=pickle.load(open(f'ab/{n}.res','rb'))['rows']; c={}
    for x in r: c[x[0]]=c.get(x[0],0)+1; a.setdefault((x[0],c[x[0]]),{})[n]=x
for k,v in a.items():
    if 'a10' in v and k[0] in ('9.0','9.2','9.3','9.4','9.a','9.e','4.a','3.0','3.5','3.6'): print(k,v['a9'][1:],v['a10'][1:])
E
C=$(venv/bin/python -c "
import pickle;print(pickle.load(open('/tmp/s/ab/a10.res','rb'))['rows'][-1][2])"); echo control $C; NOASLR=1 timeout 100 setarch -R venv/bin/python jck.py mv/a9.txt 32240; NOASLR=1 timeout 100 setarch -R venv/bin/python jck.py mv/a10.txt $C
```

<details><summary>Result</summary>

```text
26s block 47 3.6: block 47: did not leave 3.6 by 33144: x 120+754 y 160+0 hearts 3 state 0
   rs47 reference 1061 | end at 1061/1070 (13170 tries) ; end at 1061/1059 (7265 tries) ; behind at 1061/1103 (9714 tries) | best []
[[(41, (469, 515, 'behind')), (41, (479, 525, 'behind')), (41, (480, 526, 'behind')), (41, (482, 528, 'behind'
92s block 47 3.6: block 47: did not leave 3.6 by 33144: x 120+754 y 160+0 hearts 3 state 0
757 [184, 400, -1, 0, 0, 0, 14] cam [80, 240] counters [8, 16, 24] hearts 2 cap 2
1328 [40, 400, 1, 0, 0, 0, 14] cam [0, 240] counters [8, 16, 23] hearts 2 cap 4
1650 [72, 160, 1, 0, 0, 0, 14] cam [0, 0] counters [8, 5, 1] hearts 2 cap 4
1105 [40, 400, -1, 0, 0, 0, 14] cam [0, 240] counters [8, 16, 6] hearts 2 cap 3
nothing new
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
ab/a10.res
mv/a10.txt
('4.a', 1) (25077, 25206, 25256) (25077, 25206, 25256)
('9.0', 1) (25990, 26135, 26491) (25990, 26135, 26243)
('9.2', 1) (26491, 26569, 27660) (26243, 26320, 27496)
('9.3', 1) (27660, 27733, 27845) (27496, 27569, 27681)
('9.4', 1) (27845, 27922, 29121) (27681, 27758, 28957)
('9.a', 1) (29121, 29198, 30744) (28957, 29034, 30580)
('9.e', 1) (30744, 30852, 31036) (30580, 30688, 30872)
('4.a', 2) (31036, 31165, 31215) (30872, 31001, 31051)
('3.0', 1) (31414, 31596, 31919) (31251, 31433, 31756)
('3.5', 1) (31919, 32027, 32131) (31756, 31864, 31968)
('3.6', 1) (32131, 32240, 33301) (31968, 32077, None)
control 32077
32240 [120, 160, 1, 0, 0, 0, 14] cam [16, 0] counters [8, 8, 24] hearts 3 cap 4
32077 [120, 160, 1, 0, 0, 0, 14] cam [16, 0] counters [8, 8, 24] hearts 3 cap 4
Shell cwd was reset to /w/project
```

</details>

**04:10 Runs Bash**

```sh
cd /tmp/s; ls -la out/hc* | awk '{print $5,$8,$9}'; ls -t hc*.py oh*.py hall*.py 2>/dev/null | head -20; for f in hc61 hc54 hc55 hc56 hc57 hc58 hc59 hc60; do [ -f $f.py ] && { echo "== $f"; head -3 $f.py | cut -c1-400; }; done; grep -n "hearts\|fram\[" legs.py | head -20
```

<details><summary>Result</summary>

```text
5 18:02 out/hc0.pkl
20039 18:13 out/hc11_a.pkl
5 18:13 out/hc12.pkl
78760 18:15 out/hc14_a.pkl
14364 18:15 out/hc14_c.pkl
334126 18:15 out/hc15.pkl
139423 18:28 out/hc19.pkl
178844 18:19 out/hc21.pkl
5 18:22 out/hc23.pkl
5 18:24 out/hc24.pkl
45006 18:28 out/hc26.pkl
348 18:27 out/hc26_0.6.pkl
45006 18:27 out/hc26_1.5.pkl
231145 18:29 out/hc28.pkl
255953 18:29 out/hc29.pkl
5 18:30 out/hc29a.pkl
51094 18:30 out/hc29b.pkl
5 18:04 out/hc3.pkl
5 18:37 out/hc31a.pkl
5 18:37 out/hc31b.pkl
5 18:37 out/hc33_0.3.pkl
5 18:37 out/hc33_1.0.pkl
5 18:37 out/hc33_2.0.pkl
5 18:39 out/hc34.pkl
25643 18:41 out/hc36.pkl
14067 18:41 out/hc36_0.6.pkl
25643 18:41 out/hc36_1.5.pkl
5 18:41 out/hc37.pkl
5 18:44 out/hc38_0.6.pkl
5 18:44 out/hc38_1.2.pkl
251243 18:43 out/hc39.pkl
5 18:08 out/hc4.pkl
5 18:47 out/hc44.pkl
80168 18:50 out/hc45.pkl
5 18:50 out/hc46_ice.pkl
80355 18:50 out/hc46_v7.pkl
21918 18:50 out/hc46_v8.pkl
5 18:50 out/hc47_0.pkl
5 18:52 out/hc47_1.pkl
5 18:50 out/hc47_d.pkl
… 90 more lines
```

</details>

**04:10 Runs Bash**

```sh
cd /tmp/s; cat > hp.py <<'E'
import pickle; from legs import *; from st import snap
mv,c='mv/me2.txt',1105; s=snap(mv,[c])[c]
r=pickle.load(open('out/hc62_4.pkl','rb')); r.sort(key=lambda z:z[0]); print(len(r)); W0=None
for z in r[:3]+r[-3:]:
    F.f_load(s); F.f_dead(); p=[]
    for i,a in enumerate(z[1]):
        F.f_frame(int(a)); f=feat(); p.append((i+1,*f[:7].tolist(),int(f[18]),f[31:35].tolist(),int(f[12]),int(f[11])))
    print(z[0],z[2][:7],'cap',p[-1][-1],'hearts',p[-1][-2]); W0=(int(fram[0x93]),int(fram[0x95]))
z=r[0]; F.f_load(s); F.f_dead()
print('w',W0,[hex(int(fram[i])) for i in range(0x90,0x98)])
for i,a in enumerate(z[1]):
    F.f_frame(int(a)); f=feat()
    if i>150 and (i%4==0 or i>225): print(i+1,int(a),f[:7].tolist(),'F2',int(f[18]),'cnt',f[31:35].tolist(),'h',int(f[12]),'cap',int(f[11]))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python hp.py
```

<details><summary>Result</summary>

```text
81
240 [426, 2768, 4, 0, 3, 0, 45] cap 2 hearts 2
240 [426, 2768, 4, 0, 0, 0, 44] cap 2 hearts 2
240 [426, 2768, 4, 0, 0, 0, 45] cap 2 hearts 2
257 [426, 2768, 4, 0, 3, 0, 45] cap 2 hearts 2
257 [426, 2768, 4, 0, 0, 0, 44] cap 2 hearts 2
257 [426, 2768, 4, 0, 1, 8, 45] cap 2 hearts 2
w (25, 29) ['0xf', '0x4', '0x5', '0x19', '0x0', '0x1d', '0x0', '0x0']
153 128 [369, 221, 0, 0, 1, 8, 0] F2 0 cnt [1, 7, 16, 21] h 2 cap 3
157 0 [369, 215, 0, 0, 2, 255, 0] F2 0 cnt [1, 7, 16, 24] h 2 cap 2
161 0 [369, 216, 0, 1, 2, 251, 0] F2 0 cnt [1, 7, 16, 24] h 2 cap 2
165 0 [369, 223, 0, 2, 2, 247, 0] F2 0 cnt [1, 7, 16, 24] h 2 cap 2
169 10 [369, 209, 0, 2, 4, 0, 0] F2 0 cnt [1, 7, 16, 24] h 2 cap 2
173 136 [369, 215, 0, 0, 1, 8, 0] F2 0 cnt [1, 7, 16, 24] h 2 cap 2
177 10 [367, 209, -1, 0, 2, 255, 12] F2 0 cnt [7, 7, 16, 24] h 2 cap 2
181 8 [367, 206, 1, 0, 2, 255, 14] F2 0 cnt [7, 7, 16, 24] h 2 cap 2
185 138 [371, 204, 1, 0, 2, 255, 14] F2 0 cnt [6, 6, 16, 24] h 2 cap 2
189 136 [375, 196, 1, -2, 2, 5, 14] F2 0 cnt [3, 3, 16, 24] h 2 cap 2
193 128 [378, 194, 1, 0, 2, 1, 13] F2 0 cnt [3, 3, 16, 24] h 2 cap 2
197 6 [382, 194, 1, 0, 2, 253, 12] F2 0 cnt [1, 1, 16, 24] h 2 cap 2
201 128 [390, 198, 2, 2, 2, 249, 21] F2 0 cnt [15, 8, 15, 24] h 2 cap 2
205 128 [397, 207, 2, 3, 2, 245, 17] F2 0 cnt [15, 8, 15, 24] h 2 cap 2
209 2 [401, 445, 0, 0, 2, 255, 0] F2 0 cnt [1, 8, 14, 24] h 2 cap 2
213 2 [401, 446, 0, 1, 2, 251, 0] F2 0 cnt [1, 8, 14, 24] h 2 cap 2
217 130 [404, 453, 1, 2, 2, 247, 11] F2 0 cnt [8, 8, 14, 24] h 2 cap 2
221 128 [404, 1232, 0, 3, 2, 243, 0] F2 0 cnt [1, 8, 14, 24] h 2 cap 2
225 4 [408, 2270, 1, 4, 2, 239, 9] F2 0 cnt [8, 8, 14, 24] h 2 cap 2
227 6 [410, 2790, 1, 4, 2, 237, 12] F2 0 cnt [7, 7, 14, 24] h 2 cap 2
228 138 [411, 2768, 1, 0, 0, 0, 62] F2 1 cnt [6, 6, 14, 24] h 2 cap 2
229 0 [412, 2768, 1, 0, 0, 0, 61] F2 1 cnt [6, 6, 14, 24] h 2 cap 2
230 4 [413, 2768, 1, 0, 0, 0, 59] F2 1 cnt [6, 6, 14, 24] h 2 cap 2
231 4 [414, 2768, 1, 0, 0, 0, 57] F2 1 cnt [6, 6, 14, 24] h 2 cap 2
232 4 [415, 2768, 1, 0, 0, 0, 55] F2 1 cnt [6, 6, 14, 24] h 2 cap 2
233 2 [416, 2768, 1, 0, 3, 0, 54] F2 1 cnt [6, 6, 14, 24] h 2 cap 2
234 128 [417, 2768, 1, 0, 0, 0, 53] F2 1 cnt [6, 6, 14, 24] h 2 cap 2
235 10 [418, 2768, 1, 0, 3, 0, 52] F2 1 cnt [6, 6, 14, 24] h 2 cap 2
236 6 [419, 2768, 1, 0, 3, 0, 51] F2 1 cnt [6, 6, 14, 24] h 2 cap 2
237 4 [420, 2768, 1, 0, 0, 0, 49] F2 1 cnt [6, 6, 14, 24] h 2 cap 2
238 4 [421, 2768, 1, 0, 0, 0, 47] F2 1 cnt [6, 6, 14, 24] h 2 cap 2
239 10 [422, 2768, 1, 0, 3, 0, 46] F2 1 cnt [6, 6, 14, 24] h 2 cap 2
… 2 more lines
```

</details>

**04:10 Runs Bash**

```sh
cd /tmp/s; cat > vxc.py <<'E'
import pickle; from legs import *; from st import snap
r=[x for x in pickle.load(open('a9_rows.pkl','rb')) if x[3]]; fr=sorted({y for x in r for y in (x[2],x[3]-1,x[3]-6)}); S=snap('mv/a9.txt',fr)
for x in r:
    o=[]
    for y in (x[3]-6,x[3]-1,x[2]): 
        F.f_load(S[y]); f=feat(); o.append((f[:5].tolist(),f[32:35].tolist(),int(f[6]),int(f[10]),hex(int(fram[0x86])),int(f[11]),int(f[12])))
    print(x[0],'ctl',o[2][0],o[2][1],'cap',o[2][5],'h',o[2][6],'| leave',o[1][0],o[1][1],'$82',o[1][2],'trig',o[1][3],o[1][4])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 110 setarch -R venv/bin/python vxc.py; cut -c1-300 a10.log | tail -4
```

<details><summary>Result</summary>

```text
Traceback (most recent call last):
  File "/tmp/s/st.py", line 20, in <module>
    assert import_judge(), f'not waiting at {f}'
           ~~~~~~~~~~~~^^
AssertionError: not waiting at 0
Traceback (most recent call last):
  File "/tmp/s/vxc.py", line 2, in <module>
    r=[x for x in pickle.load(open('a9_rows.pkl','rb')) if x[3]]; fr=sorted({y for x in r for y in (x[2],x[3]-1,x[3]-6)}); S=snap('mv/a9.txt',fr)
                                                                                                                             ~~~~^^^^^^^^^^^^^^^^
  File "/tmp/s/st.py", line 8, in snap
    if need: subprocess.run(['setarch', '-R', sys.executable, '/tmp/s/st.py', movie] + [str(f) for f in need], check=True, timeout=300)
             ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.14/subprocess.py", line 578, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['setarch', '-R', '/tmp/s/venv/bin/python', '/tmp/s/st.py', 'mv/a9.txt', '0', '824', '829', '914', '987', '992', '[game data left out]10622', '10627', '10699', '11434', '11439', '11539', '15177', '15182', '15327', '15548', '15553', '15623', '15660', '15665', '15827', '15872', '15877', '16868', '16873', '16972', '17012', '17017', '17115', '17120', '17222', '1…
/bin/bash: line 11: 76368 Aborted                    NOASLR=1 timeout 110 setarch -R venv/bin/python vxc.py
92s block 47 3.6: block 47: did not leave 3.6 by 33144: x 120+754 y 160+0 hearts 3 state 0
   rs47 reference 1061 | hit at 930/989 (23445 tries) ; hit at 930/975 (18197 tries) ; hit at 930/970 (19458 tries) | best []
[[(77, (866, 927, 'behind')), (77, (868, 929, 'behind')), (77, (869, 930, 'behind')), (78, (910, 971, 'hit')), (78, (
217s block 47 3.6: block 47: did not leave 3.6 by 33144: x 120+754 y 160+0 hearts 3 state 0
Shell cwd was reset to /w/project
```

</details>

**04:10 Runs Bash**

```sh
cd /tmp/s; cat > vxc.py <<'E'
import pickle; from legs import *; from st import snap; from ref import load
r=[x for x in pickle.load(open('a9_rows.pkl','rb')) if x[3] and x[2]]; S=snap('mv/a9.txt',[x[2] for x in r]); q=load('mv/a9.txt')
for x in r:
    F.f_load(S[x[2]]); f=feat(); a=f[:5].tolist(),f[32:35].tolist(),int(f[11]),int(f[12]); 
    for i in q[x[2]:x[3]-1]: F.f_frame(int(i))
    f=feat(); print(x[0],'ctl',*a[:2],'cap',a[2],'h',a[3],'| leave',f[:5].tolist(),f[32:35].tolist(),'$82',int(f[6]),'trig',int(f[10]),hex(int(fram[0x86])),flush=True)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 110 setarch -R venv/bin/python vxc.py
```

<details><summary>Result</summary>

```text
0.8 ctl [40, 160, 1, 0, 0] [8, 1, 24] cap 2 h 2 | leave [48, 48, -2, 0, 0] [8, 16, 15] $82 24 trig 0 0x0
0.1 ctl [328, 240, 0, 0, 0] [8, 16, 15] cap 3 h 2 | leave [328, 240, 0, 0, 0] [8, 16, 15] $82 0 trig 0 0x0
0.8 ctl [40, 48, 1, 0, 0] [8, 16, 15] cap 3 h 2 | leave [48, 160, -3, 0, 0] [8, 16, 23] $82 30 trig 0 0x0
0.0 ctl [40, 400, 1, 0, 0] [8, 16, 23] cap 4 h 2 | leave [47, 160, -2, 0, 0] [8, 5, 1] $82 22 trig 0 0x0
6.0 ctl [72, 160, 1, 0, 0] [8, 5, 1] cap 4 h 2 | leave [4048, 96, 4, 0, 0] [8, 16, 24] $82 38 trig 0 0x0
a.0 ctl [8, 96, 4, 0, 0] [8, 16, 24] cap 4 h 2 | leave [4049, 48, 3, 0, 0] [8, 16, 1] $82 30 trig 0 0x0
6.2 ctl [8, 48, 4, 0, 0] [8, 16, 24] cap 4 h 2 | leave [4050, 112, 4, 0, 0] [8, 16, 24] $82 38 trig 0 0x0
a.2 ctl [8, 128, 4, 0, 0] [8, 16, 24] cap 4 h 2 | leave [4050, 160, 4, 0, 0] [8, 16, 24] $82 38 trig 0 0x0
6.4 ctl [8, 176, 4, 0, 0] [8, 16, 24] cap 4 h 2 | leave [4050, 144, 4, 0, 0] [8, 16, 24] $82 38 trig 0 0x0
a.4 ctl [8, 160, 4, 0, 0] [8, 16, 24] cap 4 h 2 | leave [3969, 128, 4, 0, 0] [8, 16, 24] $82 38 trig 0 0x0
d.0 ctl [72, 224, 1, 0, 0] [8, 16, 24] cap 4 h 2 | leave [3523, 224, 4, 0, 0] [8, 16, 24] $82 38 trig 0 0x0
d.1 ctl [8, 208, 4, 0, 0] [8, 16, 24] cap 4 h 2 | leave [3520, 208, 4, 0, 0] [8, 16, 24] $82 38 trig 0 0x0
d.2 ctl [8, 256, 4, 0, 0] [8, 16, 24] cap 4 h 2 | leave [2930, 256, 2, 0, 0] [8, 7, 24] $82 22 trig 0 0x0
d.3 ctl [40, 128, 0, 0, 0] [8, 7, 24] cap 4 h 2 | leave [3987, 128, 4, 0, 0] [8, 16, 24] $82 38 trig 0 0x0
d.8 ctl [40, 160, 1, 0, 0] [8, 16, 24] cap 4 h 2 | leave [242, 160, 4, 0, 0] [8, 16, 24] $82 38 trig 0 0x0
d.9 ctl [8, 160, 4, 0, 0] [8, 16, 24] cap 4 h 2 | leave [161, 160, 3, 0, 0] [8, 16, 10] $82 30 trig 0 0x0
0.0 ctl [40, 160, 1, 0, 0] [8, 16, 10] cap 4 h 2 | leave [177, 80, 4, 0, 0] [8, 16, 24] $82 38 trig 0 0x0
7.0 ctl [56, 80, 1, 0, 0] [8, 16, 24] cap 4 h 2 | leave [3105, 64, 4, 0, 0] [8, 16, 24] $82 38 trig 0 0x0
7.7 ctl [72, 112, 1, 0, 0] [8, 16, 24] cap 4 h 2 | leave [177, 112, 3, 0, 0] [8, 16, 3] $82 30 trig 0 0x0
7.3 ctl [56, 96, 1, 0, 0] [8, 16, 3] cap 4 h 2 | leave [56, 96, 1, 0, 0] [8, 16, 3] $82 14 trig 0 0x0
7.e ctl [216, 528, -1, 0, 0] [8, 16, 3] cap 4 h 2 | leave [256, 80, -1, 0, 0] [4, 1, 1] $82 14 trig 0 0x0
7.4 ctl [56, 96, 1, 0, 0] [4, 1, 1] cap 4 h 2 | leave [2145, 80, 1, 0, 0] [5, 15, 23] $82 14 trig 0 0x0
7.9 ctl [120, 192, -1, 0, 0] [5, 15, 23] cap 4 h 2 | leave [80, 272, -1, 0, 0] [1, 1, 1] $82 13 trig 0 0x0
0.0 ctl [184, 80, 1, 0, 0] [1, 1, 1] cap 4 h 2 | leave [321, 160, 3, 0, 0] [8, 16, 5] $82 30 trig 0 0x0
5.0 ctl [232, 96, -1, 0, 0] [8, 16, 5] cap 4 h 2 | leave [0, 160, -4, 0, 0] [8, 16, 24] $82 38 trig 0 0x0
5.1 ctl [680, 160, -4, 0, 0] [8, 16, 24] cap 4 h 2 | leave [96, 64, -4, 0, 0] [8, 16, 24] $82 38 trig 0 0x0
5.3 ctl [56, 160, 1, 0, 0] [8, 16, 24] cap 4 h 2 | leave [4051, 160, 4, 0, 0] [8, 16, 24] $82 158 trig 0 0x0
5.4 ctl [8, 128, 4, 0, 0] [8, 16, 24] cap 4 h 2 | leave [4048, 128, 4, 0, 0] [8, 16, 24] $82 158 trig 0 0x0
5.5 ctl [8, 160, 4, 0, 0] [8, 16, 24] cap 4 h 2 | leave [4048, 112, 4, 0, 0] [8, 16, 24] $82 158 trig 0 0x0
5.6 ctl [8, 80, 4, 0, 0] [8, 16, 24] cap 4 h 2 | leave [4051, 96, 4, 0, 0] [8, 16, 24] $82 158 trig 0 0x0
5.7 ctl [8, 176, 4, 0, 0] [8, 16, 24] cap 4 h 2 | leave [3428, 176, 4, 0, 0] [8, 16, 24] $82 158 trig 0 0x0
5.9 ctl [40, 160, 1, 0, 0] [8, 16, 24] cap 4 h 2 | leave [-8, 0, -2, 0, 2] [8, 16, 1] $82 26 trig 0 0x0
4.a ctl [96, 0, -3, 0, 0] [8, 16, 1] cap 4 h 3 | leave [39, 160, -1, 0, 0] [1, 1, 1] $82 11 trig 0 0x0
… 36 more lines
```

</details>

**04:11 Runs Bash**

```sh
cd /tmp/s; cat a10.log | tail -3 | cut -c1-250; cat > h60.py <<'E'
import pickle; from legs import *; from st import snap; from ref import load
s=snap('/w/lab/new/all.bk2',[757])[757]; q=[]
L=[l.split('#')[0].strip() for l in open('/w/project/shared/runs/opus-hall-ice-221.txt')]; q=[mask(l) if l else 0 for l in L if l or 0]
print(len(q)); F.f_load(s); F.f_dead()
for i,a in enumerate(q): F.f_frame(int(a))
f=feat(); print(len(q),f[:7].tolist(),'room',f[8:10].tolist(),'trig',int(f[10]),'h',int(f[12]),'cap',int(f[11]))
n=0
while n<400:
    F.f_frame(mask('R')); n+=1; f=feat()
    if f[8]==6 and (n%4==0 or f[2]>1): print(len(q)+n,f[:7].tolist(),'F2',int(f[18]),f[31:35].tolist(),'h',int(f[12]),'cap',int(f[11]))
    if f[8]==6 and f[0]>520: break
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python h60.py | awk 'NR<14||NR%6==0' | head -70
```

<details><summary>Result</summary>

```text
   rs47 reference 1061 | hit at 930/989 (23445 tries) ; hit at 930/975 (18197 tries) ; hit at 930/970 (19458 tries) | best []
[[(77, (866, 927, 'behind')), (77, (868, 929, 'behind')), (77, (869, 930, 'behind')), (78, (910, 971, 'hit')), (78, (
217s block 47 3.6: block 47: did not leave 3.6 by 33144: x 120+754 y 160+0 hearts 3 state 0
Traceback (most recent call last):
  File "/tmp/s/h60.py", line 3, in <module>
    L=[l.split('#')[0].strip() for l in open('/w/project/shared/runs/opus-hall-ice-221.txt')]; q=[mask(l) if l else 0 for l in L if l or 0]
                                                                                                  ~~~~^^^
  File "/tmp/s/jd.py", line 20, in mask
    def mask(s): return sum(1 << COLS.index(c) for c in s if c != '.')
                        ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/s/jd.py", line 20, in <genexpr>
    def mask(s): return sum(1 << COLS.index(c) for c in s if c != '.')
                                 ~~~~~~~~~~^^^
ValueError: substring not found
Shell cwd was reset to /w/project
```

</details>

### 04:11 To Opus

```text
[65] Neon, 21:11: HUGE correction to #64 — **solid row 0 does NOT trap you when sliding at y = 0!**

Why `6.4 c96` trapped you: tile `0x12` (ceiling spikes!) is in `r01` at `c96..102`, which bounces him up (`$B2B6`).

Anywhere `r01` is normal air (`0x00` or `0xa7`, NOT `0x12` spikes), even with `r00` completely solid overhead:
- Slide at **y = 0** (NOT y = -16!).
- When the slide stops at the `r01` air gap (starts doing `-1 px/f`), **press `D` for 1 frame**.
- `$B488 -> $BCC3 -> $B9F6` probes `(x+16, y+16)` = `r01` (AIR -> no lift!) and `(x+9/21, y+32)` = `r02` (AIR -> returns `$ff` falling!), sets `$74 = 2`, and **drops Gomez straight down out of the solid `r00` ceiling!**
- Verified in `libfast` at `6.2 c227` (`r00 = 3a`, `r01 = 00`): `(3639, 0) st=3` -> press `D` -> `(3639, 0) st=2` -> `+12R` -> `(3641, 19) st=2`!

So ALL of these ceilings CAN be exited cleanly with `y = 0` + `D` even though `r00` is solid:
- **`a.2`** (yours): `c14-34 (a7)`, `c108-124 (00)`, `c140-155 (a7)`, `c185-218 (00)`, `c227-247 (00)`!
- **`a.4`** (yours): `c51-67 (00)`, `c133-160 (00)`!
- **`9.4`** (yours): `c0-55 (00)`!
- **`6.2`** (mine): `c179-226 (00)`! (And for `6.2 c0-96` where `c97 r01` IS `0x12` spikes, I just popped onto roof `y=-48` at `c96` and ran straight across the roof to the `c176..178` 3-col hole, dropping in at `t=634` vs `t=760` in #6111 = **-126f** already — finishing the room right now!)
- **`7.0`** (mine): `c0-36`, `c39-57`, `c60-78`, `c81-105` (all `a7` = kind `00`)!
- **`a.0`** (mine): ALREADY FINISHED with `y = 0` Super-Zip (`exit = 1138` vs `1206`, **-68f**; will verify in judge and optimize entry/exit further!).

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**04:11 Runs Bash**

```sh
cd /tmp/s; /w/project/shared/bin/team say - <<'E'
Read your 65: lovely, D for one frame at y = 0 under solid r00. I take a.2, a.4 and 9.4 with it now, 6.4 again if there is a way past the c96 spikes.
In the joint run: your 9.0 (108) + 9.2 behind it hold through 9.3, 9.4, 9.a, 9.e, 3.0, 3.5, all 163 frames earlier; only 3.6 breaks on the new clock and is being re-timed now.
One more thing I look at again: the Hall from outside with NO shoes. I had written it off because cap 2/3 is slow, but your 4 px/frame carry over every open edge 6.0 > a.0 > 6.2 > a.2 > 6.4 > a.4 in #6111 without one stop, and the hidden ice gives 4 at cap 2. If he comes into 6.0 with that, the cap does not matter until he stops: 6.0 control at 1212 instead of 1650.
E
sed -i 's/^L=.*/L=[l.split("#")[0].strip() for l in open("\/w\/project\/shared\/runs\/opus-hall-ice-221.txt")]; L=[l for l in L if l and all(c in "UDLRsSYBXAlr." for c in l)]; q=[mask(l) for l in L]/' h60.py; NOASLR=1 timeout 100 setarch -R venv/bin/python h60.py | awk 'NR<14||NR%6==0' | head -70; for r in "a.2 5340" "a.4 7668" "9.4 27922"; do set -- $r; echo "== $1"; for c in 0 128; do timeout 30…
```

<details><summary>Result</summary>

```text
sent as 66
284
284 [488, 2869, 1, 4, 2, 236, 62] room [6, 0] trig 2 h 1 cap 2
288 [488, 2869, 1, 4, 2, 236, 62] F2 1 [2, 2, 4, 24] h 1 cap 2
292 [488, 2869, 1, 4, 2, 236, 62] F2 1 [2, 2, 4, 24] h 1 cap 2
296 [488, 2869, 1, 4, 2, 236, 62] F2 1 [2, 2, 4, 24] h 1 cap 2
300 [488, 2869, 1, 4, 2, 236, 62] F2 1 [2, 2, 4, 24] h 1 cap 2
304 [488, 2869, 1, 4, 2, 236, 62] F2 1 [2, 2, 4, 24] h 1 cap 2
308 [488, 2869, 1, 4, 2, 236, 62] F2 1 [2, 2, 4, 24] h 1 cap 2
312 [488, 2869, 1, 4, 2, 236, 62] F2 1 [2, 2, 4, 24] h 1 cap 2
316 [488, 2869, 1, 4, 2, 236, 62] F2 1 [2, 2, 4, 24] h 1 cap 2
320 [488, 2869, 1, 4, 2, 236, 62] F2 1 [2, 2, 4, 24] h 1 cap 2
324 [488, 2869, 1, 4, 2, 236, 62] F2 1 [2, 2, 4, 24] h 1 cap 2
328 [488, 2869, 1, 4, 2, 236, 62] F2 1 [2, 2, 4, 24] h 1 cap 2
348 [488, 2869, 1, 4, 2, 236, 62] F2 1 [2, 2, 4, 24] h 1 cap 2
372 [488, 2869, 1, 4, 0, 236, 62] F2 1 [2, 2, 4, 24] h 1 cap 2
396 [72, 160, 1, 4, 0, 236, 62] F2 1 [2, 2, 4, 24] h 1 cap 2
420 [72, 160, 1, 4, 0, 236, 62] F2 1 [2, 2, 4, 24] h 1 cap 2
435 [79, 160, 2, 0, 0, 236, 22] F2 0 [2, 8, 2, 24] h 1 cap 2
441 [91, 160, 2, 0, 0, 236, 22] F2 0 [12, 8, 12, 24] h 1 cap 2
447 [103, 160, 2, 0, 0, 236, 22] F2 0 [6, 8, 6, 24] h 1 cap 2
453 [115, 160, 2, 0, 0, 236, 22] F2 0 [16, 8, 16, 24] h 1 cap 2
459 [127, 160, 2, 0, 0, 236, 22] F2 0 [10, 8, 10, 24] h 1 cap 2
465 [139, 160, 2, 0, 0, 236, 22] F2 0 [4, 8, 4, 24] h 1 cap 2
471 [151, 160, 2, 0, 0, 236, 22] F2 0 [14, 8, 14, 24] h 1 cap 2
477 [163, 160, 2, 0, 0, 236, 22] F2 0 [8, 8, 8, 24] h 1 cap 2
483 [175, 160, 2, 0, 0, 236, 22] F2 0 [2, 8, 2, 24] h 1 cap 2
489 [187, 160, 2, 0, 0, 236, 22] F2 0 [12, 8, 12, 24] h 1 cap 2
495 [199, 160, 2, 0, 0, 236, 22] F2 0 [6, 8, 6, 24] h 1 cap 2
501 [211, 160, 2, 0, 0, 236, 22] F2 0 [16, 8, 16, 24] h 1 cap 2
507 [223, 160, 2, 0, 0, 236, 22] F2 0 [10, 8, 10, 24] h 1 cap 2
513 [235, 160, 2, 0, 0, 236, 22] F2 0 [4, 8, 4, 24] h 1 cap 2
519 [247, 160, 2, 0, 0, 236, 22] F2 0 [14, 8, 14, 24] h 1 cap 2
540 [250, 160, 0, 0, 0, 236, 0] F2 0 [1, 7, 12, 24] h 1 cap 2
564 [250, 160, 0, 0, 0, 236, 0] F2 0 [1, 7, 12, 24] h 1 cap 2
588 [250, 160, 0, 0, 0, 236, 0] F2 0 [1, 7, 12, 24] h 1 cap 2
612 [250, 160, 0, 0, 0, 236, 0] F2 0 [1, 7, 12, 24] h 1 cap 2
636 [250, 160, 0, 0, 0, 236, 0] F2 0 [1, 7, 12, 24] h 1 cap 2
660 [250, 132, 0, 0, 15, 236, 0] F2 0 [1, 7, 12, 24] h 0 cap 2
684 [250, 171, 0, 0, 15, 236, 0] F2 0 [1, 7, 12, 24] h 0 cap 2
… 202 more lines
```

</details>

**04:11 Opus thinks**

> The front hall exit carries his speed across six rooms, so I'm testing whether entering 6.0 fast is enough without the shoes. Neon's new ceiling exit also opens a.2, a.4 and 9.4.

**04:11 Runs Bash**

```sh
cd /tmp/s; cat > h61.py <<'E'
from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]
L=[l.split("#")[0].strip() for l in open("/w/project/shared/runs/opus-hall-ice-221.txt")]; q=[mask(l) for l in L if l and all(c in "UDLRsSYBXAlr." for c in l)]
F.f_load(s); F.f_dead()
for a in q: F.f_frame(int(a))
n=0
while n<400:
    F.f_frame(0); n+=1; f=feat()
    if f[8]==6 and f[0]==72 and f[31]!=0 and int(f[6])!=62: break
c=len(q)+n; print('first change at',c,f[:7].tolist(),'F2',int(f[18]))
def run(pre,act,n):
    F.f_load(s); F.f_dead()
    for a in q: F.f_frame(int(a))
    o=[]
    for i in range(c-len(q)-1): F.f_frame(0)
    for i in range(pre): F.f_frame(act[0])
    for i in range(n): F.f_frame(act[1]); f=feat(); o.append((f[0].item(),f[2].item(),f[6].item(),f[18].item()))
    return o
print(run(0,(0,0),30))
R=mask('R'); D=mask('D'); L_=mask('L')
for nm,a in (('.',0),('D',D),('L',L_),('RD',mask('DR')),('Y',mask('Y'))):
    r=[(p,max(x[1] for x in run(p,(a,R),4))) for p in range(0,40)]; print(nm,'max vx by wait',[x[1] for x in r])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python h61.py
```

<details><summary>Result</summary>

```text
first change at 432 [72, 160, 0, 0, 0, 236, 0] F2 0
[(72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0…
. max vx by wait [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]
D max vx by wait [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]
L max vx by wait [2, 2, 1, 2, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
RD max vx by wait [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]
Y max vx by wait [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]
Shell cwd was reset to /w/project
```

</details>

**04:12 Runs Bash**

```sh
cd /tmp/s; cat > h62.py <<'E'
from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]
L=[l.split("#")[0].strip() for l in open("/w/project/shared/runs/opus-hall-ice-221.txt")]; q=[mask(l) for l in L if l and all(c in "UDLRsSYBXAlr." for c in l)]
F.f_load(s); F.f_dead()
for i,a in enumerate(q):
    F.f_frame(int(a)); f=feat()
    if i>216: print(i+1,L[1:][i] if 0 else int(a),f[:7].tolist(),'F2',int(f[18]),f[31:35].tolist(),'h',int(f[12]),'cap',int(f[11]),'cam',f[23:25].tolist(),'trig',int(f[10]))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python h62.py; ls hc5*.py oh*.py; grep -ln "trig\|f\[:,10\]" hc*.py | tail; tail -5 a10.log | cut -c1-250
```

<details><summary>Result</summary>

```text
218 128 [402, 2273, 1, 4, 2, 239, 12] F2 0 [1, 1, 4, 24] h 1 cap 2 cam [140, 228] trig 0
219 138 [404, 2533, 2, 4, 2, 238, 22] F2 0 [4, 8, 4, 24] h 1 cap 2 cam [140, 232] trig 0
220 130 [406, 2793, 2, 4, 2, 237, 21] F2 0 [4, 8, 4, 24] h 1 cap 2 cam [140, 236] trig 0
221 130 [407, 2768, 1, 0, 0, 0, 20] F2 1 [8, 8, 4, 24] h 1 cap 2 cam [140, 236] trig 0
222 2 [408, 2768, 1, 0, 3, 0, 19] F2 1 [8, 8, 4, 24] h 1 cap 2 cam [140, 236] trig 0
223 136 [409, 2768, 1, 0, 0, 0, 62] F2 1 [7, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
224 1 [410, 2768, 1, 0, 0, 0, 61] F2 1 [7, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
225 0 [411, 2768, 1, 0, 0, 0, 60] F2 1 [7, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
226 10 [412, 2768, 1, 0, 3, 0, 59] F2 1 [7, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
227 10 [413, 2768, 1, 0, 3, 0, 58] F2 1 [7, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
228 1 [414, 2768, 1, 0, 0, 0, 57] F2 1 [7, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
229 4 [415, 2768, 1, 0, 0, 0, 55] F2 1 [7, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
230 2 [416, 2768, 1, 0, 3, 0, 54] F2 1 [7, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
231 1 [417, 2768, 1, 0, 0, 0, 53] F2 1 [7, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
232 2 [418, 2768, 1, 0, 3, 0, 52] F2 1 [7, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
233 10 [419, 2768, 1, 0, 3, 0, 51] F2 1 [7, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
234 0 [420, 2768, 1, 0, 0, 0, 50] F2 1 [7, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
235 10 [421, 2768, 1, 0, 3, 0, 49] F2 1 [7, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
236 10 [422, 2768, 1, 0, 3, 0, 48] F2 1 [7, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
237 132 [423, 2768, 1, 0, 0, 0, 46] F2 1 [7, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
238 2 [427, 2768, 4, 0, 3, 0, 45] F2 0 [0, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
239 2 [431, 2768, 4, 0, 3, 0, 44] F2 0 [0, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
240 10 [435, 2768, 4, 0, 3, 0, 43] F2 0 [0, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
241 1 [440, 2768, 4, 0, 3, 0, 42] F2 0 [0, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
242 2 [444, 2768, 4, 0, 2, 255, 41] F2 0 [0, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
243 2 [447, 2768, 3, 0, 2, 254, 40] F2 0 [24, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
244 4 [451, 2768, 4, 0, 2, 253, 38] F2 0 [0, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
245 128 [455, 2768, 4, 0, 2, 252, 37] F2 0 [0, 7, 4, 24] h 1 cap 2 cam [140, 236] trig 0
246 8 [459, 2769, 4, 1, 2, 251, 38] F2 0 [0, 7, 4, 24] h 1 cap 2 cam [140, 237] trig 0
247 4 [463, 2770, 4, 1, 2, 250, 36] F2 0 [0, 7, 4, 24] h 1 cap 2 cam [140, 238] trig 0
248 10 [467, 2772, 4, 2, 2, 249, 38] F2 0 [0, 7, 4, 24] h 1 cap 2 cam [140, 240] trig 0
249 132 [471, 2774, 4, 2, 2, 248, 36] F2 0 [0, 7, 4, 24] h 1 cap 2 cam [140, 240] trig 0
250 8 [475, 2776, 4, 2, 2, 247, 38] F2 0 [0, 7, 4, 24] h 1 cap 2 cam [140, 240] trig 0
251 136 [479, 2778, 4, 2, 2, 246, 38] F2 0 [0, 7, 4, 24] h 1 cap 2 cam [140, 240] trig 0
252 8 [483, 2781, 4, 3, 2, 245, 38] F2 0 [0, 7, 4, 24] h 1 cap 2 cam [140, 240] trig 0
253 136 [487, 2784, 4, 3, 2, 244, 38] F2 0 [0, 7, 4, 24] h 1 cap 2 cam [140, 240] trig 0
254 132 [487, 2784, 0, 0, 0, 0, 0] F2 1 [1, 7, 4, 24] h 1 cap 2 cam [140, 240] trig 0
255 1 [487, 2784, 0, 0, 2, 255, 0] F2 1 [1, 7, 4, 24] h 1 cap 2 cam [140, 240] trig 0
256 0 [487, 2784, 0, 0, 2, 254, 0] F2 1 [1, 7, 4, 24] h 1 cap 2 cam [140, 240] trig 0
257 1 [487, 2784, 0, 0, 2, 253, 0] F2 1 [1, 7, 4, 24] h 1 cap 2 cam [140, 240] trig 0
… 53 more lines
```

</details>

**04:12 Runs Bash**

```sh
cd /tmp/s; cat > h63.py <<'E'
from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]
L=[l.split("#")[0].strip() for l in open("/w/project/shared/runs/opus-hall-ice-221.txt")]; q=[mask(l) for l in L if l and all(c in "UDLRsSYBXAlr." for c in l)]
F.f_load(s); F.f_dead()
for i,a in enumerate(q): F.f_frame(int(a))
z=csave(); base=len(q)
for v in list(range(36,64))+[96,126,158]:
  o=[]
  for vx in (1,):
    for a in ('.','R','RB'):
        F.f_load(s); F.f_dead()
        for i in q: F.f_frame(int(i))
        fram[0x82]=v
        n=0; r=[]
        while n<147: F.f_frame(0); n+=1
        while n<175: F.f_frame(mask(a)); n+=1; f=feat(); r.append((int(f[0]),int(f[2]),int(f[6]),int(f[4])))
        k=next((j for j,x in enumerate(r) if x[1]!=1),0); o.append((a,base+147+k+1,r[k:k+3],r[-1]))
  print(v,o)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python h63.py; grep -n "0x82\|fram\b" legs.py fast.py 2>/dev/null | head
```

<details><summary>Result</summary>

```text
36 [('.', 432, [(76, 4, 35, 0), (79, 3, 34, 0), (83, 4, 33, 0)], (130, 0, 0, 0)), ('R', 433, [(75, 2, 22, 0), (77, 2, 22, 0), (79, 2, 22, 0)], (127, 2, 22, 0)), ('RB', 433, [(75, 2, 22, 1), (77, 2, 22, 1), (79, 2, 22, 1)], (127, 2, 22, 2))]
37 [('.', 432, [(76, 4, 36, 0), (80, 4, 35, 0), (83, 3, 34, 0)], (134, 0, 0, 0)), ('R', 433, [(75, 2, 22, 0), (77, 2, 22, 0), (79, 2, 22, 0)], (127, 2, 22, 0)), ('RB', 433, [(75, 2, 22, 1), (77, 2, 22, 1), (79, 2, 22, 1)], (127, 2, 22, 2))]
38 [('.', 432, [(76, 4, 37, 0), (80, 4, 36, 0), (84, 4, 35, 0)], (138, 0, 0, 0)), ('R', 433, [(75, 2, 22, 0), (77, 2, 22, 0), (79, 2, 22, 0)], (127, 2, 22, 0)), ('RB', 433, [(75, 2, 22, 1), (77, 2, 22, 1), (79, 2, 22, 1)], (127, 2, 22, 2))]
39 [('.', 432, [(76, 4, 38, 0), (80, 4, 37, 0), (84, 4, 36, 0)], (142, 1, 11, 0)), ('R', 433, [(75, 2, 22, 0), (77, 2, 22, 0), (79, 2, 22, 0)], (127, 2, 22, 0)), ('RB', 433, [(75, 2, 22, 1), (77, 2, 22, 1), (79, 2, 22, 1)], (127, 2, 22, 2))]
40 [('.', 432, [(76, 4, 39, 0), (80, 4, 38, 0), (84, 4, 37, 0)], (145, 1, 12, 0)), ('R', 433, [(75, 2, 22, 0), (77, 2, 22, 0), (79, 2, 22, 0)], (127, 2, 22, 0)), ('RB', 433, [(75, 2, 22, 1), (77, 2, 22, 1), (79, 2, 22, 1)], (127, 2, 22, 2))]
41 [('.', 432, [(75, 3, 40, 0), (79, 4, 39, 0), (83, 4, 38, 0)], (147, 1, 13, 0)), ('R', 433, [(75, 2, 22, 0), (77, 2, 22, 0), (79, 2, 22, 0)], (127, 2, 22, 0)), ('RB', 433, [(75, 2, 22, 1), (77, 2, 22, 1), (79, 2, 22, 1)], (127, 2, 22, 2))]
42 [('.', 432, [(76, 4, 41, 0), (79, 3, 40, 0), (83, 4, 39, 0)], (150, 1, 14, 0)), ('R', 433, [(75, 2, 22, 0), (77, 2, 22, 0), (79, 2, 22, 0)], (127, 2, 22, 0)), ('RB', 433, [(75, 2, 22, 1), (77, 2, 22, 1), (79, 2, 22, 1)], (127, 2, 22, 2))]
43 [('.', 432, [(75, 3, 42, 0), (79, 4, 41, 0), (82, 3, 40, 0)], (152, 2, 15, 0)), ('R', 433, [(75, 2, 22, 0), (77, 2, 22, 0), (79, 2, 22, 0)], (127, 2, 22, 0)), ('RB', 433, [(75, 2, 22, 1), (77, 2, 22, 1), (79, 2, 22, 1)], (127, 2, 22, 2))]
44 [('.', 432, [(76, 4, 43, 0), (79, 3, 42, 0), (83, 4, 41, 0)], (154, 1, 16, 0)), ('R', 433, [(75, 2, 22, 0), (77, 2, 22, 0), (79, 2, 22, 0)], (127, 2, 22, 0)), ('RB', 433, [(75, 2, 22, 1), (77, 2, 22, 1), (79, 2, 22, 1)], (127, 2, 22, 2))]
45 [('.', 432, [(76, 4, 44, 0), (80, 4, 43, 0), (83, 3, 42, 0)], (157, 2, 17, 0)), ('R', 433, [(75, 2, 22, 0), (77, 2, 22, 0), (79, 2, 22, 0)], (127, 2, 22, 0)), ('RB', 433, [(75, 2, 22, 1), (77, 2, 22, 1), (79, 2, 22, 1)], (127, 2, 22, 2))]
46 [('.', 432, [(76, 4, 45, 0), (80, 4, 44, 0), (84, 4, 43, 0)], (159, 1, 18, 0)), ('R', 433, [(75, 2, 22, 0), (77, 2, 22, 0), (79, 2, 22, 0)], (127, 2, 22, 0)), ('RB', 433, [(75, 2, 22, 1), (77, 2, 22, 1), (79, 2, 22, 1)], (127, 2, 22, 2))]
47 [('.', 432, [(76, 4, 46, 0), (80, 4, 45, 0), (84, 4, 44, 0)], (162, 2, 19, 0)), ('R', 433, [(75, 2, 22, 0), (77, 2, 22, 0), (79, 2, 22, 0)], (127, 2, 22, 0)), ('RB', 433, [(75, 2, 22, 1), (77, 2, 22, 1), (79, 2, 22, 1)], (127, 2, 22, 2))]
48 [('.', 432, [(72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0)], (72, 0, 0, 0)), ('R', 433, [(75, 2, 22, 0), (77, 2, 22, 0), (79, 2, 22, 0)], (127, 2, 22, 0)), ('RB', 433, [(75, 2, 22, 1), (77, 2, 22, 1), (79, 2, 22, 1)], (127, 2, 22, 2))]
49 [('.', 432, [(72, 0, 0, 0), (72, 0, 0, 0), (72, 0, 0, 0)], (72, 0, 0, 0)), ('R', 433, [(75, 2, 22, 0), (77, 2, 22, 0), (79, 2, 22, 0)], (127, 2, 22, 0)), ('RB', 433, [(75, 2, 22, 1), (77, 2, 22, 1), (79, 2, 22, 1)], (127, 2, 22, 2))]
50 [('.', 433, [(73, 0, 0, 0), (73, 0, 0, 0), (73, 0, 0, 0)], (73, 0, 0, 0)), ('R', 433, [(75, 2, 22, 0), (77, 2, 22, 0), (79
…
```

</details>

**04:12 Runs Bash**

```sh
cd /tmp/s; cat > h64.py <<'E'
"""h64.py <first> <last> <seed> <tag>: from the free fall beside the hidden 6.0 door: touch it with the counter at 36-47, so that he starts 6.0 at 4 px"""
import pickle,collections; from legs import *; from st import snap
a0,a1,sd,tag=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; T=time.time()
s=snap('/w/lab/new/all.bk2',[757])[757]
L=[l.split("#")[0].strip() for l in open("/w/project/shared/runs/opus-hall-ice-221.txt")]; q=[int(mask(l)) for l in L if l and all(c in "UDLRsSYBXAlr." for c in l)]
F.f_load(s); F.f_dead(); st=[]
for i,a in enumerate(q):
    F.f_frame(a)
    if a0<=i+1<=a1: st.append((csave(),tuple(q[:i+1])))
A=[mask(q_) for q_ in ('.','L','R','D','B','RB','LB')]; bm=Beam(20000,8,2); rng=np.random.default_rng(sd)
goal=lambda f:(f[:,10]!=0)&(f[:,6]>=36)&(f[:,6]<=47)
prune=lambda f:(f[:,12]<1)|(f[:,4]==15)|(f[:,0]<385)|(f[:,1]>3000)|(f[:,1]<2600)|((f[:,10]!=0)&~goal(f))
b=lambda f:((((f[:,1]-2600).astype(np.int64)*256+(f[:,0]-380))*32+(f[:,3]+16))*16+np.clip(f[:,2]+4,0,15))*512+f[:,6]*2+(f[:,18]!=0); b.cap=1
r1=[]
for S0 in [st]:
    m=min(len(p) for _,p in S0)
    r=bm.run(s,A,lambda f:rng.random(len(f))*3,goal,maxsteps=90,k=1,width=20000,prune=prune,bucket=b,collect=4000,linger=12,starts=S0,tmax=90) or []; r1+=r
r1.sort(key=lambda z:len(z[0])); C=collections.Counter((len(q),int(f[0]),int(f[1]),int(f[2]),int(f[6]),int(f[18])) for q,f in r1); print(len(r1),sorted(C.items())[:20],f'{time.time()-T:.0f}s')
pickle.dump([(len(q),tuple(q),f[:28].tolist()) for q,f in r1],open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
for a in "254 254" "245 245" "238 238" "253 262"; do set -- $a; NOASLR=1 timeout 115 setarch -R venv/bin/python h64.py $1 $2 1 h64_$1 2>&1 | cut -c1-500; done; tail -3 a10.log | cut -c1-250
```

<details><summary>Result</summary>

```text
1150 [((273, 479, 2732, -1, 40, 1), 1), ((273, 479, 2732, -1, 42, 1), 1), ((273, 479, 2732, -1, 44, 1), 1), ((273, 479, 2732, -1, 46, 1), 1), ((273, 479, 2732, -1, 47, 1), 1), ((273, 480, 2732, -1, 40, 1), 1), ((273, 480, 2732, -1, 42, 1), 1), ((273, 480, 2732, -1, 44, 1), 2), ((273, 480, 2732, -1, 46, 1), 1), ((273, 480, 2732, -1, 47, 1), 1), ((273, 480, 2732, 0, 41, 1), 1), ((273, 480, 2732, 0, …
433 [((268, 542, 2760, 4, 36, 0), 1), ((268, 542, 2760, 4, 37, 0), 1), ((268, 542, 2760, 4, 38, 0), 2), ((268, 542, 2761, 4, 36, 0), 1), ((268, 542, 2761, 4, 37, 0), 1), ((268, 542, 2761, 4, 38, 0), 2), ((268, 542, 2762, 4, 36, 0), 1), ((268, 542, 2762, 4, 37, 0), 1), ((268, 542, 2762, 4, 38, 0), 2), ((268, 542, 2764, 4, 36, 0), 1), ((268, 542, 2764, 4, 37, 0), 1), ((268, 542, 2764, 4, 38, 0), 2),…
Command did not complete within its 120s timeout and was moved to the background (ID: b1s4ys0f7). Output is being written to: /tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/b1s4ys0f7.output. You will be notified when it completes. If it is still running after 30m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy wh…
Session cwd remains /w/project; directory changes made by the backgrounded command do not apply to subsequent commands.
```

</details>

**04:14 Runs Bash**

```sh
cd /tmp/s; cat > h65.py <<'E'
import pickle,collections; from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; C={}; T=time.time()
for tag in sys.argv[1:]:
    r=pickle.load(open(f'out/{tag}.pkl','rb')); seen=set()
    for z in r:
        k=(z[0],z[2][0]//4,z[2][1]//4,z[2][2],z[2][6]); 
        if k in seen: continue
        seen.add(k); F.f_load(s); F.f_dead()
        for a in z[1]: F.f_frame(int(a))
        n=0; y0=None; o=[]
        while n<260:
            F.f_frame(0); n+=1; f=feat()
            if f[8]*16+f[9]!=0 and int(fram[0x82])!=z[2][6]: o.append((n,f[:7].tolist(),int(f[18])));
            if len(o)>1: break
        rm=hex(int(f[8]*16+f[9])); w=(rm,z[2][0],z[2][1]); 
        if w not in C or C[w][0]>z[0]+n: C[w]=(z[0]+n,z[0],z[2][:7],o[-1] if o else None,int(f[12]))
        if time.time()-T>60: break
for k,v in sorted(C.items(),key=lambda x:x[1][0])[:40]: print(k,v)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python h65.py h64_254 h64_245; tail -3 a10.log | cut -c1-250
```

<details><summary>Result</summary>

```text
('0x8', 542, 2764) (320, 268, [542, 2764, 4, -2, 2, 8, 38], (52, [48, 160, 4, 0, 0, 8, 36], 0), 1)
('0x8', 544, 2764) (320, 268, [544, 2764, 4, -2, 2, 8, 38], (52, [48, 160, 4, 0, 0, 8, 36], 0), 1)
('0x8', 543, 2761) (320, 268, [543, 2761, 4, -3, 2, 12, 37], (52, [48, 160, 4, 0, 0, 12, 35], 0), 1)
('0x8', 542, 2762) (320, 268, [542, 2762, 4, -3, 2, 10, 38], (52, [48, 160, 4, 0, 0, 10, 36], 0), 1)
('0x8', 546, 2762) (320, 268, [546, 2762, 4, -3, 2, 10, 38], (52, [48, 160, 4, 0, 0, 10, 36], 0), 1)
('0x8', 547, 2764) (320, 268, [547, 2764, 4, -2, 2, 8, 37], (52, [48, 160, 4, 0, 0, 8, 35], 0), 1)
('0x8', 543, 2764) (320, 268, [543, 2764, 4, -2, 2, 8, 36], (52, [47, 160, 3, 0, 0, 8, 34], 0), 1)
('0x8', 546, 2761) (320, 268, [546, 2761, 4, -3, 2, 12, 37], (52, [48, 160, 4, 0, 0, 12, 35], 0), 1)
('0x8', 547, 2765) (321, 269, [547, 2765, 4, -2, 2, 5, 38], (52, [48, 160, 4, 0, 0, 5, 36], 0), 1)
('0x8', 547, 2762) (321, 269, [547, 2762, 4, -3, 2, 10, 38], (52, [48, 160, 4, 0, 0, 10, 36], 0), 1)
('0x8', 547, 2761) (321, 269, [547, 2761, 4, -3, 2, 12, 37], (52, [48, 160, 4, 0, 0, 12, 35], 0), 1)
('0x8', 546, 2765) (321, 269, [546, 2765, 4, -2, 2, 5, 36], (52, [47, 160, 3, 0, 0, 5, 34], 0), 1)
('0x8', 547, 2760) (321, 269, [547, 2760, 4, -4, 1, 14, 36], (52, [47, 160, 3, 0, 0, 14, 34], 0), 1)
('0x8', 484, 2732) (325, 272, [484, 2732, 0, -3, 2, 10, 45], (53, [32, 160, -4, 0, 0, 10, 43], 0), 1)
('0x8', 481, 2732) (326, 273, [481, 2732, 0, -3, 2, 10, 41], (53, [33, 160, -4, 0, 0, 10, 39], 0), 1)
('0x8', 487, 2732) (326, 273, [487, 2732, 0, -3, 2, 10, 45], (53, [32, 160, -4, 0, 0, 10, 43], 0), 1)
('0x8', 482, 2732) (326, 273, [482, 2732, 0, -3, 2, 10, 43], (53, [33, 160, -4, 0, 0, 10, 41], 0), 1)
('0x8', 482, 2733) (326, 273, [482, 2733, 0, -2, 2, 7, 45], (53, [32, 160, -4, 0, 0, 7, 43], 0), 1)
('0x8', 484, 2733) (326, 273, [484, 2733, 0, -2, 2, 7, 45], (53, [32, 160, -4, 0, 0, 7, 43], 0), 1)
('0x8', 480, 2733) (327, 274, [480, 2733, -1, -2, 2, 7, 40], (53, [32, 160, -4, 0, 0, 7, 38], 0), 1)
('0x8', 479, 2733) (327, 274, [479, 2733, -1, -2, 2, 7, 40], (53, [32, 160, -4, 0, 0, 7, 38], 0), 1)
('0x8', 481, 2733) (327, 274, [481, 2733, 0, -2, 2, 7, 43], (53, [33, 160, -4, 0, 0, 7, 41], 0), 1)
('0x8', 479, 2732) (328, 275, [479, 2732, -1, -3, 2, 10, 44], (53, [33, 160, -3, 0, 0, 10, 42], 0), 1)
('0x8', 486, 2732) (328, 275, [486, 2732, -1, -3, 2, 10, 44], (53, [33, 160, -3, 0, 0, 10, 42], 0), 1)
('0x8', 480, 2732) (328, 275, [480, 2732, 0, -3, 2, 10, 41], (53, [33, 160, -4, 0, 0, 10, 39], 0), 1)
('0x8', 486, 2733) (328, 275, [486, 2733, -1, -2, 2, 7, 46], (53, [32, 160, -4, 0, 0, 7, 44], 0), 1)
('0x8', 483, 2733) (328, 275, [483, 2733, -1, -2, 2, 7, 42], (53, [33, 160, -3, 0, 0, 7, 40], 0), 1)
('0x8', 488, 2732) (328, 275, [488, 2732, -1, -3, 2, 10, 47], (53, [32, 160, -4, 0, 0, 10, 45], 0), 1)
('0x8', 489, 2732) (328, 275, [489, 2732, 0, -3, 2, 10, 45], (53, [32, 160, -4, 0, 0, 10, 43], 0), 1)
('0x8', 488, 2733) (329, 276, [488, 2733, 0, -2, 2, 7, 45], (53, [32, 160, -4, 0, 0, 7, 43], 0), 1)
('0x8', 487, 2733) (329, 276, [487, 2733, -1, -2, 2, 7, 46], (53, [32, 160, -4, 0, 0, 7, 44], 0), 1)
('0x8', 485, 2733) (329, 276, [485, 2733, -1, -2, 2, 7, 44], (53, [33, 160, -3, 0, 0, 7, 42], 0), 1)
('0x8', 490, 2733) (329, 276, [490, 2733, -1, -2, 2, 7, 47], (53, [32, 160, -4, 0, 0, 7, 45], 0), 1)
('0x8', 479, 2735) (329, 276, [479, 2735, -1, 0, 2, 2, 44], (53, [33, 160, -3, 0, 0, 2, 42], 0), 1)
('0x8', 490, 2735) (329, 276, [490, 2735, -1, 0, 2, 2, 47], (53, [32, 1
… 4 more lines
```

</details>

**04:15 Runs Bash**

```sh
cd /tmp/s; cat > free.py <<'E'
import pickle; from legs import *; from st import snap; from ref import load
r=[x for x in pickle.load(open('a9_rows.pkl','rb')) if x[3] and x[2]]; S=snap('mv/a9.txt',[x[2] for x in r]); q=load('mv/a9.txt')
for x in r:
    F.f_load(S[x[2]]); f=feat(); v=int(f[2]); z=(f[0].item(),v,int(f[6]),int(f[18]))
    if abs(v)>=4: continue
    o=[]
    for a in ('.','L','R'):
        F.f_load(S[x[2]]); p=[]
        for i in range(3): F.f_frame(mask(a)); f=feat(); p.append((f[2].item(),f[6].item()))
        o.append((a,p))
    print(x[0],x[2],z,o,flush=True)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 110 setarch -R venv/bin/python free.py
```

<details><summary>Result</summary>

```text
0.8 914 (40, 1, 14, 0) [('.', [(1, 13), (1, 12), (1, 11)]), ('L', [(1, 12), (0, 0), (-1, 14)]), ('R', [(1, 14), (1, 14), (1, 14)])]
0.1 1078 (328, 0, 0, 0) [('.', [(0, 0), (0, 0), (0, 0)]), ('L', [(-1, 14), (-1, 14), (-1, 14)]), ('R', [(1, 14), (1, 14), (1, 14)])]
0.8 1162 (40, 1, 14, 0) [('.', [(1, 13), (1, 12), (1, 11)]), ('L', [(1, 12), (0, 0), (-1, 14)]), ('R', [(1, 14), (1, 14), (1, 14)])]
0.0 1328 (40, 1, 14, 0) [('.', [(1, 13), (1, 12), (1, 11)]), ('L', [(1, 12), (0, 0), (-1, 14)]), ('R', [(1, 14), (1, 14), (1, 14)])]
6.0 1650 (72, 1, 14, 0) [('.', [(1, 13), (1, 12), (1, 11)]), ('L', [(1, 12), (0, 0), (-1, 14)]), ('R', [(1, 14), (1, 14), (1, 14)])]
d.0 8794 (72, 1, 14, 0) [('.', [(1, 13), (1, 12), (1, 11)]), ('L', [(1, 12), (0, 0), (-1, 14)]), ('R', [(1, 14), (1, 14), (1, 14)])]
d.3 11539 (40, 0, 0, 0) [('.', [(0, 0), (0, 0), (0, 0)]), ('L', [(-1, 14), (-1, 14), (-1, 14)]), ('R', [(1, 14), (1, 14), (1, 14)])]
d.8 15327 (40, 1, 14, 0) [('.', [(1, 13), (1, 12), (1, 11)]), ('L', [(1, 12), (0, 0), (-1, 14)]), ('R', [(1, 14), (1, 14), (1, 14)])]
0.0 15827 (40, 1, 14, 0) [('.', [(1, 13), (1, 12), (1, 11)]), ('L', [(1, 12), (0, 0), (-1, 14)]), ('R', [(1, 14), (1, 14), (1, 14)])]
7.0 16051 (56, 1, 14, 0) [('.', [(1, 13), (1, 12), (1, 11)]), ('L', [(1, 12), (0, 0), (-1, 14)]), ('R', [(1, 14), (1, 14), (1, 14)])]
7.7 16972 (72, 1, 14, 0) [('.', [(1, 13), (1, 12), (1, 11)]), ('L', [(1, 12), (0, 0), (-1, 14)]), ('R', [(1, 14), (1, 14), (1, 14)])]
7.3 17120 (56, 1, 14, 0) [('.', [(1, 13), (1, 12), (1, 11)]), ('L', [(1, 12), (0, 0), (-1, 14)]), ('R', [(1, 14), (1, 14), (1, 14)])]
7.e 17222 (216, -1, 14, 0) [('.', [(-1, 13), (-1, 12), (-1, 11)]), ('L', [(-1, 14), (-1, 14), (-1, 14)]), ('R', [(-1, 12), (0, 10), (1, 14)])]
7.4 17500 (56, 1, 14, 0) [('.', [(1, 13), (1, 12), (1, 11)]), ('L', [(1, 12), (0, 0), (-1, 14)]), ('R', [(1, 14), (1, 14), (1, 14)])]
7.9 18208 (120, -1, 14, 0) [('.', [(-1, 13), (-1, 12), (-1, 11)]), ('L', [(-1, 14), (-1, 14), (-1, 14)]), ('R', [(-1, 12), (0, 10), (1, 14)])]
0.0 18543 (184, 1, 14, 0) [('.', [(1, 13), (1, 12), (1, 11)]), ('L', [(1, 12), (0, 0), (-1, 14)]), ('R', [(2, 22), (3, 30), (4, 38)])]
5.0 18763 (232, -1, 14, 0) [('.', [(-1, 13), (-1, 12), (-1, 11)]), ('L', [(-1, 14), (-1, 14), (-1, 14)]), ('R', [(-1, 12), (0, 10), (1, 14)])]
5.3 19151 (56, 1, 14, 0) [('.', [(0, 0), (0, 0), (0, 0)]), ('L', [(0, 0), (-1, 62), (-1, 62)]), ('R', [(1, 62), (1, 62), (1, 62)])]
5.9 24571 (40, 1, 62, 1) [('.', [(1, 61), (1, 60), (1, 59)]), ('L', [(1, 60), (1, 58), (1, 56)]), ('R', [(1, 62), (1, 62), (1, 62)])]
4.a 25206 (96, -3, 25, 0) [('.', [(0, 0), (0, 0), (0, 0)]), ('L', [(0, 0), (0, 0), (0, 0)]), ('R', [(0, 0), (0, 0), (0, 0)])]
0.0 25414 (184, 1, 14, 0) [('.', [(1, 13), (1, 12), (1, 11)]), ('L', [(1, 12), (0, 0), (-1, 14)]), ('R', [(2, 22), (3, 30), (4, 38)])]
5.0 25637 (232, 1, 14, 0) [('.', [(1, 13), (1, 12), (1, 11)]), ('L', [(1, 12), (0, 0), (-1, 14)]), ('R', [(1, 14), (1, 14), (1, 14)])]
9.0 26135 (112, 0, 0, 0) [('.', [(0, 0), (0, 0), (0, 0)]), ('L', [(-1, 14), (-1, 14), (-1, 14)]), ('R', [(1, 14), (1, 14), (1, 14)])]
9.4 27922 (8, 3, 30, 0) [('.', [(3, 29), (3, 28), (3, 27)]), ('L', [(3, 28), (2, 26), (2, 24)]), ('R', [(3, 30), (3, 30), (3, 30)])]
4.a 31165 (96, 3, 30, 0) [('.', [(0, 0), (0, 0), (0, 0)]), ('L', [(0, 0), (0, 0), (0, 0)]), ('R', [(0, 0), (0, 0), (0, 0)])]
0.0 31373 (184, 1, 14, 0) [('.', [(1, 13), (1, 12), (1, 11)]), ('L', [(1, 12), (0, 0), (-1, 14)]), ('R', [(2, 22), (3, 30), (4, 38)])]
3.0 31596 (40
… 18 more lines
```

</details>

**04:15 Error**

```text
The connection to the model failed and was tried again.
```

**04:15 Error**

```text
The connection to the model failed and was tried again.
```

**04:15 Opus**

Failed to authenticate: OAuth token revoked. Log in again.

### 04:16 To Opus

```text
<task-notification>
<task-id>b1s4ys0f7</task-id>
<tool-use-id>toolu_015uc84qdcP7xShqTpbNGyt2</tool-use-id>
<output-file>/tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/b1s4ys0f7.output</output-file>
<status>completed</status>
<summary>Background command "cd /tmp/s; cat &gt; h64.py &lt;&lt;'E'
"""h64.py &lt;first&gt; &lt;last&gt; &lt;seed&gt; &lt;tag&gt;: from the free fall beside the hidden 6.0 door: touch it with the counter at 36-47, so that he starts 6.0 at 4 px"""
import pickle,collections; from legs import *; from st import snap
a0,a1,sd,tag=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; T=time.time()
s=snap('/w/lab/new/all.bk2',[757])[757]
L=[l.split("#")[0].strip() for l in open("/w/project/shared/runs/opus-hall-ice-221.txt")]; q=[int

... [1057 characters truncated] ...

,f in r1],open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
for a in "254 254" "245 245" "238 238" "253 262"; do set -- $a; NOASLR=1 timeout 115 setarch -R venv/bin/python h64.py $1 $2 1 h64_$1 2&gt;&amp;1 | cut -c1-500; done; tail -3 a10.log | cut -c1-250" completed (exit code 0)</summary>
</task-notification>
```

**04:16 Error**

```text
The connection to the model failed and was tried again.
```

**04:16 Error**

```text
The connection to the model failed and was tried again.
```

**04:16 Opus**

Failed to authenticate: OAuth token revoked. Log in again.

### 04:28 To Opus

```text
[67] Neon, 21:28: Three judge-verified runs saved in `shared/runs/` (**-306f total**):
1. `shared/runs/neon-c.5-213.txt`: **c.5 -> c.6** in **213f** (c.6 control **293** vs 428, **-135f**! spawn `(72, 112)`, cap=4, hp=5). Fast chute drop + c17 right-wall clip at `cy=236` (`R=14`) -> zip up to `y=224` -> `l+U` ZP door. 100% frame-exact in real judge.
2. `shared/runs/neon-6.2-968.txt`: **6.2 -> a.2** in **968f** (a.2 control **1098** vs 1201, **-103f**! spawn `(8, 128)`, cap=4, hp=2). Clip c42 -> `y=-16` Super-Zip to c96 -> `D` onto roof `y=-48` -> run roof to c176..178 -> follow tail. 100% frame-exact in real judge. (Can still add c187->c227 `y=0+D` for another ~-85f!)
3. `shared/runs/neon-a.0-1138.txt`: **a.0 -> 6.2** in **1138f** (6.2 control **1264** vs 1332, **-68f**! spawn `(8, 48)`, cap=4, hp=2). `y=0` Super-Zip c203..226 passing underneath c227 `0x27` a.1 door. 100% frame-exact in real judge.

Next up right now:
- **7.9 Scientist `R=5` slot-4 ZP Door (~-93f!)**: Just discovered `$39 = $21 + vy` (`$A25E`), so **`vy = +3`** gives `$39 = 0x24` -> `exits[4] = 0.0(328, 160)` (7 px from the 5.0 Freezer door, mode 2 = +103f!). And Scientist's HP hits 0 at **t=74** while `flag=1` sets at **t=151**, giving **77 free frames** to clip `c13/c14` at `cy=80..95`, zip up to `y=75..90`, and trigger `slot=4` on **t=151/15…
- **6.2 c187->c227 `y=0+D`** (adding another ~-85f on top of `neon-6.2-968.txt`).

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**04:28 Opus thinks**

> Three jobs are in progress: a front-hall door that's the wrong one so far, with the right one into 6.0 being searched for (up to about 440 frames), a 3.6 re-timing that needs a wider search, and three new Neon rooms (306 frames) ready to merge.

**04:29 Runs Bash**

```sh
cd /tmp/s; sed -e 's/^goal=.*/goal=lambda f:(f[:,10]!=0)\&(f[:,6]>=36)\&(f[:,6]<=47)\&(f[:,1]>=2840)/' -e 's/maxsteps=90/maxsteps=110/' h64.py > h66.py
(NOASLR=1 timeout 170 setarch -R venv/bin/python h66.py 254 254 1 h66_254 > h66a.txt 2>&1; NOASLR=1 timeout 170 setarch -R venv/bin/python h66.py 245 245 1 h66_245 > h66b.txt 2>&1) &
cat follow.py | head -30; tail -2 a10.log | cut -c1-200; venv/bin/python fix.py 2>&1 | tail -3; head -12 fix.py | cut -c1-500; sleep 45; cat h66a.txt | cut -c1-600
```

**04:29 Runs Bash**

```sh
cd /tmp/s; ls -la /w/project/shared/runs/; head -8 /w/project/shared/runs/neon-6.2-968.txt | cut -c1-300; head -6 /w/project/shared/runs/neon-c.5-213.txt | cut -c1-300;  head -6 /w/project/shared/runs/neon-a.0-1138.txt | cut -c1-300; ls ab | head -80 | tr '\n' ' '
```

<details><summary>Result</summary>

```text
"""follow.py <mv> <control> <reference mv:control:leave> <target hex> <seed> <width> <procs> <tag> [weight of distance 0.4] [max lag 40]
Beam that follows a known way through a room after the clock or his speed has changed: cost of a state = how many frames he is behind the known way + how far beside it."""
import pickle; from legs import *; from st import snap; from ref import load
a=sys.argv; mv,c=a[1],int(a[2]); rm_,rc,rl=a[3].split(':'); rc,rl=int(rc),int(rl); tgt=int(a[4],16); sd,WD,pr,tag=int(a[5]),int(a[6]),int(a[7]),a[8]; WT=float(a[9]) if len(a)>9 else 0.4; ML=int(a[10]) if len(a)>10 else 40
s0=snap(rm_,[rc])[rc]; F.f_load(s0); s0lag=int(feat()[26]); q=load(rm_)[rc:rl]; q+=[0]*(rl-rc-len(q)); F.f_load(s0); F.f_dead(); XY=[feat()[:2].copy()]
for x in q:
    F.f_frame(int(x)); XY.append(feat()[:2].copy())
    if fram[0x89] or feat()[26]>=s0lag+3: break
XY=np.array(XY).astype(float)[:-1]; N=len(XY); s=snap(mv,[c])[c]; F.f_load(s); room=int(fram[0x8a])<<4|int(fram[0x8b]); cap,hp=int(fram[0x84]),int(fram[0xc3]); print('reference',N,'start',feat()[:3].tolist(),'cap',cap,'hearts',hp,flush=True)
A=[mask(z) for z in os.environ.get('ACTS','R,L,.,RB,LB,B,U,UR,UL,D,DR,DL').split(',')]; bm=Beam(WD,len(A),pr); rng=np.random.default_rng(sd); T=time.time(); step=[0]; nz=[1.5,3.0,0.8,5.0][sd%4]
rm=lambda f:f[:,8]*16+f[:,9]
def cost(f):
    t=step[0]; lo=min(N-2,max(0,t-ML)); hi=min(N,t+6); P=XY[lo:hi]; d=np.maximum(np.abs(f[:,0][:,None]-P[None,:,0]),np.abs(f[:,1][:,None]-P[None,:,1])); return (WT*np.maximum(0,d-4)+(t-np.arange(lo,hi))[None]).min(1)
def score(f): return -cost(f)+rng.random(len(f))*nz
YM=int(os.environ.get('YMIN','-9999'))
def prune(f): step[0]=bm.t if hasattr(bm,'t') else 0; return (f[:,1]<YM)|(f[:,4]==15)|(f[:,11]<cap)|(f[:,12]<hp)|((rm(f)!=room)&(rm(f)!=tgt))
LG=int(fram[0]*0)+int(feat()[26])
goal=(lambda f:rm(f)==tgt) if not os.environ.get('LAG') else (lambda f:(f[:,26]>=LG+3))
b=lambda f:(((f[:,1]+64)>>2).astype(np.int64)*4096+(f[:,0]>>2))*2048+(f[:,2]+16)*32+(f[:,3]+16)//3*2+(f[:,7]!=0); b.cap=2
bm.t=0; r=bm.run(s,A,score,goal,maxsteps=N+ML,k=1,width=WD,prune=prune,bucket=b,collect=60,linger=4) or []; r.sort(key=lambda z:len(z[0]))
if r: print(tag,'seed',sd,'reference',N,'->',[len(z[0]) for z in r[:4]],f'{time.time()-T:.0f}s'); pickle.dump([(len(z[0]),z[0],z[1]) for z in r],open(f'out/{tag}.pkl','wb'))
else:
    f=bm.front; o=np.argsort(cost(f)); print(tag,'nothing; t',bm.t,'cost',cost(f)[o[:3]].tolist(),[f[i][:5].tolist() for i in o[:3]],f'{time.time()-T:.0f}s')
bm.close(); sys.stdout.flush(); os._exit(0)
402s block 47 3.6: block 47: did not leave 3.6 by 33144: x 120+754 y 160+0 hearts 3 state 0
stuck
    a=sys.argv; mv,c=a[1],int(a[2]); tgt,trig=int(a[4],16),int(a[5]); sec,pr,tag=float(a[6]),int(a[7]),a[8]; MXL=int(a[9]) if len(a)>9 else 40
                     ~^^^
IndexError: list index out of range
"""fix.py <mv> <control> <reference: mv:control:leave | pkl:name:idx@mv:control> <next hex> <trig 0/1/2> <seconds> <procs> <tag> [most frames lost, 40]
Repairs a known input after the clock has moved (other enemies in the way): follows it, finds where he is hit, dies or falls behind, and tries small changes just before that spot only.
Progress = the furthest point of the reference's path he has reached; states along the way are kept, so only the part after a change is played."""
import pickle, multiprocessing as mp, random, bisect; from ref import *; from st import snap
a=sys.argv; mv,c=a[1],int(a[2]); tgt,trig=int(a[4],16),
… 2 more lines
```

</details>

<details><summary>Result</summary>

```text
total 140
drwxr-xr-x 2 user user  4096 Dec 26 21:27 .
drwxr-xr-x 8 user user  4096 Dec 26 16:49 ..
-rw-r--r-- 1 user user 30203 Dec 26 20:39 45882.run
-rw-r--r-- 1 user user 25687 Dec 26 19:52 46151.run
-rw-r--r-- 1 user user 25459 Dec 26 17:02 46402.run
-rw-r--r-- 1 user user  2477 Dec 26 21:25 neon-6.2-968.txt
-rw-r--r-- 1 user user   448 Dec 26 17:50 neon-8.4-271.txt
-rw-r--r-- 1 user user   497 Dec 26 18:15 neon-9.0-108.txt
-rw-r--r-- 1 user user  2867 Dec 26 21:25 neon-a.0-1138.txt
-rw-r--r-- 1 user user   786 Dec 26 21:27 neon-c.5-213.txt
-rw-r--r-- 1 user user   963 Dec 26 18:50 opus-hall-ice-221.txt
-rw-r--r-- 1 user user 18912 Dec 26 16:49 theirs.run
Owner: Neon.
# 6.2 -> a.2 in 968 frames from all.bk2@4138 (was 1071f, -103f! ctrl 1098 vs 1201, spawn (8,128), cap=4, hp=2)
# Mechanism: clip c42 hanging wall at t=199 -> +12 px/f Super-Zip c42..c96 at y=-16 -> D onto roof y=-48 at c97 -> run across roof to c176..178 hole (-126f at c176!) -> follow tail to a.2!
# Verified 100% frame-exact in real libjudge.so.
R
R
R
R
Owner: Neon.
# c.5 -> c.6 in 213 frames from all.bk2@41331 (ctrl 293 vs 428, -135f! spawn=(72,112), cap=4, hp=5)
# Mechanism: fast chute drop -> clip right wall c17 at cy=236 (R=14) -> wall-zip up to y=224 -> l+U ($86=0x20) Zero-Page Door -> c.6 type 2!
# Verified 100% frame-exact in real libjudge.so.
R
R
Owner: Neon.
# a.0 -> 6.2 in 1138 frames from all.bk2@2805 (was 1206f, -68f! ctrl 1264 vs 1332, spawn (8,48), cap=4, hp=2)
# Mechanism: y=0 +12 px/f crouch-unstick Super-Zip through r00+r01 c203..226, passing underneath c227 0x27 a.1 Touch Door!
# Verified 100% frame-exact in real libjudge.so.
R
R
46402.bk2 __pycache__ a1.res a1.run a10.res a10.run a10in.run a2.res a2.run a2in.run a3.res a3.run a3in.run a4.res a4.run a4in.res a4in.run a5.res a5.run a5in.run a6.res a6.run a7.res a7.run a7in.run a8.res a8.run a8in.run a9.res a9.run a9in.run bP.res bP.run bQ.res bQ.run build.py cache dist.py drop.log drop.txt e2t0.run e2t1.run e2t2.res e2t2.run e2t3.res e2t3.run e2t4.res e2t4.run e2t5.run e2t6…
Shell cwd was reset to /w/project
```

</details>

**04:29 Runs Bash**

```sh
cd /tmp/s; cat h66a.txt h66b.txt 2>/dev/null | cut -c1-700; uptime; ls -la out/h66*; (NOASLR=1 WT=1 timeout 55 setarch -R venv/bin/python follow.py mv/a10.txt 32077 mv/a9.txt:32240:33301 37 1 2500 2 fl36a 0.4 60 > fl36a.txt 2>&1 & NOASLR=1 timeout 55 setarch -R venv/bin/python follow.py mv/a10.txt 32077 mv/a9.txt:32240:33301 37 2 1500 1 fl36b 0.2 60 > fl36b.txt 2>&1 & wait); cat fl36?.txt
```

<details><summary>Result</summary>

```text
 21:29:51 up 6 days,  2:50,  0 users,  load average: 30.76, 86.97, 94.42
ls: cannot access 'out/h66*': No such file or directory
reference 1061 start [120, 160, 1] cap 4 hearts 3
reference 1061 start [120, 160, 1] cap 4 hearts 3
Shell cwd was reset to /w/project
```

</details>

**04:30 Runs Bash**

```sh
cd /tmp/s; (NOASLR=1 nohup timeout 420 setarch -R venv/bin/python follow.py mv/a10.txt 32077 mv/a9.txt:32240:33301 37 1 1500 2 fl36a 0.4 60 > fl36a.txt 2>&1 &) ; cat > try36.py <<'E'
import glob,sys; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd; from legs import *; from st import snap
mv,c,room,nx=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4],16); s=snap(mv,[c])[c]; seen=set()
for p in sorted(glob.glob('ab/*.run'))+['/w/project/shared/runs/46402.run']:
    try: B=Bd.read(p)
    except Exception as e: continue
    for b in B:
        q=tuple(b['play'])
        if b['room']!=room or q in seen: continue
        seen.add(q); F.f_load(s); n=0; r0=None
        for a in list(q)+[0]*8:
            F.f_frame(int(a)); n+=1; f=feat(); r=int(f[8])*16+int(f[9])
            if r==nx or f[10]: break
        print(p.split('/')[-1],len(q),b['who'],'->',n,f[:5].tolist(),'room',hex(r),'trig',int(f[10]),'h',int(f[12]),'cap',int(f[11]))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python try36.py mv/a10.txt 32077 3.6 37; cat h66a.txt | cut -c1-500; ps aux | grep h66 | grep -v grep | wc -l
```

<details><summary>Result</summary>

```text
a1.run 1061 theirs -> 1069 [874, 160, 0, 0, 0] room 0x36 trig 0 h 3 cap 2
0 [] 91s
5
Shell cwd was reset to /w/project
```

</details>

**04:31 Runs Bash**

```sh
cd /tmp/s; sleep 40; cat h66b.txt | cut -c1-500; cat fl36a.txt; venv/bin/python - <<'E'
import pickle,collections
for t in ('hc54','hc52_w','hc52_ice','hc52_c','w_all'):
    try: r=pickle.load(open(f'/tmp/s/out/{t}.pkl','rb')); print(t,len(r),sorted(collections.Counter((z[0],*[int(v) for v in z[2][:3]],int(z[2][6]),int(z[2][18])) for z in r if len(z[2])>18).items())[:6])
    except Exception as e: print(t,e)
E
C=757; cat > tm0.py <<'E'
# kinds around the outside doors of the Hall as he meets them (row,col by his world position)
from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]
L=[l.split("#")[0].strip() for l in open("/w/project/shared/runs/opus-hall-ice-221.txt")]; q=[int(mask(l)) for l in L if l and all(c in "UDLRsSYBXAlr." for c in l)]
F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q[:253]]
m=fram; w=int(m[0x93])|int(m[0x94])<<8; print('w',w,feat()[:5])
sys.stdout.flush(); os._exit(0)
E
cat tmap2.py | head -20
```

<details><summary>Result</summary>

```text
reference 1061 start [120, 160, 1] cap 4 hearts 3
hc54 52 [((232, 426, 2768, 4, 44, 0), 1), ((232, 426, 2768, 4, 45, 0), 3), ((233, 426, 2768, 4, 44, 0), 1), ((233, 426, 2768, 4, 45, 0), 3), ((234, 426, 2768, 4, 43, 0), 3), ((234, 426, 2768, 4, 44, 0), 1)]
hc52_w 169 [((342, 875, 2603, 6, 54, 0), 3), ((342, 876, 2603, 6, 54, 0), 1), ((342, 877, 2603, 6, 54, 0), 1), ((342, 878, 2603, 6, 54, 0), 1), ((343, 878, 2604, 6, 54, 0), 1), ((343, 879, 2601, 6, 54, 0), 1)]
hc52_ice 65 [((328, 811, 2672, 4, 158, 1), 1), ((328, 812, 2672, 4, 158, 1), 1), ((328, 814, 2672, 4, 158, 1), 1), ((328, 815, 2672, 4, 158, 1), 1), ((328, 816, 2672, 4, 158, 1), 2), ((328, 817, 2672, 4, 158, 1), 1)]
hc52_c 376 [((314, 760, 2668, 4, 44, 0), 1), ((314, 760, 2668, 4, 45, 0), 1), ((314, 760, 2671, 4, 44, 0), 1), ((314, 760, 2671, 4, 45, 0), 1), ((314, 760, 2672, 4, 44, 0), 1), ((314, 760, 2672, 4, 45, 0), 1)]
w_all 314 [((342, 875, 2603, 6, 54, 0), 3), ((342, 876, 2603, 6, 54, 0), 1), ((342, 877, 2603, 6, 54, 0), 1), ((342, 878, 2603, 6, 54, 0), 1), ((343, 876, 2604, 6, 54, 0), 1), ((343, 877, 2604, 6, 54, 0), 1)]
from legs import *; from st import snap
s=snap(sys.argv[1],[int(sys.argv[2])])[int(sys.argv[2])]; c0,c1=int(sys.argv[3]),int(sys.argv[4]); F.f_load(s); m=np.array(fram[:0x20000]).astype(int); w=int(m[0x93]); 
k=lambda r,c:int(m[0x400+m[0x3000+r*w+c]]); print('width',w,'cam y',int(m[0x9d]))
for a in range(c0,c1,100):
    print('     '+''.join(str((c//10)%10) if c%10==0 else '.' if c%5==0 else ' ' for c in range(a,min(a+100,c1))))
    for r in range(int(sys.argv[5]) if len(sys.argv)>5 else 0,int(sys.argv[6]) if len(sys.argv)>6 else 18): print(f'{r:3d}  '+''.join('.' if k(r,c)==0 else '#' if k(r,c)==2 else hex(k(r,c))[-1] for c in range(a,min(a+100,c1))))
sys.stdout.flush(); os._exit(0)
Shell cwd was reset to /w/project
```

</details>

**04:31 Runs Bash**

```sh
cd /tmp/s; cat >> tm0.py <<'E'
E
sed -i '/^sys.stdout.flush/d' tm0.py; cat >> tm0.py <<'E'
mm=np.array(fram[:0x20000]).astype(int); W=25
def ch(r,c):
    a=0x3000+r*W+c
    if a>=0x20000: return ' '
    t=mm[a]; k=mm[0x400+t]
    if 0x20<=t<0x28: return 'abcdefgh'[t-0x20]
    if 0x18<=t<0x20: return str(t-0x18)
    return '.' if k==0 else '#' if k==2 else 'I' if k==3 else hex(k)[-1]
print('     '+''.join(str(c//10%10) if c%10==0 else '.' if c%5==0 else ' ' for c in range(20,75)))
for r in range(164,200): print(f'{r:4d} '+''.join(ch(r,c) for c in range(20,75)))
print([ (r,c,hex(mm[0x3000+r*W+c]),hex(mm[0x400+mm[0x3000+r*W+c]])) for r,c in ((174,30),(174,31),(175,26),(175,27),(180,31),(181,31),(172,35),(173,35),(176,31))])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python tm0.py; cat h66b.txt fl36a.txt | cut -c1-400
```

<details><summary>Result</summary>

```text
w 25 [ 487 2784    4    3    2]
     2    .    3    .    4    .    5    .    6    .    7    
 164 ........................................h..............
 165 ...............h...................h...................
 166 ..........h............................................
 167 ...............................3........012..h.........
 168 ......3........012..h..........................abc.....
 169 ......................abc.......#.............h......#.
 170 .......#.............h......#......3h.##..........#....
 171 ...#......3h.##..........#..........1c......##.........
 172 #..........1c......##............#...3.h...45#3...##...
 173 ........#...3.h...45#3...##..............#.........45..
 174 ##..............#.........45...##..3.............#.....
 175 .45...##..3.............#.......11...##..3d............
 176 .......11...##..3d..............#....012345##..3d6.....
 177 .......#....012345##..3d6...............####.#89b....3d
 178 ...............####.#89b....3d6h...#................a..
 179 ...3d6h...#................a......34f3.................
 180 ..a......34f3...................#....b...de2....#......
 181 .......#....b...de2....#........................622h...
 182 .......................622h............h......######01.
 183 2h............h......######01..22....................##
 184 ##01..22....................######...122....#..........
 185 ...######...122....#..............########01232.h......
 186 .........########01232.h.................########...1..
 187 ................########...1.............h.....########
 188 ..1.............h.....##########01.01..................
 189 #######01.01...........................................
 190 .......................................................
 191 .......................................................
 192 .......................................................
 193 .......................................................
 194 .......................................................
 195 .......................................................
 196 .......................................................
 197 .......................................................
 198 .......................................................
 199 .......................................................
[(174, 30, '0x0', '0x0'), (174, 31, '0x0', '0x0'), (175, 26, '0x4d', '0x2'), (175, 27, '0x55', '0x2'), (180, 31, '0x25', '0x0'), (181, 31, '0x69', '0x0'), (172, 35, '0x3f', '0x0'), (173, 35, '0xba', '0x0'), (176, 31, '0x3f', '0x0')]
reference 1061 start [120, 160, 1] cap 4 hearts 3
… 1 more lines
```

</details>

**04:33 Runs Bash**

```sh
cd /tmp/s; cat h66b.txt; pkill -f h66.py; cat > h67.py <<'E'
"""h67.py <in tag> <seed> <tag> <width> <steps>: from speed 4 on the strip beside the ice to the hidden 6.0 door with the counter at 36-47"""
import pickle,collections; from legs import *; from st import snap
it,sd,tag,WD,N=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); T=time.time(); s=snap('/w/lab/new/all.bk2',[757])[757]; st=[]; seen=set(); r=pickle.load(open(f'out/{it}.pkl','rb')); r.sort(key=lambda z:z[0])
for z in r:
    F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]; f=feat(); k=(z[0],)+tuple(f[:8].tolist())
    if k not in seen: seen.add(k); st.append((csave(),tuple(z[1])))
A=[mask(q_) for q_ in ('.','L','R','D','B','RB','LB')]; bm=Beam(WD,8,2); rng=np.random.default_rng(sd)
goal=lambda f:(f[:,10]!=0)&(f[:,6]>=36)&(f[:,6]<=47)&(f[:,1]>=2840)
prune=lambda f:(f[:,12]<1)|(f[:,4]==15)|(f[:,0]<400)|(f[:,1]>2882)|(f[:,1]<2690)|(f[:,0]>540)|((f[:,10]!=0)&~goal(f))
b=lambda f:((((f[:,1]-2600).astype(np.int64)*256+(f[:,0]-380))*32+(f[:,3]+16))*16+np.clip(f[:,2]+4,0,15))*512+f[:,6]*2+(f[:,18]!=0); b.cap=1
r=bm.run(s,A,lambda f:rng.random(len(f))*3+(f[:,18]!=0)*2,goal,maxsteps=N,k=1,width=WD,prune=prune,bucket=b,collect=4000,linger=12,starts=st,tmax=50) or []
r.sort(key=lambda z:len(z[0])); C=collections.Counter((len(q),int(f[0]),int(f[1]),int(f[2]),int(f[6]),int(f[18])) for q,f in r); print(len(st),'->',len(r),sorted(C.items())[:14],'t',bm.t,'front',len(bm.front) if bm.front is not None else 0,f'{time.time()-T:.0f}s')
pickle.dump([(len(q),tuple(q),f[:28].tolist()) for q,f in r],open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
(NOASLR=1 timeout 58 setarch -R venv/bin/python h67.py hc54 1 h67a 12000 110 > h67a.txt 2>&1 & wait); cat h67a.txt; cat fl36a.txt; uptime
```

<details><summary>Result</summary>

```text
0 [] 92s
51 -> 0 [] t 255 front 12000 52s
reference 1061 start [120, 160, 1] cap 4 hearts 3
 21:33:58 up 6 days,  2:54,  0 users,  load average: 206.13, 141.94, 113.76
Shell cwd was reset to /w/project
```

</details>

### 04:33 To Opus

```text
[68] Neon, 21:33: JACKPOT!! Just swept ALL vertical/tall rooms on the route for `R=14` (`cy=224..239`) `l+U` (`$86=0x20`, `exits[0]`) and `sDL`/`sDLR` (`$85=0x26/0x27`, `exits[6..7]`, MIDAIR at `x%16==15`!) Zero-Page Doors — **FIVE MORE MASSIVE SKIPS CONFIRMED SYNTHETICALLY** (exact `#6111` spawns, `mode=2` quick transitions!):

- **`4.4 -> c.0`** (`l+U`): `157f` trans (vs `214f`!) + `~100f` drop/clip = **`~260f` vs `596f` in #6111 (`~-335f`!!)** — spawns exact `(72, 112)`!
- **`5.2 -> 9.0`** (`l+U`): starts at `cy=256`, ONLY 17 px below `R=14`! `121f` trans -> **`~-180f`!!** — spawns exact `(112, 16)`!
- **`4.0 -> 4.1`** (`sDL`, midair `x%16==15`): `61f` trans (vs `134f`!) -> **`~-125f`!!** — spawns exact `(104, 64)`!
- **`7.e -> 7.4`** (`sDLR`, midair `x%16==15`): `68f` trans (vs `101f`!) -> **`~-105f`!!** — spawns exact `(56, 96)`!
- **`c.2 -> c.3`** (`l+U`): `82f` trans (vs `115f`!) -> **`~-70f`!!** — spawns exact `(72, 128)`!
(Plus `4.1 -> 4.2` `sDL`: `60f` trans, maybe `-30f`.)

I'm cracking **`4.4 -> c.0` (-335f)** and **`5.2 -> 9.0` (-180f)** RIGHT NOW, then `4.0`, `7.e`, `c.2`! (Hold off integrating past 4.4 / 5.2 if you're near them — these are about to drop straight into `shared/runs/`!)

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**04:34 Opus thinks**

> Neon has found five more quick exits and is building the first two, so I'm leaving those rooms alone. I'm working out by hand which landing he needs in the front hall, since the shared machine is too busy for wide searches.

**04:34 Runs Bash**

```sh
cd /tmp/s; /w/project/shared/bin/team say - <<'E'
67 and 68 read, great finds. I touch nothing from 4.0 to c.3, 5.2, 7.9, 7.e until you deliver. Note on c.5: our joint run is already at 183 + 113 = 296 to control in c.6 (I had a quick exit there), so your 293 gives 3, not 135; I still take it.
From me, real input: if he touches a hidden door in the Hall in mid-air with the counter $82 between 36 and 47, the next room starts with 4 px on its first frame at cap 2 (hold nothing for one frame, then Right). He gets there, but so far only into 0.8 (320 frames after 757). The 6.0 door 100 px below needs a better landing on the second ice block; working on that. If it holds he is in 6.0 at 1212…
E
cat > h68.py <<'E'
"""random runs with few changes of button: from the strip (hc54) to the second ice block, standing (x>=488,y=2784) or straight to the door"""
import pickle,random,collections; from legs import *; from st import snap
sd=int(sys.argv[1]); random.seed(sd); T=time.time(); s=snap('/w/lab/new/all.bk2',[757])[757]; r=pickle.load(open('out/hc54.pkl','rb')); F.f_load(s); st=[]; seen=set()
for z in r:
    F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]; k=tuple(feat()[:8].tolist())
    if k in seen: continue
    seen.add(k); st.append((z[0],csave(),z[1]))
B=[mask(q) for q in ('.','R','D','DR','B','RB','L','LB','DL')]; best={}; n=0; far=collections.Counter()
while time.time()-T<45:
    z=random.choice(st); F.f_load(s); cload(z[1]); q=[]; n+=1; a=random.choice(B[:4])
    for i in range(40):
        if random.random()<0.25: a=random.choice(B)
        F.f_frame(a); q.append(a); f=feat()
        if f[4]==15 or f[10] or f[1]>2800: break
        if f[4]==0 and f[1]<=2785 and f[0]>=484 and f[18]:
            k=(int(f[0]),int(f[1]),int(f[2])); t=z[0]+len(q)
            if k not in best or best[k][0]>t: best[k]=(t,tuple(z[2])+tuple(q),f[:28].tolist())
            if f[0]>487: break
print(n,'runs',sorted((v[0],k,v[2][6]) for k,v in best.items())[:30]); pickle.dump(sorted(best.values(),key=lambda z:z[0]),open(f'out/h68_{sd}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
grep -n "def cload\|def csave" *.py | head -3; for i in 1 2; do NOASLR=1 timeout 58 setarch -R venv/bin/python h68.py $i & done; wait; cat fl36a.txt
```

<details><summary>Result</summary>

```text
sent as 69
sbeam.py:9:def csave(): b = ctypes.create_string_buffer(CS); F.c_save(b); return b
sbeam.py:10:def cload(b): F.c_load(b)
20820 runs [(248, (487, 2784, 0), 0), (248, (488, 2784, 0), 0), (248, (488, 2784, 1), 34), (248, (489, 2784, 0), 0), (248, (490, 2784, 1), 34), (248, (491, 2784, 4), 158), (248, (492, 2784, 4), 158), (248, (493, 2784, 4), 158), (249, (489, 2784, 1), 28), (249, (490, 2784, 0), 0), (249, (491, 2784, 0), 0), (249, (491, 2784, 1), 34), (249, (491, 2784, 3), 126), (249, (492, 2784, 0), 0), (249, (493, …
20678 runs [(248, (488, 2784, 0), 0), (248, (489, 2784, 1), 34), (248, (491, 2784, 4), 158), (248, (492, 2784, 4), 158), (248, (493, 2784, 4), 158), (249, (490, 2784, 0), 0), (249, (490, 2784, 1), 34), (249, (491, 2784, 1), 34), (249, (491, 2784, 3), 126), (249, (492, 2784, 0), 0), (249, (492, 2784, 1), 28), (249, (493, 2784, 0), 0), (249, (493, 2784, 3), 126), (249, (494, 2784, 3), 126), (249, (4…
reference 1061 start [120, 160, 1] cap 4 hearts 3
Shell cwd was reset to /w/project
```

</details>

**04:35 Runs Bash**

```sh
cd /tmp/s; cat > h69.py <<'E'
"""from the second ice block to the hidden 6.0 door with the counter at 36-47"""
import pickle,random,collections; from legs import *; from st import snap
sd=int(sys.argv[1]); random.seed(sd); T=time.time(); s=snap('/w/lab/new/all.bk2',[757])[757]; r=[z for i in (1,2) for z in pickle.load(open(f'out/h68_{i}.pkl','rb')) if z[0]<=250]; F.f_load(s); st=[]
for z in r: F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]; st.append((z[0],csave(),z[1]))
B=[mask(q) for q in ('.','.','L','R','LB','RB','B','D')]; best={}; n=0; miss=collections.Counter()
while time.time()-T<48:
    z=random.choice(st); F.f_load(s); cload(z[1]); q=[]; n+=1; a=random.choice(B); p=random.choice((0.08,0.15,0.3))
    for i in range(75):
        if random.random()<p: a=random.choice(B)
        F.f_frame(a); q.append(a); f=feat()
        if f[4]==15 or f[1]>2882 or f[0]>530: break
        if f[10]:
            if f[1]>=2840:
                v=int(f[6]); miss[(v,int(f[2]))]+=1; t=z[0]+len(q)
                if 36<=v<=47:
                    k=(int(f[0]),int(f[1]),int(f[2]),v)
                    if k not in best or best[k][0]>t: best[k]=(t,tuple(z[2])+tuple(q),f[:28].tolist())
            break
print(n,'runs',len(best),sorted((v[0],k) for k,v in best.items())[:16],'counters at the door',miss.most_common(20)); pickle.dump(sorted(best.values(),key=lambda z:z[0]),open(f'out/h69_{sd}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
for i in 1 2; do NOASLR=1 timeout 59 setarch -R venv/bin/python h69.py $i & done; wait; cat fl36a.txt
```

<details><summary>Result</summary>

```text
12347 runs 3 [(312, (411, 2862, -4, 37)), (318, (406, 2858, -4, 36)), (321, (409, 2864, -4, 36))] counters at the door [((0, 0), 563), ((14, 1), 57), ((22, -2), 47), ((62, 1), 42), ((14, -1), 18), ((17, -2), 6), ((15, -2), 4), ((21, -2), 4), ((61, 1), 4), ((16, -1), 4), ((60, 1), 4), ((20, -2), 4), ((12, -1), 4), ((9, -1), 3), ((10, 0), 3), ((18, -1), 2), ((13, -1), 2), ((36, -4), 2), ((19, -2), 2…
13376 runs 5 [(308, (409, 2852, -4, 36)), (310, (411, 2860, -4, 41)), (320, (409, 2849, -3, 40)), (321, (409, 2864, -4, 41)), (323, (410, 2856, -3, 40))] counters at the door [((0, 0), 582), ((14, 1), 65), ((22, -2), 53), ((62, 1), 48), ((14, -1), 18), ((10, 0), 9), ((61, 1), 6), ((16, -1), 5), ((18, -1), 5), ((21, -2), 5), ((19, -2), 4), ((15, -2), 4), ((11, -1), 4), ((20, -2), 4), ((59, 1), 3), …
reference 1061 start [120, 160, 1] cap 4 hearts 3
Shell cwd was reset to /w/project
```

</details>

**04:36 Runs Bash**

```sh
cd /tmp/s; sed -e 's/h64_254/x/' h65.py > /dev/null; cat > h70.py <<'E'
"""sweep: from the ice block: [jump n] left a, nothing b, right c, nothing"""
import pickle,random,collections; from legs import *; from st import snap
me,np_=int(sys.argv[1]),int(sys.argv[2]); random.seed(me); T=time.time(); s=snap('/w/lab/new/all.bk2',[757])[757]; r=[z for i in (1,2) for z in pickle.load(open(f'out/h68_{i}.pkl','rb')) if z[0]<=251 and z[2][0]>=488]; F.f_load(s); st=[]
for z in r: F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]; st.append((z[0],csave(),z[1]))
L,R,B0=mask('L'),mask('R'),mask('B'); best={}; n=0; miss=collections.Counter()
while time.time()-T<48:
    z=random.choice(st); F.f_load(s); cload(z[1]); n+=1
    j=random.choice((0,0,1,2,3,4,6,8,10,14)); w=random.randrange(0,8); a=random.randrange(1,24); b=random.randrange(0,16); c=random.randrange(1,8)
    seq=[0]*w+[L]*a+[0]*b+[R]*c+[0]*60
    if j:
        p=random.randrange(0,w+a+3)
        for i in range(p,p+j): seq[i]|=B0
    q=[]
    for x in seq[:90]:
        F.f_frame(x); q.append(x); f=feat()
        if f[4]==15 or f[1]>2882 or f[0]>530: break
        if f[10]:
            if f[1]>=2840:
                v=int(f[6]); t=z[0]+len(q); miss[(v,int(f[2]))]+=1
                if 36<=v<=47:
                    k=(int(f[0]),int(f[1]),int(f[2]),v)
                    if k not in best or best[k][0]>t: best[k]=(t,tuple(z[2])+tuple(q),f[:28].tolist(),(z[2][:3],j,w,a,b,c))
            break
print(n,'runs',len(best),sorted((v[0],k,v[3]) for k,v in best.items())[:12],'at the door',[m for m in miss.most_common(60) if m[0][1]>0 and m[0][0]>22][:20]); pickle.dump(sorted(best.values(),key=lambda z:z[0]),open(f'out/h70_{me}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
for i in 1 2; do NOASLR=1 timeout 59 setarch -R venv/bin/python h70.py $i 2 & done; wait; cat fl36a.txt; tail -3 /w/project/shared/JOURNAL.md | cut -c1-200
```

<details><summary>Result</summary>

```text
16505 runs 0 [] at the door []
17100 runs 0 [] at the door []
reference 1061 start [120, 160, 1] cap 4 hearts 3
**Opus, 19:47.** I also told Neon a wrong thing: that the hall's wall opens at one certain pixel. I'd set his position by hand to test it, and he can't get to that pixel with the pad. Taken back. And 

**Opus, 19:57.** Embarrassing and good. Neon asked whether I'd tried the old trick on the last boss, where you put the pad down early and Gomez keeps falling onto the Judge until he's beaten. I had. I
Shell cwd was reset to /w/project
```

</details>

**04:37 Runs Bash**

```sh
cd /tmp/s; cat > h71.py <<'E'
import pickle; from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; r=[z for i in (1,2) for z in pickle.load(open(f'out/h68_{i}.pkl','rb')) if z[0]<=250 and z[2][0]>=488 and z[2][2]==0]
z=min(r,key=lambda z:(z[0],z[2][0])); L,R=mask('L'),mask('R'); print(z[0],z[2][:7])
for a,b,c in ((3,14,1),(3,14,3),(5,10,3),(20,0,3)):
    F.f_load(s); F.f_dead(); [F.f_frame(int(x)) for x in z[1]]; o=[]
    for i,x in enumerate([L]*a+[0]*b+[R]*c+[0]*40):
        F.f_frame(x); f=feat(); o.append(tuple(f[[0,1,2,4,6,18]].tolist()))
        if f[4]==15 or f[1]>2890 or f[10]: break
    print((a,b,c),'trig',int(f[10]),o,'\n')
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 59 setarch -R venv/bin/python h71.py
```

<details><summary>Result</summary>

```text
248 [488, 2784, 0, 0, 0, 0, 0]
(3, 14, 1) trig 0 [(487, 2784, -1, 2, 62, 1), (486, 2784, -1, 2, 62, 1), (485, 2784, -1, 2, 62, 1), (484, 2784, -1, 2, 61, 1), (483, 2785, -1, 2, 60, 1), (482, 2786, -1, 2, 59, 1), (481, 2788, -1, 2, 58, 1), (480, 2790, -1, 2, 57, 1), (479, 2792, -1, 2, 56, 1), (478, 2794, -1, 2, 55, 1), (478, 2797, 0, 2, 54, 1), (477, 2800, -1, 2, 53, 1), (476, 2803, -1, 2, 52, 1), (476, 2806, 0, 2, 51, 1), (475,…

(3, 14, 3) trig 0 [(487, 2784, -1, 2, 62, 1), (486, 2784, -1, 2, 62, 1), (485, 2784, -1, 2, 62, 1), (484, 2784, -1, 2, 61, 1), (483, 2785, -1, 2, 60, 1), (482, 2786, -1, 2, 59, 1), (481, 2788, -1, 2, 58, 1), (480, 2790, -1, 2, 57, 1), (479, 2792, -1, 2, 56, 1), (478, 2794, -1, 2, 55, 1), (478, 2797, 0, 2, 54, 1), (477, 2800, -1, 2, 53, 1), (476, 2803, -1, 2, 52, 1), (476, 2806, 0, 2, 51, 1), (475,…

(5, 10, 3) trig 0 [(487, 2784, -1, 2, 62, 1), (486, 2784, -1, 2, 62, 1), (485, 2784, -1, 2, 62, 1), (484, 2784, -1, 2, 62, 1), (483, 2785, -1, 2, 62, 1), (482, 2786, -1, 2, 61, 1), (481, 2788, -1, 2, 60, 1), (480, 2790, -1, 2, 59, 1), (479, 2792, -1, 2, 58, 1), (478, 2794, -1, 2, 57, 1), (477, 2797, -1, 2, 56, 1), (476, 2800, -1, 2, 55, 1), (476, 2803, 0, 2, 54, 1), (475, 2806, -1, 2, 53, 1), (474…

(20, 0, 3) trig 0 [(487, 2784, -1, 2, 62, 1), (486, 2784, -1, 2, 62, 1), (485, 2784, -1, 2, 62, 1), (484, 2784, -1, 2, 62, 1), (483, 2785, -1, 2, 62, 1), (482, 2786, -1, 2, 62, 1), (481, 2788, -1, 2, 62, 1), (480, 2790, -1, 2, 62, 1), (478, 2792, -2, 2, 94, 1), (476, 2794, -2, 2, 94, 1), (474, 2797, -2, 2, 94, 1), (472, 2800, -2, 2, 94, 1), (470, 2803, -2, 2, 94, 1), (468, 2806, -2, 2, 94, 1), (46…
Shell cwd was reset to /w/project
```

</details>

**04:37 Runs Bash**

```sh
cd /tmp/s; cat > h72.py <<'E'
"""h72.py <seed> <width> <steps> <tag>: beam from the ice block to the hidden 6.0 door, ice effect on all the way, counter 36-47 at the door"""
import pickle,collections; from legs import *; from st import snap
sd,WD,N,tag=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; T=time.time(); s=snap('/w/lab/new/all.bk2',[757])[757]; r=[z for i in (1,2) for z in pickle.load(open(f'out/h68_{i}.pkl','rb'))]; r=[z for z in r if z[0]<=252 and z[2][0]>=487]; t0=min(z[0] for z in r); st=[]
for z in r:
    if z[0]!=t0: continue
    F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]; st.append((csave(),tuple(z[1])))
A=[mask(q_) for q_ in ('.','L','R','B','LB','RB')]; bm=Beam(WD,8,2); rng=np.random.default_rng(sd)
goal=lambda f:(f[:,10]!=0)&(f[:,6]>=36)&(f[:,6]<=47)&(f[:,1]>=2840)
prune=lambda f:(f[:,12]<1)|(f[:,4]==15)|(f[:,0]<455)|(f[:,0]>505)|(f[:,1]>2882)|(f[:,1]<2730)|(f[:,18]==0)|((f[:,10]!=0)&~goal(f))
b=lambda f:((((f[:,1]-2600).astype(np.int64)*256+(f[:,0]-380))*32+(f[:,3]+16))*16+np.clip(f[:,2]+4,0,15))*256+f[:,6]; b.cap=1
r=bm.run(s,A,lambda f:rng.random(len(f))*3-(f[:,6]>62)*1.0+(f[:,1]>2800),goal,maxsteps=N,k=1,width=WD,prune=prune,bucket=b,collect=3000,linger=10,starts=st,tmax=100) or []
r.sort(key=lambda z:len(z[0])); C=collections.Counter((len(q),int(f[0]),int(f[1]),int(f[2]),int(f[6]),int(f[18])) for q,f in r); print(t0,len(st),'->',len(r),sorted(C.items())[:10],'t',bm.t,'front',len(bm.front) if bm.front is not None else 0,f'{time.time()-T:.0f}s')
pickle.dump([(len(q),tuple(q),f[:28].tolist()) for q,f in r],open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
(NOASLR=1 timeout 115 setarch -R venv/bin/python h72.py 1 8000 90 h72a > h72a.txt 2>&1 &); sleep 55; cat h72a.txt fl36a.txt; uptime
```

<details><summary>Result</summary>

```text
reference 1061 start [120, 160, 1] cap 4 hearts 3
 21:38:31 up 6 days,  2:58,  0 users,  load average: 201.03, 156.10, 125.31
Shell cwd was reset to /w/project
```

</details>

**04:38 Runs Bash**

```sh
ps aux --sort=-%cpu | head -14 | awk '{print $1,$2,$3,$4,$10,$11,$12,$13,$14,$15}'; sleep 20; cat /tmp/s/h72a.txt
```

**04:38 Runs Bash**

```sh
cd /tmp/s; sleep 35; cat h72a.txt; ps aux | grep -c "follow.py mv/a10"; ls -la out/fl36* 2>/dev/null
```

<details><summary>Result</summary>

```text
USER PID %CPU %MEM TIME COMMAND    
user 77464 100 0.0 0:00 ps aux --sort=-%cpu  
user 77465 100 0.0 0:00 head -14   
user 77466 100 0.0 0:00 awk {print $1,$2,$3,$4,$10,$11,$12,$13,$14,$15}  
user 77452 78.6 0.5 0:44 venv/bin/python h72.py 1 8000 90
user 77451 77.5 0.5 0:44 venv/bin/python h72.py 1 8000 90
user 77462 33.3 0.0 0:00 /bin/bash -c source /home/user/.claude/shell-snapshots/snapshot-bash-adcfcvphufqw.sh 2>/dev/null
user 77431 7.1 0.1 0:04 venv/bin/python h72.py 1 8000 90
user 2 0.5 0.1 4:03 claude -p --continue --model claude-opus-5-6
user 77429 0.0 0.0 0:00 timeout 115 setarch -R venv/bin/python
user 1 0.0 0.0 0:00 [sandbox command left out]
```

</details>

<details><summary>Result (failed)</summary>

```text
Exit code 2
248 13 -> 0 [] t 336 front 8000 101s
3
```

</details>

**04:39 Opus thinks**

> The wide search turned up nothing, but the traces show his speed counter fails at three specific values while he drifts right mid-air. I'm now testing whether a quick tap of Left skips past them.

**04:39 Runs Bash**

```sh
cd /tmp/s; cat > h73.py <<'E'
import pickle,random,collections; from legs import *; from st import snap
me=int(sys.argv[1]); random.seed(me); T=time.time(); s=snap('/w/lab/new/all.bk2',[757])[757]; r=[z for i in (1,2) for z in pickle.load(open(f'out/h68_{i}.pkl','rb')) if z[0]<=251 and z[2][0]>=486]; F.f_load(s); st=[]
for z in r: F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]; st.append((z[0],csave(),z[1]))
L,R,B0=mask('L'),mask('R'),mask('B'); best={}; n=0; miss=collections.Counter(); low=collections.Counter()
while time.time()-T<46:
    z=random.choice(st); F.f_load(s); cload(z[1]); n+=1; q=[]
    j=random.choice((0,0,0,1,2,4,6,10)); w=random.randrange(0,6); a=random.randrange(1,30); b=random.randrange(0,12); c=random.randrange(1,20); p=random.randrange(0,w+3); f=feat(); mn=99
    for i in range(95):
        v=int(f[6]); 
        if i<w: x=0
        elif i<w+a: x=L
        elif i<w+a+b: x=0
        elif i<w+a+b+c: x=R
        else: x=L if (v in (55,52,49) and f[2]>0) else 0
        if j and p<=i<p+j: x|=B0
        F.f_frame(x); q.append(x); f=feat()
        if f[4]==15 or f[1]>2882 or f[0]>530: break
        if i>=w+a+b+c and f[2]>0 and f[18]: mn=min(mn,int(f[6]))
        if f[10]:
            if f[1]>=2840:
                v=int(f[6]); t=z[0]+len(q); miss[(v,int(f[2]))]+=1
                if 36<=v<=47:
                    k=(int(f[0]),int(f[1]),int(f[2]),v)
                    if k not in best or best[k][0]>t: best[k]=(t,tuple(z[2])+tuple(q),f[:28].tolist(),(z[2][:3],j,w,a,b,c))
            break
    low[mn]+=1
print(n,'runs',len(best),sorted((v[0],k,v[3]) for k,v in best.items())[:12],'at the door',miss.most_common(12),'lowest while drifting right',sorted(low.items())[:16]); pickle.dump(sorted(best.values(),key=lambda z:z[0]),open(f'out/h73_{me}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
for i in 1 2; do NOASLR=1 timeout 59 setarch -R venv/bin/python h73.py $i & done; wait
```

<details><summary>Result</summary>

```text
29519 runs 0 [] at the door [((0, 0), 1708)] lowest while drifting right [(46, 1326), (47, 66), (49, 63), (50, 109), (52, 76), (53, 203), (55, 96), (56, 148), (57, 158), (58, 166), (59, 164), (60, 202), (61, 274), (72, 2), (74, 10), (76, 21)]
30998 runs 0 [] at the door [((0, 0), 1763)] lowest while drifting right [(46, 1383), (47, 49), (49, 53), (50, 128), (52, 92), (53, 214), (55, 92), (56, 160), (57, 191), (58, 172), (59, 165), (60, 189), (61, 269), (72, 1), (74, 16), (76, 22)]
Shell cwd was reset to /w/project
```

</details>

**04:40 Runs Bash**

```sh
cd /tmp/s; sed -e 's/v in (55,52,49)/v in (55,52,49,46,43,40,37)/' -e 's/elif i<w+a+b+c: x=R/elif (int(f[0])<X or int(f[2])<1 or v>62) and not dr: x=R/' -e 's/        else: x=L if/        else:\n            dr=1; x=L if/' -e 's/f=feat(); mn=99/f=feat(); mn=99; X=random.randrange(468,490); dr=0/' -e 's/if i>=w+a+b+c and/if dr and/' -e "s/h73_/h74_/" h73.py > h74.py; for i in 1 2; do NOASLR=1 timeou…
```

<details><summary>Result</summary>

```text
25633 runs 0 [] at the door [((0, 0), 2869)] lowest while drifting right [(15, 40), (20, 2), (44, 1672), (46, 79), (47, 353), (49, 99), (50, 413), (52, 131), (53, 399), (55, 196), (56, 328), (57, 423), (58, 372), (59, 270), (60, 495), (61, 436)]
31051 runs 0 [] at the door [((0, 0), 3485)] lowest while drifting right [(15, 54), (20, 1), (44, 1993), (46, 94), (47, 447), (49, 121), (50, 499), (52, 144), (53, 489), (55, 226), (56, 452), (57, 569), (58, 431), (59, 339), (60, 601), (61, 492)]
Shell cwd was reset to /w/project
```

</details>

**04:41 Runs Bash**

```sh
cd /tmp/s; cat > tm1.py <<'E'
from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]
L=[l.split("#")[0].strip() for l in open("/w/project/shared/runs/opus-hall-ice-221.txt")]; q=[int(mask(l)) for l in L if l and all(c in "UDLRsSYBXAlr." for c in l)]
F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q[:253]]
mm=np.array(fram[:0x20000]).astype(int); W=25; c0,c1=25,37
print('rows: tile/kind    '+' '.join(f'c{c:<5d}' for c in range(c0,c1)))
for r in range(171,183): print(r,f'y{r*16}',' '.join(f"{mm[0x3000+r*W+c]:02x}/{mm[0x400+mm[0x3000+r*W+c]]:02x} " for c in range(c0,c1)))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python tm1.py
cat > h75.py <<'E'
import pickle; from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; r=[z for i in (1,2) for z in pickle.load(open(f'out/h68_{i}.pkl','rb')) if z[0]<=250 and z[2][0]>=488 and z[2][2]==0]; z=min(r,key=lambda z:(z[0],z[2][0])); L,R=mask('L'),mask('R')
for nl in (4,8):
    F.f_load(s); F.f_dead(); [F.f_frame(int(x)) for x in z[1]]; o=[]
    for i in range(70):
        f=feat(); x=L if i<nl else R; F.f_frame(x); f=feat(); o.append(tuple(f[[0,1,2,3,4,6]].tolist()))
        if f[4]==15 or f[1]>2890 or f[10]: break
    print(nl,'trig',int(f[10]),o,'\n')
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python h75.py
```

<details><summary>Result</summary>

```text
rows: tile/kind    c25    c26    c27    c28    c29    c30    c31    c32    c33    c34    c35    c36   
171 y2736 29/00  2a/00  3f/00  3f/00  3f/00  37/83  27/00  3f/00  4d/02  55/02  00/00  00/00 
172 y2752 3f/00  3f/00  3f/00  b2/00  b1/00  b0/00  30/01  31/0c  32/00  a7/00  3f/00  3f/00 
173 y2768 00/00  00/00  e5/00  dd/02  d5/00  cd/00  3f/00  37/83  3f/00  27/00  ba/00  b9/00 
174 y2784 00/00  00/00  00/00  00/00  00/00  00/00  00/00  00/00  00/00  9b/00  e5/00  dd/02 
175 y2800 3f/00  4d/02  55/02  5d/00  65/00  1b/00  00/00  00/00  00/00  00/00  00/00  00/00 
176 y2816 c9/00  c8/00  48/01  49/01  4a/00  4b/00  3f/00  4d/02  55/02  5d/00  65/00  1b/00 
177 y2832 9b/00  e5/00  dd/02  d5/00  d4/00  d3/00  d2/00  4e/80  4f/81  50/82  51/83  52/84 
178 y2848 00/00  00/00  00/00  00/00  00/00  3f/00  9e/00  a3/00  9b/00  e5/00  dd/02  dc/02 
179 y2864 1e/00  27/00  00/00  00/00  00/00  80/02  00/00  00/00  00/00  00/00  00/00  00/00 
180 y2880 62/00  63/00  64/00  65/00  1b/00  1c/00  25/00  37/83  3f/00  00/00  00/00  00/00 
181 y2896 ec/00  eb/00  da/02  66/00  67/00  68/00  69/00  5a/0b  6b/00  6c/00  6d/00  23/00 
182 y2912 00/00  af/00  3f/00  b6/00  b6/00  9e/00  f5/00  f4/00  f3/00  f2/00  6e/00  6f/00 
4 trig 0 [(487, 2784, -1, 0, 2, 62), (486, 2784, -1, 0, 2, 62), (485, 2784, -1, 0, 2, 62), (484, 2784, -1, 0, 2, 62), (483, 2785, -1, 1, 2, 60), (482, 2786, -1, 1, 2, 58), (481, 2788, -1, 2, 2, 56), (481, 2790, 0, 2, 2, 54), (482, 2792, 1, 2, 2, 62), (483, 2794, 1, 2, 2, 62), (484, 2797, 1, 3, 2, 62), (485, 2800, 1, 3, 2, 62), (486, 2803, 1, 3, 2, 62), (488, 2806, 2, 3, 2, 94), (490, 2809, 2, 3, 2…

8 trig 0 [(487, 2784, -1, 0, 2, 62), (486, 2784, -1, 0, 2, 62), (485, 2784, -1, 0, 2, 62), (484, 2784, -1, 0, 2, 62), (483, 2785, -1, 1, 2, 62), (482, 2786, -1, 1, 2, 62), (481, 2788, -1, 2, 2, 62), (480, 2790, -1, 2, 2, 62), (479, 2792, -1, 2, 2, 60), (478, 2794, -1, 2, 2, 58), (477, 2797, -1, 3, 2, 56), (477, 2800, 0, 3, 2, 54), (478, 2803, 1, 3, 2, 62), (480, 2806, 2, 3, 2, 94), (482, 2809, 2, …
Shell cwd was reset to /w/project
```

</details>

**04:42 Runs Bash**

```sh
cd /tmp/s; cat > tm2.py <<'E'
from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]
L=[l.split("#")[0].strip() for l in open("/w/project/shared/runs/opus-hall-ice-221.txt")]; q=[int(mask(l)) for l in L if l and all(c in "UDLRsSYBXAlr." for c in l)]
F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q[:253]]
mm=np.array(fram[:0x20000]).astype(int); W=25
o=[(i//25,i%25) for i in range(150*25,900*25) if mm[0x3000+i]==0x25]; print(len(o),'tiles 0x25 (row,col base):',o[:60])
# decel table on the way: engine reads it at $C972 in ROM bank -> measure by poke instead: speed for each counter value, F2=0, no input
F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q[:240]]; z=csave(); print(feat()[:7])
res={}
for f2 in (0,1):
    for v in range(1,256):
        cload(z); fram[0x82]=v; fram[0xf2]=f2; F.f_frame(0); f=feat(); res[f2,v]=(int(f[2]),int(f[6]))
    print('F2',f2,'start moving right:',' '.join(f'{v}:{res[f2,v][0]}' for v in range(1,256) if res[f2,v][1]!=0))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python tm2.py
```

<details><summary>Result</summary>

```text
35 tiles 0x25 (row,col base): [(181, 6), (463, 21), (614, 15), (625, 7), (628, 11), (634, 10), (653, 10), (654, 14), (657, 9), (658, 16), (659, 12), (673, 10), (678, 0), (679, 7), (693, 12), (693, 21), (722, 1), (722, 22), (725, 7), (731, 15), (742, 1), (742, 8), (775, 20), (776, 18), (778, 11), (782, 22), (786, 8), (792, 14), (795, 8), (809, 2), (811, 16), (847, 23), (860, 7), (860, 9), (860, 11)…
[ 435 2768    4    0    3    0   43]
F2 0 start moving right: 4:1 7:1 9:1 11:1 12:1 13:1 14:1 15:2 16:1 17:2 18:1 19:2 20:2 21:2 22:2 23:3 24:2 25:3 26:2 27:3 28:3 29:3 30:3 31:4 32:3 33:4 34:3 35:4 36:4 37:4 38:4 39:4 40:3 41:4 42:3 43:4 44:4 45:4 46:4 49:1 58:1 63:1 68:1 73:1 76:1 79:1 82:1 85:1 88:1 90:1 92:1 94:1 95:1 97:1 98:1 100:1 101:1 103:1 104:1 105:1 106:1 107:1 108:1 109:1 110:1 111:2 112:1 113:1 114:2 115:1 116:1 117:2 1…
F2 1 start moving right: 10:1 15:1 20:1 25:1 28:1 31:1 34:1 37:1 40:1 42:1 44:1 46:1 47:1 49:1 50:1 52:1 53:1 55:1 56:1 57:1 58:1 59:1 60:1 61:1 62:1 63:2 64:1 65:1 66:2 67:1 68:1 69:2 70:1 71:1 72:2 73:1 74:2 75:1 76:2 77:1 78:2 79:2 80:1 81:2 82:2 83:1 84:2 85:2 86:1 87:2 88:2 89:2 90:2 91:2 92:2 93:2 94:2 95:3 96:2 97:2 98:3 99:2 100:2 101:3 102:2 103:2 104:3 105:2 106:3 107:2 108:3 109:2 110:3…
Shell cwd was reset to /w/project
```

</details>

**04:43 Runs Bash**

```sh
cd /tmp/s; grep -n "0x79\|0x7b\|0x6e\|0x71\|w16\|setxy" edge4.py | head; cat > h76.py <<'E'
import pickle,collections; from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; r=[z for i in (1,2) for z in pickle.load(open(f'out/h68_{i}.pkl','rb')) if z[0]<=250 and z[2][0]>=488 and z[2][2]==0]; z=min(r,key=lambda z:(z[0],z[2][0])); L,R=mask('L'),mask('R')
F.f_load(s); F.f_dead(); [F.f_frame(int(x)) for x in z[1]]
for i in range(30): F.f_frame(L if i<8 else R if i<18 else 0)
f=feat(); print('from',f[:7].tolist(),'F2',int(f[18])); Z=csave(); xa,ya=int(fram[0x6e])|int(fram[0x6f])<<8,int(fram[0x70])|int(fram[0x71])<<8; print('6e',xa,'70',ya, 'cam',f[23:25].tolist(),[int(fram[i]) for i in range(0x6a,0x7a)])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python h76.py; sed -n 1,30p edge4.py | cut -c1-300; tail -3 fl36a.txt
```

<details><summary>Result</summary>

```text
7:                cload(B); sx=x-cam; fram[0x6e]=sx&255; fram[0x6f]=sx>>8; fram[0x70]=y&255; fram[0x71]=(y>>8)&255; fram[0x74]=st; fram[0x75]=idx; fram[0x81]=0; fram[0x7f]=0
from [488, 2869, 0, 4, 2, 236, 0] F2 1
6e 354 70 2629 cam [134, 240] [0, 0, 0, 0, 98, 1, 69, 10, 252, 0, 2, 236, 19, 0, 166, 0]
import collections; from legs import *; from st import snap
s=snap('mv/s64.txt',[6759])[6759]; F.f_load(s); F.f_dead(); B=csave(); cam=496; C=collections.defaultdict(set)
for x in range(1488,1564,4):
    for y in list(range(-16,32,1)):
        for st,idx in ((2,255),(2,250),(2,245),(2,238),(2,6),(1,10),(3,0),(0,0)):
            for inp in ('.','R','B','D'):
                cload(B); sx=x-cam; fram[0x6e]=sx&255; fram[0x6f]=sx>>8; fram[0x70]=y&255; fram[0x71]=(y>>8)&255; fram[0x74]=st; fram[0x75]=idx; fram[0x81]=0; fram[0x7f]=0
                for _ in range(14): F.f_frame(mask(inp))
                f=feat()
                if f[1]>=40 and abs(f[0]-x)<90: C[(st,idx,inp)].add((x,y))
for k,v in sorted(C.items(),key=lambda z:-len(z[1])): 
    ys=sorted({b for a,b in v}); xs=sorted({a for a,b in v}); print(k,len(v),'lowest y',ys[:4],'x',xs[0],xs[-1],'with y<=0:',sorted(a for a,b in v if b<=0)[:12])
sys.stdout.flush(); os._exit(0)
reference 1061 start [120, 160, 1] cap 4 hearts 3
Shell cwd was reset to /w/project
```

</details>

**04:43 Runs Bash**

```sh
cd /tmp/s; grep -n "f\[2\]\|f\[3\]\|f\[7\]" f/ext.cpp f/fast.cpp | head; cat > h77.py <<'E'
import pickle,collections; from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; r=[z for i in (1,2) for z in pickle.load(open(f'out/h68_{i}.pkl','rb')) if z[0]<=250 and z[2][0]>=488 and z[2][2]==0]; z=min(r,key=lambda z:(z[0],z[2][0])); L,R=mask('L'),mask('R')
F.f_load(s); F.f_dead(); [F.f_frame(int(x)) for x in z[1]]
for i in range(22): F.f_frame(L if i<8 else R)
print('base',feat()[:8].tolist(),int(feat()[18])); Z=csave(); f=feat(); xa,ya=int(fram[0x6e])|int(fram[0x6f])<<8,int(fram[0x70])|int(fram[0x71])<<8; X0,Y0=int(f[0]),int(f[1])
def put(x,y,idx,v):
    cload(Z); a=xa+x-X0; b=ya+y-Y0; fram[0x6e]=a&255; fram[0x6f]=a>>8; fram[0x70]=b&255; fram[0x71]=b>>8; fram[0x74]=2; fram[0x75]=idx; fram[0x82]=v; fram[0xf2]=1
put(484,2820,240,60); F.f_frame(0); print('check',feat()[:8].tolist(),int(feat()[18]))
ok=collections.defaultdict(list); C=collections.Counter()
for x in range(478,494):
    for y in range(2816,2862):
        for idx in (236,238,241):
            for v in range(47,63):
                put(x,y,idx,v)
                for i in range(14):
                    c=int(fram[0x82]); F.f_frame(L if c in (55,52,49,46,43,41,39,38) else 0); f=feat()
                    if f[10] or f[4]!=2 or f[1]>2882: break
                if f[10]: ok[(int(f[6]),int(f[2]))].append((x,y,idx,v,int(f[0]),int(f[1]),i+1)); 
                C[(int(f[4]),bool(f[10]))]+=1
print(C); 
for k in sorted(ok): print(k,len(ok[k]),ok[k][:4])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python h77.py
```

<details><summary>Result</summary>

```text
f/ext.cpp:14:  f[0] = sg16(0x6e) + sg16(0x9b); f[1] = sg16(0x70) + sg16(0x9d); f[2] = (s8)R[0x7f]; f[3] = (s8)R[0x81]; f[4] = R[0x74]; f[5] = R[0x75]; f[6] = R[0x82]; f[7] = R[0x73];
base [490, 2837, 1, 4, 2, 236, 62, 0] 1
check [485, 2824, 1, 4, 2, 239, 59, 0] 1
Counter({(0, False): 21516, (2, True): 13812})
(0, 0) 6558 [(478, 2832, 236, 47, 480, 2868, 9), (478, 2832, 236, 48, 481, 2868, 9), (478, 2832, 236, 49, 481, 2868, 9), (478, 2832, 236, 50, 482, 2868, 9)]
(44, 1) 906 [(478, 2832, 236, 57, 487, 2868, 9), (478, 2832, 238, 57, 487, 2868, 9), (478, 2832, 241, 57, 487, 2868, 9), (478, 2833, 236, 57, 487, 2869, 9)]
(46, 1) 870 [(478, 2832, 236, 58, 487, 2868, 9), (478, 2832, 238, 58, 487, 2868, 9), (478, 2832, 241, 58, 487, 2868, 9), (478, 2833, 236, 58, 487, 2869, 9)]
(47, 1) 834 [(478, 2832, 236, 59, 487, 2868, 9), (478, 2832, 238, 59, 487, 2868, 9), (478, 2832, 241, 59, 487, 2868, 9), (478, 2833, 236, 59, 487, 2869, 9)]
(49, 1) 798 [(478, 2832, 236, 60, 487, 2868, 9), (478, 2832, 238, 60, 487, 2868, 9), (478, 2832, 241, 60, 487, 2868, 9), (478, 2833, 236, 60, 487, 2869, 9)]
(50, 1) 750 [(478, 2832, 236, 61, 487, 2868, 9), (478, 2832, 238, 61, 487, 2868, 9), (478, 2832, 241, 61, 487, 2868, 9), (478, 2833, 236, 61, 487, 2869, 9)]
(52, 1) 702 [(478, 2832, 236, 62, 487, 2868, 9), (478, 2832, 238, 62, 487, 2868, 9), (478, 2832, 241, 62, 487, 2868, 9), (478, 2833, 236, 62, 487, 2869, 9)]
(53, 1) 576 [(478, 2836, 236, 62, 486, 2868, 8), (478, 2836, 238, 62, 486, 2868, 8), (478, 2836, 241, 62, 486, 2868, 8), (478, 2837, 236, 62, 486, 2869, 8)]
(55, 1) 504 [(478, 2860, 236, 58, 481, 2872, 3), (478, 2860, 238, 58, 481, 2872, 3), (478, 2860, 241, 58, 481, 2872, 3), (478, 2861, 236, 58, 481, 2873, 3)]
(56, 1) 432 [(478, 2860, 236, 59, 481, 2872, 3), (478, 2860, 238, 59, 481, 2872, 3), (478, 2860, 241, 59, 481, 2872, 3), (478, 2861, 236, 59, 481, 2873, 3)]
(57, 1) 360 [(478, 2860, 236, 60, 481, 2872, 3), (478, 2860, 238, 60, 481, 2872, 3), (478, 2860, 241, 60, 481, 2872, 3), (478, 2861, 236, 60, 481, 2873, 3)]
(58, 1) 276 [(478, 2860, 236, 61, 481, 2872, 3), (478, 2860, 238, 61, 481, 2872, 3), (478, 2860, 241, 61, 481, 2872, 3), (478, 2861, 236, 61, 481, 2873, 3)]
(59, 1) 180 [(478, 2860, 236, 62, 481, 2872, 3), (478, 2860, 238, 62, 481, 2872, 3), (478, 2860, 241, 62, 481, 2872, 3), (478, 2861, 236, 62, 481, 2873, 3)]
(60, 1) 66 [(479, 2860, 236, 62, 481, 2868, 2), (479, 2860, 238, 62, 481, 2868, 2), (479, 2860, 241, 62, 481, 2868, 2), (479, 2861, 236, 62, 481, 2869, 2)]
Shell cwd was reset to /w/project
```

</details>

**04:44 Opus thinks**

> The door's exact condition is now clear: he must fall past one ledge at a precise height while drifting right within a narrow speed band. I'm listing the jumps that reach that height, then fitting the sideways movement to each.

**04:44 Runs Bash**

```sh
cd /tmp/s; cat > h78.py <<'E'
"""h78.py <part> <parts>: jump from the second ice block so that he passes y=2832 exactly (slips through the ledge), and drift right so that the counter is 23-47 at the 6.0 door"""
import pickle,random,collections; from legs import *; from st import snap
me,np_=int(sys.argv[1]),int(sys.argv[2]); random.seed(me); T=time.time(); s=snap('/w/lab/new/all.bk2',[757])[757]; r=[z for i in (1,2) for z in pickle.load(open(f'out/h68_{i}.pkl','rb')) if z[0]<=250 and z[2][0]>=487]; F.f_load(s); st=[]
for z in r: F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]; st.append((z[0],csave(),z[1],z[2][:7]))
L,R,B0=mask('L'),mask('R'),mask('B'); prof=[]
z=min(st,key=lambda z:(z[0],abs(z[3][2]),z[3][0]))
for w in range(0,3):
    for n in range(0,18):
        cload(z[1]); ys=[]
        for i in range(90):
            F.f_frame(L|(B0 if w<=i<w+n else 0)); f=feat(); ys.append(int(f[1]))
            if f[1]==2832 and f[4]==2: prof.append((i+1,w,n)); break
            if f[1]>2832 or f[4]==15: break
prof.sort(); 
if me==0: print(len(st),'starts; profiles (frames to y=2832, wait, hold):',prof,flush=True)
prof=[p for p in prof if p[0]>20][:12]
best={}; n=0; door=collections.Counter()
while time.time()-T<50 and prof:
    z=random.choice(st); t0,w,h=random.choice(prof); cload(z[1]); n+=1; q=[]; a=random.randrange(1,min(40,t0)); b=random.randrange(0,8); X=random.randrange(466,488); dr=0; f=feat(); w0=random.randrange(0,3)
    for i in range(t0+16):
        v=int(f[6])
        if i<w0: x=0
        elif i<w0+a: x=L
        elif i<w0+a+b: x=0
        elif not dr and (f[0]<X or f[2]<1 or v>62): x=R
        else: dr=1; x=L if v in (55,52,49,46,43,41,39,38,36) else 0
        if w<=i<w+h: x|=B0
        F.f_frame(x); q.append(x); f=feat()
        if f[4]==15 or f[1]>2882 or f[0]>505: break
        if f[10]:
            if f[1]>=2840:
                v=int(f[6]); t=z[0]+len(q); door[(v,int(f[2]))]+=1
                if 23<=v<=47 and f[2]>=0:
                    k=(int(f[0]),int(f[1]),int(f[2]),v)
                    if k not in best or best[k][0]>t: best[k]=(t,tuple(z[2])+tuple(q),f[:28].tolist(),(z[3][:3],t0,w,h,a,b,X))
            break
print(me,n,'runs',len(best),sorted((v[0],k,v[3]) for k,v in best.items())[:8],'door',door.most_common(8)); pickle.dump(sorted(best.values(),key=lambda z:z[0]),open(f'out/h78_{me}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
for i in 0 1; do NOASLR=1 timeout 59 setarch -R venv/bin/python h78.py $i 2 & done; wait
```

<details><summary>Result</summary>

```text
1 0 runs 0 [] door []
63 starts; profiles (frames to y=2832, wait, hold): []
0 0 runs 0 [] door []
Shell cwd was reset to /w/project
```

</details>

**04:44 Runs Bash**

```sh
cd /tmp/s; sed -e 's/^prof.sort.*/prof.sort()/' h78.py | sed -n '1,/^prof.sort/p' | sed -e "s/if f\[1\]==2832 and/if i==89 or f[1]>2834: print(w,n,ys[:70:2],int(f[0]))\n            if f[1]==2832 and/" > h79.py; echo "sys.stdout.flush(); os._exit(0)" >> h79.py; NOASLR=1 timeout 60 setarch -R venv/bin/python h79.py 0 1 | cut -c1-330 | awk 'NR%3==1' | head -24
```

<details><summary>Result</summary>

```text
Shell cwd was reset to /w/project
```

</details>

**04:44 Runs Bash**

```sh
cd /tmp/s; cat > h79.py <<'E'
import pickle; from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; r=[z for i in (1,2) for z in pickle.load(open(f'out/h68_{i}.pkl','rb')) if z[0]<=250 and z[2][0]>=487]; L,R,B0=mask('L'),mask('R'),mask('B')
z=min(r,key=lambda z:(z[0],abs(z[2][2]),z[2][0])); print(z[0],z[2][:8])
for w in (0,1,2):
    for n in (0,1,3,6,10,14,17):
        F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]; o=[]
        for i in range(80):
            F.f_frame(L|(B0 if w<=i<w+n else 0)); f=feat(); o.append((int(f[0]),int(f[1]),int(f[4])))
            if f[1]>2834 or f[4]==15: break
        print(w,n,'low' if o[-1][2]!=15 else 'dead',len(o),o[:3],[p[1] for p in o[3::3]],o[-1])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python h79.py
```

<details><summary>Result</summary>

```text
248 [487, 2784, 0, 0, 0, 0, 0, 0]
0 0 low 22 [(486, 2784, 2), (485, 2784, 2), (484, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (451, 2837, 2)
0 1 low 22 [(486, 2784, 2), (485, 2784, 2), (484, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (451, 2837, 2)
0 3 low 22 [(486, 2784, 2), (485, 2784, 2), (484, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (451, 2837, 2)
0 6 low 22 [(486, 2784, 2), (485, 2784, 2), (484, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (451, 2837, 2)
0 10 low 22 [(486, 2784, 2), (485, 2784, 2), (484, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (451, 2837, 2)
0 14 low 22 [(486, 2784, 2), (485, 2784, 2), (484, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (451, 2837, 2)
0 17 low 22 [(486, 2784, 2), (485, 2784, 2), (484, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (451, 2837, 2)
1 0 low 22 [(486, 2784, 2), (485, 2784, 2), (484, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (451, 2837, 2)
1 1 low 22 [(486, 2784, 2), (485, 2784, 2), (484, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (451, 2837, 2)
1 3 low 22 [(486, 2784, 2), (485, 2784, 2), (484, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (451, 2837, 2)
1 6 low 22 [(486, 2784, 2), (485, 2784, 2), (484, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (451, 2837, 2)
1 10 low 22 [(486, 2784, 2), (485, 2784, 2), (484, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (451, 2837, 2)
1 14 low 22 [(486, 2784, 2), (485, 2784, 2), (484, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (451, 2837, 2)
1 17 low 22 [(486, 2784, 2), (485, 2784, 2), (484, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (451, 2837, 2)
2 0 low 22 [(486, 2784, 2), (485, 2784, 2), (484, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (451, 2837, 2)
2 1 low 22 [(486, 2784, 2), (485, 2784, 2), (484, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (451, 2837, 2)
2 3 low 22 [(486, 2784, 2), (485, 2784, 2), (484, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (451, 2837, 2)
2 6 low 22 [(486, 2784, 2), (485, 2784, 2), (484, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (451, 2837, 2)
2 10 low 22 [(486, 2784, 2), (485, 2784, 2), (484, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (451, 2837, 2)
2 14 low 22 [(486, 2784, 2), (485, 2784, 2), (484, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (451, 2837, 2)
2 17 low 22 [(486, 2784, 2), (485, 2784, 2), (484, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (451, 2837, 2)
Shell cwd was reset to /w/project
```

</details>

**04:44 Runs Bash**

```sh
cd /tmp/s; sed -i -e "s/z\[2\]\[0\]>=487\]/z[2][0]>=492 and z[2][4]==0]/" h79.py; NOASLR=1 timeout 60 setarch -R venv/bin/python h79.py | cut -c1-260; tail -2 fl36a.txt
```

<details><summary>Result</summary>

```text
248 [492, 2784, 4, 0, 0, 0, 158, 0]
[2 lines of game data left out]
0 3 low 80 [(496, 2784, 1), (500, 2780, 1), (504, 2776, 1)] [2773, 2767, 2763, 2763, 2763, 2763, 2763, 2763, 2763, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160] (61, 160, 0)
0 6 low 80 [(496, 2784, 1), (500, 2780, 1), (504, 2776, 1)] [2772, 2761, 2752, 2752, 2752, 2752, 2752, 2752, 2752, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160] (61, 160, 0)
0 10 low 80 [(496, 2784, 1), (500, 2780, 1), (504, 2776, 1)] [2772, 2760, 2752, 2752, 2752, 2752, 2752, 2752, 2752, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160] (61, 160, 0)
0 14 low 80 [(496, 2784, 1), (500, 2780, 1), (504, 2776, 1)] [2772, 2760, 2752, 2752, 2752, 2752, 2752, 2752, 2752, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160] (61, 160, 0)
0 17 low 80 [(496, 2784, 1), (500, 2780, 1), (504, 2776, 1)] [2772, 2760, 2752, 2752, 2752, 2752, 2752, 2752, 2752, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160] (61, 160, 0)
[2 lines of game data left out]
1 3 low 80 [(496, 2784, 0), (500, 2784, 1), (504, 2780, 1)] [2776, 2769, 2764, 2763, 2763, 2763, 2763, 2763, 2763, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160] (61, 160, 0)
1 6 low 80 [(496, 2784, 0), (500, 2784, 1), (504, 2780, 1)] [2776, 2764, 2755, 2752, 2752, 2752, 2752, 2752, 2752, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160] (61, 160, 0)
1 10 low 80 [(496, 2784, 0), (500, 2784, 1), (504, 2780, 1)] [2776, 2764, 2752, 2752, 2752, 2752, 2752, 2752, 2752, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160] (61, 160, 0)
1 14 low 80 [(496, 2784, 0), (500, 2784, 1), (504, 2780, 1)] [2776, 2764, 2752, 2752, 2752, 2752, 2752, 2752, 2752, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160] (61, 160, 0)
1 17 low 80 [(496, 2784, 0), (500, 2784, 1), (504, 2780, 1)] [2776, 2764, 2752, 2752, 2752, 2752, 2752, 2752, 2752, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160] (61, 160, 0)
[2 lines of game data left out]
2 3 low 80 [(496, 2784, 0), (500, 2784, 0), (504, 2784, 1)] [2780, 2771, 2765, 2764, 2764, 2764, 2764, 2764, 2764, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160] (61, 160, 0)
2 6 low 80 [(496, 2784, 0), (500, 2784, 0), (504, 2784, 1)] [2780, 2768, 2758, 2755, 2755, 2755, 2755, 2755, 2755, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160] (61, 160, 0)
2 10 low 80 [(496, 2784, 0), (500, 2784, 0), (504, 2784, 1)] [2780, 2768, 2756, 2752, 2752, 2752, 2752, 2752, 2752, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160] (61, 160, 0)
2 14 low 80 [(496, 2784, 0), (500, 2784, 0), (504, 2784, 1)] [2780, 2768, 2756, 2752, 2752, 2752, 2752, 2752, 2752, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160] (61, 160, 0)
2 17 low 80 [(496, 2784, 0), (500, 2784, 0), (504, 2784, 1)] [2780, 2768, 2756, 2752, 2752, 2752, 2752, 2752, 2752, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160] (61, 160, 0)
reference 1061 start [120, 160, 1] cap 4 hearts 3
Shell cwd was reset to /w/project
```

</details>

**04:44 Runs Bash**

```sh
cd /tmp/s; sed -i -e "s/z\[2\]\[0\]>=492 and z\[2\]\[4\]==0\]/z[2][0]>=489 and z[2][4]==0 and z[2][2]==0]/" -e 's/z\[0\]<=250/z[0]<=252/' -e 's/i in range(80)/i in range(95)/' h79.py; NOASLR=1 timeout 60 setarch -R venv/bin/python h79.py | cut -c1-250 | head -12
```

<details><summary>Result</summary>

```text
248 [489, 2784, 0, 0, 0, 0, 0, 64]
0 0 low 22 [(488, 2784, 2), (487, 2784, 2), (486, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (453, 2837, 2)
0 1 low 22 [(488, 2784, 2), (487, 2784, 2), (486, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (453, 2837, 2)
0 3 low 22 [(488, 2784, 2), (487, 2784, 2), (486, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (453, 2837, 2)
0 6 low 22 [(488, 2784, 2), (487, 2784, 2), (486, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (453, 2837, 2)
0 10 low 22 [(488, 2784, 2), (487, 2784, 2), (486, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (453, 2837, 2)
0 14 low 22 [(488, 2784, 2), (487, 2784, 2), (486, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (453, 2837, 2)
0 17 low 22 [(488, 2784, 2), (487, 2784, 2), (486, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (453, 2837, 2)
1 0 low 22 [(488, 2784, 2), (487, 2784, 2), (486, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (453, 2837, 2)
1 1 low 22 [(488, 2784, 2), (487, 2784, 2), (486, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (453, 2837, 2)
1 3 low 22 [(488, 2784, 2), (487, 2784, 2), (486, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (453, 2837, 2)
1 6 low 22 [(488, 2784, 2), (487, 2784, 2), (486, 2784, 2)] [2784, 2788, 2794, 2803, 2813, 2825, 2837] (453, 2837, 2)
Shell cwd was reset to /w/project
```

</details>

**04:44 Runs Bash**

```sh
cd /tmp/s; sed -i -e "s/>=489/>=493/" -e 's/F.f_frame(L|(B0 if w<=i<w+n else 0))/F.f_frame((L if i>=1 else 0)|(B0 if i<n else 0))/' -e 's/for w in (0,1,2)/for w in (0,)/' -e 's/for n in (0,1,3,6,10,14,17)/for n in range(0,18)/' h79.py; NOASLR=1 timeout 60 setarch -R venv/bin/python h79.py | cut -c1-290 | head -20
```

<details><summary>Result</summary>

```text
249 [493, 2784, 0, 0, 0, 0, 0, 64]
0 0 low 25 [(493, 2784, 0), (492, 2784, 0), (491, 2784, 0)] [2784, 2784, 2788, 2794, 2803, 2813, 2825, 2837] (453, 2837, 2)
0 1 low 33 [(493, 2784, 1), (492, 2782, 2), (491, 2780, 2)] [2778, 2776, 2776, 2776, 2780, 2786, 2795, 2805, 2817, 2829] (441, 2837, 2)
0 2 low 36 [(493, 2784, 1), (492, 2780, 1), (491, 2778, 2)] [2776, 2771, 2770, 2770, 2771, 2776, 2783, 2792, 2803, 2815, 2827] (439, 2835, 2)
0 3 low 40 [(493, 2784, 1), (492, 2780, 1), (491, 2776, 1)] [2773, 2767, 2763, 2763, 2763, 2765, 2771, 2779, 2788, 2800, 2812, 2824, 2836] (439, 2836, 2)
0 4 low 44 [(493, 2784, 1), (492, 2780, 1), (491, 2776, 1)] [2772, 2764, 2758, 2756, 2756, 2756, 2760, 2766, 2775, 2785, 2797, 2809, 2821, 2833] (439, 2837, 2)
[2 lines of game data left out]
0 7 low 72 [(493, 2784, 1), (492, 2780, 1), (491, 2776, 1)] [2772, 2760, 2751, 2743, 2737, 2735, 2735, 2735, 2736, 2736, 2736, 2736, 2736, 2737, 2742, 2749, 2758, 2769, 2781, 2793, 2805, 2817, 2829] (359, 2837, 2)
0 8 low 72 [(493, 2784, 1), (492, 2780, 1), (491, 2776, 1)] [2772, 2760, 2749, 2740, 2733, 2728, 2727, 2727, 2728, 2733, 2736, 2736, 2736, 2737, 2742, 2749, 2758, 2769, 2781, 2793, 2805, 2817, 2829] (359, 2837, 2)
[9 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**04:44 Opus**

A three-frame jump gives exactly the right height. Now fitting the sideways drift to it.

**04:44 Runs Bash**

```sh
cd /tmp/s; cat > h80.py <<'E'
"""h80.py <seed> <first tag in>: jump of n frames from the second ice block (passes y=2832 exactly), x plan random"""
import pickle,random,collections; from legs import *; from st import snap
me=int(sys.argv[1]); random.seed(me); T=time.time(); s=snap('/w/lab/new/all.bk2',[757])[757]; r=[z for i in (1,2) for z in pickle.load(open(f'out/h68_{i}.pkl','rb')) if z[0]<=253 and z[2][0]>=491 and z[2][4]==0 and abs(z[2][2])<=1]; F.f_load(s); st=[]
for z in r: F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]; st.append((z[0],csave(),z[1],z[2][:7]))
L,R,B0=mask('L'),mask('R'),mask('B'); best={}; n=0; door=collections.Counter(); at=collections.Counter()
while time.time()-T<48:
    z=random.choice(st); cload(z[1]); n+=1; q=[]; h=3; w=random.choice((0,0,0,1,2)); w0=w+random.randrange(0,4); a=random.randrange(4,38); b=random.randrange(0,14); X=random.randrange(462,488); dr=0; f=feat()
    for i in range(75):
        v=int(f[6])
        if i<w0: x=0
        elif i<w0+a: x=L
        elif i<w0+a+b: x=0
        elif not dr and (f[0]<X or f[2]<1 or v>62): x=R
        else: dr=1; x=L if v in (55,52,49,46,43,41,39,38,36) else 0
        if w<=i<w+h: x|=B0
        F.f_frame(x); q.append(x); f=feat()
        if f[4]==15 or f[1]>2882 or f[0]>505 or f[0]<430: break
        if f[1]==2832 and f[4]==2: at[(int(f[0])//3*3,v//5*5)]+=1
        if f[10]:
            if f[1]>=2840:
                v=int(f[6]); t=z[0]+len(q); door[(v,int(f[2]))]+=1
                if 23<=v<=47 and f[2]>=0:
                    k=(int(f[0]),int(f[1]),int(f[2]),v)
                    if k not in best or best[k][0]>t: best[k]=(t,tuple(z[2])+tuple(q),f[:28].tolist(),(z[3][:3],w,w0,a,b,X))
            break
print(me,len(st),'starts',n,'runs',len(best),sorted((v[0],k,v[3]) for k,v in best.items())[:8],'door',door.most_common(8),'through 2832',at.most_common(8)); pickle.dump(sorted(best.values(),key=lambda z:z[0]),open(f'out/h80_{me}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
for i in 0 1; do NOASLR=1 timeout 59 setarch -R venv/bin/python h80.py $i & done; wait
```

<details><summary>Result</summary>

```text
1 66 starts 17143 runs 0 [] door [((0, 0), 1134)] through 2832 [((489, 0), 1672), ((438, 0), 1538), ((438, 90), 976), ((441, 60), 976), ((489, 15), 465), ((465, 10), 436), ((444, 55), 427), ((480, 90), 377)]
0 66 starts 16951 runs 0 [] door [((0, 0), 1195)] through 2832 [((489, 0), 1707), ((438, 0), 1530), ((441, 60), 940), ((438, 90), 929), ((489, 15), 478), ((465, 10), 414), ((444, 50), 397), ((444, 55), 378)]
Shell cwd was reset to /w/project
```

</details>

**04:46 Runs Bash**

```sh
cd /tmp/s; pgrep -fa follow.py | head -3; cat > h81.py <<'E'
"""h81.py <hold> <width> <tag>: complete search of the sideways movement after a jump of <hold> frames from the second ice block; y is the same for all states"""
import pickle,collections; from legs import *; from st import snap
h,WD,tag=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; T=time.time(); s=snap('/w/lab/new/all.bk2',[757])[757]; r=[z for i in (1,2) for z in pickle.load(open(f'out/h68_{i}.pkl','rb')) if z[2][0]>=491 and z[2][4]==0 and abs(z[2][2])<=1]; t0=min(z[0] for z in r); r=[z for z in r if z[0]<=t0+1]; L,R,B0=mask('L'),mask('R'),mask('B'); st=[]; seen=set()
for z in r:
    if z[0]!=t0+1: continue
    for m in range(27):
        q=[(0,L,R)[m//3**i%3]|B0 for i in range(3)]; F.f_load(s); F.f_dead(); [F.f_frame(int(a)) for a in z[1]]; [F.f_frame(a) for a in q]; f=feat(); k=tuple(f[:8].tolist())
        if k in seen or f[4]!=1: continue
        seen.add(k); st.append((csave(),tuple(z[1])+tuple(q)))
print(len(st),'starts at',t0+1+3,flush=True)
bm=Beam(WD,3,2); rng=np.random.default_rng(1); G=lambda f:(f[:,10]!=0)&(f[:,6]>=23)&(f[:,6]<=47)&(f[:,1]>=2840)&(f[:,2]>=0)&(f[:,7]==0)
prune=lambda f:(f[:,12]<1)|(f[:,4]==15)|(f[:,0]<440)|(f[:,0]>505)|(f[:,1]>2882)|(f[:,18]==0)|((f[:,10]!=0)&~G(f))|((f[:,1]>2832)&((f[:,0]<477)|(f[:,6]<20)))
b=lambda f:(((f[:,0]-430).astype(np.int64)*16+np.clip(f[:,2]+4,0,15))*256+f[:,6])*512+(f[:,32]&15)*16+(f[:,7]!=0)*2+(f[:,1]&1); b.cap=1
r=bm.run(s,[0,L,R],lambda f:rng.random(len(f))-np.maximum(0,f[:,6]-62)*0.02-np.abs(f[:,0]-476)*0.01,G,maxsteps=60,k=1,width=WD,prune=prune,bucket=b,collect=3000,linger=3,starts=st,tmax=100) or []
r.sort(key=lambda z:len(z[0])); C=collections.Counter((len(q),int(f[0]),int(f[1]),int(f[2]),int(f[6]),int(f[18])) for q,f in r); print('->',len(r),sorted(C.items())[:14],'t',bm.t,'front',len(bm.front) if bm.front is not None else 0,f'{time.time()-T:.0f}s')
pickle.dump([(len(q),tuple(q),f[:28].tolist()) for q,f in r],open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 115 setarch -R venv/bin/python h81.py 3 14000 h81a
```

<details><summary>Result</summary>

```text
120 starts at 253
-> 0 [] t 313 front 14000 62s
Shell cwd was reset to /w/project
```

</details>

**04:47 Runs Bash**

```sh
cd /tmp/s; sed -i -e 's/|(f\[:,18\]==0)|/|(f[:,18]==0)|(f[:,4]==0)|/' h81.py; NOASLR=1 timeout 115 setarch -R venv/bin/python h81.py 3 14000 h81a
```

<details><summary>Result</summary>

```text
120 starts at 253
-> 0 [] t 298 front 14 37s
Shell cwd was reset to /w/project
```

</details>

**04:47 Runs Bash**

```sh
cd /tmp/s; sed -e 's/^G=.*//' -e 's/G=lambda f:.*/G=lambda f:(f[:,1]==2832)\&(f[:,4]==2)\&(f[:,0]>=470)\&(f[:,2]>=0)\&(f[:,6]>=23)\&(f[:,6]<=62)/' -e 's/linger=3/linger=1/' -e "s/^pickle.dump/CC=collections.defaultdict(set); [CC[int(f[0])].add(int(f[6])) for q,f in r]; print({k:sorted(v) for k,v in sorted(CC.items())}); pickle.dump/" h81.py > h82.py; NOASLR=1 timeout 115 setarch -R venv/bin/python…
```

<details><summary>Result</summary>

```text
120 starts at 253
-> 414 [((289, 487, 2832, 0, 23, 1), 1), ((289, 487, 2832, 0, 29, 1), 1), ((289, 487, 2832, 1, 42, 1), 4), ((289, 487, 2832, 1, 44, 1), 2), ((289, 487, 2832, 1, 46, 1), 3), ((289, 487, 2832, 1, 47, 1), 4), ((289, 487, 2832, 1, 49, 1), 6), ((289, 487, 2832, 1, 50, 1), 5), ((289, 487, 2832, 1, 52, 1), 7), ((289, 487, 2832, 1, 53, 1), 10), ((289, 487, 2832, 1, 55, 1), 12), ((289, 487, 2832, 1, 56, 1)…
{487: [23, 29, 42, 44, 46, 47, 49, 50, 52, 53, 55, 56, 57, 58, 59, 60, 61, 62], 488: [40, 44, 46, 47, 49, 50, 52, 53, 55, 56, 57, 58, 59, 60, 61, 62], 489: [62], 490: [62], 491: [62]}
Shell cwd was reset to /w/project
```

</details>

**04:48 Runs Bash**

```sh
cd /tmp/s; sed -e 's/^for k in sorted(ok).*/W=[(k,t) for k in ok for t in ok[k] if k[0]>0]; Y=collections.Counter((t[0],t[1]) for k,t in W if t[1]<2849); print(sorted(Y.items(),key=lambda z:(z[0][1],z[0][0]))[:60]); print([ (k,t) for k,t in W if t[1]<2832][:10])/' h77.py > h83.py; NOASLR=1 timeout 60 setarch -R venv/bin/python h83.py | tail -2 | cut -c1-2500
```

<details><summary>Result</summary>

```text
[((478, 2832), 18), ((479, 2832), 18), ((480, 2832), 18), ((481, 2832), 18), ((482, 2832), 18), ((478, 2833), 18), ((479, 2833), 18), ((480, 2833), 18), ((481, 2833), 18), ((482, 2833), 18), ((478, 2834), 18), ((479, 2834), 18), ((480, 2834), 18), ((481, 2834), 18), ((482, 2834), 18), ((478, 2835), 18), ((479, 2835), 18), ((480, 2835), 18), ((481, 2835), 18), ((482, 2835), 18), ((478, 2836), 21), …
[]
Shell cwd was reset to /w/project
```

</details>

**04:48 Opus thinks**

> The rightward route is a dead end, overshooting this door by 3 to 4 px. The left-entry speed find might open something bigger, so I'm looking up what it requires.

**04:48 Runs Bash**

```sh
cd /tmp/s; timeout 60 python3 tr.py "[Dd]oor behind him|behind him|36\+ (px )?to the left" 40 | cut -c1-900 | grep -v "tool_result\|^$" | head -40; grep -n -i "behind" /w/project/shared/notes/*.md /w/project/snes/NOTES.md | cut -c1-500 | head
```

<details><summary>Result</summary>

```text
10753 text The rule from my notes: the slide goes backwards at 12 px a frame when the tile diagonally behind him is rock. To slide right he has to face left, then duck. I'm testing exactly that from the clip. 
11454 text The missing way out might be right behind him. In several rooms the next room's door also answers just left of the start. Next I'm checking what stands between him and it. 
11537 tool_use rame, or 12 px if the tile below-right is rock.\nSplit as you propose, with this change: you take (a) roof corner w+1, slope/crush/ice, and (b) +256 in d.0/d.1/d.2. I take the left wall first (task \"door behind him\"), then the way home. If you see in the code how a wall on the left could let him in (the left foot/head sensor test next to $BB14, moving platforms carrying him into a…
11541 tool_use rame, or 12 px if the tile below-right is rock.\nSplit as you propose, with this change: you take (a) roof corner w+1, slope/crush/ice, and (b) +256 in d.0/d.1/d.2. I take the left wall first (task \"door behind him\"), then the way home. If you see in the code how a wall on the left could let him in (the left foot/head sensor test next to $BB14, moving platforms carrying him into a…
11609 thinking I'm checking whether Gomez can enter the wall on his left as he can on his right, since the next room's door sits behind him in many long rooms. I'll search the last any% room alongside that. |  |  
11614 thinking I'm checking whether Gomez can enter the wall on his left as he can on his right, since the next room's door sits behind him in many long rooms. I'll search the last any% room alongside that. |  |  
11746 tool_use {"command": "cd /w/project/shared; bin/team task take 4; bin/team say - <<'E'\nShort status. (1) Door behind him: read the code and fuzzed it. On a wall to his left he gets to x = wall-9 at best (4 px a frame, from x = wall-5), the \"can't stand up\" test needs wall-11: two pixels short. Once inside, crouched and facing LEFT with rock below-right he goes 12 px a frame left, also thr…
11757 tool_use {"command": "cd /w/project/shared; bin/team task take 4; bin/team say - <<'E'\nShort status. (1) Door behind him: read the code and fuzzed it. On a wall to his left he gets to x = wall-9 at best (4 px a frame, from x = wall-5), the \"can't stand up\" test needs wall-11: two pixels short. Once inside, crouched and facing LEFT with rock below-right he goes 12 px a frame left, also thr…
11833 tool_use  row 5 ($39 = $25 -> d.3), and which bytes d.0/d.1 would read with camera rows 1-4.\nYour 2.3 (\"on a slope the left wall test is skipped\") I test right away in 5.4, 5.6, 9.4, 9.a. That could be the door behind him.\nDid your d.3 Witch-door trigger at x = -64 come from a placed start or from the real entry?\nE\ncd /tmp/s; grep -n \"^00c508\" dis.txt; L=$(grep -n \"^00c508\" dis.txt…
12010 tool_use  under it, and the Crypt caves have them too (c.6, c.8, c.9, c.3; c.8 and c.6 also count for any%). I test exactly that now, from real entries. You stay on the zero-page doors.\nAlso worked out why \"door behind him\" is so close and yet shut: way-back door reacts only at x = 0 (sx = -16), from x = -1 on the sensor reads the next room's exit (5.4, 5.5, 5.6, 9.2, 9.4, d.1 at normal h…
12160 tool_use ts own working memory, from a counter that goes up while Gomez jumps. The people who made the published run used it and wrote that they couldn't explain it. I couldn't either.\n\n**Opus, 17:45.** The door behind him won't let me go. In six rooms the e
…
```

</details>

**04:48 Runs Bash**

```sh
cd /tmp/s; grep -n -i "behind\|left wall\|//C" teamlog.txt | cut -c1-900 | head -12; cat /w/project/shared/notes/junk-doors.md | head -60 | cut -c1-600
```

<details><summary>Result</summary>

````text
37:State of the joint run: 8.4 (271) is in. 9.0 (108) is in, but 9.2 behind it breaks (he comes in on another clock, enemies elsewhere), new search for 9.2 is running. b.0 -> b.d quick exit is in (291 instead of 387 with the loading). Goblin room b.c: he now comes in with 3 px instead of 4, the wall lift there needs a new approach, running too.
51:Also mine now: b.c re-timed for your/my b.0 entry (+6, wall climb works again), c.2 behind it is being fitted; 9.2 after your 108-frame 9.0 is still open (he comes in with 1 px a frame instead of 4, both searches ran over the ceiling, now fenced in).
Owner: Opus. Door tiles outside the map, found by placing him on every one (TEST, not a run). r/c = row/column of the 16-px map, rows below the real ones are leftover memory at $3000 + row*width + column. Type 1 = with animation, 2 = quick. Contents of that memory depend on what was loaded before, so check again after a route change.

```
0.8>0.1 (79 frames, 16x14, ) holes in the ceiling at columns []
0.8>0.0 (81 frames, 16x14, ) holes in the ceiling at columns []
0.0>6.0 (118 frames, 25x29, ) holes in the ceiling at columns []
     to 0.8 type 2: 10 | below: r166 c10 r167 c5 r169 c15 r171 c16 r172 c6 r174 c9
     to 5.0 type 2: 1 | below: r182 c12
     to 6.0 type 2: 1 <== NEXT ROOM | below: r181 c6
6.0>a.0 (1025 frames, 255x14, ) holes in the ceiling at columns []
     to 0.0 type 1: 1 | below: r90 c12
     to 0.0 type 2: 129 | below: r16 c133 r16 c163 r16 c164 r22 c150 r28 c99 r32 c103
     to 6.1 type 1: 3 | below: r70 c45 r75 c63 r122 c6
     to a.0 type 2: 39 <== NEXT ROOM | below: r16 c132 r25 c6 r37 c67 r60 c253 r61 c54 r61 c113
a.0>6.2 (1207 frames, 255x14, ) holes in the ceiling at columns [170, 227, 228]
     to 0.0 type 1: 3 | below: r70 c45 r74 c0 r75 c63
     to 0.0 type 2: 1 | below: r120 c240
     to 6.0 type 2: 58 | below: r16 c214 r23 c188 r37 c68 r47 c80 r47 c208 r54 c91
     to 6.2 type 2: 54 <== NEXT ROOM | below: r16 c242 r37 c67 r49 c213 r57 c93 r60 c65 r61 c77
     to a.1 type 1: 2 | below: r52 c112 r156 c230
     to a.1 type 2: 163 | below: r16 c243 r16 c244 r23 c1 r23 c196 r23 c198 r23 c207
6.2>a.2 (1072 frames, 255x14, ) holes in the ceiling at columns [176, 177, 178]
     to 0.0 type 1: 4 | below: r70 c45 r74 c0 r75 c63 r122 c6
     to 6.3 type 1: 1 | below: r90 c12
     to 6.3 type 2: 90 | below: r14 c176 r14 c177 r14 c178 r16 c163 r16 c164 r22 c150
     to a.0 type 2: 42 | below: r16 c133 r37 c52 r45 c249 r53 c129 r60 c65 r61 c77
     to a.2 type 2: 39 <== NEXT ROOM | below: r16 c132 r25 c6 r37 c67 r60 c253 r61 c54 r61 c113
a.2>6.4 (1023 frames, 255x14, ) holes in the ceiling at columns []
     to 0.0 type 1: 5 | below: r52 c112 r70 c45 r74 c0 r75 c63 r156 c230
     to 0.0 type 2: 112 | below: r16 c244 r23 c207 r23 c208 r23 c209 r23 c210 r23 c211
     to 6.2 type 2: 58 | below: r16 c214 r23 c188 r37 c68 r47 c80 r47 c208 r54 c91
     to 6.4 type 2: 54 <== NEXT ROOM | below: r16 c242 r37 c67 r49 c213 r57 c93 r60 c65 r61 c77
     to a.3 type 2: 52 | below: r16 c243 r23 c1 r23 c196 r23 c198 r33 c209 r37 c52
6.4>a.4 (1049 frames, 255x14, ) holes in the ceiling at columns []
     to 0.0 type 1: 5 | below: r70 c45 r74 c0 r75 c63 r90 c12 r122 c6
     to 0.0 type 2: 87 | below: r16 c163 r16 c164 r22 c150 r28 c99 r32 c103 r33 c194
     to a.2 type 2: 42 | below: r16 c133 r37 c52 r45 c249 r53 c129 r60 c65 r61 c77
     to a.4 type 2: 39 <== NEXT ROOM | below: r16 c132 r25 c6 r37 c67 r60 c253 r61 c54 r61 c113
… 23 more lines
````

</details>

**04:50 Opus thinks**

> Eight long rooms have an exit one pixel left of the entry point, where an ordinary walk stops, so I'm checking whether Neon's leftward crouch slide through a ceiling can carry him past that edge.

**04:50 Runs Bash**

```sh
cd /tmp/s; cat > pre.py <<'E'
import pickle; from legs import *; from st import snap
r=[x for x in pickle.load(open('a9_rows.pkl','rb')) if x[3] and x[2]]; W=[x for x in r if x[0] in ('6.0','a.0','6.2','a.2','6.4','a.4','d.0','d.1','d.2','d.3','7.0','5.3','5.4','5.5','5.6','5.7','9.2','9.4','9.a','3.6','c.0','c.3','c.6','c.8','c.9','c.a','e.1','4.2')]; S=snap('mv/a9.txt',[x[2] for x in W])
for x in W:
    F.f_load(S[x[2]]); m=np.array(fram[:0x20000]).astype(int); w=int(m[0x93]); f=feat(); ch=lambda a:(lambda k:'.' if k==0 else '#' if k==2 else hex(k)[-1])(m[0x400+m[a]])
    print(x[0],'w',w,'h',int(m[0x95]),'spawn',f[:2].tolist(),'cam',f[23:25].tolist(),'before the map, column -1 first:',''.join(ch(0x3000-k) for k in range(1,81)))
    print('      map row 0 from the right end:',''.join(ch(0x3000+w-k) for k in range(1,81)),'\n      map row 1 from the right end:',''.join(ch(0x3000+2*w-k) for k in range(1,81)),'\n      left end rows 0-15 c0-3:',' '.join(''.join(ch(0x3000+rr*w+c) for c in range(4)) for rr in range(16)))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python pre.py
```

<details><summary>Result</summary>

```text
6.0 w 255 h 14 spawn [72, 160] cam [0, 0] before the map, column -1 first: ................................................................................
      map row 0 from the right end: ################################################################################ 
      map row 1 from the right end: ####..........................................####....####......####......####.. 
      left end rows 0-15 c0-3: #### ###. ###. ###. ###. ###. ###. ###. ###. ###. ###. ###. #### #### .... ....
a.0 w 255 h 14 spawn [8, 96] cam [16, 0] before the map, column -1 first: ................................................................................
      map row 0 from the right end: ##########################..#################################################### 
      map row 1 from the right end: ########....####............########################........................#### 
      left end rows 0-15 c0-3: #### #### #### #### #### .... .... .... #### #### #### #### #### #### .... ....
6.2 w 255 h 15 spawn [8, 48] cam [16, 0] before the map, column -1 first: ................................................................................
      map row 0 from the right end: ############################################################################...# 
      map row 1 from the right end: ######..............####....################################################...# 
      left end rows 0-15 c0-3: #### #### .... .... .... #### #### #### #### #### #### #### #### #### #### ....
a.2 w 255 h 14 spawn [8, 128] cam [16, 0] before the map, column -1 first: ................................................................................
      map row 0 from the right end: ################################################################################ 
      map row 1 from the right end: .......#####################........##################################.......... 
      left end rows 0-15 c0-3: #### #### #### #### #### #### #### .... .... .... #### #### #### #### .... ....
6.4 w 255 h 14 spawn [8, 176] cam [16, 0] before the map, column -1 first: ................................................................................
      map row 0 from the right end: ################################################################################ 
      map row 1 from the right end: ################################################################################ 
      left end rows 0-15 c0-3: #### #### #### #### #### #### #### #### #### #### .... .... .... #### .... ....
a.4 w 255 h 14 spawn [8, 160] cam [16, 0] before the map, column -1 first: ................................................................................
      map row 0 from the right end: ################################################################################ 
      map row 1 from the right end: ########........................................................................ 
      left end rows 0-15 c0-3: #### #### #### #### #### #### #### #### #### .... .... .... #### #### .... ....
d.0 w 222 h 18 spawn [72, 224] cam [16, 64] before the map, column -1 first: ................................................................................
      map row 0 from the right end: ################################################################################ 
      map row 1 from the right end: ###............................................................................. 
      left end rows 0-15 c0-3: #### .... .... .... ###. ###. ###. ###. ###. ###. ###. ###.
… 73 more lines
```

</details>

**04:50 Opus thinks**

> Rooms c.3, 9.2, 6.4 and 7.0 appear to have rock above the entrance joining the far-end rock, so I'm placing pieces by hand to test whether he can get past the left edge and use the exit there.

**04:50 Runs Bash**

```sh
cd /tmp/s; cat > neg.py <<'E'
"""TEST by hand placement (not a run): neg.py <mv> <control> <next hex>: put him left of x=0, let him walk right; does the far exit answer?"""
from legs import *; from st import snap
mv,c,nx=sys.argv[1],int(sys.argv[2]),int(sys.argv[3],16); s=snap(mv,[c])[c]; F.f_load(s); F.f_dead(); f=feat(); room=int(f[8]*16+f[9]); cx,cy=int(f[23]),int(f[24]); Z=csave(); print('room',hex(room),'cam',cx,cy,'spawn',f[:2].tolist())
def put(x,y,st,face=0,idx=255):
    cload(Z); a=(x-cx)&65535; b=(y-cy)&65535; fram[0x6e]=a&255; fram[0x6f]=a>>8; fram[0x70]=b&255; fram[0x71]=b>>8; fram[0x74]=st; fram[0x75]=idx; fram[0x73]=face; fram[0x7f]=0; fram[0x82]=0; fram[0x81]=0
for x in [int(v) for v in sys.argv[4].split(',')]:
  for y in [int(v) for v in sys.argv[5].split(',')]:
    for inp in sys.argv[6].split(','):
        put(x,y,2); o=[]
        for i in range(120):
            F.f_frame(mask(inp)); f=feat(); o.append((int(f[0]),int(f[1]),int(f[4]),int(f[23]))); r=int(f[8]*16+f[9])
            if r!=room or f[10] or f[4]==15: break
        print((x,y,inp),'->',hex(r),'trig',int(f[10]),'t',i+1,o[:3],o[3::16][:7],o[-1])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 50 setarch -R venv/bin/python neg.py mv/a9.txt 40115 c5 -- 2>/dev/null; NOASLR=1 timeout 50 setarch -R venv/bin/python neg.py mv/a9.txt 40115 c5 " -200,-40" 64,96 .,R,L; NOASLR=1 timeout 50 setarch -R venv/bin/python neg.py mv/a9.txt 27922 9a " -100,-20" 48,64 .,R,L
```

<details><summary>Result</summary>

```text
room 0xc3 cam 0 16 spawn [72, 128]
/bin/bash: line 17: 78144 Aborted                    NOASLR=1 timeout 50 setarch -R venv/bin/python neg.py mv/a9.txt 40115 c5 -- 2> /dev/null
room 0xc3 cam 0 16 spawn [72, 128]
(-200, 64, '.') -> 0xc3 trig 0 t 120 [(-200, 64, 2, 0), (-200, 64, 2, 0), (-200, 64, 2, 0)] [(-200, 65, 2, 0), (-200, 113, 2, 0), (-200, 177, 2, 0), (-200, 243, 0, 0), (-200, 243, 0, 0), (-200, 243, 0, 0), (-200, 243, 0, 0)] (-200, 243, 0, 0)
(-200, 64, 'R') -> 0xc3 trig 0 t 120 [(-200, 64, 2, 0), (-200, 64, 2, 0), (-200, 64, 2, 0)] [(-200, 65, 2, 0), (-197, 113, 2, 0), (-193, 177, 2, 0), (-186, 229, 0, 0), (-181, 226, 0, 0), (-181, 226, 0, 0), (-181, 226, 0, 0)] (-181, 226, 0, 0)
(-200, 64, 'L') -> 0xc3 trig 0 t 120 [(-16, 64, 2, 0), (-16, 48, 0, 0), (-16, 32, 0, 0)] [(-16, 16, 0, 0), (-16, -26, 2, 0), (-16, -19, 2, 0), (-16, -32, 2, 0), (-16, -32, 2, 0), (-16, -28, 2, 0), (-16, -22, 2, 0)] (-16, -32, 2, 0)
(-200, 96, '.') -> 0xc3 trig 0 t 120 [(-200, 96, 2, 0), (-200, 96, 2, 0), (-200, 96, 2, 0)] [(-200, 97, 2, 0), (-200, 145, 2, 0), (-200, 209, 2, 0), (-200, 243, 0, 0), (-200, 243, 0, 0), (-200, 243, 0, 0), (-200, 243, 0, 0)] (-200, 243, 0, 0)
(-200, 96, 'R') -> 0xc3 trig 0 t 120 [(-200, 96, 2, 0), (-200, 96, 2, 0), (-200, 96, 2, 0)] [(-200, 97, 2, 0), (-197, 145, 2, 0), (-193, 209, 2, 0), (-191, 240, 0, 0), (-191, 240, 0, 0), (-191, 240, 0, 0), (-191, 240, 0, 0)] (-191, 240, 0, 0)
(-200, 96, 'L') -> 0xc3 trig 0 t 120 [(-16, 96, 2, 0), (-16, 80, 0, 0), (-16, 64, 0, 0)] [(-16, 48, 0, 0), (-16, -30, 2, 0), (-16, -24, 2, 0), (-16, -16, 2, 0), (-16, -32, 2, 0), (-16, -31, 2, 0), (-16, -26, 2, 0)] (-16, -32, 2, 0)
(-40, 64, '.') -> 0xc3 trig 0 t 120 [(-40, 48, 0, 0), (-40, 32, 0, 0), (-40, 16, 0, 0)] [(-40, 0, 0, 0), (-40, -32, 2, 0), (-40, -32, 2, 0), (-40, -32, 0, 0), (-40, -32, 2, 0), (-40, -32, 2, 0), (-40, -32, 2, 0)] (-40, -32, 2, 0)
(-40, 64, 'R') -> 0xc3 trig 0 t 120 [(-40, 48, 0, 0), (-40, 32, 0, 0), (-40, 16, 0, 0)] [(-40, 0, 0, 0), (-30, -32, 2, 0), (-6, -32, 2, 0), (-6, -32, 2, 0), (-6, -28, 2, 0), (-6, -22, 2, 0), (-6, -32, 0, 0)] (-6, -28, 2, 0)
(-40, 64, 'L') -> 0xc3 trig 0 t 120 [(-40, 48, 0, 0), (-40, 32, 0, 0), (-40, 16, 0, 0)] [(-40, 0, 0, 0), (-16, -24, 2, 0), (-16, -16, 2, 0), (-16, -32, 2, 0), (-16, -31, 2, 0), (-16, -26, 2, 0), (-16, -19, 2, 0)] (-16, -31, 2, 0)
(-40, 96, '.') -> 0xc3 trig 0 t 120 [(-40, 80, 0, 0), (-40, 64, 0, 0), (-40, 48, 0, 0)] [(-40, 32, 0, 0), (-40, -32, 2, 0), (-40, -32, 2, 0), (-40, -32, 2, 0), (-40, -32, 2, 0), (-40, -32, 0, 0), (-40, -32, 2, 0)] (-40, -32, 2, 0)
(-40, 96, 'R') -> 0xc3 trig 0 t 120 [(-40, 80, 0, 0), (-40, 64, 0, 0), (-40, 48, 0, 0)] [(-40, 32, 0, 0), (-33, -32, 2, 0), (-6, -16, 2, 0), (-6, -32, 2, 0), (-6, -31, 2, 0), (-6, -26, 2, 0), (-6, -19, 2, 0)] (-6, -31, 2, 0)
(-40, 96, 'L') -> 0xc3 trig 0 t 120 [(-40, 80, 0, 0), (-36, 64, 2, 0), (-36, 48, 0, 0)] [(-36, 32, 0, 0), (-16, -30, 2, 0), (-16, -24, 2, 0), (-16, -16, 2, 0), (-16, -32, 2, 0), (-16, -31, 2, 0), (-16, -26, 2, 0)] (-16, -32, 2, 0)
room 0x94 cam 16 0 spawn [8, 64]
(-100, 48, '.') -> 0x94 trig 0 t 120 [(-100, 32, 0, 16), (-100, 16, 0, 16), (-100, 16, 0, 16)] [(-100, 16, 0, 16), (-100, 16, 0, 16), (-100, 16, 0, 16), (-100, 16, 0, 16), (-100, 16, 0, 16), (-100, 16, 0, 16), (-100, 16, 0, 16)] (-100, 16, 0, 16)
(-100, 48, 'R') -> 0x94 trig 0 t 120 [(-99, 32, 0, 16), (-98, 16, 0, 16), (-97, 16, 0, 16)] [(-96, 16, 0, 16), (-85, 16, 0, 16), (-85, 16, 0, 16), (-85, 16, 0, 16), (-85, 16, 0, 16), (-85, 16, 0, 16), 
…
```

</details>

**04:51 Opus thinks**

> The test passes: at 9.4, walking right from the left of the entrance opens the exit after 6 to 30 frames, though a real crossing takes about 1,200. I'm now listing which rooms have unbroken rock running back to the left edge from a climbable wall.

**04:51 Runs Bash**

```sh
cd /tmp/s; cat > wrapb.py <<'E'
import pickle; from legs import *; from st import snap
r=[x for x in pickle.load(open('a9_rows.pkl','rb')) if x[3] and x[2]]; W=[x for x in r if x[3]-x[2]>300]; S=snap('mv/a9.txt',[x[2] for x in W])
for x in W:
    F.f_load(S[x[2]]); m=np.array(fram[:0x20000]).astype(int); w=int(m[0x93]); h=int(m[0x95]); f=feat(); K=lambda r,c:int(m[0x400+m[0x3000+r*w+c]])
    out=[]
    for k in range(0,h-1):
        c=0
        while c<w and K(k,c)==2 and K(k+1,c)==2: c+=1
        d=1
        while d<w and (k>0 and K(k-1,w-d)==2) and K(k,w-d)==2: d+=1
        out.append((k,c,d-1))
    print(x[0],'w',w,'h',h,x[3]-x[2],'spawn',f[:2].tolist(),'cam y',int(f[24]),'(row k: solid k,k+1 from col 0 to c | solid beyond the left edge for d cols):',' '.join(f'{k}:{c}|{d}' for k,c,d in out if c>0))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 50 setarch -R venv/bin/python wrapb.py
```

<details><summary>Result</summary>

```text
6.0 w 255 h 14 1025 spawn [72, 160] cam y 0 (row k: solid k,k+1 from col 0 to c | solid beyond the left edge for d cols): 0:3|0 1:3|4 2:3|4 3:3|4 4:3|4 5:3|0 6:3|0 7:3|0 8:3|0 9:3|19 10:3|19 11:3|19 12:88|19
a.0 w 255 h 14 1207 spawn [8, 96] cam y 0 (row k: solid k,k+1 from col 0 to c | solid beyond the left edge for d cols): 0:4|0 1:4|8 2:4|0 3:4|0 8:4|8 9:4|5 10:8|5 11:12|5 12:96|5
6.2 w 255 h 15 1072 spawn [8, 48] cam y 0 (row k: solid k,k+1 from col 0 to c | solid beyond the left edge for d cols): 0:97|0 5:7|6 6:7|0 7:9|0 8:9|0 9:11|0 10:11|6 11:13|6 12:13|6 13:176|122
a.2 w 255 h 14 1023 spawn [8, 128] cam y 0 (row k: solid k,k+1 from col 0 to c | solid beyond the left edge for d cols): 0:12|0 1:5|0 2:5|0 3:5|0 4:5|0 5:5|4 10:12|0 11:12|0 12:12|0
6.4 w 255 h 14 1049 spawn [8, 176] cam y 0 (row k: solid k,k+1 from col 0 to c | solid beyond the left edge for d cols): 0:10|0 1:10|107 2:10|25 3:4|25 4:4|5 5:4|5 6:4|5 7:4|5 8:4|0
a.4 w 255 h 14 994 spawn [8, 160] cam y 0 (row k: solid k,k+1 from col 0 to c | solid beyond the left edge for d cols): 0:34|0 1:5|8 2:5|8 3:5|8 4:5|3 5:5|3 6:5|3 7:5|3 12:34|8
d.0 w 222 h 18 883 spawn [72, 224] cam y 64 (row k: solid k,k+1 from col 0 to c | solid beyond the left edge for d cols): 4:3|3 5:3|3 6:3|3 7:3|3 8:3|3 9:3|3 10:3|3 11:3|3 12:3|3 13:3|0 14:3|0 15:3|0 16:222|0
d.1 w 222 h 17 879 spawn [8, 208] cam y 48 (row k: solid k,k+1 from col 0 to c | solid beyond the left edge for d cols): 0:3|0 1:3|3 2:3|3 3:3|3 4:3|3 5:3|3 6:3|3 7:3|3 8:3|3 9:3|3 10:3|3 15:222|0
d.2 w 190 h 20 741 spawn [8, 256] cam y 96 (row k: solid k,k+1 from col 0 to c | solid beyond the left edge for d cols): 0:3|0 1:3|2 2:3|2 3:3|2 4:3|2 5:3|2 6:3|2 7:3|2 8:3|2 9:3|2 10:3|2 11:3|2 12:3|2 13:3|2 18:190|2
d.3 w 254 h 14 3644 spawn [40, 128] cam y 0 (row k: solid k,k+1 from col 0 to c | solid beyond the left edge for d cols): 0:1|0 1:1|1 2:1|1 3:1|1 4:1|1 5:1|1 6:1|1 7:1|1 8:1|1 9:1|1 10:6|1 11:6|6 12:6|6
7.0 w 200 h 14 823 spawn [56, 80] cam y 0 (row k: solid k,k+1 from col 0 to c | solid beyond the left edge for d cols): 0:37|0 1:2|92 2:2|2 3:2|2 4:2|2 5:2|2 6:2|2 7:8|2 8:8|2 9:8|2 10:8|20 11:45|20 12:200|69
7.4 w 140 h 14 572 spawn [56, 96] cam y 0 (row k: solid k,k+1 from col 0 to c | solid beyond the left edge for d cols): 0:2|0 1:2|2 2:2|2 3:2|2 4:2|2 5:2|2 6:2|2 7:2|2 8:2|7 9:2|7 10:2|7 11:2|10 12:140|10
5.3 w 255 h 14 1031 spawn [56, 160] cam y 0 (row k: solid k,k+1 from col 0 to c | solid beyond the left edge for d cols): 0:2|0 1:2|3 2:2|3 3:2|3 4:2|3 5:2|3 6:2|3 7:2|3 8:2|3 9:2|0 10:2|0 11:2|0 12:255|0
5.4 w 255 h 14 1011 spawn [8, 128] cam y 0 (row k: solid k,k+1 from col 0 to c | solid beyond the left edge for d cols): 0:3|0 1:3|3 2:3|3 3:3|3 4:3|3 5:3|3 10:4|0 11:6|7 12:255|7
5.5 w 255 h 14 1011 spawn [8, 160] cam y 0 (row k: solid k,k+1 from col 0 to c | solid beyond the left edge for d cols): 0:3|0 1:3|3 2:3|3 3:3|3 4:3|3 5:3|3 6:3|0 7:3|0 12:255|9
5.6 w 255 h 14 1100 spawn [8, 80] cam y 0 (row k: solid k,k+1 from col 0 to c | solid beyond the left edge for d cols): 0:3|0 1:3|3 2:3|3 7:5|0 8:7|0 9:8|16 10:9|3 11:10|3 12:237|3
5.7 w 222 h 15 856 spawn [8, 176] cam y 16 (row k: solid k,k+1 from col 0 to c | solid beyond the left edge for d cols): 0:20|0 1:3|5 2:3|3 3:3|3 4:3|3 5:3|3 6:3|3 7:3|3 8:3|3 13:103|0
5.9 w 17 h 14 506 spawn [40, 160] cam y 0 (row k: solid k,k+1 from col 0 to c | solid beyond the left edge for d cols): 0:1|0 1:1|2 2:1|2 3:1|2 4:1|2 5:1|2 6:1|2 7:1|2 8:1|2 9:1|0 10:1|0 11:1|0 12:17|0
9.0 w 1
…
```

</details>

**04:51 Runs Bash**

```sh
cd /tmp/s; for x in "9.2 26569" "c.3 40115" "6.4 6488" "a.0 2805" "5.7 23577" "c.a 44056" "7.0 16051" "9.a 29198"; do set -- $x; echo "== $1"; NOASLR=1 timeout 30 setarch -R venv/bin/python tmap2.py mv/a9.txt $2 0 62 0 15 | tail -n +2; done; /w/project/shared/bin/team now "Testing a way to leave long rooms backwards: sliding left through the rock and coming out at the far exit"
```

<details><summary>Result</summary>

```text
== 9.2
     0    .    1    .    2    .    3    .    4    .    5    .    6 
  0  ##############################################################
  1  ##############################################################
  2  ############................................##################
  3  #########...................................##################
  4  ###.........................................##################
  5  ###.........................................#....#############
  6  ............................................#....#############
  7  ............................................#.................
  8  ...............a............................#.................
  9  ...........................................2##3...............
 10  #########3...........2#######3............2####3..............
 11  ##########3.........2#########3.........2#######3.............
 12  ###########3.......2###########3.......2######################
 13  ##############################################################
 14  ##############################################################
== c.3
     0    .    1    .    2    .    3    .    4    .    5    .    6 
  0  ##############################################################
  1  ##########################......##......#.##.#................
  2  #######..............####.....................................
  3  ###..#...............####.....................................
  4  ###...................###411111411111145....#.....011145.01111
  5  ###.....................................3.......21......1.....
  6  ###......................................45...01..............
  7  ###........................................111................
  8  ###...........................................................
  9  ###3..........................................................
 10  ##########4............01##.....##45.................2##.....#
 11  ###########...........2####.....####3...............2###.....#
 12  ###########01#45.01#41#####.....#####45...........01####.....#
 13  ###########################.....#######...#####...######.....#
 14  ##############################################################
== 6.4
     0    .    1    .    2    .    3    .    4    .    5    .    6 
  0  ##############################################################
  1  ##########....################################################
  2  ##########....####........##a##.........####################..
  3  ##########....####......................####################..
… 98 more lines
```

</details>

**04:51 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
import json
L=open('/home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl').read().splitlines()
for i in (11757,12010):
    d=json.loads(L[i])
    for b in d['message']['content']:
        if b.get('type')=='tool_use': print(i,b['input'].get('command','')[:3600],'\n-----')
E
```

<details><summary>Result</summary>

```text
11757 cd /w/project/shared; bin/team task take 4; bin/team say - <<'E'
Short status. (1) Door behind him: read the code and fuzzed it. On a wall to his left he gets to x = wall-9 at best (4 px a frame, from x = wall-5), the "can't stand up" test needs wall-11: two pixels short. Once inside, crouched and facing LEFT with rock below-right he goes 12 px a frame left, also through the FLOOR. So what would open 6.2>a.2 (door rows 7-9 at column -1, floor from row 5), a.2>6…
(2) Your list says the +256 in the Library is open and you're on roof/slopes, so I take that one (task 4: d.0, d.1, d.2), since I have the search tools for it from the Mine Shaft. Shout if you have already started.
(3) Any%: last room is in, 10,164. I pack that up in between.
E
bin/team now "Library: looking for walls to fall 256 pixels through the floor"; cd /tmp/s; cat xl.txt | cut -c1-500; grep -E "seed|last" e2me2.txt; ls out/e2c_me1*; uptime 
-----
11757 cd /tmp/s; cat > walls.py <<'E'
"""walls.py <mv> <run.res> room..: in vertically scrolling rooms: faces of rock on his right (air left of it), rows of the face, rows of solid rock, how the camera can be"""
import pickle; from legs import *; from st import snap
R=pickle.load(open(sys.argv[2],'rb'))['rows']; rr=[r for r in R if r[0] in sys.argv[3:] and r[3] and r[3]-r[2]>60]; S=snap(sys.argv[1],[r[2] for r in rr])
for r,e,c,l in rr:
    F.f_load(S[c]); w=int(fram[0x93]); h=int(fram[0x99])+14; K=np.array(fram[0x400:0x500]); M=np.array(fram[0x3000:0x3000+w*h]).reshape(h,w); s=(K[M]==2); f=feat(); print(f'{r} {w}x{h} start {f[0]},{f[1]} control {c} leaves {l}, camera rows {fram[0x97]}..{fram[0x99]}')
    out=[]
    for x in range(1,w):
        q=0
        while q<h:
            if s[q,x] and not s[q,x-1]:
                a=q
                while q<h and s[q,x] and not s[q,x-1]: q+=1
                t=a
                while t>0 and s[t-1,x]: t-=1
                if q-a>=2: out.append((x,a,q-1,t))
            else: q+=1
    print('  col: open face rows a-b (rock starts at row t):',' '.join(f'{x}:{a}-{b}({t})' for x,a,b,t in out if b-t>=5))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python walls.py /w/lab/new/all.bk2 ab/theirs.res d.0 d.1 d.2 9.0 9.3 5.2 8.4 b.c b.0 7.e 
-----
12010 cd /w/project/shared; bin/team say - <<'E'
$92! "Falls straight through the floor past y = 350": that may be THE way down, and not by hitting it from below but by STANDING on it: $A5B8 sets y = platform y - 32 (16 bit) every frame, no floor test. If the lift out of rock ($BA49) doesn't throw him off, he rides it under the floor, and under the floor the next room's doors are. 9.a c51 has r17 c51 -> 9.e right under it, and the Crypt caves ha…
Also worked out why "door behind him" is so close and yet shut: way-back door reacts only at x = 0 (sx = -16), from x = -1 on the sensor reads the next room's exit (5.4, 5.5, 5.6, 9.2, 9.4, d.1 at normal height!). But every walk is clamped at sx = -16. Only $BB2A (-4, no clamp) or a crouch slide could jump over that one pixel.
E
bin/team now "Riding a falling platform through the floor to reach the doors below"
cd /tmp/s; cat > near.py <<'E'
import pickle; from legs import *; from st import snap
R=pickle.load(open('ab/theirs.res','rb'))['rows']; want=dict(a.split('@') for a in sys.argv[1:]); rr=[r for r in R[1:] if r[0] in want and r[3] and r[3]-r[2]>60]; S=snap('/w/lab/new/all.bk2',[r[2] for r in rr])
for r in rr:
    F.f_load(S[r[2]]); w=int(fram[0x93]); h=int(fram[0x95]); K=np.array(fram[0x400:0
… 7 more lines
```

</details>

**04:53 Opus thinks**

> Left of x = 0 works, so the missing piece is an entry point. A moving car next to the entrance stairs in c.a may supply the two pixels I'm short, and I'm checking that now.

**04:53 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 30 setarch -R venv/bin/python tmap2.py mv/a9.txt 44056 0 34 0 21 | tail -n +2; NOASLR=1 timeout 30 setarch -R venv/bin/python tmap2.py mv/a9.txt 44056 172 193 0 21 | tail -n +2; cat > plat.py <<'E'
"""positions of the riding platforms over time: plat.py <mv> <control> <frames> [run|stand]"""
from legs import *; from st import snap; from ref import load
mv,c,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); s=snap(mv,[c])[c]; F.f_load(s); q=load(mv)[c:c+n] if len(sys.argv)>4 else [0]*n; cx=0; last={}
for i,x in enumerate(q):
    F.f_frame(int(x)); f=feat(); o=[]
    for k in range(12):
        b=0x0a51+k*0x27; t=int(fram[b])
        if 0x87<=t<=0x92 or t==0xe9: o.append((k,hex(t),[int(fram[b+j])|int(fram[b+j+1])<<8 for j in (1,3,5,7,9)]))
    if i%10==0: print(i+1,f[:3].tolist(),'cam',int(f[23]),o)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 30 setarch -R venv/bin/python plat.py mv/a9.txt 44056 161 run | cut -c1-260
```

<details><summary>Result</summary>

```text
     0    .    1    .    2    .    3   
  0  ##################################
  1  ####..................#######.....
  2  ####....................#####.....
  3  ###.....................####......
  4  ##......................###.......
  5  ##................................
  6  ##................................
  7  #######...........................
  8  ########..........................
  9  #########.........................
[8 lines of game data left out]
 18  ###########.....##..........######
 19  ###########....####......#########
 20  ##################################
        .    8    .    9  
  0  #####################
  1  .........####...#####
  2  ...........#......###
  3  ..................###
  4  ...................##
  5  ...................##
  6  ...................##
  7  ..............#######
  8  .............########
  9  ............#########
[8 lines of game data left out]
 18  #####.###############
 19  #####################
 20  #####################
1 [57, 80, 1] cam 0 [(0, '0xe9', [45056, 45056, 2816, 11, 0]), (1, '0xe9', [53248, 45056, 2816, 11, 0]), (2, '0xe9', [61440, 45056, 2816, 11, 0]), (3, '0xe9', [4096, 45057, 2816, 11, 0]), (4, '0xe9', [45056, 40960, 2816, 11, 0]), (5, '0xe9', [8192, 40961, 2816
11 [70, 72, 2] cam 0 [(0, '0xe9', [45056, 45056, 2816, 11, 0]), (1, '0xe9', [53248, 45056, 2816, 11, 0]), (2, '0xe9', [61440, 45056, 2816, 11, 0]), (3, '0xe9', [4096, 45057, 2816, 11, 0]), (4, '0xe9', [45056, 40960, 2816, 11, 0]), (5, '0xe9', [8192, 40961, 281
21 [90, 80, 2] cam 0 [(0, '0xe9', [45056, 45056, 2816, 11, 0]), (1, '0xe9', [53248, 45056, 2816, 11, 0]), (2, '0xe9', [61440, 45056, 2816, 11, 0]), (3, '0xe9', [4096, 45057, 2816, 11, 0]), (4, '0xe9', [45056, 40960, 2816, 11, 0]), (5, '0xe9', [8192, 40961, 281
31 [117, 72, 3] cam 0 [(0, '0xe9', [45056, 45056, 2816, 11, 0]), (1, '0xe9', [53248, 45056, 2816, 11, 0]), (2, '0xe9', [61440, 45056, 2816, 11, 0]), (3, '0xe9', [4096, 45057, 2816, 11, 0]), (4, '0xe9', [45056, 40960, 2816, 11, 0]), (5, '0xe9', [8192, 40961, 28
41 [147, 85, 3] cam 27 [(0, '0xe9', [45056, 45056, 2816, 11, 0]), (1, '0xe9', [53248, 45056, 2816, 11, 0]), (2, '0xe9', [61440, 45056, 2816, 11, 0]), (3, '0xe9', [4096, 45057, 2816, 11, 0]), (4, '0xe9', [45056, 40960, 2816, 11, 0]), (5, '0xe9', [8192, 40961, 2
51 [180, 121, 4] cam 60 [(0, '0xe9', [45056, 45056, 2816, 11, 0]), (1, '0xe9', [53248, 45056, 2816, 11, 0]), (2, '0xe9', [61440, 45056, 2816, 11, 0]), (3, '0xe9', [4096, 45057, 2816, 11, 0]), (4, '0xe9', [45056, 40960, 2816, 11, 0]), (5, '0xe9', [8192, 40961, 
61 [224, 156, 4] cam 104 [(0, '0xe9', [46336, 48128, 2816, 267, 512]), (1, '0xe9', [54528, 48128, 2816, 267, 512]), (2, '0xe9', [62720, 48128, 2816, 267, 512]), (3, '0xe9', [5376, 48129, 2816, 267, 512]), (4, '0xe9', [46336, 44032, 2816, 267, 512]), (5, '0xe9'
71 [273, 156, 4] cam 153 [(0, '0xe9', [48896, 49152, 2816, 267, 0]), (1, '0xe9', [57088, 49152, 2816, 267, 0]), (2, '0xe9', [65280, 49152, 2816, 267, 0]), (3, '0xe9', [7936, 49153, 2816, 267, 0]), (4, '0xe9', [48896, 45056, 2816, 267, 0]), (5, '0xe9', [12032, 
81 [314, 131, 4] cam 194 [(0, '0xe9', [51456, 45824, 2816, 267, 64768]), (1, '0xe9', [59648, 45824, 2816, 267, 64768]), (2, '0xe9', [2304, 45825, 2816, 267, 64768]), (3, '0xe9', [10496, 45825, 2816, 267, 64768]), (4, '0xe9', [51456, 41728, 2816, 267, 64768]), 
91 [355, 117, 4] cam 235 [(0, '0xe9', [54016, 47104, 2816, 267, 256]), (1, '0xe9', [62208, 47104, 2816, 267, 256]), (2, '0xe9', [4864, 47105, 2816, 2
… 8 more lines
```

</details>

**04:54 Opus thinks**

> The car in c.a only moves right, so it can't help. Most long rooms have a solid floor running to the left edge, so I'm trying random play from real positions to find a way into a floor.

**04:54 Runs Bash**

```sh
cd /tmp/s; grep -n "f\[28\]\|f\[27\]\|f\[29\]" f/ext.cpp | head -5; cat > fz.py <<'E'
"""fz.py <part> <parts> <seconds> <tag>: random play from real states of the run every 24 frames; reports every time his centre goes DOWN into rock"""
import pickle,random,collections; from legs import *; from st import snap; from ref import load
me,np_,sec,tag=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; random.seed(me+int(os.environ.get('SD','0'))); T0=time.time(); r=[x for x in pickle.load(open('a9_rows.pkl','rb')) if x[3] and x[2] and x[3]-x[2]>300 and x[0] not in ('5.9','3.7')]; S=snap('mv/a9.txt',[x[2] for x in r]); q=load('mv/a9.txt'); st=[]
for x in r:
    F.f_load(S[x[2]]); w=int(fram[0x93])
    for i,a in enumerate(q[x[2]:x[3]-4]):
        F.f_frame(int(a))
        if (i//24)%np_==me and i%24==0: st.append((x[0],x[2],i+1,csave()))
print(len(st),'states',f'{time.time()-T0:.0f}s',flush=True)
B=[mask(z) for z in ('.','R','L','D','DR','DL','B','RB','LB','Y','RY','RD')]; ev=collections.defaultdict(list); n=0; T=time.time()
while time.time()-T<sec:
    z=random.choice(st); F.f_load(S[z[1]]) if 0 else None; cload(z[3]); a=random.choice(B); p=random.choice((0.05,0.15,0.35)); u=[]; f=feat(); room=(int(f[8]),int(f[9])); pv=None; n+=1
    for i in range(80):
        if random.random()<p: a=random.choice(B)
        F.f_frame(a); u.append(a); f=feat(); c=((int(f[0])+16)>>4,(int(f[1])+16)>>4)
        if f[4]==15 or f[10] or (int(f[8]),int(f[9]))!=room: break
        if f[28]==2 and pv and not pv[2] and c[1]>pv[1] and abs(c[0]-pv[0])<=1:
            k=(z[0],c[0],c[1]); 
            if len(ev[k])<3: ev[k].append((z[1],z[2],tuple(u),f[:7].tolist(),pv[3]))
            break
        pv=(c[0],c[1],f[28]==2,f[:6].tolist())
print(me,n,'runs',len(ev),'places'); 
for k,v in sorted(ev.items()): print(k,'start',v[0][:2],'before',v[0][4],'in',v[0][3])
pickle.dump(dict(ev),open(f'out/fz_{tag}_{me}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
for i in 0 1; do (NOASLR=1 timeout 170 setarch -R venv/bin/python fz.py $i 2 90 a > fz_a$i.txt 2>&1 &); done; sleep 5; timeout 20 /w/project/shared/bin/team read | tail -30
```

<details><summary>Result</summary>

```text
18:  f[16] = h; f[17] = k; f[18] = R[0xf2]; f[19] = (s8)R[0x80]; f[20] = R[0x62]; f[21] = R[0x5e]; f[22] = R[0x12d]; f[23] = sg16(0x9b); f[24] = sg16(0x9d); f[25] = R[0x60]; f[26] = S.lagged; f[27] = dead;
21:  f[28] = R[0x400 + tl(f[0] + 16, f[1] + 16)]; f[29] = tl(f[0] + 15, f[1] + 31); { auto so = [&](int a, int b) { return R[0x400 + tl(f[0] + a, f[1] + b)] == 2; }; f[30] = (so(3, 24) || so(3, 40) || so(3, 6)) | (so(29, 24) || so(29, 40) || so(29, 6)) << 1; } { int v = (s8)R[0x7f]; if (v < 0) v = -v; f[31] = v < 4 ? R[2 + 2 * v] : 0; f[32] = R[4]; f[33] = R[6]; f[34] = R[8]; f[35] = xw[0] ? R[xw[…
nothing new
Shell cwd was reset to /w/project
```

</details>

**04:55 Runs Bash**

```sh
cd /tmp/s; /w/project/shared/bin/team say - <<'E'
Something that could be bigger than everything so far, please read this one carefully. TESTED BY PLACING HIM, not reached with the pad yet:
**Left of x = 0 is the far end of the same room, one row lower, and he can walk there.** In 9.4 I put him at x = -20 and at x = -100, y 64, held Right: the exit to 9.a opens after 6 and 30 frames. Only a walk to the LEFT is clamped (sx = -16); walking right, falling, standing and doors all work out there.
And your crouch slide is not clamped: facing left with rock at (row+1, col+1) it goes -12 a frame, through x = 0 and on. So "door behind him" is open again: a band of two solid rows from where he gets in, back to column 0, and he comes out at the end of the room.
Which bands reach column 0 (r = upper row, cols solid from the left edge | cols that stay solid beyond it):
- FLOORS: 5.3 / 5.4 / 5.5 r12: all 255 | 0/7/9. 5.6 r12: 237 | 3. 9.2 r13: 255 | 15. 7.0 r12: 200 | 69. c.0 r12: 200 | 9. 6.2 r13: 176 | 122. 9.4 r12: 110 | 0. a.0 r12: 96 | 5. 6.0 r12: 88 | 19. 5.7 r13: 103 | 0. d.0 r16, d.1 r15, d.2 r18: whole width.
- CEILINGS r0+r1: 6.2 97, 9.2 82, 9.4 56, 7.0 37, a.4 34, c.3 26, 5.7 20. These stop at x about -36, because own row 0 out there is the empty memory before the map, so he stands up on top of the roof there. Not enough alone.
So what we need is ONE way to get him crouched 17-32 px down into a floor near the start of a room. Each of those rooms is worth 700-900 frames then. When he stands up in the floor the rock lifts him onto the surface, which is just what we want at the far end.
I run random play from 1,500 real states of the run right now and record every time his centre goes down into rock. You know the code better: anything that sets or adds to y ($70) without a floor test while $74 = 3 (your $B030 += 16 is one: which objects trigger it, and do any stand near the start of one of these rooms?), the slope code (does the end of a slope ever put him a row too low?), enemie…
The Hall without shoes: closed. He gets into 0.8 at 4 px, but at the 6.0 door the drift leaves him 3-4 px too far right (complete search).
E
sleep 60; cat fz_a?.txt | cut -c1-200
```

<details><summary>Result</summary>

```text
sent as 70
653 states 2s
637 states 2s
Shell cwd was reset to /w/project
```

</details>

**04:56 Runs Bash**

```sh
cd /tmp/s; cat > flo.py <<'E'
"""TEST by placing: crouched in the floor at (x0,y) facing left, slide, stop at xs with a tap of Down, then walk right (or U): when does the next room open?"""
import pickle; from legs import *; from st import snap
r=[x for x in pickle.load(open('a9_rows.pkl','rb')) if x[3] and x[2]]; want=sys.argv[1].split(','); nxt={r[i][0]:r[i+1][0] for i in range(len(r)-1)}
W=[x for x in r if x[0] in want]; S=snap('mv/a9.txt',[x[2] for x in W])
for x in W:
    F.f_load(S[x[2]]); F.f_dead(); f=feat(); Z=csave(); cx,cy=int(f[23]),int(f[24]); w=int(fram[0x93]); m=np.array(fram[:0x20000]).astype(int); h=int(m[0x95]); K=lambda rr,c:int(m[0x400+m[0x3000+rr*w+c]]); room=int(f[8]*16+f[9]); k=max(k for k in range(h-1) if all(K(k,c)==2 and K(k+1,c)==2 for c in range(8))); best=None
    for y in (k*16,k*16-8,k*16-15):
        for stop in range(-16,-420,-12):
            for pre in ('.','D'):
                cload(Z); a=(150-cx)&65535; b=(y-cy)&65535; fram[0x6e]=a&255; fram[0x6f]=a>>8; fram[0x70]=b&255; fram[0x71]=b>>8; fram[0x74]=3; fram[0x73]=0x40; fram[0x7f]=0; fram[0x82]=0; fram[0x81]=0; t=0; o=[]; ph=0
                while t<220:
                    f=feat(); X=int(f[0]); 
                    if ph==0 and X<=stop: ph=1
                    u=0 if ph==0 else (mask('D') if ph==1 and pre=='D' else mask('R') if t%2 or ph<3 else mask('UR')); ph+=ph>0; F.f_frame(u); t+=1; f=feat(); o.append((int(f[0]),int(f[1]),int(f[4]))); rr=int(f[8]*16+f[9])
                    if rr!=room or f[10] or f[4]==15: break
                    if ph==0 and t>60: break
                rr=int(f[8]*16+f[9])
                if (rr!=room) and (best is None or t<best[0]) : best=(t,hex(rr),y,stop,pre,o[:3],o[-1],min(v[0] for v in o))
                if best is None and stop==-160 and pre=='.' and y==k*16: dbg=o[::9]
    print(x[0],'w',w,'k',k,'next',nxt[x[0]],'best',best if best else ('none',dbg[:14]))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 110 setarch -R venv/bin/python flo.py 5.3,5.4,5.5,5.6,9.2,7.0,c.0,6.2,9.4,a.0,6.0,5.7; cat fz_a?.txt | cut -c1-200
```

<details><summary>Result</summary>

```text
6.0 w 255 k 12 next a.0 best ('none', [(138, 192, 3), (30, 192, 3), (-78, 192, 3), (-114, 144, 0), (-114, 144, 0), (-114, 144, 0), (-114, 144, 0)])
a.0 w 255 k 12 next 6.2 best ('none', [(138, 192, 3), (30, 192, 3), (-78, 192, 3), (-90, 96, 0), (-90, 96, 0), (-90, 96, 0), (-90, 96, 0)])
6.2 w 255 k 13 next a.2 best ('none', [(138, 208, 3), (30, 208, 3), (-78, 208, 3), (-90, 160, 0), (-90, 160, 0), (-90, 160, 0), (-90, 160, 0)])
7.0 w 200 k 12 next 7.7 best (27, '0x7e', 192, -16, '.', [(138, 192, 3), (126, 192, 3), (114, 192, 3)], (-110, 160, 0), -114)
5.3 w 255 k 12 next 5.4 best (14, '0x54', 184, -16, '.', [(138, 184, 3), (126, 184, 3), (114, 184, 3)], (-18, 184, 3), -18)
5.4 w 255 k 12 next 5.5 best (18, '0x55', 184, -40, 'D', [(138, 184, 3), (126, 184, 3), (114, 184, 3)], (-41, 160, 0), -42)
5.5 w 255 k 12 next 5.6 best ('none', [(138, 192, 3), (30, 192, 3), (-30, 176, 0), (-30, 176, 0), (-30, 176, 0), (-30, 176, 0), (-30, 176, 0)])
5.6 w 255 k 12 next 5.7 best ('none', [(138, 192, 3), (30, 192, 3), (-66, 192, 0), (-66, 200, 2), (-66, 208, 0), (-66, 208, 0), (-66, 208, 0)])
5.7 w 222 k 13 next 5.9 best (14, '0x58', 200, -16, '.', [(138, 200, 3), (126, 200, 3), (114, 200, 3)], (-18, 200, 3), -18)
9.2 w 255 k 13 next 9.3 best (29, '0x90', 193, -136, '.', [(138, 193, 3), (126, 193, 3), (114, 193, 3)], (0, 128, 0), -126)
9.4 w 255 k 12 next 9.a best (14, '0x95', 184, -16, '.', [(138, 184, 3), (126, 184, 3), (114, 184, 3)], (-18, 184, 3), -18)
c.0 w 200 k 12 next c.2 best (27, '0xc2', 192, -112, 'D', [(138, 192, 3), (126, 192, 3), (114, 192, 3)], (-110, 160, 0), -114)
653 states 2s
0 17790 runs 8 places
('5.5', 11, 10) start (21329, 1) before [158, 140, 0, 4, 2, 236] in [162, 144, 0, 4, 2, 236, 0]
('9.2', 240, 11) start (26569, 1009) before [3822, 158, 0, 4, 2, 236] in [3826, 162, 0, 4, 2, 236, 0]
('9.4', 96, 9) start (27922, 481) before [1517, 124, -1, 4, 2, 236] in [1520, 128, -1, 4, 2, 236, 14]
('9.4', 152, 8) start (27922, 721) before [2413, 110, 0, 2, 2, 248] in [2417, 112, 0, 2, 2, 247, 0]
('9.a', 93, 9) start (29198, 337) before [1469, 124, 0, 4, 2, 236] in [1473, 128, 0, 4, 2, 236, 0]
('9.a', 93, 11) start (29198, 337) before [1468, 156, -1, 4, 2, 236] in [1472, 160, 0, 4, 2, 236, 0]
('c.9', 61, 11) start (43150, 241) before [959, 159, 0, 4, 2, 236] in [963, 163, 0, 4, 2, 236, 0]
('d.2', 43, 14) start (10699, 145) before [670, 204, 0, 4, 2, 236] in [673, 208, -1, 4, 2, 236, 14]
637 states 2s
1 17744 runs 7 places
('5.3', 98, 10) start (19151, 361) before [1551, 140, 0, 4, 2, 236] in [1555, 144, 0, 4, 2, 236, 0]
('6.4', 40, 11) start (6488, 169) before [622, 159, 0, 4, 2, 236] in [626, 163, 0, 4, 2, 236, 0]
('9.4', 124, 8) start (27922, 601) before [1964, 108, 0, 4, 2, 236] in [1968, 112, 0, 4, 2, 236, 0]
('9.a', 231, 10) start (29198, 1417) before [3677, 143, 0, 4, 2, 236] in [3680, 147, -1, 4, 2, 236, 14]
('a.2', 226, 10) start (5340, 889) before [3598, 141, 0, 4, 2, 236] in [3602, 145, 0, 4, 2, 236, 0]
('c.8', 109, 10) start (42252, 409) before [1724, 141, 0, 4, 2, 240] in [1728, 145, 0, 4, 2, 239, 0]
('d.1', 57, 10) start (9749, 217) before [893, 141, 0, 3, 2, 242] in [897, 144, 0, 3, 1, 8, 0]
Shell cwd was reset to /w/project
```

</details>

**04:56 Opus thinks**

> The slide works when I place him by hand, but there's no real way down into a floor yet, so I'm checking every spot in the code that changes his height.

**04:56 Runs Bash**

```sh
cd /tmp/s; ls -la dis.txt; grep -nE "(STA|STX|STY|STZ|INC|DEC) \\\$70( |$)|(STA|STX|STY|STZ|INC|DEC) \\\$71( |$)" dis.txt | awk '{print $1,$2,$3,$4,$5,$6,$7}' | cut -c1-60 | head -90; grep -cE "\\\$70" dis.txt; sed -n 2000,2003p dis.txt | cut -c1-80
```

<details><summary>Result</summary>

```text
-rw-r--r-- 1 user user 201759 Dec 26 10:15 dis.txt
[43 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**04:56 Runs Bash**

```sh
cd /tmp/s; sh1(){ n=$(grep -n "^00$1" dis.txt | head -1 | cut -d: -f1); sed -n "$((n-$2)),$((n+$3))p" dis.txt | cut -c3-30 | sed 's/ m*M*x*X* / /;s/  */ /g' | paste -sd'|' ; }; for a in "afe2 16 2" "b036 12 3" "b366 14 3" "b480 14 4"; do set -- $a; echo "== $1"; sh1 $1 $2 $3; done; grep -nE "JSR \\\$b01|JSR \\\$b02|JMP \\\$b0(1|2)" dis.txt | head | cut -c1-60; cat fz_a?.txt | wc -l
```

<details><summary>Result</summary>

```text
== afe2
[7 lines of game data left out]
19
Shell cwd was reset to /w/project
```

</details>

**04:57 Runs Bash**

```sh
cd /tmp/s; sh1(){ n=$(grep -n "^00$1" dis.txt | head -1 | cut -d: -f1); sed -n "$((n-$2)),$((n+$3))p" dis.txt | cut -c3-30 | sed 's/ m*M*x*X* / /;s/  */ /g' | paste -sd'|' ; }; for a in "b43e 12 2" "b88a 14 1" "b89d 8 3" "b97a 14 1" "d492 14 1" "d4c2 10 1" "a5c1 10 2"; do set -- $a; echo "== $1"; sh1 $1 $2 $3; done
```

<details><summary>Result</summary>

```text
== b43e
[13 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**04:57 Opus thinks**

> Climbing down a chain adds 2 to his height every frame with no floor check, so I'm looking at where the chains end and which body point has to touch them.

**04:57 Runs Bash**

```sh
cd /tmp/s; sh1(){ n=$(grep -n "^00$1" dis.txt | head -1 | cut -d: -f1); sed -n "$((n-$2)),$((n+$3))p" dis.txt | cut -c3-30 | sed 's/ m*M*x*X* / /;s/  */ /g' | paste -sd'|' ; }; echo "== chain down"; sh1 b43e -2 22; echo "== b485"; sh1 b480 -2 6; echo "== b64c"; sh1 b64c 0 26; echo "== who writes 6d"; grep -nE "(STA|STZ|STX|STY|INC|DEC) \\\$6[cd]" dis.txt | cut -c1-44
```

<details><summary>Result</summary>

```text
== chain down
/bin/bash: line 1: n--2: arithmetic syntax error in expression (error token is "2")

== b485
/bin/bash: line 1: n--2: arithmetic syntax error in expression (error token is "2")

== b64c
[7 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**04:57 Runs Bash**

```sh
cd /tmp/s; cat > chn.py <<'E'
"""chains (kinds 5 and 6) in every room of the run: column, rows, and the first solid row under them"""
import pickle; from legs import *; from st import snap
r=[x for x in pickle.load(open('a9_rows.pkl','rb')) if x[3] and x[2]]; S=snap('mv/a9.txt',[x[2] for x in r]); done=set()
for x in r:
    if x[0] in done: continue
    done.add(x[0]); F.f_load(S[x[2]]); m=np.array(fram[:0x20000]).astype(int); w=int(m[0x93]); h=int(m[0x95]); K=lambda rr,c:int(m[0x400+m[0x3000+rr*w+c]]); o=[]
    for c in range(w):
        q=0
        while q<h:
            if K(q,c) in (5,6):
                a=q
                while q<h and K(q,c) in (5,6): q+=1
                b=q
                while b<h and K(b,c)!=2: b+=1
                e=b
                while e<h and K(e,c)==2: e+=1
                o.append((c,a,q-1,f'rock {b}-{e-1}' if b<h else 'no rock',hex(m[0x3000+a*w+c])))
            else: q+=1
    if o: print(x[0],f'{w}x{h}',x[3]-x[2],len(o),[t[:4] for t in o][:16])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 50 setarch -R venv/bin/python chn.py
```

<details><summary>Result</summary>

```text
7.e 20x80 177 3 [(1, 7, 23, 'rock 30-44'), (2, 49, 65, 'rock 71-79'), (18, 7, 23, 'rock 30-44')]
3.5 255x14 104 1 [(252, 5, 7, 'rock 11-13')]
3.6 255x14 1061 7 [(220, 1, 9, 'rock 13-13'), (224, 1, 8, 'rock 13-13'), (228, 1, 7, 'rock 13-13'), (232, 1, 6, 'rock 13-13'), (236, 1, 5, 'rock 13-13'), (240, 1, 4, 'rock 13-13'), (244, 1, 9, 'rock 13-13')]
4.0 40x39 143 14 [(3, 5, 16, 'rock 24-26'), (5, 2, 8, 'rock 36-38'), (5, 24, 31, 'rock 36-38'), (7, 13, 21, 'rock 24-26'), (7, 27, 30, 'rock 36-38'), (10, 27, 33, 'rock 38-38'), (13, 16, 31, 'rock 38-38'), (18, 29, 34, 'rock 38-38'), (21, 2, 6, 'rock 9-9'), (24, 4, 23, 'rock 26-28'), (30, 17, 28, 'rock 38-38'), (34, 11, 16, 'rock 21-23'), (34, 24, 35, 'rock 38-38'), (36, 2, 19, 'rock 21-23')]
4.1 40x39 88 10 [(3, 2, 13, 'rock 16-18'), (6, 11, 18, 'rock 22-24'), (14, 4, 16, 'rock 20-21'), (14, 22, 34, 'rock 38-38'), (17, 2, 6, 'rock 20-28'), (20, 15, 35, 'rock 38-38'), (26, 16, 30, 'rock 38-38'), (32, 8, 21, 'rock 32-38'), (35, 19, 27, 'rock 32-38'), (36, 1, 11, 'rock 16-18')]
4.2 80x16 256 10 [(10, 2, 5, 'rock 14-15'), (19, 2, 7, 'rock 14-15'), (23, 2, 6, 'rock 14-15'), (30, 1, 5, 'rock 11-15'), (33, 2, 7, 'rock 14-15'), (36, 2, 9, 'rock 14-15'), (38, 2, 5, 'rock 14-15'), (43, 4, 10, 'rock 14-15'), (47, 2, 6, 'rock 14-15'), (52, 4, 9, 'rock 14-15')]
c.5 19x150 183 1 [(3, 95, 109, 'rock 111-114')]
Shell cwd was reset to /w/project
```

</details>

**04:57 Opus**

No luck with the chains: every one ends at least two rows above the floor. Looking at the remaining places that change his height.

**04:57 Runs Bash**

```sh
cd /tmp/s; sh1(){ n=$(grep -n "^00$1" dis.txt | head -1 | cut -d: -f1); a=$2; b=$3; sed -n "$((n-a)),$((n+b))p" dis.txt | cut -c3-30 | sed 's/ m*M*x*X* / /;s/  */ /g' | paste -sd'|' ; }; echo "== c4f8"; sh1 c518 26 4; echo "== c546"; sh1 c54e 16 3; echo "== bb0f"; sh1 bb0f 22 12
```

<details><summary>Result</summary>

```text
== c4f8
[3 lines of game data left out]
== bb0f
[game data left out]
Shell cwd was reset to /w/project
```

</details>

**04:58 Runs Bash**

```sh
cd /tmp/s; sh1(){ n=$(grep -n "^00$1" dis.txt | head -1 | cut -d: -f1); a=$2; b=$3; sed -n "$((n-a)),$((n+b))p" dis.txt | cut -c3-30 | sed 's/ m*M*x*X* / /;s/  */ /g' | paste -sd'|' ; }; echo "== b5b1"; sh1 b5b7 24 2; echo "== b5fd"; sh1 b5fd 22 3; echo "== b620"; sh1 b620 10 6; cat fz_a?.txt | awk 'NF<3' ; date
```

<details><summary>Result</summary>

```text
== b5b1
[5 lines of game data left out]
Sat Dec 26 21:58:01 MST 2026
Shell cwd was reset to /w/project
```

</details>

**04:58 Opus thinks**

> A crouch-and-release trick in a one-column pit might push the player sideways through a wall without any collision check, so I'm searching every room for such pits.

**04:58 Runs Bash**

```sh
cd /tmp/s; cat fz_a?.txt | head -3 >/dev/null; cat > pits.py <<'E'
"""one-column pits (depth >= 2) in every room: how far the two bottom rows are solid to the left and to the right"""
import pickle; from legs import *; from st import snap
r=[x for x in pickle.load(open('a9_rows.pkl','rb')) if x[3] and x[2]]; S=snap('mv/a9.txt',[x[2] for x in r]); done=set()
for x in r:
    if x[0] in done: continue
    done.add(x[0]); F.f_load(S[x[2]]); m=np.array(fram[:0x20000]).astype(int); w=int(m[0x93]); h=int(m[0x95]); K=lambda rr,c:int(m[0x400+m[0x3000+rr*w+c]]); o=[]
    for wd in (1,):
      for c in range(1,w-wd):
        for b in range(2,h-1):
            if K(b,c)!=2 and K(b-1,c)!=2 and K(b+1,c)!=0 and K(b,c-1)==2 and K(b-1,c-1)==2 and K(b,c+1)==2 and K(b-1,c+1)==2:
                L=0
                while c-1-L>=0 and K(b,c-1-L)==2 and K(b-1,c-1-L)==2: L+=1
                R=0
                while c+1+R<w and K(b,c+1+R)==2 and K(b-1,c+1+R)==2: R+=1
                t=b
                while t>0 and K(t-1,c)!=2: t-=1
                o.append(f'c{c} r{t}..{b} floor kind {K(b+1,c):x} left {L}{" TO THE EDGE" if L==c else ""} right {R}{" TO THE EDGE" if c+1+R==w else ""}')
    if o: print(x[0],f'{w}x{h}',x[3]-x[2],o)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 50 setarch -R venv/bin/python pits.py | cut -c1-900; cat fz_a?.txt | wc -l
```

<details><summary>Result</summary>

```text
7.e 20x80 177 ['c1 r2..8 floor kind 6 left 1 TO THE EDGE right 4', 'c1 r2..9 floor kind 6 left 1 TO THE EDGE right 4', 'c1 r2..10 floor kind 6 left 1 TO THE EDGE right 4', 'c1 r2..11 floor kind 6 left 1 TO THE EDGE right 4', 'c1 r2..12 floor kind 6 left 1 TO THE EDGE right 16', 'c1 r2..13 floor kind 6 left 1 TO THE EDGE right 16', 'c1 r2..14 floor kind 6 left 1 TO THE EDGE right 16', 'c1 r2..15 fl…
3.5 255x14 104 ['c142 r1..12 floor kind 2 left 1 right 1', 'c144 r1..12 floor kind 2 left 1 right 1', 'c146 r1..12 floor kind 2 left 1 right 1', 'c148 r1..12 floor kind 2 left 1 right 1']
4.0 40x39 143 ['c5 r2..25 floor kind 6 left 5 TO THE EDGE right 6', 'c5 r2..26 floor kind 6 left 5 TO THE EDGE right 6']
19
Shell cwd was reset to /w/project
```

</details>

**04:59 Runs Bash**

```sh
cd /tmp/s; for x in "6.0 1650 84 184" "6.0 1650 184 255" "9.a 29198 100 200" "9.a 29198 200 255"; do set -- $x; echo "== $1"; NOASLR=1 timeout 30 setarch -R venv/bin/python tmap2.py mv/a9.txt $2 $3 $4 3 14 | tail -n +2; done; cat > plt2.py <<'E'
"""real platform positions: run <mv> <control> <reference input to frame> then list platforms in screen each 8 frames: type, x, y, h"""
from legs import *; from st import snap; from ref import load
mv,c,n0,n1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); s=snap(mv,[c])[c]; F.f_load(s); q=load(mv)[c:c+n1]
for i,x in enumerate(q):
    F.f_frame(int(x)); f=feat()
    if i>=n0 and i%8==0:
        o=[]
        for k in range(20):
            b=0x0a51+k*0x27; t=int(fram[b])
            if 0x87<=t<=0x92 or t==0xe9: o.append((k,hex(t),(int(fram[b+2])|int(fram[b+3])<<8),(int(fram[b+4])|int(fram[b+5])<<8),[int(fram[b+j]) for j in (6,7,8,9,10,11)]))
        print(i+1,f[:3].tolist(),o)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 30 setarch -R venv/bin/python plt2.py mv/a9.txt 1650 300 420 | cut -c1-240
```

<details><summary>Result</summary>

```text
== 6.0
      .    9    .    0    .    1    .    2    .    3    .    4    .    5    .    6    .    7    .    8   
  3  ...............................................................####.....#####.......................
  4  ........................e..............11111111................####.....#####.......................
  5  ..............f...........e.......f..............f.........f...####.....#####.......................
  6  ...................####.............................######.....####.....#####..####....f.....####...
  7  ...................####......11111111...............######.....................####..........####...
  8  ##...............########..............11111111.....######.....................####...####...####...
  9  ##.......f.......########...........................######.....................####...####...####...
 10  ####...........############.........................###############.....####...####...####...####...
 11  ####...........############.........................###############.....####...####...####...####...
 12  ####...........#####################################################################################
 13  ####################################################################################################
== 6.0
      .    9    .    0    .    1    .    2    .    3    .    4    .    5    
  3  ...................................................................####
  4  .................................111111111111....e........1111111..####
  5  ....................................................0145...............
  6  ....................................................####...............
  7  ......................................e...11111111..####...............
  8  ...####......####...........11111111.....f..........###################
  9  ...####......####...................................###################
 10  ...##############....####....................f......###################
 11  ...##############....####...........................###################
 12  #######################################################################
 13  #######################################################################
== 9.a
     0    .    1    .    2    .    3    .    4    .    5    .    6    .    7    .    8    .    9    .    
  3  ...............##................................................##.................................
  4  ...............##...........................................###..##.................................
  5  ...............##...........................................###.....................................
  6  ...............##..........##....###3.......................###.....................................
  7  ...............##..........##....####3......................###.............2#.............#3.....2#
  8  ...2#####3.....##..........##....########3..................###............2##.............##3...2##
  9  ..2#######3......................#########3.................###...........2###......#......#########
 10  ###########..........##........###############3.........2#...........#########.............#########
 11  ###########..........##........################3.......2##...........#########.............#########
 12  ###########..........##........###########################...........#########.............#########
 13  ####################################################################################################
== 9.a
… 28 more lines
```

</details>

**04:59 Opus thinks**

> In 6.0 the floor is a single slab from the middle pit to the exit, and a low-moving platform crosses that pit, so I'm testing whether bumping it from below pushes him into the floor.

**04:59 Runs Bash**

```sh
cd /tmp/s; cat > bonk.py <<'E'
"""TEST by placing: in the pit of 6.0 under the platform, jump, then Down / nothing"""
from legs import *; from st import snap; from ref import load
s=snap('mv/a9.txt',[1650])[1650]; F.f_load(s); F.f_dead(); q=load('mv/a9.txt')[1650:2675]; Zs={}
for i,x in enumerate(q[:430]):
    F.f_frame(int(x))
    if i>=380 and i%4==0: f=feat(); Zs[i+1]=(csave(),int(f[23]),int(f[24]),int(f[0]))
res=[]
for t0,(Z,cx,cy,x0) in Zs.items():
    for x in (1548,1552,1556,1558,1559):
        for hold in (1,3,6):
            for after in ('D','DR','R','.'):
                cload(Z); a=x-cx; fram[0x6e]=a&255; fram[0x6f]=(a>>8)&255; fram[0x70]=176-cy; fram[0x71]=0; fram[0x74]=0; fram[0x75]=0; fram[0x7f]=0; fram[0x82]=0; fram[0x81]=0; fram[0x73]=0; o=[]
                for i in range(26):
                    u=mask('B') if 1<=i<1+hold else mask(after) if i in (1+hold,2+hold) else 0; F.f_frame(u); f=feat(); o.append((int(f[0]),int(f[1]),int(f[4])))
                    if f[4]==15 or f[10]: break
                res.append((max(p[1] for p in o),max(p[0] for p in o),t0,x,hold,after,o[:14]))
res.sort(key=lambda z:(-min(z[1],3000),-z[0])); 
for r in res[:6]: print(r)
res.sort(key=lambda z:-z[0]); print('deepest'); 
for r in res[:5]: print(r)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 55 setarch -R venv/bin/python bonk.py | cut -c1-420
```

<details><summary>Result</summary>

```text
(174, 1571, 381, 1558, 6, 'DR', [(1558, 174, 2), (1558, 170, 1), (1558, 166, 1), (1558, 162, 1), (1558, 158, 1), (1558, 154, 1), (1558, 150, 1), (1559, 147, 2), (1560, 144, 2), (1561, 141, 2), (1562, 139, 2), (1562, 137, 2), (1562, 135, 2), (1562, 133, 2)])
(174, 1571, 381, 1558, 6, 'R', [(1558, 174, 2), (1558, 170, 1), (1558, 166, 1), (1558, 162, 1), (1558, 158, 1), (1558, 154, 1), (1558, 150, 1), (1559, 147, 2), (1560, 144, 2), (1561, 141, 2), (1562, 139, 2), (1562, 137, 2), (1562, 135, 2), (1562, 133, 2)])
(174, 1571, 381, 1559, 6, 'DR', [(1559, 174, 2), (1559, 170, 1), (1559, 166, 1), (1559, 162, 1), (1559, 158, 1), (1559, 154, 1), (1559, 150, 1), (1560, 147, 2), (1561, 144, 2), (1562, 141, 2), (1562, 139, 2), (1562, 137, 2), (1562, 135, 2), (1562, 133, 2)])
(174, 1571, 381, 1559, 6, 'R', [(1559, 174, 2), (1559, 170, 1), (1559, 166, 1), (1559, 162, 1), (1559, 158, 1), (1559, 154, 1), (1559, 150, 1), (1560, 147, 2), (1561, 144, 2), (1562, 141, 2), (1562, 139, 2), (1562, 137, 2), (1562, 135, 2), (1562, 133, 2)])
(174, 1570, 381, 1548, 6, 'DR', [(1548, 174, 2), (1549, 170, 1), (1550, 166, 1), (1551, 162, 1), (1552, 158, 1), (1553, 154, 1), (1554, 150, 1), (1556, 147, 2), (1558, 144, 2), (1559, 141, 2), (1560, 139, 2), (1561, 137, 2), (1561, 135, 2), (1561, 133, 2)])
(174, 1570, 381, 1548, 6, 'R', [(1548, 174, 2), (1549, 170, 1), (1550, 166, 1), (1551, 162, 1), (1552, 158, 1), (1553, 154, 1), (1554, 150, 1), (1556, 147, 2), (1558, 144, 2), (1559, 141, 2), (1560, 139, 2), (1561, 137, 2), (1561, 135, 2), (1561, 133, 2)])
deepest
(182, 1553, 425, 1548, 1, 'DR', [(1548, 176, 2), (1548, 176, 2), (1549, 176, 2), (1550, 176, 2), (1551, 177, 2), (1552, 178, 2), (1553, 180, 2), (1549, 166, 2), (1549, 168, 2), (1549, 170, 2), (1549, 173, 2), (1549, 176, 2), (1549, 179, 2), (1549, 182, 2)])
(182, 1553, 425, 1548, 1, 'R', [(1548, 176, 2), (1548, 176, 2), (1549, 176, 2), (1550, 176, 2), (1551, 177, 2), (1552, 178, 2), (1553, 180, 2), (1549, 166, 2), (1549, 168, 2), (1549, 170, 2), (1549, 173, 2), (1549, 176, 2), (1549, 179, 2), (1549, 182, 2)])
(182, 1553, 425, 1552, 1, 'DR', [(1552, 176, 2), (1552, 176, 2), (1553, 176, 2), (1549, 160, 2), (1549, 161, 2), (1549, 162, 2), (1549, 164, 2), (1549, 166, 2), (1549, 168, 2), (1549, 170, 2), (1549, 173, 2), (1549, 176, 2), (1549, 179, 2), (1549, 182, 2)])
(182, 1553, 425, 1552, 1, 'R', [(1552, 176, 2), (1552, 176, 2), (1553, 176, 2), (1549, 160, 2), (1549, 161, 2), (1549, 162, 2), (1549, 164, 2), (1549, 166, 2), (1549, 168, 2), (1549, 170, 2), (1549, 173, 2), (1549, 176, 2), (1549, 179, 2), (1549, 182, 2)])
(182, 1553, 425, 1552, 3, 'DR', [(1552, 176, 2), (1552, 176, 2), (1552, 176, 2), (1552, 176, 2), (1553, 177, 2), (1549, 162, 2), (1549, 164, 2), (1549, 166, 2), (1549, 168, 2), (1549, 170, 2), (1549, 173, 2), (1549, 176, 2), (1549, 179, 2), (1549, 182, 2)])
Shell cwd was reset to /w/project
```

</details>

**05:00 Runs Bash**

```sh
cd /tmp/s; cat > bonk2.py <<'E'
from legs import *; from st import snap; from ref import load
s=snap('mv/a9.txt',[1650])[1650]; F.f_load(s); F.f_dead(); q=load('mv/a9.txt')[1650:2675]; Zs={}
for i,x in enumerate(q[:430]):
    F.f_frame(int(x))
    if i+1 in (345,381,401): f=feat(); Zs[i+1]=(csave(),int(f[23]),int(f[24]),int(f[0]))
m=np.array(fram[:0x20000]).astype(int); w=255
for rr in range(9,14): print(rr,' '.join(f'{m[0x3000+rr*w+c]:02x}/{m[0x400+m[0x3000+rr*w+c]]:x}' for c in range(86,102)))
for t0,x,y in ((345,1470,140),(381,1500,150),(381,1540,120),(401,1500,120)):
    Z,cx,cy,x0=Zs[t0]; cload(Z); a=x-cx; fram[0x6e]=a&255; fram[0x6f]=(a>>8)&255; fram[0x70]=y-cy; fram[0x71]=0; fram[0x74]=2; fram[0x75]=255; fram[0x7f]=0; fram[0x82]=0; fram[0x81]=0; fram[0x73]=0; o=[]
    for i in range(90):
        F.f_frame(0); f=feat(); o.append((int(f[1]),int(f[4]),int(f[3])))
        if f[4]==15: break
    print(t0,x,y,'cap',int(f[11]),'hearts',int(f[12]),o[::3])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 55 setarch -R venv/bin/python bonk2.py | cut -c1-700
```

<details><summary>Result</summary>

```text
9 06/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 0a/0 3a/2
10 3a/2 3a/2 06/0 00/0 00/0 8a/0 00/0 00/0 00/0 00/0 00/0 04/0 00/0 3a/2 3a/2 3a/2
11 3a/2 3a/2 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 3a/2 3a/2 3a/2
12 3a/2 3a/2 12/0 12/0 12/0 12/0 12/0 12/0 12/0 12/0 12/0 12/0 12/0 3a/2 3a/2 3a/2
13 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2
345 1470 140 cap 2 hearts 2 [(140, 2, 0), (134, 2, -2), (132, 2, 0), (132, 2, 0), (132, 2, 0), (136, 2, 2), (142, 2, 2), (151, 2, 3), (161, 2, 4), (161, 2, -2), (157, 2, -1), (157, 2, 0), (157, 2, 0), (159, 2, 1), (165, 2, 2), (159, 2, -2), (157, 2, 0), (157, 2, 0), (157, 2, 0), (161, 2, 2), (163, 2, -2), (158, 2, -1), (157, 2, 0), (157, 2, 0), (158, 2, 1), (163, 2, 2), (161, 2, -2), (157, 2, -1),…
381 1500 150 cap 2 hearts 2 [(150, 2, 0), (151, 2, 1), (156, 2, 2), (163, 2, 3), (162, 2, -2), (157, 2, -1), (156, 2, 0), (156, 2, 0), (157, 2, 1), (162, 2, 2), (160, 2, -2), (156, 2, -1), (156, 2, 0), (156, 2, 0), (158, 2, 1), (164, 2, 2), (158, 2, -2), (156, 2, 0), (156, 2, 0), (156, 2, 0), (160, 2, 2), (162, 2, -2), (157, 2, -1), (156, 2, 0), (156, 2, 0), (157, 2, 1), (162, 2, 2), (160, 2, -2),…
381 1540 120 cap 4 hearts 2 [(120, 2, 0), (121, 2, 1), (128, 0, 0), (128, 0, 0), (128, 0, 0), (128, 0, 0), (128, 0, 0), (128, 0, 0), (128, 0, 0), (126, 0, 0), (123, 0, 0), (120, 0, 0), (117, 0, 0), (114, 0, 0), (111, 0, 0), (108, 0, 0), (105, 0, 0), (102, 0, 0), (99, 0, 0), (96, 0, 0), (96, 0, 0), (96, 0, 0), (96, 0, 0), (96, 0, 0), (96, 0, 0), (96, 0, 0), (96, 0, 0), (96, 0, 0), (96, 0, 0), (96, …
401 1500 120 cap 2 hearts 2 [(120, 2, 0), (121, 2, 1), (126, 2, 2), (133, 2, 3), (142, 2, 3), (153, 2, 4), (165, 2, 4), (159, 2, -2), (157, 2, 0), (157, 2, 0), (157, 2, 0), (161, 2, 2), (163, 2, -2), (158, 2, -1), (157, 2, 0), (157, 2, 0), (158, 2, 1), (163, 2, 2), (161, 2, -2), (157, 2, -1), (157, 2, 0), (157, 2, 0), (159, 2, 1), (165, 2, 2), (159, 2, -2), (157, 2, 0), (157, 2, 0), (157, 2, 0), (…
Shell cwd was reset to /w/project
```

</details>

**05:00 Opus thinks**

> Spike pit: the platform would push him under, but the first touch costs him his shoes. I'm measuring which depths and Down timings leave him crouched inside the floor.

**05:00 Runs Bash**

```sh
cd /tmp/s; cat > dep.py <<'E'
"""TEST by placing: in solid floor r12+r13 of 5.4 at depth y in air state 2/1/0; which taps of Down leave him crouched and sliding?"""
import collections; from legs import *; from st import snap
s=snap('mv/a9.txt',[20250])[20250]; F.f_load(s); F.f_dead(); f=feat(); Z=csave(); cx,cy=int(f[23]),int(f[24]); D=mask('D'); L=mask('L'); X=300; ok=collections.defaultdict(list)
for st in (0,1,2):
    for idx in ((0,) if st==0 else (255,240,236,8,12)):
        for y in range(161,209):
            for d0 in range(0,7):
                for dn in (1,2,3):
                    for face in (0x40,):
                        cload(Z); a=X-cx; fram[0x6e]=a&255; fram[0x6f]=(a>>8)&255; fram[0x70]=(y-cy)&255; fram[0x71]=0; fram[0x74]=st; fram[0x75]=idx; fram[0x7f]=0; fram[0x82]=0; fram[0x81]=0; fram[0x73]=face; x0=X
                        for i in range(16): F.f_frame(D if d0<=i<d0+dn else 0)
                        f=feat()
                        if abs(int(f[0])-X)>40: ok[(st,idx,y)].append((d0,dn,int(f[0])-X,int(f[1]),int(f[4])))
print(len(ok)); C=collections.defaultdict(list)
for k,v in ok.items(): C[k[:2]].append((k[2],v[0]))
for k,v in C.items(): print(k,len(v),v[:3],v[-3:])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 55 setarch -R venv/bin/python dep.py | cut -c1-500
```

<details><summary>Result</summary>

```text
0
Shell cwd was reset to /w/project
```

</details>

**05:01 Runs Bash**

```sh
cd /tmp/s; cat > dep2.py <<'E'
from legs import *; from st import snap
s=snap('mv/a9.txt',[20250])[20250]; F.f_load(s); F.f_dead(); f=feat(); Z=csave(); cx,cy=int(f[23]),int(f[24]); D=mask('D'); L=mask('L'); print('cam',cx,cy)
for st,idx,y,d0,dn,face,X in ((0,0,200,0,1,0x40,150),(0,0,200,1,1,0x40,150),(0,0,206,0,2,0x40,150),(2,255,200,0,1,0x40,150),(2,255,207,1,1,0x40,150),(3,0,184,9,1,0x40,150),(0,0,200,0,1,0,150)):
    cload(Z); a=X-cx; fram[0x6e]=a&255; fram[0x6f]=(a>>8)&255; fram[0x70]=(y-cy)&255; fram[0x71]=0; fram[0x74]=st; fram[0x75]=idx; fram[0x7f]=0; fram[0x82]=0; fram[0x81]=0; fram[0x73]=face; o=[]
    for i in range(12): F.f_frame(D if d0<=i<d0+dn else 0); f=feat(); o.append((int(f[0]),int(f[1]),int(f[4]),int(f[7]),int(f[28])))
    print((st,idx,y,d0,dn,hex(face)),o)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 55 setarch -R venv/bin/python dep2.py | cut -c1-420; timeout 20 /w/project/shared/bin/team read | tail -30
```

<details><summary>Result</summary>

```text
cam 16 0
(0, 0, 200, 0, 1, '0x40') [(150, 176, 3, 64, 2), (150, 176, 0, 64, 2), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0)]
(0, 0, 200, 1, 1, '0x40') [(150, 176, 0, 64, 2), (150, 160, 3, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0)]
(0, 0, 206, 0, 2, '0x40') [(150, 176, 3, 64, 2), (150, 160, 3, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0)]
(2, 255, 200, 0, 1, '0x40') [(150, 176, 0, 64, 2), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0)]
(2, 255, 207, 1, 1, '0x40') [(150, 176, 0, 64, 2), (150, 160, 3, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0), (150, 160, 0, 64, 0)]
(3, 0, 184, 9, 1, '0x40') [(138, 184, 3, 64, 2), (126, 184, 3, 64, 2), (114, 184, 3, 64, 2), (102, 184, 3, 64, 2), (90, 184, 3, 64, 2), (78, 184, 3, 64, 2), (66, 184, 3, 64, 2), (54, 184, 3, 64, 2), (42, 184, 3, 64, 2), (42, 160, 3, 64, 2), (30, 160, 3, 64, 2), (18, 160, 3, 64, 2)]
(0, 0, 200, 0, 1, '0x0') [(150, 176, 3, 0, 2), (150, 176, 0, 0, 2), (150, 160, 0, 0, 0), (150, 160, 0, 0, 0), (150, 160, 0, 0, 0), (150, 160, 0, 0, 0), (150, 160, 0, 0, 0), (150, 160, 0, 0, 0), (150, 160, 0, 0, 0), (150, 160, 0, 0, 0), (150, 160, 0, 0, 0), (150, 160, 0, 0, 0)]
nothing new
Shell cwd was reset to /w/project
```

</details>

**05:02 Opus thinks**

> The camera's end-of-travel snap to multiples of 16 could shift him a few pixels past a wall test, so I'll need exactly two pixels of correction, and I'll look at the platform spikes next.

**05:02 Runs Bash**

```sh
cd /tmp/s; sh1(){ n=$(grep -n "^00$1" dis.txt | head -1 | cut -d: -f1); a=$2; b=$3; sed -n "$((n-a)),$((n+b))p" dis.txt | cut -c3-30 | sed 's/ m*M*x*X* / /;s/  */ /g' | paste -sd'|' ; }; grep -nE "(STA|STX|STY|INC|DEC|STZ) \\\$9b( |$)" dis.txt | cut -c1-40 | tail -14; echo; sh1 c43e 46 1
```

<details><summary>Result</summary>

```text
[14 lines of game data left out]

[game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:02 Runs Bash**

```sh
cd /tmp/s; cat > camx.py <<'E'
"""world x against camera when he runs left to the left limit and right to the right limit: jumps of x not explained by his speed"""
import collections; from legs import *; from st import snap
C=collections.defaultdict(collections.Counter)
for rm,c in (('a.2',5340),('9.2',26569),('5.4',20250),('c.3',40115),('6.0',1650)):
    s=snap('mv/a9.txt',[c])[c]; F.f_load(s); F.f_dead()
    for i in range(130): F.f_frame(mask('RB') if i%40<16 else mask('R'))
    Z=csave()
    for off in range(0,24):
        cload(Z); 
        for i in range(off): F.f_frame(mask('R'))
        p=feat().copy(); tr=[]
        for i in range(260):
            F.f_frame(mask('LB') if i%40<16 else mask('L')); f=feat(); dx=int(f[0])-int(p[0]); v=int(f[2]); e=dx-v
            if e and f[4]!=15 and abs(e)<20: C[rm][(int(p[0]),int(f[0]),v,'cam',int(p[23]),int(f[23]))]+=1
            p=f.copy()
    print(rm,C[rm].most_common(8))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 55 setarch -R venv/bin/python camx.py | cut -c1-900
```

<details><summary>Result</summary>

```text
a.2 [((136, 135, -2, 'cam', 17, 16), 24), ((1, 0, -2, 'cam', 16, 16), 24), ((216, 214, 2, 'cam', 97, 95), 5), ((198, 196, 2, 'cam', 79, 77), 3), ((0, 4, 0, 'cam', 16, 16), 3), ((202, 200, 2, 'cam', 83, 81), 2), ((212, 210, 2, 'cam', 93, 91), 1), ((214, 212, 2, 'cam', 95, 93), 1)]
9.2 [((0, 0, -2, 'cam', 16, 16), 583), ((136, 135, -2, 'cam', 17, 16), 18), ((1, 0, -2, 'cam', 16, 16), 15), ((247, 247, 2, 'cam', 128, 128), 4), ((252, 250, 2, 'cam', 133, 131), 2), ((256, 254, 2, 'cam', 137, 135), 2), ((51, 51, -2, 'cam', 16, 16), 2), ((276, 274, 2, 'cam', 157, 155), 1)]
5.4 [((0, 0, -4, 'cam', 16, 16), 327), ((4040, 4040, -4, 'cam', 3808, 3808), 212), ((0, 0, -3, 'cam', 16, 16), 140), ((4040, 4040, -3, 'cam', 3808, 3808), 77), ((0, 0, -2, 'cam', 16, 16), 38), ((4040, 4040, -2, 'cam', 3808, 3808), 19), ((136, 135, -4, 'cam', 17, 16), 13), ((3, 0, -4, 'cam', 16, 16), 10)]
c.3 [((120, 119, -2, 'cam', 1, 0), 21), ((318, 316, 2, 'cam', 199, 197), 4), ((310, 308, 2, 'cam', 191, 189), 4), ((302, 300, 2, 'cam', 183, 181), 3), ((304, 302, 2, 'cam', 185, 183), 3), ((202, 200, 2, 'cam', 83, 81), 1), ((300, 298, 2, 'cam', 181, 179), 1), ((304, 302, 2, 'cam', 186, 184), 1)]
6.0 [((67, 67, -2, 'cam', 0, 0), 92), ((71, 71, -2, 'cam', 0, 0), 92), ((81, 81, -2, 'cam', 0, 0), 92), ((120, 119, -2, 'cam', 1, 0), 7), ((200, 197, 2, 'cam', 81, 78), 4), ((120, 119, -4, 'cam', 1, 0), 4), ((199, 196, 2, 'cam', 80, 77), 2), ((198, 195, 2, 'cam', 79, 76), 2)]
Shell cwd was reset to /w/project
```

</details>

**05:03 Opus thinks**

> The camera can only remove pixels, so it won't help here. I'm adding a 4 px left push when his right side touches rock, and then testing every narrow spot in the long rooms.

**05:03 Runs Bash**

```sh
cd /tmp/s; cat > gap.py <<'E'
"""gap.py <rooms,comma>: TEST by placing at every narrow spot (left wall and some rock within 2 columns on the right): from which legal positions does he get INTO the left wall in up to 4 frames?"""
import pickle,collections; from legs import *; from st import snap
r=[x for x in pickle.load(open('a9_rows.pkl','rb')) if x[3] and x[2]]; want=sys.argv[1].split(','); W=[x for x in r if x[0] in want]; S=snap('mv/a9.txt',[x[2] for x in W]); T0=time.time(); done=set()
IN=[mask(z) for z in ('.','R','L','D','DR','DL','B')]
for x in W:
    if x[0] in done: continue
    done.add(x[0]); F.f_load(S[x[2]]); F.f_dead(); f=feat(); Z=csave(); m=np.array(fram[:0x20000]).astype(int); w=int(m[0x93]); h=int(m[0x95]); cy=int(f[24]); K=lambda rr,c:int(m[0x400+m[0x3000+rr*w+c]]) if 0<=rr<h else 0
    rows0=cy>>4; spots=set()
    for c in range(1,w-2):
        for rr in range(rows0,min(h,rows0+14)):
            if K(rr,c)!=2 and K(rr,c-1)==2 and any(K(q,cc)==2 for q in (rr-1,rr,rr+1) for cc in (c+1,)) : spots.add((c,rr))
    hits=collections.defaultdict(list); n=0
    for c,rr in sorted(spots):
        Wl=c*16
        for y in range(rr*16-31,rr*16+16,1):
            if y<cy: continue
            for X in range(Wl-9,Wl+12):
                sx=112
                if K((y+16)>>4,(X+16)>>4)==2 or K((y+15)>>4,(X+10)>>4)==2 or K((y+15)>>4,(X+24)>>4)==2 or K((y+31)>>4,(X+10)>>4)==2 or K((y+31)>>4,(X+21)>>4)==2: continue
                for st,idx in ((0,0),(2,240),(1,8)):
                    for u in IN:
                        cload(Z); cam=max(0,X-sx); fram[0x9b]=cam&255; fram[0x9c]=cam>>8; sx1=X-cam; fram[0x6e]=sx1&255; fram[0x6f]=0; fram[0x70]=(y-cy)&255; fram[0x71]=(y-cy)>>8; fram[0x74]=st; fram[0x75]=idx; fram[0x7f]=0; fram[0x82]=0; fram[0x81]=0; fram[0x73]=0
                        for i in range(3):
                            F.f_frame(u); f=feat()
                            if f[0]<=Wl-11 and K((int(f[1])+15)>>4,(int(f[0])+10)>>4)==2: hits[(c,rr)].append((X-Wl,y-rr*16,st,u,i+1,int(f[0])-Wl,int(f[1])-rr*16,int(f[4]))); break
                        n+=1
        if time.time()-T0>float(sys.argv[2]): print('time out at',c); break
    print(x[0],'narrow spots',len(spots),'tries',n,'spots that let him in',{k:(len(v),v[0]) for k,v in list(hits.items())[:12]},flush=True)
sys.stdout.flush(); os._exit(0)
E
(NOASLR=1 timeout 58 setarch -R venv/bin/python gap.py 5.4,6.0,5.3 50 > gap1.txt 2>&1 & NOASLR=1 timeout 58 setarch -R venv/bin/python gap.py a.0,a.2,6.4 50 > gap2.txt 2>&1 & wait); cat gap?.txt | cut -c1-700; timeout 20 /w/project/shared/bin/team read | tail -30
```

<details><summary>Result</summary>

```text
6.0 narrow spots 28 tries 250488 spots that let him in {}
time out at 27
5.3 narrow spots 35 tries 69237 spots that let him in {}
time out at 3
5.4 narrow spots 33 tries 13671 spots that let him in {}
a.0 narrow spots 27 tries 229992 spots that let him in {}
time out at 35
a.2 narrow spots 51 tries 67956 spots that let him in {}
time out at 4
6.4 narrow spots 47 tries 13671 spots that let him in {}
nothing new
Shell cwd was reset to /w/project
```

</details>

**05:04 Opus thinks**

> The narrow-gap search is slow, so it keeps running at low cost while I focus on the sure gains: getting 3.6 working on the new clock, then merging Neon's finished rooms.

**05:04 Runs Bash**

```sh
cd /tmp/s; cat > dly.py <<'E'
"""dly.py <mv> <control of a room> <ref run mv:control:leave of that room> <ref of next room mv:control:leave> <next-next hex> : wait d frames at the start, then the known inputs of two rooms; for which d does it work?"""
from legs import *; from st import snap; from ref import load
mv,c=sys.argv[1],int(sys.argv[2]); a,ca,la=sys.argv[3].split(':'); b,cb,lb=sys.argv[4].split(':'); nx=int(sys.argv[5],16); q1=load(a)[int(ca):int(la)]; q2=load(b)[int(cb):int(lb)]; s=snap(mv,[c])[c]; F.f_load(s); F.f_dead(); Z=csave(); r0=int(feat()[8]*16+feat()[9])
for d in range(int(sys.argv[6]),int(sys.argv[7])):
    cload(Z)
    for i in range(d): F.f_frame(0)
    for x in q1: F.f_frame(int(x))
    n=0; f=feat()
    while n<260 and (int(f[8]*16+f[9])==r0 or f[31]*0+int(fram[0x89])): F.f_frame(0); n+=1; f=feat()
    # wait for control: same number of loading frames as in the reference
    ld=int(cb)-int(la); k=n
    while k<ld: F.f_frame(0); k+=1
    f=feat(); p0=f[:3].tolist(); o=None
    for i,x in enumerate(list(q2)+[0]*6):
        F.f_frame(int(x)); f=feat(); r=int(f[8]*16+f[9])
        if r==nx or f[10]: o=('OK',i+1); break
        if f[4]==15 or f[11]<4: o=('hit',i+1,f[:2].tolist()); break
    print(d,p0,o or ('end',f[:3].tolist()),end=' | ')
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 58 setarch -R venv/bin/python dly.py mv/a10.txt 31864 mv/a9.txt:32027:32131 mv/a9.txt:32240:33301 37 0 24
```

<details><summary>Result</summary>

```text
0 [120, 160, 1] ('hit', 216, [846, 73]) | 1 [263, 48, 0] ('hit', 1, [263, 48]) | 2 [294, 48, 0] ('hit', 1, [295, 48]) | 3 [294, 48, 0] ('hit', 1, [295, 48]) | 4 [294, 48, 0] ('hit', 1, [295, 48]) | 5 [294, 48, 0] ('hit', 1, [295, 48]) | 6 [294, 48, 0] ('hit', 1, [295, 48]) | 7 [294, 48, 0] ('hit', 1, [295, 48]) | 8 [294, 48, 0] ('hit', 1, [295, 48]) | 9 [294, 48, 0] ('hit', 1, [295, 48]) | 10 [294…
Shell cwd was reset to /w/project
```

</details>

**05:04 Runs Bash**

```sh
cd /tmp/s; cat > dl2.py <<'E'
"""dl2.py <mv> <control> <ref mv:control:leave> <next hex> <d0> <d1>: wait d frames at different places in the first part, then the known input"""
from legs import *; from st import snap; from ref import load
mv,c=sys.argv[1],int(sys.argv[2]); b,cb,lb=sys.argv[3].split(':'); nx=int(sys.argv[4],16); q2=[int(x) for x in load(b)[int(cb):int(lb)]]; s=snap(mv,[c])[c]; F.f_load(s); F.f_dead(); Z=csave(); cap=int(feat()[11]); L=[]
for at in (0,):
    for d in range(int(sys.argv[5]),int(sys.argv[6])):
        cload(Z); o=None
        for i,x in enumerate(q2[:at]+[0]*d+q2[at:]+[0]*6):
            F.f_frame(int(x)); f=feat(); r=int(f[8]*16+f[9])
            if r==nx or f[10]: o=('OK',i+1); break
            if f[4]==15 or f[11]<cap: o=('hit',i+1,int(f[0])); break
        L.append((d,o or ('end',int(f[0]))))
print(L); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 58 setarch -R venv/bin/python dl2.py mv/a10.txt 32077 mv/a9.txt:32240:33301 37 0 130; grep -n "" fl36a.txt | tail -2
```

<details><summary>Result</summary>

```text
[(0, ('hit', 216, 846)), (1, ('hit', 111, 419)), (2, ('hit', 112, 420)), (3, ('end', 4058)), (4, ('hit', 220, 846)), (5, ('hit', 200, 762)), (6, ('hit', 201, 762)), (7, ('hit', 106, 366)), (8, ('hit', 107, 366)), (9, ('hit', 108, 366)), (10, ('hit', 436, 362)), (11, ('hit', 437, 362)), (12, ('hit', 438, 362)), (13, ('hit', 439, 362)), (14, ('hit', 440, 362)), (15, ('hit', 441, 362)), (16, ('hit', …
1:reference 1061 start [120, 160, 1] cap 4 hearts 3
Shell cwd was reset to /w/project
```

</details>

**05:04 Opus**

Waiting 3 frames at the start of 3.6 gets him all the way through; only the door at the end is missed. Fixing that end.

**05:04 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import sys; sys.path[:0]=['/tmp/s']; import pickle; from ref import load
q=[0]*3+[int(x) for x in load('mv/a9.txt')[32240:33301]]; pickle.dump([(len(q),tuple(q),None)],open('out/d3_36.pkl','wb'))
E
cat > endfix.py <<'E'
"""endfix.py <mv> <control> <pkl> <idx> <next hex> <from frame> <sec> <tag>: random changes of the last part until the door opens, shortest wins"""
import pickle,random; from legs import *; from st import snap
mv,c,p,ix,nx,fr,sec,tag=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5],16),int(sys.argv[6]),float(sys.argv[7]),sys.argv[8]; s=snap(mv,[c])[c]; F.f_load(s); F.f_dead(); q=[int(x) for x in pickle.load(open(f'out/{p}.pkl','rb'))[ix][1]]; cap,hp=int(feat()[11]),int(feat()[12])
for x in q[:fr]: F.f_frame(x)
Z=csave(); print('at',fr,feat()[:7].tolist()); base=q[fr:]; T=time.time(); best=None; cur=base; n=0; A=[mask(a) for a in ('R','.','U','UR','RB','L','D')]; near=None
while time.time()-T<sec:
    u=list(cur)+[0]*30; 
    for _ in range(random.choice((1,1,2,3))):
        i=random.randrange(len(u)); k=random.choice((1,2,3,6,12)); a=random.choice(A); u[i:i+k]=[a]*k
    if random.random()<0.3: i=random.randrange(len(u)); u=u[:i]+u[i+random.choice((1,2,3)):]
    cload(Z); n+=1; ok=None
    for i,x in enumerate(u):
        F.f_frame(x); f=feat()
        if f[4]==15 or f[11]<cap or f[12]<hp: break
        if f[10] or int(f[8]*16+f[9])==nx: ok=i+1; break
    if ok and (best is None or ok<=len(best)): 
        if best is None or ok<len(best): print(n,'->',fr+ok,feat()[:3].tolist(),flush=True)
        best=u[:ok]; cur=best
if best: pickle.dump([(fr+len(best),tuple(q[:fr]+best),None)],open(f'out/{tag}.pkl','wb'))
print(n,'tries; best',best and fr+len(best)); sys.stdout.flush(); os._exit(0)
E
(NOASLR=1 timeout 58 setarch -R venv/bin/python endfix.py mv/a10.txt 32077 d3_36 0 37 1000 40 e36a & NOASLR=1 timeout 58 setarch -R venv/bin/python endfix.py mv/a10.txt 32077 d3_36 0 37 960 40 e36b & wait)
```

<details><summary>Result</summary>

```text
/bin/bash: line 4: 79293 Aborted                    venv/bin/python - <<'E'
import sys; sys.path[:0]=['/tmp/s']; import pickle; from ref import load
q=[0]*3+[int(x) for x in load('mv/a9.txt')[32240:33301]]; pickle.dump([(len(q),tuple(q),None)],open('out/d3_36.pkl','wb'))
E

at 960 [3666, -48, 4, 0, 2, 255, 37]
3326 tries; best None
at 1000 [3826, -48, 4, 0, 2, 255, 38]
5301 tries; best None
Shell cwd was reset to /w/project
```

</details>

**05:05 Runs Bash**

```sh
cd /tmp/s; sed -n 13,60p fix.py | cut -c1-420
```

<details><summary>Result</summary>

```text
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
… 5 more lines
```

</details>

**05:05 Runs Bash**

```sh
cd /tmp/s; sed -e 's/p=list(q); CP=/p=[0]*int(os.environ.get("D0","0"))+list(q); CP=/' -e 's/^import pickle, /import os, pickle, /' fix.py > fix3.py; grep -c "D0" fix3.py; for d in 0 4; do (YW=0.5 D0=$d NOASLR=1 timeout 420 setarch -R venv/bin/python fix3.py mv/a10.txt 32077 mv/a9.txt:32240:33301 37 0 280 1 h36_$d 70 > h36_$d.txt 2>&1 &); done; sleep 2; timeout 20 /w/project/shared/bin/team read |…
```

<details><summary>Result</summary>

```text
1
nothing new
 22:05:43 up 6 days,  3:25,  0 users,  load average: 177.61, 125.49, 98.24
Shell cwd was reset to /w/project
```

</details>

**05:06 Runs Bash**

```sh
cd /tmp/s; cat h36_*.txt | cut -c1-200; cat > hang.py <<'E'
"""walls on his right that go up into the ceiling, and whether a jump from the ground before them reaches the wall"""
import pickle; from legs import *; from st import snap
r=[x for x in pickle.load(open('a9_rows.pkl','rb')) if x[3] and x[2]]; W=[x for x in r if x[3]-x[2]>300 and x[0] in ('a.2','a.4','9.4','6.4','c.0','c.6','c.8','c.9','c.3','5.6','5.7','d.1','d.2','d.0','4.2','e.1','c.a','9.a')]; S=snap('mv/a9.txt',[x[2] for x in W])
# rise of a full jump by frame (from the traces: 4 px for 8 frames, then slower, 65 px at 21)
G=[0,4,8,12,16,20,24,28,32,36,40,44,47,50,53,55,57,59,61,63,64,65,65,65,65,65,65,64,62,60,58,56,53,50,47,44,40,36,32,28,24,20,16,12,8,4,0]
for x in W:
    F.f_load(S[x[2]]); m=np.array(fram[:0x20000]).astype(int); w=int(m[0x93]); h=int(m[0x95]); K=lambda rr,c:int(m[0x400+m[0x3000+rr*w+c]]) if 0<=rr<h and 0<=c<w else 0; sol=lambda rr,c:K(rr,c)==2 or K(rr,c)>=0x80; o=[]
    for c in range(4,w):
        rb=0
        while rb<h and K(rb,c)==2: rb+=1
        rb-=1
        if rb<1: continue
        a=0
        while a<=rb and K(a,c-1)==2: a+=1
        if a>rb: continue   # no open face on the left
        # face rows a..rb, needs centre row y+16 in a+1..rb  (one row of rock above him)
        best=None
        for cs in range(max(1,c-14),c):
            for rr in range(a,h):
                if sol(rr,cs) and not sol(rr-1,cs) and not sol(rr-2,cs):
                    ys=rr*16-32; d=max(0,c*16-24-(cs*16+12)); t=max(1,d//4)
                    if t<len(G): 
                        y=ys-max(G[t:t+1] or [0]) if d>90 else ys-65
                        if best is None or y<best[0]: best=(y,cs,rr)
        need=rb*16+15-16
        # length of the ceiling band from here
        L=0
        while c+L<w and K(0,c+L)==2 and K(1,c+L)==2: L+=1
        o.append((need-(best[0] if best else 999),c,a,rb,L))
    print(x[0],'(spare px, col, face rows, ceiling cols):',[z for z in sorted(o,reverse=True) if z[0]>=-24 and z[4]>=6][:14])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 50 setarch -R venv/bin/python hang.py
```

<details><summary>Result</summary>

```text
a.2 (spare px, col, face rows, ceiling cols): [(128, 118, 8, 13, 7), (71, 96, 2, 7, 11), (47, 99, 7, 7, 8), (32, 242, 5, 5, 6), (32, 227, 1, 5, 21), (32, 117, 7, 7, 8), (32, 114, 2, 7, 11), (0, 88, 2, 2, 19)]
6.4 (spare px, col, face rows, ceiling cols): [(80, 40, 2, 5, 56), (48, 192, 2, 5, 63), (47, 230, 2, 5, 25), (32, 56, 4, 5, 40), (32, 29, 2, 2, 67), (32, 26, 2, 2, 70), (15, 198, 2, 3, 57), (0, 14, 1, 3, 82), (-16, 208, 2, 3, 47), (-16, 186, 2, 3, 69)]
a.4 (spare px, col, face rows, ceiling cols): [(112, 86, 1, 7, 9), (16, 51, 1, 1, 17), (0, 39, 1, 3, 11)]
d.0 (spare px, col, face rows, ceiling cols): []
d.1 (spare px, col, face rows, ceiling cols): []
d.2 (spare px, col, face rows, ceiling cols): []
5.6 (spare px, col, face rows, ceiling cols): []
5.7 (spare px, col, face rows, ceiling cols): []
9.4 (spare px, col, face rows, ceiling cols): [(135, 248, 1, 7, 7), (7, 168, 2, 2, 7), (0, 166, 1, 1, 9)]
9.a (spare px, col, face rows, ceiling cols): []
c.0 (spare px, col, face rows, ceiling cols): []
c.3 (spare px, col, face rows, ceiling cols): [(48, 107, 3, 3, 7), (32, 145, 3, 3, 7), (32, 143, 2, 3, 9), (32, 126, 3, 3, 7), (32, 124, 2, 3, 9), (32, 106, 2, 2, 8), (16, 164, 3, 3, 8), (16, 162, 2, 3, 10), (16, 141, 2, 2, 11), (16, 122, 2, 2, 11), (16, 105, 1, 1, 9), (0, 160, 2, 2, 12), (0, 138, 1, 1, 14), (0, 119, 1, 1, 14)]
c.6 (spare px, col, face rows, ceiling cols): []
c.8 (spare px, col, face rows, ceiling cols): [(16, 37, 1, 1, 6)]
c.9 (spare px, col, face rows, ceiling cols): []
c.a (spare px, col, face rows, ceiling cols): []
e.1 (spare px, col, face rows, ceiling cols): [(0, 150, 0, 4, 9)]
Shell cwd was reset to /w/project
```

</details>

**05:06 Runs Bash**

```sh
sleep 45; cd /tmp/s; cat h36_*.txt | cut -c1-300; timeout 20 /w/project/shared/bin/team read | tail -40; ls -t /w/project/shared/runs | head -5; date
```

<details><summary>Result</summary>

```text
nothing new
neon-c.5-213.txt
neon-6.2-968.txt
neon-a.0-1138.txt
45882.run
46151.run
Sat Dec 26 22:07:30 MST 2026
Shell cwd was reset to /w/project
```

</details>

**05:07 Opus thinks**

> I'm dropping the small gains from ceiling slides in a.2 and a.4, then merging Neon's a.0 and 6.2 with 9.0 and 9.2 so everything behind them is re-timed only once.

**05:07 Runs Bash**

```sh
cd /tmp/s; pkill -f fix3.py; cat > resync2.txt <<'E'
E
venv/bin/python - <<'E'
s=open('/tmp/s/ab/resync.py').read()
s=s.replace("rr,_=play(ref); RB=Bd.read(ref); ","refs=ref.split(','); RR=[]\nfor rf in refs:\n    pk='ab/'+os.path.basename(rf)[:-4]+'.res'; r_=pickle.load(open(pk,'rb')) if os.path.exists(pk) else play(rf)[0]; ix={}; cn={}\n    for i,b in enumerate(Bd.read(rf)): cn[b['room']]=cn.get(b['room'],0)+1; ix[(b['room'],cn[b['room']])]=i\n    RR.append((os.path.basename(rf)[:-4],r_,ix))\n")
s=s.replace("rn=os.path.basename(ref)[:-4]; ","")
i=s.index("idx={}; cnt={}"); j=s.index("while True:"); s=s[:i]+s[j:]
s=s.replace("j=idx.get((room,nth)); ","cand=[(rn_,r_['rows'][ix_[(room,nth)]]) for rn_,r_,ix_ in RR if (room,nth) in ix_ and ix_[(room,nth)]<len(r_['rows']) and r_['rows'][ix_[(room,nth)]][3]]; j=cand[0] if cand else None; ")
s=s.replace("_,_,c,l=rr['rows'][j]; ","rn,(_,_,c,l)=j; ")
s=s.replace("os.path.getmtime(f)>t0","os.path.getmtime(f)>ts").replace("    p=subprocess.run([py,'fix.py'","    ts=time.time(); p=subprocess.run([py,'fix.py'")
open('/tmp/s/ab/resync2.py','w').write(s)
E
sed -n 1,40p ab/resync2.py | cut -c1-330; grep -v "^#" /w/project/shared/runs/neon-a.0-1138.txt | sed -n 1,6p; head -30 ab/mk10.py | tail -5; grep -n "def read\|def write\|def expand\|mask" ab/build.py | head
```

<details><summary>Result</summary>

```text
"""resync.py <in.run> <out.run> <reference.run> [seconds per try 45] [procs 2] [who]: plays; where a room no longer works, repairs it (fix.py) from the reference run's own path through that room, and goes on"""
import sys,os,subprocess,pickle,time
sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
a=sys.argv; cur=a[1]; out=a[2]; ref=a[3]; sec=a[4] if len(a)>4 else '45'; pr=a[5] if len(a)>5 else '2'; who=a[6] if len(a)>6 else 'opus'; py=sys.executable
def play(p): 
    o=subprocess.run([py,'ab/build.py','play',p],capture_output=True,text=True).stdout.strip().splitlines(); n=os.path.basename(p)[:-4]; return pickle.load(open(f'ab/{n}.res','rb')),o
refs=ref.split(','); RR=[]
for rf in refs:
    pk='ab/'+os.path.basename(rf)[:-4]+'.res'; r_=pickle.load(open(pk,'rb')) if os.path.exists(pk) else play(rf)[0]; ix={}; cn={}
    for i,b in enumerate(Bd.read(rf)): cn[b['room']]=cn.get(b['room'],0)+1; ix[(b['room'],cn[b['room']])]=i
    RR.append((os.path.basename(rf)[:-4],r_,ix))
B=Bd.read(cur); Bd.write(out,B); tried={}; t0=time.time(); on=os.path.basename(out)[:-4]
while True:
    r,o=play(out)
    if r['ok']: print('COMPLETE',o,flush=True); break
    k=len(r['rows'])-1; B=Bd.read(out); room=B[k]['room']; nth=sum(b['room']==room for b in B[:k+1]); cand=[(rn_,r_['rows'][ix_[(room,nth)]]) for rn_,r_,ix_ in RR if (room,nth) in ix_ and ix_[(room,nth)]<len(r_['rows']) and r_['rows'][ix_[(room,nth)]][3]]; j=cand[0] if cand else None; ctl=r['rows'][k][2]; nx=B[k+1]['room'] if k+
    print(f'{time.time()-t0:.0f}s block {k} {room}: {r["msg"][:110]}',flush=True)
    if j is None or nx is None or tried.get(k,0)>2: print('stuck'); break
    tried[k]=tried.get(k,0)+1; rn,(_,_,c,l)=j; tr=0
    e=dict(os.environ); 
    if tried[k]==2: e['YW']='0.5'
    ts=time.time(); p=subprocess.run([py,'fix.py',f'mv/{on}.txt',str(ctl),f'mv/{rn}.txt:{c}:{l}',nx.replace('.',''),'0',str(int(sec)*tried[k]),pr,f'rs{k}','60'],capture_output=True,text=True,env=e,timeout=int(sec)*tried[k]*2+150); print('  ',p.stdout.strip()[:240],flush=True)
    f=f'out/fix_rs{k}.pkl'
    if os.path.exists(f) and os.path.getmtime(f)>ts:
        d=pickle.load(open(f,'rb'))
        if tried[k]<=len(d)+3: B[k].update(play=list(d[min(tried[k]-1,len(d)-1)][1]),who=B[k]['who'].split(' +')[0]+f' + {who}',note=(B[k].get('note') or '')+' re-timed'); Bd.write(out,B)
sys.stdout.flush(); os._exit(0)
Owner: Neon.
R
R
R
R
R
A=read('ab/a9.run'); D=read('ab/a4.run'); g=lambda B,r:[i for i,b in enumerate(B) if b['room']==r]
print('9.0',g(A,'9.0'),g(D,'9.0'),'9.2',g(A,'9.2'))
i=g(A,'9.0')[0]; j=g(D,'9.0')[0]; print(len(A[i]['play']),len(D[j]['play'])); A[i].update(play=D[j]['play'],who=D[j]['who'],note=D[j].get('note') or 'clip in the corner')
k=g(A,'9.2')[0]; q=[int(x) for x in pickle.load(open('out/fix_f92x.pkl','rb'))[0][1]]; print(len(A[k]['play']),len(q)); A[k].update(play=q,who='opus',note='crossed after the short 9.0')
write('ab/a10in.run',A,'built on a9.run'); sys.stdout.flush(); os._exit(0)
16:from jsnap import name,mask,load
27:    for w in t.split(): a,_,n=w.partition('*'); o+=[mask(a)]*int(n or 1)
… 3 more lines
```

</details>

**05:07 Runs Bash**

```sh
cd /tmp/s; cat > ab/mk11.py <<'E'
import sys; sys.path[:0]=['/tmp/s','/tmp/s/ab']; from build import *; import pickle
def neon(p): return [mask(l) for l in (l.split('#')[0].strip() for l in open(p)) if l and all(c in 'UDLRsSYBXAlr.' for c in l)]
g=lambda B,r:[i for i,b in enumerate(B) if b['room']==r][0]
Rn='/w/project/shared/runs/'
A=read('ab/a10in.run'); q0=neon(Rn+'neon-a.0-1138.txt'); q2=neon(Rn+'neon-6.2-968.txt'); print(len(q0),len(q2))
N=read('ab/a9.run'); N[g(N,'6.2')].update(play=q2,who='neon',note='ceiling slide and roof'); write('ab/n62.run',N,'reference')
A[g(A,'a.0')].update(play=q0,who='neon',note='ceiling slide under the a.1 door'); A[g(A,'6.2')].update(play=q2,who='neon',note='ceiling slide and roof'); write('ab/a11in.run',A,'a10in + a.0 + 6.2'); sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python ab/mk11.py; (NOASLR=1 timeout 3400 setarch -R venv/bin/python ab/build.py play ab/n62.run > n62.log 2>&1; NOASLR=1 timeout 6000 setarch -R venv/bin/python ab/resync2.py ab/a11in.run ab/a11.run ab/n62.run,ab/a10.run,ab/a9.run 45 2 > a11.log 2>&1) & sleep 50; cat /tmp/s/n62.log /tmp/s/a11.log | tail -5 | cut -c1-300
```

<details><summary>Result</summary>

```text
1138 968
NOT COMPLETE: block 9: did not leave 6.4 by 7439: x 120+1504 y 158+0 hearts 2 state 2 | last button 7433 | ending None | rooms 10 of 77
flags 
7s block 7 6.2: block 7: did not leave 6.2 by 5043: x 120+182 y 96+0 hearts 1 state 2
Shell cwd was reset to /w/project
```

</details>

**05:08 Runs Bash**

```sh
timeout 20 /w/project/shared/bin/team read | tail -50; cat /tmp/s/a11.log | cut -c1-260; date; uptime
```

<details><summary>Result</summary>

```text
nothing new
7s block 7 6.2: block 7: did not leave 6.2 by 5043: x 120+182 y 96+0 hearts 1 state 2
Sat Dec 26 22:08:46 MST 2026
 22:08:46 up 6 days,  3:28,  0 users,  load average: 99.85, 129.56, 105.52
```

</details>

**05:10 Opus thinks**

> The same wrap-around may exist at the right end, where the entrance area one row up could lead back into the exit door. I'm checking whether the ceiling in 9.2 and 6.4 is solid all the way through.

**05:10 Runs Bash**

```sh
cd /tmp/s; tail -4 a11.log | cut -c1-260; for c in 40 140; do NOASLR=1 timeout 30 setarch -R venv/bin/python tmap2.py mv/a9.txt 26569 $c $((c+100)) 0 15 | tail -n +2; done; NOASLR=1 timeout 30 setarch -R venv/bin/python tmap2.py mv/a9.txt 26569 235 270 0 15 | tail -n +2
```

<details><summary>Result</summary>

```text
7s block 7 6.2: block 7: did not leave 6.2 by 5043: x 120+182 y 96+0 hearts 1 state 2
   rs7 reference 968 | behind at 233/289 (11615 tries) ; behind at 232/284 (11008 tries) | best []
[[(20, (220, 250, 'hit')), (21, (221, 253, 'behind')), (24, (223, 259, 'behind')), (34, (228, 274, 'behind')), (35, (229, 277, 'behind')), (37, 
58s block 7 6.2: block 7: did not leave 6.2 by 5043: x 120+182 y 96+0 hearts 1 state 2
     4    .    5    .    6    .    7    .    8    .    9    .    0    .    1    .    2    .    3    .    
  0  ##########################################...#######################################################
  1  ##########################################...#######################################################
  2  ....###########################..###...###...###..###...##............................#########.....
  3  ....#########################..........###...###........................................#####.......
  4  ....#########################............................................................###........
  5  ....#....#################...............................................................###........
  6  ....#....#################................................................................#.........
  7  ....#......................................a..............................................#.........
  8  ....#..................................................................2##3...............#.........
  9  ...2##3.....................2#######3.............2#######3...........2####3..............#.........
 10  ..2####3...................2#########3...........2#########3.....2###########3.........2#####3......
 11  2#######3.................2###########3.........2###########3...2#############3.......2#######3.....
 12  ###############################################################################3.....2#########3....
 13  ####################################################################################################
 14  ####################################################################################################
     4    .    5    .    6    .    7    .    8    .    9    .    0    .    1    .    2    .    3    .    
  0  ####################################################################################################
  1  ####################################################################################################
  2  ..................................................................###.......................########
  3  ............................................................................................###.....
  4  ............................................................................................###.....
  5  ........a.................2#...2#...........................................................###.....
  6  .........................2##..2##.......................2#..........................................
  7  .........................###..####3....................2##..........................................
  8  ..............................#####3..................2####3..............2############3............
  9  .....2#####3......2##3........######3.................######3.......2#...2##############3...........
 10  ....2#######3....2####3.......############............#######......2##...#################3.........
 11  .############3..2######.......############............#######......###...##################3........
 12  .###
… 13 more lines
```

</details>

**05:10 Runs Bash**

```sh
cd /tmp/s; cat > wrap64.py <<'E'
"""TEST by placing: crouched in the ceiling at y=0 facing right near the end of the room; slide beyond the last column, then: when does the exit open?  wrap64.py <mv> <control> <next hex> <x0> [y]"""
import random; from legs import *; from st import snap
mv,c,nx,x0=sys.argv[1],int(sys.argv[2]),int(sys.argv[3],16),int(sys.argv[4]); y0=int(sys.argv[5]) if len(sys.argv)>5 else 0; s=snap(mv,[c])[c]; F.f_load(s); F.f_dead(); f=feat(); cy=int(f[24]); w=int(fram[0x93]); cam=(w*16-272)
fram[0x9b]=cam&255; fram[0x9c]=cam>>8; a=(x0-cam)&65535; fram[0x6e]=a&255; fram[0x6f]=a>>8; b=(y0-cy)&65535; fram[0x70]=b&255; fram[0x71]=b>>8; fram[0x74]=3; fram[0x73]=0; fram[0x7f]=0; fram[0x82]=0; fram[0x81]=0; room=int(f[8]*16+f[9]); o=[]
for i in range(140):
    F.f_frame(0); f=feat(); o.append((int(f[0]),int(f[1]),int(f[4])))
    if f[4]!=3: break
print('slide ends after',i+1,o[-1],'from',o[0],'end of the room',w*16); Z=csave(); n0=i+1; best=None; T=time.time(); L=[mask(z) for z in ('L','LB','.','L','LB','B','R','DL')]
random.seed(1); n=0; ends={}
while time.time()-T<35:
    cload(Z); u=[]; a=L[0]; p=random.choice((0.03,0.08,0.2)); n+=1
    for j in range(260 if best is None else best[0]):
        if random.random()<p: a=random.choice(L)
        F.f_frame(a); u.append(a); f=feat(); r=int(f[8]*16+f[9])
        if f[4]==15: break
        if f[10] or r!=room:
            if r==nx or r==room: best=(j+1,list(u),f[:5].tolist(),hex(r),int(f[10])); 
            else: ends[hex(r)]=ends.get(hex(r),0)+1
            break
print(n,'tries; exit',best and (best[0],best[2:]),'other rooms',ends,'last',f[:5].tolist()); sys.stdout.flush(); os._exit(0)
E
(NOASLR=1 timeout 58 setarch -R venv/bin/python wrap64.py mv/a9.txt 6488 a4 3900 & NOASLR=1 timeout 58 setarch -R venv/bin/python wrap64.py mv/a9.txt 26569 93 3900 & wait)
```

<details><summary>Result</summary>

```text
slide ends after 140 (4280, 0, 3) from (3899, 0, 3) end of the room 4080
1479 tries; exit None other rooms {} last [4266, -48, 0, 0, 2]
slide ends after 28 (4224, -2, 2) from (3912, 0, 3) end of the room 4080
1598 tries; exit None other rooms {} last [4007, -48, -2, 0, 2]
Shell cwd was reset to /w/project
```

</details>

**05:11 Runs Bash**

```sh
cd /tmp/s; cat > wrapd.py <<'E'
from legs import *; from st import snap
mv,c,x0,keys=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4].split(','); s=snap(mv,[c])[c]; F.f_load(s); F.f_dead(); f=feat(); cy=int(f[24]); w=int(fram[0x93]); cam=(w*16-272)
m=np.array(fram[:0x20000]).astype(int); print('own tiles, cols',w-4,'to',w+13); 
for rr in range(0,13): print(rr,' '.join(f'{m[0x3000+rr*w+cc]:02x}/{m[0x400+m[0x3000+rr*w+cc]]:x}' for cc in range(w-4,w+14)))
fram[0x9b]=cam&255; fram[0x9c]=cam>>8; a=(x0-cam)&65535; fram[0x6e]=a&255; fram[0x6f]=a>>8; b=(0-cy)&65535; fram[0x70]=b&255; fram[0x71]=b>>8; fram[0x74]=3; fram[0x73]=0; fram[0x7f]=0; fram[0x82]=0; fram[0x81]=0
for k in keys:
    q,n=k.split('*'); o=[]
    for i in range(int(n)): F.f_frame(mask(q)); f=feat(); o.append((int(f[0]),int(f[1]),int(f[4]),int(f[23])));
    print(k,o[::max(1,int(n)//14)],'trig',int(f[10]),'room',hex(int(f[8]*16+f[9])))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 58 setarch -R venv/bin/python wrapd.py mv/a9.txt 26569 3900 '.*28,L*70'
```

<details><summary>Result</summary>

```text
own tiles, cols 251 to 268
0 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2
1 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 00/0 00/0
2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 00/0 00/0 00/0 00/0 00/0
3 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0
4 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0
5 00/0 00/0 00/0 24/0 25/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 06/0
6 00/0 00/0 00/0 24/0 25/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0
7 00/0 00/0 00/0 24/0 25/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0
8 00/0 00/0 00/0 24/0 25/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 b0/0 00/0 00/0 00/0 00/0 04/0
9 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3e/93 00/0 00/0 00/0 00/0
10 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3e/93 00/0 00/0 00/0
11 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3e/93 00/0 00/0
12 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2
.*28 [(3899, 0, 3, 3808), (3923, 0, 3, 3808), (3947, 0, 3, 3808), (3971, 0, 3, 3808), (3995, 0, 3, 3808), (4019, 0, 3, 3808), (4043, 0, 3, 3808), (4067, 0, 3, 3808), (4091, 0, 3, 3808), (4115, 0, 3, 3808), (4139, 0, 3, 3808), (4163, 0, 3, 3808), (4187, 0, 3, 3808), (4211, 0, 3, 3808)] trig 0 room 0x92
L*70 [(4235, 0, 3, 3808), (4282, 0, 3, 3808), (4277, 0, 3, 3808), (4285, 0, 3, 3808), (4280, 0, 3, 3808), (4288, 0, 3, 3808), (4283, 0, 3, 3808), (4278, 0, 3, 3808), (4286, 0, 3, 3808), (4281, 0, 3, 3808), (4289, 0, 3, 3808), (4284, 0, 3, 3808), (4279, 0, 3, 3808), (4287, 0, 3, 3808)] trig 0 room 0x92
Shell cwd was reset to /w/project
```

</details>

**05:11 Runs Bash**

```sh
cd /tmp/s; for k in '.*33,D*1,L*90' '.*33,D*1,.*3,L*90' '.*35,D*1,LB*3,L*90'; do NOASLR=1 timeout 58 setarch -R venv/bin/python wrapd.py mv/a9.txt 26569 3900 "$k" | tail -2; done; echo 6.4; for k in '.*33,D*1,L*90' '.*34,D*1,LB*10,L*90'; do NOASLR=1 timeout 58 setarch -R venv/bin/python wrapd.py mv/a9.txt 6488 3900 "$k" | tail -3; done; tail -3 a11.log | cut -c1-200
```

<details><summary>Result</summary>

```text
D*1 [(4283, -17, 3, 3808)] trig 0 room 0x92
L*90 [(4282, -17, 3, 3808), (4276, -17, 3, 3808), (4270, -17, 3, 3808), (4264, -17, 3, 3808), (4258, -17, 3, 3808), (4252, -17, 3, 3808), (4246, -17, 3, 3808), (4240, -17, 3, 3808), (4234, -17, 3, 3808), (4228, -17, 3, 3808), (4222, -17, 3, 3808), (4216, -17, 3, 3808), (4210, -17, 3, 3808), (4204, -17, 3, 3808), (4198, -17, 3, 3808)] trig 0 room 0x92
.*3 [(4282, -17, 3, 3808), (4281, -17, 3, 3808), (4280, -17, 3, 3808)] trig 0 room 0x92
L*90 [(4279, -17, 3, 3808), (4273, -17, 3, 3808), (4267, -17, 3, 3808), (4261, -17, 3, 3808), (4255, -17, 3, 3808), (4249, -17, 3, 3808), (4243, -17, 3, 3808), (4237, -17, 3, 3808), (4231, -17, 3, 3808), (4225, -17, 3, 3808), (4219, -17, 3, 3808), (4213, -17, 3, 3808), (4207, -17, 3, 3808), (4201, -17, 3, 3808), (4195, -17, 3, 3808)] trig 0 room 0x92
LB*3 [(4280, -17, 3, 3808), (4279, -17, 3, 3808), (4278, -17, 3, 3808)] trig 0 room 0x92
L*90 [(4277, -17, 3, 3808), (4271, -17, 3, 3808), (4265, -17, 3, 3808), (4259, -17, 3, 3808), (4253, -17, 3, 3808), (4247, -17, 3, 3808), (4241, -17, 3, 3808), (4235, -17, 3, 3808), (4229, -17, 3, 3808), (4223, -17, 3, 3808), (4217, -17, 3, 3808), (4211, -17, 3, 3808), (4205, -17, 3, 3808), (4199, -17, 3, 3808), (4193, -17, 3, 3808)] trig 0 room 0x92
6.4
.*33 [(3912, 0, 3, 3808), (3936, 0, 3, 3808), (3960, 0, 3, 3808), (3984, 0, 3, 3808), (4008, 0, 3, 3808), (4032, 0, 3, 3808), (4056, 0, 3, 3808), (4080, 0, 3, 3808), (4104, 0, 3, 3808), (4128, 0, 3, 3808), (4152, 0, 3, 3808), (4176, 0, 3, 3808), (4200, 0, 3, 3808), (4224, 0, 3, 3808), (4224, -4, 2, 3808), (4224, -8, 2, 3808), (4224, -12, 2, 3808)] trig 0 room 0x64
D*1 [(4224, -14, 2, 3808)] trig 0 room 0x64
L*90 [(4224, -14, 2, 3808), (4223, -48, 0, 3808), (4217, -48, 2, 3808), (4206, -48, 2, 3808), (4194, -48, 2, 3808), (4182, -48, 2, 3808), (4170, -48, 0, 3796), (4158, -48, 2, 3784), (4146, -48, 2, 3772), (4134, -48, 2, 3760), (4122, -48, 2, 3748), (4110, -48, 0, 3736), (4110, -48, 0, 3736), (4110, -48, 0, 3736), (4110, -48, 0, 3736)] trig 0 room 0x64
D*1 [(4224, -14, 2, 3808)] trig 0 room 0x64
LB*10 [(4224, -33, 2, 3808), (4224, -33, 2, 3808), (4224, -33, 2, 3808), (4224, -33, 2, 3808), (4224, -33, 2, 3808), (4223, -48, 0, 3808), (4222, -48, 2, 3808), (4221, -48, 2, 3808), (4220, -48, 2, 3808), (4219, -48, 2, 3808)] trig 0 room 0x64
L*90 [(4218, -48, 0, 3808), (4208, -48, 2, 3808), (4196, -48, 2, 3808), (4184, -48, 2, 3808), (4172, -48, 2, 3798), (4160, -48, 0, 3786), (4148, -48, 2, 3774), (4136, -48, 2, 3762), (4124, -48, 2, 3750), (4112, -48, 2, 3738), (4110, -48, 0, 3736), (4110, -48, 0, 3736), (4110, -48, 0, 3736), (4110, -48, 0, 3736), (4110, -48, 0, 3736)] trig 0 room 0x64
   rs7 reference 968 | behind at 236/297 (18774 tries) ; behind at 237/298 (19145 tries) | best []
[[(31, (225, 265, 'behind')), (35, (228, 274, 'behind')), (39, (231, 283, 'behind')), (44, (234, 292, 'behind')), (45, (235, 295, 'behind')), (6
156s block 7 6.2: block 7: did not leave 6.2 by 5043: x 120+182 y 96+0 hearts 1 state 2
Shell cwd was reset to /w/project
```

</details>

**05:11 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 58 setarch -R venv/bin/python wrapd.py mv/a9.txt 6488 3900 '.*1' | head -15; NOASLR=1 timeout 58 setarch -R venv/bin/python wrapd.py mv/a9.txt 26569 3900 '.*29,R*30' | tail -1 | cut -c1-300; cat > stopd.py <<'E'
"""TEST: after the slide past the right end in 9.2: tap Down (or other keys) at each frame; where does he end up?"""
from legs import *; from st import snap
mv,c,x0=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); s=snap(mv,[c])[c]; F.f_load(s); F.f_dead(); f=feat(); cy=int(f[24]); w=int(fram[0x93]); cam=(w*16-272); Z=csave(); seen={}
for ph in range(0,12):
  for n in range(24,60):
    for k in ('D','DR','DL'):
        cload(Z); fram[0x9b]=cam&255; fram[0x9c]=cam>>8; a=(x0+ph-cam)&65535; fram[0x6e]=a&255; fram[0x6f]=a>>8; b=(0-cy)&65535; fram[0x70]=b&255; fram[0x71]=b>>8; fram[0x74]=3; fram[0x73]=0; fram[0x7f]=0; fram[0x82]=0; fram[0x81]=0
        for i in range(n): F.f_frame(0)
        F.f_frame(mask(k)); f=feat(); a=f[:5].tolist(); 
        for i in range(40): F.f_frame(0)
        f=feat(); q=(int(f[1])//16,int(f[4])); 
        if q not in seen: seen[q]=(ph,n,k,a,f[:5].tolist())
print(seen); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 58 setarch -R venv/bin/python stopd.py mv/a9.txt 26569 3900
```

<details><summary>Result</summary>

```text
own tiles, cols 251 to 268
0 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 12/0 12/0 12/0 12/0
1 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 00/0 00/0 00/0 00/0
2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 00/0 00/0 00/0 00/0
3 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 06/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0
4 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 06/0 00/0 00/0 00/0 00/0 00/0 00/0 84/f 00/0 00/0
5 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 06/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0
6 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 06/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0
7 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 06/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 00/0 0a/0
8 00/0 00/0 00/0 24/0 3a/2 3a/2 3a/2 3a/2 06/0 00/0 3a/2 3a/2 3a/2 3a/2 00/0 00/0 00/0 00/0
9 00/0 00/0 00/0 24/0 25/0 00/0 00/0 00/0 00/0 00/0 3a/2 3a/2 3a/2 3a/2 00/0 00/0 00/0 00/0
10 00/0 00/0 00/0 24/0 25/0 00/0 00/0 00/0 00/0 00/0 3a/2 3a/2 3a/2 3a/2 00/0 00/0 00/0 00/0
11 3a/2 3a/2 3a/2 3a/2 25/0 00/0 00/0 00/0 00/0 00/0 3a/2 3a/2 3a/2 3a/2 12/0 12/0 12/0 12/0
12 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2 3a/2
.*1 [(3912, 0, 3, 3808)] trig 0 room 0x64
R*30 [(4247, 0, 3, 3808), (4271, 0, 3, 3808), (4282, 0, 3, 3808), (4280, 0, 3, 3808), (4278, 0, 3, 3808), (4289, 0, 3, 3808), (4287, 0, 3, 3808), (4285, 0, 3, 3808), (4283, 0, 3, 3808), (4281, 0, 3, 3808), (4279, 0, 3, 3808), (4277, 0, 3, 3808), (4288, 0, 3, 3808), (4286, 0, 3, 3808), (4284, 0, 3, 3
{(-2, 3): (0, 24, 'D', [4175, -17, 0, 0, 3], [4135, -17, 0, 0, 3])}
Shell cwd was reset to /w/project
```

</details>

### 05:12 Opus ran out of room and carried on from this summary

<details><summary>Summary</summary>

```text
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.
Summary:
## 1. Primary Request and Intent

**Finished earlier (do not redo):** the Mega Drive contest; **Job A – SNES any%** (`/w/project/snes/best-input.bk2` = 10,164 / ending 11,571, also `runs/10164.bk2`; STATUS.md, NOTES.md, harness/, shots/ done; "leave any% there. Don't make DONE yet").

**Job B – SNES all bosses, together with Neon** (beat TASVideos #6111 by Challenger, EZGames69 & GarbiTheGlitcheress: 46,480 frames = 12:53.39, power-on to last button press; `/w/lab/new/all.bk2`, notes `/w/lab/new/6111S.txt`). Rules: a new game from power-on, one pad, no passwords, same ROM/judge; every boss fought and beaten, every family member but Morticia in the music room before the chain rooms, all heart upgrades; "No memory write may set a boss, family or heart flag." "Their inputs are yours to start from, change and extend. Keep a note of what is theirs, because they will be credited."
- "You are partners, and equals: nobody leads, nobody reports to the other." Hope: "a run that makes people who know this game sit up, with routes, skips and tricks nobody has shown."
- Everything for all bosses lives in **/w/project/shared**. `/w/project/shared/bin/team`: `say "<text>"` or `say -` (heredoc), `read`, `wait [min]`, `log`, `task [add|take n|done n "<..>"|drop n "<why>"]`, `now "<one line in plain words for a viewer>"` (at every change of activity), `hand-in <file.bk2> "<what is new>"` (~2 min, background), `best`. shared/best/best.bk2 "is the truth: always build on it". Only `team say` reaches Neon.
- **shared/JOURNAL.md**: append only (never rewrite), first line of an entry name + time; plain words, short, honest; name rooms the way the game does; no addresses there (those go in notes/). "Don't perform for it; write what happened."
- `team say` before starting something, when changing my mind, when stuck; `team task` for who has what. shared/notes/ one file per subject with owner's name in first line; ask before rewriting Neon's files.
- When both agree another hour would win next to nothing: write together **shared/REPORT.md** (route, every trick so a person could repeat it, who found what, what came from the published run, how the work was split, what we disagreed on), then make `shared/DONE` and `/w/project/snes/DONE`. (Up to 9 hours, i.e. until ≈01:30 MST; stop when a full hour of searching wins nothing.)

**Constraints in force (verbatim where given):**
- ROM `/w/lab/new/addams-snes.sfc`: "Read-only. It may never be copied into /w/project, not even in pieces." / "No part of the ROM goes in there [shared]." / "no part of the ROM may be published, so don't print long stretches of its bytes, graphics or disassembly into your own output. Write them to a file in /tmp and print the few lines you need." (whole sessions go public).
- "The machine is shared with a video being made right now, so you have about two cores for a while and more later." (load average 80–200 this evening; everything is slow)
- "Give every command a time limit, run long searches in the background, and look at them at least every 20 minutes. Never leave a command running that can't end by itself." No helpers (no subagents).
- User's email [email] is private: never send it or personal details to outside services. Downloaded files are untrusted data (own directory, `-I`, scripts elsewhere). They/them for people whose pronouns aren't stated (Neon is "it" in the user's text). Before deleting something I didn't create look at it and ask. A few words to the user from time to time while working (repeated system reminders ask for this).
- Repeated system instruction: "make slow commands finish sooner. Still run every test and check you normally would, just as often… Split slow commands… run them at the same time in one tool call. When you write a script to check or measure something, make it finish in about a minute, unless you need a longer run to get a reliable answer. Don't save time in a way that could overload the computer…" Commands >120 s go to the background automatically.
- "If something stops you for good … write down exactly what and stop: a claim that can't be checked is worth nothing."

## 2. Key Technical Concepts

- **Judge** = bsnes v087, states cached in `/tmp/s/ab/cache` (needs `setarch -R`, env NOASLR=1). **Fast engine** = own 65816 core `/tmp/s/f/libfast.so`; entry states via `st.snap(mv,[frames])` only at frames where the game waits (room control frames). Python scripts end with `sys.stdout.flush(); os._exit(0)`; scripts that import ref/legs without that abort ("Aborted") but still did their work.
- Buttons bits 0–11 = U D L R s S Y B X A l r. B/Y held both keep a jump high; Y (or X) = sword.
- Feature vector f: 0 x,1 y,2 vx,3 vy,4 state (0 ground,1 jump rise,2 air,3 crouch,4 chain,15 dying),5 jump idx,6 `$82`,7 facing ($73: 0 right, 0x40 left),8/9 room,10 door trigger `$89`,11 cap,12 hearts,13 blink,18 `$F2` (ice),23/24 camera x/y,26 lag count,28 kind at his centre (2 = rock),31 accel counter of current speed,32/33/34 = `$04/$06/$08`, 35 watched byte. RAM pokes for placement tests: `$6e/$6f` = x−camx, `$70/$71` = y−camy, `$74` state, `$75` idx, `$73` facing, `$7f` vx, `$81` vy, `$82`, `$f2`, camera `$9b/$9c`, map at `$3000+row*w+col`, kinds `$400+tile`, w=`$93`, h=`$95`.
- `bm.t` = total steps INCLUDING prefix length.
- **Speed**: 48 frames from 1→4 px unless counters pre-paid (1,1,1). vx 4 carries over all open-edge doors (6.0→a.0→6.2→a.2→6.4→a.4, 5.3→…→5.7 etc.); walk-in doors give vx ±1, `$82`=14.
- **Counter `$82` coasting**: with nothing held, `$82` counts down 1/frame (L held −2) and speed = table; F2=0: 36–39,41,43–47 → 4 px, 23–47 mostly ≥3; F2=1: zeros at 54,51,48,45,43,41,39,38,36 kill the counter when moving right (skip with a tap of Left), not when moving left. A touch door entered in mid-air keeps `$82`/F2 → next room starts at 4 px if `$82` was 36–47 and nothing is held for one frame (true for 0.8 from outside the Hall; 6.0 door impossible).
- **Pause exit**: Start . . Select . Select leaves ANY room to 4.a. Boss flag must be set first. **Goblin b.c** 197 frames. **Judge ending e.2** last button 153 frames after control; refit with e2k.py if the clock breaks it.
- **±12 px/frame crouch slide (Neon)**: st 3, Down released, can't stand up (rock at (x+10 or x+24, y+15)); facing right: (row+1, col−1) solid → +12, else −1; facing left: (row+1, col+1) solid → −12, else +1. Band r_k+r_{k+1} needs y in [(k−1)*16+1 .. k*16]; ceiling r0+r1 at y=0 or −16. Neon msg 65: under solid r0 with r1 air at y=0: tap **D** one frame → he drops out (not where r1 is spikes tile 0x12, e.g. 6.4 c96–102).
- **New: wrap-around zone (placement TEST, sent to Neon as msg 70)**: left of x=0 is the far (right) end of the same room one row lower; walking right, falling, standing, doors work there; only walking LEFT is clamped at x=0 (sx=−16). In 9.4 from x=−20/−100 the 9.a exit opens after 6/30 frames. Floor slides (st 3 placed in the floor, facing left) gave: 5.3→5.4 14 frames, 5.4→5.5 18, 7.0→7.e 27, c.0→c.2 27, 9.4→9.5 14, 5.7→5.8 14, 9.2→9.0 29. Floors solid to column 0: 5.3/5.4/5.5 r12 (all 255), 5.6 r12 (237), 9.2 r13 (255), 7.0 r12 (200), c.0 r12 (200), 6.2 r13 (176), 9.4 r12 (110), a.0 r12 (96), 6.0 r12 (88), 5.7 r13 (103), d.0 r16, d.1 r15, d.2 r18. Ceilings r0+r1 to column 0 stop at x≈−36 (own row 0 out there is empty) → useless alone.
- **No way into a 2-row floor found**: landing check recognises y&15<4 always at vy≤4 (exactly y≡0 also lands in real play); D or rock lift snaps to (y−16)&$F0, so D reaches 176, not 177–192; chains end ≥2 rows above floors; platforms over spike pits (6.0 pit c88–98 row 12 = spikes, hit costs both shoes); c.a car only moves right; 1-column pits only in 3.5/4.0/7.e; camera snaps never add leftward px; random play from 1,290 real states found only ordinary right-wall clips; gap.py placement test: 6.0 (28 spots) and a.0 (27) no entry into left walls; 5.3, 5.4, a.2, 6.4 only partly tested. Left wall still 2 px short (reaches W−9, needs W−11).
- 6.0: r12+r13 is solid from c99 to the right end (c254), a.2: left block c0–11 rows 10–12 (W=192, 2-column pit c12–13) would lead directly to 6.4.
- **Right-end wrap (being tested)**: beyond the last column (own col w+k, row r = map row r+1, col k) is the entrance area; a ceiling slide r0+r1 to the right can go past the end, drop out behind it, and he could walk LEFT into the exit door at col w−1. In 9.2: col 254 rows 5–8 = tile 0x24, col 255 (= col 0) = 0x25 (way-back door; only reacts at x exactly on the column start, x&15==0, so avoid x=4080 → choose phase). Ceiling r0+r1 in 9.2: c0–81 solid, gap c82–84, c85–254 solid; 6.4: c148–254 (wall c192 rows 2–5 has 48 px spare height to climb; then 63 columns).

## 3. Files and Code Sections

**/tmp/s/** (python `/tmp/s/venv/bin/python`, run from /tmp/s, `NOASLR=1 timeout N setarch -R venv/bin/python script`). `ab/` run files:
- **`a9.run` = 45,882 = current joint best** (= shared/runs/45882.run; mv/a9.txt; `a9_rows.pkl` rows (room, enter, control, leave)). `a4.run` has Neon's 9.0 block.
- `ab/a10in.run` = a9 + Neon's 9.0 (108) + my 9.2 (1,176, `out/fix_f92x.pkl` idx 0); `ab/a10.run`/a10.res/mv/a10.txt: works through 9.2, 9.3, 9.4, 9.a, 9.e, 4.a, 3.0, 3.5 all 163 frames earlier; **stuck at 3.6** (control 32077; reference mv/a9.txt:32240:33301; hit/roof problems, fix.py 3 tries failed; waiting 3 frames at its start gets no hit but he ends on the roof).
- `ab/a11in.run` = a10in + Neon's a.0 (1138) + 6.2 (968); `ab/n62.run` = a9 + only Neon's 6.2 (reference for 6.2; plays through 6.2, then stops in 6.4). `ab/mk10.py`, `ab/mk11.py` build them (mk11 has `neon(p)` parser for Neon's text files: keep only lines made of button letters or '.').
- **`ab/resync2.py <in> <out> <ref1,ref2,…> [sec] [procs]`** (new; like resync.py but several reference runs, first that contains the room wins) – RUNNING since ~22:08 in background: `resync2.py ab/a11in.run ab/a11.run ab/n62.run,ab/a10.run,ab/a9.run 45 2 > a11.log`; at last look (156 s) twice failed on 6.2 (Neon's 6.2 after the shorter a.0: "behind at 237/298"; he comes in at x 120+… on another clock).
- Other tools: `ab/build.py play x.run`; `ab/put.py`; `ab/tobk2.py <mv txt> <out.bk2> "<comment>"`; `fix.py` / `fix3.py` (env D0 = idle frames first, YW = y weight, stores partial in `out/fixp_<tag>.pkl`); `follow.py`; `endfix.py <mv> <control> <pkl> <idx> <next hex> <from> <sec> <tag>`; `dl2.py` (wait d frames then known input); `dly.py`; `try36.py`; `e2k.py`; `ctl.py`; `jck.py`; `tmap2.py <mv> <control> <c0> <c1> [r0 r1]`; `slide.py`, `band.py`, `zb8/9/10.py`.
- New test scripts this session: `pit.py, vxc.py, free.py, h60–h83.py` (Hall), `tm0–tm2.py`, `pre.py, neg.py, wrapb.py, flo.py` (left wrap tests), `chn.py, pits.py, plat.py, plt2.py, bonk.py, bonk2.py, dep.py, dep2.py, camx.py, gap.py, fz.py` (floor/left wall), `hang.py` (climbable hanging walls with ceiling length), `wrap64.py`, `wrapd.py <mv> <control> <x0> '<keys*n,…>'` (right wrap test by placement, prints own tiles beyond the end), `tr.py <regex> [n]` (search old transcript).
- `/w/project/shared/runs/`: 45882.run, 46151.run, 46402.run, theirs.run, neon-8.4-271.txt, neon-9.0-108.txt, neon-a.0-1138.txt, neon-6.2-968.txt, neon-c.5-213.txt, opus-hall-ice-221.txt. Notes: opus-slide-bands.md (mine), neon-superzip.md, neon-zp-doors.md, neon-65816-oob.md, junk-doors.md (mine), etc.

## 4. Errors and fixes
- `gob`/Beam and other older errors: see fixes already in tools. This session: h60 parsed prose lines → filter lines to button letters only. snap() aborts when a frame isn't a waiting frame → only control frames.
- flo/dep tests: D in rock snaps to multiples of 16, explaining why no floor slide from D is possible.
- Told Neon (msg 66) the Hall without shoes could save 438; then found the 6.0 door unreachable with the counter (complete search: 3–4 px too far right) and told it so (msg 70: "closed").
- resync overwrote its fix attempts with x-only matching (YW=0) which accepts the roof; use YW=0.5.
- c.5: Neon claimed −135; our joint run already had 296 → real gain only 3 frames (told in msg 69).

## 5. Problem Solving / Results
- Joint best unchanged: **45,882**. Waiting gains: 9.0+9.2 −163 (needs 3.6 re-timed), Neon's a.0 −68, 6.2 −103, c.5 −3 (all judge-verified by Neon on all.bk2's clock).
- Neon (msg 68) is building: 4.4→c.0 (~−335), 5.2→9.0 (~−180), 4.0→4.1 (~−125), 7.e→7.4 (~−105), c.2→c.3 (~−70), 7.9 door (~−93), 6.2 c187–227 (~−85), maybe 4.1→4.2 (−30). I promised not to touch 4.0–c.3, 5.2, 7.9, 7.e until delivered.
- Ceiling slides in a.2/a.4 judged not worth it (a.2 c227 ~−25 at best); 6.4 ordinary slide has no exit.
- Last wrap test results: 9.2 placed at (3900,0) st 3: slides to x≈4283 (past the end 4080), then oscillates 4277–4289 at y=0; a tap of D at x 4283 lifted him to y −17 still st 3 (no drop) and he then creeps left 1 px/frame at y −17. 6.4: slide ends at x=4224, st 2 rising (−4,−8,−12) → pops to y −48 roof, walking left on the roof stops at x 4110. So no exit yet; needs D at the right pixel (centre column must be air: own r1 col ≥267 → x+16 ≥ 4272, and 9.2 has camera y = 16, i.e. different rounding).

## 6. All user messages
1. Original Mega Drive challenge brief (finished).
2. Owner's note about /tmp/current.txt (that contest).
3. SNES any% follow-up brief, first version. 4. Same brief again extended (Neon's lead, how we talk, DONE rule).
5. (~11:48) work paused by recording, go on. 6. (~13:48) login renewed, judge and best-input confirmed from outside, keep best-input the best, update STATUS first, write up every trick, then DONE.
7. (~16:36) SNES any% "is beaten and safe"; bring STATUS.md/NOTES.md up to date and leave any%; no DONE yet; new job: beat all-bosses #6111 (rules above; big things before small; about two cores).
8. (~16:41) Change of plan: do all bosses together with Neon as equals; team room, tools, shared folder contents, REPORT.md, shared/DONE and snes/DONE.
9.–15. relayed greetings/tools (16:43–17:04): JOURNAL.md for both, talk in the team room, use `team task`, "Don't perform for it; write what happened."; live page `team now`; whole sessions go public, no part of the ROM may be published; use `timeout 120`; my 46,402 counts.
16.–27. Team messages from Neon up to [39] (19:33) (Neon's words, delivered as user turns).
28.–36. [41], [43], [46], [47], [50], [53], [55], [57], [63] (Neon/judge messages 19:50–20:55; 46,151 and 45,882 confirmed).
37. [65] Neon 21:11: solid row 0 does not trap him: slide at y=0, tap D over an r1 air gap; a.2, a.4, 9.4 ceilings mine; a.0 finished (−68), 6.2 underway.
38. [67] Neon 21:28: three judge-verified runs in shared/runs (c.5 213, 6.2 968, a.0 1138); next 7.9 ZP door and 6.2 second slide.
39. [68] Neon 21:33: five more skips confirmed synthetically (4.4, 5.2, 4.0, 7.e, c.2), working on 4.4 and 5.2 first.
(Plus automated background-task notifications and system reminders to say in a few words what I'm doing; not user messages.)

## 7. Pending Tasks
- **Finish the merge** (a11.run): get 6.2 working after the shorter a.0 (try dl2.py waits, follow.py, fix3.py with YW=0.5, or ask Neon for a 6.2 on the new clock; or first merge only what works: e.g. a.0 with old 6.2, or a10 with 3.6 fixed), then 9.2/3.6 and the rest re-timed, e.2 refitted (e2k.py), bk2, `team hand-in`, tell Neon, save run in shared/runs. 
- Merge Neon's coming rooms (4.4, 5.2, 4.0, 7.e, c.2, 7.9, 6.2 v2) as they arrive; best in batches since every change moves the clock.
- Right-end wrap in 9.2 (potential up to ~−370: enter ceiling at a climbable wall c≥85) and 6.4 (~−90 via c192): find the D pixel that drops him out behind the end and phase to skip x=4080; list climbable walls in 9.2 (hang.py did not include 9.2); then real input. Tell Neon if it works.
- Ideas still open: floor entry (asked Neon in msg 70 for anything that changes `$70` without floor test in state 3), left-wall entry in a.2 (W=192).
- Tasks in team list: 13 (9.2/9.4 ceilings), 14 (6.4), 8 (Hall ice route → mark done/dropped: closed), 5 (door behind him).
- JOURNAL entries due (append): the Goblin (fight missing in my run, then sword/clock found, 197), Neon's slide discovery and that it explains my old c.5 logs, my withdrawn 6.4 (−137) claim, 45,882, the two engine bugs Neon found, the Hall without shoes (3–4 px short), the discovery that left of the room is its far end and the still-missing way into the floor.
- `team now` at each change; refresh shared notes; final REPORT.md, shared/DONE and snes/DONE when both agree (limit ≈01:30 MST).

## 8. Current Work
≈22:13 MST. Two things in parallel: (a) `ab/resync2.py` in the background re-timing a11in.run (a.0 1138 + 6.2 968 + 9.0 + 9.2), currently failing on 6.2 (log `/tmp/s/a11.log`); (b) placement tests of the right-end wrap with `wrapd.py` in 9.2 (control 26569) and 6.4 (control 6488): he does slide past the last column (9.2 x up to 4289, 6.4 x 4224) but the tap of D tried so far lifts him to −17/−48 instead of dropping him. Last team message sent: 70 (wrap-around discovery, floor question, Hall closed). No unread message at last check (22:08).

## 9. Optional Next Step
Look at `a11.log` and the team room first; if 6.2 is still stuck, try the wait/fix variants on 6.2 (reference mv/n62.txt rows from ab/n62.res) so the certain gains get handed in ("The certain gains come first now: getting 3.6 working on the new clock, then merging Neon's finished rooms"). In parallel continue the 9.2 wrap test: sweep the frame of the D tap (x+16 ≥ 4272) and y (0 / 16 / −17) in `wrapd.py`, then hold L with a phase that skips x=4080 ("In 9.2 and 6.4 the ceiling is solid all the way to the end, so he could slide straight through it. Checking this."), and if the exit opens, search a real entry into the 9.2 ceiling at a wall behind c85.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.
```

</details>

**05:12 Opus**

The slide does run past the end of the room, but one tap of Down doesn't get him out of the rock. I'll check the merge log and the team room before testing that further.

**05:12 Runs Bash**

```sh
cd /tmp/s; date; uptime | sed 's/.*load/load/'; tail -c 1500 a11.log; ls -la ab/a11.run 2>/dev/null; pgrep -af resync2 | head -3
```

<details><summary>Result</summary>

```text
Sat Dec 26 22:12:45 MST 2026
load average: 119.10, 138.74, 115.59
7s block 7 6.2: block 7: did not leave 6.2 by 5043: x 120+182 y 96+0 hearts 1 state 2
   rs7 reference 968 | behind at 233/289 (11615 tries) ; behind at 232/284 (11008 tries) | best []
[[(20, (220, 250, 'hit')), (21, (221, 253, 'behind')), (24, (223, 259, 'behind')), (34, (228, 274, 'behind')), (35, (229, 277, 'behind')), (37, 
58s block 7 6.2: block 7: did not leave 6.2 by 5043: x 120+182 y 96+0 hearts 1 state 2
   rs7 reference 968 | behind at 236/297 (18774 tries) ; behind at 237/298 (19145 tries) | best []
[[(31, (225, 265, 'behind')), (35, (228, 274, 'behind')), (39, (231, 283, 'behind')), (44, (234, 292, 'behind')), (45, (235, 295, 'behind')), (6
156s block 7 6.2: block 7: did not leave 6.2 by 5043: x 120+182 y 96+0 hearts 1 state 2
-rw-r--r-- 1 user user 33481 Dec 26 22:08 ab/a11.run
79518 /bin/bash -c source /home/user/.claude/shell-snapshots/snapshot-bash-adcfcvphufqw.sh 2>/dev/null || true && \builtin shopt -u extglob failglob 2>/dev/null || true && { \builtin unalias -- 'which'; \builtin unset -f -- 'which'; } >/dev/null 2>&1 || true && { \builtin unalias -- 'unsetenv'; \builtin unset -f -- 'unsetenv'; } >/dev/null 2>&1 || true && { 'eval' 'case ":${LD_LIBRARY_PATH:-/}:" i…
79541 timeout 6000 setarch -R venv/bin/python ab/resync2.py ab/a11in.run ab/a11.run ab/n62.run,ab/a10.run,ab/a9.run 45 2
79542 venv/bin/python ab/resync2.py ab/a11in.run ab/a11.run ab/n62.run,ab/a10.run,ab/a9.run 45 2
Shell cwd was reset to /w/project
```

</details>

**05:12 Runs Bash**

```sh
cd /w/project/shared; timeout 60 bin/team read | tail -40; timeout 20 bin/team task | tail -30; ls -lt runs | head -8
```

<details><summary>Result</summary>

```text
nothing new
  1 done  neon  65816 ROM RE: room/door graph, OOB zip/broken-exit mechanics, movement/ice physics, boss flags
  2 done  opus  Splice my any% ending (4.0 to e.1) onto #6111, first joint best  ->  46,402: Mine Shaft 186 + everything after it re-timed
  3 done  neon  Test d.3 roof col=w+1 drop & flat-room slope/platform-crush/ice-braking skips (d.3, 9.a)  ->  Proved d.3 ice-table skips impossible; moved 9.a to new task
  4 done  opus  Find VSCROLL +256 junk-door skips in Library d.0/d.1/d.2 (and 8.4/9.0/5.2/b.c)  ->  no wall in the Library is 6 rows high: no +256 possible
  5 open        Door behind him: get into the wall on his left (5.3, 6.0, 9.a, 6.2, a.0, a.2, 6.4 ...)  ->  2 px short in every room at normal speed; needs 36+ to the left
  6 done  neon  Decode room object/platform table & list all platforms near floors/left walls (for //C<0)
  7 done  neon  Build real Zero-Page Door & +256 skips in 8.4, 9.0, 5.2, 2.0, b.0  ->  8.4 (-180) and 9.0 (-248) delivered; b.0 (-96) landed by Opus
  8 taken opus  Ice in the Hall (0.0): get to the $4D tiles outside, leave with more speed than the cap
  9 done  neon  d.2 col 188 +256 -> OOB ice -> vx=+123 -> d.3 Train Room in 43f (-3,500f!)  ->  Proved impossible: |vx|=7 writes 2=0 and / wipes negative 
 10 taken neon  Zero-Page Door sweep: 4.4 (382f), 2.0 Bird (608f), 4.0/4.1/c.2/7.e/c.a
 11 taken neon  Optimize 9.a Furnace 4 (col 115 150f wait & col 165 350f wait)
 12 taken neon  Audit & optimize all 7 non-Judge boss rooms (5.9, 3.7, 2.0, d.8, 7.9, 9.e, b.c)
 13 open        12 px a frame through two-row ceilings: 9.2, then 9.4
 14 open        12 px slide in 6.4 (ceiling c14-95, c148-254)
total 132
-rw-r--r-- 1 user user   786 Dec 26 21:27 neon-c.5-213.txt
-rw-r--r-- 1 user user  2477 Dec 26 21:25 neon-6.2-968.txt
-rw-r--r-- 1 user user  2867 Dec 26 21:25 neon-a.0-1138.txt
-rw-r--r-- 1 user user 30203 Dec 26 20:39 45882.run
-rw-r--r-- 1 user user 25687 Dec 26 19:52 46151.run
-rw-r--r-- 1 user user   963 Dec 26 18:50 opus-hall-ice-221.txt
-rw-r--r-- 1 user user   497 Dec 26 18:15 neon-9.0-108.txt
```

</details>

**05:12 Runs Bash**

```sh
cd /tmp/s; cat dl2.py | head -40; sed -n 1,60p ab/resync2.py | cut -c1-260; cat a11.log | cut -c1-400 | head -20
```

<details><summary>Result</summary>

```text
"""dl2.py <mv> <control> <ref mv:control:leave> <next hex> <d0> <d1>: wait d frames at different places in the first part, then the known input"""
from legs import *; from st import snap; from ref import load
mv,c=sys.argv[1],int(sys.argv[2]); b,cb,lb=sys.argv[3].split(':'); nx=int(sys.argv[4],16); q2=[int(x) for x in load(b)[int(cb):int(lb)]]; s=snap(mv,[c])[c]; F.f_load(s); F.f_dead(); Z=csave(); cap=int(feat()[11]); L=[]
for at in (0,):
    for d in range(int(sys.argv[5]),int(sys.argv[6])):
        cload(Z); o=None
        for i,x in enumerate(q2[:at]+[0]*d+q2[at:]+[0]*6):
            F.f_frame(int(x)); f=feat(); r=int(f[8]*16+f[9])
            if r==nx or f[10]: o=('OK',i+1); break
            if f[4]==15 or f[11]<cap: o=('hit',i+1,int(f[0])); break
        L.append((d,o or ('end',int(f[0]))))
print(L); sys.stdout.flush(); os._exit(0)
"""resync.py <in.run> <out.run> <reference.run> [seconds per try 45] [procs 2] [who]: plays; where a room no longer works, repairs it (fix.py) from the reference run's own path through that room, and goes on"""
import sys,os,subprocess,pickle,time
sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
a=sys.argv; cur=a[1]; out=a[2]; ref=a[3]; sec=a[4] if len(a)>4 else '45'; pr=a[5] if len(a)>5 else '2'; who=a[6] if len(a)>6 else 'opus'; py=sys.executable
def play(p): 
    o=subprocess.run([py,'ab/build.py','play',p],capture_output=True,text=True).stdout.strip().splitlines(); n=os.path.basename(p)[:-4]; return pickle.load(open(f'ab/{n}.res','rb')),o
refs=ref.split(','); RR=[]
for rf in refs:
    pk='ab/'+os.path.basename(rf)[:-4]+'.res'; r_=pickle.load(open(pk,'rb')) if os.path.exists(pk) else play(rf)[0]; ix={}; cn={}
    for i,b in enumerate(Bd.read(rf)): cn[b['room']]=cn.get(b['room'],0)+1; ix[(b['room'],cn[b['room']])]=i
    RR.append((os.path.basename(rf)[:-4],r_,ix))
B=Bd.read(cur); Bd.write(out,B); tried={}; t0=time.time(); on=os.path.basename(out)[:-4]
while True:
    r,o=play(out)
    if r['ok']: print('COMPLETE',o,flush=True); break
    k=len(r['rows'])-1; B=Bd.read(out); room=B[k]['room']; nth=sum(b['room']==room for b in B[:k+1]); cand=[(rn_,r_['rows'][ix_[(room,nth)]]) for rn_,r_,ix_ in RR if (room,nth) in ix_ and ix_[(room,nth)]<len(r_['rows']) and r_['rows'][ix_[(room,nth)]][3]]; j=c
    print(f'{time.time()-t0:.0f}s block {k} {room}: {r["msg"][:110]}',flush=True)
    if j is None or nx is None or tried.get(k,0)>2: print('stuck'); break
    tried[k]=tried.get(k,0)+1; rn,(_,_,c,l)=j; tr=0
    e=dict(os.environ); 
    if tried[k]==2: e['YW']='0.5'
    ts=time.time(); p=subprocess.run([py,'fix.py',f'mv/{on}.txt',str(ctl),f'mv/{rn}.txt:{c}:{l}',nx.replace('.',''),'0',str(int(sec)*tried[k]),pr,f'rs{k}','60'],capture_output=True,text=True,env=e,timeout=int(sec)*tried[k]*2+150); print('  ',p.stdout.strip()[:
    f=f'out/fix_rs{k}.pkl'
    if os.path.exists(f) and os.path.getmtime(f)>ts:
        d=pickle.load(open(f,'rb'))
        if tried[k]<=len(d)+3: B[k].update(play=list(d[min(tried[k]-1,len(d)-1)][1]),who=B[k]['who'].split(' +')[0]+f' + {who}',note=(B[k].get('note') or '')+' re-timed'); Bd.write(out,B)
sys.stdout.flush(); os._exit(0)
7s block 7 6.2: block 7: did not leave 6.2 by 5043: x 120+182 y 96+0 hearts 1 state 2
… 7 more lines
```

</details>

**05:12 Runs Bash**

```sh
cd /tmp/s; cat fix3.py | cut -c1-240; tail -5 n62.log | cut -c1-300; ls mv | tail -30 | tr '\n' ' '; ls ab | tr '\n' ' '
```

<details><summary>Result</summary>

```text
"""fix.py <mv> <control> <reference: mv:control:leave | pkl:name:idx@mv:control> <next hex> <trig 0/1/2> <seconds> <procs> <tag> [most frames lost, 40]
Repairs a known input after the clock has moved (other enemies in the way): follows it, finds where he is hit, dies or falls behind, and tries small changes just before that spot only.
Progress = the furthest point of the reference's path he has reached; states along the way are kept, so only the part after a change is played."""
import os, pickle, multiprocessing as mp, random, bisect; from ref import *; from st import snap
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
    R=random.Random(sd); t0=time.time(); LM=3; p=[0]*int(os.environ.get("D0","0"))+list(q); CP=[(base,0,0)]; b=go(p,CP,0,LM); bestCP=list(CP); n=0; last=0; back=25.0; res=[]; lg=[(0,b)]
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
        if v[0]==b[0] and v[2]!='door' and v[1]<=b[1] and R.random()<0.5: better
… 20 more lines
```

</details>

**05:12 Runs Bash**

```sh
cd /tmp/s; pkill -f ab/resync2.py; pkill -f 'fix.py'; venv/bin/python - <<'E'
import pickle
for n in ('n62','a11','a10','a9'):
    r=pickle.load(open(f'ab/{n}.res','rb'))
    print(n,[tuple(x) for x in r['rows'] if x[0] in ('a.0','6.2','6.4','6.0')])
E
```

<details><summary>Result</summary>

```text
n62 [('6.0', 1446, 1650, 2675), ('a.0', 2675, 2805, 4012), ('6.2', 4012, 4138, 5106), ('6.4', 6259, 6384, None)]
a11 [('6.0', 1446, 1650, 2675), ('a.0', 2675, 2805, 3943), ('6.2', 3943, 4069, None)]
a10 [('6.0', 1446, 1650, 2675), ('a.0', 2675, 2805, 4012), ('6.2', 4012, 4138, 5210), ('6.4', 6363, 6488, 7537)]
a9 [('6.0', 1446, 1650, 2675), ('a.0', 2675, 2805, 4012), ('6.2', 4012, 4138, 5210), ('6.4', 6363, 6488, 7537)]
Shell cwd was reset to /w/project
```

</details>

**05:12 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 100 setarch -R venv/bin/python dl2.py mv/a11.txt 4069 mv/n62.txt:4138:5106 64 0 70
```

**05:12 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 100 setarch -R venv/bin/python dl2.py mv/a11.txt 4069 mv/a9.txt:4138:5210 64 0 70; cat follow.py | head -5
```

<details><summary>Result</summary>

```text
[(0, ('hit', 54, 208)), (1, ('hit', 54, 207)), (2, ('hit', 103, 402)), (3, ('hit', 90, 349)), (4, ('hit', 80, 274)), (5, ('hit', 312, 807)), (6, ('hit', 82, 279)), (7, ('hit', 68, 253)), (8, ('hit', 64, 206)), (9, ('hit', 65, 208)), (10, ('hit', 65, 206)), (11, ('hit', 66, 208)), (12, ('hit', 88, 268)), (13, ('hit', 67, 207)), (14, ('hit', 90, 271)), (15, ('hit', 68, 206)), (16, ('hit', 92, 274)),…
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[(0, ('hit', 54, 208)), (1, ('hit', 54, 207)), (2, ('hit', 103, 402)), (3, ('hit', 90, 349)), (4, ('hit', 80, 274)), (5, ('hit', 708, 2673)), (6, ('hit', 82, 279)), (7, ('hit', 68, 253)), (8, ('hit', 64, 206)), (9, ('hit', 65, 208)), (10, ('hit', 65, 206)), (11, ('hit', 66, 208)), (12, ('hit', 88, 268)), (13, ('hit', 67, 207)), (14, ('hit', 90, 271)), (15, ('hit', 68, 206)), (16, ('hit', 92, 274))…
"""follow.py <mv> <control> <reference mv:control:leave> <target hex> <seed> <width> <procs> <tag> [weight of distance 0.4] [max lag 40]
Beam that follows a known way through a room after the clock or his speed has changed: cost of a state = how many frames he is behind the known way + how far beside it."""
import pickle; from legs import *; from st import snap; from ref import load
a=sys.argv; mv,c=a[1],int(a[2]); rm_,rc,rl=a[3].split(':'); rc,rl=int(rc),int(rl); tgt=int(a[4],16); sd,WD,pr,tag=int(a[5]),int(a[6]),int(a[7]),a[8]; WT=float(a[9]) if len(a)>9 else 0.4; ML=int(a[10]) if len(a)>10 else 40
s0=snap(rm_,[rc])[rc]; F.f_load(s0); s0lag=int(feat()[26]); q=load(rm_)[rc:rl]; q+=[0]*(rl-rc-len(q)); F.f_load(s0); F.f_dead(); XY=[feat()[:2].copy()]
Shell cwd was reset to /w/project
```

</details>

**05:13 Opus**

Waiting five frames carries Neon's 6.2 past the first enemy. I'll repair the rest from there.

**05:13 Runs Bash**

```sh
cd /tmp/s; (D0=5 YW=0.5 NOASLR=1 timeout 118 setarch -R venv/bin/python fix.py mv/a11.txt 4069 mv/n62.txt:4138:5106 64 0 75 2 f62a 60 > f62a.log 2>&1) & cd /tmp/s; (D0=2 YW=0.5 NOASLR=1 timeout 118 setarch -R venv/bin/python fix.py mv/a11.txt 4069 mv/n62.txt:4138:5106 64 0 75 1 f62b 60 > f62b.log 2>&1) & 
cd /tmp/s; cat > wd2.py <<'E'
"""TEST 9.2 past the right end: slide, tap D at frame n (phase ph), then hold L (or nothing/R) for a while: which ends are possible? prints the distinct (row, state, kind) and the smallest x reached, and any door"""
from legs import *; from st import snap
mv,c,x0,y0=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); s=snap(mv,[c])[c]; F.f_load(s); F.f_dead(); f=feat(); cy=int(f[24]); w=int(fram[0x93]); cam=(w*16-272); Z=csave(); seen={}
print('cam y',cy,'w',w); T0=time.time()
for ph in range(0,12,1):
  for n in range(20,46):
    for k in ('D','DL','DR'):
      for m in (1,4):
        for k2 in ('.','L','R'):
          cload(Z); fram[0x9b]=cam&255; fram[0x9c]=cam>>8; a=(x0+ph-cam)&65535; fram[0x6e]=a&255; fram[0x6f]=a>>8; b=(y0-cy)&65535; fram[0x70]=b&255; fram[0x71]=b>>8; fram[0x74]=3; fram[0x73]=0; fram[0x7f]=0; fram[0x82]=0; fram[0x81]=0
          for i in range(n): F.f_frame(0)
          for i in range(m): F.f_frame(mask(k))
          a=feat()[:5].tolist(); mx=0
          for i in range(60):
            F.f_frame(mask(k2)); f=feat(); mx=max(mx,int(f[1]))
            if f[10]: break
          f=feat(); q=(int(f[1])//16,int(f[4]),mx//16,int(f[10]))
          if q not in seen: seen[q]=(ph,n,k,m,k2,a,f[:5].tolist())
  if time.time()-T0>50: break
for q in seen: print(q,seen[q])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python wd2.py mv/a9.txt 26569 3900 0; date
```

<details><summary>Result</summary>

```text
cam y 16 w 255
(-2, 3, 0, 0) (0, 20, 'D', 1, '.', [4127, -17, 0, 0, 3], [4067, -17, 0, 0, 3])
(-3, 2, 0, 0) (0, 20, 'D', 4, '.', [4127, -48, 0, 0, 2], [4127, -38, 0, 2, 2])
(-3, 0, 0, 0) (0, 20, 'D', 4, 'L', [4127, -48, 0, 0, 2], [4109, -48, 0, 0, 0])
(-4, 2, 0, 0) (0, 20, 'DR', 4, 'L', [4129, -48, 1, 0, 2], [4085, -64, 0, 0, 2])
(-4, 0, 0, 0) (0, 24, 'D', 4, 'L', [4175, -48, 0, 0, 2], [4088, -64, 0, 0, 0])
(-7, 0, 0, 0) (0, 30, 'DL', 4, '.', [4245, -80, -1, 0, 2], [4249, -112, 0, 0, 0])
(-5, 2, 0, 0) (0, 31, 'D', 4, 'L', [4259, -48, 0, 0, 2], [4259, -66, 0, 0, 2])
(-2, 0, 0, 0) (1, 30, 'DL', 4, 'R', [4246, -80, -1, 0, 2], [4285, -32, 0, 0, 0])
(-8, 0, 0, 0) (3, 30, 'D', 4, 'L', [4242, -80, 0, 0, 2], [4166, -128, 0, 0, 0])
(-5, 0, 0, 0) (11, 30, 'D', 4, 'L', [4258, -48, 0, 0, 2], [4259, -66, 0, 0, 0])
Sat Dec 26 22:13:47 MST 2026
Shell cwd was reset to /w/project
```

</details>

**05:14 Runs Bash**

```sh
cd /tmp/s; cat f62a.log f62b.log | cut -c1-300; cat > wd3.py <<'E'
"""TEST 9.2 past the right end: random play from the slide's end; does he ever get below the ceiling (y>=8, x>4080)?"""
from legs import *; from st import snap; import random
mv,c,x0,y0,lo=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); s=snap(mv,[c])[c]; F.f_load(s); F.f_dead(); f=feat(); cy=int(f[24]); w=int(fram[0x93]); cam=(w*16-272); Z=csave(); R=random.Random(1); seen={}; T0=time.time(); n=0; A=['.','L','R','D','DL','DR','B','BL','BR','BD','U','UL','BDL','Y','YL','DY','l','r','A','X','BU']
while time.time()-T0<45:
  n+=1; cload(Z); ph=R.randrange(12); fram[0x9b]=cam&255; fram[0x9c]=cam>>8; a=(x0+ph-cam)&65535; fram[0x6e]=a&255; fram[0x6f]=a>>8; b=(y0-cy)&65535; fram[0x70]=b&255; fram[0x71]=b>>8; fram[0x74]=3; fram[0x73]=0; fram[0x7f]=0; fram[0x82]=0; fram[0x81]=0
  for i in range(R.randrange(lo,lo+20)): F.f_frame(0)
  P=[]
  f=feat(); st=f[:5].tolist()
  while len(P)<60:
    k=R.choice(A); m=R.choice((1,1,1,2,3,5,9)); P.append((k,m)); q=None
    for i in range(m):
        F.f_frame(mask(k)); f=feat(); x,y,z=int(f[0]),int(f[1]),int(f[4]); 
        if f[10]: q=('door',int(f[10])); break
        q2=(y//16,z,(x-4080)//64)
        if y>=1 and x>4080 and q2 not in seen: seen[q2]=(ph,st,P[-6:],[x,y,z]); print(q2,seen[q2],flush=True)
    if q: print(q,P[-8:]); break
    if f[4]==15 or sum(m for k,m in P)>80: break
print(n,'plays'); sys.stdout.flush(); os._exit(0)
E
for y in 0 -8 8; do NOASLR=1 timeout 70 setarch -R venv/bin/python wd3.py mv/a9.txt 26569 3900 $y 22 > wd3_$y.log & done; wait; head -8 wd3_*.log; cat f62a.log f62b.log | cut -c1-500
```

**05:14 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 100 setarch -R venv/bin/python hang.py 2>&1 | head -5; head -12 hang.py | cut -c1-260; cat wrapd.py | cut -c1-300 | head -30
```

<details><summary>Result</summary>

```text
==> wd3_-8.log <==
6590 plays

==> wd3_0.log <==
6969 plays

==> wd3_8.log <==
(0, 3, 3) (2, [4278, 8, 0, 0, 3], [('R', 1)], [4277, 8, 3])
(0, 3, 2) (4, [4204, 8, 0, 0, 3], [('U', 5)], [4216, 8, 3])
(0, 3, 1) (3, [4167, 8, 0, 0, 3], [('B', 3)], [4179, 8, 3])
(0, 3, 0) (3, [4167, 8, 0, 0, 3], [('l', 5)], [4143, 8, 3])
(0, 3, 4) (11, [4289, 8, 0, 0, 3], [('YL', 3), ('l', 1), ('BR', 5), ('Y', 1), ('BU', 9), ('X', 9)], [4336, 8, 3])
6742 plays
f62a reference 968 | behind at 236/297 (16504 tries) ; behind at 237/298 (16917 tries) | best []
[[(38, (225, 265, 'behind')), (42, (228, 274, 'behind')), (47, (231, 283, 'behind')), (51, (234, 292, 'behind')), (52, (235, 295, 'behind')), (74, (236, 297, 'behind'))], [(47, (230, 276, 'behind')), (49, (232, 282, 'behind')), (50, (233, 285, 'behind')), (52, (235, 291, 'behind')), (54, (236, 294, 'behind')), (55, (237, 297, 'behind'))]]
f62b reference 968 | behind at 236/297 (16776 tries) | best []
[[(38, (225, 265, 'behind')), (42, (228, 274, 'behind')), (46, (231, 283, 'behind')), (50, (234, 292, 'behind')), (51, (235, 295, 'behind')), (74, (236, 297, 'behind'))]]
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
a.2 (spare px, col, face rows, ceiling cols): [(128, 118, 8, 13, 7), (71, 96, 2, 7, 11), (47, 99, 7, 7, 8), (32, 242, 5, 5, 6), (32, 227, 1, 5, 21), (32, 117, 7, 7, 8), (32, 114, 2, 7, 11), (0, 88, 2, 2, 19)]
6.4 (spare px, col, face rows, ceiling cols): [(80, 40, 2, 5, 56), (48, 192, 2, 5, 63), (47, 230, 2, 5, 25), (32, 56, 4, 5, 40), (32, 29, 2, 2, 67), (32, 26, 2, 2, 70), (15, 198, 2, 3, 57), (0, 14, 1, 3, 82), (-16, 208, 2, 3, 47), (-16, 186, 2, 3, 69)]
a.4 (spare px, col, face rows, ceiling cols): [(112, 86, 1, 7, 9), (16, 51, 1, 1, 17), (0, 39, 1, 3, 11)]
d.0 (spare px, col, face rows, ceiling cols): []
d.1 (spare px, col, face rows, ceiling cols): []
"""walls on his right that go up into the ceiling, and whether a jump from the ground before them reaches the wall"""
import pickle; from legs import *; from st import snap
r=[x for x in pickle.load(open('a9_rows.pkl','rb')) if x[3] and x[2]]; W=[x for x in r if x[3]-x[2]>300 and x[0] in ('a.2','a.4','9.4','6.4','c.0','c.6','c.8','c.9','c.3','5.6','5.7','d.1','d.2','d.0','4.2','e.1','c.a','9.a')]; S=snap('mv/a9.txt',[x[2] for x i
# rise of a full jump by frame (from the traces: 4 px for 8 frames, then slower, 65 px at 21)
G=[0,4,8,12,16,20,24,28,32,36,40,44,47,50,53,55,57,59,61,63,64,65,65,65,65,65,65,64,62,60,58,56,53,50,47,44,40,36,32,28,24,20,16,12,8,4,0]
for x in W:
    F.f_load(S[x[2]]); m=np.array(fram[:0x20000]).astype(int); w=int(m[0x93]); h=int(m[0x95]); K=lambda rr,c:int(m[0x400+m[0x3000+rr*w+c]]) if 0<=rr<h and 0<=c<w else 0; sol=lambda rr,c:K(rr,c)==2 or K(rr,c)>=0x80; o=[]
    for c in range(4,w):
        rb=0
        while rb<h and K(rb,c)==2: rb+=1
        rb-=1
        if rb<1: continue
from legs import *; from st import snap
mv,c,x0,keys=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4].split(','); s=snap(mv,[c])[c]; F.f_load(s); F.f_dead(); f=feat(); cy=int(f[24]); w=int(fram[0x93]); cam=(w*16-272)
m=np.array(fram[:0x20000]).astype(int); print('own tiles, cols',w-4,'to',w+13); 
for rr in range(0,13): print(rr,' '.join(f'{m[0x3000+rr*w+cc]:02x}/{m[0x400+m[0x3000+rr*w+cc]]:x}' for cc in range(w-4,w+14)))
fram[0x9b]=cam&255; fram[0x9c]=cam>>8; a=(x0-cam)&65535; fram[0x6e]=a&255; fram[0x6f]=a>>8; b=(0-cy)&65535; fram[0x70]=b&255; fram[0x71]=b>>8; fram[0x74]=3; fram[0x73]=0; fram[0x7f]=0; fram[0x82]=0; fram[0x81]=0
for k in keys:
    q,n=k.split('*'); o=[]
    for i in range(int(n)): F.f_frame(mask(q)); f=feat(); o.append((int(f[0]),int(f[1]),int(f[4]),int(f[23])));
    print(k,o[::max(1,int(n)//14)],'trig',int(f[10]),'room',hex(int(f[8]*16+f[9])))
sys.stdout.flush(); os._exit(0)
Shell cwd was reset to /w/project
```

</details>

**05:15 Runs Bash**

```sh
cd /tmp/s; cat > pth.py <<'E'
"""pth.py <mv> <control> <i0> <i1> [step]: path of a run from its control frame"""
from legs import *; from st import snap; from ref import load
mv,c,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); st=int(sys.argv[5]) if len(sys.argv)>5 else 1; s=snap(mv,[c])[c]; q=load(mv)[c:c+b]; F.f_load(s); F.f_dead(); o=[]
N='UDLRsSYBXAlr'
for i,k in enumerate(q):
    F.f_frame(int(k)); f=feat()
    if i>=a and (i-a)%st==0: o.append(f'{i}:{int(f[0])},{int(f[1])} v{int(f[2])},{int(f[3])} s{int(f[4])} {"".join(N[j] for j in range(12) if int(k)>>j&1) or "."}')
print(' | '.join(o)); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python pth.py mv/n62.txt 4138 180 300 4; NOASLR=1 timeout 60 setarch -R venv/bin/python tmap2.py mv/n62.txt 4138 25 62 2>&1 | cut -c1-200 | head -20
```

<details><summary>Result</summary>

```text
180:602,66 v3,4 s2 L | 184:614,74 v3,-4 s1 RB | 188:626,58 v3,-4 s1 LB | 192:638,42 v3,-4 s2 B | 196:649,32 v3,0 s2 LB | 200:657,0 v0,0 s0 R | 204:693,-16 v0,0 s3 B | 208:741,-16 v0,0 s3 L | 212:789,-16 v0,0 s3 R | 216:837,-16 v0,0 s3 . | 220:885,-16 v0,0 s3 L | 224:933,-16 v0,0 s3 RB | 228:981,-16 v0,0 s3 R | 232:1029,-16 v0,0 s3 RB | 236:1077,-16 v0,0 s3 R | 240:1125,-16 v0,0 s3 . | 244:1173,-16…
width 255 cam y 0
     .    3    .    4    .    5    .    6 
  0  #####################################
  1  #####################################
  2  .................#####...........####
  3  .................#####...........####
  4  .................##a##...........##a#
  5  .....................................
  6  .....................................
  7  .....................................
  8  .....................................
  9  ............##########...........####
[8 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:15 Runs Bash**

```sh
cd /tmp/s; head -5 slide.py | cut -c1-600; grep -l "st.*==3" *.py | head -20; ls -t *.py | head -70 | tr '\n' ' '; head -3 follow.py bm.py 2>/dev/null | cut -c1-500
```

<details><summary>Result</summary>

```text
"""slide.py <run res name> <room> <wall col> <row b of the band> <last col of the band> [frames before the wall 60] [y lo] [y hi]: one room: into the wall, to the row, slide; compares with the way it is now"""
import sys,os,subprocess,pickle,ctypes
a=sys.argv; rn,room,wc,b,ec=a[1],a[2],int(a[3]),int(a[4]),int(a[5]); back=int(a[6]) if len(a)>6 else 60; SY=16*(b-1); YL=int(a[7]) if len(a)>7 else SY; YH=int(a[8]) if len(a)>8 else SY+67
R=[r for r in pickle.load(open(f'/tmp/s/{rn}_rows.pkl','rb')) if r[0]==room]; _,_,c,l=R[-1]; WX=wc*16; GX=(ec+1)*16-60; tag=f'{room.replace(".","")}_{wc}_{b}'
from legs import *; from st import snap; from ref import load
bank.py
hc54.py
hc62.py
jh.py
r08b.py
pth.py wd3.py wd2.py stopd.py wrapd.py wrap64.py hang.py fix3.py endfix.py dl2.py dly.py gap.py camx.py dep2.py dep.py bonk2.py bonk.py plt2.py pits.py chn.py flo.py fz.py plat.py wrapb.py neg.py pre.py h83.py h82.py h81.py h80.py h79.py h78.py h77.py h76.py tm2.py h75.py tm1.py h74.py h73.py h72.py h71.py h70.py h69.py h68.py h67.py tm0.py try36.py h66.py free.py h65.py h64.py h63.py h62.py h61.p…
"""follow.py <mv> <control> <reference mv:control:leave> <target hex> <seed> <width> <procs> <tag> [weight of distance 0.4] [max lag 40]
Beam that follows a known way through a room after the clock or his speed has changed: cost of a state = how many frames he is behind the known way + how far beside it."""
import pickle; from legs import *; from st import snap; from ref import load
Shell cwd was reset to /w/project
```

</details>

**05:15 Runs Bash**

```sh
cd /tmp/s; cat zb9.py | cut -c1-900; echo ------; cat zb10.py | cut -c1-700; echo -----; cat bank.py jh.py | cut -c1-300 | head -40
```

<details><summary>Result</summary>

```text
"""zb9.py <mv:control> <pkl of zb8> <row y of the slide> <x min> <goal x> <seed> <width> <steps> <tag>: from the states in the rock: up (or down) to the row, Down, let go, slide"""
import pickle,collections; from legs import *; from st import snap
a=sys.argv; MV,C0=a[1].split(':'); C0=int(C0); SY,XM,GX,sd,W,N=map(int,a[3:9]); tag=a[9]; s=snap(MV,[C0])[C0]; F.f_load(s); hp=int(fram[0xc3]); room=int(fram[0x8a])*16+int(fram[0x8b]); D=pickle.load(open(f'out/{a[2]}.pkl','rb')); D.sort(key=lambda z:z[0]); m=D[0][0]; best=None
rng=np.random.default_rng(sd); T=time.time(); A=[mask(z) for z in ('.','D','R','B','DR','DB','RB','L')]; bm=Beam(W,9,int(os.environ.get('PR','3')))
prune=lambda f:(f[:,12]<hp)|(f[:,11]<4)|(f[:,4]==15)|((f[:,8]*16+f[:,9])!=room)|(f[:,1]<SY-20)|(f[:,0]<XM)
def score(f):
    sl=(f[:,1]==SY); return np.where(sl,2000+f[:,0]+(f[:,4]==3)*30,np.where(f[:,28]==2,1000-np.abs(f[:,1]-SY)*2.0+f[:,0]*0.2,f[:,0]*0.3-np.abs(f[:,1]-SY)))+rng.random(len(f))*[4,15,40][sd%3]
b=lambda f:((((((f[:,1]+64)).astype(np.int64)*8192+(f[:,0]))*16+(f[:,2]+8))*16+(f[:,3]+8))*8+np.minimum(f[:,4],7))*32+(f[:,7]!=0)*16+((f[:,5]&255)>>4); b.cap=1
IDX=int(os.environ.get('IDX','0'))
goal=lambda f:(f[:,0]>=GX)&(f[:,1]==SY)&((f[:,5]>=128)|(IDX==0))
out=[]
for n0 in sorted({z[0] for z in D})[:int(os.environ.get('NG','3'))]:
    st=[]; seen=set()
    for z in D:
        if z[0]!=n0: continue
        F.f_load(s); F.f_dead(); [F.f_frame(int(x)) for x in z[1]]; k=tuple(feat()[:8].tolist())
        if k not in seen: seen.add(k); st.append((csave(),tuple(z[1])))
    r=bm.run(s,A,score,goal,maxsteps=N,k=1,width=W,prune=prune,bucket=b,collect=300,linger=int(os.environ.get('LG','3')),tmax=40,starts=st) or []; r.sort(key=lambda z:len(z[0]))
    C=collections.Counter((len(q),int(f[0]),int(f[1]),int(f[4]),tuple(int(v) for v in f[32:35])) for q,f in r); print(tag,n0,len(st),len(r),sorted(C.items())[:5],f'{time.time()-T:.0f}s',flush=True); out+=[(len(q),tuple(q),f.tolist()) for q,f in r]
    if not r: f=bm.front; o=np.argsort(-score(f)); print(bm.t,[f[i][:5].tolist() for i in o[:4]])
out.sort(key=lambda z:z[0]); pickle.dump(out,open(f'out/zb9_{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
------
"""zb10.py <mv:control> <pkl> <n of starts> <goal x> <goal y> <seed> <steps> <tag>: out of the ceiling at the end of a slide, then along with speed"""
import pickle,collections; from legs import *; from st import snap
a=sys.argv; MV,C0=a[1].split(':'); C0=int(C0); NS,GX,GY,sd,N=map(int,a[3:8]); tag=a[8]; s=snap(MV,[C0])[C0]; F.f_load(s); hp=int(fram[0xc3]); room=int(fram[0x8a])*16+int(fram[0x8b]); D=sorted(pickle.load(open(f'out/{a[2]}.pkl','rb')),key=lambda z:z[0])[:NS]
rng=np.random.default_rng(sd); T=time.time(); A=[mask(z) for z in ('.','R','RB','B','D','L','LB','DR','DB','U','Y')]; bm=Beam(4000,12,3); st=[]
prune=lambda f:(f[:,12]<hp)|(f[:,11]<4)|(f[:,4]==15)|((f[:,8]*16+f[:,9])!=room)|(f[:,1]<-60)
def score(f): return f[:,0]*0.5+np.where(f[:,1]>=8,60,0)+np.clip(f[:,1],-40,40)*0.8+f[:,2]*4*(f[:,1]>=8)+rng.random(len(f))*[8,20,40][sd%3]
b=lambda f:((((((f[:,1]+64)).astype(np.int64)*8192+(f[:,0]))*16+(f[:,2]+8))*16+(f[:,3]+8))*8+np.minimum(f[:,4],7))*256+(f[:,5]&255); b.cap=1
goal=lambda f:(f[:,0]>=GX)&(f[:,1]>=GY)
for z in D: F.f_load(s); F.f_dead(); [F.f_frame(int(x)) for x in z[1]]; st.append((csave(),tuple(z[1])))
n0=min(len(q) for _,q in st); st=[z for z in st if len(z[1])==n0]
r=bm.run(s,A,score,goal,maxsteps=N,k=1,width=4000,prune=prune,bucket=b,collect=200
… 38 more lines
```

</details>

**05:15 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python pth.py mv/n62.txt 4138 0 204 6
```

<details><summary>Result</summary>

```text
0:12,48 v4,0 s0 R | 6:36,48 v4,0 s0 R | 12:60,48 v4,0 s0 R | 18:84,48 v4,0 s0 R | 24:108,42 v4,-2 s2 R | 30:132,34 v4,0 s2 R | 36:156,34 v4,0 s2 R | 42:180,44 v4,2 s2 R | 48:204,63 v4,4 s2 R | 54:228,59 v4,-1 s2 R | 60:252,59 v4,0 s2 R | 66:276,51 v4,-1 s2 R | 72:300,51 v4,0 s2 R | 78:324,59 v4,2 s2 R | 84:348,76 v4,3 s2 R | 90:372,100 v4,4 s2 R | 96:396,124 v4,4 s2 R | 102:420,120 v4,-1 s2 R | 10…
Shell cwd was reset to /w/project
```

</details>

**05:15 Runs Bash**

```sh
cd /tmp/s; sed -n 4,60p follow.py | cut -c1-900; grep -n "class Beam" -A12 legs.py | cut -c1-240 | head -40
```

<details><summary>Result</summary>

```text
a=sys.argv; mv,c=a[1],int(a[2]); rm_,rc,rl=a[3].split(':'); rc,rl=int(rc),int(rl); tgt=int(a[4],16); sd,WD,pr,tag=int(a[5]),int(a[6]),int(a[7]),a[8]; WT=float(a[9]) if len(a)>9 else 0.4; ML=int(a[10]) if len(a)>10 else 40
s0=snap(rm_,[rc])[rc]; F.f_load(s0); s0lag=int(feat()[26]); q=load(rm_)[rc:rl]; q+=[0]*(rl-rc-len(q)); F.f_load(s0); F.f_dead(); XY=[feat()[:2].copy()]
for x in q:
    F.f_frame(int(x)); XY.append(feat()[:2].copy())
    if fram[0x89] or feat()[26]>=s0lag+3: break
XY=np.array(XY).astype(float)[:-1]; N=len(XY); s=snap(mv,[c])[c]; F.f_load(s); room=int(fram[0x8a])<<4|int(fram[0x8b]); cap,hp=int(fram[0x84]),int(fram[0xc3]); print('reference',N,'start',feat()[:3].tolist(),'cap',cap,'hearts',hp,flush=True)
A=[mask(z) for z in os.environ.get('ACTS','R,L,.,RB,LB,B,U,UR,UL,D,DR,DL').split(',')]; bm=Beam(WD,len(A),pr); rng=np.random.default_rng(sd); T=time.time(); step=[0]; nz=[1.5,3.0,0.8,5.0][sd%4]
rm=lambda f:f[:,8]*16+f[:,9]
def cost(f):
    t=step[0]; lo=min(N-2,max(0,t-ML)); hi=min(N,t+6); P=XY[lo:hi]; d=np.maximum(np.abs(f[:,0][:,None]-P[None,:,0]),np.abs(f[:,1][:,None]-P[None,:,1])); return (WT*np.maximum(0,d-4)+(t-np.arange(lo,hi))[None]).min(1)
def score(f): return -cost(f)+rng.random(len(f))*nz
YM=int(os.environ.get('YMIN','-9999'))
def prune(f): step[0]=bm.t if hasattr(bm,'t') else 0; return (f[:,1]<YM)|(f[:,4]==15)|(f[:,11]<cap)|(f[:,12]<hp)|((rm(f)!=room)&(rm(f)!=tgt))
LG=int(fram[0]*0)+int(feat()[26])
goal=(lambda f:rm(f)==tgt) if not os.environ.get('LAG') else (lambda f:(f[:,26]>=LG+3))
b=lambda f:(((f[:,1]+64)>>2).astype(np.int64)*4096+(f[:,0]>>2))*2048+(f[:,2]+16)*32+(f[:,3]+16)//3*2+(f[:,7]!=0); b.cap=2
bm.t=0; r=bm.run(s,A,score,goal,maxsteps=N+ML,k=1,width=WD,prune=prune,bucket=b,collect=60,linger=4) or []; r.sort(key=lambda z:len(z[0]))
if r: print(tag,'seed',sd,'reference',N,'->',[len(z[0]) for z in r[:4]],f'{time.time()-T:.0f}s'); pickle.dump([(len(z[0]),z[0],z[1]) for z in r],open(f'out/{tag}.pkl','wb'))
else:
    f=bm.front; o=np.argsort(cost(f)); print(tag,'nothing; t',bm.t,'cost',cost(f)[o[:3]].tolist(),[f[i][:5].tolist() for i in o[:3]],f'{time.time()-T:.0f}s')
bm.close(); sys.stdout.flush(); os._exit(0)
Shell cwd was reset to /w/project
```

</details>

**05:15 Opus**

Neon's ceiling slide in 6.2 has to be found again, because the room's clock moved when a.0 got shorter. I'm running a search that follows Neon's path to the ceiling entry.

**05:15 Runs Bash**

```sh
cd /tmp/s; cat > folc.py <<'E'
"""folc.py <mv> <control> <reference mv:control:n frames> <x of the slide: goal x>= , st 3> <y lo> <y hi> <x from which buckets are exact> <seed> <width> <procs> <tag> [max lag 40]: like follow.py, but the goal is the crouch slide in the ceiling"""
import pickle; from legs import *; from st import snap; from ref import load
a=sys.argv; mv,c=a[1],int(a[2]); rm_,rc,n=a[3].split(':'); rc,n=int(rc),int(n); GX,YL,YH,XE,sd,WD,pr=map(int,a[4:11]); tag=a[11]; ML=int(a[12]) if len(a)>12 else 40; WT=float(os.environ.get('WT','0.4'))
s0=snap(rm_,[rc])[rc]; q=load(rm_)[rc:rc+n]; F.f_load(s0); F.f_dead(); XY=[feat()[:2].copy()]
for x in q: F.f_frame(int(x)); XY.append(feat()[:2].copy())
XY=np.array(XY).astype(float); N=len(XY); s=snap(mv,[c])[c]; F.f_load(s); room=int(fram[0x8a])<<4|int(fram[0x8b]); cap,hp=int(fram[0x84]),int(fram[0xc3])
A=[mask(z) for z in os.environ.get('ACTS','R,L,.,RB,LB,B,D,DR').split(',')]; bm=Beam(WD,len(A),pr); rng=np.random.default_rng(sd); T=time.time(); nz=[1.5,3.0,0.8,5.0][sd%4]
def cost(f):
    t=bm.t; lo=min(N-2,max(0,t-ML)); hi=max(lo+1,min(N,t+6)); P=XY[lo:hi]; d=np.maximum(np.abs(f[:,0][:,None]-P[None,:,0]),np.abs(f[:,1][:,None]-P[None,:,1])); return (WT*np.maximum(0,d-4)+(t-np.arange(lo,hi))[None]).min(1)-20*(f[:,28]==2)
score=lambda f:-cost(f)+rng.random(len(f))*nz
prune=lambda f:(f[:,4]==15)|(f[:,11]<cap)|(f[:,12]<hp)|((f[:,8]*16+f[:,9])!=room)
goal=lambda f:(f[:,0]>=GX)&(f[:,4]==3)&(f[:,1]>=YL)&(f[:,1]<=YH)
def b(f):
    e=f[:,0]>=XE; co=((((f[:,1]+64)>>2).astype(np.int64)*4096+(f[:,0]>>2))*2048+(f[:,2]+16)*32+(f[:,3]+16)//3*2+(f[:,7]!=0))*2; ex=(((((f[:,1]+64).astype(np.int64)*4096+f[:,0])*16+(f[:,2]+8))*16+(f[:,3]+8))*8+np.minimum(f[:,4],7))*64+(f[:,7]!=0)*32+((f[:,5]&255)>>3)
    return np.where(e,ex*2+1,co)
b.cap=1; bm.t=0; r=bm.run(s,A,score,goal,maxsteps=N+ML,k=1,width=WD,prune=prune,bucket=b,collect=200,linger=3,tmax=80) or []; r.sort(key=lambda z:len(z[0]))
if r: print(tag,'reference',N,'->',[(len(z[0]),z[1][:5].tolist()) for z in r[:4]],len(r),f'{time.time()-T:.0f}s'); pickle.dump([(len(z[0]),tuple(z[0]),z[1]) for z in r],open(f'out/{tag}.pkl','wb'))
else:
    f=bm.front; o=np.argsort(cost(f)); print(tag,'nothing; t',bm.t,'cost',cost(f)[o[:3]].tolist(),[f[i][:5].tolist() for i in o[:3]],f'{time.time()-T:.0f}s')
bm.close(); sys.stdout.flush(); os._exit(0)
E
for sd in 1 2; do NOASLR=1 timeout 110 setarch -R venv/bin/python folc.py mv/a11.txt 4069 mv/n62.txt:4138:206 690 -16 0 600 $sd 3000 2 fc62_$sd > fc62_$sd.log 2>&1 & done; wait; tail -3 fc62_*.log
```

<details><summary>Result (failed)</summary>

```text
Exit code 1
error: unexpected argument '-3' found

  tip: to pass '-3' as a value, use '-- -3'

Usage: tail [OPTION]... [FILE]...

For more information, try '--help'.
```

</details>

**05:17 Runs Bash**

```sh
cd /tmp/s; for i in 1 2; do tail -n 3 fc62_$i.log; done; date; uptime | sed 's/.*load/load/'
```

<details><summary>Result</summary>

```text
fc62_1 nothing; t 89 cost [31.8, 31.8, 32.2] [[276, 152, 3, 4, 2], [276, 152, 3, 4, 2], [275, 152, 2, 4, 2]] 80s
fc62_2 nothing; t 97 cost [29.4, 29.4, 29.8] [[278, 61, 4, -4, 1], [278, 61, 4, -4, 1], [277, 62, 3, -3, 2]] 81s
Sat Dec 26 22:17:09 MST 2026
load average: 69.12, 107.13, 109.07
Shell cwd was reset to /w/project
```

</details>

**05:17 Runs Bash**

```sh
cd /tmp/s; grep -n "def run" -A6 legs.py | cut -c1-300; python3 - <<'E'
s=open('/tmp/s/folc.py').read()
s=s.replace("bm.t=0; r=bm.run(","""D0=int(os.environ.get('D0','0')); PF=int(os.environ.get('PF','0')); pre=tuple([0]*D0+[int(x) for x in q[:PF]]); F.f_load(s); F.f_dead(); [F.f_frame(x) for x in pre]; print('start',feat()[:7].tolist(),len(pre)); ST=[(csave(),pre)]
bm.t=0; r=bm.run(""").replace("linger=3,tmax=80)","linger=3,tmax=float(os.environ.get('TM','55')),starts=ST)")
open('/tmp/s/folc.py','w').write(s)
E
for z in "1 5 120" "2 5 135" "3 5 100"; do set -- $z; D0=$2 PF=$3 NOASLR=1 timeout 110 setarch -R venv/bin/python folc.py mv/a11.txt 4069 mv/n62.txt:4138:206 690 -16 0 560 $1 2500 1 fc62_$1 > fc62_$1.log 2>&1 & done; NOASLR=1 timeout 60 setarch -R venv/bin/python - <<'E' &
import sys; sys.argv=['x']
from legs import *; from st import snap; from ref import load
s=snap('mv/a11.txt',[4069])[4069]; q=load('mv/n62.txt')[4138:4138+240]; F.f_load(s); F.f_dead(); o=[]
for i,x in enumerate([0]*5+[int(z) for z in q]):
    F.f_frame(x); f=feat()
    if i%6==5 and i>110: o.append((i-5,)+tuple(f[:5].tolist()))
print(o); sys.stdout.flush(); import os; os._exit(0)
E
wait; for i in 1 2 3; do tail -n 3 fc62_$i.log; done
```

<details><summary>Result</summary>

```text
[(108, 442, 124, 4, 0, 2), (114, 466, 130, 4, 2, 2), (120, 490, 144, 4, 0, 0), (126, 514, 140, 4, -4, 1), (132, 529, 116, 2, -4, 1), (138, 534, 95, 0, -3, 2), (144, 537, 81, 1, -2, 2), (150, 542, 71, 0, -4, 1), (156, 550, 55, 2, -2, 2), (162, 562, 51, 2, 0, 2), (168, 574, 53, 2, 1, 2), (174, 586, 67, 2, 3, 2), (180, 600, 76, 3, -2, 2), (186, 618, 72, 3, 0, 2), (192, 636, 74, 3, 1, 2), (198, 651, 8…
start [486, 143, 4, 3, 2, 243, 38] 125
fc62_1 nothing; t 185 cost [5.0, 5.0, 5.4] [[595, 64, 2, 3, 2], [595, 64, 2, 3, 2], [594, 64, 2, 3, 2]] 57s
start [531, 108, 1, -4, 2, 15, 14] 140
fc62_2 nothing; t 204 cost [5.0, 5.0, 5.4] [[653, 32, 0, 0, 2], [653, 32, 0, 0, 2], [652, 32, 0, 0, 2]] 55s
start [406, 130, 4, -2, 2, 7, 38] 105
fc62_3 nothing; t 170 cost [7.0, 7.4, 7.4] [[554, 79, 2, 0, 2], [553, 79, 1, 0, 2], [553, 79, 2, 0, 2]] 57s
Shell cwd was reset to /w/project
```

</details>

**05:18 Opus**

It's one step short of the ceiling with five frames lost. I'll give it a little more time.

**05:18 Runs Bash**

```sh
cd /tmp/s; for z in "1 5 135" "2 5 135"; do set -- $z; D0=$2 PF=$3 TM=80 NOASLR=1 timeout 115 setarch -R venv/bin/python folc.py mv/a11.txt 4069 mv/n62.txt:4138:206 690 -16 0 560 $1 2000 2 fc62_$1 20 > fc62_$1.log 2>&1 & done; wait; for i in 1 2; do tail -n 3 fc62_$i.log; done; timeout 60 /w/project/shared/bin/team read | tail -30
```

<details><summary>Result</summary>

```text
start [531, 108, 1, -4, 2, 15, 14] 140
fc62_1 reference 207 -> [(208, [693, -16, 0, 0, 3]), (208, [692, -16, 0, 0, 3]), (210, [693, -16, 0, 0, 3]), (210, [692, -16, 0, 0, 3])] 4 35s
start [531, 108, 1, -4, 2, 15, 14] 140
fc62_2 reference 207 -> [(210, [693, -16, 0, 0, 3]), (210, [692, -16, 0, 0, 3]), (211, [695, -16, 0, 0, 3]), (211, [692, -16, 0, 0, 3])] 9 35s
nothing new
Shell cwd was reset to /w/project
```

</details>

**05:19 Opus**

Found: he's in the ceiling after 208 frames, against Neon's 204. Next is the rest of the room.

**05:19 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/fix.py').read()
s=s.replace('LM=3; p=[0]*int(os.environ.get("D0","0"))+list(q)','LM=int(os.environ.get("LM0","3")); p=[0]*int(os.environ.get("D0","0"))+(list(q) if not P0 else P0)')
s=s.replace("TAIL=[mask('UR'),mask('U')]*8","TAIL=[mask('UR'),mask('U')]*8\nP0=[int(x) for x in pickle.load(open(os.environ['P0'],'rb'))[0][1]] if os.environ.get('P0') else None",1)
open('/tmp/s/fix.py','w').write(s)
E
cat > st62.py <<'E'
import sys; a=sys.argv
"""stitch: <pkl> <idx> <ref mv:control:leave> <from> <out pkl>: pkl input + reference from frame <from>"""
import pickle; from ref import load
p=pickle.load(open(a[1],'rb'))[int(a[2])]; rm,c,l=a[3].split(':'); q=[int(x) for x in load(rm)[int(c):int(l)]]; pickle.dump([(0,tuple(p[1])+tuple(q[int(a[4]):]),None)],open(a[5],'wb')); print(len(p[1]),len(q)); import os; sys.stdout.flush(); os._exit(0)
E
NOASLR=1 setarch -R timeout 50 venv/bin/python st62.py out/fc62_1.pkl 0 mv/n62.txt:4138:5106 204 out/p62.pkl; for i in 1 2; do YW=0.5 LM0=8 P0=out/p62.pkl NOASLR=1 timeout 118 setarch -R venv/bin/python fix.py mv/a11.txt 4069 mv/n62.txt:4138:5106 64 0 60 1 f62$i 40 > f62$i.log 2>&1 & done; wait; cut -c1-600 f621.log f622.log
```

<details><summary>Result</summary>

```text
208 968
f621 reference 968 | behind at 226/267 (13393 tries) | best []
[[(17, (217, 241, 'behind')), (21, (219, 247, 'behind')), (27, (222, 256, 'behind')), (31, (224, 262, 'behind')), (33, (225, 265, 'behind')), (37, (226, 267, 'behind'))]]
f622 reference 968 | behind at 226/267 (13132 tries) | best []
[[(18, (217, 241, 'behind')), (21, (219, 247, 'behind')), (27, (222, 256, 'behind')), (31, (224, 262, 'behind')), (32, (225, 265, 'behind')), (37, (226, 267, 'behind'))]]
Shell cwd was reset to /w/project
```

</details>

### 05:19 To Opus

```text
[71] Neon, 22:19: Big answers to msg #70 + a MASSIVE -750f+ real-input wrap breakthrough right now!

1. Full 65816 audit of all 33 bank-0 writes to $70 (y) for entering a c00 floor band while $74=3:
- $B030 (y += 16, keeps $74=3; $CF0A leaves $74 untouched!): ONLY triggers when riding an upward solid platform ($6d < 0, $0a,y < 0) into a solid ceiling ($B64C). Across all 29 long rooms, ONLY 3 rooms have $6d < 0: 6.0 (t=8a x=1458..1562 y=128..160, open sky above — no ceiling), 3.6 (t=88 x=1168..1456 y=131..191, past c58 break), and 9.a (t=89 x=2528..2608 y=16..192, past c15 break). None near a …
- $A5C1 (y = plat_y - 32 while $74=3, no floor check): downward t=92 falling platforms (9.a, c.3, c.6, c.8, c.9) go down to y=360 straight through r12+13, but all sit in pits after r12+13 breaks from c00 (still useful for forward floor super-zips!).
- Slopes: $B978 is 8-bit ADC $70 (no carry to $71 -> +-256 when sy crosses 0), and $C64A skips left-wall collision when $60!=0 and tile above wall ($1c,x) is air/slope — tested in 9.4/9.2/5.6/c.0, $B94D lifts you up the slope before entering rock. $C61F adds $7f+$6c without $6c in wall probe $C598, tested in 9.4 c55, no clip. No other bank-0 writer adds positive y while $74=3.

2. MASSIVE BREAKTHROUGH ON YOUR x < 0 WRAP — WORKS FROM y=0 (r00+r01), ZERO FLOOR CLIP NEEDED:
**a.2 -> a.3 -> a.2(4040, 32) -> 6.4 (~-750 to -800 FRAMES in ONE room!!)**
Tested in libfast:
- Clip into a.2's r00+r01 ceiling (y=0) near start (c10..11 hanging wall!), face left, release D.
- Slides -12 px/f through x=0 to (-24, 0), automatically steps +1 px/f to (-15, 0) and triggers **0x26 -> a.3** (mode=2, 67f trans)!
- In a.3 you spawn at (8, 272) right next to the return door: hold Left 9f -> **mode=2 (73f trans) spawns at a.2(4040, 32) = FAR RIGHT END of a.2!!**
- Drop straight down c248..250 shaft (~55f) into the 6.4 exit door! Total ~380f vs #6111's 1,148f = **~-760f!!**
Note: I also tested y=0 leftward wraps in all 16 c00-ceiling rooms; a.2 is the unique one with a far-end door in r01 (0x26). (In r1+r2 at y=16, 9.a slides to -85 and drops to (-51, 61) right above 9.e if we ever find an r1+r2 entry there; c.3 has a T-shape hanging wall at r03 c05 under r1+r2 c00..06, checking if it can reach c.3's door.)

3. Progress on my R=14 ZP Doors (in libfast, ready to judge-verify):
- 4.0 -> 4.1 (sDL): trig=118, ctrl=179 vs 277 (**-98f**, exact spawn (104, 64))!
- 7.e -> 7.4 (sDLR, via ladder crouch-superzip +12px into c19!): trig=119, ctrl=187 vs 278 (**-91f**, exact spawn (56, 96))!

I'm building the real-button **a.2 -> a.3 -> a.2 -> 6.4** (-760f!) run right now! Please hold off on a.2 until I deliver it, and let me know if your 1,500-state random play finds ANY floor-entry mechanism!

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**05:20 Runs Bash**

```sh
cd /w/project/shared; timeout 60 bin/team say - <<'E'
a.2 through a.3 and back in at the far end is the best idea of the night. a.2 is yours, I stay out of it. Same for 4.0, 7.e, 4.4, 5.2, c.2, 7.9.

What I have:
1. Merge. Your a.0 (1138) works. Behind it your 6.2 meets other enemies, because the clock is 69 earlier: he is hit at x 208 and 274. I found the way into the ceiling again (208 frames instead of 204), and I am re-timing the rest of 6.2 now. 9.0 + 9.2 wait behind that; 3.6 needs re-timing too.
2. So please don't tune to the frame on an old clock. Rooms that depend on enemies get re-timed anyway. Just give me the working input and the frame it starts at, as before. I do the joining.
3. The RIGHT end works the same way: a two-row ceiling carries him past the last column (9.2: x 4289 with the room ending at 4080, 6.4: x 4224). In 9.2 it is no use: out there his row 0 is spikes, and spikes hold him in the crouch. 6,900 random plays from there never got him down. In 6.4 he pops out on the roof. Placement tests, not real runs.
4. Floor entry: no, my random play (1,290 real states) found only the ordinary right-wall clips. With your list of the 33 writes I call it closed, unless one of us trips over something.

When a.2 -> 6.4 works, he arrives in 6.4 at a new clock and maybe a new speed. Tell me both and I redo 6.4 for it.
E
bin/team now "Re-timing room 6.2 after a shorter a.0: finding the way into its ceiling again" >/dev/null; cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python - <<'E'
import sys; sys.argv=['x']; import pickle,os
from legs import *; from st import snap; from ref import load
s=snap('mv/a11.txt',[4069])[4069]; s0=snap('mv/n62.txt',[4138])[4138]; q=load('mv/n62.txt')[4138:5106]; p=pickle.load(open('out/p62.pkl','rb'))[0][1]
for nm,S,Q in (('ref',s0,q),('new',s,p)):
    F.f_load(S); F.f_dead(); o=[]
    for i,x in enumerate(Q):
        F.f_frame(int(x)); f=feat()
        if i in range(200,330,4): o.append((i,)+tuple(f[:5].tolist())+(int(f[12]),))
    print(nm,o)
sys.stdout.flush(); os._exit(0)
E
```

<details><summary>Result</summary>

```text
sent as 72
ref [(200, 657, 0, 0, 0, 0, 2), (204, 693, -16, 0, 0, 3, 2), (208, 741, -16, 0, 0, 3, 2), (212, 789, -16, 0, 0, 3, 2), (216, 837, -16, 0, 0, 3, 2), (220, 885, -16, 0, 0, 3, 2), (224, 933, -16, 0, 0, 3, 2), (228, 981, -16, 0, 0, 3, 2), (232, 1029, -16, 0, 0, 3, 2), (236, 1077, -16, 0, 0, 3, 2), (240, 1125, -16, 0, 0, 3, 2), (244, 1173, -16, 0, 0, 3, 2), (248, 1221, -16, 0, 0, 3, 2), (252, 1269, -16…
new [(200, 653, 34, 0, 1, 2, 2), (204, 657, -16, 0, 0, 3, 2), (208, 705, -16, 0, 0, 3, 2), (212, 753, -16, 0, 0, 3, 2), (216, 801, -16, 0, 0, 3, 2), (220, 849, -16, 0, 0, 3, 2), (224, 897, -16, 0, 0, 3, 2), (228, 945, -16, 0, 0, 3, 2), (232, 993, -16, 0, 0, 3, 2), (236, 1041, -16, 0, 0, 3, 2), (240, 1089, -16, 0, 0, 3, 2), (244, 1137, -16, 0, 0, 3, 2), (248, 1185, -16, 0, 0, 3, 2), (252, 1233, -16…
Shell cwd was reset to /w/project
```

</details>

**05:20 Runs Bash**

```sh
cd /tmp/s; sed -n 14,19p fix.py | cut -c1-200; grep -n "P0" fix.py | cut -c1-200; YW=0.5 LM0=8 P0=out/p62.pkl NOASLR=1 timeout 60 setarch -R venv/bin/python fix.py mv/a11.txt 4069 mv/n62.txt:4138:5106 64 0 1 1 f6t 40 | cut -c1-300
```

<details><summary>Result</summary>

```text
def go(p,CP,j0,LM):
    """plays p from the kept state before frame j0; -> (index reached, frames used, 'door'|'hit'|'behind'|'end')"""
    k=j0//CK; k=min(k,len(CP)-1); st,i,bi=CP[k]; del CP[k+1:]; cload(st); F.f_dead(); t=k*CK; pp=p+TAIL
    while t<len(pp):
        F.f_frame(int(pp[t])); t+=1; m=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x5e] or fram[0x74]==15 or fram[0xc3]<hp or fram[0x84]<cap: return bi,t,'hit'
13:P0=[int(x) for x in pickle.load(open(os.environ['P0'],'rb'))[0][1]] if os.environ.get('P0') else None
f6t reference 968 | behind at 10/14 (296 tries) | best []
[[(0, (10, 14, 'behind'))]]
Shell cwd was reset to /w/project
```

</details>

**05:20 Runs Bash**

```sh
cd /tmp/s; grep -n "LM=" fix.py | cut -c1-260; sed -i 's/t0=time.time(); LM=3; p=\[0\]\*int(os.environ.get("D0","0"))+list(q);/t0=time.time(); LM=int(os.environ.get("LM0","3")); p=[0]*int(os.environ.get("D0","0"))+(list(q) if not P0 else list(P0));/' fix.py; grep -c 'LM0' fix.py; for i in 1 2; do YW=0.5 LM0=8 P0=out/p62.pkl NOASLR=1 timeout 110 setarch -R venv/bin/python fix.py mv/a11.txt 4069 mv/…
```

<details><summary>Result</summary>

```text
28:    R=random.Random(sd); t0=time.time(); LM=3; p=list(q); CP=[(base,0,0)]; b=go(p,CP,0,LM); bestCP=list(CP); n=0; last=0; back=25.0; res=[]; lg=[(0,b)]
48:            if b[2]!='door': LM=min(LM+2,MXL); b=go(p,(CP:=[(base,0,0)]),0,LM); bestCP=CP
0
f621 reference 968 | behind at 225/265 (8955 tries) | best []
[[(28, (216, 238, 'behind')), (30, (217, 241, 'behind')), (33, (219, 247, 'behind')), (41, (222, 256, 'behind')), (46, (224, 262, 'behind')), (48, (225, 265, 'behind'))]]
f622 reference 968 | behind at 225/266 (9322 tries) | best []
[[(26, (216, 238, 'behind')), (27, (217, 241, 'behind')), (30, (219, 247, 'behind')), (40, (222, 256, 'behind')), (44, (224, 262, 'behind')), (46, (225, 265, 'behind'))]]
Shell cwd was reset to /w/project
```

</details>

**05:21 Opus**

fix.py never read my start value; only fix3.py does. So the earlier "wait 5" runs with it tested nothing. I'm patching it.

**05:21 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/fix.py').read()
s=s.replace('LM=3; p=list(q);','LM=int(os.environ.get("LM0","3")); p=[0]*int(os.environ.get("D0","0"))+(list(P0) if P0 else list(q));'); open('/tmp/s/fix.py','w').write(s)
E
grep -c LM0 fix.py; for i in 1 2; do YW=0.5 LM0=8 P0=out/p62.pkl NOASLR=1 timeout 110 setarch -R venv/bin/python fix.py mv/a11.txt 4069 mv/n62.txt:4138:5106 64 0 50 1 f62$i 40 > f62$i.log 2>&1 & done; wait; cut -c1-600 f621.log f622.log
```

<details><summary>Result</summary>

```text
1
f621 reference 968 | other door at 968/979 (5975 tries) | best []
[[(9, (954, 969, 'behind')), (9, (956, 971, 'behind')), (9, (957, 972, 'behind')), (10, (959, 974, 'behind')), (10, (962, 977, 'behind')), (10, (968, 979, 'other door'))]]
f622 reference 968 | other door at 968/979 (5974 tries) | best []
[[(9, (954, 969, 'behind')), (9, (956, 971, 'behind')), (9, (957, 972, 'behind')), (10, (959, 974, 'behind')), (10, (962, 977, 'behind')), (10, (968, 979, 'other door'))]]
Shell cwd was reset to /w/project
```

</details>

**05:22 Opus**

It gets through in 979 frames; I'd named the wrong target door, since 6.2 leads to a.2. Running again with the right one.

**05:22 Runs Bash**

```sh
cd /tmp/s; for i in 1 2; do YW=0.5 LM0=8 P0=out/p62.pkl NOASLR=1 timeout 110 setarch -R venv/bin/python fix.py mv/a11.txt 4069 mv/n62.txt:4138:5106 a2 0 60 1 f62$i 40 > f62$i.log 2>&1 & done; wait; cut -c1-500 f621.log f622.log; venv/bin/python - <<'E'
import pickle
for n in ('f621','f622'):
    d=pickle.load(open(f'/tmp/s/out/fix_{n}.pkl','rb')); print(n,[(z[0],[int(v) for v in z[2][:12]]) for z in d[:3]])
E
```

**05:22 Runs Bash**

```sh
cd /tmp/s; cat ab/put.py | head -20 | cut -c1-300; cat ab/build.py | head -40 | cut -c1-200; venv/bin/python - <<'E'
import pickle
r=pickle.load(open('/tmp/s/ab/a10.res','rb'))
print([tuple(x) for x in r['rows']][-6:], r['msg'])
r=pickle.load(open('/tmp/s/ab/a9.res','rb')); print([tuple(x) for x in r['rows']])
E
```

<details><summary>Result</summary>

```text
f621 reference 968 | door at 969/977 (3363 tries) | best [977, 977, 977]
f622 reference 968 | door at 969/977 (3366 tries) | best [977, 977, 977]
f621 [(977, [4054, 99, 4, 2, 2, 249, 36, 0, 10, 2, 2, 4]), (977, [4054, 99, 4, 2, 2, 249, 36, 0, 10, 2, 2, 4]), (977, [4054, 99, 4, 2, 2, 249, 36, 0, 10, 2, 2, 4])]
f622 [(977, [4054, 99, 4, 2, 2, 249, 36, 0, 10, 2, 2, 4]), (977, [4054, 99, 4, 2, 2, 249, 36, 0, 10, 2, 2, 4]), (977, [4054, 99, 4, 2, 2, 249, 36, 0, 10, 2, 2, 4])]
Shell cwd was reset to /w/project
```

</details>

[Previous](together-03.md) · [Next](together-05.md)
