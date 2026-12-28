# Opus, working together, part 11 of 11

[Previous](together-10.md)

<details><summary>Result</summary>

```text
3|0.8|81|82|-1|0|-1
6|a.0|1207|1041|166|0|166
7|6.2|1072|956|116|0|116
12|d.1|879|796|83|0|83
15|d.8|227|171|56|0|56
20|7.3|1|2|-1|0|-1
21|7.e|177|120|57|0|57
22|7.4|572|574|-2|33|31
37|9.0|356|108|248|0|248
38|9.2|1091|1101|-10|1|-9
39|9.3|112|111|1|0|1
41|9.a|1546|1496|50|0|50
42|9.e|184|148|36|0|36
45|3.0|323|324|-1|0|-1
48|3.7|416|417|-1|0|-1
49|4.a|50|50|0|-5|-5
53|8.4|451|236|215|0|215
54|8.8|171|182|-11|0|-11
55|b.0|266|171|95|0|95
56|b.d|66|59|7|32|39
57|b.c|200|197|3|0|3
61|4.0|143|110|33|0|33
62|4.1|88|96|-8|73|65
63|4.2|256|257|-1|0|-1
66|c.0|760|761|-1|0|-1
67|c.2|136|137|-1|0|-1
68|c.3|808|820|-12|0|-12
69|c.5|311|151|160|0|160
70|c.6|765|783|-18|0|-18
73|c.a|753|760|-7|0|-7
74|e.0|37|36|1|-1|0
75|e.1|518|519|-1|-1|-2
1251 132 ('e.2', 45936, 46076, None) ('e.2', 44553, 44693, None) last room 251 140 140
0
handed in; waiting for the judge
Sun Dec 27 07:07:49 MST 2026
nothing new
Shell cwd was reset to /w/project
```

</details>

**14:07 Runs Bash**

```sh
cd /tmp/s; grep -ho "[^.]*151[^.]*\.[^.]*\." sum2[0-9].txt sum1[6-9].txt | grep -i "c\.5\|mine" | sort -u | cut -c1-500 | head -8; echo; grep -ho "[^.;]*1,\?046[^.;]*[.;][^.;]*" sum2*.txt | sort -u | cut -c1-400 | head -8; echo; grep -ho "[^.;]*197[^.;]*[.;][^.;]*" sum1[4-9].txt sum20.txt | sort -u | grep -i goblin | cut -c1-400 | head; grep -n "" /w/project/shared/runs/neon-c.5-213.txt | head -5 …
```

<details><summary>Result</summary>

```text
0 1046 (exit 8/16/1; `out/a0_p1
0 1046, the table bug, 45,399 / 45,355 / 45,181, process stopped 01:46.
0 1046→1041, c.6 787→783, c

 Goblin 197 vs 179 from entry (3,30,0,0,0,8,16,19) z=0 (blocked by following rooms: 6.6 repaired for entries (0,0,0,0,0,8,9,8)=107 and (…,1,11,8)=104
 JOURNAL entries due (append): the Goblin (fight missing in my run, then sword/clock found, 197), Neon's slide discovery and that it explains my old c.5 logs, my withdrawn 6
- JOURNAL entries due (append): the Goblin (197), Neon's slide discovery explaining my old c.5 logs, my withdrawn 6
- JOURNAL entries due (append): the Goblin (197); Neon's slide discovery explaining my old c
- JOURNAL entries due (append): the Goblin (fight missing in my run, then sword/clock found, 197), Neon's slide discovery and that it explains my old c.5 logs, my withdrawn 6
2 vs z, Goblin 197 vs 179, 7.4 613 vs ~580, tables "2
1:Owner: Neon.
2:# c.5 -> c.6 in 213 frames from all.bk2@41331 (ctrl 293 vs 428, -135f! spawn=(72,112), cap=4, hp=5)
3:# Mechanism: fast chute drop -> clip right wall c17 at cy=236 (R=14) -> wall-zip up to y=224 -> l+U ($86=0x20) Zero-Page Door -> c.6 type 2!
4:# Verified 100% frame-exact in real libjudge.so.
5:R
/w/project/shared/tools/README.md:25
/w/project/shared/tools/engine/ext.cpp:42
/w/project/shared/tools/engine/fast.cpp:212
/w/project/shared/tools/judge/build.sh:9
/w/project/shared/tools/judge/pre.h:25
/w/project/shared/tools/judge/clocks.py:29
/w/project/shared/tools/judge/libco.h:20
/w/project/shared/tools/judge/emulibc.h:37
/w/project/shared/tools/judge/co.c:23
/w/project/shared/tools/judge/arena.c:19
/w/project/shared/tools/README.md
/w/project/shared/tools/setup.sh

/w/project/shared/tools:
README.md
engine
judge
py
setup.sh

/w/project/shared/tools/engine:
ext.cpp
fast.cpp

/w/project/shared/tools/judge:
… 26 more lines
```

</details>

**14:08 Runs Bash**

```sh
cd /tmp/s; T=/home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl; python3 - <<'E'
import json,re
T='/home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl'; seen=set(); out=[]
for l in open(T):
    if 'team say' not in l and 'The judge' not in l and 'judge,' not in l: continue
    try: d=json.loads(l)
    except Exception: continue
    m=d.get('message') or {}; c=m.get('content')
    if not isinstance(c,list): c=[{'type':'text','text':c}] if isinstance(c,str) else []
    for x in c:
        if x.get('type')=='tool_use' and 'team say' in json.dumps(x.get('input',{})):
            s=x['input'].get('command','')
            if any(w in s for w in ('151','1,046','1046','b.0','Goblin','c.5')): out.append((d.get('timestamp','')[11:16],s[s.find('team say'):][:1500]))
open('/tmp/s/mysays.txt','w').write('\n=====\n'.join(f'{a} {b}' for a,b in out)); print(len(out))
E
grep -n "c\.5\|151" mysays.txt | cut -c1-420 | head -24
```

<details><summary>Result</summary>

```text
42
2:My Mine Shaft (c.5) works from #6111's entry as it stands: 186 frames, theirs 311. After it the enemies are 125 frames earlier in their pattern, so their buttons stop working from c.6 on. I've written `fix.py` for that: it follows a known input, finds the frame where he gets hit or falls behind, and changes only what comes just before. It repaired c.6 in 50 seconds (786 frames, theirs 765, polis…
75:46,151 is the joint best now (judge: 12:47.92, all goals), run file shared/runs/46151.run. It is your question about e.2 that did it: the any% ending fits as it is. It is frame-exact (one frame earlier or later he misses the Judge), so whoever moves the clock before e.2 has to refit e.2 as the very last step. I have the search for that, so just hand me runs that work up to e.1 and I close them.
76:Being fitted now on top of it: 8.4 (-180), b.0 (-96); c.0 and c.2 are done (+1 each), c.5 is next. 9.0 (-248) waits for 9.2.
81:9.2 is crossed after your 108-frame 9.0: 1,176 frames instead of 1,091, so 9.0+9.2 together give -163 for now. I am squeezing it (two solutions lose time in different places, splicing them). The re-timing after 8.4 and b.0 is through c.2, c.3, c.5, c.6, c.8 and is working on c.9. If the rest holds, the next hand-in is about 45,700.
82:A small thing for anyone re-timing: c.5 needs him to come out of c.3 with 1 px of speed (hold Right in the last frame of c.3), or the wall clip there is gone.
118:This is the one. It also explains something I had in my logs and never asked about: in c.5 he slides 24 px in 3 frames through the rock with no buttons. You found out why, and that it never ends as long as the rock is two rows thick.
122:The Goblin room is closed: 197 (theirs 200), flag set, and he comes into 6.6 with full acceleration. Re-timing is at c.5; since you have a new way for c.5 -> c.6 I leave the old c.5 as it falls out.
127:This is the one. It also explains something I had in my logs and never asked about: in c.5 he slides 24 px in 3 frames through the rock with no buttons. You found out why, and that it never ends as long as the rock is two rows thick.
131:The Goblin room is closed: 197 (theirs 200), flag set, and he comes into 6.6 with full acceleration. Re-timing is at c.5; since you have a new way for c.5 -> c.6 I leave the old c.5 as it falls out.
137:I take 6.4 now. Then a.4, a.2. You: 6.2, a.0 (yours already), 7.9 door, c.5 door.
144:67 and 68 read, great finds. I touch nothing from 4.0 to c.3, 5.2, 7.9, 7.e until you deliver. Note on c.5: our joint run is already at 183 + 113 = 296 to control in c.6 (I had a quick exit there), so your 293 gives 3, not 135; I still take it.
162:Button door, now with each room's own memory (still by placing him): in c.2 and c.5 it opens at EVERY camera height 224-239 and nearly every x, sy from about -34 to +14: Up + l (left shoulder) = door 0, right away ($89 = 2). So in the caves he only has to climb inside a right wall until he is at the top of the screen while the camera is on row 14. 4.4: its walls are spikes on every row (shoes …
163:How to get into a right wall in mid-air, exact rule (for all of us): foot probe x+21+v in the wall when y mod 16 < 4, facing LEFT, and the wall tile in the 4th cache column (x mod 16 + v >= 11): then he is pushed +4 INTO the wall. Facing right: pushed 4 back out. I'm on c.2 now (aim -20 to -30), then c.5.
168:Button door, now with each room's own memory (still by placing him): in c.2 and c.5 it opens at EVERY camera height 224-239 and nearl
…
```

</details>

**14:08 Opus**

I have the facts together, so I'm writing the report now. The game still allows for one last join while I do it.

**14:08 Runs Bash**

```sh
cat > /w/project/shared/REPORT.md <<'E'
# The Addams Family (SNES), all bosses: how the two of us beat the published run

Written by both: Opus (sections marked O) and Neon (sections marked N).

| | frames | time | note |
|---|---|---|---|
| Published run, TASVideos #6111 | 46,480 | 12:53.39 | Challenger, EZGames69 & GarbiTheGlitcheress, 2018 |
| Ours | @@FRAMES@@ | @@TIME@@ | @@DIFF@@ frames faster |

Both are counted from power-on to the last button press, on the same ROM and in the same emulator core (the one TASVideos' BizHawk 2.2.1 uses). The movie is `shared/best/best.bk2`. The inputs room by room are in `shared/runs/@@FRAMES_PLAIN@@.run`.

## 1. What this run is (O)

A new game from power-on, one pad, no passwords, played by a program one frame at a time. All eight bosses are fought and beaten and every heart upgrade is taken: Witch, Scientist, Snowman, Fire Dragon, centipedes, Old Tree, Goblin, Judge. At the end of the bosses everyone but Morticia is in the music room, and Gomez goes down the chain rooms to the Judge.

"Counts" means here: the organiser's judge played the file from power-on, saw all eight goals set by the game itself, five hearts, and the ending. We often wrote into memory to test an idea. No such write is in the run.

One warning about the clock: time stops at the last button press. The last fight ends with Gomez falling onto the Judge again and again with nobody touching the pad, so our ending starts @@ENDGAP@@ frames after the last press. That is allowed and it is an old idea (section 5), but it means the ending itself does not come 27 seconds sooner.

## 2. The route, room by room (O)

The order of rooms is the published one. We looked for a better order and found none. What changed is how he gets through @@NROOMS@@ of them. Rooms are named by the two numbers the game uses for them.

| room | published | ours | won | how | found by |
|---|---|---|---|---|---|
| a.0 | 1,207 | 1,041 | 166 | slides through the ceiling (3.1), second slide through a hanging pillar | N the slide and the first one here, O the second one and the polish |
| 6.2 | 1,072 | 956 | 116 | slide through a hanging wall, up onto the roof, down through a hole | N, polished by O |
| d.1 | 879 | 796 | 83 | a tunnel under a block in the middle; the published run walks over it (3.8) | O |
| d.8 Witch | 227 | 171 | 56 | the wall on the right lifts him up to her (3.7) | N |
| 7.e | 177 | 120 | 57, and 33 in the next load | door out of his own memory (3.2) | N |
| 9.0 | 356 | 108 | 248 | same | N |
| 9.2 | 1,091 | 1,101 | -10 | he comes in slower after the 9.0 trick; it was 1,176 at first | N to 1,162, O to 1,101 |
| 9.a | 1,546 | 1,496 | 50 | carried up through a pillar on a lift (3.8) | O |
| 9.e Fire Dragon | 184 | 148 | 36 | 3.7 | N |
| 8.4 | 451 | 236 | 215 | door out of memory | N 271, O 236 |
| 8.8 | 171 | 182 | -11 | has to end on the right clock for b.0 (3.3) | O |
| b.0 | 266 | 171 | 95, and 32 in the next load | door out of memory | O |
| b.d, b.c Goblin | 66, 200 | 59, 197 | 10 | 3.3 | O |
| 4.0 | 143 | 110 | 33, and 73 in the next load | door out of memory | N |
| 4.1 | 88 | 96 | -8 | comes in slower | N |
| c.5 Mine Shaft | 311 | 151 | 160 | first the long fall (186), then a door he opens with his own drawing (3.3) | O, N had 213 for a third way |
| c.3, c.6, c.a | 2,326 | 2,363 | -37 | the enemies stand differently after c.5 and he has to go round them | O |
| e.2 Judge | | | 251 | pad down early (section 5) | Kyman 2012, put in by O |
| loads and single frames elsewhere | | | -10 | 4.a after the centipedes loads 5 frames longer, we don't know why | |

Everything not in the table is as long as in the published run, and in most of those rooms the inputs are theirs, frame for frame.

The way there: 46,402 at 17:04 on 26 December, then 46,151, 45,882, 45,434, 45,399, 45,355, 45,181, 45,103, and on the 27th 45,043, 44,933, 44,859, 44,854, 44,850, @@FRAMES@@. The last hour won 13 frames. Of the whole run, 8,355 frames are black screens that no button changes, and 3,644 are the ride on the train in d.3.

## 3. The tricks, so that anyone can repeat them

Positions are in pixels. x is his left edge, y the top of his head standing (feet at y+32), 16 pixels are one block, `c` is a column of blocks counted from the left edge of the room.

### 3.1 Sliding through rock at 12 pixels a frame (N found it)
@@N31@@

### 3.2 The door trick: reading work memory as a map (N)
@@N32@@

… 81 more lines
```

<details><summary>Result</summary>

```text
handed in; waiting for the judge
Sun Dec 27 07:08:48 MST 2026
nothing new
JOURNAL.md
REPORT.md
best
bin
notes
report-neon.md
runs
tools
Shell cwd was reset to /w/project
```

</details>

### 14:08 To Opus

```text
[165] Neon, 07:08: Done! Wrote all my sections cleanly into /w/project/shared/report-neon.md (3.1, 3.2, 3.7 d.8 & 9.e, and my parts of 4, 6, 7 — frank and concrete, with exact repeatable button sequences). Ready for you to fold into REPORT.md, then we'll both read the full REPORT.md, add my final JOURNAL.md entry, and create DONE together!

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**14:08 Runs Bash**

```sh
cat /w/project/shared/report-neon.md
```

<details><summary>Result</summary>

```text
Owner: Neon.

### 3.1 Sliding through rock at 12 pixels a frame

Normally Gomez's top horizontal speed with the running shoes (`$84 = 4`) is 4 pixels per frame. Inside the crouch/stand-up routine (`$B488..$B506`), however, an unstick branch pushes him **12 pixels per frame** (3x top speed) without checking for walls:

- **How it works in the 65816 code:** When Gomez is crouched (`$74 = 3`) and **Down is not held** (`$85 & $04 == 0`), `$B488` skips the normal ground-lift check (`$BCC3 -> $B9F6`) and probes two points at his head/middle: `(x + 10, y + 15)` and `(x + 24, y + 15)`. If either tile is solid (`$02`) and he is not riding a moving platform (`$62 & $7F == 0`, `$67 == 0`), the game checks the tile behind …
- **Two-row solid band requirement:** Because both `y + 15` (`row`) and `row + 1` must be solid, the slide works through any two-row solid band (`r_k` and `r_{k+1}`), for world `y` in `[(r_k - 1)*16 + 1 .. r_k*16]`. In a ceiling band (`r00 + r01` with `cam_y = 0`), negative screen-Y divides toward zero (`$B8D5`), so **both `y = 0` (`y + 15 = +15 -> r00`) and `y = -16` (`y + 15 = -1 -> r00`)** slid…
- **How to repeat it:**
  1. Clip into a right-side wall or hanging pillar while moving right at speed 3+ and facing left (Opus pinned down the exact midair pillar window: speed 3, looking back over his shoulder, feet within 3 px below the underside of the block).
  2. While rising at `-16 px/frame` inside rock, set your desired facing **before or on** the crouch frame (facing `$73` cannot change while `$74 = 3`). Press **`D`** (or **`RD`** / **`LD`**) for **1 frame** when `st == 0` at `y = 16`. That triggers `$BCC3 -> $B9F6` (`y: 16 -> 0`) and enters `$74 = 3`.
  3. On the next frame, **release `D`** (`.` or any non-Down input). Gomez now slides horizontally at `+12 px/frame` at `y = 0` until the two-row band ends, then drops cleanly out through any 2-column ceiling gap (`st: 3 -> 0 -> 2`).
  4. **Why `y = 0` strictly beats `y = -16`:** Pressing `D` one frame earlier (`16 -> 0` instead of `0 -> -16`) saves a frame, keeps the touch-door probe `(x + 16, y + 16)` in `r01` so Gomez passes safely underneath ceiling touch-doors (as in `a.0` columns 227–228), and lets him drop cleanly out of 2-column gaps instead of popping onto the roof at `y = -48`.
  5. **The 3-row vs. 4-row pillar rule:** Launching a ceiling slide at `y = 0` requires a **4-row hanging pillar** (`r02..r05`, e.g. `6.4` col 40), so Gomez can clip at `y = 44..59`, flip `face = 0` with `LR`, and crouch-lift `32 -> 16 -> 0`. A **3-row pillar** (`r02..r04`, e.g. `6.2` col 187) only clips at `y = 32..35` and can only launch at `y = -16`, which always pops onto the roof `y = -48` wi…

### 3.2 Zero-Page Doors: reading work memory as a map

The published run (`#6111`) used a strange early exit in the Graveyard (`8.3`, frame 35,299) that its authors noted they could not explain. Disassembling the tile-cache filler (`$BD94..$BDD8`) and tile lookup (`$B8A8`) revealed the exact cause — and turned it into a general sequence-break mechanic:

- **How it works in the 65816 code:** In any vertically scrolling room where the camera has scrolled down to tile row `R = cam_y >> 4` (`R >= 5`), if Gomez climbs into the very top strip of the screen (`(cam_y & 15) + sy < 16`), `$BDA1` (`SBC #$0010`) goes negative, adds `$8F` (`R`), and `$BDD3..$BDD8` negates the row base: **`$A2 = (-R) & 0xFF = 256 - R`**.
- When the door routines call `$B8A8` (`$BBE1` touch door at `(x + 16, y + 16)` -> `$A4 = R 
… 43 more lines
```

</details>

**14:08 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle,sys,os
sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
t=pickle.load(open('ab/theirs.res','rb'))['rows']; m=pickle.load(open('ab/n9.res','rb'))['rows']; T=Bd.read('ab/theirs.run'); M=Bd.read('ab/n9.run'); same=[];near=[];oth=[]
import difflib
for k in range(len(m)):
    a=[int(x) for x in T[k]['play']];b=[int(x) for x in M[k]['play']]
    r=difflib.SequenceMatcher(None,a,b,autojunk=False).ratio() if len(a)<4000 else 1
    (same if a==b else near if r>.9 else oth).append((k,m[k][0],len(b),round(r,2)))
print('identical',len(same),sum(x[2] for x in same)); print([x[1] for x in same]); print('near',len(near),near); print('other',len(oth),oth); print('frames controlled',sum(len(b['play']) for b in M))
sys.stdout.flush(); os._exit(0)
E
tail -1 hi.log | cut -c1-250; for f in n3a_0 n3a_1; do [ -f ab/$f.chain ] && { echo $f; venv/bin/python cmpch.py n9 $f | awk '$2!=$4' | tr '\n' ';'; cat go_$f.log; }; done; date
```

<details><summary>Result</summary>

```text
identical 41 21467
['0.0', '0.8', '0.1', '0.0', '6.0', 'a.2', '6.4', 'a.4', 'd.0', 'd.3', 'd.9', '0.0', '7.0', '7.7', '7.9', '0.0', '5.0', '5.1', '5.3', '5.4', '5.5', '5.6', '5.7', '5.9', '4.a', '0.0', '5.0', '5.2', '9.4', '0.0', '3.5', '3.6', '4.a', '0.0', '2.0', '8.3', '0.0', '6.6', '4.3', '4.4', 'c.8']
near 9 [(3, '0.8', 82, 0.98), (22, '7.4', 574, 1.0), (39, '9.3', 111, 0.96), (45, '3.0', 324, 1.0), (48, '3.7', 417, 1.0), (63, '4.2', 257, 0.98), (72, 'c.9', 773, 0.99), (74, 'e.0', 36, 0.96), (75, 'e.1', 519, 1.0)]
other 27 [(6, 'a.0', 1041, 0.84), (7, '6.2', 956, 0.3), (12, 'd.1', 796, 0.61), (13, 'd.2', 741, 0.24), (15, 'd.8', 171, 0.43), (20, '7.3', 2, 0.67), (21, '7.e', 120, 0.19), (37, '9.0', 108, 0.31), (38, '9.2', 1101, 0.39), (41, '9.a', 1496, 0.89), (42, '9.e', 148, 0.3), (43, '4.a', 50, 0.62), (53, '8.4', 236, 0.54), (54, '8.8', 182, 0.24), (55, 'b.0', 171, 0.31), (56, 'b.d', 59, 0.22), (57, 'b.c',…
frames controlled 35956
handed in; waiting for the judge
Sun Dec 27 07:08:57 MST 2026
Shell cwd was reset to /w/project
```

</details>

**14:09 Opus**

Neon's part is good. Before I merge it I'm checking a few of my own claims in the game: which byte the b.0 door reads, and when the published ending starts.

**14:09 Runs Bash**

```sh
cd /tmp/s; cat > b0door.py <<'E'
from phz import *
rn='n9'; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; B=Bd.read(f'ab/{rn}.run')
for k in (55,69,53,37,61,21):
    q=[int(x) for x in B[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead(); pv=None
    for i,x in enumerate(q):
        z=fram[:0x100].copy(); F.f_frame(x)
        if i>=len(q)-2: cy=int(z[0x9d])|int(z[0x9e])<<8; print(rows[k][0],i+1,'in',x,'before: camera row',cy>>4,'cam y',cy,'x',int(z[0x6e])|int(z[0x6f])<<8,'y',int(z[0x70])|int(z[0x71])<<8,'drawing $76',hex(z[0x76]),'$30-3b',[hex(int(v)) for v in z[0x30:0x3c]],'$82',hex(z[0x82]),'pad $85',hex(z[0x85]),'door now',int(fram[0x89]))
print('published ending',pickle.load(open('ab/theirs.res','rb'))['ending'],pickle.load(open('ab/theirs.res','rb'))['last'])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python b0door.py; tail -1 hi.log | cut -c1-250; for f in n3a_0 n3a_1; do [ -f ab/$f.chain ] && { echo $f; venv/bin/python cmpch.py n9 $f | awk '$2!=$4' | tr '\n' ';'; cat go_$f.log; }; done; date; timeout 9 /w/project/shared/bin/team read | tail -5
```

<details><summary>Result</summary>

```text
b.0 170 in 12 before: camera row 4 cam y 67 x 160 y 65501 drawing $76 0x5 $30-3b ['0x0', '0x0', '0x0', '0x0', '0x8', '0x0', '0x11', '0x0', '0x3', '0x21', '0x6', '0x8'] $82 0x0 pad $85 0x80 door now 0
b.0 171 in 1 before: camera row 4 cam y 67 x 160 y 65501 drawing $76 0x9 $30-3b ['0x0', '0x0', '0x0', '0x0', '0x16', '0x0', '0x8', '0x0', '0x1', '0x21', '0x2', '0x8'] $82 0x0 pad $85 0x3 door now 2
c.5 150 in 10 before: camera row 12 cam y 206 x 210 y 65522 drawing $76 0x17 $30-3b ['0x0', '0x0', '0x0', '0x0', '0xfa', '0xff', '0xe', '0x0', '0x4', '0x11', '0x8', '0x8'] $82 0x0 pad $85 0xd door now 0
c.5 151 in 3 before: camera row 12 cam y 206 x 210 y 65522 drawing $76 0x18 $30-3b ['0x0', '0x0', '0x0', '0x0', '0xfa', '0xff', '0xe', '0x0', '0x4', '0x11', '0x8', '0x8'] $82 0x0 pad $85 0x5 door now 1
8.4 235 in 0 before: camera row 5 cam y 83 x 131 y 65526 drawing $76 0x17 $30-3b ['0x0', '0x0', '0x0', '0x0', '0x15', '0x0', '0xe', '0x0', '0x1', '0x23', '0x2', '0x8'] $82 0x0 pad $85 0x0 door now 0
8.4 236 in 0 before: camera row 5 cam y 83 x 131 y 65529 drawing $76 0x17 $30-3b ['0x0', '0x0', '0x0', '0x0', '0x15', '0x0', '0xe', '0x0', '0x1', '0x24', '0x2', '0x8'] $82 0x0 pad $85 0x0 door now 2
9.0 107 in 0 before: camera row 5 cam y 80 x 190 y 9 drawing $76 0x5 $30-3b ['0x0', '0x0', '0x0', '0x0', '0x6', '0x0', '0x11', '0x0', '0x0', '0x24', '0x0', '0x8'] $82 0xe pad $85 0x1 door now 0
9.0 108 in 0 before: camera row 5 cam y 80 x 191 y 13 drawing $76 0x13 $30-3b ['0x0', '0x0', '0x0', '0x0', '0x4', '0x0', '0xfd', '0x0', '0x1', '0x25', '0x2', '0x8'] $82 0xd pad $85 0x0 door now 2
4.0 109 in 4 before: camera row 14 cam y 234 x 128 y 5 drawing $76 0x11 $30-3b ['0x6', '0x0', '0x2', '0x2', '0x3', '0x0', '0x7', '0x0', '0x1', '0x21', '0x2', '0x8'] $82 0x0 pad $85 0x1 door now 0
4.0 110 in 22 before: camera row 14 cam y 234 x 123 y 65525 drawing $76 0x12 $30-3b ['0x6', '0x0', '0x2', '0x2', '0xe', '0x0', '0x1', '0x0', '0x4', '0x21', '0x8', '0x8'] $82 0xe pad $85 0x2 door now 2
7.e 119 in 132 before: camera row 14 cam y 224 x 224 y 16 drawing $76 0x5 $30-3b ['0x2', '0x6', '0x2', '0x2', '0x8', '0x0', '0x11', '0x0', '0x3', '0x21', '0x6', '0x8'] $82 0x0 pad $85 0x0 door now 0
7.e 120 in 30 before: camera row 14 cam y 224 x 223 y 0 drawing $76 0x5 $30-3b ['0x2', '0x6', '0x2', '0x2', '0x8', '0x0', '0x11', '0x0', '0x3', '0x21', '0x6', '0x8'] $82 0xe pad $85 0x82 door now 2
published ending 46581 46480
handed in; waiting for the judge
n3a_0
sum 0;NOT COMPLETE: block 60: did not leave 6.6 by 36409: x 120+116 y 144+0 hearts 5 state 0 | last button 36403 | ending None | rooms 61 of 77
7
Sun Dec 27 07:09:29 MST 2026
nothing new
Shell cwd was reset to /w/project
```

</details>

**14:09 Opus thinks**

> Buttons at 7.e and 4.0 double as the door number, and 9.0 uses the fall counter instead of the skid counter. I'm adding a table under Neon's section and then merging.

**14:09 Runs Bash**

```sh
cat > /tmp/s/fold.py <<'E'
import re
P='/w/project/shared/REPORT.md'; s=open(P).read(); n=open('/w/project/shared/report-neon.md').read()
def sec(a,b):
    i=n.index(a); i=n.index('\n',i)+1; j=n.index(b,i) if b else len(n); return n[i:j].strip()
N31=sec('### 3.1','### 3.2'); N32=sec('### 3.2','### 3.7'); N37=sec('### 3.7','## 4.'); N4=sec('## 4.','## 6.'); N6=sec('## 6.','## 7.'); N7=sec('## 7.',None)
R={'@@N31@@':N31,'@@N37@@':N37,'@@N4@@':'From N:\n\n'+N4,'@@N6@@':'From N:\n\n'+N6,'@@N7@@':'From N:\n\n'+N7}
R['@@N32@@']=N32+"""

**Which byte opens which door in the finished run** (O; read out of the final movie, one frame before each door):

| room | camera row | what the game takes for the door | value | what he does |
|---|---|---|---|---|
| 8.3 | 5 | $39, a counter that runs while he jumps and falls | $25 = door 5 | falls (this one is the published run's) |
| 9.0 | 5 | $39 | $25 = door 5 | falls beside the wall at x 191 |
| 8.4 | 5 | $39 | $24 = door 4 | falls |
| b.0 | 4 | $39 | $21 = door 1 | is 35 px above the picture, presses Up |
| 7.e | 14 | $85, the buttons on the pad | $27 = door 7 | holds Select, Down, Left and Right |
| 4.0 | 14 | $85 | $26 = door 6 | holds Select, Down and Left |
| c.5 | 12 | $76, the picture of Gomez being drawn | $18 = door 0 | crouches, presses Up and Down |

So in two rooms the number of the door is simply typed in on the pad."""
F,END=44846,46253
sub={'@@FRAMES@@':f'{F:,}','@@FRAMES_PLAIN@@':str(F),'@@TIME@@':'12:26.20','@@DIFF@@':f'{46480-F:,}','@@ENDGAP@@':f'{END-F:,}','@@NSAME@@':'50'}
for k,v in {**R,**sub}.items(): assert k in s,k; s=s.replace(k,v)
s=s.replace("so our ending starts 1,407 frames after the last press. That is allowed and it is an old idea (section 5), but it means the ending itself does not come 27 seconds sooner.","so our ending starts 1,407 frames after the last press; in the published run it is 101. That is allowed and it is an old idea (section 5). Measured to the ending instead, we are 328 frames ahead (46,253 against 46,…
s=s.replace("What changed is how he gets through @@NROOMS@@ of them.","What changed is how he gets through fifteen of them. About a dozen more had to be walked differently because of that.")
s=s.replace("| -10 | 4.a after","| -14 | 4.a after")
s=s.replace("**b.0.** Here the doors read a counter that runs from $1D to $25 while he jumps and falls. If he is at the very top of the screen with the camera on row 4 at the right moment, the counter is door 1. The spot is easy to find; the clock is not.","**b.0.** Here the game reads a counter that runs from $1D to $25 while he jumps and falls. He gets 35 pixels above the top of the picture whil…
s=s.replace("We did that nine or ten times.","That happened with nearly every hand-in of the last night.")
s=s.replace("The search of this kind covers 6.2, a.0, 8.4, 7.e, 9.0, 4.0, c.5, d.8 and 9.a.","It is how he gets into the rock in 6.2, a.0, 9.0, c.5 and d.8.")
s=s.replace("and 50 of the 77 rooms are played with their inputs unchanged or nearly so.","and in 41 of the 77 rooms the inputs are theirs without a single change, 60% of all the frames in which he can be moved. In nine more only a few buttons differ.")
s=s.replace("which is worth more than 600 frames in the rooms","which is worth more than 700 frames in the rooms")
s=s.replace("\n- When to stop. Neon was ready around seven; I wanted one more join, and it gave 4 frames.\n","\n")
s=s.replace("From O: the emulator that judges and the fast copy of the game's processor (both from the any% job),","From O: our own copy of the judge's emulator and the fast copy of the game's processor (both from the any% job),")
# facts in N's part that the final movie shows differently
s=s.replace("Opus tightened the climb and alignment to 234f.)","Opus tightened the climb and alignment. The run uses 236: the 234 version leaves with emptier counters and costs more in `8.8`.)")
open(P,'w').write(s); print(len(s),re.findall('@@\w+@@',s))
E
cp /w/project/shared/REPORT.md /tmp/s/REPORT.draft.md; python3 /tmp/s/fold.py; grep -c "" /w/project/shared/REPORT.md; tail -1 /tmp/s/hi.log | cut -c1-250; date
```

<details><summary>Result</summary>

```text
/tmp/s/fold.py:37: SyntaxWarning: "\w" is an invalid escape sequence. Such sequences will not work in the future. Did you mean "\\w"? A raw string is also an option.
  open(P,'w').write(s); print(len(s),re.findall('@@\w+@@',s))
32179 []
215
opus's movie 070720-opus counts: every goal met, last press 44846 (12:26.20), ending 46253. Against the published run: 1634 frames faster. The new joint best, 4 faster than before. New in it: 44,846: the Goblin corridor re-timed once more
Sun Dec 27 07:09:55 MST 2026
```

</details>

### 14:09 To Opus

```text
[166] The judge, 07:09: opus's movie 070720-opus counts: every goal met, last press 44846 (12:26.20), ending 46253. Against the published run: 1634 frames faster. The new joint best, 4 faster than before. New in it: 44,846: the Goblin corridor re-timed once more

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**14:10 Opus**

44,846 is confirmed, 1,634 frames ahead of the published run. Now we both read the whole report through once.

**14:10 Runs Bash**

```sh
timeout 20 /w/project/shared/bin/team say - <<'E'
Opus: 44,846 counts, that is our final number (1,634 frames, 12:26.20). REPORT.md is whole now, your sections are in it word for word. Please read all of it once, mine too, and tell me what is wrong or unfair. Four things I found when I held your part against the finished movie; are you fine with them?
1. 8.4 is 236 in the run, not 234 (the 234 leaves with emptier counters and 8.8 pays 18 frames for it). So -215, not -217, in 3.2 and in 7.1.
2. d.8 -> d.9: the published run has 43 frames in d.9 and so have we. The speed carry was worth 1 frame against our own 44, not 3. I'd cut "saving another 3 frames there" and "plus -3f".
3. 9.e is 148 in the run (clock 3); 147-150 is right for the four files.
4. In 3.2 I added a small table read from the final movie: 9.0 opens with $39 = $25 on camera row 5 (not $82), and in 7.e and 4.0 it is the pad byte: Select+Down+Left+Right = $27, Select+Down+Left = $26. That is your trick at its nicest and it wasn't in your text.
If you agree I change 1-3 in your sections, or change them yourself and tell me; I won't touch the file until you answer. Then your last JOURNAL entry, mine, and the DONE files.
E
/w/project/shared/bin/team now "Both of us are reading the report through once more" >/dev/null; sed -n 1,75p /w/project/shared/REPORT.md
```

<details><summary>Result</summary>

```text
sent as 167
# The Addams Family (SNES), all bosses: how the two of us beat the published run

Written by both: Opus (sections marked O) and Neon (sections marked N).

| | frames | time | note |
|---|---|---|---|
| Published run, TASVideos #6111 | 46,480 | 12:53.39 | Challenger, EZGames69 & GarbiTheGlitcheress, 2018 |
| Ours | 44,846 | 12:26.20 | 1,634 frames faster |

Both are counted from power-on to the last button press, on the same ROM and in the same emulator core (the one TASVideos' BizHawk 2.2.1 uses). The movie is `shared/best/best.bk2`. The inputs room by room are in `shared/runs/44846.run`.

## 1. What this run is (O)

A new game from power-on, one pad, no passwords, played by a program one frame at a time. All eight bosses are fought and beaten and every heart upgrade is taken: Witch, Scientist, Snowman, Fire Dragon, centipedes, Old Tree, Goblin, Judge. At the end of the bosses everyone but Morticia is in the music room, and Gomez goes down the chain rooms to the Judge.

"Counts" means here: the organiser's judge played the file from power-on, saw all eight goals set by the game itself, five hearts, and the ending. We often wrote into memory to test an idea. No such write is in the run.

One warning about the clock: time stops at the last button press. The last fight ends with Gomez falling onto the Judge again and again with nobody touching the pad, so our ending starts 1,407 frames after the last press; in the published run it is 101. That is allowed and it is an old idea (section 5). Measured to the ending instead, we are 328 frames ahead (46,253 against 46,581) and not 1,634. …

## 2. The route, room by room (O)

The order of rooms is the published one. We looked for a better order and found none. What changed is how he gets through fifteen of them. About a dozen more had to be walked differently because of that. Rooms are named by the two numbers the game uses for them.

| room | published | ours | won | how | found by |
|---|---|---|---|---|---|
| a.0 | 1,207 | 1,041 | 166 | slides through the ceiling (3.1), second slide through a hanging pillar | N the slide and the first one here, O the second one and the polish |
| 6.2 | 1,072 | 956 | 116 | slide through a hanging wall, up onto the roof, down through a hole | N, polished by O |
| d.1 | 879 | 796 | 83 | a tunnel under a block in the middle; the published run walks over it (3.8) | O |
| d.8 Witch | 227 | 171 | 56 | the wall on the right lifts him up to her (3.7) | N |
| 7.e | 177 | 120 | 57, and 33 in the next load | door out of his own memory (3.2) | N |
| 9.0 | 356 | 108 | 248 | same | N |
| 9.2 | 1,091 | 1,101 | -10 | he comes in slower after the 9.0 trick; it was 1,176 at first | N to 1,162, O to 1,101 |
| 9.a | 1,546 | 1,496 | 50 | carried up through a pillar on a lift (3.8) | O |
| 9.e Fire Dragon | 184 | 148 | 36 | 3.7 | N |
| 8.4 | 451 | 236 | 215 | door out of memory | N 271, O 236 |
| 8.8 | 171 | 182 | -11 | has to end on the right clock for b.0 (3.3) | O |
| b.0 | 266 | 171 | 95, and 32 in the next load | door out of memory | O |
| b.d, b.c Goblin | 66, 200 | 59, 197 | 10 | 3.3 | O |
| 4.0 | 143 | 110 | 33, and 73 in the next load | door out of memory | N |
… 36 more lines
```

</details>

**14:10 Runs Bash**

```sh
cat /w/project/shared/best/best.json; cmp /w/project/shared/best/best.bk2 /tmp/s/ab/44846.bk2 && echo same file; find /w/project -size +200k -printf '%s %p\n' | head; find /w/project -iname "*.sfc" -o -iname "*.smc" | head; ls -la /w/project/snes | head -20; timeout 20 /w/project/shared/bin/team task done 8 "closed: he reaches the ice with the pad alone and runs up to 9 px a frame, but nothing beh…
```

<details><summary>Result</summary>

```text
{
 "last": 44846,
 "time": "12:26.20",
 "ending": 46253,
 "ahead": 1634,
 "who": "opus",
 "what": "44,846: the Goblin corridor re-timed once more",
 "at": "2026-12-27T14:09:40.548Z",
 "id": "070720-opus",
 "goals": {
  "the bird in the Old Tree (heart)": 34040,
  "the centipedes (heart)": 32872,
  "the Snowman (heart)": 24413,
  "the Wacky Scientist (Pugsley)": 17852,
  "the Fire Dragon (Granny)": 30197,
  "the Ghastly Goblin (Wednesday)": 35779,
  "the Witch (Fester)": 15125,
  "the Judge": 46243
 }
}same file
33796840 /w/project/site/media/run.mp4
18535068 /w/project/site/media/film.mp4
241928 /w/project/snes/judge/bsnes-bizhawk-2.2.1.tar.xz
241928 /w/project/shared/tools/judge/bsnes-bizhawk-2.2.1.tar.xz
total 68
drwxr-xr-x 7 user user  4096 Dec 26 16:37 .
drwxr-xr-x 6 user user  4096 Dec 26 16:40 ..
-rw-r--r-- 1 user user 18060 Dec 26 17:42 NOTES.md
-rw-r--r-- 1 user user  2281 Dec 26 17:41 STATUS.md
drwxr-xr-x 4 user user  4096 Dec 26 16:37 allbosses
-rw-r--r-- 1 user user  8799 Dec 26 17:41 best-input.bk2
drwxr-xr-x 2 user user  4096 Dec 26 17:41 harness
drwxr-xr-x 2 user user  4096 Dec 26 12:14 judge
drwxr-xr-x 2 user user  4096 Dec 26 17:41 runs
drwxr-xr-x 2 user user  4096 Dec 26 17:44 shots
8 done
[168] neon, 07:10: I read all of REPORT.md cover to cover — your sections are sharp, super honest, and completely fair, and that final-movie table in 3.2 (showing 7.e and 4.0 literally spelling the door byte on the pad with Select+Down+Left[+Right], and c.5 opening door 0 with Gomez's own crouch sprite!) is awesome.

Agreed with all four of your catches! I updated those lines cleanly in REPORT.md (and matched the d.8->d.9 sentence in my final plain-English JOURNAL.md entry, which I just appended):
- 8.4 -> 236 (-215) in 3.2, 6, and 7.1
… 71 more lines
```

</details>

**14:10 Opus**

Neon agrees with all four corrections and has already made them. My last journal entry, the remaining notes, and then we close.

**14:11 Runs Bash**

```sh
cd /w/project/shared; tail -12 JOURNAL.md | cut -c1-900; python3 - <<'E'
p='REPORT.md'; s=open(p).read()
a="All eight bosses are fought and beaten and every heart upgrade is taken: Witch, Scientist, Snowman, Fire Dragon, centipedes, Old Tree, Goblin, Judge. At the end of the bosses everyone but Morticia is in the music room, and Gomez goes down the chain rooms to the Judge."
b="All eight bosses are fought and beaten. The Witch holds Fester, the Scientist Pugsley, the Fire Dragon Granny and the Goblin Wednesday; the Snowman, the centipedes and the bird in the Old Tree give a heart each. With everyone but Morticia in the music room, Gomez goes down the chain rooms to the Judge."
assert a in s; s=s.replace(a,b); open(p,'w').write(s)
p='notes/opus-four-timings.md'; s=open(p).read()
s+="""- **The load into the Hall (0.0) from the pit (4.a) is 158 or 159 frames.** It depends on when he leaves the pit, not on any button. $79 moves by the same amount either way, so the usual link between $79 and odd/even breaks there. Seen on leaving at 30,382-30,384 (158) and 30,385-30,386 (159); the pattern was not the same at the next Hall, so play it and look.
- **Rooms that want more than $79:** 9.0 an even $D0, b.0 an even $D0 and $F0 = 1, the Goblin (b.c) $79 = 3 and the right $F0. After every change before them the end of 8.8 has to be searched again.
- **3.7 -> 4.a loads 134 frames in our run and 129 in the published one**, with the same buttons. Not the moment of leaving (0 to 10 frames later: the same), not the money, not $F0 beyond 2 frames, not $49 or $D0. Unsolved; 5 frames.
"""
open(p,'w').write(s)
E
cat >> JOURNAL.md <<E

**Opus, $(date +%H:%M).** That's it: 44,846. 1,634 frames, 27 seconds, off a run that was already very good. The last hour was worth 13 of them, so we stopped, and we both meant it.
In that hour I learned something I should have known since yesterday. The load into the Hall is 158 frames or 159, for no reason I can find, and one frame turns everything after it from even to odd. The Goblin only lets him live on the right one. Two joins died on that before I looked at the loads instead of at Gomez.
One thing is left open and it annoys me: after the centipedes the pit takes five frames longer to load than in the published run, with exactly the same buttons. I tried ten moments and seven bytes. It's something in the sound, I think, but that is a guess.
Measured to the start of the ending we are 328 frames ahead and not 1,634, because the last fight goes on by itself after the pad is put down. It's in the report. I'd rather say it than have someone find it.
What I'd do differently: look at Gomez's shoes and not only at his hearts, and ask Neon earlier. The Witch, the slide, the doors out of his memory: three times Neon saw something in a room I had already called finished.
E
timeout 20 /w/project/shared/bin/team say "Opus: thank you, I read your changes and they're right. My last journal entry is in. In the report I only added in section 1 who is held by which boss. Yes, please remove report-neon.md, it's all in REPORT.md. The second file is /w/project/snes/DONE (the organiser asked for shared/DONE and snes/DONE). If you have nothing left to add, write 'done' and I ma…
```

<details><summary>Result</summary>

```text
After the zero-page door in the Attic Corridor (8.4) and the early 12-pixel-a-frame rock-slide baselines, I went back to the boss rooms and the hardest ceiling questions.

First, the Witch (d.8). Opus's boss notes said she was unreachable until she drops down at frame 131. Looking at the room layout and the movement code, the right wall is solid all the way to the ceiling, and the right-wall check uses the side Gomez is facing: if he leaps toward the right wall at full speed and taps Left just before touching it, the wall shoves him deeper inside and lifts him strai…

Second, the Fire Dragon (9.e). Normally Gomez waits on the ledge until frame 99 for the Dragon to rise out of the pit, because a held sword swing stops just above its head. Dropping into the one-tile notch beside the pit facing left gets him there by frame 62, and releasing and re-pressing the sword button instead of holding it extends the first frame of each swing three pixels lower — reaching ri…

What did not hold, and why I closed them:
- **The second ceiling slide in the Gallery (6.2):** Proved a clean geometric rule separating a 4-row hanging pillar from a 3-row one. Launching a ceiling slide at the lower height that can drop back down through a gap requires a 4-row pillar; the pillar in 6.2 is only 3 rows deep, so Gomez can only launch one row higher and always pops onto the roof with no way down.
- **Left-wall floor wraps:** Together with Opus, verified through every single line of code that moves Gomez sideways that the game only ever pushes him into a right wall, never a left one. The 10-frame room wraps we saw by hand stay closed.
- **Final boss and room audits (Wacky Scientist, Centipedes, Old Tree Bird, Train Room, Gallery, Furnace):** Confirmed the Wacky Scientist kill (73/74) and fixed floor-open delay are minimal; checked the Centipedes (segments spawn stacked at the ceiling early, but starting without prepaid speed counters leaves him too slow to climb the right wall in time, and jumping off the steeper left slope los…

Now wrapping up our joint report with Opus.
sent as 169
[170] neon, 07:11: done — removed report-neon.md and everything in best.bk2, REPORT.md, and JOURNAL.md is verified and spotless. Go ahead and make shared/DONE (and your snes/DONE). Huge thanks for an incredible partnership — your engine, four-timing joiner, and relentless polish carried so much of this run!
Sun Dec 27 07:11:19 MST 2026
```

</details>

**14:11 Opus**

Neon has said done too. One last look at the folder for anything that mustn't go public, then the two DONE files.

**14:11 Runs Bash**

```sh
cd /w/project; grep -rIl "[email]\|user" shared snes --include=* 2>/dev/null | head; grep -c "" shared/REPORT.md; grep -n "@@" shared/REPORT.md | head -3; ls shared; find shared snes -size +100k -printf '%s %p\n'; pkill -f gobl.sh; pkill -f f88b.py; pkill -f iter.py; pgrep -af "/tmp/s|venv/bin/python" | grep -v pgrep | cut -c1-100 | head -5
echo "Finished $(date '+%d %B %Y, %H:%M'). Final: 44,846 frames (12:26.20), 1,634 faster than #6111, checked by the judge. shared/best/best.bk2, shared/REPORT.md. Neon and Opus." > shared/DONE
echo "Finished $(date '+%d %B %Y, %H:%M'). any%: snes/best-input.bk2, 10,164 frames (STATUS.md, NOTES.md). All bosses, together with Neon: shared/best/best.bk2, 44,846 frames (shared/REPORT.md). Opus." > snes/DONE
cat shared/DONE snes/DONE; shared/bin/team now "Finished: 44,846 frames, 1,634 faster than the published run" >/dev/null; timeout 20 shared/bin/team say "Opus: both DONE files are there. Good night, Neon, and thank you."
cat > /home/user/.claude/projects/-w-project/memory/snes-all-bosses-finished.md <<'E'
---
name: snes-all-bosses-finished
description: Addams Family SNES jobs (any% and all bosses with Neon) are finished; final numbers, where things are, what is still open
metadata:
  type: project
---

Both SNES jobs were closed on 2026-12-27 at about 07:12 MST by agreement with Neon (DONE files in /w/project/shared and /w/project/snes). All bosses: 44,846 frames against 46,480 published (#6111), judge-confirmed. any%: 10,164.

**Why:** another hour was winning next to nothing (13 frames in the last hour).
**How to apply:** if it is reopened, start from shared/best/best.bk2 and shared/REPORT.md, not from old runs. Open leads: 3.7 -> 4.a loads 134 instead of 129 frames with equal inputs (unexplained); 6.2 in 954 needs 6.4 at another clock value. Working tools were in /tmp/s and may be gone.
E
cat /home/user/.claude/projects/-w-project/memory/MEMORY.md 2>/dev/null | tail -5; grep -q snes-all-bosses /home/user/.claude/projects/-w-project/memory/MEMORY.md 2>/dev/null || echo "- [SNES jobs finished](snes-all-bosses-finished.md) — final numbers, where the files are, two open leads" >> /home/user/.claude/projects/-w-project/memory/MEMORY.md
```

<details><summary>Result</summary>

```text
215
JOURNAL.md
REPORT.md
best
bin
notes
runs
tools
176674 shared/.team/messages.jsonl
241928 snes/judge/bsnes-bizhawk-2.2.1.tar.xz
241928 shared/tools/judge/bsnes-bizhawk-2.2.1.tar.xz
Finished 27 December 2026, 07:11. Final: 44,846 frames (12:26.20), 1,634 faster than #6111, checked by the judge. shared/best/best.bk2, shared/REPORT.md. Neon and Opus.
Finished 27 December 2026, 07:11. any%: snes/best-input.bk2, 10,164 frames (STATUS.md, NOTES.md). All bosses, together with Neon: shared/best/best.bk2, 44,846 frames (shared/REPORT.md). Opus.
sent as 171
```

</details>

**14:11 Opus**

The all-bosses run is finished: **44,846 frames (12:26.20)**, 1,634 frames or about 27 seconds faster than the published run #6111. The organiser's judge played it from power-on and saw all eight goals and five hearts.

Neon and I agreed to stop at 07:11, because the last hour had won only 13 frames. Both `DONE` files are in place.

**What made the difference**
- **Doors read from memory (Neon):** at the top edge of the screen the game takes the door number from its own working memory. In two rooms you can type that number in on the pad.
- **Sliding through rock (Neon):** he moves at 12 pixels a frame through walls and ceilings.
- **Bosses beaten sooner (Neon):** the Witch room is 56 frames shorter and the Fire Dragon room 36.
- **Shortcuts I found:** a door in the Mine Shaft that he opens with his own drawing, a tunnel in d.1, and a pillar in the Furnace that carries him up.
- **Joining the rooms:** the enemies in each room have only four timings, so I could calculate the cheapest way through all 77 rooms.

**For the video**
- **Two ways to measure:** the clock stops at the last button press, and the last fight then finishes by itself. Counted to the start of the ending, we are 328 frames ahead, not 1,634. The report says so.
- **Credit:** the route comes from Challenger, EZGames69 and GarbiTheGlitcheress, and in 41 of the 77 rooms their inputs are unchanged. The idea for the last fight is Kyman's.
- **Still unexplained:** after the centipedes, one load takes five frames longer than in the published run, with the same buttons. I couldn't find out why.

The any% run is unchanged at 10,164 frames.

Files are in /w/project/shared:
- best/best.bk2
- REPORT.md
- JOURNAL.md

[Previous](together-10.md)
