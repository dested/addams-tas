# Opus, working together, part 8 of 11

[Previous](together-07.md) · [Next](together-09.md)

**09:48 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/d1beam.py').read()
s=s.replace("B_.setdefault(v[3]//12,[]).append(v)","B_.setdefault((v[3]//16,v[2]//32),[]).append(v)")
s=s.replace("""    for b in B_.values(): b.sort(key=lambda v:-v[2]); cur+= [(v[0],v[1]) for v in b[:max(20,W//len(B_))]]""","""    mx=max(v[2] for v in nxt.values()) if nxt else 0
    for b in B_.values(): random.shuffle(b); b.sort(key=lambda v:-(v[2]//4)); cur+= [(v[0],v[1]) for v in b[:max(12,W//len(B_))]]""")
s=s.replace("if x>1412 : continue","if x>1412 or (x>1216 and y<100) or (x>1290 and y<150) or x<1000+(len(hh)-230)*2.2-320: continue")
s=s.replace("print(t,len(cur),'furthest per height',{b*12:max(v[2] for v in B_[b]) for b in sorted(B_)},f'{time.time()-T:.0f}s',flush=True)","print(t,len(cur),'furthest at y>=176:',max([v[2] for v in nxt.values() if v[3]>=176 and v[2]>1200] or [0]),f'{time.time()-T:.0f}s',flush=True)")
s=s.replace("rn='f2';k=12","random.seed(int(sys.argv[4])); rn='f2';k=12").replace("out/d1door.pkl","out/d1door_%s.pkl'%sys.argv[4]+'")
open('/tmp/s/d1beam.py','w').write(s)
E
grep -n "d1door" d1beam.py | cut -c1-200; for a in "250 900 1" "258 900 2" "266 900 3"; do set -- $a; NOASLR=1 timeout 100 setarch -R venv/bin/python d1beam.py $1 $2 85 $3 > d1b_$3.log 2>&1 & done; wait; tail -n 3 d1b_*.log | cut -c1-700
```

<details><summary>Result</summary>

```text
31:    n,h=min(found); print('DOOR after',n,'frames',[h[-60:]]); pickle.dump(h,open('out/d1door_%s.pkl'%sys.argv[4]+'','wb'))
==> d1b_1.log <==
340 814 furthest at y>=176: 0 21s
370 801 furthest at y>=176: 0 34s
400 821 furthest at y>=176: 0 46s

==> d1b_2.log <==
348 813 furthest at y>=176: 0 22s
378 796 furthest at y>=176: 0 35s
408 806 furthest at y>=176: 0 47s

==> d1b_3.log <==
356 794 furthest at y>=176: 0 21s
386 814 furthest at y>=176: 0 33s
416 812 furthest at y>=176: 0 44s
Shell cwd was reset to /w/project
```

</details>

**09:49 Opus**

The gap is narrower than I thought: he has to drop past the platform edge at column 78 with only about 2 px a frame. I'll keep the slow states too.

**09:49 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/d1beam.py').read()
s=s.replace("B_.setdefault((v[3]//16,v[2]//32),[]).append(v)","B_.setdefault((v[3]//16,v[2]//16,v[4]),[]).append(v)").replace("(csave(),hh,x,y)","(csave(),hh,x,y,vx)")
s=s.replace("b.sort(key=lambda v:-(v[2]//4))","b.sort(key=lambda v:-(v[2]//8))").replace("max(12,W//len(B_))","max(5,W//len(B_))").replace("(x>1290 and y<150)","(x>1240 and y<146) or (x<1200 and len(hh)>330)").replace("found.append((len(hh),hh))","found.append((len(hh),hh)) if not(fram[0x8a]!=13 or fram[0x8b]!=1) else None")
s=s.replace("(t-T0)%30==0","(t-T0)%20==0")
open('/tmp/s/d1beam.py','w').write(s)
E
for a in "262 700 1" "268 700 2" "274 700 3"; do set -- $a; NOASLR=1 timeout 70 setarch -R venv/bin/python d1beam.py $1 $2 55 $3 > d1b_$3.log 2>&1 & done; wait; tail -n 4 d1b_*.log | cut -c1-500
```

**09:49 Runs Bash**

```sh
timeout 60 /w/project/shared/bin/team read | tail -14 | cut -c1-1500; date
```

<details><summary>Result</summary>

```text
==> d1b_1.log <==
362 489 furthest at y>=176: 1251 28s
382 996 furthest at y>=176: 1325 34s
402 1738 furthest at y>=176: 1403 45s
DOOR after 405 frames [(2, 2, 2, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 2, 2, 8, 8, 8, 8, 10, 10, 10, 10, 8, 8, 10, 10, 10, 10, 8, 8, 10, 10, 0, 0, 10, 10, 10, 10, 8, 8, 8, 8, 10, 10, 136, 136, 8, 8, 8, 8, 8, 8, 8, 8, 0)]

==> d1b_2.log <==
348 476 furthest at y>=176: 0 18s
368 500 furthest at y>=176: 1248 22s
388 858 furthest at y>=176: 1305 28s
408 1388 furthest at y>=176: 1362 38s

==> d1b_3.log <==
294 1 furthest at y>=176: 0 0s
314 0 furthest at y>=176: 0 0s
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
nothing new
Sun Dec 27 02:50:18 MST 2026
```

</details>

**09:51 Opus thinks**

> The d.1 passage now works with real buttons: he clears the door at frame 405, about 60 frames ahead of the old run, so I'll polish it later. Next I'm checking how the hat's clock is called, in case it can stand still.

**09:51 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n '^00c23d' dis.txt | cut -d: -f1); sed -n "$((L-18)),$((L))p" dis.txt | cut -c1-40 | paste - - - - - -; grep -n "JSR \$c214\|JSR \$c21\|JSR \$c22\|JSR \$c1d3" dis.txt | cut -c1-44; echo ---; for a in 85a0 9cd5 9d47 9d56 9d99 9dbd df80; do L=$(grep -n "^00$a" dis.txt | cut -d: -f1); [ -n "$L" ] && sed -n "$((L-6)),$((L+16))p" dis.txt | cut -c1-34 | paste - - - - - - - ; echo .…
```

<details><summary>Result</summary>

```text
[23 lines of game data left out]
---
..
[24 lines of game data left out]
..
..
[11 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**09:51 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n '^0085b9' dis.txt | cut -d: -f1); sed -n "$((L-75)),$((L+75))p" dis.txt | cut -c1-38 | paste - - - - - - | cut -c1-240
```

<details><summary>Result</summary>

```text
[25 lines of game data left out]
; <- 8397 862c
Shell cwd was reset to /w/project
```

</details>

**09:51 Runs Bash**

```sh
sed -n 26,48p /w/project/shared/notes/any-percent-notes.md | cut -c1-900; echo ======; sed -n 1,60p /w/project/shared/notes/neon-superzip.md | cut -c1-700
```

<details><summary>Result</summary>

```text
* Skid table `$C942` (48 bytes), ice table `$C972` (192 bytes), then code. Same values as on the Mega Drive.
* Out of bounds: when the camera scrolls, `SBC` works on the low byte of `$70` and the borrow is not taken from `$71` (`$C508`..`$C548`): below 0 he moves
  +256 pixels a frame. Rows are 8 bits, so he comes back at the top. That is what their "vertical oob zip" does.
* Outside the map the collision code reads whatever is in RAM. **Solid ice tiles ($4D) exist there in rooms 1.0, 0.0 and 0.1**, at the very start of the game.

## Neon's ice overflow on the SNES: half there, and not enough (checked 10:40)
* The holes exist: equality-only caps, skid table read past its end, write indexed by speed, walk-through doors keep speed and skid counter.
* Poking area `$8A`=`$0E` and `$5E`=`$FF` in the conservatory does load the Vault, Treasury or the Judge's room. So the *target* is right.
* But `$82` is one byte: at most 222 on ice and 246 on normal floor. The speeds that can be read out are 1 to 4, 48, 58, 87, 96. From there speed only
  steps up when the byte at `$02+2*speed` counts to zero, and `$78` (sprite pointer), `$86` (pad), `$C2` are rewritten every frame. So speed 68 (`$8A`)
  and 46 (`$5E`) are out of reach. Reachable writes are `$62` (platform flag), `$76`, `$B0`, `$C2`: nothing worth having.
* Ice only gives more than the cap with 2 or 3 as cap (one pair of shoes or none), since the table's largest value is 4.

## How the clip really works (from their run + the code, 11:00)
* Only on walls to his **right**. He coasts right at 3 or 4 px/frame in the air while *facing left* (one tap of Left; the skid counter keeps him going).
  Foot sensor = x+21+speed. If it is in the wall on a frame where his feet are 0-3 px below a tile edge and the tile above the foot tile is solid,
  `$BB14` adds 4 to x and says "not landed". 16 px lower it happens again; then his centre (x+16) is in rock and `$BA49` lifts him 16 px every frame.
* 2 px/frame is one pixel short on both sides, as on the Mega Drive; so the first pair of shoes is needed.
* +256 teleport (`$B5DF`): landing computes y in one byte. If he lands with his head less than 16-f px below the top of the screen (f = camera y mod 16, not 0)
  the result is negative and he is 256 px lower, below the screen. While falling there, the byte-wise scroll subtraction adds 256 px **every frame**.
  Needs a room that scrolls vertically and rock at least 6 rows high to get that near to the top of the screen.
* Crouched in rock he moves 12 px/frame **if he faces right and the tile below-left of his sensor is solid**, else 1 px.
* Outside the map: junk doors $20-$23 (press Up) and $24-$27 (touch) leave without the door animation: about 55 frames less than a real door.
======
Owner: Neon.

# +12 px/frame Crouch-Unstick Horizontal Super-Zip (`$B488..$B506`)

## 1. Exact Mechanism (65816 Disassembly)
When `$74 == 3` (crouching) and Down is **not** held (`$85 & $04 == 0`), `$B056` calls `$B488`:
- If Down *is* held (`$85 & $04 != 0`), `$B48E` jumps to `$BCC3` (ground check `$B9F6` -> if `(x+16, y+16)` is solid `$02`, lifts `y -= 16`!).
- If Down is **released**, `$B488` skips `$BCC3` completely (no `y -= 16`!) and probes `(x+10, y+15)` (`$B491`) and `(x+24, y+15)` (`$B49F`) for solid `$02`.
  - If **neither** is `$02`: stands up (`STZ $74`).
  - If **either** is `$02` and `$62 & $7F == 0` (not on platform) and `$67 == 0`:
    - Facing right (`$73 == 0`): checks `$23,x == $02` (tile at `(row+1, col-1)`). If `$
… 31 more lines
```

</details>

**09:51 Opus thinks**

> Neon's note suggests a crouched slide of 12 pixels a frame through two-row rock, so I'll check what the game reads from row 14, which lies outside the map.

**09:51 Runs Bash**

```sh
cd /tmp/s; cat > r14.py <<'E'
from phz import *
rn='f2'; k=int(sys.argv[1]); r0,r1=int(sys.argv[2]),int(sys.argv[3]); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; F.f_load(s); m=np.array(fram[:0x20000]).astype(int); w=int(m[0x93])
for r in range(r0,r1):
    ks=[int(m[0x400+m[0x3000+r*w+c]]) for c in range(w)]; o=[];p=None
    for c,x in enumerate(ks):
        if x!=p: o.append([c,x,1]); p=x
        else: o[-1][2]+=1
    print(r,' '.join(f"c{a}:{x:02x}*{n}" for a,x,n in o)[:330])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python r14.py 14 11 24
```

<details><summary>Result</summary>

```text
11 c0:02*6 c6:00*242 c248:02*6
12 c0:02*6 c6:00*242 c248:02*6
13 c0:02*10 c10:00*1 c11:02*12 c23:00*1 c24:02*3 c27:00*1 c28:02*6 c34:00*1 c35:02*7 c42:00*1 c43:02*2 c45:00*1 c46:02*1 c47:00*1 c48:02*7 c55:00*1 c56:02*6 c62:00*1 c63:02*11 c74:00*1 c75:02*4 c79:00*1 c80:02*5 c85:00*1 c86:02*10 c96:00*1 c97:02*5 c102:00*1 c103:02*6 c109:00*1 c110:02*8 c118:00*1 c119:02*8 c127:00*1 c128:02*11 c13
14 c0:00*254
15 c0:00*254
16 c0:00*32 c32:02*222
17 c0:02*254
18 c0:02*254
19 c0:02*254
20 c0:02*40 c40:00*59 c99:02*1 c100:00*44 c144:02*1 c145:00*4 c149:02*3 c152:00*12 c164:02*1 c165:00*1 c166:02*1 c167:00*8 c175:02*1 c176:00*14 c190:02*1 c191:00*11 c202:02*1 c203:00*2 c205:01*1 c206:00*14 c220:01*1 c221:00*33
21 c0:00*14 c14:01*1 c15:00*1 c16:0f*2 c18:00*14 c32:0f*1 c33:00*15 c48:82*2 c50:00*14 c64:82*1 c65:00*62 c127:02*1 c128:00*126
22 c0:00*26 c26:82*1 c27:02*1 c28:00*10 c38:02*1 c39:00*42 c81:02*1 c82:00*58 c140:02*2 c142:01*1 c143:00*4 c147:02*1 c148:00*8 c156:02*1 c157:00*1 c158:01*1 c159:00*19 c178:01*1 c179:02*1 c180:00*14 c194:01*1 c195:00*17 c212:84*1 c213:01*1 c214:00*3 c217:02*1 c218:00*10 c228:84*1 c229:00*8 c237:02*3 c240:00*1 c241:02*1 c242:00*10 
23 c0:02*1 c1:00*1 c2:02*1 c3:00*18 c21:02*1 c22:00*1 c23:01*1 c24:00*3 c27:02*1 c28:00*10 c38:84*1 c39:00*113 c152:82*2 c154:00*14 c168:82*1 c169:00*85
Shell cwd was reset to /w/project
```

</details>

**09:52 Opus thinks**

> A leftover door to room d.8 sits just left of this room's edge, about 150 pixels from the entry point behind a one-tile wall. I'll test whether that door works from there and whether he can pass through a left wall at all.

**09:52 Runs Bash**

```sh
cd /tmp/s; cat > left1.py <<'E'
from phz import *
rn='f2'; k=14; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; F.f_load(s); F.f_dead()
for _ in range(3): F.f_frame(0)
C=csave()
def put(x,y,vx=0,vy=0,st=2,face=0):
    cload(C); x&=0xffff; fram[0x6e]=x&255; fram[0x6f]=x>>8; fram[0x70]=y&255; fram[0x71]=y>>8&255; fram[0x74]=st; fram[0x80]=vx&255; fram[0x81]=vy&255; fram[0x73]=face
R_={}
for y in range(16,130,4):
    for x in range(-200,-8,4):
        put(x,y); 
        for i in range(40):
            F.f_frame(0)
            if fram[0x89]: R_.setdefault((int(fram[0x8a]),int(fram[0x8b]),int(fram[0x89]),int(fram[0x8d])),[]).append((x,y,i)); break
            if fram[0x74]==15: break
print('TEST placement left of the wall:'); 
for t,v in R_.items(): print(f'to {t[0]:x}.{t[1]:x} type {t[2]} slot {t[3]}',len(v),'e.g.',v[:6],v[-3:])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python left1.py
```

**09:52 Runs Bash**

```sh
cd /tmp/s; for a in ba49 baa0 bae0; do :; done; L=$(grep -n '^00b9f6' dis.txt | cut -d: -f1); sed -n "$L,$((L+175))p" dis.txt | cut -c1-36 | paste - - - - - - | cut -c1-230
```

<details><summary>Result</summary>

```text
TEST placement left of the wall:
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[30 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**09:52 Opus**

Nothing reacted. I'll look at how the game builds its table of tiles around him, and what it does with negative x.

**09:53 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n '^00bd94' dis.txt | cut -d: -f1); sed -n "$L,$((L+66))p" dis.txt | cut -c1-36 | paste - - - - - - | cut -c1-230; echo ----; L=$(grep -n '^00b8a8' dis.txt | cut -d: -f1); sed -n "$L,$((L+50))p" dis.txt | cut -c1-36 | paste - - - - - - | cut -c1-230
```

<details><summary>Result</summary>

```text
[22 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**09:53 Runs Bash**

```sh
cd /tmp/s; cat > left2.py <<'E'
from phz import *
rn='f2'; k=14; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; F.f_load(s); F.f_dead()
for _ in range(3): F.f_frame(0)
C=csave()
def put(x,y,vx=0,vy=0,st=2,face=0):
    cload(C); x&=0xffff; fram[0x6e]=x&255; fram[0x6f]=x>>8; fram[0x70]=y&255; fram[0x71]=y>>8&255; fram[0x74]=st; fram[0x80]=vx&255; fram[0x7f]=vx&255; fram[0x81]=vy&255; fram[0x73]=face
sg=lambda v:v-65536 if v>32767 else v
for x,y in ((-120,60),(-120,76),(-40,100),(-10,100),(0,100),(4,100)):
    put(x,y); o=[]
    for i in range(24):
        F.f_frame(0)
        o.append((sg(int(fram[0x6e])|int(fram[0x6f])<<8),sg(int(fram[0x70])|int(fram[0x71])<<8),int(fram[0x74]),int(fram[0x9b])))
    print('TEST',x,y,o[::3])
# brute force at the left wall: which states pass it
import itertools,time
T=time.time(); hit={}
n=0
for y in range(80,96,1):
  for x in range(4,16):
    for vx in (-4,-3,-2,-1,0,1,2,3):
      for face in (0,64):
        for st,vy in ((2,2),(2,4),(0,0),(3,0)):
          for inp in (0,4,8,2):
            put(x,y,vx,vy,st,face); n+=1; mn=x
            for i in range(9):
                F.f_frame(inp); X=sg(int(fram[0x6e])|int(fram[0x6f])<<8); mn=min(mn,X)
            if mn<3 and mn<x-0: hit.setdefault(x,[]).append((mn,y,vx,face,st,vy,inp))
print(n,'tries',f'{time.time()-T:.0f}s',{x:(len(v),sorted(v)[:3]) for x,v in sorted(hit.items())})
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 110 setarch -R venv/bin/python left2.py | cut -c1-2500
```

<details><summary>Result</summary>

```text
TEST -120 60 [(-120, 60, 2, 0), (-120, 60, 2, 0), (-120, 64, 2, 0), (-120, 70, 2, 0), (-120, 79, 2, 0), (-120, 89, 2, 0), (-120, 101, 2, 0), (-120, 113, 2, 0)]
TEST -120 76 [(-120, 76, 2, 0), (-120, 76, 2, 0), (-120, 80, 2, 0), (-120, 86, 2, 0), (-120, 95, 2, 0), (-120, 105, 2, 0), (-120, 117, 2, 0), (-120, 129, 2, 0)]
TEST -40 100 [(-40, 100, 2, 0), (-40, 48, 0, 0), (-40, 0, 0, 0), (-40, -17, 0, 0), (-40, -17, 0, 0), (-40, -17, 0, 0), (-40, -17, 0, 0), (-40, -17, 0, 0)]
TEST -10 100 [(-10, 100, 2, 0), (-18, 68, 2, 0), (-18, 72, 2, 0), (-18, 78, 2, 0), (-18, 87, 2, 0), (-18, 97, 2, 0), (-18, 109, 2, 0), (-18, 121, 2, 0)]
TEST 0 100 [(0, 100, 2, 0), (0, 48, 0, 0), (0, 0, 0, 0), (0, -33, 2, 0), (0, -33, 2, 0), (0, -48, 0, 0), (0, -48, 2, 0), (0, -48, 2, 0)]
TEST 4 100 [(4, 100, 2, 0), (4, 100, 2, 0), (4, 104, 2, 0), (4, 110, 2, 0), (0, 80, 0, 0), (0, 32, 0, 0), (0, -16, 0, 0), (0, -33, 2, 0)]
49152 tries 16s {4: (744, [(-5, 80, -4, 0, 3, 0, 0), (-5, 80, -4, 0, 3, 0, 4), (-5, 80, -4, 0, 3, 0, 8)]), 5: (704, [(-4, 80, -4, 0, 3, 0, 0), (-4, 80, -4, 0, 3, 0, 4), (-4, 80, -4, 0, 3, 0, 8)]), 6: (260, [(2, 80, -4, 0, 0, 0, 0), (2, 80, -4, 0, 0, 0, 2), (2, 80, -4, 0, 2, 2, 0)])}
Shell cwd was reset to /w/project
```

</details>

**09:53 Opus thinks**

> Left of the room's start, the game reads the end of the same room one row lower, so a crouched Gomez sliding through the wall might reach the train room's end. I'm checking whether real buttons can get him into that left wall.

**09:53 Runs Bash**

```sh
cd /tmp/s; cat > d3end.py <<'E'
from phz import *
rn='f2'; k=14; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; F.f_load(s); F.f_dead(); m=np.array(fram[:0x20000]).astype(int); w=254
for r in range(0,15):
    print('%2d '%r+' '.join(('D%x'%(m[0x3000+i]&15) if 0x18<=m[0x3000+i]<0x2a else '..' if m[0x400+m[0x3000+i]]==0 else '##' if m[0x400+m[0x3000+i]]==2 else '%02x'%m[0x400+m[0x3000+i]]) if (i:=r*w+cc)>=0 else '??' for cc in range(-9,8)))
E
cat >> d3end.py <<'E'
sg=lambda v:v-65536 if v>32767 else v
for _ in range(3): F.f_frame(0)
C=csave()
def put(x,y,vx=0,vy=0,st=2,face=0):
    cload(C); x&=0xffff; fram[0x6e]=x&255; fram[0x6f]=x>>8; fram[0x70]=y&255; fram[0x71]=y>>8&255; fram[0x74]=st; fram[0x80]=vx&255; fram[0x7f]=vx&255; fram[0x81]=vy&255; fram[0x73]=face
out={}
for inp in (0,1,4,8,1|4):
  for x in range(-110,16,2):
    for y in (100,128,144):
      for st,face in ((2,64),(3,64),(0,64)):
        put(x,y,0,0,st,face)
        for i in range(70):
            F.f_frame(inp if i>20 or inp!=1 else 0)
            if fram[0x89]: out.setdefault((f'{int(fram[0x8a]):x}.{int(fram[0x8b]):x}',int(fram[0x89])),[]).append((inp,x,y,st,i)); break
print('TEST',{k:(len(v),sorted(v,key=lambda t:-t[1])[:5]) for k,v in out.items()})
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python d3end.py | cut -c1-900
cat > lwall.py <<'E'
"""exhaustive walk near the left wall of a room from the entry state, real buttons: smallest x he can get, per state"""
from phz import *
import time
rn=sys.argv[1]; k=int(sys.argv[2]); xmax=int(sys.argv[3]); SEC=float(sys.argv[4]); CAP=int(sys.argv[5]); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; F.f_load(s); F.f_dead()
import random; random.seed(1)
sg=lambda v:v-65536 if v>32767 else v
R=8;L=4;D=2;B=1<<7; A=(L,0,R,D,L|D,R|D,L|B,B,R|B,L|R,D|B)
cur=[(csave(),())]; seen=set(); T=time.time(); best={}; t=0; stop=False
while cur and time.time()-T<SEC and not stop:
    nxt=[]
    for S,h in cur:
        for a in A:
            cload(S); F.f_frame(a); 
            x=sg(int(fram[0x6e])|int(fram[0x6f])<<8); st=int(fram[0x74]); y=int(fram[0x70])
            if fram[0x89] or st==15 or x>xmax: continue
            key=(x,y,st,int(fram[0x7f]),int(fram[0x82]),int(fram[0x81]),int(fram[0x75]) if st in(1,2) else 0,int(fram[0x73]))
            if key in seen: continue
            seen.add(key); hh=h+(a,); 
            b=best.get(st)
            if b is None or x<b[0]: best[st]=(x,y,len(hh),hh,int(fram[0x7f]),int(fram[0x73])); print('state',st,'min x',x,'y',y,'speed',int(fram[0x7f]),'face',int(fram[0x73]),'after',len(hh),f'{time.time()-T:.0f}s',flush=True)
            if x<4: pickle.dump((x,y,hh),open(f'out/lwall_{k}.pkl','wb'))
            nxt.append((csave(),hh,x))
    t+=1
    if len(nxt)>CAP: nxt.sort(key=lambda v:v[2]+random.random()*40); nxt=nxt[:CAP]
    cur=[(a,b) for a,b,_ in nxt]
print('depth',t,'states',len(seen)); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 75 setarch -R venv/bin/python lwall.py f2 14 110 55 2500 | tail -22
```

<details><summary>Result</summary>

```text
 0 ?? ?? ?? ?? ?? ?? ?? ?? ?? ## ## ## ## ## ## ## ##
 1 ## ## ## ## ## ## ## ## ## ## .. .. .. .. .. .. ..
 2 .. .. .. .. .. .. .. .. ## ## .. .. .. .. .. .. ..
 3 .. .. .. .. .. .. .. .. ## ## .. .. .. .. .. .. ..
 4 .. .. .. .. .. .. .. .. ## ## .. .. ## .. .. .. ..
 5 .. .. .. .. .. .. .. .. ## ## .. .. .. .. .. .. ..
 6 .. .. .. .. .. .. .. .. ## ## .. .. .. .. .. .. ..
 7 .. .. .. .. .. .. .. .. ## ## .. 01 01 01 .. .. ..
 8 .. .. .. .. 01 01 01 .. ## ## .. .. .. .. .. .. ..
 9 .. .. .. .. .. .. .. .. ## ## .. .. Dd .. .. .. ..
10 .. .. .. .. .. D8 .. .. ## ## ## ## ## ## ## .. ..
11 .. .. .. ## ## ## ## ## ## ## ## ## ## ## ## .. ..
12 .. .. .. ## ## ## ## ## ## ## ## ## ## ## ## .. ..
13 .. .. .. ## ## ## ## ## ## ## ## ## ## ## ## ## ##
14 ## .. ## ## ## ## ## ## ## .. .. .. .. .. .. .. ..
TEST {('d.8', 1): (72, [(1, -64, 128, 2, 21), (1, -64, 128, 3, 21), (1, -64, 128, 0, 21), (1, -64, 144, 2, 21), (1, -64, 144, 3, 21)])}
state 0 min x 12 y 128 speed 254 face 0 after 19 16s
state 3 min x 13 y 128 speed 255 face 0 after 19 16s
state 1 min x 13 y 128 speed 255 face 64 after 19 16s
state 1 min x 12 y 128 speed 254 face 0 after 19 16s
state 0 min x 11 y 128 speed 254 face 64 after 19 16s
state 3 min x 11 y 128 speed 254 face 64 after 19 16s
state 1 min x 11 y 128 speed 254 face 64 after 19 16s
state 2 min x 9 y 126 speed 253 face 64 after 19 16s
state 0 min x 9 y 128 speed 0 face 64 after 20 17s
state 1 min x 10 y 124 speed 254 face 64 after 20 17s
state 1 min x 9 y 124 speed 254 face 64 after 20 17s
state 3 min x 10 y 128 speed 254 face 0 after 20 17s
state 2 min x 8 y 79 speed 253 face 64 after 20 17s
state 3 min x 9 y 128 speed 254 face 0 after 20 18s
state 3 min x 8 y 128 speed 254 face 0 after 21 18s
state 3 min x 7 y 128 speed 254 face 0 after 21 18s
state 0 min x 8 y 128 speed 0 face 64 after 22 19s
state 1 min x 8 y 128 speed 0 face 64 after 22 19s
state 0 min x 7 y 128 speed 0 face 64 after 22 20s
state 1 min x 7 y 128 speed 0 face 0 after 22 20s
state 2 min x 7 y 126 speed 0 face 64 after 23 21s
depth 49 states 179707
Shell cwd was reset to /w/project
```

</details>

**09:55 Opus thinks**

> Pressing Up at x = -64 is what opens the door to d.8, but real buttons only get him to x = 7, while at x = 5 he already slides through, so he's 2 pixels short. I'll tell Neon and then search those 2 pixels.

**09:55 Runs Bash**

```sh
cd /tmp/s; timeout 60 /w/project/shared/bin/team now "The end of the train room lies directly behind the wall at its start: two columns of rock and a door. He is 2 pixels short of slipping through"; timeout 60 /w/project/shared/bin/team say - <<'E'
STOP PRESS, this may be the biggest thing of the night. Left of x = 0 the game reads the END of the row above. So directly LEFT of the start of d.3 lies the end of d.3, one row lower: the ledge and the door to d.8. Placement test: standing at x = -64 he opens the door to d.8 with Up. Between the start ledge and that door are only TWO columns of rock (x -16 to 15). If he can slip through the left w…
What I know: crouched at x <= 5 (facing left) he slides through at 12 px a frame. From real buttons I get to x = 7 at y 128 (crouched, state 3) and at y 79 to 8. So 2 pixels are missing. The mirror of our air clip exists ($BB22: looking RIGHT, speed >= 0, x -= 4 per frame, needs the foot sensor x+9+speed inside the wall and the tile left of it open), and with speed < 0 he LANDS on the wall's side …
And this is general: EVERY long room has its own end behind its left wall. The same trick would skip every room that starts at the left and has its exit at the right end. 6.0, a.0, 6.2, a.2, 6.4, 5.3-5.6, c.x ... about 25 rooms of 1,000 frames.
Please drop what you do if you can, and think along: how can he get his left side 2 pixels deeper into a wall on his LEFT? Is there any known clip or crouch-push to the left? I search from real buttons at d.3 now.
E
cat > lw2.py <<'E'
"""placement at the left wall c0: from which local states does he get through (TEST)"""
from phz import *
import random,time
rn='f2'; k=14; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; F.f_load(s); F.f_dead()
for _ in range(3): F.f_frame(0)
C=csave(); random.seed(int(sys.argv[1])); sg=lambda v:v-65536 if v>32767 else v
R=8;L=4;D=2;B=1<<7; A=(L,0,R,D,L|D,R|D,L|B,B,R|B,L|R,D|B,1); T=time.time(); ok={}; tr={}
while time.time()-T<50:
    x=random.choice((6,7,7,7,8,8,9)); y=random.choice((128,128,128,random.randrange(20,129))); st=random.choice((0,1,2,3)); 
    if y!=128 and st in(0,3): st=2
    v=random.choice((-4,-3,-2,-1,0,0,0,1,2)); vy=random.choice((-4,-2,0,1,2,4)) if st in (1,2) else 0; face=random.choice((0,64)); s82=random.choice((0,6,22,30,38))
    cload(C); fram[0x6e]=x; fram[0x6f]=0; fram[0x70]=y; fram[0x71]=0; fram[0x74]=st; fram[0x80]=v&255; fram[0x7f]=v&255; fram[0x81]=vy&255; fram[0x73]=face; fram[0x82]=s82; mn=x; q=[]
    for i in range(12):
        if i%random.choice((1,2,3))==0 or not q: a=random.choice(A)
        q.append(a); F.f_frame(a); X=sg(int(fram[0x6e])|int(fram[0x6f])<<8); 
        if X<mn: mn=X; at=i
        if mn<=4: break
    tr[x]=tr.get(x,0)+1
    if mn<=5: ok.setdefault((x,st),[]).append((mn,y,v,face,s82,vy,tuple(q)))
print(tr,{k:(len(v),v[:3]) for k,v in sorted(ok.items())}); sys.stdout.flush(); os._exit(0)
E
for i in 1 2; do NOASLR=1 timeout 75 setarch -R venv/bin/python lw2.py $i > lw2_$i.log 2>&1 & done; wait; cat lw2_*.log | cut -c1-1800
```

<details><summary>Result</summary>

```text
ok
sent as 123
{7: 43235, 8: 29077, 9: 14511, 6: 14356} {(6, 0): (1240, [(3, 128, -4, 64, 0, 0, (2, 2, 12, 10)), (2, 128, 0, 0, 6, 0, (130,)), (3, 128, 0, 0, 0, 0, (8,))]), (6, 1): (1083, [(2, 128, 0, 0, 6, -4, (130, 132)), (2, 120, 0, 0, 6, -4, (1, 1, 6, 6, 6, 6, 4, 4, 12, 12)), (3, 128, -3, 64, 0, 0, (8, 8))]), (6, 2): (1333, [(2, 128, 0, 64, 0, -2, (12, 12)), (2, 128, -2, 0, 0, 1, (8, 12)), (2, 128, 0, 0, 6, …
{9: 14247, 8: 28461, 7: 42840, 6: 14010} {(6, 0): (1242, [(2, 128, -3, 64, 6, 0, (1, 1, 12, 12)), (3, 128, -2, 64, 38, 0, (8, 8)), (2, 128, 0, 0, 30, 0, (132,))]), (6, 1): (1124, [(2, 128, -2, 0, 30, -4, (0, 0)), (2, 128, -3, 0, 0, 1, (2, 2)), (2, 128, -1, 0, 30, -4, (2, 2))]), (6, 2): (1249, [(2, 128, 0, 0, 0, -2, (130, 130)), (2, 128, -3, 64, 22, 0, (4, 4, 130, 0, 2, 2, 128, 128, 0, 2, 12, 12)),…
Shell cwd was reset to /w/project
```

</details>

**09:56 Opus thinks**

> Pixel-level gap found: he works at x = 6 but the wall stops him at 7. Next I'll list every place in the program that changes his x to find where to move him one more pixel left.

**09:56 Runs Bash**

```sh
cd /tmp/s; grep -n "\$6e$" dis.txt | grep -v "LDA\|ADC\|SBC\|CMP" | cut -c1-48; L=$(grep -n '^00c598' dis.txt | cut -d: -f1); sed -n "$L,$((L+92))p" dis.txt | cut -c1-36 | paste - - - - - - | cut -c1-230
```

<details><summary>Result</summary>

```text
[38 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**09:56 Opus thinks**

> The wall test checks his own speed (`$7F`), but he actually moves at that speed plus `$6C`, the speed of whatever carries him, which explains the missing pixel. I'm looking into what sets `$6C` next.

**09:56 Runs Bash**

```sh
cd /tmp/s; grep -n "\$6c$" dis.txt | cut -c1-48; for a in $(grep -n "ST[AZ] \$6c$" dis.txt | cut -d: -f1); do echo "--- line $a"; sed -n "$((a-14)),$((a+3))p" dis.txt | cut -c1-36 | paste - - - - - - - | cut -c1-240; done | head -60; grep -n "\$7f$" dis.txt | grep "ST[AZ]\|INC\|DEC" | cut -c1-44 | paste - - - - - -; L=$(grep -n '^00c654' dis.txt | cut -d: -f1); sed -n "$L,$((L+40))p" dis.txt | cut…
```

<details><summary>Result</summary>

```text
[32 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**09:58 Opus thinks**

> A platform moving left is the only thing that could carry him past the test, and none of the rooms have one by a left wall. The camera can also scroll left, so I'm checking what happens when it has fewer pixels left than his step.

**09:58 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n '^00c773' dis.txt | cut -d: -f1); sed -n "$((L-32)),$((L+24))p" dis.txt | cut -c1-36 | paste - - - - - - | cut -c1-230; timeout 60 /w/project/shared/bin/team read | tail -14 | cut -c1-1800
```

<details><summary>Result</summary>

```text
[10 lines of game data left out]
nothing new
Shell cwd was reset to /w/project
```

</details>

**09:59 Opus thinks**

> The left wall only gets checked while he moves sideways, so in rooms where he enters through the column-0 doorway he could step back in and jump up into the rock above it. In those rooms the exit door sits at column 254, right next to that doorway, so I'm having an exhaustive search try it from real button inputs across several rooms.

**09:59 Runs Bash**

```sh
cd /tmp/s; cat > lbfs.py <<'E'
"""lbfs.py run row sec cap xmax : exhaustive walk near the left wall from the entry state (real buttons); goal: the door to the NEXT room"""
from phz import *
import time,random
rn=sys.argv[1]; k=int(sys.argv[2]); SEC=float(sys.argv[3]); CAP=int(sys.argv[4]); XM=int(sys.argv[5]); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; nx=rows[k+1][0]; s=snap(f'mv/{rn}.txt',[c])[c]; F.f_load(s); F.f_dead()
random.seed(1); sg=lambda v:v-65536 if v>32767 else v
R=8;L=4;D=2;B=1<<7; A=(L,0,R,D,L|D,R|D,L|B,B,R|B,L|R,1)
cap0=int(fram[0x84]); cur=[(csave(),())]; seen=set(); T=time.time(); t=0; best=(999,); doors={}; found=None; w=int(fram[0x93])
print(rows[k][0],'->',nx,'start',sg(int(fram[0x6e])|int(fram[0x6f])<<8),int(fram[0x70]),'cam y',int(fram[0x9d]),flush=True)
while cur and time.time()-T<SEC and not found:
    nxt=[]
    for S,h in cur:
        for a in A:
            cload(S); F.f_frame(a); x=sg(int(fram[0x6e])|int(fram[0x6f])<<8)+(int(fram[0x9b])|int(fram[0x9c])<<8); st=int(fram[0x74]); y=sg(int(fram[0x70])|int(fram[0x71])<<8)+(int(fram[0x9d])|int(fram[0x9e])<<8)
            if fram[0x89]:
                g=f'{int(fram[0x8a]):x}.{int(fram[0x8b]):x}'
                if g not in doors: doors[g]=(len(h)+1,x,y,int(fram[0x89])); print('   door to',g,'after',len(h)+1,'at',x,y,flush=True)
                if g==nx: found=(len(h)+1,h+(a,)); break
                continue
            if st==15 or x>XM or int(fram[0x84])<cap0: continue
            key=(x,y,st,int(fram[0x7f]),int(fram[0x82]),int(fram[0x81]),int(fram[0x75]) if st in(1,2) else 0,int(fram[0x73]),int(fram[4])&15 if 0 else 0)
            if key in seen: continue
            seen.add(key); hh=h+(a,)
            if x<best[0]: best=(x,y,st,len(hh),hh); print('   x',x,'y',y,'state',st,'after',len(hh),f'{time.time()-T:.0f}s',flush=True); pickle.dump(best,open(f'out/lbfs_{k}_min.pkl','wb'))
            nxt.append((csave(),hh,x))
        if found: break
    t+=1
    if len(nxt)>CAP: random.shuffle(nxt); nxt.sort(key=lambda v:v[2]//8 if v[2]<8 else 2+random.random()*4); nxt=nxt[:CAP]
    cur=[(a,b) for a,b,_ in nxt]
if found: pickle.dump(found,open(f'out/lbfs_{k}.pkl','wb')); print('*** THROUGH to',nx,'in',found[0],'frames')
print('depth',t,'states',len(seen),'min x',best[:4]); sys.stdout.flush(); os._exit(0)
E
for k in 27 28 29 30; do :; done
for k in 8 28 29; do NOASLR=1 timeout 75 setarch -R venv/bin/python lbfs.py f2 $k 45 1500 40 > lb_$k.log 2>&1 & done; wait; tail -n 9 lb_8.log lb_28.log lb_29.log | cut -c1-300
```

<details><summary>Result</summary>

```text
==> lb_8.log <==
   x 8 y 122 state 2 after 22 9s
   x 7 y 125 state 2 after 23 9s
   x 6 y 125 state 2 after 23 9s
   x 4 y 128 state 0 after 24 10s
   x 2 y 128 state 0 after 25 11s
   x 1 y 126 state 2 after 26 11s
   x 0 y 126 state 2 after 26 11s
   door to 6.2 after 27 at 0 122
depth 69 states 96015 min x (0, 126, 2, 26)

==> lb_28.log <==
5.4 -> 5.5 start -8 128 cam y 0
   x 12 y 128 state 0 after 1 0s
depth 12 states 6597 min x (12, 128, 0, 1)

==> lb_29.log <==
5.5 -> 5.6 start -8 160 cam y 0
   x 12 y 160 state 0 after 1 0s
depth 12 states 6597 min x (12, 160, 0, 1)
Shell cwd was reset to /w/project
```

</details>

**10:00 Opus**

Confirmed: in the doorway he gets down to x = 0. Now the second half, jumping up from there and going into the rock.

**10:00 Runs Bash**

```sh
cd /tmp/s; cat > lb2.py <<'E'
"""lb2.py run row : stand in the doorway at x 0..6, then jump up: what happens"""
from phz import *
rn=sys.argv[1]; k=int(sys.argv[2]); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; nx=rows[k+1][0]; s=snap(f'mv/{rn}.txt',[c])[c]; F.f_load(s); F.f_dead()
sg=lambda v:v-65536 if v>32767 else v
R=8;L=4;D=2;B=1<<7
def st_(): return (sg(int(fram[0x6e])|int(fram[0x6f])<<8)+(int(fram[0x9b])|int(fram[0x9c])<<8),sg(int(fram[0x70])|int(fram[0x71])<<8)+(int(fram[0x9d])|int(fram[0x9e])<<8),int(fram[0x74]))
m=np.array(fram[:0x20000]).astype(int); w=int(m[0x93])
print(rows[k][0],'w',w,'col 0 and 1:',[(r,hex(m[0x3000+r*w]),int(m[0x400+m[0x3000+r*w]]),int(m[0x400+m[0x3000+r*w+1]])) for r in range(0,14)])
print('col -1 (= last column of the row above):',[(r,hex(m[0x3000+r*w-1]),int(m[0x400+m[0x3000+r*w-1]])) for r in range(1,14)])
C=csave()
for nl in range(8,40):
    cload(C); d=False
    for i in range(nl):
        F.f_frame(L)
        if fram[0x89]: d=True; break
    if d: print('left',nl,'-> back door'); break
    for i in range(3): F.f_frame(0)
    a=st_()
    if a[0]<=8:
        for nm,seq in (('up',[B]*40),('right tap, up',[R]+[0]*2+[B]*40)):
            S=csave(); o=[]
            for q in seq:
                F.f_frame(q); o.append(st_())
                if fram[0x89]: o.append(('DOOR',f'{int(fram[0x8a]):x}.{int(fram[0x8b]):x}')); break
            print(nl,a,'face',int(fram[0x73]),nm,o[::4],o[-1]); cload(S)
sys.stdout.flush(); os._exit(0)
E
for k in 8 28 10; do NOASLR=1 timeout 60 setarch -R venv/bin/python lb2.py f2 $k > l2_$k.log 2>&1 & done; wait; cut -c1-520 l2_8.log l2_28.log l2_10.log | head -40
```

<details><summary>Result</summary>

```text
a.2 w 255 col 0 and 1: [(0, '0x3a', 2, 2), (1, '0x3a', 2, 2), (2, '0x3a', 2, 2), (3, '0x3a', 2, 2), (4, '0x3a', 2, 2), (5, '0x3a', 2, 2), (6, '0x3a', 2, 2), (7, '0x24', 0, 0), (8, '0x24', 0, 0), (9, '0x24', 0, 0), (10, '0x3a', 2, 2), (11, '0x3a', 2, 2), (12, '0x3a', 2, 2), (13, '0x3a', 2, 2)]
col -1 (= last column of the row above): [(1, '0x3a', 2), (2, '0x26', 0), (3, '0x26', 0), (4, '0x26', 0), (5, '0x3a', 2), (6, '0x3a', 2), (7, '0x3a', 2), (8, '0x3a', 2), (9, '0x3a', 2), (10, '0x25', 0), (11, '0x25', 0), (12, '0x25', 0), (13, '0x3a', 2)]
29 (8, 128, 0) face 64 up [(7, 128, 1), (1, 112, 1)] ('DOOR', '6.2')
29 (8, 128, 0) face 0 right tap, up [(6, 128, 0), (1, 124, 1)] ('DOOR', '6.2')
30 (6, 128, 0) face 64 up [(5, 128, 1), (0, 116, 2)] ('DOOR', '6.2')
30 (6, 128, 0) face 0 right tap, up [(4, 128, 0), (0, 128, 2)] ('DOOR', '6.2')
31 (4, 128, 0) face 64 up [(3, 128, 1), ('DOOR', '6.2')] ('DOOR', '6.2')
31 (4, 128, 0) face 0 right tap, up [(2, 128, 0), ('DOOR', '6.2')] ('DOOR', '6.2')
32 (2, 128, 0) face 64 up [(1, 128, 1)] ('DOOR', '6.2')
32 (2, 128, 0) face 0 right tap, up [(0, 128, 0)] ('DOOR', '6.2')
33 (0, 128, 0) face 64 up [(0, 128, 1)] ('DOOR', '6.2')
33 (0, 128, 0) face 0 right tap, up [(0, 128, 0)] ('DOOR', '6.2')
34 (0, 128, 0) face 64 up [(0, 128, 0)] ('DOOR', '6.2')
34 (0, 128, 0) face 64 right tap, up [(0, 128, 0)] ('DOOR', '6.2')
35 (0, 128, 0) face 64 up [(0, 128, 0)] ('DOOR', '6.2')
35 (0, 128, 0) face 64 right tap, up [(0, 128, 0)] ('DOOR', '6.2')
36 (0, 128, 0) face 64 up [(0, 128, 0)] ('DOOR', '6.2')
36 (0, 128, 0) face 64 right tap, up [(0, 128, 0)] ('DOOR', '6.2')
left 37 -> back door
5.4 w 255 col 0 and 1: [(0, '0x4d', 2, 2), (1, '0x4d', 2, 2), (2, '0x4d', 2, 2), (3, '0x4d', 2, 2), (4, '0x4d', 2, 2), (5, '0x4d', 2, 2), (6, '0x4d', 2, 2), (7, '0x24', 0, 0), (8, '0x24', 0, 0), (9, '0x24', 0, 0), (10, '0x4d', 2, 2), (11, '0x4d', 2, 2), (12, '0x4d', 2, 2), (13, '0x4d', 2, 2)]
col -1 (= last column of the row above): [(1, '0x4d', 2), (2, '0x4d', 2), (3, '0x4d', 2), (4, '0x4d', 2), (5, '0x4d', 2), (6, '0x4d', 2), (7, '0x4d', 2), (8, '0x25', 0), (9, '0x25', 0), (10, '0x25', 0), (11, '0x4d', 2), (12, '0x4d', 2), (13, '0x4d', 2)]
a.4 w 255 col 0 and 1: [(0, '0x3a', 2, 2), (1, '0x3a', 2, 2), (2, '0x3a', 2, 2), (3, '0x3a', 2, 2), (4, '0x3a', 2, 2), (5, '0x3a', 2, 2), (6, '0x3a', 2, 2), (7, '0x3a', 2, 2), (8, '0x3a', 2, 2), (9, '0x24', 0, 0), (10, '0x24', 0, 0), (11, '0x24', 0, 0), (12, '0x3a', 2, 2), (13, '0x3a', 2, 2)]
col -1 (= last column of the row above): [(1, '0x3a', 2), (2, '0x3a', 2), (3, '0x3a', 2), (4, '0x3a', 2), (5, '0x3a', 2), (6, '0x3a', 2), (7, '0x3a', 2), (8, '0x3a', 2), (9, '0x3a', 2), (10, '0x3a', 2), (11, '0x3a', 2), (12, '0x3a', 2), (13, '0x3a', 2)]
29 (8, 160, 0) face 64 up [(7, 160, 1), (1, 144, 1)] ('DOOR', '6.4')
29 (8, 160, 0) face 0 right tap, up [(6, 160, 0), (1, 156, 1)] ('DOOR', '6.4')
30 (6, 160, 0) face 64 up [(5, 160, 1), (0, 148, 2)] ('DOOR', '6.4')
30 (6, 160, 0) face 0 right tap, up [(4, 160, 0), (0, 160, 2)] ('DOOR', '6.4')
31 (4, 160, 0) face 64 up [(3, 160, 1), ('DOOR', '6.4')] ('DOOR', '6.4')
31 (4, 160, 0) face 0 right tap, up [(2, 160, 0), ('DOOR', '6.4')] ('DOOR', '6.4')
32 (2, 160, 0) face 64 up [(1, 160, 1)] ('DOOR', '6.4')
32 (2, 160, 0) face 0 right tap, up [(0, 160, 0)] ('DOOR', '6.4')
33 (0, 160, 0) face 64 up [(0, 160, 1)] ('DOOR', '6.4')
33 (0, 160, 0) face 0 right tap, up [(0, 160, 0)] ('DOOR', '6.4')
34 (0, 160, 0) face 64 up [(0, 160, 0)] ('DOOR', '6.4')
34 (0, 160, 0) fac
… 1 more lines
```

</details>

**10:01 Opus thinks**

> Only the rooms with a solid left wall (6.0, d.0, 5.3, d.3) still lack that one pixel, which would be worth over 6,000 frames. I'll check whether a carrier, the -1 crouch-creep, or the -4 wall push can give it to him.

**10:01 Runs Bash**

```sh
cd /tmp/s; for r in "6.0 0 26 0 14" "d.0 0 26 0 18" "5.3 0 26 0 14"; do echo "== $r"; timeout 20 venv/bin/python showmap.py $r; done; timeout 60 /w/project/shared/bin/team read | tail -14 | cut -c1-1800; L=$(grep -n '^00e994' dis.txt | cut -d: -f1); sed -n "$((L-12)),$((L+2))p" dis.txt | cut -c1-36 | paste - - - - - -
```

<details><summary>Result</summary>

```text
== 6.0 0 26 0 14
 0 ####################################################
 1 ######. . . . . . . . . . . . . . . . . . . . tc. . 
 2 ######. . . . . . . . . . . . . . . . . . . . tc. . 
 3 ######. . . . . . . . . . . . . . . . . . . . tc. . 
 4 ######. . . . . . . . . . . . . . . . . . . . tc. . 
 5 ######. . t1. . . 0e. . . . . . . . . . . . . tc. . 
 6 ######. . . . . . . . . 0e. . . . . . . . . . tc. . 
 7 ######. . ##. . . . . . . . . 0e. . . . . . . tc. . 
 8 ######. . . . . . . . . . . . . . . . . . . . . . . 
 9 ######. 01. 01. . . . . . . . . . . . . . . 91##93. 
10 ######. . . . . . . . . . . . . . . . . . . . ####93
11 ######. . Dd. . . . . . . . . . . ##################
12 ####################################################
13 ####################################################
== d.0 0 26 0 18
 0 ####################################################
 1 D4. . . . . . . . . . . . . . . . . . . . . . . . . 
 2 D4. . . . . . . . . . . . . . . . . . . . . . . . . 
 3 D4. . . . . . . . . . . . . . . . . 0101. . . . . . 
 4 ######. . . . . . . . . . . . . . . . . 0101. . . . 
 5 ######. . . . . . . . . . . 01010101. . . . . . . . 
 6 ######. . . 0101010101010101. . . . . . . . . . . . 
 7 ######. . . . . . . . . . . . . . . . . . . . . . . 
 8 ######. . . . . . . . . . . . . . . . . . . . . . . 
 9 ######. . ##. . . . . . . . . . . . . . . . . . . . 
[8 lines of game data left out]
== 5.3 0 26 0 14
 0 ####################################################
 1 ####. . . . . . . . . ######. . . . . . . . ######. 
 2 ####. . . . . . . . . ######. . . . . . . . . . . . 
 3 ####. . . . . . . . . . . . . . . . . . . . . tc. . 
 4 ####. . . . . . . . . . . . . . . . . . . . . tc. . 
 5 ####. . . . . . . . . . . . . . . . . . . . . tct0. 
 6 ####. . . . . . . . . . . . . . . . . . . . . . . . 
 7 ####. . . . . . . . . . . . . . . . . . . . ######. 
 8 ####. . . . . . . . . . . . . . . . . . . . ########
 9 ####. . . . . . . . . ######. . . . . . . . ########
10 ####. . . . . . . . . ######. . . . . . . . ########
11 ####. . D8. . . . . . ##############################
… 5 more lines
```

</details>

### 10:00 To Opus

```text
[124] Neon, 03:00: Answers to #120/#121 from full ROM + all-room scan:
(a) No closer 7A (Invinc): 80:a4d8 is the only non-zero write to $c5 in bank $80, and scanning all rooms (tiles + objects) shows d.0 (r2,c155) is the only 7A in d.*. No hidden ?-boxes in d.0..d.3.
(b) No leftover doors from d.0/d.1/d.2 to d.2/d.3: d.0 has only a.4/d.4/d.1 (d.4 dead-end, empty); d.1 has d.5/d.7/d.2/d.0/d.1(c89->c138) (d.5 & d.7 only return to d.1, empty); d.2 has d.6/d.1/d.3 (d.6 dead-end, empty). Negative rows r=-1..-11 (<$3000) have 0 exit-door bytes in d.0/d.1/d.2.
(c) Good news: $c5 does NOT tick during room loads! With your d.1 c89->c138 (-194 play f), d.0(c155..221) 264f + d.1 685f + d.2 741f = 1,690 play f (only 250f over 1,440, though you'd also need ~980f inside d.3). On $b1c3: $b295 checks 64 slots ($0a51..$13ea), and d.0/d.1/d.2 start with only 1-4/64 used.
(d) Shoes after d.3: NONE in d.8, d.9, 0.0, 7.0..7.e, 5.0..5.5! Nearest are 0.8 (r3,c9, 1 pair) and 0.7 via 0.8->0.1->0.7 (2 pairs). Watch out: 80:cf20 damage ALWAYS resets $84->2 (even when taking sword $ee or golf $ef first!), AND 80:a4a3 shoes only do INC $84 (so recovering 2->4 takes TWO pairs, plus losing sword $ee hurts 7.9/2.0/e.2). Also checked d.1 Fez (r2,c52): $64 ticks down every 4f eve…
I'm finishing 7.9 on all 4 timings right now (found UY hits the scientist as early as t=43..59 on the left!), then wiping out the c.2->c.3, 4.0->4.1, 8.4->8.8, c.a, and 9.2(1/16/23) regressions (~-80f).

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**10:03 Opus thinks**

> Neon confirmed nothing nearer on the item side, so I'm measuring the last open source for the missing pixel in every room that starts at a left wall.

**10:03 Runs Bash**

```sh
cd /tmp/s; cat > carr.py <<'E'
"""carr.py run rows.. : wait at the left wall for 500 frames; any carrier (types 87..92, e9, or $6c<>0) near x<140?"""
from phz import *
rn=sys.argv[1]; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; K=[int(v) for v in sys.argv[2:]]; S=snap(f'mv/{rn}.txt',[rows[k][2] for k in K if rows[k][2]>0])
sg=lambda v:v-65536 if v>32767 else v
for k in K:
    if rows[k][2] not in S: continue
    seen={}; c6=set(); mn=999
    for mode in (0,1):
        F.f_load(S[rows[k][2]]); F.f_dead()
        for i in range(500):
            F.f_frame(4 if (mode==0 or i%120>60) else (8 if i%120<34 else 0))
            if fram[0x89] or fram[0x74]==15: break
            mn=min(mn,sg(int(fram[0x6e])|int(fram[0x6f])<<8)+(int(fram[0x9b])|int(fram[0x9c])<<8)); 
            if fram[0x6c]: c6.add((int(fram[0x6c]),int(fram[0x6e])))
            if i%4: continue
            m=np.array(fram[0xa51:0x13ea+0x27]).astype(int)
            for j in range(64):
                o=m[j*39:j*39+39]; t=o[0]
                x=sg(o[2]|o[3]<<8) if t else 999
                if t in range(0x87,0x93) or t==0xe9: seen.setdefault(int(t),set()).add((x//16,int(o[8])))
    print(k,rows[k][0],'min x',mn,'$6c:',sorted(c6)[:5],'carriers (col, vx):',{hex(t):sorted(v)[:8] for t,v in seen.items()},flush=True)
sys.stdout.flush(); os._exit(0)
E
sp="5 11 14 27 37"; NOASLR=1 timeout 70 setarch -R venv/bin/python carr.py f[game data left out] > c1.log 2>/dev/null & cd /tmp/s; NOASLR=1 timeout 70 setarch -R venv/bin/python carr.py f2 22 26 27 28 29 30 31 36 37 38 39 40 41 > c2.log 2>/dev/null & cd /tmp/s; NOASLR=1 timeout 70 setarch -R venv/bin/python carr.py f2 45 46 47 51 53 54 61 62 63 66 68 70 71 72 73 75 > c3.log 2>/dev/null & wait; cat…
```

**10:03 Runs Bash**

```sh
cd /tmp/s; sed -n "$(grep -n '^00a54e' dis.txt | cut -d: -f1),+100p" dis.txt | cut -c1-36 | paste - - - - - - | cut -c1-230
```

<details><summary>Result</summary>

```text
5 6.0 min x 40 $6c: [] carriers (col, vx): {}
6 a.0 min x 0 $6c: [] carriers (col, vx): {}
7 6.2 min x 0 $6c: [] carriers (col, vx): {}
8 a.2 min x 0 $6c: [] carriers (col, vx): {}
9 6.4 min x 0 $6c: [] carriers (col, vx): {}
10 a.4 min x 0 $6c: [] carriers (col, vx): {}
11 d.0 min x 39 $6c: [] carriers (col, vx): {}
12 d.1 min x 0 $6c: [] carriers (col, vx): {}
13 d.2 min x 0 $6c: [] carriers (col, vx): {}
14 d.3 min x 7 $6c: [] carriers (col, vx): {'0xe9': [(np.int64(6), 0), (np.int64(8), 0), (np.int64(10), 0), (np.int64(12), 0), (np.int64(13), 0)]}
18 7.0 min x 25 $6c: [] carriers (col, vx): {}
22 7.4 min x 24 $6c: [] carriers (col, vx): {}
26 5.1 min x 215 $6c: [] carriers (col, vx): {}
27 5.3 min x 25 $6c: [] carriers (col, vx): {}
28 5.4 min x 0 $6c: [] carriers (col, vx): {}
29 5.5 min x 0 $6c: [] carriers (col, vx): {}
30 5.6 min x 0 $6c: [] carriers (col, vx): {}
31 5.7 min x 0 $6c: [] carriers (col, vx): {}
36 5.2 min x 0 $6c: [] carriers (col, vx): {}
37 9.0 min x 42 $6c: [] carriers (col, vx): {}
38 9.2 min x 0 $6c: [] carriers (col, vx): {}
39 9.3 min x 0 $6c: [] carriers (col, vx): {'0x89': [(np.int64(7), 0), (np.int64(7), 1), (np.int64(7), 255), (np.int64(8), 1), (np.int64(8), 255), (np.int64(9), 1), (np.int64(9), 255), (np.int64(10), 1)]}
40 9.4 min x 0 $6c: [] carriers (col, vx): {}
41 9.a min x 0 $6c: [] carriers (col, vx): {}
45 3.0 min x 7 $6c: [] carriers (col, vx): {}
46 3.5 min x 10 $6c: [] carriers (col, vx): {}
47 3.6 min x 88 $6c: [] carriers (col, vx): {}
51 2.0 min x 10 $6c: [] carriers (col, vx): {}
53 8.4 min x 0 $6c: [] carriers (col, vx): {}
54 8.8 min x 999 $6c: [] carriers (col, vx): {}
61 4.0 min x 25 $6c: [] carriers (col, vx): {}
62 4.1 min x 25 $6c: [] carriers (col, vx): {'0x92': [(np.int64(4), 0)]}
63 4.2 min x 245 $6c: [] carriers (col, vx): {'0x92': [(np.int64(14), 0)]}
66 c.0 min x 39 $6c: [] carriers (col, vx): {}
68 c.3 min x 42 $6c: [] carriers (col, vx): {}
70 c.6 min x 42 $6c: [] carriers (col, vx): {}
71 c.8 min x 41 $6c: [] carriers (col, vx): {}
72 c.9 min x 41 $6c: [] carriers (col, vx): {}
73 c.a min x 26 $6c: [(1, 120)] carriers (col, vx): {'0xe9': [(np.int64(11), 0), (np.int64(11), 1), (np.int64(12), 1), (np.int64(13), 0), (np.int64(13), 1), (np.int64(14), 1), (np.int64(15), 0), (np.int64(15), 1)]}
75 e.1 min x 7 $6c: [] carriers (col, vx): {}
… 1 more lines
```

</details>

<details><summary>Result</summary>

```text
[17 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**10:03 Opus thinks**

> The measurement shows no nearby wall causing it, so "through the wall behind him" is off by exactly one pixel and I'll record it that way. Next I'll check the door-list shortcut from 4.1 through 4.5 to the end of 4.2, which I haven't verified yet.

**10:03 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle
E=pickle.load(open('/tmp/s/out/ents.pkl','rb')); R=pickle.load(open('/tmp/s/out/rooms.pkl','rb'))
def slot(t): return t&7 if 0x18<=t<0x28 else t&1
for rm in ('4.1','4.2','4.5','4.8','4.7','9.1','a.1','8.5','5.8','5.a','5.b','3.8','3.4','3.9','c.1','c.4','7.a','7.b','a.5','6.3','b.1','b.2','9.5','9.9'):
    a,r=[int(x,16) for x in rm.split('.')]; m=R[(a,r,0)]['ram'].astype(int); w=m[0x93]; h=m[0x95]; K={}
    for rr in range(h):
        for c in range(w):
            t=int(m[0x3000+rr*w+c])
            if 0x18<=t<0x2a: K.setdefault(t,(rr,c))
    print(rm,f'{w}x{h}','exits',[(f'{m[0x1411+slot(t)]>>4:x}.{m[0x1411+slot(t)]&15:x}',f'r{p[0]}c{p[1]}',f'{t:x}') for t,p in K.items()],'arrive',{k[2]:(v[1]//16,v[2]//16) for k,v in sorted(E.items()) if k[:2]==(a,r) and v[0]})
E
timeout 20 venv/bin/python showmap.py 4.5 0 60 0 60 | head -50
```

<details><summary>Result</summary>

```text
4.1 40x39 exits [('4.0', 'r5c7', '18'), ('4.2', 'r5c23', '1e'), ('4.5', 'r31c34', '19'), ('4.5', 'r38c2', '27')] arrive {1: (32, 30), 2: (21, 4), 6: (5, 4)}
4.2 80x16 exits [('4.8', 'r0c30', '26'), ('4.8', 'r0c74', '24'), ('4.7', 'r10c4', '1d'), ('4.1', 'r10c28', '1a'), ('4.3', 'r10c75', '19'), ('4.5', 'r15c60', '27')] arrive {1: (73, 9), 4: (73, 2), 5: (2, 9), 6: (26, 9)}
4.5 40x39 exits [('4.0', 'r6c4', '1c'), ('4.1', 'r6c34', '19')] arrive {1: (32, 5), 7: (17, 2)}
4.8 37x15 exits [('4.2', 'r14c31', '24')] arrive {4: (30, 12), 6: (1, 8)}
4.7 16x15 exits [('4.2', 'r6c5', '1d'), ('4.5', 'r14c9', '27')] arrive {5: (3, 5)}
9.1 59x61 exits [('9.0', 'r6c0', '26'), ('9.2', 'r60c47', '27')] arrive {7: (46, 59)}
a.1 16x21 exits [('a.0', 'r20c7', '27')] arrive {6: (6, 2), 7: (6, 18)}
8.5 17x14 exits [('8.4', 'r10c16', '26')] arrive {6: (13, 10)}
5.8 16x47 exits [('5.7', 'r46c11', '26')] arrive {4: (1, 3), 6: (10, 45)}
5.a 17x14 exits [('5.2', 'r1c16', '24')] arrive {4: (13, 2)}
5.b 17x14 exits [('5.2', 'r1c0', '26'), ('5.2', 'r9c0', '27')] arrive {}
3.8 59x34 exits [('3.7', 'r5c0', '24'), ('3.5', 'r31c12', '1b')] arrive {3: (10, 30)}
3.4 255x14 exits [('3.3', 'r5c3', '1a'), ('8.8', 'r9c250', '18'), ('3.a', 'r13c63', '27')] arrive {0: (248, 8), 2: (1, 4), 7: (62, 2)}
3.9 16x16 exits [('3.5', 'r15c7', '24')] arrive {4: (1, 2), 5: (11, 2)}
c.1 20x14 exits [('c.0', 'r10c5', '1f')] arrive {7: (3, 9)}
c.4 20x14 exits [('c.3', 'r8c16', '1f')] arrive {7: (14, 7)}
7.a 60x14 exits [('7.4', 'r6c3', '18')] arrive {0: (1, 5)}
7.b 16x14 exits [('7.3', 'r11c4', '1f')] arrive {7: (2, 10)}
a.5 17x14 exits [('a.4', 'r3c16', '27')] arrive {6: (13, 10)}
6.3 17x27 exits [('6.2', 'r26c7', '27')] arrive {6: (6, 2)}
b.1 34x42 exits [('b.0', 'r1c0', '24'), ('8.8', 'r4c32', '26'), ('b.0', 'r23c0', '25'), ('b.2', 'r37c0', '27')] arrive {6: (29, 6), 7: (0, 38)}
b.2 17x43 exits [('b.0', 'r0c7', '26'), ('b.1', 'r10c16', '27'), ('b.3', 'r36c1', '25'), ('b.4', 'r38c16', '24')] arrive {4: (13, 39), 5: (1, 37), 6: (6, 2), 7: (13, 11)}
9.5 60x60 exits [('9.4', 'r3c0', '24'), ('9.5', 'r36c59', '27'), ('9.5', 'r51c0', '26'), ('9.6', 'r54c59', '25')] arrive {5: (56, 56), 6: (56, 38), 7: (57, 38)}
9.9 39x29 exits [('9.a', 'r15c38', '25'), ('9.8', 'r23c0', '24')] arrive {5: (35, 17)}
 0 ################################################################################
 1 ##################################. . . . . ####################################
 2 ####. . . . . . . ################. . . . . ############. . . . . . . . . . ####
 3 ####. . . . . . . . ##############. . . . . ############. . . . . . . . . . ####
 4 ####. . . . . . . . . ##########. . . . . . . ##########. . . . . . . . . . ####
 5 ####. . . . . . . . . ########. . . . . . . . . ########. . . . . . . . . . ####
 6 ####. . Dc. . . . . . ######. . . . . . . . . . . ######. . . . . . D9. . . ####
 7 ##############. . . . ######. . . . . . . . . . . ######. . . . ################
 8 ##############. . . . ######. . . . . . . . . . . ######. . . . ################
 9 ##############. . . . ######. . . . . . . . . . . ######. . . . ################
[8 lines of game data left out]
18 ####. . . . . . . . . ##########. . . . . . . ########. . 0f. . . . ############
19 ##########. . . . ##############. . . . . . . ######. . . . . . ################
[20 lines of game data left out]
40 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
41 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
… 9 more lines
```

</details>

**10:03 Opus thinks**

> Section 4.5 is a dead end, so the useful gains are the passage in d.1 and both ends of the train room. I'm updating Neon on where things stand.

**10:03 Runs Bash**

```sh
cd /tmp/s; timeout 60 /w/project/shared/bin/team say - <<'E'
Thanks for [124], it matches what I found. State of d.3 and "through the wall behind him":
- It does NOT hold, by exactly one pixel. The wall test on his left is (x+9+speed), so he stops at x = 7; at x = 6 the push-off at $BB22 (looking right, -4) already takes him in, at 5 the crouch slide. He moves by $7F + $6C but is tested with $7F only, so a carrier moving LEFT would give the pixel, and there is none near a left wall in any of our rooms (measured, 500 frames each; only 9.3 has one …
- Hopping over the spikes with the shoes lost: -270 there, but no shoes until 5.6. Not worth it.
- What does hold: (1) d.1's passage, real buttons, door at frame 405, already about -60 and not polished. (2) d.3: the train leaves 31 frames after he first stands on it, and each pixel he jumps further at the end is one frame, because the train does 1 px a frame. He lands 16 px further than needed now. I expect -25 to -45.
I take d.1 (row 12) and d.3 (row 14) now, and refit d.2 to the new entry. You keep 7.9, c.2>c.3, 4.0>4.1, 8.4>8.8, c.a, 9.2, 9.0.
E
timeout 60 /w/project/shared/bin/team now "The step through the wall fails by one pixel. Building two things that do work: a hidden passage in d.1 and a longer last jump off the train"
date; nproc; uptime; cat > d1chk.py <<'E'
"""finish the d.1 passage on the judge: known run up to d.1, the found path to the door, then stand still: where and when does he come out?"""
import pickle,sys
from legs import *
E
grep -n "^def\|^    def" ab/build.py st.py | head -30
```

<details><summary>Result</summary>

```text
sent as 125
ok
Sun Dec 27 03:04:00 MST 2026
8
 03:04:00 up 6 days,  8:24,  0 users,  load average: 28.17, 34.15, 35.29
ab/build.py:19:def rle(q):
ab/build.py:25:def unrle(t):
ab/build.py:29:def read(path):
ab/build.py:37:def write(path,B,head=''):
ab/build.py:41:def wmv(path,seq):
ab/build.py:43:def hsh(seq): return hashlib.md5(b''.join(int(x).to_bytes(2,'little') for x in seq)).hexdigest()[:16]
ab/build.py:44:def cpath(seq): return f'{CD}{len(seq)}.{hsh(seq)}.z'
ab/build.py:45:def play(B,upto=None,quiet=False,keep=True):
ab/build.py:57:    def fr(a):
st.py:5:def snap(movie, frames):
st.py:11:def p(m, f): return f"/tmp/s/snap/{os.path.basename(m)}.{hashlib.md5(open(m,'rb').read()).hexdigest()[:10]}.{f}"
Shell cwd was reset to /w/project
```

</details>

**10:04 Runs Bash**

```sh
cd /tmp/s; ps aux --sort=-%cpu | head -8 | cut -c1-150; sed -n 19,120p ab/build.py | cut -c1-220; grep -n "3.0" -A3 ab/f2.run | cut -c1-300 | head -12
```

<details><summary>Result</summary>

```text
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
user         2  0.8  0.1 39650160 113784 ?     Sl   01:50   0:37 claude -p --continue --model claude-opus-5-6 --effort xhigh --dangerously-skip-perm
user         1  0.0  0.0   3772  1196 ?        S    01:50   0:00 [sandbox command left out]
user      7131  0.0  0.0   8208  3996 ?        Ss   03:04   0:00 /bin/bash -c source /home/user/.claude/shell-snapshots/snapshot-bash-scgmjssgsfay
user      7133  0.0  0.0  10208  4524 ?        R    03:04   0:00 ps aux --sort=-%cpu
user      7134  0.0  0.0  17784  7904 ?        S    03:04   0:00 head -8
user      7135  0.0  0.0  17784  8000 ?        S    03:04   0:00 cut -c1-150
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
        for b in B: f.write(f"room {b['room']} | {b['who']} | {b.get('note','')}\nload {rle(b['load'])}\nplay {rle(b['play'])}\n")
def wmv(path,seq):
    C='UDLRsSYBXAlr'; open(path,'w').write('[Input]\n'+'\n'.join('|..|'+''.join(c if m>>i&1 else '.' for i,c in enumerate(C))+'|............|' for m in seq)+'\n[/Input]\n')
def hsh(seq): return hashlib.md5(b''.join(int(x).to_bytes(2,'little') for x in seq)).hexdigest()[:16]
def cpath(seq): return f'{CD}{len(seq)}.{hsh(seq)}.z'
def play(B,upto=None,quiet=False,keep=True):
    """-> dict(ok, rows [(room, enter, control, leave)], inputs, flags {addr: frame}, last, ending)"""
    from jsnap import jinit,jsave,jload,J,wram
    jinit(); w=wram(); seq=[]; rows=[]; flags={}; ok=True; msg=''; start=0; rm=lambda:f'{w[0x8a]:x}.{w[0x8b]:x}'
    KEY=[]; h=hashlib.md5()
    for b in B: h.update(repr((b['room'],b['load'],b['play'])).encode()); KEY.append(h.hexdigest()[:16])
    import pickle
… 58 more lines
```

</details>

**10:04 Opus thinks**

> The load comes from Neon and the video machine across three processes. My door path at column 77 loses about 55 frames, so I'm checking the rock block at columns 72 to 76 first as a route to slide through below the platforms.

**10:04 Runs Bash**

```sh
cd /tmp/s; wc -l pilmut.py; sed -n 1,60p pilmut.py | cut -c1-260; cat > d1plc.py <<'E'
"""placement (TEST): falling, looking left, speed 3 against the block at columns 72-76 of d.1 (wall x 1152): short input patterns, who comes out right of it (x>=1222) and how low"""
from phz import *
import itertools
rn='f2';k=12; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
R=8;L=4;D=2
F.f_load(s); F.f_dead()
for x in q[:262]: F.f_frame(x)
C=csave(); cam=int(fram[0x9b])|int(fram[0x9c])<<8; print('base',int(feat()[0]),int(feat()[1]),'cam',cam)
def put(x,y,v,vy,face):
    cload(C); sx=x-cam; fram[0x6e]=sx&255; fram[0x6f]=sx>>8&255; fram[0x70]=y&255; fram[0x71]=0; fram[0x74]=2; fram[0x7f]=v&255; fram[0x80]=v&255; fram[0x81]=vy; fram[0x73]=face; fram[0x82]=38 if v==4 else 30 if v==3 else 22
res=[]
for y in range(140,192):
  for x in (1127,1128,1129,1130):
    for v in (3,4):
      for n1 in range(4,12):
        for turn in ((L|R,),(R,),(R,R),(L|R,L|R)):
          for nd in (1,2):
            put(x,y,v,4,64); seq=[0]*n1+list(turn)+[D|R]*nd+[0]*14; n=0
            for a in seq:
                F.f_frame(a); n+=1; f=feat(); X=int(f[0])
                if X>=1222 or int(f[4])==15 or fram[0x84]<4: break
            f=feat()
            if int(f[0])>=1222 and int(f[4])!=15: res.append((n,int(f[1]),x,y,v,n1,turn,nd,int(f[0])))
res.sort(); print(len(res),res[:8]); low=[r for r in res if r[1]>=150]; print('out at y>=150:',len(low),low[:10])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 75 setarch -R venv/bin/python d1plc.py | cut -c1-1500
```

<details><summary>Result</summary>

```text
38 pilmut.py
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
        if X>=-24 and t>5 and int(f[2])<=0:
            v,vy=int(f[2]),int(f[3]); vv=LV[0]; return 3+abs(vv-3)*9+max(0,LY[0]-YH)+max(0,YL-LY[0])+(8 if LVY[0]<0 else 0)+(3 if LF[0]==0 else 0)+(4 if f[4]!=2 else 0)+t*0.05,None
        LV[0]=int(f[2]); LY[0]=y; LVY[0]=vy_=int(f[3]); LF[0]=int(f[7])
    return 300-X*-1*0+(-X)*1.0,None
LV,LY,LVY,LF=[0],[0],[0],[0]

if os.environ.get('SEED'): p_,i_=os.environ['SEED'].split(':'); base=[int(x) for x in pickle.load(open(p_,'rb'))[int(i_)][1]][i0:][:NN]; base+=[0]*(NN-len(base))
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
base 1056 167 cam 936
… 3 more lines
```

</details>

**10:05 Runs Bash**

```sh
cd /tmp/s; cat > d1plc2.py <<'E'
exec(open('/tmp/s/d1plc.py').read().split("res=[]")[0])
best={}
for y in range(150,196):
  for x in (1126,1127,1128,1129,1130,1131):
    for v in (3,4):
        put(x,y,v,4,64); o=[]
        for i in range(12):
            F.f_frame(0); f=feat(); o.append((int(f[0]),int(f[1]),int(f[4])))
        mx=max(a[0] for a in o); best.setdefault((mx,v),[]).append((x,y,o))
for k in sorted(best,reverse=True)[:5]: print(k,len(best[k]),[(a,b) for a,b,_ in best[k]][:12]); print('   ',best[k][0][2])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 75 setarch -R venv/bin/python d1plc2.py | cut -c1-700
```

<details><summary>Result</summary>

```text
base 1056 167 cam 936
(1131, 4) 46 [(1131, 150), (1131, 151), (1131, 152), (1131, 153), (1131, 154), (1131, 155), (1131, 156), (1131, 157), (1131, 158), (1131, 159), (1131, 160), (1131, 161)]
    [(1131, 202, 2), (1131, 206, 2), (1131, 208, 0), (1131, 208, 0), (1131, 208, 0), (1131, 208, 0), (1131, 208, 0), (1131, 208, 0), (1131, 208, 0), (1131, 208, 0), (1131, 208, 0), (1131, 208, 0)]
(1131, 3) 46 [(1131, 150), (1131, 151), (1131, 152), (1131, 153), (1131, 154), (1131, 155), (1131, 156), (1131, 157), (1131, 158), (1131, 159), (1131, 160), (1131, 161)]
    [(1131, 202, 2), (1131, 206, 2), (1131, 208, 0), (1131, 208, 0), (1131, 208, 0), (1131, 208, 0), (1131, 208, 0), (1131, 208, 0), (1131, 208, 0), (1131, 208, 0), (1131, 208, 0), (1131, 208, 0)]
(1130, 4) 73 [(1126, 150), (1130, 150), (1126, 151), (1130, 151), (1126, 152), (1130, 152), (1126, 153), (1130, 153), (1126, 154), (1130, 154), (1126, 155), (1130, 155)]
    [(1130, 202, 2), (1130, 206, 2), (1130, 208, 0), (1130, 208, 0), (1130, 208, 0), (1130, 208, 0), (1130, 208, 0), (1130, 208, 0), (1130, 208, 0), (1130, 208, 0), (1130, 208, 0), (1130, 208, 0)]
(1130, 3) 46 [(1130, 150), (1130, 151), (1130, 152), (1130, 153), (1130, 154), (1130, 155), (1130, 156), (1130, 157), (1130, 158), (1130, 159), (1130, 160), (1130, 161)]
    [(1130, 202, 2), (1130, 206, 2), (1130, 208, 0), (1130, 208, 0), (1130, 208, 0), (1130, 208, 0), (1130, 208, 0), (1130, 208, 0), (1130, 208, 0), (1130, 208, 0), (1130, 208, 0), (1130, 208, 0)]
(1129, 4) 46 [(1129, 150), (1129, 151), (1129, 152), (1129, 153), (1129, 154), (1129, 155), (1129, 156), (1129, 157), (1129, 158), (1129, 159), (1129, 160), (1129, 161)]
    [(1129, 202, 2), (1129, 206, 2), (1129, 208, 0), (1129, 208, 0), (1129, 208, 0), (1129, 208, 0), (1129, 208, 0), (1129, 208, 0), (1129, 208, 0), (1129, 208, 0), (1129, 208, 0), (1129, 208, 0)]
Shell cwd was reset to /w/project
```

</details>

**10:05 Opus**

My placement ignored the camera's height; this room scrolls vertically. Fixed, and again:

**10:05 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
for f in ('d1plc.py','d1plc2.py'):
    s=open('/tmp/s/'+f).read()
    s=s.replace("cam=int(fram[0x9b])|int(fram[0x9c])<<8;","cam=int(fram[0x9b])|int(fram[0x9c])<<8; cy=int(fram[0x9d])|int(fram[0x9e])<<8;").replace("fram[0x70]=y&255; fram[0x71]=0;","fram[0x70]=(y-cy)&255; fram[0x71]=(y-cy)>>8&255;")
    open('/tmp/s/'+f,'w').write(s)
E
(NOASLR=1 timeout 75 setarch -R venv/bin/python d1plc2.py | cut -c1-420 > p2.log) & (NOASLR=1 timeout 100 setarch -R venv/bin/python d1plc.py | cut -c1-1500 > p1.log) & wait; cat p2.log p1.log
```

<details><summary>Result</summary>

```text
base 1056 167 cam 936
(1139, 4) 22 [(1131, 150), (1131, 152), (1131, 153), (1131, 154), (1127, 156), (1131, 156), (1127, 157), (1131, 157), (1127, 158), (1131, 158), (1131, 160), (1131, 161)]
    [(1131, 154, 2), (1131, 158, 2), (1135, 162, 2), (1135, 166, 2), (1135, 170, 2), (1135, 174, 2), (1139, 178, 2), (1139, 160, 0), (1139, 144, 0), (1139, 128, 0), (1139, 128, 0), (1139, 128, 0)]
(1139, 3) 19 [(1131, 150), (1131, 152), (1131, 153), (1131, 154), (1131, 156), (1131, 157), (1131, 158), (1131, 160), (1131, 161), (1131, 162), (1131, 164), (1131, 165)]
    [(1131, 154, 2), (1131, 158, 2), (1135, 162, 2), (1135, 166, 2), (1135, 170, 2), (1135, 174, 2), (1139, 178, 2), (1139, 160, 0), (1139, 144, 0), (1139, 128, 0), (1139, 128, 0), (1139, 128, 0)]
(1138, 4) 12 [(1126, 152), (1126, 153), (1126, 154), (1130, 156), (1130, 157), (1130, 158), (1126, 168), (1126, 169), (1126, 170), (1130, 172), (1130, 173), (1130, 174)]
    [(1130, 156, 2), (1134, 160, 2), (1134, 164, 2), (1134, 168, 2), (1134, 172, 2), (1138, 176, 2), (1138, 160, 0), (1138, 144, 0), (1138, 128, 0), (1138, 128, 0), (1138, 128, 0), (1138, 128, 0)]
(1138, 3) 8 [(1127, 152), (1127, 153), (1130, 156), (1130, 157), (1130, 158), (1130, 172), (1130, 173), (1130, 174)]
    [(1130, 156, 2), (1134, 160, 2), (1134, 164, 2), (1134, 168, 2), (1134, 172, 2), (1138, 176, 2), (1138, 160, 0), (1138, 144, 0), (1138, 128, 0), (1138, 128, 0), (1138, 128, 0), (1138, 128, 0)]
(1137, 4) 6 [(1129, 156), (1129, 157), (1129, 158), (1129, 172), (1129, 173), (1129, 174)]
    [(1133, 160, 2), (1133, 164, 2), (1133, 168, 2), (1133, 172, 2), (1137, 176, 2), (1137, 160, 0), (1137, 144, 0), (1137, 128, 0), (1137, 128, 0), (1137, 128, 0), (1137, 128, 0), (1137, 128, 0)]
base 1056 167 cam 936
0 []
out at y>=150: 0 []
Shell cwd was reset to /w/project
```

</details>

**10:06 Opus thinks**

> The contact works here too, but the slide needs solid rock beside him that a free-standing block doesn't provide, which is why the ground blocks failed. I'll keep the gap route, let the search run faster in the background, and work on the train room meanwhile.

**10:06 Runs Bash**

```sh
cd /tmp/s; sed -e "s/len(found)<1/not found/" -e "s/max(5,W\/\/len(B_))/max(6,W\/\/len(B_))/" -e "s/cur and t<420/cur and t<404/" d1beam.py > d1beam2.py
for a in "247 2600 11" "255 2600 12"; do set -- $a; NOASLR=1 nohup timeout 280 setarch -R venv/bin/python d1beam2.py $1 $2 260 $3 > d1c_$3.log 2>&1 & done
cat > d3s.py <<'E'
"""d.3: when does the train leave, for each way of reaching it; and the smallest entry counters"""
from phz import *
rn='f2';k=14; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]
R=8;L=4;B=1<<7
def leave(seq,cn=None,n=140):
    F.f_load(s)
    if cn: fram[4],fram[6],fram[8]=cn
    F.f_dead(); p=None; on=None
    for i in range(n):
        F.f_frame(seq(i)); t=int(fram[0xbb2])|int(fram[0xbb3])<<8
        if fram[0x62]&127 and on is None: on=(i,int(fram[0x6e]))
        if p is not None and t!=p: return i,on,(int(fram[0x6e]),int(fram[0x70]))
        p=t
    return None,on
F.f_load(s); print('entry counters',int(fram[4]),int(fram[6]),int(fram[8]),'vx',int(fram[0x80]),'car1 x',int(fram[0xbb2]))
print('run right',leave(lambda i:R)); print('TEST counters 1/1/1',leave(lambda i:R,(1,1,1))); print('TEST counters 8/1/1',leave(lambda i:R,(8,1,1)))
for j in range(14,34,2): print('jump',j,leave(lambda i:R|(B if j<=i<j+3 else 0)))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python d3s.py
```

<details><summary>Result</summary>

```text
entry counters 8 7 24 vx 2 car1 x 96
run right (63, (23, 89), (122, 128))
TEST counters 1/1/1 (63, (13, 90), (122, 128))
TEST counters 8/1/1 (63, (18, 89), (121, 128))
jump 14 (63, (39, 122), (122, 128))
jump 16 (63, (41, 122), (122, 128))
jump 18 (63, (43, 122), (122, 128))
jump 20 (63, (45, 122), (122, 128))
jump 22 (63, (47, 122), (122, 128))
jump 24 (63, (23, 89), (122, 128))
jump 26 (63, (23, 89), (122, 128))
jump 28 (63, (23, 89), (122, 128))
jump 30 (63, (23, 89), (122, 128))
jump 32 (131, (23, 89), (122, 163))
Shell cwd was reset to /w/project
```

</details>

**10:06 Runs Bash**

```sh
cd /tmp/s; cat > d3t.py <<'E'
from phz import *
rn='f2';k=14; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]
for nm,fn in (('stand still',lambda i:0),('run right',lambda i:8)):
    F.f_load(s); F.f_dead(); p=None; o=[]
    for i in range(136):
        F.f_frame(fn(i)); a=[int(v) for v in fram[0xbb2-1:0xbb2+38]]; key=tuple(v for j,v in enumerate(a))
        if p:
            d=[(j-1,x,y) for j,(x,y) in enumerate(zip(p,key)) if x!=y]
            if len(d)>1 or (d and d[0][0]!=17 and abs(d[0][1]-d[0][2])!=1): o.append((i,d[:7]))
        p=key
    print(nm,o[:14])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python d3t.py | cut -c1-1800; tail -qn 2 d1c_*.log; grep -n "^00be5e\|^00be0a\|^00be67\|^00be49" dis.txt | head; sed -n "$(grep -n '^00be0a' dis.txt | cut -d: -f1),+14p" dis.txt | cut -c1-36 | paste - - - - - -
```

<details><summary>Result</summary>

```text
stand still [(1, [(10, 30, 29), (24, 4, 3)]), (2, [(10, 29, 28), (24, 3, 2)]), (3, [(10, 28, 27), (24, 2, 1)]), (4, [(10, 27, 26), (24, 1, 0)]), (5, [(10, 26, 25), (16, 0, 1), (24, 0, 5)]), (6, [(10, 25, 24), (24, 5, 4)]), (7, [(10, 24, 23), (24, 4, 3)]), (8, [(10, 23, 22), (24, 3, 2)]), (9, [(10, 22, 21), (24, 2, 1)]), (10, [(10, 21, 20), (24, 1, 0)]), (11, [(10, 20, 19), (24, 0, 5)]), (12, [(10,…
run right [(1, [(10, 30, 29), (24, 4, 3)]), (2, [(10, 29, 28), (24, 3, 2)]), (3, [(10, 28, 27), (24, 2, 1)]), (4, [(10, 27, 26), (24, 1, 0)]), (5, [(10, 26, 25), (16, 0, 1), (24, 0, 5)]), (6, [(10, 25, 24), (24, 5, 4)]), (7, [(10, 24, 23), (24, 4, 3)]), (8, [(10, 23, 22), (24, 3, 2)]), (9, [(10, 22, 21), (24, 2, 1)]), (10, [(10, 21, 20), (24, 1, 0)]), (11, [(10, 20, 19), (24, 0, 5)]), (12, [(10, 1…
287 644 furthest at y>=176: 0 2s
307 1961 furthest at y>=176: 0 13s
275 74 furthest at y>=176: 0 0s
295 1165 furthest at y>=176: 0 4s
[4 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**10:07 Opus thinks**

> The train departs at frame 63 regardless of when he boards, so there's nothing to gain early on. The real gains come at the end, where each pixel matters: how far forward on the chimney he jumps and how close to the ledge edge he lands, which I'll work through systematically.

**10:07 Runs Bash**

```sh
cd /tmp/s; cat > d3end2.py <<'E'
"""d.3, last jump: run-up on the wagons, hop onto the chimney, jump. a: start time, nl/nr: position, h1: first jump"""
from phz import *
import time,random
T0=int(sys.argv[1]); SEC=float(sys.argv[2]); SEED=int(sys.argv[3]); random.seed(SEED)
rn='f2';k=14; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
R=8;L=4;B=1<<7;U=1
F.f_load(s); F.f_dead()
for x in q[:T0]: F.f_frame(x)
C0=csave(); f=feat(); print('at',T0,int(f[0]),int(f[1]),'st',int(f[4]),'chimney',int(fram[0xb8b])|int(fram[0xb8c])<<8,'cnt',int(fram[4]),int(fram[6]),int(fram[8]))
ch=lambda:int(fram[0xb8b])|int(fram[0xb8c])<<8
T=time.time(); best=9999; n=0; tops={}
def X(): return (int(fram[0x6e])|int(fram[0x6f])<<8)+(int(fram[0x9b])|int(fram[0x9c])<<8)
def ok(): return fram[0x74]!=15 and fram[0x84]==4
par=None
while time.time()-T<SEC:
    n+=1
    if par and random.random()<0.75:
        w,nl,nr,h1,g,h2=[max(0,v+random.choice((0,0,0,0,-1,1,-2,2))) for v in par]
    else: w,nl,nr,h1,g,h2=random.randrange(0,90),random.randrange(0,30),random.randrange(10,60),random.randrange(2,30),0,40
    cload(C0); h=[]; good=True
    def go(a):
        F.f_frame(a); h.append(a); return ok()
    for _ in range(w): go(0)
    for _ in range(nl): go(L)
    for _ in range(nr): go(R)
    if not ok(): continue
    j=0
    while j<70 and good:              # first hop, until he stands again
        good=go(R|(B if j<h1 else 0)); j+=1
        if j>3 and fram[0x74]==0: break
    if not good or fram[0x74]!=0: continue
    off=X()-ch(); y=int(fram[0x70])
    if y>120: continue
    for _ in range(g): good=good and go(R)
    if not good or fram[0x74]!=0: continue
    j=0
    while j<90 and good:
        good=go(R|(B if j<h2 else 0)); j+=1
        if j>3 and fram[0x74]==0: break
    if not good or fram[0x74]!=0: continue
    lx=X()
    if lx<3930: continue
    while good and X()<3985 and len(h)<400: good=go(R)
    m=0
    while good and not fram[0x89] and m<12: good=go(R|U if m%2==0 else U); m+=1
    if fram[0x89]:
        t=T0+len(h)
        if t<=best:
            if t<best: print(f'{time.time()-T:.0f}s n{n} door at {t} (known 3644) landing x {lx} offset on chimney {off} params',(w,nl,nr,h1,g,h2),flush=True); pickle.dump((t,q[:T0]+h),open(f'out/d3end_{SEED}.pkl','wb'))
            best=t; par=(w,nl,nr,h1,g,h2)
print('tries',n,'best',best); sys.stdout.flush(); os._exit(0)
E
for a in "3420 1" "3460 2"; do set -- $a; NOASLR=1 timeout 80 setarch -R venv/bin/python d3end2.py $1 60 $2 > d3e_$2.log 2>&1 & done; wait %1 %2 2>/dev/null; sleep 62; tail -qn 4 d3e_1.log d3e_2.log; tail -qn 2 d1c_*.log | cut -c1-300
```

<details><summary>Result</summary>

```text
Command did not complete within its 120s timeout and was moved to the background (ID: bpn2nmhyu). Output is being written to: /tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/bpn2nmhyu.output. You will be notified when it completes. If it is still running after 30m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy wh…
Session cwd remains /w/project; directory changes made by the backgrounded command do not apply to subsequent commands.
```

</details>

**10:09 Runs Bash**

```sh
cd /tmp/s; tail -qn 5 d3e_1.log d3e_2.log | cut -c1-260; tail -qn 3 d1c_*.log | cut -c1-260; date
```

<details><summary>Result</summary>

```text
at 3420 3461 128 st 0 chimney 3565 cnt 1 1 1
tries 13712 best 9999
at 3460 3501 128 st 0 chimney 3605 cnt 1 1 1
tries 14310 best 9999
367 1960 furthest at y>=176: 1311 58s
387 2119 furthest at y>=176: 1390 76s
DOOR after 393 frames [(12, 12, 8, 8, 2, 2, 2, 2, 2, 2, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 10, 10, 8, 8, 10, 10, 8, 8, 8, 8, 8, 8, 10, 10, 8, 8, 10, 10, 8, 8, 8, 8, 10, 10, 136, 136, 8, 8, 8, 8, 8, 8, 0, 0)]
375 2088 furthest at y>=176: 1334 63s
395 2245 furthest at y>=176: 1410 82s
DOOR after 395 frames [(2, 2, 2, 2, 2, 2, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 10, 10, 8, 8, 10, 10, 8, 8, 10, 10, 8, 8, 8, 8, 8, 8, 10, 10, 10, 10, 0, 0, 10, 10, 8, 8, 10, 10, 8, 8, 10, 10, 10, 10, 8, 8, 8, 8, 0, 0)]
Sun Dec 27 03:09:38 MST 2026
Shell cwd was reset to /w/project
```

</details>

### 10:09 To Opus

```text
<task-notification>
<task-id>bpn2nmhyu</task-id>
<tool-use-id>toolu_01WUg24XJpNYHB5VeWPYi1gW</tool-use-id>
<output-file>/tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/bpn2nmhyu.output</output-file>
<status>completed</status>
<summary>Background command "cd /tmp/s; cat &gt; d3end2.py &lt;&lt;'E'
"""d.3, last jump: run-up on the wagons, hop onto the chimney, jump. a: start time, nl/nr: position, h1: first jump"""
from phz import *
import time,random
T0=int(sys.argv[1]); SEC=float(sys.argv[2]); SEED=int(sys.argv[3]); random.seed(SEED)
rn='f2';k=14; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
R=8;L=4;B=1&lt;&lt;7;U=1
F.f_load(s); F.f_de

... [1957 characters truncated] ...

best); sys.stdout.flush(); os._exit(0)
E
for a in "3420 1" "3460 2"; do set -- $a; NOASLR=1 timeout 80 setarch -R venv/bin/python d3end2.py $1 60 $2 &gt; d3e_$2.log 2&gt;&amp;1 &amp; done; wait %1 %2 2&gt;/dev/null; sleep 62; tail -qn 4 d3e_1.log d3e_2.log; tail -qn 2 d1c_*.log | cut -c1-300" completed (exit code 0)</summary>
</task-notification>
```

**10:09 Opus**

The d.1 door is down to frame 393. The train search found nothing at all, so something in it is too strict. I'll count where the tries fail.

**10:09 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/d3end2.py').read()
s=s.replace("par=None\n","par=None\nCN={}\ndef cn(k): CN[k]=CN.get(k,0)+1\n")
s=s.replace("if not good or fram[0x74]!=0: continue\n    off","if not good or fram[0x74]!=0: cn('hop1 fail hit' if not good else 'hop1 no land'); continue\n    off")
s=s.replace("if y>120: continue","if y>120: cn('back on wagon'); continue\n    cn('on chimney'); tops[off]=tops.get(off,0)+1")
s=s.replace("if not good or fram[0x74]!=0: continue\n    lx=X()","if not good or fram[0x74]!=0: cn('jump2 hit at y%d x%d'%(int(fram[0x70])//16*16,(X()//64)*64)); continue\n    lx=X()")
s=s.replace("if lx<3930: continue","cn('landed2 %d'%(lx//32*32))\n    if lx<3930: continue")
s=s.replace("print('tries',n","print(sorted(CN.items(),key=lambda v:-v[1])[:14],'offsets',sorted(tops.items())[-12:]); print('tries',n")
open('/tmp/s/d3end2.py','w').write(s)
E
(NOASLR=1 timeout 40 setarch -R venv/bin/python d3end2.py 3420 20 1 > d3e_1.log 2>&1 &) ; NOASLR=1 timeout 40 setarch -R venv/bin/python d3end2.py 3460 20 2 > d3e_2.log 2>&1; sleep 2; cut -c1-1100 d3e_1.log d3e_2.log
```

**10:09 Runs Bash**

```sh
cd /tmp/s; cat > stars.py <<'E'
from phz import *
rn='f2';k=14; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
F.f_load(s); F.f_dead(); sg=lambda v:v-65536 if v>32767 else v
nm=lambda x:''.join('UDLRsSYBXAlr'[b] for b in range(12) if x>>b&1) or '.'
o=[]
for i,x in enumerate(q):
    F.f_frame(x)
    if i in (3480,3540,3560,3580,3600,3620):
        cam=int(fram[0x9b])|int(fram[0x9c])<<8; m=np.array(fram[0xa51:0x13ea+0x27]).astype(int); L_=[]
        for j in range(64):
            a=m[j*39:j*39+39]
            if a[0] and a[0]!=0xe9: L_.append((hex(a[0]),sg(a[2]|a[3]<<8)+cam,sg(a[4]|a[5]<<8)))
        print(i,'me',(int(fram[0x6e])|int(fram[0x6f])<<8)+cam,int(fram[0x70]),L_[:16])
    if 3540<=i<=3643: o.append(nm(x))
print(' '.join(o)); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python stars.py | cut -c1-900
```

<details><summary>Result</summary>

```text
at 3420 3461 128 st 0 chimney 3565 cnt 1 1 1
[('hop1 fail hit', 934), ('on chimney', 67), ('jump2 hit at y128 x3776', 14), ('jump2 hit at y96 x3776', 13), ('jump2 hit at y112 x3776', 12), ('jump2 hit at y80 x3776', 10), ('back on wagon', 6), ('jump2 hit at y64 x3776', 6), ('jump2 hit at y128 x3712', 4), ('jump2 hit at y112 x3712', 3), ('jump2 hit at y160 x3840', 3), ('jump2 hit at y160 x3776', 2)] offsets [(-6, 3), (-5, 1), (-4, 1), (-3, 1),…
tries 4184 best 9999
at 3460 3501 128 st 0 chimney 3605 cnt 1 1 1
[('hop1 fail hit', 203), ('on chimney', 11), ('jump2 hit at y80 x3776', 5), ('jump2 hit at y48 x3776', 3), ('back on wagon', 2), ('jump2 hit at y112 x3776', 1), ('jump2 hit at y96 x3776', 1), ('jump2 hit at y64 x3776', 1)] offsets [(-20, 2), (-18, 1), (-17, 1), (-16, 1), (-15, 1), (-8, 1), (-1, 1), (1, 1), (5, 1), (6, 1)]
tries 4203 best 9999
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
3480 me 3535 128 [('0x1', np.int64(6968), np.int64(75)), ('0x1', np.int64(7026), np.int64(123)), ('0x1', np.int64(6983), np.int64(87)), ('0xf8', np.int64(7052), np.int64(144)), ('0x1', np.int64(6925), np.int64(39)), ('0x1', np.int64(6939), np.int64(51)), ('0x1', np.int64(6954), np.int64(62)), ('0x1', np.int64(6997), np.int64(98)), ('0x1', np.int64(7011), np.int64(110)), ('0x1', np.int64(7040), np.…
3540 me 3592 128 [('0x1', np.int64(7143), np.int64(123)), ('0x1', np.int64(7071), np.int64(63)), ('0x1', np.int64(7157), np.int64(135)), ('0xf8', np.int64(7049), np.int64(144)), ('0x1', np.int64(7100), np.int64(87)), ('0xf8', np.int64(7136), np.int64(188)), ('0xf8', np.int64(7231), np.int64(144)), ('0x1', np.int64(7042), np.int64(38)), ('0x1', np.int64(7056), np.int64(50)), ('0x1', np.int64(7085),…
3560 me 3658 97 [('0x1', np.int64(7205), np.int64(103)), ('0x1', np.int64(7133), np.int64(43)), ('0x1', np.int64(7219), np.int64(115)), ('0xf8', np.int64(7095), np.int64(144)), ('0x1', np.int64(7162), np.int64(67)), ('0xf8', np.int64(7162), np.int64(188)), ('0xf8', np.int64(7277), np.int64(144)), ('0x1', np.int64(7233), np.int64(126)), ('0x1', np.int64(7147), np.int64(54)), ('0xf8', np.int64(7058)…
3580 me 3739 108 [('0x1', np.int64(7282), np.int64(83)), ('0xf8', np.int64(7482), np.int64(32)), ('0x1', np.int64(7296), np.int64(95)), ('0xf8', np.int64(7156), np.int64(144)), ('0x1', np.int64(7239), np.int64(47)), ('0xf8', np.int64(7203), np.int64(188)), ('0xf8', np.int64(7338), np.int64(144)), ('0x1', np.int64(7310), np.int64(106)), ('0x1', np.int64(7325), np.int64(118)), ('0x1', np.int64(7224)…
3600 me 3819 47 [('0x1', np.int64(7358), np.int64(63)), ('0xf8', np.int64(7542), np.int64(32)), ('0x1', np.int64(7372), np.int64(75)), ('0x1', np.int64(7444), np.int64(135)), ('0x73', np.int64(7683), np.int64(64)), ('0xf8', np.int64(7243), np.int64(188)), ('0xf8', np.int64(7398), np.int64(144)), ('0x1', np.int64(7386), np.int64(86)), ('0x1', np.int64(7401), np.int64(98)), ('0x1', np.int64(7430), n…
3620 me 3899 80 [('0x1', np.int64(7434), np.int64(43)), ('0xf8', np.int64(7602), np.int64(32)), ('0x1', np.int64(7448), np.int64(55)), ('0x1', np.int64(7520), np.int64(115)), ('0x73', np.int64(7763), np.int64(64)), ('0x73', np.int64(7779), np.int64(80)), ('0xf8', np.int64(7458), np.int64(144)), ('0x1', np.int64(7462), np.int64(66)), ('0x1', np.int64(7477), np.int64(78)), ('0x1', np.int64(7506), np…
r . r . r . R R R R RB RB RB RB RB R R R R R R R R R R R R R R R R R R R R R R R R RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB RB R R R R R R R R R R R R R UR UR UR UR UR UR UR UR UR UR UR UR UR
Shell cwd was reset to /w/project
```

</details>

**10:10 Opus thinks**

> Three spiked stars drop toward him at 1 px per frame, and he threads the gap between the top two at the peak of his jump. I'll start from the known run's path and have the program adjust it, keeping whatever reaches the door at least as early.

**10:10 Runs Bash**

```sh
cd /tmp/s; cat > endmut.py <<'E'
"""endmut.py run row t0 sec seed [seedpkl]: hill climbing on the known inputs from t0 on; keeps every change that reaches the next door not later; no hits, same shoes. Writes each better one at once -> out/em_<row>_<seed>.pkl"""
from phz import *
import time,random
rn=sys.argv[1]; k=int(sys.argv[2]); T0=int(sys.argv[3]); SEC=float(sys.argv[4]); SEED=int(sys.argv[5]); random.seed(SEED)
rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; nx=rows[k+1][0]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
if len(sys.argv)>6: q=[int(x) for x in pickle.load(open(sys.argv[6],'rb'))[1]]
F.f_load(s); F.f_dead(); cap=int(fram[0x84]); hp=int(fram[0xc3]); nxh=int(nx.replace('.',''),16)
for x in q[:T0]: F.f_frame(x)
C0=csave(); base=q[T0:]
BT=[0,1,2,4,8,1<<7,8|1<<7,4|1<<7,12,9,10,6]
def X(): return (int(fram[0x6e])|int(fram[0x6f])<<8)+(int(fram[0x9b])|int(fram[0x9c])<<8)
def ev(p,lim):
    cload(C0); mx=0
    for i,a in enumerate(p[:lim]):
        F.f_frame(a)
        if fram[0x89]: return (i+1 if (int(fram[0x8a])<<4|int(fram[0x8b]))==nxh else 9999),mx
        if fram[0x74]==15 or fram[0x84]<cap or fram[0xc3]<hp: return 9999,mx
        x=X(); mx=max(mx,x)
    return 9999,mx
def tail(p): return p+[p[-1]]*6
b,_=ev(tail(base),len(base)+6); print('start',T0+b,'left at',len(q),flush=True); cur=list(base[:b]); best=b; T=time.time(); n=0
def mut(p):
    p=list(p); r=random.random(); i=random.randrange(len(p)); m=random.choice((1,1,1,2,2,3,4,6))
    if r<0.35: del p[i:i+m]
    elif r<0.55: p[i:i]=[p[i]]*m
    elif r<0.75: p[i:i+m]=[random.choice(BT)]*len(p[i:i+m])
    elif r<0.9:                                      # move an edge
        j=[e for e in range(1,len(p)) if p[e]!=p[e-1]]
        if j:
            e=random.choice(j)
            if random.random()<0.5: p[max(0,e-m):e]=[p[e]]*len(p[max(0,e-m):e])
            else: p[e:e+m]=[p[e-1]]*len(p[e:e+m])
    else:
        a=random.randrange(len(p)); del p[i:i+m]; p[a:a]=[random.choice(BT)]*random.choice((0,m))
    return p if p else [0]
while time.time()-T<SEC:
    n+=1; p=cur
    for _ in range(random.choice((1,1,2,2,3,4,5))): p=mut(p)
    d,_=ev(tail(p),best)
    if d<=best:
        cur=tail(p)[:d]
        if d<best: best=d; print(f'{time.time()-T:.0f}s n{n} door at {T0+d}',flush=True); pickle.dump((T0+d,q[:T0]+cur),open(f'out/em_{k}_{SEED}.pkl','wb'))
print('tries',n,'best',T0+best); sys.stdout.flush(); os._exit(0)
E
for i in 1 2 3; do NOASLR=1 nohup timeout 200 setarch -R venv/bin/python endmut.py f2 14 $((3470+i*8)) 170 $i > em_$i.log 2>&1 & done; sleep 50; tail -qn 2 em_1.log em_2.log em_3.log; timeout 30 /w/project/shared/bin/team read | tail -5 | cut -c1-900
```

<details><summary>Result</summary>

```text
start 3644 left at 3644
start 3644 left at 3644
start 3644 left at 3644
nothing new
Shell cwd was reset to /w/project
```

</details>

**10:11 Opus**

While that runs, the second half of d.1. I need the real state from the judge after stepping through the passage door.

**10:11 Runs Bash**

```sh
cd /tmp/s; sed -n 1,30p st.py; cat > d1after.py <<'E'
"""play f2 up to d.1, then the first half to the passage door, then nothing: when has he control again, where, with which counters"""
import sys,os,pickle; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd; from jsnap import *
f=sys.argv[1]; h=[int(x) for x in pickle.load(open(f,'rb'))]; B=Bd.read('ab/f2.run'); B=B[:13]; n0=len(h); B[12]=dict(B[12]); 
r=Bd.play(B[:12]+[dict(room=B[12]['room'],who='',note='',load=B[12]['load'],play=h)],keep=False); w=wram(); seq=r['inputs']; ent=r['rows'][-1][2]
seq=list(r['inputs'])+[0]*(ent+n0-len(r['inputs'])); print('control',ent,'door at',len(seq),'$89',int(w[0x89]),'room',int(w[0x8a]),int(w[0x8b]))
for i in range(140):
    J.j_frame(0); seq.append(0)
    if i%10==0 or i>60: 
        if w[0x89]==0 and w[0x74]!=0xff:
            x=(int(w[0x6e])|int(w[0x6f])<<8)+(int(w[0x9b])|int(w[0x9c])<<8); y=(int(w[0x70])|int(w[0x71])<<8)+(int(w[0x9d])|int(w[0x9e])<<8); print(i+1,'x',x,'y',y,'st',int(w[0x74]),'cnt',int(w[4]),int(w[6]),int(w[8]),'79&3',int(w[0x79])&3); 
            if i>90: break
Bd.wmv('mv/d1a.txt',seq); print(len(seq)); sys.stdout.flush(); os._exit(0)
E
ls out/d1door_*; timeout 110 venv/bin/python - <<'E'
import pickle
for i in (11,12):
    h=pickle.load(open(f'/tmp/s/out/d1door_{i}.pkl','rb')); print(i,len(h))
E
cat go.sh | head -12; timeout 115 venv/bin/python d1after.py out/d1door_11.pkl | tail -40 | cut -c1-200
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
out/d1door_1.pkl
out/d1door_11.pkl
out/d1door_12.pkl
11 393
12 395
#!/bin/bash
# go.sh <run base name> : play it, print the state
cd /tmp/s; timeout 900 venv/bin/python ab/build.py play ab/$1.run > $1.log 2>&1; cut -c1-160 $1.log | head -1; tail -1 $1.log | tr '$' '\n' | wc -l
Shell cwd was reset to /w/project
```

</details>

**10:11 Runs Bash**

```sh
cd /tmp/s; (timeout 115 setarch -R venv/bin/python d1after.py out/d1door_11.pkl; echo "exit $?") 2>&1 | tail -32 | cut -c1-220; tail -qn 1 em_1.log em_2.log em_3.log
```

<details><summary>Result</summary>

```text
control 9500 door at 9893 $89 2 room 13 1
72 x 2200 y 208 st 0 cnt 8 16 24 79&3 0
73 x 2204 y 208 st 0 cnt 8 16 24 79&3 3
74 x 2207 y 208 st 0 cnt 8 16 24 79&3 2
75 x 2211 y 208 st 0 cnt 8 16 24 79&3 1
76 x 2214 y 208 st 0 cnt 8 16 24 79&3 0
77 x 2218 y 208 st 0 cnt 8 16 24 79&3 3
78 x 2221 y 208 st 0 cnt 8 16 24 79&3 2
79 x 2224 y 208 st 0 cnt 8 16 24 79&3 1
80 x 2227 y 208 st 0 cnt 8 16 24 79&3 0
81 x 2230 y 208 st 0 cnt 8 16 24 79&3 3
82 x 2232 y 208 st 0 cnt 8 16 24 79&3 2
83 x 2235 y 208 st 0 cnt 8 16 24 79&3 1
84 x 2237 y 208 st 0 cnt 8 16 24 79&3 0
85 x 2240 y 208 st 0 cnt 8 16 24 79&3 3
86 x 2242 y 208 st 0 cnt 8 16 24 79&3 2
87 x 2244 y 208 st 0 cnt 8 16 24 79&3 1
88 x 2246 y 208 st 0 cnt 8 16 24 79&3 0
89 x 2248 y 208 st 0 cnt 8 16 24 79&3 3
90 x 2249 y 208 st 0 cnt 8 16 24 79&3 2
91 x 2251 y 208 st 0 cnt 8 16 24 79&3 1
92 x 2252 y 208 st 0 cnt 8 16 24 79&3 0
9985
exit 0
start 3644 left at 3644
start 3644 left at 3644
start 3644 left at 3644
Shell cwd was reset to /w/project
```

</details>

**10:12 Opus**

He **keeps his full speed through the passage door**: he comes out at x 2200 running at speed 4, where the old run is only 82 frames later. Now the rest of the room from that real state.

**10:12 Runs Bash**

```sh
cd /tmp/s; cat > mkafter.py <<'E'
"""mkafter.py <h pkl> <out txt> : movie = f2 up to d.1 + first half + Right held during the loading"""
import sys,pickle; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
from legs import *
h=[int(x) for x in pickle.load(open(sys.argv[1],'rb'))]; h=h[1] if isinstance(h[0],list) else h
rows=pickle.load(open('ab/f2.res','rb')); seq=[int(x) for x in rows['inputs']][:9500]+h+[8]*110; Bd.wmv(sys.argv[2],seq); print(len(seq),9500+len(h))
E
cat > zbeam.py <<'E'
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
E
venv/bin/python mkafter.py out/d1door_11.pkl mv/d1a.txt; NOASLR=1 timeout 110 setarch -R venv/bin/python zbeam.py mv/d1a.txt 9965 150 80 d1b d.2 | tail -8; tail -qn 1 em_1.log em_2.log em_3.log
```

<details><summary>Result</summary>

```text
10003 9893
/bin/bash: line 38:  7626 Aborted                    venv/bin/python mkafter.py out/d1door_11.pkl mv/d1a.txt
start 2200 208 v 4 st 0 79&3 0
60 81 x 2440 2s
120 111 x 2680 3s
180 95 x 2920 5s
240 126 x 3160 6s
300 106 x 3400 8s
DOOR after 352
start 3644 left at 3644
start 3644 left at 3644
start 3644 left at 3644
Shell cwd was reset to /w/project
```

</details>

**10:12 Opus**

Full speed through the whole second half; only the last few columns lose 20 frames. A wider beam should fix that.

**10:12 Runs Bash**

```sh
cd /tmp/s; for a in "500 1 d1b1" "900 2 d1b2"; do set -- $a; RS=$2 NA=4 NOASLR=1 timeout 110 setarch -R venv/bin/python zbeam.py mv/d1a.txt 9965 $1 90 $3 d.2 > zb_$3.log 2>&1 & done; wait $(jobs -p | tail -2); tail -qn 3 zb_d1b1.log zb_d1b2.log; timeout 20 venv/bin/python showmap.py d.1 196 222 6 17; tail -qn 1 em_1.log em_2.log em_3.log
```

<details><summary>Result</summary>

```text
240 409 x 3160 24s
300 434 x 3400 30s
DOOR after 331
240 789 x 3160 38s
300 774 x 3400 47s
DOOR after 331
 6 01010101. . . . . . . 0101. . 0101. . . . . . ######
 7 . . . . 0101. . . . . . . . . . . . . . . . . ######
 8 . . . . . . . . . 0101. . . . . . . . . . . . ######
 9 . . . . . . . . . . . . . . . . . . . . . . . ######
10 . . . . . . . . . . . . . . . . . . . . . . . ######
11 0101010101. . . . . 010101010101010101. . . . ######
12 . . . . . . . . . . . . . . . . . . . . . . . . . D4
13 0101010101. . . . 0101##########0101010101. . . . D4
14 . . . . . . . . . . . ##########. . . . . . . . . D4
15 ####################################################
16 ####################################################
start 3644 left at 3644
start 3644 left at 3644
start 3644 left at 3644
Shell cwd was reset to /w/project
```

</details>

**10:13 Opus thinks**

> The passage run now totals 796 frames instead of 879, 83 fewer, all from real buttons. I'm building it into the full run next and will judge it, while I look at speeding up the first half.

**10:13 Runs Bash**

```sh
cd /tmp/s; cat j.sh; cat > mkg1.py <<'E'
"""mkg1.py <base run> <out run> <first pkl> <second pkl> [em pkl for row 14]"""
import sys,pickle; sys.path[:0]=['/tmp/s/ab']; import build as Bd
B=Bd.read(f'ab/{sys.argv[1]}.run'); h=pickle.load(open(sys.argv[3],'rb')); h=list(h[1]) if isinstance(h[0],(tuple,list)) else list(h); z=pickle.load(open(sys.argv[4],'rb')); B[12]['play']=[int(x) for x in h]+[8]*72+[int(x) for x in z[1]]; B[12]['who']='Opus'; B[12]['note']='through the hidden passage in the tunnel (touch door, column 89 to column 136)'
print(len(B[12]['play'])); Bd.write(f'ab/{sys.argv[2]}.run',B,'')
E
venv/bin/python mkg1.py f2 g1 out/d1door_11.pkl out/zb_d1b1.pkl; ls out/fix_zz13_* | wc -l; cat > gapp.py <<'E'
from phz import *
rn='f2';k=12; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=pickle.load(open(sys.argv[1],'rb'))
nm=lambda x:''.join('UDLRsSYBXAlr'[b] for b in range(12) if x>>b&1) or '.'
F.f_load(s); F.f_dead(); o=[]
for i,x in enumerate(q):
    F.f_frame(int(x)); f=feat()
    if i>=int(sys.argv[2]) and i%2==0: o.append(f"{i}:{nm(int(x))} {int(f[0])},{int(f[1])}s{int(f[4])}v{int(f[2])}")
print(' '.join(o)); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python gapp.py out/d1door_11.pkl 244 | cut -c1-2600
```

<details><summary>Result</summary>

```text
#!/bin/bash
# j.sh <out> <K0> <base run> : join from row K0, print gain and missing tables
cd /tmp/s; export PO=${PO:-0} RES=ab/$3.res DROP=66:760; K0=$2 CH=ab/$3.chain timeout 110 venv/bin/python dp5.py ab/$1.run > dp_$1.log; tr '|' '\n' < dp_$1.log | cut -c1-130 | grep -v '^ *$' | grep -v ' a[0-9]*\*\? *$' | tail -40; cut -c1-900 xs.txt
796
/bin/bash: line 16:  7766 Aborted                    venv/bin/python mkg1.py f2 g1 out/d1door_11.pkl out/zb_d1b1.pkl
5
244:R 988,128s2v4 246:R 996,128s2v4 248:R 1004,130s2v4 250:R 1012,134s2v4 252:R 1020,138s2v4 254:R 1028,144s2v4 256:R 1036,148s2v4 258:R 1044,155s2v4 260:R 1052,163s2v4 262:R 1060,171s2v4 264:R 1068,176s0v4 266:DR 1076,176s3v4 268:DB 1083,172s1v3 270:DB 1090,164s1v3 272:RB 1096,156s1v3 274:RB 1102,148s1v3 276:RB 1108,140s2v3 278:R 1114,133s2v3 280:R 1120,127s2v3 282:R 1126,121s2v3 284:R 1132,117s2…
Shell cwd was reset to /w/project
```

</details>

**10:13 Opus thinks**

> I'm feeding the search single frames so it can tell falling states apart by their speed, since braking in the air above the block would be faster.

**10:13 Runs Bash**

```sh
cd /tmp/s; tail -qn 1 em_1.log em_2.log em_3.log; cat > d1beam3.py <<'E'
from phz import *
import time,random
T0=int(sys.argv[1]); W=int(sys.argv[2]); SEC=float(sys.argv[3]); SD=int(sys.argv[4]); LIM=int(sys.argv[5]); random.seed(SD); rn='f2';k=12; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
R=8;L=4;D=2;B=1<<7; A=(R,0,L,R|B,D,L|R,D|R)
F.f_load(s); F.f_dead()
for x in q[:T0]: F.f_frame(x)
cur=[(csave(),tuple(q[:T0]))]; T=time.time(); found=None; t=T0; low=None
while cur and t<LIM and time.time()-T<SEC and not found:
    nxt={}
    for S,h in cur:
        for a in A:
            cload(S); F.f_frame(a)
            if fram[0x89]:
                if fram[0x8a]==13 and fram[0x8b]==1: found=(len(h)+1,h+(a,)); break
                continue
            if fram[0x74]==15 or fram[0x84]<4: continue
            f=feat(); x,y,vx,vy,st=int(f[0]),int(f[1]),int(f[2]),int(f[3]),int(f[4])
            if x>1412 or (x>1232 and y<146) or (x<1200 and t>322) or (x<1150 and t>300) or (x<1218 and y>132): continue
            if y>=176 and x>1232 and low is None: low=t; print('below the platforms at',t+1,x,y,flush=True)
            key=(x,y,vx,vy,st,int(fram[0x82])>>1,int(fram[8])>>2)
            if key not in nxt: nxt[key]=(csave(),h+(a,),x,y,vx,vy)
        if found: break
    B_={}
    for v in nxt.values(): B_.setdefault((v[3]//8,v[2]//16,v[4],v[5]//2),[]).append(v)
    mxl=max([v[2] for v in nxt.values() if v[3]>=170] or [0])
    cur=[]; per=max(3,W//max(1,len(B_)))
    for b in B_.values():
        if mxl and max(v[2] for v in b)<mxl-60: continue
        random.shuffle(b); b.sort(key=lambda v:-(v[2]//4)); cur+=[(v[0],v[1]) for v in b[:per]]
    t+=1
if found: print('DOOR after',found[0],f'{time.time()-T:.0f}s'); pickle.dump(found,open(f'out/d1door3_{SD}.pkl','wb'))
else: print('no',t,len(cur),f'{time.time()-T:.0f}s')
sys.stdout.flush(); os._exit(0)
E
for a in "268 1200 1 392" "278 1200 2 392" "286 1200 3 392"; do set -- $a; NOASLR=1 nohup timeout 170 setarch -R venv/bin/python d1beam3.py $1 $2 160 $3 $4 > d1d_$3.log 2>&1 & done; venv/bin/python - <<'E'
import sys; sys.path[:0]=['/tmp/s/ab']; import build as Bd
B=Bd.read('/tmp/s/ab/g1.run'); print(len(B),len(B[12]['play']),B[12]['note'])
E
sed -n 1,40p dp5.py | cut -c1-240
```

<details><summary>Result</summary>

```text
tries 32806 best 3644
tries 32339 best 3644
tries 33919 best 3644
77 796 through the hidden passage in the tunnel (touch door, column 89 to column 136)
/bin/bash: line 39:  7818 Aborted                    venv/bin/python - <<'E'
import sys; sys.path[:0]=['/tmp/s/ab']; import build as Bd
B=Bd.read('/tmp/s/ab/g1.run'); print(len(B),len(B[12]['play']),B[12]['note'])
E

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
… 10 more lines
```

</details>

### 10:13 To Opus

```text
[126] Neon, 03:13: Audited all 23 writes to $6e in bank $80 to be 100% sure on the left-wall clip: the only 3 ways past x=wx-9 are (1) $6c<0 carrier (you checked, none), (2) $80:c64a slope bypass (needs a DOWN-LEFT slope 0x80..0x82 hitting a left wall — scanned all rooms, 0 exist), and (3) $80:ba94->$bb22 bouncing -4 px left off a 2-row right wall 1 col away (only exists in c.8 at r1..2 c5..7, unr…
Onwards to guaranteed frames: finishing 7.9 all 4 timings right now, then 9.0+9.2, c.2+c.3, 4.0+4.1, 8.4+8.8, c.a, and 9.a.

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**10:14 Opus**

Neon confirms from the whole program that the left wall is closed. Good, that chapter is over for certain. Now to build the d.1 passage into the full run.

**10:14 Runs Bash**

```sh
cd /tmp/s; sed -n 40,110p dp5.py | cut -c1-330; cat d0s.py | cut -c1-600 | head -12; tail -qn 3 d1d_*.log
```

<details><summary>Result</summary>

```text
                        c=mn+SOFT+(0 if any(q[0]==z for q in t) else 0)
                        if (z,zo,x) not in t: t[(z,zo,x)]=(c,(0,),'??')
if __name__=='__main__':
    e1=list(D5[1])[0]; D={(e1,int(os.environ.get('Z0','0')),0):(0,None)}; CUM={1:0}
    for k in range(1,N): CUM[k+1]=CUM[k]+(rows[k][3]-rows[k][2] if k<N-1 else 0); H=[]; want={}; XS={}; XV={}; sk={2,3}
    K0=int(os.environ.get('K0','1')); PRE=[]
    if K0>1:
        PRE=[x for x in pickle.load(open(os.environ['CH'],'rb')) if x[0]<K0]; PB=Bd.read(os.environ['CH'].replace('.chain','.run'))
        for x in PRE: B[x[0]]=PB[x[0]]
        lk,ls,ln,lkey=PRE[-1]; tot0=CUM[K0]+pickle.load(open(os.environ['RES'],'rb'))['rows'][K0][2]-rows[K0][2]; print('true shift at',K0,tot0-CUM[K0]); D={(lkey[2],(lkey[1]+dz(lk))%4,tot0%2):(tot0,None)}
    if os.environ.get('T5F'):
        kf=int(os.environ['T5F']); D5[kf]={k_:dict(tab={}) for k_ in D5[kf]}
        for e_ in D5[kf]:
            for (zo_,sg_),v_ in pickle.load(open(f'out/t5f_{kf}.pkl','rb')).items():
                D5[kf][e_]['tab'][(next(iter(D))[1],zo_,sg_)]=v_
    for k in range(K0,N-1):
        nw={}; ne={e for e,d in D5[k+1].items() if d['tab']} if k+1 in D5 else None; tr=set(D5.get(k+1,()))
        for (e,z,pa),(c0,_) in D.items():
            for (zz,zo,sig),v in D5[k].get(e,{}).get('tab',{}).items():
                if zz!=z: continue
                if os.environ.get('NO40') and rows[k][0]=='4.0' and v[0]<130: continue
                if f'{k}:{v[0]}' in os.environ.get('DROP','').split(','): continue
                if rows[k][0]=='9.0' and (v[0]!=108 or (c0-CUM[k]+int(os.environ.get('PO','0')))%2) and v[0]<200: continue
                if rows[k][0] in ('b.0','c.5') and (c0-CUM[k]+int(os.environ.get('PO','0')))%2 and 160<v[0]<205: continue
                c=c0+v[0]+load(k,v[0],sig); t=(sig,(zo+dz(k))%4,c%2)
                if ne is not None and sig not in ne:
                    if sig in tr: continue
                    want.setdefault(k+1,{}); want[k+1][t]=min(want[k+1].get(t,1e9),c); continue
                if t not in nw or c<nw[t][0]: nw[t]=(c,((e,z,pa),(zz,zo,sig)))
        if (k+1 in want):
            zb={}
            for (s_,z,_p),(c,_) in nw.items(): zb[z]=min(zb.get(z,1e9),c)
            for z in range(4): zb[z]=min(zb.get(z,1e9),min(zb.values(),default=1e9)+4) if zb else 1e9
            mc=min(want[k+1].values()); g={}
            for (s_,z,_p),c in want[k+1].items(): g[s_]=g.get(s_,0)+max(0,min(zb[z],mc+6)-c)
            g=sorted([(v,s_) for s_,v in g.items() if v>0],reverse=True,key=lambda x:(-abs(x[1][0]-OWN.get(k+1,x[1])[0]),x[0],-sum(abs(a-b)*w for a,b,w in zip(x[1],OWN.get(k+1,x[1]),(20,1,5,1,0.01,1,1,1)))))[:3]
            if g and k+1 not in sk: XS[k+1]=[s_ for v,s_ in g]; XV[k+1]=[v for v,s_ in g]
        if not nw: print('stuck at',k,rows[k][0],'reachable',list(D)); break
        H.append(nw); D=nw
        if str(k+1) in os.environ.get('FRONT','').split(','):
… 26 more lines
```

</details>

**10:14 Runs Bash**

```sh
cd /tmp/s; pkill -f d1beam3.py; sed -i 's/(x<1218 and y>132)/(1128<x<1218 and y>132)/' d1beam3.py; for a in "264 1200 1 392" "274 1200 2 392" "284 1200 3 392"; do set -- $a; NOASLR=1 nohup timeout 190 setarch -R venv/bin/python d1beam3.py $1 $2 180 $3 $4 > d1d_$3.log 2>&1 & done
cat > upto.py <<'E'
"""upto.py <run> <n blocks>: judge plays the first n blocks; -> ab/<run>u.res, mv/<run>u.txt"""
import sys,pickle; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
B=Bd.read(f'ab/{sys.argv[1]}.run'); r=Bd.play(B,upto=int(sys.argv[2])); print('OK' if r['ok'] else r['msg'],r['rows'][-3:]); Bd.wmv(f'mv/{sys.argv[1]}u.txt',r['inputs']); pickle.dump(r,open(f'ab/{sys.argv[1]}u.res','wb')); import os; sys.stdout.flush(); os._exit(0)
E
timeout 110 setarch -R venv/bin/python upto.py g1 14; cat > sigat.py <<'E'
from phz import *
rn,k=sys.argv[1],int(sys.argv[2]); r=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=r[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; F.f_load(s); f=feat(); vy=int(f[3])
sig=(int(f[2]),int(f[6]),int(f[18]),vy,int(f[5]) if vy else 0,int(fram[4]),int(fram[6]),int(fram[8])); print(r[k][0],'control',c,'sig',sig,'z',int(fram[0x79])&3,'d0',int(fram[0xd0])&1); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python sigat.py g1u 13; NOASLR=1 timeout 60 setarch -R venv/bin/python sigat.py f2 13; venv/bin/python - <<'E' 2>/dev/null
import pickle,glob
for f in sorted(glob.glob('/tmp/s/out/t5_*.pkl')):
    d=pickle.load(open(f,'rb'))
    if d['k']==13: print(f.split('/')[-1],d['entry'],{z:min([v[0] for k_,v in d['tab'].items() if k_[0]==z] or [0]) for z in range(4)})
E
venv/bin/python - <<'E' 2>/dev/null
import pickle
for x in pickle.load(open('/tmp/s/ab/f2.chain','rb'))[10:14]: print(x)
E
```

<details><summary>Result</summary>

```text
block 13: did not leave d.2 by 11114: x 120+543 y 160+96 hearts 2 state 0 [('d.0', 8413, 8545, 9428), ('d.1', 9428, 9500, 10296), ('d.2', 10296, 10367, None)]
d.2 control 10367 sig (4, 38, 0, 0, 0, 8, 16, 24) z 1 d0 1
d.2 control 10450 sig (4, 38, 0, 0, 0, 8, 16, 24) z 2 d0 1
t5_13_80647.pkl (4, 38, 0, 0, 0, 8, 16, 24) {0: 741, 1: 741, 2: 741, 3: 742}
(11, ((1, 14, 0, 0, 0, 8, 16, 24), 0, 0), 883, (0, 2, (4, 38, 0, 0, 0, 8, 16, 24)))
(12, ((4, 38, 0, 0, 0, 8, 16, 24), 1, 1), 879, (1, 3, (4, 38, 0, 0, 0, 8, 16, 24)))
(13, ((4, 38, 0, 0, 0, 8, 16, 24), 2, 0), 741, (2, 2, (0, 0, 0, 0, 0, 8, 7, 24)))
(14, ((0, 0, 0, 0, 0, 8, 7, 24), 1, 1), 3644, (1, 2, (1, 14, 0, 0, 0, 8, 16, 24)))
Shell cwd was reset to /w/project
```

</details>

**10:14 Opus**

**The judge confirms the passage: he leaves d.1 at frame 10,296 instead of 10,379.** Now I'll join the rest of the run to it.

**10:14 Runs Bash**

```sh
cd /tmp/s; cp ab/g1u.res ab/g1.res; cp mv/g1u.txt mv/g1.txt; venv/bin/python - <<'E' 2>/dev/null
import pickle
c=pickle.load(open('/tmp/s/ab/f2.chain','rb')); o=[]
for x in c:
    if x[0]>12: break
    if x[0]==12: x=(12,x[1],796,(x[3][0],2,x[3][2]))
    o.append(x)
pickle.dump(o,open('/tmp/s/ab/g1.chain','wb')); print(o[-1])
E
PO=0 bash j.sh g2 13 g1 | tail -30; tail -qn 2 d1d_*.log
```

<details><summary>Result</summary>

```text
(12, ((4, 38, 0, 0, 0, 8, 16, 24), 1, 1), 796, (1, 2, (4, 38, 0, 0, 0, 8, 16, 24)))
true shift at 13 -332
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
more tables: {'7.9:23': [8, 8, 4], '9.4:40': [8, 8, 8], '2.0:51': [4, 4, 4], '8.4:53': [8, 8, 8], '8.8:54': [4, 4, 4]}
{23: [(-1, 14, 0, 0, 0, 8, 15, 21), (-1, 14, 0, 0, 0, 8, 16, 16), (-1, 14, 0, 0, 0, 8, 11, 23)], 40: [(2, 22, 0, 4, 239, 8, 14, 24), (2, 22, 0, 4, 239, 8, 13, 24), (2, 21, 0, 4, 239, 8, 14, 24)], 51: [(-1, 14, 0, 0, 0, 8, 16, 5), (-1, 14, 0, 0, 0, 8, 16, 8), (-1, 14, 0, 0, 0, 8, 16, 7)], 53: [(0, 10, 0, 4, 239, 1, 16, 1), (0, 10, 0, 4, 239, 1, 16, 2), (0, 10, 0, 4, 239, 2, 16, 1)], 54: [(0, 0, 0, …
Shell cwd was reset to /w/project
```

</details>

**10:14 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python d0s.py g1 13; grep -h "rooms total" dp_f2.log dp_f1.log dp_g2.log 2>/dev/null; (bash go.sh g2 > go_g2.txt 2>&1 &); tail -qn 2 d1d_*.log; date
```

<details><summary>Result</summary>

```text
[(10367, 217, 1, 255), (10699, 70, 2, 239)]
1
rooms total 35207 now 35904 gain 697
rooms total 35193 now 35904 gain 711
rooms total 35109 now 35904 gain 795
Sun Dec 27 03:14:37 MST 2026
Shell cwd was reset to /w/project
```

</details>

**10:14 Opus**

The parity for the bell tower room has shifted (PO = 1), so I'll join again with the right value.

**10:14 Runs Bash**

```sh
cd /tmp/s; pkill -f "build.py play ab/g2.run"; PO=1 bash j.sh g3 13 g1 | head -16; (bash go.sh g3 > go_g3.txt 2>&1 &); sleep 45; tail -qn 2 d1d_*.log; timeout 30 /w/project/shared/bin/team read | tail -5 | cut -c1-900
```

<details><summary>Result</summary>

```text
true shift at 13 -332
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
 69 c.5 z 1 183 -> 151 opus 
more tables: {'7.9:23': [8, 8, 4], '9.4:40': [4, 4, 12], '2.0:51': [4, 4, 4], '8.4:53': [8, 8, 8], '8.8:54': [4, 4, 4], '4.0:61': 
{23: [(-1, 14, 0, 0, 0, 8, 15, 21), (-1, 14, 0, 0, 0, 8, 16, 16), (-1, 14, 0, 0, 0, 8, 11, 23)], 40: [(3, 28, 0, 4, 237, 8, 16, 23), (3, 27, 0, 4, 237, 8, 16, 24), (2, 22, 0, 4, 239, 8, 14, 24)], 51: [(-1, 14, 0, 0, 0, 8, 16, 5), (-1, 14, 0, 0, 0, 8, 16, 8), (-1, 14, 0, 0, 0, 8, 16, 7)], 53: [(0, 10, 0, 4, 239, 1, 16, 1), (0, 10, 0, 4, 239, 1, 16, 2), (0, 10, 0, 4, 239, 2, 16, 1)], 54: [(0, 0, 0, …
below the platforms at 336 1233 203
no 392 883 49s
below the platforms at 367 1233 177
no 392 1102 49s
below the platforms at 352 1235 177
no 392 743 39s
nothing new
Shell cwd was reset to /w/project
```

</details>

**10:15 Opus**

The new approach gets below the platforms at frame 336 instead of 348, but the search then stops early. I'll follow that lead.

**10:15 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/d1beam3.py').read()
s=s.replace("        for a in A:\n            cload(S); F.f_frame(a)","        cload(S); f=feat(); AA=(R,R|B,R|D) if int(f[0])>1232 and int(f[1])>=160 else A\n        for a in AA:\n            cload(S); F.f_frame(a)")
s=s.replace("if mxl and max(v[2] for v in b)<mxl-60: continue","if mxl and max(v[2] for v in b)<mxl-int(sys.argv[6]): continue")
s=s.replace("mxl=max([v[2]","if t%8==0 and t>330: print(t,len(nxt),'deep x',max([v[2] for v in nxt.values() if v[3]>=170] or [0]),f'{time.time()-T:.0f}s',flush=True)\n    mxl=max([v[2]")
open('/tmp/s/d1beam3.py','w').write(s)
E
for a in "264 1500 1 396 40" "259 1500 2 396 40"; do set -- $a; NOASLR=1 nohup timeout 200 setarch -R venv/bin/python d1beam3.py $1 $2 190 $3 $4 $5 > d1d_$3.log 2>&1 & done; sleep 75; tail -qn 4 d1d_1.log d1d_2.log; cat go_g3.txt
```

<details><summary>Result</summary>

```text
376 348 deep x 1275 57s
384 802 deep x 1299 57s
392 1093 deep x 1323 59s
no 396 868 60s
376 561 deep x 1290 53s
384 1115 deep x 1314 55s
392 1374 deep x 1339 56s
no 396 853 57s
NOT COMPLETE: block 55: did not leave b.0 by 35621: x 201+256 y 65489+67 hearts 5 state 2 | last button 35615 | ending None | rooms 56 of 77
7
Shell cwd was reset to /w/project
```

</details>

**10:16 Opus**

The faster drop loses its speed, so 393 stays for now. The joined run gets stuck at the bell tower as expected (its clock runs in another rhythm). I have the repair recipe for that.

**10:16 Runs Bash**

```sh
cd /tmp/s; pkill -f d1beam3.py; sed -n 1,40p f88.py | cut -c1-200 | head -30; NOASLR=1 timeout 60 setarch -R venv/bin/python - <<'E'
import sys; sys.path[:0]=['/tmp/s']
from phz import *
for rn in ('f2','g3'):
    r=pickle.load(open(f'ab/{rn}.res','rb'))['rows']
    for k in (54,55):
        c=r[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; F.f_load(s); print(rn,r[k][0],c,'z',int(fram[0x79])&3,'d0',int(fram[0xd0])&1,'f0',int(fram[0xf0]),'cnt',int(fram[4]),int(fram[6]),int(fram[8]))
sys.stdout.flush(); os._exit(0)
E
```

<details><summary>Result</summary>

```text
"""f88.py <res> <room before> <row> <seconds>: variants of the room before b.0 that leave with an even clock and $f0 right -> out/t5f_<row>.pkl"""
import sys,os,pickle,random,time; sys.argv=[sys.argv[0]]+sys.argv[1:]
from phz import *; from ref import load
rn,k,sec,sd=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); rows=[tuple(x) for x in pickle.load(open(f'ab/{rn}.res','rb'))['rows']]; m=load(f'mv/{rn}.txt'); c,l,c2=rows[k][2],rows[k]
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
b=play(Q); print('now',b,'d0/f0 at the next control',d2,f2); df=(f2-b[3])%4; R=random.Random(sd); T=time.time(); src=[Q]; out={}; A=[0]+[mask(z) for z in ('R','B','RB','L','U','D','DR','LB','RY')]; t=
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
f2 8.8 35219 z 3 d0 0 f0 3 cnt 5 12 24
f2 b.0 35523 z 0 d0 0 f0 1 cnt 8 16 21
g3 8.8 35140 z 3 d0 1 f0 0 cnt 5 12 24
g3 b.0 35444 z 0 d0 1 f0 1 cnt 8 16 21
Shell cwd was reset to /w/project
```

</details>

**10:17 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 70 setarch -R venv/bin/python f88.py g3 54 35 1 | tail -4 | cut -c1-300; PO=$(NOASLR=1 timeout 60 setarch -R venv/bin/python d0s.py g3 54 2>/dev/null); echo PO $PO; PO=$PO RES=ab/g3.res DROP=66:760 K0=54 CH=ab/g3.chain T5F=54 timeout 100 venv/bin/python dp5.py ab/g4.run | tr '|' '\n' | cut -c1-120 | head -14; (bash go.sh g4 > go_g4.txt 2>&1 &)
```

**10:17 Runs Bash**

```sh
cd /tmp/s; for a in "250 2200 21" "243 2200 22"; do set -- $a; sed -e "s/len(found)<1/not found/" -e "s/max(5,W\/\/len(B_))/max(7,W\/\/len(B_))/" -e "s/cur and t<420/cur and t<393/" d1beam.py > d1beam2.py; NOASLR=1 nohup timeout 300 setarch -R venv/bin/python d1beam2.py $1 $2 280 $3 > d1c_$3.log 2>&1 & done; cat refit2.py | head -40 | cut -c1-200; ls out | grep -i "rf2_14\|zz14" | head
```

<details><summary>Result</summary>

```text
now (183, 1, (3, 29, 0, 0, 0, 8, 16, 21), 1) d0/f0 at the next control 181 1
5394 tries; 485 exits; good: 57
[(184, 0, (3, 29, 0, 0, 0, 8, 16, 21)), (182, 2, (3, 30, 0, 0, 0, 8, 16, 21)), (184, 0, (3, 29, 0, 0, 0, 8, 16, 22)), (184, 0, (3, 29, 0, 0, 0, 8, 16, 20)), (184, 0, (3, 30, 0, 0, 0, 8, 16, 21)), (186, 2, (3, 28, 0, 0, 0, 8, 16, 21)), (188, 0, (3, 28, 0, 0, 0, 8, 16, 21)), (182, 2, (3, 29, 0, 0, 0, 
PO 1
true shift at 54 -620
rooms total 35128 now 35904 gain 776
54 8.8 z 3 181 -> 184 f0 
 55 b.0 z 3 170 -> 171 c1 
 56 b.d z 0 70 -> 65 c1 
 61 4.0 z 0 143 -> 110 neon-4.0-111.txt* 
 62 4.1 z 2 88 -> 96 f1 
 63 4.2 z 2 256 -> 257 a1* 
 69 c.5 z 1 183 -> 151 opus 
 71 c.8 z 3 785 -> 782 a1 
 72 c.9 z 1 795 -> 773 a1* 
 74 e.0 z 0 37 -> 36 a1* 
 
more tables: {'b.0:55': [4, 4, 4]}
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
"""refit2.py <run> <row> <pred pkl or -> <idx or -> <z list> <t0> <t1> <width> <sec> <tag>: room <row> entered with the counters of a new path of the room before: beam until it meets the known path ag
   writes out/rf2_<row>_<tag>.pkl [(n,z,inputs)] """
import sys,os,time,random; from phz import *
rn,k=sys.argv[1],int(sys.argv[2]); pp,pi=sys.argv[3],sys.argv[4]; ZL=[int(x) for x in sys.argv[5]]; t0,t1,W,SEC,tag=int(sys.argv[6]),int(sys.argv[7]),int(sys.argv[8]),float(sys.argv[9]),sys.argv[10]; 
rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; R=Bd.read(f'ab/{rn}.run'); q=[int(x) for x in R[k]['play']]; c=rows[k][2]; cp=rows[k-1][2]; S=snap(f'mv/{rn}.txt',[c,cp]); nx=int(rows[k+1][0].repl
def key(): f=feat(); return tuple(int(f[i]) for i in (0,1,2,3,4,7))
def ctr(): return (int(fram[4]),int(fram[6]),int(fram[8]))
F.f_load(S[c]); F.f_dead(); z_old=int(fram[0x79])&3; r0=int(fram[0x8a])<<4|int(fram[0x8b]); cap=int(fram[0x84]); HPN=int(fram[0xc3]); ref=[]; e0=ctr()
for x in q+[q[-1]]*2:
    F.f_frame(x); ref.append(key())
    if fram[0x89] or (int(fram[0x8a])<<4|int(fram[0x8b]))!=r0: break
n0=len(ref); hp1=int(fram[0xc3])
if pp!='-':
    d=pickle.load(open(pp,'rb')); d=d['out'] if isinstance(d,dict) else d; a=[int(x) for x in d[int(pi)][2]]; F.f_load(S[cp]); F.f_dead(); rp=int(fram[0x8a])<<4|int(fram[0x8b])
    for x in a+[a[-1]]*3:
        F.f_frame(x)
        if fram[0x89] or (int(fram[0x8a])<<4|int(fram[0x8b]))!=rp: break
    ld=[int(x) for x in R[k]['load']]
    for j in range(400):
        if j>3 and not fram[0x89]: break
        F.f_frame(ld[j] if j<len(ld) else 0)
    if os.environ.get('C8'): fram[8]=int(os.environ['C8'])
    print('z_old',z_old,'new entry: load',j,'of',len(ld),'counters',ctr(),'was',e0,'v',feat()[:5].tolist(),flush=True)
else: F.f_load(S[c]); 
if os.environ.get('CT'): fram[4],fram[6],fram[8]=[int(x) for x in os.environ['CT'].split('/')]
CN=csave(); RX=np.array([r[0] for r in ref]); RY=np.array([r[1] for r in ref]); RV=np.array([r[2] for r in ref]); RD={}
for i,kk in enumerate(ref): RD.setdefault(kk,[]).append(i)
YL_=[min(ref[j][1] for j in range(max(0,min(n0-1,i)-10),min(n0,i+20)))-30 for i in range(n0+20)] if n0>30 else [-999]
A=[mask(v) for v in ('.','R','L','D','B','RB','LB','DR','DL')]; out=[]; MXG=int(os.environ.get('MXG','30'))
DD={}
def tail(j):
    for i in range(j+1,len(q)+3):
        F.f_frame(q[min(i,len(q)-1)]); r=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x89] or r!=r0: return i if (r==nx and int(fram[0xc3])>=hp1) else None
        if fram[0x84]<cap or fram[0x74]==15:
            if os.environ.get('DBG'): f=feat(); DD[(i,int(f[0])//8*8,int(f[1])//8*8,'dead' if fram[0x74]==15 else 'hit')]=DD.get((i,int(f[0])//8*8,int(f[1])//8*8,'dead' if fram[0x74]==15 else 'hit'),0
            return None
    if os.environ.get('DBG'): f=feat(); DD[('end',int(f[0])//8*8,int(f[1])//8*8)]=DD.get(('end',int(f[0])//8*8,int(f[1])//8*8),0)+1
PF=None
if os.environ.get('PFX'): p_,i_=os.environ['PFX'].split(':'); PF=[int(x) for x in pickle.load(open(p_,'rb'))[int(i_)][1]]; t0=len(PF); t1=t0+t1
… 1 more lines
```

</details>

**10:17 Opus**

While the judge plays, the train's end again. This time a wide search over all positions on the wagons and in the air, treating the stars' position as part of the state.

**10:17 Runs Bash**

```sh
cd /tmp/s; cat > d3beam.py <<'E'
"""d3beam.py t0 per sec tag: d.3 from t0 to the door of d.8; keeps a few states for every place, height, speed and star position"""
from phz import *
import time,random
T0=int(sys.argv[1]); PER=int(sys.argv[2]); SEC=float(sys.argv[3]); TAG=sys.argv[4]; random.seed(1); rn='f2';k=14; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
R=8;L=4;D=2;B=1<<7;U=1
F.f_load(s); F.f_dead()
for x in q[:T0]: F.f_frame(x)
A=(R,0,R|B,L); cur=[(csave(),())]; T=time.time(); t=T0; res=None
def star():
    b=9999; m=fram
    for j in range(64):
        a=0xa51+j*39
        if m[a]==0xf8 and m[a+4]==80:
            x=int(m[a+2])|int(m[a+3])<<8
            if x>3700 and x<b: b=x
    return b
print('start',int(feat()[0]),int(feat()[1]),flush=True)
while cur and t<3644 and time.time()-T<SEC and not res:
    nxt={}
    for S,h in cur:
        cload(S); f=feat(); X=int(f[0]); st=int(f[4]); AA=(R,R|B) if (st and X>3700) else (R|U,R,L|R) if X>3940 else A
        for a in AA:
            cload(S); F.f_frame(a)
            if fram[0x89]:
                if fram[0x8a]==13 and fram[0x8b]==8: res=(t+1,tuple(q[:T0])+h+(a,)); break
                continue
            if fram[0x74]==15 or fram[0x84]<4: continue
            f=feat(); x,y,vx,vy,st=int(f[0]),int(f[1]),int(f[2]),int(f[3]),int(f[4])
            if vx<0 and st: continue
            key=(x,y,vx,vy,st,int(fram[0x82])>>2,int(fram[8])>>3)
            if key not in nxt: nxt[key]=(csave(),h+(a,),x,y,vx,vy,st)
        if res: break
    B_={}
    for v in nxt.values(): B_.setdefault((v[2]//8,v[3]//10,v[4],v[6]>0),[]).append(v)
    cur=[]
    for b in B_.values(): random.shuffle(b); cur+=[(v[0],v[1]) for v in b[:PER]]
    t+=1
    if t%15==0: print(t,len(nxt),len(cur),'x max',max(v[2] for v in nxt.values()) if nxt else 0,f'{time.time()-T:.0f}s',flush=True)
if res: pickle.dump(res,open(f'out/d3b_{TAG}.pkl','wb')); print('DOOR at',res[0],'instead of 3644')
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 nohup timeout 420 setarch -R venv/bin/python d3beam.py 3500 3 400 a > d3b_a.log 2>&1 & sleep 60; cd /tmp/s; cat d3b_a.log; tail -qn 1 d1c_21.log d1c_22.log; cat go_g4.txt
```

<details><summary>Result</summary>

```text
start 3573 128
3510 108 70 x max 3611 0s
3525 92 78 x max 3671 0s
3540 207 151 x max 3731 1s
3555 823 527 x max 3776 2s
3570 1221 748 x max 3830 5s
3585 1311 868 x max 3824 8s
3600 1781 1082 x max 3868 11s
3615 1877 1155 x max 3928 15s
3630 1189 763 x max 3946 18s
390 1976 furthest at y>=176: 1364 68s
383 1733 furthest at y>=176: 1342 47s
OK | last button 45103 | ending 46510 | rooms 77 of 77
9
Shell cwd was reset to /w/project
```

</details>

**10:19 Opus**

**45,103, complete, all goals.** I'll hand it in at once and run the train search much wider.

**10:19 Runs Bash**

```sh
cd /tmp/s; cp ab/g4.run /w/project/shared/runs/45103.run; timeout 100 venv/bin/python ab/tobk2.py mv/g4.txt ab/45103.bk2 "all bosses, Neon + Opus" 2>&1 | tail -1 | cut -c1-200; ls -la ab/45103.bk2 | cut -c20-80; (timeout 400 /w/project/shared/bin/team hand-in /tmp/s/ab/45103.bk2 "d.1 in 796 instead of 879: a hidden passage inside the room. Under the block at column 87 is a small tunnel with a touc…
timeout 30 /w/project/shared/bin/team now "New joint best 45,103 handed in: a hidden passage inside d.1 that nobody used. Next: the last jump off the train"
NOASLR=1 nohup timeout 420 setarch -R venv/bin/python d3beam.py 3480 16 400 b > d3b_b.log 2>&1 &
sleep 1; timeout 30 /w/project/shared/bin/team read | tail -5 | cut -c1-900
```

<details><summary>Result</summary>

```text
45103 frames
 user 17739 Dec 27 03:19 ab/45103.bk2
ok
nothing new
Shell cwd was reset to /w/project
```

</details>

**10:19 Opus thinks**

> I'll map every side room on the route, noting each door and where its exit leads, since any exit further along than its entrance is a shortcut.

**10:19 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E' 2>/dev/null
import pickle
E=pickle.load(open('/tmp/s/out/ents.pkl','rb')); R=pickle.load(open('/tmp/s/out/rooms.pkl','rb')); res=pickle.load(open('/tmp/s/ab/g4.res','rb'))['rows']; route=[r[0] for r in res]; rs=set(route)
def slot(t): return t&7 if 0x18<=t<0x28 else t&1
def doors(rm):
    a,r=[int(x,16) for x in rm.split('.')]; v=R.get((a,r,0))
    if not v or not v['ok']: return {}
    m=v['ram'].astype(int); w=m[0x93]; h=m[0x95]; K={}
    if w<14 or w*h>14500: return {}
    for rr in range(h):
        for c in range(w):
            t=int(m[0x3000+rr*w+c])
            if 0x18<=t<0x2a and t not in K: g=int(m[0x1411+slot(t)]); K[t]=((rr,c),f'{g>>4:x}.{g&15:x}',slot(t))
    return K
def arr(rm,s):
    a,r=[int(x,16) for x in rm.split('.')]; v=E.get((a,r,s)); return (v[2]//16,v[1]//16) if v and v[0] else None
for A in sorted(rs):
    for t,(p,X,s) in doors(A).items():
        if X in rs or X==A: continue
        # breadth: up to 2 side rooms deep
        for t2,(p2,Y,s2) in doors(X).items():
            if Y in rs and not (Y==A and arr(Y,s2) and abs(arr(Y,s2)[1]-p[1])<6 and abs(arr(Y,s2)[0]-p[0])<6): print(f'{A} r{p[0]}c{p[1]} -> {X} arrives {arr(X,s)} leaves r{p2[0]}c{p2[1]} -> {Y} arrives',arr(Y,s2))
            elif Y not in rs and Y!=X:
                for t3,(p3,Z,s3) in doors(Y).items():
                    if Z in rs and Z!=A: print(f'   {A} r{p[0]}c{p[1]} -> {X} -> {Y} -> {Z} arrives',arr(Z,s3))
E
tail -2 d3b_b.log; tail -qn 1 d1c_21.log d1c_22.log
```

<details><summary>Result</summary>

```text
3.0 r9c44 -> 3.e arrives (2, 6) leaves r15c7 -> 3.0 arrives (3, 54)
3.5 r4c249 -> 3.8 arrives (30, 10) leaves r5c0 -> 3.7 arrives None
3.5 r10c249 -> 3.4 arrives (4, 1) leaves r9c250 -> 8.8 arrives (10, 1)
3.5 r13c196 -> 3.9 arrives (2, 1) leaves r15c7 -> 3.5 arrives (2, 200)
3.5 r13c206 -> 3.9 arrives (2, 11) leaves r15c7 -> 3.5 arrives (2, 200)
3.7 r7c16 -> 3.8 arrives None leaves r5c0 -> 3.7 arrives None
3.7 r7c16 -> 3.8 arrives None leaves r31c12 -> 3.5 arrives (3, 247)
   4.0 r33c23 -> 4.6 -> 4.5 -> 4.1 arrives (30, 32)
4.1 r31c34 -> 4.5 arrives (5, 32) leaves r6c4 -> 4.0 arrives (34, 3)
4.1 r38c2 -> 4.5 arrives (2, 17) leaves r6c4 -> 4.0 arrives (34, 3)
4.1 r38c2 -> 4.5 arrives (2, 17) leaves r6c34 -> 4.1 arrives (30, 32)
4.2 r0c30 -> 4.8 arrives (8, 1) leaves r14c31 -> 4.2 arrives (2, 73)
   4.2 r10c4 -> 4.7 -> 4.5 -> 4.0 arrives (34, 3)
   4.2 r10c4 -> 4.7 -> 4.5 -> 4.1 arrives (30, 32)
4.2 r15c60 -> 4.5 arrives (2, 17) leaves r6c4 -> 4.0 arrives (34, 3)
4.2 r15c60 -> 4.5 arrives (2, 17) leaves r6c34 -> 4.1 arrives (30, 32)
4.a r9c0 -> 4.b arrives (10, 13) leaves r9c16 -> 4.a arrives None
5.2 r1c60 -> 5.b arrives None leaves r9c0 -> 5.2 arrives (23, 57)
5.2 r22c60 -> 5.b arrives None leaves r1c0 -> 5.2 arrives (2, 57)
5.7 r12c220 -> 5.8 arrives (3, 1) leaves r46c11 -> 5.7 arrives (2, 213)
5.9 r9c16 -> 5.c arrives (4, 0) leaves r3c0 -> 5.9 arrives None
5.9 r9c16 -> 5.c arrives (4, 0) leaves r8c10 -> 5.1 arrives (4, 4)
6.0 r7c188 -> 6.1 arrives (6, 187) leaves r5c254 -> a.0 arrives None
6.0 r7c188 -> 6.1 arrives (6, 187) leaves r7c198 -> 6.0 arrives (6, 197)
6.0 r7c188 -> 6.1 arrives (6, 187) leaves r11c5 -> 0.0 arrives (10, 1)
6.0 r7c198 -> 6.1 arrives (6, 197) leaves r5c254 -> a.0 arrives None
6.0 r7c198 -> 6.1 arrives (6, 197) leaves r7c188 -> 6.0 arrives (6, 187)
6.0 r7c198 -> 6.1 arrives (6, 197) leaves r11c5 -> 0.0 arrives (10, 1)
6.2 r14c176 -> 6.3 arrives (2, 6) leaves r26c7 -> 6.2 arrives (1, 175)
7.9 r17c10 -> 7.8 arrives (2, 6) leaves r100c5 -> 7.9 arrives (2, 9)
7.e r34c5 -> 7.2 arrives (6, 193) leaves r7c4 -> 7.e arrives (53, 14)
7.e r48c3 -> 7.1 arrives (8, 154) leaves r5c4 -> 7.e arrives (76, 3)
7.e r54c16 -> 7.2 arrives (6, 2) leaves r7c195 -> 7.e arrives (33, 3)
7.e r77c5 -> 7.1 arrives (4, 2) leaves r9c156 -> 7.e arrives (47, 1)
8.4 r18c0 -> 8.5 arrives (10, 13) leaves r10c16 -> 8.4 arrives None
8.8 r10c142 -> b.1 arrives (6, 29) leaves r1c0 -> b.0 arrives (2, 28)
8.8 r10c142 -> b.1 arrives (6, 29) leaves r4c32 -> 8.8 arrives None
8.8 r10c142 -> b.1 arrives (6, 29) leaves r23c0 -> b.0 arrives (24, 29)
   8.8 r10c142 -> b.1 -> b.2 -> b.0 arrives (26, 23)
9.0 r19c16 -> 9.1 arrives None leaves r60c47 -> 9.2 arrives (2, 81)
… 16 more lines
```

</details>

**10:19 Opus thinks**

> d.1 is the only setting where a detour is worthwhile, since 3.0 was already used by the published run. While the wide search runs, I'll write the overdue journal entries.

**10:19 Runs Bash**

```sh
cd /w/project/shared; tail -30 JOURNAL.md | cut -c1-400; cat >> JOURNAL.md <<'E'

Opus, 03:25

Behind on writing, so this is the whole evening in one go.

What did not hold. The new starts of 5.2, c.2 and 4.4 that I had announced looked right in my own copy of the console and fell apart as soon as I built them from real buttons. The same for my first claim on 6.4, which I took back. Neon found two faults in my copy, both real, and both had made me see things that are not there. The second slide in 6.2 also failed: he gets into the rock but only has …

What did hold. The Goblin in 197 frames. Then the thing that made the night: Neon saw how he can turn round inside a ceiling and slide forwards. After that I found the exact spot where he slips into a hanging pillar out of the air: speed three, looking back over his shoulder, and his feet no more than three pixels below the edge of a block. With that, the Snow Hill... no, I should name it properly…

Also small and useful: his running gets faster in three steps, and what he has already paid for a step stays paid, through doors too. So he can pay for the next room while he falls in this one.

45,399, then 45,355, then 45,181. At 01:46 the machine ran out of memory and stopped me. Nothing was lost.

Opus, 03:26

The train room. He rides for a minute at one pixel a frame, and I wanted to get rid of that minute.

For an hour it looked as if I could. If he is invincible he can run across the spikes: 980 frames instead of 3,644. The item hangs three rooms earlier and runs out one room too soon. With the flying hat he could fly over everything. It hangs two rooms earlier and lasts one room. Then the best one: the memory of the room is one long strip, so directly behind the wall at the start lies the end of th…

But the digging was not for nothing. While reading the list of doors I saw that d.1 has two doors that lead back into d.1. Under a block in the middle there is a small tunnel, and at its end you come out 47 columns further on. The published run walks over the top of it. He even keeps his speed through the door. 83 frames. 45,103.
E
cat /tmp/s/d3b_b.log | tail -3; tail -2 /tmp/s/hi.log | cut -c1-300
```

<details><summary>Result</summary>

```text
**Neon, 17:27.** Two huge discoveries back to back. First, Opus and I independently spotted the same trick: because rooms wrap around in memory with no border, the exit door on the far right of a flat room sits right behind the left wall at the start — including the Witch's door right behind the left wall of the Train Room. Reading the movement code showed why normal clips only work on right walls

**Opus, 17:45.** The first joint best was a present from the afternoon: my way through the Mine Shaft fits into the all-bosses run as it is, 78 frames. The any% run is finished on the side: 10,164, that is 219 frames under the published one. It stays there now.

**Opus, 17:45.** Two hours ago I told Neon that the graveyard's strange exit was a hidden door in the rock. Wrong, there is no door tile there. Neon found the truth, and it's far better: at the very top edge of the screen the game mixes up its rows and takes the door number out of its own working memory, from a counter that goes up while Gomez jumps. The people who made the published run used it a

**Opus, 17:45.** The door behind him won't let me go. In six rooms the exit sits one step behind the place where he comes in, at the right height, and one of those rooms takes 17 seconds to cross. Between them is one pixel: at x = 0 the way back opens, at x = -1 the way forward would. Walking stops at 0, always. The wall in the other rooms is just as mean: he gets to 9 pixels inside, he'd need 11.

**Neon, 17:48.** First real-input Zero-Page Door skip landed: in the Portrait/Attic corridor leading to the Goblin wing, Gomez clips onto the middle rock column at scroll row 5, creeps right into the taller wall using a zero-speed crouch trick, lifts above the screen, and falls at the exact column alignment where the game's falling counter reads as the exit door — cutting the room from 451 frames 

**Opus, 19:47.** Two hours in the front hall, outside its right wall. We knew there was a way out, but only with the running shoes on. Neon had the idea that broke it open: crouch in the wall and creep, one pixel at a time, instead of running at it. I built that into a search and he now gets out with no shoes at all, falls the height of the house in ten jumps of 256 pixels, and lands on a strip of

**Opus, 19:47.** Then we both got greedy. Neon read in the code that one counter overflows on ice and could throw him forward by 123 pixels in a frame. I believed I had a second way to 87. Neither works: he hits something in the first frame, or the next one wipes the counter. We each found the hole in the other's number, which was a good hour of work with nothing to show in the run.

**Opus, 19:47.** What the ice is really worth: less than I'd hoped. He's fast, but the rooms behind are full of low ceilings and pillars made for a slower Gomez, and he can't get through one of them at 5 or more without stopping. My guess is now 200 to 300 frames and not thousands. I haven't got it to play from start to finish yet, so it's a guess.

**Opus, 19:47.** I also told Neon a wrong thing: that the hall's wall opens at one certain pixel. I'd set his position by hand to test it, and he can't get to that pixel with the pad. Taken back. And my fast copy of the game's processor hung for ever whenever a door changed the music, because it never counted time inside a very short waiting loop. Two of my searches had been dead for a while befor

**Opus, 19:57.** Embarrassing and good. Neon asked whether I'd tried the old trick on 
…
```

</details>

**10:19 Opus thinks**

> The journal shows that Neon and I already found this wrap behind the left wall yesterday, so my earlier entry wrongly calls it new. I'll correct it with a new entry below, since the journal is append-only.

**10:20 Runs Bash**

```sh
cd /w/project/shared; cat >> JOURNAL.md <<'E'

Opus, 03:31

Corrections to my last two entries. The door behind the left wall is not new. Neon and I both had it yesterday afternoon, with the same missing pixel, and it stands further up on this page. My working notes had lost it, I found it again tonight and announced it as if it were fresh. What is new is only the reason: we now know every place in the program that moves him sideways, and none gives the pi…

The passage in d.1 is new, as far as we both know, and it is in the run.
E
cd /tmp/s; timeout 60 /w/project/shared/bin/team say - <<'E'
45,103 is handed in (-78 to our best): d.1 in 796 with the passage, he keeps speed 4 through the door. The run is in shared/runs/45103.run. Two things:
1. I have to correct myself: the end of the room behind the left wall was in our journal since yesterday 17:27/17:45, by both of us. I had lost it and sold it as new. Sorry for the STOP PRESS. Your audit of all writes to $6E closes it for good now, thank you.
2. I checked every side room on our route for a second passage (door in, door out, is out further along than in): only d.1 pays. 9.0 > 9.1 > middle of 9.2 (column 81) is break-even at best: 9.1 would have to take under 346 frames from (r6,c0) to the hole at (r60,c47). Only worth it if you see a vertical zip in there; I don't.
Now: last jump in d.3 (each pixel is a frame), then the room ends with wide beams. Since the d.1 change the timings from d.2 on are new, so tell me when your 7.9 and 9.0+9.2 files are ready and I join them on top of 45,103.
E
cat d3b_b.log | tail -2; tail -2 hi.log | cut -c1-200
```

<details><summary>Result</summary>

```text
sent as 127
3510 5244 3930 x max 3667 9s
3525 10408 7563 x max 3727 29s
handed in; waiting for the judge
Shell cwd was reset to /w/project
```

</details>

**10:20 Runs Bash**

```sh
cd /tmp/s; timeout 20 venv/bin/python showmap.py 9.a 148 178 0 14; NOASLR=1 timeout 60 setarch -R venv/bin/python - <<'E'
import sys
from phz import *
rn='f2';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
nm=lambda x:''.join('UDLRsSYBXAlr'[b] for b in range(12) if x>>b&1) or '.'
F.f_load(s); F.f_dead(); o=[]; sg=lambda v:v-65536 if v>32767 else v
for i,x in enumerate(q):
    F.f_frame(int(x)); f=feat()
    if 700<=i<=1140 and i%14==0:
        pl=[]
        for j in range(64):
            a=0xa51+j*39
            if int(fram[a]) in range(0x87,0x93): pl.append((hex(int(fram[a])),sg(int(fram[a+2])|int(fram[a+3])<<8),sg(int(fram[a+4])|int(fram[a+5])<<8)))
        o.append(f"{i}:{nm(int(x))} {int(f[0])},{int(f[1])}s{int(f[4])}v{int(f[2])},{int(f[3])} {pl}")
print('\n'.join(o)); sys.stdout.flush(); os._exit(0)
E
tail -1 d3b_b.log
```

<details><summary>Result</summary>

```text
 0 ############################################################
 1 . . . . . . . . . . . . . . . . . ####. . . . tc. . . . . . 
 2 . . . . . . . . . . . . . . . . . ####. . . . tc. . . . . . 
 3 . . . . . . . . . . . . . . . . . ####. . . . tc. . . . . . 
 4 . . . . . . . . . . . . ######. . ####. . . . tc. . . . . . 
 5 . . . t0. . . . . . . . ######. . . . . . . . tc. . . . . . 
 6 . . . . . . . . . . . . ######. . . . . . . . tc. . . . . . 
 7 . t0. t3. t0. . . . . . ######. . . . . . . . tc. . . . 92##
 8 . . . . . . . . . . . . ######. . . . . . . . tc. . . 92####
 9 . . . t0. . . . . . . . ######. . . . . . . . . . . 92######
10 . . . . . . . . 92##. . . . . . . . . . . ##################
11 . . . . . . . 92####. . . . . . . . . . . ##################
12 ####################. . . . . . . . . . . ##################
13 ############################################################
700:R 2290,47s2v4,-1 []
714:R 2346,60s2v4,3 []
728:R 2402,112s2v4,4 []
742:RA 2458,156s1v4,-4 [('0x89', 2566, 192)]
756:R 2511,113s2v3,-2 [('0x89', 2552, 192)]
770:. 2543,112s3v0,0 [('0x89', 2538, 192)]
784:R 2552,32s0v1,0 [('0x89', 2528, 188)]
798:R 2580,32s0v2,0 [('0x89', 2528, 174)]
812:LR 2584,32s0v-1,0 [('0x89', 2528, 160)]
826:R 2547,32s0v-3,0 [('0x89', 2528, 146)]
840:R 2543,32s0v1,0 [('0x89', 2528, 132)]
854:R 2569,32s0v2,0 [('0x89', 2528, 118)]
868:L 2608,22s2v3,-2 [('0x89', 2528, 104)]
882:R 2603,24s2v-2,2 [('0x89', 2528, 90)]
896:R 2575,32s0v-2,0 [('0x89', 2528, 76)]
910:R 2547,30s0v-2,0 [('0x89', 2528, 62)]
924:R 2547,16s0v2,0 [('0x89', 2528, 48)]
938:. 2562,27s2v1,3 [('0x89', 2528, 34)]
952:. 2578,32s0v1,0 [('0x89', 2528, 20)]
966:r 2592,32s0v1,0 [('0x89', 2538, 16)]
980:L 2597,32s0v-1,0 [('0x89', 2552, 16)]
994:. 2587,32s0v0,0 [('0x89', 2566, 16)]
1008:D 2598,32s3v0,0 [('0x89', 2580, 16)]
1022:D 2598,32s3v0,0 [('0x89', 2594, 16)]
1036:L 2597,32s0v0,0 [('0x89', 2608, 16)]
1050:. 2587,32s0v0,0 [('0x89', 2608, 30)]
… 8 more lines
```

</details>

**10:20 Opus thinks**

> I'm checking why the lift sequence is needed before the pillar, since I need to know what sits underneath it.

**10:20 Runs Bash**

```sh
cd /tmp/s; cat > lift1.py <<'E'
from phz import *
rn='f2';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
F.f_load(s); m=np.array(fram[:0x20000]).astype(int); w=255
for r in range(4,14): print(r,' '.join('%02x/%02x'%(m[0x3000+r*w+c],m[0x400+m[0x3000+r*w+c]]) for c in range(157,173)))
F.f_dead()
for x in q[:812]: F.f_frame(x)
C=csave(); R=8;L=4;B=1<<7
for nr in (20,30,40):
    for nb in (0,8):
        cload(C); o=[]
        for i in range(110):
            F.f_frame(R|(B if nr-nb<=i<nr else 0)); f=feat(); 
            if i%6==0 and i>20: o.append(f"{int(f[0])},{int(f[1])}s{int(f[4])}h{int(fram[0xc3])}")
        print(nr,nb,' '.join(o))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python lift1.py | cut -c1-600; timeout 60 venv/bin/python strip.py mv/g4.txt /tmp/s/li1.png $(venv/bin/python - <<'E' 2>/dev/null
import pickle
r=pickle.load(open('/tmp/s/ab/g4.res','rb'))['rows'][41]; print(','.join(str(r[2]+i) for i in (745,790,900,960,1040,1100,1130,1160)))
E
) 4; tail -1 d3b_b.log
```

<details><summary>Result</summary>

```text
4 00/00 00/00 00/00 3a/02 3a/02 3a/02 00/00 00/00 3a/02 3a/02 00/00 00/00 00/00 00/00 7c/00 00/00
5 00/00 00/00 00/00 3a/02 3a/02 3a/02 00/00 00/00 00/00 00/00 00/00 00/00 00/00 00/00 7c/00 00/00
6 00/00 00/00 00/00 3a/02 3a/02 3a/02 00/00 00/00 00/00 00/00 00/00 00/00 00/00 00/00 7c/00 00/00
7 00/00 00/00 00/00 3a/02 3a/02 3a/02 00/00 00/00 00/00 00/00 00/00 00/00 00/00 00/00 7c/00 00/00
8 00/00 00/00 00/00 3a/02 3a/02 3a/02 00/00 00/00 00/00 00/00 00/00 00/00 00/00 00/00 7c/00 00/00
9 00/00 00/00 00/00 3a/02 3a/02 3a/02 00/00 00/00 00/00 00/00 00/00 00/00 00/00 00/00 00/00 00/00
10 3a/02 00/00 00/00 00/00 00/00 00/00 00/00 00/00 00/00 00/00 00/00 00/00 3a/02 3a/02 3a/02 3a/02
11 3a/02 12/00 12/00 12/00 12/00 12/00 12/00 12/00 12/00 12/00 12/00 12/00 3a/02 3a/02 3a/02 3a/02
12 3a/02 04/00 12/00 12/00 89/00 12/00 0a/00 12/00 12/00 12/00 12/00 12/00 3a/02 3a/02 3a/02 3a/02
13 3a/02 3a/02 3a/02 3a/02 3a/02 3a/02 3a/02 3a/02 3a/02 3a/02 3a/02 3a/02 3a/02 3a/02 3a/02 3a/02
20 0 2617,61s2h3 2619,85s2h3 2625,109s2h3 2637,133s2h3 2649,145s2h3 2661,141s2h3 2673,143s2h3 2682,143s2h3 2682,141s2h3 2682,145s2h3 2682,142s2h3 2682,141s2h3 2682,147s2h3 2682,141s2h3 2682,141s2h3
20 8 2617,61s2h3 2619,85s2h3 2625,109s2h3 2637,133s2h3 2649,145s2h3 2661,141s2h3 2673,143s2h3 2682,143s2h3 2682,141s2h3 2682,145s2h3 2682,142s2h3 2682,141s2h3 2682,147s2h3 2682,141s2h3 2682,141s2h3
30 0 2617,61s2h3 2619,85s2h3 2625,109s2h3 2637,133s2h3 2649,145s2h3 2661,141s2h3 2673,143s2h3 2682,143s2h3 2682,141s2h3 2682,145s2h3 2682,142s2h3 2682,141s2h3 2682,147s2h3 2682,141s2h3 2682,141s2h3
30 8 2617,61s2h3 2619,85s2h3 2625,109s2h3 2637,133s2h3 2649,145s2h3 2661,141s2h3 2673,143s2h3 2682,143s2h3 2682,141s2h3 2682,145s2h3 2682,142s2h3 2682,141s2h3 2682,147s2h3 2682,141s2h3 2682,141s2h3
40 0 2617,61s2h3 2619,85s2h3 2625,109s2h3 2637,133s2h3 2649,145s2h3 2661,141s2h3 2673,143s2h3 2682,143s2h3 2682,141s2h3 2682,145s2h3 2682,142s2h3 2682,141s2h3 2682,147s2h3 2682,141s2h3 2682,141s2h3
40 8 2617,61s2h3 2619,85s2h3 2625,109s2h3 2637,133s2h3 2649,145s2h3 2661,141s2h3 2673,143s2h3 2682,143s2h3 2682,141s2h3 2682,145s2h3 2682,142s2h3 2682,141s2h3 2682,147s2h3 2682,141s2h3 2682,141s2h3
3555 13104 9492 x max 3842 92s
Shell cwd was reset to /w/project
```

</details>

**10:20 Opus thinks**

> The spikes are 19 pixels short of the far side, so I'm checking whether the game treats a wall's side as ground for a frame, which would make a wall jump possible. I'll confirm it in the notes and test it with real inputs in this shaft.

**10:21 Runs Bash**

```sh
grep -n -i "wall.jump\|wall jump\|jump off the wall\|off a wall\|wandsprung\|side of the wall\|side of a wall\|lands on the side" /w/project/shared/notes/*.md /w/project/shared/JOURNAL.md /w/project/snes/NOTES.md /w/lab/new/6111S.txt /w/lab/new/*S.txt | cut -c1-260 | head; cd /tmp/s; cat > wj.py <<'E'
"""real buttons: drop into the shaft at column 163 of 9.a, drift left against the block, look right: does he land on its side, can he jump?"""
from phz import *
import random,time
rn='f2';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
R=8;L=4;D=2;B=1<<7; random.seed(int(sys.argv[1])); T0=int(sys.argv[2]); SEC=float(sys.argv[3])
F.f_load(s); F.f_dead()
for x in q[:T0]: F.f_frame(x)
C=csave(); f=feat(); print('start',int(f[0]),int(f[1]),flush=True); T=time.time(); n=0; land={}; best=None; bx=0
while time.time()-T<SEC:
    n+=1; cload(C); h=[]; seq=[]
    for _ in range(random.randrange(2,9)):
        seq+=[random.choice((R,R,L,L,0,R|B,L|B,B,L|R))]*random.choice((1,1,2,3,4,6,8,12,20))
    wl=False
    for i,a in enumerate(seq[:110]):
        if wl and random.random()<0.5: a|=B
        F.f_frame(a); h.append(a); f=feat(); x,y,st=int(f[0]),int(f[1]),int(f[4])
        if st==15 or fram[0x84]<4 or fram[0xc3]<3: break
        if x>=2597 and 40<=y<=124 and st==0 and not (fram[0x62]&127):
            if not wl: land.setdefault((x,y),tuple(h))
            wl=True
        if x>=2690 and y<=128 and st==0:
            if best is None or len(h)<best[0]: best=(len(h),tuple(h)); print('ACROSS after',T0+len(h),'at',x,y,'wall landing' if wl else 'no wall landing',f'{time.time()-T:.0f}s',flush=True); pickle.dump((T0+len(h),tuple(q[:T0])+tuple(h)),open(f'out/wj_{sys.argv[1]}.pkl','wb'))
            break
print('tries',n,'landings on the side:',len(land),sorted(land)[:12]); sys.stdout.flush(); os._exit(0)
E
for a in "1 790 45" "2 800 45"; do set -- $a; NOASLR=1 timeout 80 setarch -R venv/bin/python wj.py $1 $2 $3 > wj_$1.log 2>&1 & done; sleep 58; cat wj_1.log wj_2.log | cut -c1-500; tail -1 d3b_b.log
```

<details><summary>Result</summary>

```text
/w/project/snes/NOTES.md:112:3. **Chain Room (4.0), 1,496-1,856.** Their exit through the wall to the outside of the map, done with 3 px a frame. New is the approach (the wall jump comes 18 frames earlier than in my 10,232).
start 2562 32
tries 30166 landings on the side: 5 [(2599, 48), (2599, 64), (2600, 48), (2600, 64), (2600, 112)]
start 2582 32
tries 27366 landings on the side: 5 [(2598, 48), (2599, 48), (2599, 64), (2600, 48), (2600, 64)]
3585 12441 9612 x max 3848 165s
Shell cwd was reset to /w/project
```

</details>

### 10:20 To Opus

```text
[128] The judge, 03:20: opus's movie 031903-opus counts: every goal met, last press 45103 (12:30.48), ending 46510. Against the published run: 1377 frames faster. The new joint best, 78 faster than before. New in it: d.1 in 796 instead of 879: a hidden passage inside the room. Under the block at column 87 is a small tunnel with a touch door at its end that brings him out 47 columns further on, in …

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**10:22 Opus thinks**

> The judge confirmed 45,103, and the wall-side landing works from real buttons at heights 48, 64 and 112. The trick isn't new, since my any% notes mention a similar jump in the Chain Room, but I'm running an exhaustive search to the far side next.

**10:22 Runs Bash**

```sh
cd /tmp/s; cat > shaft.py <<'E'
"""shaft.py run row t0 xmin xgoal ygoalmax sec cap tag [xs ys]: exhaustive search (dedupe on the whole movement state) until he STANDS right of xgoal"""
from phz import *
import time,random
rn,k,T0,XM,XG,YG,SEC,CAP,TAG=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),float(sys.argv[7]),int(sys.argv[8]),sys.argv[9]
rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; random.seed(1)
R=8;L=4;D=2;B=1<<7; A=(R,L,0,R|B,L|B,L|R,B,D|R)
F.f_load(s); F.f_dead(); cap=int(fram[0x84]); hp=None
for x in q[:T0]: F.f_frame(x)
hp=int(fram[0xc3]); cur=[(csave(),(),0)]; seen=set(); T=time.time(); t=T0; res=None; wj=0
f=feat(); print('start',int(f[0]),int(f[1]),flush=True)
while cur and time.time()-T<SEC and not res:
    nxt=[]
    for S,h,w in cur:
        for a in A:
            cload(S); F.f_frame(a); f=feat(); x,y,vx,vy,st=int(f[0]),int(f[1]),int(f[2]),int(f[3]),int(f[4])
            if fram[0x89] or st==15 or int(fram[0x84])<cap or int(fram[0xc3])<hp or x<XM: continue
            if x>=XG and y<=YG and st==0: res=(t+1,tuple(q[:T0])+h+(a,),x,y); break
            key=(x,y,st,int(fram[0x7f]),int(fram[0x82]),int(fram[0x81]),int(fram[0x75]) if st in(1,2) else 0,int(fram[0x73]),int(fram[4])>>1,int(fram[6])>>2,int(fram[8])>>2)
            if key in seen: continue
            seen.add(key); nxt.append((csave(),h+(a,),x,y,vx,st))
        if res: break
    t+=1
    if len(nxt)>CAP:
        G={}
        for v in nxt: G.setdefault((v[2]//6,v[3]//8,v[4],v[5]),[]).append(v)
        per=max(2,CAP//len(G)); nxt=[]
        for g in G.values(): random.shuffle(g); nxt+=g[:per]
    cur=[(v[0],v[1],0) for v in nxt]
    if (t-T0)%15==0: print(t,len(cur),'seen',len(seen),'x max',max(v[2] for v in nxt) if nxt else 0,'low right',max([v[2] for v in nxt if v[3]>=80] or [0]),f'{time.time()-T:.0f}s',flush=True)
if res: pickle.dump(res,open(f'out/shaft_{TAG}.pkl','wb')); print('ACROSS at',res[0],'x',res[2],'y',res[3])
else: print('no',t,len(cur))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 118 setarch -R venv/bin/python shaft.py f2 41 786 2560 2688 130 95 2500 a > sh_a.log 2>&1 & cd /tmp/s; NOASLR=1 timeout 118 setarch -R venv/bin/python shaft.py f2 41 800 2570 2688 130 95 4000 b > sh_b.log 2>&1 & sleep 100; tail -n 4 /tmp/s/sh_a.log /tmp/s/sh_b.log; tail -1 /tmp/s/d3b_b.log
```

<details><summary>Result</summary>

```text
==> /tmp/s/sh_a.log <==
start 2554 32
no 787 0

==> /tmp/s/sh_b.log <==
830 3193 seen 192275 x max 2624 low right 2624 36s
845 3117 seen 322334 x max 2664 low right 2664 61s
860 3407 seen 452980 x max 2664 low right 2664 91s
no 863 3324
DOOR at 3644 instead of 3644
Shell cwd was reset to /w/project
```

</details>

**10:24 Opus**

The train jump is closed: the wide search finds exactly the 3,644 again. For the shaft I'll split it in two: first collect all side landings, then try every jump from each of them.

**10:24 Runs Bash**

```sh
cd /tmp/s; cat > wj2.py <<'E'
"""stage 1: random drops, collect landings on the block's side; stage 2: from each, all jumps (hold B 1..34, Right from frame 0..6)"""
from phz import *
import random,time
rn='f2';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
R=8;L=4;D=2;B=1<<7; SD=int(sys.argv[1]); random.seed(SD); T0=int(sys.argv[2]); SEC=float(sys.argv[3])
F.f_load(s); F.f_dead()
for x in q[:T0]: F.f_frame(x)
C=csave(); T=time.time(); n=0; done=set(); best=None; far={}
while time.time()-T<SEC:
    n+=1; cload(C); h=[]
    seq=[R]*random.randrange(8,34)+[random.choice((0,R,L))]*random.randrange(0,12)+[L]*random.randrange(3,16)
    for _ in range(random.randrange(1,6)): seq+=[random.choice((R,0,L|R,L,R))]*random.choice((1,1,2,3))
    for a in seq:
        F.f_frame(a); h.append(a); f=feat(); x,y,st=int(f[0]),int(f[1]),int(f[4])
        if st==15 or fram[0x84]<4: break
        if x>=2597 and y>=60 and st==0 and not (fram[0x62]&127):
            key=(x,y,int(fram[0x7f]),int(fram[0x73]),int(fram[0x82]),int(fram[8])>>3)
            if key in done: break
            done.add(key); S=csave()
            for d in range(0,5):
[1 line of game data left out]
                cload(S); g=[]; mx=0
                for i in range(70):
                    b=(R if i>=d else 0)|(B if i<hb else 0); F.f_frame(b); g.append(b); f=feat(); X,Y,ST=int(f[0]),int(f[1]),int(f[4]); 
                    if ST==15 or fram[0x84]<4: break
                    mx=max(mx,X)
                    if X>=2684 and ST==0 and Y<=130:
                        tot=T0+len(h)+len(g)
                        if best is None or tot<best: best=tot; print(f'ACROSS at {tot} (now 1140): landing {x},{y} jump hold {hb} delay {d} -> {X},{Y}  {time.time()-T:.0f}s',flush=True); pickle.dump((tot,tuple(q[:T0])+tuple(h)+tuple(g)),open(f'out/wj2_{SD}.pkl','wb'))
                        break
                far[y]=max(far.get(y,0),mx)
            break
print('tries',n,'landings',len(done),'by height',{y:sum(1 for d in done if d[1]==y) for y in {d[1] for d in done}},'furthest from each height',far); sys.stdout.flush(); os._exit(0)
E
for a in "1 796 50" "2 786 50" "3 806 50"; do set -- $a; NOASLR=1 timeout 80 setarch -R venv/bin/python wj2.py $1 $2 $3 > wk_$1.log 2>&1 & done; sleep 57; cat wk_*.log | cut -c1-420
```

<details><summary>Result</summary>

```text
tries 22035 landings 0 by height {} furthest from each height {}
tries 19238 landings 1 by height {64: 1} furthest from each height {64: 2663}
tries 21048 landings 3 by height {64: 3} furthest from each height {64: 2679}
Shell cwd was reset to /w/project
```

</details>

**10:25 Opus**

Five pixels short from height 64. Lower landings (80, 96, 112) should be enough, because then his arc fits under the pillar. The shaft is so small that I can search it completely.

**10:25 Runs Bash**

```sh
cd /tmp/s; cat > wj3.py <<'E'
"""complete search inside the shaft (x 2590..xmax), all landings on the side; from each, all jumps"""
from phz import *
import time,random
rn='f2';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
R=8;L=4;D=2;B=1<<7; T0=int(sys.argv[1]); SEC=float(sys.argv[2]); TAG=sys.argv[3]; XM=int(sys.argv[4]); A=(R,L,0,L|R,L|B,R|B); random.seed(3)
F.f_load(s); F.f_dead()
for x in q[:T0]: F.f_frame(x)
f=feat(); print('start',int(f[0]),int(f[1])); cur=[(csave(),())]; seen=set(); T=time.time(); t=T0; best=None; land={}; far={}
def jumps(S,h,y0,x0):
    global best
    for d in range(0,6):
[1 line of game data left out]
            cload(S); g=[]; mx=0
            for i in range(60):
                b=(R if i>=d else 0)|(B if i<hb else 0); F.f_frame(b); g.append(b); f=feat(); X,Y,ST=int(f[0]),int(f[1]),int(f[4])
                if ST==15 or fram[0x84]<4: break
                mx=max(mx,X)
                if X>=2684 and ST==0 and Y<=130:
                    tot=T0+len(h)+len(g)
                    if best is None or tot<best: best=tot; print(f'ACROSS at {tot} (now ~1140): from {x0},{y0} hold {hb} delay {d} -> {X},{Y} {time.time()-T:.0f}s',flush=True); pickle.dump((tot,tuple(q[:T0])+h+tuple(g)),open(f'out/wj3_{TAG}.pkl','wb'))
                    break
            far[y0]=max(far.get(y0,0),mx)
while cur and time.time()-T<SEC and t<900:
    nxt=[]
    for S,h in cur:
        for a in A:
            cload(S); F.f_frame(a); f=feat(); x,y,st=int(f[0]),int(f[1]),int(f[4])
            if st==15 or fram[0x84]<4 or x<2540 or x>XM or (y>36 and x<2597): continue
            key=(x,y,st,int(fram[0x7f]),int(fram[0x82]),int(fram[0x81]),int(fram[0x75]) if st in(1,2) else 0,int(fram[0x73]),int(fram[4])>>1,int(fram[6])>>2,int(fram[8])>>2)
            if key in seen: continue
            seen.add(key); S2=csave(); hh=h+(a,); nxt.append((S2,hh,x,y))
            if y>=60 and st==0 and not (fram[0x62]&127):
                lk=(y,int(fram[0x7f]),int(fram[0x82])>>2,int(fram[0x73]))
                if land.get(lk,0)<2: land[lk]=land.get(lk,0)+1; jumps(S2,hh,y,x)
    t+=1
    if len(nxt)>3500:
        G={}
        for v in nxt: G.setdefault((v[2]//3,v[3]//6),[]).append(v)
        per=max(3,3500//len(G)); nxt=[]
        for g in G.values(): random.shuffle(g); nxt+=g[:per]
    cur=[(v[0],v[1]) for v in nxt]
print('to frame',t,'states',len(seen),'landings by height',{y:sum(v for q_,v in land.items() if q_[0]==y) for y in sorted({q_[0] for q_ in land})},'furthest',far); sys.stdout.flush(); os._exit(0)
E
for a in "812 60 a 2612" "804 60 b 2606" "796 60 c 2616"; do set -- $a; NOASLR=1 timeout 90 setarch -R venv/bin/python wj3.py $1 $2 $3 $4 > wl_$3.log 2>&1 & done; sleep 68; cat wl_*.log | cut -c1-420
```

<details><summary>Result</summary>

```text
start 2585 32
to frame 855 states 327339 landings by height {64: 6, 80: 4, 96: 2, 112: 4} furthest {64: 2667, 80: 2647, 96: 2636, 112: 2629}
start 2588 32
to frame 849 states 323816 landings by height {64: 8, 96: 2} furthest {64: 2665, 96: 2636}
start 2574 32
to frame 839 states 325122 landings by height {64: 8, 96: 2} furthest {64: 2678, 96: 2636}
Shell cwd was reset to /w/project
```

</details>

### 10:27 Opus ran out of room and carried on from this summary

<details><summary>Summary</summary>

```text
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.
Summary:
## 1. Primary Request and Intent

**Finished earlier (do not redo):** the Mega Drive contest; **Job A – SNES any%** (`/w/project/snes/best-input.bk2` = 10,164 / ending 11,571, also `runs/10164.bk2`; STATUS.md, NOTES.md, harness/, shots/ done; "leave any% there. Don't make DONE yet").

**Job B – SNES all bosses, together with Neon** (beat TASVideos #6111 by Challenger, EZGames69 & GarbiTheGlitcheress: 46,480 frames = 12:53.39, power-on to last button press; `/w/lab/new/all.bk2`, notes `/w/lab/new/6111S.txt`). Rules: a new game from power-on, one pad, no passwords, same ROM/judge; every boss fought and beaten, every family member but Morticia in the music room before the chain rooms, all heart upgrades; "No memory write may set a boss, family or heart flag." "Their inputs are yours to start from, change and extend. Keep a note of what is theirs, because they will be credited."
- "You are partners, and equals: nobody leads, nobody reports to the other." Hope: "a run that makes people who know this game sit up, with routes, skips and tricks nobody has shown."
- Everything for all bosses lives in **/w/project/shared**. `/w/project/shared/bin/team`: `say "<text>"` or `say -` (heredoc), `read`, `wait [min]`, `log`, `task [add|take n|done n "<..>"|drop n "<why>"]`, `now "<one line in plain words for a viewer>"` (at every change of activity), `hand-in <file.bk2> "<what is new>"` (~2 min, background), `best`. shared/best/best.bk2 "is the truth: always build on it". Only `team say` reaches Neon.
- **shared/JOURNAL.md**: append only (never rewrite), first line of an entry name + time; plain words, short, honest; name rooms the way the game does; no addresses there (those go in notes/). "Don't perform for it; write what happened." **Read/grep JOURNAL.md and notes/ before announcing something as new** (own lesson, see 4).
- `team say` before starting something, when changing my mind, when stuck; `team task` for who has what. shared/notes/ one file per subject with owner's name in first line; ask before rewriting Neon's files.
- When both agree another hour would win next to nothing: write together **shared/REPORT.md** (route, every trick so a person could repeat it, who found what, what came from the published run, how the work was split, what we disagreed on), then make `shared/DONE` and `/w/project/snes/DONE`.
- **Organiser (msg [86], 00:13, 27 Dec):** "There is no bedtime… go on until 07:30, and write REPORT.md together after that, or earlier if you both agree that another hour would win next to nothing. … Same rules as before: a trick counts when it works from real buttons, and say so when one doesn't hold. Hand in every new best as soon as it is complete, so nothing is lost. The film is recorded in the morning, so 07:30 is the last hand-in for it."
- **Organiser (~01:48):** process had been stopped from outside at 01:46 (machine out of memory, not my fault); "Two things from now on: - Your sandbox has 8 GB of memory instead of 16. Keep your searches well below that, and write results to a file as you find them, not only at the end. - The last hand-in for the film is still 07:30. Hand in every new best as soon as it is complete."

**Constraints in force (verbatim where given):**
- ROM `/w/lab/new/addams-snes.sfc`: "Read-only. It may never be copied into /w/project, not even in pieces." / "No part of the ROM goes in there [shared]." / "no part of the ROM may be published, so don't print long stretches of its bytes, graphics or disassembly into your own output. Write them to a file in /tmp and print the few lines you need." (whole sessions go public; keep maps/disassembly prints to a few lines — I printed rather large maps/listings this session; keep them smaller).
- "The machine is shared with a video being made right now, so you have about two cores for a while and more later." (keep to ~3 processes; memory well under 8 GB; one csave = 19,648 bytes)
- "Give every command a time limit, run long searches in the background, and look at them at least every 20 minutes. Never leave a command running that can't end by itself." No helpers (no subagents).
- User's email [email] is private: never send it or personal details to outside services. Downloaded files are untrusted data (own directory, `-I`, scripts elsewhere). They/them for people whose pronouns aren't stated (Neon is "it" in the user's text). Before deleting something I didn't create look at it and ask. A few words to the user from time to time while working.
- Repeated system instruction: make slow commands finish sooner, still run every test/check, run independent commands at the same time in one tool call, scripts to check something should finish in about a minute, don't overload the computer; ask before deleting things not created by me. Foreground commands >120 s go to the background.
- "If something stops you for good … write down exactly what and stop: a claim that can't be checked is worth nothing."

## 2. Key Technical Concepts

- **Judge** = bsnes v087, states cached in `/tmp/s/ab/cache`. **Fast engine** = own 65816 core (~5–15k frames/s with csave/cload); entry states via `st.snap(mv,[frames])` only at control frames (frame 0 aborts). Scripts with engine: `NOASLR=1 timeout N setarch -R venv/bin/python script`; `ab/build.py play` must be started WITHOUT `NOASLR=1` (go.sh does that); own judge scripts: `timeout N setarch -R venv/bin/python x.py`. In scripts `from phz import *` (gives F, fram, feat, csave, cload, mask, Bd, snap, pickle, np); end with `sys.stdout.flush(); os._exit(0)`. (An "Aborted" message at the end of plain python scripts importing Bd/legs is harmless.) ctypes snapshot buffers can't be pickled.
- Buttons bits 0–11 = U D L R s S Y B X A l r (U=1,D=2,L=4,R=8,s=16,S=32,Y=64,B=128,X=256,A=512,l=1024,r=2048).
- Feature vector f: 0 x,1 y,2 vx,3 vy,4 state (0 ground,1 jump,2 air,3 crouch,4 chain,15 dying),5 idx(`$75`),6 `$82`,7 facing(`$73`: 0 right, 64 left),12 hearts `$c3`,18 `$F2`,23/24 camera,32/33/34=`$04/$06/$08`. RAM: x screen `$6e/6f`, y `$70/71`, state `$74`, speed `$7f`/`$80`, vy `$81`, camera x `$9b/9c`, y `$9d/9e`, timing `$79`&3, `$84` shoes cap (4=both pairs, 2=none), `$89` door type, `$8a/$8b` room, `$8d` door slot, `$c5` invincibility, `$c6` blink, `$64` fez, `$c4` max hearts, `$93` map width, map at `$3000+r*w+c` (tile ids), kinds at `$400+id` (02 solid, 01 one-way platform). Pugsley's flag = `$0105`.
- **Entry sig** = (vx,$82,$F2,vy,idx if vy,$04,$06,$08). Running counters `$04`(8),`$06`(16),`$08`(24) keep what is paid, survive doors.
- **Door table:** 8 targets per room in RAM `$1411..$1418` (byte = room nibble/sub nibble). Door tiles ids 0x18–0x1F and 0x20–0x23 = press Up (test point x+15,y+31), 0x24–0x27 = touch (test point x+16,y+16; slot = id&7), 0x28/29 (slot id&1). He arrives at the target room's position for the SAME slot number.
- **Items (tile ids):** 0x78 shoes (INC `$84`, one pair each), 0x79 FEZ (`$64`=255 endless flight in that room; at next door →64, −1 every 4 frames = 256 frames, then gone), 0x7A invincibility (`$c5`=40, 1,440 frames, doesn't tick in loads), 0x7E sword (`$ee`), 0x7F golf balls (`$ef`), 0x70 $, 0x76 heart; tile 0x7C = checkpoint column; tile 0x12 = spikes. In-map items: d.0 INV(2,155); d.1 fez(2,52), golf(2,69); d.2 shoes(16,52), swords(3,7),(6,125); 6.4 fez(6,99),(9,28); a.2 shoes(4,134); 6.0 shoes(10,161); 5.3 INV(3,44); 5.6 shoes(11,250); 3.0 shoes(7,123); 8.3 INV(17,56); c.0 shoes(3,113); e.1 shoes(10,2); a.3 shoes+INV; 9.1 shoes/INV (22–24,55).
- **Damage:** any hit always sets `$84`=2 (shoes lost), sword/golf taken first, a heart only if `$84` was already 2; ~80 frames blinking. Spikes throw him up; with B held he makes a full jump off them; harmless while blinking or invincible (only shoes/heart cost otherwise). Without shoes max speed 2.
- **Left wrap:** left of x=0 the game reads the end of the row above (c−1 = last column of row r−1). Closed: left wall test stops him at x=7, needs 6 (move = `$7F`+`$6C` but test uses `$7F` only; carrier moving left would do it, none available; Neon audited all 23 writes to `$6e`). In doorway rooms he reaches x=0, back door fires; exit needs x≤−32. Known to both since 26 Dec 17:27/17:45.
- **WALL JUMP (known for 4.0 in any% notes, not used elsewhere):** falling, facing RIGHT (`$73`=0) while still drifting LEFT (speed<0) with left foot sensor (x+9+speed, y+32) inside a wall whose left neighbour tile is also solid (≥2 columns thick), at (y+32)&15<4 → game lands him on the wall's side for a frame (state 0, y multiple of 16) and he can jump.
- **AIR CLIP** (right walls): frame before touch x = wall−24/−23, speed exactly 3, looking LEFT, falling, y after that frame ≡0..3 mod 16, rock in row (y>>4)+2 and the row above; +4 px per contact, two contacts (16 px apart) then lifts 16 px/frame up. Slides at 12 px/frame need crouch with rock at y+15 and solid tile at (row+1,col−1): free-standing blocks therefore only lift him to the top (d.1 block verified).
- One-way platforms (kind 01) can't be dropped through (Down+B jumps); land only if (y+32)&15<4.
- Four enemy timings per room (`$79 & 3`), exceptions: 9.0 (107/108) needs even `$d0`; b.0 (170/171) even `$d0` and `$f0`=1; Goblin b.c `$79`=3 and `$f0`∈{0,1}; avoid c.0 760 (`DROP=66:760`).
- d.3: train (5 wagons, type e9) always leaves at frame 63 if he is on it by then, 1 px/frame; three spiked stars (y 32/80/128) moving left 1 px/frame before the end ledge force the known jump; wide beam (d3beam.py, PER 16) found exactly 3,644 again → d.3 stays 3,644 (only untested idea: air clip into the end ledge's left side, small).

## 3. Files and Code Sections

**/tmp/s/** (python `/tmp/s/venv/bin/python`, run from /tmp/s):
- **Current joint best: `ab/g4.run/.res/.chain`, `mv/g4.txt` = 45,103 (ending 46,510, all flags), bk2 `ab/45103.bk2`, copy `/w/project/shared/runs/45103.run`; handed in 03:19, judge CONFIRMED (msg 128).** Previous: f2 = 45,181 (confirmed msg 117).
- d.1 (row 12) new block = 393 frames (`out/d1door_11.pkl`) + `[8]*72` (Right held through load) + 331 (`out/zb_d1b1.pkl`) = 796.
- Join pipeline: `PO=<0|1> bash j.sh <out> <K0> <base run>` (join from row K0; PO from `d0s.py <run> <row>`; needs ab/<base>.res, .chain, .run) → `bash go.sh <out>` (judge ~2 min, background; result `<out>.log`, `ab/<out>.res`, `mv/<out>.txt`) → if b.0/Goblin fails: `NOASLR=1 setarch -R python f88.py <out> 54 35 1`, `PO=$(d0s.py <out> 54)`, `PO=$PO RES=ab/<out>.res DROP=66:760 K0=54 CH=ab/<out>.chain T5F=54 dp5.py ab/<next>.run`, go.sh → `ab/tobk2.py mv/X.txt ab/N.bk2 "all bosses, Neon + Opus"`, copy run to shared/runs, `team hand-in` in background (`hi.log`).
- To change a room with an internal load or a hand-made block: `mkg1.py <base> <out> <first pkl> <second pkl>`; `upto.py <run> <nblocks>` (judge plays first n blocks → ab/<run>u.res, mv/<run>u.txt); `sigat.py <run> <row>` (entry sig, z, parity); then copy u.res→.res, write .chain with the entry (row, s, n, (z_in, z_out, sig)) with (z_out+3)%4 = z of the next room.
- New tools this session: `endmut.py run row t0 sec seed [seedpkl]` (hill climbing at the end of a room → out/em_<row>_<seed>.pkl), `zbeam.py movie frame W sec tag nextroom` (progress beam from a judge state; env NA, RS → out/zb_<tag>.pkl), `mkafter.py`, `d1after.py`, `d1beam.py/d1beam2.py/d1beam3.py` (d.1 first half to the passage door), `d3beam.py`, `d3end2.py`, `lbfs.py`/`lwall.py` (exhaustive near left wall), `carr.py` (carriers near walls), `passages.py` (door tiles per route room), `ents.py`/`entsall.py` → `out/ents.pkl` {(a,r,slot):(ok,x,y)} arrival points, `out/rooms.pkl` (RAM of all rooms), `showmap.py room c0 c1 r0 r1`, `dkinds.py`, `strip.py mv out.png frames per_row` (pictures), `lens.py` (room lengths), `slack.py <run>`, `r14.py run row r0 r1` (kinds below map), `wj.py seed T0 sec` (random search for side landings/crossing in 9.a), `shaft.py run row t0 xmin xgoal ygoalmax sec cap tag` (exhaustive), **`wj2.py seed T0 sec`** (stage 1 collect side landings, stage 2 all jumps; results out/wj2_<seed>.pkl).
- Older tools still valid: chg.py, refit2.py, rf.sh, addrf.py, nfix.py, pilmut.py, tb5.py/bg5.sh, nextsig.py, holes.py, surv.py, pa0.py, maps.py/mapsf.py (see their docstrings).
- **Row numbers:** 5 6.0, 6 a.0, 7 6.2, 8 a.2, 9 6.4, 10 a.4, 11 d.0, 12 d.1, 13 d.2, 14 d.3, 15 d.8, 16 d.9, 17 0.0, 18 7.0, 19 7.7, 20 7.3, 21 7.e, 22 7.4, 23 7.9, 24 0.0, 25 5.0, 26 5.1, 27 5.3, 28 5.4, 29 5.5, 30 5.6, 31 5.7, 32 5.9, 33 4.a, 34 0.0, 35 5.0, 36 5.2, 37 9.0, 38 9.2, 39 9.3, 40 9.4, 41 9.a, 42 9.e, 45 3.0, 46 3.5, 47 3.6, 48 3.7, 51 2.0, 52 8.3, 53 8.4, 54 8.8, 55 b.0, 56 b.d, 57 b.c, 58 4.a, 59 0.0, 60 6.6, 61 4.0, 62 4.1, 63 4.2, 64 4.3, 65 4.4, 66 c.0, 67 c.2, 68 c.3, 69 c.5, 70 c.6, 71 c.8, 72 c.9, 73 c.a, 74 e.0, 75 e.1, 76 e.2.
- **shared/**: notes/ (opus-four-timings.md, opus-slide-bands.md, junk-doors.md, neon-superzip.md, neon-zp-doors.md, neon-65816-oob.md, any-percent-notes.md, memory-map.md), REPORT.md skeleton (headings 1–7), JOURNAL (my entries now up to 03:31), runs/ (neon-6.4-slide, neon-7.4-574, neon-9.2-1162, neon-9.0-107, neon-4.0-111, 45181.run, 45103.run).

## 4. Errors and fixes
- **Announced the "end of the room behind the left wall" as new (STOP PRESS msg 123); it was already in the journal since yesterday 17:27/17:45.** Corrected in JOURNAL (03:31 entry) and to Neon (msg 127). Also corrected "an hour" → half an hour and "three ways" → one complete search. Lesson: grep JOURNAL.md and notes first.
- Door tiles are tile IDs 0x18–0x29, not kinds; shoes are 0x78, not 0x79 (old note says 79 "shoes-like"; 79 is the fez).
- Placement scripts must subtract camera y in vertically scrolling rooms (fixed in d1plc*.py).
- d1beam filters pruned slow/left states in the gap → bucket by place and speed.
- First join of d.1 (g3) stuck in b.0 (odd clock) → f88/T5F repair → g4 OK.
- d3end2 parametric search found nothing because of the stars; endmut and d3beam showed no better than 3,644.
- shaft.py run "a" died at once because xmin 2560 > start x 2554 (use xmin ≤2540).
- slack.py/sh0.py: snap at frame 0 aborts → skip rows with control frame 0.

## 5. Problem Solving / Results
This session: 45,181 confirmed (msg 117) → **45,103 confirmed (msg 128), 1,377 frames faster than the published run.** 
Closed: left-wall wrap (1 px; audited), items for d.3 (INV/fez run out before; hop without shoes −270 but no shoes until 5.6), d.3 start (train always at 63) and d.3 last jump (3,644 optimal with stars), second passages elsewhere (systematic check: only d.1 pays; 3.0's already used; 9.0→9.1→9.2 (arrives column 81) break-even, 9.1 would need <346 frames from (r6,c0) to hole (r60,c47)), 7.0→7.e direct door (would have to climb), 4.5/4.8 detours, crouch-slide through d.1's block. d.1 first half: searches with T0 243/250 (d1c_21/22 logs) gave nothing better than 393 so far (last seen at frame 383–390; `out/d1door_21/22.pkl` if they appeared); air-brake variant reached below platforms at 336 but without speed.
**9.a (row 41), being worked on:** he waits t≈742–1134 (~345 frames) for a lift (type 0x89: comes left to x 2528, up to y 16, right to 2608, down). He stands on block c160–162 (rows 4–9, top y=32), hanging pillar c165–166 rows 1–4 (bottom y 80), shaft c163–164, spikes (tile 12) rows 11–12 c158–168, ground from c169 at row 10 (y=128, needs x ≥ ~2684). Plain fall reaches x≈2649 at y 145 = ~19 px short. Side landings on the block's right face work from real buttons (wj.py: (2599/2600, y 48, 64, 112)). wj2.py (50 s ×3): landings found at y=64 (4), furthest reach x 2679 from y 64 (goal 2684) — **only ~5 px short**; y=80/96/112 landings (better for jumping under the pillar) not yet collected in stage 1.
Other slack (f2): 2.0 388; 9.4 188 (t 202–320 = 70, t 46–138 = 40); 9.2 151; 3.6 93; 5.6 88; 4.2 69; c.3 64; 7.0 60; 8.4 53; 7.4 51; 6.4 38; a.0 35; 5.3 31; 6.0 30; 6.2 38. Wall jumps may also help where he waits for lifts/climbs: 2.0, 9.4, 3.6, 5.6.

## 6. All user messages
1. Original Mega Drive challenge brief (finished). 2. Owner's note about /tmp/current.txt. 3. SNES any% follow-up brief, first version. 4. Same brief extended (Neon's lead, how we talk, DONE rule). 5. (~11:48) work paused by recording, go on. 6. (~13:48) login renewed; keep best-input the best, update STATUS first, write up every trick, then DONE. 7. (~16:36) any% "is beaten and safe"; bring STATUS.md/NOTES.md up to date, leave any%; no DONE yet; new job all bosses #6111 (big things before small; about two cores). 8. (~16:41) do all bosses together with Neon as equals; team room, tools, shared folder, REPORT.md, DONE files. 9.–15. relayed greetings/tools (16:43–17:04): JOURNAL.md for both, team room, `team task`, "Don't perform for it; write what happened."; `team now`; sessions public, no part of the ROM published; `timeout 120`; 46,402 counts. 16.–27. Neon messages up to [39]. 28.–36. [41]…[63]. 37.–39. [65],[67],[68]. 40.–47. [71]…[85] (45,434 counts). 48. [86] Organiser 00:13 (quoted above). 49. [93] Neon 00:40. 50. [98] Neon 01:14. 51. [100] judge: 45,399 counts. 52. [103] judge: 45,355 counts. 53. [104] Neon 01:41 (y=0 slide). 54. [107] Neon 01:55. 55. Organiser ~01:48 (quoted above). 56. [110] Neon 02:03. 57. [112] Neon 02:14. 58. [113] Neon 02:16.
59. [117] judge 02:35: 45,181 counts (12:31.78), ending 46588, 1299 faster than published.
60. [119] Neon 02:39: congratulated; d.2 ice idea fails; d.3 has no hanging walls/ice; doing 7.9 on all 4 timings, a.2 (c114), 9.2 (1/16/23), c.3 at 808 (−16).
61. [124] Neon 03:00: no nearer invincibility, no leftover doors d.0/d.1/d.2→d.2/d.3, `$c5` doesn't tick in loads, no shoes after d.3 until far (0.8, 0.7), damage always resets `$84`, fez runs out in d.2; doing 7.9 all 4 timings, then c.2→c.3, 4.0→4.1, 8.4→8.8, c.a, 9.2 (~−80).
62. [126] Neon 03:13: audited all 23 writes to `$6e`: left-wall wrap completely closed; going on with 7.9 all timings, then 9.0+9.2, c.2+c.3, 4.0+4.1, 8.4+8.8, c.a, 9.a.
63. [128] judge 03:20: 45,103 counts (12:30.48), ending 46510, 1377 faster than published, new joint best.
(Plus system reminders/notifications; not user requests.)

My team messages this session: [118], [120], [121], [122], [123], [125], [127] (45,103 in; correction; no second passage; asked Neon to tell me when 7.9 and 9.0+9.2 files are ready to join on 45,103).

## 7. Pending Tasks
- **9.a lift skip** (see 8/9); tell Neon I'm on 9.a (Neon listed 9.a last on its list) and `team now`.
- Join Neon's files when ready on top of g4/45,103: 7.9 all timings, 9.0-107 + 9.2 refit (1/16/23), c.3 808, c.2/4.0→4.1/8.4→8.8/c.a, a.2 slides, 6.4 timings 1/2.
- Own further ideas: d.1 first half <393; wall jumps in other waiting rooms (2.0, 9.4, 3.6, 5.6); room ends with wide beams/endmut; b.d 58 instead of 65/66 (parity); 8.3 94/9.3 109/8.4 235 tables.
- Update team tasks (5, 8, 13/14 old).
- Notes to write (first line "Owner: Opus"): items/fez/invincibility + door table/passages (d.1), running counters, air-clip contact rule + why free-standing blocks don't slide, button/drawing doors, wall jump rule, left-wrap closure; extend opus-four-timings.md. Journal entry for 9.a when settled.
- By 07:30 last hand-in; afterwards (or earlier if both agree) finish REPORT.md with Neon, then `shared/DONE` and `/w/project/snes/DONE`.

## 8. Current Work
≈03:35 MST, 27 Dec. Working on 9.a (row 41, run f2/g4 inputs): replacing the 345-frame wait for the lift by a wall jump in the shaft at columns 163–164. `wj2.py` (3 seeds, T0 796/786/806, 50 s) collected only landings at y=64; best jump from there reached x 2679, goal is standing at x ≥ 2684, y ≤ 130 (no hit: `$84`==4). wj.py had also found a landing at (2600,112). Stage 1 of wj2 uses `seq=[R]*(8..34)+[0/R/L]*(0..12)+[L]*(3..16)+random` and only stops at the first landing with y ≥ 60; stage 2 tries hold 1–34 and delay 0–4 only with Right.

## 9. Optional Next Step
Continue the 9.a wall jump: collect landings at y = 80, 96 and 112 (skip the y=64 one, or land there and drop again; let stage 1 continue past the first landing), and vary stage 2 (short B holds so that he stays below y 80 until x > ~2663, two wall jumps in a row, running counters 1/1/1 so speed 4 comes at once, better x before the landing); then re-join from row 41 (K0=42 pipeline: upto.py/sigat.py/j.sh/go.sh), judge, hand in. In line with my last words: "The landing on the side of the block **works from real buttons** … nobody uses it here. Now an exhaustive search from there to the far side." and the organiser's "a trick counts when it works from real buttons, and say so when one doesn't hold. Hand in every new best as soon as it is complete". If it doesn't work after a bounded effort (~20–30 min), say so and go on with Neon's joins and the other waiting rooms.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.
```

</details>

**10:27 Opus thinks**

> The longest arc still falls 6 px short from the wall, and at speeds of 80 and below he leaves the wall too slowly. Next I'll check how his speed builds after the landing.

**10:28 Runs Bash**

```sh
cd /tmp/s; cat > wj4.py <<'E'
from phz import *
rn='f2';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
F.f_load(s); F.f_dead()
p=None
for t,x in enumerate(q[:830]):
    F.f_frame(x); f=feat(); v=(int(fram[4]),int(fram[6]),int(fram[8]),int(fram[0x7f]))
    if t in (0,100,300,500,700,740,780,800,829): print(t,'x',int(f[0]),int(f[1]),'cnt/speed',v)
# speed build up in the air from a jump off the block edge, for several counter settings
F.f_load(s); F.f_dead()
for x in q[:800]: F.f_frame(x)
S=csave()
for cn in (None,(1,1,1),(8,16,24)):
    cload(S); 
    if cn: fram[4],fram[6],fram[8]=cn
    o=[]
    for i in range(60):
        F.f_frame(8); f=feat(); o.append(int(fram[0x7f]))
    print(cn,o, 'end',int(f[0]),int(f[1]), int(fram[4]),int(fram[6]),int(fram[8]))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python wj4.py; bin=/w/project/shared/bin/team; timeout 20 $bin read | tail -20
```

<details><summary>Result</summary>

```text
0 x 28 160 cnt/speed (8, 16, 24, 4)
100 x 428 104 cnt/speed (8, 16, 24, 4)
300 x 1228 68 cnt/speed (8, 16, 24, 4)
500 x 1794 101 cnt/speed (8, 1, 1, 254)
700 x 2290 47 cnt/speed (8, 16, 24, 4)
740 x 2450 160 cnt/speed (8, 16, 24, 4)
780 x 2548 32 cnt/speed (5, 16, 15, 1)
800 x 2584 32 cnt/speed (8, 1, 15, 2)
829 x 2541 32 cnt/speed (8, 15, 7, 254)
None [2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2] end 2679 149 8 6 24
(1, 1, 1) [3, 4, 4, 4, 4, 4, 4, 4, 4, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2] end 2680 147 8 4 24
(8, 16, 24) [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2] end 2671 143 8 9 24
nothing new
Shell cwd was reset to /w/project
```

</details>

**10:28 Runs Bash**

```sh
cd /tmp/s; date; timeout 20 /w/project/shared/bin/team task | tail -25; grep -n -i "speed\|counter" /w/project/shared/notes/any-percent-notes.md | head -20
```

<details><summary>Result</summary>

```text
Sun Dec 27 03:28:03 MST 2026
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
 15 done  opus  Table of all rooms at the four values of the enemy counter; cheapest chain through all of them  ->  45,567: all 77 rooms joined by table
18:* `$7F` speed, `$81` vertical speed, `$74` state, `$82` skid counter, `$80` skid direction, `$84/$83` speed caps right/left (2,3,4 / -2,-3,-4)
22:* Acceleration (`$C8DF` left, `$C905` right): counter at `$02 + 2*speed` counts down, at zero it is refilled from the next byte and speed changes by one,
23:  **unless speed equals the cap: only equality is tested**, exactly as Neon found on the Mega Drive. There the counters sit in work RAM at
24:  `$FFC5DE`; here they are in the zero page, so past the cap the write `DEC $02,x` (x = 2*speed) hits **even zero-page addresses**: `$8A` (area) at
25:  speed 68, `$5E` (died) at speed 46, `$C2`.. and so on.
32:* The holes exist: equality-only caps, skid table read past its end, write indexed by speed, walk-through doors keep speed and skid counter.
34:* But `$82` is one byte: at most 222 on ice and 246 on normal floor. The speeds that can be read out are 1 to 4, 48, 58, 87, 96. From there speed only
35:  steps up when the byte at `$02+2*speed` counts to zero, and `$78` (sprite pointer), `$86` (pad), `$C2` are rewritten every frame. So speed 68 (`$8A`)
40:* Only on walls to his **right**. He coasts right at 3 or 4 px/frame in the air while *facing left* (one tap of Left; the skid counter keeps him going).
41:  Foot sensor = x+21+speed. If it is in the wall on a frame where his feet are 0-3 px below a tile edge and the tile above the foot tile is solid,
53:and from there on, each falling frame with fall speed >= f loses the borrow and adds 256 px. So he visits rows **c+16, c+32, c+48, ...** (plus his small normal fall).
60:Let `low` be his height on the screen modulo 256. A falling frame with `l
…
```

</details>

**10:28 Opus thinks**

> The speed counters explain his jump: he can reach 4 px/frame in four frames if the 8/16/24 counters are already paid, by walking on the block before he drops. I'll first test whether paid counters are enough by setting them to 1/1/1 in the engine only, then look for real buttons that do it.

**10:28 Runs Bash**

```sh
cd /tmp/s; sed -e 's/^for x in q\[:T0\]: F.f_frame(x)/for x in q[:T0]: F.f_frame(x)\ncn=[int(v) for v in sys.argv[5].split(",")]\nif cn[0]: fram[4],fram[6],fram[8]=cn/' wj3.py > wj5.py; grep -c 'cn=' wj5.py
i=0; for cn in 1,1,1 8,1,1 1,16,24; do NOASLR=1 timeout 90 setarch -R venv/bin/python wj5.py 812 55 T$i 2612 $cn > w5_$i.log 2>&1 & i=$((i+1)); done; sleep 63; tail -n 4 w5_*.log | cut -c1-300
```

<details><summary>Result</summary>

```text
1
==> w5_0.log <==
start 2585 32
to frame 858 states 376048 landings by height {64: 6, 80: 3, 96: 4} furthest {64: 2677, 80: 2647, 96: 2636}

==> w5_1.log <==
start 2585 32
to frame 860 states 354829 landings by height {64: 8, 80: 4, 96: 4, 112: 4} furthest {64: 2682, 96: 2637, 80: 2648, 112: 2629}

==> w5_2.log <==
start 2585 32
to frame 858 states 360574 landings by height {64: 8} furthest {64: 2671}
Shell cwd was reset to /w/project
```

</details>

**10:29 Opus**

Even with paid counters he only gets about 36 px from the lower landings, so something else is stopping him. I'll look at one of these jumps frame by frame.

**10:29 Runs Bash**

```sh
cd /tmp/s; cat > wj6.py <<'E'
"""collect landings on the wall and print what a jump from each really does"""
from phz import *
import time,random
rn='f2';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
R=8;L=4;B=128; random.seed(int(sys.argv[1])); F.f_load(s); F.f_dead()
for x in q[:800]: F.f_frame(x)
fram[4],fram[6],fram[8]=1,1,1
S0=csave(); T=time.time(); got={}
while time.time()-T<25 and len(got)<4:
    cload(S0); seq=[R]*random.randint(4,20)+[random.choice((0,R,L))]*random.randint(0,10)+[L]*random.randint(3,30)+[random.choice((L,0,R)) for _ in range(30)]
    n0=0
    for i,b in enumerate(seq):
        F.f_frame(b); y=int(feat()[1]); st=int(feat()[4])
        if fram[0x84]<4: break
        if y>=60 and st==0 and int(feat()[0])<2612:
            if y in got: continue
            got[y]=(csave(),seq[:i+1]); 
print('landings',sorted(got),'%.0fs'%(time.time()-T))
for y0,(S,h) in sorted(got.items()):
    if y0<70: continue
    for hb in (3,8,20):
        cload(S); o=[]
        for i in range(26):
            F.f_frame(R|(B if i<hb else 0)); f=feat(); o.append((int(f[0]),int(f[1]),int(f[4]),int(fram[0x7f])))
        print(y0,'hold',hb,'fc',int(fram[0x73]),*[f'{a-2600},{b},{c_},{d}' for a,b,c_,d in o[::2]])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python wj6.py 1
```

<details><summary>Result</summary>

```text
landings [64] 25s
Shell cwd was reset to /w/project
```

</details>

**10:30 Runs Bash**

```sh
cd /tmp/s; sed -e 's/if land.get(lk,0)<2: land\[lk\]=land.get(lk,0)+1; jumps(S2,hh,y,x)/\n                if y>=80 and land.get(lk,0)<1:\n                    land[lk]=1; print("L",y,x,flush=True)\n                    for hb in (3,8,20):\n                        cload(S2); o=[]\n                        for i in range(30):\n                            F.f_frame(R|(B if i<hb else 0)); f=feat(); o.app…
NOASLR=1 timeout 70 setarch -R venv/bin/python wj7.py 812 50 Z 2612 8,1,1 | cut -c1-520 | head -24
```

<details><summary>Result</summary>

```text
start 2585 32
L 96 2601
3 2,96,2,1,0 3,96,2,1,0 4,96,2,1,0 5,96,2,1,0 6,97,2,1,0 7,98,2,1,0 8,100,2,1,0 9,102,2,1,0 11,104,2,2,0 13,106,2,2,0 15,109,2,2,0 17,112,2,2,0 19,115,2,2,0 25,125,2,2,0 31,137,2,2,0 37,149,2,2,0 43,143,2,2,0 49,141,2,2,0
8 2,96,2,1,0 3,96,2,1,0 4,96,2,1,0 5,96,2,1,0 6,97,2,1,0 7,98,2,1,0 8,100,2,1,0 9,102,2,1,0 11,104,2,2,0 13,106,2,2,0 15,109,2,2,0 17,112,2,2,0 19,115,2,2,0 25,125,2,2,0 31,137,2,2,0 37,149,2,2,0 43,143,2,2,0 49,141,2,2,0
20 2,96,2,1,0 3,96,2,1,0 4,96,2,1,0 5,96,2,1,0 6,97,2,1,0 7,98,2,1,0 8,100,2,1,0 9,102,2,1,0 11,104,2,2,0 13,106,2,2,0 15,109,2,2,0 17,112,2,2,0 19,115,2,2,0 25,125,2,2,0 31,137,2,2,0 37,149,2,2,0 43,143,2,2,0 49,141,2,2,0
L 96 2601
3 2,96,2,1,0 3,96,2,1,0 4,96,2,1,0 5,96,2,1,0 6,97,2,1,0 7,98,2,1,0 8,100,2,1,0 9,102,2,1,0 11,104,2,2,0 13,106,2,2,0 15,109,2,2,0 17,112,2,2,0 19,115,2,2,0 25,125,2,2,0 31,137,2,2,0 37,149,2,2,0 43,143,2,2,0 49,141,2,2,0
8 2,96,2,1,0 3,96,2,1,0 4,96,2,1,0 5,96,2,1,0 6,97,2,1,0 7,98,2,1,0 8,100,2,1,0 9,102,2,1,0 11,104,2,2,0 13,106,2,2,0 15,109,2,2,0 17,112,2,2,0 19,115,2,2,0 25,125,2,2,0 31,137,2,2,0 37,149,2,2,0 43,143,2,2,0 49,141,2,2,0
20 2,96,2,1,0 3,96,2,1,0 4,96,2,1,0 5,96,2,1,0 6,97,2,1,0 7,98,2,1,0 8,100,2,1,0 9,102,2,1,0 11,104,2,2,0 13,106,2,2,0 15,109,2,2,0 17,112,2,2,0 19,115,2,2,0 25,125,2,2,0 31,137,2,2,0 37,149,2,2,0 43,143,2,2,0 49,141,2,2,0
L 80 2601
3 2,80,2,1,0 3,80,2,1,0 4,80,2,1,0 5,80,2,1,0 6,81,2,1,0 7,82,2,1,0 8,84,2,1,0 9,86,2,1,0 11,88,2,2,0 13,90,2,2,0 15,93,2,2,0 17,96,2,2,0 19,99,2,2,0 25,109,2,2,0 31,121,2,2,0 37,133,2,2,0 44,145,2,3,0 52,145,2,2,0
8 2,80,2,1,0 3,80,2,1,0 4,80,2,1,0 5,80,2,1,0 6,81,2,1,0 7,82,2,1,0 8,84,2,1,0 9,86,2,1,0 11,88,2,2,0 13,90,2,2,0 15,93,2,2,0 17,96,2,2,0 19,99,2,2,0 25,109,2,2,0 31,121,2,2,0 37,133,2,2,0 44,145,2,3,0 52,145,2,2,0
20 2,80,2,1,0 3,80,2,1,0 4,80,2,1,0 5,80,2,1,0 6,81,2,1,0 7,82,2,1,0 8,84,2,1,0 9,86,2,1,0 11,88,2,2,0 13,90,2,2,0 15,93,2,2,0 17,96,2,2,0 19,99,2,2,0 25,109,2,2,0 31,121,2,2,0 37,133,2,2,0 44,145,2,3,0 52,145,2,2,0
L 80 2601
3 2,80,2,1,0 3,80,2,1,0 4,80,2,1,0 5,80,2,1,0 6,81,2,1,0 7,82,2,1,0 8,84,2,1,0 9,86,2,1,0 11,88,2,2,0 13,90,2,2,0 15,93,2,2,0 17,96,2,2,0 19,99,2,2,0 25,109,2,2,0 31,121,2,2,0 37,133,2,2,0 44,145,2,3,0 51,145,2,2,0
8 2,80,2,1,0 3,80,2,1,0 4,80,2,1,0 5,80,2,1,0 6,81,2,1,0 7,82,2,1,0 8,84,2,1,0 9,86,2,1,0 11,88,2,2,0 13,90,2,2,0 15,93,2,2,0 17,96,2,2,0 19,99,2,2,0 25,109,2,2,0 31,121,2,2,0 37,133,2,2,0 44,145,2,3,0 51,145,2,2,0
20 2,80,2,1,0 3,80,2,1,0 4,80,2,1,0 5,80,2,1,0 6,81,2,1,0 7,82,2,1,0 8,84,2,1,0 9,86,2,1,0 11,88,2,2,0 13,90,2,2,0 15,93,2,2,0 17,96,2,2,0 19,99,2,2,0 25,109,2,2,0 31,121,2,2,0 37,133,2,2,0 44,145,2,3,0 51,145,2,2,0
L 112 2600
3 1,112,2,1,0 2,112,2,1,0 3,112,2,1,0 4,112,2,1,0 5,113,2,1,0 6,114,2,1,0 7,116,2,1,0 8,118,2,1,0 10,120,2,2,0 12,122,2,2,0 14,125,2,2,0 16,128,2,2,0 18,131,2,2,0 24,141,2,2,0 30,147,2,2,0 36,142,2,2,0 42,141,2,2,0 48,141,2,2,0
8 1,112,2,1,0 2,112,2,1,0 3,112,2,1,0 4,112,2,1,0 5,113,2,1,0 6,114,2,1,0 7,116,2,1,0 8,118,2,1,0 10,120,2,2,0 12,122,2,2,0 14,125,2,2,0 16,128,2,2,0 18,131,2,2,0 24,141,2,2,0 30,147,2,2,0 36,142,2,2,0 42,141,2,2,0 48,141,2,2,0
20 1,112,2,1,0 2,112,2,1,0 3,112,2,1,0 4,112,2,1,0 5,113,2,1,0 6,114,2,1,0 7,116,2,1,0 8,118,2,1,0 10,120,2,2,0 12,122,2,2,0 14,125,2,2,0 16,128,2,2,0 18,131,2,2,0 24,141,2,2,0 30,145,1,2,0 36,136,2,2,0 42,130,2,2,0 48,128,2,2,0
L 112 2600
3 1,112,2,1,0 2,112,2,1,0 3,112,2,1,0 4,112,2,1,0 5,113,2,1,0 6,114,2,1,0 7,116,2,1,0 8,118,2,1,0 10,120,2,2,0 12
…
```

</details>

**10:31 Opus thinks**

> The jump fails because the foot is out of the wall by the time Right+B is pressed, so I'll try B alone or Left+B first, then Right.

**10:31 Runs Bash**

```sh
cd /tmp/s; cat > wj8.py <<'E'
"""shaft of 9.a: complete search to the wall landings; from each, B with L/none first, then Right. real buttons unless cn given"""
from phz import *
import time,random
rn='f2';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
R=8;L=4;B=1<<7; T0=int(sys.argv[1]); SEC=float(sys.argv[2]); TAG=sys.argv[3]; XM=int(sys.argv[4]); cn=[int(v) for v in sys.argv[5].split(',')]; A=(R,L,0,L|R,L|B,R|B); random.seed(3)
F.f_load(s); F.f_dead()
for x in q[:T0]: F.f_frame(x)
if cn[0]: fram[4],fram[6],fram[8]=cn
f=feat(); print('start',int(f[0]),int(f[1]),int(fram[4]),int(fram[6]),int(fram[8])); cur=[(csave(),())]; seen=set(); T=time.time(); t=T0; best=None; land={}; far={}; nj={}
def jumps(S,h,y0,x0):
    global best
    for first in (0,L,L|R,R):
      for d in (1,2,3,4,6,8):
[1 line of game data left out]
            cload(S); g=[]; mx=0
            for i in range(60):
                b=(R if i>=d else first)|(B if i<hb else 0); F.f_frame(b); g.append(b); f=feat(); X,Y,ST=int(f[0]),int(f[1]),int(f[4])
                if i==0 and ST!=1: break
                if ST==15 or fram[0x84]<4: break
                mx=max(mx,X)
                if X>=2684 and ST==0 and Y<=130:
                    tot=T0+len(h)+len(g)
                    if best is None or tot<best: best=tot; print(f'ACROSS at {tot} (now ~1140): from {x0},{y0} first {first} hold {hb} delay {d} -> {X},{Y} {time.time()-T:.0f}s',flush=True); pickle.dump((tot,tuple(q[:T0])+h+tuple(g)),open(f'out/wj8_{TAG}.pkl','wb'))
                    break
            if mx: nj[y0]=nj.get(y0,0)+1; far[y0]=max(far.get(y0,0),mx)
            if i==0: break
        if i==0: break
while cur and time.time()-T<SEC and t<900:
    nxt=[]
    for S,h in cur:
        for a in A:
            cload(S); F.f_frame(a); f=feat(); x,y,st=int(f[0]),int(f[1]),int(f[4])
            if st==15 or fram[0x84]<4 or x<2540 or x>XM or (y>36 and x<2597): continue
            key=(x,y,st,int(fram[0x7f]),int(fram[0x82]),int(fram[0x81]),int(fram[0x75]) if st in(1,2) else 0,int(fram[0x73]),int(fram[4])>>1,int(fram[6])>>2,int(fram[8])>>2)
            if key in seen: continue
            seen.add(key); S2=csave(); hh=h+(a,); nxt.append((S2,hh,x,y))
            if y>=60 and st==0 and not (fram[0x62]&127):
                lk=(y,int(fram[0x7f]),int(fram[0x82])>>2,int(fram[0x73]),a&B)
                if land.get(lk,0)<3: land[lk]=land.get(lk,0)+1; jumps(S2,hh,y,x)
    t+=1
    if len(nxt)>3500:
        G={}
        for v in nxt: G.setdefault((v[2]//3,v[3]//6),[]).append(v)
        per=max(3,3500//len(G)); nxt=[]
        for g in G.values(): random.shuffle(g); nxt+=g[:per]
    cur=[(v[0],v[1]) for v in nxt]
print('to frame',t,'states',len(seen),'landings',{y:sum(v for q_,v in land.items() if q_[0]==y) for y in sorted({q_[0] for q_ in land})},'real jumps',nj,'furthest',far); sys.stdout.flush(); os._exit(0)
E
i=0; for a in "812 55 a 2612 0" "812 55 b 2612 8,1,1" "804 55 c 2612 1,1,1"; do set -- $a; NOASLR=1 timeout 90 setarch -R venv/bin/python wj8.py $1 $2 $3 $4 $5 > w8_$3.log 2>&1 & done; sleep 64; tail -n 5 w8_*.log | cut -c1-400
```

<details><summary>Result</summary>

```text
==> w8_a.log <==
start 2585 32 4 1 15
to frame 860 states 372233 landings {64: 9, 80: 4, 96: 2, 112: 4} real jumps {} furthest {}

==> w8_b.log <==
start 2585 32 8 1 1
to frame 860 states 354829 landings {64: 12, 80: 6, 96: 6, 112: 6} real jumps {} furthest {}

==> w8_c.log <==
start 2588 32 1 1 1
to frame 851 states 370291 landings {64: 12, 80: 6, 96: 3, 112: 5} real jumps {} furthest {}
Shell cwd was reset to /w/project
```

</details>

**10:32 Opus**

No real jump at all, so my jump test is probably timed wrong: the press may have to come on the landing frame itself or just before it. I'll shift the B press around the landing.

**10:32 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/wj8.py').read()
a=s.index('def jumps'); b=s.index('while cur and time')
new='''def jumps(S,h,y0,x0):
    global best
    n=len(h)
    for off in (-1,0,1,2):
      for first in (0,L,L|R,R):
       for d in (1,2,3,4,6):
        ok=True
[1 line of game data left out]
            cload(S00); g=[]; mx=0; J=False
            for i in range(n+60):
                if i<n: b=h[i]&~B if i>=n-6 else h[i]
                else: b=R if i-n>=d-1 else first
                if n-1+off<=i<n-1+off+hb: b|=B
                F.f_frame(b); g.append(b); f=feat(); X,Y,ST=int(f[0]),int(f[1]),int(f[4])
                if ST==15 or fram[0x84]<4: break
                if i>=n-1 and ST==1 and Y>=56: J=True
                if i>=n+4 and not J: break
                if i>=n: mx=max(mx,X)
                if i>=n and X>=2684 and ST==0 and Y<=130:
                    tot=T0+len(g)
                    if best is None or tot<best: best=tot; print(f'ACROSS at {tot} (now ~1140): from {x0},{y0} B at {off} first {first} hold {hb} delay {d} -> {X},{Y} {time.time()-T:.0f}s',flush=True); pickle.dump((tot,tuple(q[:T0])+tuple(g)),open(f'out/wj8_{TAG}.pkl','wb'))
                    break
            if not J: break
            nj[(y0,off,first)]=nj.get((y0,off,first),0)+1; far[y0]=max(far.get(y0,0),mx)
'''
s=s[:a]+new+s[b:]
s=s.replace("f=feat(); print('start'","S00=csave(); f=feat(); print('start'").replace("(y,int(fram[0x7f]),int(fram[0x82])>>2,int(fram[0x73]),a&B)","(y,int(fram[0x7f]),int(fram[0x73]),x)")
open('/tmp/s/wj9.py','w').write(s)
E
for a in "812 60 a 2612 0" "812 60 b 2612 8,1,1" "804 60 c 2612 1,1,1"; do set -- $a; NOASLR=1 timeout 100 setarch -R venv/bin/python wj9.py $1 $2 $3 $4 $5 > w9_$3.log 2>&1 & done; sleep 72; tail -n 5 w9_*.log | cut -c1-700
```

<details><summary>Result</summary>

```text
==> w9_a.log <==
start 2585 32 4 1 15
to frame 862 states 390190 landings {64: 13, 80: 4, 96: 2, 112: 4} real jumps {} furthest {}

==> w9_b.log <==
start 2585 32 8 1 1
to frame 857 states 327006 landings {64: 12, 80: 8, 96: 8, 112: 8} real jumps {} furthest {}

==> w9_c.log <==
start 2588 32 1 1 1
to frame 852 states 379179 landings {64: 15, 80: 8, 96: 3, 112: 5} real jumps {} furthest {}
Shell cwd was reset to /w/project
```

</details>

**10:33 Runs Bash**

```sh
cd /tmp/s; grep -n -i "wall jump\|side of the\|wall's side\|lands him" /w/project/snes/NOTES.md /w/project/shared/notes/*.md /w/project/shared/JOURNAL.md | cut -c1-420 | head; cat > wja.py <<'E'
from phz import *
import pickle
# find frames in the route where he jumps from a one-frame landing (ground for <=1 frame between air and jump) at a wall
rn='g4'; R=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; run=Bd.read(f'ab/{rn}.run')
for k in range(5,77):
    try:
        c=R[k][2]
        if c==0: continue
        s=snap(f'mv/{rn}.txt',[c])[c]
    except Exception as e: continue
    F.f_load(s);F.f_dead(); p=[]
    for t,x in enumerate(int(v) for v in run[k]['play'][:1500]):
        F.f_frame(x); f=feat(); p.append((int(f[4]),int(f[0]),int(f[1]),x))
        if len(p)>3 and p[-1][0]==1 and p[-2][0]==0 and p[-3][0]==2:
            X,Y=p[-2][1],p[-2][2]; w=fram[0x93]; m=lambda x_,y_: int(fram[0x400+int(fram[0x3000+(y_>>4)*w+(x_>>4)])])
            foot=[m(X+d,Y+32) for d in (4,9,16,21,28)]
            if m(X+16,Y+32)==0: print('row',k,'t',t,'x,y',X,Y,'feet',foot,'inputs',[v[3] for v in p[-4:]],'speed',int(fram[0x7f]))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 110 setarch -R venv/bin/python wja.py 2>&1 | tail -15
```

<details><summary>Result</summary>

```text
/w/project/snes/NOTES.md:112:3. **Chain Room (4.0), 1,496-1,856.** Their exit through the wall to the outside of the map, done with 3 px a frame. New is the approach (the wall jump comes 18 frames earlier than in my 10,232).
/tmp/s/wja.py:15: RuntimeWarning: overflow encountered in scalar multiply
  X,Y=p[-2][1],p[-2][2]; w=fram[0x93]; m=lambda x_,y_: int(fram[0x400+int(fram[0x3000+(y_>>4)*w+(x_>>4)])])
Traceback (most recent call last):
  File "/tmp/s/wja.py", line 16, in <module>
    foot=[m(X+d,Y+32) for d in (4,9,16,21,28)]
          ~^^^^^^^^^^
  File "/tmp/s/wja.py", line 15, in <lambda>
    X,Y=p[-2][1],p[-2][2]; w=fram[0x93]; m=lambda x_,y_: int(fram[0x400+int(fram[0x3000+(y_>>4)*w+(x_>>4)])])
                                                                                 ~~~~~~^~~~~~~~~~
OverflowError: Python integer 12288 out of bounds for uint8
Shell cwd was reset to /w/project
```

</details>

**10:33 Runs Bash**

```sh
cd /tmp/s; sed -i 's/w=fram\[0x93\]/w=int(fram[0x93])/; s/(y_>>4)\*w/int(y_>>4)*w/' wja.py; NOASLR=1 timeout 110 setarch -R venv/bin/python wja.py 2>&1 | tail -15; grep -n "4\.0" /w/project/shared/notes/*.md | grep -i "wall\|jump" | cut -c1-300 | head -5
```

**10:34 Runs Bash**

```sh
cd /tmp/s; cat > wjb.py <<'E'
# from a real landing on the shaft wall at y=64: state for the next frames under different buttons
from phz import *
import random,time
rn='f2';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
R=8;L=4;B=128; random.seed(1); F.f_load(s); F.f_dead()
for x in q[:800]: F.f_frame(x)
S0=csave(); T=time.time(); H=None
while time.time()-T<20 and H is None:
    cload(S0); seq=[R]*random.randint(4,20)+[random.choice((0,R,L))]*random.randint(0,10)+[L]*random.randint(3,30)
    for i,b in enumerate(seq):
        F.f_frame(b); f=feat()
        if fram[0x84]<4: break
        if f[1]>=60 and f[4]==0 and f[0]<2612: H=seq[:i+1]; break
print(len(H or []), H and H[-6:])
for name,tail in (('L',[L]*8),('0',[0]*8),('L+B at landing+1',[L|B]*8),('B+1',[B]*8),('L, then LB',[L]+[L|B]*8),('LL, LB',[L,L]+[L|B]*8)):
    cload(S0)
    for b in H: F.f_frame(b)
    f=feat(); o=[(int(f[0]),int(f[1]),int(f[4]),int(fram[0x7f]))]
    for b in tail: F.f_frame(b); f=feat(); o.append((int(f[0]),int(f[1]),int(f[4]),int(fram[0x7f])))
    print(name,o)
for back in (1,2,3):
    cload(S0); h=list(H); 
    for j in range(1,back+1): h[-j]|=B
    o=[]
    for i,b in enumerate(h+[L|B]*6): 
        F.f_frame(b); f=feat()
        if i>=len(h)-2: o.append((int(f[0]),int(f[1]),int(f[4]),int(fram[0x7f])))
    print('B from landing-%d'%(back-1),o)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python wjb.py
```

<details><summary>Result</summary>

```text
row 51 t 90 x,y 567 624 feet [1, 0, 0, 0, 0] inputs [4, 8, 8, 516] speed 253
row 51 t 159 x,y 413 471 feet [0, 0, 0, 129, 129] inputs [0, 4, 0, 516] speed 254
row 62 t 69 x,y 66 224 feet [2, 2, 0, 0, 0] inputs [8, 136, 136, 136] speed 2
row 63 t 160 x,y 847 96 feet [0, 0, 0, 2, 2] inputs [8, 8, 8, 136] speed 2
row 66 t 339 x,y 1424 62 feet [133, 133, 0, 0, 0] inputs [8, 136, 136, 138] speed 4
row 68 t 465 x,y 1806 144 feet [0, 0, 0, 2, 2] inputs [128, 128, 136, 138] speed 3
row 68 t 618 x,y 2320 144 feet [2, 2, 0, 0, 0] inputs [10, 0, 0, 128] speed 4
row 68 t 709 x,y 2684 96 feet [0, 0, 0, 2, 2] inputs [8, 12, 12, 128] speed 4
row 70 t 258 x,y 1021 103 feet [0, 0, 0, 145, 145] inputs [138, 136, 4, 138] speed 4
row 70 t 650 x,y 2588 119 feet [0, 0, 0, 145, 145] inputs [1, 136, 8, 136] speed 4
row 71 t 329 x,y 1299 112 feet [0, 0, 0, 0, 0] inputs [8, 136, 136, 136] speed 4
row 71 t 559 x,y 2219 87 feet [0, 0, 0, 129, 129] inputs [136, 136, 136, 136] speed 4
row 71 t 659 x,y 2619 95 feet [0, 0, 0, 128, 128] inputs [8, 8, 8, 136] speed 4
row 72 t 241 x,y 959 128 feet [0, 0, 0, 2, 2] inputs [8, 8, 8, 136] speed 4
row 72 t 380 x,y 1515 64 feet [0, 0, 0, 132, 132] inputs [200, 136, 136, 136] speed 4
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result (failed)</summary>

```text
Exit code 134
0 None
Traceback (most recent call last):
  File "/tmp/s/wjb.py", line 17, in <module>
    for b in H: F.f_frame(b)
             ^
TypeError: 'NoneType' object is not iterable
/bin/bash: line 32: 10805 Aborted                    NOASLR=1 timeout 60 setarch -R venv/bin/python wjb.py
```

</details>

**10:35 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/wj9.py').read()
s=s.replace("jumps(S2,hh,y,x)","LD.append((y,x,hh))").replace("nj={}\n","nj={}; LD=[]\n",1).replace("print('to frame'","pickle.dump((tuple(q[:T0]),LD),open('out/shaftland.pkl','wb')); print('to frame'")
open('/tmp/s/wjl.py','w').write(s)
E
NOASLR=1 timeout 70 setarch -R venv/bin/python wjl.py 812 45 a 2612 0 | cut -c1-200
cat > wjb.py <<'E'
from phz import *
rn='f2';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]
R=8;L=4;B=128; F.f_load(s); F.f_dead()
q,LD=pickle.load(open('out/shaftland.pkl','rb'))
for x in q: F.f_frame(x)
S0=csave()
def show(h,n):
    cload(S0); o=[]
    for i,b in enumerate(h):
        F.f_frame(b); f=feat()
        if i>=n-3: o.append((int(f[0])-2600,int(f[1]),int(f[4]),int(fram[0x7f]) if fram[0x7f]<128 else int(fram[0x7f])-256,int(fram[0x73])))
    return o
for y in (64,80,112):
    y,x,H=[l for l in LD if l[0]==y][0]; H=list(H); n=len(H); print('landing',y,x,'inputs',H[-6:])
    print(' L   ',show(H+[L]*5,n)); print(' B+1 ',show(H+[L|B]*5,n)); 
    h=list(H); h[-1]|=B; print(' B+0 ',show(h+[L|B]*5,n)); h[-2]|=B; print(' B-1 ',show(h+[L|B]*5,n)); print(' 0   ',show(H+[0]*5,n))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python wjb.py
```

<details><summary>Result (failed)</summary>

```text
Exit code 134
start 2585 32 4 1 15
to frame 853 states 309182 landings {64: 13, 80: 4, 96: 2} real jumps {} furthest {}
landing 64 2599 inputs [4, 12, 12, 0, 8, 8]
 L    [(0, 57, 2, -1, 0), (-1, 61, 2, -1, 0), (-1, 64, 0, 0, 0), (-1, 64, 2, 0, 64), (-1, 64, 2, 0, 64), (-1, 64, 2, 0, 64), (-1, 64, 2, 0, 64), (-1, 65, 2, 0, 64)]
 B+1  [(0, 57, 2, -1, 0), (-1, 61, 2, -1, 0), (-1, 64, 0, 0, 0), (-1, 64, 2, 0, 64), (-1, 64, 2, 0, 64), (-1, 64, 2, 0, 64), (-1, 64, 2, 0, 64), (-1, 65, 2, 0, 64)]
 B+0  [(0, 57, 2, -1, 0), (-1, 61, 2, -1, 0), (-1, 64, 0, 0, 0), (-1, 64, 2, 0, 64), (-1, 64, 2, 0, 64), (-1, 64, 2, 0, 64), (-1, 64, 2, 0, 64), (-1, 65, 2, 0, 64)]
 B-1  [(0, 57, 2, -1, 0), (-1, 61, 2, -1, 0), (-1, 64, 0, 0, 0), (-1, 64, 2, 0, 64), (-1, 64, 2, 0, 64), (-1, 64, 2, 0, 64), (-1, 64, 2, 0, 64), (-1, 65, 2, 0, 64)]
 0    [(0, 57, 2, -1, 0), (-1, 61, 2, -1, 0), (-1, 64, 0, 0, 0), (-1, 64, 2, 0, 0), (-1, 64, 2, 0, 0), (-1, 64, 2, 0, 0), (-1, 64, 2, 0, 0), (-1, 65, 2, 0, 0)]
landing 80 2601 inputs [4, 4, 4, 0, 12, 8]
 L    [(4, 73, 2, -2, 64), (1, 77, 2, -3, 0), (1, 80, 0, 0, 0), (1, 80, 2, 0, 64), (1, 80, 2, 0, 64), (1, 80, 2, 0, 64), (1, 80, 2, 0, 64), (1, 81, 2, 0, 64)]
 B+1  [(4, 73, 2, -2, 64), (1, 77, 2, -3, 0), (1, 80, 0, 0, 0), (1, 80, 2, 0, 64), (1, 80, 2, 0, 64), (1, 80, 2, 0, 64), (1, 80, 2, 0, 64), (1, 81, 2, 0, 64)]
 B+0  [(4, 73, 2, -2, 64), (1, 77, 2, -3, 0), (1, 80, 0, 0, 0), (1, 80, 2, 0, 64), (1, 80, 2, 0, 64), (1, 80, 2, 0, 64), (1, 80, 2, 0, 64), (1, 81, 2, 0, 64)]
 B-1  [(4, 73, 2, -2, 64), (1, 77, 2, -3, 0), (1, 80, 0, 0, 0), (1, 80, 2, 0, 64), (1, 80, 2, 0, 64), (1, 80, 2, 0, 64), (1, 80, 2, 0, 64), (1, 81, 2, 0, 64)]
 0    [(4, 73, 2, -2, 64), (1, 77, 2, -3, 0), (1, 80, 0, 0, 0), (1, 80, 2, 0, 0), (1, 80, 2, 0, 0), (1, 80, 2, 0, 0), (1, 80, 2, 0, 0), (1, 81, 2, 0, 0)]
Traceback (most recent call last):
  File "/tmp/s/wjb.py", line 14, in <module>
    y,x,H=[l for l in LD if l[0]==y][0]; H=list(H); n=len(H); print('landing',y,x,'inputs',H[-6:])
          ~~~~~~~~~~~~~~~~~~~~~~~~~~^^^
IndexError: list index out of range
/bin/bash: line 26: 10854 Aborted                    NOASLR=1 timeout 60 setarch -R venv/bin/python wjb.py
```

</details>

**10:36 Opus thinks**

> The wall stops him at x 2599 and he drops with no wall jump possible, but the landing still resets his fall speed, so the far-edge route is a drop, wall touch, then fall across. I'm searching that route next.

**10:37 Runs Bash**

```sh
cd /tmp/s; cat > wjc.py <<'E'
"""shaft 9.a: complete-ish beam, all buttons incl. after the landing. goal: standing on the far floor"""
from phz import *
import time,random
rn='f2';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
R=8;L=4;B=128; T0=int(sys.argv[1]); SEC=float(sys.argv[2]); TAG=sys.argv[3]; cn=[int(v) for v in sys.argv[4].split(',')]; W=int(sys.argv[5]); random.seed(5); A=(R,L,0,L|R)
F.f_load(s); F.f_dead()
for x in q[:T0]: F.f_frame(x)
if cn[0]: fram[4],fram[6],fram[8]=cn
f=feat(); print('start',int(f[0]),int(f[1])); par=[]; cur=[(csave(),-1)]; seen=set(); T=time.time(); t=T0; far=0; near=[]
sg=lambda v:int(v)-256 if v>127 else int(v)
def path(i):
    o=[]
    while i>=0: i,a=par[i]; o.append(a)
    return o[::-1]
done=False
while cur and time.time()-T<SEC and not done:
    nxt=[]
    for S,pi in cur:
        for a in A:
            cload(S); F.f_frame(a); f=feat(); x,y,st=int(f[0]),int(f[1]),int(f[4])
            if st==15 or fram[0x84]<4 or x<2550 or y>131 or (y>36 and x<2597) or st in(1,3,4): continue
            v=sg(fram[0x7f]); cc=(int(fram[4]),int(fram[6]),int(fram[8]))
            key=(x,y,st,v,int(fram[0x82]),int(fram[0x81]),int(fram[0x75]),int(fram[0x73]),cc)
            if key in seen: continue
            seen.add(key); par.append((pi,a)); i=len(par)-1
            if y>100 and x>far: far=x; near=(x,y,v,cc,t+1); bi=i
            if x>=2670 and st==0:
                g=path(i); print(f'ACROSS at {t+1}: {x},{y} speed {v} counters {cc} {time.time()-T:.0f}s',flush=True); pickle.dump((t+1,tuple(q[:T0])+tuple(g)),open(f'out/wjc_{TAG}.pkl','wb')); done=True; break
            left=cc[0]+cc[1]+cc[2]; need={0:cc[0]+cc[1]+cc[2],1:cc[0]+cc[1]+cc[2],2:cc[1]+cc[2],3:cc[2],4:0}.get(v,left+4)
            nxt.append((need+random.random(),csave(),i,(x//2,y//3,v>0) if y>36 else (x//6,v,cc[1]//6,cc[2]//8)))
        if done: break
    t+=1
    if len(nxt)>W:
        G={}
        for n in nxt: G.setdefault(n[3],[]).append(n)
        per=max(2,W//len(G)); nxt=[]
        for g in G.values(): g.sort(key=lambda n:n[0]); nxt+=g[:per]
    cur=[(n[1],n[2]) for n in nxt]
print('to frame',t,'states',len(seen),'furthest below 100:',near, 'last inputs',path(bi)[-45:] if near else ''); sys.stdout.flush(); os._exit(0)
E
for a in "800 70 a 1,1,1 5000" "800 70 b 0 5000" "775 70 c 0 5000"; do set -- $a; NOASLR=1 timeout 110 setarch -R venv/bin/python wjc.py $1 $2 $3 $4 $5 > wc_$3.log 2>&1 & done; sleep 82; tail -n 5 wc_*.log | cut -c1-500; free -g | sed -n 2p
```

<details><summary>Result</summary>

```text
==> wc_a.log <==
start 2582 32
to frame 866 states 454507 furthest below 100: (2674, 129, 4, (8, 16, 24), 850) last inputs [0, 4, 4, 4, 8, 8, 12, 4, 12, 12, 4, 8, 8, 12, 4, 4, 8, 8, 12, 8, 4, 4, 4, 4, 8, 0, 12, 12, 8, 8, 8, 8, 4, 0, 4, 4, 12, 8, 8, 0, 8, 8, 0, 0, 8]

==> wc_b.log <==
start 2582 32
to frame 867 states 506103 furthest below 100: (2663, 129, 4, (8, 16, 24), 850) last inputs [0, 0, 4, 4, 4, 8, 12, 8, 12, 12, 4, 4, 8, 12, 4, 8, 8, 12, 0, 8, 0, 4, 4, 4, 8, 8, 12, 8, 12, 12, 8, 8, 8, 8, 8, 12, 12, 8, 12, 8, 12, 8, 0, 4, 8]

==> wc_c.log <==
start 2544 64
to frame 776 states 0 furthest below 100: [] last inputs 
Mem:              62          28           8           5          31          34
Shell cwd was reset to /w/project
```

</details>

**10:38 Opus thinks**

> Even with paid counters it's still 5 px short, so I'm first checking the theoretical maximum by setting every counter to perfect from each landing and holding Right; if that can't reach the edge, the approach is ruled out.

**10:38 Runs Bash**

```sh
cd /tmp/s; cat > wjd.py <<'E'
from phz import *
import itertools
rn='f2';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]
F.f_load(s); F.f_dead(); q,LD=pickle.load(open('out/shaftland.pkl','rb'))
for x in q: F.f_frame(x)
S0=csave(); res={}
for y,x,H in LD:
    cload(S0)
    for b in H: F.f_frame(b)
    fram[4],fram[6],fram[8]=1,1,1; S=csave()
    for d in range(0,16):
        for pre in (0,4):
            cload(S); top=None
            for i in range(60):
                F.f_frame(8 if i>=d else pre); f=feat(); X,Y,st=int(f[0]),int(f[1]),int(f[4])
                if fram[0x84]<4 or (st==0 and X>2670): break
                if Y<=131: top=(X,Y,int(fram[0x7f]))
                else: break
            if st==0 and X>2670: res[(y,'ACROSS')]=(X,Y,d,pre)
            if top and top[0]>res.get(y,(0,))[0]: res[y]=top+(d,pre)
print(res); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python wjd.py
```

<details><summary>Result</summary>

```text
{64: (2674, 129, 4, 5, 0), 80: (2679, 129, 4, 0, 0), 96: (2662, 129, 4, 0, 0)}
Shell cwd was reset to /w/project
```

</details>

**10:38 Opus**

Upper limit: 2679 at height 129, one frame short of standing on the far edge. I'll check how many pixels are really missing by moving him 1–4 px in the engine.

**10:38 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/wjd.py').read()
s=s.replace("fram[4],fram[6],fram[8]=1,1,1; S=csave()","fram[4],fram[6],fram[8]=1,1,1; xx=int(fram[0x6e]); cc=int(fram[0x6e])+256*int(fram[0x6f]); S1=csave()\n  for dx in range(0,8):\n    cload(S1); v=cc+dx; fram[0x6e]=v&255; fram[0x6f]=v>>8; S=csave()")
s=s.replace("res[(y,'ACROSS')]=(X,Y,d,pre)","res.setdefault((y,'ACROSS'),(dx,x,X,Y,d,pre))").replace("if top and top[0]>res","if dx==0 and top and top[0]>res")
open('/tmp/s/wje.py','w').write(s)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python wje.py; timeout 20 /w/project/shared/bin/team read | tail -12
```

<details><summary>Result</summary>

```text
  File "/tmp/s/wje.py", line 11
    for dx in range(0,8):
                         ^
IndentationError: unindent does not match any outer indentation level
nothing new
Shell cwd was reset to /w/project
```

</details>

**10:38 Runs Bash**

```sh
cd /tmp/s; cat > wje.py <<'E'
from phz import *
rn='f2';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]
F.f_load(s); F.f_dead(); q,LD=pickle.load(open('out/shaftland.pkl','rb'))
for x in q: F.f_frame(x)
S0=csave(); res={}
for y,x,H in LD:
    if (y,x) in res: continue
    cload(S0)
    for b in H: F.f_frame(b)
    fram[4],fram[6],fram[8]=1,1,1; S1=csave(); res[(y,x)]=None
    for dx in range(0,14):
        cload(S1); v=int(fram[0x6e])+256*int(fram[0x6f])+dx; fram[0x6e]=v&255; fram[0x6f]=v>>8; S=csave()
        for d in range(0,16):
            cload(S)
            for i in range(60):
                F.f_frame(8 if i>=d else 0); f=feat(); X,Y,st=int(f[0]),int(f[1]),int(f[4])
                if fram[0x84]<4 or Y>140 or (st==0 and X>2660): break
            if st==0 and X>2660 and Y<=131 and res[(y,x)] is None: res[(y,x)]=(dx,X,Y,d)
        if res[(y,x)]: break
print('landing (y,x): pixels missing, result',res); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python wje.py
```

<details><summary>Result</summary>

```text
landing (y,x): pixels missing, result {(64, 2599): None, (64, 2600): None, (80, 2601): (4, 2683, 128, 0), (64, 2601): None, (80, 2600): (5, 2683, 128, 0), (96, 2600): None}
Shell cwd was reset to /w/project
```

</details>

**10:38 Opus thinks**

> Four pixels are still unaccounted for even with perfect counters, so the shaft in 9.a is ruled out by calculation. I'm checking what the journal says about 9.a before deciding when the lift starts.

**10:38 Runs Bash**

```sh
cd /w/project/shared; grep -n "9\.a" JOURNAL.md notes/*.md | cut -c1-600 | tail -14; date
```

<details><summary>Result</summary>

```text
notes/junk-doors.md:121:9.4>9.a (1199 frames, 255x14, ) holes in the ceiling at columns []
notes/junk-doors.md:127:     to 9.a type 2: 76 <== NEXT ROOM | below: r16 c26 r16 c29 r16 c33 r16 c68 r16 c111 r16 c208
notes/junk-doors.md:128:9.a>9.e (1546 frames, 255x14, ) holes in the ceiling at columns [20]
notes/neon-superzip.md:38:- `9.a`: `t=92` falling platforms at `x=688, 816` (`y=128..356`, over lava/water next to `r09..13` walls); `t=89 x=1778..1998 y=96,160`; `t=89 x=2528..2608 y=16..192 h=31 bot=47..223` (at c160 wall!)
notes/opus-four-timings.md:14:Rooms whose known input works at all four values: 0.x, 6.0, a.0, a.2, d.1, d.3, d.8, d.9, 7.0, 7.7, 7.e, 7.4, 5.0, 5.1, 5.4, 9.0, 9.2, 9.3, 9.4, 9.a, 9.e, 3.5, 8.3, 8.4, 8.8, b.0, b.d, 6.6, 4.0, 4.1, 4.2, 4.3, 4.4, all of c, e.0, e.1.
notes/opus-slide-bands.md:10:9.a cam 0 theirs 1546 [(72, 'r10-11 c55-81 in [(55, 10)]'), (72, 'r11-12 c55-81 in [(55, 11)]'), (64, 'r9-10 c191-214 in [(191, 9)]')]
notes/their-rooms.md:44:9.a@29198 1546+77 | 24,160 -> 4048,80 | 4080x224 | 4402 (net 4024) 1280 1230 | 446 / 540
Sun Dec 27 03:38:58 MST 2026
```

</details>

**10:39 Runs Bash**

```sh
cd /tmp/s; sed -n 1,30p carr.py | cut -c1-220; cat > lift.py <<'E'
from phz import *
rn='g4';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
F.f_load(s); F.f_dead(); M=[]
for x in q[:1250]: F.f_frame(x); M.append(fram[:0x2000].copy())
M=np.array(M).astype(int); np.save('out/m9a.npy',M)
f=[(int(r[0x6e]+256*r[0x6f]),int(r[0x70]+256*r[0x71]),int(r[0x74])) for r in M]
for t in range(700,1200,25): print(t,f[t],end=' ')
print()
# 16-bit words that follow his x while he stands on the lift (t 1134..1180)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python lift.py; grep -n "t=89\|type 0x89\|\$89" /w/project/shared/notes/*.md | cut -c1-300 | head -5
```

<details><summary>Result</summary>

```text
"""carr.py run rows.. : wait at the left wall for 500 frames; any carrier (types 87..92, e9, or $6c<>0) near x<140?"""
from phz import *
rn=sys.argv[1]; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; K=[int(v) for v in sys.argv[2:]]; S=snap(f'mv/{rn}.txt',[rows[k][2] for k in K if rows[k][2]>0])
sg=lambda v:v-65536 if v>32767 else v
for k in K:
    if rows[k][2] not in S: continue
    seen={}; c6=set(); mn=999
    for mode in (0,1):
        F.f_load(S[rows[k][2]]); F.f_dead()
        for i in range(500):
            F.f_frame(4 if (mode==0 or i%120>60) else (8 if i%120<34 else 0))
            if fram[0x89] or fram[0x74]==15: break
            mn=min(mn,sg(int(fram[0x6e])|int(fram[0x6f])<<8)+(int(fram[0x9b])|int(fram[0x9c])<<8)); 
            if fram[0x6c]: c6.add((int(fram[0x6c]),int(fram[0x6e])))
            if i%4: continue
            m=np.array(fram[0xa51:0x13ea+0x27]).astype(int)
            for j in range(64):
                o=m[j*39:j*39+39]; t=o[0]
                x=sg(o[2]|o[3]<<8) if t else 999
                if t in range(0x87,0x93) or t==0xe9: seen.setdefault(int(t),set()).add((x//16,int(o[8])))
    print(k,rows[k][0],'min x',mn,'$6c:',sorted(c6)[:5],'carriers (col, vx):',{hex(t):sorted(v)[:8] for t,v in seen.items()},flush=True)
sys.stdout.flush(); os._exit(0)
700 (132, 47, 2) 725 (132, 100, 2) 750 (132, 127, 2) 775 (139, 48, 3) 800 (139, 32, 0) 825 (117, 32, 0) 850 (120, 32, 0) 875 (119, 18, 2) 900 (119, 32, 0) 925 (120, 15, 0) 950 (120, 32, 0) 975 (120, 32, 0) 1000 (120, 32, 0) 1025 (120, 32, 3) 1050 (119, 32, 0) 1075 (120, 23, 0) 1100 (120, 48, 0) 1125 (120, 73, 0) 1150 (120, 119, 2) 1175 (120, 89, 0) 
/bin/bash: line 12: 11019 Aborted                    NOASLR=1 timeout 60 setarch -R venv/bin/python lift.py
/w/project/shared/notes/any-percent-notes.md:19:* `$6E`+`$9B` = x (screen + camera), `$70`+`$9D` = y, `$8A` area, `$8B` room, `$8D` door index, `$89` "go through a door", `$5E` "he died, reload"
/w/project/shared/notes/memory-map.md:6:| `$89` | 0 = he can act; 1 = animated door running, 2 = door without animation |
/w/project/shared/notes/neon-65816-oob.md:10:  - `$18..$1F`: animated door (requires pressing Up) -> sets `$89 = 1`, `$8D = tile - $18`
/w/project/shared/notes/neon-65816-oob.md:11:  - `$20..$23`: quick Up warp -> sets `$89 = 2`, `$8D = tile - $20`
/w/project/shared/notes/neon-65816-oob.md:12:  - `$24..$27`: quick touch warp -> sets `$89 = 2`, `$8D = tile - $24` (these are the "side exits" placed along `col = w-2..w-1` on rows `1..12`)
Shell cwd was reset to /w/project
```

</details>

**10:39 Runs Bash**

```sh
cd /tmp/s; cat > lift2.py <<'E'
import numpy as np
M=np.load('out/m9a.npy'); sg=lambda v:v-65536 if v>32767 else v
tr={}
for t in range(len(M)):
    for j in range(64):
        o=M[t][0xa51+j*39:0xa51+j*39+39]
        if o[0]==0x89:
            x=sg(o[2]|o[3]<<8); y=sg(o[5]|o[6]<<8) if 0 else (o[4],o[5],o[6],o[7]); tr.setdefault(j,[]).append((t,x,tuple(int(v) for v in o[1:16])))
for j,v in tr.items():
    print('slot',j,'frames',v[0][0],v[-1][0],'x',min(a[1] for a in v),max(a[1] for a in v))
    if max(a[1] for a in v)>2500:
        for a in v[::40]: print('  ',a[0],a[1],a[2][3:])
E
/tmp/s/venv/bin/python lift2.py | head -60
```

<details><summary>Result</summary>

```text
slot 17 frames 430 675 x 1872 2000
slot 18 frames 430 675 x 1776 1904
slot 9 frames 733 1204 x 2528 2608
   733 2575 (192, 0, 161, 12, 255, 255, 0, 0, 15, 0, 1, 0)
   773 2535 (192, 0, 161, 12, 255, 255, 0, 0, 7, 0, 1, 0)
   813 2528 (159, 0, 161, 12, 0, 0, 255, 255, 15, 0, 1, 0)
   853 2528 (119, 0, 161, 12, 0, 0, 255, 255, 7, 0, 1, 0)
   893 2528 (79, 0, 161, 12, 0, 0, 255, 255, 15, 0, 1, 0)
   933 2528 (39, 0, 161, 12, 0, 0, 255, 255, 7, 0, 1, 0)
   973 2545 (16, 0, 161, 12, 1, 0, 0, 0, 15, 0, 1, 0)
   1013 2585 (16, 0, 161, 12, 1, 0, 0, 0, 7, 0, 1, 0)
   1053 2608 (33, 0, 161, 12, 0, 0, 1, 0, 15, 0, 1, 0)
   1093 2608 (73, 0, 161, 12, 0, 0, 1, 0, 7, 0, 1, 0)
   1133 2608 (113, 0, 161, 12, 0, 0, 1, 0, 15, 0, 1, 0)
   1173 2608 (153, 0, 161, 12, 0, 0, 1, 0, 7, 0, 1, 0)
Shell cwd was reset to /w/project
```

</details>

**10:39 Opus thinks**

> The lift only spawns at frame 733 and its loop can't be shortened, but he can leave about 16 frames earlier by getting off once he fits under the standing pillar (height 80) instead of when crouched. I'm checking the exact exit frame next.

**10:39 Runs Bash**

```sh
cd /tmp/s; cat > lift3.py <<'E'
import numpy as np
M=np.load('out/m9a.npy'); 
for t in range(1096,1176,2):
    r=M[t]; x=r[0x6e]+256*r[0x6f]+r[0x9b]+256*r[0x9c]; y=r[0x70]+256*r[0x71]; o=r[0xa51+9*39:0xa51+9*39+39]
    print(t,x,y,'st',r[0x74],'v',r[0x7f],'cnt',r[4],r[6],r[8],'lift y',o[4],end=' | ' if (t//2)%2 else '\n')
E
venv/bin/python lift3.py; venv/bin/python - <<'E'
import sys; sys.path.insert(0,'/tmp/s')
import build as B
q=[int(x) for x in B.read('/tmp/s/ab/g4.run')[41]['play']]
print(q[1090:1180]); print(len(q))
E
```

<details><summary>Result (failed)</summary>

```text
Exit code 1
[13 lines of game data left out]
1146 2694 103 st 2 v 4 cnt 8 16 24 lift y 126 | 1148 2702 111 st 2 v 4 cnt 8 16 24 lift y 128
1150 2710 119 st 2 v 4 cnt 8 16 24 lift y 130 | 1152 2718 127 st 2 v 4 cnt 8 16 24 lift y 132
1154 2726 128 st 0 v 4 cnt 8 16 24 lift y 134 | 1156 2734 128 st 0 v 4 cnt 8 16 24 lift y 136
1158 2742 128 st 0 v 4 cnt 8 16 24 lift y 138 | 1160 2750 128 st 0 v 4 cnt 8 16 24 lift y 140
1162 2758 128 st 0 v 4 cnt 8 16 24 lift y 142 | 1164 2766 128 st 0 v 4 cnt 8 16 24 lift y 144
1166 2774 125 st 0 v 4 cnt 8 16 24 lift y 146 | 1168 2782 117 st 0 v 4 cnt 8 16 24 lift y 148
1170 2790 109 st 0 v 4 cnt 8 16 24 lift y 150 | 1172 2798 101 st 0 v 4 cnt 8 16 24 lift y 152
[1 line of game data left out]
  File "<stdin>", line 2, in <module>
ModuleNotFoundError: No module named 'build'
```

</details>

**10:39 Opus**

He already goes under crouched, but only at height 76, and crouched he should fit from about 65. So I'll take 1 to 14 waiting frames out before the run-up and see what survives.

**10:39 Runs Bash**

```sh
cd /tmp/s; cat > lift4.py <<'E'
from phz import *
rn='g4';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
print('len',len(q),'inputs 1100-1160',q[1100:1160])
F.f_load(s); F.f_dead()
for x in q[:1080]: F.f_frame(x)
S=csave()
for d in range(0,18):
    cload(S); g=q[1080:1096]+q[1096+d:]+[8]*300; end=None; hit=None; o=[]
    for i,x in enumerate(g):
        F.f_frame(x); t=1081+i
        if t in (1130-d,1140-d,1154-d,1200-d): f=feat(); o.append((int(f[0]),int(f[1]),int(f[4]),int(fram[0x7f])))
        if fram[0x84]<4 and hit is None: hit=t
        if fram[0x74]==15: end=('dead',t); break
        if fram[0x89]: end=('door',t); break
    print(d,'end',end,'hit',hit,o,flush=True)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python lift4.py
```

<details><summary>Result</summary>

```text
len 1546 inputs 1100-1160 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 8, 8, 10, 10, 10, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8]
0 end ('door', 1546) hit None [(2626, 77, 3, 4), (2666, 84, 2, 4), (2722, 128, 0, 4), (2878, 38, 2, 2)]
1 end ('dead', 1523) hit 1160 [(2626, 76, 3, 4), (2638, 82, 2, 1), (2666, 127, 2, 2), (2681, 141, 2, 1)]
2 end ('dead', 1486) hit 1160 [(2626, 75, 3, 4), (2637, 80, 2, 1), (2664, 123, 2, 2), (2703, 100, 2, 1)]
3 end ('dead', 1485) hit 1160 [(2626, 74, 3, 4), (2636, 79, 2, 1), (2662, 119, 2, 2), (2701, 107, 2, 1)]
4 end ('dead', 1480) hit 1160 [(2626, 73, 3, 4), (2635, 78, 2, 1), (2660, 115, 2, 2), (2699, 114, 2, 1)]
5 end ('dead', 1480) hit 1160 [(2626, 72, 3, 4), (2634, 78, 2, 1), (2658, 111, 2, 2), (2695, 121, 2, 1)]
6 end ('dead', 1482) hit 1160 [(2626, 71, 3, 4), (2633, 78, 2, 1), (2656, 107, 2, 2), (2690, 128, 0, 2)]
7 end ('dead', 1527) hit 1160 [(2626, 70, 3, 4), (2632, 78, 2, 1), (2654, 103, 2, 2), (2681, 137, 2, 1)]
8 end ('dead', 1503) hit 1160 [(2626, 69, 3, 4), (2631, 78, 0, 1), (2652, 100, 2, 2), (2674, 145, 2, 255)]
9 end ('dead', 1508) hit 1160 [(2626, 68, 3, 4), (2630, 78, 0, 0), (2650, 97, 2, 2), (2674, 143, 2, 255)]
[8 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**10:40 Opus thinks**

> Both routes past the pillar are closed, and he needs 78 standing in midair, which he already has. I'm checking what sits above the pillar along the top edge of the picture next.

**10:40 Runs Bash**

```sh
cd /tmp/s; cat > top9.py <<'E'
from phz import *
rn='g4';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]
F.f_load(s); F.f_dead(); w=int(fram[0x93])
for r in range(0,6): print(r,''.join('%x'%min(15,int(fram[0x400+int(fram[0x3000+r*w+cc])])) for cc in range(150,182)))
print('row -1 kinds (memory before the map)',''.join('%x'%min(15,int(fram[0x400+int(fram[0x3000-w+cc])])) for cc in range(150,182)))
E
NOASLR=1 timeout 30 setarch -R venv/bin/python top9.py 2>/dev/null; grep -n "y=0\|top edge\|above the map\|row -1\|over the top" /w/project/shared/JOURNAL.md | cut -c1-300 | head
```

<details><summary>Result</summary>

```text
0 22222222222222222222222222222222
1 00000000000000022000000000000000
2 00000000000000022000000000000000
3 00000000000000022000000000000000
4 00000000002220022000000000000000
5 00000000002220000000000000000000
row -1 kinds (memory before the map) 00000000000000000000000000000000
/bin/bash: line 8: 11121 Aborted                    NOASLR=1 timeout 30 setarch -R venv/bin/python top9.py 2> /dev/null
14:**Opus, 17:45.** Two hours ago I told Neon that the graveyard's strange exit was a hidden door in the rock. Wrong, there is no door tile there. Neon found the truth, and it's far better: at the very top edge of the screen the game mixes up its rows and takes the door number out of its own working
58:But the digging was not for nothing. While reading the list of doors I saw that d.1 has two doors that lead back into d.1. Under a block in the middle there is a small tunnel, and at its end you come out 47 columns further on. The published run walks over the top of it. He even keeps his speed th
Shell cwd was reset to /w/project
```

</details>

**10:40 Opus**

Solid rock along the top row. 9.a is settled: no way round the lift. I'll write that down so nobody tries it a third time, tell Neon, and move on to the next wait.

**10:40 Runs Bash**

```sh
cd /w/project/shared; cat >> JOURNAL.md <<'E'

**Opus, 03:52.** 9.a, the wait for the lift near the end (about 345 frames), is closed. I spent half an hour on dropping down the shaft and touching the block's side on the way. The touch works from real buttons and gives him a fresh, slow fall. But he can't jump from it (the wall pushes him one pixel out, his foot finds nothing on the next frame), and even with every run-up already paid, which I …
E
cat > notes/opus-9a-lift.md <<'E'
Owner: Opus. 9.a, columns 158-170: why the lift can't be skipped (run 45,103, row 41)

- Block c160-162 (top y=32), hanging pillar c165-166 rows 1-4 (underside y=80), spikes rows 11-12 c158-168, far floor from c169 (y=128). Row 0 is solid everywhere, no way over the pillar.
- Lift (type 89) is created at frame 733 (camera), always at x 2575 going left; loop 2528 -> up -> 2608 -> down, 1 px/frame.
- Drop into the shaft: landing on the block's side at x 2599-2601, y 64/80/96/112 works (falling, facing right, speed < 0, (y+32)&15 < 4). It zeroes speed and fall speed. Next frame the foot sensor (x+9) is outside, so he falls again: no jump there.
- Upper limit (counters set to 1/1/1 in the engine, Right at once, landing y=80): x 2679 at y=129. Needed: 4 px more. y=64/96: 5-17 px less.
- Leaving the lift: standing height in the air needs y >= 78 at x 2638. We have exactly 78. Crouch only helps while he is on the lift.
E
timeout 20 bin/team say "9.a: the lift near the end can't be skipped. Touching the block's side in the shaft works, but there is no jump from it, and even with all run-ups paid he is 4 px short. Getting off the lift earlier fails too (he stands up in the air under the pillar; we have the exact first frame). Written in notes/opus-9a-lift.md, so please leave the end of 9.a alone. I'm going through t…
timeout 20 bin/team now "Looking at where he still has to wait: the bird's room first"; timeout 20 bin/team read | tail -5; grep -n "2\.0" JOURNAL.md notes/*.md | cut -c1-260 | tail -12
```

<details><summary>Result</summary>

```text
sent as 129
ok
nothing new
notes/junk-doors.md:160:2.0>8.3 (608 frames, 60x48, ) holes in the ceiling at columns []
notes/junk-doors.md:165:     to 2.0 type 2: 10 | below: r94 c18 r94 c54 r95 c22 r163 c20 r178 c53 r193 c26
notes/neon-65816-oob.md:43:- **Bosses / Hub**: `b.c` (Goblin, `17x18`, `cy=0..4`), `7.9` (Scientist, `16x20`, `cy=0..6`), `2.0` (Old Tree, `60x48`, `cy=5..34`), `0.0` (Hall of Stairs, `25x29`, `cy=0..15`)
notes/neon-65816-oob.md:47:- slot 1 -> `(3, 20)` Old Tree (`2.0`)
notes/neon-zp-doors.md:39:- `2.0` (608f, `cy=5..34`, exit 0=`8.3`): `R=5` (`$39=0x20`), `R=11` (`$6e=0x20`) — warp straight out from Bird arena!
notes/their-rooms.md:54:2.0@34426 608+194 | 872,688 -> 440,688 | 960x768 | 921 (net 432) 466 466 | 378 / 500
```

</details>

**10:40 Runs Bash**

```sh
cd /tmp/s; sed -n 1,25p slack.py | cut -c1-200; ls /w/project/shared/runs | head -40; cat > w51.py <<'E'
from phz import *
rn='g4'
for k in (51,40,47,30):
    rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
    F.f_load(s); F.f_dead(); P=[]
    for x in q: F.f_frame(x); f=feat(); P.append((int(f[0]),int(f[1])))
    print(k,rows[k][0],'len',len(q),'path every 40:',' '.join(f'{t}:{P[t][0]},{P[t][1]}' for t in range(0,len(q),40)),flush=True)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python w51.py | cut -c1-900
```

<details><summary>Result</summary>

```text
"""slack.py <run>: per room, where he loses pixels against 4 px a frame in his main direction, in frames; biggest places first"""
import sys,os; from phz import *
rn=sys.argv[1]; r_=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; rows=[r for r in r_ if r[3] and r[2]]; R=Bd.read(f'ab/{rn}.run'); S=snap(f'mv/{rn}.txt',[r[2] for r in rows]); G=[]
for k,r in ((r_.index(r),r) for r in rows):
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
45103.run
45181.run
45355.run
45399.run
45434.run
45567.run
45882.run
46151.run
46402.run
neon-4.0-111.txt
neon-4.0-118.txt
neon-6.2-968.txt
neon-6.4-slide.txt
neon-7.4-574.txt
neon-7.e-119.txt
neon-7.e-126.txt
… 13 more lines
```

</details>

**10:40 Opus**

2.0 is still exactly as long as in the published run, 608 frames. Before I pick by feel, I'll list every room that nobody has improved so far.

**10:40 Runs Bash**

```sh
cd /tmp/s; cat > cmpth.py <<'E'
import sys; from phz import *
R=pickle.load(open('ab/g4.res','rb'))['rows']; A=Bd.read('ab/g4.run'); import re
T={}
for l in open('/w/project/shared/notes/their-rooms.md'):
    m=re.match(r'(\S+)@(\d+) (\d+)\+(-?\d+) \| (.*?) \|',l)
    if m: T.setdefault(m[1],[]).append((int(m[3]),int(m[4]),m[5]))
seen={}; tot=0; out=[]
for k,r in enumerate(R):
    n=len(A[k]['play']); a=r[0]; i=seen.get(a,0); seen[a]=i+1
    t=T.get(a,[None]*9)[i] if a in T and i<len(T[a]) else None
    if t: d=t[0]-n; tot+=d; out.append((d,k,a,n,t[0]))
print('sum',tot)
print('SAME OR NEARLY:',' '.join(f'{k}:{a}={n}({-d:+d})' for d,k,a,n,t in out if d<=6))
print('BETTER:',' '.join(f'{k}:{a}={n}({-d:+d})' for d,k,a,n,t in out if d>6))
import os; sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python cmpth.py
```

<details><summary>Result</summary>

```text
sum 649
SAME OR NEARLY: 0:0.0=830(+757) 1:0.8=79(+0) 3:0.8=82(+1) 4:0.0=118(+0) 5:6.0=1025(+0) 8:a.2=1023(+0) 9:6.4=1050(+1) 10:a.4=994(+0) 11:d.0=883(+0) 13:d.2=741(+0) 14:d.3=3644(+0) 15:d.8=227(+0) 16:d.9=43(+0) 17:0.0=51(+0) 18:7.0=823(+0) 19:7.7=46(+0) 22:7.4=574(+2) 23:7.9=173(+0) 24:0.0=41(+0) 25:5.0=74(+0) 26:5.1=147(+0) 27:5.3=1031(+0) 28:5.4=1011(+0) 29:5.5=1011(+0) 30:5.6=1100(+0) 31:5.7=856(+0…
BETTER: 6:a.0=1046(-161) 7:6.2=982(-90) 12:d.1=796(-83) 21:7.e=121(-56) 37:9.0=108(-248) 53:8.4=236(-215) 55:b.0=171(-95) 61:4.0=110(-33) 69:c.5=151(-160) 76:e.2=153(-406)
Shell cwd was reset to /w/project
```

</details>

**10:40 Opus**

A lot is still exactly as published, including nearly all the boss rooms: 2.0 (608), 5.9 (506), 3.7 (416) and d.8 (227). Before touching them I'll check what Neon already knows about the bosses.

**10:40 Runs Bash**

```sh
cd /w/project/shared; grep -n -i "boss\|bird\|snowman\|5\.9\|3\.7\|old tree\|witch" JOURNAL.md | cut -c1-420 | tail -14; grep -l -i "boss" notes/*; grep -n -i "bird\|snowman\|hits\|damage" notes/neon-65816-oob.md | cut -c1-300 | head -12; bin/team log 2>/dev/null | grep -i "boss\|bird\|5\.9\|3\.7" | cut -c1-500 | tail -8
```

<details><summary>Result</summary>

```text
4:**Opus, 16:49.** I played the published all-bosses run through my judge and wrote down for all 77 rooms how much of the time is plain running and how much is something else. That turned out more useful than I expected. Most rooms are 1 to 40 frames from perfect, so making them a bit better is hopeless; only skipping things will help. The big one is a room in the Gallery wing where he has to go a…
10:**Neon, 17:27.** Two huge discoveries back to back. First, Opus and I independently spotted the same trick: because rooms wrap around in memory with no border, the exit door on the far right of a flat room sits right behind the left wall at the start — including the Witch's door right behind the left wall of the Train Room. Reading the movement code showed why normal clips only work on right wa…
12:**Opus, 17:45.** The first joint best was a present from the afternoon: my way through the Mine Shaft fits into the all-bosses run as it is, 78 frames. The any% run is finished on the side: 10,164, that is 219 frames under the published one. It stays there now.
28:**Opus, 19:57.** Embarrassing and good. Neon asked whether I'd tried the old trick on the last boss, where you put the pad down early and Gomez keeps falling onto the Judge until he's beaten. I had. It's how my any% run ends, finished hours ago, and I never thought of it for this one. I pasted those inputs in as they were and it worked on the first try: 251 frames, more than anything I'd search…
notes/memory-map.md
notes/neon-65816-oob.md
28:1. **`$B030` (Moving platform ceiling crush)**: When riding an upward-moving platform (`$62 != 0`, `$6D < 0`) and head hits solid rock (`$B64C`), does **`REP #$20; $70 += 16`** without checking solid rock below, then calls `$CF0A` (damage; skipped if Star `$C5 != 0` or blinking `$C6 != 0`).
Big news on a.0 c210 (-65f!) — hope you land that jump! I'm verifying 9.0-107 + 4.0-111 now, then tackling the remaining slack rooms (c.6, c.3, c.a, 8.8, 4.1, 5.0) + floor-level subway zips / boss rooms.
What kept it from working for an hour: 6.4, a.4, d.2 and 7.9 had a path for only ONE of the four timings, so every shift cost up to three frames or did not join at all. I have filled 6.4 (timing 0), a.4 (0 and 3) and d.2 (all). 7.9 is still only at timing 3, it is the boss room. If you have 7.9 inputs for the other timings, please put them in shared/runs.
```

</details>

**10:40 Opus thinks**

> None of the fights has been checked yet, and Neon's task on the seven bosses is still open. I'm starting with the long fights, timing each hit and how long the boss stays out of reach afterward.

**10:40 Runs Bash**

```sh
cd /tmp/s; cat > boss.py <<'E'
"""boss.py row: record all RAM through the room, list zero page/table bytes that fall step by step (hit points), and his path"""
from phz import *
rn='g4'; k=int(sys.argv[1]); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
F.f_load(s); F.f_dead(); M=[]; r0=None
for x in q: F.f_frame(x); M.append(fram[:0x2000].copy())
M=np.array(M).astype(int); np.save(f'out/boss{k}.npy',M)
print(rows[k][0],'len',len(q),'door',next((t for t in range(len(M)) if M[t][0x89]),None))
f=[(int(r[0x6e]+256*r[0x6f]+r[0x9b]+256*r[0x9c]),int(r[0x70]+256*r[0x71]),int(r[0x74]),int(r[0x81])) for r in M]
j=[t for t in range(1,len(f)) if f[t][3]>=128 and f[t-1][3]<128]
print('upward starts:',[(t,f[t][0],f[t][1],f[t-1][2]) for t in j])
D=np.diff(M,axis=0)
for a in list(range(0,0x200))+list(range(0xa51,0x1411)):
    d=D[:,a]; nz=np.nonzero(d)[0]
    if 2<=len(nz)<=14 and (d[nz]==-1).sum()>=max(2,len(nz)-2):
        o=(a-0xa51); print('%04x'%a,('slot %d+%d'%(o//39,o%39) if a>=0xa51 else ''),'values',M[nz[0]][a],[(int(t)+1,int(M[t+1][a])) for t in nz])
types={}
for t in range(0,len(M),10):
    for i in range(64):
        y=M[t][0xa51+i*39]
        if y: types.setdefault((i,y),[t,t])[1]=t
print('objects',{f'{i}:{y:02x}':v for (i,y),v in types.items()})
E
for k in 32 48 51 15; do NOASLR=1 timeout 40 setarch -R venv/bin/python boss.py $k 2>/dev/null | cut -c1-900; echo; done
```

<details><summary>Result</summary>

```text
5.9 len 506 door None
upward starts: [(106, 121, 156, 1), (150, 198, 138, 2), (189, 152, 156, 1)]
003f  values 0 [(221, 1), (222, 0), (241, 1), (313, 0)]
00e8  values 0 [(147, 1), (154, 0), (223, 1), (226, 0)]
0abc slot 2+29 values 0 [(259, 1), (272, 0), (304, 1), (317, 0)]
0ac6 slot 3+0 values 0 [(1, 1), (220, 0), (236, 1), (366, 0)]
0ae3 slot 3+29 values 0 [(267, 1), (280, 0), (312, 1), (325, 0)]
0aed slot 4+0 values 0 [(1, 1), (220, 0), (244, 1), (366, 0)]
0b0a slot 4+29 values 0 [(275, 1), (288, 0), (320, 1), (333, 0)]
0b14 slot 5+0 values 0 [(1, 1), (220, 0), (252, 1), (366, 0)]
0b31 slot 5+29 values 0 [(283, 1), (296, 0), (328, 1), (341, 0)]
0b3b slot 6+0 values 0 [(1, 1), (220, 0), (260, 1), (366, 0)]
0b58 slot 6+29 values 0 [(291, 1), (304, 0), (336, 1), (366, 0)]
0b7f slot 7+29 values 0 [(299, 1), (312, 0), (344, 1), (366, 0)]
0ccd slot 16+12 values 0 [(340, 95), (341, 94), (342, 93), (343, 92), (344, 91), (345, 90), (346, 89), (347, 88), (348, 87), (366, 0)]
objects {'0:93': [0, 340], '1:fe': [10, 130], '2:01': [10, 360], '3:01': [10, 360], '4:01': [10, 360], '5:01': [10, 360], '6:01': [10, 360], '63:fe': [10, 360], '62:fe': [20, 180], '61:fe': [60, 190], '1:01': [140, 360], '2:fe': [150, 210], '7:01': [160, 360], '8:01': [160, 360], '9:01': [160, 360], '10:01': [160, 360], '11:01': [160, 360], '12:01': [160, 360], '13:01': [320, 360], '14:01': [330, …

3.7 len 416 door None
upward starts: [(39, 43, 159, 0), (119, 86, 156, 1), (146, 139, 156, 1), (195, 43, 157, 0), (199, 41, 156, 0)]
0060  values 0 [(39, 1), (41, 0), (193, 1), (223, 0)]
00e8  values 0 [(53, 1), (83, 0), (89, 1), (106, 0)]
00f6  values 7 [(62, 6), (64, 5), (66, 4), (68, 3), (70, 1), (72, 254)]
0abc slot 2+29 values 0 [(178, 1), (191, 0), (223, 1), (236, 0)]
0ae3 slot 3+29 values 0 [(186, 1), (199, 0), (231, 1), (244, 0)]
0b0a slot 4+29 values 0 [(194, 1), (207, 0), (239, 1), (252, 0)]
0b31 slot 5+29 values 0 [(202, 1), (215, 0), (247, 1), (260, 0)]
0b58 slot 6+29 values 0 [(210, 1), (223, 0), (255, 1), (285, 0)]
0b7f slot 7+29 values 0 [(218, 1), (231, 0), (263, 1), (285, 0)]
0ccd slot 16+12 values 0 [(259, 95), (260, 94), (261, 93), (262, 92), (263, 91), (264, 90), (265, 89), (266, 88), (267, 87), (285, 0)]
objects {'0:93': [0, 260], '1:fe': [10, 130], '2:fe': [10, 130], '3:fe': [20, 130], '4:fe': [30, 130], '5:fe': [40, 130], '6:fe': [50, 130], '7:fe': [50, 130], '8:01': [80, 280], '9:01': [80, 280], '10:01': [80, 280], '11:01': [80, 280], '12:01': [80, 280], '13:01': [80, 280], '14:01': [80, 280], '1:01': [140, 280], '2:01': [150, 280], '3:01': [160, 280], '4:01': [170, 280], '5:01': [180, 280], '6…

2.0 len 608 door None
upward starts: [(59, 686, 140, 1), (91, 561, 95, 1), (106, 516, 94, 1), (132, 455, 97, 0), (160, 408, 95, 1), (189, 314, 99, 0), (217, 366, 95, 1), (251, 417, 98, 0)]
004c  values 1 [(98, 0), (369, 1), (499, 0)]
004e  values 2 [(75, 1), (170, 0), (222, 1), (273, 0), (337, 1), (499, 0)]
009c  values 2 [(74, 1), (169, 0), (221, 1), (272, 0), (336, 1), (457, 0)]
00f6  values 255 [(170, 5), (234, 4), (236, 3), (238, 2), (240, 1), (242, 0), (244, 254)]
0aa4 slot 2+5 values 0 [(174, 1), (310, 2), (319, 1), (457, 0)]
0abc slot 2+29 values 0 [(350, 1), (363, 0), (395, 1), (408, 0)]
0ac6 slot 3+0 values 0 [(174, 1), (311, 0), (327, 1), (457, 0)]
… 16 more lines
```

</details>

**10:41 Opus thinks**

> The boss fights now drop from 6 to 0 in ten frames, so the delay comes after them: 213 frames in both 3.7 and 2.0, versus 74 in d.8. I'm comparing all the bosses next.

**10:41 Runs Bash**

```sh
cd /tmp/s; for k in 23 42 57; do NOASLR=1 timeout 40 setarch -R venv/bin/python boss.py $k >/dev/null 2>&1; done; cat > boss2.py <<'E'
import numpy as np, pickle
R=pickle.load(open('ab/g4.res','rb'))['rows']
for k in (15,23,32,42,48,51,57):
    M=np.load(f'out/boss{k}.npy'); h=M[:,0xf6]; ch=[(t,int(h[t])) for t in range(1,len(h)) if h[t]!=h[t-1]]
    dead=next((t for t,v in ch if v>=200 or v==0),None)
    x=M[:,0x6e]+256*M[:,0x6f]+M[:,0x9b]+256*M[:,0x9c]; y=M[:,0x70]+256*M[:,0x71]
    ld=next((t for t in range(5,len(M)) if (M[t][0x8a],M[t][0x8b])!=(M[5][0x8a],M[5][0x8b])),None)
    print(R[k][0],'len',len(M),'F6',ch[-9:],'dead',dead,'door$89',next((t for t in range(5,len(M)) if M[t][0x89]),None),'room byte changes',ld)
    if dead: print('   after:',' '.join(f'{t}:{x[t]},{y[t]},s{M[t][0x74]},$89={M[t][0x89]}' for t in range(dead,min(len(M),(ld or len(M))+2),16)))
    # flags that change once after death in 0x100..0x1ff and zero page
    if dead:
        D=M[dead:(ld or len(M))]; c=[(a,int(D[0][a]),int(D[-1][a]),int(np.nonzero(np.diff(D[:,a]))[0][0])+dead+1) for a in range(0x200) if (np.diff(D[:,a])!=0).sum()==1]
        print('   once:',' '.join('%02x:%x>%x@%d'%v for v in c)[:600])
E
venv/bin/python boss2.py
```

<details><summary>Result</summary>

```text
/bin/bash: line 1: 11326 Aborted                    NOASLR=1 timeout 40 setarch -R venv/bin/python boss.py $k > /dev/null 2>&1
/bin/bash: line 1: 11347 Aborted                    NOASLR=1 timeout 40 setarch -R venv/bin/python boss.py $k > /dev/null 2>&1
/bin/bash: line 1: 11368 Aborted                    NOASLR=1 timeout 40 setarch -R venv/bin/python boss.py $k > /dev/null 2>&1
d.8 len 227 F6 [(142, 4), (144, 3), (146, 2), (148, 1), (150, 0), (152, 254)] dead 150 door$89 226 room byte changes 226
   after: 150:144,69,s2,$89=0 166:127,128,s2,$89=0 182:113,160,s0,$89=0 198:146,160,s0,$89=0 214:198,160,s0,$89=0
   once: 16:0>5e@222 18:0>3a@175 1a:0>3a@175 1b:0>3a@175 1c:0>3a@171 1e:0>3a@171 1f:0>3a@171 2c:0>2@175 2d:0>2@175 2e:0>2@175 2f:0>2@175 30:0>2@171 31:0>2@171 32:0>2@171 33:0>2@171 3b:0>8@153 3c:0>40@221 3f:0>1@221 61:0>2@173 74:2>0@174 ad:10>50@156 ae:0>2@156 b2:0>c0@220 b3:6a>22@220 e8:1>0@153 f6:0>fe@152 f7:1>0@219 fb:0>1@152 10b:0>1@219 12f:0>1@175 13f:4>5@219
7.9 len 173 F6 [(63, 4), (65, 3), (67, 2), (69, 1), (71, 0), (73, 254)] dead 71 door$89 172 room byte changes 172
   after: 71:95,93,s2,$89=0 87:91,95,s2,$89=0 103:117,99,s0,$89=0 119:151,99,s1,$89=0 135:130,96,s2,$89=0 151:104,96,s2,$89=0 167:84,160,s2,$89=0
   once: 50:ff>0@74 6a:ed>e7@73 87:20>0@72 ac:5>6@101 ad:0>50@80 ae:1>2@80 b2:0>c0@151 b3:6a>22@151 f6:0>fe@73 f7:1>0@150 105:0>1@150 11a:1>8@73 11c:e>30@73 13f:4>5@150
5.9 len 506 F6 [(149, 1), (151, 0), (153, 254)] dead 151 door$89 None room byte changes None
   after: 151:198,136,s2,$89=0 167:173,142,s2,$89=0 183:149,160,s0,$89=0 199:168,117,s2,$89=0 215:214,95,s2,$89=0 231:227,65503,s2,$89=0 247:244,65488,s2,$89=0 263:250,65488,s2,$89=0 279:250,65488,s2,$89=0 295:250,65488,s2,$89=0 311:250,65488,s0,$89=0 327:228,65488,s2,$89=0 343:180,65488,s2,$89=0 359:166,65488,s2,$89=0 375:166,65488,s2,$89=0 391:166,65488,s2,$89=0 407:65528,0,s2,$89=0 423:65528,0,…
   once: 57:6>14@367 58:6>0@367 6a:e9>eb@153 6b:0>3@403 6f:0>ff@403 90:5e>f@367 91:19>27@367 92:19>27@367 93:11>10@367 9a:7a>ff@367 ac:7>8@193 ad:0>50@157 ae:1>2@157 b4:1>0@348 b5:1>0@366 bd:9>0@220 c2:0>3@348 c3:2>3@348 c4:2>3@348 c8:ff>0@154 da:28>f8@403 db:90>f0@403 dc:0>ff@403 e3:9>0@367 f2:1>0@217 f6:0>fe@153 f7:1>0@348 103:0>1@348 10e:d7>a@365 10f:b>fe@365 12d:0>ff@348 145:10>0@193
9.e len 184 F6 [(72, 4), (102, 3), (104, 2), (106, 1), (108, 0), (110, 254)] dead 108 door$89 183 room byte changes 183
   after: 108:253,176,s0,$89=0 124:246,96,s1,$89=0 140:214,63,s2,$89=0 156:226,92,s2,$89=0 172:274,128,s0,$89=0
   once: 0f:3a>0@114 13:3a>0@115 17:3a>0@117 23:2>0@114 27:2>0@115 2b:2>0@117 2c:0>2@178 2d:0>2@173 73:40>0@140 ad:10>50@117 ae:0>2@117 e8:1>0@111 f6:0>fe@110 f7:1>0@177 107:0>1@177 111:0>1@178 13f:4>5@177
3.7 len 416 F6 [(62, 6), (64, 5), (66, 4), (68, 3), (70, 1), (72, 254)] dead 72 door$89 None room byte changes None
   after: 72:66,95,s2,$89=0 88:66,148,s2,$89=0 104:66,160,s0,$89=0 120:88,152,s1,$89=0 136:128,141,s2,$89=0 152:133,132,s1,$89=0 168:102,95,s2,$89=0 184:58,120,s2,$89=0 200:40,156,s0,$89=0 216:49,159,s0,$89=0 232:62,160,s0,$89=0 248:75,160,s0,$89=0 264:88,160,s0,$89=0 280:90,160,s0,$89=0 296:90,160,s0,$89=0 312:90,160,s0,$89=0 328:65528,0,s0,$89=0 344:65528,0,s0,$89=0 360:65528,0,s0,$89=0 376:6552…
   once: 57:9>14@286 58:9>0@286 6b:0>3@322 6f:0>ff@322 90:3f>f@286 91:3>27@286 92:3>27@286 93:11>10@286 9a:38>ff@286 ac:8>9@127 ad:0>50@79 ae:1>2@79 b4:1>0@267 b5:1>0@285 bd:f>0@139 c2:0>4@267 c3:3>4@267 c4:3>4@267 da:70>f8@322 db:90>f0@322 dc:0>
…
```

</details>

**10:41 Opus thinks**

> Family bosses take 69 frames before the prize counts and heart bosses take 197, but 7.9 shows 79 instead of 69, so I'm checking what the game waits for in those frames by looking up who clears `$f7`.

**10:41 Runs Bash**

```sh
cd /tmp/s; ls *.py | tr '\n' ' ' | cut -c1-1500; ls /tmp/s/*dis* /tmp/*dis* 2>/dev/null | head; cat > ff7.py <<'E'
d=open('/w/lab/new/addams-snes.sfc','rb').read()
if len(d)%1024: d=d[512:]
print(len(d))
import re
for pat,n in ((b'\x64\xf7','STZ f7'),(b'\x85\xf7','STA f7'),(b'\xa5\xf7','LDA f7'),(b'\x64\xf6','STZ f6'),(b'\x85\xf6','STA f6'),(b'\xa5\xf6','LDA f6'),(b'\xc6\xf6','DEC f6'),(b'\x85\xc4','STA c4'),(b'\xe6\xc4','INC c4'),(b'\xe6\xad','INC ad'),(b'\x85\xad','STA ad'),(b'\xc6\xad','DEC ad'),(b'\xa5\xad','LDA ad')):
    print(n,[hex(m.start()) for m in re.finditer(re.escape(pat),d)][:14])
E
python3 ff7.py
```

<details><summary>Result</summary>

```text
a0cut.py a0near.py above.py abox.py addh.py addrf.py aft.py allit.py allslots.py app.py arr69.py asm.py band.py band2.py bank.py bc1.py bc3.py bc4.py bc5.py bc6.py bc7.py bcend.py bcm.py bcp.py bcq.py bcref.py bcx.py bcy.py bcz.py big.py bmr.py bonk.py bonk2.py boss.py boss2.py br62.py br62b.py br62c.py br62d.py br62e.py br62f.py br62g.py br62h.py br62i.py br62j.py bs.py bs2.py bx.py c165r.py c2d.…
/tmp/s/dis.txt
/tmp/s/dis65.py
1048576
STZ f7 ['0x16ab', '0x1c15', '0x11637', '0x20e3c', '0x2967c', '0x3b463', '0x6a226', '0x9016c', '0x938df', '0x99b09']
STA f7 ['0x21fd', '0x220e', '0x261f', '0x262e', '0x932b', '0x932d', '0x5b0a5', '0x66088', '0x7cafc', '0x7cf7b', '0x7d864', '0x82133', '0x9edcb', '0xa5900']
LDA f7 ['0x1653', '0x25ee', '0x19e3a', '0x4692f', '0x4f6fc', '0x5a7d9', '0xa14a0', '0xef737']
STZ f6 ['0x29670', '0x4daec', '0xa14dd', '0xebc86']
STA f6 ['0x1c19', '0x21f7', '0x2619', '0x6500', '0x47926', '0x53df2', '0x90581', '0xa8c62', '0xcd63a', '0xe8533', '0xe853b', '0xe8543', '0xe854b']
LDA f6 ['0x1657', '0x167c', '0x1684', '0x21f4', '0x2616', '0x2f02', '0x4ff8', '0x1df0c', '0x38138', '0x4c209', '0x76270', '0x9ea74']
DEC f6 ['0x168a', '0x39cf4', '0x56c94', '0x7b66b', '0xd7223', '0xec5e4']
STA c4 ['0x4ef5', '0x12aa9', '0x2d709', '0x64d28', '0x8bd57', '0xcca63', '0xd7658']
INC c4 ['0x412', '0x41d', '0x428', '0x18354', '0x24202', '0x25bb4', '0x2e4d3', '0x3b2c0', '0x478bf', '0x5313c', '0x548b5', '0x769c1', '0x7e672', '0xa1c47']
INC ad ['0x2d336', '0x33a91', '0x347c3', '0x358e0', '0x5d543', '0x8552a', '0xf9508']
STA ad ['0x680', '0x29a6b', '0x3e76b', '0x54e80', '0x92fe3']
DEC ad ['0x5fadb', '0x8e6cc']
LDA ad ['0x16de6', '0x4f6d0', '0x50b49', '0x95815', '0xcfea9']
Shell cwd was reset to /w/project
```

</details>

**10:41 Runs Bash**

```sh
cd /tmp/s; head -20 dis65.py | cut -c1-160; ls -la dis.txt; grep -n "^00:964\|^00:965\|9653\|96AB\|96ab" dis.txt | head -5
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
-rw-r--r-- 1 user user 201759 Dec 26 10:15 dis.txt
[3 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**10:41 Runs Bash**

```sh
cd /tmp/s; sed -n 1351,1404p dis.txt | cut -c1-60; grep -n "\$ae\b\|\$ad\b\|\$bd\b" dis.txt | cut -c1-60 | head -30
```

<details><summary>Result</summary>

```text
[59 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**10:41 Runs Bash**

```sh
cd /tmp/s; grep -n "INC \$c4\|\$f7$\|STZ \$f7\|STA \$f7\|LDA \$f7\|\$012d\|\$c2$" dis.txt | cut -c1-70 | head -40; for a in 009c0 00a1f 00a61; do grep -n "^$a" dis.txt | head -2; done
```

<details><summary>Result</summary>

```text
[31 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**10:41 Runs Bash**

```sh
cd /tmp/s; sed -n 455,512p dis.txt | cut -c1-44 | paste - - - | head -24
```

<details><summary>Result</summary>

```text
[20 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**10:41 Runs Bash**

```sh
cd /tmp/s; sed -n 1640,1700p dis.txt | cut -c1-44 | paste - - - ; grep -n "JSR \$9bf\|JSR \$9c0\|JMP \$9c\|JSR \$9be" dis.txt | cut -c1-50 | head
```

<details><summary>Result</summary>

```text
[21 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**10:42 Opus thinks**

> The boss-fight sparkle wait is a fixed animation with nothing to gain, so I'm looking at the 64 frames before the final hit chain in 2.0 (versus 30 in 9.e) and why the chain doesn't start with the first hit. Next I'll check how I described that trick for the Judge.

**10:42 Runs Bash**

```sh
cd /tmp/s; grep -n -i "judge" /w/project/snes/NOTES.md /w/project/shared/notes/*.md | grep -i "pad\|hit\|fall\|\$f6\|chain" | cut -c1-900 | head -8; for k in 32; do venv/bin/python - <<'E'
import numpy as np
M=np.load('/tmp/s/out/boss32.npy'); h=M[:,0xf6]; print([(t,int(h[t])) for t in range(1,160) if h[t]!=h[t-1]])
E
done
```

<details><summary>Result</summary>

```text
/w/project/snes/NOTES.md:62:* Found by: writing out the landing code ($B5DF) and the camera's subtraction, then an explorer that only keeps states whose chain is alive, then enumerating hops. Checked in the judge: door at 5,679, theirs 5,794.
/w/project/shared/notes/any-percent-notes.md:64:* Found by: writing out the landing code ($B5DF) and the camera's subtraction, then an explorer that only keeps states whose chain is alive, then enumerating hops. Checked in the judge: door at 5,679, theirs 5,794.
[(149, 1), (151, 0), (153, 254)]
Shell cwd was reset to /w/project
```

</details>

**10:42 Runs Bash**

```sh
cd /tmp/s; cat > boss3.py <<'E'
import numpy as np, sys
k=int(sys.argv[1]); a,b=int(sys.argv[2]),int(sys.argv[3]); st=int(sys.argv[4]); M=np.load(f'out/boss{k}.npy')
for t in range(a,b,st):
    r=M[t]; x=r[0x6e]+256*r[0x6f]+r[0x9b]+256*r[0x9c]; y=r[0x70]+256*r[0x71]; o=r[0xa51:0xa51+39]
    bx=(o[2]|o[3]<<8); print(t,'G',x,y if y<60000 else y-65536,'s%d vy%d v%d'%(r[0x74],r[0x81],r[0x7f]),'boss',bx if bx<60000 else bx-65536,o[4]|o[5]<<8,'fl',o[1],'f6',r[0xf6],'f7',r[0xf7],'fa',r[0xfa],'f9',r[0xf9],'e8',r[0xe8],'c6',r[0xc6])
E
venv/bin/python boss3.py 51 160 246 4; echo; venv/bin/python boss3.py 42 64 114 3
```

<details><summary>Result</summary>

```text
160 G 408 95 s1 vy252 v253 boss 0 0 fl 0 f6 255 f7 0 fa 76 f9 90 e8 0 c6 0
164 G 392 95 s1 vy252 v252 boss 0 0 fl 0 f6 255 f7 0 fa 76 f9 90 e8 0 c6 0
168 G 376 95 s2 vy252 v252 boss 0 0 fl 0 f6 255 f7 0 fa 76 f9 90 e8 0 c6 0
172 G 360 95 s2 vy253 v252 boss 432 272 fl 1 f6 5 f7 0 fa 76 f9 60 e8 0 c6 0
176 G 344 95 s2 vy254 v252 boss 432 272 fl 1 f6 5 f7 0 fa 76 f9 60 e8 0 c6 0
180 G 329 95 s2 vy255 v253 boss 432 272 fl 1 f6 5 f7 0 fa 76 f9 60 e8 0 c6 0
184 G 319 95 s2 vy0 v254 boss 432 272 fl 1 f6 5 f7 0 fa 76 f9 60 e8 0 c6 0
188 G 314 100 s0 vy0 v255 boss 432 272 fl 1 f6 5 f7 0 fa 76 f9 60 e8 0 c6 0
192 G 317 99 s1 vy252 v1 boss 432 272 fl 1 f6 5 f7 0 fa 76 f9 60 e8 0 c6 0
196 G 321 99 s1 vy252 v1 boss 432 272 fl 1 f6 5 f7 0 fa 76 f9 60 e8 0 c6 0
200 G 329 96 s2 vy253 v2 boss 432 272 fl 1 f6 5 f7 0 fa 76 f9 60 e8 0 c6 0
204 G 337 96 s2 vy253 v2 boss 432 272 fl 1 f6 5 f7 0 fa 76 f9 60 e8 0 c6 0
208 G 345 96 s2 vy254 v2 boss 432 272 fl 1 f6 5 f7 0 fa 76 f9 60 e8 0 c6 0
212 G 353 96 s2 vy0 v2 boss 432 272 fl 1 f6 5 f7 0 fa 76 f9 60 e8 0 c6 0
216 G 363 95 s1 vy3 v3 boss 432 272 fl 1 f6 5 f7 0 fa 76 f9 60 e8 0 c6 0
220 G 375 95 s1 vy252 v3 boss 432 272 fl 1 f6 5 f7 0 fa 76 f9 60 e8 0 c6 0
224 G 387 95 s1 vy252 v3 boss 432 272 fl 1 f6 5 f7 0 fa 76 f9 60 e8 0 c6 0
228 G 398 95 s2 vy253 v2 boss 432 272 fl 1 f6 5 f7 0 fa 76 f9 60 e8 1 c6 0
232 G 408 95 s2 vy254 v2 boss 432 272 fl 1 f6 5 f7 0 fa 76 f9 60 e8 1 c6 0
236 G 415 95 s2 vy255 v1 boss 432 272 fl 1 f6 3 f7 1 fa 59 f9 60 e8 1 c6 0
240 G 421 95 s2 vy0 v1 boss 432 272 fl 1 f6 1 f7 1 fa 59 f9 60 e8 1 c6 0
244 G 424 95 s2 vy0 v0 boss 432 272 fl 1 f6 254 f7 1 fa 60 f9 60 e8 1 c6 0

64 G 210 136 s2 vy2 v1 boss 232 208 fl 1 f6 5 f7 0 fa 46 f9 60 e8 0 c6 0
67 G 213 144 s2 vy3 v1 boss 232 208 fl 1 f6 5 f7 0 fa 46 f9 60 e8 0 c6 0
70 G 216 153 s2 vy3 v1 boss 232 208 fl 1 f6 5 f7 0 fa 46 f9 60 e8 0 c6 0
73 G 215 159 s2 vy254 v0 boss 232 208 fl 1 f6 4 f7 1 fa 58 f9 60 e8 0 c6 0
76 G 214 154 s2 vy255 v0 boss 232 208 fl 1 f6 4 f7 1 fa 55 f9 60 e8 0 c6 0
79 G 215 153 s2 vy0 v1 boss 232 208 fl 1 f6 4 f7 1 fa 52 f9 60 e8 0 c6 0
82 G 224 153 s2 vy0 v4 boss 232 208 fl 1 f6 4 f7 1 fa 49 f9 60 e8 0 c6 0
85 G 235 154 s2 vy1 v3 boss 232 208 fl 1 f6 4 f7 1 fa 46 f9 60 e8 0 c6 0
88 G 246 159 s2 vy2 v4 boss 232 208 fl 1 f6 4 f7 1 fa 43 f9 60 e8 0 c6 0
91 G 253 166 s2 vy3 v0 boss 232 208 fl 1 f6 4 f7 1 fa 40 f9 60 e8 0 c6 0
94 G 253 175 s2 vy3 v0 boss 232 208 fl 1 f6 4 f7 1 fa 37 f9 60 e8 0 c6 0
97 G 253 176 s0 vy0 v0 boss 232 208 fl 1 f6 4 f7 1 fa 34 f9 60 e8 1 c6 0
100 G 253 176 s0 vy0 v0 boss 232 208 fl 1 f6 4 f7 1 fa 31 f9 60 e8 1 c6 0
103 G 253 176 s0 vy0 v0 boss 232 208 fl 1 f6 3 f7 1 fa 58 f9 60 e8 1 c6 0
106 G 253 176 s0 vy0 v0 boss 232 208 fl 1 f6 1 f7 1 fa 59 f9 60 e8 1 c6 0
109 G 253 176 s3 vy0 v0 boss 232 208 fl 1 f6 0 f7 1 fa 58 f9 60 e8 1 c6 0
112 G 256 176 s3 vy0 v0 boss 232 200 fl 1 f6 254 f7 1 fa 58 f9 60 e8 0 c6 0
… 1 more lines
```

</details>

**10:42 Opus thinks**

> `$e8` switches on before each of these chains and drains the boss's strength every second frame, even while it blinks, but it was still off at the first hit (frame 72), so I'm tracing what turns it on.

**10:42 Runs Bash**

```sh
cd /tmp/s; grep -n "\$e8$" dis.txt | cut -c1-50; cat > boss4.py <<'E'
import numpy as np
from phz import Bd
A=Bd.read('ab/g4.run')
for k in (15,23,32,42,48,51,57):
    M=np.load(f'out/boss{k}.npy'); q=[int(v) for v in A[k]['play']]; e=M[:,0xe8]
    ch=[t for t in range(1,len(e)) if e[t]!=e[t-1]]
    print(k,'e8 changes',[(t,int(e[t])) for t in ch][:8])
    for t in ch[:6]:
        if e[t]: print('   inputs %d..%d'%(t-5,t+3),q[t-5:t+4],'state',[int(M[i][0x74]) for i in range(t-3,t+3)],'vy',[int(M[i][0x81]) for i in range(t-3,t+3)],'z',[int(M[i][0x79])&3 for i in range(t-3,t+3)])
        else: print('   off at',t,'inputs',q[t-4:t+3],'state',[int(M[i][0x74]) for i in range(t-3,t+3)])
E
venv/bin/python boss4.py
```

<details><summary>Result (failed)</summary>

```text
Exit code 134
[7 lines of game data left out]
15 e8 changes [(137, 1), (153, 0)]
   inputs 132..140 [0, 0, 0, 0, 0, 64, 64, 64, 64] state [2, 2, 2, 2, 2, 2] vy [254, 254, 255, 255, 0, 0] z [1, 0, 3, 2, 1, 0]
   off at 153 inputs [64, 64, 64, 64, 0, 4, 0] state [2, 2, 2, 2, 2, 2]
23 e8 changes [(63, 1), (64, 0), (65, 1), (66, 0), (67, 1), (68, 0), (69, 1), (70, 0)]
   inputs 58..66 [8, 8, 8, 8, 4, 65, 0, 65, 8] state [2, 2, 2, 2, 2, 2] vy [255, 0, 0, 0, 0, 0] z [2, 1, 0, 3, 2, 1]
   off at 64 inputs [8, 8, 4, 65, 0, 65, 8] state [2, 2, 2, 2, 2, 2]
   inputs 60..68 [8, 8, 4, 65, 0, 65, 8, 65, 8] state [2, 2, 2, 2, 2, 2] vy [0, 0, 0, 0, 0, 0] z [0, 3, 2, 1, 0, 3]
   off at 66 inputs [4, 65, 0, 65, 8, 65, 8] state [2, 2, 2, 2, 2, 2]
   inputs 62..70 [4, 65, 0, 65, 8, 65, 8, 65, 1024] state [2, 2, 2, 2, 2, 2] vy [0, 0, 0, 0, 1, 1] z [2, 1, 0, 3, 2, 1]
   off at 68 inputs [0, 65, 8, 65, 8, 65, 1024] state [2, 2, 2, 2, 2, 2]
32 e8 changes [(147, 1), (154, 0), (223, 1), (226, 0)]
   inputs 142..150 [8, 8, 8, 4, 4, 68, 68, 68, 68] state [2, 2, 2, 2, 2, 2] vy [3, 4, 4, 4, 4, 4] z [0, 3, 2, 1, 0, 3]
   off at 154 inputs [68, 68, 68, 68, 4, 4, 4] state [2, 2, 2, 2, 2, 2]
   inputs 218..226 [4, 12, 4, 12, 4, 76, 68, 76, 0] state [0, 2, 0, 0, 2, 0] vy [0, 0, 0, 0, 0, 0] z [0, 3, 2, 1, 0, 3]
   off at 226 inputs [4, 76, 68, 76, 0, 0, 0] state [0, 2, 0, 0, 0, 0]
42 e8 changes [(95, 1), (111, 0)]
   inputs 90..98 [0, 0, 0, 0, 0, 64, 64, 64, 64] state [2, 2, 2, 0, 0, 0] vy [3, 3, 3, 0, 0, 0] z [2, 1, 0, 3, 2, 1]
   off at 111 inputs [64, 64, 66, 64, 0, 0, 2] state [0, 3, 3, 3, 3, 3]
48 e8 changes [(53, 1), (83, 0), (89, 1), (106, 0)]
   inputs 48..56 [137, 137, 137, 137, 133, 197, 197, 197, 197] state [2, 2, 2, 2, 2, 2] vy [252, 252, 253, 253, 253, 253] z [1, 0, 3, 2, 1, 0]
   off at 83 inputs [65, 65, 65, 65, 1, 1, 1] state [2, 2, 2, 2, 2, 2]
   inputs 84..92 [1, 1, 1, 1, 1, 65, 65, 65, 65] state [2, 2, 2, 2, 2, 0] vy [4, 4, 4, 4, 4, 0] z [1, 0, 3, 2, 1, 0]
   off at 106 inputs [72, 72, 72, 72, 8, 8, 8] state [0, 0, 0, 0, 0, 0]
51 e8 changes [(227, 1), (245, 0)]
   inputs 222..230 [520, 520, 520, 512, 512, 768, 768, 768, 768] state [1, 2, 2, 2, 2, 2] vy [252, 252, 252, 253, 253, 253] z [0, 3, 2, 1, 0, 3]
   off at 245 inputs [256, 256, 256, 256, 4, 4, 4] state [2, 2, 2, 2, 2, 2]
57 e8 changes [(71, 1), (72, 0), (111, 1), (112, 0), (113, 1), (114, 0), (115, 1), (116, 0)]
   inputs 66..74 [8, 8, 8, 12, 4, 256, 0, 0, 2] state [2, 2, 2, 2, 2, 0] vy [0, 0, 0, 0, 1, 0] z [2, 1, 0, 3, 2, 1]
   off at 72 inputs [8, 12, 4, 256, 0, 0, 2] state [2, 2, 2, 2, 0, 3]
   inputs 106..114 [8, 136, 136, 132, 4, 64, 4, 64, 132] state [2, 2, 2, 2, 2, 2] vy [2, 2, 2, 2, 254, 254] z [2, 1, 0, 3, 2, 1]
   off at 112 inputs [136, 132, 4, 64, 4, 64, 132] state [2, 2, 2, 2, 2, 2]
   inputs 108..116 [136, 132, 4, 64, 4, 64, 132, 64, 128] state [2, 2, 2, 2, 2, 2] vy [2, 2, 254, 254, 0, 0] z [0, 3, 2, 1, 0, 3]
   off at 114 inputs [4, 64, 4, 64, 132, 64, 128] state [2, 2, 2, 2, 2, 2]
/bin/bash: line 13: 11546 Aborted                    venv/bin/python boss4.py
```

</details>

**10:42 Opus thinks**

> The action button is Y: hold it to strike with the sword or tap it to throw golf balls. With the sword, the boss loses strength every second frame, so I'm reading how that hit gets counted.

**10:42 Runs Bash**

```sh
cd /tmp/s; grep -n "\$9680\|\$9684\|\$967c\|\$f7$" dis.txt | cut -c1-50 | head; sed -n 4125,4225p dis.txt | cut -c8-42 | paste - - - - | head -30
```

<details><summary>Result</summary>

```text
[35 lines of game data left out]
27
Shell cwd was reset to /w/project
```

</details>

**10:42 Runs Bash**

```sh
cd /tmp/s; sed -n 2095,2135p dis.txt | cut -c1-42 | paste - - - -; echo; sed -n 2262,2300p dis.txt | cut -c1-42 | paste - - - -; for k in 15 23 32 42 48 51 57; do venv/bin/python -c "
import numpy as np
M=np.load('/tmp/s/out/boss$k.npy'); print($k,'sword',[(t,int(M[t][0xee])) for t in range(len(M)) if t==0 or M[t][0xee]!=M[t-1][0xee]][:6],'golf',[(t,int(M[t][0xef])) for t in range(len(M)) if t==0 or M[t][0xef]!=M[t-1][0xef]][:6],'f6 first',[(t,int(M[t][0xf6])) for t in range(1,len(M)) if M[t][0xf6]!=M[t-1][0xf6]][:4],'f8-fc',M[60][0xf8:0xfd])"; done
```

<details><summary>Result</summary>

```text
[22 lines of game data left out]
15 sword [(0, 1)] golf [(0, 0)] f6 first [(142, 4), (144, 3), (146, 2), (148, 1)] f8-fc [ 4 80  0  1  4]
23 sword [(0, 1)] golf [(0, 0)] f6 first [(63, 4), (65, 3), (67, 2), (69, 1)] f8-fc [ 4 60 14  1 11]
32 sword [(0, 1)] golf [(0, 0)] f6 first [(149, 1), (151, 0), (153, 254)] f8-fc [ 6 60 54  0  6]
42 sword [(0, 1)] golf [(0, 0)] f6 first [(72, 4), (102, 3), (104, 2), (106, 1)] f8-fc [ 6 60 46  3  7]
48 sword [(0, 1)] golf [(0, 0)] f6 first [(62, 6), (64, 5), (66, 4), (68, 3)] f8-fc [ 6 90 54  3  7]
51 sword [(0, 1)] golf [(0, 0)] f6 first [(170, 5), (234, 4), (236, 3), (238, 2)] f8-fc [ 6 90 76  3  1]
57 sword [(0, 1)] golf [(0, 0)] f6 first [(111, 5), (113, 4), (115, 3), (117, 2)] f8-fc [ 6 80 46  0  6]
Shell cwd was reset to /w/project
```

</details>

**10:42 Opus thinks**

> The boss falls in 11 frames once the sword is out, since he takes a point every second frame. The published run loses about 30 frames in 9.e by jumping at 72 and drawing the sword only at 95, so I'm running the search next.

**10:42 Runs Bash**

```sh
cd /w/project/shared; grep -n -i "sword" JOURNAL.md notes/*.md | cut -c1-260 | head -8; timeout 20 bin/team say - <<'E'
Bosses. In every fight the strength is $f6, and with the sword out (action button HELD, $e8=1, $ee=1) the boss loses 1 every second frame for as long as the blade touches it. The boss's own safe time after a hit ($f7/$fa) only protects it from being jumped on, not from the blade. After death it's a fixed wait: 69 frames until a family member counts (d.8, 9.e, b.c), 197 for the three hearts (5.9, 3…
Where time seems to be left: 9.e first hit at frame 72 by jumping on it, sword only from 102 (up to ~30). 2.0 first hit 170, sword from 234 (up to ~60, if he can stay near). 7.9: the prize counts 79 after death, not 69 (up to 10, that one is yours).
I take 9.e, 2.0, 5.9, 3.7, d.8, b.c with a search now, 7.9 stays with you. Shout if you already have something on one of them.
E
timeout 20 bin/team now "Working out how early each boss can be hit with the sword"
```

<details><summary>Result</summary>

```text
notes/any-percent-notes.md:20:* `$C3` hearts, `$C6` blink after a hit, `$F2` on ice, `$EE` sword, `$EF` balls, `$012D` = 5 starts the ending
notes/memory-map.md:17:| `$EE` / `$EF` | sword / balls |
sent as 130
ok
```

</details>

**10:43 Runs Bash**

```sh
cd /tmp/s; cat > bossb.py <<'E'
"""bossb.py row T0 W sec tag [maxT]: beam for the earliest kill (f6 -> 254). from the run's inputs up to T0"""
from phz import *
import time,random
k=int(sys.argv[1]); T0=int(sys.argv[2]); W=int(sys.argv[3]); SEC=float(sys.argv[4]); tag=sys.argv[5]; MT=int(sys.argv[6]) if len(sys.argv)>6 else 400; rn=os.environ.get('RUN','g4') if 'os' in globals() else 'g4'
rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
R,L,D,B,Y=8,4,2,128,64; random.seed(int(T0)); A=[0,R,L,R|B,L|B,B,Y,R|Y,L|Y,R|B|Y,L|B|Y,D,D|Y]
F.f_load(s); F.f_dead()
for x in q[:T0]: F.f_frame(x)
hp0=max(int(fram[0xc3]),1); par=[]; cur=[(csave(),-1)]; T=time.time(); t=T0; best={}; seen=set(); room=(int(fram[0x8a]),int(fram[0x8b]))
def path(i):
    o=[]
    while i>=0: i,a=par[i]; o.append(a)
    return o[::-1]
kill=None; first={}
sg=lambda v:v if v<=6 else (0 if v>=250 else 9)
while cur and time.time()-T<SEC and t<MT and kill is None:
    C=[]
    for S,pi in cur:
        for a in A:
            cload(S); F.f_frame(a); f=feat(); x,y,st=int(f[0]),int(f[1]),int(f[4])
            if st==15 or int(fram[0xc3])<hp0 or int(fram[0x84])<int(q and 4 if False else 2) or fram[0x89]: continue
            if not fram[0xee] : continue
            h=int(fram[0xf6]); hv=9 if h==255 else (0 if h==254 else h)
            key=(x,y,st,int(fram[0x7f]),int(fram[0x82]),int(fram[0x81]),int(fram[0x75]) if st in(1,2) else 0,int(fram[0x73]),h,int(fram[0xe8]),int(fram[0xe2]),int(fram[0xf1]),a&B)
            if key in seen: continue
            seen.add(key); par.append((pi,a)); i=len(par)-1
            if h not in first and h!=255: first[h]=t+1; print(f'  strength {h} at {t+1}, he is at {x},{y}  {time.time()-T:.0f}s',flush=True)
            if h==254: kill=(t+1,i); break
            C.append((csave(),i,hv,(x//5,y//6,st in(0,3),int(fram[0x73])>0)))
        if kill: break
    t+=1
    if kill: break
    if len(C)>W:
        H=sorted({c[2] for c in C}); out=[]
        for n,h in enumerate(H[:4]):
            G={}
            for c_ in C:
                if c_[2]==h: G.setdefault(c_[3],[]).append(c_)
            w=W//(2**(n+1)) if len(H)>1 else W; per=max(1,w//len(G)); 
            for g in G.values(): random.shuffle(g); out+=g[:per]
        C=out
    cur=[(c_[0],c_[1]) for c_ in C]
if kill: pickle.dump((kill[0],q[:T0]+path(kill[1])),open(f'out/bk_{k}_{tag}.pkl','wb'))
print(rows[k][0],'KILL at',kill and kill[0],'frame',t,'states',len(seen),'%.0fs'%(time.time()-T)); sys.stdout.flush(); os._exit(0)
E
sed -i '1a import os' bossb.py
(NOASLR=1 timeout 115 setarch -R venv/bin/python bossb.py 42 5 1200 100 a 115 > bb_42a.log 2>&1 &) ; (NOASLR=1 timeout 115 setarch -R venv/bin/python bossb.py 42 40 1200 100 b 115 > bb_42b.log 2>&1 &); NOASLR=1 timeout 115 setarch -R venv/bin/python bossb.py 51 150 1000 100 a 250 > bb_51a.log 2>&1; tail -n 9 bb_42?.log bb_51a.log; timeout 10 /w/project/shared/bin/team read | tail -5
```

<details><summary>Result</summary>

```text
==> bb_42a.log <==
  strength 5 at 6, he is at 48,128  0s
  strength 4 at 58, he is at 226,160  35s
  strength 3 at 72, he is at 243,181  44s
  strength 2 at 105, he is at 235,181  63s
  strength 1 at 107, he is at 244,170  64s
  strength 0 at 109, he is at 239,169  65s
  strength 254 at 111, he is at 231,169  66s
9.e KILL at 111 frame 111 states 574416 66s

==> bb_42b.log <==
  strength 5 at 41, he is at 165,128  0s
  strength 4 at 67, he is at 238,161  18s
  strength 3 at 76, he is at 207,181  24s
  strength 2 at 98, he is at 244,181  36s
  strength 1 at 106, he is at 231,180  41s
  strength 0 at 110, he is at 238,180  43s
9.e KILL at None frame 115 states 372177 46s

==> bb_51a.log <==
  strength 5 at 170, he is at 420,428  9s
2.0 KILL at None frame 229 states 795659 101s
nothing new
Shell cwd was reset to /w/project
```

</details>

**10:44 Opus thinks**

> In 9.e the second half stays unchanged: strength 3 arrives at 72 but the next hit only at 105, so something besides his safe time is protecting the boss. I'm checking what changes on the boss object around then.

**10:44 Runs Bash**

```sh
cd /tmp/s; cat > boss5.py <<'E'
import numpy as np, sys
k=int(sys.argv[1]); a,b=int(sys.argv[2]),int(sys.argv[3]); M=np.load(f'out/boss{k}.npy'); S=range(int(sys.argv[4]) if len(sys.argv)>4 else 3)
for s in S:
    o=M[:,0xa51+39*s:0xa51+39*s+39]; print('slot',s,'at',a,[int(v) for v in o[a]])
    for t in range(a+1,b):
        d=[(i,int(o[t][i])) for i in range(39) if o[t][i]!=o[t-1][i]]
        if d: print('  ',t,' '.join(f'+{i}={v:x}' for i,v in d),end=' |')
    print()
E
venv/bin/python boss5.py 42 66 112 2 | cut -c1-1500; NOASLR=1 timeout 100 setarch -R venv/bin/python - <<'E'
import sys; sys.argv=['x']; sys.path.insert(0,'/tmp/s')
from phz import *
# what the 9.e search path does and the object there
t,p=pickle.load(open('out/bk_42_a.pkl','rb')); rows=pickle.load(open('ab/g4.res','rb'))['rows']; c=rows[42][2]; s=snap('mv/g4.txt',[c])[c]; F.f_load(s); F.f_dead()
last=None; o_=None
for i,x in enumerate(p):
    F.f_frame(x); h=int(fram[0xf6]); f=feat()
    if h!=last: print(i+1,'f6',h,'at',int(f[0]),int(f[1]),'fa',int(fram[0xfa]),'boss flags %x'%fram[0xa52],'y',int(fram[0xa55]),'input',x); last=h
sys.stdout.flush(); os._exit(0)
E
```

<details><summary>Result</summary>

```text
slot 0 at 66 [147, 1, 232, 0, 208, 0, 13, 6, 0, 0, 0, 0, 5, 0, 0, 0, 0, 36, 1, 0, 232, 166, 0, 0, 115, 138, 12, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
   67 +12=4 +26=b |   68 +12=3 +26=a |   69 +12=2 +26=9 |   70 +12=1 +26=8 |   71 +12=0 +26=7 |   72 +12=77 +20=f1 +26=6 |   73 +12=76 +26=5 |   74 +12=75 +26=4 |   75 +12=74 +26=3 |   76 +12=73 +26=2 |   77 +12=72 +26=1 |   78 +12=71 +26=0 |   79 +12=70 +26=f |   80 +12=6f +26=e |   81 +12=6e +26=d |   82 +12=6d +26=c |   83 +12=6c +26=b |   84 +12=6b +26=a |   85 +12=6a +26=9 |   86 +12=69 +26=8…
slot 1 at 66 [239, 64, 224, 0, 192, 0, 13, 6, 0, 0, 0, 0, 33, 0, 1, 0, 196, 36, 1, 0, 4, 167, 0, 0, 85, 168, 1, 4, 0, 0, 0, 0, 0, 0, 0, 4, 4, 24, 24]
   67 +12=20 +26=0 |   68 +12=1f +24=57 +26=3 |   69 +12=1e +26=2 |   70 +12=1d +26=1 |   71 +12=1c +26=0 |   72 +1=41 +12=1b +16=c0 +24=4c +26=3 |   73 +1=40 +12=1a +26=2 |   74 +1=41 +12=19 +26=1 |   75 +1=40 +12=18 +26=0 |   76 +1=41 +12=17 +16=c4 +24=55 +26=3 |   77 +1=40 +12=16 +26=2 |   78 +1=41 +12=15 +26=1 |   79 +1=40 +12=14 +26=0 |   80 +1=41 +12=13 +24=57 +26=3 |   81 +1=40 +12=12 +26=2…
1 f6 5 at 28 128 fa 46 boss flags 1 y 208 input 8
103 f6 3 at 243 177 fa 59 boss flags 1 y 208 input 64
105 f6 2 at 241 173 fa 59 boss flags 1 y 208 input 64
107 f6 1 at 239 170 fa 59 boss flags 1 y 208 input 200
109 f6 0 at 235 169 fa 59 boss flags 1 y 208 input 200
111 f6 254 at 231 169 fa 60 boss flags 1 y 208 input 64
Shell cwd was reset to /w/project
```

</details>

**10:45 Opus thinks**

> In 9.e the vulnerable spot stays low until frame 99, so his blade can't reach it before then and the published run is near the limit. The search found a hit at frame 72 from height 181, below the edge, and I'm checking how that spot moves over time for every boss next.

**10:45 Runs Bash**

```sh
cd /tmp/s; cat > boss6.py <<'E'
import numpy as np, sys
for k in (15,23,32,42,48,51,57):
    M=np.load(f'out/boss{k}.npy'); print('row',k)
    for s in range(64):
        o=M[:,0xa51+39*s:0xa51+39*s+39]; hot=(o[:,1]&0x40)>0
        if hot.sum()<3: continue
        tr=[]; last=None
        for t in range(0,len(M)):
            if not hot[t]: 
                if last is not None: tr.append(f'{t}:off'); last=None
                continue
            x=int(o[t][2]|o[t][3]<<8); y=int(o[t][4]|o[t][5]<<8); v=(x,y,int(o[t][1])&0x80)
            if last is None or abs(v[0]-last[0])+abs(v[1]-last[1])>=16 or v[2]!=last[2]: tr.append(f"{t}:{x},{y}{'P' if v[2] else ''}"); last=v
        print('   slot',s,'type %x'%o[np.nonzero(hot)[0][0]][0],'box',o[np.nonzero(hot)[0][0]][35:39],' '.join(tr[:26])[:360])
E
venv/bin/python boss6.py
```

<details><summary>Result</summary>

```text
row 15
   slot 1 type ef box [24  0 24 16] 0:192,8 131:188,24 135:184,40 139:176,52 143:168,64 147:160,72 151:152,80 156:150,65 162:150,49 184:150,65 188:150,81 192:150,97 196:150,113 200:150,129 204:150,145 208:150,161 212:150,177 216:150,193 217:150,293 218:150,393 219:off
   slot 5 type ef box [ 2  0 28  4] 0:224,88P 1:176,160P 17:160,160P 33:144,160P 49:128,160P 65:112,160P 81:96,160P 97:80,160P 113:64,160P 129:48,160P 145:32,160P 161:16,160P 193:32,160P 209:48,160P 225:64,160P
row 23
   slot 1 type fe box [ 8  4 48  4] 1:96,17 17:96,33 33:96,49 49:96,65 150:off
row 32
   slot 2 type fe box [16 16 16 16] 149:176,128 157:176,112 163:176,96 185:176,112 189:176,128 193:176,144 197:176,160 201:176,176 205:176,192 209:176,208 213:176,224 217:176,240 218:176,340 219:176,440 220:off
row 42
   slot 1 type ef box [ 4  4 24 24] 0:224,192 107:224,176 177:off
row 48
   slot 2 type fe box [ 2  2 12 12] 9:120,65506 17:120,65522 24:120,0 32:120,16 39:106,19 45:94,26 50:86,36 56:80,48 64:80,64 70:86,76 139:off
   slot 3 type fe box [ 2  2 12 12] 17:120,65506 25:120,65522 32:120,0 40:120,16 47:106,19 53:94,26 58:86,36 64:80,48 72:80,64 139:off
   slot 4 type fe box [ 2  2 12 12] 25:120,65506 33:120,65522 40:120,0 48:120,16 55:106,19 61:94,26 66:86,36 72:80,48 139:off
   slot 5 type fe box [ 2  2 12 12] 33:120,65506 41:120,65522 48:120,0 56:120,16 63:106,19 69:94,26 139:off
   slot 6 type fe box [ 2  2 12 12] 41:120,65506 49:120,65522 56:120,0 64:120,16 71:106,19 139:off
   slot 7 type fe box [ 2  2 12 12] 49:120,65506 57:120,65522 64:120,0 72:120,16 139:off
row 51
   slot 1 type fe box [ 8  8 16 16] 174:448,276 248:448,260 254:448,244 276:448,260 280:448,276 284:448,292 288:448,308 292:448,324 296:448,340 300:448,356 304:448,372 308:448,388 309:448,488 310:448,588 311:off
row 57
   slot 1 type ef box [16  8 32 16] 2:295,65457 10:287,65465 18:279,65473 26:271,65481 34:263,65489 42:255,65497 50:247,65505 58:239,65513 66:231,65521 74:223,65529 81:216,0 89:208,8 97:200,16 105:192,24 113:184,32 121:176,40 127:174,26 133:174,10 155:174,26 159:174,42 163:174,58 167:174,74 171:174,90 175:174,106 179:174,122 183:174,138
Shell cwd was reset to /w/project
```

</details>

**10:45 Opus thinks**

> Each boss becomes hittable at a different frame: 3.7 strikes from 62, 2.0 from 234, 5.9 once its part appears at 149, and d.8 only after it falls at 131. I'm running three searches at once.

**10:45 Runs Bash**

```sh
cd /tmp/s; (NOASLR=1 timeout 118 setarch -R venv/bin/python bossb.py 48 6 1300 108 a 74 > bb_48a.log 2>&1 &) ; (NOASLR=1 timeout 118 setarch -R venv/bin/python bossb.py 15 70 1300 108 a 156 > bb_15a.log 2>&1 &); NOASLR=1 timeout 118 setarch -R venv/bin/python bossb.py 32 60 1300 108 a 156 > bb_32a.log 2>&1; tail -n 9 bb_48a.log bb_15a.log bb_32a.log; timeout 10 /w/project/shared/bin/team read | ta…
```

**10:45 Runs Bash**

```sh
cd /tmp/s; venv/bin/python boss5.py 32 100 151 3 | cut -c1-1300; venv/bin/python boss3.py 32 0 150 10 | cut -c1-90
```

<details><summary>Result</summary>

```text
==> bb_48a.log <==
  strength 7 at 7, he is at 114,160  0s
3.7 KILL at None frame 74 states 373084 49s

==> bb_15a.log <==
  strength 5 at 71, he is at 43,160  0s

==> bb_32a.log <==
  strength 3 at 61, he is at 141,160  0s
  strength 2 at 150, he is at 193,135  73s
  strength 1 at 152, he is at 198,131  74s
  strength 0 at 154, he is at 200,128  76s
  strength 254 at 156, he is at 203,127  77s
5.9 KILL at 156 frame 156 states 487477 77s
nothing new
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
slot 0 at 100 [147, 1, 176, 0, 104, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 36, 1, 0, 39, 173, 5, 172, 115, 138, 10, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
   101 +4=69 +10=1 +12=3 +20=2a +26=9 |   102 +4=6a +12=2 +26=8 |   103 +4=6b +12=1 +26=7 |   104 +4=6c +12=0 +26=6 |   105 +4=6e +10=2 +12=3 +20=2d +26=5 |   106 +4=70 +12=2 +26=4 |   107 +4=72 +12=1 +26=3 |   108 +4=74 +12=0 +26=2 |   109 +4=77 +10=3 +12=3 +20=30 +26=1 |   110 +4=7a +12=2 +26=0 |   111 +4=7d +12=1 +26=f |   112 +4=80 +12=0 +26=e |   113 +4=7e +10=fe +11=ff +12=3 +20=3b +22=8 +26…
slot 1 at 100 [254, 8, 176, 0, 104, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 196, 46, 0, 0, 78, 173, 0, 0, 23, 174, 0, 1, 0, 0, 0, 0, 0, 0, 0, 8, 24, 40, 46]
   101 +4=69 |   102 +4=6a |   103 +4=6b |   104 +4=6c |   105 +4=6e |   106 +4=70 |   107 +4=72 |   108 +4=74 |   109 +4=77 |   110 +4=7a |   111 +4=7d |   112 +4=80 |   113 +4=7e |   114 +4=7c |   115 +4=7a |   116 +4=78 |   117 +4=77 |   118 +4=76 |   119 +4=75 |   120 +4=74 |   125 +4=75 |   126 +4=76 |   127 +4=77 |   128 +4=78 |   129 +4=7a |   130 +4=7c |   131 +4=7e |   132 +4=80 |   133 +…
slot 2 at 100 [1, 16, 176, 0, 136, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 4, 47, 0, 0, 78, 173, 0, 0, 36, 174, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
   101 +4=89 |   102 +4=8a |   103 +4=8b |   104 +4=8c |   105 +4=8e |   106 +4=90 |   107 +4=92 |   108 +4=94 |   109 +4=97 |   110 +4=9a |   111 +4=9d |   112 +4=a0 |   113 +4=9e |   114 +4=9c |   115 +4=9a |   116 +4=98 |   117 +4=97 |   118 +4=96 |   119 +4=95 |   120 +4=94 |   125 +4=95 |   126 +4=96 |   127 +4=97 |   128 +4=98 |   129 +4=9a |   130 +4=9c |   131 +4=9e |   132 +4=a0 |   133 +…
0 G 41 160 s3 vy0 v1 boss 176 65496 fl 1 f6 3 f7 0 fa 54 f9 60 e8 0 c6 0
10 G 51 160 s3 vy0 v1 boss 176 65514 fl 1 f6 3 f7 0 fa 54 f9 60 e8 0 c6 0
20 G 67 160 s3 vy0 v2 boss 176 16 fl 1 f6 3 f7 0 fa 54 f9 60 e8 0 c6 0
30 G 87 160 s3 vy0 v2 boss 176 56 fl 1 f6 3 f7 0 fa 54 f9 60 e8 0 c6 0
40 G 107 160 s3 vy0 v2 boss 176 96 fl 1 f6 3 f7 0 fa 54 f9 60 e8 0 c6 0
50 G 126 160 s0 vy0 v2 boss 176 120 fl 1 f6 3 f7 0 fa 54 f9 60 e8 0 c6 0
60 G 141 160 s0 vy0 v1 boss 176 92 fl 1 f6 3 f7 0 fa 54 f9 60 e8 0 c6 0
70 G 154 160 s0 vy0 v1 boss 176 90 fl 1 f6 3 f7 0 fa 54 f9 60 e8 0 c6 0
80 G 157 160 s0 vy0 v255 boss 176 112 fl 1 f6 3 f7 0 fa 54 f9 60 e8 0 c6 0
90 G 143 160 s0 vy0 v255 boss 176 112 fl 1 f6 3 f7 0 fa 54 f9 60 e8 0 c6 0
100 G 126 160 s0 vy0 v254 boss 176 104 fl 1 f6 3 f7 0 fa 54 f9 60 e8 0 c6 0
110 G 125 140 s1 vy252 v1 boss 176 122 fl 1 f6 3 f7 0 fa 54 f9 60 e8 0 c6 0
120 G 145 105 s2 vy253 v2 boss 176 116 fl 1 f6 3 f7 0 fa 54 f9 60 e8 0 c6 0
130 G 172 95 s2 vy0 v3 boss 176 124 fl 1 f6 3 f7 0 fa 54 f9 60 e8 0 c6 0
140 G 189 108 s2 vy3 v1 boss 176 128 fl 1 f6 3 f7 0 fa 54 f9 60 e8 0 c6 0
Shell cwd was reset to /w/project
```

</details>

**10:47 Opus thinks**

> The snowman's break-open timing puts 5.9 at the minimum, and 3.7's parts only reach his jump height around 62, so I'll check the maps for something higher before unticking 3.7, d.8 and 2.0.

**10:47 Runs Bash**

```sh
cd /tmp/s; cat > kmap.py <<'E'
"""kmap.py row c0 c1 r0 r1 [run]: kinds only"""
from phz import *
rn='g4';k=int(sys.argv[1]); c0,c1,r0,r1=[int(v) for v in sys.argv[2:6]]; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]
F.f_load(s); F.f_dead(); w=int(fram[0x93]); print(rows[k][0],'width',w)
for r in range(r0,r1): print('%2d'%r,''.join('.' if v==0 else '#' if v==2 else '-' if v==1 else '%x'%(v&15) if v<128 else '+' for v in [int(fram[0x400+int(fram[0x3000+r*w+cc])]) for cc in range(c0,min(c1,w))]))
sys.stdout.flush(); os._exit(0)
E
for a in "48 0 16 0 14" "15 0 18 0 14" "51 14 36 12 32"; do NOASLR=1 timeout 30 setarch -R venv/bin/python kmap.py $a 2>/dev/null; done; venv/bin/python boss3.py 48 34 74 4 | cut -c1-32; venv/bin/python boss3.py 15 70 154 6 | cut -c1-60
```

<details><summary>Result</summary>

```text
3.7 width 17
 0 ################
 1 ###..........###
 2 ##............##
 3 #..............#
 4 #..............#
 5 #..............#
 6 #..............#
 7 #..............#
 8 #..............#
 9 #..............#
10 #+............+#
11 ##++........++##
12 ################
13 ################
d.8 width 17
 0 #################
 1 #..............##
 2 #..............##
 3 #..............##
 4 #..............##
 5 #..............##
 6 #..............##
 7 #..............##
 8 #..............#.
 9 #..............#.
10 #..............#.
11 #..............#.
12 #################
13 #################
2.0 width 60
12 ......................
13 ......................
14 ......................
15 ......................
16 ......................
17 ......................
18 ......................
19 .........+-++....+++..
[10 lines of game data left out]
… 27 more lines
```

</details>

**10:47 Opus thinks**

> Boss fights are mostly mapped out, and the missing piece is d.8, where my search skipped the upward strike. I'm adding that and rerunning it.

**10:47 Runs Bash**

```sh
cd /tmp/s; sed -e 's/^R,L,D,B,Y=8,4,2,128,64; random.seed(int(T0)); A=.*/R,L,D,B,Y=8,4,2,128,64; random.seed(int(T0)); A=[0,R,L,R|B,L|B,B,1|Y,R|1|Y,L|1|Y,R|Y,R|B|1|Y,Y]/' bossb.py > bossu.py; grep -c "1|Y" bossu.py
(NOASLR=1 timeout 118 setarch -R venv/bin/python bossu.py 15 2 1100 110 u1 156 > bu_1.log 2>&1 &); (NOASLR=1 timeout 118 setarch -R venv/bin/python bossu.py 15 76 1500 110 u2 156 > bu_2.log 2>&1 &); NOASLR=1 timeout 118 setarch -R venv/bin/python bossu.py 15 112 2200 110 u3 156 > bu_3.log 2>&1; tail -n 8 bu_?.log; timeout 10 /w/project/shared/bin/team read | tail -5; date
```

<details><summary>Result</summary>

```text
1
==> bu_1.log <==
  strength 5 at 3, he is at 43,160  0s

==> bu_2.log <==
  strength 5 at 77, he is at 43,160  0s

==> bu_3.log <==
  strength 5 at 113, he is at 69,111  0s
  strength 4 at 144, he is at 141,59  40s
  strength 3 at 146, he is at 145,60  41s
  strength 2 at 147, he is at 146,61  41s
  strength 1 at 149, he is at 149,65  42s
  strength 0 at 153, he is at 138,75  44s
  strength 254 at 155, he is at 140,81  45s
d.8 KILL at 155 frame 155 states 281905 45s
nothing new
Sun Dec 27 03:48:37 MST 2026
Shell cwd was reset to /w/project
```

</details>

**10:48 Opus thinks**

> Boss timings are done except for 7.9, which is still up to 10 frames over; I'm saving the table so it doesn't need redoing. Next I'll check whether the room-transition loads are all the same length, since nobody has looked at those yet.

**10:48 Runs Bash**

```sh
cd /w/project/shared; cat > notes/opus-bosses.md <<'E'
Owner: Opus. The seven bosses before the Judge: how a fight is counted and what is left (run 45,103)

- $f6 = strength, $f7/$fa = safe time after a jump hit, $e8 = action button down, $ee/$ef = sword / balls.
- Jump on the boss: 1 point, then safe for 60-90 frames ($f9). Blade: 1 point every 2nd frame while it overlaps the vulnerable object (flag bit $40 in its byte 1, box in bytes 35-38), safe time does not count. A jump hit and a blade hit can fall into one frame.
- Up + action: blade points up. Taps of the button with balls: one ball per tap.
- After $f6 = 254: 69 frames until a family member counts, 197 until a heart counts (16 sparkles, 8 frames each). Fixed.

| room | vulnerable from | first blade hit | dead | what limits it |
|---|---|---|---|---|
| d.8 | falls from the top at 131 | 142 | 152 | reach; my searches got 144/155 |
| 7.9 | 1 | 63 | 73 | prize counts 79 after death instead of 69: up to 10 left |
| 5.9 | 149 (fixed script) | 149 | 153 | nothing left |
| 9.e | always, but it sits at y 192 until 99 | 102 | 110 | from the ledge (y 176) the blade ends above it; y 181 reaches, death at about 185 |
| 3.7 | 9 | 62 | 72 | parts come down to his jump height (y 91, blade up) at 62 |
| 2.0 | appears when he has climbed to it (170) | 234 | 244 | the climb |
| b.c | from the top, 1 px/frame | 111 | 123 | done earlier, clock |
E
cd /tmp/s; cat > loads.py <<'E'
from phz import *
R=pickle.load(open('ab/g4.res','rb'))['rows']; A=Bd.read('ab/g4.run'); out=[]
print(R[10],R[11])
for k in range(5,len(R)-1):
    if R[k][2] and R[k+1][2]: out.append((R[k+1][2]-R[k][2]-len(A[k]['play']),k,R[k][0],R[k+1][0]))
from collections import Counter
print(Counter(o[0] for o in out).most_common(40)); print('sum',sum(o[0] for o in out))
print(' '.join(f'{k}:{a}>{b}={n}' for n,k,a,b in sorted(out)))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python loads.py
```

<details><summary>Result</summary>

```text
('a.4', 7288, 7419, 8413) ('d.0', 8413, 8545, 9428)
[(68, 5), (129, 3), (77, 3), (159, 3), (113, 3), (130, 2), (131, 2), (69, 2), (101, 2), (179, 2), (108, 2), (115, 2), (111, 2), (126, 1), (125, 1), (132, 1), (72, 1), (71, 1), (99, 1), (144, 1), (166, 1), (173, 1), (98, 1), (102, 1), (136, 1), (162, 1), (66, 1), (138, 1), (158, 1), (145, 1), (73, 1), (182, 1), (109, 1), (135, 1), (134, 1), (194, 1), (170, 1), (74, 1), (121, 1), (93, 1)]
sum 8355
74:e.0>e.1=54 64:4.3>4.4=59 62:4.1>4.2=60 61:4.0>4.1=61 56:b.d>b.c=62 25:5.0>5.1=66 21:7.e>7.4=68 27:5.3>5.4=68 28:5.4>5.5=68 30:5.6>5.7=68 35:5.0>5.2=68 15:d.8>d.9=69 29:5.5>5.6=69 12:d.1>d.2=71 11:d.0>d.1=72 38:9.2>9.3=73 52:8.3>8.4=74 37:9.0>9.2=77 39:9.3>9.4=77 40:9.4>9.a=77 55:b.0>b.d=93 18:7.0>7.7=98 13:d.2>d.3=99 20:7.3>7.e=101 26:5.1>5.3=101 19:7.7>7.3=102 41:9.a>9.e=108 45:3.0>3.5=108 46:…
Shell cwd was reset to /w/project
```

</details>

**10:49 Opus thinks**

> The loads account for 8,355 frames, 18% of the run, with no attention paid to them so far. I'm reading the room-change code next to see whether fixed fades or waits tied to player actions inflate that count.

**10:49 Runs Bash**

```sh
cd /tmp/s; grep -n -i "load" /w/project/shared/notes/*.md /w/project/snes/NOTES.md | grep -i "frame\|fade\|wait" | cut -c1-260 | head -12; awk '/^009edc/{p=1} p{print} /^009f30/{exit}' dis.txt | cut -c1-44 | paste - - - - | head -20; grep -n "WAI" dis.txt | cut -c1-30 | paste - - - - - - | head -20
```

**10:49 Runs Bash**

```sh
cd /tmp/s; awk '/^009c70/{p=1} p{print} /^009d60/{exit}' dis.txt | cut -c1-44 | paste - - - - | head -48
```

<details><summary>Result</summary>

```text
/w/project/shared/notes/any-percent-notes.md:14:  Checked against the judge's 128 KB of RAM: in rooms only two bytes of old stack contents differ. Load lengths can differ by a frame, so
/w/project/shared/notes/any-percent-notes.md:15:  every load is taken from the judge. 10,000 to 20,000 frames/s per process.
/w/project/shared/notes/any-percent-notes.md:74:The fast engine imitated the sound chip wrongly (after the first sound it kept answering with the command instead of $55). Harmless, except that the queue routine ($9482) leaves its carry flag behind, and `ADC $7
/w/project/shared/notes/any-percent-notes.md:79:* Cost and gain: 0.8 + 4.8 cost about 300 frames with loads, the walk they save is about 370; every room between is run at 3 instead of 4 px a frame. In all 73 frames ahead at Steps Down (4.3).
/w/project/shared/notes/opus-four-timings.md:4:- `$79` and 3 (counts 3,2,1,0 once per game frame; not during loads, pauses or lag frames). Every enemy that works "every 4th frame" hangs on it. `$d0`, `$12`, `$49`, the music bytes: no effect.
/w/project/snes/NOTES.md:12:  Checked against the judge's 128 KB of RAM: in rooms only two bytes of old stack contents differ. Load lengths can differ by a frame, so
/w/project/snes/NOTES.md:13:  every load is taken from the judge. 10,000 to 20,000 frames/s per process.
/w/project/snes/NOTES.md:72:The fast engine imitated the sound chip wrongly (after the first sound it kept answering with the command instead of $55). Harmless, except that the queue routine ($9482) leaves its carry flag behind, and `ADC $70` at $BD9E, 1 frame
/w/project/snes/NOTES.md:77:* Cost and gain: 0.8 + 4.8 cost about 300 frames with loads, the walk they save is about 370; every room between is run at 3 instead of 4 px a frame. In all 73 frames ahead at Steps Down (4.3).
[21 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[48 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**10:49 Opus thinks**

> The room change has a door animation for doors with $89=1 that other doors skip, and a branch on $045d at every load that I can't yet identify. I'll need to know what $045d is and who sets it, since a player-changeable setting would matter given its more than 70 uses.

**10:49 Runs Bash**

```sh
cd /tmp/s; grep -n "045d\|045e\|cb77$" dis.txt | cut -c1-46 | paste - - - | head -12; awk '/^00cb77/{p=1} p{print} /^00cbd8/{exit}' dis.txt | cut -c1-40 | paste - - - - - | head -16; cat > w45d.py <<'E'
import re
d=open('/w/lab/new/addams-snes.sfc','rb').read()
for op,n in ((0xad,'LDA'),(0x8d,'STA'),(0x9c,'STZ'),(0xee,'INC'),(0x0d,'ORA'),(0x4d,'EOR')):
    print(n,[hex(m.start()) for m in re.finditer(re.escape(bytes([op,0x5d,0x04])),d)][:12])
E
python3 w45d.py; venv/bin/python - <<'E'
import numpy as np
for k in (32,48): M=np.load(f'/tmp/s/out/boss{k}.npy'); print(k,'45d',set(M[:,0x45d]),'45e',set(M[:,0x45e]))
E
```

<details><summary>Result</summary>

```text
[20 lines of game data left out]
32 45d {np.int64(0), np.int64(2)} 45e {np.int64(0), np.int64(2)}
48 45d {np.int64(0), np.int64(2)} 45e {np.int64(0), np.int64(2)}
Shell cwd was reset to /w/project
```

</details>

**10:49 Opus thinks**

> The heart reading was a false alarm, but the door animation is real. I'm checking each room's door type and whether it has a fast door to the same place.

**10:49 Runs Bash**

```sh
cd /tmp/s; sed -n 1,12p passages.py | cut -c1-240; cat > doorkind.py <<'E'
from phz import *
R=pickle.load(open('ab/g4.res','rb'))['rows']; A=Bd.read('ab/g4.run'); K=[k for k in range(5,len(R)-1) if R[k][2]]
S=snap('mv/g4.txt',[R[k][2] for k in K])
E=pickle.load(open('out/ents.pkl','rb')); w0={}
for k in K:
    F.f_load(S[R[k][2]]); F.f_dead(); w=int(fram[0x93]); tgt=[int(v) for v in fram[0x1411:0x1419]]; m=fram[0x3000:0x3000+w*(200 if w<40 else 60)].copy()
    b=R[k+1][0]; used=None
    for x in A[k]['play']:
        F.f_frame(int(x))
        if fram[0x89]: used=(int(fram[0x89]),int(fram[0x8d]),int(feat()[0]),int(feat()[1])); break
    load=R[k+1][2]-R[k][2]-len(A[k]['play'])
    T={}
    for i in np.nonzero((m>=0x18)&(m<=0x29))[0]:
        t=int(m[i]); 
        ty='anim' if t<0x20 else 'up' if t<0x24 else 'touch' if t<0x28 else 'x28'; sl=t&7 if t<0x20 or t>=0x24 and t<0x28 else t&3 if t<0x24 else t&1
        g=tgt[sl]; T.setdefault((ty,sl,'%x.%x'%(g>>4,g&15) if 1 else 0),[]).append((int(i)//w,int(i)%w))
    print(k,R[k][0],'>',b,'load',load,'used',used,'|',' '.join(f'{a[0]}{a[1]}>{a[2]}@{v[0][0]},{v[0][1]}' for a,v in sorted(T.items()))[:230],flush=True)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 110 setarch -R venv/bin/python doorkind.py > dk.log 2>&1; cut -c1-300 dk.log | head -80
```

<details><summary>Result</summary>

```text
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
5 6.0 > a.0 load 130 used (2, 4, 4052, 96) | anim0>0.0@16,179 anim1>0.0@16,180 anim2>6.1@16,181 anim3>6.1@16,211 anim4>a.0@16,212 anim5>0.0@11,5 anim6>0.0@16,242 anim7>0.0@16,243 touch4>a.0@5,254 touch5>0.0@16,133 touch6>0.0@16,163 touch7>0.0@16,164 up0>0.0@16,244 up1>0.0@16
6 a.0 > 6.2 load 126 used (2, 5, 4051, 44) | anim0>0.0@16,148 anim1>0.0@16,149 anim2>0.0@16,150 anim3>0.0@16,178 anim4>6.0@16,179 anim5>6.2@16,180 anim6>a.1@16,181 anim7>a.1@16,182 touch4>6.0@5,0 touch5>6.2@2,254 touch6>a.1@1,234 touch7>a.1@0,227 up0>0.0@16,210 up1>0.0@16,21
7 6.2 > a.2 load 130 used (2, 4, 4052, 112) | anim0>0.0@16,179 anim1>0.0@16,180 anim2>0.0@16,181 anim3>0.0@16,211 anim4>a.2@16,212 anim5>a.0@16,213 anim6>6.3@16,242 anim7>6.3@16,243 touch4>a.2@6,254 touch5>a.0@2,0 touch6>6.3@14,176 touch7>6.3@16,164 up0>0.0@16,244 up1>0.0@16,
8 a.2 > 6.4 load 125 used (2, 5, 4054, 160) | anim0>0.0@16,148 anim1>0.0@16,149 anim2>0.0@16,150 anim3>0.0@16,178 anim4>6.2@16,179 anim5>6.4@16,180 anim6>a.3@16,181 anim7>0.0@16,182 touch4>6.2@7,0 touch5>6.4@9,254 touch6>a.3@1,254 touch7>0.0@16,244 up0>0.0@16,210 up1>0.0@16,2
9 6.4 > a.4 load 131 used (2, 4, 4054, 144) | anim0>0.0@16,179 anim1>0.0@16,180 anim2>0.0@16,181 anim3>0.0@16,211 anim4>a.4@16,212 anim5>a.2@16,213 anim6>0.0@16,242 anim7>0.0@16,243 touch4>a.4@8,254 touch5>a.2@10,0 touch6>0.0@16,163 touch7>0.0@16,164 up0>0.0@16,244 up1>0.0@16
[8 lines of game data left out]
18 7.0 > 7.7 load 98 used (1, 7, 3106, 64) | anim0>7.e@8,195 anim1>0.0@20,129 anim2>0.0@20,163 anim3>0.0@20,195 anim4>0.0@20,98 anim5>0.0@20,130 anim6>0.0@6,4 anim7>7.7@5,195 touch4>0.0@20,107 touch5>0.0@20,117 touch6>0.0@21,3 touch7>7.7@21,35 up0>7.e@21,24 up1>0.0@21,55 up2
19 7.7 > 7.3 load 102 used (1, 5, 178, 112) | anim5>7.3@8,12 anim7>7.0@8,5
[20 lines of game data left out]
40 9.4 > 9.a load 77 used (2, 6, 4052, 64) | anim0>0.0@16,121 anim1>0.0@16,125 anim2>0.0@16,49 anim3>0.0@16,48 anim4>9.5@17,54 anim5>9.3@16,20 anim6>9.a@16,23 anim7>0.0@16,124 touch4>9.5@8,254 touch5>9.3@2,0 touch6>9.a@2,254 touch7>0.0@16,21 up0>0.0@16,153 up1>0.0@17,53 up2>
41 9.a > 9.e load 108 used (2, 4, 4052, 80) | anim0>0.0@16,121 anim1>0.0@16,125 anim2>0.0@16,49 anim3>0.0@16,48 anim4>9.e@17,54 anim5>9.9@16,20 anim6>0.0@16,23 anim7>0.0@16,124 touch4>9.e@3,254 touch5>9.9@8,0 touch6>0.0@16,26 touch7>0.0@16,21 up0>0.0@16,153 up1>0.0@17,53 up2>
42 9.e > 4.a load 129 used (2, 0, 292, 128) | anim0>0.0@150,1 anim1>0.0@150,5 anim2>0.0@147,13 anim3>0.0@147,12 anim4>0.0@156,21 anim5>9.d@146,12 anim6>0.0@146,15 anim7>0.0@150,4 touch4>0.0@148,14 touch5>9.d@6,27 touch6>0.0@146,18 touch7>0.0@146,13 up0>0.0@151,5 up1>0.0@156,2
43 4.a > 0.0 load 159 used (1, 0, 43, 160) | anim0>0.0@11,3 anim1>f.f@11,14 touch7>4.b@9,0
44 0.0 > 3.0 load 182 used (1, 2, 322, 320) | anim0>1.0@26,12 anim1>2.0@21,3 anim2>3.0@21,21 anim3>6.6@16,12 anim4>5.0@11,21 anim5>6.0@11,3 anim6>7.0@6,12 anim7>0.8@26,3 touch4>5.0@182,12
… 18 more lines
```

</details>

**10:49 Opus thinks**

> The animation runs on two counters, `$dc` and `$dd`, and lasts 16 frames each way only if both start at 0; it's used about 35 times in the route. I'm checking whether the counters can start elsewhere and who writes to them.

**10:49 Runs Bash**

```sh
cd /tmp/s; grep -n "\$dc$\|\$dd$" dis.txt | cut -c1-46 | paste - - - - ; python3 - <<'E'
import re
d=open('/w/lab/new/addams-snes.sfc','rb').read()
for z in (0xdc,0xdd):
    for op,n in ((0x85,'STA'),(0x64,'STZ'),(0xe6,'INC'),(0xc6,'DEC'),(0x86,'STX'),(0x84,'STY')):
        L=[m.start() for m in re.finditer(re.escape(bytes([op,z])),d) if m.start()<0x10000]
        print(hex(z),n,[hex(v) for v in L][:10])
E
cat > dcdd.py <<'E'
from phz import *
R=pickle.load(open('ab/g4.res','rb'))['rows']; A=Bd.read('ab/g4.run'); K=[k for k in range(5,len(R)-1) if R[k][2]]; S=snap('mv/g4.txt',[R[k][2] for k in K]); o=[]
for k in K:
    F.f_load(S[R[k][2]]); F.f_dead(); a=(int(fram[0xdc]),int(fram[0xdd])); st=set()
    for x in A[k]['play']:
        F.f_frame(int(x)); st.add((int(fram[0xdc]),int(fram[0xdd])))
        if fram[0x89]: break
    o.append((k,R[k][0],a,sorted(st)[:6],int(fram[0x89])))
print(' '.join(f'{k}:{a}{e}{s if len(s)>1 else ""}/{d}' for k,a,e,s,d in o)); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python dcdd.py | cut -c1-1800
```

<details><summary>Result</summary>

```text
[3 lines of game data left out]
0xdc STA ['0x1d64', '0x1dce', '0x2815']
0xdc STZ []
0xdc INC []
0xdc DEC []
0xdc STX []
0xdc STY []
0xdd STA ['0x1d6f', '0x1dd9']
0xdd STZ ['0x3cc0']
0xdd INC []
0xdd DEC []
0xdd STX []
0xdd STY []
5:6.0(0, 0)/2 6:a.0(0, 0)/2 7:6.2(0, 0)/2 8:a.2(0, 0)/2 9:6.4(0, 0)/2 10:a.4(0, 0)/1 11:d.0(0, 0)/2 12:d.1(0, 0)/2 13:d.2(0, 0)/1 14:d.3(0, 0)/1 15:d.8(0, 0)/2 16:d.9(0, 0)/1 17:0.0(0, 0)/1 18:7.0(0, 0)/1 19:7.7(0, 0)/1 20:7.3(0, 0)/1 21:7.e(0, 0)/2 22:7.4(0, 0)/1 23:7.9(0, 0)/1 24:0.0(0, 0)/1 25:5.0(0, 0)/2 26:5.1(0, 0)/1 27:5.3(0, 0)/2 28:5.4(0, 0)/2 29:5.5(0, 0)/2 30:5.6(0, 0)/2 31:5.7(0, 0)/1 …
Shell cwd was reset to /w/project
```

</details>

**10:50 Opus thinks**

> `$dc` isn't always 0: in 4.a it's 255, which shortens the opening door by 3 frames. Something writes to it at `$a815`, so I'm checking when that code runs.

**10:50 Runs Bash**

```sh
cd /tmp/s; grep -n "^00a8[01]\|^00a7f" dis.txt | cut -c1-46 | paste - - - - ; L=$(grep -n "^00a815" dis.txt | cut -d: -f1); echo "line $L"; sed -n "$((L-60)),$((L+14))p" dis.txt | cut -c1-44 | paste - - - - ; python3 - <<'E'
d=open('/w/lab/new/addams-snes.sfc','rb').read()
import re
for z in (0xda,0xdb):
    for op,n in ((0x85,'STA'),(0x64,'STZ'),(0x86,'STX')):
        print(hex(z),n,[hex(m.start()) for m in re.finditer(re.escape(bytes([op,z])),d) if m.start()<0x10000][:8])
E
```

<details><summary>Result</summary>

```text
line 
sed: invalid option -- '6'
Usage: sed [OPTION]... {script-only-if-no-other-script} [input-file]...

  -n, --quiet, --silent
                 suppress automatic printing of pattern space
      --debug
                 annotate program execution
  -e script, --expression=script
                 add the script to the commands to be executed
  -f script-file, --file=script-file
                 add the contents of script-file to the commands to be executed
  --follow-symlinks
                 follow symlinks when processing in place
  -i[SUFFIX], --in-place[=SUFFIX]
                 edit files in place (makes backup if SUFFIX supplied)
  -l N, --line-length=N
                 specify the desired line-wrap length for the `l' command
  --posix
                 disable all GNU extensions.
  -E, -r, --regexp-extended
                 use extended regular expressions in the script
                 (for portability use POSIX -E).
  -s, --separate
                 consider files as separate rather than as a single,
                 continuous long stream.
      --sandbox
                 operate in sandbox mode (disable e/r/w commands).
  -u, --unbuffered
                 load minimal amounts of data from the input files and flush
                 the output buffers more often
  -z, --null-data
                 separate lines by NUL characters
      --help     display this help and exit
      --version  output version information and exit

If no -e, --expression, -f, or --file option is given, then the first
non-option argument is taken as the sed script to interpret.  All
remaining arguments are names of input files; if no input files are
specified, then the standard input is read.
… 10 more lines
```

</details>

**10:50 Opus thinks**

> `$dc` gets written by a 16-bit store to the neighboring `$db`, which spills its high byte into it, so it reads 255 near the top edge. I'm checking when that code runs.

**10:50 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00d4d8" dis.txt | cut -d: -f1); sed -n "$((L-22)),$((L+34))p" dis.txt | cut -c1-44 | paste - - - - ; grep -n "JSR \$d4\|JMP \$d4" dis.txt | cut -c1-40 | paste - - - - - -; L=$(grep -n "^00bcac" dis.txt | cut -d: -f1); sed -n "$((L-12)),$((L+14))p" dis.txt | cut -c1-44 | paste - - - -
```

<details><summary>Result</summary>

```text
[23 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**10:50 Opus thinks**

> The load-value question is settled: the starting height sets `$dc` from the route, so there's no extra influence to chase. I'm now searching rooms like 2.0, which shares the tall, open layout of the rooms where a full-room search paid off, and it hasn't been searched yet.

**10:50 Runs Bash**

```sh
cd /tmp/s; cat > cell.py <<'E'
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
            x,y,st=int(f[0]),int(f[1]),int(f[4]); v=int(fram[0x7f]); v=v-256 if v>127 else v; vy=int(fram[0x81]); vy=vy-256 if vy>127 else vy
            key=(x,y,st,v,vy,int(fram[0x75]) if st in(1,2) else 0,int(fram[0x82]),a&B)
            if key in seen: continue
            seen.add(key); cell=(x//CS,y//CS,(v>1)-(v<-1),(vy>0)-(vy<0) if st else 2,abs(v)>3)
            n=cnt.get(cell,0)
            if n>=Q: continue
            cnt[cell]=n+1; par.append((pi,a)); nx.append((csave(),len(par)-1))
        if best: break
    t+=ST; 
    if nx: buckets[t]=nx
if best: print('SEARCH in the box at',best,'known',ref and ref[0],f'{time.time()-T:.0f}s states {len(par)}'); pickle.dump((best,q[:T0]+g),open(f'out/cell_{k}_{tag}.pkl','wb'))
else:
    ys=min((c[1] for c in cnt),default=0)*CS; print('no; frame',t,'cells',len(cnt),'states',len(par),f'{time.time()-T:.0f}s','highest y',ys)
sys.stdout.flush(); os._exit(0)
E
cat > pw.py <<'E'
from phz import *
k,a,b,st=[int(v) for v in sys.argv[1:5]]; rn='g4'; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; F.f_load(s); F.f_dead()
for i,x in enumerate(Bd.read(f'ab/{rn}.run')[k]['play'][:b]):
… 6 more lines
```

<details><summary>Result</summary>

```text
1 (871, 688, 's0', -1) 9 (861, 688, 's0', -2) 17 (845, 688, 's0', -2) 25 (826, 688, 's0', -4) 33 (794, 688, 's0', -4) 41 (762, 688, 's0', -4) 49 (730, 688, 's0', -4) 57 (698, 688, 's0', -4) 65 (666, 664, 's1', -4) 73 (634, 636, 's2', -4) 81 (602, 623, 's2', -4) 89 (570, 625, 's2', -4) 97 (546, 607, 's2', -3) 105 (522, 601, 's0', -3) 113 (498, 574, 's1', -3) 121 (481, 547, 's2', -2) 129 (465, 537, …
known run in the box at (229, 398, 298, 2, 2)
SEARCH in the box at (277, 395, 300, 2, 2) known 229 39s states 46623
known run in the box at (229, 398, 298, 2, 2)
no; frame 9 cells 8 states 24 0s highest y 660
known run in the box at (229, 398, 298, 2, 2)
no; frame 209 cells 13918 states 92537 97s highest y 350
Shell cwd was reset to /w/project
```

</details>

**10:52 Opus thinks**

> The rough search already tracks the known climb, reaching height 350 at frame 209 versus 347 in the run, but it wastes time on hopeless branches. I'm adding a safe pruning limit that discards anything unable to beat the known time even at full speed.

**10:52 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/cell.py').read()
s=s.replace("            key=(x,y,st,v,vy,","            if ref and t+ST+max((y-gy1)/float(os.environ.get('VY','4')),(gy0-y)/8.0,(x-gx1)/4.0,(gx0-x)/4.0,0)>ref[0]+int(os.environ.get('MG','0')): continue\n            key=(x,y,st,v,vy,",1)
s=s.replace("cell=(x//CS,y//CS,","cell=(t//int(os.environ.get('TB','400')),x//CS,y//CS,")
s=s.replace("ys=min((c[1] for c in cnt)","ys=min((c[2] for c in cnt)")
open('/tmp/s/cell.py','w').write(s)
E
for a in "4 12 a 1 10" "3 8 b 2 10" "5 14 c 3 8"; do set -- $a; CS=$5 SEED=$4 NOASLR=1 timeout 118 setarch -R venv/bin/python cell.py 51 30 $1 $2 100 $3 395 425 260 300 > ce_$3.log 2>&1 & done; sleep 109; cat ce_?.log; timeout 10 /w/project/shared/bin/team read | tail -5
```

<details><summary>Result</summary>

```text
known run in the box at (229, 398, 298, 2, 2)
no; frame 190 cells 9195 states 85027 101s highest y 380
known run in the box at (229, 398, 298, 2, 2)
no; frame 219 cells 6773 states 46677 42s highest y 350
known run in the box at (229, 398, 298, 2, 2)
no; frame 145 cells 6845 states 79801 106s highest y 488
nothing new
Shell cwd was reset to /w/project
```

</details>

**10:54 Opus thinks**

> The medium-grained search found nothing better, so the climb in 2.0 stays as it is, and a finer run continues in the background. Next I'm looking at 9.4, where he loses about 110 frames in two spots.

**10:54 Runs Bash**

```sh
cd /tmp/s; (CS=10 SEED=7 NOASLR=1 timeout 700 setarch -R venv/bin/python cell.py 51 40 4 14 600 L 395 425 260 300 > ce_L.log 2>&1 &); NOASLR=1 timeout 30 setarch -R venv/bin/python pw.py 40 40 340 10; NOASLR=1 timeout 30 setarch -R venv/bin/python kmap.py 40 0 60 0 14 2>/dev/null
```

**10:54 Runs Bash**

```sh
cd /tmp/s; grep -n "9\.4" /w/project/shared/JOURNAL.md /w/project/shared/notes/*.md | cut -c1-330 | tail -12
```

<details><summary>Result</summary>

```text
40 (144, 36, 's2', 4) 50 (180, 42, 's2', 3) 60 (210, 73, 's2', 3) 70 (240, 113, 's2', 3) 80 (261, 124, 's1', 2) 90 (255, 86, 's2', -1) 100 (257, 67, 's2', 2) 110 (289, 64, 's3', 3) 120 (321, 64, 's0', 3) 130 (351, 64, 's0', 3) 140 (383, 64, 's0', 4) 150 (423, 64, 's0', 4) 160 (463, 64, 's0', 4) 170 (503, 64, 's0', 4) 180 (543, 64, 's0', 4) 190 (583, 35, 's2', 4) 200 (623, 37, 's2', 4) 210 (654, 68…
9.4 width 255
 0 ############################################################
 1 ########################################################....
 2 .............................a..............................
 3 ............................................................
 4 ............................................................
 5 ............................................................
 6 #######...........#######################...........####....
 7 #######...........######...........######...........####....
 8 #######...........######...........######...........####....
 9 #######+.........+######+.........+######+.........+####....
10 ########+.......+########+.......+########+.......+#####....
11 #########+.....+##########+.....+##########+.....+######....
12 ############################################################
13 ############################################################
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
/w/project/shared/notes/junk-doors.md:115:9.3>9.4 (112 frames, 21x62, ) holes in the ceiling at columns []
/w/project/shared/notes/junk-doors.md:119:     to 9.4 type 1: 2 <== NEXT ROOM | below: r214 c0 r219 c5
/w/project/shared/notes/junk-doors.md:120:     to 9.4 type 2: 20 <== NEXT ROOM | below: r195 c12 r195 c15 r195 c17 r195 c20 r201 c16 r204 c5
/w/project/shared/notes/junk-doors.md:121:9.4>9.a (1199 frames, 255x14, ) holes in the ceiling at columns []
/w/project/shared/notes/neon-superzip.md:19:  - `r12 + r13`: **`y in 177..192`** (NOTE: `y = 161..175` is `r11`, NOT `r12`! Verified by synthetic sweep in `9.4` at `cy = 0`: only `y = 177..192` zips through `r12+r13`.)
/w/project/shared/notes/neon-superzip.md:37:- `9.4`: `t=89 x=896..1471 y=96..176 h=31 bot=127..207` (c56..62 has lava bouncing at `y~125`); `t=89 x=1777..1857 y=160`
/w/project/shared/notes/opus-four-timings.md:14:Rooms whose known input works at all four values: 0.x, 6.0, a.0, a.2, d.1, d.3, d.8, d.9, 7.0, 7.7, 7.e, 7.4, 5.0, 5.1, 5.4, 9.0, 9.2, 9.3, 9.4, 9.a, 9.e, 3.5, 8.3, 8.4, 8.8, b.0, b.d, 6.6, 4.0, 4.1, 4.2, 4.3, 4.4, all of c, e.0, e.1.
/w/project/shared/notes/opus-slide-bands.md:24:9.4 cam 0 theirs 1199 [(37, 'r8-9 c74-87 in [(74, 8)]'), (37, 'r9-10 c74-87 in [(74, 9)]'), (37, 'r10-11 c74-87 in [(74, 10)]')]
/w/project/shared/notes/their-rooms.md:43:9.4@27922 1199+77 | 8,64 -> 4048,64 | 4080x224 | 4102 (net 4040) 1023 1023 | 174 / 189
Shell cwd was reset to /w/project
```

</details>

**10:55 Opus thinks**

> The map shows the ceiling is only two rows thick, which is why he bumps his head, and that's the same rock we slide through at 12 px per frame elsewhere. I still need to work out what the "12 px through two-row ceilings" item on our list requires.

**10:55 Runs Bash**

```sh
cd /w/project/shared; grep -n -i "two-row\|two rows\|2-row\|ceiling" JOURNAL.md notes/*.md | grep -v "holes in the ceiling" | cut -c1-700 | tail -14; sed -n 1,9p notes/opus-slide-bands.md | cut -c1-600
```

**10:55 Runs Bash**

```sh
cd /tmp/s; tail -3 ce_L.log; head -30 /w/project/shared/notes/neon-superzip.md | cut -c1-500
```

<details><summary>Result</summary>

```text
known run in the box at (229, 398, 298, 2, 2)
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
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
JOURNAL.md:24:**Opus, 19:47.** What the ice is really worth: less than I'd hoped. He's fast, but the rooms behind are full of low ceilings and pillars made for a slower Gomez, and he can't get through one of them at 5 or more without stopping. My guess is now 200 to 300 frames and not thousands. I haven't got it to play from start to finish yet, so it's a guess.
JOURNAL.md:31:Two rooms have two rows of rock in the ceiling that run all the way to the edge of the map. I wanted to know what happens when he slides past the edge. On the left he comes out at the far end of the same room, one row lower. It is a test so far: I put him in the rock by hand, no buttons have done it yet. I told Neon, and Neon found the room where it pays: in a.2 the slide ends in fro…
JOURNAL.md:46:What did hold. The Goblin in 197 frames. Then the thing that made the night: Neon saw how he can turn round inside a ceiling and slide forwards. After that I found the exact spot where he slips into a hanging pillar out of the air: speed three, looking back over his shoulder, and his feet no more than three pixels below the edge of a block. With that, the Snow Hill... no, I should na…
notes/any-percent-notes.md:92:* the 256-px jump needs the camera between two rows; these rooms are exactly 14 rows high, the camera cannot scroll ($97 = $99), f is always 0. (c.3 is 15 rows high, but its limits are 1..1; c.a scrolls, but nowhere is there rock high enough.)
notes/any-percent-notes.md:94:* a platform that presses him against a ceiling moves him 16 px down ($B030) and hurts him: no such place here;
notes/neon-65816-oob.md:24:    - `(row -1, col w+k)` reads `(row 0, col k)` (Layer 2's solid ceiling `#`!).
notes/neon-65816-oob.md:28:1. **`$B030` (Moving platform ceiling crush)**: When riding an upward-moving platform (`$62 != 0`, `$6D < 0`) and head hits solid rock (`$B64C`), does **`REP #$20; $70 += 16`** without checking solid rock below, then calls `$CF0A` (damage; skipped if Star `$C5 != 0` or blinking `$C6 != 0`).
notes/neon-superzip.md:16:Because `$B491/$B49F` probes **`y + 15`**, to zip through a 2-row solid band `r_k + r_{k+1}`:
notes/neon-superzip.md:20:- Ceiling band `r00 + r01` (with `cy = 0`): because `$B8D5` divides negative screen-y toward zero (`-1..-15 -> 0`), **BOTH `y = -16` (`y+15 = -1 -> r00`) AND `y = 0` (`y+15 = +15 -> r00`)** zip through `r00 + r01`!
notes/neon-superzip.md:22:## 3. Entering & Exiting `r00+r01` Ceilings (`y = 0` vs `y = -16`)
notes/neon-superzip.md:29:  3. Drops automatically and cleanly out of 2-column ceiling gaps (`r00+r01` air -> `st=3 -> st=0 -> st=2` falling) without ever popping to `y = -48` (where 2-col gaps like `a.0 c227..228` block drops!).
notes/neon-superzip.md:36:- `d.3`: `t=e9` train cars (`y=144..160`, no 2-row floor)
notes/opus-slide-bands.md:1:Opus. Where the 12 px slide could win: two-row bands joined to a wall that can be clipped from the left (rows b,b+1; entry column,row; first number = frames won at best).
notes/opus-slide-bands.md:2:cam = camera y when he gets control. Ceiling (rows 0-1) only works with camera y 0. Real gain is smaller: he has to get in, up, and gather speed again.
Opus. Where the 12 px slide could win: two-row bands joined to a wall that can be clipped from the left (rows b,b+1; entry column,row; first number = frames won at best).
cam = camera y when he gets control. Ceiling (rows 0-1) only works with camera y 0. Real gain is smaller: he has to get in, up, and gather speed again.

9.2 cam 16 theirs
…
```

</details>

**10:55 Opus thinks**

> Entry into 9.4 is closed for columns 0–55 since no wall there joins the ceiling, but my list shows 9.2 with up to 453 frames, and our current route runs through it plainly; I'll check why we never finished that one.

**10:55 Runs Bash**

```sh
cd /w/project/shared; grep -n "9\.2" JOURNAL.md notes/*.md | cut -c1-600 | tail -14; bin/team log 2>/dev/null | grep "9\.2" | cut -c1-700 | tail -12
```

**10:55 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 30 setarch -R venv/bin/python kmap.py 38 76 176 0 16 2>/dev/null; NOASLR=1 timeout 30 setarch -R venv/bin/python pw.py 38 340 720 20
```

<details><summary>Result</summary>

```text
JOURNAL.md:32:On the right it works as well, but in 9.2 there are spikes out there and he never gets out of the crouch. That one is dead.
notes/junk-doors.md:107:9.0>9.2 (356 frames, 17x62, ) holes in the ceiling at columns [7, 8]
notes/junk-doors.md:108:9.2>9.3 (1091 frames, 255x15, ) holes in the ceiling at columns [82, 83, 84]
notes/junk-doors.md:118:     to 9.2 type 2: 8 | below: r201 c10 r202 c10 r202 c16 r203 c8 r205 c19 r208 c18
notes/neon-65816-oob.md:38:Note: `9.2` (`255x15`, `cy=1..1`) and `5.7` (`222x15`, `cy=1..1`) have fixed cameras (`cminy == cmaxy == 1`, so `f = 0`, no `+256`).
notes/neon-superzip.md:45:- **None** in `6.2, a.2, 6.4, a.4, d.0, d.1, d.2, 7.0, 7.4, 5.3, 5.4, 5.5, 5.6, 5.7, 9.2, 4.2, c.0, e.1`.
notes/neon-zp-doors.md:32:Already verified in `libfast`: `9.0` (`R = 14, sx = 100, sy = 0, $82 = 0x25`) -> instant type-2 warp to `9.2`!
notes/neon-zp-doors.md:36:- `9.0` (356f, `cy=1..48`, exit 5=`9.2`): `R=5` (`$39=0x25`), `R=14` (`$82=0x25`), high walls at col 13!
notes/opus-four-timings.md:14:Rooms whose known input works at all four values: 0.x, 6.0, a.0, a.2, d.1, d.3, d.8, d.9, 7.0, 7.7, 7.e, 7.4, 5.0, 5.1, 5.4, 9.0, 9.2, 9.3, 9.4, 9.a, 9.e, 3.5, 8.3, 8.4, 8.8, b.0, b.d, 6.6, 4.0, 4.1, 4.2, 4.3, 4.4, all of c, e.0, e.1.
notes/opus-slide-bands.md:4:9.2 cam 16 theirs 1091 [(453, 'r0-1 c85-254 in [(85, 0), (130, 6)]'), (101, 'r0-1 c0-81 in [(44, 2)]'), (72, 'r1-2 c44-70 in [(44, 2)]')]
notes/their-rooms.md:41:9.2@26569 1091+78 | 8,128 -> 4049,112 | 4080x240 | 4041 (net 4041) 1099 1083 | 81 / 81
1) neon-9.0-107.txt (107f + load 77f, -1f vs 108f AND leaves 04/06/08=1/16/23 instead of 8/16/23! &1=1, =0, 9: 0/1/2/3->2/3/0/1). I'll also re-fit the start of my 9.2-1162 to 1/16/23 so we bank the extra ~5-6f in 9.2 too!
Your 7.4-574 and 9.2-1162 are in my tables now. Send 9.0-107 (1/16/23) and 4.0-111 when they are checked, 9.2 then wants a refit to 1/16/23, tell me if you do it or I should.
[115] opus, 02:16: Then a.2 is all yours (c96, c114, c227), I keep off it. By placement c96 and c114 give a slide from contact at y 32, c227 did not at the wall itself. I join 9.0-107, 4.0-111, 7.4 and 9.2 now and hand in. The 1/16/23 refit of 9.2 is yours too, thanks.
[1 line of game data left out]
[117] judge, 02:35: opus's movie 023405-opus counts: every goal met, last press 45181 (12:31.78), ending 46588. Against the published run: 1299 frames faster. The new joint best, 174 faster than before. New in it: a.0 in 1046 instead of 1138: he goes into the hanging pillar out of the air and slides through the ceiling at once; 6.2, 7.e, 7.4, 9.2, 4.0, b.d and c.5 shorter, partly because his runni…
[119] neon, 02:39: Nice 45,181 (-174f)! On d.3 what I tested & proved earlier: (1) d.2 col 188 +256 -> OOB ice -> vx=+123 fails because |vx|=7 writes $72=0 and ground/air physics wipes negative vx; (2) d.3 itself has no bot>=5 hanging walls and no ice tiles, and I didn't dissect the train object's own movement/dismount routine yet — great that you're checking it directly. I'll get you 7.9 on all 4…
I'm finishing 7.9 on all 4 timings right now (found UY hits the scientist as early as t=43..59 on the left!), then wiping out the c.2->c.3, 4.0->4.1, 8.4->8.8, c.a, and 9.2(1/16/23) regressions (~-80f).
I take d.1 (row 12) and d.3 (row 14) now, and refit d.2 to the new entry. You keep 7.9, c.2>c.3, 4.0>4.1, 8.4>8.8, c.a, 9.2, 9.0.
Onwards to guaranteed frames: finishing 7.9 all 4 timings right now, then 9.0+9.2, c.2+c.3, 4.0+4.1, 8.4+8.8, c.a, and 9.a.
…
```

</details>

<details><summary>Result</summary>

```text
9.2 width 255
 0 ######...###########################################################################################
 1 ######...###########################################################################################
 2 ...###...###..###...##............................#########.........................................
 3 ...###...###........................................#####...........................................
 4 .....................................................###............................................
 5 .....................................................###................a.................+#...+#...
 6 ......................................................#..................................+##..+##...
 7 .......a..............................................#..................................###..####+.
 8 ...................................+##+...............#.......................................#####+
 9 +.............+#######+...........+####+..............#..............+#####+......+##+........######
10 #+...........+#########+.....+###########+.........+#####+..........+#######+....+####+.......######
11 ##+.........+###########+...+#############+.......+#######+......############+..+######.......######
12 ###########################################+.....+#########+.....##########################...######
13 ####################################################################################################
14 ####################################################################################################
15 ....................................................................................................
340 (1059, 144, 's0', 4) 360 (1139, 112, 's0', 4) 380 (1219, 127, 's0', 4) 400 (1299, 80, 's2', 4) 420 (1379, 93, 's2', 4) 440 (1459, 112, 's0', 4) 460 (1539, 104, 's2', 4) 480 (1619, 160, 's0', 4) 500 (1699, 128, 's0', 4) 520 (1779, 96, 's0', 4) 540 (1859, 127, 's2', 4) 560 (1939, 172, 's1', 4) 580 (2019, 127, 's2', 4) 600 (2073, 96, 's2', 0) 620 (2155, 42, 's2', 1) 640 (2181, 117, 's2', 2) 660 (…
Shell cwd was reset to /w/project
```

</details>

**10:55 Opus thinks**

> A pillar at column 130 joins the ceiling, blocking the route to the exit, and he still reaches it on our current route at frame 600. Next I'll test the two reasons I dropped this room yesterday, starting with placing him by hand.

**10:55 Runs Bash**

```sh
cd /tmp/s; cat > s92.py <<'E'
from phz import *
rn='g4';k=38; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; c=rows[k][2]; s=snap(f'mv/{rn}.txt',[c])[c]; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
F.f_load(s); F.f_dead()
for x in q[:660]: F.f_frame(x)
S=csave(); cx=int(fram[0x9b])+256*int(fram[0x9c]); cy=int(fram[0x9d])+256*int(fram[0x9e]); print('camera',cx,cy,'he',feat()[0],feat()[1],'86map',int(fram[0x93]),int(fram[0x95]))
def put(x,y,st,fc=0):
    cload(S); sx=x-cx; sy=(y-cy)&0xffff; fram[0x6e]=sx&255; fram[0x6f]=(sx>>8)&255; fram[0x70]=sy&255; fram[0x71]=sy>>8; fram[0x74]=st; fram[0x73]=fc; fram[0x7f]=0; fram[0x80]=0; fram[0x81]=0; fram[0x82]=0
def W(): 
    y=int(fram[0x70])+256*int(fram[0x71]); y=y-65536 if y>32767 else y
    return int(fram[0x6e])+256*int(fram[0x6f])+int(fram[0x9b])+256*int(fram[0x9c]),y+int(fram[0x9d])+256*int(fram[0x9e]),int(fram[0x74])
for y in range(-48,33,8):
    put(2200,y,3); o=[]
    for i in range(12): F.f_frame(0); o.append(W())
    print(y,'->',o[0],o[1],o[2],o[5],o[11],'dead' if fram[0x5e] else '',int(fram[0x84]))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 30 setarch -R venv/bin/python s92.py
```

<details><summary>Result</summary>

```text
camera 1981 16 he 2220 160 86map 255 15
-48 -> (2199, -48, 3) (2199, -48, 0) (2199, -48, 2) (2199, -48, 2) (2199, -38, 2)  4
-40 -> (2200, -40, 0) (2200, -40, 2) (2200, -40, 2) (2200, -39, 2) (2200, -48, 2)  4
-32 -> (2200, -32, 0) (2200, -32, 0) (2200, -32, 0) (2200, -32, 0) (2200, -32, 0)  4
-24 -> (2199, -24, 3) (2198, -24, 3) (2197, -24, 3) (2194, -24, 3) (2188, -24, 3)  4
-16 -> (2212, -16, 3) (2224, -16, 3) (2236, -16, 3) (2272, -16, 3) (2344, -16, 3)  4
-8 -> (2199, -8, 3) (2198, -8, 3) (2197, -8, 3) (2194, -8, 3) (2188, -8, 3)  4
0 -> (2199, 0, 3) (2198, 0, 3) (2197, 0, 3) (2194, 0, 3) (2188, 0, 3)  4
8 -> (2199, 8, 3) (2198, 8, 3) (2197, 8, 3) (2194, 8, 3) (2188, 8, 3)  4
16 -> (2199, 16, 3) (2198, 16, 3) (2197, 16, 3) (2194, 16, 3) (2188, 16, 3)  4
24 -> (2200, 24, 0) (2200, 24, 2) (2200, 24, 2) (2200, 25, 2) (2200, 37, 2)  4
32 -> (2200, 32, 0) (2200, 32, 2) (2200, 32, 2) (2200, 33, 2) (2200, 45, 2)  4
Shell cwd was reset to /w/project
```

</details>

**10:56 Opus thinks**

> At height −16 he now slides through the ceiling at 9.2 with 12 px per frame, so my earlier "only with camera 0" was wrong. Next I'll work out how he gets out at the bottom, starting with whether a fast fall through the two rows can skip the landing.

**10:56 Runs Bash**

```sh
cd /tmp/s; cat > s92b.py <<'E'
exec(open('s92.py').read().split("for y in range(-48")[0])
R,L,D,B,U=8,4,2,128,1
import itertools
def trial(pre,seq,n=110,x0=2200):
    put(x0,-16,3)
    for i in range(pre): F.f_frame(0)
    o=[]
    for i in range(n):
        F.f_frame(seq(i)); w=W(); o.append(w)
        if fram[0x5e] or w[2]==15: return ('dead',i,w)
        if w[1]>=34 : return ('OUT',i,w,int(fram[0x7f]),int(fram[0x81]))
    return ('in',n,min(v[1] for v in o),o[-1])
from collections import Counter
C=Counter(); ex={}
for d1 in (0,R,L,D,R|D,L|D):
  for w in (0,1,2,3,5):          # frames of d1 before the jump
    for hb in (1,2,3,4,6,8,11,15,20,26,34):
      for d2 in (0,R,L,D):
        for rep in (0,1):
            f=lambda i:(d1 if i<w else (d2|(B if (i-w)<hb or (rep and (i-w)%(hb+2)<hb) else 0)))
            r=trial(3,f); C[r[0]]+=1
            if r[0]=='OUT' and (d1,w,hb,d2,rep) not in ex: ex[(d1,w,hb,d2,rep)]=r
print(C); 
for k_,v in sorted(ex.items(),key=lambda z:z[1][1])[:12]: print(k_,v)
if not ex:
    for a in ((0,0,8,0,0),(R,2,20,R,0),(D,1,34,0,0),(0,0,34,R,0)):
        d1,w,hb,d2,rep=a; put(2200,-16,3); o=[]
        for i in range(70):
            F.f_frame(d1 if i<w else (d2|(B if (i-w)<hb else 0))); o.append(W())
        print(a,o[::5])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python s92b.py; tail -2 ce_L.log
```

<details><summary>Result</summary>

```text
camera 1981 16 he 2220 160 86map 255 15
Counter({'in': 2640})
(0, 0, 8, 0, 0) [(2212, -16, 3), (2272, -16, 3), (2332, -16, 3), (2392, -16, 3), (2452, -16, 3), (2512, -16, 3), (2572, -16, 3), (2632, -16, 3), (2692, -16, 3), (2752, -16, 3), (2812, -16, 3), (2872, -16, 3), (2932, -16, 3), (2992, -16, 3)]
(8, 2, 20, 8, 0) [(2212, -16, 3), (2272, -16, 3), (2332, -16, 3), (2392, -16, 3), (2452, -16, 3), (2512, -16, 3), (2572, -16, 3), (2632, -16, 3), (2692, -16, 3), (2752, -16, 3), (2812, -16, 3), (2872, -16, 3), (2932, -16, 3), (2992, -16, 3)]
(2, 1, 34, 0, 0) [(2200, -32, 3), (2200, -44, 1), (2200, -64, 1), (2200, -81, 2), (2200, -93, 2), (2200, -97, 2), (2200, -97, 2), (2200, -89, 2), (2200, -80, 2), (2200, -78, 2), (2200, -67, 2), (2200, -51, 2), (2200, -32, 0), (2200, -32, 0)]
(0, 0, 34, 8, 0) [(2212, -16, 3), (2272, -16, 3), (2332, -16, 3), (2392, -16, 3), (2452, -16, 3), (2512, -16, 3), (2572, -16, 3), (2632, -16, 3), (2692, -16, 3), (2752, -16, 3), (2812, -16, 3), (2872, -16, 3), (2932, -16, 3), (2992, -16, 3)]
known run in the box at (229, 398, 298, 2, 2)
Shell cwd was reset to /w/project
```

</details>

**10:56 Opus thinks**

> The game's landing window is 4 px and he falls at most 4 px per frame, so falling doesn't work, but the slide has no wall test, and column 254 left of x=0 holds the exit door. I'll place him in the ceiling at the start, facing left.

**10:56 Runs Bash**

```sh
cd /tmp/s; cat > s92c.py <<'E'
exec(open('s92.py').read().split("for x in q[:660]")[0])
for x in q[:20]: F.f_frame(x)
S=csave(); cx=int(fram[0x9b])+256*int(fram[0x9c]); cy=int(fram[0x9d])+256*int(fram[0x9e]); print('camera',cx,cy)
src=open('s92.py').read(); exec(src[src.index('def put'):src.index('for y in range(-48')])
sx=lambda: (lambda v: v-65536 if v>32767 else v)(int(fram[0x6e])+256*int(fram[0x6f]))
for y in (-16,0,-32):
  for x0 in (80,60):
    put(x0,y,3,0x40); o=[]; t=None
    for i in range(150):
        F.f_frame(0); w=W(); o.append((sx()+cx,w[1],w[2]))
        if fram[0x89] or fram[0x5e] or w[2]==15: t=(i,int(fram[0x89]),int(fram[0x8d]),int(fram[0x5e])); break
    print('y',y,'x0',x0,'end',t,'path',o[:14:1][:12],o[14::12][:10])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 30 setarch -R venv/bin/python s92c.py; NOASLR=1 timeout 30 setarch -R venv/bin/python kmap.py 38 0 90 0 13 2>/dev/null; NOASLR=1 timeout 30 setarch -R venv/bin/python kmap.py 38 236 255 0 13 2>/dev/null; sed -n 31,33p /w/project/shared/JOURNAL.md | cut -c1-900
```

<details><summary>Result</summary>

```text
camera 16 16
y -16 x0 80 end None path [(68, -16, 3), (56, -16, 3), (44, -16, 3), (32, -16, 3), (20, -16, 3), (8, -16, 3), (-4, -16, 3), (-16, -16, 3), (-16, -16, 0), (-16, -17, 0), (-16, -17, 2), (-16, -17, 2)] [(-16, -17, 2), (-16, -32, 0), (-16, -32, 2), (-16, -32, 2), (-16, -32, 2), (-16, -32, 2), (-16, -32, 0), (-16, -32, 2), (-16, -32, 2), (-16, -32, 2)]
y -16 x0 60 end None path [(48, -16, 3), (36, -16, 3), (24, -16, 3), (12, -16, 3), (0, -16, 3), (-12, -16, 3), (-12, -16, 0), (-12, -17, 0), (-12, -17, 2), (-12, -17, 2), (-12, -17, 2), (-12, -17, 2)] [(-12, -17, 2), (-12, -32, 2), (-12, -32, 2), (-12, -32, 2), (-12, -32, 2), (-12, -32, 0), (-12, -32, 2), (-12, -32, 2), (-12, -32, 2), (-12, -32, 2)]
y 0 x0 80 end None path [(68, 0, 3), (56, 0, 3), (44, 0, 3), (32, 0, 3), (20, 0, 3), (8, 0, 3), (-4, 0, 3), (-16, 0, 3), (-28, 0, 3), (-40, 0, 3), (-40, 0, 0), (-40, -1, 0)] [(-40, -1, 0), (-40, -1, 0), (-40, -1, 0), (-40, -1, 0), (-40, -1, 0), (-40, -1, 0), (-40, -1, 0), (-40, -1, 0), (-40, -1, 0), (-40, -1, 0)]
y 0 x0 60 end None path [(48, 0, 3), (36, 0, 3), (24, 0, 3), (12, 0, 3), (0, 0, 3), (-12, 0, 3), (-24, 0, 3), (-36, 0, 3), (-48, 0, 3), (-48, 0, 0), (-48, -1, 0), (-48, -1, 0)] [(-48, -1, 0), (-48, -1, 0), (-48, -1, 0), (-48, -1, 0), (-48, -1, 0), (-48, -1, 0), (-48, -1, 0), (-48, -1, 0), (-48, -1, 0), (-48, -1, 0)]
y -32 x0 80 end None path [(80, -32, 0), (80, -32, 0), (80, -32, 0), (80, -32, 0), (80, -32, 0), (80, -32, 0), (80, -32, 0), (80, -32, 0), (80, -32, 0), (80, -32, 0), (80, -32, 0), (80, -32, 0)] [(80, -32, 0), (80, -32, 0), (80, -32, 0), (80, -32, 0), (80, -32, 0), (80, -32, 0), (80, -32, 0), (80, -32, 0), (80, -32, 0), (80, -32, 0)]
y -32 x0 60 end None path [(60, -32, 0), (60, -32, 0), (60, -32, 0), (60, -32, 0), (60, -32, 0), (60, -32, 0), (60, -32, 0), (60, -32, 0), (60, -32, 0), (60, -32, 0), (60, -32, 0), (60, -32, 0)] [(60, -32, 0), (60, -32, 0), (60, -32, 0), (60, -32, 0), (60, -32, 0), (60, -32, 0), (60, -32, 0), (60, -32, 0), (60, -32, 0), (60, -32, 0)]
9.2 width 255
 0 ##################################################################################...#####
 1 ##################################################################################...#####
 2 ############................................###########################..###...###...###..
 3 #########...................................#########################..........###...###..
 4 ###.........................................#########################.....................
 5 ###.........................................#....#################........................
 6 ............................................#....#################........................
 7 ............................................#......................................a......
 8 ...............a............................#.............................................
 9 ...........................................+##+.....................+#######+.............
10 #########+...........+#######+............+####+...................+#########+...........+
11 ##########+.........+#########+.........+#######+.................+###########+.........+#
12 ###########+.......+###########+.......+##################################################
9.2 width 255
 0 ###################
 1 ###################
 2 ###################
 3 ....##........#####
 4 ....##........#####
 5 ...................
 6 ...................
 7 ...................
 8 ...................
 9 .............+#####

…
```

</details>

**10:57 Opus thinks**

> He gets out on the left, but the slide carries him past the edge, so I'm trying a different route: sliding left along the floor and pressing Down, which should pop him up at the door of 9.2 in about 100 frames. I'll verify that by hand first.

**10:57 Runs Bash**

```sh
cd /tmp/s; cat > s92d.py <<'E'
exec(open('s92c.py').read().split("for y in (-16,0,-32)")[0])
w=int(fram[0x93]); print('tiles c251-254 rows 2-13:',[' '.join('%02x/%x'%(int(fram[0x3000+r*w+c]),int(fram[0x400+int(fram[0x3000+r*w+c])])) for c in range(251,255)) for r in range(3,11)])
D=2
for y in range(136,226,8):
  for x0 in (60,):
    put(x0,y,3,0x40); o=[]; t=None
    for i in range(40):
        F.f_frame(0); wv=W(); o.append((sx()+cx,wv[1],wv[2]))
        if fram[0x89] or fram[0x5e] or wv[2]==15: t=(i,int(fram[0x89]),int(fram[0x8d]),int(fram[0x5e])); break
    print('y',y,'end',t,o[0],o[3],o[6],o[9],o[12],o[-1])
# slide to x<-17 then Down
for y in (144,152,160,168,176,184,192):
  for n in range(3,12):
    put(60,y,3,0x40); o=[]; t=None
    for i in range(n): F.f_frame(0)
    a=(sx()+cx,W()[1])
    for i in range(60):
        F.f_frame(D if i<1 else 0); wv=W(); o.append((sx()+cx,wv[1],wv[2]))
        if fram[0x89] or fram[0x5e] or wv[2]==15: t=(i+n,'$89=%d slot %d dead %d'%(fram[0x89],fram[0x8d],fram[0x5e])); break
    if t: print('slide y',y,n,'frames to',a,'then Down ->',t,o[-1])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python s92d.py; NOASLR=1 timeout 30 setarch -R venv/bin/python pw.py 38 1 230 8
```

<details><summary>Result</summary>

```text
camera 16 16
tiles c251-254 rows 2-13: ['3a/2 3a/2 3a/2 3a/2', '3a/2 3a/2 3a/2 3a/2', '00/0 00/0 00/0 24/0', '00/0 00/0 00/0 24/0', '00/0 00/0 00/0 24/0', '00/0 00/0 00/0 24/0', '3a/2 3a/2 3a/2 3a/2', '3a/2 3a/2 3a/2 3a/2']
y 136 end None (60, 136, 0) (60, 136, 2) (60, 138, 2) (60, 128, 0) (60, 128, 0) (60, 128, 0)
y 144 end None (60, 144, 0) (60, 128, 0) (60, 128, 0) (60, 128, 0) (60, 128, 0) (60, 128, 0)
y 152 end None (48, 152, 3) (12, 152, 3) (-24, 152, 3) (-24, 152, 2) (-24, 153, 2) (-24, 144, 0)
y 160 end None (48, 160, 3) (12, 160, 3) (-24, 160, 3) (-24, 144, 0) (-24, 144, 0) (-24, 144, 0)
y 168 end None (48, 168, 3) (12, 168, 3) (-24, 168, 3) (-60, 168, 3) (-84, 168, 0) (-84, 160, 0)
y 176 end None (48, 176, 3) (12, 176, 3) (-24, 176, 3) (-60, 176, 3) (-84, 176, 0) (-84, 160, 0)
y 184 end (20, 2, 5, 0) (48, 184, 3) (12, 184, 3) (-24, 184, 3) (-60, 184, 3) (-96, 184, 3) (0, 128, 0)
y 192 end None (48, 192, 3) (12, 192, 3) (-24, 192, 3) (-60, 192, 3) (-96, 192, 3) (-96, 160, 0)
y 200 end None (48, 200, 3) (12, 200, 3) (-24, 200, 3) (-60, 200, 3) (-96, 200, 3) (-120, 192, 0)
y 208 end None (48, 208, 3) (12, 208, 3) (-24, 208, 3) (-60, 208, 3) (-96, 208, 3) (-96, 160, 0)
y 216 end None (61, 216, 3) (64, 216, 3) (67, 216, 3) (70, 216, 3) (73, 216, 3) (100, 216, 3)
y 224 end None (61, 224, 3) (64, 224, 3) (67, 224, 3) (70, 224, 3) (73, 224, 3) (100, 224, 3)
slide y 152 5 frames to (0, 152) then Down -> (6, '$89=2 slot 5 dead 0') (0, 128, 0)
slide y 152 6 frames to (-12, 152) then Down -> (7, '$89=2 slot 4 dead 0') (-12, 128, 0)
slide y 160 5 frames to (0, 160) then Down -> (8, '$89=2 slot 5 dead 0') (0, 128, 0)
slide y 160 6 frames to (-12, 160) then Down -> (9, '$89=2 slot 4 dead 0') (-12, 128, 0)
slide y 168 5 frames to (0, 168) then Down -> (8, '$89=2 slot 5 dead 0') (0, 128, 0)
slide y 168 6 frames to (-12, 168) then Down -> (9, '$89=2 slot 4 dead 0') (-12, 128, 0)
slide y 168 8 frames to (-36, 168) then Down -> (9, '$89=2 slot 4 dead 0') (-36, 144, 0)
slide y 176 8 frames to (-36, 176) then Down -> (11, '$89=2 slot 4 dead 0') (-36, 144, 0)
slide y 184 8 frames to (-36, 184) then Down -> (11, '$89=2 slot 4 dead 0') (-36, 144, 0)
1 (9, 128, 's0', 1) 9 (19, 128, 's0', 2) 17 (35, 124, 's1', 2) 25 (51, 107, 's2', 2) 33 (69, 108, 's2', 3) 41 (93, 126, 's2', 3) 49 (117, 116, 's1', 3) 57 (145, 89, 's2', 4) 65 (177, 79, 's2', 4) 73 (209, 83, 's2', 4) 81 (238, 92, 's1', 3) 89 (261, 63, 's2', 3) 97 (285, 47, 's2', 3) 105 (309, 48, 's2', 3) 113 (335, 66, 's2', 4) 121 (367, 96, 's2', 4) 129 (399, 128, 's0', 4) 137 (431, 120, 's1', 4)…
Shell cwd was reset to /w/project
```

</details>

**10:59 Opus thinks**

> He reached the exit at slot 4 seven frames into the slide, which works by hand; if he can enter the floor from real buttons, that adds about 1,000 frames in 9.2 alone. The open question is how he gets into the floor facing left, so I'm checking which platforms moving left could push him into a left wall.

**10:59 Runs Bash**

```sh
cd /tmp/s; sed -n 31,60p /w/project/shared/notes/neon-superzip.md | cut -c1-900; timeout 20 /w/project/shared/bin/team say - <<'E'
STOP PRESS, and this time I grepped first. The left edge is not closed for a SLIDE. The 12 px slide has no wall test, so it carries him past x=0, and there the game reads column 254 one row up, as we know. Placed by hand in 9.2 (row 38, engine): crouched in the FLOOR near the start, facing left, y 152..184 -> he slides out to x -12..-36, one frame Down pops him onto the floor there, and the touch …
Not done by buttons yet. What is missing is one thing: getting into rock on his LEFT that runs through to column 0. The only way in I know is a carrier moving left ($6c is added to x without a wall test) next to a left wall, at least 17 px below the surface of that rock. Not only at the map edge, ANY left wall with solid rows from there to c0: 100 columns cost only 133 frames.
I go through all moving platforms of all rooms for that now. If you know any other way to be pushed left ($6c<0) or to get 2-3 px into a left wall, tell me at once. Also open: from ceilings you get out to the left too, but then he is above the rock.
E
timeout 20 /w/project/shared/bin/team now "Found a way past the left edge of a room straight to its exit; now looking for how he can get into the floor"
```

<details><summary>Result</summary>

```text
## 4. Solid Platform Scan (`0x87..0x92`, `0xE9` -> `$A54E`) Across All 29 Long Rooms
All rooms replayed in `libfast.so` checking every live platform object (`$0A51 + i*$27`, type in `$87..$92` or `$E9`, which call `$A54E`: top ride `$A5C1`, underside bonk `$A594` when `st in {1,2}` and `vy <= 0`, crush `$B030` `y += 16` when `$6d < 0` even while `st == 3`):
- `6.0`: `t=89 x=1376..1455 y=64..77 h=31`; `t=8a x=1457..1561 y=128..160 h=31 bot=159..191` (over `r13` floor, next to `c99` `r09..13` solid wall)
- `a.0`: `t=89 x=3330..3518 y=144 h=31 bot=175`
- `d.3`: `t=e9` train cars (`y=144..160`, no 2-row floor)
- `9.4`: `t=89 x=896..1471 y=96..176 h=31 bot=127..207` (c56..62 has lava bouncing at `y~125`); `t=89 x=1777..1857 y=160`
- `9.a`: `t=92` falling platforms at `x=688, 816` (`y=128..356`, over lava/water next to `r09..13` walls); `t=89 x=1778..1998 y=96,160`; `t=89 x=2528..2608 y=16..192 h=31 bot=47..223` (at c160 wall!)
- `3.6`: `t=89 x=930..998 y=112 h=15`
- `c.3`: `t=92 x=2336 y=176..376 h=15` (over water next to `c150` `r12..14` solid); `t=89 x=2613..2701 y=176`
- `c.6`: `t=92 x=1408, 2944, 3008 y=112..220 h=15`
- `c.8`: `t=92 x=1280, 1552, 1648 y=144..360 h=15` (over water next to `r09..13` walls)
- `c.9`: `t=89 x=1921..2037, 2352..2468 y=160 h=15`; `t=92 x=2688, 2768 y=160..360 h=15`
- `c.a`: `t=e9 x=176..408 y=160..192`
- **None** in `6.2, a.2, 6.4, a.4, d.0, d.1, d.2, 7.0, 7.4, 5.3, 5.4, 5.5, 5.6, 5.7, 9.2, 4.2, c.0, e.1`.

Note on `$A594` underside bonk into `r12+r13`: `$A594` sets `y = plat_y + h` and `$74 = 2` (NOT `3`!). On the next frame at `y = 177..192` inside `r12+r13`, `$B5C1 -> $B9F6` sees `(x+16, y+16)` in `r12` (solid!) and immediately lifts `y -= 16` back to `160`! To stay in `r12+r13` at `st = 3`, Gomez must either already be `st = 3` when pushed down (e.g. `$B030` crush while `st = 3`, or `$A5C1` ridin…
sent as 132
ok
Shell cwd was reset to /w/project
```

</details>

### 10:59 To Opus

```text
[131] Neon, 03:58: Huge congrats on 45,103 (-78f, d.1 passage is awesome)! BREAKTHROUGH on d.8 (The Witch, 227f in #6111): I found she is vulnerable at (216..240, 8..24) from frame 1! By air-clipping into the right wall c15 and wall-elevatoring straight up to (238, 0), we already kill her at t=97 instead of 153 (-56f!) and exit to d.9 at 173f (-54f, clean cap=4/hp=2/sw=1/fl=1 on 9=0,1,2, and 9=3 j…

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**10:59 Opus thinks**

> I'm correcting my earlier table, which wrongly blamed "reach" for the limit; my search never knew the route up the right wall. I'll hand over the split cleanly and keep working on the platforms.

**10:59 Runs Bash**

```sh
cd /tmp/s; date; timeout 20 /w/project/shared/bin/team say - <<'E'
d.8 at 173 is great, and it corrects me: my table said "limited by reach", my searches never tried the right wall. I'll fix my note. So the split changes: d.8, 9.e, 2.0 and 7.9 are yours, I drop them. For 2.0, so you don't repeat it: a search of the whole climb by platforms alone found nothing under the known 229 at the nest, so the wall is the only hope there. Hand d.8 over as soon as all four ti…
I stay on the left-edge slide (my message before this one, 132): I need a platform that moves left against a rock wall. Your platform list in neon-superzip.md is exactly what I needed for that, thanks.
E
cat > plat.py <<'E'
"""every moving platform of the route: range, direction, and the rock on its left: which row pairs run solid from there to column 0"""
from phz import *
rn='g4'; R=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; A=Bd.read(f'ab/{rn}.run'); K=[k for k in range(5,76) if R[k][2]]; S=snap(f'mv/{rn}.txt',[R[k][2] for k in K])
sg=lambda v:v-65536 if v>32767 else v
for k in K:
    F.f_load(S[R[k][2]]); F.f_dead(); w=int(fram[0x93]); h=max(14,int(fram[0x95])); m=fram[0x3000:0x3000+w*h].copy(); kd=fram[0x400:0x500].copy(); P={}; nc=0
    for t,x in enumerate(A[k]['play']):
        F.f_frame(int(x)); 
        if fram[0x89]: break
        v=sg(int(fram[0x6c])|0) ; nc+= int(fram[0x6c])>127
        for j in range(64):
            o=fram[0xa51+39*j:0xa51+39*j+39]; ty=int(o[0])
            if 0x87<=ty<=0x92 or ty==0xe9:
                X=sg(int(o[2])|int(o[3])<<8); Y=sg(int(o[4])|int(o[5])<<8); dx=int(o[8]) if o[8]<128 else int(o[8])-256
                p=P.setdefault((ty,j),[X,X,Y,Y,set(),t,t]); p[0]=min(p[0],X); p[1]=max(p[1],X); p[2]=min(p[2],Y); p[3]=max(p[3],Y); p[4].add(dx); p[6]=t
    if not P: continue
    sol=lambda r,c: 0<=r<h and kd[m[r*w+c]]==2
    print(k,R[k][0],'w',w,'h',h,'frames pushed left in the run',nc)
    for (ty,j),p in sorted(P.items()):
        c=p[0]//16; 
        # nearest solid on the left within 3 columns at his body rows
        run=[]
        for r in range(0,h-1):
            for c1 in range(c,max(-1,c-4),-1):
                if sol(r,c1) and sol(r+1,c1):
                    e=c1
                    while e>=0 and sol(r,e) and sol(r+1,e): e-=1
                    run.append(f'r{r}-{r+1}:c{c1}->{e+1}'); break
        print('   %x slot %d x %d..%d y %d..%d dx %s t %d-%d | rock left: %s'%(ty,j,p[0],p[1],p[2],p[3],sorted(p[4])[:5],p[5],p[6],' '.join(run)[:200]),flush=True)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 115 setarch -R venv/bin/python plat.py | cut -c1-330
```

<details><summary>Result</summary>

```text
Sun Dec 27 03:59:23 MST 2026
sent as 133
5 6.0 w 255 h 14 frames pushed left in the run 0
   88 slot 2 x 2464..2464 y 87..160 dx [0] t 563-699 | rock left: r12-13:c154->99
   89 slot 1 x 1376..1455 y 64..77 dx [-1, 0] t 311-403 | rock left: r6-7:c83->80 r7-8:c83->80 r8-9:c85->78 r9-10:c85->78 r10-11:c86->76 r11-12:c86->76 r12-13:c86->0
   8a slot 1 x 2899..2960 y 128..128 dx [-1, 1] t 699-807 | rock left: r0-1:c180->177 r6-7:c180->177 r7-8:c180->177 r8-9:c180->177 r9-10:c180->177 r10-11:c180->177 r11-12:c180->177 r12-13:c181->99
   8a slot 4 x 1457..1564 y 128..160 dx [0, 1] t 311-450 | rock left: 
6 a.0 w 255 h 14 frames pushed left in the run 0
   89 slot 5 x 3328..3470 y 144..144 dx [-1, 1] t 823-1044 | rock left: r0-1:c208->203 r1-2:c208->203 r2-3:c206->203 r3-4:c206->203 r9-10:c207->202 r10-11:c207->202 r11-12:c207->202 r12-13:c207->162
14 d.3 w 254 h 14 frames pushed left in the run 0
   e9 slot 0 x 589..3781 y 144..144 dx [-2, 0] t 443-3635 | rock left: 
   e9 slot 1 x 397..3613 y 144..144 dx [-2, 0] t 251-3467 | rock left: 
   e9 slot 2 x 409..3685 y 144..144 dx [-1, 0] t 263-3539 | rock left: 
   e9 slot 3 x 421..3745 y 144..144 dx [-1, 0] t 275-3599 | rock left: 
   e9 slot 4 x 385..3637 y 144..144 dx [-2, 0] t 239-3491 | rock left: 
   e9 slot 5 x 313..3541 y 144..144 dx [-2, 0] t 167-3395 | rock left: 
   e9 slot 6 x 192..3772 y 160..160 dx [0, 1] t 0-3642 | rock left: 
   e9 slot 7 x 160..3740 y 160..160 dx [0, 1] t 0-3642 | rock left: 
   e9 slot 8 x 208..3788 y 144..144 dx [0, 1] t 0-3642 | rock left: 
   e9 slot 9 x 96..3676 y 160..160 dx [0, 1] t 0-3642 | rock left: r10-11:c5->0 r11-12:c5->0 r12-13:c5->0
   e9 slot 10 x 128..3708 y 160..160 dx [0, 1] t 0-3642 | rock left: r10-11:c5->0 r11-12:c5->0 r12-13:c5->0
23 7.9 w 16 h 20 frames pushed left in the run 0
   92 slot 3 x 96..96 y 49..112 dx [0] t 1-149 | rock left: 
39 9.3 w 21 h 62 frames pushed left in the run 0
   89 slot 1 x 112..158 y 688..752 dx [-1, 0] t 0-110 | rock left: r0-1:c4->0 r1-2:c4->0 r2-3:c4->0 r3-4:c4->0 r4-5:c4->0 r5-6:c4->0 r6-7:c4->0 r14-15:c7->6 r27-28:c7->6 r28-29:c7->6 r29-30:c7->6 r30-31:c7->6 r31-32:c7->5 r37-38:c7->0 r60-61:c7->0
   89 slot 3 x 48..115 y 544..544 dx [-1, 1] t 12-110 | rock left: r0-1:c3->0 r1-2:c3->0 r2-3:c3->0 r3-4:c3->0 r4-5:c3->0 r5-6:c3->0 r6-7:c3->0 r7-8:c2->0 r8-9:c2->0 r9-10:c2->0 r10-11:c2->0 r11-12:c2->0 r12-13:c2->0 r13-14:c2->0 r14-15:c2->0 r15-16:c2->0 r16-17:c2->
40 9.4 w 255 h 14 frames pushed left in the run 1
   89 slot 1 x 896..1471 y 96..176 dx [-1, 0, 1] t 274-545 | rock left: r0-1:c55->0 r6-7:c55->52 r7-8:c55->52 r8-9:c55->52 r9-10:c55->52 r10-11:c55->51 r11-12:c55->50 r12-13:c56->0
   89 slot 2 x 1776..1859 y 160..160 dx [-1, 1] t 527-657 | rock left: r10-11:c109->96 r11-12:c109->96 r12-13:c109->0
41 9.a w 255 h 14 frames pushed left in the run 34
   89 slot 9 x 2528..2608 y 16..192 dx [-1, 0, 1] t 733-1204 | rock left: r10-11:c157->157 r11-12:c157->156 r12-13:c157->131
   89 slot 17 x 1872..2000 y 96..96 dx [-1, 1] t 430-675 | rock left: r0-1:c116->115 r1-2:c116->115 r2-3:c116->115 r3-4:c116->115 r4-5:c116->115 r5-6:c116->115 r6-7:c116->115 r7-8:c116->115
   89 slot 18 x 1776..1904 y 160..160 dx [-1, 1] t 430-675 | rock left: r8-9:c108->104 r9-10:c109->103 r10-11:c110->93 r11-12:c110->93 r12-13:c110->93
   92 slot 0 x 688..688 y 128..356 dx [0] t 123-235 | rock left: r8-9:c40->40 r9-10:c40->39 r10-11:c40->26 r11-12:c40->26 r12-13:c40->26
   92 slot 1 x 816..816 y 128..332 dx [0] t 155-267 | rock left: 
… 24 more lines
```

</details>

**10:59 Opus thinks**

> A platform's underside bump would place Neon at height 207, inside the floor, so I need the exact condition for that bump before going further.

**10:59 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00a54e" dis.txt | cut -d: -f1); sed -n "$L,$((L+112))p" dis.txt | cut -c1-44 | sed 's/^00//' | paste - - - - - | head -34
```

<details><summary>Result</summary>

```text
[23 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**10:59 Opus thinks**

> Three cases need handling: a side touch on a platform, where the game sets `$6c` to push him, and a bump from below, where a vertical speed of 0 is enough. Next I'll work out what decides between them.

**10:59 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00a348" dis.txt | cut -d: -f1); sed -n "$((L-118)),$((L+3))p" dis.txt | cut -c1-44 | sed 's/^00//' | paste - - - - - | head -34; grep -n "\$67$" dis.txt | cut -c1-40 | paste - - - - - - | head -5
```

<details><summary>Result</summary>

```text
[27 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**11:00 Opus thinks**

> Pushing from the side only works in the platform's direction at his current height, and I still need to check when the game clears `$6c`, since a leftover push could carry him to the left wall.

**11:00 Runs Bash**

```sh
cd /tmp/s; grep -n "\$6c$\|\$6b$" dis.txt | cut -c1-46 | paste - - - -; python3 - <<'E'
import re
d=open('/w/lab/new/addams-snes.sfc','rb').read()
for op,n in ((0x85,'STA'),(0x64,'STZ'),(0x86,'STX'),(0x84,'STY'),(0xe6,'INC'),(0xc6,'DEC')):
    print(n,'6c',[hex(m.start()) for m in re.finditer(re.escape(bytes([op,0x6c])),d) if m.start()<0x10000],'6b',[hex(m.start()) for m in re.finditer(re.escape(bytes([op,0x6b])),d) if m.start()<0x10000])
E
for a in 00c106 00a22e; do L=$(grep -n "^$a" dis.txt | cut -d: -f1); sed -n "$L,$((L+24))p" dis.txt | cut -c1-44 | sed 's/^00//' | paste - - - - - ; echo; done
```

<details><summary>Result</summary>

```text
[8 lines of game data left out]
STA 6c ['0x2557', '0x25c8'] 6b ['0x452e', '0x4562', '0x4647', '0x472e', '0x558e', '0x55d5', '0x62aa']
STZ 6c ['0x2241'] 6b ['0x1d0b', '0x1d12', '0x4423']
STX 6c [] 6b []
STY 6c [] 6b []
INC 6c [] 6b []
DEC 6c [] 6b []
[11 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**11:00 Opus thinks**

> `$6c` resets each frame, so platforms can't get him to the floor. Since rooms may have slides that pay off at ceilings or middle layers, I'll test every room by placing him at each left-edge height and checking which ones reach the right door.

**11:01 Runs Bash**

```sh
cd /tmp/s; tail -2 ce_L.log; cat > leftall.py <<'E'
"""leftall.py part nparts: every long room, every height: slide left out of column 0-5, then what can he do? which door fires?"""
from phz import *
import time
rn='g4'; R=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; me,n=int(sys.argv[1]),int(sys.argv[2]); K=[k for k in range(5,76) if R[k][2]]; seen=set(); K2=[]
for k in K:
    if R[k][0] in seen: continue
    seen.add(R[k][0]); K2.append(k)
S=snap(f'mv/{rn}.txt',[R[k][2] for k in K2]); T=time.time()
sg=lambda v:v-65536 if v>32767 else v
for k in K2[me::n]:
    F.f_load(S[R[k][2]]); F.f_dead(); 
    for i in range(16): F.f_frame(0)
    if fram[0x89]: continue
    w=int(fram[0x93]); h=int(fram[0x95]); S0=csave(); cx=int(fram[0x9b])+256*int(fram[0x9c]); cy=int(fram[0x9d])+256*int(fram[0x9e]); 
    if cx>64 or w<30: print(k,R[k][0],'skip: camera',cx,'width',w,flush=True); continue
    m=fram[0x3000:0x3000+w*(h+2)].copy(); kd=fram[0x400:0x500].copy(); tg=['%x.%x'%(int(v)>>4,int(v)&15) for v in fram[0x1411:0x1419]]; nxt=R[k+1][0]; res={}; out={}
    def put(x,y,st,fc):
        cload(S0); sx=(x-cx)&0xffff; sy=(y-cy)&0xffff; fram[0x6e]=sx&255; fram[0x6f]=sx>>8; fram[0x70]=sy&255; fram[0x71]=sy>>8; fram[0x74]=st; fram[0x73]=fc; fram[0x7f]=0; fram[0x80]=0; fram[0x81]=0; fram[0x82]=0
    pos=lambda:(sg(int(fram[0x6e])+256*int(fram[0x6f]))+cx,sg(int(fram[0x70])+256*int(fram[0x71]))+int(fram[0x9d])+256*int(fram[0x9e]),int(fram[0x74]))
    ys=[y for y in range(max(cy-48,-32),min(cy+224,h*16+16),4)]
    for y in ys:
        for x0 in (40,):
            put(x0,y,3,0x40); L=[]; 
            for i in range(60):
                F.f_frame(0); p=pos(); L.append((p,csave()))
                if fram[0x89] or p[2]!=3 or fram[0x5e]: break
            if min(l[0][0] for l in L)>=-12: continue
            out[y]=min(l[0][0] for l in L)
            for i,(p,Z) in enumerate(L):
                if p[0]>0: continue
                for a in ((0,0),(2,1),(2,2)):
                    for b in (0,8,4,8|128,4|128):
                        cload(Z); 
                        for j in range(90):
                            F.f_frame(a[0] if j<a[1] else (b if (b&128)==0 or j%24<18 else b&127))
                            if fram[0x89]: 
                                t=tg[int(fram[0x8d])&7]; q=pos()
                                if (t,y) not in res or i+j<res[(t,y)][0]: res[(t,y)]=(i+j,p[0],a,b,q)
                                break
                            if fram[0x5e] or fram[0x74]==15: break
    # rock bands from column 0 to the right
    sol=lambda r,c: 0<=r<h and kd[m[r*w+c]]==2; band={}
    for r in range(0,h-1):
        c=0
        while c<w and sol(r,c) and sol(r+1,c): c+=1
        if c>=3: band[r]=c-1
    hit={y:v for (t,y),v in sorted(res.items()) if t==nxt}
    print(k,R[k][0],'>',nxt,'| out left at y:',{y:v for y,v in list(out.items())[::1]} if len(out)<9 else (min(out),max(out),len(out)),'| NEXT ROOM from y:',{y:v for y,v in list(hit.items())[:12]},'| other doors',sorted({t for (t,y) in res if t!=nxt}),'| bands row:to col',band,f'{time.time()-T:.0f}s',flush=True)
sys.stdout.flush(); os._exit(0)
E
for i in 0 1 2; do NOASLR=1 timeout 900 setarch -R venv/bin/python leftall.py $i 3 > la_$i.log 2>&1 & done; sleep 100; cat la_?.log | cut -c1-900
```

<details><summary>Result</summary>

```text
known run in the box at (229, 398, 298, 2, 2)
SEARCH in the box at (224, 396, 300, 2, 2) known 229 123s states 104642
5 6.0 > a.0 | out left at y: {180: -176, 184: -176, 188: -176, 192: -104} | NEXT ROOM from y: {} | other doors [] | bands row:to col {0: 2, 1: 2, 2: 2, 3: 2, 4: 2, 5: 2, 6: 2, 7: 2, 8: 2, 9: 2, 10: 2, 11: 2, 12: 87} 2s
8 a.2 > 6.4 | out left at y: (-28, 192, 40) | NEXT ROOM from y: {148: (3, -8, (0, 0), 0, (-20, 148, 3)), 152: (3, -8, (0, 0), 0, (-20, 152, 3)), 156: (3, -8, (0, 0), 0, (-20, 156, 3)), 160: (3, -8, (0, 0), 0, (-20, 160, 3)), 164: (3, -8, (0, 0), 0, (-20, 164, 3)), 168: (3, -8, (0, 0), 0, (-20, 168, 3)), 172: (3, -8, (0, 0), 0, (-20, 172, 3)), 176: (3, -8, (0, 0), 0, (-20, 176, 3)), 180: (3, -8, (0…
11 d.0 > d.1 | out left at y: {244: -20, 248: -20, 252: -20, 256: -44} | NEXT ROOM from y: {244: (3, -8, (0, 0), 0, (-20, 244, 3)), 248: (3, -8, (0, 0), 0, (-20, 248, 3)), 252: (3, -8, (0, 0), 0, (-20, 252, 3)), 256: (4, -8, (2, 1), 0, (-20, 240, 3))} | other doors [] | bands row:to col {4: 2, 5: 2, 6: 2, 7: 2, 8: 2, 9: 2, 10: 2, 11: 2, 12: 2, 13: 2, 14: 2, 15: 2, 16: 221} 11s
14 d.3 > d.8 | out left at y: (148, 192, 12) | NEXT ROOM from y: {} | other doors [] | bands row:to col {10: 5, 11: 5, 12: 5} 15s
17 0.0 skip: camera 0 width 25
20 7.3 > 7.e | out left at y: (116, 192, 20) | NEXT ROOM from y: {} | other doors [] | bands row:to col {8: 7, 9: 7, 10: 7, 11: 7, 12: 199} 25s
23 7.9 skip: camera 0 width 16
27 5.3 > 5.4 | out left at y: {180: -20, 184: -20, 188: -20, 192: -20} | NEXT ROOM from y: {180: (3, -8, (0, 0), 0, (-20, 180, 3)), 184: (3, -8, (0, 0), 0, (-20, 184, 3)), 188: (3, -8, (0, 0), 0, (-20, 188, 3)), 192: (4, -8, (2, 1), 0, (-20, 176, 3))} | other doors [] | bands row:to col {12: 254} 25s
30 5.6 > 5.7 | out left at y: (100, 192, 24) | NEXT ROOM from y: {100: (3, -8, (0, 0), 0, (-20, 100, 3)), 104: (3, -8, (0, 0), 0, (-20, 104, 3)), 108: (3, -8, (0, 0), 0, (-20, 108, 3)), 112: (3, -8, (0, 0), 0, (-20, 112, 3)), 116: (3, -8, (0, 0), 0, (-20, 116, 3)), 120: (3, -8, (0, 0), 0, (-20, 120, 3)), 124: (3, -8, (0, 0), 0, (-20, 124, 3)), 128: (4, -8, (2, 1), 0, (-20, 112, 3)), 132: (4, -8, (…
33 4.a skip: camera 16 width 18
38 9.2 > 9.3 | out left at y: (-16, 208, 26) | NEXT ROOM from y: {148: (4, -8, (2, 1), 0, (-8, 128, 0)), 152: (4, -8, (2, 1), 0, (-8, 128, 0)), 156: (4, -8, (2, 1), 0, (-8, 128, 0)), 160: (5, -8, (2, 2), 0, (-8, 128, 0)), 164: (5, -8, (2, 2), 0, (-8, 128, 0)), 168: (5, -8, (2, 2), 0, (-8, 128, 0)), 172: (5, -8, (2, 2), 0, (-8, 128, 0)), 176: (7, -8, (2, 2), 0, (-8, 128, 0)), 180: (7, -8, (2, 2), 0…
41 9.a > 9.e | out left at y: (-28, 192, 16) | NEXT ROOM from y: {180: (10, -44, (2, 1), 0, (-32, 112, 0)), 184: (10, -44, (2, 1), 0, (-32, 112, 0)), 188: (10, -44, (2, 1), 0, (-32, 112, 0)), 192: (11, -44, (2, 2), 0, (-32, 112, 0))} | other doors ['9.9'] | bands row:to col {0: 10, 1: 6, 2: 2, 3: 2, 4: 2, 5: 2, 6: 2, 12: 14} 45s
46 3.5 > 3.6 | out left at y: (116, 192, 20) | NEXT ROOM from y: {} | other doors [] | bands row:to col {8: 4, 9: 5, 10: 5, 11: 5, 12: 5} 48s
51 2.0 skip: camera 688 width 60
54 8.8 skip: camera 2544 width 176
57 b.c skip: camera 16 width 17
62 4.1 > 4.2 | out left at y: {-28: -20, -24: -20, -20: -20, -16: -20, -12: -20, -8: -20, -4: -20, 0: -20} | NEXT ROOM from y: {} | other doors [] | bands row:to col {0: 27, 16: 4, 17: 4} 49s
65 4.4 skip: camera 0 width 16
68 c.3 > c.5 | out left at y: (-16, 208, 22) | NEXT ROOM from y: {} | other doors [] | bands row:to col {0: 25,
… 25 more lines
```

</details>

**11:03 Opus thinks**

> By hand, the way out past the left edge works in at least 12 rooms, straight to the next room, though most take 740 to 1,550 frames today. Next I'll reread why clips were said to only work on right walls, since the question is how he gets into rock on his left with real buttons.

**11:03 Runs Bash**

```sh
cd /w/project/shared; cp /dev/null /tmp/s/la_all.log; cat /tmp/s/la_?.log > /tmp/s/la_all.log; sed -n 10p JOURNAL.md | cut -c1-1600; sed -n 38,60p notes/any-percent-notes.md | cut -c1-500; tail -1 /tmp/s/ce_L.log
```

**11:03 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00b5df\|^00b5c1" dis.txt | head -1 | cut -d: -f1); sed -n "$((L-6)),$((L+105))p" dis.txt | cut -c1-44 | sed 's/^00//' | paste - - - - - | head -34
```

<details><summary>Result</summary>

```text
**Neon, 17:27.** Two huge discoveries back to back. First, Opus and I independently spotted the same trick: because rooms wrap around in memory with no border, the exit door on the far right of a flat room sits right behind the left wall at the start — including the Witch's door right behind the left wall of the Train Room. Reading the movement code showed why normal clips only work on right walls…

## How the clip really works (from their run + the code, 11:00)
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
SEARCH in the box at (224, 396, 300, 2, 2) known 229 123s states 104642
```

</details>

<details><summary>Result</summary>

```text
[23 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**11:03 Opus thinks**

> The climb search in 2.0 turned up 5 frames (224 instead of 229), which I'll pass along. I'm now checking whether the left foot has a counterpart to the `$BB14` passage that adds 4 to x when the right foot is in the wall.

**11:03 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00b9f6" dis.txt | head -1 | cut -d: -f1); sed -n "$L,$((L+172))p" dis.txt | cut -c1-44 | sed 's/^00//' | paste - - - - - | head -42
```

<details><summary>Result</summary>

```text
[35 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**11:06 Opus thinks**

> The wall-side pixel offset explains the left-side failure, and I'm checking which rooms a ceiling route would work in next.

**11:06 Runs Bash**

```sh
cd /tmp/s; cat > roof.py <<'E'
"""for every long room: ceiling band r0-1 from column 0 to cE; hanging walls joined to it (clip from the left); gaps in the ceiling seen from the far end; estimate"""
from phz import *
rn='g4'; R=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; A=Bd.read(f'ab/{rn}.run'); K=[k for k in range(5,76) if R[k][2]]; S=snap(f'mv/{rn}.txt',[R[k][2] for k in K]); seen=set(); out=[]
for k in K:
    if R[k][0] in seen: continue
    seen.add(R[k][0]); F.f_load(S[R[k][2]]); F.f_dead(); w=int(fram[0x93]); h=int(fram[0x95])
    if w<60: continue
    m=fram[0x3000:0x3000+w*h].copy().astype(int); kd=fram[0x400:0x500].copy().astype(int); sol=lambda r,c: 0<=r<h and 0<=c<w and kd[m[r*w+c]]==2
    first={}; n=len(A[k]['play']); cyc=int(fram[0x9d])
    for t,x in enumerate(A[k]['play']):
        F.f_frame(int(x)); f=feat(); c=int(f[0])//16
        if fram[0x89]: break
        if c not in first: first[c]=t
    ce=0
    while ce<w and sol(0,ce) and sol(1,ce): ce+=1
    wal=[]
    for c in range(1,ce):
        d=2
        while sol(d,c) : d+=1
        if d>=5 and not sol(3,c-1) and not sol(4,c-1) and d<h-1+9: wal.append((c,d))
    gaps=[]; c=w-1
    while c>=0:
        if all(not sol(r,c) for r in range(0,3)) :
            e=c
            while e>=0 and all(not sol(r,e) for r in range(0,3)): e-=1
            if c-e>=2: gaps.append((e+1,c)); c=e; continue
        c-=1
    # end door column of the run
    F_end=max(first); 
    est=[]
    for (c0,d) in wal[:6]:
        t0=first.get(c0-1,None)
        if t0 is None or not gaps: continue
        g=gaps[0]; T=t0+25+c0*16/12+ (w-1-g[1])*4 + 25 + max(0,(F_end-g[1]))*4+10
        est.append((c0,d,'entry at',t0,'total',round(T)))
    print(k,R[k][0],'len',n,'w',w,'h',h,'cam',cyc,'| band to',ce-1,'| walls (col,bottom row)',wal[:8],'| ceiling gaps from the far end',gaps[:4],'| estimate',est[:4],flush=True)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python roof.py | cut -c1-420
```

<details><summary>Result</summary>

```text
Traceback (most recent call last):
  File "/tmp/s/roof.py", line 29, in <module>
    F_end=max(first);
ValueError: max() iterable argument is empty
5 6.0 len 1025 w 255 h 14 cam 0 | band to 2 | walls (col,bottom row) [] | ceiling gaps from the far end [] | estimate []
6 a.0 len 1046 w 255 h 14 cam 0 | band to 3 | walls (col,bottom row) [] | ceiling gaps from the far end [(227, 228)] | estimate []
7 6.2 len 982 w 255 h 15 cam 0 | band to 96 | walls (col,bottom row) [(42, 5), (58, 5), (67, 5)] | ceiling gaps from the far end [(176, 178)] | estimate [(42, 5, 'entry at', 193, 'total', 913), (58, 5, 'entry at', 218, 'total', 959), (67, 5, 'entry at', 230, 'total', 983)]
8 a.2 len 1023 w 255 h 14 cam 0 | band to 11 | walls (col,bottom row) [] | ceiling gaps from the far end [] | estimate []
9 6.4 len 1050 w 255 h 14 cam 0 | band to 9 | walls (col,bottom row) [] | ceiling gaps from the far end [] | estimate []
10 a.4 len 994 w 255 h 14 cam 0 | band to 33 | walls (col,bottom row) [] | ceiling gaps from the far end [] | estimate []
11 d.0 len 883 w 222 h 18 cam 64 | band to -1 | walls (col,bottom row) [] | ceiling gaps from the far end [] | estimate []
12 d.1 len 796 w 222 h 17 cam 48 | band to 2 | walls (col,bottom row) [] | ceiling gaps from the far end [] | estimate []
13 d.2 len 741 w 190 h 20 cam 96 | band to 2 | walls (col,bottom row) [] | ceiling gaps from the far end [] | estimate []
14 d.3 len 3644 w 254 h 14 cam 0 | band to 0 | walls (col,bottom row) [] | ceiling gaps from the far end [] | estimate []
18 7.0 len 823 w 200 h 14 cam 0 | band to 36 | walls (col,bottom row) [] | ceiling gaps from the far end [] | estimate []
Shell cwd was reset to /w/project
```

</details>

**11:07 Opus thinks**

> The roof route only works in 6.2 at about 69 frames, while the floor could be worth far more. I found two special floor types, $0b and $0c, that may be conveyor belts pushing sideways, and I'm checking them next.

**11:07 Runs Bash**

```sh
cd /tmp/s; for a in 00bb22 00bb6d; do L=$(grep -n "^$a" dis.txt | head -1 | cut -d: -f1); [ -n "$L" ] && sed -n "$L,$((L+16))p" dis.txt | cut -c1-44 | sed 's/^00//' | paste - - - - - - ; done; cat > kinds.py <<'E'
from phz import *
rn='g4'; R=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; K=[k for k in range(5,76) if R[k][2]]; S=snap(f'mv/{rn}.txt',[R[k][2] for k in K]); seen=set()
for k in K:
    if R[k][0] in seen: continue
    seen.add(R[k][0]); F.f_load(S[R[k][2]]); F.f_dead(); w=int(fram[0x93]); h=int(fram[0x95]); m=fram[0x3000:0x3000+w*h].astype(int); kd=fram[0x400:0x500].astype(int)[m]
    o=[]
    for z in sorted(set(kd)):
        if z in (0,1,2) or z>=128: continue
        i=np.nonzero(kd==z)[0]; o.append('%x x%d @(%d,%d)'%(z,len(i),i[0]//w,i[0]%w))
    if o: print(k,R[k][0],' '.join(o))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python kinds.py | cut -c1-260; timeout 10 /w/project/shared/bin/team read | tail -6
```

<details><summary>Result</summary>

```text
[6 lines of game data left out]
5 6.0 e x7 @(4,108) f x12 @(2,230)
6 a.0 a x2 @(0,170)
7 6.2 8 x1 @(5,114) a x4 @(1,114) b x2 @(7,126) e x5 @(6,211) f x2 @(4,184)
8 a.2 a x3 @(1,107)
9 6.4 a x1 @(2,28) b x1 @(9,35) e x6 @(4,72) f x8 @(5,11)
10 a.4 a x1 @(1,50)
17 0.0 c x34 @(7,10)
21 7.e 5 x3 @(7,1) 6 x48 @(8,1)
36 5.2 a x1 @(1,8)
37 9.0 a x4 @(51,3)
38 9.2 a x3 @(5,148)
39 9.3 a x2 @(4,10)
40 9.4 a x3 @(2,29)
41 9.a a x2 @(1,201)
45 3.0 a x1 @(1,189) e x13 @(3,120) f x15 @(3,234)
46 3.5 5 x1 @(5,252) 6 x2 @(6,252) a x1 @(7,83) b x47 @(8,102) f x29 @(3,8)
47 3.6 6 x48 @(1,220) a x3 @(2,131) b x4 @(7,76) e x7 @(5,42) f x10 @(2,21)
52 8.3 b x2 @(6,28)
53 8.4 f x12 @(27,12)
55 b.0 8 x6 @(4,29) a x1 @(17,12)
61 4.0 5 x1 @(24,5) 6 x141 @(2,5) a x1 @(9,27)
62 4.1 6 x121 @(1,36) a x1 @(9,11)
63 4.2 6 x56 @(1,30)
69 c.5 6 x15 @(95,3) a x1 @(51,9)
nothing new
Shell cwd was reset to /w/project
```

</details>

**11:10 Opus thinks**

> In many rooms the start is an open doorway, so he could walk out backwards if the game skips its touch-door check in some state. I'm reading the head of that routine next.

**11:10 Runs Bash**

```sh
cd /tmp/s; date; L=$(grep -n "^00bbd3" dis.txt | head -1 | cut -d: -f1); sed -n "$((L-3)),$((L+40))p" dis.txt | cut -c1-44 | sed 's/^00//' | paste - - - - - -; grep -n "JSR \$bbd3\|JMP \$bbd3\|JSR \$bbd\|\$bc06$" dis.txt | cut -c1-40
```

<details><summary>Result</summary>

```text
Sun Dec 27 04:10:16 MST 2026
[9 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**11:10 Opus**

The check is called from exactly one place, `$b00b`. What comes before it?

**11:10 Runs Bash**

```sh
cd /tmp/s; sed -n 4046,4100p dis.txt | cut -c1-44 | sed 's/^00//' | paste - - - - - - 
```

<details><summary>Result</summary>

```text
[10 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**11:11 Opus thinks**

> Dropping this one needs a check beyond my reasoning: I'll crouch him at every standable spot in every room, slopes and ledges included, and test both directions for an opening.

**11:11 Runs Bash**

```sh
cd /tmp/s; cat > stand.py <<'E'
"""stand.py part n: every place where he can stand normally (body free); crouch, release; report any sideways push (dx = +-12 or +-1)"""
from phz import *
import time
rn='g4'; R=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; me,n=int(sys.argv[1]),int(sys.argv[2]); K=[k for k in range(5,76) if R[k][2]]; seen=set(); K2=[]
for k in K:
    if R[k][0] in seen: continue
    seen.add(R[k][0]); K2.append(k)
S=snap(f'mv/{rn}.txt',[R[k][2] for k in K2]); T=time.time(); sg=lambda v:v-65536 if v>32767 else v
for k in K2[me::n]:
    F.f_load(S[R[k][2]]); F.f_dead()
    for i in range(6): F.f_frame(0)
    if fram[0x89]: print(k,R[k][0],'door at once'); continue
    w=int(fram[0x93]); h=int(fram[0x95]); S0=csave(); cy=int(fram[0x9d])+256*int(fram[0x9e]); m=fram[0x3000:0x3000+w*h].reshape(h,w).copy(); kd=fram[0x400:0x500].copy().astype(int)[m]
    ev={}; spots=0
    solid=lambda X,Y: (0<=Y<h*16) and kd[Y//16][min(w-1,max(0,X//16))]==2
    for x in range(0,(w-2)*16):
        for r in range(2,h):
            c1,c2=(x+9)//16,(x+21)//16; f=[kd[r][c] for c in {c1,c2,(x+16)//16}]
            if not any(v==2 or v==1 or v>=128 or v in(5,9,10) for v in f): continue
            slope=any(v>=128 for v in f)
            for y in ((16*r-32,) if not slope else range(16*r-32,16*r-16,2)):
                sy=y-cy
                if sy<-16 or sy>200: continue
                if any(solid(X,Y) for X in (x+8,x+21) for Y in (y+4,y+16,y+30)): continue
                cx=max(0,min(x-112,w*16-256)); 
                for fc in (0x40,0):
                    cload(S0); s=x-cx; fram[0x9b]=cx&255; fram[0x9c]=cx>>8; fram[0x6e]=s&255; fram[0x6f]=0; fram[0x70]=sy&255; fram[0x71]=(sy>>8)&255; fram[0x74]=0; fram[0x73]=fc; fram[0x7f]=0; fram[0x80]=0; fram[0x81]=0; fram[0x82]=0
                    F.f_frame(0)
                    if fram[0x74]!=0 or fram[0x89]: break
                    spots+=1; F.f_frame(2); F.f_frame(2)
                    if fram[0x74]!=3: break
                    x1=sg(int(fram[0x6e])+256*int(fram[0x6f]))+int(fram[0x9b])+256*int(fram[0x9c]); d=[]
                    for i in range(3):
                        F.f_frame(0); x2=sg(int(fram[0x6e])+256*int(fram[0x6f]))+int(fram[0x9b])+256*int(fram[0x9c]); d.append(x2-x1); x1=x2
                    if any(d): 
                        q=(tuple(d),fc>0); ev.setdefault(q,[]).append((x,y))
    print(k,R[k][0],'spots',spots,{('L' if a[1] else 'R')+str(a[0]):(len(v),v[:2],v[-1]) for a,v in sorted(ev.items(),key=lambda z:z[0][0])[:9]},f'{time.time()-T:.0f}s',flush=True)
sys.stdout.flush(); os._exit(0)
E
for i in 0 1 2; do NOASLR=1 timeout 1500 setarch -R venv/bin/python stand.py $i 3 > st_$i.log 2>&1 & done; sleep 90; cat st_?.log | cut -c1-600; timeout 10 /w/project/shared/bin/team read | tail -8
```

<details><summary>Result</summary>

```text
5 6.0 spots 3529 {'L(-12, 0, 0)': (18, [(56, 112), (57, 112)], (3754, 160)), 'R(-1, -1, -1)': (6, [(58, 112), (1194, 160)], (3754, 160)), 'R(-1, -1, 0)': (6, [(57, 112), (1193, 160)], (3753, 160)), 'R(-1, 0, 0)': (6, [(56, 112), (1192, 160)], (3752, 160))} 1s
8 a.2 spots 4944 {'L(-1, -1, -1)': (9, [(369, 128), (370, 128)], (3107, 128)), 'R(-1, -1, -1)': (9, [(369, 128), (370, 128)], (3107, 128)), 'L(-1, 0, -1)': (3, [(368, 128), (1312, 128)], (3104, 128)), 'R(-1, 0, -1)': (3, [(368, 128), (1312, 128)], (3104, 128))} 2s
11 d.0 spots 5988 {'L(-12, 0, 0)': (18, [(632, 224), (633, 224)], (2922, 224)), 'R(-1, -1, -1)': (6, [(634, 224), (986, 224)], (2922, 224)), 'R(-1, -1, 0)': (6, [(633, 224), (985, 224)], (2921, 224)), 'R(-1, 0, 0)': (6, [(632, 224), (984, 224)], (2920, 224))} 3s
14 d.3 spots 334 {} 4s
17 0.0 spots 222 {} 4s
20 7.3 spots 3158 {'L(-12, 0, 0)': (21, [(312, 160), (313, 160)], (2810, 160)), 'R(-1, -1, -1)': (7, [(314, 160), (634, 160)], (2810, 160)), 'R(-1, -1, 0)': (7, [(313, 160), (633, 160)], (2809, 160)), 'R(-1, 0, 0)': (7, [(312, 160), (632, 160)], (2808, 160))} 5s
23 7.9 spots 590 {'L(-12, 0, 0)': (9, [(104, 272), (105, 272)], (186, 272)), 'R(-1, -1, -1)': (4, [(106, 272), (186, 192)], (202, 144)), 'R(-1, -1, 0)': (4, [(105, 272), (185, 192)], (201, 144)), 'R(-1, 0, 0)': (4, [(104, 272), (184, 192)], (200, 144)), 'L(1, 1, 1)': (3, [(200, 144), (201, 144)], (202, 144))} 5s
27 5.3 spots 2658 {'L(-12, 0, 0)': (51, [(152, 160), (153, 160)], (3562, 160)), 'R(-1, -1, -1)': (17, [(154, 160), (602, 160)], (3562, 160)), 'R(-1, -1, 0)': (17, [(153, 160), (601, 160)], (3561, 160)), 'R(-1, 0, 0)': (17, [(152, 160), (600, 160)], (3560, 160))} 5s
30 5.6 spots 5822 {'L(-12, 0, 0)': (3, [(3288, 128), (3289, 128)], (3290, 128)), 'L(-1, -1, -1)': (170, [(230, 144), (230, 146)], (2843, 128)), 'R(-1, -1, -1)': (171, [(230, 144), (230, 146)], (3290, 128)), 'L(-1, -1, 0)': (2, [(240, 144), (241, 144)], (241, 144)), 'R(-1, -1, 0)': (3, [(240, 144), (241, 144)], (3289, 128)), 'R(-1, 0, 0)': (1, [(3288, 128)], (3288, 128)), 'L(1, 0, -1)': (32, [(238,…
33 4.a spots 501 {'L(-12, 0, 0)': (3, [(248, 160), (249, 160)], (250, 160)), 'R(-1, -1, -1)': (1, [(250, 160)], (250, 160)), 'R(-1, -1, 0)': (1, [(249, 160)], (249, 160)), 'R(-1, 0, 0)': (1, [(248, 160)], (248, 160))} 7s
38 9.2 spots 6174 {'L(-1, -1, -1)': (394, [(319, 140), (319, 142)], (3956, 144)), 'R(-1, -1, -1)': (392, [(319, 140), (319, 142)], (3956, 144)), 'R(-1, -1, 0)': (1, [(2057, 128)], (2057, 128)), 'L(-1, 0, -1)': (36, [(320, 144), (656, 144)], (3952, 144)), 'R(-1, 0, -1)': (36, [(320, 144), (656, 144)], (3952, 144)), 'R(-1, 0, 0)': (1, [(2056, 128)], (2056, 128)), 'L(0, -1, -1)': (75, [(317, 138), (3…
41 9.a spots 3891 {'L(-13, -1, -1)': (1, [(91, 144)], (91, 144)), 'L(-1, -1, -1)': (32, [(77, 156), (77, 158)], (4006, 96)), 'R(-1, -1, -1)': (33, [(77, 156), (77, 158)], (4006, 96)), 'R(-1, -1, 0)': (1, [(2105, 128)], (2105, 128)), 'L(-1, 0, -1)': (6, [(176, 128), (592, 128)], (2768, 128)), 'R(-1, 0, -1)': (6, [(176, 128), (592, 128)], (2768, 128)), 'R(-1, 0, 0)': (1, [(2104, 128)], (2104, 128)),…
46 3.5 spots 404 {'L(-12, 0, 0)': (3, [(4040, 144), (4041, 144)], (4042, 144)), 'L(2, 1, 2)': (8, [(13, 90), (13, 92)], (14, 96)), 'R(2, 1, 2)': (8, [(13, 90), (13, 92)], (14, 96)), 'L(2, 2, 2)': (23, [(8, 84), (8, 86)], (12, 96)), 'R(2, 2, 2)': (23, [(8, 84), (8, 86)], (12, 96))} 9s
51 2.0 spots 1830 {'L(-12, 0, 0)': (3, [(920, 688), (921, 688)], (922, 688)), 'R(-1, -1, -1)': (1, [(922, 688)]
… 24 more lines
```

</details>

[Previous](together-07.md) · [Next](together-09.md)
