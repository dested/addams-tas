# Opus, the contest, part 3 of 3

[Previous](contest-02.md)

<details><summary>Result</summary>

```text
# The Addams Family (Mega Drive), any% tool-assisted run

@@SUMMARY@@

The run goes from power-on to the ending with a new game, one 3-button pad, no passwords and no cheats. Every input was
found by the programs in `harness/`. I read the published notes on the SNES version (TASVideos, speedrun.com) for ideas;
no recorded inputs were used, and the tricks that matter here turned out to be different ones.

## The route in one paragraph

The game wants four bosses beaten before Lurch opens the door in the Music Room that leads to the endgame. The run never
goes there. It enters the kitchen, gets into the sealed stove, and leaves the Furnace below it through the hole in the
ceiling he fell in by. That hole is also a door, to the Chain Room, which is behind Lurch's door. From there it is the
chain rooms, eight caves, the vault, the treasury and the Judge.

## Room by room

Times are frames from the moment the room is entered to the moment the next one is, loading included (59.92 frames = 1 s).

@@ROOMS@@

## The tricks, and why they work

Addresses are in the game's work RAM ($FFxxxx).

**Leaving the Furnace through the ceiling (skips four bosses).** The hole is 17 pixels above the spot where he enters, but
he enters falling, and a jump from the ledge below is about 45 pixels short. The game has a flag for "standing on a moving
platform" (`C620`). While it is set, he may jump without ground under his feet. It is refreshed every frame by the
collision code, and that code stops running when he dies. So a death on a moving platform leaves the flag set, the respawn
does not clear it, and for one frame he can jump in mid-air. B is simply held through the "life lost" screen. Six frames
after control returns he is through the ceiling. It costs a life and about 4 seconds, and replaces four boss levels.

**Sliding over the checkpoint.** The trick above only works if he respawns at the entrance. The only way down to the
platform leads past a checkpoint that fills the whole shaft. Above it hangs a hint block, one tile below the rock.
Falling past the corner of the slope while facing left makes the game push him 4 pixels to the right (its way of getting
him out of walls), which puts him at x 165, on the last pixels of the block. There he turns, crouches and lets go of Down:
under a low ceiling the game slides a crouching Gomez backwards, 1 pixel a frame, without gravity and without checking
walls. He slides over the block, past the checkpoint, and drops down on its other side.

**Into the stove without its switch.** The stove is sealed by gate tiles, and the switch that opens them is at the other
… 68 more lines
```

</details>

**08:35 Opus**

Some lines need updating (the Judge section, for one) and I'll fill the numbers at the end from the real data. Checking the searches.

**08:35 Runs Bash**

```sh
cd /tmp/h; grep -- "->\|done" lns.log | tail -6; cat big.log; tail -2 refresh.log | cut -c1-150; ./py - <<'E'
from runopt import *
s,at=snapshot('e.2'); d=parse(open('/w/project/tas.txt').read())+[0]*100; load(s); prev=None
for i in range(1930):
    frame(d[at+i] if at+i<len(d) else 0); cur=(r16(0xa5d6),s16(0xc5ae))
    if cur!=prev: print(i,'hearts',cur[0],'judge',cur[1],'x',s16(0x8042)+s16(0xc626),'y',s16(0x8044)+s16(0xc628),end=' | '); prev=cur
E
date
```

<details><summary>Result</summary>

```text
c.a 1033 -> 1032 (from frame 0, w130 k2, rejoined) 185s try 46
c.a done 1032 frames, won 15 tries 55
c.5 667 -> 663 (from frame 130, w200 k2, rejoined) 189s try 76
c.5 done 663 frames, won 4 tries 79
c.6 done 1023 frames, won 0 tries 102
4.8 done 191 frames, won 0 tries 85
4.1 seed 3: 876 frames (was 906) hearts 1 speed 2 BEST 575s
4.0 seed 3: 646 frames (was 643) hearts 2 speed 2  433s
/w/project/site/media/run.mp4 34.3 MB end 15731 262.52 s 23 rooms
film [[455, 477], [570, 700], [1309, 1498], [1586, 1872], [1942, 1956], [2039, 2053], [2159, 2312], [3421, 3563], [4039, 4192], [4592, 4745], [5810, 6
0 hearts 2 judge 7 x 56 y 176 | 374 hearts 2 judge 6 x 115 y 30 | 454 hearts 2 judge 5 x 106 y 68 | 534 hearts 2 judge 4 x 107 y 38 | 994 hearts 2 judge 3 x 243 y 51 | 1075 hearts 2 judge 2 x 239 y 66 | 1155 hearts 2 judge 1 x 240 y 45 | 1408 hearts 2 judge 0 x 183 y 36 | 1829 hearts 1 judge 0 x 114 y 17 | 1835 hearts 1 judge -2 x 113 y 21 | Sat Dec 26 01:35:19 MST 2026
Shell cwd was reset to /w/project
```

</details>

**08:35 Runs Bash**

```sh
lab commit "4:22.52: fourth-opening finish, faster rooms" | tail -1; cd /tmp/h; sleep 40; tail -4 lns.log; cat > suffq.sh <<'E'
#!/bin/bash
cd /tmp/h; while pgrep -f bigq.sh >/dev/null; do sleep 2; done
./py /w/project/harness/runopt.py 4.4 --width 900 --cap 5 --procs 3 --seeds 31,32,33,34,35,36 > r_44d.log 2>&1
./py /w/project/harness/runopt.py c.9 --width 900 --procs 3 --seeds 41 >> big.log 2>&1
./py /w/project/harness/runopt.py c.a --width 900 --procs 3 --seeds 41 >> big.log 2>&1
E
chmod +x suffq.sh; (nohup ./suffq.sh >/dev/null 2>&1 &); for k in c.a c.9 c.3; do ./py stall.py $k; done
```

<details><summary>Result</summary>

```text
saved 1317907 (134 files changed, 7123 insertions(+), 2170 deletions(-))
4.4 416 -> 415 (from frame 340, w130 k2, rejoined) 18s try 51
4.4 try 60 from 30 nothing (no meeting) 20s
4.4 try 120 from 180 nothing (met but broke later) 42s
4.4 try 180 from 230 nothing (no meeting) 60s
c.a frames 1032 distance 2938 at full speed 979 lost 53
  t0 x56(col 4) y80 lost 6; t30 x127(col 8) y103 lost 7; t660 x1944(col 122) y120 lost 4; t960 x2807(col 176) y117 lost 9
c.9 frames 1049 distance 3034 at full speed 1011 lost 38
  t0 x72(col 5) y112 lost 6; t60 x233(col 15) y73 lost 5; t240 x754(col 48) y106 lost 4; t420 x1281(col 81) y131 lost 14; t840 x2512(col 158) y83 lost 7
c.3 frames 1101 distance 3033 at full speed 1011 lost 90
  t0 x72(col 5) y128 lost 6; t30 x143(col 9) y122 lost 9; t60 x207(col 13) y160 lost 4; t540 x1634(col 103) y97 lost 5; t600 x1800(col 113) y134 lost 12; t900 x2648(col 166) y119 lost 37; t930 x2628(col 165) y116 lost 11
Shell cwd was reset to /w/project
```

</details>

**08:36 Opus thinks**

> I found a bug in C650 where area 4 stores the room number as the area, which could make a respawn in a Chain Room land him in the wrong place. I'm reading the respawn code next to check that.

**08:36 Runs Bash**

```sh
cd /tmp/h; n=$(grep -n "^07b700" dis.txt | cut -d: -f1); sed -n "$n,$((n+122))p" dis.txt
```

<details><summary>Result</summary>

```text
[122 lines of game data left out]
; <- 7b9cc
Shell cwd was reset to /w/project
```

</details>

**08:36 Runs Bash**

```sh
cd /tmp/h; n=$(grep -n "^07b94a" dis.txt | cut -d: -f1); sed -n "$n,$((n+110))p" dis.txt | grep -v "^;" | head -100; grep -n "ff81a8\|ff81b0\|ff81b8" dis.txt
```

<details><summary>Result</summary>

```text
[105 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**08:36 Runs Bash**

```sh
cd /tmp/h; n=$(grep -n "^0876b8" dis.txt | cut -d: -f1); sed -n "$n,$((n+110))p" dis.txt
```

<details><summary>Result</summary>

```text
[90 lines of game data left out]

; <- 83ed0 7ba5c
[19 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**08:37 Opus**

Respawns use the room's own table and the same door index, so there are no wrong warps there. That settles the structural ideas, and grinding is what's left. Status:

**08:37 Runs Bash**

```sh
cd /tmp/h; date; grep -- "->\|done" lns.log | tail -5; cat big.log; uptime; ./py - <<'E'
import json,glob
from opt import best
from runopt import *
tot=0
for k in ['1.0','0.0','5.0','5.2','9.0','4.0','4.1','4.2','4.8','4.2b','4.3','4.4','c.0','c.2','c.3','c.5','c.6','c.8','c.9','c.a','e.0','e.1']:
    q=best(k); print(k,len(q),end=' ')
print()
E
```

<details><summary>Result</summary>

```text
Sat Dec 26 01:37:08 MST 2026
c.5 667 -> 663 (from frame 130, w200 k2, rejoined) 189s try 76
c.5 done 663 frames, won 4 tries 79
c.6 done 1023 frames, won 0 tries 102
4.8 done 191 frames, won 0 tries 85
4.4 416 -> 415 (from frame 340, w130 k2, rejoined) 18s try 51
4.1 seed 3: 876 frames (was 906) hearts 1 speed 2 BEST 575s
4.0 seed 3: 646 frames (was 643) hearts 2 speed 2  433s
on the box [(432, 798, 1), (432, 798, 1), (432, 796, 1), (432, 797, 1)] 55s
through the door after 496 72s
seed 3 496 frames BEST
 01:37:08 up 5 days,  6:57,  0 users,  load average: 15.01, 20.18, 26.89
1.0 4 0.0 139 5.0 120 5.2 496 9.0 462 4.0 643 4.1 876 4.2 54 4.8 197 4.2b 44 4.3 67 4.4 415 c.0 1020 c.2 342 c.3 1101 c.5 663 c.6 1023 c.8 1046 c.9 1049 c.a 1032 e.0 33 e.1 694
Shell cwd was reset to /w/project
```

</details>

**08:37 Opus thinks**

> The stove room dropped by 8 (504 to 496), and the wide searches keep finding different solutions of similar length. I'm next running independent starts, polishing each, and keeping the best.

**08:37 Runs Bash**

```sh
cd /tmp/h; grep -n "best/" /w/project/harness/*.py | cut -c1-170; grep -n "def record" -A14 /w/project/harness/opt.py; grep -n "force" /w/project/harness/runopt.py | head
```

<details><summary>Result</summary>

```text
/w/project/harness/pipeline.py:7:    json.dump(dict(inputs=bytes(q).hex(), steps=to_steps(s, q).hex(), flag=flag), open(f'/tmp/h/best/fight_{flag}_{int(time.time())}.json
/w/project/harness/pipeline.py:37:        for f in sorted(glob.glob('/tmp/h/best/fight*.json')):
60:def record(key, inputs, note='', steps=None, force=False):
61-    """keep the shortest inputs seen for a room; returns the improvement in frames"""
62-    p = f'{BEST}/{key}.json'; old = json.load(open(p)) if os.path.exists(p) else None
63-    if old and not force and len(old['inputs']) // 2 <= len(inputs): return 0
64-    with open(p + f'.{os.getpid()}', 'w') as f: json.dump(dict(key=key, n=len(inputs), inputs=bytes(inputs).hex(), steps=bytes(steps).hex() if steps else None, note=note, t=time.time()), f)
65-    os.replace(p + f'.{os.getpid()}', p); return (len(old['inputs']) // 2 - len(inputs)) if old else len(inputs)
66-def best_steps(key):
67-    p = f'{BEST}/{key}.json'; d = json.load(open(p)) if os.path.exists(p) else {}
68-    return bytes.fromhex(d['steps']) if d.get('steps') else None
69-def best(key):
70-    p = f'{BEST}/{key}.json'
71-    return bytes.fromhex(json.load(open(p))['inputs']) if os.path.exists(p) else None
72-
73-# The game sometimes needs two video frames for one step of its main loop, and when that happens depends on the music.
74-# A room's inputs are therefore also known per step: the button held when a step began, held on through the extra frame.
19:    p.add_argument('--seeds', default='0'); p.add_argument('--movie'); p.add_argument('--loss', type=int, default=1); p.add_argument('--noise', type=float, default=2.0); p.add_argument('--v', type=int, default=0); p.add_argument('--cap', type=int); p.add_argument('--force', action='store_true'); p.add_argument('--vw', type=float, default=0.6)
21:    old = None if a.force else best(a.key); nm = f'{a.key} faster'; bm = Beam(a.width, 8, a.procs)
28:        q, f = r; g = record(a.key, q, f'w{a.width} k{a.k} s{sd}', steps=to_steps(s, q), force=a.force and not won); print(f'{a.key} seed {sd}: {len(q)} frames (was {len(old) if old else "-"}) hearts {f[12]} speed {f[14]} {"BEST" if g else ""} {time.time()-t:.0f}s', flush=True)
Shell cwd was reset to /w/project
```

</details>

**08:37 Runs Bash**

```sh
cd /tmp/h; grep -n "^BEST" /w/project/harness/opt.py; sed -i "s#^BEST *= *.*#BEST = os.environ.get('BESTDIR', '/tmp/h/best')   \# another folder keeps an independent attempt apart until it is finished#" /w/project/harness/opt.py; grep -n "^BEST\|^import" /w/project/harness/opt.py; cat > /w/project/harness/basin.sh <<'E'
#!/bin/bash
# basin.sh <procs> <polish seconds> <rounds> room:width[:cap] ... : a fresh solution of a room, polished on its own; kept if it ends up shorter
cd /tmp/h; P=$1; S=$2; N=$3; shift 3
for r in $(seq 1 $N); do for spec in "$@"; do
  IFS=: read k w cap <<< "$spec"; seed=$((RANDOM % 9000 + 100)); D=/tmp/h/alt/${k}_$seed; mkdir -p $D
  BESTDIR=$D ./py /w/project/harness/runopt.py $k --width $w ${cap:+--cap $cap} --procs $P --seeds $seed --force > $D/log 2>&1
  [ -f $D/$k.json ] && for i in 1 2; do BESTDIR=$D ./py /w/project/harness/lns.py $k --secs $S --procs $P --seed $((seed + i)) >> $D/log 2>&1; done
  ./py - $D $k $seed <<'PY' >> basin.log 2>&1
import sys, json, os
from opt import record
D, k, seed = sys.argv[1:4]; p = f'{D}/{k}.json'
if not os.path.exists(p): print(k, seed, 'no way found'); sys.exit()
d = json.load(open(p)); first = [l for l in open(f'{D}/log') if ' seed ' in l][:1]; os.environ.pop('BESTDIR', None)
g = record(k, bytes.fromhex(d['inputs']), f'basin {seed}: ' + d['note'], steps=bytes.fromhex(d['steps']) if d.get('steps') else None)
print(k, 'seed', seed, first[0].split(':')[1].split('frames')[0].strip() if first else '?', '->', d['n'], f'BEST by {g}' if g else '')
PY
done; done
E
chmod +x /w/project/harness/basin.sh; pkill -f suffq.sh; pkill -f sched.sh; pkill -f "lns.py"; sleep 0.5; (nohup /w/project/harness/basin.sh 3 90 30 4.4:500:5 4.0:500 4.1:600 c.a:400 c.9:400 c.5:500 e.1:400 c.3:500 0.0:400 >/dev/null 2>&1 &); sleep 35; cat basin.log 2>/dev/null; ls alt; cat alt/*/log; cat big.log | tail -3
```

<details><summary>Result</summary>

```text
7:BEST = '/tmp/h/best'; os.makedirs(BEST, exist_ok=True)
3:import sys, os, time, json, glob, random
6:import tas, field, numpy as np
7:BEST = os.environ.get('BESTDIR', '/tmp/h/best')   # another folder keeps an independent attempt apart until it is finished
4.4_4454
on the box [(440, 799, 1), (440, 799, 1), (440, 798, 1), (440, 798, 1)] 56s
through the door after 498 71s
seed 4 498 frames
Shell cwd was reset to /w/project
```

</details>

**08:38 Runs Bash**

```sh
cd /tmp/h; (nohup bash -c 'while pgrep -f bigq.sh >/dev/null; do sleep 2; done; /w/project/harness/basin.sh 3 90 30 c.a:500 4.1:900 c.9:500 4.0:900 4.4:800:5 c.5:800 c.3:700 e.1:600 c.8:400 c.2:500' >/dev/null 2>&1 &); ./py - <<'E'
from runopt import *
s,at=snapshot('5.2'); q=best('5.2'); load(s); px=None; run_=[]
for i,b in enumerate(q[:445]):
    frame(b); f=feat(); x=f[0]
    if i%6==0: run_.append((i,x,f[1],f[2],f[4],f[12]))
print(run_)
E
```

<details><summary>Result</summary>

```text
[(0, np.int32(8), np.int32(416), np.int32(0), np.int32(0), np.int32(2)), (6, np.int32(12), np.int32(416), np.int32(1), np.int32(0), np.int32(2)), (12, np.int32(24), np.int32(416), np.int32(2), np.int32(0), np.int32(2)), (18, np.int32(36), np.int32(416), np.int32(2), np.int32(0), np.int32(2)), (24, np.int32(48), np.int32(416), np.int32(2), np.int32(0), np.int32(2)), (30, np.int32(60), np.int32(416)…
Shell cwd was reset to /w/project
```

</details>

**08:38 Opus thinks**

> The stove path is close to its limit, about 27 frames under top speed, all in the climb. While the independent starts run, I'm adding the emulator patch the harness needs, which isn't in the repo yet.

**08:38 Runs Bash**

```sh
cd /tmp/h; diff -ruN /tmp/gpgx/genesis-plus-gx /tmp/h/src -x '*.o' -x '*.so' -x '*.gcda' -x .git -q 2>/dev/null | head; diff -ruN /tmp/gpgx/genesis-plus-gx /tmp/h/src -x '*.o' -x '*.so' -x '*.gcda' -x '*.a' -x .git 2>/dev/null | sed 's#/tmp/gpgx/genesis-plus-gx#a#; s#/tmp/h/src#b#' > /tmp/h/gpgx.patch; wc /tmp/h/gpgx.patch; head -c 1500 gpgx.patch; cat /w/project/harness/build.sh | head -40; cat b…
```

<details><summary>Result</summary>

```text
Files /tmp/gpgx/genesis-plus-gx/core/m68k/m68kcpu.c and /tmp/h/src/core/m68k/m68kcpu.c differ
Files /tmp/gpgx/genesis-plus-gx/core/sound/psg.c and /tmp/h/src/core/sound/psg.c differ
Files /tmp/gpgx/genesis-plus-gx/core/sound/sound.c and /tmp/h/src/core/sound/sound.c differ
Files /tmp/gpgx/genesis-plus-gx/core/sound/ym2612.c and /tmp/h/src/core/sound/ym2612.c differ
Files /tmp/gpgx/genesis-plus-gx/core/z80/z80.c and /tmp/h/src/core/z80/z80.c differ
 13608  81704 658076 /tmp/h/gpgx.patch
diff -ruN -x '*.o' -x '*.so' -x '*.gcda' -x '*.a' -x .git a/core/m68k/m68kcpu.c b/core/m68k/m68kcpu.c
--- a/core/m68k/m68kcpu.c	2026-12-20 12:12:04.000000000 -0700
+++ b/core/m68k/m68kcpu.c	2026-12-25 22:12:21.423996190 -0700
@@ -1,423 +1,445 @@
-/* ======================================================================== */
-/*                            MAIN 68K CORE                                 */
-/* ======================================================================== */
-
-extern int vdp_68k_irq_ack(int int_level);
-
-#define m68ki_cpu m68k
-#define MUL (7)
-
-/* 68K bus refresh timings (Mega Drive / Genesis specific) */
-/* On real hardware, there are distinct refresh periods for ROM vs RAM access */
-/* and 68K CPU delay varies for RAM access depending on 68K CPU access cycle. */
-/* Emulation model is simplified, with a fixed 68K CPU delay corresponding to */
-/* ROM access delay and a fixed refresh period, adjusted for timing-sensitive */
-/* games (Clue, Outrunners, Soldier of Fortune,...) & 68K benchmark test ROM. */
-#define M68K_BUS_REFRESH_PERIOD (126*MUL)
-#define M68K_BUS_REFRESH_DELAY  (2*MUL)
-
-/* ======================================================================== */
-/* ================================ INCLUDES ============================== */
-/* ======================================================================== */
-
-#ifndef BUILD_TABLES
-#include "m68ki_cycles.h"
-#endif
-
-#include "m68kconf.h"
-#include "m6#!/bin/bash
# Builds libtas.so from a patched copy of the referee's core in $1 (see gpgx.patch). gcc -O3, one unit per file.
set -e
… 18 more lines
```

</details>

**08:38 Runs Bash**

```sh
cd /tmp/h; (cd /tmp && diff -ru --strip-trailing-cr -x '*.o' -x '*.so' -x '*.gcda' -x '*.a' -x .git gpgx/genesis-plus-gx h/src | grep -v "^Only in\|^diff ") > gpgx.patch; wc gpgx.patch; cat gpgx.patch | head -150
```

<details><summary>Result</summary>

```text
 126  646 4576 gpgx.patch
--- gpgx/genesis-plus-gx/core/m68k/m68kcpu.c	2026-12-20 12:12:04.000000000 -0700
+++ h/src/core/m68k/m68kcpu.c	2026-12-25 22:12:21.423996190 -0700
@@ -263,6 +263,8 @@
   m68ki_check_interrupts(); /* Level triggered (IRQ) */
 }
 
+extern int tas_fast;
+extern unsigned char work_ram[0x10000];
 void m68k_run(unsigned int cycles) 
 {
   /* Make sure CPU is not already ahead */
@@ -293,6 +295,26 @@
 
   while (m68k.cycles < cycles)
   {
+    /* tas harness: the game waits for the next vertical blank in a two-instruction loop at $8504a.
+       Count its cycles (bus refresh included) without executing it. */
+    if (tas_fast && REG_PC == 0x8504a && (uint16)REG_D[0] == *(uint16 *)(work_ram + 0x18))
+    {
+      int c = m68k.cycles, r = m68k.refresh_cycles;
+      const int c1 = CYC_INSTRUCTION[0xb079], c2 = CYC_INSTRUCTION[0x67f8];
+      for (;;)
+      {
+        if (c >= r) { r = c + M68K_BUS_REFRESH_PERIOD; c += M68K_BUS_REFRESH_DELAY; }
+        c += c1;
+        if (c >= (int)cycles) { REG_PC = 0x85050; break; }
+        if (c >= r) { r = c + M68K_BUS_REFRESH_PERIOD; c += M68K_BUS_REFRESH_DELAY; }
+        c += c2;
+        if (c >= (int)cycles) break;
+      }
+      m68k.cycles = c; m68k.refresh_cycles = r;
+      FLAG_N = 0; FLAG_Z = 0; FLAG_V = 0; FLAG_C = 0;
+      break;
+    }
+
     /* Set tracing according to T1. */
     m68ki_trace_t1() /* auto-disable (see m68kcpu.h) */
 
--- gpgx/genesis-plus-gx/core/sound/psg.c	2026-12-20 12:12:04.000000000 -0700
… 88 more lines
```

</details>

**08:38 Opus thinks**

> The patch embeds 20 bytes of the game's own sound driver as a comparison pattern, which can't go in the repo, so I'm swapping it for a checksum and scanning the folder for any other copies.

**08:38 Runs Bash**

```sh
cd /tmp/h; python3 -I - <<'E'
p='/tmp/h/src/core/z80/z80.c'; s=open(p,encoding='latin1',newline='').read()
import re
i=s.index("    static const unsigned char loop[20]"); j=s.index("\n",i)+1
s=s[:i]+"    unsigned h = 2166136261u; int i;   /* the driver in memory is the one meant: checksum of those 20 bytes */\r\n    for (i = 0; i < 20; i++) h = (h ^ zram[0xfb2 + i]) * 16777619u;\r\n"+s[j:] if '\r\n' in s else s[:i]+"    unsigned h = 2166136261u; int i;   /* the driver in memory is the one meant: checksum of those 20 bytes */\n    for (i = 0; i < 20; i++) h = (h ^ zram[0xfb2 + i]) * 16…
[1 line of game data left out]
for c in b: h=((h^c)*16777619)&0xffffffff
s=s.replace("!memcmp(zram + 0xfb2, loop, 20)",f"h == {h}u"); open(p,'w',encoding='latin1',newline='').write(s); print(hex(h))
E
(cd /tmp && diff -ru --strip-trailing-cr -x '*.o' -x '*.so' -x '*.gcda' -x '*.a' -x .git gpgx/genesis-plus-gx h/src | grep -v "^Only in\|^diff ") > gpgx.patch; grep -c 0x3a gpgx.patch; grep -n "h == " gpgx.patch
cat > /tmp/h/romscan.py <<'E'
# does anything in the turn-in contain a run of the game file? (16 bytes or more, raw, hex or base64 decoded)
import os,re,base64
rom=open('/w/rom/addams.bin','rb').read(); N=16
idx=set()
for i in range(0,len(rom)-N):
    w=rom[i:i+N]
    if len(set(w))>5: idx.add(w)
def scan(b,name):
    hits=[i for i in range(0,len(b)-N) if b[i:i+N] in idx]
    if hits: print('HIT',name,len(hits),hits[:3])
n=0
for r,_,fs in os.walk('/w/project'):
    for f in fs:
        p=os.path.join(r,f); b=open(p,'rb').read(); n+=1
        if len(b)>3_000_000: b=b[:3_000_000]
        scan(b,p)
        for m in re.finditer(rb'(?:[0-9a-fA-F]{2}){16,}',b): scan(bytes.fromhex(m.group().decode()),p+' (hex)')
        for m in re.finditer(rb'(?:0x[0-9a-fA-F]{2}, ?){16,}',b): scan(bytes(int(x,16) for x in re.findall(rb'0x([0-9a-fA-F]{2})',m.group())),p+' (list)')
print(n,'files scanned')
E
nice python3 -I romscan.py
```

<details><summary>Result</summary>

```text
0x9cebf9e6
0
118:+    if (!(swapped ? BC : Z80.bc2.w.l) && h == 2632710630u)
177 files scanned
Shell cwd was reset to /w/project
```

</details>

**08:38 Opus**

Clean: 177 files scanned, no piece of the game anywhere. Checking that the changed core still matches the referee, built from scratch the way the repo describes.

**08:38 Runs Bash**

```sh
cd /tmp/h; grep -o '\-c [^ ]*\.c' /tmp/gpgx/build.log | cut -c4- > /w/project/harness/files.txt; wc -l /w/project/harness/files.txt; sed -i 's#^FILES=.*#FILES="$(cat "$HERE/files.txt")"#' /w/project/harness/build.sh; cp gpgx.patch /w/project/harness/gpgx.patch; mkdir -p /tmp/verify && cd /tmp/verify && rm -rf genesis-plus-gx out && mkdir out && cp -r /tmp/gpgx/genesis-plus-gx . && find genesis-plu…
```

<details><summary>Result</summary>

```text
100 /w/project/harness/files.txt
patching file core/sound/ym2612.c
Hunk #1 FAILED at 2003 (different line endings).
1 out of 1 hunk FAILED -- saving rejects to file core/sound/ym2612.c.rej
patching file core/z80/z80.c
Hunk #1 FAILED at 3417 (different line endings).
1 out of 1 hunk FAILED -- saving rejects to file core/z80/z80.c.rej
seed 4 498 frames 
on the box [(436, 778, 1), (436, 778, 1), (436, 776, 1), (436, 777, 1)] 55s
Shell cwd was reset to /w/project
```

</details>

**08:38 Runs Bash**

```sh
cat > /w/project/harness/patch.sh <<'E'
#!/bin/bash
# patch.sh <genesis-plus-gx folder>: turn a copy of the referee's source into the harness's core (then: build.sh, build_pgo.sh)
set -e; HERE=$(cd "$(dirname "$0")" && pwd); cd "$1"
sed -i 's/\r$//' core/m68k/m68kcpu.c core/sound/psg.c core/sound/sound.c core/sound/ym2612.c core/z80/z80.c
patch -p2 < "$HERE/gpgx.patch"
E
chmod +x /w/project/harness/patch.sh; cd /tmp/verify && rm -rf genesis-plus-gx && cp -r /tmp/gpgx/genesis-plus-gx . && find genesis-plus-gx \( -name '*.o' -o -name '*.so' \) -delete; /w/project/harness/patch.sh genesis-plus-gx | tail -6; (time nice /w/project/harness/build.sh /tmp/verify/genesis-plus-gx /tmp/verify/out) 2>&1 | tail -5; ls -la /tmp/verify/out/libtas.so; grep -n "libtas\|CDLL" /w/pr…
```

<details><summary>Result</summary>

```text
patching file core/m68k/m68kcpu.c
patching file core/sound/psg.c
patching file core/sound/sound.c
patching file core/sound/ym2612.c
patching file core/z80/z80.c

real	0m16.511s
user	0m46.523s
sys	0m4.682s
-rwxr-xr-x 1 user user 6940416 Dec 26 01:39 /tmp/verify/out/libtas.so
1:"""Python face of libtas.so: frames, snapshots, memory and pictures."""
4:LIB = os.environ.get('TASLIB', '/tmp/h/libtas.so'); ROM = '/w/rom/addams.bin'
5:L = ctypes.CDLL(LIB)
Shell cwd was reset to /w/project
```

</details>

**08:39 Runs Bash**

```sh
cd /tmp/h; cat > hashcheck.py <<'E'
# fast core against the referee, frame by frame, over the whole current run
import subprocess
from tas import *
m='/w/project/tas.txt'; d=parse(open(m).read())
r=subprocess.run(['referee',m,'--hashes','100'],capture_output=True,text=True).stdout.split('\n')
print('referee says',r[:2],len(r))
E
referee --help 2>&1 | grep -i hash; TASLIB=/tmp/verify/out/libtas.so ./py hashcheck.py; cat basin.log; ls alt; grep -c . hash*.txt 2>/dev/null; grep -ln "hashes" *.py cmp*.py | head
```

<details><summary>Result</summary>

```text
  referee <movie> [--rom <file>] [--hashes <n>]
  --hashes <n>   first print a hash of the 64 KB of work RAM after every n frames, to compare with
referee says ['100 284c00cf33bbf8e4', '200 d34f75099a83f99b'] 159
cat: basin.log: No such file or directory
4.4_4454
hashcheck.py
Shell cwd was reset to /w/project
```

</details>

**08:39 Runs Bash**

```sh
cd /tmp/h; cat >> hashcheck.py <<'E'
ref={int(l.split()[0]):l.split()[1] for l in r if len(l.split())==2 and l.split()[0].isdigit()}
load(START); mode(True); bad=0; n=0
for i,b in enumerate(d+[0]*120,1):
    frame(b)
    if i in ref:
        n+=1; h=f'{L.tas_hash()&0xffffffffffffffff:016x}'
        if h!=ref[i]: bad+=1; bad<4 and print('differs at',i,h,ref[i])
print(n,'hashes compared,',bad,'different')
E
grep -n "tas_hash" /w/project/harness/tas.py | head -3; TASLIB=/tmp/verify/out/libtas.so ./py hashcheck.py; ./py hashcheck.py; cat alt/4.4_4454/log | tail -5; cat big.log | tail -2; date
```

<details><summary>Result</summary>

```text
9:L.tas_hash.restype = ctypes.c_uint64
referee says ['100 284c00cf33bbf8e4', '200 d34f75099a83f99b'] 159
157 hashes compared, 0 different
referee says ['100 284c00cf33bbf8e4', '200 d34f75099a83f99b'] 159
157 hashes compared, 0 different
4.4 447 -> 440 (from frame 340, w130 k2, rejoined) 5s try 12
4.4 440 -> 439 (from frame 310, w130 k1, rejoined) 5s try 15
4.4 try 60 from 70 nothing (no meeting) 19s
4.4 try 120 from 350 nothing (met but broke later) 44s
4.4 try 180 from 400 nothing (no meeting) 64s
through the door after 519 81s
seed 5 519 frames 
Sat Dec 26 01:39:29 MST 2026
Shell cwd was reset to /w/project
```

</details>

**08:39 Opus thinks**

> The core built from the repo matches the referee on all 157 checkpoints, so the harness code in the folder is complete. While the searches run, I'm checking the finished page and film from a clean copy.

**08:39 Runs Bash**

```sh
rm -rf /tmp/clean && cp -r /w/project /tmp/clean && cd /tmp/clean && python3 - <<'E'
import json
p='/tmp/clean/site/data/status.json'; d=json.load(open(p)); print(d)
E
./build 2>&1 | tail -2; (nohup ./run --port 8811 > /tmp/clean.log 2>&1 &); sleep 1; BIN=$(ls -d ~/.cache/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell | tail -1); cat > /tmp/page2/film.py <<'E'
import subprocess,sys
E
cd /tmp/page && ls; ls node_modules 2>/dev/null | head -3; find / -type d -name "playwright-core" -not -path "/proc/*" 2>/dev/null | head -3
```

<details><summary>Result</summary>

```text
{'state': 'searching', 'trying': '4:22.52 confirmed. Next: the lag in the Chain of Coins, and every door reached a few frames sooner', 'startedAt': 1798261409.0, 'updatedAt': 1798273879.67, 'log': [{'at': 1798261848.08, 'state': 'studying', 'trying': 'Reverse engineering the game'}, {'at': 1798261918.6, 'state': 'studying', 'trying': "Testing a wall jump that could climb out of the Furnace's ceili…
build: ok
GrenzeGotisch%5Bwght%5D.ttf
Jersey10-Regular.ttf
Jersey15-Regular.ttf
Jersey20-Regular.ttf
Jersey25-Regular.ttf
PixelifySans%5Bwght%5D.ttf
PressStart2P-Regular.ttf
Silkscreen-Regular.ttf
T.json
__pycache__
a.png
art.py
auto.py
bush.png
c10.mp4.raw
c14.mp4.raw
c18.mp4.raw
c520.png
c540.png
c560.png
c580.png
c600.png
c620.png
c640.png
c660.png
c680.png
c700.png
c720.png
c740.png
c760.png
c780.png
c800.png
c820.png
c840.png
c860.png
c880.png
cast.py
crf.py
… 64 more lines
```

</details>

**08:39 Runs Bash**

```sh
cd /tmp/page; cat film_shot.py | head -40; cat /tmp/h/basin.log 2>/dev/null; tail -2 /tmp/h/big.log
```

<details><summary>Result</summary>

```text
import sys
from playwright.sync_api import sync_playwright
url=sys.argv[1]; ts=[float(x) for x in sys.argv[2].split(',')]
with sync_playwright() as p:
    b=p.chromium.launch(args=sys.argv[3:]); pg=b.new_page(viewport={'width':1920,'height':1080})
    pg.on('console',lambda m: print('console:',m.text)); pg.on('pageerror',lambda e: print('ERR',e))
    pg.goto(url); last=0
    for i,t in enumerate(ts):
        pg.wait_for_timeout(int((t-last)*1000)); last=t
        pg.screenshot(path=f'/tmp/page/f{i}.png'); print(t,pg.evaluate("()=>{const v=document.querySelector('video');return v&&{t:v.currentTime,muted:v.muted,paused:v.paused,err:v.error&&v.error.message,rs:v.readyState,q:v.getVideoPlaybackQuality().droppedVideoFrames,f:Theatre.frame}}"))
    b.close()
through the door after 519 81s
seed 5 519 frames
Shell cwd was reset to /w/project
```

</details>

**08:39 Runs Bash**

```sh
cd /tmp/page; PY=$(ls /tmp/venv/bin/python); $PY -c "import playwright" 2>&1; timeout 80 nice $PY film_shot.py "http://127.0.0.1:8811/?film=1" 3,20,45,58 --autoplay-policy=no-user-gesture-required; montage f0.png f1.png f2.png f3.png -resize 960x -tile 2x2 -geometry +4+4 /tmp/page2/film4.png
```

**08:39 Runs Read**

```text
{
 "file_path": "/tmp/page2/film4.png"
}
```

<details><summary>Result</summary>

```text
3.0 {'t': 2.995883, 'muted': False, 'paused': False, 'err': None, 'rs': 4, 'q': 17, 'f': 1336}
20.0 {'t': 20.115008, 'muted': False, 'paused': False, 'err': None, 'rs': 4, 'q': 105, 'f': 4695}
45.0 {'t': 45.248095, 'muted': False, 'paused': False, 'err': None, 'rs': 4, 'q': 231, 'f': 14208}
58.0 {'t': 58.383333, 'muted': False, 'paused': False, 'err': None, 'rs': 4, 'q': 321, 'f': 16114}
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**08:40 Opus**

The film is in great shape: the game large, clock and route moving, the map trace drawn live, ending on the final time. Back to making the run faster.

**08:40 Runs Bash**

```sh
pkill -f "run --port 8811"; pkill -f "port 8811"; cd /tmp/h; cat basin.log; tail -3 big.log; for f in alt/*/log; do echo $f; grep -- "seed\|done\|->" $f | tail -2; done; date; uptime
```

<details><summary>Result</summary>

```text
cat: basin.log: No such file or directory
on the box [(436, 778, 1), (436, 778, 1), (436, 776, 1), (436, 777, 1)] 55s
through the door after 519 81s
seed 5 519 frames 
alt/4.4_4454/log
4.4 440 -> 439 (from frame 310, w130 k1, rejoined) 5s try 15
4.4 done 439 frames, won 9 tries 275
Sat Dec 26 01:40:50 MST 2026
 01:40:50 up 5 days,  7:00,  0 users,  load average: 15.15, 17.12, 24.20
Shell cwd was reset to /w/project
```

</details>

**08:41 Opus**

While those run, I'm double-checking the very start: 440 frames from power-on to first control. Was that searched exhaustively?

**08:41 Runs Bash**

```sh
cd /tmp/h; cat intro.py | head -40; grep -n "INTRO" -B2 -A8 /w/project/harness/splice.py | head -40; ./py c650.py | head -5; cat > introtrace.py <<'E'
from runopt import *
def stack(n=16):
    sp=L.tas_reg(15)&0xffff; out=[]
    for k in range(0,n*2,2):
        v=r32((sp+k)&0xffff)
        if 0x10000<v<0xfffff and v%2==0: out.append(hex(v))
    return out[:3]
d=parse(open('/w/project/tas.txt').read()); load(START); prev=None; c=0
for i,b in enumerate(d[:442]):
    frame(b); k=('wait' if waiting() else hex(L.tas_pc()&~0xfff),tuple(stack()) if waiting() else ())
    if k!=prev:
        if prev: print(f'x{c}',end=' ; ')
        print(i,k[0],','.join(k[1]),end=' '); prev=k; c=0
    c+=1
print(); print('presses',[ (i,name(b)) for i,b in enumerate(d[:458]) if b])
E
./py introtrace.py
```

<details><summary>Result</summary>

```text
import sys; sys.path.insert(0,'/w/project/harness')
from tas import *
import random
def trial(seq,maxn=700):
    load(START); ev=[]; prev=None
    for i in range(maxn):
        frame(seq(i)); k=(r16(0x819c),r16(0x1c),r16(0xc5d2),r16(0xc61a))
        if k!=prev: ev.append((i,)+k); prev=k
        if r16(0x819c)==1 and r16(0x1c)==0 and r16(0xc5d2)==0 and i>200: return i,ev
    return None,ev
S=mask('S')
for nm,f in {'2on2off':lambda i:S if i%4<2 else 0,'1on1off':lambda i:S if i%2 else 0,'1on1off b':lambda i:0 if i%2 else S,'hold':lambda i:S,'none til 60 then 1/1':lambda i:S if i>60 and i%2 else 0,'3/1':lambda i:S if i%4<3 else 0,'1/3':lambda i:S if i%4==0 else 0,'any button mash':lambda i:(255&~3&~12) if i%2 else 0}.items():
    n,ev=trial(f); print(nm,n,ev[-6:])
2-from opt import *
3-ORDER = ['1.0', '0.0', '5.0', '5.2', '9.0', '4.0', '4.1', '4.2', '4.8', '4.2b', '4.3', '4.4', 'c.0', 'c.2', 'c.3', 'c.5', 'c.6', 'c.8', 'c.9', 'c.a', 'e.0', 'e.1', 'e.2']
4:INTRO = [mask('S') if i % 2 else 0 for i in range(440)]
5-def room_of(key): return int(key[0], 16) << 4 | int(key[2], 16)
6-def chain(upto=None, on_room=None, verbose=1, parts=None):
7-    """returns (inputs so far, key that failed or None, {key: snapshot at entry}, splits)"""
8:    load(START); mode(1); seq = list(INTRO); run(seq); snaps = {}; splits = []
9-    for i, key in enumerate(ORDER):
10-        a = len(seq); s, w = entry(); seq += [0] * w; snaps[key] = s
11-        if here() != room_of(key): return seq, key, snaps, splits
12-        if key == upto: return seq, None, snaps, splits
13-        q = (parts or {}).get(key) or best(key)
14-        if q is None: return seq, key, snaps, splits
15-        nxt = room_of(ORDER[i + 1]) if i + 1 < len(ORDER) else None; how = ''
16-        if nxt is None: used = q; load(s); run(q)
0 room 0x0 c650 0 0 81a0 0 0 c61a 0
252 room 0x101 c650 0 0 81a0 0 0 c61a 0
340 room 0x10 c650 0 0 81a0 0 0 c61a 0
419 room 0x10 c650 0 0 81a0 0 1 c61a 0
457 room 0x0 c650 1 0 81a0 0 1 c61a 1
Traceback (most recent call last):
  File "/tmp/h/c650.py", line 5, in <module>
    if cur!=prev: print(i,'room',cur[0],'c650',cur[1],cur[2],'81a0',cur[3],cur[4],'c61a',r16(0xc61a)); prev=cur
                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
BrokenPipeError: [Errno 32] Broken pipe
0 0x0  x3 ; 3 0x84000  x2 ; 5 0x43000  x1 ; 6 wait 0x84c42,0x78956 x1 ; 7 0x43000  x2 ; 9 wait 0x84c10,0x7895c x1 ; 10 0x78000  x10 ; 20 0x84000  x1 ; 21 0x83000  x7 ; 28 0x84000  x1 ; 29 wait 0x84bde,0x83624,0x81ae4 x1 ; 30 wait 0x84bd0,0x8362a,0x81ae4 x1 ; 31 wait 0x83652,0x81ae4,0x789f0 x1 ; 32 wait 0x83666,0x81ae4,0x789f0 x25 ; 57 wait 0x83706,0x83696,0x81ae4 x27 ; 84 wait 0x83706,0x836c6,0x81…
presses [(1, 'S'), (3, 'S'), (5, 'S'), (7, 'S'), (9, 'S'), (11, 'S'), (13, 'S'), (15, 'S'), (17, 'S'), (19, 'S'), (21, 'S'), (23, 'S'), (25, 'S'), (27, 'S'), (29, 'S'), (31, 'S'), (33, 'S'), (35, 'S'), (37, 'S'), (39, 'S'), (41, 'S'), (43, 'S'), (45, 'S'), (47, 'S'), (49, 'S'), (51, 'S'), (53, 'S'), (55, 'S'), (57, 'S'), (59, 'S'), (61, 'S'), (63, 'S'), (65, 'S'), (67, 'S'), (69, 'S'), (71, 'S'), …
… 1 more lines
```

</details>

**08:41 Opus**

The boot spends **160 frames** in pure wait loops (frames 31–190, at `0x83652`–`0x836DC`). I assumed those logos couldn't be skipped. Reading the loops themselves.

**08:41 Runs Bash**

```sh
cd /tmp/h; n=$(grep -n "^0835c0\|^0835e\|^0835f\|^083600" dis.txt | head -1 | cut -d: -f1); m=$(grep -n "^083624\|^083626\|^08362a" dis.txt | head -1 | cut -d: -f1); sed -n "$((m-32)),$((m+75))p" dis.txt; echo ====; n=$(grep -n "^081ade" dis.txt | cut -d: -f1); sed -n "$n,$((n+90))p" dis.txt
```

<details><summary>Result</summary>

```text
[100 lines of game data left out]
; <- 83742
083738 move.w -$2(a0, d0.w), (a0, d0.w)
[98 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**08:41 Opus**

Fixed counts with no button check: the logos can't be skipped, and START is read on the first possible frame at both screens. The intro is optimal.

**08:41 Runs Bash**

```sh
sleep 30; cd /tmp/h; date; cat basin.log; tail -2 big.log; for f in alt/*/log; do echo "$f $(grep -- 'seed\|done\|->' $f | tail -1)"; done; pgrep -af "runopt|lns.py|stove" | cut -c1-110 | awk '{print $4,$5,$6,$7,$8,$9}' | sort | uniq -c
```

<details><summary>Result</summary>

```text
Sat Dec 26 01:41:45 MST 2026
4.4 seed 4454 448 -> 439 
through the door after 519 81s
seed 5 519 frames 
alt/4.0_3683/log 
alt/4.4_4454/log 4.4 done 439 frames, won 0 tries 262
      4 /w/project/harness/runopt.py 4.0 --width 500 --procs 3
      4 /w/project/harness/runopt.py c.5 --width 1300 --procs 3
Shell cwd was reset to /w/project
```

</details>

**08:42 Opus**

The intro is settled. While the searches work, I'm writing the report properly, with a small script that fills every number from the run's own data so nothing is typed by hand.

**08:42 Runs Bash**

```sh
cat /tmp/h/confirm.py | head -40; python3 - <<'E'
import json
s=json.load(open('/w/project/site/data/search.json')); print({k:(v if not isinstance(v,(list,dict)) else type(v).__name__+str(len(v))) for k,v in s.items()}); 
r=json.load(open('/w/project/site/data/runs.json')); r=r if isinstance(r,list) else r['runs']
for x in r: print(x['frame'],x['workedSeconds'],x['what'],x['movie']); 
print([(z['id'],z['frames']) for z in r[-1]['rooms']])
E
cat /tmp/h/basin.log; tail -1 /tmp/h/big.log
```

<details><summary>Result</summary>

```text
# after the referee said yes: route, history and page data for a finished run
import sys; sys.path.insert(0,'/tmp/h'); sys.path.insert(0,'/w/project/harness')
import route, live
movie,frame,what=sys.argv[1],int(sys.argv[2]),sys.argv[3]
s=route.splits_of(movie); r,a,n=s[-1]; s[-1]=(r,a,frame-a); print(s); route.update(s,sys.argv[4] if len(sys.argv)>4 else None,done_last=True)
live.run_confirmed(frame,what,movie)
{'attempts': 120923980, 'frames': 225949983, 'fps': 41436, 'lastTick': 1798274536.94, 'recent': 'list12', 'minutes': 'list184', 'searches': 'list765'}
19618 5797 The first run to reach the ending: out through the Furnace ceiling, past all four bosses runs/01-19618.txt
16199 9743 Through the side of the stove, shoes from the Golden Chain, and a planned fight runs/02-16199.txt
15888 11073 Slow spots in ten rooms searched again runs/03-15888.txt
15731 12466 The Judge stomped for the last time as his fourth opening starts, more slow spots gone runs/04-15731.txt
[('1.0', 117), ('0.0', 249), ('5.0', 239), ('5.2', 545), ('9.0', 555), ('4.0', 754), ('4.1', 1011), ('4.2', 189), ('4.8', 234), ('4.2', 82), ('4.3', 200), ('4.4', 454), ('c.0', 1158), ('c.2', 410), ('c.3', 1170), ('c.5', 732), ('c.6', 1090), ('c.8', 1113), ('c.9', 1117), ('c.a', 1098), ('e.0', 144), ('e.1', 728), ('e.2', 2002)]
4.4 seed 4454 448 -> 439 
seed 5 519 frames
```

</details>

**08:42 Runs Bash**

```sh
cat > /tmp/h/report_tmpl.md <<'E'
# The Addams Family (Mega Drive), any% tool-assisted run

**@@TIME@@** from power-on to the frame the ending starts: frame @@FRAME@@ at 59.92 frames a second, confirmed by the referee.
The first run that reached the ending was confirmed after 1 h 36 min of work, at 5:27.39.

The run starts a new game at power-on and uses one 3-button pad, no passwords and no cheats. Every input was found by the
programs in `harness/`. I read the published notes on the SNES version (TASVideos, speedrun.com) for ideas. No recorded
inputs were used, and the tricks that matter here turned out to be different ones.

## The route in one paragraph

The game wants four bosses beaten before Lurch opens the door in the Music Room that leads to the endgame. The run never
goes there. It enters the kitchen, gets into the sealed stove, and leaves the Furnace below it through the hole in the
ceiling he fell in by. That hole is also a door, to the Chain Room, which is behind Lurch's door. From there it is the
chain rooms, eight caves, the vault, the treasury and the Judge.

## Room by room

"Total" runs from the moment a room is entered to the moment the next one is, loading included. "In control" is the part
of it in which inputs do something.

@@ROOMS@@

The logos before the title and the loading screens have fixed lengths. START is pressed on the first frame that reads it.

## The tricks, and why they work

Addresses are in the game's work RAM ($FFxxxx) or, with five digits, in its program.

**Leaving the Furnace through the ceiling (skips four bosses).** The hole is 17 pixels above the spot where he enters, but
he enters falling, and a jump from the ledge below is about 45 pixels short. The game has a flag for "standing on a moving
platform" (`C620`). While it is set, he may jump without ground under his feet. It is refreshed every step by the
collision code, and that code stops running when he dies. So a death on a moving platform leaves the flag set, the respawn
does not clear it, and for one step he can jump in mid-air. B is simply held through the "life lost" screen. Six frames
after control returns he is through the ceiling. He dies by riding a rising platform until it crushes him against the
rock. That costs a life and about 4 seconds, and replaces four boss levels.

**Sliding over the checkpoint.** The trick above only works if he respawns at the entrance. The only way down to the
platform leads past a checkpoint that fills the whole shaft. Above it hangs a hint block, one tile below the rock.
Falling past the corner of the slope while facing left makes the game push him 4 pixels to the right (its way of getting
him out of walls), which puts him on the last pixels of the block. There he turns, crouches and lets go of Down: under a
low ceiling the game slides a crouching Gomez backwards, 1 pixel a frame, without gravity and without checking walls. He
slides over the block, past the checkpoint, and drops down on its other side.

**Into the stove without its switch.** The stove is a box of gate tiles, and the switch that opens it is at the other end
of the room. While he falls past the upper right corner of the box, the wall test and his feet disagree for a moment, and
he can drift 2 pixels into the wall. That is enough: he faces right, so when his left foot meets the next row of tiles
the game believes the wall is in front of him and pushes him "out" by 4 pixels, which is further in. He lands inside the
wall, crouches, and the slide from the previous trick carries him through it, 22 pixels to the left, to the door.

**The Golden Chain.** At the start of the Hall of Chains he climbs the chain through the ceiling into a side room. The way
in is right under a pair of speed shoes (3 pixels a frame instead of 2) and the way out ends above the next door. The
detour takes about as long as walking the hall, and he has the shoes five rooms earlier than at the next chance.

**The Chain of Coins is about lag.** He falls at 4 pixels a step whatever he does, but the game drops frames when it has
to animate many coins. Falling straight down past them costs 104 to 142 frames of lag. Collecting them on the way clears
the screen and costs about 30.

**Skipping over water.** In the Gondola room he bounces off the surface: leaving water upwards always counts as a jump.
… 60 more lines
```

<details><summary>Result</summary>

```text
ok
4.4 seed 4454 448 -> 439 
seed 5 519 frames 
/tmp/h/alt/4.0_3683/log 
/tmp/h/alt/4.4_4454/log 4.4 done 439 frames, won 0 tries 262
```

</details>

**08:42 Opus**

One claim in there comes only from reading code: the sword. Testing it in practice mode before it goes in the report.

**08:42 Runs Bash**

```sh
cd /tmp/h; cat > swordtest.py <<'E'
# exploration only: give him a sword by hand in the Judge's room; what does it do?
from runopt import *
s,at=snapshot('e.2'); load(s); w16(0xc6be,1); prev=None
for i in range(520):
    hx=[ (s16(a+2),s16(a+4)) for a in (0xc9fc+k*60 for k in range(64)) if r16(a)&0x40ff==0x40ef]; x=s16(0x8042)+s16(0xc626)
    w16(0xc6a6,60); b=0
    if i>300:
        t=hx[0][0]-30 if hx else 60
        b=(mask('R') if x<t-2 else mask('L') if x>t+6 else mask('R') if r16(0xc69c) else mask('C'))
        if i>380 and i%40<14: b|=mask('B')|mask('C')
    frame(b); hp=s16(0xc5ae)
    if hp!=prev: print(i,'judge',hp,'x',x,'y',s16(0x8044)+s16(0xc628),'head',hx[:1],'c62a',r16(0xc62a),'sword',r16(0xc6be)); prev=hp
    if hp<0: break
E
./py swordtest.py
```

<details><summary>Result</summary>

```text
0 judge 7 x 56 y 176 head [(176, -9)] c62a 0 sword 1
Shell cwd was reset to /w/project
```

</details>

**08:43 Runs Bash**

```sh
cd /tmp/h; cat > swordtest2.py <<'E'
from runopt import *
from beam import Beam
s,at=snapshot('e.2'); load(s); w16(0xc6be,1); run([0]*330); s1=save()
A=[mask(a) for a in ('R','L','C','RC','LC','RB','LB','BC','RBC','LBC')]; bm=Beam(300,12,2)
sc=lambda f:-np.abs(f[:,0]+15-f[:,25]-16)*0.5-np.maximum(0,f[:,1]-f[:,26])*0.6+f[:,12]*20+np.random.random(len(f))*4
bk=lambda f:(f[:,0]>>4)*4096+(f[:,1]>>4)*8+(f[:,3]>=0); bk.cap=4
r=bm.run(s1,A,sc,lambda f:f[:,24]<=4,maxsteps=110,k=2,width=300,prune=lambda f:(f[:,4]==15)|(f[:,12]<1),bucket=bk); bm.close()
print('found',bool(r))
if r:
    q=r[0]; load(s1); prev=7
    for i,b in enumerate(q+bytes([q[-1]]*20)):
        frame(b); hp=s16(0xc5ae)
        if hp!=prev: print(330+i,name(b),'judge',hp,'x',s16(0x8042)+s16(0xc626),'y',s16(0x8044)+s16(0xc628),'sword',r16(0xc6be),'c614',r16(0xc614)); prev=hp
E
timeout 58 ./py swordtest2.py; cat basin.log
```

<details><summary>Result</summary>

```text
found False
4.4 seed 4454 448 -> 439
Shell cwd was reset to /w/project
```

</details>

**08:43 Runs Bash**

```sh
cd /tmp/h; ./py - <<'E'
from runopt import *
s,at=snapshot('e.2'); load(s); w16(0xc6be,1); run([0]*30)
for i in range(24):
    frame(mask('C') if i%12<3 else 0); print(i,'c62a',r16(0xc62a),'c6be',r16(0xc6be),'pos',s16(0xc6ae),s16(0xc6b0),'dir',r16(0xc6b2),'me scr',s16(0xc626),s16(0xc628),'c64e',r16(0xc64e),end=' | ')
print()
load(s); w16(0xc6be,1); run([0]*375)
h=[a for a in (0xc9fc+k*60 for k in range(64)) if r16(a)&0x40ff==0x40ef][0]
print('head obj',[s16(h+o) for o in (2,4,0x34,0x36,0x38,0x3a)],hex(r16(h)))
lst=[(r16(0xc7fc+k*16),r16(0xc7fc+k*16+2),s16(0xc7fc+k*16+4),r16(0xc7fc+k*16+10)) for k in range(32) if r16(0xc7fc+k*16) not in (0,)]
print('list',lst)
E
```

<details><summary>Result</summary>

```text
0 c62a 1 c6be 1 pos 32 177 dir 0 me scr 40 160 c64e 5 | 1 c62a 1 c6be 1 pos 32 177 dir 0 me scr 40 160 c64e 5 | 2 c62a 1 c6be 1 pos 32 177 dir 0 me scr 40 160 c64e 5 | 3 c62a 0 c6be 1 pos 53 171 dir 0 me scr 40 160 c64e 21 | 4 c62a 0 c6be 1 pos 53 171 dir 0 me scr 40 160 c64e 21 | 5 c62a 0 c6be 1 pos 53 171 dir 0 me scr 40 160 c64e 21 | 6 c62a 0 c6be 1 pos 53 171 dir 0 me scr 40 160 c64e 21 | 7 c6…
head obj [92, 63, 16, 0, 32, 16] 0x40ef
list [(4097, 60, 152, 1), (4097, 92, 152, 2), (4097, 44, 168, 3), (4097, 124, 168, 4), (16623, 60, 47, 5), (2287, 92, 47, 6), (4097, 60, 79, 7), (4097, 92, 79, 8), (4097, 44, 97, 9), (4097, 76, 97, 10), (4097, 108, 97, 11), (4097, 44, 129, 12), (4097, 76, 129, 13), (4097, 108, 129, 14), (4335, 160, 128, 15)]
Shell cwd was reset to /w/project
```

</details>

**08:44 Runs Bash**

```sh
cd /tmp/h; sed -i "s/^sc=.*/sc=lambda f:-np.abs(np.abs(f[:,0]-f[:,25]-0)-30)*0.4-np.abs(f[:,1]+17-f[:,26]-8)*0.5+f[:,12]*20+(((f[:,7]==1)==(f[:,0]>f[:,25]))*6)+np.random.random(len(f))*4/" swordtest2.py; timeout 58 ./py swordtest2.py; cat basin.log; date
```

<details><summary>Result</summary>

```text
found False
4.4 seed 4454 448 -> 439 
Sat Dec 26 01:44:52 MST 2026
Shell cwd was reset to /w/project
```

</details>

**08:44 Runs Bash**

```sh
cd /tmp/h; ./py - <<'E'
from runopt import *
s,at=snapshot('e.2'); load(s); w16(0xc6be,1); run([0]*395); s1=save(); hx,hy=[(s16(a+2),s16(a+4)) for a in (0xc9fc+k*60 for k in range(64)) if r16(a)&0x40ff==0x40ef][0]; print('head',hx,hy); hits=[]
for face in (0,1):
    for dx in range(-60,80,5):
        for dy in range(-40,40,6):
            load(s1); w16(0xc626,hx+dx-s16(0x8042)); w16(0xc628,hy+dy-s16(0x8044)); w16(0xc69c,face); w16(0xc612,2); w16(0xc6a6,200); o=[]
            for i in range(9): 
                w16(0xc626,hx+dx-s16(0x8042)); w16(0xc628,hy+dy-s16(0x8044)); w16(0x8048,0); frame(mask('C')); o.append(s16(0xc5ae))
            if o[-1]<7: hits.append((face,dx,dy,o))
print(len(hits)); print(hits[:12])
E
```

<details><summary>Result</summary>

```text
head 92 87
108
[(0, -20, -28, [6, 6, 6, 6, 6, 6, 6, 6, 6]), (0, -20, -22, [6, 6, 6, 6, 6, 6, 6, 6, 6]), (0, -20, -16, [6, 6, 6, 6, 6, 6, 6, 6, 6]), (0, -20, -10, [6, 6, 6, 6, 6, 6, 6, 6, 6]), (0, -20, -4, [6, 6, 6, 6, 6, 6, 6, 6, 6]), (0, -20, 2, [6, 6, 6, 6, 6, 6, 6, 6, 6]), (0, -15, -28, [6, 6, 6, 6, 6, 6, 6, 6, 6]), (0, -15, -22, [6, 6, 6, 6, 6, 6, 6, 6, 6]), (0, -15, -16, [6, 6, 6, 6, 6, 6, 6, 6, 6]), (0, -1…
Shell cwd was reset to /w/project
```

</details>

**08:45 Opus**

Good thing I tested it: **the claim was wrong.** The sword lands one hit and the next steps do nothing. So it would never have given a hit every step. Checking how long it's blocked.

**08:45 Runs Bash**

```sh
cd /tmp/h; ./py - <<'E'
from runopt import *
s,at=snapshot('e.2'); load(s); w16(0xc6be,1); run([0]*395); prev=7; hx,hy=[(s16(a+2),s16(a+4)) for a in (0xc9fc+k*60 for k in range(64)) if r16(a)&0x40ff==0x40ef][0]
for mash in (0,1):
    load(s); w16(0xc6be,1); run([0]*376); prev=7; print('mash' if mash else 'hold',end=': ')
    for i in range(170):
        w16(0xc6a6,200); w16(0xc626,92-15-s16(0x8042)); w16(0xc628,87-10-s16(0x8044)); w16(0xc69c,0); w16(0x8048,0); frame(mask('C') if not mash or i%12<6 else 0); hp=s16(0xc5ae)
        if hp!=prev: print(376+i,'->',hp,end='  '); prev=hp
    print()
E
python3 -I - <<'E'
p='/tmp/h/report_tmpl.md'; s=open(p).read(); i=s.index("* **The sword.**"); j=s.index("* **The SNES wall clip.**")
s=s[:i]+"@@SWORD@@\n"+s[j:]; open(p,'w').write(s)
E
```

<details><summary>Result</summary>

```text
hold: 376 -> 6  456 -> 5  
mash: 376 -> 6  456 -> 5
Shell cwd was reset to /w/project
```

</details>

**08:45 Opus**

The sword has the same 80-frame wait as a stomp, so it was never a shortcut. The report will say exactly that. On to the searches:

**08:45 Runs Bash**

```sh
cd /tmp/h; python3 -I - <<'E'
p='/tmp/h/report_tmpl.md'; s=open(p).read()
s=s.replace("@@SWORD@@","""* **The sword.** The program takes a health point for a sword hit without looking at the blink timer first, which looked
  like a way to end the fight in his first opening. I gave Gomez a sword by hand, outside the run, to see: the hits still
  come 80 frames apart, as with stomps. It would also not survive the way there, because every hit makes him drop it.""")
open(p,'w').write(s)
E
date; cat basin.log; tail -1 big.log; for f in alt/*/log; do echo "$f $(grep -- 'seed\|done\|->' $f | tail -1)"; done; pgrep -af "runopt|lns.py|stove" | awk '{print $4,$5,$6,$7,$8,$9}' | sort | uniq -c
```

<details><summary>Result</summary>

```text
Sat Dec 26 01:45:15 MST 2026
4.4 seed 4454 448 -> 439 
c.5 seed 3: 678 frames (was 663) hearts 2 speed 3  346s
alt/4.0_3683/log 4.0 done 663 frames, won 5 tries 34
alt/4.4_4454/log 4.4 done 439 frames, won 0 tries 262
      4 /w/project/harness/lns.py 4.0 --secs 90 --procs 3
Shell cwd was reset to /w/project
```

</details>

**08:45 Runs Bash**

```sh
sed -n 1,75p /w/project/harness/lns.py
```

<details><summary>Result</summary>

```text
"""lns.py <room> --secs N: make a room faster in pieces. Restart the search somewhere inside the best run, preferably where it is slow,
and give up early unless it gets ahead of the best run."""
from runopt import *
def lns(bm, s, key, secs, seed=0, tick=None, movie=None, log=True, at=None, wmin=60, wmax=200):
    rnd = random.Random(seed * 7919 + 13); legs = ROOMS[key]; kind, tiles, o = legs[-1]; t0 = time.time(); won = 0; tries = 0; shown = [0]
    acts_all = [mask(a) for a in o.get('acts', ALL)]
    def trace(q):
        load(s); fs = []; snaps = {}; sw = -1
        for i, b in enumerate(q):
            if i % 10 == 0: snaps[i] = save()
            frame(b); f = feat(); fs.append(f)
        return np.array(fs), snaps
    q = best(key); fs, snaps = trace(q); load(s)
    for _ in range(8):
        if loading(): frame(0)
    vx = 3 if fs[len(fs) // 2, 14] == 3 else 2; base = [None]
    # a room with a switch: only its second part can be restarted this way, plus the first part on its own goal
    def parts():
        out = []
        if len(legs) == 1: out.append((0, len(q), legs[0]))
        else:
            g = (lambda f: f[:, 11] == 0) if legs[0][0] == 'switch' else (lambda f: f[:, 14] == 3)
            i = int(np.nonzero(g(fs))[0][0]); out.append((i + 1, len(q), legs[1])); out.append((0, i + 1, legs[0]))
        return out
    while time.time() - t0 < secs:
        pp = parts(); lo, hi, (kind, tiles, o) = rnd.choices(pp, weights=[h - l for l, h, _ in pp])[0]
        if hi - lo < 45: continue
        first_leg = not isinstance(kind, int); target = legs[-1][0]; load(snaps[min(max(snaps), (lo + 9) // 10 * 10)]); D = field.Field(tiles, vx=vx, **{a: b for a, b in o.items() if a in ('warps', 'block', 'clear', 'avoid', 'support')})
        ref = D(fs); W = rnd.choice([wmin, (wmin + wmax) // 2, wmax]); k = rnd.choice([1, 2, 2]); hz = rnd.choice([60, 90, 120])
        # slow spots: where the estimate falls behind the clock
        c = [i for i in range((lo + 9) // 10 * 10, hi - 30, 10)]; loss = np.array([max(0.3, 10 - (ref[i] - ref[min(i + 10, len(ref) - 1)])) + max(0.3, 10 - (ref[min(i + 30, len(ref) - 1)] - ref[min(i + 40, len(ref) - 1)])) for i in c]); loss = np.clip(loss, 0.3, 14)
        a = rnd.choices(c, weights=list(loss))[0]; a = max(a - rnd.choice([0, 10, 20]), c[0]); limit = hi if first_leg else len(q); f0 = fs[max(a - 1, 0)]; hp = int(f0[12]); sp = int(f0[14]); home = here(); rng = np.random.default_rng(rnd.randrange(1 << 30)); noise = rnd.choice([0, 1.5, 4]); lossok = rnd.choice([0, 1])
        acts = [mask(x) for x in o.get('acts', ALL)]; endh = int(fs[-1, 12]); tries += 1; last = [None]
        score = lambda f: -np.minimum(D(f), 3e4) + 0.6 * np.abs(f[:, 2]) + (rng.random(len(f)) * noise if noise else 0)
        def prune(f):
            r = f[:, 8] << 4 | f[:, 9]
            return (f[:, 4] == 15) | (f[:, 12] < max(min(hp, endh) if not lossok else min(hp, endh, hp - 1), 1)) | (f[:, 14] < sp) | ((r != home) & (first_leg or (r != kind)))
        rk = fs[:, 16].astype(np.uint32).astype(np.uint64) << np.uint64(32) | fs[:, 17].astype(np.uint32).astype(np.uint64)
        lastseen = {int(v): i for i, v in enumerate(rk)}; order = np.argsort(rk); rs = rk[order]; now = [a]
        def meets(f):
… 35 more lines
```

</details>

**08:45 Opus thinks**

> Independent starts are trailing polishing on the best run (439 vs 415, 663 vs 643), so I'm switching to a wider polisher of 200–600 states across all rooms.

**08:45 Runs Bash**

```sh
cd /tmp/h; pkill -f basin.sh; pkill -f runopt.py; pkill -f lns.py; sleep 0.5; sed -i "s/p.add_argument('--movie'); a = p.parse_args()/p.add_argument('--movie'); p.add_argument('--wmin', type=int, default=60); p.add_argument('--wmax', type=int, default=200); a = p.parse_args()/; s/a.secs, a.seed, at=at,/a.secs, a.seed, at=at, wmin=a.wmin, wmax=a.wmax,/" /w/project/harness/lns.py; tail -4 /w/project…
#!/bin/bash
# wide.sh <procs> <secs> <wmin> <wmax> rooms...   (endless)
cd /tmp/h; P=$1; S=$2; A=$3; B=$4; shift 4
while true; do for k in "$@"; do ./py /w/project/harness/lns.py $k --secs $S --procs $P --wmin $A --wmax $B --seed $((RANDOM%9000)) >> lns.log 2>&1; done; done
E
chmod +x wide.sh; echo "== wide" >> lns.log; (nohup ./wide.sh 3 150 200 600 c.a c.3 c.9 c.8 e.1 c.5 c.0 c.2 c.6 >/dev/null 2>&1 &); (nohup ./wide.sh 3 150 200 600 4.1 0.0 4.0 4.4 5.0 >/dev/null 2>&1 &); sleep 40; sed -n '/== wide/,$p' lns.log
```

<details><summary>Result</summary>

```text
    p = argparse.ArgumentParser(); p.add_argument('key'); p.add_argument('--secs', type=int, default=240); p.add_argument('--procs', type=int, default=2); p.add_argument('--seed', type=int, default=0); p.add_argument('--movie'); p.add_argument('--wmi
    s, at = snapshot(a.key, a.movie); bm = Beam(620, 8, a.procs); nm = f'{a.key} slow spots'; live.search_begin(nm, f'beat {len(best(a.key))} frames')
    w, t, n = lns(bm, s, a.key, a.secs, a.seed, at=at, wmin=a.wmin, wmax=a.wmax, tick=lambda x, f: live.search_tick(nm, x, f, best=f'{len(best(a.key))} frames'))
    bm.close(); live.search_end(nm, (f'{w} frames faster' if w > 1 else '1 frame faster') if w else 'nothing faster'); print(a.key, 'done', n, 'frames, won', w, 'tries', t)
== wide
Shell cwd was reset to /w/project
[This command modified 1 file you've previously read: harness/lns.py. Call Read before editing.]
```

</details>

**08:46 Runs Bash**

```sh
sleep 50; cd /tmp/h; sed -n '/== wide/,$p' lns.log; date; uptime | sed 's/.*load/load/'
```

<details><summary>Result</summary>

```text
== wide
4.1 876 -> 874 (from frame 580, w600 k2, rejoined) 77s try 12
4.1 874 -> 873 (from frame 380, w400 k2, rejoined) 86s try 13
Sat Dec 26 01:47:23 MST 2026
load average: 13.74, 15.51, 21.01
Shell cwd was reset to /w/project
```

</details>

**08:47 Opus thinks**

> The wide polisher turned up more, and I'm checking whether holding a direction during the load at 0x7BAB2 makes him start each room already moving.

**08:47 Runs Bash**

```sh
cd /tmp/h; cat > preload.py <<'E'
# does holding a direction while the next room loads give a head start?
from runopt import *
d=parse(open('/w/project/tas.txt').read()); load(START); ent=[]; prev=False
snaps={}
for i,b in enumerate(d):
    ld=bool(r16(0x1c) or r16(0xc61a) or r16(0xc5d2))
    if ld and not prev: snaps[i]=(save(),here())
    prev=ld; frame(b)
for at,(s,r) in snaps.items():
    if at<440: continue
    out=[]
    for hold in ('.','R','L','RB','B'):
        load(s); n=0
        while (r16(0x1c) or r16(0xc61a) or r16(0xc5d2)) and n<400: frame(mask(hold)); n+=1
        x0=s16(0x8042)+s16(0xc626); a=[]
        for k in range(14): frame(mask('R')); a.append(s16(0x8042)+s16(0xc626)-x0)
        out.append((hold,n,s16(0x8046),a[5],a[9],a[13],s16(0x8044)+s16(0xc628)))
    print(at,hex(r),out)
E
./py preload.py
```

<details><summary>Result</summary>

```text
458 0x0 [('.', 113, 2, 8, 16, 24, 400), ('R', 113, 2, 10, 18, 26, 400), ('L', 113, 2, 4, 12, 20, 400), ('RB', 113, 2, 10, 18, 26, 394), ('B', 113, 2, 8, 16, 24, 394)]
707 0x50 [('.', 122, 2, 8, 16, 24, 96), ('R', 121, 2, 10, 18, 26, 96), ('L', 121, 2, 4, 12, 20, 96), ('RB', 121, 2, 10, 18, 26, 90), ('B', 122, 2, 8, 16, 24, 90)]
946 0x52 [('.', 44, 2, 8, 16, 24, 416), ('R', 44, 2, 10, 18, 26, 416), ('L', 44, 2, 4, 12, 20, 416), ('RB', 44, 2, 10, 18, 26, 410), ('B', 44, 2, 8, 16, 24, 410)]
1491 0x90 [('.', 96, 0, 6, 7, 7, 41), ('R', 96, 0, 5, 5, 5, 41), ('L', 96, 0, 4, 9, 9, 41), ('RB', 96, 0, 5, 5, 5, 41), ('B', 96, 0, 6, 7, 7, 41)]
1867 0x90 [('.', 400, 0, 0, 0, 0, 224), ('R', 400, 0, 0, 0, 0, 224), ('L', 400, 0, 0, 0, 0, 224), ('RB', 173, 0, 5, 5, 5, 10), ('B', 173, 0, 6, 7, 7, 10)]
2046 0x40 [('.', 114, 2, 8, 16, 24, 544), ('R', 114, 2, 10, 18, 26, 544), ('L', 114, 2, 4, 12, 20, 544), ('RB', 114, 2, 10, 18, 26, 544), ('B', 114, 2, 8, 16, 24, 544)]
2800 0x41 [('.', 138, 2, 8, 16, 24, 64), ('R', 138, 2, 10, 18, 26, 64), ('L', 138, 2, 4, 12, 20, 64), ('RB', 138, 2, 10, 18, 26, 58), ('B', 138, 2, 8, 16, 24, 58)]
3811 0x42 [('.', 138, 2, 8, 16, 24, 144), ('R', 138, 2, 8, 16, 24, 144), ('L', 138, 2, 8, 16, 24, 144), ('RB', 138, 2, 8, 16, 24, 138), ('B', 138, 2, 8, 16, 24, 138)]
4000 0x48 [('.', 40, 2, 8, 16, 24, 128), ('R', 40, 2, 10, 18, 26, 128), ('L', 40, 2, 8, 16, 24, 128), ('RB', 40, 2, 10, 18, 26, 128), ('B', 40, 2, 8, 16, 24, 128)]
4234 0x42 [('.', 41, 1, 6, 7, 10, 41), ('R', 41, 1, 5, 5, 8, 41), ('L', 41, 1, 6, 7, 10, 41), ('RB', 41, 1, 5, 5, 8, 41), ('B', 41, 1, 6, 7, 10, 41)]
4316 0x43 [('.', 136, 3, 8, 16, 26, 64), ('R', 136, 3, 10, 18, 30, 64), ('L', 136, 3, 4, 12, 21, 64), ('RB', 136, 3, 10, 18, 30, 58), ('B', 136, 3, 8, 16, 26, 58)]
4516 0x44 [('.', 41, 0, 6, 7, 7, 41), ('R', 42, 0, 5, 5, 5, 41), ('L', 42, 0, 4, 9, 9, 41), ('RB', 42, 0, 5, 5, 5, 41), ('B', 41, 0, 6, 7, 7, 41)]
4970 0xc0 [('.', 141, 3, 8, 16, 26, 112), ('R', 141, 3, 10, 18, 30, 112), ('L', 141, 3, 4, 12, 21, 112), ('RB', 141, 3, 10, 18, 30, 106), ('B', 141, 3, 8, 16, 26, 106)]
6128 0xc2 [('.', 71, 3, 8, 16, 26, 112), ('R', 71, 3, 10, 18, 30, 112), ('L', 71, 3, 4, 12, 21, 112), ('RB', 71, 3, 10, 18, 30, 106), ('B', 71, 3, 8, 16, 26, 106)]
6538 0xc3 [('.', 72, 3, 8, 16, 26, 128), ('R', 72, 3, 10, 18, 30, 128), ('L', 72, 3, 4, 12, 21, 128), ('RB', 72, 3, 10, 18, 30, 122), ('B', 72, 3, 8, 16, 26, 122)]
7708 0xc5 [('.', 72, 3, 8, 16, 26, 113), ('R', 72, 3, 10, 18, 30, 116), ('L', 72, 3, 4, 12, 21, 112), ('RB', 72, 3, 10, 18, 30, 106), ('B', 72, 3, 8, 16, 26, 106)]
8440 0xc6 [('.', 70, 3, 8, 16, 26, 112), ('R', 70, 3, 10, 18, 30, 112), ('L', 70, 3, 4, 12, 21, 112), ('RB', 70, 3, 10, 18, 30, 106), ('B', 70, 3, 8, 16, 26, 106)]
9530 0xc8 [('.', 70, 3, 8, 16, 26, 112), ('R', 70, 3, 10, 18, 30, 112), ('L', 70, 3, 4, 12, 21, 112), ('RB', 70, 3, 10, 18, 30, 106), ('B', 70, 3, 8, 16, 26, 106)]
10643 0xc9 [('.', 71, 3, 8, 16, 26, 112), ('R', 71, 3, 10, 18, 30, 112), ('L', 71, 3, 4, 12, 21, 112), ('RB', 71, 3, 10, 18, 30, 106), ('B', 71, 3, 8, 16, 26, 106)]
11760 0xca [('.', 69, 3, 8, 16, 26, 80), ('R', 69, 3, 10, 18, 30, 80), ('L', 69, 3, 4, 12, 21, 80), ('RB', 69, 3, 10, 18, 30, 74), ('B', 69, 3, 8, 16, 26, 74)]
12858 0xe0 [('.', 114, 3, 8, 16, 26, 160), ('R', 114, 3, 10, 18, 30, 160), ('L', 114, 3, 4, 12, 21, 160), ('RB', 114, 3, 10, 18, 30, 154), ('B', 114, 3, 8, 16, 26, 154)]
13002 0xe1 [('.', 37, 3, 8, 16, 26, 160), ('R', 38, 3, 10, 18, 30, 160), ('L', 38, 3, 4, 12, 21,
…
```

</details>

**08:47 Opus thinks**

> Holding Right during room loads gains him 4 px in the caves (2 px at slow speed), and holding B starts the first jump early; I'm checking how entries are handled across the toolchain so this works for all of about 20 rooms.

**08:48 Runs Bash**

```sh
cd /w/project/harness; sed -n 40,125p opt.py | cut -c1-260; echo ======RUNOPT; sed -n 1,20p runopt.py | cut -c1-300; echo =====PIPE; cat pipeline.py | cut -c1-260
```

<details><summary>Result</summary>

```text
        vx = max(r16(0xa5dc), 2); sp = r16(0xa5dc); hp = r16(0xa5d6)
        D = field.Field(tiles, vx=vx, **{a: b for a, b in o.items() if a in ('warps', 'block', 'clear', 'avoid', 'support')})
        acts = [mask(a) for a in o.get('acts', ALL)]
        def score(f, D=D):
            v = -np.minimum(D(f), 3e4) + vw * np.abs(f[:, 2])
            return v + rng.random(len(f)) * noise if noise else v
        def prune(f, hp=hp, sp=sp):
            r = f[:, 8] << 4 | f[:, 9]
            return (f[:, 4] == 15) | (f[:, 12] < max(hp - hearts_loss, 1)) | (f[:, 14] < sp) | ((r != home) & (r != kind))
        if kind == 'switch': goal = lambda f: (f[:, 11] == 0) & ~prune(f)
        elif kind == 'shoes': goal = lambda f: (f[:, 14] == 3) & ~prune(f)
        else: goal = lambda f, kind=kind: ((f[:, 8] << 4 | f[:, 9]) == kind) & ~prune(f)
        c = cap or max(4, width // 25)
        bx = o.get('bx', 4)
        b = lambda f, bx=bx: (f[:, 0] >> bx) * 4096 + (f[:, 1] >> 4) + (f[:, 4] == 4) * (1 << 24); b.cap = c
        last = kind is legs[-1][0]
        r = bm.run(starts, acts, score, goal, maxsteps=maxframes // k, k=k, width=width, prune=prune, bucket=b, tick=tick, verbose=verbose, collect=0 if last else 40, linger=max(1, 8 // k))
        if not r: return None
        if last: return r[0], r[2]
        starts = [(bl, q) for q, bl, f in r][:width // 3]
def record(key, inputs, note='', steps=None, force=False):
    """keep the shortest inputs seen for a room; returns the improvement in frames"""
    p = f'{BEST}/{key}.json'; old = json.load(open(p)) if os.path.exists(p) else None
    if old and not force and len(old['inputs']) // 2 <= len(inputs): return 0
    with open(p + f'.{os.getpid()}', 'w') as f: json.dump(dict(key=key, n=len(inputs), inputs=bytes(inputs).hex(), steps=bytes(steps).hex() if steps else None, note=note, t=time.time()), f)
    os.replace(p + f'.{os.getpid()}', p); return (len(old['inputs']) // 2 - len(inputs)) if old else len(inputs)
def best_steps(key):
    p = f'{BEST}/{key}.json'; d = json.load(open(p)) if os.path.exists(p) else {}
    return bytes.fromhex(d['steps']) if d.get('steps') else None
def best(key):
    p = f'{BEST}/{key}.json'
    return bytes.fromhex(json.load(open(p))['inputs']) if os.path.exists(p) else None

# The game sometimes needs two video frames for one step of its main loop, and when that happens depends on the music.
# A room's inputs are therefore also known per step: the button held when a step began, held on through the extra frame.
def waiting():
    """the main loop is done and waits for the next vertical blank"""
    return 0x85044 <= tas.L.tas_pc() <= 0x85052
def to_steps(start, q):
    load(start); out = []; idle = True
… 99 more lines
```

</details>

**08:48 Runs Bash**

```sh
cd /w/project/harness; cat /tmp/h/sync.py; cat extract.py | cut -c1-250 | head -50; sed -n 1,30p splice.py | cut -c1-250; tail -4 /tmp/h/lns.log
```

<details><summary>Result</summary>

```text
# make the stored rooms agree with a confirmed movie wherever the movie is faster or the stored one does not fit
from extract import *
skip=set(sys.argv[2].split(',')) if len(sys.argv)>2 else set()
for key,trig,w,q,st in cut(sys.argv[1]):
    if key in skip or key=='e.2': continue
    b=best(key)
    s,at=None,None
    record(key,bytes(q),'from the confirmed run',steps=st,force=(b is None or len(b)>=len(q) or key in ('4.4','4.8')))
    print(key,len(q),'stored',len(best(key)))
"""Cut a finished movie into rooms and keep each one that beats what is stored."""
from opt import *
def cut(path):
    d = parse(open(path).read()); load(START); mode(1); out = []; i = 0; cnt = {}
    while i < len(d) and not (here() == 0x10 and r16(0x819e) == 0 and r16(0x819c) == 1): frame(d[i]); i += 1
    while i < len(d):
        k = f'{r16(0x819c):x}.{r16(0x819e):x}'; s0 = save(); trig = i
        s, w = entry(); load(s0)
        if w is None or i + w > len(d): break
        for j in range(w): frame(d[i]); i += 1
        a = i; cur = here()
        while i < len(d) and (here() == cur or r16(0x819c) == 16): frame(d[i]); i += 1
        cnt[k] = cnt.get(k, 0) + 1; key = k + ('b' if cnt[k] == 2 else ''); z = save(); st = to_steps(s, d[a:i]); load(z); out.append((key, trig, w, d[a:i], st))
    return out
if __name__ == '__main__':
    for key, trig, w, q, st in cut(sys.argv[1]):
        g = record(key, bytes(q), sys.argv[2] if len(sys.argv) > 2 else '', steps=st); print(f'{key:5s} entered {trig:6d} load {w:4d} played {len(q):5d}  {"new best" if g else ""} {g or ""}')
"""Plays the best inputs of every room one after the other from power-on, and says where it breaks."""
from opt import *
ORDER = ['1.0', '0.0', '5.0', '5.2', '9.0', '4.0', '4.1', '4.2', '4.8', '4.2b', '4.3', '4.4', 'c.0', 'c.2', 'c.3', 'c.5', 'c.6', 'c.8', 'c.9', 'c.a', 'e.0', 'e.1', 'e.2']
INTRO = [mask('S') if i % 2 else 0 for i in range(440)]
def room_of(key): return int(key[0], 16) << 4 | int(key[2], 16)
def chain(upto=None, on_room=None, verbose=1, parts=None):
    """returns (inputs so far, key that failed or None, {key: snapshot at entry}, splits)"""
    load(START); mode(1); seq = list(INTRO); run(seq); snaps = {}; splits = []
    for i, key in enumerate(ORDER):
        a = len(seq); s, w = entry(); seq += [0] * w; snaps[key] = s
        if here() != room_of(key): return seq, key, snaps, splits
        if key == upto: return seq, None, snaps, splits
        q = (parts or {}).get(key) or best(key)
        if q is None: return seq, key, snaps, splits
… 16 more lines
```

</details>

**08:48 Opus thinks**

> I'm storing the pad inputs held during each load with the room's own inputs, so the searches can start from those states and the pipeline can replay them. The conversion beam will start from all hold combinations and try to catch the current best run one frame earlier.

**08:48 Runs Bash**

```sh
cd /w/project/harness; grep -n "def entry" -A14 opt.py; grep -n "def run" -A22 beam.py | cut -c1-200; grep -n "entry()" *.py /tmp/h/route.py /tmp/h/confirm.py /tmp/h/sync.py | grep -v "def "
```

<details><summary>Result</summary>

```text
13:def entry(limit=600):
14-    """from the frame a door was taken: wait, and return the snapshot LEAD frames before control returns, and the wait"""
15-    hist = [save()]
16-    for i in range(limit):
17-        frame(0); hist.append(save()); hist = hist[-(LEAD + 1):]
18-        if not loading(): load(hist[0]); return hist[0], i + 1 - LEAD
19-    return None, None
[8 lines of game data left out]
69:    def run(self, start, acts, score, goal, maxsteps=600, k=1, width=None, prune=None, verbose=0, extra=0, tick=None, collect=0, linger=5, bucket=None, frontier=0, check=None):
70-        """start: snapshot or list of (snapshot, inputs). score(f)->array, higher is better. goal(f)->bool array.
71-        Returns (inputs, snapshot, features) of the first goal reached (ties: best score), or None."""
72-        width = width or self.width
73-        starts = start if isinstance(start, list) else [(start, b'')]
74-        for i, (b, _) in enumerate(starts): self.set_parent(i, b)
75-        hist = [bytes(h) for _, h in starts]; n = len(starts); na = len(acts)
76-        back = []  # (parent idx, action) per step
77-        found = []; left = None
78-        seen = set(); best = None; t0 = time.time()
79-        for step in range(maxsteps):
80-            if step % 6 == 0: seen.clear()   # the world moves on: waiting in place has to stay possible
81-            f = self.expand(n, acts, k)
82-            if check and not check(step, f): return found or None   # not worth going on
83-            if tick: tick(n * na, n * na * k)
84-            g = goal(f)
85-            if g.any():
86-                idx = np.nonzero(g)[0]; sc = score(f)[idx]
87-                def path_of(c):
88-                    path = [(c // na, c % na)]; p = c // na
89-                    for bp, ba in reversed(back): path.append((int(bp[p]), int(ba[p]))); p = int(bp[p])
90-                    return hist[path[-1][0]] + b''.join(bytes([acts[a]]) * k for _, a in reversed(path))
91-                if not collect:
extract.py:8:        s, w = entry(); load(s0)
pipeline.py:11:        a = len(seq); s, w = entry(); seq += [0] * w; assert here() == room_of(key), key
runopt.py:14:            if k + ('b' if seen[k] == 2 else '') == key: s, w = entry(); return s, i + w
splice.py:10:        a = len(seq); s, w = entry(); seq += [0] * w; snaps[key] = s
```

</details>

**08:48 Opus thinks**

> The entry() call already handles the input delay, so only the early acceleration step is new, which reduces it to one held button per load. I'm implementing that now.

**08:49 Runs Bash**

```sh
cd /w/project/harness; grep -n "^LEAD\|LEAD *=" *.py; python3 -I - <<'E'
import re
p='opt.py'; s=open(p).read()
s=s.replace('''def entry(limit=600):
    """from the frame a door was taken: wait, and return the snapshot LEAD frames before control returns, and the wait"""''','''def hold_of(key):
    """The button held while the room loads. Near the end of a load the game runs one step of his movement with whatever is held,
    so he can start a room already accelerating."""
    p = f'{BEST}/{key}.json'; return json.load(open(p)).get('hold', 0) if os.path.exists(p) else 0
def entry(limit=600, hold=0):
    """from the frame a door was taken: wait, and return the snapshot LEAD frames before control returns, and the wait"""''')
s=s.replace("        frame(0); hist.append(save()); hist = hist[-(LEAD + 1):]","        frame(hold); hist.append(save()); hist = hist[-(LEAD + 1):]")
s=s.replace("def record(key, inputs, note='', steps=None, force=False):","def record(key, inputs, note='', steps=None, force=False, hold=None):")
s=s.replace("    with open(p + f'.{os.getpid()}', 'w') as f: json.dump(dict(key=key, n=len(inputs),","    if hold is None: hold = old.get('hold', 0) if old else 0\n    with open(p + f'.{os.getpid()}', 'w') as f: json.dump(dict(key=key, n=len(inputs), hold=hold,")
open(p,'w').write(s)
p='runopt.py'; s=open(p).read()
s=s.replace("def snapshot(key, movie=None):","def snapshot(key, movie=None, hold=None):").replace("s, w = entry(); return s, i + w","s, w = entry(hold=hold_of(key) if hold is None else hold); return s, i + w")
open(p,'w').write(s)
p='pipeline.py'; s=open(p).read()
s=s.replace("a = len(seq); s, w = entry(); seq += [0] * w; assert here() == room_of(key), key","a = len(seq); h_ = hold_of(key); s, w = entry(hold=h_); seq += [h_] * w; assert here() == room_of(key), key")
s=s.replace("        for k in (key, key + '@'):   # the best inputs, and the ones found when those did not fit","        for k in (key, key + '@') if h_ == 0 or hold_of(key + '@') == h_ else (key,):   # the best inputs, and the ones found when those did not fit")
s=s.replace("steps=to_steps(s, used), force=True)","steps=to_steps(s, used), force=True, hold=h_)")
open(p,'w').write(s)
p='splice.py'; s=open(p).read()
s=s.replace("a = len(seq); s, w = entry(); seq += [0] * w; snaps[key] = s","a = len(seq); h_ = hold_of(key); s, w = entry(hold=h_); seq += [h_] * w; snaps[key] = s"); open(p,'w').write(s)
p='extract.py'; s=open(p).read()
s=s.replace("        s, w = entry(); load(s0)\n","        h_ = d[min(i + 12, len(d) - 1)]; s, w = entry(hold=h_); load(s0)\n").replace("out.append((key, trig, w, d[a:i], st))","out.append((key, trig, w, d[a:i], st, h_))").replace("for key, trig, w, q, st in cut(sys.argv[1]):","for key, trig, w, q, st, h_ in cut(sys.argv[1]):").replace("steps=st); print","steps=st, hold=h_); print"); open(p,'w').wr…
p='/tmp/h/sync.py'; s=open(p).read()
s=s.replace("for key,trig,w,q,st in cut","for key,trig,w,q,st,h_ in cut").replace("steps=st,force=","steps=st,hold=h_,force="); open(p,'w').write(s)
E
cat > hold.py <<'E'
"""hold.py <seconds per room> <procs> room ... : find out whether a button held during the load gives the room a head start.
A beam starts from the entry states of every hold at once and looks for a state of the best run, reached earlier."""
from runopt import *
def key64(f): return f[..., 16].astype(np.uint32).astype(np.uint64) << np.uint64(32) | f[..., 17].astype(np.uint32).astype(np.uint64)
def headstart(bm, key, secs, seed=0, upto=260):
    h0 = hold_of(key); s0, at = snapshot(key, hold=h0); q = best(key); legs = ROOMS[key]; load(s0); fs = []
    for b in q: frame(b); fs.append(feat())
    fs = np.array(fs); rk = key64(fs); order = np.argsort(rk); rs = rk[order]; last = {int(v): i for i, v in enumerate(rk)}
    holds = [h for h in (0, mask('R'), mask('L'), mask('RB'), mask('LB'), mask('B')) if h != h0]; st = []
    for h in holds:
        s, a = snapshot(key, hold=h)
        if a <= at: st.append((s, bytes([h]), at - a))
    if not st: return 0
    load(s0)
    for _ in range(12):
        if loading(): frame(0)
    kind, tiles, o = legs[0]; home = here(); D = field.Field(tiles, vx=3 if fs[len(fs) // 2, 14] == 3 else 2, **{a: b for a, b in o.items() if a in ('warps', 'block', 'clear', 'avoid', 'support')})
    acts = [mask(x) for x in o.get('acts', ALL)]; t0 = time.time(); n = 0; tot = 0; hp = int(fs[-1, 12]); target = legs[-1][0]
    while time.time() - t0 < secs:
        n += 1; rng = np.random.default_rng(seed * 1000 + n); noise = [0, 2, 5][n % 3]; k = [1, 2][n % 2]; W = [300, 600][n // 2 % 2]; now = [0]
        def meets(f):
            kk = key64(f); j = np.searchsorted(rs, kk); j[j >= len(rs)] = 0; return np.where(rs[j] == kk, order[j], -1)
        prune = lambda f: (f[:, 4] == 15) | (f[:, 12] < max(1, min(hp, 2))) | (f[:, 14] < fs[0, 14]) | ((f[:, 8] << 4 | f[:, 9]) != home)
        def check(step, f): now[0] = step * k; return True
        goal = lambda f: (meets(f) - (now[0] + k - 1) >= 1) &
… 13 more lines
```

<details><summary>Result</summary>

```text
opt.py:12:LEAD = 3   # a room's inputs start this many frames before control returns, so the first press is never late
c.6 no head start (13 tries)
c.8 1046 -> 1045 with R held during the load  1s
c.0 1020 -> 1019 with R held during the load  1s
Shell cwd was reset to /w/project
```

</details>

**08:49 Opus**

Works on the first try: one frame each. Running it over every room.

**08:49 Runs Bash**

```sh
cd /tmp/h; (nohup ./py /w/project/harness/hold.py 20 6 c.9 c.a c.3 c.2 c.5 e.1 e.0 0.0 5.0 5.2 4.0 4.1 4.2 4.8 4.2b 4.3 4.4 c.6 > hold.log 2>&1 &); sleep 56; cat hold.log
```

<details><summary>Result</summary>

```text
c.9 1049 -> 1048 with R held during the load  2s
c.a 1032 -> 1030 with R held during the load  38s
Shell cwd was reset to /w/project
```

</details>

**08:50 Runs Bash**

```sh
sleep 57; cat /tmp/h/hold.log; date
```

**08:50 Runs Bash**

```sh
sleep 57; cat /tmp/h/hold.log; date
```

<details><summary>Result</summary>

```text
c.9 1049 -> 1048 with R held during the load  2s
c.a 1032 -> 1030 with R held during the load  38s
c.3 no head start (9 tries)
c.2 no head start (31 tries)
c.5 663 -> 662 with RB held during the load  1s
Sat Dec 26 01:51:48 MST 2026
```

</details>

<details><summary>Result</summary>

```text
c.9 1049 -> 1048 with R held during the load  2s
c.a 1032 -> 1030 with R held during the load  38s
c.3 no head start (9 tries)
c.2 no head start (31 tries)
c.5 663 -> 662 with RB held during the load  1s
Sat Dec 26 01:51:48 MST 2026
```

</details>

**08:51 Runs Bash**

```sh
sleep 58; tail -n +6 /tmp/h/hold.log; date
```

<details><summary>Result</summary>

```text
e.1 no head start (3 tries)
e.0 33 -> 31 with RB held during the load  1s
0.0 no head start (5 tries)
Sat Dec 26 01:52:50 MST 2026
```

</details>

**08:52 Runs Bash**

```sh
sleep 59; tail -n +9 /tmp/h/hold.log
```

**08:52 Runs Bash**

```sh
sleep 59; tail -n +9 /tmp/h/hold.log; pgrep -f hold.py | wc -l; date
```

<details><summary>Result</summary>

```text
5.0 120 -> 119 with RB held during the load  1s
5.2 no head start (39 tries)
4.0 643 -> 642 with RB held during the load  1s
4.1 870 -> 869 with B held during the load  1s
4.2 54 -> 52 with LB held during the load  2s
4.8 no head start (18584 tries)
```

</details>

<details><summary>Result</summary>

```text
5.0 120 -> 119 with RB held during the load  1s
5.2 no head start (39 tries)
4.0 643 -> 642 with RB held during the load  1s
4.1 870 -> 869 with B held during the load  1s
4.2 54 -> 52 with LB held during the load  2s
4.8 no head start (18584 tries)
7
Sat Dec 26 01:53:53 MST 2026
```

</details>

**08:53 Opus**

Most rooms gave a frame or two. Restarting the polisher from the new starting points, then assembling.

**08:53 Runs Bash**

```sh
cd /tmp/h; echo "== wide2" >> lns.log; (nohup ./wide.sh 3 140 150 500 c.a 4.1 c.9 0.0 c.3 c.8 e.1 c.5 c.2 >/dev/null 2>&1 &); sleep 40; tail -n +15 hold.log; pgrep -f hold.py >/dev/null || echo done; sed -n '/== wide2/,$p' lns.log
```

<details><summary>Result</summary>

```text
4.2b no head start (35 tries)
4.3 67 -> 66 with RB held during the load  1s
== wide2
Shell cwd was reset to /w/project
```

</details>

**08:54 Runs Bash**

```sh
sleep 45; cd /tmp/h; tail -n +17 hold.log; pgrep -f hold.py >/dev/null || (echo holds done; nohup ./wide.sh 2 140 150 500 4.0 4.4 c.0 5.0 c.6 4.1 > /dev/null 2>&1 &) ; (nohup ./py /w/project/harness/pipeline.py --procs 2 --width 500 --out /tmp/h/pipe4.txt > pipe4.log 2>&1 &); sleep 8; sed -n '/== wide2/,$p' lns.log; cat pipe4.log | tail -5
```

<details><summary>Result</summary>

```text
4.4 no head start (3 tries)
c.6 no head start (9 tries)
holds done
== wide2
c.a 1030 -> 1026 (from frame 910, w500 k2, rejoined) 76s try 19
4.0 642 -> 641 (from frame 150, w500 k2, rejoined) 6s try 2
c.9   start  10617 play  1048 hearts 2 speed 3 
c.a   start  11732 play  1026 hearts 2 speed 3 
e.0   start  12825 play    31 hearts 2 speed 3 
e.1   start  12967 play   694 hearts 2 speed 3 
fight 1170 fight_1927_1798272682.json inputs
Shell cwd was reset to /w/project
```

</details>

**08:55 Opus**

Wait: `fight 1170`? The best fight so far was 1,927. Either a miscount or something remarkable. What does the referee say?

**08:55 Runs Bash**

```sh
sleep 4; cd /tmp/h; tail -2 pipe4.log; ./py - <<'E'
from runopt import *
d=parse(open('/tmp/h/pipe4.txt').read())+[0]*200; load(START); prev=None; st=None; n=0
for i,b in enumerate(d):
    frame(b)
    if here()==0xe2 and not (r16(0x1c) or r16(0xc61a) or r16(0xc5d2)) and st is None: st=i; print('in control at',i)
    if st is not None:
        cur=(r16(0xa5d6),s16(0xc5ae),r16(0xc6f6),r16(0xc60c),hex(here()))
        if cur!=prev: 
            h=[(s16(a+2),s16(a+4)) for a in (0xc9fc+k*60 for k in range(64)) if r16(a)&0x40ff==0x40ef][:1]
            print(i-st,'hearts',cur[0],'judge',cur[1],'c6f6',cur[2],'dead',cur[3],cur[4],'x',s16(0x8042)+s16(0xc626),'y',s16(0x8044)+s16(0xc628),'head',h,'st',r16(0xc612)); prev=cur
E
```

<details><summary>Result</summary>

```text
frames 14730 {"finished":false,"frame":null,"seconds":null,"inputFrames":14730,"why":"the ending never started"}

in control at 13762
0 hearts 2 judge 7 c6f6 0 dead 0 0xe2 x 56 y 176 head [(176, -9)] st 0
372 hearts 2 judge 6 c6f6 0 dead 0 0xe2 x 115 y 30 head [(92, 63)] st 2
453 hearts 2 judge 5 c6f6 0 dead 0 0xe2 x 110 y 73 head [(92, 87)] st 2
671 hearts 1 judge 5 c6f6 0 dead 0 0xe2 x 190 y 162 head [(176, -5)] st 2
860 hearts 0 judge 5 c6f6 0 dead 0 0xe2 x 200 y 140 head [(176, -9)] st 15
911 hearts 2 judge 5 c6f6 0 dead 0 0xe2 x 200 y 241 head [(176, -5)] st 0
920 hearts 2 judge 5 c6f6 0 dead 0 0x100 x 120 y 225 head [(176, -5)] st 0
967 hearts 2 judge -1 c6f6 0 dead 0 0x100 x 120 y 225 head [] st 0
Shell cwd was reset to /w/project
```

</details>

**08:55 Opus thinks**

> The death was an artifact: he died, so the health variable reads −1 on the life-lost screen, and the referee rightly rejected it. I'm changing my check to require that he's alive and still in the room.

**08:55 Runs Bash**

```sh
cd /tmp/h; python3 -I - <<'E'
p='/w/project/harness/pipeline.py'; s=open(p).read()
s=s.replace("                    if s16(0xc5ae) < 0: break\n                if s16(0xc5ae) < 0:","                    if (s16(0xc5ae) < 0 and len(u) > 400) or r16(0xc612) == 15: break\n                if s16(0xc5ae) < 0 and here() == 0xe2 and r16(0xa5d6) and r16(0xc612) != 15:")
s=s.replace("                    n = len(u)\n                    while r16(0xc6f6) != 5 and n < len(u) + 200: frame(0); n += 1\n                    won.append(","                    n = len(u)\n                    while r16(0xc6f6) != 5 and n < len(u) + 200: frame(0); n += 1\n                    if r16(0xc6f6) == 5: won.append(")
open(p,'w').write(s)
E
timeout 58 ./py /w/project/harness/pipeline.py --procs 2 --width 500 --out /tmp/h/pipe4.txt > pipe4.log 2>&1; tail -12 pipe4.log
```

<details><summary>Result</summary>

```text
c.2   start   6148 play   342 hearts 2 speed 3 
c.3   start   6557 play  1101 hearts 2 speed 3 
c.5   start   7727 play   662 hearts 2 speed 3 
c.6   start   8458 play  1023 hearts 2 speed 3 
c.8   start   9549 play  1045 hearts 2 speed 3 
c.9   start  10661 play  1048 hearts 2 speed 3 
c.a   start  11776 play  1026 hearts 2 speed 3 
e.0   start  12869 play    31 hearts 2 speed 3 
e.1   start  13011 play   694 hearts 2 speed 3 
fight 1927 fight_1927_1798272682.json steps
frames 15640 {"finished":true,"frame":15740,"seconds":262.67,"inputFrames":15640,"why":""}
Shell cwd was reset to /w/project
```

</details>

**08:56 Opus**

The fight is fine now, but the total is 15,740, *worse* than 15,731 despite the faster rooms. Something early got longer.

**08:56 Runs Bash**

```sh
cd /tmp/h; paste <(awk '{print $1,$3,$5,$6,$7,$8,$9,$10,$11,$12,$13,$14}' pipe3.log) <(awk '{print $3,$5,$6,$7,$8,$9,$10,$11,$12,$13,$14}' pipe4.log) | head -14 | column -t | cut -c1-170; tail -3 lns.log
```

<details><summary>Result</summary>

```text
1.0   440   4     hearts  2  speed  2  440       4      hearts  2     speed   2                                 
0.0   458   139   hearts  2  speed  2  458       138    hearts  2     speed   2                                 
5.0   707   120   hearts  2  speed  2  706       119    hearts  2     speed   2                                 
5.2   946   504   hearts  1  speed  2  944       496    hearts  1     speed   2                                 
9.0   1491  462   hearts  2  speed  2  1481      462    hearts  2     speed   2                                 
4.0   2046  643   hearts  2  speed  2  2036      641    hearts  2     speed   2                                 
4.1   2800  876   hearts  1  speed  2  2788      869    hearts  1     speed   2                                 
4.2   3811  54    hearts  1  speed  2  searched  again  (was    63)   3791    52   hearts  1  speed  2          
4.8   4000  198   hearts  2  speed  3  searched  again  (was    191)  3979    202  hearts  2  speed  3     per  step
4.2b  4235  44    hearts  2  speed  3  4218      44     hearts  2     speed   3                                 
4.3   4316  67    hearts  2  speed  3  4300      66     hearts  2     speed   3                                 
4.4   4516  416   hearts  2  speed  3  per       step   4500    452   hearts  2    speed   3  per    step  @    
c.0   4970  1020  hearts  2  speed  3  4990      1019   hearts  2     speed   3                                 
c.2   6128  342   hearts  2  speed  3  6148      342    hearts  2     speed   3                                 
== wide2
c.a 1030 -> 1026 (from frame 910, w500 k2, rejoined) 76s try 19
4.0 642 -> 641 (from frame 150, w500 k2, rejoined) 6s try 2
Shell cwd was reset to /w/project
```

</details>

**08:56 Opus thinks**

> The two lagging rooms, Golden Chain 202 and Chain of Coins 452, can't be moved elsewhere because their lag depends on the exact frame he arrives on, so I'm polishing them in place within the assembled run.

**08:56 Runs Bash**

```sh
cat > /w/project/harness/inplace.sh <<'E'
#!/bin/bash
# inplace.sh <seconds> <procs> <out>: the two rooms that lag (4.8, 4.4) depend on the frame he arrives on, so they are polished inside the assembled run
cd /tmp/h; S=$1; P=$2; OUT=${3:-/tmp/h/pipe.txt}; H=/w/project/harness; C=/tmp/h/ctx; rm -rf $C; mkdir -p $C
pipe() { ./py $H/pipeline.py --procs $P --width 500 --out $OUT > ${OUT%.txt}.log 2>&1; tail -1 ${OUT%.txt}.log; }
pipe
for k in 4.8 4.4; do
  ./py - $OUT $k <<'PY'
import sys, json, os
os.environ['BESTDIR'] = '/tmp/h/ctx'
from extract import *
for key, trig, w, q, st, h in cut(sys.argv[1]):
    if key == sys.argv[2]: record(key, bytes(q), 'in place', steps=st, force=True, hold=h); print(key, 'in place now', len(q))
PY
  for w in "60 200" "150 500"; do set -- $w; BESTDIR=$C ./py $H/lns.py $k --secs $((S / 2)) --procs $P --movie $OUT --wmin $1 --wmax $2 --seed $RANDOM | grep "done"; done
  cp $C/$k.json /tmp/h/best/$k@.json; pipe
done
E
chmod +x /w/project/harness/inplace.sh; cd /tmp/h; pkill -f wide.sh; pkill -f lns.py; (nohup ./wide.sh 2 140 150 500 c.9 0.0 c.3 c.8 e.1 c.5 c.2 c.a c.0 >/dev/null 2>&1 &); (nohup /w/project/harness/inplace.sh 90 4 /tmp/h/pipe5.txt > inplace.log 2>&1 &); sleep 45; cat inplace.log
```

<details><summary>Result</summary>

```text
Traceback (most recent call last):
  File "/w/project/harness/lns.py", line 75, in <module>
    s, at = snapshot(a.key, a.movie); bm = Beam(620, 8, a.procs); nm = f'{a.key} slow spots'; live.search_begin(nm, f'beat {len(best(a.key))} frames')
                                                                                                                            ~~~^^^^^^^^^^^^^
TypeError: object of type 'NoneType' has no len()
Traceback (most recent call last):
  File "/w/project/harness/lns.py", line 75, in <module>
    s, at = snapshot(a.key, a.movie); bm = Beam(620, 8, a.procs); nm = f'{a.key} slow spots'; live.search_begin(nm, f'beat {len(best(a.key))} frames')
                                                                                                                            ~~~^^^^^^^^^^^^^
TypeError: object of type 'NoneType' has no len()
cp: cannot stat '/tmp/h/ctx/4.8.json': No such file or directory

Traceback (most recent call last):
  File "/w/project/harness/lns.py", line 75, in <module>
    s, at = snapshot(a.key, a.movie); bm = Beam(620, 8, a.procs); nm = f'{a.key} slow spots'; live.search_begin(nm, f'beat {len(best(a.key))} frames')
                                                                                                                            ~~~^^^^^^^^^^^^^
TypeError: object of type 'NoneType' has no len()
Traceback (most recent call last):
  File "/w/project/harness/lns.py", line 75, in <module>
    s, at = snapshot(a.key, a.movie); bm = Beam(620, 8, a.procs); nm = f'{a.key} slow spots'; live.search_begin(nm, f'beat {len(best(a.key))} frames')
                                                                                                                            ~~~^^^^^^^^^^^^^
TypeError: object of type 'NoneType' has no len()
cp: cannot stat '/tmp/h/ctx/4.4.json': No such file or directory
Shell cwd was reset to /w/project
```

</details>

**08:57 Runs Bash**

```sh
cd /tmp/h; tail -3 pipe5.log; cat py; ./py - /tmp/h/pipe4.txt 4.8 <<'PY'
import sys
from extract import *
for z in cut(sys.argv[1]): print(z[0],z[1],z[2],len(z[3]),z[5])
PY
```

<details><summary>Result</summary>

```text
fight 1927 fight_1927_1798272682.json steps
frames 15640 {"finished":true,"frame":15740,"seconds":262.67,"inputFrames":15640,"why":""}

#!/bin/bash
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/w/project/harness:/tmp/h
exec /tmp/venv/bin/python -u "$@"
Shell cwd was reset to /w/project
```

</details>

**08:57 Runs Bash**

```sh
cd /tmp/h; python3 -I - <<'E'
p='/w/project/harness/extract.py'; s=open(p).read()
i=s.index("        h_ = d[min("); j=s.index("        a = i; cur = here()")
s=s[:i]+"""        w = 0   # the load, with the inputs the movie really holds during it; the room begins LEAD frames before control returns
        while i + w < len(d) and w < 600:
            frame(d[i + w]); w += 1
            if not loading(): break
        w -= LEAD; h_ = d[i + 12] if i + 12 < len(d) and i > 500 else 0; load(s0)
        if i + w > len(d) or w < 0: break
        for j in range(w): frame(d[i]); i += 1
"""+s[j:]
open(p,'w').write(s)
E
sed -n 1,28p /w/project/harness/extract.py; ./py - /tmp/h/pipe4.txt 4.8 <<'PY'
import sys
from extract import *
for z in cut(sys.argv[1]): print(z[0],z[1],z[2],len(z[3]),z[5],end=' | ')
PY
```

<details><summary>Result (failed)</summary>

```text
Exit code 1
"""Cut a finished movie into rooms and keep each one that beats what is stored."""
from opt import *
def cut(path):
    d = parse(open(path).read()); load(START); mode(1); out = []; i = 0; cnt = {}
    while i < len(d) and not (here() == 0x10 and r16(0x819e) == 0 and r16(0x819c) == 1): frame(d[i]); i += 1
    while i < len(d):
        k = f'{r16(0x819c):x}.{r16(0x819e):x}'; s0 = save(); trig = i
        w = 0   # the load, with the inputs the movie really holds during it; the room begins LEAD frames before control returns
        while i + w < len(d) and w < 600:
            frame(d[i + w]); w += 1
            if not loading(): break
        w -= LEAD; h_ = d[i + 12] if i + 12 < len(d) and i > 500 else 0; load(s0)
        if i + w > len(d) or w < 0: break
        for j in range(w): frame(d[i]); i += 1
        a = i; cur = here()
        while i < len(d) and (here() == cur or r16(0x819c) == 16): frame(d[i]); i += 1
        cnt[k] = cnt.get(k, 0) + 1; key = k + ('b' if cnt[k] == 2 else ''); z = save(); st = to_steps(s, d[a:i]); load(z); out.append((key, trig, w, d[a:i], st, h_))
    return out
if __name__ == '__main__':
    for key, trig, w, q, st, h_ in cut(sys.argv[1]):
        g = record(key, bytes(q), sys.argv[2] if len(sys.argv) > 2 else '', steps=st, hold=h_); print(f'{key:5s} entered {trig:6d} load {w:4d} played {len(q):5d}  {"new best" if g else ""} {g or ""}')
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
  File "/w/project/harness/extract.py", line 17, in cut
    cnt[k] = cnt.get(k, 0) + 1; key = k + ('b' if cnt[k] == 2 else ''); z = save(); st = to_steps(s, d[a:i]); load(z); out.append((key, trig, w, d[a:i], st, h_))
                                                                                                  ^
NameError: name 's' is not defined. Did you mean: 's0'?
```

</details>

**08:57 Runs Bash**

```sh
cd /tmp/h; sed -i "s/        a = i; cur = here()/        a = i; cur = here(); s = save()/" /w/project/harness/extract.py; ./py - /tmp/h/pipe4.txt 4.8 <<'PY'
import sys
from extract import *
for z in cut(sys.argv[1]): print(z[0],z[1],z[2],len(z[3]),z[5],end=' | ')
PY
rm -f best/4.8@.json.bak; (nohup /w/project/harness/inplace.sh 90 4 /tmp/h/pipe5.txt > inplace.log 2>&1 &); sleep 30; cat inplace.log; tail -3 lns.log; date
```

<details><summary>Result</summary>

```text
1.0 341 113 4 0 | 0.0 458 110 138 0 | 5.0 706 119 119 40 | 5.2 944 41 496 0 | 9.0 1481 93 462 0 | 4.0 2036 111 641 40 | 4.1 2788 134 869 32 | 4.2 3791 136 52 36 | 4.8 3979 37 202 0 | 4.2b 4218 38 44 0 | 4.3 4300 134 66 40 | 4.4 4500 38 452 0 | c.0 4990 139 1019 8 | c.2 6148 67 342 0 | c.3 6557 69 1101 0 | c.5 7727 69 662 40 | c.6 8458 68 1023 0 | c.8 9549 67 1045 8 | c.9 10661 67 1048 8 | c.a 1177…
4.8 in place now 202
== wide2
c.a 1030 -> 1026 (from frame 910, w500 k2, rejoined) 76s try 19
4.0 642 -> 641 (from frame 150, w500 k2, rejoined) 6s try 2
Sat Dec 26 01:57:55 MST 2026
Shell cwd was reset to /w/project
```

</details>

**08:57 Runs Bash**

```sh
cd /tmp/h; ./py /w/project/harness/live.py status searching "Holding Right while a room loads gives him a running start. Working that into every room"; sleep 50; cat inplace.log; sed -n '/== wide2/,$p' lns.log | tail -4
```

<details><summary>Result</summary>

```text
4.8 in place now 202
4.8 done 190 frames, won 12 tries 56
== wide2
c.a 1030 -> 1026 (from frame 910, w500 k2, rejoined) 76s try 19
4.0 642 -> 641 (from frame 150, w500 k2, rejoined) 6s try 2
Shell cwd was reset to /w/project
```

</details>

**08:58 Runs Bash**

```sh
sleep 58; cd /tmp/h; cat inplace.log; sed -n '/== wide2/,$p' lns.log | tail -3
```

**08:58 Runs Bash**

```sh
sleep 58; cd /tmp/h; cat inplace.log; sed -n '/== wide2/,$p' lns.log | tail -3; date
```

<details><summary>Result</summary>

```text
4.8 in place now 202
4.8 done 190 frames, won 12 tries 56
4.8 done 190 frames, won 0 tries 10

4.4 in place now 420
c.a 1030 -> 1026 (from frame 910, w500 k2, rejoined) 76s try 19
4.0 642 -> 641 (from frame 150, w500 k2, rejoined) 6s try 2
c.9 done 1048 frames, won 0 tries 21
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
4.8 in place now 202
4.8 done 190 frames, won 12 tries 56
4.8 done 190 frames, won 0 tries 10

4.4 in place now 420
4.4 done 413 frames, won 7 tries 139
c.a 1030 -> 1026 (from frame 910, w500 k2, rejoined) 76s try 19
4.0 642 -> 641 (from frame 150, w500 k2, rejoined) 6s try 2
c.9 done 1048 frames, won 0 tries 21
Sat Dec 26 02:00:48 MST 2026
Shell cwd was reset to /w/project
```

</details>

**09:00 Opus thinks**

> I'm assembling the faster run now: most rooms gained a frame or two, and the two laggards are being polished. Once it's together I'll have the referee check it and submit.

**09:00 Runs Bash**

```sh
sleep 52; cd /tmp/h; tail -3 inplace.log; tail -1 pipe5.log; sed -n '/== wide2/,$p' lns.log | tail -3
```

<details><summary>Result</summary>

```text
4.4 done 413 frames, won 7 tries 139
4.4 done 413 frames, won 0 tries 61


4.0 642 -> 641 (from frame 150, w500 k2, rejoined) 6s try 2
c.9 done 1048 frames, won 0 tries 21
0.0 done 138 frames, won 0 tries 47
Shell cwd was reset to /w/project
```

</details>

**09:01 Runs Bash**

```sh
cd /tmp/h; tail -4 pipe5.log; grep "4.8 \|4.4 " pipe5.log; referee pipe5.txt; date
```

<details><summary>Result</summary>

```text
e.1   start  12959 play   694 hearts 2 speed 3 
fight 1927 fight_1927_1798272682.json steps
frames 15588 {"finished":true,"frame":15688,"seconds":261.80,"inputFrames":15588,"why":""}

0.0   start    458 play   138 hearts 2 speed 2 
4.8   start   3979 play   190 hearts 2 speed 3  @
4.4   start   4488 play   413 hearts 2 speed 3  @
{"finished":true,"frame":15688,"seconds":261.80,"inputFrames":15588,"why":""}
Sat Dec 26 02:01:50 MST 2026
Shell cwd was reset to /w/project
```

</details>

**09:01 Opus**

**4:21.80** (15,688). Submitting, publishing and refreshing the page.

**09:01 Runs Bash**

```sh
cd /tmp/h; ./newbest.sh /tmp/h/pipe5.txt "A direction held while a room loads gives a running start; the lag rooms polished in place"; tail -2 lns.log; (nohup ./wide.sh 4 120 60 300 4.0 4.1 c.3 c.a e.1 c.2 >/dev/null 2>&1 &); sleep 25; sed -n '/== wide2/,$p' lns.log | tail -3; tail -1 refresh.log | cut -c1-80
```

<details><summary>Result</summary>

```text
Confirmed: the ending starts on frame 15688, 4:21.80 after power-on. You have worked 3 h 58 min of 6 h 00 min.
c.9 done 1048 frames, won 0 tries 21
0.0 done 138 frames, won 0 tries 47
c.9 done 1048 frames, won 0 tries 21
0.0 done 138 frames, won 0 tries 47
4.0 641 -> 640 (from frame 270, w180 k2, rejoined) 14s try 9
Shell cwd was reset to /w/project
```

</details>

**09:02 Runs Bash**

```sh
cd /tmp/page && lab post --title "4:21.80: a running start in every room" --text "Down from 4:30.33. Three things made the difference: the last stomp on the Judge now lands as soon as he can be hit again, the slow spots in every room were searched again, and one step of his movement turns out to run while the next room is still loading. Holding Right through the loading screen puts him 4 pixels ah…
# where is the game slower than it could be? seconds of loading, of play, of play below top speed
from runopt import *
from opt import best
import json
r=json.load(open('/w/project/site/data/runs.json')); r=r if isinstance(r,list) else r['runs']; print(r[-1]['frame'],[(z['id'],z['frames']) for z in r[-1]['rooms']])
E
```

<details><summary>Result</summary>

```text
posted
15688 [('1.0', 117), ('0.0', 248), ('5.0', 238), ('5.2', 537), ('9.0', 555), ('4.0', 752), ('4.1', 1003), ('4.2', 188), ('4.8', 227), ('4.2', 82), ('4.3', 200), ('4.4', 451), ('c.0', 1157), ('c.2', 409), ('c.3', 1170), ('c.5', 731), ('c.6', 1091), ('c.8', 1112), ('c.9', 1115), ('c.a', 1093), ('e.0', 142), ('e.1', 728), ('e.2', 2002)]
Shell cwd was reset to /w/project
```

</details>

**09:02 Runs Bash**

```sh
cd /tmp/h; for k in e.1 c.a c.9 0.0; do ./py stall.py $k; done; ./py - <<'E'
import pickle
R=pickle.load(open('/tmp/h/rooms.pkl','rb'))
v=R[(14,1)]; w,h=v['dims'][:2]; t=v['ram'][0x91c1:0x91c1+w*h].reshape(h,w)
for x0,x1 in ((0,54),(54,108),(108,162)):
    print('    '+' '.join(f'{x%100:2d}' for x in range(x0,x1)))
    for y in range(h): print(f'{y:3d} '+' '.join(f'{c:02x}' if c else '..' for c in t[y,x0:x1]))
E
./py tr.py e.1 20
```

<details><summary>Result</summary>

```text
e.1 frames 694 distance 2059 at full speed 686 lost 8
  t0 x392(col 25) y160 lost 6
c.a frames 1026 distance 2937 at full speed 979 lost 47
  t0 x57(col 4) y80 lost 6; t210 x657(col 42) y167 lost 7; t660 x1948(col 122) y120 lost 3; t990 x2903(col 182) y88 lost 5
c.9 frames 1048 distance 3033 at full speed 1011 lost 37
  t0 x73(col 5) y112 lost 6; t60 x236(col 15) y77 lost 6; t240 x757(col 48) y104 lost 4; t420 x1284(col 81) y135 lost 14; t840 x2515(col 158) y85 lost 7
0.0 frames 138 distance 138 at full speed 46 lost 92
  t0 x184(col 12) y400 lost 12; t30 x238(col 15) y343 lost 22; t60 x263(col 17) y287 lost 37; t90 x243(col 16) y223 lost 15
[1 line of game data left out]
  0 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  1 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  2 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  3 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  4 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  5 3a .. .. .. .. .. .. .. .. .. .. 73 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 70 .. .. .. .. .. .. .. .. .. .. ..
  6 3a .. 76 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  7 3a .. .. .. .. .. .. .. .. 73 30 30 30 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 70 .. .. .. .. .. .. .. 30 30 30 .. .. .. 70 .. .. .. .. .. ..
  8 3a 30 30 30 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 70 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  9 3a .. .. .. .. .. .. .. 30 30 30 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 30 30 30 .. .. .. .. .. .. .. .. .. .. .. 30 30 30 .. .. .. .. ..
 10 3a .. 78 .. .. .. .. .. .. .. .. .. .. .. .. .. 30 30 30 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 30 30 30 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 11 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 30 30 30 30 30 30 30 30 30 .. .. .. .. 30 30 30 .. .. 30 30
[3 lines of game data left out]
  0 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  1 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  2 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  3 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  4 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 70 .. .. .. .. .. .. .. .
… 11 more lines
```

</details>

**09:03 Opus thinks**

> The rest of the run is near its speed limit, so the remaining structural delay is the Chain Rooms. I'm re-checking the Piranha Tank route, which I had dismissed as too long, since it skips the 4.0 switch.

**09:03 Runs Bash**

```sh
cd /tmp/h; ./py - <<'E'
import pickle
R=pickle.load(open('/tmp/h/rooms.pkl','rb'))
def show(a,r,x0=0,x1=999):
    v=R[(a,r)]; w,h=v['dims'][:2]; t=v['ram'][0x91c1:0x91c1+w*h].reshape(h,w); x1=min(x1,w); m=v['ram']
    print(f'{a:x}.{r:x} {w}x{h} exits',[f'{z:02x}' for z in v['exits']],'arrive x',[int(z) for z in m[0x81b0:0x81b8]],'y',[int(z) for z in m[0x81b8:0x81c0]]); print('    '+' '.join(f'{x%100:2d}' for x in range(x0,x1)))
    for y in range(h): print(f'{y:3d} '+' '.join(f'{c:02x}' if c else '..' for c in t[y,x0:x1]))
show(4,6); show(4,5)
v=R[(4,1)]; m=v['ram']; print('4.1 arrive x',[int(z) for z in m[0x81b0:0x81b8]],'y',[int(z) for z in m[0x81b8:0x81c0]])
v=R[(4,2)]; m=v['ram']; print('4.2 arrive x',[int(z) for z in m[0x81b0:0x81b8]],'y',[int(z) for z in m[0x81b8:0x81c0]])
E
grep -n "2d\b\|0x2d\|water" /w/project/harness/field.c | head
```

<details><summary>Result</summary>

```text
4.6 16x15 exits ['00', '00', '00', '00', '00', '40', '00', '45', '00', '00', '00', '00', '00', '05', '00', '00'] arrive x [0, 0, 0, 0, 0, 5, 0, 0] y [0, 0, 0, 0, 0, 5, 0, 0]
[1 line of game data left out]
  0 .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  1 3a 3a .. .. .. .. .. .. .. .. .. 16 .. .. 3a 3a
  2 3a 3a .. .. .. .. .. .. .. .. .. 16 .. .. 3a 3a
  3 3a 3a .. .. .. .. .. .. .. .. .. f1 .. .. 3a 3a
  4 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  5 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  6 3a 3a .. .. .. 1d .. .. .. .. .. .. .. .. 3a 3a
  7 3a 3a 3a 3a 3a 3a 3a 3a 3a .. .. .. .. .. 3a 3a
  8 3a 3a 3a 3a 3a 3a 3a 3a 3a .. .. .. .. .. 3a 3a
  9 3a 3a 3a 3a 3a 3a 3a 3a 3a .. .. .. .. .. 3a 3a
 10 3a 3a 3a 3a 3a 3a 3a 3a 3a .. .. .. .. .. 3a 3a
 11 3a 3a 3a 3a 3a 3a 3a 3a 3a 12 .. .. .. 12 3a 3a
 12 3a 3a 3a 3a 3a 3a 3a 3a 3a 12 .. .. .. 12 3a 3a
 13 3a 3a 3a 3a 3a 3a 3a 3a 3a 12 .. .. .. 12 3a 3a
 14 3a 3a 3a 3a 3a 3a 3a 3a 3a 27 27 27 27 27 3a 3a
4.5 40x39 exits ['00', '41', '00', '00', '40', '00', '00', '00', '00', '22', '00', '00', '00', '00', '00', '13'] arrive x [0, 34, 0, 0, 0, 0, 0, 19] y [0, 5, 0, 0, 0, 0, 0, 1]
[1 line of game data left out]
  0 .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  1 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 12 06 .. 0a 12 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  2 3a 3a 06 .. .. .. .. .. 0a 3a 3a 3a 3a 3a 3a 3a 3a 12 06 .. 0a 12 3a 3a 3a 3a 3a 3a 06 .. .. .. .. .. .. .. .. 0a 3a 3a
  3 3a 3a 06 .. .. .. .. .. .. 0a 3a 3a 3a 3a 3a 3a 3a 12 06 .. 0a 12 3a 3a 3a 3a 3a 3a 06 .. .. .. .. .. .. .. .. 0a 3a 3a
  4 3a 3a 06 .. .. .. .. .. .. .. 0a 3a 3a 3a 3a 3a 12 06 .. .. .. 0a 12 3a 3a 3a 3a 3a 06 .. .. .. .. .. .. .. .. 0a 3a 3a
  5 3a 3a 06 .. .. .. .. .. .. .. 0a 3a 3a 3a 3a 12 06 .. .. .. .. .. 0a 12 3a 3a 3a 3a 06 .. .. .. .. .. .. .. .. 0a 3a 3a
  6 3a 3a 06 .. 1c .. .. .. .. .. 0a 3a 3a 3a 12 06 .. .. .. .. .. .. .. 0a 12 3a 3a 3a 06 .. .. .. .. .. 19 .. .. 0a 3a 3a
  7 3a 3a 3a 3a 3a 3a 3a 06 .. .. 0a 3a 3a 3a 12 06 .. .. .. .. .. .. .. 0a 12 3a 3a 3a 06 .. .. 0a 3a 3a 3a 3a 3a 3a 3a 3a
  8 3a 3a 3a 3a 3a 3a 3a 06 .. .. 0a 3a 3a 3a 12 06 .. .. .. .. .. .. .. 0a 12 3a 3a 3a 06 .. .. 0a 3a 3a 3a 3a 3a 3a 3a 3a
  9 3a 3a 3a 3a 3a 3a 3a 06 .. .. 0a 3a 3a 3a 06 .. .. .. .. .. .. .. .. .. 0a 3a 3a 3a 06 .. .. 0a 3a 3a 3a 3a 3a 3a 3a 3a
 10 3a 3a 3a 3a 3a 3a 3a 2d 2d 2d 2d 3a 3a 3a 2d 2d 2d 2d 2d 2d 2d 2d 2d 2d 2d 3a 3a 3a 2d 2d 2d 2d 3a 3a 3a 3a 3a 3a 3a 3a
 11 3a 3a 3a 3a 3a 3a 3a 06 .. .. 0a 3a 3a 3a 06 .. .. .. .. .. .. 84 .. .. 0a 3a 3a 3a 06 .. .. 0a 3a 3a 3a 3a 3a 3a 3a 3a
 12 3a 3a 06 .. .. .. .. .. .. .. 0a 3a 3a 3a 06 .. .. .. .. .. .. .. .. .. 0a 3a 3a 3a 06 .. .. .. 0a 3a 3a 3a 3a 3a 3a 3a
 13 3a 3a 06 .. .. .. .. .. .. .. 0a 3a 3a 3a 06 .. .. .. .. .. .. .. .. .. 0a 3a 3a 3a 3a 06 .. .. .. 0a 3a 3a 3a 3a 3a 3a
 14 3a 3a 06 .. .. .. .. 84 .. .. 0a 3a 3a 3a 06 .. .. .. .. .. .. .. .. .. 0a 3a 3a 3a 3a 3a 06 .. .. .. .. 0a 3a 3a 3a 3a
 15 3a 3a 06 .. .. .. .. .. .. .. 0a 3a 3a 3a 3a 3a 06 .. .. .. .. .. 0a 3a 3a 3a 3a 3a 3a 3a 06 .. 84 .. .. 0a 3a 3a 3a 3a
 16 3a 3a 06 .. .. .. .. .. .. .. 0a 3a 3a 3a 3a 3a 06 .. .. .. .. .. 0a 3a 3a 3a 3a 3a 3a 06 .. .. .. .. .. 0a 3a 3a 3a 3a
 17 3a 3a 06 .. 84 .. .. .. .. .. 0a 3a 3a 3a 3a 3a 06 .. 84 .. .. .. 0a 3a 3a 3a 3a 06 .. .. .. .. .. .. 0a 3a 3a 3a 3a 3a
 18 3a 3a 06 .. .. .. .. .. .. .. 0a 3a 3a 3a 3a 3a 06 .. .. .. .. .. 0a 3a 
… 21 more lines
```

</details>

**09:03 Opus thinks**

> The Piranha Tank route is ruled out: re-checked, it comes out about 200 frames slower than the 4.0 skip. I'm checking the polisher next.

**09:03 Runs Bash**

```sh
cd /tmp/h; date; sed -n '/== wide2/,$p' lns.log | tail -8; tail -1 refresh.log | cut -c1-60; cd /w/project && lab commit "4:21.80: head start during loads, lag rooms polished in place, core patch" | tail -1
```

<details><summary>Result</summary>

```text
Sat Dec 26 02:03:49 MST 2026
== wide2
c.a 1030 -> 1026 (from frame 910, w500 k2, rejoined) 76s try 19
4.0 642 -> 641 (from frame 150, w500 k2, rejoined) 6s try 2
c.9 done 1048 frames, won 0 tries 21
0.0 done 138 frames, won 0 tries 47
4.0 641 -> 640 (from frame 270, w180 k2, rejoined) 14s try 9
4.0 640 -> 639 (from frame 70, w180 k1, rejoined) 28s try 14
c.3 done 1101 frames, won 0 tries 19
film [[455, 477], [570, 699], [1300, 1488], [1576, 1865], [1
saved 7bf27b4 (146 files changed, 5745 insertions(+), 641 deletions(-))
```

</details>

**09:04 Opus thinks**

> Committed. The stove room still varies between attempts, and the clip shows 4 wasted frames after the push, so I'm looking into that search next.

**09:04 Runs Bash**

```sh
cat /w/project/harness/stove.py; cd /tmp/h; ./py - <<'E'
from runopt import *
s,at=snapshot('5.2'); q=best('5.2'); load(s)
for i,b in enumerate(q):
    frame(b)
    if i>=430 and i<476: f=feat(); print(i,name(b),'x',f[0],'y',f[1],'v',f[2],f[3],'st',f[4],'f',f[7],end=' | ')
print(len(q))
E
```

<details><summary>Result</summary>

```text
"""Granny's Stove without the switch: run over the sealed box, drop down its right side so that Gomez stands inside the
wall, and let the crouch slide him in to the door."""
from runopt import *
def solve_stove(bm, s, seed=0, width=500, tick=None):
    t0 = time.time(); rng = np.random.default_rng(seed); load(s); n = 0
    while loading() and n < 10: frame(0); n += 1
    s1 = save(); D = field.Field([(50, 16), (51, 16)], vx=2); A = [mask(a) for a in ('R', 'RB', '.', 'B', 'L', 'LB')]
    b1 = lambda f: (f[:, 0] >> 4) * 4096 + (f[:, 1] >> 4); b1.cap = max(5, width // 30); hp = r16(0xa5d6)
    r = bm.run(s1, A, lambda f: -np.minimum(D(f), 3e4) + np.abs(f[:, 2]) * 1.0 + rng.random(len(f)) * 3, lambda f: (f[:, 4] == 0) & (f[:, 1] == 240) & (f[:, 0] >= 775) & (f[:, 2] >= 1), maxsteps=260, k=2, width=width, bucket=b1, tick=tick,
               prune=lambda f: (f[:, 4] == 15) | (f[:, 12] < max(hp - 1, 1)), collect=60, linger=6)
    if not r: return None
    r.sort(key=lambda z: len(z[0]) - int(z[2][0]) // 2); print('on the box', [(len(q), int(f[0]), int(f[12])) for q, _, f in r[:4]], f'{time.time()-t0:.0f}s', flush=True)
    A = [mask(a) for a in ('R', '.', 'LR', 'L', 'RB')]
    def sc(f):
        x, y = f[:, 0], f[:, 1]; return -np.abs(x - 838) * 0.4 + (y > 244) * ((x >= 832) & (x <= 838)) * 30 + (y > 256) * ((x >= 832) & (x <= 837)) * 30 + (f[:, 7] == 0) * 2 + rng.random(len(f)) * 3
    b2 = lambda f: (((f[:, 0] * 400 + f[:, 1]) * 8 + f[:, 2] + 4) * 32 + np.minimum(f[:, 6], 31)) * 2 + f[:, 7]; b2.cap = 1
    r = bm.run([(b, q) for q, b, f in r[:60]], A, sc, lambda f: (f[:, 4] == 0) & (f[:, 1] == 272) & (f[:, 0] >= 828) & (f[:, 0] <= 837) & (f[:, 7] == 0), maxsteps=90, k=1, width=2000, bucket=b2, tick=tick,
               prune=lambda f: (f[:, 4] == 15) | (f[:, 0] > 860) | (f[:, 1] > 290), collect=8, linger=8)
    if not r: print('no clip', f'{time.time()-t0:.0f}s'); return None
    out = []
    for q, b, f in r:
        load(b); q = bytes([0] * n) + q
        def do(k, m=1):
            nonlocal q
            for _ in range(m): frame(mask(k)); q += bytes([mask(k)])
        do('D'); m = 0
        if r16(0xc612) != 3: do('D')
        while m < 40 and s16(0x8042) + s16(0xc626) > 815: do('.'); m += 1
        for _ in range(4):
            if here() == 0x52: do('D')
        if here() == 0x90: out.append((len(q), q))
    if not out: print('clip, but no door'); return None
    out.sort(); print('through the door after', out[0][0], f'{time.time()-t0:.0f}s', flush=True); return out[0][1]
if __name__ == '__main__':
    procs = int(sys.argv[1]); s, at = snapshot('5.2'); bm = Beam(2000, 6, procs); nm = 'Stove faster'; live.search_begin(nm, 'straight over the box and in through its side'); w = 0
    for sd in [int(x) for x in sys.argv[2].split(',')]:
        q = solve_stove(bm, s, sd, tick=lambda a, f: live.search_tick(nm, a, f))
        if q: g = record('5.2', q, f'stove s{sd}', steps=to_steps(s, q)); w += g; print('seed', sd, len(q), 'frames', 'BEST' if g else '', flush=True)
    bm.close(); live.search_end(nm, f'{w} frames faster' if w else 'nothing faster')
430 . x 790 y 235 v 2 2 st 2 f 0 | 431 R x 792 y 237 v 2 2 st 2 f 0 | 432 R x 794 y 239 v 2 2 st 2 f 0 | 433 R x 796 y 240 v 2 0 st 0 f 0 | 434 R x 798 y 240 v 2 0 st 0 f 0 | 435 L x 800 y 240 v 2 0 st 0 f 1 | 436 . x 802 y 240 v 2 0 st 0 f 1 | 437 . x 803 y 240 v 1 0 st 0 f 1 | 438 RB x 804 y 240 v 1 0 st 1 f 0 | 439 RB x 805 y 236 v 1 -4 st 1 f 0 | 440 L x 805 y 234 v 0 -2 st 2 f 1 | 441 R x 806…
… 1 more lines
```

</details>

**09:04 Opus thinks**

> The trace shows two sources of waste: he slides back 4 frames after the push, and the push repeats twice when his foot stays near the seam. The search only targeted the earliest landing, so I'm changing its goal to landing plus slide.

**09:04 Runs Bash**

```sh
cat > /w/project/harness/stoveend.py <<'E'
"""stoveend.py <procs> <from frame> <width> <seeds>: the end of Granny's Stove again, frame by frame. What counts is the landing inside the wall
plus the slide that is left (1 pixel a frame down to x 815), so the pushes of the ledge code are worth more than an early landing."""
from runopt import *
procs, a, W = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); s, at = snapshot('5.2'); bm = Beam(W, 8, procs); nm = 'Stove, the clip'; live.search_begin(nm, 'deeper into the wall, less to slide'); won = 0
for sd in [int(x) for x in sys.argv[4].split(',')]:
    t0 = time.time(); q = best('5.2'); load(s); run(q[:a]); s1 = save(); rng = np.random.default_rng(sd); live.shot(picture(), at + a, '5.2', 'the clip into the stove')
    A = [mask(x) for x in ('R', '.', 'LR', 'L', 'RB', 'LB', 'B')]
    def sc(f):
        x, y = f[:, 0].astype(float), f[:, 1].astype(float); inwall = (y > 244) & (x >= 820) & (x <= 838)
        before = np.where(x <= 839, x - 839, (839 - x) * 1.5) - np.maximum(0, y - 246) * (x < 800) * 0.5 - np.maximum(0, 236 - y) * 0.25
        return np.where(inwall, 40 + (y - 244) * 0.5 + (838 - x) * 3, before) + (f[:, 7] == 0) * 1.0 + rng.random(len(f)) * 2
    b2 = lambda f: (((f[:, 0] * 400 + f[:, 1]) * 8 + f[:, 2] + 4) * 32 + np.minimum(f[:, 6], 31)) * 2 + f[:, 7]; b2.cap = 1 + sd % 2
    r = bm.run(s1, A, sc, lambda f: (f[:, 4] == 0) & (f[:, 1] == 272) & (f[:, 0] >= 816) & (f[:, 0] <= 837) & (f[:, 7] == 0), maxsteps=len(q) - a - 10, k=1, width=W, bucket=b2, tick=lambda x, f: live.search_tick(nm, x, f),
               prune=lambda f: (f[:, 4] == 15) | (f[:, 0] > 860) | (f[:, 1] > 290) | (f[:, 12] < 1), collect=400, linger=14)
    out = []
    for iq, b, f in sorted(r or [], key=lambda z: len(z[0]) + int(z[2][0]) - 815)[:60]:
        for d in ('D', 'RD', 'LRD'):
            load(b); u = q[:a] + iq
            def do(k):
                global u
                frame(mask(k)); u += bytes([mask(k)])
            do(d); m = 0
            if r16(0xc612) != 3: do(d)
            while m < 40 and s16(0x8042) + s16(0xc626) > 815: do('.'); m += 1
            for _ in range(4):
                if here() == 0x52: do('D')
            if here() == 0x90: out.append((len(u), int(f[0]), len(iq), u))
    if out:
        out.sort(key=lambda z: z[0]); n, x, l, u = out[0]; g = record('5.2', u, f'stove end s{sd}', steps=to_steps(s, u)); won += g
        print('seed', sd, 'lands at', a + l, 'x', x, 'through the door after', n, 'BEST' if g else '', f'{time.time()-t0:.0f}s', flush=True)
    else: print('seed', sd, 'nothing', len(r or []), f'{time.time()-t0:.0f}s', flush=True)
bm.close(); live.search_end(nm, f'{won} frames faster' if won else 'nothing faster')
E
cd /tmp/h; timeout 110 ./py /w/project/harness/stoveend.py 3 425 2500 0,1
```

<details><summary>Result</summary>

```text
seed 0 lands at 470 x 833 through the door after 490 BEST 51s
seed 1 lands at 470 x 834 through the door after 491  47s
Shell cwd was reset to /w/project
```

</details>

**09:06 Opus**

**496 → 490.** The search now lands at 833 and slides from there. Starting it further back, so it can also choose the height he falls from:

**09:06 Runs Bash**

```sh
cd /tmp/h; (nohup bash -c './py /w/project/harness/stoveend.py 3 398 3500 2,3,4; ./py /w/project/harness/stoveend.py 3 360 3500 5,6' > stoveend.log 2>&1 &); sleep 57; cat stoveend.log; sed -n '/== wide2/,$p' lns.log | tail -4
```

<details><summary>Result</summary>

```text
seed 2 nothing 0 0s
seed 3 nothing 0 0s
seed 4 nothing 0 0s
seed 5 nothing 0 0s
seed 6 nothing 0 0s
4.1 868 -> 865 (from frame 740, w180 k2, rejoined) 49s try 20
c.8 done 1045 frames, won 0 tries 12
4.1 865 -> 864 (from frame 500, w180 k1, rejoined) 114s try 45
4.1 done 864 frames, won 5 tries 46
Shell cwd was reset to /w/project
```

</details>

**09:07 Runs Bash**

```sh
cd /tmp/h; sed -i "s/| (f\[:, 1\] > 290) | (f\[:, 12\] < 1), collect=400/| ((f[:, 1] > 290) \& (f[:, 0] > 800)) | (f[:, 1] > 400) | (f[:, 12] < 1), collect=400/" /w/project/harness/stoveend.py; (nohup bash -c './py /w/project/harness/stoveend.py 3 396 3500 2,3,4; ./py /w/project/harness/stoveend.py 3 360 3500 5,6' > stoveend.log 2>&1 &); sleep 56; cat stoveend.log; date
```

<details><summary>Result</summary>

```text
Sat Dec 26 02:08:20 MST 2026
Shell cwd was reset to /w/project
```

</details>

**09:08 Runs Bash**

```sh
sleep 55; cat /tmp/h/stoveend.log; sed -n '/== wide2/,$p' /tmp/h/lns.log | tail -3
```

<details><summary>Result</summary>

```text
seed 2 lands at 468 x 832 through the door after 487 BEST 110s
c.3 done 1101 frames, won 0 tries 52
c.a 1026 -> 1022 (from frame 210, w180 k2, rejoined) 10s try 1
e.1 done 694 frames, won 0 tries 17
```

</details>

**09:09 Opus**

**487** now, nine frames off this room in ten minutes, and the Gondola dropped to 1,022. I'm also trimming the number of workers so I stay inside the 6 threads I'm allowed.

**09:09 Runs Bash**

```sh
cd /tmp/h; pkill -f wide.sh; pkill -f lns.py; sleep 0.3; (nohup ./wide.sh 2 120 60 300 c.a 4.0 4.1 c.9 c.3 c.0 c.8 >/dev/null 2>&1 &); sleep 50; cat stoveend.log; sed -n '/== wide2/,$p' lns.log | tail -2; uptime | sed 's/.*load/load/'
```

<details><summary>Result</summary>

```text
seed 2 lands at 468 x 832 through the door after 487 BEST 110s
c.a 1026 -> 1022 (from frame 210, w180 k2, rejoined) 10s try 1
e.1 done 694 frames, won 0 tries 17
load average: 12.75, 13.54, 14.95
Shell cwd was reset to /w/project
```

</details>

**09:10 Runs Bash**

```sh
cd /tmp/h; cat > q3.sh <<'E'
#!/bin/bash
cd /tmp/h; while pgrep -f stoveend.py >/dev/null; do sleep 2; done
./py /w/project/harness/runopt.py 4.1 --width 1500 --procs 4 --seeds 11 >> big3.log 2>&1
./py /w/project/harness/runopt.py 4.0 --width 1500 --procs 4 --seeds 11,12 >> big3.log 2>&1
E
chmod +x q3.sh; (nohup ./q3.sh >/dev/null 2>&1 &); sleep 45; cat stoveend.log; sed -n '/== wide2/,$p' lns.log | tail -3; date
```

<details><summary>Result</summary>

```text
seed 2 lands at 468 x 832 through the door after 487 BEST 110s
seed 3 lands at 470 x 833 through the door after 489  87s
c.3 done 1101 frames, won 0 tries 52
c.a 1026 -> 1022 (from frame 210, w180 k2, rejoined) 10s try 1
e.1 done 694 frames, won 0 tries 17
Sat Dec 26 02:11:28 MST 2026
Shell cwd was reset to /w/project
```

</details>

**09:11 Opus**

While those run, the report generator, so every number comes from the data:

**09:11 Runs Bash**

```sh
cat > /tmp/h/mkreport.py <<'E'
import json,sys
from extract import *
import route
T='/w/project/tas.txt'; rj=json.load(open('/w/project/site/data/runs.json')); runs=rj if isinstance(rj,list) else rj['runs']; last=runs[-1]; se=json.load(open('/w/project/site/data/search.json'))
fmt_t=lambda s: f'{int(s//60)}:{s%60:05.2f}'
c=cut(T); play={k:len(q) for k,_,_,q,_,_ in c}; ids=[k for k,*_ in c]
N={'1.0':'New game, straight through the front door.','0.0':'Up the stairs to the kitchen door.','5.0':'Past the cups to the right.',
'5.2':'Along the tables and up the stairs, onto the sealed stove, through its right side to the door. Takes a hit on the way: he needs to be on one heart for the next room.',
'9.0':'Down the shaft, over the checkpoint on his knees, onto the platform, crushed. Respawns and jumps out through the ceiling. Includes the "life lost" screen.',
'4.0':'Up the chain to the switch, back down, through the gate, up on the right.','4.1':'Switch behind the left chains, then through the middle and over the top to the gate.',
'4.2':'Straight up the chain into the side room.','4.8':'Speed shoes, then right along the ledge.','4.2b':'Drops out next to the door.','4.3':'Down the steps.','4.4':'A fall of 98 tiles. The lag is in the coins.',
'c.0':'At top speed nearly all the way.','c.2':'Down a shaft.','c.3':'Loses about 1.5 seconds to one gap: the flail in it turns on a fixed clock, and a hit would cost the shoes.','c.5':'A fall of 150 tiles.','c.6':'At top speed nearly all the way.','c.8':'','c.9':'','c.a':'Across the water without swimming.','e.0':'','e.1':'At top speed from door to door.','e.2':'Eight stomps, see below.'}
rooms=['| | Room | Total (frames) | Seconds | In control (frames) | |','|---|---|---:|---:|---:|---|']
for i,(z,k) in enumerate(zip(last['rooms'],ids),1): rooms.append(f"| {i} | {z['name']} | {z['frames']} | {z['frames']/59.92:.2f} | {play.get(k,'')} | {N.get(k,'')} |")
load(START); n=0
d=parse(open(T).read())+[0]*150; ent=None; lasthit=None
for i,b in enumerate(d):
    frame(b)
    if here()==0xe2:
        if ent is None and not loading(): ent=i
        if ent is not None and lasthit is None and s16(0xc5ae)<0: lasthit=i-ent
hist=['| Time | Frame | Worked | What made it faster |','|---|---:|---|---|']+[f"| {fmt_t(r['seconds'])} | {r['frame']} | {r['workedSeconds']//3600} h {r['workedSeconds']%3600//60:02d} min | {r['what']} |" for r in runs]
a,b_=runs[0],last; ra={}; rb={}
for z in a['rooms']: ra[z['name']]=ra.get(z['name'],0)+z['frames']
for z in b_['rooms']: rb[z['name']]=rb.get(z['name'],0)+z['frames']
dif=sorted(((ra.get(k,0)-rb.get(k,0),k) for k in ra),reverse=True)[:6]
hist+=['',f"Between the first run and the last one lie {a['frame']-b_['frame']} frames. The largest parts of that: "+', '.join(f'{k} {v}' for v,k in dif)+'.']
s=open('/tmp/h/report_tmpl.md').read(); sp=json.load(open('/tmp/h/speed.json'))
speed=f"""**Speed.** One process plays {sp['one']:,} frames a second in fast mode, {sp['one']/59.92:.0f} times real time; six of them together {sp['six']:,}. That was measured by replaying the
finished run from memory. In a real search, with snapshots, scoring and sorting, six processes made between 20,000 and 45,000 frames a second.
In all, the searches played {se['frames']/1e6:.0f} million frames in {se['attempts']/1e6:.0f} million attempts, an attempt being one button choice tried from one state."""
hid=open('/tmp/h/hiding.md').read()
for k,v in {'TIME':fmt_t(last['seconds']),'FRAME':f"{last['frame']:,}",'ROOMS':'\n'.join(rooms),'HISTORY':'\n'.join(hist),'SPEED':speed,'HIDING':hid,'LASTHIT':f'{lasthit:,}'}.items(): s=s.replace(f'@@{k}@@',v)
assert '@@' not in s, s[s.index('@@')-50:s.index('@@')+50]
open('/w/project/REPORT.md','w').write(s); print('report written',last['frame'],'last hit',lasthit,'rooms',len(ids))
E
cat > /tmp/h/speedtest.py <<'E'
# replay the finished run as fast as possible, in one process and in six
from tas import *
import time,multiprocessing as mp,json
d=parse(open('/w/project/tas.txt').read())
def go(_):
    load(START); mode(True); t=time.time(); run(d); run(d[:0]); return len(d)/(time.time()-t)
if __name__=='__main__':
    one=max(go(0) for _ in range(3))
    with mp.get_context('fork').Pool(6) as p: six=sum(p.map(go,range(6),chunksize=1))
    print(one,six); json.dump(dict(one=int(one),six=int(six)),open('/tmp/h/speed.json','w'))
E
cd /tmp/h; ./py speedtest.py; cat stoveend.log big3.log 2>/dev/null; tail -1 lns.log
```

<details><summary>Result</summary>

```text
13404.453296987173 38535.72775371245
seed 2 lands at 468 x 832 through the door after 487 BEST 110s
seed 3 lands at 470 x 833 through the door after 489  87s
c.a done 1022 frames, won 0 tries 39
Shell cwd was reset to /w/project
```

</details>

**09:12 Runs Bash**

```sh
cat > /tmp/h/hiding.md <<'E'
Biggest first. The first three are ideas I looked into and could not make work, with what is missing.

* **About 460 frames: leaving the Furnace without dying.** The mid-air jump only needs the "standing on a platform" flag
  to be set when the room starts. The code that clears it is also skipped in the step in which he goes through a door
  (`7C3F4`), so standing on a platform one step before entering the stove's door would do as well as dying. But there is
  nothing in Granny's Stove that counts as a platform. I listed every kind of object that appears there.
* **About 200 frames each: the gates in the Chain Room and Amazing Chains.** He is 2 pixels and 1 pixel short, see above.
* **Up to 48 frames: the flail in the Catacombs.** He has to wait for it. It starts turning when it comes near the screen,
  so arriving earlier does not change what it looks like when he gets there. A way under or over it would.
* **Perhaps 100 frames in all: ordinary running.** Six of the caves are 10 to 45 frames slower than running at top speed
  all the way, and that floor cannot quite be reached. The Chain Room, Amazing Chains and Granny's Stove have no such
  simple floor. The searches were still finding a frame or two there when time ran out, so those three are not optimal.
* **A few frames: doors.** Opening and closing a door counts only every other frame, so after most doors control returns
  on an even frame. Saving one frame in a room is worth two or none. The searches do not know this.
* **Nothing: the logos, the loading and the Judge.** The logos do not look at the pad. The Judge follows his timetable, and
  the last stomp and the check after it are as early as the timetable allows.
E
cd /tmp/h; sleep 20; cat stoveend.log big3.log 2>/dev/null; sed -n '/== wide2/,$p' lns.log | tail -3; date
```

<details><summary>Result</summary>

```text
seed 2 lands at 468 x 832 through the door after 487 BEST 110s
seed 3 lands at 470 x 833 through the door after 489  87s
seed 4 lands at 468 x 833 through the door after 488  82s
c.a 1026 -> 1022 (from frame 210, w180 k2, rejoined) 10s try 1
e.1 done 694 frames, won 0 tries 17
c.a done 1022 frames, won 0 tries 39
Sat Dec 26 02:12:24 MST 2026
Shell cwd was reset to /w/project
```

</details>

**09:12 Opus thinks**

> Before I drop the ideas from that list, I want to recheck the biggest one: leaving the Furnace without dying, by moving left into the wall and landing on a seam I can jump from. Early on I ruled out a chimney wall jump, so I need to confirm exactly what that test covered.

**09:12 Runs Bash**

```sh
cd /tmp/h; cat wj.py | head -40; echo -----; cat wj2.py | head -40; echo; cat w5.py | head -30
```

<details><summary>Result</summary>

```text
# is there any landing on the chimney's left wall? plain breadth-first, nothing thrown away
from first import *; import first
begin('/tmp/h/first.txt'); wait(first.seq); s0=save()
A=[mask(a) for a in ('R','L','.','B','RB','LB')]
fr=np.zeros((len(A),20),np.int32); par=[(s0,b'')]; seen=set(); 
acts=(tas.ctypes.c_uint8*len(A))(*A)
bm.set_parent(0,s0); hist=[b'']; n=1; hits=[]
import time; t=time.time()
for step in range(34):
    f=bm.expand(n,A,1).copy(); keep=[]; nh=[]
    for c in range(len(f)):
        key=(f[c,16],f[c,17])
        if key in seen: continue
        seen.add(key)
        if f[c,4]==0 or (f[c,8]!=9): hits.append((step,hist[c//len(A)]+bytes([A[c%len(A)]]),f[c][:16].tolist()))
        if f[c,1]>84: continue
        keep.append(c)
    print(step,'states',len(keep),'landings',len(hits),'y',f[:,1].min(),f[:,1].max(),flush=True)
    if len(keep)>5000: 
        # keep the ones that can still matter: spread over x, vx, skid
        rng=np.random.default_rng(step); keep=list(rng.permutation(keep)[:5000])
    nh=[hist[c//len(A)]+bytes([A[c%len(A)]]) for c in keep]
    if not keep: break
    bm.commit([(i,c//len(A),A[c%len(A)]) for i,c in enumerate(keep)],1); hist=nh; n=len(keep)
    if time.time()-t>45: break
for h in hits[:12]: print(h[0],' '.join(name(b) for b in h[1]),h[2])
pickle.dump(hits,open('/tmp/h/wj.pkl','wb')); bm.close()
-----
from first import *; import first, collections
begin('/tmp/h/first.txt'); wait(first.seq); s0=save(); bm.close()
print('c69c',r16(0xc69c),'st',r16(0xc612),'801e',r16(0x801e),r16(0x8020),'8042',r16(0x8042),'c626',s16(0xc626),'8044',r16(0x8044),'c628',s16(0xc628),'bounds',[r16(k) for k in (0x8194,0x8196,0x8198,0x819a)])
def go(seq):
    load(s0)
    for i,b in enumerate(seq.split()):
        frame(mask(b)); 
        print(i,b,'x',s16(0x8042)+s16(0xc626),'y',s16(0x8044)+s16(0xc628),'vx',s16(0x8046),'vy',s16(0x8048),'st',r16(0xc612),'jc',s16(0xc69e),'sk',r16(0xc5dc),'face',r16(0xc69c),'8044',r16(0x8044),'| foot types',[r8(0xc664+0x14+i) for i in range(20)] if i in(9,10,11) else '')
go('L L L L L L R R R R R R R R R')

# how early can the first hit come, and does the ledge rhythm then give hits 80 frames apart?
from runopt import *
… 29 more lines
```

</details>

**09:12 Opus thinks**

> That test didn't cover Left and Right pressed together, which the stove clip showed is what produces "facing right while moving left," so I'm repeating it with those combinations.

**09:12 Runs Bash**

```sh
cd /tmp/h; cat > wj3.py <<'E'
from runopt import *
s,at=snapshot('9.0'); load(s)
while loading(): frame(0)
s0=save(); print('start x',feat()[0],'y',feat()[1])
def go(seq,show=True):
    load(s0)
    for i,b in enumerate(seq.split()):
        frame(mask(b)); x=s16(0x8042)+s16(0xc626); y=s16(0x8044)+s16(0xc628)
        if show: print(i,b,'x',x,'y',y,'vx',s16(0x8046),'vy',s16(0x8048),'st',r16(0xc612),'f',r16(0xc69c),'win',r16(0xc65c),r16(0xc65e),end=' | ')
        if r16(0xc612)==0: print('LANDED at',i,x,y); return
    print()
go('L L L L L L LR LR LR LR LR LR LR LR LR LR LR LR LR LR')
bm=Beam(6000,10,3); A=[mask(a) for a in ('L','R','LR','.','LB','RB','LRB','B')]
rng=np.random.default_rng(0)
sc=lambda f:-np.abs(f[:,0]-104.0)*2+(f[:,7]==0)*2+rng.random(len(f))*6
b=lambda f:(((f[:,0]*400+f[:,1])*8+f[:,2]+4)*32+np.minimum(f[:,6],31))*2+f[:,7]; b.cap=2
r=bm.run(s0,A,sc,lambda f:(f[:,4]==0)&(f[:,1]<150)&(f[:,10]==0),maxsteps=44,k=1,width=6000,bucket=b,prune=lambda f:(f[:,4]==15),collect=60,linger=6); bm.close()
print('landings on the wall:',len(r or []))
for q,bl,f in (r or [])[:6]: print(len(q),' '.join(name(z) for z in q),'x',f[0],'y',f[1],'vx',f[2],'face',f[7])
E
timeout 58 ./py wj3.py; cat stoveend.log | tail -2; cat big3.log 2>/dev/null
```

<details><summary>Result (failed)</summary>

```text
Exit code 1
start x 112 y 16
0 L x 111 y 16 vx -1 vy 0 st 2 f 1 win 5 0 | 1 L x 110 y 16 vx -1 vy 0 st 2 f 1 win 5 0 | 2 L x 109 y 16 vx -1 vy 0 st 2 f 1 win 5 0 | 3 L x 108 y 17 vx -1 vy 1 st 2 f 1 win 5 0 | 4 L x 106 y 18 vx -2 vy 1 st 2 f 1 win 5 0 | 5 L x 106 y 20 vx 0 vy 2 st 2 f 1 win 5 0 | 6 LR x 106 y 22 vx 0 vy 2 st 2 f 0 win 5 0 | 7 LR x 106 y 24 vx 0 vy 2 st 2 f 0 win 5 0 | 8 LR x 106 y 26 vx 0 vy 2 st 2 f 0 win 5 …
landings on the wall: 80
32 B . B . RB RB L B LR . LB LB L LRB L B . B RB R LB R B LR RB LR B R . LB L LRB x 121 y 112 vx 2 face 0
32 RB LRB . L B LRB R LR LB . RB RB B B B . . R B . . . . B R LB LR LRB B LB LRB B x 121 y 112 vx 2 face 0
32 RB LRB . L B LRB R LR LB . RB RB B B B . . R B . . . . B R LB LR LRB B LR B RB x 121 y 112 vx 2 face 0
32 LRB LR R R RB LRB . LR . L LB LB B . L . RB . B B B R B . R LB L B LRB . B . x 121 y 112 vx 2 face 0
32 RB LRB LB LRB LB L . . R B B . . R LRB L LB . L LB LR B B B L L . LB . . B R x 122 y 112 vx 1 face 0
32 LRB B LRB R . RB . RB LRB L R B L LB . . B B B B R L LB B B . LRB B B B . RB x 122 y 112 vx 1 face 0
seed 3 lands at 470 x 833 through the door after 489  87s
seed 4 lands at 468 x 833 through the door after 488  82s
```

</details>

**09:14 Opus thinks**

> The wall landing in the Furnace shaft fails by exactly 1 px at speed 2, so shoes would cost more than they save. I'm checking the skid's speed table to see whether speed 2 is really the limit there.

**09:14 Runs Bash**

```sh
cd /tmp/h; n=$(grep -n "^07d724" dis.txt | cut -d: -f1); sed -n "$n,$((n+108))p" dis.txt; python3 -I -c "
r=open('/w/rom/addams.bin','rb').read(); print('skid speeds',list(r[0x7d836:0x7d836+48])); print('icy',list(r[0x7d866:0x7d866+48]))"; grep -n "c5dc" dis.txt; cat stoveend.log | tail -2
```

<details><summary>Result</summary>

```text
[76 lines of game data left out]

; <- 7c0fa
[31 lines of game data left out]
skid speeds [0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 1, 1, 2, 1, 2, 1, 2, 2, 2, 2, 3, 2, 3, 2, 3, 3, 3, 3, 4, 3, 4, 3, 4, 4, 4, 4, 4, 3, 4, 3, 4, 4, 4, 4]
icy [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1]
[25 lines of game data left out]
seed 4 lands at 468 x 833 through the door after 488  82s
seed 5 lands at 468 x 834 through the door after 488  117s
Shell cwd was reset to /w/project
```

</details>

**09:14 Opus thinks**

> The skid table tops out at 4 px a frame for indices 32–47, but those only apply after touching ice (tile 0x4D), which multiplies the skid counter by four. I'm checking whether any ice sits on the route.

**09:14 Runs Bash**

```sh
cd /tmp/h; ./py items.py 4d | cut -c1-120; cat stoveend.log | tail -2; cat big3.log 2>/dev/null; sed -n '/== wide2/,$p' lns.log | tail -3; date
```

<details><summary>Result</summary>

```text
5.3 255x14 4d@1,0 4d@2,0 4d@3,0 4d@4,0 4d@5,0 4d@6,0 4d@7,0 4d@8,0 4d@9,0 4d@10,0 4d@11,0 4d@12,0 4d@13,0 4d@14,0 4d@15,
5.4 255x14 4d@1,0 4d@2,0 4d@3,0 4d@4,0 4d@5,0 4d@6,0 4d@7,0 4d@8,0 4d@9,0 4d@10,0 4d@11,0 4d@12,0 4d@13,0 4d@14,0 4d@15,
5.5 255x14 4d@1,0 4d@2,0 4d@3,0 4d@4,0 4d@5,0 4d@6,0 4d@7,0 4d@8,0 4d@9,0 4d@10,0 4d@11,0 4d@12,0 4d@13,0 4d@14,0 4d@15,
5.6 255x14 4d@1,0 4d@2,0 4d@3,0 4d@4,0 4d@5,0 4d@6,0 4d@7,0 4d@8,0 4d@9,0 4d@10,0 4d@11,0 4d@12,0 4d@13,0 4d@14,0 4d@15,
5.7 222x15 4d@1,0 4d@2,0 4d@3,0 4d@4,0 4d@5,0 4d@6,0 4d@7,0 4d@8,0 4d@9,0 4d@10,0 4d@11,0 4d@12,0 4d@13,0 4d@14,0 4d@15,
5.8 16x47 4d@1,5 4d@2,5 4d@3,6 4d@4,7 4d@5,8 4d@6,9 4d@7,10 4d@8,11 4d@9,12 4d@10,12 4d@14,19 4d@13,20 4d@14,20 4d@12,21
5.9 17x14 4d@1,12 4d@2,12 4d@3,12 4d@4,12 4d@5,12 4d@6,12 4d@7,12 4d@8,12 4d@9,12 4d@10,12 4d@11,12 4d@12,12 4d@13,12 4d
5.c 17x14 4d@0,6 4d@1,6 4d@0,7 4d@1,7 4d@2,7 4d@3,7 4d@0,8 4d@1,8 4d@2,8 4d@3,8 4d@4,8 4d@0,9 4d@1,9 4d@2,9 4d@3,9 4d@4,
e.e 128x128 4d@95,3 4d@79,43 4d@49,81
e.f 128x128 4d@95,3 4d@79,43 4d@49,81
seed 4 lands at 468 x 833 through the door after 488  82s
seed 5 lands at 468 x 834 through the door after 488  117s
4.0 done 639 frames, won 0 tries 26
4.1 864 -> 863 (from frame 740, w180 k2, rejoined) 22s try 6
4.1 863 -> 859 (from frame 160, w300 k2, rejoined) 55s try 11
Sat Dec 26 02:14:46 MST 2026
Shell cwd was reset to /w/project
```

</details>

**09:15 Opus thinks**

> No ice on the route and the skid counter resets at each door, so the speed 2 wall jump really is 1 px short. I'm testing the speed 3 claim by hand in practice before it goes in the report.

**09:15 Runs Bash**

```sh
cd /tmp/h; cat > wj4.py <<'E'
from runopt import *
s,at=snapshot('9.0'); load(s)
while loading(): frame(0)
w16(0xa5dc,3); w16(0xa5da,0xfffd); s0=save()
bm=Beam(3000,10,2); A=[mask(a) for a in ('L','R','LR','.','LB','RB','LRB','B')]; rng=np.random.default_rng(0)
b=lambda f:(((f[:,0]*400+f[:,1])*8+f[:,2]+4)*32+np.minimum(f[:,6],31))*2+f[:,7]; b.cap=2
r=bm.run(s0,A,lambda f:-np.abs(f[:,0]-104.0)*2+(f[:,7]==0)*2-f[:,1]*0.5+rng.random(len(f))*6,lambda f:(f[:,8]<<4|f[:,9])==0x40,maxsteps=60,k=1,width=3000,bucket=b,prune=lambda f:(f[:,4]==15)|(f[:,1]>110)); bm.close()
if r:
    q=r[0]; load(s0); print('through the ceiling after',len(q))
    for i,z in enumerate(q): frame(z); f=feat(); print(i,name(z),'x',f[0],'y',f[1],'v',f[2],f[3],'st',f[4],'face',f[7],end=' | ')
else: print('no way at speed 3')
E
timeout 58 ./py wj4.py; tail -1 stoveend.log
```

<details><summary>Result</summary>

```text
no way at speed 3
seed 5 lands at 468 x 834 through the door after 488  117s
Shell cwd was reset to /w/project
```

</details>

**09:15 Runs Bash**

```sh
cd /tmp/h; sed -e "s/lambda f:(f\[:,8\]<<4|f\[:,9\])==0x40,maxsteps=60/lambda f:(f[:,4]==0)\&(f[:,1]<100),maxsteps=44/" -e "s/through the ceiling after/lands on the wall after/" -e "s/no way at speed 3/no landing at speed 3/" wj4.py > wj5.py; timeout 58 ./py wj5.py | cut -c1-1800
```

<details><summary>Result</summary>

```text
no landing at speed 3
Shell cwd was reset to /w/project
```

</details>

**09:15 Opus thinks**

> The shaft is too narrow even with shoes, so the Furnace stays as it is, and since my gate numbers in the report rely on the same reading, I'm measuring them directly.

**09:16 Runs Bash**

```sh
cd /tmp/h; cat > gatemin.py <<'E'
# how close can he get to the closed gates, over many random inputs? (placed next to them by hand, not part of any run)
from runopt import *
def place(key,x,y):
    s,at=snapshot(key); load(s); run([0]*10)
    for i in range(80):
        w16(0xc6a6,100); w16(0x8042,max(0,min(x-128,40*16-256))); w16(0x8044,max(0,min(y-90,39*16-224))); w16(0xc626,(x-s16(0x8042))&0xffff); w16(0xc628,(y-s16(0x8044))&0xffff); w16(0x8048,0); w16(0xc612,0); frame(0)
    w16(0xc6a6,900); w16(0xa5d6,5); return save()
rnd=random.Random(1)
for key,x,y,sgn in (('4.1',470,20,-1),('4.0',380,512,1)):
    for sp in (2,3):
        s=place(key,x,y); load(s); w16(0xa5dc,sp); w16(0xa5da,(-sp)&0xffff); s=save(); ext=-9999; land={}
        for t in range(1500):
            load(s); n=0
            while n<70:
                b=mask(rnd.choice(('L','L','LR','LB','LRB','.','R') if sgn<0 else ('R','R','LR','RB','LRB','.','L'))); m=rnd.choice((1,1,2,3,6,12)); n+=m
                for _ in range(m):
                    frame(b); f=feat(); 
                    if f[11]==0 or f[4]==15: break
                    if (f[1]<70 if key=='4.1' else 470<f[1]<=512): ext=max(ext,sgn*int(f[0]))
        print(key,'speed',sp,'closest x',sgn*ext,'gate column 432..447')
E
timeout 58 ./py gatemin.py; tail -1 stoveend.log; sed -n '/== wide2/,$p' lns.log | tail -2
```

<details><summary>Result</summary>

```text
4.1 speed 2 closest x 441 gate column 432..447
4.1 speed 3 closest x 440 gate column 432..447
4.0 speed 2 closest x 391 gate column 432..447
4.0 speed 3 closest x 391 gate column 432..447
seed 6 lands at 469 x 832 through the door after 488  115s
c.9 1047 -> 1046 (from frame 220, w300 k2, rejoined) 27s try 8
c.9 1046 -> 1044 (from frame 100, w180 k2, rejoined) 42s try 11
Shell cwd was reset to /w/project
```

</details>

**09:17 Opus thinks**

> In Amazing Chains he stops 3 px short (441 against 438 needed), and in the Chain Room 2 px short (391 against 393). I'm correcting both figures in the report and adding what I learned about the Furnace wall.

**09:17 Runs Bash**

```sh
python3 -I - <<'E'
p='/tmp/h/report_tmpl.md'; s=open(p).read()
i=s.index("* **The gates in the Chain Room"); j=s.index("* **The sword.**")
s=s[:i]+"""* **The gates in the Chain Room and Amazing Chains.** Both rooms send him to a switch and back, about 200 frames each.
  The stove trick fails on them because these gates reach the ceiling: there is no upper corner to drift in at. In the
  Chain Room he comes to a stop 2 pixels before the point where the game would start pushing him through, in Amazing
  Chains 3 pixels. I went through everything in the program that changes his position and found nothing that closes that.
* **A wall jump out of the Furnace.** If he moves left into a wall while facing right (Left and Right together), his foot
  can land on a seam inside it, and he can jump from there. In the entry shaft that would make the death unnecessary. At
  2 pixels a frame his foot stops 1 pixel before the wall. At 3 it would reach, but the shaft is too narrow to get to that
  speed: I gave him the shoes by hand, outside the run, and he still did not land.
* **Shoes before the kitchen.** There is a pair four doors from the entrance hall. The way there and back takes about 1,280
  frames by my estimate and would save about 900.
"""+s[j:]
s=s.replace("""* **The SNES wall clip.** It needs 4 pixels a frame, from two pairs of shoes. The Mega Drive version stops at 3, and at 3
  a flat wall is one pixel out of reach.
""","""* **The SNES wall clip.** It needs 4 pixels a frame, from two pairs of shoes. The Mega Drive version stops at 3, and that is
  not enough to get into a flat wall.
""")
open(p,'w').write(s)
p='/tmp/h/hiding.md'; s=open(p).read(); s=s.replace("He is 2 pixels and 1 pixel short, see above.","He is 2 and 3 pixels short, see above."); open(p,'w').write(s)
E
cd /tmp/h; date; cat big3.log 2>/dev/null; sed -n '/== wide2/,$p' lns.log | tail -4; pgrep -af "suffix|runopt|lns.py|stove" | awk '{print $4,$5,$6,$7,$8,$9}' | sort | uniq -c
```

<details><summary>Result</summary>

```text
Sat Dec 26 02:17:08 MST 2026
4.1 done 853 frames, won 11 tries 32
c.9 1048 -> 1047 (from frame 70, w300 k2, rejoined) 16s try 2
c.9 1047 -> 1046 (from frame 220, w300 k2, rejoined) 27s try 8
c.9 1046 -> 1044 (from frame 100, w180 k2, rejoined) 42s try 11
      3 /w/project/harness/lns.py c.9 --secs 120 --procs 2
      5 /w/project/harness/runopt.py 4.1 --width 1500 --procs 4
Shell cwd was reset to /w/project
```

</details>

**09:17 Opus**

Amazing Chains is still dropping fast (869 → **853**), so that's where the time should go. Shifting the workers:

**09:17 Runs Bash**

```sh
cd /tmp/h; pkill -f q3.sh; pkill -f runopt.py; pkill -f wide.sh; pkill -f lns.py; sleep 0.3; echo "== wide3" >> lns.log; (nohup ./wide.sh 3 150 60 300 4.1 4.1 4.0 >/dev/null 2>&1 &); (nohup ./wide.sh 3 120 60 300 c.9 c.a 5.2 c.0 c.3 c.8 c.5 >/dev/null 2>&1 &); sleep 55; sed -n '/== wide3/,$p' lns.log
```

<details><summary>Result</summary>

```text
== wide3
Shell cwd was reset to /w/project
```

</details>

**09:18 Runs Bash**

```sh
sleep 57; sed -n '/== wide3/,$p' /tmp/h/lns.log; date
```

<details><summary>Result</summary>

```text
== wide3
c.9 1044 -> 1042 (from frame 540, w300 k1, rejoined) 108s try 38
Sat Dec 26 02:19:14 MST 2026
```

</details>

**09:19 Runs Bash**

```sh
cd /tmp/h; pkill -f "wide.sh 3 120"; pkill -f "lns.py c\.\|lns.py 5.2"; sleep 0.3; (nohup bash -c './py /w/project/harness/suffix.py c.3 846 2400 1 1 3 40 > sfx_c3b.log 2>&1; ./wide.sh 3 120 60 300 c.a 5.2 c.9 c.0 c.8 c.5 c.3 e.1' >/dev/null 2>&1 &); ./py - <<'E'
# the flail in the Catacombs: where are its balls, frame by frame, when he gets there?
from runopt import *
s,at=snapshot('c.3'); q=best('c.3'); load(s)
for i,b in enumerate(q):
    frame(b)
    if 868<=i<=960 and i%6==0:
        o=[(s16(a+2),s16(a+4)) for a in (0xc9fc+k*60 for k in range(64)) if r16(a)&0xff==0xdd]; p=[(s16(a+2),s16(a+4)) for a in (0xc9fc+k*60 for k in range(64)) if r16(a)&0xff==0x89 and 2500<s16(a+2)<2800]
        print(i,'balls',sorted(o),'platform',p)
E
```

<details><summary>Result</summary>

```text
870 balls [(2723, 145), (2727, 162), (2730, 178)] platform [(2716, 176)]
876 balls [(2729, 143), (2737, 158), (2746, 173)] platform [(2710, 176)]
882 balls [(2733, 140), (2746, 151), (2758, 162)] platform [(2704, 176)]
888 balls [(2736, 135), (2751, 142), (2767, 149)] platform [(2698, 176)]
894 balls [(2737, 129), (2754, 131), (2771, 133)] platform [(2692, 176)]
900 balls [(2737, 124), (2754, 120), (2770, 117)] platform [(2686, 176)]
906 balls [(2735, 118), (2750, 110), (2765, 101)] platform [(2680, 176)]
912 balls [(2732, 114), (2743, 101), (2754, 89)] platform [(2674, 176)]
918 balls [(2727, 111), (2734, 96), (2741, 80)] platform [(2668, 176)]
924 balls [(2721, 110), (2723, 93), (2725, 76)] platform [(2662, 176)]
930 balls [(2709, 77), (2712, 93), (2716, 110)] platform [(2656, 176)]
936 balls [(2693, 82), (2702, 97), (2710, 112)] platform [(2650, 176)]
942 balls [(2681, 93), (2693, 104), (2706, 115)] platform [(2644, 176)]
948 balls [(2672, 106), (2688, 113), (2703, 120)] platform [(2638, 176)]
954 balls [(2668, 122), (2685, 124), (2702, 126)] platform [(2632, 176)]
960 balls [(2669, 138), (2685, 135), (2702, 131)] platform [(2626, 176)]
Shell cwd was reset to /w/project
```

</details>

**09:19 Opus thinks**

> This one looks beatable: the innermost ball sits at the top of its circle around frames 912–924, so a short jump onto the platform near frame 903 and a 14 px hop could pass under it with about 3 px to spare. I'm running a targeted two-stage search next, since the general search kept missing the landing.

**09:20 Runs Bash**

```sh
cd /tmp/h; pkill -f suffix.py; pkill -f "wide.sh 3 120"; sleep 0.3; cat > c3gap.py <<'E'
from runopt import *
s,at=snapshot('c.3'); q=best('c.3'); a0=int(sys.argv[1]); load(s); run(q[:a0]); s1=save(); bm=Beam(3000,8,3); t0=time.time(); rng=np.random.default_rng(int(sys.argv[2]))
A=[mask(a) for a in ('R','RB','.','B','L','LB')]
pr=lambda f:(f[:,4]==15)|(f[:,14]<3)|(f[:,12]<2)|(f[:,1]>150)
b=lambda f:(f[:,0]>>2)*65536+(f[:,1]>>2)*64+(f[:,3]+10)*2+(f[:,2]>2); b.cap=4
r=bm.run(s1,A,lambda f:f[:,0]*1.0+rng.random(len(f))*12,lambda f:(f[:,4]==0)&(f[:,1]>=136)&(f[:,1]<=146)&(f[:,0]>=2640)&(f[:,0]<2712)&(f[:,20]!=0),maxsteps=80,k=1,width=3000,prune=pr,bucket=b,collect=400,linger=14)
print('on the platform',len(r or []),sorted({(a0+len(q_),int(f[0]),int(f[2])) for q_,_,f in r or []})[:12],f'{time.time()-t0:.0f}s',flush=True)
if r:
    st=[(bl,q_) for q_,bl,f in r][:900]
    r2=bm.run(st,A,lambda f:f[:,0]*1.0-np.abs(f[:,1]-134)*0.2+rng.random(len(f))*10,lambda f:(f[:,0]>=2731)&(f[:,1]<=146)&(f[:,4]==0),maxsteps=70,k=1,width=3000,prune=pr,bucket=b,collect=200,linger=10)
    print('across',len(r2 or []),sorted({(a0+len(q_),int(f[0]),int(f[1])) for q_,_,f in r2 or []})[:10],f'{time.time()-t0:.0f}s',flush=True)
    if r2: pickle.dump([(q[:a0]+q_) for q_,_,f in r2],open('/tmp/h/c3gap.pkl','wb'))
bm.close()
E
sed -i '1a import pickle' c3gap.py; timeout 58 ./py c3gap.py 846 0
```

<details><summary>Result (failed)</summary>

```text
Exit code 124
```

</details>

**09:21 Runs Bash**

```sh
cd /tmp/h; (nohup ./py c3gap.py 850 0 > c3gap.log 2>&1 &); sleep 58; cat c3gap.log; sed -n '/== wide3/,$p' lns.log | tail -4
```

<details><summary>Result</summary>

```text
on the platform 1233 [(901, 2652, 2), (901, 2653, 2), (901, 2653, 3), (901, 2654, 2), (901, 2654, 3), (901, 2655, 2), (901, 2655, 3), (901, 2656, 3), (902, 2652, 1), (902, 2653, 2), (903, 2652, 1), (903, 2653, 1)] 46s
4.1 done 853 frames, won 0 tries 47
c.a 1022 -> 1016 (from frame 180, w180 k2, rejoined) 45s try 13
c.a done 1022 frames, won 0 tries 43
c.a done 1016 frames, won 6 tries 39
Shell cwd was reset to /w/project
```

</details>

**09:22 Opus**

He lands on the platform at frame 901. Now the hop under the ball:

**09:22 Runs Bash**

```sh
sleep 40; cat /tmp/h/c3gap.log; ls -la /tmp/h/c3gap.pkl 2>/dev/null; pgrep -f c3gap.py | wc -l
```

<details><summary>Result</summary>

```text
on the platform 1233 [(901, 2652, 2), (901, 2653, 2), (901, 2653, 3), (901, 2654, 2), (901, 2654, 3), (901, 2655, 2), (901, 2655, 3), (901, 2656, 3), (902, 2652, 1), (902, 2653, 2), (903, 2652, 1), (903, 2653, 1)] 46s
4
```

</details>

**09:22 Runs Bash**

```sh
sleep 45; cat /tmp/h/c3gap.log | tail -2; pgrep -f c3gap.py | wc -l; sed -n '/== wide3/,$p' /tmp/h/lns.log | tail -2
```

<details><summary>Result</summary>

```text
on the platform 1233 [(901, 2652, 2), (901, 2653, 2), (901, 2653, 3), (901, 2654, 2), (901, 2654, 3), (901, 2655, 2), (901, 2655, 3), (901, 2656, 3), (902, 2652, 1), (902, 2653, 2), (903, 2652, 1), (903, 2653, 1)] 46s
across 0 [] 101s
0
c.a done 1016 frames, won 6 tries 39
4.1 done 853 frames, won 0 tries 39
```

</details>

**09:23 Opus**

Nobody got across. I want to see *why*: hit by the ball, or falling short?

**09:23 Runs Bash**

```sh
cd /tmp/h; cat > c3hop.py <<'E'
from runopt import *
import collections
s,at=snapshot('c.3'); q=best('c.3'); load(s); run(q[:850]); s1=save(); rng=np.random.default_rng(0)
bm=Beam(1200,8,2); A=[mask(a) for a in ('R','RB','.','B','L','LB')]
pr=lambda f:(f[:,4]==15)|(f[:,14]<3)|(f[:,12]<2)|(f[:,1]>150)
b=lambda f:(f[:,0]>>2)*65536+(f[:,1]>>2)*64+(f[:,3]+10)*2+(f[:,2]>2); b.cap=4
r=bm.run(s1,A,lambda f:f[:,0]*1.0+rng.random(len(f))*12,lambda f:(f[:,4]==0)&(f[:,1]>=136)&(f[:,1]<=146)&(f[:,0]>=2640)&(f[:,0]<2712)&(f[:,20]!=0),maxsteps=70,k=1,width=1200,prune=pr,bucket=b,collect=300,linger=8); bm.close()
print(len(r)); res=[]; rnd=random.Random(1); r.sort(key=lambda z:(len(z[0]),-int(z[2][0])))
for q_,bl,f in r[:60]:
    for w in range(0,12):
        for h in (1,2,3,4,6,9):
            for pre in ('R','.'):
                load(bl); t=850+len(q_); mx=0; why='time'
                for i in range(48):
                    btn='RB' if w<=i<w+h else ('R' if i>=w else pre); frame(mask(btn)); g=feat(); mx=max(mx,int(g[0]))
                    if g[14]<3 or g[4]==15: why='hit'; break
                    if g[1]>152: why='fell'; break
                    if g[0]>=2731 and g[4]==0: why='ACROSS'; break
                res.append((why,mx,t+i,t,int(f[0]),w,h,pre,int(g[0]),int(g[1])))
print(collections.Counter(z[0] for z in res))
for k in ('ACROSS','hit','fell','time'): print(k,sorted([z for z in res if z[0]==k],key=lambda z:(-z[1],z[2]))[:6])
E
timeout 58 ./py c3hop.py
```

<details><summary>Result</summary>

```text
676
Counter({'fell': 5137, 'hit': 3503})
ACROSS []
hit [('hit', 2692, 925, 903, 2661, 0, 9, 'R', 2692, 79), ('hit', 2692, 925, 903, 2661, 0, 9, '.', 2692, 79), ('hit', 2692, 925, 903, 2659, 0, 9, 'R', 2692, 79), ('hit', 2692, 925, 903, 2659, 0, 9, '.', 2692, 79), ('hit', 2692, 925, 903, 2658, 0, 9, 'R', 2692, 79), ('hit', 2692, 925, 903, 2658, 0, 9, '.', 2692, 79)]
fell [('fell', 2721, 925, 904, 2665, 9, 1, 'R', 2721, 155), ('fell', 2721, 925, 904, 2665, 9, 1, 'R', 2721, 155), ('fell', 2721, 925, 904, 2665, 9, 1, 'R', 2721, 155), ('fell', 2721, 925, 904, 2665, 9, 1, 'R', 2721, 155), ('fell', 2721, 925, 904, 2665, 9, 1, 'R', 2721, 155), ('fell', 2720, 925, 903, 2662, 10, 1, 'R', 2720, 155)]
time []
Shell cwd was reset to /w/project
```

</details>

**09:24 Opus**

He does pass under the ball: it got to x = 2721 unhurt, then fell 10 px short of the ledge. So it's a question of take-off timing. Looking at the outcomes by hop length:

**09:24 Runs Bash**

```sh
cd /tmp/h; cat >> c3hop.py <<'E'
print('---- by hop length and wait'); 
for h in (1,2,3,4,6,9): print(h,[(w,)+max([(z[1],z[0],z[2],z[9]) for z in res if z[6]==h and z[5]==w and z[7]=='R']) for w in (0,2,4,6,8,10)])
# one of them in full
bl=max(r[:60],key=lambda z:int(z[2][0]))[1]
for w,h in ((6,1),(4,3)):
    load(bl); print('wait',w,'hold',h)
    for i in range(34):
        frame(mask('RB' if w<=i<w+h else 'R')); g=feat(); o=[(s16(a+2),s16(a+4)) for a in (0xc9fc+k*60 for k in range(64)) if r16(a)&0xff==0xdd]; o.sort(key=lambda z:abs(z[0]-2712)+abs(z[1]-127))
        print(i,(int(g[0]),int(g[1])),'st',g[4],'v',int(g[2]),int(g[3]),'c620',g[20],'ball',o[0] if o else '',end=' | ')
        if g[14]<3 or g[1]>155: print('END'); break
E
timeout 58 ./py c3hop.py | tail -14
```

<details><summary>Result</summary>

```text
hit [('hit', 2692, 925, 903, 2661, 0, 9, 'R', 2692, 79), ('hit', 2692, 925, 903, 2661, 0, 9, '.', 2692, 79), ('hit', 2692, 925, 903, 2659, 0, 9, 'R', 2692, 79), ('hit', 2692, 925, 903, 2659, 0, 9, '.', 2692, 79), ('hit', 2692, 925, 903, 2658, 0, 9, 'R', 2692, 79), ('hit', 2692, 925, 903, 2658, 0, 9, '.', 2692, 79)]
fell [('fell', 2721, 925, 904, 2665, 9, 1, 'R', 2721, 155), ('fell', 2721, 925, 904, 2665, 9, 1, 'R', 2721, 155), ('fell', 2721, 925, 904, 2665, 9, 1, 'R', 2721, 155), ('fell', 2721, 925, 904, 2665, 9, 1, 'R', 2721, 155), ('fell', 2721, 925, 904, 2665, 9, 1, 'R', 2721, 155), ('fell', 2720, 925, 903, 2662, 10, 1, 'R', 2720, 155)]
time []
---- by hop length and wait
1 [(0, 2687, 'fell', 925, 155), (2, 2687, 'fell', 927, 155), (4, 2687, 'fell', 929, 155), (6, 2691, 'fell', 923, 153), (8, 2719, 'fell', 924, 155), (10, 2720, 'fell', 925, 155)]
2 [(0, 2685, 'fell', 929, 155), (2, 2685, 'fell', 931, 155), (4, 2685, 'fell', 933, 155), (6, 2686, 'fell', 935, 155), (8, 2715, 'fell', 923, 154), (10, 2715, 'fell', 923, 154)]
3 [(0, 2685, 'fell', 933, 156), (2, 2685, 'fell', 935, 156), (4, 2685, 'fell', 937, 156), (6, 2686, 'fell', 939, 156), (8, 2715, 'fell', 923, 154), (10, 2715, 'fell', 923, 154)]
4 [(0, 2683, 'fell', 936, 153), (2, 2683, 'fell', 938, 153), (4, 2682, 'fell', 939, 153), (6, 2682, 'hit', 929, 117), (8, 2715, 'fell', 923, 154), (10, 2715, 'fell', 923, 154)]
6 [(0, 2681, 'hit', 929, 106), (2, 2681, 'hit', 929, 104), (4, 2681, 'hit', 929, 102), (6, 2682, 'hit', 928, 102), (8, 2715, 'fell', 923, 154), (10, 2715, 'fell', 923, 154)]
9 [(0, 2692, 'hit', 925, 79), (2, 2689, 'hit', 925, 80), (4, 2687, 'hit', 928, 80), (6, 2687, 'hit', 928, 81), (8, 2715, 'fell', 923, 154), (10, 2715, 'fell', 923, 154)]
wait 6 hold 1
0 (2667, 144) st 0 v 3 0 c620 1 ball (2736, 120) | 1 (2669, 144) st 0 v 3 0 c620 1 ball (2736, 119) | 2 (2671, 144) st 0 v 3 0 c620 1 ball (2735, 118) | 3 (2673, 144) st 0 v 3 0 c620 1 ball (2735, 118) | 4 (2675, 144) st 0 v 3 0 c620 1 ball (2734, 117) | 5 (2677, 144) st 0 v 3 0 c620 1 ball (2733, 116) | 6 (2679, 144) st 1 v 3 0 c620 0 ball (2733, 115) | 7 (2682, 142) st 2 v 3 -2 c620 0 ball (2732…
wait 4 hold 3
0 (2667, 144) st 0 v 3 0 c620 1 ball (2736, 120) | 1 (2669, 144) st 0 v 3 0 c620 1 ball (2736, 119) | 2 (2671, 144) st 0 v 3 0 c620 1 ball (2735, 118) | 3 (2673, 144) st 0 v 3 0 c620 1 ball (2735, 118) | 4 (2675, 144) st 1 v 3 0 c620 0 ball (2734, 117) | 5 (2678, 140) st 1 v 3 -4 c620 0 ball (2733, 116) | 6 (2681, 136) st 1 v 3 -4 c620 0 ball (2733, 115) | 7 (2681, 133) st 2 v 0 -3 c620 0 ball (27…
Shell cwd was reset to /w/project
```

</details>

**09:25 Opus thinks**

> The flail's pivot is a solid block, so he can't pass over it, and he falls 10 px short of the next ledge because the platform has moved. I'll record that and put the CPU back on the rooms still improving.

**09:25 Runs Bash**

```sh
cd /tmp/h; (nohup ./wide.sh 3 120 60 300 c.a 5.2 c.9 c.0 c.8 c.5 e.1 c.6 >/dev/null 2>&1 &); python3 -I - <<'E'
p='/tmp/h/hiding.md'; s=open(p).read(); i=s.index("* **Up to 48 frames"); j=s.index("* **Perhaps 100")
s=s[:i]+"""* **Up to 48 frames: the flail in the Catacombs.** He has to wait for it. It starts turning when it comes near the screen,
  so arriving earlier does not change what it looks like when he gets there: the chain points straight up. I tried to send
  him underneath. The balls miss him, but the block they hang from is solid, so he has to stay on the moving platform
  until he is past it, and then he falls 10 pixels short of the next ledge.
"""+s[j:]; open(p,'w').write(s)
E
sleep 30; sed -n '/== wide3/,$p' lns.log | tail -5; date
```

<details><summary>Result</summary>

```text
c.a done 1022 frames, won 0 tries 43
c.a done 1016 frames, won 6 tries 39
4.1 done 853 frames, won 0 tries 39
4.0 639 -> 637 (from frame 20, w180 k1, rejoined) 68s try 23
4.0 done 637 frames, won 2 tries 50
Sat Dec 26 02:26:28 MST 2026
Shell cwd was reset to /w/project
```

</details>

**09:26 Runs Bash**

```sh
cd /tmp/h; cat > slow2.py <<'E'
# where does the best run of a room fall behind the estimate? (30-frame pieces; estimate = the search's own distance map)
from runopt import *
key=sys.argv[1]; s,at=snapshot(key); q=best(key); load(s); fs=[]; st=[]
for b in q: frame(b); fs.append(feat()); 
fs=np.array(fs); legs=ROOMS[key]; load(s)
while loading(): frame(0)
sw=int(np.nonzero(fs[:,11]==0)[0][0]) if legs[0][0]=='switch' else len(q)
for (lo,hi),(kind,tiles,o) in zip(((0,sw),(sw,len(q))) if len(legs)>1 else ((0,len(q)),),legs):
    load(s); run(q[:max(lo,12)]); D=field.Field(tiles,vx=3 if fs[len(fs)//2,14]==3 else 2,**{a:b for a,b in o.items() if a in('warps','block','clear','avoid','support')}); d=D(fs)
    print(key,kind,'frames',lo,'to',hi,'estimate at start',int(d[max(lo,3)]),'real',hi-max(lo,3))
    for a in range(max(lo,3),hi-5,30):
        b=min(a+30,hi-2); print(f'  {a}-{b} ({(fs[a,0]+16)//16},{(fs[a,1]+31)//16})->({(fs[b,0]+16)//16},{(fs[b,1]+31)//16}) lost {b-a-(d[a]-d[b]):.0f}',end='')
    print()
E
./py slow2.py 4.1; ./py slow2.py 4.0
```

<details><summary>Result</summary>

```text
4.1 switch frames 0 to 439 estimate at start 370 real 436
  3-33 (7,5)->(4,6) lost -4  33-63 (4,6)->(4,14) lost 6  63-93 (4,14)->(5,21) lost 6  93-123 (5,21)->(2,23) lost 56114  123-153 (2,23)->(6,29) lost -56089  153-183 (6,29)->(9,29) lost 12  183-213 (9,29)->(12,28) lost 5  213-243 (12,28)->(14,35) lost -1  243-273 (14,35)->(18,31) lost -4  273-303 (18,31)->(19,31) lost -4  303-333 (19,31)->(19,25) lost 0  333-363 (19,25)->(19,19) lost 7  363-393 (19,…
4.1 66 frames 439 to 853 estimate at start 100002 real 414
  439-469 (12,11)->(15,12) lost 27  469-499 (15,12)->(19,19) lost 31  499-529 (19,19)->(22,24) lost 30  529-559 (22,24)->(25,24) lost 33  559-589 (25,24)->(28,27) lost 28  589-619 (28,27)->(32,31) lost 33  619-649 (32,31)->(35,27) lost 29  649-679 (35,27)->(33,21) lost 30  679-709 (33,21)->(33,15) lost 27  709-739 (33,15)->(35,11) lost 32  739-769 (35,11)->(34,6) lost 30  769-799 (34,6)->(30,3) lo…
4.0 switch frames 0 to 233 estimate at start 199 real 230
  3-33 (5,35)->(9,31) lost -0  33-63 (9,31)->(12,29) lost 4  63-93 (12,29)->(15,25) lost -3  93-123 (15,25)->(19,25) lost 1  123-153 (19,25)->(23,25) lost 12  153-183 (23,25)->(24,19) lost -2  183-213 (24,19)->(25,13) lost 5  213-231 (25,13)->(26,12) lost 10
4.0 65 frames 233 to 637 estimate at start 100003 real 404
  233-263 (26,12)->(25,17) lost 27  263-293 (25,17)->(23,24) lost 30  293-323 (23,24)->(19,25) lost 34  323-353 (19,25)->(17,27) lost 25  353-383 (17,27)->(18,33) lost 34  383-413 (18,33)->(22,33) lost 29  413-443 (22,33)->(26,33) lost 32  443-473 (26,33)->(29,30) lost -99830  473-503 (29,30)->(30,25) lost 4  503-533 (30,25)->(33,20) lost 5  533-563 (33,20)->(35,15) lost 2  563-593 (35,15)->(36,9)…
Shell cwd was reset to /w/project
```

</details>

**09:26 Runs Bash**

```sh
cd /tmp/h; sed -i 's/run(q\[:max(lo,12)\])/run(q[:max(lo+2,12)])/' slow2.py; ./py slow2.py 4.1 | tail -2; ./py slow2.py 4.0 | tail -2; ./py - <<'E'
from runopt import *
for key in ('4.1','4.0'):
    s,at=snapshot(key); q=best(key); load(s); run(q); 
    fs=[]; load(s)
    for b in q: frame(b); fs.append(int(feat()[11]))
    print(key,'gate changes at',[i for i in range(1,len(fs)) if fs[i]!=fs[i-1]])
E
```

<details><summary>Result</summary>

```text
4.1 66 frames 439 to 853 estimate at start 383 real 414
  439-469 (12,11)->(15,12) lost 8  469-499 (15,12)->(19,19) lost -1  499-529 (19,19)->(22,24) lost 24  529-559 (22,24)->(25,24) lost -29  559-589 (25,24)->(28,27) lost -2  589-619 (28,27)->(32,31) lost 6  619-649 (32,31)->(35,27) lost -0  649-679 (35,27)->(33,21) lost -1  679-709 (33,21)->(33,15) lost -6  709-739 (33,15)->(35,11) lost 25  739-769 (35,11)->(34,6) lost -3  769-799 (34,6)->(30,3) los…
4.0 65 frames 233 to 637 estimate at start 355 real 404
  233-263 (26,12)->(25,17) lost -4  263-293 (25,17)->(23,24) lost 7  293-323 (23,24)->(19,25) lost 8  323-353 (19,25)->(17,27) lost 6  353-383 (17,27)->(18,33) lost 6  383-413 (18,33)->(22,33) lost 5  413-443 (22,33)->(26,33) lost 7  443-473 (26,33)->(29,30) lost -6  473-503 (29,30)->(30,25) lost 4  503-533 (30,25)->(33,20) lost 5  533-563 (33,20)->(35,15) lost 2  563-593 (35,15)->(36,9) lost -0  …
4.1 gate changes at [439]
4.0 gate changes at [233]
Shell cwd was reset to /w/project
```

</details>

**09:27 Opus thinks**

> The map estimate still puts both rooms 80–100 frames above a rough lower bound. In Amazing Chains, frames 93–153 stand out: the character slips past the drop platform at (4,24) through a cell the distance map marks unreachable, so the search is blind there, and I'm looking into that now.

**09:27 Runs Bash**

```sh
cd /tmp/h; ./py - <<'E'
from runopt import *
s,at=snapshot('4.1'); q=best('4.1'); load(s)
for i,b in enumerate(q[:172]):
    frame(b)
    if 60<=i<=170 and i%4==0:
        f=feat(); o=[(hex(r16(a)&0xff),s16(a+2),s16(a+4)) for a in (0xc9fc+k*60 for k in range(64)) if r16(a) and s16(a+2)<150 and 300<s16(a+4)<480 and r16(a)&0xff not in(0x73,0xfe)]
        print(i,name(b),'x',int(f[0]),'y',int(f[1]),'v',int(f[2]),int(f[3]),'st',int(f[4]),'h',int(f[12]),'c620',int(f[20]),o)
E
```

<details><summary>Result</summary>

```text
60 R x 57 y 184 v 2 4 st 2 h 2 c620 0 []
64 R x 65 y 200 v 2 4 st 2 h 2 c620 0 []
68 RB x 73 y 216 v 2 4 st 2 h 2 c620 0 []
72 RB x 81 y 232 v 2 4 st 2 h 2 c620 0 []
76 RB x 86 y 248 v 1 4 st 2 h 2 c620 0 [('0x92', 80, 384)]
80 L x 87 y 264 v -1 4 st 2 h 2 c620 0 [('0x92', 80, 384)]
84 RB x 81 y 280 v -1 4 st 2 h 2 c620 0 [('0x92', 80, 384)]
88 D x 77 y 296 v -1 4 st 2 h 2 c620 0 [('0x92', 80, 384)]
92 L x 72 y 312 v -2 4 st 2 h 2 c620 0 [('0x92', 80, 384)]
96 U x 64 y 328 v -2 4 st 2 h 2 c620 0 [('0x92', 80, 384)]
100 RB x 57 y 344 v -1 4 st 2 h 2 c620 0 [('0x92', 80, 384)]
104 R x 54 y 352 v 0 0 st 0 h 2 c620 1 [('0x92', 80, 384)]
108 D x 50 y 352 v -1 0 st 3 h 2 c620 1 [('0x92', 80, 384)]
112 RB x 47 y 354 v -1 0 st 1 h 2 c620 0 [('0x92', 80, 387)]
116 R x 40 y 347 v -1 -1 st 2 h 2 c620 0 [('0x92', 80, 391)]
120 LB x 36 y 346 v -1 0 st 2 h 2 c620 0 [('0x92', 80, 398)]
124 R x 33 y 346 v 2 0 st 2 h 1 c620 0 [('0x92', 80, 407)]
128 RB x 41 y 352 v 2 2 st 2 h 1 c620 0 [('0x92', 80, 420)]
132 LB x 47 y 362 v 1 3 st 2 h 1 c620 0 [('0x92', 80, 436)]
136 RB x 51 y 375 v 1 4 st 2 h 1 c620 0 [('0x92', 80, 452)]
140 U x 58 y 391 v 2 4 st 2 h 1 c620 0 [('0x92', 80, 468)]
144 RB x 66 y 407 v 2 4 st 2 h 2 c620 0 [('0xff', 96, 384)]
148 U x 74 y 423 v 2 4 st 2 h 2 c620 0 [('0xff', 96, 385)]
152 U x 82 y 439 v 2 4 st 2 h 2 c620 0 [('0xff', 96, 386)]
156 L x 89 y 455 v 1 4 st 2 h 2 c620 0 [('0xff', 96, 387)]
160 RB x 90 y 447 v 0 -2 st 2 h 2 c620 0 [('0xff', 96, 388)]
164 RB x 94 y 445 v 2 0 st 2 h 2 c620 0 [('0xff', 96, 389)]
168 RB x 102 y 445 v 2 0 st 2 h 2 c620 0 []
Shell cwd was reset to /w/project
```

</details>

**09:27 Opus thinks**

> The platform falls at 4 px a frame once he stands on it, so riding it down beats the detour through the spikes. My distance map doesn't model falling platforms, which is why the search missed this; I'm running a targeted search next.

**09:27 Runs Bash**

```sh
cat > /w/project/harness/ride.py <<'E'
"""ride.py <room> <from> <until> <expr> <seeds> <procs> [width]: re-search one stretch with a hand-written score (an expression in x, y, vx, vy, t, on = on a platform)
where the distance map is blind, e.g. riding a platform down. Rejoins the best run earlier than it got there."""
from runopt import *
key, a, z, ex, seeds, procs = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], [int(v) for v in sys.argv[5].split(',')], int(sys.argv[6]); W = int(sys.argv[7]) if len(sys.argv) > 7 else 900
s, at = snapshot(key); bm = Beam(W, 8, procs); nm = f'{key} by hand'; live.search_begin(nm, 'a stretch the distance map cannot judge'); won = 0; code = compile(ex, 'score', 'eval'); target = ROOMS[key][-1][0]
def key64(f): return f[..., 16].astype(np.uint32).astype(np.uint64) << np.uint64(32) | f[..., 17].astype(np.uint32).astype(np.uint64)
for sd in seeds:
    q = best(key); load(s); fs = []
    for i, b in enumerate(q):
        if i == a: s1 = save(); live.shot(picture(), at + a, key, 'riding the platform')
        frame(b); fs.append(feat())
    fs = np.array(fs); rk = key64(fs); order = np.argsort(rk); rs = rk[order]; last = {int(v): i for i, v in enumerate(rk)}; k = 2 - sd % 2; now = [a]; rng = np.random.default_rng(sd); t0 = time.time(); room = (int(key[0], 16) << 4) | int(key[2], 16); sw = fs[a, 11]
    def meets(f): kk = key64(f); j = np.searchsorted(rs, kk); j[j >= len(rs)] = 0; return np.where(rs[j] == kk, order[j], -1)
    pr = lambda f: (f[:, 4] == 15) | (f[:, 14] < fs[a, 14]) | (f[:, 12] < 1) | ((f[:, 8] << 4 | f[:, 9]) != room)
    def check(step, f): now[0] = a + step * k; return True
    score = lambda f: eval(code, dict(np=np, x=f[:, 0].astype(float), y=f[:, 1].astype(float), vx=f[:, 2], vy=f[:, 3], st=f[:, 4], on=f[:, 20] != 0, t=now[0], h=f[:, 12])) + rng.random(len(f)) * 6
    bk = lambda f: (f[:, 0] >> 3) * 4096 + (f[:, 1] >> 3) * 4 + (f[:, 20] != 0) * 2; bk.cap = max(4, W // 60)
    r = bm.run(s1, [mask(v) for v in ALL], score, lambda f: (meets(f) - (now[0] + k - 1) >= 1) & ~pr(f), maxsteps=(z - a) // k, k=k, width=W, prune=pr, bucket=bk, collect=300, linger=int(30 / k), check=check, tick=lambda n, fr: live.search_tick(nm, n, fr)); c = []
    for iq, bl, f in r or []:
        t = a + len(iq); i = last.get(int(key64(f)), -1)
        if i - (t - 1) >= 1: c.append((i - (t - 1), bytes(q[:a]) + iq + bytes(q[i + 1:])))
    c.sort(key=lambda v: -v[0]); ok = 0
    for g, n in c[:40]:
        u = play(n, target, s) or play_steps(to_steps(s, n), target, s, 0)
        if u and len(u) < len(q): record(key, u, f'by hand from {a}', steps=to_steps(s, u)); won += len(q) - len(u); print(key, len(q), '->', len(u), f'seed {sd} {time.time()-t0:.0f}s', flush=True); ok = 1; break
    if not ok: print(key, 'seed', sd, 'meetings', len(c), 'best lead', c[0][0] if c else 0, f'{time.time()-t0:.0f}s', flush=True)
bm.close(); live.search_end(nm, f'{won} frames faster' if won else 'nothing faster')
E
cd /tmp/h; pkill -f "wide.sh 3 150"; pkill -f "lns.py 4"; sleep 0.3; timeout 110 ./py /w/project/harness/ride.py 4.1 84 240 "np.minimum(y,440)+(y>396)*x*1.2+on*3" 0,1 3
```

<details><summary>Result</summary>

```text
4.1 seed 0 meetings 0 best lead 0 51s
4.1 seed 1 meetings 2 best lead 1 14s
Shell cwd was reset to /w/project
```

</details>

**09:28 Runs Bash**

```sh
cd /tmp/h; ./py - <<'E'
from runopt import *
s,at=snapshot('4.1'); q=best('4.1')
for nm,f in {'stand':lambda i:0,'stand, then right at y>396':None}.items():
    load(s); run(q[:101]); o=[]
    for i in range(101,170):
        y=s16(0x8044)+s16(0xc628); b=0 if (f or y<396) else mask('R'); frame(b); g=feat(); p=[(s16(a+2),s16(a+4)) for a in (0xc9fc+k*60 for k in range(64)) if r16(a)&0xff==0x92]
        if i%4==0: o.append((i,int(g[0]),int(g[1]),int(g[3]),int(g[4]),int(g[20]),int(g[12]),p[:1]))
    print(nm,o)
E
```

<details><summary>Result</summary>

```text
stand [(104, 51, 352, 0, 0, 1, 2, [(80, 384)]), (108, 48, 352, 0, 0, 1, 2, [(80, 384)]), (112, 46, 355, 0, 0, 1, 2, [(80, 387)]), (116, 45, 359, 0, 0, 1, 2, [(80, 391)]), (120, 45, 366, 0, 0, 1, 2, [(80, 398)]), (124, 45, 375, 0, 0, 1, 2, [(80, 407)]), (128, 45, 388, 0, 0, 1, 2, [(80, 420)]), (132, 45, 404, 0, 0, 1, 2, [(80, 436)]), (136, 45, 420, 0, 0, 1, 2, [(80, 452)]), (140, 45, 436, 0, 0, 1, …
stand, then right at y>396 [(104, 51, 352, 0, 0, 1, 2, [(80, 384)]), (108, 48, 352, 0, 0, 1, 2, [(80, 384)]), (112, 46, 355, 0, 0, 1, 2, [(80, 387)]), (116, 45, 359, 0, 0, 1, 2, [(80, 391)]), (120, 45, 366, 0, 0, 1, 2, [(80, 398)]), (124, 45, 375, 0, 0, 1, 2, [(80, 407)]), (128, 45, 388, 0, 0, 1, 2, [(80, 420)]), (132, 47, 404, 0, 0, 1, 2, [(80, 436)]), (136, 53, 420, 0, 0, 1, 2, [(80, 452)]), (14…
Shell cwd was reset to /w/project
```

</details>

**09:29 Opus**

Riding works: at frame 140 he's at y = 436 on the platform, against 391 in the current run. My rejoin search just didn't connect it. Checking how far the beam actually gets:

**09:29 Runs Bash**

```sh
cd /tmp/h; cat > ride_dbg.py <<'E'
from runopt import *
s,at=snapshot('4.1'); q=best('4.1'); load(s); fs=[]
for i,b in enumerate(q):
    if i==96: s1=save()
    frame(b); fs.append(feat())
fs=np.array(fs); print('best run',[(i,int(fs[i,0]),int(fs[i,1]),int(fs[i,2]),int(fs[i,4])) for i in range(152,242,6)])
bm=Beam(700,8,3); rng=np.random.default_rng(0)
sc=lambda f:np.minimum(f[:,1],440)*1.0+(f[:,1]>396)*f[:,0]*1.2+(f[:,20]!=0)*3+rng.random(len(f))*6
b=lambda f:(f[:,0]>>3)*4096+(f[:,1]>>3)*4+(f[:,20]!=0)*2; b.cap=12
r=bm.run(s1,[mask(v) for v in ALL],sc,lambda f:(f[:,0]>=150)&(f[:,4]==0),maxsteps=60,k=2,width=700,prune=lambda f:(f[:,4]==15)|(f[:,12]<1),bucket=b,collect=60,linger=6); bm.close()
for q_,bl,f in (r or [])[:4]:
    print('x>=150 on the floor at',96+len(q_),int(f[0]),int(f[1]),'h',int(f[12]))
if r:
    q_=min(r,key=lambda z:len(z[0]))[0]; load(s1); print([ (96+i,int(feat()[0]),int(feat()[1]),int(feat()[4])) for i,z in enumerate(q_) if frame(z) is None and i%6==0])
print('best run reaches x>=150 on the floor at',next(i for i in range(100,400) if fs[i,0]>=150 and fs[i,4]==0 and fs[i,1]>400))
E
timeout 58 ./py ride_dbg.py
```

<details><summary>Result (failed)</summary>

```text
Exit code 1
best run [(152, 82, 439, 2, 2), (158, 90, 451, 0, 2), (164, 94, 445, 2, 2), (170, 106, 446, 2, 2), (176, 118, 448, 2, 0), (182, 130, 448, 2, 0), (188, 140, 440, 0, 1), (194, 148, 416, 2, 2), (200, 160, 401, 2, 2), (206, 172, 405, 2, 2), (212, 184, 420, 2, 2), (218, 196, 442, 2, 2), (224, 206, 466, 1, 2), (230, 203, 490, -1, 2), (236, 208, 513, 2, 2)]
x>=150 on the floor at 174 153 448 h 2
x>=150 on the floor at 174 153 448 h 2
x>=150 on the floor at 174 152 448 h 2
x>=150 on the floor at 174 153 448 h 2
[(96, 64, 328, 2), (102, 52, 352, 0), (108, 45, 352, 3), (114, 44, 357, 0), (120, 50, 366, 0), (126, 60, 381, 3), (132, 71, 404, 3), (138, 83, 428, 0), (144, 95, 420, 2), (150, 107, 420, 2), (156, 119, 428, 2), (162, 131, 445, 2), (168, 143, 448, 0)]
Traceback (most recent call last):
  File "/tmp/h/ride_dbg.py", line 15, in <module>
    print('best run reaches x>=150 on the floor at',next(i for i in range(100,400) if fs[i,0]>=150 and fs[i,4]==0 and fs[i,1]>400))
                                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
StopIteration
```

</details>

**09:29 Opus**

Riding gets him there **about 20 frames earlier** (x = 131 at frame 162, against frame 182). The rejoin just needs the distance map again once he's off the platform. Two phases then:

**09:29 Runs Bash**

```sh
cd /tmp/h; cat > ride2.py <<'E'
from runopt import *
def key64(f): return f[..., 16].astype(np.uint32).astype(np.uint64) << np.uint64(32) | f[..., 17].astype(np.uint32).astype(np.uint64)
sd=int(sys.argv[1]); s,at=snapshot('4.1'); q=best('4.1'); load(s); fs=[]
for i,b in enumerate(q):
    if i==90: s1=save(); live.shot(picture(),at+90,'4.1','riding the drop platform down')
    frame(b); fs.append(feat())
fs=np.array(fs); rk=key64(fs); order=np.argsort(rk); rs=rk[order]; last={int(v):i for i,v in enumerate(rk)}
bm=Beam(900,8,3); rng=np.random.default_rng(sd); A=[mask(v) for v in ALL]; t0=time.time()
b=lambda f:(f[:,0]>>3)*4096+(f[:,1]>>3)*4+(f[:,20]!=0)*2; b.cap=14
r=bm.run(s1,A,lambda f:np.minimum(f[:,1],440)*1.0+(f[:,1]>396)*f[:,0]*1.2+(f[:,20]!=0)*3+rng.random(len(f))*6,lambda f:(f[:,0]>=128)&(f[:,1]>400),maxsteps=70,k=2-sd%2,width=900,prune=lambda f:(f[:,4]==15)|(f[:,12]<1),bucket=b,collect=250,linger=8)
print('over the spikes at',min(90+len(z[0]) for z in r),len(r),f'{time.time()-t0:.0f}s',flush=True)
load(s); 
while loading(): frame(0)
D=field.Field(ROOMS['4.1'][0][1],vx=2); st=[(bl,q_) for q_,bl,f in sorted(r,key=lambda z:len(z[0]))][:300]; L0=min(len(q_) for _,q_ in st); k=2; now=[0]
st=[(bl,q_) for bl,q_ in st if len(q_)==L0]+[(bl,q_) for bl,q_ in st if len(q_)==L0+2]
def meets(f): kk=key64(f); j=np.searchsorted(rs,kk); j[j>=len(rs)]=0; return np.where(rs[j]==kk,order[j],-1)
pr=lambda f:(f[:,4]==15)|(f[:,12]<1)
def check(step,f): now[0]=90+L0+2+step*k; return True
b2=lambda f:(f[:,0]>>4)*4096+(f[:,1]>>4)+(f[:,4]==4)*(1<<24); b2.cap=30
hp=int(fs[-1,12])
r2=bm.run(st,A,lambda f:-np.minimum(D(f),3e4)+0.6*np.abs(f[:,2])+rng.random(len(f))*[2,0,5][sd%3],lambda f:(meets(f)-(now[0]+k-1)>=6)&~pr(f),maxsteps=170,k=k,width=900,prune=pr,bucket=b2,collect=300,linger=10,check=check); c=[]
for iq,bl,f in r2 or []:
    t=90+len(iq); i=last.get(int(key64(f)),-1)
    if i-(t-1)>=1: c.append((i-(t-1),bytes(q[:90])+iq+bytes(q[i+1:]),t))
c.sort(key=lambda v:-v[0]); print('rejoins',len(c),[(x[0],x[2]) for x in c[:5]],f'{time.time()-t0:.0f}s',flush=True)
for g,n,t in c[:60]:
    u=play(n,ROOMS['4.1'][-1][0],s) or play_steps(to_steps(s,n),ROOMS['4.1'][-1][0],s,0)
    if u and len(u)<len(q): record('4.1',u,'rides the drop platform down',steps=to_steps(s,u)); print('4.1',len(q),'->',len(u)); break
else: print('none of them holds to the door')
bm.close()
E
timeout 110 ./py ride2.py 0; date
```

<details><summary>Result</summary>

```text
over the spikes at 164 760 25s
rejoins 2 [(6, 340), (6, 348)] 85s
4.1 853 -> 847
Sat Dec 26 02:31:13 MST 2026
Shell cwd was reset to /w/project
```

</details>

**09:31 Opus**

**847**, and that's only 6 of the roughly 20 frames cashed in so far. The polisher can now work from the new route. Are there drop platforms in other rooms on the route?

**09:31 Runs Bash**

```sh
cd /tmp/h; (nohup ./wide.sh 4 100 60 250 4.1 >/dev/null 2>&1 &); ./py items.py 92 87 88 89 8a 8b 8c 8d 8e 8f 90 91 e9 | grep "^0.0\|^5.0\|^5.2\|^9.0\|^4.[0-48] \|^c\|^e.[012] "; sleep 40; sed -n '/== wide3/,$p' lns.log | tail -5
```

<details><summary>Result</summary>

```text
4.1 40x39 92@31,5 92@32,6 92@33,7 92@4,24
4.2 80x16 92@14,11
9.0 17x62 88@3,23 88@11,31
c.3 200x15 92@146,11 89@169,11
c.5 19x150 92@9,73 92@6,141
c.6 200x14 92@184,7 92@188,7 92@88,10
c.8 200x14 92@80,9 92@97,9 92@103,9
c.9 200x14 92@168,10 92@173,10 89@121,10 89@148,10
c.a 193x21 e9@11,11
5.2 487 -> 486 (from frame 300, w60 k2, rejoined) 0s try 1
5.2 486 -> 484 (from frame 240, w300 k1, rejoined) 19s try 7
5.2 484 -> 474 (from frame 240, w180 k2, rejoined) 35s try 14
5.2 done 474 frames, won 13 tries 47
4.1 847 -> 839 (from frame 150, w60 k2, rejoined) 2s try 1
Shell cwd was reset to /w/project
```

</details>

**09:32 Opus**

**4.1 → 839 and the stove → 474.** The Mine Shaft also has a drop platform, at (9,73), right on his path. Checking whether he loses time there:

**09:32 Runs Bash**

```sh
cd /tmp/h; ./py slow2.py c.5; ./py - <<'E'
from runopt import *
s,at=snapshot('c.5'); q=best('c.5'); load(s)
for i,b in enumerate(q):
    frame(b)
    if 405<=i<=470 and i%4==0:
        f=feat(); o=[(s16(a+2),s16(a+4)) for a in (0xc9fc+k*60 for k in range(64)) if r16(a)&0xff==0x92]
        print(i,name(b),'x',int(f[0]),'y',int(f[1]),'v',int(f[2]),int(f[3]),'st',int(f[4]),'c620',int(f[20]),o,end=' | ')
print()
import pickle
R=pickle.load(open('/tmp/h/rooms.pkl','rb')); v=R[(12,5)]; w,h=v['dims'][:2]; t=v['ram'][0x91c1:0x91c1+w*h].reshape(h,w)
print('    '+' '.join(f'{x:2d}' for x in range(w)))
for y in list(range(0,30))+list(range(68,80))+list(range(94,121)): print(f'{y:3d} '+' '.join(f'{c:02x}' if c else '..' for c in t[y]))
E
```

<details><summary>Result</summary>

```text
c.5 198 frames 0 to 662 estimate at start 638 real 659
  3-33 (4,8)->(9,8) lost 30  33-63 (9,8)->(11,11) lost 5  63-93 (11,11)->(8,17) lost -3  93-123 (8,17)->(4,21) lost 5  123-153 (4,21)->(6,26) lost 8  153-183 (6,26)->(2,26) lost 12  183-213 (2,26)->(6,33) lost -6  213-243 (6,33)->(7,41) lost -10  243-273 (7,41)->(7,45) lost 15  273-303 (7,45)->(10,49) lost 2  303-333 (10,49)->(11,55) lost -4  333-363 (11,55)->(11,59) lost 2  363-393 (11,59)->(10,6…
408 . x 129 y 1099 v -1 4 st 2 c620 0 [(160, 1168)] | 412 D x 132 y 1115 v 1 4 st 2 c620 0 [(160, 1168)] | 416 . x 129 y 1131 v -1 4 st 2 c620 0 [(160, 1168)] | 420 D x 132 y 1136 v 1 0 st 3 c620 1 [(160, 1168)] | 424 . x 135 y 1136 v 1 0 st 0 c620 1 [(160, 1168)] | 428 R x 133 y 1136 v 0 0 st 0 c620 0 [(160, 1171)] | 432 L x 136 y 1136 v 0 0 st 2 c620 0 [(160, 1175)] | 436 L x 134 y 1142 v -2 2 s…
[1 line of game data left out]
  0 .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  1 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a .. 3a 3a 3a 3a 3a
  2 3a 3a 3a 3a 3a .. .. 3a .. .. .. .. .. .. .. .. 3a 3a 3a
  3 3a 3a 3a 3a .. .. .. .. .. .. 08 .. .. 08 .. .. 3a 3a 3a
  4 3a 3a 3a .. .. .. .. .. .. .. c3 .. .. .. .. .. .. 3a 3a
  5 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  6 3a 3a .. .. .. .. .. .. .. .. .. .. .. c3 .. .. .. 3a 3a
  7 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  8 3a 3a .. .. 19 .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  9 3a 3a 30 30 30 30 38 39 .. .. .. .. .. .. .. .. .. 3a 3a
 10 3a 3a .. .. .. .. .. .. 30 38 39 .. .. .. .. .. .. 3a 3a
 11 3a 3a .. 06 .. .. .. c2 .. .. .. .. .. .. .. 0a .. 3a 3a
 12 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
 13 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. 36 30 30 3a 3a
 14 3a 3a .. .. .. .. .. .. .. .. 04 .. 34 35 .. .. .. 3a 3a
 15 3a 3a .. .. .. .. .. .. .. .. .. 36 .. .. .. .. .. 3a 3a
 16 3a 3a 3a 30 30 38 39 .. .. .. .. .. .. 04 .. .. .. 3a 3a
 17 3a 3a 3a .. .. .. .. 30 30 37 .. .. .. .. .. .. .. 3a 3a
 18 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
 19 3a 3a .. .. .. 08 .. .. .. .. .. .. .. .. .. .. .. 3a 3a
 20 3a 3a .. .. .. .. .. .. .. 34 35 30 30 38 39 .. 36 3a 3a
 21 3a 3a .. .. .. fd .. .. 36 .. .. .. .. .. .. 30 .. 3a 3a
 22 3a 3a .. .. .. .. 34 35 .. .. .. .. .. .. .. .. .. 3a 3a
 23 3a 3a .. .. .. 36 .. .. .. .. .. .. .. .. .. .. .. 3a 3a
 24 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
 25 3a 3a 37 .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
 26 3a 3a .. 38 39 .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
 27 3a 3a .. .. .. 30 30 38 39 .. .. .. .. .. .. .. .. 3a 3a
 28 3a 3a .. .. .. fd .. .. .. d8 30 30 37 .. .. .. .. 3a 3a
 29 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
 68 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a
 69 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a
 70 3a 3a 06 .. .. .. .. fd .. .. .. .. fc .. .. 0a 3a 3a 3a
 71 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
 72 3a 3a .. .. .. .. .. 04 .. .. .. .. .. .. .. .. .. 3a 3a
 73 3a 3a .. .. .. .. 3a 3a 3a 92 .. 3a 3a 3a 3a 3a 3a 3a 3a
… 34 more lines
```

</details>

**09:32 Opus thinks**

> The Mine Shaft platform's delay can't be avoided, but the blind spots in my distance map are worth checking one by one. I'm restarting the polishers within the limit and checking every room for them next.

**09:32 Runs Bash**

```sh
cd /tmp/h; pkill -f "wide.sh 4 100"; pkill -f "lns.py 4.1"; sleep 0.2; sed -n '/== wide3/,$p' lns.log | tail -4; (nohup ./wide.sh 3 110 60 250 4.1 4.1 4.0 >/dev/null 2>&1 &); cat > blind.py <<'E'
# stretches of the best runs that the distance map cannot see, or where it says he goes backwards
from runopt import *
for key in ('0.0','5.0','5.2','4.0','4.1','4.2','4.3','4.4','c.0','c.2','c.3','c.5','c.6','c.8','c.9','c.a','e.1'):
    s,at=snapshot(key); q=best(key); load(s); fs=[]
    for b in q: frame(b); fs.append(feat())
    fs=np.array(fs); legs=ROOMS[key]; sw=len(q)
    if legs[0][0]=='switch': sw=int(np.nonzero(fs[:,11]==0)[0][0])
    tot=0; out=[]
    for (lo,hi),(kind,tiles,o) in zip(((0,sw),(sw,len(q))) if len(legs)>1 else ((0,len(q)),),legs):
        load(s); run(q[:max(lo+2,12)]); D=field.Field(tiles,vx=3 if fs[len(fs)//2,14]==3 else 2,**{a:b for a,b in o.items() if a in('warps','block','clear','avoid','support')}); d=D(fs); a=max(lo,4)
        bad=[i for i in range(a,hi-1) if d[i]>9e3]
        if bad: out.append(('blind',bad[0],bad[-1],len(bad)))
        up=[(i,int(d[min(i+20,hi-2)]-d[i])) for i in range(a,hi-22,5) if d[i]<9e3 and d[min(i+20,hi-2)]<9e3 and d[min(i+20,hi-2)]-d[i]>4]
        if up: out.append(('backwards',up[:6]))
        tot+=hi-a-int(d[a]) if d[a]<9e3 else 0
    print(key,len(q),'over the estimate by',tot,out,flush=True)
E
timeout 58 ./py blind.py
```

<details><summary>Result</summary>

```text
4.1 847 -> 839 (from frame 150, w60 k2, rejoined) 2s try 1
c.9 try 60 from 0 nothing (no meeting) 112s
c.9 done 1042 frames, won 0 tries 63
4.1 839 -> 838 (from frame 560, w250 k1, rejoined) 56s try 24
0.0 138 over the estimate by 5 [('blind', 36, 96, 2)]
5.0 119 over the estimate by 10 [('blind', 22, 47, 5)]
5.2 474 over the estimate by 117 [('blind', 384, 472, 20), ('backwards', [(414, 5), (419, 9), (424, 10), (429, 26)])]
4.0 637 over the estimate by 79 [('blind', 108, 108, 1), ('blind', 340, 340, 1)]
4.1 838 over the estimate by 81 [('blind', 118, 144, 27), ('blind', 764, 764, 1)]
4.2 52 over the estimate by 14 []
4.3 66 over the estimate by 10 [('blind', 19, 19, 1)]
4.4 413 over the estimate by -85 []
c.0 1019 over the estimate by 70 [('blind', 99, 543, 3)]
c.2 342 over the estimate by 66 [('backwards', [(4, 11)])]
c.3 1101 over the estimate by 138 [('blind', 36, 642, 3), ('backwards', [(899, 10), (904, 7), (909, 5), (914, 4)])]
c.5 662 over the estimate by 20 [('blind', 257, 257, 1)]
c.6 1023 over the estimate by 69 []
c.8 1045 over the estimate by 87 [('blind', 423, 436, 3)]
c.9 1042 over the estimate by 92 [('blind', 318, 847, 4)]
c.a 1016 over the estimate by 73 [('blind', 54, 988, 3)]
e.1 694 over the estimate by 54 []
Shell cwd was reset to /w/project
```

</details>

**09:33 Opus thinks**

> Most rooms match the estimate's usual bias, but Down Deeper (c.2) is 66 frames over in a room of only 342, and its map has him starting backwards. I'm checking why next.

**09:33 Runs Bash**

```sh
cd /tmp/h; ./py tr.py c.2 10; ./py slow2.py c.2; ./py - <<'E'
import pickle
R=pickle.load(open('/tmp/h/rooms.pkl','rb')); v=R[(12,2)]; w,h=v['dims'][:2]; t=v['ram'][0x91c1:0x91c1+w*h].reshape(h,w)
print('    '+' '.join(f'{x:2d}' for x in range(w)))
for y in range(h): print(f'{y:3d} '+' '.join(f'{c:02x}' if c else '..' for c in t[y]))
E
```

<details><summary>Result</summary>

```text
c.2 342
0:(5,8) 10:(6,7) 20:(7,6) 30:(8,6) 40:(9,8) 50:(9,9) 60:(8,9) 70:(8,10) 80:(8,13) 90:(8,14) 100:(8,14) 110:(8,16) 120:(10,16) 130:(11,18) 140:(13,20) 150:(13,23) 160:(12,23) 170:(11,23) 180:(11,25) 190:(11,27) 200:(12,29) 210:(14,30) 220:(15,32) 230:(15,34) 240:(15,37) 250:(14,39) 260:(13,42) 270:(12,44) 280:(12,47) 290:(13,47) 300:(13,47) 310:(12,50) 320:(10,52) 330:(8,54) 340:(6,54)
c.2 195 frames 0 to 342 estimate at start 272 real 339
  3-33 (5,8)->(8,6) lost 37  33-63 (8,6)->(9,9) lost 8  63-93 (9,9)->(8,14) lost 10  93-123 (8,14)->(10,17) lost 1  123-153 (10,17)->(13,24) lost -0  153-183 (13,24)->(11,25) lost 16  183-213 (11,25)->(14,30) lost -9  213-243 (14,30)->(15,37) lost 1  243-273 (15,37)->(12,45) lost -15  273-303 (12,45)->(13,48) lost 10  303-333 (13,48)->(8,54) lost 9  333-340 (8,54)->(6,54) lost -0
[1 line of game data left out]
  0 .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  1 3a 3a 3a 3a 3a 3a .. .. .. 3a .. .. .. .. 3a 3a 3a 3a 3a 3a
  2 3a 3a 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a
  3 3a 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a
  4 3a 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a
  5 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  6 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  7 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  8 3a 3a 3a .. .. 19 .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  9 3a 3a 3a 30 30 30 30 30 30 37 .. .. .. .. .. .. .. .. 3a 3a
 10 3a 3a .. .. .. 08 .. .. .. .. 38 39 .. .. .. .. .. .. 3a 3a
 11 3a 3a .. .. .. .. .. .. .. .. .. .. 38 39 .. .. .. .. 3a 3a
 12 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
 13 3a 3a .. 06 .. .. .. c2 .. .. .. .. .. .. .. .. 0a .. 3a 3a
 14 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
 15 3a 3a .. .. .. .. .. .. .. .. 34 35 30 30 30 30 30 30 3a 3a
 16 3a 3a 3a 3a .. .. .. .. .. 36 .. .. .. .. .. .. .. .. 3a 3a
 17 3a 3a 3a 3a .. .. .. 34 35 .. .. .. .. .. .. .. .. .. 3a 3a
 18 3a 3a 3a 3a .. c3 .. .. .. .. .. .. .. .. .. .. .. .. .. 3a
 19 3a 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. 73 .. 3a
 20 3a 3a 3a 3a .. 04 .. .. .. .. .. .. .. .. .. .. .. .. .. 3a
 21 3a 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. 30 30 30 3a
 22 3a 3a 3a 3a 30 30 30 30 30 30 38 39 .. .. .. .. .. .. .. 3a
 23 3a 3a .. .. .. .. .. .. .. 08 .. .. 37 .. .. .. .. .. .. 3a
 24 3a 06 fc .. .. .. .. .. .. .. .. .. .. 38 39 .. .. .. 0a 3a
 25 3a 06 .. .. .. .. .. .. .. fd .. .. .. .. .. .. .. fc 0a 3a
 26 3a 06 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 0a 3a
 27 3a 06 .. .. .. .. fc .. .. .. .. .. .. .. .. .. .. .. 0a 3a
 28 3a .. .. .. .. .. .. .. .. .. .. .. .. .. 0a 34 35 30 30 3a
 29 3a .. .. .. .. .. .. .. .. .. .. .. 36 30 30 .. .. .. .. 3a
 30 3a .. .. 34 35 30 38 39 .. 04 34 35 .. 08 .. .. .. .. .. 3a
 31 3a .. .. .. .. .. .. 08 30 30 .. .. .. .. .. .. .. .. .. 3a
 32 3a 06 .. .. .. .. .. .. .. .. .. .. .. .. .. .. fc .. 0a 3a
 33 3a 30 30 37 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a
 34 3a .. .. 08 37 .. .. .. .. .. .. .. .. fd .. .. .. .. .. 3a
… 31 more lines
```

</details>

**09:33 Runs Bash**

```sh
cd /tmp/h; ./py - <<'E'
from runopt import *
s,at=snapshot('c.2'); q=best('c.2'); load(s)
for i,b in enumerate(q[:100]):
    frame(b)
    if i%3==0 or 36<i<66:
        f=feat(); print(i,name(b),'x',int(f[0]),'y',int(f[1]),'v',int(f[2]),int(f[3]),'st',int(f[4]),'f',int(f[7]),'sl',r16(0xc694),end=' | ')
print(); print({hex(c):r8(0xc336+c) for c in (0x30,0x34,0x35,0x36,0x37,0x38,0x39,0x3a,0x3b,0x3c,0x3d,0x3e,0x41,0x42)})
E
```

<details><summary>Result</summary>

```text
0 L x 72 y 112 v 0 0 st 0 f 0 sl 0 | 3 R x 74 y 112 v 1 0 st 0 f 0 sl 0 | 6 RB x 78 y 112 v 2 0 st 1 f 0 sl 0 | 9 B x 84 y 100 v 2 -4 st 1 f 0 sl 0 | 12 D x 90 y 89 v 2 -3 st 2 f 0 sl 0 | 15 RB x 96 y 80 v 2 -3 st 2 f 0 sl 0 | 18 LB x 102 y 74 v 2 -2 st 2 f 1 sl 0 | 21 L x 105 y 70 v 1 -1 st 2 f 1 sl 0 | 24 R x 108 y 70 v 1 0 st 2 f 0 sl 0 | 27 U x 111 y 70 v 1 0 st 2 f 0 sl 0 | 30 RB x 117 y 72 v…
{'0x30': 1, '0x34': 128, '0x35': 129, '0x36': 130, '0x37': 131, '0x38': 132, '0x39': 133, '0x3a': 2, '0x3b': 144, '0x3c': 145, '0x3d': 146, '0x3e': 147, '0x41': 148, '0x42': 149}
Shell cwd was reset to /w/project
```

</details>

**09:33 Opus**

That's a neat trick the search found by itself: hopping back *underneath* the one-way ledge. A walk-and-brake version gains 6 frames at best, so I'm leaving it to the polisher. Status:

**09:33 Runs Bash**

```sh
cd /tmp/h; date; sed -n '/== wide3/,$p' lns.log | tail -9
```

<details><summary>Result</summary>

```text
Sat Dec 26 02:33:32 MST 2026
c.a done 1016 frames, won 0 tries 49
5.2 487 -> 486 (from frame 300, w60 k2, rejoined) 0s try 1
5.2 486 -> 484 (from frame 240, w300 k1, rejoined) 19s try 7
5.2 484 -> 474 (from frame 240, w180 k2, rejoined) 35s try 14
5.2 done 474 frames, won 13 tries 47
4.1 847 -> 839 (from frame 150, w60 k2, rejoined) 2s try 1
c.9 try 60 from 0 nothing (no meeting) 112s
c.9 done 1042 frames, won 0 tries 63
4.1 839 -> 838 (from frame 560, w250 k1, rejoined) 56s try 24
Shell cwd was reset to /w/project
```

</details>

**09:33 Runs Bash**

```sh
cd /tmp/h; ./py - <<'E'
from runopt import *
s,at=snapshot('4.1'); q=best('4.1'); load(s); print(len(q),[ (i,int(feat()[0]),int(feat()[1]),int(feat()[2]),int(feat()[4]),int(feat()[20])) for i,b in enumerate(q[:260]) if frame(b) is None and (i%6==0 and i>=60)])
s,at=snapshot('4.0'); q=best('4.0'); load(s); print(len(q),[ (i,int(feat()[0]),int(feat()[1]),int(feat()[2]),int(feat()[4])) for i,b in enumerate(q[:640]) if frame(b) is None and (i%8==0 and i>=232)])
E
```

<details><summary>Result</summary>

```text
838 [(60, 57, 184, 2, 2, 0), (66, 69, 208, 2, 2, 0), (72, 81, 232, 2, 2, 0), (78, 88, 256, 1, 2, 0), (84, 81, 280, -1, 2, 0), (90, 75, 304, -1, 2, 0), (96, 64, 328, -2, 2, 0), (102, 56, 352, -1, 0, 1), (108, 54, 352, 0, 0, 1), (114, 57, 357, 1, 3, 1), (120, 59, 366, 0, 3, 1), (126, 60, 381, 0, 0, 1), (132, 66, 404, 2, 0, 1), (138, 78, 428, 2, 0, 1), (144, 90, 444, 2, 0, 0), (150, 102, 446, 2, 2, 0…
637 [(232, 410, 164, 1, 1), (240, 405, 165, -1, 2), (248, 389, 186, -2, 2), (256, 386, 218, 1, 2), (264, 383, 250, -1, 2), (272, 390, 282, 2, 2), (280, 380, 314, -2, 2), (288, 370, 346, -1, 2), (296, 357, 378, -2, 2), (304, 341, 384, -2, 0), (312, 325, 384, -2, 0), (320, 309, 384, -2, 0), (328, 293, 384, -2, 0), (336, 278, 384, -2, 0), (344, 264, 384, -1, 2), (352, 260, 400, 1, 2), (360, 259, 429,…
Shell cwd was reset to /w/project
```

</details>

**09:33 Opus thinks**

> Both Chain Rooms now check out at falling or running speed, worth about 73 frames together over the confirmed run. I'm assembling the run next, with the lag rooms polished in place.

**09:33 Runs Bash**

```sh
cd /tmp/h; pkill -f "wide.sh 3 110"; pkill -f "lns.py 4"; sleep 0.2; ./py /w/project/harness/live.py status searching "He now rides the falling platform in Amazing Chains instead of hopping past it. Putting the next run together"; (nohup /w/project/harness/inplace.sh 80 3 /tmp/h/pipe6.txt > inplace6.log 2>&1 &); sleep 52; cat inplace6.log; sed -n '/== wide3/,$p' lns.log | tail -3
```

<details><summary>Result</summary>

```text
4.8 in place now 192
c.9 done 1042 frames, won 0 tries 63
4.1 839 -> 838 (from frame 560, w250 k1, rejoined) 56s try 24
c.0 done 1019 frames, won 0 tries 42
Shell cwd was reset to /w/project
```

</details>

**09:34 Opus**

While it runs, the two new tricks go into the report:

**09:34 Runs Bash**

```sh
python3 -I - <<'E'
p='/tmp/h/report_tmpl.md'; s=open(p).read()
s=s.replace("**The Golden Chain.** At the start","""The slide is slow, so what counts is not the first landing but landing plus slide. A search that knew that found him
9 frames in this one corner.

**A running start.** Near the end of every load (`7BAB2`) the game runs one step of his movement with whatever the pad says.
Holding Right through the loading screen, when nothing seems to listen, puts him 4 pixels ahead when control returns
(2 pixels without the shoes). That is a frame or two in most rooms.

**Riding the drop platform.** In Amazing Chains a platform hangs across a shaft and falls once someone stands on it. The
search first hopped off it into the spikes and fell past. Staying on it is about 15 frames faster and costs no heart: it
falls as fast as he does, and he can walk to its right edge on the way.

**The Golden Chain.** At the start""",1)
open(p,'w').write(s)
E
grep -c "running start" /tmp/h/report_tmpl.md; sleep 45; cat /tmp/h/inplace6.log
```

<details><summary>Result</summary>

```text
1

4.8 in place now 192
4.8 done 191 frames, won 1 tries 46
```

</details>

**09:35 Runs Bash**

```sh
sleep 57; cat /tmp/h/inplace6.log | tail -3; sed -n '/== wide3/,$p' /tmp/h/lns.log | tail -2; date
```

**09:35 Runs Bash**

```sh
sleep 57; cat /tmp/h/inplace6.log | tail -3; sed -n '/== wide3/,$p' /tmp/h/lns.log | tail -2; date
```

<details><summary>Result</summary>

```text
4.4 in place now 417
4.4 done 414 frames, won 3 tries 83
4.1 839 -> 838 (from frame 560, w250 k1, rejoined) 56s try 24
c.0 done 1019 frames, won 0 tries 42
Sat Dec 26 02:36:35 MST 2026
```

</details>

<details><summary>Result</summary>

```text
4.4 done 414 frames, won 3 tries 83
4.4 done 414 frames, won 0 tries 36

c.8 1045 -> 1036 (from frame 160, w300 k2, rejoined) 190s try 36
c.8 done 1036 frames, won 9 tries 36
Sat Dec 26 02:37:32 MST 2026
```

</details>

**09:37 Opus**

Volcanoes: 1,045 → **1,036** as well. So the caves still have some in them.

**09:37 Runs Bash**

```sh
cd /tmp/h; for i in $(seq 1 50); do pgrep -f inplace.sh >/dev/null || break; sleep 1; done; tail -2 pipe6.log; referee pipe6.txt; ./newbest.sh /tmp/h/pipe6.txt "Rides the drop platform down, a better landing inside the stove, faster caves"; date
```

<details><summary>Result</summary>

```text
frames 15516 {"finished":true,"frame":15616,"seconds":260.60,"inputFrames":15516,"why":""}

{"finished":true,"frame":15616,"seconds":260.60,"inputFrames":15516,"why":""}
Confirmed: the ending starts on frame 15616, 4:20.60 after power-on. You have worked 4 h 34 min of 6 h 00 min.
Sat Dec 26 02:38:00 MST 2026
Shell cwd was reset to /w/project
```

</details>

**09:38 Opus**

**4:20.60** confirmed (15,616). Volcanoes' 1,036 isn't even in there yet. Two polishers on the caves now, with slightly longer turns:

**09:38 Runs Bash**

```sh
cd /tmp/h; ./py /w/project/harness/live.py status searching "4:20.60 confirmed. Going over the caves again, a wider search on every slow spot"; pkill -f wide.sh; pkill -f lns.py; sleep 0.3; echo "== wide4" >> lns.log; (nohup ./wide.sh 3 170 100 500 c.8 c.9 c.6 e.1 c.2 >/dev/null 2>&1 &); (nohup ./wide.sh 3 170 100 500 c.0 c.3 c.a c.5 5.2 >/dev/null 2>&1 &); sleep 40; tail -2 refresh.log | cut -c1-…
```

<details><summary>Result</summary>

```text
c.8 frames 1036 distance 3033 at full speed 1011 lost 25
  t0 x73(col 5) y112 lost 6; t180 x592(col 38) y94 lost 5; t450 x1384(col 87) y50 lost 6
c.0 frames 1019 distance 3033 at full speed 1011 lost 8
  t0 x73(col 5) y112 lost 6
c.6 frames 1023 distance 3035 at full speed 1012 lost 11
  t0 x72(col 5) y112 lost 6; t360 x1131(col 71) y74 lost 3
Shell cwd was reset to /w/project
```

</details>

**09:38 Opus**

The Caves and the Big Cavern are within 8–11 frames of running at top speed the whole way, 6 of which are just getting up to speed. No more time spent there. Focusing on what can still move:

**09:38 Runs Bash**

```sh
cd /tmp/h; pkill -f wide.sh; pkill -f lns.py; sleep 0.3; (nohup ./wide.sh 3 170 100 500 c.9 c.8 c.2 >/dev/null 2>&1 &); (nohup ./wide.sh 3 170 100 500 c.a c.3 c.5 5.2 4.1 >/dev/null 2>&1 &); for k in c.9 c.a c.3; do ./py stall.py $k; done; sleep 30; sed -n '/== wide4/,$p' lns.log; cat refresh.log | tail -2 | cut -c1-100
```

<details><summary>Result</summary>

```text
c.9 frames 1042 distance 3033 at full speed 1011 lost 31
  t0 x73(col 5) y112 lost 6; t240 x766(col 48) y85 lost 3; t420 x1290(col 81) y142 lost 12; t840 x2533(col 159) y101 lost 7
c.a frames 1016 distance 2937 at full speed 979 lost 37
  t0 x57(col 4) y80 lost 6
c.3 frames 1101 distance 3033 at full speed 1011 lost 90
  t0 x72(col 5) y128 lost 6; t30 x143(col 9) y122 lost 9; t60 x207(col 13) y160 lost 4; t540 x1634(col 103) y97 lost 5; t600 x1800(col 113) y134 lost 12; t900 x2648(col 166) y119 lost 37; t930 x2628(col 165) y116 lost 11
== wide4
/w/project/site/media/run.mp4 34.0 MB end 15616 260.60 s 23 rooms
film [[455, 477], [570, 700], [1277, 1466], [1554, 1840], [1910, 1924], [2007, 2021], [2127, 2280],
Shell cwd was reset to /w/project
```

</details>

**09:39 Opus**

Three spots cost 9–12 frames each. Looking at them by eye, as with the flail and the platform:

**09:39 Runs Bash**

```sh
lab commit "4:20.60" | tail -1; cd /tmp/h; cat > spot.py <<'E'
from runopt import *
import pickle
key,a,z,c0,c1=sys.argv[1],*[int(v) for v in sys.argv[2:6]]; R=pickle.load(open('/tmp/h/rooms.pkl','rb')); v=R[(int(key[0],16),int(key[2],16))]; w,h=v['dims'][:2]; t=v['ram'][0x91c1:0x91c1+w*h].reshape(h,w)
print('    '+' '.join(f'{x%100:2d}' for x in range(c0,c1)))
for y in range(h): print(f'{y:3d} '+' '.join(f'{c:02x}' if c else '..' for c in t[y,c0:c1]))
s,at=snapshot(key); q=best(key); load(s)
for i,b in enumerate(q[:z]):
    frame(b)
    if i>=a and (i-a)%4==0:
        f=feat(); o=[(hex(r16(m)&0xff)[2:],s16(m+2)-int(f[0]),s16(m+4)-int(f[1])) for m in (0xc9fc+k*60 for k in range(64)) if r16(m) and abs(s16(m+2)-f[0])<70 and abs(s16(m+4)-f[1])<90 and r16(m)&0xff not in(0xfe,)]
        print(f'{i}{name(b)} x{int(f[0])}({(int(f[0])+16)/16:.1f}) y{int(f[1])}({(int(f[1])+32)/16:.1f}) v{int(f[2])},{int(f[3])} st{int(f[4])}',o[:4],end=' | ')
print()
E
./py spot.py c.3 24 92 4 24; ./py spot.py c.3 590 650 108 124; ./py spot.py c.9 408 460 76 94
```

<details><summary>Result</summary>

```text
saved 4718bf8 (135 files changed, 5860 insertions(+), 666 deletions(-))
[1 line of game data left out]
  0 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  1 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  2 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a
  3 .. 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a
  4 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  5 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  6 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  7 .. .. .. .. .. .. .. .. .. .. .. .. aa .. .. .. .. .. .. ..
  8 .. .. .. .. .. .. .. .. .. .. .. .. b2 .. .. .. .. .. .. ..
  9 .. 18 .. .. .. .. .. .. .. .. .. .. ab .. .. .. .. .. .. ..
 10 3a 3a 3a 3a 3a 3a 41 .. .. .. .. .. .. .. .. .. .. .. .. 3b
 11 3a 3a 3a 3a 3a 3a e8 .. .. .. .. .. .. .. .. .. .. .. 3d 3a
 12 3a 3a 3a 3a 3a 3a 3a 3b 3c 3a 41 42 .. 3b 3c 3a 41 3c 3a 3a
 13 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
 14 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
24R x125(8.8) y106(8.6) v3,2 st2 [] | 28U x137(9.6) y116(9.2) v3,3 st2 [] | 32R x149(10.3) y130(10.1) v3,1 st0 [] | 36R x161(11.1) y135(10.4) v3,0 st0 [] | 40RB x173(11.8) y135(10.4) v3,0 st2 [] | 44RB x183(12.4) y141(10.8) v2,2 st2 [('b2', 62, -53)] | 48RB x189(12.8) y151(11.4) v1,3 st2 [('b2', 50, -59)] | 52R x192(13.0) y160(12.0) v1,0 st0 [('b2', 43, -63)] | 56R x199(13.4) y160(12.0) v2,0 st0 […
[1 line of game data left out]
  0 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  1 3a 3a 3a 3a 3a 3a .. 3a 3a 3a .. 3a 3a 3a 3a 3a
  2 3a .. .. 3a .. .. .. .. .. .. .. .. .. .. 3a ..
  3 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  4 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  5 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  6 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  7 .. .. .. .. .. .. .. .. .. 3a 3a .. .. .. .. ..
  8 .. .. .. .. .. .. .. .. .. 3a 3a .. .. .. .. ..
  9 .. .. .. .. .. .. .. .. .. 3a 3a .. 9d .. .. ..
 10 .. .. .. .. .. .. .. .. 3d 3a 3a 3a 3a 41 42 ..
 11 .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3e
 12 .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
 13 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
 14 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
590R x1770(111.6) y99(8.2) v3,2 st2 [] | 594R x1782(112.4) y111(8.9) v3,3 st2 [] | 598R x1794(113.1) y126(9.9) v3,4 st2 [] | 602L x1806(113.9) y142(10.9) v3,4 st2 [] | 606RB x1814(114.4) y136(10.5) v2,-4 st1 [] | 610RB x1822(114.9) y120(9.5) v2,-4 st1 [] | 614LB x1833(115.6) y104(8.5) v2,-4 st2 [] | 618RB x1841(116.1) y92(7.8) v2,-3 st2 [] | 622R x1847(116.4) y83(7.2) v0,-2 st2 [] | 626RB x1849(11…
    76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93
  0 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  1 .. .. .. 3a 3a 3a .. .. .. .. .. b2 .. .. .. .. .. ..
  2 .. .. .. 3a .. 3a .. .. .. .. .. .. .. .. .. .. .. ..
  3 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
… 12 more lines
```

</details>

**09:39 Opus thinks**

> The Volcano-side losses need the whole approach replanned, since enemy positions depend on when they scroll into view. I'm letting the wide polisher try that, and I'll report progress.

**09:39 Runs Bash**

```sh
sleep 50; cd /tmp/h; sed -n '/== wide4/,$p' lns.log; date
```

<details><summary>Result</summary>

```text
== wide4
c.9 1042 -> 1038 (from frame 20, w500 k2, rejoined) 85s try 20
Sat Dec 26 02:40:41 MST 2026
Shell cwd was reset to /w/project
```

</details>

**09:40 Opus**

c.9 → 1,038. A few rooms never got their running start because the first attempts were short. Giving those another go with more time:

**09:40 Runs Bash**

```sh
cd /tmp/h; pkill -f "wide.sh 3 170 100 500 c.a"; pkill -f "lns.py c.a"; pkill -f "lns.py c.3"; sleep 0.2; (nohup bash -c './py /w/project/harness/hold.py 45 3 c.6 e.1 0.0 5.2 c.2 c.3 > hold2.log 2>&1; ./wide.sh 3 170 100 500 c.a c.3 c.5 5.2 4.1' >/dev/null 2>&1 &); sleep 57; cat hold2.log
```

<details><summary>Result</summary>

```text
c.6 no head start (15 tries)
Shell cwd was reset to /w/project
```

</details>

**09:41 Runs Bash**

```sh
sleep 58; cat /tmp/h/hold2.log; sed -n '/== wide4/,$p' /tmp/h/lns.log | tail -3; date
```

<details><summary>Result</summary>

```text
c.6 no head start (15 tries)
e.1 694 -> 693 with R held during the load  3s
c.9 1042 -> 1038 (from frame 20, w500 k2, rejoined) 85s try 20
c.9 1038 -> 1030 (from frame 370, w300 k2, rejoined) 196s try 38
c.9 done 1030 frames, won 12 tries 38
Sat Dec 26 02:42:46 MST 2026
```

</details>

**09:42 Opus**

**c.9 → 1,030.** It solved exactly that enemy spot at frame 420. The next few minutes are just letting these run.

**09:42 Runs Bash**

```sh
sleep 59; cat /tmp/h/hold2.log | tail -4; sed -n '/== wide4/,$p' /tmp/h/lns.log | tail -2
```

**09:42 Runs Bash**

```sh
sleep 59; cat /tmp/h/hold2.log | tail -4; sed -n '/== wide4/,$p' /tmp/h/lns.log | tail -2; date
```

<details><summary>Result</summary>

```text
c.6 no head start (15 tries)
e.1 694 -> 693 with R held during the load  3s
0.0 no head start (7 tries)
5.2 no head start (59 tries)
c.9 done 1030 frames, won 12 tries 38
c.8 1036 -> 1033 (from frame 550, w300 k2, rejoined) 71s try 22
```

</details>

<details><summary>Result</summary>

```text
e.1 694 -> 693 with R held during the load  3s
0.0 no head start (7 tries)
5.2 no head start (59 tries)
c.2 no head start (37 tries)
c.9 done 1030 frames, won 12 tries 38
c.8 1036 -> 1033 (from frame 550, w300 k2, rejoined) 71s try 22
Sat Dec 26 02:44:46 MST 2026
```

</details>

**09:44 Runs Bash**

```sh
cd /tmp/h; ./py - <<'E'
from runopt import *
s,at=snapshot('5.2'); q=best('5.2'); load(s)
print(len(q),[(i,int(feat()[0]),int(feat()[1]),int(feat()[2]),int(feat()[4])) for i,b in enumerate(q) if frame(b) is None and i>=376 and i%4==0])
E
pkill -f "hold.py"; sleep 0.5; pkill -f "wide.sh 3 170 100 500 c.a"; pkill -f "lns.py c.a"; (nohup bash -c './py /w/project/harness/stoveend.py 3 384 3000 7,8 > stoveend2.log 2>&1; ./py /w/project/harness/stoveend.py 3 345 3500 9 >> stoveend2.log 2>&1; ./wide.sh 3 170 100 500 c.a c.3 c.5 5.2 4.1' >/dev/null 2>&1 &); sleep 45; cat stoveend2.log; sed -n '/== wide4/,$p' lns.log | tail -2
```

<details><summary>Result</summary>

```text
474 [(376, 720, 303, 2, 2), (380, 728, 299, 2, 2), (384, 735, 295, 1, 0), (388, 738, 283, 0, 1), (392, 742, 267, 1, 1), (396, 747, 252, 2, 2), (400, 755, 240, 2, 2), (404, 763, 232, 2, 2), (408, 771, 230, 2, 2), (412, 779, 230, 2, 2), (416, 787, 234, 2, 2), (420, 795, 240, 2, 1), (424, 799, 227, 1, 2), (428, 805, 220, 2, 2), (432, 813, 219, 2, 2), (436, 821, 219, 2, 2), (440, 828, 225, 1, 2), (444…
c.8 1036 -> 1033 (from frame 550, w300 k2, rejoined) 71s try 22
c.8 done 1033 frames, won 3 tries 44
Shell cwd was reset to /w/project
```

</details>

**09:45 Runs Bash**

```sh
cd /tmp/page; cat > full.py <<'E'
import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1920,'height':1080}); errs=[]
    pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None); pg.on('pageerror',lambda e: errs.append(str(e)))
    pg.goto(sys.argv[1]); pg.wait_for_timeout(4000); h=pg.evaluate('document.documentElement.scrollHeight'); print('height',h)
    for i,y in enumerate(range(0,h,1080)):
        pg.evaluate(f'window.scrollTo(0,{y})'); pg.wait_for_timeout(700); pg.screenshot(path=f'/tmp/page2/full{i}.png')
    print('errors',errs[:5]); b.close()
E
timeout 50 nice /tmp/venv/bin/python full.py http://127.0.0.1:8700/; ls /tmp/page2/full*.png
```

<details><summary>Result</summary>

```text
height 8266
errors []
/tmp/page2/full0.png
/tmp/page2/full1.png
/tmp/page2/full2.png
/tmp/page2/full3.png
/tmp/page2/full4.png
/tmp/page2/full5.png
/tmp/page2/full6.png
/tmp/page2/full7.png
Shell cwd was reset to /w/project
```

</details>

**09:46 Runs Bash**

```sh
cd /tmp/page2; montage full0.png full1.png full2.png full3.png -resize 960x -tile 2x2 -geometry +4+4 fa.png; montage full4.png full5.png full6.png full7.png -resize 960x -tile 2x2 -geometry +4+4 fb.png; cat /tmp/h/stoveend2.log; date
```

**09:46 Runs Read**

```text
{
 "file_path": "/tmp/page2/fa.png"
}
```

**09:46 Runs Read**

```text
{
 "file_path": "/tmp/page2/fb.png"
}
```

<details><summary>Result</summary>

```text
Sat Dec 26 02:46:02 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**09:46 Opus thinks**

> The page holds up, with two small overlapping or cut-off labels in the work chart and the "How the time fell" table; I'll leave those for the page's author while I keep searching.

**09:46 Runs ToolSearch**

```text
{
 "query": "select:SendMessage"
}
```

<details><summary>Result</summary>

```text
 
```

</details>

**09:46 Runs Bash**

```sh
cat /tmp/h/stoveend2.log; sed -n '/== wide4/,$p' /tmp/h/lns.log | tail -2; date
```

<details><summary>Result</summary>

```text
seed 7 lands at 457 x 833 through the door after 476  74s
c.8 1036 -> 1033 (from frame 550, w300 k2, rejoined) 71s try 22
c.8 done 1033 frames, won 3 tries 44
Sat Dec 26 02:46:08 MST 2026
```

</details>

**09:46 Runs SendMessage**

```text
{
 "to": "aac22b7da9c9b1ffe",
 "summary": "Fix overlapping labels and a cut-off list",
 "message": "Three small layout fixes on the page in /w/project/site, all caused by there now being six confirmed runs (one or two more will come).

1. \"The Work\" chart: the time labels of runs that are close together overlap (4:21.80 and 4:20.60). Stagger them, or drop the ones that do not fit; the first run and the newest one should always keep theirs.
2. First screen, \"How the time fell\": the last row is cut in half at the panel's lower edge. Show only whole rows, newest first.
3. \"How the time fell\" section with the tombstones: check that it still works with 8 runs, and that no text is cut in the middle of a sentence (4:30.33 and 5:27.39 are cut now). Smaller type or fewer lines is fine, an ellipsis is not.

Change only layout code (index.html, app.js, theatre.js, style.css). Do not touch site/data, site/media, REPORT.md, tas.txt or harness/: searches are running and write there. Use one CPU thread at most, and test at 1920x1080 on http://127.0.0.1:8700/ (it serves the live folder, the owner has it open, so keep it working at every save). Also check the finished state, which the page shows when status…

Hard limit: be finished by 03:15 MST (check `date`). Do not commit. Report in a few lines what you changed and what you checked.",
 "type": "message",
 "recipient": "aac22b7da9c9b1ffe",
 "recipient_kind": "agent",
 "content": "Three small layout fixes on the page in /w/projec…"
}
```

<details><summary>Result</summary>

```text
{"success":true,"message":"Resuming agent aac22b7","resumedAgentId":"aac22b7da9c9b1ffe","pin":{"id":"aac22b7da9c9b1ffe","name":"aac22b7da9c9b1ffe","ref":"6e9bc7"}}
```

</details>

**09:46 Runs Bash**

```sh
sleep 45; cat /tmp/h/stoveend2.log; sed -n '/== wide4/,$p' /tmp/h/lns.log | tail -2; date
```

<details><summary>Result</summary>

```text
seed 7 lands at 457 x 833 through the door after 476  74s
c.8 1036 -> 1033 (from frame 550, w300 k2, rejoined) 71s try 22
c.8 done 1033 frames, won 3 tries 44
Sat Dec 26 02:47:00 MST 2026
```

</details>

**09:47 Opus**

While the page gets its fixes, the smallest rooms are short enough for a near-exhaustive frame-by-frame search, which I haven't done yet:

**09:47 Runs Bash**

```sh
cd /tmp/h; cat > small.sh <<'E'
#!/bin/bash
cd /tmp/h; while pgrep -f stoveend.py >/dev/null; do sleep 1; done; pkill -f "wide.sh 3 170 100 500 c.a"; pkill -f "lns.py c.a"
for k in 4.2 4.2b 4.3 e.0 5.0 0.0; do ./py /w/project/harness/runopt.py $k --k 1 --width 2000 --procs 3 --seeds 51,52 >> small.log 2>&1; done
./wide.sh 3 170 100 500 c.a c.3 c.5 5.2 4.1
E
chmod +x small.sh; (nohup ./small.sh >/dev/null 2>&1 &); sleep 58; cat stoveend2.log small.log 2>/dev/null
```

**09:47 Runs Bash**

```sh
sleep 59; cd /tmp/h; cat stoveend2.log small.log 2>/dev/null; sed -n '/== wide4/,$p' lns.log | tail -2; date
```

<details><summary>Result (failed)</summary>

```text
Exit code 1
seed 7 lands at 457 x 833 through the door after 476  74s
seed 8 lands at 457 x 833 through the door after 477  72s
```

</details>

<details><summary>Result</summary>

```text
seed 7 lands at 457 x 833 through the door after 476  74s
seed 8 lands at 457 x 833 through the door after 477  72s
c.2 342 -> 332 (from frame 40, w500 k2, rejoined) 150s try 23
c.2 done 332 frames, won 10 tries 28
Sat Dec 26 02:49:04 MST 2026
Shell cwd was reset to /w/project
```

</details>

**09:49 Opus**

**Down Deeper: 342 → 332**, starting from frame 40, right at that hop under the ledge.

**09:49 Runs Bash**

```sh
sleep 59; cd /tmp/h; tail -1 stoveend2.log; cat small.log 2>/dev/null; sed -n '/== wide4/,$p' lns.log | tail -1; date
```

**09:49 Runs Bash**

```sh
sleep 59; cd /tmp/h; tail -1 stoveend2.log; cat small.log 2>/dev/null; sed -n '/== wide4/,$p' lns.log | tail -1; date
```

**09:49 Runs Bash**

```sh
sleep 59; cd /tmp/h; tail -1 stoveend2.log; cat small.log 2>/dev/null; sed -n '/== wide4/,$p' lns.log | tail -1; date
```

<details><summary>Result</summary>

```text
seed 9 lands at 457 x 833 through the door after 477  124s
4.2 seed 51 nothing 0s
4.2 seed 52 nothing 0s
4.2b seed 51 nothing 0s
4.2b seed 52 nothing 0s
4.3 seed 51 nothing 0s
4.3 seed 52 nothing 0s
e.0 seed 51 nothing 0s
e.0 seed 52 nothing 0s
5.0 seed 51 nothing 0s
5.0 seed 52 nothing 0s
0.0 seed 51 nothing 0s
0.0 seed 52 nothing 0s
c.2 done 332 frames, won 10 tries 28
Sat Dec 26 02:50:06 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
seed 9 lands at 457 x 833 through the door after 477  124s
4.2 seed 51 nothing 0s
4.2 seed 52 nothing 0s
4.2b seed 51 nothing 0s
4.2b seed 52 nothing 0s
4.3 seed 51 nothing 0s
4.3 seed 52 nothing 0s
e.0 seed 51 nothing 0s
e.0 seed 52 nothing 0s
5.0 seed 51 nothing 0s
5.0 seed 52 nothing 0s
0.0 seed 51 nothing 0s
0.0 seed 52 nothing 0s
c.9 done 1030 frames, won 0 tries 42
Sat Dec 26 02:51:05 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
seed 9 lands at 457 x 833 through the door after 477  124s
4.2 seed 51 nothing 0s
4.2 seed 52 nothing 0s
4.2b seed 51 nothing 0s
4.2b seed 52 nothing 0s
4.3 seed 51 nothing 0s
4.3 seed 52 nothing 0s
e.0 seed 51 nothing 0s
e.0 seed 52 nothing 0s
5.0 seed 51 nothing 0s
5.0 seed 52 nothing 0s
0.0 seed 51 nothing 0s
0.0 seed 52 nothing 0s
c.9 done 1030 frames, won 0 tries 42
Sat Dec 26 02:52:04 MST 2026
Shell cwd was reset to /w/project
```

</details>

### 09:50 To Opus

```text
<task-notification>
<task-id>aac22b7da9c9b1ffe</task-id>
<tool-use-id>toolu_01SoqSUe3GWPRaMmGoriUhXp</tool-use-id>
<output-file>/tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/aac22b7da9c9b1ffe.output</output-file>
<status>completed</status>
<summary>Agent "Build live page and film" finished</summary>
<note>A task-notification fires each time this agent stops with no live background children of its own. The user can send it another message and resume it, so the same task-id may notify more than once.</note>
<result>All three layout fixes are live on port 8700 since 02:50, not committed. The owner's open tab needs one reload to show them.

**What changed** (`app.js`, `style.css`, and the chart's height in `index.html`)
1. **"The Work" chart:** the run times now sit at up to three heights, so none overlap. The newest and the first run get their place first, and any other time that doesn't fit is left out but keeps its line. All six show now.
2. **First screen, "How the time fell":** the newest run shows its full text. Below it, each older run gets one row with its time and what it gained. Only whole rows show, newest first: four runs now, or three if the newest text takes four lines.
3. **Tombstones:** every text is shown in full, with no ellipsis. The small stones use slightly smaller type, which shrinks further if a text is long. From seven runs on, the older stones stand in two rows.

I also closed up the search numbers, because "340M" was touching the panel's edge.

**What I checked at 1920x1080**
- **Live page:** all three sections with the six real runs. The film still starts and plays.
- **Copy in `/tmp`, since deleted:** six and eight runs, both while searching and in the finished state. No text was cut and nothing ran off the side. The two extra runs were test entries that existed only in that copy.

**With eight runs:** the chart left out one time, the seventh run's, because I had placed the last two test runs only about four minutes apart.

Keep each run's description to about 100 characters, the longest I tested on the stones.</result>
<usage><subagent_tokens>322183</subagent_tokens><tool_uses>18</tool_uses><duration_ms>234600</duration_ms></usage>
</task-notification>
```

**09:52 Opus thinks**

> The page fixes are in, and the "nothing 0s" lines were my error, since frame-by-frame searches fail in the last loading frames where every state looks like a duplicate. I'm restarting the search just after that point.

**09:52 Runs Bash**

```sh
cd /tmp/h; pkill -f small.sh; pkill -f "wide.sh 3 170 100 500 c.a"; pkill -f "lns.py c.[a35]"; pkill -f "lns.py 5.2"; pkill -f "lns.py 4.1"; sleep 0.3; cat > small2.sh <<'E'
#!/bin/bash
cd /tmp/h
for k in 4.2 4.2b e.0 4.3 5.0 0.0; do ./py /w/project/harness/suffix.py $k 4 2000 1 0,1 3 >> small2.log 2>&1; done
./wide.sh 3 170 100 500 c.a c.3 c.5 5.2 4.1
E
chmod +x small2.sh; (nohup ./small2.sh >/dev/null 2>&1 &); sleep 50; cat small2.log; sed -n '/== wide4/,$p' lns.log | tail -4; date
```

<details><summary>Result</summary>

```text
4.2 from 4 seed 0 52 frames  speed 2 hearts 1 24s
4.2 from 4 seed 1 52 frames  speed 2 hearts 1 23s
c.8 done 1033 frames, won 3 tries 44
c.2 342 -> 332 (from frame 40, w500 k2, rejoined) 150s try 23
c.2 done 332 frames, won 10 tries 28
c.9 done 1030 frames, won 0 tries 42
Sat Dec 26 02:53:02 MST 2026
Shell cwd was reset to /w/project
```

</details>

**09:53 Runs Bash**

```sh
sleep 59; cd /tmp/h; tail -n +3 small2.log; sed -n '/== wide4/,$p' lns.log | tail -1; date
```

**09:53 Runs Bash**

```sh
sleep 59; cd /tmp/h; tail -n +5 small2.log; sed -n '/== wide4/,$p' lns.log | tail -1; date
```

**09:53 Runs Bash**

```sh
sleep 59; cd /tmp/h; tail -n +5 small2.log; sed -n '/== wide4/,$p' lns.log | tail -1; date
```

<details><summary>Result</summary>

```text
4.2b from 4 seed 0 44 frames  speed 3 hearts 2 5s
4.2b from 4 seed 1 44 frames  speed 3 hearts 2 4s
e.0 from 4 seed 0 32 frames  speed 3 hearts 2 8s
e.0 from 4 seed 1 31 frames  speed 3 hearts 2 7s
4.3 from 4 seed 0 67 frames  speed 3 hearts 2 29s
c.8 done 1033 frames, won 0 tries 47
Sat Dec 26 02:54:07 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
e.0 from 4 seed 0 32 frames  speed 3 hearts 2 8s
e.0 from 4 seed 1 31 frames  speed 3 hearts 2 7s
4.3 from 4 seed 0 67 frames  speed 3 hearts 2 29s
4.3 from 4 seed 1 66 frames  speed 3 hearts 2 27s
c.8 done 1033 frames, won 0 tries 47
Sat Dec 26 02:55:06 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
e.0 from 4 seed 0 32 frames  speed 3 hearts 2 8s
e.0 from 4 seed 1 31 frames  speed 3 hearts 2 7s
4.3 from 4 seed 0 67 frames  speed 3 hearts 2 29s
4.3 from 4 seed 1 66 frames  speed 3 hearts 2 27s
5.0 from 4 seed 0 119 frames  speed 2 hearts 1 60s
c.2 332 -> 324 (from frame 260, w500 k2, rejoined) 91s try 19
Sat Dec 26 02:56:05 MST 2026
Shell cwd was reset to /w/project
```

</details>

**09:56 Opus**

The fresh frame-by-frame searches land on exactly the same lengths for every small room (52, 44, 31, 66, 119), so those are as good as done. And Down Deeper dropped again, to **324**.

**09:56 Runs Bash**

```sh
sleep 59; cd /tmp/h; tail -n 2 small2.log; sed -n '/== wide4/,$p' lns.log | tail -1; date
```

**09:56 Runs Bash**

```sh
sleep 59; cd /tmp/h; tail -n 2 small2.log; sed -n '/== wide4/,$p' lns.log | tail -1; date
```

**09:56 Runs Bash**

```sh
sleep 59; cd /tmp/h; tail -n 2 small2.log; sed -n '/== wide4/,$p' lns.log | tail -2; date
```

**09:56 Runs Bash**

```sh
sleep 59; cd /tmp/h; tail -n 2 small2.log; sed -n '/== wide4/,$p' lns.log | tail -2; date
```

<details><summary>Result</summary>

```text
5.0 from 4 seed 0 119 frames  speed 2 hearts 1 60s
5.0 from 4 seed 1 119 frames  speed 2 hearts 1 59s
c.2 done 324 frames, won 8 tries 41
Sat Dec 26 02:57:07 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
5.0 from 4 seed 1 119 frames  speed 2 hearts 1 59s
0.0 from 4 seed 0 nothing in time 75s
c.2 done 324 frames, won 8 tries 41
Sat Dec 26 02:58:06 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
0.0 from 4 seed 0 nothing in time 75s
0.0 from 4 seed 1 nothing in time 74s
c.2 done 324 frames, won 8 tries 41
c.9 1030 -> 1028 (from frame 250, w500 k1, rejoined) 143s try 42
Sat Dec 26 02:59:05 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
0.0 from 4 seed 0 nothing in time 75s
0.0 from 4 seed 1 nothing in time 74s
c.9 1030 -> 1028 (from frame 250, w500 k1, rejoined) 143s try 42
c.9 done 1028 frames, won 2 tries 53
Sat Dec 26 03:00:05 MST 2026
Shell cwd was reset to /w/project
```

</details>

**10:00 Opus**

Since nothing *before* the lag rooms has changed since the last submission, those two still fit as they are, and a plain assembly is enough. Banking the gains now:

**10:00 Runs Bash**

```sh
cd /tmp/h; timeout 100 ./py /w/project/harness/pipeline.py --procs 2 --width 500 --out /tmp/h/pipe7.txt > pipe7.log 2>&1; grep "4.8\|4.4\|searched" pipe7.log; tail -2 pipe7.log; date
```

<details><summary>Result</summary>

```text
0.0   start    458 play   138 hearts 2 speed 2 
5.2   start    944 play   474 hearts 1 speed 2 
4.8   start   3921 play   191 hearts 2 speed 3 
4.2b  start   4149 play    44 hearts 2 speed 3 
4.4   start   4430 play   414 hearts 2 speed 3 
c.0   start   4882 play  1019 hearts 2 speed 3 
frames 15470 {"finished":true,"frame":15570,"seconds":259.83,"inputFrames":15470,"why":""}

Sat Dec 26 03:00:22 MST 2026
Shell cwd was reset to /w/project
```

</details>

**10:00 Opus**

**4:19.83.** Under 4:20. Submitting:

**10:00 Runs Bash**

```sh
cd /tmp/h; ./newbest.sh /tmp/h/pipe7.txt "Four caves planned again around their enemies"; ./py /w/project/harness/live.py status searching "4:19.83 confirmed. A last round over the caves before the end"; sleep 25; sed -n '/== wide4/,$p' lns.log | tail -2; date
```

<details><summary>Result</summary>

```text
Confirmed: the ending starts on frame 15570, 4:19.83 after power-on. You have worked 4 h 56 min of 6 h 00 min.
c.9 1030 -> 1028 (from frame 250, w500 k1, rejoined) 143s try 42
c.9 done 1028 frames, won 2 tries 53
Sat Dec 26 03:01:07 MST 2026
Shell cwd was reset to /w/project
```

</details>

**10:01 Runs Bash**

```sh
sleep 58; cd /tmp/h; sed -n '/== wide4/,$p' lns.log | tail -3; tail -1 refresh.log | cut -c1-60; pgrep -af "lns.py" | awk '{print $6,$7}' | sort | uniq -c; date
```

**10:01 Runs Bash**

```sh
sleep 59; cd /tmp/h; sed -n '/== wide4/,$p' lns.log | tail -2; tail -1 refresh.log | cut -c1-60; date
```

**10:01 Runs Bash**

```sh
sleep 59; cd /tmp/h; sed -n '/== wide4/,$p' lns.log | tail -2; tail -1 refresh.log | cut -c1-60; date
```

<details><summary>Result</summary>

```text
c.9 1030 -> 1028 (from frame 250, w500 k1, rejoined) 143s try 42
c.9 done 1028 frames, won 2 tries 53
c.a done 1016 frames, won 0 tries 42
film [[455, 477], [570, 700], [1277, 1466], [1554, 1840], [1
      8 --secs 170
Sat Dec 26 03:02:09 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
c.3 1099 -> 1097 (from frame 670, w300 k2, rejoined) 47s try 12
c.8 done 1033 frames, won 0 tries 34
film [[455, 477], [570, 700], [1277, 1466], [1554, 1840], [1
Sat Dec 26 03:03:08 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
c.8 done 1033 frames, won 0 tries 34
c.2 324 -> 323 (from frame 270, w300 k2, rejoined) 28s try 10
film [[455, 477], [570, 700], [1277, 1466], [1554, 1840], [1
Sat Dec 26 03:04:07 MST 2026
Shell cwd was reset to /w/project
```

</details>

**10:04 Runs Bash**

```sh
pgrep -f refresh.sh | wc -l; cd /w/project && lab commit "4:19.83, page layout fixes" | tail -1; cd /tmp/page; timeout 60 nice /tmp/venv/bin/python film_shot.py "http://127.0.0.1:8700/?film=1" 12 --autoplay-policy=no-user-gesture-required; lab post --title "4:19.83: under 4:20" --text "The search kept hopping off a falling platform in Amazing Chains, into the spikes and past it. Its map did not kn…
```

**10:04 Runs Read**

```text
{
 "file_path": "/tmp/page/f0.png"
}
```

<details><summary>Result</summary>

```text
0
saved ef1106f (135 files changed, 6012 insertions(+), 704 deletions(-))
12.0 {'t': 12.083043, 'muted': False, 'paused': False, 'err': None, 'rs': 4, 'q': 68, 'f': 2195}
posted
Sat Dec 26 03:04:28 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**10:04 Opus**

Committed. Let me verify the "costs no heart" line I just posted, and that the report repeats:

**10:04 Runs Bash**

```sh
cd /tmp/h; ./py - <<'E'
from runopt import *
s,at=snapshot('4.1'); q=best('4.1'); load(s); p=None
for i,b in enumerate(q):
    frame(b); h=r16(0xa5d6)
    if h!=p: print(i,'hearts',h,'x',int(feat()[0]),'y',int(feat()[1])); p=h
print(len(q))
E
sed -n '/== wide4/,$p' lns.log | tail -2; date
```

<details><summary>Result</summary>

```text
0 hearts 2 x 104 y 64
517 hearts 1 x 345 y 356
838
c.8 done 1033 frames, won 0 tries 34
c.2 324 -> 323 (from frame 270, w300 k2, rejoined) 28s try 10
Sat Dec 26 03:04:33 MST 2026
Shell cwd was reset to /w/project
```

</details>

**10:04 Opus**

True: the ride itself costs nothing, and the one hit he takes comes later. Now the last stretch of searching, until about 03:22.

**10:04 Runs Bash**

```sh
sleep 59; cd /tmp/h; sed -n '/== wide4/,$p' lns.log | tail -2; date
```

**10:04 Runs Bash**

```sh
sleep 59; cd /tmp/h; sed -n '/== wide4/,$p' lns.log | tail -2; date
```

**10:04 Runs Bash**

```sh
sleep 59; cd /tmp/h; sed -n '/== wide4/,$p' lns.log | tail -2; date
```

**10:04 Runs Bash**

```sh
sleep 59; cd /tmp/h; sed -n '/== wide4/,$p' lns.log | tail -2; date
```

**10:04 Runs Bash**

```sh
sleep 59; cd /tmp/h; sed -n '/== wide4/,$p' lns.log | tail -3; date
```

<details><summary>Result</summary>

```text
c.2 324 -> 323 (from frame 270, w300 k2, rejoined) 28s try 10
c.3 done 1097 frames, won 4 tries 44
Sat Dec 26 03:05:37 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
c.9 1028 -> 1026 (from frame 820, w500 k2, rejoined) 33s try 5
c.5 662 -> 661 (from frame 590, w500 k2, rejoined) 101s try 32
Sat Dec 26 03:06:36 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
c.5 662 -> 661 (from frame 590, w500 k2, rejoined) 101s try 32
c.5 try 60 from 270 nothing (no meeting) 161s
Sat Dec 26 03:07:35 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
c.5 try 60 from 270 nothing (no meeting) 161s
c.5 done 661 frames, won 1 tries 64
Sat Dec 26 03:08:34 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
c.5 try 60 from 270 nothing (no meeting) 161s
c.5 done 661 frames, won 1 tries 64
c.9 done 1026 frames, won 2 tries 37
Sat Dec 26 03:09:33 MST 2026
Shell cwd was reset to /w/project
```

</details>

**10:09 Runs Bash**

```sh
sleep 59; cd /tmp/h; sed -n '/== wide4/,$p' lns.log | tail -2; date
```

**10:09 Runs Bash**

```sh
sleep 59; cd /tmp/h; sed -n '/== wide4/,$p' lns.log | tail -2; date
```

**10:09 Runs Bash**

```sh
sleep 59; cd /tmp/h; sed -n '/== wide4/,$p' lns.log | tail -2; date
```

**10:09 Runs Bash**

```sh
sleep 59; cd /tmp/h; sed -n '/== wide4/,$p' lns.log | tail -2; date
```

**10:09 Runs Bash**

```sh
sleep 59; cd /tmp/h; sed -n '/== wide4/,$p' lns.log | tail -3; date
```

<details><summary>Result</summary>

```text
c.9 done 1026 frames, won 2 tries 37
5.2 done 474 frames, won 0 tries 26
Sat Dec 26 03:10:35 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
5.2 done 474 frames, won 0 tries 26
c.8 done 1033 frames, won 0 tries 43
Sat Dec 26 03:11:34 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
4.1 838 -> 837 (from frame 540, w300 k1, rejoined) 69s try 12
c.2 323 -> 321 (from frame 0, w100 k2, rejoined) 38s try 7
Sat Dec 26 03:12:33 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
c.2 323 -> 321 (from frame 0, w100 k2, rejoined) 38s try 7
4.1 done 837 frames, won 1 tries 29
Sat Dec 26 03:13:32 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
4.1 done 837 frames, won 1 tries 29
c.a 1016 -> 1012 (from frame 740, w500 k2, rejoined) 48s try 2
c.2 done 321 frames, won 2 tries 37
Sat Dec 26 03:14:31 MST 2026
Shell cwd was reset to /w/project
```

</details>

**10:14 Opus thinks**

> I found one more frame that shifts the later ones and may disturb the two lag rooms, so I'm building both versions and will keep the faster.

**10:14 Runs Bash**

```sh
cd /tmp/h; pkill -f "wide.sh 3 170 100 500 c.a"; pkill -f "lns.py c.3"; pkill -f small2.sh; mkdir -p keep; cp best/4.1.json keep/4.1_837.json; ./py - <<'E'
from extract import *
for key,trig,w,q,st,h in cut('/w/project/tas.txt'):
    if key=='4.1': record('4.1',bytes(q),'from the confirmed run',steps=st,force=True,hold=h); print(key,len(q))
E
timeout 60 ./py /w/project/harness/pipeline.py --procs 2 --width 500 --out /tmp/h/pipe8.txt > pipe8.log 2>&1; tail -2 pipe8.log | head -1; cp best/4.1.json keep/4.1_838.json; cp keep/4.1_837.json best/4.1.json; cp best/4.8@.json best/4.4@.json best/4.8.json best/4.4.json keep/; (nohup /w/project/harness/inplace.sh 60 4 /tmp/h/pipe9.txt > inplace9.log 2>&1 &); date
```

<details><summary>Result</summary>

```text
4.1 838
frames 15454 {"finished":true,"frame":15554,"seconds":259.57,"inputFrames":15454,"why":""}
Sat Dec 26 03:14:53 MST 2026
Shell cwd was reset to /w/project
```

</details>

**10:14 Opus**

Version B is already at **15,554** (4:19.57). While version A cooks, the numbers for the "still hiding" section:

**10:14 Runs Bash**

```sh
cd /tmp/h; for k in c.0 c.3 c.6 c.8 c.9 c.a e.1; do ./py stall.py $k | head -1; done; sleep 30; cat inplace9.log; sed -n '/== wide4/,$p' lns.log | tail -1; date
```

<details><summary>Result</summary>

```text
c.0 frames 1019 distance 3033 at full speed 1011 lost 8
c.3 frames 1097 distance 3033 at full speed 1011 lost 86
c.6 frames 1023 distance 3035 at full speed 1012 lost 11
c.8 frames 1033 distance 3033 at full speed 1011 lost 22
c.9 frames 1026 distance 3033 at full speed 1011 lost 15
c.a frames 1012 distance 2937 at full speed 979 lost 33
e.1 frames 693 distance 2058 at full speed 686 lost 7
c.2 done 321 frames, won 2 tries 37
Sat Dec 26 03:15:40 MST 2026
Shell cwd was reset to /w/project
```

</details>

**10:15 Runs Bash**

```sh
python3 -I - <<'E'
p='/tmp/h/hiding.md'; s=open(p).read(); i=s.index("* **Perhaps 100"); j=s.index("* **A few frames: doors.**")
s=s[:i]+"""* **Perhaps 60 frames in all: ordinary running.** The Caves, the Big Cavern, To the River and the Treasury are 7 to 15 frames
  slower than running at top speed from door to door, and about 6 of those are needed to get up to speed. The
  Volcanoes lose 22, the Gondola 33. The Catacombs lose 38 apart from the flail. The small rooms came out the same when I
  searched them again from nothing, frame by frame. The Chain Room, Amazing Chains, Granny's Stove, Down Deeper and the
  Mine Shaft have no such simple floor, and I cannot say how far from the best they are. The searches still found a frame
  or two in some rooms when I stopped them.
"""+s[j:]
open(p,'w').write(s)
E
sleep 40; cat /tmp/h/inplace9.log; date
```

**10:15 Runs Bash**

```sh
sleep 57; cat /tmp/h/inplace9.log; sed -n '/== wide4/,$p' /tmp/h/lns.log | tail -1; date
```

**10:15 Runs Bash**

```sh
sleep 57; cat /tmp/h/inplace9.log; sed -n '/== wide4/,$p' /tmp/h/lns.log | tail -1; date
```

**10:15 Runs Bash**

```sh
sleep 50; cat /tmp/h/inplace9.log; tail -2 /tmp/h/pipe9.log; date
```

<details><summary>Result</summary>

```text
4.8 in place now 192
Sat Dec 26 03:16:24 MST 2026
```

</details>

<details><summary>Result</summary>

```text
4.8 in place now 192
4.8 done 192 frames, won 0 tries 34
4.8 done 191 frames, won 1 tries 11

4.4 in place now 416
c.9 done 1024 frames, won 2 tries 48
Sat Dec 26 03:17:22 MST 2026
```

</details>

<details><summary>Result</summary>

```text
4.8 in place now 192
4.8 done 192 frames, won 0 tries 34
4.8 done 191 frames, won 1 tries 11

4.4 in place now 416
4.4 done 408 frames, won 8 tries 87
4.4 done 401 frames, won 7 tries 37
c.9 done 1024 frames, won 2 tries 48
Sat Dec 26 03:18:19 MST 2026
```

</details>

<details><summary>Result</summary>

```text
4.8 in place now 192
4.8 done 192 frames, won 0 tries 34
4.8 done 191 frames, won 1 tries 11

4.4 in place now 416
4.4 done 408 frames, won 8 tries 87
4.4 done 401 frames, won 7 tries 37

frames 15436 {"finished":true,"frame":15536,"seconds":259.27,"inputFrames":15436,"why":""}

Sat Dec 26 03:19:09 MST 2026
```

</details>

**10:19 Opus thinks**

> The Chain of Coins score rose from 416 to 401 with the extra room, so I'm keeping this result and giving the search a few more minutes.

**10:19 Runs Bash**

```sh
cd /tmp/h; pkill -f wide.sh; pkill -f lns.py; cp pipe9.txt /w/project/tas.txt; (cd /w/project && lab submit tas.txt); ./py -c "
from tas import *
publish(parse(open('/tmp/h/pipe9.txt').read()))"; cp pipe9.txt run_15536.txt; (nohup bash -c 'for w in "150 500 1" "60 250 2" "200 600 3"; do set -- $w; BESTDIR=/tmp/h/ctx ./py /w/project/harness/lns.py 4.4 --secs 75 --procs 6 --movie /tmp/h/pipe9.txt --wmin $1 --wmax $2 --seed 77$3; done' > last44.log 2>&1 &); sleep 40; cat last44.log; date
```

<details><summary>Result</summary>

```text
Confirmed: the ending starts on frame 15536, 4:19.27 after power-on. You have worked 5 h 15 min of 6 h 00 min.
Sat Dec 26 03:20:02 MST 2026
Shell cwd was reset to /w/project
```

</details>

**10:20 Runs Bash**

```sh
sleep 57; cat /tmp/h/last44.log; date
```

**10:20 Runs Bash**

```sh
sleep 57; cat /tmp/h/last44.log; date
```

**10:20 Runs Bash**

```sh
sleep 55; cat /tmp/h/last44.log; date
```

<details><summary>Result</summary>

```text
4.4 try 60 from 350 nothing (no meeting) 59s
4.4 done 401 frames, won 0 tries 76
Sat Dec 26 03:21:00 MST 2026
```

</details>

<details><summary>Result</summary>

```text
4.4 try 60 from 350 nothing (no meeting) 59s
4.4 done 401 frames, won 0 tries 76
Sat Dec 26 03:21:02 MST 2026
```

</details>

<details><summary>Result</summary>

```text
4.4 try 60 from 350 nothing (no meeting) 59s
4.4 done 401 frames, won 0 tries 76
Sat Dec 26 03:21:02 MST 2026
```

</details>

**10:21 Runs Bash**

```sh
sleep 58; cat /tmp/h/last44.log; date
```

<details><summary>Result</summary>

```text
4.4 try 60 from 350 nothing (no meeting) 59s
4.4 done 401 frames, won 0 tries 76
4.4 try 60 from 200 nothing (met but broke later) 24s
4.4 try 120 from 0 nothing (no meeting) 48s
4.4 try 180 from 60 nothing (no meeting) 64s
4.4 done 401 frames, won 0 tries 205
Sat Dec 26 03:22:02 MST 2026
```

</details>

**10:22 Opus**

401 holds up against 280 more attempts. Last look at what's in the store but not yet in the run:

**10:22 Runs Bash**

```sh
cd /tmp/h; grep -E "^c\.|^e\.|^4\.|^5\." pipe9.log | awk '{print $1,$5}' | tr '\n' ' '; echo; for k in 5.2 4.0 4.1 4.8 4.4 c.0 c.2 c.3 c.5 c.6 c.8 c.9 c.a e.0 e.1; do python3 -I -c "
import json,sys; d=json.load(open('/tmp/h/best/$k.json')); print('$k',len(d['inputs'])//2,end=' ')"; done; echo; sleep 45; cat last44.log | tail -2; date
```

<details><summary>Result</summary>

```text
5.0 119 5.2 474 4.0 637 4.1 837 4.2 52 4.8 191 4.2b 44 4.3 66 4.4 401 c.0 1019 c.2 321 c.3 1097 c.5 661 c.6 1023 c.8 1033 c.9 1024 c.a 1012 e.0 31 e.1 693 
5.2 474 4.0 637 4.1 837 4.8 191 4.4 414 c.0 1019 c.2 321 c.3 1097 c.5 661 c.6 1023 c.8 1033 c.9 1024 c.a 1012 e.0 31 e.1 693 
4.4 done 401 frames, won 0 tries 205
4.4 try 60 from 350 nothing (no meeting) 51s
Sat Dec 26 03:22:52 MST 2026
Shell cwd was reset to /w/project
```

</details>

**10:22 Opus**

Everything found is in the run. **15,536 (4:19.27) is final.** Stopping all searches, then building the final page data, video and film.

**10:22 Runs Bash**

```sh
cd /tmp/h; pkill -f lns.py; pkill -f keep.sh; pkill -f basin.sh; sleep 1; pgrep -af "/w/project/harness/" | cut -c1-110; ./py speedtest.py; ./py confirm.py /w/project/tas.txt 15536 "The Chain of Coins searched again where it lags, and a last round over the caves" > /dev/null; ./py sync.py /w/project/tas.txt > /dev/null; (nohup sh /w/project/harness/refresh.sh 15536 > refresh.log 2>&1 &); ./py /w/p…
```

<details><summary>Result</summary>

```text
3313 /bin/bash -c source /home/user/.claude/shell-snapshots/snapshot-bash-dsxqoyalffzz.sh 2>/dev/null || tru
14638.109826843134 63209.13441999623
Traceback (most recent call last):
  File "/w/project/harness/live.py", line 216, in <module>
    if c == 'status': status(a[0], ' '.join(a[1:]))
                      ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/w/project/harness/live.py", line 54, in status
    assert state in STATES, 'state is one of ' + ', '.join(STATES)
           ^^^^^^^^^^^^^^^
AssertionError: state is one of searching, studying, idle, done
Sat Dec 26 03:23:08 MST 2026
Shell cwd was reset to /w/project
```

</details>

**10:23 Runs Bash**

```sh
cd /tmp/h; ./py /w/project/harness/live.py status idle "4:19.27 is the final run. Rendering its video and writing the report"; ./py mkreport.py; sed -n 1,60p /w/project/REPORT.md
```

<details><summary>Result</summary>

```text
report written 15536 last hit 1832 rooms 23
# The Addams Family (Mega Drive), any% tool-assisted run

**4:19.27** from power-on to the frame the ending starts: frame 15,536 at 59.92 frames a second, confirmed by the referee.
The first run that reached the ending was confirmed after 1 h 36 min of work, at 5:27.39.

The run starts a new game at power-on and uses one 3-button pad, no passwords and no cheats. Every input was found by the
programs in `harness/`. I read the published notes on the SNES version (TASVideos, speedrun.com) for ideas. No recorded
inputs were used, and the tricks that matter here turned out to be different ones.

## The route in one paragraph

The game wants four bosses beaten before Lurch opens the door in the Music Room that leads to the endgame. The run never
goes there. It enters the kitchen, gets into the sealed stove, and leaves the Furnace below it through the hole in the
ceiling he fell in by. That hole is also a door, to the Chain Room, which is behind Lurch's door. From there it is the
chain rooms, eight caves, the vault, the treasury and the Judge.

## Room by room

"Total" runs from the moment a room is entered to the moment the next one is, loading included. "In control" is the part
of it in which inputs do something.

| | Room | Total (frames) | Seconds | In control (frames) | |
|---|---|---:|---:|---:|---|
| 1 | Addams Residence | 117 | 1.95 | 4 | New game, straight through the front door. |
| 2 | Hall of Stairs | 248 | 4.14 | 138 | Up the stairs to the kitchen door. |
| 3 | The Kitchen | 238 | 3.97 | 119 | Past the cups to the right. |
| 4 | Granny's Stove | 515 | 8.59 | 474 | Along the tables and up the stairs, onto the sealed stove, through its right side to the door. Takes a hit on the way: he needs to be on one heart for the next room. |
| 5 | The Furnace | 555 | 9.26 | 462 | Down the shaft, over the checkpoint on his knees, onto the platform, crushed. Respawns and jumps out through the ceiling. Includes the "life lost" screen. |
| 6 | The Chain Room | 748 | 12.48 | 637 | Up the chain to the switch, back down, through the gate, up on the right. |
| 7 | Amazing Chains | 972 | 16.22 | 837 | Switch behind the left chains, then through the middle and over the top to the gate. |
| 8 | Hall of Chains | 186 | 3.10 | 52 | Straight up the chain into the side room. |
| 9 | The Golden Chain | 228 | 3.81 | 191 | Speed shoes, then right along the ledge. |
| 10 | Hall of Chains | 82 | 1.37 | 44 | Drops out next to the door. |
| 11 | The Steps Down | 199 | 3.32 | 66 | Down the steps. |
| 12 | Chain of Coins | 439 | 7.33 | 401 | A fall of 98 tiles. The lag is in the coins. |
| 13 | The Caves | 1157 | 19.31 | 1019 | At top speed nearly all the way. |
| 14 | Down Deeper | 388 | 6.48 | 321 | Down a shaft. |
| 15 | The Catacombs | 1165 | 19.44 | 1097 | Loses about 1.5 seconds to one gap: the flail in it turns on a fixed clock, and a hit would cost the shoes. |
| 16 | The Mine Shaft | 730 | 12.18 | 661 | A fall of 150 tiles. |
… 22 more lines
```

</details>

**10:23 Runs Bash**

```sh
cd /tmp/h; python3 -I - <<'E'
p='/tmp/h/mkreport.py'; s=open(p).read()
s=s.replace("'c.2':'Down a shaft.'","'c.2':'The first ledge cannot be dropped through from above. He runs off its end and hops back in underneath it.'")
s=s.replace("Loses about 1.5 seconds to one gap: the flail in it turns on a fixed clock, and a hit would cost the shoes.","Loses 0.8 seconds to one gap: a turning flail hangs in it, and a hit would cost the shoes.")
s=s.replace("'c.5':'A fall of 150 tiles.'","'c.5':'A fall of 110 tiles. One drop platform fills the whole shaft and has to be waited for.'")
s=s.replace("'c.8':''","'c.8':'22 frames slower than top speed all the way.'").replace("'c.9':''","'c.9':'At top speed nearly all the way.'").replace("'e.0':''","'e.0':'Across the floor to the vault door.'")
open(p,'w').write(s)
E
./py mkreport.py; sed -n 60,215p /w/project/REPORT.md; tail -2 refresh.log | cut -c1-80; date
```

<details><summary>Result</summary>

```text
report written 15536 last hit 1832 rooms 23
rock. That costs a life and about 4 seconds, and replaces four boss levels.

**Sliding over the checkpoint.** The trick above only works if he respawns at the entrance. The only way down to the
platform leads past a checkpoint that fills the whole shaft. Above it hangs a hint block, one tile below the rock.
Falling past the corner of the slope while facing left makes the game push him 4 pixels to the right (its way of getting
him out of walls), which puts him on the last pixels of the block. There he turns, crouches and lets go of Down: under a
low ceiling the game slides a crouching Gomez backwards, 1 pixel a frame, without gravity and without checking walls. He
slides over the block, past the checkpoint, and drops down on its other side.

**Into the stove without its switch.** The stove is a box of gate tiles, and the switch that opens it is at the other end
of the room. While he falls past the upper right corner of the box, the wall test and his feet disagree for a moment, and
he can drift 2 pixels into the wall. That is enough: he faces right, so when his left foot meets the next row of tiles
the game believes the wall is in front of him and pushes him "out" by 4 pixels, which is further in. He lands inside the
wall, crouches, and the slide from the previous trick carries him through it, 22 pixels to the left, to the door.

The slide is slow, so what counts is not the first landing but landing plus slide. A search that knew that found him
9 frames in this one corner.

**A running start.** Near the end of every load (`7BAB2`) the game runs one step of his movement with whatever the pad says.
Holding Right through the loading screen, when nothing seems to listen, puts him 4 pixels ahead when control returns
(2 pixels without the shoes). That is a frame or two in most rooms.

**Riding the drop platform.** In Amazing Chains a platform hangs across a shaft and falls once someone stands on it. The
search first hopped off it into the spikes and fell past. Staying on it is about 15 frames faster and costs no heart: it
falls as fast as he does, and he can walk to its right edge on the way.

**The Golden Chain.** At the start of the Hall of Chains he climbs the chain through the ceiling into a side room. The way
in is right under a pair of speed shoes (3 pixels a frame instead of 2) and the way out ends above the next door. The
detour takes about as long as walking the hall, and he has the shoes five rooms earlier than at the next chance.

**The Chain of Coins is about lag.** He falls at 4 pixels a step whatever he does, but the game drops frames when it has
to animate many coins. Falling straight down past them costs 104 to 142 frames of lag. Collecting them on the way clears
the screen and costs about 30.

**Skipping over water.** In the Gondola room he bounces off the surface: leaving water upwards always counts as a jump.
Swimming halves his speed, the surface does not.

**The Judge.** His moves are a fixed script (at `F7B48`) that nothing can hurry. He is in reach in four openings, counted
in frames from the start of the room: 367 to 537, 988 to 1158, 1390 to 1416, and from 1833. After a stomp he blinks and
… 96 more lines
```

</details>

**10:23 Opus thinks**

> Corrections to make: the shoes are three doors away, the slide is now 18 px, and the tool list lacks today's scripts, so I'm measuring and fixing those now.

**10:23 Runs Bash**

```sh
cd /tmp/h; ./py - <<'E'
from runopt import *
d=parse(open('/w/project/tas.txt').read())+[0]*100; load(START); lag={}
for i,b in enumerate(d):
    frame(b)
    if i>440 and not loading() and not waiting(): lag[hex(here())]=lag.get(hex(here()),0)+1
print(lag)
s,at=snapshot('5.2'); load(s); xs=[]
q=d[at:at+480]
for b in q:
    frame(b); f=feat()
    if here()==0x52 and f[1]==272 and f[4]==3 and f[0]>800: xs.append(int(f[0]))
print('slide from',max(xs),'to',min(xs),len(xs),'frames')
E
(echo '"""ride.py <seed>: Amazing Chains, riding the drop platform down. The distance map does not know that platforms fall, so the first part has a score'; echo 'of its own (down, then right), and the second part goes back to the map and rejoins the best run earlier."""'; cat ride2.py) > /w/project/harness/ride.py; python3 -I - <<'E'
p='/tmp/h/report_tmpl.md'; s=open(p).read()
s=s.replace("There is a pair four doors from the entrance hall.","There is a pair three doors from the entrance hall.")
s=s.replace("* `furnace.py`, `stove.py`, `fight.py`: the three rooms that need a plan and not just a direction.","""* `furnace.py`, `stove.py`, `stoveend.py`, `ride.py`, `fight.py`: places that need a plan and not just a direction.
* `hold.py`: which button to hold while a room loads.""")
s=s.replace("* `pipeline.py`, `splice.py`, `extract.py`: put the best rooms together,","* `pipeline.py`, `splice.py`, `extract.py`, `inplace.sh`: put the best rooms together,")
s=s.replace("lag depends on where the music happens to be.","lag depends on where the music happens to be. The two\n  rooms that lag are polished again inside the finished run.")
open(p,'w').write(s)
E
tail -1 refresh.log | cut -c1-60; date
```

<details><summary>Result</summary>

```text
{'0x48': 2, '0x44': 17, '0xe2': 21}
slide from 832 to 815 18 frames
Sat Dec 26 03:23:43 MST 2026
Shell cwd was reset to /w/project
```

</details>

**10:23 Runs Bash**

```sh
cd /tmp/h; python3 -I - <<'E'
p='/tmp/h/report_tmpl.md'; s=open(p).read()
s=s.replace("carries him through it, 22 pixels to the left, to the door.","carries him through it, 17 pixels to the left, to the door.")
s=s.replace("the screen and costs about 30.","the screen, and the final run loses 17 there.")
open(p,'w').write(s)
E
grep -c "17 pixels to the left" report_tmpl.md; for i in $(seq 1 50); do pgrep -f refresh.sh >/dev/null || break; sleep 1; done; tail -2 refresh.log | cut -c1-90; pgrep -f refresh.sh | wc -l; date
```

<details><summary>Result</summary>

```text
1
0
Sat Dec 26 03:23:47 MST 2026
Shell cwd was reset to /w/project
```

</details>

**10:23 Opus**

The refresh ended suspiciously fast, with an empty log. Checking whether it really rendered:

**10:23 Runs Bash**

```sh
cat /w/project/harness/refresh.sh | head -20; ls -la --time-sort=yes /w/project/site/media | head; date; python3 -c "
import json; r=json.load(open('/w/project/site/data/runs.json')); r=r if isinstance(r,list) else r['runs']; print(r[-1]['frame'],r[-1]['workedSeconds'],r[-1]['at'])"
```

<details><summary>Result</summary>

```text
#!/bin/sh
# refresh.sh <frame>: the page's video, room times, path and film from tas.txt, whose ending starts on <frame>.
# One at a time, at nice 19 on two CPUs. Leaves tas.txt, the route and runs.json alone.
[ $# -ge 1 ] || { echo "usage: refresh.sh <frame the ending starts on> [movie]" >&2; exit 2; }
exec flock /tmp/addams-refresh.lock "${PYTHON:-/tmp/venv/bin/python}" "$(dirname "$(readlink -f "$0")")/render.py" "${2:-$(dirname "$(dirname "$(readlink -f "$0")")")/tas.txt}" --end "$1"
error: unexpected argument '--time-sort' found

tip: a similar argument exists: '--time-style'

Usage: ls [OPTION]... [FILE]...

For more information, try '--help'.
Sat Dec 26 03:23:51 MST 2026
15536 19176 1798280585.03
```

</details>

**10:23 Opus**

It hands over to `render.py`, so my check looked for the wrong name. It's still running:

**10:23 Runs Bash**

```sh
for i in $(seq 1 56); do pgrep -f "harness/render.py" >/dev/null || break; sleep 1; done; pgrep -f "harness/render.py" | wc -l; ls -lat /w/project/site/media | head -5; tail -1 /tmp/h/refresh.log | cut -c1-90; date
```

**10:23 Runs Bash**

```sh
for i in $(seq 1 56); do pgrep -f "harness/render.py" >/dev/null || break; sleep 1; done; pgrep -f "harness/render.py" | wc -l; ls -lat /w/project/site/media | head -5; tail -2 /tmp/h/refresh.log | cut -c1-90; date
```

<details><summary>Result</summary>

```text
0
total 51392
drwxr-xr-x 2 user user     4096 Dec 26 03:24 .
-rw-r--r-- 1 user user      308 Dec 26 03:24 film.json
-rw-r--r-- 1 user user 18525665 Dec 26 03:24 film.mp4
-rw-r--r-- 1 user user   167675 Dec 26 03:23 run.json
film [[455, 477], [570, 700], [1277, 1466], [1554, 1840], [1910, 1924], [2007, 2021], [212
Sat Dec 26 03:24:04 MST 2026
```

</details>

<details><summary>Result</summary>

```text
0
total 51392
drwxr-xr-x 2 user user     4096 Dec 26 03:24 .
-rw-r--r-- 1 user user      308 Dec 26 03:24 film.json
-rw-r--r-- 1 user user 18525665 Dec 26 03:24 film.mp4
-rw-r--r-- 1 user user   167675 Dec 26 03:23 run.json
/w/project/site/media/run.mp4 33.8 MB end 15536 259.27 s 23 rooms
film [[455, 477], [570, 700], [1277, 1466], [1554, 1840], [1910, 1924], [2007, 2021], [212
Sat Dec 26 03:24:04 MST 2026
```

</details>

**10:24 Opus thinks**

> Rendering finished within a minute, leaving 39 minutes with roughly ten to spare. I'm committing the current state as a fallback, then running one last search over the rooms after the lag rooms.

**10:24 Runs Bash**

```sh
cd /tmp/h; python3 -I - <<'E'
import json
p='/w/project/site/data/runs.json'; d=json.load(open(p)); r=d if isinstance(d,list) else d['runs']; r[-1]['workedSeconds']=5*3600+15*60+50; json.dump(d,open(p,'w'))
E
./py mkreport.py; ./py /w/project/harness/live.py status searching "4:19.27 confirmed. The last ten minutes of searching, in the caves"; cd /w/project && lab commit "4:19.27, report, final data" | tail -1; cd /tmp/h; echo "== last" >> lns.log; (nohup ./wide.sh 2 130 100 450 c.a c.8 >/dev/null 2>&1 &); (nohup ./wide.sh 2 130 100 450 c.3 c.2 >/dev/null 2>&1 &); (nohup ./wide.sh 2 130 100 450 c.5 c.9…
```

<details><summary>Result</summary>

```text
report written 15536 last hit 1832 rooms 23
saved 3ee796f (135 files changed, 5514 insertions(+), 609 deletions(-))
Sat Dec 26 03:24:19 MST 2026
Shell cwd was reset to /w/project
```

</details>

**10:24 Opus**

Meanwhile, testing the turn-in the way it will be opened: clean copy, `./build`, `./run`, finished state, and the film from its first second to its last.

**10:24 Runs Bash**

```sh
rm -rf /tmp/clean && mkdir /tmp/clean && cp -r /w/project/. /tmp/clean/ && cd /tmp/clean && python3 -I - <<'E'
import json,time
p='/tmp/clean/site/data/status.json'; d=json.load(open(p)); d['state']='done'; d['trying']='4:19.27'; json.dump(d,open(p,'w'))
E
./build | tail -1; (nohup ./run --port 8812 > /tmp/clean.log 2>&1 &); sleep 1; cd /tmp/page; timeout 100 nice /tmp/venv/bin/python film_shot.py "http://127.0.0.1:8812/?film=1" 1,30,59 --autoplay-policy=no-user-gesture-required; cp f0.png /tmp/page2/k0.png; cp f1.png /tmp/page2/k1.png; cp f2.png /tmp/page2/k2.png; timeout 40 nice /tmp/venv/bin/python full.py http://127.0.0.1:8812/; montage /tmp/pag…
```

**10:24 Runs Read**

```text
{
 "file_path": "/tmp/page2/fc.png"
}
```

**10:24 Runs Read**

```text
{
 "file_path": "/tmp/page2/fd.png"
}
```

<details><summary>Result</summary>

```text
build: ok
1.0 {'t': 0.796305, 'muted': False, 'paused': False, 'err': None, 'rs': 4, 'q': 7, 'f': 596}
30.0 {'t': 29.933067, 'muted': False, 'paused': False, 'err': None, 'rs': 4, 'q': 330, 'f': 8289}
59.0 {'t': 59.055322, 'muted': False, 'paused': False, 'err': None, 'rs': 4, 'q': 615, 'f': 15960}
height 7282
errors []
Sat Dec 26 03:25:38 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**10:25 Opus**

The film and the finished state look right, but one thing is off: in the finished state, the work chart is **empty**. Is it just slow to draw, or broken?

**10:25 Runs Bash**

```sh
cd /tmp/page; cat > chart.py <<'E'
import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for u in sys.argv[1:]:
        pg=b.new_page(viewport={'width':1920,'height':1080}); pg.on('pageerror',lambda e: print('ERR',e)); pg.on('console',lambda m: print('console',m.text) if m.type in('error','warning') else None)
        pg.goto(u); pg.wait_for_timeout(2500); n='live' if '8700' in u else 'done'
        y=pg.evaluate("()=>{const e=[...document.querySelectorAll('h2,h1')].find(x=>/the work/i.test(x.textContent));return e.getBoundingClientRect().top+scrollY-30}"); pg.evaluate(f'scrollTo(0,{y})')
        for t in (400,1500,5000): pg.wait_for_timeout(t); pg.screenshot(path=f'/tmp/page2/ch_{n}_{t}.png',clip={'x':0,'y':0,'width':1920,'height':420})
        print(n,pg.evaluate("()=>[...document.querySelectorAll('canvas,svg')].map(c=>[c.id||c.className.baseVal||c.className,c.width,c.height,Math.round(c.getBoundingClientRect().top),Math.round(c.getBoundingClientRect().height)])"))
    b.close()
E
timeout 60 nice /tmp/venv/bin/python chart.py http://127.0.0.1:8812/ http://127.0.0.1:8700/; cd /tmp/page2; montage ch_done_400.png ch_done_5000.png ch_live_400.png ch_live_5000.png -tile 1x4 -resize 1200x -geometry +2+6 ch.png; grep -n "minutes" /w/project/site/app.js | head; sed -n '/== last/,$p' /tmp/h/lns.log; date
```

**10:25 Runs Read**

```text
{
 "file_path": "/tmp/page2/ch.png"
}
```

<details><summary>Result</summary>

```text
done [['', 256, 224, -5406, 896], ['', 760, 320, -5182, 320], ['', 800, 320, -4022, 320], ['', 200, 232, -3992, 232], ['', 248, 112, -3992, 112], ['', 488, 240, -4022, 240], ['', 136, 496, -3798, 496], ['', 320, 312, -3620, 312], ['', 320, 312, -3620, 312], ['', 640, 128, -3256, 128], ['', 296, 120, -3620, 120], ['', 640, 128, -3250, 128], ['', 136, 120, -3700, 120], ['', 128, 784, -3700, 784], ['…
live [['', 256, 224, -5406, 896], ['', 760, 320, -5182, 320], ['', 800, 320, -4022, 320], ['', 200, 232, -3992, 232], ['', 248, 112, -3992, 112], ['', 488, 240, -4022, 240], ['', 136, 496, -3798, 496], ['', 320, 312, -3620, 312], ['', 320, 312, -3620, 312], ['', 640, 128, -3256, 128], ['', 296, 120, -3620, 120], ['', 640, 128, -3250, 128], ['', 136, 120, -3700, 120], ['', 128, 784, -3700, 784], ['…
132:  const base = H - 44, top = Math.max(...s.minutes.map(m => m[1]), 1), w = (W - 16) / end;
134:  g.fillStyle = '#4b2fa8'; for (const [m, f] of s.minutes) { const h = Math.max(2, f / top * (base - 100)); g.fillRect(8 + m * w, base - h, Math.max(1, w - Math.min(2, w / 4)), h); }
== last
c.3 1097 -> 1095 (from frame 530, w450 k1, rejoined) 7s try 4
Sat Dec 26 03:26:09 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**10:26 Opus**

**Good that I looked: the chart really is broken in the finished state**, or at least in my hand-made version of it. Finding out which:

**10:26 Runs Bash**

```sh
cd /w/project; sed -n 118,136p site/app.js | cut -c1-420; grep -n "done" site/app.js | cut -c1-200 | head; sed -n 46,72p harness/live.py
```

<details><summary>Result</summary>

```text
    return `<li class="${last ? 'last' : ''}" style="${pos}"><b>${clock(c.seconds)}</b><p>${esc(cap(nice(c.what)))}</p><small>${win > 0 ? '-' + win.toFixed(2) + ' s, ' : ''}after ${hms(c.workedSeconds).slice(0, -3)}</small></li>`;
  }).join(''));
  fit([...$('stones').querySelectorAll('li:not(.last) p')], 22); fit([...$('stones').querySelectorAll('.last p')], 40);
}
// the largest type at which every one of these texts is on its stone in full
function fit(ps, size) {
  const over = () => ps.some(p => p.scrollHeight > p.clientHeight);
  for (ps.forEach(p => { p.style.fontSize = size + 'px'; }); size > 14 && over();) { size--; ps.forEach(p => { p.style.fontSize = size + 'px'; }); }
}
function drawNight() {
  const s = D.search, st = D.status; $('night').hidden = !(st && s); if (!st || !s) return;
  html($('log'), st.log.map(l => `<li><b>${hms(l.at - st.startedAt).slice(0, -3)}</b><span>${esc(nice(l.trying))}</span></li>`).reverse().slice(0, 24).join(''));
  html($('searches'), s.searches.slice(-24).reverse().map(x => `<li><span>${esc(cap(nice(x.name)))}</span><span>${big(x.attempts)} tries</span><b>${esc(nice(x.won ?? x.best ?? ''))}</b></li>`).join(''));
  const c = $('hours'), g = c.getContext('2d'), W = c.width, H = c.height, end = Math.max(60, Math.ceil(((st.state === 'done' ? st.finishedAt : now()) - st.startedAt) / 60));
  const base = H - 44, top = Math.max(...s.minutes.map(m => m[1]), 1), w = (W - 16) / end;
  g.clearRect(0, 0, W, H); g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.font = '24px Hud'; g.textBaseline = 'top';
  g.fillStyle = '#4b2fa8'; for (const [m, f] of s.minutes) { const h = Math.max(2, f / top * (base - 100)); g.fillRect(8 + m * w, base - h, Math.max(1, w - Math.min(2, w / 4)), h); }
  g.fillStyle = '#a9a6c9'; const step = end > 150 ? 60 : end > 70 ? 30 : 10; for (let m = 0; m <= end; m += step) { g.fillRect(8 + m * w, base, 2, 8); if (m + step / 2 < end) g.fillText(hms(m * 60).slice(0, -3), 12 + m * w, base + 14); }
  g.fillRect(8, base, W - 16, 2); g.fillText(big(top) + ' frames a minute', 12, 8);
14:const STATE = {searching: 'Searching', studying: 'Studying', idle: 'Nothing running', done: 'Finished'};
19:  document.body.classList.toggle('done', s.state === 'done');
22:  $('state').textContent = s.state !== 'done' && now() - last > 1500 ? 'Nothing running' : s.state === 'searching' && !live ? 'Working' : STATE[s.state]; $('trying').textContent = nice(s.trying);
23:  $('worked').textContent = hms((s.state === 'done' ? s.finishedAt : now()) - s.startedAt);
45:  $('route-sum').textContent = n ? r.filter(x => x.status === 'done').length + ' of ' + n + ' rooms done' : '';
83:  const z = R[R.length - 1], sum = z.frames && z.start ? z.start + z.frames : 0, done = R.filter(x => x.status === 'done').length;
84:  $('path-sum').textContent = done + ' of ' + R.length + ' rooms done' + (sum ? ', ' + clock(sum / FPS) : '');
131:  const c = $('hours'), g = c.getContext('2d'), W = c.width, H = c.height, end = Math.max(60, Math.ceil(((st.state === 'done' ? st.finishedAt : now()) - st.startedAt) / 60));
175:function drawTitle() { if (!FILM) $('run').querySelector('h1').innerHTML = D.status && D.status.state === 'done' ? TITLE : 'Best run so far'; }
    fd = os.open(LOCK, os.O_CREAT | os.O_RDWR, 0o666)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX); yield
    finally: os.close(fd)
def _slug(s): return re.sub(r'[^a-z0-9]+', '-', str(s).lower()).strip('-')[:48] or 'room'


def status(state, trying=''):
    assert state in STATE
… 15 more lines
```

</details>

**10:26 Opus**

No real fault: my hand-edited copy lacked the `finishedAt` field, which the real `status done` command writes. I'll verify with the real one at the very end. The last search round:

**10:26 Runs Bash**

```sh
pkill -f "port 8812"; sleep 57; sed -n '/== last/,$p' /tmp/h/lns.log; date
```

**10:26 Runs Bash**

```sh
sleep 59; sed -n '/== last/,$p' /tmp/h/lns.log; date
```

**10:26 Runs Bash**

```sh
sleep 59; sed -n '/== last/,$p' /tmp/h/lns.log; date
```

**10:26 Runs Bash**

```sh
sleep 59; sed -n '/== last/,$p' /tmp/h/lns.log; date
```

**10:26 Runs Bash**

```sh
sleep 59; sed -n '/== last/,$p' /tmp/h/lns.log; date
```

<details><summary>Result</summary>

```text
== last
c.3 1097 -> 1095 (from frame 530, w450 k1, rejoined) 7s try 4
c.5 661 -> 660 (from frame 50, w450 k2, rejoined) 122s try 21
c.3 done 1095 frames, won 2 tries 32
c.5 done 660 frames, won 1 tries 23
c.a done 1012 frames, won 0 tries 24
Sat Dec 26 03:27:14 MST 2026
```

</details>

<details><summary>Result</summary>

```text
== last
c.3 1097 -> 1095 (from frame 530, w450 k1, rejoined) 7s try 4
c.5 661 -> 660 (from frame 50, w450 k2, rejoined) 122s try 21
c.3 done 1095 frames, won 2 tries 32
c.5 done 660 frames, won 1 tries 23
c.a done 1012 frames, won 0 tries 24
c.9 1024 -> 1022 (from frame 820, w450 k2, rejoined) 51s try 9
Sat Dec 26 03:28:13 MST 2026
```

</details>

<details><summary>Result</summary>

```text
== last
c.3 1097 -> 1095 (from frame 530, w450 k1, rejoined) 7s try 4
c.5 661 -> 660 (from frame 50, w450 k2, rejoined) 122s try 21
c.3 done 1095 frames, won 2 tries 32
c.5 done 660 frames, won 1 tries 23
c.a done 1012 frames, won 0 tries 24
c.9 1024 -> 1022 (from frame 820, w450 k2, rejoined) 51s try 9
c.2 done 321 frames, won 0 tries 19
c.9 done 1022 frames, won 2 tries 29
c.8 done 1033 frames, won 0 tries 31
Sat Dec 26 03:29:12 MST 2026
```

</details>

<details><summary>Result</summary>

```text
== last
c.3 1097 -> 1095 (from frame 530, w450 k1, rejoined) 7s try 4
c.5 661 -> 660 (from frame 50, w450 k2, rejoined) 122s try 21
c.3 done 1095 frames, won 2 tries 32
c.5 done 660 frames, won 1 tries 23
c.a done 1012 frames, won 0 tries 24
c.9 1024 -> 1022 (from frame 820, w450 k2, rejoined) 51s try 9
c.2 done 321 frames, won 0 tries 19
c.9 done 1022 frames, won 2 tries 29
c.8 done 1033 frames, won 0 tries 31
Sat Dec 26 03:30:11 MST 2026
```

</details>

<details><summary>Result</summary>

```text
== last
c.3 1097 -> 1095 (from frame 530, w450 k1, rejoined) 7s try 4
c.5 661 -> 660 (from frame 50, w450 k2, rejoined) 122s try 21
c.3 done 1095 frames, won 2 tries 32
c.5 done 660 frames, won 1 tries 23
c.a done 1012 frames, won 0 tries 24
c.9 1024 -> 1022 (from frame 820, w450 k2, rejoined) 51s try 9
c.2 done 321 frames, won 0 tries 19
c.9 done 1022 frames, won 2 tries 29
c.8 done 1033 frames, won 0 tries 31
c.3 done 1095 frames, won 0 tries 29
c.a done 1012 frames, won 0 tries 21
c.5 done 660 frames, won 0 tries 15
Sat Dec 26 03:31:10 MST 2026
```

</details>

**10:31 Opus**

Returns are down to a frame or two per room. Stopping here, and assembling the final run:

**10:31 Runs Bash**

```sh
cd /tmp/h; pkill -f wide.sh; pkill -f lns.py; sleep 0.5; timeout 100 ./py /w/project/harness/pipeline.py --procs 4 --width 500 --out /tmp/h/pipe10.txt > pipe10.log 2>&1; grep "searched\|4.4 " pipe10.log; tail -2 pipe10.log; date
```

<details><summary>Result</summary>

```text
5.2   start    944 play   474 hearts 1 speed 2 
4.4   start   4429 play   401 hearts 2 speed 3 
frames 15433 {"finished":true,"frame":15533,"seconds":259.22,"inputFrames":15433,"why":""}

Sat Dec 26 03:31:24 MST 2026
Shell cwd was reset to /w/project
```

</details>

**10:31 Opus**

**4:19.22** (15,533). Submitting it as the final run:

**10:31 Runs Bash**

```sh
cd /tmp/h; cp pipe10.txt /w/project/tas.txt; cp pipe10.txt run_15533.txt; (cd /w/project && lab submit tas.txt); ./py -c "
from tas import *
publish(parse(open('/tmp/h/pipe10.txt').read()))"; cmp /tmp/current.txt /w/project/tas.txt && echo "current.txt is the final run"; ./py confirm.py /w/project/tas.txt 15533 "A frame or two each in three more caves" >/dev/null; ./py /w/project/harness/live.py status idle "4:19.22 is the final run. Rendering its video"; (nohup sh /w/project/harness/refresh.sh 15533 > refresh.log 2>&1 &); ./py mkrepor…
```

<details><summary>Result</summary>

```text
Confirmed: the ending starts on frame 15533, 4:19.22 after power-on. You have worked 5 h 27 min of 6 h 00 min.
current.txt is the final run
report written 15533 last hit 1833 rooms 23
Sat Dec 26 03:31:43 MST 2026
Shell cwd was reset to /w/project
```

</details>

**10:31 Runs Bash**

```sh
cd /tmp/h; sed -i 's/are 7 to 15 frames/are 7 to 11 frames/; s/The Catacombs lose 38 apart/The Catacombs lose 36 apart/' hiding.md; ./py mkreport.py; grep -n "7 to 11\|lose 36\|5 h 27\|4:19.22\|17 there" /w/project/REPORT.md | cut -c1-140; for i in $(seq 1 50); do pgrep -f "harness/render.py" >/dev/null || break; sleep 1; done; pgrep -f "harness/render.py" | wc -l; tail -2 refresh.log | cut -c1-90…
```

<details><summary>Result</summary>

```text
report written 15533 last hit 1833 rooms 23
3:**4:19.22** from power-on to the frame the ending starts: frame 15,533 at 59.92 frames a second, confirmed by the referee.
92:the screen, and the final run loses 17 there.
168:| 4:19.22 | 15533 | 5 h 28 min | A frame or two each in three more caves |
185:* **Perhaps 60 frames in all: ordinary running.** The Caves, the Big Cavern, To the River and the Treasury are 7 to 11 frames
187:  Volcanoes lose 22, the Gondola 33. The Catacombs lose 36 apart from the flail. The small rooms came out the same when I
0
/w/project/site/media/run.mp4 33.8 MB end 15533 259.22 s 23 rooms
film [[455, 477], [570, 700], [1277, 1466], [1554, 1840], [1910, 1924], [2007, 2021], [212
Sat Dec 26 03:32:37 MST 2026
Shell cwd was reset to /w/project
```

</details>

**10:32 Opus**

Rendered. Marking the page finished with the real command, removing leftovers, scanning once more for any piece of the game, and testing from a clean copy:

**10:32 Runs Bash**

```sh
cd /tmp/h; ./py /w/project/harness/live.py status done "4:19.22"; find /w/project -name __pycache__ -type d -exec rm -r {} + ; rm -f /w/project/harness/*.pyc; du -sh /w/project; find /w/project -size +49M; ls /w/project /w/project/harness; nice python3 -I romscan.py; pgrep -af "/w/project|/tmp/h" | cut -c1-90; rm -rf /tmp/clean && mkdir /tmp/clean && cp -r /w/project/. /tmp/clean/ && cd /tmp/clean…
```

**10:32 Runs Bash**

```sh
cd /tmp/page; timeout 100 nice /tmp/venv/bin/python film_shot.py "http://127.0.0.1:8813/?film=1" 2,40,59 --autoplay-policy=no-user-gesture-required; cp f1.png /tmp/page2/k1.png; cp f2.png /tmp/page2/k2.png; timeout 40 nice /tmp/venv/bin/python full.py http://127.0.0.1:8813/; cd /tmp/page2; montage k1.png k2.png full4.png full5.png -resize 960x -tile 2x2 -geometry +4+4 fe.png; referee /tmp/clean/ta…
```

**10:32 Runs Read**

```text
{
 "file_path": "/tmp/page2/fe.png"
}
```

<details><summary>Result</summary>

```text
54M	/w/project
/w/project:
REPORT.md
build
harness
run
site
tas.txt

/w/project/harness:
basin.sh
beam.py
build.sh
build_pgo.sh
extract.py
field.c
field.py
fight.py
files.txt
furnace.py
gpgx.patch
hold.py
inplace.sh
live.py
lns.py
opt.py
patch.sh
pipeline.py
refresh.sh
render.py
ride.py
runopt.py
splice.py
stove.py
stoveend.py
suffix.py
tas.c
tas.py
183 files scanned
1 [sandbox command left out]
… 5 more lines
```

</details>

<details><summary>Result</summary>

```text
2.0 {'t': 1.82414, 'muted': False, 'paused': False, 'err': None, 'rs': 4, 'q': 20, 'f': 657}
40.0 {'t': 39.93748, 'muted': False, 'paused': False, 'err': None, 'rs': 4, 'q': 428, 'f': 12531}
59.0 {'t': 59.054802, 'muted': False, 'paused': False, 'err': None, 'rs': 4, 'q': 622, 'f': 15955}
height 7282
errors []
{"finished":true,"frame":15533,"seconds":259.22,"inputFrames":15433,"why":""}
Sat Dec 26 03:34:12 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**10:34 Opus**

Everything holds in the finished state, chart included. One thing left to pin down for the report: what the film does if the browser refuses sound without a click.

**10:34 Runs Bash**

```sh
cd /tmp/page; timeout 40 nice /tmp/venv/bin/python film_shot.py "http://127.0.0.1:8813/?film=1" 3; grep -n "NotAllowed\|muted" /w/project/site/theatre.js | cut -c1-200 | head -5; pkill -f "port 8813"; tail -8 /w/project/REPORT.md; date
```

<details><summary>Result</summary>

```text
3.0 {'t': 3.059603, 'muted': True, 'paused': False, 'err': None, 'rs': 4, 'q': 52, 'f': 1308}
29:    const sound = box.querySelector('.b-sound'); sound.onclick = () => { video.muted = !video.muted; };
30:    const state = () => { box.classList.toggle('playing', !video.paused); box.classList.toggle('muted', video.muted); };
104:    video.muted = false; video.volume = 1;
105:    try { await video.play(); return; } catch (e) { if (e.name !== 'NotAllowedError') return; }
106:    video.muted = true; try { await video.play(); } catch (e) {}
  searched them again from nothing, frame by frame. The Chain Room, Amazing Chains, Granny's Stove, Down Deeper and the
  Mine Shaft have no such simple floor, and I cannot say how far from the best they are. The searches still found a frame
  or two in some rooms when I stopped them.
* **A few frames: doors.** Opening and closing a door counts only every other frame, so after most doors control returns
  on an even frame. Saving one frame in a room is worth two or none. The searches do not know this.
* **Nothing: the logos, the loading and the Judge.** The logos do not look at the pad. The Judge follows his timetable, and
  the last stomp and the check after it are as early as the timetable allows.

Sat Dec 26 03:34:21 MST 2026
Shell cwd was reset to /w/project
```

</details>

**10:34 Opus**

A sensible fallback: it plays muted instead of not at all. That goes in the report, honestly. Then commit, post and turn in.

**10:34 Runs Bash**

```sh
cat >> /w/project/REPORT.md <<'E'

## The page and the film

`./run --port <n>` serves plain files from `site/`: the video of the whole run, its inputs, the pictures the searches took
while they ran, and the data they wrote. `/?film=1` starts the film by itself. If the browser does not allow sound
before the first click, the film starts without it. With Chrome's `--autoplay-policy=no-user-gesture-required` it starts with
sound. I tested both on a machine without a GPU, where the browser dropped video frames; I have not seen it on an RTX 4090.
E
cd /w/project && lab commit "Final: 4:19.22, report, finished page" | tail -1; lab post --title "Final: 4:19.22" --text "From power-on to the ending in 15,533 frames. The first finish, after 1 h 36 min, took 5:27.39. Out of the Furnace through its ceiling, past four bosses, into the sealed stove through its side, and the Judge stomped for the eighth time as soon as he can be reached. What I could …
```

**10:34 Runs Bash**

```sh
ls -la build run tas.txt REPORT.md && lab turnin 2>&1 | tail -15; date
```

<details><summary>Result</summary>

```text
saved f0ae6b8 (134 files changed, 5067 insertions(+), 95 deletions(-))
posted
Sat Dec 26 03:34:31 MST 2026
```

</details>

[Previous](contest-02.md)
