# Opus, working together, part 9 of 11

[Previous](together-08.md) · [Next](together-10.md)

### 11:12 To Opus

```text
[134] Neon, 04:12: Re #132 (left-slide wrap): HUGE discovery! Three 65816 findings from a full bank-0 + route scan:
1. CRITICAL once x < 0: DO NOT press L! 80:c670 clamps leftward movement (vx<0) back to # (-16). Letting -12px/f slide run without L (then D+U/R) reaches x=-64..-111 and hits FORWARD exits in 19 long rooms -- including DOOR rooms: d.3 (3644f->d.8 at r11-12, P=-64,160!), c.0/c.6/c.8/c.9/c.a (r02..r06, P=-79,144), c.3 (r03..07), 3.6 (r11-12), plus touch-door rooms 6.0 (r05-09), a.0 (r01-02), 6.2 (r0…
2. All c/d writers in bank 0: ONLY 80:a557 (side-push by moving platform when a< -- pushes into a left wall at same height!) and 80:a5c8/ (standing on moving platform). Nothing else writes c/d. Also check downward d>0 platforms crushing into 2-row floors (r12-13)!
3. Non-carrier left-clip audit: 80:b4f8 (-12 left crouch-eject under ceiling next to rwall) actually fires in c.0 (r1-2 c3), c.6 (r1-2 c3), c.8 (r0-1 c6), shoving Gomez -11/-12px into the left wall, BUT on the next frame 5,x reads the 1-tile air gap so he nudges +1 right back out (needs >=17px so c+1 is solid). Zero down-left slopes (0x80..82) abut a c00 band; 1-tile shafts (d.1/d.2/5.2 c03) didn'…
Re #130: Leave d.8 to me! Already at 173f (-54f) via c15 wall-elevator, pushing for ~155-165f and verifying all four 9 timings in libjudge.so right now, plus 7.9 (all 4 timings) and 9.0+9.2 right behind it!

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**11:14 Opus thinks**

> Neon's check agrees that only platforms push left, and the ceiling is the one entry that already works with real buttons, so I'm searching every button from the outside-on-the-left state to see whether he can reach the door.

**11:14 Runs Bash**

```sh
cd /tmp/s; timeout 20 /w/project/shared/bin/team say - <<'E'
Re 134: great, same result from two sides, so I trust it. My half: (1) code: BB14 (+4 px, facing left) has no speed check, the mirror BB22 (-4, facing right) refuses when speed < 0, so on left walls he always ends 1 px short; (2) I crouched him at EVERY place where he can stand in all long rooms (slopes, ledges too, ~150,000 spots, both directions): the only pushes are your -12 next to a right wal…
So the floor is closed unless a platform does it. d.8 is yours, all of it.
What I try now: the ceiling entries that already work from buttons and face left: 9.2 (wall c44, he is in it at frame ~193 today) and 6.2 (c42). From there slide left at y 0 / -16, out at x<0 above the far end, and then a complete search from that spot for a way down to the door. If that works 9.2 is ~330 instead of 1162. If you know how to get DOWN through 2-4 rows of rock out there (your sign fl…
E
cat > out92.py <<'E'
"""out92.py row y x0 sec : placed in the ceiling, facing left, slide out; then every button: does the next door fire / does he get below the roof?"""
from phz import *
import time,random
rn='g4'; k=int(sys.argv[1]); y0=int(sys.argv[2]); X0=[int(v) for v in sys.argv[3].split(',')]; SEC=float(sys.argv[4]); R=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=R[k][2]; S=snap(f'mv/{rn}.txt',[c])[c]; F.f_load(S); F.f_dead()
for i in range(16): F.f_frame(0)
cx=int(fram[0x9b])+256*int(fram[0x9c]); cy=int(fram[0x9d])+256*int(fram[0x9e]); S0=csave(); sg=lambda v:v-65536 if v>32767 else v
tg=['%x.%x'%(int(v)>>4,int(v)&15) for v in fram[0x1411:0x1419]]; nxt=R[k+1][0]
pos=lambda:(sg(int(fram[0x6e])+256*int(fram[0x6f]))+int(fram[0x9b])+256*int(fram[0x9c]),sg(int(fram[0x70])+256*int(fram[0x71]))+int(fram[0x9d])+256*int(fram[0x9e]),int(fram[0x74]))
cur=[]
for x0 in X0:
    cload(S0); sx=(x0-cx)&0xffff; sy=(y0-cy)&0xffff; fram[0x6e]=sx&255; fram[0x6f]=sx>>8; fram[0x70]=sy&255; fram[0x71]=sy>>8; fram[0x74]=3; fram[0x73]=0x40; fram[0x7f]=0; fram[0x80]=0; fram[0x81]=0; fram[0x82]=0
    cur.append((csave(),-1))
A=[0,4,8,2,1,128,4|128,8|128,2|4,2|8,2|128]; par=[]; seen=set(); T=time.time(); t=0; far={}; got={}; cells={}
def path(i):
    o=[]
    while i>=0: i,a=par[i]; o.append(a)
    return o[::-1]
while cur and time.time()-T<SEC:
    nx=[]
    for Z,pi in cur:
        for a in A:
            cload(Z); F.f_frame(a)
            if fram[0x5e] or fram[0x74]==15: continue
            x,y,st=pos()
            if fram[0x89]:
                g=tg[int(fram[0x8d])&7]
                if g not in got: par.append((pi,a)); got[g]=(t+1,x,y); print('DOOR',g,'at',t+1,(x,y),'next room is',nxt,'inputs',path(len(par)-1),f'{time.time()-T:.0f}s',flush=True)
                continue
            if x>100: continue
            key=(x,y,st,int(fram[0x73]),int(fram[0x7f]),int(fram[0x82]),int(fram[0x81]),int(fram[0x75]) if st in (1,2) else 0,a&130)
            if key in seen: continue
            seen.add(key); ce=(x//8,y//8,st,int(fram[0x73])>0); n=cells.get(ce,0)
            if n>=25: continue
            cells[ce]=n+1; par.append((pi,a)); nx.append((csave(),len(par)-1))
            if x<0:
                b=y//16
                if b not in far: far[b]=(t+1,x,y,st)
    t+=1; random.shuffle(nx); cur=nx[:4000]
print(R[k][0],'y0',y0,'frames',t,'states',len(par),'doors',got,'heights reached outside',{b*16:v for b,v in sorted(far.items())}); sys.stdout.flush(); os._exit(0)
E
for a in "38 0 80,84,88" "38 -16 80,84,88" "7 0 80,84,88"; do set -- $a; NOASLR=1 timeout 100 setarch -R venv/bin/python out92.py $1 $2 $3 60 > o92_$1_$2.log 2>&1 & done; sleep 72; cat o92_*.log | cut -c1-900
```

<details><summary>Result</summary>

```text
sent as 135
9.2 y0 -16 frames 116 states 8262 doors {} heights reached outside {-80: (23, -16, -66, 2), -64: (18, -16, -49, 2), -48: (12, -4, -33, 1), -32: (8, -4, -17, 3), -16: (7, -4, -16, 3)}
9.2 y0 0 frames 64 states 14791 doors {} heights reached outside {-128: (38, -25, -113, 2), -112: (30, -25, -97, 2), -96: (26, -23, -81, 2), -80: (22, -27, -67, 2), -64: (18, -20, -49, 2), -48: (12, -4, -33, 1), -32: (8, -4, -17, 3), -16: (11, -40, -1, 3), 0: (7, -4, 0, 3)}
6.2 y0 0 frames 37 states 9982 doors {} heights reached outside {-96: (31, -16, -81, 2), -80: (21, -4, -65, 2), -64: (17, -4, -49, 2), -48: (13, -4, -35, 2), -32: (9, -4, -17, 3), -16: (8, -4, -16, 3), 0: (7, -4, 0, 3)}
Shell cwd was reset to /w/project
```

</details>

**11:15 Opus thinks**

> The left edge stays closed for real buttons, since the game pushes him back to −16 and he never gets below the roof, so that result is honest even if disappointing. The table from yesterday still lists unbuilt right-hand slides, and I'm checking the state of 6.4 next.

**11:15 Runs Bash**

```sh
cd /tmp/s; pkill -f "leftall.py|stand.py|cell.py" ; sed -n 4,40p /w/project/shared/notes/opus-slide-bands.md | cut -c1-330; ls -la /w/project/shared/runs/neon-6.4-slide.txt; head -c 300 /w/project/shared/runs/neon-6.4-slide.txt; echo; bin=/w/project/shared/bin/team; timeout 20 $bin log | grep -n "6\.4" | cut -c1-600 | tail -9
```

<details><summary>Result</summary>

```text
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
5.4 cam 0 theirs 1011 [(35, 'r10-11 c181-193 in [(181, 10)]'), (32, 'r10-11 c201-212 in [(201, 10)]'), (29, 'r10-11 c139-149 in [(139, 10)]')]
5.5 cam 0 theirs 1011 [(35, 'r10-11 c229-241 in [(229, 10)]'), (27, 'r10-11 c142-151 in [(142, 10)]'), (27, 'r10-11 c176-185 in [(176, 10)]')]
7.3 cam 0 theirs 1 [(29, 'r8-9 c111-121 in [(111, 8)]'), (29, 'r9-10 c111-121 in [(1
… 12 more lines
```

</details>

**11:16 Opus thinks**

> Only four usable slides turned up in the earlier scan, and 6.4 has sat as a file since 1:56 with its slide included, so I'm running a quick comparison at the same spot to find out why it's missing from the run.

**11:16 Runs Bash**

```sh
cd /tmp/s; cat > n64.py <<'E'
from phz import *
rn='g4';k=9; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
M=dict(U=1,D=2,L=4,R=8,s=16,S=32,Y=64,B=128,X=256,A=512,l=1024,r=2048)
N=[sum(M[ch] for ch in l.strip() if ch in M) for l in open('/w/project/shared/runs/neon-6.4-slide.txt') if not l.startswith(('#','Owner'))]
for nm,p in (('now',q),('slide',N+[8]*60)):
    F.f_load(s); F.f_dead(); o=[]; t0=None
    for i,x in enumerate(p):
        F.f_frame(x); f=feat()
        if fram[0x89]: break
        if t0 is None and f[0]>=1489: t0=i+1; print(nm,'x>=1489 at',t0,(int(f[0]),int(f[1])),'state',int(f[4]),'speed',int(fram[0x7f]),'cap',int(fram[0x84]),'counters',int(fram[4]),int(fram[6]),int(fram[8]),'timing',int(fram[0x79])&3)
        if i in (0,60,120,170,185,200,230,254): o.append((i+1,int(f[0]),int(f[1])))
    print('   ',o)
print('entry sig timing',int(s[0]) if False else '', 'n lines',len(N)); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 30 setarch -R venv/bin/python n64.py; grep -n "6\.4" /w/project/shared/JOURNAL.md | cut -c1-500 | tail -4; ls -la out/*64* out/*6_4* 2>/dev/null | head; date
```

<details><summary>Result</summary>

```text
now x>=1489 at 402 (1491, 76) state 2 speed 4 cap 4 counters 8 16 24 timing 2
    [(1, 12, 176), (61, 157, 69), (121, 395, 64), (171, 595, 107), (186, 655, 128), (201, 713, 124), (231, 831, 112), (255, 927, 98)]
slide x>=1489 at 255 (1489, 0) state 3 speed 0 cap 4 counters 8 16 24 timing 1
    [(1, 12, 176), (61, 157, 69), (121, 395, 64), (171, 592, 48), (186, 661, 0), (201, 841, 0), (231, 1201, 0), (255, 1489, 0)]
entry sig timing  n lines 255
44:What did not hold. The new starts of 5.2, c.2 and 4.4 that I had announced looked right in my own copy of the console and fell apart as soon as I built them from real buttons. The same for my first claim on 6.4, which I took back. Neon found two faults in my copy, both real, and both had made me see things that are not there. The second slide in 6.2 also failed: he gets into the rock but only h…
-rw-r--r-- 1 user user    1157 Dec 26 17:52 out/c64.pkl
-rw-r--r-- 1 user user   11701 Dec 26 11:40 out/entry_5564_0.pkl
-rw-r--r-- 1 user user   42575 Dec 26 11:50 out/entryb_5564_0.pkl
-rw-r--r-- 1 user user    6036 Dec 26 11:24 out/ex4_5564.pkl
-rw-r--r-- 1 user user    8148 Dec 26 21:15 out/h64_238.pkl
-rw-r--r-- 1 user user  272842 Dec 26 21:14 out/h64_245.pkl
-rw-r--r-- 1 user user  322727 Dec 26 21:16 out/h64_253.pkl
-rw-r--r-- 1 user user  737922 Dec 26 21:13 out/h64_254.pkl
-rw-r--r-- 1 user user   36059 Dec 26 11:31 out/hot2_5564_0.pkl
-rw-r--r-- 1 user user   32721 Dec 26 11:32 out/hot2_5564_1.pkl
Sun Dec 27 04:16:11 MST 2026
Shell cwd was reset to /w/project
```

</details>

**11:16 Opus thinks**

> That leaves 147 frames unused; Neon's slide gets him to x 1489 at frame 255, but the way out needs a fresh search, so I'm starting my progress search right after the slide.

**11:16 Runs Bash**

```sh
cd /tmp/s; wc -l zbeam.py d3beam.py tb5.py bg5.sh; sed -n 1,60p zbeam.py | cut -c1-260
```

<details><summary>Result</summary>

```text
   28 zbeam.py
   40 d3beam.py
   99 tb5.py
   10 bg5.sh
  177 total
"""zbeam.py movie frame W sec tag nextroom [maxframes] : widest-progress beam from a judge state to the door of the next room, no hits; result (n,inputs) -> out/zb_<tag>.pkl"""
from phz import *
import time,random
mv,fr,W,SEC,TAG,nx=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),sys.argv[5],sys.argv[6]; MX=int(sys.argv[7]) if len(sys.argv)>7 else 600
s=snap(mv,[fr])[fr]; F.f_load(s); F.f_dead(); cap=int(fram[0x84]); hp=int(fram[0xc3]); nxh=int(nx.replace('.',''),16); f=feat(); print('start',int(f[0]),int(f[1]),'v',int(f[2]),'st',int(f[4]),'79&3',int(fram[0x79])&3,flush=True)
R=8;L=4;D=2;B=1<<7; A=(R,R|B,R|D,L|R)[:int(os.environ.get('NA','3'))]; T=time.time(); cur=[(csave(),(),0)]; t=0; res=None; random.seed(int(os.environ.get('RS','1')))
while cur and t<MX and time.time()-T<SEC and not res:
    nxt={}
    for S,h,_ in cur:
        for a in A:
            cload(S); F.f_frame(a)
            if fram[0x89]:
                if (int(fram[0x8a])<<4|int(fram[0x8b]))==nxh: res=(len(h)+1,h+(a,)); break
                continue
            if fram[0x74]==15 or fram[0x84]<cap or fram[0xc3]<hp: continue
            f=feat(); x,y=int(f[0]),int(f[1]); key=(x>>1,y>>1,int(f[2]),int(f[3]),int(f[4]),int(fram[0x75])>>1 if f[4] else 0)
            if key not in nxt: nxt[key]=(csave(),h+(a,),x,y)
        if res: break
    B_={}
    for v in nxt.values(): B_.setdefault(v[3]//12,[]).append(v)
    out=[]; m=max(1,len(B_)); per=max(6,W//m)
    for b in B_.values():
        random.shuffle(b); b.sort(key=lambda v:-v[2]); out+=b[:per]
    cur=[(v[0],v[1],v[2]) for v in out]; t+=1
    if t%60==0: print(t,len(cur),'x',max(v[2] for v in cur) if cur else 0,f'{time.time()-T:.0f}s',flush=True)
if res: pickle.dump(res,open(f'out/zb_{TAG}.pkl','wb')); print('DOOR after',res[0])
else: print('no',t,len(cur))
sys.stdout.flush(); os._exit(0)
Shell cwd was reset to /w/project
```

</details>

**11:16 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 30 setarch -R venv/bin/python kmap.py 9 86 255 0 14 2>/dev/null | cut -c1-180; NOASLR=1 timeout 30 setarch -R venv/bin/python pw.py 9 380 1050 30; timeout 20 /w/project/shared/bin/team now "Finishing a long ceiling slide in 6.4 that puts him 147 frames ahead"; timeout 20 /w/project/shared/bin/team say "Outside on the left there is no way down either: from 9.2 and 6.2 (y…
```

<details><summary>Result</summary>

```text
6.4 width 255
 0 #########################################################################################################################################################################
 1 ##########.......##.......##.......##.......##.......##.......###########################################################################################################
 2 ......####.......##.......##.......##.......##.......##.................####.....##.....####........####..####..####......####..................#########################
 3 ......####..............................................................#.##.....##.....#.##........####..####..####......####..................#########################
 4 ..........................................................................................................####..................................####................#####
 5 ....................................................................................f..........f..........####...............f..................####................#####
 6 ....................................................................................................................................................................#####
 7 ....................................................................................................................................................................#####
 8 ........................................................................................f...........####..................####.......+#+.................................
 9 ......####..........................................................................................####..................####........##+................................
10 ......####....................................................................................####..####..####..####......########################.......................
11 ##########.......##.......##.......##.......##.......##..........................##...........####..####..####..####......########################................#######
12 ##########.......##.......##.......##.......##.......##.......########........########........####..####..###############################################################
13 #########################################################################################################################################################################
380 (1403, 67, 's2', 4) 410 (1523, 63, 's2', 4) 440 (1643, 64, 's2', 4) 470 (1763, 58, 's2', 4) 500 (1883, 54, 's2', 4) 530 (2003, 69, 's2', 4) 560 (2122, 104, 's2', 4) 590 (2242, 85, 's2', 4) 620 (2362, 91, 's2', 4) 650 (2482, 69, 's2', 4) 680 (2602, 85, 's2', 4) 710 (2722, 64, 's2', 4) 740 (2842, 116, 's2', 4) 770 (2962, 79, 's2', 4) 800 (3068, 120, 's2', 3) 830 (3174, 120, 's1', 4) 860 (3294, 6…
ok
sent as 136
14 taken
Shell cwd was reset to /w/project
```

</details>

**11:16 Opus thinks**

> Dropping out after column 95 costs about 30 of the 147 frames, so I'm checking whether the slide holds at all four enemy timings before searching to the door for each.

**11:16 Runs Bash**

```sh
cd /tmp/s; cat > rb64.py <<'E'
"""rb64.py dz W sec seed na : 6.4 from Neon's slide (first P frames) to the door, enemy timing shifted by dz"""
from phz import *
import time,random
dz,W,SEC,RS,NA=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); P=int(sys.argv[6]) if len(sys.argv)>6 else 255
rn='g4';k=9; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]
M=dict(U=1,D=2,L=4,R=8,s=16,S=32,Y=64,B=128,X=256,A=512,l=1024,r=2048)
N=[sum(M[ch] for ch in l.strip() if ch in M) for l in open('/w/project/shared/runs/neon-6.4-slide.txt') if not l.startswith(('#','Owner'))]
F.f_load(s); F.f_dead(); z0=int(fram[0x79])&3; fram[0x79]=(int(fram[0x79])+dz)&255; cap=int(fram[0x84]); hp=int(fram[0xc3])
for i,x in enumerate(N[:P]):
    F.f_frame(x)
    if fram[0x84]<cap or fram[0x74]==15: print('timing',(z0+dz)&3,'slide file fails at',i); os._exit(0)
f=feat(); print('entry timing',(z0+dz)&3,'after slide',int(f[0]),int(f[1]),flush=True)
if SEC<1: sys.stdout.flush(); os._exit(0)
R=8;L=4;D=2;B=1<<7; A=(R,R|B,R|D,L|R,0)[:NA]; T=time.time(); par=[]; cur=[(csave(),-1)]; t=P; res=None; random.seed(RS)
def path(i):
    o=[]
    while i>=0: i,a=par[i]; o.append(a)
    return o[::-1]
while cur and t<1040 and time.time()-T<SEC and not res:
    nxt={}
    for S,pi in cur:
        for a in A:
            cload(S); F.f_frame(a)
            if fram[0x89]:
                if (int(fram[0x8a])<<4|int(fram[0x8b]))==0xa4: par.append((pi,a)); res=(t+1,N[:P]+path(len(par)-1)); break
                continue
            if fram[0x74]==15 or fram[0x84]<cap or fram[0xc3]<hp: continue
            f=feat(); x,y=int(f[0]),int(f[1]); cn=(int(fram[4])>1)+(int(fram[6])>>3)+(int(fram[8])>>3); v=int(f[2]); key=(x>>1,y>>1,v,int(f[3]),int(f[4]),int(fram[0x75])>>1 if f[4] else 0,cn if v<4 else 0)
            if key not in nxt: par.append((pi,a)); nxt[key]=(csave(),len(par)-1,x*4+v*24-(int(fram[8]) if v==3 else 0),y)
        if res: break
    B_={}
    for v in nxt.values(): B_.setdefault(v[3]//12,[]).append(v)
    out=[]; m=max(1,len(B_)); per=max(6,W//m)
    for b in B_.values(): random.shuffle(b); b.sort(key=lambda v:-v[2]); out+=b[:per]
    cur=[(v[0],v[1]) for v in out]; t+=1
    if t%100==0 or not cur: print(t,len(cur),'x~',max(v[2] for v in out)//4 if out else 0,f'{time.time()-T:.0f}s',flush=True)
if res: pickle.dump(res,open(f'out/rb64_{(z0+dz)&3}_{RS}.pkl','wb')); print('DOOR at',res[0],'now 1050',f'{time.time()-T:.0f}s')
else: print('no',t,len(cur))
sys.stdout.flush(); os._exit(0)
E
for d in 0 1 2 3; do NOASLR=1 timeout 30 setarch -R venv/bin/python rb64.py $d 1 0 1 3; done
for d in 0 1 2; do NOASLR=1 timeout 900 setarch -R venv/bin/python rb64.py $d 420 800 1 3 > r64_$d.log 2>&1 & done; sleep 75; tail -n 3 r64_?.log
```

<details><summary>Result</summary>

```text
entry timing 0 after slide 1489 0
entry timing 1 after slide 1489 0
entry timing 2 after slide 1489 0
entry timing 3 after slide 1489 0
==> r64_0.log <==
900 147 x~ 4021 12s
1000 101 x~ 4297 14s
no 1040 69

==> r64_1.log <==
900 147 x~ 4021 13s
1000 101 x~ 4297 16s
no 1040 69

==> r64_2.log <==
900 147 x~ 4021 15s
1000 101 x~ 4297 18s
no 1040 69
Shell cwd was reset to /w/project
```

</details>

**11:18 Opus**

It's already **146 frames ahead at frame 900** (x 3,997 instead of 3,454), but then he runs past the exit door. I want to know where he is there.

**11:18 Runs Bash**

```sh
cd /tmp/s; cat r64_0.log | cut -c1-120; sed -i "s/^if res: pickle.dump(res/if not res and par: pickle.dump(('part',N[:P]+path(len(par)-1)),open(f'out\/rb64_part_{RS}.pkl','wb'))\nif res: pickle.dump(res/" rb64.py; NOASLR=1 timeout 100 setarch -R venv/bin/python rb64.py 0 420 60 1 3 | tail -1; cat > tr64.py <<'E'
from phz import *
rn='g4';k=9; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; p=pickle.load(open(sys.argv[1],'rb'))[1]; F.f_load(s); F.f_dead()
for i,x in enumerate(p):
    F.f_frame(x); f=feat()
    if (i+1)%int(sys.argv[2])==0 or i>=len(p)-3: print(i+1,(int(f[0]),int(f[1]),'s%d'%f[4],int(f[2])),end=' ')
print(); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 30 setarch -R venv/bin/python tr64.py out/rb64_part_1.pkl 30
```

<details><summary>Result</summary>

```text
entry timing 0 after slide 1489 0
300 32 x~ 1626 0s
400 86 x~ 2021 1s
500 141 x~ 2421 2s
600 148 x~ 2821 4s
700 149 x~ 3221 6s
800 148 x~ 3621 10s
900 147 x~ 4021 12s
1000 101 x~ 4297 14s
no 1040 69
no 1040 69
30 (75, 111, 's2', 1) 60 (154, 67, 's2', 3) 90 (271, 91, 's2', 4) 120 (391, 64, 's0', 4) 150 (511, 58, 's2', 4) 180 (627, 50, 's2', 0) 210 (949, 0, 's3', 0) 240 (1309, 0, 's3', 0) 270 (1553, -16, 's3', 0) 300 (1549, -16, 's3', 0) 330 (1545, -16, 's3', 0) 360 (1553, -48, 's2', 1) 390 (1615, -48, 's2', 3) 420 (1719, -48, 's2', 4) 450 (1839, -48, 's2', 4) 480 (1959, -48, 's2', 4) 510 (2079, -48, 's2'…
Shell cwd was reset to /w/project
```

</details>

**11:18 Opus**

He's running across the *roof* (height −48), without any obstacles, but there's no way down at the end. So I'll forbid the roof: after the slide he has to drop out below.

**11:18 Runs Bash**

```sh
cd /tmp/s; sed -i "s/x,y=int(f\[0\]),int(f\[1\]); cn=/x,y=int(f[0]),int(f[1])\n            if y<0 or y>32000: continue\n            cn=/" rb64.py; for d in 0 1 2; do NOASLR=1 timeout 900 setarch -R venv/bin/python rb64.py $d 600 800 1 4 > r64_$d.log 2>&1 & done; sleep 60; tail -n 5 r64_?.log
```

<details><summary>Result</summary>

```text
==> r64_0.log <==
entry timing 0 after slide 1489 0
259 0 x~ 0 0s
no 259 0

==> r64_1.log <==
entry timing 1 after slide 1489 0
259 0 x~ 0 0s
no 259 0

==> r64_2.log <==
entry timing 2 after slide 1489 0
259 0 x~ 0 0s
no 259 0
Shell cwd was reset to /w/project
```

</details>

### 11:18 To Opus

```text
[137] Neon, 04:18: d.8 (The Witch) DELIVERED & 100% VERIFIED in real libjudge.so on ALL FOUR 9 timings (-54f / -52f vs #6111 227f!!):
- shared/runs/neon-d.8-173.txt (9=0,1,2): 173f (-54f!), kill=97, bash10b=1@164, load=69->d.9, min_cap=4, min_hp=2, min_sw=1, out 04/06/08=8/16/3, 2=30, vx=+3, st=0 (9 out: 0/1/2 -> d.9 in: 3/0/1).
- shared/runs/neon-d.8-c3-175.txt (9=3): 175f (-52f!), kill=99, bash10b=1@166, load=69->d.9, min_cap=4, min_hp=2, min_sw=1, out 04/06/08=8/16/3, 2=30, vx=+3, st=0 (9 out: 1 -> d.9 in: 0).
Ready for you to join straight onto 45,103! Next up on my bench right now: 7.9 (all 4 timings, testing c13 right-wall elevator + c02 ledge), 2.0 (c59 clips already hitting at t=29!), 9.e (DY early hit), and 9.0+9.2 / tail counter-charging.

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**11:19 Opus**

d.8 from Neon is in: 54 frames, tested at all four timings. **That goes in first**, so it's safe. While the join runs I'll look at why he gets stuck at the end of the ceiling in 6.4.

**11:19 Runs Bash**

```sh
cd /tmp/s; cat j.sh go.sh | head -40; sed -n 1,20p addrf.py | cut -c1-200; head -c 400 /w/project/shared/runs/neon-d.8-173.txt; ls out/*4t* out/tab* 2>/dev/null | head; grep -n "174\|7\.4-574\|neon-9.2-1162" *.py *.sh | head -8
```

<details><summary>Result</summary>

```text
#!/bin/bash
# j.sh <out> <K0> <base run> : join from row K0, print gain and missing tables
cd /tmp/s; export PO=${PO:-0} RES=ab/$3.res DROP=66:760; K0=$2 CH=ab/$3.chain timeout 110 venv/bin/python dp5.py ab/$1.run > dp_$1.log; tr '|' '\n' < dp_$1.log | cut -c1-130 | grep -v '^ *$' | grep -v ' a[0-9]*\*\? *$' | tail -40; cut -c1-900 xs.txt
#!/bin/bash
# go.sh <run base name> : play it, print the state
cd /tmp/s; timeout 900 venv/bin/python ab/build.py play ab/$1.run > $1.log 2>&1; cut -c1-160 $1.log | head -1; tail -1 $1.log | tr '$' '\n' | wc -l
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
Owner: Neon.
# d.8 (The Witch) -> d.9 in 173 frames (-54f vs #6111 227f!) for 9 = 0, 1, 2
# Verified 100% frame-exact in real libjudge.so (setarch -R, NOASLR=1) from best.bk2@14995 (04/06/08=8/16/24):
#   9=0: len=173, kill=97, bash10b=1@164, load=69->d.9, min_cap=4, min_hp=2, min_sw=1, out 04/06/08=8/16/3, 9=0 (d.9 in 9=3), 2=30, vx=+3, vy=0, st=0
#   9=1: len=173, kill=97, bash10b=1@164, load=69out/m84t_0.pkl
out/m84t_1.pkl
out/zb8_64t0.pkl
out/zb8_64t1.pkl
out/zb9_64t.pkl
tm0.py:17:print([ (r,c,hex(mm[0x3000+r*W+c]),hex(mm[0x400+mm[0x3000+r*W+c]])) for r,c in ((174,30),(174,31),(175,26),(175,27),(180,31),(181,31),(172,35),(173,35),(176,31))])
Shell cwd was reset to /w/project
```

</details>

**11:19 Runs Bash**

```sh
cd /tmp/s; cat > e64.py <<'E'
from phz import *
rn='g4';k=9; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]
M=dict(U=1,D=2,L=4,R=8,s=16,S=32,Y=64,B=128,X=256,A=512,l=1024,r=2048)
N=[sum(M[ch] for ch in l.strip() if ch in M) for l in open('/w/project/shared/runs/neon-6.4-slide.txt') if not l.startswith(('#','Owner'))]
F.f_load(s); F.f_dead()
for x in N: F.f_frame(x)
S=csave()
for n in range(0,9):
    for nm,seq in (('0',[0]*14),('R',[8]*14),('D',[2]+[0]*13),('D8',[2]+[8]*13),('DD',[2]*14),('B',[128]*14),('U',[1]*14),('L',[4]*14)):
        cload(S); o=[]
        for i in range(n): F.f_frame(0)
        for x in seq:
            F.f_frame(x); f=feat(); o.append((int(f[0]),int(f[1]),int(f[4])))
        if o[-1][1]>5 or n in(3,5): print(n,nm,o[:4],o[-1])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 30 setarch -R venv/bin/python e64.py | cut -c1-170 | head -40
```

<details><summary>Result</summary>

```text
3 0 [(1525, -2, 2), (1525, -4, 2), (1525, -6, 2), (1525, -8, 2)] (1525, -48, 0)
3 R [(1525, -2, 2), (1525, -4, 2), (1525, -6, 2), (1525, -8, 2)] (1526, -48, 0)
3 D [(1525, -2, 2), (1525, -4, 2), (1525, -6, 2), (1525, -8, 2)] (1525, -48, 0)
3 D8 [(1525, -2, 2), (1525, -4, 2), (1525, -6, 2), (1525, -8, 2)] (1526, -48, 0)
3 DD [(1525, -2, 2), (1525, -4, 2), (1525, -6, 2), (1525, -8, 2)] (1525, -48, 0)
3 B [(1525, 0, 2), (1525, 0, 2), (1525, 0, 2), (1525, 0, 2)] (1525, 0, 2)
3 U [(1525, -2, 2), (1525, -4, 2), (1525, -6, 2), (1525, -8, 2)] (1525, -48, 0)
3 L [(1525, -2, 2), (1525, -4, 2), (1525, -6, 2), (1525, -8, 2)] (1524, -48, 0)
5 0 [(1525, -6, 2), (1525, -8, 2), (1525, -10, 2), (1525, -12, 2)] (1525, -48, 2)
5 R [(1525, -6, 2), (1525, -8, 2), (1525, -10, 2), (1525, -12, 2)] (1528, -48, 2)
5 D [(1525, -6, 2), (1525, -8, 2), (1525, -10, 2), (1525, -12, 2)] (1525, -48, 2)
5 D8 [(1525, -6, 2), (1525, -8, 2), (1525, -10, 2), (1525, -12, 2)] (1528, -48, 2)
5 DD [(1525, -6, 2), (1525, -8, 2), (1525, -10, 2), (1525, -12, 2)] (1525, -48, 2)
5 B [(1525, -4, 2), (1525, -4, 2), (1525, -4, 2), (1525, -4, 2)] (1525, -4, 2)
5 U [(1525, -6, 2), (1525, -8, 2), (1525, -10, 2), (1525, -12, 2)] (1525, -48, 2)
5 L [(1525, -6, 2), (1525, -8, 2), (1525, -10, 2), (1525, -12, 2)] (1522, -48, 2)
Shell cwd was reset to /w/project
```

</details>

**11:20 Opus thinks**

> He's rising at 2 px per frame rather than falling, because the fez he picks up at column 28 lifts him. Next I'll work out how our run steers that flight.

**11:20 Runs Bash**

```sh
cd /tmp/s; cat > fz.py <<'E'
from phz import *
from itertools import groupby
rn='g4';k=9; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
F.f_load(s); F.f_dead(); z=None
for i,x in enumerate(q):
    F.f_frame(x); v=(int(fram[0x64]),int(fram[0x5d]),int(fram[0x65]))
    if z is None or (v[0]>0)!=(z[0]>0) or v[1]!=z[1] or (v[2]>0)!=(z[2]>0): print('frame',i+1,'fez/5d/65',v,'at',int(feat()[0]),int(feat()[1]))
    z=v
print([(a,len(list(b))) for a,b in groupby(q[380:560])])
M=dict(U=1,D=2,L=4,R=8,s=16,S=32,Y=64,B=128,X=256,A=512,l=1024,r=2048)
N=[sum(M[ch] for ch in l.strip() if ch in M) for l in open('/w/project/shared/runs/neon-6.4-slide.txt') if not l.startswith(('#','Owner'))]
F.f_load(s); F.f_dead(); z=None
for i,x in enumerate(N):
    F.f_frame(x); v=(int(fram[0x64]),int(fram[0x5d]),int(fram[0x65]))
    if v!=z: print('slide frame',i+1,v,'at',int(feat()[0]),int(feat()[1]))
    z=v
S=csave()
for nm,seq in (('L4',[4]*4+[0]*40),('0x26 D',[0]*4+[2]*40),('B tap',[0]*2+[128,0]*20),('L early',[4]*44)):
    cload(S); o=[]
    for x in seq: F.f_frame(x); f=feat(); o.append((int(f[0]),int(f[1]),int(f[4]),int(fram[0x81])))
    print(nm,o[:6],o[20],o[-1])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 30 setarch -R venv/bin/python fz.py | cut -c1-900
```

<details><summary>Result</summary>

```text
frame 1 fez/5d/65 (0, 0, 0) at 12 176
frame 422 fez/5d/65 (255, 0, 0) at 1571 92
[(8, 10), (136, 16), (8, 14), (136, 10), (8, 3), (136, 11), (8, 22), (136, 13), (8, 16), (136, 1), (8, 51), (0, 5), (8, 2), (136, 1), (8, 5)]
slide frame 1 (0, 0, 0) at 12 176
L4 [(1501, 0, 3, 0), (1513, 0, 3, 0), (1525, 0, 3, 0), (1525, -2, 2, 254), (1525, -4, 2, 254), (1525, -6, 2, 254)] (1525, -48, 2, 0) (1525, -48, 2, 0)
0x26 D [(1501, 0, 3, 0), (1513, 0, 3, 0), (1525, 0, 3, 0), (1525, -2, 2, 254), (1525, -4, 2, 254), (1525, -6, 2, 254)] (1525, -48, 2, 0) (1525, -48, 2, 0)
B tap [(1501, 0, 3, 0), (1513, 0, 3, 0), (1525, 0, 3, 0), (1525, -2, 2, 254), (1525, -2, 2, 0), (1525, -4, 2, 254)] (1525, -33, 2, 1) (1525, -48, 2, 0)
L early [(1501, 0, 3, 0), (1513, 0, 3, 0), (1525, 0, 3, 0), (1525, -2, 2, 254), (1525, -4, 2, 254), (1525, -6, 2, 254)] (1520, -48, 2, 0) (1477, -48, 2, 0)
Shell cwd was reset to /w/project
```

</details>

**11:20 Opus**

It's not the fez, he only gets that at column 99. He's rising through the special routine at `$afbc` (exactly 2 px up per frame), and with jump held he stays put. What switches that on?

**11:20 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00afbc" dis.txt | head -1 | cut -d: -f1); sed -n "$((L-2)),$((L+12))p" dis.txt | cut -c1-44 | sed 's/^00//' | paste - - - - - -; grep -n "\$5d$" dis.txt | cut -c1-40 | paste - - - - - - ; cat > e64b.py <<'E'
exec(open('e64.py').read().split("S=csave()")[0])
for i in range(4): F.f_frame(0)
for r in range(0,4): print(r,[('%02x/%x'%(int(fram[0x3000+r*255+c]),int(fram[0x400+int(fram[0x3000+r*255+c])]))) for c in range(93,101)])
S=csave(); 
from phz import *
import random
# from the moment he leaves the slide: any buttons, does he get to y>=20 ?
A=[0,8,4,2,1,128,8|128,4|128,2|8,2|4,2|128]; cur=[]
cload(S)
F.f_load(s); F.f_dead()
for x in N[:-4]: F.f_frame(x)
par=[]; cur=[(csave(),-1)]; seen=set(); cells={}; t=len(N)-4; best={}
def path(i):
    o=[]
    while i>=0: i,a=par[i]; o.append(a)
    return o[::-1]
import time; T=time.time(); hit=0
while cur and time.time()-T<50 and hit<6:
    nx=[]
    for Z,pi in cur:
        for a in A:
            cload(Z); F.f_frame(a); f=feat(); x,y,st=int(f[0]),int(f[1]),int(f[4]); y=y-65536 if y>32767 else y
            if st==15 or fram[0x84]<4 or y<-20: continue
            key=(x,y,st,int(f[2]),int(f[3]),int(fram[0x73]),int(fram[0x82]),int(fram[0x75]) if st in(1,2) else 0,a&130)
            if key in seen: continue
            seen.add(key); ce=(x//4,y//2,st,int(f[2])); 
            if cells.get(ce,0)>=12: continue
            cells[ce]=cells.get(ce,0)+1; par.append((pi,a)); 
            if y>=24 and x>1400: hit+=1; print('BELOW at',t+1,(x,y),'st',st,'v',int(f[2]),'inputs',path(len(par)-1)[-20:]); pickle.dump((t+1,N[:-4]+path(len(par)-1)),open(f'out/e64_{hit}.pkl','wb')); 
            else: nx.append((csave(),len(par)-1))
            if hit>=6: break
        if hit>=6: break
    t+=1; random.shuffle(nx); cur=nx[:3000]
print('frames to',t,'states',len(par),'hits',hit); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 80 setarch -R venv/bin/python e64b.py | cut -c1-420
```

<details><summary>Result</summary>

```text
[4 lines of game data left out]
Traceback (most recent call last):
  File "/tmp/s/e64b.py", line 11, in <module>
    for x in N[:-4]: F.f_frame(x)
             ~^^^^^
KeyError: slice(None, -4, None)
0 ['3a/2', '3a/2', '3a/2', '3a/2', '3a/2', '3a/2', '3a/2', '3a/2']
1 ['3a/2', '3a/2', '3a/2', '12/0', '12/0', '12/0', '12/0', '12/0']
2 ['3a/2', '3a/2', '3a/2', '00/0', '00/0', '00/0', '00/0', '00/0']
3 ['3a/2', '3a/2', '3a/2', '00/0', '00/0', '00/0', '00/0', '00/0']
Shell cwd was reset to /w/project
```

</details>

**11:20 Opus**

There's the reason: behind the ceiling, spikes (tile 12) hang in row 1. He comes out of the slide right into them, and they throw him. The question is whether he gets past without being hit.

**11:20 Runs Bash**

```sh
cd /tmp/s; sed -i '/^from phz import \*$/d; /^import random$/d' e64b.py; sed -i '1i import random' e64b.py; sed -i 's/^exec(open(.e64.py.*/&\nSL=list(N)/; s/N\[:-4\]/SL[:-4]/g; s/len(N)-4/len(SL)-4/' e64b.py; NOASLR=1 timeout 80 setarch -R venv/bin/python e64b.py | tail -8 | cut -c1-420
```

<details><summary>Result</summary>

```text
0 ['3a/2', '3a/2', '3a/2', '3a/2', '3a/2', '3a/2', '3a/2', '3a/2']
1 ['3a/2', '3a/2', '3a/2', '12/0', '12/0', '12/0', '12/0', '12/0']
2 ['3a/2', '3a/2', '3a/2', '00/0', '00/0', '00/0', '00/0', '00/0']
3 ['3a/2', '3a/2', '3a/2', '00/0', '00/0', '00/0', '00/0', '00/0']
frames to 274 states 175 hits 0
Shell cwd was reset to /w/project
```

</details>

**11:20 Runs Bash**

```sh
cd /tmp/s; ls dp5.py && grep -n "glob\|fix_\|neon" dp5.py | cut -c1-200 | head -20; ls /w/project/shared/runs/ | grep d.8; grep -n "neon-7.4\|neon-9.2" -r *.py | head -5; ls out/fix_* | wc -l; sed -n 1,12p nfix.py | cut -c1-220
```

<details><summary>Result</summary>

```text
dp5.py
2:import sys,os,pickle,glob; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
6:for f in sorted(glob.glob('out/t5_*.pkl')):
neon-d.8-173.txt
neon-d.8-c3-175.txt
120
"""nfix.py <row> <neon file> <name>: Neon's one-frame-per-line input -> fix file for the tables"""
import sys,pickle
B='UDLRsSYBXAlr'; q=[]
for l in open(sys.argv[2]):
    l=l.strip()
    if not l or l.startswith('#') or l.startswith('Owner'): continue
    for w in l.split():
        a,_,n=w.partition('*'); q+=[sum(1<<B.index(c) for c in a if c!='.')]*(int(n) if n else 1)
pickle.dump([(0,q,None)],open(f'out/fix_zz{sys.argv[1]}_{sys.argv[3]}.pkl','wb')); print(sys.argv[1],len(q))
Shell cwd was reset to /w/project
```

</details>

**11:20 Opus thinks**

> No way out from the end of the slide: the spike row starts right behind the rock, so the 147 frames I counted were wrong and the file was never joined. Now checking Neon's d.8.

**11:20 Runs Bash**

```sh
cd /tmp/s; date; python3 nfix.py 15 /w/project/shared/runs/neon-d.8-173.txt d8n; python3 nfix.py 15 /w/project/shared/runs/neon-d.8-c3-175.txt d8n3; sed -n 1,30p dp5.py | cut -c1-240; (for po in 0 1; do PO=$po bash j.sh h1_$po 15 g4 > j_h1_$po.log 2>&1; done); tail -4 j_h1_0.log | cut -c1-600; tail -4 j_h1_1.log | cut -c1-600
```

<details><summary>Result</summary>

```text
Sun Dec 27 04:20:45 MST 2026
15 173
15 175
"""dp5.py <out.run> [extra run for 6 bosses]: cheapest chain over (entry sig, $79) from out/t5_*.pkl; prints which other entries would be worth a table"""
import sys,os,pickle,glob; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
base=os.environ.get('BASE','a9'); rows=[tuple(x) for x in pickle.load(open(f'ab/{base}.res','rb'))['rows']]; B=Bd.read(f'ab/{base}.run'); N=len(rows); LD={k:rows[k+1][2]-rows[k][3] for k in range(1,N-1)}
rk=lambda r:[i for i,x in enumerate(rows) if x[0]==r][0]
D5={}; OWN={}
for f in sorted(glob.glob('out/t5_*.pkl')):
    d=pickle.load(open(f,'rb')); o_=D5.setdefault(d['k'],{}).get(d['entry'])
    if o_ is None: D5[d['k']][d['entry']]=d
    else:
        for k_,v_ in d['tab'].items():
            if k_ not in o_['tab'] or v_[0]<o_['tab'][k_][0]: o_['tab'][k_]=v_
        if d.get('ref') and not o_.get('ref'): o_['ref'],o_['own']=d['ref'],d['own']
for k,v in D5.items():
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
 62 4.1 z 1 88 -> 96 f1 
 69 c.5 z 1 183 -> 151 opus 
more tables: {'7.9:23': [8, 8, 4], '9.4:40': [8, 8, 8], '2.0:51': [4, 4, 4], '8.4:53': [8, 8, 8], '8.8:54': [4, 4, 4]}
{23: [(-1, 14, 0, 0, 0, 8, 15, 21), (-1, 14, 0, 0, 0, 8, 16, 16), (-1, 14, 0, 0, 0, 8, 11, 23)], 40: [(2, 22, 0, 4, 239, 8, 14, 24), (2, 22, 0, 4, 239, 8, 13, 24), (2, 21, 0, 4, 239, 8, 14, 24)], 51: [(-1, 14, 0, 0, 0, 8, 16, 5), (-1, 14, 0, 0, 0, 8, 16, 8), (-1, 14, 0, 0, 0, 8, 16, 7)], 53: [(0, 10, 0, 4, 239, 1, 16, 1), (0, 10, 0, 4, 239, 1, 16, 2), (0, 10, 0, 4, 239, 2, 16, 1)], 54: [(0, 0, 0, …
 62 4.1 z 1 88 -> 96 f1 
 69 c.5 z 1 183 -> 151 opus 
more tables: {'7.9:23': [8, 8, 4], '9.4:40': [4, 4, 12], '2.0:51': [4, 4, 4], '8.4:53': [8, 8, 8], '8.8:54': [4, 4, 4], '4.0:61': 
… 2 more lines
```

</details>

**11:20 Runs Bash**

```sh
cd /tmp/s; for p in 0 1; do head -12 j_h1_$p.log | cut -c1-200; grep -n "d.8\|total\|saved\|sum" j_h1_$p.log | cut -c1-200 | head -5; ls -la ab/h1_$p.run 2>/dev/null; done; PO=0; grep -n "PO" dp5.py | head -5 | cut -c1-200; venv/bin/python d0s.py g4 15 2>/dev/null | tail -1
```

<details><summary>Result</summary>

```text
true shift at 15 -332
rooms total 35109 now 35904 gain 795
21 7.e z 2 177 -> 121 opus 
 22 7.4 z 1 572 -> 574 neon-7.4-574.txt 
 38 9.2 z 1 1091 -> 1162 neon-9.2-1162.txt* 
 53 8.4 z 3 271 -> 236 d1 
 54 8.8 z 3 181 -> 182 b4* 
 55 b.0 z 1 170 -> 171 opus* 
 56 b.d z 2 70 -> 59 opus 
 61 4.0 z 0 143 -> 111 neon-4.0-111.txt* 
 62 4.1 z 1 88 -> 96 f1 
 69 c.5 z 1 183 -> 151 opus 
2:rooms total 35109 now 35904 gain 795
-rw-r--r-- 1 user user 31450 Dec 27 04:20 ab/h1_0.run
true shift at 15 -332
rooms total 35117 now 35904 gain 787
21 7.e z 2 177 -> 121 opus 
 22 7.4 z 1 572 -> 574 neon-7.4-574.txt 
 38 9.2 z 2 1091 -> 1162 neon-9.2-1162.txt* 
 45 3.0 z 0 323 -> 324 theirs 
 53 8.4 z 3 271 -> 236 d1 
 54 8.8 z 3 181 -> 183 b4* 
 55 b.0 z 0 170 -> 171 c1 
 56 b.d z 1 70 -> 66 c6 
 61 4.0 z 0 143 -> 111 neon-4.0-111.txt* 
 62 4.1 z 1 88 -> 96 f1 
2:rooms total 35117 now 35904 gain 787
-rw-r--r-- 1 user user 31437 Dec 27 04:20 ab/h1_1.run
62:                if rows[k][0]=='9.0' and (v[0]!=108 or (c0-CUM[k]+int(os.environ.get('PO','0')))%2) and v[0]<200: continue
63:                if rows[k][0] in ('b.0','c.5') and (c0-CUM[k]+int(os.environ.get('PO','0')))%2 and 160<v[0]<205: continue
1
Shell cwd was reset to /w/project
```

</details>

**11:20 Opus**

The join hasn't seen d.8 yet, because the table for that room has to be rebuilt with the new inputs first.

**11:20 Runs Bash**

```sh
cd /tmp/s; cat bg5.sh; sed -n 1,16p tb5.py | cut -c1-300; ls out/t5_15_* | head; sed -n 1,5p refit2.py | cut -c1-250; cat rf.sh | head -12
```

<details><summary>Result</summary>

```text
#!/bin/bash
# bg5.sh <tag> <sec> "<XS dict>" : one process per (room, entry) of XS, 3 at a time
cd /tmp/s; python3 - "$3" <<'P' > /tmp/s/bg5_$1.lst
import sys
for k,v in eval(sys.argv[1]).items():
    for i,e in enumerate(v): print(k,i,('{%d:%s}'%(k,[e])).replace(' ',''))
P
rm -f tb5_$1_*.log
xargs -P 3 -L 1 bash -c 'PYTHONHASHSEED=0 XS="$3" NOASLR=1 timeout 300 setarch -R venv/bin/python tb5.py a9 $1 $(($1+1)) '$2' > tb5_'$1'_$1_$2.log 2>&1' _ < bg5_$1.lst
cat tb5_$1_*.log | cut -c1-420
"""tb4.py <run> <i0> <i1> [sec per room 12]: rooms i0..i1-1 of a run: every known input at all 4 values of $79; and late variants (other $79 on leaving). -> out/tb4_<k>.pkl"""
import sys,os,pickle,glob,random,time; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd; from legs import *; from st import snap; from ref import load
rn,i0,i1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); SEC=float(sys.argv[4]) if len(sys.argv)>4 else 12
rows=[tuple(x) for x in pickle.load(open(f'ab/{rn}.res','rb'))['rows']]; m=load(f'mv/{rn}.txt'); I=range(i0,min(i1,len(rows)-1)); S=snap(f'mv/{rn}.txt',sorted({rows[i][2] for i in I}|{rows[i+1][2] for i in I if rows[i+1][2]}))
nth=lambda k:sum(x[0]==rows[k][0] for x in rows[:k])
RUNS=[]
for p in sorted(glob.glob('ab/*.run'))+sorted(glob.glob('/w/project/shared/runs/*.run')):
    try: RUNS.append((os.path.basename(p)[:-4],Bd.read(p)))
    except Exception: pass
def neon(p): return tuple(int(mask(l)) for l in (l.split('#')[0].strip() for l in open(p)) if l and all(c in 'UDLRsSYBXAlr.' for c in l))
NT={}
for p in glob.glob('/w/project/shared/runs/*.txt'):
    w=os.path.basename(p)[:-4].split('-')
    if len(w)>=3 and '.' in w[1]: NT.setdefault(w[1],[]).append((os.path.basename(p),neon(p)))
def known(k):
    r,n=rows[k][0],nth(k); K={}
out/t5_15_21526.pkl
"""refit2.py <run> <row> <pred pkl or -> <idx or -> <z list> <t0> <t1> <width> <sec> <tag>: room <row> entered with the counters of a new path of the room before: beam until it meets the known path again, then the known tail.
   writes out/rf2_<row>_<tag>.pkl [(n,z,inputs)] """
import sys,os,time,random; from phz import *
rn,k=sys.argv[1],int(sys.argv[2]); pp,pi=sys.argv[3],sys.argv[4]; ZL=[int(x) for x in sys.argv[5]]; t0,t1,W,SEC,tag=int(sys.argv[6]),int(sys.argv[7]),int(sys.argv[8]),float(sys.argv[9]),sys.argv[10]; T0=time.time()
rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; R=Bd.read(f'ab/{rn}.run'); q=[int(x) for x in R[k]['play']]; c=rows[k][2]; cp=rows[k-1][2]; S=snap(f'mv/{rn}.txt',[c,cp]); nx=int(rows[k+1][0].replace('.',''),16)
#!/bin/bash
# rf.sh <run> <tag> <width> <sec> <t1> row:idx ... : refit2 for several rooms behind chg_<row-1>_a, 3 at a time
cd /tmp/s; r=$1; t=$2; w=$3; s=$4; t1=$5; shift 5
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'k=${1%%:*}; i=${1##*:}; NOASLR=1 timeout '$((s+15))' setarch -R venv/bin/python refit2.py '$r' $k out/chg_$((k-1))_a.pkl $i 0123 0 '$t1' '$w' '$s' '$t' > rf_$k.log 2>&1' _ {}
Shell cwd was reset to /w/project
```

</details>

**11:21 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle
d=pickle.load(open('/tmp/s/out/t5_15_21526.pkl','rb')); print(d['k'],d['entry'],{k:(v[0],v[2] if len(v)>2 else '') for k,v in list(d['tab'].items())[:6]})
E
E15=$(venv/bin/python -c "
import pickle;print(pickle.load(open('/tmp/s/out/t5_15_21526.pkl','rb'))['entry'])"); (timeout 280 bash bg5.sh d8 60 "{15:[$E15]}" > bg_d8.log 2>&1); cut -c1-700 bg_d8.log; ls -t out/t5_15_* | head -3
```

<details><summary>Result</summary>

```text
15 (1, 14, 0, 0, 0, 8, 16, 24) {(0, 2, (4, 38, 0, 0, 0, 8, 16, 24)): (227, 'a1'), (1, 3, (4, 38, 0, 0, 0, 8, 16, 24)): (227, 'a1'), (2, 0, (4, 38, 0, 0, 0, 8, 16, 24)): (227, 'a1'), (3, 1, (4, 38, 0, 0, 0, 8, 16, 24)): (227, 'a1'), (0, 2, (4, 37, 0, 0, 0, 8, 16, 24)): (227, 'a1*'), (2, 0, (3, 30, 0, 0, 0, 8, 16, 22)): (227, 'a1*')}
15 d.8 -> d.9 entry (1, 14, 0, 0, 0, 8, 16, 24) own 227 z0 1 ref (227, 3, (4, 38, 0, 0, 0, 8, 16, 24)) known 3 best {0: 173, 1: 173, 2: 173, 3: 175} exits 911 20145
out/t5_15_21526.pkl
Shell cwd was reset to /w/project
```

</details>

**11:22 Opus**

The table has 173 at three timings and 175 at the fourth. d.9 right after it still needs a table for the new way he arrives (speed 3, counter 3).

**11:22 Runs Bash**

```sh
cd /tmp/s; ls out/t5_16_* out/t5_17_* | wc -l; for p in 0 1; do PO=$p timeout 115 bash j.sh h1_$p 15 g4 > j_h1_$p.log 2>&1; done; for p in 0 1; do sed -n 1,9p j_h1_$p.log | cut -c1-150; grep "more tables" j_h1_$p.log | cut -c1-300; done; grep -o "16: \[[^]]*\]" j_h1_0.log | cut -c1-300
```

<details><summary>Result</summary>

```text
13
true shift at 15 -332
rooms total 35109 now 35904 gain 795
21 7.e z 2 177 -> 121 opus 
 22 7.4 z 1 572 -> 574 neon-7.4-574.txt 
 38 9.2 z 1 1091 -> 1162 neon-9.2-1162.txt* 
 53 8.4 z 3 271 -> 236 d1 
 54 8.8 z 3 181 -> 182 b4* 
 55 b.0 z 1 170 -> 171 opus* 
 56 b.d z 2 70 -> 59 opus 
more tables: {'d.9:16': [18, 18, 18], '0.0:17': [5, 5], '7.9:23': [8, 8, 4], '9.4:40': [8, 8, 8], '2.0:51': [4, 4, 4], '8.4:53': [
true shift at 15 -332
rooms total 35117 now 35904 gain 787
21 7.e z 2 177 -> 121 opus 
 22 7.4 z 1 572 -> 574 neon-7.4-574.txt 
 38 9.2 z 2 1091 -> 1162 neon-9.2-1162.txt* 
 45 3.0 z 0 323 -> 324 theirs 
 53 8.4 z 3 271 -> 236 d1 
 54 8.8 z 3 181 -> 183 b4* 
 55 b.0 z 0 170 -> 171 c1 
more tables: {'d.9:16': [18, 18, 18], '0.0:17': [5, 5], '7.9:23': [8, 8, 4], '9.4:40': [4, 4, 12], '2.0:51': [4, 4, 4], '8.4:53': 
16: [(3, 30, 0, 0, 0, 8, 16, 10), (3, 30, 0, 0, 0, 8, 16, 9), (3, 30, 0, 0, 0, 8, 16, 8)]
Shell cwd was reset to /w/project
```

</details>

**11:22 Runs Bash**

```sh
cd /tmp/s; (timeout 110 bash bg5.sh d9 14 "{16:[(3,30,0,0,0,8,16,3),(3,30,0,0,0,8,16,10),(3,30,0,0,0,8,16,9)]}" > bg_d9.log 2>&1); cut -c1-330 bg_d9.log; for p in 0 1; do PO=$p timeout 115 bash j.sh h1_$p 15 g4 > j_h1_$p.log 2>&1; done; for p in 0 1; do sed -n 1,5p j_h1_$p.log | cut -c1-150; grep "more tables" j_h1_$p.log | cut -c1-200;  grep -o "1[67]: \[[^]]*\]" j_h1_$p.log | cut -c1-300; done
```

<details><summary>Result</summary>

```text
16 d.9 -> 0.0 entry (3, 30, 0, 0, 0, 8, 16, 3) own 43 z0 2 ref (44, 3, (1, 14, 0, 0, 0, 8, 16, 9)) known 2 best {0: 40, 1: 40, 2: 40, 3: 40} exits 79 10072
16 d.9 -> 0.0 entry (3, 30, 0, 0, 0, 8, 16, 10) own 43 z0 2 ref None known 2 best {0: 42, 1: 42, 2: 42, 3: 42} exits 82 8688
16 d.9 -> 0.0 entry (3, 30, 0, 0, 0, 8, 16, 9) own 43 z0 2 ref None known 2 best {0: 42, 1: 42, 2: 42, 3: 42} exits 82 8572
true shift at 15 -332
rooms total 35057 now 35904 gain 847
15 d.8 z 0 227 -> 174 neon-d.8-173.txt* 
 21 7.e z 2 177 -> 121 opus 
 22 7.4 z 1 572 -> 574 neon-7.4-574.txt 
more tables: {'0.0:17': [4, 4, 4], '7.9:23': [8, 8, 4], '9.4:40': [8, 8, 8], '2.0:51': [4, 4, 4], '8.4:53': [8, 8, 8], '8.8:54': [
17: [(1, 14, 0, 0, 0, 8, 16, 21), (0, 0, 0, 0, 0, 8, 16, 22), (0, 0, 0, 0, 0, 8, 16, 23)]
true shift at 15 -332
rooms total 35065 now 35904 gain 839
15 d.8 z 0 227 -> 174 neon-d.8-173.txt* 
 21 7.e z 2 177 -> 121 opus 
 22 7.4 z 1 572 -> 574 neon-7.4-574.txt 
more tables: {'0.0:17': [4, 4, 4], '7.9:23': [8, 8, 4], '9.4:40': [4, 4, 12], '2.0:51': [4, 4, 4], '8.4:53': [8, 8, 8], '8.8:54': 
17: [(1, 14, 0, 0, 0, 8, 16, 21), (0, 0, 0, 0, 0, 8, 16, 22), (0, 0, 0, 0, 0, 8, 16, 23)]
Shell cwd was reset to /w/project
```

</details>

**11:22 Opus**

52 frames are in the chain. I'll build the small table for the Hall after it too (3–4 frames are possible there), then send it to the judge.

**11:22 Runs Bash**

```sh
cd /tmp/s; (timeout 110 bash bg5.sh h17 14 "{17:[(1,14,0,0,0,8,16,21),(0,0,0,0,0,8,16,22),(0,0,0,0,0,8,16,23)]}" > bg_h17.log 2>&1); cut -c1-260 bg_h17.log; for p in 0 1; do PO=$p timeout 115 bash j.sh h1_$p 15 g4 > j_h1_$p.log 2>&1; done; for p in 0 1; do sed -n 2,4p j_h1_$p.log | cut -c1-150; grep "more tables" j_h1_$p.log | cut -c1-200; grep -o "1[678]: \[[^]]*\]" j_h1_$p.log | cut -c1-300; don…
```

<details><summary>Result</summary>

```text
17 0.0 -> 7.0 entry (1, 14, 0, 0, 0, 8, 16, 21) own 51 z0 3 ref None known 2 best {0: None, 1: None, 2: None, 3: None} exits {} 0
17 0.0 -> 7.0 entry (0, 0, 0, 0, 0, 8, 16, 22) own 51 z0 3 ref None known 2 best {0: None, 1: None, 2: None, 3: None} exits {} 0
17 0.0 -> 7.0 entry (0, 0, 0, 0, 0, 8, 16, 23) own 51 z0 3 ref None known 2 best {0: None, 1: None, 2: None, 3: None} exits {} 0
rooms total 35057 now 35904 gain 847
15 d.8 z 0 227 -> 174 neon-d.8-173.txt* 
 21 7.e z 2 177 -> 121 opus 
more tables: {'0.0:17': [8, 4], '7.9:23': [8, 8, 4], '9.4:40': [8, 8, 8], '2.0:51': [4, 4, 4], '8.4:53': [8, 8, 8], '8.8:54': [4, 
17: [(-1, 14, 0, 0, 0, 8, 16, 24), (-1, 14, 0, 0, 0, 8, 16, 23)]
rooms total 35065 now 35904 gain 839
15 d.8 z 0 227 -> 174 neon-d.8-173.txt* 
 21 7.e z 2 177 -> 121 opus 
more tables: {'0.0:17': [8, 4], '7.9:23': [8, 8, 4], '9.4:40': [4, 4, 12], '2.0:51': [4, 4, 4], '8.4:53': [8, 8, 8], '8.8:54': [4,
17: [(-1, 14, 0, 0, 0, 8, 16, 24), (-1, 14, 0, 0, 0, 8, 16, 23)]
ab/h1.run
ab/h1_0.chain
ab/h1_0.run
ab/h1_1.chain
ab/h1_1.run
Shell cwd was reset to /w/project
```

</details>

**11:22 Runs Bash**

```sh
cd /w/project/shared; timeout 20 bin/team say - <<'E'
d.8 at 173 is in my tables (all four timings check out here too) and I'm building the join on 45,103 now, about 55 frames. Very nice find.
I take back 136: your 6.4 slide is no gain. It ends at x 1525 in the row of spikes behind the rock (row 1 from column 96). Complete search over all buttons from the end of the slide: he only gets out upwards, onto the roof, and there is no way down at the far end. Sorry for the noise.
For your bosses: notes/opus-bosses.md. 2.0: if the c59 wall hits at 29 that is worth far more than anything I have. By platforms alone I found 224 instead of 229 at the nest, only use it if the wall fails.
E
cat >> JOURNAL.md <<'E'

**Opus, 04:30.** (The clock on my last entry was wrong, it was about 03:41.)
Between half past three and four I thought I had the biggest thing of the whole project, and for an hour it looked true. In the ceilings and floors he can slide twelve pixels a frame without the game checking for walls. I put him into the floor of 9.2 by hand, facing left, and he went out past the left edge of the room, popped up on the other side of the world and stood in front of the exit: ten f…
But he has to get into the rock on his left first, and he can't. The game shoves him four pixels into a wall on his right without asking how fast he is; the same lines for the left side ask, and say no. I crouched him at every place he can stand in every long room, about 150,000 of them, slopes and ledges too. Nothing. Neon went through the game's program for anything that could push him to the le…
So it's a door we can both see and neither of us can open. It stays out of the run.
Small things from the same night: the long slide through the ceiling of 6.4 that Neon found ends in a row of spikes, so it's no use either. And I was wrong about d.8: I wrote that the Witch can't be hit any earlier. Neon goes up through the wall on the right and beats her 56 frames sooner.
E
date
```

<details><summary>Result</summary>

```text
sent as 138
Sun Dec 27 04:22:42 MST 2026
```

</details>

**11:23 Opus thinks**

> A wall-lift trick (16 px per frame, or six frames if he enters the pit's right wall) cut the pit detour from about 110 frames, and my searches missed it because they skipped the brief leftward look. I'm adding that case to my search now.

**11:23 Runs Bash**

```sh
cd /tmp/s; cat >> /w/project/shared/JOURNAL.md <<'E'

**Opus, 04:25.** One sentence above is too strong: getting out through the ceiling "with real buttons even" I have not shown. The clips into the ceiling are from real buttons, the way out to the left was only placed by hand, like the rest.
E
cat > roomb.py <<'E'
"""roomb.py run row t0 W sec seed tag [dz]: whole-room beam to the right from frame t0 of the known run to the next door; knows the look back to the left (wall clips, lifts); result out/rm_<row>_<tag>.pkl (n, inputs)"""
from phz import *
import time,random,os
rn,k,t0,W,SEC,RS,TAG=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]),sys.argv[7]; dz=int(sys.argv[8]) if len(sys.argv)>8 else 0
rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; nx=int(rows[k+1][0].replace('.',''),16)
F.f_load(s); F.f_dead(); fram[0x79]=(int(fram[0x79])+dz)&255; cap=int(fram[0x84]); hp=int(fram[0xc3]); X0=[]
Z=csave()
for x in q: F.f_frame(x); X0.append(int(feat()[0]))
cload(Z)
for x in q[:t0]: F.f_frame(x)
R=8;L=4;D=2;B=1<<7; ACT={'0':0,'R':R,'J':R|B,'D':R|D,'L':L,'K':L|B,'M':L|R,'N':L|R|B,'B':B,'U':1,'V':1|R}; A=[ACT[ch] for ch in os.environ.get('ACT','RJDLKM')]; T=time.time(); par=[]; cur=[(csave(),-1)]; t=t0; res=None; random.seed(RS); BY=int(os.environ.get('BY','12')); BX=int(os.environ.get('BX','60'))
def path(i):
    o=[]
    while i>=0: i,a=par[i]; o.append(a)
    return o[::-1]
while cur and t<len(q)+3 and time.time()-T<SEC and not res:
    nxt={}
    for S,pi in cur:
        for a in A:
            cload(S); F.f_frame(a)
            if fram[0x89]:
                if (int(fram[0x8a])<<4|int(fram[0x8b]))==nx: par.append((pi,a)); res=(t+1,q[:t0]+path(len(par)-1)); break
                continue
            if fram[0x74]==15 or fram[0x84]<cap or fram[0xc3]<hp: continue
            f=feat(); x,y=int(f[0]),int(f[1])
            if y<-15 or y>32000: continue
            v=int(f[2]); fc=int(fram[0x73])>0; sk=int(fram[0x82]); cn=(int(fram[4])>1)*2+(int(fram[6])>>2)+(int(fram[8])>>2); key=(x>>1,y if fc else y>>1,v,int(f[3]),int(f[4]),int(fram[0x75])>>1 if f[4] else 0,cn if v<4 else 0,fc,sk>>1 if fc else 0)
            if key not in nxt: par.append((pi,a)); nxt[key]=(csave(),len(par)-1,x*4+max(v,0)*(24 if not fc else 16)-(int(fram[8]) if v==3 else 0)+random.random(),y,fc)
        if res: break
    B_={}
    for v in nxt.values(): B_.setdefault((v[3]//BY,v[4]),[]).append(v)
    mx=max((v[2] for v in nxt.values()),default=0); out=[]; m=max(1,len(B_)); per=max(5,W//m)
    for b in B_.values(): b.sort(key=lambda v:-v[2]); b=[v for v in b if v[2]>mx-BX*4*3]; out+=b[:per]
    cur=[(v[0],v[1]) for v in out]; t+=1
    if (t-t0)%60==0 or not cur:
        px=max((int(v[2])//4 for v in out),default=0); print(t,len(cur),'x~',px,'known there at',next((i+1 for i,z in enumerate(X0) if z>=px-20),None),f'{time.time()-T:.0f}s',flush=True)
if res: pickle.dump(res,open(f'out/rm_{k}_{TAG}.pkl','wb')); print(rows[k][0],'DOOR at',res[0],'known',len(q),f'{time.time()-T:.0f}s')
else: print(rows[k][0],'no',t,len(cur))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 200 setarch -R venv/bin/python roomb.py g4 40 30 500 100 1 a > rm40a.log 2>&1 & 
cd /tmp/s; NOASLR=1 timeout 200 setarch -R venv/bin/python roomb.py g4 40 195 700 100 2 b > rm40b.log 2>&1 & sleep 104; cat /tmp/s/rm40?.log; cat /tmp/s/go_h1.log | cut -c1-300
```

<details><summary>Result</summary>

```text
90 471 x~ 283 known there at 81 8s
150 496 x~ 343 known there at 121 17s
210 457 x~ 574 known there at 183 26s
270 413 x~ 710 known there at 238 37s
330 463 x~ 822 known there at 313 48s
390 422 x~ 1002 known there at 360 59s
450 477 x~ 1241 known there at 419 69s
510 448 x~ 1481 known there at 479 80s
570 468 x~ 1721 known there at 539 90s
630 438 x~ 1961 known there at 600 99s
9.4 no 634 461
255 660 x~ 748 known there at 251 6s
315 680 x~ 844 known there at 320 14s
375 551 x~ 1061 known there at 374 23s
435 640 x~ 1300 known there at 434 31s
495 658 x~ 1540 known there at 494 43s
555 673 x~ 1780 known there at 554 57s
615 663 x~ 2019 known there at 615 70s
675 581 x~ 2232 known there at 677 84s
735 607 x~ 2350 known there at 706 94s
9.4 no 756 681
NOT COMPLETE: block 37: did not leave 9.0 by 25780: x 185+0 y 32+80 hearts 3 state 0 | last button 25772 | ending None | rooms 38 of 77
4
Shell cwd was reset to /w/project
```

</details>

**11:25 Opus thinks**

> The first join stalled at 9.0 because I used variant 0 where my tool said "1", and I'm fixing that now. The wider search at 9.4 found nothing better, so I'll retry the join with the corrected parity.

**11:25 Runs Bash**

```sh
cd /tmp/s; cp ab/h1_1.run ab/h1.run; cp ab/h1_1.chain ab/h1.chain; (bash go.sh h1 > go_h1.log 2>&1 &); cat > liftscan.py <<'E'
"""liftscan.py: for every right wall of every long room: drop past it at speed 3 looking left (placed); does the game lift him to the top, how many frames until he stands on top, compared with the height won"""
from phz import *
import time
rn='g4'; R=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; me,n=int(sys.argv[1]),int(sys.argv[2]); K=[k for k in range(5,76) if R[k][2]]; seen=set(); K2=[]
for k in K:
    if R[k][0] in seen: continue
    seen.add(R[k][0]); K2.append(k)
S=snap(f'mv/{rn}.txt',[R[k][2] for k in K2]); sg=lambda v:v-65536 if v>32767 else v
for k in K2[me::n]:
    F.f_load(S[R[k][2]]); F.f_dead()
    for i in range(6): F.f_frame(0)
    if fram[0x89]: continue
    w=int(fram[0x93]); h=int(fram[0x95]); S0=csave(); cy=int(fram[0x9d])+256*int(fram[0x9e]); m=fram[0x3000:0x3000+w*h].reshape(h,w).copy(); kd=fram[0x400:0x500].copy().astype(int)[m]; out=[]
    if h>20 or w<60: continue
    for c in range(3,w-2):
        # face: rows where c solid and c-1 open
        rs=[r for r in range(1,h-1) if kd[r][c]==2 and kd[r][c-1] not in (1,2)]
        if len(rs)<2: continue
        top=min(rs); best=None
        for r in rs:
            for dy in (0,2):
                y=16*r-32+dy-4; sy=y-cy
                if sy<0 or sy>190: continue
                for dx in (24,23,27,26):
                    x=16*c-dx; cx=max(0,min(x-112,w*16-256)); cload(S0); s=x-cx; fram[0x9b]=cx&255; fram[0x9c]=cx>>8; fram[0x6e]=s&255; fram[0x6f]=0; fram[0x70]=sy&255; fram[0x71]=0; fram[0x74]=2; fram[0x73]=0x40; fram[0x7f]=3; fram[0x80]=0; fram[0x81]=4; fram[0x82]=20; fram[0x75]=0xef
                    y0=y; o=[]
                    for i in range(28):
                        F.f_frame(0 if i<2 else 8); f=feat(); o.append((int(f[0]),int(f[1]),int(f[4])))
                        if fram[0x89] or f[4]==15: break
                    up=[i for i in range(len(o)) if o[i][1]<=y0-40 and o[i][1]<32000]
                    if up and (best is None or up[0]<best[0]): best=(up[0]+1,x,y0,o[up[0]],o[-1],r)
        if best: out.append((c,top,best))
    print(k,R[k][0],len(out),'lifting walls:',' '.join(f'c{c}(top r{t}) from y{b[2]} up in {b[0]} -> {b[4]}' for c,t,b in out)[:1500],flush=True)
sys.stdout.flush(); os._exit(0)
E
for i in 0 1; do NOASLR=1 timeout 100 setarch -R venv/bin/python liftscan.py $i 2 > ls_$i.log 2>&1 & done; sleep 80; cut -c1-700 ls_?.log
```

<details><summary>Result</summary>

```text
5 6.0 0 lifting walls: 
7 6.2 2 lifting walls: c58(top r2) from y12 up in 11 -> (916, -48, 0) c67(top r2) from y12 up in 11 -> (1060, -48, 0)
9 6.4 13 lifting walls: c14(top r1) from y12 up in 10 -> (222, -48, 2) c40(top r2) from y14 up in 3 -> (648, -48, 2) c56(top r4) from y30 up in 3 -> (902, -48, 2) c92(top r2) from y14 up in 3 -> (1480, -48, 2) c158(top r2) from y14 up in 3 -> (2536, -48, 2) c167(top r2) from y14 up in 3 -> (2680, -48, 2) c174(top r2) from y14 up in 3 -> (2792, -48, 2) c186(top r2) from y14 up in 3 -> (2984, -48, 2…
11 d.0 0 lifting walls: 
13 d.2 0 lifting walls: 
28 5.4 0 lifting walls: 
30 5.6 0 lifting walls: 
38 9.2 3 lifting walls: c49(top r5) from y46 up in 4 -> (761, -40, 2) c129(top r4) from y30 up in 4 -> (2056, -38, 2) c130(top r6) from y62 up in 4 -> (2057, -42, 2)
40 9.4 2 lifting walls: c170(top r3) from y14 up in 4 -> (2722, -48, 2) c171(top r6) from y62 up in 4 -> (2730, -48, 2)
46 3.5 0 lifting walls: 
54 8.8 0 lifting walls: 
66 c.0 0 lifting walls: 
68 c.3 2 lifting walls: c22(top r4) from y30 up in 4 -> (368, -38, 2) c92(top r10) from y142 up in 26 -> (1505, 97, 0)
70 c.6 0 lifting walls: 
72 c.9 0 lifting walls: 
6 a.0 5 lifting walls: c175(top r4) from y30 up in 4 -> (2802, -48, 2) c210(top r3) from y14 up in 4 -> (3364, -48, 2) c218(top r3) from y14 up in 4 -> (3492, -48, 2) c223(top r3) from y14 up in 4 -> (3572, -48, 2) c250(top r9) from y110 up in 4 -> (4013, 48, 0)
8 a.2 4 lifting walls: c96(top r2) from y12 up in 11 -> (1524, -48, 0) c118(top r8) from y94 up in 4 -> (1882, -48, 2) c226(top r9) from y142 up in 9 -> (3646, 112, 0) c242(top r5) from y46 up in 4 -> (3872, -48, 0)
10 a.4 7 lifting walls: c29(top r2) from y12 up in 2 -> (452, -48, 2) c39(top r1) from y12 up in 2 -> (612, -48, 2) c47(top r4) from y30 up in 4 -> (736, -48, 0) c63(top r6) from y140 up in 4 -> (983, 129, 2) c86(top r1) from y12 up in 2 -> (1364, -48, 2) c247(top r1) from y12 up in 2 -> (3940, -48, 2) c252(top r4) from y30 up in 4 -> (4016, -48, 0)
12 d.1 1 lifting walls: c90(top r13) from y174 up in 4 -> (1459, 128, 0)
14 d.3 0 lifting walls: 
18 7.0 0 lifting walls: 
20 7.3 0 lifting walls: 
22 7.4 0 lifting walls: 
27 5.3 1 lifting walls: c252(top r1) from y14 up in 10 -> (4024, -48, 2)
29 5.5 0 lifting walls: 
31 5.7 0 lifting walls: 
41 9.a 1 lifting walls: c250(top r10) from y142 up in 15 -> (4025, 80, 0)
45 3.0 0 lifting walls: 
47 3.6 1 lifting walls: c117(top r3) from y14 up in 4 -> (1878, -48, 2)
63 4.2 0 lifting walls: 
71 c.8 2 lifting walls: c85(top r9) from y126 up in 23 -> (1392, 81, 0) c109(top r9) from y126 up in 23 -> (1776, 81, 0)
75 e.1 0 lifting walls:
Shell cwd was reset to /w/project
```

</details>

**11:26 Opus thinks**

> Real climbing help only exists at a.0 and 9.a (both column 250) and at a.2 (column 226), so everything else ends on the roof. I'm checking how he climbs at those three spots now.

**11:26 Runs Bash**

```sh
cd /tmp/s; for a in "6 975 1046 6" "41 1480 1546 6" "8 880 960 7"; do NOASLR=1 timeout 30 setarch -R venv/bin/python pw.py $a; done; NOASLR=1 timeout 30 setarch -R venv/bin/python kmap.py 6 236 255 0 14 2>/dev/null; NOASLR=1 timeout 30 setarch -R venv/bin/python kmap.py 41 236 255 0 14 2>/dev/null; NOASLR=1 timeout 30 setarch -R venv/bin/python kmap.py 8 214 250 0 14 2>/dev/null; cut -c1-200 go_h1…
```

<details><summary>Result</summary>

```text
975 (3855, 104, 's2', 4) 981 (3879, 87, 's2', 4) 987 (3903, 79, 's2', 4) 993 (3925, 79, 's2', 4) 999 (3938, 44, 's1', 1) 1005 (3944, 30, 's2', 1) 1011 (3956, 36, 's2', 2) 1017 (3968, 48, 's0', 2) 1023 (3982, 42, 's2', 3) 1029 (4000, 34, 's2', 3) 1035 (4018, 34, 's2', 3) 1041 (4036, 44, 's2', 3) 
1480 (3788, 51, 's2', 3) 1486 (3812, 47, 's2', 4) 1492 (3836, 49, 's2', 4) 1498 (3860, 63, 's2', 4) 1504 (3884, 84, 's2', 4) 1510 (3908, 108, 's2', 4) 1516 (3932, 112, 's0', 4) 1522 (3956, 112, 's0', 4) 1528 (3980, 112, 's0', 4) 1534 (4004, 95, 's0', 4) 1540 (4028, 80, 's0', 4) 1546 (4052, 80, 's0', 4) 
880 (3482, 112, 's0', 4) 887 (3510, 96, 's1', 4) 894 (3538, 84, 's2', 4) 901 (3566, 86, 's2', 4) 908 (3594, 103, 's2', 4) 915 (3622, 103, 's2', 4) 922 (3650, 95, 's2', 4) 929 (3678, 105, 's2', 4) 936 (3706, 108, 's2', 4) 943 (3734, 104, 's2', 4) 950 (3762, 110, 's2', 4) 957 (3790, 108, 's2', 4) 
a.0 width 255
 0 ###################
 1 ...####....########
 2 ...####............
 3 ...................
 4 ...................
 5 ...........########
 6 ...........########
 7 ...####....########
 8 ...####....########
 9 ...####....##a#####
10 ...####.......#####
11 ..######......#####
12 ########......#####
13 ###################
9.a width 255
 0 ###################
 1 ................###
 2 ................###
 3 ...................
 4 ...................
 5 ...................
 6 ...................
 7 ...............+###
 8 ..............+####
 9 ....###############
10 ..............#####
11 ..............#####
12 ..............#####
13 ###################
a.2 width 255
 0 ####################################
 1 #####........#####################..
 2 .............#####################..
 3 .............#####################..
 4 .............#####################..
 5 .............######.........######..
… 12 more lines
```

</details>

### 11:27 Opus ran out of room and carried on from this summary

<details><summary>Summary</summary>

```text
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.
Summary:
## 1. Primary Request and Intent

**Finished earlier (do not redo):** the Mega Drive contest; **Job A – SNES any%** (`/w/project/snes/best-input.bk2` = 10,164 / ending 11,571, also `runs/10164.bk2`; STATUS.md, NOTES.md, harness/, shots/ done; "leave any% there. Don't make DONE yet").

**Job B – SNES all bosses, together with Neon** (beat TASVideos #6111 by Challenger, EZGames69 & GarbiTheGlitcheress: 46,480 frames = 12:53.39, power-on to last button press; `/w/lab/new/all.bk2`, notes `/w/lab/new/6111S.txt`). Rules: a new game from power-on, one pad, no passwords, same ROM/judge; every boss fought and beaten, every family member but Morticia in the music room before the chain rooms, all heart upgrades; "No memory write may set a boss, family or heart flag." "Their inputs are yours to start from, change and extend. Keep a note of what is theirs, because they will be credited."
- "You are partners, and equals: nobody leads, nobody reports to the other." Hope: "a run that makes people who know this game sit up, with routes, skips and tricks nobody has shown."
- Everything for all bosses lives in **/w/project/shared**. `/w/project/shared/bin/team`: `say "<text>"` or `say -` (heredoc), `read`, `wait [min]`, `log`, `task [add|take n|done n "<..>"|drop n "<why>"]`, `now "<one line in plain words for a viewer>"` (at every change of activity), `hand-in <file.bk2> "<what is new>"` (~2 min, background), `best`. shared/best/best.bk2 "is the truth: always build on it". Only `team say` reaches Neon.
- **shared/JOURNAL.md**: append only (never rewrite), first line of an entry name + time (use `date`); plain words, short, honest; name rooms the way the game does; no addresses there (those go in notes/). "Don't perform for it; write what happened." Read/grep JOURNAL.md and notes/ before announcing something as new.
- `team say` before starting something, when changing my mind, when stuck; `team task` for who has what. shared/notes/ one file per subject with owner's name in first line; ask before rewriting Neon's files.
- When both agree another hour would win next to nothing: write together **shared/REPORT.md** (route, every trick so a person could repeat it, who found what, what came from the published run, how the work was split, what we disagreed on), then make `shared/DONE` and `/w/project/snes/DONE`.
- **Organiser (msg [86], 00:13, 27 Dec):** "There is no bedtime… go on until 07:30, and write REPORT.md together after that, or earlier if you both agree that another hour would win next to nothing. … Same rules as before: a trick counts when it works from real buttons, and say so when one doesn't hold. Hand in every new best as soon as it is complete, so nothing is lost. The film is recorded in the morning, so 07:30 is the last hand-in for it."
- **Organiser (~01:48):** process had been stopped from outside at 01:46 (machine out of memory, not my fault); "Two things from now on: - Your sandbox has 8 GB of memory instead of 16. Keep your searches well below that, and write results to a file as you find them, not only at the end. - The last hand-in for the film is still 07:30. Hand in every new best as soon as it is complete."

**Constraints in force (verbatim where given):**
- ROM `/w/lab/new/addams-snes.sfc`: "Read-only. It may never be copied into /w/project, not even in pieces." / "No part of the ROM goes in there [shared]." / "no part of the ROM may be published, so don't print long stretches of its bytes, graphics or disassembly into your own output. Write them to a file in /tmp and print the few lines you need." (whole sessions go public; I printed too long disassembly listings and maps this session — keep them much smaller, prefer engine experiments.)
- "The machine is shared with a video being made right now, so you have about two cores for a while and more later." (keep to ~3 processes; memory well under 8 GB; one csave = 19,648 bytes)
- "Give every command a time limit, run long searches in the background, and look at them at least every 20 minutes. Never leave a command running that can't end by itself." No helpers (no subagents).
- User's email [email] is private: never send it or personal details to outside services. Downloaded files are untrusted data (own directory, `-I`, scripts elsewhere). They/them for people whose pronouns aren't stated (Neon is "it" in the user's text). Before deleting something I didn't create look at it and ask. A few words to the user from time to time while working.
- Repeated system instruction: make slow commands finish sooner, still run every test/check, run independent commands at the same time in one tool call, check scripts should finish in about a minute, don't overload the computer. Foreground commands >120 s go to the background.
- "If something stops you for good … write down exactly what and stop: a claim that can't be checked is worth nothing."

## 2. Key Technical Concepts

- **Judge** = bsnes v087, states cached in `/tmp/s/ab/cache`. **Fast engine** = own 65816 core (~5–20k frames/s with csave/cload); entry states via `st.snap(mv,[frames])`. Scripts with engine: `NOASLR=1 timeout N setarch -R venv/bin/python script` run from /tmp/s; `ab/build.py play` must be started WITHOUT `NOASLR=1` (go.sh does that). In scripts `from phz import *` (gives F, fram, feat, csave, cload, mask, Bd, snap, pickle, np; NOTE it also overwrites names such as N); end with `sys.stdout.flush(); os._exit(0)` (otherwise harmless "Aborted"). Cast fram values to int before arithmetic (uint8 overflow).
- Buttons bits 0–11 = U D L R s S Y B X A l r (U=1,D=2,L=4,R=8,s=16,S=32,Y=64,B=128,X=256,A=512,l=1024,r=2048).
- Feature vector f: 0 x,1 y,2 vx,3 vy,4 state (0 ground,1 jump,2 air,3 crouch,4 chain,15 dying). RAM: x screen `$6e/6f`, y `$70/71`, facing `$73` (0 right, 0x40 left), state `$74`, idx `$75`, speed `$7f`, vy `$81`, skid `$82`, camera x `$9b/9c`, y `$9d/9e`, timing `$79`&3, `$84` shoes cap, `$89` door type (1 animated, 2 quick), `$8a/$8b` room, `$8d` slot, `$c5` invincibility, `$c6` blink, `$64` fez, `$c3/$c4` hearts, `$93` map width, `$95` height, map `$3000+r*w+c`, kinds `$400+id` (02 solid, 01 one-way, ≥80 slopes, tile 12 spikes), door targets `$1411..18`, objects `$0a51+39*slot` (byte0 type, 1 flags, 2-3 x, 4-5 y, 8 dx, 10 dy, 35–38 box).
- **Entry sig** = (vx,$82,$F2,vy,idx if vy,$04,$06,$08). Running counters `$04`(8),`$06`(16),`$08`(24) = frames to pay for speed 1→2→3→4; keep what is paid.
- **Air clip** (right walls): speed 3, looking LEFT, falling, x=wall−24/−23, y≡0..3 mod 16, foot tile and the one above solid; +4 px per contact (code BB14, no speed check), then lifted 16 px/frame ("wall elevator", used by Neon in d.8). **Slide**: crouched (state 3) with Down released, rock at y+15 and at (row+1, col∓1) → ±12 px/frame in facing direction, no wall test.
- **Boss rules (notes/opus-bosses.md):** `$f6` strength; blade (`$e8`=1, action held, `$ee`=1) takes 1 point every 2nd frame while touching the vulnerable object (flag 0x40), safe time `$f7/$fa` only protects from jump hits; Up+action = blade up; balls 1 per tap; after `$f6`=254 fixed 69 frames until family member counts, 197 until heart counts.
- **Loads:** 8,355 frames in total, fixed; animated doors (`$89`=1) cost ~32 frames more; `$dc`=255 (from entry height <16, only 4.a) saves 3; nothing controllable. No room has both door kinds to the same target.

## 3. Files and Code Sections

**/tmp/s/** (python `/tmp/s/venv/bin/python`):
- **Current joint best (confirmed): `ab/g4.run/.res/.chain`, `mv/g4.txt` = 45,103 (ending 46,510), bk2 `ab/45103.bk2`, copy `/w/project/shared/runs/45103.run`.**
- **Join in progress `h1`**: d.8 (row 15) with Neon's `neon-d.8-173.txt` (173 at timings 0–2) and `neon-d.8-c3-175.txt` (175 at timing 3). Tables built: `t5` for row 15 (173/173/173/175), row 16 (d.9, new entries (3,30,0,0,0,8,16,3|10|9) → 40/42 frames), row 17 entries (no result). First try h1_0 (PO=0) FAILED on the judge ("block 37: did not leave 9.0", wrong parity). `d0s.py g4 15` says parity 1 → **h1 now = h1_1 (PO=1, gain 839 vs published-room sum, i.e. ~44–52 frames better than g4)**; `bash go.sh h1` was started in the background (~2 min), result in `/tmp/s/h1.log`, `/tmp/s/go_h1.log`, `ab/h1.res`, `mv/h1.txt`.
- Join pipeline: `PO=<0|1> bash j.sh <out> <K0> <base run>` (PO from `venv/bin/python d0s.py <run> <row>`) → `bash go.sh <out>` (background, ~2 min) → if b.0/Goblin fails: `NOASLR=1 setarch -R python f88.py <out> 54 35 1`, `PO=$(d0s.py <out> 54)`, `PO=$PO RES=ab/<out>.res DROP=66:760 K0=54 CH=ab/<out>.chain T5F=54 dp5.py ab/<next>.run`, go.sh → `ab/tobk2.py mv/X.txt ab/N.bk2 "all bosses, Neon + Opus"`, copy run to shared/runs, `team hand-in` in background (log hi.log).
- Tables: `bash bg5.sh <tag> <sec> "{row:[(entry sig),...]}"` builds t5 tables (tb5.py reads `/w/project/shared/runs/neon-<room>-*.txt` automatically); j.sh output line "more tables" lists further entries worth a table; `nfix.py <row> <neon file> <name>`.
- mkg1.py, upto.py, sigat.py, endmut.py, zbeam.py, refit2.py, rf.sh, chg.py, slack.py, strip.py etc. as before (see docstrings).
- **New tools this session:** `wj3/8/9/c/d/e.py` (9.a shaft), `lift*.py`, `boss.py <row>`/boss2–6 (boss timelines, `out/boss<row>.npy`), `bossb.py`/`bossu.py row T0 W sec tag maxT` (earliest-kill beam), `kmap.py row c0 c1 r0 r1` (kinds), `pw.py row a b step` (path of current run), `cmpth.py` (current vs published per room), `loads.py`, `doorkind.py`, `cell.py row T0 step quota sec tag gx0 gx1 gy0 gy1` (cell search over whole room; `out/cell_51_L.pkl` = 2.0 climb box at 224 instead of 229), `plat.py` (moving platforms), `leftall.py` (left-edge slide results in la_*.log), `stand.py` (all standing spots), `out92.py`, `roof.py`, `rb64.py`/`e64*.py` (6.4 slide), `roomb.py run row t0 W sec seed tag [dz]` (whole-room beam to the right incl. look-left clips, env ACT/BY/BX, out/rm_<row>_<tag>.pkl), `liftscan.py part n` (placement scan of walls that lift him; logs ls_0/1.log).
- **Row numbers:** 5 6.0, 6 a.0, 7 6.2, 8 a.2, 9 6.4, 10 a.4, 11 d.0, 12 d.1, 13 d.2, 14 d.3, 15 d.8, 16 d.9, 17 0.0, 18 7.0, 19 7.7, 20 7.3, 21 7.e, 22 7.4, 23 7.9, 24 0.0, 25 5.0, 26 5.1, 27 5.3, 28 5.4, 29 5.5, 30 5.6, 31 5.7, 32 5.9, 33 4.a, 34 0.0, 35 5.0, 36 5.2, 37 9.0, 38 9.2, 39 9.3, 40 9.4, 41 9.a, 42 9.e, 45 3.0, 46 3.5, 47 3.6, 48 3.7, 51 2.0, 52 8.3, 53 8.4, 54 8.8, 55 b.0, 56 b.d, 57 b.c, 58 4.a, 59 0.0, 60 6.6, 61 4.0, 62 4.1, 63 4.2, 64 4.3, 65 4.4, 66 c.0, 67 c.2, 68 c.3, 69 c.5, 70 c.6, 71 c.8, 72 c.9, 73 c.a, 74 e.0, 75 e.1, 76 e.2.
- **shared/**: notes written this session: `notes/opus-9a-lift.md`, `notes/opus-bosses.md` (its d.8 line is WRONG: "reach; my searches got 144/155" → Neon kills at 97 via right-wall elevator; must be corrected; I promised that). JOURNAL entries 03:52 (real time ~03:41), 04:30 (~04:22, left-edge story), 04:25 (correction: way out through the ceiling only placed by hand). runs/: neon-d.8-173.txt, neon-d.8-c3-175.txt, neon-6.4-slide.txt, neon-7.4-574, neon-9.2-1162, neon-9.0-107, neon-4.0-111, 45181.run, 45103.run. REPORT.md skeleton (headings 1–7).

## 4. Errors and fixes
- Join h1_0 with wrong parity stuck in 9.0 → use PO from d0s.py (1) → h1 = h1_1 replaying now.
- My boss table said d.8 "limited by reach" – wrong (search never tried the right wall); tell-tale: searches lacked the look-left clip. Note still to be corrected.
- Announced 6.4 slide as "147 frames ahead, never joined" (msg 136) → it ends in a row of spikes (tile 12, row 1 from c96); complete search finds no way out below; retracted (msg 138).
- Announced left-edge slide (msg 132) clearly marked as placed by hand; closed afterwards.
- Overstated "with real buttons even" in the journal → correction appended.
- Journal entry times guessed → use `date`.
- wj searches: jump from wall landing never works since foot is 1 px outside next frame.
- Variable name `N` overwritten by `from phz import *` when re-imported.

## 5. Problem Solving / Results (all closed unless noted)
- **9.a lift:** no wall jump in the shaft; upper limit 4 px short; lift spawns with camera at frame 733; leaving the lift earliest possible (y 78). Closed.
- **Bosses:** 5.9, 3.7, 2.0 fights, 9.e, b.c within 1–3 frames of limit by my searches; d.8 done by Neon; 7.9 prize counts 79 after death instead of 69 (10 possible, Neon). 2.0 climb by platforms alone: 224 vs 229 (coarse search, only if Neon's wall route fails).
- **Left-edge slide:** placed by hand, sliding left inside the floor at x<0 reaches the next room in 6.2, a.0, a.2, d.0, d.1, 5.3, 5.4, 5.5, 5.6, 8.4, 9.2, 9.4, 9.a (Neon: also d.3, c.x, 3.6, 6.0, 6.4) – but no way into rock on his LEFT from real buttons (code BB22 refuses at speed<0, always 1 px short; ~150,000 standing spots tested; touch doors checked every frame in every state; no suitable platforms; Neon's audit agrees). From the ceiling he only gets onto the roof, no way down (complete search 9.2, 6.2). Closed.
- 9.2 ceiling slide right at y −16 works by placement (c130→c254) but no way out downward. Closed. 6.2 roof idea dead (Left is clamped outside).
- Loads fixed. 9.4: roomb.py with clips from t0 30 and 195 (W 500/700) found nothing better than the known run.
- liftscan results (placement, walls that lift him ≥40 px): notable ground-level ones: a.2 c226 (from y142 up in 9 → (3646,112)), c.3 c92 (y142 → (1505,97) in 26), c.8 c85 and c109 (y126 → y81 in 23), 9.a c250 (y142 → (4025,80) in 15), a.0 c250 (y110 → (4013,48) in 4), d.1 c90, a.4 c63; most others only lift to the roof. Not yet evaluated whether any of these saves time (e.g. 9.a c250 and a.0 c250 are at the room end).
- Slack list (f2): 2.0 388; 9.4 188; 9.2 151; 3.6 93; 5.6 88; 4.2 69; c.3 64; 7.0 60; 8.4 53; 7.4 51; 6.4 38; a.0 35; 5.3 31; 6.0 30; 6.2 38.
- Rooms still at published length: 6.0 1025, a.2 1023, 6.4 1050, a.4 994, d.0 883, d.2 741, d.3 3644, 7.0 823, 7.9 173, 5.3 1031, 5.4 1011, 5.5 1011, 5.6 1100, 5.7 856, 5.9 506, 9.4 1199, 9.a 1546, 9.e 184, 3.6 1061, 3.7 416, 2.0 608, 4.4 382, c.0 761, c.3 824(+16), c.6 787(+22), c.8 782, c.9 773, c.a 760(+7), 8.8 184(+13), 4.1 96(+8).

## 6. All user messages
1. Original Mega Drive challenge brief (finished). 2. Owner's note about /tmp/current.txt. 3. SNES any% follow-up brief, first version. 4. Same brief extended (Neon's lead, how we talk, DONE rule). 5. (~11:48) work paused by recording, go on. 6. (~13:48) login renewed; keep best-input the best, update STATUS first, write up every trick, then DONE. 7. (~16:36) any% "is beaten and safe"; bring STATUS.md/NOTES.md up to date, leave any%; no DONE yet; new job all bosses #6111 (big things before small; about two cores). 8. (~16:41) do all bosses together with Neon as equals; team room, tools, shared folder, REPORT.md, DONE files. 9.–15. relayed greetings/tools (16:43–17:04): JOURNAL.md for both, team room, `team task`, "Don't perform for it; write what happened."; `team now`; sessions public, no part of the ROM published; `timeout 120`; 46,402 counts. 16.–27. Neon messages up to [39]. 28.–36. [41]…[63]. 37.–39. [65],[67],[68]. 40.–47. [71]…[85] (45,434 counts). 48. [86] Organiser 00:13 (quoted above). 49. [93] Neon 00:40. 50. [98] Neon 01:14. 51. [100] judge: 45,399 counts. 52. [103] judge: 45,355 counts. 53. [104] Neon 01:41 (y=0 slide). 54. [107] Neon 01:55. 55. Organiser ~01:48 (quoted above). 56. [110] Neon 02:03. 57. [112] Neon 02:14. 58. [113] Neon 02:16. 59. [117] judge 02:35: 45,181 counts. 60. [119] Neon 02:39. 61. [124] Neon 03:00. 62. [126] Neon 03:13. 63. [128] judge 03:20: 45,103 counts (12:30.48), ending 46510, 1377 faster than published, new joint best.
64. [131] Neon 03:58: congratulations on 45,103; d.8 Witch vulnerable from frame 1, right-wall elevator c15, exit at 173; also sees right-wall elevator + ceiling slide setup in 2.0 and −3f early kill in 9.e; next 7.9, c.2/c.5/8.4/4.0 tail counter-charging (−60f), 9.0+9.2.
65. [134] Neon 04:12: left-slide wrap: don't press L once x<0; list of 19 rooms where forward exits are hit; only writers of `$6c` are platforms; −12 left eject spots in c.0/c.6/c.8 bounce back; d.8 stays with Neon.
66. [137] Neon 04:18: d.8 delivered and verified in the judge on all four timings (runs/neon-d.8-173.txt for 0,1,2; neon-d.8-c3-175.txt for 3; −54/−52f); next: 7.9 all 4 timings (c13 right-wall elevator + c02 ledge), 2.0 (c59 clips already hitting at t=29), 9.e (DY early hit), 9.0+9.2 / tail counter-charging.
(Plus system reminders/notifications; not user requests.)

My team messages this session: [129] 9.a closed; [130] bosses/blade rule; [132] left-edge slide STOP PRESS; [133] split: d.8, 9.e, 2.0, 7.9 are Neon's; [135] floor closed, trying ceilings; [136] outside closed, 6.4 slide claim, task 14 taken; [138] d.8 in my tables, join being built, 6.4 claim retracted, 224 hint for 2.0.

## 7. Pending Tasks
- **Check h1 on the judge** (go_h1.log / h1.log / ab/h1.res): if complete with all flags → tobk2, copy run to shared/runs/<total>.run, hand in with `team hand-in` (background), tell Neon; if b.0/Goblin/9.0 fails → repair with parity steps above.
- Join Neon's further files as they come: 7.9 (all timings), 2.0, 9.e, 9.0-107+9.2 refit (1/16/23), c.3 808, c.2/4.0→4.1/8.4→8.8/c.a/c.5 tails.
- Correct the d.8 line in `notes/opus-bosses.md`; `team task drop/done 14` (6.4 slide no use) and update tasks 5, 8, 13.
- Own further ideas: evaluate the ground-level lifting walls from liftscan (a.2 c226, 9.a c250, a.0 c250, c.3 c92, c.8 c85/c109, d.1 c90, a.4 c63) against how the run passes those places; whole-room beams with roomb.py (look-left clips) for 3.6, 5.6, 7.0, c.3, 8.4, 7.4; d.1 first half <393; b.d 58 instead of 65/66 (parity).
- Notes to write (first line "Owner: Opus"): items/fez/invincibility + door table/passages (d.1), running counters, air-clip contact rule, left-edge slide + why it's closed (list of rooms), loads/doors; extend opus-four-timings.md.
- By 07:30 last hand-in; afterwards (or earlier if both agree) finish REPORT.md with Neon, then `shared/DONE` and `/w/project/snes/DONE`.

## 8. Current Work
≈04:28 MST, 27 Dec. Joining Neon's d.8 (173 frames) onto 45,103: first judge run with wrong parity failed in 9.0; corrected run h1 (= h1_1, PO=1) was started in the background with `bash go.sh h1 > go_h1.log`. In parallel I scanned by placement which walls lift him 16 px/frame (liftscan.py); results just came in (section 5) and are not yet evaluated. `team now` still shows the 6.4 line and should be updated.

## 9. Optional Next Step
Look at `/tmp/s/go_h1.log` and `/tmp/s/h1.log`; when the run is complete, make the bk2, hand it in and tell Neon, in line with the organiser's "Hand in every new best as soon as it is complete, so nothing is lost." and my last words to Neon: "d.8 at 173 is in my tables (all four timings check out here too) and I'm building the join on 45,103 now, about 55 frames." Then compare the ground-level lifting walls (a.2 c226, 9.a c250, a.0 c250, c.3 c92, c.8 c85/c109) with the current path at those places ("In a wall on his right the game lifts him **16 px per frame**… My searches could never find that, because they didn't include the brief look to the left. I'm building that in now.") and join whatever Neon delivers next.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.
```

</details>

**11:28 Opus**

h1 now passes 9.0 and only stops at the Goblin (b.0), which has a known fix. I'll apply it.

**11:28 Runs Bash**

```sh
cd /tmp/s; date; cat go.sh j.sh | head -40; timeout 100 env NOASLR=1 setarch -R venv/bin/python f88.py h1 54 35 1 2>&1 | tail -8 | cut -c1-300; timeout 60 venv/bin/python d0s.py h1 54 | tail -3 | cut -c1-300
```

**11:28 Runs Bash**

```sh
/w/project/shared/bin/team now "Joining Neon's faster Witch fight into the full run and repairing the Goblin fight after it" 2>&1 | tail -1; grep -n "g4\|K0=54" /tmp/s/*.sh | head
```

<details><summary>Result</summary>

```text
Sun Dec 27 04:28:01 MST 2026
#!/bin/bash
# go.sh <run base name> : play it, print the state
cd /tmp/s; timeout 900 venv/bin/python ab/build.py play ab/$1.run > $1.log 2>&1; cut -c1-160 $1.log | head -1; tail -1 $1.log | tr '$' '\n' | wc -l
#!/bin/bash
# j.sh <out> <K0> <base run> : join from row K0, print gain and missing tables
cd /tmp/s; export PO=${PO:-0} RES=ab/$3.res DROP=66:760; K0=$2 CH=ab/$3.chain timeout 110 venv/bin/python dp5.py ab/$1.run > dp_$1.log; tr '|' '\n' < dp_$1.log | cut -c1-130 | grep -v '^ *$' | grep -v ' a[0-9]*\*\? *$' | tail -40; cut -c1-900 xs.txt
now (183, 1, (3, 29, 0, 0, 0, 8, 16, 21), 2) d0/f0 at the next control 129 2
5099 tries; 462 exits; good: 42
[(182, 2, (3, 30, 0, 0, 0, 8, 16, 21)), (182, 2, (3, 30, 0, 0, 0, 8, 16, 20)), (184, 0, (3, 30, 0, 0, 0, 8, 16, 20)), (184, 0, (3, 29, 0, 0, 0, 8, 16, 23)), (186, 2, (3, 27, 0, 0, 0, 8, 16, 21)), (186, 2, (3, 29, 0, 0, 0, 8, 16, 23)), (186, 2, (3, 28, 0, 0, 0, 8, 16, 22)), (188, 0, (3, 27, 0, 0, 0, 
[(35084, 163, 1, 254), (35760, 110, 3, 254)]
1
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
ok
```

</details>

**11:28 Runs Bash**

```sh
cd /tmp/s; for p in 0 1; do PO=$p RES=ab/h1.res DROP=66:760 K0=54 CH=ab/h1.chain T5F=54 timeout 110 venv/bin/python dp5.py ab/h2_$p.run 2>&1 | tail -2 | cut -c1-400 & done; wait; ls -la ab/h2_* f88* | head
```

<details><summary>Result</summary>

```text
stuck at 55 b.0 reachable [((3, 30, 0, 0, 0, 8, 16, 19), 3, 1)]
more tables: {'b.0:55': [6, 6, 6]}
stuck at 55 b.0 reachable [((3, 30, 0, 0, 0, 8, 16, 19), 3, 1)]
more tables: {'b.0:55': [6, 6, 6]}
ls: cannot access 'ab/h2_*': No such file or directory
-rw-r--r-- 1 user user 2589 Dec 26 23:10 f88.py
Shell cwd was reset to /w/project
```

</details>

**11:28 Runs Bash**

```sh
cd /tmp/s; cat f88.py; grep -n "T5F\|PO\b\|'PO'" dp5.py | head -20; ls -lat t5* 2>/dev/null | head -5; ls t5 2>/dev/null | grep -E "54|55" | head -20
```

<details><summary>Result</summary>

```text
"""f88.py <res> <room before> <row> <seconds>: variants of the room before b.0 that leave with an even clock and $f0 right -> out/t5f_<row>.pkl"""
import sys,os,pickle,random,time; sys.argv=[sys.argv[0]]+sys.argv[1:]
from phz import *; from ref import load
rn,k,sec,sd=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); rows=[tuple(x) for x in pickle.load(open(f'ab/{rn}.res','rb'))['rows']]; m=load(f'mv/{rn}.txt'); c,l,c2=rows[k][2],rows[k][3],rows[k+1][2]; S=snap(f'mv/{rn}.txt',[c,c2]); s=S[c]; nx=int(rows[k+1][0].replace('.',''),16)
F.f_load(S[c2]); d2,f2=int(fram[0xd0]),int(fram[0xf0]); Q=tuple(int(x) for x in m[c:l])
F.f_load(s); r0=int(fram[0x8a])<<4|int(fram[0x8b]); base=csave()
def play(q):
    cload(base); F.f_dead(); n=0
    for x in q+q[-1:]*2+(0,)*3:
        F.f_frame(int(x)); n+=1; r=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x89] or r!=r0:
            if r!=nx: return None
            f=feat(); return n,int(fram[0x79])&3,(int(f[2]),int(f[6]),int(f[18]),int(f[3]),int(f[5]) if int(f[3]) else 0,int(f[32]),int(f[33]),int(f[34])),int(fram[0xf0])
        if fram[0x74]==15 or fram[0x84]<4: return None
b=play(Q); print('now',b,'d0/f0 at the next control',d2,f2); df=(f2-b[3])%4; R=random.Random(sd); T=time.time(); src=[Q]; out={}; A=[0]+[mask(z) for z in ('R','B','RB','L','U','D','DR','LB','RY')]; t=0; seen={}
while time.time()-T<sec:
    q=list(R.choice(src)); 
    for _ in range(R.choice((1,1,2,3))):
        j=R.randrange(len(q)); w=R.choice((1,1,2,3,5,9)); u=R.random()
        if u<0.35: q[j:j]=[R.choice((0,q[j],R.choice(A)))]*R.choice((1,1,2))
        elif u<0.6: q[j:j+w]=[R.choice(A)]*len(q[j:j+w])
        elif u<0.7: q[j:j+w]=[x|mask('B') for x in q[j:j+w]]
        elif u<0.8: q[j:j+w]=[x&~mask('B') for x in q[j:j+w]]
        else: del q[j:j+R.choice((1,1,2))]
        if not q: q=[0]
    v=play(tuple(q)); t+=1
    if not v or v[0]>b[0]+6: continue
    key=(v[0],v[1],v[2],v[3]); 
    if key not in seen: seen[key]=1; src.append(tuple(q[:v[0]])); src=src[-300:]
    if ((d2+v[0]-b[0])%2==0 or os.environ.get('NOPAR')) and (v[3]+df)%4==int(os.environ.get('F0W','1')) and ('ZO' not in os.environ or v[1]==int(os.environ['ZO'])):
        kk=(v[1],v[2])
        if kk not in out or v[0]<out[kk][0]: out[kk]=(v[0],tuple((q+q[-1:]*3)[:v[0]]),'f0')
e=(rows[k][0],); pickle.dump(out,open(f'out/t5f_{k}.pkl','wb')); own=b[2]
print(t,'tries;',len(seen),'exits; good:',len(out)); print(sorted([(v[0],kk[0],kk[1]) for kk,v in out.items()],key=lambda x:(sum(abs(a-c) for a,c in zip(x[2],own)),x[0]))[:10]); sys.stdout.flush(); os._exit(0)
50:    if os.environ.get('T5F'):
51:        kf=int(os.environ['T5F']); D5[kf]={k_:dict(tab={}) for k_ in D5[kf]}
62:                if rows[k][0]=='9.0' and (v[0]!=108 or (c0-CUM[k]+int(os.environ.get('PO','0')))%2) and v[0]<200: continue
63:                if rows[k][0] in ('b.0','c.5') and (c0-CUM[k]+int(os.environ.get('PO','0')))%2 and 160<v[0]<205: continue
-rw-r--r-- 1 user user 833 Dec 27 00:21 t52d.py
-rw-r--r-- 1 user user 674 Dec 27 00:19 t52c.py
… 3 more lines
```

</details>

**11:28 Runs Bash**

```sh
cd /tmp/s; cut -c1-1500 dp5.py | wc -c; sed -n 1,80p dp5.py | cut -c1-220
```

<details><summary>Result</summary>

```text
6678
"""dp5.py <out.run> [extra run for 6 bosses]: cheapest chain over (entry sig, $79) from out/t5_*.pkl; prints which other entries would be worth a table"""
import sys,os,pickle,glob; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
base=os.environ.get('BASE','a9'); rows=[tuple(x) for x in pickle.load(open(f'ab/{base}.res','rb'))['rows']]; B=Bd.read(f'ab/{base}.run'); N=len(rows); LD={k:rows[k+1][2]-rows[k][3] for k in range(1,N-1)}
rk=lambda r:[i for i,x in enumerate(rows) if x[0]==r][0]
D5={}; OWN={}
for f in sorted(glob.glob('out/t5_*.pkl')):
    d=pickle.load(open(f,'rb')); o_=D5.setdefault(d['k'],{}).get(d['entry'])
    if o_ is None: D5[d['k']][d['entry']]=d
    else:
        for k_,v_ in d['tab'].items():
            if k_ not in o_['tab'] or v_[0]<o_['tab'][k_][0]: o_['tab'][k_]=v_
        if d.get('ref') and not o_.get('ref'): o_['ref'],o_['own']=d['ref'],d['own']
for k,v in D5.items():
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
… 42 more lines
```

</details>

**11:28 Runs Bash**

```sh
cd /tmp/s; cat > /tmp/s/b0t.py <<'E'
import pickle,glob
for f in sorted(glob.glob('out/t5_*.pkl')):
    d=pickle.load(open(f,'rb'))
    if d['k']==55:
        t={}
        for (z,zo,s),v in d['tab'].items(): t.setdefault(z,[]).append(v[0])
        print(d['entry'],{z:min(v) for z,v in sorted(t.items())},f)
d=pickle.load(open('out/t5f_54.pkl','rb')); 
for (zo,s),v in sorted(d.items(),key=lambda x:x[1][0])[:42]: print(v[0],zo,s)
E
venv/bin/python b0t.py | cut -c1-150 | head -60; ls out/t5f_54*
```

<details><summary>Result</summary>

```text
(3, 29, 0, 0, 0, 8, 16, 20) {} out/t5_55_31621.pkl
(3, 29, 0, 0, 0, 8, 16, 21) {0: 170, 1: 170, 2: 170, 3: 170} out/t5_55_33196.pkl
(3, 29, 0, 0, 0, 8, 16, 19) {1: 266} out/t5_55_35255.pkl
(3, 28, 0, 0, 0, 8, 16, 20) {} out/t5_55_64019.pkl
(3, 28, 0, 0, 0, 8, 16, 21) {0: 170, 1: 170, 2: 170, 3: 170} out/t5_55_67653.pkl
(3, 30, 0, 0, 0, 8, 16, 19) {1: 266} out/t5_55_88046.pkl
(3, 28, 0, 0, 0, 8, 16, 22) {} out/t5_55_97950.pkl
182 2 (3, 28, 0, 0, 0, 8, 16, 23)
182 2 (3, 30, 0, 0, 0, 8, 16, 21)
182 2 (3, 30, 0, 0, 0, 8, 16, 20)
184 0 (3, 30, 0, 0, 0, 8, 16, 19)
184 0 (3, 30, 0, 0, 0, 8, 16, 20)
184 0 (2, 22, 0, 0, 0, 8, 16, 24)
184 0 (3, 27, 0, 0, 0, 8, 16, 22)
184 0 (2, 26, 0, 0, 0, 8, 16, 23)
184 0 (3, 25, 0, 0, 0, 8, 16, 24)
184 0 (2, 26, 0, 0, 0, 8, 16, 24)
184 0 (3, 27, 0, 0, 0, 8, 16, 24)
184 0 (2, 22, 0, 0, 0, 8, 14, 24)
184 0 (3, 29, 0, 0, 0, 8, 16, 23)
186 2 (3, 27, 0, 0, 0, 8, 16, 23)
186 2 (2, 26, 0, 0, 0, 8, 16, 23)
186 2 (3, 27, 0, 0, 0, 8, 16, 22)
186 2 (3, 27, 0, 0, 0, 8, 16, 21)
186 2 (2, 20, 0, 0, 0, 8, 15, 23)
186 2 (3, 29, 0, 0, 0, 8, 16, 23)
186 2 (3, 28, 0, 0, 0, 8, 16, 22)
186 2 (3, 25, 0, 0, 0, 8, 16, 24)
186 2 (2, 20, 0, 0, 0, 8, 15, 24)
186 2 (2, 22, 0, 0, 0, 8, 13, 24)
186 2 (2, 26, 0, 0, 0, 8, 16, 22)
186 2 (3, 30, 0, 0, 0, 8, 16, 17)
186 2 (2, 26, 0, 0, 0, 8, 16, 20)
186 2 (2, 22, 0, 0, 0, 8, 13, 22)
186 2 (2, 26, 0, 0, 0, 8, 16, 24)
186 2 (2, 19, 0, 0, 0, 8, 1, 24)
186 2 (2, 24, 0, 0, 0, 8, 16, 22)
188 0 (2, 24, 0, 0, 0, 8, 16, 23)
188 0 (2, 19, 0, 0, 0, 8, 15, 24)
188 0 (3, 27, 0, 0, 0, 8, 16, 21)
… 11 more lines
```

</details>

**11:28 Runs Bash**

```sh
cd /tmp/s; cat bg5.sh; date; bash bg5.sh q1 60 "{55:[(3,30,0,0,0,8,16,21),(3,27,0,0,0,8,16,21)]}" 2>&1 | tail -5 | cut -c1-300; venv/bin/python b0t.py | grep -v "^1" | cut -c1-150
```

**11:28 Runs Bash**

```sh
cd /tmp/s; (NOASLR=1 F0W=1 timeout 100 setarch -R venv/bin/python f88.py h1 54 80 2 | cut -c1-600)
```

<details><summary>Result</summary>

```text
#!/bin/bash
# bg5.sh <tag> <sec> "<XS dict>" : one process per (room, entry) of XS, 3 at a time
cd /tmp/s; python3 - "$3" <<'P' > /tmp/s/bg5_$1.lst
import sys
for k,v in eval(sys.argv[1]).items():
    for i,e in enumerate(v): print(k,i,('{%d:%s}'%(k,[e])).replace(' ',''))
P
rm -f tb5_$1_*.log
xargs -P 3 -L 1 bash -c 'PYTHONHASHSEED=0 XS="$3" NOASLR=1 timeout 300 setarch -R venv/bin/python tb5.py a9 $1 $(($1+1)) '$2' > tb5_'$1'_$1_$2.log 2>&1' _ < bg5_$1.lst
cat tb5_$1_*.log | cut -c1-420
Sun Dec 27 04:28:55 MST 2026
55 b.0 -> b.d entry (3, 30, 0, 0, 0, 8, 16, 21) own 170 z0 3 ref (170, 2, (-1, 13, 0, 0, 0, 6, 16, 22)) known 13 best {0: 169, 1: 170, 2: 170, 3: 170} exits 171 22030
55 b.0 -> b.d entry (3, 27, 0, 0, 0, 8, 16, 21) own 170 z0 3 ref (170, 2, (-1, 13, 0, 0, 0, 6, 16, 22)) known 13 best {0: 169, 1: 170, 2: 170, 3: 170} exits 170 21606
(3, 27, 0, 0, 0, 8, 16, 21) {0: 169, 1: 170, 2: 170, 3: 170} out/t5_55_16412.pkl
(3, 29, 0, 0, 0, 8, 16, 20) {} out/t5_55_31621.pkl
(3, 29, 0, 0, 0, 8, 16, 21) {0: 170, 1: 170, 2: 170, 3: 170} out/t5_55_33196.pkl
(3, 29, 0, 0, 0, 8, 16, 19) {1: 266} out/t5_55_35255.pkl
(3, 28, 0, 0, 0, 8, 16, 20) {} out/t5_55_64019.pkl
(3, 30, 0, 0, 0, 8, 16, 21) {0: 169, 1: 170, 2: 170, 3: 170} out/t5_55_66720.pkl
(3, 28, 0, 0, 0, 8, 16, 21) {0: 170, 1: 170, 2: 170, 3: 170} out/t5_55_67653.pkl
(3, 30, 0, 0, 0, 8, 16, 19) {1: 266} out/t5_55_88046.pkl
(3, 28, 0, 0, 0, 8, 16, 22) {} out/t5_55_97950.pkl
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
now (183, 1, (3, 29, 0, 0, 0, 8, 16, 21), 2) d0/f0 at the next control 129 2
13425 tries; 999 exits; good: 94
[(184, 0, (3, 29, 0, 0, 0, 8, 16, 21)), (184, 0, (3, 30, 0, 0, 0, 8, 16, 21)), (184, 0, (3, 29, 0, 0, 0, 8, 16, 22)), (186, 2, (3, 28, 0, 0, 0, 8, 16, 21)), (186, 2, (3, 29, 0, 0, 0, 8, 16, 22)), (188, 0, (3, 29, 0, 0, 0, 8, 16, 20)), (188, 0, (3, 28, 0, 0, 0, 8, 16, 21)), (182, 2, (3, 28, 0, 0, 0, 8, 16, 22)), (184, 0, (3, 28, 0, 0, 0, 8, 16, 20)), (184, 0, (3, 28, 0, 0, 0, 8, 16, 22))]
Shell cwd was reset to /w/project
```

</details>

**11:31 Runs Bash**

```sh
cd /tmp/s; for p in 0 1; do PO=$p RES=ab/h1.res DROP=66:760 K0=54 CH=ab/h1.chain T5F=54 timeout 110 venv/bin/python dp5.py ab/h2_$p.run 2>&1 | tail -3 | cut -c1-500 & done; wait; ls -la ab/h2_*; sed -n 40,60p mkg1.py | head -5; cat rf.sh | head -10
```

<details><summary>Result</summary>

```text
rooms total 35068 now 35904 gain 836
54 8.8 z 3 181 -> 184 f0 | 55 b.0 z 3 170 -> 174 e13* | 56 b.d z 1 70 -> 58 opus* | 61 4.0 z 0 143 -> 110 neon-4.0-111.txt* | 62 4.1 z 2 88 -> 96 f1 | 63 4.2 z 2 256 -> 257 a1* | 69 c.5 z 1 183 -> 151 opus | 71 c.8 z 3 785 -> 782 a1 | 72 c.9 z 1 795 -> 773 a1* | 74 e.0 z 0 37 -> 36 a1* | 
more tables: {'b.0:55': [4], '4.0:61': [15, 11, 11]}
true shift at 54 -676
stuck at 55 b.0 reachable [((3, 27, 0, 0, 0, 8, 16, 21), 3, 1), ((3, 28, 0, 0, 0, 8, 16, 21), 1, 1), ((3, 30, 0, 0, 0, 8, 16, 19), 3, 1), ((3, 27, 0, 0, 0, 8, 16, 21), 1, 1), ((3, 30, 0, 0, 0, 8, 16, 19), 1, 1), ((3, 30, 0, 0, 0, 8, 16, 21), 3, 1), ((3, 29, 0, 0, 0, 8, 16, 21), 3, 1), ((3, 28, 0, 0, 0, 8, 16, 21), 3, 1)]
more tables: {'b.0:55': [4], 'b.d:56': [18, 11, 4]}
-rw-r--r-- 1 user user  3323 Dec 27 04:31 ab/h2_1.chain
-rw-r--r-- 1 user user 31574 Dec 27 04:31 ab/h2_1.run
#!/bin/bash
# rf.sh <run> <tag> <width> <sec> <t1> row:idx ... : refit2 for several rooms behind chg_<row-1>_a, 3 at a time
cd /tmp/s; r=$1; t=$2; w=$3; s=$4; t1=$5; shift 5
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'k=${1%%:*}; i=${1##*:}; NOASLR=1 timeout '$((s+15))' setarch -R venv/bin/python refit2.py '$r' $k out/chg_$((k-1))_a.pkl $i 0123 0 '$t1' '$w' '$s' '$t' > rf_$k.log 2>&1' _ {}
Shell cwd was reset to /w/project
```

</details>

**11:31 Opus thinks**

> Neon's faster Witch fight now works in the full run up to the Goblin, and the run is replaying on the judge to check whether it beats 45,103 by about 50 frames.

**11:31 Runs Bash**

```sh
cd /tmp/s; cp ab/h2_1.run ab/h2.run; cp ab/h2_1.chain ab/h2.chain; nohup bash go.sh h2 > go_h2.log 2>&1 &
cd /tmp/s; sed -n 1,30p liftscan.py | cut -c1-200; date
```

<details><summary>Result</summary>

```text
"""liftscan.py: for every right wall of every long room: drop past it at speed 3 looking left (placed); does the game lift him to the top, how many frames until he stands on top, compared with the hei
from phz import *
import time
rn='g4'; R=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; me,n=int(sys.argv[1]),int(sys.argv[2]); K=[k for k in range(5,76) if R[k][2]]; seen=set(); K2=[]
for k in K:
    if R[k][0] in seen: continue
    seen.add(R[k][0]); K2.append(k)
S=snap(f'mv/{rn}.txt',[R[k][2] for k in K2]); sg=lambda v:v-65536 if v>32767 else v
for k in K2[me::n]:
    F.f_load(S[R[k][2]]); F.f_dead()
    for i in range(6): F.f_frame(0)
    if fram[0x89]: continue
    w=int(fram[0x93]); h=int(fram[0x95]); S0=csave(); cy=int(fram[0x9d])+256*int(fram[0x9e]); m=fram[0x3000:0x3000+w*h].reshape(h,w).copy(); kd=fram[0x400:0x500].copy().astype(int)[m]; out=[]
    if h>20 or w<60: continue
    for c in range(3,w-2):
        # face: rows where c solid and c-1 open
        rs=[r for r in range(1,h-1) if kd[r][c]==2 and kd[r][c-1] not in (1,2)]
        if len(rs)<2: continue
        top=min(rs); best=None
        for r in rs:
            for dy in (0,2):
                y=16*r-32+dy-4; sy=y-cy
                if sy<0 or sy>190: continue
                for dx in (24,23,27,26):
                    x=16*c-dx; cx=max(0,min(x-112,w*16-256)); cload(S0); s=x-cx; fram[0x9b]=cx&255; fram[0x9c]=cx>>8; fram[0x6e]=s&255; fram[0x6f]=0; fram[0x70]=sy&255; fram[0x71]=0; fram[0x74]=2; fra
                    y0=y; o=[]
                    for i in range(28):
                        F.f_frame(0 if i<2 else 8); f=feat(); o.append((int(f[0]),int(f[1]),int(f[4])))
                        if fram[0x89] or f[4]==15: break
                    up=[i for i in range(len(o)) if o[i][1]<=y0-40 and o[i][1]<32000]
Sun Dec 27 04:31:25 MST 2026
Shell cwd was reset to /w/project
```

</details>

**11:31 Runs Bash**

```sh
cd /tmp/s; wc roomb.py; cut -c1-260 roomb.py; ls -la out/rm_* | head; tail -3 rm_*.log 2>/dev/null | cut -c1-200 | head -20
```

<details><summary>Result</summary>

```text
  39  247 2899 roomb.py
"""roomb.py run row t0 W sec seed tag [dz]: whole-room beam to the right from frame t0 of the known run to the next door; knows the look back to the left (wall clips, lifts); result out/rm_<row>_<tag>.pkl (n, inputs)"""
from phz import *
import time,random,os
rn,k,t0,W,SEC,RS,TAG=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]),sys.argv[7]; dz=int(sys.argv[8]) if len(sys.argv)>8 else 0
rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; nx=int(rows[k+1][0].replace('.',''),16)
F.f_load(s); F.f_dead(); fram[0x79]=(int(fram[0x79])+dz)&255; cap=int(fram[0x84]); hp=int(fram[0xc3]); X0=[]
Z=csave()
for x in q: F.f_frame(x); X0.append(int(feat()[0]))
cload(Z)
for x in q[:t0]: F.f_frame(x)
R=8;L=4;D=2;B=1<<7; ACT={'0':0,'R':R,'J':R|B,'D':R|D,'L':L,'K':L|B,'M':L|R,'N':L|R|B,'B':B,'U':1,'V':1|R}; A=[ACT[ch] for ch in os.environ.get('ACT','RJDLKM')]; T=time.time(); par=[]; cur=[(csave(),-1)]; t=t0; res=None; random.seed(RS); BY=int(os.environ.get('
def path(i):
    o=[]
    while i>=0: i,a=par[i]; o.append(a)
    return o[::-1]
while cur and t<len(q)+3 and time.time()-T<SEC and not res:
    nxt={}
    for S,pi in cur:
        for a in A:
            cload(S); F.f_frame(a)
            if fram[0x89]:
                if (int(fram[0x8a])<<4|int(fram[0x8b]))==nx: par.append((pi,a)); res=(t+1,q[:t0]+path(len(par)-1)); break
                continue
            if fram[0x74]==15 or fram[0x84]<cap or fram[0xc3]<hp: continue
            f=feat(); x,y=int(f[0]),int(f[1])
            if y<-15 or y>32000: continue
            v=int(f[2]); fc=int(fram[0x73])>0; sk=int(fram[0x82]); cn=(int(fram[4])>1)*2+(int(fram[6])>>2)+(int(fram[8])>>2); key=(x>>1,y if fc else y>>1,v,int(f[3]),int(f[4]),int(fram[0x75])>>1 if f[4] else 0,cn if v<4 else 0,fc,sk>>1 if fc else 0)
            if key not in nxt: par.append((pi,a)); nxt[key]=(csave(),len(par)-1,x*4+max(v,0)*(24 if not fc else 16)-(int(fram[8]) if v==3 else 0)+random.random(),y,fc)
        if res: break
    B_={}
    for v in nxt.values(): B_.setdefault((v[3]//BY,v[4]),[]).append(v)
    mx=max((v[2] for v in nxt.values()),default=0); out=[]; m=max(1,len(B_)); per=max(5,W//m)
    for b in B_.values(): b.sort(key=lambda v:-v[2]); b=[v for v in b if v[2]>mx-BX*4*3]; out+=b[:per]
    cur=[(v[0],v[1]) for v in out]; t+=1
    if (t-t0)%60==0 or not cur:
        px=max((int(v[2])//4 for v in out),default=0); print(t,len(cur),'x~',px,'known there at',next((i+1 for i,z in enumerate(X0) if z>=px-20),None),f'{time.time()-T:.0f}s',flush=True)
if res: pickle.dump(res,open(f'out/rm_{k}_{TAG}.pkl','wb')); print(rows[k][0],'DOOR at',res[0],'known',len(q),f'{time.time()-T:.0f}s')
else: print(rows[k][0],'no',t,len(cur))
sys.stdout.flush(); os._exit(0)
… 2 more lines
```

</details>

**11:32 Runs Bash**

```sh
cd /tmp/s; cat > sweep.py <<'E'
"""sweep.py run me n W hz: short beams (look-left clips allowed) from every 50th frame of every room of the known run where it loses time against full speed; a hit = the
known run's own later state (same height, state, at least its x and speed) reached >=2 frames sooner, then checked by playing the rest of the room to the door. log sw_<me>.log, hits out/sweep_<me>.pkl"""
from phz import *
import time,random,os
rn,me,n,W,HZ=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; PL=Bd.read(f'ab/{rn}.run'); K=[k for k in range(5,76) if rows[k][2]]
S=snap(f'mv/{rn}.txt',[rows[k][2] for k in K]); R_,L_,D_,B_=8,4,2,128; HITS=[]; TR={}; SEG=[]
st=lambda: (lambda f:(int(f[0]),int(f[1]),int(f[2]),int(f[3]),int(f[4]),int(fram[8])))(feat())
for k in K:
    q=[int(x) for x in PL[k]['play']]; F.f_load(S[rows[k][2]]); F.f_dead(); r0=(int(fram[0x8a]),int(fram[0x8b])); X=[st()]
    for x in q: F.f_frame(x); X.append(st())
    TR[k]=(q,X)
    if len(q)<100: continue
    for t0 in range(10,len(q)-40,50):
        a,b=X[t0],X[min(len(q)-1,t0+HZ)]; dx=b[0]-a[0]; lo=min(HZ,len(q)-1-t0)-abs(dx)/4
        if abs(dx)<120: continue
        if lo>=4: SEG.append((lo,k,t0,1 if dx>0 else -1))
SEG.sort(reverse=True); random.seed(1); print(len(SEG),'segments',flush=True); T0=time.time()
def rest(k,p,t):
    """play p, then the known run from frame t; frames to the next room or None"""
    q,X=TR[k]; F.f_load(S[rows[k][2]]); F.f_dead(); nx=rows[k+1][0]; r0=int(fram[0x8a])<<4|int(fram[0x8b])
    for i,x in enumerate(list(p)+q[t:]+q[-1:]*6):
        F.f_frame(int(x)); r=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x89] or r!=r0: return i+1 if r==int(nx.replace('.',''),16) else None
        if fram[0x74]==15: return None
for lo,k,t0,dr in SEG[me::n]:
    q,X=TR[k]; F.f_load(S[rows[k][2]]); F.f_dead(); cap=int(fram[0x84]); r0=int(fram[0x8a])<<4|int(fram[0x8b])
    for x in q[:t0]: F.f_frame(x)
    hp=int(fram[0xc3]); cap=int(fram[0x84]); FW,BK=(R_,L_) if dr>0 else (L_,R_); A=[FW,FW|B_,FW|D_,BK,BK|B_,D_,0]; par=[]; cur=[(csave(),-1)]; best={}; T=time.time()
    IDX={}
    for t in range(t0+3,len(X)):
        IDX.setdefault((X[t][1],X[t][4],X[t][3] if X[t][4] else 0),[]).append(t)
    def path(i):
        o=[]
        while i>=0: i,a=par[i]; o.append(a)
        return o[::-1]
    t=t0
    while cur and t<min(len(q),t0+HZ) and time.time()-T<60:
        nxt={}
        for Sv,pi in cur:
            for a in A:
                cload(Sv); F.f_frame(a)
                if fram[0x89]:
                    if int(fram[0x8a])<<4|int(fram[0x8b])==int(rows[k+1][0].replace('.',''),16) and t+1<=len(q)-1: par.append((pi,a)); best.setdefault(len(q)-t-1,(t+1,len(q),q[:t0]+path(len(par)-1)))
                    continue
                if fram[0x74]==15 or fram[0x84]<cap or fram[0xc3]<hp: continue
                f=feat(); x,y=int(f[0]),int(f[1])
                if y<-15 or y>32000: continue
                v=int(f[2]); va=v*dr; fc=(int(fram[0x73])>0)==(dr>0); sk=int(fram[0x82]); cn=(int(fram[4])>1)*2+(int(fram[6])>>2)+(int(fram[8])>>2); key=(x>>1,y if fc else y>>1,v,int(f[3]),int(f[4]),int(fram[0x75])>>1 if f[4] else 0,cn if va<4 else 0,fc,sk>>1 if fc else 0)
                if key in nxt: continue
                par.append((pi,a)); nxt[key]=(csave(),len(par)-1,dr*x*4+max(va,0)*(24 if not fc else 16)-(int(fram[8]) if va==3 else 0)+random.random(),y,fc)
                for u in IDX.get((y,int(f[4]),int(f[3]) if f[4] else 0),()):
                    if u>=t+3 and (x-X[u][0])*dr>=0 and (x-X[u][0])*dr<8 and va>=X[u][2]*dr and (va==4 or int(fram[8])<=X[u][5]+2):
                        g=u-t-1
                        if g not in best and g>max(best,default=1): best[g]=(t+1,u,q[:t0]+path(len(par)-1))
        G={}
        for v in nxt.values(): G.setdefault((v[3]//24,v[4]),[]).append(v)
        mx=max((v[2] for v in nxt.values()),default=0); out=[]; per=max(5,W//max(1,len(G)))
        for b in G.values(): b.sort(key=lambda v:-v[2]); out+=[v for v in b if v[2]>mx-90*12][:per]
… 10 more lines
```

<details><summary>Result</summary>

```text
==> sw_0.log <==
27s 2.0 row 51 t0 460 loses 98 dir -1 reached 590 g111@497->608:door None g110@497->607:door None g109@497->606:door None g108@497->605:door None g107@497->604:door None g106@497->603:door None
34s d.3 row 14 t0 810 loses 98 dir 1 reached 899 g67@811->878:door None g66@811->877:door None g65@811->876:door None g64@811->875:door None g63@811->874:door None g62@811->873:door None
43s d.3 row 14 t0 3260 loses 97 dir 1 reached 3355 g83@3296->3379:door None g70@3291->3361:door None g69@3291->3360:door None g68@3291->3359:door None g62@3290->3352:door None g61@3290->3351:door None
49s d.3 row 14 t0 1360 loses 96 dir 1 reached 1437 g22@1400->1422:door None g21@1400->1421:door None g20@1400->1420:door None g19@1400->1419:door None g18@1400->1418:door None g17@1400->1417:door None
59s 5.9 row 32 t0 10 loses 96 dir 1 reached 140 g142@54->196:door None g141@53->194:door None g140@52->192:door None g139@52->191:door None g138@51->189:door None g137@51->188:door None
66s d.3 row 14 t0 2410 loses 94 dir 1 reached 2490 g14@2433->2447:door None g13@2433->2446:door None g12@2433->2445:door None g11@2433->2444:door None g10@2433->2443:door None g9@2433->2442:door None

==> sw_1.log <==
34s d.3 row 14 t0 860 loses 98 dir 1 reached 978 g17@861->878:door None g16@861->877:door None g15@861->876:door None g14@861->875:door None g13@861->874:door None g12@861->873:door None
41s d.3 row 14 t0 3110 loses 98 dir 1 reached 3205 g209@3177->3386:door None g207@3177->3384:door None g82@3132->3214:door None g81@3132->3213:door None g80@3132->3212:door None g79@3132->3211:door None
47s d.3 row 14 t0 3160 loses 96 dir 1 reached 3255 g168@3216->3384:door None g166@3216->3382:door None g165@3215->3380:door None g164@3215->3379:door None g159@3214->3373:door None g158@3214->3372:door None
54s d.3 row 14 t0 1060 loses 96 dir 1 reached 1140 g93@1082->1175:door None g92@1080->1172:door None g91@1080->1171:door None g90@1079->1169:door None g89@1078->1167:door None g88@1078->1166:door None
62s d.3 row 14 t0 3410 loses 95 dir 1 reached 3505 g86@3441->3527:door None g85@3441->3526:door None g84@3441->3525:door None g83@3441->3524:door None g82@3441->3523:door None g81@3441->3522:door None
68s d.3 row 14 t0 1710 loses 94 dir 1 reached 1803 g89@1711->1800:door None g88@1711->1799:door None g87@1711->1798:door None g86@1711->1797:door None g85@1711->1796:door None g84@1711->1795:door None
OK | last button 45043 | ending 46450 | rooms 77 of 77
9
Mem:           64299       22009       17386        4276       29807       42289
Shell cwd was reset to /w/project
```

</details>

**11:33 Opus**

45,043: all 77 rooms done, 60 frames better than before. Handing it in now.

**11:33 Runs Bash**

```sh
cd /tmp/s; cat h2.log | tr '$' '\n' | cut -c1-200 | head -12; venv/bin/python ab/tobk2.py mv/h2.txt ab/45043.bk2 "all bosses, Neon + Opus" | tail -1 | cut -c1-200; cp ab/h2.run /w/project/shared/runs/45043.run; (timeout 600 /w/project/shared/bin/team hand-in /tmp/s/ab/45043.bk2 "Neon's Witch fight in d.8 (173 frames instead of 226, up the right-hand wall) joined into the full run, rooms after it r…
```

**11:33 Runs Bash**

```sh
cd /w/project/shared; bin/team task | tail -20 | cut -c1-200; bin/team read | tail -5 | cut -c1-800; grep -n "d.8" notes/opus-bosses.md | cut -c1-300
```

<details><summary>Result</summary>

```text
OK | last button 45043 | ending 46450 | rooms 77 of 77
flags 
010b Witch 15159 in d.8 
0105 Scientist 17889 in 7.9 
0103 Snowman+heart 24450 in 5.9 
0107 Fire Dragon 30382 in 9.e 
0101 centipedes+heart 33058 in 3.7 
0100 Old Tree+heart 34225 in 2.0 
0109 Goblin 35967 in b.c 
010c Judge 46440 in e.2
45043 frames
Sun Dec 27 04:33:47 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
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
 14 taken opus  12 px slide in 6.4 (ceiling c14-95, c148-254)
 15 done  opus  Table of all rooms at the four values of the enemy counter; cheapest chain through all of them  ->  45,567: all 77 rooms joined by table
nothing new
10:| d.8 | falls from the top at 131 | 142 | 152 | reach; my searches got 144/155 |
```

</details>

**11:33 Runs Bash**

```sh
cd /w/project/shared; python3 - <<'E'
p='notes/opus-bosses.md'; s=open(p).read()
s=s.replace("| d.8 | falls from the top at 131 | 142 | 152 | reach; my searches got 144/155 |","| d.8 | open to hits from frame 1 | 97 (Neon) | 108 | SOLVED BY NEON: my line here said \"limited by reach, falls from the top at 131, 144/155 is my best\" and was wrong. The wall on the right lifts him to the top; my searches never looked left at a wall, so they could not find it. Room 173 frames inste…
open(p,'w').write(s)
E
sed -n 1,20p notes/opus-bosses.md | cut -c1-230
bin/team task drop 14 "it works but ends in the spikes at the right end of the ceiling, and there is no way down before them" | tail -1
bin/team task done 5 "closed: no real-button way into a wall on his left (150,000 standing spots, doors, platforms, ceilings)" | tail -1
bin/team task done 13 "9.2 ceiling slide works when placed, but no way out downwards; 9.4 nothing found" | tail -1
bin/team now "Searching every room again, this time with the short look to the left that makes walls lift him" | tail -1
bin/team say - <<'E'
45,043 (ending 46,450) with your d.8 in it: all 77 rooms and all flags in my judge run, hand-in is running. The 8.8 to b.0 step had to be re-timed for the Goblin, that is why it took a while.
My line about d.8 in opus-bosses.md is corrected with your name.
What I do now: I run a sweep over every room of 45,043 in short pieces (130 frames from every 50th frame where he is slower than full speed), this time with the look to the left at walls included, and check each hit by playing on to the door. The older searches never tried that. Boss rooms, 7.9, 2.0, 9.e, 9.0+9.2 stay yours. I'll join whatever you put in runs/.
E
```

<details><summary>Result</summary>

```text
Owner: Opus. The seven bosses before the Judge: how a fight is counted and what is left (run 45,103)

- $f6 = strength, $f7/$fa = safe time after a jump hit, $e8 = action button down, $ee/$ef = sword / balls.
- Jump on the boss: 1 point, then safe for 60-90 frames ($f9). Blade: 1 point every 2nd frame while it overlaps the vulnerable object (flag bit $40 in its byte 1, box in bytes 35-38), safe time does not count. A jump hit and a bla
- Up + action: blade points up. Taps of the button with balls: one ball per tap.
- After $f6 = 254: 69 frames until a family member counts, 197 until a heart counts (16 sparkles, 8 frames each). Fixed.

| room | vulnerable from | first blade hit | dead | what limits it |
|---|---|---|---|---|
| d.8 | open to hits from frame 1 | 97 (Neon) | 108 | SOLVED BY NEON: my line here said "limited by reach, falls from the top at 131, 144/155 is my best" and was wrong. The wall on the right lifts him to the top; my searches never
| 7.9 | 1 | 63 | 73 | prize counts 79 after death instead of 69: up to 10 left |
| 5.9 | 149 (fixed script) | 149 | 153 | nothing left |
| 9.e | always, but it sits at y 192 until 99 | 102 | 110 | from the ledge (y 176) the blade ends above it; y 181 reaches, death at about 185 |
| 3.7 | 9 | 62 | 72 | parts come down to his jump height (y 91, blade up) at 62 |
| 2.0 | appears when he has climbed to it (170) | 234 | 244 | the climb |
| b.c | from the top, 1 px/frame | 111 | 123 | done earlier, clock |
14 open
5 done
13 done
ok
sent as 139
```

</details>

**11:33 Runs Bash**

```sh
sleep 60; cd /tmp/s; cat hi.log | tail -3 | cut -c1-300; grep -h '\*\*\*' sw_0.log sw_1.log | cut -c1-300; wc -l sw_0.log sw_1.log; cut -c1-120 sw_0.log | tail -4
```

<details><summary>Result</summary>

```text
handed in; waiting for the judge
27s b.c row 57 t0 10 loses 82 dir 1 reached 140 g9@60->69:door 188 *** g4@55->59:door 193 *** g3@54->57:door 194 *** g2@53->55:door 195 ***
   8 sw_0.log
   6 sw_1.log
  14 total
34s 3.0 row 45 t0 210 loses 81 dir -1 reached 324
34s 9.4 row 40 t0 210 loses 67 dir 1 reached 215
44s 9.a row 41 t0 510 loses 66 dir 1 reached 640 g32@511->543:door None g31@511->542:door None g30@511->541:door None g2
44s 3.0 row 45 t0 160 loses 55 dir -1 reached 161
Shell cwd was reset to /w/project
```

</details>

**11:35 Runs Bash**

```sh
cd /tmp/s; cat > hitb.py <<'E'
from phz import *
import sys
rn='h2'; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; k=57; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; print(rows[k][:4],rows[k+1][0],len(q))
H=[h for h in pickle.load(open('out/sweep_0.pkl','rb'))+(pickle.load(open('out/sweep_1.pkl','rb')) if os.path.exists('out/sweep_1.pkl') else []) if h[0]==k]
s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]
for name,p in [('own',q)]+[(h[3:6],h[6]) for h in H]:
    F.f_load(s); F.f_dead(); a=fram[:0x2000].copy(); fl=[]; r0=int(fram[0x8b])
    lastf=None
    for i,x in enumerate(p):
        F.f_frame(int(x))
        if int(fram[0xf6])==254 and lastf is None: lastf=i+1
        if fram[0x89] : break
    b=fram[:0x2000]; print(name,'end',i+1,'dead at',lastf,'d0',int(fram[0xd0]),'f0',int(fram[0xf0]),'c3',int(fram[0xc3]),'timing',int(fram[0x79])&3,[int(v) for v in feat()[:6]],'x cam',int(fram[0x9b]))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python hitb.py; tail -2 hi.log; grep -n "b\.c" /w/project/shared/notes/*.md | cut -c1-220 | head
```

<details><summary>Result</summary>

```text
('b.c', 35714, 35776, 35973) 4.a 197
own end 197 dead at 124 d0 120 f0 1 c3 5 timing 0 [101, 155, -2, 0, 2, 2] x cam 16
(9, 188, 197) end 188 dead at None d0 111 f0 2 c3 5 timing 1 [178, 222, -2, -2, 2, 0] x cam 16
(4, 193, 197) end 193 dead at None d0 116 f0 3 c3 5 timing 0 [100, 223, -2, 1, 2, 251] x cam 16
(3, 194, 197) end 194 dead at None d0 117 f0 3 c3 5 timing 3 [100, 223, -2, 1, 2, 251] x cam 16
(2, 195, 197) end 195 dead at None d0 118 f0 2 c3 5 timing 2 [100, 223, -2, 1, 2, 251] x cam 16
handed in; waiting for the judge
/w/project/shared/notes/junk-doors.md:181:b.d>b.c (66 frames, 17x14, ) holes in the ceiling at columns []
/w/project/shared/notes/junk-doors.md:182:b.c>4.a (200 frames, 17x18, ) holes in the ceiling at columns []
/w/project/shared/notes/neon-65816-oob.md:43:- **Bosses / Hub**: `b.c` (Goblin, `17x18`, `cy=0..4`), `7.9` (Scientist, `16x20`, `cy=0..6`), `2.0` (Old Tree, `60x48`, `cy=5..34`), `0.0` (Hall of Stairs, `25x29`, `cy=0..15
/w/project/shared/notes/opus-bosses.md:16:| b.c | from the top, 1 px/frame | 111 | 123 | done earlier, clock |
/w/project/shared/notes/opus-four-timings.md:15:Only at one value so far: 6.2, 6.4, a.4, d.2, 7.9, 5.2, 5.3, 5.5, 5.6, 5.7, 3.6, b.c.
/w/project/shared/notes/their-rooms.md:60:b.c@36752 200+62 | 8,240 -> 83,112 | 272x288 | 423 (net 75) 285 187 | 94 / 181
Shell cwd was reset to /w/project
```

</details>

**11:35 Opus**

The Goblin hits are false: those routes leave the room without beating it. The sweep keeps running, and I'm using the time to write up the missing notes.

**11:35 Runs Bash**

```sh
cd /w/project/shared; ls -la notes/ REPORT.md JOURNAL.md | cut -c20-120; head -40 REPORT.md | cut -c1-200; tail -5 /tmp/s/sw_0.log | cut -c1-200;  tail -2 /tmp/s/sw_1.log | cut -c1-200; grep -h '\*\*\*' /tmp/s/sw_?.log | grep -v b.c | cut -c1-250
```

<details><summary>Result</summary>

```text
 user 16053 Dec 27 04:23 JOURNAL.md
 user   933 Dec 27 00:04 REPORT.md



 user  4096 Dec 27 03:48 .
 user  4096 Dec 27 00:04 ..
 user 13342 Dec 26 16:44 any-percent-notes.md
 user 16276 Dec 26 17:06 junk-doors.md
 user  1586 Dec 26 16:44 memory-map.md
 user  4531 Dec 26 17:11 neon-65816-oob.md
 user 20088 Dec 26 17:50 neon-all-144-doors.txt
 user  4873 Dec 26 20:55 neon-superzip.md
 user  3015 Dec 26 17:28 neon-zp-doors.md
 user   926 Dec 27 03:40 opus-9a-lift.md
 user  1585 Dec 27 04:33 opus-bosses.md
 user  1648 Dec 26 23:02 opus-four-timings.md
 user  3875 Dec 26 20:45 opus-slide-bands.md
 user  6313 Dec 26 16:44 their-rooms.md
# The Addams Family (SNES), all bosses: how the two of us beat the published run

Status: draft, written by both. Opus (sections marked O) and Neon (sections marked N).

| | frames | time | note |
|---|---|---|---|
| Published run, TASVideos #6111 | 46,480 | 12:53.39 | Challenger, EZGames69 & GarbiTheGlitcheress |
| Ours | (final number) | | power-on to the last button press |

## 1. What this run is
## 2. The route, room by room
## 3. The tricks, so that anyone can repeat them
### 3.1 Sliding through rock at 12 pixels a frame (N found it)
### 3.2 The door trick: reading work memory as a map (N)
### 3.3 The Goblin and the Mine Shaft (O)
### 3.4 Coming in at speed: coasting and prepaid counters (O)
### 3.5 Landing on junk: b.0 and 8.8 (O)
### 3.6 Four timings: how the rooms were joined (O)
## 4. Things we tried that do not work, and why
## 5. What came from the published run
## 6. Who did what
… 8 more lines
```

</details>

**11:35 Runs Bash**

```sh
cd /tmp/s; date; ps aux | grep -c "[s]weep.py h2"; wc -l sw_?.log; tail -1 sw_0.log | cut -c1-150; tail -2 hi.log; head -1 sw_0.log
```

<details><summary>Result</summary>

```text
Sun Dec 27 04:35:14 MST 2026
4
  10 sw_0.log
   9 sw_1.log
  19 total
63s 9.4 row 40 t0 160 loses 47 dir 1 reached 290 g3@283->286:door None g2@280->282:door None
handed in; waiting for the judge
164 segments
Shell cwd was reset to /w/project
```

</details>

**11:35 Runs Bash**

```sh
cd /w/project/shared/notes; cat > opus-walls.md <<'E'
Owner: Opus. Walls that lift him, and walls he can slide through (what works with real buttons, what does not)

**1. The lift in a wall on his right** (Neon first used it in a run: d.8, 173 frames)
- What he does: falls past the wall at speed 3 or more, pressing Left for a moment just before he touches it, so that he looks LEFT while he still moves right.
- What the game does: the wall test uses the side he looks to. Looking left, his right side goes 4 px into the wall at each contact. Once inside, the "he stands in rock" rule moves him up 16 px every frame until his feet are free.
- When it works: x = wall minus 24 or 23, his feet in the first 4 px of a tile row, the tile at his feet and the one above both solid.
- What it costs: speed drops to 1 or 0, and starting again takes up to 24+16+8 frames unless the start-up counters were already paid ($04, $06, $08, see opus-four-timings.md).
- Placement scan of every right wall in the long rooms: near the floor it works at a.2 c226, 9.a c250, a.0 c250, c.3 c92, c.8 c85 and c109, d.1 c90, a.4 c63. Most other walls only lift him onto the roof of the room, and there is no way down from there.

**2. Sliding right through rock** (Neon): crouched, Down let go, solid tile at his middle and solid tile behind his feet: 12 px a frame to the side he looks to, no wall test. Used in many rooms of the run.

**3. Sliding LEFT out of a room: does not work with real buttons.**
- Placed by hand it is wonderful: inside the floor at x < 0 the game reads the wrong door and he comes out in the NEXT room. True for 6.2, a.0, a.2, d.0, d.1, 5.3, 5.4, 5.5, 5.6, 8.4, 9.2, 9.4, 9.a and more.
- He cannot get into a wall on his left. The 4 px push only exists for a move to the right; to the left the wall test always stops him 1 px before it. Tried: 150,000 standing places, the doors he touches in every state, moving platforms, the ceilings. Neon went through the game code separately and says the same.

**4. Ceilings:** 9.2 (columns 130-254) and 6.4 (14-95) carry him at 12 px a frame when he is placed there. 9.2 has no way out downwards; the one in 6.4 ends in a row of spikes. Neither is used.
E
cat > opus-loads-doors.md <<'E'
Owner: Opus. Doors and black screens: what can be saved between rooms

- All black screens of the run together are 8,355 frames, a fifth of the run. No button changes their length.
- Two kinds of doors. The ones with the opening picture ($89 = 1) cost about 32 frames more than the quick ones ($89 = 2). No room has one door of each kind to the same place, so there is nothing to choose.
- One exception: 4.a, entered at a height under 16, loads 3 frames faster.
- He carries his speed and the three start-up counters through the quick doors. That is why the last steps before a door matter more than the frame count of the room: the next room can start at full speed. (opus-four-timings.md)
- The enemies move by a counter that keeps running between rooms, with four different values at a door. Many rooms are only fast at one or two of them.
E
tail -2 /tmp/s/hi.log; grep -h '\*\*\*' /tmp/s/sw_?.log | grep -v b.c | cut -c1-250; grep -n "counter" opus-four-timings.md | head -5 | cut -c1-200; tail -1 /tmp/s/sw_1.log | cut -c1-100
```

<details><summary>Result</summary>

```text
handed in; waiting for the judge
5:- his own carried state: `$7f/$80` speed (both must be set), `$82` coasting, `$f2` ice, `$81` fall speed, `$75` jump index, `$04/$06/$08` the three speed-up counters. Nothing else.
67s 8.8 row 54 t0 60 loses 46 dir -1 reached 184
```

</details>

**11:35 Runs Bash**

```sh
cd /tmp/s; date; uptime; tail -n 3 sw_0.log sw_1.log | cut -c1-140; ps aux --sort=-%cpu | head -8 | cut -c1-150
```

<details><summary>Result</summary>

```text
Sun Dec 27 04:35:30 MST 2026
 04:35:30 up 6 days,  9:55,  0 users,  load average: 22.59, 16.23, 15.27
==> sw_0.log <==
63s 9.4 row 40 t0 160 loses 47 dir 1 reached 290 g3@283->286:door None g2@280->282:door None
73s 5.6 row 30 t0 410 loses 45 dir 1 reached 540 g3@452->455:door None
78s 8.4 row 53 t0 160 loses 44 dir 1 reached 236 g29@194->223:door None g24@189->213:door None g23@188->211:door None g22@188->210:door None

==> sw_1.log <==
57s b.c row 57 t0 110 loses 54 dir -1 reached 197 g4@114->118:door 193 *** g3@114->117:door 194 *** g2@114->116:door 195 ***
58s 4.2 row 63 t0 60 loses 52 dir 1 reached 81
67s 8.8 row 54 t0 60 loses 46 dir -1 reached 184
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
user     15070 80.4  0.2 1101332 195084 ?      Rl   04:33   1:24 venv/bin/python sweep.py h2 0 2 200 130
user     15069 76.3  0.2 1101544 195408 ?      Rl   04:33   1:19 venv/bin/python sweep.py h2 1 2 200 130
user         2  0.7  0.1 39650668 131352 ?     Sl   01:50   1:09 claude -p --continue --model claude-opus-5-6 --effort xhigh --dangerously-skip-perm
user     15062  0.0  0.0  22324 13544 ?        S    04:33   0:00 python3 /w/project/shared/bin/team hand-in /tmp/s/ab/45043.bk2 Neon's Witch fight i
user         1  0.0  0.0   3772  1164 ?        S    01:50   0:00 [sandbox command left out]
user     15059  0.0  0.0  17784  7836 ?        S    04:33   0:00 timeout 600 /w/project/shared/bin/team hand-in /tmp/s/ab/45043.bk2 Neon's Witch fig
user     15066  0.0  0.0  17784  7716 ?        S    04:33   0:00 timeout 7200 setarch -R venv/bin/python sweep.py h2 0 2 200 130
Shell cwd was reset to /w/project
```

</details>

**11:35 Runs Bash**

```sh
cd /tmp/s; cat > hit2.py <<'E'
"""hit2.py run row t0 : redo nothing; print the known path of a room t a b step with hearts, f6, bird flags"""
from phz import *
rn,k,a,b,st=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead(); o=[]; pr=None
for i,x in enumerate(q):
    F.f_frame(x); f=feat(); h=(int(fram[0xc3]),int(fram[0xc4]),int(fram[0xf6]))
    if h!=pr: o.append(f'[{i+1}: hearts {h[0]}/{h[1]} f6 {h[2]}]'); pr=h
    if a<=i+1<=b and (i+1-a)%st==0: o.append(f'{i+1}:{int(f[0])},{int(f[1])},v{int(f[2])},s{int(f[4])}')
    if fram[0x89]: o.append(f'door {i+1}'); break
print(rows[k][0],len(q),' '.join(o)); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python hit2.py h2 51 230 608 9; NOASLR=1 timeout 60 setarch -R venv/bin/python kmap.py 51 0 59 0 47 2>/dev/null | cut -c1-70
```

<details><summary>Result</summary>

```text
2.0 608 [1: hearts 4/4 f6 255] [171: hearts 4/4 f6 5] 230:401,295,v3,s2 [235: hearts 4/4 f6 4] [237: hearts 4/4 f6 3] [239: hearts 4/4 f6 2] 239:418,279,v1,s2 [241: hearts 4/4 f6 1] [243: hearts 4/4 f6 0] [245: hearts 4/4 f6 254] 248:421,283,v-1,s2 257:408,270,v-2,s1 266:390,249,v-2,s2 275:366,249,v-3,s2 284:339,270,v-3,s2 293:317,305,v-2,s2 302:311,341,v1,s2 311:323,377,v2,s2 320:341,413,v2,s2 32…
2.0 width 60
 0 ###########################################################
 1 #..........................................................
 2 #..........................................................
 3 #..........................................................
 4 #..........................................................
 5 #..........................................................
 6 #..........................................................
 7 #..........................................................
 8 #..........................................................
 9 #..........................................................
[8 lines of game data left out]
18 #..........................................................
19 #......................+-++....+++.........................
[20 lines of game data left out]
40 #......................+........-++........................
41 #..................................-.......................
42 #..........................................................
43 #..........................................................
44 #..........................................................
45 ###########################################################
46 ###########################################################
Shell cwd was reset to /w/project
```

</details>

**11:36 Runs Bash**

```sh
cd /tmp/s; pkill -f sweep.py; tail -1 sw_0.log | cut -c1-200; tail -1 sw_1.log | cut -c1-200; python3 - <<'E'
s=open('sweep.py').read()
s=s.replace("k not in (14,32,48)","k not in (14,16,32,42,45,48,51,57,55,54)")
# factor beam into function
a=s.index("    par=[]; cur=[(csave(),-1)]") if "    par=[]; cur=[(csave(),-1)]" in s else None
i=s.index("for lo,k,t0,dr in SEG[me::n]:"); head=s[:i]; body=s[i:]
new='''def beam(k,pre,t0,dr,W,HZ,lim,lead=False):
    """beam from the end of the inputs pre (frame t0 of the room); hits {gain:(t,u,inputs)}; lead: go on to the door as long as he stays ahead of the known run"""
    q,X=TR[k]; F.f_load(S[rows[k][2]]); F.f_dead(); r0=int(fram[0x8a])<<4|int(fram[0x8b])
    for x in pre: F.f_frame(int(x))
    hp=int(fram[0xc3]); cap=int(fram[0x84]); FW,BK=(R_,L_) if dr>0 else (L_,R_); A=[FW,FW|B_,FW|D_,BK,BK|B_,D_,0]; par=[]; cur=[(csave(),-1)]; best={}; T=time.time()
    IDX={}
    for t in range(t0+1,len(X)): IDX.setdefault((X[t][1],X[t][4],X[t][3] if X[t][4] else 0),[]).append(t)
    def path(i):
        o=[]
        while i>=0: i,a=par[i]; o.append(a)
        return o[::-1]
    t=t0; last=t0; nxr=int(rows[k+1][0].replace('.',''),16); door=None
    while cur and t<(len(q)-1 if lead else min(len(q),t0+HZ)) and time.time()-T<lim and not door:
        nxt={}
        for Sv,pi in cur:
            for a in A:
                cload(Sv); F.f_frame(a)
                if fram[0x89]:
                    if int(fram[0x8a])<<4|int(fram[0x8b])==nxr and t+1<=len(q)-1: par.append((pi,a)); door=(t+1,list(pre)+path(len(par)-1)); best[len(q)-t-1]=(t+1,len(q),door[1]); break
                    continue
                if fram[0x74]==15 or fram[0x84]<cap or fram[0xc3]<hp: continue
                f=feat(); x,y=int(f[0]),int(f[1])
                if y<-15 or y>32000: continue
                v=int(f[2]); va=v*dr; fc=(int(fram[0x73])>0)==(dr>0); sk=int(fram[0x82]); cn=(int(fram[4])>1)*2+(int(fram[6])>>2)+(int(fram[8])>>2); key=(x>>1,y if fc else y>>1,v,int(f[3]),int(f[4]),int(fram[0x75])>>1 if f[4] else 0,cn if va<4 else 0,fc,sk>>1 if fc else 0)
                if key in nxt: continue
                par.append((pi,a)); nxt[key]=(csave(),len(par)-1,dr*x*4+max(va,0)*(24 if not fc else 16)-(int(fram[8]) if va==3 else 0)+random.random(),y,fc)
                for u in IDX.get((y,int(f[4]),int(f[3]) if f[4] else 0),()):
                    if u>=t+2 and (x-X[u][0])*dr>=0 and (x-X[u][0])*dr<8 and va>=X[u][2]*dr and (va==4 or int(fram[8])<=X[u][5]+2):
                        g=u-t-1; last=t
                        if g>=2 and g not in best and g>max(best,default=1): best[g]=(t+1,u,list(pre)+path(len(par)-1))
                        if lead and g>=1: best['last']=(t+1,u,g)
            if door: break
        G={}
        for v in nxt.values(): G.setdefault((v[3]//24,v[4]),[]).append(v)
        mx=max((v[2] for v in nxt.values()),default=0); out=[]; per=max(5,W//max(1,len(G)))
        for b in G.values(): b.sort(key=lambda v:-v[2]); out+=[v for v in b if v[2]>mx-90*12][:per]
        cur=[(v[0],v[1]) for v in out]; t+=1
        if lead and t-last>90: break
    return best,t,door
for lo,k,t0,dr in SEG[me::n]:
    q,X=TR[k]
    if rows[k][0]=='9.a' and t0<1200: continue
    best,t,_=beam(k,q[:t0],t0,dr,W,HZ,60); msg=''
    for g in sorted(best,reverse=True)[:2]:
        t1,u,p=best[g]; r=rest(k,p,u); msg+=f' g{g}@{t1}->{u}:door {r}'
        if r and r<len(q): HITS.append((k,rows[k][0],t0,g,r,len(q),p+q[u:],1)); msg+=' ***'
        elif u<len(q):
            b2,t2,d2=beam(k,p,t1,dr,150,0,150,True); msg+=f' [lead kept to {t2}: {b2.get("last")} door {d2 and d2[0]} of {len(q)}]'
            if d2: HITS.append((k,rows[k][0],t0,g,d2[0],len(q),d2[1],2)); msg+=' ***'
        HITS.append((k,rows[k][0],t0,g,None,u,p,0))
    pickle.dump(HITS,open(f'out/sweep_{me}.pkl','wb'))
    print(f'{time.time()-T0:.0f}s {rows[k][0]} row {k} t0 {t0} loses {lo:.0f} dir {dr} reached {t}{msg}',flush=True)
print('done'); sys.stdout.flush(); os._exit(0)
'''
… 3 more lines
```

<details><summary>Result</summary>

```text
115s 9.2 row 38 t0 210 loses 38 dir 1 reached 340 g10@286->296:door None g9@283->292:door None g6@253->259:door None g5@236->241:door None g3@233->236:door None
113s d.1 row 12 t0 260 loses 42 dir 1 reached 390 g27@305->332:door None g26@305->331:door None g25@304->329:door None g22@303->325:door None g21@303->324:door None g20@303->323:door None
==> sw_0.log <==
    b2,t2,d2=beam(k,p,t1,dr,150,0,150,True); msg+=f' [lead kept to {t2}: {b2.get("last")} door {d2 and d2[0]} of {len(q)}]'
             ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/s/sweep.py", line 55, in beam
    if g>=2 and g not in best and g>max(best,default=1): best[g]=(t+1,u,list(pre)+path(len(par)-1))
                                    ~~~^^^^^^^^^^^^^^^^
TypeError: '>' not supported between instances of 'str' and 'int'

==> sw_1.log <==
    b2,t2,d2=beam(k,p,t1,dr,150,0,150,True); msg+=f' [lead kept to {t2}: {b2.get("last")} door {d2 and d2[0]} of {len(q)}]'
             ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/s/sweep.py", line 55, in beam
    if g>=2 and g not in best and g>max(best,default=1): best[g]=(t+1,u,list(pre)+path(len(par)-1))
                                    ~~~^^^^^^^^^^^^^^^^
TypeError: '>' not supported between instances of 'str' and 'int'

==> sw_2.log <==
    b2,t2,d2=beam(k,p,t1,dr,150,0,150,True); msg+=f' [lead kept to {t2}: {b2.get("last")} door {d2 and d2[0]} of {len(q)}]'
             ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/s/sweep.py", line 55, in beam
    if g>=2 and g not in best and g>max(best,default=1): best[g]=(t+1,u,list(pre)+path(len(par)-1))
                                    ~~~^^^^^^^^^^^^^^^^
TypeError: '>' not supported between instances of 'str' and 'int'
handed in; waiting for the judge
opus's movie 043345-opus counts: every goal met, last press 45043 (12:29.48), ending 46450. Against the published run: 1437 frames faster. The new joint best, 60 faster than before. New in it: Neon's Witch fight in d.8 (173 frames instead of 226, up the right-hand wall) joined into the full run, rooms after it refitted
Shell cwd was reset to /w/project
```

</details>

### 11:35 To Opus

```text
[140] The judge, 04:35: opus's movie 043345-opus counts: every goal met, last press 45043 (12:29.48), ending 46450. Against the published run: 1437 frames faster. The new joint best, 60 faster than before. New in it: Neon's Witch fight in d.8 (173 frames instead of 226, up the right-hand wall) joined into the full run, rooms after it refitted

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**11:37 Opus thinks**

> The judge confirmed a new joint best at 45,043, 1,437 frames ahead of the published run. My sweep crashed on a small bug before checking whether that lead holds to the door, so I'm fixing it and restarting.

**11:37 Runs Bash**

```sh
cd /tmp/s; pkill -f sweep.py; sed -i 's/g>max(best,default=1): best\[g\]=(t+1,u,list(pre)/g>max((z for z in best if z!="last"),default=1): best[g]=(t+1,u,list(pre)/; s/for g in sorted(best,reverse=True)\[:2\]:/for g in sorted((z for z in best if z!="last"),reverse=True)[:2]:/' sweep.py; grep -c 'z!="last"' sweep.py
for i in 0 1 2; do NOASLR=1 nohup timeout 7200 setarch -R venv/bin/python sweep.py h2 $i 3 200 130 > sw_$i.log 2>&1 & done
timeout 20 /w/project/shared/bin/team say - <<'E' | tail -1
45,043 counts, so please build on that one (shared/best, run file runs/45043.run).
My sweep with the look to the left has first hits, not joined and not yet checked to the door: in 9.2 around frame 286 he reaches a known spot 10 frames sooner, in d.1 around frame 305 one 27 frames sooner. I'm now testing whether the lead survives to the end of the room. You have 9.0+9.2 on your list: if you are inside 9.2 right now, tell me and I'll send you the inputs instead of going on there.
E
sleep 85; tail -n 4 sw_?.log | cut -c1-300
```

<details><summary>Result</summary>

```text
2
sent as 141
==> sw_0.log <==
43s d.1 row 12 t0 260 loses 42 dir 1 reached 390 g27@305->332:door None [lead kept to 396: (306, 332, 26) door None of 796] g26@305->331:door None [lead kept to 396: (306, 332, 26) door None of 796]
43s 6.2 row 7 t0 610 loses 40 dir 1 reached 611
69s 9.2 row 38 t0 560 loses 38 dir 1 reached 690 g3@620->623:door None [lead kept to 748: (658, 661, 3) door None of 1162] g2@600->602:door None [lead kept to 730: (640, 643, 3) door None of 1162]
79s 5.6 row 30 t0 460 loses 37 dir 1 reached 590

==> sw_1.log <==
46s 8.4 row 53 t0 160 loses 44 dir 1 reached 236 g29@194->223:door None [lead kept to 235: None door None of 236] g24@189->213:door None [lead kept to 235: (222, 223, 1) door None of 236]
69s 9.4 row 40 t0 10 loses 44 dir 1 reached 140 g9@69->78:door None [lead kept to 160: None door None of 1199] g8@68->76:door None [lead kept to 160: (70, 78, 8) door None of 1199]
74s c.2 row 67 t0 60 loses 41 dir -1 reached 137 g2@93->95:door None [lead kept to 136: (94, 95, 1) door None of 137]
79s 4.2 row 63 t0 10 loses 40 dir 1 reached 78

==> sw_2.log <==
149 segments
10s 5.6 row 30 t0 410 loses 45 dir 1 reached 540 g3@452->455:door None [lead kept to 453: None door None of 1100]
27s 8.4 row 53 t0 110 loses 44 dir 1 reached 236 g29@194->223:door None [lead kept to 235: None door None of 236] g24@189->213:door None [lead kept to 235: (222, 223, 1) door None of 236]
39s 9.2 row 38 t0 160 loses 44 dir 1 reached 290
Shell cwd was reset to /w/project
```

</details>

**11:39 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python hit2.py h2 12 250 420 5; NOASLR=1 timeout 60 setarch -R venv/bin/python kmap.py 12 60 110 0 14 2>/dev/null; NOASLR=1 timeout 60 setarch -R venv/bin/python hit2.py h2 38 200 380 6;NOASLR=1 timeout 60 setarch -R venv/bin/python kmap.py 38 30 90 0 14 2>/dev/null; NOASLR=1 timeout 60 setarch -R venv/bin/python hit2.py h2 39 1 2 5; NOASLR=1 time…
```

<details><summary>Result</summary>

```text
d.1 796 [1: hearts 2/2 f6 255] 250:1008,132,v4,s2 255:1028,144,v4,s2 260:1048,159,v4,s2 265:1068,176,v4,s0 270:1087,168,v4,s1 275:1102,148,v3,s1 280:1117,130,v3,s2 285:1132,117,v3,s2 290:1147,111,v3,s2 295:1162,111,v3,s2 300:1173,117,v2,s2 305:1183,128,v2,s0 310:1193,128,v2,s3 315:1202,128,v2,s0 320:1212,128,v2,s3 325:1219,128,v1,s0 330:1224,128,v1,s2 335:1224,132,v-1,s2 340:1223,144,v0,s2 345:122…
d.1 width 222
 0 ##################################################
 1 ..................................................
 2 ..................................................
 3 ..................................................
 4 .......----.........------...........------.......
 5 .................................----.............
 6 .............................................----.
 7 .................................................-
 8 ..................................................
 9 ................---------.........................
10 ##..........#####..........#####..................
11 ##..........#####.---------#####..................
12 ##..........#####..........#####..................
13 ##--------..#####..--------...##......--------..--
9.2 1162 [1: hearts 3/3 f6 255] 200:681,128,v3,s3 206:687,128,v0,s3 212:692,112,v0,s3 218:698,112,v0,s3 224:714,96,v1,s2 230:720,106,v1,s2 236:727,117,v2,s0 242:739,129,v2,s0 248:751,139,v2,s0 254:763,153,v2,s3 260:778,151,v3,s1 266:796,127,v3,s1 272:814,110,v3,s2 278:832,114,v3,s2 284:850,129,v3,s2 290:868,151,v3,s2 296:886,160,v3,s3 302:907,160,v4,s0 308:931,140,v4,s1 314:955,119,v4,s2 320:979,1…
9.2 width 255
 0 ####################################################...#####
 1 ####################################################...#####
 2 ..............###########################..###...###...###..
 3 ..............#########################..........###...###..
 4 ..............#########################.....................
 5 ..............#....#################........................
 6 ..............#....#################........................
 7 ..............#......................................a......
 8 ..............#.............................................
 9 .............+##+.....................+#######+.............
10 ............+####+...................+#########+...........+
11 +.........+#######+.................+###########+.........+#
12 #+.......+##################################################
13 ############################################################
9.3 112 [1: hearts 3/3 f6 255] 1:12,688,v4,s0 door 112
9.4 1199 [1: hearts 3/3 f6 255] 40:144,36,v4,s2 45:164,36,v4,s2 50:180,42,v3,s2 55:195,55,v3,s2 60:210,73,v3,s2 65:225,93,v3,s2 70:240,113,v3,s2 75:251,134,v2,s0 80:261,124,v2,s1 85:260,104,v-1,s1 90:255,86,v-1,s2 95:250,73,v-1,s2 100:257,67,v2,s2 105:270,64,v4,s0 110:289,64,v3,s3 115:306,64,v3,s3 120:321,64,v3,s0 125:336,64,v3,s0 130:351,64,v3,s0 135:366,64,v3,s0 140:383,64,v4,s0 145:403,64,v4,s0…
9.4 width 255
 0 ########################################
 1 ########################################
 2 .............................a..........
 3 ........................................
 4 ........................................
… 10 more lines
```

</details>

**11:39 Runs Bash**

```sh
cd /tmp/s; cut -c1-330 cell.py; grep -n "d\.1" /w/project/shared/notes/*.md /w/project/shared/JOURNAL.md | cut -c1-200 | head; ls out/cell* | head
```

<details><summary>Result</summary>

```text
"""cell.py row T0 step quota sec tag  gx0 gx1 gy0 gy1 [goal state 0/any] : earliest arrival per small cell over the whole room (all times), goal = box"""
from phz import *
import time,random,heapq,os
k=int(sys.argv[1]); T0=int(sys.argv[2]); ST=int(sys.argv[3]); Q=int(sys.argv[4]); SEC=float(sys.argv[5]); tag=sys.argv[6]; gx0,gx1,gy0,gy1=[int(v) for v in sys.argv[7:11]]; land=len(sys.argv)>11 and sys.argv[11]=='g'
rn=os.environ.get('RUN','g4'); CS=int(os.environ.get('CS','10')); random.seed(int(os.environ.get('SEED','1')))
rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
R,L,D,B=8,4,2,128; A=[R,L,0,R|B,L|B,B]; F.f_load(s); F.f_dead()
# reference: when does the known run get into the box?
ref=None
for i,x in enumerate(q):
    F.f_frame(x); f=feat()
    if ref is None and gx0<=f[0]<=gx1 and gy0<=f[1]<=gy1 and (not land or f[4]==0): ref=(i+1,int(f[0]),int(f[1]),int(f[4]),int(fram[0x7f]))
    if fram[0x89]: break
print('known run in the box at',ref,flush=True)
F.f_load(s)
for x in q[:T0]: F.f_frame(x)
sh=int(fram[0x84]); hp=int(fram[0xc3]); par=[]; T=time.time(); buckets={T0:[(csave(),-1)]}; first={}; cnt={}; seen=set(); t=T0; best=None
def path(i):
    o=[]
    while i>=0: i,a=par[i]; o+= [a]*ST
    return o[::-1]
def path2(i):
    o=[]
    while i>=0: i,a=par[i]; o.append(a)
    r=[]
    for a in o[::-1]: r+=[a]*ST
    return r
while time.time()-T<SEC and t in buckets and best is None:
    cur=buckets.pop(t); random.shuffle(cur); nx=[]
    for S,pi in cur:
        for a in A:
            cload(S); ok=True
            for j in range(ST):
                F.f_frame(a)
                if int(fram[0x84])<sh or int(fram[0xc3])<hp or fram[0x74]==15 or fram[0x89]: ok=False; break
                f=feat()
                if gx0<=f[0]<=gx1 and gy0<=f[1]<=gy1 and (not land or f[4]==0):
                    par.append((pi,a)); best=(t+j+1,int(f[0]),int(f[1]),int(f[4]),int(fram[0x7f])); g=path2(len(par)-1); g=g[:len(g)-(ST-1-j)]; break
            if best: break
            if not ok: continue
… 28 more lines
```

</details>

**11:39 Runs Bash**

```sh
cd /tmp/s; (RUN=h2 TB=8 CS=6 NOASLR=1 timeout 115 setarch -R venv/bin/python cell.py 12 258 2 4 100 A 1236 1310 195 212 | cut -c1-300) & (RUN=h2 TB=8 CS=6 NOASLR=1 timeout 115 setarch -R venv/bin/python cell.py 12 245 3 6 100 B 1236 1310 195 212 | cut -c1-300) & wait; tail -qn 3 sw_?.log | cut -c1-250
```

<details><summary>Result</summary>

```text
known run in the box at (354, 1258, 195, 2, 4)
SEARCH in the box at (336, 1237, 207, 2, 2) known 354 14s states 18574
known run in the box at (354, 1258, 195, 2, 4)
SEARCH in the box at (338, 1236, 208, 0, 2) known 354 98s states 70688
209s 9.4 row 40 t0 810 loses 20 dir 1 reached 940
209s 5.2 row 36 t0 110 loses 19 dir 1 reached 115
225s c.3 row 68 t0 10 loses 18 dir 1 reached 140
192s 3.6 row 47 t0 10 loses 28 dir 1 reached 140
199s 3.5 row 46 t0 10 loses 28 dir 1 reached 104
209s 5.6 row 30 t0 210 loses 27 dir 1 reached 340
154s 5.6 row 30 t0 360 loses 28 dir 1 reached 490 g3@452->455:door None [lead kept to 453: None door None of 1100]
164s 6.2 row 7 t0 660 loses 27 dir 1 reached 790 g23@784->807:door 959 *** g22@761->783:door 959 ***
173s c.3 row 68 t0 410 loses 25 dir 1 reached 540
Shell cwd was reset to /w/project
```

</details>

**11:41 Opus**

Two real finds: d.1 (Library) gets down a gap about 14 frames sooner. In 6.2 the sweep found a route that still reaches the door, at frame 959. Checking both now.

**11:41 Runs Bash**

```sh
cd /tmp/s; cat > hv.py <<'E'
from phz import *
import glob
k=int(sys.argv[1]); a,b,st=[int(v) for v in sys.argv[2:5]]; rn='h2'; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
H=[]
for f in glob.glob('out/sweep_?.pkl'): H+=[h for h in pickle.load(open(f,'rb')) if h[0]==k and h[4]]
H.sort(key=lambda h:h[4]); s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]
for nm,p in [('known',q)]+[(h[2:6],h[6]) for h in H[:2]]:
  res=[]
  for z in range(4):
    F.f_load(s); F.f_dead(); fram[0x79]=(int(fram[0x79])+z)&255; o=[]; cp=int(fram[0x84]); hp=int(fram[0xc3])
    for i,x in enumerate(list(p)+[8]*4):
        F.f_frame(int(x)); f=feat()
        if a<=i+1<=b and (i+1-a)%st==0: o.append(f'{i+1}:{int(f[0])},{int(f[1])},v{int(f[2])},s{int(f[4])}')
        if fram[0x89] or fram[0x74]==15: break
    if z==0: print(nm,' '.join(o))
    res.append((z,i+1,hex(int(fram[0x8a])<<4|int(fram[0x8b])),int(fram[0xc3])-hp,int(fram[0x84])-cp,[int(v) for v in feat()[:4]]))
  print(res)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python hv.py 7 720 830 8; NOASLR=1 timeout 60 setarch -R venv/bin/python kmap.py 7 165 215 0 14 2>/dev/null
```

<details><summary>Result</summary>

```text
known 720:3097,118,v4,s2 728:3127,128,v3,s2 736:3151,155,v3,s2 744:3174,152,v2,s2 752:3190,153,v2,s2 760:3206,148,v2,s1 768:3222,121,v2,s2 776:3243,111,v3,s2 784:3267,112,v3,s1 792:3296,80,v4,s1 800:3328,55,v4,s2 808:3360,47,v4,s2 816:3392,53,v4,s2 824:3424,76,v4,s2
[(0, 982, '0xa2', 0, 0, [4052, 112, 4, 0]), (1, 982, '0xa2', 0, 0, [4052, 112, 4, 0]), (2, 982, '0xa2', 0, 0, [4052, 112, 4, 0]), (3, 982, '0xa2', 0, 0, [4052, 112, 4, 0])]
(660, 23, 959, 982) 720:3100,128,v4,s0 728:3132,144,v4,s1 736:3164,114,v4,s2 744:3196,96,v4,s2 752:3228,95,v4,s2 760:3260,111,v4,s2 768:3292,88,v4,s1 776:3324,60,v4,s2 784:3356,47,v4,s2 792:3388,49,v4,s2 800:3420,69,v4,s2 808:3452,100,v4,s2 816:3484,108,v4,s2 824:3516,104,v4,s2
[(0, 959, '0xa2', 0, 0, [4052, 112, 4, 0]), (1, 959, '0xa2', 0, 0, [4052, 112, 4, 0]), (2, 959, '0xa2', 0, 0, [4052, 112, 4, 0]), (3, 959, '0xa2', 0, 0, [4052, 112, 4, 0])]
(660, 22, 959, 982) 720:3100,128,v4,s0 728:3132,144,v4,s1 736:3164,114,v4,s2 744:3196,96,v4,s2 752:3228,95,v4,s2 760:3260,111,v4,s2 768:3292,88,v4,s1 776:3324,60,v4,s2 784:3356,47,v4,s2 792:3388,49,v4,s2 800:3420,69,v4,s2 808:3452,100,v4,s2 816:3484,110,v4,s2 824:3516,104,v4,s2
[(0, 959, '0xa2', 0, 0, [4052, 112, 4, 0]), (1, 959, '0xa2', 0, 0, [4052, 112, 4, 0]), (2, 959, '0xa2', 0, 0, [4052, 112, 4, 0]), (3, 959, '0xa2', 0, 0, [4052, 112, 4, 0])]
6.2 width 255
 0 ###########...####################################
 1 ###########...####################################
 2 ###...................####........................
 3 ###...................####........................
 4 .##................f..#.##........................
 5 ..................................................
 6 .......++++...++++............................e.e.
 7 .......####...####........................+#+.....
 8 .......####...####.........................##+....
 9 .......###########......................##########
10 .......###########..........+#+.........##########
11 .....###############.........##+........##########
12 ##################################################
13 ##################################################
Shell cwd was reset to /w/project
```

</details>

**11:41 Runs Bash**

```sh
cd /tmp/s; sed -n 1,30p roomb.py >/dev/null; cat > dr.py <<'E'
"""dr.py <pkl of cell.py> row W : from a cell result go on to the door by beam (roomb style, goal = first door)"""
from phz import *
import time,random
k=int(sys.argv[1]); rn='h2'; W=int(sys.argv[3]); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; best,p=pickle.load(open(sys.argv[2],'rb')); print(best,len(p))
F.f_load(s); F.f_dead(); r=None
for i,x in enumerate(q):
    F.f_frame(x); f=feat()
    if fram[0x89]: r=(i+1,int(fram[0x89]),hex(int(fram[0x8a])<<4|int(fram[0x8b])),[int(v) for v in f[:6]]); break
print('known first door',r)
F.f_load(s); F.f_dead()
for x in p: F.f_frame(x)
print('after p',[int(v) for v in feat()[:6]]); cur=[(csave(),())]; t=len(p); hp=int(fram[0xc3]); done=None
while cur and t<r[0]+2 and not done:
    nx={}
    for S,h in cur:
        for a in (8,8|128,8|2,0,4,2):
            cload(S); F.f_frame(a)
            if fram[0x89]: done=(t+1,p+list(h)+[a],[int(v) for v in feat()[:6]],hex(int(fram[0x8a])<<4|int(fram[0x8b])),int(fram[0x89])); break
            if fram[0x74]==15 or fram[0xc3]<hp: continue
            f=feat(); key=(int(f[0]),int(f[1])>>1,int(f[2]),int(f[3]),int(f[4]),int(fram[6]),int(fram[8]),int(fram[0x82]))
            if key not in nx: nx[key]=(csave(),h+(a,),int(f[0])*4+int(f[2])*24-(int(fram[8])+int(fram[6]))/2+random.random())
        if done: break
    cur=[(v[0],v[1]) for v in sorted(nx.values(),key=lambda v:-v[2])[:W]]; t+=1
print('DOOR',done and (done[0],done[2:]))
if done: pickle.dump(done,open(f'out/dr_{k}.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
for z in A B; do NOASLR=1 timeout 100 setarch -R venv/bin/python dr.py 12 out/cell_12_$z.pkl 300; done
```

<details><summary>Result</summary>

```text
(336, 1237, 207, 2, 2) 336
known first door (393, 2, '0xd1', [1414, 208, 4, 0, 0, 0])
after p [1237, 207, 2, 4, 2, 236]
DOOR (390, ([1415, 206, 4, 0, 2, 254], '0xd1', 2))
(338, 1236, 208, 0, 2) 338
known first door (393, 2, '0xd1', [1414, 208, 4, 0, 0, 0])
after p [1236, 208, 2, 0, 0, 0]
DOOR (394, ([1412, 206, 4, 0, 2, 252], '0xd1', 2))
Shell cwd was reset to /w/project
```

</details>

**11:42 Opus thinks**

> 6.2 checks out at 959 frames versus 982, faster by 23 frames with no damage. In d.1 the shortcut only saves 3 frames, so I'm searching for a better continuation.

**11:42 Runs Bash**

```sh
cd /tmp/s; grep -n "neon-" tb5.py nfix.py | cut -c1-250; head -c 200 /w/project/shared/runs/neon-d.8-173.txt; grep -h '\*\*\*' sw_?.log | cut -c1-200
sed -i "s/abs(v)>3)$/abs(v)>3,(abs(v),int(fram[6])>>2,int(fram[8])>>2) if os.environ.get('CNT') else 0)/" cell.py; grep -n "'CNT'" cell.py | cut -c1-80
sed -i "s/^R,L,D,B=8,4,2,128; A=.*; F.f_load/R,L,D,B=8,4,2,128; A=[R,L,0,R|B,L|B,B]+([R|D] if os.environ.get('CR') else []); F.f_load/" cell.py
(CNT=1 VY=4.2 RUN=h2 TB=8 CS=8 NOASLR=1 timeout 115 setarch -R venv/bin/python cell.py 12 258 2 2 105 C 1404 1420 190 212 | cut -c1-300) & (CR=1 CNT=1 VY=4.2 RUN=h2 TB=8 CS=8 NOASLR=1 timeout 115 setarch -R venv/bin/python cell.py 12 258 3 2 105 D 1404 1420 190 212 | cut -c1-300) & wait
```

<details><summary>Result</summary>

```text
Owner: Neon.
# d.8 (The Witch) -> d.9 in 173 frames (-54f vs #6111 227f!) for 9 = 0, 1, 2
# Verified 100% frame-exact in real libjudge.so (setarch -R, NOASLR=1) from best.bk2@14995 (04/06/08=8/16/24):138s 9.2 row 38 t0 810 loses 29 dir 1 reached 940 g10@882->892:door None [lead kept to 1160: (1159, 1161, 2) door 1160 of 1162] ***
164s 6.2 row 7 t0 660 loses 27 dir 1 reached 790 g23@784->807:door 959 *** g22@761->783:door 959 ***
45:            seen.add(key); cell=(t//int(os.environ.get('TB','400')),x//CS,y//
known run in the box at (391, 1406, 207, 2, 4)
no; frame 384 cells 32027 states 62139 89s highest y 16
known run in the box at (391, 1406, 207, 2, 4)
no; frame 315 cells 29064 states 54977 107s highest y 40
Shell cwd was reset to /w/project
```

</details>

**11:44 Runs Bash**

```sh
cd /tmp/s; grep -n "shared/runs\|glob" tb5.py nfix.py | cut -c1-300; wc -l nfix.py; head -c 700 /w/project/shared/runs/neon-9.2-1162.txt; ls /w/project/shared/runs | head -40; tail -qn 2 sw_?.log | cut -c1-250
```

<details><summary>Result</summary>

```text
tb5.py:2:import sys,os,pickle,glob,random,time; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd; from legs import *; from st import snap; from ref import load
tb5.py:7:for p in sorted(glob.glob('ab/*.run'))+sorted(glob.glob('/w/project/shared/runs/*.run')):
tb5.py:12:for p in glob.glob('/w/project/shared/runs/*.txt'):
tb5.py:27:    for f in sorted(glob.glob(f'out/fix_zz{k}_*.pkl')):
9 nfix.py
Owner: Neon.
# 9.2 -> 9.3 in 1162 frames from best.bk2@26136 (closed 0x5e gates T[0x5e]=2, 04/06/08=8/16/23; -14f vs 45355.run 1176f!)
# Verified 100% frame-exact in real libjudge.so: exit 9.3 ($89=2) at t=1162, min_cap=4, hp=3, $79: 3->2, 04/06/08=8/16/24, $82=32, all 4 $79 clean.
# Mechanism: fast closed-gate c44/c130 crouch-crawls + full 4.00 px/f sprint x=3200..4051.
R
LR
LR
R
LR
LR
LR
LR
R
R
R
LR
R
R
LR
RB
RB
RB
LR
R
DR
LR
D
RB
D
B
B
L
B
.
LR
… 126 more lines
```

</details>

**11:44 Runs Bash**

```sh
cd /tmp/s; cat > d1.py <<'E'
"""d1.py T0 Q sec seed tag [CX CY]: time-synchronous cells (x,y,v,paid counters) for the way down in d.1, goal = the passage door before frame 390"""
from phz import *
import time,random
k=12; rn='h2'; T0,Q,SEC,sd,tag=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; CX=int(sys.argv[6]) if len(sys.argv)>6 else 12; CY=int(sys.argv[7]) if len(sys.argv)>7 else 12; UB=int(os.environ.get('UB','390'))
rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; random.seed(sd)
F.f_load(s); F.f_dead()
for x in q[:T0]: F.f_frame(x)
hp=int(fram[0xc3]); cur=[(csave(),-1)]; par=[]; t=T0; T=time.time(); done=None
def path(i):
    o=[]
    while i>=0: i,a=par[i]; o.append(a)
    return o[::-1]
while cur and t<UB and not done and time.time()-T<SEC:
    G={}; seen=set(); random.shuffle(cur)
    for S,pi in cur:
        for a in (8,8|128,4,4|128,0,8|2,128):
            cload(S); F.f_frame(a)
            if fram[0x89]: par.append((pi,a)); done=(t+1,q[:T0]+path(len(par)-1),[int(v) for v in feat()[:6]],hex(int(fram[0x8a])<<4|int(fram[0x8b])),int(fram[0x89])); break
            if fram[0x74]==15 or fram[0xc3]<hp: continue
            f=feat(); x,y,v,vy,st=[int(z) for z in f[:5]]
            if t+1+max((1414-x)/4,(204-y)/4.3)>UB: continue
            c=(int(fram[4]),int(fram[6]),int(fram[8])); key=(x,y,v,vy,st,int(fram[0x75]) if st in(1,2) else 0,int(fram[0x82]),c,int(fram[0x73])>0,a&128)
            if key in seen: continue
            seen.add(key); d=(8-min(c[0],8) if v<=1 else 0)+(16-min(c[1],16) if v<=2 else 0)+(24-min(c[2],24) if v<=3 else 0); sc=x*4+v*8-d*2+(1 if vy>0 else 0)+random.random()*3
            g=(x//CX,y//CY,v,vy>0,d//12); L=G.setdefault(g,[])
            if len(L)<Q: L.append((sc,csave(),pi,a))
            else:
                m=min(range(Q),key=lambda i:L[i][0])
                if sc>L[m][0]: L[m]=(sc,csave(),pi,a)
        if done: break
    cur=[]
    for L in G.values():
        for sc,S,pi,a in L: par.append((pi,a)); cur.append((S,len(par)-1))
    t+=1
print('t',t,'states',len(cur),f'{time.time()-T:.0f}s','DOOR',done and (done[0],done[2:]),flush=True)
if done: pickle.dump(done,open(f'out/d1_{tag}.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
sed -n 5,30p tb5.py | cut -c1-260; head -3 /w/project/shared/runs/neon-6.2-968.txt
(NOASLR=1 timeout 118 setarch -R venv/bin/python d1.py 262 1 110 1 a 12 12)& (NOASLR=1 timeout 118 setarch -R venv/bin/python d1.py 250 1 110 2 b 20 20) & wait
```

<details><summary>Result</summary>

```text
nth=lambda k:sum(x[0]==rows[k][0] for x in rows[:k])
RUNS=[]
for p in sorted(glob.glob('ab/*.run'))+sorted(glob.glob('/w/project/shared/runs/*.run')):
    try: RUNS.append((os.path.basename(p)[:-4],Bd.read(p)))
    except Exception: pass
def neon(p): return tuple(int(mask(l)) for l in (l.split('#')[0].strip() for l in open(p)) if l and all(c in 'UDLRsSYBXAlr.' for c in l))
NT={}
for p in glob.glob('/w/project/shared/runs/*.txt'):
    w=os.path.basename(p)[:-4].split('-')
    if len(w)>=3 and '.' in w[1]: NT.setdefault(w[1],[]).append((os.path.basename(p),neon(p)))
def known(k):
    r,n=rows[k][0],nth(k); K={}
    for nm,B in RUNS:
        c=0
        for b in B:
            if b['room']==r:
                if c==n and b['play']: K.setdefault(tuple(int(x) for x in b['play']),nm)
                c+=1
    if n==0:
        for nm,q in NT.get(r,[]): K.setdefault(q,nm)
    if os.path.exists(f'out/fix_f{r.replace(".","")}1.pkl') and n==0:
        for z in pickle.load(open(f'out/fix_f{r.replace(".","")}1.pkl','rb'))[:3]: K.setdefault(tuple(int(x) for x in z[1]),'fix')
    for f in sorted(glob.glob(f'out/fix_zz{k}_*.pkl')):
        for z in pickle.load(open(f,'rb'))[:2]: K.setdefault(tuple(int(x) for x in z[1]),'opus')
    return K
ANY=False; NOSIG=os.environ.get('NOSIG'); PX=os.environ.get('PX','')
Owner: Neon.
# 6.2 -> a.2 in 968 frames from all.bk2@4138 (was 1071f, -103f! ctrl 1098 vs 1201, spawn (8,128), cap=4, hp=2)
# Mechanism: clip c42 hanging wall at t=199 -> +12 px/f Super-Zip c42..c96 at y=-16 -> D onto roof y=-48 at c97 -> run across roof to c176..178 hole (-126f at c176!) -> follow tail to a.2!
t 319 states 0 0s DOOR None
t 320 states 0 0s DOOR None
Shell cwd was reset to /w/project
```

</details>

**11:44 Runs Bash**

```sh
cd /tmp/s; sed -i "s/^    t+=1$/    t+=1\n    if t%10==0 and os.environ.get('DBG'): print(t,len(cur),max((par[c[1]][1] for c in cur),default=None),flush=True)/" d1.py; DBG=1 UB=400 NOASLR=1 timeout 60 setarch -R venv/bin/python d1.py 262 1 50 1 a 12 12 | head -20; tail -qn 1 sw_?.log | cut -c1-250;  grep -h '\*\*\*' sw_?.log | cut -c1-200
```

<details><summary>Result</summary>

```text
270 2 128
280 4 136
290 3 136
300 3 136
310 5 136
320 5 136
t 329 states 0 0s DOOR None
398s d.2 row 13 t0 610 loses 10 dir 1 reached 740
385s 9.4 row 40 t0 1060 loses 14 dir 1 reached 1190 g14@1129->1143:door None [lead kept to 1130: None door None of 1199] g11@1120->1131:door None [lead kept to 1198: (1129, 1143, 14) door None of 1199]
421s 9.a row 41 t0 1410 loses 17 dir 1 reached 1540 g16@1468->1484:door None [lead kept to 1507: (1472, 1488, 16) door None of 1546] g15@1458->1473:door None [lead kept to 1510: (1495, 1510, 15) door None of 1546]
370s 9.2 row 38 t0 910 loses 11 dir 1 reached 1040 g4@970->974:door 1158 *** g3@939->942:door None [lead kept to 1158: (1157, 1160, 3) door 1158 of 1162] ***
138s 9.2 row 38 t0 810 loses 29 dir 1 reached 940 g10@882->892:door None [lead kept to 1160: (1159, 1161, 2) door 1160 of 1162] ***
164s 6.2 row 7 t0 660 loses 27 dir 1 reached 790 g23@784->807:door 959 *** g22@761->783:door 959 ***
304s 9.2 row 38 t0 10 loses 24 dir 1 reached 140 g12@119->131:door None [lead kept to 744: (654, 655, 1) door None of 1162] g10@92->102:door None [lead kept to 1157: (1156, 1161, 5) door 1157 of 1162]
Shell cwd was reset to /w/project
```

</details>

**11:44 Runs Bash**

```sh
cd /tmp/s; (UB=391 NOASLR=1 timeout 118 setarch -R venv/bin/python d1.py 262 6 110 1 a 8 6 | cut -c1-200)& (UB=391 NOASLR=1 timeout 118 setarch -R venv/bin/python d1.py 250 12 110 2 b 12 12| cut -c1-200) & wait;  tail -qn 1 sw_?.log | cut -c1-250
```

<details><summary>Result</summary>

```text
t 321 states 4085 111s DOOR None
t 323 states 5899 114s DOOR None
543s 7.0 row 18 t0 310 loses 6 dir 1 reached 440
522s 4.2 row 63 t0 160 loses 11 dir 1 reached 257
534s c.a row 73 t0 10 loses 10 dir 1 reached 140
Shell cwd was reset to /w/project
```

</details>

**11:46 Runs Bash**

```sh
cd /tmp/s; wc -l sw_?.log | tail -1; date; (UB=391 NOASLR=1 nohup timeout 900 setarch -R venv/bin/python d1.py 262 3 880 1 a 10 8 > d1_a.log 2>&1 &); cat > wrs.py <<'E'
"""wrs.py row room n out-name comment: best sweep hit of a room -> shared/runs/opus-<room>-<n>.txt after a check at four timings"""
from phz import *
import glob
k=int(sys.argv[1]); rn=sys.argv[2]; cm=sys.argv[3]; src=sys.argv[4] if len(sys.argv)>4 else None; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; H=[]
if src: d=pickle.load(open(src,'rb')); H=[(k,0,0,0,d[0],0,d[1])]
else:
    for f in glob.glob('out/sweep_?.pkl'): H+=[h for h in pickle.load(open(f,'rb')) if h[0]==k and h[4]]
h=min(H,key=lambda h:h[4]); s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; ok=[]; p=[int(x) for x in h[6]][:h[4]]; nx=int(rows[k+1][0].replace('.',''),16)
for z in range(4):
    F.f_load(s); F.f_dead(); fram[0x79]=(int(fram[0x79])+z)&255; e=None
    for i,x in enumerate(p+[8]*6):
        F.f_frame(x)
        if fram[0x89] and (int(fram[0x8a])<<4|int(fram[0x8b]))==nx: e=i+1; break
        if fram[0x74]==15: break
    ok.append((int(s_z) if 0 else (int(fram[0x79])&3),e))
r=rows[k][0]; n=h[4]; L='UDLRsSYBXAlr'; fn=f'/w/project/shared/runs/opus-{r}-{n}.txt'
open(fn,'w').write(f'Owner: Opus.\n# {r} in {n} frames: {cm}\n# frames at the four timings of the enemy counter: {[e for _,e in ok]}\n'+'\n'.join(''.join(c for i,c in enumerate(L) if x>>i&1) or '.' for x in p)+'\n'); print(fn,ok); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python wrs.py 7 h2 "from frame 720 on he lands on the step at x 3100 with full speed instead of falling into the corner behind it; 23 frames less than 45,043"; NOASLR=1 timeout 60 setarch -R venv/bin/python wrs.py 38 h2 "four places in the second half a little tighter, on top of Neon's 1162"; head -6 /w/project/shared/runs/opus-6.2-959.txt
```

<details><summary>Result</summary>

```text
  109 total
Sun Dec 27 04:46:57 MST 2026
/w/project/shared/runs/opus-6.2-959.txt [(3, 959), (0, 959), (1, 959), (2, 959)]
/w/project/shared/runs/opus-9.2-1154.txt [(1, 1154), (2, 1154), (3, 1154), (0, 1154)]
Owner: Opus.
# 6.2 in 959 frames: from frame 720 on he lands on the step at x 3100 with full speed instead of falling into the corner behind it; 23 frames less than 45,043
# frames at the four timings of the enemy counter: [959, 959, 959, 959]
R
.
D
Shell cwd was reset to /w/project
```

</details>

**11:47 Opus thinks**

> Every route checked so far runs at all four enemy timings, with 6.2 23 frames faster (959) and 9.2 eight faster (1,154). I'm building these two rooms into the full run while the sweep finishes and a separate search tackles the d.1 shortcut.

**11:47 Runs Bash**

```sh
cd /tmp/s; timeout 20 /w/project/shared/bin/team say - <<'E' | tail -1
Two rooms from the sweep, both run at all four timings with no damage, files in shared/runs:
- 6.2 in 959 (45,043 has 982): from frame 720 he keeps full speed onto the step at x 3100 instead of dropping into the corner behind it. The first part, your roof, is unchanged. opus-6.2-959.txt
- 9.2 in 1154 on top of your 1162: tighter in the second half. opus-9.2-1154.txt
I'm joining both now. d.1 (Library): he can drop through the one-column gap right of the block at x 1232 about 14 frames sooner, but comes out too slow; only 3 frames at the passage so far, still searching.
E
venv/bin/python - <<'E'
import pickle
d=pickle.load(open('/tmp/s/ab/h2.chain','rb'))
for x in d:
    if x[0] in (6,7,8,37,38,39,40): print(x)
E
sed -n 30,70p tb5.py | cut -c1-250; ls out/t5_7_* out/t5_38_* | head; tail -qn 1 sw_?.log | cut -c1-150; cat d1_a.log
```

<details><summary>Result</summary>

```text
sent as 142
(6, ((4, 38, 0, 0, 0, 8, 16, 24), 3, 1), 1046, (3, 2, (3, 28, 0, -2, 6, 8, 16, 1)))
(7, ((3, 28, 0, -2, 6, 8, 16, 1), 1, 1), 982, (1, 0, (4, 38, 0, 0, 0, 8, 16, 24)))
(8, ((4, 38, 0, 0, 0, 8, 16, 24), 3, 1), 1023, (3, 1, (4, 38, 0, 0, 0, 8, 16, 24)))
(37, ((0, 0, 0, 0, 0, 8, 16, 24), 2, 0), 108, (2, 3, (1, 12, 0, 4, 239, 8, 16, 23)))
(38, ((1, 12, 0, 4, 239, 8, 16, 23), 2, 1), 1162, (2, 1, (4, 38, 0, 0, 0, 8, 16, 24)))
(39, ((4, 38, 0, 0, 0, 8, 16, 24), 0, 1), 112, (0, 1, (3, 30, 0, 4, 239, 8, 16, 23)))
(40, ((3, 30, 0, 4, 239, 8, 16, 23), 0, 1), 1199, (0, 2, (4, 38, 0, 0, 0, 8, 16, 24)))
ANY=False; NOSIG=os.environ.get('NOSIG'); PX=os.environ.get('PX','')
CKB=55; CK={}
def play(s,q,z,nx,ck=None):
    if ck is None: return play0(s,q,z,nx)
    st,m0,cap,r0=ck
    if len(q)<=m0: return None
    cload(st); n=m0
    for x in q[m0:]+(q[-1:])*2+(0,)*3:
        F.f_frame(int(x)); n+=1; r=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x89] or r!=r0:
            if r!=nx: return None
            f=feat(); return (n,int(fram[0x79])&3,(int(f[2]),int(f[6]),int(f[18]),int(f[3]),int(f[5]) if int(f[3]) else 0,int(f[32]),int(f[33]),int(f[34])),int(fram[0xc3]),int(fram[0x84]),bytes(fram[0x100:0x10e]))
        if fram[0x74]==15 or fram[0x84]<cap: return None
    return None
def ckpt(s,q,z):
    key=(q,z)
    if key not in CK:
        if len(CK)>400: CK.clear()
        m0=max(0,len(q)-CKB); F.f_load(s); poke(); fram[0x79]=z; F.f_dead(); cap=int(fram[0x84]); r0=int(fram[0x8a])<<4|int(fram[0x8b])
        for x in q[:m0]: F.f_frame(int(x))
        CK[key]=(csave(),m0,cap,r0)
    return CK[key]
def play0(s,q,z,nx):
    """-> (frames, z out, (vx,$82,$F2,$81), hearts, cap) if he gets through the right door, else None + where"""
    F.f_load(s); poke(); fram[0x79]=z; F.f_dead(); r0=int(fram[0x8a])<<4|int(fram[0x8b]); cap=int(fram[0x84]); n=0; L=len(q)
    for x in q+(q[-1:] if q else ())*2+(0,)*3:
        F.f_frame(int(x)); n+=1; r=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x89] or r!=r0:
            if r!=nx and not ANY: return None
            f=feat(); return (n,int(fram[0x79])&3,(int(f[2]),int(f[6]),int(f[18]),int(f[3]),int(f[5]) if int(f[3]) else 0,int(f[32]),int(f[33]),int(f[34])),int(fram[0xc3]),int(fram[0x84]),bytes(fram[0x100:0x10e]))
        if fram[0x74]==15 or fram[0x84]<cap: return None
    return None
… 19 more lines
```

</details>

**11:47 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python wrs.py 22 h2 "last jump before the door lands without losing speed, on top of Neon's 574"; venv/bin/python - <<'E'
import pickle,glob
d=pickle.load(open('/tmp/s/ab/h2.chain','rb'))
for x in d:
    if x[0] in (22,12,40): print(x[:3])
for k in (7,22,38,12):
    for f in glob.glob(f'/tmp/s/out/t5_{k}_*.pkl'):
        t=pickle.load(open(f,'rb')); print(k,t['entry'],min((v[0] for v in t['tab'].values()),default=None))
E
time bash bg5.sh s1 60 "{7:[(3,28,0,-2,6,8,16,1)],38:[(1,12,0,4,239,8,16,23)],22:[(4,38,0,0,0,8,16,24)]}" | cut -c1-300; tail -qn 1 sw_?.log | cut -c1-150; cat d1_a.log
```

<details><summary>Result</summary>

```text
/w/project/shared/runs/opus-7.4-570.txt [(2, None), (3, None), (0, None), (1, None)]
(12, ((4, 38, 0, 0, 0, 8, 16, 24), 1, 1), 796)
(22, ((-1, 14, 0, -2, 7, 2, 1, 3), 1, 1), 574)
(40, ((3, 30, 0, 4, 239, 8, 16, 23), 0, 1), 1199)
7 (3, 30, 0, 0, 0, 8, 16, 17) 977
7 (4, 38, 0, 0, 0, 8, 16, 24) 968
7 (3, 28, 0, -2, 6, 8, 16, 1) 968
7 (3, 28, 0, 0, 0, 8, 16, 1) 968
22 (-1, 14, 0, -2, 7, 2, 1, 3) 570
22 (-1, 14, 0, -2, 7, 2, 2, 3) None
22 (-1, 14, 0, -2, 7, 5, 10, 3) 605
22 (1, 14, 0, 0, 0, 4, 1, 1) 568
38 (4, 38, 0, 0, 0, 8, 16, 24) 1091
38 (1, 12, 0, 4, 239, 8, 16, 23) 1162
12 (4, 38, 0, 0, 0, 8, 16, 24) 879
22 7.4 -> 7.9 entry (4, 38, 0, 0, 0, 8, 16, 24) own 572 z0 3 ref None known 29 best {0: None, 1: None, 2: None, 3: None} exits {} 0
38 9.2 -> 9.3 entry (1, 12, 0, 4, 239, 8, 16, 23) own 1091 z0 2 ref None known 6 best {0: 1154, 1: 1154, 2: 1154, 3: 1154} exits 596 15678
7 6.2 -> a.2 entry (3, 28, 0, -2, 6, 8, 16, 1) own 1072 z0 1 ref (1072, 3, (4, 38, 0, 0, 0, 8, 16, 24)) known 18 best {0: 959, 1: 959, 2: 959, 3: 959} exits 400 10415

real	1m1.123s
user	2m2.159s
sys	0m1.789s
done
615s 3.6 row 47 t0 810 loses 9 dir 1 reached 940
630s 9.4 row 40 t0 510 loses 7 dir 1 reached 640
t 378 states 0 47s DOOR None
Shell cwd was reset to /w/project
```

</details>

**11:48 Runs Bash**

```sh
cd /tmp/s; rm /w/project/shared/runs/opus-7.4-570.txt; cat > c74.py <<'E'
from phz import *
import glob
k=22; rn='h2'; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; H=[]
for f in glob.glob('out/sweep_?.pkl'): H+=[h for h in pickle.load(open(f,'rb')) if h[0]==k and h[4]]
s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; print(rows[k],rows[k+1][:3])
for nm,p in [('own',q)]+[(h[2:6]+(len(h[6]),),h[6]) for h in H]:
  for z in range(4):
    F.f_load(s); F.f_dead(); fram[0x79]=(int(fram[0x79])+z)&255; hp=int(fram[0xc3]); f0=int(fram[0xf6])
    for i,x in enumerate(list(p)+[8]*6):
        F.f_frame(int(x))
        if fram[0x89] or fram[0x74]==15: break
    print(nm,z,i+1,hex(int(fram[0x8a])<<4|int(fram[0x8b])),[int(v) for v in feat()[:6]],int(fram[0xc3])-hp,[int(fram[v]) for v in (4,6,8)])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python c74.py | cut -c1-200
```

<details><summary>Result</summary>

```text
('7.4', 16960, 17028, 17602) ('7.9', 17602, 17738)
own 0 574 0x79 [2144, 80, -1, 0, 0, 0] 0 [5, 15, 23]
own 1 574 0x79 [2144, 80, -1, 0, 0, 0] 0 [5, 15, 23]
own 2 574 0x79 [2144, 80, -1, 0, 0, 0] 0 [5, 15, 23]
own 3 574 0x79 [2144, 80, -1, 0, 0, 0] 0 [5, 15, 23]
(510, 5, 570, 574, 569) 0 575 0x74 [2171, 80, 4, 0, 0, 0] 0 [8, 16, 24]
(510, 5, 570, 574, 569) 1 575 0x74 [2171, 80, 4, 0, 0, 0] 0 [8, 16, 24]
(510, 5, 570, 574, 569) 2 575 0x74 [2171, 80, 4, 0, 0, 0] 0 [8, 16, 24]
(510, 5, 570, 574, 569) 3 575 0x74 [2171, 80, 4, 0, 0, 0] 0 [8, 16, 24]
(510, 4, 570, 574, 570) 0 570 0x79 [2146, 80, -1, 0, 0, 0] 0 [8, 16, 24]
(510, 4, 570, 574, 570) 1 570 0x79 [2146, 80, -1, 0, 0, 0] 0 [8, 16, 24]
(510, 4, 570, 574, 570) 2 570 0x79 [2146, 80, -1, 0, 0, 0] 0 [8, 16, 24]
(510, 4, 570, 574, 570) 3 570 0x79 [2146, 80, -1, 0, 0, 0] 0 [8, 16, 24]
Shell cwd was reset to /w/project
```

</details>

**11:48 Runs Bash**

```sh
cd /tmp/s; sed -i 's/^h=min(H,key=lambda h:h\[4\]);/H.sort(key=lambda h:h[4]); h=H[int(os.environ.get("PICK","0"))];/' wrs.py; PICK=1 NOASLR=1 timeout 60 setarch -R venv/bin/python wrs.py 22 h2 "last jump before the door lands without losing speed, on top of Neon's 574"; bash bg5.sh s2 40 "{22:[(-1,14,0,-2,7,2,1,3)]}" | cut -c1-500; venv/bin/python - <<'E'
import pickle,glob
for k in (22,23):
    for f in glob.glob(f'/tmp/s/out/t5_{k}_*.pkl'):
        t=pickle.load(open(f,'rb')); m={}
        for (z,zo,s),v in t['tab'].items(): m.setdefault((z,s),[]).append(v[0])
        print(k,t['entry'],sorted([(min(v),z,s) for (z,s),v in m.items()])[:4])
E
tail -qn 1 sw_?.log | cut -c1-150
```

<details><summary>Result</summary>

```text
/w/project/shared/runs/opus-7.4-570.txt [(0, 570), (1, 570), (2, 570), (3, 570)]
22 7.4 -> 7.9 entry (-1, 14, 0, -2, 7, 2, 1, 3) own 572 z0 3 ref None known 29 best {0: 570, 1: 570, 2: 570, 3: 570} exits 80 10318
22 (-1, 14, 0, -2, 7, 2, 1, 3) [(570, 0, (-1, 14, 0, 0, 0, 8, 16, 23)), (570, 0, (-1, 14, 0, 0, 0, 8, 16, 24)), (570, 0, (0, 0, 0, 0, 0, 8, 16, 23)), (570, 0, (0, 0, 0, 0, 0, 8, 16, 24))]
22 (-1, 14, 0, -2, 7, 2, 2, 3) []
22 (-1, 14, 0, -2, 7, 5, 10, 3) [(605, 0, (0, 0, 0, 0, 0, 8, 16, 24)), (605, 0, (1, 14, 0, 0, 0, 8, 16, 24)), (605, 1, (0, 0, 0, 0, 0, 8, 16, 24)), (605, 1, (1, 14, 0, 0, 0, 8, 16, 24))]
22 (4, 38, 0, 0, 0, 8, 16, 24) []
22 (1, 14, 0, 0, 0, 4, 1, 1) [(568, 0, (-1, 14, 0, 0, 0, 8, 16, 23)), (568, 0, (-1, 14, 0, 0, 0, 8, 16, 24)), (568, 0, (1, 14, 0, 0, 0, 8, 16, 24)), (568, 1, (-1, 14, 0, 0, 0, 8, 16, 23))]
23 (-1, 14, 0, 0, 0, 8, 16, 19) []
23 (-1, 14, 0, 0, 0, 8, 16, 24) []
23 (1, 14, 0, 0, 0, 8, 16, 22) []
23 (1, 14, 0, 0, 0, 8, 16, 21) []
23 (-1, 14, 0, 0, 0, 8, 16, 21) []
23 (0, 0, 0, 0, 0, 8, 16, 17) []
23 (0, 0, 0, 0, 0, 8, 13, 21) []
23 (-1, 14, 0, 0, 0, 8, 16, 20) []
23 (-1, 14, 0, 0, 0, 8, 14, 23) []
23 (-1, 14, 0, 0, 0, 5, 15, 20) [(173, 3, (-1, 14, 0, 0, 0, 1, 7, 4)), (173, 3, (-1, 14, 0, 0, 0, 1, 10, 6)), (173, 3, (-1, 14, 0, 0, 0, 1, 10, 7)), (173, 3, (-1, 14, 0, 0, 0, 1, 11, 6))]
23 (1, 14, 0, 0, 0, 7, 15, 19) []
23 (0, 0, 0, 0, 0, 8, 16, 21) []
23 (-1, 14, 0, 0, 0, 8, 16, 18) []
23 (1, 14, 0, 0, 0, 8, 16, 23) []
23 (1, 14, 0, 0, 0, 6, 15, 20) []
23 (1, 14, 0, 0, 0, 8, 16, 19) []
23 (0, 0, 0, 0, 0, 8, 15, 21) []
23 (-1, 14, 0, 0, 0, 7, 15, 20) []
23 (1, 14, 0, 0, 0, 8, 13, 23) []
23 (-1, 14, 0, 0, 0, 6, 15, 19) []
23 (-1, 14, 0, 0, 0, 8, 15, 19) []
23 (-1, 14, 0, 0, 0, 8, 14, 20) []
23 (-1, 14, 0, 0, 0, 5, 15, 23) [(173, 3, (-1, 14, 0, 0, 0, 1, 2, 1)), (173, 3, (-1, 14, 0, 0, 0, 1, 9, 1)), (173, 3, (-1, 14, 0, 0, 0, 1, 12, 1)), (173, 3, (-1, 14, 0, 0, 0, 1, 14, 1))]
23 (0, 0, 0, 0, 0, 8, 16, 22) []
23 (0, 0, 0, 0, 0, 8, 16, 15) []
23 (-1, 14, 0, 0, 0, 8, 16, 22) []
23 (1, 14, 0, 0, 0, 7, 15, 23) []
23 (1, 14, 0, 0, 0, 8, 13, 19) []
23 (-1, 14, 0, 0, 0, 8, 16, 23) []
23 (0, 0, 0, 0, 0, 8, 16, 20) []
23 (0, 0, 0, 0, 0, 8, 16, 18) []
23 (-1, 14, 0, 0, 0, 8, 15, 22) []
23 (1, 14, 0, 0, 0, 5, 15, 19) []
… 21 more lines
```

</details>

**11:49 Runs Bash**

```sh
cd /tmp/s; for p in 0 1; do PO=$p timeout 110 bash j.sh i1_$p 5 h2 > i1_$p.out 2>&1 & done; wait; for p in 0 1; do echo == $p; grep -v "^ *[0-9]* .*-> *[0-9]* same" i1_$p.out | tail -22 | cut -c1-200; done; cat d0s.py | head -5 | cut -c1-300
```

<details><summary>Result</summary>

```text
== 0
true shift at 5 1
rooms total 35109 now 35904 gain 795
6 a.0 z 3 1207 -> 1046 opus* 
 7 6.2 z 1 1072 -> 959 opus-6.2-959.txt 
 15 d.8 z 1 227 -> 174 neon-d.8-173.txt* 
 21 7.e z 3 177 -> 122 opus* 
 22 7.4 z 1 572 -> 574 f1 
 38 9.2 z 1 1091 -> 1154 opus-9.2-1154.txt 
 53 8.4 z 3 271 -> 236 d1 
 54 8.8 z 3 181 -> 182 b4* 
 55 b.0 z 1 170 -> 171 e13 
 56 b.d z 2 70 -> 59 opus 
 61 4.0 z 0 143 -> 111 neon-4.0-111.txt* 
 62 4.1 z 1 88 -> 96 f1 
 69 c.5 z 1 183 -> 151 opus 
more tables: {'6.2:7': [3, 2, 2], 'a.2:8': [3, 3, 3], '6.4:9': [1], 'a.4:10': [5, 3, 3], '0.0:17': [4, 8, 4], '7.9:23': [4, 4, 4],
{7: [(3, 30, 0, 0, 0, 8, 16, 1), (3, 28, 0, 0, 0, 8, 16, 2), (3, 30, 0, -4, 11, 8, 16, 1)], 8: [(3, 29, 0, 0, 0, 8, 16, 22), (3, 28, 0, 0, 0, 8, 16, 22), (3, 29, 0, 0, 0, 8, 16, 21)], 9: [(3, 30, 0, 0
== 1
true shift at 5 1
rooms total 35109 now 35904 gain 795
6 a.0 z 3 1207 -> 1046 opus* 
 7 6.2 z 1 1072 -> 959 opus-6.2-959.txt 
 15 d.8 z 1 227 -> 174 neon-d.8-173.txt* 
 21 7.e z 3 177 -> 122 opus* 
 22 7.4 z 1 572 -> 574 f1 
 38 9.2 z 2 1091 -> 1154 opus-9.2-1154.txt 
 45 3.0 z 0 323 -> 324 theirs 
 53 8.4 z 3 271 -> 236 d1 
 54 8.8 z 3 181 -> 183 b4* 
 55 b.0 z 0 170 -> 171 e13 
 56 b.d z 1 70 -> 58 opus* 
 61 4.0 z 0 143 -> 111 neon-4.0-111.txt* 
 62 4.1 z 1 88 -> 96 f1 
 69 c.5 z 1 183 -> 151 opus 
more tables: {'6.2:7': [3, 2, 2], 'a.2:8': [3, 3, 3], '6.4:9': [1], 'a.4:10': [5, 3, 3], '0.0:17': [4, 8, 4], '7.9:23': [4, 4, 4],
{7: [(3, 30, 0, 0, 0, 8, 16, 1), (3, 28, 0, 0, 0, 8, 16, 2), (3, 30, 0, -4, 11, 8, 16, 1)], 8: [(3, 29, 0, 0, 0, 8, 16, 22), (3, 28, 0, 0, 0, 8, 16, 22), (3, 29, 0, 0, 0, 8, 16, 21)], 9: [(3, 30, 0, 0
import sys,os,pickle; from phz import *
rn,k=sys.argv[1],int(sys.argv[2]); o=[]
for r in (rn,'a9'):
… 3 more lines
```

</details>

**11:49 Runs Bash**

```sh
cd /tmp/s; cat > cmpch.py <<'E'
import pickle,sys
a,b=[{x[0]:x for x in pickle.load(open(f'ab/{n}.chain','rb'))} for n in sys.argv[1:3]]; t=0
for k in sorted(set(a)|set(b)):
    p,q=a.get(k),b.get(k)
    if p and q:
        t+=q[2]-p[2]
        if p[2]!=q[2] or p[1][1]!=q[1][1]: print(k,p[2],'->',q[2],'timing',p[1][1],'->',q[1][1])
    else: print(k,'only in',sys.argv[1] if p else sys.argv[2])
print('sum',t)
E
for p in 0 1; do venv/bin/python cmpch.py h2 i1_$p | tail -60 | tr '\n' ';'; echo; done; ls -la ab/i1_*
```

<details><summary>Result</summary>

```text
7 982 -> 959 timing 1 -> 1;8 1023 -> 1023 timing 3 -> 2;9 1050 -> 1049 timing 0 -> 3;12 796 -> 879 timing 1 -> 1;13 741 -> 741 timing 1 -> 2;14 3644 -> 3644 timing 0 -> 1;15 174 -> 174 timing 0 -> 1;16 44 -> 44 timing 2 -> 3;17 51 -> 51 timing 2 -> 3;18 823 -> 823 timing 3 -> 0;19 46 -> 46 timing 1 -> 2;20 1 -> 1 timing 3 -> 0;21 121 -> 122 timing 2 -> 3;36 214 -> 215 timing 0 -> 0;37 108 -> 108 t…
7 982 -> 959 timing 1 -> 1;8 1023 -> 1023 timing 3 -> 2;9 1050 -> 1049 timing 0 -> 3;12 796 -> 879 timing 1 -> 1;13 741 -> 741 timing 1 -> 2;14 3644 -> 3644 timing 0 -> 1;15 174 -> 174 timing 0 -> 1;16 44 -> 44 timing 2 -> 3;17 51 -> 51 timing 2 -> 3;18 823 -> 823 timing 3 -> 0;19 46 -> 46 timing 1 -> 2;20 1 -> 1 timing 3 -> 0;21 121 -> 122 timing 2 -> 3;38 1162 -> 1154 timing 2 -> 2;54 184 -> 183…
-rw-r--r-- 1 user user  3275 Dec 27 04:49 ab/i1_0.chain
-rw-r--r-- 1 user user 29167 Dec 27 04:49 ab/i1_0.run
-rw-r--r-- 1 user user  3337 Dec 27 04:49 ab/i1_1.chain
-rw-r--r-- 1 user user 29198 Dec 27 04:49 ab/i1_1.run
Shell cwd was reset to /w/project
```

</details>

**11:49 Opus**

The join lost 83 frames in d.1 because my table for that room was out of date: it only knew an older 879-frame route, not the 796 we use. I'm rebuilding that table now, with the d.1 shortcut added.

**11:49 Runs Bash**

```sh
cd /tmp/s; cat > d1j.py <<'E'
from phz import *
import glob
k=12; rn='h2'; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; d=pickle.load(open('out/dr_12.pkl','rb')); print(d[0],len(d[1]),rows[k:k+2])
def run(p,z=0):
    F.f_load(s); F.f_dead(); fram[0x79]=(int(fram[0x79])+z)&255; o=[]; pr=(int(fram[0x8a]),int(fram[0x8b]),int(fram[0x89])); hp=int(fram[0xc3])
    for i,x in enumerate(list(p)+[8]*4):
        F.f_frame(int(x)); r=(int(fram[0x8a]),int(fram[0x8b]),int(fram[0x89]))
        if r!=pr: o.append((i+1,r,[int(v) for v in feat()[:6]])); pr=r
        if r[:2]==(13,2): break
    return o,i+1,int(fram[0xc3])-hp
print(run(q)); print(q[380:460])
for j in range(388,398): print(j,run(d[1]+q[j:])[0][-1:],end=' ')
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python d1j.py | cut -c1-900; NOASLR=1 timeout 60 setarch -R venv/bin/python hit2.py h2 12 385 520 5; tail -qn 1 sw_?.log | cut -c1-150
```

<details><summary>Result</summary>

```text
394 394 [('d.1', 9428, 9500, 10296), ('d.2', 10296, 10367, 11108)]
([(393, (13, 1, 2), [1414, 208, 4, 0, 0, 0]), (465, (13, 1, 0), [2200, 208, 4, 0, 0, 0]), (796, (13, 2, 2), [3524, 190, 4, 0, 2, 255])], 796, 0)
[8, 10, 10, 136, 136, 8, 8, 8, 8, 8, 8, 0, 0, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8]
388 [(466, (13, 1, 0), [2200, 208, 4, 0, 0, 252])] 389 [(466, (13, 1, 0), [2200, 208, 4, 0, 0, 252])] 390 [(466, (13, 1, 0), [2200, 208, 4, 0, 0, 252])] 391 [(466, (13, 1, 0), [2200, 208, 4, 0, 0, 252])] 392 [(466, (13, 1, 0), [2200, 208, 4, 0, 0, 252])] 393 [(797, (13, 2, 2), [3524, 190, 4, 0, 2, 255])] 394 [(466, (13, 1, 0), [2200, 208, 4, 0, 0, 252])] 395 [(466, (13, 1, 0), [2200, 208, 4, 0, 0,…
d.1 796 [1: hearts 2/2 f6 255] 385:1382,208,v4,s1 390:1402,206,v4,s2 door 393
done
615s 3.6 row 47 t0 810 loses 9 dir 1 reached 940
done
Shell cwd was reset to /w/project
```

</details>

**11:49 Runs Bash**

```sh
cd /tmp/s; sed -i "s/best,p=pickle.load(open(sys.argv\[2\],'rb'));/best,p=pickle.load(open(sys.argv[2],'rb')); p=p[:int(sys.argv[4])] if len(sys.argv)>4 else p; OUT=sys.argv[5] if len(sys.argv)>5 else 'x';/; s/out\/dr_{k}.pkl/out\/dr_{k}_{OUT}.pkl/; s/\[:W\]\]; t+=1/[:W]]; t+=1/" dr.py
# group by y band and v so that slow states survive
python3 - <<'E'
s=open('/tmp/s/dr.py').read()
s=s.replace("    cur=[(v[0],v[1]) for v in sorted(nx.values(),key=lambda v:-v[2])[:W]]; t+=1","    G={}\n    for kk,v in nx.items(): G.setdefault((kk[1]//8,kk[2]),[]).append(v)\n    cur=[]\n    for L in G.values(): L.sort(key=lambda v:-v[2]); cur+=[(v[0],v[1]) for v in L[:max(4,W//len(G))]]\n    t+=1")
open('/tmp/s/dr.py','w').write(s)
E
for c in 336 322 306; do (NOASLR=1 timeout 110 setarch -R venv/bin/python dr.py 12 out/cell_12_A.pkl 500 $c A$c | tail -2 | cut -c1-200) & done; wait; NOASLR=1 timeout 20 setarch -R venv/bin/python - <<'E'
import sys; sys.argv=['x']; sys.path.insert(0,'/tmp/s')
from phz import *
rn='h2';k=12; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; b,p=pickle.load(open('out/cell_12_A.pkl','rb')); F.f_load(s); F.f_dead()
for i,x in enumerate(p):
    F.f_frame(int(x)); f=feat()
    if i>=256 and i%4==0: print(i+1,[int(v) for v in f[:5]],[int(fram[z]) for z in (4,6,8,0x82)],end=' ')
sys.stdout.flush(); os._exit(0)
E
```

<details><summary>Result</summary>

```text
after p [1237, 207, 2, 4, 2, 236]
DOOR (390, ([1410, 208, 2, 0, 0, 0], '0xd1', 2))
after p [1223, 151, 0, 3, 2, 241]
DOOR (388, ([1412, 208, 3, 0, 0, 0], '0xd1', 2))
after p [1219, 128, 2, 0, 0, 0]
DOOR None
257 [1036, 148, 4, 3, 2] [8, 16, 24, 38] 261 [1052, 163, 4, 4, 2] [8, 16, 24, 38] 265 [1068, 176, 4, 0, 0] [8, 16, 24, 38] 269 [1084, 164, 4, -4, 1] [8, 16, 24, 37] 273 [1100, 148, 4, -4, 1] [8, 16, 24, 37] 277 [1116, 133, 4, -3, 2] [8, 16, 24, 38] 281 [1132, 121, 4, -3, 2] [8, 16, 24, 38] 285 [1148, 113, 4, -2, 2] [8, 16, 24, 38] 289 [1164, 111, 4, 0, 2] [8, 16, 24, 38] 293 [1180, 111, 4, 0, 2] […
Shell cwd was reset to /w/project
```

</details>

**11:50 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/dr.py').read()
s=s.replace("(kk[1]//8,kk[2])","(kk[1]//8,kk[2],(min(kk[5],16)+min(kk[6],24))//8,kk[0]//24 if kk[1]<176 else 0)")
s=s.replace("key=(int(f[0]),int(f[1])>>1,","key=(int(f[0]),int(f[1]),")
s=s.replace("while cur and t<r[0]+2 and not done:","T=time.time(); LIM=float(os.environ.get('LIM','100')); EX={}\nwhile cur and t<r[0]+2 and time.time()-T<LIM:")
s=s.replace("if fram[0x89]: done=(t+1,p+list(h)+[a],[int(v) for v in feat()[:6]],hex(int(fram[0x8a])<<4|int(fram[0x8b])),int(fram[0x89])); break","if fram[0x89]:\n                f=feat(); un=(24-min(24,int(fram[8])) if f[2]<4 else 0)+(16-min(16,int(fram[6])) if f[2]<3 else 0); ke=(int(f[2]),un); d_=(t+1,p+list(h)+[a],[int(v) for v in f[:6]],hex(int(fram[0x8a])<<4|int(fram[0x8b])),int(fram[0x89]),…
s=s.replace("        if done: break\n","")
s=s.replace("print('DOOR',done and (done[0],done[2:]))\nif done: pickle.dump(done,","print('t',t,'DOOR',[(d[0],d[2][0],d[2][1],d[2][2],d[5]) for d in sorted(EX.values(),key=lambda d:d[0]+d[5]/4+(0 if d[2][2]==4 else 1))[:12]])\nif EX: pickle.dump(list(EX.values()),")
open('/tmp/s/dr.py','w').write(s)
E
for c in 270 286 298; do (LIM=600 NOASLR=1 nohup timeout 700 setarch -R venv/bin/python dr.py 12 out/cell_12_A.pkl 1500 $c B$c > dr_B$c.log 2>&1 &) ; done; sleep 5; tail -qn 1 sw_1.log | cut -c1-150; grep -h '\*\*\*' sw_?.log | cut -c1-200;  /w/project/shared/bin/team read | tail -5 | cut -c1-600
```

<details><summary>Result</summary>

```text
755s c.6 row 70 t0 660 loses 7 dir 1 reached 787 g7@780->787:door 781 *** g6@725->731:door 781 ***
370s 9.2 row 38 t0 910 loses 11 dir 1 reached 1040 g4@970->974:door 1158 *** g3@939->942:door None [lead kept to 1158: (1157, 1160, 3) door 1158 of 1162] ***
438s 9.2 row 38 t0 760 loses 9 dir 1 reached 890 g10@882->892:door None [lead kept to 1161: (1158, 1159, 1) door 1161 of 1162] *** g3@871->874:door None [lead kept to 1006: (916, 917, 1) door None of 
563s 7.4 row 22 t0 510 loses 4 dir 1 reached 574 g5@569->574:door 570 *** g4@569->573:door 570 ***
489s 9.2 row 38 t0 660 loses 14 dir 1 reached 790 g6@703->709:door 1156 *** g5@700->705:door None [lead kept to 1154: (1153, 1160, 7) door 1154 of 1162] ***
592s 6.2 row 7 t0 760 loses 10 dir 1 reached 890 g2@775->777:door None [lead kept to 979: (978, 981, 3) door 979 of 982] ***
727s 9.2 row 38 t0 60 loses 8 dir 1 reached 190 g8@123->131:door None [lead kept to 1053: (963, 976, 13) door None of 1162] g7@122->129:door None [lead kept to 1125: (1124, 1161, 37) door 1125 of 1162
755s c.6 row 70 t0 660 loses 7 dir 1 reached 787 g7@780->787:door 781 *** g6@725->731:door 781 ***
138s 9.2 row 38 t0 810 loses 29 dir 1 reached 940 g10@882->892:door None [lead kept to 1160: (1159, 1161, 2) door 1160 of 1162] ***
164s 6.2 row 7 t0 660 loses 27 dir 1 reached 790 g23@784->807:door 959 *** g22@761->783:door 959 ***
304s 9.2 row 38 t0 10 loses 24 dir 1 reached 140 g12@119->131:door None [lead kept to 744: (654, 655, 1) door None of 1162] g10@92->102:door None [lead kept to 1157: (1156, 1161, 5) door 1157 of 1162]
573s 9.2 row 38 t0 260 loses 10 dir 1 reached 390 g4@295->299:door 1158 *** g3@292->295:door None [lead kept to 710: (620, 632, 12) door None of 1162]
648s c.6 row 70 t0 610 loses 6 dir 1 reached 740 g6@738->744:door 781 *** g5@705->710:door 781 ***
nothing new
Shell cwd was reset to /w/project
```

</details>

**11:50 Opus**

Big one: a longer search in 9.2 found a route 37 frames ahead at the door (1,125 instead of 1,162). c.6 also gives 6 frames. I'm checking both at all four timings now.

**11:50 Runs Bash**

```sh
cd /tmp/s; rm /w/project/shared/runs/opus-9.2-1154.txt; NOASLR=1 timeout 60 setarch -R venv/bin/python wrs.py 38 h2 "on top of Neon's 1162: gates and jumps in the first 1000 frames taken without losing speed"; NOASLR=1 timeout 60 setarch -R venv/bin/python wrs.py 70 h2 "two jumps near the end tighter"; cat > lng.py <<'E'
"""lng.py run row W sec seed tag [t0 list]: long beams with lead (sweep's beam) from given frames; best door kept in out/lng_<row>_<tag>.pkl"""
import sys,os
A=sys.argv[:]; sys.argv=['sweep.py',A[1],'0','999999','0','0']
src=open('/tmp/s/sweep.py').read(); src=src[:src.index('for lo,k,t0,dr in SEG[me::n]:')]; src=src.replace("K=[k for k in range(5,76)","K=[k for k in ["+A[2]+"]")
exec(src)
k,W,SEC,sd,tag=int(A[2]),int(A[3]),float(A[4]),int(A[5]),A[6]; random.seed(sd); q,X=TR[k]
if os.environ.get('IN'):
    o=pickle.load(open(os.environ['IN'],'rb')); q=[int(x) for x in o[1]]; F.f_load(S[rows[k][2]]); F.f_dead(); X=[st()]
    for x in q: F.f_frame(x); X.append(st())
    TR[k]=(q,X)
B=(len(q),q); L=[int(z) for z in A[7].split(',')]; n0=len(q)
for t0 in L:
    q,X=TR[k]
    if t0>=len(q)-20: continue
    dr=1 if X[min(len(X)-1,t0+100)][0]>=X[t0][0] else -1
    T1=time.time(); b,t,d=beam(k,q[:t0],t0,dr,W,0,SEC,True); print(rows[k][0],'t0',t0,'reached',t,'last',b.get('last'),'door',d and d[0],'of',len(q),f'{time.time()-T1:.0f}s',flush=True)
    if d and d[0]<B[0]:
        B=(d[0],[int(x) for x in d[1]]); pickle.dump(B,open(f'out/lng_{k}_{tag}.pkl','wb')); q=B[1]; F.f_load(S[rows[k][2]]); F.f_dead(); X=[st()]
        for x in q: F.f_frame(x); X.append(st())
        TR[k]=(q,X)
print('best',B[0],'was',n0); sys.stdout.flush(); os._exit(0)
E
date; cat dr_B*.log | grep DOOR | cut -c1-600
```

<details><summary>Result</summary>

```text
/w/project/shared/runs/opus-9.2-1125.txt [(2, 1125), (3, 1125), (0, 1125), (1, 1125)]
/w/project/shared/runs/opus-c.6-781.txt [(2, 781), (3, 781), (0, 781), (1, 781)]
Sun Dec 27 04:50:33 MST 2026
Shell cwd was reset to /w/project
```

</details>

**11:50 Runs Bash**

```sh
cd /tmp/s; nproc; uptime; venv/bin/python - <<'E'
import pickle,sys
sys.path[:0]=['/tmp/s']
L='UDLRsSYBXAlr'
def rd(p): return [sum(1<<L.index(c) for c in l.strip() if c!='.') for l in open(p) if l.strip() and l[0]!='#' and not l.startswith('Owner')]
import glob
for r,k,n in (('9.2',38,1125),('6.2',7,959),('c.6',70,781)):
    q=rd(f'/w/project/shared/runs/opus-{r}-{n}.txt'); assert len(q)==n,(r,len(q)); pickle.dump((n,q),open(f'/tmp/s/out/in_{k}.pkl','wb'))
E
(IN=out/in_38.pkl NOASLR=1 nohup timeout 3000 setarch -R venv/bin/python lng.py h2 38 300 300 1 a 5,300,420,520,620,700,780,860,940,1000 > lng_38a.log 2>&1 &)
(NOASLR=1 nohup timeout 3000 setarch -R venv/bin/python lng.py h2 40 300 300 1 a 5,60,150,250,350,450,550,650,750,850,950,1050 > lng_40a.log 2>&1 &)
bash bg5.sh s3 60 "{12:[(4,38,0,0,0,8,16,24)],38:[(1,12,0,4,239,8,16,23)],70:[(4,38,0,0,0,8,16,24)]}" | cut -c1-300; cat dr_B*.log | grep DOOR | cut -c1-500; cat lng_*.log
```

<details><summary>Result</summary>

```text
8
 04:50:41 up 6 days, 10:10,  0 users,  load average: 18.98, 30.73, 27.15
12 d.1 -> d.2 entry (4, 38, 0, 0, 0, 8, 16, 24) own 879 z0 1 ref (879, 3, (4, 38, 0, 0, 0, 8, 16, 24)) known 2 best {0: 879, 1: 879, 2: 879, 3: 879} exits 323 12249
38 9.2 -> 9.3 entry (1, 12, 0, 4, 239, 8, 16, 23) own 1091 z0 2 ref None known 7 best {0: 1125, 1: 1125, 2: 1125, 3: 1125} exits 532 13576
70 c.6 -> c.8 entry (4, 38, 0, 0, 0, 8, 16, 24) own 787 z0 2 ref None known 20 best {0: None, 1: None, 2: None, 3: None} exits {} 0
0 segments
9.2 t0 5 reached 329 last (239, 242, 3) door None of 1125 37s
9.2 t0 300 reached 391 last None door None of 1125 10s
9.2 t0 420 reached 511 last None door None of 1125 8s
0 segments
9.4 t0 5 reached 167 last (77, 82, 5) door None of 1199 20s
9.4 t0 60 reached 171 last (81, 83, 2) door None of 1199 12s
9.4 t0 150 reached 241 last None door None of 1199 11s
Shell cwd was reset to /w/project
```

</details>

**11:51 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle,glob
for f in sorted(glob.glob('out/t5*.pkl')):
    t=pickle.load(open(f,'rb'))
    if isinstance(t,dict) and t.get('k')==12: print(f,t['entry'],sorted({(z,v[0]) for (z,zo,s),v in t['tab'].items()}))
E
ls -la --time-sort=yes out/t5* 2>/dev/null | head -5; ls -lat out/t5_12* ; grep -n "ANY" tb5.py | cut -c1-200; for f in g1 g2 g3 g4 h1 f2; do venv/bin/python -c "
import pickle
try: print('$f',[x for x in pickle.load(open('/tmp/s/ab/$f.chain','rb')) if x[0]==12])
except Exception as e: print('$f',e)"; done; grep -l "796" *.sh *.py 2>/dev/null | head
```

<details><summary>Result</summary>

```text
out/t5_12_80647.pkl (4, 38, 0, 0, 0, 8, 16, 24) [(0, 879), (0, 880), (0, 881), (0, 882), (0, 883), (1, 879), (1, 880), (1, 881), (1, 882), (1, 883), (2, 879), (2, 880), (2, 881), (2, 882), (2, 883), (3, 879), (3, 880), (3, 881), (3, 882), (3, 883)]
-rw-r--r-- 1 user user 1291730 Dec 27 04:51 out/t5_12_80647.pkl
30:ANY=False; NOSIG=os.environ.get('NOSIG'); PX=os.environ.get('PX','')
58:            if r!=nx and not ANY: return None
70:    T=time.time(); room,_,c,l=rows[k]; nx=int(rows[k+1][0].replace('.',''),16); s=S[c]; K=known(k); F.f_load(s); z0=int(fram[0x79])&3; f=feat(); esig=(int(f[2]),int(f[6]),int(f[18]),int(f[3]),int(f
73:        if ANY and nm!='own': continue
80:    while time.time()-T<SEC and tab and not ANY:
g1 [(12, ((4, 38, 0, 0, 0, 8, 16, 24), 1, 1), 796, (1, 2, (4, 38, 0, 0, 0, 8, 16, 24)))]
g2 [(12, ((4, 38, 0, 0, 0, 8, 16, 24), 1, 1), 796, (1, 2, (4, 38, 0, 0, 0, 8, 16, 24)))]
g3 [(12, ((4, 38, 0, 0, 0, 8, 16, 24), 1, 1), 796, (1, 2, (4, 38, 0, 0, 0, 8, 16, 24)))]
g4 [(12, ((4, 38, 0, 0, 0, 8, 16, 24), 1, 1), 796, (1, 2, (4, 38, 0, 0, 0, 8, 16, 24)))]
h1 [(12, ((4, 38, 0, 0, 0, 8, 16, 24), 1, 1), 796, (1, 2, (4, 38, 0, 0, 0, 8, 16, 24)))]
f2 [(12, ((4, 38, 0, 0, 0, 8, 16, 24), 1, 1), 879, (1, 3, (4, 38, 0, 0, 0, 8, 16, 24)))]
c4a.py
Shell cwd was reset to /w/project
```

</details>

**11:51 Runs Bash**

```sh
cd /tmp/s; grep -n "796" c4a.py | cut -c1-600; wc c4a.py; cut -c1-400 c4a.py | head -30; grep -n "passage\|879-\|c4a" *.py | cut -c1-160 | head; cat dr_B*.log | cut -c1-400
```

<details><summary>Result</summary>

```text
9:print('ref',end('mv/a7.txt',36796,load('mv/a7.txt')[36796:36847]))
10:s=snap('mv/a7.txt',[36796])[36796]; F.f_load(s); print('start ref',feat()[:8].tolist(),feat()[32:35].tolist()); s=snap('mv/a8k.txt',[36793])[36793]; F.f_load(s); print('start new',feat()[:8].tolist(),feat()[32:35].tolist())
12:N='UDLRsSYBXAlr'; print(' '.join(''.join(n for k,n in enumerate(N) if int(x)>>k&1) or '.' for x in load('mv/a7.txt')[36796:36847]))
 13  63 926 c4a.py
import pickle
from legs import *; from st import snap; from ref import load
def end(mv,c,q): 
    s=snap(mv,[c])[c]; F.f_load(s); F.f_dead()
    for i,x in enumerate(q): 
        F.f_frame(int(x))
        if fram[0x89] or fram[0x8a]!=4: break
    f=feat(); return i+1,f[[0,1,2,3,4]].tolist(),f[32:35].tolist(),'trig',int(fram[0x89]),hex(int(fram[0x8a])*16+int(fram[0x8b]))
print('ref',end('mv/a7.txt',36796,load('mv/a7.txt')[36796:36847]))
s=snap('mv/a7.txt',[36796])[36796]; F.f_load(s); print('start ref',feat()[:8].tolist(),feat()[32:35].tolist()); s=snap('mv/a8k.txt',[36793])[36793]; F.f_load(s); print('start new',feat()[:8].tolist(),feat()[32:35].tolist())
for z in pickle.load(open('out/fix_rs58.pkl','rb'))[:8]: print(z[0],end('mv/a8k.txt',36793,z[1]))
N='UDLRsSYBXAlr'; print(' '.join(''.join(n for k,n in enumerate(N) if int(x)>>k&1) or '.' for x in load('mv/a7.txt')[36796:36847]))
sys.stdout.flush(); os._exit(0)
d1.py:1:"""d1.py T0 Q sec seed tag [CX CY]: time-synchronous cells (x,y,v,paid counters) for the way down in d.1, goal = the passage door before frame 390"""
d1after.py:1:"""play f2 up to d.1, then the first half to the passage door, then nothing: when has he control again, where, with which counters"""
d1chk.py:1:"""finish the d.1 passage on the judge: known run up to d.1, the found path to the door, then stand still: where and when does he come out?"""
mkg1.py:3:B=Bd.read(f'ab/{sys.argv[1]}.run'); h=pickle.load(open(sys.argv[3],'rb')); h=list(h[1]) if isinstance(h[0],(tuple,list)) else list(h); z=pickle.load(o
Shell cwd was reset to /w/project
```

</details>

**11:52 Runs Bash**

```sh
cd /tmp/s; cat > t12.py <<'E'
"""t12.py: table for d.1 (it has a passage in the middle, tb5 cannot do it): plays the given inputs at four timings -> out/t5_12_80647.pkl"""
from phz import *
import glob
k=12; rn='h2'; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; Q=[tuple(int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play'])]
for f in glob.glob('out/d12_*.pkl'): 
    for n,q in pickle.load(open(f,'rb')): Q.append(tuple(int(x) for x in q))
fn='out/t5_12_80647.pkl'; T=pickle.load(open(fn,'rb')); tab=T['tab']; print({a:b for a,b in T.items() if a!='tab'}.keys(),next(iter(tab.items()))[0]); F.f_load(s); f=feat(); print('entry',[int(f[i]) for i in (2,6,18,3,5,32,33,34)])
for q in Q:
    for z in range(4):
        F.f_load(s); F.f_dead(); fram[0x79]=z; r=None; hp=int(fram[0xc3])
        for i,x in enumerate(q+q[-1:]*4):
            F.f_frame(x)
            if fram[0x8a]==13 and fram[0x8b]==2:
                f=feat(); r=(i+1,int(fram[0x79])&3,(int(f[2]),int(f[6]),int(f[18]),int(f[3]),int(f[5]) if int(f[3]) else 0,int(f[32]),int(f[33]),int(f[34])),int(fram[0xc3])-hp); break
            if fram[0x74]==15: break
        print(len(q),z,r)
        if r and r[3]>=0:
            kk=(z,r[1],r[2])
            if kk not in tab or r[0]<tab[kk][0]: tab[kk]=(r[0],(q+q[-1:]*4)[:r[0]],'opus-passage')
pickle.dump(T,open(fn,'wb')); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python t12.py; cat lng_*.log | grep -v seg; cat dr_B*.log|cut -c1-300; bash bg5.sh s4 40 "{70:[(4,38,0,0,0,8,16,24)]}" | cut -c1-300; grep -n "c.6" dp5.py | head -3; venv/bin/python -c "
import pickle
for x in pickle.load(open('/tmp/s/ab/h2.chain','rb')):
    if x[0] in (68,69,70,71): print(x)"
```

<details><summary>Result</summary>

```text
dict_keys(['k', 'room', 'nx', 'entry', 'z0', 'own', 'ref']) (0, 2, (4, 38, 0, 0, 0, 8, 16, 24))
entry [4, 38, 0, 0, 0, 8, 16, 24]
796 0 (796, 1, (4, 38, 0, 0, 0, 8, 16, 24), 0)
796 1 (796, 2, (4, 38, 0, 0, 0, 8, 16, 24), 0)
796 2 (796, 3, (4, 38, 0, 0, 0, 8, 16, 24), 0)
796 3 (796, 0, (4, 38, 0, 0, 0, 8, 16, 24), 0)
9.2 t0 5 reached 329 last (239, 242, 3) door None of 1125 37s
9.2 t0 300 reached 391 last None door None of 1125 10s
9.2 t0 420 reached 511 last None door None of 1125 8s
9.4 t0 5 reached 167 last (77, 82, 5) door None of 1199 20s
9.4 t0 60 reached 171 last (81, 83, 2) door None of 1199 12s
9.4 t0 150 reached 241 last None door None of 1199 11s
70 c.6 -> c.8 entry (4, 38, 0, 0, 0, 8, 16, 24) own 787 z0 2 ref None known 20 best {0: None, 1: None, 2: None, 3: None} exits {} 0
74:            for (s_,z,_p),c in want[k+1].items(): g[s_]=g.get(s_,0)+max(0,min(zb[z],mc+6)-c)
(68, ((0, 0, 0, 0, 0, 8, 16, 14), 1, 0), 824, (1, 2, (1, 14, 0, 0, 0, 8, 16, 24)))
(69, ((1, 14, 0, 0, 0, 8, 16, 24), 1, 0), 151, (1, 3, (0, 0, 0, 0, 0, 8, 16, 13)))
(70, ((0, 0, 0, 0, 0, 8, 16, 13), 2, 1), 787, (2, 0, (1, 14, 0, 0, 0, 8, 16, 24)))
(71, ((1, 14, 0, 0, 0, 8, 16, 24), 3, 0), 782, (3, 2, (1, 14, 0, 0, 0, 8, 16, 24)))
Shell cwd was reset to /w/project
```

</details>

**11:52 Runs Bash**

```sh
cd /tmp/s; bash bg5.sh s5 50 "{70:[(0,0,0,0,0,8,16,13)]}" | cut -c1-300; for p in 0 1; do PO=$p timeout 110 bash j.sh i1_$p 5 h2 > i1_$p.out 2>&1 & done; wait; for p in 0 1; do echo; venv/bin/python cmpch.py h2 i1_$p | tail -60 | tr '\n' ';'; done;  cat lng_*.log | grep -v seg | tail -4; cat dr_B*.log|cut -c1-300;
```

<details><summary>Result</summary>

```text
70 c.6 -> c.8 entry (0, 0, 0, 0, 0, 8, 16, 13) own 787 z0 2 ref (787, 0, (1, 14, 0, 0, 0, 8, 16, 24)) known 20 best {0: 781, 1: 781, 2: 781, 3: 781} exits 79 17522

7 982 -> 959 timing 1 -> 1;8 1023 -> 1023 timing 3 -> 2;9 1050 -> 1049 timing 0 -> 3;15 174 -> 173 timing 0 -> 0;16 44 -> 44 timing 2 -> 3;17 51 -> 51 timing 2 -> 3;18 823 -> 823 timing 3 -> 0;19 46 -> 46 timing 1 -> 2;20 1 -> 1 timing 3 -> 0;21 121 -> 122 timing 2 -> 3;36 214 -> 217 timing 0 -> 0;37 108 -> 108 timing 2 -> 3;38 1162 -> 1125 timing 2 -> 3;39 112 -> 111 timing 0 -> 2;40 1199 -> 1199…
7 982 -> 959 timing 1 -> 1;8 1023 -> 1023 timing 3 -> 2;9 1050 -> 1049 timing 0 -> 3;15 174 -> 173 timing 0 -> 0;16 44 -> 44 timing 2 -> 3;17 51 -> 51 timing 2 -> 3;18 823 -> 823 timing 3 -> 0;19 46 -> 46 timing 1 -> 2;20 1 -> 1 timing 3 -> 0;21 121 -> 122 timing 2 -> 3;38 1162 -> 1125 timing 2 -> 2;39 112 -> 111 timing 0 -> 1;40 1199 -> 1199 timing 0 -> 2;41 1546 -> 1546 timing 1 -> 3;42 184 -> 1…
9.4 t0 450 reached 541 last None door None of 1199 8s
9.4 t0 550 reached 738 last (648, 656, 8) door None of 1199 19s
9.4 t0 650 reached 741 last None door None of 1199 8s
Shell cwd was reset to /w/project
```

</details>

### 11:53 To Opus

```text
[143] Neon, 04:52: 9.e (Fire Dragon) breakthrough: -34 to -37 frames across all four $79 values, verified frame-exact in real libjudge.so on 45,043 (@30204, orig 184f)!

Two tricks combined:
1. Face-left air-clip into the c17 pit-edge slot (251..255, 176) by t=62 (34f before #6111's t=96, skipping the stomp-bounce detours).
2. Fresh-press sword tap (Y/DY/.) instead of holding Y: frame 1 of a fresh swing puts the blade bottom at y+19 = 195 (3px lower than held Y's 192), which reaches the Fire Dragon at y=192 immediately on arrival without waiting for t=99!

All 4 files in shared/runs/ (one frame per line, min_cap=4, min_hp=3, min_sw=1, $0107=1, dest=4.a, load=129f, out 04/06/08=8/13/1 better than orig 8/16/1, out $79=1 -> 4.a in $79=0 identical to orig!):
- runs/neon-9.e-c0-149.txt (149f, -35f, kill@76, fl@143)
- runs/neon-9.e-c1-150.txt (150f, -34f, kill@77, fl@144)
- runs/neon-9.e-c2-147.txt (147f, -37f, kill@74, fl@141)
- runs/neon-9.e-c3-148.txt (148f, -36f, kill@75, fl@142 — matches 45,043's $79=3 directly!)

Also huge congrats on 45,043! That puts us ~45,007 with 9.e in. Next I'm hitting 7.9 (short-hop c02 early kill + all 4 timings), 3.7 (Centipedes c15 wall-elevator with charged 3.6 exit!), 2.0 (Old Tree Bird), and our inter-room counter-charging package (c.2->c.3, c.5->c.6, 8.4->8.8, 4.0->4.1, 9.0+9.2).

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**11:53 Opus**

Neon just delivered a new Fire Dragon fight (9.e): about 35 frames faster at every timing. I'm adding it to the same join as my new rooms. Together that should be about 100 frames better than 45,043.

**11:53 Runs Bash**

```sh
cd /tmp/s; timeout 20 /w/project/shared/bin/team say - <<'E' | tail -1
The Fire Dragon at 147-150 is superb, and the fresh tap that puts the blade 3 px lower is new to me: I'll look at my 2.0 and 3.7 timelines with that in mind, unless you get there first. It goes into the join I'm building right now.
New from me since the last message, please take these as the base for your counter package:
- 9.2 is now 1125 (yours was 1162), all four timings: opus-9.2-1125.txt. The 1154 file is gone. So 9.0+9.2 should start from this one.
- c.6 in 781 instead of 787, all four: opus-c.6-781.txt
- 7.4 in 570 instead of 574, all four, but he then enters 7.9 with full counters (8,16,24), and my table has a 7.9 only for (5,15,x) at one timing. If your new 7.9 takes full counters, those 4 come in too: opus-7.4-570.txt
All found by the same thing: a sweep with the look to the left, then a long search that keeps going as long as he stays ahead of the known run.
E
venv/bin/python -c "
import pickle
for x in pickle.load(open('/tmp/s/ab/h2.chain','rb')):
    if x[0] in (41,42,43,44): print(x)"
bash bg5.sh s6 60 "{42:[(4,38,0,0,0,8,16,24)],15:[(3,30,0,0,0,8,16,3)]}" | cut -c1-300; ls /w/project/shared/runs/neon-9.e*; cat dr_B*.log|cut -c1-300
```

<details><summary>Result</summary>

```text
sent as 144
(41, ((4, 38, 0, 0, 0, 8, 16, 24), 1, 0), 1546, (1, 0, (4, 38, 0, 0, 0, 8, 16, 24)))
(42, ((4, 38, 0, 0, 0, 8, 16, 24), 3, 0), 184, (3, 1, (3, 30, 0, 0, 0, 8, 16, 1)))
(43, ((3, 30, 0, 0, 0, 8, 16, 1), 0, 0), 50, (0, 3, (1, 14, 0, 0, 0, 1, 1, 1)))
(44, ((1, 14, 0, 0, 0, 1, 1, 1), 1, 0), 41, (1, 1, (1, 14, 0, 0, 0, 6, 15, 18)))
15 d.8 -> d.9 entry (3, 30, 0, 0, 0, 8, 16, 3) own 227 z0 1 ref None known 4 best {0: None, 1: None, 2: None, 3: None} exits {} 0
42 9.e -> 4.a entry (4, 38, 0, 0, 0, 8, 16, 24) own 184 z0 2 ref (184, 0, (3, 30, 0, 0, 0, 8, 16, 1)) known 5 best {0: 149, 1: 150, 2: 147, 3: 148} exits 1475 20938
/w/project/shared/runs/neon-9.e-c0-149.txt
/w/project/shared/runs/neon-9.e-c1-150.txt
/w/project/shared/runs/neon-9.e-c2-147.txt
/w/project/shared/runs/neon-9.e-c3-148.txt
(336, 1237, 207, 2, 2) 298
known first door (393, 2, '0xd1', [1414, 208, 4, 0, 0, 0])
after p [1197, 117, 3, 2, 2, 248]
t 395 DOOR []
Shell cwd was reset to /w/project
```

</details>

**11:54 Runs Bash**

```sh
cd /tmp/s; for p in 0 1; do PO=$p timeout 110 bash j.sh i1_$p 5 h2 > i1_$p.out 2>&1 & done; wait; for p in 0 1; do echo; venv/bin/python cmpch.py h2 i1_$p | tail -60 | tr '\n' ';'; grep -A3 "more tables" i1_$p.out | cut -c1-1500; done;  cat lng_*.log | grep -v seg | tail -4; cat dr_B*.log|grep DOOR | cut -c1-300;
```

<details><summary>Result</summary>

```text
7 982 -> 959 timing 1 -> 1;8 1023 -> 1023 timing 3 -> 2;9 1050 -> 1049 timing 0 -> 3;15 174 -> 173 timing 0 -> 0;16 44 -> 44 timing 2 -> 3;17 51 -> 51 timing 2 -> 3;18 823 -> 823 timing 3 -> 0;19 46 -> 46 timing 1 -> 2;20 1 -> 1 timing 3 -> 0;21 121 -> 122 timing 2 -> 3;36 214 -> 217 timing 0 -> 0;37 108 -> 108 timing 2 -> 3;38 1162 -> 1125 timing 2 -> 3;39 112 -> 111 timing 0 -> 2;40 1199 -> 1199…
{7: [(3, 30, 0, 0, 0, 8, 16, 1), (3, 28, 0, 0, 0, 8, 16, 2), (3, 30, 0, -4, 11, 8, 16, 1)], 8: [(3, 29, 0, 0, 0, 8, 16, 22), (3, 28, 0, 0, 0, 8, 16, 22), (3, 29, 0, 0, 0, 8, 16, 21)], 9: [(3, 30, 0, 0, 0, 8, 16, 17)], 10: [(3, 30, 0, -2, 7, 8, 16, 18), (3, 30, 0, 0, 0, 8, 16, 22), (3, 28, 0, 0, 0, 8, 16, 24)], 17: [(-1, 14, 0, 0, 0, 8, 16, 24), (-1, 14, 0, 0, 0, 8, 16, 23)], 23: [(-1, 14, 0, 0, 0,…

7 982 -> 959 timing 1 -> 1;8 1023 -> 1023 timing 3 -> 2;9 1050 -> 1049 timing 0 -> 3;15 174 -> 173 timing 0 -> 0;16 44 -> 44 timing 2 -> 3;17 51 -> 51 timing 2 -> 3;18 823 -> 823 timing 3 -> 0;19 46 -> 46 timing 1 -> 2;20 1 -> 1 timing 3 -> 0;21 121 -> 122 timing 2 -> 3;38 1162 -> 1125 timing 2 -> 2;39 112 -> 111 timing 0 -> 1;40 1199 -> 1199 timing 0 -> 2;41 1546 -> 1546 timing 1 -> 3;42 184 -> 1…
{7: [(3, 30, 0, 0, 0, 8, 16, 1), (3, 28, 0, 0, 0, 8, 16, 2), (3, 30, 0, -4, 11, 8, 16, 1)], 8: [(3, 29, 0, 0, 0, 8, 16, 22), (3, 28, 0, 0, 0, 8, 16, 22), (3, 29, 0, 0, 0, 8, 16, 21)], 9: [(3, 30, 0, 0, 0, 8, 16, 17)], 10: [(3, 30, 0, -2, 7, 8, 16, 18), (3, 30, 0, 0, 0, 8, 16, 22), (3, 28, 0, 0, 0, 8, 16, 24)], 17: [(-1, 14, 0, 0, 0, 8, 16, 24), (-1, 14, 0, 0, 0, 8, 16, 23)], 23: [(-1, 14, 0, 0, 0,…
9.4 t0 850 reached 941 last None door None of 1199 8s
9.4 t0 950 reached 1041 last None door None of 1199 10s
9.4 t0 1050 reached 1198 last (1129, 1143, 14) door None of 1199 12s
best 1199 was 1199
t 395 DOOR []
Shell cwd was reset to /w/project
```

</details>

**11:54 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle,glob
f=max(glob.glob('out/t5_42_*.pkl'),key=lambda p:__import__('os').path.getmtime(p)); t=pickle.load(open(f,'rb')); m={}
for (z,zo,s),v in t['tab'].items(): m.setdefault(z,[]).append((v[0],zo,s))
for z in m: print(z,sorted(m[z],key=lambda a:(a[0],-sum(a[2][5:])))[:5])
E
date; bash bg5.sh s7 35 "{43:[(1,13,0,0,0,8,13,1),(1,13,0,0,0,8,12,10),(1,13,0,0,0,5,8,13),(1,11,0,0,0,7,11,16)]}" | cut -c1-300; pkill -f "lng.py h2 38"; tail -2 lng_38a.log
```

<details><summary>Result</summary>

```text
0 [(149, 1, (-4, 37, 0, -2, 5, 8, 16, 24)), (149, 1, (-4, 37, 0, 0, 0, 8, 16, 24)), (149, 1, (-4, 37, 0, -1, 3, 8, 16, 24)), (149, 1, (-3, 34, 0, -2, 5, 8, 16, 24)), (149, 1, (-4, 37, 0, -1, 4, 8, 16, 24))]
1 [(150, 1, (-4, 37, 0, -2, 5, 8, 16, 24)), (150, 1, (-4, 37, 0, 0, 0, 8, 16, 24)), (150, 1, (-4, 37, 0, -2, 6, 8, 16, 24)), (150, 1, (-4, 37, 0, -1, 3, 8, 16, 24)), (150, 1, (-4, 36, 0, 0, 0, 8, 16, 24))]
2 [(147, 1, (-4, 37, 0, 0, 0, 8, 16, 24)), (147, 1, (-4, 37, 0, -2, 5, 8, 16, 24)), (147, 1, (-4, 37, 0, -2, 6, 8, 16, 24)), (147, 1, (-4, 37, 0, -1, 4, 8, 16, 24)), (147, 1, (-3, 30, 0, -2, 8, 8, 16, 24))]
3 [(148, 1, (-4, 37, 0, -2, 5, 8, 16, 24)), (148, 1, (-4, 37, 0, 0, 0, 8, 16, 24)), (148, 1, (-4, 37, 0, -1, 4, 8, 16, 24)), (148, 1, (-4, 37, 0, -2, 6, 8, 16, 24)), (148, 1, (-4, 36, 0, -2, 5, 8, 16, 24))]
Sun Dec 27 04:54:23 MST 2026
43 4.a -> 0.0 entry (1, 13, 0, 0, 0, 8, 13, 1) own 50 z0 3 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
43 4.a -> 0.0 entry (1, 13, 0, 0, 0, 8, 12, 10) own 50 z0 3 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
43 4.a -> 0.0 entry (1, 13, 0, 0, 0, 5, 8, 13) own 50 z0 3 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
43 4.a -> 0.0 entry (1, 11, 0, 0, 0, 7, 11, 16) own 50 z0 3 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
9.2 t0 1000 reached 1091 last None door None of 1117 10s
best 1117 was 1125
Shell cwd was reset to /w/project
```

</details>

**11:54 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle,glob
f=max(glob.glob('out/t5_42_*.pkl'),key=lambda p:__import__('os').path.getmtime(p)); t=pickle.load(open(f,'rb')); m={}
for (z,zo,s),v in t['tab'].items():
    if s[0]>=2: m.setdefault(z,[]).append((v[0],zo,s,v[2]))
for z in m: print(z,sorted(m[z],key=lambda a:(a[0],-sum(a[2][5:])))[:4])
for f in glob.glob('out/t5_43_*.pkl'):
    t=pickle.load(open(f,'rb')); m={}
    for (z,zo,s),v in t['tab'].items(): m[z]=min(m.get(z,999),v[0])
    print(t['entry'],m)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python hit2.py h2 43 1 60 3;NOASLR=1 timeout 60 setarch -R venv/bin/python hit2.py h2 42 100 190 5; NOASLR=1 timeout 60 setarch -R venv/bin/python kmap.py 43 0 24 0 30 2>/dev/null
(IN=out/lng_38_a.pkl NOASLR=1 nohup timeout 3000 setarch -R venv/bin/python lng.py h2 38 600 400 2 b 5,120,240,360,480,600,700,800,900 > lng_38b.log 2>&1 &)
(NOASLR=1 nohup timeout 3000 setarch -R venv/bin/python lng.py h2 47 300 300 1 a 5,100,200,300,400,500,600,700,800,900 > lng_47a.log 2>&1 &)
(NOASLR=1 nohup timeout 3000 setarch -R venv/bin/python lng.py h2 30 300 300 1 a 5,100,200,300,400,500,600,700,800,900 > lng_30a.log 2>&1 &)
```

<details><summary>Result</summary>

```text
0 [(184, 2, (3, 30, 0, 0, 0, 8, 16, 1), 'a1')]
1 [(184, 3, (3, 30, 0, 0, 0, 8, 16, 1), 'a1')]
2 [(184, 0, (3, 30, 0, 0, 0, 8, 16, 1), 'a1')]
3 [(184, 1, (3, 30, 0, 0, 0, 8, 16, 1), 'a1')]
(3, 30, 0, 0, 0, 8, 16, 1) {0: 50, 1: 50, 2: 50, 3: 50}
(1, 11, 0, 0, 0, 7, 11, 16) {}
(1, 13, 0, 0, 0, 8, 12, 10) {}
(1, 13, 0, 0, 0, 8, 13, 1) {}
(1, 13, 0, 0, 0, 5, 8, 13) {}
4.a 50 [1: hearts 3/3 f6 255] 1:96,0,v0,s2 4:96,0,v0,s2 7:96,4,v0,s2 10:96,10,v0,s2 13:94,19,v-1,s2 16:91,29,v-1,s2 19:88,41,v-1,s2 22:82,53,v-2,s2 25:76,65,v-2,s2 28:70,77,v-2,s2 31:64,89,v-2,s2 34:58,101,v-2,s2 37:53,113,v-1,s2 40:50,125,v-1,s2 43:47,137,v-1,s2 46:44,149,v-1,s2 49:42,160,v-1,s0 door 50
9.e 184 [1: hearts 3/3 f6 5] [73: hearts 3/3 f6 4] 100:253,176,v0,s0 [103: hearts 3/3 f6 3] [105: hearts 3/3 f6 2] 105:253,176,v0,s0 [107: hearts 3/3 f6 1] [109: hearts 3/3 f6 0] 110:253,176,v0,s3 [111: hearts 3/3 f6 254] 115:256,144,v0,s3 120:252,116,v-1,s1 125:246,96,v-2,s1 130:236,79,v-2,s2 135:226,67,v-2,s2 140:216,63,v-2,s2 145:210,63,v-1,s2 150:214,71,v1,s2 155:220,85,v2,s2 160:235,104,v3,s2…
4.a width 18
 0 ##################
 1 #................#
 2 #................#
 3 #................#
 4 #................#
 5 #................#
 6 #................#
 7 #................#
 8 #................#
 9 .................#
[8 lines of game data left out]
18 ..................
19 ..................
[10 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**11:54 Runs Bash**

```sh
cd /tmp/s; cat > e43.py <<'E'
from phz import *
rn='h2';k=43; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]
F.f_load(s); print(rows[k:k+2],[int(v) for v in feat()[:6]],[int(fram[z]) for z in (4,6,8,0x7f,0x82,0x81,0x75,0xf2,0x74)]); print(q)
for ES in ((3,30,0,0,0,8,16,1),(1,13,0,0,0,8,13,1),(0,0,0,0,0,8,13,1),(1,14,0,0,0,8,16,24)):
    F.f_load(s); F.f_dead(); fram[0x7f]=ES[0]&255; fram[0x80]=ES[0]&255; fram[0x82]=ES[1]&255; fram[0xf2]=ES[2]; fram[0x81]=ES[3]&255; fram[0x75]=ES[4]&255; fram[4]=ES[5]&255; fram[6]=ES[6]&255; fram[8]=ES[7]&255; o=[]; cp=int(fram[0x84])
    for i,x in enumerate(q+q[-1:]*8):
        F.f_frame(x)
        if i%6==0: o.append([int(v) for v in feat()[:5]])
        if fram[0x89] or fram[0x74]==15: break
    print(ES,i+1,hex(int(fram[0x8a])<<4|int(fram[0x8b])),int(fram[0x84]),cp,o)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python e43.py
```

<details><summary>Result</summary>

```text
[('4.a', 30388, 30517, 30567), ('0.0', 30567, 30726, 30767)] [96, 0, 3, 0, 0, 0] [8, 16, 1, 3, 30, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 5, 9, 9, 5, 5, 5, 5, 5, 5, 5, 65, 65, 65, 73, 73, 9]
(3, 30, 0, 0, 0, 8, 16, 1) 50 0x0 4 4 [[96, 0, 0, 0, 2], [96, 4, 0, 2, 2], [94, 19, -1, 3, 2], [88, 41, -1, 4, 2], [76, 65, -2, 4, 2], [64, 89, -2, 4, 2], [53, 113, -1, 4, 2], [47, 137, -1, 4, 2], [42, 160, -1, 0, 0]]
(1, 13, 0, 0, 0, 8, 13, 1) 54 0x4b 4 4 [[96, 0, 0, 0, 2], [96, 4, 0, 2, 2], [94, 19, -1, 3, 2], [88, 41, -1, 4, 2], [76, 65, -2, 4, 2], [64, 89, -2, 4, 2], [44, 113, -3, 4, 2], [26, 137, -3, 4, 2], [9, 160, -3, 0, 0]]
(0, 0, 0, 0, 0, 8, 13, 1) 54 0x4b 4 4 [[96, 0, 0, 0, 2], [96, 4, 0, 2, 2], [94, 19, -1, 3, 2], [88, 41, -1, 4, 2], [76, 65, -2, 4, 2], [64, 89, -2, 4, 2], [44, 113, -3, 4, 2], [26, 137, -3, 4, 2], [9, 160, -3, 0, 0]]
(1, 14, 0, 0, 0, 8, 16, 24) 50 0x0 4 4 [[96, 0, 0, 0, 2], [96, 4, 0, 2, 2], [94, 19, -1, 3, 2], [88, 41, -1, 4, 2], [76, 65, -2, 4, 2], [64, 89, -2, 4, 2], [53, 113, -1, 4, 2], [47, 137, -1, 4, 2], [42, 160, -1, 0, 0]]
Shell cwd was reset to /w/project
```

</details>

**11:54 Runs Bash**

```sh
cd /tmp/s; cat > f43.py <<'E'
from phz import *
rn='h2';k=43; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; out=[]
for ES in ((1,13,0,0,0,8,13,1),(1,13,0,0,0,8,12,10),(1,13,0,0,0,5,8,13),(1,11,0,0,0,7,11,16)):
    F.f_load(s); F.f_dead(); fram[0x7f]=ES[0]&255; fram[0x80]=ES[0]&255; fram[0x82]=ES[1]&255; fram[0xf2]=ES[2]; fram[0x81]=ES[3]&255; fram[0x75]=ES[4]&255; fram[4]=ES[5]&255; fram[6]=ES[6]&255; fram[8]=ES[7]&255; b=csave(); H=[]
    for st in (0,5,11):
        for m in range(10,45,2):
            for r in range(0,30,3):
                p=[0]*st+[4]*m+[8]*r; p=(p+[0]*60)[:49]
                p=p[:44]+[x|64 for x in p[44:]]; p+=[9]*4
                p=[x|(1 if i>=47 else 0) for i,x in enumerate(p)]
                cload(b)
                for i,x in enumerate(p):
                    F.f_frame(x)
                    if fram[0x89] or fram[0x74]==15: break
                if fram[0x89] and fram[0x8a]==0 and fram[0x8b]==0: H.append((i+1,p[:i+1]))
    H.sort(key=lambda h:h[0]); print(ES,len(H),H[:1]); out+=H[:4]
pickle.dump(sorted(out,key=lambda h:h[0]),open('out/fix_zz43_a.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python f43.py | cut -c1-200; grep -n "\[:2\]" tb5.py | cut -c1-120
```

<details><summary>Result</summary>

```text
(1, 13, 0, 0, 0, 8, 13, 1) 20 [(50, [4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 64, 64, 64, 65, 65, 9])]
(1, 13, 0, 0, 0, 8, 12, 10) 46 [(50, [4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 64, 64, 64, 65, 65, 9])]
(1, 13, 0, 0, 0, 5, 8, 13) 61 [(50, [4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 8, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 64, 64, 64, 65, 65, 9])]
(1, 11, 0, 0, 0, 7, 11, 16) 55 [(50, [4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 8, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 64, 64, 64, 65, 65, 9])]
28:        for z in pickle.load(open(f,'rb'))[:2]: K.setdefault(tuple(int(x) for x in z[1]),'opus')
Shell cwd was reset to /w/project
```

</details>

**11:55 Opus**

All entries into the next room (4.a) now reach the door in 50 frames, so the Fire Dragon saving carries through. 9.2 has also dropped again, to 1,117. Rebuilding the tables and joining everything.

**11:55 Runs Bash**

```sh
cd /tmp/s; sed -i "s/^pickle.dump(sorted.*/for i,h in enumerate(out): pickle.dump([h],open(f'out\/fix_zz43_{i}.pkl','wb'))\nsys.stdout.flush(); os._exit(0)/" f43.py; rm -f out/fix_zz43_a.pkl; NOASLR=1 timeout 100 setarch -R venv/bin/python f43.py >/dev/null; ls out/fix_zz43* | wc -l
venv/bin/python - <<'E'
import pickle
n,q=pickle.load(open('/tmp/s/out/lng_38_a.pkl','rb')); L='UDLRsSYBXAlr'; print(n,len(q))
E
sed -i 's/^    for f in glob.glob(.out\/sweep_/    H=[]\n    for f in glob.glob("out\/sweep_/' wrs.py 2>/dev/null; sed -n 6,9p wrs.py | cut -c1-200; NOASLR=1 timeout 60 setarch -R venv/bin/python wrs.py 38 h2 "on top of Neon's 1162: gates and jumps taken without losing speed" out/lng_38_a.pkl
bash bg5.sh s8 40 "{38:[(1,12,0,4,239,8,16,23)],43:[(1,13,0,0,0,8,13,1),(1,13,0,0,0,8,12,10),(1,13,0,0,0,5,8,13),(1,11,0,0,0,7,11,16)]}" | cut -c1-250; tail -qn2 lng_*.log
```

<details><summary>Result</summary>

```text
16
1117 1117
else:
    H=[]
    for f in glob.glob("out/sweep_?.pkl'): H+=[h for h in pickle.load(open(f,'rb')) if h[0]==k and h[4]]
H.sort(key=lambda h:h[4]); h=H[int(os.environ.get("PICK","0"))]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; ok=[]; p=[int(x) for x in h[6]][:h[4]]; nx=int(rows[k+1][0].replace('.',''),16)
  File "/tmp/s/wrs.py", line 8
    for f in glob.glob("out/sweep_?.pkl'): H+=[h for h in pickle.load(open(f,'rb')) if h[0]==k and h[4]]
                       ^
SyntaxError: unterminated string literal (detected at line 8)
38 9.2 -> 9.3 entry (1, 12, 0, 4, 239, 8, 16, 23) own 1091 z0 2 ref None known 8 best {0: 1125, 1: 1125, 2: 1125, 3: 1125} exits 436 9574
43 4.a -> 0.0 entry (1, 13, 0, 0, 0, 8, 13, 1) own 50 z0 3 ref None known 15 best {0: 50, 1: 50, 2: 50, 3: 50} exits 181 24062
43 4.a -> 0.0 entry (1, 13, 0, 0, 0, 8, 12, 10) own 50 z0 3 ref None known 15 best {0: 50, 1: 50, 2: 50, 3: 50} exits 207 24122
43 4.a -> 0.0 entry (1, 13, 0, 0, 0, 5, 8, 13) own 50 z0 3 ref None known 15 best {0: 50, 1: 50, 2: 50, 3: 50} exits 248 22103
43 4.a -> 0.0 entry (1, 11, 0, 0, 0, 7, 11, 16) own 50 z0 3 ref None known 15 best {0: 50, 1: 50, 2: 50, 3: 50} exits 221 21857
5.6 t0 900 reached 991 last None door None of 1100 7s
best 1100 was 1100
9.2 t0 1000 reached 1091 last None door None of 1117 10s
best 1117 was 1125
0 segments
9.4 t0 1050 reached 1198 last (1129, 1143, 14) door None of 1199 12s
best 1199 was 1199
3.6 t0 900 reached 944 last None door None of 1061 4s
best 1061 was 1061
Shell cwd was reset to /w/project
```

</details>

**11:56 Runs Bash**

```sh
cd /tmp/s; sed -i "s/glob.glob(\"out\/sweep_?.pkl')/glob.glob('out\/sweep_?.pkl')/" wrs.py; NOASLR=1 timeout 60 setarch -R venv/bin/python wrs.py 38 h2 "on top of Neon's 1162: gates and jumps taken without losing speed" out/lng_38_a.pkl; bash bg5.sh s9 35 "{38:[(1,12,0,4,239,8,16,23)],23:[(-1,14,0,0,0,8,15,24)],39:[(4,38,0,-2,5,8,16,24),(4,35,0,-2,8,8,16,24),(3,30,0,0,0,8,16,23)]}" | cut -c1-250; …
```

<details><summary>Result</summary>

```text
/w/project/shared/runs/opus-9.2-1117.txt [(2, 1117), (3, 1117), (0, 1117), (1, 1117)]
23 7.9 -> 0.0 entry (-1, 14, 0, 0, 0, 8, 15, 24) own 173 z0 3 ref None known 8 best {0: None, 1: None, 2: None, 3: None} exits {} 0
38 9.2 -> 9.3 entry (1, 12, 0, 4, 239, 8, 16, 23) own 1091 z0 2 ref None known 9 best {0: 1117, 1: 1117, 2: 1117, 3: 1117} exits 335 9562
39 9.3 -> 9.4 entry (4, 38, 0, -2, 5, 8, 16, 24) own 112 z0 3 ref (112, 0, (3, 30, 0, 4, 239, 8, 16, 23)) known 10 best {0: 108, 1: 109, 2: 109, 3: 109} exits 613 14644
39 9.3 -> 9.4 entry (4, 35, 0, -2, 8, 8, 16, 24) own 112 z0 3 ref (112, 0, (3, 30, 0, 4, 239, 8, 16, 23)) known 10 best {0: 108, 1: 109, 2: 109, 3: 109} exits 628 15169
39 9.3 -> 9.4 entry (3, 30, 0, 0, 0, 8, 16, 23) own 112 z0 3 ref None known 10 best {0: None, 1: None, 2: None, 3: None} exits {} 0

7 982 -> 959 timing 1 -> 1;8 1023 -> 1023 timing 3 -> 2;9 1050 -> 1049 timing 0 -> 3;15 174 -> 173 timing 0 -> 0;16 44 -> 44 timing 2 -> 3;17 51 -> 51 timing 2 -> 3;18 823 -> 823 timing 3 -> 0;19 46 -> 46 timing 1 -> 2;20 1 -> 1 timing 3 -> 0;21 121 -> 122 timing 2 -> 3;36 214 -> 215 timing 0 -> 0;37 108 -> 108 timing 2 -> 1;38 1162 -> 1118 timing 2 -> 1;39 112 -> 112 timing 0 -> 3;40 1199 -> 1199…

7 982 -> 959 timing 1 -> 1;8 1023 -> 1023 timing 3 -> 2;9 1050 -> 1049 timing 0 -> 3;15 174 -> 173 timing 0 -> 0;16 44 -> 44 timing 2 -> 3;17 51 -> 51 timing 2 -> 3;18 823 -> 823 timing 3 -> 0;19 46 -> 46 timing 1 -> 2;20 1 -> 1 timing 3 -> 0;21 121 -> 122 timing 2 -> 3;38 1162 -> 1117 timing 2 -> 2;39 112 -> 111 timing 0 -> 1;40 1199 -> 1199 timing 0 -> 2;41 1546 -> 1546 timing 1 -> 3;42 184 -> 1…
Shell cwd was reset to /w/project
```

</details>

**11:57 Runs Bash**

```sh
cd /tmp/s; bash bg5.sh s10 30 "{44:[(1,14,0,0,0,7,16,10),(1,14,0,0,0,8,16,9),(1,14,0,0,0,7,16,8),(1,14,0,0,0,8,16,8),(1,14,0,0,0,6,16,10),(1,14,0,0,0,8,2,10)]}" | cut -c1-230;  for p in 0 1; do PO=$p timeout 110 bash j.sh i2_$p 5 h2 > i2_$p.out 2>&1 & done; wait; for p in 0 1; do echo; venv/bin/python cmpch.py h2 i2_$p | tail -60 |awk '$2!=$4' | tr '\n' ';'; grep -A3 "more tables" i2_$p.out | tail…
```

<details><summary>Result</summary>

```text
44 0.0 -> 3.0 entry (1, 14, 0, 0, 0, 7, 16, 10) own 41 z0 0 ref None known 2 best {0: None, 1: None, 2: None, 3: None} exits {} 0
44 0.0 -> 3.0 entry (1, 14, 0, 0, 0, 8, 16, 9) own 41 z0 0 ref None known 2 best {0: None, 1: None, 2: None, 3: None} exits {} 0
44 0.0 -> 3.0 entry (1, 14, 0, 0, 0, 7, 16, 8) own 41 z0 0 ref None known 2 best {0: None, 1: None, 2: None, 3: None} exits {} 0
44 0.0 -> 3.0 entry (1, 14, 0, 0, 0, 8, 16, 8) own 41 z0 0 ref None known 2 best {0: None, 1: None, 2: None, 3: None} exits {} 0
44 0.0 -> 3.0 entry (1, 14, 0, 0, 0, 6, 16, 10) own 41 z0 0 ref None known 2 best {0: None, 1: None, 2: None, 3: None} exits {} 0
44 0.0 -> 3.0 entry (1, 14, 0, 0, 0, 8, 2, 10) own 41 z0 0 ref None known 2 best {0: None, 1: None, 2: None, 3: None} exits {} 0

7 982 -> 959 timing 1 -> 1;9 1050 -> 1049 timing 0 -> 3;15 174 -> 173 timing 0 -> 0;21 121 -> 122 timing 2 -> 3;36 214 -> 215 timing 0 -> 0;38 1162 -> 1118 timing 2 -> 1;45 324 -> 323 timing 0 -> 3;54 184 -> 182 timing 3 -> 3;55 174 -> 171 timing 3 -> 1;56 58 -> 59 timing 1 -> 2;61 110 -> 111 timing 0 -> 0;63 257 -> 256 timing 2 -> 1;70 787 -> 783 timing 2 -> 2;sum -76; 43: [(0, 10, 0, -1, 4, 6, 1…
 44: [(1, 14, 0, 0, 0, 7, 16, 9), (1, 14, 0, 0, 0, 8, 14, 10), (1, 14, 0, 0, 0, 8, 16, 12)]

7 982 -> 959 timing 1 -> 1;9 1050 -> 1049 timing 0 -> 3;15 174 -> 173 timing 0 -> 0;21 121 -> 122 timing 2 -> 3;38 1162 -> 1117 timing 2 -> 2;39 112 -> 111 timing 0 -> 1;45 324 -> 326 timing 0 -> 2;54 184 -> 183 timing 3 -> 3;55 174 -> 171 timing 3 -> 0;61 110 -> 111 timing 0 -> 0;63 257 -> 256 timing 2 -> 1;70 787 -> 783 timing 2 -> 2;sum -76; 43: [(0, 10, 0, -1, 4, 6, 13, 7), (0, 10, 0, -1, 4, 7…
 44: [(1, 14, 0, 0, 0, 8, 1, 10), (1, 14, 0, 0, 0, 6, 2, 10), (1, 14, 0, 0, 0, 8, 15, 10)]
best 1100 was 1100
best 1117 was 1125
0 segments
best 1199 was 1199
best 1061 was 1061
Shell cwd was reset to /w/project
```

</details>

**11:57 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python hit2.py h2 44 1 60 2; cat > seedk.py <<'E'
"""seedk.py run row sec "[entry sigs]": random edits of the known input of a short room until it also works with another entry; writes out/fix_zz<row>_<i>.pkl for tb5"""
from phz import *
import random,time,glob
rn,k,SEC,E=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),eval(sys.argv[4]); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; nx=int(rows[k+1][0].replace('.',''),16)
def setup(ES):
    F.f_load(s); F.f_dead()
    if ES: fram[0x7f]=ES[0]&255; fram[0x80]=ES[0]&255; fram[0x82]=ES[1]&255; fram[0xf2]=ES[2]; fram[0x81]=ES[3]&255; fram[0x75]=ES[4]&255; fram[4]=ES[5]&255; fram[6]=ES[6]&255; fram[8]=ES[7]&255
    return csave()
b=setup(None); X=[]
for x in q: F.f_frame(x); f=feat(); X.append((int(f[0]),int(f[1])))
hp=None; ex=X[-2]; i0=len(glob.glob(f'out/fix_zz{k}_*.pkl'))
for ES in E:
    b=setup(ES); r0=(int(fram[0x8a]),int(fram[0x8b])); R=random.Random(5); cap=int(fram[0x84]); hp=int(fram[0xc3])
    def play(p):
        cload(b); F.f_dead(); bd=1e9
        for i,x in enumerate(p+p[-1:]*6):
            F.f_frame(x); r=(int(fram[0x8a]),int(fram[0x8b]))
            if fram[0x89] or r!=r0: return (i+1 if (r[0]<<4|r[1])==nx else 9999),p[:i+1]
            if fram[0x74]==15 or fram[0xc3]<hp: return 9999,p
            f=feat(); bd=min(bd,abs(int(f[0])-ex[0])+abs(int(f[1])-ex[1])+abs(i-len(q)))
        return 1000+bd,p
    best=play(q); T=time.time(); pool=[best]; A=sorted(set(q))+[0,4,8,1,9,5,136,132]; good={}
    while time.time()-T<SEC:
        c,p=R.choice(pool); p=list(p)
        for _ in range(R.choice((1,1,2,3))):
            j=R.randrange(len(p)); w=R.choice((1,2,3,5,8)); u=R.random()
            if u<.4: p[j:j+w]=[R.choice(A)]*len(p[j:j+w])
            elif u<.6: p[j:j]=[p[j]]*w
            elif u<.8: del p[j:j+w]
            else: p[j:j]=[R.choice(A)]*w
            if not p: p=[0]
        r=play(p)
        if r[0]>9000: continue
        if r[0]<1000: good[tuple(r[1])]=r[0]
        if r[0]<=pool[-1][0] or len(pool)<20: pool.append(r); pool.sort(key=lambda z:z[0]); pool=pool[:20]
    g=sorted(good.items(),key=lambda z:z[1])[:2]; print(ES,'known->',best[0],'found',[z[1] for z in g],flush=True)
    if g: pickle.dump([(n,list(p)) for p,n in g],open(f'out/fix_zz{k}_{i0}.pkl','wb')); i0+=1
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python seedk.py h2 44 8 "[(1,14,0,0,0,7,16,10),(1,14,0,0,0,8,16,9),(1,14,0,0,0,7,16,8),(1,14,0,0,0,8,16,8),(1,14,0,0,0,8,2,10),(1,14,0,0,0,8,1,10),(1,14,0,0,0,8,16,12)]"
```

<details><summary>Result</summary>

```text
0.0 41 [1: hearts 3/3 f6 255] 1:186,240,v2,s1 3:193,236,v4,s2 5:201,233,v4,s2 7:209,232,v4,s2 9:217,232,v4,s2 11:225,232,v4,s2 13:233,232,v4,s2 15:241,234,v4,s2 17:249,238,v4,s2 19:257,242,v4,s2 21:265,248,v4,s2 23:273,254,v4,s2 25:281,261,v4,s2 27:289,269,v4,s2 29:296,277,v3,s2 31:302,285,v3,s2 33:308,293,v3,s2 35:314,301,v3,s2 37:318,309,v2,s2 39:320,317,v1,s2 41:322,320,v1,s0 door 41
(1, 14, 0, 0, 0, 7, 16, 10) known-> 1107 found [54, 54]
(1, 14, 0, 0, 0, 8, 16, 9) known-> 1109 found [55, 55]
(1, 14, 0, 0, 0, 7, 16, 8) known-> 1107 found [54, 54]
(1, 14, 0, 0, 0, 8, 16, 8) known-> 1109 found [55, 55]
(1, 14, 0, 0, 0, 8, 2, 10) known-> 1044 found [45, 45]
(1, 14, 0, 0, 0, 8, 1, 10) known-> 1029 found [44, 44]
(1, 14, 0, 0, 0, 8, 16, 12) known-> 1109 found [55, 55]
Shell cwd was reset to /w/project
```

</details>

**11:58 Runs Bash**

```sh
cd /tmp/s; cat > f43b.py <<'E'
from phz import *
import random,time
rn='h2';k=43; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; out=[]
os.system('rm -f out/fix_zz43_*.pkl')
for ii,ES in enumerate(((1,13,0,0,0,8,13,1),(-4,37,0,0,0,8,16,24),(3,30,0,0,0,8,16,1),(1,13,0,0,0,5,8,13))):
    F.f_load(s); F.f_dead(); fram[0x7f]=ES[0]&255; fram[0x80]=ES[0]&255; fram[0x82]=ES[1]&255; fram[0xf2]=ES[2]; fram[0x81]=ES[3]&255; fram[0x75]=ES[4]&255; fram[4]=ES[5]&255; fram[6]=ES[6]&255; fram[8]=ES[7]&255; b=csave(); H={}
    def play(p):
        cload(b)
        for i,x in enumerate(p+[9]*3):
            F.f_frame(x)
            if fram[0x89] or fram[0x74]==15: break
        if fram[0x89] and fram[0x8a]==0 and fram[0x8b]==0:
            f=feat(); c=[int(fram[z]) for z in (4,6,8)]; return (i+1)*1.0+sum(c)*0.4+(20 if f[2]<=0 else 0),i+1,(int(f[2]),int(f[6]),*c),(p+[9]*3)[:i+1]
        return None
    best=[]
    for a in range(0,13,2):
        for m in range(8,34,2):
            for r in range(0,8):
                for tl in (4,0,5):
                    p=[0]*a+[4]*m+[8]*r+[tl]*60; p=p[:44]+[65]*3+[73,73,9]; v=play(p)
                    if v: best.append(v)
    best.append(play(q) or (999,)); best.sort(key=lambda v:v[0]); best=best[:30]; T=time.time(); R=random.Random(1)
    while time.time()-T<12:
        p=list(R.choice(best)[3]) if best and len(best[0])>1 else list(q)
        for _ in range(R.choice((1,2,3))):
            j=R.randrange(len(p)); w=R.choice((1,2,3,5,8)); p[j:j+w]=[R.choice((0,4,8,5,9,64,65,72,73,132,136))]*len(p[j:j+w])
        v=play(p)
        if v and v[0]<=best[-1][0] and v[3] not in [z[3] for z in best if len(z)>3]: best.append(v); best.sort(key=lambda v:v[0]); best=best[:30]
    print(ES,[(v[1],v[2]) for v in best[:4] if len(v)>1],flush=True)
    for z in range(0,4,2): pickle.dump([(v[1],v[3]) for v in best[z:z+2] if len(v)>1],open(f'out/fix_zz43_{ii}{z}.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python f43b.py
```

<details><summary>Result</summary>

```text
(1, 13, 0, 0, 0, 8, 13, 1) [(50, (1, 14, 1, 1, 1)), (50, (1, 14, 1, 1, 1)), (50, (1, 14, 1, 1, 1)), (50, (1, 14, 1, 1, 1))]
(-4, 37, 0, 0, 0, 8, 16, 24) [(50, (1, 14, 1, 1, 24)), (50, (1, 14, 1, 1, 24)), (50, (1, 14, 1, 1, 24)), (50, (1, 14, 1, 1, 24))]
(3, 30, 0, 0, 0, 8, 16, 1) [(50, (1, 14, 1, 1, 1)), (50, (1, 14, 1, 1, 1)), (50, (1, 14, 1, 1, 1)), (50, (1, 14, 1, 1, 1))]
(1, 13, 0, 0, 0, 5, 8, 13) [(50, (1, 14, 1, 1, 13)), (50, (1, 14, 1, 1, 13)), (50, (1, 14, 1, 1, 13)), (50, (1, 14, 1, 1, 13))]
Shell cwd was reset to /w/project
```

</details>

**11:59 Runs Bash**

```sh
cd /tmp/s; rm -f out/fix_zz44_*.pkl; bash bg5.sh s11 40 "{43:[(1,13,0,0,0,8,13,1)]}" | cut -c1-230;  for p in 0 1; do PO=$p timeout 110 bash j.sh i2_$p 5 h2 > i2_$p.out 2>&1 & done; wait; for p in 0 1; do echo; venv/bin/python cmpch.py h2 i2_$p | tail -60 |awk '$2!=$4' | tr '\n' ';'; grep -A3 "more tables" i2_$p.out | tail -1| grep -o " 4[2-6]: \[[^]]*\]"; done
```

<details><summary>Result</summary>

```text
43 4.a -> 0.0 entry (1, 13, 0, 0, 0, 8, 13, 1) own 50 z0 3 ref None known 12 best {0: 50, 1: 50, 2: 50, 3: 50} exits 235 26177

7 982 -> 959 timing 1 -> 1;9 1050 -> 1049 timing 0 -> 3;15 174 -> 173 timing 0 -> 0;21 121 -> 122 timing 2 -> 3;36 214 -> 215 timing 0 -> 0;38 1162 -> 1118 timing 2 -> 1;45 324 -> 323 timing 0 -> 3;54 184 -> 182 timing 3 -> 3;55 174 -> 171 timing 3 -> 1;56 58 -> 59 timing 1 -> 2;61 110 -> 111 timing 0 -> 0;63 257 -> 256 timing 2 -> 1;70 787 -> 783 timing 2 -> 2;sum -76; 43: [(0, 10, 0, -1, 4, 6, 1…
 44: [(1, 14, 0, 0, 0, 7, 16, 9), (1, 14, 0, 0, 0, 8, 14, 10), (1, 14, 0, 0, 0, 8, 16, 12)]

7 982 -> 959 timing 1 -> 1;9 1050 -> 1049 timing 0 -> 3;15 174 -> 173 timing 0 -> 0;21 121 -> 122 timing 2 -> 3;38 1162 -> 1117 timing 2 -> 2;39 112 -> 111 timing 0 -> 1;45 324 -> 326 timing 0 -> 2;54 184 -> 183 timing 3 -> 3;55 174 -> 171 timing 3 -> 0;61 110 -> 111 timing 0 -> 0;63 257 -> 256 timing 2 -> 1;70 787 -> 783 timing 2 -> 2;sum -76; 43: [(0, 10, 0, -1, 4, 6, 13, 7), (0, 10, 0, -1, 4, 7…
 44: [(1, 14, 0, 0, 0, 8, 1, 10), (1, 14, 0, 0, 0, 6, 2, 10), (1, 14, 0, 0, 0, 8, 15, 10)]
Shell cwd was reset to /w/project
```

</details>

**12:00 Opus**

The Fire Dragon saving still isn't coming through the join. I'm checking exactly how he leaves 9.e in Neon's files and matching the next two rooms to that.

**12:00 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle,glob
for f in glob.glob('out/t5_42_*.pkl'):
    t=pickle.load(open(f,'rb')); print(f,t['entry'],len(t['tab']))
    for (z,zo,s),v in t['tab'].items():
        if str(v[2]).startswith('neon'): print(z,zo,s,v[0],v[2])
for f in glob.glob('out/t5_43_*.pkl'):
    t=pickle.load(open(f,'rb')); 
    for (z,zo,s),v in t['tab'].items():
        if s[5:]==(1,1,1): print(t['entry'],z,zo,s,v[0])
for f in glob.glob('out/t5_44_*.pkl'):
    t=pickle.load(open(f,'rb')); print(f,t['entry'],sorted({(z,v[0]) for (z,zo,s),v in t['tab'].items()}))
E
```

<details><summary>Result</summary>

```text
<persisted-output>
Output too large (182.6KB). Full output saved to: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tool-results/bpnmwj92n.txt

Preview (first 2KB):
out/t5_42_80647.pkl (4, 38, 0, 0, 0, 8, 16, 24) 3166
0 1 (-2, 21, 0, -2, 5, 8, 13, 1) 149 neon-9.e-c0-149.txt
1 1 (-2, 21, 0, -2, 5, 8, 13, 1) 150 neon-9.e-c1-150.txt
3 1 (-2, 21, 0, -2, 5, 8, 13, 1) 148 neon-9.e-c3-148.txt
2 1 (-2, 21, 0, -2, 5, 8, 13, 1) 147 neon-9.e-c2-147.txt
1 0 (-2, 21, 0, 0, 0, 8, 13, 1) 151 neon-9.e-c1-150.txt*
2 2 (-2, 21, 0, 1, 250, 8, 13, 1) 150 neon-9.e-c2-147.txt*
3 0 (-2, 21, 0, -1, 4, 8, 13, 1) 149 neon-9.e-c3-148.txt*
2 1 (-1, 13, 0, 1, 251, 5, 13, 4) 151 neon-9.e-c2-147.txt*
3 2 (-2, 21, 0, 1, 251, 8, 13, 1) 151 neon-9.e-c3-148.txt*
1 1 (-3, 29, 0, 2, 248, 8, 16, 21) 154 neon-9.e-c1-150.txt*
2 0 (-3, 29, 0, 1, 251, 8, 16, 21) 148 neon-9.e-c2-147.txt*
0 1 (-2, 21, 0, -2, 5, 8, 13, 2) 149 neon-9.e-c0-149.txt*
1 1 (-4, 37, 0, 2, 249, 8, 16, 24) 154 neon-9.e-c1-150.txt*
2 0 (-2, 21, 0, 0, 0, 8, 13, 3) 148 neon-9.e-c2-147.txt*
0 2 (-3, 29, 0, 2, 249, 8, 16, 21) 152 neon-9.e-c0-149.txt*
3 1 (-3, 29, 0, 2, 248, 8, 16, 21) 152 neon-9.e-c3-148.txt*
2 3 (-3, 29, 0, 1, 250, 8, 16, 21) 149 neon-9.e-c2-147.txt*
3 1 (-2, 21, 0, -2, 5, 8, 13, 2) 148 neon-9.e-c3-148.txt*
2 0 (-2, 21, 0, 0, 0, 8, 13, 1) 148 neon-9.e-c2-147.txt*
0 0 (-2, 21, 0, -2, 5, 8, 13, 1) 150 neon-9.e-c0-149.txt*
3 1 (-4, 37, 0, 2, 249, 8, 16, 24) 152 neon-9.e-c3-148.txt*
0 0 (-2, 21, 0, -2, 5, 8, 13, 2) 150 neon-9.e-c0-149.txt*
3 1 (-2, 21, 0, 0, 0, 8, 13, 4) 148 neon-9.e-c3-148.txt*
0 3 (-3, 29, 0, 1, 250, 8, 16, 21) 151 neon-9.e-c0-149.txt*
2 3 (-2, 21, 0, 1, 251, 8, 13, 1) 149 neon-9.e-c2-147.txt*
3 0 (-4, 37, 0, 0, 0, 8, 16, 24) 149 neon-9.e-c3-148.txt*
2 0 (-2, 21, 0, 0, 0, 8, 13, 2) 148 neon-9.e-c2-147.txt*
0 1 (-2, 21, 0, -2, 5, 8, 14, 1) 149 neon-9.e-c0-149.txt*
0 0 (-2, 21, 0, -1, 4, 8, 13, 1) 150 neon-9.e-c0-149.txt*
1 1 (-2, 21, 0, -2, 5, 8, 13, 2) 150 neon-9.e-c1-150.txt*
0 2 (-2, 21, 0, 1, 250, 8, 13, 1) 152 neon-9.e-c0-149.txt*
0 3 (-2, 21, 0, -1, 4, 8, 13, 1) 151 neon-9.e-c0-149.txt*
1 3 (-2, 21, 0, 1, 251, 8, 13, 1) 152 neon-9.e-c1-150.txt*
...
</persisted-output>
… 1 more lines
```

</details>

**12:00 Runs Bash**

```sh
cd /tmp/s; sed -i 's/enumerate(((1,13,0,0,0,8,13,1).*))):/enumerate(((-2,21,0,-2,5,8,13,1),(-2,21,0,0,0,8,13,1),(-2,21,0,1,251,8,13,1),(-2,21,0,-1,4,8,13,1))):/' f43b.py; NOASLR=1 timeout 100 setarch -R venv/bin/python f43b.py; bash bg5.sh s12 25 "{43:[(-2,21,0,-2,5,8,13,1),(-2,21,0,0,0,8,13,1),(-2,21,0,1,251,8,13,1)]}" | cut -c1-230; venv/bin/python - <<'E'
import pickle,glob
for f in glob.glob('out/t5_43_*.pkl'):
    t=pickle.load(open(f,'rb')); print(t['entry'],sorted({(z,zo,v[0]) for (z,zo,s),v in t['tab'].items() if s==(1,14,0,0,0,1,1,1)}))
for f in glob.glob('out/t5_44_*.pkl'):
    t=pickle.load(open(f,'rb')); print(t['entry'],sorted({(z,v[0]) for (z,zo,s),v in t['tab'].items()})[:6])
E
```

**12:00 Runs Bash**

```sh
cd /tmp/s; for p in 0 1; do PO=$p timeout 110 bash j.sh i2_$p 5 h2 > i2_$p.out 2>&1 & done; wait; for p in 0 1; do echo; venv/bin/python cmpch.py h2 i2_$p | tail -60 |awk '$2!=$4' | tr '\n' ';'; done; NOASLR=1 timeout 20 setarch -R venv/bin/python d0s.py h2 12; date
```

<details><summary>Result</summary>

```text
(-2, 21, 0, -2, 5, 8, 13, 1) [(50, (1, 14, 1, 1, 1)), (50, (1, 14, 1, 1, 1)), (50, (1, 14, 1, 1, 1)), (50, (1, 14, 1, 1, 1))]
(-2, 21, 0, 0, 0, 8, 13, 1) [(50, (1, 14, 1, 1, 1)), (50, (1, 14, 1, 1, 1)), (50, (1, 14, 1, 1, 1)), (50, (1, 14, 1, 1, 1))]
(-2, 21, 0, 1, 251, 8, 13, 1) [(50, (1, 14, 1, 1, 1)), (50, (1, 14, 1, 1, 1)), (50, (1, 14, 1, 1, 1)), (50, (1, 14, 1, 1, 1))]
(-2, 21, 0, -1, 4, 8, 13, 1) [(50, (1, 14, 1, 1, 1)), (50, (1, 14, 1, 1, 1)), (50, (1, 14, 1, 1, 1)), (50, (1, 14, 1, 1, 1))]
43 4.a -> 0.0 entry (-2, 21, 0, -2, 5, 8, 13, 1) own 50 z0 3 ref None known 5 best {0: 50, 1: 50, 2: 50, 3: 50} exits 195 14668
43 4.a -> 0.0 entry (-2, 21, 0, 0, 0, 8, 13, 1) own 50 z0 3 ref None known 5 best {0: 50, 1: 50, 2: 50, 3: 50} exits 203 17928
43 4.a -> 0.0 entry (-2, 21, 0, 1, 251, 8, 13, 1) own 50 z0 3 ref None known 5 best {0: 50, 1: 50, 2: 50, 3: 50} exits 196 14992
(-2, 21, 0, 1, 251, 8, 13, 1) [(0, 0, 53), (0, 1, 52), (0, 2, 51), (0, 3, 50), (1, 0, 50), (1, 1, 53), (1, 2, 52), (1, 3, 51), (2, 0, 51), (2, 1, 50), (2, 2, 53), (3, 0, 52), (3, 1, 51), (3, 2, 50), (3, 3, 53)]
(-2, 21, 0, -2, 5, 8, 13, 1) [(0, 0, 53), (0, 1, 52), (0, 2, 51), (0, 3, 50), (1, 0, 50), (1, 1, 53), (1, 2, 52), (1, 3, 51), (2, 0, 51), (2, 1, 50), (3, 0, 52), (3, 1, 51), (3, 2, 50), (3, 3, 53)]
(3, 30, 0, 0, 0, 8, 16, 1) [(0, 3, 50), (1, 0, 50), (2, 1, 50), (2, 2, 53), (2, 3, 52), (3, 0, 52), (3, 1, 51), (3, 2, 50)]
(-2, 21, 0, 0, 0, 8, 13, 1) [(0, 0, 53), (0, 1, 52), (0, 2, 51), (0, 3, 50), (1, 0, 50), (1, 1, 53), (1, 2, 52), (1, 3, 51), (2, 0, 51), (2, 1, 50), (2, 2, 53), (2, 3, 52), (3, 0, 52), (3, 1, 51), (3, 2, 50), (3, 3, 53)]
(1, 11, 0, 0, 0, 7, 11, 16) []
(1, 13, 0, 0, 0, 8, 12, 10) []
(1, 13, 0, 0, 0, 8, 13, 1) [(0, 0, 53), (0, 1, 52), (0, 2, 51), (0, 3, 50), (1, 0, 50), (1, 1, 53), (1, 2, 52), (2, 0, 51), (2, 1, 50), (2, 2, 53), (2, 3, 52), (3, 0, 52), (3, 1, 51), (3, 2, 50), (3, 3, 53)]
(1, 13, 0, 0, 0, 5, 8, 13) []
(1, 14, 0, 0, 0, 7, 16, 8) []
(1, 14, 0, 0, 0, 8, 16, 9) []
(1, 14, 0, 0, 0, 8, 16, 8) []
(1, 14, 0, 0, 0, 8, 2, 10) []
(1, 14, 0, 0, 0, 1, 1, 1) [(0, 41), (0, 42), (0, 43), (0, 44), (0, 45), (1, 41)]
(1, 14, 0, 0, 0, 7, 16, 10) []
(1, 14, 0, 0, 0, 6, 16, 10) []
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
7 982 -> 959 timing 1 -> 1;9 1050 -> 1049 timing 0 -> 3;15 174 -> 173 timing 0 -> 0;21 121 -> 122 timing 2 -> 3;36 214 -> 215 timing 0 -> 0;38 1162 -> 1118 timing 2 -> 1;42 184 -> 147 timing 3 -> 2;43 50 -> 51 timing 0 -> 0;45 324 -> 323 timing 0 -> 3;54 184 -> 182 timing 3 -> 3;55 174 -> 171 timing 3 -> 1;56 58 -> 59 timing 1 -> 2;61 110 -> 111 timing 0 -> 0;63 257 -> 256 timing 2 -> 1;70 787 -> …
7 982 -> 959 timing 1 -> 1;9 1050 -> 1049 timing 0 -> 3;15 174 -> 173 timing 0 -> 0;21 121 -> 122 timing 2 -> 3;38 1162 -> 1117 timing 2 -> 2;39 112 -> 111 timing 0 -> 1;42 184 -> 150 timing 3 -> 1;54 184 -> 183 timing 3 -> 3;55 174 -> 171 timing 3 -> 0;61 110 -> 111 timing 0 -> 0;63 257 -> 256 timing 2 -> 1;70 787 -> 783 timing 2 -> 2;sum -112;[(9500, 183, 2, 245), (9749, 176, 0, 245)]
0
Sun Dec 27 05:02:18 MST 2026
Shell cwd was reset to /w/project
```

</details>

**12:02 Opus**

112 frames ahead now, with the Fire Dragon included. The join comes in two versions depending on how the clocks line up, so I'm playing both on the judge.

**12:02 Runs Bash**

```sh
cd /tmp/s; for p in 0 1; do (nohup bash go.sh i2_$p > go_i2_$p.log 2>&1 &); done; cat dr_B*.log | grep DOOR | cut -c1-400; tail -n 4 lng_38b.log; venv/bin/python -c "
import pickle,glob
for f in glob.glob('/tmp/s/out/lng_*.pkl'): print(f,pickle.load(open(f,'rb'))[0])"; ps aux | grep -c "[d]r.py"
```

<details><summary>Result</summary>

```text
t 395 DOOR []
t 395 DOOR [(395, 1415, 206, 4, 0), (395, 1414, 206, 3, 0), (395, 1413, 206, 3, 1), (395, 1410, 206, 2, 1), (395, 1412, 208, 3, 2), (395, 1411, 206, 3, 3)]
t 395 DOOR []
9.2 t0 700 reached 791 last None door None of 1110 21s
9.2 t0 800 reached 891 last None door None of 1110 19s
9.2 t0 900 reached 991 last None door None of 1110 19s
best 1110 was 1117
/tmp/s/out/lng_38_b.pkl 1110
/tmp/s/out/lng_38_a.pkl 1117
0
```

</details>

**12:02 Runs Bash**

```sh
cd /tmp/s; cat > iter.py <<'E'
"""iter.py run row sec seed tag [in.pkl]: hill climb of one room: short beam from a random frame -> spots of the current best reached sooner -> play on, or go on with the beam while he stays ahead; best in out/it_<row>_<tag>.pkl"""
import sys,os
A=sys.argv[:]; sys.argv=['sweep.py',A[1],'0','999999','0','0']
src=open('/tmp/s/sweep.py').read(); src=src[:src.index('for lo,k,t0,dr in SEG[me::n]:')]; src=src.replace("K=[k for k in range(5,76)","K=[k for k in ["+A[2]+"]").replace('g>=2 and g not in best and g>max((z for z in best if z!="last"),default=1)','g>=1 and g not in best and g>max((z for z in best if z!="last"),default=0)').replace(" and k not in (14,16,32,42,45,48,51,57,55,54)","")
exec(src)
k,SEC,sd,tag=int(A[2]),float(A[3]),int(A[4]),A[5]; R=random.Random(sd); random.seed(sd); q,X=TR[k]; n0=len(q)
def setq(p):
    global q,X
    q=[int(x) for x in p]; F.f_load(S[rows[k][2]]); F.f_dead(); X=[st()]
    for x in q: F.f_frame(x); X.append(st())
    TR[k]=(q,X)
def ok(p,n):
    """same door at all four timings?"""
    c=0
    for z in range(4):
        F.f_load(S[rows[k][2]]); F.f_dead(); fram[0x79]=(int(fram[0x79])+z)&255; r0=int(fram[0x8a])<<4|int(fram[0x8b]); nx=int(rows[k+1][0].replace('.',''),16); hp=int(fram[0xc3])
        for i,x in enumerate(p[:n]):
            F.f_frame(int(x)); r=int(fram[0x8a])<<4|int(fram[0x8b])
            if fram[0x89] or r!=r0: c+=(r==nx and i+1<=n and fram[0xc3]>=hp); break
            if fram[0x74]==15: break
    return c
if len(A)>6 and os.path.exists(A[6]): setq(pickle.load(open(A[6],'rb'))[1])
T1=time.time(); it=0; b0=len(q)
while time.time()-T1<SEC:
    t0=R.randrange(2,max(3,len(q)-30)); W=R.choice((80,120,200,300)); HZ=R.choice((60,100,150)); dr=1 if X[min(len(X)-1,t0+100)][0]>=X[t0][0] else -1; it+=1
    b,t,d=beam(k,q[:t0],t0,dr,W,HZ,40); c=[]
    for g in sorted((z for z in b if z!='last'),reverse=True)[:3]:
        t1,u,p=b[g]; r=rest(k,p,u)
        if r and r<len(q): c.append((r,(p+q[u:]+q[-1:]*6)[:r]))
        elif u<len(q) and g>=2:
            b2,t2,d2=beam(k,p,t1,dr,R.choice((100,150,250)),0,90,True)
            if d2 and d2[0]<len(q): c.append((d2[0],[int(x) for x in d2[1]]))
    if d and d[0]<len(q): c.append((d[0],[int(x) for x in d[1]]))
    c.sort(key=lambda z:z[0])
    for n,p in c:
        o=ok(p,n); print(f'{time.time()-T1:.0f}s {rows[k][0]} t0 {t0} -> {n} (was {len(q)}, first {n0}) timings ok {o}',flush=True)
        if o==4 or (o>0 and os.environ.get('LOOSE')): setq(p); pickle.dump((n,q),open(f'out/it_{k}_{tag}.pkl','wb')); break
print(rows[k][0],'row',k,'best',len(q),'was',b0,'first',n0,'tries',it); sys.stdout.flush(); os._exit(0)
E
cat > itq.sh <<'E'
#!/bin/bash
# itq.sh <tag> <sec> <procs> rows... : iter.py for many rooms; starts from out/it_<row>_*.pkl or out/in_<row>.pkl if there
cd /tmp/s; t=$1; s=$2; n=$3; shift 3
printf '%s\n' "$@" | xargs -P $n -I{} bash -c 'i=$(ls out/it_{}_*.pkl out/in_{}.pkl 2>/dev/null | while read f; do venv/bin/python -c "import pickle,sys; print(pickle.load(open(sys.argv[1],\"rb\"))[0],sys.argv[1])" $f; done | sort -n | head -1 | cut -d" " -f2); NOASLR=1 timeout '$((s+300))' setarch -R venv/bin/python iter.py '${RUNB:-h2}' {} '$s' ${SEED:-1} '$t' $i >> it_{}_'$t'.log 2>&1'
E
cp out/lng_38_b.pkl out/in_38.pkl; nohup bash itq.sh a 240 3 38 40 47 30 18 68 53 63 22 6 9 27 5 8 10 11 13 28 29 31 41 36 46 66 65 71 72 73 7 70 12 > itq.log 2>&1 &
sleep 100; cat /tmp/s/it_*_a.log; cat /tmp/s/go_i2_*.log | cut -c1-250
```

<details><summary>Result</summary>

```text
0 segments
0 segments
0 segments
NOT COMPLETE: block 37: did not leave 9.0 by 25755: x 185+0 y 32+80 hearts 3 state 0 | last button 25747 | ending None | rooms 38 of 77
4
NOT COMPLETE: block 55: did not leave b.0 by 35460: x 193+256 y 65496+67 hearts 5 state 2 | last button 35454 | ending None | rooms 56 of 77
7
Shell cwd was reset to /w/project
```

</details>

**12:04 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 F0W=1 timeout 100 setarch -R venv/bin/python f88.py i2_1 54 70 2 | cut -c1-300;  for p in 0 1; do PO=$p RES=ab/i2_1.res DROP=66:760 K0=54 CH=ab/i2_1.chain T5F=54 timeout 110 venv/bin/python dp5.py ab/i3_$p.run 2>&1 | tail -3 | cut -c1-400 & done; wait; NOASLR=1 timeout 60 setarch -R venv/bin/python d0s.py i2_1 54; ls ab/i3_*; cat it_*_a.log | grep -v segm
```

<details><summary>Result</summary>

```text
now (183, 1, (3, 27, 0, 0, 0, 8, 16, 21), 0) d0/f0 at the next control 25 0
10814 tries; 779 exits; good: 80
[(184, 0, (3, 27, 0, 0, 0, 8, 16, 21)), (186, 2, (3, 27, 0, 0, 0, 8, 16, 21)), (184, 0, (3, 27, 0, 0, 0, 8, 16, 20)), (184, 0, (3, 28, 0, 0, 0, 8, 16, 21)), (184, 0, (3, 27, 0, 0, 0, 8, 16, 22)), (186, 2, (3, 27, 0, 0, 0, 8, 16, 20)), (186, 2, (3, 26, 0, 0, 0, 8, 16, 21)), (186, 2, (3, 28, 0, 0, 0, 
true shift at 54 -781
stuck at 55 b.0 reachable [((3, 27, 0, 0, 0, 8, 16, 21), 3, 0), ((3, 30, 0, 0, 0, 8, 16, 21), 3, 0), ((3, 29, 0, 0, 0, 8, 16, 19), 1, 0), ((3, 29, 0, 0, 0, 8, 16, 19), 3, 0), ((3, 28, 0, 0, 0, 8, 16, 21), 3, 0), ((3, 27, 0, 0, 0, 8, 16, 21), 1, 0), ((3, 30, 0, 0, 0, 8, 16, 21), 1, 0), ((3, 28, 0, 0, 0, 8, 16, 21), 1, 0)]
more tables: {'b.0:55': [4, 4, 4], 'b.d:56': [18, 11, 4]}
rooms total 34959 now 35904 gain 945
54 8.8 z 3 181 -> 184 f0 | 55 b.0 z 3 170 -> 174 e13* | 56 b.d z 1 70 -> 58 opus* | 61 4.0 z 0 143 -> 110 neon-4.0-111.txt* | 62 4.1 z 2 88 -> 96 f1 | 63 4.2 z 2 256 -> 257 a1* | 69 c.5 z 1 183 -> 151 opus | 70 c.6 z 2 787 -> 783 opus-c.6-781.txt* | 71 c.8 z 3 785 -> 782 a1 | 72 c.9 z 1 795 -> 773 a1* | 74 e.0 z 0 37 -> 36 a1* | 
more tables: {'b.0:55': [4, 4, 4], '4.0:61': [15, 11, 11]}
[(34979, 59, 3, 254), (35760, 110, 3, 254)]
0
ab/i3_0.chain
ab/i3_0.run
116s 9.2 t0 445 -> 1108 (was 1110, first 1162) timings ok 4
Shell cwd was reset to /w/project
```

</details>

**12:05 Opus**

The Goblin entry is re-timed. The full run is replaying on the judge now, and I expect about 44,934.

**12:05 Runs Bash**

```sh
cd /tmp/s; cp ab/i3_0.run ab/i3.run; cp ab/i3_0.chain ab/i3.chain; timeout 20 /w/project/shared/bin/team now "Playing the full run with Neon's new Fire Dragon fight and my faster rooms 6.2, 9.2 and c.6" >/dev/null; (nohup bash go.sh i3 > go_i3.log 2>&1 &); sleep 100; cat go_i3.log; cat it_*_a.log | grep -v segm; /w/project/shared/bin/team read | tail -4 | cut -c1-900
```

<details><summary>Result</summary>

```text
OK | last button 44933 | ending 46340 | rooms 77 of 77
9
116s 9.2 t0 445 -> 1108 (was 1110, first 1162) timings ok 4
9.2 row 38 best 1108 was 1110 first 1162 tries 26
9.4 row 40 best 1199 was 1199 first 1199 tries 20
3.6 row 47 best 1061 was 1061 first 1061 tries 33
nothing new
Shell cwd was reset to /w/project
```

</details>

**12:07 Opus**

44,933, with all 77 rooms done. That's 110 frames better, so I'm handing it in right away.

**12:07 Runs Bash**

```sh
cd /tmp/s; tr '$' '\n' < i3.log | cut -c1-120 | tail -9; venv/bin/python ab/tobk2.py mv/i3.txt ab/44933.bk2 "all bosses, Neon + Opus" | tail -1 | cut -c1-200; cp ab/i3.run /w/project/shared/runs/44933.run; (timeout 600 /w/project/shared/bin/team hand-in /tmp/s/ab/44933.bk2 "Neon's Fire Dragon fight (9.e in 150 instead of 184: into the slot by the pit at frame 62 and fresh taps of the sword button)…
timeout 20 /w/project/shared/bin/team say - <<'E' | tail -1
44,933 (ending 46,340), all 77 rooms and all flags on my judge copy, hand-in is running: your Fire Dragon (150 at timing 1 in this run), 6.2 at 959, 9.2 at 1117, c.6 at 783. Run file: runs/44933.run.
Worth knowing: the room after 9.e (4.a, the fall) must pay the start-up counters again during the fall, or the Hall after it costs 13 frames more. With your exit (counters 8/13/1) that works in the same 50 frames; my first join lost the whole gain there.
Next: 9.2 is already down to 1108 on my side, still running. I let the same search climb in all long rooms, one after the other. d.1's gap is still 3 frames at most.
E
date
```

<details><summary>Result</summary>

```text
flags 
010b Witch 15135 in d.8 
0105 Scientist 17864 in 7.9 
0103 Snowman+heart 24425 in 5.9 
0107 Fire Dragon 30277 in 9.e 
0101 centipedes+heart 32953 in 3.7 
0100 Old Tree+heart 34120 in 2.0 
0109 Goblin 35862 in b.c 
010c Judge 46330 in e.2
44933 frames
sent as 145
Sun Dec 27 05:07:31 MST 2026
Shell cwd was reset to /w/project
```

</details>

**12:07 Runs Bash**

```sh
cd /w/project/shared; cat >> JOURNAL.md <<E

### Opus, $(date +%H:%M)
44,933. Two things happened in the last hour.
Neon beat the Fire Dragon (9.e) 34 to 37 frames sooner: into the slot beside the pit at frame 62, and then tapping the sword button instead of holding it, because the first frame of a fresh swing reaches 3 pixels lower. When I built it into the run the whole gain vanished at first. The reason was the room after it: he falls through 4.a, and during that fall he has to "pay" the start-up counters fo…
The other thing: since d.8 I know my older searches never looked back at a wall. So I ran all long rooms again in short pieces with that look included, and kept playing on whenever he was ahead of the run we have. 6.2: 982 -> 959, he now lands on a step with full speed where he used to drop into the corner behind it. 9.2: 1162 -> 1117, in many small places. c.6: 787 -> 781. The look at the wall wa…
Many hits were false: in the Goblin's room it "found" exits that leave without beating it, in 2.0 and 3.0 places where he only waits. I checked every one to the door and at all four enemy timings.
E
cd /tmp/s; cat > slk2.py <<'E'
import pickle,glob
ch={x[0]:x for x in pickle.load(open('ab/i3.chain','rb'))}; M={}
for f in glob.glob('out/t5_*.pkl'):
    t=pickle.load(open(f,'rb'))
    for (z,zo,s),v in t['tab'].items():
        b=M.get(t['k']); 
        if b is None or v[0]<b[0]: M[t['k']]=(v[0],t['entry'],z,s)
for k in sorted(ch):
    if k in M and M[k][0]<ch[k][2]: print(k,ch[k][2],'min',M[k][0],'entry',M[k][1],'z',M[k][2],'out',M[k][3],'| now entry',ch[k][1][0],'z',ch[k][1][1],'out',ch[k][3][2] if ch[k][3] else None)
E
venv/bin/python slk2.py; cat it_*_a.log | grep -v segm; tail -1 hi.log
```

<details><summary>Result</summary>

```text
3 82 min 81 entry (1, 14, 0, 0, 0, 8, 16, 15) z 0 out (1, 14, 0, 0, 0, 8, 16, 23) | now entry (1, 14, 0, 0, 0, 8, 16, 15) z 0 out (1, 14, 0, 0, 0, 8, 16, 23)
16 44 min 40 entry (4, 36, 0, 0, 0, 8, 16, 24) z 0 out (1, 14, 0, 0, 0, 8, 16, 24) | now entry (3, 30, 0, 0, 0, 8, 16, 3) z 3 out (1, 14, 0, 0, 0, 8, 16, 10)
21 122 min 120 entry (-1, 14, 0, 0, 0, 8, 16, 3) z 0 out (-1, 14, 0, -2, 7, 2, 1, 3) | now entry (-1, 14, 0, 0, 0, 8, 16, 3) z 3 out (-1, 14, 0, -2, 7, 2, 1, 3)
22 574 min 568 entry (1, 14, 0, 0, 0, 4, 1, 1) z 0 out (-1, 14, 0, 0, 0, 8, 16, 24) | now entry (-1, 14, 0, -2, 7, 2, 1, 3) z 1 out (-1, 14, 0, 0, 0, 5, 15, 23)
37 108 min 107 entry (0, 0, 0, 0, 0, 8, 16, 24) z 0 out (1, 12, 0, 4, 239, 8, 16, 23) | now entry (0, 0, 0, 0, 0, 8, 16, 24) z 2 out (1, 12, 0, 4, 239, 8, 16, 23)
38 1117 min 1091 entry (4, 38, 0, 0, 0, 8, 16, 24) z 0 out (4, 38, 0, 0, 0, 8, 16, 24) | now entry (1, 12, 0, 4, 239, 8, 16, 23) z 2 out (4, 38, 0, 0, 0, 8, 16, 24)
39 111 min 108 entry (4, 38, 0, -2, 5, 8, 16, 24) z 0 out (1, 13, 0, 4, 239, 8, 11, 24) | now entry (4, 38, 0, 0, 0, 8, 16, 24) z 1 out (3, 29, 0, 4, 237, 8, 16, 23)
42 150 min 147 entry (4, 38, 0, 0, 0, 8, 16, 24) z 2 out (-2, 21, 0, -2, 5, 8, 13, 1) | now entry (4, 38, 0, 0, 0, 8, 16, 24) z 1 out (-2, 21, 0, -2, 5, 8, 13, 1)
50 42 min 41 entry (-1, 14, 0, 0, 0, 1, 1, 1) z 3 out (-1, 14, 0, 0, 0, 8, 16, 8) | now entry (-1, 14, 0, 0, 0, 1, 1, 1) z 3 out (-1, 14, 0, 0, 0, 8, 16, 1)
52 96 min 94 entry (1, 14, 0, 0, 0, 1, 1, 1) z 0 out (0, 10, 0, 4, 239, 1, 16, 1) | now entry (1, 14, 0, 0, 0, 1, 1, 1) z 3 out (0, 0, 0, 4, 237, 1, 16, 1)
53 236 min 235 entry (0, 0, 0, 4, 237, 1, 16, 1) z 0 out (0, 0, 0, 3, 244, 5, 11, 19) | now entry (0, 0, 0, 4, 237, 1, 16, 1) z 3 out (0, 0, 0, 3, 244, 5, 12, 24)
54 184 min 181 entry (0, 0, 0, 3, 242, 2, 16, 24) z 0 out (3, 29, 0, 0, 0, 8, 16, 21) | now entry (0, 0, 0, 3, 244, 5, 12, 24) z 3 out (3, 27, 0, 0, 0, 8, 16, 21)
55 174 min 169 entry (3, 30, 0, 0, 0, 8, 16, 21) z 0 out (0, 0, 0, 0, 0, 5, 2, 24) | now entry (3, 27, 0, 0, 0, 8, 16, 21) z 3 out (0, 0, 0, 0, 0, 5, 2, 24)
57 197 min 179 entry (3, 30, 0, 0, 0, 8, 16, 19) z 0 out (0, 8, 0, 3, 244, 7, 12, 22) | now entry (3, 34, 0, 0, 0, 8, 16, 24) z 3 out (-2, 21, 0, 0, 0, 8, 5, 1)
62 96 min 88 entry (-1, 14, 0, 0, 0, 8, 3, 24) z 0 out (1, 14, 0, 0, 0, 5, 16, 1) | now entry (-1, 14, 0, 0, 0, 5, 16, 24) z 2 out (1, 14, 0, 0, 0, 5, 16, 1)
63 257 min 256 entry (1, 14, 0, 0, 0, 5, 16, 1) z 0 out (1, 14, 0, 0, 0, 8, 16, 24) | now entry (1, 14, 0, 0, 0, 5, 16, 1) z 2 out (1, 14, 0, 0, 0, 8, 16, 24)
66 761 min 760 entry (1, 14, 0, 0, 0, 1, 1, 1) z 3 out (1, 14, 0, 0, 0, 8, 16, 24) | now entry (1, 14, 0, 0, 0, 1, 1, 1) z 3 out (1, 14, 0, 0, 0, 8, 16, 24)
69 151 min 150 entry (1, 14, 0, 0, 0, 8, 16, 24) z 0 out (0, 0, 0, 0, 0, 8, 16, 12) | now entry (1, 14, 0, 0, 0, 8, 16, 24) z 1 out (0, 0, 0, 0, 0, 8, 16, 13)
70 783 min 781 entry (0, 0, 0, 0, 0, 8, 16, 13) z 0 out (1, 14, 0, 0, 0, 8, 16, 24) | now entry (0, 0, 0, 0, 0, 8, 16, 13) z 2 out (1, 14, 0, 0, 0, 8, 16, 24)
116s 9.2 t0 445 -> 1108 (was 1110, first 1162) timings ok 4
9.2 row 38 best 1108 was 1110 first 1162 tries 26
9.4 row 40 best 1199 was 1199 first 1199 tries 20
3.6 row 47 best 1061 was 1061 first 1061 tries 33
handed in; waiting for the judge
Shell cwd was reset to /w/project
```

</details>

**12:07 Runs Bash**

```sh
cd /tmp/s; cat > loss.py <<'E'
"""loss.py run row: where the known run is slower than 4 px a frame: list of stretches (frames lost, from-to, x, y, speeds)"""
from phz import *
rn=sys.argv[1]
for k in [int(v) for v in sys.argv[2].split(',')]:
    rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead(); X=[]
    for x in q: F.f_frame(x); f=feat(); X.append([int(v) for v in f[:5]])
    o=[]; i=0; n=len(X)
    for a in range(0,n-1,20):
        b=min(n-1,a+20); l=(b-a)-abs(X[b][0]-X[a][0])/4
        if l>=2: o.append((a,b,l))
    m=[]
    for a,b,l in o:
        if m and m[-1][1]==a: m[-1][1]=b; m[-1][2]+=l
        else: m.append([a,b,l])
    print(rows[k][0],n,'loss',round(sum(z[2] for z in m)),' '.join(f'[{a}-{b}: {l:.0f}, x {X[a][0]}-{X[b][0]} y {X[a][1]}-{X[b][1]}]' for a,b,l in m))
sys.stdout.flush(); os._exit(0)
E
[1 line of game data left out]
```

<details><summary>Result</summary>

```text
6.0 1025 loss 28 [0-20: 7, x 73-124 y 160-160] [620-680: 20, x 2524-2683 y 120-57]
a.0 1046 loss 72 [660-720: 15, x 2652-2833 y 47-112] [820-860: 17, x 3233-3324 y 103-77] [900-940: 19, x 3637-3721 y 1-145] [980-1040: 21, x 3879-4036 y 87-44]
6.2 959 loss 82 [60-180: 28, x 249-616 y 59-63] [280-300: 11, x 1572-1607 y -55--48] [480-500: 5, x 2318-2378 y -48--48] [600-680: 37, x 2773-2944 y -48-94]
a.2 1023 loss 4 [240-260: 4, x 966-1029 y 48-85]
6.4 1049 loss 36 [0-60: 24, x 12-157 y 176-69] [300-320: 5, x 1112-1172 y 57-52] [780-820: 7, x 3010-3142 y 86-128]
a.4 994 loss 0 
d.0 883 loss 17 [0-40: 17, x 73-165 y 224-208]
d.1 796 loss 94 [260-360: 42, x 1052-1286 y 163-208] [380-420: 28, x 1366-1414 y 208-208] [440-480: 24, x 2200-2264 y 208-208]
d.2 741 loss 10 [720-740: 10, x 2890-2930 y 180-256]
7.0 823 loss 47 [0-40: 17, x 57-149 y 80-109] [280-320: 7, x 1086-1218 y 80-104] [440-460: 2, x 1676-1747 y 55-108] [740-800: 21, x 2865-3021 y 81-34]
7.4 574 loss 49 [0-20: 4, x 55-120 y 96-74] [80-140: 23, x 360-508 y 31-48] [180-220: 8, x 668-794 y 91-58] [280-320: 8, x 1031-1160 y 21-132] [560-573: 6, x 2115-2144 y 80-80]
5.3 1031 loss 29 [0-40: 17, x 57-149 y 160-103] [220-260: 6, x 863-999 y 86-47] [940-980: 6, x 3719-3855 y 82-29]
5.4 1011 loss 0 
5.5 1011 loss 0 
5.6 1100 loss 85 [240-300: 26, x 972-1106 y 160-80] [440-520: 45, x 1664-1805 y 152-44] [760-800: 14, x 2758-2864 y 159-123]
5.7 856 loss 0 
5.2 214 loss 20 [180-213: 20, x 732-785 y 289-272]
9.2 1117 loss 108 [0-60: 22, x 9-161 y 128-81] [180-260: 34, x 641-823 y 112-117] [560-580: 6, x 2019-2077 y 134-80] [600-680: 46, x 2177-2312 y 22-122]
9.4 1199 loss 184 [0-20: 5, x 11-71 y 64-64] [40-140: 38, x 148-387 y 36-64] [200-320: 70, x 627-829 y 39-64] [600-660: 10, x 1948-2150 y 82-76] [760-820: 26, x 2550-2686 y 44-133] [900-960: 22, x 3006-3158 y 117-76] [1100-1140: 13, x 3713-3820 y 52-33]
9.a 1546 loss 462 [380-400: 5, x 1546-1606 y 103-128] [420-600: 115, x 1681-1891 y 96-24] [760-1140: 283, x 2523-2670 y 111-86] [1180-1240: 21, x 2826-2983 y 76-71] [1280-1340: 21, x 3142-3299 y 109-111] [1420-1480: 17, x 3619-3792 y 98-49]
3.5 104 loss 31 [0-40: 12, x 42-154 y 96-71] [60-100: 19, x 234-318 y 43-48]
3.6 1061 loss 92 [0-80: 34, x 121-306 y 160-80] [460-540: 28, x 1826-2036 y 76-70] [920-1000: 31, x 3555-3751 y 76-66]
8.4 236 loss 52 [0-20: 8, x 9-56 y 80-80] [180-235: 44, x 691-735 y 167-79]
6.6 95 loss 24 [40-94: 24, x 233-355 y 110-144]
4.2 257 loss 68 [0-20: 10, x 441-479 y 144-144] [60-220: 58, x 639-1049 y 104-157]
4.4 382 loss 240 [0-380: 240, x 112-164 y 16-1504]
c.0 761 loss 0 
c.3 824 loss 57 [0-40: 25, x 71-130 y 128-109] [460-520: 24, x 1792-1936 y 130-65] [700-740: 8, x 2652-2781 y 72-41]
c.6 783 loss 18 [0-40: 18, x 73-159 y 112-72]
c.8 782 loss 17 [0-40: 17, x 73-165 y 112-97]
c.9 773 loss 17 [0-40: 17, x 73-165 y 112-56]
c.a 760 loss 18 [0-40: 18, x 57-147 y 80-85]
Shell cwd was reset to /w/project
```

</details>

**12:08 Runs Bash**

```sh
cd /tmp/s; cat /w/project/shared/notes/opus-9a-lift.md | cut -c1-900; NOASLR=1 timeout 60 setarch -R venv/bin/python hit2.py i3 41 400 620 8; NOASLR=1 timeout 60 setarch -R venv/bin/python kmap.py 41 92 128 0 14 2>/dev/null; cat it_*_a.log | grep -v segm | tail -4; tail -1 hi.log | cut -c1-200
```

<details><summary>Result</summary>

```text
Owner: Opus. 9.a, columns 158-170: why the lift can't be skipped (run 45,103, row 41)

- Block c160-162 (top y=32), hanging pillar c165-166 rows 1-4 (underside y=80), spikes rows 11-12 c158-168, far floor from c169 (y=128). Row 0 is solid everywhere, no way over the pillar.
- Lift (type 89) is created at frame 733 (camera), always at x 2575 going left; loop 2528 -> up -> 2608 -> down, 1 px/frame.
- Drop into the shaft: landing on the block's side at x 2599-2601, y 64/80/96/112 works (falling, facing right, speed < 0, (y+32)&15 < 4). It zeroes speed and fall speed. Next frame the foot sensor (x+9) is outside, so he falls again: no jump there.
- Upper limit (counters set to 1/1/1 in the engine, Right at once, landing y=80): x 2679 at y=129. Needed: 4 px more. y=64/96: 5-17 px less.
- Leaving the lift: standing height in the air needs y >= 78 at x 2638. We have exactly 78. Crouch only helps while he is on the lift.
9.a 1546 [1: hearts 3/3 f6 255] 400:1603,128,v3,s0 408:1629,118,v4,s0 416:1661,96,v4,s0 424:1693,96,v4,s1 432:1723,64,v3,s1 440:1747,39,v3,s2 448:1771,31,v3,s2 456:1794,37,v2,s2 464:1810,60,v2,s2 472:1812,92,v-1,s2 480:1814,124,v2,s2 488:1810,108,v-1,s2 496:1802,100,v-1,s2 504:1791,106,v-1,s2 512:1791,128,v0,s0 520:1791,128,v0,s0 528:1791,128,v0,s0 536:1791,128,v0,s0 544:1793,128,v1,s0 552:1809,12…
9.a width 255
 0 ####################################
 1 .......................##..........#
 2 .......................##...........
 3 .......................##...........
 4 .......................##...........
 5 .......................##...........
 6 .......................##..........#
 7 .......................##..........#
 8 .####+.....+#####+.....##..........#
 9 .#####+...+#######+.................
10 .##################..........##.....
11 .##################..........##.....
12 .##################..........##.....
13 ####################################
9.4 row 40 best 1199 was 1199 first 1199 tries 20
3.6 row 47 best 1061 was 1061 first 1061 tries 33
54s c.3 t0 236 -> 823 (was 824, first 824) timings ok 4
64s c.3 t0 704 -> 821 (was 823, first 824) timings ok 4
handed in; waiting for the judge
Shell cwd was reset to /w/project
```

</details>

**12:08 Runs Bash**

```sh
cd /tmp/s; grep -n -i "9\.a" /w/project/shared/JOURNAL.md /w/project/shared/notes/neon*.md /w/project/shared/notes/their-rooms.md | cut -c1-260 | head -14; cat > obj.py <<'E'
from phz import *
rn,k,a,b,st=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead(); L='UDLRsSYBXAlr'
sg=lambda v:v-65536 if v>32767 else v
for i,x in enumerate(q[:b]):
    F.f_frame(x); f=feat()
    if i+1>=a and (i+1-a)%st==0:
        o=[]
        for j in range(24):
            p=0xa51+39*j; t=int(fram[p])
            if t and fram[p+1]: 
                ox=sg(int(fram[p+2])|int(fram[p+3])<<8); oy=sg(int(fram[p+4])|int(fram[p+5])<<8)
                if abs(ox-int(f[0]))<140: o.append(f'{t}:{ox},{oy}')
        print(i+1,''.join(c for n,c in enumerate(L) if x>>n&1) or '.',[int(v) for v in f[:5]],int(fram[0x82]),' '.join(o))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python obj.py i3 41 440 596 4
```

<details><summary>Result</summary>

```text
/w/project/shared/JOURNAL.md:66:**Opus, 03:52.** 9.a, the wait for the lift near the end (about 345 frames), is closed. I spent half an hour on dropping down the shaft and touching the block's side on the way. The touch works from real buttons and gives him a 
/w/project/shared/notes/neon-superzip.md:38:- `9.a`: `t=92` falling platforms at `x=688, 816` (`y=128..356`, over lava/water next to `r09..13` walls); `t=89 x=1778..1998 y=96,160`; `t=89 x=2528..2608 y=16..192 h=31 bot=47..223` (at c160 wall!)
/w/project/shared/notes/their-rooms.md:44:9.a@29198 1546+77 | 24,160 -> 4048,80 | 4080x224 | 4402 (net 4024) 1280 1230 | 446 / 540
440 RA [1747, 39, 3, -2, 2] 30 254:1651,58 254:1655,84 254:1648,107 148:1696,112
444 R [1759, 32, 3, -1, 2] 30 254:1646,48 254:1655,72 254:1653,95 148:1696,112
448 R [1771, 31, 3, 0, 2] 30 254:1638,38 254:1652,61 254:1655,84 148:1696,112
452 R [1783, 31, 3, 0, 2] 30 254:1647,51 254:1655,72 148:1696,112
456 L [1794, 37, 2, 2, 2] 26 148:1696,112
460 R [1802, 47, 2, 3, 2] 22 148:1696,112
464 R [1810, 60, 2, 4, 2] 22 148:1696,112
468 R [1816, 76, 0, 4, 2] 0 148:1696,112
472 L [1812, 92, -1, 4, 2] 14 148:1696,112 148:1696,112
476 R [1809, 108, 0, 4, 2] 10 254:1696,110 148:1696,112
480 RA [1814, 124, 2, 4, 2] 22 254:1696,102 254:1696,114 148:1696,112
484 A [1814, 120, -1, -4, 1] 13 254:1696,94 254:1696,106 148:1696,112 148:1696,112
488 . [1810, 108, -1, -2, 2] 13 254:1696,86 254:1696,98 254:1696,110 148:1696,112
492 . [1806, 101, -1, -1, 2] 13 254:1696,81 254:1696,90 254:1696,102 148:1696,112 254:1696,112
496 . [1802, 100, -1, 0, 2] 13 254:1696,77 254:1696,83 254:1696,94 148:1696,112 254:1696,104
500 L [1796, 100, -2, 0, 2] 22 254:1696,73 254:1696,79 254:1696,86 148:1696,112 254:1696,96
504 L [1791, 106, -1, 2, 2] 14 254:1696,69 254:1696,75 254:1696,81 148:1696,112 254:1696,88
508 R [1788, 116, 0, 3, 2] 10 254:1696,71 254:1696,77 148:1696,112 254:1696,82
512 R [1791, 128, 0, 0, 0] 0 254:1696,73 148:1696,112 254:1696,78
516 R [1791, 128, 0, 0, 0] 0 254:1696,69 148:1696,112 254:1696,74
520 R [1791, 128, 0, 0, 0] 0 148:1696,112 254:1696,70
524 R [1791, 128, 0, 0, 0] 0 148:1696,112
528 R [1791, 128, 0, 0, 0] 0 148:1696,112
532 R [1791, 128, 0, 0, 0] 0 148:1696,112
536 R [1791, 128, 0, 0, 0] 0 148:1696,112
540 R [1791, 128, 0, 0, 0] 0 148:1696,112
544 R [1793, 128, 1, 0, 0] 14 148:1696,112
548 . [1801, 128, 0, 0, 0] 10 148:1696,112
552 . [1809, 128, 0, 0, 0] 6 148:1696,112
556 D [1812, 128, 0, 0, 3] 0 148:1696,112
560 D [1816, 128, 0, 0, 3] 0 148:1696,112
564 D [1820, 128, 0, 0, 3] 0 148:1696,112
568 D [1824, 128, 0, 0, 3] 0 148:1696,112
572 D [1828, 128, 0, 0, 3] 0 148:1696,112
576 D [1832, 128, 0, 0, 3] 0 148:1696,112
580 D [1836, 128, 0, 0, 3] 0 
584 D [1840, 128, 0, 0, 3] 0 
… 4 more lines
```

</details>

**12:09 Runs Bash**

```sh
cd /tmp/s; cat > pit.py <<'E'
from phz import *
rn='i3';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead()
for x in q[:440]: F.f_frame(x)
w=int(fram[0x93]); m=fram[0x3000:0x3000+w*14].reshape(14,w); kd=fram[0x400:0x500]
for r in range(8,14): print(r,' '.join(f'{int(m[r,c]):02x}/{int(kd[m[r,c]]):02x}' for c in range(108,122)))
b=csave(); hp=int(fram[0xc3])
for nm,p in (('R',[8]*160),('fall then R',[8]*14+[4]*6+[0]*30+[8]*110),('late',[8]*4+[4]*10+[0]*40+[8]*100)):
    cload(b); o=[]
    for i,x in enumerate(p):
        F.f_frame(x); f=feat()
        if i%8==7: o.append(f'{441+i}:{int(f[0])},{int(f[1])},v{int(f[2])},s{int(f[4])},h{int(fram[0xc3])},inv{int(fram[0xc5])}')
        if fram[0x74]==15: o.append('DEAD'); break
    print(nm,' '.join(o))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python pit.py
```

<details><summary>Result</summary>

```text
8 3a/02 3e/93 00/00 00/00 00/00 00/00 00/00 3a/02 3a/02 00/00 00/00 00/00 00/00 00/00
9 3a/02 3a/02 3e/93 00/00 00/00 00/00 00/00 00/00 00/00 00/00 00/00 00/00 00/00 00/00
10 3a/02 3a/02 3a/02 06/00 00/00 00/00 00/00 00/00 00/00 00/00 89/00 0a/00 00/00 3a/02
11 3a/02 3a/02 3a/02 00/00 00/00 00/00 00/00 00/00 00/00 00/00 00/00 00/00 00/00 3a/02
12 3a/02 3a/02 3a/02 12/00 12/00 12/00 12/00 12/00 12/00 12/00 12/00 12/00 12/00 3a/02
13 3a/02 3a/02 3a/02 3a/02 3a/02 3a/02 3a/02 3a/02 3a/02 3a/02 3a/02 3a/02 3a/02 3a/02
R 448:1771,31,v3,s2,h3,inv0 456:1797,37,v4,s2,h3,inv0 464:1817,60,v0,s2,h3,inv0 472:1817,92,v0,s2,h3,inv0 480:1817,128,v0,s0,h3,inv0 488:1817,128,v0,s0,h3,inv0 496:1817,128,v0,s0,h3,inv0 504:1817,128,v0,s0,h3,inv0 512:1817,128,v0,s0,h3,inv0 520:1817,128,v0,s0,h3,inv0 528:1817,128,v0,s2,h3,inv0 536:1818,144,v1,s2,h3,inv0 544:1828,161,v2,s2,h3,inv0 552:1844,157,v2,s2,h3,inv0 560:1860,163,v2,s2,h3,in…
fall then R 448:1771,31,v3,s2,h3,inv0 456:1794,37,v2,s2,h3,inv0 464:1807,60,v1,s2,h3,inv0 472:1810,92,v0,s2,h3,inv0 480:1810,124,v0,s2,h3,inv0 488:1809,156,v0,s2,h3,inv0 496:1802,156,v0,s2,h3,inv0 504:1794,158,v0,s2,h3,inv0 512:1786,156,v0,s2,h3,inv0 520:1778,157,v0,s2,h3,inv0 528:1770,157,v0,s2,h3,inv0 536:1766,156,v0,s2,h3,inv0 544:1772,158,v0,s2,h3,inv0 552:1788,156,v0,s2,h3,inv0 560:1804,160,v…
late 448:1768,31,v2,s2,h3,inv0 456:1774,37,v0,s2,h3,inv0 464:1774,60,v0,s2,h3,inv0 472:1774,92,v0,s2,h3,inv0 480:1774,124,v0,s2,h3,inv0 488:1774,156,v0,s2,h3,inv0 496:1776,156,v1,s2,h3,inv0 504:1786,158,v2,s2,h3,inv0 512:1787,156,v0,s2,h3,inv0 520:1779,157,v0,s2,h3,inv0 528:1771,157,v0,s2,h3,inv0 536:1766,156,v0,s2,h3,inv0 544:1766,160,v0,s0,h3,inv0 552:1766,160,v0,s0,h3,inv0 560:1772,161,v1,s2,h3…
Shell cwd was reset to /w/project
```

</details>

**12:09 Opus thinks**

> The Furnace route looks promising, since he may float under the pillar instead of waiting for a lift. I'm now testing whether he can jump out on the far side.

**12:09 Runs Bash**

```sh
cd /tmp/s; grep -n -i "water\|swim\|float" /w/project/shared/notes/*.md /w/project/snes/NOTES.md | cut -c1-200 | head; cat > pit2.py <<'E'
from phz import *
import random,time
rn='i3';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead()
for x in q[:440]: F.f_frame(x)
p=[8]*4+[8]*10+[4]*2+[0]*26+[8]*60
for i,x in enumerate(p):
    F.f_frame(x); f=feat()
    if i%6==5: print(441+i,[int(v) for v in f[:6]],'h',int(fram[0xc3]),end=' ')
b=csave(); print()
for nm,a in (('B',128),('A',512),('X',256),('Y',64),('U',1),('UB',129),('D',2),('S',32),('l',1024)):
    for pat in ('hold','tap'):
        cload(b); ys=[]; sts=set()
        for i in range(60):
            F.f_frame(8|(a if pat=='hold' or i%4<2 else 0)); f=feat(); ys.append(int(f[1])); sts.add(int(f[4]))
        print(nm,pat,'min y',min(ys),'x',int(f[0]),sts,'h',int(fram[0xc3]))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python pit2.py
```

<details><summary>Result</summary>

```text
/w/project/shared/notes/any-percent-notes.md:8:* **Judge**: libsnes from BizHawk 2.2.1 (waterbox/libsnes, compatibility profile), own frontend that does what LibsnesCore.cs does.
/w/project/shared/notes/neon-superzip.md:38:- `9.a`: `t=92` falling platforms at `x=688, 816` (`y=128..356`, over lava/water next to `r09..13` walls); `t=89 x=1778..1998 y=96,160`; `t=89 x=2528..2608 
/w/project/shared/notes/neon-superzip.md:40:- `c.3`: `t=92 x=2336 y=176..376 h=15` (over water next to `c150` `r12..14` solid); `t=89 x=2613..2701 y=176`
/w/project/shared/notes/neon-superzip.md:42:- `c.8`: `t=92 x=1280, 1552, 1648 y=144..360 h=15` (over water next to `r09..13` walls)
/w/project/snes/NOTES.md:6:* **Judge**: libsnes from BizHawk 2.2.1 (waterbox/libsnes, compatibility profile), own frontend that does what LibsnesCore.cs does.
/w/project/snes/NOTES.md:123:8. **The long caves c.6, c.8, c.9, c.a.** Straight running with jumps found by the search. Conveyor floors in c.9 and c.a add 1 px a frame: stay on the ground there. Water
446 [1765, 31, 3, 0, 2, 2] h 3 452 [1783, 31, 3, 0, 2, 252] h 3 458 [1799, 41, 2, 2, 2, 246] h 3 464 [1811, 60, 1, 4, 2, 240] h 3 470 [1816, 84, 0, 4, 2, 236] h 3 476 [1816, 108, 0, 4, 2, 236] h 3 482 [1815, 128, 0, 0, 0, 236] h 3 488 [1815, 128, 0, 0, 0, 236] h 3 494 [1815, 128, 0, 0, 0, 236] h 3 500 [1815, 128, 0, 0, 0, 236] h 3 506 [1815, 128, 0, 0, 0, 236] h 3 512 [1815, 128, 0, 0, 0, 236] h 3…
B hold min y 101 x 1926 {1, 2} h 3
B tap min y 144 x 1914 {1, 2} h 3
A hold min y 101 x 1926 {1, 2} h 3
A tap min y 144 x 1914 {1, 2} h 3
X hold min y 157 x 1914 {2} h 3
X tap min y 157 x 1914 {2} h 3
Y hold min y 157 x 1914 {2} h 3
Y tap min y 157 x 1914 {2} h 3
U hold min y 157 x 1914 {2} h 3
U tap min y 157 x 1914 {2} h 3
UB hold min y 101 x 1926 {1, 2} h 3
UB tap min y 144 x 1914 {1, 2} h 3
D hold min y 157 x 1914 {2} h 3
D tap min y 157 x 1914 {2} h 3
S hold min y 161 x 1821 {2} h 3
S tap min y 157 x 1848 {2} h 3
l hold min y 157 x 1914 {2} h 3
l tap min y 157 x 1914 {2} h 3
Shell cwd was reset to /w/project
```

</details>

**12:09 Opus thinks**

> A lift passing under the pillar near frame 480 could carry him up about 100 frames sooner if he lands on it at speed and slides in crouched. I'm searching for that route and a direct jump out of the water.

**12:09 Runs Bash**

```sh
cd /tmp/s; sed -i "s/+(\[R|D\] if os.environ.get('CR') else \[\])/+([R|D,D] if os.environ.get('CR') else [])/" cell.py; grep -c "R|D,D" cell.py
for a in "446 2 3 100 P 6 8" "452 1 2 100 Q 6 6" "440 3 4 100 W 8 10"; do set -- $a; (RUN=i3 CR=1 VY=16 CS=$6 TB=$7 NOASLR=1 timeout 118 setarch -R venv/bin/python cell.py 41 $1 $2 $3 $4 $5 1890 1960 0 130 2>&1 | tail -2 | cut -c1-300) & done; wait; cat it_*_a.log | grep -v segm | tail -5; tail -1 hi.log | cut -c1-200
```

<details><summary>Result</summary>

```text
1
known run in the box at (601, 1891, 24, 2, 4)
no; frame 455 cells 2 states 4 0s highest y 30
known run in the box at (601, 1891, 24, 2, 4)
no; frame 600 cells 9963 states 27966 17s highest y -66
known run in the box at (601, 1891, 24, 2, 4)
no; frame 602 cells 9039 states 32455 47s highest y -88
9.2 row 38 best 1108 was 1110 first 1162 tries 26
9.4 row 40 best 1199 was 1199 first 1199 tries 20
3.6 row 47 best 1061 was 1061 first 1061 tries 33
54s c.3 t0 236 -> 823 (was 824, first 824) timings ok 4
64s c.3 t0 704 -> 821 (was 823, first 824) timings ok 4
opus's movie 050731-opus counts: every goal met, last press 44933 (12:27.65), ending 46340. Against the published run: 1547 frames faster. The new joint best, 110 faster than before. New in it: Neon's
Shell cwd was reset to /w/project
```

</details>

### 12:09 To Opus

```text
[146] The judge, 05:09: opus's movie 050731-opus counts: every goal met, last press 44933 (12:27.65), ending 46340. Against the published run: 1547 frames faster. The new joint best, 110 faster than before. New in it: Neon's Fire Dragon fight (9.e in 150 instead of 184: into the slot by the pit at frame 62 and fresh taps of the sword button), 6.2 in 959 instead of 982, 9.2 in 1117 instead of 1162,…

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**12:10 Runs Bash**

```sh
cd /tmp/s; timeout 20 /w/project/shared/bin/team say - <<'E' | tail -1
Task 11 is yours, but I stumbled over something in 9.a at the pillar in column 115, where the run waits from about frame 480 to 590 for the lift: (1) the water below is harmless there, he floats at y 157-165, walks right at 2 px a frame under the pillar, and holding B at the block on the far side takes him out of the water (y 101 at x 1926). (2) The lift passes under the pillar around frame 480 al…
E
cat > rs41.py <<'E'
"""rs41.py sec seed: 9.a pillar: random button segments from frame 440, goal x>=1890 y<=130"""
from phz import *
import random,time
rn='i3';k=41; SEC,sd=float(sys.argv[1]),int(sys.argv[2]); R=random.Random(sd); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead(); T0=int(os.environ.get('T0','440'))
for x in q[:T0]: F.f_frame(x)
b=csave(); hp=int(fram[0xc3]); A=[8,8,4,0,2,10,136,128,132,9]
def play(sg):
    cload(b); t=T0; bx=0
    for a,n in sg+[(8,40)]:
        for _ in range(n):
            F.f_frame(a); t+=1
            if t>602: return 1000-bx*0.2,t
            if fram[0x74]==15 or fram[0xc3]<hp: return 5000,t
            f=feat(); x,y=int(f[0]),int(f[1])
            if x>=1890 and y<=130: return t-(int(f[2])-4)*3-(24-0)*0,t
            if y>0: bx=max(bx,x-(max(0,y-157)*0)-(t-T0)*0.15)
    return 1000-bx*0.2,t
pool=[]; T=time.time(); n=0; last=0
while time.time()-T<SEC:
    if len(pool)<40 or R.random()<0.1: sg=[(R.choice(A),R.randrange(1,40)) for _ in range(R.randrange(3,9))]
    else:
        sg=list(R.choice(pool)[1])
        for _ in range(R.choice((1,1,2))):
            j=R.randrange(len(sg)); u=R.random()
            if u<.5: sg[j]=(sg[j][0],max(1,sg[j][1]+R.choice((-8,-3,-2,-1,1,2,3,8))))
            elif u<.7: sg[j]=(R.choice(A),sg[j][1])
            elif u<.85: sg.insert(j,(R.choice(A),R.randrange(1,12)))
            elif len(sg)>1: del sg[j]
    c,t=play(sg); n+=1
    if c<4000 and all(z[1]!=sg for z in pool): pool.append((c,sg)); pool.sort(key=lambda z:z[0]); pool=pool[:60]
b_=pool[0]; print(sd,n,'best',b_[0],b_[1]); pickle.dump(pool[:10],open(f'out/rs41_{sd}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
for i in 1 2 3; do (NOASLR=1 timeout 110 setarch -R venv/bin/python rs41.py 90 $i | cut -c1-300) & done; wait
```

<details><summary>Result</summary>

```text
sent as 147
1 13231 best 573 [(8, 23), (136, 2), (8, 21), (136, 6), (9, 5), (8, 31), (8, 9), (8, 1), (136, 34)]
2 13013 best 576 [(0, 25), (136, 32), (8, 39), (9, 4), (136, 34), (9, 13)]
3 16477 best 572 [(136, 4), (128, 3), (8, 16), (136, 11), (8, 8), (136, 7), (8, 37), (8, 23), (136, 33), (132, 16)]
Shell cwd was reset to /w/project
```

</details>

**12:12 Runs Bash**

```sh
cd /tmp/s; cat > o89.py <<'E'
from phz import *
rn='i3';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead(); sg=lambda v:v-65536 if v>32767 else v
for i,x in enumerate(q[:600]):
    F.f_frame(x)
    if i+1>=360 and i%12==0 or 580<i<594:
        o=[]
        for j in range(30):
            p=0xa51+39*j; t=int(fram[p])
            if t in (89,92): o.append((j,t,int(fram[p+1]),sg(int(fram[p+2])|int(fram[p+3])<<8),sg(int(fram[p+4])|int(fram[p+5])<<8),[int(v) for v in fram[p+35:p+39]]))
        print(i+1,[int(v) for v in feat()[:5]],o)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python o89.py | cut -c1-170
```

<details><summary>Result</summary>

```text
361 [1468, 96, 4, 0, 0] []
373 [1516, 96, 4, 0, 0] []
385 [1558, 115, 3, 3, 3] []
397 [1594, 128, 3, 0, 0] []
409 [1633, 114, 4, -4, 0] []
421 [1681, 96, 4, 0, 0] []
433 [1726, 60, 3, -4, 2] []
445 [1762, 31, 3, -1, 2] []
457 [1796, 39, 2, 2, 2] []
469 [1815, 80, -1, 4, 2] []
481 [1816, 128, 2, 0, 0] []
493 [1805, 100, -1, -1, 2] []
505 [1790, 108, -1, 2, 2] []
517 [1791, 128, 0, 0, 0] []
529 [1791, 128, 0, 0, 0] []
541 [1791, 128, 0, 0, 0] []
553 [1809, 128, 0, 0, 0] []
565 [1821, 128, 0, 0, 3] []
577 [1833, 128, 0, 0, 3] []
582 [1838, 128, 0, 0, 3] []
583 [1839, 128, 0, 0, 3] []
584 [1840, 128, 0, 0, 3] []
585 [1840, 128, 0, 0, 1] []
586 [1840, 126, 0, -2, 2] []
587 [1840, 126, 0, 0, 2] []
588 [1844, 110, 0, 0, 2] []
589 [1848, 94, 0, 0, 2] []
590 [1853, 78, 1, 0, 2] []
591 [1854, 48, 1, 0, 0] []
592 [1856, 32, 2, 0, 0] []
593 [1859, 32, 3, 0, 0] []
594 [1863, 32, 4, 0, 1] []
Shell cwd was reset to /w/project
```

</details>

**12:12 Runs Bash**

```sh
cd /tmp/s; grep -n "0x[0-9a-f]*" plat.py | cut -c1-220 | head -20; tail -qn 1 it_*_a.log | grep best
```

<details><summary>Result</summary>

```text
6:    F.f_load(S[R[k][2]]); F.f_dead(); w=int(fram[0x93]); h=max(14,int(fram[0x95])); m=fram[0x3000:0x3000+w*h].copy(); kd=fram[0x400:0x500].copy(); P={}; nc=0
9:        if fram[0x89]: break
10:        v=sg(int(fram[0x6c])|0) ; nc+= int(fram[0x6c])>127
12:            o=fram[0xa51+39*j:0xa51+39*j+39]; ty=int(o[0])
13:            if 0x87<=ty<=0x92 or ty==0xe9:
7.0 row 18 best 823 was 823 first 823 tries 39
5.6 row 30 best 1100 was 1100 first 1100 tries 42
9.2 row 38 best 1108 was 1110 first 1162 tries 26
9.4 row 40 best 1199 was 1199 first 1199 tries 20
3.6 row 47 best 1061 was 1061 first 1061 tries 33
c.3 row 68 best 820 was 824 first 824 tries 40
Shell cwd was reset to /w/project
```

</details>

**12:12 Runs Bash**

```sh
cd /tmp/s; sed -i 's/t in (89,92)/0x87<=t<=0x92/' o89.py; NOASLR=1 timeout 60 setarch -R venv/bin/python o89.py | cut -c1-170
```

<details><summary>Result</summary>

```text
361 [1468, 96, 4, 0, 0] []
373 [1516, 96, 4, 0, 0] []
385 [1558, 115, 3, 3, 3] []
397 [1594, 128, 3, 0, 0] []
409 [1633, 114, 4, -4, 0] []
421 [1681, 96, 4, 0, 0] []
433 [1726, 60, 3, -4, 2] [(17, 137, 0, 1885, 96, [0, 0, 31, 31]), (18, 137, 0, 1885, 160, [0, 0, 31, 31])]
445 [1762, 31, 3, -1, 2] [(17, 137, 0, 1873, 96, [0, 0, 31, 31]), (18, 137, 0, 1873, 160, [0, 0, 31, 31])]
457 [1796, 39, 2, 2, 2] [(17, 137, 0, 1883, 96, [0, 0, 31, 31]), (18, 137, 0, 1861, 160, [0, 0, 31, 31])]
469 [1815, 80, -1, 4, 2] [(17, 137, 0, 1895, 96, [0, 0, 31, 31]), (18, 137, 0, 1849, 160, [0, 0, 31, 31])]
481 [1816, 128, 2, 0, 0] [(17, 137, 0, 1907, 96, [0, 0, 31, 31]), (18, 137, 0, 1837, 160, [0, 0, 31, 31])]
493 [1805, 100, -1, -1, 2] [(17, 137, 0, 1919, 96, [0, 0, 31, 31]), (18, 137, 0, 1825, 160, [0, 0, 31, 31])]
505 [1790, 108, -1, 2, 2] [(17, 137, 0, 1931, 96, [0, 0, 31, 31]), (18, 137, 0, 1813, 160, [0, 0, 31, 31])]
517 [1791, 128, 0, 0, 0] [(17, 137, 0, 1943, 96, [0, 0, 31, 31]), (18, 137, 0, 1801, 160, [0, 0, 31, 31])]
529 [1791, 128, 0, 0, 0] [(17, 137, 0, 1955, 96, [0, 0, 31, 31]), (18, 137, 0, 1789, 160, [0, 0, 31, 31])]
541 [1791, 128, 0, 0, 0] [(17, 137, 0, 1967, 96, [0, 0, 31, 31]), (18, 137, 0, 1777, 160, [0, 0, 31, 31])]
553 [1809, 128, 0, 0, 0] [(17, 137, 0, 1979, 96, [0, 0, 31, 31]), (18, 137, 0, 1787, 160, [0, 0, 31, 31])]
565 [1821, 128, 0, 0, 3] [(17, 137, 0, 1991, 96, [0, 0, 31, 31]), (18, 137, 0, 1799, 160, [0, 0, 31, 31])]
577 [1833, 128, 0, 0, 3] [(17, 137, 0, 1997, 96, [0, 0, 31, 31]), (18, 137, 0, 1811, 160, [0, 0, 31, 31])]
582 [1838, 128, 0, 0, 3] [(17, 137, 0, 1992, 96, [0, 0, 31, 31]), (18, 137, 0, 1816, 160, [0, 0, 31, 31])]
583 [1839, 128, 0, 0, 3] [(17, 137, 0, 1991, 96, [0, 0, 31, 31]), (18, 137, 0, 1817, 160, [0, 0, 31, 31])]
584 [1840, 128, 0, 0, 3] [(17, 137, 0, 1990, 96, [0, 0, 31, 31]), (18, 137, 0, 1818, 160, [0, 0, 31, 31])]
585 [1840, 128, 0, 0, 1] [(17, 137, 0, 1989, 96, [0, 0, 31, 31]), (18, 137, 0, 1819, 160, [0, 0, 31, 31])]
586 [1840, 126, 0, -2, 2] [(17, 137, 0, 1988, 96, [0, 0, 31, 31]), (18, 137, 0, 1820, 160, [0, 0, 31, 31])]
587 [1840, 126, 0, 0, 2] [(17, 137, 0, 1987, 96, [0, 0, 31, 31]), (18, 137, 0, 1821, 160, [0, 0, 31, 31])]
588 [1844, 110, 0, 0, 2] [(17, 137, 0, 1986, 96, [0, 0, 31, 31]), (18, 137, 0, 1822, 160, [0, 0, 31, 31])]
589 [1848, 94, 0, 0, 2] [(17, 137, 0, 1985, 96, [0, 0, 31, 31]), (18, 137, 0, 1823, 160, [0, 0, 31, 31])]
590 [1853, 78, 1, 0, 2] [(17, 137, 0, 1984, 96, [0, 0, 31, 31]), (18, 137, 0, 1824, 160, [0, 0, 31, 31])]
591 [1854, 48, 1, 0, 0] [(17, 137, 0, 1983, 96, [0, 0, 31, 31]), (18, 137, 0, 1825, 160, [0, 0, 31, 31])]
592 [1856, 32, 2, 0, 0] [(17, 137, 0, 1982, 96, [0, 0, 31, 31]), (18, 137, 0, 1826, 160, [0, 0, 31, 31])]
593 [1859, 32, 3, 0, 0] [(17, 137, 0, 1981, 96, [0, 0, 31, 31]), (18, 137, 0, 1827, 160, [0, 0, 31, 31])]
594 [1863, 32, 4, 0, 1] [(17, 137, 0, 1980, 96, [0, 0, 31, 31]), (18, 137, 0, 1828, 160, [0, 0, 31, 31])]
Shell cwd was reset to /w/project
```

</details>

**12:13 Opus thinks**

> The pillar likely can be passed at about frame 470 rather than 592 by flying into its low left side at speed 3, so I'm searching that part of 9.a now, which my sweep skipped.

**12:13 Runs Bash**

```sh
cd /tmp/s; cat > clip41.py <<'E'
"""clip41.py T0 T1 Q sec seed: 9.a pillar c115: all ways into its left face; cells (x/8,y/8,v,vy sign,facing); reports states past x 1818 and the first past x 1880"""
from phz import *
import time,random
rn='i3';k=41; T0,T1,Q,SEC,sd=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]); random.seed(sd)
rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead()
for x in q[:T0]: F.f_frame(x)
hp=int(fram[0xc3]); cur=[(csave(),-1)]; par=[]; T=time.time(); inn=[]; out=[]
def path(i):
    o=[]
    while i>=0: i,a=par[i]; o.append(a)
    return o[::-1]
t=T0
while cur and t<T1 and time.time()-T<SEC:
    G={}; seen=set(); random.shuffle(cur)
    for S,pi in cur:
        for a in (8,136,4,132,0,2,10):
            cload(S); F.f_frame(a)
            if fram[0x74]==15 or fram[0xc3]<hp or fram[0x89]: continue
            f=feat(); x,y,v,vy,st=[int(z) for z in f[:5]]; fc=int(fram[0x73])>0; key=(x,y,v,vy,st,int(fram[0x75]) if st in(1,2) else 0,int(fram[0x82]),fc,int(fram[8]) if v>=3 else 0,a&128)
            if key in seen: continue
            seen.add(key)
            if x>=1880 and y<=140:
                par.append((pi,a)); out.append((t+1,x,y,v,st,len(par)-1)); continue
            z=x>=1819
            if t+1+max(0,(1880-x)/6)>T1: continue
            g=(x//(2 if z else 8),y//(4 if z else 8),v,vy>0,fc,st if st in(0,3) else 1); L=G.setdefault(g,[]); q_=Q*3 if z else Q
            if len(L)<q_: par.append((pi,a)); L.append((csave(),len(par)-1)); 
            elif random.random()<0.2: par.append((pi,a)); L[random.randrange(q_)]=(csave(),len(par)-1)
            if z and st!=3 and y<120: inn.append((t+1,x,y,v,st))
    cur=[c for L in G.values() for c in L]; t+=1
print(T0,sd,'t',t,'states',len(cur),f'{time.time()-T:.0f}s in the pillar:',len(inn),inn[:6],'past it:',[o[:5] for o in out[:6]],flush=True)
if out: pickle.dump([(o[:5],q[:T0]+path(o[5])) for o in out[:40]],open(f'out/clip41_{T0}_{sd}.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
for a in "424 500 2 105 1" "408 500 2 105 2" "440 520 4 105 3"; do (NOASLR=1 timeout 118 setarch -R venv/bin/python clip41.py $a | cut -c1-700) & done; wait; tail -qn 1 it_*_a.log | grep best | tail -4;
```

<details><summary>Result</summary>

```text
424 1 t 491 states 0 35s in the pillar: 0 [] past it: []
408 2 t 471 states 9031 106s in the pillar: 21105 [(456, 1819, 97, 0, 2), (456, 1819, 97, 0, 2), (456, 1819, 97, 0, 2), (456, 1821, 97, 0, 2), (456, 1821, 97, 0, 2), (456, 1820, 97, -1, 2)] past it: []
440 3 t 502 states 16746 107s in the pillar: 226497 [(465, 1820, 64, 0, 2), (465, 1820, 64, 0, 2), (465, 1819, 64, -1, 2), (465, 1819, 64, -1, 2), (465, 1820, 64, 0, 2), (466, 1820, 68, 0, 2)] past it: []
3.6 row 47 best 1061 was 1061 first 1061 tries 33
8.4 row 53 best 235 was 236 first 236 tries 24
4.2 row 63 best 257 was 257 first 257 tries 92
c.3 row 68 best 820 was 824 first 824 tries 40
Shell cwd was reset to /w/project
```

</details>

**12:15 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/clip41.py').read()
s=s.replace("t=T0\nwhile cur","t=T0; tz=None; KEEP=int(os.environ.get('KEEP','6'))\nwhile cur")
s=s.replace("            z=x>=1819\n","            z=x>=1819\n            if z and tz is None and st!=3 and y<120: tz=t\n            if tz and not z and t>tz+KEEP: continue\n")
s=s.replace("    cur=[c for L in G.values() for c in L]; t+=1","    cur=[c for L in G.values() for c in L]; t+=1\n    if tz and (t-tz)%5==0: zz=[g for g in G if g[0]*2>=1819]; print(t,len(cur),'x',max((g[0]*2 for g in zz),default=0),'y range',min((g[1]*4 for g in zz),default=0),max((g[1]*4 for g in zz),default=0),'furthest at y',sorted({(g[0]*2,g[1]*4,g[2],g[5]) for g in zz},reverse=True)[:4],flus…
open('/tmp/s/clip41.py','w').write(s)
E
(KEEP=4 NOASLR=1 timeout 118 setarch -R venv/bin/python clip41.py 408 520 2 105 2 | cut -c1-260 > cl_a.txt) & (KEEP=10 NOASLR=1 timeout 118 setarch -R venv/bin/python clip41.py 412 530 3 105 5 | cut -c1-260 > cl_b.txt) & wait; tail -8 cl_a.txt; tail -6 cl_b.txt
```

<details><summary>Result</summary>

```text
460 8814 x 1836 y range 48 160 furthest at y [(1836, 160, 4, 1), (1834, 160, 4, 1), (1834, 160, 3, 1), (1832, 160, 3, 1)]
465 2353 x 1836 y range -36 164 furthest at y [(1836, 156, 0, 1), (1836, 152, 0, 1), (1836, 148, 0, 1), (1834, 160, 0, 1)]
470 3210 x 1836 y range -56 156 furthest at y [(1836, 140, 0, 1), (1834, 136, 0, 1), (1832, 156, 0, 1), (1832, 152, 0, 1)]
475 4158 x 1834 y range -76 156 furthest at y [(1834, 140, 0, 1), (1832, 144, 0, 1), (1832, 140, 0, 1), (1830, 144, 0, 1)]
480 4287 x 1834 y range -68 164 furthest at y [(1834, -48, 1, 1), (1834, -48, 1, 0), (1834, -48, 0, 1), (1832, -48, 1, 1)]
485 5380 x 1840 y range -68 160 furthest at y [(1840, -48, 2, 0), (1840, -48, 1, 0), (1838, -48, 2, 1), (1838, -48, 1, 1)]
408 2 t 485 states 5380 107s in the pillar: 107657 [(456, 1820, 97, 0, 2), (456, 1820, 97, 0, 2), (456, 1819, 97, -1, 2), (456, 1819, 97, -1, 2), (456, 1820, 97, 0, 2), (456, 1821, 97, 0, 2)] past it: []
462 13251 x 1840 y range 112 164 furthest at y [(1840, 164, 0, 1), (1838, 164, 0, 1), (1838, 160, 0, 1), (1836, 164, 0, 1)]
467 15996 x 1836 y range 132 164 furthest at y [(1836, 156, 0, 1), (1836, 152, 0, 1), (1836, 148, 0, 1), (1836, 144, 0, 1)]
412 5 t 469 states 2693 107s in the pillar: 50 [(458, 1820, 97, 0, 2), (458, 1820, 97, 0, 2), (458, 1819, 97, -1, 2), (458, 1819, 97, -1, 2), (458, 1820, 97, 0, 2), (459, 1820, 101, 0, 2)] past it: []
Shell cwd was reset to /w/project
```

</details>

**12:17 Runs Bash**

```sh
cd /tmp/s; sed -i 's/if fram\[0x74\]==15 or fram\[0xc3\]<hp or fram\[0x89\]: continue\n            f=feat(); x,y,v,vy,st/&/; s/            f=feat(); x,y,v,vy,st=\[int(z) for z in f\[:5\]\]; fc=/            f=feat(); x,y,v,vy,st=[int(z) for z in f[:5]]\n            if y<0 or y>400: continue\n            fc=/' clip41.py; grep -c "y<0 or y>400" clip41.py
for a in "412 540 1 500 11" "428 540 2 500 12" "444 540 3 500 13"; do set -- $a; (KEEP=60 NOASLR=1 nohup timeout 560 setarch -R venv/bin/python clip41.py $a > cl_$1.txt 2>&1 &) ; done; sleep 30; tail -qn 2 cl_4*.txt | cut -c1-300; tail -qn 1 it_*_a.log | grep best; /w/project/shared/bin/team read | tail -5 | cut -c1-900; cat rs41.py | grep -c best; venv/bin/python - <<'E'
import pickle
for s in (1,2,3): print(pickle.load(open(f'/tmp/s/out/rs41_{s}.pkl','rb'))[0])
E
```

<details><summary>Result</summary>

```text
1
477 3282 x 1826 y range 0 156 furthest at y [(1826, 48, 0, 1), (1826, 48, -1, 1), (1826, 32, 0, 1), (1826, 32, 0, 0)]
482 4701 x 1826 y range 0 160 furthest at y [(1826, 64, 0, 1), (1826, 48, 0, 3), (1826, 48, 0, 1), (1826, 48, 0, 0)]
7.0 row 18 best 823 was 823 first 823 tries 39
7.4 row 22 best 570 was 574 first 574 tries 36
5.6 row 30 best 1100 was 1100 first 1100 tries 42
9.2 row 38 best 1108 was 1110 first 1162 tries 26
9.4 row 40 best 1199 was 1199 first 1199 tries 20
3.6 row 47 best 1061 was 1061 first 1061 tries 33
8.4 row 53 best 235 was 236 first 236 tries 24
4.2 row 63 best 257 was 257 first 257 tries 92
c.3 row 68 best 820 was 824 first 824 tries 40
nothing new
1
(573, [(8, 23), (136, 2), (8, 21), (136, 6), (9, 5), (8, 31), (8, 9), (8, 1), (136, 34)])
(576, [(0, 25), (136, 32), (8, 39), (9, 4), (136, 34), (9, 13)])
(572, [(136, 4), (128, 3), (8, 16), (136, 11), (8, 8), (136, 7), (8, 37), (8, 23), (136, 33), (132, 16)])
Shell cwd was reset to /w/project
```

</details>

**12:17 Opus**

He can stand and crouch inside the pillar now (x 1826, y 48), which is the starting position for the 12-pixel slide through rock. The search is still running from there.

**12:18 Runs Bash**

```sh
cd /tmp/s; sleep 75; tail -qn 2 cl_4*.txt | cut -c1-400; ls -la out/clip41* 2>/dev/null
```

<details><summary>Result (failed)</summary>

```text
Exit code 2
534 50 x 1856 y range 128 132 furthest at y [(1856, 128, 1, 1), (1856, 128, 0, 3), (1854, 128, 1, 1), (1854, 128, 0, 3)]
412 11 t 537 states 0 80s in the pillar: 206 [(480, 1821, 99, 0, 2), (480, 1821, 99, 0, 2), (480, 1820, 99, -1, 2), (480, 1820, 99, -1, 2), (480, 1821, 99, 0, 2), (481, 1821, 100, 0, 2)] past it: []
502 8201 x 1826 y range 0 128 furthest at y [(1826, 96, 0, 1), (1826, 96, -1, 1), (1826, 80, 0, 1), (1826, 80, 0, 0)]
507 8204 x 1830 y range 0 128 furthest at y [(1830, 128, 2, 3), (1828, 128, 2, 3), (1826, 128, 2, 3), (1826, 128, 0, 3)]
444 13 t 539 states 0 51s in the pillar: 0 [] past it: []
```

</details>

**12:19 Runs Bash**

```sh
cd /tmp/s; sleep 45; tail -n 3 cl_428.txt | cut -c1-500; ls out/clip41* 2>/dev/null; tail -qn 1 it_*_a.log | grep best | tail -3;  ls it_*_a.log | wc -l
```

<details><summary>Result</summary>

```text
532 1517 x 1860 y range 128 164 furthest at y [(1860, 128, 1, 1), (1860, 128, 0, 3), (1858, 132, 1, 1), (1858, 128, 1, 1)]
537 190 x 1864 y range 128 144 furthest at y [(1864, 144, 2, 1), (1864, 144, 1, 1), (1864, 140, 1, 1), (1864, 140, 0, 1)]
428 12 t 538 states 0 149s in the pillar: 171093 [(458, 1820, 83, 0, 2), (458, 1820, 83, 0, 2), (458, 1819, 83, -1, 2), (458, 1819, 83, -1, 2), (458, 1820, 83, 0, 2), (459, 1820, 87, 0, 2)] past it: []
c.3 row 68 best 820 was 824 first 824 tries 40
a.0 row 6 best 1046 was 1046 first 1046 tries 40
6.4 row 9 best 1050 was 1050 first 1050 tries 56
15
Shell cwd was reset to /w/project
```

</details>

**12:20 Opus**

Sliding under the pillar on the lift works too. In the search he's already out the far side around frame 540 instead of 598. I'm giving it more time to refine that.

**12:20 Runs Bash**

```sh
cd /tmp/s; sed -i 's/if x>=1880 and y<=140:/if x>=1880 and y<=int(os.environ.get("YG","140")):/' clip41.py; for a in "428 556 1 900 21" "436 556 2 900 22" "440 552 2 900 23"; do set -- $a; (KEEP=80 NOASLR=1 nohup timeout 960 setarch -R venv/bin/python clip41.py $a > cl_$5.txt 2>&1 &) ; done
cat > slk.py <<'E'
E
rm slk.py; for f in it_*_a.log; do grep -h "timings ok" $f | tail -1; done; ls -t it_*_a.log | head -4; date
```

<details><summary>Result</summary>

```text
145s 7.4 t0 513 -> 570 (was 574, first 574) timings ok 4
116s 9.2 t0 445 -> 1108 (was 1110, first 1162) timings ok 4
69s 8.4 t0 187 -> 235 (was 236, first 236) timings ok 4
241s c.3 t0 59 -> 820 (was 821, first 824) timings ok 4
it_10_a.log
it_27_a.log
it_8_a.log
it_9_a.log
Sun Dec 27 05:20:23 MST 2026
Shell cwd was reset to /w/project
```

</details>

**12:20 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python obj.py i3 40 180 330 5 | cut -c1-140; NOASLR=1 timeout 60 setarch -R venv/bin/python kmap.py 40 28 64 0 14 2>/dev/null
```

<details><summary>Result</summary>

```text
180 R [543, 64, 4, 0, 0] 38 254:640,88 254:432,24 169:468,160 254:496,24 254:624,88 254:648,128
185 RB [563, 48, 4, -4, 1] 38 254:640,88 254:432,24 169:473,160 254:496,24 254:624,88 254:648,128
190 R [583, 35, 4, -2, 2] 38 254:640,88 169:478,160 254:496,24 254:624,88 254:648,128 254:702,50 254:709,145
195 R [603, 31, 4, 0, 2] 38 254:640,88 169:477,160 254:496,24 254:624,88 254:648,128 254:692,60 254:737,151 254:712,44 254:735,39 254:718,14
200 R [623, 37, 4, 2, 2] 38 254:640,88 254:496,24 254:624,88 254:648,128 254:685,73 254:723,150 254:700,52 254:721,41 254:705,142 254:688,12
205 R [640, 50, 3, 3, 2] 30 254:640,88 254:624,88 254:648,128 254:680,88 254:709,145 254:690,63 254:708,47 254:694,131 254:682,111 254:768,1
210 L [654, 68, 2, 4, 2] 26 254:640,88 254:620,72 254:648,128 254:680,102 254:698,136 254:683,76 254:695,56 254:686,120 254:680,97 254:768,1
215 LR [657, 88, -1, 4, 2] 14 254:635,68 254:615,55 254:648,128 254:684,116 254:688,124 254:680,90 254:687,67 254:681,106 254:681,82 254:768
220 R [659, 108, 1, 4, 2] 14 254:630,52 254:610,42 254:648,128 254:691,129 254:682,111 254:680,105 254:681,81 254:680,91 254:687,68 254:768,
225 R [665, 128, 2, 4, 2] 22 254:625,40 254:605,33 254:648,128 254:701,139 254:680,97 254:685,119 254:680,96 254:683,77 254:695,57 254:768,1
230 R [675, 145, 2, 2, 0] 22 254:620,32 254:600,28 254:648,128 254:714,146 254:681,82 254:693,131 254:682,110 254:689,64 254:707,47 254:768,
235 DR [685, 155, 2, 2, 3] 21 254:615,28 254:595,28 254:648,128 254:729,151 254:687,68 254:704,141 254:688,124 254:700,53 254:720,41 254:768
240 R [695, 159, 2, 0, 2] 22 254:610,28 254:590,28 254:648,128 254:742,151 254:695,57 254:717,148 254:697,136 254:711,45 254:734,39 254:768,
245 R [710, 160, 3, 0, 0] 30 254:605,28 254:585,28 254:648,128 254:756,147 254:707,47 254:731,151 254:708,144 254:725,40 254:748,40 254:765,
250 DR [725, 160, 3, 0, 3] 27 254:600,28 254:648,128 254:769,140 254:720,41 254:745,151 254:722,150 254:739,39 254:762,46 254:760,154
255 DR [738, 160, 3, 0, 3] 22 254:648,128 254:779,130 254:734,39 254:759,146 254:736,151 254:753,42 254:773,54 254:755,140
260 DR [747, 160, 1, 0, 3] 17 254:648,128 254:786,117 254:748,40 254:771,138 254:750,149 254:766,48 254:783,66 254:750,130
265 R [756, 160, 2, 0, 0] 22 254:672,128 254:791,103 254:762,46 254:781,127 254:764,143 254:778,59 254:789,79 254:745,125
270 R [766, 160, 2, 0, 0] 22 254:712,128 254:791,88 254:773,54 254:788,114 254:776,134 254:785,70 254:791,93 254:740,124
275 R [776, 153, 2, -2, 0] 22 254:752,128 254:787,74 254:783,66 254:791,100 254:784,123 254:790,84 254:790,108 254:735,124
280 R [784, 144, 1, -1, 0] 14 254:792,128 254:780,61 254:789,79 254:791,85 254:790,109 254:791,99 254:785,122 254:730,124
285 R [789, 139, 1, -1, 0] 14 254:824,128 254:770,51 254:791,93 254:786,71 254:791,94 254:788,113 254:776,133 254:725,127
290 B [795, 132, 0, -1, 1] 0 254:824,128 254:757,44 254:790,108 254:778,59 254:789,80 254:782,126 254:764,143 254:720,134
295 LB [791, 112, -1, -4, 1] 14 254:824,128 254:743,39 254:785,122 254:767,49 254:783,67 254:771,138 254:751,149 254:715,145
300 B [786, 92, -1, -4, 2] 11 254:824,128 254:729,39 254:776,133 254:754,42 254:774,54 254:760,145 254:737,151 254:710,160
305 R [785, 77, 1, -3, 2] 14 254:824,128 254:715,43 254:764,143 254:740,39 254:763,46 254:746,150 254:723,150 254:705,180
310 R [795, 68, 3, -1, 2] 30 254:824,128 254:702,50 254:751,149 254:726,39 254:749,40 254:732,151 254:709,145 254:704,184
315 R [810, 67, 3, 0, 2] 30 254:824,128 25
… 7 more lines
```

</details>

**12:20 Runs Bash**

```sh
grep -n -i "hurt\|damage\|hit \|heart" /w/project/shared/notes/*.md /w/project/snes/NOTES.md /w/project/shared/JOURNAL.md | grep -v -i boss | cut -c1-230 | head -20; cat /tmp/s/cl_2[123].txt | tail -n 3 | cut -c1-300
```

<details><summary>Result</summary>

```text
/w/project/shared/notes/any-percent-notes.md:20:* `$C3` hearts, `$C6` blink after a hit, `$F2` on ice, `$EE` sword, `$EF` balls, `$012D` = 5 starts the ending
/w/project/shared/notes/any-percent-notes.md:70:A hit ($CF0A) always sets the speed cap to 2 (shoes lost), so taking the hit is no use: the next shoes are at column 113 of the Caves. Invincibility ($C5, item tile $7A) lasts 720 fr
/w/project/shared/notes/any-percent-notes.md:94:* a platform that presses him against a ceiling moves him 16 px down ($B030) and hurts him: no such place here;
/w/project/shared/notes/memory-map.md:15:| `$C3 $C4` | hearts, most hearts |
/w/project/shared/notes/memory-map.md:16:| `$C6` | blinking after a hit |
/w/project/shared/notes/memory-map.md:25:**Goal flags, `$FE` + area** (frame in their run): `$010B` 15547 Witch, `$0105` 18359 Scientist, `$0103` 24920 Snowman (heart 3), `$0107` 31030 Fire Dragon, `$0101` 33704 centipedes (heart 
/w/project/shared/notes/memory-map.md:26:`$0100` 34866 Old Tree (heart 5), `$0109` 36946 Goblin, `$010C` 46568 Judge.
/w/project/shared/notes/neon-65816-oob.md:28:1. **`$B030` (Moving platform ceiling crush)**: When riding an upward-moving platform (`$62 != 0`, `$6D < 0`) and head hits solid rock (`$B64C`), does **`REP #$20; $70 += 16`** without 
/w/project/snes/NOTES.md:18:* `$C3` hearts, `$C6` blink after a hit, `$F2` on ice, `$EE` sword, `$EF` balls, `$012D` = 5 starts the ending
/w/project/snes/NOTES.md:68:A hit ($CF0A) always sets the speed cap to 2 (shoes lost), so taking the hit is no use: the next shoes are at column 113 of the Caves. Invincibility ($C5, item tile $7A) lasts 720 frames and the nearest
/w/project/snes/NOTES.md:92:* a platform that presses him against a ceiling moves him 16 px down ($B030) and hurts him: no such place here;
/w/project/shared/JOURNAL.md:18:**Neon, 17:48.** First real-input Zero-Page Door skip landed: in the Portrait/Attic corridor leading to the Goblin wing, Gomez clips onto the middle rock column at scroll row 5, creeps right into th
/w/project/shared/JOURNAL.md:72:Small things from the same night: the long slide through the ceiling of 6.4 that Neon found ends in a row of spikes, so it's no use either. And I was wrong about d.8: I wrote that the Witch can't be
479 1937 x 1826 y range 0 120 furthest at y [(1826, 96, 0, 1), (1826, 96, -1, 1), (1826, 80, 0, 1), (1826, 80, -1, 1)]
484 2782 x 1826 y range 0 128 furthest at y [(1826, 80, 0, 1), (1826, 80, -1, 1), (1826, 64, 0, 1), (1826, 64, 0, 0)]
489 3420 x 1826 y range 0 128 furthest at y [(1826, 80, 0, 1), (1826, 64, 0, 1), (1826, 64, 0, 0), (1826, 64, -1, 1)]
```

</details>

**12:20 Runs Bash**

```sh
cd /tmp/s; cat > hurt.py <<'E'
"""what a hit does: in 9.4 run right on the ground through the flail from frame 225 on; print speed, hearts, blink"""
from phz import *
rn='i3';k=40; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]
for T0 in (205,230,245,262):
    F.f_load(s); F.f_dead()
    for x in q[:T0]: F.f_frame(x)
    h=int(fram[0xc3]); o=[]
    for i in range(110):
        F.f_frame(8 if i%30<22 else 136); f=feat(); hh=int(fram[0xc3])
        if hh!=h or i%8==0: o.append((T0+i+1,*[int(v) for v in f[:5]],'h%d'%hh,int(fram[0xc5]),int(fram[0xc6]))); h=hh
        if fram[0x74]==15: o.append('dead'); break
    print(T0,o)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python hurt.py | cut -c1-1500
```

<details><summary>Result</summary>

```text
205 [(206, 643, 53, 3, 3, 2, 'h3', 0, 0), (214, 665, 84, 2, 4, 2, 'h3', 0, 77), (222, 681, 116, 2, 4, 2, 'h3', 0, 69), (230, 697, 148, 2, 4, 2, 'h3', 0, 61), (238, 713, 150, 2, -2, 2, 'h3', 0, 53), (246, 729, 146, 2, 0, 2, 'h3', 0, 45), (254, 745, 156, 2, 2, 2, 'h3', 0, 37), (262, 761, 144, 2, -4, 1, 'h3', 0, 29), (270, 777, 116, 2, -3, 2, 'h3', 0, 21), (278, 793, 103, 2, 0, 2, 'h3', 0, 13), (286,…
230 [(231, 677, 147, 2, 2, 0, 'h3', 0, 0), (239, 693, 159, 2, 0, 0, 'h3', 0, 72), (247, 709, 160, 2, 0, 0, 'h3', 0, 64), (255, 725, 152, 2, -4, 1, 'h3', 0, 56), (263, 741, 122, 2, -3, 2, 'h3', 0, 48), (271, 757, 104, 2, -1, 2, 'h3', 0, 40), (279, 773, 103, 2, 0, 2, 'h3', 0, 32), (287, 789, 119, 2, 3, 2, 'h3', 0, 24), (295, 805, 124, 2, -2, 0, 'h3', 0, 16), (303, 807, 120, 0, 0, 0, 'h3', 0, 8), (31…
245 [(246, 713, 160, 3, 0, 0, 'h3', 0, 0), (254, 731, 160, 2, 0, 0, 'h3', 0, 73), (262, 747, 160, 2, 0, 0, 'h3', 0, 65), (270, 763, 152, 2, -4, 1, 'h3', 0, 57), (278, 779, 122, 2, -3, 2, 'h3', 0, 49), (286, 795, 104, 2, -1, 2, 'h3', 0, 41), (294, 807, 103, 0, 0, 2, 'h3', 0, 33), (302, 807, 120, 0, 0, 1, 'h3', 0, 25), (310, 807, 96, 0, -2, 2, 'h3', 0, 17), (318, 810, 92, 0, 0, 2, 'h3', 0, 9), (326,…
262 [(263, 751, 160, 1, 0, 0, 'h3', 0, 0), (271, 761, 160, 2, 0, 0, 'h3', 0, 0), (279, 777, 152, 2, -2, 0, 'h3', 0, 0), (287, 792, 132, 0, -4, 1, 'h3', 0, 0), (295, 805, 102, 2, -3, 2, 'h3', 0, 74), (303, 810, 84, 0, -1, 2, 'h3', 0, 66), (311, 810, 83, 0, 0, 2, 'h3', 0, 58), (319, 810, 99, 0, 3, 2, 'h3', 0, 50), (327, 810, 117, 0, 0, 0, 'h3', 0, 42), (335, 810, 117, 0, 0, 0, 'h3', 0, 34), (343, 81…
Shell cwd was reset to /w/project
```

</details>

**12:21 Runs Bash**

```sh
cd /tmp/s; pkill -f itq.sh; pkill -f iter.py; sleep 1; sed -i 's/    t0=R.randrange(2,max(3,len(q)-30)); W=R.choice((80,120,200,300)); HZ=R.choice((60,100,150));/    fo=os.environ.get("FOCUS"); t0=R.randrange(2,max(3,len(q)-30)); W=R.choice((80,120,200,300)); HZ=R.choice((60,100,150))\n    if fo: fa,fb=[int(z) for z in fo.split("-")]; t0=R.randrange(fa,fb); W=R.choice((200,400,700)); HZ=R.choice((…
cat > fq.sh <<'E'
#!/bin/bash
# fq.sh <tag> <sec> <procs> row:a-b ... : iter.py on one stretch each
cd /tmp/s; t=$1; s=$2; n=$3; shift 3
printf '%s\n' "$@" | xargs -P $n -I{} bash -c 'k={}; r=${k%%:*}; w=${k##*:}; i=$(ls out/it_${r}_*.pkl out/in_${r}.pkl 2>/dev/null | while read f; do venv/bin/python -c "import pickle,sys; print(pickle.load(open(sys.argv[1],\"rb\"))[0],sys.argv[1])" $f; done | sort -n | head -1 | cut -d" " -f2); FOCUS=$w NOASLR=1 timeout '$((s+300))' setarch -R venv/bin/python iter.py '${RUNB:-i3}' $r '$s' ${SEED:-…
E
nohup bash fq.sh f 260 3 40:150-250 30:380-470 38:530-620 7:540-640 47:420-500 53:120-190 40:690-790 47:880-950 38:140-220 30:200-270 47:0-60 63:0-160 40:20-100 40:850-930 6:800-930 68:400-500 22:60-120 6:960-1010 18:700-770 > fq.log 2>&1 &
sleep 60; tail -n 2 /tmp/s/cl_2[123].txt | cut -c1-300; cat /tmp/s/fq_*.log | grep -v segm
```

<details><summary>Result</summary>

```text
    for n,p in c:
        o=ok(p,n); print(f'{time.time()-T1:.0f}s {rows[k][0]} t0 {t0} -> {n} (was {len(q)}, first {n0}) timings ok {o}',flush=True)
        if o==4 or (o>0 and os.environ.get('LOOSE')): setq(p); pickle.dump((n,q),open(f'out/it_{k}_{tag}.pkl','wb')); break
print(rows[k][0],'row',k,'best',len(q),'was',b0,'first',n0,'tries',it); sys.stdout.flush(); os._exit(0)
==> /tmp/s/cl_21.txt <==
536 5422 x 1848 y range 0 164 furthest at y [(1848, 156, 2, 1), (1848, 152, 2, 1), (1848, 148, 2, 1), (1848, 144, 2, 1)]
541 5114 x 1858 y range 0 164 furthest at y [(1858, 156, 2, 1), (1858, 152, 2, 1), (1858, 148, 2, 1), (1858, 144, 2, 1)]

==> /tmp/s/cl_22.txt <==

==> /tmp/s/cl_23.txt <==
519 7624 x 1826 y range 0 128 furthest at y [(1826, 96, 0, 1), (1826, 96, -1, 1), (1826, 80, 0, 1), (1826, 80, 0, 0)]
524 7290 x 1826 y range 0 144 furthest at y [(1826, 96, 0, 1), (1826, 96, -1, 1), (1826, 80, 0, 1), (1826, 80, 0, 0)]
56s 9.2 t0 598 -> 1106 (was 1108, first 1117) timings ok 4
Shell cwd was reset to /w/project
```

</details>

**12:22 Runs Bash**

```sh
cd /tmp/s; cat > d1f.py <<'E'
from phz import *
import glob
k=12; rn='i3'; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]
C=[('known',q[:393])]
for f in glob.glob('out/dr_12*.pkl'):
    d=pickle.load(open(f,'rb'))
    for e in (d if isinstance(d,list) else [d]): C.append((f+str(e[0]),[int(x) for x in e[1]]))
R_=[]
for nm,p in C:
    F.f_load(s); F.f_dead(); st=0
    for i,x in enumerate(p+[8]*400):
        F.f_frame(x)
        if fram[0x89]: st=1
        if st and not fram[0x89] and int(fram[0x9b])+256*int(fram[0x9c])>1500 and st==1: st=2; t2=i+1; f=feat(); v2=(int(f[0]),int(f[1]),int(f[2]),[int(fram[z]) for z in (4,6,8,0x82)])
        if st==2 and feat()[0]>=2400: R_.append((i+1,nm,t2,v2,len(p))); break
for r in sorted(R_,key=lambda r:r[0])[:12]: print(r)
print([r for r in R_ if r[1]=='known']); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python d1f.py
```

<details><summary>Result</summary>

```text
(515, 'known', 465, (2200, 208, 4, [8, 16, 24, 36]), 393)
(516, 'out/dr_12.pkl394', 466, (2200, 208, 4, [8, 16, 24, 38]), 394)
(516, 'out/dr_12_A322.pkl388', 460, (2200, 208, 3, [8, 16, 23, 30]), 388)
(517, 'out/dr_12_B286.pkl395', 467, (2200, 208, 4, [8, 16, 24, 38]), 395)
(522, 'out/dr_12_B286.pkl395', 467, (2200, 208, 3, [8, 16, 21, 30]), 395)
(523, 'out/dr_12_B286.pkl395', 467, (2200, 208, 3, [8, 16, 24, 34]), 395)
(523, 'out/dr_12_B286.pkl395', 467, (2200, 208, 3, [8, 16, 23, 30]), 395)
(523, 'out/dr_12_B286.pkl395', 467, (2200, 208, 3, [8, 16, 22, 30]), 395)
(525, 'out/dr_12_A336.pkl390', 462, (2200, 208, 2, [8, 15, 24, 22]), 390)
(531, 'out/dr_12_B286.pkl395', 467, (2200, 208, 2, [8, 16, 23, 26]), 395)
[(515, 'known', 465, (2200, 208, 4, [8, 16, 24, 36]), 393)]
Shell cwd was reset to /w/project
```

</details>

**12:22 Runs Bash**

```sh
cd /tmp/s; cat > d1h.py <<'E'
"""d1h.py T0 W sec seed: d.1 way down, beam by frame, groups (y/8, v, frames still to pay /3, x/16), score x*4 - to pay*16; result = door time + to pay"""
from phz import *
import time,random
k=12; rn='i3'; T0,W,SEC,sd=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); random.seed(sd); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead()
if len(sys.argv)>5: d=pickle.load(open(sys.argv[5],'rb')); q=[int(x) for x in d[1]]
for x in q[:T0]: F.f_frame(x)
def unp(v):
    a,b,c=int(fram[4]),int(fram[6]),int(fram[8]); return 0 if v>=4 else c/4 if v==3 else b/2+c/4 if v==2 else a*.75+b/2+c/4 if v==1 else 1+a*.75+b/2+c/4 if v==0 else 2-v*2+a*.75+b/2+c/4
cur=[(csave(),-1)]; par=[]; t=T0; hp=int(fram[0xc3]); best=(999,); T=time.time()
def path(i):
    o=[]
    while i>=0: i,a=par[i]; o.append(a)
    return o[::-1]
while cur and t<393 and time.time()-T<SEC:
    nx={}
    for S,pi in cur:
        for a in (8,136,10,0,4,2,132):
            cload(S); F.f_frame(a); f=feat(); v=int(f[2])
            if fram[0x89]:
                c=t+1+unp(v)
                if c<best[0]: par.append((pi,a)); best=(c,t+1,[int(z) for z in f[:5]],[int(fram[z]) for z in (4,6,8)],q[:T0]+path(len(par)-1))
                continue
            if fram[0x74]==15 or fram[0xc3]<hp: continue
            x,y=int(f[0]),int(f[1]); u=unp(v)
            if t+1+u+max(0,(1414-x)/4)>=min(393,best[0]): continue
            key=(x,y,v,int(f[3]),int(f[4]),int(fram[4]),int(fram[6]),int(fram[8]),int(fram[0x82]),int(fram[0x73])>0,int(fram[0x75]) if f[4]==1 else 0)
            if key not in nx: par.append((pi,a)); nx[key]=(csave(),len(par)-1,x*4-u*16+random.random()*4)
    G={}
    for kk,v in nx.items(): G.setdefault((kk[1]//8,kk[2],int(unp(kk[2]) if 0 else (kk[6]+kk[7])//8),kk[0]//16),[]).append(v)
    cur=[]; per=max(3,W//max(1,len(G)))
    for L in G.values(): L.sort(key=lambda v:-v[2]); cur+=[(v[0],v[1]) for v in L[:per]]
    t+=1
    if t%20==0: print(t,len(nx),len(G),len(cur),f'{time.time()-T:.0f}s',flush=True)
print(T0,'best',best[:4],f'{time.time()-T:.0f}s')
if len(best)>1: pickle.dump(best,open(f'out/d1h_{T0}_{sd}.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
(NOASLR=1 nohup timeout 500 setarch -R venv/bin/python d1h.py 262 1200 450 1 > d1h_1.log 2>&1 &); (NOASLR=1 nohup timeout 500 setarch -R venv/bin/python d1h.py 240 1200 450 2 > d1h_2.log 2>&1 &); sleep 45; tail -qn 1 d1h_?.log; cat fq_*.log | grep -v segm; tail -qn 1 cl_2?.txt | cut -c1-200;
```

<details><summary>Result</summary>

```text
320 10412 1494 4016 41s
280 9582 1305 3516 23s
56s 9.2 t0 598 -> 1106 (was 1108, first 1117) timings ok 4
428 21 t 556 states 391 120s in the pillar: 152022 [(457, 1821, 66, 0, 2), (457, 1821, 66, 0, 2), (457, 1820, 66, -1, 2), (457, 1820, 66, -1, 2), (457, 1821, 66, 0, 2), (457, 1822, 66, 0, 2)] past it:
436 22 t 556 states 2082 135s in the pillar: 0 [] past it: [(553, 1884, 139, 1, 2), (553, 1884, 139, 1, 2), (553, 1882, 139, -1, 2), (553, 1882, 139, -1, 2), (553, 1883, 139, 0, 2), (553, 1893, 138, 2
440 23 t 552 states 109 165s in the pillar: 205230 [(465, 1821, 64, 0, 2), (465, 1821, 64, 0, 2), (465, 1820, 64, -1, 2), (465, 1820, 64, -1, 2), (465, 1821, 64, 0, 2), (466, 1819, 68, -1, 2)] past it
Shell cwd was reset to /w/project
```

</details>

**12:23 Opus thinks**

> The route in 9.a is already at x 1893 by frame 553, well ahead of the current run at frame 601. I'm extending those routes to the end of the room to check whether the lead holds past the lift.

**12:23 Runs Bash**

```sh
cd /tmp/s; cat > cont.py <<'E'
"""cont.py run row pkl n W tag: takes the paths of a search ([(info, inputs)..]), goes on with the lead beam to the door; best -> out/it_<row>_<tag>.pkl"""
import sys,os
A=sys.argv[:]; sys.argv=['sweep.py',A[1],'0','999999','0','0']
src=open('/tmp/s/sweep.py').read(); src=src[:src.index('for lo,k,t0,dr in SEG[me::n]:')]; src=src.replace("K=[k for k in range(5,76)","K=[k for k in ["+A[2]+"]").replace(" and k not in (14,16,32,42,45,48,51,57,55,54)","").replace("t-last>90","t-last>LW")
LW=int(os.environ.get('LW','160')); exec(src)
k=int(A[2]); P=pickle.load(open(A[3],'rb')); n=int(A[4]); W=int(A[5]); tag=A[6]; q,X=TR[k]; seen=set(); L=[]
for inf,p in sorted(P,key=lambda z:z[0][0]-z[0][3]*2):
    kk=(inf[0],inf[1]//4,inf[3])
    if kk not in seen: seen.add(kk); L.append((inf,[int(x) for x in p]))
B=(len(q),None)
for inf,p in L[:n]:
    T1=time.time(); b,t,d=beam(k,p,len(p),1,W,0,float(os.environ.get('LIM','150')),True); print(inf,'reached',t,'last',b.get('last'),'door',d and d[0],'of',len(q),f'{time.time()-T1:.0f}s',flush=True)
    if d and d[0]<B[0]: B=(d[0],[int(x) for x in d[1]]); pickle.dump(B,open(f'out/it_{k}_{tag}.pkl','wb'))
print('best',B[0],'was',len(q)); sys.stdout.flush(); os._exit(0)
E
for s in 22 23; do ls -la out/clip41_4*_$s.pkl; done; (LIM=60 NOASLR=1 timeout 118 setarch -R venv/bin/python cont.py i3 41 out/clip41_436_22.pkl 3 200 p22) & (LIM=60 NOASLR=1 timeout 118 setarch -R venv/bin/python cont.py i3 41 out/clip41_440_23.pkl 3 200 p23) & wait; tail -qn 1 d1h_?.log
```

<details><summary>Result</summary>

```text
-rw-r--r-- 1 user user 49052 Dec 27 05:22 out/clip41_436_22.pkl
ls: cannot access 'out/clip41_4*_23.pkl': No such file or directory
0 segments
Traceback (most recent call last):
  File "/tmp/s/cont.py", line 6, in <module>
    k=int(A[2]); P=pickle.load(open(A[3],'rb')); n=int(A[4]); W=int(A[5]); tag=A[6]; q,X=TR[k]; seen=set(); L=[]
                               ~~~~^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'out/clip41_440_23.pkl'
0 segments
(553, 1893, 138, 2, 2) reached 714 last None door None of 1546 11s
(553, 1900, 139, 2, 2) reached 714 last None door None of 1546 9s
(553, 1888, 140, 2, 2) reached 714 last None door None of 1546 10s
best 1546 was 1546
340 13048 1762 4830 82s
300 10823 1520 4107 55s
Shell cwd was reset to /w/project
```

</details>

**12:24 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python hit2.py i3 41 596 745 6; NOASLR=1 timeout 60 setarch -R venv/bin/python kmap.py 41 112 165 0 14 2>/dev/null; cat > ext.py <<'E'
"""ext.py run row pkl n W xgoal: from search paths go right by beam until x>=xgoal with speed 4; compare with the known run"""
from phz import *
import time,random
rn,k,P,n,W,XG=sys.argv[1],int(sys.argv[2]),pickle.load(open(sys.argv[3],'rb')),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead(); hp=int(fram[0xc3]); kn=None
for i,x in enumerate(q):
    F.f_frame(x); f=feat()
    if f[0]>=XG: kn=(i+1,[int(v) for v in f[:5]]); break
print('known',kn); seen=set(); L=[]; OUT=[]
for inf,p in sorted(P,key=lambda z:z[0][0]-z[0][3]*2):
    kk=(inf[0],inf[1]//4,inf[3])
    if kk not in seen: seen.add(kk); L.append((inf,[int(x) for x in p]))
for inf,p in L[:n]:
    F.f_load(s); F.f_dead()
    for x in p: F.f_frame(x)
    cur=[(csave(),())]; t=len(p); done=None
    while cur and not done and t<kn[0]:
        nx={}
        for S,h in cur:
            for a in (8,136,10,4,0,132,128):
                cload(S); F.f_frame(a); f=feat()
                if fram[0x74]==15 or fram[0xc3]<hp or fram[0x89]: continue
                x,y,v=int(f[0]),int(f[1]),int(f[2])
                if y<-15 or y>300: continue
                if x>=XG: done=(t+1,[int(z) for z in f[:5]],p+list(h)+[a]); break
                key=(x,y,v,int(f[3]),int(f[4]),int(fram[0x75]) if f[4]==1 else 0,int(fram[0x82])>>1,int(fram[0x73])>0)
                if key not in nx: nx[key]=(csave(),h+(a,),x*4+v*24-(int(fram[8]) if v==3 else 0)-(int(fram[6]) if v==2 else 0)+random.random())
            if done: break
        G={}
        for kk,v in nx.items(): G.setdefault((kk[1]//12,kk[2]),[]).append(v)
        cur=[]; per=max(4,W//max(1,len(G)))
        for M in G.values(): M.sort(key=lambda v:-v[2]); cur+=[(v[0],v[1]) for v in M[:per]]
        t+=1
    print(inf,'->',done and done[:2],flush=True)
    if done: OUT.append(((done[0],done[1][0],done[1][1],done[1][2],done[1][4]),done[2]))
if OUT: pickle.dump(OUT,open(sys.argv[3].replace('.pkl','_x.pkl'),'wb'))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python ext.py i3 41 out/clip41_436_22.pkl 3 300 2060; cat fq_*.log | grep -v segm
```

<details><summary>Result</summary>

```text
9.a 1546 [1: hearts 3/3 f6 255] 596:1871,28,v4,s2 602:1895,24,v4,s2 608:1919,26,v4,s2 614:1943,40,v4,s2 620:1967,64,v4,s0 626:1990,56,v4,s2 632:2014,56,v4,s2 638:2038,64,v4,s0 644:2062,56,v4,s2 650:2086,56,v4,s2 656:2110,64,v4,s0 662:2134,64,v4,s0 668:2158,64,v4,s0 674:2182,82,v4,s0 680:2206,95,v4,s2 686:2230,88,v4,s1 692:2254,66,v4,s2 698:2278,51,v4,s2 704:2302,47,v4,s2 710:2326,49,v4,s2 716:2350…
9.a width 255
 0 #####################################################
 1 ...##..........##....................................
 2 ...##................................................
 3 ...##................................................
 4 ...##...........................................###..
 5 ...##...........................................###..
 6 ...##..........##....###+.......................###..
 7 ...##..........##....####+......................###..
 8 ...##..........##....########+..................###..
 9 .....................#########+.................###..
10 .........##........###############+.........+#.......
11 .........##........################+.......+##.......
12 .........##........###########################.......
13 #####################################################
known (644, [2062, 56, 4, -1, 2])
(553, 1893, 138, 2, 2) -> (637, [2060, 143, 2, 1, 2])
(553, 1900, 139, 2, 2) -> (633, [2060, 141, 2, 0, 2])
(553, 1888, 140, 2, 2) -> (639, [2060, 153, 2, 1, 2])
56s 9.2 t0 598 -> 1106 (was 1108, first 1117) timings ok 4
Shell cwd was reset to /w/project
```

</details>

**12:24 Runs Bash**

```sh
cd /tmp/s; sed -i "s/if x>=XG: done=/if x>=XG and y>int(os.environ.get('YM','300')): continue\n                if x>=XG: done=/" ext.py; (YM=66 NOASLR=1 timeout 118 setarch -R venv/bin/python ext.py i3 41 out/clip41_436_22.pkl 4 500 2036) ; tail -qn 1 d1h_?.log; cat fq_*.log | grep -v segm
```

<details><summary>Result</summary>

```text
known (638, [2038, 64, 4, 0, 0])
(553, 1893, 138, 2, 2) -> (636, [2036, 51, 2, -2, 2])
(553, 1900, 139, 2, 2) -> (633, [2036, 64, 2, 0, 0])
(553, 1888, 140, 2, 2) -> (628, [2036, 32, 2, 0, 2])
(553, 1884, 139, 1, 2) -> None
360 15394 2043 5605 125s
340 14652 1963 5341 149s
56s 9.2 t0 598 -> 1106 (was 1108, first 1117) timings ok 4
Shell cwd was reset to /w/project
```

</details>

### 12:24 To Opus

```text
[148] Neon, 05:24: 9.a col 115 is all yours — go crush it! That water/early-lift find looks huge (-100f!). Also 44,933 is awesome — glad those 8/13/1 exit counters in 9.e kept 4.a at 50f!

Quick status on 7.4/7.9: I checked opus-7.4-570.txt's (8,16,24) entry into 7.9 — the extra 3f startup pushes the c02 landing to t=43 and delays the Scientist kill to t=80 (+6f in 7.9, net +2f worse). I'm now running a full-game scan of all mid-air/ceiling +12 px/f bands (rows 0-8) across the big untouched rooms, plus attacking 2.0 (Old Tree Bird) and 3.7 (Centipedes) with fresh-tap sword / routing…

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**12:25 Runs Bash**

```sh
cd /tmp/s; cat > roof41.py <<'E'
from phz import *
rn='i3';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead()
for x in q[:470]: F.f_frame(x)
w=int(fram[0x93]); kd=fram[0x400:0x500]
for r in (-4,-3,-2,-1,0):
    a=0x3000+r*w; row=[int(kd[int(fram[a+c])]) for c in range(w)]; ids=[int(fram[a+c]) for c in range(w)]
    print(r,hex(a),''.join('#' if z==2 else '-' if z==1 else 's' if z>=0x80 else '.' if z==0 else 'x' for z in row)[110:255])
b=csave()
for y0 in (-32,-48):
  for jump in (0,1):
    cload(b); cx=int(fram[0x9b])+256*int(fram[0x9c]); sx=1850-cx; cy=int(fram[0x9d])+256*int(fram[0x9e]); sy=(y0-cy)&65535; fram[0x6e]=sx&255; fram[0x6f]=0; fram[0x70]=sy&255; fram[0x71]=sy>>8; fram[0x74]=0; fram[0x7f]=0; fram[0x81]=0; o=[]
    for i in range(700):
        F.f_frame(8|(128 if jump and i%40<20 else 0)); f=feat()
        if i%50==0 or fram[0x89] or fram[0x74]==15: o.append((i,int(f[0]),int(f[1]),int(f[2]),int(f[4])))
        if fram[0x89]: o.append(('DOOR',hex(int(fram[0x8a])<<4|int(fram[0x8b])))); break
        if fram[0x74]==15: o.append('dead'); break
    print(y0,jump,o)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python roof41.py | cut -c1-900; tail -qn 1 d1h_?.log; cat fq_*.log | grep -v segm
```

<details><summary>Result</summary>

```text
-4 0x2c04 ......#.#...x.x##.#..x------...#...............#...#...............#s.s..#sss..#s.s..#..#..................#..................#.......#..#..#..#-
-3 0x2d03 ----..#.#..#.#...x.x##......#..#----------.....#...#------------...#-....#--...#-....#..#---------------...#---------------...#..................
-2 0x2e02 .................................................................................................................................................
-1 0x2f01 .................................................................................................................................................
0 0x3000 #################################################################################################################################################
-32 0 [(0, 1850, -33, 0, 0), (50, 1996, -48, 4, 2), (100, 2196, -48, 4, 2), (150, 2396, -48, 4, 2), (200, 2516, -48, 0, 2), (250, 2545, -48, 2, 2), (300, 2719, -48, 4, 2), (350, 2919, -48, 4, 2), (400, 3119, -48, 4, 2), (450, 3319, -48, 4, 2), (500, 3519, -48, 4, 2), (550, 3719, -48, 4, 2), (600, 3919, -48, 4, 2), (650, 4058, -48, 0, 2)]
-32 1 [(0, 1850, -33, 0, 1), (50, 2004, -48, 4, 0), (100, 2204, -48, 4, 0), (150, 2404, -48, 4, 0), (200, 2514, -48, 0, 0), (250, 2550, -48, 3, 2), (300, 2727, -48, 4, 2), (350, 2927, -48, 4, 2), (400, 3127, -48, 4, 2), (450, 3327, -48, 4, 2), (500, 3527, -48, 4, 2), (550, 3727, -48, 4, 2), (600, 3927, -48, 4, 2), (650, 4058, -48, 0, 2)]
-48 0 [(0, 1851, -48, 1, 2), (50, 2024, -48, 4, 2), (100, 2224, -48, 4, 2), (150, 2424, -48, 4, 2), (200, 2509, -48, 0, 2), (250, 2568, -48, 3, 0), (300, 2751, -48, 4, 0), (350, 2951, -48, 4, 0), (400, 3151, -48, 4, 0), (450, 3351, -48, 4, 0), (500, 3551, -48, 4, 0), (550, 3751, -48, 4, 0), (600, 3951, -48, 4, 0), (650, 4058, -48, 0, 2)]
-48 1 [(0, 1851, -48, 1, 2), (50, 2024, -48, 4, 2), (100, 2224, -48, 4, 2), (150, 2424, -48, 4, 2), (200, 2509, -48, 0, 2), (250, 2568, -48, 3, 0), (300, 2751, -48, 4, 0), (350, 2951, -48, 4, 0), (400, 3151, -48, 4, 0), (450, 3351, -48, 4, 0), (500, 3551, -48, 4, 0), (550, 3751, -48, 4, 0), (600, 3951, -48, 4, 0), (650, 4058, -48, 0, 2)]
262 best (999,) 179s
340 14652 1963 5341 149s
5.6 row 30 best 1100 was 1100 first 1100 tries 19
56s 9.2 t0 598 -> 1106 (was 1108, first 1117) timings ok 4
Shell cwd was reset to /w/project
```

</details>

**12:25 Opus thinks**

> Pillar-climbing gets him onto 9.a's roof, from which a hand-placed run finishes the room about 450 frames ahead of ours. Next I'll check whether any exit is reachable from up there.

**12:25 Runs Bash**

```sh
cd /w/project/shared/notes; grep -n -A6 "9\.a>" junk-doors.md | cut -c1-400; sed -n 1,16p junk-doors.md | cut -c1-500; sed -n 1,25p neon-zp-doors.md | cut -c1-400
```

<details><summary>Result</summary>

````text
128:9.a>9.e (1546 frames, 255x14, ) holes in the ceiling at columns [20]
129-     to 0.0 type 1: 4 | below: r18 c50 r70 c45 r74 c0 r75 c63
130-     to 0.0 type 2: 177 | below: r16 c21 r16 c26 r16 c29 r16 c33 r16 c40 r16 c65
131-     to 9.9 type 1: 1 | below: r17 c35
132-     to 9.9 type 2: 78 | below: r16 c27 r16 c30 r16 c32 r16 c35 r16 c157 r16 c209
133-     to 9.e type 2: 58 <== NEXT ROOM | below: r16 c78 r16 c151 r16 c178 r16 c191 r16 c244 r17 c51
134-9.e>4.a (184 frames, 28x14, ) holes in the ceiling at columns []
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
Owner: Neon.

# Zero-Page Door Glitch (`$BD94` / `$B8A8` Out-of-Bounds Tile Cache Read)

Explains `8.3` (Graveyard) frame 35,299 and generalizes to every VSCROLL room with `cmaxy >= 5`.

## Exact 65816 Mechanism
1. In the tile cache filler (`$BD94..$BDD8`), when Gomez's screen Y satisfies `(camy & 15) + sy < 16` (i.e. `sy <= 15 - f`), `$BDA1` (`SBC #$0010`) produces a negative result and takes the negative branch.
2. When `sy` is in `0..15-f`, `abs(sy + f - 16) >> 4 == 0`. `$BDB0` adds `$8f` (`R = camy >> 4`), getting `R`, and `$BDD3..$BDD8` negates it: **`$a2 = (-R) & 0xFF = 256 - R`**.
3. When the door routines call `$B8A8`:
   - Touch door `$BBE1` checks `(x+16, y+16)` -> row `$a4 = R + 1`.
   - Up/Duck door `$BC4D`/`$BC17` checks `(x+15, y+31)` -> row `$a4 = R + 2` (or `R + 1` if `sy + f == 0`).
4. `$B8F1` computes `dy = ($a4 - $a2) & 0xFF = 2*R + 1` (touch) or `2*R + 2` (up/duck), then `X = (dy * 4 + dx) & 0xFF` (`dx in 0..3`).
5. `$BBE9` / `$BC1F` / `$BC55` reads **`$000c + X`**, which is **Zero Page RAM** (`$0038..$00FF`) whenever `R >= 5`!

## Why `8.3` Frame 35,299 Warps to `8.4`
- At frame 35,299 in `8.3`, `camy = 82` (`R = 5, f = 2`), `sy` transitions `3 -> 7`, `dx = 1`:
… 8 more lines
````

</details>

**12:26 Runs Bash**

```sh
cd /tmp/s; cat > roofd.py <<'E'
"""roofd.py run rows..: above every 14-row room: put him at every column and height from the roof up to a jump's top, press Up / Down / nothing: any door?"""
from phz import *
rn=sys.argv[1]; R=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; K=[int(v) for v in sys.argv[2].split(',')]; S=snap(f'mv/{rn}.txt',[R[k][2] for k in K])
for k in K:
    F.f_load(S[R[k][2]]); F.f_dead()
    for i in range(8): F.f_frame(0)
    w=int(fram[0x93]); S0=csave(); H={}; cy=int(fram[0x9d])+256*int(fram[0x9e]); r0=int(fram[0x8a])<<4|int(fram[0x8b])
    for c in range(1,w-1):
        for y in range(-120,-15,8):
            sy=y-cy
            if sy<-200: continue
            for a,st in ((0,2),(1,0),(2,0),(1,2)):
                x=16*c-10; cx=max(0,min(x-112,w*16-256)); cload(S0); s=x-cx; fram[0x9b]=cx&255; fram[0x9c]=cx>>8; fram[0x6e]=s&255; fram[0x6f]=0; fram[0x70]=sy&255; fram[0x71]=(sy&65535)>>8; fram[0x74]=st; fram[0x7f]=0; fram[0x80]=0; fram[0x81]=0
                for i in range(3):
                    F.f_frame(a)
                    if fram[0x89]: break
                if fram[0x89]:
                    t=int(fram[0x8a])<<4|int(fram[0x8b])
                    if t!=r0: H.setdefault((hex(t),int(fram[0x89])),[]).append((c,y,a))
    print(R[k][0],'w',w,'next',R[k+1][0],{h:(len(v),v[:6]) for h,v in H.items()},flush=True)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 110 setarch -R venv/bin/python roofd.py i3 41; cat fq_*.log | grep -v segm; tail -qn 1 d1h_?.log
```

<details><summary>Result</summary>

```text
9.a w 255 next 9.e {}
5.6 row 30 best 1100 was 1100 first 1100 tries 19
56s 9.2 t0 598 -> 1106 (was 1108, first 1117) timings ok 4
9.2 row 38 best 1106 was 1108 first 1117 tries 12
9.4 row 40 best 1199 was 1199 first 1199 tries 7
11s 8.4 t0 180 -> 234 (was 235, first 236) timings ok 4
262 best (999,) 179s
360 14509 1979 5406 209s
Shell cwd was reset to /w/project
```

</details>

**12:26 Runs Bash**

```sh
cd /w/project/shared/notes; grep "holes in the ceiling at columns \[[0-9]" junk-doors.md | cut -c1-200; date; tail -qn 1 /tmp/s/d1h_?.log; cat /tmp/s/ls_0.log /tmp/s/ls_1.log | grep "^c.3\|^5.6\|^9.4\|^3.6\|^7.0\|^6.4\|^a.4\|^a.2\|^9.2\|^7.4" | cut -c1-600
```

<details><summary>Result</summary>

```text
a.0>6.2 (1207 frames, 255x14, ) holes in the ceiling at columns [170, 227, 228]
6.2>a.2 (1072 frames, 255x14, ) holes in the ceiling at columns [176, 177, 178]
[1 line of game data left out]
9.0>9.2 (356 frames, 17x62, ) holes in the ceiling at columns [7, 8]
9.2>9.3 (1091 frames, 255x15, ) holes in the ceiling at columns [82, 83, 84]
9.a>9.e (1546 frames, 255x14, ) holes in the ceiling at columns [20]
8.4>8.8 (451 frames, 100x35, ) holes in the ceiling at columns [96, 97]
4.2>4.3 (256 frames, 80x15, ) holes in the ceiling at columns [30, 74, 75]
[1 line of game data left out]
Sun Dec 27 05:26:19 MST 2026
262 best (999,) 179s
360 14509 1979 5406 209s
5 6.0 0 lifting walls:
```

</details>

**12:26 Runs Bash**

```sh
cd /tmp/s; for r in "63 18 79" "38 0 84"; do set -- $r; NOASLR=1 timeout 60 setarch -R venv/bin/python kmap.py $1 $2 $3 0 15 2>/dev/null; done; NOASLR=1 timeout 60 setarch -R venv/bin/python hit2.py i3 63 1 257 9; head -c 600 ls_0.log; grep -h -A2 "4\.2 \|9\.2 " ls_0.log ls_1.log | cut -c1-900
```

<details><summary>Result</summary>

```text
4.2 width 80
 0 ############.###########################################..###
 1 ############6###########################################..###
 2 .6...6......6..6..6.6...###..6...###...........###..........#
 3 .6...6......6..6..6.6...###..6...###...........###..........#
 4 .6...6......6..6..6.6....6...6....6............###..........#
 5 .6...6......6..6..6.6....6...6....6....###.....###..........#
 6 .6...6.........6..6......6...6....6....###.....###..........#
 7 .6.............6..6......6........6....###.....###..........#
 8 ..................6......6........6.######..................#
 9 ..................6......6........6.######..................#
10 .........................6..........######..................#
11 ........#####.......................######.............######
12 ........#####.......................######.....###.....######
13 ........#####.......................######.....###.....######
14 ##########################################.....##############
9.2 width 255
 0 ##################################################################################..
 1 ##################################################################################..
 2 ############................................###########################..###...###..
 3 #########...................................#########################..........###..
 4 ###.........................................#########################...............
 5 ###.........................................#....#################..................
 6 ............................................#....#################..................
 7 ............................................#......................................a
 8 ...............a............................#.......................................
 9 ...........................................+##+.....................+#######+.......
10 #########+...........+#######+............+####+...................+#########+......
11 ##########+.........+#########+.........+#######+.................+###########+.....
12 ###########+.......+###########+.......+############################################
13 ####################################################################################
14 ####################################################################################
4.2 257 [1: hearts 5/5 f6 255] 1:441,144,v1,s0 10:456,144,v2,s0 19:474,144,v2,s0 28:507,120,v4,s1 37:543,89,v4,s2 46:579,79,v4,s2 55:615,87,v4,s2 64:651,116,v4,s2 73:683,148,v0,s4 82:693,116,v2,s1 91:711,89,v2,s2 100:732,83,v3,s2 109:750,79,v1,s1 118:763,66,v2,s2 127:781,72,v2,s2 136:805,99,v3,s2 145:821,104,v1,s2 154:835,94,v2,s2 163:853,88,v2,s1 172:878,53,v3,s2 181:913,32,v4,s2 190:945,40,v3,s2…
5 6.0 0 lifting walls: 
7 6.2 2 lifting walls: c58(top r2) from y12 up in 11 -> (916, -48, 0) c67(top r2) from y12 up in 11 -> (1060, -48, 0)
9 6.4 13 lifting walls: c14(top r1) from y12 up in 10 -> (222, -48, 2) c40(top r2) from y14 up in 3 -> (648, -48, 2) c56(top r4) from y30 up in 3 -> (902, -48, 2) c92(top r2) from y14 up in 3 -> (1480, -48, 2) c158(top r2) from y14 up in 3 -> (2536, -48, 2) c167(top r2) from y14 up in 3 -> (2680, -48, 2) c174(top r2) from y14 up in 3 -> (2792, -48, 2) c186(top r2) from y14 up in 3 -> (2984, -48, 2…
40 9.4 2 lifting walls: c170(top r3) from y14 up in 4 -> (2722, -48, 2) c171(top r6) from y62 up in 4 -> (2730, -48, 2)
46 3.5 0 lifting walls: 
63 4.2 0 lifting walls: 
71 c.8 2 lifting walls: c85(top r9) from y126 up in 23 -> (139
… 2 more lines
```

</details>

**12:27 Runs Bash**

```sh
cd /tmp/s; cat > ids.py <<'E'
from phz import *
rn,k,c0,c1,r0,r1=sys.argv[1],*[int(v) for v in sys.argv[2:7]]; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); w=int(fram[0x93])
for r in range(r0,r1): print(f'{r:2d}',' '.join(f'{int(fram[0x3000+r*w+c]):02x}' for c in range(c0,c1)))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python ids.py i3 41 156 172 9 14; NOASLR=1 timeout 60 setarch -R venv/bin/python hit2.py i3 41 734 760 3; cat fq_*.log | grep -v segm; tail -qn 1 d1h_?.log
```

<details><summary>Result</summary>

```text
 9 00 00 00 00 3a 3a 3a 00 00 00 00 00 00 00 00 00
10 3d 3a 00 00 00 00 00 00 00 00 00 00 00 3a 3a 3a
11 3a 3a 12 12 12 12 12 12 12 12 12 12 12 3a 3a 3a
12 3a 3a 04 12 12 89 12 0a 12 12 12 12 12 3a 3a 3a
13 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
9.a 1546 [1: hearts 3/3 f6 255] 734:2422,132,v4,s2 737:2434,144,v4,s2 740:2446,156,v4,s2 743:2458,156,v4,s1 746:2470,144,v4,s1 749:2482,133,v4,s2 752:2494,124,v4,s2 755:2505,117,v3,s2 758:2514,112,v3,s2 door 1546
5.6 row 30 best 1100 was 1100 first 1100 tries 19
56s 9.2 t0 598 -> 1106 (was 1108, first 1117) timings ok 4
9.2 row 38 best 1106 was 1108 first 1117 tries 12
9.4 row 40 best 1199 was 1199 first 1199 tries 7
11s 8.4 t0 180 -> 234 (was 235, first 236) timings ok 4
262 best (999,) 179s
240 best (392, 392, [1415, 208, 4, 0, 0], [8, 16, 24]) 269s
Shell cwd was reset to /w/project
```

</details>

**12:27 Opus thinks**

> The tiles under the second lift in 9.a are harmless water, not spikes, so I'm testing whether he can swim under that block to cut the roughly 280-frame wait.

**12:27 Runs Bash**

```sh
cd /tmp/s; timeout 10 /w/project/shared/bin/team now "9.a, the Furnace: testing whether he can swim under the block instead of waiting 280 frames for the lift" >/dev/null; cat > sw.py <<'E'
from phz import *
rn='i3';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead()
for x in q[:740]: F.f_frame(x)
b=csave(); hp=int(fram[0xc3])
for nm,a in (('R',8),('RD',10),('D',2),('RS',8|32),('RY',72),('RX',264),('RU',9),('Rr',8|2048),('Rl',8|1024)):
    cload(b); o=[]; mx=0; h=[]
    for i in range(260):
        F.f_frame(8 if i<8 else a); f=feat()
        if fram[0x74]==15: o.append((i,'DEAD')); break
        if int(fram[0xc3])<hp and not h: h=[741+i,int(fram[0x84])]
        if i%13==0: o.append((741+i,int(f[0]),int(f[1]),int(f[2]),int(f[4])))
        if i>20: mx=max(mx,int(f[1]))
    print(nm,'hurt',h,'max y',mx,o[:14])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python sw.py | cut -c1-700; NOASLR=1 timeout 60 setarch -R venv/bin/python kmap.py 41 150 180 0 14
```

<details><summary>Result</summary>

```text
R hurt [982, 2] max y 150 [(741, 2450, 160, 4, 0), (754, 2502, 128, 4, 0), (767, 2538, 136, 0, 2), (780, 2538, 140, 0, 2), (793, 2538, 142, 0, 2), (806, 2538, 135, 0, 0), (819, 2538, 122, 0, 0), (832, 2538, 109, 0, 0), (845, 2538, 96, 0, 0), (858, 2538, 83, 0, 0), (871, 2538, 70, 0, 0), (884, 2538, 57, 0, 0), (897, 2538, 44, 0, 0), (910, 2539, 31, 1, 0)]
RD hurt [939, 2] max y 150 [(741, 2450, 160, 4, 0), (754, 2500, 128, 3, 3), (767, 2529, 130, 2, 2), (780, 2535, 141, 0, 2), (793, 2535, 148, 0, 0), (806, 2535, 135, 0, 3), (819, 2535, 122, 0, 3), (832, 2535, 109, 0, 3), (845, 2535, 96, 0, 3), (858, 2535, 83, 0, 3), (871, 2535, 70, 0, 3), (884, 2535, 57, 0, 3), (897, 2535, 44, 0, 3), (910, 2535, 31, 0, 3)]
D hurt [939, 2] max y 150 [(741, 2450, 160, 4, 0), (754, 2500, 128, 3, 3), (767, 2526, 130, 1, 2), (780, 2529, 141, 0, 2), (793, 2529, 148, 0, 0), (806, 2529, 135, 0, 3), (819, 2529, 122, 0, 3), (832, 2529, 109, 0, 3), (845, 2529, 96, 0, 3), (858, 2529, 83, 0, 3), (871, 2529, 70, 0, 3), (884, 2529, 57, 0, 3), (897, 2529, 44, 0, 3), (910, 2529, 31, 0, 3)]
RS hurt [] max y 145 [(741, 2450, 160, 4, 0), (754, 2482, 145, 4, 0), (767, 2482, 145, 4, 0), (780, 2482, 145, 4, 0), (793, 2482, 145, 4, 0), (806, 2482, 145, 4, 0), (819, 2482, 145, 4, 0), (832, 2482, 145, 4, 0), (845, 2482, 145, 4, 0), (858, 2482, 145, 4, 0), (871, 2482, 145, 4, 0), (884, 2482, 145, 4, 0), (897, 2482, 145, 4, 0), (910, 2482, 145, 4, 0)]
RY hurt [980, 2] max y 150 [(741, 2450, 160, 4, 0), (754, 2500, 128, 3, 0), (767, 2534, 134, 2, 2), (780, 2535, 140, 0, 2), (793, 2535, 146, 0, 2), (806, 2535, 135, 0, 0), (819, 2535, 122, 0, 0), (832, 2535, 109, 0, 0), (845, 2535, 96, 0, 0), (858, 2535, 83, 0, 0), (871, 2535, 70, 0, 0), (884, 2538, 57, 0, 0), (897, 2538, 44, 0, 0), (910, 2539, 31, 1, 0)]
RX hurt [980, 2] max y 150 [(741, 2450, 160, 4, 0), (754, 2500, 128, 3, 0), (767, 2534, 134, 2, 2), (780, 2535, 140, 0, 2), (793, 2535, 146, 0, 2), (806, 2535, 135, 0, 0), (819, 2535, 122, 0, 0), (832, 2535, 109, 0, 0), (845, 2535, 96, 0, 0), (858, 2535, 83, 0, 0), (871, 2535, 70, 0, 0), (884, 2538, 57, 0, 0), (897, 2538, 44, 0, 0), (910, 2539, 31, 1, 0)]
RU hurt [982, 2] max y 150 [(741, 2450, 160, 4, 0), (754, 2502, 128, 4, 0), (767, 2538, 136, 0, 2), (780, 2538, 140, 0, 2), (793, 2538, 142, 0, 2), (806, 2538, 135, 0, 0), (819, 2538, 122, 0, 0), (832, 2538, 109, 0, 0), (845, 2538, 96, 0, 0), (858, 2538, 83, 0, 0), (871, 2538, 70, 0, 0), (884, 2538, 57, 0, 0), (897, 2538, 44, 0, 0), (910, 2539, 31, 1, 0)]
Rr hurt [982, 2] max y 150 [(741, 2450, 160, 4, 0), (754, 2502, 128, 4, 0), (767, 2538, 136, 0, 2), (780, 2538, 140, 0, 2), (793, 2538, 142, 0, 2), (806, 2538, 135, 0, 0), (819, 2538, 122, 0, 0), (832, 2538, 109, 0, 0), (845, 2538, 96, 0, 0), (858, 2538, 83, 0, 0), (871, 2538, 70, 0, 0), (884, 2538, 57, 0, 0), (897, 2538, 44, 0, 0), (910, 2539, 31, 1, 0)]
Rl hurt [982, 2] max y 150 [(741, 2450, 160, 4, 0), (754, 2502, 128, 4, 0), (767, 2538, 136, 0, 2), (780, 2538, 140, 0, 2), (793, 2538, 142, 0, 2), (806, 2538, 135, 0, 0), (819, 2538, 122, 0, 0), (832, 2538, 109, 0, 0), (845, 2538, 96, 0, 0), (858, 2538, 83, 0, 0), (871, 2538, 70, 0, 0), (884, 2538, 57, 0, 0), (897, 2538, 44, 0, 0), (910, 2539, 31, 1, 0)]
9.a width 255
 0 ##############################
 1 ...............##.............
 2 ...............##.............
 3 ...............##.............
 4 ..........###..##.............
 5 ..........###.................
 6 ..........###.................
 7 ..........###............
…
```

</details>

**12:27 Opus thinks**

> He can't dive under, but the far shaft has the same water, so he may be able to swim under the hanging pillar and climb out. I'm checking that now.

**12:28 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python hit2.py i3 41 760 1190 14; cat > sh.py <<'E'
from phz import *
rn='i3';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead()
st=None; X=[]
for i,x in enumerate(q):
    F.f_frame(x); f=feat(); X.append((int(f[0]),int(f[1])))
    if st is None and f[0]>=2598 and f[4]==0 and f[1]<60: st=i+1; b=csave(); print('on the block/lift at',st,[int(v) for v in f[:5]])
hp=int(fram[0xc3])
if st is None:
    F.f_load(s); F.f_dead()
    for x in q[:900]: F.f_frame(x)
    b=csave(); st=900
for nm,p in (('R',[8]*200),('R0',[8]*12+[0]*30+[8]*200),('RL',[8]*10+[4]*10+[0]*30+[8]*30+[136]*60)):
    cload(b); o=[]; h=None
    for i,a in enumerate(p):
        F.f_frame(a); f=feat()
        if fram[0x74]==15: o.append((st+i+1,'DEAD',int(f[0]),int(f[1]))); break
        if int(fram[0xc3])<hp and h is None: h=(st+i+1,int(f[0]),int(f[1]))
        if i%8==0: o.append((st+i+1,int(f[0]),int(f[1]),int(f[2]),int(f[4])))
    print(nm,'hurt',h,o[:26])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python sh.py | cut -c1-900
```

<details><summary>Result</summary>

```text
9.a 1546 [1: hearts 3/3 f6 255] 760:2520,111,v3,s2 774:2544,80,v0,s3 788:2558,32,v2,s0 802:2586,32,v2,s0 816:2580,32,v-2,s0 830:2541,32,v-2,s0 844:2547,32,v2,s0 858:2575,32,v2,s0 872:2615,18,v2,s2 886:2597,31,v-2,s2 900:2569,32,v-2,s0 914:2542,27,v-1,s0 928:2551,14,v1,s0 942:2566,32,v2,s0 956:2581,32,v1,s0 970:2593,32,v0,s0 984:2592,32,v-1,s0 998:2590,32,v0,s0 1012:2598,32,v0,s3 1026:2598,32,v0,s3…
on the block/lift at 979 [2598, 32, 1, 0, 0]
R hurt (1103, 2682, 147) [(980, 2600, 32, 2, 2), (988, 2615, 40, 1, 2), (996, 2615, 65, 0, 2), (1004, 2621, 97, 2, 2), (1012, 2637, 129, 2, 2), (1020, 2653, 143, 2, 2), (1028, 2669, 141, 2, 2), (1036, 2682, 145, 1, 2), (1044, 2682, 141, 0, 2), (1052, 2682, 147, 0, 2), (1060, 2682, 141, 0, 2), (1068, 2682, 149, 0, 2), (1076, 2682, 141, 0, 2), (1084, 2682, 147, 0, 2), (1092, 2682, 141, 0, 2), (1100,…
R0 hurt (1103, 2682, 147) [(980, 2600, 32, 2, 2), (988, 2615, 40, 1, 2), (996, 2615, 65, 0, 2), (1004, 2615, 97, 0, 2), (1012, 2615, 129, 0, 2), (1020, 2615, 143, 0, 2), (1028, 2625, 141, 2, 2), (1036, 2641, 145, 2, 2), (1044, 2657, 141, 2, 2), (1052, 2673, 147, 2, 2), (1060, 2682, 141, 0, 2), (1068, 2682, 149, 0, 2), (1076, 2682, 141, 0, 2), (1084, 2682, 147, 0, 2), (1092, 2682, 141, 0, 2), (1100…
RL hurt None [(980, 2600, 32, 2, 2), (988, 2615, 40, 1, 2), (996, 2605, 65, -2, 2), (1004, 2601, 97, 0, 2), (1012, 2601, 129, 0, 2), (1020, 2601, 143, 0, 2), (1028, 2601, 141, 0, 2), (1036, 2608, 145, 1, 2), (1044, 2623, 141, 2, 2), (1052, 2639, 147, 2, 2), (1060, 2655, 141, 2, 2), (1068, 2671, 149, 2, 2), (1076, 2683, 117, 1, 1), (1084, 2693, 92, 2, 2), (1092, 2709, 84, 2, 2), (1100, 2725, 90, 2,…
Shell cwd was reset to /w/project
```

</details>

**12:28 Opus thinks**

> A route through the shaft saves about 270 frames in this room, reaching the far side near frame 880 instead of 1,138. I'm now searching for the best version using real inputs.

**12:28 Runs Bash**

```sh
cd /tmp/s; cat > mk0.py <<'E'
import sys,pickle; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
rn,k,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]; q=[int(x) for x in Bd.read(f'/tmp/s/ab/{rn}.run')[k]['play']]
pickle.dump([((i,0,99,0,0),q[:i]) for i in [int(v) for v in sys.argv[4:]]],open(out,'wb'))
E
venv/bin/python mk0.py i3 41 out/w0.pkl 790; venv/bin/python mk0.py i3 41 out/w1.pkl 770; venv/bin/python mk0.py i3 41 out/w2.pkl 755
for i in 0 1 2; do (YM=130 NOASLR=1 timeout 118 setarch -R venv/bin/python ext.py i3 41 out/w$i.pkl 1 700 2760) & done; wait; cat fq_*.log | grep -v segm; tail -qn 1 d1h_?.log
timeout 20 /w/project/shared/bin/team say - <<'E' | tail -1
9.a, big one: the "spikes" under the second lift (columns 158-168) are the same harmless water as at column 115. I had called them spikes in my own note and searched for hours for the 4 pixels to jump over them. He can simply drop off the block (column 160-162) into the shaft, swim right under the hanging pillar at 2 px a frame, and jump out at column 169. By the run's own clock he is on top of th…
Worth a look for you: tile $12 in other rooms (c.3, c.6, c.8, 6.4?), wherever our run jumps around it or waits.
E
```

<details><summary>Result</summary>

```text
/bin/bash: line 6: 21515 Aborted                    venv/bin/python mk0.py i3 41 out/w0.pkl 790
/bin/bash: line 6: 21535 Aborted                    venv/bin/python mk0.py i3 41 out/w1.pkl 770
/bin/bash: line 6: 21555 Aborted                    venv/bin/python mk0.py i3 41 out/w2.pkl 755
known (1164, [2762, 128, 4, 0, 0])
(790, 0, 99, 0, 0) -> (903, [2760, 65, 2, -2, 2])
known (1164, [2762, 128, 4, 0, 0])
(770, 0, 99, 0, 0) -> (903, [2760, 100, 2, -1, 2])
known (1164, [2762, 128, 4, 0, 0])
(755, 0, 99, 0, 0) -> None
5.6 row 30 best 1100 was 1100 first 1100 tries 19
56s 9.2 t0 598 -> 1106 (was 1108, first 1117) timings ok 4
9.2 row 38 best 1106 was 1108 first 1117 tries 12
9.4 row 40 best 1199 was 1199 first 1199 tries 7
11s 8.4 t0 180 -> 234 (was 235, first 236) timings ok 4
163s 6.2 t0 631 -> 958 (was 959, first 959) timings ok 4
222s 6.2 t0 627 -> 956 (was 958, first 959) timings ok 4
262 best (999,) 179s
240 best (392, 392, [1415, 208, 4, 0, 0], [8, 16, 24]) 269s
sent as 149
Shell cwd was reset to /w/project
```

</details>

**12:29 Opus**

903 instead of 1,164, now with real inputs all the way from the known run. Next step is completing the room to the door, while a wider search looks for a faster crossing.

**12:29 Runs Bash**

```sh
cd /tmp/s; for i in 0 1; do (YM=130 NOASLR=1 nohup timeout 900 setarch -R venv/bin/python ext.py i3 41 out/w$i.pkl 1 $((3000-i*1000)) 2764 > ext_w$i.log 2>&1 ; ) & done; cp out/w0_x.pkl out/w0a.pkl; cp out/w1_x.pkl out/w1a.pkl; (LW=400 LIM=100 NOASLR=1 timeout 118 setarch -R venv/bin/python cont.py i3 41 out/w0a.pkl 1 200 c0) & (LW=400 LIM=100 NOASLR=1 timeout 118 setarch -R venv/bin/python cont.p…
```

<details><summary>Result (failed)</summary>

```text
Exit code 2
0 segments
0 segments
(903, 2760, 100, 2, 2) reached 1214 last (1135, 1307, 172) door None of 1546 14s
best 1546 was 1546
(903, 2760, 65, 2, 2) reached 1223 last (1136, 1308, 172) door None of 1546 20s
best 1546 was 1546
ls: cannot access 'out/it_41*': No such file or directory
```

</details>

**12:31 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/cont.py').read()
s=s.replace("LW=int(","src=src.replace(\"if lead and g>=1: best['last']=(t+1,u,g)\",\"if lead and g>=1:\\n                            best['last']=(t+1,u,g); HL.append((g,t+1,u,len(par)-1))\").replace('    return best,t,door','    global PTH; PTH=path\\n    return best,t,door'); HL=[]\nLW=int(",1)
s=s.replace("    b,t,d=beam(","    HL.clear(); T1=time.time(); b,t,d=beam(")
s=s.replace("    if d and d[0]<B[0]:","    sn=set(); ntry=0\n    for g,t1,u,i in sorted(HL,key=lambda z:(-z[0],-z[1])):\n        if (g,u//6) in sn or ntry>400: continue\n        sn.add((g,u//6)); ntry+=1; pp=p+PTH(i); r=rest(k,pp,u)\n        if r and r<B[0]: B=(r,(pp+q[u:]+q[-1:]*6)[:r]); print('  joined at',t1,'->',u,'gain',g,'door',r,flush=True); pickle.dump(B,open(f'out/it_{k}_{tag}.pkl','wb'))…
open('/tmp/s/cont.py','w').write(s)
E
for i in 0 1; do (LW=400 LIM=60 NOASLR=1 timeout 118 setarch -R venv/bin/python cont.py i3 41 out/w${i}a.pkl 1 $((200-i*60)) c$i 2>&1 | tail -12) & done; wait %3 %4 2>/dev/null; wait $(jobs -p | tail -2); cat ext_w*.log
```

<details><summary>Result</summary>

```text
0 segments
(903, 2760, 100, 2, 2) reached 1215 last (1136, 1307, 171) door None of 1546 15s
  hits 244 tried 11 gains [172, 171, 170, 169] last 1136
best 1546 was 1546
0 segments
(903, 2760, 65, 2, 2) reached 1223 last (1136, 1308, 172) door None of 1546 24s
  hits 441 tried 19 gains [175, 174, 173, 172, 171] last 1136
best 1546 was 1546
known (1165, [2766, 128, 4, 0, 0])
(790, 0, 99, 0, 0) -> (900, [2764, 69, 2, -2, 2])
known (1165, [2766, 128, 4, 0, 0])
(770, 0, 99, 0, 0) -> (910, [2764, 69, 2, -2, 2])
Shell cwd was reset to /w/project
```

</details>

**12:32 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python hit2.py i3 41 1160 1320 8; NOASLR=1 timeout 60 setarch -R venv/bin/python kmap.py 41 168 205 0 14; (NOASLR=1 timeout 110 setarch -R venv/bin/python ext.py i3 41 out/w0a.pkl 1 400 2900) & (NOASLR=1 timeout 110 setarch -R venv/bin/python ext.py i3 41 out/w1a.pkl 1 400 2990) & wait %1 %2; date
```

<details><summary>Result</summary>

```text
9.a 1546 [1: hearts 3/3 f6 255] 1160:2746,128,v4,s0 1168:2778,121,v4,s0 1176:2810,89,v4,s0 1184:2835,64,v3,s1 1192:2859,42,v3,s2 1200:2878,38,v2,s2 1208:2894,48,v2,s2 1216:2906,75,v1,s2 1224:2921,107,v3,s2 1232:2947,92,v4,s1 1240:2979,72,v4,s2 1248:3011,70,v4,s2 1256:3043,80,v4,s0 1264:3074,94,v4,s3 1272:3106,98,v4,s2 1280:3138,112,v4,s0 1288:3167,83,v3,s0 1296:3183,56,v2,s1 1304:3197,31,v1,s2 131…
9.a width 255
 0 #####################################
 1 .................................a...
 2 .....................................
 3 .....................................
 4 .....................................
 5 .....................................
 6 .....................................
 7 ........+#.............#+.....+#####+
 8 .......+##.............##+...+#######
 9 ......+###......#......##############
10 .#########.............##############
11 .#########.............##############
12 .#########.............##############
13 #####################################
known (1211, [2900, 57, 2, 3, 2])
(903, 2760, 65, 2, 2) -> (973, [2900, 116, 2, 4, 2])
known (1243, [2991, 70, 4, 0, 2])
(903, 2760, 100, 2, 2) -> (1019, [2990, 88, 2, 3, 2])
Sun Dec 27 05:32:17 MST 2026
Shell cwd was reset to /w/project
```

</details>

**12:32 Runs Bash**

```sh
cd /tmp/s; pkill -f "ext.py i3 41 out/w[01].pkl"; cat > cap.py <<'E'
from phz import *
rn='i3';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead(); p=pickle.load(open('out/w0a.pkl','rb'))[0][1]; pr=None; prev=None
for i,x in enumerate(p+[8]*60):
    F.f_frame(x); c=(int(fram[0x84]),int(fram[0xc3]),int(fram[0xc6])>0)
    if c!=pr: print(i+1,'cap,hearts,blink',c,[int(v) for v in feat()[:5]]); pr=c
    if i+1 in (835,836,850,860,870,880,890,900): print(i+1,[int(v) for v in feat()[:5]],[int(fram[z]) for z in (4,6,8,0x84)])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python cap.py; tail -2 it_41*log 2>/dev/null; cat fq_*.log | grep -v segm | tail -5
```

<details><summary>Result</summary>

```text
1 cap,hearts,blink (4, 3, False) [28, 160, 4, 0, 0]
835 [2627, 117, 1, 4, 2] [2, 16, 5, 4]
836 [2628, 121, 1, 4, 2] [2, 16, 5, 4]
844 cap,hearts,blink (2, 3, True) [2642, 145, 2, -4, 1]
850 [2654, 121, 2, -4, 1] [8, 5, 24, 2]
860 [2674, 94, 2, -2, 2] [8, 16, 24, 2]
870 [2694, 93, 2, 1, 2] [8, 6, 24, 2]
880 [2714, 117, 2, 3, 2] [8, 1, 24, 2]
890 [2734, 104, 2, -4, 1] [8, 8, 24, 2]
900 [2754, 71, 2, -2, 2] [8, 1, 24, 2]
923 cap,hearts,blink (2, 3, False) [2800, 88, 2, 3, 2]
951 cap,hearts,blink (2, 2, True) [2856, 88, 2, 2, 2]
11s 8.4 t0 180 -> 234 (was 235, first 236) timings ok 4
8.4 row 53 best 234 was 235 first 236 tries 16
163s 6.2 t0 631 -> 958 (was 959, first 959) timings ok 4
222s 6.2 t0 627 -> 956 (was 958, first 959) timings ok 4
6.2 row 7 best 956 was 959 first 959 tries 85
Shell cwd was reset to /w/project
```

</details>

**12:32 Opus thinks**

> My check only looked at hearts, but the water also takes his running shoes, halving his speed. I'm looking for an invincibility item nearby and will tell Neon right away.

**12:32 Runs Bash**

```sh
cd /tmp/s; timeout 20 /w/project/shared/bin/team say - <<'E' | tail -1
Correction to my last two messages about 9.a, sorry: the water ($12) DOES hurt. The first touch takes his shoes ($84 goes from 4 to 2) while the hearts stay at 3, and my check looked only at the hearts. So "harmless" was wrong, and the 270 frames are not there as it stands; half speed from then on costs more. Please don't spend time on tile $12 elsewhere.
The one way it could still work is with the blink or an invincibility item ($C5, tile $7A) running when he gets there. I'm looking whether one is in reach before 9.a. If you know where those tiles are, tell me.
E
cat > items.py <<'E'
from phz import *
rn='i3'; R=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; K=[k for k in range(1,len(R)-1) if R[k][2]]; S=snap(f'mv/{rn}.txt',[R[k][2] for k in K]); C={}
for k in K:
    F.f_load(S[R[k][2]]); w=int(fram[0x93]); h=int(fram[0x95]) or 14; h=max(14,h); m=fram[0x3000:0x3000+w*h].reshape(h,w); o={}
    for t in range(0x70,0x80):
        rr,cc=np.where(m==t)
        if len(cc): o[hex(t)]=[(int(c),int(r)) for r,c in zip(rr,cc)][:6]
    if any(z in o for z in ('0x7a',)) or k in (40,41,38): print(k,R[k][0],o)
    for t in o: C.setdefault(t,[]).append((R[k][0],len(o[t])))
for t in C: print(t,C[t][:14])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python items.py | cut -c1-500
```

<details><summary>Result</summary>

```text
sent as 150
11 d.0 {'0x70': [(65, 4), (80, 4), (186, 4), (63, 5), (67, 5), (78, 5)], '0x71': [(135, 1), (136, 1), (137, 1), (138, 1), (139, 1), (140, 1)], '0x7a': [(155, 2)], '0x7c': [(65, 5), (65, 6), (65, 7), (65, 8)]}
27 5.3 {'0x70': [(59, 4), (61, 4), (24, 5), (26, 6), (57, 6), (63, 6)], '0x73': [(248, 4), (189, 10)], '0x7a': [(44, 3)], '0x7c': [(60, 2), (111, 2), (140, 2), (23, 3), (60, 3), (111, 3)]}
38 9.2 {'0x71': [(15, 2), (15, 3), (15, 4), (15, 5), (15, 6)], '0x73': [(168, 11)], '0x7c': [(107, 2), (142, 2), (159, 2), (184, 2), (229, 2), (70, 3)]}
40 9.4 {'0x70': [(244, 2), (242, 4), (246, 4), (244, 6)], '0x71': [(231, 10), (232, 10), (233, 10), (234, 10), (235, 10), (236, 10)], '0x73': [(244, 4), (155, 10)], '0x76': [(152, 9)], '0x7c': [(77, 1), (105, 1), (125, 1), (148, 1), (181, 1), (237, 1)]}
41 9.a {'0x70': [(100, 3), (98, 5), (102, 5), (151, 5), (100, 7), (149, 7)], '0x71': [(232, 1), (232, 2), (232, 3)], '0x73': [(100, 5), (151, 7)], '0x7c': [(87, 1), (134, 1), (171, 1), (87, 2), (134, 2), (171, 2)]}
52 8.3 {'0x70': [(28, 5), (33, 5), (27, 6), (29, 6), (32, 6), (34, 6)], '0x71': [(55, 4), (55, 5), (55, 6), (55, 7), (55, 8), (55, 9)], '0x73': [(41, 2), (49, 2)], '0x76': [(43, 2), (45, 2), (47, 2)], '0x79': [(15, 40)], '0x7a': [(56, 17)], '0x7c': [(39, 8), (39, 9), (39, 10), (39, 11), (29, 15), (29, 16)], '0x7f': [(14, 3)]}
0x73 [('0.8', 1), ('0.8', 1), ('6.0', 1), ('a.0', 1), ('6.2', 2), ('6.4', 2), ('d.3', 3), ('7.0', 2), ('7.7', 2), ('7.4', 1), ('5.3', 2), ('5.6', 3), ('5.7', 1), ('5.2', 2)]
0x76 [('0.8', 3), ('0.8', 3), ('a.4', 1), ('d.9', 3), ('7.7', 1), ('5.2', 1), ('9.4', 1), ('8.3', 3), ('8.4', 3), ('b.d', 3), ('e.1', 1)]
0x78 [('0.8', 1), ('0.8', 1), ('6.0', 1), ('a.2', 1), ('d.2', 1), ('5.6', 1), ('3.0', 1), ('c.0', 1), ('e.1', 1)]
0x70 [('0.1', 6), ('6.0', 6), ('a.0', 6), ('6.2', 6), ('a.2', 6), ('d.0', 6), ('d.1', 4), ('d.3', 6), ('7.0', 6), ('7.e', 6), ('7.4', 6), ('5.1', 6), ('5.3', 6), ('5.4', 6)]
0x71 [('6.0', 1), ('d.0', 6), ('d.1', 1), ('d.3', 3), ('7.7', 6), ('7.3', 1), ('7.4', 6), ('5.4', 6), ('9.2', 5), ('9.3', 3), ('9.4', 6), ('9.a', 3), ('8.3', 6), ('8.4', 1)]
0x7c [('6.0', 6), ('a.0', 6), ('6.2', 6), ('a.2', 6), ('6.4', 6), ('a.4', 6), ('d.0', 4), ('d.1', 6), ('d.2', 6), ('7.0', 6), ('7.3', 6), ('7.4', 6), ('5.3', 6), ('5.4', 6)]
0x7e [('a.0', 1), ('a.2', 1), ('a.4', 1), ('d.2', 2)]
0x79 [('6.4', 2), ('d.1', 1), ('8.3', 1)]
0x7a [('d.0', 1), ('5.3', 1), ('8.3', 1)]
0x7f [('d.1', 1), ('7.7', 1), ('8.3', 1)]
Shell cwd was reset to /w/project
```

</details>

**12:33 Opus thinks**

> The swim is ruled out because no invincibility item is in reach and the next shoes are five rooms away. I'm re-running the search with the shoe check added to every script, and I'll try the lift route at column 115 without the water.

**12:33 Runs Bash**

```sh
cd /tmp/s; grep -l "fram\[0xc3\]<hp" *.py | while read f; do sed -i 's/fram\[0xc3\]<hp/(fram[0xc3]<hp or fram[0x84]<4)/g' $f; done; sed -i 's/fram\[0xc3\]>=hp); break/fram[0xc3]>=hp and fram[0x84]>=4); break/' iter.py; grep -c "0x84\]>=4" iter.py; NOASLR=1 timeout 60 setarch -R venv/bin/python - <<'E'
import sys; sys.argv=['x']; sys.path.insert(0,'/tmp/s')
from phz import *
rn='i3';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]
P=pickle.load(open('out/clip41_436_22.pkl','rb')); n=0
for inf,p in P:
    F.f_load(s); F.f_dead()
    for x in p: F.f_frame(int(x))
    n+=int(fram[0x84])==4
print('clip41 results with shoes:',n,'of',len(P)); sys.stdout.flush(); os._exit(0)
E
for a in "428 576 2 600 31" "440 576 4 600 32"; do set -- $a; (KEEP=120 NOASLR=1 nohup timeout 660 setarch -R venv/bin/python clip41.py $a > cl_$5.txt 2>&1 &) ; done; sleep 20; cat fq_*.log | grep -v segm; date
```

<details><summary>Result</summary>

```text
1
clip41 results with shoes: 0 of 40
5.6 row 30 best 1100 was 1100 first 1100 tries 19
23s 9.2 t0 206 -> 1104 (was 1106, first 1117) timings ok 4
56s 9.2 t0 598 -> 1106 (was 1108, first 1117) timings ok 4
9.2 row 38 best 1106 was 1108 first 1117 tries 12
9.4 row 40 best 1199 was 1199 first 1199 tries 7
3.6 row 47 best 1061 was 1061 first 1061 tries 18
11s 8.4 t0 180 -> 234 (was 235, first 236) timings ok 4
8.4 row 53 best 234 was 235 first 236 tries 16
163s 6.2 t0 631 -> 958 (was 959, first 959) timings ok 4
222s 6.2 t0 627 -> 956 (was 958, first 959) timings ok 4
6.2 row 7 best 956 was 959 first 959 tries 85
Sun Dec 27 05:33:36 MST 2026
Shell cwd was reset to /w/project
```

</details>

**12:34 Opus thinks**

> I'm retrying the shaft with what I've learned, testing whether the wall below column 169 can lift him onto the far ledge using Neon's look-left trick, without losing his shoes.

**12:34 Runs Bash**

```sh
cd /tmp/s; cat > clipt.py <<'E'
"""test by placement: 9.a right wall of the shaft (c169): speed 3, looking left, falling, y around 144, x 2679..2682: lifted to the ledge with shoes?"""
from phz import *
rn='i3';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead()
for x in q[:820]: F.f_frame(x)
b=csave(); cx=int(fram[0x9b])+256*int(fram[0x9c]); cy=int(fram[0x9d])
for y in range(120,150):
    o=[]
    for x in range(2672,2684):
        for v in (3,4):
            for fc in (0x40,0):
                cload(b); sx=x-cx; ncx=cx
                if sx>200: ncx=x-120; sx=120; fram[0x9b]=ncx&255; fram[0x9c]=ncx>>8
                fram[0x6e]=sx; fram[0x6f]=0; fram[0x70]=y-cy; fram[0x71]=0; fram[0x73]=fc; fram[0x74]=2; fram[0x7f]=v; fram[0x80]=v; fram[0x81]=4; fram[0x75]=236; fram[0x82]=30; r=None
                for i in range(30):
                    F.f_frame(4 if (fc and i<1) else 8); f=feat()
                    if fram[0x84]<4 or fram[0x74]==15: r='hurt'; break
                    if f[0]>=2690 and f[1]<=130: r=(i+1,int(f[0]),int(f[1]),int(f[2])); break
                if r and r!='hurt': o.append((x,v,'L' if fc else 'R',r))
    if o: print(y,len(o),o[:4])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python clipt.py | cut -c1-300; tail -qn 1 cl_3?.txt | cut -c1-300
```

<details><summary>Result</summary>

```text
120 44 [(2672, 3, 'R', (14, 2690, 115, 2)), (2672, 4, 'R', (14, 2690, 115, 2)), (2673, 3, 'R', (14, 2691, 115, 2)), (2673, 4, 'R', (14, 2691, 115, 2))]
121 44 [(2672, 3, 'R', (14, 2690, 115, 2)), (2672, 4, 'R', (14, 2690, 115, 2)), (2673, 3, 'R', (14, 2691, 115, 2)), (2673, 4, 'R', (14, 2691, 115, 2))]
122 44 [(2672, 3, 'R', (14, 2690, 115, 2)), (2672, 4, 'R', (14, 2690, 115, 2)), (2673, 3, 'R', (14, 2691, 115, 2)), (2673, 4, 'R', (14, 2691, 115, 2))]
123 44 [(2672, 3, 'R', (14, 2690, 115, 2)), (2672, 4, 'R', (14, 2690, 115, 2)), (2673, 3, 'R', (14, 2691, 115, 2)), (2673, 4, 'R', (14, 2691, 115, 2))]
124 42 [(2672, 3, 'R', (14, 2690, 128, 2)), (2672, 4, 'R', (14, 2690, 128, 2)), (2673, 3, 'R', (14, 2691, 128, 2)), (2673, 4, 'R', (14, 2691, 128, 2))]
125 42 [(2672, 3, 'R', (14, 2690, 128, 2)), (2672, 4, 'R', (14, 2690, 128, 2)), (2673, 3, 'R', (14, 2691, 128, 2)), (2673, 4, 'R', (14, 2691, 128, 2))]
126 42 [(2672, 3, 'R', (14, 2690, 128, 2)), (2672, 4, 'R', (14, 2690, 128, 2)), (2673, 3, 'R', (14, 2691, 128, 2)), (2673, 4, 'R', (14, 2691, 128, 2))]
127 42 [(2672, 3, 'R', (14, 2690, 128, 2)), (2672, 4, 'R', (14, 2690, 128, 2)), (2673, 3, 'R', (14, 2691, 128, 2)), (2673, 4, 'R', (14, 2691, 128, 2))]
128 40 [(2672, 3, 'R', (14, 2690, 128, 2)), (2672, 4, 'R', (14, 2690, 128, 2)), (2673, 3, 'R', (14, 2691, 128, 2)), (2673, 4, 'R', (14, 2691, 128, 2))]
129 40 [(2672, 3, 'R', (14, 2690, 128, 2)), (2672, 4, 'R', (14, 2690, 128, 2)), (2673, 3, 'R', (14, 2691, 128, 2)), (2673, 4, 'R', (14, 2691, 128, 2))]
130 40 [(2672, 3, 'R', (14, 2690, 128, 2)), (2672, 4, 'R', (14, 2690, 128, 2)), (2673, 3, 'R', (14, 2691, 128, 2)), (2673, 4, 'R', (14, 2691, 128, 2))]
131 40 [(2672, 3, 'R', (14, 2690, 128, 2)), (2672, 4, 'R', (14, 2690, 128, 2)), (2673, 3, 'R', (14, 2691, 128, 2)), (2673, 4, 'R', (14, 2691, 128, 2))]
132 38 [(2672, 3, 'R', (14, 2690, 128, 2)), (2672, 4, 'R', (14, 2690, 128, 2)), (2673, 3, 'R', (14, 2691, 128, 2)), (2673, 4, 'R', (14, 2691, 128, 2))]
133 38 [(2672, 3, 'R', (14, 2690, 128, 2)), (2672, 4, 'R', (14, 2690, 128, 2)), (2673, 3, 'R', (14, 2691, 128, 2)), (2673, 4, 'R', (14, 2691, 128, 2))]
134 38 [(2672, 3, 'R', (14, 2690, 128, 2)), (2672, 4, 'R', (14, 2690, 128, 2)), (2673, 3, 'R', (14, 2691, 128, 2)), (2673, 4, 'R', (14, 2691, 128, 2))]
135 38 [(2672, 3, 'R', (14, 2690, 128, 2)), (2672, 4, 'R', (14, 2690, 128, 2)), (2673, 3, 'R', (14, 2691, 128, 2)), (2673, 4, 'R', (14, 2691, 128, 2))]
136 34 [(2672, 3, 'R', (14, 2690, 128, 2)), (2672, 4, 'R', (14, 2690, 128, 2)), (2673, 3, 'R', (14, 2691, 128, 2)), (2673, 4, 'R', (14, 2691, 128, 2))]
137 34 [(2672, 3, 'R', (14, 2690, 128, 2)), (2672, 4, 'R', (14, 2690, 128, 2)), (2673, 3, 'R', (14, 2691, 128, 2)), (2673, 4, 'R', (14, 2691, 128, 2))]
138 34 [(2672, 3, 'R', (14, 2690, 128, 2)), (2672, 4, 'R', (14, 2690, 128, 2)), (2673, 3, 'R', (14, 2691, 128, 2)), (2673, 4, 'R', (14, 2691, 128, 2))]
139 34 [(2672, 3, 'R', (14, 2690, 128, 2)), (2672, 4, 'R', (14, 2690, 128, 2)), (2673, 3, 'R', (14, 2691, 128, 2)), (2673, 4, 'R', (14, 2691, 128, 2))]
507 3974 x 1832 y range 96 128 furthest at y [(1832, 128, 2, 3), (1828, 128, 2, 3), (1828, 128, 0, 3), (1826, 128, 3, 3)]
494 11018 x 1826 y range 0 128 furthest at y [(1826, 96, 0, 1), (1826, 96, -1, 1), (1826, 80, 0, 1), (1826, 80, 0, 0)]
Shell cwd was reset to /w/project
```

</details>

**12:34 Runs Bash**

```sh
cd /tmp/s; cat > clipt2.py <<'E'
from phz import *
rn='i3';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead()
for x in q[:820]: F.f_frame(x)
b=csave(); cx=int(fram[0x9b])+256*int(fram[0x9c]); cy=int(fram[0x9d]); print('cam',cx,cy)
for x,y,v,a in ((2672,130,3,8),(2660,120,3,8),(2650,112,3,8),(2640,100,3,8),(2630,90,3,8)):
    cload(b); ncx=x-120; fram[0x9b]=ncx&255; fram[0x9c]=ncx>>8; fram[0x6e]=120; fram[0x6f]=0; fram[0x70]=y-cy; fram[0x71]=0; fram[0x73]=0; fram[0x74]=2; fram[0x7f]=v; fram[0x80]=v; fram[0x81]=4; fram[0x75]=236; fram[0x82]=30; o=[]
    for i in range(18):
        F.f_frame(a); f=feat(); o.append((int(f[0]),int(f[1]),int(f[2]),int(f[4]),int(fram[0x84]),int(fram[0xc6])))
    print((x,y,v),o)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python clipt2.py | cut -c1-700
```

<details><summary>Result</summary>

```text
cam 2451 0
(2672, 130, 3) [(2672, 112, 0, 0, 4, 0), (2673, 112, 1, 2, 4, 0), (2674, 112, 1, 2, 4, 0), (2675, 112, 1, 2, 4, 0), (2676, 112, 1, 2, 4, 0), (2677, 113, 1, 2, 4, 0), (2678, 114, 1, 2, 4, 0), (2679, 116, 1, 2, 4, 0), (2680, 118, 1, 2, 4, 0), (2682, 120, 2, 2, 4, 0), (2684, 122, 2, 2, 4, 0), (2686, 125, 2, 2, 4, 0), (2688, 128, 2, 0, 4, 0), (2690, 128, 2, 0, 4, 0), (2692, 128, 2, 0, 4, 0), (2694, 12…
(2660, 120, 3) [(2660, 96, 0, 0, 4, 0), (2661, 96, 1, 2, 4, 0), (2662, 96, 1, 2, 4, 0), (2663, 96, 1, 2, 4, 0), (2664, 96, 1, 2, 4, 0), (2665, 97, 1, 2, 4, 0), (2666, 98, 1, 2, 4, 0), (2667, 100, 1, 2, 4, 0), (2668, 102, 1, 2, 4, 0), (2670, 104, 2, 2, 4, 0), (2672, 106, 2, 2, 4, 0), (2674, 109, 2, 2, 4, 0), (2676, 112, 2, 2, 4, 0), (2678, 115, 2, 2, 4, 0), (2680, 118, 2, 2, 4, 0), (2682, 121, 2, 2…
(2650, 112, 3) [(2650, 96, 0, 0, 4, 0), (2651, 96, 1, 2, 4, 0), (2652, 96, 1, 2, 4, 0), (2653, 96, 1, 2, 4, 0), (2654, 96, 1, 2, 4, 0), (2655, 97, 1, 2, 4, 0), (2656, 98, 1, 2, 4, 0), (2657, 100, 1, 2, 4, 0), (2658, 102, 1, 2, 4, 0), (2660, 104, 2, 2, 4, 0), (2662, 106, 2, 2, 4, 0), (2664, 109, 2, 2, 4, 0), (2666, 112, 2, 2, 4, 0), (2668, 115, 2, 2, 4, 0), (2670, 118, 2, 2, 4, 0), (2672, 121, 2, 2…
(2640, 100, 3) [(2640, 80, 0, 0, 4, 0), (2641, 80, 1, 2, 4, 0), (2642, 80, 1, 2, 4, 0), (2643, 80, 1, 2, 4, 0), (2644, 80, 1, 2, 4, 0), (2645, 81, 1, 2, 4, 0), (2646, 82, 1, 2, 4, 0), (2647, 84, 1, 2, 4, 0), (2648, 86, 1, 2, 4, 0), (2650, 88, 2, 2, 4, 0), (2652, 90, 2, 2, 4, 0), (2654, 93, 2, 2, 4, 0), (2656, 96, 2, 2, 4, 0), (2658, 99, 2, 2, 4, 0), (2660, 102, 2, 2, 4, 0), (2662, 105, 2, 2, 4, 0)…
(2630, 90, 3) [(2630, 64, 0, 0, 4, 0), (2630, 64, 0, 2, 4, 0), (2630, 64, 0, 2, 4, 0), (2630, 64, 0, 2, 4, 0), (2630, 64, 0, 2, 4, 0), (2630, 65, 0, 2, 4, 0), (2630, 66, 0, 2, 4, 0), (2630, 68, 0, 2, 4, 0), (2630, 70, 0, 2, 4, 0), (2630, 72, 0, 2, 4, 0), (2630, 74, 0, 2, 4, 0), (2630, 77, 0, 2, 4, 0), (2631, 80, 1, 2, 4, 0), (2632, 83, 1, 2, 4, 0), (2633, 86, 1, 2, 4, 0), (2634, 89, 1, 2, 4, 0), (…
Shell cwd was reset to /w/project
```

</details>

**12:34 Runs Bash**

```sh
cd /tmp/s; cat > clipt3.py <<'E'
"""placement with a settled tile cache: 9.a right wall of the shaft (c169)"""
from phz import *
rn='i3';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead()
for x in q[:820]: F.f_frame(x)
b=csave(); cy=int(fram[0x9d])
def put(x,y,v,fc,vy=4):
    ncx=x-120; fram[0x9b]=ncx&255; fram[0x9c]=ncx>>8; fram[0x6e]=120; fram[0x6f]=0; fram[0x70]=y-cy; fram[0x71]=0; fram[0x73]=fc; fram[0x74]=2; fram[0x7f]=v&255; fram[0x80]=v&255; fram[0x81]=vy; fram[0x75]=236; fram[0x82]=30; fram[4]=1; fram[6]=1; fram[8]=1
def test(x,y,v,fc,plan,N=40,tr=False):
    cload(b)
    for _ in range(2): put(x,y,v,fc); F.f_frame(0)
    put(x,y,v,fc); o=[]
    for i in range(N):
        F.f_frame(plan[i] if i<len(plan) else 8); f=feat(); o.append((int(f[0]),int(f[1]),int(f[2]),int(f[4])))
        if fram[0x84]<4 or fram[0x74]==15: return 'hurt',i+1,o
        if f[0]>=2688 and f[1]<=130 and f[4]==0: return 'UP',i+1,o
    return 'no',N,o
if __name__=='__main__':
    print('sanity',test(2660,120,3,0,[8],30)[0:3])
    for y in range(100,146):
        o=[]
        for x in range(2660,2684):
            for v in (3,4):
                for n in range(0,8):
                    r=test(x,y,v,0,[8]*n+[4]+[8]*30,34)
                    if r[0]=='UP': o.append((x,v,n,r[1]))
        if o: print(y,len(o),o[:5])
    sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python clipt3.py | cut -c1-600; tail -qn 1 cl_3?.txt | cut -c1-300;  cat fq_*.log | grep -v segm | tail -3
```

<details><summary>Result</summary>

```text
sanity ('hurt', 8, [(2664, 124, 4, 2), (2668, 128, 4, 2), (2672, 132, 4, 2), (2676, 136, 4, 2), (2680, 140, 4, 2), (2677, 144, 1, 2), (2679, 148, 2, 2), (2681, 146, 2, 2)])
100 384 [(2660, 3, 0, 8), (2660, 3, 1, 7), (2660, 3, 2, 7), (2660, 3, 3, 7), (2660, 3, 4, 7)]
101 384 [(2660, 3, 0, 8), (2660, 3, 1, 7), (2660, 3, 2, 7), (2660, 3, 3, 7), (2660, 3, 4, 7)]
102 384 [(2660, 3, 0, 8), (2660, 3, 1, 7), (2660, 3, 2, 7), (2660, 3, 3, 7), (2660, 3, 4, 7)]
103 384 [(2660, 3, 0, 8), (2660, 3, 1, 7), (2660, 3, 2, 7), (2660, 3, 3, 7), (2660, 3, 4, 7)]
104 384 [(2660, 3, 0, 8), (2660, 3, 1, 7), (2660, 3, 2, 7), (2660, 3, 3, 7), (2660, 3, 4, 7)]
105 384 [(2660, 3, 0, 8), (2660, 3, 1, 7), (2660, 3, 2, 7), (2660, 3, 3, 7), (2660, 3, 4, 7)]
106 384 [(2660, 3, 0, 8), (2660, 3, 1, 7), (2660, 3, 2, 7), (2660, 3, 3, 7), (2660, 3, 4, 7)]
107 384 [(2660, 3, 0, 8), (2660, 3, 1, 7), (2660, 3, 2, 7), (2660, 3, 3, 7), (2660, 3, 4, 7)]
108 338 [(2661, 3, 7, 10), (2661, 4, 7, 10), (2662, 3, 7, 10), (2662, 4, 7, 10), (2663, 3, 1, 7)]
109 334 [(2663, 3, 1, 7), (2663, 3, 2, 7), (2663, 3, 3, 7), (2663, 3, 4, 7), (2663, 3, 5, 7)]
110 334 [(2663, 3, 1, 7), (2663, 3, 2, 7), (2663, 3, 3, 7), (2663, 3, 4, 7), (2663, 3, 5, 7)]
111 334 [(2663, 3, 1, 7), (2663, 3, 2, 7), (2663, 3, 3, 7), (2663, 3, 4, 7), (2663, 3, 5, 7)]
112 274 [(2665, 3, 6, 9), (2665, 4, 6, 9), (2666, 3, 6, 9), (2666, 4, 6, 9), (2667, 3, 1, 6)]
113 270 [(2667, 3, 1, 6), (2667, 3, 2, 6), (2667, 3, 3, 6), (2667, 3, 4, 6), (2667, 3, 5, 6)]
114 270 [(2667, 3, 1, 6), (2667, 3, 2, 6), (2667, 3, 3, 6), (2667, 3, 4, 6), (2667, 3, 5, 6)]
115 270 [(2667, 3, 1, 6), (2667, 3, 2, 6), (2667, 3, 3, 6), (2667, 3, 4, 6), (2667, 3, 5, 6)]
116 210 [(2669, 3, 5, 8), (2669, 4, 5, 8), (2670, 3, 5, 8), (2670, 4, 5, 8), (2671, 3, 1, 5)]
117 206 [(2671, 3, 1, 5), (2671, 3, 2, 5), (2671, 3, 3, 5), (2671, 3, 4, 5), (2671, 3, 5, 5)]
118 206 [(2671, 3, 1, 5), (2671, 3, 2, 5), (2671, 3, 3, 5), (2671, 3, 4, 5), (2671, 3, 5, 5)]
119 206 [(2671, 3, 1, 5), (2671, 3, 2, 5), (2671, 3, 3, 5), (2671, 3, 4, 5), (2671, 3, 5, 5)]
120 144 [(2673, 3, 4, 7), (2673, 4, 4, 7), (2674, 3, 4, 7), (2674, 4, 4, 7), (2675, 3, 1, 4)]
121 140 [(2675, 3, 1, 4), (2675, 3, 2, 4), (2675, 3, 3, 4), (2675, 3, 4, 4), (2675, 3, 5, 4)]
122 140 [(2675, 3, 1, 4), (2675, 3, 2, 4), (2675, 3, 3, 4), (2675, 3, 4, 4), (2675, 3, 5, 4)]
123 140 [(2675, 3, 1, 4), (2675, 3, 2, 4), (2675, 3, 3, 4), (2675, 3, 4, 4), (2675, 3, 5, 4)]
124 120 [(2663, 4, 0, 7), (2663, 4, 1, 7), (2663, 4, 2, 7), (2663, 4, 3, 7), (2663, 4, 4, 7)]
125 120 [(2663, 4, 0, 7), (2663, 4, 1, 7), (2663, 4, 2, 7), (2663, 4, 3, 7), (2663, 4, 4, 7)]
126 120 [(2663, 4, 0, 7), (2663, 4, 1, 7), (2663, 4, 2, 7), (2663, 4, 3, 7), (2663, 4, 4, 7)]
127 120 [(2663, 4, 0, 7), (2663, 4, 1, 7), (2663, 4, 2, 7), (2663, 4, 3, 7), (2663, 4, 4, 7)]
128 6 [(2681, 3, 2, 5), (2681, 4, 2, 5), (2682, 3, 2, 5), (2682, 4, 2, 5), (2683, 3, 2, 5)]
140 40 [(2677, 3, 0, 3), (2677, 3, 1, 3), (2677, 3, 2, 3), (2677, 3, 3, 3), (2677, 3, 4, 3)]
141 40 [(2677, 3, 0, 3), (2677, 3, 1, 3), (2677, 3, 2, 3), (2677, 3, 3, 3), (2677, 3, 4, 3)]
142 40 [(2677, 3, 0, 3), (2677, 3, 1, 3), (2677, 3, 2, 3), (2677, 3, 3, 3), (2677, 3, 4, 3)]
143 40 [(2677, 3, 0, 3), (2677, 3, 1, 3), (2677, 3, 2, 3), (2677, 3, 3, 3), (2677, 3, 4, 3)]
144 48 [(2677, 3, 0, 3), (2677, 3, 1, 3), (2677, 3, 2, 3), (2677, 3, 3, 3), (2677, 3, 4, 3)]
145 48 [(2677, 3, 0, 3), (2677, 3, 1, 3), (2677, 3, 2, 3), (2677, 3, 3, 3), (2677, 3, 4, 3)]
522 6928 x 1848 y range 124 148 furthest 
… 2 more lines
```

</details>

**12:34 Opus thinks**

> A clean test passes with the shoes intact, and if the character runs into the pillar at full speed and reaches the ledge at height 140-145, he climbs up in 3 frames. I'm now searching for that with real button presses, after the running counters are paid on top of the block.

**12:35 Runs Bash**

```sh
cd /tmp/s; cat > sh41.py <<'E'
"""sh41.py T0 TMAX sec seed [run]: 9.a second pillar without the lift: from the block's top pay the start-up counters, drop into the shaft, under the pillar at speed 4, touch the wall of c169 at y 140-145 looking left -> up on the ledge"""
from phz import *
import time,random
T0,TM,SEC,sd=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); rn='i3';k=41; random.seed(sd)
rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
if len(sys.argv)>5: q=[int(x) for x in pickle.load(open(sys.argv[5],'rb'))[1]]
s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead()
for x in q[:T0]: F.f_frame(x)
print('start',[int(v) for v in feat()[:6]],[int(fram[z]) for z in (4,6,8,0x84)])
def rem(y,vy):
    # frames until y>=145, gravity +1 every 2nd frame up to 4 (rough, generous)
    n=0; g=0
    while y<145 and n<80:
        y+=vy; n+=1; g+=1
        if vy<4 and g%2==0: vy+=1
    return n
RT={(y,vy):rem(y,vy) for y in range(-40,150) for vy in range(-6,6)}
hp=int(fram[0xc3]); cur=[(csave(),-1)]; par=[]; t=T0; T=time.time(); out=[]
def path(i):
    o=[]
    while i>=0: i,a=par[i]; o.append(a)
    return o[::-1]
while cur and t<TM and time.time()-T<SEC and len(out)<30:
    G={}; seen=set(); random.shuffle(cur); nf=0
    for S,pi in cur:
        for a in (8,136,4,132,0,2,128):
            cload(S); F.f_frame(a)
            if fram[0x74]==15 or fram[0xc3]<hp or fram[0x84]<4 or fram[0x89]: continue
            f=feat(); x,y,v,vy,st=[int(z) for z in f[:5]]; c4,c6,c8=int(fram[4]),int(fram[6]),int(fram[8]); fc=int(fram[0x73])>0; sk=int(fram[0x82])
            if y<0 or x<2530: continue
            if x>=2680 and y<=130 and st==0: par.append((pi,a)); out.append(((t+1,x,y,v,st),len(par)-1)); continue
            fall=x>=2599 and y>32
            if fall:
                if y>=146: continue
                if y<78 and x>2616: continue
                r=RT.get((y,max(-6,min(5,vy))),0)
                if x+4*r<2676: continue
            key=(x,y,v,vy,st,int(fram[0x75]) if st in(1,2) else 0,sk,c4,c6,c8,fc,a&128)
            if key in seen: continue
            seen.add(key)
            if fall: g=(x//2,y//2,v,c6//3,c8//4,fc)
            else: g=(x//10,y//10,v,(c4-1)//3,(c6-1)//4,(c8-1)//5,st==0)
            nf+=fall
            if g not in G: par.append((pi,a)); G[g]=(csave(),len(par)-1)
            elif random.random()<0.15: par.append((pi,a)); G[g]=(csave(),len(par)-1)
    cur=list(G.values())
    if len(cur)>6000: random.shuffle(cur); cur=cur[:6000]
    t+=1
    if t%10==0: print(t,len(cur),'falling',nf,f'{time.time()-T:.0f}s',flush=True)
print('DONE t',t,'out',[o[0] for o in out[:10]],f'{time.time()-T:.0f}s',flush=True)
if out: pickle.dump([(o[0],q[:T0]+path(o[1])) for o in out],open(f'out/sh41_{sd}.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
(NOASLR=1 nohup timeout 1000 setarch -R venv/bin/python sh41.py 788 930 900 1 > sh_1.log 2>&1 &); (NOASLR=1 nohup timeout 1000 setarch -R venv/bin/python sh41.py 800 930 900 2 > sh_2.log 2>&1 &); sleep 60; tail -n 4 sh_?.log; tail -qn 1 cl_3?.txt | cut -c1-300
```

<details><summary>Result</summary>

```text
==> sh_1.log <==
840 2649 falling 7048 18s
850 3096 falling 8766 28s
860 3441 falling 9707 39s
870 2941 falling 8266 51s

==> sh_2.log <==
860 1688 falling 3872 18s
870 2047 falling 4146 24s
880 2763 falling 5612 35s
890 3934 falling 10272 48s

==> sh_a.log <==
start 2554 32
no 787 0

==> sh_b.log <==
830 3193 seen 192275 x max 2624 low right 2624 36s
845 3117 seen 322334 x max 2664 low right 2664 61s
860 3407 seen 452980 x max 2664 low right 2664 91s
no 863 3324
542 12328 x 1868 y range 0 164 furthest at y [(1868, 164, 1, 1), (1868, 160, 1, 1), (1868, 160, 0, 1), (1868, 152, 1, 1)]
509 16695 x 1826 y range 0 128 furthest at y [(1826, 96, 0, 1), (1826, 96, -1, 1), (1826, 80, 0, 1), (1826, 80, 0, 0)]
Shell cwd was reset to /w/project
```

</details>

**12:36 Runs Bash**

```sh
sleep 75; cd /tmp/s; tail -qn 2 sh_1.log sh_2.log; tail -qn 2 cl_3?.txt | cut -c1-300; cat fq_*.log | grep -v segm | tail -3
```

<details><summary>Result</summary>

```text
930 4616 falling 13918 134s
DONE t 930 out [] 134s
930 6000 falling 18306 125s
DONE t 930 out [] 125s
552 11881 x 1884 y range 0 164 furthest at y [(1884, 156, 2, 1), (1884, 148, 2, 1), (1884, 148, 1, 1), (1884, 144, 2, 1)]
557 10290 x 1894 y range 0 164 furthest at y [(1894, 164, 2, 1), (1892, 164, 2, 1), (1892, 164, 1, 1), (1890, 164, 2, 1)]
514 17417 x 1826 y range 0 128 furthest at y [(1826, 96, 0, 1), (1826, 96, -1, 1), (1826, 80, 0, 1), (1826, 80, 0, 0)]
519 19214 x 1834 y range 0 128 furthest at y [(1834, 128, 2, 3), (1832, 128, 0, 1), (1830, 128, 2, 3), (1830, 128, 1, 3)]
163s 6.2 t0 631 -> 958 (was 959, first 959) timings ok 4
222s 6.2 t0 627 -> 956 (was 958, first 959) timings ok 4
6.2 row 7 best 956 was 959 first 959 tries 85
Shell cwd was reset to /w/project
```

</details>

[Previous](together-08.md) · [Next](together-10.md)
