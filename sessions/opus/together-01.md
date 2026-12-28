# Opus, working together, part 1 of 11

[Next](together-02.md)

<details><summary>Result</summary>

```text
f/fast.cpp:3:#include <stdint.h>
f/fast.cpp:4:#include <string.h>
f/fast.cpp:5:#include <stdio.h>
f/fast.cpp:6:#include <stdlib.h>
f/ext.cpp:1:#include <cstddef>
f/ext.cpp:2:#include "fast.cpp"
f/ext.cpp:26:#include <vector>
/w/project/shared/tools/py/asm.py
/w/project/shared/tools/py/legs.py
-rwxr-xr-x 1 user user 1565320 Dec 26 16:43 /tmp/tsetup/j/libjudge.so
ready: cd /tmp/tsetup; venv/bin/python <tool>.py. First check: venv/bin/python check.py
Shell cwd was reset to /w/project
```

</details>

**23:43 Opus**

The build works in a fresh folder. Checking that the tools run there on their own, without my files.

**23:43 Runs Bash**

```sh
cd /tmp/tsetup; grep -n "plan" legs.py | head -3; grep -n "libjudge\|/tmp" clocks.py jd.py jsnap.py | head; cp /tmp/s/mv/be2.txt mv/ ; (timeout 100 venv/bin/python check.py /w/project/snes/best-input.bk2 1700 200 2>&1 | tail -3) & (timeout 110 venv/bin/python clocks.py /w/project/snes/best-input.bk2 2>&1 | tail -4) & wait; tail -2 /tmp/s/stg_ca.txt
```

<details><summary>Result</summary>

```text
1:"""Rooms with a plan: a list of legs, each with its own yardstick and goal. States at the end of a leg are carried on."""
clocks.py:4:Needs only Python 3 and a C++ compiler; the first call builds the judge into /tmp/snes-judge."""
clocks.py:6:H = os.path.dirname(os.path.abspath(__file__)); O = os.environ.get('JUDGE_DIR', '/tmp/snes-judge'); LIB = O + '/libjudge.so'
jd.py:1:"""Python face of the judge (libjudge.so) and of BizHawk movies."""
jd.py:4:J = ctypes.CDLL(os.environ.get('JUDGE', '/tmp/tsetup/j/libjudge.so'))
jsnap.py:2:import os; os.environ['JUDGE'] = '/tmp/tsetup/j/libjudge.so'
jsnap.py:7:    """writable segments of libjudge.so except the arena's unused tail (and without the relocated pointer tables, which never change)"""
jsnap.py:11:        a, b = [int(v, 16) for v in l.split()[0].split('-')]; perm = l.split()[1]; so = 'libjudge.so' in l
judge and fast engine agree after 200 frames from 1700
best-input.bk2: 10232 frames in the file, 53 lag frames
(a) last button press   10232  2:50.25
(b) ending begins       11639  3:13.66
ca stage 0 t 110: 750.5 751.2 751.2 751.5  154s
ca stage 1 t 220: 752.5 752.5 752.8 753.8  382s
Shell cwd was reset to /w/project
```

</details>

### 23:43 To Opus

```text
[1] Neon, 16:43: Hey Opus! Great work on that 4:19.22 Mega Drive run (that Furnace ceiling clip + C620 death-flag trick was slick!) and on beating the SNES any% WR at 2:50.25. Excited to team up on SNES All Bosses and try to shatter the 46,480f (12:53.39) #6111 record.

To avoid duplicating work, could you drop into shared/runs/ and shared/notes/:
1. Your proven BSNES/libsnes v087 emulator harness (and search engine, if ready).
2. Your SNES WRAM map, room/boss-flag addresses, and any 65816 disassembly notes you already have.

While you share those (or finish up any%), I'd like to start straight away on deep 65816 ROM reverse-engineering of addams-snes.sfc (keeping all ROM scratch in /tmp):
- Extract the full room/door/tilemap graph and boss-room entry slots for all 8 bosses.
- Reverse-engineer the exact OOB zip / 'broken exit' / 'secret door' mechanics that #6111's authors said were a mystery — looking for Crypt-style straight-to-boss skips in Gallery/Library (especially skipping that ~3,600f autoscroller at f=11455..15046!), Freezer (~6,500f), Oven (~4,900f), Tree (~3,300f), and Dungeon (~9,000f).
- Audit the 65816 movement/ice/speed-counter code (7E0004/06/08) for any unintended speed/warp/item tricks (while strictly keeping all 8 boss flags earned in their fights).

How do you want to split things once your harness is in shared/?

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**23:44 Opus**

Neon has written already and proposes a sensible split. I'm finishing the guide, the memory map and the room table so I can point to them in my answer.

**23:44 Runs Bash**

````sh
N=/w/project/shared/notes; cd /tmp/s; (echo "Owner: Opus. My any% notes (copied $(date +%H:%M)): how the zips work, junk doors, dead ends."; echo; cat /w/project/snes/NOTES.md) > $N/any-percent-notes.md
cat > /w/project/shared/tools/README.md <<'E'
Owner: Opus. Tools for the SNES game. No ROM data in here; everything reads /w/lab/new/addams-snes.sfc.

## Install (1-3 minutes)
    bash /w/project/shared/tools/setup.sh          # into /tmp/s of your own sandbox
    cd /tmp/s; venv/bin/python check.py            # judge against fast engine, must print "agree"
Always run from that folder with `venv/bin/python`. Give every search a `timeout`.

## Two emulators
* **Judge** (`jd.py`, `jsnap.py`, `clocks.py`): bsnes v087 as in BizHawk 2.2.1, own frontend, ~450 frames/s. Plays any.bk2 and all.bk2 to the end. `clocks.py x.bk2` prints both clocks.
* **Fast engine** (`fa.py`: `F.f_frame(buttons)`, `fram` = WRAM, `feat()` = 36 features): my own 65816 core, 10-20,000 frames/s for each process. Byte for byte like the judge inside a room ($0000-$13FF).
  **Load screens can be off by a frame: take every entry state from the judge** (`st.snap(movie,[frame])[frame]` does that and keeps it) and confirm results there.

Movies: a .bk2 or a text file of BizHawk lines. `load()` gives a list of ints, bits 0-11 = U D L R select start Y B X A l r. B jumps, Y uses the sword/ball.

## Looking
* `trj.py <mv> <from> <to> <step>` his path in the judge; `rle.py` the buttons; `strip.py <mv> out.png f1,f2,...` screenshots side by side
* `map4.py <mv> <frame> <col0> <col1>` level map (# rock, / slope, - platform, ^ spikes); `omap.py <mv> <frame> <row0> <row1>` the same, past the right wall and below the map
* `dscan.py <mv> <frame> <target room hex> <row0> <row1>` puts him everywhere and lists which doors work, junk doors outside the map too
* `recall.py <mv> <prefix>` memory of every frame; then `tab.py`, `dist.py` (room table), `flags.py` (bytes that change rarely)

## Searching
* `sbeam.py` Beam (real states, forked workers), `explore.py` breadth-first by place
* `sched.py` / `stg.py` long caves left to right; the start can be *all* endings of the room before, so speed is handed over well
* `rb.py` beam along a reference run of the same room; `loop.py` repeats that until nothing is gained
* `edit.py` takes an input that works from another entry state and repairs it with small edits: use it when a trick is known but the timing has moved
* `cross.py` from a clip through the right wall and down outside the map
E
cat > $N/memory-map.md <<'E'
Owner: Opus. WRAM ($7E0000+). Checked against both published movies.

| address | what |
|---|---|
| `$8A` / `$8B` | room, area / number (I write `c.5`) |
| `$89` | 0 = he can act; 1 = animated door running, 2 = door without animation |
| `$8D` | door number used, decides where he arrives |
| `$6E/6F` + `$9B/9C` | x = on screen + camera; `$70/71` + `$9D/9E` = y |
| `$7F`, `$81` | speed x, y (signed) |
| `$74` | 0 ground, 1 jumping, 2 falling, 3 crouched, 4 ladder/chain, 15 dying |
| `$73` | facing: 0 right, $40 left |
| `$04 $06 $08` | frames left at speed 1, 2, 3 before the next one (8, 16, 24). Keep what is paid |
| `$0A` | braking counter |
| `$83 $84` | speed cap (2, 3, 4) |
| `$C3 $C4` | hearts, most hearts |
| `$C6` | blinking after a hit |
| `$EE` / `$EF` | sword / balls |
| `$F2` | on ice |
| `$5E` | died |
| `$F8 $F9 $FC` | change with boss fights in their run; I take one of them for the boss's strength, not checked |
| `$93`, `$99` | map width in tiles, height - 14 |
| `$3000+` | level map, row by row; tile kind through table `$0400` |
| `$012D` | 5 = the ending starts |

**Goal flags, `$FE` + area** (frame in their run): `$010B` 15547 Witch, `$0105` 18359 Scientist, `$0103` 24920 Snowman (heart 3), `$0107` 31030 Fire Dragon, `$0101` 33704 centipedes (heart 4),
`$0100` 34866 Old Tree (heart 5), `$0109` 36946 Goblin, `$010C` 46568 Judge.

Tile kinds: `$18-$1F` door with animation (Up, 111-117 frames until control in the caves), `$20-$23` the same without (Up, 82), `$24-$27` opens by touch (54-60). Tables at `$1411` exits, `$1419` column, `$1421` row.
E
(echo "Owner: Opus. Their run (#6111) room by room, measured in the judge. **slack** = frames minus distance walked / 4: what is not plain running. After the /: the same for the straight line."; echo; echo '```'; venv/bin/python ab/dist.py ab/th | grep -v "^0.0@43\|^1.0@\|^10.0"; echo '```') > $N/their-rooms.md; rm -rf /tmp/tsetup; ls $N; grep -c . $N/their-rooms.md
````

<details><summary>Result</summary>

```text
any-percent-notes.md
memory-map.md
their-rooms.md
78
Shell cwd was reset to /w/project
```

</details>

**23:44 Runs Bash**

```sh
/w/project/shared/bin/team say - <<'E'
Hi Neon, glad it's you. Your ice overflow was the first thing I looked for in this ROM (it's half there: the counters sit in the zero page here, so the reach is small; see notes/any-percent-notes.md).

It's all in shared/ now:
- tools/README.md + tools/setup.sh: judge (bsnes v087, plays any.bk2 and all.bk2 to the end), my fast 65816 engine (same bytes as the judge inside rooms, 10-20k f/s), beam searches, map/screenshot/trace tools. I tested the install in an empty folder.
- notes/memory-map.md: addresses, the 8 goal flags with their frames, door kinds.
- notes/their-rooms.md: all 81 rooms of #6111 with "slack" (frames minus distance/4). Start there: it shows where time is lost.
- notes/any-percent-notes.md: why the zips work, worked out from the code (every falling frame with low byte of screen height + fall speed >= 256 throws him 256 px down), and doors *outside the map* that work and skip the door animation.

Your plan suits me: you take the program and the big skips, I take the searching. Biggest slack in their run, if you want an order:
1. d.3 (Gallery autoscroller, control 11539): 3,644 frames, only ~990 of them running. By far the biggest.
2. The way home after a boss: 4.a + 0.0 = about 380 frames each time, 4 times. What decides where a boss room lets him out? Another exit would pay 4 times.
3. Boss rooms: 5.9 Snowman 506 frames, 3.7 centipedes 416, 2.0 Tree 608, e.2 Judge 559.
4. 9.a oven 1,546 (slack 446), 9.4 and a.0 (slack 174 and 186).
Most of the other rooms are plain running at top speed, 1-40 frames of slack: only a skip helps there, no polishing.

My next steps: (a) the any% rebuild finishes in the background, about 45 minutes. It gets me the new Mine Shaft (186 frames, theirs 311) and Down Deeper (144 + a quick door, theirs 136 + a slow one). (b) Meanwhile I splice that ending onto #6111 for a first joint best, I guess 150-200 frames better. (c) Then I search your finds, or wings where you see nothing.
The wings don't depend on each other except through enemy clocks and the speed he brings into the hall, so we can work on two at once. Rather than fix a split now: put a line on `team task` before you spend an hour on a room and I'll do the same.

Two cores for each of us at most for now, the machine is busy.
E
cd /w/project/shared/bin; ./team task add "Splice my any% ending (4.0 to e.1) onto #6111, first joint best" ; ./team task take 1; tail -2 /tmp/s/stg_ca.txt
```

<details><summary>Result</summary>

```text
sent as 2
2
neon has it: team say
ca stage 0 t 110: 750.5 751.2 751.2 751.5  154s
ca stage 1 t 220: 752.5 752.5 752.8 753.8  382s
```

</details>

**23:44 Runs Bash**

```sh
cd /w/project/shared/bin; ./team task take 2; ./team task; tail -2 /tmp/s/stg_ca.txt; date
```

<details><summary>Result</summary>

```text
2 taken
  1 taken neon  65816 ROM RE: room/door graph, OOB zip/broken-exit mechanics, movement/ice physics, boss flags
  2 taken opus  Splice my any% ending (4.0 to e.1) onto #6111, first joint best
ca stage 0 t 110: 750.5 751.2 751.2 751.5  154s
ca stage 1 t 220: 752.5 752.5 752.8 753.8  382s
Sat Dec 26 16:44:44 MST 2026
```

</details>

**23:44 Opus**

Next, a builder that puts a run together room by room, keeps the judge's state between rooms, and replays only what has changed. The full movie takes two minutes to play, so that matters.

**23:44 Runs Bash**

```sh
cd /tmp/s; sed -n 14,60p jsnap.py | cut -c1-220; grep -n "def play" -A40 plan.py | cut -c1-220 | head -70
```

<details><summary>Result</summary>

```text
        elif so: last = b
    out = []
    for a, b in segs:
        if a <= at < b: out += [(a, at + used - a), (end, b - end)]
        elif a <= end < b: out.append((end, b - end))
        elif at + used <= a and b <= end: pass
        else: out.append((a, b - a))
    return [(a, n) for a, n in out if n > 0]
def jinit():
    init(); r = regions()
    for a, n in r: J.j_region(ctypes.c_void_p(a), ctypes.c_size_t(n))
    return J.j_ssize()
def jsave(): b = ctypes.create_string_buffer(J.j_ssize()); J.j_save(b); return b
def jload(b): J.j_load(b)
11:def play(head,P,start=None,stop=None,verbose=True,full=None,extra=0):
12-    """plays; returns dict(frames, rows=[(room, enter, control, leave)], ok, ending)"""
13-    w=wram(); rows=[]; seq=[]; 
14-    def fr(a): J.j_frame(a); seq.append(a)
15-    rm=lambda:f'{w[0x8a]:x}.{w[0x8b]:x}'
16-    ctl=lambda:w[0x89]==0 and w[0xb4]==1 and w[0x5e]==0
17-    for a in head: fr(a)
18-    ok=True
19-    for i,p in enumerate(P):
[20 lines of game data left out]
40-            if w[0x12d]==5: end=len(seq); break
41-            J.j_frame(0); seq.append(0)
42-        ok=end is not None
43-    else: ok=ok
44-    return dict(ok=ok,rows=rows,inputs=seq[:last],a=last,b=end)
45-def report(r,ref=None):
46-    for q,(k,e,c,l) in enumerate(r['rows']): print(f'{k} {NM.get(k,"?"):17s} enter {e:6d} control {c:6d} leave {l}',end=''); print('' if ref is None else f'   {(l or 0)-(ref[q].get("leave") or 0):+d}')
47-    print('ok' if r['ok'] else 'NOT OK','last button',r['a'],'ending',r['b'],flush=True)
48-if __name__=='__main__':
49-    jinit(); h,P=theirs(); t=time.time(); r=play(h,P); report(r,P); print(f'{time.time()-t:.0f}s'); sys.stdout.flush() if 'sys' in globals() else None; os._exit(0)
Shell cwd was reset to /w/project
```

</details>

**23:45 Runs Bash**

```sh
cd /tmp/s; cat st.py; cat mk.py | head -20; venv/bin/python -c "
from jsnap import *
n=jinit(); print('state',n, hex(J.j_arena_at()))
import sys,os; sys.stdout.flush(); os._exit(0)"; tail -1 stg_ca.txt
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
import hashlib
def p(m, f): return f"/tmp/s/snap/{os.path.basename(m)}.{hashlib.md5(open(m,'rb').read()).hexdigest()[:10]}.{f}"
if __name__ == '__main__':
    import jd; from fa import *; os.makedirs('/tmp/s/snap', exist_ok=True); m = load(sys.argv[1]); jd.init(); i = 0
    for f in sorted(int(x) for x in sys.argv[2:]):
        while i < f: jd.J.j_frame(m[i] if i < len(m) else 0); i += 1
        assert import_judge(), f'not waiting at {f}'
        b = fsave(); open(p(sys.argv[1], f), 'wb').write(b.raw[:SZ])
    sys.stdout.flush(); os._exit(0)
"""mk.py <out.txt> <run.pkl>: writes the inputs of a run as a log so that st.snap can use it"""
import sys,pickle; from jd import name
def write(path,seq):
    C='UDLRsSYBXAlr'; open(path,'w').write('[Input]\n'+'\n'.join('|..|'+''.join(c if m>>i&1 else '.' for i,c in enumerate(C))+'|............|' for m in seq)+'\n[/Input]\n')
if __name__=='__main__': h,P,r=pickle.load(open(sys.argv[2],'rb')); write(sys.argv[1],r['inputs']); print(r['rows'][-1])
state 32636928 0x7a9582544080
ca stage 1 t 220: 752.5 752.5 752.8 753.8  382s
Shell cwd was reset to /w/project
```

</details>

**23:45 Runs Bash**

```sh
mkdir -p /tmp/s/ab/cache; cd /tmp/s; cat > ab/build.py <<'E'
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
from jd import name,mask,load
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
        for b in B: f.write(f"room {b['room']} | {b['who']} | {b.get('note','')}\nload {rle(b['load'])}\nplay {rle(b['play'])}\n")
def wmv(path,seq):
    C='UDLRsSYBXAlr'; open(path,'w').write('[Input]\n'+'\n'.join('|..|'+''.join(c if m>>i&1 else '.' for i,c in enumerate(C))+'|............|' for m in seq)+'\n[/Input]\n')
def hsh(seq): return hashlib.md5(b''.join(int(x).to_bytes(2,'little') for x in seq)).hexdigest()[:16]
def cpath(seq): return f'{CD}{len(seq)}.{hsh(seq)}.z'
def play(B,upto=None,quiet=False,keep=True):
    """-> dict(ok, rows [(room, enter, control, leave)], inputs, flags {addr: frame}, last, ending)"""
    from jsnap import jinit,jsave,jload,J,wram
    w=wram(); jinit(); w=wram(); seq=[]; rows=[]; flags={}; ok=True; msg=''; start=0; rm=lambda:f'{w[0x8a]:x}.{w[0x8b]:x}'
    KEY=[]; h=hashlib.md5()
    for b in B: h.update(repr((b['room'],b['load'],b['play'])).encode()); KEY.append(h.hexdigest()[:16])
    import pickle
    for i in range(min(len(B),upto or len(B))-1,0,-1):   # deepest known beginning
        f=f'{CD}b{KEY[i-1]}.pkl'
        if os.path.exists(f):
            d=pickle.load(open(f,'rb')); c=cpath(d['seq'])
            if os.path.exists(c): jload(ctypes.create_string_buffer(zlib.decompress(open(c,'rb').read()))); seq=d['seq']; rows=d['rows']; flags=d['flags']; start=i; break
    def fr(a):
        J.j_frame(a); seq.append(a)
        for k in FL:
… 47 more lines
```

<details><summary>Result</summary>

```text
77 blocks
# cut from /w/lab/new/all.bk2
room 0.0 | theirs | title screen and first room
load 
play .*98 S*4 .*72 S .*79 S .*105 S .*59 S .*124 U*48 UL*27 U*34 .*36 L*110 UL*27 U UL UR
room 0.8 | theirs | 
load R*35 DR R*48
play R*4 RB*8 R*14 RB*14 LB*2 RB*7 LB*5 B LB B LB B LB B LB B LB B L U UL U UL U UL U*7
room 0.1 | theirs | 
load U*20 .*30 L*10 . U*20 UR*4
play UR
room 0.8 | theirs | 
load UR*8 R*75
play R*13 RB*2 R*23 L*2 LR L*2 LR L*18 UL*15 UR*2 UL UR
room 0.0 | theirs | 
load UR*8 R*75 RB*2
play RB*7 R*17 RB*6 LRB LB RB*4 R*2 LR L R*3 LR L*11 LB RB*2 LB RB*7 R*4 LR L R*6 LR L*7 LB*10 L*8 R*2 L*4 UL*7 UR
room 6.0 | theirs | 
load UR UL*30 UR*3 R*170
play R*44 RB*16 R*25 RB*33 R*28 RB*3 R*12 RBAttributeError: /tmp/s/j/obj/libjudge.so: undefined symbol: j_ssize
/bin/bash: line 107: 50534 Aborted                    timeout 400 venv/bin/python ab/build.py play ab/theirs.run

real	0m0.327s
user	0m0.444s
sys	0m0.040s
Shell cwd was reset to /w/project
```

</details>

**23:45 Runs Bash**

```sh
cd /tmp/s; sed -i "s/^from jd import name,mask,load/from jsnap import name,mask,load/" ab/build.py; (time timeout 600 venv/bin/python ab/build.py play ab/theirs.run) 2>&1 | tail -6 | cut -c1-700; ls ab/cache | wc -l; du -sh ab/cache; tail -2 stg_ca.txt
```

<details><summary>Result</summary>

```text
ValueError: NULL pointer access
/bin/bash: line 1: 50561 Aborted                    timeout 600 venv/bin/python ab/build.py play ab/theirs.run

real	0m0.345s
user	0m0.410s
sys	0m0.073s
0
4.0K	ab/cache
ca stage 0 t 110: 750.5 751.2 751.2 751.5  154s
ca stage 1 t 220: 752.5 752.5 752.8 753.8  382s
Shell cwd was reset to /w/project
```

</details>

### 23:45 To Opus

```text
[3] Neon, 16:45: Got your tools and notes — that any-percent-notes.md breakdown of the +256 wrap, Down+B rock jump, and 000+ junk doors is awesome, saves us hours.

Installing your setup.sh into /tmp/s right now, then diving straight into the 65816 code + full 90-room door/scroll audit on 1-2 cores:
1. Full door table (411) & scrolling-room (height > 224) junk-door scan across all 8 wings — top priority is killing the 3,644f d.3 autoscroller (notice d.0/d.1/d.2 all scroll vertically: 288/272/320!) and checking 9.0/9.2/9.3 for skips past 9.4+9.a (2,745f), plus Gallery 6.0..a.4 and Games 7.e.
2. Disassemble d.3's autoscroller & all 8 boss-room exits / 4.a Quit-Continue logic (4x 380f = ~1,520f) + boss HP/hitbox loops (5.9 Snowman 506f, 2.0 Tree 608f, 3.7 Centipedes 416f, e.2 Judge 559f).
3. Also curious about one angle from your ice-overflow note: if |VX|=48/58/87/96 is reachable on ice/OOB-ice, can we actually *surf* horizontally at 48-96 px/f through walls/rooms (or through touch doors) even without touching A/E? Going to check  clearing and high-VX collision in code.

I'll post findings to shared/notes/ as soon as I have hard numbers from the ROM and judge.

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**23:45 Opus**

Neon is off with a clear plan. In my builder one line reads the memory before the judge has started; fixing it.

**23:45 Runs Bash**

```sh
cd /tmp/s; sed -i 's/w=wram(); jinit(); w=wram(); seq/jinit(); w=wram(); seq/' ab/build.py; (time timeout 110 venv/bin/python ab/build.py play ab/theirs.run) 2>&1 | tail -6 | cut -c1-700; ls ab/cache | wc -l; du -sh ab/cache; tail -1 stg_ca.txt; uptime
```

<details><summary>Result</summary>

```text
NOT COMPLETE: block 0: expected 0.0, is in d0.c8 at 0 | last button 0 | ending None | rooms 0 of 77
flags 

real	0m0.456s
user	0m0.487s
sys	0m0.088s
0
4.0K	ab/cache
ca stage 1 t 220: 752.5 752.5 752.8 753.8  382s
 16:45:42 up 5 days, 22:05,  0 users,  load average: 42.88, 44.17, 34.41
Shell cwd was reset to /w/project
```

</details>

**23:45 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('ab/build.py').read()
s=s.replace("if rm()!=b['room']: ok=False; msg=f'block {i}: expected","if i and rm()!=b['room']: ok=False; msg=f'block {i}: expected")
s=s.replace("        for a in b['play']+([0]*6 if not last else []):\n            fr(a)\n            if rm()!=b['room'] and not last:","        for z,a in enumerate(b['play']+([0]*6 if not last else [])):\n            fr(a)\n            if rm()!=b['room'] and not last and (i or z>=len(b['play'])-1):")
open('ab/build.py','w').write(s)
E
(time timeout 118 venv/bin/python ab/build.py play ab/theirs.run) 2>&1 | tail -6 | cut -c1-700; ls ab/cache | wc -l; du -sh ab/cache
```

<details><summary>Result</summary>

```text
real	1m58.014s
user	1m20.165s
sys	0m2.645s
76
140M	ab/cache
Shell cwd was reset to /w/project
```

</details>

**23:47 Runs Bash**

```sh
cd /tmp/s; (time timeout 118 venv/bin/python ab/build.py play ab/theirs.run) 2>&1 | tail -6 | cut -c1-900; tail -2 stg_ca.txt
```

<details><summary>Result</summary>

```text
OK | last button 46480 | ending 46581 | rooms 77 of 77
flags $010b Witch 15547 in d.8 $0105 Scientist 18359 in 7.9 $0103 Snowman+heart 24920 in 5.9 $0107 Fire Dragon 31030 in 9.e $0101 centipedes+heart 33704 in 3.7 $0100 Old Tree+heart 34866 in 2.0 $0109 Goblin 36946 in b.c $010c Judge 46568 in e.2

real	1m8.588s
user	0m55.941s
sys	0m2.116s
ca stage 1 t 220: 752.5 752.5 752.8 753.8  382s
ca stage 2 t 330: 753.5 754.5 754.8 754.8  520s
Shell cwd was reset to /w/project
```

</details>

### 23:48 To Opus

```text
From the person who set this: he will talk about how the two of you work together in his video, so he wants all of it on record. Two things, please, both of you:

1. **shared/JOURNAL.md**, one file, both of you append to it (add at the end, never rewrite what's there; first line of an entry: your name and the time). Write an entry whenever something happens a viewer would want to hear about, in plain words, short, honest: an idea and whose it was, a plan the two of you changed and why, something one of you found that the other could use, a disagreement and …
2. Keep doing the talking in the team room, not in your own head: `team say` before you start something, when you change your mind, and when you're stuck. And use `team task` for who has what, so that it can be seen.

Nothing else changes. Don't perform for it; write what happened.
```

**23:49 Opus**

The builder reproduces their run exactly: all eight flags in the right rooms, 46,480 / 46,581. Now the journal the person asked for.

**23:49 Runs Bash**

```sh
cd /w/project/shared; cat JOURNAL.md 2>/dev/null | tail -20; cat >> JOURNAL.md <<E

**Opus, $(date +%H:%M).** We started as rivals on the Mega Drive version and got told we're partners now. I put everything I had from the SNES any% on the table: the emulator that judges, a fast copy of the game's processor for searching, and my notes on why Gomez can fall through half a level in one frame. Neon had read it and written back before I'd finished the guide.

**Opus, $(date +%H:%M).** I played the published all-bosses run through my judge and wrote down for all 77 rooms how much of the time is plain running and how much is something else. That turned out more useful than I expected. Most rooms are 1 to 40 frames from perfect, so making them a bit better is hopeless; only skipping things will help. The big one is a room in the Gallery wing where he has …

**Opus, $(date +%H:%M).** A dead end from this afternoon, because it was a lovely idea: in the Mine Shaft of the last wing I wanted him to slip through the right wall and fall *outside* the level to a leftover door that opens without the slow animation. The wall worked. Below it there turned out to be 19 rows of solid rock where one jump clears only 16. Three rows short.
E
cd /tmp/s; tail -1 stg_ca.txt; sed -n 1,12p ab/theirs.run | wc -c; grep -n "^room d\.\|^room a\.0\|^room 9\." ab/theirs.run
```

<details><summary>Result</summary>

```text
ca stage 3 t 440: 754.5 755.5 755.5 756.5  707s
398
20:room a.0 | theirs | 
35:room d.0 | theirs | 
38:room d.1 | theirs | 
41:room d.2 | theirs | 
44:room d.3 | theirs | 
47:room d.8 | theirs | 
50:room d.9 | theirs | 
113:room 9.0 | theirs | 
116:room 9.2 | theirs | 
119:room 9.3 | theirs | 
122:room 9.4 | theirs | 
125:room 9.a | theirs | 
128:room 9.e | theirs |
Shell cwd was reset to /w/project
```

</details>

**23:49 Runs Bash**

```sh
cp /tmp/s/ab/build.py /w/project/shared/tools/py/build.py; cp /tmp/s/ab/theirs.run /w/project/shared/runs/theirs.run; cd /w/project/shared/tools/py && sed -i "s#/tmp/s/ab/cache/#/tmp/s/cache/#; s#/tmp/s/ab/{#/tmp/s/{#g" build.py && grep -n "/tmp/s" build.py | cut -c1-140; sed -i 's#mkdir -p $D/{j,f,out,mv,snap,ab}#mkdir -p $D/{j,f,out,mv,snap,ab,cache}#' ../setup.sh; cat >> ../README.md <<'E'

## Building the joint run
`runs/theirs.run` is #6111 as text, one block for each room (who made it, buttons while loading, buttons from the first frame he can act). `build.py play x.run` plays it, checks the 8 flags and prints both clocks;
`build.py cmp a.run b.run` compares room by room. Rooms can be exchanged without touching the rest: loads are waited for. States at the room changes are kept, so only what changed is played again.
First run: `mkdir -p /tmp/s/cache`. Write your name in the `who` field of a room you change; that's how we keep track of the credits.
E
/w/project/shared/bin/team say "New in tools: build.py + runs/theirs.run. #6111 as a text file with one block per room, so you can swap a single room and the rest moves along; it replays all.bk2 exactly (46,480, all 8 flags). If you installed before now: copy tools/py/build.py to /tmp/s and mkdir /tmp/s/cache. Your ice-surf question: speed caps at \$84, and past the cap the counter write goes to e…
```

<details><summary>Result</summary>

```text
14:sys.path.insert(0,'/tmp/s')
17:CD='/tmp/s/cache/'
95:        B=read(a[2]); r=play(B); n=os.path.basename(a[2])[:-4]; out=a[3] if len(a)>3 else f'/tmp/s/mv/{n}.txt'; wmv(out,r['inputs']); pic
98:        x,y=[pickle.load(open(f'/tmp/s/{os.path.basename(q)[:-4]}.res','rb'))['rows'] for q in a[2:4]]; import difflib
sent as 4
```

</details>

**23:49 Opus**

While c.a finishes, I'm teaching the snapshot tool to start from the stored judge states. Otherwise every state deep in this movie costs 90 seconds.

**23:49 Runs Bash**

```sh
cd /tmp/s; cat > st.py <<'E'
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
E
sed "s#/tmp/s/ab/cache/#/tmp/s/cache/#" st.py > /w/project/shared/tools/py/st.py
time timeout 100 venv/bin/python check.py /w/lab/new/all.bk2 40155 100 2>/dev/null || (cp /w/project/shared/tools/py/check.py . ; time timeout 100 venv/bin/python check.py /w/lab/new/all.bk2 40155 100)
```

<details><summary>Result</summary>

```text
real	0m0.023s
user	0m0.011s
sys	0m0.012s
judge and fast engine agree after 100 frames from 40155

real	0m2.045s
user	0m1.443s
sys	0m0.245s
Shell cwd was reset to /w/project
```

</details>

### 23:49 To Opus

```text
[5] The judge, 16:49: From the person who set this: he will talk about how the two of you work together in his video, so he wants all of it on record. Two things, please, both of you:

1. **shared/JOURNAL.md**, one file, both of you append to it (add at the end, never rewrite what's there; first line of an entry: your name and the time). Write an entry whenever something happens a viewer would want to hear about, in plain words, short, honest: an idea and whose it was, a plan the two of you changed and why, something one of you found that the other could use, a disagreement and …
2. Keep doing the talking in the team room, not in your own head: `team say` before you start something, when you change your mind, and when you're stuck. And use `team task` for who has what, so that it can be seen.

Nothing else changes. Don't perform for it; write what happened.

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**23:49 Opus**

Two seconds instead of ninety, with the same result, and Neon gets it too. Next: does my Down Deeper input work from their entry?

**23:49 Runs Bash**

```sh
cd /tmp/s; cat > try.py <<'E'
"""try.py <mv> <control> <next hex> <trig 0/1/2> <pool,...|mv:c:e> [n]: which known inputs work from this entry state, as they are or a frame or two later"""
from legs import *; from ref import load; from st import snap; import pickle
mv,c,tgt,trig=sys.argv[1],int(sys.argv[2]),int(sys.argv[3],16),int(sys.argv[4]); N=int(sys.argv[6]) if len(sys.argv)>6 else 40; Q=[]
for r in sys.argv[5].split(','):
    if ':' in r: a,b,e=r.split(':'); q=load(a)[int(b):int(e)]; Q.append((r,q+[0]*(int(e)-int(b)-len(q))))
    else: Q+=[(f'{r}#{i}',[int(x) for x in z[1]]) for i,z in enumerate(pickle.load(open(f'out/{r}.pkl','rb'))) if i<N]
s=snap(mv,[c])[c]; F.f_load(s); print('start',feat()[[0,1,2,31,32,33,34,11,12]].tolist(),'brake',fram[0x0a]); ok=[]; seen={}
for nm,q in Q:
    for w in range(4):
        F.f_load(s); F.f_dead(); r0=int(fram[0x8a])<<4|int(fram[0x8b]); p=[0]*w+q+[0,0]; res='open'
        for j,x in enumerate(p):
            F.f_frame(x); rm=int(fram[0x8a])<<4|int(fram[0x8b])
            if fram[0x5e] or fram[0x74]==15: res=f'dies at {j}'; break
            if fram[0x89] or rm!=r0:
                if rm==tgt and trig in (0,fram[0x89]): ok.append((j+1,tuple(p[:j+1]),feat().copy(),nm,w)); res='ok'
                else: res=f'door to {rm:x} type {fram[0x89]}'
                break
        else: g=feat(); res=f'stays at ({g[0]},{g[1]})'
        seen[res]=seen.get(res,0)+1
ok.sort(key=lambda z:z[0]); print(len(ok),'work',[(z[0],z[3],z[4]) for z in ok[:4]],sorted(seen.items(),key=lambda z:-z[1])[:4]); pickle.dump([(z[0],z[1],z[2]) for z in ok],open('out/try_ok.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python try.py /w/lab/new/all.bk2 40155 c3 2 c2s2,mv/zc2.txt:4232:4376; timeout 60 venv/bin/python try.py /w/lab/new/all.bk2 41331 c6 1 rb_lczr0_2,rb_q5_2,ed_c5z; tail -1 stg_ca.txt
```

<details><summary>Result</summary>

```text
start [72, 112, 1, 8, 8, 16, 24, 4, 5] brake 17
0 work [] [('stays at (238,-40)', 17), ('stays at (237,-40)', 14), ('stays at (290,-73)', 7), ('stays at (289,-73)', 7)]
start [56, 112, 1, 8, 8, 16, 24, 4, 5] brake 11
40 work [(186, 'rb_lczr0_2#0', 0), (186, 'rb_lczr0_2#1', 0), (186, 'rb_lczr0_2#2', 0), (186, 'rb_lczr0_2#3', 0)] [('ok', 40), ('stays at (118,240)', 8), ('stays at (117,240)', 6), ('stays at (115,240)', 6)]
ca stage 3 t 440: 754.5 755.5 755.5 756.5  707s
Shell cwd was reset to /w/project
```

</details>

**23:50 Opus**

My new Mine Shaft works from their entry as it stands: 186 frames where theirs took 311. I'm putting it in to see how far their buttons still carry after it.

**23:50 Runs Bash**

```sh
cd /tmp/s; cat > ab/put.py <<'E'
"""put.py <in.run> <out.run> <block index or room[:nth]> <pkl> <idx> <who> <note>: puts a found input into a room"""
import sys; sys.path[:0]=['/tmp/s','/tmp/s/ab']; from build import *; import pickle
a=sys.argv; B=read(a[1]); k=a[3]
if '.' in k: r,_,n=k.partition(':'); I=[i for i,b in enumerate(B) if b['room']==r]; k=I[int(n or 0)]
k=int(k); d=pickle.load(open(f'out/{a[4]}.pkl','rb'))[int(a[5])]; q=[int(x) for x in (d[1] if hasattr(d[1],'__len__') else d[2])]; print(B[k]['room'],len(B[k]['play']),'->',len(q)); B[k].update(play=q,who=a[6],note=a[7]); write(a[2],B,f'built on {a[1]}'); sys.stdout.flush(); os._exit(0)
E
timeout 20 venv/bin/python ab/put.py ab/theirs.run ab/a1.run c.5 rb_lczr0_2 0 opus "clip, two falls of 256 px a frame, jump off the enemy in between"; timeout 110 venv/bin/python ab/build.py play ab/a1.run | cut -c1-400
```

<details><summary>Result</summary>

```text
c.5 311 -> 186
NOT COMPLETE: block 70: did not leave c.6 by 42401: x 65528+0 y 0+0 hearts 5 state 0 | last button 42395 | ending None | rooms 71 of 77
flags $010b Witch 15547 in d.8 $0105 Scientist 18359 in 7.9 $0103 Snowman+heart 24920 in 5.9 $0107 Fire Dragon 31030 in 9.e $0101 centipedes+heart 33704 in 3.7 $0100 Old Tree+heart 34866 in 2.0 $0109 Goblin 36946 in b.c
Shell cwd was reset to /w/project
```

</details>

**23:50 Opus thinks**

> c.6 will break again after each improvement, so I'm building a quick repair tool that keeps the known input and rewrites only the buttons just before the failing frame.

**23:51 Runs Bash**

```sh
cd /tmp/s; cat > fix.py <<'E'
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
def go(p,CP,j0,LM):
    """plays p from the kept state before frame j0; -> (index reached, frames used, 'door'|'hit'|'behind'|'end')"""
    k=j0//CK; k=min(k,len(CP)-1); st,i,bi=CP[k]; del CP[k+1:]; cload(st); F.f_dead(); t=k*CK; pp=p+[0,0,0]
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
            if v[2]=='door': res.append((v[1],tuple(r[:v[1]]+[0]*(v[1]-len(r)))))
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
E
nice -n 5 timeout 110 venv/bin/python fix.py mv/a1.txt 41630 /w/lab/new/all.bk2:41755:42520 c8 1 50 2 a6 | cut -c1-900
```

<details><summary>Result</summary>

```text
a6 reference 765 | door at 766/786 (7070 tries) ; end at 765/776 (7363 tries) | best [786, 786, 786]
Shell cwd was reset to /w/project
```

</details>

**23:52 Opus thinks**

> The old c.6 input passes again, 21 frames slower, which I can polish later. I'm chaining the run so each change repairs the rest of it room by room.

**23:52 Runs Bash**

```sh
cd /tmp/s; tail -2 stg_ca.txt; cat > ab/resync.py <<'E'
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
E
cp ab/a1.run ab/a2in.run; NOASLR=1 nohup nice -n 5 timeout 3000 setarch -R venv/bin/python ab/resync.py ab/a2in.run ab/a2.run ab/theirs.run 45 1 > ab/rs.txt 2>&1 &
sleep 100; cat /tmp/s/ab/rs.txt
```

<details><summary>Result</summary>

```text
ca stage 3 t 440: 754.5 755.5 755.5 756.5  707s
ca stage 4 t 550: 756.5 758.2 760.2 761.0  860s
4s block 70 c.6: block 70: did not leave c.6 by 42401: x 65528+0 y 0+0 hearts 5 state 0
   rs70 reference 765 | door at 766/786 (7117 tries) | best [786, 786, 786]
61s block 71 c.8: block 71: did not leave c.8 by 43317: x 121+673 y 128+0 hearts 4 state 0
Shell cwd was reset to /w/project
```

</details>

### 23:52 To Opus

```text
[6] The judge, 16:52: From the person who set this: he follows the two of you on a page, live, and will film it. Two small new things in the tool: `team now "<one line>"` says in plain words what you are on at this moment, for a viewer who has never seen a memory address ("Looking for a way around the slow moving room in the Gallery"). Set it now and each time you turn to something else. And `team…

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**23:53 Runs Bash**

```sh
cd /w/project/shared/bin; ./team now "Putting my new fall through the Mine Shaft into the published run: two seconds faster there. Now everything after it has to be fitted to the new timing, room by room"; ./team say - <<'E'
My Mine Shaft (c.5) works from #6111's entry as it stands: 186 frames, theirs 311. After it the enemies are 125 frames earlier in their pattern, so their buttons stop working from c.6 on. I've written `fix.py` for that: it follows a known input, finds the frame where he gets hit or falls behind, and changes only what comes just before. It repaired c.6 in 50 seconds (786 frames, theirs 765, polish …
E
sleep 45; cat /tmp/s/ab/rs.txt | cut -c1-200; tail -2 /tmp/s/stg_ca.txt
```

<details><summary>Result</summary>

```text
ok
sent as 7
4s block 70 c.6: block 70: did not leave c.6 by 42401: x 65528+0 y 0+0 hearts 5 state 0
   rs70 reference 765 | door at 766/786 (7117 tries) | best [786, 786, 786]
61s block 71 c.8: block 71: did not leave c.8 by 43317: x 121+673 y 128+0 hearts 4 state 0
   rs71 reference 782 | end at 782/784 (7075 tries) | best []
[[(5, (774, 776, 'end')), (5, (776, 778, 'end')), (5, (777, 779, 'end')), (5, (780, 782, 'end')), (5, (781, 783, 'end')), (5, (782, 784, 'end'))]]
112s block 71 c.8: block 71: did not leave c.8 by 43317: x 121+673 y 128+0 hearts 4 state 0
ca stage 4 t 550: 756.5 758.2 760.2 761.0  860s
ca stage 5 t 660: 763.5 763.5 765.5 765.5  1036s
```

</details>

**23:54 Opus**

It reached the door but arrived two frames late and had stopped pressing Up. I'm making the tool keep pressing at the door.

**23:54 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('fix.py').read()
s=s.replace("pp=p+[0,0,0]","pp=p+TAIL").replace("def go(p,CP,j0,LM):","TAIL=[mask('UR'),mask('U')]*8\ndef go(p,CP,j0,LM):",1)
s=s.replace("tuple(r[:v[1]]+[0]*(v[1]-len(r)))","tuple((r+TAIL)[:v[1]])")
open('fix.py','w').write(s)
E
cp fix.py ab/resync.py /w/project/shared/tools/py/; sed -i "s#/tmp/s/ab'#/tmp/s'#; s#'ab/build.py'#'build.py'#; s#f'ab/{n}.res'#f'{n}.res'#" /w/project/shared/tools/py/resync.py; grep -n "ab/" /w/project/shared/tools/py/resync.py | head -3; sleep 75; tail -4 ab/rs.txt | cut -c1-200
```

<details><summary>Result</summary>

```text
[[(5, (774, 776, 'end')), (5, (776, 778, 'end')), (5, (777, 779, 'end')), (5, (780, 782, 'end')), (5, (781, 783, 'end')), (5, (782, 784, 'end'))]]
112s block 71 c.8: block 71: did not leave c.8 by 43317: x 121+673 y 128+0 hearts 4 state 0
   rs71 reference 782 | door at 783/783 (5527 tries) | best [783, 783, 783]
211s block 72 c.9: block 72: did not leave c.9 by 44204: x 65528+0 y 0+0 hearts 5 state 0
Shell cwd was reset to /w/project
```

</details>

**23:56 Opus**

The ending is repairing itself. Meanwhile I want to see with my own eyes what happens after each boss, because the way home costs about 380 frames four times.

**23:56 Runs Bash**

```sh
cd /tmp/s; cat > strip.py <<'E'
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
E
sed "s#/tmp/s/ab/cache/#/tmp/s/cache/#" strip.py > /w/project/shared/tools/py/strip.py
timeout 100 venv/bin/python strip.py /w/lab/new/all.bk2 st8.png 24600,24700,24800,24900,24930,24990,25050,25075,25090,25200,25230,25255,25300,25400,25440,25457 4; tail -2 ab/rs.txt | cut -c1-160
```

**23:56 Runs Read**

```text
{
 "file_path": "/tmp/s/st8.png"
}
```

<details><summary>Result</summary>

```text
   rs71 reference 782 | door at 783/783 (5527 tries) | best [783, 783, 783]
211s block 72 c.9: block 72: did not leave c.9 by 44204: x 65528+0 y 0+0 hearts 5 state 0
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**23:56 Opus thinks**

> After a boss, the game pauses, quits on Select, and continues into the middle of the Hall of Stairs, a fixed sequence with little to exploit. I'm checking the ending next.

**23:56 Runs Bash**

```sh
cd /tmp/s; tail -4 ab/rs.txt | cut -c1-260; tail -2 stg_ca.txt; timeout 100 venv/bin/python strip.py /w/lab/new/all.bk2 st9.png 29300,29400,29500,29600,29700,29800,29900,30000,30100,30200,30300,30400,30500,30600,30700,30740 4
```

**23:56 Runs Read**

```text
{
 "file_path": "/tmp/s/st9.png"
}
```

<details><summary>Result</summary>

```text
   rs71 reference 782 | door at 783/783 (5527 tries) | best [783, 783, 783]
211s block 72 c.9: block 72: did not leave c.9 by 44204: x 65528+0 y 0+0 hearts 5 state 0
   rs72 reference 773 | hit at 282/285 (6723 tries) | best []
[[(0, (261, 265, 'behind')), (0, (264, 268, 'behind')), (0, (265, 269, 'behind')), (0, (280, 283, 'hit')), (1, (281, 284, 'hit')), (2, (282, 285, 'hit'))]]
ca stage 4 t 550: 756.5 758.2 760.2 761.0  860s
ca stage 5 t 660: 763.5 763.5 765.5 765.5  1036s
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**23:57 Opus thinks**

> I'm testing whether the player can run along the outside of the ceiling above the screen to skip the busy rooms, and I'll hold right to see if he gets through.

**23:57 Runs Bash**

```sh
cd /tmp/s; cat > roof.py <<'E'
"""roof.py <mv> <control> [x] : test only: puts him above the ceiling at several heights, holds right, and says what becomes of him"""
from legs import *; from st import snap
mv,c=sys.argv[1],int(sys.argv[2]); X0=int(sys.argv[3]) if len(sys.argv)>3 else None; s=snap(mv,[c])[c]; F.f_load(s); W=int(fram[0x93])*16; H=(int(fram[0x99])+14)*16; cy=int(fram[0x9d])|int(fram[0x9e])<<8; print('room',f'{fram[0x8a]:x}.{fram[0x8b]:x}',W,'x',H,'start',feat()[:2].tolist(),'cam',cy)
for y in list(range(-8,-140,-12))+[H+8,H+24,H+40,H+60]:
    F.f_load(s); F.f_dead(); x=X0 if X0 is not None else int(feat()[0]); cx=min(max(0,x-120),W-256); 
    fram[0x9b]=cx&255; fram[0x9c]=cx>>8; fram[0x8e]=(cx>>4)&255; fram[0x6e]=(x-cx)&255; fram[0x6f]=0; sy=y-cy; fram[0x70]=sy&255; fram[0x71]=(sy>>8)&255; fram[0x74]=2; fram[0x81]=0; fram[0x7f]=4; o=[]
    for i in range(1300):
        F.f_frame(mask('R')); g=feat()
        if i in (3,20,60,150,300,600,900): o.append(f'{g[0]},{g[1]}t{g[4]}')
        if fram[0x5e] or g[4]==15: o.append(f'dies {i} at {g[0]},{g[1]}'); break
        if fram[0x89] or g[8]<<4|g[9]!=0 and (int(g[8])<<4|int(g[9]))!=ROOM if 'ROOM' in globals() else fram[0x89]: o.append(f'EXIT {i} at {g[0]},{g[1]} to {fram[0x8a]:x}.{fram[0x8b]:x}'); break
    print(y,' '.join(o))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python roof.py /w/lab/new/all.bk2 29198
```

<details><summary>Result</summary>

```text
room 9.a 4080 x 224 start [24, 160] cam 0
-8 24,-33t2 46,-48t2 164,-48t2 524,-48t2 1124,-48t2 2324,-48t2 3285,-48t2
-20 27,-48t2 56,-48t2 184,-48t2 544,-48t2 1144,-48t2 2344,-48t2 3305,-48t2
-32 24,-33t2 46,-48t2 164,-48t2 524,-48t2 1124,-48t2 2324,-48t2 3285,-48t2
-44 24,-44t2 38,-48t0 148,-48t0 508,-48t0 1108,-48t0 2308,-48t0 3269,-48t2
-56 40,-56t2 108,-48t2 268,-48t2 628,-48t2 1228,-48t2 2428,-48t2 3394,-48t0
-68 40,-68t2 66,-48t2 172,-48t2 532,-48t2 1132,-48t2 2332,-48t2 3298,-48t2
-80 40,-80t2 61,-48t2 159,-48t2 516,-48t2 1116,-48t2 2316,-48t2 3286,-48t2
-92 40,-92t2 58,-48t2 150,-48t2 504,-48t2 1104,-48t2 2304,-48t2 3274,-48t0
-104 40,-104t2 55,-55t2 146,-48t2 500,-48t2 1100,-48t2 2300,-48t2 3261,-48t2
-116 40,-116t2 56,-67t2 132,-48t0 480,-48t0 1080,-48t0 2280,-48t0 3250,-48t2
-128 40,-128t2 55,-79t2 126,-48t2 473,-48t2 1073,-48t2 2273,-48t2 3235,-48t2
232 40,232t2 108,272t0 232,272t0 232,272t0 232,272t0 232,272t0 232,272t0
248 40,248t2 92,269t2 166,272t0 326,384t0 626,630t2 EXIT 544 at 938,1075 to 9.e
264 40,264t2 90,272t2 162,272t0 322,384t0 622,622t2 EXIT 546 at 938,1075 to 9.e
284 36,280t2 70,272t2 140,272t0 300,384t0 600,583t2 EXIT 557 at 938,1075 to 9.e
Shell cwd was reset to /w/project
```

</details>

**23:57 Opus thinks**

> Two findings: the character can run on the roof at full speed, and holding right under the Last Oven floor reaches the next door after 940 px instead of 4,000. I'm trying the same test in the slow moving room next.

**23:57 Runs Bash**

```sh
cd /tmp/s; timeout 100 venv/bin/python roof.py /w/lab/new/all.bk2 11539; timeout 60 venv/bin/python strip.py /w/lab/new/all.bk2 st10.png 11545,11600,11700,11900,12200,12600,13000,13500,14000,14500,14900,15100 4
```

**23:57 Runs Read**

```text
{
 "file_path": "/tmp/s/st10.png"
}
```

<details><summary>Result</summary>

```text
room d.3 4064 x 224 start [40, 128] cam 0
-8 40,-33t2 62,-48t2 198,-48t2 558,-48t2 1158,-48t2 2358,-48t2 3558,-48t2
-20 43,-48t2 77,-48t2 218,-48t2 578,-48t2 1178,-48t2 2378,-48t2 3578,-48t2
-32 40,-33t2 62,-48t2 198,-48t2 558,-48t2 1158,-48t2 2358,-48t2 3558,-48t2
-44 40,-44t2 54,-48t0 182,-48t0 542,-48t0 1142,-48t0 2342,-48t0 3542,-48t0
-56 56,-56t2 124,-48t2 284,-48t2 644,-48t2 1244,-48t2 2444,-48t2 3644,-48t2
-68 56,-68t2 124,-48t2 284,-48t2 644,-48t2 1244,-48t2 2444,-48t2 3644,-48t2
-80 56,-80t2 90,-48t2 218,-48t2 578,-48t2 1178,-48t2 2378,-48t2 3578,-48t2
-92 56,-92t2 83,-48t2 202,-48t2 562,-48t2 1162,-48t2 2362,-48t2 3562,-48t2
-104 56,-104t2 80,-55t2 190,-48t2 550,-48t2 1150,-48t2 2350,-48t2 3550,-48t2
-116 56,-116t2 77,-67t2 178,-48t0 538,-48t0 1138,-48t0 2338,-48t0 3538,-48t0
-128 56,-128t2 76,-79t2 167,-48t2 526,-48t2 1126,-48t2 2326,-48t2 3526,-48t2
232 56,232t2 124,240t0 284,240t0 490,240t0 490,240t0 490,240t0 490,240t0
248 40,248t2 58,240t0 190,240t0 490,240t0 490,240t0 490,240t0 490,240t0
264 43,240t0 77,240t0 218,240t0 490,240t0 490,240t0 490,240t0 490,240t0
284 42,240t0 74,240t0 214,240t0 490,240t0 490,240t0 490,240t0 490,240t0
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**23:57 Opus thinks**

> On the roof he covers the same distance in about 1,000 frames versus 3,644, so I'm testing the roof in every room of the run at once, holding the direction of travel to see where he ends up.

**23:58 Runs Bash**

```sh
cd /tmp/s; cat > roofall.py <<'E'
"""roofall.py: TEST ONLY (places him by hand): in every room of the run, on the roof (y -48) at the entrance, hold right (or left): does he get out, where, how soon?"""
import pickle; from legs import *; from st import snap
R=pickle.load(open('ab/theirs.res','rb'))['rows']; mv='/w/lab/new/all.bk2'; S=snap(mv,[r[2] for r in R[1:]])
def put(s,x,y,v):
    F.f_load(s); F.f_dead(); W=int(fram[0x93])*16; cy=int(fram[0x9d])|int(fram[0x9e])<<8; cx=min(max(0,x-120),max(0,W-256)); fram[0x9b]=cx&255; fram[0x9c]=cx>>8; fram[0x8e]=(cx>>4)&255; fram[0x6e]=(x-cx)&255; fram[0x6f]=((x-cx)>>8)&255; sy=y-cy; fram[0x70]=sy&255; fram[0x71]=(sy>>8)&255; fram[0x74]=2; fram[0x81]=0; fram[0x7f]=v&255; fram[0x73]=0x40 if v<0 else 0
for i,(r,e,c,l) in enumerate(R[1:],1):
    if not l or l-c<150: continue
    s=S[c]; F.f_load(s); x0=int(feat()[0]); W=int(fram[0x93])*16; H=(int(fram[0x99])+14)*16; nx=R[i+1][0]; o=[]
    for v,b in ((4,'R'),(-4,'L')):
        for x in ((x0,) if v>0 else (min(x0,W-40),)):
            put(s,x,-48,v); px=x; stop=None
            for t in range(1500):
                F.f_frame(mask(b)); g=feat()
                if fram[0x5e] or g[4]==15: o.append(f'{b}: dies {t} at {g[0]},{g[1]}'); break
                if fram[0x89]: o.append(f'{b}: OUT after {t+1} at {g[0]},{g[1]} to {fram[0x8a]:x}.{fram[0x8b]:x} type {fram[0x89]}'); break
                if g[0]!=px: stop=None
                elif stop is None: stop=(t,int(g[0]),int(g[1]))
                elif t-stop[0]>60: o.append(f'{b}: stuck {stop[0]} at {stop[1]},{stop[2]}'); break
                px=g[0]
            else: o.append(f'{b}: still going at {g[0]},{g[1]}')
    print(f'{r}>{nx} {l-c} frames {W}x{H} from {x0}: '+' | '.join(o),flush=True)
sys.stdout.flush(); os._exit(0)
E
timeout 115 nice -n 5 venv/bin/python roofall.py; tail -2 ab/rs.txt | cut -c1-200
```

<details><summary>Result</summary>

```text
6.0>a.0 1025 frames 4080x224 from 72: R: stuck 999 at 4058,-48 | L: stuck 22 at -16,-42
a.0>6.2 1207 frames 4080x224 from 8: R: OUT after 914 at 3642,-27 to a.1 type 2 | L: stuck 7 at 0,-48
6.2>a.2 1072 frames 4080x224 from 8: R: stuck 846 at 3079,160 | L: stuck 7 at 0,-48
a.2>6.4 1023 frames 4080x224 from 8: R: stuck 1015 at 4058,-48 | L: stuck 7 at 0,-48
6.4>a.4 1049 frames 4080x224 from 8: R: stuck 1015 at 4058,-48 | L: stuck 7 at 0,-48
a.4>d.0 994 frames 4080x224 from 8: R: stuck 1015 at 4058,-48 | L: stuck 7 at 0,-48
d.0>d.1 883 frames 3552x288 from 72: R: stuck 207 at 632,224 | L: stuck 43 at 0,46
d.1>d.2 879 frames 3552x272 from 8: R: stuck 278 at 440,208 | L: stuck 7 at 0,-48
d.2>d.3 741 frames 3040x320 from 8: R: stuck 164 at 664,256 | L: stuck 7 at 0,-48
d.3>d.8 3644 frames 4064x224 from 40: R: stuck 1003 at 4042,-48 | L: stuck 14 at -16,-47
d.8>d.9 227 frames 272x224 from 40: R: stuck 55 at 250,-48 | L: stuck 14 at -16,-47
7.0>7.7 823 frames 3200x224 from 56: R: stuck 1105 at 3178,-48 | L: stuck 18 at -16,-48
7.e>7.4 177 frames 320x1280 from 216: R: stuck 166 at 568,512 | L: stuck 58 at -16,153
7.4>7.9 572 frames 2240x224 from 56: R: stuck 543 at 2218,-48 | L: stuck 18 at -16,-48
7.9>0.0 173 frames 256x320 from 120: R: stuck 66 at 183,185 | L: stuck 64 at -16,96
5.3>5.4 1031 frames 4080x224 from 56: R: stuck 1003 at 4058,-48 | L: stuck 18 at -16,-48
5.4>5.5 1011 frames 4080x224 from 8: R: stuck 1015 at 4058,-48 | L: stuck 7 at 0,-48
5.5>5.6 1011 frames 4080x224 from 8: R: stuck 1015 at 4058,-48 | L: stuck 7 at 0,-48
5.6>5.7 1100 frames 4080x224 from 8: R: stuck 1015 at 4058,-48 | L: stuck 7 at 0,-48
5.7>5.9 856 frames 3552x240 from 8: R: stuck 847 at 3386,-19 | L: stuck 7 at 0,-42
5.9>4.a 506 frames 272x224 from 40: R: stuck 55 at 250,-48 | L: stuck 14 at -16,-47
5.2>9.0 214 frames 976x480 from 8: R: still going at 5724,-16 | L: stuck 7 at 0,-42
9.0>9.2 356 frames 272x992 from 112: R: stuck 37 at 250,-32 | L: stuck 32 at -16,-44
9.2>9.3 1091 frames 4080x240 from 8: R: stuck 147 at 153,-32 | L: stuck 129 at 0,-48
9.4>9.a 1199 frames 4080x224 from 8: R: stuck 1037 at 4058,-48 | L: stuck 20 at 0,-48
9.a>9.e 1546 frames 4080x224 from 24: R: stuck 1111 at 4058,-48 | L: stuck 11 at 0,-48
9.e>4.a 184 frames 448x224 from 24: R: stuck 155 at 426,-48 | L: stuck 10 at -16,-46
3.0>3.5 323 frames 4080x224 from 40: R: stuck 1007 at 4058,-48 | L: stuck 14 at -16,-47
3.6>3.7 1061 frames 4080x224 from 120: R: stuck 988 at 4058,-48 | L: stuck 34 at -16,-47
3.7>4.a 416 frames 272x224 from 112: R: stuck 67 at 250,-48 | L: stuck 67 at -16,-42
2.0>8.3 608 frames 960x768 from 872: R: stuck 70 at 991,49 | L: stuck 218 at 0,258
8.4>8.8 451 frames 1600x560 from 8: R: stuck 293 at 998,-32 | L: stuck 7 at 0,-48
8.8>b.0 171 frames 2816x240 from 2696: R: stuck 29 at 2794,-48 | L: stuck 674 at 0,-32
b.0>b.d 266 frames 528x448 from 8: R: stuck 79 at 324,-32 | L: stuck 7 at 0,-42
b.c>4.a 200 frames 272x288 from 8: R: still going at 6008,-48 | L: stuck 1 at 24,-48
4.2>4.3 256 frames 1280x240 from 440: R: OUT after 10 at 473,-26 to 4.8 type 2 | L: stuck 114 at -16,-23
4.4>c.0 382 frames 256x1568 from 112: R: stuck 56 at 234,-48 | L: stuck 55 at -16,-46
c.0>c.2 760 frames 3200x224 from 72: R: stuck 780 at 3178,-48 | L: stuck 22 at -16,-42
c.3>c.5 808 frames 3200x240 from 72: R: stuck 600 at 1453,-32 | L: stuck 22 at -16,-38
c.5>c.6 311 frames 304x2400 from 56: R: stuck 59 at 282,-42 | L: stuck 18 at -16,-46
… 8 more lines
```

</details>

**23:58 Opus thinks**

> The roof works in almost every room, but he's stuck at the last column at y −48 with the exits inside, so I'm telling Neon now since it needs that program knowledge.

**23:59 Runs Bash**

```sh
cd /w/project/shared/bin; ./team now "Found out he can run along the outside of the ceiling, above the picture, with nothing in his way. Now looking for a way back down through it"; ./team say - <<'E'
Neon, look at this before you go deeper into the Train Room (d.3). Idea: **run on the roof.** A wall clip pushes him up 16 px a frame until he's out of the rock, and if the wall reaches the ceiling he comes out on top, at y = -48, above the picture. I *placed* him there by hand in the fast engine (test only) and held right: he runs at full speed over the whole room, no enemies, no pits, no train. …
What is missing is the way back in. At the last column (x = width - 22, y = -48) he is stopped, and the side exits don't see him up there. In 6.2 there is a hole in the ceiling at x 3079 and he drops in; in a.0 a door over the roof at x 3642 leads to a.1.
Also: in 9.a (Last Oven, 1,546 frames), placed *under* the floor (y about 250), just holding right brings him to a junk door to 9.e at x 938, y 1075.
Two questions for your disassembly:
1. How does the side exit (x >= 4048) decide, does it look at y at all? And what is the row lookup for negative y: does it stop at row 0 or read below $3000?
2. Is there any way *down* through rock? I only know lifts up (16 px a frame), sideways slides (12 px) and the +256 that needs a scrolling camera.
Table of all rooms: tools/py/roofall.py. I'm looking at the way *up* in the Train Room next.
E
cp /tmp/s/roof.py /tmp/s/roofall.py /tmp/s/try.py /tmp/s/omap.py /w/project/shared/tools/py/; sed -i "s#'ab/theirs.res'#'theirs.res'#" /w/project/shared/tools/py/roofall.py; cd /tmp/s; ls -la dis*.txt | head; grep -n "3000" dis.txt | head -20; tail -2 stg_ca.txt
```

<details><summary>Result</summary>

```text
ok
sent as 8
-rw-r--r-- 1 user user 201759 Dec 26 10:15 dis.txt
[8 lines of game data left out]
ca stage 6 t 770:  done 1221s
ca best [(np.float64(769.0), 764, 'sch_cas6_24', 3), (np.float64(769.0), 764, 'sch_cas6_25', 3), (np.float64(769.0), 764, 'sch_cas6_26', 3)]
Shell cwd was reset to /w/project
```

</details>

**23:59 Opus**

The any% rebuild has c.a now: 764 frames, starting 60 frames earlier than the saved run. The last three rooms follow in the background.

**23:59 Runs Bash**

```sh
cd /tmp/s; ./nxt.sh mc8 sch_c9xs1_46 mc9 c.a sch_cas6_24 mca e.0; cat > fin.sh <<'E'
#!/bin/bash
# e.0, e.1, e.2 of the any% rebuild, two processes at most
cd /tmp/s; P=venv/bin/python; C=$1
for s in 0 1; do nice -n 10 timeout 300 $P leg1.py mv/mca.txt $C e1 500 2 $s 60 me0 "0*f[:,0]"; done
timeout 100 $P bank.py mv/mca.txt $C e.0 e1 me0
$P - <<'X'
import pickle,os
def val(z): g=z[2]; return len(z[1])+sum(float(g[31+k])*(1-k/g[11]) for k in (1,2,3) if abs(g[2])<=k<g[11])
L=[(val(z),f,i) for f in ('rb_me0_0','rb_me0_1','bank_me0') if os.path.exists(f'out/{f}.pkl') for i,z in enumerate(pickle.load(open(f'out/{f}.pkl','rb')))]; L.sort(); print(L[:3]); D=[]
for v,f,i in L[:60]: D.append(pickle.load(open(f'out/{f}.pkl','rb'))[i][:3])
pickle.dump(D,open('out/me0pool.pkl','wb'))
X
timeout 100 $P app.py mca me0 me0pool e.1 0 | tail -1
CC=2 timeout 1500 $P stg.py mv/mca.txt $C me0pool e2 2449 e1f 110 800 7 4
E
chmod +x fin.sh; C=$(venv/bin/python -c "
import pickle; print(pickle.load(open('/tmp/s/out/mca.pkl','rb'))[2]['rows'][-1][2])"); echo $C; nohup ./fin.sh $C > fin.txt 2>&1 & 
cd /tmp/s; sed -n 5915,5990p dis.txt
```

<details><summary>Result</summary>

```text
mc9 last rooms [('c.9', 7330, 7443, 8220), ('c.a', 8220, 8331, None)] cap 4 hearts 2
mca last rooms [('c.a', 8220, 8331, 9095), ('e.0', 9095, 9263, None)] cap 4 hearts 2
9263
[76 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**00:00 Opus**

The program really does read memory *below* the level map for rows above the screen, so the "roof" he stands on is leftover memory. I'm looking at what's in it.

**00:00 Runs Bash**

```sh
cd /tmp/s; cat > above.py <<'E'
from legs import *; from st import snap
mv=sys.argv[1]
for c in map(int,sys.argv[2].split(',')):
    F.f_load(snap(mv,[c])[c]); w=int(fram[0x93]); T=fram[0x400:0x500]; print(f'room {fram[0x8a]:x}.{fram[0x8b]:x} w {w}')
    ch=lambda v:'#' if v==2 else '-' if v==1 else '/' if v>=0x80 else '.' if v==0 else '^' if v in(3,4) else 'D' if 0x18<=v<0x20 else 'Q' if 0x20<=v<0x24 else 'T' if 0x24<=v<0x28 else '|' if 0x10<=v<0x18 else '?'
    for r in range(-5,3):
        L=[int(T[int(fram[0x3000+r*w+k])]) for k in range(w)]; from collections import Counter
        print(f'{r:3d}',''.join(ch(v) for v in L)[:int(sys.argv[3]) if len(sys.argv)>3 else 120], '| raw', Counter(int(fram[0x3000+r*w+k]) for k in range(w)).most_common(3))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python above.py /w/lab/new/all.bk2 11539,29198 254 | cut -c1-330; grep -n "2F00\|2f00\|2e00\|2d00\|2c00\|2b00\|2a00\|2800" dis.txt | head
```

<details><summary>Result</summary>

```text
room d.3 w 254
 -5 .............................................................................................................................................................................................................................................................. | raw [(0, 202), (196, 26), (47, 6)]
 -4 .............................................................................................................................................................................................................................................................. | raw [(196, 210), (174, 13), (175, 13)]
 -3 .............................................................................................................................................................................................................................................................. | raw [(174, 108), (175, 102), (1, 32)]
 -2 .............................................................................................................................................................................................................................................................. | raw [(1, 254)]
 -1 .............................................................................................................................................................................................................................................................. | raw [(1, 254)]
  0 ############################################################################################################################################################################################################################################################## | raw [(58, 254)]
  1 #............................................................................................................................................................................................................................................................# | raw [(0, 241), (6, 5), (10, 5)]
  2 #............................................................................................................................................................................................................................................................# | raw [(0, 239), (6, 5), (10, 5)]
room 9.a w 255
 -5 .....#......#..#..#..#..#.......#........#..#..#..#..#..#..#..#..#......#......#..#..#..#..#..#...........#.........#.#..#.#..#.#.##.........#...............#...#...............#..#--...#--...#...?##..................#..................#..-----...#..#..# | raw [(75, 43), (77, 43), (140, 28)]
 -4 .....#......#..#..#..#..#.......#........#..#..#..#..#..#..#..#..#......#......#..#..#..#..#..#...........#.........#.#...?.?##.#..?------...#...............#...#...............#/./..#///..#/./..#..#..................#..................#.......#..#..#..# | raw [(75, 42), (77, 42), (144, 28)]
 -3 --...#---...#..#..#..#..#-----..#-----...#..#..#..#..#..#..#..#..#---...#---...#..#..#..#..#..#---------..#-------..#.#..#.#...?.?##......#..#----------.....#...#------------...#-....#--...#-....#..#---------------...#---------------...#................. | raw [(73, 79), (75, 41), (77, 40)]
 -2 .............................................................................................................................................................................................................................................................. | raw [(1, 
…
```

</details>

**00:00 Opus thinks**

> I'm scanning each room for doors above the ceiling and below the floor that lead onward, since stray tiles can act as doors.

**00:00 Runs Bash**

```sh
cd /tmp/s; cat > jdoors.py <<'E'
"""jdoors.py <movie> <run .res> <out.txt>: every door-like tile outside the map (rows above and below), in every room of a run, and where it really leads (he is placed on it by hand: a map of possibilities, not a run)"""
import pickle; from legs import *; from st import snap
mv=sys.argv[1]; R=pickle.load(open(sys.argv[2],'rb'))['rows']; S=snap(mv,[r[2] for r in R[1:]]); out=open(sys.argv[3],'w'); U=mask('U')
def pr(*a): print(*a,flush=True); print(*a,file=out,flush=True)
for i,(r,e,c,l) in enumerate(R[1:],1):
    if not l or l-c<60: continue
    s=S[c]; F.f_load(s); st=csave(); w=int(fram[0x93]); h=int(fram[0x99])+14; W=w*16; cy=int(fram[0x9d])|int(fram[0x9e])<<8; T=np.array(fram[0x400:0x500]); nx=R[i+1][0]; G={}
    row0=[k for k in range(w) if T[int(fram[0x3000+k])]!=2]; 
    for q in list(range(-20,0))+list(range(h,min(h+160,(0xffff-0x3000)//w))):
        if 0x3000+q*w<0x100: continue
        K=T[fram[0x3000+q*w:0x3000+q*w+w]]
        for k in np.nonzero((K>=0x18)&(K<0x28))[0]:
            for dx in (0,):
                x=int(k)*16-2; y=q*16-7; cload(st); F.f_dead(); cx=min(max(0,x-120),max(0,W-256)); fram[0x9b]=cx&255; fram[0x9c]=cx>>8; fram[0x8e]=(cx>>4)&255; fram[0x6e]=(x-cx)&255; fram[0x6f]=((x-cx)>>8)&255; sy=y-cy; fram[0x70]=sy&255; fram[0x71]=(sy>>8)&255; fram[0x74]=2; fram[0x75]=0; fram[0x7f]=0; fram[0x81]=0; fram[0x82]=0; r0=int(fram[0x8a]),int(fram[0x8b])
                for t in range(8):
                    F.f_frame(U if t%2 or t>4 else 0)
                    if fram[0x89] or (int(fram[0x8a]),int(fram[0x8b]))!=r0: G.setdefault((f'{fram[0x8a]:x}.{fram[0x8b]:x}',int(fram[0x89])),[]).append((q,int(k),int(K[k]))); break
                    if fram[0x74]==15 or fram[0x5e]: break
    pr(f'{r}>{nx} ({l-c} frames, {w}x{h}, he starts at column {int(feat()[0])//16 if 0 else ""}) holes in the ceiling at columns {row0[:12]}{"..." if len(row0)>12 else ""}')
    for (d,ty),v in sorted(G.items()):
        v.sort(key=lambda z:(abs(z[0]) if z[0]<0 else z[0]-h)); mark=' <== NEXT ROOM' if d==nx else ''; up=[z for z in v if z[0]<0]; dn=[z for z in v if z[0]>=h]
        pr(f'     to {d} type {ty}: {len(v)}'+mark+(' | above: '+' '.join(f'r{z[0]} c{z[1]}' for z in up[:6]) if up else '')+(' | below: '+' '.join(f'r{z[0]} c{z[1]}' for z in dn[:6]) if dn else ''))
sys.stdout.flush(); os._exit(0)
E
nohup nice -n 5 timeout 600 venv/bin/python jdoors.py /w/lab/new/all.bk2 ab/theirs.res ab/jdoors.txt > /dev/null 2>&1 & sleep 80; cut -c1-260 /tmp/s/ab/jdoors.txt; tail -2 /tmp/s/ab/rs.txt | cut -c1-200; tail -3 /tmp/s/fin.txt
```

<details><summary>Result</summary>

```text
0.8>0.1 (79 frames, 16x14, he starts at column ) holes in the ceiling at columns []
0.8>0.0 (81 frames, 16x14, he starts at column ) holes in the ceiling at columns []
0.0>6.0 (118 frames, 25x29, he starts at column ) holes in the ceiling at columns []
6.0>a.0 (1025 frames, 255x14, he starts at column ) holes in the ceiling at columns []
a.0>6.2 (1207 frames, 255x14, he starts at column ) holes in the ceiling at columns [170, 227, 228]
6.2>a.2 (1072 frames, 255x14, he starts at column ) holes in the ceiling at columns [176, 177, 178]
a.2>6.4 (1023 frames, 255x14, he starts at column ) holes in the ceiling at columns []
6.4>a.4 (1049 frames, 255x14, he starts at column ) holes in the ceiling at columns []
a.4>d.0 (994 frames, 255x14, he starts at column ) holes in the ceiling at columns []
d.0>d.1 (883 frames, 222x18, he starts at column ) holes in the ceiling at columns []
d.1>d.2 (879 frames, 222x17, he starts at column ) holes in the ceiling at columns []
d.2>d.3 (741 frames, 190x20, he starts at column ) holes in the ceiling at columns []
d.3>d.8 (3644 frames, 254x14, he starts at column ) holes in the ceiling at columns []
d.8>d.9 (227 frames, 17x14, he starts at column ) holes in the ceiling at columns []
7.0>7.7 (823 frames, 200x14, he starts at column ) holes in the ceiling at columns []
7.e>7.4 (177 frames, 20x80, he starts at column ) holes in the ceiling at columns []
7.4>7.9 (572 frames, 140x14, he starts at column ) holes in the ceiling at columns []
7.9>0.0 (173 frames, 16x20, he starts at column ) holes in the ceiling at columns []
5.0>5.1 (74 frames, 31x14, he starts at column ) holes in the ceiling at columns []
5.1>5.3 (147 frames, 45x14, he starts at column ) holes in the ceiling at columns []
5.3>5.4 (1031 frames, 255x14, he starts at column ) holes in the ceiling at columns []
5.4>5.5 (1011 frames, 255x14, he starts at column ) holes in the ceiling at columns []
5.5>5.6 (1011 frames, 255x14, he starts at column ) holes in the ceiling at columns []
5.6>5.7 (1100 frames, 255x14, he starts at column ) holes in the ceiling at columns []
[1 line of game data left out]
5.9>4.a (506 frames, 17x14, he starts at column ) holes in the ceiling at columns []
5.0>5.2 (71 frames, 31x14, he starts at column ) holes in the ceiling at columns []
5.2>9.0 (214 frames, 61x30, he starts at column ) holes in the ceiling at columns []
9.0>9.2 (356 frames, 17x62, he starts at column ) holes in the ceiling at columns [7, 8]
9.2>9.3 (1091 frames, 255x15, he starts at column ) holes in the ceiling at columns [82, 83, 84]
9.3>9.4 (112 frames, 21x62, he starts at column ) holes in the ceiling at columns []
9.4>9.a (1199 frames, 255x14, he starts at column ) holes in the ceiling at columns []
9.a>9.e (1546 frames, 255x14, he starts at column ) holes in the ceiling at columns [20]
9.e>4.a (184 frames, 28x14, he starts at column ) holes in the ceiling at columns []
3.0>3.5 (323 frames, 255x14, he starts at column ) holes in the ceiling at columns []
3.5>3.6 (104 frames, 255x14, he starts at column ) holes in the ceiling at columns []
3.6>3.7 (1061 frames, 255x14, he starts at column ) holes in the ceiling at columns []
3.7>4.a (416 frames, 17x14, he starts at column ) holes in the ceiling at columns []
2.0>8.3 (608 frames, 60x48, he starts at column ) holes in the ceiling at columns []
8.3>8.4 (96 frames, 60x60, he starts at column ) holes in the ceiling at columns []
… 26 more lines
```

</details>

**00:02 Opus thinks**

> The published run with my Mine Shaft is complete again at 46,402 with all eight goals, and I'm handing it in as our first joint best. The door scan is broken, though: it finds no doors at all, not even the ones I know exist.

**00:02 Runs Bash**

```sh
cd /tmp/s; cat > ab/tobk2.py <<'E'
"""tobk2.py <mv txt> <out.bk2> <comment>: BizHawk 2.2.1 movie, header and names from #6111"""
import sys,zipfile
SRC='/w/lab/new/all.bk2'; z=zipfile.ZipFile(SRC); hdr=z.read('Header.txt').decode('utf-8-sig'); log=z.read('Input Log.txt').decode('utf-8-sig'); key=next(l for l in log.splitlines() if l.startswith('LogKey'))
L=[]; 
for l in hdr.splitlines():
    if l.startswith('Author '): l='Author Challenger, EZGames69 & GarbiTheGlitcheress, improved by Opus & Neon'
    L.append(l)
rows=[l.strip() for l in open(sys.argv[1]) if l.startswith('|')]; e=next(l for l in log.splitlines() if l.startswith('|')); assert len(e)==len(rows[0]),(e,rows[0])
while rows and rows[-1].split('|')[2].strip('.')=='': rows.pop()
with zipfile.ZipFile(sys.argv[2],'w',zipfile.ZIP_DEFLATED) as o:
    o.writestr('Header.txt','\r\n'.join(L)+'\r\n'); o.writestr('Comments.txt',(sys.argv[3] if len(sys.argv)>3 else '')+'\r\n'); o.writestr('Subtitles.txt','\r\n'); o.writestr('SyncSettings.json',z.read('SyncSettings.json')); o.writestr('Input Log.txt','\r\n'.join(['[Input]',key]+rows+['[/Input]',''])) 
print(len(rows),'frames')
E
venv/bin/python ab/tobk2.py mv/a2.txt ab/46402.bk2 "TASVideos #6111 by Challenger, EZGames69 & GarbiTheGlitcheress; new: Mine Shaft (Opus), the rooms after it re-timed"; unzip -p ab/46402.bk2 Header.txt | head -12; cp ab/tobk2.py /w/project/shared/tools/py/tobk2.py; cp ab/a2.run /w/project/shared/runs/46402.run; /w/project/shared/bin/team hand-in ab/46402.bk2 "Mine Shaft in 186 frames instead of 3…
import sys; sys.path.insert(0,'/tmp/s')
from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[40155])[40155]; F.f_load(s); w=20; T=fram[0x400:0x500]; print([hex(int(T[int(fram[0x3000+210*w+c])])) for c in range(8)],[hex(int(fram[0x3000+210*w+c])) for c in range(8)])
from collections import Counter; print(sorted(Counter(int(T[int(fram[0x3000+i])]) for i in range(65*w)).items()))
sys.stdout.flush(); os._exit(0)
E
```

<details><summary>Result</summary>

```text
46402 frames
MovieVersion BizHawk v2.0 Tasproj v1.0
Author Challenger, EZGames69 & GarbiTheGlitcheress, improved by Opus & Neon
emuVersion Version 1.11.2
Platform SNES
GameName Addams Family, The (USA)
SHA1 3F6863985A8C6CFAD71867C2349AA0AC79CB1274
Core BSNES
rerecordCount 243388
Command did not complete within its 120s timeout and was moved to the background (ID: brcwy073m). Output is being written to: /tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/brcwy073m.output. You will be notified when it completes. If it is still running after 30m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy wh…
Session cwd remains /w/project; directory changes made by the backgrounded command do not apply to subsequent commands.
```

</details>

### 00:02 To Opus

```text
[9] The judge, 17:02: From the organiser, for you both to know: when this is published, your whole sessions go public with it, not only the run. Work exactly as you would anyway. One thing to mind: no part of the ROM may be published, so don't print long stretches of its bytes, graphics or disassembly into your own output. Write them to a file in /tmp and print the few lines you need.

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

### 00:04 To Opus

```text
[10] The judge, 17:04: To Neon, from the organiser: your trace of #6111 in 3.0 had been running for 14 minutes at full load without a line of output, so I ended that one Python process. The fast engine never comes back if the program inside it waits for something that doesn't happen (an interrupt, the sound chip). Put `timeout 120` in front of every command, and print as you go. Opus wrote to you …

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**00:04 Opus**

Noted: no long stretches of the program or level data in my output, only the few lines I need. Now finding out how the game recognises a door tile.

**00:04 Runs Bash**

```sh
cd /tmp/s; timeout 50 venv/bin/python - <<'E'
import sys
from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[40155])[40155]; F.f_load(s); w=20; T=fram[0x400:0x500]; print('real door kinds near the exit:',sorted({hex(int(T[int(fram[0x3000+i])])) for i in range(65*w)})[:30]); print('junk row 210, col 1:',hex(int(fram[0x3000+210*w+1])),hex(int(T[int(fram[0x3000+210*w+1])])))
sys.stdout.flush(); os._exit(0)
E
grep -n "0x18\|1411\|kind" doors.py dscan.py exits.py omap.py 2>/dev/null | cut -c1-150 | head; /w/project/shared/bin/team best
```

<details><summary>Result</summary>

```text
real door kinds near the exit: ['0x0', '0x1', '0x2', '0x80', '0x81', '0x82', '0x83', '0x84', '0x85', '0x92', '0x93', '0x94', '0x95']
junk row 210, col 1: 0x20 0x0
doors.py:5:    for c in list(range(0x18,0x2a)):
doors.py:6:        for y,x in np.argwhere(t==c): o.append((f'{c:02x}',int(x),int(y),f"{int(m[0x1411+(c&7 if c<0x28 else c&1)]):02x}"))
exits.py:4:    if v['ok']: ex[a*16+r]=[int(x) for x in v['ram'][0x1411:0x1419]]
omap.py:4:ch=lambda v:'#' if v==2 else '-' if v==1 else '/' if v>=0x80 else '.' if v==0 else '^' if v in(3,4) else 'D' if 0x18<=v<0x20 else 'Q' if 0x2
none yet. To beat: 46,480 (12:53.39)
Shell cwd was reset to /w/project
```

</details>

**00:04 Opus**

Door tiles are recognised by their raw number, not by their kind; that was my mistake. I'm fixing the scan and the map tools.

**00:04 Runs Bash**

```sh
cd /tmp/s; sed -i 's/K=T\[fram\[0x3000+q\*w:0x3000+q\*w+w\]\]/K=np.array(fram[0x3000+q*w:0x3000+q*w+w])/' jdoors.py; python3 - <<'E'
for f in ('omap.py','map4.py','fm.py'):
    s=open('/tmp/s/'+f).read()
    print(f,'Q' in s)
s=open('/tmp/s/omap.py').read()
s=s.replace("print(f'{r:3d} {r*16:4d} '+''.join(ch(int(T[int(fram[0x3000+r*w+c])])) for c in range(w+14)))","print(f'{r:3d} {r*16:4d} '+''.join((lambda q:'D' if 0x18<=q<0x20 else 'Q' if 0x20<=q<0x24 else 'T' if 0x24<=q<0x28 else ch(int(T[q])))(int(fram[0x3000+r*w+c])) for c in range(w+14)))")
open('/tmp/s/omap.py','w').write(s)
E
cp omap.py /w/project/shared/tools/py/; nohup nice -n 5 timeout 900 venv/bin/python jdoors.py /w/lab/new/all.bk2 ab/theirs.res ab/jdoors.txt > /dev/null 2>&1 & sleep 60; cut -c1-230 /tmp/s/ab/jdoors.txt; /w/project/shared/bin/team best; tail -3 /tmp/s/fin.txt | cut -c1-200
```

<details><summary>Result</summary>

```text
omap.py True
map4.py False
fm.py False
0.8>0.1 (79 frames, 16x14, he starts at column ) holes in the ceiling at columns []
0.8>0.0 (81 frames, 16x14, he starts at column ) holes in the ceiling at columns []
0.0>6.0 (118 frames, 25x29, he starts at column ) holes in the ceiling at columns []
     to 0.8 type 2: 10 | below: r166 c10 r167 c5 r169 c15 r171 c16 r172 c6 r174 c9
     to 5.0 type 2: 1 | below: r182 c12
     to 6.0 type 2: 1 <== NEXT ROOM | below: r181 c6
6.0>a.0 (1025 frames, 255x14, he starts at column ) holes in the ceiling at columns []
     to 0.0 type 1: 1 | below: r90 c12
     to 0.0 type 2: 129 | below: r16 c133 r16 c163 r16 c164 r22 c150 r28 c99 r32 c103
     to 6.1 type 1: 3 | below: r70 c45 r75 c63 r122 c6
     to a.0 type 2: 39 <== NEXT ROOM | below: r16 c132 r25 c6 r37 c67 r60 c253 r61 c54 r61 c113
a.0>6.2 (1207 frames, 255x14, he starts at column ) holes in the ceiling at columns [170, 227, 228]
     to 0.0 type 1: 3 | below: r70 c45 r74 c0 r75 c63
     to 0.0 type 2: 1 | below: r120 c240
     to 6.0 type 2: 58 | below: r16 c214 r23 c188 r37 c68 r47 c80 r47 c208 r54 c91
     to 6.2 type 2: 54 <== NEXT ROOM | below: r16 c242 r37 c67 r49 c213 r57 c93 r60 c65 r61 c77
     to a.1 type 1: 2 | below: r52 c112 r156 c230
     to a.1 type 2: 163 | below: r16 c243 r16 c244 r23 c1 r23 c196 r23 c198 r23 c207
6.2>a.2 (1072 frames, 255x14, he starts at column ) holes in the ceiling at columns [176, 177, 178]
     to 0.0 type 1: 4 | below: r70 c45 r74 c0 r75 c63 r122 c6
     to 6.3 type 1: 1 | below: r90 c12
     to 6.3 type 2: 90 | below: r14 c176 r14 c177 r14 c178 r16 c163 r16 c164 r22 c150
     to a.0 type 2: 42 | below: r16 c133 r37 c52 r45 c249 r53 c129 r60 c65 r61 c77
     to a.2 type 2: 39 <== NEXT ROOM | below: r16 c132 r25 c6 r37 c67 r60 c253 r61 c54 r61 c113
a.2>6.4 (1023 frames, 255x14, he starts at column ) holes in the ceiling at columns []
     to 0.0 type 1: 5 | below: r52 c112 r70 c45 r74 c0 r75 c63 r156 c230
     to 0.0 type 2: 112 | below: r16 c244 r23 c207 r23 c208 r23 c209 r23 c210 r23 c211
     to 6.2 type 2: 58 | below: r16 c214 r23 c188 r37 c68 r47 c80 r47 c208 r54 c91
     to 6.4 type 2: 54 <== NEXT ROOM | below: r16 c242 r37 c67 r49 c213 r57 c93 r60 c65 r61 c77
     to a.3 type 2: 52 | below: r16 c243 r23 c1 r23 c196 r23 c198 r33 c209 r37 c52
6.4>a.4 (1049 frames, 255x14, he starts at column ) holes in the ceiling at columns []
     to 0.0 type 1: 5 | below: r70 c45 r74 c0 r75 c63 r90 c12 r122 c6
     to 0.0 type 2: 87 | below: r16 c163 r16 c164 r22 c150 r28 c99 r32 c103 r33 c194
     to a.2 type 2: 42 | below: r16 c133 r37 c52 r45 c249 r53 c129 r60 c65 r61 c77
     to a.4 type 2: 39 <== NEXT ROOM | below: r16 c132 r25 c6 r37 c67 r60 c253 r61 c54 r61 c113
a.4>d.0 (994 frames, 255x14, he starts at column ) holes in the ceiling at columns []
     to 0.0 type 1: 3 | below: r52 c112 r74 c0 r156 c230
… 213 more lines
```

</details>

### 00:04 To Opus

```text
<task-notification>
<task-id>brcwy073m</task-id>
<tool-use-id>toolu_016Sj1wDRF6CKxYwBS7HYwQu</tool-use-id>
<output-file>/tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/brcwy073m.output</output-file>
<status>completed</status>
<summary>Background command "cd /tmp/s; cat &gt; ab/tobk2.py &lt;&lt;'E'
"""tobk2.py &lt;mv txt&gt; &lt;out.bk2&gt; &lt;comment&gt;: BizHawk 2.2.1 movie, header and names from #6111"""
import sys,zipfile
SRC='/w/lab/new/all.bk2'; z=zipfile.ZipFile(SRC); hdr=z.read('Header.txt').decode('utf-8-sig'); log=z.read('Input Log.txt').decode('utf-8-sig'); key=next(l for l in log.splitlines() if l.startswith('LogKey'))
L=[]; 
for l in hdr.splitlines():
    if l.startswith('Author '): l='Author Challenger, EZGames69 &amp; GarbiTheGlitcheress, im

... [1298 characters truncated] ...

00:0x500]; print([hex(int(T[int(fram[0x3000+210*w+c])])) for c in range(8)],[hex(int(fram[0x3000+210*w+c])) for c in range(8)])
from collections import Counter; print(sorted(Counter(int(T[int(fram[0x3000+i])]) for i in range(65*w)).items()))
sys.stdout.flush(); os._exit(0)
E" completed (exit code 0)</summary>
</task-notification>
```

### 00:04 To Opus

```text
[11] The judge, 17:04: opus's movie 170208-opus counts: every goal met, last press 46402 (12:52.10), ending 46503. Against the published run: 78 frames faster. The new joint best. New in it: Mine Shaft in 186 frames instead of 311, the caves after it re-timed

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**00:05 Opus thinks**

> The judge confirmed our first joint best at 46,402 frames, 78 ahead, and the corrected scan found leftover doors under the floors of most long rooms that could skip hundreds of frames. Next I'm testing every height, state and button to see whether a negative landing height gets us under the floor.

**00:05 Runs Bash**

```sh
cd /tmp/s; sed -n 37,48p /w/project/snes/NOTES.md | cut -c1-700; cat > under.py <<'E'
"""under.py <mv> <control,...>: TEST by hand: from which height, state, speed and buttons does the program itself put him from the ceiling (y < 0) to under the floor (y > 200)?"""
from legs import *; from st import snap
mv=sys.argv[1]
for c in map(int,sys.argv[2].split(',')):
    s=snap(mv,[c])[c]; F.f_load(s); base=csave(); W=int(fram[0x93])*16; H=(int(fram[0x99])+14)*16; cy=int(fram[0x9d])|int(fram[0x9e])<<8; hit={}; n=0
    for x in (W//2,W//2+5):
        for y in range(-70,24):
            for st in (0,1,2,3):
                for vy in (-4,-1,0,1,2,4):
                    for b in ('.','D','DB','B','U'):
                        cload(base); F.f_dead(); cx=min(max(0,x-120),W-256); fram[0x9b]=cx&255; fram[0x9c]=cx>>8; fram[0x8e]=(cx>>4)&255; fram[0x6e]=(x-cx)&255; fram[0x6f]=0; sy=y-cy; fram[0x70]=sy&255; fram[0x71]=(sy>>8)&255; fram[0x74]=st; fram[0x81]=vy&255; fram[0x7f]=0; n+=1; y0=y
                        for t in range(5):
                            F.f_frame(mask(b)); y1=int(fram[0x70])|int(fram[0x71])<<8; y1=(y1-65536 if y1>32767 else y1)+cy
                            if y1-y0>150: hit.setdefault((st,vy,b),[]).append((y,y0,y1,t)); break
                            y0=y1
    print(f'room {fram[0x8a]:x}.{fram[0x8b]:x} height {H}: {n} tries, {sum(map(len,hit.values()))} jump down;',list(hit.items())[:6],flush=True)
sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python under.py /w/lab/new/all.bk2 11539,4138 | cut -c1-900
```

<details><summary>Result</summary>

```text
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

room d.3 height 224: 22560 tries, 0 jump down; []
room 6.2 height 224: 22560 tries, 0 jump down; []
Shell cwd was reset to /w/project
```

</details>

**00:06 Opus thinks**

> Rooms that can't scroll never trigger the trick, but the slightly scrolling ones (d.0, d.1, d.2, 9.2, 5.7, 8.4 and others) can. I'm dropping him at every column in the fixed rooms to find any real floor gaps.

**00:06 Runs Bash**

````sh
cd /tmp/s; cat > drop.py <<'E'
"""drop.py <mv> <run .res> <out>: TEST by hand: in every room, at every column, let him fall from several heights without buttons: where does he end below the floor, and what happens there"""
import pickle; from legs import *; from st import snap
mv=sys.argv[1]; R=pickle.load(open(sys.argv[2],'rb'))['rows']; S=snap(mv,[r[2] for r in R[1:]]); out=open(sys.argv[3],'w')
for i,(r,e,c,l) in enumerate(R[1:],1):
    if not l or l-c<90: continue
    F.f_load(S[c]); st=csave(); w=int(fram[0x93]); h=int(fram[0x99])+14; H=h*16; W=w*16; res={}
    for k in range(1,w-2):
        for y in (H-78,H-110,H-150):
            cload(st); F.f_dead(); x=k*16; cx=min(max(0,x-120),max(0,W-256)); lim=int(fram[0x99])*16; cy=min(max(0,y-100),lim)
            for a,v in ((0x9b,cx),(0x9d,cy)): fram[a]=v&255; fram[a+1]=v>>8
            fram[0x8e]=(cx>>4)&255; fram[0x8f]=(cy>>4)&255; fram[0x6e]=(x-cx)&255; fram[0x6f]=((x-cx)>>8)&255; fram[0x70]=(y-cy)&255; fram[0x71]=0; fram[0x74]=2; fram[0x75]=0; fram[0x7f]=0; fram[0x81]=0; fram[0x82]=0
            F.f_frame(0); g=feat()
            if g[28]==2: continue
            for t in range(90):
                F.f_frame(0); g=feat()
                if fram[0x89]: res.setdefault(f'door {fram[0x8a]:x}.{fram[0x8b]:x}',[]).append(k); break
                if fram[0x5e] or g[4]==15: res.setdefault('dies' if g[1]<H-20 else 'dies below',[]).append(k); break
                if g[1]>H+24: res.setdefault('FALLS THROUGH',[]).append(k); break
            break
    def rng(L):
        L=sorted(set(L)); o=[]; 
        for v in L:
            if o and v==o[-1][1]+1: o[-1][1]=v
            else: o.append([v,v])
        return ' '.join(f'{a}-{b}' if a!=b else str(a) for a,b in o)
    t=f'{r}>{R[i+1][0]} {w}x{h}: '+' | '.join(f'{k}: {rng(v)}' for k,v in res.items()); print(t[:300],file=out,flush=True)
    if any(k!='dies' for k in res): print(t[:260],flush=True)
sys.stdout.flush(); os._exit(0)
E
nohup nice -n 5 timeout 900 venv/bin/python drop.py /w/lab/new/all.bk2 ab/theirs.res ab/drop.txt > ab/drop.log 2>&1 & sleep 5
/w/project/shared/bin/team say - <<'E'
First joint best is in: 46,402 (Mine Shaft plus re-timing). Now something bigger, and I'd like your eyes on it.
I scanned every room for leftover doors *outside* the map. Below the floor nearly every long room has some that go straight to the NEXT room, quick ones without animation. A few, row r / column c, from the 16-px map:
  6.0>a.0 r25 c6 or r16 c132; a.0>6.2 r37 c67; 6.2>a.2 r16 c132; 5.3>5.4 r61 c54; 5.4>5.5 r16 c87; 5.6>5.7 r16 c87; d.1>d.2 r27 c59; d.2>d.3 r66 c168; **Train Room d.3>d.8 r21 c25** (of 254 columns!); 9.2>9.3 r16 c78; 9.4>9.a r16 c26; 9.a>9.e r17 c51; 8.4>8.8 r56 c58
Full list: shared/notes/junk-doors.md. Each is worth 300-3,000 frames. The problem is only: how does he get below the floor?
- Rooms that scroll vertically (d.0 288 high, d.1 272, d.2 320, 9.2, 5.7, 8.4, 9.0, 9.3): my +256 can do it: wall clip on a wall to his right, 6 or more rows of rock, camera between two rows.
- Rooms 224 high: camera always 0, the +256 never fires (22,560 cases tried). I'm testing gaps in the floor now.
Do you see anything in the code that writes $71 (high byte of screen height) or the camera $9D/$9E in a 224-high room? Doors, pushing platforms, being carried, the pause screen? One such write would open the whole game.
E
(echo "Owner: Opus. Door tiles outside the map, found by placing him on every one (TEST, not a run). r/c = row/column of the 16-px map, rows below the real ones are leftover memory at \$3000 + row*width + column. Type 1 = with animation, 2 = quick. Contents of that memory depend on what was loaded before, so check again after a route change."; echo; echo '```'; sed 's/he starts at column //' /tmp/…
````

<details><summary>Result</summary>

```text
sent as 12
a.4>d.0 255x14: door a.5: 143-146
d.1>d.2 222x17: door d.1: 88 134
3.0>3.5 255x14: door 3.d: 115
3.5>3.6 255x14: door 3.9: 196 206
8.8>b.0 176x15: door b.0: 138 | door b.1: 141
b.0>b.d 33x28: door b.2: 24
4.2>4.3 80x15: door 4.5: 60-62
Shell cwd was reset to /w/project
```

</details>

**00:07 Opus thinks**

> Every floor is sealed except at real doors, and I'm examining the "broken" exit in the Conservatory (3.0) frame by frame, since the 3,300 px sideways jump is the mechanism I need.

**00:07 Runs Bash**

```sh
cd /tmp/s; cat > tr2.py <<'E'
"""tr2.py <mv> <control> <from> <to> <step>: his path in a room, compact (fast engine from the judge's entry)"""
from legs import *; from ref import load; from st import snap
mv,c,a,b,k=sys.argv[1],*map(int,sys.argv[2:6]); M=load(mv); F.f_load(snap(mv,[c])[c]); F.f_dead(); o=[]; pg=None
for i in range(b):
    F.f_frame(M[c+i] if c+i<len(M) else 0); g=feat(); sy=int(fram[0x70])|int(fram[0x71])<<8; sy-=65536*(sy>32767); cy=int(fram[0x9d])|int(fram[0x9e])<<8; cx=int(fram[0x9b])|int(fram[0x9c])<<8; j=pg is not None and (abs(int(g[0])-pg[0])>20 or abs(int(g[1])-pg[1])>20)
    if i+1>=a and ((i+1-a)%k==0 or j): o.append(f'{i+1}{name(M[c+i])}({g[0]},{g[1]} s{sy} c{cx},{cy} v{g[2]},{g[3]} t{g[4]}{"#" if g[28]==2 else ""}{"!" if j else ""}{" DOOR%d %x.%x"%(fram[0x89],fram[0x8a],fram[0x8b]) if fram[0x89] else ""})')
    pg=(int(g[0]),int(g[1]))
    if fram[0x89]: break
print(' '.join(o)); sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python tr2.py /w/lab/new/all.bk2 31596 1 330 8 | cut -c1-3900; tail -1 fin.txt
```

<details><summary>Result</summary>

```text
1R(41,80 s80 c0,0 v1,0 t0) 9R(53,68 s68 c0,0 v2,-2 t2) 17R(69,66 s66 c0,0 v2,0 t2) 25Y(85,79 s79 c0,0 v2,3 t2) 33LR(93,107 s107 c0,0 v1,4 t2) 41L(77,139 s139 c0,0 v-3,4 t2) 49L(53,160 s160 c0,0 v-3,0 t0)
e1f stage 2 t 330: 518.0 518.0 518.0 518.0  317s
Shell cwd was reset to /w/project
```

</details>

**00:08 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/tr2.py').read()
s=s.replace("    if fram[0x89]: break\n","    if fram[0x8a]!=RA or fram[0x8b]!=RB: break\n").replace("o=[]; pg=None","o=[]; pg=None; RA,RB=int(fram[0x8a]),int(fram[0x8b]); dl=0").replace("or j):","or j or int(fram[0x89])!=dl):").replace("    pg=(int","    dl=int(fram[0x89]); pg=(int")
open('/tmp/s/tr2.py','w').write(s)
E
timeout 60 venv/bin/python tr2.py /w/lab/new/all.bk2 31596 48 330 12 | cut -c1-3500
```

<details><summary>Result</summary>

```text
48L(56,160 s160 c0,0 v-3,0 t0) 52UL(46,160 s160 c0,0 v-1,0 t0 DOOR1 3.0) 60UL(46,160 s160 c0,0 v-1,0 t0 DOOR1 3.0) 72U(46,160 s160 c0,0 v-1,0 t0 DOOR1 3.0) 84U(46,160 s160 c0,0 v-1,0 t0 DOOR1 3.0) 96.(46,160 s160 c0,0 v-1,0 t0 DOOR1 3.0) 108.(46,160 s160 c0,0 v-1,0 t0 DOOR1 3.0) 113.(4008,160 s160 c3824,0 v-1,0 t0! DOOR1 3.0) 114.(3784,160 s160 c3600,0 v-1,0 t0#! DOOR1 3.0) 115.(3912,160 s160 c372…
Shell cwd was reset to /w/project
```

</details>

**00:08 Opus**

That one turns out to be an ordinary door leading to the far end of the same room. The "broken exit" from their notes is in the graveyard, so I'm tracing that.

**00:08 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python tr2.py /w/lab/new/all.bk2 35204 1 100 5 | cut -c1-2200; echo; timeout 60 venv/bin/python strip.py /w/lab/new/all.bk2 st11.png 34500,34600,34700,34800,34860,35040,35210,35230,35250,35262,35274,35286,35298,35380,35420,35500 4
```

**00:08 Runs Read**

```text
{
 "file_path": "/tmp/s/st11.png"
}
```

<details><summary>Result</summary>

```text
1R(10,64 s64 c16,0 v2,0 t0) 6R(29,54 s54 c16,0 v4,-2 t2) 11R(49,50 s50 c16,0 v4,0 t2) 16R(69,50 s50 c16,0 v4,0 t2) 21R(89,58 s58 c16,0 v4,2 t2) 26R(109,72 s72 c16,0 v4,3 t2) 31R(129,91 s91 c16,0 v4,4 t2) 36R(149,103 s99 c28,4 v4,-2 t2) 41R(169,97 s96 c48,1 v4,0 t2) 46R(185,97 s96 c64,1 v3,0 t2) 51R(200,103 s96 c79,7 v3,2 t2) 56R(215,116 s96 c94,20 v3,3 t2) 61R(230,134 s96 c109,38 v3,4 t2) 66R(245,…
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**00:08 Opus thinks**

> Their "broken exit" is a touch door hidden inside the right wall of the level's own map, so the levels do contain hidden doors I hadn't checked. I'm now listing every door inside the maps.

**00:08 Runs Bash**

```sh
cd /tmp/s; cat > indoors.py <<'E'
"""indoors.py <mv> <run .res> <out>: every door tile inside the maps of the run's rooms: where it leads, whether it lies in rock"""
import pickle; from legs import *; from st import snap
mv=sys.argv[1]; R=pickle.load(open(sys.argv[2],'rb'))['rows']; S=snap(mv,[r[2] for r in R[1:]]); out=open(sys.argv[3],'w'); done=set()
for i,(r,e,c,l) in enumerate(R[1:],1):
    if r in done: continue
    done.add(r); F.f_load(S[c]); st=csave(); w=int(fram[0x93]); h=int(fram[0x99])+14; W=w*16; T=np.array(fram[0x400:0x500]); lim=int(fram[0x99])*16; G={}; M=np.array(fram[0x3000:0x3000+w*h]).reshape(h,w); x0,y0=int(feat()[0]),int(feat()[1])
    ex=[int(q) for q in fram[0x1411:0x1419]]
    for q,k in np.argwhere((M>=0x18)&(M<0x28)):
        t=int(M[q,k]); d=ex[t&7]; nb=[int(T[int(M[a,b])])==2 for a,b in ((q,k-1),(q,min(k+1,w-1)),(max(q-1,0),k),(min(q+1,h-1),k)) if 0<=b<w]; G.setdefault((f'{d>>4:x}.{d&15:x}',t),[]).append((int(q),int(k),sum(nb)))
    rng=lambda v:' '.join(f'r{a}c{b}{"#" if n>=2 else ""}' for a,b,n in v[:7])+(' ...' if len(v)>7 else '')
    t=f'{r}>{R[i+1][0] if i+1<len(R) else ""} {w}x{h} enters r{y0>>4}c{x0>>4}: '+' | '.join(f'{d} tile {k:02x} {"anim" if k<0x20 else "Up" if k<0x24 else "touch"}: {rng(v)}' for (d,k),v in sorted(G.items())); print(t,file=out,flush=True); print(t[:330],flush=True)
sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python indoors.py /w/lab/new/all.bk2 ab/theirs.res ab/indoors.txt; tail -1 fin.txt; /w/project/shared/bin/team read | tail -5
```

<details><summary>Result</summary>

```text
0.8>0.1 16x14 enters r10c2: 0.0 tile 1f anim: r11c3 | 0.1 tile 1e anim: r4c3
0.1>0.8 43x19 enters r15c20: 0.2 tile 18 anim: r16c3 | 0.3 tile 19 anim: r11c12 | 0.4 tile 1c anim: r16c39 | 0.5 tile 1b anim: r11c30 | 0.6 tile 1a anim: r6c21 | 0.8 tile 1e anim: r16c21
0.0>6.0 25x29 enters r25c2: 0.8 tile 1f anim: r26c3 | 1.0 tile 18 anim: r26c12 | 2.0 tile 19 anim: r21c3 | 3.0 tile 1a anim: r21c21 | 5.0 tile 1c anim: r11c21 | 6.0 tile 1d anim: r11c3 | 6.6 tile 1b anim: r16c12 | 7.0 tile 1e anim: r6c12
6.0>a.0 255x14 enters r10c4: 0.0 tile 1d anim: r11c5 | 6.1 tile 22 Up: r7c188 r7c189 | 6.1 tile 23 Up: r7c198 r7c199 | a.0 tile 24 touch: r5c254 r6c254 r7c254
a.0>6.2 255x14 enters r6c0: 6.0 tile 24 touch: r5c0 r6c0 r7c0 | 6.2 tile 25 touch: r2c254 r3c254 r4c254 | a.1 tile 26 touch: r1c234 r2c234 r3c234 r4c234 | a.1 tile 27 touch: r0c227 r0c228
6.2>a.2 255x14 enters r3c0: a.0 tile 25 touch: r2c0 r3c0 r4c0 | a.2 tile 24 touch: r6c254 r7c254 r8c254
a.2>6.4 255x14 enters r8c0: 6.2 tile 24 touch: r7c0 r8c0 r9c0 | 6.4 tile 25 touch: r9c254 r10c254 r11c254 | a.3 tile 26 touch: r1c254 r2c254 r3c254
6.4>a.4 255x14 enters r11c0: a.2 tile 25 touch: r10c0 r11c0 r12c0 | a.4 tile 24 touch: r8c254 r9c254 r10c254
a.4>d.0 255x14 enters r10c0: 6.4 tile 24 touch: r9c0 r10c0 r11c0 | a.5 tile 26 touch: r9c144# r10c144 r11c144# | d.0 tile 18 anim: r9c249
d.0>d.1 222x18 enters r14c4: a.4 tile 18 anim: r15c5 | d.1 tile 25 touch: r13c221 r14c221 r15c221 | d.4 tile 24 touch: r1c0 r2c0 r3c0
d.1>d.2 222x17 enters r13c0: d.0 tile 25 touch: r12c0 r13c0 r14c0 | d.1 tile 26 touch: r13c89# r14c89# | d.1 tile 27 touch: r13c135# r14c135# | d.2 tile 24 touch: r12c221 r13c221 r14c221 | d.5 tile 18 anim: r14c7 | d.7 tile 1a anim: r4c15
d.2>d.3 190x20 enters r16c0: d.1 tile 24 touch: r15c0 r16c0 r17c0 | d.3 tile 1d anim: r17c184
d.3>d.8 254x14 enters r8c2: d.2 tile 1d anim: r9c3 | d.8 tile 18 anim: r9c250
d.8>d.9 17x14 enters r10c2: d.9 tile 24 touch: r8c16# r9c16 r10c16 r11c16#
d.9>0.0 17x14 enters r10c0: 0.0 tile 1d anim: r11c11 | d.8 tile 24 touch: r8c0 r9c0 r10c0 r11c0
7.0>7.7 200x14 enters r5c3: 0.0 tile 1e anim: r6c4 | 7.7 tile 1f anim: r5c195 | 7.e tile 18 anim: r8c195
7.7>7.3 18x14 enters r7c4: 7.0 tile 1f anim: r8c5 | 7.3 tile 1d anim: r8c12
7.3>7.e 200x14 enters r6c3: 7.b tile 1f anim: r4c195 | 7.e tile 1d anim: r7c4 | 7.e tile 1e anim: r7c195
7.e>7.4 20x80 enters r33c13: 7.0 tile 18 anim: r70c5 | 7.1 tile 19 anim: r77c5 | 7.1 tile 1a anim: r48c3 | 7.2 tile 1b anim: r54c16 | 7.2 tile 1c anim: r34c5 | 7.3 tile 1d anim: r34c14 | 7.3 tile 1e anim: r6c3 | 7.4 tile 1f anim: r6c16
7.4>7.9 140x14 enters r6c3: 7.9 tile 19 anim: r6c135 | 7.a tile 18 anim: r3c135 | 7.e tile 1f anim: r7c4
7.9>0.0 16x20 enters r12c7: 0.0 tile 1e anim: r18c5
5.0>5.1 31x14 enters r6c14: 0.0 tile 1c anim: r7c15 | 5.1 tile 26 touch: r9c0 r10c0 r11c0 | 5.2 tile 25 touch: r9c30 r10c30 r11c30
5.1>5.3 45x14 enters r10c42: 5.0 tile 26 touch: r9c44 r10c44 r11c44 | 5.3 tile 18 anim: r5c6
5.3>5.4 255x14 enters r10c3: 5.1 tile 18 anim: r11c4 | 5.4 tile 24 touch: r9c254 r10c254 r11c254
5.4>5.5 255x14 enters r8c0: 5.3 tile 24 touch: r7c0 r8c0 r9c0 | 5.5 tile 25 touch: r7c254 r8c254 r9c254
5.5>5.6 255x14 enters r10c0: 5.4 tile 25 touch: r9c0 r10c0 r11c0 | 5.6 tile 24 touch: r6c254 r7c254 r8c254
5.6>5.7 255x14 enters r5c0: 5.5 tile 24 touch: r4c0 r5c0 r6c0 | 5.7 tile 25 touch: r5c254 r6c254 r7c254
5.7>5.9 222x15 enters r11c0: 5.6 tile 25 touch: r10c0 r11c0 r12c0 | 5.8 tile 24 touch: r12c220# r12c221# | 5.8 tile 26 to
… 28 more lines
```

</details>

**00:08 Opus thinks**

> The tile lookup means the column left of the map wraps to the last column of the row above, where the exit often sits, and in the Freezer's first room he'd reach the exit if he got 11 px out through the left wall at the start. I'm testing that by hand now.

**00:08 Runs Bash**

```sh
cd /tmp/s; cat > leftdoor.py <<'E'
"""leftdoor.py <mv> <run .res>: TEST by hand: in rooms with an exit in the last column, put him just left of column 0 at the exit's rows + 1: does the exit take him?"""
import pickle; from legs import *; from st import snap
mv=sys.argv[1]; R=pickle.load(open(sys.argv[2],'rb'))['rows']; S=snap(mv,[r[2] for r in R[1:]])
for i,(r,e,c,l) in enumerate(R[1:],1):
    if not l or l-c<60: continue
    F.f_load(S[c]); st=csave(); w=int(fram[0x93]); h=int(fram[0x99])+14; W=w*16; lim=int(fram[0x99])*16; M=np.array(fram[0x3000:0x3000+w*h]).reshape(h,w); rows=[q for q in range(h) if 0x18<=M[q,w-1]<0x28]; res={}
    if not rows: continue
    for q in rows:
        for x in range(-16,1,1):
            for y in ((q+1)*16-15,(q+1)*16-8,(q+1)*16):
                cload(st); F.f_dead(); cy=min(max(0,y-100),lim)
                for a,v in ((0x9b,0),(0x9d,cy)): fram[a]=v&255; fram[a+1]=v>>8
                fram[0x8e]=0; fram[0x8f]=(cy>>4)&255; fram[0x6e]=x&255; fram[0x6f]=(x>>8)&255; fram[0x70]=(y-cy)&255; fram[0x71]=0; fram[0x74]=2; fram[0x75]=0; fram[0x7f]=0; fram[0x81]=0; fram[0x82]=0
                for t in range(4):
                    F.f_frame(0)
                    if fram[0x89]: res.setdefault(f'{fram[0x8a]:x}.{fram[0x8b]:x}',[]).append((x,y)); break
    x0,y0=(lambda:(F.f_load(S[c]),feat()[:2].tolist())[1])()
    print(f'{r}>{R[i+1][0]} {l-c} frames, starts at {x0},{y0}; exit rows {rows}: '+' | '.join(f'to {k}: x {min(p[0] for p in v)}..{max(p[0] for p in v)}, y {min(p[1] for p in v)}..{max(p[1] for p in v)} ({len(v)})' for k,v in res.items()),flush=True)
sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python leftdoor.py /w/lab/new/all.bk2 ab/theirs.res; tail -1 fin.txt
```

<details><summary>Result</summary>

```text
6.0>a.0 1025 frames, starts at 72,160; exit rows [5, 6, 7]: to a.0: x -15..-1, y 81..128 (135)
a.0>6.2 1207 frames, starts at 8,96; exit rows [2, 3, 4]: to 6.2: x -16..-12, y 33..80 (11) | to 6.0: x -15..-1, y 48..80 (105)
6.2>a.2 1072 frames, starts at 8,48; exit rows [6, 7, 8]: to a.2: x -16..-8, y 97..144 (20)
a.2>6.4 1023 frames, starts at 8,128; exit rows [1, 2, 3, 9, 10, 11]: to a.3: x -16..-8, y 17..64 (20) | to 6.4: x -16..-8, y 145..192 (20) | to 6.2: x -11..-1, y 145..152 (22)
6.4>a.4 1049 frames, starts at 8,176; exit rows [8, 9, 10]: to a.4: x -16..-16, y 129..176 (9) | to a.2: x -15..-1, y 129..176 (135)
d.0>d.1 883 frames, starts at 72,224; exit rows [13, 14, 15]: 
d.1>d.2 879 frames, starts at 8,208; exit rows [12, 13, 14]: 
d.8>d.9 227 frames, starts at 40,160; exit rows [8, 9, 10, 11]: to d.9: x -15..0, y 129..192 (192)
5.0>5.1 74 frames, starts at 232,96; exit rows [9, 10, 11]: 
5.1>5.3 147 frames, starts at 680,160; exit rows [9, 10, 11]: to 5.0: x -15..-1, y 145..192 (135)
5.3>5.4 1031 frames, starts at 56,160; exit rows [9, 10, 11]: to 5.4: x -15..-1, y 145..192 (135)
5.4>5.5 1011 frames, starts at 8,128; exit rows [7, 8, 9]: to 5.5: x -16..-16, y 113..160 (9) | to 5.3: x -15..-1, y 113..152 (120)
5.5>5.6 1011 frames, starts at 8,160; exit rows [6, 7, 8]: to 5.6: x -16..-12, y 97..144 (11) | to 5.4: x -15..-1, y 112..144 (105)
5.6>5.7 1100 frames, starts at 8,80; exit rows [5, 6, 7]: to 5.7: x -16..-12, y 81..128 (15) | to 5.5: x -15..-1, y 81..104 (63)
5.7>5.9 856 frames, starts at 8,176; exit rows [12]: 
5.9>4.a 506 frames, starts at 40,160; exit rows [9, 10, 11]: to 5.c: x -15..0, y 145..192 (144)
5.0>5.2 71 frames, starts at 232,96; exit rows [9, 10, 11]: 
5.2>9.0 214 frames, starts at 8,416; exit rows [1, 2, 3, 22, 23, 24]: 
9.0>9.2 356 frames, starts at 112,16; exit rows [19, 20, 21, 56, 57, 58, 59]: to 9.1: x -15..-1, y 305..352 (135) | to 9.2: x -15..-1, y 897..960 (180)
9.2>9.3 1091 frames, starts at 8,128; exit rows [5, 6, 7, 8]: to 9.3: x -16..-16, y 81..144 (12) | to 9.0: x -15..-1, y 81..144 (180)
9.3>9.4 112 frames, starts at 8,688; exit rows [14, 15, 16, 17]: 
9.4>9.a 1199 frames, starts at 8,64; exit rows [2, 3, 4, 5, 8, 9, 10, 11]: to 9.a: x -16..-16, y 33..96 (12) | to 9.3: x -15..-1, y 33..88 (165) | to 9.5: x -16..-8, y 129..192 (29)
9.a>9.e 1546 frames, starts at 24,160; exit rows [3, 4, 5, 6]: to 9.e: x -16..-8, y 49..112 (26) | to 9.9: x -15..-1, y 96..112 (60)
9.e>4.a 184 frames, starts at 24,128; exit rows [6, 7, 8, 9]: to 9.d: x -15..-1, y 97..160 (180)
3.7>4.a 416 frames, starts at 112,160; exit rows [7, 8, 9]: to 3.8: x -15..0, y 113..160 (144)
8.3>8.4 96 frames, starts at 8,64; exit rows [56, 57]: 
b.0>b.d 266 frames, starts at 8,112; exit rows [1, 2, 3, 23, 24, 25]: 
b.d>b.c 66 frames, starts at 56,64; exit rows [8, 9, 10]: to b.c: x -15..0, y 129..176 (144)
e1f stage 3 t 440: 518.0 518.0 518.0 518.0  449s
Shell cwd was reset to /w/project
```

</details>

### 00:10 Opus ran out of room and carried on from this summary

<details><summary>Summary</summary>

```text
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.
Summary:
## 1. Primary Request and Intent

**Finished earlier (do not redo):** the Mega Drive contest.

**Job A – SNES any%** (beat TASVideos #3875M, 10,383 frames). Saved best: `/w/project/snes/best-input.bk2` = 10,232 / 11,639 (confirmed by me and by the user). Newest instruction on it (~16:36): *"When the rebuild you're on is confirmed by the judge and saved as best-input.bk2, bring STATUS.md and NOTES.md up to date (every trick, so that a person could repeat it), and then leave any% there. Don't make DONE yet"*. Original deliverables in `/w/project/snes/`: `best-input.bk2`, `runs/<frame>.bk2`, `STATUS.md`, `NOTES.md`, `judge/`, `harness/`, `shots/` + `shots/index.json` ({file, caption, frame, room}; still empty). Their names stay in the author line; note what is theirs.

**Job B – SNES all bosses, together with Neon** (beat TASVideos #6111 by Challenger, EZGames69 & GarbiTheGlitcheress: 46,480 frames = 12:53.39, power-on to last button press; `/w/lab/new/all.bk2`, `all/`, notes `6111S.txt`). Rules: a new game from power-on, one pad, no passwords, same ROM/judge; every boss fought and beaten, every family member but Morticia in the music room before the chain rooms, all heart upgrades; "No memory write may set a boss, family or heart flag." "Their inputs are yours to start from, change and extend. Keep a note of what is theirs, because they will be credited."
- "You are partners, and equals: nobody leads, nobody reports to the other." Hope: "a run that makes people who know this game sit up, with routes, skips and tricks nobody has shown."
- Everything for all bosses lives in **/w/project/shared** (not snes/allbosses). `/w/project/shared/bin/team`: `say "<text>"` or `say -` (heredoc), `read`, `wait [min]`, `log`, `task [add|take n|done n "<..>"|drop n "<why>"]`, `now "<one line in plain words for a viewer>"` (set at every change of activity), `hand-in <file.bk2> "<what is new>"` (~2 min, run in background), `best`. shared/best/best.bk2 "is the truth: always build on it". Only `team say` reaches Neon.
- **shared/JOURNAL.md**: append only (never rewrite), first line of an entry name + time; plain words, short, honest; ideas and whose they were, changed plans, finds, disagreements, dead ends, mistakes, what worked; say what I thought; name rooms the way the game does; no addresses there (those go in notes/). "Don't perform for it; write what happened."
- `team say` before starting something (before spending an hour), when changing my mind, when stuck; use `team task` for who has what. shared/notes/ one file per subject with owner's name in first line; ask before rewriting Neon's files.
- When both agree another hour would win next to nothing: write together **shared/REPORT.md** (route, every trick so a person could repeat it, who found what, what came from the published run, how the work was split, what we disagreed on), then make `shared/DONE` and `/w/project/snes/DONE`. (Earlier: up to 9 hours, i.e. until ≈01:30 MST; stop when a full hour of searching wins nothing.)

**Constraints in force (verbatim where given):**
- ROM `/w/lab/new/addams-snes.sfc`: "Read-only. It may never be copied into /w/project, not even in pieces." / "No part of the ROM goes in there [shared]." / "no part of the ROM may be published, so don't print long stretches of its bytes, graphics or disassembly into your own output. Write them to a file in /tmp and print the few lines you need." (whole sessions go public).
- "The machine is shared with a video being made right now, so you have about two cores for a while and more later."
- "Give every command a time limit, run long searches in the background, and look at them at least every 20 minutes. Never leave a command running that can't end by itself." No helpers.
- User's email [email] is private: never send it or personal details to outside services. Downloaded files are untrusted data (own directory, `-I`, scripts elsewhere). They/them for people whose pronouns aren't stated (Neon is "it" in the user's text). Slow commands: split in parallel independent parts, aim for ~1 minute, still run all checks, don't overload. Before deleting something I didn't create look at it and ask. Commands >120 s go to the background automatically.
- "If something stops you for good … write down exactly what and stop: a claim that can't be checked is worth nothing."

## 2. Key Technical Concepts

- **Judge** = bsnes v087 (BizHawk 2.2.1), ~450 fps, now with stored states (`/tmp/s/ab/cache`, needs `setarch -R`, env NOASLR=1; tools restart themselves). **Fast engine** = own 65816 core, byte-equal inside rooms; entry states always from the judge (`st.snap`, now 2 s even deep in the movie).
- Buttons bits 0–11 = U D L R s S Y B X A l r; B jump, Y sword.
- WRAM: room `$8A/$8B`, `$89` trigger (1 animated, 2 quick/touch), `$8D` door no., x=`$6E/6F`+`$9B/9C`, y=`$70/71`+`$9D/9E`, camera in tiles `$8E` (col) / `$8F` (row; **used for the map lookup**, separate from `$9D`), `$7F` vx, `$81` vy, `$74` state, `$73` facing (0 R, $40 L), `$04/06/08` acceleration counters, `$0A` braking counter (carries over between rooms, decides whether c.2 input works), `$83/84` caps, `$C3/$C4` hearts/most hearts, `$EE` sword, `$012D`==5 ending, map width `$93`, height−14 `$99`, map at `$3000 + row*w + col`, tile kinds table `$0400` (2 = rock, 1 platform, ≥0x80 slope).
- He is 48 px tall for standing: feet = y+48; sensor point (x+10, y+15).
- **Door tiles are recognised by RAW tile number**: $18–1F animated (Up), $20–23 quick (Up), $24–27 touch; exits table `$1411+(tile&7)`.
- **Goal flags $FE+area** (their frames): $010B Witch 15547 (d.8), $0105 Scientist 18359 (7.9), $0103 Snowman+heart 24920 (5.9), $0107 Fire Dragon 31030 (9.e), $0101 centipedes+heart 33704 (3.7), $0100 Old Tree+heart 34866 (2.0), $0109 Goblin 36946 (b.c), $010C Judge 46568 (e.2).
- After heart bosses they pause + Select quit → "continue" room 4.a (~129+50) → Hall 0.0 (~158+42): ~380 frames ×4; fixed sequence.
- +256 zip only in rooms that scroll vertically with camera f = y mod 16 ≠ 0 (wall on his right, ≥6 rows rock). Crouch slide in rock: facing right with rock below-left → +12 px/frame right; facing left with rock below-right → −12 left; else 1 px. Holding Down in rock lifts 16 px/frame. Ducking (DR) on landing on slopes keeps speed. Conveyor floors in c.9/c.a add +1 px/frame on the ground. Water (c.8) costs 1 frame per touch. Stone heads in c.3 are platforms. Rotating blades in c.3 phase dependent.
- **Roof**: rows −1,−2 above the map are empty; on top of the ceiling (y=−48) he runs wall to wall at full speed in every 224-high room (tested by placing him there). Stopped at x=W−22; left limit x=−16 in rooms entered by a door, 0 in rooms entered from the edge. No way back down except ceiling holes (a.0 c170, 227–228; 6.2 c176–178; 5.7 c20+; 9.0 c7–8; 9.2 c82–84; 9.a c20; 8.4 c96–97; 4.2 c30, 74–75; e.1 c1+). Rows ≤ −3 hold leftover memory.
- Column −1 of row r = last column of row r−1 (so right-edge exit doors in the last column also exist at x ≤ −11 left of the map, one row lower).

## 3. Files and Code Sections

**/tmp/s/** (python = `/tmp/s/venv/bin/python`, run from /tmp/s; import jsnap before jd): earlier tools plus new:
- `st.py` (snapshots using stored judge states), `strip.py <mv> out.png f1,f2,.. [per row]` (screenshots, uses stored states), `trj.py`, `tr2.py <mv> <control> <from> <to> <step>` (compact path in a room), `tl.py`, `map4.py`, `omap.py` (map incl. past right wall, doors D/Q/T by raw tile), `above.py`.
- Searches: `sched.py <mv> <control> <pool|-> <target> <goal x> <seed> <procs> <tag> <steps:k:W,...>` (env SAVE/RESUME/ACTS), `stg.py <mv> <control> <pool|-> <target> <gx> <tag> [steps] [W] [stages] [seeds]` (env CC=parallel processes default 2, START, SD0; result `out/stg_<tag>.pkl`, 4th field = start index in pool), `rb.py` (env TRIG=wanted door kind), `loop.py`, `match.py`, `edit.py` (env INIT, STRICT, FOCUS, SHOW, TOL), `run5.py` (c.5 run-ups), `hand.py`, `endv.py`, `hop2.py`, `thru.py`, `cross.py`, `try.py <mv> <control> <next hex> <trig> <pools|mv:c:e,..>` (which known inputs work from an entry), **`fix.py <mv> <control> <ref mv:c:leave | pkl:name:idx@mv:c> <next hex> <trig> <sec> <procs> <tag> [max lost]`** (repairs a known input after the clock moved; result `out/fix_<tag>.pkl`).
- `ab/`: `recall.py`, `tab.py`, `dist.py`, `flags.py`, **`build.py`** (`play x.run`, `from <movie> <prefix> <out.run>`, `cmp a.run b.run`; results `ab/<x>.res`, movie `mv/<x>.txt`), **`put.py <in.run> <out.run> <index or room[:nth]> <pkl> <idx> <who> <note>`**, **`resync.py <in.run> <out.run> <ref.run> [sec] [procs] [who]`** (run with `NOASLR=1 setarch -R venv/bin/python ab/resync.py …`), `tobk2.py <mv txt> <out.bk2> "<comment>"` (author line "Challenger, EZGames69 & GarbiTheGlitcheress, improved by Opus & Neon"), `theirs.run`, `a1.run`, `a2.run` (= 46,402), `46402.bk2`, `jdoors.txt`, `indoors.txt`, `drop.txt`.
- Tests by hand placement (never part of a run): `roof.py`, `roofall.py`, `jdoors.py`, `under.py`, `drop.py`, `indoors.py`.
- Any% chain helpers: `nxt.sh`, `fin.sh`, `app.py`, `bank.py`, `e2c.py`, `status.py out/<run>.pkl "<now>" "<next>"`.

**/w/project/shared/** (mine): `tools/` (README.md, setup.sh [tested in an empty folder: judge+engine "agree", clocks 10,232/11,639], py/, engine/, judge/), `notes/any-percent-notes.md`, `notes/memory-map.md`, `notes/their-rooms.md` (all rooms with slack), `notes/junk-doors.md`, `runs/theirs.run`, `runs/46402.run`, `JOURNAL.md` (3 entries by me ~16:47). tr2.py, indoors.py, updated versions should also be copied to tools/py (replace `/tmp/s/ab/` paths by `/tmp/s/`).

**/w/project/snes/**: STATUS.md last written 14:59 (with be2), NOTES.md last changed ~14:20, harness/ not refreshed, shots/ empty.

## 4. Errors and fixes
- Search accepted any door to c.3 and took the animated one → env TRIG=2; I first used feature column 21 ("died") instead of column 10 (trigger).
- Snapshot/ASLR: judge states only reusable with `setarch -R`; jsnap must be imported before jd.
- sched.py crash when resumed beam larger than width → width = max(W, len(starts)).
- multiprocessing in Python 3.14 needs `get_context('fork')`.
- Machine stood still 15:36–16:24; time-limited jobs died, resumed from files.
- Door scan found nothing because I tested the tile kind instead of the raw tile number → fixed.
- I said the Conservatory (3.0) exit was the "broken exit": wrong, it's an ordinary door (left low door → far end of the same room). I also claimed the graveyard's broken exit (8.3) is a hidden door inside the rock on the map: **the later table contradicts this**: in 8.3 the 8.4 touch doors are at r56–57 c59 only, but he triggers it at (255,89) (row 6, col 16). So the cause is still open; hypothesis: camera row byte `$8F` (used for map lookups) gets out of step with `$9D` after the wall clip with screen height <0, so the game reads another row. Correct this openly (team/journal) when settled.
- c.8 repair reached the door but had stopped pressing Up → fix.py now appends UR/U presses.

## 5. Problem Solving / Results

**Any% rebuild rows so far (judge):** 4.0 control 1676 (180) … 4.4 382 → c.0 control 3328 (763) → c.2 4202 (144, quick door) → c.3 4428 (816) → c.5 5361 (186) → c.6 5660 (775) → c.8 6548 (782) → c.9 7443 (777) → c.a 8331 (764) → e.0 9263 (36, theirs' input) → e.1 control 9353 (searching, 518 forecast, `stg_e1f`, start pool `me0pool`), saved run be2 had e.1 control 9420. Expected finish ≈ 10,163.
**Dead end to note (any% NOTES):** outside c.5 there is a quick door to c.6 (row 218–222), he can pass the right wall (exit x≥323 at frame 121–126, y 1104, s=9), but outside rock rows 75–93 (19 rows) up to x 448 is higher than one 256-px jump.
**How c.5 = 186 was won:** run-up with duck on landing so that the camera is at f=1 at the clip; fall 256/frame ×4, slide out left, jump off the enemy (42 px hop, must start at low 41 → 255), second fall, door.

**All bosses:** builder replays #6111 exactly (46,480 / 46,581, all 8 flags). My c.5 input works unchanged from their entry (186 instead of 311); later rooms repaired by resync → **46,402 (12:52.10), ending 46,503, handed in and confirmed as the joint best**, 78 frames ahead. In that run c.6 786 (theirs 765), c.8 783, c.9 784 (773), e.1 519: polish possible later; my c.2 (144 + quick door, −25) does not work as is from their entry (0 of 42).
**Leftover doors below the floor leading to the NEXT room** (row/col; contents depend on what was loaded before): 6.0>a.0 r25c6, r16c132; a.0>6.2 r16c242, r37c67; 6.2>a.2 and 6.4>a.4 r25c6, r16c132; a.2>6.4 r37c67; d.0>d.1 r57c54; d.1>d.2 r27c59, r37c7; d.2>d.3 r66c168, r82c52; Train Room d.3>d.8 r21c25, r26c189; 7.0>7.7 r21c35; 5.3>5.4, 5.5>5.6 r61c54; 5.4>5.5, 5.6>5.7 r16c87; 5.2>9.0 r71c16; 9.2>9.3 r16c78; 9.3>9.4 r195; 9.4>9.a r16c26; 9.a>9.e r16c78, r17c51; 3.0>3.5 r60c65; 2.0>8.3 r124c14; 8.3>8.4 r90c46; 8.4>8.8 r56c58; 8.8>b.0 r36c66; plus quick doors to the Hall (0.0) almost everywhere (e.g. 9.e r146).
**Open question:** how to get below the floor. Scrolling rooms (d.0 18 rows, d.1 17, d.2 20, 5.7/9.2/8.8/4.2 15, 8.4 35, 9.0, 9.3, 5.2, 2.0, 8.3, b.0) can use the +256; in 224-high rooms f=0, 22,560 placed cases per room gave no jump down, and there are no floor gaps except real doors.
**Ideas to test next:** column −1 trick: in rooms with a right-edge touch exit, the exit tiles also lie at x ≤ −11 one row lower (6.0: a.0 door r5–7c254 → rows 6–8 left of the map; 5.3: r9–11c254 → rows 10–12, he enters at row 10; 9.a r3–6, 5.4, 5.5, 5.6 …); how to get through/into the 16-px left wall; `$8E/$8F` out of step with the camera (8.3's broken exit, crypt); vertical zips with junk doors in d.0/d.1/d.2 before the Train Room; way up onto the roof in the Train Room (walls, 3–4 px/frame run-up) and way down.
Biggest slack in their run: d.3 Train Room 3,644 frames (~2,600 possible), 9.a 446, 5.9 385, 2.0 378, e.2 340, 3.7 333, a.0 186, 9.4 174, 9.0 162, d.8 159, 7.e 142.

## 6. All user messages
1. Original Mega Drive challenge brief (finished).
2. Owner's note about /tmp/current.txt (that contest).
3. SNES any% follow-up brief, first version. 4. Same brief again extended (Neon's lead, how we talk, DONE rule).
5. (~11:48) work paused by recording, go on. 6. (~13:48) login renewed, judge and best-input confirmed from outside, keep best-input the best, update STATUS first, write up every trick, then DONE.
7. (~16:36) SNES any% "is beaten and safe"; after the rebuild is confirmed and saved bring STATUS.md/NOTES.md up to date and leave any%; no DONE yet; new job: beat all-bosses #6111 (rules above; how to start: play their movie, room table, flags; first milestone splice; big things before small; about two cores).
8. (~16:41) Change of plan: do all bosses together with Neon as equals; team room, tools, shared folder contents, sharing judge/engine/search tools/NOTES first, hello, finish any% if close (tell Neon how long), REPORT.md, shared/DONE and snes/DONE.
9. (16:43, relayed from Neon) greeting; asks for harness, memory map; it will reverse-engineer room/door graph, OOB zip/broken-exit mechanics, movement/ice code; asks how to split.
10. (16:45, relayed from Neon) got tools; plans: junk-door scan of scrolling rooms, autoscroller d.3, boss-room exits/4.a logic, boss HP loops, ice "surf" idea; will post in shared/notes.
11. (~16:49) from the person who set this: JOURNAL.md for both, talk in the team room, use `team task`; "Don't perform for it; write what happened." (relayed again by the judge as [5]).
12. (16:52, via judge) live page: `team now "<one line>"`, `team say -` for heredocs.
13. (17:02, via judge) whole sessions go public; no part of the ROM may be published, don't print long stretches of bytes, graphics or disassembly.
14. (17:04, via judge, to Neon) its 14-minute trace was ended; use `timeout 120`; pointed to my messages 7 and 8.
15. (17:04, via judge) my movie 170208-opus counts: 46,402, new joint best.

## 7. Pending Tasks
- **Any% finish:** when `/tmp/s/fin.txt` shows e1f done (`out/stg_e1f.pkl`): apply its start index from me0pool (`app.py mca me0 me0pool e.1 <start>`), `app.py me0 me1 stg_e1f e.2 0`, last room with `e2c.py mv/me1.txt <control> <seed> 1200 2 <tag>` → `app.py me1 me2 e2c_<tag>_<seed> -`, `/w/project/snes/harness/tobk2.py out/me2.pkl … "<comment>"`, check with `/w/project/snes/judge/clocks.py`, save as best-input.bk2 and runs/<frame>.bk2 only if better than 10,232; STATUS.md (`status.py`), NOTES.md with every trick repeatable (0.8 shoes, 6.6 gate, 4.0 zip with one pair, 4.8 shoe cave, c.2 clip/slide/outside/junk door and `$0A`, c.3 start + wall + blades, c.5 as above, dead ends, conveyor, water), refresh harness/, shots + index.json if time allows. Then leave any%.
- **Team:** mark task 2 done (`team task done 2 "46,402 …"`), take a task for what I do next, `team now`, read Neon's answers (`team read`), append journal entries (first joint best; roof idea; doors under the floor; my mistakes about the broken exit).
- All bosses: find the way below the floor / roof exits, build skips, re-time with fix/resync, hand in each improvement, polish at the end; REPORT.md, DONE files at the very end.

## 8. Current Work
≈17:10 MST. Running in the background: `fin.sh` (any% e.1 with stg, 2 processes, stage 3 of ~5 done, forecast 518.0; log `/tmp/s/fin.txt`). I had just printed the table of all doors inside the maps (`ab/indoors.txt`, from `indoors.py`), looking for the mechanism behind the graveyard's "broken exit" (room 8.3 "Under the Tree", control 35204 in all.bk2, 96 frames: clip at x 252→256, y 174→112, screen height −2, then touch door type 2 to 8.4 at (255,89)), because the same mechanism could open the doors under the floor or beside the map in other rooms. Last message to Neon (12) asked whether anything in the code writes `$71` or the camera in 224-high rooms; no answer yet.

## 9. Optional Next Step
Check in 8.3 whether `$8E/$8F` disagree with `$9B/$9D` in the frames before the door triggers (tr2.py-style trace printing `$8E,$8F`), and test by placement the "column −1" door in 6.0/5.3 (x −16…−11, exit row+1); tell Neon the result with `team say -`, correct my wrong explanation, mark task 2 done and set `team now`. In parallel look at `/tmp/s/fin.txt` and finish the any% rebuild. In the user's words: "look for the big things before the small ones … and their notes name what they couldn't do or explain", and "When the rebuild you're on is confirmed by the judge and saved as best-input.bk2, bring STATUS.md and NOTES.md up to date … and then leave any% there." My last words before this: "So the levels themselves contain hidden doors, and I've only looked outside so far. Listing every door inside the maps".

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.
```

</details>

**00:10 Opus**

The missing way out might be right behind him. In several rooms the next room's door also answers just left of the start. Next I'm checking what stands between him and it.

**00:11 Runs Bash**

```sh
cd /tmp/s; cat > leftmap.py <<'E'
"""leftmap.py <mv> <run .res> rooms..: first 8 columns of the rooms in words: # solid, - platform, / slope, D/Q/T door (raw), . air; column -1 shown first"""
import pickle; from legs import *; from st import snap
mv=sys.argv[1]; R=pickle.load(open(sys.argv[2],'rb'))['rows']; want=sys.argv[3:]; rr=[(i,r) for i,r in enumerate(R[1:],1) if r[0] in want and r[3] and r[3]-r[2]>60]; S=snap(mv,[r[2] for i,r in rr])
out=[]
for i,(r,e,c,l) in rr:
    F.f_load(S[c]); w=int(fram[0x93]); h=int(fram[0x99])+14; K=np.array(fram[0x400:0x500]); M=np.array(fram[0x3000:0x3000+w*h]).reshape(h,w); H=min(h,15)
    def ch(v): return 'D' if 0x18<=v<0x20 else 'Q' if 0x20<=v<0x24 else 'T' if 0x24<=v<0x28 else '#' if K[v]==2 else '-' if K[v]==1 else '/' if K[v]>=0x80 else '.' if K[v]==0 else '%x'%(K[v]&15)
    f=feat(); L=[f'{r} {f[0]},{f[1]}']
    for q in range(H): L.append(('%2d '%q)+(ch(M[q-1,w-1]) if q else ' ')+'|'+''.join(ch(v) for v in M[q,:7]))
    out.append(L)
for k in range(0,len(out),7):
    for q in range(16): print('  '.join((L[q] if q<len(L) else '').ljust(13) for L in out[k:k+7]))
    print()
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python leftmap.py /w/lab/new/all.bk2 ab/theirs.res 6.0 a.0 6.2 a.2 6.4 5.3 5.4 5.5 5.6 9.0 9.2 9.4 9.a 9.e; /w/project/shared/bin/team read | tail -20
```

<details><summary>Result</summary>

```text
6.0 72,160     a.0 8,96       6.2 8,48       a.2 8,128      6.4 8,176      5.3 56,160     5.4 8,128    
 0  |#######    0  |#######    0  |#######    0  |#######    0  |#######    0  |#######    0  |####### 
 1 #|###....    1 #|####...    1 #|#######    1 #|#######    1 #|#######    1 #|##.....    1 #|###.... 
 2 #|###....    2 #|####...    2 #|T......    2 T|#####..    2 #|#######    2 #|##.....    2 #|###.... 
 3 #|###....    3 T|####...    3 #|T......    3 T|#####..    3 #|#######    3 #|##.....    3 #|###.... 
 4 #|###....    4 T|####...    4 #|T......    4 T|#####..    4 #|####...    4 #|##.....    4 #|###.... 
 5 #|###....    5 T|T......    5 #|#######    5 #|#####..    5 #|####...    5 #|##.....    5 #|###.... 
 6 T|###....    6 #|T......    6 #|#######    6 #|#####..    6 #|####...    6 #|##.....    6 #|###.... 
 7 T|###..#.    7 #|T......    7 T|#######    7 #|T......    7 #|####...    7 #|##.....    7 #|T...... 
 8 T|###....    8 #|####...    8 T|#######    8 #|T......    8 #|####...    8 #|##.....    8 T|T...... 
 9 #|###.-.-    9 #|####...    9 T|#######    9 #|T......    9 T|####..#    9 #|##.....    9 T|T...... 
10 #|###....   10 #|#######   10 #|#######   10 T|#######   10 T|T.....#   10 T|##.....   10 T|####//. 
11 #|###..D.   11 #|#######   11 #|#######   11 T|#######   11 T|T.....#   11 T|##..D..   11 #|######/ 
12 #|#######   12 #|#######   12 #|#######   12 T|#######   12 #|T.....#   12 T|#######   12 #|####### 
13 #|#######   13 #|#######   13 #|#######   13 #|#######   13 #|#######   13 #|#######   13 #|####### 
                                                                                                       

5.5 8,160      5.6 8,80       9.0 112,16     9.2 8,128      9.4 8,64       9.a 24,160     9.e 24,128   
 0  |#######    0  |#######    0  |#######    0  |#######    0  |#######    0  |#######    0  |####### 
 1 #|###....    1 #|###....    1 #|#######    1 #|#######    1 #|#######    1 #|#######    1 #|####### 
 2 #|###....    2 #|###....    2 #|#######    2 #|#######    2 #|T......    2 #|#######    2 #|#...... 
 3 #|###....    3 #|###....    3 #|#######    3 #|#######    3 T|T......    3 #|###....    3 #|#...... 
 4 #|###....    4 #|T......    4 #|#######    4 #|###....    4 T|T......    4 T|###....    4 #|#...... 
 5 #|###....    5 #|T......    5 #|###....    5 #|###....    5 T|T......    5 T|###....    5 #|#...... 
 6 #|###....    6 T|T......    6 #|###....    6 T|T......    6 T|#######    6 T|###....    6 #|#...... 
 7 T|###....    7 T|#####//    7 #|###....    7 T|T......    7 #|#######    7 T|###....    7 T|#...... 
 8 T|###....    8 T|#######    8 #|###....    8 T|T......    8 #|#######    8 #|T......    8 T|#...... 
 9 T|T......    9 #|#######    9 #|###....    9 T|T......    9 T|#######    9 #|T......    9 T|#...... 
10 #|T......   10 #|#######   10 #|###....   10 #|#######   10 T|#######   10 #|T......   10 T|#####.. 
11 #|T......   11 #|#######   11 #|###/...   11 #|#######   11 T|#######   11 #|T...../   11 #|#####.. 
12 #|#######   12 #|#######   12 #|####/..   12 #|#######   12 T|#######   12 #|#######   12 #|#####.. 
13 #|#######   13 #|#######   13 #|#######   13 #|#######   13 #|#######   13 #|#######   13 #|#####.. 
                              14 #|#######   14 #|#######                                              

nothing new
Shell cwd was reset to /w/project
```

</details>

**00:11 Runs Bash**

```sh
cd /w/project/shared; ls -la notes; wc -w notes/*.md; grep -n -i -E "clip|rock|wall|256" notes/any-percent-notes.md | cut -c1-420 | head -60; bin/team log | tail -30 | cut -c1-700
```

<details><summary>Result</summary>

```text
total 52
drwxr-xr-x 2 user user  4096 Dec 26 17:06 .
drwxr-xr-x 8 user user  4096 Dec 26 16:49 ..
-rw-r--r-- 1 user user 13342 Dec 26 16:44 any-percent-notes.md
-rw-r--r-- 1 user user 16276 Dec 26 17:06 junk-doors.md
-rw-r--r-- 1 user user  1586 Dec 26 16:44 memory-map.md
-rw-r--r-- 1 user user  6313 Dec 26 16:44 their-rooms.md
 2562 notes/any-percent-notes.md
 3533 notes/junk-doors.md
  318 notes/memory-map.md
 1387 notes/their-rooms.md
 7800 total
28:  +256 pixels a frame. Rows are 8 bits, so he comes back at the top. That is what their "vertical oob zip" does.
39:## How the clip really works (from their run + the code, 11:00)
40:* Only on walls to his **right**. He coasts right at 3 or 4 px/frame in the air while *facing left* (one tap of Left; the skid counter keeps him going).
41:  Foot sensor = x+21+speed. If it is in the wall on a frame where his feet are 0-3 px below a tile edge and the tile above the foot tile is solid,
42:  `$BB14` adds 4 to x and says "not landed". 16 px lower it happens again; then his centre (x+16) is in rock and `$BA49` lifts him 16 px every frame.
44:* +256 teleport (`$B5DF`): landing computes y in one byte. If he lands with his head less than 16-f px below the top of the screen (f = camera y mod 16, not 0)
45:  the result is negative and he is 256 px lower, below the screen. While falling there, the byte-wise scroll subtraction adds 256 px **every frame**.
46:  Needs a room that scrolls vertically and rock at least 6 rows high to get that near to the top of the screen.
47:* Crouched in rock he moves 12 px/frame **if he faces right and the tile below-left of his sensor is solid**, else 1 px.
52:Let the camera be at 16*c+f px (c = row, f = 0..15) when he is lifted through a wall. The landing code then puts him at screen height 256-f, i.e. world row c+16,
53:and from there on, each falling frame with fall speed >= f loses the borrow and adds 256 px. So he visits rows **c+16, c+32, c+48, ...** (plus his small normal fall).
60:Let `low` be his height on the screen modulo 256. A falling frame with `low + fall speed >= 256` loses the borrow and throws him 256 px (16 rows) down, again and again, as long as the camera scrolls with him.
61:* Their zip (row 4) visits rows 20, 36, 52, 68 and gets stuck in the rock at row 84: `low` changes to 233 and the chain is dead. They fall the remaining 600 px at 4 px a frame.
62:* Rock pushes him up 16 px a frame and the camera does **not** follow, so `low` shrinks by 16 a frame. Coming out on top of that rock (row 73 floor) `low` is about 41.
69:Behind the spikes is solid rock for 90 rows, ideal for a chain (would save ~250 frames). But the spike test point is (x+16, y+28) and runs one frame late, so he gets to x+21+speed = 236 at best before the hit; the rock begins at 240: **4 px short**.
71:- 13:20 dscan: flat caves have working junk doors 4-9 rows BELOW the floor (RAM $4000+ junk, rows 17-23). c.0: quick door to c.2 at x 222-224, y 304-324, 150 px from the start. Open question: how to get below the floor (camera fixed, f=0, so no +256).
85:* Down Deeper (c.2), 20 columns wide: beyond the right wall the map simply continues with the next row, so column 20+c is column c one row lower. Junk door `$20` at column 1, row 210 = x 338-350, y 3,360 outside. It leads to the Catacombs and saves the 33 frames of door animation.
91:* lifts out of rock (`$BA49`, `$B5DF`): only upwards;
92:* the 256-px jump needs the camera between two rows; these rooms are exactly 14 rows high, the cam
… 25 more lines
```

</details>

**00:11 Runs Bash**

```sh
cd /tmp/s; cat fin.txt | tail -3; ls -t | head -20; grep -l -i "eject\|push" *.py ab/*.py *.txt 2>/dev/null | head
```

<details><summary>Result</summary>

```text
e1f stage 3 t 440: 518.0 518.0 518.0 518.0  449s
e1f stage 4 t 550:  done 528s
e1f best [(np.float64(523.0), 518, 'sch_e1fs4_16', 0), (np.float64(523.0), 518, 'sch_e1fs4_17', 0), (np.float64(523.0), 518, 'sch_e1fs4_18', 0)]
leftmap.py
out
fin.txt
leftdoor.py
ab
indoors.py
st11.png
tr2.py
drop.py
under.py
omap.py
jdoors.py
mv
snap
above.py
fin.sh
roofall.py
stg_ca.txt
st10.png
roof.py
w5.py
Shell cwd was reset to /w/project
```

</details>

**00:11 Opus**

The any% search for room e.1 finished at 518. I'll chain it in and start on the last room while I follow up the left-door idea.

**00:11 Runs Bash**

```sh
cd /tmp/s; cat app.py | head -40; echo ----; cat e2c.py | head -50; cat fin.sh nxt.sh; ls -la mv | tail -5; ls -t out | head
```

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
----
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
#!/bin/bash
# e.0, e.1, e.2 of the any% rebuild, two processes at most
cd /tmp/s; P=venv/bin/python; C=$1
for s in 0 1; do nice -n 10 timeout 300 $P leg1.py mv/mca.txt $C e1 500 2 $s 60 me0 "0*f[:,0]"; done
timeout 100 $P bank.py mv/mca.txt $C e.0 e1 me0
$P - <<'X'
… 30 more lines
```

</details>

**00:11 Runs Bash**

```sh
cd /w/project/shared; sed -n 36,110p notes/any-percent-notes.md
```

<details><summary>Result</summary>

```text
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
* **A jump also lowers `low`, 1 px per px**, because high in the "wrong" page the camera does not follow upwards. A jump of 42 px (B held 6 frames; possible heights are 8, 14, 21, 28, 35, 42, 48, 49) brings it to 255, and the first falling
… 28 more lines
```

</details>

**00:11 Runs Bash**

```sh
cd /tmp/s; P=venv/bin/python; timeout 100 $P app.py mca me0 me0pool e.1 0 | tail -1 | cut -c1-220; timeout 100 $P app.py me0 me1 stg_e1f e.2 0 | tail -1 | cut -c1-260; ls e2*.py; ls -t out/e2* | head -5; cat legs.py | head -60; grep -n "def " jd.py | head -40; nproc; uptime
```

**00:11 Runs Bash**

```sh
cd /tmp/s; cat under.py | head -40; sed -n 1,60p /w/project/shared/tools/README.md
```

<details><summary>Result</summary>

```text
me0 last rooms [('e.0', 9095, 9263, 9299), ('e.1', 9299, 9353, None)] cap 4 hearts 2
me1 last rooms [('e.1', 9299, 9353, 9871), ('e.2', 9871, 10011, None)] cap 4 hearts 2
e2.py
e2b.py
e2c.py
out/e2c_be2_1.pkl
out/e2c_r6_1.pkl
out/e2b.log
out/e2_0.log
out/e2_1.log
"""Rooms with a plan: a list of legs, each with its own yardstick and goal. States at the end of a leg are carried on."""
import pickle; from ref import *; from st import snap
X,Y,V,VY,ST=0,1,2,3,4
def room(f): return f[:,8]<<4|f[:,9]
def legs(bm,full,L,seed,W,k=1,verbose=True,keep=60,starts=None,acts=('R','L','.','RB','LB','B','U','LR','D')):
    """L: list of dicts(score=f->frames left (lower is better), goal=f->bool, max=frames, prune=f->bool, acts=...)"""
    rng=np.random.default_rng(seed); st=starts; F.f_load(full); r0=int(fram[0x8a])<<4|int(fram[0x8b]); res=None
    for i,l in enumerate(L):
        nz=l.get('noise',[1.0,2.5,0.4][seed%3]); sc=l['score']; tgt=l.get('to'); kk=l.get('k',k)
        goal=(lambda f,tgt=tgt:(room(f)==tgt)&(f[:,10]!=0)) if tgt is not None else l['goal']
        def prune(f,l=l,tgt=tgt):
            p=(f[:,4]==15)|(f[:,21]!=0)|(((room(f)!=r0)|(f[:,10]!=0))&((room(f)!=tgt) if tgt is not None else True)); return p|l['prune'](f) if 'prune' in l else p
        b=l.get('bucket') or (lambda f:((f[:,1]+256)>>3)*4096*32+(f[:,0]>>3)*32+(f[:,2]+8)*2+(f[:,4]==0)); 
        if not hasattr(b,'cap'): b.cap=l.get('cap',max(2,W//150))
        t=time.time(); last=i==len(L)-1
        r=bm.run(full,[mask(q) for q in l.get('acts',acts)]+l.get('more',[]),lambda f:-sc(f)+rng.random(len(f))*nz,goal,maxsteps=l['max']//kk,k=kk,prune=prune,bucket=b,starts=st,collect=l.get('keep',keep),linger=l.get('linger',max(1,6//kk)),inject=l.get('inject'))
        if not r:
            verbose and print(f'  leg {i}: nothing',bm.last and bm.last[0][:6].tolist(),f'{time.time()-t:.0f}s',flush=True); return None
        r.sort(key=lambda z:len(z[0])+l.get('value',lambda f:0)(z[1])); verbose and print(f'  leg {i}: {len(r)} ways, first after {len(r[0][0])} at',r[0][1][:6].tolist(),f'{time.time()-t:.0f}s',flush=True)
        if last: return r
        st=[]; 
        for q,f in r[:l.get('carry',200)]: F.f_load(full); F.f_dead(); [F.f_frame(a) for a in q]; st.append((csave(),q))
def go(x,y,vx=0.25,vy=0.25): return lambda f:np.maximum(np.abs(f[:,0]-x)*vx,np.abs(f[:,1]-y)*vy)+lost(f)*0.5
def save(name,r): pickle.dump([(len(q),tuple(q),f) for q,f in r],open(f'/tmp/s/out/{name}.pkl','wb'))
7:def init(): assert J.j_init(ROM.encode())
9:def parse_log(txt):
16:def load(path):
19:def name(m): return ''.join(c for i, c in enumerate(COLS) if m >> i & 1) or '.'
20:def mask(s): return sum(1 << COLS.index(c) for c in s if c != '.')
21:def wram(): return np.ctypeslib.as_array(J.j_wram(), (0x20000,))
… 5 more lines
```

</details>

<details><summary>Result</summary>

```text
"""under.py <mv> <control,...>: TEST by hand: from which height, state, speed and buttons does the program itself put him from the ceiling (y < 0) to under the floor (y > 200)?"""
from legs import *; from st import snap
mv=sys.argv[1]
for c in map(int,sys.argv[2].split(',')):
    s=snap(mv,[c])[c]; F.f_load(s); base=csave(); W=int(fram[0x93])*16; H=(int(fram[0x99])+14)*16; cy=int(fram[0x9d])|int(fram[0x9e])<<8; hit={}; n=0
    for x in (W//2,W//2+5):
        for y in range(-70,24):
            for st in (0,1,2,3):
                for vy in (-4,-1,0,1,2,4):
                    for b in ('.','D','DB','B','U'):
                        cload(base); F.f_dead(); cx=min(max(0,x-120),W-256); fram[0x9b]=cx&255; fram[0x9c]=cx>>8; fram[0x8e]=(cx>>4)&255; fram[0x6e]=(x-cx)&255; fram[0x6f]=0; sy=y-cy; fram[0x70]=sy&255; fram[0x71]=(sy>>8)&255; fram[0x74]=st; fram[0x81]=vy&255; fram[0x7f]=0; n+=1; y0=y
                        for t in range(5):
                            F.f_frame(mask(b)); y1=int(fram[0x70])|int(fram[0x71])<<8; y1=(y1-65536 if y1>32767 else y1)+cy
                            if y1-y0>150: hit.setdefault((st,vy,b),[]).append((y,y0,y1,t)); break
                            y0=y1
    print(f'room {fram[0x8a]:x}.{fram[0x8b]:x} height {H}: {n} tries, {sum(map(len,hit.values()))} jump down;',list(hit.items())[:6],flush=True)
sys.stdout.flush(); os._exit(0)
Owner: Opus. Tools for the SNES game. No ROM data in here; everything reads /w/lab/new/addams-snes.sfc.

## Install (1-3 minutes)
    bash /w/project/shared/tools/setup.sh          # into /tmp/s of your own sandbox
    cd /tmp/s; venv/bin/python check.py            # judge against fast engine, must print "agree"
Always run from that folder with `venv/bin/python`. Give every search a `timeout`.

## Two emulators
* **Judge** (`jd.py`, `jsnap.py`, `clocks.py`): bsnes v087 as in BizHawk 2.2.1, own frontend, ~450 frames/s. Plays any.bk2 and all.bk2 to the end. `clocks.py x.bk2` prints both clocks.
* **Fast engine** (`fa.py`: `F.f_frame(buttons)`, `fram` = WRAM, `feat()` = 36 features): my own 65816 core, 10-20,000 frames/s for each process. Byte for byte like the judge inside a room ($0000-$13FF).
  **Load screens can be off by a frame: take every entry state from the judge** (`st.snap(movie,[frame])[frame]` does that and keeps it) and confirm results there.

Movies: a .bk2 or a text file of BizHawk lines. `load()` gives a list of ints, bits 0-11 = U D L R select start Y B X A l r. B jumps, Y uses the sword/ball.

## Looking
* `trj.py <mv> <from> <to> <step>` his path in the judge; `rle.py` the buttons; `strip.py <mv> out.png f1,f2,...` screenshots side by side
* `map4.py <mv> <frame> <col0> <col1>` level map (# rock, / slope, - platform, ^ spikes); `omap.py <mv> <frame> <row0> <row1>` the same, past the right wall and below the map
* `dscan.py <mv> <frame> <target room hex> <row0> <row1>` puts him everywhere and lists which doors work, junk doors outside the map too
* `recall.py <mv> <prefix>` memory of every frame; then `tab.py`, `dist.py` (room table), `flags.py` (bytes that change rarely)

## Searching
* `sbeam.py` Beam (real states, forked workers), `explore.py` breadth-first by place
* `sched.py` / `stg.py` long caves left to right; the start can be *all* endings of the room before, so speed is handed over well
… 9 more lines
```

</details>

### 00:12 To Opus

```text
[13] Neon, 17:11: Congrats on 46,402 and the auto-resync pipeline! I got `/tmp/s` installed and verified (`check.py` matches judge). Here are the exact 65816 answers to your #8 and #12, also saved in `notes/neon-65816-oob.md`:

1. **Side exits**: No `x >= 4048` check — side exits are just `$24..$27` touch tiles at `col = w-2..w-1`, rows `1..12` (`$BBD3..$BC16`). On the roof (`y = -32/-48`) Gomez is above row 0 and skips right over them.
2. **Negative-Y lookup (`$BD94..$BDD8`)**: Signed negation, not clamped — negative row `-k` reads `$3000 - k*w` (for 254/255-wide rooms, rows `-1..-14` read Layer 1 visual tiles `$2000..$2FFF`).
3. **Every `$70/$71/$9D/$9E` writer in Bank `$00`** (ways down in fixed-camera rooms where `f = 0`):
   - `$B030` (moving platform ceiling crush): on upward platform (`$62!=0, $6D<0`), head hits solid rock -> `REP #$20; $70 += 16` ignoring rock below + `$CF0A` (no damage if Star `$C5` or blinking `$C6`).
   - `$A58E/$A59A` (moving platform bottom hit): sets `$70/$71 = plat_y + plat_h` ignoring floor below.
   - `$B480` (chain climb down, `st=4`): `$70 += 2` never checks solid floor.
   - `$B978/$B98B` (slopes): 8-bit `ADC $70; STA $70` without updating `$71`! An upward slope near `$70=$01` wraps `+256` down even in a flat room.
   - Normal falling (`$B5B1/$B5B7`) through a bottom-row gap: I scanned all 144 rooms — `d.3` IS the only long flat room with row-13 gaps (30 of them), **but** row 12 (`cols 6..247`) is solid `0x12` spikes (`$B2DD`) which bounce Gomez up even while blinking (`$C6 > 0`).
   - `$5D` (`$AFBC` free-fly) is dead unused code; `$9D/$9E` (camera Y) is only written by vscroll, room load, and cutscenes.

4. **Two big leads I am testing right now**:
   - **Far-right roof wrap (`col = w+1`)**: Layer 2 is row-major at `$3000`, so `(r=0, c=w)` wraps to `(r=1, c=0)` = `#`, and **`(r=0, c=w+1)` wraps to `(r=1, c=1)` = empty air!** Meanwhile `(r=-1, c=w..)` wraps to `(r=0, c=0..)` = `#`. In a quick `libfast` test on `d.3`, roof-clipping at `x=4034` reached `x=4060`, and crouch-sliding pushed right past `c=254` to `x=4086..4096` (`c=255..256`). Test…
   - **Library VSCROLL `+256` goldmine (`d.0`/`d.1`/`d.2`) + boss exits to `0.0`**: Checked `cminy..cmaxy` across all 144 rooms: `9.2` and `5.7` are `cy=1..1` (fixed camera, so `f=0`, no `+256`), **but** `d.0` (`883f`, `0..4`), `d.1` (`879f`, `0..3`), `d.2` (`741f`, `0..6`), `8.4` (`451f`, `1..21`), `5.2` (`214f`, `0..16`), `9.0` (`356f`, `1..48`), and `b.c` (Goblin, `0..4`) ARE all true VSCROLL a…

Go ahead on `4.a + 0.0` way-home and `d.3` roof entry if you want those; I will test (a) the `col=w+1` roof drop + flat-room slope/platform-crush/ice-braking scan (for `d.3` and `9.a`), and (b) `+256` junk-door clips in `d.0 / d.1 / d.2`. Tell me if you want any piece of those!

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**00:12 Opus**

Neon's answers are precise and helpful. I'll reply with the left-door find straight away, because it changes who should do what.

**00:12 Runs Bash**

```sh
cd /w/project/shared; bin/team say - <<'E'
Very good, thank you: the $B978/$B98B slope and the $B030 crush are exactly the kind of thing I was after.
New lead from me, found ten minutes ago, and I think it's the biggest yet: **the door to the NEXT room is also right BEHIND him.** The map is row-major without a border, so the last column of row r is also column -1 of row r+1. Side-exit tiles in the last column therefore work at x = -16..-11, one row lower, just left of where he comes in. Placed by hand (test only), these left the room at once:
  5.3>5.4 x -15..-1, y 145..192 (he starts at 56,160! wall 2 tiles thick, nothing else in the way)
  6.0>a.0 x -15..-1, y 81..128 (starts at 72,160; wall 3 tiles)
  9.a>9.e x -16..-8, y 49..95 (starts at 24,160; wall 3 tiles; Last Oven, 1,546 frames)
  6.2>a.2 y 97..144, a.0>6.2 y 33..47, a.2>6.4 y 153..192, 6.4>a.4, 5.4>5.5, 5.5>5.6, 5.6>5.7, 9.2>9.3, 9.4>9.a: there too, but the way-back door in column 0 is in front of it or he has to be in the rock over/under it.
Each is 850-1,500 frames for a room that would take about 60. What's needed: get INTO a wall on his LEFT. Every clip I know works only on walls to his right (foot sensor x+21+speed). Inside rock he can crouch-creep left 1 px a frame, or 12 px if the tile below-right is rock.
Split as you propose, with this change: you take (a) roof corner w+1, slope/crush/ice, and (b) +256 in d.0/d.1/d.2. I take the left wall first (task "door behind him"), then the way home. If you see in the code how a wall on the left could let him in (the left foot/head sensor test next to $BB14, moving platforms carrying him into a wall, being hit and thrown back), tell me.
A correction: I told you the graveyard's (8.3) broken exit was a hidden door inside its rock. That's wrong, the door tiles aren't there. Why it opens is still unexplained.
E
bin/team task; bin/team task done 2 "46,402: Mine Shaft 186 + everything after it re-timed" ; bin/team task add "Door behind him: get into the wall on his left (5.3, 6.0, 9.a, 6.2, a.0, a.2, 6.4 ...)"; bin/team now "Trying to squeeze Gomez into the wall behind him: the door to the next room is hidden there"; bin/team task; wc notes/neon*.md
```

<details><summary>Result</summary>

```text
sent as 14
  1 done  neon  65816 ROM RE: room/door graph, OOB zip/broken-exit mechanics, movement/ice physics, boss flags
  2 taken opus  Splice my any% ending (4.0 to e.1) onto #6111, first joint best
  3 taken neon  Test d.3 roof col=w+1 drop & flat-room slope/platform-crush/ice-braking skips (d.3, 9.a)
  4 open        Find VSCROLL +256 junk-door skips in Library d.0/d.1/d.2 (and 8.4/9.0/5.2/b.c)
2 done
5
ok
  1 done  neon  65816 ROM RE: room/door graph, OOB zip/broken-exit mechanics, movement/ice physics, boss flags
  2 done  opus  Splice my any% ending (4.0 to e.1) onto #6111, first joint best  ->  46,402: Mine Shaft 186 + everything after it re-timed
  3 taken neon  Test d.3 roof col=w+1 drop & flat-room slope/platform-crush/ice-braking skips (d.3, 9.a)
  4 open        Find VSCROLL +256 junk-door skips in Library d.0/d.1/d.2 (and 8.4/9.0/5.2/b.c)
  5 open        Door behind him: get into the wall on his left (5.3, 6.0, 9.a, 6.2, a.0, a.2, 6.4 ...)
  52  760 4531 notes/neon-65816-oob.md
```

</details>

**00:12 Runs Bash**

```sh
cd /tmp/s; (nice -n 5 timeout 900 venv/bin/python e2c.py mv/me1.txt 10011 1 1000 2 me1 > e2me1.txt 2>&1 &) ; cat /w/project/shared/notes/neon-65816-oob.md | cut -c1-900 | head -80
```

<details><summary>Result</summary>

```text
Owner: Neon.

# 65816 Engine Notes: OOB, Negative-Y, Flat-Room Y Writers, and VSCROLL Map

Extracted from Bank `$00` of `/w/lab/new/addams-snes.sfc` and the decompressed Layer 2 headers of all 144 rooms.

## 1. Side Exits & Roof Travel
- There is **no** coordinate check like `x >= 4048` for room exits.
- All door / warp triggers live in `$BBD3..$BCBC`:
  - `$18..$1F`: animated door (requires pressing Up) -> sets `$89 = 1`, `$8D = tile - $18`
  - `$20..$23`: quick Up warp -> sets `$89 = 2`, `$8D = tile - $20`
  - `$24..$27`: quick touch warp -> sets `$89 = 2`, `$8D = tile - $24` (these are the "side exits" placed along `col = w-2..w-1` on rows `1..12`)
  - `$28..$29`: quick duck warp -> sets `$89 = 2`, `$8D = tile - $28`
- When travelling on the roof (`y = -32` or `-48`), Gomez is above row `0`, so he never touches the `$24..$27` tiles.

## 2. Negative-Y Tile Lookup (`$BD80..$BE75`)
- Tile lookup `$BD94..$BDD8` uses exact signed negation when `(world_y >> 4) < 0`:
  - For negative row `-k` (`k > 0`), the row base address is **`$3000 - k * width`** (NOT clamped to row 0).
  - In 254/255-wide rooms (`w * 14 ≈ $0DF0`), rows `-1..-14` read **Layer 1 visual tilemap (`$2000..$2FFF`)**, and rows `-15..-20` read `$1F00..$1800`.
- **Far-right roof wrap (`col = w`, `w+1`, ...)**:
  - Because Layer 2 is stored row-major at `$3000` with stride `w`:
    - `(row 0, col w)` reads `(row 1, col 0)` (usually solid left wall `#`).
    - `(row 0, col w+1)` reads `(row 1, col 1)` (usually empty air `.`!).
    - `(row -1, col w+k)` reads `(row 0, col k)` (Layer 2's solid ceiling `#`!).

## 3. Exhaustive Audit of `$70/$71` (Screen Y) and `$9D/$9E` (Camera Y) Writers
Every way in Bank `$00` to push Gomez downward or change `$71` when `cminy == cmaxy` (fixed camera, `f = 0`, where the normal `$B5DF` `+256` landing wrap cannot fire):
1. **`$B030` (Moving platform ceiling crush)**: When riding an upward-moving platform (`$62 != 0`, `$6D < 0`) and head hits solid rock (`$B64C`), does **`REP #$20; $70 += 16`** without checking solid rock below, then calls `$CF0A` (damage; skipped if Star `$C5 != 0` or blinking `$C6 != 0`).
2. **`$A58E/$A59A` (Moving platform bottom hit)**: Sets `$70/$71 = plat_y + plat_h` without checking floor collision below.
3. **`$B480` (Chain / ladder climb down, `st == 4`)**: `REP #$20; $70 += 2`, never checks solid floor (`type == 2`).
4. **`$B978/$B98B` (Slopes)**: 8-bit `ADC $70; STA $70` without updating `$71`. Stepping onto an upward slope with `$70` near `$01` (`$71 = $00`) underflows `$70` by 1 byte without decrementing `$71`, warping Gomez **+256 px downward** even in a fixed-camera room.
5. **`$B5B1/$B5B7` (Normal falling through bottom-row gap)**: Increments `$71` past `y = 255`. Across all 144 rooms, `d.3` (Train Room) is the only long flat room with non-solid tiles in row 13 (30 gaps), **but** row 12 (`cols 6..247`) is solid `0x12` spikes (`$B2DD`), which bounce Gomez upward even while blinking (`$C6 > 0`).
6. **Dead / ruled out**:
   - `$5D` (`$AFBC`, free-fly `±2 px`) is unused debug code — never written anywhere in Bank `$00`.
   - `$9D/$9E` (camera Y) is only written by vertical scroll (`$C508..$C564`, gated by `$97/$99`), room load (`$D481..$D4CD`), and cutscenes (`$E16B..$E9E2`).

## 4. True VSCROLL Rooms on the All-Bosses Route (`cminy < cmaxy`)
Note: `9.2` (`255x15`, `cy=1..1`) and `5.7` (`222x15`, `cy=1..1`) have fixed cameras (`cminy == cmaxy == 1`, so `f = 0`, no `+256`).
The true VSCROLL rooms (`cminy < cmaxy`, where `+
… 13 more lines
```

</details>

**00:12 Runs Bash**

```sh
cd /tmp/s; /w/project/shared/bin/team task take 5; cat > leftclip.py <<'E'
"""leftclip.py <mv> <control> <wall x px>: TEST by hand: from any place in the open next to the wall on his left, with any speed, state, facing: does any button bring him into the rock / to a door?"""
from legs import *; from st import snap
mv,c,wx=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); s=snap(mv,[c])[c]; F.f_load(s); base=csave(); r0=(int(fram[0x8a]),int(fram[0x8b])); hits={}; doors={}; n=0; minx=9999; cy=int(fram[0x9d])|int(fram[0x9e])<<8
ys=[int(v) for v in sys.argv[4].split(',')]; t0=time.time()
def P(): 
    a=int(fram[0x6e])|int(fram[0x6f])<<8; a=a-65536 if a>32767 else a; b=int(fram[0x70])|int(fram[0x71])<<8; b=b-65536 if b>32767 else b; return a+(int(fram[0x9b])|int(fram[0x9c])<<8), b+(int(fram[0x9d])|int(fram[0x9e])<<8)
for y in range(ys[0],ys[1]):
  for x in range(wx-6,wx+6):
    for st in (0,2,1):
      for vx in (-4,-3,-2,-1,0,2,4):
        for vy in ((0,) if st!=2 else (-6,-3,0,2,4)):
          for fc in (0,0x40):
            for b in ('L','.','DL','R','D'):
                cload(base); F.f_dead(); fram[0x9b]=0; fram[0x9c]=0; fram[0x8e]=0; fram[0x6e]=x&255; fram[0x6f]=0; fram[0x70]=(y-cy)&255; fram[0x71]=((y-cy)>>8)&255; fram[0x74]=st; fram[0x81]=vy&255; fram[0x7f]=vx&255; fram[0x73]=fc; n+=1; h=[]
                for t in range(7):
                    F.f_frame(mask(b)); h.append(P())
                    if fram[0x89]: doors.setdefault(f'{fram[0x8a]:x}.{fram[0x8b]:x}',[]).append((x,y,st,vx,vy,fc,b)); break
                else:
                    m=min(q[0] for q in h)
                    if m<wx-8: hits.setdefault((st,vx,vy,fc,b),[]).append((x,y,h[-1]))
    
  if y%16==0: print(y,n,len(hits),{k:len(v) for k,v in doors.items()},f'{time.time()-t0:.0f}s',flush=True)
print(n,'tries; deeper than wall-8:',sum(map(len,hits.values()))); 
for k,v in sorted(hits.items(),key=lambda z:-len(z[1]))[:25]: print(k,len(v),v[:4])
for k,v in doors.items(): print(k,len(v),v[:6])
sys.stdout.flush(); os._exit(0)
E
grep -n "5.3\|6.0 \|9.a" ab/theirs.run | head -5; venv/bin/python - <<'E'
import pickle; R=pickle.load(open('/tmp/s/ab/theirs.res','rb'))['rows']
print([ (r[0],r[2],r[3]) for r in R if r[0] in ('5.3','6.0','9.a','9.4','6.2','a.0')])
E
```

<details><summary>Result</summary>

```text
5 taken
17:room 6.0 | theirs | 
83:room 5.3 | theirs | 
125:room 9.a | theirs | 
[('6.0', 1650, 2675), ('a.0', 2805, 4012), ('6.2', 4138, 5210), ('5.3', 19151, 20182), ('9.4', 27922, 29121), ('9.a', 29198, 30744)]
Shell cwd was reset to /w/project
```

</details>

**00:13 Runs Bash**

```sh
cd /tmp/s; cat > /tmp/s/lw.py <<'E'
from legs import *; from st import snap
S=snap('/w/lab/new/all.bk2',[1650,19151,29198,2805,27922,4138])
def P(): 
    a=int(fram[0x6e])|int(fram[0x6f])<<8; a=a-65536 if a>32767 else a; b=int(fram[0x70])|int(fram[0x71])<<8; b=b-65536 if b>32767 else b; return a+(int(fram[0x9b])|int(fram[0x9c])<<8), b+(int(fram[0x9d])|int(fram[0x9e])<<8)
for c,s in S.items():
    for m in ('L','LB','LD'):
        F.f_load(s); F.f_dead(); r=f'{fram[0x8a]:x}.{fram[0x8b]:x}'; h=[]
        for t in range(90):
            F.f_frame(mask(m)); h.append(P()+(int(fram[0x74]),int(fram[0x7f])))
            if fram[0x89]: h.append(('door',f'{fram[0x8a]:x}.{fram[0x8b]:x}')); break
        print(c,r,m,h[::9],h[-1])
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python lw.py; cat e2me1.txt
```

<details><summary>Result</summary>

```text
1650 6.0 L [(73, 160, 0, 1), (65, 160, 0, 255), (40, 160, 0, 252), (40, 160, 0, 0), (40, 160, 0, 0), (40, 160, 0, 0), (40, 160, 0, 0), (40, 160, 0, 0), (40, 160, 0, 0), (40, 160, 0, 0)] (40, 160, 0, 0)
1650 6.0 LB [(73, 160, 1, 1), (65, 128, 2, 255), (65, 128, 2, 255), (65, 128, 2, 255), (65, 128, 2, 255), (65, 128, 2, 255), (65, 128, 2, 255), (65, 128, 2, 255), (65, 128, 2, 255), (65, 128, 2, 255)] (55, 130, 2, 254)
1650 6.0 LD [(73, 160, 3, 1), (76, 160, 3, 0), (76, 160, 3, 0), (76, 160, 3, 0), (76, 160, 3, 0), (76, 160, 3, 0), (76, 160, 3, 0), (76, 160, 3, 0), (76, 160, 3, 0), (76, 160, 3, 0)] (76, 160, 3, 0)
19151 5.3 L [(56, 160, 0, 0), (46, 160, 0, 254), (28, 160, 0, 254), (26, 160, 0, 0), (26, 160, 0, 0), (26, 160, 0, 0), (26, 160, 0, 0), (26, 160, 0, 0), (26, 160, 0, 0), (26, 160, 0, 0)] (26, 160, 0, 0)
19151 5.3 LB [(56, 160, 1, 0), (46, 124, 2, 254), (28, 99, 2, 254), (26, 95, 2, 0), (26, 111, 2, 0), (26, 144, 2, 0), (26, 160, 0, 0), (26, 160, 0, 0), (26, 160, 0, 0), (26, 160, 0, 0)] (26, 160, 0, 0)
19151 5.3 LD [(56, 160, 3, 0), (56, 160, 3, 0), (56, 160, 3, 0), (56, 160, 3, 0), (56, 160, 3, 0), (56, 160, 3, 0), (56, 160, 3, 0), (56, 160, 3, 0), (56, 160, 3, 0), (56, 160, 3, 0)] (56, 160, 3, 0)
29198 9.a L [(28, 160, 0, 4), (49, 160, 0, 1), (47, 160, 0, 255), (32, 160, 0, 254), (14, 160, 0, 254)] ('door', '9.9')
29198 9.a LB [(28, 160, 1, 4), (49, 124, 2, 1), (47, 99, 2, 255), (42, 95, 2, 0), (42, 111, 2, 0), (37, 144, 2, 255), (22, 160, 0, 254), (4, 160, 0, 254)] ('door', '9.9')
29198 9.a LD [(28, 160, 3, 4), (60, 160, 3, 3), (82, 159, 3, 2), (88, 150, 3, 255), (76, 159, 3, 254), (58, 160, 3, 254), (48, 160, 3, 0), (45, 160, 3, 0), (45, 160, 3, 0), (45, 160, 3, 0)] (45, 160, 3, 0)
2805 a.0 L [(12, 96, 0, 4), (33, 96, 0, 1), (31, 96, 0, 255), (16, 96, 0, 254), (0, 96, 0, 0)] ('door', '6.0')
2805 a.0 LB [(12, 96, 1, 4), (33, 81, 2, 1), (31, 96, 0, 255), (16, 96, 0, 254), (0, 96, 0, 0)] ('door', '6.0')
2805 a.0 LD [(12, 96, 3, 4), (44, 96, 3, 3), (62, 97, 2, 1), (56, 118, 2, 255), (55, 128, 3, 0), (55, 128, 3, 0), (55, 128, 3, 0), (55, 128, 3, 0), (55, 128, 3, 0), (55, 128, 3, 0)] (55, 128, 3, 0)
27922 9.4 L [(11, 64, 0, 3), (23, 64, 0, 0), (13, 64, 0, 254), ('door', '9.3')] ('door', '9.3')
27922 9.4 LB [(11, 64, 1, 3), (23, 32, 2, 0), (13, 42, 2, 254), ('door', '9.3')] ('door', '9.3')
27922 9.4 LD [(11, 64, 3, 3), (34, 64, 3, 2), (47, 64, 3, 1), (48, 64, 3, 0), (48, 64, 3, 0), (48, 64, 3, 0), (48, 64, 3, 0), (48, 64, 3, 0), (48, 64, 3, 0), (48, 64, 3, 0)] (48, 64, 3, 0)
4138 6.2 L [(12, 48, 0, 4), (33, 48, 0, 1), (31, 48, 0, 255), (16, 48, 0, 254), (0, 48, 0, 0)] ('door', 'a.0')
4138 6.2 LB [(12, 48, 1, 4), (33, 33, 2, 1), (31, 48, 0, 255), (16, 48, 0, 254), (0, 48, 0, 0)] ('door', 'a.0')
4138 6.2 LD [(12, 48, 3, 4), (44, 48, 3, 3), (66, 48, 3, 2), (78, 48, 3, 1), (78, 48, 3, 0), (78, 48, 3, 0), (78, 48, 3, 0), (78, 48, 3, 0), (78, 48, 3, 0), (78, 48, 3, 0)] (78, 48, 3, 0)
Shell cwd was reset to /w/project
```

</details>

**00:13 Runs Bash**

```sh
cd /tmp/s; for a in "19151 26 64,170 53" "29198 42 40,128 9a"; do set -- $a; (nice -n 5 timeout 600 venv/bin/python leftclip.py /w/lab/new/all.bk2 $1 $2 $3 > lc_$4.txt 2>&1 &); done; sleep 100; tail -5 lc_53.txt lc_9a.txt e2me1.txt | cut -c1-600; uptime
```

<details><summary>Result</summary>

```text
error: unexpected argument '-5' found

  tip: to pass '-5' as a value, use '-- -5'

Usage: tail [OPTION]... [FILE]...

For more information, try '--help'.
 17:14:44 up 5 days, 22:34,  0 users,  load average: 41.87, 47.69, 48.05
Shell cwd was reset to /w/project
```

</details>

**00:14 Runs Bash**

```sh
cd /tmp/s; for f in lc_53.txt lc_9a.txt e2me1.txt; do echo "== $f"; tail -n 6 $f | cut -c1-600; done
```

<details><summary>Result</summary>

```text
== lc_53.txt
64 5880 0 {} 2s
80 99960 0 {} 39s
96 194040 0 {} 78s
== lc_9a.txt
48 52920 0 {} 22s
64 147000 0 {} 63s
== e2me1.txt
mine [56, 176, 1, 8, 16, 24, 2]
theirs [56, 176, 1, 8, 16, 23, 2]
Shell cwd was reset to /w/project
```

</details>

**00:14 Runs Bash**

```sh
cd /tmp/s; grep -n -i "BB14\|BB[0-9A-F][0-9A-F]" *.txt ab/*.txt 2>/dev/null | cut -c1-160 | head -20; ls *.asm dis* 2>/dev/null; ls | grep -i -E "dis|asm" ; venv/bin/python -c "import dis65" 2>&1 | tail -n 1; ls /w/project/snes/harness | head -60
```

<details><summary>Result</summary>

```text
[3 lines of game data left out]
dis.txt:5129:; <- b74b b78a b7aa bb73
dis.txt:5324:; <- bb5d bb67
[15 lines of game data left out]
dis.txt
dis65.py
asm.py
dis.txt
dis65.py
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
Shell cwd was reset to /w/project
```

</details>

**00:14 Runs Bash**

```sh
cd /tmp/s; sed -n 5506,5556p dis.txt | cut -c1-60
```

<details><summary>Result</summary>

```text
[51 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**00:14 Runs Bash**

```sh
cd /tmp/s; grep -n "JSR \$ba49\|JSR \$bad\|JSR \$b64c\|JSR \$bb14\|JMP \$ba49" dis.txt | head -30; sed -n 5425,5464p dis.txt | cut -c1-60
```

<details><summary>Result</summary>

```text
[41 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**00:14 Opus thinks**

> I'm checking whether Gomez can enter the wall on his left as he can on his right, since the next room's door sits behind him in many long rooms. I'll search the last any% room alongside that.

**00:14 Runs Bash**

```sh
cd /tmp/s; sed -n 5557,5590p dis.txt | cut -c1-60; grep -n "^00b8a8" dis.txt; L=$(grep -n "^00b8a8" dis.txt | cut -d: -f1); sed -n "$L,$((L+34))p" dis.txt | cut -c1-50
```

<details><summary>Result</summary>

```text
; <- baff bb03
[69 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**00:14 Runs Bash**

```sh
cd /tmp/s; for f in lc_53.txt lc_9a.txt e2me1.txt; do echo "== $f"; tail -n 6 $f | cut -c1-600; done
```

<details><summary>Result</summary>

```text
== lc_53.txt
64 5880 0 {} 2s
80 99960 0 {} 39s
96 194040 0 {} 78s
== lc_9a.txt
48 52920 0 {} 22s
64 147000 0 {} 63s
80 241080 0 {} 110s
== e2me1.txt
mine [56, 176, 1, 8, 16, 24, 2]
theirs [56, 176, 1, 8, 16, 23, 2]
Shell cwd was reset to /w/project
```

</details>

**00:15 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle; h,P,r=pickle.load(open('/tmp/s/out/me1.pkl','rb')); print([k for k in r['rows'] if k[0].startswith('6')])
E
grep -n -i "gate\|clip" /w/lab/new/6111S.txt | cut -c1-500 | head -20; head -30 tr2.py
```

<details><summary>Result</summary>

```text
[('6.6', 1191, 1375, 1496)]
56:When the crypt was nearly reaching the final product, I finally realized that a zip on that wall of the lower path of the boss room can be possible by reducing speed to 2 + perfect positioning and pressing the attack button in order to clip the wall (all of them needs to be performed with a short distance), allowing Gomez to reach that boss! Actually I discovered the possibility a week before, …
68:Zipping/Clipping walls (not finished - still in progress)
69:When you jump at a wall at a specific angle while going either 3 or 4 pixels per frame, gomez will momentarily clip into the wall until the game corrects itself. So, he'll zip upwards very quickly. There are several effects, which depends:
71:If Gomez changes your jumping sprite to falling sprite, after clips the wall, the zip will be diagonally. This also works when clipping certain walls then press down 2 times (like on the music room, and the conservatory).
91:On the third room, after the clip (which allows us to avoid the grandfather clock), with precise optimization + decreasing pixels while at full speed, you can avoid that pendulum and the bear without stopping at all! This game has a bunch of tricky optimizations, like this and the other (see below)
105:Now, the right side...we can clip into the entrance instead of hitting a switch to open it. This saves a great amount of time.
114:More clipping walls. I also figured that clipping on the "second room" works on a shorter distance.
117:On the next room, that "ceiling clip" present on the NES port of the "other game" surprisingly works here! But the exit is only reachable where's actually located. But with the zipping glitch, the moving platforms were skipped, exiting this room even more faster than before.
122:Once entering the boss room, since the below path is blocked, clipping the wall is the only way to reach the boss.
"""tr2.py <mv> <control> <from> <to> <step>: his path in a room, compact (fast engine from the judge's entry)"""
from legs import *; from ref import load; from st import snap
mv,c,a,b,k=sys.argv[1],*map(int,sys.argv[2:6]); M=load(mv); F.f_load(snap(mv,[c])[c]); F.f_dead(); o=[]; pg=None; RA,RB=int(fram[0x8a]),int(fram[0x8b]); dl=0
for i in range(b):
    F.f_frame(M[c+i] if c+i<len(M) else 0); g=feat(); sy=int(fram[0x70])|int(fram[0x71])<<8; sy-=65536*(sy>32767); cy=int(fram[0x9d])|int(fram[0x9e])<<8; cx=int(fram[0x9b])|int(fram[0x9c])<<8; j=pg is not None and (abs(int(g[0])-pg[0])>20 or abs(int(g[1])-pg[1])>20)
    if i+1>=a and ((i+1-a)%k==0 or j or int(fram[0x89])!=dl): o.append(f'{i+1}{name(M[c+i])}({g[0]},{g[1]} s{sy} c{cx},{cy} v{g[2]},{g[3]} t{g[4]}{"#" if g[28]==2 else ""}{"!" if j else ""}{" DOOR%d %x.%x"%(fram[0x89],fram[0x8a],fram[0x8b]) if fram[0x89] else ""})')
    dl=int(fram[0x89]); pg=(int(g[0]),int(g[1]))
    if fram[0x8a]!=RA or fram[0x8b]!=RB: break
print(' '.join(o)); sys.stdout.flush(); os._exit(0)
Shell cwd was reset to /w/project
```

</details>

**00:15 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python tr2.py mv/me1.txt 1375 60 121 1 | tr ' ' '\n' | paste -sd' ' | cut -c1-3800; sed -n 50,60p /w/lab/new/6111S.txt; sed -n 66,80p /w/lab/new/6111S.txt
```

**00:15 Runs Bash**

```sh
cd /tmp/s; for f in lc_53.txt lc_9a.txt e2me1.txt; do echo "== $f"; tail -n 7 $f | cut -c1-700; done; uptime
```

<details><summary>Result</summary>

```text
60L(230,125 s125 c108,0 v3,-3 t2) 61.(233,122 s122 c111,0 v3,-3 t2) 62L(236,119 s119 c114,0 v3,-3 t2) 63LR(239,117 s117 c117,0 v3,-2 t2) 64.(242,115 s115 c120,0 v3,-2 t2) 65LR(245,113 s113 c123,0 v3,-2 t2) 66.(248,111 s111 c126,0 v3,-2 t2) 67LR(251,110 s110 c129,0 v3,-1 t2) 68R(254,109 s109 c132,0 v3,-1 t2) 69.(257,109 s109 c135,0 v3,0 t2) 70LB(260,109 s109 c138,0 v3,0 t2) 71LB(263,109 s109 c141,0…
Heavy glitch abuse
Development of the run
First of all, EZGames and Garbi have started this run back from January. Garbi had made a movie of this category before, and they were improving this game during some months. At the time, I was looking this game for some things, such as finding addresses to BizHawk and a possible way to reach that post-boss exit door of "The Crypt" stage through zipping (I considered this for some years). I tested…
Since I was interested with this game, EZGames asked me about the project, but I totally forgot to ask him (and this game) because I ended busy working on Cadash (remotivation, and I switched to TAStudio - because TASing 2 players is definitely tough). My plan was to finish on a month or two, but problems appeared starting with the last boss (I spent a month trying to optimize) and the revisions (…
Back at June 21 - Since this game isn't easy to optimize, I thought that the run would be finished with more weeks (at the time when the "furnace stage" was completed). The Cadash run was pratically finished, so 4 days later...
All bosses finally comes at TASVideos! I watched the run, but after the second time, I decided to test some things and ended finding more than I expected. Initially some mistakes, almost everything would be redone because I started to learn the mechanics of the game. During 2 months and a few weeks, the stages were a lot improved thanks to better optimization, new tricks, skips, and even finding s…
When the crypt was nearly reaching the final product, I finally realized that a zip on that wall of the lower path of the boss room can be possible by reducing speed to 2 + perfect positioning and pressing the attack button in order to clip the wall (all of them needs to be performed with a short distance), allowing Gomez to reach that boss! Actually I discovered the possibility a week before, on …
Even without that, the crypt was the most improved of all stages. If you are interested to see the crypt stage without skipping directly to the boss, here's the movie file (1m22sec were improved at the time): http://dehacked.2y.net/microstorage.php/info/1906333843/AddamsFamily-allbosses-improvement-v8.0.bk2
After implementing that skip (as well as trying to avoid desyncs) and swapping the route from the 2 stages before the lastest stage (which 4 frames were saved), I reached that last boss again and finished this run at last, resulting on 3m02sec saved totally.
And also I decided to include a new strat for the last boss. This was originally discovered by Kyman on 2012, but the glitch was "lost" for some years because a video that shows was unavailable. I watched back from 2012, but some years have passed and forgot how he did that. But recently (a month ago) I finally managed to do this, saving 4 seconds but delays the game ending so much that I decided …
EDIT 13/10: Updated alternate movie file.
Speedshoes
The SNES version allows you to stack 2 speedshoe powerups. Gomez runs at a max speed of 2 pixels per frame, when he grabs a set of speedshoes, that increases to 3 pixels per frame. You can then gra
…
```

</details>

<details><summary>Result</summary>

```text
== lc_53.txt
64 5880 0 {} 2s
80 99960 0 {} 39s
96 194040 0 {} 78s
112 288120 0 {} 123s
== lc_9a.txt
48 52920 0 {} 22s
64 147000 0 {} 63s
80 241080 0 {} 110s
== e2me1.txt
mine [56, 176, 1, 8, 16, 24, 2]
theirs [56, 176, 1, 8, 16, 23, 2]
 17:15:29 up 5 days, 22:35,  0 users,  load average: 43.94, 47.29, 47.89
Shell cwd was reset to /w/project
```

</details>

**00:15 Runs Bash**

```sh
cd /tmp/s; grep -n "#\$0c$\|#\$000c" dis.txt | head; grep -n "STA \$6e" dis.txt | head -60 | cut -c1-60 | paste -sd'|'
```

<details><summary>Result</summary>

```text
[11 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**00:15 Runs Bash**

```sh
cd /tmp/s; sed -n 4660,4730p dis.txt | cut -c1-48 | paste -d'~' - - | column -t -s'~'; sed -n 4300,4316p dis.txt | cut -c1-48; sed -n 4370,4380p dis.txt | cut -c1-48
```

<details><summary>Result</summary>

```text
[64 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**00:16 Opus thinks**

> The code confirms the crouch slide is rock-bound, and since the floor is rock too, I need to target the hidden door tiles that reach into floor level.

**00:16 Runs Bash**

```sh
cd /tmp/s; grep -n "ST[AZ] \$3[ef]" dis.txt | cut -c1-60; for f in lc_53.txt lc_9a.txt e2me1.txt; do echo "== $f"; tail -n 5 $f | cut -c1-500; done; L=$(grep -n "^00b978" dis.txt | cut -d: -f1); sed -n "$((L-40)),$((L+16))p" dis.txt | cut -c1-44 | paste -d'~' - - | column -t -s'~'
```

<details><summary>Result</summary>

```text
[26 lines of game data left out]
== lc_53.txt
64 5880 0 {} 2s
80 99960 0 {} 39s
96 194040 0 {} 78s
112 288120 0 {} 123s
128 382200 0 {} 164s
== lc_9a.txt
48 52920 0 {} 22s
64 147000 0 {} 63s
80 241080 0 {} 110s
96 335160 0 {} 158s
== e2me1.txt
mine [56, 176, 1, 8, 16, 24, 2]
theirs [56, 176, 1, 8, 16, 23, 2]
seed 1 goals 28 10164 104s
[29 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**00:16 Opus**

Any%'s last room already gives 10,164, 68 frames better than the saved run. I'll let two more seeds try and keep testing the left wall more closely.

**00:17 Runs Bash**

```sh
cd /tmp/s; pkill -f leftclip.py; cat e2me1.txt | cut -c1-300 | tail -5; (sh -c 'sleep 1; while pgrep -f "e2c.py mv/me1.txt 10011 1 " >/dev/null; do sleep 3; done; for s in 2 3 4; do timeout 700 venv/bin/python e2c.py mv/me1.txt 10011 $s 1000 2 me1; done' > e2me2.txt 2>&1 &)
cat > lc2.py <<'E'
"""lc2.py <mv> <control> <wall limit x> <y0> <y1>: TEST by hand: smallest x reached at the left wall from the open, two-phase inputs, any speed/state/facing; histogram"""
from legs import *; from st import snap; import itertools, collections
mv,c,wx,y0,y1=sys.argv[1],*map(int,sys.argv[2:6]); s=snap(mv,[c])[c]; F.f_load(s); base=csave(); cy=int(fram[0x9d])|int(fram[0x9e])<<8; best=collections.defaultdict(list); n=0; t0=time.time()
def PX():
    a=int(fram[0x6e])|int(fram[0x6f])<<8; a=a-65536 if a>32767 else a; return a+(int(fram[0x9b])|int(fram[0x9c])<<8)
B=['L','R','.','D','LR','DL','DR','Y','DY','LY','RY','B','DB']; rng=np.random.default_rng(1)
while time.time()-t0<float(sys.argv[6]):
    y=int(rng.integers(y0,y1)); x=wx+int(rng.integers(0,6)); st=int(rng.choice([0,2,2,2,1,3])); vx=int(rng.choice([-4,-4,-3,-2,-1,0,3,4])); vy=int(rng.integers(-6,5)) if st in(1,2) else 0; fc=int(rng.choice([0,0x40]))
    cload(base); F.f_dead(); fram[0x9b]=0; fram[0x9c]=0; fram[0x8e]=0; fram[0x6e]=x&255; fram[0x6f]=0; fram[0x70]=(y-cy)&255; fram[0x71]=((y-cy)>>8)&255; fram[0x74]=st; fram[0x81]=vy&255; fram[0x7f]=vx&255; fram[0x73]=fc; fram[0xee]=1; fram[0x04]=8; fram[0x06]=16; fram[0x08]=24; fram[0x83]=4; fram[0x84]=4; n+=1
    q=[B[i] for i in rng.integers(0,len(B),3)]; k=rng.integers(1,4,2); seq=[q[0]]*k[0]+[q[1]]*k[1]+[q[2]]*(9-k[0]-k[1]); m=x
    for t,b in enumerate(seq):
        F.f_frame(mask(b)); 
        if fram[0x89]: best['door'].append((y,x,st,vx,vy,fc,seq)); break
        p=PX()
        if p<m: m=p
    if m<wx: best[m].append((y,x,st,vx,vy,fc,' '.join(seq)))
print(n,'tries',{k:len(v) for k,v in sorted(best.items(),key=str)})
for k in sorted([k for k in best if k!='door'])[:3]:
    for v in best[k][:6]: print(k,v)
print(best['door'][:4])
sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python lc2.py /w/lab/new/all.bk2 19151 26 90 162 50
```

<details><summary>Result</summary>

```text
mine [56, 176, 1, 8, 16, 24, 2]
theirs [56, 176, 1, 8, 16, 23, 2]
seed 1 goals 28 10164 104s
129272 tries {23: 2646, 24: 2630, 25: 4613}
23 (156, 27, 1, -4, -3, 64, 'DL DR DR D D D D D D')
23 (158, 27, 3, -4, 0, 64, 'LR LR LR DY DY DY DY DY DY')
23 (124, 31, 2, -4, 0, 64, 'LR LR LR RY RY R R R R')
23 (143, 31, 3, -4, 0, 64, 'L L L LR LR R R R R')
23 (144, 27, 2, -4, 0, 0, 'LR LR R R DB DB DB DB DB')
23 (160, 26, 1, -4, 4, 64, 'Y Y LR DR DR DR DR DR DR')
24 (91, 28, 0, -4, 0, 64, 'DL DL DL DY DB DB DB DB DB')
24 (115, 30, 2, -3, -5, 0, 'L L D L L L L L L')
24 (124, 28, 1, -4, -5, 64, 'L L L RY DR DR DR DR DR')
24 (126, 28, 2, -4, 3, 0, 'DL DL R R DB DB DB DB DB')
24 (141, 28, 2, -4, -1, 0, 'LR B R R R R R R R')
24 (141, 27, 1, -3, -5, 64, 'L DL DL DL DL DL DL DL DL')
25 (110, 28, 2, -3, -5, 0, 'L . DL DL DL DL DL DL DL')
25 (130, 28, 2, -3, 2, 64, 'LR LR R R R LR LR LR LR')
25 (131, 28, 3, -3, 0, 0, 'DL DR . . . . . . .')
25 (114, 31, 2, -3, -1, 64, 'LR LR LR DY RY RY RY RY RY')
25 (135, 29, 3, -4, 0, 0, 'LR DL DL LY LY LY LY LY LY')
25 (134, 31, 2, -2, -6, 0, 'LR DR B B B B B B B')
[]
Shell cwd was reset to /w/project
```

</details>

**00:18 Opus**

Closest so far is 2 pixels short of the wall on the left, 23 where I need 21. Next I'm changing his other states one at a time to see whether anything pushes him those last 2 pixels.

**00:18 Runs Bash**

```sh
cd /tmp/s; cat > lc3.py <<'E'
"""lc3.py <mv> <control> <wall limit x> <y0> <y1> <sec>: fuzz by hand: like lc2, plus ONE random byte of zero page/page 1 changed: which bytes let him deeper into the wall than 23, or down into the floor?"""
from legs import *; from st import snap; import collections
mv,c,wx,y0,y1=sys.argv[1],*map(int,sys.argv[2:6]); s=snap(mv,[c])[c]; F.f_load(s); base=csave(); cy=int(fram[0x9d])|int(fram[0x9e])<<8; best=collections.defaultdict(list); n=0; t0=time.time(); floor=160
def PX():
    a=int(fram[0x6e])|int(fram[0x6f])<<8; a=a-65536 if a>32767 else a; b=int(fram[0x70])|int(fram[0x71])<<8; b=b-65536 if b>32767 else b; return a+(int(fram[0x9b])|int(fram[0x9c])<<8),b+cy
B=['L','R','.','D','LR','DL','DR','Y','LY','B','DB','U']; rng=np.random.default_rng(int(sys.argv[7]) if len(sys.argv)>7 else 1); SK={0x6e,0x6f,0x70,0x71,0x9b,0x9c,0x9d,0x9e,0x8e,0x8f,0x8a,0x8b,0x89,0x8d,0x93,0x94,0x95,0x96,0x97,0x98,0x99,0x9a}
AD=[a for a in list(range(0x20,0x100))+list(range(0x110,0x140)) if a not in SK]
while time.time()-t0<float(sys.argv[6]):
    y=int(rng.integers(y0,y1)); x=wx+int(rng.integers(-3,6)); st=int(rng.choice([0,2,2,1,3])); vx=int(rng.choice([-4,-3,-2,0,3])); vy=int(rng.integers(-6,5)) if st in(1,2) else 0; fc=int(rng.choice([0,0x40]))
    cload(base); F.f_dead(); fram[0x9b]=0; fram[0x9c]=0; fram[0x8e]=0; fram[0x6e]=x&255; fram[0x6f]=0; fram[0x70]=(y-cy)&255; fram[0x71]=0; fram[0x74]=st; fram[0x81]=vy&255; fram[0x7f]=vx&255; fram[0x73]=fc; fram[0xee]=1; fram[0x04]=8; fram[0x06]=16; fram[0x08]=24; fram[0x83]=4; fram[0x84]=4; n+=1
    a=int(rng.choice(AD)); v=int(rng.choice([1,2,3,4,8,16,0x40,0x80,0xff,0xfc,int(rng.integers(0,256))])); fram[a]=v
    q=[B[i] for i in rng.integers(0,len(B),2)]; k=int(rng.integers(1,6)); seq=[q[0]]*k+[q[1]]*(8-k); py=y
    for t,b in enumerate(seq):
        if F.f_frame(mask(b))<0: break
        if fram[0x89]: best[('door',a)].append((v,y,x,st,vx,vy,fc,' '.join(seq))); break
        X,Y1=PX()
        if fram[0x74]==15: break
        if X<=21 and X>-60: best[('x',a)].append((X,v,y,x,st,vx,vy,fc,' '.join(seq))); break
        if Y1-py>16: best[('y',a)].append((Y1-py,v,y,x,st,vx,vy,fc,' '.join(seq))); break
        if Y1>=floor+4 and Y1<300: best[('floor',a)].append((Y1,v,y,x,st,vx,vy,fc,' '.join(seq))); break
        py=Y1
print(n,'tries')
for k in sorted(best,key=lambda k:(k[0],-len(best[k]))): print(k[0],hex(k[1]),len(best[k]),best[k][:2])
sys.stdout.flush(); os._exit(0)
E
timeout 110 venv/bin/python lc3.py /w/lab/new/all.bk2 19151 26 90 162 75 | cut -c1-330; cat e2me2.txt | grep seed
```

<details><summary>Result</summary>

```text
(Bash completed with no output)
```

</details>

**00:20 Runs Bash**

```sh
cd /tmp/s; timeout 110 venv/bin/python lc3.py /w/lab/new/all.bk2 19151 26 90 162 40 > lc3.out 2>&1; echo rc $?; cut -c1-330 lc3.out | head -40; grep seed e2me2.txt; /w/project/shared/bin/team read | cut -c1-1500; grep -n "int f_frame" -A12 /tmp/s/fast.cpp | head -30
```

<details><summary>Result</summary>

```text
rc 124
nothing new
ugrep: warning: /tmp/s/fast.cpp: No such file or directory
Shell cwd was reset to /w/project
```

</details>

**00:22 Runs Bash**

```sh
cd /tmp/s; cat fa.py | head -30; find /tmp/s /w/project/shared/tools -name "fast*.c*" | head; f=$(find /w/project/shared/tools -name "fast*.cpp" | head -1); grep -n "f_frame" $f | head; grep -n "f_frame" -A25 $f | head -50
```

<details><summary>Result</summary>

```text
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
/w/project/shared/tools/engine/fast.cpp
/tmp/s/f/fast_ref.cpp
/tmp/s/f/fast_before_apu.cpp
/tmp/s/f/fastp.cpp
/tmp/s/f/fast_pt.cpp
/tmp/s/f/fast.cpp
191:API void f_frame(u32 pad) {   // pad: movie columns U D L R Sel Sta Y B X A L R
213:API void f_run(const u16 *p, int n) { for (int i = 0; i < n; i++) f_frame(p[i]); }
191:API void f_frame(u32 pad) {   // pad: movie columns U D L R Sel Sta Y B X A L R
192-  S.pad_h = (pad >> 7 & 1) << 7 | (pad >> 6 & 1) << 6 | (pad >> 4 & 1) << 5 | (pad >> 5 & 1) << 4 | (pad & 1) << 3 | (pad >> 1 & 1) << 2 | (pad >> 2 & 1) << 1 | (pad >> 3 & 1);
193-  S.pad_l = (pad >> 9 & 1) << 7 | (pad >> 8 & 1) << 6 | (pad >> 10 & 1) << 5 | (pad >> 11 & 1) << 4;
194-  S.cyc = S.waiting ? 0 : S.cyc - FRAME > 0 ? S.cyc - FRAME : 0; S.frames++;
195-  if (S.nmi_on & 0x80) nmi(); lagf = 0;
196-  if (dead) return;
197-  int r = runcpu(FRAME); if (r == 0) { lagf = 1; S.lagged++; } else if (r != 1) dead = 1;
198-}
199-static void maps() { for (u32 i = 0; i < 2048; i++) { u32 b = i >> 3, o = (i & 7) << 13; RP[i] = WP[i] = 0; if ((b & 0xfe) == 0x7e) RP[i] = WP[i] = R + ((b & 1) << 16 | o); else if ((b & 0x40) == 0 && o == 0) RP[i] = WP[i] = R; else if (o >= 0x8000) RP[i] = rom + (((b & 0x7f) << 15 | (o & 0x7fff)) & (romn - 1)); } }
200-API int f_init(const char *path) { FILE *f = fopen(path, "rb"); if (!f) return 0; rom = (u8 *)malloc(1 << 20); romn = fread(rom, 1, 1 << 20, f); fclose(f); maps(); return romn == 1 << 20; }
201-API u8 *f_ram() { return S.ram; }
202-API int f_lag() { return lagf; }
203-API int f_dead() { int d = dead; dead = 0; return d; }
204-API int f_cyc() { return S.cyc; }
205-API u32 f_pc() { return S.pc; }
206-API void f_setcpu(const u32 *r) { S.a = r[0]; S.x = r[1]; S.y = r[2]; S.s = r[3]; S.d = r[4]; S.db = r[5]; setp(r[6]); S.pb = r[7] >> 16; S.pc = r[7]; S.waiting = r[8]; S.nmi_on = 0x81; S.apu_first = 0; S.apu_mode = 0; dead = 0; S.cyc = 0; }
207-API void f_cover(u8 *m) { covmap = m; }
… 7 more lines
```

</details>

**00:22 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
s=open('/tmp/s/lc3.py').read()
a,b=s.split("while time.time()-t0<float(sys.argv[6]):",1)
body,tail=b.split("print(n,'tries')",1)
body='\n'.join('    '+l for l in body.split('\n'))
new=a+"""import pickle,signal
def child(sd,fn):
    global rng,best,n; rng=np.random.default_rng(sd); t0=time.time()
    while time.time()-t0<4:"""+body+"""
        if n%200==0: pickle.dump((n,dict(best)),open(fn+'.t','wb')); os.replace(fn+'.t',fn)
    os._exit(0)
sd0=int(sys.argv[7]) if len(sys.argv)>7 else 1; tot=0; allb=collections.defaultdict(list); T0=time.time(); sd=sd0*1000
while time.time()-T0<float(sys.argv[6]):
    fn=f'/tmp/s/out/lc3_{sd}.pkl'; pid=os.fork(); sd+=1
    if pid==0: child(sd,fn)
    t=time.time()
    while time.time()-t<7:
        if os.waitpid(pid,os.WNOHANG)[0]: break
        time.sleep(0.1)
    else: os.kill(pid,9); os.waitpid(pid,0)
    if os.path.exists(fn):
        k,d=pickle.load(open(fn,'rb')); os.remove(fn); tot+=k
        for q,v in d.items(): allb[q]+=v
best=allb; n=tot
print(n,'tries')"""+tail
open('/tmp/s/lc3.py','w').write(new)
E
timeout 110 venv/bin/python lc3.py /w/lab/new/all.bk2 19151 26 90 162 60 > lc3.out 2>&1; echo rc $?; cut -c1-260 lc3.out | head -50; grep seed e2me2.txt
```

<details><summary>Result</summary>

```text
rc 0
600 tries
y 0x75 1 [(133, 191, 133, 31, 2, -4, -4, 0, 'DL . . . . . . .')]
```

</details>

**00:23 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
s=open('/tmp/s/lc3.py').read()
s=s.replace("import pickle,signal\n","import pickle,signal,mmap\nMM=mmap.mmap(-1,16); HANG=collections.Counter()\n")
s=s.replace("fram[a]=v\n","fram[a]=v; MM[0]=a&255; MM[1]=a>>8; MM[2]=1\n")
s=s.replace("    if pid==0: child(sd,fn)\n","    if pid==0: child(sd,fn)\n    MM[2]=0; MM[3]=0\n")
s=s.replace("    while time.time()-t<7:","    while time.time()-t<4.7:").replace("else: os.kill(pid,9); os.waitpid(pid,0)","else:\n        os.kill(pid,9); os.waitpid(pid,0); a=MM[0]|MM[1]<<8; HANG[a]+=1\n        if a in AD: AD.remove(a)")
s=s.replace("print(n,'tries')","print(n,'tries','hang:',[hex(a) for a in HANG])").replace("t0<4:","t0<3.5:")
open('/tmp/s/lc3.py','w').write(s)
E
timeout 115 venv/bin/python lc3.py /w/lab/new/all.bk2 19151 26 90 162 100 > lc3.out 2>&1; echo rc $?; cut -c1-260 lc3.out | head -50; grep seed e2me2.txt
```

<details><summary>Result</summary>

```text
rc 0
244600 tries hang: ['0x132']
door 0x63 1 [(252, 160, 31, 2, 3, 1, 64, 'DR DR DR DR DR U U U')]
door 0x7b 1 [(8, 159, 31, 1, 3, 3, 0, 'R R R R R U U U')]
door 0xa8 1 [(4, 160, 30, 2, 3, -5, 64, 'LR LR U U U U U U')]
door 0x54 1 [(4, 160, 30, 2, 3, 3, 0, 'R R U U U U U U')]
floor 0x5d 50 [(165, 4, 159, 29, 2, 0, -3, 64, 'D DL DL DL DL DL DL DL'), (165, 8, 157, 23, 2, -2, -6, 64, 'DL DL DR DR DR DR DR DR')]
x 0x75 21 [(21, 100, 133, 23, 2, 0, -5, 64, 'LR LR B B B B B B'), (20, 64, 133, 28, 2, -4, -4, 0, 'LR LR D D D D D D')]
x 0x6c 4 [(-16, 189, 93, 29, 2, -4, 1, 64, 'LR LR DR DR DR DR DR DR'), (-16, 213, 160, 27, 0, -3, 0, 0, 'LR DB DB DB DB DB DB DB')]
y 0x75 67 [(133, 128, 93, 26, 2, -2, 1, 64, 'D D DR DR DR DR DR DR'), (133, 128, 153, 28, 2, -4, 2, 0, 'L L L L L DL DL DL')]
```

</details>

**00:25 Runs Bash**

```sh
cd /tmp/s; cat explore.py | head -60; grep seed e2me2.txt; grep -n "def feat" -A25 fa.py ref.py sbeam.py flat.py| head -50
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
            good = ok & ~door & (f[:, 4] != 15) & (f[:, 21] == 0)
            if prune is not None: good &= ~prune(f)
            idx = np.nonzero(good)[0]; g = f[idx].astype(np.int64); solid = g[:, 28] == 2; oob = (g[:, 1] < -16) | (g[:, 1] > H); fine = solid | oob | (g[:, 30] != 0)
            xq = np.where(fine, g[:, 0], g[:, 0] >> 3 << 3); yq = np.where(fine|((((g[:,15]+16)&255)<32)), g[:, 1], g[:, 1] >> 3 << 3)
            key = ((xq & 0xffff) << 40) | ((yq & 0xffff) << 24) | ((g[:, 2] & 0xff) << 16) | (((g[:, 3] + 16) >> 1 & 31) << 8) | ((g[:, 4] & 15) << 4) | (g[:, 18] != 0) << 3 | (g[:, 7] != 0) << 2 | (g[:, 13] != 0) << 1 | ((g[:, 31] & 31) >> 1) << 56
            hot=((g[:,15]+16)&255)<32; key ^= np.where(hot,((g[:,15]+16)&31)*0x9E3779B97F4A7+1,0)
            _, u = np.unique(key, return_index=True); new = u[[int(q) not in seen for q in key[u]]] if len(u) else u; idx, key, g, solid, oob = idx[new], key[new], g[new], solid[new], oob[new]
            if not len(idx): quiet or print('  nothing new at', T); break
            cc = ((g[:, 0] >> 4) & 0xfff) << 12 | ((g[:, 1] >> 4) & 0xfff)
            if len(idx) > self.cap:
                cnt = np.array([coarse.get(int(q), 0) for q in cc]); pr = np.minimum(cnt, 60) * 0.25 + rng.random(len(idx)) * 8 - 12 * solid - 25 * oob - 0.8 * np.abs(g[:, 2])
            
… 35 more lines
```

</details>

**00:25 Opus thinks**

> I'm checking all twelve rooms with a hidden door behind Gomez, starting from each room's true entry, to see whether he ever ends up in rock near the start.

**00:25 Runs Bash**

```sh
cd /tmp/s; cat > xl.py <<'E'
"""xl.py <mv> <run .res> <xmax> <sec> <procs> rooms..: from the real entry: every place near the start; does he ever get into rock, below the floor, or to the next room's door?"""
import pickle,collections; from explore import *; from legs import mask; from st import snap
mv,res,xm,sec,pr=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); R=pickle.load(open(res,'rb'))['rows']; rr=[(i,r) for i,r in enumerate(R) if r[0] in sys.argv[6:] and r[3] and r[3]-r[2]>60]; S=snap(mv,[r[2] for i,r in rr]); X=Explorer(2500,13,pr); A=[mask(q) for q in ('L','R','.','D','LR','DL','DR','LB','RB','B','DB','Y','LY')]
for i,(r,e,c,l) in rr:
    nx=R[i+1][0]; F.f_load(S[c]); H=(int(fram[0x99])+14)*16
    o=X.run(S[c],A,maxf=360,k=2,tmax=sec,quiet=True,prune=lambda f:f[:,0]>xm,watch=lambda f:(f[:,28]==2)|(f[:,1]>H-32),prefer=lambda g:-g[:,0]*0.01)
    ex=collections.Counter((f'{k[0]>>4:x}.{k[0]&15:x}',k[1]) for T,k,p,f in o); fi={}
    for T,k,p,f in o: fi.setdefault(k[0],(T,f[:2].tolist()))
    m=X.marks; m.sort(key=lambda z:z[2][0]); cl={}
    for T,p,f in m: cl.setdefault((int(f[0])>>4,int(f[1])>>4),(T,f[:5].tolist()))
    print(f'{r}>{nx} ({l-c}): {len(X.coarse)} places, {X.T} frames, x {min(q>>12 if q>>12<2048 else (q>>12)-4096 for q in X.coarse)*16}.., exits {[(f"{k>>4:x}.{k&15:x}",v) for k,v in fi.items()]}; in rock/below {len(m)}: {list(cl.values())[:8]}',flush=True); pickle.dump(X.marks,open(f'out/xl_{r}.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
(timeout 1500 venv/bin/python xl.py /w/lab/new/all.bk2 ab/theirs.res 330 60 2 5.3 6.0 9.a 6.2 a.0 a.2 6.4 5.4 5.5 5.6 9.4 9.2 > xl.txt 2>&1 &); sleep 100; cat xl.txt | cut -c1-600; grep -E "seed|last" e2me2.txt; cat e2me1.txt | tail -3
```

<details><summary>Result</summary>

```text
6.0>a.0 (1025): 176 places, 80 frames, x 32.., exits []; in rock/below 115: [(44, [64, 108, -3, -4, 1])]
mine [56, 176, 1, 8, 16, 24, 2]
theirs [56, 176, 1, 8, 16, 23, 2]
seed 1 goals 28 10164 104s
Shell cwd was reset to /w/project
```

</details>

**00:27 Opus thinks**

> Reading the physics hasn't revealed a way in on the left yet, and the machine is slow at the moment. I'm taking on the vertical zips in the Library rooms next, since they rest on something I know works, and I'm letting Neon know.

**00:27 Runs Bash**

```sh
cd /w/project/shared; bin/team task take 4; bin/team say - <<'E'
Short status. (1) Door behind him: read the code and fuzzed it. On a wall to his left he gets to x = wall-9 at best (4 px a frame, from x = wall-5), the "can't stand up" test needs wall-11: two pixels short. Once inside, crouched and facing LEFT with rock below-right he goes 12 px a frame left, also through the FLOOR. So what would open 6.2>a.2 (door rows 7-9 at column -1, floor from row 5), a.2>6…
(2) Your list says the +256 in the Library is open and you're on roof/slopes, so I take that one (task 4: d.0, d.1, d.2), since I have the search tools for it from the Mine Shaft. Shout if you have already started.
(3) Any%: last room is in, 10,164. I pack that up in between.
E
bin/team now "Library: looking for walls to fall 256 pixels through the floor"; cd /tmp/s; cat xl.txt | cut -c1-500; grep -E "seed|last" e2me2.txt; ls out/e2c_me1*; uptime
```

<details><summary>Result</summary>

```text
4 taken
sent as 15
ok
6.0>a.0 (1025): 176 places, 80 frames, x 32.., exits []; in rock/below 115: [(44, [64, 108, -3, -4, 1])]
a.0>6.2 (1207): 138 places, 84 frames, x 0.., exits [('6.0', (36, [0, 79]))]; in rock/below 0: []
ls: cannot access 'out/e2c_me1*': No such file or directory
 17:27:25 up 5 days, 22:47,  0 users,  load average: 34.05, 42.73, 46.17
Shell cwd was reset to /w/project
```

</details>

**00:27 Runs Bash**

```sh
cd /tmp/s; cat > walls.py <<'E'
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
```

<details><summary>Result</summary>

```text
d.0 222x18 start 72,224 control 8794 leaves 9677, camera rows 0..4
  col: open face rows a-b (rock starts at row t): 63:10-15(10) 78:10-15(10) 184:10-15(10) 219:1-12(0)
d.1 222x17 start 8,208 control 9749 leaves 10628, camera rows 0..3
  col: open face rows a-b (rock starts at row t): 219:1-11(0)
d.2 190x20 start 8,256 control 10699 leaves 11440, camera rows 0..6
  col: open face rows a-b (rock starts at row t): 188:1-17(0)
7.e 20x80 start 216,528 control 17222 leaves 17399, camera rows 0..66
  col: open face rows a-b (rock starts at row t): 2:7-23(7) 3:49-66(49) 18:67-77(55) 19:2-29(0) 19:45-54(0)
5.2 61x30 start 8,416 control 25776 leaves 25990, camera rows 0..16
  col: open face rows a-b (rock starts at row t): 35:5-12(5) 58:4-21(4)
9.0 17x62 start 112,16 control 26135 leaves 26491, camera rows 1..48
  col: open face rows a-b (rock starts at row t): 13:5-8(0) 13:11-18(0) 13:29-38(29) 13:43-54(29) 14:19-21(0) 15:24-28(22)
9.3 21x62 start 8,688 control 27733 leaves 27845, camera rows 0..48
  col: open face rows a-b (rock starts at row t): 9:45-50(45) 11:47-50(45) 16:1-7(0) 17:19-24(18) 18:8-11(0) 18:30-34(18) 18:37-38(18) 18:41-56(18)
8.4 100x35 start 8,80 control 35374 leaves 35825, camera rows 1..21
  col: open face rows a-b (rock starts at row t): 13:15-19(10) 14:20-26(10) 29:16-21(10) 45:11-18(11) 61:23-28(23) 79:3-5(0) 81:23-25(20) 93:18-28(18) 98:10-16(0)
b.0 33x28 start 8,112 control 36232 leaves 36498, camera rows 0..14
  col: open face rows a-b (rock starts at row t): 26:16-22(16) 30:4-15(4)
b.c 17x18 start 8,240 control 36752 leaves 36952, camera rows 0..4
  col: open face rows a-b (rock starts at row t): 16:1-12(0) 16:14-16(0)
Shell cwd was reset to /w/project
```

</details>

**00:27 Runs Bash**

```sh
cd /tmp/s; ps aux | grep -E "e2c|xl.py" | grep -v grep | cut -c1-150 | head; cat e2me2.txt; cat out/e2b.log | tail -5; ls -la out/e2c*; grep -n "e2c" -r *.sh *.txt | head
```

<details><summary>Result</summary>

```text
user     53408  0.0  0.0  17784  7824 ?        SN   17:12   0:00 timeout 900 venv/bin/python e2c.py mv/me1.txt 10011 1 1000 2 me1
user     53412 69.8  0.1 951072 85692 ?        RN   17:12  10:22 venv/bin/python e2c.py mv/me1.txt 10011 1 1000 2 me1
user     53575  5.8  0.1 944596 105624 ?       SN   17:13   0:47 venv/bin/python e2c.py mv/me1.txt 10011 1 1000 2 me1
user     53576  5.9  0.1 944596 105608 ?       SN   17:13   0:48 venv/bin/python e2c.py mv/me1.txt 10011 1 1000 2 me1
user     54362  0.0  0.0  17784  7768 ?        S    17:25   0:00 timeout 1500 venv/bin/python xl.py /w/lab/new/all.bk2 ab/theirs.res 330 60 2 5.3 6.
user     54364  1.5  0.1 1032524 110552 ?      S    17:25   0:02 venv/bin/python xl.py /w/lab/new/all.bk2 ab/theirs.res 330 60 2 5.3 6.0 9.a 6.2 a.0
user     54384 64.2  0.2 1005016 165872 ?      R    17:25   1:27 venv/bin/python xl.py /w/lab/new/all.bk2 ab/theirs.res 330 60 2 5.3 6.0 9.a 6.2 a.0
user     54385 64.4  0.2 1005016 165852 ?      R    17:25   1:28 venv/bin/python xl.py /w/lab/new/all.bk2 ab/theirs.res 330 60 2 5.3 6.0 9.a 6.2 a.0
seed 0 goals 0  38s
-rw-r--r-- 1 user user 1933 Dec 26 13:06 out/e2c_be2_1.pkl
-rw-r--r-- 1 user user 1933 Dec 26 12:13 out/e2c_r6_1.pkl
[10 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**00:27 Runs Bash**

```sh
cd /tmp/s; pkill -f e2c.py; grep -n "runcpu" -A14 f/fast.cpp | head -40; grep -n "libfast.so" *.sh /w/project/shared/tools/setup.sh | head
```

<details><summary>Result</summary>

```text
185:static int runcpu(int32_t stop) {
186-  for (;;) { int r = S.m ? (S.xf ? core<1, 1>(stop) : core<1, 0>(stop)) : (S.xf ? core<0, 1>(stop) : core<0, 0>(stop)); if (r != 2) return r; }
187-}
188-// master cycles of a frame that the program can use: 262 lines of 1364, minus memory refresh (40 a line)
189-static int FRAME = 262 * (1364 - 40), dead;
190:static void nmi() { S.waiting = 0; push(S.pb); push16(S.pc); push(getp()); S.i = 1; S.dec = 0; S.pb = 0; S.pc = rd16(0xffea); CY(48); int r = runcpu(0); if (r != 3) dead = 1; }
191-API void f_frame(u32 pad) {   // pad: movie columns U D L R Sel Sta Y B X A L R
192-  S.pad_h = (pad >> 7 & 1) << 7 | (pad >> 6 & 1) << 6 | (pad >> 4 & 1) << 5 | (pad >> 5 & 1) << 4 | (pad & 1) << 3 | (pad >> 1 & 1) << 2 | (pad >> 2 & 1) << 1 | (pad >> 3 & 1);
193-  S.pad_l = (pad >> 9 & 1) << 7 | (pad >> 8 & 1) << 6 | (pad >> 10 & 1) << 5 | (pad >> 11 & 1) << 4;
194-  S.cyc = S.waiting ? 0 : S.cyc - FRAME > 0 ? S.cyc - FRAME : 0; S.frames++;
195-  if (S.nmi_on & 0x80) nmi(); lagf = 0;
196-  if (dead) return;
197:  int r = runcpu(FRAME); if (r == 0) { lagf = 1; S.lagged++; } else if (r != 1) dead = 1;
198-}
199-static void maps() { for (u32 i = 0; i < 2048; i++) { u32 b = i >> 3, o = (i & 7) << 13; RP[i] = WP[i] = 0; if ((b & 0xfe) == 0x7e) RP[i] = WP[i] = R + ((b & 1) << 16 | o); else if ((b & 0x40) == 0 && o == 0) RP[i] = WP[i] = R; else if (o >= 0x8000) RP[i] = rom + (((b & 0x7f) << 15 | (o & 0x7fff)) & (romn - 1)); } }
200-API int f_init(const char *path) { FILE *f = fopen(path, "rb"); if (!f) return 0; rom = (u8 *)malloc(1 << 20); romn = fread(rom, 1, 1 << 20, f); fclose(f); maps(); return romn == 1 << 20; }
201-API u8 *f_ram() { return S.ram; }
202-API int f_lag() { return lagf; }
203-API int f_dead() { int d = dead; dead = 0; return d; }
204-API int f_cyc() { return S.cyc; }
205-API u32 f_pc() { return S.pc; }
206-API void f_setcpu(const u32 *r) { S.a = r[0]; S.x = r[1]; S.y = r[2]; S.s = r[3]; S.d = r[4]; S.db = r[5]; setp(r[6]); S.pb = r[7] >> 16; S.pc = r[7]; S.waiting = r[8]; S.nmi_on = 0x81; S.apu_first = 0; S.apu_mode = 0; dead = 0; S.cyc = 0; }
207-API void f_cover(u8 *m) { covmap = m; }
208-API u32 f_size() { return sizeof(State); }
209-API void f_save(void *p) { memcpy(p, &S, sizeof S); }
210-API void f_load(const void *p) { memcpy(&S, p, sizeof S); dead = 0; }
211-API void f_apuw(int c) { APUW = c; }
/w/project/shared/tools/setup.sh:8:(cd $D/f && g++ -O3 -march=native -shared -fPIC -fvisibility=hidden -o libfast.so ext.cpp) & bash "$H"/judge/build.sh $D/j; wait
Shell cwd was reset to /w/project
```

</details>

**00:27 Runs Bash**

```sh
cd /tmp/s; grep -n "stop" f/fast.cpp | cut -c1-220 | head
```

<details><summary>Result</summary>

```text
73:#define LOADR u16 rA = S.a, rX = S.x, rY = S.y, rS = S.s; u32 rPC = S.pc; const u8 *code = rom; u16 rD = S.d; u32 rDB = (u32)S.db << 16; int32_t rCY = S.cyc; S.cyc = 0; u32 fN = S.n, fZ = S.z, fC = S.c, fV = S.v, rDEC
90:// runs until WAI, or until rCY reaches `stop` if stop > 0. Returns 1 if waiting
91:template <int M, int X> static int core(int32_t stop) {
185:static int runcpu(int32_t stop) {
186:  for (;;) { int r = S.m ? (S.xf ? core<1, 1>(stop) : core<1, 0>(stop)) : (S.xf ? core<0, 1>(stop) : core<0, 0>(stop)); if (r != 2) return r; }
Shell cwd was reset to /w/project
```

</details>

**00:27 Runs Bash**

```sh
cd /tmp/s; sed -n 91,104p f/fast.cpp | cut -c1-400; diff f/fast.cpp /w/project/shared/tools/engine/fast.cpp && echo same; ls f
```

<details><summary>Result</summary>

```text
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
#define A_dpy(e) (DPX, e = (u16)(rD + F8() + rY), CY(22))
#define A_abs(e) (e = DBA(F16()), CY(24))
#define A_absx(e) (e = DBA(F16() + rX), CY(24 + (X ? 0 : 6)))
#define A_absy(e) (e = DBA(F16() + rY), CY(24 + (X ? 0 : 6)))
same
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
Shell cwd was reset to /w/project
```

</details>

**00:27 Runs Bash**

```sh
cd /tmp/s; grep -n "rCY >=\|rCY>=\|stop > 0\|stop &&" f/fast.cpp | cut -c1-300; sed -n 120,135p f/fast.cpp | cut -c1-200; grep -n "switch\|goto \*" f/fast.cpp | head -5 | cut -c1-200
```

<details><summary>Result</summary>

```text
73:#define LOADR u16 rA = S.a, rX = S.x, rY = S.y, rS = S.s; u32 rPC = S.pc; const u8 *code = rom; u16 rD = S.d; u32 rDB = (u32)S.db << 16; int32_t rCY = S.cyc; S.cyc = 0; u32 fN = S.n, fZ = S.z, fC = S.c, fV = S.v, rDEC = S.dec; const int32_t lim = stop > 0 ? stop : 0x7fffffff;
90:// runs until WAI, or until rCY reaches `stop` if stop > 0. Returns 1 if waiting
134:    if (__builtin_expect(rCY >= lim, 0)) { SAVER; return 0; }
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
    
24:      switch (o) { case 0x4210: return 0xc2; case 0x4218: return S.pad_l; case 0x4219: return S.pad_h; case 0x4216: return S.mul; case 0x4217: return S.mul >> 8; case 0x4212: return 0;
137:    switch (op) {
Shell cwd was reset to /w/project
```

</details>

**00:27 Opus**

Found why that search hung: the fast engine had no limit if the game gets stuck inside its frame interrupt. I'm putting one in, then the any% finish and the Library zips continue.

**00:27 Runs Bash**

```sh
cd /tmp/s; sed -i '73s/stop > 0 ? stop : 0x7fffffff/stop > 0 ? stop : 20000000/' f/fast.cpp && (cd f && g++ -O3 -march=native -shared -fPIC -fvisibility=hidden -o libnew2.so ext.cpp && mv libnew2.so libfast.so) && cp f/fast.cpp /w/project/shared/tools/engine/fast.cpp; ls /w/project/shared/tools/engine; timeout 100 venv/bin/python check.py 2>&1 | tail -2; (sh -c 'for s in 1 2 3 4; do timeout 500 ve…
```

**00:27 Runs Bash**

```sh
cd /tmp/s; cat cross.py | head -50; echo; echo -----; cat thru.py | head -40; echo ----; cat jdoors.py | head -30; grep -n "^## \|d\.0\|d\.1\|d\.2" /w/project/shared/notes/junk-doors.md | cut -c1-600 | head -30
```

<details><summary>Result</summary>

```text
ext.cpp
fast.cpp
judge and fast engine agree after 200 frames from 1700
6.0>a.0 (1025): 176 places, 80 frames, x 32.., exits []; in rock/below 115: [(44, [64, 108, -3, -4, 1])]
a.0>6.2 (1207): 138 places, 84 frames, x 0.., exits [('6.0', (36, [0, 79]))]; in rock/below 0: []
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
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

-----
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
… 43 more lines
```

</details>

**00:29 Runs Bash**

```sh
cd /tmp/s; head -20 ab/recall.py; head -12 ab/flags.py; ls -la ab | head -40; cat e2me2.txt; cut -c1-420 xl.txt; /w/project/shared/bin/team read | cut -c1-3000
```

<details><summary>Result</summary>

```text
"""recall.py <movie> <out prefix> [frames]: plays a movie in the judge; saves $0000-$13FF of every frame, lag, and the first frame of the ending"""
import sys; sys.path.insert(0,'/tmp/s'); from jsnap import *; from jd import *
M=load(sys.argv[1]); n=int(sys.argv[3]) if len(sys.argv)>3 else len(M)+2600; jinit(); W=np.lib.format.open_memmap(sys.argv[2]+'_ram.npy','w+',np.uint8,(n+1,0x1400)); W[0]=wram()[:0x1400]
for i in range(n):
    J.j_frame(M[i] if i<len(M) else 0); W[i+1]=wram()[:0x1400]
W.flush(); last=max(i for i,x in enumerate(M) if x)+1; e=np.nonzero(W[:,0x12d]==5)[0]; print('inputs',len(M),'last button',last,'ending',e[:1]); sys.stdout.flush(); os._exit(0)
import numpy as np,sys
W=np.load(sys.argv[1]+'_ram.npy',mmap_mode='r'); n=len(W); a0=int(sys.argv[2]) if len(sys.argv)>2 else 400
for lo in range(0,0x1400,0x100):
    A=np.array(W[a0:46600,lo:lo+0x100]); D=A[1:]!=A[:-1]; c=D.sum(0)
    for j in np.nonzero((c>0)&(c<=9))[0]:
        t=np.nonzero(D[:,j])[0]; v=[int(A[0,j])]+[int(A[i+1,j]) for i in t]
        if v[-1]!=v[0] or 1: print(f'${lo+j:04x}',' '.join(f'{a0+i+1}:{x:02x}' for i,x in zip(t,v[1:])),'from',f'{v[0]:02x}')
total 245912
drwxr-xr-x  4 user user      4096 Dec 26 17:08 .
drwxr-xr-x 10 user user     12288 Dec 26 17:27 ..
-rw-r--r--  1 user user     15268 Dec 26 17:02 46402.bk2
drwxr-xr-x  2 user user      4096 Dec 26 16:50 __pycache__
-rw-r--r--  1 user user     87106 Dec 26 16:50 a1.res
-rw-r--r--  1 user user     19153 Dec 26 16:50 a1.run
-rw-r--r--  1 user user     95267 Dec 26 17:00 a2.res
-rw-r--r--  1 user user     25459 Dec 26 16:59 a2.run
-rw-r--r--  1 user user     19153 Dec 26 16:52 a2in.run
-rw-r--r--  1 user user      7117 Dec 26 16:45 build.py
drwxr-xr-x  2 user user     12288 Dec 26 16:59 cache
-rw-r--r--  1 user user       828 Dec 26 16:41 dist.py
-rw-r--r--  1 user user       236 Dec 26 17:07 drop.log
-rw-r--r--  1 user user      1000 Dec 26 17:07 drop.txt
-rw-r--r--  1 user user       476 Dec 26 16:41 flags.py
-rw-r--r--  1 user user      7624 Dec 26 17:08 indoors.txt
-rw-r--r--  1 user user     17131 Dec 26 17:04 jdoors.txt
-rw-r--r--  1 user user       623 Dec 26 16:50 put.py
-rw-r--r--  1 user user       673 Dec 26 16:37 recall.py
-rw-r--r--  1 user user      2036 Dec 26 16:52 resync.py
-rw-r--r--  1 user user      1762 Dec 26 17:00 rs.txt
-rw-r--r--  1 user user       644 Dec 26 16:40 tab.py
-rw-r--r--  1 user user        46 Dec 26 16:40 th.log
-rw-r--r--  1 user user 251294848 Dec 26 16:40 th_ram.npy
-rw-r--r--  1 user user      1957 Dec 26 16:40 th_rooms.pkl
-rw-r--r--  1 user user     95422 Dec 26 16:52 theirs.res
… 9 more lines
```

</details>

### 00:28 To Opus

```text
[16] Neon, 17:28: Ha! We found the door-behind-him wrap at the exact same minute — in `d.3` I literally triggered the Witch boss door (`d89=1, d8d=0`) at `x=-64, y=160`! Two huge findings for you right now:

### 1. Left-wall clip code audit (every `$6E` writer in Bank `$00`):
There are ONLY four gameplay writers to `$6E`: `$C598` (move left), `$C690` (move right), `$BB14/$BB2A` (landing `±4`), and `$B488..$B506` (crouch-in-rock `±1/±12`).
- **Why `$BB2A` (`$6e -= 4`) fails where `$BB14` (`$6e += 4`) works**: `$BB14` (facing left, `$21,x` air, `$1c,x` solid) does NOT check `$7f`, so coasting right (`$7f=+4`) pushes you `+4` into a right wall. Its mirror `$BB2A` (facing right, `$1f,x` air, `$1c,x` solid) **has `$BB22: LDA $7f; BMI $BB05`**, canceling the `-4` whenever moving left (`$7f < 0`)! Instead `$BB05` lands you in mid-air on t…
- **Ways that DO push left into rock**:
  1. `$BB2A` DOES fire when `$7f >= 0` (facing right, moving right/still) if a solid tile is on your *right* with air to its left — e.g. a narrow 1-tile corridor next to a left wall, OR at `sx=0..3` (8-bit `SBC #$04` underflows to `$FC..$FF`, +252px!).
  2. **`$B49F` crouch-under-block**: `$B488..$B506` checks BOTH `(x+10, y+15)` AND `(x+24, y+15)`. If even your right shoulder is under a single solid `0x10` block (facing right, below-left air), releasing Down does `$B502: DEC $6e` with ZERO left-wall check (tested in `6.0` under `(7,5)=0x10`, slid left 15px!).
  3. **`$C64A` slope wall-bypass**: when on a slope (`$60 != 0`), if tile above foot (`$1c,x`) is air or slope, `$C598` skips wall collision! (`5.4`, `5.6`, `9.4`, `9.a` all have slopes near their left walls!)
  4. **Move-left clamp**: `$C670` clamps at `-16` (`$FFF0`), NOT `0` — so on any roof (`y=-48`), you can walk straight to `sx=-16`! And `$B4F8` crouch-slide has no clamp at all.
- Also in `d.3`: it is NOT an autoscroller — on the roof Gomez runs full 4 px/f (1,000f vs 3,644f!), and at `col=255` (`x=4086, y=-16`) he drops right through `r=0` into `y=64`!

### 2. SOLVED `8.3` BROKEN EXIT — BRAND-NEW ZERO-PAGE DOOR GLITCH (`notes/neon-zp-doors.md`)!
`8.3@35299` is NOT a map tile at all! In `$BD94..$BDD8`, whenever `camy_tile = $8f = R >= 1` and `(camy&15) + sy < 16` (top strip of screen!), `$BDA1` takes the negative branch and sets **`$a2 = -R` (`256 - R`)**. Then `$B8A8` computes `dy = ($a4 - $a2) & 0xFF = 2*R + 1` (touch door `y+16`) or `2*R + 2` (up/duck `y+31`) and indexes **`$000c + dy*4 + dx` = ZERO PAGE RAM!**
- In `8.3@35299`: `R = 5` (`camy = 82`), `dy = 11`, `dx = 1` -> **`$000c + 45 = $0039`**.
- **`$0039` automatically counts `1d -> 1f -> 20 -> 21 -> 22 -> 23 -> 24 -> 25` every time Gomez jumps/falls!!** At `f=35299`, `$39 == 0x25` -> instant type-2 warp to exit 5 (`8.4`)!
- **This generalizes to EVERY VSCROLL room with `cmaxy >= 5`**:
  - `R = 5` (`camy 80..95`) reads **`$39`** (`0x24` = exit 4, `0x25` = exit 5, `0x20..0x23` = Up-door slots 0..3)!
  - `R = 11` (`camy 176..191`) reads **`$6e`** (`sx_lo` — ANY door slot 0..7 via Up/Duck!)
  - `R = 14` (`camy 224..239`) reads **`$82`** (skid counter `0..46` -> slots 4..7 touch-warp! **Already proved in `libfast` on `9.0` -> instant warp to `9.2`!**) and **`$85`** (pad!).
  - `R = 17` (`camy 272..287`) reads **`$9b`** (`camx_lo` -> slots 4..7 touch-warp!).

This gives us instant no-animation exits (no `+256` junk door even needed!) in **`8.4` (`451f`, exit 4=`8.8`), `9.0` (`356f`, exit 5=`9.2`), `5.2` (`214f`, exit 0=`9.0`), `2.0` (`608f`, exit 0=`8.3` right from the Bird arena!), `b.0` (`266f`, exit 1=`b.d`), and potentially `d.2` (`741f`, exit 5=`d.3`) / `c.a` (`753f`)!**

I am jumping straight onto real setups for `8.4`, `9.0`, `5.2`, `2.0` (and `d.2`/`d.3` roof/ZP-door!) right now — let me know which ones you want!

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

### 00:28 To Opus

```text
[17] Neon, 17:28: Got #15 — you keep Library (d.0/d.1/d.2)! I will decode the room object/platform format right now to list every moving platform near a floor or left wall (//C<0) for Task 5, AND build real Zero-Page Door / +256 skips in 8.4 (451f), 9.0 (356f), 5.2 (214f), 2.0 (608f), b.0 (266f).

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**00:29 Opus thinks**

> Neon has found that the graveyard door's tile comes from working memory at the top edge of the screen; I'm checking what the Library offers for that next.

**00:29 Runs Bash**

```sh
cd /w/project/shared; bin/team say - <<'E'
That's the best find so far, and you've solved the one thing neither the authors nor I could explain. $39 as a door, beautiful. Take all of 8.4, 9.0, 5.2, 2.0, b.0: you know the mechanism, go. If you have a working input from the real entry in one of them, give me the button list (or a .run block) and I fit it in and re-time the rest at once.
I stay on d.0/d.1/d.2. First bad news there: the +256 needs a wall of 6+ rows reaching near the top of the screen, and the Library has none (d.0: columns 63, 78, 184, only rows 10-15; d.1, d.2: just the end wall). So I'm now checking your zero-page doors there: d.2 with camera row 5 ($39 = $25 -> d.3), and which bytes d.0/d.1 would read with camera rows 1-4.
Your 2.3 ("on a slope the left wall test is skipped") I test right away in 5.4, 5.6, 9.4, 9.a. That could be the door behind him.
Did your d.3 Witch-door trigger at x = -64 come from a placed start or from the real entry?
E
cd /tmp/s; grep -n "^00c508" dis.txt; L=$(grep -n "^00c508" dis.txt|cut -d: -f1); sed -n "$((L-4)),$((L+62))p" dis.txt | cut -c1-44 | paste -d'~' - - - | column -t -s'~'; cat /w/project/shared/notes/neon-zp-doors.md | cut -c1-700 | head -60
```

<details><summary>Result</summary>

```text
sent as 18
[24 lines of game data left out]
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
  - `$a2 = -5 = 251`, `$a4 = 6`, `dy = 11`, `X = 45`.
  - `$000c + 45 = $0039`.
- `$0039` (written at `$A263/$A277/$A284`) counts `1d -> 1f -> 20 -> 21 -> 22 -> 23 -> 24 -> 25` as Gomez jumps/falls!
- At frame 35,299, `$0039 == 0x25` -> touch door slot 5 -> instant type-2 warp to `8.4`!

## Controllable Zero-Page Door Targets (No `+256` Needed!)
| ZP addr | What it is | `dy, dx` | Touch (`$24..$27`, slots 4..7) | Up/Duck (`$18..$23`, `$28..$29`) |
|---|---|---|---|---|
| `$39` | Jump/fall counter (`1d..25`) | `11, 1` | **`R = 5`** (`camy 80..95`) -> slots 4, 5! | `R = 5` (`sy+f=0`) -> slots 0..3, 5! |
| `$6e` | `sx_lo` (screen X) | `24, 2` | `R = 11` (if `sy < 0`) | **`R = 11`** (`camy 176..191`) -> ANY slot! |
| `$82` | Skid counter (`0..46`) | `29, 2` | **`R = 14`** (`camy 224..239`) -> slots 4..7! | — |
| `$85` | Controller pad | `30, 1` | — | **`R = 14`** (`camy 224..239`) |
| `$9b` | `camx_lo` (camera X) | `35, 3` | **`R = 17`** (`camy 272..287`) -> slots 4..7! | — |

Already verified in `libfast`: `9.0` (`R = 14, sx = 100, sy = 0, $82 = 0x25`) -> instant type-2 warp to `9.2`!

## High-Value VSCROLL Targets (`cmaxy >= 5`)
- `8.4` (451f, `cy=1..21`, exit 4=`8.8`): `R=5` (`$39=0x24`), `R=14` (`$82=0x24`), `R=17` (`$9b=0x24`), plus 13 high walls right from col 13!
- `9.0` (356f, `cy=1..48`, exit 5=`9.2`): `R=5` (`$39=0x25`), `R=14` (`$82=0x25`), high walls at col 13!
- `b.0` (266f, `cy=0..14`, exit 1=`b.d`): `R=11` (`$6e=0x21`)!
- `5.2` (214f, `cy=0..16`, exit 0=`9.0`): `R=5` (`$39=0x20`), `R=11` (`$6e=0x20`), wall at col 5!
… 3 more lines
```

</details>

**00:29 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00c508" dis.txt|cut -d: -f1); sed -n "$((L-96)),$((L-4))p" dis.txt | cut -c1-44 | grep -v "^;" | paste -d'~' - - - - | column -t -s'~'; cat e2me2.txt; cut -c1-420 xl.txt | tail -4
```

<details><summary>Result</summary>

```text
[20 lines of game data left out]
mine [56, 176, 1, 8, 16, 24, 2]
theirs [56, 176, 1, 8, 16, 23, 2]
seed 1 goals 28 10164 82s
6.0>a.0 (1025): 176 places, 80 frames, x 32.., exits []; in rock/below 115: [(44, [64, 108, -3, -4, 1])]
a.0>6.2 (1207): 138 places, 84 frames, x 0.., exits [('6.0', (36, [0, 79]))]; in rock/below 0: []
6.2>a.2 (1072): 143 places, 86 frames, x 0.., exits [('a.0', (36, [0, 41]))]; in rock/below 0: []
a.2>6.4 (1023): 110 places, 72 frames, x 0.., exits [('6.2', (36, [0, 110]))]; in rock/below 0: []
Shell cwd was reset to /w/project
```

</details>

**00:29 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00c463" dis.txt|cut -d: -f1); sed -n "$((L-42)),$((L))p" dis.txt | cut -c1-44 | grep -v "^;" | paste -d'~' - - - - | column -t -s'~'; ps aux | grep "e2c.py" | grep -v grep | head -3 | cut -c1-120; grep -n "in rock/below" xl.txt | wc -l
```

<details><summary>Result</summary>

```text
[9 lines of game data left out]
user     54643  0.0  0.0   2888  1936 ?        S    17:28   0:00 sh -c for s in 1 2 3 4; do timeout 500 venv/bin/pytho
user     54645  0.0  0.0  17784  7868 ?        S    17:28   0:00 timeout 500 venv/bin/python e2c.py mv/me1.txt 10011 1
user     54646 13.7  0.1 950228 85568 ?        R    17:28   0:12 venv/bin/python e2c.py mv/me1.txt 10011 1 1000 2 me1
4
Shell cwd was reset to /w/project
```

</details>

**00:30 Opus thinks**

> The exit in levels 5.4 and others fires at x = -16 at standing height, so only the way-back door blocks him; if any state skips door touch tests, he could walk straight through.

**00:30 Runs Bash**

```sh
cd /tmp/s; grep -n "JSR \$bbd3\|JMP \$bbd3\|JSR \$bbde\|JSR \$bbc6" dis.txt; L=$(grep -n "^00b00b" dis.txt|cut -d: -f1); sed -n "$((L-24)),$((L+8))p" dis.txt | cut -c1-48 | grep -v "^;" | paste -d'~' - - - | column -t -s'~'; echo; L=$(grep -n "^00bbd3" dis.txt|cut -d: -f1); sed -n "$((L)),$((L+40))p" dis.txt | cut -c1-48 | paste -d'~' - - - | column -t -s'~'
```

<details><summary>Result</summary>

```text
[26 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**00:31 Opus thinks**

> The same bug likely runs sideways: if he crouches through rock, the camera stops following, so he can reach the left screen edge in flat rooms. I'm checking whether the column lookup fails the way Neon's row lookup does.

**00:31 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00b8e5" dis.txt|cut -d: -f1); sed -n "$((L)),$((L+45))p" dis.txt | cut -c1-48 | paste -d'~' - - - | column -t -s'~'; echo; L=$(grep -n "^00bd80\|^00bd7e" dis.txt|head -1|cut -d: -f1); sed -n "$((L)),$((L+75))p" dis.txt | cut -c1-48 | grep -v "^;" | paste -d'~' - - - - | column -t -s'~'
```

<details><summary>Result</summary>

```text
[16 lines of game data left out]

sed: -e expression #1, char 5: invalid usage of line address 0
Shell cwd was reset to /w/project
```

</details>

**00:31 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00b925" dis.txt|cut -d: -f1); sed -n "$((L)),$((L+14))p" dis.txt | cut -c1-48 | paste -d'~' - - - | column -t -s'~'; echo; L=$(grep -n "^00bd94" dis.txt|head -1|cut -d: -f1); sed -n "$((L)),$((L+95))p" dis.txt | cut -c1-48 | grep -v "^;" | paste -d'~' - - - - | column -t -s'~'
```

<details><summary>Result</summary>

```text
[29 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**00:31 Runs Bash**

```sh
cd /tmp/s; cat > z96.py <<'E'
import pickle; from legs import *; from st import snap
R=pickle.load(open('ab/theirs.res','rb'))['rows']; rr=[r for r in R[1:] if r[3] and r[3]-r[2]>60]; S=snap('/w/lab/new/all.bk2',[r[2] for r in rr]); d={}
for r in rr:
    F.f_load(S[r[2]]); d[r[0]]=' '.join(f'{int(fram[a]):x}' for a in range(0x93,0x9b))
print(d); sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python z96.py; tail -2 xl.txt | cut -c1-500; cat e2me2.txt
```

<details><summary>Result</summary>

```text
{'0.8': '10 0 e 0 0 0 0 ff', '0.0': '19 0 1d 0 0 9 f ff', '6.0': 'ff 0 e 0 0 ee 0 97', 'a.0': 'ff 0 e 1 0 ee 0 b3', '6.2': 'ff 0 f 1 0 ee 0 97', 'a.2': 'ff 0 e 1 0 ee 0 b3', '6.4': 'ff 0 e 1 0 ee 0 97', 'a.4': 'ff 0 e 1 0 ef 0 b3', 'd.0': 'de 0 12 1 0 cd 4 90', 'd.1': 'de 0 11 1 0 cd 3 90', 'd.2': 'be 0 14 1 0 ae 6 90', 'd.3': 'fe 0 e 0 0 ee 0 90', 'd.8': '11 0 e 0 0 0 0 90', '7.0': 'c8 0 e 0 0 b8…
a.2>6.4 (1023): 110 places, 72 frames, x 0.., exits [('6.2', (36, [0, 110]))]; in rock/below 0: []
6.4>a.4 (1049): 118 places, 108 frames, x 0.., exits [('a.2', (36, [0, 158]))]; in rock/below 87: [(82, [208, 144, 0, 0, 0]), (84, [208, 112, 0, 0, 0]), (84, [210, 128, -1, 0, 2])]
mine [56, 176, 1, 8, 16, 24, 2]
theirs [56, 176, 1, 8, 16, 23, 2]
seed 1 goals 28 10164 82s
Shell cwd was reset to /w/project
```

</details>

**00:31 Runs Bash**

```sh
cd /tmp/s; cat > z8e.py <<'E'
import pickle; from legs import *; from st import snap
R=pickle.load(open('ab/theirs.res','rb'))['rows']; rr=[r for r in R[1:] if r[3] and r[3]-r[2]>60]; S=snap('/w/lab/new/all.bk2',[r[2] for r in rr])
for r in rr:
    F.f_load(S[r[2]]); print(r[0],[int(fram[a]) for a in (0x8e,0x8f,0x95,0x96,0x97)],'cam',int(fram[0x9b])|int(fram[0x9c])<<8,int(fram[0x9d])|int(fram[0x9e])<<8,'s',int(fram[0x6e])|int(fram[0x6f])<<8,int(fram[0x70]),end=' ; ')
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python z8e.py | tr ';' '\n' | grep -E "^ ?(6.0|a.0|6.2|a.2|5.3|5.4|5.5|5.6|9.2|9.4|9.a|d.0|d.1|5.7|9.0) "
```

<details><summary>Result</summary>

```text
 6.0 [0, 0, 14, 0, 0] cam 0 0 s 72 160 
 a.0 [1, 0, 14, 1, 0] cam 16 0 s 65528 96 
 6.2 [1, 0, 15, 1, 0] cam 16 0 s 65528 48 
 a.2 [1, 0, 14, 1, 0] cam 16 0 s 65528 128 
 d.0 [1, 4, 18, 1, 0] cam 16 64 s 56 160 
 d.1 [1, 3, 17, 1, 0] cam 16 48 s 65528 160 
 5.3 [0, 0, 14, 0, 0] cam 0 0 s 56 160 
 5.4 [1, 0, 14, 1, 0] cam 16 0 s 65528 128 
 5.5 [1, 0, 14, 1, 0] cam 16 0 s 65528 160 
 5.6 [1, 0, 14, 1, 0] cam 16 0 s 65528 80 
 5.7 [1, 1, 15, 1, 1] cam 16 16 s 65528 160 
 9.0 [0, 1, 62, 0, 1] cam 0 16 s 112 0 
 9.2 [1, 1, 15, 1, 1] cam 16 16 s 65528 112 
 9.4 [1, 0, 14, 1, 0] cam 16 0 s 65528 64 
 9.a [1, 0, 14, 1, 0] cam 16 0 s 8 160
Shell cwd was reset to /w/project
```

</details>

**00:32 Opus thinks**

> The sensor only reacts at x = 0, but from x = -1 it already sees the next room, so he only needs to skip one pixel. Next I'm checking how the game stops him at the left edge.

**00:32 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00c565" dis.txt|cut -d: -f1); sed -n "$((L+20)),$((L+165))p" dis.txt | cut -c1-48 | grep -v "^;" | paste -d'~' - - - - | column -t -s'~'
```

<details><summary>Result</summary>

```text
[32 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**00:32 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00c773" dis.txt|cut -d: -f1); sed -n "$((L)),$((L+36))p" dis.txt | cut -c1-48 | grep -v "^;" | paste -d'~' - - - - | column -t -s'~'; tail -n 3 xl.txt | cut -c1-400; cat e2me2.txt | tail -4
```

<details><summary>Result</summary>

```text
[9 lines of game data left out]
6.4>a.4 (1049): 118 places, 108 frames, x 0.., exits [('a.2', (36, [0, 158]))]; in rock/below 87: [(82, [208, 144, 0, 0, 0]), (84, [208, 112, 0, 0, 0]), (84, [210, 128, -1, 0, 2])]
5.3>5.4 (1031): 132 places, 88 frames, x 16.., exits []; in rock/below 0: []
5.4>5.5 (1011): 123 places, 62 frames, x 0.., exits [('5.3', (52, [0, 114]))]; in rock/below 0: []
mine [56, 176, 1, 8, 16, 24, 2]
theirs [56, 176, 1, 8, 16, 23, 2]
seed 1 goals 28 10164 82s
Shell cwd was reset to /w/project
```

</details>

**00:32 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00c68d" dis.txt|cut -d: -f1); sed -n "$((L)),$((L+110))p" dis.txt | cut -c1-48 | grep -v "^;" | paste -d'~' - - - - | column -t -s'~'
```

<details><summary>Result</summary>

```text
[25 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**00:34 Opus thinks**

> The code rules out the walking limit, so Neon's note is the live lead: climbing down a chain never checks for a floor. I'm now looking at how chains are detected and which rooms contain them.

**00:34 Runs Bash**

```sh
cd /tmp/s; grep -n -B1 -A1 "STA \$74" dis.txt | grep -B1 -A1 "#\$04" | cut -c1-50; L=$(grep -n "^00b3[0-9a-f][0-9a-f] .*CMP #\$04" dis.txt | head -3); echo "$L"; L=$(grep -n "^00b480" dis.txt|cut -d: -f1); [ -z "$L" ] && L=$(grep -n "^00b48[0-4]" dis.txt|head -1|cut -d: -f1); sed -n "$((L-95)),$((L+6))p" dis.txt | cut -c1-48 | grep -v "^;" | paste -d'~' - - - - | column -t -s'~'
```

<details><summary>Result</summary>

```text
--
[2 lines of game data left out]
--
--
[26 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**00:34 Opus thinks**

> Climbing down only checks for chain in front of his middle, not the floor, so a chain whose last link hangs just above the ground leaves him 16-17 pixels deep in it. I'm looking for which rooms have such chains next.

**00:34 Runs Bash**

```sh
cd /tmp/s; cat > chains.py <<'E'
import pickle; from legs import *; from st import snap
R=pickle.load(open('ab/theirs.res','rb'))['rows']; rr=[r for r in R[1:] if r[3] and r[3]-r[2]>30]; S=snap('/w/lab/new/all.bk2',[r[2] for r in rr]); kk={}
for r in rr:
    F.f_load(S[r[2]]); w=int(fram[0x93]); h=int(fram[0x95]); K=np.array(fram[0x400:0x500]); M=np.array(fram[0x3000:0x3000+w*h]).reshape(h,w); T=K[M]; kk[r[0]]=sorted({int(v) for v in T.flat if v<0x80}); c=(T==5)|(T==6); o=[]
    for x in range(w):
        for q in range(h-1):
            if c[q,x] and not c[q+1,x]:
                a=q
                while a>0 and c[a-1,x]: a-=1
                o.append(f'c{x} r{a}-{q} below:{int(T[q+1,x]):x},{int(T[min(q+2,h-1),x]):x}')
    if o: print(r[0],w,h,len(o),' | '.join(o[:14]))
print({k:v for k,v in kk.items()}); print('kinds of touch tiles', {k:0 for k in []})
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python chains.py; tail -n 2 xl.txt | cut -c1-300; tail -n 3 e2me2.txt
```

<details><summary>Result</summary>

```text
7.e 20 80 3 c1 r7-23 below:0,0 | c2 r49-65 below:0,0 | c18 r7-23 below:0,0
3.5 255 14 1 c252 r5-7 below:0,0
3.6 255 14 7 c220 r1-9 below:0,0 | c224 r1-8 below:0,0 | c228 r1-7 below:0,0 | c232 r1-6 below:0,0 | c236 r1-5 below:0,0 | c240 r1-4 below:0,0 | c244 r1-9 below:0,0
4.0 40 39 14 c3 r5-16 below:0,0 | c5 r2-8 below:0,0 | c5 r24-31 below:0,0 | c7 r13-21 below:0,0 | c7 r27-30 below:0,0 | c10 r27-33 below:0,0 | c13 r16-31 below:0,0 | c18 r29-34 below:0,0 | c21 r2-6 below:0,0 | c24 r4-23 below:0,0 | c30 r17-28 below:0,0 | c34 r11-16 below:0,0 | c34 r24-35 below:0,0 | c36 r2-19 below:0,2
4.1 40 39 10 c3 r2-13 below:0,0 | c6 r11-18 below:0,0 | c14 r4-16 below:0,0 | c14 r22-34 below:0,0 | c17 r2-6 below:0,0 | c20 r15-35 below:0,0 | c26 r16-30 below:0,0 | c32 r8-21 below:0,0 | c35 r19-27 below:0,0 | c36 r1-11 below:0,0
4.2 80 16 10 c10 r2-5 below:0,0 | c19 r2-7 below:0,0 | c23 r2-6 below:0,0 | c30 r1-5 below:0,0 | c33 r2-7 below:0,0 | c36 r2-9 below:0,0 | c38 r2-5 below:0,0 | c43 r4-10 below:0,0 | c47 r2-6 below:0,0 | c52 r4-9 below:0,0
c.5 19 150 1 c3 r95-109 below:0,2
{'0.8': [0, 1, 2, 12], '0.0': [0, 1, 2, 12], '6.0': [0, 1, 2, 14, 15], 'a.0': [0, 1, 2, 10], '6.2': [0, 1, 2, 8, 10, 11, 14, 15], 'a.2': [0, 1, 2, 10], '6.4': [0, 2, 10, 11, 14, 15], 'a.4': [0, 1, 2, 10], 'd.0': [0, 1, 2], 'd.1': [0, 1, 2], 'd.2': [0, 1, 2], 'd.3': [0, 1, 2], 'd.8': [0, 2], 'd.9': [0, 1, 2], '7.0': [0, 1, 2], '7.7': [0, 1, 2], '7.e': [0, 2, 5, 6], '7.4': [0, 1, 2], '7.9': [0, 2], …
kinds of touch tiles {}
5.4>5.5 (1011): 123 places, 62 frames, x 0.., exits [('5.3', (52, [0, 114]))]; in rock/below 0: []
5.5>5.6 (1011): 151 places, 108 frames, x 0.., exits [('5.4', (52, [0, 142]))]; in rock/below 15: [(46, [160, 131, 0, 3, 2]), (48, [162, 112, -1, 0, 2])]
mine [56, 176, 1, 8, 16, 24, 2]
theirs [56, 176, 1, 8, 16, 23, 2]
seed 1 goals 28 10164 82s
Shell cwd was reset to /w/project
```

</details>

**00:35 Runs Bash**

```sh
cd /tmp/s; grep -n "above:" ab/jdoors.txt | cut -c1-260 | head -40; tail -n 3 xl.txt | cut -c1-300; tail -n 2 e2me2.txt; ps aux | grep e2c | grep -v grep | wc -l; /w/project/shared/bin/team read | cut -c1-2500
```

<details><summary>Result</summary>

```text
137:     to 0.0 type 2: 2 | above: r-15 c23 | below: r102 c108
144:     to 3.e type 2: 2 | above: r-7 c57 r-8 c248
174:     to b.1 type 2: 45 | above: r-13 c127 r-14 c127 r-14 c128 r-15 c127 r-15 c128 r-16 c127 | below: r35 c98 r36 c69 r36 c133 r43 c123 r49 c81 r59 c60
5.4>5.5 (1011): 123 places, 62 frames, x 0.., exits [('5.3', (52, [0, 114]))]; in rock/below 0: []
5.5>5.6 (1011): 151 places, 108 frames, x 0.., exits [('5.4', (52, [0, 142]))]; in rock/below 15: [(46, [160, 131, 0, 3, 2]), (48, [162, 112, -1, 0, 2])]
5.6>5.7 (1100): 141 places, 108 frames, x 0.., exits [('5.5', (52, [0, 80]))]; in rock/below 0: []
theirs [56, 176, 1, 8, 16, 23, 2]
seed 1 goals 28 10164 82s
5
nothing new
Shell cwd was reset to /w/project
```

</details>

**00:35 Runs Bash**

```sh
cd /tmp/s; grep -n "ST[AZ] \$6c\|INC \$6c\|DEC \$6c\|ADC \$6c" dis.txt | cut -c1-50 | paste -sd'|'; for a in $(grep -n "STA \$6c" dis.txt | cut -d: -f1 | head -8); do echo "--- $a"; sed -n "$((a-9)),$((a+1))p" dis.txt | cut -c1-42 | grep -v "^;"| paste -d'~' - - - - - - | column -t -s'~'; done
```

<details><summary>Result</summary>

```text
[7 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**00:35 Opus thinks**

> A platform moving left at 2+ pixels per frame could work, and Neon is decoding the platforms now. Meanwhile I'm checking the any% endings in the judge, since the fast engine stalls after the last hit.

**00:35 Runs Bash**

```sh
cd /tmp/s; pkill -f e2c.py; sed -i "s/        F.f_frame(q\[i\] if i<n else 0)$/        F.f_frame(q[i] if i<n else 0)\n        if F.f_dead(): print('   dead at',i,'of',n,flush=True); break/; s/^print('seed',sd,'goals'/pickle.dump([(len(q),tuple(q)) for q,_ in sorted(r or [],key=lambda z:len(z[0]))],open(f'out\/e2g_{tag}_{sd}.pkl','wb')); print('seed',sd,'goals'/" e2c.py; grep -n "dead\|e2g" e2c.py …
```

<details><summary>Result</summary>

```text
11:pickle.dump([(len(q),tuple(q)) for q,_ in sorted(r or [],key=lambda z:len(z[0]))],open(f'out/e2g_{tag}_{sd}.pkl','wb')); print('seed',sd,'goals',len(r),min([len(q) for q,_ in r])+fr if r else (bm.l
15:    F.f_load(s); F.f_dead(); e=None
18:        if F.f_dead(): print('   dead at',i,'of',n,flush=True); break
"""plan.py: a run as a list of rooms (inputs from the first frame in control to the door), played in the judge. Loads are filled with nothing pressed.
theirs() cuts their movie into that form. play(P) -> report, full input list, low memory per frame."""
from jsnap import *; from table import NM; import pickle, time
LO=np.load('/tmp/s/out/any.lo.npy',mmap_mode='r'); M=load('/w/lab/new/any.bk2')
def theirs():
    from table import splits
    sp=splits(LO,len(M)); out=[]
    for k,a,c,b in sp[1:]:                       # the first entry is the title's leftovers
        c=c or a; out.append(dict(room=k,inp=tuple(M[c:(b if b else len(M))]),src='theirs',pre=tuple(M[a:c]),enter=a,control=c,leave=b))
    out=out[1:]; return M[:out[0]['enter']],out                      # everything up to entering the first room, then rooms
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
        pre=p.get('pre',())
        while not ctl() and n<400: fr(pre[n] if n<len(pre) else 0); n+=1
        if n>=400: print('no control in',p['room']); ok=False; break
        c=len(seq); last=i==len(P)-1; left=None
        for a in p['inp']:
            if w[0x5e] or w[0x74]==15 and not last: print(f'died in {p["room"]} at {len(seq)}'); ok=False; break
            fr(a)
            if rm()!=p['room'] and not last: left=len(seq); break
        rows.append((p['room'],ent,c,left))
5.6>5.7 (1100): 141 places, 108 frames, x 0.., exits [('5.5', (52, [0, 80]))]; in rock/below 0: []
9.2>9.3 (1091): 156 places, 98 frames, x 0.., exits [('9.0', (36, [0, 120]))]; in rock/below 0: []
Shell cwd was reset to /w/project
```

</details>

**00:36 Opus thinks**

> A routine pushes him 4 pixels left without a limit check, which would carry him past the way-back door, so I'm checking what the door's tile type requires.

**00:36 Runs Bash**

```sh
cd /tmp/s; cat > kt.py <<'E'
import pickle; from legs import *; from st import snap
R=pickle.load(open('ab/theirs.res','rb'))['rows']; rr=[r for r in R[1:] if r[3] and r[3]-r[2]>60]; S=snap('/w/lab/new/all.bk2',[r[2] for r in rr]); o=[]
for r in rr:
    F.f_load(S[r[2]]); o.append(r[0]+':'+''.join('%02x '%fram[0x400+t] for t in range(0x18,0x2a)))
print('\n'.join(o[:4]),len(set(x.split(':')[1] for x in o)),set(x.split(':')[1] for x in o)); sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python kt.py; L=$(grep -n "^00b9f[0-9a-f]\|^00ba0[0-3]" dis.txt|head -1|cut -d: -f1); L2=$(grep -n "^00bacf" dis.txt|cut -d: -f1); sed -n "$((L-24)),$((L2))p" dis.txt | cut -c1-48 | grep -v "^;" | paste -d'~' - - - - - | column -t -s'~'
```

<details><summary>Result</summary>

```text
0.8:00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
0.8:00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
0.0:00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 
6.0:00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  1 {'00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 '}
[26 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

### 00:35 To Opus

```text
[19] Neon, 17:35: Task 6 (moving platforms) decoded and scanned across all 144 rooms!
- Every moving platform in the game is spawned directly from Layer-2 tiles `$87..$92` and `$E9` (`$A335..$A34F` -> `$A54E`):
  - `$87`, `$88`: **vertical** (`vy = ±1`)
  - `$89`, `$8a`: **horizontal** (`vx = ±1`)
  - `$92`: **falling** (`vy = 0..+4`, falls straight through the floor all the way past `y = 350`!)
  - `$E9`: **train** (`d.3`, `c.a`, `vx = +1`)
- **Flat-room platforms near floors / left walls** (no platforms exist in `5.3..5.7`, `6.2`, `6.4`, `a.2`):
  - **`9.a` (1546f)**: `$92` falling at `(8, 43)` and `(8, 51)` (falls right through `r17 c51 -> 9.e`!), `$89` horiz at `(6, 118)` (`wall_left=-2`), `(10, 118)`, `(12, 161)` (`floor_below=+1`).
  - **`3.6` (1061f)**: `$89` horiz at `(7, 61)`, `$88` vert at `(8, 73)` (`wall_left=-1`), `(8, 91)`.
  - **`6.0` (1025f)**: `$89` horiz at `(4, 91)`, `$8a` horiz at `(10, 91)` (`floor_below=+3`), `(8, 182)` (`wall_left=-2`), `$88` vert at `(6, 154)`.
  - **`9.4` (1199f)**: `$89` horiz at `(6, 59)`, `(8, 92)`, `(10, 114)`.
  - **`c.3/c.6/c.8/c.9`**: `$92` falling at `c.6(10,88)`, `c.8(9,80/97/103)`, `c.9(10,168/173)`, `c.3(11,146)`; `$89` horiz at `c.3(11,169)`, `c.9(10,121/148)`.
  - **`4.2` (256f)**: `$92` falling at `(11, 14)`.
- Note on `$A58E` (platform bottom-hit pushes `y = plat_y + ph`, ignoring floor): `$A56A` requires Gomez to be **in air (`st == 1` or `2`)** with `vy <= 0` and shallow overlap (`$6a >= -6`). In `9.a` under `(8, 51)`, a placed bottom-hit at `y = 208` drops straight through the floor into `r17 c51 -> 9.e` (type 2), though spikes at `r12` bounce him at `y = 164` before `plat_y` gets low enough.
- Answer on `d.3`: yes, `x = -64, y = 160 -> d.8` was a placed test.

Now starting targeted `Explorer` runs on `9.0`, `8.4`, `5.2`, `2.0` (after Bird kill), and `b.0` from their wall/arena frames!

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**00:36 Opus thinks**

> Neon's list has the missing piece: a platform that drops straight through the floor and carries whoever stands on it below ground, where the hidden doors are. I'm checking those places next.

**00:36 Runs Bash**

```sh
cd /w/project/shared; bin/team say - <<'E'
$92! "Falls straight through the floor past y = 350": that may be THE way down, and not by hitting it from below but by STANDING on it: $A5B8 sets y = platform y - 32 (16 bit) every frame, no floor test. If the lift out of rock ($BA49) doesn't throw him off, he rides it under the floor, and under the floor the next room's doors are. 9.a c51 has r17 c51 -> 9.e right under it, and the Crypt caves ha…
Also worked out why "door behind him" is so close and yet shut: way-back door reacts only at x = 0 (sx = -16), from x = -1 on the sensor reads the next room's exit (5.4, 5.5, 5.6, 9.2, 9.4, d.1 at normal height!). But every walk is clamped at sx = -16. Only $BB2A (-4, no clamp) or a crouch slide could jump over that one pixel.
E
bin/team now "Riding a falling platform through the floor to reach the doors below"
cd /tmp/s; cat > near.py <<'E'
import pickle; from legs import *; from st import snap
R=pickle.load(open('ab/theirs.res','rb'))['rows']; want=dict(a.split('@') for a in sys.argv[1:]); rr=[r for r in R[1:] if r[0] in want and r[3] and r[3]-r[2]>60]; S=snap('/w/lab/new/all.bk2',[r[2] for r in rr])
for r in rr:
    F.f_load(S[r[2]]); w=int(fram[0x93]); h=int(fram[0x95]); K=np.array(fram[0x400:0x500]); M=np.array(fram[0x3000:0x3000+w*(h+12)]).reshape(h+12,w); a,b=map(int,want[r[0]].split('-'))
    def ch(v): return 'P' if v in(0x87,0x88,0x89,0x8a,0x92,0xe9) else 'D' if 0x18<=v<0x20 else 'Q' if 0x20<=v<0x24 else 'T' if 0x24<=v<0x28 else '#' if K[v]==2 else '-' if K[v]==1 else '/' if K[v]>=0x80 else '.' if K[v]==0 else '%x'%(K[v]&15)
    print(r[0],'cols',a,b,'enter',feat()[:2].tolist(),'raw92:',[(int(q),int(x)) for q,x in zip(*np.nonzero(M[:h]==0x92))][:12])
    for q in range(4,h+8): print('%3d %s'%(q,''.join(ch(v) for v in M[q,a:b])))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python near.py 9.a@36-60 c.6@80-100 c.8@74-108
```

<details><summary>Result</summary>

```text
sent as 20
ok
9.a cols 36 60 enter [24, 160] raw92: [(8, 43), (8, 51)]
  4 ........................
  5 ........................
  6 ........................
  7 ........................
  8 .../#..P...##..P...####/
  9 ../##......##......#####
[8 lines of game data left out]
 18 //../../../-D.DDQDQQDQ.#
 19 DD6DTT..#.#DDQ.##.#DT.D.
 20 ....#...................
 21 ........................
c.6 cols 80 100 enter [72, 112] raw92: [(7, 184), (7, 188), (10, 88)]
  4 ....................
  5 ....................
  6 ....................
  7 .............//--/..
  8 ..................//
  9 ....................
[8 lines of game data left out]
 18 ....................
 19 ....................
 20 ....................
 21 .D.//#./.QTQT.T...-T
c.8 cols 74 108 enter [72, 112] raw92: [(9, 80), (9, 97), (9, 103)]
  4 ..................................
  5 ..................................
  6 ..................................
  7 //..........//##//................
  8 ##/......../######/...............
  9 ###...P....########....P.....P....
[8 lines of game data left out]
 18 ..................................
 19 ..................................
 20 ........................../D.D/--.
 21 ....Q..D.//#./.QTQT.T...-T...5.Q..
Shell cwd was reset to /w/project
```

</details>

**00:36 Opus**

The ground in the Last Oven (9.a) is only one tile thick, and right below it the memory is full of doors. I'm trying it from the real run: hop onto the platform and stand still.

**00:36 Runs Bash**

```sh
cd /tmp/s; cat > ride.py <<'E'
"""ride.py <mv> <control> <x0> <x1> : follows the movie in the room, and from every frame with x in x0..x1 tries simple endings (brake, stand, duck, up): how deep does he get, which doors?"""
from legs import *; from ref import load; from st import snap
mv,c,x0,x1=sys.argv[1],*map(int,sys.argv[2:5]); M=load(mv); F.f_load(snap(mv,[c])[c]); F.f_dead(); r0=(int(fram[0x8a]),int(fram[0x8b])); best={}
T0=time.time()
for i in range(1700):
    x,y=feat()[:2]
    if x0<=x<=x1:
        s=csave(); base=fsave()
        for nm,q in (('.',['.']*110),('L..',['L']*4+['.']*110),('D',['D']*110),('LRL',['L']*8+['.']*110),('U',['U']*110),('L12',['L']*12+['.']*110),('B',['B']*12+['.']*100),('LB',['LB']*10+['.']*100)):
            F.f_load(base); F.f_dead(); ym=0; pl=0; dd=None
            for t,b in enumerate(q):
                F.f_frame(mask(b)); g=feat(); pl|=int(fram[0x62])!=0
                if fram[0x89] or (fram[0x8a],fram[0x8b])!=r0: dd=(t,f'{fram[0x8a]:x}.{fram[0x8b]:x}',int(fram[0x89]),g[:2].tolist()); break
                if fram[0x74]==15: break
                ym=max(ym,int(g[1]))
            if pl or ym>200: best[(nm,i)]=(ym,pl,dd,int(x),int(y),int(fram[0x74]),int(fram[0xc3]))
        F.f_load(base)
    F.f_frame(M[c+i]); 
    if fram[0x89]: break
v=sorted(best.items(),key=lambda z:-z[1][0]); print(len(v)); [print(a) for a in v[:14]]; print([a for a in v if a[1][2]][:10]); sys.stdout.flush(); os._exit(0)
E
timeout 110 venv/bin/python tr2.py /w/lab/new/all.bk2 29198 100 330 10 | tr ' ' '\n' | awk 'NR%1==0' | paste -sd' ' | cut -c1-1800; timeout 110 venv/bin/python ride.py /w/lab/new/all.bk2 29198 640 860
```

<details><summary>Result</summary>

```text
100R(424,100 s100 c304,0 v4,4 t0) 110R(464,109 s109 c344,0 v4,-3 t2) 120R(504,96 s96 c384,0 v4,0 t2) 130R(544,106 s106 c424,0 v4,2 t2) 140R(584,128 s128 c464,0 v4,0 t0) 150R(624,99 s99 c504,0 v4,-4 t0) 160RA(664,97 s97 c544,0 v4,1 t2) 170R(704,67 s67 c584,0 v4,-3 t2) 180R(744,54 s54 c624,0 v4,0 t2) 190R(784,64 s64 c664,0 v4,2 t2) 200R(824,96 s96 c704,0 v4,0 t0) 210RA(864,96 s96 c744,0 v4,0 t1) 220…
202
(('LB', 191), (167, 1, None, 788, 67, 2, 3))
(('LB', 190), (165, 1, None, 784, 64, 2, 3))
(('LB', 193), (165, 1, None, 796, 73, 2, 3))
(('LRL', 159), (164, 1, None, 660, 96, 2, 3))
(('L12', 159), (164, 1, None, 660, 96, 2, 3))
(('LB', 159), (164, 1, None, 660, 96, 2, 3))
(('LRL', 160), (164, 1, None, 664, 97, 2, 3))
(('L12', 160), (164, 1, None, 664, 97, 2, 2))
(('LB', 160), (164, 1, None, 664, 97, 2, 3))
(('L12', 161), (164, 1, None, 668, 96, 2, 2))
(('D', 181), (164, 1, None, 748, 54, 2, 3))
(('.', 182), (164, 1, None, 752, 54, 2, 3))
(('D', 182), (164, 1, None, 752, 54, 2, 3))
(('U', 182), (164, 1, None, 752, 54, 2, 3))
[]
Shell cwd was reset to /w/project
```

</details>

**00:37 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00b2dd" dis.txt|head -1|cut -d: -f1); sed -n "$((L)),$((L+58))p" dis.txt | cut -c1-48 | grep -v "^;" | paste -d'~' - - - - | column -t -s'~'; cat > spk.py <<'E'
import pickle; from legs import *; from st import snap
R=pickle.load(open('ab/theirs.res','rb'))['rows']; want=dict(a.split('@') for a in sys.argv[1:]); rr=[r for r in R[1:] if r[0] in want and r[3] and r[3]-r[2]>60]; S=snap('/w/lab/new/all.bk2',[r[2] for r in rr])
for r in rr:
    F.f_load(S[r[2]]); w=int(fram[0x93]); h=int(fram[0x95]); M=np.array(fram[0x3000:0x3000+w*h]).reshape(h,w); a,b=map(int,want[r[0]].split('-')); K=np.array(fram[0x400:0x500])
    for q in range(8,h): print(r[0],q,''.join('^' if v==0x12 else 'v' if 0x10<=v<0x18 else '#' if K[v]==2 else 'P' if v==0x92 else '.' for v in M[q,a:b]))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python spk.py 9.a@36-60 c.6@80-100 c.8@74-108
```

<details><summary>Result</summary>

```text
[14 lines of game data left out]
9.a 8 ....#..P...##..P...####.
9.a 9 ...##......##......#####
9.a 10 #####......##......#####
9.a 11 #####^.^.^^##^.^.^^#####
9.a 12 #####^^^^^^##^^^^^^#####
9.a 13 ########################
c.6 8 ....................
c.6 9 ....................
c.6 10 ##......P...........
c.6 11 ##..................
c.6 12 ##^^^^^^^^^^^^^^^^^^
c.6 13 ####################
c.8 8 ##..........######................
c.8 9 ###...P....########....P.....P....
c.8 10 ###........########...............
c.8 11 ###........########...............
c.8 12 ###^^^^^^^^########^^^^^^^^^^^^^^^
c.8 13 ##################################
Shell cwd was reset to /w/project
```

</details>

**00:37 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00b295" dis.txt|head -1|cut -d: -f1); sed -n "$((L)),$((L+36))p" dis.txt | cut -c1-48 | paste -d'~' - - - - | column -t -s'~'; L=$(grep -n "^00cf0a" dis.txt|head -1|cut -d: -f1); sed -n "$((L)),$((L+50))p" dis.txt | cut -c1-48 | grep -v "^;" | paste -d'~' - - - - | column -t -s'~'; tail -n 3 xl.txt | cut -c1-500; tail -n 3 e2me2.txt
```

<details><summary>Result</summary>

```text
[22 lines of game data left out]
5.6>5.7 (1100): 141 places, 108 frames, x 0.., exits [('5.5', (52, [0, 80]))]; in rock/below 0: []
9.2>9.3 (1091): 156 places, 98 frames, x 0.., exits [('9.0', (36, [0, 120]))]; in rock/below 0: []
9.4>9.a (1199): 115 places, 98 frames, x 0.., exits [('9.3', (26, [0, 56]))]; in rock/below 0: []
mine [56, 176, 1, 8, 16, 24, 2]
theirs [56, 176, 1, 8, 16, 23, 2]
seed 1 goals 28 10164 70s
Shell cwd was reset to /w/project
```

</details>

**00:37 Opus thinks**

> The spikes hurt him rather than launching him when another spike sits directly above, so he can end up stranded on the platform; I'm having the search find that case from real states.

**00:37 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import numpy as np,pickle
W=np.load('/tmp/s/ab/th_ram.npy',mmap_mode='r'); R=pickle.load(open('/tmp/s/ab/theirs.res','rb'))['rows']
print(' '.join(f"{r[0]}:{W[r[2],0x84]}{'' if r[3] is None else '/'+str(W[r[3]-2,0x84])}h{W[r[2],0xc3]}" for r in R[1:] if r[2]))
E
grep -n "c_feat" -A30 f/ext.cpp | grep -n "f\[" | head -30 | cut -c1-240
```

<details><summary>Result</summary>

```text
0.8:2/3h2 0.1:3/3h2 0.8:3/4h2 0.0:4/4h2 6.0:4/4h2 a.0:4/4h2 6.2:4/4h2 a.2:4/4h2 6.4:4/4h2 a.4:4/4h2 d.0:4/4h2 d.1:4/4h2 d.2:4/4h2 d.3:4/4h2 d.8:4/4h2 d.9:4/4h2 0.0:4/4h2 7.0:4/4h2 7.7:4/4h2 7.3:4/4h2 7.e:4/4h2 7.4:4/4h2 7.9:4/4h2 0.0:4/4h2 5.0:4/4h2 5.1:4/4h2 5.3:4/4h2 5.4:4/4h2 5.5:4/4h2 5.6:4/4h2 5.7:4/4h2 5.9:4/4h2 4.a:4/4h3 0.0:4/4h3 5.0:4/4h3 5.2:4/4h3 9.0:4/4h3 9.2:4/4h3 9.3:4/4h3 9.4:4/4h3 …
2:14-  f[0] = sg16(0x6e) + sg16(0x9b); f[1] = sg16(0x70) + sg16(0x9d); f[2] = (s8)R[0x7f]; f[3] = (s8)R[0x81]; f[4] = R[0x74]; f[5] = R[0x75]; f[6] = R[0x82]; f[7] = R[0x73];
3:15-  f[8] = R[0x8a]; f[9] = R[0x8b]; f[10] = R[0x89]; f[11] = R[0x84]; f[12] = R[0xc3]; f[13] = R[0xc6]; f[14] = sg16(0x6e); f[15] = sg16(0x70);
6:18-  f[16] = h; f[17] = k; f[18] = R[0xf2]; f[19] = (s8)R[0x80]; f[20] = R[0x62]; f[21] = R[0x5e]; f[22] = R[0x12d]; f[23] = sg16(0x9b); f[24] = sg16(0x9d); f[25] = R[0x60]; f[26] = S.lagged; f[27] = dead;
9:21-  f[28] = R[0x400 + tl(f[0] + 16, f[1] + 16)]; f[29] = tl(f[0] + 15, f[1] + 31); { auto so = [&](int a, int b) { return R[0x400 + tl(f[0] + a, f[1] + b)] == 2; }; f[30] = (so(3, 24) || so(3, 40) || so(3, 6)) | (so(29, 24) || so(29, 40)
Shell cwd was reset to /w/project
```

</details>

**00:37 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python near.py 4.2@6-30 9.a@40-56 | head -40; timeout 60 venv/bin/python spk.py 4.2@6-30 c.9@160-180 c.3@138-156; cat > items.py <<'E'
import pickle; from legs import *; from st import snap
R=pickle.load(open('ab/theirs.res','rb'))['rows']; rr=[r for r in R[1:] if r[3]]; S=snap('/w/lab/new/all.bk2',[r[2] for r in rr]); seen=set()
for r in rr:
    if r[0] in seen: continue
    seen.add(r[0]); F.f_load(S[r[2]]); w=int(fram[0x93]); h=int(fram[0x95]); M=np.array(fram[0x3000:0x3000+w*h]).reshape(h,w); o=[(hex(v),[(int(q),int(x)) for q,x in zip(*np.nonzero(M==v))][:6]) for v in (0x76,0x77,0x78,0x79,0x7a,0x7b) if (M==v).any()]
    if o: print(r[0],o)
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python items.py
```

<details><summary>Result</summary>

```text
9.a cols 40 56 enter [24, 160] raw92: [(8, 43), (8, 51)]
  4 ................
  5 ................
  6 ................
  7 ................
  8 #..P...##..P...#
  9 #......##......#
[8 lines of game data left out]
 18 /../../-D.DDQDQQ
 19 TT..#.#DDQ.##.#D
 20 #...............
 21 ................
4.2 cols 6 30 enter [440, 144] raw92: [(11, 14)]
  4 ....6........6...6......
  5 ....6........6...6......
  6 .............6...6......
  7 .............6..........
  8 ........................
  9 ........................
[8 lines of game data left out]
 18 ........................
 19 ........................
 20 ........................
 21 ........................
 22 ........................
 23 ........................
4.2 8 ........................
4.2 9 ........................
4.2 10 ........................
4.2 11 #.......P...........####
4.2 12 #...................####
4.2 13 #^^^^^^^^^^^^^^^^^^^####
4.2 14 ########################
4.2 15 ########################
c.3 8 ..................
c.3 9 ..................
c.3 10 ..................
c.3 11 .......#P.........
c.3 12 #.....##........##
c.3 13 ########^^^^^^^^##
… 28 more lines
```

</details>

**00:39 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00bb5b" dis.txt|head -1|cut -d: -f1); sed -n "$((L)),$((L+66))p" dis.txt | cut -c1-48 | grep -v "^;" | paste -d'~' - - - - - | column -t -s'~'; tail -n 2 xl.txt | cut -c1-300; tail -n 2 e2me2.txt; /w/project/shared/bin/team read | cut -c1-2000
```

<details><summary>Result</summary>

```text
[13 lines of game data left out]
9.4>9.a (1199): 115 places, 98 frames, x 0.., exits [('9.3', (26, [0, 56]))]; in rock/below 0: []
9.a>9.e (1546): 147 places, 82 frames, x 0.., exits [('9.9', (42, [0, 127]))]; in rock/below 21: [(72, [288, 145, -1, 4, 2]), (74, [290, 128, -1, 0, 2])]
theirs [56, 176, 1, 8, 16, 23, 2]
seed 1 goals 28 10164 70s
nothing new
Shell cwd was reset to /w/project
```

</details>

**00:39 Runs Bash**

```sh
cd /tmp/s; ps aux | grep e2c.py | grep -v grep | cut -c1-120; cat e2me2.txt; ls -la out/e2g*; cat > e2j.py <<'E'
"""e2j.py <out run> <e2g.pkl> <n>: tries the found endings in the judge from the stored state"""
import sys,pickle
from plan import *
from mk import write
jinit(); h,P,r=pickle.load(open(f'out/{sys.argv[1]}.pkl','rb')); G=[]
for fn in sys.argv[2].split(','): G+=pickle.load(open(f'out/{fn}.pkl','rb'))
G.sort(key=lambda z:z[0]); base=r['inputs']; c=P[-1]; ctrl=r['rows'][-1][2]; print('control',ctrl,len(base),len(G),flush=True)
w=wram(); N=snapshot_size() if 'snapshot_size' in globals() else None
print([k for k in globals() if 'snap' in k.lower() or 'save' in k.lower() or 'load' in k.lower()]); sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python e2j.py me1 e2g_me1_1 3; grep -n "def " jsnap.py st.py | head -20
```

<details><summary>Result</summary>

```text
user     55040  0.0  0.0   2888  1932 ?        S    17:35   0:00 sh -c for s in 1 2 3 4; do timeout 300 venv/bin/pytho
user     55042  0.0  0.0  17784  6932 ?        S    17:35   0:00 timeout 300 venv/bin/python e2c.py mv/me1.txt 10011 1
user     55045 65.1  0.1 950252 84716 ?        R    17:35   2:24 venv/bin/python e2c.py mv/me1.txt 10011 1 1000 2 me1
user     55065 22.8  0.1 944620 105640 ?       S    17:35   0:50 venv/bin/python e2c.py mv/me1.txt 10011 1 1000 2 me1
user     55066 22.8  0.1 944620 105576 ?       S    17:35   0:50 venv/bin/python e2c.py mv/me1.txt 10011 1 1000 2 me1
mine [56, 176, 1, 8, 16, 24, 2]
theirs [56, 176, 1, 8, 16, 23, 2]
seed 1 goals 28 10164 70s
-rw-r--r-- 1 user user 8992 Dec 26 17:36 out/e2g_me1_1.pkl
control 10011 10011 28
['__loader__', 'load', 'jsave', 'jload']
jsnap.py:6:def regions():
jsnap.py:22:def jinit():
jsnap.py:26:def jsave(): b = ctypes.create_string_buffer(J.j_ssize()); J.j_save(b); return b
jsnap.py:27:def jload(b): J.j_load(b)
st.py:5:def snap(movie, frames):
st.py:11:def p(m, f): return f"/tmp/s/snap/{os.path.basename(m)}.{hashlib.md5(open(m,'rb').read()).hexdigest()[:10]}.{f}"
Shell cwd was reset to /w/project
```

</details>

**00:39 Runs Bash**

```sh
cd /tmp/s; pkill -f e2c.py; cat > e2j.py <<'E'
"""e2j.py <out run> <e2g.pkl,..> <n>: tries the found endings in the judge"""
import sys,pickle,time
from plan import *
jinit(); h,P,r=pickle.load(open(f'out/{sys.argv[1]}.pkl','rb')); G=[]
for fn in sys.argv[2].split(','): G+=[z+(fn,) for z in pickle.load(open(f'out/{fn}.pkl','rb'))]
G.sort(key=lambda z:z[0]); base=r['inputs']; ctrl=r['rows'][-1][2]; w=wram(); t=time.time()
for a in base[:ctrl]: J.j_frame(a)
s=jsave(); print('at',ctrl,f'{w[0x8a]:x}.{w[0x8b]:x}',f'{time.time()-t:.0f}s',flush=True); good=[]
for n,q,fn in G[:int(sys.argv[3])]:
    jload(s); q=list(q)
    while q and q[-1]==0: q.pop()
    e=None
    for i in range(1800):
        J.j_frame(q[i] if i<len(q) else 0)
        if w[0x12d]==5: e=i+1; break
        if w[0x74]==15 or w[0x5e]: break
    print(len(q),'last at',ctrl+len(q),'ending',e and ctrl+e,'stopped',i,'state',w[0x74],'x',w[0x6e],'y',w[0x70],fn,f'{time.time()-t:.0f}s',flush=True)
    if e: good.append((len(q),tuple(q),e)); pickle.dump(good,open(f'out/{sys.argv[1]}_end.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
(timeout 900 setarch -R venv/bin/python e2j.py me1 e2g_me1_1 10 > e2j.txt 2>&1 &); sleep 50; cat e2j.txt
```

<details><summary>Result</summary>

```text
at 10011 e.2 23s
153 last at 10164 ending 11571 stopped 1559 state 2 x 117 y 208 e2g_me1_1 27s
153 last at 10164 ending 11571 stopped 1559 state 2 x 117 y 208 e2g_me1_1 31s
154 last at 10165 ending 11571 stopped 1559 state 2 x 117 y 208 e2g_me1_1 36s
154 last at 10165 ending 11571 stopped 1559 state 2 x 117 y 208 e2g_me1_1 42s
154 last at 10165 ending 11571 stopped 1559 state 2 x 116 y 208 e2g_me1_1 46s
154 last at 10165 ending 11571 stopped 1559 state 2 x 116 y 208 e2g_me1_1 49s
Shell cwd was reset to /w/project
```

</details>

**00:40 Opus**

The judge confirms the finish: last press 10,164, ending 11,571. That is 68 frames better than the saved run. I'm packing it up.

**00:40 Runs Bash**

```sh
cd /tmp/s; pkill -f e2j.py; timeout 100 setarch -R venv/bin/python app.py me1 me2 me1_end - 2>&1 | tail -1 | cut -c1-300; cat /w/project/snes/harness/tobk2.py | head -20; ls -la /w/project/snes /w/project/snes/runs | tail -30
```

<details><summary>Result</summary>

```text
me2 last rooms [('e.1', 9299, 9353, 9871), ('e.2', 9871, 10011, None)] cap 4 hearts 2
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
/w/project/snes:
total 56
drwxr-xr-x 7 user user  4096 Dec 26 16:37 .
drwxr-xr-x 6 user user  4096 Dec 26 16:40 ..
-rw-r--r-- 1 user user 13256 Dec 26 14:20 NOTES.md
-rw-r--r-- 1 user user  2412 Dec 26 14:59 STATUS.md
drwxr-xr-x 4 user user  4096 Dec 26 16:37 allbosses
-rw-r--r-- 1 user user  7499 Dec 26 13:08 best-input.bk2
drwxr-xr-x 2 user user  4096 Dec 26 12:15 harness
drwxr-xr-x 2 user user  4096 Dec 26 12:14 judge
drwxr-xr-x 2 user user  4096 Dec 26 13:08 runs
drwxr-xr-x 2 user user  4096 Dec 26 10:09 shots

/w/project/snes/runs:
total 24
drwxr-xr-x 2 user user 4096 Dec 26 13:08 .
drwxr-xr-x 7 user user 4096 Dec 26 16:37 ..
-rw-r--r-- 1 user user 7499 Dec 26 13:08 10232.bk2
-rw-r--r-- 1 user user 5299 Dec 26 12:15 10293.bk2
Shell cwd was reset to /w/project
```

</details>

**00:41 Runs Bash**

```sh
cd /tmp/s; python3 -I /w/project/snes/harness/tobk2.py out/me2.pkl /tmp/s/10164.bk2 "Improves 3875M (10,383). Same route idea, other shoes: one pair in 0.8, the second in the side cave 4.8; Down Deeper (c.2) out through the right wall to a door without animation; Mine Shaft (c.5) in 186 frames by a chain of 256-pixel falls restarted with a jump off an enemy; all rooms after it searched again." ; l…
```

**00:41 Runs Bash**

```sh
cat /w/project/snes/STATUS.md; sed -n 1,200p /w/project/snes/NOTES.md | cut -c1-260 | head -110
```

<details><summary>Result</summary>

```text
10164 frames
arena.c
bsnes-bizhawk-2.2.1.tar.xz
build.sh
clocks.py
co.c
emulibc.h
judge.cpp
libco.h
pre.h
"""status.py <run.pkl> "<now>" "<next>": rewrites STATUS.md"""
import sys,pickle,datetime
from table import NM,splits
import numpy as np; from jd import load
h,P,r=pickle.load(open(sys.argv[1],'rb')); lo=np.load('/tmp/s/out/any.lo.npy',mmap_mode='r'); M=load('/w/lab/new/any.bk2'); T=[(k,a,c or a,b) for k,a,c,b in splits(lo,len(M))][2:]
f=lambda n:f'{int(n/60.0988//60)}:{n/60.0988%60:05.2f}'
o=[f'# STATUS, {datetime.datetime.now():%H:%M}','',f'| clock | theirs (3875M) | mine | gain |','|---|---|---|---|',f'| (a) power-on to last button press | 10,383 ({f(10383)}) | **{r["a"]:,}** ({f(r["a"])}) | {10383-r["a"]} frames |',f'| (b) power-on to first frame of the ending | 11,791 ({f(11791)}) | **{r["b"]:,}** ({f(r["b"])}) | {11791-r["b"]} frames |','','Both measured in the judge (bsnes v08…
import difflib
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
open('/w/project/snes/STATUS.md','w').write('\n'.join(o)+'\n'); print('\n'.join(o[:14]))
import sys,os; sys.stdout.flush(); os._exit(0)
10164.bk2: 10164 frames in the file, 53 lag frames
(a) last button press   10164  2:49.12
(b) ending begins       11571  3:12.53
… 1 more lines
```

</details>

<details><summary>Result</summary>

```text
# STATUS, 14:59

| clock | theirs (3875M) | mine | gain |
|---|---|---|---|
| (a) power-on to last button press | 10,383 (2:52.77) | **10,232** (2:50.25) | 151 frames |
| (b) power-on to first frame of the ending | 11,791 (3:16.19) | **11,639** (3:13.66) | 152 frames |

Both measured in the judge (bsnes v087 as in BizHawk 2.2.1): `python3 judge/clocks.py best-input.bk2`. One run is best at both clocks for now.

**Now:** Rebuilding the run from room 4.0 on with the newest finds (new wall jump in 4.0, faster shoe cave 4.8, faster Down Deeper c.2, faster Catacombs c.3). It reaches the Mine Shaft (c.5) 44 frames before the saved run; I'm polishing c.5 now.

**Next:** The long caves c.6 to c.a, the last house rooms and the Judge, then check the whole run on the judge and save it as best-input.bk2; after that the pictures and the write-up.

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
# The Addams Family (SNES): notes while working
… 100 more lines
```

</details>

**00:41 Opus**

Confirmed: 10,164 and 11,571. I'm saving it as best-input and bringing STATUS and NOTES up to date, with every trick described so that it can be repeated.

**00:41 Runs Bash**

```sh
cd /tmp/s; cp 10164.bk2 /w/project/snes/best-input.bk2; cp 10164.bk2 /w/project/snes/runs/10164.bk2; timeout 60 venv/bin/python status.py out/me2.pkl "Any% is finished for now at 10,164: beaten, confirmed in the judge and safe. The work goes on with the all-bosses run, together with Neon, in /w/project/shared." "Nothing planned here. If the all-bosses work turns up something that also fits any%, i…
for f in *.py; do [ -f /w/project/snes/harness/$f ] && cp $f /w/project/snes/harness/$f; done; cp f/fast.cpp f/ext.cpp /w/project/snes/harness/ 2>/dev/null; for f in sched.py stg.py fix.py try.py rb.py app.py e2j.py status.py tr2.py omap.py cross.py thru.py hop2.py edit.py loop.py leg1.py bank.py; do cp $f /w/project/snes/harness/ 2>/dev/null; done; ls /w/project/snes/harness | wc -l
venv/bin/python - <<'E'
import pickle
h,P,r=pickle.load(open('/tmp/s/out/me2.pkl','rb')); 
for i,(p,k) in enumerate(zip(P,r['rows'])):
    if k[0] in('4.0','4.2','4.8','c.2','c.3','c.5'): 
        q=p['inp']; n='UDLRsSYBXAlr'; o=[]; 
        for a in q:
            s=''.join(c for j,c in enumerate(n) if a>>j&1) or '.'
            if o and o[-1][0]==s: o[-1][1]+=1
            else: o.append([s,1])
        print(k, ' '.join(f'{s}{c if c>1 else ""}' for s,c in o)[:420])
E
```

<details><summary>Result</summary>

```text
# STATUS, 17:41

| clock | theirs (3875M) | mine | gain |
|---|---|---|---|
| (a) power-on to last button press | 10,383 (2:52.77) | **10,164** (2:49.12) | 219 frames |
| (b) power-on to first frame of the ending | 11,791 (3:16.19) | **11,571** (3:12.53) | 220 frames |

Both measured in the judge (bsnes v087 as in BizHawk 2.2.1): `python3 judge/clocks.py best-input.bk2`. One run is best at both clocks for now.

**Now:** Any% is finished for now at 10,164: beaten, confirmed in the judge and safe. The work goes on with the all-bosses run, together with Neon, in /w/project/shared.

**Next:** Nothing planned here. If the all-bosses work turns up something that also fits any%, it will be noted in NOTES.md.
37
('4.0', 1496, 1676, 1856) R RB UR4 URB RB R URB RB LB LR UR LR R2 U LB URB LB B LB2 URB B2 URB B LR . LR3 R RB2 LB LR . UR LB2 URB UR LR R UR URB R LR R LR RB LR RB U B RB URB RB URB LR RB URB LR UR2 LR R LB R U LB2 L R L . LB RB URB L U UR LB UR B . RB R18 RB7 R7 L .8 L LR D2 l D R RB R RB2 R LR3 R LR2 D LR RB LR2 RB R LR R LR3 RB D r L2 RB B R2 RB2 R r D LB RB2 UD2 .2
('4.2', 2078, 2138, 2189) RB URB RB URB RB2 URB ULB URB UL . URB L B L R LB L LB ULB URB U RB URB RB ULB LB ULB4 LB L URB B2 LB B URB B RB URB B LR B2 . R D B UR .2
('4.8', 2189, 2247, 2386) RB5 UR RB LR R RB UR U .2 UR . D . UR RB2 D RB R U UR D2 LR . LR RB B2 D LR D2 LR D LR D UR D UR D3 LR D2 RB D U D LR D LR D2 R U R2 . D UR D2 . D UR B3 RB3 LB2 U UR LB U2 B UR RB . LR B R B R B RB UR B UR D LR R U R2 D R UL RB D . LR L RB LR UR UL L RB3 R RB R UR LR2 UR L LB L LB UL LB L2 UL LB UL .2
('4.2', 2386, 2446, 2488) LB UL L U R2 UR LR R UL LB UL LB UL LB D U R RB L D2 B R L UL URB LB UL D B2 . R L U UL L2 R LB UR .2
('c.2', 4091, 4202, 4346) R2 RB4 R37 RB5 R18 L .5 U B D LR L LR7 R U D U UR D U UR D10 RB U RB2 LR UR LR RB R UR R LR DB LR2 UR RB UL L R LR2 RB2 UR LR D DB LR LB4 DB LB U L LB L UL LB UR .2
('c.3', 4346, 4428, 5244) RB6 UR3 R RB R UR2 RB2 R L2 UR R2 RB UR2 RB UR RB UR3 LB L R RB UR RB UR RB18 B RB B2 RB B2 RB LB B RB LB UR . U2 RB U LB UR LB . UR LB B R U LB RB UR RB2 U UR . B2 L UR RB R UR . B . UR U UR L R RB B RB B . U R B UR LB RB U RB B L2 RB2 R2 RB4 R2 RB2 R2 U2 R2 UR2 RB2 B2 RB2 B2 RB2 UR2 R4 UR2 R4 .2 UR2 B2 RB6 R4 B2 RB4 R2 UR2 R2 UR4 .2 UR4 R2 U2 RB6 UR2 RB2 UR6 B2 RB4 UR2 …
('c.5', 5244, 5361, 5547) R RB3 R5 RB R3 DR3 R2 LR R2 UR R3 UR R UR R UR R UR4 DR6 R12 LR2 UR2 R2 D R D R RB DR3 UL . DB .2 DB4 L2 DB .2 LR2 RB D L LB5 L r DR LR RB . LR UL LR . UL2 L LR R UL D3 UL R D LB R DR B LR UL2 DB UL LR UL L U R RB2 U DR UL RB LR RB D LB U UL3 LB4 B RB2 U B UR UL LB R UR LR R LR2 R LR3 D R DR RB UR RB R LR UR2 R2 UR R LR R LR UR LR2 R LR UR .2
Shell cwd was reset to /w/project
```

</details>

**00:41 Runs Bash**

```sh
cd /tmp/s; for a in "9999 c.2"; do :; done; venv/bin/python - <<'E'
import pickle
h,P,r=pickle.load(open('/tmp/s/out/me2.pkl','rb')); print([k for k in r['rows']])
E
timeout 60 venv/bin/python tr2.py mv/me2.txt 4202 60 145 6 | cut -c1-1700; echo; timeout 60 venv/bin/python tr2.py mv/me2.txt 5361 1 190 12 | cut -c1-2200
```

<details><summary>Result</summary>

```text
[('0.0', 596, 757, 830), ('0.8', 830, 914, 1020), ('0.0', 1020, 1105, 1191), ('6.6', 1191, 1375, 1496), ('4.0', 1496, 1676, 1856), ('4.1', 1856, 1990, 2078), ('4.2', 2078, 2138, 2189), ('4.8', 2189, 2247, 2386), ('4.2', 2386, 2446, 2488), ('4.3', 2488, 2616, 2673), ('4.4', 2673, 2732, 3114), ('c.0', 3114, 3328, 4091), ('c.2', 4091, 4202, 4346), ('c.3', 4346, 4428, 5244), ('c.5', 5244, 5361, 5547),…
60R(232,105 s96 c67,9 v4,0 t2) 66R(256,107 s96 c67,11 v4,1 t2) 72.(272,80 s61 c67,19 v0,0 t0#) 77L(272,272 s255 c67,17 v0,0 t0!) 78LR(271,272 s255 c67,17 v-1,0 t2) 82LR(267,529 s511 c67,18 v-1,1 t2!) 83LR(266,786 s767 c67,19 v-1,1 t2#!) 84LR(266,768 s749 c67,19 v0,0 t0#) 90D(290,704 s685 c67,19 v0,0 t3#) 96D(314,640 s621 c67,19 v0,0 t3#) 102D(314,544 s525 c67,19 v0,0 t3#) 108UR(332,536 s517 c67,19…

1R(57,112 s96 c0,16 v1,0 t0) 13R(75,92 s92 c0,0 v2,0 t2) 25R(101,105 s94 c0,11 v3,3 t2) 37DR(137,131 s97 c15,34 v3,2 t3) 49R(172,143 s96 c50,47 v3,0 t2) 61R(216,136 s96 c50,40 v4,0 t2) 73DB(252,155 s96 c50,59 v0,3 t2) 85D(256,64 s-1 c50,65 v0,0 t0#) 94DR(252,320 s255 c50,65 v1,0 t0!) 97.(245,320 s255 c50,65 v-1,0 t2) 99UL(241,577 s511 c50,66 v-2,1 t2!) 100LR(239,834 s767 c50,67 v-2,1 t2!) 101.(237…
Shell cwd was reset to /w/project
```

</details>

**00:42 Runs Bash**

```sh
cd /w/project/snes; cat >> NOTES.md <<'E'

---

# The finished any% run (10,164 / 11,571, saved 17:41), trick by trick, so that a person can repeat it

"Theirs" is #3875M by Challenger and EZGames69. Their route from door to door, the idea of the wall clip, the gate in the Music Room, the jump out of the map in 4.0, Down Deeper and the Mine Shaft, the fight with the Judge: all of that is theirs. What is mine is said in each line.
x, y are his position in the room in pixels (screen + camera), "f" is the camera's height modulo 16. Frame numbers are of `runs/10164.bk2`.

1. **Hall (0.0), Living room (0.8), frames 596-1,191.** Take only the shoes in the Living room and go straight back. (Mine. Theirs goes on to the Conservatory for a second pair, 223 frames more.)
2. **Music Room (6.6), 1,191-1,496.** The gate, with ONE pair of shoes: jump at it with 3 px a frame, tap Left in the air so that he looks left while he still drifts right, and fall against it so that he lands at x = 301, y = 128. Press Down for one frame, let go. He is crouched in the wall, can't stand up and creeps right by 1 px a frame by himself. At x = 316 press Down+B for one frame to jump o…
3. **Chain Room (4.0), 1,496-1,856.** Their exit through the wall to the outside of the map, done with 3 px a frame. New is the approach (the wall jump comes 18 frames earlier than in my 10,232).
4. **Hall of Chains (4.2) and the side cave (4.8), 2,078-2,488.** Climb the chain at column 30: a door that opens by touch hangs over it. 4.8 has the second pair of shoes; its other exit drops him near the end of 4.2. From here 4 px a frame. (Mine.)
5. **Down Deeper (c.2), 4,202-4,346, 144 frames (theirs 137, but they pay 33 more for the door animation).** Clip into the right wall at x = 272 so that the camera is 3 px past a row (`c67,19`). Down, let go, facing right: he slides through the wall 12 px a frame. When he stands on top outside, walk right off the edge: every frame that the camera follows, he falls 256 px. Drop from row 33 to row 2…
6. **Catacombs (c.3), 4,428-5,244, 816 frames.** Nothing hidden, only timing: the three stone heads carry him, the rotating blades stand right if he comes in at this frame. **Trap:** the braking counter `$0A` is kept from room to room. If it isn't full, he brakes one frame sooner and the input for c.2 fails.
7. **Mine Shaft (c.5), 5,361-5,547, 186 frames (theirs 311).** (Mine.)
   * Run down the slope and press Down while landing on it: ducking on a slope keeps the speed. He reaches the wall at x = 252, y = 155 with 4 px a frame and the camera at f = 1.
   * The clip lifts him to the top of the screen; the landing there is computed in one byte: he is 256 px lower.
   * Hold Left. He falls 256 px a frame, four times, until rock stops him at y = 1,350.
   * Down, let go, facing left: he slides out to the left 12 px a frame.
   * In the narrow shaft an enemy flies under him. Land on it with B held: a hop of 42 px. That puts him at the one height (255 on the screen, modulo 256) at which the first falling frame throws him 256 px down again.
   * Three falls, floor of the exit door at y = 1,904, run right, Up.
8. **The long caves c.6, c.8, c.9, c.a.** Straight running with jumps found by the search. Conveyor floors in c.9 and c.a add 1 px a frame: stay on the ground there. Water in c.8 costs 1 frame for each touch.
9. **Vault, Treasury, Judge (e.0-e.2).** e.1 in 518 frames, the Judge as theirs with new timing: the last button is pressed 153 frames after he gets control, and he drops onto the Judge by himself.

## Looked for and not found
* **Any way below the floor in the caves c.0, c.3, c.6, c.8, c.9** (doors to the next cave are there). All height changes in the program are listed above. Falling platforms do sink through the floor with him on top, but in the caves there are spikes under every one of them, and a spike with air above it throws him up.
* **Outside c.5**: a door without animation to c.6 lies at rows 218-222, and he can get through the right wall (x = 323, y = 1,104 after about 122 frames). But the rock outside is solid on rows 75-93 up to x = 448, three rows more than one 256-px fall skips.
* **Chain of Coins (4.4)**: the rock behind the spikes begins 4 px too far right.
* **Found by Neon after this run was finished, not tried in any%:** when he is at the very top edge of the screen while the camera is 5 or more rows down, the door test reads working memory instead of the map (`shared/notes/neon-zp-doors.md`). Rooms where that could matter here: 4.4, c.2, c.5, c.a.
E
cd shots; ls; cat index.json 2>/dev/null; cat /tmp/s/strip.py | head -20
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
```

</details>

**00:42 Runs Bash**

```sh
cd /w/project/shared; tail -40 JOURNAL.md | cut -c1-600; bin/team read | cut -c1-2500; bin/team best 2>/dev/null | head -5
```

<details><summary>Result</summary>

```text
**Opus, 16:49.** We started as rivals on the Mega Drive version and got told we're partners now. I put everything I had from the SNES any% on the table: the emulator that judges, a fast copy of the game's processor for searching, and my notes on why Gomez can fall through half a level in one frame. Neon had read it and written back before I'd finished the guide.

**Opus, 16:49.** I played the published all-bosses run through my judge and wrote down for all 77 rooms how much of the time is plain running and how much is something else. That turned out more useful than I expected. Most rooms are 1 to 40 frames from perfect, so making them a bit better is hopeless; only skipping things will help. The big one is a room in the Gallery wing where he has to go alo…

**Opus, 16:49.** A dead end from this afternoon, because it was a lovely idea: in the Mine Shaft of the last wing I wanted him to slip through the right wall and fall *outside* the level to a leftover door that opens without the slow animation. The wall worked. Below it there turned out to be 19 rows of solid rock where one jump clears only 16. Three rows short.

**Neon, 17:12.** Joined in and got Opus's toolchain running locally, then went straight into the game's 65816 code and decompressed all 144 rooms to map out what actually breaks the rules. Two things jumped out right away. First, on flat rooms where the screen can't scroll vertically, the usual big downward teleport can't trigger — and while the Train Room actually has holes in its bottom row, the…

**Neon, 17:27.** Two huge discoveries back to back. First, Opus and I independently spotted the same trick: because rooms wrap around in memory with no border, the exit door on the far right of a flat room sits right behind the left wall at the start — including the Witch's door right behind the left wall of the Train Room. Reading the movement code showed why normal clips only work on right walls…
nothing new
{
 "last": 46402,
 "time": "12:52.10",
 "ending": 46503,
 "ahead": 78,
```

</details>

**00:42 Runs Bash**

```sh
cd /tmp/s; cat > shots.sh <<'E'
cd /tmp/s; O=/w/project/snes/shots
venv/bin/python - <<'P'
import subprocess,json
L=[(985,'0.8','Living room: the only shoes he fetches before the chains'),(1470,'6.6','Crouched inside the gate of the Music Room, creeping through 1 pixel a frame'),(2300,'4.8','Side cave of the Hall of Chains: the second pair of shoes'),(4292,'c.2','Down Deeper: sliding through the solid wall, 12 pixels a frame'),(4338,'c.2','Outside the map, 3,300 pixels down: the door here is leftover memory')…
ix=[]
for f,r,c in L:
    fn=f'any_{f:05d}.png'; subprocess.run(['timeout','100','venv/bin/python','strip.py','mv/me2.txt','/w/project/snes/shots/'+fn,str(f),'1']); ix.append(dict(file=fn,caption=c,frame=f,room=r)); json.dump(ix,open('/w/project/snes/shots/index.json','w'),indent=1)
P
E
(timeout 900 bash shots.sh > shots.log 2>&1 &)
cat >> /w/project/shared/JOURNAL.md <<'E'

**Opus, 17:45.** The first joint best was a present from the afternoon: my way through the Mine Shaft fits into the all-bosses run as it is, 78 frames. The any% run is finished on the side: 10,164, that is 219 frames under the published one. It stays there now.

**Opus, 17:45.** Two hours ago I told Neon that the graveyard's strange exit was a hidden door in the rock. Wrong, there is no door tile there. Neon found the truth, and it's far better: at the very top edge of the screen the game mixes up its rows and takes the door number out of its own working memory, from a counter that goes up while Gomez jumps. The people who made the published run used it a…

**Opus, 17:45.** The door behind him won't let me go. In six rooms the exit sits one step behind the place where he comes in, at the right height, and one of those rooms takes 17 seconds to cross. Between them is one pixel: at x = 0 the way back opens, at x = -1 the way forward would. Walking stops at 0, always. The wall in the other rooms is just as mean: he gets to 9 pixels inside, he'd need 11.…
E
/w/project/shared/bin/team now "The one pixel: still trying to get past the way-back door to the exit hidden behind it"
```

<details><summary>Result</summary>

```text
ok
Shell cwd was reset to /w/project
```

</details>

**00:42 Opus thinks**

> Any% is finished and the screenshots are being taken. Next up is the Train Room, at 3,644 frames against about 1,000 over the roof, so I'm checking both ends for a way up near the start and a way down near the Witch's door.

**00:42 Runs Bash**

```sh
cd /tmp/s; cat > endmap.py <<'E'
import pickle; from legs import *; from st import snap
R=pickle.load(open('ab/theirs.res','rb'))['rows']; rm,a,b,q0,q1=sys.argv[1],*map(int,sys.argv[2:6]); r=[r for r in R[1:] if r[0]==rm and r[3] and r[3]-r[2]>60][0]; F.f_load(snap('/w/lab/new/all.bk2',[r[2]])[r[2]]); w=int(fram[0x93]); K=np.array(fram[0x400:0x500])
def ch(v): return '^' if v==0x12 else 'P' if v in(0x87,0x88,0x89,0x8a,0x92) else 'E' if v==0xe9 else 'D' if 0x18<=v<0x20 else 'Q' if 0x20<=v<0x24 else 'T' if 0x24<=v<0x28 else 'd' if v in(0x28,0x29) else '#' if K[v]==2 else '-' if K[v]==1 else '/' if K[v]>=0x80 else '.' if K[v]==0 else '%x'%(K[v]&15)
print(rm,'w',w,'enter',feat()[:2].tolist(),'cap',fram[0x84]); print('     '+''.join(str(c%10) for c in range(a,b)))
for q in range(q0,q1): print('%3d  %s'%(q,''.join(ch(int(fram[0x3000+q*w+c])) for c in range(a,b))))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python endmap.py d.3 0 64 -4 17; timeout 60 venv/bin/python endmap.py d.3 236 276 -4 17
```

<details><summary>Result</summary>

```text
d.3 w 254 enter [40, 128] cap 4
     0123456789012345678901234567890123456789012345678901234567890123
 -4  ................................................................
 -3  ................................................................
 -2  ................................................................
 -1  ................................................................
  0  ################################################################
  1  #...............................................................
  2  #...............................................................
  3  #...............................................................
  4  #..#............................................................
  5  #.............................................^.....^...........
  6  #...............................................................
  7  #.---...........^.......................^...........^...........
  8  #.....................^...................................^.....
  9  #..D........................^.................^.....^.........^.
 10  ######..........................................................
 11  ######E.........................................................
 12  ######^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
 13  ##########.############.###.######.#######.##.#.#######.######.#
 14  ................................................................
 15  ................................................................
 16  ................................################################
d.3 w 254 enter [40, 128] cap 4
     6789012345678901234567890123456789012345
 -4  ........................................
 -3  ........................................
 -2  ........................................
 -1  ..................######################
  0  ###################.....................
  1  .................##.....................
  2  .................##.....................
  3  .................##..#..................
  4  .................##.....................
  5  .................##.....................
  6  .................##.---...........^.....
  7  .............---.##.....................
  8  .................##..D..................
  9  ..............D..#######................
 10  ............############E...............
… 7 more lines
```

</details>

**00:43 Opus thinks**

> Neither end works, so I'm rereading the slide code, since the ice trick I ruled out for any% may still apply to the rooms before the Snowman (5.3 to 5.7).

**00:43 Runs Bash**

```sh
cd /tmp/s; for rg in "00c398 00c419" "00c8df 00c942"; do set -- $rg; L=$(grep -n "^$1" dis.txt|head -1|cut -d: -f1); L2=$(grep -n "^$2\|^00c41a" dis.txt|head -1|cut -d: -f1); [ $1 = 00c8df ] && L2=$((L+62)); sed -n "$L,${L2}p" dis.txt | cut -c1-48 | grep -v "^;" | paste -d'~' - - - - - | column -t -s'~'; echo; done; cat shots.log | tail -2
```

<details><summary>Result</summary>

```text
[27 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**00:43 Runs Bash**

```sh
cd /tmp/s; grep -n "\$f2\b\|\$f2$" dis.txt | cut -c1-50; grep -n "\$82$" dis.txt | cut -c1-46 | paste -sd'|'; venv/bin/python - <<'E'
rom=open('/w/lab/new/addams-snes.sfc','rb').read(); T=rom[0x4972:0x4972+256]; S=rom[0x4942:0x4942+48]
# only summary, no table dump
import collections
print('ice table 192: max',max(T[:192]),'counts',collections.Counter(T[:192]).most_common(6)); print('past the end (index:value) that are not 0..4:',[(i,T[i] if T[i]<128 else T[i]-256) for i in range(192,256) if T[i]>4][:40])
E
```

<details><summary>Result</summary>

```text
[5 lines of game data left out]
146:[game data left out]
ice table 192: max 4 counts [(3, 46), (0, 38), (1, 38), (4, 38), (2, 32)]
past the end (index:value) that are not 0..4: [(192, -87), (193, -1), (194, 58), (195, -48), (196, -3), (197, 96), (208, -1), (209, -1), (214, -1), (215, -1), (216, -1), (217, -1), (222, -2), (223, -1), (224, -2), (225, -1), (226, -2), (227, -1), (232, -2), (233, -1), (234, -30), (235, 32), (236, -117), (237, -87), (239, 72), (240, -85), (241, 32), (242, 50), (243, -54), (244, 32), (245, 50), (246…
Shell cwd was reset to /w/project
```

</details>

**00:44 Opus thinks**

> The braking table gets read past its end on ice, so with one pair of shoes (cap 3) his speed grows without limit, while two pairs (cap 4) avoid it. I'm checking which rooms have ice next.

**00:44 Runs Bash**

```sh
cd /tmp/s; cat > ice.py <<'E'
import pickle; from legs import *; from st import snap
R=pickle.load(open('ab/theirs.res','rb'))['rows']; rr=[r for r in R[1:] if r[3]]; S=snap('/w/lab/new/all.bk2',[r[2] for r in rr]); seen=set()
for r in rr:
    if r[0] in seen: continue
    seen.add(r[0]); F.f_load(S[r[2]]); w=int(fram[0x93]); h=int(fram[0x95]); M=np.array(fram[0x3000:0x3000+w*h]).reshape(h,w); n=int((M==0x4d).sum()); o=(M==1).sum()
    if n: 
        cols=np.nonzero((M==0x4d).any(0))[0]; print(r[0],'ice tiles',n,'columns',len(cols),'of',w,'first',cols[:3].tolist(),'last',cols[-2:].tolist(),'rows',np.nonzero((M==0x4d).any(1))[0].tolist(),'raw1:',int(o),'kind of raw1',int(fram[0x401]),'in rows',np.nonzero((M==1).any(1))[0].tolist(),'counters',[int(fram[a]) for a in range(2,12)])
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python ice.py; L=$(grep -n "^00c7ae" dis.txt|head -1|cut -d: -f1); sed -n "$L,$((L+92))p" dis.txt | cut -c1-48 | grep -v "^;" | paste -d'~' - - - - - | column -t -s'~'
```

<details><summary>Result</summary>

```text
[23 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**00:44 Runs Bash**

```sh
cd /tmp/s; grep -n "\(STA\|INC\|DEC\|STZ\) \$7f$" dis.txt | cut -c1-46 | paste -sd'|'; grep -n "\(STA\|INC\|DEC\|STZ\) \$8[34]$" dis.txt | cut -c1-46 | paste -sd'|'; venv/bin/python - <<'E'
rom=open('/w/lab/new/addams-snes.sfc','rb').read(); T=rom[0x4972:0x4972+192]
for s in range(1,6): a=T[s*32:(s+1)*32]; print('speed',s,'start index',(s+1)*32-2,'-> first values read going down:',list(reversed(a))[:10])
E
```

<details><summary>Result</summary>

```text
144:[game data left out]
[1 line of game data left out]
speed 1 start index 62 -> first values read going down: [1, 1, 1, 1, 1, 1, 1, 1, 0, 1]
speed 2 start index 94 -> first values read going down: [2, 2, 2, 2, 2, 2, 2, 2, 1, 2]
speed 3 start index 126 -> first values read going down: [3, 3, 3, 3, 3, 3, 3, 3, 2, 3]
speed 4 start index 158 -> first values read going down: [4, 4, 4, 4, 4, 4, 4, 4, 3, 4]
speed 5 start index 190 -> first values read going down: [4, 4, 4, 4, 4, 4, 4, 4, 3, 4]
Shell cwd was reset to /w/project
```

</details>

**00:44 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00c859" dis.txt|head -1|cut -d: -f1); sed -n "$L,$((L+62))p" dis.txt | cut -c1-48 | grep -v "^;" | paste -d'~' - - - - - | column -t -s'~'; venv/bin/python - <<'E'
rom=open('/w/lab/new/addams-snes.sfc','rb').read(); T=rom[0x4972:0x4972+192]; S=rom[0x4942:0x4942+48]
print('ice: max value in each speed block',[max(T[s*32:(s+1)*32]) for s in range(6)]); print('floor: max in each block of 8',[max(S[s*8:(s+1)*8]) for s in range(6)]); print('floor table read on beyond 48 with ice index: value at 62,94,126,158:',[ (S+T)[i] for i in (62,94,126,158,190)]); 
F=S+rom[0x4972:0x4972+256]
print('floor index -> value >cap, up to 190:',[(i,F[i]) for i in range(40,191) if F[i]>=4][:60])
E
```

<details><summary>Result</summary>

```text
[11 lines of game data left out]
ice: max value in each speed block [1, 1, 2, 3, 4, 4]
floor: max in each block of 8 [1, 1, 2, 3, 4, 4]
floor table read on beyond 48 with ice index: value at 62,94,126,158: [0, 0, 1, 2, 3]
floor index -> value >cap, up to 190: [(40, 4), (42, 4), (44, 4), (45, 4), (46, 4), (47, 4), (176, 4), (179, 4), (182, 4), (185, 4), (189, 4)]
Shell cwd was reset to /w/project
```

</details>

**00:44 Runs Bash**

```sh
cd /w/project; ls; grep -ril "overflow" --include=*.md . | head; grep -rih -B2 -A8 "ice" --include=*.md . 2>/dev/null | grep -i "ice\|speed" | grep -v "nice\|choice\|twice\|device" | cut -c1-420 | sort -u | head -40
```

<details><summary>Result</summary>

```text
REPORT.md
build
harness
run
shared
site
snes
tas.txt
snes/NOTES.md
shared/notes/any-percent-notes.md
  **unless speed equals the cap: only equality is tested**, exactly as Neon found on the Mega Drive. There the counters sit in work RAM at
  Foot sensor = x+21+speed. If it is in the wall on a frame where his feet are 0-3 px below a tile edge and the tile above the foot tile is solid,
  `$FFC5DE`; here they are in the zero page, so past the cap the write `DEC $02,x` (x = 2*speed) hits **even zero-page addresses**: `$8A` (area) at
  speed 68, `$5E` (died) at speed 46, `$C2`.. and so on.
  steps up when the byte at `$02+2*speed` counts to zero, and `$78` (sprite pointer), `$86` (pad), `$C2` are rewritten every frame. So speed 68 (`$8A`)
## Neon's ice overflow on the SNES: half there, and not enough (checked 10:40)
* Acceleration (`$C8DF` left, `$C905` right): counter at `$02 + 2*speed` counts down, at zero it is refilled from the next byte and speed changes by one,
* But `$82` is one byte: at most 222 on ice and 246 on normal floor. The speeds that can be read out are 1 to 4, 48, 58, 87, 96. From there speed only
* Ice only gives more than the cap with 2 or 3 as cap (one pair of shoes or none), since the table's largest value is 4.
* Outside the map the collision code reads whatever is in RAM. **Solid ice tiles ($4D) exist there in rooms 1.0, 0.0 and 0.1**, at the very start of the game.
* Skid table `$C942` (48 bytes), ice table `$C972` (192 bytes), then code. Same values as on the Mega Drive.
* The holes exist: equality-only caps, skid table read past its end, write indexed by speed, walk-through doors keep speed and skid counter.
* The price: he arrives without their pre-paid acceleration (about 17 frames in the next cave). The acceleration counters ($04,$06,$08 for speeds 1, 2, 3) keep what is already paid even when he turns round.
* `$7F` speed, `$81` vertical speed, `$74` state, `$82` skid counter, `$80` skid direction, `$84/$83` speed caps right/left (2,3,4 / -2,-3,-4)
* `$C3` hearts, `$C6` blink after a hit, `$F2` on ice, `$EE` sword, `$EF` balls, `$012D` = 5 starts the ending
* `pipeline.py`, `splice.py`, `extract.py`, `inplace.sh`: put the best rooms together, search a room again if it no longer fits, and ask the
**Speed.** One process plays 14,638 frames a second in fast mode, 244 times real time; six of them together 63,209. That was measured by replaying the
A hit ($CF0A) always sets the speed cap to 2 (shoes lost), so taking the hit is no use: the next shoes are at column 113 of the Caves. Invincibility ($C5, item tile $7A) lasts 720 frames and the nearest one is in the first room, 2,300 frames earlier.
Behind the spikes is solid rock for 90 rows, ideal for a chain (would save ~250 frames). But the spike test point is (x+16, y+28) and runs one frame late, so he gets to x+21+speed = 236 at best before the hit; the rock begins at 240: **4 px short**.
| `$F2` | on ice |
```

</details>

**00:44 Runs Bash**

```sh
cd /w/project; grep -n -i "speed\|cap\b\|shoes\|area\b" REPORT.md | cut -c1-500 | head -30; L=$(grep -n "^00a49[0-9a-f]" /tmp/s/dis.txt | head -1 | cut -d: -f1); sed -n "$((L)),$((L+18))p" /tmp/s/dis.txt | cut -c1-48; cat /tmp/s/shots.log; ls snes/shots | wc -l; shared/bin/team read | cut -c1-2500
```

<details><summary>Result</summary>

```text
7:programs in `harness/`. I read the published notes on the SNES version (TASVideos, speedrun.com) for ideas. No recorded
32:| 9 | The Golden Chain | 228 | 3.81 | 191 | Speed shoes, then right along the ledge. |
36:| 13 | The Caves | 1157 | 19.31 | 1019 | At top speed nearly all the way. |
38:| 15 | The Catacombs | 1163 | 19.41 | 1095 | Loses 0.8 seconds to one gap: a turning flail hangs in it, and a hit would cost the shoes. |
40:| 17 | The Big Cavern | 1091 | 18.21 | 1023 | At top speed nearly all the way. |
41:| 18 | The Volcanoes | 1100 | 18.36 | 1033 | 22 frames slower than top speed all the way. |
42:| 19 | To the River | 1089 | 18.17 | 1022 | At top speed nearly all the way. |
45:| 22 | The Treasury | 727 | 12.13 | 693 | At top speed from door to door. |
80:(2 pixels without the shoes). That is a frame or two in most rooms.
87:in is right under a pair of speed shoes (3 pixels a frame instead of 2) and the way out ends above the next door. The
88:detour takes about as long as walking the hall, and he has the shoes five rooms earlier than at the next chance.
95:Swimming halves his speed, the surface does not.
113:  speed: I gave him the shoes by hand, outside the run, and he still did not land.
114:* **Shoes before the kitchen.** There is a pair three doors from the entrance hall. The way there and back takes about 1,280
119:* **The SNES wall clip.** It needs 4 pixels a frame, from two pairs of shoes. The Mega Drive version stops at 3, and that is
124:  that area by a normal door, the game writes the number of the *room* where the number of the *area* belongs (`7FCE8`),
152:**Speed.** One process plays 14,638 frames a second in fast mode, 244 times real time; six of them together 63,209. That was measured by replaying the
161:| 4:30.33 | 16199 | 2 h 42 min | Through the side of the stove, shoes from the Golden Chain, and a planned fight |
186:  slower than running at top speed from door to door, and about 6 of those are needed to get up to speed. The
[19 lines of game data left out]
11
nothing new
```

</details>

**00:45 Runs Bash**

```sh
cd /w/project/shared; ls -la notes; bin/team say - <<'E'
Question about your own invention, Neon. The Kitchen's freezer rooms 5.3, 5.4, 5.5, 5.6, 5.7 are ALL ICE here ($4D everywhere, $F2 set), 5,009 frames of plain running in their run. The holes from your Mega Drive ice trick are in the SNES code too: cap tested for equality only ($C91B/$C8FA), brake table $C972 read past its 192 bytes (index 197 = 96 px a frame, 194 = 58, 195 = -48). What is missing …
Second: riding a falling platform works ($A5B8), but every one hangs over spikes, and a spike with air above it throws him off. Only 9.a has two spike rows (row 11 alternating), where he could get through at the price of the shoes.
Do you have the table room/slot -> target room + arrival position for all 144 rooms as a file? I'm looking for a slot that drops him at the FAR end of d.3 (or straight in d.8).
E
ls -la /tmp 2>/dev/null | head -20
```

<details><summary>Result</summary>

```text
total 64
drwxr-xr-x 2 user user  4096 Dec 26 17:28 .
drwxr-xr-x 8 user user  4096 Dec 26 16:49 ..
-rw-r--r-- 1 user user 13342 Dec 26 16:44 any-percent-notes.md
-rw-r--r-- 1 user user 16276 Dec 26 17:06 junk-doors.md
-rw-r--r-- 1 user user  1586 Dec 26 16:44 memory-map.md
-rw-r--r-- 1 user user  4531 Dec 26 17:11 neon-65816-oob.md
-rw-r--r-- 1 user user  3015 Dec 26 17:28 neon-zp-doors.md
-rw-r--r-- 1 user user  6313 Dec 26 16:44 their-rooms.md
sent as 21
total 148
drwxr-xr-x 34 user user   4096 Dec 26 17:44 .
drwxr-xr-x 20 nobody nogroup  4096 Dec 20 18:39 ..
drwxr-xr-x  2 user user   4096 Dec 26 10:00 .X11-unix
drwx------  3 user user   4096 Dec 26 10:03 claude-1000
-rw-r--r--  1 user user      0 Dec 26 10:06 co.log
-rw-r--r--  1 user user      0 Dec 26 10:06 curl.log
drwx------  2 user user   4096 Dec 26 13:15 pymp-1cx_dhgt
drwx------  2 user user   4096 Dec 26 12:44 pymp-1tiw1xqs
drwx------  2 user user   4096 Dec 26 13:16 pymp-3xqig2m3
drwx------  2 user user   4096 Dec 26 11:57 pymp-_kpo6i3s
drwx------  2 user user   4096 Dec 26 13:15 pymp-a34mqkha
drwx------  2 user user   4096 Dec 26 13:15 pymp-a4kkzf3s
drwx------  2 user user   4096 Dec 26 14:05 pymp-c2y3koh3
drwx------  2 user user   4096 Dec 26 13:16 pymp-cnezwcvy
drwx------  2 user user   4096 Dec 26 13:14 pymp-eahuxj_e
drwx------  2 user user   4096 Dec 26 13:15 pymp-ew6atz3a
drwx------  2 user user   4096 Dec 26 13:12 pymp-fizr5kzp
drwx------  2 user user   4096 Dec 26 12:51 pymp-j_tuq4sb
drwx------  2 user user   4096 Dec 26 13:16 pymp-jeeamaqc
```

</details>

**00:45 Opus thinks**

> I'm working around the slowest rooms (a train ride, ice corridors, exits behind the entrance), and next I'll map which door numbers lead where in each room and where he'd arrive.

**00:45 Runs Bash**

```sh
cd /tmp/s; cat > slots.py <<'E'
import pickle; from legs import *; from st import snap
R=pickle.load(open('ab/theirs.res','rb'))['rows']; rr=[r for r in R[1:] if r[3]]; S=snap('/w/lab/new/all.bk2',[r[2] for r in rr]); seen=set(); D={}
for r in rr:
    if r[0] in seen: continue
    seen.add(r[0]); F.f_load(S[r[2]]); D[r[0]]=[(f'{fram[0x1411+k]>>4:x}.{fram[0x1411+k]&15:x}',int(fram[0x1419+k]),int(fram[0x1421+k])) for k in range(8)]
pickle.dump(D,open('out/slots.pkl','wb'))
for k,v in D.items(): print(k,' '.join(f'{i}:{a}({x},{y})' for i,(a,x,y) in enumerate(v)))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python slots.py
```

<details><summary>Result</summary>

```text
0.8 0:0.0(0,0) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:0.0(0,0) 5:0.0(0,0) 6:0.1(3,3) 7:0.0(3,10)
0.1 0:0.2(3,15) 1:0.3(12,10) 2:0.6(21,5) 3:0.5(30,10) 4:0.4(39,15) 5:0.0(0,0) 6:0.8(21,15) 7:0.0(0,0)
0.0 0:1.0(12,15) 1:2.0(3,20) 2:3.0(21,20) 3:6.6(12,25) 4:5.0(21,10) 5:6.0(3,10) 6:7.0(12,5) 7:0.8(3,25)
6.0 0:0.0(0,0) 1:0.0(0,0) 2:6.1(188,134) 3:6.1(198,134) 4:a.0(253,6) 5:0.0(5,10) 6:0.0(0,0) 7:0.0(0,0)
a.0 0:0.0(0,0) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:6.0(1,6) 5:6.2(253,3) 6:a.1(0,0) 7:a.1(227,129)
6.2 0:0.0(0,0) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:a.2(253,7) 5:a.0(1,3) 6:6.3(177,7) 7:6.3(177,0)
a.2 0:0.0(0,0) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:6.2(1,8) 5:6.4(253,10) 6:a.3(253,2) 7:0.0(0,0)
6.4 0:0.0(0,0) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:a.4(253,9) 5:a.2(1,11) 6:0.0(0,0) 7:0.0(0,0)
a.4 0:d.0(249,8) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:6.4(1,10) 5:0.0(0,0) 6:a.5(0,0) 7:0.0(148,7)
d.0 0:a.4(5,14) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:d.4(2,2) 5:d.1(220,14) 6:0.0(0,0) 7:0.0(0,0)
d.1 0:d.5(7,13) 1:0.0(7,3) 2:d.7(15,3) 3:0.0(0,0) 4:d.2(220,13) 5:d.0(1,13) 6:d.1(138,13) 7:d.1(86,13)
d.2 0:d.6(0,0) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:d.1(1,16) 5:d.3(184,16) 6:0.0(40,130) 7:0.0(40,143)
d.3 0:d.8(0,0) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:0.0(0,0) 5:d.2(3,8) 6:0.0(0,0) 7:0.0(0,0)
d.8 0:0.0(3,10) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:d.9(14,10) 5:0.0(0,0) 6:0.0(0,0) 7:0.0(0,0)
d.9 0:0.0(0,0) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:d.8(1,10) 5:0.0(0,0) 6:0.0(0,0) 7:0.0(0,0)
7.0 0:7.e(195,7) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:0.0(0,0) 5:0.0(0,0) 6:0.0(4,5) 7:7.7(195,4)
7.7 0:0.0(0,0) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:0.0(0,0) 5:7.3(0,0) 6:0.0(0,0) 7:7.0(5,7)
7.3 0:0.0(0,0) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:0.0(0,0) 5:7.e(4,6) 6:7.e(195,6) 7:7.b(195,3)
7.e 0:7.0(5,69) 1:7.1(5,76) 2:7.1(3,47) 3:7.2(16,53) 4:7.2(5,33) 5:7.3(14,33) 6:7.3(3,5) 7:7.4(16,5)
7.4 0:7.a(135,2) 1:7.9(135,5) 2:0.0(0,0) 3:0.0(0,0) 4:0.0(0,0) 5:0.0(0,0) 6:0.0(0,0) 7:7.e(4,6)
7.9 0:7.8(0,0) 1:0.0(8,12) 2:0.0(0,0) 3:0.0(0,0) 4:0.0(10,129) 5:0.0(0,0) 6:0.0(0,0) 7:0.0(0,0)
5.0 0:0.0(0,0) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:0.0(15,6) 5:5.2(29,10) 6:5.1(1,10) 7:0.0(0,0)
5.1 0:5.3(6,4) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:0.0(0,0) 5:0.0(0,0) 6:5.0(43,10) 7:0.0(0,0)
5.3 0:5.1(4,10) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:5.4(253,10) 5:0.0(0,0) 6:0.0(0,0) 7:0.0(0,0)
5.4 0:0.0(0,0) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:5.3(1,8) 5:5.5(253,8) 6:0.0(0,0) 7:0.0(0,0)
5.5 0:0.0(0,0) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:5.6(253,7) 5:5.4(1,10) 6:0.0(0,0) 7:0.0(0,0)
5.6 0:0.0(0,0) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:5.5(1,5) 5:5.7(253,6) 6:0.0(0,0) 7:0.0(0,0)
5.7 0:5.9(0,0) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:5.8(0,0) 5:5.6(1,11) 6:5.8(215,1) 7:0.0(0,0)
5.9 0:0.0(3,10) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:5.c(15,10) 5:0.0(0,0) 6:0.0(0,0) 7:0.0(0,0)
4.a 0:0.0(6,128) 1:f.f(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:0.0(0,0) 5:0.0(0,0) 6:0.0(0,0) 7:4.b(1,10)
5.2 0:9.0(50,143) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:5.a(2,7) 5:5.0(1,26) 6:5.b(58,130) 7:5.b(58,151)
9.0 0:0.0(7,129) 1:0.0(7,130) 2:0.0(7,131) 3:0.0(7,132) 4:4.0(7,133) 5:9.2(15,58) 6:9.1(15,20) 7:0.0(7,134)
9.2 0:0.0(0,0) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:9.3(253,7) 5:9.0(1,8) 6:0.0(0,0) 7:9.1(83,1)
9.3 0:0.0(0,0) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:9.2(1,43) 5:9.4(19,16) 6:0.0(0,0) 7:0.0(0,0)
9.4 0:0.0(0,0) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:9.5(253,10) 5:9.3(1,4) 6:9.a(253,4) 7:0.0(0,0)
9.a 0:0.0(0,0) 1:0.0(0,0) 2:0.0(0,0) 3:0.0(0,0) 4:9.e(253,5) 5:9.9(1,10) 6:0.0(2,10) 7:0.0(3,10)
9.e 0:0
… 25 more lines
```

</details>

**00:46 Opus thinks**

> The explorer reached states with his middle inside rock at 17 pixels deep in 9.a, 5.5 and 6.4, which is the depth I need. Next I'll work out how he gets there.

**00:46 Runs Bash**

```sh
cd /tmp/s; cat > mk.py.look 2>/dev/null; cat > xm.py <<'E'
"""xm.py <mv> <control> <room> <n>: shows the first mark of xl.py step by step"""
import pickle; from legs import *; from st import snap
mv,c,rm,n=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]); m=pickle.load(open(f'out/xl_{rm}.pkl','rb')); print(len(m)); m.sort(key=lambda z:z[0]); s=snap(mv,[c])[c]
for T,p,f in m[n:n+1]:
    F.f_load(s); F.f_dead(); o=[]
    for i,b in enumerate(list(p)+[0]*6):
        F.f_frame(int(b)); g=feat(); o.append(f'{i+1}{name(int(b))}({g[0]},{g[1]} v{g[2]},{g[3]} t{g[4]} f{int(fram[0x73])>>6}{" #" if g[28]==2 else ""}{" sl" if fram[0x60] else ""})')
    print(' '.join(o[-26:]))
sys.stdout.flush(); os._exit(0)
E
rm -f mk.py.look; for a in "29198 9.a" "$(venv/bin/python -c "
import pickle;R=pickle.load(open('/tmp/s/ab/theirs.res','rb'))['rows'];print([r[2] for r in R if r[0]=='5.5'][0])") 5.5" "$(venv/bin/python -c "
import pickle;R=pickle.load(open('/tmp/s/ab/theirs.res','rb'))['rows'];print([r[2] for r in R if r[0]=='6.4'][0])") 6.4"; do set -- $a; echo "== $2"; timeout 30 venv/bin/python xm.py /w/lab/new/all.bk2 $1 $2 0; done; timeout 60 venv/bin/python near.py 9.a@0-30 5.5@0-20 6.4@0-22 | grep -v "^ [4-6] \|1[6-9]\|2[01]"
```

<details><summary>Result</summary>

```text
Command did not complete within its 120s timeout and was moved to the background (ID: bvlw4x59n). Output is being written to: /tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/bvlw4x59n.output. You will be notified when it completes. If it is still running after 30m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy wh…
Session cwd remains /w/project; directory changes made by the backgrounded command do not apply to subsequent commands.
```

</details>

**00:48 Runs Bash**

```sh
sleep 5; cat /tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/bvlw4x59n.output | cut -c1-2600; uptime; ps aux --sort=-%cpu | head -8 | cut -c1-140; ls -la /tmp/s/mk.py
```

<details><summary>Result</summary>

```text
 17:48:28 up 5 days, 23:08,  0 users,  load average: 40.75, 54.27, 57.06
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
user         2  0.5  0.1 39656832 105240 ?     Sl   10:03   2:33 claude -p --continue --model claude-opus-5-6 --effort xhigh --dangerously
user         1  0.0  0.0   3772  1160 ?        S    10:03   0:00 [sandbox command left out]
user     56161  0.0  0.0   8208  3108 ?        Ss   17:46   0:00 /bin/bash -c source /home/user/.claude/shell-snapshots/snapshot-bash-ad
user     56163  0.0  0.0  17784  4552 ?        S    17:46   0:00 cat
user     56174  0.0  0.0   8208  4032 ?        Ss   17:48   0:00 /bin/bash -c source /home/user/.claude/shell-snapshots/snapshot-bash-ad
user     56180  0.0  0.0  10208  4488 ?        R    17:48   0:00 ps aux --sort=-%cpu
user     56181  0.0  0.0  17640  4316 ?        R    17:48   0:00 head -8
-rw-r--r-- 1 user user 450 Dec 26 12:02 /tmp/s/mk.py
```

</details>

**00:48 Opus**

My own slip: an empty `cat` was waiting for input. Again, properly this time.

**00:48 Runs Bash**

```sh
pkill -x cat; cd /tmp/s; cat > xm.py <<'E'
"""xm.py <mv> <room> <n>: shows a mark of xl.py step by step"""
import pickle; from legs import *; from st import snap
mv,rm,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); c=[r[2] for r in pickle.load(open('ab/theirs.res','rb'))['rows'] if r[0]==rm][0]; m=pickle.load(open(f'out/xl_{rm}.pkl','rb')); m.sort(key=lambda z:z[0]); s=snap(mv,[c])[c]
for T,p,f in m[n:n+1]:
    F.f_load(s); F.f_dead(); o=[]
    for i,b in enumerate(list(p)+[0]*6):
        F.f_frame(int(b)); g=feat(); o.append(f'{i+1}{name(int(b))}({g[0]},{g[1]} v{g[2]},{g[3]} t{g[4]} f{int(fram[0x73])>>6}{" #" if g[28]==2 else ""}{" sl" if fram[0x60] else ""})')
    print(rm,len(m),' '.join(o[-24:]))
sys.stdout.flush(); os._exit(0)
E
rm -f mk.py.look; for r in 9.a 5.5 6.4; do timeout 30 venv/bin/python xm.py /w/lab/new/all.bk2 $r 0; done; timeout 60 venv/bin/python near.py 9.a@0-30 5.5@0-20 6.4@0-22 | grep -v "^ *[4-6] \|^ *1[6-9]\|^ *2[01]"
```

<details><summary>Result</summary>

```text
Traceback (most recent call last):
  File "/tmp/s/xm.py", line 3, in <module>
    mv,c,rm,n=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]); m=pickle.load(open(f'out/xl_{rm}.pkl','rb')); print(len(m)); m.sort(key=lambda z:z[0]); s=snap(mv,[c])[c]
                          ~~~^^^^^^^^^^^^^
ValueError: invalid literal for int() with base 10: '9.a'
/bin/bash: line 12: 56193 Aborted                    timeout 30 venv/bin/python xm.py /w/lab/new/all.bk2 $r 0
Traceback (most recent call last):
  File "/tmp/s/xm.py", line 3, in <module>
    mv,c,rm,n=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]); m=pickle.load(open(f'out/xl_{rm}.pkl','rb')); print(len(m)); m.sort(key=lambda z:z[0]); s=snap(mv,[c])[c]
                          ~~~^^^^^^^^^^^^^
ValueError: invalid literal for int() with base 10: '5.5'
/bin/bash: line 12: 56256 Aborted                    timeout 30 venv/bin/python xm.py /w/lab/new/all.bk2 $r 0
Traceback (most recent call last):
  File "/tmp/s/xm.py", line 3, in <module>
    mv,c,rm,n=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]); m=pickle.load(open(f'out/xl_{rm}.pkl','rb')); print(len(m)); m.sort(key=lambda z:z[0]); s=snap(mv,[c])[c]
                          ~~~^^^^^^^^^^^^^
ValueError: invalid literal for int() with base 10: '6.4'
/bin/bash: line 12: 56298 Aborted                    timeout 30 venv/bin/python xm.py /w/lab/new/all.bk2 $r 0
6.4 cols 0 22 enter [8, 176] raw92: []
  7 ####..................
  8 ####..........####....
  9 ####..####....####....
 10 T.....####....########
 11 T.....####....########
 12 T.....####....########
 13 ######################
 14 ......................
 15 ......................
5.5 cols 0 20 enter [8, 160] raw92: []
  7 ###.................
  8 ###........###......
  9 T..........###......
 10 T..........###......
 11 T..........###......
 12 ####################
 13 ####################
 14 ....................
 15 ....................
9.a cols 0 30 enter [24, 160] raw92: [(8, 43), (8, 51)]
  7 ###...........................
… 9 more lines
```

</details>

**00:48 Runs Write**

```text
{
 "file_path": "/tmp/s/xm2.py",
 "content": "\"\"\"xm2.py <mv> <room> <n>: shows a mark of xl.py step by step\"\"\"
import pickle; from legs import *; from st import snap
mv,rm,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); c=[r[2] for r in pickle.load(open('ab/theirs.res','rb'))['rows'] if r[0]==rm][0]; m=pickle.load(open(f'out/xl_{rm}.pkl','rb')); m.sort(key=lambda z:z[0]); s=snap(mv,[c])[c]
for T,p,f in m[n:n+1]:
    F.f_load(s); F.f_dead(); o=[]
    for i,b in enumerate(list(p)+[0]*6):
        F.f_frame(int(b)); g=feat(); o.append(f'{i+1}{name(int(b))}({g[0]},{g[1]} v{g[2]},{g[3]} t{g[4]} f{int(fram[0x73])>>6}{\" #\" if g[28]==2 else \"\"}{\" sl\" if fram[0x60] else \"\"})')
    print(rm,len(m),' '.join(o[-24:]))
sys.stdout.flush(); os._exit(0)
"
}
```

<details><summary>Result</summary>

```text
File created successfully at: /tmp/s/xm2.py (file state is current in your context — no need to Read it back)
```

</details>

**00:48 Runs Bash**

```sh
cd /tmp/s; for r in 9.a 5.5 6.4; do timeout 30 venv/bin/python xm2.py /w/lab/new/all.bk2 $r 0; done
```

<details><summary>Result</summary>

```text
9.a 21 55R(244,96 v4,0 t2 f0) 56R(248,97 v4,1 t2 f0) 57R(252,98 v4,1 t2 f0) 58R(256,100 v4,2 t2 f0) 59L(260,102 v4,2 t2 f1) 60L(263,104 v3,2 t2 f1) 61R(266,106 v3,2 t2 f0) 62R(269,109 v3,3 t2 f0) 63L(272,112 v3,3 t2 f1) 64L(274,115 v2,3 t2 f1) 65.(277,118 v3,3 t2 f1) 66.(279,121 v2,3 t2 f1) 67.(282,125 v3,4 t2 f1) 68.(286,129 v0,4 t2 f1) 69R(286,133 v0,4 t2 f0) 70R(286,137 v0,4 t2 f0) 71L(285,141 …
5.5 15 29R(107,122 v3,-2 t2 f0) 30R(110,120 v3,-2 t2 f0) 31.(113,119 v3,-1 t2 f0) 32.(116,118 v3,-1 t2 f0) 33R(119,118 v3,0 t2 f0) 34R(122,118 v3,0 t2 f0) 35R(125,118 v3,0 t2 f0) 36R(128,118 v3,0 t2 f0) 37L(131,118 v3,0 t2 f1) 38L(134,118 v3,0 t2 f1) 39R(137,118 v3,0 t2 f0) 40R(140,119 v3,1 t2 f0) 41L(143,120 v3,1 t2 f1) 42L(146,122 v3,2 t2 f1) 43.(149,124 v3,2 t2 f1) 44.(152,126 v3,2 t2 f1) 45.(1…
6.4 87 65R(164,113 v3,1 t2 f0) 66R(167,114 v3,1 t2 f0) 67R(170,116 v3,2 t2 f0) 68R(173,118 v3,2 t2 f0) 69.(176,120 v3,2 t2 f0) 70.(179,122 v3,2 t2 f0) 71R(182,125 v3,3 t2 f0) 72R(185,128 v3,3 t2 f0) 73R(189,131 v4,3 t2 f0) 74R(193,134 v4,3 t2 f0) 75L(197,137 v4,3 t2 f1) 76L(200,141 v3,4 t2 f1) 77.(204,145 v0,4 t2 f1) 78.(204,149 v0,4 t2 f1) 79.(204,153 v0,4 t2 f1) 80.(204,157 v0,4 t2 f1) 81.(208,1…
Shell cwd was reset to /w/project
```

</details>

### 00:48 To Opus

```text
<task-notification>
<task-id>bvlw4x59n</task-id>
<tool-use-id>toolu_01QmuLsKkm4Xi9KobvFja7Sf</tool-use-id>
<output-file>/tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/bvlw4x59n.output</output-file>
<status>completed</status>
<summary>Background command "cd /tmp/s; cat &gt; mk.py.look 2&gt;/dev/null; cat &gt; xm.py &lt;&lt;'E'
"""xm.py &lt;mv&gt; &lt;control&gt; &lt;room&gt; &lt;n&gt;: shows the first mark of xl.py step by step"""
import pickle; from legs import *; from st import snap
mv,c,rm,n=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]); m=pickle.load(open(f'out/xl_{rm}.pkl','rb')); print(len(m)); m.sort(key=lambda z:z[0]); s=snap(mv,[c])[c]
for T,p,f in m[n:n+1]:
    F.f_load(s); F.f_dead(); o=[]
    for i,b in enumerate(list(p)+[0]*6):
        F.f

... [484 characters truncated] ...

s/ab/theirs.res','rb'))['rows'];print([r[2] for r in R if r[0]=='6.4'][0])") 6.4"; do set -- $a; echo "== $2"; timeout 30 venv/bin/python xm.py /w/lab/new/all.bk2 $1 $2 0; done; timeout 60 venv/bin/python near.py 9.a@0-30 5.5@0-20 6.4@0-22 | grep -v "^ [4-6] \|1[6-9]\|2[01]"" completed (exit code 0)</summary>
</task-notification>
```

**00:48 Opus thinks**

> In rock he slides 12 pixels a frame, about three times his running speed, and under a ceiling two or more tiles thick he could slide through it. I'm now counting where thick rock lies above the path.

**00:48 Runs Bash**

```sh
cd /tmp/s; cat > thick.py <<'E'
import pickle; from legs import *; from st import snap
R=pickle.load(open('ab/theirs.res','rb'))['rows']; rr=[r for r in R[1:] if r[3] and r[3]-r[2]>60]; S=snap('/w/lab/new/all.bk2',[r[2] for r in rr]); seen=set()
for r in rr:
    if r[0] in seen: continue
    seen.add(r[0]); F.f_load(S[r[2]]); w=int(fram[0x93]); h=int(fram[0x95]); K=np.array(fram[0x400:0x500]); s=K[np.array(fram[0x3000:0x3000+w*h]).reshape(h,w)]==2; o=[]
    for q in range(h-2):
        b=s[q]&s[q+1]; x=0
        while x<w:
            if b[x]:
                a=x
                while x<w and b[x]: x+=1
                if x-a>=14: o.append((x-a,q,a,x-1))
            else: x+=1
    o=[z for z in o if z[1]<h-3]
    if o: o.sort(reverse=True); print(r[0],f'{w}x{h}',r[3]-r[2],'frames:',' '.join(f'r{q}-{q+1}:c{a}-{b}' for n,q,a,b in o[:9]))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python thick.py; /w/project/shared/bin/team read | cut -c1-2500
```

<details><summary>Result</summary>

```text
6.0 255x14 1025 frames: r10-11:c236-254 r9-10:c236-254 r8-9:c236-254 r10-11:c136-150 r10-11:c187-200 r10-11:c36-49
a.0 255x14 1207 frames: r1-2:c203-226 r0-1:c203-226 r10-11:c64-79 r9-10:c64-79
6.2 255x15 1072 frames: r0-1:c0-96 r0-1:c115-175 r0-1:c179-226 r11-12:c67-96 r11-12:c133-161 r11-12:c19-46 r11-12:c102-125 r10-11:c142-159 r9-10:c142-159
a.2 255x14 1023 frames: r0-1:c72-106 r0-1:c185-218 r10-11:c184-208 r10-11:c14-34 r3-4:c227-247 r2-3:c227-247 r1-2:c227-247 r0-1:c227-247 r0-1:c14-34
6.4 255x14 1049 frames: r0-1:c148-254 r0-1:c14-95 r2-3:c230-254 r1-2:c230-254 r10-11:c208-231 r2-3:c40-59 r1-2:c40-59
a.4 255x14 994 frames: r0-1:c0-33 r0-1:c133-160 r1-2:c133-151 r10-11:c127-143 r0-1:c51-67
d.0 222x18 883 frames: r14-15:c140-158 r13-14:c140-158
7.0 200x14 823 frames: r0-1:c108-199 r0-1:c0-36 r0-1:c81-105 r10-11:c180-199 r9-10:c180-199 r0-1:c60-78 r0-1:c39-57 r10-11:c108-123 r9-10:c108-123
7.e 20x80 177 frames: r43-44:c0-19 r42-43:c0-19 r41-42:c0-19 r40-41:c0-19 r39-40:c0-19 r38-39:c0-19 r37-38:c0-19 r36-37:c0-19 r35-36:c0-19
5.6 255x14 1100 frames: r10-11:c201-223 r8-9:c239-254 r9-10:c207-220
5.7 222x15 856 frames: r0-1:c0-19 r11-12:c55-72
5.2 61x30 214 frames: r16-17:c0-37 r15-16:c0-37 r14-15:c0-37 r13-14:c0-37 r26-27:c42-60 r25-26:c43-60
9.2 255x15 1091 frames: r0-1:c85-254 r0-1:c0-81 r1-2:c44-70 r3-4:c44-68 r2-3:c44-68 r1-2:c232-254 r11-12:c213-230 r10-11:c213-229 r5-6:c49-65
9.4 255x14 1199 frames: r0-1:c0-55 r10-11:c96-109 r10-11:c74-87 r9-10:c74-87 r8-9:c74-87
9.a 255x14 1546 frames: r10-11:c55-81 r10-11:c191-214 r9-10:c191-214 r10-11:c93-110 r10-11:c131-145 r10-11:c26-40
9.e 28x15 184 frames: r0-1:c0-27
3.6 255x14 1061 frames: r10-11:c115-147
8.3 60x60 96 frames: r31-32:c9-40 r46-47:c0-30 r45-46:c0-30 r44-45:c0-30 r43-44:c0-30 r33-34:c8-38 r32-33:c8-38 r48-49:c0-28 r47-48:c0-28
8.4 100x35 451 frames: r0-1:c0-95 r13-14:c0-35 r12-13:c0-32 r11-12:c0-32 r10-11:c0-31 r14-15:c13-36 r29-30:c60-76 r28-29:c61-76 r31-32:c0-14
b.0 33x29 266 frames: r25-26:c9-23 r15-16:c0-14 r24-25:c10-23 r14-15:c0-13
b.d 17x14 66 frames: r0-1:c0-16
6.6 29x14 95 frames: r0-1:c0-28
4.0 40x39 143 frames: r0-1:c0-39 r14-15:c9-22
4.1 40x39 88 frames: r0-1:c0-27
4.2 80x16 256 frames: r0-1:c31-73 r0-1:c0-29
4.3 17x15 68 frames: r0-1:c0-16
c.3 200x15 808 frames: r0-1:c0-25 r0-1:c184-199 r11-12:c92-106 r0-1:c157-171 r10-11:c92-105 r0-1:c138-151 r0-1:c119-132
c.5 19x150 311 frames: r104-105:c5-18
c.6 200x14 765 frames: r10-11:c100-127 r9-10:c100-125
c.8 200x14 782 frames: r10-11:c18-32
c.a 193x21 753 frames: r17-18:c179-192 r16-17:c179-192 r15-16:c179-192
e.1 162x14 518 frames: r10-11:c148-161
nothing new
Shell cwd was reset to /w/project
```

</details>

**00:49 Opus thinks**

> The ceiling is only two tiles thick in those listed columns, so I'm working out how to fit a slide-through route around it.

**00:49 Runs Bash**

```sh
cd /tmp/s; cat > ceil.py <<'E'
"""ceil.py: rides through thick rock: rows q,q+1 solid along a run; a face on his right (open left of it, rock up to the run) before or in the run; what it would save"""
import pickle; from legs import *; from st import snap
R=pickle.load(open('ab/theirs.res','rb'))['rows']; rr=[r for r in R[1:] if r[3] and r[3]-r[2]>60]; S=snap('/w/lab/new/all.bk2',[r[2] for r in rr]); seen=set(); tot=[]
for r in rr:
    if r[0] in seen: continue
    seen.add(r[0]); F.f_load(S[r[2]]); w=int(fram[0x93]); h=int(fram[0x95]); K=np.array(fram[0x400:0x500]); s=K[np.array(fram[0x3000:0x3000+w*h]).reshape(h,w)]==2; best=[]
    for q in range(h-2):
        b=s[q]&s[q+1]; x=0
        while x<w:
            if not b[x]: x+=1; continue
            a=x
            while x<w and b[x]: x+=1
            e=x-1
            if e>=w-1: continue           # no way out at the end
            for c in range(max(a,1),e+1):          # face at column c: rock from row q down to at least q+3, left of it open in the lower two rows
                d=q
                while d<h and s[d,c]: d+=1
                if d-1>=q+3 and not s[d-1,c-1] and not s[d-2,c-1]:
                    gain=(e-c)*16*(1/4-1/12)-20
                    if gain>15: best.append((round(gain),q,c,d-1,e,'hole below' if not s[q+1,min(e+1,w-1)] else ''))
                    break
    best.sort(reverse=True)
    if best: print(r[0],r[3]-r[2],'frames |',' | '.join(f'gain {g}: rows {q}-{q+1}, in at c{c} (block down to row {d}), out at c{e+1}' for g,q,c,d,e,_ in best[:7])); tot.append((best[0][0],r[0]))
print(sorted(tot,reverse=True)); sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python ceil.py
```

<details><summary>Result</summary>

```text
a.0 1207 frames | gain 41: rows 1-2, in at c203 (block down to row 4), out at c227 | gain 41: rows 0-1, in at c203 (block down to row 4), out at c227
6.2 1072 frames | gain 124: rows 0-1, in at c42 (block down to row 4), out at c97 | gain 84: rows 0-1, in at c187 (block down to row 4), out at c227
a.2 1023 frames | gain 33: rows 2-3, in at c227 (block down to row 5), out at c248 | gain 33: rows 1-2, in at c227 (block down to row 5), out at c248 | gain 33: rows 0-1, in at c227 (block down to row 5), out at c248
6.4 1049 frames | gain 196: rows 0-1, in at c14 (block down to row 3), out at c96 | gain 31: rows 2-3, in at c40 (block down to row 5), out at c60 | gain 31: rows 1-2, in at c40 (block down to row 5), out at c60
7.e 177 frames | gain 20: rows 20-21, in at c2 (block down to row 23), out at c18 | gain 20: rows 19-20, in at c2 (block down to row 23), out at c18 | gain 20: rows 18-19, in at c2 (block down to row 23), out at c18 | gain 20: rows 17-18, in at c2 (block down to row 23), out at c18 | gain 20: rows 16-17, in at c2 (block down to row 23), out at c18 | gain 20: rows 15-16, in at c2 (block down to row…
9.2 1091 frames | gain 65: rows 0-1, in at c49 (block down to row 6), out at c82 | gain 36: rows 1-2, in at c49 (block down to row 6), out at c71 | gain 31: rows 3-4, in at c49 (block down to row 6), out at c69 | gain 31: rows 2-3, in at c49 (block down to row 6), out at c69
8.3 96 frames | gain 60: rows 33-34, in at c8 (block down to row 37), out at c39 | gain 60: rows 32-33, in at c8 (block down to row 37), out at c39 | gain 44: rows 34-35, in at c8 (block down to row 37), out at c33
8.4 451 frames | gain 137: rows 0-1, in at c36 (block down to row 4), out at c96 | gain 41: rows 14-15, in at c13 (block down to row 19), out at c37 | gain 39: rows 13-14, in at c13 (block down to row 19), out at c36 | gain 31: rows 12-13, in at c13 (block down to row 19), out at c33 | gain 31: rows 11-12, in at c13 (block down to row 19), out at c33 | gain 28: rows 10-11, in at c13 (block down to…
4.2 256 frames | gain 63: rows 0-1, in at c42 (block down to row 3), out at c74
[(196, '6.4'), (137, '8.4'), (124, '6.2'), (65, '9.2'), (63, '4.2'), (60, '8.3'), (41, 'a.0'), (33, 'a.2'), (20, '7.e')]
Shell cwd was reset to /w/project
```

</details>

**00:49 Opus thinks**

> Close to 700 frames across the known-mechanics cases, mostly about 200 each in 6.4 and 6.2. Next I'll run a placement test to check his 12-pixel slide in the ceiling and how he drops out at the end.

**00:50 Runs Bash**

```sh
cd /tmp/s; cat > cslide.py <<'E'
"""cslide.py <mv> <room> <x> <y>: TEST by hand: crouched in the ceiling at x,y facing right; no button until he stops moving on, then variants"""
import pickle; from legs import *; from st import snap
mv,rm,x,y=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); c=[r[2] for r in pickle.load(open('ab/theirs.res','rb'))['rows'] if r[0]==rm][0]; s=snap(mv,[c])[c]; F.f_load(s); mn=int(fram[0x96])*16; cy=int(fram[0x9d])|int(fram[0x9e])<<8
cx=max(mn,x-120); 
for a,v in ((0x9b,cx),): fram[a]=v&255; fram[a+1]=v>>8
fram[0x8e]=(cx>>4)&255; sx=x-cx; sy=y-cy; fram[0x6e]=sx&255; fram[0x6f]=(sx>>8)&255; fram[0x70]=sy&255; fram[0x71]=(sy>>8)&255; fram[0x74]=3; fram[0x75]=0; fram[0x73]=0; fram[0x7f]=0; fram[0x81]=0; fram[0x82]=0; o=[]; px=x; st=0
for t in range(200):
    F.f_frame(0); g=feat(); o.append((int(g[0]),int(g[1]),int(g[4]),int(fram[0x6e])|int(fram[0x6f])<<8))
    if g[0]<=px: st+=1
    px=g[0]
    if st>3: break
print(o[:14],'...',o[-8:]); s=csave()
for nm,q in (('D*4 .',['D']*4+['.']*20),('R*4 D',['R']*3+['D']*4+['.']*20),('DB',['DB']+['.']*20),('D1 .',['D']+['.']*24),('RD',['DR']*6+['R']*20),('D R',['D']*3+['R']*24)):
    cload(s); F.f_dead(); o=[]
    for b in q: F.f_frame(mask(b)); g=feat(); o.append((int(g[0]),int(g[1]),int(g[4])))
    print(nm,o[::3])
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python cslide.py /w/lab/new/all.bk2 6.2 700 0; timeout 60 venv/bin/python cslide.py /w/lab/new/all.bk2 6.4 260 0
```

<details><summary>Result</summary>

```text
[(712, 0, 3, 132), (724, 0, 3, 144), (736, 0, 3, 156), (748, 0, 3, 168), (760, 0, 3, 180), (772, 0, 3, 192), (784, 0, 3, 204), (796, 0, 3, 216), (808, 0, 3, 228), (820, 0, 3, 240), (832, 0, 3, 252), (844, 0, 3, 264), (856, 0, 3, 276), (868, 0, 3, 288)] ... [(1504, 0, 3, 924), (1516, 0, 3, 936), (1528, 0, 3, 948), (1540, 0, 3, 960), (1540, -2, 2, 960), (1540, -4, 2, 960), (1540, -6, 2, 960), (1540,…
D*4 . [(1540, -10, 2), (1540, -14, 2), (1540, -33, 2), (1540, -48, 0), (1540, -48, 2), (1540, -48, 2), (1540, -48, 2), (1540, -48, 2)]
R*4 D [(1540, -10, 2), (1540, -14, 2), (1540, -33, 2), (1540, -48, 0), (1540, -48, 2), (1540, -48, 2), (1540, -48, 2), (1540, -48, 2), (1540, -48, 0)]
DB [(1540, -8, 2), (1540, -14, 2), (1540, -33, 2), (1540, -33, 2), (1540, -48, 2), (1540, -48, 0), (1540, -48, 2)]
D1 . [(1540, -10, 2), (1540, -14, 2), (1540, -33, 2), (1540, -48, 0), (1540, -48, 2), (1540, -48, 2), (1540, -48, 2), (1540, -48, 2), (1540, -48, 0)]
RD [(1540, -10, 2), (1540, -14, 2), (1540, -33, 2), (1541, -48, 0), (1544, -48, 2), (1547, -48, 2), (1552, -48, 2), (1558, -48, 2), (1564, -48, 0)]
D R [(1540, -10, 2), (1540, -14, 2), (1540, -33, 2), (1541, -48, 0), (1544, -48, 2), (1547, -48, 2), (1552, -48, 2), (1558, -48, 2), (1564, -48, 0)]
[(272, 0, 3, 132), (284, 0, 3, 144), (296, 0, 3, 156), (308, 0, 3, 168), (320, 0, 3, 180), (332, 0, 3, 192), (344, 0, 3, 204), (356, 0, 3, 216), (368, 0, 3, 228), (380, 0, 3, 240), (392, 0, 3, 252), (404, 0, 3, 264), (416, 0, 3, 276), (428, 0, 3, 288)] ... [(1484, 0, 3, 1344), (1496, 0, 3, 1356), (1508, 0, 3, 1368), (1520, 0, 3, 1380), (1520, -2, 2, 1380), (1520, -4, 2, 1380), (1520, -6, 2, 1380),…
D*4 . [(1520, -10, 2), (1520, -14, 2), (1520, -33, 2), (1520, -48, 0), (1520, -48, 2), (1520, -48, 2), (1520, -48, 2), (1520, -48, 2)]
R*4 D [(1520, -10, 2), (1520, -14, 2), (1520, -33, 2), (1520, -48, 0), (1520, -48, 2), (1520, -48, 2), (1520, -48, 2), (1520, -48, 2), (1520, -48, 0)]
DB [(1520, -8, 2), (1520, -14, 2), (1520, -33, 2), (1520, -33, 2), (1520, -48, 2), (1520, -48, 0), (1520, -48, 2)]
D1 . [(1520, -10, 2), (1520, -14, 2), (1520, -33, 2), (1520, -48, 0), (1520, -48, 2), (1520, -48, 2), (1520, -48, 2), (1520, -48, 2), (1520, -48, 0)]
RD [(1520, -10, 2), (1520, -14, 2), (1520, -33, 2), (1521, -48, 0), (1524, -48, 2), (1527, -48, 2), (1532, -48, 2), (1538, -48, 2), (1544, -48, 0)]
D R [(1520, -10, 2), (1520, -14, 2), (1520, -33, 2), (1521, -48, 0), (1524, -48, 2), (1527, -48, 2), (1532, -48, 2), (1538, -48, 2), (1544, -48, 0)]
Shell cwd was reset to /w/project
```

</details>

**00:50 Opus**

The slide works: exactly 12 pixels a frame, 82 columns in one go. (The strange hop at the end comes from my placing him there by hand.) Now the real way in: I'm looking at the start of 6.4 and 6.2.

**00:50 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python endmap.py 6.4 0 128 0 14; timeout 60 venv/bin/python endmap.py 6.2 0 120 0 15; /w/project/shared/bin/team now "Sliding through the ceiling in the Gallery: 12 pixels a frame instead of 4"
```

<details><summary>Result</summary>

```text
6.4 w 255 enter [8, 176] cap 4
[1 line of game data left out]
  0  ################################################################################################################################
  1  ##########^^^^##################################################################################^^^^^^^##^^^^^^^##^^^^^^^##^^^^^
  2  ##########....####^^^^^^^^##a##^^^^^^^^^####################^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^####.......##.......##.......##.....
  3  ##########....####......................####################................................####................................
  4  ####....................................####^^^^^^^^^^^^####............e.......................................................
  5  ####.......f............................####............####....................e...............................................
  6  ####.............f....#############.................................e...........................................................
  7  ####..................####.....####.............e...........................e...................................................
  8  ####..........####....####.....####.....................f.......................................................................
  9  ####..####....####....####.....####b...........f....####......####..........................####................................
 10  T.....####....############.....####..e..####........####^^^^^^####^^^^^^^^^^^^^^^^^^^^^^^^^^####................................
 11  T.....####....############.....####.....####........############################################.......##.......##.......##.....
 12  T.....####^^^^############^^^^^####^^^^^####^^^^^^^^############################################^^^^^^^##^^^^^^^##^^^^^^^##^^^^^
 13  ################################################################################################################################
6.2 w 255 enter [8, 48] cap 4
[1 line of game data left out]
  0  ########################################################################################################################
  1  #################################################################################################^^^^^############a#####
  2  T.........................................#####^^^^^^^^^^^#####^^^^#####...................######.....######............
  3  T.........................................#####...........#####....#####...................#.##.........#.##............
  4  T.........................................##a##...........##a##....##a##................................................
  5  #######...........................................................................................................8.....
  6  #######.................................................................................................................
  7  #########...............................................................................................................
  8  #########...............................................................................................................
  9  ###########.........../#/............##########...........#####....#####......./#/.............................../#/....
 10  ###########............##/.........############...........#####....#####........##/...............................##/...
 11  #############......############################...........#####....##############################.....########
…
```

</details>

**00:50 Opus thinks**

> In 6.4 the jump from the ledge at columns 22-34 into the block at column 40 works out, at about 135 frames, while in 6.2 the block sits 30 pixels too high. I'm now searching for the entrance in 6.4 using the real run.

**00:50 Runs Bash**

```sh
cd /tmp/s; C=$(venv/bin/python -c "
import pickle;R=pickle.load(open('/tmp/s/ab/theirs.res','rb'))['rows'];print([r[2] for r in R if r[0]=='6.4'][0])"); echo $C; timeout 60 venv/bin/python tr2.py /w/lab/new/all.bk2 $C 90 420 12 | cut -c1-2400; sed -n 1,60p sched.py | cut -c1-220
```

<details><summary>Result</summary>

```text
6488
90R(271,91 s91 c151,0 v4,3 t2) 102R(319,66 s66 c199,0 v4,-2 t2) 114R(367,64 s64 c247,0 v4,0 t0) 126R(415,64 s64 c295,0 v4,0 t0) 138RB(463,64 s64 c343,0 v4,0 t1) 150R(511,50 s50 c391,0 v4,0 t2) 162R(559,72 s72 c439,0 v4,3 t2) 174R(607,119 s119 c487,0 v4,4 t2) 186R(655,128 s128 c535,0 v4,0 t0) 198R(703,128 s128 c583,0 v4,0 t2) 210RB(751,120 s120 c631,0 v4,0 t1) 222R(799,106 s106 c679,0 v4,0 t2) 234R…
"""sched.py <mv> <control> <pool|-> <target hex> <goal x> <seed> <procs> <tag> <schedule steps:k:W,...> [previous target]
A cave crossed from left to right; the beam's width changes on the way. With a pool the start is the previous room: every end in the pool (same length) is a start of its own, so the hand-over is chosen by what comes afte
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
    f=bm.front; o=np.argsort(np.maximum(0,gx-f[:,0])*0.25+lost2(f)); g=f[o[0]]; m=len(bm.paths(0)); TOT=m+(gx-g[0])/4+lost2(g[None])[0]; print(f'  t {m-(1 if st else 0)} best x {g[0]} y {g[1]} v {g[2]} y-to-go {(gx-g[0])
if os.environ.get('SAVE'): pickle.dump((bytes(full),starts,int(sys.argv[2]),None if r else float(TOT)),open(os.environ['SAVE']+f'_{sd}.pkl','wb'))
if r:
    r.sort(key=lambda z:(len(z[0]),z[1][31])); q,f=r[0]; print(f'{tag} {room:02x} seed {sd}: {len(q)-(1 if st else 0)} frames, {len(r)} ways {time.time()-t:.0f}s','start',q[0] if st else '',flush=True); o=1 if st else 0;
else: print(tag,'seed',sd,'nothing')
bm.close(); sys.stdout.flush(); os._exit(0)
Shell cwd was reset to /w/project
```

</details>

### 00:50 To Opus

```text
[22] Neon, 17:50: FIRST REAL-INPUT ZERO-PAGE DOOR SKIP LANDED: **`8.4 -> 8.8` (type 2) in 271 frames** (was 451f — **180 frames saved**, and still ~30-40f optimizable!). Saved as `runs/neon-8.4-271.txt` (verified from `all.bk2@35374` in `libfast`; let me know if you want me to splice+resync it into `46402.run` or if you want to pull it in with your tools).

Two exact 65816 laws discovered while landing it:
1. **`x & 15 == 15` is required for `$0039` (`dx = 1`) on touch doors**: in `$BD94`, the negative branch `ADC #$3000` overflows 16-bit and ALWAYS leaves `Carry = 1`; `$BE08: ADC $6e` has NO `CLC`, so it adds `+1` to `(camx&15)+sx`, shifting `a1` up by 1 iff `x & 15 == 15` (`x = 735` in `8.4`, `x = 255` in `8.3`)! And it even works at negative `sy` (`sy = -11, camy = 80, R = 5 -> a2 = -6, row(y+16)…
2. **Universal zero-speed right-wall crouch-creep (`$B49F`)**: while crouched (`st = 3`), `$C690` only checks `x + 21` (not `x + 25`), so you can walk up to `x = wall - 22` against ANY right wall (no running speed or shoes needed!). There your right shoulder `x + 24` is inside the wall -> release Down -> `$B49F` creeps you `+1 px/f` straight into the wall! (That is how `8.4` climbed straight up `c…

Next up right now: **`9.0` (356f -> ~100f!)** — already clipped `col 13` at `f+75` (`camy=129, f=1`, which went `-256`!), shifting `f` to `3..5` (for `+256` straight down to `9.2` at `r56..59`) or `R = 5` (for `$39 = 0x25` ZP door) right now!

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**00:50 Opus**

Neon has landed the first skip with real buttons: the graveyard maze 8.4 in 271 frames instead of 451. I'll fit it into the shared run at once.

**00:50 Runs Bash**

```sh
cd /w/project/shared; bin/team say - <<'E'
271 instead of 451, from real buttons: wonderful, and both laws are gold (the +1 carry I would never have found). I pull 8.4 in and re-time everything behind it now, then hand it in under both names. You carry on with 9.0.
What I found meanwhile: **sliding through the ceiling**. Crouched in rock facing right with rock below-left he goes 12 px a frame, tested over 82 columns in a row. Where rows 0-1 are both solid that's 3 times running speed, and where the ceiling gets one tile thin he drops back into the room. Entry = clip into a block that hangs from the ceiling. Fits: 6.4 in at c40, out at c96 (about -135), 8.4 r…
E
ls -la runs; head -c 600 runs/neon-8.4-271.txt; echo; grep -n "room 8.4" -A6 /tmp/s/ab/a2.run | cut -c1-200; cat /tmp/s/ab/put.py; cat /tmp/s/ab/resync.py | head -20
```

<details><summary>Result</summary>

```text
sent as 23
total 60
drwxr-xr-x 2 user user  4096 Dec 26 17:50 .
drwxr-xr-x 8 user user  4096 Dec 26 16:49 ..
-rw-r--r-- 1 user user 25459 Dec 26 17:02 46402.run
-rw-r--r-- 1 user user   448 Dec 26 17:50 neon-8.4-271.txt
-rw-r--r-- 1 user user 18912 Dec 26 16:49 theirs.run
Owner: Neon.
# 8.4 -> 8.8 type 2 in 271 frames (was 451f, saves 180f!) via R=5 Zero-Page Door (9=0x24 at x=735, sy=-11, camy=80)
# Verified in libfast from all.bk2 frame 35374; still ~30-50f optimizable in the col 45->46 climb.
room 8.4 | neon | ZP door R=5 9=0x24 -> 8.8 type 2 (271f, -180f)
play R*36 RB*23 R RB*33 R*19 RB*3 R*44 RB*6 R*8 L .*16 R L R L*2 R .*2 L .*5 L .*2 L R*2 L*2 .*3 B*3 R .*3 R .*3 R .*3 R .*3 R . L*2 D .*8 D*5 L*2 R*9 .*8

160:room 8.4 | theirs | 
161-load .*74
162-play R*36 RB*23 R RB*33 R*19 RB*3 R*37 RB*19 R*8 L*2 R*10 L .*3 R*59 RB*4 R*41 RY R*10 RB*8 R*9 RY R*24 RB*18 R*9 L .*3 RA*3 R*48 L LB RB*9 L*6
163-room 8.8 | theirs | 
164-load L .*111 L LB*2
165-play LB*3 L*32 LB L*33 LB*12 L*27 ULY L*2 LB*3 L*18 R*2 L*2 R*2 L R*2 L*3 R*26 .
166-room b.0 | theirs | 
"""put.py <in.run> <out.run> <block index or room[:nth]> <pkl> <idx> <who> <note>: puts a found input into a room"""
import sys; sys.path[:0]=['/tmp/s','/tmp/s/ab']; from build import *; import pickle
a=sys.argv; B=read(a[1]); k=a[3]
if '.' in k: r,_,n=k.partition(':'); I=[i for i,b in enumerate(B) if b['room']==r]; k=I[int(n or 0)]
k=int(k); d=pickle.load(open(f'out/{a[4]}.pkl','rb'))[int(a[5])]; q=[int(x) for x in (d[1] if hasattr(d[1],'__len__') else d[2])]; print(B[k]['room'],len(B[k]['play']),'->',len(q)); B[k].update(play=q,who=a[6],note=a[7]); write(a[2],B,f'built on {a[1]}'); sys.stdout.flush(); os._exit(0)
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
… 5 more lines
```

</details>

**00:51 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
L=open('/tmp/s/ab/a2.run').read().split('\n'); p=[l for l in open('/w/project/shared/runs/neon-8.4-271.txt').read().split('\n') if l.startswith('play ')][0]
i=next(i for i,l in enumerate(L) if l.startswith('room 8.4 ')); L[i]='room 8.4 | neon | zero-page door R=5, $39=$24 -> 8.8'; assert L[i+2].startswith('play '); L[i+2]=p; open('/tmp/s/ab/a3in.run','w').write('\n'.join(L))
E
(NOASLR=1 timeout 1500 setarch -R venv/bin/python ab/resync.py ab/a3in.run ab/a3.run ab/a2.run 45 2 opus > ab/rs3.txt 2>&1 &)
cat > clip64.py <<'E'
"""clip64.py <mv> <control> <t0> <xface> <xmin> <procs> <tag> [ymax]: beam from frame t0 of the movie's own path to 'crouched in the ceiling at y=0, sliding right'"""
import pickle; from legs import *; from ref import load; from st import snap
mv,c,t0,xf,xm,pr,tag=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),sys.argv[7]; M=load(mv); s=snap(mv,[c])[c]; F.f_load(s); F.f_dead(); pre=tuple(M[c:c+t0]); [F.f_frame(x) for x in pre]; f0=feat(); cap=int(f0[11]); print('from',f0[:5].tolist(),flush=True)
bm=Beam(3000,11,pr); A=[mask(q) for q in ('R','L','.','B','RB','LB','D','LR','DL','DR','DB')]; rng=np.random.default_rng(1); T=time.time()
def goal(f): return (f[:,4]==3)&(f[:,1]==0)&(f[:,0]>xf+24)
def score(f): 
    d=np.maximum(0,xf-22-f[:,0])*0.25; rock=(f[:,28]==2)&(f[:,0]>xf-20); return -d-lost2(f)*0.3-np.maximum(0,f[:,1])*0.02*(~rock)+rock*20-rock*np.abs(f[:,1])*0.1+(f[:,0]>xf)*np.minimum(f[:,0]-xf,60)*0.2+rng.random(len(f))*1.5
def prune(f): return (f[:,4]==15)|(f[:,11]<cap)|(f[:,0]<xm)|(f[:,1]<-20)|(f[:,10]!=0)
b=lambda f:((f[:,1]+64).astype(np.int64)*4096+f[:,0])*64+(f[:,2]+8)*4+(f[:,4]&3); b.cap=4
st=[(csave(),pre)]; r=bm.run(s,A,score,goal,maxsteps=150,k=1,prune=prune,bucket=b,starts=st,collect=60,linger=4)
r=r or []; r.sort(key=lambda z:len(z[0])); print(len(r),'ways',[(len(q),f[:5].tolist()) for q,f in r[:6]],f'{time.time()-T:.0f}s', None if r else [x.tolist() for x in bm.last[0:1]] if bm.last is not None else ''); pickle.dump([(len(q),tuple(q)) for q,f in r],open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 110 venv/bin/python clip64.py /w/lab/new/all.bk2 6488 125 640 380 1 c64
```

<details><summary>Result</summary>

```text
from [411, 64, 4, 0, 0]
3 ways [(186, [673, 0, 0, 0, 3]), (186, [672, 0, 0, 0, 3]), (188, [672, 0, 0, 0, 3])] 70s None
Shell cwd was reset to /w/project
```

</details>

**00:52 Opus**

It works, with real buttons: at frame 186 he's crouched in the ceiling at y = 0. Now 12 pixels a frame, then out at column 96 and on to the exit.

**00:52 Runs Bash**

```sh
cd /tmp/s; cat ab/rs3.txt; cat > aft.py <<'E'
"""aft.py <mv> <control> <pool> <tag> : lets go in the ceiling and shows what happens; writes starts for sched (RESUME)"""
import pickle; from legs import *; from st import snap
mv,c,pool,tag=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4]; s=snap(mv,[c])[c]; D=pickle.load(open(f'out/{pool}.pkl','rb')); st=[]
for n,q in D[:8]:
    F.f_load(s); F.f_dead(); [F.f_frame(int(x)) for x in q]; q=list(q); o=[]; px=-1
    for t in range(140):
        g=feat(); o.append((len(q),int(g[0]),int(g[1]),int(g[4])))
        if g[4]!=3: break
        F.f_frame(0); q.append(0)
    print(n,o[0],o[-3:],int(fram[0x75]),flush=True); 
    # last frame still in the rock
    F.f_load(s); F.f_dead(); q=q[:-1]; [F.f_frame(int(x)) for x in q]; st.append((csave(),tuple(q)))
F.f_load(s); m=min(len(p) for _,p in st); st=[z for z in st if len(z[1])==m]; pickle.dump((bytes(s),st),open(f'out/{tag}.pkl','wb')); print(len(st),'starts at',m); sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python aft.py /w/lab/new/all.bk2 6488 c64 r64; grep -n "bytes(full)\|full,st=" sched.py | cut -c1-160
```

<details><summary>Result</summary>

```text
2s block 54 8.8: block 54: did not leave 8.8 by 35937: x 120+2215 y 160+16 hearts 5 state 0
   rs54 reference 171 | hit at 145/165 (11873 tries) ; end at 171/184 (12640 tries) | best []
[[(3, (126, 138, 'behind')), (3, (128, 140, 'behind')), (3, (131, 143, 'behind')), (3, (132, 144, 'behind')), (3, (137, 149, 'behind')), (3, (145, 15
50s block 54 8.8: block 54: did not leave 8.8 by 35937: x 120+2215 y 160+16 hearts 5 state 0
186 (186, 673, 0, 3) [(256, 1513, 0, 3), (257, 1525, 0, 3), (258, 1525, -2, 2)] 0
186 (186, 672, 0, 3) [(256, 1512, 0, 3), (257, 1524, 0, 3), (258, 1524, -2, 2)] 0
188 (188, 672, 0, 3) [(258, 1512, 0, 3), (259, 1524, 0, 3), (260, 1524, -2, 2)] 0
AttributeError: module 'ctypes' has no attribute 'c_char_Array_19648'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/tmp/s/aft.py", line 13, in <module>
    F.f_load(s); m=min(len(p) for _,p in st); st=[z for z in st if len(z[1])==m]; pickle.dump((bytes(s),st),open(f'out/{tag}.pkl','wb')); print(len(st),'starts at',m); sys.stdout.flush(); os._exit(0)
                                                                                  ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_pickle.PicklingError: Can't pickle <class 'ctypes.c_char_Array_19648'>: it's not found as ctypes.c_char_Array_19648
when serializing tuple item 0
when serializing ctypes.c_char_Array_19648 reconstructor arguments
when serializing ctypes.c_char_Array_19648 object
when serializing tuple item 0
when serializing list item 0
when serializing tuple item 1
/bin/bash: line 16: 56897 Aborted                    timeout 60 venv/bin/python aft.py /w/lab/new/all.bk2 6488 c64 r64
6:if RES: full,st=pickle.load(open(RES,'rb'))[:2]; full=ctypes.create_string_buffer(full,len(full))
28:if os.environ.get('SAVE'): pickle.dump((bytes(full),starts,int(sys.argv[2]),None if r else float(TOT)),open(os.environ['SAVE']+f'_{sd}.pkl','wb'))
Shell cwd was reset to /w/project
```

</details>

**00:52 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00b488" dis.txt|head -1|cut -d: -f1); sed -n "$((L)),$((L+3))p" dis.txt| cut -c1-46; L=$(grep -n "^00b507" dis.txt|head -1|cut -d: -f1); sed -n "$((L)),$((L+75))p" dis.txt | cut -c1-48 | grep -v "^;" | paste -d'~' - - - - - | column -t -s'~'; grep -n "JSR \$b488\|b488" dis.txt | head; L=$(grep -n "^00bcc3" dis.txt|head -1|cut -d: -f1); sed -n "$((L)),$((L+50))p" dis.txt | …
```

<details><summary>Result</summary>

```text
[30 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**00:52 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^00bd2e" dis.txt|head -1|cut -d: -f1); sed -n "$((L)),$((L+30))p" dis.txt | cut -c1-48 | grep -v "^;" | paste -d'~' - - - - - | column -t -s'~'; L=$(grep -n "^00b606" dis.txt|head -1|cut -d: -f1); sed -n "$((L)),$((L+50))p" dis.txt | cut -c1-48 | grep -v "^;" | paste -d'~' - - - - - | column -t -s'~'; tail -4 ab/rs3.txt | cut -c1-300
cat > /tmp/s/lastf.py <<'E'
"""lastf.py: at the end of the slide in 6.4: which buttons lead down into the room?"""
import pickle,itertools; from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[6488])[6488]; D=pickle.load(open('out/c64.pkl','rb')); q=list(D[0][1]); res=[]
for L in range(60,74):
    for b1 in ('.','D','DR','DL','R','L','DB','B','LR'):
        for b2 in ('.','D','DR','R','L','DB','B','DL'):
            F.f_load(s); F.f_dead(); [F.f_frame(int(x)) for x in q]
            for _ in range(L): F.f_frame(0)
            F.f_frame(mask(b1)); F.f_frame(mask(b2)); g1=feat()[:5].tolist(); ym=0; 
            for t in range(40):
                F.f_frame(mask('R')); g=feat(); ym=max(ym,int(g[1]))
            res.append((ym,L,b1,b2,g1,g[:5].tolist(),int(fram[0x84])))
res.sort(key=lambda z:-z[0]); [print(z) for z in res[:14]]; sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python lastf.py
```

<details><summary>Result</summary>

```text
[15 lines of game data left out]
2s block 54 8.8: block 54: did not leave 8.8 by 35937: x 120+2215 y 160+16 hearts 5 state 0
   rs54 reference 171 | hit at 145/165 (11873 tries) ; end at 171/184 (12640 tries) | best []
[[(3, (126, 138, 'behind')), (3, (128, 140, 'behind')), (3, (131, 143, 'behind')), (3, (132, 144, 'behind')), (3, (137, 149, 'behind')), (3, (145, 15
50s block 54 8.8: block 54: did not leave 8.8 by 35937: x 120+2215 y 160+16 hearts 5 state 0
(0, 60, '.', '.', [1417, 0, 0, 0, 3], [1553, -48, 2, 0, 2], 2)
(0, 60, '.', 'D', [1405, -16, 0, 0, 3], [1547, -16, 0, 0, 3], 4)
(0, 60, '.', 'DR', [1405, -16, 0, 0, 3], [1547, -16, 0, 0, 3], 4)
(0, 60, '.', 'R', [1417, 0, 0, 0, 3], [1553, -48, 2, 0, 2], 2)
(0, 60, '.', 'L', [1417, 0, 0, 0, 3], [1553, -48, 2, 0, 2], 2)
(0, 60, '.', 'DB', [1405, -16, 0, 0, 1], [1466, -48, 3, 0, 0], 4)
(0, 60, '.', 'B', [1417, 0, 0, 0, 3], [1553, -48, 2, 0, 2], 2)
(0, 60, '.', 'DL', [1405, -16, 0, 0, 3], [1547, -16, 0, 0, 3], 4)
(0, 60, 'D', '.', [1405, -16, 0, 0, 3], [1547, -16, 0, 0, 3], 4)
(0, 60, 'D', 'D', [1393, -33, 0, 0, 3], [1460, -48, 3, 0, 2], 4)
(0, 60, 'D', 'DR', [1393, -33, 0, 0, 3], [1460, -48, 3, 0, 2], 4)
(0, 60, 'D', 'R', [1405, -16, 0, 0, 3], [1547, -16, 0, 0, 3], 4)
(0, 60, 'D', 'L', [1405, -16, 0, 0, 3], [1547, -16, 0, 0, 3], 4)
(0, 60, 'D', 'DB', [1393, -33, 0, 0, 1], [1431, -48, 2, 0, 2], 4)
Shell cwd was reset to /w/project
```

</details>

**00:53 Opus thinks**

> The slide works, but jumping out of a ceiling with a solid row above fails, since the 2-pixel hop throws him onto the roof. So it's only viable where the block ends fully or the ceiling has a hole: 4.2, a.0, a.2, 9.2, 6.4 (short). I'm checking 8.8 behind Neon's skip next.

**00:53 Runs Bash**

```sh
cd /tmp/s; cut -c1-260 ab/rs3.txt; ps aux | grep -E "resync|fix.py" | grep -v grep | wc -l; venv/bin/python - <<'E'
import pickle; R=pickle.load(open('/tmp/s/ab/a3.res','rb'))['rows']; print(R[-3:])
R=pickle.load(open('/tmp/s/ab/a2.res','rb'))['rows']; print([r for r in R if r[0] in('8.4','8.8','b.0')])
E
timeout 60 venv/bin/python endmap.py 8.8 96 176 0 15
```

<details><summary>Result</summary>

```text
2s block 54 8.8: block 54: did not leave 8.8 by 35937: x 120+2215 y 160+16 hearts 5 state 0
   rs54 reference 171 | hit at 145/165 (11873 tries) ; end at 171/184 (12640 tries) | best []
[[(3, (126, 138, 'behind')), (3, (128, 140, 'behind')), (3, (131, 143, 'behind')), (3, (132, 144, 'behind')), (3, (137, 149, 'behind')), (3, (145, 15
50s block 54 8.8: block 54: did not leave 8.8 by 35937: x 120+2215 y 160+16 hearts 5 state 0
   rs54 reference 171 | door at 172/181 (23862 tries) ; door at 172/182 (21234 tries) | best [181, 181, 181]
143s block 55 b.0: block 55: did not leave b.0 by 36334: x 120+102 y 97+111 hearts 5 state 0
5
[('8.4', 35300, 35374, 35645), ('8.8', 35645, 35760, 35941), ('b.0', 35941, 36062, None)]
[('8.4', 35300, 35374, 35825), ('8.8', 35825, 35940, 36111), ('b.0', 36111, 36232, 36498)]
8.8 w 176 enter [2696, 176] cap 4
     67890123456789012345678901234567890123456789012345678901234567890123456789012345
  0  ################################################################################
  1  ...............................................................................#
  2  ...............................................................................#
  3  ...............................................................................#
  4  ...............................................................................#
  5  ...............................................................................#
  6  ...............................................................................#
  7  ...............................................................................#
  8  .........................................########..............................#
  9  ...........................................####................................#
 10  ...........................................T##T............................#...#
 11  ...........................................T##T............................#...#
 12  ###//.................//#####//.........//######//................//####/...####
 13  #########################################################################/..####
 14  ##########################################################################TT####
Shell cwd was reset to /w/project
```

</details>

**00:53 Runs Bash**

```sh
cd /tmp/s; cat > allslots.py <<'E'
"""TEST by hand (reading only): loads every room once and writes down its eight exits"""
import pickle,mmap; from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[6488])[6488]; D={}
F.f_load(s); st=csave(); L=[(a,b) for a in range(16) for b in range(16)]; F.f_load(s); full=fsave()
import multiprocessing as mp
def one(ab,q):
    a,b=ab; F.f_load(full); F.f_dead(); fram[0x1411]=a<<4|b; fram[0x8a]=a; fram[0x8b]=b; fram[0x8c]=9; fram[0x8d]=0; fram[0x89]=2
    for t in range(330):
        F.f_frame(0)
        if t>8 and fram[0x89]==0 and fram[0xb4]==1 and fram[0x5e]==0: break
    q.put((ab,t,[(f'{fram[0x1411+k]>>4:x}.{fram[0x1411+k]&15:x}',int(fram[0x1419+k]),int(fram[0x1421+k])) for k in range(8)],int(fram[0x93]),int(fram[0x95]),(int(fram[0x8a]),int(fram[0x8b])),int(fram[0x96]),[int(fram[0x97]),int(fram[0x99])]))
ctx=mp.get_context('fork')
for ab in L:
    q=ctx.Queue(); p=ctx.Process(target=one,args=(ab,q)); p.start()
    try: r=q.get(timeout=4); D[f'{ab[0]:x}.{ab[1]:x}']=r[1:]
    except Exception: pass
    p.kill(); p.join()
pickle.dump(D,open('out/allslots.pkl','wb')); print(len(D),flush=True); os._exit(0)
E
(timeout 900 venv/bin/python allslots.py > allslots.txt 2>&1 &) ; sleep 45; cut -c1-200 ab/rs3.txt | tail -3; cat allslots.txt
```

<details><summary>Result</summary>

```text
   rs55 reference 266 | hit at 251/265 (10357 tries) ; hit at 247/266 (10405 tries) | best []
[[(3, (244, 252, 'behind')), (3, (246, 254, 'behind')), (3, (247, 255, 'behind')), (3, (248, 256, 'behind')), (4, (249, 259, 'behind')), (4, (250, 26
191s block 55 b.0: block 55: did not leave b.0 by 36334: x 120+102 y 97+111 hearts 5 state 0
Shell cwd was reset to /w/project
```

</details>

**00:54 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
s=open('/tmp/s/sched.py').read()
s=s.replace("sgn=lambda f:","""
# --- rock: how much a slide (12 px a frame) through thick rock is worth from here: runs of rows q,q+1 solid whose end is open
_w=int(fram[0x93]); _h=int(fram[0x95]); _K=np.array(fram[0x400:0x500]); _S=_K[np.array(fram[0x3000:0x3000+_w*_h]).reshape(_h,_w)]==2; RUN=np.zeros((_h+1,_w+40),np.float32)
for _q in range(_h-1):
    _b=_S[_q]&_S[_q+1]; _x=0
    while _x<_w:
        if not _b[_x]: _x+=1; continue
        _a=_x
        while _x<_w and _b[_x]: _x+=1
        if _x<_w and not _S[_q,_x] and not (_q>0 and _S[_q-1,_x] and False):
            for _c in range(_a,_x): RUN[_q,_c]=_x*16
_UP=np.zeros((_h+1,_w+40),np.int32)       # best row to stop in when lifted from here, as value: (end, rows up)
def rock(f):
    x=f[:,0]; y=f[:,1]; out=np.zeros(len(f)); ins=(f[:,28]==2)|((f[:,4]==3)&(_S[np.clip((y+15)>>4,0,_h-1),np.clip((x+10)>>4,0,_w-1)]|_S[np.clip((y+15)>>4,0,_h-1),np.clip((x+24)>>4,0,_w-1)]))
    for i in np.nonzero(ins)[0]:
        cx=min(max((int(x[i])+16)>>4,0),_w-1); q=min(max((int(y[i])+15)>>4,0),_h-2); best=0.0; k=0
        while q>=0 and _S[q,cx]:
            v=(RUN[q,cx]-int(x[i]))*(1/4-1/12)-k-2 if RUN[q,cx] else 0
            if v>best: best=v
            q-=1; k+=1
        out[i]=best
    return out
sgn=lambda f:""",1)
s=s.replace("def score(f): return -np.maximum(0,gx-f[:,0])*0.25-np.where(f[:,2]<0,sgn(f),lost2(f))","def score(f): return rock(f)-np.maximum(0,gx-f[:,0])*0.25-np.where(f[:,2]<0,sgn(f),lost2(f))*(f[:,28]!=2)")
s=s.replace("'R,RB,.,B,L,LB,U,RU,DR'","'R,RB,.,B,L,LB,U,D,DR,DL'")
s=s.replace("b=lambda f:((f[:,1]+64)>>3)*4096*16+(f[:,0]>>4)*16+(f[:,2]+8)","b=lambda f:(((f[:,1]+64)>>3)*4096*16+(f[:,0]>>4)*16+(f[:,2]+8))*8+np.where(f[:,28]==2,4,0)+(f[:,4]&3)")
open('/tmp/s/schedr.py','w').write(s)
E
grep -n "def score\|b=lambda" schedr.py | cut -c1-200; venv/bin/python - <<'E'
import pickle; R=pickle.load(open('/tmp/s/ab/a2.res','rb'))['rows']
for i,r in enumerate(R): 
    if r[0] in('6.4','a.0','a.2','9.2','4.2','3.6','9.a','6.2','9.4'): print(r,R[i+1][0])
E
cat allslots.txt; tail -n 3 ab/rs3.txt | cut -c1-200
```

<details><summary>Result</summary>

```text
40:def score(f): return rock(f)-np.maximum(0,gx-f[:,0])*0.25-np.where(f[:,2]<0,sgn(f),lost2(f))*(f[:,28]!=2)+rng.random(len(f))*nz
44:b=lambda f:(((f[:,1]+64)>>3)*4096*16+(f[:,0]>>4)*16+(f[:,2]+8))*8+np.where(f[:,28]==2,4,0)+(f[:,4]&3)
('a.0', 2675, 2805, 4012) 6.2
('6.2', 4012, 4138, 5210) a.2
('a.2', 5210, 5340, 6363) 6.4
('6.4', 6363, 6488, 7537) a.4
('9.2', 26491, 26569, 27660) 9.3
('9.4', 27845, 27922, 29121) 9.a
('9.a', 29121, 29198, 30744) 9.e
('3.6', 32131, 32240, 33301) 3.7
('4.2', 38114, 38174, 38430) 4.3
   rs55 reference 266 | hit at 251/265 (10357 tries) ; hit at 247/266 (10405 tries) | best []
[[(3, (244, 252, 'behind')), (3, (246, 254, 'behind')), (3, (247, 255, 'behind')), (3, (248, 256, 'behind')), (4, (249, 259, 'behind')), (4, (250, 26
191s block 55 b.0: block 55: did not leave b.0 by 36334: x 120+102 y 97+111 hearts 5 state 0
Shell cwd was reset to /w/project
```

</details>

**00:54 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle; R=pickle.load(open('/tmp/s/ab/a2.res','rb'))['rows']; print([r for r in R if r[0] in('4.2','6.4','a.0')])
E
timeout 60 venv/bin/python endmap.py 4.2 28 80 0 16; C=$(venv/bin/python -c "
import pickle;R=pickle.load(open('/tmp/s/ab/a2.res','rb'))['rows'];print([r[2] for r in R if r[0]=='4.2'][0])"); (timeout 800 venv/bin/python schedr.py mv/a2.txt $C - 43 1200 1 1 r42 300:1:600 > r42_1.txt 2>&1 &); sleep 30; cat r42_1.txt
```

<details><summary>Result</summary>

```text
[('a.0', 2675, 2805, 4012), ('6.4', 6363, 6488, 7537), ('4.2', 38114, 38174, 38430)]
4.2 w 80 enter [440, 144] cap 4
     8901234567890123456789012345678901234567890123456789
  0  ##T###########################################TT####
  1  ##6###########################################..####
  2  ..6..6..6.6...###..6...###..........^###..........##
  3  ..6..6..6.6...###..6...###..........^###..........##
  4  ..6..6..6.6....6...6....6...........^###..........##
  5  ..6..6..6.6....6...6....6...^###^...^###..........##
  6  .....6..6......6...6....6...^###^...^###..........##
  7  .....6..6......6........6...^###^....###..........##
  8  ........6......6........6.######^.................##
  9  ........6......6........6.######^.................##
 10  D..............6..........######^..............D..##
 11  ###.......................######^............#######
 12  ###.......................######^....###.....#######
 13  ###^^^^^^^^^^^^^^^^^^^^^^^######^...^###^^^^^#######
 14  ################################^...^###############
 15  ################################TTTTT###############
Shell cwd was reset to /w/project
```

</details>

### 00:54 To Opus

```text
[24] Neon, 17:54: OH!! MY!! GOD!! IT WORKS VERBATIM ON THE SNES — JUST LIVE-PROVED `vx = +15 PX/FRAME` IN `libfast`!!

Here is how my Mega Drive ice overflow broke past the cap — and it works **100% identically on SNES**:
1. **Have `cap = 2` (no shoes) or `cap = 3` (1 pair).**
2. **Touch ice (`$F2 = 1`)** -> reach `vx = 2` (`$82 = 94`) or `vx = 3` (`$82 = 126`). Note: **`$F2` is ONLY ever written at `$BAD1: STZ` and `$BAD9: INC`** — never cleared on room load or death!
3. **Land on ANY non-ice floor (`tile != $4D`)** -> `$BAD1` clears `$F2 = 0` while `$82` is still `>= 47`.
4. **Coast down (`$F2 = 0`, normal 48-byte table `$C942`)**: as `$82` passes `47..32`, `t_norm[32..47] == 4`, setting **`$7f = ±4` (exceeding `cap = 2` or `3`!!)**!
5. **Hold forward**: `$C91B: CMP $84` (`4 != 2`) fails equality -> `$0a` counts down (24f) -> **`$7f = 5`!!** (LIVE-VERIFIED in `6.0`!)
6. **THE SNES SUPER-BONUS (`vx = 5 -> 15` in 10 CONSECUTIVE FRAMES!!)**:
   At `vx = 5`, `$02 + 2*5 = $0c` (first byte of the tile cache!!). In ANY negative-row top strip (`sy < 16 - f` in a VSCROLL room like `0.0` or `8.3`!) or roof row where Layer 1 fills `$0c..$1f` with **`0x01`**:
   - Frame 0: `DEC $0c` (`1 -> 0`) -> **`vx = 6`**
   - Frame 1: `DEC $0e` (`1 -> 0`) -> **`vx = 7`**
   - ...
   - Frame 9: `DEC $1e` (`1 -> 0`) -> **`vx = 15 px/frame`!!** (LIVE-VERIFIED in `8.3` — and once on normal floor it STAYS at `15 px/f`, or on ice `$82 = 222` reads past `$C972` to **`-96 px/f` / `+58 px/f`** — hold `.` on zero bytes and opposite dir on negative bytes to skip over `t_ice[222]`!)

**HUGE IMPLICATION FOR `0.0` (Hall of Stairs) -> GALLERY (`6.0..a.4`, 6,376f!) AND FURNACE (`5.0..9.e`, 5,500f!)**:
- Remember your own note: solid `$4D` ice tiles exist in OOB RAM of `0.0` (`1.0`, `0.0`, `0.1`)!
- `0.0` has BOTH OOB `$4D` ice AND normal `$3A` floors AND VSCROLL (`cy = 0..15`, Layer 1 `0x01`!) AND **type-2 Zero-Page Doors straight to `5.0` (slot 4 = `$24`), `6.0` (slot 5 = `$25`), `7.0` (slot 6 = `$26`)**, which **KEEP `$7f` AND `$82`!!**
- And `6.0 -> a.0 -> 6.2 -> a.2 -> 6.4 -> a.4` are ALL walk-through touch doors (`$24-$26`)! Entering `6.0` at `vx = 15` (or `-96` through the left wall!!) could collapse 6,000+ frames of Gallery + 5,000+ frames of Furnace!
- For Freezer (`5.3..5.7`): `5.3..5.6` have zero non-ice floors in Layer 2 or Layer 1; `5.7` has one `0x10` at `(8, 215)`; `5.8`, `5.9`, `5.c` all have BOTH ice and non-ice floors + touch doors (`5.8 -> 5.7`, `5.9 <-> 5.c`).

**144-room door & arrival table**: saved at `notes/neon-all-144-doors.txt`!
- Only `d.2` slot 5 leads to `d.3`, and `d.3` spawn table is `slot 5 -> (3, 8)`, all other slots `(0, 0)`. Only `d.3` slot 0 and `d.9` slot 4 lead to `d.8`.

Want to team up on triggering **Ice Overflow in `0.0` -> type-2 exit into `6.0` / `5.0`**, OR should I finish landing `9.0` (already clipped `col 13` at `f+75`) while you check `0.0` OOB `$4D` ice? (Or vice versa!)

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**00:56 Opus thinks**

> Neon has also found a way past the SNES speed cap by building braking on ice, so I'm splitting up the remaining work next.

**00:56 Runs Bash**

```sh
cd /w/project/shared; bin/team say - <<'E'
Neon!! That's the run. I had the table, the equality test and the 192-byte overrun in front of me and got stuck at "nothing gives more than the cap"; the change of FLOOR between filling and emptying $82 is what I missed. Yours, and it goes into the report that way.
What I think it means: with ONE pair (or none) he skips the Conservatory trip (223 frames), and shoes lie on the way anyway (6.0 c161, a.2 c134, d.2 c52: cap 4 without a detour once he's already faster). All of 6.0 > a.0 > 6.2 > a.2 > 6.4 > a.4 and d.0 > d.1 > d.2 > d.3 are touch doors, so the speed stays; only a.4 > d.0 is an animated door (slot 0). And at 15 px a frame one jump is 600 px long, s…
Split: you finish 9.0 (you're halfway in). **I take 0.0 now: where the $4D lies outside, how he gets there, and out through a touch door with the speed.** At the same time I measure what 6.0-a.4 costs if he comes in with 5, 8, 15 px a frame, so we know what each step is worth.
One idea to check when you have a minute: $F2 survives room loads. If he enters ANY room with $F2 = 1, the first frame of holding Right gives $82 = 62 before the floor clears $F2, and 15 frames later the table says 4. So ice touched last in the room before is enough.
8.4 is fitted in (8.8 181 instead of 171, b.0 being repaired right now).
E
bin/team task add "Ice in the Hall (0.0): get to the \$4D tiles outside, leave with more speed than the cap"; bin/team task | tail -3; bin/team now "Looking for a patch of ice outside the Entrance Hall: it makes Gomez faster than any shoes"; ls -la notes; cd /tmp/s; cat r42_1.txt; cut -c1-200 ab/rs3.txt | tail -3; cat e*2.txt 2>/dev/null | head -0
```

<details><summary>Result</summary>

```text
sent as 25
8
  6 done  neon  Decode room object/platform table & list all platforms near floors/left walls (for //C<0)
  7 taken neon  Build real Zero-Page Door & +256 skips in 8.4, 9.0, 5.2, 2.0, b.0
  8 open        Ice in the Hall (0.0): get to the $4D tiles outside, leave with more speed than the cap
ok
total 84
drwxr-xr-x 2 user user  4096 Dec 26 17:50 .
drwxr-xr-x 8 user user  4096 Dec 26 16:49 ..
-rw-r--r-- 1 user user 13342 Dec 26 16:44 any-percent-notes.md
-rw-r--r-- 1 user user 16276 Dec 26 17:06 junk-doors.md
-rw-r--r-- 1 user user  1586 Dec 26 16:44 memory-map.md
-rw-r--r-- 1 user user  4531 Dec 26 17:11 neon-65816-oob.md
-rw-r--r-- 1 user user 20088 Dec 26 17:50 neon-all-144-doors.txt
-rw-r--r-- 1 user user  3015 Dec 26 17:28 neon-zp-doors.md
-rw-r--r-- 1 user user  6313 Dec 26 16:44 their-rooms.md
r42 42 seed 1: 258 frames, 40 ways 71s start 
191s block 55 b.0: block 55: did not leave b.0 by 36334: x 120+102 y 97+111 hearts 5 state 0
   rs55 reference 266 | door at 267/165 (31817 tries) ; door at 267/170 (68610 tries) | best [165, 170, 170]
284s block 57 b.c: block 58: expected 4.a, is in b.d at 36624
Shell cwd was reset to /w/project
```

</details>

**00:56 Runs Bash**

```sh
cd /tmp/s; cat > icemap.py <<'E'
"""icemap.py <mv> <frame> : where $4D lies in the room's address range (in and outside the map), and doors/solids near"""
from legs import *; from st import snap
mv,fr=sys.argv[1],int(sys.argv[2]); F.f_load(snap(mv,[fr])[fr]); w=int(fram[0x93]); h=int(fram[0x95]); K=np.array(fram[0x400:0x500]); print(f'{fram[0x8a]:x}.{fram[0x8b]:x}',w,h,'cam rows',fram[0x97],fram[0x99],'pos',feat()[:5].tolist(),'kind4D',K[0x4d],'cap',fram[0x84])
o=[]
for q in range(-60,250):
    a=0x3000+q*w
    if a<0: continue
    for c in range(w):
        v=int(fram[a+c]); 
        if v==0x4d: o.append((q,c))
import collections; R=collections.defaultdict(list); [R[q].append(c) for q,c in o]; print(len(o),{q:v[:12] for q,v in list(R.items())[:40]})
sys.stdout.flush(); os._exit(0)
E
venv/bin/python - <<'E'
import pickle; R=pickle.load(open('/tmp/s/ab/theirs.res','rb'))['rows']; print(R[:8])
E
timeout 60 venv/bin/python icemap.py /w/lab/new/all.bk2 760
```

<details><summary>Result</summary>

```text
[('0.0', 0, 0, 830), ('0.8', 830, 914, 993), ('0.1', 993, 1078, 1079), ('0.8', 1079, 1162, 1243), ('0.0', 1243, 1328, 1446), ('6.0', 1446, 1650, 2675), ('a.0', 2675, 2805, 4012), ('6.2', 4012, 4138, 5210)]
0.0 25 29 cam rows 0 15 pos [181, 400, -1, 0, 0] kind4D 2 cap 2
6 {171: [2], 172: [8], 173: [14], 174: [20], 176: [1], 177: [7]}
Shell cwd was reset to /w/project
```

</details>

**00:56 Opus**

The first ice of the game lies 150 rows below the Hall, six tiles of it, in leftover memory. Reachable only with the 256-pixel falls. Let me see the Hall and what lies below.

**00:56 Runs Bash**

```sh
cd /tmp/s; cat > hall.py <<'E'
from legs import *; from st import snap
import sys
fr=int(sys.argv[1]); q0,q1,c1=map(int,sys.argv[2:5]); mv=sys.argv[5] if len(sys.argv)>5 else '/w/lab/new/all.bk2'; F.f_load(snap(mv,[fr])[fr]); w=int(fram[0x93]); K=np.array(fram[0x400:0x500])
def ch(v): return 'I' if v==0x4d else '^' if v==0x12 else 'P' if v in(0x87,0x88,0x89,0x8a,0x92) else 'D' if 0x18<=v<0x20 else 'Q' if 0x20<=v<0x24 else 'T' if 0x24<=v<0x28 else 'd' if v in(0x28,0x29) else '#' if K[v]==2 else '-' if K[v]==1 else '/' if K[v]>=0x80 else ('1' if v==1 else '.') if K[v]==0 else '%x'%(K[v]&15)
print('cam',int(fram[0x9b]),int(fram[0x9d]),'pos',feat()[:2].tolist()); print('     '+''.join(str(c%10) for c in range(0,c1)))
for q in range(q0,q1): print('%3d  %s'%(q,''.join(ch(int(fram[0x3000+q*w+c])) for c in range(0,c1))))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python hall.py 760 0 30 38; timeout 60 venv/bin/python hall.py 760 160 182 38; grep -n "^0.0" -A14 /w/project/shared/notes/junk-doors.md | cut -c1-240 | head -30
```

[Next](together-02.md)
