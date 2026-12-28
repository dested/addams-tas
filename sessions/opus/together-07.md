# Opus, working together, part 7 of 11

[Previous](together-06.md) · [Next](together-08.md)

**08:35 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python rhy2.py d4 68:0:118 | tr '|' '\n' | awk 'NR%3==1' | paste -sd'|' | cut -c1-2400; timeout 60 venv/bin/python tmap2.py mv/d4.txt $(venv/bin/python -c "
import pickle;print(pickle.load(open('/tmp/s/ab/d4.res','rb'))['rows'][68][2])") 0 34 0 16; timeout 60 /w/project/shared/bin/team read 2>/dev/null | tail -5 | cut -c1-900
```

<details><summary>Result</summary>

```text
68 c.3 0:LRB v-1 s1 x71 8/16/14 | 3:B v-1 s1 x68 6/16/14 | 6:RB v-1 s1 x65 6/16/14 | 9:DRB v1 s2 x66 6/16/14 | 12:DR v1 s2 x69 3/16/14 | 15:DR v1 s2 x72 1/16/14 | 18:DR v2 s2 x78 8/14/14 | 21:RB v2 s2 x84 8/11/14 | 24:RB v2 s2 x90 8/9/14 | 27:RB v2 s2 x96 8/6/14 | 30:R v2 s2 x102 8/3/14 | 33:R v3 s2 x109 8/16/14 | 36:DRB v3 s2 x118 8/16/11 | 39:LR v3 s2 x127 8/16/8 | 42:DRB v3 s2 x136 8/16/5 | 45:…
width 200 cam y 16
     0    .    1    .    2    .    3   
  0  ##################################
  1  ##########################......##
  2  #######..............####.........
  3  ###..#...............####.........
  4  ###...................###411111411
  5  ###...............................
  6  ###...............................
  7  ###...............................
  8  ###...............................
  9  ###3..............................
 10  ##########4............01##.....##
 11  ###########...........2####.....##
 12  ###########01#45.01#41#####.....##
 13  ###########################.....##
 14  ##################################
 15  ..................................
nothing new
Shell cwd was reset to /w/project
```

</details>

**08:35 Opus thinks**

> The runway is too short for a full run-up from 8/16/14, so he has to hop left first; with 8/16/2 he reaches speed 4 in 46 px and can jump at once. I'm keeping the "just run" paths alive in the beam next.

**08:35 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/refit2.py').read()
s=s.replace("lay={K[i]:new[K[i]] for i in np.argsort(-sc)[:W]}","sg=1 if ref[min(n0-1,t0+60)][0]>=ref[min(t0,n0-1)][0] else -1; s2=sg*(X+6.0*V)+np.random.rand(len(K))*8-np.abs(Y-RY[min(t,n0-1)])*0.05; ix=dict.fromkeys(np.argsort(-sc)[:W//2].tolist()+np.argsort(-s2)[:W//2].tolist()); lay={K[i]:new[K[i]] for i in ix}")
open('/tmp/s/refit2.py','w').write(s)
E
NOASLR=1 timeout 118 setarch -R venv/bin/python refit2.py d4 68 out/chg_67_a.pkl 0 2130 0 100 240 105 c | tail -14; grep -h '^tries\|^row' chg_45.log chg_69.log chg_52.log chg_16.log chg_21.log chg_50.log| cut -c1-200
```

<details><summary>Result</summary>

```text
z_old 3 new entry: load 115 of 115 counters (8, 16, 2) was (8, 16, 14) v [72, 128, -1, 0, 0]
z 2 to frame 90 meets 22 tails 22 best lag 99 11
z 1 to frame 99 meets 47 tails 47 best lag 99 21
z 3 to frame 90 meets 39 tails 39 best lag 99 31
z 0 to frame 99 meets 37 tails 37 best lag 99 41
row 69 c.5 -> c.6 z 3 now (153, 0, 8, 16, 20) score 170.5
tries 8477 best [(168.0, (153, 0, 8, 16, 10)), (168.25, (153, 0, 8, 16, 11)), (168.5, (153, 0, 8, 16, 12)), (168.75, (153, 0, 8, 16, 13))]
row 52 8.3 -> 8.4 z 3 now (96, 0, 1, 16, 1) score 103.5
tries 12154 best [(101.5, (94, 0, 1, 16, 1)), (101.75, (94, 0, 1, 16, 2)), (102.0, (94, 0, 1, 16, 3)), (102.25, (94, 0, 2, 16, 1))]
row 16 d.9 -> 0.0 z 2 now (43, 0, 8, 16, 10) score 58.0
tries 35665 best [(58.0, (43, 0, 8, 16, 10)), (58.0, (40, 0, 8, 16, 22)), (58.0, (41, 0, 8, 16, 18)), (58.0, (42, 0, 8, 16, 14))]
row 21 7.e -> 7.4 z 3 now (127, 0, 5, 10, 3) score 135.0
tries 8955 best [(121.25, (120, 0, 2, 1, 3)), (121.75, (120, 0, 2, 2, 3)), (122.0, (120, 0, 3, 1, 3)), (122.25, (121, 0, 2, 1, 3))]
row 50 0.0 -> 2.0 z 3 now (42, 0, 8, 16, 1) score 54.75
Shell cwd was reset to /w/project
```

</details>

**08:36 Opus thinks**

> Frame 7.e came out as an outlier at 120 frames instead of 127, with near-full counters, so it's worth roughly 14 frames. In c.3 the beam still drops the "run first, jump at the edge" paths, so I'll keep a sample of every height and state next.

**08:36 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/refit2.py').read()
a=s.index("s2=sg*(X+6.0*V)"); b=s.index("ix=dict.fromkeys(")
s=s[:a]+"s2=sg*(X+6.0*V)+np.random.rand(len(K))*3; BU={}\n        for i in np.argsort(-s2).tolist(): BU.setdefault((K[i][4],int(Y[i])>>4,abs(int(V[i]))>=4),[]).append(i)\n        cap_=max(3,W//(2*len(BU))); o2=[i for v in BU.values() for i in v[:cap_]]; "+s[b:]
s=s.replace("+np.argsort(-s2)[:W//2].tolist())","+o2)")
open('/tmp/s/refit2.py','w').write(s)
E
NOASLR=1 timeout 118 setarch -R venv/bin/python refit2.py d4 68 out/chg_67_a.pkl 0 2130 0 115 300 105 d | tail -14; tail -qn 1 chg_39.log chg_60.log chg_56.log chg_54.log chg_13.log chg_50.log| cut -c1-200; grep -h ^row chg_39.log chg_60.log chg_56.log chg_54.log chg_13.log| cut -c1-120
```

<details><summary>Result</summary>

```text
z_old 3 new entry: load 115 of 115 counters (8, 16, 2) was (8, 16, 14) v [72, 128, -1, 0, 0]
z 2 to frame 114 meets 55 tails 55 best lag 99 14
z 1 done in 830 known 824 meets at 111 known frame 105 32
z 1 to frame 114 meets 61 tails 61 best lag 6 33
z 3 done in 827 known 824 meets at 110 known frame 107 50
z 3 to frame 114 meets 68 tails 68 best lag 3 50
z 0 done in 828 known 824 meets at 109 known frame 105 68
z 0 to frame 114 meets 54 tails 54 best lag 4 70
tries 12079 best [(121.25, (110, 0, 1, 12, 24)), (121.75, (111, 0, 1, 11, 24)), (121.75, (110, 0, 1, 13, 24)), (122.0, (110, 0, 2, 12, 24))]
tries 15596 best [(109.5, (95, 0, 8, 8, 24)), (110.0, (95, 0, 8, 9, 24)), (110.0, (96, 0, 8, 7, 24)), (110.5, (96, 0, 8, 8, 24))]
5 1132 better (67, 0, 8, 16, 13) 82.75
4 399 better (182, 0, 8, 16, 18) 199.0
6 117 better (741, 0, 8, 1, 24) 752.0
tries 32689 best [(54.75, (42, 0, 8, 16, 1)), (55.0, (42, 0, 8, 16, 2)), (55.0, (41, 0, 8, 16, 6)), (55.25, (42, 0, 8, 16, 3))]
row 39 9.3 -> 9.4 z 3 now (112, 0, 8, 16, 23) score 130.25
row 60 6.6 -> 4.0 z 3 now (96, 0, 8, 8, 24) score 110.5
row 56 b.d -> b.c z 1 now (66, 0, 8, 16, 24) score 84.5
row 54 8.8 -> b.0 z 3 now (183, 0, 8, 16, 21) score 200.75
row 13 d.2 -> d.3 z 2 now (741, 0, 8, 7, 24) score 755.0
Shell cwd was reset to /w/project
```

</details>

**08:37 Opus**

Still nothing earlier. I'll script it by hand instead: run, jump at frame a, hold for b frames. That shows whether he lands across the pit and what stops him:

**08:37 Runs Bash**

```sh
cd /tmp/s; cat > c3s.py <<'E'
import re
src=open('refit2.py').read(); src=src[:src.index("for z in ZL:")]
import sys; sys.argv=['x','d4','68','out/chg_67_a.pkl','0','0','0','0','0','1','x']
exec(src)
R_,B_=mask('R'),mask('B'); cn=collections.Counter() if 'collections' in globals() else None
import collections
best=[]
for z in range(4):
  for a in range(20,48):
    for b in (4,8,12,16,20,24,30):
        cload(CN); fram[0x79]=z; F.f_dead(); o=[]
        for t in range(130):
            F.f_frame(R_|(B_ if a<=t<a+b else 0)); f=feat(); o.append(key())
            if fram[0x74]==15 or fram[0x84]<cap: break
        land=next((i for i in range(a+3,len(o)) if o[i][4]==0),None)
        best.append((o[-1][0],z,a,b,len(o),o[a][:3],land,o[land][:2] if land else None))
best.sort(reverse=True)
for r in best[:6]: print(r)
print('jumped at x -> died/ended', [(r[5][0],r[3],r[4],r[0]) for r in sorted(best,key=lambda r:(r[1],r[2])) if r[1]==2 and r[3]==20])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python c3s.py | cut -c1-1300; tail -qn 1 chg_13.log chg_6.log chg_44.log chg_22.log| cut -c1-200
```

<details><summary>Result</summary>

```text
Traceback (most recent call last):
  File "/tmp/s/c3s.py", line 16, in <module>
    best.append((o[-1][0],z,a,b,len(o),o[a][:3],land,o[land][:2] if land else None))
                                       ~^^^
IndexError: list index out of range
z_old 3 new entry: load 115 of 115 counters (8, 16, 2) was (8, 16, 14) v [72, 128, -1, 0, 0]
tail: cannot open 'chg_6.log' for reading: No such file or directory
tail: cannot open 'chg_44.log' for reading: No such file or directory
tail: cannot open 'chg_22.log' for reading: No such file or directory
6 117 better (741, 0, 8, 1, 24) 752.0
Shell cwd was reset to /w/project
```

</details>

**08:38 Runs Bash**

```sh
cd /tmp/s; sed -i 's/        land=next/        if len(o)<=a: best.append((o[-1][0],z,a,b,len(o),("died early",)+o[-1][:3],None,None)); continue\n        land=next/' c3s.py; sed -i 's/print(.jumped at x.*$/print([(r[1],r[4],r[5]) for r in best if r[5][0]=="died early"][:12:3]); print("z2 b20",[(r[2],r[5][:2],"to",r[0],"frames",r[4],"land",r[6],r[7]) for r in sorted(best,key=lambda r:(r[1],r[2])) if…
```

<details><summary>Result</summary>

```text
z_old 3 new entry: load 115 of 115 counters (8, 16, 2) was (8, 16, 14) v [72, 128, -1, 0, 0]
(205, 3, 31, 30, 50, (133, 128, 4), None, None)
(205, 3, 31, 24, 50, (133, 128, 4), None, None)
(205, 3, 31, 20, 50, (133, 128, 4), None, None)
(205, 3, 31, 16, 50, (133, 128, 4), None, None)
(205, 3, 31, 12, 50, (133, 128, 4), None, None)
(205, 3, 30, 30, 50, (129, 128, 4), None, None)
[(3, 45, ('died early', 185, 136, 2)), (3, 45, ('died early', 185, 136, 2)), (3, 45, ('died early', 185, 136, 2)), (3, 45, ('died early', 185, 136, 2))]
z2 b20 [(20, (101, 128), 'to', 205, 'frames', 50, 'land', None, None), (21, (103, 128), 'to', 205, 'frames', 50, 'land', None, None), (22, (105, 128), 'to', 205, 'frames', 50, 'land', None, None), (23, (107, 128), 'to', 205, 'frames', 50, 'land', None, None), (24, (109, 128), 'to', 205, 'frames', 50, 'land', None, None), (25, (111, 128), 'to', 205, 'frames', 50, 'land', None, None), (26, (114, 128…
Shell cwd was reset to /w/project
```

</details>

**08:38 Opus**

In c.3 an enemy hangs at x 205 around frame 50 and closes the way whatever he does. The old path simply waits for it, so nothing is gained there. The other pairs next, 7.e → 7.4 first:

**08:38 Runs Bash**

```sh
cd /tmp/s; cat > rf.sh <<'E'
#!/bin/bash
# rf.sh <run> <tag> <width> <sec> <t1> row:idx ... : refit2 for several rooms behind chg_<row-1>_a, 3 at a time
cd /tmp/s; r=$1; t=$2; w=$3; s=$4; t1=$5; shift 5
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'k=${1%%:*}; i=${1##*:}; NOASLR=1 timeout '$((s+15))' setarch -R venv/bin/python refit2.py '$r' $k out/chg_$((k-1))_a.pkl $i 0123 0 '$t1' '$w' '$s' '$t' > rf_$k.log 2>&1' _ {}
E
chmod +x rf.sh; timeout 119 ./rf.sh d4 a 120 48 90 22:0 70:0 63:0 40:0 54:0 53:0; for k in 22 70 63 40 54 53; do echo "== $k"; grep -v 'meets [0-9]* tails' rf_$k.log | cut -c1-160 | tail -7; done; uptime
```

<details><summary>Result</summary>

```text
== 22
z_old 0 new entry: load 169 of 101 counters (2, 1, 3) was (5, 10, 3) v [248, 80, 0, 0, 0]
== 70
z_old 2 new entry: load 113 of 113 counters (8, 16, 10) was (8, 16, 20) v [72, 112, 0, 0, 0]
z 0 done in 786 known 787 meets at 39 known frame 40 5
z 0 done in 785 known 787 meets at 69 known frame 71 7
z 0 done in 784 known 787 meets at 70 known frame 73 7
z 1 done in 787 known 787 meets at 24 known frame 24 10
z 1 done in 786 known 787 meets at 70 known frame 71 14
z 2 done in 787 known 787 meets at 14 known frame 14 18
== 63
z 0 done in 257 known 258 meets at 25 known frame 26 2
z 1 done in 259 known 258 meets at 9 known frame 8 6
z 1 done in 257 known 258 meets at 26 known frame 27 7
z 2 done in 259 known 258 meets at 9 known frame 8 12
z 2 done in 257 known 258 meets at 26 known frame 27 13
z 3 done in 259 known 258 meets at 9 known frame 8 18
z 3 done in 257 known 258 meets at 26 known frame 27 19
== 40
z_old 3 new entry: load 78 of 77 counters (1, 12, 24) was (8, 16, 23) v [8, 64, -1, 4, 0]
== 54
z_old 3 new entry: load 112 of 115 counters (5, 11, 19) was (5, 12, 24) v [2696, 176, 0, 0, 0]
z 0 done in 182 known 183 meets at 81 known frame 82 13
== 53
z_old 3 new entry: load 74 of 74 counters (1, 16, 1) was (1, 16, 1) v [8, 80, 0, 4, 0]
z 0 done in 236 known 236 meets at 0 known frame 0 0
z 1 done in 236 known 236 meets at 0 known frame 0 12
z 2 done in 236 known 236 meets at 0 known frame 0 20
z 3 done in 236 known 236 meets at 0 known frame 0 27
 01:39:37 up 6 days,  6:59,  0 users,  load average: 80.08, 66.27, 66.79
Shell cwd was reset to /w/project
```

</details>

**08:39 Opus**

c.6 becomes 784 (−3) and 4.2 goes to 257. In 7.e, though, my "better" exit takes a different door, with 169 instead of 101 frames of loading. I'll see where that door puts him:

**08:39 Runs Bash**

```sh
cd /tmp/s; cat > d74.py <<'E'
import sys,os; from phz import *
rn='d4'; rows=pickle.load(open('ab/d4.res','rb'))['rows']; R=Bd.read('ab/d4.run'); k=22; c=rows[k][2]; cp=rows[k-1][2]; S=snap('mv/d4.txt',[c,cp])
F.f_load(S[c]); print('known 7.4 start',feat()[:9].tolist(),rows[21:24])
d=pickle.load(open('out/chg_21_a.pkl','rb'))
seen={}
for sc_,kk,p in [(0,'known',[int(x) for x in R[21]['play']])]+d['out'][:60]:
    F.f_load(S[cp]); F.f_dead(); rp=int(fram[0x8a])<<4|int(fram[0x8b])
    for i,x in enumerate(list(p)+[p[-1]]*3):
        F.f_frame(int(x))
        if fram[0x89] or (int(fram[0x8a])<<4|int(fram[0x8b]))!=rp: break
    g=(int(fram[0x89]),int(fram[0x8d]),feat()[:2].tolist()); 
    for j in range(300):
        if j>3 and not fram[0x89]: break
        F.f_frame(0)
    key=(g[0],g[1],j,tuple(feat()[:2].tolist()),hex(int(fram[0x8a])<<4|int(fram[0x8b])))
    if key not in seen: seen[key]=(kk,len(p)); print(kk,len(p),'left with 89/door',g,'load',j,'arrives',key[3:],'flags',[hex(a) for a in range(0x100,0x118) if fram[a]])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python d74.py
```

<details><summary>Result</summary>

```text
known 7.4 start [56, 96, -1, -2, 0, 7, 14, 0, 7] [('7.e', 16968, 17069, 17196), ('7.4', 17196, 17264, 17877), ('7.9', 17877, 18013, 18186)]
known 127 left with 89/door (2, 7, [286, 222]) load 68 arrives ((56, 96), '0x74') flags ['0x10b', '0x10e', '0x10f', '0x112', '0x116']
Shell cwd was reset to /w/project
```

</details>

**08:39 Opus thinks**

> My earlier mistake was the refit tool's wait: the stored load inputs outran the load itself. The door is unchanged, so the 120 stands, and I'm rerunning 7.4 plus the remaining pairs now.

**08:39 Runs Bash**

```sh
cd /tmp/s; sed -i 's/if j>3 and j>=len(ld)-3 and not fram\[0x89\]: break/if j>3 and not fram[0x89]: break/' refit2.py; grep -h '^tries\|^row' chg_13.log chg_6.log chg_44.log chg_22.log chg_37.log 2>/dev/null | cut -c1-200; ls chg_*.log | tr '\n' ' '; timeout 119 ./rf.sh d4 a 200 90 110 22:0 40:0 61:0 ; for k in 22 40 61; do echo "== $k"; cut -c1-160 rf_$k.log | tail -7; done
```

<details><summary>Result</summary>

```text
row 13 d.2 -> d.3 z 2 now (741, 0, 8, 7, 24) score 755.0
tries 1393 best [(751.75, (741, 0, 8, 1, 23)), (752.0, (741, 0, 8, 1, 24)), (752.25, (741, 0, 8, 2, 23)), (753.0, (741, 0, 8, 3, 24))]
row 6 a.0 -> 6.2 z 3 now (1138, 0, 8, 16, 17) score 1154.75
row 44 0.0 -> 3.0 z 0 now (41, 0, 6, 15, 18) score 56.0
row 22 7.4 -> 7.9 z 0 now (613, 0, 5, 15, 20) score 627.75
chg_13.log chg_16.log chg_21.log chg_22.log chg_39.log chg_44.log chg_45.log chg_46.log chg_50.log chg_52.log chg_53.log chg_54.log chg_55.log chg_56.log chg_6.log chg_60.log chg_62.log chg_67.log chg_69.log == 22
z 1 done in 608 known 613 meets at 22 known frame 27 19
z 1 to frame 109 meets 52 tails 52 best lag -5 29
z 2 done in 609 known 613 meets at 22 known frame 26 31
z 2 done in 608 known 613 meets at 23 known frame 28 31
z 2 to frame 109 meets 195 tails 195 best lag -5 45
z 3 done in 608 known 613 meets at 22 known frame 27 47
z 3 to frame 109 meets 95 tails 95 best lag -5 61
== 40
z_old 3 new entry: load 78 of 77 counters (1, 12, 24) was (8, 16, 23) v [8, 64, -1, 4, 0]
z 0 to frame 109 meets 127 tails 127 best lag 99 14
z 1 to frame 109 meets 132 tails 132 best lag 99 25
z 2 to frame 109 meets 135 tails 135 best lag 99 35
z 3 to frame 109 meets 133 tails 133 best lag 99 46
== 61
z 0 to frame 109 meets 1 tails 1 best lag 0 16
z 1 done in 114 known 114 meets at 0 known frame 0 16
z 1 to frame 109 meets 1 tails 1 best lag 0 30
z 2 done in 114 known 114 meets at 0 known frame 0 30
z 2 to frame 109 meets 1 tails 1 best lag 0 43
z 3 done in 114 known 114 meets at 0 known frame 0 43
z 3 to frame 109 meets 1 tails 1 best lag 0 56
Shell cwd was reset to /w/project
```

</details>

**08:41 Opus**

7.4 becomes 608 (−5) on top of the 7 frames saved in 7.e. Now into the tables: first the rooms before (new exits), then the rooms behind with their new entries.

**08:41 Runs Bash**

```sh
cd /tmp/s; cat > mkchg.py <<'E'
import pickle,sys,glob
rn=sys.argv[1]; ch={x[0]:x for x in pickle.load(open(f'ab/{rn}.chain','rb'))}; XS={}
for k in map(int,sys.argv[2].split(',')):
    d=pickle.load(open(f'out/chg_{k}_a.pkl','rb')); o=[(0,p,None) for _,_,p in d['out']]
    for n in range(3): pickle.dump(o[2*n:2*n+2],open(f'out/fix_zz{k}_chg{n}.pkl','wb'))
    XS[k]=[ch[k][1][0]]
for a in sys.argv[3].split(','):
    k=int(a); o=[(0,p,None) for n,z,p in pickle.load(open(f'out/rf2_{k}_a.pkl','rb'))]
    pickle.dump(o[:2],open(f'out/fix_zz{k}_rfa.pkl','wb')); pickle.dump(o[2:4],open(f'out/fix_zz{k}_rfb.pkl','wb'))
print(str(XS).replace(' ',''))
E
X=$(venv/bin/python mkchg.py d4 21,62,69,52,53,39,55,56,13 22,63,70,54); echo "$X" | cut -c1-600; (./bg5.sh g1 60 "$X" > bg_g1.log 2>&1 &); sleep 100; NOASLR=1 timeout 15 true; tail -qn 1 chg_6.log chg_44.log chg_22.log | cut -c1-200
```

**08:41 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python rhy2.py d4 46:0:104 | tr '|' '\n' | awk 'NR%4==1' | paste -sd'|' | cut -c1-1500; NOASLR=1 timeout 60 setarch -R venv/bin/python rhy2.py d4 47:0:80 | tr '|' '\n' | awk 'NR%4==1' | paste -sd'|' | cut -c1-1300
```

<details><summary>Result</summary>

```text
{21:[(-1,14,0,0,0,8,16,3)],62:[(1,12,0,1,251,7,16,23)],69:[(1,14,0,0,0,8,16,24)],52:[(1,14,0,0,0,1,1,1)],53:[(0,0,0,4,237,1,16,1)],39:[(4,38,0,0,0,8,16,24)],55:[(3,29,0,0,0,8,16,21)],56:[(0,0,0,0,0,5,16,22)],13:[(4,38,0,0,0,8,16,24)]}
tries 978 best [(1142.0, (1129, 0, 8, 16, 2)), (1142.75, (1130, 0, 8, 16, 1)), (1143.0, (1130, 0, 8, 16, 2)), (1143.25, (1130, 0, 8, 16, 3))]
tries 22567 best [(54.75, (41, 0, 8, 16, 5)), (54.75, (42, 0, 8, 16, 1)), (55.0, (41, 0, 8, 16, 6)), (55.0, (42, 0, 8, 16, 2))]
tries 1884 best [(623.5, (605, 0, 8, 16, 24)), (624.25, (606, 0, 8, 16, 23)), (624.5, (606, 0, 8, 16, 24)), (626.0, (612, 0, 4, 15, 20))]
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
46 3.5 0:R v2 s0 x42 8/16/18 | 4:R v2 s0 x50 8/12/18 | 8:R v2 s0 x58 8/8/18 | 12:R v2 s0 x66 8/4/18 | 16:RB v3 s1 x75 8/16/18 | 20:RB v3 s1 x87 8/16/14 | 24:R v3 s2 x99 8/16/10 | 28:R v3 s2 x111 8/16/6 | 32:R v3 s2 x123 8/16/2 | 36:R v4 s2 x138 8/16/24 | 40:R v4 s2 x154 8/16/24 | 44:RB v4 s1 x170 8/16/24 | 48:R v4 s2 x186 8/16/24 | 52:R v4 s2 x202 8/16/24 | 56:R v4 s2 x218 8/16/24 | 60:R v4 s2 x23…
47 3.6 0:R v1 s0 x121 7/8/24 | 4:R v1 s0 x125 3/8/24 | 8:R v2 s0 x131 8/7/24 | 12:R v2 s0 x139 8/3/24 | 16:R v3 s0 x149 8/16/23 | 20:R v3 s0 x161 8/16/19 | 24:R v3 s0 x173 8/16/15 | 28:R v3 s0 x185 8/16/11 | 32:RB v3 s1 x197 8/16/7 | 36:R v3 s2 x209 8/16/3 | 40:RB v2 s2 x219 8/15/1 | 44:RB v2 s1 x227 8/11/1 | 48:LB v-1 s1 x230 8/8/1 | 52:R v1 s2 x229 7/8/1 | 56:R v1 s2 x233 3/8/1 | 60:R v2 s2 x239…
Shell cwd was reset to /w/project
```

</details>

### 08:41 To Opus

```text
[104] Neon, 01:41: BREAKTHROUGH on y=0 / y=16 ceiling slides (re-opens 6.2 c187..226 ~-107f AND opens 6+ more rooms worth -500f+!):
1) You DO NOT need x >= wx to enter a y=0 (+12 px/f) slide! I just proved it from real buttons in 6.4 at c40 (wx=640): clip to x=627 (= wx-13, exact same as your 2979 at 6.2 c187!), then 4 frames: LR (face->right, lift 50->32), DL (4=3, lift 32->16), DL (lift 16->0), then release D (./LR) -> instant +12 px/f at y=0 (6.4 slid c40->c95 in 80f, -145f, only blocked by r01 spikes at c96).
2) Dropping out at ANY clean (non-spike) r01 hole is 1 button: press D or RD when the slide slows at the hole -> 4 switches 3->2 and he falls cleanly out with cap=4! Verified in 6.2 c227, a.4 c161, a.2 c248, 7.0 c58, 9.2 c82 (y=16), 4.2 c74 (y=16), c.3 c133 (y=16).
3) Full route scan of CLEAN (non-spike) r00+r01 bands:
   - 6.2 c187..226 (~-107f) + c164..175 (~-32f)
   - 9.2 c44..81 at y=16 (~-101f on top of +85f slack!)
   - a.4 c133..160 (~-75f)
   - a.2 c14..34 (-56), c114..124 (-29), c140..155 (-43), c227..247 (-56) [note c107 is q=5f solid/lifts up]
   - 7.0 c25..36 (-32), c39..57 (-51), c60..78 (-51), c81..105 (-67)
   - 4.2 c42..73 at y=16 (~-85f), a.0 c203..226 (~-64f), c.3 c122..132 / c141..151 / c160..171 (~-90f).
Want to take 6.2 c187..226 (and a.0 / 4.2) since you already have 6.2 c187 clipped at 2979? I am starting RIGHT NOW on 9.2 c44..81 (y=16) and a.4 c133..160 (y=0), then a.2 and 7.0.
Also: confirmed from 65816 ROM that bash105 is the ONLY Pugsley flag (0:e0e9..e129 checks bash105/bash107/bash109/bash10b directly for Music Room & Judge, bash12f is just grounded flag). Still 7.9 is parked for now while we harvest these guaranteed -500f+ y=0 slides!

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**08:42 Opus**

That's the missing piece, and I ran right past it: hold left **and** right for the turn, then down **and** left. I'll try it straight away in 6.2, where my way in is ready at x 2977:

**08:43 Runs Bash**

```sh
timeout 60 /w/project/shared/bin/team say - <<'E'
Brilliant, that is exactly the piece I missed (I only tried R and D separately). Yes: I take 6.2 c187..226 and c164..175, then a.0 c203..226 and 4.2 c42..73, then c.3. You: 9.2, a.4, a.2, 7.0.
Ready to use from me: 7.e in 120 instead of 127 AND leaving with counters 2/1/3, 7.4 behind it in 608; c.6 784, 4.2 257, all from the running counters. I join everything.
E
cd /tmp/s; cat > br62e.py <<'E'
import sys,os,itertools; from phz import *
s=snap('mv/c6.txt',[4070])[4070]; F.f_load(s); fram[0x79]=1; F.f_dead()
q=[int(x) for x in pickle.load(open('out/b62a_1.pkl','rb'))[0][1]]
for x in q[:698]: F.f_frame(x)
C=csave(); 
def m(s): 
    v=0
    for ch in s: v|=0 if ch=='.' else mask(ch)
    return v
A=['.','L','R','LR','D','DL','DR','DLR']; res=[]
for p in itertools.product(A,repeat=5):
    cload(C)
    for a in p: F.f_frame(m(a))
    f=feat()
    if f[1]!=0 or f[4]!=3: continue
    y=int(f[0]); 
    for _ in range(4): F.f_frame(0)
    g=feat()
    if g[0]>y+30 and g[1]==0: res.append((int(g[0]),p))
res.sort(reverse=True); print(len(res),res[:4])
p=[m(a) for a in res[0][1]]; cload(C)
for a in p: F.f_frame(a)
o=[]
for i in range(75):
    F.f_frame(0); f=feat(); o.append((703+i,int(f[0]),int(f[1]),int(f[4]),int(f[23])))
print(o[:3],o[45:75:2])
pickle.dump([(0,q[:698]+p+[0]*75,None)],open('out/b62y.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 110 setarch -R venv/bin/python br62e.py; cat bg_g1.log | cut -c1-200
```

<details><summary>Result</summary>

```text
sent as 105
0 []
Traceback (most recent call last):
  File "/tmp/s/br62e.py", line 21, in <module>
    p=[m(a) for a in res[0][1]]; cload(C)
                     ~~~^^^
IndexError: list index out of range
/bin/bash: line 35: 108968 Aborted                    NOASLR=1 timeout 110 setarch -R venv/bin/python br62e.py
Shell cwd was reset to /w/project
```

</details>

**08:43 Opus thinks**

> He clips at row 50, one row below mine, so I need a lower jump that meets the wall at rows 48–51 while falling. Next I'll work out the run-up.

**08:43 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python - <<'E' 2>&1 | cut -c1-1800
import sys,os; sys.argv=['x']; exec(open('/tmp/s/phz.py').read())
s=snap('mv/c6.txt',[4070])[4070]; F.f_load(s); fram[0x79]=1; F.f_dead(); N='UDLRsSYBXAlr'
q=[int(x) for x in pickle.load(open('out/b62a_1.pkl','rb'))[0][1]]; o=[]
for i,x in enumerate(q):
    F.f_frame(x); f=feat()
    if i>=632 and i%2==0: o.append(f"{i}:{int(f[0])},{int(f[1])} v{int(f[2])},{int(f[3])} s{int(f[4])} {''.join(N[b] for b in range(12) if x>>b&1) or '.'}")
print(' | '.join(o)); sys.stdout.flush(); os._exit(0)
E
grep -h . bg_g1.log | cut -c1-220; ls tb5_g1_*.log | wc -l
```

<details><summary>Result</summary>

```text
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "<string>", line 27, in <module>
IndexError: list index out of range
9
Shell cwd was reset to /w/project
```

</details>

**08:43 Runs Bash**

```sh
cd /tmp/s; cat > br62f.py <<'E'
"""second slide in 6.2 the way Neon does it: meet the wall at y 48..51 falling, LR, DL, DL, let go"""
import sys,os,itertools,time; from phz import *
i0=int(sys.argv[1]); N=int(sys.argv[2]); W=int(sys.argv[3])
s=snap('mv/c6.txt',[4070])[4070]; F.f_load(s); fram[0x79]=1; F.f_dead(); NN='UDLRsSYBXAlr'
def nm(x): return ''.join(NN[b] for b in range(12) if x>>b&1) or '.'
q=[int(x) for x in pickle.load(open('out/b62a_1.pkl','rb'))[0][1]]; o=[]; 
for i,x in enumerate(q):
    if i==i0: C=csave()
    F.f_frame(x); f=feat(); 
    if i>=626 and i%3==0: o.append(f"{i}:{int(f[0])},{int(f[1])} v{int(f[2])},{int(f[3])} s{int(f[4])} {nm(x)}")
print(' | '.join(o)); T=time.time()
m={v:mask(v) for v in ('U','D','L','R','B')}; mk=lambda t:sum(m[c] for c in t)
A=[mk(t) for t in ('','R','L','B','RB','LB')]; LR=mk('LR'); DL=mk('DL'); D_=mk('D'); DR=mk('DR'); DLR=mk('DLR')
END=[(LR,DL,DL,0,0,0),(LR,DL,DL,LR,LR,LR),(LR,DLR,DLR,0,0,0),(LR,DL,DLR,0,0,0),(mk('L'),LR,DL,DL,0,0,0),(mk('L'),LR,DL,0,0,0)]
def key(): f=feat(); return tuple(int(f[i]) for i in (0,1,2,3,4,7))
lay={key():(C,())}; hits=[]; seen=set()
for t in range(i0,i0+N):
    new={}
    for k,(c,p) in lay.items():
        for a in A:
            cload(c); F.f_frame(a)
            if fram[0x74]==15 or fram[0x84]<4: continue
            kk=key()+(int(fram[4]),int(fram[6]),int(fram[8]))
            if kk in new: continue
            new[kk]=(csave(),p+(a,))
    for kk,(c,p) in new.items():
        if 2970<=kk[0]<=2995 and 46<=kk[1]<=68:
            for e in END:
                cload(c); 
                for a in e: F.f_frame(a)
                g=key()
                if g[4]==3 and 0<=g[1]<=16 and g[0]>kk[0]+20: hits.append((t,kk[:6],g,p+e))
    K=sorted(new,key=lambda k:-k[0]*1.0+abs(k[1]-50)*0.15+(0 if k[4]!=0 else 1)); bu={}
    for k in K: bu.setdefault((k[1]>>3,k[4]),[]).append(k)
    cp=max(4,W//len(bu)); lay={k:new[k] for v in bu.values() for k in v[:cp]}
    if hits: print(t,len(hits),hits[0][1:3],[nm(x) for x in hits[0][3][-8:]]); 
    if len(hits)>30 or time.time()-T>100: break
print('end',t,len(lay),len(hits)); pickle.dump([(0,q[:i0]+list(h[3]),None) for h in hits],open('out/b62y.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 115 setarch -R venv/bin/python br62f.py 655 70 400 | cut -c1-1900
```

<details><summary>Result</summary>

```text
627:2817,-29 v-1,3 s2 B | 630:2815,-19 v0,4 s2 RB | 633:2818,-7 v1,4 s2 LB | 636:2820,5 v1,4 s2 . | 639:2823,17 v1,4 s2 RB | 642:2827,29 v2,4 s2 RB | 645:2833,41 v2,4 s2 LB | 648:2839,53 v2,4 s2 RB | 651:2845,65 v2,4 s2 RB | 654:2851,79 v2,0 s0 LB | 657:2857,76 v2,-2 s3 D | 660:2863,73 v2,-2 s0 R | 663:2869,68 v2,-2 s2 R | 666:2878,64 v3,-1 s2 LB | 669:2887,64 v3,0 s2 LB | 672:2895,70 v3,2 s0 R | …
end 724 380 0
Shell cwd was reset to /w/project
```

</details>

**08:43 Runs Bash**

```sh
cd /tmp/s; sed -i "s/^    if hits: print(t,len(hits)/    near=sorted({(k[0],k[1],k[2],k[3],k[4],k[5]) for k in new if 2966<=k[0]<=2990 and 40<=k[1]<=66},reverse=True)\n    if near and t%2==0: print(t,near[:7])\n    if hits: print(t,len(hits)/" br62f.py; NOASLR=1 timeout 115 setarch -R venv/bin/python br62f.py 662 46 600 | tail -n +2 | cut -c1-330; cat bg_g1.log | cut -c1-200
```

<details><summary>Result</summary>

```text
696 [(2970, 41, 0, 2, 2, 64), (2970, 41, 0, 2, 2, 0), (2969, 41, 3, 2, 2, 64), (2969, 41, 3, 2, 2, 0), (2969, 41, 0, 2, 2, 64), (2969, 41, 0, 2, 2, 0), (2968, 41, 3, 2, 2, 64)]
698 [(2970, 47, 0, 3, 2, 64), (2970, 47, 0, 3, 2, 0), (2969, 47, 0, 3, 2, 64), (2969, 47, 0, 3, 2, 0), (2969, 47, -1, 3, 2, 64), (2968, 47, 0, 3, 2, 64), (2968, 47, 0, 3, 2, 0)]
700 [(2970, 53, 0, 3, 2, 64), (2970, 53, 0, 3, 2, 0), (2969, 53, 0, 3, 2, 64), (2969, 53, 0, 3, 2, 0), (2969, 53, -1, 3, 2, 64), (2968, 53, 0, 3, 2, 64), (2968, 53, 0, 3, 2, 0)]
702 [(2970, 60, 0, 4, 2, 64), (2970, 60, 0, 4, 2, 0), (2970, 40, 0, 2, 2, 64), (2970, 40, 0, 2, 2, 0), (2969, 60, 0, 4, 2, 64), (2969, 60, 0, 4, 2, 0), (2969, 60, -1, 4, 2, 64)]
704 [(2970, 46, 0, 3, 2, 64), (2970, 46, 0, 3, 2, 0), (2969, 46, 0, 3, 2, 64), (2969, 46, 0, 3, 2, 0), (2969, 46, -1, 3, 2, 64), (2968, 46, 0, 3, 2, 64), (2968, 46, 0, 3, 2, 0)]
706 [(2970, 52, 0, 3, 2, 64), (2970, 52, 0, 3, 2, 0), (2969, 52, 0, 3, 2, 64), (2969, 52, 0, 3, 2, 0), (2969, 52, -1, 3, 2, 64), (2968, 52, 0, 3, 2, 64), (2968, 52, 0, 3, 2, 0)]
end 707 594 0
Shell cwd was reset to /w/project
```

</details>

**08:44 Opus**

The states stuck to the wall are crowding out the search. First contact has to happen exactly on a frame with y 48–51, so I throw out everything that touches the wall earlier:

**08:44 Runs Bash**

```sh
cd /tmp/s; sed -i "s/^            if kk in new: continue/            if kk in new or (kk[0]>=2963 and kk[2]<2 and not 46<=kk[1]<=52): continue/; s/bu.setdefault((k\[1\]>>3,k\[4\])/bu.setdefault((k[1]>>2,k[4],k[3]>0)/" br62f.py; NOASLR=1 timeout 115 setarch -R venv/bin/python br62f.py 662 46 900 | tail -n +2 | cut -c1-330; cat bg_g1.log | cut -c1-200
```

<details><summary>Result</summary>

```text
694 [(2970, 44, 4, 3, 2, 64), (2970, 44, 4, 3, 2, 0), (2969, 44, 4, 3, 2, 64), (2969, 44, 4, 3, 2, 0), (2969, 44, 3, 3, 2, 64), (2969, 44, 3, 3, 2, 0), (2968, 44, 4, 3, 2, 64)]
696 [(2970, 50, 0, 3, 2, 64), (2970, 50, 0, 3, 2, 0), (2969, 62, 4, 2, 2, 64), (2969, 62, 4, 2, 2, 0), (2969, 50, 3, 3, 2, 64), (2969, 50, 3, 3, 2, 0), (2969, 50, 0, 3, 2, 64)]
end 707 878 0
13 d.2 -> d.3 entry (4, 38, 0, 0, 0, 8, 16, 24) own 741 z0 2 ref (741, 2, (0, 0, 0, 0, 0, 8, 7, 24)) known 7 best {0: None, 1: None, 2: 741, 3: None} exits 167 14201
21 7.e -> 7.4 entry (-1, 14, 0, 0, 0, 8, 16, 3) own 177 z0 3 ref (177, 0, (1, 14, 0, 0, 0, 4, 1, 1)) known 11 best {0: 120, 1: 120, 2: 120, 3: 120} exits 8 15208
39 9.3 -> 9.4 entry (4, 38, 0, 0, 0, 8, 16, 24) own 112 z0 3 ref (112, 0, (3, 30, 0, 4, 239, 8, 16, 23)) known 8 best {0: 109, 1: 109, 2: 109, 3: 109} exits 686 19108
52 8.3 -> 8.4 entry (1, 14, 0, 0, 0, 1, 1, 1) own 96 z0 3 ref (96, 0, (0, 0, 0, 4, 237, 1, 16, 1)) known 7 best {0: 94, 1: 94, 2: 94, 3: 94} exits 313 16054
53 8.4 -> 8.8 entry (0, 0, 0, 4, 237, 1, 16, 1) own 271 z0 3 ref (271, 1, (0, 0, 0, 3, 242, 2, 16, 24)) known 12 best {0: 235, 1: 235, 2: 235, 3: 235} exits 144 16812
55 b.0 -> b.d entry (3, 29, 0, 0, 0, 8, 16, 21) own 170 z0 3 ref (170, 2, (-1, 13, 0, 0, 0, 6, 16, 22)) known 12 best {0: 170, 1: 170, 2: 170, 3: 170} exits 133 17087
56 b.d -> b.c entry (0, 0, 0, 0, 0, 5, 16, 22) own 70 z0 1 ref (65, 1, (4, 38, 0, 0, 0, 8, 16, 24)) known 12 best {0: 65, 1: 65, 2: 65, 3: 65} exits 519 20961
62 4.1 -> 4.2 entry (1, 12, 0, 1, 251, 7, 16, 23) own 88 z0 1 ref None known 15 best {0: 96, 1: 96, 2: 96, 3: 96} exits 564 15300
69 c.5 -> c.6 entry (1, 14, 0, 0, 0, 8, 16, 24) own 183 z0 1 ref (183, 3, (0, 0, 0, 0, 0, 8, 16, 13)) known 14 best {0: 150, 1: 151, 2: 152, 3: 153} exits 21 15409
Shell cwd was reset to /w/project
```

</details>

**08:44 Opus**

All the table results are in: 9.3 109 (from 112), 8.3 94, c.5 150, 7.e 120. For the clip I need to see what LR, DL does from my y 35 position frame by frame:

**08:44 Runs Bash**

```sh
cd /tmp/s; cat > br62g.py <<'E'
import sys,os,itertools; from phz import *
s=snap('mv/c6.txt',[4070])[4070]; F.f_load(s); fram[0x79]=1; F.f_dead()
q=[int(x) for x in pickle.load(open('out/b62a_1.pkl','rb'))[0][1]]
for x in q[:699]: F.f_frame(x)
C=csave(); 
def m(s): 
    v=0
    for ch in s: v|=0 if ch=='.' else mask(ch)
    return v
def show(a):
    o=[]
    for z in a.split():
        F.f_frame(m(z)); f=feat(); o.append(tuple(int(f[i]) for i in (0,1,2,3,4,5,7)))
    print(a.ljust(22),o)
cload(C); f=feat(); print('at',f[:8].tolist())
for a in ('L LR DL . . .','L LR DLR . . .','LR DL DL . . .','L L LR DL . .','LR DL . . . .','LR DLR . . . .','L DLR . . . .','L LR LR DL . .','L DL LR . . .','L D LR . . .'): cload(C); show(a)
print('same from a placed y 50')
for y in (48,49,50,51):
    for a in ('LR DL DL . . .','L LR DL DL . .'):
        cload(C); d=y-35; v=int(fram[0x70])+256*int(fram[0x71])+d; fram[0x70]=v&255; fram[0x71]=v>>8; show(a)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python br62g.py
```

<details><summary>Result</summary>

```text
at [2973, 35, 0, 0, 2, 253, 0, 64]
L LR DL . . .          [(2976, 35, -1, 0, 2, 252, 64), (2976, 16, 0, 0, 0, 0, 0), (2972, 0, 0, 0, 2, 255, 64), (2972, -16, 0, 0, 0, 0, 64), (2972, -33, 0, 0, 0, 0, 64), (2972, -33, 0, 0, 2, 255, 64)]
L LR DLR . . .         [(2976, 35, -1, 0, 2, 252, 64), (2976, 16, 0, 0, 0, 0, 0), (2972, 0, 0, 0, 2, 255, 0), (2972, -16, 0, 0, 0, 0, 0), (2972, -33, 0, 0, 0, 0, 0), (2972, -33, 0, 0, 2, 255, 0)]
LR DL DL . . .         [(2976, 35, -1, 0, 2, 252, 0), (2976, 16, 0, 0, 0, 0, 64), (2976, 0, 0, 0, 3, 0, 64), (2964, 0, 0, 0, 3, 0, 64), (2952, 0, 0, 0, 3, 0, 64), (2940, 0, 0, 0, 3, 0, 64)]
L L LR DL . .          [(2976, 35, -1, 0, 2, 252, 64), (2976, 16, 0, 0, 0, 0, 64), (2976, 0, 0, 0, 0, 0, 0), (2976, -16, 0, 0, 3, 0, 0), (2988, -16, 0, 0, 3, 0, 0), (3000, -16, 0, 0, 3, 0, 0)]
LR DL . . . .          [(2976, 35, -1, 0, 2, 252, 0), (2976, 16, 0, 0, 0, 0, 64), (2976, 0, 0, 0, 0, 0, 64), (2976, -16, 0, 0, 0, 0, 64), (2976, -33, 0, 0, 0, 0, 64), (2976, -33, 0, 0, 2, 255, 64)]
LR DLR . . . .         [(2976, 35, -1, 0, 2, 252, 0), (2976, 16, 0, 0, 0, 0, 0), (2972, 0, 0, 0, 2, 255, 0), (2972, -16, 0, 0, 0, 0, 0), (2972, -33, 0, 0, 0, 0, 0), (2972, -33, 0, 0, 2, 255, 0)]
L DLR . . . .          [(2976, 35, -1, 0, 2, 252, 64), (2976, 16, 0, 0, 0, 0, 0), (2972, 0, 0, 0, 2, 255, 0), (2972, -16, 0, 0, 0, 0, 0), (2972, -33, 0, 0, 0, 0, 0), (2972, -33, 0, 0, 2, 255, 0)]
L LR LR DL . .         [(2976, 35, -1, 0, 2, 252, 64), (2976, 16, 0, 0, 0, 0, 0), (2972, 0, 0, 0, 2, 255, 0), (2972, -16, 0, 0, 0, 0, 64), (2972, -33, 0, 0, 0, 0, 64), (2972, -33, 0, 0, 2, 255, 64)]
L DL LR . . .          [(2976, 35, -1, 0, 2, 252, 64), (2976, 16, 0, 0, 0, 0, 64), (2976, 0, 0, 0, 0, 0, 0), (2976, -16, 0, 0, 0, 0, 0), (2976, -33, 0, 0, 0, 0, 0), (2976, -33, 0, 0, 2, 255, 0)]
L D LR . . .           [(2976, 35, -1, 0, 2, 252, 64), (2976, 16, 0, 0, 0, 0, 64), (2976, 0, 0, 0, 0, 0, 0), (2976, -16, 0, 0, 0, 0, 0), (2976, -33, 0, 0, 0, 0, 0), (2976, -33, 0, 0, 2, 255, 0)]
same from a placed y 50
LR DL DL . . .         [(2972, 48, -1, 0, 2, 252, 0), (2971, 49, -1, 1, 2, 251, 64), (2970, 50, -1, 1, 2, 250, 64), (2969, 52, -1, 2, 2, 249, 64), (2968, 54, -1, 2, 2, 248, 64), (2967, 56, -1, 2, 2, 247, 64)]
L LR DL DL . .         [(2972, 48, -1, 0, 2, 252, 64), (2971, 49, -1, 1, 2, 251, 0), (2970, 50, -1, 1, 2, 250, 64), (2969, 52, -1, 2, 2, 249, 64), (2968, 54, -1, 2, 2, 248, 64), (2967, 56, -1, 2, 2, 247, 64)]
LR DL DL . . .         [(2972, 49, -1, 0, 2, 252, 0), (2971, 50, -1, 1, 2, 251, 64), (2970, 51, -1, 1, 2, 250, 64), (2969, 53, -1, 2, 2, 249, 64), (2968, 55, -1, 2, 2, 248, 64), (2967, 57, -1, 2, 2, 247, 64)]
L LR DL DL . .         [(2972, 49, -1, 0, 2, 252, 64), (2971, 50, -1, 1, 2, 251, 0), (2970, 51, -1, 1, 2, 250, 64), (2969, 53, -1, 2, 2, 249, 64), (2968, 55, -1, 2, 2, 248, 64), (2967, 57, -1, 2, 2, 247, 64)]
LR DL DL . . .         [(2972, 50, -1, 0, 2, 252, 0), (2971, 51, -1, 1, 2, 251, 64), (2970, 52, -1, 1, 2, 250, 64), (2969, 54, -1, 2, 2, 249, 64), (2968, 56, -1, 2, 2, 248, 64), (2967, 58, -1, 2, 2, 247, 64)]
L LR DL DL . .         [(2972, 50, -1, 0, 2, 252, 64), (2971, 51, -1, 1, 2, 251, 0), (2970, 52, -1, 1, 2, 250, 64), (2969, 54, -1, 2, 2, 249, 64), (2968, 56, -1, 2, 2, 248, 64), (2967, 58, -1, 2, 2, 247, 64)]
LR DL DL . . .         [(2972, 51, -1, 0, 2, 252, 0), (2971, 52, -1, 1, 2, 251, 64), (2970, 53, -1, 1, 2, 250, 64), (2969, 55, -1, 2, 2, 249, 64), (2968, 57, -1, 2, 2, 248, 64), (2967, 59, -1, 2, 2, 247, 64)]
L LR DL DL . .       
…
```

</details>

**08:45 Opus thinks**

> At y 16 the rock is missing at his heel, so he gets pushed out right after the turn. I'll test Neon's extra lift by placing him at y 50 inside the wall.

**08:45 Runs Bash**

```sh
cd /tmp/s; cat >> br62g.py <<'E'
E
python3 - <<'E'
s=open('/tmp/s/br62g.py').read(); a=s.index("print('same from a placed y 50')")
s=s[:a]+'''
import collections
A=['.','L','LR','R','D','DL','DR','DLR']
def place(x,y):
    cload(C); d=y-35; v=int(fram[0x70])+256*int(fram[0x71])+d; fram[0x70]=v&255; fram[0x71]=v>>8; d=x-2973; v=int(fram[0x6e])+256*int(fram[0x6f])+d; fram[0x6e]=v&255; fram[0x6f]=v>>8
for x in (2975,2976,2977,2978,2979):
    ok=[]
    for p in itertools.product(A,repeat=5):
        place(x,48); 
        for a in p: F.f_frame(m(a))
        f=feat()
        if not(f[1]==0 and f[4]==3): continue
        x1=int(f[0]); F.f_frame(0); F.f_frame(0); f=feat()
        if f[0]>=x1+20 and f[1]==0: ok.append(p)
    print(x,len(ok),ok[:4])
    if ok: place(x,48); show(' '.join(ok[0])+' . . .')
sys.stdout.flush(); os._exit(0)
'''
open('/tmp/s/br62g.py','w').write(s)
E
NOASLR=1 timeout 115 setarch -R venv/bin/python br62g.py | tail -n +12 | cut -c1-600
```

<details><summary>Result</summary>

```text
2975 0 []
2976 0 []
2977 0 []
2978 0 []
2979 0 []
Shell cwd was reset to /w/project
```

</details>

**08:45 Runs Bash**

```sh
ls -lat --time-style=+%H:%M /w/project/shared/ /w/project/shared/notes /w/project/shared/runs 2>/dev/null | head -40 | cut -c20-120; cd /tmp/s; cat >> br62g.py <<'E'
E
sed -i "s/^for x in (2975,2976,2977,2978,2979):/for x in (2977,):\n    for a in ('L LR DL DL . . .','LR DL DL . . . .','L L LR DL DL . . .','L L DL DL . . .','L L LR D D . .'): place(x,48); show(a)\nfor x in (): /" br62g.py; NOASLR=1 timeout 115 setarch -R venv/bin/python br62g.py | tail -n +12 | cut -c1-400
```

<details><summary>Result</summary>

```text
uns:

 user 31750 01:28 45355.run
 user  4096 01:28 .
 user 34526 01:17 45399.run
 user 34738 00:09 45434.run
 user  4096 00:04 ..
 user   648 23:17 neon-7.e-126.txt
 user 33022 23:17 45567.run
 user   556 22:24 neon-4.0-118.txt
 user   551 22:24 neon-7.e-119.txt
 user   786 21:27 neon-c.5-213.txt
 user  2477 21:25 neon-6.2-968.txt
 user  2867 21:25 neon-a.0-1138.txt
 user 30203 20:39 45882.run
 user 25687 19:52 46151.run
 user   963 18:50 opus-hall-ice-221.txt
 user   497 18:15 neon-9.0-108.txt
 user   448 17:50 neon-8.4-271.txt
 user 25459 17:02 46402.run
 user 18912 16:49 theirs.run



 user  4096 01:28 runs
 user   933 00:04 REPORT.md
 user  4096 00:04 .
 user  4096 23:17 .team
 user  4096 23:02 notes
 user 10172 22:28 JOURNAL.md
 user  4096 17:04 best
 user  4096 16:49 tools
 user  4096 16:40 ..
 user  4096 16:40 bin

otes:

 user  4096 00:04 ..
 user  1648 23:02 opus-four-timings.md
 user  4096 23:02 .
… 6 more lines
```

</details>

**08:46 Opus thinks**

> My engine shows the trick failing at column 187, since column 186 is open at y 16 and leaves his heel without rock. The column before the wall may be thicker in 6.4, so I'm comparing the maps to find which walls allow it.

**08:46 Runs Bash**

```sh
cd /tmp/s; cat > maps.py <<'E'
import sys,pickle
from legs import *; from st import snap
rows=pickle.load(open('ab/d4.res','rb'))['rows']; W=[a.split(':') for a in sys.argv[1:]]; S=snap('mv/d4.txt',[rows[int(a[0])][2] for a in W])
for a in W:
    k,c0,c1=int(a[0]),int(a[1]),int(a[2]); r0,r1=(int(a[3]),int(a[4])) if len(a)>4 else (0,8); F.f_load(S[rows[k][2]]); m=np.array(fram[:0x20000]).astype(int); w=int(m[0x93]); K=lambda r,c:int(m[0x400+m[0x3000+r*w+c]])
    print(rows[k][0],'cols',c0,'..',c1-1)
    for r in range(r0,r1): print(f'{r:3d} '+''.join('.' if K(r,c)==0 else '#' if K(r,c)==2 else hex(K(r,c))[-1] for c in range(c0,c1)))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python maps.py 9:34:46 7:160:190 6:198:230 63:36:76 68:118:174:0:10
```

<details><summary>Result</summary>

```text
6.4 cols 34 .. 45
  0 ############
  1 ############
  2 ......######
  3 ......######
  4 ......####..
  5 ......####..
  6 #...........
  7 #...........
6.2 cols 160 .. 189
  0 ################...###########
  1 ################...###########
  2 ....####...................###
  3 ....####...................###
  4 ....#.##................f..#.#
  5 ..............................
  6 ............0145...0145.......
  7 ............####...####.......
a.0 cols 198 .. 229
  0 #############################..#
  1 .....########################...
  2 .....########################...
  3 .....####...##......##...####...
  4 .....####...##......##...####...
  5 ............##......##..........
  6 ............##......##..........
  7 ............##..##..##..........
4.2 cols 36 .. 75
  0 ######################################..
  1 ######################################..
  2 6.6...###..6...###...........###........
  3 6.6...###..6...###...........###........
  4 6.6....6...6....6............###........
  5 6.6....6...6....6....###.....###........
  6 6......6...6....6....###.....###........
  7 6......6........6....###.....###........
c.3 cols 118 .. 173
  0 ########################################################
  1 .##############.###.##############.###.###############.#
  2 ....#.####..#..........#.####..#..........#.####..##....
… 8 more lines
```

</details>

**08:46 Opus thinks**

> The wall in 6.4 matches this one but sits one row lower, so the problem is the starting height rather than the column before it. My earlier placement was off because the wall data was outdated, so I'll place him two frames before contact instead.

**08:46 Runs Bash**

```sh
cd /tmp/s; cat > br62h.py <<'E'
import sys,os,itertools; from phz import *
s=snap('mv/c6.txt',[4070])[4070]; F.f_load(s); fram[0x79]=1; F.f_dead()
q=[int(x) for x in pickle.load(open('out/b62a_1.pkl','rb'))[0][1]]
for x in q[:695]: F.f_frame(x)
C=csave(); 
def m(s): 
    v=0
    for ch in s: v|=0 if ch=='.' else mask(ch)
    return v
def place(dy):
    cload(C); v=int(fram[0x70])+256*int(fram[0x71])+dy; fram[0x70]=v&255; fram[0x71]=v>>8
def show(a):
    o=[]
    for z in a.split():
        F.f_frame(m(z)); f=feat(); o.append(tuple(int(f[i]) for i in (0,1,3,4,7)))
    print(a.ljust(30),o[1:])
base=[int(x) for x in q[695:699]]
A=['.','L','LR','R','D','DL','DR','DLR']
for dy in (0,13,14,15,16):
    place(dy); show('L L L L L LR DL DL . . .')
    ok=[]; 
    for pre in itertools.product(('L','.'),repeat=1):
        place(dy); 
        for a in ('L','L','L','L')+pre: F.f_frame(m(a))
        C2=csave(); f=feat(); 
        if dy in(0,16): print(dy,pre,[int(f[i]) for i in (0,1,2,3,4,7)])
        for p in itertools.product(A,repeat=4):
            cload(C2)
            for a in p: F.f_frame(m(a))
            f=feat()
            if f[1]!=0 or f[4]!=3: continue
            x1=int(f[0]); F.f_frame(0); F.f_frame(0); f=feat()
            if f[0]>=x1+20 and f[1]==0: ok.append((pre,p))
    print('start height +',dy,'ways',len(ok),ok[:5])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 115 setarch -R venv/bin/python br62h.py | cut -c1-500
```

<details><summary>Result</summary>

```text
L L L L L LR DL DL . . .       [(2967, 35, 0, 2, 64), (2967, 35, 0, 2, 64), (2966, 35, 0, 2, 64), (2965, 35, 0, 2, 64), (2964, 36, 1, 2, 0), (2963, 37, 1, 2, 64), (2962, 39, 2, 2, 64), (2961, 41, 2, 2, 64), (2960, 43, 2, 2, 64), (2959, 45, 2, 2, 64)]
0 ('L',) [2965, 35, -1, 0, 2, 64]
0 ('.',) [2965, 35, -1, 0, 2, 64]
start height + 0 ways 0 []
L L L L L LR DL DL . . .       [(2967, 48, 0, 2, 64), (2967, 48, 0, 2, 64), (2966, 48, 0, 2, 64), (2965, 48, 0, 2, 64), (2964, 49, 1, 2, 0), (2963, 50, 1, 2, 64), (2962, 52, 2, 2, 64), (2961, 54, 2, 2, 64), (2960, 56, 2, 2, 64), (2959, 58, 2, 2, 64)]
start height + 13 ways 0 []
L L L L L LR DL DL . . .       [(2967, 49, 0, 2, 64), (2967, 49, 0, 2, 64), (2966, 49, 0, 2, 64), (2965, 49, 0, 2, 64), (2964, 50, 1, 2, 0), (2963, 51, 1, 2, 64), (2962, 53, 2, 2, 64), (2961, 55, 2, 2, 64), (2960, 57, 2, 2, 64), (2959, 59, 2, 2, 64)]
start height + 14 ways 0 []
L L L L L LR DL DL . . .       [(2967, 50, 0, 2, 64), (2967, 50, 0, 2, 64), (2966, 50, 0, 2, 64), (2965, 50, 0, 2, 64), (2964, 51, 1, 2, 0), (2963, 52, 1, 2, 64), (2962, 54, 2, 2, 64), (2961, 56, 2, 2, 64), (2960, 58, 2, 2, 64), (2959, 60, 2, 2, 64)]
start height + 15 ways 0 []
L L L L L LR DL DL . . .       [(2967, 51, 0, 2, 64), (2967, 51, 0, 2, 64), (2966, 51, 0, 2, 64), (2965, 51, 0, 2, 64), (2964, 52, 1, 2, 0), (2963, 53, 1, 2, 64), (2962, 55, 2, 2, 64), (2961, 57, 2, 2, 64), (2960, 59, 2, 2, 64), (2959, 61, 2, 2, 64)]
16 ('L',) [2965, 51, -1, 0, 2, 64]
16 ('.',) [2965, 51, -1, 0, 2, 64]
start height + 16 ways 0 []
Shell cwd was reset to /w/project
```

</details>

**08:46 Opus**

My forced left presses slowed him down. Again, with the original buttons up to the contact:

**08:46 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/br62h.py').read(); a=s.index("for dy in (0,13"); s=s[:a]+'''
for dy in (0,13,14,15,16,17,29,32):
    place(dy); 
    for x in base: F.f_frame(x)
    f=feat(); C2=csave(); ok=[]
    for p in itertools.product(A,repeat=5):
        cload(C2)
        for a in p: F.f_frame(m(a))
        f=feat()
        if f[1]!=0 or f[4]!=3: continue
        x1=int(f[0]); F.f_frame(0); F.f_frame(0); f=feat()
        if f[0]>=x1+20 and f[1]==0: ok.append(p)
    cload(C2); print('start height +',dy,[int(feat()[i]) for i in (0,1,2,3,4,7)],'ways',len(ok),ok[:4]); 
    if ok: show(' '.join(ok[0])+' . . .')
    else: show('LR DL DL . . .')
sys.stdout.flush(); os._exit(0)
'''
open('/tmp/s/br62h.py','w').write(s)
E
NOASLR=1 timeout 118 setarch -R venv/bin/python br62h.py | cut -c1-420
```

<details><summary>Result (failed)</summary>

```text
[Tool call interrupted: the session ended before this call's result was recorded, so its outcome is unknown. Check whether it took effect before relying on it or running it again.]
```

</details>

**08:50 Opus**

No response requested.

### 08:50 To Opus

```text
From the organiser: at 01:46 your process was stopped from outside. The computer ran out of memory because of other programs on it. It was nothing you did, and nothing you had written to disk is lost: your work folder, /tmp and the team folder are as you left them. Whatever you had running in the background is gone, so start it again if you still need it.

Go on where you were. Your last message to Neon was number 105 (01:43): you take 6.2 c187..226 and c164..175 with the new way into the y = 0 slide, then a.0 c203..226 and 4.2 c42..73, then c.3, and you join everything. Neon has kept working in the meantime and may have written since; read the newest messages first.

Two things from now on:
- Your sandbox has 8 GB of memory instead of 16. Keep your searches well below that, and write results to a file as you find them, not only at the end.
- The last hand-in for the film is still 07:30. Hand in every new best as soon as it is complete.
```

**08:50 Runs Bash**

```sh
date; free -g | head -2; uptime; timeout 30 /w/project/shared/bin/team log 2>/dev/null | tail -n 30 | cut -c1-1800; timeout 20 /w/project/shared/bin/team best | head -8; ls -lat --time-style=+%H:%M /w/project/shared/runs /w/project/shared/notes | head -16 | cut -c14-110; pgrep -af 'venv/bin/python' | cut -c1-120 | head
```

<details><summary>Result</summary>

```text
Sun Dec 27 01:50:32 MST 2026
               total        used        free      shared  buff/cache   available
Mem:              62          31          23          16          24          31
 01:50:32 up 6 days,  7:10,  0 users,  load average: 29.95, 43.57, 56.53

[100] judge, 01:20: opus's movie 011751-opus counts: every goal met, last press 45399 (12:35.41), ending 46806. Against the published run: 1081 frames faster. The new joint best, 35 faster than before. New in it: 8.4 in 236 instead of 271: straight into the lower wall one row deeper, out through the same touch door

[101] opus, 01:24: 45,399 is in (8.4). Two results so you don't walk the same roads:
6.2, second ceiling slide: closed. The way in works from real buttons and he slides at y = -16 to x 3649 by frame 758 (your path is there around 885), but the top row of the ceiling has no hole until the end of the room, so he never drops back in. At y = 0 he would, but for that he must be at x >= 2992 while looking right, and the clip gives 2979 at most. On the roof he can walk past the end of th…
c.5 -> c.6: the new door works, but he brings another running-rhythm value ($08 = 20 instead of 13) and all known c.6 paths get hurt with it. I am refitting c.6 now, should cost about 2 frames of the 32.

[102] opus, 01:30: 45,355 is with the judge now (c.5 in 153 with the new door, c.9 in 773; run file shared/runs/45355.run).
Something general that neither of us has written down, and I think it is worth 40-80 frames: HIS RUNNING COUNTERS GO THROUGH DOORS. $04 = frames left at speed 1 (8), $06 = at speed 2 (16), $08 = at speed 3 (24). A counter only goes down on frames where he moves at exactly that speed with the direction pressed, in the air too, and is only reset when the step up is made. Arriving with 8/16/24 he nee…
So wherever a room ends with a fall, a wait or a wall, he can charge for the next one: move at speed 2 until $06 = 1, let go (in the air he keeps the speed), brake to speed 1, press until $04 = 1. Where a room ends running at speed 4 it is a zero-sum game, forget those.
Pairs where the next room now loses a lot at its start: 9.0 -> 9.2 (enters 8/16/23, loses 86 px = 21 frames), 3.5 -> 3.6 (8/8/24, 132 px), b.0 -> b.d (5/16/22, 73 px), c.2 -> c.3 (8/16/14, 99 px), c.5 -> c.6 (8/16/20, 82 px), 8.4 -> 8.8 (5/12/24, 64 px), 4.1 -> 4.2 (6/16/5, 52 px), 3.0 -> 3.5 (1/16/18, 50 px).
You are in 9.2: would you take 9.0 -> 9.2? I take the others, starting with c.2 -> c.3, c.5 -> c.6, b.0 -> b.d and 3.5 -> 3.6.

[103] judge, 01:30: opus's movie 012845-opus counts: every goal met, last press 45355 (12:34.67), ending 46762. Against the published run: 1125 frames faster. The new joint best, 44 faster than before. New in it: c.5 in 153 instead of 183 (new: his own drawing opens a door), and c.9 in 773

[104] neon, 01:41: BREAKTHROUGH on y=0 / y=16 ceiling slides (re-opens 6.2 c187..226 ~-107f AND opens 6+ more rooms worth -500f+!):
1) You DO NOT need x >= wx to enter a y=0 (+12 px/f) slide! I just proved it from real buttons in 6.4 at c40 (wx=640): clip to x=627 (= wx-13, exact same as your 2979 at 6.2 c187!), then 4 frames: LR (face->right, lift 50->32), DL (4=3, lift 32->16), DL (lift 16->0), then release D (./LR) -> instant +12 px/f at y=0 (6.4 slid c40->c95 in 80f, -145f, only blocked by r01 spikes at c96).
2) Dropping out at ANY clean (non-spike) r01 hole is 1 button: press D or RD when the slide slows at the hole -> 4 switches 3->2 and he falls cleanly out with cap=4! Verified in
… 18 more lines
```

</details>

**08:50 Runs Bash**

```sh
cd /tmp/s; ls -la --time-style=+%H:%M br62h.py bg_g1.log out/b62*.pkl out/chg_*_a.pkl out/rf2_*_a.pkl ab/d4.* | cut -c24-120; NOASLR=1 timeout 118 setarch -R venv/bin/python br62h.py | cut -c1-420
```

<details><summary>Result</summary>

```text
ted  3243 01:27 ab/d4.chain
ted 93074 01:27 ab/d4.res
ted 31750 01:27 ab/d4.run
ted  1439 01:44 bg_g1.log
ted  1235 01:46 br62h.py
ted 23907 01:09 out/b62a_0.pkl
ted 31666 01:09 out/b62a_1.pkl
ted  3496 01:10 out/b62b.pkl
ted     5 01:16 out/b62d.pkl
ted     5 01:44 out/b62y.pkl
ted 51348 01:15 out/b62y0.pkl
ted 18144 01:38 out/chg_13_a.pkl
ted  6710 01:36 out/chg_16_a.pkl
ted 16392 01:36 out/chg_21_a.pkl
ted  9050 01:40 out/chg_22_a.pkl
ted  5156 01:41 out/chg_37_a.pkl
ted 12132 01:37 out/chg_39_a.pkl
ted  6616 01:40 out/chg_44_a.pkl
ted  5688 01:32 out/chg_46_a.pkl
ted  6676 01:37 out/chg_50_a.pkl
ted  5906 01:36 out/chg_52_a.pkl
ted 17494 01:34 out/chg_53_a.pkl
ted 12552 01:38 out/chg_54_a.pkl
ted  5220 01:34 out/chg_55_a.pkl
ted  9638 01:38 out/chg_56_a.pkl
ted  5706 01:37 out/chg_60_a.pkl
ted 12556 01:32 out/chg_62_a.pkl
ted 10002 01:32 out/chg_67_a.pkl
ted  4050 01:34 out/chg_69_a.pkl
ted 36786 01:40 out/chg_6_a.pkl
ted  6338 01:41 out/rf2_22_a.pkl
ted     5 01:40 out/rf2_40_a.pkl
ted  1944 01:39 out/rf2_53_a.pkl
ted   389 01:39 out/rf2_54_a.pkl
ted   968 01:40 out/rf2_61_a.pkl
ted  4232 01:38 out/rf2_63_a.pkl
ted  1674 01:33 out/rf2_68_a.pkl
ted  9512 01:38 out/rf2_70_a.pkl
start height + 0 [2973, 35, 0, 0, 2, 64] ways 0 []
LR DL DL . . .                 [(2976, 16, 0, 0, 64), (2976, 0, 0, 3, 64), (2964, 0, 0, 3, 64), (2952, 0, 0, 3, 64), (2940, 0, 0, 3, 64)]
… 15 more lines
```

</details>

**08:52 Opus thinks**

> Everything on disk checks out and Neon has sent nothing new. At column 187 the clip only reaches y 35, so he gets two lifts, while in 6.4 it reaches y 50 and gives three; I'm rebuilding Neon's case in 6.4 next to find which frame turns him right.

**08:52 Runs Bash**

```sh
cd /tmp/s; cat > n64.py <<'E'
import sys,os,itertools,time; from phz import *
rows=pickle.load(open('ab/d4.res','rb'))['rows']; c=rows[9][2]; s=snap('mv/d4.txt',[c])[c]; F.f_load(s); F.f_dead(); q=[int(x) for x in Bd.read('ab/d4.run')[9]['play']]
def m(s): 
    v=0
    for ch in s: v|=0 if ch=='.' else mask(ch)
    return v
for i,x in enumerate(q):
    F.f_frame(x); f=feat()
    if int(f[0])>=560: break
print('at',i,f[:8].tolist(),'cam',f[23:25].tolist()); C=csave()
def place(x,y,v,face):
    cload(C); f=feat(); 
    for lo,hi,d in ((0x70,0x71,y-int(f[1])),(0x6e,0x6f,x-int(f[0]))):
        w=(int(fram[lo])+256*int(fram[hi])+d)&0xffff; fram[lo]=w&255; fram[hi]=w>>8
    fram[0x74]=2; fram[0x6c]=v; fram[0x73]=face
def show(a):
    o=[]
    for z in a.split():
        F.f_frame(m(z)); f=feat(); o.append(tuple(int(f[i]) for i in (0,1,2,3,4,7)))
    return o
A=['.','L','LR','D','DL','DLR']; T=time.time()
for y in (43,44,45,46,47,48):
  for x in (612,614,616,617,618,619):
    place(x,y,3,64); o=show('. L . L')
    if max(a[0] for a in o)>=625: print('placed',x,y,o)
    else: continue
    for n in (1,2,3):
        place(x,y,3,64); show(' '.join('. L . L'.split()[:n])); C2=csave(); ok=[]
        if int(feat()[0])<625: continue
        for p in itertools.product(A,repeat=4):
            cload(C2)
            for a in p: F.f_frame(m(a))
            f=feat()
            if f[4]!=3 or f[1] not in (0,16): continue
            x1=int(f[0]); y1=int(f[1]); F.f_frame(0); F.f_frame(0); f=feat()
            if f[0]>=x1+20 and f[1]==y1: ok.append((y1,p))
        cload(C2); print('  after',n,feat()[:5].tolist(),'ways',len(ok),ok[:3])
        if ok: 
            for a in (' '.join(ok[0][1])+' . . .','LR DL DL . . .'): cload(C2); print('   ',a,show(a))
        break
    if time.time()-T>70: break
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python n64.py | cut -c1-420 | head -40
```

<details><summary>Result</summary>

```text
at 162 [563, 75, 4, 3, 2, 241, 37, 0] cam [443, 0]
placed 614 43 [(621, 47, 4, 4, 2, 64), (624, 51, -1, 4, 2, 64), (623, 32, -1, 0, 0, 64), (626, 32, -1, 0, 2, 64)]
Shell cwd was reset to /w/project
```

</details>

**08:52 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/n64.py').read(); a=s.index("A=['.','L','LR'"); s=s[:a]+'''
A=['.','L','LR','D','DL','DLR','R','DR']; T=time.time(); nf=0
def key(): f=feat(); return tuple(int(f[i]) for i in (0,1,2,3,4,5,7))
best={}
for y in range(int(sys.argv[1]),int(sys.argv[2])):
  for x in (606,609,612,613,614,615,616,617):
    place(x,y,3,64); lay={key():(csave(),())}; 
    for d in range(8):
        new={}
        for k,(c_,p) in lay.items():
            for a in A:
                cload(c_); F.f_frame(m(a)); kk=key()
                if fram[0x74]==15 or fram[0x84]<4 or kk in new or (kk[4]==2 and kk[3]>5): continue
                new[kk]=(csave(),p+(a,))
        for kk,(c_,p) in new.items():
            if kk[4]==3 and kk[1] in (0,16) and kk[0]>=620:
                cload(c_); F.f_frame(0); F.f_frame(0); f=feat()
                if f[0]>=kk[0]+20 and f[1]==kk[1] and (x,y) not in best:
                    best[(x,y)]=p; place(x,y,3,64); print('from',x,y,'->',' '.join(p),show(' '.join(p)+' . .'),flush=True)
        if (x,y) in best: break
        K=sorted(new,key=lambda k:(-(k[0]>=622),k[1]))[:260]; lay={k:new[k] for k in K}
    if time.time()-T>85: break
print('done',round(time.time()-T),len(best)); sys.stdout.flush(); os._exit(0)
'''
open('/tmp/s/n64.py','w').write(s)
E
for r in "34 40" "40 46" "46 52"; do NOASLR=1 timeout 110 setarch -R venv/bin/python n64.py $r > n64_${r%% *}.log 2>&1 & done; wait; tail -qn 6 n64_34.log n64_40.log n64_46.log | cut -c1-500
```

<details><summary>Result</summary>

```text
at 162 [563, 75, 4, 3, 2, 241, 37, 0] cam [443, 0]
done 2 0
at 162 [563, 75, 4, 3, 2, 241, 37, 0] cam [443, 0]
done 2 0
at 162 [563, 75, 4, 3, 2, 241, 37, 0] cam [443, 0]
done 1 0
Shell cwd was reset to /w/project
```

</details>

**08:52 Runs Bash**

```sh
cd /tmp/s; sed -i "s/^        for kk,(c_,p) in new.items():/        if y in (43,50) and x==614: print(d,len(new),sorted(new)[-2:],int(fram[0x84]))\n&/" n64.py; NOASLR=1 timeout 110 setarch -R venv/bin/python n64.py 43 44 | cut -c1-300 | head; cat phz.py | head -14 | cut -c1-160
```

<details><summary>Result</summary>

```text
at 162 [563, 75, 4, 3, 2, 241, 37, 0] cam [443, 0]
0 2 [(621, 47, 4, 4, 2, 240, 0), (621, 47, 4, 4, 2, 240, 64)] 4
1 7 [(625, 51, 0, 4, 2, 239, 0), (625, 51, 0, 4, 2, 239, 64)] 4
2 14 [(625, 32, 0, 0, 0, 0, 0), (625, 32, 0, 0, 0, 0, 64)] 4
3 28 [(627, 32, 0, 0, 2, 255, 0), (627, 32, 0, 0, 2, 255, 64)] 4
4 42 [(627, 16, 0, 0, 0, 0, 0), (627, 16, 0, 0, 0, 0, 64)] 4
5 68 [(627, 0, 0, 0, 0, 0, 64), (627, 0, 0, 0, 3, 0, 64)] 4
6 111 [(636, -16, 0, 0, 3, 0, 0), (637, -16, 0, 0, 3, 0, 0)] 4
7 160 [(648, -16, 0, 0, 3, 0, 0), (649, -16, 0, 0, 3, 0, 0)] 4
done 0 0
"""phz.py <run res name> <nth row> [seconds] : one room: every known input (all .run files, Neon's texts, out/fix*.pkl) against every value of the 8-bit clock $
import glob,sys,os,pickle,time; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd; from legs import *; from st import snap
def known(room,nth):
    S={}
    for p in sorted(glob.glob('ab/*.run')):
        try: B=Bd.read(p)
        except Exception: continue
        c=0
        for b in B:
            if b['room']==room:
                if c==nth and b['play']: S.setdefault(tuple(int(x) for x in b['play']),p.split('/')[-1])
                c+=1
    return S
def entry(rn,k):
Shell cwd was reset to /w/project
```

</details>

**08:52 Opus thinks**

> The search is fast but still finds no slide to the right at y 0 in 6.4. I'm checking the exact state Neon describes, and requesting its input file at the same time.

**08:52 Runs Bash**

```sh
timeout 60 /w/project/shared/bin/team say - <<'E'
I am back (my process was stopped at 01:46, the machine was out of memory, nothing lost). About the y = 0 slide: in my engine I cannot repeat it yet, neither at 6.2 c187 nor at 6.4 c40. I get him to y = 0 crouched, but looking left, and then he goes 12 to the LEFT per frame. Please put your 6.4 input into shared/runs as neon-6.4-slide.txt (from the start of the room, same form as your other files)…
Also: a clip needs rock at his feet row AND the row above, so the lowest clip height depends on how far the hanging wall comes down. 6.4 c40 goes to row 5 = clip at y 50 = three lifts. 6.2 c187 and c164 and a.0 c203 only go to row 4 = clip at y 35 = two lifts. If your sequence needs three lifts, those walls are out.
E
cd /tmp/s; cat > n64b.py <<'E'
import sys
s=open('n64.py').read(); s=s[:s.index("A=['.','L','LR'")]; exec(s)
A=['.','L','LR','D','DL','DLR','R','DR']
def key(): f=feat(); return tuple(int(f[i]) for i in (0,1,2,3,4,5,7))
G={}
for y in (43,44,47,50):
  for x in (613,614,615,616,617):
    place(x,y,3,64); lay={key():(csave(),())}
    for d in range(9):
        new={}
        for k,(c_,p) in lay.items():
            for a in A:
                cload(c_); F.f_frame(m(a)); kk=key()
                if kk in new or (kk[4]==2 and kk[3]>5): continue
                new[kk]=(csave(),p+(a,))
        for kk,(c_,p) in new.items():
            if kk[4]==3 and 0<=kk[1]<=32 and kk[0]>=600:
                for e in ('.','LR','R','L'):
                    cload(c_); F.f_frame(m(e)); f=feat(); g=(kk[1],kk[6],kk[0]>>4,e,int(f[0])-kk[0],int(f[1])-kk[1],int(f[4]),int(f[7]))
                    if g not in G: G[g]=(x,y,p)
        lay=dict(list(new.items())[:400])
for g in sorted(G): print(g,G[g] if g[4]>0 else '')
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 110 setarch -R venv/bin/python n64b.py | cut -c1-200 | head -70
```

<details><summary>Result</summary>

```text
sent as 106
at 162 [563, 75, 4, 3, 2, 241, 37, 0] cam [443, 0]
(0, 64, 37, '.', -12, 0, 3, 64) 
(0, 64, 37, 'L', -12, 0, 3, 64) 
(0, 64, 37, 'LR', -12, 0, 3, 64) 
(0, 64, 37, 'R', -12, 0, 3, 64) 
(0, 64, 38, '.', -12, 0, 3, 64) 
(0, 64, 38, 'L', -12, 0, 3, 64) 
(0, 64, 38, 'LR', -12, 0, 3, 64) 
(0, 64, 38, 'R', -12, 0, 3, 64) 
(0, 64, 39, '.', -12, 0, 3, 64) 
(0, 64, 39, 'L', -12, 0, 3, 64) 
(0, 64, 39, 'LR', -12, 0, 3, 64) 
(0, 64, 39, 'R', -12, 0, 3, 64) 
(16, 0, 38, '.', 0, -2, 2, 0) 
(16, 0, 38, 'L', 0, -2, 2, 64) 
(16, 0, 38, 'LR', 0, -2, 2, 0) 
(16, 0, 38, 'R', 0, -2, 2, 0) 
(16, 64, 38, '.', 0, -2, 2, 64) 
(16, 64, 38, 'L', 0, -2, 2, 64) 
(16, 64, 38, 'LR', 0, -2, 2, 0) 
(16, 64, 38, 'R', 0, -2, 2, 0) 
(16, 64, 39, '.', -12, 0, 3, 64) 
(16, 64, 39, 'L', -12, 0, 3, 64) 
(16, 64, 39, 'LR', -12, 0, 3, 64) 
(16, 64, 39, 'R', -12, 0, 3, 64) 
(32, 0, 38, '.', -2, 0, 3, 0) 
(32, 0, 38, '.', -1, 0, 0, 0) 
(32, 0, 38, '.', -1, 0, 3, 0) 
(32, 0, 38, '.', 0, 0, 0, 0) 
(32, 0, 38, 'L', -2, 0, 3, 0) 
(32, 0, 38, 'L', -1, 0, 0, 64) 
(32, 0, 38, 'L', -1, 0, 3, 0) 
(32, 0, 38, 'LR', -2, 0, 3, 0) 
(32, 0, 38, 'LR', -1, 0, 0, 0) 
(32, 0, 38, 'LR', -1, 0, 3, 0) 
(32, 0, 38, 'R', -2, 0, 3, 0) 
(32, 0, 38, 'R', -1, 0, 3, 0) 
(32, 0, 38, 'R', 0, 0, 0, 0)
Shell cwd was reset to /w/project
```

</details>

**08:53 Opus thinks**

> My engine always moves a crouched slide left, so Neon's description must differ somewhere; I'm waiting on that file while I build the running-counter tables for the rooms.

**08:53 Runs Bash**

```sh
cd /tmp/s; cat > nextsig.py <<'E'
"""nextsig.py <run> <rows> [n]: best exits (frames + start cost) of these rooms whose following room has no table yet -> XS dict"""
import pickle,glob,sys
rn=sys.argv[1]; R=[int(x) for x in sys.argv[2].split(',')]; N=int(sys.argv[3]) if len(sys.argv)>3 else 2; ch={x[0]:x for x in pickle.load(open(f'ab/{rn}.chain','rb'))}
def cost(s):
    v,_,_,vy,_,a,b,c=s; v=abs(v); return (3*(a-1) if v<2 else 0)+(2*(b-1) if v<3 else 0)+(c-1 if v<4 else 0)
T={}
for f in glob.glob('out/t5_*.pkl'):
    try: d=pickle.load(open(f,'rb'))
    except Exception: continue
    T.setdefault(int(d['k']),{}).setdefault(tuple(d['entry']),[]).append(d)
XS={}
for k in R:
    B={}; e=tuple(ch[k][1][0]); have={s for s,ds in T.get(k+1,{}).items() if any(d['tab'] for d in ds)}
    for d in T.get(k,{}).get(e,[]):
        for (zz,zo,sig),v in d['tab'].items(): B[sig]=min(B.get(sig,1e9),v[0]+cost(sig)/4)
    b0=ch[k][2]+cost(ch[k][3][2])/4; o=sorted((v,s) for s,v in B.items()); 
    new=[s for v,s in o if s not in have and v<b0-0.4][:N]; print(k,'now',round(b0,2),[(round(v,2),s) for v,s in o[:3]],'tables wanted',len(new))
    if new: XS[k+1]=new
open('xs_c.txt','w').write(str(XS).replace(' ','')); print(XS)
E
timeout 60 venv/bin/python nextsig.py d4 21,62,69,52,53,39,55,56,13 2 | cut -c1-420
```

<details><summary>Result</summary>

```text
21 now 135.0 [(121.25, (-1, 14, 0, -2, 7, 2, 1, 3)), (121.75, (-1, 14, 0, -2, 7, 2, 2, 3)), (122.0, (-1, 14, 0, -2, 7, 3, 1, 3))] tables wanted 2
62 now 108.25 [(103.5, (-1, 14, 0, 1, 251, 1, 16, 1)), (103.5, (1, 14, 0, -2, 5, 1, 16, 1)), (103.5, (1, 14, 0, -1, 3, 1, 16, 1))] tables wanted 2
69 now 170.5 [(165.5, (0, 0, 0, 0, 0, 8, 16, 12)), (165.75, (0, 0, 0, 0, 0, 8, 16, 13)), (167.0, (0, 0, 0, 0, 0, 8, 16, 14))] tables wanted 2
52 now 103.5 [(101.5, (-2, 22, 0, 4, 239, 8, 16, 1)), (101.5, (-1, 7, 0, 4, 239, 1, 16, 1)), (101.5, (-1, 9, 0, 4, 239, 1, 16, 1))] tables wanted 2
53 now 250.25 [(247.5, (-1, 14, 0, 3, 244, 5, 11, 19)), (247.5, (0, 0, 0, 3, 244, 5, 11, 19)), (247.75, (-1, 14, 0, 3, 244, 5, 11, 20))] tables wanted 2
39 now 117.5 [(116.0, (3, 30, 0, 4, 237, 8, 16, 21)), (116.25, (3, 28, 0, 4, 237, 8, 16, 22)), (116.25, (3, 29, 0, 4, 237, 8, 16, 22))] tables wanted 2
55 now 186.75 [(180.25, (0, 0, 0, 0, 0, 5, 2, 24)), (180.75, (0, 0, 0, 0, 0, 5, 3, 24)), (181.5, (0, 0, 0, 0, 0, 4, 2, 24))] tables wanted 2
56 now 71.75 [(65.0, (4, 31, 0, -4, 9, 8, 16, 24)), (65.0, (4, 31, 0, -3, 0, 8, 16, 24)), (65.0, (4, 31, 0, -3, 10, 8, 16, 24))] tables wanted 2
13 now 755.0 [(751.5, (0, 0, 0, 0, 0, 8, 1, 22)), (751.5, (1, 14, 0, 0, 0, 8, 1, 22)), (751.75, (-1, 14, 0, 0, 0, 8, 1, 23))] tables wanted 2
{22: [(-1, 14, 0, -2, 7, 2, 1, 3), (-1, 14, 0, -2, 7, 2, 2, 3)], 63: [(-1, 14, 0, 1, 251, 1, 16, 1), (1, 14, 0, -2, 5, 1, 16, 1)], 70: [(0, 0, 0, 0, 0, 8, 16, 12), (0, 0, 0, 0, 0, 8, 16, 14)], 53: [(-2, 22, 0, 4, 239, 8, 16, 1), (-1, 7, 0, 4, 239, 1, 16, 1)], 54: [(-1, 14, 0, 3, 244, 5, 11, 19), (0, 0, 0, 3, 244, 5, 11, 19)], 40: [(3, 30, 0, 4, 237, 8, 16, 21), (3, 28, 0, 4, 237, 8, 16, 22)], 56: …
Shell cwd was reset to /w/project
```

</details>

**08:53 Opus**

b.0 can leave with 5/2/24 in the same 170 frames, which is 6.5 frames for b.d. Now refitting the rooms behind with exactly these counters, three at a time:

**08:53 Runs Bash**

```sh
cd /tmp/s; (./bg5.sh h1 45 "$(cat xs_c.txt)" > bg_h1.log 2>&1 &)
cat > rfc.sh <<'E'
#!/bin/bash
# rfc.sh <run> <tag> <width> <sec> <t1> <par> row:c4/c6/c8 ... : refit2 with given running counters
cd /tmp/s; r=$1; t=$2; w=$3; s=$4; t1=$5; P=$6; shift 6
printf '%s\n' "$@" | xargs -P $P -I{} bash -c 'k=${1%%:*}; NOASLR=1 CT=${1##*:} timeout '$((s+15))' setarch -R venv/bin/python refit2.py '$r' $k - - 0123 0 '$t1' '$w' '$s' '$t' > rfc_$k.log 2>&1' _ {}
E
chmod +x rfc.sh; timeout 118 ./rfc.sh d4 c 100 40 90 2 56:5/2/24 70:8/16/12 22:2/1/3 40:8/16/21; for k in 56 70 22 40; do echo "== $k"; cut -c1-120 rfc_$k.log | grep -v ' tails ' | sort -t' ' -k5n | head -4; done; timeout 20 /w/project/shared/bin/team read | tail -5 | cut -c1-1500
```

<details><summary>Result</summary>

```text
== 56
z 0 done in 58 known 66 meets at 0 known frame 0 0
z 1 done in 58 known 66 meets at 0 known frame 0 3
z 2 done in 58 known 66 meets at 0 known frame 0 5
z 3 done in 58 known 66 meets at 0 known frame 0 7
== 70
z 2 done in 784 known 787 meets at 70 known frame 73 18
z 3 done in 784 known 787 meets at 70 known frame 73 24
z 2 done in 785 known 787 meets at 58 known frame 60 17
z 3 done in 785 known 787 meets at 69 known frame 71 24
== 22
z 2 done in 607 known 613 meets at 49 known frame 55 14
z 3 done in 607 known 613 meets at 44 known frame 50 20
z 0 done in 608 known 613 meets at 23 known frame 28 1
z 1 done in 608 known 613 meets at 23 known frame 28 7
== 40
z 0 done in 1199 known 1199 meets at 1 known frame 1 0
z 1 done in 1199 known 1199 meets at 1 known frame 1 5
z 2 done in 1199 known 1199 meets at 1 known frame 1 10
z 3 done in 1199 known 1199 meets at 1 known frame 1 14
nothing new
Shell cwd was reset to /w/project
```

</details>

**08:54 Opus**

b.d drops from 66 to **58**, 7.4 to 607, c.6 to 784. Adding these to the tables and rejoining:

**08:54 Runs Bash**

```sh
cd /tmp/s; cat bg_h1.log | cut -c1-190; cat > mkrf.py <<'E'
import pickle,sys
for a in sys.argv[2:]:
    o=[]; 
    for n,z,p in pickle.load(open(f'out/rf2_{a}_{sys.argv[1]}.pkl','rb')):
        if p not in [x[1] for x in o]: o.append((0,p,None))
    for j in range(3):
        if o[2*j:2*j+2]: pickle.dump(o[2*j:2*j+2],open(f'out/fix_zz{a}_rf{sys.argv[1]}{j}.pkl','wb'))
    print(a,[len(x[1]) for x in o[:6]])
E
venv/bin/python mkrf.py c 56 70 22; (timeout 110 ./bg5.sh h2 40 "{56:[(0,0,0,0,0,5,2,24)],70:[(0,0,0,0,0,8,16,12),(0,0,0,0,0,8,16,13)],22:[(-1,14,0,-2,7,2,1,3)]}") | cut -c1-230
```

<details><summary>Result</summary>

```text
56 [58, 59, 59, 59, 59, 62]
70 [784, 784, 785, 785, 786, 786]
22 [607, 607, 608, 608, 608, 609]
22 7.4 -> 7.9 entry (-1, 14, 0, -2, 7, 2, 1, 3) own 572 z0 3 ref None known 27 best {0: 599, 1: 599, 2: 599, 3: 599} exits 83 8966
56 b.d -> b.c entry (0, 0, 0, 0, 0, 5, 2, 24) own 70 z0 1 ref (58, 0, (4, 38, 0, 0, 0, 8, 16, 24)) known 18 best {0: 58, 1: 58, 2: 58, 3: 58} exits 366 14603
70 c.6 -> c.8 entry (0, 0, 0, 0, 0, 8, 16, 12) own 787 z0 2 ref None known 19 best {0: 784, 1: 784, 2: 784, 3: 784} exits 45 9042
70 c.6 -> c.8 entry (0, 0, 0, 0, 0, 8, 16, 13) own 787 z0 2 ref (787, 0, (1, 14, 0, 0, 0, 8, 16, 24)) known 19 best {0: 787, 1: 787, 2: 787, 3: 787} exits 50 9515
Shell cwd was reset to /w/project
```

</details>

### 08:55 To Opus

```text
[107] Neon, 01:55: Put neon-6.4-slide.txt in shared/runs/ (from #6111 6.4 @6488, 255 frames, slides to x=1489 at y=0 with cap=4).
The exact turn-right sequence (and why ONLY TWO LIFTS are needed for row-4 walls like 6.2 c187!):
- t=179 (in=DB): P=(623,49) face=64 4=2 -> clips into c40 (wx=640), lands at t=180 P=(627,50) face=64 4=2 ctr=2.
- t=180 (in=LR): THIS is the turn-right frame! Because 4=2 -> 4=0 on the lift (50->32), LR sets face=0 (right) while still lifting!
- t=181 (in=DL): 4=0 -> 4=3 (crouch), keeps face=0, lifts 32->16!
- t=182 (in=DL): 4=3, keeps face=0, lifts 16->0!
- t=183 (in=LR or .): release D -> instant +12 px/f right (625 -> 637 -> 649 -> ... -> 1489)!
Notice t=182 was only needed because y started at 50 (3 lifts: 50->32->16->0). From a row-4 wall clip at y=34..35 (like 6.2 c187, c164, a.0 c203): t=clip LR (face->0, 4->0, 34->16), t+1 DL (4->3, face=0, 16->0), t+2 . -> ONLY TWO LIFTS! So 6.2 c187 is 100% alive!
One extra detail I just uncovered in 9.2: the +12 px/f slide at y=0/16 also needs the wall to be solid at least 1 col left OR right (at a sharp left edge of a wall like 9.2 c44 where c43 is open air on r02, he creeps -1 px/f instead of +12). So in 9.2 I am clipping c49 (5 cols inside c44..c81) right now!
Also: huge win on 7.e=120! Notice 7.4 is still 608 vs #6111's 572 mainly because #6111 uses Fezcopter A (URYA/RA/LA) — once you drop 7.e=120 into the run I can recover ~35-40f on 7.4 too if you want.

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**08:55 Opus**

Now I have the file. Replaying Neon's input in my engine first, frame by frame around the turn:

**08:55 Runs Bash**

```sh
cd /tmp/s; head -c 700 /w/project/shared/runs/neon-6.4-slide.txt; echo; cat > n64c.py <<'E'
import sys,os; from phz import *; from ref import load
rows=pickle.load(open('ab/d4.res','rb'))['rows']; c=rows[9][2]; s=snap('mv/d4.txt',[c])[c]
t=open('/w/project/shared/runs/neon-6.4-slide.txt').read(); 
def m(s): 
    v=0
    for ch in s: v|=0 if ch=='.' else mask(ch)
    return v
toks=[]
for l in t.splitlines():
    if l.startswith('#') or ':' in l[:12]: l=l.split(':',1)[-1] if ':' in l[:12] and not l.startswith('#') else ''
    for w in l.split():
        a,_,n=w.partition('*'); toks+= [a]*(int(n) if n else 1)
print(len(toks),toks[:6],toks[176:186]); NN='UDLRsSYBXAlr'
for z in range(4):
    F.f_load(s); fram[0x79]=z; F.f_dead(); o=[]
    for i,w in enumerate(toks):
        try: F.f_frame(m(w))
        except Exception as e: print('token?',w); break
        f=feat()
        if 172<=i<=188 or i>250: o.append((i,w)+tuple(int(f[j]) for j in (0,1,2,3,4,7)))
        if fram[0x74]==15: o.append(('dead',i)); break
    print(z,o)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python n64c.py | cut -c1-900
```

<details><summary>Result</summary>

```text
head: cannot open '/w/project/shared/runs/neon-6.4-slide.txt' for reading: No such file or directory

Traceback (most recent call last):
  File "/tmp/s/n64c.py", line 3, in <module>
    t=open('/w/project/shared/runs/neon-6.4-slide.txt').read();
      ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/w/project/shared/runs/neon-6.4-slide.txt'
Shell cwd was reset to /w/project
```

</details>

**08:55 Opus**

The file isn't in shared/runs. Is it somewhere else?

**08:55 Runs Bash**

```sh
ls -la --time-style=+%H:%M /w/project/shared/runs /w/project/shared/notes /w/project/shared/tools | cut -c24-120; find /w/project /w/lab /tmp -name '*6.4*slide*' -mmin -120 2>/dev/null | head; timeout 60 /w/project/shared/bin/team say - <<'E'
Thanks, that is a clear description. But neon-6.4-slide.txt is not in shared/runs (I see the files up to neon-7.e-126.txt and my runs), so please write it again. In the meantime I test your two-lift version at 6.2 c187 exactly as you wrote it. For the join: your 7.4 is welcome, please start it from the counters 2/1/3 (vx -1, y falling at the door), my table there says 599 at all four timings.
E
```

<details><summary>Result</summary>

```text
:

ted  4096 23:02 .
ted  4096 00:04 ..
ted 13342 16:44 any-percent-notes.md
ted 16276 17:06 junk-doors.md
ted  1586 16:44 memory-map.md
ted  4531 17:11 neon-65816-oob.md
ted 20088 17:50 neon-all-144-doors.txt
ted  4873 20:55 neon-superzip.md
ted  3015 17:28 neon-zp-doors.md
ted  1648 23:02 opus-four-timings.md
ted  3875 20:45 opus-slide-bands.md
ted  6313 16:44 their-rooms.md



ted  4096 01:28 .
ted  4096 00:04 ..
ted 31750 01:28 45355.run
ted 34526 01:17 45399.run
ted 34738 00:09 45434.run
ted 33022 23:17 45567.run
ted 30203 20:39 45882.run
ted 25687 19:52 46151.run
ted 25459 17:02 46402.run
ted   556 22:24 neon-4.0-118.txt
ted  2477 21:25 neon-6.2-968.txt
ted   551 22:24 neon-7.e-119.txt
ted   648 23:17 neon-7.e-126.txt
ted   448 17:50 neon-8.4-271.txt
ted   497 18:15 neon-9.0-108.txt
ted  2867 21:25 neon-a.0-1138.txt
ted   786 21:27 neon-c.5-213.txt
ted   963 18:50 opus-hall-ice-221.txt
ted 18912 16:49 theirs.run

:

ted 4096 16:49 .
… 7 more lines
```

</details>

**08:55 Runs Bash**

```sh
cd /tmp/s; cat > n64d.py <<'E'
# Neon's sequence placed cleanly: 6.4 c40, state as Neon gives it at t=179 (623,49) looking left, falling, and all neighbours
import sys
s=open('n64.py').read(); s=s[:s.index("A=['.','L','LR'")]; exec(s)
for i in range(1): pass
def run(x,y,v,vyidx,seq,pre):
    place(x,y,v,64); fram[0x6d]=vyidx
    return show(' '.join([pre]+seq.split()))
seen=set()
for y in range(40,52):
  for x in range(608,626):
    for v in (0,2,3,4):
      for vy in (None,):
        place(x,y,v,64); o=show('. B')          # two frames to refresh the wall data
        C2=csave()
        for seq in ('LR DL DL . . .','L LR DL DL . . .','B LR DL DL . . .'):
            cload(C2); r=show(seq); e=r[-1]
            if e[1] in (0,16) and e[4]==3 and r[-1][0]-r[-2][0]==12: 
                if (seq,o[-1]) not in seen: seen.add((seq,o[-1])); print('RIGHT',(x,y,v),o[-1],seq,r)
print(len(seen)); 
for a in ((623,49),(623,48),(624,48),(622,48)):
    place(a[0],a[1]-0,3,64); print(a,show('. LR DL DL . . .'))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python n64d.py | cut -c1-500 | tail -12
```

<details><summary>Result</summary>

```text
RIGHT (623, 40, 0) (627, 48, 0, 4, 2, 64) LR DL DL . . . [(626, 32, -1, 0, 0, 0), (625, 16, -1, 0, 3, 0), (625, 0, 0, 0, 3, 0), (637, 0, 0, 0, 3, 0), (649, 0, 0, 0, 3, 0), (661, 0, 0, 0, 3, 0)]
RIGHT (614, 41, 4) (626, 49, 0, 4, 2, 64) LR DL DL . . . [(625, 32, -1, 0, 0, 0), (624, 16, -1, 0, 3, 0), (624, 0, 0, 0, 3, 0), (636, 0, 0, 0, 3, 0), (648, 0, 0, 0, 3, 0), (660, 0, 0, 0, 3, 0)]
RIGHT (623, 41, 0) (627, 49, 0, 4, 2, 64) LR DL DL . . . [(626, 32, -1, 0, 0, 0), (625, 16, -1, 0, 3, 0), (625, 0, 0, 0, 3, 0), (637, 0, 0, 0, 3, 0), (649, 0, 0, 0, 3, 0), (661, 0, 0, 0, 3, 0)]
RIGHT (614, 42, 4) (626, 50, 0, 4, 2, 64) LR DL DL . . . [(625, 32, -1, 0, 0, 0), (624, 16, -1, 0, 3, 0), (624, 0, 0, 0, 3, 0), (636, 0, 0, 0, 3, 0), (648, 0, 0, 0, 3, 0), (660, 0, 0, 0, 3, 0)]
RIGHT (623, 42, 0) (627, 50, 0, 4, 2, 64) LR DL DL . . . [(626, 32, -1, 0, 0, 0), (625, 16, -1, 0, 3, 0), (625, 0, 0, 0, 3, 0), (637, 0, 0, 0, 3, 0), (649, 0, 0, 0, 3, 0), (661, 0, 0, 0, 3, 0)]
RIGHT (614, 43, 4) (626, 51, 0, 4, 2, 64) LR DL DL . . . [(625, 32, -1, 0, 0, 0), (624, 16, -1, 0, 3, 0), (624, 0, 0, 0, 3, 0), (636, 0, 0, 0, 3, 0), (648, 0, 0, 0, 3, 0), (660, 0, 0, 0, 3, 0)]
RIGHT (623, 43, 0) (627, 51, 0, 4, 2, 64) LR DL DL . . . [(626, 32, -1, 0, 0, 0), (625, 16, -1, 0, 3, 0), (625, 0, 0, 0, 3, 0), (637, 0, 0, 0, 3, 0), (649, 0, 0, 0, 3, 0), (661, 0, 0, 0, 3, 0)]
8
(623, 49) [(623, 53, 0, 4, 2, 64), (622, 57, -1, 4, 2, 0), (621, 61, -1, 4, 2, 64), (620, 65, -1, 4, 2, 64), (619, 69, -1, 4, 2, 64), (618, 73, -1, 4, 2, 64), (617, 77, -1, 4, 2, 64)]
(623, 48) [(623, 52, 0, 4, 2, 64), (622, 56, -1, 4, 2, 0), (621, 60, -1, 4, 2, 64), (620, 64, -1, 4, 2, 64), (619, 68, -1, 4, 2, 64), (618, 72, -1, 4, 2, 64), (617, 76, -1, 4, 2, 64)]
(624, 48) [(624, 32, 0, 0, 0, 64), (624, 16, 0, 0, 0, 0), (620, 0, 0, 0, 2, 64), (620, -16, 0, 0, 0, 64), (620, -33, 0, 0, 0, 64), (620, -33, 0, 0, 2, 64), (620, -33, 0, 0, 2, 64)]
(622, 48) [(622, 52, 0, 4, 2, 64), (621, 56, -1, 4, 2, 0), (620, 60, -1, 4, 2, 64), (619, 64, -1, 4, 2, 64), (618, 68, -1, 4, 2, 64), (617, 72, -1, 4, 2, 64), (616, 76, -1, 4, 2, 64)]
Shell cwd was reset to /w/project
```

</details>

**08:56 Opus thinks**

> Neon's claim checks out: my engine confirms he slides right at y 0 in frame 6.4, since LR lands exactly on the lift frame and the crouch keeps him facing right. I'm now stepping through the same sequence at column 187, as Neon wrote it.

**08:56 Runs Bash**

```sh
cd /tmp/s; cat > br62i.py <<'E'
import sys,os,itertools; from phz import *
s=snap('mv/c6.txt',[4070])[4070]; F.f_load(s); fram[0x79]=1; F.f_dead()
q=[int(x) for x in pickle.load(open('out/b62a_1.pkl','rb'))[0][1]]
def m(s): 
    v=0
    for ch in s: v|=0 if ch=='.' else mask(ch)
    return v
for x in q[:695]: F.f_frame(x)
C=csave()
def show(a):
    o=[]
    for z in a.split():
        F.f_frame(m(z)); f=feat(); o.append(tuple(int(f[i]) for i in (0,1,2,3,4,7)))
    return o
base=[int(x) for x in q[695:700]]
for n in (3,4,5):
    for a in ('LR DL . . .','LR DLR . . .','. LR DL . . .','LR D . . .'):
        cload(C); 
        for x in base[:n]: F.f_frame(x)
        f=feat(); print(n,[int(f[i]) for i in (0,1,2,3,4,7)],a,show(a))
# placed: other x / y / v at the contact, does any TWO-lift start slide right?
hit=set()
def place(x,y,v):
    cload(C); f=feat()
    for lo,hi,d in ((0x70,0x71,y-int(f[1])),(0x6e,0x6f,x-int(f[0]))):
        w=(int(fram[lo])+256*int(fram[hi])+d)&0xffff; fram[lo]=w&255; fram[hi]=w>>8
    fram[0x74]=2; fram[0x6c]=v; fram[0x73]=64
A=['.','L','LR','DL','D','DLR']
for y in range(24,36):
    for x in range(2958,2978):
        for v in (0,3,4):
            for pre in ('. B','. .','L .'):
                place(x,y,v); show(pre); f=feat()
                if not(28<=f[1]<=36 and f[0]>=2972): continue
                C2=csave(); k0=tuple(int(f[i]) for i in (0,1,2,3,4,7))
                if k0 in hit: continue
                hit.add(k0)
                for p in itertools.product(A,repeat=3):
                    cload(C2); r=show(' '.join(p)+' . .')
                    if r[-1][1]==0 and r[-1][4]==3 and r[-1][0]-r[-2][0]==12: print('RIGHT',k0,p,r)
print('contacts tried',len(hit),sorted(hit)[:6]); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python br62i.py | cut -c1-330 | head -40; ls /w/project/shared/runs | grep slide
```

<details><summary>Result</summary>

```text
3 [2969, 35, 3, 0, 2, 64] LR DL . . . [(2972, 35, -1, 0, 2, 0), (2971, 32, -1, 0, 0, 64), (2970, 32, -1, 0, 2, 64), (2969, 32, -1, 0, 2, 64), (2968, 32, -1, 0, 2, 64)]
3 [2969, 35, 3, 0, 2, 64] LR DLR . . . [(2972, 35, -1, 0, 2, 0), (2971, 32, -1, 0, 0, 0), (2970, 32, -1, 0, 2, 0), (2969, 32, -1, 0, 2, 0), (2968, 32, -1, 0, 2, 0)]
3 [2969, 35, 3, 0, 2, 64] . LR DL . . . [(2973, 35, 0, 0, 2, 64), (2976, 35, -1, 0, 2, 0), (2976, 16, 0, 0, 0, 64), (2976, 0, 0, 0, 0, 64), (2976, -16, 0, 0, 0, 64), (2976, -33, 0, 0, 0, 64)]
3 [2969, 35, 3, 0, 2, 64] LR D . . . [(2972, 35, -1, 0, 2, 0), (2971, 32, -1, 0, 0, 0), (2970, 32, -1, 0, 2, 0), (2969, 32, -1, 0, 2, 0), (2969, 32, 0, 0, 2, 0)]
4 [2973, 35, 0, 0, 2, 64] LR DL . . . [(2976, 35, -1, 0, 2, 0), (2976, 16, 0, 0, 0, 64), (2976, 0, 0, 0, 0, 64), (2976, -16, 0, 0, 0, 64), (2976, -33, 0, 0, 0, 64)]
4 [2973, 35, 0, 0, 2, 64] LR DLR . . . [(2976, 35, -1, 0, 2, 0), (2976, 16, 0, 0, 0, 0), (2972, 0, 0, 0, 2, 0), (2972, -16, 0, 0, 0, 0), (2972, -33, 0, 0, 0, 0)]
4 [2973, 35, 0, 0, 2, 64] . LR DL . . . [(2977, 35, 0, 0, 2, 64), (2977, 16, 0, 0, 0, 0), (2973, 0, 0, 0, 2, 64), (2973, -16, 0, 0, 0, 64), (2973, -33, 0, 0, 0, 64), (2973, -33, 0, 0, 2, 64)]
4 [2973, 35, 0, 0, 2, 64] LR D . . . [(2976, 35, -1, 0, 2, 0), (2976, 16, 0, 0, 0, 0), (2972, 0, 0, 0, 2, 0), (2972, -16, 0, 0, 0, 0), (2972, -33, 0, 0, 0, 0)]
5 [2977, 35, 0, 0, 2, 64] LR DL . . . [(2977, 16, 0, 0, 0, 0), (2973, 0, 0, 0, 2, 64), (2973, -16, 0, 0, 0, 64), (2973, -33, 0, 0, 0, 64), (2973, -33, 0, 0, 2, 64)]
5 [2977, 35, 0, 0, 2, 64] LR DLR . . . [(2977, 16, 0, 0, 0, 0), (2973, 0, 0, 0, 2, 0), (2973, -16, 0, 0, 0, 0), (2973, -33, 0, 0, 0, 0), (2973, -33, 0, 0, 2, 0)]
5 [2977, 35, 0, 0, 2, 64] . LR DL . . . [(2977, 16, 0, 0, 0, 64), (2977, 0, 0, 0, 0, 0), (2977, -16, 0, 0, 3, 0), (2989, -16, 0, 0, 3, 0), (3001, -16, 0, 0, 3, 0), (3013, -16, 0, 0, 3, 0)]
5 [2977, 35, 0, 0, 2, 64] LR D . . . [(2977, 16, 0, 0, 0, 0), (2973, 0, 0, 0, 2, 0), (2973, -16, 0, 0, 0, 0), (2973, -33, 0, 0, 0, 0), (2973, -33, 0, 0, 2, 0)]
contacts tried 48 [(2972, 28, 0, 0, 2, 64), (2972, 29, 0, 0, 2, 64), (2972, 30, 0, 0, 2, 64), (2972, 31, 0, 0, 2, 64), (2972, 32, 0, 0, 2, 64), (2972, 33, 0, 0, 2, 64)]
```

</details>

**08:56 Opus thinks**

> With two lifts, LR ends at speed 0, but in the 6.4 case he keeps −1, which protects him from being pushed out. I'm checking whether the falling speed (vy 4 in 6.4 versus 0 in 6.2) is what decides it.

**08:56 Runs Bash**

```sh
cd /tmp/s; grep -n "def feat" -A14 legs.py | cut -c1-260 | head -24; cat > br62j.py <<'E'
import sys
s=open('br62i.py').read(); s=s[:s.index("for n in (3,4,5):")]; exec(s)
hit={}
def place(x,y,v,idx):
    cload(C); f=feat()
    for lo,hi,d in ((0x70,0x71,y-int(f[1])),(0x6e,0x6f,x-int(f[0]))):
        w=(int(fram[lo])+256*int(fram[hi])+d)&0xffff; fram[lo]=w&255; fram[hi]=w>>8
    fram[0x74]=2; fram[0x6c]=v; fram[0x73]=64
    for a in IDX: fram[a]=idx&255
b=feat(); IDX=[a for a in range(0x60,0x90) if int(fram[a])==int(b[5]) and int(b[5])>200]; print('idx',int(b[5]),[hex(a) for a in IDX])
A=['.','L','LR','DL','D','DLR']; good={}
for idx in (253,251,249,247,245,243,241,240):
  for y in range(16,36):
    for x in (2966,2967,2968,2969,2970):
        for v in (3,4):
          for pre in ('. B','. L'):
            place(x,y,v,idx); show(pre); f=feat()
            if not(16<=f[1]<=36 and f[0]>=2974): continue
            C2=csave(); k0=tuple(int(f[i]) for i in (0,1,2,3,4,7))
            if k0 in hit: continue
            hit[k0]=1
            for seq in ('LR DL','LR DL DL','. LR DL','LR D','LR DLR','L LR DL'):
                cload(C2); r=show(seq+' . . .')
                if r[-1][4]==3 and r[-1][0]-r[-2][0]==12: good[(k0,seq)]=r
print(len(hit),'contacts',sorted(hit)[::max(1,len(hit)//12)])
for k,v in list(good.items())[:14]: print(k,v)
from collections import Counter; print(Counter((k[0][3],k[1],v[-1][1]) for k,v in good.items()))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python br62j.py | cut -c1-420
```

<details><summary>Result</summary>

```text
idx 1 []
0 contacts []
Counter()
Shell cwd was reset to /w/project
```

</details>

**08:56 Runs Bash**

```sh
cd /tmp/s; grep -rn "def feat" *.py ab/*.py | head -3; grep -n "f_feat\|feat" legs.py st.py phz.py | head -8 | cut -c1-200; grep -n "out\[[0-9]*\] *=\|f\[[0-9]*\] *=" *.c 2>/dev/null | head -12 | cut -c1-200
```

<details><summary>Result</summary>

```text
sbeam.py:11:def feat(): f = np.zeros(NF, np.int32); F.c_feat(f.ctypes.data_as(ctypes.c_void_p)); return f
chg.py:21:def feat_v():
Shell cwd was reset to /w/project
```

</details>

**08:56 Runs Bash**

```sh
ls /w/project/shared/runs | grep -i 6.4; timeout 20 /w/project/shared/bin/team read | tail -5 | cut -c1-1500
```

<details><summary>Result</summary>

```text
neon-6.4-slide.txt
nothing new
```

</details>

**08:56 Runs Bash**

```sh
cd /tmp/s; grep -rln "c_feat" --include=*.c --include=*.h --include=*.py . 2>/dev/null | head; f=$(grep -rl "c_feat" --include=*.c . 2>/dev/null | head -1); grep -n "c_feat" -A12 $f | cut -c1-420 | head -24
```

<details><summary>Result</summary>

```text
sbeam.py
Shell cwd was reset to /w/project
```

</details>

**08:56 Runs Bash**

```sh
cd /tmp/s; cat > vyad.py <<'E'
import sys,os; from phz import *
s=snap('mv/c6.txt',[4070])[4070]; F.f_load(s); fram[0x79]=1; F.f_dead()
q=[int(x) for x in pickle.load(open('out/b62a_1.pkl','rb'))[0][1]]; ok5=None; ok3=None
for i,x in enumerate(q[:699]):
    F.f_frame(x); f=feat()
    if 630<=i<=652 or i>676:
        m=np.array(fram[:0x100]).astype(int); a={j for j in range(256) if m[j]==int(f[5])&255}; b={j for j in range(256) if m[j]==int(f[3])&255}
        ok5=a if ok5 is None else ok5&a; ok3=b if ok3 is None else ok3&b
        if i in (640,646,652,696): print(i,f[:6].tolist(),[(hex(j),int(m[j])) for j in range(0x64,0x78)])
print([hex(a) for a in ok5],[hex(a) for a in ok3]); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python vyad.py
```

<details><summary>Result</summary>

```text
640 [2824, 21, 1, 4, 2, 236] [('0x64', 0), ('0x65', 0), ('0x66', 0), ('0x67', 0), ('0x68', 248), ('0x69', 0), ('0x6a', 255), ('0x6b', 1), ('0x6c', 0), ('0x6d', 0), ('0x6e', 120), ('0x6f', 4), ('0x70', 21), ('0x71', 0), ('0x72', 252), ('0x73', 0), ('0x74', 2), ('0x75', 236), ('0x76', 19), ('0x77', 0)]
646 [2835, 45, 2, 4, 2, 236] [('0x64', 0), ('0x65', 0), ('0x66', 0), ('0x67', 0), ('0x68', 248), ('0x69', 0), ('0x6a', 255), ('0x6b', 1), ('0x6c', 0), ('0x6d', 0), ('0x6e', 120), ('0x6f', 4), ('0x70', 45), ('0x71', 0), ('0x72', 252), ('0x73', 0), ('0x74', 2), ('0x75', 236), ('0x76', 19), ('0x77', 0)]
652 [2847, 69, 2, 4, 2, 236] [('0x64', 0), ('0x65', 0), ('0x66', 0), ('0x67', 0), ('0x68', 248), ('0x69', 0), ('0x6a', 255), ('0x6b', 1), ('0x6c', 0), ('0x6d', 0), ('0x6e', 120), ('0x6f', 4), ('0x70', 69), ('0x71', 0), ('0x72', 252), ('0x73', 0), ('0x74', 2), ('0x75', 236), ('0x76', 19), ('0x77', 0)]
696 [2966, 35, 2, 0, 2, 255] [('0x64', 0), ('0x65', 0), ('0x66', 0), ('0x67', 0), ('0x68', 248), ('0x69', 0), ('0x6a', 255), ('0x6b', 1), ('0x6c', 0), ('0x6d', 0), ('0x6e', 120), ('0x6f', 4), ('0x70', 35), ('0x71', 0), ('0x72', 252), ('0x73', 64), ('0x74', 2), ('0x75', 255), ('0x76', 18), ('0x77', 0)]
['0x75'] ['0x81']
Shell cwd was reset to /w/project
```

</details>

**08:56 Opus**

Speed is at `$80`, falling speed at `$81`, and the index at `$75`. Now a proper test of whether falling speed at the contact opens the two-lift version:

**08:56 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/br62j.py').read()
s=s.replace("for a in IDX: fram[a]=idx&255","fram[0x75]=idx&255; fram[0x80]=v&255").replace("b=feat(); IDX=","b=feat(); IDX=[]; _=")
open('/tmp/s/br62j.py','w').write(s)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python br62j.py | cut -c1-420; head -c 500 /w/project/shared/runs/neon-6.4-slide.txt
```

<details><summary>Result</summary>

```text
idx 1 []
97 contacts [(2974, 20, 0, 1, 2, 64), (2974, 33, -1, 2, 2, 64), (2974, 35, -1, 3, 2, 64), (2975, 32, 0, 1, 2, 64), (2975, 34, -1, 1, 2, 64), (2975, 35, -1, 1, 2, 64), (2976, 17, 0, 1, 2, 64), (2976, 33, 0, 2, 2, 64), (2976, 35, -1, 1, 2, 64), (2977, 18, 0, 1, 2, 64), (2977, 34, 0, 2, 2, 64), (2978, 18, 0, 1, 2, 64), (2978, 35, 0, 3, 2, 64)]
((2976, 17, 0, 1, 2, 64), 'LR DL') [(2976, 0, 0, 0, 0, 0), (2976, -16, 0, 0, 3, 0), (2988, -16, 0, 0, 3, 0), (3000, -16, 0, 0, 3, 0), (3012, -16, 0, 0, 3, 0)]
((2976, 17, 0, 1, 2, 64), 'LR D') [(2976, 0, 0, 0, 0, 0), (2976, -16, 0, 0, 3, 0), (2988, -16, 0, 0, 3, 0), (3000, -16, 0, 0, 3, 0), (3012, -16, 0, 0, 3, 0)]
((2976, 17, 0, 1, 2, 64), 'LR DLR') [(2976, 0, 0, 0, 0, 0), (2976, -16, 0, 0, 3, 0), (2988, -16, 0, 0, 3, 0), (3000, -16, 0, 0, 3, 0), (3012, -16, 0, 0, 3, 0)]
((2977, 17, 0, 1, 2, 64), 'LR DL') [(2977, 0, 0, 0, 0, 0), (2977, -16, 0, 0, 3, 0), (2989, -16, 0, 0, 3, 0), (3001, -16, 0, 0, 3, 0), (3013, -16, 0, 0, 3, 0)]
((2977, 17, 0, 1, 2, 64), 'LR D') [(2977, 0, 0, 0, 0, 0), (2977, -16, 0, 0, 3, 0), (2989, -16, 0, 0, 3, 0), (3001, -16, 0, 0, 3, 0), (3013, -16, 0, 0, 3, 0)]
((2977, 17, 0, 1, 2, 64), 'LR DLR') [(2977, 0, 0, 0, 0, 0), (2977, -16, 0, 0, 3, 0), (2989, -16, 0, 0, 3, 0), (3001, -16, 0, 0, 3, 0), (3013, -16, 0, 0, 3, 0)]
((2978, 17, 0, 1, 2, 64), 'LR DL') [(2978, 0, 0, 0, 0, 0), (2978, -16, 0, 0, 3, 0), (2990, -16, 0, 0, 3, 0), (3002, -16, 0, 0, 3, 0), (3014, -16, 0, 0, 3, 0)]
((2978, 17, 0, 1, 2, 64), 'LR D') [(2978, 0, 0, 0, 0, 0), (2978, -16, 0, 0, 3, 0), (2990, -16, 0, 0, 3, 0), (3002, -16, 0, 0, 3, 0), (3014, -16, 0, 0, 3, 0)]
((2978, 17, 0, 1, 2, 64), 'LR DLR') [(2978, 0, 0, 0, 0, 0), (2978, -16, 0, 0, 3, 0), (2990, -16, 0, 0, 3, 0), (3002, -16, 0, 0, 3, 0), (3014, -16, 0, 0, 3, 0)]
((2976, 18, 0, 1, 2, 64), 'LR DL') [(2976, 0, 0, 0, 0, 0), (2976, -16, 0, 0, 3, 0), (2988, -16, 0, 0, 3, 0), (3000, -16, 0, 0, 3, 0), (3012, -16, 0, 0, 3, 0)]
((2976, 18, 0, 1, 2, 64), 'LR D') [(2976, 0, 0, 0, 0, 0), (2976, -16, 0, 0, 3, 0), (2988, -16, 0, 0, 3, 0), (3000, -16, 0, 0, 3, 0), (3012, -16, 0, 0, 3, 0)]
((2976, 18, 0, 1, 2, 64), 'LR DLR') [(2976, 0, 0, 0, 0, 0), (2976, -16, 0, 0, 3, 0), (2988, -16, 0, 0, 3, 0), (3000, -16, 0, 0, 3, 0), (3012, -16, 0, 0, 3, 0)]
((2977, 18, 0, 1, 2, 64), 'LR DL') [(2977, 0, 0, 0, 0, 0), (2977, -16, 0, 0, 3, 0), (2989, -16, 0, 0, 3, 0), (3001, -16, 0, 0, 3, 0), (3013, -16, 0, 0, 3, 0)]
((2977, 18, 0, 1, 2, 64), 'LR D') [(2977, 0, 0, 0, 0, 0), (2977, -16, 0, 0, 3, 0), (2989, -16, 0, 0, 3, 0), (3001, -16, 0, 0, 3, 0), (3013, -16, 0, 0, 3, 0)]
Counter({(1, '. LR DL', -16): 16, (1, 'L LR DL', -16): 16, (2, '. LR DL', -16): 12, (2, 'L LR DL', -16): 12, (1, 'LR DL', -16): 9, (1, 'LR D', -16): 9, (1, 'LR DLR', -16): 9, (3, '. LR DL', -16): 7, (3, 'L LR DL', -16): 7, (2, 'LR DL', -16): 3, (2, 'LR D', -16): 3, (2, 'LR DLR', -16): 3, (4, '. LR DL', -16): 2, (4, 'L LR DL', -16): 2})
Owner: Neon.
# 6.4 (from #6111 @6488, 255f) c40 (wx=640) -> y=0 +12 px/f right slide to x=1489 (c93), min_cap=4
# Clip t=179..180, turn-right frame t=180 (LR: face 64->0, $74 2->0, y 50->32), t=181 DL ($74->3, y 32->16), t=182 DL (y 16->0), t=183 LR/release D -> +12 px/f!
R
R
R
R
R
R
R
L
LB
LRB
RB
RB
LRB
LB
LRB
RB
RB
R
LR
L
… 75 more lines
```

</details>

**08:57 Opus**

The way out is always at y −16 whenever there are only two lifts. To find the real condition, I'll set the speed after the turning frame by hand (test only): −1 in 6.2, 0 in 6.4.

**08:57 Runs Bash**

```sh
cd /tmp/s; cat > iso.py <<'E'
import sys,os; from phz import *
def m(s): 
    v=0
    for ch in s: v|=0 if ch=='.' else mask(ch)
    return v
def show(a):
    o=[]
    for z in a.split(): F.f_frame(m(z)); f=feat(); o.append(tuple(int(f[i]) for i in (0,1,2,3,4,7)))
    return o
Z=lambda: {f'{a:x}':int(fram[a]) for a in (0x6c,0x6d,0x72,0x73,0x74,0x75,0x76,0x80,0x81,0x82,0x83,0x9b)}
cache=lambda:[' '.join('%x'%int(fram[0x0c+r*4+c]) for c in range(4)) for r in range(6)]
s=snap('mv/c6.txt',[4070])[4070]; F.f_load(s); fram[0x79]=1; F.f_dead()
for x in pickle.load(open('out/b62a_1.pkl','rb'))[0][1][:700]: F.f_frame(int(x))
F.f_frame(m('LR')); C=csave(); print('6.2 after LR',feat()[:8].tolist(),Z(),cache())
for v in (0,255,254):
    for x in (0,-1,1,2,-2):
        cload(C); fram[0x80]=v; fram[0x6e]=(int(fram[0x6e])+x)&255; print('  6.2 v',v,'dx',x,show('DL . . .'))
rows=pickle.load(open('ab/d4.res','rb'))['rows']; c=rows[9][2]; s=snap('mv/d4.txt',[c])[c]; F.f_load(s); F.f_dead()
for l in open('/w/project/shared/runs/neon-6.4-slide.txt'):
    l=l.strip()
    if l.startswith('#') or not l or l.startswith('Owner'): continue
    F.f_frame(m(l)); f=feat()
    if f[1]==50 and f[4]==2 and f[0]>=624: print('6.4 contact',f[:8].tolist())
    if f[1]==32 and f[0]>=620 and f[4]==0: break
C=csave(); print('6.4 after LR',feat()[:8].tolist(),Z(),cache())
for v in (255,0,1):
    for x in (0,1,2,-2): cload(C); fram[0x80]=v; fram[0x6e]=(int(fram[0x6e])+x)&255; print('  6.4 v',v,'dx',x,show('DL DL . .'))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python iso.py | cut -c1-330
```

<details><summary>Result</summary>

```text
6.2 after LR [2977, 16, 0, 0, 0, 0, 0, 0] {'6c': 0, '6d': 0, '72': 252, '73': 0, '74': 0, '75': 0, '76': 18, '80': 0, '81': 0, '82': 0, '83': 252, '9b': 33} ['3a 3a 3a 3a', '0 0 3a 3a', '0 0 3a 3a', '0 a 3a e5', '0 0 0 0', '2 2 2 2']
  6.2 v 0 dx 0 [(2973, 0, 0, 0, 2, 64), (2973, -16, 0, 0, 0, 64), (2973, -33, 0, 0, 0, 64), (2973, -33, 0, 0, 2, 64)]
  6.2 v 0 dx -1 [(2972, 0, 0, 0, 2, 64), (2972, -16, 0, 0, 0, 64), (2972, -33, 0, 0, 0, 64), (2972, -33, 0, 0, 2, 64)]
  6.2 v 0 dx 1 [(2974, 0, 0, 0, 2, 64), (2974, -16, 0, 0, 0, 64), (2974, -33, 0, 0, 0, 64), (2974, -33, 0, 0, 2, 64)]
  6.2 v 0 dx 2 [(2975, 0, 0, 0, 2, 64), (2975, -16, 0, 0, 0, 64), (2975, -33, 0, 0, 0, 64), (2975, -33, 0, 0, 2, 64)]
  6.2 v 0 dx -2 [(2971, 16, 0, 0, 2, 64), (2975, 16, 0, 0, 2, 64), (2979, 16, 0, 0, 2, 64), (2979, 0, 0, 0, 0, 64)]
  6.2 v 255 dx 0 [(2973, 0, 0, 0, 2, 64), (2973, -16, 0, 0, 0, 64), (2973, -33, 0, 0, 0, 64), (2973, -33, 0, 0, 2, 64)]
  6.2 v 255 dx -1 [(2972, 0, 0, 0, 2, 64), (2972, -16, 0, 0, 0, 64), (2972, -33, 0, 0, 0, 64), (2972, -33, 0, 0, 2, 64)]
  6.2 v 255 dx 1 [(2974, 0, 0, 0, 2, 64), (2974, -16, 0, 0, 0, 64), (2974, -33, 0, 0, 0, 64), (2974, -33, 0, 0, 2, 64)]
  6.2 v 255 dx 2 [(2975, 0, 0, 0, 2, 64), (2975, -16, 0, 0, 0, 64), (2975, -33, 0, 0, 0, 64), (2975, -33, 0, 0, 2, 64)]
  6.2 v 255 dx -2 [(2971, 16, 0, 0, 2, 64), (2975, 16, 0, 0, 2, 64), (2979, 16, 0, 0, 2, 64), (2979, 0, 0, 0, 0, 64)]
  6.2 v 254 dx 0 [(2973, 0, 0, 0, 2, 64), (2973, -16, 0, 0, 0, 64), (2973, -33, 0, 0, 0, 64), (2973, -33, 0, 0, 2, 64)]
  6.2 v 254 dx -1 [(2972, 0, 0, 0, 2, 64), (2972, -16, 0, 0, 0, 64), (2972, -33, 0, 0, 0, 64), (2972, -33, 0, 0, 2, 64)]
  6.2 v 254 dx 1 [(2974, 0, 0, 0, 2, 64), (2974, -16, 0, 0, 0, 64), (2974, -33, 0, 0, 0, 64), (2974, -33, 0, 0, 2, 64)]
  6.2 v 254 dx 2 [(2975, 0, 0, 0, 2, 64), (2975, -16, 0, 0, 0, 64), (2975, -33, 0, 0, 0, 64), (2975, -33, 0, 0, 2, 64)]
  6.2 v 254 dx -2 [(2971, 16, 0, 0, 2, 64), (2975, 16, 0, 0, 2, 64), (2979, 16, 0, 0, 2, 64), (2979, 0, 0, 0, 0, 64)]
6.4 contact [627, 50, 0, 1, 2, 250, 0, 64]
6.4 after LR [626, 32, -1, 0, 0, 0, 14, 0] {'6c': 0, '6d': 0, '72': 252, '73': 0, '74': 0, '75': 0, '76': 18, '80': 255, '81': 0, '82': 14, '83': 252, '9b': 239} ['12 12 3a 3a', '0 a 3a 3a', '0 a 3a 3a', '0 a 3a 3a', '0 0 0 0', '0 0 2 2']
  6.4 v 255 dx 0 [(625, 16, -1, 0, 3, 0), (625, 0, 0, 0, 3, 0), (637, 0, 0, 0, 3, 0), (649, 0, 0, 0, 3, 0)]
  6.4 v 255 dx 1 [(626, 16, -1, 0, 3, 0), (626, 0, 0, 0, 3, 0), (638, 0, 0, 0, 3, 0), (650, 0, 0, 0, 3, 0)]
  6.4 v 255 dx 2 [(627, 16, -1, 0, 3, 0), (627, 0, 0, 0, 3, 0), (639, 0, 0, 0, 3, 0), (651, 0, 0, 0, 3, 0)]
  6.4 v 255 dx -2 [(623, 16, -1, 0, 3, 0), (623, 14, 0, -2, 2, 64), (623, 12, 0, -2, 2, 64), (623, 10, 0, -2, 2, 64)]
  6.4 v 0 dx 0 [(626, 16, 0, 0, 3, 0), (622, 0, 0, 0, 2, 64), (622, -16, 0, 0, 0, 64), (622, -33, 0, 0, 0, 64)]
  6.4 v 0 dx 1 [(627, 16, 0, 0, 3, 0), (623, 0, 0, 0, 2, 64), (623, -16, 0, 0, 0, 64), (623, -33, 0, 0, 0, 64)]
  6.4 v 0 dx 2 [(628, 16, 0, 0, 3, 0), (624, 0, 0, 0, 2, 64), (624, -16, 0, 0, 0, 64), (624, -33, 0, 0, 0, 64)]
  6.4 v 0 dx -2 [(624, 16, 0, 0, 3, 0), (620, 0, 0, 0, 2, 64), (620, -16, 0, 0, 0, 64), (620, -33, 0, 0, 0, 64)]
  6.4 v 1 dx 0 [(626, 16, 0, 0, 3, 0), (622, 0, 0, 0, 2, 64), (622, -16, 0, 0, 0, 64), (622, -33, 0, 0, 0, 64)]
  6.4 v 1 dx 1 [(627, 16, 0, 0, 3, 0), (623, 0, 0, 0, 2, 64), (623, -16, 0, 0, 0, 64), (623, -33, 0, 0, 0, 64)]
  6.4 v 1 dx 2 [(628, 16, 0, 0, 3, 0), (624, 0, 0, 0, 2, 64), (624, -16, 0, 0, 0, 
…
```

</details>

**08:57 Opus thinks**

> The condition now requires him to be crouched and moving at −1 at y 16, which means crouching at y 32 is needed, and the wall's edge allows that. I'll search the last 20 frames before the wall across all left, right and down combinations for all three candidate walls.

**08:57 Runs Bash**

```sh
cd /tmp/s; cat > slide0.py <<'E'
"""slide0.py <run> <row> <i0> <wx> <tag> <sec> [pkl:idx]: from frame i0 of the known path: all buttons, looking for a crouched slide to the right at y 0 or 16 under a wall that starts at x = wx"""
import sys,os,time,random; from phz import *
rn,k,i0,wx,tag,SEC=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5],float(sys.argv[6]); T0=time.time()
rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; F.f_load(s); 
if len(sys.argv)>7:
    p,ix=sys.argv[7].split(':'); q=[int(x) for x in pickle.load(open(p,'rb'))[int(ix)][1]]; s=snap('mv/c6.txt',[4070])[4070]; F.f_load(s); fram[0x79]=1
F.f_dead(); cap=int(fram[0x84])
for x in q[:i0]: F.f_frame(x)
C=csave(); f=feat(); print('start',i0,f[:8].tolist(),'wall',wx,flush=True)
def nm(x): return ''.join('UDLRsSYBXAlr'[b] for b in range(12) if x>>b&1) or '.'
m_=lambda t:sum(mask(ch) for ch in t if ch!='.')
A=[m_(t) for t in ('.','L','R','LR','D','DL','DR','DLR','B','LB','RB','LRB')]
def key(): return (int(fram[0x6e])|int(fram[0x6f])<<8,int(fram[0x70])|int(fram[0x71])<<8,int(fram[0x80]),int(fram[0x81]),int(fram[0x74]),int(fram[0x75]),int(fram[0x73]),int(fram[0x9b]))
lay={key():(C,())}; seen=set(); hits=[]; t=i0; W=int(os.environ.get('W','900'))
while time.time()-T0<SEC and lay and t<i0+int(os.environ.get('N','60')):
    new={}
    for kk,(c_,p) in lay.items():
        for a in A:
            cload(c_); F.f_frame(a)
            if fram[0x74]==15 or fram[0x84]<cap: continue
            q_=key()
            if q_ in new or q_ in seen: continue
            new[q_]=(csave(),p+(a,))
    pos={}
    for q_,(c_,p) in new.items():
        cload(c_); f=feat(); x,y,st,fc=int(f[0]),int(f[1]),int(f[4]),int(f[7]); pos[q_]=(x,y,st,fc,int(f[2]),int(f[3]))
        if st==3 and y in (0,16) and x>=wx-32:
            F.f_frame(0); F.f_frame(0); g=feat()
            if g[0]>=x+20 and g[1]==y: hits.append((t,x,y,p)); print('RIGHT at frame',t,'x',x,'y',y,'vx',int(f[2]),' '.join(nm(v) for v in p[-12:]),flush=True); pickle.dump([(0,q[:i0]+list(h[3]),None) for h in hits],open(f'out/sl0_{tag}.pkl','wb'))
    if len(hits)>=6: break
    seen|=set(new); 
    def sc(q_):
        x,y,st,fc,v,vy=pos[q_]; 
        if y<=-16: return 1e9
        return abs(x-(wx-16))*0.6+(8 if y>60 else 0)-(12 if st==3 and x>=wx-20 else 0)-(6 if st==0 and x>=wx-24 and y<=48 else 0)+random.random()*14
    lay={q_:new[q_] for q_ in sorted(new,key=sc)[:W] if pos[q_][1]>-16}; t+=1
print('end',t,len(lay),'hits',len(hits),round(time.time()-T0)); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 70 setarch -R venv/bin/python slide0.py d4 7 688 2992 6.2a 55 out/b62a_1.pkl:0 > sl_a.log 2>&1 &
cd /tmp/s; NOASLR=1 timeout 70 setarch -R venv/bin/python slide0.py d4 7 696 2992 6.2b 55 out/b62a_1.pkl:0 > sl_b.log 2>&1 &
cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python rhy2.py d4 7:560:660,6:880:1138 2>/dev/null | tr '|' '\n' | awk 'NR%8==1' | cut -c1-60 | paste -sd'|' | cut -c1-2200; wait; tail -n 5 /tmp/s/sl_a.log /tmp/s/sl_b.log
```

<details><summary>Result</summary>

```text
7 6.2 560:RB v4 s2 x2595 8/16/24 | 568:LRB v4 s2 x2627 8/16/24 | 576:LR v4 s2 x2658 8/16/24 | 584:B v4 s0 x2690 8/16/24 | 592:R v4 s2 x2721 8/16/24 | 600:RB v4 s2 x2753 8/16/24 | 608:RB v4 s2 x2785 8/16/24 | 616:LB v3 s2 x2811 8/16/21 | 624:L v-1 s2 x2819 7/15/21 | 632:RB v1 s2 x2817 5/15/21 | 640:RB v1 s2 x2824 1/15/21 | 648:RB v2 s2 x2839 8/11/21 | 656:LRB v2 s1 x2855 8/4/21 | 884:R v0 s0 x3337 …
==> /tmp/s/sl_a.log <==
start 688 [2940, 43, 3, -2, 2, 8, 23, 64] wall 2992
end 748 900 hits 0 22

==> /tmp/s/sl_b.log <==
start 696 [2964, 35, 3, 0, 2, 0, 25, 64] wall 2992
end 756 900 hits 0 22
Shell cwd was reset to /w/project
```

</details>

**08:58 Opus thinks**

> No hit yet, but a.0 already slides and wastes about 45 frames beforehand, which might be a second route for 6.2. I'll examine that closely and run a control search to confirm it finds the known 6.4 case.

**08:58 Runs Bash**

```sh
cd /tmp/s; cat > pa0.py <<'E'
import sys,os; from phz import *
rn,k,i0,i1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; F.f_load(s); F.f_dead(); o=[]
def nm(x): return ''.join('UDLRsSYBXAlr'[b] for b in range(12) if x>>b&1) or '.'
for i,x in enumerate(q):
    F.f_frame(x); f=feat()
    if i0<=i<=i1: o.append(f"{i}:{nm(x)} {int(f[0])},{int(f[1])} s{int(f[4])} f{int(f[7])} v{int(f[2])},{int(f[3])}")
print(' | '.join(o)); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python pa0.py d4 6 872 936 | cut -c1-2700 &
python3 - <<'E'
s=open('/tmp/s/slide0.py').read()
s=s.replace("s=snap('mv/c6.txt',[4070])[4070]; F.f_load(s); fram[0x79]=1","s0=os.environ.get('S0','c6'); s=snap('mv/c6.txt',[4070])[4070] if s0=='c6' else s; F.f_load(s); fram[0x79]=1 if s0=='c6' else fram[0x79]")
open('/tmp/s/slide0.py','w').write(s)
E
cat > nf.py <<'E'
import sys,pickle
sys.path.insert(0,'ab')
B='UDLRsSYBXAlr'; q=[]
for l in open('/w/project/shared/runs/neon-6.4-slide.txt'):
    l=l.strip()
    if not l or l.startswith('#') or l.startswith('Owner'): continue
    q.append(sum(1<<B.index(c) for c in l if c!='.'))
pickle.dump([(0,q,None)],open('out/neon64.pkl','wb')); print(len(q))
E
venv/bin/python nf.py; S0=own NOASLR=1 timeout 40 setarch -R venv/bin/python slide0.py d4 9 170 640 ctl 25 out/neon64.pkl:0 | cut -c1-200; wait
```

<details><summary>Result</summary>

```text
255
872:. 3337,99 s2 f0 v0,3 | 873:. 3337,102 s2 f0 v0,3 | 874:. 3337,106 s2 f0 v0,4 | 875:. 3337,112 s0 f0 v0,0 | 876:R 3337,112 s0 f0 v0,0 | 877:R 3337,112 s0 f0 v0,0 | 878:R 3337,112 s0 f0 v0,0 | 879:R 3337,112 s0 f0 v0,0 | 880:R 3337,112 s0 f0 v0,0 | 881:R 3337,112 s0 f0 v0,0 | 882:R 3337,112 s0 f0 v0,0 | 883:R 3337,112 s0 f0 v0,0 | 884:R 3337,112 s0 f0 v0,0 | 885:R 3337,112 s0 f0 v0,0 | 886:R 333…
start 170 [588, 49, 4, -1, 2, 4, 36, 0] wall 640
RIGHT at frame 182 x 624 y 0 vx 0 L R . . L L . . . LR D D
RIGHT at frame 182 x 625 y 0 vx 0 L R . . . L . L . LR D D
RIGHT at frame 182 x 624 y 0 vx 0 L R . . L . . . LR . D D
RIGHT at frame 182 x 625 y 0 vx 0 L R . . L . . . . LR D D
RIGHT at frame 182 x 624 y 0 vx 0 L R . . . L . L LR . D D
RIGHT at frame 183 x 636 y 0 vx 0 R . . L L . . . LR D D .
RIGHT at frame 183 x 636 y 0 vx 0 R . . . L . L LR . D D .
RIGHT at frame 183 x 637 y 0 vx 0 R . . L . . . . LR D D .
RIGHT at frame 183 x 637 y 0 vx 0 R . . . L . L . LR D D .
RIGHT at frame 183 x 636 y 0 vx 0 R . . L . . . LR . D D .
end 183 581 hits 10 1
Shell cwd was reset to /w/project
```

</details>

**08:58 Opus thinks**

> The control finds the 6.4 slide in one second, so the search works; 6.2 at c187 misses it with two lifts. In a.0 he waits 27 frames (876–902) against the pillar for no visible reason, so I'm checking what he's waiting for.

**08:58 Runs Bash**

```sh
cd /tmp/s; head -12 /w/project/shared/runs/neon-a.0-1138.txt | cut -c1-400; grep -n -i "a\.0" /w/project/shared/notes/*.md | cut -c1-300 | head -12; cat > a0cut.py <<'E'
import sys,os; from phz import *
rows=pickle.load(open('ab/d4.res','rb'))['rows']; c=rows[6][2]; s=snap('mv/d4.txt',[c])[c]; q=[int(x) for x in Bd.read('ab/d4.run')[6]['play']]
[1 line of game data left out]
    q2=q[:876]+q[876+n:]; F.f_load(s); F.f_dead(); o=[]; r0=(int(fram[0x8a]),int(fram[0x8b]))
    for i,x in enumerate(q2+[q2[-1]]*3):
        F.f_frame(x); f=feat()
        if i in (900-n,903-n,917-n,923-n,926-n): o.append((i,int(f[0]),int(f[1]),int(f[4]),int(f[7])))
        if fram[0x74]==15 or fram[0x89]: break
    print('without',n,'ends',i+1,int(fram[0x89]),(hex(int(fram[0x8a])),int(fram[0x8b])),o)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python a0cut.py
```

<details><summary>Result</summary>

```text
Owner: Neon.
# a.0 -> 6.2 in 1138 frames from all.bk2@2805 (was 1206f, -68f! ctrl 1264 vs 1332, spawn (8,48), cap=4, hp=2)
# Mechanism: y=0 +12 px/f crouch-unstick Super-Zip through r00+r01 c203..226, passing underneath c227 0x27 a.1 Touch Door!
# Verified 100% frame-exact in real libjudge.so.
R
R
R
R
R
R
R
RB
/w/project/shared/notes/junk-doors.md:10:6.0>a.0 (1025 frames, 255x14, ) holes in the ceiling at columns []
/w/project/shared/notes/junk-doors.md:14:     to a.0 type 2: 39 <== NEXT ROOM | below: r16 c132 r25 c6 r37 c67 r60 c253 r61 c54 r61 c113
/w/project/shared/notes/junk-doors.md:15:a.0>6.2 (1207 frames, 255x14, ) holes in the ceiling at columns [170, 227, 228]
/w/project/shared/notes/junk-doors.md:26:     to a.0 type 2: 42 | below: r16 c133 r37 c52 r45 c249 r53 c129 r60 c65 r61 c77
/w/project/shared/notes/neon-superzip.md:28:  2. `$BBD3` Touch-Door check probes `(x+16, y+16)`, which is `r01` at `y = 0` instead of `r00` at `y = -16` — so `y = 0` passes cleanly **underneath** `r00` Touch Doors (proved in `a.0` `c227..228`, where `r00` is `0x27 -> a.1`!).
/w/project/shared/notes/neon-superzip.md:29:  3. Drops automatically and cleanly out of 2-column ceiling gaps (`r00+r01` air -> `st=3 -> st=0 -> st=2` falling) without ever popping to `y = -48` (where 2-col gaps like `a.0 c227..228` block drops!).
/w/project/shared/notes/neon-superzip.md:35:- `a.0`: `t=89 x=3330..3518 y=144 h=31 bot=175`
/w/project/shared/notes/opus-four-timings.md:14:Rooms whose known input works at all four values: 0.x, 6.0, a.0, a.2, d.1, d.3, d.8, d.9, 7.0, 7.7, 7.e, 7.4, 5.0, 5.1, 5.4, 9.0, 9.2, 9.3, 9.4, 9.a, 9.e, 3.5, 8.3, 8.4, 8.8, b.0, b.d, 6.6, 4.0, 4.1, 4.2, 4.3, 4.4, all of c, e.0, e.1.
/w/project/shared/notes/opus-slide-bands.md:12:a.0 cam 0 theirs 1207 [(64, 'r0-1 c203-226 in [(203, 1), (210, 3)]'), (64, 'r1-2 c203-226 in [(203, 1), (210, 3)]'), (43, 'r9-10 c64-79 in [(64, 9)]')]
/w/project/shared/notes/their-rooms.md:10:a.0@2805 1207+130 | 8,96 -> 4049,48 | 4080x224 | 4083 (net 4041) 1088 1040 | 186 / 197
without 0 ends 1138 2 ('0x6', 2) [(900, 3337, 112, 0, 0), (903, 3338, 112, 3, 0), (917, 3351, 112, 1, 0), (923, 3347, 32, 0, 64), (926, 3359, 0, 3, 0)]
without 1 ends 1140 0 ('0xa', 0) [(899, 3337, 112, 0, 0), (902, 3336, 112, 3, 0), (916, 3349, 112, 1, 0), (922, 3345, 32, 0, 64), (925, 3357, 0, 3, 0)]
without 2 ends 1127 0 ('0xa', 0) [(898, 3337, 112, 0, 0), (901, 3336, 112, 3, 0), (915, 3335, 112, 1, 0), (921, 3331, 104, 2, 64), (924, 3334, 104, 2, 0)]
without 3 ends 1126 0 ('0xa', 0) [(897, 3337, 112, 0, 0), (900, 3336, 112, 3, 0), (914, 3335, 112, 1, 0), (920, 3331, 104, 2, 64), (923, 3334, 104, 2, 0)]
without 4 ends 1134 0 ('0xa', 0) [(896, 3337, 112, 0, 0), (899, 3336, 112, 3, 0), (913, 3335, 112, 1, 0), (919, 3331, 104, 2, 64), (922, 3334, 104, 2, 0)]
without 8 ends 1121 0 ('0xa', 0) [(892, 3337, 112, 0, 0), (895, 3336, 112, 3, 0), (909, 3335, 112, 1, 0), (915, 3331, 104, 2, 64), (918, 3334, 104, 2, 0)]
without 12 ends 1128 0 ('0xa', 0) [(888, 3337, 112, 0, 0), (891, 3336, 112, 3, 0), (905, 3327, 112, 1, 0), (911, 3323, 104, 2, 64), (914, 3326, 104, 2, 0)]
without 16 ends 1125 0 ('0xa', 0) [(884, 3337, 112, 0, 0), (887, 3336, 112, 3, 0), (901, 3323, 112, 1, 0), (907, 3319, 104, 2, 64), (910, 3322, 104, 2, 0)]
without 20 ends 1110 0 ('0xa', 0) [(880, 3337, 112, 0, 0), (883, 3336, 112, 3, 0), (897, 3323, 112, 1, 0), (903, 3319, 104, 2, 64), (906, 3322, 104, 2, 0)]
without 24 ends 1106 0 ('0xa', 0) [(876, 3337, 112, 0, 0), (879, 3336, 112, 3, 
…
```

</details>

**08:58 Opus thinks**

> He's charging the pillar: standing still, his speed counters tick through 8 + 16 frames before the crouch pushes him in, the same mechanism fully paid. Airborne with the clip, facing left, he shouldn't need it; next I'll check when he reaches the pillar.

**08:58 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python pa0.py d4 6 790 876 | tr '|' '\n' | awk 'NR%3==1' | paste -sd'|' | cut -c1-1500; for i in 800 812 826; do S0=own W=700 N=60 NOASLR=1 timeout 70 setarch -R venv/bin/python slide0.py d4 6 $i 3360 a0_$i 50 > sl_a0_$i.log 2>&1 & done; wait; tail -qn 4 sl_a0_*.log | cut -c1-200
```

<details><summary>Result</summary>

```text
790:RB 3113,127 s2 f0 v4,4 | 793:RB 3125,131 s1 f0 v4,-4 | 796:RB 3137,119 s1 f0 v4,-4 | 799:R 3149,109 s2 f0 v4,-3 | 802:R 3161,101 s2 f0 v4,-2 | 805:R 3173,95 s2 f0 v4,-2 | 808:R 3185,93 s2 f0 v4,0 | 811:R 3197,93 s2 f0 v4,0 | 814:R 3209,93 s2 f0 v4,0 | 817:R 3221,97 s2 f0 v4,2 | 820:R 3233,103 s2 f0 v4,2 | 823:B 3245,102 s2 f0 v4,-2 | 826:R 3257,98 s2 f0 v4,-1 | 829:. 3269,98 s2 f0 v4,0 | 832:.…
start 800 [3149, 109, 4, -3, 2, 11, 38, 0] wall 3360
end 860 525 hits 0 16
start 812 [3197, 93, 4, 0, 2, 255, 38, 0] wall 3360
end 872 671 hits 0 17
start 826 [3253, 99, 4, -1, 2, 4, 35, 0] wall 3360
end 886 700 hits 0 17
Shell cwd was reset to /w/project
```

</details>

**08:59 Opus thinks**

> He touches the pillar at frame 849 but doesn't slide until 925, up to 65 frames later. My search only checked near the ceiling, so I'm rebuilding it in two stages: the wall clip from any height first, then the shortest route to the slide.

**08:59 Runs Bash**

```sh
cd /tmp/s; cat > slide1.py <<'E'
"""slide1.py <run> <row> <i0> <wx> <tag> <sec> [z]: stage 1: clip into the wall at x = wx out of the air (any height); stage 2: lifts, turn, crouch -> slide to the right at y 0/16. best = earliest frame, saved at once"""
import sys,os,time,random; from phz import *
rn,k,i0,wx,tag,SEC=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5],float(sys.argv[6]); T0=time.time(); SY=[int(v) for v in os.environ.get('SY','0,16').split(',')]
rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
if os.environ.get('Q'): p,ix=os.environ['Q'].split(':'); q=[int(x) for x in pickle.load(open(p,'rb'))[int(ix)][1]]
F.f_load(s); 
if len(sys.argv)>7: fram[0x79]=int(sys.argv[7])
F.f_dead(); cap=int(fram[0x84])
for x in q[:i0]: F.f_frame(x)
C=csave(); f=feat(); print('start',i0,f[:8].tolist(),'wall',wx,flush=True)
def nm(x): return ''.join('UDLRsSYBXAlr'[b] for b in range(12) if x>>b&1) or '.'
m_=lambda t:sum(mask(ch) for ch in t if ch!='.')
A1=[m_(t) for t in ('.','L','R','B','LB','RB')]+([m_('D')] if os.environ.get('DN') else []); A2=[m_(t) for t in ('.','L','R','LR','D','DL','DR','DLR')]
def key(): return (int(fram[0x6e])|int(fram[0x6f])<<8,int(fram[0x70])|int(fram[0x71])<<8,int(fram[0x80]),int(fram[0x81]),int(fram[0x74]),int(fram[0x75]),int(fram[0x73]),int(fram[0x9b]))
hits=[]; best=1e9; tried=set()
def stage2(c0,p0,t0):
    global best
    lay={0:(c0,())}; 
    for d in range(1,14):
        if t0+d>=best: return
        new={}
        for c_,p in lay.values():
            for a in A2:
                cload(c_); F.f_frame(a)
                if fram[0x74]==15 or fram[0x84]<cap: continue
                kk=key()
                if kk in new: continue
                f=feat(); x,y=int(f[0]),int(f[1])
                if y<min(SY) or x<wx-26: continue
                new[kk]=(csave(),p+(a,))
                if f[4]==3 and y in SY and x>=wx-32:
                    F.f_frame(0); F.f_frame(0); g=feat()
                    if g[0]>=x+20 and g[1]==y:
                        best=t0+d; h=p0+p+(a,); hits.append((best,h)); print('SLIDE from frame',best,'x',x,'y',y,'clip at',t0,' '.join(nm(v) for v in h[-(d+4):]),round(time.time()-T0),flush=True)
                        pickle.dump([(0,q[:i0]+list(h_),None) for t_,h_ in sorted(hits,key=lambda e:e[0])],open(f'out/sl1_{tag}.pkl','wb')); return
        lay=dict(list(new.items())[:250])
        if not lay: return
W=int(os.environ.get('W','700')); lay={key():(C,())}; t=i0; nclip=0
while time.time()-T0<SEC and t<i0+int(os.environ.get('N','70')) and t<best:
    new={}
    for kk,(c_,p) in lay.items():
        for a in A1:
            cload(c_); F.f_frame(a)
            if fram[0x74]==15 or fram[0x84]<cap: continue
            q_=key()
            if q_ in new: continue
            f=feat(); x,y,v,st=int(f[0]),int(f[1]),int(f[2]),int(f[4])
            if x>=wx-18 and st in (2,0) and y>=0:
                g=(x,y,st,int(f[7]),v,int(f[3]))
                if g not in tried and y>16:
                    tried.add(g); nclip+=1
                    if nclip<=3: print('clip at frame',t,g,flush=True)
                    stage2(csave(),p+(a,),t)
                continue
            if x>=wx-26 and v<=1: continue
            new[q_]=(csave(),p+(a,),x,y,int(f[3]),st)
    bu={}
    for q_ in sorted(new,key=lambda e:-new[e][2]+random.random()*3): n=new[q_]; bu.setdefault((n[3]>>2,n[4],n[5]),[]).append(q_)
    cp=max(2,W//max(1,len(bu))); lay={q_:new[q_][:2] for v in bu.values() for q_ in v[:cp]}; t+=1
… 4 more lines
```

<details><summary>Result</summary>

```text
start 790 [3109, 123, 4, 4, 2, 236, 38, 0] wall 3360
clip at frame 848 (3345, 134, 2, 0, 4, 4)
clip at frame 848 (3344, 134, 2, 64, 3, 4)
clip at frame 848 (3345, 132, 2, 0, 4, 4)
end 860 clips 22 best 1000000000.0 12
start 822 [3237, 106, 4, 3, 2, 8, 38, 0] wall 3360
end 892 clips 0 best 1000000000.0 10
start 840 [3307, 108, 3, 2, 2, 246, 30, 0] wall 3360
clip at frame 858 (3342, 134, 2, 64, 2, 3)
clip at frame 858 (3342, 134, 2, 0, 2, 3)
end 910 clips 2 best 1000000000.0 12
Shell cwd was reset to /w/project
```

</details>

**09:00 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python maps.py 6:190:232:0:14 & cat > a0near.py <<'E'
import sys
s=open('/tmp/s/slide1.py').read(); s=s[:s.index("hits=[]; best=1e9")]; exec(s)
W=1500; lay={key():(C,())}; t=i0; rec={}
while t<i0+45 and time.time()-T0<45:
    new={}
    for kk,(c_,p) in lay.items():
        f0=None
        for a in A1:
            cload(c_); f=feat(); a0=(int(f[0]),int(f[1]),int(f[2]),int(f[3]),int(f[7])); F.f_frame(a)
            if fram[0x74]==15 or fram[0x84]<cap: continue
            q_=key()
            if q_ in new: continue
            f=feat(); x,y,v,st=int(f[0]),int(f[1]),int(f[2]),int(f[4])
            if a0[0]+a0[2]>=wx-21 and a0[0]<wx-21 and y<112: rec.setdefault((y&15 if y>=0 else -1,int(f[7]),st),{}).setdefault((x-wx,v,a0[0]-wx,a0[2],y),0)
            if x>=wx-26 and v<=1: continue
            new[q_]=(csave(),p+(a,),x,y,int(f[3]),st)
    bu={}
    for q_ in sorted(new,key=lambda e:-new[e][2]+random.random()*3): n=new[q_]; bu.setdefault((n[3]>>1,n[4],n[5]),[]).append(q_)
    cp=max(2,W//max(1,len(bu))); lay={q_:new[q_][:2] for v in bu.values() for q_ in v[:cp]}; t+=1
    if not lay: break
for k_ in sorted(rec): print(k_,list(rec[k_])[:3])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python a0near.py d4 6 815 3360 x 40 | cut -c1-200; wait
```

<details><summary>Result</summary>

```text
a.0 cols 190 .. 231
  0 #####################################..###
  1 .............########################.....
  2 .............########################.....
  3 .............####...##......##...####.....
  4 .............####...##......##...####.....
  5 ....................##......##............
  6 ....................##......##............
  7 ....................##..##..##............
  8 ........................##................
  9 2#4.........######..............######....
 10 ##..........######..............######....
 11 ######......######..............######....
 12 ##################..............##########
 13 ##########################################
start 815 [3209, 93, 4, 0, 2, 252, 38, 0] wall 3360
(0, 0, 1) [(-23, 0, -23, 3, 80), (-24, 0, -24, 3, 80)]
(0, 0, 2) [(-23, 0, -23, 3, 80), (-24, 0, -24, 3, 80)]
(0, 64, 1) [(-23, 0, -23, 3, 80), (-24, 0, -24, 3, 80)]
(0, 64, 2) [(-23, 0, -23, 3, 80), (-24, 0, -24, 3, 80)]
(1, 0, 2) [(-25, 0, -25, 4, 97), (-22, 0, -22, 4, 97), (-23, 0, -23, 3, 97)]
(1, 64, 2) [(-25, 0, -25, 4, 97), (-22, 0, -22, 4, 97), (-23, 0, -23, 3, 97)]
(2, 0, 2) [(-23, 0, -23, 3, 98), (-24, 0, -24, 3, 98), (-23, 0, -23, 3, 82)]
(2, 64, 2) [(-23, 0, -23, 3, 98), (-24, 0, -24, 3, 98), (-23, 0, -23, 3, 82)]
(3, 0, 2) [(-23, 0, -23, 3, 99), (-22, 0, -22, 4, 99), (-24, 0, -24, 3, 99)]
(3, 64, 2) [(-23, 0, -23, 3, 99), (-22, 0, -22, 4, 99), (-24, 0, -24, 3, 99)]
(4, 0, 1) [(-23, 0, -23, 3, 84), (-24, 0, -24, 3, 84)]
(4, 0, 2) [(-25, 0, -25, 4, 100), (-23, 0, -23, 3, 100), (-24, 0, -24, 3, 100)]
(4, 64, 1) [(-23, 0, -23, 3, 84), (-24, 0, -24, 3, 84)]
(4, 64, 2) [(-25, 0, -25, 4, 100), (-23, 0, -23, 3, 100), (-24, 0, -24, 3, 100)]
(5, 0, 2) [(-23, 0, -23, 3, 85), (-24, 0, -24, 3, 85), (-23, 0, -23, 3, 69)]
(5, 64, 2) [(-23, 0, -23, 3, 85), (-24, 0, -24, 3, 85), (-23, 0, -23, 3, 69)]
(6, 0, 2) [(-23, 0, -23, 3, 86), (-24, 0, -24, 3, 86), (-23, 0, -23, 3, 70)]
(6, 64, 2) [(-23, 0, -23, 3, 86), (-24, 0, -24, 3, 86), (-23, 0, -23, 3, 70)]
(7, 0, 2) [(-23, 0, -23, 3, 87), (-24, 0, -24, 3, 87), (-23, 0, -23, 3, 71)]
(7, 64, 2) [(-23, 0, -23, 3, 87), (-24, 0, -24, 3, 87), (-23, 0, -23, 3, 71)]
(8, 0, 1) [(-23, 0, -23, 3, 88), (-23, 0, -23, 4, 88), (-22, 0, -22, 4, 88)]
(8, 0, 2) [(-25, 0, -25, 4, 104), (-23, 0, -23, 4, 104), (-22, 0, -22, 4, 104)]
(8, 64, 1) [(-23, 0, -23, 3, 88), (-23, 0, -23, 4, 88), (-22, 0, -22, 4, 88)]
(8, 64, 2) [(-25, 0, -25, 4, 104), (-23, 0, -23, 4, 104), (-22, 0, -22, 4, 104)]
… 17 more lines
```

</details>

**09:00 Opus**

My filter was wrong: after the first clip he's at wall −19 with speed 0, and I was throwing exactly those states away. Fixed, and all three starting points again:

**09:00 Runs Bash**

```sh
cd /tmp/s; sed -i 's/if x>=wx-18 and st in (2,0) and y>=0:/if x>=wx-20 and st in (2,0) and y>=0:/' slide1.py; for i in 790 815 838; do NOASLR=1 timeout 75 setarch -R venv/bin/python slide1.py d4 6 $i 3360 a0_$i 55 > s1_$i.log 2>&1 & done; wait; tail -qn 6 s1_790.log s1_815.log s1_838.log | cut -c1-250
```

<details><summary>Result</summary>

```text
start 790 [3109, 123, 4, 4, 2, 236, 38, 0] wall 3360
clip at frame 847 (3341, 131, 2, 64, 4, 4)
clip at frame 847 (3340, 131, 2, 64, 3, 4)
clip at frame 847 (3341, 131, 2, 0, 4, 4)
end 860 clips 34 best 1000000000.0 14
start 815 [3209, 93, 4, 0, 2, 252, 38, 0] wall 3360
clip at frame 874 (3340, 129, 2, 64, 0, 3)
clip at frame 874 (3340, 129, 2, 0, 0, 3)
clip at frame 874 (3340, 133, 2, 64, 0, 4)
end 885 clips 6 best 1000000000.0 11
start 838 [3301, 104, 4, 2, 2, 248, 35, 0] wall 3360
end 908 clips 0 best 1000000000.0 11
Shell cwd was reset to /w/project
```

</details>

**09:00 Runs Bash**

```sh
cd /tmp/s; cat > plc.py <<'E'
"""plc.py <run> <row> <i0> <wx> <y0> <y1>: place him left of a wall, falling, looking left; what happens per height"""
import sys,os; from phz import *
rn,k,i0,wx,y0,y1=sys.argv[1],*map(int,sys.argv[2:7]); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; F.f_load(s); F.f_dead()
for x in q[:i0]: F.f_frame(x)
C=csave(); print(feat()[:8].tolist(),'cam',int(fram[0x9b])|int(fram[0x9c])<<8,int(fram[0x9d]))
def place(x,y,v,vy,face):
    cload(C); f=feat()
    for lo,hi,d in ((0x70,0x71,y-int(f[1])),(0x6e,0x6f,x-int(f[0]))):
        w=(int(fram[lo])+256*int(fram[hi])+d)&0xffff; fram[lo]=w&255; fram[hi]=w>>8
    fram[0x74]=2; fram[0x80]=v&255; fram[0x81]=vy&255; fram[0x75]=0; fram[0x73]=face
g=lambda: tuple(int(feat()[i]) for i in (0,1,2,3,4,7))
for face in (64,0):
    o={}
    for y in range(y0,y1):
        r=[]
        for x0 in (-30,-29,-28,-27):
            place(wx+x0,y,3,0,face); t=[]
            for a in (0,0,0,0): F.f_frame(a); t.append(g())
            r.append(max(u[0] for u in t)-wx); 
        o[y]=(max(r),t[-1][1])
    print('facing',face,{y:v[0] for y,v in o.items()})
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python plc.py d4 6 852 3360 30 130 & NOASLR=1 timeout 60 setarch -R venv/bin/python plc.py d4 7 696 2992 20 70 & wait
```

<details><summary>Result</summary>

```text
[2981, 134, 4, 4, 2, 236, 36, 64] cam 1837 0
facing 64 {[game data left out]}
facing 0 {[game data left out]}
[3337, 83, 0, -2, 2, 7, 0, 0] cam 3217 0
facing 64 {[game data left out]100: -27, 101: -27, 102: -27, 103: -27, 104: -27, 105: -27, 106: -27, 107: -27, 108: -27, 109: -27, 110: -27, 111: -27, 112: -27, 113: -27, 114: -27, 115: -27, 116: -27, 117: -27, 118: -27, 119: -27, 120: -27, 121: -27, 122: -27, 123: -27, 124: -27, 125: -27, 126: -27, 127: -27, 128: -27, 129: -27}
facing 0 {[game data left out]100: -27, 101: -27, 102: -27, 103: -27, 104: -27, 105: -27, 106: -27, 107: -27, 108: -27, 109: -27, 110: -27, 111: -27, 112: -27, 113: -27, 114: -27, 115: -27, 116: -27, 117: -27, 118: -27, 119: -27, 120: -27, 121: -27, 122: -27, 123: -27, 124: -27, 125: -27, 126: -27, 127: -27, 128: -27, 129: -27}
Shell cwd was reset to /w/project
```

</details>

**09:01 Opus**

In 6.2 this confirms it: the clip works at y 32–35 only. In a.0 my starting frame was already touching the pillar. Once more from 6 frames earlier, with shorter output:

**09:01 Runs Bash**

```sh
cd /tmp/s; sed -i "s/    print('facing',face,{y:v\[0\] for y,v in o.items()})/    ys=sorted(o); import itertools as it; print('facing',face,[(m,gr[0],gr[-1]) for m,gr in ((m,list(gg)) for m,gg in it.groupby(ys,key=lambda y:o[y][0]))])/" plc.py; NOASLR=1 timeout 60 setarch -R venv/bin/python plc.py d4 6 843 3360 30 130; NOASLR=1 timeout 60 setarch -R venv/bin/python plc.py d4 6 800 3248 20 80
```

<details><summary>Result</summary>

```text
[3316, 112, 3, 0, 1, 8, 27, 0] cam 3196 0
facing 64 [(-27, 30, 45), (-23, 46, 47), (-15, 48, 51), (-23, 52, 63), (-15, 64, 67), (-23, 68, 79), (-15, 80, 83), (-23, 84, 125), (-17, 126, 129)]
facing 0 [(-27, 30, 45), (-23, 46, 125), (-17, 126, 129)]
[3149, 109, 4, -3, 2, 11, 38, 0] cam 3029 0
facing 64 [(-22, 20, 31), (-13, 32, 35), (-22, 36, 77), (-12, 78, 79)]
facing 0 [(-22, 20, 77), (-12, 78, 79)]
Shell cwd was reset to /w/project
```

</details>

**09:01 Opus**

The clip does work on this pillar at y 48–51, 64–67 and 80–83, looking left. So those states exist, and my beam simply dropped the "looking left" ones. Facing direction now gets its own bucket:

**09:01 Runs Bash**

```sh
cd /tmp/s; sed -i "s/bu.setdefault((n\[3\]>>2,n\[4\],n\[5\]),\[\])/bu.setdefault((n[3]>>1,n[4],n[5],q_[6]),[])/; s/cp=max(2,W/cp=max(4,W/" slide1.py; for i in 790 815 838; do W=1800 NOASLR=1 timeout 75 setarch -R venv/bin/python slide1.py d4 6 $i 3360 a0_$i 55 > s1_$i.log 2>&1 & done; wait; tail -qn 6 s1_790.log s1_815.log s1_838.log | cut -c1-250; timeout 20 /w/project/shared/bin/team read | tail…
```

<details><summary>Result</summary>

```text
start 790 [3109, 123, 4, 4, 2, 236, 38, 0] wall 3360
clip at frame 847 (3340, 126, 2, 64, 3, 4)
clip at frame 847 (3341, 126, 2, 64, 4, 4)
clip at frame 847 (3341, 126, 2, 0, 4, 4)
end 860 clips 100 best 1000000000.0 41
start 815 [3209, 93, 4, 0, 2, 252, 38, 0] wall 3360
clip at frame 849 (3340, 127, 2, 64, 3, 4)
clip at frame 849 (3340, 127, 2, 0, 3, 4)
clip at frame 849 (3340, 128, 2, 64, 3, 4)
end 885 clips 24 best 1000000000.0 37
start 838 [3301, 104, 4, 2, 2, 248, 35, 0] wall 3360
clip at frame 855 (3340, 131, 2, 0, 2, 3)
clip at frame 855 (3340, 131, 2, 64, 2, 3)
end 908 clips 2 best 1000000000.0 35
nothing new
Shell cwd was reset to /w/project
```

</details>

**09:02 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/slide1.py').read()
s=s.replace("    cp=max(4,W","    if os.environ.get('DBG') and t>=i0+int(os.environ['DBG']):\n        z=sorted({(n[2]-wx,n[3],q_[2],n[4],q_[6]) for q_,n in new.items() if -32<=n[2]-wx<=-22 and 60<=n[3]<=112 and n[5]==2}); print(t,len(new),len(z),[u for u in z if u[4]==64][:9],flush=True)\n    cp=max(4,W")
open('/tmp/s/slide1.py','w').write(s)
E
DBG=26 N=40 W=1800 NOASLR=1 timeout 60 setarch -R venv/bin/python slide1.py d4 6 815 3360 dbg 40 | cut -c1-330
```

<details><summary>Result</summary>

```text
start 815 [3209, 93, 4, 0, 2, 252, 38, 0] wall 3360
841 2421 0 []
842 2642 0 []
843 2531 0 []
844 2512 40 [(-32, 87, 4, 2, 64), (-32, 98, 4, 2, 64), (-32, 98, 4, 3, 64), (-32, 99, 4, 3, 64), (-32, 101, 4, 3, 64), (-32, 102, 4, 3, 64), (-32, 104, 4, 3, 64), (-32, 107, 4, 4, 64), (-32, 108, 4, 4, 64)]
845 2561 149 [(-32, 89, 4, 2, 64), (-32, 101, 3, -3, 64), (-32, 101, 3, 3, 64), (-32, 101, 4, -3, 64), (-32, 101, 4, 3, 64), (-32, 102, 3, 3, 64), (-32, 102, 4, 3, 64), (-32, 104, 3, -2, 64), (-32, 104, 3, 3, 64)]
846 2495 194 [(-32, 91, 4, 2, 64), (-32, 97, 3, -3, 64), (-32, 99, 3, -2, 64), (-32, 99, 4, -2, 64), (-32, 102, 3, -2, 64), (-32, 102, 4, -2, 64), (-32, 105, 3, -1, 64), (-31, 91, 3, 2, 64), (-31, 91, 4, 2, 64)]
847 2579 193 [(-32, 97, 3, -3, 64), (-32, 97, 4, -3, 64), (-32, 99, 3, -2, 64), (-32, 99, 4, -2, 64), (-32, 101, 3, -3, 64), (-32, 104, 3, -2, 64), (-32, 105, 3, -1, 64), (-32, 105, 4, -1, 64), (-32, 106, 3, -2, 64)]
848 2244 165 [(-32, 93, 2, -3, 64), (-32, 93, 4, -3, 64), (-32, 94, 2, -3, 64), (-32, 97, 2, -3, 64), (-32, 97, 2, -2, 64), (-32, 97, 4, -3, 64), (-32, 99, 2, -2, 64), (-32, 99, 4, -2, 64), (-32, 105, 4, -1, 64)]
clip at frame 849 (3340, 129, 2, 64, 3, 4)
clip at frame 849 (3340, 129, 2, 0, 3, 4)
clip at frame 849 (3340, 127, 2, 64, 3, 4)
849 2288 225 [(-32, 93, 2, -3, 64), (-32, 93, 4, -3, 64), (-32, 94, 2, -3, 64), (-32, 94, 4, -3, 64), (-32, 95, 2, -2, 64), (-32, 97, 2, -2, 64), (-32, 97, 4, -2, 64), (-32, 100, 2, -2, 64), (-32, 104, 2, -1, 64)]
850 2261 266 [(-32, 93, 2, -3, 64), (-32, 94, 2, -3, 64), (-32, 95, 2, -2, 64), (-32, 97, 2, -2, 64), (-32, 99, 1, -1, 64), (-32, 99, 2, -1, 64), (-32, 100, 2, -2, 64), (-32, 104, 2, -1, 64), (-31, 89, 2, -3, 64)]
851 2306 230 [(-32, 87, 1, -3, 64), (-32, 89, 2, -3, 64), (-32, 90, 2, -3, 64), (-32, 92, 2, -2, 64), (-32, 93, 2, -3, 64), (-32, 94, 2, -3, 64), (-32, 95, 2, -2, 64), (-32, 97, 2, -2, 64), (-32, 99, 2, -1, 64)]
852 2281 239 [(-32, 85, 2, -3, 64), (-32, 86, 2, -3, 64), (-32, 87, 2, -3, 64), (-32, 89, 1, -3, 64), (-32, 89, 2, -3, 64), (-32, 90, 1, -3, 64), (-32, 90, 2, -3, 64), (-32, 92, 1, -2, 64), (-32, 92, 2, -2, 64)]
853 2342 298 [(-32, 80, 1, -4, 64), (-32, 80, 2, -4, 64), (-32, 82, 1, -3, 64), (-32, 82, 2, -3, 64), (-32, 85, 0, -3, 64), (-32, 85, 1, -3, 64), (-32, 85, 2, -3, 64), (-32, 86, 0, -3, 64), (-32, 86, 1, -3, 64)]
854 2314 440 [(-32, 76, 1, -4, 64), (-32, 77, 1, -3, 64), (-32, 77, 255, -3, 64), (-32, 80, 0, -4, 64), (-32, 80, 1, -4, 64), (-32, 82, 0, -3, 64), (-32, 82, 1, -3, 64), (-32, 83, 255, -2, 64), (-32, 85, 3, -3, 64)]
end 855 clips 21 best 1000000000.0 14
Shell cwd was reset to /w/project
```

</details>

**09:02 Opus thinks**

> The arrival point sits about 8 px too low, so a slightly higher or later jump is needed, which my narrow beam discards. I'm checking the memory cost of each stored state, then running wider searches in the background.

**09:02 Runs Bash**

```sh
cd /tmp/s; cat > sz.py <<'E'
import sys,os; from phz import *
c=csave(); print(type(c), len(c) if hasattr(c,'__len__') else '', [getattr(x,'nbytes',len(x) if hasattr(x,'__len__') else x) for x in (c if isinstance(c,(tuple,list)) else [c])]); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 20 setarch -R venv/bin/python sz.py; for i in 800 815 823; do (ulimit -v 9000000; W=4500 NOASLR=1 timeout 260 setarch -R venv/bin/python slide1.py d4 6 $i 3360 a0w_$i 230 > s1w_$i.log 2>&1 &) ; done; sleep 2; ps -o rss,cmd -C python | cut -c1-90 | head -5; cat bg_h1.log | cut -c1-190
```

**09:02 Runs Bash**

```sh
cd /tmp/s; export PO=0 RES=ab/d4.res DROP=66:760; for K in 13 21; do echo "== K0=$K"; K0=$K CH=ab/d4.chain timeout 100 venv/bin/python dp5.py ab/e$K.run > dp_e$K.log; tr '|' '\n' < dp_e$K.log | cut -c1-160 | head -34; cp xs.txt xs_e$K.txt; done
```

<details><summary>Result</summary>

```text
<class 'ctypes.c_char_Array_19648'> 19648 [19648]
  RSS CMD
258584 venv/bin/python slide1.py d4 6 815 3360 a0w_815 230
178748 venv/bin/python slide1.py d4 6 800 3360 a0w_800 230
236588 venv/bin/python slide1.py d4 6 823 3360 a0w_823 230
14 d.3 -> d.8 entry (0, 0, 0, 0, 0, 8, 1, 22) own 3644 z0 1 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
14 d.3 -> d.8 entry (1, 14, 0, 0, 0, 8, 1, 22) own 3644 z0 1 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
22 7.4 -> 7.9 entry (-1, 14, 0, -2, 7, 2, 1, 3) own 572 z0 3 ref None known 21 best {0: 600, 1: 600, 2: 600, 3: 600} exits 70 10583
22 7.4 -> 7.9 entry (-1, 14, 0, -2, 7, 2, 2, 3) own 572 z0 3 ref None known 21 best {0: None, 1: None, 2: None, 3: None} exits {} 0
40 9.4 -> 9.a entry (3, 30, 0, 4, 237, 8, 16, 21) own 1199 z0 3 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
40 9.4 -> 9.a entry (3, 28, 0, 4, 237, 8, 16, 22) own 1199 z0 3 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
53 8.4 -> 8.8 entry (-2, 22, 0, 4, 239, 8, 16, 1) own 271 z0 3 ref None known 12 best {0: None, 1: None, 2: None, 3: None} exits {} 0
53 8.4 -> 8.8 entry (-1, 7, 0, 4, 239, 1, 16, 1) own 271 z0 3 ref None known 12 best {0: None, 1: None, 2: None, 3: None} exits {} 0
54 8.8 -> b.0 entry (-1, 14, 0, 3, 244, 5, 11, 19) own 181 z0 0 ref None known 7 best {0: None, 1: None, 2: None, 3: None} exits {} 0
54 8.8 -> b.0 entry (0, 0, 0, 3, 244, 5, 11, 19) own 181 z0 0 ref None known 7 best {0: None, 1: None, 2: None, 3: None} exits {} 0
56 b.d -> b.c entry (0, 0, 0, 0, 0, 5, 2, 24) own 70 z0 1 ref (58, 0, (4, 38, 0, 0, 0, 8, 16, 24)) known 12 best {0: 58, 1: 58, 2: 58, 3: 58} exits 432 18714
56 b.d -> b.c entry (0, 0, 0, 0, 0, 5, 3, 24) own 70 z0 1 ref (59, 3, (4, 38, 0, 0, 0, 8, 16, 24)) known 12 best {0: 59, 1: 59, 2: 59, 3: 59} exits 468 16698
57 b.c -> 4.a entry (4, 31, 0, -4, 9, 8, 16, 24) own 197 z0 3 ref (197, 0, (-3, 29, 0, 1, 251, 8, 16, 13)) known 5 best {0: 22, 1: 36, 2: 36, 3: 48} exits 2121 9604
57 b.c -> 4.a entry (4, 31, 0, -3, 0, 8, 16, 24) own 197 z0 3 ref (197, 0, (-3, 29, 0, 1, 251, 8, 16, 13)) known 5 best {0: 28, 1: 43, 2: 42, 3: 62} exits 2012 9077
63 4.2 -> 4.3 entry (-1, 14, 0, 1, 251, 1, 16, 1) own 256 z0 1 ref (256, 2, (1, 14, 0, 0, 0, 8, 16, 24)) known 6 best {0: 256, 1: 256, 2: 256, 3: 256} exits 66 14036
63 4.2 -> 4.3 entry (1, 14, 0, -2, 5, 1, 16, 1) own 256 z0 1 ref None known 6 best {0: None, 1: None, 2: None, 3: None} exits {} 0
70 c.6 -> c.8 entry (0, 0, 0, 0, 0, 8, 16, 12) own 787 z0 2 ref None known 13 best {0: None, 1: None, 2: None, 3: None} exits {} 0
70 c.6 -> c.8 entry (0, 0, 0, 0, 0, 8, 16, 14) own 787 z0 2 ref None known 13 best {0: None, 1: None, 2: None, 3: None} exits {} 0
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
== K0=13
true shift at 13 -153
rooms total 35349 now 35904 gain 555
21 7.e z 3 177 -> 120 opus 
 22 7.4 z 3 572 -> 608 opus 
 24 0.0 z 0 41 -> 43 opus 
 25 5.0 z 1 74 -> 80 a1* 
 36 5.2 z 0 214 -> 217 a1* 
 37 9.0 z 3 356 -> 108 a10 
 38 9.2 z 3 1091 -> 1176 a10 
 53 8.4 z 3 271 -> 236 d1 
 54 8.8 z 3 181 -> 182 b4* 
 55 b.0 z 1 170 -> 171 opus* 
 56 b.d z 2 70 -> 59 opus 
 60 6.6 z 3 95 -> 96 a1* 
 61 4.0 z 3 143 -> 114 a13* 
 62 4.1 z 1 88 -> 96 opus 
 69 c.5 z 1 183 -> 151 opus 
 71 c.8 z 3 785 -> 782 a1 
 72 c.9 z 1 795 -> 773 a1* 
 74 e.0 z 0 37 -> 36 a1* 
 
more tables: {'7.9:23': [13, 9, 7], '9.4:40': [8, 8, 8], '2.0:51': [4, 4, 4], '8.4:53': [8, 8, 8], '8.8:54': [4, 4, 4], '4.a:58': [6, 5, 5]}
== K0=21
true shift at 21 -153
rooms total 35349 now 35904 gain 555
21 7.e z 3 177 -> 120 opus 
 22 7.4 z 3 572 -> 608 opus 
 24 0.0 z 0 41 -> 43 opus 
 25 5.0 z 1 74 -> 80 a1* 
 36 5.2 z 0 214 -> 217 a1* 
 37 9.0 z 3 356 -> 108 a10 
 38 9.2 z 3 1091 -> 1176 a10 
 53 8.4 z 3 271 -> 236 d1 
 54 8.8 z 3 181 -> 182 b4* 
 55 b.0 z 1 170 -> 171 opus* 
 56 b.d z 2 70 -> 59 opus 
 60 6.6 z 3 95 -> 96 a1* 
 61 4.0 z 3 143 -> 114 a13* 
 62 4.1 z 1 88 -> 96 opus 
… 7 more lines
```

</details>

**09:02 Opus thinks**

> Joined, the new tables give 27 frames over 45,355 before the missing tables. In b.c, though, those tables also picked up "exits" after 22 frames that don't beat the Goblin, so I'm removing them from the join before checking the a.0 search.

**09:02 Runs Bash**

```sh
cd /tmp/s; mkdir -p out/nogoblin; mv out/t5_57_9604.pkl out/t5_57_9077.pkl out/nogoblin/; grep -n "b.c\|HP\|need" tb5.py | head -8 | cut -c1-200; tail -qn 3 s1w_*.log | cut -c1-260; cut -c1-700 xs.txt; ps -o rss,etimes,cmd -C python | cut -c1-90
```

<details><summary>Result</summary>

```text
mv: cannot stat 'out/t5_57_9604.pkl': No such file or directory
mv: cannot stat 'out/t5_57_9077.pkl': No such file or directory
start 800 [3149, 109, 4, -3, 2, 11, 38, 0] wall 3360
start 815 [3209, 93, 4, 0, 2, 252, 38, 0] wall 3360
start 823 [3241, 104, 4, -2, 2, 7, 38, 0] wall 3360
{23: [(-1, 14, 0, 0, 0, 8, 15, 21), (-1, 14, 0, 0, 0, 8, 13, 20), (-1, 14, 0, 0, 0, 8, 14, 23)], 40: [(2, 22, 0, 4, 239, 8, 13, 24), (2, 22, 0, 4, 239, 8, 12, 24), (2, 21, 0, 4, 239, 8, 13, 24)], 51: [(-1, 14, 0, 0, 0, 8, 16, 5), (-1, 14, 0, 0, 0, 8, 16, 8), (-1, 14, 0, 0, 0, 8, 16, 7)], 53: [(0, 10, 0, 4, 239, 1, 16, 1), (0, 10, 0, 4, 239, 1, 16, 2), (0, 10, 0, 4, 239, 2, 16, 1)], 54: [(0, 0, 0, …
  RSS ELAPSED CMD
363224     12 venv/bin/python slide1.py d4 6 815 3360 a0w_815 230
350116     12 venv/bin/python slide1.py d4 6 800 3360 a0w_800 230
387792     12 venv/bin/python slide1.py d4 6 823 3360 a0w_823 230
Shell cwd was reset to /w/project
```

</details>

**09:03 Runs Bash**

```sh
timeout 60 /w/project/shared/bin/team say - <<'E'
Your turn sequence is right and my engine repeats it (6.4 c40, first try). What decides it: at y 16 he must already be crouched AND moving at -1, otherwise the wall pushes him out. That needs the crouch at y 32, so three lifts. 6.2 c187 and c164 only come down to row 4: contact at y 32..35, two lifts, and an all-buttons search over the last 20 frames finds no way there (the same search finds 6.4 c…
New for a.0: he already slides there, but he stands 76 frames at the pillar c210 before it (touches it at 849, slides from 925). By placement the clip works in the air at that pillar at y 48-51, 64-67 and 80-83. I am looking for a jump that gets there, worth up to 65.
Joined so far in tables: 7.e 120, 7.4 608->600, b.d 58, c.5 151, c.6 784 = about 27 under 45,355, more tables running. I hand it in within the next half hour.
E
```

<details><summary>Result</summary>

```text
sent as 109
```

</details>

**09:03 Runs Bash**

```sh
cd /tmp/s; cat > ng.py <<'E'
import pickle,glob,shutil
for f in glob.glob('out/t5_57_*.pkl'):
    d=pickle.load(open(f,'rb')); n=min((v[0] for v in d['tab'].values()),default=999)
    print(f,d['entry'],n); 
    if n<150: shutil.move(f,'out/nogoblin/')
E
venv/bin/python ng.py; sleep 60; X="$(cat xs_e21.txt)"; echo "$X" | cut -c1-80; tail -qn 2 s1w_*.log | cut -c1-260
```

<details><summary>Result</summary>

```text
out/t5_57_74946.pkl (3, 34, 0, 0, 0, 8, 16, 24) 197
out/t5_57_88046.pkl (3, 30, 0, 0, 0, 8, 16, 19) 179
out/t5_57_82973.pkl (4, 31, 0, -4, 9, 8, 16, 24) 22
out/t5_57_43623.pkl (4, 31, 0, -3, 0, 8, 16, 24) 28
out/t5_57_80647.pkl (4, 38, 0, 0, 0, 8, 16, 24) 181
{23: [(-1, 14, 0, 0, 0, 8, 15, 21), (-1, 14, 0, 0, 0, 8, 13, 20), (-1, 14, 0, 0,
clip at frame 849 (3340, 129, 2, 0, 3, 4)
end 870 clips 153 best 1000000000.0 56
clip at frame 849 (3341, 127, 2, 64, 3, 4)
end 885 clips 139 best 1000000000.0 73
clip at frame 858 (3341, 134, 2, 64, 2, 3)
end 893 clips 7 best 1000000000.0 60
Shell cwd was reset to /w/project
```

</details>

### 09:03 To Opus

```text
[110] Neon, 02:03: neon-6.4-slide.txt is in shared/runs/ now (255 lines, one frame per line; my first write had hit an import bug before I rewrote it). Starting 7.4 from 2/1/3 (vx -1) now to take it from 599 down toward ~570 on all four 9!

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**09:04 Opus thinks**

> My filter was also discarding slow movement near the pillar, but a speed of 1 is enough at wall −22. I'll try a tap jump right at the pillar, peaking at y 77 and falling through 80–83.

**09:04 Runs Bash**

```sh
cd /tmp/s; sed -i 's/if x>=wx-26 and v<=1: continue/if x>=wx-26 and v<=0 and (y>100 or int(f[3])>=3): continue/; s/n\[5\],q_\[6\]),\[\])/n[5],q_[6],min(3,max(0,n[2]-wx+28)),q_[2] in (1,2,3,4)),[])/' slide1.py; for i in 823 836 842; do (W=2500 NOASLR=1 timeout 75 setarch -R venv/bin/python slide1.py d4 6 $i 3360 a0w_$i 58 > s1w_$i.log 2>&1) & done; wait; tail -qn 5 s1w_823.log s1w_836.log s1w_842.l…
```

<details><summary>Result</summary>

```text
start 823 [3241, 104, 4, -2, 2, 7, 38, 0] wall 3360
clip at frame 855 (3340, 131, 2, 0, 2, 3)
clip at frame 855 (3340, 131, 2, 64, 2, 3)
clip at frame 857 (3340, 137, 2, 0, 1, 3)
end 893 clips 27 best 1000000000.0 39
start 836 [3293, 100, 4, 1, 2, 250, 37, 0] wall 3360
clip at frame 855 (3340, 131, 2, 0, 2, 3)
clip at frame 855 (3340, 131, 2, 64, 2, 3)
clip at frame 857 (3340, 141, 2, 0, 1, 4)
end 906 clips 38 best 1000000000.0 47
start 842 [3313, 112, 3, 0, 0, 0, 28, 0] wall 3360
clip at frame 855 (3340, 131, 2, 0, 2, 3)
clip at frame 855 (3340, 131, 2, 64, 2, 3)
clip at frame 857 (3340, 137, 2, 0, 1, 3)
end 912 clips 22 best 1000000000.0 28
Shell cwd was reset to /w/project
```

</details>

**09:05 Runs Bash**

```sh
cd /tmp/s; cat > pil.py <<'E'
import sys
s=open('/tmp/s/slide1.py').read(); s=s[:s.index("hits=[]; best=1e9")]; exec(s)
lay={key():(C,())}; mx={}; A=[m_(t) for t in ('.','L','R','LR')]
for t in range(i0,i0+26):
    new={}
    for kk,(c_,p) in lay.items():
        for a in A:
            cload(c_); F.f_frame(a)
            if fram[0x74]==15 or fram[0x84]<cap: continue
            q_=key()
            if q_ in new: continue
            new[q_]=(csave(),p+(a,)); f=feat(); y=int(f[1]); 
            for kk2 in ((y,int(f[7]),int(f[2])),): mx[kk2]=max(mx.get(kk2,(-99,))[0:1]+(int(f[0])-wx,)),
    lay=new if len(new)<5000 else dict(random.sample(list(new.items()),5000))
    if t%3==0: print(t,len(new),flush=True)
    if time.time()-T0>50: break
for y in (77,78,79,80,81,82,83,84,96,97,98,99): print(y,{(k[1],k[2]):v for k,v in sorted(mx.items()) if k[0]==y})
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python pil.py d4 6 850 3360 x 50 | cut -c1-330
```

<details><summary>Result</summary>

```text
start 850 [3337, 87, 3, -3, 2, 9, 28, 0] wall 3360
852 6
855 12
858 18
861 24
864 30
867 36
870 42
873 48
77 {(0, -1): (-24,), (0, 0): (-23,), (64, -1): (-24,), (64, 0): (-23,)}
78 {(0, -1): (-24,), (0, 0): (-23,), (64, -1): (-24,), (64, 0): (-23,)}
79 {(0, -1): (-24,), (0, 0): (-23,), (64, -1): (-24,), (64, 0): (-23,)}
80 {}
81 {(0, -1): (-24,), (0, 0): (-23,), (64, -1): (-24,), (64, 0): (-23,)}
82 {}
83 {(0, -1): (-24,), (0, 0): (-23,), (64, -1): (-24,), (64, 0): (-23,)}
84 {}
96 {(0, -1): (-24,), (0, 0): (-23,), (64, -1): (-24,), (64, 0): (-23,)}
97 {}
98 {}
99 {(0, -1): (-24,), (0, 0): (-23,), (64, -1): (-24,), (64, 0): (-23,)}
Shell cwd was reset to /w/project
```

</details>

**09:05 Opus thinks**

> The character can't gain speed at the pillar, so he must brake and then accelerate again within the 41 px and about 20 frames available. I'm keeping every combination of position and speed for that search.

**09:05 Runs Bash**

```sh
cd /tmp/s; sed -e "s/bu.setdefault(([^)]*)[^)]*),\[\])/bu.setdefault((n[3]>>1,n[4],n[5],q_[6],n[2],q_[2]),[])/" slide1.py > slide1x.py; grep -c "n\[2\],q_\[2\]" slide1x.py; sed -n '/bu.setdefault/p' slide1x.py | cut -c1-200; python3 - <<'E'
s=open('/tmp/s/slide1.py').read(); import re
a=s.index("bu.setdefault("); b=s.index(",[]).append(q_)",a)
s=s[:a]+"bu.setdefault((n[3]>>1,n[4],n[5],q_[6],n[2],q_[2])"+s[b:]
s=s.replace("cp=max(4,W//max(1,len(bu)))","cp=1").replace("for q_ in v[:cp]}","for q_ in v[:cp]}; lay=lay if len(lay)<=W else dict(random.sample(list(lay.items()),W))")
open('/tmp/s/slide1x.py','w').write(s)
E
for i in 840 843 834; do (W=5000 N=34 NOASLR=1 timeout 100 setarch -R venv/bin/python slide1x.py d4 6 $i 3360 a0x_$i 85 > s1x_$i.log 2>&1) & done; wait; tail -qn 5 s1x_843.log s1x_840.log s1x_834.log | cut -c1-260
```

<details><summary>Result</summary>

```text
0
    for q_ in sorted(new,key=lambda e:-new[e][2]+random.random()*3): n=new[q_]; bu.setdefault((n[3]>>1,n[4],n[5],q_[6],min(3,max(0,n[2]-wx+28)),q_[2] in (1,2,3,4)),[]).append(q_)
start 843 [3316, 112, 3, 0, 1, 8, 27, 0] wall 3360
clip at frame 868 (3340, 141, 2, 0, 0, 4)
clip at frame 868 (3340, 141, 2, 64, 0, 4)
clip at frame 869 (3340, 145, 2, 0, 0, 4)
end 877 clips 4 best 1000000000.0 17
start 840 [3307, 108, 3, 2, 2, 246, 30, 0] wall 3360
clip at frame 855 (3340, 131, 2, 0, 2, 3)
clip at frame 855 (3340, 131, 2, 64, 2, 3)
clip at frame 857 (3340, 137, 2, 64, 1, 3)
end 874 clips 28 best 1000000000.0 34
start 834 [3285, 98, 4, 0, 2, 252, 35, 0] wall 3360
clip at frame 856 (3340, 131, 2, 64, 2, 3)
clip at frame 856 (3340, 131, 2, 0, 2, 3)
clip at frame 857 (3341, 134, 2, 0, 2, 3)
end 868 clips 15 best 1000000000.0 34
Shell cwd was reset to /w/project
```

</details>

**09:06 Runs Bash**

```sh
cd /tmp/s; cat > plc2.py <<'E'
import sys
s=open('/tmp/s/plc.py').read(); s=s[:s.index("for face in (64,0):")]; exec(s)
from collections import defaultdict
ok=defaultdict(set); no=defaultdict(set)
IDX={0:(0,253,255),1:(250,248),2:(246,244),3:(242,241)}
for vy in (0,1,2,3):
  for idx in IDX[vy]:
    for v in (1,2,3,4):
      for x0 in range(-36,-24):
        for y0 in range(66,86):
            place(wx+x0,y0,v,vy,64); fram[0x75]=idx; prev=None
            for t in range(12):
                a=g(); 
                if a[0]-wx>=-20: ok[(a_[1]&15 if 0 else a_[1],a_[3])].add((a_[0]-wx,a_[2])); break
                if a[0]-wx>=-24 and a[2]==0: no[(a_[1],a_[3])].add((a_[0]-wx,a_[2])); break
                a_=a; F.f_frame(0)
print('clips (y,vy before): (x,v)'); 
for k_ in sorted(ok): print('  ',k_,sorted(ok[k_]))
print('blocked at y 78-84:',{k_:sorted(no[k_]) for k_ in sorted(no) if 78<=k_[0]<=84})
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python plc2.py d4 6 843 3360 0 0 | cut -c1-900 | head -40
```

<details><summary>Result</summary>

```text
[3316, 112, 3, 0, 1, 8, 27, 0] cam 3196 0
clips (y,vy before): (x,v)
   (66, 0) [(-24, 3), (-23, 3)]
   (67, 0) [(-24, 3), (-23, 3)]
   (76, 4) [(-24, 3), (-23, 3)]
   (77, 2) [(-24, 3), (-23, 3)]
   (77, 3) [(-24, 3), (-23, 3)]
   (77, 4) [(-24, 3), (-23, 3)]
   (78, 2) [(-24, 3), (-23, 3)]
   (78, 3) [(-24, 3), (-23, 3)]
   (78, 4) [(-24, 3), (-23, 3)]
   (79, 0) [(-24, 3), (-23, 3)]
   (79, 1) [(-24, 3), (-23, 3)]
   (79, 2) [(-24, 3), (-23, 3)]
   (79, 3) [(-24, 3), (-23, 3)]
   (79, 4) [(-24, 3), (-23, 3)]
   (80, 0) [(-24, 3), (-23, 3)]
   (80, 1) [(-24, 3), (-23, 3)]
   (80, 2) [(-24, 3), (-23, 3)]
   (80, 3) [(-24, 3), (-23, 3)]
   (81, 0) [(-24, 3), (-23, 3)]
   (81, 1) [(-24, 3), (-23, 3)]
   (81, 2) [(-24, 3), (-23, 3)]
   (82, 0) [(-24, 3), (-23, 3)]
   (82, 1) [(-24, 3), (-23, 3)]
   (83, 0) [(-24, 3), (-23, 3)]
blocked at y 78-84: {(78, 0): [(-24, 2), (-24, 3), (-23, 3)], (78, 1): [(-24, 2), (-24, 3), (-23, 3)], (78, 2): [(-24, 2)], (78, 3): [(-24, 2)], (78, 4): [(-24, 2)], (79, 0): [(-24, 2), (-24, 3), (-23, 3)], (79, 1): [(-24, 2)], (79, 2): [(-24, 2)], (79, 3): [(-24, 2)], (79, 4): [(-24, 2)], (80, 0): [(-24, 2)], (80, 1): [(-24, 2)], (80, 2): [(-24, 2)], (80, 3): [(-24, 2)], (80, 4): [(-24, 2), (-24,…
Shell cwd was reset to /w/project
```

</details>

**09:06 Opus thinks**

> The contact condition is now exact at speed 3 looking left, with y between 77 and 83, but he's about 8 px too low coming off the ledge. Next I'll check how high he can reach from different starting points further back.

**09:06 Runs Bash**

```sh
cd /tmp/s; cat > reach.py <<'E'
import sys
s=open('/tmp/s/slide1.py').read(); s=s[:s.index("hits=[]; best=1e9")]; exec(s)
N=int(sys.argv[7]); W=int(sys.argv[8]); lay={key():(C,())}; got={}; A1=A1+[m_('L')|m_('R')]
for t in range(i0,i0+N):
    new={}
    for kk,(c_,p) in lay.items():
        for a in A1:
            cload(c_); F.f_frame(a)
            if fram[0x74]==15 or fram[0x84]<cap: continue
            q_=key()
            if q_ in new: continue
            f=feat(); x,y,v,vy,st=int(f[0]),int(f[1]),int(f[2]),int(f[3]),int(f[4])
            if x>=wx-24:
                if x<=wx-22 and st==2 and vy>=0: 
                    g=(v,q_[6]); r=got.setdefault(g,{}); 
                    if y not in r or t<r[y][0]: r[y]=(t,p+(a,))
                continue
            new[q_]=(csave(),p+(a,),x,y,vy,st)
    bu={}
    for q_,n in new.items(): bu.setdefault((n[3]>>2,n[4],n[5],n[2]>>1,q_[2]),q_)
    ks=list(bu.values()); ks=ks if len(ks)<=W else random.sample(ks,W); lay={q_:new[q_][:2] for q_ in ks}
    if time.time()-T0>SEC or not lay: break
print('from',i0,'to',t,len(lay),round(time.time()-T0))
for g in sorted(got): r=got[g]; print('  v',g[0],'face',g[1],'highest falling y at the pillar',[(y,r[y][0]) for y in sorted(r)[:5]])
b=[(r[y][0],y,g,r[y][1]) for g,r in got.items() for y in r if g[0]>=3 and y<=84]
if b: b.sort(key=lambda e:e[0]); print('best',b[0][:3],' '.join(nm(v) for v in b[0][3])); pickle.dump([(0,q[:i0]+list(e[3]),None) for e in b[:40]],open(f'out/reach_{tag}.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
(NOASLR=1 timeout 75 setarch -R venv/bin/python reach.py d4 6 818 3360 r818 55 48 2500 > r818.log 2>&1) & (NOASLR=1 timeout 75 setarch -R venv/bin/python reach.py d4 6 792 3360 r792 55 72 1200 > r792.log 2>&1) & (NOASLR=1 timeout 75 setarch -R venv/bin/python reach.py d4 6 756 3360 r756 55 105 700 > r756.log 2>&1) & wait; cat /tmp/s/r818.log /tmp/s/r792.log /tmp/s/r756.log | cut -c1-420
```

<details><summary>Result</summary>

```text
start 818 [3221, 97, 4, 2, 2, 249, 38, 0] wall 3360
from 818 to 865 2500 17
  v 1 face 0 highest falling y at the pillar [(126, 856), (128, 853), (129, 853), (130, 857), (131, 854)]
  v 1 face 64 highest falling y at the pillar [(128, 859), (129, 853), (131, 857), (133, 854), (134, 858)]
  v 2 face 0 highest falling y at the pillar [(70, 862), (91, 854), (98, 852), (104, 853), (110, 852)]
  v 2 face 64 highest falling y at the pillar [(70, 862), (91, 854), (98, 852), (104, 853), (110, 852)]
  v 3 face 0 highest falling y at the pillar [(97, 848), (104, 848), (110, 848), (114, 848), (116, 848)]
  v 3 face 64 highest falling y at the pillar [(94, 847), (97, 848), (104, 848), (107, 847), (110, 848)]
  v 4 face 0 highest falling y at the pillar [(91, 846), (94, 847), (97, 848), (104, 846), (107, 847)]
  v 4 face 64 highest falling y at the pillar [(91, 846), (94, 847), (104, 846), (107, 847), (112, 846)]
start 792 [3117, 131, 4, 4, 2, 236, 38, 0] wall 3360
from 792 to 863 1200 20
  v 2 face 0 highest falling y at the pillar [(91, 860)]
  v 2 face 64 highest falling y at the pillar [(128, 849)]
  v 3 face 0 highest falling y at the pillar [(128, 849)]
start 756 [2973, 75, 4, -3, 2, 10, 38, 0] wall 3360
from 756 to 860 700 17
Shell cwd was reset to /w/project
```

</details>

**09:07 Opus**

Height 70 is reachable after all (frame 862, speed 2), so there's a jump that comes from high enough. More breadth, from three starting points around the bounce:

**09:07 Runs Bash**

```sh
cd /tmp/s; for i in 818 823 828; do (NOASLR=1 timeout 110 setarch -R venv/bin/python reach.py d4 6 $i 3360 r$i 85 60 9000 > r$i.log 2>&1) & done; wait; cat r818.log r823.log r828.log | cut -c1-500
```

<details><summary>Result</summary>

```text
start 818 [3221, 97, 4, 2, 2, 249, 38, 0] wall 3360
from 818 to 877 2591 29
  v 0 face 0 highest falling y at the pillar [(126, 872), (129, 872), (131, 872), (133, 872), (134, 873)]
  v 0 face 64 highest falling y at the pillar [(133, 872), (137, 873)]
  v 1 face 0 highest falling y at the pillar [(126, 856), (128, 853), (129, 853), (130, 857), (131, 854)]
  v 1 face 64 highest falling y at the pillar [(128, 859), (129, 853), (130, 857), (131, 857), (133, 854)]
  v 2 face 0 highest falling y at the pillar [(91, 854), (98, 852), (104, 853), (105, 867), (109, 866)]
  v 2 face 64 highest falling y at the pillar [(91, 854), (98, 852), (104, 853), (105, 867), (109, 866)]
  v 3 face 0 highest falling y at the pillar [(97, 848), (104, 848), (110, 848), (114, 848), (116, 848)]
  v 3 face 64 highest falling y at the pillar [(94, 847), (97, 848), (104, 848), (107, 847), (110, 848)]
  v 4 face 0 highest falling y at the pillar [(91, 846), (94, 847), (97, 848), (104, 846), (107, 847)]
  v 4 face 64 highest falling y at the pillar [(91, 846), (94, 847), (104, 846), (107, 847), (112, 846)]
start 823 [3241, 104, 4, -2, 2, 7, 38, 0] wall 3360
from 823 to 882 1765 16
  v 0 face 0 highest falling y at the pillar [(145, 872), (149, 873), (153, 872), (157, 873), (165, 872)]
  v 0 face 64 highest falling y at the pillar [(153, 872), (157, 873), (165, 872)]
  v 1 face 0 highest falling y at the pillar [(126, 867), (128, 854), (129, 868), (131, 855), (133, 869)]
  v 1 face 64 highest falling y at the pillar [(128, 859), (131, 863), (134, 858), (137, 859), (141, 860)]
  v 2 face 0 highest falling y at the pillar [(84, 859), (91, 854), (104, 852), (118, 852), (120, 859)]
  v 2 face 64 highest falling y at the pillar [(91, 855), (104, 852), (118, 852), (120, 859), (122, 858)]
  v 3 face 0 highest falling y at the pillar [(104, 848), (113, 847), (114, 848), (116, 850)]
  v 3 face 64 highest falling y at the pillar [(104, 848), (114, 848), (116, 850)]
  v 4 face 0 highest falling y at the pillar [(113, 846)]
  v 4 face 64 highest falling y at the pillar [(113, 846)]
start 828 [3261, 98, 4, 0, 2, 2, 37, 0] wall 3360
from 828 to 887 1177 11
  v 0 face 0 highest falling y at the pillar [(129, 872), (133, 873), (145, 872), (149, 873)]
  v 1 face 0 highest falling y at the pillar [(126, 864), (128, 854), (129, 865), (131, 855), (133, 866)]
  v 1 face 64 highest falling y at the pillar [(126, 864), (128, 854), (131, 861), (133, 866), (137, 867)]
  v 2 face 0 highest falling y at the pillar [(91, 852), (104, 850), (118, 850), (120, 857), (122, 852)]
  v 2 face 64 highest falling y at the pillar [(91, 852), (104, 850), (118, 850), (120, 852), (122, 852)]
  v 3 face 0 highest falling y at the pillar [(104, 849), (113, 847), (116, 849)]
  v 3 face 64 highest falling y at the pillar [(104, 849), (113, 847), (116, 849)]
  v 4 face 0 highest falling y at the pillar [(113, 846)]
  v 4 face 64 highest falling y at the pillar [(113, 846)]
Shell cwd was reset to /w/project
```

</details>

**09:07 Opus thinks**

> Columns 203–206 have a hanging block down to y 80, so the jump arc has to pass underneath it; my grid was too coarse in height, so I'm rerunning with exact height.

**09:07 Runs Bash**

```sh
cd /tmp/s; sed -i 's/bu.setdefault((n\[3\]>>2,n\[4\],n\[5\],n\[2\]>>1,q_\[2\]),q_)/bu.setdefault((n[3],n[4],n[5],n[2]>>1,q_[2],q_[6]),q_)/; s/if y not in r or/if y<100 and y not in r or y<100 and/' reach.py; for a in "800 48" "810 42" "820 40"; do set -- $a; (NOASLR=1 timeout 112 setarch -R venv/bin/python reach.py d4 6 $1 3360 rr$1 95 $2 7000 > rr$1.log 2>&1) & done; wait; cat rr800.log rr810.log…
```

<details><summary>Result</summary>

```text
start 800 [3149, 109, 4, -3, 2, 11, 38, 0] wall 3360
from 800 to 847 7000 51
  v 3 face 0 highest falling y at the pillar [(94, 847)]
  v 3 face 64 highest falling y at the pillar [(94, 847)]
  v 4 face 0 highest falling y at the pillar [(91, 846)]
  v 4 face 64 highest falling y at the pillar [(91, 846)]
start 810 [3189, 93, 4, 0, 2, 1, 38, 0] wall 3360
from 810 to 851 7000 54
  v 2 face 0 highest falling y at the pillar []
  v 2 face 64 highest falling y at the pillar []
  v 3 face 0 highest falling y at the pillar [(97, 848)]
  v 3 face 64 highest falling y at the pillar [(97, 848)]
  v 4 face 0 highest falling y at the pillar [(97, 848)]
  v 4 face 64 highest falling y at the pillar [(97, 848)]
start 820 [3229, 101, 4, 2, 2, 247, 38, 0] wall 3360
from 820 to 859 7000 41
  v 1 face 0 highest falling y at the pillar []
  v 1 face 64 highest falling y at the pillar []
  v 2 face 0 highest falling y at the pillar [(70, 858), (77, 856), (84, 856), (91, 853), (98, 850)]
  v 2 face 64 highest falling y at the pillar [(70, 858), (77, 856), (84, 856), (91, 854), (98, 850)]
  v 3 face 0 highest falling y at the pillar [(91, 855), (98, 850)]
  v 3 face 64 highest falling y at the pillar [(91, 855)]
  v 4 face 0 highest falling y at the pillar []
  v 4 face 64 highest falling y at the pillar []
Shell cwd was reset to /w/project
```

</details>

**09:08 Opus thinks**

> I now see the timing: he arrives too early at speed 4, so he must drop to speed 3 near frame 815, jump around 837, and touch the pillar near 857 at y 80. Instead of guessing the grid, I'm running a targeted random search scored on that contact.

**09:09 Runs Bash**

```sh
cd /tmp/s; cat > pilmut.py <<'E'
"""pilmut.py <run> <row> <i0> <wx> <ylo> <yhi> <tag> <sec> <seed> [N]: random changes, score = how close to the exact contact (speed 3, looking left, falling, ylo..yhi before contact); then stage 2 to the slide"""
import sys
a=sys.argv; YL,YH,TAG,SECS,SEED,NN=int(a[5]),int(a[6]),a[7],float(a[8]),int(a[9]),int(a[10]) if len(a)>10 else 60
s=open('/tmp/s/slide1.py').read(); s=s[:s.index("W=int(os.environ.get('W'")]; sys.argv=['x',a[1],a[2],a[3],a[4],TAG,a[8]]; exec(s)
RR=random.Random(SEED); base=[int(x) for x in q[i0:i0+NN]]; B_=m_('B'); L_=m_('L'); R_=m_('R'); T0=time.time()
def ev(p):
    cload(C); o=1e9
    for t,x in enumerate(p):
        b=(int(fram[0x6e])|int(fram[0x6f])<<8); F.f_frame(x)
        if fram[0x74]==15 or fram[0x84]<cap: return 900-t*4,None
        f=feat(); X=int(f[0])-wx; y=int(f[1])
        if X>=-20 and f[4]==2 and y<112: return -100+t*0.5,t
        if X>=-24 and t>5:
            v,vy=int(f[2]),int(f[3]); vv=LV[0]; return 3+abs(vv-3)*9+max(0,LY[0]-YH)+max(0,YL-LY[0])+(8 if LVY[0]<0 else 0)+(3 if LF[0]==0 else 0)+(4 if f[4]!=2 else 0)+t*0.05,None
        LV[0]=int(f[2]); LY[0]=y; LVY[0]=vy_=int(f[3]); LF[0]=int(f[7])
    return 300-X*-1*0+(-X)*1.0,None
LV,LY,LVY,LF=[0],[0],[0],[0]
cur=list(base); cs,_=ev(cur); bs=cs; n=0; print('base score',cs,flush=True); goals=set(); last=time.time(); bp=list(cur)
while time.time()-T0<SECS:
    p=list(cur)
    for _ in range(RR.choice((1,1,2,3))):
        j=RR.randrange(len(p)); w=RR.choice((1,1,2,3,4,6,9,14)); u=RR.random()
        if u<0.25: v=RR.choice((0,L_,R_)); p[j:j+w]=[(x&~(L_|R_))|v for x in p[j:j+w]]
        elif u<0.5: 
            on=RR.random()<0.5; p[j:j+w]=[(x|B_) if on else x&~B_ for x in p[j:j+w]]
        elif u<0.6: p[j:j]=[p[j]]*w; p=p[:NN]
        elif u<0.7: del p[j:j+w]; p+=[0]*(NN-len(p))
        else: v=RR.choice((0,0,L_,R_,B_,L_|B_,R_|B_)); p[j:j+w]=[v]*len(p[j:j+w])
    x,g=ev(p); n+=1
    if x<=cs or RR.random()<0.02*(0.3 if x>cs+12 else 1): cur=p; cs=x
    if x<bs: bs=x; bp=list(p); last=time.time(); print(round(time.time()-T0),n,'score',round(x,2),'last',LV,LY,LVY,LF,'contact' if g is not None else '',g,flush=True)
    if g is not None and tuple(p[:g+1]) not in goals and len(goals)<400:
        goals.add(tuple(p[:g+1]))
        if i0+g+3<best: ev(p[:g+1]); stage2(csave(),tuple(p[:g+1]),i0+g)
    if time.time()-last>8: cur=list(bp) if RR.random()<0.5 else list(base); cs,_=ev(cur); last=time.time()
print('tries',n,'contacts',len(goals),'best slide start',best); sys.stdout.flush(); os._exit(0)
E
for z in "812 1" "818 2" "806 3"; do set -- $z; (NOASLR=1 timeout 75 setarch -R venv/bin/python pilmut.py d4 6 $1 3360 78 82 pm$2 58 $2 64 > pm$2.log 2>&1) & done; wait; tail -qn 4 pm1.log pm2.log pm3.log | cut -c1-240
```

<details><summary>Result</summary>

```text
0 56 score 8.65 last [3] [79] [1] [0]  None
0 117 score 5.65 last [3] [78] [1] [64]  None
2 512 score 5.6 last [3] [78] [1] [64]  None
tries 24161 contacts 0 best slide start 1000000000.0
8 2812 score 5.5 last [3] [78] [1] [64]  None
19 7995 score 5.4 last [3] [78] [1] [64]  None
44 17803 score 5.35 last [3] [79] [1] [64]  None
tries 22976 contacts 0 best slide start 1000000000.0
1 274 score 6.8 last [3] [77] [0] [64]  None
10 3434 score 6.7 last [3] [77] [0] [64]  None
21 7232 score 6.05 last [3] [81] [2] [64]  None
tries 21419 contacts 0 best slide start 1000000000.0
Shell cwd was reset to /w/project
```

</details>

**09:10 Opus**

The exact contact is there after a few seconds: speed 3, looking left, y 78 falling. My scoring just stopped one frame **too early**, before the actual touch. Fixed:

**09:10 Runs Bash**

```sh
cd /tmp/s; sed -i 's/        if X>=-24 and t>5:/        if X>=-24 and t>5 and int(f[2])<=0:/' pilmut.py; for z in "812 1" "818 2" "806 3"; do set -- $z; (NOASLR=1 timeout 75 setarch -R venv/bin/python pilmut.py d4 6 $1 3360 78 82 pm$2 56 $2 66 > pm$2.log 2>&1) & done; wait; tail -qn 4 pm1.log pm2.log pm3.log | cut -c1-240; grep -h SLIDE pm?.log | sort -t' ' -k4n | head -3 | cut -c1-250
```

<details><summary>Result</summary>

```text
15 5885 score -73.0 last [3] [81] [2] [64] contact 54
SLIDE from frame 880 x 3345 y 0 clip at 874 RB L . B . . . . R D 18
SLIDE from frame 878 x 3344 y 0 clip at 872 RB RB LB LB . . . . R D 51
tries 21726 contacts 79 best slide start 878
36 15024 score -76.0 last [3] [81] [2] [64] contact 48
36 15035 score -76.5 last [3] [79] [1] [64] contact 47
SLIDE from frame 871 x 3344 y 0 clip at 865 RB RB L . . . . . R D 36
tries 20174 contacts 162 best slide start 871
1 505 score 5.9 last [3] [78] [1] [64]  None
25 9264 score -68.5 last [3] [79] [1] [64] contact 63
SLIDE from frame 875 x 3344 y 0 clip at 869 LB LB . L . . . . R D 25
tries 19836 contacts 17 best slide start 875
SLIDE from frame 871 x 3344 y 0 clip at 865 RB RB L . . . . . R D 36
SLIDE from frame 874 x 3344 y 0 clip at 868 B LB LB . . . . . R D 8
SLIDE from frame 875 x 3344 y 0 clip at 869 LB LB . L . . . . R D 25
Shell cwd was reset to /w/project
```

</details>

**09:11 Opus thinks**

> The a.0 run now slides from frame 871 instead of 925, 54 frames sooner with real button presses. I'm letting the search keep improving in the background while I join the rest of the room to the new slide.

**09:11 Runs Bash**

```sh
cd /tmp/s; cp out/sl1_pm2.pkl out/a0s_871.pkl; python3 - <<'E'
s=open('/tmp/s/refit2.py').read()
s=s.replace("for z in ZL:\n","PF=None\nif os.environ.get('PFX'): p_,i_=os.environ['PFX'].split(':'); PF=[int(x) for x in pickle.load(open(p_,'rb'))[int(i_)][1]]; t0=len(PF); t1=t0+t1\nfor z in ZL:\n",1)
s=s.replace("for x in q[:t0]: F.f_frame(x)","for x in (PF or q[:t0]): F.f_frame(x)").replace("s_=q[:t0]+list(p)","s_=(PF or q[:t0])+list(p)")
open('/tmp/s/refit2.py','w').write(s)
s=open('/tmp/s/pilmut.py').read()
s=s.replace("cur=list(base); cs,_=ev(cur)","\nif os.environ.get('SEED'): p_,i_=os.environ['SEED'].split(':'); base=[int(x) for x in pickle.load(open(p_,'rb'))[int(i_)][1]][i0:][:NN]; base+=[0]*(NN-len(base))\ncur=list(base); cs,_=ev(cur)")
open('/tmp/s/pilmut.py','w').write(s)
E
(SEED=out/a0s_871.pkl:0 NOASLR=1 timeout 200 setarch -R venv/bin/python pilmut.py d4 6 818 3360 78 82 pm4 180 4 66 > pm4.log 2>&1 &) ; (SEED=out/a0s_871.pkl:0 NOASLR=1 timeout 200 setarch -R venv/bin/python pilmut.py d4 6 800 3360 78 82 pm5 180 5 80 > pm5.log 2>&1 &)
PFX=out/a0s_871.pkl:0 MXG=70 NOASLR=1 timeout 75 setarch -R venv/bin/python refit2.py d4 6 - - 0123 0 60 120 60 s | cut -c1-140 | tail
```

**09:11 Runs Bash**

```sh
timeout 60 /w/project/shared/bin/team say - <<'E'
a.0: the air clip at the pillar c210 works from real buttons (engine): he slides at y = 0 from frame 871 instead of 925 in your 1138 path, 54 frames. The exact contact I needed, it should hold for every hanging wall: in the frame before the touch he must be at x = wall-24 or -23, speed EXACTLY 3, looking left, falling (vy >= 0), and the y after that frame must be 0..3 mod 16 with rock at his feet …
How I found it: random button changes scored by the distance to exactly that contact (/tmp/s/pilmut.py). If you are stuck at one of your walls, tell me room, wall column and your input so far, and I run it there.
E
```

<details><summary>Result</summary>

```text
z 0 to frame 931 meets 85 tails 85 best lag 99 2
z 1 to frame 931 meets 119 tails 119 best lag 99 5
z 2 to frame 931 meets 103 tails 103 best lag 99 7
z 3 to frame 931 meets 127 tails 127 best lag 99 9
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
sent as 111
```

</details>

**09:11 Opus**

The tail doesn't fit yet: he meets the known path 434 times, but it never makes it to the door. Where does it break off?

**09:11 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/refit2.py').read()
s=s.replace("        if fram[0x84]<cap or fram[0x74]==15: return None\n","        if fram[0x84]<cap or fram[0x74]==15:\n            if os.environ.get('DBG'): f=feat(); DD[(i,int(f[0])//8*8,int(f[1])//8*8,'dead' if fram[0x74]==15 else 'hit')]=DD.get((i,int(f[0])//8*8,int(f[1])//8*8,'dead' if fram[0x74]==15 else 'hit'),0)+1\n            return None\n    if os.environ.get('DBG'): f=feat(); DD[('end',…
s=s.replace("def tail(j):","DD={}\ndef tail(j):",1).replace("pickle.dump(sorted(out","if os.environ.get('DBG'): print(sorted(DD.items(),key=lambda e:-e[1])[:12])\npickle.dump(sorted(out",1)
open('/tmp/s/refit2.py','w').write(s)
E
DBG=1 PFX=out/a0s_871.pkl:0 MXG=70 NOASLR=1 timeout 75 setarch -R venv/bin/python refit2.py d4 6 - - 02 0 60 120 60 s | cut -c1-900 | tail -4; NOASLR=1 timeout 60 setarch -R venv/bin/python pa0.py d4 6 944 1137 | tr '|' '\n' | awk 'NR%7==1' | paste -sd'|' | cut -c1-1700; tail -n 2 pm4.log pm5.log | cut -c1-200
```

<details><summary>Result</summary>

```text
z 0 to frame 931 meets 111 tails 111 best lag 99 3
z 2 to frame 931 meets 25 tails 25 best lag 99 5
[(('end', 3968, 176), 77), (('end', 3960, 176), 33), (('end', 3920, 176), 19), (('end', 3784, 160), 6), (('end', 3976, 176), 1)]
944:. 3575,0 s3 f0 v0,0 | 951:D 3626,0 s2 f64 v1,0 | 958:RB 3633,10 s2 f0 v1,2 | 965:R 3639,33 s2 f0 v1,4 | 972:DR 3651,61 s2 f0 v2,4 | 979:RB 3665,89 s2 f0 v2,4 | 986:L 3679,117 s2 f64 v2,4 | 993:DR 3693,145 s2 f0 v2,4 | 1000:R 3713,160 s0 f0 v3,0 | 1007:DR 3734,160 s3 f0 v3,0 | 1014:DR 3755,160 s3 f64 v3,0 | 1021:DR 3776,149 s2 f0 v3,-3 | 1028:DR 3797,139 s2 f0 v3,0 | 1035:D 3818,140 s2 f0 v3,1 …
==> pm4.log <==
base score -76.5
SLIDE from frame 871 x 3344 y 0 clip at 865 RB RB L . . . . . R D 0

==> pm5.log <==
base score -67.5
SLIDE from frame 871 x 3344 y 0 clip at 865 RB RB L . . . . . R D 0
Shell cwd was reset to /w/project
```

</details>

**09:12 Opus thinks**

> The known tail has a second tight climb at frames 1070–1084, and he arrives there with different speed counters, so the last 190 frames need refitting too. I'm letting the beam follow the known path to the door.

**09:12 Runs Bash**

```sh
cd /tmp/s; pkill -f pilmut.py; python3 - <<'E'
s=open('/tmp/s/refit2.py').read()
s=s.replace("                if fram[0x84]<cap or fram[0x74]==15 or fram[0x89]: continue\n                kk=key()+ctr()","                if fram[0x89] and (int(fram[0x8a])<<4|int(fram[0x8b]))==nx and int(fram[0xc3])>=hp1:\n                    s_=(PF or q[:t0])+list(p)+[a]; out.append((len(s_),z,s_)); print('z',z,'DOOR in',len(s_),'known',n0,round(time.time()-T0),flush=True); pickle.dump(sorted(o…
s=s.replace("        if not new: break\n","        if not new or DONE: break\n",1).replace("lay={key()+ctr():(csave(),())}; zb=99","lay={key()+ctr():(csave(),())}; DONE=False; zb=99")
open('/tmp/s/refit2.py','w').write(s)
E
for z in 0 1 3; do (PFX=out/a0s_871.pkl:0 MXG=70 NOASLR=1 timeout 110 setarch -R venv/bin/python refit2.py d4 6 - - $z 0 215 420 95 t$z > rt$z.log 2>&1) & done; wait; tail -qn 3 rt0.log rt1.log rt3.log | cut -c1-200
```

<details><summary>Result</summary>

```text
z 0 DOOR in 1053 known 1138 33
z 0 DOOR in 1053 known 1138 33
z 0 to frame 1052 meets 703 tails 703 best lag -70 33
z 1 DOOR in 1049 known 1138 37
z 1 DOOR in 1049 known 1138 37
z 1 to frame 1048 meets 630 tails 630 best lag -70 37
z 3 DOOR in 1061 known 1138 38
z 3 DOOR in 1061 known 1138 38
z 3 to frame 1060 meets 757 tails 757 best lag -70 38
Shell cwd was reset to /w/project
```

</details>

**09:12 Opus**

**The door after 1049 frames instead of 1138, so 89 frames fewer.** That's more than the 54 from the slide, so I'm checking that it's really the same door and the same arrival in 6.2:

**09:12 Runs Bash**

```sh
cd /tmp/s; cat > chkdoor.py <<'E'
"""chkdoor.py <run> <row> <pkl> [n]: does each path arrive in the next room exactly like the known one (door, place, hearts, shoes, flags)?"""
import sys,os; from phz import *
rn,k,pk=sys.argv[1],int(sys.argv[2]),sys.argv[3]; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; R=Bd.read(f'ab/{rn}.run'); c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in R[k]['play']]; ld=[int(x) for x in R[k+1]['load']]
def go(p,z=None):
    F.f_load(s); 
    if z is not None: fram[0x79]=z
    F.f_dead(); r0=int(fram[0x8a])<<4|int(fram[0x8b]); m=9
    for i,x in enumerate(list(p)+[p[-1]]*3):
        F.f_frame(int(x)); m=min(m,int(fram[0x84]))
        if fram[0x89] or (int(fram[0x8a])<<4|int(fram[0x8b]))!=r0: break
    f=feat(); a=(int(fram[0x89]),int(fram[0x8d]),f[:4].tolist(),(int(fram[4]),int(fram[6]),int(fram[8])))
    for j in range(400):
        if j>3 and not fram[0x89]: break
        F.f_frame(ld[j] if j<len(ld) else 0)
    f=feat(); return i+1,a,'load',j,hex(int(fram[0x8a])<<4|int(fram[0x8b])),f[:5].tolist(),'min shoes',m,'hearts',int(fram[0xc3]),'flags',sum(1<<(a_-0x100) for a_ in range(0x100,0x130) if fram[a_])
print('known',go(q)); 
for t in pickle.load(open(pk,'rb'))[:int(sys.argv[4]) if len(sys.argv)>4 else 2]:
    for z in range(4): print('new z',z,go(t[2],z))
sys.stdout.flush(); os._exit(0)
E
for z in 1 0; do NOASLR=1 timeout 60 setarch -R venv/bin/python chkdoor.py d4 6 out/rf2_6_t$z.pkl 1 & done; wait; timeout 20 /w/project/shared/bin/team read | tail -5 | cut -c1-1300; date
```

<details><summary>Result</summary>

```text
known (1138, (2, 5, [4052, 48, 3, 0], (8, 16, 17)), 'load', 126, '0x62', [8, 48, 3, 0, 0], 'min shoes', 4, 'hearts', 2, 'flags', 230622903975936)
new z 0 (1049, (2, 5, [4051, 42, 2, -2], (8, 16, 20)), 'load', 126, '0x62', [8, 48, 2, -2, 0], 'min shoes', 4, 'hearts', 2, 'flags', 89885415620608)
new z 1 (1049, (2, 5, [4051, 42, 2, -2], (8, 16, 20)), 'load', 126, '0x62', [8, 48, 2, -2, 0], 'min shoes', 4, 'hearts', 2, 'flags', 89885415620608)
new z 2 (1049, (2, 5, [4051, 42, 2, -2], (8, 16, 20)), 'load', 126, '0x62', [8, 48, 2, -2, 0], 'min shoes', 4, 'hearts', 2, 'flags', 89885415620608)
new z 3 (1049, (2, 5, [4051, 42, 2, -2], (8, 16, 20)), 'load', 126, '0x62', [8, 48, 2, -2, 0], 'min shoes', 4, 'hearts', 2, 'flags', 89885415620608)
known (1138, (2, 5, [4052, 48, 3, 0], (8, 16, 17)), 'load', 126, '0x62', [8, 48, 3, 0, 0], 'min shoes', 4, 'hearts', 2, 'flags', 230622903975936)
new z 0 (1053, (2, 5, [4054, 41, 4, -1], (8, 16, 24)), 'load', 126, '0x62', [8, 48, 4, -1, 0], 'min shoes', 4, 'hearts', 2, 'flags', 89885415620608)
new z 1 (1053, (2, 5, [4054, 41, 4, -1], (8, 16, 24)), 'load', 126, '0x62', [8, 48, 4, -1, 0], 'min shoes', 4, 'hearts', 2, 'flags', 89885415620608)
new z 2 (1053, (2, 5, [4054, 41, 4, -1], (8, 16, 24)), 'load', 126, '0x62', [8, 48, 4, -1, 0], 'min shoes', 4, 'hearts', 2, 'flags', 89885415620608)
new z 3 (1053, (2, 5, [4054, 41, 4, -1], (8, 16, 24)), 'load', 126, '0x62', [8, 48, 4, -1, 0], 'min shoes', 4, 'hearts', 2, 'flags', 89885415620608)
nothing new
Sun Dec 27 02:12:55 MST 2026
Shell cwd was reset to /w/project
```

</details>

**09:12 Opus**

The same door, arriving at the same place, at all four timings. The flag field differs in some bits though, so I'm checking which ones before I trust it:

**09:13 Runs Bash**

```sh
cd /tmp/s; python3 -c "
a,b=230622903975936,89885415620608
f=lambda v:[hex(0x100+i) for i in range(48) if v>>i&1]
print('known',f(a));print('new',f(b))"; cat > fldiff.py <<'E'
import sys,os; from phz import *
rows=pickle.load(open('ab/d4.res','rb'))['rows']; R=Bd.read('ab/d4.run'); c=rows[6][2]; s=snap('mv/d4.txt',[c])[c]; q=[int(x) for x in R[6]['play']]; ld=[int(x) for x in R[7]['load']]
M=[]; 
for p in (q,pickle.load(open('out/rf2_6_t1.pkl','rb'))[0][2]):
    F.f_load(s); F.f_dead(); r0=int(fram[0x8b])
    M.append([]); 
    for i,x in enumerate(list(p)+[p[-1]]*3):
        F.f_frame(int(x))
        for a in (0x12c,0x12d,0x12e,0x12f):
            if len(M[-1])<14 and (not M[-1] or i>860) and (a,int(fram[a])) not in [m[1:] for m in M[-1][-4:]]: M[-1].append((i,a,int(fram[a])))
        if fram[0x89]: break
    print({hex(a):int(fram[a]) for a in range(0x100,0x134) if fram[a]},'0110..',[int(fram[a]) for a in range(0x110,0x120)])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python fldiff.py
```

<details><summary>Result</summary>

```text
known ['0x10e', '0x10f', '0x112', '0x116', '0x11a', '0x11c', '0x126', '0x127', '0x128', '0x12c', '0x12e', '0x12f']
new ['0x10e', '0x10f', '0x112', '0x116', '0x11a', '0x11c', '0x126', '0x127', '0x128', '0x12c', '0x12e']
{'0x10e': 191, '0x10f': 7, '0x110': 1, '0x112': 32, '0x116': 192, '0x11a': 2, '0x11c': 28, '0x126': 18, '0x127': 80, '0x128': 156, '0x12c': 1, '0x12e': 2, '0x12f': 1} 0110.. [1, 0, 32, 0, 0, 0, 192, 0, 0, 0, 2, 0, 28, 0, 0, 0]
{'0x10e': 191, '0x10f': 7, '0x110': 1, '0x112': 32, '0x116': 192, '0x11a': 2, '0x11c': 28, '0x126': 18, '0x127': 80, '0x128': 156, '0x12c': 1, '0x12e': 2} 0110.. [1, 0, 32, 0, 0, 0, 192, 0, 0, 0, 2, 0, 28, 0, 0, 0]
Shell cwd was reset to /w/project
```

</details>

**09:13 Opus thinks**

> It's only `$012f`, the "standing on the ground" marker, so it doesn't count. a.0 is now 1049 (down 89), and I'm fitting 6.2 to the new arrival while I keep polishing the end of a.0.

**09:13 Runs Bash**

```sh
cd /tmp/s; cp out/rf2_6_t1.pkl out/a0_1049.pkl; python3 - <<'E'
s=open('/tmp/s/chg.py').read()
s=s.replace("s=snap(f'mv/{rn}.txt',[c])[c]; nx=","\nif os.environ.get('BASEQ'): p_,i_=os.environ['BASEQ'].split(':'); q=[int(x) for x in pickle.load(open(p_,'rb'))[int(i_)][2]]\ns=snap(f'mv/{rn}.txt',[c])[c]; nx=",1)
open('/tmp/s/chg.py','w').write(s)
E
(BASEQ=out/a0_1049.pkl:0 MAXN=3 NOASLR=1 timeout 110 setarch -R venv/bin/python chg.py d4 6 80 p1 1 872 > chg6p1.log 2>&1 &)
(for z in 12 30; do MXG=30 NOASLR=1 timeout 100 setarch -R venv/bin/python refit2.py d4 7 out/a0_1049.pkl 0 $z 0 70 250 80 n$z > rf7_$z.log 2>&1 & done; wait); tail -qn 5 rf7_12.log rf7_30.log | cut -c1-170; tail -n 3 chg6p1.log
timeout 20 /w/project/shared/bin/team now "a.0: a much earlier slide through the pillar, 89 frames faster; now fitting 6.2 behind it"
```

<details><summary>Result</summary>

```text
z_old 1 new entry: load 126 of 126 counters (8, 16, 20) was (8, 16, 17) v [8, 48, 2, -2, 0]
z 1 done in 994 known 987 meets at 43 known frame 36 4
z 1 to frame 69 meets 9 tails 9 best lag 7 6
z 2 to frame 69 meets 46 tails 46 best lag 99 13
z_old 1 new entry: load 126 of 126 counters (8, 16, 20) was (8, 16, 17) v [8, 48, 2, -2, 0]
z 3 done in 994 known 987 meets at 35 known frame 28 3
z 3 to frame 69 meets 15 tails 15 best lag 7 7
z 0 done in 994 known 987 meets at 43 known frame 36 10
z 0 to frame 69 meets 35 tails 35 best lag 7 13
7 114 better (1046, 0, 8, 16, 4) 1059.5
8 131 better (1046, 0, 8, 16, 2) 1059.0
8 133 better (1046, 0, 8, 16, 1) 1058.75
ok
Shell cwd was reset to /w/project
```

</details>

**09:13 Opus thinks**

> a.0 is down to 1046 with nearly full counters, so I'm going back to my earlier slide bands, since the exact contact condition may make some of them work now.

**09:13 Runs Bash**

```sh
cut -c1-900 /w/project/shared/notes/opus-slide-bands.md; tail -n 2 /tmp/s/chg6p1.log
```

<details><summary>Result</summary>

```text
Opus. Where the 12 px slide could win: two-row bands joined to a wall that can be clipped from the left (rows b,b+1; entry column,row; first number = frames won at best).
cam = camera y when he gets control. Ceiling (rows 0-1) only works with camera y 0. Real gain is smaller: he has to get in, up, and gather speed again.

9.2 cam 16 theirs 1091 [(453, 'r0-1 c85-254 in [(85, 0), (130, 6)]'), (101, 'r0-1 c0-81 in [(44, 2)]'), (72, 'r1-2 c44-70 in [(44, 2)]')]
6.4 cam 0 theirs 1049 [(219, 'r0-1 c14-95 in [(14, 1), (40, 2)]'), (168, 'r0-1 c148-254 in [(192, 2), (230, 2)]'), (117, 'r11-12 c52-95 in [(52, 11)]')]
6.2 cam 0 theirs 1072 [(147, 'r0-1 c0-96 in [(42, 2), (58, 2)]'), (107, 'r0-1 c179-226 in [(187, 2), (223, 2)]'), (80, 'r11-12 c67-96 in [(67, 11)]')]
8.3 cam 0 theirs 96 [(83, 'r32-33 c8-38 in [(8, 32), (23, 38)]'), (83, 'r33-34 c8-38 in [(8, 33), (23, 38)]'), (72, 'r29-30 c14-40 in [(14, 29)]')]
3.6 cam 0 theirs 1061 [(77, 'r11-12 c164-192 in [(164, 11)]'), (32, 'r9-10 c164-175 in [(164, 9)]'), (32, 'r10-11 c164-175 in [(164, 10)]')]
c.6 cam 0 theirs 786 [(77, 'r11-12 c100-128 in [(100, 11)]'), (75, 'r10-11 c100-127 in [(100, 10)]'), (69, 'r9-10 c100-125 in [(100, 9)]')]
9.a cam 0 theirs 1546 [(72, 'r10-11 c55-81 in [(55, 10)]'), (72, 'r11-12 c55-81 in [(55, 11)]'), (64, 'r9-10 c191-214 in [(191, 9)]')]
a.2 cam 0 theirs 1023 [(67, 'r10-11 c184-208 in [(184, 10)]'), (56, 'r0-1 c227-247 in [(227, 1)]'), (56, 'r1-2 c227-247 in [(227, 1)]')]
a.0 cam 0 theirs 1207 [(64, 'r0-1 c203-226 in [(203, 1), (210, 3)]'), (64, 'r1-2 c203-226 in [(203, 1), (210, 3)]'), (43, 'r9-10 c64-79 in [(64, 9)]')]
a.4 cam 0 theirs 994 [(64, 'r11-12 c215-238 in [(215, 11)]'), (56, 'r11-12 c187-207 in [(187, 11)]'), (53, 'r11-12 c161-180 in [(161, 11)]')]
8.4 cam 16 theirs 451 [(64, 'r14-15 c13-36 in [(13, 15), (14, 20)]'), (61, 'r13-14 c0-35 in [(13, 15), (14, 20)]'), (53, 'r11-12 c0-32 in [(13, 15), (29, 16)]')]
c.8 cam 0 theirs 783 [(64, 'r11-12 c17-40 in [(17, 11)]'), (43, 'r11-12 c124-139 in [(124, 11)]'), (35, 'r11-12 c170-182 in [(170, 11)]')]
5.6 cam 0 theirs 1100 [(61, 'r10-11 c201-223 in [(201, 10)]'), (35, 'r8-9 c207-219 in [(207, 8)]'), (29, 'r10-11 c89-99 in [(89, 10)]')]
7.0 cam 0 theirs 823 [(53, 'r9-10 c180-199 in [(180, 9)]'), (43, 'r9-10 c108-123 in [(108, 9)]'), (40, 'r9-10 c154-168 in [(154, 9)]')]
6.0 cam 0 theirs 1025 [(51, 'r8-9 c236-254 in [(236, 8)]'), (51, 'r9-10 c236-254 in [(236, 9)]'), (51, 'r10-11 c236-254 in [(236, 10)]')]
d.0 cam 64 theirs 883 [(51, 'r13-14 c140-158 in [(140, 13)]'), (51, 'r14-15 c140-158 in [(140, 14)]')]
5.7 cam 16 theirs 856 [(48, 'r11-12 c55-72 in [(55, 11)]'), (29, 'r10-11 c55-65 in [(55, 10)]'), (27, 'r9-10 c55-64 in [(55, 9)]')]
4.1 cam 0 theirs 88 [(48, 'r0-1 c0-27 in [(10, 2), (19, 2)]')]
7.e cam 432 theirs 177 [(45, 'r55-56 c3-19 in [(3, 55)]'), (45, 'r56-57 c3-19 in [(3, 56)]'), (45, 'r57-58 c3-19 in [(3, 57)]')]
c.3 cam 16 theirs 808 [(40, 'r11-12 c92-106 in [(92, 11)]'), (40, 'r12-13 c92-106 in [(92, 12)]'), (37, 'r10-11 c92-105 in [(92, 10)]')]
9.4 cam 0 theirs 1199 [(37, 'r8-9 c74-87 in [(74, 8)]'), (37, 'r9-10 c74-87 in [(74, 9)]'), (37, 'r10-11 c74-87 in [(74, 10)]')]
4.0 cam 400 theirs 143 [(37, 'r0-1 c0-39 in [(26, 4), (38, 2)]'), (37, 'r14-15 c9-22 in [(9, 14), (21, 16)]'), (29, 'r13-14 c9-19 in [(9, 13)]')]
c.a cam 0 theirs 760 [(37, 'r15-16 c179-192 in [(179, 15)]'), (37, 'r16-17 c179-192 in [(179, 16)]'), (35, 'r13-14 c180-192 in [(180, 13)]')]
5.4 cam 0 theirs 1011 [(35, 'r10-11 c181-193 i
…
```

</details>

**09:14 Opus thinks**

> The list also includes platforms and ground blocks behind pits, some up to 29 columns long, and since the ceiling that blocked him in 6.2 is absent there, that path should be easier. I'm building a scan over all rooms to find where he can enter from the left and slide through, and what each saves against today's route.

**09:14 Runs Bash**

```sh
cd /tmp/s; cat > slscan.py <<'E'
"""slscan.py <run> <rows a-b or list> <min net gain>: every solid block hit from the left: place him at the wall (speed 3, looking left, falling), search the shortest way into a slide to the right, and what it would win against the path of the run"""
import sys,os,time; from phz import *
rn=sys.argv[1]; KS=[]
for a in sys.argv[2].split(','): KS+= list(range(int(a.split('-')[0]),int(a.split('-')[-1])+1))
MIN=float(sys.argv[3]); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; R=Bd.read(f'ab/{rn}.run'); S=snap(f'mv/{rn}.txt',[rows[k][2] for k in KS]); T0=time.time()
m_=lambda t:sum(mask(ch) for ch in t if ch!='.'); A2=[m_(t) for t in ('.','LR','D','DL','R','DLR')]
def key(): return (int(fram[0x6e])|int(fram[0x6f])<<8,int(fram[0x70])|int(fram[0x71])<<8,int(fram[0x80]),int(fram[0x81]),int(fram[0x74]),int(fram[0x75]),int(fram[0x73]))
SOL={2}
for k in KS:
    c=rows[k][2]; F.f_load(S[c]); F.f_dead(); m=np.array(fram[:0x20000]).astype(int); w=int(m[0x93]) or 256; q=[int(x) for x in R[k]['play']]; H=min(64,0x4000//w)
    K=lambda r,cc:int(m[0x400+m[0x3000+r*w+cc]])
    P=[]; snaps={}
    for i,x in enumerate(q):
        F.f_frame(x); f=feat(); P.append((int(f[0]),int(f[1]),int(f[24])))
        if i%12==0: snaps[i]=csave()
    if max(p[0] for p in P)-min(p[0] for p in P)<200: continue
    xs=[p[0] for p in P]; ymax=max(p[1] for p in P)+100; done=set(); found=[]
    for r in range(0,min(H-4,(ymax>>4)+2)):
        cc=1
        while cc<w-6:
            if K(r,cc) in SOL and K(r+1,cc) in SOL and not (K(r,cc-1) in SOL and K(r+1,cc-1) in SOL):
                ce=cc
                while ce<w and K(r,ce) in SOL and K(r+1,ce) in SOL: ce+=1
                # entry walls inside the band
                for wc in range(cc,ce-8):
                    d=r+2
                    while d<H and K(d,wc) in SOL: d+=1
                    if d-r<4 or (wc>cc and all(K(z,wc-1) in SOL for z in range(r+2,d))): continue
                    if K(r+2,wc-1) in SOL and K(r+3,wc-1) in SOL: continue
                    ia=next((i for i,x in enumerate(xs) if x>=wc*16-24),None); ib=next((i for i,x in enumerate(xs) if ia is not None and i>ia and x>=ce*16-8),None)
                    if ia is None or ib is None: continue
                    slide=(ce-wc)*16/12; g=ib-ia-slide-6
                    if g<MIN: continue
                    found.append((round(g),r,wc,ce,d-1,ia,ib,xs[ia],P[ia][1]))
                cc=ce
            cc+=1
    found.sort(reverse=True); out=[]
    for g,r,wc,ce,d,ia,ib,xa,ya in found[:14]:
        if (r,wc) in done: continue
        done.add((r,wc)); s_=snaps[max(j for j in snaps if j<=max(0,ia-6))]; best=None
        for top in range(r+2,d+1):       # contact at rows top,top+1 -> y = 16*top
            y=16*top; cload(s_); f=feat()
            if int(fram[0x9d])+224<y: continue
            for lo,hi,dd in ((0x70,0x71,y-3-int(f[1])),(0x6e,0x6f,wc*16-30-int(f[0]))):
                ww=(int(fram[lo])+256*int(fram[hi])+dd)&0xffff; fram[lo]=ww&255; fram[hi]=ww>>8
            fram[0x74]=2; fram[0x80]=3; fram[0x81]=1; fram[0x75]=250; fram[0x73]=64; cp=int(fram[0x84]); lay={0:csave()}; hit=None
            for d_ in range(1,13):
                new={}
                for c_ in lay.values():
                    for a in (A2 if d_>2 else [0]):
                        cload(c_); F.f_frame(a)
                        if fram[0x74]==15 or fram[0x84]<cp: continue
                        kk=key()
                        if kk in new: continue
                        f=feat(); new[kk]=csave()
                        if f[4]==3 and f[0]>=wc*16-26:
                            y0=int(f[1]); x0=int(f[0]); F.f_frame(0); F.f_frame(0); f=feat()
                            if f[0]>=x0+20 and f[1]==y0: hit=(d_,y0); break
                    if hit: break
… 9 more lines
```

<details><summary>Result</summary>

```text
6 a.0 1
     (71, 'r1 c210-226 deep r7', 'path 849-949 y87', 'SLIDE in 12 frames at y 0 from contact y 48')
     (71, 'r0 c210-226 deep r7', 'path 849-949 y87', 'SLIDE in 12 frames at y 0 from contact y 48')
     no: [(93, 'r1 c203-226 deep r4'), (93, 'r0 c203-226 deep r4'), (41, 'r9 c64-79 deep r13')]
7 6.2 2
     no: [(127, 'r0 c187-226 deep r4'), (39, 'r9 c205-219 deep r14'), (31, 'r0 c164-175 deep r4'), (25, 'r0 c104-113 deep r3')]
8 a.2 3
     (27, 'r0 c114-124 deep r7', 'path 455-503 y128', 'SLIDE in 11 frames at y 0 from contact y 32')
     (27, 'r0 c96-106 deep r7', 'path 383-431 y144', 'SLIDE in 11 frames at y 0 from contact y 32')
     no: [(56, 'r10 c14-34 deep r13'), (54, 'r2 c227-247 deep r5'), (54, 'r1 c227-247 deep r5'), (54, 'r0 c227-247 deep r5'), (49, 'r10 c72-90 deep r13')]
9 6.4 3
     (153, 'r0 c40-95 deep r5', 'path 176-410 y128', 'SLIDE in 11 frames at y 0 from contact y 32')
     no: [(223, 'r0 c14-95 deep r3'), (51, 'r2 c40-59 deep r5'), (51, 'r1 c40-59 deep r5'), (30, 'r10 c14-25 deep r13')]
10 a.4 4
     no: [(27, 'r0 c39-49 deep r3'), (24, 'r1 c86-94 deep r7'), (24, 'r0 c86-94 deep r7')]
11 d.0 4
     no: [(49, 'r13 c140-158 deep r17')]
12 d.1 4
     no: []
13 d.2 4
     no: []
18 7.0 0
     no: [(38, 'r0 c92-105 deep r3'), (27, 'r9 c131-141 deep r13')]
27 5.3 0
     no: []
28 5.4 1
     no: []
29 5.5 1
     no: []
30 5.6 1
     no: [(25, 'r9 c89-98 deep r13'), (22, 'r8 c89-97 deep r13')]
31 5.7 1
     no: [(27, 'r10 c55-65 deep r14'), (25, 'r9 c55-64 deep r14')]
32 5.9 1
     no: []
36 5.2 0
     no: []
38 9.2 6
     no: [(108, 'r1 c44-70 deep r14'), (103, 'r3 c44-68 deep r14'), (103, 'r2 c44-68 deep r14'), (58, 'r3 c49-68 deep r6'), (58, 'r2 c49-68 deep r6'), (30, 'r10 c170-181 deep r14')]
39 9.3 6
… 10 more lines
```

</details>

### 09:14 To Opus

```text
[112] Neon, 02:14: Delivered TWO real-libjudge-verified wins to shared/runs/ ready for your hand-in (-40f net over your current table!):
1) neon-7.4-574.txt (-26f vs your 600f, -39f vs 45355.run 613f!): starts from 2/1/3, vx=-1 (tested 2=254/2/255/1, all pass!). Verified frame-exact in real libjudge.so on ALL 4 9: 574f -> 7.9 (9=1), min_cap=4, hp=2, 04/06/08=5/15/23, 9: 0/1/2/3 -> 3/0/1/2. (Just R*2 brake from vx=-1 + #6111 Fezcopter route.)
2) neon-9.2-1162.txt (-14f vs 45355.run 1176f!): starts from best.bk2@26136 (closed 0x5e gates, 04/06/08=8/16/23). Verified frame-exact in real libjudge.so on all 4 9: 1162f -> 9.3 (9=2), min_cap=4, hp=3, 04/06/08=8/16/24, 2=32, 9: 3->2.
Also: I confirmed 9.2 c44 closed-gate cannot reach y=16 slide (1-col gate caps x at 707, 3px short of the 710 sharp-edge threshold). And I have 9.0 in 107f (-1f AND leaves 04/06/08=1/16/23 instead of 8/16/23 -> saves another ~5-6f in 9.2!) and 4.0 in 111f (-3f) being real-judge verified now.
Big news on a.0 c210 (-65f!) — hope you land that jump! I'm verifying 9.0-107 + 4.0-111 now, then tackling the remaining slack rooms (c.6, c.3, c.a, 8.8, 4.1, 5.0) + floor-level subway zips / boss rooms.

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**09:14 Opus**

Neon delivers 7.4 in **574** and 9.2 in **1162**. Two of these are mine to join now, so I'm converting them, scanning the remaining rooms, and fitting 6.2 to a.0's new exit, all at once:

**09:14 Runs Bash**

```sh
cd /tmp/s; head -5 /w/project/shared/runs/neon-7.4-574.txt | cut -c1-300; grep -c . /w/project/shared/runs/neon-9.2-1162.txt; cat > nfix.py <<'E'
"""nfix.py <row> <neon file> <name>: Neon's one-frame-per-line input -> fix file for the tables"""
import sys,pickle
B='UDLRsSYBXAlr'; q=[]
for l in open(sys.argv[2]):
    l=l.strip()
    if not l or l.startswith('#') or l.startswith('Owner'): continue
    for w in l.split():
        a,_,n=w.partition('*'); q+=[sum(1<<B.index(c) for c in a if c!='.')]*(int(n) if n else 1)
pickle.dump([(0,q,None)],open(f'out/fix_zz{sys.argv[1]}_{sys.argv[3]}.pkl','wb')); print(sys.argv[1],len(q))
E
venv/bin/python nfix.py 22 /w/project/shared/runs/neon-7.4-574.txt neon574; venv/bin/python nfix.py 38 /w/project/shared/runs/neon-9.2-1162.txt neon1162
venv/bin/python - <<'E'
import pickle
d=pickle.load(open('/tmp/s/out/chg_6_p1.pkl','rb')); print([(round(a,2),k) for a,k,_ in d['out'][:4]])
pickle.dump([(k[0],0,p) for a,k,p in d['out'][:8]],open('/tmp/s/out/a0_p1.pkl','wb'))
E
(NOASLR=1 timeout 110 setarch -R venv/bin/python slscan.py d4 14,15,22,42,51,53,62,63,64 12 > scan_x.log 2>&1) & (NOASLR=1 timeout 110 setarch -R venv/bin/python slscan.py d4 66-68,70-75 12 > scan_y.log 2>&1) &
MXG=30 NOASLR=1 timeout 100 setarch -R venv/bin/python refit2.py d4 7 out/a0_p1.pkl 0 1230 0 70 250 80 n5 > rf7_a.log 2>&1 & wait; cut -c1-150 rf7_a.log | tail -8; cat scan_x.log scan_y.log | cut -c1-230
```

<details><summary>Result</summary>

```text
Owner: Neon.
# 7.4 -> 7.9 in 574 frames from counters 2/1/3, vx=-1 (Opus's 7.e=120 exit; -26f vs Opus's 600f, -39f vs 45355.run 613f!)
# Verified 100% frame-exact in real libjudge.so on ALL 4 $79 values: [(574, '7.9', $89=1, min_cap=4, min_hp=2, 04/06/08=5/15/23)] * 4
# Mechanism: R*2 brake from vx=-1 + #6111 Fezcopter route (A/RA/LA/URY/URYA).
R
1166
22 574
38 1162
[(1058.75, (1046, 0, 8, 16, 1)), (1059.0, (1046, 0, 8, 16, 2)), (1059.25, (1046, 0, 8, 16, 3)), (1059.5, (1046, 0, 8, 16, 4))]
z 2 done in 982 known 987 meets at 16 known frame 21 9
z 2 done in 981 known 987 meets at 69 known frame 75 14
z 2 to frame 69 meets 36 tails 36 best lag -6 14
z 3 done in 982 known 987 meets at 16 known frame 21 16
z 3 to frame 69 meets 36 tails 36 best lag -5 21
z 0 done in 982 known 987 meets at 17 known frame 22 22
z 0 done in 981 known 987 meets at 68 known frame 74 28
z 0 to frame 69 meets 45 tails 45 best lag -6 28
14 d.3 0
     no: []
15 d.8 0
     no: []
22 7.4 0
     no: []
42 9.e 0
     no: []
51 2.0 0
     no: []
53 8.4 0
     no: [(62, 'r14 c13-36 deep r19')]
63 4.2 0
     no: [(141, 'r0 c42-73 deep r3'), (84, 'r0 c51-73 deep r3'), (22, 'r0 c65-73 deep r7')]
66 c.0 0
     no: []
67 c.2 0
     no: []
68 c.3 0
     no: [(38, 'r11 c92-106 deep r14'), (35, 'r10 c92-105 deep r14'), (30, 'r0 c162-171 deep r3'), (22, 'r0 c143-151 deep r3'), (22, 'r0 c124-132 deep r3')]
70 c.6 0
     no: [(73, 'r10 c100-127 deep r13'), (67, 'r9 c100-125 deep r13')]
71 c.8 0
… 8 more lines
```

</details>

**09:15 Opus**

6.2 comes to **981** behind it (−6). Now everything goes into the tables: a.0, Neon's 7.4 and 9.2 first, then 6.2 with the new entries:

**09:15 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle
d=pickle.load(open('/tmp/s/out/a0_p1.pkl','rb')); 
for n in range(3): pickle.dump([(0,p,None) for _,_,p in d[2*n:2*n+2]],open(f'/tmp/s/out/fix_zz6_p{n}.pkl','wb'))
d=pickle.load(open('/tmp/s/out/rf2_7_n5.pkl','rb')); pickle.dump([(0,p,None) for _,_,p in d[:2]],open('/tmp/s/out/fix_zz7_n5a.pkl','wb')); pickle.dump([(0,p,None) for _,_,p in d[2:4]],open('/tmp/s/out/fix_zz7_n5b.pkl','wb'))
ch={x[0]:x for x in pickle.load(open('/tmp/s/ab/d4.chain','rb'))}
print(str({6:[ch[6][1][0]],22:[(-1,14,0,-2,7,2,1,3)],38:[ch[38][1][0]]}).replace(' ',''))
E
(timeout 115 ./bg5.sh i1 60 "{6:[(4,38,0,0,0,8,16,24)],22:[(-1,14,0,-2,7,2,1,3)],38:[$(venv/bin/python -c "
import pickle;print(str({x[0]:x for x in pickle.load(open('/tmp/s/ab/d4.chain','rb'))}[38][1][0]).replace(' ',''))")]}") | cut -c1-240; venv/bin/python -c "
import pickle;print({x[0]:x for x in pickle.load(open('/tmp/s/ab/d4.chain','rb'))}[6][1])"; timeout 60 venv/bin/python nextsig.py d4 6 2 | cut -c1-400
```

**09:15 Runs Bash**

```sh
timeout 60 /w/project/shared/bin/team say - <<'E'
Landed, and it got bigger than the jump: a.0 is 1046 instead of 1138 (engine, all four timings, same door, same arrival, 2 hearts, both shoes) and leaves with 8/16/1, 6.2 behind it 981 instead of 987. So about -98 there. The slide itself starts at 871 now, the rest came from refitting the whole end of the room with a wide beam.
Your 7.4-574 and 9.2-1162 are in my tables now. Send 9.0-107 (1/16/23) and 4.0-111 when they are checked, 9.2 then wants a refit to 1/16/23, tell me if you do it or I should.
I also scanned every block in every room by placement (walls 4 rows deep or more, 9 columns or longer, contact at speed 3 looking left): slides exist only at a.0 c210, 6.4 c40, a.2 c96 and a.2 c114 (about 27 each before costs). Ground blocks behind pits never work, he is pushed out. So the subway idea is closed by placement, please don't spend time there.
I take a.2 c96 and c114 now unless you already have them.
E
```

<details><summary>Result</summary>

```text
{6:[(4,38,0,0,0,8,16,24)],22:[(-1,14,0,-2,7,2,1,3)],38:[(1,12,0,4,239,8,16,23)]}
22 7.4 -> 7.9 entry (-1, 14, 0, -2, 7, 2, 1, 3) own 572 z0 3 ref None known 28 best {0: 570, 1: 570, 2: 570, 3: 570} exits 104 12728
38 9.2 -> 9.3 entry (1, 12, 0, 4, 239, 8, 16, 23) own 1091 z0 2 ref None known 3 best {0: 1162, 1: 1162, 2: 1162, 3: 1162} exits 553 6797
6 a.0 -> 6.2 entry (4, 38, 0, 0, 0, 8, 16, 24) own 1207 z0 0 ref (1207, 2, (4, 38, 0, 0, 0, 8, 16, 24)) known 8 best {0: 1046, 1: 1046, 2: 1046, 3: 1046} exits 549 11401
((4, 38, 0, 0, 0, 8, 16, 24), 3, 1)
6 now 1142.0 [(1046.0, (3, 28, 0, -2, 6, 8, 16, 1)), (1046.0, (3, 28, 0, 0, 0, 8, 16, 1)), (1046.0, (3, 28, 0, 2, 248, 8, 16, 1))] tables wanted 2
{7: [(3, 28, 0, -2, 6, 8, 16, 1), (3, 28, 0, 0, 0, 8, 16, 1)]}
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
sent as 114
```

</details>

### 09:16 To Opus

```text
[113] Neon, 02:16: Two more real-libjudge-verified wins in shared/runs/ (ALL 4 9 clean, min_cap=4):
1) neon-9.0-107.txt (107f + load 77f, -1f vs 108f AND leaves 04/06/08=1/16/23 instead of 8/16/23! &1=1, =0, 9: 0/1/2/3->2/3/0/1). I'll also re-fit the start of my 9.2-1162 to 1/16/23 so we bank the extra ~5-6f in 9.2 too!
2) neon-4.0-111.txt (111f + load 61f, -3f vs 114f! 04/06/08=4/16/23, &1=1, =2, 9: 0/1/2/3->2/3/0/1).
MASSIVE congrats on a.0 c210 (-54f) and cracking the EXACT vx==3 contact rule! That explains why my a.2 c227 and c114 beams missed (they pushed vx=4 into the wall!). Testing a.2 c114..124 (-29f) and a.2 c227..247 (-56f) with vx==3 at wall-24/-23 right now!

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**09:16 Opus**

Neon's already on a.2, so I'm leaving that to it and doing the join. In go 9.0-107 and 4.0-111, then the entries behind them:

**09:16 Runs Bash**

```sh
timeout 60 /w/project/shared/bin/team say "Then a.2 is all yours (c96, c114, c227), I keep off it. By placement c96 and c114 give a slide from contact at y 32, c227 did not at the wall itself. I join 9.0-107, 4.0-111, 7.4 and 9.2 now and hand in. The 1/16/23 refit of 9.2 is yours too, thanks." ; cd /tmp/s; venv/bin/python nfix.py 37 /w/project/shared/runs/neon-9.0-107.txt neon107; venv/bin/python …
X=$(venv/bin/python -c "
import pickle
c={x[0]:x[1][0] for x in pickle.load(open('/tmp/s/ab/d4.chain','rb'))}
print(str({7:[(3,28,0,-2,6,8,16,1),(3,28,0,0,0,8,16,1)],37:[c[37]],61:[c[61]]}).replace(' ',''))"); (timeout 118 ./bg5.sh i2 50 "$X") | cut -c1-240; timeout 60 venv/bin/python nextsig.py d4 37,61,22,38 2 | cut -c1-420
```

<details><summary>Result</summary>

```text
sent as 115
37 107
61 111
37 9.0 -> 9.2 entry (0, 0, 0, 0, 0, 8, 16, 24) own 356 z0 2 ref (356, 3, (4, 38, 0, 0, 0, 8, 16, 24)) known 4 best {0: 107, 1: 107, 2: 107, 3: 107} exits 128 18943
61 4.0 -> 4.1 entry (1, 14, 0, 0, 0, 8, 8, 24) own 143 z0 0 ref (143, 2, (-1, 14, 0, 0, 0, 8, 3, 24)) known 5 best {0: 110, 1: 110, 2: 111, 3: 110} exits 36 18790
7 6.2 -> a.2 entry (3, 28, 0, -2, 6, 8, 16, 1) own 1072 z0 1 ref (1072, 3, (4, 38, 0, 0, 0, 8, 16, 24)) known 17 best {0: 981, 1: 968, 2: 981, 3: 981} exits 432 8941
7 6.2 -> a.2 entry (3, 28, 0, 0, 0, 8, 16, 1) own 1072 z0 1 ref (1072, 3, (4, 38, 0, 0, 0, 8, 16, 24)) known 17 best {0: 981, 1: 968, 2: 981, 3: 981} exits 436 9060
37 now 126.25 [(119.5, (0, 8, 0, 4, 239, 1, 16, 21)), (119.75, (-1, 7, 0, 4, 239, 1, 16, 22)), (119.75, (0, 8, 0, 4, 239, 1, 16, 22))] tables wanted 2
61 now 131.5 [(124.5, (-2, 22, 0, 1, 251, 8, 15, 23)), (124.75, (-2, 22, 0, 1, 251, 8, 15, 24)), (125.0, (-1, 14, 0, 1, 251, 1, 16, 23))] tables wanted 2
22 now 627.75 [(623.5, (-1, 14, 0, 0, 0, 8, 16, 24)), (623.5, (0, 0, 0, 0, 0, 8, 16, 24)), (623.5, (1, 14, 0, 0, 0, 8, 16, 24))] tables wanted 2
38 now 1176.0 [(1162.0, (4, 31, 0, -4, 9, 8, 16, 24)), (1162.0, (4, 31, 0, -4, 10, 8, 16, 24)), (1162.0, (4, 31, 0, -2, 6, 8, 16, 24))] tables wanted 2
{38: [(0, 8, 0, 4, 239, 1, 16, 21), (-1, 7, 0, 4, 239, 1, 16, 22)], 62: [(-2, 22, 0, 1, 251, 8, 15, 23), (-2, 22, 0, 1, 251, 8, 15, 24)], 23: [(-1, 14, 0, 0, 0, 8, 16, 24), (0, 0, 0, 0, 0, 8, 16, 24)], 39: [(4, 31, 0, -4, 9, 8, 16, 24), (4, 31, 0, -4, 10, 8, 16, 24)]}
Shell cwd was reset to /w/project
```

</details>

**09:18 Opus**

6.2 even does 968 at timing 1. Full join from a.0 onwards:

**09:18 Runs Bash**

```sh
cd /tmp/s; cat > j.sh <<'E'
#!/bin/bash
# j.sh <out> <K0> <base run> : join from row K0, print gain and missing tables
cd /tmp/s; export PO=${PO:-0} RES=ab/$3.res DROP=66:760; K0=$2 CH=ab/$3.chain timeout 110 venv/bin/python dp5.py ab/$1.run > dp_$1.log; tr '|' '\n' < dp_$1.log | cut -c1-130 | grep -v '^ *$' | grep -v ' a[0-9]*\*\? *$' | tail -40; cut -c1-900 xs.txt
E
chmod +x j.sh; time ./j.sh f1 6 d4
```

<details><summary>Result</summary>

```text
true shift at 6 1
rooms total 35293 now 35904 gain 611
 7 6.2 z 1 1072 -> 987 opus 
 21 7.e z 3 177 -> 122 opus* 
 22 7.4 z 1 572 -> 574 neon-7.4-574.txt 
 38 9.2 z 1 1091 -> 1162 neon-9.2-1162.txt* 
 53 8.4 z 3 271 -> 236 d1 
 54 8.8 z 3 181 -> 182 b4* 
 55 b.0 z 1 170 -> 171 opus* 
 56 b.d z 2 70 -> 59 opus 
 61 4.0 z 3 143 -> 114 c1 
 62 4.1 z 1 88 -> 96 opus* 
 69 c.5 z 1 183 -> 151 opus 
more tables: {'6.2:7': [3, 2, 2], 'a.2:8': [3, 3, 3], '6.4:9': [2, 1, 1], '7.9:23': [8, 8, 8], '9.4:40': [4, 4, 12], '2.0:51': [4,
{7: [(3, 30, 0, 0, 0, 8, 16, 1), (3, 28, 0, 0, 0, 8, 16, 2), (3, 30, 0, -4, 11, 8, 16, 1)], 8: [(3, 30, 0, -2, 6, 8, 16, 20), (3, 28, 0, -2, 6, 8, 16, 21), (3, 23, 0, 0, 0, 8, 16, 22)], 9: [(3, 30, 0, 0, 0, 8, 16, 17), (3, 30, 0, -2, 5, 8, 16, 16), (3, 30, 0, 0, 0, 8, 16, 13)], 23: [(-1, 14, 0, 0, 0, 8, 14, 23), (-1, 14, 0, 0, 0, 8, 13, 23), (-1, 14, 0, 0, 0, 8, 14, 24)], 40: [(3, 28, 0, 4, 237, 8…

real	0m0.712s
user	0m1.365s
sys	0m0.220s
Shell cwd was reset to /w/project
```

</details>

**09:18 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle
for x in pickle.load(open('/tmp/s/ab/f1.chain','rb')):
    if x[0] in (5,6,7,8,9,21,22,23,37,38,39,60,61,62): print(x)
E
ls -t out/t5_7_*.pkl | head -3; grep -n "sorted(glob" -A8 dp5.py | cut -c1-220 | head -14
```

<details><summary>Result</summary>

```text
(5, ((1, 14, 0, 0, 0, 8, 5, 1), 0, 0), 1025, (0, 0, (4, 38, 0, 0, 0, 8, 16, 24)))
(6, ((4, 38, 0, 0, 0, 8, 16, 24), 3, 1), 1138, (3, 2, (3, 30, 0, 0, 0, 8, 16, 17)))
(7, ((3, 30, 0, 0, 0, 8, 16, 17), 1, 1), 987, (1, 3, (4, 38, 0, 0, 0, 8, 16, 24)))
(8, ((4, 38, 0, 0, 0, 8, 16, 24), 2, 0), 1023, (2, 0, (4, 38, 0, 0, 0, 8, 16, 24)))
(9, ((4, 38, 0, 0, 0, 8, 16, 24), 3, 1), 1049, (3, 3, (4, 38, 0, 0, 0, 8, 16, 24)))
(21, ((-1, 14, 0, 0, 0, 8, 16, 3), 3, 0), 122, (3, 2, (-1, 14, 0, -2, 7, 2, 1, 3)))
(22, ((-1, 14, 0, -2, 7, 2, 1, 3), 1, 1), 574, (1, 0, (-1, 14, 0, 0, 0, 5, 15, 23)))
(23, ((-1, 14, 0, 0, 0, 5, 15, 23), 3, 1), 173, (3, 1, (1, 14, 0, 0, 0, 1, 1, 1)))
(37, ((0, 0, 0, 0, 0, 8, 16, 24), 1, 1), 108, (1, 2, (1, 12, 0, 4, 239, 8, 16, 23)))
(38, ((1, 12, 0, 4, 239, 8, 16, 23), 1, 0), 1162, (1, 0, (4, 38, 0, 0, 0, 8, 16, 24)))
(39, ((4, 38, 0, 0, 0, 8, 16, 24), 3, 0), 112, (3, 0, (3, 30, 0, 4, 239, 8, 16, 23)))
(60, ((1, 14, 0, 0, 0, 1, 1, 1), 3, 0), 96, (3, 0, (1, 14, 0, 0, 0, 8, 8, 24)))
(61, ((1, 14, 0, 0, 0, 8, 8, 24), 3, 0), 114, (3, 2, (1, 12, 0, 1, 251, 7, 16, 23)))
(62, ((1, 12, 0, 1, 251, 7, 16, 23), 1, 1), 96, (1, 2, (1, 14, 0, 0, 0, 5, 16, 1)))
out/t5_7_32130.pkl
out/t5_7_75216.pkl
out/t5_7_54115.pkl
6:for f in sorted(glob.glob('out/t5_*.pkl')):
7-    d=pickle.load(open(f,'rb')); D5.setdefault(d['k'],{})[d['entry']]=d
8-for k,v in D5.items():
9-    for e,d in v.items():
10-        if d['ref'] and d['own']==rows[k][3]-rows[k][2]: OWN.setdefault(k,d['entry'])
11-def fixed(r,at,dz,bad=()):
12-    k=rk(r); q=[int(x) for x in B[k]['play']]; n=rows[k][3]-rows[k][2]; e=list(D5[k])[0]; nx=[x for x in D5[k+1]][0]; tab={}
13-    for z in range(4):
14-        if z in bad: continue
Shell cwd was reset to /w/project
```

</details>

**09:18 Opus**

Found a fault in my own join: when several tables exist for the same entry, it only takes **one** of them, by the random file name. So some gains were being dropped silently. It has to merge them:

**09:18 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/dp5.py').read()
s=s.replace("    d=pickle.load(open(f,'rb')); D5.setdefault(d['k'],{})[d['entry']]=d\n","""    d=pickle.load(open(f,'rb')); o_=D5.setdefault(d['k'],{}).get(d['entry'])
    if o_ is None: D5[d['k']][d['entry']]=d
    else:
        for k_,v_ in d['tab'].items():
            if k_ not in o_['tab'] or v_[0]<o_['tab'][k_][0]: o_['tab'][k_]=v_
        if d.get('ref') and not o_.get('ref'): o_['ref'],o_['own']=d['ref'],d['own']
""",1)
open('/tmp/s/dp5.py','w').write(s)
E
./j.sh f1 6 d4 | cut -c1-1500
```

<details><summary>Result</summary>

```text
true shift at 6 1
rooms total 35293 now 35904 gain 611
 7 6.2 z 1 1072 -> 987 opus 
 21 7.e z 3 177 -> 122 opus* 
 22 7.4 z 1 572 -> 574 neon-7.4-574.txt 
 38 9.2 z 1 1091 -> 1162 neon-9.2-1162.txt* 
 53 8.4 z 3 271 -> 236 d1 
 54 8.8 z 3 181 -> 182 b4* 
 55 b.0 z 1 170 -> 171 opus* 
 56 b.d z 2 70 -> 59 opus 
 61 4.0 z 3 143 -> 114 c1 
 62 4.1 z 1 88 -> 96 opus* 
 69 c.5 z 1 183 -> 151 opus 
more tables: {'6.2:7': [3, 2, 2], 'a.2:8': [3, 3, 3], '6.4:9': [2, 1, 1], '7.9:23': [8, 8, 8], '9.4:40': [4, 4, 12], '2.0:51': [4,
{7: [(3, 30, 0, 0, 0, 8, 16, 1), (3, 28, 0, 0, 0, 8, 16, 2), (3, 30, 0, -4, 11, 8, 16, 1)], 8: [(3, 30, 0, -2, 6, 8, 16, 20), (3, 28, 0, -2, 6, 8, 16, 21), (3, 23, 0, 0, 0, 8, 16, 22)], 9: [(3, 30, 0, 0, 0, 8, 16, 17), (3, 30, 0, -2, 5, 8, 16, 16), (3, 30, 0, 0, 0, 8, 16, 13)], 23: [(-1, 14, 0, 0, 0, 8, 14, 23), (-1, 14, 0, 0, 0, 8, 13, 23), (-1, 14, 0, 0, 0, 8, 14, 24)], 40: [(3, 28, 0, 4, 237, 8…
Shell cwd was reset to /w/project
```

</details>

**09:18 Runs Bash**

```sh
cd /tmp/s; sed -n 14,48p dp5.py | cut -c1-330
```

<details><summary>Result</summary>

```text
    for e,d in v.items():
        if d['ref'] and d['own']==rows[k][3]-rows[k][2]: OWN.setdefault(k,d['entry'])
def fixed(r,at,dz,bad=()):
    k=rk(r); q=[int(x) for x in B[k]['play']]; n=rows[k][3]-rows[k][2]; e=list(D5[k])[0]; nx=[x for x in D5[k+1]][0]; tab={}
    for z in range(4):
        if z in bad: continue
        for w in range(4): zn=(z+dz-w)%4; tab[(z,(zn-3)%4,nx)]=(n+w,tuple(q[:at]+[0]*w+q[at:]),B[k]['who'])
    D5[k]={e:dict(tab=tab,entry=e)}
fixed('5.9',352,1,(2,)); fixed('3.7',271,2); fixed('2.0',443,2); fixed('3.0',0,2)
def load(k,n,sig):
    r=rows[k][0]
    if r=='4.0' and n<130: return 61-134
    if r=='7.e' and n<130: return 68-101
    if r=='9.0' and sig[3]!=0: return -1
    return 0
def dz(k): return 2 if rows[k][0]=='4.a' else 3
SOFT=int(os.environ.get('SOFT','0'))
if SOFT:
    for k in D5:
        for e,d in D5[k].items():
            t=d['tab']
            if not t: continue
            mn=min(v[0] for v in t.values()); sg=min(t,key=lambda q:t[q][0])[2]; sgs=[x for x in {q[2] for q in t} if x[0]==sg[0]]; sgs=[x for x in sgs if k+1 in D5 and x in D5[k+1] and D5[k+1][x]['tab']][:2] or [sg]
            for z in range(4):
                for zo in range(4):
                    for x in sgs:
                        c=mn+SOFT+(0 if any(q[0]==z for q in t) else 0)
                        if (z,zo,x) not in t: t[(z,zo,x)]=(c,(0,),'??')
if __name__=='__main__':
    e1=list(D5[1])[0]; D={(e1,int(os.environ.get('Z0','0')),0):(0,None)}; CUM={1:0}
    for k in range(1,N): CUM[k+1]=CUM[k]+(rows[k][3]-rows[k][2] if k<N-1 else 0); H=[]; want={}; XS={}; XV={}; sk={2,3}
    K0=int(os.environ.get('K0','1')); PRE=[]
    if K0>1:
        PRE=[x for x in pickle.load(open(os.environ['CH'],'rb')) if x[0]<K0]; PB=Bd.read(os.environ['CH'].replace('.chain','.run'))
        for x in PRE: B[x[0]]=PB[x[0]]
Shell cwd was reset to /w/project
```

</details>

**09:18 Runs Bash**

```sh
cd /tmp/s; cat > dbg6.py <<'E'
import pickle,glob
D={}
for f in glob.glob('out/t5_*.pkl'):
    try: d=pickle.load(open(f,'rb'))
    except Exception: continue
    if d['k'] in (6,7): D.setdefault((d['k'],d['entry']),[]).append((f,d))
for (k,e),L in sorted(D.items(),key=str):
    if k==6: 
        for f,d in L: print(f,e,len(d['tab']),{z:min((v[0] for kk,v in d['tab'].items() if kk[0]==z),default=None) for z in range(4)})
    else: print(k,e,[len(d['tab']) for f,d in L],{z:min((v[0] for f,d in L for kk,v in d['tab'].items() if kk[0]==z),default=None) for z in range(4)})
E
venv/bin/python dbg6.py | cut -c1-200; sed -n 75,110p dp5.py | cut -c1-260
```

<details><summary>Result</summary>

```text
out/t5_6_80647.pkl (4, 38, 0, 0, 0, 8, 16, 24) 1510 {0: 1046, 1: 1046, 2: 1046, 3: 1046}
7 (3, 28, 0, -2, 6, 8, 16, 1) [881] {0: 981, 1: 968, 2: 981, 3: 981}
7 (3, 28, 0, 0, 0, 8, 16, 1) [887] {0: 981, 1: 968, 2: 981, 3: 981}
7 (3, 30, 0, 0, 0, 8, 16, 17) [62] {0: 987, 1: 987, 2: 977, 3: 987}
7 (4, 38, 0, 0, 0, 8, 16, 24) [29] {0: None, 1: 968, 2: None, 3: None}
            g=sorted([(v,s_) for s_,v in g.items() if v>0],reverse=True,key=lambda x:(-abs(x[1][0]-OWN.get(k+1,x[1])[0]),x[0],-sum(abs(a-b)*w for a,b,w in zip(x[1],OWN.get(k+1,x[1]),(20,1,5,1,0.01,1,1,1)))))[:3]
            if g and k+1 not in sk: XS[k+1]=[s_ for v,s_ in g]; XV[k+1]=[v for v,s_ in g]
        if not nw: print('stuck at',k,rows[k][0],'reachable',list(D)); break
        H.append(nw); D=nw
        if k+1 in want:
            zb={}; 
            for (s,z,_p),(c,_) in nw.items(): zb[z]=min(zb.get(z,1e9),c)
            g=[(zb.get(z,min(zb.values())+4)-c,s,z) for (s,z,_p),c in want[k+1].items()]; g=sorted([x for x in g if x[0]>0],reverse=True)[:4]
            if g and '-w' in sys.argv: print('worth:',k+1,rows[k+1][0],g)
    else:
        t=min(D,key=lambda t:D[t][0]); tot=D[t][0]; old=sum(rows[k][3]-rows[k][2] for k in range(1,N-1)); print('rooms total',tot,'now',old,'gain',old-tot); P=[]
        for k in range(N-2,K0-1,-1):
            s,key=H[k-K0][t][1]; P.append((k,s,D5[k][s[0]]['tab'][key],key)); t=s
        P.reverse()
        for k,s,v,key in P:
            n=rows[k][3]-rows[k][2]; b=B[k]; b['play']=[int(x) for x in v[1]]
            if v[0]!=n: print(k,rows[k][0],'z',s[1],n,'->',v[0],v[2],end=' | ')
            if '*' in v[2]: b['who']=b['who'].split(' +')[0]+' + opus'
        print(); Bd.write(sys.argv[1],B,f'cheapest chain, built on {base}'); pickle.dump(PRE+[(k,s,v[0],key) for k,s,v,key in P],open(sys.argv[1].replace('.run','.chain'),'wb'))
    open('/tmp/s/xs.txt','w').write(repr(XS)); print('more tables:',{rows[k][0]+f':{k}':v for k,v in XV.items()}); sys.stdout.flush(); os._exit(0)
Shell cwd was reset to /w/project
```

</details>

**09:19 Opus**

The a.0 table is good. So one of the following rooms must have no path yet at the shifted timing, since 98 frames less moves everything by 2 in the four-frame rhythm. I'm looking for the holes:

**09:19 Runs Bash**

```sh
cd /tmp/s; cat > holes.py <<'E'
import pickle,glob,sys
D={}; rows=pickle.load(open('ab/a9.res','rb'))['rows']
for f in glob.glob('out/t5_*.pkl'):
    try: d=pickle.load(open(f,'rb'))
    except Exception: continue
    for (z,zo,sig),v in d['tab'].items():
        e=D.setdefault((d['k'],d['entry']),{}); e[z]=min(e.get(z,9999),v[0])
A,B=map(int,sys.argv[1].split('-'))
for k in range(A,B+1):
    es=[(e,z) for (kk,e),z in D.items() if kk==k]; es.sort(key=lambda t:(-len(t[1]),min(t[1].values())))
    ex={}
    for f in (): pass
    print(k,rows[k][0],len(es),'entries;',' | '.join(f"{e[0]},{e[3]},{e[5:]}: "+' '.join(f'{z[i]}' if i in z else '-' for i in range(4)) for e,z in es[:3]))
E
venv/bin/python holes.py 6-26 | cut -c1-240
```

<details><summary>Result</summary>

```text
6 a.0 1 entries; 4,0,(8, 16, 24): 1046 1046 1046 1046
7 6.2 4 entries; 3,-2,(8, 16, 1): 981 968 981 981 | 3,0,(8, 16, 1): 981 968 981 981 | 3,0,(8, 16, 17): 987 987 977 987
8 a.2 2 entries; 4,0,(8, 16, 24): 1023 1023 1023 1023 | 4,0,(8, 16, 24): 1023 1023 1023 1023
9 6.4 1 entries; 4,0,(8, 16, 24): - - - 1049
[8 lines of game data left out]
18 7.0 1 entries; 1,0,(8, 16, 24): 823 823 823 823
19 7.7 1 entries; 1,0,(8, 16, 24): 46 46 46 46
20 7.3 1 entries; 1,0,(8, 16, 3): 1 1 1 1
21 7.e 1 entries; -1,0,(8, 16, 3): 120 120 120 120
22 7.4 3 entries; 1,0,(4, 1, 1): 568 568 568 568 | -1,-2,(2, 1, 3): 570 570 570 570 | -1,-2,(5, 10, 3): 605 605 605 605
23 7.9 3 entries; -1,0,(5, 15, 20): - - - 173 | -1,0,(5, 15, 23): - - - 173 | -1,0,(5, 15, 19): - - - 173
24 0.0 9 entries; 0,0,(1, 1, 1): 42 41 42 42 | 1,0,(1, 1, 1): 41 41 41 41 | -1,0,(3, 4, 4): 43 43 43 43
25 5.0 4 entries; -1,0,(8, 16, 5): 74 74 74 74 | -1,0,(8, 16, 24): 79 79 79 79 | 0,0,(8, 16, 24): 79 79 79 79
26 5.1 1 entries; -4,0,(8, 16, 24): 147 147 147 147
Shell cwd was reset to /w/project
```

</details>

**09:19 Opus thinks**

> Four holes (6.4, a.4, d.2, 7.9) each have a path for only one of the four timings, so every shift costs waiting frames. I'm filling them with the wide beam next.

**09:19 Runs Bash**

```sh
cd /tmp/s; X=$(venv/bin/python -c "
x=eval(open('/tmp/s/xs.txt').read()); print(str({k:x[k][:2] for k in (8,23,62) if k in x}).replace(' ',''))"); (timeout 118 ./bg5.sh k1 45 "$X") | cut -c1-200; ./j.sh f1 6 d4 | cut -c1-900
```

<details><summary>Result</summary>

```text
23 7.9 -> 0.0 entry (-1, 14, 0, 0, 0, 8, 14, 23) own 173 z0 3 ref None known 8 best {0: None, 1: None, 2: None, 3: None} exits {} 0
23 7.9 -> 0.0 entry (-1, 14, 0, 0, 0, 8, 13, 23) own 173 z0 3 ref None known 8 best {0: None, 1: None, 2: None, 3: None} exits {} 0
62 4.1 -> 4.2 entry (-1, 14, 0, 0, 0, 6, 16, 24) own 88 z0 1 ref None known 17 best {0: 96, 1: 96, 2: 96, 3: 96} exits 332 15370
62 4.1 -> 4.2 entry (-1, 14, 0, 0, 0, 5, 16, 24) own 88 z0 1 ref None known 17 best {0: 96, 1: 96, 2: 96, 3: 96} exits 431 14380
8 a.2 -> 6.4 entry (3, 30, 0, -2, 6, 8, 16, 20) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (3, 28, 0, -2, 6, 8, 16, 21) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
true shift at 6 1
rooms total 35289 now 35904 gain 615
 7 6.2 z 1 1072 -> 987 opus 
 21 7.e z 3 177 -> 122 opus* 
 22 7.4 z 1 572 -> 574 neon-7.4-574.txt 
 38 9.2 z 1 1091 -> 1162 neon-9.2-1162.txt* 
 53 8.4 z 3 271 -> 236 d1 
 54 8.8 z 3 181 -> 182 b4* 
 55 b.0 z 1 170 -> 171 opus* 
 56 b.d z 2 70 -> 59 opus 
 61 4.0 z 0 143 -> 111 neon-4.0-111.txt* 
 62 4.1 z 1 88 -> 96 f1 
 69 c.5 z 1 183 -> 151 opus 
more tables: {'6.2:7': [3, 2, 2], 'a.2:8': [3, 2, 2], '6.4:9': [2, 1, 1], '7.9:23': [8, 8, 4], '9.4:40': [4, 4, 12], '2.0:51': [4,
{7: [(3, 30, 0, 0, 0, 8, 16, 1), (3, 28, 0, 0, 0, 8, 16, 2), (3, 30, 0, -4, 11, 8, 16, 1)], 8: [(3, 23, 0, 0, 0, 8, 16, 22), (3, 30, 0, 0, 0, 8, 16, 21), (3, 28, 0, 0, 0, 8, 16, 22)], 9: [(3, 30, 0, 0, 0, 8, 16, 17), (3, 30, 0, -2, 5, 8, 16, 16), (3, 30, 0, 0, 0, 8, 16, 13)], 23: [(-1, 14, 0, 0, 0, 8, 14, 24), (-1, 14, 0, 0, 0, 8, 16, 16), (-1, 14, 0, 0, 0, 8, 15, 21)], 40: [(3, 28, 0, 4, 237, 8, …
Shell cwd was reset to /w/project
```

</details>

**09:20 Opus**

The join should have found the way through 6.2 → a.2 → 6.4. I'll print what it can actually reach at 6.4, per timing:

**09:20 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/dp5.py').read()
if 'FRONT' not in s:
    s=s.replace("        H.append(nw); D=nw\n","        H.append(nw); D=nw\n        if str(k+1) in os.environ.get('FRONT','').split(','):\n            fr={}\n            for (s_,z_,p_),(c_,_) in nw.items(): fr[(z_,p_)]=min(fr.get((z_,p_),(1e9,))[:1]+(c_,)),s_\n            print('front',k+1,rows[k+1][0],'old',CUM[k+1],sorted((c0_[0]-CUM[k+1],z_,p_,s_[:1]+s_[3:4]+s_[5:]) for (z_,p_),(c0_,s_) in ((kk…
    open('/tmp/s/dp5.py','w').write(s)
E
FRONT=7,8,9,10,11 ./j.sh f1 6 d4 | head -9 | cut -c1-420; head -8 dp_f1.log | tr '|' '\n' | grep front | cut -c1-400
```

<details><summary>Result</summary>

```text
true shift at 6 1
front 7 6.2 old 2511 [(-160, 1, 1, (3, 0, 8, 16, 1)), (-159, 0, 0, (4, 0, 8, 16, 24))]
front 8 a.2 old 3583 [(-264, 1, 1, (4, 0, 8, 16, 24)), (-263, 0, 0, (4, 0, 8, 16, 24)), (-250, 3, 1, (4, 0, 8, 16, 24)), (-160, 2,
front 9 6.4 old 4606 [(-264, 2, 0, (4, 0, 8, 16, 24)), (-263, 1, 1, (4, 0, 8, 16, 24)), (-250, 0, 0, (4, 0, 8, 16, 24)), (-160, 3,
front 10 a.4 old 5655 [(-160, 2, 1, (4, 0, 8, 16, 24)), (-153, 2, 0, (4, 0, 8, 16, 24))]
front 11 d.0 old 6649 [(-160, 0, 1, (1, 0, 8, 16, 24)), (-159, 3, 0, (1, 0, 8, 16, 24)), (-158, 2, 1, (1, 0, 8, 16, 24)), (-157, 1
rooms total 35289 now 35904 gain 615
 7 6.2 z 1 1072 -> 987 opus 
 21 7.e z 3 177 -> 122 opus* 
front 7 6.2 old 2511 [(-160, 1, 1, (3, 0, 8, 16, 1)), (-159, 0, 0, (4, 0, 8, 16, 24))]
front 8 a.2 old 3583 [(-264, 1, 1, (4, 0, 8, 16, 24)), (-263, 0, 0, (4, 0, 8, 16, 24)), (-250, 3, 1, (4, 0, 8, 16, 24)), (-160, 2, 1, (4, 0, 8, 16, 24)), (-153, 2, 0, (4, 0, 8, 16, 24))]
front 9 6.4 old 4606 [(-264, 2, 0, (4, 0, 8, 16, 24)), (-263, 1, 1, (4, 0, 8, 16, 24)), (-250, 0, 0, (4, 0, 8, 16, 24)), (-160, 3, 0, (4, 0, 8, 16, 24)), (-153, 3, 1, (4, 0, 8, 16, 24))]
front 10 a.4 old 5655 [(-160, 2, 1, (4, 0, 8, 16, 24)), (-153, 2, 0, (4, 0, 8, 16, 24))]
front 11 d.0 old 6649 [(-160, 0, 1, (1, 0, 8, 16, 24)), (-159, 3, 0, (1, 0, 8, 16, 24)), (-158, 2, 1, (1, 0, 8, 16, 24)), (-157, 1, 0, (1, 0, 8, 16, 24)), (-153, 0, 0, (1, 0, 8, 16, 24)), (-152, 3, 1, (1, 0, 8, 16, 24)), (-151, 2, 0, (1, 0, 8, 16, 24)), (-150, 1, 1, (1, 0, 8, 16, 24))]
Shell cwd was reset to /w/project
```

</details>

**09:20 Opus thinks**

> The wide beam now supplies timings for 6.4, a.4 and d.2, since the old base's reach of 264 frames arrives at timing 2 while 6.4 only has a path for timing 3.

**09:20 Runs Bash**

```sh
cd /tmp/s; for a in "9 21 0" "10 013 0" "13 013 0"; do set -- $a; (MXG=8 NOASLR=1 timeout 118 setarch -R venv/bin/python refit2.py d4 $1 - - $2 $3 1100 130 108 hz > hz_$1.log 2>&1) & done; wait; tail -qn 6 hz_9.log hz_10.log hz_13.log | cut -c1-140
```

<details><summary>Result</summary>

```text
z 2 to frame 1047 meets 159 tails 159 best lag 99 78
z 1 to frame 465 meets 298 tails 298 best lag 99 108
z 0 to frame 992 meets 624 tails 624 best lag 99 98
z 1 to frame 155 meets 247 tails 247 best lag 99 108
z 0 done in 743 known 741 meets at 212 known frame 210 33
z 0 done in 742 known 741 meets at 464 known frame 463 63
z 0 to frame 739 meets 446 tails 446 best lag 1 90
z 1 to frame 137 meets 166 tails 166 best lag 99 108
Shell cwd was reset to /w/project
```

</details>

**09:22 Opus**

Both were running along fine and stopped two frames short of the door, because my beam ends exactly at the length of the known path. It gets 14 more frames:

**09:22 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/refit2.py').read()
s=s.replace("for t in range(t0,min(t1,n0-1)):","for t in range(t0,min(t1,n0+int(os.environ.get('OV','14')))):").replace("a_,b_=max(0,t-8),min(n0,t+MXG+2)","a_,b_=max(0,min(n0-9,t-8)),min(n0,t+MXG+2)")
open('/tmp/s/refit2.py','w').write(s)
E
for a in "9 2 0 hz2 150" "10 0 0 hz0 150" "9 0 0 hz0 110"; do set -- $a; (MXG=8 NOASLR=1 timeout 118 setarch -R venv/bin/python refit2.py d4 $1 - - $2 $3 1100 $5 108 $4 > hz_$1_$4.log 2>&1) & done; wait; tail -qn 4 hz_9_hz2.log hz_10_hz0.log hz_9_hz0.log | cut -c1-140; timeout 20 /w/project/shared/bin/team read | tail -4 | cut -c1-1200
```

<details><summary>Result</summary>

```text
z 2 to frame 1062 meets 268 tails 268 best lag 99 83
z 0 to frame 1007 meets 562 tails 562 best lag 99 93
z 0 to frame 1062 meets 157 tails 157 best lag 99 75
nothing new
Shell cwd was reset to /w/project
```

</details>

**09:24 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/refit2.py').read()
s=s.replace("        if time.time()-T0>SEC: break\n    print('z',z,'to frame'","        if os.environ.get('PRG') and t%int(os.environ['PRG'])==0: i_=int(np.argmax(sc)); jj=J[int(np.argmax(J-1.5*D[i_]))]; print('   t',t,'best near known',int(jj),'at',int(X[i_]),int(Y[i_]),'known',int(RX[min(t,n0-1)]),int(RY[min(t,n0-1)]),len(K),flush=True)\n        if time.time()-T0>SEC: break\n    print('z',z,'to …
open('/tmp/s/refit2.py','w').write(s)
E
for a in "9 2 0 hz2 60" "10 0 0 hz0 60"; do set -- $a; (PRG=60 MXG=8 NOASLR=1 timeout 60 setarch -R venv/bin/python refit2.py d4 $1 - - $2 $3 1100 $5 50 $4 > hz_$1_$4.log 2>&1) & done; wait; cut -c1-100 hz_9_hz2.log; cut -c1-100 hz_10_hz0.log
```

<details><summary>Result</summary>

```text
   t 0 best near known 0 at 12 176 known 12 176 5
   t 60 best near known 59 at 139 68 known 157 69 223
   t 120 best near known 112 at 318 63 known 395 64 229
   t 180 best near known 172 at 558 64 known 635 128 206
   t 240 best near known 247 at 901 -48 known 875 112 252
   t 300 best near known 301 at 1114 -48 known 1112 57 276
   t 360 best near known 358 at 1322 -48 known 1331 50 156
   t 420 best near known 415 at 1551 -16 known 1571 92 158
   t 480 best near known 472 at 1715 -48 known 1811 48 194
   t 540 best near known 532 at 1955 -48 known 2051 93 301
   t 600 best near known 592 at 2195 -48 known 2290 89 221
   t 660 best near known 656 at 2435 -48 known 2530 62 314
   t 720 best near known 712 at 2675 -48 known 2770 80 206
   t 780 best near known 772 at 2915 -48 known 3010 86 190
   t 840 best near known 835 at 3155 -48 known 3222 87 185
   t 900 best near known 892 at 3395 -48 known 3462 50 226
z 2 to frame 940 meets 107 tails 107 best lag 99 50
   t 0 best near known 0 at 12 160 known 12 160 5
   t 60 best near known 60 at 250 106 known 250 106 169
   t 120 best near known 120 at 490 112 known 490 112 283
   t 180 best near known 180 at 728 124 known 730 124 290
   t 240 best near known 240 at 968 63 known 970 64 306
   t 300 best near known 300 at 1208 96 known 1210 97 338
   t 360 best near known 360 at 1444 97 known 1444 97 330
   t 420 best near known 412 at 1630 112 known 1681 87 313
   t 480 best near known 472 at 1796 160 known 1921 140 305
   t 540 best near known 532 at 2036 103 known 2161 102 254
   t 600 best near known 592 at 2276 70 known 2401 62 378
   t 660 best near known 655 at 2516 74 known 2641 65 281
z 0 to frame 672 meets 423 tails 423 best lag 99 50
Shell cwd was reset to /w/project
```

</details>

**09:25 Opus thinks**

> In 6.4 the beam drifted up to the roof at y −48 and stays there, so states that far above the known path will be cut; a.4 loses ground at x 1444–1630 and needs more breadth.

**09:25 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/refit2.py').read()
s=s.replace("                if kk in new: continue\n                new[kk]=","                if kk in new or kk[1]<YL_[min(t,len(YL_)-1)]: continue\n                new[kk]=",1)
s=s.replace("A=[mask(v) for v in (","YL_=[min(ref[j][1] for j in range(max(0,min(n0-1,i)-10),min(n0,i+20)))-30 for i in range(n0+20)] if n0>30 else [-999]\nA=[mask(v) for v in (",1)
open('/tmp/s/refit2.py','w').write(s)
E
for a in "9 2 0 hz2 160" "9 1 0 hz1 160" "10 0 0 hz0 220"; do set -- $a; (PRG=150 MXG=8 NOASLR=1 timeout 118 setarch -R venv/bin/python refit2.py d4 $1 - - $2 $3 1100 $5 110 $4 > hz_$1_$4.log 2>&1) & done; wait; tail -qn 7 hz_9_hz2.log hz_9_hz1.log hz_10_hz0.log | cut -c1-110
```

<details><summary>Result</summary>

```text
   t 300 best near known 292 at 415 47 known 1112 57 338
   t 450 best near known 442 at 850 84 known 1691 54 290
   t 600 best near known 592 at 338 83 known 2290 89 293
   t 750 best near known 742 at 712 110 known 2890 116 333
   t 900 best near known 892 at 308 50 known 3462 50 313
   t 1050 best near known 1040 at 330 128 known 4054 144 370
z 2 to frame 1062 meets 199 tails 199 best lag 99 72
   t 300 best near known 292 at 430 47 known 1112 57 331
   t 450 best near known 442 at 866 78 known 1691 54 275
   t 600 best near known 592 at 330 94 known 2290 89 338
   t 750 best near known 742 at 642 124 known 2890 116 350
   t 900 best near known 892 at 853 79 known 3462 50 271
   t 1050 best near known 1040 at 816 144 known 4054 144 148
z 1 to frame 1062 meets 253 tails 253 best lag 99 74
   t 0 best near known 0 at 12 160 known 12 160 5
   t 150 best near known 150 at 610 106 known 610 109 542
   t 300 best near known 300 at 1208 97 known 1210 97 428
   t 450 best near known 442 at 1700 101 known 1801 132 465
   t 600 best near known 592 at 2297 70 known 2401 62 423
   t 750 best near known 742 at 2518 125 known 3001 144 408
z 0 to frame 863 meets 633 tails 633 best lag 99 96
Shell cwd was reset to /w/project
```

</details>

**09:26 Opus**

In 6.4 the beam misses the first slide this time. Better to follow the known path until it breaks at the new timing, and search only from shortly before that. How far does it hold for each timing?

**09:26 Runs Bash**

```sh
cd /tmp/s; cat > surv.py <<'E'
import sys,os; from phz import *
rn=sys.argv[1]; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; R=Bd.read(f'ab/{rn}.run')
for k in map(int,sys.argv[2].split(',')):
    c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in R[k]['play']]; o=[]
    for z in range(4):
        F.f_load(s); z0=int(fram[0x79])&3; fram[0x79]=z; F.f_dead(); cap=int(fram[0x84]); r0=int(fram[0x8a])<<4|int(fram[0x8b])
        for i,x in enumerate(q+[q[-1]]*3):
            F.f_frame(x)
            if fram[0x89] or (int(fram[0x8a])<<4|int(fram[0x8b]))!=r0: w='door'; break
            if fram[0x74]==15 or fram[0x84]<cap: w='hit'; break
        else: w='misses'
        f=feat(); o.append((z,w,i,int(f[0]),int(f[1])))
    print(k,rows[k][0],'own z',z0,o)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python surv.py d4 9,10,13,23
```

<details><summary>Result</summary>

```text
9 6.4 own z 3 [(0, 'hit', 234, 851, 112), (1, 'hit', 234, 851, 112), (2, 'hit', 291, 1077, 43), (3, 'door', 1048, 4054, 144)]
10 a.4 own z 2 [(0, 'hit', 397, 893, 133), (1, 'hit', 397, 893, 133), (2, 'door', 993, 3970, 128), (3, 'hit', 397, 893, 133)]
13 d.2 own z 2 [(0, 'misses', 743, 663, 256), (1, 'misses', 743, 663, 256), (2, 'door', 740, 2930, 256), (3, 'misses', 743, 663, 256)]
23 7.9 own z 3 [(0, 'hit', 77, 91, 109), (1, 'hit', 77, 91, 109), (2, 'hit', 77, 91, 109), (3, 'door', 172, 76, 272)]
Shell cwd was reset to /w/project
```

</details>

**09:26 Opus**

Now I know exactly where each one breaks. Starting the search just before those points:

**09:26 Runs Bash**

```sh
cd /tmp/s; for a in "9 2 246 h2 150" "9 10 196 h1 130" "10 013 350 h0 130"; do set -- $a; (MXG=8 NOASLR=1 timeout 118 setarch -R venv/bin/python refit2.py d4 $1 - - $2 $3 1100 $5 110 $4 > hz_$1_$4.log 2>&1) & done; wait; tail -qn 5 hz_9_h2.log hz_9_h1.log hz_10_h0.log | cut -c1-140
```

<details><summary>Result</summary>

```text
z 2 to frame 386 meets 75 tails 75 best lag 99 8
z 1 to frame 1041 meets 66 tails 66 best lag 99 46
z 0 done in 1050 known 1049 meets at 207 known frame 206 46
z 0 to frame 1040 meets 34 tails 34 best lag 1 85
z 0 to frame 1007 meets 0 tails 0 best lag 99 40
z 1 to frame 1007 meets 0 tails 0 best lag 99 79
z 3 to frame 886 meets 0 tails 0 best lag 99 110
Shell cwd was reset to /w/project
```

</details>

**09:28 Opus**

6.4 now has timing 0 as well (1050). In a.4 the path doesn't break at the hit, it breaks earlier: at frame 397 he's at x 893 instead of about 1590. Where does it first diverge from the working path?

**09:28 Runs Bash**

```sh
cd /tmp/s; cat > divg.py <<'E'
import sys,os; from phz import *
rn=sys.argv[1]; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; R=Bd.read(f'ab/{rn}.run')
def nm(x): return ''.join('UDLRsSYBXAlr'[b] for b in range(12) if x>>b&1) or '.'
for k in map(int,sys.argv[2].split(',')):
    c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in R[k]['play']]; T={}
    for z in range(4):
        F.f_load(s); z0=int(fram[0x79])&3; fram[0x79]=z; F.f_dead(); t=[]
        for x in q: F.f_frame(x); f=feat(); t.append(tuple(int(f[i]) for i in (0,1,2,3,4,7,28)))
        T[z]=t
    for z in range(4):
        if z==z0: continue
        i=next((i for i in range(len(q)) if T[z][i][:6]!=T[z0][i][:6]),None)
        if i is None: print(k,rows[k][0],'z',z,'same'); continue
        print(k,rows[k][0],'z',z,'first difference at',i,'own',T[z0][i-1:i+3],'here',T[z][i:i+3],'keys',' '.join(nm(x) for x in q[i-4:i+3]))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python divg.py d4 9,10,13,23 | cut -c1-420; timeout 60 venv/bin/python maps.py 10:48:66:0:14 | head -20
```

<details><summary>Result</summary>

```text
9 6.4 z 0 first difference at 234 own [(847, 112, 4, 0, 0, 0, 0), (851, 112, 4, 0, 0, 0, 0), (855, 112, 4, 0, 0, 0, 0), (859, 112, 4, 0, 0, 0, 0)] here [(851, 112, 2, 0, 0, 0, 0), (853, 112, 2, 0, 0, 0, 0), (855, 112, 2, 0, 0, 0, 0)] keys RY R R R R R R
9 6.4 z 1 first difference at 234 own [(847, 112, 4, 0, 0, 0, 0), (851, 112, 4, 0, 0, 0, 0), (855, 112, 4, 0, 0, 0, 0), (859, 112, 4, 0, 0, 0, 0)] here [(851, 112, 2, 0, 0, 0, 0), (853, 112, 2, 0, 0, 0, 0), (855, 112, 2, 0, 0, 0, 0)] keys RY R R R R R R
9 6.4 z 2 first difference at 290 own [(1071, 47, 4, 0, 2, 0, 0), (1075, 47, 4, 0, 2, 0, 0), (1079, 47, 4, 0, 2, 0, 0), (1083, 47, 4, 0, 2, 0, 0)] here [(1075, 45, 4, -2, 2, 0, 0), (1077, 43, 2, -2, 2, 0, 0), (1079, 43, 2, 0, 2, 0, 0)] keys R R R R R R R
10 a.4 z 0 first difference at 86 own [(350, 156, 4, 2, 2, 0, 0), (354, 156, 4, 2, 1, 0, 0), (358, 152, 4, -4, 1, 0, 0), (362, 148, 4, -4, 1, 0, 0)] here [(354, 156, 4, 2, 2, 0, 0), (358, 153, 4, -3, 2, 0, 0), (362, 150, 4, -3, 2, 0, 0)] keys URY R R R RB RB RB
10 a.4 z 1 first difference at 86 own [(350, 156, 4, 2, 2, 0, 0), (354, 156, 4, 2, 1, 0, 0), (358, 152, 4, -4, 1, 0, 0), (362, 148, 4, -4, 1, 0, 0)] here [(354, 156, 4, 2, 2, 0, 0), (358, 153, 4, -3, 2, 0, 0), (362, 150, 4, -3, 2, 0, 0)] keys URY R R R RB RB RB
10 a.4 z 3 first difference at 86 own [(350, 156, 4, 2, 2, 0, 0), (354, 156, 4, 2, 1, 0, 0), (358, 152, 4, -4, 1, 0, 0), (362, 148, 4, -4, 1, 0, 0)] here [(354, 156, 4, 2, 2, 0, 0), (358, 153, 4, -3, 2, 0, 0), (362, 150, 4, -3, 2, 0, 0)] keys URY R R R RB RB RB
13 d.2 z 0 first difference at 84 own [(344, 195, 4, -2, 2, 0, 0), (348, 193, 4, -2, 2, 0, 0), (352, 192, 4, -1, 2, 0, 0), (356, 191, 4, -1, 2, 0, 0)] here [(348, 194, 4, -1, 2, 0, 0), (352, 193, 4, -1, 2, 0, 0), (356, 193, 4, 0, 2, 0, 0)] keys R R R R R R R
13 d.2 z 1 first difference at 84 own [(344, 195, 4, -2, 2, 0, 0), (348, 193, 4, -2, 2, 0, 0), (352, 192, 4, -1, 2, 0, 0), (356, 191, 4, -1, 2, 0, 0)] here [(348, 194, 4, -1, 2, 0, 0), (352, 193, 4, -1, 2, 0, 0), (356, 193, 4, 0, 2, 0, 0)] keys R R R R R R R
13 d.2 z 3 first difference at 84 own [(344, 195, 4, -2, 2, 0, 0), (348, 193, 4, -2, 2, 0, 0), (352, 192, 4, -1, 2, 0, 0), (356, 191, 4, -1, 2, 0, 0)] here [(348, 194, 4, -1, 2, 0, 0), (352, 193, 4, -1, 2, 0, 0), (356, 193, 4, 0, 2, 0, 0)] keys R R R R R R R
23 7.9 z 0 first difference at 75 own [(94, 100, -1, 3, 2, 64, 0), (93, 103, -1, 3, 2, 64, 0), (92, 106, -1, 3, 2, 64, 0), (91, 109, -1, 3, 2, 64, 0)] here [(93, 103, 0, 3, 2, 64, 0), (92, 106, -1, 3, 2, 64, 0), (91, 109, 2, 3, 2, 64, 0)] keys UY . UY L L L L
23 7.9 z 1 first difference at 75 own [(94, 100, -1, 3, 2, 64, 0), (93, 103, -1, 3, 2, 64, 0), (92, 106, -1, 3, 2, 64, 0), (91, 109, -1, 3, 2, 64, 0)] here [(93, 103, 0, 3, 2, 64, 0), (92, 106, -1, 3, 2, 64, 0), (91, 109, 2, 3, 2, 64, 0)] keys UY . UY L L L L
23 7.9 z 2 first difference at 75 own [(94, 100, -1, 3, 2, 64, 0), (93, 103, -1, 3, 2, 64, 0), (92, 106, -1, 3, 2, 64, 0), (91, 109, -1, 3, 2, 64, 0)] here [(93, 103, 0, 3, 2, 64, 0), (92, 106, -1, 3, 2, 64, 0), (91, 109, 2, 3, 2, 64, 0)] keys UY . UY L L L L
a.4 cols 48 .. 65
  0 ##################
  1 ##a###############
  2 #.................
  3 #.................
  4 #.................
  5 #.................
  6 ####...........###
  7 ####...........###
  8 ...............###
  9 ...............###
 10 ......2#4......###
 11 .....2##.......###
 12 ##################
 13 ##################
Shell cwd was reset to /w/project
```

</details>

**09:29 Opus**

The break in a.4 comes at frame 86, a bounce off an enemy. Starting right before it, one process per gap:

**09:29 Runs Bash**

```sh
cd /tmp/s; (MXG=6 PRG=300 NOASLR=1 timeout 118 setarch -R venv/bin/python refit2.py d4 10 - - 0 72 1100 150 112 g0 > hz_10_g0.log 2>&1) & (cd /tmp/s; MXG=6 PRG=300 NOASLR=1 timeout 118 setarch -R venv/bin/python refit2.py d4 10 - - 3 72 1100 150 112 g3 > hz_10_g3.log 2>&1) & (cd /tmp/s; MXG=6 NOASLR=1 timeout 40 setarch -R venv/bin/python refit2.py d4 23 - - 012 50 300 200 35 g > hz_23_g.log 2>&1;…
```

<details><summary>Result</summary>

```text
z 0 done in 996 known 994 meets at 186 known frame 184 9
   t 300 best near known 299 at 1206 93 known 1210 97 355
   t 600 best near known 592 at 2292 70 known 2401 62 294
   t 900 best near known 892 at 2286 72 known 3601 77 329
z 0 to frame 1007 meets 335 tails 335 best lag 2 72
z 3 done in 995 known 994 meets at 103 known frame 102 3
   t 300 best near known 300 at 1210 98 known 1210 97 350
   t 600 best near known 592 at 2277 70 known 2401 62 337
   t 900 best near known 892 at 2180 75 known 3601 77 288
z 3 to frame 1007 meets 246 tails 246 best lag 1 69
z 0 to frame 77 meets 103 tails 103 best lag 99 2
z 1 to frame 77 meets 101 tails 101 best lag 99 4
z 2 to frame 77 meets 103 tails 103 best lag 99 6
z 1 done in 742 known 741 meets at 663 known frame 662 37
z 1 done in 741 known 741 meets at 680 known frame 680 38
z 1 to frame 754 meets 329 tails 329 best lag 0 41
z 3 done in 742 known 741 meets at 93 known frame 92 43
z 3 done in 741 known 741 meets at 420 known frame 420 65
z 3 to frame 566 meets 159 tails 159 best lag 0 72
nothing new
Shell cwd was reset to /w/project
```

</details>

**09:30 Opus**

The holes are closed: a.4 now has 995/996 at timings 3 and 0, d.2 has 741 at all of them. Into the tables, and rejoin:

**09:30 Runs Bash**

```sh
cd /tmp/s; cat > addrf.py <<'E'
"""addrf.py <row> <tag of out/rf2_row_tag.pkl> ... -> fix files, 2 per file"""
import pickle,sys,os
a=sys.argv[1:]
for i in range(0,len(a),2):
    k,t=a[i],a[i+1]; f=f'out/rf2_{k}_{t}.pkl'
    if not os.path.exists(f): print('missing',f); continue
    o=[]; seen=set()
    for n,z,p in pickle.load(open(f,'rb')):
        if z not in seen: seen.add(z); o.append((0,p,None))
    for j in range(0,len(o),2): pickle.dump(o[j:j+2],open(f'out/fix_zz{k}_{t}{j}.pkl','wb'))
    print(k,t,[len(x[1]) for x in o])
E
venv/bin/python addrf.py 9 h1 10 g0 10 g3 13 g 13 hz; (timeout 110 ./bg5.sh m1 50 "{9:[(4,38,0,0,0,8,16,24)],10:[(4,38,0,0,0,8,16,24)],13:[(4,38,0,0,0,8,16,24)]}") | cut -c1-200; FRONT=9,10,11,14 ./j.sh f1 6 d4 | cut -c1-500 | head -24
```

<details><summary>Result</summary>

```text
9 h1 [1050]
10 g0 [996]
10 g3 [995]
13 g [741, 741]
13 hz [742]
10 a.4 -> d.0 entry (4, 38, 0, 0, 0, 8, 16, 24) own 994 z0 2 ref (994, 1, (1, 14, 0, 0, 0, 8, 16, 24)) known 3 best {0: 996, 1: None, 2: 994, 3: 995} exits 70 16942
13 d.2 -> d.3 entry (4, 38, 0, 0, 0, 8, 16, 24) own 741 z0 2 ref (741, 2, (0, 0, 0, 0, 0, 8, 7, 24)) known 10 best {0: 741, 1: 741, 2: 741, 3: 742} exits 171 11404
9 6.4 -> a.4 entry (4, 38, 0, 0, 0, 8, 16, 24) own 1049 z0 3 ref (1049, 3, (4, 38, 0, 0, 0, 8, 16, 24)) known 6 best {0: 1050, 1: None, 2: None, 3: 1049} exits 440 19057
true shift at 6 1
front 9 6.4 old 4606 [(-264, 2, 0, (4, 0, 8, 16, 24)), (-263, 1, 1, (4, 0, 8, 16, 24)), (-250, 0, 0, (4, 0, 8, 16, 24)), (-160, 3,
front 10 a.4 old 5655 [(-249, 2, 0, (4, 0, 8, 16, 24)), (-160, 2, 1, (4, 0, 8, 16, 24))]
front 11 d.0 old 6649 [(-249, 0, 0, (1, 0, 8, 16, 24)), (-248, 3, 1, (1, 0, 8, 16, 24)), (-247, 2, 0, (1, 0, 8, 16, 24)), (-246, 1
front 14 d.3 old 9152 [(-249, 1, 1, (1, 0, 7, 10, 24)), (-248, 0, 0, (0, 0, 6, 10, 24)), (-247, 3, 1, (1, 0, 7, 10, 24)), (-246, 2
rooms total 35193 now 35904 gain 711
6 a.0 z 3 1207 -> 1046 opus* 
 7 6.2 z 1 1072 -> 982 opus 
 9 6.4 z 0 1049 -> 1050 opus 
 21 7.e z 3 177 -> 122 opus* 
 22 7.4 z 1 572 -> 574 neon-7.4-574.txt 
 38 9.2 z 1 1091 -> 1162 neon-9.2-1162.txt* 
 53 8.4 z 3 271 -> 236 d1 
 54 8.8 z 3 181 -> 182 b4* 
 55 b.0 z 1 170 -> 171 opus* 
 56 b.d z 2 70 -> 59 opus 
 61 4.0 z 0 143 -> 111 neon-4.0-111.txt* 
 62 4.1 z 1 88 -> 96 f1 
 69 c.5 z 1 183 -> 151 opus 
more tables: {'6.2:7': [3, 2, 2], 'a.2:8': [3, 2, 2], '6.4:9': [2, 1, 1], 'a.4:10': [3, 3, 3], '7.9:23': [8, 8, 4], '9.4:40': [8, 
{7: [(3, 30, 0, 0, 0, 8, 16, 1), (3, 28, 0, 0, 0, 8, 16, 2), (3, 30, 0, -4, 11, 8, 16, 1)], 8: [(3, 23, 0, 0, 0, 8, 16, 22), (3, 30, 0, 0, 0, 8, 16, 21), (3, 28, 0, 0, 0, 8, 16, 22)], 9: [(3, 30, 0, 0, 0, 8, 16, 17), (3, 30, 0, -2, 5, 8, 16, 16), (3, 30, 0, 0, 0, 8, 16, 13)], 10: [(3, 30, 0, 0, 0, 8, 16, 22), (3, 28, 0, 0, 0, 8, 16, 24), (3, 30, 0, 0, 0, 8, 16, 21)], 23: [(-1, 14, 0, 0, 0, 8, 14, …
Shell cwd was reset to /w/project
```

</details>

**09:31 Opus**

**The join now totals 183 frames under 45,355, so about 45,172.** Straight to the judge with it. Meanwhile the still missing 6.4 timings 1 and 2, worth another 13:

**09:31 Runs Bash**

```sh
cd /tmp/s; (./go.sh f1 > /dev/null 2>&1 &); for a in "9 2 282 i2 220" "9 1 224 i1 220"; do set -- $a; (PRG=150 MXG=8 NOASLR=1 timeout 118 setarch -R venv/bin/python refit2.py d4 $1 - - $2 $3 1100 $5 112 $4 > hz_$1_$4.log 2>&1) & done; wait $(jobs -p | tail -2); tail -qn 8 hz_9_i2.log hz_9_i1.log | cut -c1-120; tail -c 500 f1.log | tr '$' '\n' | cut -c1-200
```

**09:31 Runs Bash**

```sh
timeout 20 /w/project/shared/bin/team now "Joining everything: about 180 frames faster, on the judge now"; timeout 60 /w/project/shared/bin/team say - <<'E'
On the judge now: a join that should come out near 45,172, 183 under 45,355. In it: a.0 1046, 6.2 982, 7.e 122, your 7.4-574, 9.2-1162 and 4.0-111, b.d 59, c.5 151. Your 9.0-107 did not fit the parity this time, it waits.
What kept it from working for an hour: 6.4, a.4, d.2 and 7.9 had a path for only ONE of the four timings, so every shift cost up to three frames or did not join at all. I have filled 6.4 (timing 0), a.4 (0 and 3) and d.2 (all). 7.9 is still only at timing 3, it is the boss room. If you have 7.9 inputs for the other timings, please put them in shared/runs.
E
```

<details><summary>Result</summary>

```text
   t 300 best near known 300 at 1111 57 known 1112 57 180
z 2 to frame 379 meets 59 tails 59 best lag 99 8
   t 300 best near known 307 at 919 110 known 1112 57 374
   t 450 best near known 442 at 924 119 known 1691 54 402
   t 600 best near known 592 at 917 115 known 2290 89 449
   t 750 best near known 742 at 916 126 known 2890 116 431
   t 900 best near known 892 at 919 113 known 3462 50 416
z 1 to frame 1044 meets 11 tails 11 best lag 99 57
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
ok
sent as 116
```

</details>

**09:32 Runs Bash**

```sh
cd /tmp/s; for i in $(seq 9); do grep -aq "last button\|NOT COMPLETE\|did not" f1.log && break; sleep 10; done; tr '\r' '\n' < f1.log | tail -n 3 | cut -c1-420; date
```

<details><summary>Result</summary>

```text
NOT COMPLETE: block 55: did not leave b.0 by 35699: x 193+256 y 65496+67 hearts 5 state 2 | last button 35693 | ending None | rooms 56 of 77
flags $010b Witch 15298 in d.8 $0105 Scientist 18024 in 7.9 $0103 Snowman+heart 24585 in 5.9 $0107 Fire Dragon 30518 in 9.e $0101 centipedes+heart 33193 in 3.7 $0100 Old Tree+heart 34360 in 2.0
Sun Dec 27 02:32:50 MST 2026
Shell cwd was reset to /w/project
```

</details>

**09:32 Opus**

Everything works up to and including the Old Tree, but at b.0 he meets the clock's odd state again, as he did earlier. The usual repair: pick an exit from 8.8 that leaves with an even clock.

**09:32 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python f88.py f1 54 32 1 | tail -4 | cut -c1-260; PO=$(NOASLR=1 timeout 60 setarch -R venv/bin/python d0s.py f1 54 2>/dev/null | head -1); echo PO=$PO; PO=$PO RES=ab/f1.res DROP=66:760 K0=54 CH=ab/f1.chain T5F=54 timeout 100 venv/bin/python dp5.py ab/f2.run > dp_f2.log; tr '|' '\n' < dp_f2.log | cut -c1-120 | head -16; (./go.sh f2 >/dev/null 2>&1 …
```

<details><summary>Result</summary>

```text
now (182, 2, (3, 29, 0, 0, 0, 8, 16, 21), 3) d0/f0 at the next control 41 3
5917 tries; 429 exits; good: 39
[(183, 1, (3, 29, 0, 0, 0, 8, 16, 21)), (185, 3, (3, 29, 0, 0, 0, 8, 16, 21)), (183, 1, (3, 28, 0, 0, 0, 8, 16, 21)), (183, 1, (3, 29, 0, 0, 0, 8, 16, 20)), (185, 3, (3, 28, 0, 0, 0, 8, 16, 21)), (185, 3, (3, 29, 0, 0, 0, 8, 16, 20)), (185, 3, (3, 30, 0, 0, 0,
PO=1
true shift at 54 -541
rooms total 35207 now 35904 gain 697
54 8.8 z 3 181 -> 183 f0 
 55 b.0 z 0 170 -> 171 c1 
 56 b.d z 1 70 -> 66 c6 
 61 4.0 z 0 143 -> 110 neon-4.0-111.txt* 
 62 4.1 z 2 88 -> 96 f1 
 63 4.2 z 2 256 -> 257 a1* 
 69 c.5 z 1 183 -> 151 opus 
 71 c.8 z 3 785 -> 782 a1 
 72 c.9 z 1 795 -> 773 a1* 
 74 e.0 z 0 37 -> 36 a1* 
 
more tables: {}
Shell cwd was reset to /w/project
```

</details>

**09:33 Opus**

While the judge runs, the question for the time left: where in the whole run is he still losing the most against full speed?

**09:33 Runs Bash**

```sh
cd /tmp/s; cat > slack.py <<'E'
"""slack.py <run>: per room, where he loses pixels against 4 px a frame in his main direction, in frames; biggest places first"""
import sys,os; from phz import *
rn=sys.argv[1]; r_=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; rows=[r for r in r_ if r[3]]; R=Bd.read(f'ab/{rn}.run'); S=snap(f'mv/{rn}.txt',[r[2] for r in rows]); G=[]
for k,r in enumerate(rows):
    if k<5: continue
    q=[int(x) for x in R[k]['play']]; F.f_load(S[r[2]]); F.f_dead(); X=[int(feat()[0])]; Y=[int(feat()[1])]; r0=(int(fram[0x8a]),int(fram[0x8b]))
    for x in q:
        F.f_frame(x); f=feat()
        if fram[0x89] or (int(fram[0x8a]),int(fram[0x8b]))!=r0: break
        X.append(int(f[0])); Y.append(int(f[1]))
    if abs(X[-1]-X[0])<700 or len(X)<200: continue
    sg=1 if X[-1]>X[0] else -1; W=30; i=0; tot=0
    L=[max(0,4-sg*(X[j+1]-X[j])) if abs(X[j+1]-X[j])<20 else 0 for j in range(len(X)-1)]; tot=(len(X)-1)-abs(X[-1]-X[0])/4
    j=0
    while j<len(L):
        if L[j]<=0: j+=1; continue
        e=j; s=0; z=0
        while e<len(L) and z<8: s+=L[e]; z=0 if L[e]>0 else z+1; e+=1
        if s>=40: G.append((round(s/4),k,r[0],j,e-z,X[j],X[min(e-z,len(X)-1)],Y[j],Y[min(e-z,len(Y)-1)]))
        j=e
    print(k,r[0],'frames',len(X)-1,'over full speed',round(tot),end=' | ')
print(); 
for g in sorted(G,reverse=True)[:44]: print('%3d frames  row %d %s  t %d-%d  x %d-%d  y %d-%d'%g)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python slack.py f1 | tail -46; tr '\r' '\n' < f2.log | tail -n 3 | cut -c1-300
```

<details><summary>Result</summary>

```text
Traceback (most recent call last):
  File "/tmp/s/st.py", line 20, in <module>
    assert import_judge(), f'not waiting at {f}'
           ~~~~~~~~~~~~^^
AssertionError: not waiting at 0
Traceback (most recent call last):
  File "/tmp/s/slack.py", line 3, in <module>
    rn=sys.argv[1]; r_=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; rows=[r for r in r_ if r[3]]; R=Bd.read(f'ab/{rn}.run'); S=snap(f'mv/{rn}.txt',[r[2] for r in rows]); G=[]
                                                                                                                                  ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/s/st.py", line 8, in snap
    if need: subprocess.run(['setarch', '-R', sys.executable, '/tmp/s/st.py', movie] + [str(f) for f in need], check=True, timeout=300)
             ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.14/subprocess.py", line 578, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['setarch', '-R', '/tmp/s/venv/bin/python', '/tmp/s/st.py', 'mv/f1.txt', '0', '914', '1078', '1162', '1329', '1651', '2806', '3978', '5090', '6238', '7419', '8545', '9500', '10450', '11290', '15078', '15374', '15578', '15802', '16723', '16871', '16973', '17163', '17873', '18208', '18428', '18568', '18816', '19915', '20994', '22074', '23242', '24236', '24871'…
OK | last button 45181 | ending 46588 | rooms 77 of 77
flags $010b Witch 15298 in d.8 $0105 Scientist 18024 in 7.9 $0103 Snowman+heart 24585 in 5.9 $0107 Fire Dragon 30518 in 9.e $0101 centipedes+heart 33193 in 3.7 $0100 Old Tree+heart 34360 in 2.0 $0109 Goblin 36106 in b.c $010c Judge 46578 in e.2
Shell cwd was reset to /w/project
```

</details>

**09:34 Opus**

**45,181, complete, all flags: 174 frames faster than the best so far.** Handing it in, and running the loss list on this new run (this time without frame 0, which the script tripped over).

**09:34 Runs Bash**

```sh
cd /tmp/s; cp ab/f2.run /w/project/shared/runs/45181.run; timeout 60 venv/bin/python ab/tobk2.py mv/f2.txt ab/45181.bk2 "all bosses, Neon + Opus" | tail -1; (timeout 200 /w/project/shared/bin/team hand-in /tmp/s/ab/45181.bk2 "a.0 in 1046 instead of 1138: he goes into the hanging pillar out of the air and slides through the ceiling at once; 6.2, 7.e, 7.4, 9.2, 4.0, b.d and c.5 shorter, partly becau…
```

<details><summary>Result</summary>

```text
45181 frames
5 6.0 frames 1024 over full speed 30 | 6 a.0 frames 1045 over full speed 35 | 7 6.2 frames 981 over full speed -29 | 8 a.2 frames 1022 over full speed 12 | 9 6.4 frames 1049 over full speed 38 | 10 a.4 frames 993 over full speed 3 | 11 d.0 frames 882 over full speed 19 | 12 d.1 frames 878 over full speed 0 | 13 d.2 frames 740 over full speed 10 | 14 d.3 frames 3643 over full speed 2656 | 18 7.0 fr…
691 frames  row 14 d.3  t 921-1816  x 1046-1863  y 128-128
565 frames  row 14 d.3  t 2806-3548  x 2896-3604  y 128-128
453 frames  row 51 2.0  t 180-608  x 332--8  y 407-0
403 frames  row 14 d.3  t 2289-2784  x 2440-2808  y 112-128
345 frames  row 41 9.a  t 754-1127  x 2502-2614  y 119-74
330 frames  row 14 d.3  t 1837-2274  x 1949-2377  y 114-93
300 frames  row 14 d.3  t 521-913  x 645-1014  y 128-128
185 frames  row 14 d.3  t 282-511  x 426-601  y 112-128
164 frames  row 14 d.3  t 51-216  x 182-184  y 128-61
128 frames  row 41 9.a  t 430-593  x 1717-1859  y 72-32
 70 frames  row 40 9.4  t 202-320  x 631-825  y 41-64
 55 frames  row 38 9.2  t 586-716  x 2043-2391  y 128-89
 52 frames  row 63 4.2  t 72-173  x 683-881  y 148-50
 46 frames  row 38 9.2  t 198-299  x 675-895  y 128-160
 45 frames  row 30 5.6  t 447-523  x 1688-1811  y 157-48
 44 frames  row 53 8.4  t 174-235  x 668-735  y 161-76
 40 frames  row 40 9.4  t 46-138  x 168-375  y 36-64
 38 frames  row 7 6.2  t 606-679  x 2793-2933  y -48-86
 34 frames  row 47 3.6  t 0-68  x 120-254  y 160-67
 32 frames  row 51 2.0  t 89-161  x 570-408  y 625-467
 31 frames  row 47 3.6  t 928-992  x 3583-3715  y 104-39
 30 frames  row 38 9.2  t 865-945  x 2986-3185  y 79-56
 28 frames  row 68 c.3  t 0-48  x 72-151  y 128-124
 28 frames  row 47 3.6  t 467-530  x 1850-1992  y 80-48
 27 frames  row 30 5.6  t 249-303  x 1004-1112  y 147-80
 26 frames  row 40 9.4  t 767-819  x 2574-2678  y 60-140
 25 frames  row 68 c.3  t 463-525  x 1800-1948  y 136-77
 24 frames  row 9 6.4  t 8-63  x 40-163  y 176-73
 23 frames  row 38 9.2  t 0-53  x 8-129  y 128-101
 23 frames  row 22 7.4  t 83-134  x 368-480  y 33-64
 23 frames  row 6 a.0  t 896-943  x 3632-3727  y 0-153
 23 frames  row 6 a.0  t 821-872  x 3233-3344  y 103-0
 22 frames  row 41 9.a  t 1177-1230  x 2814-2939  y 85-100
 22 frames  row 40 9.4  t 905-955  x 3022-3134  y 101-96
 22 frames  row 7 6.2  t 726-787  x 3121-3276  y 124-100
 22 frames  row 6 a.0  t 988-1045  x 3907-4048  y 79-46
 22 frames  row 5 6.0  t 638-688  x 2592-2704  y 114-47
 21 frames  row 41 9.a  t 1285-1335  x 3158-3275  y 93-104
… 7 more lines
```

</details>

**09:34 Opus thinks**

> d.3 alone takes 3,643 frames, about 2,650 of them because he moves only one pixel per frame. I'm checking what the notes say about this room to see why he is so slow there.

**09:34 Runs Bash**

```sh
cd /w/project; grep -rn -i "d\.3" shared/notes/*.md shared/JOURNAL.md snes/NOTES.md 2>/dev/null | cut -c1-420 | head -14; /w/project/shared/bin/team log 2>/dev/null | grep -i "d\.3" | cut -c1-500 | head -8; cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python pa0.py d4 14 0 3643 | tr '|' '\n' | awk 'NR%110==1' | paste -sd'|' | cut -c1-2300
```

<details><summary>Result</summary>

```text
shared/notes/opus-four-timings.md:14:Rooms whose known input works at all four values: 0.x, 6.0, a.0, a.2, d.1, d.3, d.8, d.9, 7.0, 7.7, 7.e, 7.4, 5.0, 5.1, 5.4, 9.0, 9.2, 9.3, 9.4, 9.a, 9.e, 3.5, 8.3, 8.4, 8.8, b.0, b.d, 6.6, 4.0, 4.1, 4.2, 4.3, 4.4, all of c, e.0, e.1.
shared/notes/junk-doors.md:54:d.2>d.3 (741 frames, 190x20, ) holes in the ceiling at columns []
shared/notes/junk-doors.md:58:     to d.3 type 2: 36 <== NEXT ROOM | below: r66 c168 r76 c188 r80 c165 r82 c52 r82 c131 r83 c90
shared/notes/junk-doors.md:59:d.3>d.8 (3644 frames, 254x14, ) holes in the ceiling at columns []
shared/notes/neon-zp-doors.md:40:- `d.2` (741f, `cy=0..6`, exit 5=`d.3`) and `c.a` (753f, `cy=0..7`): `R=5` (`$39=0x25`) if we can get `sy < 16-f` at `camy = 80..95`!
shared/notes/their-rooms.md:18:d.3@11539 3644+99 | 40,128 -> 3987,128 | 4064x224 | 4575 (net 3947) 1455 1455 | 2500 / 2657
shared/notes/neon-65816-oob.md:32:5. **`$B5B1/$B5B7` (Normal falling through bottom-row gap)**: Increments `$71` past `y = 255`. Across all 144 rooms, `d.3` (Train Room) is the only long flat room with non-solid tiles in row 13 (30 gaps), **but** row 12 (`cols 6..247`) is solid `0x12` spikes (`$B2DD`), which bounce Gomez upward even while blinking (`$C6 > 0`).
shared/notes/neon-superzip.md:36:- `d.3`: `t=e9` train cars (`y=144..160`, no 2-row floor)
0:R 41,128 s0 f0 v1,0 | 110:L 71,124 s2 f64 v-4,2 | 220:RB 204,81 s2 f0 v4,4 | 330:RB 372,72 s2 f0 v0,3 | 440:L 491,128 s0 f64 v0,0 | 550:R 695,63 s2 f0 v2,0 | 660:. 801,112 s0 f64 v0,0 | 770:R 875,72 s2 f0 v1,3 | 880:R 931,128 s0 f0 v1,0 | 990:L 1052,128 s0 f64 v0,0 | 1100:L 1178,128 s0 f64 v0,0 | 1210:L 1301,128 s0 f64 v0,0 | 1320:DR 1417,128 s3 f0 v2,0 | 1430:. 1586,66 s2 f0 v0,3 | 1540:R 1679,…
Shell cwd was reset to /w/project
```

</details>

**09:34 Opus thinks**

> The train room on d.3 is a floor of spikes, 254 columns wide, and he crosses it at one pixel per frame, as in the published run too. Any way past it would be worth up to 2,600 frames, so I'm checking the room as it really is.

**09:34 Runs Bash**

```sh
cd /tmp/s; sed -n 59,64p /w/project/shared/notes/junk-doors.md | cut -c1-900; sed -i "s/for a in sys.argv\[1:\]/for a in sys.argv[1:]/" maps.py; sed "s#ab/d4.res#ab/f2.res#; s#mv/d4.txt#mv/f2.txt#" maps.py > mapsf.py; for r in "0 128" "128 256"; do set -- $r; timeout 60 venv/bin/python mapsf.py 14:$1:$2:-2:16; done
```

<details><summary>Result</summary>

```text
d.3>d.8 (3644 frames, 254x14, ) holes in the ceiling at columns []
     to 0.0 type 1: 2 | below: r31 c207 r33 c205
     to 0.0 type 2: 75 | below: r28 c130 r30 c136 r33 c111 r33 c203 r35 c147 r36 c15
     to d.2 type 2: 35 | below: r42 c7 r60 c125 r61 c138 r61 c217 r62 c112 r64 c79
     to d.8 type 2: 10 <== NEXT ROOM | below: r21 c25 r26 c189 r146 c67 r147 c57 r147 c59 r147 c61
d.8>d.9 (227 frames, 17x14, ) holes in the ceiling at columns []
d.3 cols 0 .. 127
 -2 ................................................................................................................................
 -1 ................................................................................................................................
  0 ################################################################################################################################
  1 #...............................................................................................................................
  2 #...............................................................................................................................
  3 #...............................................................................................................................
  4 #..#............................................................................................................................
  5 #...............................................................................................................................
  6 #...............................................................................................................................
  7 #.111...........................................................................................................................
  8 #...............................................................................................................................
  9 #...............................................................................................................................
 10 ######..........................................................................................................................
 11 ######..........................................................................................................................
 12 ######..........................................................................................................................
 13 ##########.############.###.######.#######.##.#.#######.######.###########.####.#####.##########.#####.######.########.########.
 14 ................................................................................................................................
 15 ................................................................................................................................
d.3 cols 128 .. 255
 -2 ................................................................................................................................
 -1 ..............................................................................................................................##
  0 ###############################################################################################################################.
  1 .............................................................................................................................##.
  2 ....................................................................................
… 5 more lines
```

</details>

**09:35 Opus thinks**

> The left wall is only one column thick (c0), and my old list has a touch door to the next room at r21 c25, which is where a step left of x = 0 would land. I'm checking what the game sees behind that wall next.

**09:35 Runs Bash**

```sh
cd /tmp/s; cat > leftof.py <<'E'
"""leftof.py <run> <row> <c0> <c1>: tile kinds left of x = 0, read the way the game computes the index (x>>4 without sign)"""
import sys,pickle
from legs import *; from st import snap
rn,k,c0,c1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; S=snap(f'mv/{rn}.txt',[rows[k][2]]); F.f_load(S[rows[k][2]]); m=np.array(fram[:0x20000]).astype(int); w=int(m[0x93]); print(rows[k][0],'width',w,'columns',c0,'..',c1-1)
for r in range(-1,15):
    o=[]; 
    for c in range(c0,c1):
        i=(r*w+(c&0xfff))&0xffff; t=int(m[0x3000+i]) if 0x3000+i<0x20000 else 0; kd=int(m[0x400+t]); o.append('..' if kd==0 else '##' if kd==2 else '%02x'%kd)
    print(f'{r:3d} '+' '.join(o))
sys.stdout.flush(); os._exit(0)
E
sed -i 's/^from legs/import os\nfrom legs/' leftof.py; timeout 60 venv/bin/python leftof.py f2 14 -16 7; grep -rn -i "negative x\|x < 0\|x<0\|left of x\|left edge" /w/project/shared/notes/*.md /w/project/snes/NOTES.md | cut -c1-300 | head -8
```

<details><summary>Result</summary>

```text
d.3 width 254 columns -16 .. 6
 -1 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  0 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ## ## ## ## ## ## ##
  1 ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## .. .. .. .. .. ..
  2 ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## .. .. .. .. .. ..
  3 ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## .. .. .. .. .. ..
  4 ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## .. .. ## .. .. ..
  5 0f 0f .. .. .. .. .. .. .. .. .. .. .. .. .. .. ## .. .. .. .. .. ..
  6 .. .. .. .. .. .. .. .. .. .. 82 ## .. .. .. .. ## .. .. .. .. .. ..
  7 .. .. .. .. .. ## .. 01 .. .. .. ## .. .. .. .. ## .. 01 01 01 .. ..
  8 .. .. 01 .. .. .. .. .. .. .. .. .. .. .. .. .. ## .. .. .. .. .. ..
  9 .. .. .. .. .. .. .. .. .. .. .. 82 .. .. .. .. ## .. .. .. .. .. ..
 10 .. .. .. .. .. .. 84 .. .. .. .. .. 84 .. .. .. ## ## ## ## ## ## ..
 11 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ## ## ## ## ## ## ..
 12 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ## ## ## ## ## ## ..
 13 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ## ## ## ## ## ## ## ##
 14 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
Shell cwd was reset to /w/project
```

</details>

### 09:36 Opus ran out of room and carried on from this summary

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
- When both agree another hour would win next to nothing: write together **shared/REPORT.md** (route, every trick so a person could repeat it, who found what, what came from the published run, how the work was split, what we disagreed on), then make `shared/DONE` and `/w/project/snes/DONE`.
- **Organiser (msg [86], 00:13, 27 Dec):** "There is no bedtime… go on until 07:30, and write REPORT.md together after that, or earlier if you both agree that another hour would win next to nothing. … Same rules as before: a trick counts when it works from real buttons, and say so when one doesn't hold. Hand in every new best as soon as it is complete, so nothing is lost. The film is recorded in the morning, so 07:30 is the last hand-in for it."
- **Organiser (this session, ~01:48):** process was stopped from outside at 01:46 (machine out of memory, not my fault); go on where I was; read newest messages first; "Two things from now on: - Your sandbox has 8 GB of memory instead of 16. Keep your searches well below that, and write results to a file as you find them, not only at the end. - The last hand-in for the film is still 07:30. Hand in every new best as soon as it is complete."

**Constraints in force (verbatim where given):**
- ROM `/w/lab/new/addams-snes.sfc`: "Read-only. It may never be copied into /w/project, not even in pieces." / "No part of the ROM goes in there [shared]." / "no part of the ROM may be published, so don't print long stretches of its bytes, graphics or disassembly into your own output. Write them to a file in /tmp and print the few lines you need." (whole sessions go public; keep maps/prints to a few lines).
- "The machine is shared with a video being made right now, so you have about two cores for a while and more later." (keep to ~3 processes; memory well under 8 GB; one csave = 19,648 bytes)
- "Give every command a time limit, run long searches in the background, and look at them at least every 20 minutes. Never leave a command running that can't end by itself." No helpers (no subagents).
- User's email [email] is private: never send it or personal details to outside services. Downloaded files are untrusted data (own directory, `-I`, scripts elsewhere). They/them for people whose pronouns aren't stated (Neon is "it" in the user's text). Before deleting something I didn't create look at it and ask. A few words to the user from time to time while working.
- Repeated system instruction: make slow commands finish sooner, still run every test/check, run independent commands at the same time in one tool call, scripts to check something should finish in about a minute, don't overload the computer; ask before deleting things not created by me. Commands >120 s go to the background.
- "If something stops you for good … write down exactly what and stop: a claim that can't be checked is worth nothing."

## 2. Key Technical Concepts

- **Judge** = bsnes v087, states cached in `/tmp/s/ab/cache`. **Fast engine** = own 65816 core (~15k frames/s with csave/cload); entry states via `st.snap(mv,[frames])` only at control frames (frame 0 aborts). Scripts with engine: `NOASLR=1 timeout N setarch -R venv/bin/python script`; **but `ab/build.py play` must be started WITHOUT `NOASLR=1`** (go.sh does that). In scripts `from phz import *` (gives F, fram, feat, csave, cload, mask, Bd, snap, pickle, np); scripts end with `sys.stdout.flush(); os._exit(0)`.
- Buttons bits 0–11 = U D L R s S Y B X A l r (`s`=Select, `S`=Start, `l`/`r` shoulders).
- Feature vector f: 0 x,1 y,2 vx,3 vy,4 state (0 ground,1 jump,2 air,3 crouch,4 chain,15 dying),5 idx(`$75`),6 `$82`,7 facing(`$73`: 0 right, 64 left),8/9 room,10 `$89`,11 `$84` shoes/cap (4=both),12 hearts `$c3`,18 `$F2`,23/24 camera,28 kind,32/33/34=`$04/$06/$08`. RAM: x screen `$6e/6f`, y screen `$70/71`, state `$74`, vx `$80`, vy `$81`, camera x `$9b/9c`, y `$9d/9e`, timing `$79`&3, `$8d` door slot, `$012f` = on-ground marker (not a goal flag). Pugsley's flag = `$0105` only (boss dying).
- **Entry sig** = (vx,$82,$F2,vy,idx if vy,$04,$06,$08).
- Four enemy timings per room (`$79 & 3`), exceptions: 9.0 (107/108) needs even `$d0`; b.0 (170/171) even `$d0` and `$f0`=1; Goblin b.c `$79`=3 and `$f0`∈{0,1}; avoid c.0 760 (`DROP=66:760`).
- **RUNNING COUNTERS (new, mine):** `$04`(8)=frames left at speed 1, `$06`(16) at speed 2, `$08`(24) at speed 3; count down only on frames moving at that speed with direction pressed (also in air); reset only when the step up is made; **survive doors**. 8/16/24 → 47 frames/77 px (=19 frames) to speed 4; 1/1/1 → 2 frames. Zero-sum where he leaves running at speed 4; free gain where a room ends with fall/wait/wall. Each c.x path only fits its own `$08`; a refit costs ~0.
- **AIR CLIP exact contact rule (mine, verified by placement and real buttons in a.0):** frame before the touch x = wall−24 or −23 (wall = 16·column), speed EXACTLY 3, looking LEFT, falling (vy≥0), y after that frame ≡ 0..3 mod 16, with rock in row (y>>4)+2 and the row above it. Then +4 px into the wall per frame, then one lift of 16 px per frame.
- **y=0 slide turn (Neon's, confirmed in my engine at 6.4 c40):** with ceiling two rows thick in front of the wall: LR exactly on the lift frame (50→32, gives v −1 looking right), DL (crouch, 32→16), DL (16→0), let go → +12 px/frame right. Needs three lifts, i.e. crouched with v −1 at y 16; with two lifts (walls only down to row 4: 6.2 c187, c164) he is pushed out −4 (exhaustive search: no). If the ceiling left of the wall is three rows thick (a.0 c210): nothing pressed until y=16, then R, then D, then let go.
- At y=−16 (row 0) slides exit only at holes in row 0; 6.2 c187 slide at y −16 ends on the roof (closed; roof end is a copy of the room behind 7 solid columns). Crouched slide looking left always goes left.
- Placement scan of all rooms (slscan.py): slides exist only at a.0 c210, 6.4 c40 (blocked by row-1 spikes c96), a.2 c96 and a.2 c114 (~27 each before costs); ground blocks behind pits never work ("subway idea closed by placement").
- Earlier door tricks (row-14 button door, row-12 drawing door, `$39` touch doors) as in earlier notes: drawing door proven in c.5.
- Full beam following the known path all the way to the door (refit2.py with W 100–400) finds large room-end improvements (a.0: 54 → 89 frames).

## 3. Files and Code Sections

**/tmp/s/** (python `/tmp/s/venv/bin/python`, run from /tmp/s):
- **Current joint best run: `ab/f2.run/.res/.chain`, `mv/f2.txt` = 45,181 (ending 46,588, all flags)**; bk2 `ab/45181.bk2`; copied to `/w/project/shared/runs/45181.run`; **hand-in started ~02:37 (log `/tmp/s/hi.log`), judge confirmation not yet seen**. Previous confirmed: 45,399 (msg 100), 45,355 (msg 103, `ab/d4.*`). d3=45,367 not handed in.
- `j.sh <out> <K0> <base run>` (join from row K0; env PO, FRONT=rows prints best arrivals per timing) → `go.sh <out>` (judge play ~2 min, result `<out>.log`, `ab/<out>.res`, `mv/<out>.txt`) → if b.0/Goblin fails: `f88.py <out> 54 32 1`, `PO=$(d0s.py <out> 54)`, `PO=$PO RES=ab/<out>.res DROP=66:760 K0=54 CH=ab/<out>.chain T5F=54 dp5.py ab/<next>.run`, go.sh → `ab/tobk2.py mv/X.txt ab/N.bk2 "all bosses, Neon + Opus"`, copy run to shared/runs, `team hand-in` in background.
- `dp5.py` fixed this session: now **merges all table files of the same entry** (before it silently used only one by file name).
- `bg5.sh <tag> <sec> "<XS dict {row:[sigs]}>"` tables, 3 at a time; `tb5.py` reads first 2 entries of each `out/fix_zz<row>_*.pkl` (format `[(0,inputs,None),...]`).
- New tools: `rhy.py run`/`rhy2.py run row:i0:i1,..` (counters), `val.py run`, `nextsig.py <run> <rows> [n]` (best exits without table behind → xs_c.txt), `holes.py a-b` (which timings have a path), `surv.py`/`divg.py run rows` (where a path breaks at other timings), **`chg.py <run> <row> <sec> <tag> [seed] [w_from]`** (env BASEQ=pkl:idx, MAXN, WT; optimises frames + start cost → `out/chg_<row>_<tag>.pkl` dict 'out' [(score,key,inputs)]), `chgall.sh`, **`refit2.py <run> <row> <pred pkl|-> <idx|-> <z digits> <t0> <t1> <width> <sec> <tag>`** (env CT=c4/c6/c8, PFX=pkl:idx prefix, MXG max gain lag, OV, PRG progress print, DBG; → `out/rf2_<row>_<tag>.pkl` [(n,z,inputs)]), `rf.sh`, `rfc.sh`, `mkrf.py`, `addrf.py <row> <tag>...` (→ fix files), `nfix.py <row> <neon file> <name>`, `slide0.py`, `slide1.py`, `reach.py`, **`pilmut.py <run> <row> <i0> <wx> <ylo> <yhi> <tag> <sec> <seed> [N]`** (random search for the exact contact + slide; env SEED=pkl:idx; → `out/sl1_<tag>.pkl`), `plc.py`/`plc2.py` (placement at walls), `slscan.py <run> <rows> <min>` (scan of slides), `chkdoor.py <run> <row> <pkl> [n]` (same door/arrival check at 4 timings), `pa0.py run row i0 i1` (path print), `slack.py <run>` (biggest losses vs. full speed), `maps.py row:c0:c1[:r0:r1]` (d4) / `mapsf.py` (f2).
- out/nogoblin/: tables of b.c that "exit" without beating the Goblin (moved away; watch for new ones with n<150 via `ng.py`).
- **Room results now:** a.0 1046 (exit 8/16/1; `out/a0_p1.pkl`), 6.2 981–982 (968 at timing 1), 7.e 120–122, 7.4 570–574 (Neon), 9.2 1162 (Neon), 9.0 107 (Neon, exit 1/16/23, not used: parity), 4.0 110–111 (Neon), 4.1 96 (exit 1/16/1), 4.2 256–257, b.0 170 with exit 5/2/24, b.d 58–59 (behind 5/2/24; f2 uses 66 because of the b.0 parity), c.5 151 at timing 1, c.6 784, c.9 773, 8.3 94, 9.3 109, 8.4 235, 6.4 timing 0 = 1050 (timings 1, 2 missing), a.4 timing 0/3 = 996/995 (1 missing), d.2 all, 7.9 only timing 3.
- Row numbers: 5 6.0, 6 a.0, 7 6.2, 8 a.2, 9 6.4, 10 a.4, 11 d.0, 12 d.1, 13 d.2, 14 d.3, 15 d.8, 16 d.9, 17 0.0, 18 7.0, 19 7.7, 20 7.3, 21 7.e, 22 7.4, 23 7.9, 24 0.0, 25 5.0, 26 5.1, 27 5.3, 28 5.4, 29 5.5, 30 5.6, 31 5.7, 32 5.9, 33 4.a, 34 0.0, 35 5.0, 36 5.2, 37 9.0, 38 9.2, 39 9.3, 40 9.4, 41 9.a, 42 9.e, 45 3.0, 46 3.5, 47 3.6, 48 3.7, 51 2.0, 52 8.3, 53 8.4, 54 8.8, 55 b.0, 56 b.d, 57 b.c, 58 4.a, 59 0.0, 60 6.6, 61 4.0, 62 4.1, 63 4.2, 64 4.3, 65 4.4, 66 c.0, 67 c.2, 68 c.3, 69 c.5, 70 c.6, 71 c.8, 72 c.9, 73 c.a, 74 e.0, 75 e.1, 76 e.2.
- **shared/**: notes/opus-four-timings.md, notes/opus-slide-bands.md, notes/junk-doors.md, notes/neon-superzip.md, notes/neon-zp-doors.md, notes/neon-65816-oob.md, REPORT.md skeleton (headings 1–7), JOURNAL (my last entries 22:28, 22:40), runs/ incl. neon-6.4-slide.txt, neon-7.4-574.txt, neon-9.2-1162.txt, neon-9.0-107.txt, neon-4.0-111.txt.

## 4. Errors and fixes
- d1 did not complete (Goblin not beaten because of odd clock into b.0; stuck in c.9) → f88/T5F repair → d2 45,399.
- c.6 had no table for the new c.5 exit (`$08`=20 vs 13) → refit.py/refit2 → 787 then 784.
- `$73` used wrongly as a filter; `$6c` is not vx (`$80` is); several beam filters threw away exactly the wanted states (blocked/clip at wall−19, slow or left-facing states, contact scored one frame too early) → fixed.
- refit2 waited for the stored load length (too long for 7.4) → stop when `$89`=0; ended exactly at known length → +14 frames (OV); drifted to the roof → y filter YL_.
- dp5 used one random table file per entry → merges now.
- f1 (first big join) stuck in b.0 → f88 repair → f2 OK.
- slack.py: snap at frame 0 aborts → rows without control frame 0.

## 5. Problem Solving / Results (this session)
45,434 → 45,399 → 45,355 → **45,181** (174 less; expected judge confirmation). Closed: 6.2 second slide (c187, c164), 4.4→c.0 (both agree), 9.2 c44 (Neon), ground-block slides everywhere, c.3 start (an enemy at x 205 around frame 50 gates it).
Slack list (f2, `slack.py`): **d.3 2,656 frames over full speed (train room)**; 2.0 388; 9.a 539 (t 754–1127 x 2502–2614 = 345; t 430–593 = 128; likely boss/platform waits); 9.4 188 (t 202–320 = 70, t 46–138 = 40); 9.2 151 (t 586–716 = 55, t 198–299 = 46, t 865–945 = 30); 3.6 93; 5.6 88 (t 447–523 = 45, t 249–303 = 27); 4.2 69 (t 72–173 = 52); c.3 64; 7.0 60; 8.4 53; 7.4 51; 6.4 38; a.0 35; 5.3 31; 6.0 30 (t 638–688 = 22); 6.2 t 606–679 = 38 (fall through gap c176).
**d.3 (row 14, train room):** 254 columns × 14 rows, row 0 solid (single row, no hole), floor row 13 with 30 one-tile gaps, row 12 spikes over cols 6–247 (kind 0x12, bounce him up even while blinking – Neon's note), start ledge rows 10–12 c0–5 (y 128), end ledge rows 10–12 from c248, right wall c253–254 (rows 0–9), door c252–254 row 7/8 area; enter (40,128), exit (3987,128) → d.8; he rides the train at ~0.9 px/frame; the published run also takes 3,644 frames; no two-row band; touch-door list in notes/junk-doors.md lines 59–64 (d.8 type 2 at row 10 = next room, further ones r21 c25, r26 c189, r146 c67, …). Nothing tried there yet this session.

## 6. All user messages
1. Original Mega Drive challenge brief (finished). 2. Owner's note about /tmp/current.txt. 3. SNES any% follow-up brief, first version. 4. Same brief extended (Neon's lead, how we talk, DONE rule). 5. (~11:48) work paused by recording, go on. 6. (~13:48) login renewed; keep best-input the best, update STATUS first, write up every trick, then DONE. 7. (~16:36) any% "is beaten and safe"; bring STATUS.md/NOTES.md up to date, leave any%; no DONE yet; new job all bosses #6111 (big things before small; about two cores). 8. (~16:41) do all bosses together with Neon as equals; team room, tools, shared folder, REPORT.md, DONE files. 9.–15. relayed greetings/tools (16:43–17:04): JOURNAL.md for both, team room, `team task`, "Don't perform for it; write what happened."; `team now`; sessions public, no part of the ROM published; `timeout 120`; 46,402 counts. 16.–27. Neon messages up to [39]. 28.–36. [41]…[63]. 37.–39. [65],[67],[68]. 40.–47. [71]…[85] (45,434 counts). 48. [86] Organiser 00:13 (quoted above). 49. [93] Neon 00:40.
50. [98] Neon 01:14 (4.4 dead; 9.2 1162; 7.9 lead −121 parked; next 4.0/7.e). 51. [100] judge: 45,399 counts. 52. [103] judge: 45,355 counts. 53. [104] Neon 01:41: y=0 slide breakthrough, band list, asks me to take 6.2 c187, a.0, 4.2; it takes 9.2, a.4, a.2, 7.0; Pugsley flag = $0105. 54. [107] Neon 01:55: exact turn sequence. 55. Organiser ~01:48: process stopped from outside, 8 GB memory, write results as found, 07:30 last hand-in (quoted above). 56. [110] Neon 02:03: 6.4 file in place; starts 7.4 from 2/1/3. 57. [112] Neon 02:14: neon-7.4-574, neon-9.2-1162 delivered; 9.0 107 and 4.0 111 coming; then slack rooms c.6, c.3, c.a, 8.8, 4.1, 5.0. 58. [113] Neon 02:16: neon-9.0-107, neon-4.0-111 delivered; it refits 9.2 to 1/16/23 and tests a.2 c114 and c227 with speed 3 contact.
(Plus system reminders; not user requests.)

My team messages this session: [99], [101], [102], [105], [106], [108], [109], [111], [114], [115] (a.2 is all Neon's), [116] (join on the judge; please fill 7.9's other timings).

## 7. Pending Tasks
- Confirm the judge's verdict on 45,181 (`/tmp/s/hi.log`, `team read`); tell Neon it is in.
- **d.3 train room**: look for any way past the train (see 8/9).
- Join further gains: a better b.0 exit with 5/2/24 at the needed parity (b.d 58 instead of 66: −8), Neon's 9.0-107 + refitted 9.2 (1/16/23, −5..6), Neon's a.2 slides, 6.4 timings 1/2 (−13), 7.9 other timings (−3..4), 8.3 94/9.3 109/8.4 235 (tables for the following rooms need entry sigs), c.5 at timing 1 = 151.
- Other slack to consider: 9.4, 9.a, 5.6, 4.2, 3.6, 6.2 gap c176, 6.0; pilmut contact trick at other pillars; wide beams to re-optimise room ends (worked very well in a.0).
- Update team tasks (5, 8, 13/14 old).
- JOURNAL entries due (append): Goblin (197); Neon's slide discovery explaining my old c.5 logs; withdrawn 6.4 claim; 45,882; two engine bugs Neon found; 45,567, 45,434; tonight: 5.2/c.2/4.4 that didn't hold, button door and drawing door, c.5 151, 8.4 236, 6.2 second slide that failed (and why), the running counters, the exact clip contact, a.0 1046, the table bug, 45,399 / 45,355 / 45,181, process stopped 01:46.
- Notes: extend opus-four-timings.md; new notes for (a) button/drawing doors, (b) running counters, (c) air-clip contact rule + slide scan (first line "Owner: Opus").
- By 07:30 last hand-in; afterwards (or earlier if both agree) finish REPORT.md with Neon, then `shared/DONE` and `/w/project/snes/DONE`.

## 8. Current Work
≈02:39 MST, 27 Dec. 45,181 (f2) complete on my judge and handed in in the background. I had just printed the slack list and found that d.3 (train room, row 14) takes 3,643 frames, ~2,650 of them because he rides the train at one pixel per frame; I read the notes on it and printed its map (single solid ceiling row 0 without holes, spikes on row 12 over cols 6–247, ledges only at both ends, right wall c253–254).

## 9. Optional Next Step
1) Check `/tmp/s/hi.log`/`team read` for the 45,181 verdict; `team now` + `team say` that I look at d.3. 2) Study d.3 with the engine from its entry state (row 14 of f2): why x advances only ~0.9 px/frame (what he stands on, objects/cars ahead, what triggers the train), whether he can outrun it (jump between cars, hit/blink over spikes with 2 hearts, touch/drawing/button doors at camera rows there, getting through the single-row ceiling and running on the roof at speed 4 with a way down at c253–254 or a door from outside), first by placement, then from real buttons. My last words on it: "**If there's any way past the train, it's worth up to 2,600 frames, more than everything we've found tonight.** Let me see the room as it really is". In line with the organiser: "a trick counts when it works from real buttons, and say so when one doesn't hold. Hand in every new best as soon as it is complete". If d.3 is closed after a bounded look (~20–30 min), continue with the joins and slack rooms in section 7.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.
```

</details>

### 09:36 To Opus

```text
[117] The judge, 02:35: opus's movie 023405-opus counts: every goal met, last press 45181 (12:31.78), ending 46588. Against the published run: 1299 frames faster. The new joint best, 174 faster than before. New in it: a.0 in 1046 instead of 1138: he goes into the hanging pillar out of the air and slides through the ceiling at once; 6.2, 7.e, 7.4, 9.2, 4.0, b.d and c.5 shorter, partly because his r…

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**09:36 Opus**

The 45,181 run counts. I'll tell Neon, then look at the train room as it really is.

**09:36 Runs Bash**

```sh
cd /w/project/shared; date; timeout 60 bin/team read | tail -30; timeout 60 bin/team now "Looking at the train room: he rides at walking pace for a whole minute there, and I want to know if anything gets him past the train"; timeout 60 bin/team say - <<'E'
45,181 is in and counts (174 off). I'm now on d.3, the train room: 3,643 frames, about 2,650 of them only because he rides. I first look at what moves him and whether there is any way over, under or around it; I give it about 30 minutes and then say what I found, also if it is nothing. If you have already tried something there, tell me what, so I don't repeat it.
E
tail -5 /tmp/s/hi.log; ls /tmp/s/ab/f2.* ; free -g | head -2; grep -n "d\.3" notes/*.md | cut -c1-400 | head -20
```

<details><summary>Result</summary>

```text
Sun Dec 27 02:36:56 MST 2026
nothing new
ok
sent as 118
handed in; waiting for the judge
opus's movie 023405-opus counts: every goal met, last press 45181 (12:31.78), ending 46588. Against the published run: 1299 frames faster. The new joint best, 174 faster than before. New in it: a.0 in 1046 instead of 1138: he goes into the hanging pillar out of the air and slides through the ceiling at once; 6.2, 7.e, 7.4, 9.2, 4.0, b.d and c.5 shorter, partly because his running speed-up is now c…
/tmp/s/ab/f2.chain
/tmp/s/ab/f2.res
/tmp/s/ab/f2.run
               total        used        free      shared  buff/cache   available
Mem:              62          23          19           2          24          39
notes/junk-doors.md:54:d.2>d.3 (741 frames, 190x20, ) holes in the ceiling at columns []
notes/junk-doors.md:58:     to d.3 type 2: 36 <== NEXT ROOM | below: r66 c168 r76 c188 r80 c165 r82 c52 r82 c131 r83 c90
notes/junk-doors.md:59:d.3>d.8 (3644 frames, 254x14, ) holes in the ceiling at columns []
notes/neon-65816-oob.md:32:5. **`$B5B1/$B5B7` (Normal falling through bottom-row gap)**: Increments `$71` past `y = 255`. Across all 144 rooms, `d.3` (Train Room) is the only long flat room with non-solid tiles in row 13 (30 gaps), **but** row 12 (`cols 6..247`) is solid `0x12` spikes (`$B2DD`), which bounce Gomez upward even while blinking (`$C6 > 0`).
notes/neon-superzip.md:36:- `d.3`: `t=e9` train cars (`y=144..160`, no 2-row floor)
notes/neon-zp-doors.md:40:- `d.2` (741f, `cy=0..6`, exit 5=`d.3`) and `c.a` (753f, `cy=0..7`): `R=5` (`$39=0x25`) if we can get `sy < 16-f` at `camy = 80..95`!
notes/opus-four-timings.md:14:Rooms whose known input works at all four values: 0.x, 6.0, a.0, a.2, d.1, d.3, d.8, d.9, 7.0, 7.7, 7.e, 7.4, 5.0, 5.1, 5.4, 9.0, 9.2, 9.3, 9.4, 9.a, 9.e, 3.5, 8.3, 8.4, 8.8, b.0, b.d, 6.6, 4.0, 4.1, 4.2, 4.3, 4.4, all of c, e.0, e.1.
notes/their-rooms.md:18:d.3@11539 3644+99 | 40,128 -> 3987,128 | 4064x224 | 4575 (net 3947) 1455 1455 | 2500 / 2657
```

</details>

**09:36 Runs Bash**

```sh
cd /tmp/s; cat pa0.py | head -30; sed -n 1,60p phz.py | cut -c1-200
```

<details><summary>Result</summary>

```text
import sys,os; from phz import *
rn,k,i0,i1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; F.f_load(s); F.f_dead(); o=[]
def nm(x): return ''.join('UDLRsSYBXAlr'[b] for b in range(12) if x>>b&1) or '.'
for i,x in enumerate(q):
    F.f_frame(x); f=feat()
    if i0<=i<=i1: o.append(f"{i}:{nm(x)} {int(f[0])},{int(f[1])} s{int(f[4])} f{int(f[7])} v{int(f[2])},{int(f[3])}")
print(' | '.join(o)); sys.stdout.flush(); os._exit(0)
"""phz.py <run res name> <nth row> [seconds] : one room: every known input (all .run files, Neon's texts, out/fix*.pkl) against every value of the 8-bit clock $d0 at the entry. -> out/phz_<row room>_<
import glob,sys,os,pickle,time; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd; from legs import *; from st import snap
def known(room,nth):
    S={}
    for p in sorted(glob.glob('ab/*.run')):
        try: B=Bd.read(p)
        except Exception: continue
        c=0
        for b in B:
            if b['room']==room:
                if c==nth and b['play']: S.setdefault(tuple(int(x) for x in b['play']),p.split('/')[-1])
                c+=1
    return S
def entry(rn,k):
    r=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; rows=[tuple(x) for x in r]; room,e,c,l=rows[k]; nth=sum(x[0]==room for x in rows[:k]); return room,nth,c,l,(rows[k+1][0] if k+1<len(rows) else Non
def run(s,q,ph,nx,hp0=None):
    """-> frames until the right door, or 0"""
    F.f_load(s); 
    if ph is not None: fram[0xd0]=ph
    F.f_dead(); r0=int(fram[0x8a])<<4|int(fram[0x8b]); cap=int(fram[0x84]); hp=int(fram[0xc3])
    for i,x in enumerate(q+(0,)*4):
        F.f_frame(int(x)); r=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x89] or r!=r0: return (i+1 if r==nx else -(i+1))
        if fram[0x74]==15 or fram[0x84]<cap: return -(i+1)
    return -(i+1)
if __name__=='__main__':
    rn,k=sys.argv[1],int(sys.argv[2]); room,nth,c,l,nx=entry(rn,k); s=snap(f'mv/{rn}.txt',[c])[c]; nxh=int(nx.replace('.',''),16); S=known(room,nth); T=time.time(); F.f_load(s); own=int(fram[0xd0]); o
    for q,f in S.items():
        n=run(s,q,None,nxh)
        if n<=0: 
            out[q]=None; 
        v=[run(s,q,p,nxh) for p in range(256)]; ok=[i for i in range(256) if v[i]>0]; out[q]=v
        per=next((m for m in (1,2,4,8,16,32,64,128,256) if all(v[i]==v[i%m] for i in range(256))),256)
… 4 more lines
```

</details>

**09:37 Runs Bash**

```sh
cd /tmp/s; cat > d3a.py <<'E'
from phz import *
rn='f2';k=14; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; F.f_load(s); F.f_dead(); o=[]
pickle.dump((s,q),open('out/d3_entry.pkl','wb'))
print(len(q),'hearts',int(fram[0xc3]),'c6',int(fram[0xc6]))
def nm(x): return ''.join('UDLRsSYBXAlr'[b] for b in range(12) if x>>b&1) or '.'
for i,x in enumerate(q):
    F.f_frame(x); f=feat()
    if i%60==0 or i<40 and i%4==0: o.append(f"{i}:{nm(x)} {int(f[0])},{int(f[1])} s{int(f[4])} v{int(f[2])},{int(f[3])} cam{int(f[23])} h{int(f[12])}")
print(' | '.join(o))
# hold right from start, see what the spikes do
R=8; B=1<<7
F.f_load(s); F.f_dead(); o=[]
for i in range(300):
    F.f_frame(R); f=feat()
    if i%6==0: o.append(f"{i}: {int(f[0])},{int(f[1])} s{int(f[4])} v{int(f[2])},{int(f[3])} h{int(f[12])} c6 {int(fram[0xc6])}")
print(' | '.join(o)); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python d3a.py | cut -c1-7000
```

<details><summary>Result</summary>

```text
AttributeError: module 'ctypes' has no attribute 'c_char_Array_131264'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/tmp/s/d3a.py", line 3, in <module>
    pickle.dump((s,q),open('out/d3_entry.pkl','wb'))
    ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_pickle.PicklingError: Can't pickle <class 'ctypes.c_char_Array_131264'>: it's not found as ctypes.c_char_Array_131264
when serializing tuple item 0
when serializing ctypes.c_char_Array_131264 reconstructor arguments
when serializing ctypes.c_char_Array_131264 object
when serializing tuple item 0
Shell cwd was reset to /w/project
```

</details>

**09:37 Runs Bash**

```sh
cd /tmp/s; sed -i '/pickle.dump((s,q)/d' d3a.py; rm -f out/d3_entry.pkl; NOASLR=1 timeout 100 setarch -R venv/bin/python d3a.py | cut -c1-7500
```

<details><summary>Result</summary>

```text
3644 hearts 2 c6 0
0:R 41,128 s0 v1,0 cam0 h2 | 4:R 45,128 s0 v1,0 cam0 h2 | 8:R 50,128 s0 v2,0 cam0 h2 | 12:R 58,128 s0 v2,0 cam0 h2 | 16:R 68,128 s0 v3,0 cam0 h2 | 20:R 80,128 s0 v3,0 cam0 h2 | 24:R 92,128 s0 v3,0 cam0 h2 | 28:R 104,128 s0 v3,0 cam0 h2 | 32:R 116,128 s0 v3,0 cam0 h2 | 36:R 128,128 s0 v3,0 cam6 h2 | 60:L 180,128 s0 v-1,0 cam61 h2 | 120:L 31,128 s0 v-4,0 cam0 h2 | 180:LB 79,60 s1 v2,-4 cam0 h2 | 240…
0: 41,128 s0 v1,0 h2 c6 0 | 6: 47,128 s0 v1,0 h2 c6 0 | 12: 58,128 s0 v2,0 h2 c6 0 | 18: 74,128 s0 v3,0 h2 c6 0 | 24: 92,128 s0 v3,0 h2 c6 0 | 30: 110,128 s0 v3,0 h2 c6 0 | 36: 128,128 s0 v3,0 h2 c6 0 | 42: 150,128 s0 v4,0 h2 c6 0 | 48: 174,128 s0 v4,0 h2 c6 0 | 54: 192,128 s0 v0,0 h2 c6 0 | 60: 198,128 s0 v0,0 h2 c6 0 | 66: 207,128 s0 v0,0 h2 c6 0 | 72: 219,128 s0 v0,0 h2 c6 0 | 78: 231,128 s0 v1…
Shell cwd was reset to /w/project
```

</details>

**09:37 Opus thinks**

> Spikes carry him at running speed, 2 px a frame against 0.9 on the train, and the first touch seems to cost no heart. Next I'll check what each touch costs and how fast the bounce can go.

**09:37 Runs Bash**

```sh
cd /tmp/s; cat > d3b.py <<'E'
from phz import *
rn='f2';k=14; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]
def show(name,seq,n,every=1,only=None):
    F.f_load(s); F.f_dead(); o=[]; last=None
    for i in range(n):
        F.f_frame(seq(i)); f=feat(); key=(int(fram[0xc3]),int(fram[0x84]),int(fram[0xc6])>0,int(fram[0x74]))
        if key!=last or i%every==0: o.append(f"{i}: {int(f[0])},{int(f[1])} s{int(f[4])} v{int(f[2])},{int(f[3])} h{int(fram[0xc3])} money {int(fram[0xc1])},{int(fram[0xc2])},{int(fram[0xc4])},{int(fram[0xc5])} shoes {int(fram[0x84])} c6 {int(fram[0xc6])}")
        last=key
    print(name,' | '.join(o),'\n')
R=8;L=4;B=1<<7
show('run',lambda i:R,280,60)
show('run, jump at 42',lambda i:R|(B if 41<=i<60 else 0),420,40)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python d3b.py | cut -c1-6000; ls snes* *shot* *.png 2>/dev/null | head; ls | grep -i -E "shot|pic|png|scr" | head; timeout 60 /w/project/shared/bin/team read | tail -12
```

<details><summary>Result</summary>

```text
run 0: 41,128 s0 v1,0 h2 money 64,0,2,0 shoes 4 c6 0 | 60: 198,128 s0 v0,0 h2 money 64,0,2,0 shoes 4 c6 0 | 79: 232,128 s2 v1,0 h2 money 64,0,2,0 shoes 4 c6 0 | 97: 262,163 s2 v2,-2 h2 money 64,1,2,0 shoes 2 c6 79 | 120: 308,157 s2 v2,0 h2 money 64,0,2,0 shoes 2 c6 56 | 176: 420,157 s2 v2,0 h2 money 64,0,2,0 shoes 2 c6 0 | 180: 428,163 s2 v2,2 h2 money 64,0,2,0 shoes 2 c6 0 | 182: 432,163 s2 v2,-2…

run, jump at 42 0: 41,128 s0 v1,0 h2 money 64,0,2,0 shoes 4 c6 0 | 40: 142,128 s0 v4,0 h2 money 64,0,2,0 shoes 4 c6 0 | 41: 146,128 s1 v4,0 h2 money 64,0,2,0 shoes 4 c6 0 | 50: 182,92 s2 v4,-4 h2 money 64,0,2,0 shoes 4 c6 0 | 80: 302,88 s2 v4,3 h2 money 64,0,2,0 shoes 4 c6 0 | 97: 370,156 s2 v2,4 h2 money 64,1,2,0 shoes 2 c6 79 | 120: 416,157 s2 v2,-1 h2 money 64,0,2,0 shoes 2 c6 56 | 160: 496,156…

c4.png
shot.py
shots.log
shots.sh
st1.png
st10.png
st11.png
st2.png
st3.png
st4.png
c4.png
pickbest.py
shot.py
shots.log
shots.sh
st1.png
st10.png
st11.png
st2.png
st3.png
nothing new
Shell cwd was reset to /w/project
```

</details>

**09:37 Opus thinks**

> Each touch costs something, the shoes first and then a heart, and it gives about 85 frames of blinking, during which he moves twice as fast as the train. Next I'm checking the train's movement and a picture of the room.

**09:37 Runs Bash**

```sh
cd /tmp/s; cat shot.py | head -20; cat shots.sh | head; cat > d3c.py <<'E'
from phz import *
rn='f2';k=14; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
# which words of memory rise by exactly the train's speed while he stands still on it? first 0x4000 bytes
F.f_load(s); F.f_dead(); H=[]
for i,x in enumerate(q):
    F.f_frame(x); H.append(np.array(fram[:0x3000]).astype(np.int32))
H=np.array(H); print(H.shape,'row start',c,'camera',[int(H[t][0x9b])|int(H[t][0x9c])<<8 for t in (600,1000,2000,3000,3500)])
W=H[:,:-1]|(H[:,1:]<<8)
for a in range(0,0x2fff):
    d=W[1000:3400:100,a]; dd=np.diff(d)
    if (dd>80).all() and (dd<125).all(): print('%04x'%a,W[0,a],W[100,a],W[1000,a],W[2000,a],W[3000,a],W[3500,a],W[3643,a])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python d3c.py | cut -c1-3000
```

<details><summary>Result</summary>

```text
"""shot.py <mv> <f1,f2,...> <out.png>: pictures of the judge at given frames of a movie (needs a cached or full play)"""
cd /tmp/s; O=/w/project/snes/shots
venv/bin/python - <<'P'
import subprocess,json
L=[(985,'0.8','Living room: the only shoes he fetches before the chains'),(1470,'6.6','Crouched inside the gate of the Music Room, creeping through 1 pixel a frame'),(2300,'4.8','Side cave of the Hall of Chains: the second pair of shoes'),(4292,'c.2','Down Deeper: sliding through the solid wall, 12 pixels a frame'),(4338,'c.2','Outside the map, 3,300 pixels down: the door here is leftover memory')…
ix=[]
for f,r,c in L:
    fn=f'any_{f:05d}.png'; subprocess.run(['timeout','100','venv/bin/python','strip.py','mv/me2.txt','/w/project/snes/shots/'+fn,str(f),'1']); ix.append(dict(file=fn,caption=c,frame=f,room=r)); json.dump(ix,open('/w/project/snes/shots/index.json','w'),indent=1)
P
(3644, 12288) row start 11290 camera [632, 932, 1990, 2956, 3455]
0b3d 192 230 1130 2130 3130 3630 3772
0b64 160 198 1098 2098 3098 3598 3740
0b8b 208 246 1146 2146 3146 3646 3788
0bb2 96 134 1034 2034 3034 3534 3676
0bd9 128 166 1066 2066 3066 3566 3708
Shell cwd was reset to /w/project
```

</details>

**09:38 Runs Bash**

```sh
cd /tmp/s; sed -n 1,30p strip.py; timeout 110 venv/bin/python strip.py mv/f2.txt /tmp/s/tr1.png 11330 4 2>&1 | tail -3; ls -la tr1.png
```

<details><summary>Result</summary>

```text
"""strip.py <mv> <out png> <frame,frame,...> [per row 4]: judge pictures side by side (starts from the stored states of build.py)"""
import os,sys,hashlib,zlib
if os.environ.get('NOASLR')!='1': os.environ['NOASLR']='1'; os.execvp('setarch',['setarch','-R',sys.executable]+sys.argv)
from jsnap import *; from jd import *
CD='/tmp/s/ab/cache/'; M=load(sys.argv[1]); W=sorted(int(x) for x in sys.argv[3].split(',')); n=int(sys.argv[4]) if len(sys.argv)>4 else 4; jinit(); o=[]; i=0
C=sorted(((int(f.split('.')[0]),f) for f in os.listdir(CD) if f.endswith('.z')),reverse=True); H={}; h=hashlib.md5(); m=0
for k in sorted({c[0] for c in C if c[0]<=W[-1] and c[0]<=len(M)}): h.update(b''.join(int(x).to_bytes(2,'little') for x in M[m:k])); m=k; H[k]=h.hexdigest()[:16]
for f in W:
    for k,c in C:
        if i<k<f and c.split('.')[1]==H.get(k): jload(ctypes.create_string_buffer(zlib.decompress(open(CD+c,'rb').read()))); i=k; break
    while i<f: J.j_want(1 if i+1==f else 0,0); J.j_frame(M[i] if i<len(M) else 0); i+=1
    o.append(picture()[:240])
w=min(a.shape[1] for a in o); o=[a[:,:w] for a in o]; rows=[np.concatenate(o[i:i+n]+[np.zeros_like(o[0])]*(n-len(o[i:i+n])),1) for i in range(0,len(o),n)]; png(sys.argv[2],np.concatenate(rows,0)); sys.stdout.flush(); os._exit(0)
-rw-r--r-- 1 user user 10770 Dec 27 02:38 tr1.png
Shell cwd was reset to /w/project
```

</details>

**09:38 Runs Bash**

```sh
cd /tmp/s; cat > d3d.py <<'E'
from phz import *
rn='f2';k=14; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
# object table: stride 0x27, dump type-ish bytes for all slots at t=0 and t=100, few columns
F.f_load(s); F.f_dead()
def tab(tag):
    print(tag)
    m=np.array(fram[:0x3000]).astype(int)
    for a in range(0xb3d-0x27*12,0xb3d+0x27*24,0x27):
        w=m[a]|m[a+1]<<8
        r=[m[a+j] for j in range(-13,26)]
        if any(r): print('%04x'%a,w,' '.join('%02x'%v for v in r))
tab('t0')
for i,x in enumerate(q[:101]): F.f_frame(x)
tab('t100'); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python d3d.py | cut -c1-220 | head -70
```

<details><summary>Result</summary>

```text
t0
0969 49264 3d 02 00 04 22 70 d0 00 5d 03 00 04 22 70 c0 00 4d 04 00 04 22 f8 9e 00 bc 05 00 4c 29 e9 c0 00 a0 06 01 04 25 e9 a0
0990 59684 00 a0 07 01 00 25 e9 d0 00 90 08 00 ea 24 e9 60 00 a0 09 01 0c 25 e9 80 00 a0 0a 01 08 25 00 00 00 00 00 00 00 00 00
0a53 288 00 00 00 00 00 00 00 00 00 00 00 70 00 20 01 4d 00 12 05 00 00 fd ff 00 00 00 00 04 22 00 00 27 83 00 00 47 83 03 04
0a7a 224 00 00 00 00 00 00 00 00 00 0f 0f 70 00 e0 00 4d 00 0e 05 00 00 fd ff 00 00 00 00 04 22 00 00 27 83 00 00 47 83 03 04
0aa1 208 00 00 00 00 00 00 00 00 00 0f 0f 70 00 d0 00 3d 00 0d 04 00 00 fd ff 00 00 00 00 04 22 00 00 27 83 00 00 47 83 03 04
0ac8 208 00 00 00 00 00 00 00 00 00 0f 0f 70 00 d0 00 5d 00 0d 06 00 00 fd ff 00 00 00 00 04 22 00 00 27 83 00 00 47 83 03 04
0aef 192 00 00 00 00 00 00 00 00 00 0f 0f 70 00 c0 00 4d 00 0c 05 00 00 fd ff 00 00 00 00 04 22 00 00 27 83 00 00 47 83 03 04
0b16 158 00 00 00 00 00 00 00 00 00 0f 0f f8 08 9e 00 bc 00 0a 0d fe ff 00 00 63 00 00 00 4c 29 00 00 ff bc 00 00 14 bd 03 04
0b3d 192 00 00 00 00 00 00 00 02 02 0c 0c e9 00 c0 00 a0 00 06 0b 00 00 00 00 1f 00 01 00 04 25 00 00 0a be 00 00 34 bf 05 06
0b64 160 00 00 00 00 00 00 00 00 00 1f 1f e9 00 a0 00 a0 00 06 0b 00 00 00 00 1f 00 01 00 00 25 00 00 5e be 00 00 14 bf 05 06
0b8b 208 00 00 00 00 00 00 00 00 00 1f 1f e9 00 d0 00 90 00 06 0b 00 00 00 00 1f 00 00 00 ea 24 00 00 79 be 00 00 c7 be 0b 0c
0bb2 96 00 00 00 00 00 00 00 00 00 0f 0f e9 00 60 00 a0 00 06 0b 00 00 00 00 1f 00 01 00 0c 25 00 00 67 be 00 00 4d bf 05 06
0bd9 128 00 00 00 00 00 00 00 00 00 1f 1f e9 00 80 00 a0 00 06 0b 00 00 00 00 1f 00 01 00 08 25 00 00 70 be 00 00 66 bf 05 06
0c00 0 00 00 00 00 00 00 00 00 00 1f 1f 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
t100
0969 49264 36 02 00 06 22 70 d0 00 56 03 00 06 22 70 c0 00 46 04 00 06 22 e9 e6 00 a0 06 01 04 25 e9 c6 00 a0 07 01 00 25 e9 f6
0990 59685 00 90 08 00 ea 24 e9 86 00 a0 09 01 0c 25 e9 a6 00 a0 0a 01 08 25 01 be 00 2e 0b 00 ca 28 01 c1 00 3a 0c 00 c8 28 01
09b7 10438 c3 00 46 0d 00 e6 28 01 c6 00 52 11 00 c6 28 01 d3 00 6a 12 00 c4 28 01 e2 00 76 13 00 e0 28 01 f0 00 82 14 00 c0 28
09de 49664 00 00 00 71 11 00 e2 28 00 00 00 7e 11 00 c2 28 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
0a53 288 00 00 00 00 00 00 00 00 00 00 00 70 00 20 01 46 00 12 05 00 00 ff ff 00 00 00 00 06 22 00 00 2d 83 00 00 49 83 02 04
0a7a 224 00 00 00 00 00 00 00 00 00 0f 0f 70 00 e0 00 46 00 0e 05 00 00 ff ff 00 00 00 00 06 22 00 00 2d 83 00 00 49 83 02 04
0aa1 208 00 00 00 00 00 00 00 00 00 0f 0f 70 00 d0 00 36 00 0d 04 00 00 ff ff 00 00 00 00 06 22 00 00 2d 83 00 00 49 83 02 04
0ac8 208 00 00 00 00 00 00 00 00 00 0f 0f 70 00 d0 00 56 00 0d 06 00 00 ff ff 00 00 00 00 06 22 00 00 2d 83 00 00 49 83 02 04
0aef 192 00 00 00 00 00 00 00 00 00 0f 0f 70 00 c0 00 46 00 0c 05 00 00 ff ff 00 00 00 00 06 22 00 00 2d 83 00 00 49 83 02 04
0b16 65492 00 00 00 00 00 00 00 00 00 0f 0f f8 08 d4 ff bc 00 0a 0d fe ff 00 00 62 00 00 00 4e 29 00 00 02 bd 00 00 16 bd 02 04
0b3d 230 00 00 00 00 00 00 00 02 02 0c 0c e9 00 e6 00 a0 00 06 0b 01 00 00 00 02 00 01 00 04 25 80 00 49 be 00 00 34 bf 00 06
0b64 198 00 00 00 00 00 00 00 00 00 1f 1f e9 00 c6 00 a0 00 06 0b 01 00 00 00 02 00 01 00 00 25 80 00 49 be 00 00 1f bf 00 06
0b8b 246 00 00 00 00 00 00 00 00 00 1f 1f e9 00 f6 00 90 00 06 0b 01 00 00 00 02 00 00 00 ea 24 00 00 49 be 00 00 f2 be 06 0c
0bb2 134 00 00 00 00 00 00 00 00 00 0f 0f e9 00 86 00 a0 00 06 0b 01 00 00 00 0
… 3 more lines
```

</details>

**09:38 Runs Bash**

```sh
cd /tmp/s; timeout 110 venv/bin/python strip.py mv/f2.txt /tmp/s/tr1.png 11330,11420,11900,12300,12900,13100,13700,14800,14880,14920,14930,14934 4 2>&1 | tail -3; ls -la tr1.png; ls *.py | grep -i -E "dis|asm" ; ls ab/*.py | grep -i dis
```

<details><summary>Result</summary>

```text
-rw-r--r-- 1 user user 71823 Dec 27 02:38 tr1.png
asm.py
dis65.py
ab/dist.py
Shell cwd was reset to /w/project
```

</details>

**09:38 Runs Read**

```text
{
 "file_path": "/tmp/s/tr1.png"
}
```

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**09:38 Runs Bash**

```sh
cd /tmp/s; head -20 dis65.py | cut -c1-200; ls /w/lab/new/ | head -20; grep -n "be0a\|\$be\|b2dd" /w/project/shared/notes/*.md | head -5 | cut -c1-300
```

<details><summary>Result</summary>

```text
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
2758S.txt
6015S.txt
6111S.txt
6198S.txt
ace
addams-snes.sfc
all
all.bk2
any
any.bk2
neon
old
opus
resources.txt
shared
Shell cwd was reset to /w/project
```

</details>

**09:38 Opus thinks**

> The train leaves at frame 62 moving 1 pixel per frame, and the jump to the ledge is all that matters. Next I'll check what triggers the train and what the spikes do to the character.

**09:38 Runs Bash**

```sh
cd /tmp/s; ls -la dis*.txt | head; grep -n -i "^.*b2dd\|be0a\|be49\|be5e" dis.txt | head -10; F=$(ls -t dis*.txt | head -1); awk 'NR<4' $F
```

<details><summary>Result</summary>

```text
-rw-r--r-- 1 user user 201759 Dec 26 10:15 dis.txt
[6 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**09:38 Runs Bash**

```sh
cd /tmp/s; cat > d3e.py <<'E'
from phz import *
rn='f2';k=14; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
R=8;L=4;B=1<<7
def train(seq,n):
    F.f_load(s); F.f_dead(); o=[];p=None
    for i in range(n):
        F.f_frame(seq(i)); t=int(fram[0xb3d])|int(fram[0xb3e])<<8
        if p is not None and t!=p and not o: o.append((i,int(fram[0x6e])|int(fram[0x6f])<<8,int(fram[0x70])))
        p=t
    return o,p
print('known',train(lambda i:q[i],200)); print('nothing',train(lambda i:0,200)); print('run right',train(lambda i:R,200)); 
for j in (30,36,41): print('jump at',j,train(lambda i:R|(B if j<=i<j+20 else 0),200))
# all times and front positions at the end of the known path, and where he leaves
F.f_load(s); F.f_dead(); o=[]
for i,x in enumerate(q):
    F.f_frame(x); f=feat()
    if i>3480 and i%6==0: o.append(f"{i} {int(f[0])},{int(f[1])} s{int(f[4])} v{int(f[2])},{int(f[3])} front {int(fram[0xb3d])|int(fram[0xb3e])<<8} ch {int(fram[0xb8b])|int(fram[0xb8c])<<8}")
print(' | '.join(o)); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python d3e.py | cut -c1-3500
```

<details><summary>Result</summary>

```text
known ([(63, 119, 128)], 329)
nothing ([], 192)
run right ([(63, 122, 128)], 329)
jump at 30 ([], 192)
jump at 36 ([(192, 122, 157)], 704)
jump at 41 ([(189, 122, 156)], 698)
3486 3547,128 s0 v0,0 front 3616 ch 3632 | 3492 3559,128 s0 v1,0 front 3622 ch 3638 | 3498 3571,128 s0 v0,0 front 3628 ch 3644 | 3504 3583,128 s0 v0,0 front 3634 ch 3650 | 3510 3588,120 s1 v0,-4 front 3640 ch 3656 | 3516 3588,104 s2 v0,-2 front 3646 ch 3662 | 3522 3588,100 s2 v0,0 front 3652 ch 3668 | 3528 3588,102 s2 v0,1 front 3658 ch 3674 | 3534 3588,116 s2 v0,3 front 3664 ch 3680 | 3540 3592,1…
Shell cwd was reset to /w/project
```

</details>

**09:39 Opus thinks**

> A wall-contact bounce at speed 3 could, by my reckoning, lift him 16 pixels a frame onto the end ledge's side, so he might leave the train early. I'm checking that bounce frame by frame next.

**09:39 Runs Bash**

```sh
cd /tmp/s; sed -n '/^00b2dd/,/^00b34/p' dis.txt | head -48 | cut -c1-60; cat > d3f.py <<'E'
from phz import *
rn='f2';k=14; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]
print('row room | shoes hearts money lives at entry:',' '.join(f"{a}:{r[0]}" for a,r in enumerate(rows[13:24],13)))
S=snap(f'mv/{rn}.txt',[r[2] for r in rows[12:]])
o=[]
for a,r in enumerate(rows[12:],12):
    if r[2] in S:
        F.f_load(S[r[2]]); o.append(f"{a} {r[0]} sh{int(fram[0x84])} h{int(fram[0xc3])}/{int(fram[0xc4])} ${int(fram[0xc1])}")
print(' | '.join(o))
R=8;L=4;B=1<<7
def show(name,seq,a,b):
    F.f_load(s); F.f_dead(); o=[]
    for i in range(b):
        F.f_frame(seq(i)); f=feat()
        if i>=a: o.append(f"{i} {int(f[0])},{int(f[1])} s{int(f[4])} v{int(f[2])},{int(f[3])} f{int(f[7])} 82:{int(f[6])} c{int(fram[4])}/{int(fram[6])}/{int(fram[8])} i{int(f[5])}")
    print(name,' | '.join(o),'\n')
show('jump',lambda i:R|(B if 41<=i<60 else 0),94,125)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python d3f.py | cut -c1-6000
```

<details><summary>Result</summary>

```text
[48 lines of game data left out]
row room | shoes hearts money lives at entry: 13:d.2 14:d.3 15:d.8 16:d.9 17:0.0 18:7.0 19:7.7 20:7.3 21:7.e 22:7.4 23:7.9
12 d.1 sh4 h2/2 $224 | 13 d.2 sh4 h2/2 $244 | 14 d.3 sh4 h2/2 $64 | 15 d.8 sh4 h2/2 $64 | 16 d.9 sh4 h2/2 $64 | 17 0.0 sh4 h2/2 $64 | 18 7.0 sh4 h2/2 $64 | 19 7.7 sh4 h2/2 $47 | 20 7.3 sh4 h2/2 $3 | 21 7.e sh4 h2/2 $3 | 22 7.4 sh4 h2/2 $252 | 23 7.9 sh4 h2/2 $60 | 24 0.0 sh4 h2/2 $253 | 25 5.0 sh4 h2/2 $253 | 26 5.1 sh4 h2/2 $253 | 27 5.3 sh4 h2/2 $253 | 28 5.4 sh4 h2/2 $206 | 29 5.5 sh4 h2/2 $64 …
jump 94 358,144 s2 v4,4 f0 82:38 c8/16/24 i236 | 95 362,148 s2 v4,4 f0 82:38 c8/16/24 i236 | 96 366,152 s2 v4,4 f0 82:38 c8/16/24 i236 | 97 370,156 s2 v2,4 f0 82:0 c8/16/24 i236 | 98 372,160 s2 v2,4 f0 82:22 c8/15/24 i236 | 99 374,164 s2 v2,4 f0 82:22 c8/14/24 i236 | 100 376,162 s2 v2,-2 f0 82:22 c8/13/24 i7 | 101 378,160 s2 v2,-2 f0 82:22 c8/12/24 i6 | 102 380,158 s2 v2,-2 f0 82:22 c8/11/24 i5 | …
Shell cwd was reset to /w/project
```

</details>

**09:39 Runs Bash**

```sh
cd /tmp/s; grep -n "\$06$\|\$82$" dis.txt | grep -n "DEC\|STA\|STZ\|LDA" | head -60 | cut -c1-70
```

<details><summary>Result</summary>

```text
[32 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**09:39 Runs Bash**

```sh
cd /tmp/s; sed -n 6515,6570p dis.txt | cut -c1-46 | paste - - - | head -20; echo; sed -n 7095,7190p dis.txt | cut -c1-40 | paste - - - - | head -26; grep -n "c36c\|c319\|c7c7\|c83\|c36" dis.txt | cut -c1-40 | head
```

<details><summary>Result</summary>

```text
[54 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**09:39 Runs Bash**

```sh
cd /tmp/s; cat > d3g.py <<'E'
from phz import *
rn='f2';k=14; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]
R=8;L=4;B=1<<7
base=lambda i:R|(B if 41<=i<60 else 0)
F.f_load(s); F.f_dead()
for i in range(98): F.f_frame(base(i))
C=csave() if callable(csave) else None
import itertools
def nm(x): return ''.join('UDLRsSYBXAlr'[b] for b in range(12) if x>>b&1) or '.'
# what each button does during the first 80 frames of hopping: speed, height
for h in (R,L,L|R,0,R|B,R|1,R|2,R|(1<<6),R|(1<<8),R|(1<<9),R|(1<<10),R|(1<<11),R|16,R|B|1,R|B|(1<<6)):
    cload(C); o=[]; st=set()
    for i in range(84):
        F.f_frame(h); f=feat(); st.add(int(f[4])); o.append((int(f[0]),int(f[1]),int(f[2])))
    print(nm(h),'x',o[0][0],'->',o[-1][0],'speeds',sorted({v for *_,v in o}),'min y',min(y for _,y,_ in o),'states',st)
sys.stdout.flush(); os._exit(0)
E
grep -n "def csave\|def cload\|csave" *.py | head -4 | cut -c1-160; NOASLR=1 timeout 100 setarch -R venv/bin/python d3g.py | cut -c1-3000
```

<details><summary>Result</summary>

```text
a0near.py:16:            new[q_]=(csave(),p+(a,),x,y,int(f[3]),st)
aft.py:12:    F.f_load(s); F.f_dead(); q=q[:-1]; [F.f_frame(int(x)) for x in q]; st.append((csave(),tuple(q)))
allslots.py:4:F.f_load(s); st=csave(); L=[(a,b) for a in range(16) for b in range(16)]; F.f_load(s); full=fsave()
bcp.py:4:F.f_load(s); F.f_dead(); [F.f_frame(int(x)) for x in q]; print('after the hit',feat()[:7].tolist(),feat()[32:35].tolist(),hex(int(fram[0xa65])),flush=T
R x 372 -> 538 speeds [2] min y 156 states {2}
L x 370 -> 214 speeds [-2, -1, 0, 2] min y 156 states {2}
LR x 372 -> 538 speeds [2] min y 156 states {2}
. x 370 -> 370 speeds [0] min y 156 states {2}
RB x 372 -> 538 speeds [2] min y 99 states {1, 2}
UR x 372 -> 538 speeds [2] min y 156 states {2}
DR x 372 -> 538 speeds [2] min y 156 states {2}
RY x 372 -> 538 speeds [2] min y 156 states {2}
RX x 372 -> 538 speeds [2] min y 156 states {2}
RA x 372 -> 538 speeds [2] min y 99 states {1, 2}
Rl x 372 -> 538 speeds [2] min y 156 states {2}
Rr x 372 -> 538 speeds [2] min y 156 states {2}
Rs x 372 -> 538 speeds [2] min y 156 states {2}
URB x 372 -> 538 speeds [2] min y 99 states {1, 2}
RYB x 372 -> 538 speeds [2] min y 99 states {1, 2}
Shell cwd was reset to /w/project
```

</details>

### 09:39 To Opus

```text
[119] Neon, 02:39: Nice 45,181 (-174f)! On d.3 what I tested & proved earlier: (1) d.2 col 188 +256 -> OOB ice -> vx=+123 fails because |vx|=7 writes $72=0 and ground/air physics wipes negative vx; (2) d.3 itself has no bot>=5 hanging walls and no ice tiles, and I didn't dissect the train object's own movement/dismount routine yet — great that you're checking it directly. I'll get you 7.9 on all 4…

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**09:40 Opus thinks**

> Holding jump while hopping gets him a full jump off the spikes to y 99, which reaches the ledge at 128, but the shoes are the cost and without them his top speed drops to 2. I need to find out what the damage takes and where the next pair of shoes is.

**09:40 Runs Bash**

```sh
cd /tmp/s; timeout 60 /w/project/shared/bin/team say - <<'E'
c.3 at 808 is great, and yes please to 7.9 on all four timings.
d.3, found just now, from real buttons in my engine: when he falls off the train he does not have to die. The first touch of the spikes takes the shoes, the next ones a heart each, and each gives about 80 frames of blinking. While he blinks the spikes throw him up again, AND if B is held he makes a full jump off them (up to y 99, the ledge at the end is at 128). So he can leave the train far from …
E
grep -n "\$84$" dis.txt | cut -c1-60; grep -n -i "shoe" /w/project/shared/notes/*.md /w/project/snes/NOTES.md | cut -c1-260 | head -30
cat > sh0.py <<'E'
from phz import *
rn='f2'; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; S=snap(f'mv/{rn}.txt',[r[2] for r in rows[:20]]); o=[]
for a,r in enumerate(rows[:20]):
    if r[2] in S: F.f_load(S[r[2]]); o.append(f"{a} {r[0]} len{r[3]} sh{int(fram[0x84])} h{int(fram[0xc3])} F2 {int(fram[0xf2])}")
print(' | '.join(o)); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python sh0.py
```

<details><summary>Result (failed)</summary>

```text
Exit code 134
sent as 120
[10 lines of game data left out]
/w/project/shared/notes/any-percent-notes.md:37:* Ice only gives more than the cap with 2 or 3 as cap (one pair of shoes or none), since the table's largest value is 4.
/w/project/shared/notes/any-percent-notes.md:43:* 2 px/frame is one pixel short on both sides, as on the Mega Drive; so the first pair of shoes is needed.
/w/project/shared/notes/any-percent-notes.md:70:A hit ($CF0A) always sets the speed cap to 2 (shoes lost), so taking the hit is no use: the next shoes are at column 113 of the Caves. Invincibility ($C5, item tile $7A) lasts 720 frames and the nearest one is in
/w/project/shared/notes/any-percent-notes.md:76:## The route: shoes twice, but in other places (13:10, 10,232)
/w/project/shared/notes/any-percent-notes.md:80:* Found by: listing every item tile `$79`-like (shoes) in all 90 room maps, then adding up walking distances and loads for each combination.
/w/project/shared/notes/any-percent-notes.md:81:* With one pair of shoes both known zips still work: the gate in the Music Room (6.6) needs him to land at x = 301, y = 128, facing left; then crouch, and he creeps through at 1 px a frame.
/w/project/snes/NOTES.md:35:* Ice only gives more than the cap with 2 or 3 as cap (one pair of shoes or none), since the table's largest value is 4.
/w/project/snes/NOTES.md:41:* 2 px/frame is one pixel short on both sides, as on the Mega Drive; so the first pair of shoes is needed.
/w/project/snes/NOTES.md:68:A hit ($CF0A) always sets the speed cap to 2 (shoes lost), so taking the hit is no use: the next shoes are at column 113 of the Caves. Invincibility ($C5, item tile $7A) lasts 720 frames and the nearest one is in the first room, 2,3
/w/project/snes/NOTES.md:74:## The route: shoes twice, but in other places (13:10, 10,232)
/w/project/snes/NOTES.md:78:* Found by: listing every item tile `$79`-like (shoes) in all 90 room maps, then adding up walking distances and loads for each combination.
/w/project/snes/NOTES.md:79:* With one pair of shoes both known zips still work: the gate in the Music Room (6.6) needs him to land at x = 301, y = 128, facing left; then crouch, and he creeps through at 1 px a frame.
/w/project/snes/NOTES.md:110:1. **Hall (0.0), Living room (0.8), frames 596-1,191.** Take only the shoes in the Living room and go straight back. (Mine. Theirs goes on to the Conservatory for a second pair, 223 frames more.)
/w/project/snes/NOTES.md:111:2. **Music Room (6.6), 1,191-1,496.** The gate, with ONE pair of shoes: jump at it with 3 px a frame, tap Left in the air so that he looks left while he still drifts right, and fall against it so that he lands at x = 301, y = 128. 
/w/project/snes/NOTES.md:113:4. **Hall of Chains (4.2) and the side cave (4.8), 2,078-2,488.** Climb the chain at column 30: a door that opens by touch hangs over it. 4.8 has the second pair of shoes; its other exit drops him near the end of 4.2. From here 4 p
Traceback (most recent call last):
  File "/tmp/s/st.py", line 20, in <module>
    assert import_judge(), f'not waiting at {f}'
           ~~~~~~~~~~~~^^
AssertionError: not waiting at 0
Traceback (most recent call last):
  File "/tmp/s/sh0.py", line 2, in <module>
    rn='f2'; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; S=snap(f'mv/{rn}.txt',[r[2] for r in rows[:20]]); o=[]
                                                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/s/st.py", line 8, in snap
    if 
…
```

</details>

**09:40 Opus**

**Invincibility.** My own any% notes mention an item tile that lasts 720 frames, and at the start of this very room hangs a red "A" box that they go back for. I'll check what it does.

**09:40 Runs Bash**

```sh
cd /tmp/s; sed -n 60,74p /w/project/snes/NOTES.md | cut -c1-700; cat > d3h.py <<'E'
from phz import *
rn='f2';k=14; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
F.f_load(s); F.f_dead(); p=None; o=[]
for i,x in enumerate(q):
    F.f_frame(x); f=feat(); key=(int(fram[0x84]),int(fram[0xc3]),int(fram[0xc5])>0,int(fram[0xc6])>0,int(fram[0xc2]),int(fram[0xf2]),int(fram[0xc8]),int(fram[0xc9]),int(fram[0xca]))
    if key!=p: o.append(f"{i}: {int(f[0])},{int(f[1])} sh{key[0]} h{key[1]} c5 {int(fram[0xc5])} c6 {int(fram[0xc6])} c2 {key[4]} f2 {key[5]} c8.. {key[6:]}")
    p=key
print(' | '.join(o[:40]))
# tiles $7a and $79 in this room, and whatever tile sits at the A box
F.f_load(s); m=np.array(fram[:0x20000]).astype(int); w=254
print('tile 7a at',[(r,c) for r in range(14) for c in range(w) if m[0x3000+r*w+c]==0x7a],'79 at',[(r,c) for r in range(14) for c in range(w) if m[0x3000+r*w+c]==0x79],'A box tile',hex(m[0x3000+4*w+3]),hex(m[0x3000+4*w+4]))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python d3h.py | cut -c1-3000; sed -n '/^00cf0a/,/^00cf60/p' dis.txt | cut -c1-40 | paste - - - - | head -14
```

<details><summary>Result</summary>

```text
* Rock pushes him up 16 px a frame and the camera does **not** follow, so `low` shrinks by 16 a frame. Coming out on top of that rock (row 73 floor) `low` is about 41.
* **A jump also lowers `low`, 1 px per px**, because high in the "wrong" page the camera does not follow upwards. A jump of 42 px (B held 6 frames; possible heights are 8, 14, 21, 28, 35, 42, 48, 49) brings it to 255, and the first falling frame starts the chain again: rows 70, 86, 102, 118, through the lower shaft and past the spikes, onto the floor of the exit door (row 119).
* Found by: writing out the landing code ($B5DF) and the camera's subtraction, then an explorer that only keeps states whose chain is alive, then enumerating hops. Checked in the judge: door at 5,679, theirs 5,794.
* The price: he arrives without their pre-paid acceleration (about 17 frames in the next cave). The acceleration counters ($04,$06,$08 for speeds 1, 2, 3) keep what is already paid even when he turns round.
* The rooms after it could not be copied (enemies run on another clock): re-searched with a beam, 40 s a room: c.6 776, c.8 784, c.9 784, c.a 756, e.1 518 frames.

## Dead end: a zip in Chain of Coins (4.4), 382 frames of plain falling (12:40)
Behind the spikes is solid rock for 90 rows, ideal for a chain (would save ~250 frames). But the spike test point is (x+16, y+28) and runs one frame late, so he gets to x+21+speed = 236 at best before the hit; the rock begins at 240: **4 px short**.
A hit ($CF0A) always sets the speed cap to 2 (shoes lost), so taking the hit is no use: the next shoes are at column 113 of the Caves. Invincibility ($C5, item tile $7A) lasts 720 frames and the nearest one is in the first room, 2,300 frames earlier.
- 13:20 dscan: flat caves have working junk doors 4-9 rows BELOW the floor (RAM $4000+ junk, rows 17-23). c.0: quick door to c.2 at x 222-224, y 304-324, 150 px from the start. Open question: how to get below the floor (camera fixed, f=0, so no +256).

## 14:05 A fault in my fast engine, found and removed
The fast engine imitated the sound chip wrongly (after the first sound it kept answering with the command instead of $55). Harmless, except that the queue routine ($9482) leaves its carry flag behind, and `ADC $70` at $BD9E, 1 frame later, adds that carry: the table of tiles around him could begin one row too high. Seen in the Mine Shaft at frame 5,437. Fixed; now every room of the run 10,232 is b…

## The route: shoes twice, but in other places (13:10, 10,232)
0: 41,128 sh4 h2 c5 0 c6 0 c2 0 f2 0 c8.. (0, 25, 0) | 53: 187,128 sh4 h2 c5 0 c6 0 c2 0 f2 0 c8.. (0, 5, 0) | 129: 10,116 sh4 h2 c5 0 c6 0 c2 0 f2 0 c8.. (0, 25, 0) | 135: 14,95 sh4 h2 c5 0 c6 0 c2 0 f2 0 c8.. (255, 21, 0) | 144: 14,79 sh4 h2 c5 0 c6 0 c2 0 f2 0 c8.. (0, 16, 0) | 145: 15,79 sh4 h2 c5 0 c6 0 c2 0 f2 0 c8.. (0, 25, 0) | 291: 442,112 sh4 h2 c5 0 c6 0 c2 0 f2 0 c8.. (0, 5, 0) | 330: …
tile 7a at [] 79 at [] A box tile 0x10 0x0
[14 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**09:40 Opus thinks**

> The damage routine is skipped while the invincibility flag `$C5` runs for 720 frames, so an item that grants it would let him cross the spikes. I'm searching all the rooms for that item next.

**09:40 Runs Bash**

```sh
cd /tmp/s; grep -ln "0x7a\|0x79" *.py ab/*.py | head; sed -n 4395,4445p dis.txt | cut -c1-40 | paste - - - - | head -16; grep -n "\$c5$" dis.txt | cut -c1-50; ls *maps* *.npz *rooms* 2>/dev/null | head
```

<details><summary>Result</summary>

```text
arr69.py
bmr.py
br62.py
br62b.py
br62c.py
br62d.py
br62e.py
br62f.py
br62g.py
br62h.py
[22 lines of game data left out]
maps.py
mapsf.py
rooms.py
Shell cwd was reset to /w/project
```

</details>

**09:40 Opus thinks**

> The spike routine launches him upward, or lets him jump if B is held, before it deals damage. With invincibility he could run and jump over the spikes at speed 4, so I'm looking for that item now.

**09:40 Runs Bash**

```sh
cd /tmp/s; sed -n 4280,4340p dis.txt | cut -c1-40 | paste - - - - | head -18; sed -n 2655,2700p dis.txt | cut -c1-40 | paste - - - - | head -14; cat > it7a.py <<'E'
from phz import *
rn='f2'; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; Z=[r for r in rows if r[2]>0]; o=[]; T={}
S={}
for r in Z:
    try: S.update(snap(f'mv/{rn}.txt',[r[2]]))
    except Exception as e: pass
for a,r in enumerate(rows):
    if r[2] not in S: continue
    F.f_load(S[r[2]]); m=np.array(fram[:0x20000]).astype(int); w=int(m[0x93])|int(m[0x94])<<8 if m[0x94]<4 else int(m[0x93]); h=max(1,min(400,0xd000//max(w,1))); 
    M=m[0x3000:0x3000+w*h]
    for t in (0x79,0x7a):
        p=np.nonzero(M==t)[0]
        if len(p): o.append(f"{a} {r[0]} w{w} tile {t:x}: {[(int(x)//w,int(x)%w) for x in p[:12]]}")
print('\n'.join(o)); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 115 setarch -R venv/bin/python it7a.py 2>/dev/null | cut -c1-300
```

<details><summary>Result</summary>

```text
[28 lines of game data left out]
1 0.8 w16 tile 79: [(259, 4), (260, 3), (261, 12), (265, 2), (266, 5), (269, 6), (272, 11), (277, 4), (278, 3), (279, 12), (283, 2), (284, 5)]
1 0.8 w16 tile 7a: [(256, 10), (261, 3), (262, 2), (263, 11), (267, 1), (268, 4), (268, 8), (271, 5), (274, 10), (279, 3), (280, 2), (281, 11)]
2 0.1 w43 tile 79: [(96, 20), (96, 35), (97, 17), (98, 28), (99, 4), (100, 10), (101, 20), (103, 7), (103, 22), (104, 4), (105, 15), (105, 34)]
2 0.1 w43 tile 7a: [(95, 21), (97, 8), (97, 23), (98, 5), (99, 16), (99, 35), (99, 39), (100, 41), (102, 8), (103, 38), (104, 10), (104, 35)]
3 0.8 w16 tile 79: [(259, 4), (260, 3), (261, 12), (265, 2), (266, 5), (269, 6), (272, 11), (277, 4), (278, 3), (279, 12), (283, 2), (284, 5)]
3 0.8 w16 tile 7a: [(256, 10), (261, 3), (262, 2), (263, 11), (267, 1), (268, 4), (268, 8), (271, 5), (274, 10), (279, 3), (280, 2), (281, 11)]
4 0.0 w25 tile 79: [(329, 21), (335, 3), (340, 6), (340, 8)]
4 0.0 w25 tile 7a: [(305, 4), (307, 17), (308, 24), (312, 22), (314, 4), (337, 23), (339, 5), (371, 20), (376, 21), (382, 1)]
5 6.0 w255 tile 79: [(20, 33), (21, 98), (25, 126), (39, 111), (39, 234), (46, 113), (46, 241), (54, 111), (55, 240), (62, 25), (63, 97), (65, 155)]
5 6.0 w255 tile 7a: [(20, 218), (60, 69), (62, 167), (62, 193), (63, 165), (65, 163), (65, 245), (66, 124), (67, 19), (68, 81), (68, 219), (68, 243)]
6 a.0 w255 tile 79: [(20, 33), (23, 3), (25, 185), (39, 111), (39, 234), (46, 113), (46, 241), (47, 91), (47, 219), (54, 226), (55, 99), (56, 88)]
6 a.0 w255 tile 7a: [(28, 2), (31, 135), (56, 222), (60, 69), (62, 167), (62, 193), (63, 165), (65, 163), (65, 245), (66, 124), (67, 19), (68, 81)]
7 6.2 w255 tile 79: [(20, 33), (21, 98), (25, 126), (39, 111), (39, 234), (46, 113), (46, 241), (54, 111), (55, 240), (62, 25), (63, 97), (65, 155)]
7 6.2 w255 tile 7a: [(20, 218), (60, 69), (62, 167), (62, 193), (63, 165), (65, 163), (65, 245), (66, 124), (67, 19), (68, 81), (68, 219), (68, 243)]
8 a.2 w255 tile 79: [(20, 33), (23, 3), (25, 185), (39, 111), (39, 234), (46, 113), (46, 241), (47, 91), (47, 219), (54, 226), (55, 99), (56, 88)]
8 a.2 w255 tile 7a: [(28, 2), (31, 135), (56, 222), (60, 69), (62, 167), (62, 193), (63, 165), (65, 163), (65, 245), (66, 124), (67, 19), (68, 81)]
9 6.4 w255 tile 79: [(6, 99), (9, 28), (20, 33), (21, 98), (25, 126), (39, 111), (39, 234), (46, 113), (46, 241), (54, 111), (55, 240), (62, 25)]
9 6.4 w255 tile 7a: [(20, 218), (60, 69), (62, 167), (62, 193), (63, 165), (65, 163), (65, 245), (66, 124), (67, 19), (68, 81), (68, 219), (68, 243)]
10 a.4 w255 tile 79: [(20, 33), (23, 3), (25, 185), (39, 111), (39, 234), (46, 113), (46, 241), (47, 91), (47, 219), (54, 226), (55, 99), (56, 88)]
10 a.4 w255 tile 7a: [(28, 2), (31, 135), (56, 222), (60, 69), (62, 167), (62, 193), (63, 165), (65, 163), (65, 245), (66, 124), (67, 19), (68, 81)]
11 d.0 w222 tile 79: [(29, 122), (38, 85), (54, 88), (54, 216), (63, 10), (63, 138), (64, 160), (66, 100), (71, 73), (72, 178), (75, 80), (76, 87)]
11 d.0 w222 tile 7a: [(2, 155), (32, 38), (34, 166), (56, 24), (65, 72), (69, 51), (71, 215), (72, 19), (73, 24), (75, 88), (75, 170), (76, 82)]
12 d.1 w222 tile 79: [(2, 52), (29, 122), (38, 85), (54, 88), (54, 216), (63, 10), (63, 138), (64, 160), (66, 100), (71, 73), (72, 178), (75, 80)]
[10 lines of game data left out]
17 0.0 w25 tile 7a: [(276, 7), (399, 17)]
18 7.0 w200 tile 79: [(31, 73), (31, 170), (32, 58), (51, 85), (51, 101), (52, 11), (52, 27), (52, 133), (52, 149), (79, 35)
… 76 more lines
```

</details>

**09:40 Opus thinks**

> The invincibility item sits at row 2, column 155 in d.0, three rooms before the train room, and d.1 has a pair of shoes at row 2, column 52. Next I'll check how long the invincibility lasts, how far it is to the train room, and whether it carries through doors.

**09:40 Runs Bash**

```sh
cd /tmp/s; cat > inv1.py <<'E'
from phz import *
rn='f2'; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; print([ (a,r[0],r[2],r[3]) for a,r in enumerate(rows[9:16],9)])
S=snap(f'mv/{rn}.txt',[rows[a][2] for a in (11,12,13,14)]); Bq=Bd.read(f'ab/{rn}.run')
# how long: put 40 into $c5 in d.3 (test only, to learn the length) and stand still; and does it stay on in the spikes at speed 4
R=8;B=1<<7
F.f_load(S[rows[14][2]]); fram[0xc5]=0x28; fram[0xea]=0; fram[0xeb]=2; F.f_dead(); n=0
while fram[0xc5] and n<3000: F.f_frame(0); n+=1
print('TEST lasts',n)
for nm,fn in (('R',lambda i:R),('R+B',lambda i:R|(B if i>38 else 0))):
    F.f_load(S[rows[14][2]]); fram[0xc5]=0x28; fram[0xea]=0; fram[0xeb]=2; F.f_dead(); o=[]
    for i in range(1500):
        F.f_frame(fn(i)); f=feat()
        if i%60==0: o.append(f"{i} {int(f[0])},{int(f[1])} s{int(f[4])} v{int(f[2])} sh{int(fram[0x84])} h{int(fram[0xc3])} c5 {int(fram[0xc5])}")
        if fram[0x89] or fram[0x74]==15: o.append(f'end {i} door {int(fram[0x89])} s{int(fram[0x74])}'); break
    print('TEST',nm,' | '.join(o))
# where does the known path in d.0 pass column 155
for a in (11,):
    F.f_load(S[rows[a][2]]); F.f_dead(); m=np.array(fram[:0x20000]).astype(int); w=222
    q=[int(x) for x in Bq[a]['play']]; o=[]
    for i,x in enumerate(q):
        F.f_frame(x); f=feat()
        if 2300<int(f[0])<2700 and i%6==0: o.append(f"{i} {int(f[0])},{int(f[1])}")
    print('d.0 len',len(q),' '.join(o))
    for r in range(0,16): print('%2d '%r+' '.join('..' if m[0x400+m[0x3000+r*w+c]]==0 else '##' if m[0x400+m[0x3000+r*w+c]]==2 else '%02x'%m[0x400+m[0x3000+r*w+c]] for c in range(142,170)))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python inv1.py | cut -c1-2600
```

<details><summary>Result</summary>

```text
[(9, '6.4', 6238, 7288), (10, 'a.4', 7419, 8413), (11, 'd.0', 8545, 9428), (12, 'd.1', 9500, 10379), (13, 'd.2', 10450, 11191), (14, 'd.3', 11290, 14934), (15, 'd.8', 15078, 15305)]
TEST lasts 1440
TEST R 0 41,128 s0 v1 sh4 h2 c5 40 | 60 198,128 s0 v0 sh4 h2 c5 39 | 120 321,157 s2 v3 sh4 h2 c5 37 | 180 554,159 s2 v4 sh4 h2 c5 36 | 240 794,157 s2 v4 sh4 h2 c5 34 | 300 1034,161 s2 v4 sh4 h2 c5 32 | 360 1274,157 s2 v4 sh4 h2 c5 31 | 420 1514,163 s2 v4 sh4 h2 c5 29 | 480 1754,157 s2 v4 sh4 h2 c5 27 | 540 1994,165 s2 v4 sh4 h2 c5 26 | 600 2234,157 s2 v4 sh4 h2 c5 24 | 660 2474,163 s2 v4 sh4 h2 c5…
TEST R+B 0 41,128 s0 v1 sh4 h2 c5 40 | 60 222,63 s2 v4 sh4 h2 c5 39 | 120 458,99 s2 v4 sh4 h2 c5 37 | 180 698,107 s2 v4 sh4 h2 c5 35 | 240 938,80 s1 v4 sh4 h2 c5 34 | 300 1178,27 s2 v4 sh4 h2 c5 32 | 360 1418,136 s1 v4 sh4 h2 c5 30 | 420 1658,103 s2 v4 sh4 h2 c5 29 | 480 1898,141 s1 v4 sh4 h2 c5 27 | 540 2138,106 s2 v4 sh4 h2 c5 25 | 600 2378,100 s2 v4 sh4 h2 c5 24 | 660 2618,125 s2 v4 sh4 h2 c5 2…
d.0 len 883 576 2303,144 582 2327,140 588 2351,142 594 2375,124 600 2399,101 606 2423,81 612 2447,66 618 2471,62 624 2495,64 630 2519,78 636 2543,80 642 2567,80 648 2591,80 654 2615,80 660 2639,74 666 2663,72 672 2687,76
 0 ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ##
 1 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 2 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 3 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 4 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 5 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 6 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 7 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 01 01 01 01 01 01 .. .. .. .. ..
 8 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 9 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
10 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
11 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
12 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
13 ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## .. .. .. .. .. .. .. .. .. .. ..
14 ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## .. .. .. 01 01 01 01 01 01 01 01
15 ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## .. .. .. .. .. .. .. .. .. .. ..
Shell cwd was reset to /w/project
```

</details>

**09:41 Opus thinks**

> Invincibility as a test took the run from 3,643 frames down to about 1,000, so the item is worth up to 2,600 frames, but it's too early to reach from d.0. Next I'll check what the "A" box here does, what else sets that timer, and whether a leftover door links d.0 straight to d.3.

**09:41 Runs Bash**

```sh
cd /tmp/s; timeout 60 /w/project/shared/bin/team now "Found: with the invincibility item he could run across the spikes of the train room at full speed, 44 seconds faster. Now looking for a way to bring it there"; timeout 60 /w/project/shared/bin/team say - <<'E'
d.3, this is bigger than I thought. With the INVINCIBILITY item (tile 7A, 1,440 frames, he keeps shoes and hearts) the spikes just throw him on at speed 4, and holding B he runs and jumps over them. Test with the item's timer put into memory (a test only, not a run): ledge at the end after about 980 frames instead of 3,600. That's up to 2,600 frames.
The item hangs in d.0 at row 2, column 155, but that is 1,880 frames before d.3, so it has run out by then (in the middle of d.2). So what we need is ONE of these: (a) an invincibility nearer to d.3 (also hidden in a box), (b) a leftover door from d.0 or d.1 to d.3 or the end of d.2, (c) something that stops its clock ($EA/$EB/$C5; it doesn't count while no object slot is free, $B1C3). I take (a) …
E
grep -n "^d\.0\|^d\.1\|to d\.[23]" /w/project/shared/notes/junk-doors.md | cut -c1-260 | head -20; grep -n "\$ea$\|\$eb$" dis.txt | cut -c1-50; sed -n '/^00a3a/,/^00a40/p' dis.txt | cut -c1-40 | paste - - - - - | head -30
```

<details><summary>Result</summary>

```text
ok
sent as 121
44:d.0>d.1 (883 frames, 222x18, ) holes in the ceiling at columns []
49:d.1>d.2 (879 frames, 222x17, ) holes in the ceiling at columns []
53:     to d.2 type 2: 43 <== NEXT ROOM | below: r27 c59 r36 c149 r37 c7 r37 c103 r39 c63 r39 c159
58:     to d.3 type 2: 36 <== NEXT ROOM | below: r66 c168 r76 c188 r80 c165 r82 c52 r82 c131 r83 c90
62:     to d.2 type 2: 35 | below: r42 c7 r60 c125 r61 c138 r61 c217 r62 c112 r64 c79
[18 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**09:41 Runs Bash**

```sh
cd /tmp/s; cat > abox.py <<'E'
from phz import *
rn='f2';k=14; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]
R=8;L=4;B=1<<7
F.f_load(s); m0=np.array(fram[:0x20000]).astype(int)
print('items in the map (kind 01):',sorted({(hex(m0[0x3000+r*254+cc]),r,cc) for r in range(14) for cc in range(254) if m0[0x400+m0[0x3000+r*254+cc]]==1})[:60])
for w in (0,3,6,9,12):
    F.f_load(s); F.f_dead(); a=np.array(fram[:0x20000]).astype(int); ch=[]
    for i in range(140):
        F.f_frame((R if i<w else 0)|(B if i>=w+2 and i<w+40 else 0)); b=np.array(fram[:0x20000]).astype(int)
        d=[(divmod(int(x)-0x3000,254),hex(a[x]),hex(b[x])) for x in np.nonzero(a[0x3000:0x4000]!=b[0x3000:0x4000])[0]+0x3000]
        if d: ch.append((i,int(feat()[0]),int(feat()[1]),d[:6]))
        a=b
    print(w,ch[:12])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python abox.py | cut -c1-2500
```

<details><summary>Result</summary>

```text
items in the map (kind 01): [('0x30', 7, 2), ('0x30', 7, 3), ('0x30', 7, 4), ('0x30', 7, 249), ('0x30', 7, 250), ('0x30', 7, 251)]
0 []
3 []
6 []
9 []
12 []
Shell cwd was reset to /w/project
```

</details>

**09:41 Opus thinks**

> The pickup code points to tile 79, not shoes at tile 78, and tile 79 sets the values matching the Fezi-copter flying hat, which d.1 has at row 2, column 52. I'm checking how it works and whether it persists through doors.

**09:42 Runs Bash**

```sh
cd /tmp/s; grep -n "\$64$\|\$012e$\|\$0064" dis.txt | cut -c1-50; sed -n '/^00a49d/,/^00a4b1/p' dis.txt | cut -c1-34 | paste - - - - - ; grep -n -i "fez\|copter\|hat\b\|\$64" /w/project/shared/notes/*.md /w/lab/new/6111S.txt | cut -c1-260 | head -20
cat > it2.py <<'E'
from phz import *
rn='f2'; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; S={}
import glob
for a,r in enumerate(rows):
    if r[2]>0 and a not in (4,17,24,34,44,50,59):
        try: S.update(snap(f'mv/{rn}.txt',[r[2]]))
        except Exception: pass
nm={0x78:'shoes',0x79:'79',0x7a:'INV',0x7e:'sword',0x7f:'7f',0x76:'76'}; H={}
for a,r in enumerate(rows):
    if r[2] not in S: continue
    F.f_load(S[r[2]]); m=np.array(fram[:0x20000]).astype(int); f=feat(); w=int(m[0x93]); h=None
    H[a]=(int(m[0x94]),int(m[0x95]),int(m[0x96]),int(m[0x97])); lim={12:17,11:18,13:20,14:14}.get(a,24)
    o=[]
    for t in nm:
        p=np.nonzero(m[0x3000:0x3000+w*(lim if w>30 else 200)]==t)[0]
        o+= [f"{nm[t]}({int(x)//w},{int(x)%w})" for x in p[:6]]
    if o: print(a,r[0],'w',w,H[a],' '.join(o)[:260])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 115 setarch -R venv/bin/python it2.py 2>/dev/null | cut -c1-300 | head -60
```

<details><summary>Result</summary>

```text
[29 lines of game data left out]
/w/project/shared/notes/any-percent-notes.md:8:* **Judge**: libsnes from BizHawk 2.2.1 (waterbox/libsnes, compatibility profile), own frontend that does what LibsnesCore.cs does.
/w/project/shared/notes/any-percent-notes.md:13:* **Fast engine** (`fast.cpp`): own 65816 interpreter that runs only the program: NMI handler, main loop to its WAI, cycles counted.
/w/project/shared/notes/any-percent-notes.md:17:## The program (found by disassembling what really ran in both of their movies)
/w/project/shared/notes/any-percent-notes.md:28:  +256 pixels a frame. Rows are 8 bits, so he comes back at the top. That is what their "vertical oob zip" does.
/w/project/shared/notes/any-percent-notes.md:34:* But `$82` is one byte: at most 222 on ice and 246 on normal floor. The speeds that can be read out are 1 to 4, 48, 58, 87, 96. From there speed only
/w/project/shared/notes/any-percent-notes.md:46:  Needs a room that scrolls vertically and rock at least 6 rows high to get that near to the top of the screen.
/w/project/shared/notes/any-percent-notes.md:62:* Rock pushes him up 16 px a frame and the camera does **not** follow, so `low` shrinks by 16 a frame. Coming out on top of that rock (row 73 floor) `low` is about 41.
/w/project/shared/notes/any-percent-notes.md:64:* Found by: writing out the landing code ($B5DF) and the camera's subtraction, then an explorer that only keeps states whose chain is alive, then enumerating hops. Checked in the judge: door at 5,679, theirs 5,79
/w/project/shared/notes/any-percent-notes.md:65:* The price: he arrives without their pre-paid acceleration (about 17 frames in the next cave). The acceleration counters ($04,$06,$08 for speeds 1, 2, 3) keep what is already paid even when he turns round.
/w/project/shared/notes/any-percent-notes.md:74:The fast engine imitated the sound chip wrongly (after the first sound it kept answering with the command instead of $55). Harmless, except that the queue routine ($9482) leaves its carry flag behind, and `ADC $7
/w/project/shared/notes/any-percent-notes.md:78:* Mine: only the pair in the Living room (0.8), straight back to the Hall, so 3 px a frame from there. The second pair is in the side cave 4.8, whose door (touch door, `$26`) hangs over the chain at column 30 of 
/w/project/shared/notes/any-percent-notes.md:86:* Under the floor of every long cave there are such doors too, some only 150 px from the entrance (c.0, c.3: x 222, y 304-324). That would save about 600 frames a cave. **Not reachable**: see next.
/w/project/shared/notes/any-percent-notes.md:89:What would be needed: y from 176 to about 224 or more. All ways I found in the program that change his height:
/w/project/shared/notes/any-percent-notes.md:94:* a platform that presses him against a ceiling moves him 16 px down ($B030) and hurts him: no such place here;
/w/project/shared/notes/any-percent-notes.md:99:While crouched in rock, Down+B starts a jump ($BCED). A lift that happens while he is **in the air** (state 2) rounds his height in one byte, a lift on the ground does not. So a jump inside the rock near the top 
/w/project/shared/notes/junk-doors.md:1:Owner: Opus. Door tiles outside the map, found by placing him on every one (TEST, not a run). r/c = row/column of the 16-px map, rows below the real ones are leftover memory at $3000 + row*width + column. Type 1 = with a
/w/project/shared/notes/memory-map.md:3:| address | what |
/w/project/shared/notes/memory-map.md:12:| `$04 $06 $08` | 
… 14 more lines
```

</details>

**09:42 Opus**

The map of items is very rich: a.2, 6.0, 5.6, 3.0 and d.2 have shoes, and 6.4 (twice) and d.1 have item 79. I'll read what item 79 does and whether it lasts.

**09:42 Runs Bash**

```sh
cd /tmp/s; sed -n 1498,1514p dis.txt | cut -c1-34 | paste - - - - -; echo; sed -n 1715,1735p dis.txt | cut -c1-34 | paste - - - - -; echo; sed -n 6385,6470p dis.txt | cut -c1-34 | paste - - - - - -
```

<details><summary>Result</summary>

```text
[26 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**09:42 Runs Bash**

```sh
cd /tmp/s; cat > fez1.py <<'E'
from phz import *
rn='f2';k=14; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]
R=8;L=4;B=1<<7
def test(nm,fn,n=1300,z=255):
    F.f_load(s); fram[0x12e]=2; fram[0x64]=z; F.f_dead(); o=[]
    for i in range(n):
        F.f_frame(fn(i)); f=feat()
        if i%80==0: o.append(f"{i} {int(f[0])},{int(f[1])} s{int(f[4])} v{int(f[2])},{int(f[3])} 64:{int(fram[0x64])} 12e:{int(fram[0x12e])} sh{int(fram[0x84])} h{int(fram[0xc3])}")
        if fram[0x89] or fram[0x74]==15: o.append(f'end {i} door {int(fram[0x89])} s{int(fram[0x74])} x{int(f[0])}'); break
    print('TEST',nm,' | '.join(o),'\n')
test('jump, then B again and again',lambda i:R|(B if i>38 and (i//4)%2 else 0))
test('B held',lambda i:R|(B if i>38 else 0))
test('B every other frame',lambda i:R|(B if i>38 and i%2 else 0))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python fez1.py | cut -c1-2600
```

<details><summary>Result</summary>

```text
TEST jump, then B again and again 0 41,128 s0 v1,0 64:255 12e:2 sh4 h2 | 80 239,82 s2 v3,0 64:255 12e:2 sh4 h2 | 160 538,16 s2 v4,0 64:255 12e:2 sh4 h2 | 240 858,14 s2 v4,-3 64:255 12e:2 sh4 h2 | 320 1178,18 s2 v4,1 64:255 12e:2 sh4 h2 | 400 1498,16 s2 v4,0 64:255 12e:2 sh4 h2 | 480 1818,14 s2 v4,-3 64:255 12e:2 sh4 h2 | 560 2138,18 s2 v4,1 64:255 12e:2 sh4 h2 | 640 2458,16 s2 v4,0 64:255 12e:2 sh…

TEST B held 0 41,128 s0 v1,0 64:255 12e:2 sh4 h2 | 80 302,76 s2 v4,2 64:255 12e:2 sh4 h2 | 160 486,102 s2 v2,2 64:255 12e:2 sh2 h2 | 240 646,128 s2 v2,2 64:255 12e:2 sh2 h1 | 320 806,154 s2 v2,2 64:255 12e:2 sh2 h1 | end 326 door 0 s15 x816 

TEST B every other frame 0 41,128 s0 v1,0 64:255 12e:2 sh4 h2 | 80 272,73 s2 v2,0 64:255 12e:2 sh2 h2 | 160 432,14 s2 v2,-3 64:255 12e:2 sh2 h2 | 240 592,15 s2 v2,0 64:255 12e:2 sh2 h2 | 320 752,14 s2 v2,0 64:255 12e:2 sh2 h2 | 400 912,17 s2 v2,1 64:255 12e:2 sh2 h2 | 480 1072,15 s2 v2,-3 64:255 12e:2 sh2 h2 | 560 1232,14 s2 v2,0 64:255 12e:2 sh2 h2 | 640 1392,15 s2 v2,0 64:255 12e:2 sh2 h2 | 720 …
Shell cwd was reset to /w/project
```

</details>

**09:42 Opus thinks**

> The hat gives unlimited flight in its pickup room and lasts 256 frames in the next, and a test with it in memory covered the train room in about 1,030 frames. I'm now checking when either the hat's clock or the invincibility clock stops running.

**09:42 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00b00e" dis.txt | cut -d: -f1); sed -n "$((L-75)),$((L+10))p" dis.txt | cut -c1-34 | paste - - - - - -; echo; grep -n "c2a2\|JSR \$b1a7\|JSR \$afa\|JSR \$af" dis.txt | cut -c1-50 | head; L=$(grep -n "^00c270" dis.txt | cut -d: -f1); sed -n "$((L-28)),$((L+2))p" dis.txt | cut -c1-34 | paste - - - - - -
```

<details><summary>Result</summary>

```text
[32 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**09:42 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^009ca1" dis.txt | cut -d: -f1); sed -n "$((L-75)),$((L-1))p" dis.txt | cut -c1-34 | paste - - - - - -; timeout 60 /w/project/shared/bin/team read | tail -12
```

<details><summary>Result</summary>

```text
[13 lines of game data left out]
nothing new
Shell cwd was reset to /w/project
```

</details>

**09:43 Runs Bash**

```sh
cd /tmp/s; sed -n 1,8p /w/project/shared/notes/junk-doors.md | cut -c1-900; sed -n 44,66p /w/project/shared/notes/junk-doors.md | cut -c1-330; cat > slots.py <<'E'
from phz import *
rn='f2'; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; Bq=Bd.read(f'ab/{rn}.run'); S=snap(f'mv/{rn}.txt',[rows[a][2] for a in (11,12,13,14)])
def occ(): m=np.array(fram[0xa51:0x13ea+2]).astype(int); return sum(1 for j in range(0,64) if m[j*0x27]|m[j*0x27+1])
for a in (11,12,13,14):
    for inv in (0,1):
        F.f_load(S[rows[a][2]]); 
        if inv: fram[0xc5]=0x28; fram[0xea]=0; fram[0xeb]=2
        F.f_dead(); o=[occ()]
        for i,x in enumerate(int(v) for v in Bq[a]['play']):
            F.f_frame(x); o.append(occ())
        print(rows[a][0],'TEST inv' if inv else 'as is','slots used: max',max(o),'at',o.index(max(o)),'every 100:',o[::100])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python slots.py | cut -c1-600
```

<details><summary>Result</summary>

````text
Owner: Opus. Door tiles outside the map, found by placing him on every one (TEST, not a run). r/c = row/column of the 16-px map, rows below the real ones are leftover memory at $3000 + row*width + column. Type 1 = with animation, 2 = quick. Contents of that memory depend on what was loaded before, so check again after a route change.

```
0.8>0.1 (79 frames, 16x14, ) holes in the ceiling at columns []
0.8>0.0 (81 frames, 16x14, ) holes in the ceiling at columns []
0.0>6.0 (118 frames, 25x29, ) holes in the ceiling at columns []
     to 0.8 type 2: 10 | below: r166 c10 r167 c5 r169 c15 r171 c16 r172 c6 r174 c9
     to 5.0 type 2: 1 | below: r182 c12
d.0>d.1 (883 frames, 222x18, ) holes in the ceiling at columns []
     to 0.0 type 1: 1 | below: r69 c23
     to 0.0 type 2: 121 | below: r27 c67 r27 c69 r27 c78 r27 c79 r27 c80 r27 c81
     to d.1 type 2: 36 <== NEXT ROOM | below: r57 c54 r65 c198 r69 c47 r70 c92 r70 c171 r71 c98
     to d.4 type 2: 43 | below: r27 c59 r36 c149 r37 c7 r37 c103 r39 c63 r39 c159
d.1>d.2 (879 frames, 222x17, ) holes in the ceiling at columns []
     to 0.0 type 1: 1 | below: r69 c23
     to d.0 type 2: 36 | below: r57 c54 r65 c198 r69 c47 r70 c92 r70 c171 r71 c98
     to d.1 type 2: 121 | below: r27 c67 r27 c69 r27 c78 r27 c79 r27 c80 r27 c81
     to d.2 type 2: 43 <== NEXT ROOM | below: r27 c59 r36 c149 r37 c7 r37 c103 r39 c63 r39 c159
d.2>d.3 (741 frames, 190x20, ) holes in the ceiling at columns []
     to 0.0 type 1: 3 | below: r90 c115 r94 c100 r99 c43
     to 0.0 type 2: 122 | below: r31 c171 r31 c173 r31 c182 r31 c183 r31 c184 r31 c185
     to d.1 type 2: 43 | below: r31 c163 r42 c161 r43 c51 r43 c147 r45 c171 r46 c77
     to d.3 type 2: 36 <== NEXT ROOM | below: r66 c168 r76 c188 r80 c165 r82 c52 r82 c131 r83 c90
d.3>d.8 (3644 frames, 254x14, ) holes in the ceiling at columns []
     to 0.0 type 1: 2 | below: r31 c207 r33 c205
     to 0.0 type 2: 75 | below: r28 c130 r30 c136 r33 c111 r33 c203 r35 c147 r36 c15
     to d.2 type 2: 35 | below: r42 c7 r60 c125 r61 c138 r61 c217 r62 c112 r64 c79
     to d.8 type 2: 10 <== NEXT ROOM | below: r21 c25 r26 c189 r146 c67 r147 c57 r147 c59 r147 c61
d.8>d.9 (227 frames, 17x14, ) holes in the ceiling at columns []
7.0>7.7 (823 frames, 200x14, ) holes in the ceiling at columns []
     to 0.0 type 1: 3 | below: r78 c40 r96 c43 r101 c78
d.0 as is slots used: max 26 at 744 every 100: [2, 6, 6, 10, 7, 3, 4, 21, 21]
d.0 TEST inv slots used: max 26 at 744 every 100: [2, 18, 18, 22, 19, 14, 16, 21, 21]
d.1 as is slots used: max 27 at 670 every 100: [1, 16, 22, 18, 20, 16, 17, 25, 20]
d.1 TEST inv slots used: max 27 at 670 every 100: [1, 16, 22, 18, 20, 16, 17, 25, 20]
d.2 as is slots used: max 23 at 96 every 100: [4, 22, 18, 15, 5, 5, 7, 6]
d.2 TEST inv slots used: max 23 at 96 every 100: [4, 22, 18, 17, 17, 17, 19, 18]
d.3 as is slots used: max 27 at 558 every 100: [11, 21, 21, 18, 14, 19, 26, 19, 13, 14, 14, 13, 15, 18, 20, 17, 14, 15, 14, 17, 16, 17, 21, 16, 17, 19, 19, 18, 16, 17, 16, 15, 17, 20, 18, 18, 21]
d.3 TEST inv slots used: max 39 at 558 every 100: [11, 33, 33, 30, 26, 31, 37, 31, 25, 25, 26, 25, 26, 16, 14, 4, 5, 0, 0, 2, 11, 13, 12, 13, 13, 13, 15, 15, 13, 0, 6, 11, 14, 13, 12, 14, 13]
Shell cwd was reset to /w/project
````

</details>

**09:43 Opus**

d.0 has a door slot to **d.4**, a room the run never visits. I need the list of all rooms with their items and exits. I made room maps for the any% run, so I'll see what's left of that.

**09:43 Runs Bash**

```sh
cd /tmp/s; head -c 1800 rooms.py; echo; ls -d *room* out/*room* 2>/dev/null | head; grep -n "d\.4\|d\.5\|d\.6\|d\.7" /w/project/shared/notes/*.md /w/project/snes/NOTES.md | cut -c1-200 | head
```

<details><summary>Result</summary>

```text
import sys,os; from jd import *
import multiprocessing as mp
m=load('/w/lab/new/any.bk2')
def go(ar):
    a,r,d=ar; W=wram(); base=W[0x8a],W[0x8b]
    W[0x8c]=W[0x8a]; W[0x8a]=a; W[0x8b]=r; W[0x8d]=d; W[0x89]=2; ok=0
    pc=set()
    for i in range(360):
        J.j_frame(0)
        if i>70 and W[0xb4]==1 and W[0x89]==0 and W[0x8a]==a and W[0x8b]==r: ok+=1
        if ok>12: break
    return (a,r,d),dict(ok=ok>12,n=i,ram=W[:0x8000].copy(),pic=picture())
if __name__=='__main__':
    init()
    J.j_want(1,0)
    for i in range(780): J.j_frame(m[i])
    W=wram(); print('at',W[0x8a],W[0x8b],W[0x89],W[0xb4],W[0x6e],W[0x70])
    import pickle
    jobs=[(a,r,0) for a in range(15) for r in range(16)]
    with mp.get_context('fork').Pool(7,maxtasksperchild=1) as p: R=dict(p.imap_unordered(go,jobs,chunksize=1))
    pickle.dump(R,open('out/rooms.pkl','wb')); print(sum(v['ok'] for v in R.values()),'rooms load')
    sys.stdout.flush(); os._exit(0)

cmproom.py
fastroom.py
out/rooms.pkl
rooms.py
/w/project/shared/notes/junk-doors.md:48:     to d.4 type 2: 43 | below: r27 c59 r36 c149 r37 c7 r37 c103 r39 c63 r39 c159
Shell cwd was reset to /w/project
```

</details>

**09:43 Runs Bash**

```sh
cd /tmp/s; grep -n "STA \$8a$\|STA \$8b$\|STA \$8d$" dis.txt | cut -c1-40; cat > allit.py <<'E'
import pickle,numpy as np
R=pickle.load(open('out/rooms.pkl','rb')); nm={0x78:'SHOES',0x79:'HAT',0x7a:'INV',0x76:'heart?',0x7e:'sword'}
for (a,r,d),v in sorted(R.items()):
    if not v['ok']: continue
    m=v['ram'].astype(int); w=m[0x93]; h=m[0x95]
    if w<14: continue
    M=m[0x3000:0x3000+w*max(h,14)]; o=[]
    for t in (0x78,0x79,0x7a):
        p=np.nonzero(M==t)[0]; o+=[f"{nm[t]}({x//w},{x%w})" for x in p[:8]]
    if o: print(f'{a:x}.{r:x} {w}x{h}',' '.join(o))
print('d rooms',[(f'{r:x}',int(v['ram'][0x93]),int(v['ram'][0x95])) for (a,r,d),v in sorted(R.items()) if a==13 and v['ok']])
E
timeout 60 venv/bin/python allit.py | cut -c1-260 | head -60
```

<details><summary>Result</summary>

```text
[22 lines of game data left out]
0.4 16x14 SHOES(4,4)
0.5 23x16 HAT(4,18)
0.7 63x14 SHOES(3,3) SHOES(3,59)
0.8 16x14 SHOES(3,9)
1.0 100x40 HAT(25,4) INV(8,4)
1.1 100x40 HAT(25,4)
2.2 121x127 SHOES(9,24) SHOES(9,26) SHOES(9,34) SHOES(9,36) SHOES(33,48) SHOES(45,68) SHOES(46,13) SHOES(46,15) HAT(32,13) HAT(33,85) HAT(33,107) HAT(41,49) HAT(66,2) HAT(75,37) HAT(89,3) HAT(95,111) INV(5,50) INV(6,7) INV(7,86) INV(9,22) INV(23,111) INV(23,11
2.3 121x127 SHOES(9,24) SHOES(9,26) SHOES(9,34) SHOES(9,36) SHOES(33,48) SHOES(45,68) SHOES(46,13) SHOES(46,15) HAT(32,13) HAT(33,85) HAT(33,107) HAT(41,49) HAT(66,2) HAT(75,37) HAT(89,3) HAT(95,111) INV(5,50) INV(6,7) INV(7,86) INV(9,22) INV(23,111) INV(23,11
2.4 121x127 SHOES(9,24) SHOES(9,26) SHOES(9,34) SHOES(9,36) SHOES(33,48) SHOES(45,68) SHOES(46,13) SHOES(46,15) HAT(32,13) HAT(33,85) HAT(33,107) HAT(41,49) HAT(66,2) HAT(75,37) HAT(89,3) HAT(95,111) INV(5,50) INV(6,7) INV(7,86) INV(9,22) INV(23,111) INV(23,11
2.5 121x127 SHOES(9,24) SHOES(9,26) SHOES(9,34) SHOES(9,36) SHOES(33,48) SHOES(45,68) SHOES(46,13) SHOES(46,15) HAT(32,13) HAT(33,85) HAT(33,107) HAT(41,49) HAT(66,2) HAT(75,37) HAT(89,3) HAT(95,111) INV(5,50) INV(6,7) INV(7,86) INV(9,22) INV(23,111) INV(23,11
2.6 121x127 SHOES(9,24) SHOES(9,26) SHOES(9,34) SHOES(9,36) SHOES(33,48) SHOES(45,68) SHOES(46,13) SHOES(46,15) HAT(32,13) HAT(33,85) HAT(33,107) HAT(41,49) HAT(66,2) HAT(75,37) HAT(89,3) HAT(95,111) INV(5,50) INV(6,7) INV(7,86) INV(9,22) INV(23,111) INV(23,11
2.7 121x127 SHOES(9,24) SHOES(9,26) SHOES(9,34) SHOES(9,36) SHOES(33,48) SHOES(45,68) SHOES(46,13) SHOES(46,15) HAT(32,13) HAT(33,85) HAT(33,107) HAT(41,49) HAT(66,2) HAT(75,37) HAT(89,3) HAT(95,111) INV(5,50) INV(6,7) INV(7,86) INV(9,22) INV(23,111) INV(23,11
2.8 121x127 SHOES(9,24) SHOES(9,26) SHOES(9,34) SHOES(9,36) SHOES(33,48) SHOES(45,68) SHOES(46,13) SHOES(46,15) HAT(32,13) HAT(33,85) HAT(33,107) HAT(41,49) HAT(66,2) HAT(75,37) HAT(89,3) HAT(95,111) INV(5,50) INV(6,7) INV(7,86) INV(9,22) INV(23,111) INV(23,11
2.9 121x127 SHOES(9,24) SHOES(9,26) SHOES(9,34) SHOES(9,36) SHOES(33,48) SHOES(45,68) SHOES(46,13) SHOES(46,15) HAT(32,13) HAT(33,85) HAT(33,107) HAT(41,49) HAT(66,2) HAT(75,37) HAT(89,3) HAT(95,111) INV(5,50) INV(6,7) INV(7,86) INV(9,22) INV(23,111) INV(23,11
2.a 121x127 SHOES(9,24) SHOES(9,26) SHOES(9,34) SHOES(9,36) SHOES(33,48) SHOES(45,68) SHOES(46,13) SHOES(46,15) HAT(32,13) HAT(33,85) HAT(33,107) HAT(41,49) HAT(66,2) HAT(75,37) HAT(89,3) HAT(95,111) INV(5,50) INV(6,7) INV(7,86) INV(9,22) INV(23,111) INV(23,11
2.b 121x127 SHOES(9,24) SHOES(9,26) SHOES(9,34) SHOES(9,36) SHOES(33,48) SHOES(45,68) SHOES(46,13) SHOES(46,15) HAT(32,13) HAT(33,85) HAT(33,107) HAT(41,49) HAT(66,2) HAT(75,37) HAT(89,3) HAT(95,111) INV(5,50) INV(6,7) INV(7,86) INV(9,22) INV(23,111) INV(23,11
2.c 121x127 SHOES(9,24) SHOES(9,26) SHOES(9,34) SHOES(9,36) SHOES(33,48) SHOES(45,68) SHOES(46,13) SHOES(46,15) HAT(32,13) HAT(33,85) HAT(33,107) HAT(41,49) HAT(66,2) HAT(75,37) HAT(89,3) HAT(95,111) INV(5,50) INV(6,7) INV(7,86) INV(9,22) INV(23,111) INV(23,11
2.d 121x127 SHOES(9,24) SHOES(9,26) SHOES(9,34) SHOES(9,36) SHOES(33,48) SHOES(45,68) SHOES(46,13) SHOES(46,15) HAT(32,13) HAT(33,85) HAT(33,107) HAT(41,49) HAT(66,2) HAT(75,37) HAT(89,3) HAT(95,111) INV(5,50) INV(6,7) INV(7,86) INV(9,22) INV(23,111) INV(23,11
2.e 121x127 SHOES(9,24) SHOES(9,26) SHOES(9,34) SHOES(9,36) SHOES(33,48) SHOES(45,68) SHOES(46,13) SHOES(46,15) HAT(32,13) HAT(33,85) HAT(33,107) HAT(41,49) HAT(66,2) HAT(75,37) HAT(89,3) H
… 22 more lines
```

</details>

**09:43 Opus**

Nearest invincibility is d.0's. The new thing is d.4, reachable from d.0 by a real door slot. I'll read the door table to see where d.4 leads.

**09:43 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00bbd3" dis.txt | cut -d: -f1); sed -n "$L,$((L+52))p" dis.txt | cut -c1-34 | paste - - - - - - -; cat > d4look.py <<'E'
import pickle,numpy as np
R=pickle.load(open('out/rooms.pkl','rb')); v=R[(13,4,0)]; m=v['ram'].astype(int); print('d.4 ok',v['ok'],'size',m[0x93],m[0x95],'at',m[0x6e],m[0x70]); w=m[0x93]
for r in range(min(m[0x95],30)): print('%2d '%r+' '.join('..' if m[0x400+t]==0 and t<0x70 else 't%x'%(t&15) if 0x70<=t<0x80 else '##' if m[0x400+t]==2 else '%02x'%m[0x400+t] for t in m[0x3000+r*w:0x3000+r*w+min(w,45)]))
from PIL import Image
E
timeout 60 venv/bin/python d4look.py 2>&1 | cut -c1-200 | head -34
```

<details><summary>Result</summary>

```text
[8 lines of game data left out]
d.4 ok True size 17 14 at 248 239
 0 ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ##
 1 ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ##
 2 ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ##
 3 ## ## ## ## .. .. .. .. .. .. .. .. .. .. ## ## ##
 4 ## ## ## ## .. t0 t0 t0 t0 t0 t0 t0 t0 .. ## ## ##
 5 ## ## ## ## .. .. .. .. .. .. .. .. .. .. ## ## ##
 6 ## ## ## ## .. t0 t0 t0 t0 t0 t0 t0 t0 .. ## ## ##
 7 ## ## ## ## .. .. .. .. .. .. .. .. .. .. .. .. ..
 8 ## ## ## ## .. t0 t0 t0 t0 t0 t0 t0 t0 .. .. .. ..
 9 ## ## ## ## .. .. .. .. .. .. .. .. .. .. .. .. ..
10 ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ##
11 ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ##
12 ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ##
13 ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ##
Shell cwd was reset to /w/project
```

</details>

**09:43 Opus**

The door targets of each room are 8 bytes at `$1411`. So I can print the whole graph around the d rooms.

**09:43 Runs Bash**

```sh
cd /tmp/s; cat > doorg.py <<'E'
import pickle
R=pickle.load(open('out/rooms.pkl','rb')); G={}
for (a,r,d),v in sorted(R.items()):
    if v['ok'] and 14<=v['ram'][0x93] : G[f'{a:x}.{r:x}']=[f'{int(x)>>4:x}.{int(x)&15:x}' for x in v['ram'][0x1411:0x1419]]
for k in G:
    if k[0]=='d' and int(k[2],16)<11: print(k,G[k])
for t in ('d.1','d.2','d.3','d.4','d.8'): print('to',t,'from',[(k,[i for i,x in enumerate(g) if x==t]) for k,g in G.items() if t in g and k!=t][:14])
E
timeout 60 venv/bin/python doorg.py | cut -c1-420; sed -n "$(grep -n '^00bb99' dis.txt | cut -d: -f1),+22p" dis.txt | cut -c1-34 | paste - - - - - -; L=$(grep -n '^00c1c9\|^00c1d' dis.txt | head -1 | cut -d: -f1); sed -n "$L,$((L+40))p" dis.txt | cut -c1-34 | paste - - - - - -
```

<details><summary>Result</summary>

```text
d.0 ['a.4', '0.0', '0.0', '0.0', 'd.4', 'd.1', '0.0', '0.0']
d.1 ['d.5', '0.0', 'd.7', '0.0', 'd.2', 'd.0', 'd.1', 'd.1']
d.2 ['d.6', '0.0', '0.0', '0.0', 'd.1', 'd.3', '0.0', '0.0']
d.3 ['d.8', '0.0', '0.0', '0.0', '0.0', 'd.2', '0.0', '0.0']
d.4 ['0.0', '0.0', '0.0', '0.0', 'd.0', '0.0', '0.0', '0.0']
d.5 ['d.1', 'd.1', '0.0', '0.0', '0.0', '0.0', '0.0', '0.0']
d.6 ['0.0', '0.0', '0.0', '0.0', '0.0', '0.0', 'd.2', 'd.2']
d.7 ['0.0', '0.0', 'd.1', '0.0', '0.0', '0.0', '0.0', '0.0']
d.8 ['0.0', '0.0', '0.0', '0.0', 'd.9', '0.0', '0.0', '0.0']
d.9 ['0.0', '0.0', '0.0', '0.0', 'd.8', '0.0', '0.0', '0.0']
d.a ['1.3', '1.3', '1.3', '1.3', '1.3', '1.3', '1.3', '1.3']
to d.1 from [('d.0', [5]), ('d.2', [4]), ('d.5', [0, 1]), ('d.7', [2])]
to d.2 from [('d.1', [4]), ('d.3', [5]), ('d.6', [6, 7])]
to d.3 from [('d.2', [5])]
to d.4 from [('d.0', [4])]
to d.8 from [('d.3', [0]), ('d.9', [4])]
[11 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**09:43 Opus thinks**

> Side rooms d.5 and d.6 both loop back to earlier rooms through different doors, so one may be a shortcut. I'm loading each room by each door on the judge's test and checking where each one ends up.

**09:43 Runs Bash**

```sh
cd /tmp/s; cat > ents.py <<'E'
import sys,os; import rooms; from jd import *
import multiprocessing as mp,pickle
J_=sys.argv[1].split(',')
def go(ar):
    k,v=rooms.go(ar); m=v['ram'].astype(int); return ar,v['ok'],(m[0x6e]|m[0x6f]<<8)+(m[0x9b]|m[0x9c]<<8),(m[0x70]|m[0x71]<<8)+(m[0x9d]|m[0x9e]<<8)
if __name__=='__main__':
    rooms.init() if hasattr(rooms,'init') else init(); J.j_want(1,0)
    for i in range(780): J.j_frame(rooms.m[i])
    jobs=[(int(x.split('.')[0],16),int(x.split('.')[1],16),d) for x in J_ for d in range(8)]
    with mp.get_context('fork').Pool(3,maxtasksperchild=1) as p: R=p.map(go,jobs,chunksize=1)
    for x in J_: print(x,[(ar[2],a,b) if ok else (ar[2],'-') for ar,ok,a,b in R if f'{ar[0]:x}.{ar[1]:x}'==x])
    sys.stdout.flush(); os._exit(0)
E
grep -n "NOASLR" rooms.py jd.py | head -3; time NOASLR=1 timeout 110 setarch -R venv/bin/python ents.py d.0,d.1,d.2,d.3,d.5,d.6,d.7,d.4 2>&1 | tail -12
```

<details><summary>Result</summary>

```text
d.0 [(0, np.int64(57), np.int64(224)), (1, np.int64(4073), np.int64(16)), (2, np.int64(4073), np.int64(16)), (3, np.int64(4073), np.int64(16)), (4, np.int64(65545), np.int64(32)), (5, np.int64(3497), np.int64(224)), (6, np.int64(4073), np.int64(16)), (7, np.int64(4073), np.int64(16))]
d.1 [(0, np.int64(89), np.int64(208)), (1, np.int64(89), np.int64(48)), (2, np.int64(217), np.int64(48)), (3, np.int64(4073), np.int64(16)), (4, np.int64(3497), np.int64(208)), (5, '-'), (6, np.int64(2185), np.int64(208)), (7, np.int64(1353), np.int64(208))]
d.2 [(0, np.int64(4073), np.int64(16)), (1, np.int64(4073), np.int64(16)), (2, np.int64(4073), np.int64(16)), (3, np.int64(4073), np.int64(16)), (4, '-'), (5, np.int64(2921), np.int64(256)), (6, np.int64(625), np.int64(32)), (7, np.int64(625), np.int64(256))]
d.3 [(0, np.int64(65528), np.int64(65519)), (1, np.int64(65528), np.int64(65519)), (2, np.int64(65528), np.int64(65519)), (3, np.int64(65528), np.int64(65519)), (4, np.int64(65528), np.int64(65519)), (5, np.int64(25), np.int64(128)), (6, np.int64(65528), np.int64(65519)), (7, np.int64(65528), np.int64(65519))]
d.5 [(0, np.int64(73), np.int64(176)), (1, np.int64(65528), np.int64(65519)), (2, np.int64(65528), np.int64(65519)), (3, np.int64(65528), np.int64(65519)), (4, np.int64(65528), np.int64(65519)), (5, np.int64(65528), np.int64(65519)), (6, np.int64(65528), np.int64(65519)), (7, np.int64(65528), np.int64(65519))]
d.6 [(0, np.int64(121), np.int64(32)), (1, np.int64(65528), np.int64(65505)), (2, np.int64(65528), np.int64(65505)), (3, np.int64(65528), np.int64(65505)), (4, np.int64(65528), np.int64(65505)), (5, np.int64(65528), np.int64(65505)), (6, np.int64(65528), np.int64(65505)), (7, np.int64(65528), np.int64(65505))]
d.7 [(0, np.int64(65528), np.int64(65519)), (1, np.int64(65528), np.int64(65519)), (2, np.int64(41), np.int64(96)), (3, np.int64(65528), np.int64(65519)), (4, np.int64(65528), np.int64(65519)), (5, np.int64(65528), np.int64(65519)), (6, np.int64(65528), np.int64(65519)), (7, np.int64(65528), np.int64(65519))]
d.4 [(0, np.int64(65528), np.int64(65519)), (1, np.int64(65528), np.int64(65519)), (2, np.int64(65528), np.int64(65519)), (3, np.int64(65528), np.int64(65519)), (4, np.int64(217), np.int64(128)), (5, np.int64(65528), np.int64(65519)), (6, np.int64(65528), np.int64(65519)), (7, np.int64(65528), np.int64(65519))]

real	0m10.122s
user	0m24.834s
sys	0m1.518s
Shell cwd was reset to /w/project
```

</details>

**09:44 Opus**

d.1 has two doors that lead **back into d.1 itself**, at x 1353 and x 2185. That's an 832-pixel jump. I'll check where those doors are in the map and what else is in the d rooms.

**09:44 Runs Bash**

```sh
cd /tmp/s; cat > dkinds.py <<'E'
import pickle,numpy as np,sys
R=pickle.load(open('out/rooms.pkl','rb'))
for rm in sys.argv[1].split(','):
    a,r=[int(x,16) for x in rm.split('.')]; m=R[(a,r,0)]['ram'].astype(int); w=m[0x93]; h=m[0x95]; K={}
    for rr in range(h):
        for c in range(w):
            t=m[0x3000+rr*w+c]; k=m[0x400+t]
            if k in range(0x10,0x2a) or k==1 or k==0x7c: K.setdefault(int(k),[]).append((rr,c))
    print(rm,w,h,{f'{k:02x}':(len(v),v[:14]) for k,v in sorted(K.items())})
E
timeout 60 venv/bin/python dkinds.py d.0,d.1,d.2,d.3 | cut -c1-900; L=$(grep -n '^00bc31\|^00bc2e' dis.txt | head -1 | cut -d: -f1); sed -n "$L,$((L+62))p" dis.txt | cut -c1-34 | paste - - - - - -
```

<details><summary>Result</summary>

```text
d.0 222 18 {'01': (308, [(3, 18), (3, 19), (3, 135), (3, 136), (3, 137), (3, 138), (3, 139), (3, 140), (4, 20), (4, 21), (4, 200), (4, 201), (5, 14), (5, 15)])}
d.1 222 17 {'01': (354, [(3, 44), (3, 45), (3, 46), (3, 47), (3, 48), (3, 49), (3, 145), (3, 146), (3, 147), (3, 148), (3, 154), (3, 155), (3, 156), (3, 157)])}
d.2 190 20 {'01': (224, [(4, 40), (4, 41), (4, 50), (4, 51), (4, 71), (4, 72), (4, 73), (4, 74), (4, 75), (4, 76), (4, 77), (4, 78), (4, 131), (4, 132)])}
d.3 254 14 {'01': (6, [(7, 2), (7, 3), (7, 4), (7, 249), (7, 250), (7, 251)])}
[11 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**09:44 Runs Bash**

```sh
cd /tmp/s; sed -i 's/k=m\[0x400+t\]$/k=t/; s/range(0x10,0x2a) or k==1 or k==0x7c/range(0x18,0x2a) or k in (0x7c,0x7b,0x7d)/' dkinds.py; timeout 60 venv/bin/python dkinds.py d.0,d.1,d.2,d.3,d.4,d.5,d.6,d.7,d.8 | cut -c1-900
```

<details><summary>Result</summary>

```text
d.0 222 18 {'18': (1, [(15, 5)]), '24': (3, [(1, 0), (2, 0), (3, 0)]), '25': (3, [(13, 221), (14, 221), (15, 221)]), '7c': (4, [(5, 65), (6, 65), (7, 65), (8, 65)])}
d.1 222 17 {'18': (1, [(14, 7)]), '1a': (1, [(4, 15)]), '24': (3, [(12, 221), (13, 221), (14, 221)]), '25': (3, [(12, 0), (13, 0), (14, 0)]), '26': (2, [(13, 89), (14, 89)]), '27': (2, [(13, 135), (14, 135)]), '7c': (8, [(1, 120), (2, 120), (3, 120), (4, 120), (5, 120), (6, 120), (7, 120), (8, 120)])}
d.2 190 20 {'1d': (1, [(17, 184)]), '24': (3, [(15, 0), (16, 0), (17, 0)]), '28': (2, [(3, 40), (3, 41)]), '7c': (11, [(1, 108), (2, 108), (3, 108), (4, 108), (5, 108), (6, 108), (7, 108), (8, 108), (9, 108), (10, 108), (11, 108)])}
d.3 254 14 {'18': (1, [(9, 250)]), '1d': (1, [(9, 3)])}
d.4 17 14 {'24': (3, [(7, 16), (8, 16), (9, 16)])}
d.5 26 15 {'18': (1, [(12, 6)]), '19': (1, [(5, 6)])}
d.6 16 16 {'26': (2, [(0, 8), (0, 9)]), '27': (2, [(15, 1), (15, 2)])}
d.7 60 14 {'1a': (2, [(7, 4), (7, 55)])}
d.8 17 14 {'24': (4, [(8, 16), (9, 16), (10, 16), (11, 16)])}
Shell cwd was reset to /w/project
```

</details>

**09:44 Opus thinks**

> Two doors in room d.1 lead back into the same room, with column 89 taking him 760 pixels further on. A door like that costs about 72 frames and saves 190, so I'm checking the spot now.

**09:44 Runs Bash**

```sh
cd /tmp/s; cat > d1map.py <<'E'
import pickle,numpy as np,sys
R=pickle.load(open('out/rooms.pkl','rb')); m=R[(13,1,0)]['ram'].astype(int); w=222
def g(t): 
    k=m[0x400+t]
    return 'DD' if 0x18<=t<0x2a else 't%x'%(t&15) if 0x70<=t<0x80 else '..' if k==0 else '##' if k==2 else '%02x'%k
for a,b in ((78,102),(124,146)):
    print('cols',a,b-1)
    for r in range(0,17): print('%2d '%r+' '.join(g(m[0x3000+r*w+c]) for c in range(a,b)))
E
timeout 60 venv/bin/python d1map.py; cat > d1path.py <<'E'
from phz import *
rn='f2';k=12; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
F.f_load(s); F.f_dead(); o=[]
for i,x in enumerate(q):
    F.f_frame(x); f=feat()
    if 1150<int(f[0])<2300 and i%8==0: o.append(f"{i} {int(f[0])},{int(f[1])}v{int(f[2])}")
print(len(q),' '.join(o)); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python d1path.py
```

<details><summary>Result</summary>

```text
cols 78 101
 0 ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ##
 1 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 2 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 3 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 4 .. .. 01 01 01 01 01 01 .. .. .. .. .. .. .. .. .. .. .. 01 01 01 01 01
 5 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 01 01 01 01 .. .. .. .. ..
 6 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 7 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 8 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 9 01 01 01 01 01 01 01 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
10 .. .. .. .. .. .. .. .. .. ## ## ## ## ## .. .. .. .. .. .. .. .. .. ..
11 01 01 01 01 01 01 01 01 01 ## ## ## ## ## .. .. .. .. .. .. .. .. .. ..
12 .. .. .. .. .. .. .. .. .. ## ## ## ## ## .. .. .. .. .. .. .. .. .. ..
13 .. 01 01 01 01 01 01 01 01 .. .. DD ## ## .. .. .. .. .. .. 01 01 01 01
14 .. .. .. .. .. .. .. .. .. .. .. DD ## ## .. .. .. .. .. .. .. .. .. ..
15 ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ##
16 ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ##
cols 124 145
 0 ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ##
 1 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 2 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 3 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 01
 4 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 5 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 6 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 7 .. .. 01 01 01 01 01 01 .. .. .. .. .. .. .. .. .. 01 01 01 01 ..
 8 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 9 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
10 .. .. .. .. .. .. .. .. .. ## ## ## ## ## .. .. .. .. .. .. .. ..
11 .. .. .. .. .. .. .. .. .. ## ## ## ## ## 01 01 01 01 01 01 01 01
12 .. .. .. .. .. .. .. .. .. ## ## ## ## ## .. .. .. .. .. .. .. ..
13 01 01 01 01 01 01 01 .. .. ## ## DD .. .. 01 01 01 01 01 01 01 01
14 .. .. .. .. .. .. .. .. .. ## ## DD .. .. .. .. .. .. .. .. .. ..
15 ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ##
16 ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ##
879 288 1164,111v4 296 1196,112v4 304 1228,88v4 312 1260,68v4 320 1292,66v4 328 1324,79v4 336 1356,107v4 344 1388,128v4 352 1420,128v4 360 1452,128v4 368 1484,103v4 376 1516,94v4 384 1548,98v4 392 1580,119v4 400 1612,151v4 408 1644,151v4 416 1676,153v4 424 1708,173v4 432 1740,160v4 440 1772,142v4 448 1804,141v4 456 1836,134v4 464 1868,128v4 472 1900,128v4 480 1932,128v4 488 1964,108v4 496 1996,82v…
Shell cwd was reset to /w/project
```

</details>

**09:44 Opus thinks**

> A tunnel under the block at columns 87 to 91 leads through a door to column 136 of the same room, saving about 194 frames of walking for roughly 72 frames of loading. I'm searching every room on the route for similar in-map doors next.

**09:44 Runs Bash**

```sh
cd /tmp/s; timeout 60 /w/project/shared/bin/team say - <<'E'
Two more things from the same dig, both from the game's own door table (8 targets per room at $1411..$1418):
1. d.1 has a hidden passage INSIDE the room: tunnel under the block at columns 87-91 (rows 13/14), touch door at column 89, and he comes out at x 2185, y 208 of the same room. 777 pixels = 194 frames, for about 72 frames of loading. The known run walks past it. I'm building it now, expect about -100.
2. Tile 79 is the FEZ (the flying hat): endless flight in the room where he takes it, then 256 frames in the NEXT room ($64: set to 64 at the door, minus 1 every 4th frame), then gone. It hangs in 6.4 (row 6 col 99, row 9 col 28) and d.1 (row 2 col 52). Shoes are tile 78, invincibility 7A.
I'm listing all doors inside the maps of all rooms on our route now, to find more passages like the one in d.1.
E
cat > passages.py <<'E'
import pickle,sys
R=pickle.load(open('out/rooms.pkl','rb')); res=pickle.load(open('ab/f2.res','rb'))['rows']; route=[r[0] for r in res]; seen=[]
def slot(t): return t&7 if 0x18<=t<0x28 else t&1
for i,rm in enumerate(route):
    if rm in seen: continue
    seen.append(rm); a,r=[int(x,16) for x in rm.split('.')]; v=R.get((a,r,0))
    if not v or not v['ok']: print(rm,'no map'); continue
    m=v['ram'].astype(int); w=m[0x93]; h=m[0x95]; K={}
    for rr in range(h):
        for c in range(w):
            t=int(m[0x3000+rr*w+c])
            if 0x18<=t<0x2a: K.setdefault(t,[]).append((rr,c))
    nx={route[j+1] for j in range(len(route)-1) if route[j]==rm}; o=[]
    for t,p in sorted(K.items()):
        g=int(m[0x1411+slot(t)]); g=f'{g>>4:x}.{g&15:x}'; o.append(('>>' if g in nx else 'SELF' if g==rm else '')+f'{g} {t:02x}@r{p[0][0]}c{p[0][1]}')
    print(rm,f'{w}x{h}',' '.join(o))
E
timeout 60 venv/bin/python passages.py | cut -c1-330
```

<details><summary>Result</summary>

```text
sent as 122
0.0 25x29 1.0 18@r26c12 >>2.0 19@r21c3 >>3.0 1a@r21c21 >>6.6 1b@r16c12 >>5.0 1c@r11c21 >>6.0 1d@r11c3 >>7.0 1e@r6c12 >>0.8 1f@r26c3
0.8 16x14 >>0.1 1e@r4c3 >>0.0 1f@r11c3
0.1 43x19 0.2 18@r16c3 0.3 19@r11c12 0.6 1a@r6c21 0.5 1b@r11c30 0.4 1c@r16c39 >>0.8 1e@r16c21
6.0 255x14 0.0 1d@r11c5 6.1 22@r7c188 6.1 23@r7c198 >>a.0 24@r5c254
a.0 255x14 6.0 24@r5c0 >>6.2 25@r2c254 a.1 26@r1c234 a.1 27@r0c227
6.2 255x15 >>a.2 24@r6c254 a.0 25@r2c0 6.3 26@r14c176
a.2 255x14 6.2 24@r7c0 >>6.4 25@r9c254 a.3 26@r1c254
6.4 255x14 >>a.4 24@r8c254 a.2 25@r10c0
a.4 255x14 >>d.0 18@r9c249 6.4 24@r9c0 a.5 26@r9c144
d.0 222x18 a.4 18@r15c5 d.4 24@r1c0 >>d.1 25@r13c221
d.1 222x17 d.5 18@r14c7 d.7 1a@r4c15 >>d.2 24@r12c221 d.0 25@r12c0 SELFd.1 26@r13c89 SELFd.1 27@r13c135
d.2 190x20 >>d.3 1d@r17c184 d.1 24@r15c0 d.6 28@r3c40
d.3 254x14 >>d.8 18@r9c250 d.2 1d@r9c3
d.8 17x14 >>d.9 24@r8c16
d.9 17x14 >>0.0 1d@r11c11 d.8 24@r8c0
7.0 200x14 7.e 18@r8c195 0.0 1e@r6c4 >>7.7 1f@r5c195
7.7 18x14 >>7.3 1d@r8c12 7.0 1f@r8c5
7.3 200x14 >>7.e 1d@r7c4 >>7.e 1e@r7c195 7.b 1f@r4c195
7.e 20x80 7.0 18@r70c5 7.1 19@r77c5 7.1 1a@r48c3 7.2 1b@r54c16 7.2 1c@r34c5 7.3 1d@r34c14 7.3 1e@r6c3 >>7.4 1f@r6c16
7.4 140x14 7.a 18@r3c135 >>7.9 19@r6c135 7.e 1f@r7c4
7.9 16x20 >>0.0 1e@r18c5 7.8 28@r17c10
5.0 31x14 0.0 1c@r7c15 >>5.2 25@r9c30 >>5.1 26@r9c0
5.1 45x14 >>5.3 18@r5c6 5.0 26@r9c44
5.3 255x14 5.1 18@r11c4 >>5.4 24@r9c254
5.4 255x14 5.3 24@r7c0 >>5.5 25@r7c254
5.5 255x14 >>5.6 24@r6c254 5.4 25@r9c0
5.6 255x14 5.5 24@r4c0 >>5.7 25@r5c254
5.7 222x15 >>5.9 18@r12c215 5.8 24@r12c220 5.6 25@r10c0 5.8 26@r0c214
5.9 17x14 5.c 24@r9c16
4.a 18x14 >>0.0 18@r11c3 f.f 19@r11c14 4.b 27@r9c0
5.2 61x30 5.a 24@r6c0 5.0 25@r25c0 5.b 26@r1c60 5.b 27@r22c60 >>9.0 28@r18c50
9.0 17x62 4.0 24@r0c7 >>9.2 25@r56c16 9.1 26@r19c16
9.2 255x15 >>9.3 24@r5c254 9.0 25@r6c0 9.1 27@r0c82
9.3 21x62 9.2 24@r41c0 >>9.4 25@r14c20
9.4 255x14 9.5 24@r8c254 9.3 25@r2c0 >>9.a 26@r2c254
9.a 255x14 >>9.e 24@r3c254 9.9 25@r8c0
9.e 28x15 9.d 25@r6c27
3.0 255x14 3.1 18@r6c251 0.0 1a@r6c3 SELF3.0 1b@r11c3 SELF3.0 1c@r11c251 >>3.5 1d@r11c235 3.d 26@r10c116 3.d 27@r7c116 3.e 29@r9c44
3.5 255x14 >>3.6 18@r4c21 3.0 19@r7c3 3.4 1a@r10c249 3.8 1b@r4c249 3.9 24@r13c196 3.9 25@r13c206
… 27 more lines
```

</details>

**09:45 Opus thinks**

> Found a second passage in 9.0 that runs through 9.1 into the middle of 9.2, plus another in 3.0 and a door from 7.0 to the tower 7.e. I'm now mapping where every door in the game leads and starting work on the d.1 passage.

**09:45 Runs Bash**

```sh
cd /tmp/s; cat > entsall.py <<'E'
import sys,os; import rooms; from jd import *; import ents_core
E
rm entsall.py; cat > entsall.py <<'E'
import sys,os; import rooms; from jd import *
import multiprocessing as mp,pickle
def slot(t): return t&7 if 0x18<=t<0x28 else t&1
def go(ar):
    k,v=rooms.go(ar); m=v['ram'].astype(int); return ar,v['ok'],(m[0x6e]|m[0x6f]<<8)+(m[0x9b]|m[0x9c]<<8)&0xffff,(m[0x70]|m[0x71]<<8)+(m[0x9d]|m[0x9e]<<8)&0xffff
if __name__=='__main__':
    R=pickle.load(open('out/rooms.pkl','rb')); need=set()
    for (a,r,d),v in R.items():
        if not v['ok']: continue
        m=v['ram'].astype(int); w=m[0x93]; h=m[0x95]
        if w<14 or w*h>14000: continue
        if (a==2 and r>1) or (a==6 and r>6) or (a==12 and r>10) or (a==14 and r>2): continue
        for t in set(int(x) for x in m[0x3000:0x3000+w*h] if 0x18<=x<0x2a):
            g=int(m[0x1411+slot(t)]); need.add((g>>4,g&15,slot(t)))
    print(len(need),'arrivals',flush=True)
    init(); J.j_want(1,0)
    for i in range(780): J.j_frame(rooms.m[i])
    E={}
    with mp.get_context('fork').Pool(3,maxtasksperchild=1) as p:
        for ar,ok,x,y in p.imap_unordered(go,sorted(need),chunksize=1):
            E[ar]=(ok,int(x),int(y)); pickle.dump(E,open('out/ents.pkl','wb'))
    print('done',len(E),flush=True); os._exit(0)
E
NOASLR=1 nohup timeout 900 setarch -R venv/bin/python entsall.py > entsall.log 2>&1 &
cd /tmp/s; cat > lens.py <<'E'
import pickle
r=pickle.load(open('ab/f2.res','rb'))['rows']; print(' '.join(f"{i}:{x[0]}={x[3]-x[2]}+{(r[i+1][2]-x[3]) if i+1<len(r) else 0}" for i,x in enumerate(r)))
E
timeout 20 venv/bin/python lens.py; cat > showmap.py <<'E'
"""showmap.py room c0 c1 r0 r1"""
import pickle,sys
R=pickle.load(open('out/rooms.pkl','rb')); a,r=[int(x,16) for x in sys.argv[1].split('.')]; c0,c1,r0,r1=map(int,sys.argv[2:6]); m=R[(a,r,0)]['ram'].astype(int); w=m[0x93]
def g(t):
    k=m[0x400+t]; return 'D%x'%(t&15) if 0x18<=t<0x2a else 't%x'%(t&15) if 0x70<=t<0x80 else '. ' if k==0 else '##' if k==2 else '%02x'%k
for y in range(r0,r1): print('%2d '%y+''.join(g(m[0x3000+y*w+c]) for c in range(c0,min(c1,w))))
E
timeout 20 venv/bin/python showmap.py 9.1 0 59 0 61
```

<details><summary>Result</summary>

```text
Traceback (most recent call last):
  File "/tmp/s/lens.py", line 2, in <module>
    r=pickle.load(open('ab/f2.res','rb'))['rows']; print(' '.join(f"{i}:{x[0]}={x[3]-x[2]}+{(r[i+1][2]-x[3]) if i+1<len(r) else 0}" for i,x in enumerate(r)))
                                                         ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/s/lens.py", line 2, in <genexpr>
    r=pickle.load(open('ab/f2.res','rb'))['rows']; print(' '.join(f"{i}:{x[0]}={x[3]-x[2]}+{(r[i+1][2]-x[3]) if i+1<len(r) else 0}" for i,x in enumerate(r)))
                                                                                ~~~~^~~~~
TypeError: unsupported operand type(s) for -: 'NoneType' and 'int'
 0 ######################################################################################################################
 1 ######################################################################################################################
 2 ##################. . . . . . . . ########################. . . . . . . . ####. . . . . . . . . . . . tc. . . . . ####
 3 ##########. . . . . . . . . . . . . . . . . . . ##########. t3. . . . . . . . . . . . . . . . . . . . tc. . . . . ####
 4 ##########. . . . . . . . . . . . . . . . t0. . ##########. . . . . . . . . . . . . . . . . . . . . . tc. . . . . ####
 5 ##########. . . . . . . . . . . . . . . t0. t0. ####################. . . . . . . . . . . . . . . . . tc. . . . . ####
 6 D6. . . . . . . . . . . . . . . . . . . . t0. . ####################. . . . . . . . . . . . . . . . . tc. . . . . ####
 7 D6. . . . . . . . . . 92##########. . . . . . . ####################. . . . . . . . . . . . . . . . . . . . . . . ####
 8 D6. . . . . . . . . 92##############################################. . . . . . . . . . . . . . . 92##########. . ####
 9 ##########93. . . . ################################################. . . . . . . . . . . . . . 92############. . ####
[8 lines of game data left out]
18 ########. . ##################. . ########. . . . tc. . . ######. . . . . . . . . . . . . . . . ############. t1. ####
19 ########. . . . . . . . . . . . . . . . . . . . . tc. . . ######. . . . . . . . . . . . t6. . . ############. . . ####
[20 lines of game data left out]
40 ######. . . . . . . . . . . . . ########. . . . . . . . . . . . ########93. . . . . . . ##########. . . . . . . . ####
41 ######. . . . . . . . . . . . . ####. . . . . . . . . . . . . . . . ######93. . . . . . ######. . . . . . . . . . ####
42 ######. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ########. . . . . 92######. . . . . . . . 92######
43 ######. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . tc. . . . . . 92########. . . . . . . 92########
44 ######. . . . . . . . . . . . . . . . . . . . . . . . . 92####93. . . tc. . . . . . ##########. . . . . . . ##########
45 ######. . ####################93. . . . . . . . . . . 92########93. . . . . . . . . ##########. . . . . . 92##########
46 ######. . ######################93. . . . . 92############################93. . . . ######. . . . . . . 92############
47 ######. . ########################93. . . 92################################93. . . ######. . . . . . . ##############
48 ######. . ####################################################################. . . ######. . . . . . . ##############
49 ######. . . . . . . . . . ##############################. . . . . . ##########. . . ######. . . . . . . ##########
… 4 more lines
```

</details>

**09:45 Opus thinks**

> 9.1 is a long maze that's roughly break-even on frames unless he can fall through it, so I'll measure the certain passage in d.1 first with a path from real buttons.

**09:45 Runs Bash**

```sh
cd /tmp/s; sed -i 's/x\[3\]-x\[2\]/(x[3] or 0)-(x[2] or 0)/; s/r\[i+1\]\[2\]-x\[3\]/(r[i+1][2] or 0)-(x[3] or 0)/' lens.py; timeout 20 venv/bin/python lens.py; tail -2 entsall.log; cat > d1p.py <<'E'
from phz import *
rn='f2';k=12; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
R=8;D=2;B=1<<7
F.f_load(s); F.f_dead(); o=[]; C={}
for i,x in enumerate(q[:352]):
    C[i]=csave(); F.f_frame(x); f=feat()
    if i%16==0 : o.append(f"{i} {int(f[0])},{int(f[1])}s{int(f[4])}v{int(f[2])}")
print(' '.join(o))
best=None
for i0 in range(60,350,2):
    for mode in ('R','DR','R.'):
        cload(C[i0]); 
        for j in range(400):
            x={'R':R,'DR':D|R,'R.':R if j%8 else 0}[mode]; F.f_frame(x); 
            if fram[0x89]: 
                f=feat()
                if best is None or i0+j+1<best[0]: best=(i0+j+1,i0,mode,int(f[0]),int(f[1]),int(fram[0x89]),int(fram[0x8a]),int(fram[0x8b]),int(fram[0x8d]),[int(fram[a]) for a in (4,6,8)],int(fram[0x84]),int(fram[0xc3])); print(best)
                break
            if fram[0x74]==15 or fram[0x84]<4: break
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 110 setarch -R venv/bin/python d1p.py | cut -c1-1200
```

<details><summary>Result</summary>

```text
0:0.0=830+84 1:0.8=79+85 2:0.1=1+83 3:0.8=82+85 4:0.0=118+204 5:6.0=1025+130 6:a.0=1046+126 7:6.2=982+130 8:a.2=1023+125 9:6.4=1050+131 10:a.4=994+132 11:d.0=883+72 12:d.1=879+71 13:d.2=741+99 14:d.3=3644+144 15:d.8=227+69 16:d.9=43+161 17:0.0=51+173 18:7.0=823+98 19:7.7=46+102 20:7.3=1+101 21:7.e=122+68 22:7.4=574+136 23:7.9=173+162 24:0.0=41+179 25:5.0=74+66 26:5.1=147+101 27:5.3=1031+68 28:5.4=…
354 arrivals
0 12,208s0v4 16 76,208s0v4 32 140,208s0v4 48 204,172s2v4 64 268,143s2v4 80 332,144s0v4 96 396,112s1v4 112 460,81s2v4 128 524,90s2v4 144 588,149s2v4 160 652,172s1v4 176 716,156s2v4 192 780,160s1v4 208 844,119s2v4 224 908,128s0v4 240 972,128s0v4 256 1036,148s2v4 272 1100,148s1v4 288 1164,111s2v4 304 1228,88s2v4 320 1292,66s2v4 336 1356,107s2v4
Shell cwd was reset to /w/project
```

</details>

**09:46 Runs Bash**

```sh
cd /tmp/s; cat > d1beam.py <<'E'
"""beam in d.1 to the touch door at column 89 (tunnel, y 208)"""
from phz import *
import time,random
T0=int(sys.argv[1]); W=int(sys.argv[2]); SEC=float(sys.argv[3]); rn='f2';k=12; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
R=8;L=4;D=2;B=1<<7; A=(R,R|B,R|D,D,0,D|B,L|R)
F.f_load(s); F.f_dead()
for x in q[:T0]: F.f_frame(x)
P={0:(csave(),())}; cur=[(csave(),tuple(q[:T0]))]; T=time.time(); found=[]; t=T0
while cur and t<420 and time.time()-T<SEC and len(found)<1:
    nxt={}
    for S,h in cur:
        for a in A:
            cload(S); ok=True; hh=h
            for _ in range(2):
                F.f_frame(a); hh+=(a,)
                if fram[0x89]: found.append((len(hh),hh)); ok=False; break
                if fram[0x74]==15 or fram[0x84]<4: ok=False; break
            if not ok: continue
            f=feat(); x,y,vx,vy,st=int(f[0]),int(f[1]),int(f[2]),int(f[3]),int(f[4])
            if x>1412 : continue
            key=(x>>1,y>>1,vx,vy,st,int(fram[0x75])>>1)
            if key not in nxt: nxt[key]=(csave(),hh,x,y)
    B_={}
    for v in nxt.values(): B_.setdefault(v[3]//12,[]).append(v)
    cur=[]
    for b in B_.values(): b.sort(key=lambda v:-v[2]); cur+= [(v[0],v[1]) for v in b[:max(20,W//len(B_))]]
    t+=2
    if (t-T0)%30==0: print(t,len(cur),'furthest per height',{b*12:max(v[2] for v in B_[b]) for b in sorted(B_)},f'{time.time()-T:.0f}s',flush=True)
if found:
    n,h=min(found); print('DOOR after',n,'frames',[h[-60:]]); pickle.dump(h,open('out/d1door.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 115 setarch -R venv/bin/python d1beam.py 230 1500 100 | cut -c1-900; tail -1 entsall.log
```

<details><summary>Result</summary>

```text
260 1058 furthest per height {60: 1048, 72: 1048, 84: 1048, 96: 1048, 108: 1048, 120: 1048, 132: 1048, 144: 1046, 156: 1048} 10s
290 1326 furthest per height {60: 1168, 72: 1168, 84: 1168, 96: 1168, 108: 1168, 120: 1168, 132: 1130, 144: 1130, 156: 1130, 168: 1130, 180: 1130, 192: 1130, 204: 1130} 31s
320 1410 furthest per height {12: 1288, 24: 1288, 36: 1216, 48: 1288, 60: 1288, 72: 1288, 84: 1288, 96: 1288, 108: 1288, 120: 1288, 132: 1288, 144: 1130, 156: 1130, 168: 1130, 180: 1130, 192: 1130, 204: 1130} 49s
350 1331 furthest per height {12: 1408, 24: 1408, 36: 1408, 48: 1408, 60: 1408, 72: 1408, 84: 1408, 96: 1408, 108: 1408, 120: 1408, 132: 1374, 144: 1374, 156: 1130, 168: 1130, 180: 1130, 192: 1130, 204: 1130} 69s
380 1491 furthest per height {12: 1378, 24: 1378, 36: 1412, 48: 1412, 60: 1412, 72: 1412, 84: 1412, 96: 1412, 108: 1412, 120: 1412, 132: 1374, 144: 1374, 156: 1130, 168: 1130, 180: 1130, 192: 1130, 204: 1130} 87s
done 354
Shell cwd was reset to /w/project
```

</details>

**09:47 Opus**

He gets stuck at x 1130 on the lower way. I'll look at that part of the map.

**09:48 Runs Bash**

```sh
cd /tmp/s; timeout 20 venv/bin/python showmap.py d.1 40 92 6 17; cat > d1low.py <<'E'
from phz import *
rn='f2';k=12; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
R=8;L=4;D=2;B=1<<7
F.f_load(s); F.f_dead()
for x in q[:230]: F.f_frame(x)
C=csave()
for nm,fn in (('R',lambda i:R),('R, then down+B now and then',lambda i:(D|B) if i%20 in (0,1) else (D if i%20 in (18,19) else R)),('RD',lambda i:R|D)):
    cload(C); o=[]
    for i in range(200):
        F.f_frame(fn(i)); f=feat()
        if i%10==0: o.append(f"{230+i} {int(f[0])},{int(f[1])}s{int(f[4])}v{int(f[2])}sh{int(fram[0x84])}")
        if fram[0x89] or fram[0x74]==15: break
    print(nm,' '.join(o))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python d1low.py | cut -c1-900; venv/bin/python - <<'E'
import pickle
E=pickle.load(open('/tmp/s/out/ents.pkl','rb'))
for rm in ('0.0','2.0','3.0','3.4','3.5','3.6','3.7','3.8','4.0','5.2','5.b','6.1','6.3','7.0','7.e','8.4','8.8','9.0','9.1','9.2','b.0','b.1','a.1'):
    a,r=[int(x,16) for x in rm.split('.')]; print(rm,{f'{k[2]}':(v[1],v[2]) for k,v in sorted(E.items()) if k[:2]==(a,r) and v[0]})
E
```

<details><summary>Result</summary>

```text
 6 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
 7 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
 9 . 0101010101010101. . . . . . . . . . . . . . . . . . . . . . . . . . . 010101010101010101. . . . . . . 
10 . . . . . . . . . . . . . . . . . ##########. . . . . . . . . . ##########. . . . . . . . . . ##########
11 0101010101010101010101. . . . . . ##########. . . . . . . . . . ##########. 010101010101010101##########
12 . . . . . . . . . . . . . . . . . ##########. . . . . . . . . . ##########. . . . . . . . . . ##########
13 01##########. . 010101010101010101##########0101010101010101. . ##########. . 0101010101010101. . D6####
14 . ##########. . . . . . . . . . . ##########. . . . . . . . . . ##########. . . . . . . . . . . . D6####
15 ########################################################################################################
16 ########################################################################################################
R 230 932,128s0v4sh4 240 972,128s0v4sh4 250 1012,134s2v4sh4 260 1052,163s2v4sh4 270 1092,176s0v4sh4 280 1125,178s2v1sh4 290 1127,205s2v0sh4 300 1127,208s0v0sh4 310 1127,208s0v0sh4 320 1127,208s0v0sh4 330 1127,208s0v0sh4 340 1127,208s0v0sh4 350 1127,208s0v0sh4 360 1127,208s0v0sh4 370 1127,208s0v0sh4 380 1127,208s0v0sh4 390 1127,208s0v0sh4 400 1127,208s0v0sh4 410 1127,208s0v0sh4 420 1127,208s0v0sh4
R, then down+B now and then 230 932,128s1v4sh4 240 942,114s2v2sh4 250 962,124s2v2sh4 260 974,128s0v2sh4 270 994,130s2v2sh4 280 1007,155s2v3sh4 290 1037,176s1v3sh4 300 1057,162s2v2sh4 310 1081,172s2v3sh4 320 1101,176s0v2sh4 330 1125,178s2v3sh4 340 1127,205s2v0sh4 350 1127,208s1v0sh4 360 1127,194s2v0sh4 370 1127,204s2v0sh4 380 1127,208s0v0sh4 390 1127,208s1v0sh4 400 1127,194s2v0sh4 410 1127,204s2v0s…
RD 230 932,128s3v4sh4 240 967,128s3v3sh4 250 995,129s2v3sh4 260 1025,151s2v3sh4 270 1055,176s3v3sh4 280 1077,176s3v1sh4 290 1086,176s3v0sh4 300 1086,176s3v0sh4 310 1086,176s3v0sh4 320 1086,176s3v0sh4 330 1086,176s3v0sh4 340 1086,176s3v0sh4 350 1086,176s3v0sh4 360 1086,176s3v0sh4 370 1086,176s3v0sh4 380 1086,176s3v0sh4 390 1086,176s3v0sh4 400 1086,176s3v0sh4 410 1086,176s3v0sh4 420 1086,176s3v0sh4
0.0 {'0': (167, 240), '1': (23, 320), '2': (311, 320), '3': (167, 400), '4': (311, 160), '5': (23, 160), '6': (167, 80), '7': (23, 400)}
2.0 {'0': (4088, 65344), '1': (857, 688), '2': (4088, 65344), '3': (4088, 65344), '4': (433, 688), '5': (4088, 65344), '6': (4088, 65344), '7': (4088, 65344)}
3.0 {'0': (3993, 80), '1': (3738, 160), '2': (25, 80), '3': (3993, 160), '4': (25, 160), '5': (865, 48), '6': (1857, 160), '7': (1857, 112)}
3.4 {'0': (3977, 128), '2': (25, 64), '7': (1001, 32)}
3.5 {'0': (313, 48), '3': (3961, 48), '4': (3209, 32), '5': (25, 96)}
3.6 {'0': (105, 160)}
3.7 {'1': (97, 160)}
3.8 {'3': (169, 480)}
4.0 {'0': (489, 64), '1': (57, 352), '2': (265, 304), '4': (57, 544), '5': (345, 512)}
5.2 {'0': (785, 240), '4': (9, 112), '6': (913, 32), '7': (913, 368)}
5.b {}
6.1 {'2': (2993, 96), '3': (3153, 96)}
6.3 {'6': (106, 32)}
7.0 {'0': (3097, 112), '6': (41, 80), '7': (3097, 64)}
7.e {'0': (57, 1104), '1': (57, 1216), '2': (25, 752), '3': (233, 848), '4': (57, 528), '5': (201, 528), '6': (25, 80), '7': (233, 80)}
8.4 {'4': (1529, 32)}
8.8 {'0': (25, 160), '4': (2704, 191), '7': (2
…
```

</details>

**09:48 Opus**

The way down is the gap at columns 76 and 77, and my beam threw away exactly those states. I'll keep states by place instead of only the furthest ones, and split it over 3 processes.

[Previous](together-06.md) · [Next](together-08.md)
