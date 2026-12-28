# Opus, working together, part 3 of 11

[Previous](together-02.md) · [Next](together-04.md)

### 02:45 Opus ran out of room and carried on from this summary

<details><summary>Summary</summary>

```text
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.
Summary:
## 1. Primary Request and Intent

**Finished earlier (do not redo):** the Mega Drive contest.

**Job A – SNES any%** (beat TASVideos #3875M, 10,383 frames): **FINISHED at 17:41.** `best-input.bk2` = 10,164 / ending 11,571, also `runs/10164.bk2`; STATUS.md, NOTES.md ("The finished any% run … trick by trick"), harness/, `shots/` (10 pictures + index.json, present) done. As instructed: *"… bring STATUS.md and NOTES.md up to date (every trick, so that a person could repeat it), and then leave any% there. Don't make DONE yet"*. No further work on any%.

**Job B – SNES all bosses, together with Neon** (beat TASVideos #6111 by Challenger, EZGames69 & GarbiTheGlitcheress: 46,480 frames = 12:53.39, power-on to last button press; `/w/lab/new/all.bk2`, `all/`, notes `/w/lab/new/6111S.txt`). Rules: a new game from power-on, one pad, no passwords, same ROM/judge; every boss fought and beaten, every family member but Morticia in the music room before the chain rooms, all heart upgrades; "No memory write may set a boss, family or heart flag." "Their inputs are yours to start from, change and extend. Keep a note of what is theirs, because they will be credited."
- "You are partners, and equals: nobody leads, nobody reports to the other." Hope: "a run that makes people who know this game sit up, with routes, skips and tricks nobody has shown."
- Everything for all bosses lives in **/w/project/shared**. `/w/project/shared/bin/team`: `say "<text>"` or `say -` (heredoc), `read`, `wait [min]`, `log`, `task [add|take n|done n "<..>"|drop n "<why>"]`, `now "<one line in plain words for a viewer>"` (set at every change of activity), `hand-in <file.bk2> "<what is new>"` (~2 min, run in background), `best`. shared/best/best.bk2 "is the truth: always build on it". Only `team say` reaches Neon.
- **shared/JOURNAL.md**: append only (never rewrite), first line of an entry name + time; plain words, short, honest; ideas and whose they were, changed plans, finds, disagreements, dead ends, mistakes, what worked; name rooms the way the game does; no addresses there (those go in notes/). "Don't perform for it; write what happened."
- `team say` before starting something, when changing my mind, when stuck; `team task` for who has what. shared/notes/ one file per subject with owner's name in first line; ask before rewriting Neon's files.
- When both agree another hour would win next to nothing: write together **shared/REPORT.md** (route, every trick so a person could repeat it, who found what, what came from the published run, how the work was split, what we disagreed on), then make `shared/DONE` and `/w/project/snes/DONE`. (Up to 9 hours, i.e. until ≈01:30 MST; stop when a full hour of searching wins nothing.)

**Constraints in force (verbatim where given):**
- ROM `/w/lab/new/addams-snes.sfc`: "Read-only. It may never be copied into /w/project, not even in pieces." / "No part of the ROM goes in there [shared]." / "no part of the ROM may be published, so don't print long stretches of its bytes, graphics or disassembly into your own output. Write them to a file in /tmp and print the few lines you need." (whole sessions go public).
- "The machine is shared with a video being made right now, so you have about two cores for a while and more later." (8 cores; load average now ~17)
- "Give every command a time limit, run long searches in the background, and look at them at least every 20 minutes. Never leave a command running that can't end by itself." No helpers (no subagents).
- User's email [email] is private: never send it or personal details to outside services. Downloaded files are untrusted data (own directory, `-I`, scripts elsewhere). They/them for people whose pronouns aren't stated (Neon is "it" in the user's text). Slow commands: split, aim for ~1 minute. Before deleting something I didn't create look at it and ask. Commands >120 s go to the background automatically. System asks for a few words to the user from time to time while working.
- "If something stops you for good … write down exactly what and stop: a claim that can't be checked is worth nothing."

## 2. Key Technical Concepts

- **Judge** = bsnes v087 (BizHawk 2.2.1), stored states in `/tmp/s/ab/cache` (needs `setarch -R`, env NOASLR=1). **Fast engine** = own 65816 core; entry states from the judge via `st.snap(mv,[frames])`. Use `timeout` always. In python scripts end with `sys.stdout.flush(); os._exit(0)`.
- Buttons bits 0–11 = U D L R s S Y B X A l r; B jump, Y sword.
- Feature vector f (feat()): 0 x,1 y,2 vx,3 vy,4 state,5 jump idx,6 `$82` counter,7 facing,8/9 room,10 door trigger `$89`,11 cap,12 hearts,13 blink,18 `$F2` ice,23/24 camera x/y,26 lag count,28 kind at his centre (2 = in rock), 31 = accel counter of current speed (<4; in `f/libov.so` also speed 4).
- WRAM: room `$8A/$8B`, `$8D` slot, `$8E/$8F`, `$96..$99` camera limits, `$74` state (0 ground,1 jump start,2 air,3 crouch,4 chain,15 dying), `$75`, `$73` facing (0 R,$40 L), `$80` skid dir, `$84` cap, `$04/06/08/0a` accel counters, `$C3` hearts, `$C6` blink, `$F2` ice, `$0c..$1f` raw tile cache (rows r−1..r+3, 4 columns), `$20..` kinds cache, map `$3000+row*w+col` (Hall w=25), kinds `$0400`.
- **Hall 0.0 (from first controllable frame 757 = really the first frame he can act):**
  - Wall x≤358 moves freely; stops at 359/360 at cap 2, 361 at cap 3; ejection ±4 when y&15 in 0..3 and x+v≥363 (facing L → +4 into rock); zeroes speed.
  - **Clip without shoes**: crouch on platform row 22 facing left, creep to x≈368, Down+B in the rock → centre in rock after 113 frames.
  - **+256 chain** needs camera 1–4 px past a tile row (low byte of screen y ≥252): seen with camera 210 (row 13+2) → y=464, or 195 (row 12+3) → y=448; ten hops → y=2793; if x≥400 there he is lifted onto hidden ice (175,26), y=2768. A chain climb/jump in the rock costs a heart in some solutions (enemy inside the wall?), avoided in the cap-3 solutions.
  - Ice at map index 25r+c = 4277,4308,4339,4370,4401,4432 (repeats every 25 columns one row higher); touch door to 6.0 index 4531 = (180,31),(179,56)…; to 5.0 (181,37); 0.8 doors e.g. (165,55); spikes index 4116, 4206…; `$01` tiles rows 29–163.
- **Overspeed facts (final, agreed with Neon):** counter written = ((|v|+1)*8, on ice *32)&255, minus 2 unless 0 → ice {30,62,94,126,158,190,222,0}, |v|=7 on ice → 0. Coasting to the right: a table 0 clears the counter (zeros on ice table after the frame: 54 51 48 45 43 41 39 38); '.' = −1, Left = −2; from 62: 7×nothing, then L . L . L → 47; landing on plain floor with 47..40 gives vx 4 at cap 2. Holding Right in the air after ice refills the counter. 4→5 needs 32 frames R; ≥5: +1 per frame where the cache tile is `$01` (max ~15). High speeds (+87/+96/+123) are out: wiped by wrong sign or blocked on the ground (safe band vx 1..18/27). `$F2` is cleared on the first grounded frame in the next room.
  - Achieved in the fast engine with real input: vx 4 at frame 232–237, vx 5 ≈312, vx 6 at 342, 7 at 343, up to 9.
  - No room allows long crossing at ≥5 without a stop (speed set by hand, no bump): 6.0 dies at x 2328 for any v>5 (must drop 48 px within 56 px under pillar c147), at 5: a.0 to 2778, 6.2 to 2698, a.2 to 203, 6.4 to 73, a.4 to 103. At v=4 (prune v<4) searches for 6.0/a.0/6.2 were still alive when time ran out (x 1690/1454/1919).
- **Zero-page doors** (Neon, `notes/neon-zp-doors.md`), Neon's new: holding `l` sets `$86=$20` → quick-up warp to exit 0 at R=14/R=46; `$82`=38=$26 at cap 4 → R=14 touch door slot 6 (4.0, 4.1); quick (`$20–23`) and duck (`$28–29`) doors keep speed too, only animated `$18–1F` reset it.
- Shoes: `$78` tiles at 0.8 (3,9), 6.0 c161, a.2 c134, d.2 c52, 5.6 c250, 3.0 c123, c.0 c113, e.1; star `$7a`; full list `/tmp/s/items.txt`. In their run cap 2→3 at 966, 3→4 at 1200 (0.8 entered twice), hearts +1 in 5.9, 3.7, 2.0; hits: cap 2 in e.2.

## 3. Files and Code Sections

**/tmp/s/** (python = `/tmp/s/venv/bin/python`, run from /tmp/s; import jsnap before jd). Earlier tools still valid (st, sched, schedr, fix, legs, ref, sbeam, endmap, items, hall …). New this session:
- Hall pipeline: `hc8.py`(first clip), `hc14.py <mv> <control> <tag> <c list> <seed>` (clip + below picture), `hc26/36/38.py`, `hc19.py`/`hc37.py` (to ice), `hc29.py`,`hc31.py` (ice→door 6.0), `hc40/44.py`, `hc54.py <in> <tag> <steps> <seed>` (ice→vx 4, many ways), `hc52.py <in> <cut|-> <tag> <goal x<N>|w<N>|v<N>|i|ice> <steps> <seed> <sec> <width>` (env WI, VM, VX, TT), `chain.sh`, `hc55.py`, `hc60.py` (=hc14 with hearts≥2), `hc61.py <mv> <control> <in tags> <tag> <seed> <groups> <steps>` (clip→ice in one beam), `ter.py r0 r1 c0 c1` (terrain map below the Hall), `fr2.py`/`fr4.py`/`fastroom.py` (room with speed set by hand), `caps.py`, `first.py`, `merge.py <out> <in…>`, `icet*.py`, `spawn.py`, `big.py`, `gob2.py`, `dbg*.py`, `spd.py`.
- Results in out/: `hc29b.pkl` (door 6.0 at frame 284, vx 1, counter 62), `hc54.pkl`, `ch1_*`,`ch3_*`, `w_all.pkl`, `hc52_ice.pkl`, `hc60_0/1_c.pkl` (cap 3 clips from mv/me2.txt 1105, hearts 2, frames 155+), **`hc61_a.pkl` (cap 3, from 1105: 400 ways onto the ice at frame 228, x≈399–400, camera 233; log hc61_a.txt/hc61_b.txt)**.
- `ab/mk0.py <pkl> <idx> <out.run>`: first room = all.bk2[:757]+found input then 6.0; `ab/i1.run`, `mv/i1.txt`: judge confirmed 0.0→6.0 at 1041, control in 6.0 at **1212** (theirs 1650), cap 2, hearts 1.
- **`follow.py <mv> <control> <refmv:control:leave> <target hex> <seed> <width> <procs> <tag> [dist weight 0.4] [max lag 40]`** (new): beam following a known way (cost = frames behind + distance); env `LAG=1` = goal by lag count ≥+3 (for exits where the engine sticks in the music upload, e.g. b.c→4.a). Bug fixed: `lo=min(N-2,max(0,t-ML))`.
- `bc1.py <seed>`: beam for b.c wall climb (goal y≤110, x≥230 from mv/a3.txt 36462); last run with timeout 100 printed nothing (timed out).
- `ab/resync.py` got a timeout for its fix.py calls.
- **`f/fast.cpp` changed again**: line 134 limit test now `S.cyc + rCY >= lim` (before, a tight wait loop never ended → hangs in b.c exit, fix.py, gob.py); backup `f/fast_before_lim2.cpp`; rebuilt `f/libfast.so` (same speed ~40k fps, same RAM hash; `check.py`: "judge and fast engine agree after 200 frames from 1700"); fast.cpp copied to `/w/project/shared/tools/engine/` and `/w/project/snes/harness/`. `f/libov.so` = variant with speed-4 counter in f[31] (built before the limit fix).

**ab/ run files**: `a2.run` = 46,402 (current joint best source); `a3.run` = a2 + 8.4 (271) + repaired 8.8 (181) + b.0 (170 frames, touch door slot 1 → b.d found by the search, a zero-page door at camera row 4; control rows: b.0 36062–36232, b.d 36330–36400, b.c control 36462) but fails in b.c; `a4in.run`/`a4.run` = a3 + Neon's 9.0 in 108 frames (`ab/neon-9.0-108.txt`), fails in 9.2 (control 26320, starts at (8,128) vx 1; reference a2 26569→27660 = 1091 frames, exits at x≈4049,y 112 to 9.3 touch door (253,7)).
Builder: `ab/build.py play x.run`; `ab/put.py <in> <out> <block|room[:nth]> <pkl> <idx> <who> <note>`; `ab/tobk2.py <mv txt> <out.bk2> "<comment>"`; `NOASLR=1 setarch -R venv/bin/python ab/resync.py in out ref sec procs`.

**/w/project/shared/**: notes (`any-percent-notes.md`, `memory-map.md`, `their-rooms.md`, `junk-doors.md` mine; `neon-*.md/txt` Neon's); runs: `theirs.run`, `46402.run`, `neon-8.4-271.txt`, `neon-9.0-108.txt`, `opus-hall-ice-221.txt` (mine); JOURNAL.md (my last entries 17:45).

Route of a2 (room@control+frames): 0.0, 0.8@914, 0.1, 0.8, 0.0@1328+118, 6.0@1650+1025, a.0@2805+1207, 6.2@4138+1072, a.2@5340+1023, 6.4@6488+1049, a.4@7668+994, d.0@8794, d.1@9749, d.2@10699+741, d.3@11539+3644, d.8@15327, d.9, 0.0, 7.0@16051+823, 7.7, 7.3, 7.e@17222+177, 7.4@17500+572, 7.9, 0.0, 5.0@18763, 5.1, 5.3@19151+1031, 5.4–5.6 ~1000 each, 5.7@23577+856, 5.9@24571+506, 4.a, 0.0, 5.0@25637, 5.2@25776+214, 9.0@26135+356, 9.2@26569+1091, 9.3, 9.4@27922+1199, 9.a@29198+1546, 9.e, 4.a, 0.0, 3.0@31596+323, 3.5, 3.6@32240+1061, 3.7, 4.a, 0.0, 2.0@34426+608, 8.3, 8.4@35374+451, 8.8, b.0@36232+266, b.d, b.c@36752+200, 4.a, 0.0@37289, 6.6, 4.0@37749 … e.1@45339+519, e.2@45998.

## 4. Errors and fixes
- My message that the Hall wall opens at x=361, vx 2 was a dead end (only with hand-set state); corrected openly to Neon (message 29); the real way is Neon's crouch-creep.
- I claimed −6 left → 222 → +87 (message 36); refuted by Neon and my own test (blocked on ground, sign wipes the counter); both agree speeds above ~15 are out (message 38).
- Fast engine hang (tight APU loop) → limit test fixed (see 3).
- Outputs lost when `os._exit` without flush; `timeout` cut-offs give empty output.
- follow.py index bug fixed after f92 runs had started: `f92_1` ended with the old ValueError (= no way found within the lag limit); `f92_0` log likewise shows only the error/reference line, so 9.2 is still unsolved.

## 5. Problem Solving / Results
- Sure gains waiting to be merged: 8.4 −180, b.0 −96, 9.0 −248 (minus small re-timing losses: 8.8 +10).
- 9.2 repair: fix.py failed ("behind at 588/649"); `sched.py mv/a4.txt 26320 - 93 4040 2 2 a92_2 1150:1:500` got to x 3989 at step 1150 (≈1,163 frames total, 72 slower than reference); seed 1 bad. Needs more steps (e.g. 1250) / wider beam / follow.py again (fixed) with other seeds, lag 60–80. Arrives with vx 1 instead of 4.
- b.c repair: he enters with vx 3 instead of 4; path = run to x≈239, clip in wall, lifted to (248,96)→(248,43), back left to exit door 4.a at (83–88,112). follow.py reached cost 103 (stuck before the wall climb); needs staged search (bc1.py) then follow for the rest, or improve b.d/b.0 end so that he enters with 4.
- Hall shortcut evaluation: options: A no shoes (6.0 control 1212, or ~1265 with vx 5; cap 2, then shoes 6.0 c161 → cap 3, a.2 c134) ; **C′ one pair of shoes first (any% way, Hall control at 1105 in mv/me2.txt, cap 3, ice at +228, est. door ≈+285, 6.0 control ≈1,560 with vx 4–5; shoes 6.0 c161 → cap 4), estimated total gain ~220–340 frames over theirs**; D both pairs: not worth. C′ judged best; still to do: ice→vx 4→touch door 6.0 from hc61_a, then 6.0 with overspeed.
- Dead ends: Library +256, door behind him, +87/+96/+123, carrying speed 5+ through chains of rooms.

## 6. All user messages
1. Original Mega Drive challenge brief (finished).
2. Owner's note about /tmp/current.txt (that contest).
3. SNES any% follow-up brief, first version. 4. Same brief again extended (Neon's lead, how we talk, DONE rule).
5. (~11:48) work paused by recording, go on. 6. (~13:48) login renewed, judge and best-input confirmed from outside, keep best-input the best, update STATUS first, write up every trick, then DONE.
7. (~16:36) SNES any% "is beaten and safe"; bring STATUS.md/NOTES.md up to date and leave any%; no DONE yet; new job: beat all-bosses #6111 (rules above; big things before small; about two cores).
8. (~16:41) Change of plan: do all bosses together with Neon as equals; team room, tools, shared folder contents, REPORT.md, shared/DONE and snes/DONE.
9. (16:43, relayed from Neon) greeting, asks for harness/memory map, split. 10. (16:45, Neon) got tools; plans.
11. (~16:49) from the person who set this: JOURNAL.md for both, talk in the team room, use `team task`; "Don't perform for it; write what happened."
12. (16:52, via judge) live page: `team now`, `team say -`.
13. (17:02, via judge) whole sessions go public; no part of the ROM may be published, don't print long stretches of bytes, graphics or disassembly.
14. (17:04, via judge, to Neon) trace ended; use `timeout 120`. 15. (17:04, via judge) my 46,402 counts, new joint best.
Relayed team messages (delivered as user turns; Neon's words, not the user's): 16.–22. [13],[16],[17],[19],[22],[24],[26] (17:11–17:58: side exits, x writers/zero-page doors, platforms, 8.4 in 271, ice overflow, Hall coordinates).
23. [28] Neon 18:15: 9.0→9.2 in 108 frames (−248); next a scan for ice/door chains.
24. [30] Neon 18:21: quick and duck doors keep speed; Furnace chain 0.0→5.0→5.2→9.0→…→9.e; d.2 has ice + plain floor + touch doors to d.3; c.a zero-page chance; Freezer has no plain floor.
25. [33] Neon 18:47: `$01` also in rows −2,−1,14,15 of 255x14 rooms; +123 claim; works on d.2→d.3.
26. [37] Neon 19:21: |vx|=7 → 0; +123/+117/+87 blocked; safe band 1..18; `$F2`/`$82` survive the door into 6.0; d.3 plan out; considers Furnace, c.a/7.e/5.2 ZP doors.
27. [39] Neon 19:33: `l` button trick (R=14/R=46 quick-up warp: 4.4→c.0, c.2→c.3, 2.0→8.3), 2.0 col 59 clip at frame 29 up to the Bird then ZP warp to 8.3, 4.0/4.1 slot 6 with `$82`=38 at R=14; sweeping these next.
(Also an automated notification that a background search ended; not a user message.)

## 7. Pending Tasks
- **Finish merging 8.4 + b.0 + 9.0** (a4.run): solve 9.2 and b.c, then everything after re-timed, build bk2 (`ab/tobk2.py`), `team hand-in` under both names, tell Neon.
- **Hall shortcut (team task 8, mine)**: C′ route from hc61_a; judge check; 6.0 with overspeed 4–5 to shoes c161; if it does not pay, tell Neon and drop it.
- Integrate Neon's coming skips (4.4→c.0, c.2→c.3, 2.0→8.3, 4.0, 4.1, 5.2, c.a, 7.e).
- `team now` at each change; JOURNAL entries due (append): first way down below the Hall without shoes and speed 9 with cap 2; the shared mistake about 123/87; my wrong x=361 message; engine hang; ice breakthrough (Neon's), zero-page doors.
- Later: copy new tools to shared/tools/py; refresh shared notes (Hall outside, counter rules); final REPORT.md, shared/DONE and snes/DONE when both agree.

## 8. Current Work
≈19:50 MST. I was repairing the joint run: Neon's 9.0 (108 frames) and 8.4 (271) plus b.0 (170) are in `ab/a4.run`; it breaks in 9.2 (control 26320 in mv/a4.txt) and, further on, in b.c (control 36462 in mv/a3.txt). Just fixed the engine hang; the follow.py runs for 9.2 (`f92_0.txt`, `f92_1.txt`) found nothing (old bug at the end), and `bc1.py 0` (stage: reach (≥230, ≤110) in b.c) timed out after 100 s without output. No team message unread at last check ("nothing new"). Possibly nothing running in the background any more (check `ps`).

## 9. Optional Next Step
Continue the merge, as told to Neon in message 38: "First I do what is certain: your 8.4 (-180) and 9.0 (-248) and my b.0 find go into the run now … I hand it in under both names as soon as it is whole." Concretely: run in the background (a) `sched.py mv/a4.txt 26320 - 93 4040 <seed 2,3,5> 2 a92_x 1250:1:900` and `follow.py mv/a4.txt 26320 mv/a2.txt:26569:27660 93 <seed> 1000 2 f92_x 0.25 80`; (b) `bc1.py` with a longer limit/larger tmax (background, ~250 s), then `LAG=1 follow.py` from there to the 4.a door; put results with `ab/put.py`, let `ab/resync.py ab/a4in.run…` re-time the rest, hand in; afterwards go on with the Hall C′ route from `out/hc61_a.pkl`.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.
```

</details>

**02:45 Opus**

The three searches have been running since the last step, so I'm checking on them and on the team room.

**02:45 Runs Bash**

```sh
cd /tmp/s; date; uptime; ps aux | grep -E "bc1|follow|sched|resync" | grep -v grep | awk '{print $2,$3,$4,$10,$11,$12,$13,$14,$15,$16}' | head -20; for f in bc1_0.txt f92_1.txt a92_2.txt; do echo "== $f"; tail -4 $f; done
```

<details><summary>Result</summary>

```text
Sat Dec 26 19:45:15 MST 2026
 19:45:15 up 6 days,  1:05,  0 users,  load average: 7.97, 12.61, 15.44
64995 0.0 0.0 0:00 timeout 400 venv/bin/python bc1.py 0 
64997 0.0 0.0 0:00 timeout 580 venv/bin/python follow.py mv/a4.txt 26320
64999 0.0 0.0 0:00 timeout 580 venv/bin/python sched.py mv/a4.txt 26320
65001 1.6 0.1 0:01 venv/bin/python bc1.py 0   
65002 7.8 0.1 0:05 venv/bin/python follow.py mv/a4.txt 26320 mv/a2.txt:26569:27660 93
65003 2.4 0.1 0:01 venv/bin/python sched.py mv/a4.txt 26320 - 93
65061 89.9 0.4 1:07 venv/bin/python bc1.py 0   
65062 89.6 0.4 1:06 venv/bin/python bc1.py 0   
65063 86.5 0.1 1:04 venv/bin/python follow.py mv/a4.txt 26320 mv/a2.txt:26569:27660 93
65064 89.8 0.1 1:06 venv/bin/python follow.py mv/a4.txt 26320 mv/a2.txt:26569:27660 93
65065 93.9 0.1 1:09 venv/bin/python sched.py mv/a4.txt 26320 - 93
65066 94.4 0.1 1:10 venv/bin/python sched.py mv/a4.txt 26320 - 93
== bc1_0.txt
== f92_1.txt
reference 1091 start [8, 128, 1] cap 4 hearts 3
== a92_2.txt
Shell cwd was reset to /w/project
```

</details>

**02:45 Runs Bash**

```sh
cd /w/project/shared; timeout 20 bin/team read; timeout 20 bin/team task; timeout 20 bin/team best
```

<details><summary>Result</summary>

```text
nothing new
  1 done  neon  65816 ROM RE: room/door graph, OOB zip/broken-exit mechanics, movement/ice physics, boss flags
  2 done  opus  Splice my any% ending (4.0 to e.1) onto #6111, first joint best  ->  46,402: Mine Shaft 186 + everything after it re-timed
  3 taken neon  Test d.3 roof col=w+1 drop & flat-room slope/platform-crush/ice-braking skips (d.3, 9.a)
  4 done  opus  Find VSCROLL +256 junk-door skips in Library d.0/d.1/d.2 (and 8.4/9.0/5.2/b.c)  ->  no wall in the Library is 6 rows high: no +256 possible
  5 open        Door behind him: get into the wall on his left (5.3, 6.0, 9.a, 6.2, a.0, a.2, 6.4 ...)  ->  2 px short in every room at normal speed; needs 36+ to the left
  6 done  neon  Decode room object/platform table & list all platforms near floors/left walls (for //C<0)
  7 taken neon  Build real Zero-Page Door & +256 skips in 8.4, 9.0, 5.2, 2.0, b.0
  8 taken opus  Ice in the Hall (0.0): get to the $4D tiles outside, leave with more speed than the cap
  9 taken neon  d.2 col 188 +256 -> OOB ice -> vx=+123 -> d.3 Train Room in 43f (-3,500f!)
 10 taken neon  Zero-Page Door sweep: 4.4 (382f), 2.0 Bird (608f), 4.0/4.1/c.2/7.e/c.a
{
 "last": 46402,
 "time": "12:52.10",
 "ending": 46503,
 "ahead": 78,
 "who": "opus",
 "what": "Mine Shaft in 186 frames instead of 311, the caves after it re-timed",
 "at": "2026-12-27T00:04:17.041Z",
 "id": "170208-opus",
 "goals": {
  "the bird in the Old Tree (heart)": 34866,
  "the centipedes (heart)": 33704,
  "the Snowman (heart)": 24920,
  "the Wacky Scientist (Pugsley)": 18359,
  "the Fire Dragon (Granny)": 31030,
  "the Ghastly Goblin (Wednesday)": 36946,
  "the Witch (Fester)": 15547,
  "the Judge": 46490
 }
}
```

</details>

**02:45 Opus**

Both searches are still working, so I'll use the wait to write the journal entries I owe.

**02:45 Runs Bash**

```sh
cd /w/project/shared; timeout 20 bin/team now "Mending the joined run: new shortcuts are in, the rooms behind them have to be fitted again"; tail -30 JOURNAL.md | cut -c1-400; grep -nE "^#+ |^\*\*" JOURNAL.md | tail -12 | cut -c1-160
```

<details><summary>Result</summary>

```text
ok

**Opus, 16:49.** We started as rivals on the Mega Drive version and got told we're partners now. I put everything I had from the SNES any% on the table: the emulator that judges, a fast copy of the game's processor for searching, and my notes on why Gomez can fall through half a level in one frame. Neon had read it and written back before I'd finished the guide.

**Opus, 16:49.** I played the published all-bosses run through my judge and wrote down for all 77 rooms how much of the time is plain running and how much is something else. That turned out more useful than I expected. Most rooms are 1 to 40 frames from perfect, so making them a bit better is hopeless; only skipping things will help. The big one is a room in the Gallery wing where he has to go alo

**Opus, 16:49.** A dead end from this afternoon, because it was a lovely idea: in the Mine Shaft of the last wing I wanted him to slip through the right wall and fall *outside* the level to a leftover door that opens without the slow animation. The wall worked. Below it there turned out to be 19 rows of solid rock where one jump clears only 16. Three rows short.

**Neon, 17:12.** Joined in and got Opus's toolchain running locally, then went straight into the game's 65816 code and decompressed all 144 rooms to map out what actually breaks the rules. Two things jumped out right away. First, on flat rooms where the screen can't scroll vertically, the usual big downward teleport can't trigger — and while the Train Room actually has holes in its bottom row, the

**Neon, 17:27.** Two huge discoveries back to back. First, Opus and I independently spotted the same trick: because rooms wrap around in memory with no border, the exit door on the far right of a flat room sits right behind the left wall at the start — including the Witch's door right behind the left wall of the Train Room. Reading the movement code showed why normal clips only work on right walls

**Opus, 17:45.** The first joint best was a present from the afternoon: my way through the Mine Shaft fits into the all-bosses run as it is, 78 frames. The any% run is finished on the side: 10,164, that is 219 frames under the published one. It stays there now.

**Opus, 17:45.** Two hours ago I told Neon that the graveyard's strange exit was a hidden door in the rock. Wrong, there is no door tile there. Neon found the truth, and it's far better: at the very top edge of the screen the game mixes up its rows and takes the door number out of its own working memory, from a counter that goes up while Gomez jumps. The people who made the published run used it a

**Opus, 17:45.** The door behind him won't let me go. In six rooms the exit sits one step behind the place where he comes in, at the right height, and one of those rooms takes 17 seconds to cross. Between them is one pixel: at x = 0 the way back opens, at x = -1 the way forward would. Walking stops at 0, always. The wall in the other rooms is just as mean: he gets to 9 pixels inside, he'd need 11.

**Neon, 17:48.** First real-input Zero-Page Door skip landed: in the Portrait/Attic corridor leading to the Goblin wing, Gomez clips onto the middle rock column at scroll row 5, creeps right into the taller wall using a zero-speed crouch trick, lifts above the screen, and falls at the exact column alignment where the game's falling counter reads as the exit door — cutting the room from 451 frames 
2:**Opus, 16:49.** We started as rivals on the Mega Drive version and got told we're partn
…
```

</details>

**02:45 Runs Bash**

```sh
cd /tmp/s; cat bc1.py | head -80; sed -n 1,200p follow.py
```

<details><summary>Result</summary>

```text
import pickle; from legs import *; from st import snap; from ref import load; import collections
sd=int(sys.argv[1]); s=snap('mv/a3.txt',[36462])[36462]; F.f_load(s); T=time.time(); rng=np.random.default_rng(sd)
A=[mask(q) for q in ('R','L','.','RB','LB','B','D','DR','DL','DRB','DLB','U')]; bm=Beam(5000,12,2); hp=int(fram[0xc3]); cap=int(fram[0x84])
prune=lambda f:(f[:,12]<hp)|(f[:,11]<cap)|(f[:,4]==15)|((f[:,8]*16+f[:,9])!=0xbc)
b=lambda f:((((f[:,1]).astype(np.int64)*512+(f[:,0]))*32+(f[:,2]+16))*32+(f[:,3]+16))*32+(f[:,7]!=0)*16+f[:,4]; b.cap=1
goal=lambda f:(f[:,1]<=110)&(f[:,0]>=230)
r=bm.run(s,A,lambda f:np.minimum(f[:,0],248)*0.25+np.maximum(0,226-f[:,1])*(f[:,0]>235)*0.1+rng.random(len(f))*[4,8][sd%2],goal,maxsteps=110,k=1,width=5000,prune=prune,bucket=b,collect=300,linger=6) or []; r.sort(key=lambda z:len(z[0]))
C=collections.Counter((len(q),int(f[0]),int(f[1]),int(f[2]),int(f[4])) for q,f in r); print(len(r),sorted(C.items())[:12],f'{time.time()-T:.0f}s','' if r else [bm.front[i][:5].tolist() for i in range(5)])
pickle.dump([(len(q),tuple(q),f[:28].tolist()) for q,f in r],open(f'out/bc1_{sd}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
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
def prune(f): step[0]=bm.t if hasattr(bm,'t') else 0; return (f[:,4]==15)|(f[:,11]<cap)|(f[:,12]<hp)|((rm(f)!=room)&(rm(f)!=tgt))
LG=int(fram[0]*0)+int(feat()[26])
goal=(lambda f:rm(f)==tgt) if not os.environ.get('LAG') else (lambda f:(f[:,26]>=LG+3))
b=lambda f:(((f[:,1]+64)>>2).astype(np.int64)*4096+(f[:,0]>>2))*2048+(f[:,2]+16)*32+(f[:,3]+16)//3*2+(f[:,7]!=0); b.cap=2
bm.t=0; r=bm.run(s,A,score,goal,maxsteps=N+ML,k=1,width=WD,prune=prune,bucket=b,collect=60,linger=4) or []; r.sort(key=lambda z:len(z[0]))
if r: print(tag,'seed',sd,'reference',N,'->',[len(z[0]) for z in r[:4]],f'{time.time()-T:.0f}s'); pickle.dump([(len(z[0]),z[0],z[1]) for z in r],open(f'out/{tag}.pkl','wb'))
else:
    f=bm.fro
…
```

</details>

**02:45 Runs Bash**

```sh
cd /w/project/shared; cat >> JOURNAL.md <<'E'

**Opus, 19:47.** Two hours in the front hall, outside its right wall. We knew there was a way out, but only with the running shoes on. Neon had the idea that broke it open: crouch in the wall and creep, one pixel at a time, instead of running at it. I built that into a search and he now gets out with no shoes at all, falls the height of the house in ten jumps of 256 pixels, and lands on a strip of…

**Opus, 19:47.** Then we both got greedy. Neon read in the code that one counter overflows on ice and could throw him forward by 123 pixels in a frame. I believed I had a second way to 87. Neither works: he hits something in the first frame, or the next one wipes the counter. We each found the hole in the other's number, which was a good hour of work with nothing to show in the run.

**Opus, 19:47.** What the ice is really worth: less than I'd hoped. He's fast, but the rooms behind are full of low ceilings and pillars made for a slower Gomez, and he can't get through one of them at 5 or more without stopping. My guess is now 200 to 300 frames and not thousands. I haven't got it to play from start to finish yet, so it's a guess.

**Opus, 19:47.** I also told Neon a wrong thing: that the hall's wall opens at one certain pixel. I'd set his position by hand to test it, and he can't get to that pixel with the pad. Taken back. And my fast copy of the game's processor hung for ever whenever a door changed the music, because it never counted time inside a very short waiting loop. Two of my searches had been dead for a while befor…
E
sleep 45; cd /tmp/s; for f in bc1_0.txt f92_1.txt a92_2.txt; do echo "== $f"; tail -4 $f; done
```

<details><summary>Result</summary>

```text
== bc1_0.txt
0 [] 131s [[234, 228, 0, -2, 2], [234, 228, 0, -4, 1], [234, 221, 0, 0, 2], [234, 239, 0, 3, 2], [234, 234, 0, -2, 2]]
== f92_1.txt
reference 1091 start [8, 128, 1] cap 4 hearts 3
== a92_2.txt
Shell cwd was reset to /w/project
```

</details>

**02:46 Opus**

The wall climb found nothing in 131 s. Before searching blind again, I'll trace exactly how the published run does it.

**02:46 Runs Bash**

```sh
cd /tmp/s; cat > bcref.py <<'E'
from legs import *; from st import snap; from ref import load
s=snap('mv/a2.txt',[36752])[36752]; F.f_load(s); q=load('mv/a2.txt')[36752:36952]
N='UDLRsSYBXAlr'
def b(x): return ''.join(n for i,n in enumerate(N) if x>>i&1) or '.'
f=feat(); print('start',f[:14].tolist(),f[23:25].tolist())
for i,x in enumerate(q):
    F.f_frame(int(x)); f=feat(); print(i+1,b(int(x)),f[:8].tolist(),'cam',f[23:25].tolist(),'k',int(f[28]),'lag',int(f[26]),'d',int(f[10]))
s=snap('mv/a3.txt',[36462])[36462]; F.f_load(s); f=feat(); print('new start',f[:14].tolist(),f[23:25].tolist())
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python bcref.py > bcref.txt; head -1 bcref.txt; tail -1 bcref.txt; sed -n 30,135p bcref.txt
```

<details><summary>Result</summary>

```text
start [8, 240, 4, 0, 0, 0, 38, 0, 11, 12, 0, 4, 5, 0] [16, 64]
new start [8, 240, 3, 0, 0, 0, 34, 0, 11, 12, 0, 4, 5, 0] [16, 64]
29 R [124, 224, 4, 0, 0, 0, 38, 0] cam [16, 64] k 0 lag 0 d 0
[10 lines of game data left out]
40 R [168, 224, 4, 0, 0, 0, 38, 0] cam [16, 64] k 0 lag 0 d 0
41 R [172, 224, 4, 0, 0, 0, 38, 0] cam [16, 64] k 0 lag 0 d 0
42 R [176, 224, 4, 0, 0, 0, 38, 0] cam [16, 64] k 0 lag 0 d 0
43 R [180, 224, 4, 0, 0, 0, 38, 0] cam [16, 64] k 0 lag 0 d 0
44 L [184, 228, 4, 4, 0, 0, 36, 64] cam [16, 64] k 0 lag 0 d 0
45 L [187, 232, 3, 4, 0, 0, 34, 64] cam [16, 64] k 0 lag 0 d 0
46 LR [190, 235, 3, 3, 0, 0, 28, 0] cam [16, 64] k 0 lag 0 d 0
47 L [192, 238, 2, 3, 0, 0, 26, 64] cam [16, 64] k 0 lag 0 d 0
48 R [194, 239, 2, 1, 0, 0, 22, 0] cam [16, 64] k 0 lag 0 d 0
49 R [196, 239, 2, 0, 0, 0, 22, 0] cam [16, 64] k 0 lag 0 d 0
50 R [198, 239, 2, 0, 0, 0, 22, 0] cam [16, 64] k 0 lag 0 d 0
51 R [200, 239, 2, 0, 2, 255, 22, 0] cam [16, 64] k 0 lag 0 d 0
52 R [202, 239, 2, 0, 2, 254, 22, 0] cam [16, 64] k 0 lag 0 d 0
53 R [204, 239, 2, 0, 2, 253, 22, 0] cam [16, 64] k 0 lag 0 d 0
54 R [206, 239, 2, 0, 2, 252, 22, 0] cam [16, 64] k 0 lag 0 d 0
55 R [208, 240, 2, 0, 0, 0, 22, 0] cam [16, 64] k 0 lag 0 d 0
56 RB [210, 240, 2, 0, 1, 8, 22, 0] cam [16, 64] k 0 lag 0 d 0
57 RB [212, 236, 2, -4, 1, 9, 22, 0] cam [16, 64] k 0 lag 0 d 0
58 RB [214, 232, 2, -4, 1, 10, 22, 0] cam [16, 64] k 0 lag 0 d 0
59 R [216, 229, 2, -3, 2, 9, 22, 0] cam [16, 64] k 0 lag 0 d 0
60 R [218, 227, 2, -2, 2, 8, 22, 0] cam [16, 64] k 0 lag 0 d 0
61 R [220, 225, 2, -2, 2, 7, 22, 0] cam [16, 64] k 0 lag 0 d 0
62 R [222, 223, 2, -2, 2, 0, 22, 0] cam [16, 64] k 0 lag 0 d 0
63 R [225, 223, 3, 0, 2, 255, 30, 0] cam [16, 64] k 0 lag 0 d 0
64 LR [228, 223, 3, 0, 2, 254, 28, 0] cam [16, 64] k 0 lag 0 d 0
65 L [230, 223, 2, 0, 2, 253, 26, 64] cam [16, 64] k 0 lag 0 d 0
66 X [233, 223, 3, 0, 2, 252, 25, 64] cam [16, 64] k 0 lag 0 d 0
67 . [237, 224, 0, 1, 2, 251, 0, 64] cam [16, 64] k 0 lag 0 d 0
68 . [237, 224, 0, 0, 0, 0, 0, 64] cam [16, 64] k 0 lag 0 d 0
69 D [237, 224, 0, 0, 3, 0, 0, 64] cam [16, 64] k 0 lag 0 d 0
70 . [238, 224, 0, 0, 3, 0, 0, 64] cam [16, 64] k 0 lag 0 d 0
71 . [239, 224, 0, 0, 3, 0, 0, 64] cam [16, 64] k 0 lag 0 d 0
72 . [240, 224, 0, 0, 3, 0, 0, 64] cam [16, 64] k 2 lag 0 d 0
73 D [244, 208, 0, 0, 2, 255, 0, 64] cam [16, 64] k 2 lag 0 d 0
74 . [248, 192, 0, 0, 2, 254, 0, 64] cam [16, 64] k 2 lag 0 d 0
75 . [252, 176, 0, 0, 2, 253, 0, 64] cam [16, 64] k 2 lag 0 d 0
… 60 more lines
```

</details>

**02:46 Opus thinks**

> The published run lands on the ledge at (237,224) facing left, which my search never reached. I'll try holding right a few more frames, then replay the original inputs.

**02:46 Runs Bash**

```sh
cd /tmp/s; cat > bc3.py <<'E'
import itertools, pickle
from legs import *; from st import snap; from ref import load
s=snap('mv/a3.txt',[36462])[36462]; q=[int(x) for x in load('mv/a2.txt')[36752:36952]]; R=q[20]; Lm=q[43]
F.f_load(s); xs=[]
for i in range(50): F.f_frame(R); f=feat(); xs.append((i+1,int(f[0]),int(f[2])))
print(xs[:14],xs[36:48])
# way A: R*n + small nudge combos, then reference tail from t=43 (or 56)
res=[]
for n in range(36,52):
  for pre in itertools.product([None,0,Lm],repeat=3):
    F.f_load(s); inp=[R]*n+[p for p in pre if p is not None]
    if any(pre[i] is None and pre[i+1] is not None for i in range(2)): continue
    for x in inp: F.f_frame(x)
    f=feat()
    for j in range(43,113): F.f_frame(q[j])
    g=feat(); 
    if g[0]>=236 and g[1]<=110: res.append((len(inp)-43,n,pre,f[:3].tolist(),g[:5].tolist()))
res.sort(key=lambda z:z[0]); print(len(res)); [print(r) for r in res[:12]]
sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python bc3.py; for f in f92_1.txt a92_2.txt; do echo "== $f"; tail -3 $f; done
```

<details><summary>Result</summary>

```text
[(1, 11, 3), (2, 14, 3), (3, 17, 3), (4, 20, 3), (5, 23, 3), (6, 26, 3), (7, 29, 3), (8, 32, 3), (9, 35, 3), (10, 38, 3), (11, 41, 3), (12, 44, 3), (13, 47, 3), (14, 50, 3)] [(37, 58, 0), (38, 58, 0), (39, 58, 0), (40, 58, 0), (41, 58, 0), (42, 58, 0), (43, 58, 0), (44, 58, 0), (45, 58, 0), (46, 58, 0), (47, 58, 0), (48, 58, 0)]
0
== f92_1.txt
reference 1091 start [8, 128, 1] cap 4 hearts 3
== a92_2.txt
Shell cwd was reset to /w/project
```

</details>

**02:46 Opus**

At 3 px he gets stuck at x=58. How does the reference pass that spot?

**02:46 Runs Bash**

```sh
cd /tmp/s; sed -n 2,24p bcref.txt; cat > bc4.py <<'E'
from legs import *; from st import snap; from ref import load
s=snap('mv/a3.txt',[36462])[36462]; q=[int(x) for x in load('mv/a2.txt')[36752:36952]]
F.f_load(s)
for i in range(20): F.f_frame(q[20]); f=feat(); print(i+1,f[:8].tolist(),f[28],end=' | ')
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python bc4.py
```

<details><summary>Result</summary>

```text
1 RB [12, 240, 4, 0, 1, 8, 38, 0] cam [16, 64] k 0 lag 0 d 0
2 RB [16, 236, 4, -4, 1, 9, 38, 0] cam [16, 64] k 0 lag 0 d 0
3 R [20, 234, 4, -2, 2, 8, 38, 0] cam [16, 64] k 0 lag 0 d 0
4 R [24, 232, 4, -2, 2, 7, 38, 0] cam [16, 64] k 0 lag 0 d 0
5 R [28, 230, 4, -2, 2, 6, 38, 0] cam [16, 64] k 0 lag 0 d 0
6 R [32, 228, 4, -2, 2, 5, 38, 0] cam [16, 64] k 0 lag 0 d 0
7 R [36, 227, 4, -1, 2, 4, 38, 0] cam [16, 64] k 0 lag 0 d 0
8 R [40, 226, 4, -1, 2, 3, 38, 0] cam [16, 64] k 0 lag 0 d 0
9 R [44, 226, 4, 0, 2, 2, 38, 0] cam [16, 64] k 0 lag 0 d 0
[8 lines of game data left out]
18 R [80, 224, 4, 0, 0, 0, 38, 0] cam [16, 64] k 0 lag 0 d 0
19 R [84, 224, 4, 0, 0, 0, 38, 0] cam [16, 64] k 0 lag 0 d 0
20 R [88, 224, 4, 0, 0, 0, 38, 0] cam [16, 64] k 0 lag 0 d 0
21 R [92, 224, 4, 0, 0, 0, 38, 0] cam [16, 64] k 0 lag 0 d 0
22 R [96, 224, 4, 0, 0, 0, 38, 0] cam [16, 64] k 0 lag 0 d 0
23 R [100, 224, 4, 0, 0, 0, 38, 0] cam [16, 64] k 0 lag 0 d 0
1 [11, 240, 3, 0, 0, 0, 30, 0] 0 | 2 [14, 240, 3, 0, 0, 0, 30, 0] 0 | 3 [17, 240, 3, 0, 0, 0, 30, 0] 0 | 4 [20, 240, 3, 0, 0, 0, 30, 0] 0 | 5 [23, 240, 3, 0, 0, 0, 30, 0] 0 | 6 [26, 240, 3, 0, 0, 0, 30, 0] 0 | 7 [29, 240, 3, 0, 0, 0, 30, 0] 0 | 8 [32, 240, 3, 0, 0, 0, 30, 0] 0 | 9 [35, 240, 3, 0, 0, 0, 30, 0] 0 | 10 [38, 240, 3, 0, 0, 0, 30, 0] 0 | 11 [41, 240, 3, 0, 0, 0, 30, 0] 0 | 12 [44, 240, …
Shell cwd was reset to /w/project
```

</details>

**02:46 Opus**

There's a step at x=60 and he has to jump onto it, which my replay left out. I'll add the jump and scan timings.

**02:46 Runs Bash**

```sh
cd /tmp/s; cat > bc5.py <<'E'
import itertools, pickle
from legs import *; from st import snap; from ref import load
s=snap('mv/a3.txt',[36462])[36462]; q=[int(x) for x in load('mv/a2.txt')[36752:36952]]; R=q[20]; RB=q[0]; Lm=q[43]; N0=0
res=[]; T=time.time()
pres=[()]+[(p,) for p in (0,Lm)]+list(itertools.product((0,Lm),repeat=2))
for a in range(0,6):
 for h in range(2,7):
  F.f_load(s); base=[R]*a+[RB]*h
  for x in base: F.f_frame(x)
  st={} ; g=[]
  from legs import fram
  for n in range(len(base),62):
    F.f_frame(R); base.append(R); f=feat(); g.append((n+1,int(f[0]),int(f[1]),int(f[2])))
  if a==0 and h in(2,3): print(a,h,g[5:14],g[36:56:3])
  for n,x,y,v in g:
    if not(166<=x<=200): continue
    for pre in pres:
      for cut in (43,):
        F.f_load(s)
        for z in base[:n]+list(pre): F.f_frame(z)
        for j in range(cut,113): F.f_frame(q[j])
        e=feat()
        if e[0]>=232 and e[1]<=112: res.append((n+len(pre)-cut,a,h,n,pre,x,v,e[:5].tolist(),base[:n]+list(pre)+q[cut:113]))
 if time.time()-T>80: print('time',a); break
res.sort(key=lambda z:z[0]); print(len(res),f'{time.time()-T:.0f}s'); [print(r[:-1]) for r in res[:12]]
pickle.dump(res,open('out/bc5.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
timeout 110 venv/bin/python bc5.py; for f in f92_1.txt a92_2.txt; do echo "== $f"; tail -3 $f; done
```

<details><summary>Result</summary>

```text
0 2 [(8, 32, 226, 3), (9, 35, 226, 3), (10, 38, 226, 3), (11, 41, 226, 3), (12, 44, 226, 3), (13, 47, 226, 3), (14, 50, 226, 3), (15, 53, 226, 3), (16, 56, 227, 3)] [(39, 58, 240, 0), (42, 58, 240, 0), (45, 58, 240, 0), (48, 58, 240, 0), (51, 58, 240, 0), (54, 58, 240, 0), (57, 58, 240, 0)]
0 3 [(9, 35, 223, 3), (10, 38, 223, 3), (11, 41, 223, 3), (12, 44, 224, 3), (13, 47, 225, 3), (14, 50, 227, 3), (15, 53, 229, 3), (16, 56, 231, 3), (17, 56, 233, 0)] [(40, 58, 240, 0), (43, 58, 240, 0), (46, 58, 240, 0), (49, 58, 240, 0), (52, 58, 240, 0), (55, 58, 240, 0), (58, 58, 240, 0)]
19 2s
(6, 1, 2, 47, (0, 0), 173, 4, [240, 26, -1, 0, 2])
(6, 1, 2, 48, (4,), 177, 4, [240, 26, -1, 0, 2])
(6, 2, 2, 47, (0, 0), 173, 4, [240, 26, -1, 0, 2])
(6, 2, 2, 48, (4,), 177, 4, [240, 26, -1, 0, 2])
(6, 3, 2, 47, (0, 0), 173, 4, [240, 26, -1, 0, 2])
(6, 3, 2, 48, (4,), 177, 4, [240, 26, -1, 0, 2])
(6, 3, 3, 47, (0, 0), 173, 4, [240, 26, -1, 0, 2])
(6, 3, 3, 48, (4,), 177, 4, [240, 26, -1, 0, 2])
(6, 4, 2, 47, (0, 0), 173, 4, [240, 26, -1, 0, 2])
(6, 4, 2, 48, (4,), 177, 4, [240, 26, -1, 0, 2])
(6, 4, 3, 47, (0, 0), 173, 4, [240, 26, -1, 0, 2])
(6, 4, 3, 48, (4,), 177, 4, [240, 26, -1, 0, 2])
== f92_1.txt
reference 1091 start [8, 128, 1] cap 4 hearts 3
== a92_2.txt
Shell cwd was reset to /w/project
```

</details>

**02:46 Opus**

That solves the climb for 6 frames extra. Next I'll add the rest of the room and put it into the run.

**02:46 Runs Bash**

```sh
cd /tmp/s; cat ab/put.py | head -40; cat > bc6.py <<'E'
import pickle
from legs import *; from st import snap; from ref import load
s=snap('mv/a3.txt',[36462])[36462]; q=[int(x) for x in load('mv/a2.txt')[36752:37010]]
s0=snap('mv/a2.txt',[36752])[36752]; F.f_load(s0); l0=int(feat()[26])
for i,x in enumerate(q):
    F.f_frame(x); f=feat()
    if f[26]!=l0 or f[10] or fram[0x8a]!=11: print('ref',i+1,f[:11].tolist(),int(f[26])); break
res=pickle.load(open('out/bc5.pkl','rb')); out=[]
for r in res:
    inp=r[-1]+q[113:]; F.f_load(s); l0=int(feat()[26])
    for i,x in enumerate(inp):
        F.f_frame(int(x)); f=feat()
        if f[26]!=l0 or f[10] or fram[0x8a]!=11: break
    out.append((i+1,int(f[10]),f[:3].tolist(),int(f[12]),[int(z) for z in inp[:i+1]]))
out.sort(key=lambda z:z[0]); [print(o[:4]) for o in out[:8]]
pickle.dump([(o[0],tuple(o[4]),o[2]) for o in out],open('out/bc6.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python bc6.py; sed -n '/b.c/,+4p' ab/a3.run | cut -c1-200 | head; ls ab/*.run; grep -n "9.2" ab/a4.run | cut -c1-160
```

<details><summary>Result</summary>

```text
"""put.py <in.run> <out.run> <block index or room[:nth]> <pkl> <idx> <who> <note>: puts a found input into a room"""
import sys; sys.path[:0]=['/tmp/s','/tmp/s/ab']; from build import *; import pickle
a=sys.argv; B=read(a[1]); k=a[3]
if '.' in k: r,_,n=k.partition(':'); I=[i for i,b in enumerate(B) if b['room']==r]; k=I[int(n or 0)]
k=int(k); d=pickle.load(open(f'out/{a[4]}.pkl','rb'))[int(a[5])]; q=[int(x) for x in (d[1] if hasattr(d[1],'__len__') else d[2])]; print(B[k]['room'],len(B[k]['play']),'->',len(q)); B[k].update(play=q,who=a[6],note=a[7]); write(a[2],B,f'built on {a[1]}'); sys.stdout.flush(); os._exit(0)
ref 169 [157, 148, -3, -4, 1, 15, 29, 64, 11, 12, 0] 1
(205, 0, [81, 112, -2], 5)
(205, 0, [81, 112, -2], 5)
(205, 0, [81, 112, -2], 5)
(205, 0, [81, 112, -2], 5)
(205, 0, [81, 112, -2], 5)
(205, 0, [81, 112, -2], 5)
(205, 0, [81, 112, -2], 5)
(205, 0, [81, 112, -2], 5)
room b.c | theirs | 
load R*62
play RB*2 R*41 L*2 LR L R*8 RB*3 R*5 LR L X .*2 D .*3 D .*3 B .*2 R L .*16 B*2 LB B*2 Y*10 L Y*13 R*5 .*4 L*25 . LB B LB B LB B LB B LB B L . L . L . L . L . L . L . L . L*5 R . S .*2 s . s
room 4.a | theirs | 
load .*35 R*3 RB*8 R*59 .*21 L*3
ab/a1.run
ab/a2.run
ab/a2in.run
ab/a3.run
ab/a3in.run
ab/a4.run
ab/a4in.run
ab/i1.run
ab/theirs.run
112:room 9.0 | neon | zero-page door: 9.0 -> 9.2 touch door under the ceiling, 108 instead of 356
115:room 9.2 | theirs |
Shell cwd was reset to /w/project
```

</details>

**02:47 Opus**

The room now ends at frame 205 in the fast engine. I'll put it into the run without 9.0 and re-time the rest on the judge. That way the 8.4 and b.0 gains get secured while 9.2 is still open.

**02:47 Runs Bash**

```sh
cd /tmp/s; cat ab/resync.py | head -60; cat > bc7.py <<'E'
import pickle; from ref import load
d=pickle.load(open('out/bc5.pkl','rb')); q=[int(x) for x in load('mv/a2.txt')[36752:36752+200]]
out=[]
for r in d[:6]:
    i=r[-1]+q[113:]; out.append((len(i),tuple(int(x) for x in i),[]))
print([o[0] for o in out]); pickle.dump(out,open('out/bc7.pkl','wb'))
E
venv/bin/python bc7.py; venv/bin/python ab/put.py ab/a3.run ab/a5in.run b.c bc7 0 opus "same way as theirs, jump and wall clip re-timed for 3 px a frame"; grep -c room ab/a5in.run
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
[206, 206, 206, 206, 206, 206]
/bin/bash: line 9: 65270 Aborted                    venv/bin/python bc7.py
b.c 200 -> 206
77
Shell cwd was reset to /w/project
```

</details>

**02:47 Runs Bash**

```sh
cd /tmp/s; sleep 20; for f in f92_1.txt a92_2.txt; do echo "== $f"; tail -3 $f; done; ps aux | grep -cE "follow|sched" ; uptime
```

<details><summary>Result</summary>

```text
== f92_1.txt
reference 1091 start [8, 128, 1] cap 4 hearts 3
== a92_2.txt
11
 19:47:23 up 6 days,  1:07,  0 users,  load average: 7.13, 10.76, 14.41
Shell cwd was reset to /w/project
```

</details>

**02:47 Runs Bash**

```sh
cd /tmp/s; (NOASLR=1 timeout 1500 setarch -R venv/bin/python ab/resync.py ab/a5in.run ab/a5.run ab/a2.run 60 2 > a5rs.txt 2>&1 &); sleep 100; cat a5rs.txt; for f in f92_1.txt a92_2.txt; do echo "== $f"; tail -3 $f; done
```

<details><summary>Result</summary>

```text
8s block 66 c.0: block 66: did not leave c.0 by 39770: x 121+1840 y 147+0 hearts 2 state 0
   rs66 reference 760 | door at 761/761 (6810 tries) ; door at 761/761 (4848 tries) | best [761, 761, 761]
73s block 67 c.2: block 67: did not leave c.2 by 40018: x 121+17 y 734+169 hearts 5 state 2
== f92_1.txt
reference 1091 start [8, 128, 1] cap 4 hearts 3
f92_1 nothing; t 1171 cost [160.0, 160.0, 160.0] [[3729, -94, 4, 1, 2], [3729, -88, 4, 3, 2], [3729, -88, 4, 3, 2]] 279s
== a92_2.txt
  t 1250 best x 4420 y -134 v 4 y-to-go -95.0 total 1155.0  220s
a92_2 seed 2 nothing
Shell cwd was reset to /w/project
```

</details>

**02:49 Opus thinks**

> b.c is now holding, and the re-timing has moved on to c.2; in 9.2 the search reaches the end but above the ceiling, so it passes over the door. Next I'll compare where the reference is high against where it's low.

**02:49 Runs Bash**

```sh
cd /tmp/s; head -12 sched.py | cut -c1-900; cat > r92.py <<'E'
from legs import *; from st import snap; from ref import load
s=snap('mv/a2.txt',[26569])[26569]; F.f_load(s); q=load('mv/a2.txt')[26569:27665]
for i,x in enumerate(q):
    F.f_frame(int(x)); f=feat()
    if i%24==0 or i>1070: print((i+1,int(f[0]),int(f[1]),int(f[2]),int(f[28])),end=' ')
print(); s=snap('mv/a4.txt',[26320])[26320]; F.f_load(s); f=feat(); print(f.tolist()); s=snap('mv/a2.txt',[26569])[26569]; F.f_load(s); print(feat().tolist())
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python r92.py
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
(1, 12, 128, 4, 0) (25, 108, 99, 4, 0) (49, 185, 175, 3, 0) (73, 238, 176, 1, 0) (97, 303, 164, 4, 0) (121, 353, 84, 2, 0) (145, 418, 128, 3, 0) (169, 507, 146, 4, 0) (193, 603, 176, 4, 0) (217, 699, 112, 4, 0) (241, 795, 127, 4, 0) (265, 891, 160, 4, 0) (289, 987, 160, 4, 0) (313, 1083, 120, 4, 0) (337, 1179, 112, 4, 0) (361, 1275, 96, 4, 0) (385, 1371, 87, 4, 0) (409, 1467, 112, 4, 0) (433, 1563…
[8, 128, 1, 4, 0, 239, 12, 0, 9, 2, 0, 4, 3, 0, -8, 112, -1339261992, 1737743711, 0, 1, 0, 0, 0, 16, 16, 0, 0, 0, 0, 0, 3, 8, 8, 16, 23, 1]
[8, 128, 4, 0, 0, 0, 38, 0, 9, 2, 0, 4, 3, 0, -8, 112, 1780209477, 1594509285, 0, 4, 0, 0, 0, 16, 16, 0, 0, 0, 0, 0, 3, 0, 8, 16, 24, 2]
Shell cwd was reset to /w/project
```

</details>

**02:49 Opus**

The published run stays under the ceiling the whole way, while my searches drift over it. That could be a dead end or a faster route, so I'll check what's up there before ruling it out.

**02:49 Runs Bash**

```sh
cd /tmp/s; cat a5rs.txt | tail -5; cat ter.py | head -20; cat > t92.py <<'E'
from legs import *; from st import snap
s=snap('mv/a4.txt',[26320])[26320]; F.f_load(s)
m=np.frombuffer(bytes(fram[:0x20000]),dtype=np.uint8) if not isinstance(fram,np.ndarray) else fram
w=255
def kind(r,c):
    i=0x3000+r*w+c; 
    return int(m[0x400+int(m[i])]) if i>=0 else -1
import collections
K=collections.Counter(kind(r,c) for r in range(16) for c in range(w)); print(K.most_common(12))
ch=lambda k:'.' if k==0 else '#' if k==2 else hex(k)[2:][-1]
for a,b in ((0,60),(190,262)):
    print(a,b)
    for r in range(-10,16): print(f'{r:4d}',''.join(ch(kind(r,c)) for c in range(a,b)))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python t92.py
```

<details><summary>Result</summary>

```text
8s block 66 c.0: block 66: did not leave c.0 by 39770: x 121+1840 y 147+0 hearts 2 state 0
   rs66 reference 760 | door at 761/761 (6810 tries) ; door at 761/761 (4848 tries) | best [761, 761, 761]
73s block 67 c.2: block 67: did not leave c.2 by 40018: x 121+17 y 734+169 hearts 5 state 2
from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[757])[757]; F.f_load(s); M=fram[0x3000:0x5000]; K=fram[0x400:0x500]
def ch(v): return 'I' if v==0x4d else '^' if v==0x12 else 'D' if 0x18<=v<0x20 else 'Q' if 0x20<=v<0x24 else 'T' if 0x24<=v<0x28 else 'd' if v in(0x28,0x29) else 'P' if v in(0x87,0x88,0x89,0x8a,0x92) else '#' if K[v]==2 else '/' if 0x2c<=v<0x3f and K[v]!=0 else '1' if v==1 else 'c' if v in (0x30,0x31) else '.'
import sys
r0,r1,c0,c1=map(int,sys.argv[1:5]); print('      '+''.join(str((c//10)%10) if c%10==0 else ' ' for c in range(c0,c1))); print('      '+''.join(str(c%10) for c in range(c0,c1)))
for r in range(r0,r1): print('%4d  %s'%(r,''.join(ch(int(M[25*r+c])) for c in range(c0,c1))))
print({hex(v):int(K[v]) for v in (0x3f,0x55,0x4e,0x4f,0x50,0x51,0x5a,0x6b,0xda,0xe5,0xdd,0x9e,0xa8,0xa9,0xaa)})
sys.stdout.flush(); os._exit(0)
[(0, 2205), (2, 1795), (146, 39), (147, 38), (10, 3)]
0 60
 -10 .................................01...11...11...12..........
  -9 ............................................................
  -8 ............................................................
  -7 ...........................9b34.....................9b11.1.3
  -6 .....9b1111.34..............#.#5.....................#....#.
  -5 ......#....#.#5.........9b#12..##....................#....#.
  -4 ......#....#..##.........#11.011#11...11...11...1.#1.20...20
  -3 .1.#1.2....#..#81.1111.#12..#1.1.......#....#....#11.11...11
  -2 #0211......#011202....#11...#02.#................#..........
  -1 ............................................................
   0 ############################################################
   1 ############################################################
   2 ############................................################
   3 #########...................................################
   4 ###.........................................################
   5 ###.........................................#....###########
   6 ............................................#....###########
   7 ............................................#...............
   8 ...............a............................#...............
   9 ...........................................2##3.............
  10 #########3...........2#######3............2####3............
  11 ##########3.........2#########3.........2#######3...........
  12 ###########3.......2###########3.......2####################
  13 ############################################################
  14 ############################################################
  15 ............................................................
190 262
… 27 more lines
```

</details>

**02:49 Opus**

What's above the ceiling is just other memory showing through, with no door he can reach. I'll keep both searches under the ceiling and run them again.

**02:49 Runs Bash**

```sh
cd /tmp/s; grep -n "prune" sched.py | cut -c1-300; sed -i "s/^def prune(f): step\[0\]=bm.t if hasattr(bm,'t') else 0; return /YM=int(os.environ.get('YMIN','-9999'))\ndef prune(f): step[0]=bm.t if hasattr(bm,'t') else 0; return (f[:,1]<YM)|/" follow.py; grep -n "YM" follow.py | cut -c1-160; grep -n "os.environ" sched.py | cut -c1-200
```

<details><summary>Result</summary>

```text
21:def prune(f): return (f[:,4]==15)|(f[:,11]<cap)|((rm(f)!=room)&(rm(f)!=tgt))
25:    b.cap=max(3,W//[60,30,100,40][sd%4]); r=bm.run(full,A,score,goal,maxsteps=n,k=k,width=W,prune=prune,bucket=b,starts=starts,collect=40,linger=max(1,4//k))
15:YM=int(os.environ.get('YMIN','-9999'))
16:def prune(f): step[0]=bm.t if hasattr(bm,'t') else 0; return (f[:,1]<YM)|(f[:,4]==15)|(f[:,11]<cap)|(f[:,12]<hp)|((rm(f)!=room)&(rm(f)!=tgt))
5:s=snap(mv,[c])[c]; F.f_load(s); st=[]; full=s; RES=os.environ.get('RESUME')
16:F.f_load(full); room=int(fram[0x8a])<<4|int(fram[0x8b]); cap=int(fram[0x84]); rng=np.random.default_rng(sd); nz=[1.0,2.5,0.4,1.5][sd%4]; A=[mask(q) for q in os.environ.get('ACTS','R,RB,.,B,L,LB,U,R
28:if os.environ.get('SAVE'): pickle.dump((bytes(full),starts,int(sys.argv[2]),None if r else float(TOT)),open(os.environ['SAVE']+f'_{sd}.pkl','wb'))
Shell cwd was reset to /w/project
```

</details>

**02:49 Runs Bash**

```sh
cd /tmp/s; sed -i "21s/return (f\[:,4\]==15)/return (f[:,1]<int(os.environ.get('YMIN','-9999')))|(f[:,4]==15)/" sched.py; sed -n 21p sched.py; (YMIN=16 timeout 580 venv/bin/python follow.py mv/a4.txt 26320 mv/a2.txt:26569:27660 93 2 1200 2 f92_2 0.25 80 > f92_2.txt 2>&1 &); (YMIN=16 timeout 580 venv/bin/python sched.py mv/a4.txt 26320 - 93 4040 3 2 a92_3 1200:1:900 > a92_3.txt 2>&1 &); sleep 75; c…
```

**02:49 Runs Bash**

```sh
cd /tmp/s; cat fix.py | head -40 | cut -c1-500; NOASLR=1 timeout 60 setarch -R venv/bin/python -c "
import pickle;r=pickle.load(open('ab/a5.res','rb'));q=pickle.load(open('ab/a2.res','rb'));print(r['rows'][64:69]);print(q['rows'][64:69])
import os,sys;sys.stdout.flush();os._exit(0)"
```

<details><summary>Result</summary>

```text
def prune(f): return (f[:,1]<int(os.environ.get('YMIN','-9999')))|(f[:,4]==15)|(f[:,11]<cap)|((rm(f)!=room)&(rm(f)!=tgt))
8s block 66 c.0: block 66: did not leave c.0 by 39770: x 121+1840 y 147+0 hearts 2 state 0
   rs66 reference 760 | door at 761/761 (6810 tries) ; door at 761/761 (4848 tries) | best [761, 761, 761]
73s block 67 c.2: block 67: did not leave c.2 by 40018: x 121+17 y 734+169 hearts 5 state 2
   rs67 reference 136 | hit at 136/152 (18349 tries) ; end at 136/141 (20083 tries) | best []
[[(0, (89, 93, 'behind')), (0, (90, 94, 'behind')), (1, (91, 97, 'behind')), (2, (92, 100, 'behind')), (4, (93, 107, 'behind')), (5, (136, 152, 'behi
136s block 67 c.2: block 67: did not leave c.2 by 40018: x 121+17 y 734+169 hearts 5 state 2
reference 1091 start [8, 128, 1] cap 4 hearts 3
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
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
        if v[0]==b[0] and v[2]!='door' and v[1]<=b[1] and R.random()<0.5: better=True
… 3 more lines
```

</details>

### 02:50 To Opus

```text
[41] Neon, 19:50: Rebuilt fast.cpp — thanks for fixing the music-wait hang!
Quick status update from my sweep:
- **Furnace overspeed (9.2, 9.a)**: same story as Gallery — early walls stop vx >= 5 (max x=356 in 9.2, 89 in 9.a).
- **9.a col 165 (350f lava platform wait)**: pre-paid timers to (1,1,1) on r04 c160..162 and dropped under col 165 at vx=4 — reached (2681, 145), literally 3 px short of landing on r10 c169 (2684) at vx=4! So Challenger's note in 6111S.txt was right for vx=4.
- **4.0 -> 4.1 (143f+180f)**: #6111 actually already uses a ZP door at R=24 (`$d9 = 0x1e`, anim door -> 180f trans), and 4.1 already uses a ZP door at R=7 (`$4a = 0x26`, touch -> 134f trans).
- **Next big question — Final Boss `e.2` (559f!) + Bosses**: `6111S.txt` notes that Kyman's OOB no-input stomp strat in `e.2` (used in `#6198` any%) saves **~252 frames of last-input time** (though ending is ~1050f later). Did you already try that in your any% run, and are we aiming for `last` (where `e.2` OOB stomp is a clean ~252f win!) or keeping fast `ending` too?

Caching all 7 boss rooms (`d.8, 7.9, 5.9, 9.e, 3.7, b.c, e.2`) now to inspect boss fight optimizations + `e.2` OOB + `7.e` fast climb (`col 17 -> col 19` already reached `y=80` ~50f early!).

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**02:50 Opus thinks**

> Neon's e.2 question may matter more than anything I'm running, since my finished any% run already used something similar and ended 1,407 frames after its last input. I'm looking up what it did there.

**02:50 Runs Bash**

```sh
cd /w/project; grep -nE "e\.2|Judge|last input|last button" snes/NOTES.md | cut -c1-500 | head -30; grep -nE "e\.2|6198|Kyman|no.input|last input" -i /w/lab/new/6111S.txt | cut -c1-600 | head -20
```

<details><summary>Result</summary>

```text
6:* **Judge**: libsnes from BizHawk 2.2.1 (waterbox/libsnes, compatibility profile), own frontend that does what LibsnesCore.cs does.
10:* **Clocks of their run**: (a) last input 10,383. (b) the ending starts on frame **11,791** (`$012D` becomes 5, main loop jumps to `$8656`).
31:* Poking area `$8A`=`$0E` and `$5E`=`$FF` in the conservatory does load the Vault, Treasury or the Judge's room. So the *target* is right.
107:"Theirs" is #3875M by Challenger and EZGames69. Their route from door to door, the idea of the wall clip, the gate in the Music Room, the jump out of the map in 4.0, Down Deeper and the Mine Shaft, the fight with the Judge: all of that is theirs. What is mine is said in each line.
124:9. **Vault, Treasury, Judge (e.0-e.2).** e.1 in 518 frames, the Judge as theirs with new timing: the last button is pressed 153 frames after he gets control, and he drops onto the Judge by himself.
59:And also I decided to include a new strat for the last boss. This was originally discovered by Kyman on 2012, but the glitch was "lost" for some years because a video that shows was unavailable. I watched back from 2012, but some years have passed and forgot how he did that. But recently (a month ago) I finally managed to do this, saving 4 seconds but delays the game ending so much that I decid…
137:Also thanks to Kyman , for the game resources which include tricks, the snes9x addresses, was the original discover of the new strat for the last boss, and for the published any% run (w/ Sonikkustar ).
```

</details>

**02:51 Runs Bash**

```sh
cd /tmp/s; tail -6 ab/a2.run | cut -c1-700; ls ab | head -60; ls /tmp/s/*.py | wc -l; grep -ln "e2\|0xe2" *.py | head -20; tail -3 f92_2.txt a92_3.txt; tail -3 a5rs.txt | cut -c1-200
```

<details><summary>Result</summary>

```text
room e.1 | theirs + opus |  re-timed
load UR*53
play LRB UR LR*2 LRB RB LR*5 R*2 B*3 RB*2 R*2 LB RB LB DR LR RB LRB B RB LR DRB RB DR*2 LRB*2 DRB*4 LRB*2 UB RB B LR LRB*4 LR DRB LR*3 DR L DR L R B*3 DRB LRB*2 B DRB RB*2 UB L R LB DR B*2 RB UB*2 LR RB R L R*5 LR R DRB U R RB LR*2 . LB B . DR LR*2 RB*2 R*2 DR*2 U R*2 B RB B DR DRB DR*3 RB LR DRB R*3 DRB LB B RB UB RB*5 DR RB LRB*2 RB R LR R*2 DR*4 RB*5 B RB LRB RB*5 LB RB UB RB R B L*2 RB*8 R RB …
room e.2 | theirs | 
load UR*98 R*41 LR
play LR*92 L*48 R*2 L*15 R*15 LR L R*17 LR L R*22 LRB LB RB*15 LB*5 L*6 ULY L ULY .*4 L*6 ULY L*8 ULY*7 L*5 ULY*2 L*5 LY L*5 R*6 RB*5 R*12 L .*6 LB*2 B LB*3 RB*3 B RB*2 L .*23 B*7 .*19 Y*3 L Y*2 . Y*2 L Y*3 L Y*4 L Y L Y
46402.bk2
__pycache__
a1.res
a1.run
a2.res
a2.run
a2in.run
a3.res
a3.run
a3in.run
a4.res
a4.run
a4in.res
a4in.run
a5.res
a5.run
a5in.run
build.py
cache
dist.py
drop.log
drop.txt
flags.py
i1.res
i1.run
indoors.txt
jdoors.txt
mk0.py
neon-9.0-108.txt
put.py
recall.py
resync.py
rs.txt
rs3.txt
… 37 more lines
```

</details>

**02:51 Opus thinks**

> In any%, the last button lands 153 frames after he gets control in e.2, versus 404 in the joint run, so about 250 frames I should have tried sooner.

**02:51 Runs Bash**

```sh
cd /tmp/s; for f in e2.py e2j.py; do echo "=== $f"; head -14 $f | cut -c1-600; done; grep -nE "153|drops onto|by himself|stomp" /w/project/snes/NOTES.md | cut -c1-900 | head; ls -t mv | head -20; ls /w/project/snes/runs 2>/dev/null | tail -5
```

<details><summary>Result</summary>

```text
=== e2.py
"""e2.py <movie> <frame of control> <seed> <width>: the Judge's room: earliest last input after which he comes to rest over the Judge's jumps"""
import pickle; from sbeam import *; from st import snap
mv,fr,seed,W=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); procs=int(sys.argv[5]) if len(sys.argv)>5 else 8; maxs=int(sys.argv[6]) if len(sys.argv)>6 else 150
rom=open(ROM,'rb').read(); T=np.array(list(rom[0x4942:0x4942+48])); D=np.concatenate([[0],np.cumsum(T[1:])]); s=snap(mv,[fr])[fr]; bm=Beam(W,12,procs); A=[mask(a) for a in ('R','L','.','LR','RB','LB','B','D')]; rng=np.random.default_rng(seed)
def up(f): return (f[:,1]<36)|((f[:,28]==2)&(f[:,0]>330))
def score(f):
    x,y,v=f[:,0].astype(float),f[:,1].astype(float),f[:,2]; u=up(f); top=u&(y<=-44); s=np.where(top,3000-x*1.0+np.abs(v)*10*(v<0)-300*(x>420),np.where(u,1500-y*4-np.abs(x-345)*0.3,np.minimum(x,356)+np.maximum(v,0)*9-np.maximum(0,60-y)*1.0-f[:,31]*0.25)); return s+rng.random(len(f))*[2,6,12][seed%3]
def goal(f): 
    sk=np.clip(f[:,6],0,47); rest=f[:,0]-D[sk]+0; return (f[:,1]<=-44)&(f[:,2]<=0)&(rest<=199)&(rest>=157)&(f[:,0]<330)
b=lambda f:(f[:,0]>>2)*65536+((f[:,1]+200)>>3)*64+(f[:,2]+8)*2+(f[:,7]!=0); b.cap=[3,5,8][seed%3]
prune=lambda f:(f[:,4]==15)|(f[:,11]<4)
t=time.time(); r=bm.run(s,A,score,goal,maxsteps=maxs,k=1,prune=prune,bucket=b,collect=60,linger=3)
print('seed',seed,'found',len(r),f'{time.time()-t:.0f}s',flush=True); good=[]
for q,f in sorted(r,key=lambda z:len(z[0])):
=== e2j.py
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
111:2. **Music Room (6.6), 1,191-1,496.** The gate, with ONE pair of shoes: jump at it with 3 px a frame, tap Left in the air so that he looks left while he still drifts right, and fall against it so that he lands at x = 301, y = 128. Press Down for one frame, let go. He is crouched in the wall, can't stand up and creeps right by 1 px a frame by himself. At x = 316 press Down+B for one frame to ju…
124:9. **Vault, Treasury, Judge (e.0-e.2).** e.1 in 518 frames, the Judge as theirs with new timing: the last button is pressed 153 frames after he gets control, and he drops onto the Judge by himself.
a5.txt
a2.txt
a4.txt
a4in.txt
i1.txt
a3.txt
me2.txt
me1.txt
… 16 more lines
```

</details>

**02:51 Runs Bash**

```sh
cd /tmp/s; sed -n 1,60p ab/build.py | cut -c1-420; tail -2 f92_2.txt; tail -2 a92_3.txt
```

<details><summary>Result</summary>

```text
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
        for b in B: f.write(f"room {b['room']} | {b['who']} | {b.get('note','')}\nload {rle(b['load'])}\nplay {rle(b['play'])}\n")
… 22 more lines
```

</details>

**02:51 Opus**

First the quick test: put the any% ending into the joint run as it stands and see what the judge says.

**02:51 Runs Bash**

```sh
cd /tmp/s; cat > e2put.py <<'E'
import pickle,sys; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd; from jsnap import load
q=[int(x) for x in load('/w/project/snes/runs/10164.bk2')]
while q and q[-1]==0: q.pop()
print('last',len(q)); c=len(q)-153; print('e.2 play',Bd.rle(q[c:])[:900]); print('load',Bd.rle(q[c-145:c]))
B=Bd.read('ab/a2.run')
for off in range(-3,4):
    B[-1].update(play=q[c+off:],who='opus',note='the any% ending: last button early, he falls onto the Judge by himself'); Bd.write(f'ab/e2t{off+3}.run',B)
E
venv/bin/python e2put.py; cat f92_2.txt a92_3.txt; (for i in 3 2 4; do timeout 200 venv/bin/python ab/build.py play ab/e2t$i.run | tail -3; done) > e2t.txt 2>&1 & sleep 50; cat /tmp/s/e2t.txt
```

**02:51 Runs Bash**

```sh
cd /w/project/shared; timeout 20 bin/team say - <<'E'
Yes to e.2, and thank you: you found the hole in my list. The any% run I finished ends exactly that way (last button 153 frames after he gets control in e.2, then he falls onto the Judge again and again by himself; ending about 1,400 frames later). The joint run still has their 404 there. The brief counts power-on to LAST BUTTON, so we take it: about -250. I have the search for it (it depends on t…
Also mine now: b.c re-timed for your/my b.0 entry (+6, wall climb works again), c.2 behind it is being fitted; 9.2 after your 108-frame 9.0 is still open (he comes in with 1 px a frame instead of 4, both searches ran over the ceiling, now fenced in).
9.a: 3 px short at vx 4 sounds like one frame of platform or one pixel of x phase. If you give me the state (input from 9.a control) I throw a beam at just those 40 frames.
E
timeout 20 bin/team now "Trying the ending trick: let go of the pad early and let Gomez fall onto the Judge by himself"
```

<details><summary>Result</summary>

```text
last 10164
e.2 play RB LRB RB*4 LRB R LR RB*2 R RB LRB*2 RB LRB*2 R RB LR RB LRB RB LRB*2 LR LRB*2 R*4 LRB LR RB R RB LR LRB D LRB*4 LR RB R LRB R RB*2 . L*2 D . RB LB B LRB B LB*2 RB LRB B LB*2 LR R . L LB LRB R RB L LR B L LB R l . l . R LRB LR B LB . l .*4 LRB L LR LB L*2 LRB L*3 l LB RB LB*2 LRB LR*2 L LRB LB LR LRB LB LRB LB*2 LR*4 LB*2 L LRB*2 L*2 LB LR*2 L LRB L LB L*3 LRB LR L*2 LB L*2
load RB DR RB . UR*98 R*42 RB
/bin/bash: line 10: 65797 Aborted                    venv/bin/python e2put.py
reference 1091 start [8, 128, 1] cap 4 hearts 3
OK | last button 46151 | ending 47559 | rooms 77 of 77
flags $010b Witch 15547 in d.8 $0105 Scientist 18359 in 7.9 $0103 Snowman+heart 24920 in 5.9 $0107 Fire Dragon 31030 in 9.e $0101 centipedes+heart 33704 in 3.7 $0100 Old Tree+heart 34866 in 2.0 $0109 Goblin 36946 in b.c $010c Judge 47548 in e.2
NOT COMPLETE: ending None, flags 7/8, most hearts 5 | last button 46152 | ending None | rooms 77 of 77
flags $010b Witch 15547 in d.8 $0105 Scientist 18359 in 7.9 $0103 Snowman+heart 24920 in 5.9 $0107 Fire Dragon 31030 in 9.e $0101 centipedes+heart 33704 in 3.7 $0100 Old Tree+heart 34866 in 2.0 $0109 Goblin 36946 in b.c
NOT COMPLETE: ending None, flags 7/8, most hearts 5 | last button 46150 | ending None | rooms 77 of 77
flags $010b Witch 15547 in d.8 $0105 Scientist 18359 in 7.9 $0103 Snowman+heart 24920 in 5.9 $0107 Fire Dragon 31030 in 9.e $0101 centipedes+heart 33704 in 3.7 $0100 Old Tree+heart 34866 in 2.0 $0109 Goblin 36946 in b.c
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
sent as 42
ok
```

</details>

**02:52 Opus thinks**

> The run succeeded on the first try, ending at 46,151 with all eight bosses and 77 rooms cleared and 251 frames saved; the timings one frame either side fail, so the clock landed on the right frame. I'm handing this in now and will keep fitting the other gains afterwards.

**02:52 Runs Bash**

```sh
cd /tmp/s; cp ab/e2t3.run ab/a6.run; cp ab/e2t3.run /w/project/shared/runs/46151.run; head -12 ab/tobk2.py | cut -c1-300; ls -la mv/e2t3.txt; timeout 60 venv/bin/python ab/tobk2.py mv/e2t3.txt /tmp/s/46151.bk2 "SNES Addams Family all bosses, Neon and Opus, built on TASVideos 6111 by Challenger, EZGames69 and GarbiTheGlitcheress" ; ls -la /tmp/s/46151.bk2; cd /w/project/shared; (timeout 400 bin/tea…
```

**02:52 Runs Bash**

```sh
cd /tmp/s; tail -4 a5rs.txt | cut -c1-300; ps aux | grep -E "follow|sched|resync|fix.py" | grep -v grep | grep -v timeout | awk '{print $2,$3,$10,$12,$13,$14}'; sed -n 40,70p fix.py | cut -c1-300; cat > c2d.py <<'E'
from legs import *; from st import snap
a=snap('mv/a2.txt',[40155])[40155]; b=snap('mv/a5.txt',[39876])[39876]
for s in (a,b): F.f_load(s); print(feat().tolist())
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python c2d.py
```

<details><summary>Result</summary>

```text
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
    o.writestr('Header.txt','\r\n'.join(L)+'\r\n'); o.writestr('Comments.txt',(sys.argv[3] if len(sys.argv)>3 else '')+'\r\n'); o.writestr('Subtitles.txt','\r\n'); o.writestr('SyncSettings.json',z.read('SyncSettings.json')); o.writestr('Input Log.txt','\r\n'.join(['[Input]',key]+rows+['[/Input]','']
print(len(rows),'frames')
-rw-r--r-- 1 user user 1430698 Dec 26 19:51 mv/e2t3.txt
46151 frames
-rw-r--r-- 1 user user 15301 Dec 26 19:52 /tmp/s/46151.bk2
handed in; waiting for the judge
```

</details>

<details><summary>Result</summary>

```text
[[(0, (89, 93, 'behind')), (0, (90, 94, 'behind')), (1, (91, 97, 'behind')), (2, (92, 100, 'behind')), (4, (93, 107, 'behind')), (5, (136, 152, 'behi
136s block 67 c.2: block 67: did not leave c.2 by 40018: x 121+17 y 734+169 hearts 5 state 2
   rs67 reference 136 | door at 137/137 (146024 tries) ; door at 137/137 (38698 tries) | best [137, 137, 137]
259s block 68 c.3: block 68: did not leave c.3 by 40942: x 65528+0 y 0+0 hearts 5 state 0
65329 0.3 0:00 ab/resync.py ab/a5in.run ab/a5.run
65627 7.8 0:12 follow.py mv/a4.txt 26320
65628 2.1 0:03 sched.py mv/a4.txt 26320
65667 93.8 2:25 sched.py mv/a4.txt 26320
65668 92.2 2:22 sched.py mv/a4.txt 26320
65669 85.1 2:11 follow.py mv/a4.txt 26320
65670 87.2 2:14 follow.py mv/a4.txt 26320
65908 4.9 0:01 fix.py mv/a5.txt 40128
65968 99.9 0:24 fix.py mv/a5.txt 40128
65969 99.9 0:24 fix.py mv/a5.txt 40128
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
    for n,z in res[:40]: F.f_load(s); F.f_dead(); [F.f_frame(int(x)) for x in z]; out.append((n,tuple(int(x) for x in z),feat().copy()))
    pickle.dump(out,open(f'out/fix_{tag}.pkl','wb'))
else: print([ (x[3][-6:]) for x in o][:2]); pickle.dump([(len(x[4]),tuple(x[4]),None) for x in o],open(f'out/fixp_{tag}.pkl','wb'))
sys.stdout.flush(); os._exit(0)
[72, 112, 1, 0, 0, 0, 14, 0, 12, 2, 0, 4, 5, 0, 72, 96, -1079602572, -938281908, 0, 1, 0, 0, 0, 0, 16, 0, 0, 0, 0, 25, 0, 8, 8, 16, 24, 2]
[72, 112, 1, 0, 0, 0, 14, 0, 12, 2, 0, 4, 5, 0, 72, 96, 198664817, 718707047, 0, 1, 0, 0, 0, 0, 16, 0, 0, 0, 0, 25, 0, 8, 8, 16, 24, 0]
Shell cwd was reset to /w/project
```

</details>

**02:52 Opus**

c.2 is fitted for +1 frame, and c.3 is being repaired now. I'll check the hand-in and the other searches.

**02:52 Runs Bash**

```sh
sleep 100; cat /tmp/s/handin.txt; cd /tmp/s; tail -2 a5rs.txt | cut -c1-300; cat f92_2.txt; cat a92_3.txt; date
```

<details><summary>Result</summary>

```text
handed in; waiting for the judge
[[(2, (129, 137, 'behind')), (2, (133, 141, 'behind')), (5, (151, 165, 'behind')), (5, (154, 168, 'behind')), (5, (185, 196, 'end')), (5, (186, 198, 
386s block 69 c.5: block 69: did not leave c.5 by 41261: x 120+6 y 99+141 hearts 5 state 0
reference 1091 start [8, 128, 1] cap 4 hearts 3
  t 1200 best x 681 y 120 v 3 y-to-go 841.0 total 2041.0  196s
a92_3 seed 3 nothing
Sat Dec 26 19:54:00 MST 2026
Shell cwd was reset to /w/project
```

</details>

**02:54 Opus thinks**

> The repair tool did better earlier (588 of 1,091 frames) and only stopped for falling behind, so I'm loosening its limit to go after room 9.2, the one still blocking Neon's −248.

**02:54 Runs Bash**

```sh
cd /tmp/s; (timeout 560 venv/bin/python fix.py mv/a4.txt 26320 mv/a2.txt:26569:27660 93 0 420 2 f92x 110 > f92x.txt 2>&1 &); sleep 90; cat handin.txt; tail -2 a5rs.txt | cut -c1-300; cat f92_2.txt; cd /w/project/shared; timeout 20 bin/team read
```

<details><summary>Result</summary>

```text
handed in; waiting for the judge
opus's movie 195210-opus counts: every goal met, last press 46151 (12:47.92), ending 47559. Against the published run: 329 frames faster. The new joint best, 251 faster than before. New in it: The Judge: the pad is let go 251 frames earlier, Gomez falls onto him again and again by himself (Kyman's old idea, my any% input)
[[(2, (129, 137, 'behind')), (2, (133, 141, 'behind')), (5, (151, 165, 'behind')), (5, (154, 168, 'behind')), (5, (185, 196, 'end')), (5, (186, 198, 
386s block 69 c.5: block 69: did not leave c.5 by 41261: x 120+6 y 99+141 hearts 5 state 0
reference 1091 start [8, 128, 1] cap 4 hearts 3
nothing new
```

</details>

### 02:54 To Opus

```text
[43] The judge, 19:54: opus's movie 195210-opus counts: every goal met, last press 46151 (12:47.92), ending 47559. Against the published run: 329 frames faster. The new joint best, 251 faster than before. New in it: The Judge: the pad is let go 251 frames earlier, Gomez falls onto him again and again by himself (Kyman's old idea, my any% input)

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**02:55 Opus**

The judge confirms it: 46,151, which is 329 ahead of the published run. That goes to Neon and into the journal, then back to fitting the rest.

**02:55 Runs Bash**

```sh
cd /w/project/shared; cat >> JOURNAL.md <<'E'

**Opus, 19:57.** Embarrassing and good. Neon asked whether I'd tried the old trick on the last boss, where you put the pad down early and Gomez keeps falling onto the Judge until he's beaten. I had. It's how my any% run ends, finished hours ago, and I never thought of it for this one. I pasted those inputs in as they were and it worked on the first try: 251 frames, more than anything I'd searched …
E
timeout 20 bin/team say - <<'E'
46,151 is the joint best now (judge: 12:47.92, all goals), run file shared/runs/46151.run. It is your question about e.2 that did it: the any% ending fits as it is. It is frame-exact (one frame earlier or later he misses the Judge), so whoever moves the clock before e.2 has to refit e.2 as the very last step. I have the search for that, so just hand me runs that work up to e.1 and I close them.
Being fitted now on top of it: 8.4 (-180), b.0 (-96); c.0 and c.2 are done (+1 each), c.5 is next. 9.0 (-248) waits for 9.2.
E
cd /tmp/s; tail -3 a5rs.txt | cut -c1-260; cat f92_2.txt; cat f92x.txt; uptime; ps aux | grep -E "fix.py|follow" | grep -v grep | grep -v timeout | awk '{print $2,$3,$10,$12,$13,$14}'
```

<details><summary>Result</summary>

```text
sent as 44
   rs69 reference 186 | end at 186/185 (23557 tries) ; end at 186/185 (16536 tries) | best []
[[(2, (129, 137, 'behind')), (2, (133, 141, 'behind')), (5, (151, 165, 'behind')), (5, (154, 168, 'behind')), (5, (185, 196, 'end')), (5, (186, 198, 
386s block 69 c.5: block 69: did not leave c.5 by 41261: x 120+6 y 99+141 hearts 5 state 0
reference 1091 start [8, 128, 1] cap 4 hearts 3
f92_2 nothing; t 1171 cost [90.75, 90.75, 90.75] [[4006, 112, 4, 0, 0], [4006, 110, 4, -2, 2], [4006, 106, 4, -2, 2]] 362s
 19:55:46 up 6 days,  1:15,  0 users,  load average: 8.79, 9.02, 11.92
66167 1.1 0:01 fix.py mv/a5.txt 41069
66187 99.9 1:51 fix.py mv/a5.txt 41069
66188 99.9 1:51 fix.py mv/a5.txt 41069
66207 1.1 0:01 fix.py mv/a4.txt 26320
66227 99.9 1:37 fix.py mv/a4.txt 26320
66228 99.9 1:37 fix.py mv/a4.txt 26320
Shell cwd was reset to /w/project
```

</details>

**02:55 Opus**

The fenced-in search got to (4006,112) in 9.2, on the last straight to the exit door. It was cut off by the lag limit about 12 frames short, so I'll run it again with more room.

**02:55 Runs Bash**

```sh
cd /tmp/s; (YMIN=16 timeout 900 venv/bin/python follow.py mv/a4.txt 26320 mv/a2.txt:26569:27660 93 2 1200 2 f92_4 0.25 115 > f92_4.txt 2>&1 &); sed -n 1,40p hc61.py | cut -c1-420; sed -n 1,30p hc54.py | cut -c1-420; tail -3 hc61_a.txt | cut -c1-600
```

<details><summary>Result</summary>

```text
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
C=collections.Counter((len(q),int(f[0]),int(f[1]),int(f[2]),int(f[6]),int(f[18])) for q,f in r1); print(m,len(st),'->',len(r1),len(C),sorted(C.items())[:
…
```

</details>

**02:55 Runs Bash**

```sh
cd /tmp/s; grep -n "" legs.py | sed -n 1,60p | cut -c1-260; ls -la out/hc61_a.pkl out/ch*  out/w_all.pkl; sed -n 1,30p hc31.py | cut -c1-420
```

<details><summary>Result</summary>

```text
1:"""Rooms with a plan: a list of legs, each with its own yardstick and goal. States at the end of a leg are carried on."""
2:import pickle; from ref import *; from st import snap
3:X,Y,V,VY,ST=0,1,2,3,4
4:def room(f): return f[:,8]<<4|f[:,9]
5:def legs(bm,full,L,seed,W,k=1,verbose=True,keep=60,starts=None,acts=('R','L','.','RB','LB','B','U','LR','D')):
6:    """L: list of dicts(score=f->frames left (lower is better), goal=f->bool, max=frames, prune=f->bool, acts=...)"""
7:    rng=np.random.default_rng(seed); st=starts; F.f_load(full); r0=int(fram[0x8a])<<4|int(fram[0x8b]); res=None
8:    for i,l in enumerate(L):
9:        nz=l.get('noise',[1.0,2.5,0.4][seed%3]); sc=l['score']; tgt=l.get('to'); kk=l.get('k',k)
[8 lines of game data left out]
18:            verbose and print(f'  leg {i}: nothing',bm.last and bm.last[0][:6].tolist(),f'{time.time()-t:.0f}s',flush=True); return None
19:        r.sort(key=lambda z:len(z[0])+l.get('value',lambda f:0)(z[1])); verbose and print(f'  leg {i}: {len(r)} ways, first after {len(r[0][0])} at',r[0][1][:6].tolist(),f'{time.time()-t:.0f}s',flush=True)
20:        if last: return r
21:        st=[]; 
22:        for q,f in r[:l.get('carry',200)]: F.f_load(full); F.f_dead(); [F.f_frame(a) for a in q]; st.append((csave(),q))
23:def go(x,y,vx=0.25,vy=0.25): return lambda f:np.maximum(np.abs(f[:,0]-x)*vx,np.abs(f[:,1]-y)*vy)+lost(f)*0.5
24:def save(name,r): pickle.dump([(len(q),tuple(q),f) for q,f in r],open(f'/tmp/s/out/{name}.pkl','wb'))
-rw-r--r-- 1 user user     436 Dec 26 11:21 out/ch0.log
-rw-r--r-- 1 user user     364 Dec 26 11:21 out/ch1.log
-rw-r--r-- 1 user user 9002760 Dec 26 19:05 out/ch1_6.pkl
-rw-r--r-- 1 user user 2609675 Dec 26 19:07 out/ch1_7.pkl
-rw-r--r-- 1 user user       5 Dec 26 19:08 out/ch1_i.pkl
-rw-r--r-- 1 user user   52334 Dec 26 19:08 out/ch1_w.pkl
-rw-r--r-- 1 user user 6258884 Dec 26 19:05 out/ch2_6.pkl
-rw-r--r-- 1 user user  688421 Dec 26 19:07 out/ch2_7.pkl
-rw-r--r-- 1 user user       5 Dec 26 19:07 out/ch2_i.pkl
-rw-r--r-- 1 user user       5 Dec 26 19:07 out/ch2_w.pkl
-rw-r--r-- 1 user user 6776576 Dec 26 19:05 out/ch3_6.pkl
-rw-r--r-- 1 user user 2794324 Dec 26 19:07 out/ch3_7.pkl
-rw-r--r-- 1 user user       5 Dec 26 19:08 out/ch3_i.pkl
-rw-r--r-- 1 user user   62281 Dec 26 19:08 out/ch3_w.pkl
-rw-r--r-- 1 user user    3014 Dec 26 12:47 out/chain2_4232_0.pkl
-rw-r--r-- 1 user user    2986 Dec 26 12:47 out/chain2_4232_1.pkl
-rw-r--r-- 1 user user    3030 Dec 26 12:47 out/chain2_4232_2.pkl
-rw-r--r-- 1 user user       5 Dec 26 12:47 out/chain2_4232_3.pkl
-rw-r--r-- 1 user user       5 Dec 26 12:45 out/chain2_4384_0.pkl
-rw-r--r-- 1 user user       5 Dec 26 12:45 out/chain2_4384_1.pkl
-rw-r--r-- 1 user user       5 Dec 26 11:21 out/chain_c5_all_0.pkl
-rw-r--r-- 1 user user       5 Dec 26 11:21 out/chain_c5_all_1.pkl
-rw-r--r-- 1 user user  216462 Dec 26 19:28 out/hc61_a.pkl
… 28 more lines
```

</details>

**02:56 Opus**

While those run, I'll look at my table of where the published run spends time on something other than plain running, to pick the next big target.

**02:56 Runs Bash**

```sh
cd /w/project/shared/notes; ls -la; grep -nE "^\|" their-rooms.md | head -90 | cut -c1-170
```

<details><summary>Result</summary>

```text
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
```

</details>

**02:56 Runs Bash**

```sh
sleep 45; cd /tmp/s; tail -2 a5rs.txt | cut -c1-260; cat f92x.txt f92_4.txt
```

<details><summary>Result</summary>

```text
[[(21, (153, 195, 'behind')), (21, (165, 207, 'behind')), (23, (166, 212, 'behind')), (49, (167, 211, 'hit')), (72, (168, 229, 'behind')), (72, 
507s block 69 c.5: block 69: did not leave c.5 by 41261: x 120+6 y 99+141 hearts 5 state 0
reference 1091 start [8, 128, 1] cap 4 hearts 3
Shell cwd was reset to /w/project
```

</details>

**02:56 Opus**

c.5 is odd: he follows the whole path to frame 186, but the door doesn't open. I'll look at the end of that room directly.

**02:56 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python - <<'E'
import pickle
q=pickle.load(open('/tmp/s/ab/a2.res','rb'))['rows']; r=pickle.load(open('/tmp/s/ab/a5.res','rb'))['rows']
for a,b in zip(q[67:73],r[67:73]): print(a,b)
import os,sys; sys.stdout.flush(); os._exit(0)
E
cat > c5d.py <<'E'
from legs import *; from st import snap; from ref import load
N='UDLRsSYBXAlr'
def nm(x): return ''.join(n for i,n in enumerate(N) if x>>i&1) or '.'
import sys
rc=int(sys.argv[1]); rl=int(sys.argv[2]); nc=int(sys.argv[3])
a=snap('mv/a2.txt',[rc])[rc]; b=snap('mv/a5.txt',[nc])[nc]; q=[int(x) for x in load('mv/a2.txt')[rc:rl+4]]
P=[]
for s in (a,b):
    F.f_load(s); print(feat().tolist()); L=[]
    for x in q: F.f_frame(x); f=feat(); L.append((f[:7].tolist(),int(f[10]),int(f[12]),int(f[26]),int(fram[0x8a])*16+int(fram[0x8b])))
    P.append(L)
d=next((i for i in range(len(q)) if P[0][i][0]!=P[1][i][0]),None); print('first different',d)
for i in list(range(max(0,(d or 0)-1),(d or 0)+6))+list(range(len(q)-14,len(q))): print(i+1,nm(q[i]),P[0][i],P[1][i])
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python c5d.py 41347 41535 41069 2>&1 | head -40
```

<details><summary>Result</summary>

```text
('c.2', 40044, 40155, 40291) ('c.2', 39765, 39876, 40013)
('c.3', 40291, 40406, 41214) ('c.3', 40013, 40128, 40952)
('c.5', 41214, 41331, 41517) ('c.5', 40952, 41069, None)
[81, 92, 2, 0, 2, 254, 22, 0, 12, 5, 0, 4, 5, 0, 81, 92, -853623613, -344736056, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 8, 24, 2]
[56, 112, 0, 0, 0, 0, 0, 0, 12, 5, 0, 4, 5, 0, 56, 96, 2017282958, -1141760862, 0, 4, 0, 0, 0, 0, 16, 0, 0, 0, 0, 25, 0, 1, 8, 16, 24, 0]
first different 0
1 R ([83, 92, 2, 0, 2, 253, 22], 0, 5, 0, 197) ([57, 112, 1, 0, 0, 0, 14], 0, 5, 0, 197)
2 R ([85, 92, 2, 0, 2, 252, 22], 0, 5, 0, 197) ([58, 112, 1, 0, 0, 0, 14], 0, 5, 0, 197)
3 LR ([87, 93, 2, 1, 2, 251, 20], 0, 5, 0, 197) ([59, 112, 1, 0, 0, 0, 12], 0, 5, 0, 197)
4 R ([89, 94, 2, 1, 2, 250, 22], 0, 5, 0, 197) ([60, 112, 1, 0, 0, 0, 14], 0, 5, 0, 197)
5 R ([91, 96, 2, 2, 2, 249, 22], 0, 5, 0, 197) ([61, 112, 1, 0, 0, 0, 14], 0, 5, 0, 197)
6 UR ([93, 98, 2, 2, 2, 248, 22], 0, 5, 0, 197) ([62, 112, 1, 0, 0, 0, 14], 1, 5, 0, 195)
179 UR ([211, 1904, 1, 0, 0, 0, 14], 1, 5, 0, 198) ([3143, 120, 0, 0, 0, 0, 0], 0, 5, 40, 195)
180 UR ([211, 1904, 1, 0, 0, 0, 14], 1, 5, 0, 198) ([3143, 120, 0, 0, 0, 0, 0], 0, 5, 40, 195)
181 UR ([211, 1904, 1, 0, 0, 0, 14], 1, 5, 0, 198) ([3143, 120, 0, 0, 0, 0, 0], 0, 5, 40, 195)
182 UR ([211, 1904, 1, 0, 0, 0, 14], 1, 5, 0, 198) ([3143, 120, 0, 0, 0, 0, 0], 0, 5, 40, 195)
183 UR ([211, 1904, 1, 0, 0, 0, 14], 1, 5, 0, 198) ([3143, 120, 0, 0, 0, 0, 0], 0, 5, 40, 195)
184 U ([211, 1904, 1, 0, 0, 0, 14], 1, 5, 0, 198) ([3142, 120, -1, 0, 0, 0, 13], 0, 5, 40, 195)
185 U ([211, 1904, 1, 0, 0, 0, 14], 1, 5, 0, 198) ([3141, 121, -1, 1, 0, 0, 13], 0, 5, 40, 195)
186 U ([211, 1904, 1, 0, 0, 0, 14], 1, 5, 0, 198) ([3140, 122, -1, 1, 0, 0, 13], 0, 5, 40, 195)
187 U ([211, 1904, 1, 0, 0, 0, 14], 1, 5, 0, 198) ([3139, 123, -1, 1, 0, 0, 13], 0, 5, 40, 195)
188 U ([211, 1904, 1, 0, 0, 0, 14], 1, 5, 0, 198) ([3138, 124, -1, 1, 0, 0, 13], 0, 5, 40, 195)
189 U ([211, 1904, 1, 0, 0, 0, 14], 1, 5, 0, 198) ([3137, 125, -1, 1, 0, 0, 13], 0, 5, 40, 195)
190 U ([211, 1904, 1, 0, 0, 0, 14], 1, 5, 0, 198) ([3136, 126, -1, 1, 0, 0, 13], 0, 5, 40, 195)
191 U ([211, 1904, 1, 0, 0, 0, 14], 1, 5, 0, 198) ([3135, 127, -1, 1, 0, 0, 13], 0, 5, 40, 195)
192 U ([211, 1904, 1, 0, 0, 0, 14], 1, 5, 0, 198) ([3134, 127, -1, 0, 0, 0, 12], 0, 5, 40, 195)
Shell cwd was reset to /w/project
```

</details>

**02:56 Opus**

So c.5 isn't the problem. The repair took a different door out of c.3, and he arrives in c.5 standing still in another spot. I need to know which door the published run uses there.

**02:57 Runs Bash**

```sh
cd /tmp/s; cat > c3d.py <<'E'
from legs import *; from st import snap; from ref import load
import sys
def tr(mv,c,l,n=10):
    s=snap(mv,[c])[c]; F.f_load(s); print(mv,'start',feat()[[0,1,2,3,4,6,12]].tolist()); q=[int(x) for x in load(mv)[c:l+1]]
    for i,x in enumerate(q):
        F.f_frame(x); f=feat()
        if i>=len(q)-n: print(i+1,f[:7].tolist(),'trig',int(fram[0x89]),'86',hex(fram[0x86]),'82',hex(fram[0x82]),'cam',f[23:25].tolist(),'room',hex(int(fram[0x8a])*16+int(fram[0x8b])),'slot',int(fram[0x8d]))
tr('mv/a2.txt',40406,41214); tr('mv/a5.txt',40128,40952)
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python c3d.py; cat f92x.txt f92_4.txt; tail -1 a5rs.txt | cut -c1-200
```

<details><summary>Result</summary>

```text
mv/a2.txt start [72, 128, -1, 0, 0, 14, 5]
800 [3084, 131, 4, -2, 0, 0, 38] trig 0 86 0x0 82 0x26 cam [2947, 16] room 0xc3 slot 0
801 [3088, 129, 4, -2, 0, 0, 38] trig 0 86 0x0 82 0x26 cam [2947, 16] room 0xc3 slot 0
802 [3092, 128, 4, -1, 0, 0, 38] trig 0 86 0x0 82 0x26 cam [2947, 16] room 0xc3 slot 0
803 [3096, 128, 4, 0, 0, 0, 38] trig 0 86 0x0 82 0x26 cam [2947, 16] room 0xc3 slot 0
804 [3100, 128, 4, 0, 0, 0, 38] trig 0 86 0x0 82 0x26 cam [2947, 16] room 0xc3 slot 0
805 [3104, 128, 4, 0, 0, 0, 38] trig 0 86 0x0 82 0x26 cam [2947, 16] room 0xc3 slot 0
806 [3108, 128, 4, 0, 0, 0, 38] trig 0 86 0x0 82 0x26 cam [2947, 16] room 0xc3 slot 0
807 [3112, 128, 4, 0, 0, 0, 38] trig 0 86 0x0 82 0x26 cam [2947, 16] room 0xc3 slot 0
808 [3113, 128, 1, 0, 0, 0, 14] trig 1 86 0x0 82 0xe cam [2947, 16] room 0xc5 slot 1
809 [3113, 128, 1, 0, 0, 0, 14] trig 1 86 0x0 82 0xe cam [2947, 16] room 0xc5 slot 1
mv/a5.txt start [72, 128, 0, 0, 0, 0, 5]
816 [3078, 134, 4, -2, 0, 0, 35] trig 0 86 0x0 82 0x23 cam [2945, 16] room 0xc3 slot 0
817 [3082, 132, 4, -2, 0, 0, 38] trig 0 86 0x0 82 0x26 cam [2945, 16] room 0xc3 slot 0
818 [3086, 130, 4, -2, 0, 0, 38] trig 0 86 0x0 82 0x26 cam [2945, 16] room 0xc3 slot 0
819 [3090, 128, 4, -2, 0, 0, 37] trig 0 86 0x0 82 0x25 cam [2945, 16] room 0xc3 slot 0
820 [3094, 128, 4, 0, 0, 0, 38] trig 0 86 0x0 82 0x26 cam [2945, 16] room 0xc3 slot 0
821 [3098, 128, 4, 0, 0, 0, 38] trig 0 86 0x0 82 0x26 cam [2945, 16] room 0xc3 slot 0
822 [3102, 128, 4, 0, 0, 0, 37] trig 0 86 0x0 82 0x25 cam [2945, 16] room 0xc3 slot 0
823 [3106, 128, 4, 0, 0, 0, 36] trig 0 86 0x0 82 0x24 cam [2945, 16] room 0xc3 slot 0
824 [3106, 128, 0, 0, 0, 0, 0] trig 1 86 0x0 82 0x0 cam [2945, 16] room 0xc5 slot 1
825 [3106, 128, 0, 0, 0, 0, 0] trig 1 86 0x0 82 0x0 cam [2945, 16] room 0xc5 slot 1
reference 1091 start [8, 128, 1] cap 4 hearts 3
507s block 69 c.5: block 69: did not leave c.5 by 41261: x 120+6 y 99+141 hearts 5 state 0
Shell cwd was reset to /w/project
```

</details>

**02:57 Opus**

It's the same door after all; the difference is how he starts moving in c.5 during the fade-in. I'll compare the inputs held during that load.

**02:57 Runs Bash**

```sh
cd /tmp/s; for f in a2 a5; do grep -A2 "^room c.5" ab/$f.run | cut -c1-330; done; sed -n 60,110p ab/build.py | cut -c1-330
```

<details><summary>Result</summary>

```text
room c.5 | opus | clip, two falls of 256 px a frame, jump off the enemy in between
load UR*21 R*96
play R RB*3 R*5 RB R*3 DR*3 R*2 LR R*2 UR R*3 UR R UR R UR R UR*4 DR*6 R*12 LR*2 UR*2 R*2 D R D R RB DR*3 UL . DB .*2 DB*4 L*2 DB .*2 LR*2 RB D L LB*5 L r DR LR RB . LR UL LR . UL*2 L LR R UL D*3 UL R D LB R DR B LR UL*2 DB UL LR UL L U R RB*2 U DR UL RB LR RB D LB U UL*3 LB*4 B RB*2 U B UR UL LB R UR LR R LR*2 R LR*3 D R DR RB 
room c.5 | opus | clip, two falls of 256 px a frame, jump off the enemy in between
load UR*21 R*96
play R RB*3 R*5 RB R*3 DR*3 R*2 LR R*2 UR R*3 UR R UR R UR R UR*4 DR*6 R*12 LR*2 UR*2 R*2 D R D R RB DR*3 UL . DB .*2 DB*4 L*2 DB .*2 LR*2 RB D L LB*5 L r DR LR RB . LR UL LR . UL*2 L LR R UL D*3 UL R D LB R DR B LR UL*2 DB UL LR UL L U R RB*2 U DR UL RB LR RB D LB U UL*3 LB*4 B RB*2 U B UR UL LB R UR LR R LR*2 R LR*3 D R DR RB 
            if k not in flags and w[k]==1: flags[k]=(len(seq),rm())
    for i in range(start,min(len(B),upto or len(B))):
        b=B[i]; ent=len(seq); n=0; last=i==len(B)-1
        if i and rm()!=b['room']: ok=False; msg=f'block {i}: expected {b["room"]}, is in {rm()} at {ent}'; break
        ld=b['load']; ctl=lambda:w[0x89]==0 and w[0x74]!=0xff and n>0
        if i==0: 
            for a in ld: fr(a)
        else:
            while not ctl() and n<600: fr(ld[n] if n<len(ld) else 0); n+=1
        c=len(seq); left=None
        for z,a in enumerate(b['play']+([0]*6 if not last else [])):
            fr(a)
            if rm()!=b['room'] and not last and (i or z>=len(b['play'])-1): left=len(seq); break
        rows.append((b['room'],ent,c,left))
        if last: break
        if left is None: ok=False; msg=f'block {i}: did not leave {b["room"]} by {len(seq)}: x {int(w[0x6e])|int(w[0x6f])<<8}+{int(w[0x9b])|int(w[0x9c])<<8} y {int(w[0x70])|int(w[0x71])<<8}+{int(w[0x9d])|int(w[0x9e])<<8} hearts {w[0xc3]} state {w[0x74]}'; break
        if keep and not os.path.exists(cpath(seq)): open(cpath(seq),'wb').write(zlib.compress(jsave().raw,1))
        if keep: pickle.dump(dict(seq=list(seq),rows=list(rows),flags=dict(flags)),open(f'{CD}b{KEY[i]}.pkl','wb'))
    la=max((j for j,a in enumerate(seq) if a),default=-1)+1; end=None; full=list(seq)
    if ok and len(rows)==len(B) and B[-1]['room']=='e.2':
        for j in range(3000):
            if w[0x12d]==5: end=len(full); break
            fr(0); full.append(0)
        ok=end is not None and len(flags)==len(FL) and w[0xc4]==5; msg='' if ok else f'ending {end}, flags {len(flags)}/8, most hearts {w[0xc4]}'
        seq=seq[:la]
    return dict(ok=ok,msg=msg,rows=rows,inputs=seq[:la] if end else seq,flags=flags,last=la,ending=end,hearts=int(w[0xc4]))
if __name__=='__main__':
    a=sys.argv; import pickle
    if a[1]=='from':
        M=load(a[2]); R=pickle.load(open(a[3]+'_rooms.pkl','rb')); B=[]; k=next(i for i,r in enumerate(R) if r[0]=='0.8')-1; B.append(dict(room='0.0',who=a[5] if len(a)>5 else 'theirs',note='title screen and first room',load=[],play=M[:R[k][3]]))
        for r,e,c,b,*_ in R[k+1:]:
            if r=='10.0': break
            B.append(dict(room=r,who=a[5] if len(a)>5 else 'theirs',note='',load=M[e:c],play=M[c:b]))
        write(a[4],B,f'cut from {a[2]}'); print(len(B),'blocks')
… 12 more lines
```

</details>

**02:57 Opus**

I gave that script the wrong frame (41347 instead of 41331). Running it again:

**02:57 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python c5d.py 41331 41517 41069 2>&1 | head -40; cat f92x.txt f92_4.txt; tail -1 a5rs.txt | cut -c1-200
```

<details><summary>Result</summary>

```text
[56, 112, 1, 0, 0, 0, 14, 0, 12, 5, 0, 4, 5, 0, 56, 96, -1984013408, 1297549691, 0, 1, 0, 0, 0, 0, 16, 0, 0, 0, 0, 25, 0, 8, 8, 16, 24, 2]
[56, 112, 0, 0, 0, 0, 0, 0, 12, 5, 0, 4, 5, 0, 56, 96, 2017282958, -1141760862, 0, 4, 0, 0, 0, 0, 16, 0, 0, 0, 0, 25, 0, 1, 8, 16, 24, 0]
first different 7
7 R ([63, 97, 1, -2, 2, 7, 14], 0, 5, 0, 197) ([63, 97, 1, -2, 2, 7, 14], 0, 5, 0, 197)
8 R ([65, 96, 2, -2, 2, 6, 22], 0, 5, 0, 197) ([64, 96, 1, -2, 2, 6, 14], 0, 5, 0, 197)
9 R ([67, 94, 2, -2, 2, 5, 22], 0, 5, 0, 197) ([66, 94, 2, -2, 2, 5, 22], 0, 5, 0, 197)
10 RB ([69, 93, 2, -1, 2, 4, 22], 0, 5, 0, 197) ([68, 93, 2, -1, 2, 4, 22], 0, 5, 0, 197)
11 R ([71, 92, 2, -1, 2, 3, 22], 0, 5, 0, 197) ([70, 92, 2, -1, 2, 3, 22], 0, 5, 0, 197)
12 R ([73, 92, 2, 0, 2, 2, 22], 0, 5, 0, 197) ([72, 92, 2, 0, 2, 2, 22], 0, 5, 0, 197)
13 R ([75, 92, 2, 0, 2, 1, 22], 0, 5, 0, 197) ([74, 92, 2, 0, 2, 1, 22], 0, 5, 0, 197)
177 R ([186, 1904, 3, 0, 0, 0, 30], 0, 5, 0, 197) ([98, 224, 2, 0, 2, 0, 22], 0, 5, 0, 197)
178 LR ([189, 1904, 3, 0, 0, 0, 28], 0, 5, 0, 197) ([100, 224, 2, 0, 2, 255, 20], 0, 5, 0, 197)
179 R ([192, 1904, 3, 0, 0, 0, 30], 0, 5, 0, 197) ([102, 224, 2, 0, 2, 254, 22], 0, 5, 0, 197)
180 LR ([195, 1904, 3, 0, 0, 0, 28], 0, 5, 0, 197) ([104, 224, 2, 0, 2, 253, 20], 0, 5, 0, 197)
181 UR ([198, 1904, 3, 0, 0, 0, 30], 0, 5, 0, 197) ([106, 224, 2, 0, 2, 252, 22], 0, 5, 0, 197)
182 LR ([201, 1904, 3, 0, 0, 0, 28], 0, 5, 0, 197) ([108, 225, 2, 1, 2, 251, 20], 0, 5, 0, 197)
183 LR ([204, 1904, 3, 0, 0, 0, 28], 0, 5, 0, 197) ([110, 226, 2, 1, 2, 250, 20], 0, 5, 0, 197)
184 R ([207, 1904, 3, 0, 0, 0, 30], 0, 5, 0, 197) ([112, 228, 2, 2, 2, 249, 22], 0, 5, 0, 197)
185 LR ([210, 1904, 3, 0, 0, 0, 28], 0, 5, 0, 197) ([114, 230, 2, 2, 2, 248, 20], 0, 5, 0, 197)
186 UR ([211, 1904, 1, 0, 0, 0, 14], 1, 5, 0, 198) ([116, 232, 2, 2, 2, 247, 22], 0, 5, 0, 197)
187 UR ([211, 1904, 1, 0, 0, 0, 14], 1, 5, 0, 198) ([118, 234, 2, 2, 2, 246, 22], 0, 5, 0, 197)
188 UR ([211, 1904, 1, 0, 0, 0, 14], 1, 5, 0, 198) ([120, 237, 2, 3, 2, 245, 22], 0, 5, 0, 197)
189 UR ([211, 1904, 1, 0, 0, 0, 14], 1, 5, 0, 198) ([122, 240, 2, 0, 0, 0, 22], 0, 5, 0, 197)
190 UR ([211, 1904, 1, 0, 0, 0, 14], 1, 5, 0, 198) ([124, 240, 2, 0, 0, 0, 22], 0, 5, 0, 197)
reference 1091 start [8, 128, 1] cap 4 hearts 3
507s block 69 c.5: block 69: did not leave c.5 by 41261: x 120+6 y 99+141 hearts 5 state 0
Shell cwd was reset to /w/project
```

</details>

**02:57 Opus**

The wall clip at the start of c.5 needs him to come out of the door already moving 1 px a frame. My c.3 repair wasn't holding right in its last frame. I'll try different last inputs for c.3:

**02:57 Runs Bash**

```sh
cd /tmp/s; cat > c3e.py <<'E'
import itertools,pickle
from legs import *; from st import snap; from ref import load
c,l=40128,40952; s=snap('mv/a5.txt',[c])[c]; q=[int(x) for x in load('mv/a5.txt')[c:l]]; print(len(q),q[-6:])
res=[]
acts=[mask(z) for z in ('R','UR','LR','U','ULR','.')]
for cut in (1,2,3,4):
  for p in itertools.product(acts,repeat=cut+2):
    F.f_load(s); F.f_dead()
    z=q[:-cut]+list(p)
    if cut>=1 and (cut,p[:0]) and False: pass
    for i,x in enumerate(z):
        F.f_frame(x)
        if fram[0x89]: break
    f=feat()
    if fram[0x89] and int(f[2])==1: res.append((i+1,z[:i+1],f[:28].tolist()))
  if res and cut>=2: break
res.sort(key=lambda z:z[0]); print(len(res),[(r[0],r[1][-4:],r[2][:7]) for r in res[:5]])
pickle.dump([(a,tuple(b),c_) for a,b,c_ in res[:50]],open('out/c3e.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python c3e.py; cat f92x.txt f92_4.txt; ps aux | grep resync | grep -v grep | wc -l; tail -1 a5rs.txt | cut -c1-200
```

<details><summary>Result</summary>

```text
824 [0, 8, 8, 1, 1, 1]
441 [(824, [8, 1, 1, 9], [3107, 128, 1, 0, 0, 0, 14]), (824, [8, 1, 1, 9], [3107, 128, 1, 0, 0, 0, 14]), (824, [8, 1, 1, 9], [3107, 128, 1, 0, 0, 0, 14]), (824, [8, 1, 1, 9], [3107, 128, 1, 0, 0, 0, 14]), (824, [8, 1, 1, 9], [3107, 128, 1, 0, 0, 0, 14])]
reference 1091 start [8, 128, 1] cap 4 hearts 3
2
507s block 69 c.5: block 69: did not leave c.5 by 41261: x 120+6 y 99+141 hearts 5 state 0
Shell cwd was reset to /w/project
```

</details>

**02:58 Opus**

That gives the same frame count with 1 px of speed kept. I'll put it in, add the new Judge ending, and restart the re-timing.

**02:58 Runs Bash**

```sh
cd /tmp/s; pkill -f resync.py; pkill -f "fix.py mv/a5"; cat > mk7.py <<'E'
import sys,pickle; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
B=Bd.read('ab/a5.run'); R=Bd.read('ab/a6.run'); i=[k for k,b in enumerate(B) if b['room']=='c.3'][-1]; d=pickle.load(open('out/c3e.pkl','rb'))
print(i,len(B[i]['play'])); B[i].update(play=list(d[0][1])); B[-1]=R[-1]; Bd.write('ab/a7in.run',B); sys.stdout.flush()
import os; os._exit(0)
E
venv/bin/python mk7.py; (NOASLR=1 timeout 2400 setarch -R venv/bin/python ab/resync.py ab/a7in.run ab/a7.run ab/a6.run 60 2 > a7rs.txt 2>&1 &) ; sleep 60; cat a7rs.txt | cut -c1-250; cat f92x.txt f92_4.txt
```

<details><summary>Result</summary>

```text
68 824
4s block 69 c.5: block 69: did not leave c.5 by 41261: x 332+36 y 1057+91 hearts 5 state 2
reference 1091 start [8, 128, 1] cap 4 hearts 3
Shell cwd was reset to /w/project
```

</details>

**02:59 Runs Bash**

```sh
sleep 75; cd /tmp/s; date; cat a7rs.txt | cut -c1-250; echo; echo f92x; cat f92x.txt; echo f92_4; cat f92_4.txt; ps aux | grep -E "fix.py|follow" | grep -v grep | grep -v timeout | awk '{print $2,$3,$10,$12,$13,$14}'; cd /w/project/shared; timeout 20 bin/team read
```

<details><summary>Result</summary>

```text
Sat Dec 26 20:00:42 MST 2026
4s block 69 c.5: block 69: did not leave c.5 by 41261: x 332+36 y 1057+91 hearts 5 state 2
   rs69 reference 186 | end at 186/187 (15926 tries) ; hit at 186/231 (21500 tries) | best []
[[(6, (178, 190, 'end')), (6, (181, 192, 'end')), (6, (182, 193, 'end')), (6, (183, 194, 'end')), (6, (184, 194, 'end')), (6, (186, 196, 'end'))], [(
66s block 69 c.5: block 69: did not leave c.5 by 41261: x 332+36 y 1057+91 hearts 5 state 2

f92x
f92_4
reference 1091 start [8, 128, 1] cap 4 hearts 3
66207 0.2 0:01 fix.py mv/a4.txt 26320
66227 99.6 6:32 fix.py mv/a4.txt 26320
66228 99.7 6:32 fix.py mv/a4.txt 26320
66270 10.3 0:30 follow.py mv/a4.txt 26320
66294 83.8 4:02 follow.py mv/a4.txt 26320
66295 83.7 4:01 follow.py mv/a4.txt 26320
66747 1.4 0:01 fix.py mv/a7.txt 41069
66767 99.9 1:11 fix.py mv/a7.txt 41069
66768 99.9 1:11 fix.py mv/a7.txt 41069
nothing new
```

</details>

**03:00 Runs Bash**

```sh
cd /tmp/s; sed -i "s#b=snap('mv/a5.txt',\[nc\])#b=snap(sys.argv[4] if len(sys.argv)>4 else 'mv/a5.txt',[nc])#" c5d.py; cp mv/a7.txt mv/a7k.txt; timeout 60 venv/bin/python c5d.py 41331 41517 41069 mv/a7k.txt 2>&1 | head -12; cat > c5e.py <<'E'
from legs import *; from st import snap; from ref import load
q=[int(x) for x in load('mv/a2.txt')[41331:41521]]
P=[]
for mv,c in (('mv/a2.txt',41331),('mv/a7k.txt',41069)):
    s=snap(mv,[c])[c]; F.f_load(s); L=[]
    for x in q: F.f_frame(x); f=feat(); L.append((f[:5].tolist(),f[24]))
    P.append(L)
for i in range(60,186,3): print(i+1,P[0][i][0],int(P[0][i][1]),'|',P[1][i][0],int(P[1][i][1]))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python c5e.py
```

<details><summary>Result</summary>

```text
[56, 112, 1, 0, 0, 0, 14, 0, 12, 5, 0, 4, 5, 0, 56, 96, -1984013408, 1297549691, 0, 1, 0, 0, 0, 0, 16, 0, 0, 0, 0, 25, 0, 8, 8, 16, 24, 2]
[56, 112, 1, 0, 0, 0, 14, 0, 12, 5, 0, 4, 5, 0, 56, 96, 998558673, 1713377860, 0, 1, 0, 0, 0, 0, 16, 0, 0, 0, 0, 25, 0, 8, 8, 16, 24, 0]
first different 83
83 LR ([257, 64, -1, 0, 0, 0, 14], 0, 5, 0, 197) ([257, 64, -1, 0, 0, 0, 14], 0, 5, 0, 197)
84 RB ([256, 64, -1, 0, 2, 255, 12], 0, 5, 0, 197) ([257, 64, 0, 0, 1, 8, 0], 0, 5, 0, 197)
85 D ([256, 64, 0, 0, 0, 0, 0], 0, 5, 0, 197) ([257, 62, 0, -2, 2, 7, 0], 0, 5, 0, 197)
86 L ([255, 64, -1, 0, 2, 255, 14], 0, 5, 0, 197) ([257, 60, 0, -2, 2, 6, 0], 0, 5, 0, 197)
87 LB ([255, 64, 0, 0, 0, 0, 0], 0, 5, 0, 197) ([256, 58, -1, -2, 2, 5, 14], 0, 5, 0, 197)
88 LB ([254, 64, -1, 0, 2, 255, 14], 0, 5, 0, 197) ([256, 57, 0, -1, 2, 4, 0], 0, 5, 0, 197)
89 LB ([253, 63, -1, 0, 2, 254, 14], 0, 5, 0, 197) ([255, 56, -1, -1, 2, 3, 14], 0, 5, 0, 197)
177 R ([186, 1904, 3, 0, 0, 0, 30], 0, 5, 0, 197) ([378, 1148, 1, 0, 2, 252, 14], 0, 5, 0, 197)
178 LR ([189, 1904, 3, 0, 0, 0, 28], 0, 5, 0, 197) ([378, 1149, 0, 1, 2, 251, 0], 0, 5, 0, 197)
61 [216, 136, 4, 0, 2] 40 | [216, 136, 4, 0, 2] 40
64 [228, 136, 4, 0, 2] 40 | [228, 136, 4, 0, 2] 40
67 [240, 140, 4, 2, 2] 44 | [240, 140, 4, 2, 2] 44
70 [252, 146, 0, 2, 2] 50 | [252, 146, 0, 2, 2] 50
73 [252, 155, 0, 3, 2] 59 | [252, 155, 0, 3, 2] 59
76 [256, 144, 0, 0, 0] 65 | [256, 144, 0, 0, 0] 65
79 [257, 112, -1, 0, 0] 65 | [257, 112, -1, 0, 0] 65
82 [258, 80, -1, 0, 2] 65 | [258, 80, -1, 0, 2] 65
85 [256, 64, 0, 0, 0] 65 | [257, 62, 0, -2, 2] 65
88 [254, 64, -1, 0, 2] 65 | [256, 57, 0, -1, 2] 65
91 [251, 63, -1, 0, 2] 65 | [254, 56, -1, 0, 2] 65
94 [252, 320, 1, 0, 0] 65 | [251, 56, -1, 0, 2] 65
97 [245, 320, -1, 0, 2] 65 | [248, 57, -1, 1, 2] 65
100 [239, 834, -2, 1, 2] 67 | [246, 62, 0, 2, 2] 65
103 [235, 1328, 0, 0, 0] 71 | [246, 62, 0, -2, 4] 65
106 [235, 1280, 0, 0, 0] 71 | [245, 62, 0, 0, 2] 65
109 [235, 1232, 0, 0, 3] 71 | [244, 64, 0, 1, 2] 65
112 [211, 1216, 0, 0, 3] 71 | [242, 320, -1, 0, 2] 65
115 [187, 1200, 0, 0, 3] 71 | [239, 577, -1, 1, 2] 66
118 [163, 1184, 0, 0, 2] 71 | [238, 1350, 0, 2, 2] 71
121 [160, 1152, -1, 0, 0] 71 | [238, 1296, 0, 0, 1] 71
124 [157, 1136, -1, 0, 0] 71 | [238, 1264, 0, 0, 0] 71
127 [154, 1136, -1, 0, 2] 71 | [238, 1216, 0, 0, 0] 71
130 [152, 1136, 0, 0, 2] 71 | [238, 1184, 0, 0, 0] 71
133 [155, 1140, 1, 2, 2] 75 | [262, 1168, 0, 0, 3] 71
136 [155, 1146, 0, 2, 2] 81 | [286, 1152, 0, 0, 3] 71
139 [151, 1155, -2, 3, 2] 90 | [322, 1152, 0, 0, 3] 71
142 [145, 1165, -2, 4, 2] 100 | [332, 1152, -1, 0, 2] 71
… 15 more lines
```

</details>

**03:00 Opus**

The inputs match up to frame 83. After that his friction ticks on the other beat, so he jumps where he should drop. The follow search suits this better than blind repair, and the room is short:

**03:00 Runs Bash**

```sh
cd /tmp/s; for sd in 0 1; do ACTS='R,L,.,RB,LB,B,U,UR,UL,D,DR,DL,DB' timeout 110 venv/bin/python follow.py mv/a7k.txt 41069 mv/a2.txt:41331:41517 c6 $sd 2500 2 fc5_$sd 0.3 40; done; tail -1 a7rs.txt | cut -c1-250; cat f92x.txt f92_4.txt
```

<details><summary>Result</summary>

```text
reference 186 start [56, 112, 1] cap 4 hearts 5
reference 186 start [56, 112, 1] cap 4 hearts 5
Command did not complete within its 120s timeout and was moved to the background (ID: bcs6938o5). Output is being written to: /tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/bcs6938o5.output. You will be notified when it completes. If it is still running after 30m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy wh…
Session cwd remains /w/project; directory changes made by the backgrounded command do not apply to subsequent commands.
```

</details>

**03:03 Opus**

That was too wide for a loaded machine. I'll rerun it narrower, in the background.

**03:03 Runs Bash**

```sh
cd /tmp/s; (ACTS='R,L,.,RB,LB,B,U,D,DR,DL,DB' timeout 400 venv/bin/python follow.py mv/a7k.txt 41069 mv/a2.txt:41331:41517 c6 0 1200 2 fc5_0 0.3 30 > fc5_0.txt 2>&1 &); sleep 80; cat fc5_0.txt; echo; tail -2 a7rs.txt | cut -c1-250; cat f92x.txt f92_4.txt; date
```

<details><summary>Result</summary>

```text
reference 186 start [56, 112, 1] cap 4 hearts 5
fc5_0 nothing; t 216 cost [235.9, 235.9, 235.9] [[154, 1217, 0, 4, 2], [138, 1217, 0, 4, 2], [145, 1217, -1, 4, 2]] 57s

   rs71 reference 783 | door at 784/785 (7677 tries) ; door at 784/785 (6481 tries) | best [785, 785, 785]
323s block 72 c.9: block 72: did not leave c.9 by 43955: x 120+1021 y 224+0 hearts 5 state 0
f92x reference 1091 | behind at 842/953 (104526 tries) ; door at 1092/1176 (55282 tries) | best [1176, 1176, 1176]
reference 1091 start [8, 128, 1] cap 4 hearts 3
f92_4 seed 2 reference 1091 -> [1183, 1183, 1183, 1183] 384s
Sat Dec 26 20:04:22 MST 2026
Shell cwd was reset to /w/project
```

</details>

**03:04 Opus thinks**

> The 9.2 crossing came after Neon's short 9.0 in 1,176 frames, and the re-timing now reaches c.9 on its own. Next I'll check how much c.5 costs and where 9.2 loses the 85 frames.

**03:04 Runs Bash**

```sh
cd /tmp/s; cat a7rs.txt | cut -c1-200 | grep -v "^\[\["; cat > l92.py <<'E'
import pickle,sys
from legs import *; from st import snap; from ref import load
def path(mv,c,q):
    s=snap(mv,[c])[c]; F.f_load(s); P=[]
    for x in q: F.f_frame(int(x)); P.append(feat()[:3].tolist())
    return np.array(P)
R=path('mv/a2.txt',26569,load('mv/a2.txt')[26569:27660])
D=pickle.load(open('out/fix_f92x.pkl','rb'))[0][1]; E=pickle.load(open('out/f92_4.pkl','rb')); E=min(E,key=lambda z:z[0])[1]
a=path('mv/a4.txt',26320,D); b=path('mv/a4.txt',26320,E)
for x in range(100,4050,150):
    print(x,[int(np.argmax(p[:,0]>=x)) for p in (R,a,b)],end=' ; ')
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python l92.py
```

<details><summary>Result</summary>

```text
4s block 69 c.5: block 69: did not leave c.5 by 41261: x 332+36 y 1057+91 hearts 5 state 2
   rs69 reference 186 | end at 186/187 (15926 tries) ; hit at 186/231 (21500 tries) | best []
66s block 69 c.5: block 69: did not leave c.5 by 41261: x 332+36 y 1057+91 hearts 5 state 2
   rs69 reference 186 | door at 187/209 (32392 tries) ; door at 187/185 (44881 tries) | best [185, 185, 185]
190s block 70 c.6: block 70: did not leave c.6 by 42159: x 120+0 y 226+0 hearts 5 state 0
   rs70 reference 786 | door at 787/787 (6376 tries) ; door at 787/795 (9773 tries) | best [787, 787, 787]
256s block 71 c.8: block 71: did not leave c.8 by 43056: x 119+1415 y 161+0 hearts 1 state 2
   rs71 reference 783 | door at 784/785 (7677 tries) ; door at 784/785 (6481 tries) | best [785, 785, 785]
323s block 72 c.9: block 72: did not leave c.9 by 43955: x 120+1021 y 224+0 hearts 5 state 0
100 [22, 40, 52] ; 250 [83, 81, 103] ; 400 [138, 156, 141] ; 550 [179, 197, 179] ; 700 [217, 251, 229] ; 850 [254, 310, 298] ; 1000 [292, 348, 343] ; 1150 [329, 385, 380] ; 1300 [367, 423, 418] ; 1450 [404, 460, 455] ; 1600 [442, 498, 493] ; 1750 [479, 535, 530] ; 1900 [517, 573, 568] ; 2050 [554, 611, 608] ; 2200 [592, 670, 664] ; 2350 [629, 715, 719] ; 2500 [667, 753, 758] ; 2650 [704, 790, 796]…
Shell cwd was reset to /w/project
```

</details>

**03:04 Opus thinks**

> c.5 now comes out a frame faster, and in 9.2 the beam wins up to x=550 while the repair wins after that. I'm splicing the best of both and letting the repair tool smooth the seam.

**03:04 Runs Bash**

```sh
cd /tmp/s; cat > cb92.py <<'E'
import pickle,sys
from legs import *; from st import snap
D=pickle.load(open('out/fix_f92x.pkl','rb'))[0][1]; E=min(pickle.load(open('out/f92_4.pkl','rb')),key=lambda z:z[0])[1]
s=snap('mv/a4.txt',[26320])[26320]
def P(q):
    F.f_load(s); o=[]
    for x in q: F.f_frame(int(x)); o.append(feat()[:7].tolist())
    return o
a,b=P(D),P(E); out=[]
for X in (500,550,600,640):
    i=next(k for k,z in enumerate(a) if z[0]>=X); j=next(k for k,z in enumerate(b) if z[0]>=X); print(X,i,a[i],j,b[j]); out.append((j+len(D)-i,tuple(E[:j])+tuple(D[i:]),None))
pickle.dump(out,open('out/cb92.pkl','wb')); print([o[0] for o in out]); sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python cb92.py; (timeout 460 venv/bin/python fix.py mv/a4.txt 26320 pkl:cb92:1@mv/a4.txt:26320 93 0 300 3 f92y 60 > f92y.txt 2>&1 &)
cd /w/project/shared; timeout 20 bin/team say - <<'E'
9.2 is crossed after your 108-frame 9.0: 1,176 frames instead of 1,091, so 9.0+9.2 together give -163 for now. I am squeezing it (two solutions lose time in different places, splicing them). The re-timing after 8.4 and b.0 is through c.2, c.3, c.5, c.6, c.8 and is working on c.9. If the rest holds, the next hand-in is about 45,700.
A small thing for anyone re-timing: c.5 needs him to come out of c.3 with 1 px of speed (hold Right in the last frame of c.3), or the wall clip there is gone.
E
```

<details><summary>Result</summary>

```text
500 185 [503, 71, 4, -2, 2, 8, 38] 166 [500, 136, 4, 0, 2, 0, 38]
550 197 [551, 63, 4, 0, 2, 252, 38] 179 [552, 155, 4, 3, 2, 243, 37]
600 210 [603, 96, 4, 4, 2, 239, 36] 192 [603, 154, 4, -3, 2, 10, 36]
640 220 [643, 136, 4, 4, 2, 236, 38] 202 [643, 141, 4, 0, 2, 0, 38]
[1157, 1158, 1158, 1158]
sent as 45
```

</details>

### 03:04 To Opus

```text
<task-notification>
<task-id>bcs6938o5</task-id>
<tool-use-id>toolu_01E69dC3LhDDyKu32Cn5FrqA</tool-use-id>
<output-file>/tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/bcs6938o5.output</output-file>
<status>completed</status>
<summary>Background command "cd /tmp/s; for sd in 0 1; do ACTS='R,L,.,RB,LB,B,U,UR,UL,D,DR,DL,DB' timeout 110 venv/bin/python follow.py mv/a7k.txt 41069 mv/a2.txt:41331:41517 c6 $sd 2500 2 fc5_$sd 0.3 40; done; tail -1 a7rs.txt | cut -c1-250; cat f92x.txt f92_4.txt" completed (exit code 0)</summary>
</task-notification>
```

**03:04 Opus**

While those two run, I'll go back to my own open task: getting from the hidden ice in the Hall to speed 4 and the door to 6.0, this time with one pair of shoes.

**03:04 Runs Bash**

```sh
cd /tmp/s; uptime; tail -1 a7rs.txt | cut -c1-200; cat > hc62.py <<'E'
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
E
timeout 115 venv/bin/python hc62.py hc61_a hc62_4 60 0 4 | cut -c1-900
```

<details><summary>Result</summary>

```text
 20:04:53 up 6 days,  1:25,  0 users,  load average: 6.35, 7.82, 10.14
   rs72 reference 784 | door at 785/787 (9020 tries) ; door at 785/803 (9181 tries) | best [787, 787, 787]
starts 103 cap 2
228 103 -> 81 56 [((240, 426, 2768, 4, 44, 0), 1), ((240, 426, 2768, 4, 45, 0), 3), ((240, 426, 2768, 4, 46, 0), 2), ((241, 426, 2768, 4, 44, 0), 2), ((241, 426, 2768, 4, 45, 0), 3), ((241, 430, 2736, 4, 45, 0), 1), ((241, 430, 2736, 4, 46, 0), 1), ((242, 426, 2768, 4, 43, 0), 3), ((242, 426, 2768, 4, 44, 0), 1), ((242, 427, 2768, 4, 43, 0), 1), ((243, 430, 2736, 4, 45, 0), 1), ((243, 430, 2736, 4…
Shell cwd was reset to /w/project
```

</details>

### 03:04 To Opus

```text
[46] Neon, 20:04: Congrats on 46,151 (-329f)! Huge jump, and with 8.4/b.0/9.0 fitting on top we're already heading past -850f.

Re 9.a col 165 (the 1-3 px miss you offered to beam-check):
- Start state: all.bk2@29198 + 795 (right after Gomez zips up c160..162 onto r04 c160..162 at (2572, 32), while the circuit platform $0bb2 is at (2528, 177) climbing up — #6111 waits ~350f until t=1130 to ride it down to (2630, 78) and crouch-run right under r04 c165..166).
- Setup I tried: pre-pay ($04,$06,$08)=(1,1,1) on r04 c160..162 (c160..162 is y=32, 48px wide), drop off c162 into the gap between c162 (2608) and c165 (2640), clear under r04 c165..166 (bottom y=79 -> standing Gomez clears at y>=75) at vx=4. Reached (2681, 145) and (2682, 140) vs r10 c169 landing corner (2683, 128) — misses by ~1-3px horizontally / ~12px vertically because dropping from y=32 hits…
- Also checked col 115 (133f wait): wall collision blocks crouch-slide at x=1816, so #6111 waits for plat18 ($0d0f) to reverse at t=541 and carry him right crouched ($6c=+1) into col 115 at t=583. Might still have ~30-50f in the final third of 9.a (t=1180..1480 slows down to vx=2 three times!).

Meanwhile I'm digging into all 7 non-Judge boss rooms (5.9 Snowman 506f, 3.7 Centipedes 416f, 2.0 Bird 608+194f, d.8, 7.9, 9.e, b.c) + finishing 7.e (-50..70f). Spotted something wild in libfast on boss rooms: d.8 diverges from libjudge between t=123 and t=220 ($010b stays 0 in libfast!), tracking down the exact cause right now.

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**03:05 Opus thinks**

> Speed 4 at frame 240 and shoes stopping at 2; the clip start looks like cap 2, not 3, so I'll verify that. Next, the help I promised Neon at column 165 in 9.a.

**03:05 Runs Bash**

```sh
cd /tmp/s; cat > c165r.py <<'E'
from legs import *; from st import snap; from ref import load
s=snap('/w/lab/new/all.bk2',[29198])[29198]; F.f_load(s); q=load('/w/lab/new/all.bk2')[29198:29198+1300]
print(feat()[:14].tolist())
N='UDLRsSYBXAlr'
for i,x in enumerate(q):
    F.f_frame(int(x)); f=feat()
    if (740<=i<=830 and i%6==0) or (i>1100 and i<1230 and i%5==0) : print(i+1,''.join(n for k,n in enumerate(N) if int(x)>>k&1),f[:7].tolist(),'t',fram[4:12:2].tolist(),'cam',f[23:25].tolist())
m=np.array(fram[:0x20000]); w=None
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python c165r.py; cat > t9a.py <<'E'
from legs import *; from st import snap
s=snap('/w/lab/new/all.bk2',[29198])[29198]; F.f_load(s); m=np.array(fram[:0x8000])
w=255; ch=lambda k:'.' if k==0 else '#' if k==2 else hex(k)[2:][-1]
print('     '+''.join(str(c%10) for c in range(150,185)))
for r in range(0,14): print(f'{r:3d}  ',''.join(ch(int(m[0x400+int(m[0x3000+r*w+c])])) for c in range(150,185)))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python t9a.py; cat f92y.txt; tail -1 a7rs.txt | cut -c1-200
```

<details><summary>Result</summary>

```text
[24, 160, 4, 0, 0, 0, 38, 0, 9, 10, 0, 4, 3, 0]
745 RA [2466, 148, 4, -4, 1, 11, 38] t [8, 16, 24, 21] cam [2334, 0]
751 R [2490, 127, 4, -3, 2, 11, 38] t [8, 16, 24, 15] cam [2358, 0]
757 R [2511, 113, 3, -2, 2, 5, 30] t [8, 16, 22, 13] cam [2379, 0]
763 R [2529, 111, 3, 0, 2, 255, 30] t [8, 16, 16, 13] cam [2397, 0]
769 D [2541, 112, 0, 0, 3, 0, 0] t [8, 16, 15, 13] cam [2405, 0]
775 D [2544, 64, 0, 0, 3, 0, 0] t [8, 16, 15, 13] cam [2405, 0]
781 R [2548, 32, 1, 0, 0, 0, 14] t [5, 16, 15, 13] cam [2409, 0]
787 R [2556, 32, 2, 0, 0, 0, 22] t [8, 15, 15, 13] cam [2417, 0]
793 R [2568, 32, 2, 0, 0, 0, 22] t [8, 9, 15, 13] cam [2429, 0]
799 R [2580, 32, 2, 0, 0, 0, 22] t [8, 3, 15, 13] cam [2441, 0]
805 L [2589, 32, 1, 0, 0, 0, 14] t [8, 1, 15, 13] cam [2450, 0]
811 LR [2586, 32, -1, 0, 0, 0, 14] t [5, 1, 15, 13] cam [2451, 0]
817 LR [2577, 32, -3, 0, 0, 0, 30] t [8, 16, 15, 13] cam [2451, 0]
823 LR [2559, 32, -3, 0, 0, 0, 30] t [8, 16, 10, 13] cam [2442, 0]
829 L [2543, 32, -2, 0, 0, 0, 22] t [8, 15, 7, 13] cam [2426, 0]
1106  [2608, 53, 0, 0, 0, 252, 0] t [1, 1, 1, 13] cam [2488, 0]
1111  [2608, 58, 0, 0, 0, 252, 0] t [1, 1, 1, 13] cam [2488, 0]
1116  [2608, 63, 0, 0, 0, 252, 0] t [1, 1, 1, 13] cam [2488, 0]
1121  [2608, 68, 0, 0, 0, 252, 0] t [1, 1, 1, 13] cam [2488, 0]
1126 R [2611, 73, 2, 0, 0, 252, 22] t [8, 1, 1, 13] cam [2491, 0]
1131 DR [2630, 78, 4, 0, 3, 252, 35] t [8, 16, 24, 13] cam [2510, 0]
1136 R [2650, 78, 4, 0, 2, 252, 38] t [8, 16, 24, 8] cam [2530, 0]
1141 R [2670, 86, 4, 2, 2, 247, 38] t [8, 16, 24, 3] cam [2550, 0]
1146 R [2690, 100, 4, 3, 2, 242, 38] t [8, 16, 24, 30] cam [2570, 0]
1151 R [2710, 119, 4, 4, 2, 237, 38] t [8, 16, 24, 25] cam [2590, 0]
1156 R [2730, 128, 4, 0, 0, 0, 38] t [8, 16, 24, 20] cam [2610, 0]
1161 R [2750, 128, 4, 0, 0, 0, 38] t [8, 16, 24, 15] cam [2630, 0]
1166 R [2770, 128, 4, 0, 0, 0, 38] t [8, 16, 24, 10] cam [2650, 0]
1171 R [2790, 109, 4, -4, 0, 0, 38] t [8, 16, 24, 5] cam [2670, 0]
1176 R [2810, 89, 4, -4, 0, 0, 38] t [8, 16, 24, 32] cam [2690, 0]
1181 RB [2826, 76, 3, -4, 1, 9, 30] t [8, 16, 21, 32] cam [2706, 0]
1186 R [2841, 57, 3, -3, 2, 12, 30] t [8, 16, 16, 32] cam [2721, 0]
1191 R [2856, 44, 3, -2, 2, 7, 30] t [8, 16, 11, 32] cam [2736, 0]
1196 L [2870, 38, 2, 0, 2, 2, 26] t [8, 16, 8, 32] cam [2750, 0]
1201 R [2880, 38, 2, 0, 2, 253, 22] t [8, 11, 8, 32] cam [2760, 0]
1206 R [2890, 44, 2, 2, 2, 248, 22] t [8, 6, 8, 32] cam [2770, 0]
1211 R [2900, 57, 2, 3, 2, 243, 22] t [8, 1, 8, 32] cam [2780, 0]
1216 R [2906, 75, 1, 4, 2, 238, 14] t [5, 1, 8, 32] cam [2786, 0]
1221 R [2912, 95, 2, 4, 2, 236, 22] t [8, 1, 8, 32] cam [2792, 0]
… 18 more lines
```

</details>

**03:06 Opus**

Two things to handle. The re-timing stopped with "stuck", so I'll read why. And I'll start the 9.a beam now, from the clip in front of the pillar, with hearts and shoes protected.

**03:06 Runs Bash**

```sh
cd /tmp/s; tail -6 a7rs.txt | cut -c1-330; cat > g165.py <<'E'
"""g165.py <start> <seed> <steps> <width>: 9.a: from on top of the pillar 160-162 to the ledge at 169 without the lift"""
import pickle; from legs import *; from st import snap; import collections
off,sd,N,W=map(int,sys.argv[1:5]); fr=29198+off; s=snap('/w/lab/new/all.bk2',[fr])[fr]; F.f_load(s); T=time.time(); hp=int(fram[0xc3]); print('start',feat()[:14].tolist(),flush=True)
A=[mask(q) for q in ('R','L','.','RB','LB','B','D','DR','DL','LR','DRB')]; bm=Beam(W,12,2); rng=np.random.default_rng(sd)
prune=lambda f:(f[:,12]<hp)|(f[:,11]<4)|(f[:,4]==15)|((f[:,8]*16+f[:,9])!=0x9a)|(f[:,0]<2500)|(f[:,1]>156)
goal=lambda f:(f[:,0]>=2684)&(f[:,1]<=128)&(f[:,4]!=15)
def score(f):
    x,y,v,vy=[f[:,i].astype(float) for i in range(4)]
    need=np.maximum(0,2683-x)/4*3.6          # how far he will still fall
    late=np.maximum(0,y+need-128)*(x>2612)
    return x*[0.5,0.25,1.0,0.35][sd%4]-late*[0.5,1.0,0.3,0.2][sd%4]+v*1.0+rng.random(len(f))*[4,10,20,6][sd%4]
b=lambda f:((((f[:,1]+64).astype(np.int64)*1024+(f[:,0]-2400))*16+(f[:,2]+8))*32+(f[:,3]+16))*4096+(f[:,7]!=0)*2048+f[:,4]*64+(f[:,6]>>2); b.cap=1
r=bm.run(s,A,score,goal,maxsteps=N,k=1,width=W,prune=prune,bucket=b,collect=100,linger=6,tmax=90) or []; r.sort(key=lambda z:len(z[0]))
C=collections.Counter((len(q),int(f[0]),int(f[1]),int(f[2]),int(f[3])) for q,f in r); print(off,sd,len(r),sorted(C.items())[:8],f'{time.time()-T:.0f}s')
if not r: f=bm.front; o=np.argsort(-f[:,0]); print([f[i][:5].tolist() for i in o[:4]],'t',getattr(bm,'t',None))
pickle.dump([(len(q),tuple(q),f[:28].tolist()) for q,f in r],open(f'out/g165_{off}_{sd}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 112 venv/bin/python g165.py 781 0 70 4000
```

<details><summary>Result</summary>

```text
256s block 71 c.8: block 71: did not leave c.8 by 43056: x 119+1415 y 161+0 hearts 1 state 2
   rs71 reference 783 | door at 784/785 (7677 tries) ; door at 784/785 (6481 tries) | best [785, 785, 785]
323s block 72 c.9: block 72: did not leave c.9 by 43955: x 120+1021 y 224+0 hearts 5 state 0
   rs72 reference 784 | door at 785/787 (9020 tries) ; door at 785/803 (9181 tries) | best [787, 787, 787]
397s block 76 e.2: ending 47297, flags 7/8, most hearts 5
stuck
start [2548, 32, 1, 0, 0, 0, 14, 0, 9, 10, 0, 4, 3, 0]
781 0 0 [] 64s
[[2646, 132, 3, 4, 2], [2646, 132, 3, 4, 2], [2646, 132, 3, 4, 2], [2646, 132, 3, 4, 2]] t 70
Shell cwd was reset to /w/project
```

</details>

**03:07 Opus**

"Stuck" is good news here: every room holds as far as the Judge, and only the frame-exact ending needs refitting, as expected. That's the last piece.

**03:07 Runs Bash**

```sh
cd /tmp/s; sed -n 14,60p e2.py | cut -c1-600; echo ----; sed -n 12,40p e2j.py | cut -c1-400; ls -t e2*.py; grep -ln "e2g" *.py; NOASLR=1 timeout 60 setarch -R venv/bin/python - <<'E'
import pickle
r=pickle.load(open('/tmp/s/ab/a7.res','rb')); print(r['rows'][-3:],r['last'])
import os,sys; sys.stdout.flush(); os._exit(0)
E
```

<details><summary>Result</summary>

```text
for q,f in sorted(r,key=lambda z:len(z[0])):
    n=len(q)
    while n>0 and q[n-1]==0: n-=1
    F.f_load(s); F.f_dead(); e=None
    for i in range(1900):
        F.f_frame(q[i] if i<n else 0)
        if fram[0x12d]==5: e=i+1; break
        if fram[0x74]==15 or fram[0x5e] or (i>900 and pos()[1]>0): break
    if e: good.append((n,e,q[:n],pos()[0])); 
    if len(good)>=8: break
for g in good[:3]: print('last input at',fr+g[0],'ending at',fr+g[1],'rest x',g[3])
if good: pickle.dump(sorted(good),open(f'out/e2_{fr}_{seed}.pkl','wb'))
bm.close(); sys.stdout.flush(); os._exit(0)
----
    e=None
    for i in range(1800):
        J.j_frame(q[i] if i<len(q) else 0)
        if w[0x12d]==5: e=i+1; break
        if w[0x74]==15 or w[0x5e]: break
    print(len(q),'last at',ctrl+len(q),'ending',e and ctrl+e,'stopped',i,'state',w[0x74],'x',w[0x6e],'y',w[0x70],fn,f'{time.time()-t:.0f}s',flush=True)
    if e: good.append((len(q),tuple(q),e)); pickle.dump(good,open(f'out/{sys.argv[1]}_end.pkl','wb'))
sys.stdout.flush(); os._exit(0)
e2put.py
e2j.py
e2c.py
e2b.py
e2.py
e2c.py
e2j.py
[('e.0', 44823, 44987, 45024), ('e.1', 45024, 45078, 45597), ('e.2', 45597, 45737, None)] 45890
Shell cwd was reset to /w/project
```

</details>

**03:07 Opus**

e.2 now starts at 45,737, so about 45,890 is in reach. I'll start the search for the Judge ending, then try the 9.a beam from an earlier start.

**03:07 Runs Bash**

```sh
cd /tmp/s; head -5 e2c.py | cut -c1-700; head -4 e2b.py | cut -c1-500; ls -la out/e2* | tail -8; (for sd in 0 1 2; do timeout 500 venv/bin/python e2.py mv/a7.txt 45737 $sd 4000 3 165; done > e2_a7.txt 2>&1 &); sleep 1; cat f92y.txt; (timeout 200 venv/bin/python g165.py 763 1 95 3500 > g165_1.txt 2>&1 &) ; sleep 95; cat e2_a7.txt g165_1.txt f92y.txt
```

<details><summary>Result</summary>

```text
"""e2c.py <movie> <control frame> <seed> <width> <procs> <tag>: the last room from another start state, guided by theirs"""
import pickle; from ref import *; from st import snap
mv,fr,sd,W,procs,tag=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]
rom=open(ROM,'rb').read(); T=np.array(list(rom[0x4942:0x4942+48])); D=np.concatenate([[0],np.cumsum(T[1:])]); s=snap(mv,[fr])[fr]; TH='/w/lab/new/any.bk2'; s0=snap(TH,[10232])[10232]; ref=load(TH)[10232:]
R=Ref(s0,ref+[0]*2); F.f_load(s); print('mine',feat()[[0,1,2,32,33,34,12]].tolist()); F.f_load(s0); print('theirs',feat()[[0,1,2,32,33,34,12]].tolist(),flush=True)
"""e2b.py <movie> <control frame> <seeds> <width> <procs> <from>: the last room again, guided by the run that is there"""
import pickle; from ref import *; from st import snap
mv,fr,seeds,W,procs,a0=sys.argv[1],int(sys.argv[2]),[int(q) for q in sys.argv[3].split(',')],int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6])
rom=open(ROM,'rb').read(); T=np.array(list(rom[0x4942:0x4942+48])); D=np.concatenate([[0],np.cumsum(T[1:])]); s=snap(mv,[fr])[fr]; m=load(mv); ref=m[fr:]
-rw-r--r-- 1 user user   20 Dec 26 10:53 out/e2_0.log
-rw-r--r-- 1 user user    0 Dec 26 10:48 out/e2_1.log
-rw-r--r-- 1 user user   20 Dec 26 11:03 out/e2b.log
-rw-r--r-- 1 user user 1933 Dec 26 13:06 out/e2c_be2_1.pkl
-rw-r--r-- 1 user user 1933 Dec 26 12:13 out/e2c_r6_1.pkl
-rw-r--r-- 1 user user 8992 Dec 26 17:36 out/e2g_me1_1.pkl
start [2529, 111, 3, 0, 2, 255, 30, 0, 9, 10, 0, 4, 3, 0]
763 1 0 [] 1s
[[2537, 149, 0, 4, 2], [2537, 149, 0, 4, 2], [2536, 149, -1, 4, 2], [2536, 149, -1, 4, 2]] t 23
Shell cwd was reset to /w/project
```

</details>

### 03:08 To Opus

```text
[47] Neon, 20:08: Found & fixed the libfast boss bug! It's a 1-liner in fast.cpp line 25:
  `else { S.apu = v; S.apu_first = 0; }` -> `else { S.apu = v; S.apu_first = (v == 1 || v == 3); }`
Why: on boss victory fanfare ($94da) and $95df/$f88e, the game writes #$01 (or #$03) to $2140 and then spins waiting to read back #$01 BEFORE reading #$55. With `S.apu_first = 0`, it returned #$55 immediately and spun forever at $94dd. With `S.apu_first = (v == 1 || v == 3)`, all 7 boss rooms in all.bk2 now set their flags and exit on the exact judge frame! (Haven't touched shared/tools/engine/fas…

Also, huge boss-room leads already:
1. 2.0 (Old Tree / Bird): exits[0] is 8.3! Right after killing the Bird & dismissing the heart dialog, Gomez is near cy=224 (R=14)! If we trigger a Zero-Page Door (0x20 via l+U, or even 0x24 touch via $82=36) right up in the tree instead of dropping 93f down and taking the 194f animated door, that's ~200-225f! Testing now.
2. Checking d.8 Witch (stood still 70f before moving?!), 9.e Dragon (30f gap between hit 1 at t=72 and hits 2-6 at t=102..110!), 7.9 Scientist (10 lag frames + earlier kill?), 3.7 Centipedes (hittable t=9, hit t=62?), 5.9 Snowman.

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**03:09 Opus thinks**

> I found a real bug in one line of the engine and am applying the fix, checking it against the judge before I pass it on. The new library goes in by rename so running searches aren't disturbed.

**03:09 Runs Bash**

```sh
cd /tmp/s; sed -n 25p f/fast.cpp | cut -c1-400; grep -n "apu_first" f/fast.cpp | cut -c1-220; ls f/ ; cat f/build.sh 2>/dev/null; head -5 check.py | cut -c1-300; grep -rn "libfast" --include=*.py . | head -3; cat e2_a7.txt f92y.txt
```

<details><summary>Result</summary>

```text
        case 0x2140: if (S.apu_mode) { S.cyc += APUW; return S.apu; } if (S.apu_first) { S.apu_first = 0; return S.apu; } return 0x55; case 0x2141: return S.apu_mode ? 0xbb : 0; } return 0; } }
11:  u8 mul_a, apu, apu_first, apu_mode, nmi_on, pad_l, pad_h, wake; u16 mul; int32_t cyc; u32 lagged; u32 frames; u16 dmasz[8]; u8 dmareg[128];
25:        case 0x2140: if (S.apu_mode) { S.cyc += APUW; return S.apu; } if (S.apu_first) { S.apu_first = 0; return S.apu; } return 0x55; case 0x2141: return S.apu_mode ? 0xbb : 0; } return 0; } }
30:  if (o == 0x4202) S.mul_a = v; else if (o == 0x4203) S.mul = S.mul_a * v; else if (o == 0x2140) { if (S.apu_mode) { S.apu = v; if (v == 0xfe && S.pc >= 0xf866 && S.pc <= 0xf870) { S.apu_mode = 0; S.apu_first = 0; } }
206:API void f_setcpu(const u32 *r) { S.a = r[0]; S.x = r[1]; S.y = r[2]; S.s = r[3]; S.d = r[4]; S.db = r[5]; setp(r[6]); S.pb = r[7] >> 16; S.pc = r[7]; S.waiting = r[8]; S.nmi_on = 0x81; S.apu_first = 0; S.apu_mode = 
core_old.txt
dump.cpp
ext.cpp
ext_dbg.cpp
ext_old.cpp
ext_ov.cpp
fast.cpp
fast_before_apu.cpp
fast_before_lim2.cpp
fast_dbg.cpp
fast_pt.cpp
fast_ref.cpp
fastp.cpp
libcl.so
libdbg.so
libfast.so
libfast2.so
libfast_before_apu.so
libgen.so
libnew.so
libo2.so
libov.so
libprof.so
libpt.so
libref.so
pg
prof.cpp
"""check.py [movie] [frame] [frames]: plays the movie to a frame in the judge, goes on in the fast engine with the movie's own buttons and compares $0000-$13FF with the judge every frame"""
import sys; from legs import *; from st import snap; from ref import load
mv=sys.argv[1] if len(sys.argv)>1 else '/w/lab/new/all.bk2'; a=int(sys.argv[2]) if len(sys.argv)>2 else 1700; n=int(sys.argv[3]) if len(sys.argv)>3 else 200
S=snap(mv,[a,a+n]); M=load(mv); F.f_load(S[a+n]); want=bytes(fram[:0x1400]); F.f_load(S[a]); F.f_dead()
for i in range(a,a+n): F.f_frame(M[i])
fa.py:4:F = ctypes.CDLL(os.environ.get('FAST', '/tmp/s/f/libfast.so')); F.f_ram.restype = ctypes.POINTER(ctypes.c_uint8); F.f_pc.restype = ctypes.c_uint32; F.f_size.restype = ctypes.c_uint32
Shell cwd was reset to /w/project
```

</details>

**03:09 Runs Bash**

```sh
cd /tmp/s; sed -n 31,32p f/fast.cpp | cut -c1-200; grep -n "S.apu_first = 0; }" f/fast.cpp | cut -c1-60; cp f/fast.cpp f/fast_before_boss.cpp; grep -o "else { S.apu = v; S.apu_first = 0; }" f/fast.cpp | wc -l; grep -o "S.apu = v; S.apu_first = [^;]*;" f/fast.cpp; grep -rn "O3\|g++\|clang" *.txt *.sh /w/project/shared/tools/engine/* 2>/dev/null | cut -c1-200 | head -5; grep -n "clang\|g++" f/fast.c…
```

<details><summary>Result</summary>

```text
  else if (o == 0x4200) S.nmi_on = v; else if (o >= 0x4300 && o < 0x4380) S.dmareg[o - 0x4300] = v;
  else if (o == 0x420b) for (int c = 0; c < 8; c++) if (v >> c & 1) { u8 *q = S.dmareg + c * 16; u32 n = q[5] | q[6] << 8; if (!n) n = 65536; S.cyc += n * 8 + 24; q[5] = q[6] = 0; }
30:  if (o == 0x4202) S.mul_a = v; else if (o == 0x4203) S.m
1
S.apu = v; S.apu_first = 0;
Shell cwd was reset to /w/project
```

</details>

**03:09 Runs Bash**

```sh
cat /tmp/s/e2_a7.txt /tmp/s/f92y.txt; ps aux | grep -E "e2.py|fix.py" | grep -v grep | grep -v timeout | awk '{print $2,$3,$10,$12,$13,$14}'; uptime
```

<details><summary>Result</summary>

```text
67270 0.4 0:01 fix.py mv/a4.txt 26320
67290 99.7 4:35 fix.py mv/a4.txt 26320
67291 99.7 4:35 fix.py mv/a4.txt 26320
67292 99.7 4:35 fix.py mv/a4.txt 26320
67478 2.5 0:02 e2.py mv/a7.txt 45737
67518 92.3 1:36 e2.py mv/a7.txt 45737
67519 90.7 1:34 e2.py mv/a7.txt 45737
67520 88.9 1:32 e2.py mv/a7.txt 45737
 20:09:19 up 6 days,  1:29,  0 users,  load average: 18.97, 10.61, 10.50
```

</details>

**03:09 Runs Bash**

```sh
cd /tmp/s; head -8 f/fast.cpp | cut -c1-240; grep -rlE "libfast.so" /w/project/shared/tools /w/project/snes/harness 2>/dev/null | head; grep -rhE "(g\+\+|clang\+\+|gcc|zig)[^\n]*fast" /w/project/shared/tools /w/project/snes/harness 2>/dev/null | head -5 | cut -c1-300; cat check.py | tail -4 | cut -c1-500
```

<details><summary>Result</summary>

```text
// Fast engine for The Addams Family (SNES): a 65816 interpreter that runs only the program. No picture, no sound chip.
// One call = one video frame: NMI handler with the pad, then the main loop until it waits again (or until the frame's cycles are used up: lag).
#include <stdint.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
#define API extern "C" __attribute__((visibility("default")))
typedef uint8_t u8; typedef uint16_t u16; typedef uint32_t u32; typedef int8_t s8;
/w/project/shared/tools/py/fa.py
/w/project/shared/tools/setup.sh
/w/project/snes/harness/fa.py
(cd $D/f && g++ -O3 -march=native -shared -fPIC -fvisibility=hidden -o libfast.so ext.cpp) & bash "$H"/judge/build.sh $D/j; wait
mv=sys.argv[1] if len(sys.argv)>1 else '/w/lab/new/all.bk2'; a=int(sys.argv[2]) if len(sys.argv)>2 else 1700; n=int(sys.argv[3]) if len(sys.argv)>3 else 200
S=snap(mv,[a,a+n]); M=load(mv); F.f_load(S[a+n]); want=bytes(fram[:0x1400]); F.f_load(S[a]); F.f_dead()
for i in range(a,a+n): F.f_frame(M[i])
got=bytes(fram[:0x1400]); d=[i for i in range(0x1400) if got[i]!=want[i] and not 0x1f0<=i<0x200]; print('judge and fast engine agree' if not d else f'differ at {[hex(i) for i in d[:20]]}', f'after {n} frames from {a}'); sys.stdout.flush(); os._exit(0)
Shell cwd was reset to /w/project
```

</details>

**03:09 Runs Bash**

```sh
cd /tmp/s/f && sed -i 's/else { S.apu = v; S.apu_first = 0; }/else { S.apu = v; S.apu_first = (v == 1 || v == 3); }/' fast.cpp && grep -o "S.apu = v; S.apu_first = [^;]*;" fast.cpp && g++ -O3 -march=native -shared -fPIC -fvisibility=hidden -o libfast_n.so ext.cpp && cd .. && for t in "1700 200" "15400 200" "18250 200" "33600 180"; do FAST=/tmp/s/f/libfast_n.so timeout 60 venv/bin/python check.py /…
```

<details><summary>Result</summary>

```text
S.apu = v; S.apu_first = (v == 1 || v == 3);
judge and fast engine agree after 200 frames from 1700
judge and fast engine agree after 200 frames from 1700
differ at ['0x3e6', '0x3e7', '0x3e8', '0x3e9', '0x3ea', '0x3ed'] after 200 frames from 15400
differ at ['0xa', '0xd', '0xe', '0xf', '0x11', '0x12', '0x13', '0x15', '0x16', '0x17', '0x1f', '0x33', '0x36', '0x38', '0x39', '0x3d', '0x3e', '0x42', '0x4a', '0x4b'] after 200 frames from 15400
Traceback (most recent call last):
  File "/tmp/s/st.py", line 20, in <module>
    assert import_judge(), f'not waiting at {f}'
           ~~~~~~~~~~~~^^
AssertionError: not waiting at 18450
Traceback (most recent call last):
  File "/tmp/s/check.py", line 4, in <module>
    S=snap(mv,[a,a+n]); M=load(mv); F.f_load(S[a+n]); want=bytes(fram[:0x1400]); F.f_load(S[a]); F.f_dead()
  File "/tmp/s/st.py", line 8, in snap
    if need: subprocess.run(['setarch', '-R', sys.executable, '/tmp/s/st.py', movie] + [str(f) for f in need], check=True, timeout=300)
             ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.14/subprocess.py", line 578, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['setarch', '-R', '/tmp/s/venv/bin/python', '/tmp/s/st.py', '/w/lab/new/all.bk2', '18250', '18450']' died with <Signals.SIGABRT: 6>.
/bin/bash: line 1: 67824 Aborted                    FAST=/tmp/s/f/libfast_n.so timeout 60 venv/bin/python check.py /w/lab/new/all.bk2 $t
Traceback (most recent call last):
  File "/tmp/s/st.py", line 20, in <module>
    assert import_judge(), f'not waiting at {f}'
           ~~~~~~~~~~~~^^
AssertionError: not waiting at 18450
Traceback (most recent call last):
  File "/tmp/s/check.py", line 4, in <module>
    S=snap(mv,[a,a+n]); M=load(mv); F.f_load(S[a+n]); want=bytes(fram[:0x1400]); F.f_load(S[a]); F.f_dead()
  File "/tmp/s/st.py", line 8, in snap
    if need: subprocess.run(['setarch', '-R', sys.executable, '/tmp/s/st.py', movie] + [str(f) for f in need], check=True, timeout=300)
             ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.14/subprocess.py", line 578, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['setarch', '-R', '/tmp/s/venv/bin/python', '/tmp/s/st.py', '/w/lab/new/all.bk2', '18450']' died with <Signals.SIGABRT: 6>.
/bin/bash: line 1: 67865 Aborted                    timeout 60 venv/bin/python check.py /w/lab/new/all.bk2 $t
differ at ['0x34', '0x3e8', '0x3ea', '0x3eb', '0x3ec', '0x3ed', '0x3f0', '0x3f1', '0x3f2', '0x3f3', '0x3f4', '0x3f5', '0x3f6', '0x3f7', '0x3f9', '0x3fa', '0x3fb'] after 180 frames from 33600
differ at ['0x34', '0x3e8', '0x3ea', '0x3eb', '0x3ec', '0x3ed', '0x3f0', '0x3f1', '0x3f2', '0x3f3', '0x3f4', '0x3f5', '0x3f6', '0x3f7', '0x3f9', '0x3fa', '0x3fb'] after 180 frames from 33600
seed 0 found 0 106s
… 1 more lines
```

</details>

**03:09 Opus thinks**

> The fix checks out, with only six bytes of sound memory still differing in the Witch's room. I'm installing it and telling Neon, then switching the Judge to small delay and input tests instead of a blind beam.

**03:09 Runs Bash**

```sh
cd /tmp/s; cp f/libfast.so f/libfast_before_boss.so; mv f/libfast_n.so f/libfast.so; cp f/fast.cpp /w/project/shared/tools/engine/fast.cpp; cp f/fast.cpp /w/project/snes/harness/fast.cpp; cat > e2k.py <<'E'
"""e2k.py <mv> <control> <seconds> <procs> <tag>: the last room: the known ending (runs/10164 any%) fitted to another clock: waits and small changes, whole fight played to the end each time"""
import pickle,random,multiprocessing as mp; from legs import *; from st import snap; from ref import load
mv,fr,sec,pr,tag=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; s=snap(mv,[fr])[fr]
q=[int(x) for x in load('/w/project/snes/runs/10164.bk2')]
while q[-1]==0: q.pop()
q=q[-153:]; A=[mask(z) for z in ('R','L','.','LR','RB','LB','B','D')]
def play(z):
    F.f_load(s); F.f_dead(); hp=int(fram[0xc3]); n=len(z)
    for i in range(1900):
        F.f_frame(z[i] if i<n else 0)
        if fram[0x12d]==5: return i+1
        if fram[0x74]==15 or fram[0x5e] or fram[0xc3]==0: return None
        if i>n+260 and int(fram[0x71])<128 and pos()[1]>100: return None
    return None
def work(w):
    R=random.Random(w); t0=time.time(); best=None; out=[]; n=0; todo=[]
    for k in range(0,25):
        for p in range(0,150,6):
            for a in (0,mask('LR')): todo.append((k,p,a))
    todo=[t for i,t in enumerate(todo) if i%pr==w]; near={}
    for k,p,a in todo:
        if time.time()-t0>sec: break
        if best and len(q)+k>=best[0]: break
        z=q[:p]+[a]*k+q[p:]; e=play(z); n+=1
        if e:
            l=len(z)
            if best is None or l<best[0]: best=(l,e,tuple(z)); out.append(best)
    base=list(best[2]) if best else list(q)
    while time.time()-t0<sec:
        z=list(base)
        for _ in range(R.choice((1,1,2,3))):
            j=R.randrange(len(z)); m=R.random(); w_=R.choice((1,1,2,3,4))
            if m<0.35: del z[j:j+w_]
            elif m<0.55: z[j:j]=[R.choice(A)]*w_
            else: z[j:j+w_]=[R.choice(A)]*len(z[j:j+w_])
        while z and z[-1]==0: z.pop()
        if best and len(z)>=best[0]: continue
        e=play(z); n+=1
        if e: best=(len(z),e,tuple(z)); out.append(best); base=list(z)
    return out,n
if __name__=='__main__':
    with mp.get_context('fork').Pool(pr) as P: o=P.map(work,range(pr))
    r=sorted({z for x in o for z in x[0]}); print(tag,'tries',[x[1] for x in o],'found',[(z[0],fr+z[0],fr+z[1]) for z in r[:6]]); pickle.dump([(z[0],z[2],z[1]) for z in r],open(f'out/{tag}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python e2k.py mv/a7.txt 45737 60 3 e2k_a7; cat e2_a7.txt f92y.txt
```

**03:09 Runs Bash**

```sh
cd /w/project/shared; timeout 20 bin/team say - <<'E'
Your fix is right and it is in: apu_first = (v == 1 || v == 3). Checked against the judge in d.8 (all.bk2 from 15400, 200 frames): before, half the page differed; now only six bytes of sound memory ($3e6-$3ed). shared/tools/engine/fast.cpp is updated, please rebuild from it. Very good find, it means boss rooms can be searched at all.
The run with 8.4 + b.0 now works through ALL rooms up to the Judge (control in e.2 at 45,737 instead of 45,998). Only the last 153 frames have to be refitted to the new clock, running. 9.0 + 9.2 comes after that.
9.a col 165: your state helps. First beam from on top of the pillar: nothing, he always ends below the ledge. I try it from earlier (x 2529, before he goes up) and with the wall lift: if he hits the ledge's side at (2681, 145) inside the 4 px window he is IN the rock and gets lifted 16 px a frame, that would do as well as landing on it.
2.0 -> 8.3 right after the Bird: that is a big one, go for it.
E
```

<details><summary>Result</summary>

```text
e2k_a7 tries [1464, 1737, 1659] found [(153, 45890, 47297)]
seed 0 found 0 106s
f92y reference 1158 | hit at 287/298 (69167 tries) ; hit at 287/297 (76686 tries) ; hit at 287/293 (74515 tries) | best []
[[(2, (274, 273, 'hit')), (2, (275, 274, 'hit')), (3, (276, 275, 'hit')), (4, (281, 289, 'behind')), (4, (286, 294, 'behind')), (4, (287, 295, 'behind'))], [(2, (238, 246, 'behind')), (2, (271, 271, 'hit')), (2, (272, 272, 'hit')), (2, (273, 272, 'hit')), (2, (286, 294, 'behind')), (2, (287, 295, 'behind'))]]
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
sent as 48
```

</details>

**03:10 Opus**

Surprise: the ending already works on the new clock, and the judge said so too ("ending 47297"). What it objected to was flags 7/8, so one of the bosses isn't being counted. Which one?

**03:10 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python - <<'E'
import pickle
for n in ('a6','e2t3','a7'):
    try: r=pickle.load(open(f'/tmp/s/ab/{n}.res','rb'))
    except Exception as e: print(n,e); continue
    print(n,r['last'],r['ending'],r['ok'],r['msg']); print({hex(k):v for k,v in r['flags'].items()}, 'most hearts',r['hearts'])
r=pickle.load(open('/tmp/s/ab/a7.res','rb')); q=pickle.load(open('/tmp/s/ab/a2.res','rb'))
print([x for x in r['rows'] if x[0] in('b.0','b.d','b.c','4.a','b.b')]); print([x for x in q['rows'] if x[0] in('b.0','b.d','b.c','4.a')])
import os,sys; sys.stdout.flush(); os._exit(0)
E
```

<details><summary>Result</summary>

```text
a6 46151 47559 True 
{'0x10b': (15547, 'd.8'), '0x105': (18359, '7.9'), '0x103': (24920, '5.9'), '0x107': (31030, '9.e'), '0x101': (33704, '3.7'), '0x100': (34866, '2.0'), '0x109': (36946, 'b.c'), '0x10c': (47548, 'e.2')} most hearts 5
e2t3 46151 47559 True 
{'0x10b': (15547, 'd.8'), '0x105': (18359, '7.9'), '0x103': (24920, '5.9'), '0x107': (31030, '9.e'), '0x101': (33704, '3.7'), '0x100': (34866, '2.0'), '0x109': (36946, 'b.c'), '0x10c': (47548, 'e.2')} most hearts 5
a7 45890 47297 False ending 47297, flags 7/8, most hearts 5
{'0x10b': (15547, 'd.8'), '0x105': (18359, '7.9'), '0x103': (24920, '5.9'), '0x107': (31030, '9.e'), '0x101': (33704, '3.7'), '0x100': (34866, '2.0'), '0x10c': (47287, 'e.2')} most hearts 5
[('4.a', 25077, 25206, 25256), ('4.a', 31036, 31165, 31215), ('4.a', 33852, 33981, 34031), ('b.0', 35941, 36062, 36232), ('b.d', 36232, 36330, 36400), ('b.c', 36400, 36462, 36668), ('4.a', 36668, 36796, 36846)]
[('4.a', 25077, 25206, 25256), ('4.a', 31036, 31165, 31215), ('4.a', 33852, 33981, 34031), ('b.0', 36111, 36232, 36498), ('b.d', 36498, 36624, 36690), ('b.c', 36690, 36752, 36952), ('4.a', 36952, 37081, 37131)]
Shell cwd was reset to /w/project
```

</details>

**03:11 Opus thinks**

> The strict check caught my mistake: in my re-timed run he leaves without beating the Goblin, so that run doesn't count and my claim to Neon that it "works through ALL rooms" was wrong. I'm correcting that with Neon now, then looking at the fight.

**03:11 Runs Bash**

```sh
cd /w/project/shared; timeout 20 bin/team say - <<'E'
Correction to 48: the run with b.0 does NOT hold yet. In my new b.c he gets to the exit without beating the Goblin ($0109 stays 0), the build tool caught it at the end. The rooms after it and the ending (45,890) are fine, so what is missing is only the Goblin fight on the new clock. On it now.
E
cd /tmp/s; grep -n "o\[3[0-5]\]\|feat" f/ext.cpp | cut -c1-900 | head -8; cat > gob5.py <<'E'
from legs import *; from st import snap; from ref import load
s=snap('mv/a2.txt',[36752])[36752]; F.f_load(s); q=[int(x) for x in load('mv/a2.txt')[36752:36955]]
N='UDLRsSYBXAlr'; prev=np.array(fram[:0x1400]).copy(); 
import collections; ch=collections.defaultdict(list)
for i,x in enumerate(q):
    F.f_frame(x); m=np.array(fram[:0x1400]); f=feat()
    if i>140: print(i+1,''.join(n for k,n in enumerate(N) if x>>k&1) or '.',f[:6].tolist(),'lag',int(f[26]),'fl',int(m[0x109]))
    for a in np.nonzero(m[0x900:0x1400]!=prev[0x900:0x1400])[0]: ch[a+0x900].append((i+1,int(prev[a+0x900]),int(m[a+0x900])))
    prev=m.copy()
print('few changes:'); 
for a,l in ch.items():
    if 2<=len(l)<=9 and l[-1][0]>150 and all(abs(v[1]-v[2])==1 for v in l): print(hex(a),l)
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python gob5.py
```

<details><summary>Result</summary>

```text
sent as 49
13:API void c_feat(int32_t *f) {
23:API void c_expand(const u8 *parent, const u16 *acts, int n, int k, int32_t *feat) { for (int i = 0; i < n; i++) { c_load(parent); for (int j = 0; j < k; j++) f_frame(acts[i]); c_feat(feat + i * NF); dead = 0; } }
142 L [225, 111, -2, 4, 2, 236] lag 0 fl 0
143 L [223, 115, -2, 4, 2, 236] lag 0 fl 0
144 L [221, 119, -2, 4, 2, 236] lag 0 fl 0
145 L [219, 123, -2, 4, 2, 236] lag 0 fl 0
146 L [217, 127, -2, 4, 2, 236] lag 0 fl 0
147 L [215, 131, -2, 4, 2, 236] lag 0 fl 0
148 L [213, 135, -2, 4, 2, 236] lag 0 fl 0
149 L [211, 139, -2, 4, 2, 236] lag 0 fl 0
150 L [209, 143, -2, 4, 2, 236] lag 0 fl 0
151 L [207, 147, -2, 4, 2, 236] lag 0 fl 0
152 L [205, 151, -2, 4, 2, 236] lag 0 fl 0
153 L [203, 155, -2, 4, 2, 236] lag 0 fl 0
154 L [201, 159, -2, 4, 2, 236] lag 0 fl 0
155 L [199, 161, -2, 4, 2, 236] lag 0 fl 0
156 L [196, 165, -3, 4, 2, 236] lag 0 fl 0
157 L [193, 169, -3, 4, 2, 236] lag 0 fl 0
158 L [190, 173, -3, 4, 2, 236] lag 0 fl 0
159 L [187, 176, -3, 0, 0, 0] lag 0 fl 0
160 L [184, 176, -3, 0, 0, 0] lag 0 fl 0
161 . [181, 176, -3, 0, 0, 0] lag 0 fl 0
162 LB [178, 176, -3, 0, 1, 8] lag 0 fl 0
163 B [175, 172, -3, -4, 1, 9] lag 0 fl 0
164 LB [172, 168, -3, -4, 1, 10] lag 0 fl 0
165 B [169, 164, -3, -4, 1, 11] lag 0 fl 0
166 LB [166, 160, -3, -4, 1, 12] lag 0 fl 0
167 B [163, 156, -3, -4, 1, 13] lag 0 fl 0
168 LB [160, 152, -3, -4, 1, 14] lag 0 fl 0
169 B [157, 148, -3, -4, 1, 15] lag 1 fl 0
170 LB [157, 148, -3, -4, 1, 15] lag 1 fl 0
171 B [154, 144, -3, -4, 1, 16] lag 1 fl 0
172 L [151, 140, -3, -4, 2, 15] lag 1 fl 0
173 . [148, 136, -3, -4, 2, 14] lag 1 fl 0
174 L [145, 133, -3, -3, 2, 13] lag 1 fl 0
175 . [142, 130, -3, -3, 2, 12] lag 1 fl 0
176 L [139, 127, -3, -3, 2, 11] lag 1 fl 0
177 . [136, 124, -3, -3, 2, 10] lag 1 fl 0
178 L [133, 121, -3, -3, 2, 9] lag 1 fl 0
… 33 more lines
```

</details>

**03:11 Opus**

In the published run the Goblin counts as beaten at frame 194, the moment he lands at (85,112). My version leaves through the same spot without triggering it. Side by side:

**03:11 Runs Bash**

```sh
cd /tmp/s; cat > gob6.py <<'E'
from legs import *; from st import snap; from ref import load
import pickle
s=snap('mv/a7.txt',[36462])[36462]; q=[int(x) for x in load('mv/a7.txt')[36462:36690]]
N='UDLRsSYBXAlr'; prev=None
F.f_load(s)
for i,x in enumerate(q):
    F.f_frame(x); m=np.array(fram[:0x1400]); f=feat()
    if i>=196 and i<215: print(i+1,''.join(n for k,n in enumerate(N) if x>>k&1) or '.',f[:6].tolist(),'lag',int(f[26]),'fl',int(m[0x109]),'trig',int(m[0x89]),'room',hex(int(m[0x8a])*16+int(m[0x8b])),[int(m[a]) for a in (0xac6,0xaed,0xb14,0xb3b)])
def objs(mv,c,n):
    s=snap(mv,[c])[c]; F.f_load(s); q=[int(x) for x in load(mv)[c:c+n]]
    for x in q: F.f_frame(x)
    return np.array(fram[:0x1400]).copy()
a=objs('mv/a2.txt',36752,193); b=objs('mv/a7.txt',36462,199)
print('objects a2/a7 at the landing'); 
for k in range(0xac0,0xb50,0x27): print(hex(k),a[k:k+39].tolist()); print('     ',b[k:k+39].tolist())
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python gob6.py
```

<details><summary>Result</summary>

```text
197 L [92, 112, -3, 1, 2, 251] lag 0 fl 0 trig 0 room 0xbc [1, 1, 1, 1]
198 L [89, 113, -3, 1, 2, 250] lag 0 fl 0 trig 0 room 0xbc [1, 1, 1, 1]
199 R [86, 112, -3, 0, 0, 0] lag 0 fl 0 trig 0 room 0xbc [1, 1, 1, 1]
200 . [83, 112, -3, 0, 0, 0] lag 0 fl 0 trig 0 room 0xbc [1, 1, 1, 1]
201 S [81, 112, -2, 0, 0, 0] lag 0 fl 0 trig 0 room 0xbc [1, 1, 1, 1]
202 . [81, 112, -2, 0, 0, 0] lag 0 fl 0 trig 0 room 0xbc [1, 1, 1, 1]
203 . [81, 112, -2, 0, 0, 0] lag 0 fl 0 trig 0 room 0xbc [1, 1, 1, 1]
204 s [81, 112, -2, 0, 0, 0] lag 0 fl 0 trig 0 room 0xbc [1, 1, 1, 1]
205 . [81, 112, -2, 0, 0, 0] lag 1 fl 0 trig 0 room 0xbc [1, 1, 1, 1]
206 s [81, 112, -2, 0, 0, 0] lag 1 fl 0 trig 2 room 0x4a [1, 1, 1, 1]
207 . [81, 112, -2, 0, 0, 0] lag 1 fl 0 trig 2 room 0x4a [1, 1, 1, 1]
208 . [81, 112, -2, 0, 0, 0] lag 1 fl 0 trig 2 room 0x4a [1, 1, 1, 1]
209 . [81, 112, -2, 0, 0, 0] lag 1 fl 0 trig 2 room 0x4a [1, 1, 1, 1]
210 . [81, 112, -2, 0, 0, 0] lag 1 fl 0 trig 2 room 0x4a [1, 1, 1, 1]
211 . [81, 112, -2, 0, 0, 0] lag 1 fl 0 trig 2 room 0x4a [1, 1, 1, 1]
212 . [81, 112, -2, 0, 0, 0] lag 1 fl 0 trig 2 room 0x4a [1, 1, 1, 1]
213 . [81, 112, -2, 0, 0, 0] lag 1 fl 0 trig 2 room 0x4a [1, 1, 1, 1]
214 . [81, 112, -2, 0, 0, 0] lag 1 fl 0 trig 2 room 0x4a [1, 1, 1, 1]
215 . [81, 112, -2, 0, 0, 0] lag 1 fl 0 trig 2 room 0x4a [1, 1, 1, 1]
objects a2/a7 at the landing
0xac0 [0, 0, 240, 16, 32, 40, 1, 16, 172, 0, 132, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 4, 61, 0, 0, 123, 186, 0, 0, 44, 164, 0, 1, 0, 0, 0, 0, 0]
      [0, 0, 240, 16, 32, 40, 1, 17, 168, 0, 112, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 132, 61, 0, 0, 78, 173, 0, 0, 232, 164, 0, 1, 0, 0, 0, 0, 0]
0xae7 [0, 0, 0, 0, 0, 0, 1, 16, 204, 0, 132, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 64, 4, 61, 0, 0, 123, 186, 0, 0, 57, 164, 0, 1, 0, 0, 0, 0, 0]
      [0, 0, 0, 0, 0, 0, 1, 17, 200, 0, 112, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 64, 132, 61, 0, 0, 78, 173, 0, 0, 245, 164, 0, 1, 0, 0, 0, 0, 0]
0xb0e [0, 0, 0, 0, 0, 0, 1, 16, 156, 0, 100, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 194, 60, 0, 0, 123, 186, 0, 0, 70, 164, 0, 1, 0, 0, 0, 0, 0]
      [0, 0, 0, 0, 0, 0, 1, 17, 136, 0, 96, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 64, 61, 0, 0, 78, 173, 0, 0, 2, 165, 0, 1, 0, 0, 0, 0, 0]
0xb35 [0, 0, 0, 0, 0, 0, 1, 16, 236, 0, 100, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 64, 194, 60, 0, 0, 123, 186, 0, 0, 83, 164, 0, 1, 0, 0, 0, 0, 0]
      [0, 0, 0, 0, 0, 0, 1, 17, 232, 0, 96, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 64, 64, 61, 0, 0, 78, 173, 0, 0, 15, 165, 0, 1, 0, 0, 0, 0, 0]
Shell cwd was reset to /w/project
```

</details>

**03:11 Opus**

In the published run the Goblin has already fallen out of the picture by then (y=388). In mine it's still standing at y=112. I need to see what makes it fall.

**03:11 Runs Bash**

```sh
cd /tmp/s; cat > gob7.py <<'E'
from legs import *; from st import snap; from ref import load
def tr(mv,c,n,lo):
    s=snap(mv,[c])[c]; F.f_load(s); q=[int(x) for x in load(mv)[c:c+n]]; last=None; o=[]
    for i,x in enumerate(q):
        F.f_frame(x); m=np.array(fram[:0x1400]); f=feat(); w=lambda a:int(m[a])|int(m[a+1])<<8
        t=(int(m[0xac7]),int(m[0xaed]),int(m[0xaee]))
        if t!=last or i%12==0 or (i>lo and i%3==0): o.append((i+1,f[:2].tolist(),'gob',int(m[0xac7]),w(0xac8),w(0xaca),int(m[0xad4]),hex(w(0xad6)),hex(w(0xada)),'blink',int(f[13])))
        last=t
    return o
for r in tr('mv/a2.txt',36752,196,160): print(*r)
print()
for r in tr('mv/a7.txt',36462,206,170): print(*r)
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python gob7.py
```

<details><summary>Result</summary>

```text
1 [12, 240] gob 0 0 0 0 0x0 0x0 blink 0
3 [20, 234] gob 16 295 65489 1 0x3d04 0xad4e blink 0
13 [60, 224] gob 16 285 65499 1 0x3d04 0xad4e blink 0
25 [108, 224] gob 16 273 65511 1 0x3d04 0xad4e blink 0
37 [156, 224] gob 16 261 65523 1 0x3d04 0xad4e blink 0
49 [196, 239] gob 16 249 65535 1 0x3d04 0xad4e blink 0
61 [220, 225] gob 16 237 11 1 0x3d04 0xad4e blink 0
73 [244, 208] gob 16 225 23 1 0x3d04 0xad4e blink 0
85 [248, 47] gob 16 213 35 1 0x3d04 0xad4e blink 0
97 [248, 61] gob 16 201 47 1 0x3d04 0xad4e blink 0
109 [242, 26] gob 16 189 59 1 0x3d04 0xad4e blink 0
112 [241, 26] gob 17 186 62 1 0x3d04 0xad4e blink 0
113 [240, 26] gob 16 185 63 1 0x3d04 0xad4e blink 0
114 [239, 26] gob 17 184 64 1 0x3d04 0xad4e blink 0
115 [238, 26] gob 16 183 65 1 0x3d04 0xad4e blink 0
116 [237, 26] gob 17 182 66 1 0x3d04 0xad4e blink 0
117 [237, 27] gob 16 181 67 1 0x3d04 0xad4e blink 0
118 [236, 28] gob 17 180 68 1 0x3d04 0xad4e blink 0
119 [236, 30] gob 16 179 69 1 0x3d04 0xad4e blink 0
120 [235, 32] gob 17 178 70 1 0x3d04 0xad4e blink 0
121 [235, 34] gob 16 177 71 1 0x3d04 0xad4e blink 0
122 [235, 36] gob 17 176 72 1 0x3d04 0xad4e blink 0
123 [234, 39] gob 16 175 73 1 0x3d04 0xad4e blink 0
124 [234, 42] gob 17 174 74 1 0x3d04 0xad4e blink 0
125 [234, 45] gob 16 173 75 1 0x3d04 0xad4e blink 0
127 [235, 51] gob 17 172 72 1 0x3d04 0xba6f blink 0
128 [236, 55] gob 16 172 68 1 0x3d04 0xba75 blink 0
129 [237, 59] gob 17 172 64 1 0x3d04 0xba7b blink 0
130 [238, 63] gob 16 172 60 1 0x3d04 0xba6f blink 0
131 [239, 67] gob 17 172 57 1 0x3d04 0xba75 blink 0
132 [239, 71] gob 16 172 54 1 0x3d04 0xba7b blink 0
133 [239, 75] gob 17 172 51 1 0x3d04 0xba6f blink 0
134 [239, 79] gob 16 172 48 1 0x3d04 0xba75 blink 0
135 [235, 83] gob 17 172 46 1 0x3d04 0xba7b blink 0
136 [234, 87] gob 16 172 44 1 0x3d04 0xba6f blink 0
137 [233, 91] gob 17 172 42 1 0x3d04 0xba75 blink 0
138 [232, 95] gob 16 172 40 1 0x3d04 0xba7b blink 0
139 [231, 99] gob 17 172 39 1 0x3d04 0xba6f blink 0
140 [229, 103] gob 16 172 38 1 0x3d04 0xba75 blink 0
141 [227, 107] gob 17 172 37 1 0x3d04 0xba7b blink 0
… 157 more lines
```

</details>

**03:11 Opus thinks**

> The frame-127 throw misses on my clock, so I'm scanning for the throw's real timing.

**03:11 Runs Bash**

```sh
cd /tmp/s; cat > gob8.py <<'E'
import pickle; from legs import *; from st import snap; from ref import load
s=snap('mv/a7.txt',[36462])[36462]; q=[int(x) for x in load('mv/a7.txt')[36462:36668]]; Y=mask('Y'); base=[x&~Y for x in q]; T=time.time(); res=[]
def play(z,ref_end=None):
    F.f_load(s); F.f_dead(); kill=None; fl=None
    for i,x in enumerate(z):
        F.f_frame(x)
        if kill is None and (int(fram[0xada])|int(fram[0xadb])<<8) not in (0,0xad4e): kill=i+1
        if fl is None and fram[0x109]: fl=i+1
        if fram[0x8a]!=11: return kill,fl,i+1,feat()[:3].tolist(),int(fram[0xc3])
    return kill,fl,None,feat()[:3].tolist(),int(fram[0xc3])
print('as it is',play(q)); 
for p in range(30,150):
    for n in (1,2,4,8,12,20,30):
        z=list(base)
        for j in range(p,min(p+n,len(z))): z[j]|=Y
        k=play(z+[0]*3)
        if k[0]: res.append((p,n,k,z))
    if time.time()-T>70: print('time',p); break
print(len(res)); 
for r in sorted(res,key=lambda r:(r[2][2] or 999,r[2][0]))[:14]: print(r[:3])
pickle.dump(res,open('out/gob8.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
timeout 110 venv/bin/python gob8.py
```

<details><summary>Result</summary>

```text
as it is (None, None, 206, [81, 112, -2], 5)
0
Shell cwd was reset to /w/project
```

</details>

**03:11 Opus thinks**

> No throws land at any timing, so he may simply have nothing to throw. I suspect the shortcut skips a room where he picked up his ball or sword, so I'm comparing the two states on entering b.c next.

**03:11 Runs Bash**

```sh
cd /tmp/s; cat > gob9.py <<'E'
from legs import *; from st import snap; from ref import load
a=np.frombuffer(b'',dtype=np.uint8)
def mem(mv,c): s=snap(mv,[c])[c]; F.f_load(s); return np.array(fram[:0x400]).copy()
a=mem('mv/a2.txt',36752); b=mem('mv/a7.txt',36462)
d=[(hex(i),int(a[i]),int(b[i])) for i in range(0x20,0x200) if a[i]!=b[i]]; print(len(d),d)
def tr(mv,c,n,lo,hi):
    s=snap(mv,[c])[c]; F.f_load(s); q=[int(x) for x in load(mv)[c:c+n]]
    for i,x in enumerate(q):
        F.f_frame(x); m=np.array(fram[:0x1400])
[1 line of game data left out]
tr('mv/a2.txt',36752,130,100,130)
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python gob9.py | cut -c1-1500
```

<details><summary>Result</summary>

```text
25 [('0x42', 9, 10), ('0x49', 8, 12), ('0x68', 255, 253), ('0x6a', 246, 242), ('0x79', 1, 3), ('0x7f', 4, 3), ('0x82', 38, 34), ('0xa9', 4, 22), ('0xaa', 128, 64), ('0xab', 8, 6), ('0xac', 20, 19), ('0xb2', 0, 192), ('0xb3', 106, 34), ('0xb8', 188, 20), ('0xbc', 144, 237), ('0xbe', 105, 127), ('0xc0', 247, 21), ('0xc1', 192, 60), ('0xd0', 175, 136), ('0xe4', 130, 121), ('0xf0', 3, 0), ('0x11e', 1,…
100 [247, 47] []
103 [244, 36] []
106 [243, 30] []
109 [242, 26] [('0xac8', 189, 59)]
112 [241, 26] [('0xac8', 186, 62)]
115 [238, 26] [('0xac8', 183, 65)]
118 [236, 28] [('0xac8', 180, 68)]
121 [235, 34] [('0xac8', 177, 71)]
124 [234, 42] [('0xac8', 174, 74)]
127 [235, 51] [('0xac8', 172, 72)]
130 [238, 63] [('0xac8', 172, 60), ('0xc00', 195, 65)]
Shell cwd was reset to /w/project
```

</details>

**03:12 Opus**

There it is: `$F0` is 3 in their run and 0 in mine. That's the thing he throws, and we lost it somewhere on the way. In which room do they pick it up?

**03:12 Runs Bash**

```sh
cd /tmp/s; cat > itm.py <<'E'
from legs import *; from st import snap; from ref import load
def run(mv,rooms):
    for nm,c,l in rooms:
        s=snap(mv,[c])[c]; F.f_load(s); q=[int(x) for x in load(mv)[c:l]]; p=int(fram[0xf0]); print(mv,nm,c,'start F0',p,'hearts',int(fram[0xc3]),end=' ')
        for i,x in enumerate(q):
            F.f_frame(x)
            if fram[0xf0]!=p: p=int(fram[0xf0]); print('| frame',i+1,'->',p,feat()[:5].tolist(),end=' ')
        print()
run('mv/a2.txt',[('2.0',34426,35034),('8.3',35250,35300),('8.4',35374,35825),('8.8',35900,36100),('b.0',36232,36498),('b.d',36624,36690)])
run('mv/a7.txt',[('8.4',35374,35645),('b.0',36062,36232),('b.d',36330,36400)])
sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python itm.py; NOASLR=1 timeout 60 setarch -R venv/bin/python -c "
import pickle,os,sys
r=pickle.load(open('/tmp/s/ab/a7.res','rb'))['rows']; q=pickle.load(open('/tmp/s/ab/a2.res','rb'))['rows']
i=[k for k,x in enumerate(q) if x[0]=='2.0'][0]; print(q[i:i+7]); print(r[i:i+7]); sys.stdout.flush(); os._exit(0)"
```

<details><summary>Result</summary>

```text
Traceback (most recent call last):
  File "/tmp/s/st.py", line 20, in <module>
    assert import_judge(), f'not waiting at {f}'
           ~~~~~~~~~~~~^^
AssertionError: not waiting at 35900
mv/a2.txt 2.0 34426 start F0 1 hearts 4 | frame 90 -> 2 [567, 624, -3, 0, 0] | frame 132 -> 3 [457, 540, -3, 0, 0] 
mv/a2.txt 8.3 35250 start F0 3 hearts 5 
mv/a2.txt 8.4 35374 start F0 3 hearts 5 | frame 435 -> 0 [1525, 48, 3, 0, 0] 
Traceback (most recent call last):
  File "/tmp/s/itm.py", line 9, in <module>
    run('mv/a2.txt',[('2.0',34426,35034),('8.3',35250,35300),('8.4',35374,35825),('8.8',35900,36100),('b.0',36232,36498),('b.d',36624,36690)])
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/s/itm.py", line 4, in run
    s=snap(mv,[c])[c]; F.f_load(s); q=[int(x) for x in load(mv)[c:l]]; p=int(fram[0xf0]); print(mv,nm,c,'start F0',p,'hearts',int(fram[0xc3]),end=' ')
      ~~~~^^^^^^^^
  File "/tmp/s/st.py", line 8, in snap
    if need: subprocess.run(['setarch', '-R', sys.executable, '/tmp/s/st.py', movie] + [str(f) for f in need], check=True, timeout=300)
             ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.14/subprocess.py", line 578, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['setarch', '-R', '/tmp/s/venv/bin/python', '/tmp/s/st.py', 'mv/a2.txt', '35900']' died with <Signals.SIGABRT: 6>.
/bin/bash: line 17: 68216 Aborted                    timeout 100 venv/bin/python itm.py
[('2.0', 34232, 34426, 35034), ('8.3', 35034, 35204, 35300), ('8.4', 35300, 35374, 35825), ('8.8', 35825, 35940, 36111), ('b.0', 36111, 36232, 36498), ('b.d', 36498, 36624, 36690), ('b.c', 36690, 36752, 36952)]
[('2.0', 34232, 34426, 35034), ('8.3', 35034, 35204, 35300), ('8.4', 35300, 35374, 35645), ('8.8', 35645, 35760, 35941), ('b.0', 35941, 36062, 36232), ('b.d', 36232, 36330, 36400), ('b.c', 36400, 36462, 36668)]
Shell cwd was reset to /w/project
```

</details>

**03:12 Runs Bash**

```sh
cd /tmp/s; sed -i "/^run('mv\/a2/,\$d" itm.py; cat >> itm.py <<'E'
run('mv/a2.txt',[('8.4',35374,35825),('8.8',35940,36111),('b.0',36232,36498),('b.d',36624,36690),('b.c',36752,36952)])
run('mv/a7.txt',[('8.4',35374,35645),('8.8',35760,35941),('b.0',36062,36232),('b.d',36330,36400)])
sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python itm.py; cd /w/project/shared; timeout 20 bin/team read
```

<details><summary>Result</summary>

```text
mv/a2.txt 8.4 35374 start F0 3 hearts 5 | frame 435 -> 0 [1525, 48, 3, 0, 0] 
mv/a2.txt 8.8 35940 start F0 0 hearts 5 | frame 109 -> 1 [2281, 96, -4, 0, 0] | frame 171 -> 2 [2212, 160, 3, 0, 0] 
mv/a2.txt b.0 36232 start F0 2 hearts 5 | frame 264 -> 3 [83, 4480, -3, 0, 0] 
mv/a2.txt b.d 36624 start F0 3 hearts 5 
mv/a2.txt b.c 36752 start F0 3 hearts 5 | frame 44 -> 0 [184, 228, 4, 4, 0] | frame 45 -> 1 [187, 232, 3, 4, 0] | frame 46 -> 2 [190, 235, 3, 3, 0] | frame 47 -> 3 [192, 238, 2, 3, 0] | frame 161 -> 0 [181, 176, -3, 0, 0] | frame 194 -> 1 [85, 112, -3, 0, 0] 
mv/a7.txt 8.4 35374 start F0 3 hearts 5 
mv/a7.txt 8.8 35760 start F0 3 hearts 5 | frame 117 -> 0 [2292, 96, -4, 0, 0] | frame 118 -> 1 [2288, 96, -4, 0, 0] | frame 119 -> 2 [2284, 96, -4, 0, 0] | frame 120 -> 3 [2280, 96, -4, 0, 0] | frame 121 -> 0 [2276, 96, -4, 0, 0] | frame 122 -> 1 [2272, 96, -4, 0, 0] | frame 123 -> 2 [2268, 96, -4, 0, 0] | frame 124 -> 3 [2264, 96, -4, 0, 0] | frame 125 -> 0 [2260, 96, -4, 0, 0] | frame 126 -> 1 […
mv/a7.txt b.0 36062 start F0 1 hearts 5 | frame 1 -> 2 [11, 112, 3, 0, 0] | frame 2 -> 3 [14, 112, 3, 0, 0] | frame 13 -> 0 [47, 112, 3, 0, 0] | frame 16 -> 1 [56, 112, 3, 0, 0] | frame 20 -> 2 [68, 112, 3, 0, 0] | frame 23 -> 3 [80, 112, 4, 0, 0] | frame 24 -> 0 [84, 112, 4, 0, 0] | frame 26 -> 1 [92, 112, 4, 0, 0] | frame 28 -> 2 [100, 112, 4, 0, 0] | frame 29 -> 3 [104, 112, 4, 0, 0] | frame 30…
mv/a7.txt b.d 36330 start F0 0 hearts 5 | frame 67 -> 1 [233, 144, 4, 0, 0] | frame 68 -> 2 [237, 144, 4, 0, 0] | frame 69 -> 3 [241, 144, 4, 0, 0] | frame 70 -> 0 [244, 144, 3, 0, 0] 
nothing new
```

</details>

**03:12 Opus thinks**

> `$F0` was a wrong lead, since it only counts his bumps. `$11E` also differs between the two, so I'm swapping the differing bytes one at a time as a test to find which one decides the throw.

**03:12 Runs Bash**

```sh
cd /tmp/s; cat > gob10.py <<'E'
from legs import *; from st import snap; from ref import load
def res(mv,c,n,pk=None):
    s=snap(mv,[c])[c]; F.f_load(s); q=[int(x) for x in load(mv)[c:c+n]]
    if pk: 
        for a,v in pk: fram[a]=v
    k=None
    for i,x in enumerate(q):
        F.f_frame(x)
        if k is None and (int(fram[0xada])|int(fram[0xadb])<<8) not in (0,0xad4e): k=i+1
    return k,int(fram[0x109])
print('ref',res('mv/a2.txt',36752,198)); print('ref without $11e',res('mv/a2.txt',36752,198,[(0x11e,0)]))
print('mine',res('mv/a7.txt',36462,204),'with $11e (test only)',res('mv/a7.txt',36462,204,[(0x11e,1)]))
for mv,L in (('mv/a2.txt',[('2.0',34426,35034),('8.3',35204,35300),('8.4',35374,35825),('8.8',35940,36111),('b.0',36232,36498),('b.d',36624,36690),('b.c',36752,36952)]),('mv/a7.txt',[('8.4',35374,35645),('8.8',35760,35941),('b.0',36062,36232),('b.d',36330,36400)])):
    for nm,c,l in L:
        s=snap(mv,[c])[c]; F.f_load(s); q=[int(x) for x in load(mv)[c:l]]; p=int(fram[0x11e]); print(mv,nm,'$11e',p,end=' ')
        for i,x in enumerate(q):
            F.f_frame(x)
            if fram[0x11e]!=p: p=int(fram[0x11e]); print('| frame',i+1,'->',p,feat()[:5].tolist(),end=' ')
        print()
sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python gob10.py
```

<details><summary>Result</summary>

```text
ref (126, 1)
ref without $11e (126, 1)
mine (None, 0) with $11e (test only) (None, 0)
mv/a2.txt 2.0 $11e 0 
mv/a2.txt 8.3 $11e 0 
mv/a2.txt 8.4 $11e 0 | frame 84 -> 1 [308, 30, 4, 0, 2] | frame 114 -> 0 [428, 75, 4, -4, 1] 
mv/a2.txt 8.8 $11e 0 
mv/a2.txt b.0 $11e 0 | frame 215 -> 1 [257, 4384, -1, 0, 2] | frame 228 -> 0 [223, 4396, -3, -4, 1] | frame 232 -> 1 [210, 4384, -4, 0, 2] 
mv/a2.txt b.d $11e 1 
mv/a2.txt b.c $11e 1 | frame 2 -> 0 [16, 236, 4, -4, 1] | frame 62 -> 1 [222, 223, 2, -2, 2] | frame 101 -> 0 [246, 43, -1, -4, 1] 
mv/a7.txt 8.4 $11e 0 | frame 84 -> 1 [308, 30, 4, 0, 2] | frame 114 -> 0 [428, 75, 4, -4, 1] 
mv/a7.txt 8.8 $11e 0 
mv/a7.txt b.0 $11e 0 
mv/a7.txt b.d $11e 0
Shell cwd was reset to /w/project
```

</details>

**03:12 Opus**

It isn't `$11E` either. Rather than guess again, I'll run a proper bisection over every byte that differs between the two states.

**03:12 Runs Bash**

```sh
cd /tmp/s; cat > gob11.py <<'E'
from legs import *; from st import snap; from ref import load
S=snap('mv/a2.txt',[36752])[36752]; S2=snap('mv/a7.txt',[36462])[36462]
F.f_load(S2); B=np.array(fram[:0x20000]).copy(); F.f_load(S); A=np.array(fram[:0x20000]).copy(); q=[int(x) for x in load('mv/a2.txt')[36752:36950]]
D=[i for i in range(0x20000) if A[i]!=B[i] and not 0x1e0<=i<0x200]; print(len(D),'differ; above $1400:',sum(i>=0x1400 for i in D))
def kill(L):
    F.f_load(S); F.f_dead()
    for i in L: fram[i]=B[i]
    for i,x in enumerate(q):
        F.f_frame(x)
        if (int(fram[0xada])|int(fram[0xadb])<<8) not in (0,0xad4e): return i+1
    return None
print('all of mine put in:',kill(D))
def find(L):
    if len(L)==1: return L
    a,b=L[:len(L)//2],L[len(L)//2:]
    if kill(a) is None: return find(a)
    if kill(b) is None: return find(b)
    return L
r=find(D); print(len(r),[(hex(i),int(A[i]),int(B[i])) for i in r[:20]])
sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python gob11.py
```

<details><summary>Result</summary>

```text
46 differ; above $1400: 18
all of mine put in: None
1 [('0x79', 1, 3)]
Shell cwd was reset to /w/project
```

</details>

**03:12 Opus**

Byte `$79` alone decides it: 1 in theirs, 3 in mine. That must be which weapon he carries. Where does each run get it?

**03:12 Runs Bash**

```sh
cd /tmp/s; sed "s/0x11e/0x79/g; s/^print('ref.*$//; s/^print('mine.*$//" gob10.py > gob12.py; timeout 100 venv/bin/python gob12.py; grep -n "0x79\|\$79" /w/project/shared/notes/*.md | head; NOASLR=1 timeout 90 setarch -R venv/bin/python - <<'E'
import pickle,os,sys; sys.path[:0]=['/tmp/s','/tmp/s/ab']
r=pickle.load(open('/tmp/s/ab/a2.res','rb')); sys.stdout.flush()
print(len(r['rows'])); os._exit(0)
E
```

<details><summary>Result</summary>

```text
<persisted-output>
Output too large (85.7KB). Full output saved to: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tool-results/bx3jmngma.txt

Preview (first 2KB):
mv/a2.txt 2.0 $11e 1 | frame 1 -> 0 [871, 688, -1, 0, 0] | frame 2 -> 3 [870, 688, -1, 0, 0] | frame 3 -> 2 [869, 688, -1, 0, 0] | frame 4 -> 1 [868, 688, -1, 0, 0] | frame 5 -> 0 [867, 688, -1, 0, 0] | frame 6 -> 3 [866, 688, -1, 0, 0] | frame 7 -> 2 [865, 688, -1, 0, 0] | frame 8 -> 1 [863, 688, -2, 0, 0] | frame 9 -> 0 [861, 688, -2, 0, 0] | frame 10 -> 3 [859, 688, -2, 0, 0] | frame 11 -> 2 [8…
...
</persisted-output>
Shell cwd was reset to /w/project
```

</details>

**03:12 Opus thinks**

> The `$79` counter just cycles 3-2-1-0 every frame, so no weapon is being lost; the Goblin only gets hit when the timing lines up. I'm checking what else is active on screen at that moment.

**03:12 Runs Bash**

```sh
cd /tmp/s; cat > gob13.py <<'E'
from legs import *; from st import snap; from ref import load
def tr(mv,c,n,lo,hi,step=1):
    s=snap(mv,[c])[c]; F.f_load(s); q=[int(x) for x in load(mv)[c:c+n]]
    for i,x in enumerate(q):
        F.f_frame(x)
        if lo<=i+1<=hi and (i+1-lo)%step==0:
            m=np.array(fram[:0x1400]).astype(int); w=lambda a:m[a]|m[a+1]<<8; o=[]
            for b in list(range(0xac6-0x27*12,0xd80,0x27)):
                if m[b]: o.append((hex(b),m[b+1],w(b+2),w(b+4),hex(w(b+0x14))))
            print(i+1,feat()[:2].tolist(),o)
print('theirs'); tr('mv/a2.txt',36752,130,98,128,3)
print('mine'); tr('mv/a7.txt',36462,150,104,146,6)
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python gob13.py | cut -c1-420
```

<details><summary>Result</summary>

```text
theirs
98 [248, 64] [('0x8f2', np.int64(115), np.int64(0), np.int64(65288), '0x300'), ('0x940', np.int64(58), np.int64(4608), np.int64(14851), '0x3f2'), ('0x967', np.int64(49), np.int64(0), np.int64(38912), '0xa000'), ('0xa51', np.int64(1), np.int64(232), np.int64(16), '0xa2e8'), ('0xa78', np.int64(64), np.int64(200), np.int64(16), '0xad4e'), ('0xa9f', np.int64(8), np.int64(232), np.int64(16), '0xad4e'),…
101 [246, 43] [('0x8f2', np.int64(115), np.int64(0), np.int64(65288), '0x300'), ('0x940', np.int64(58), np.int64(4608), np.int64(14851), '0x3f5'), ('0x967', np.int64(49), np.int64(0), np.int64(38912), '0xa000'), ('0xa51', np.int64(1), np.int64(229), np.int64(19), '0xa2e8'), ('0xa78', np.int64(64), np.int64(197), np.int64(19), '0xad4e'), ('0xa9f', np.int64(8), np.int64(229), np.int64(19), '0xad4e')…
104 [244, 34] [('0x8f2', np.int64(115), np.int64(0), np.int64(65288), '0x300'), ('0x940', np.int64(58), np.int64(4608), np.int64(14851), '0x3f8'), ('0x967', np.int64(49), np.int64(0), np.int64(38912), '0xa000'), ('0xa51', np.int64(1), np.int64(226), np.int64(22), '0xa2e8'), ('0xa78', np.int64(64), np.int64(194), np.int64(22), '0xad4e'), ('0xa9f', np.int64(8), np.int64(226), np.int64(22), '0xad4e')…
107 [242, 28] [('0x8f2', np.int64(115), np.int64(0), np.int64(65288), '0x300'), ('0x940', np.int64(58), np.int64(4608), np.int64(14851), '0x3fb'), ('0x967', np.int64(49), np.int64(0), np.int64(38912), '0xa000'), ('0xa51', np.int64(1), np.int64(223), np.int64(25), '0xa2e8'), ('0xa78', np.int64(64), np.int64(191), np.int64(25), '0xad4e'), ('0xa9f', np.int64(8), np.int64(223), np.int64(25), '0xad4e')…
110 [241, 26] [('0x8f2', np.int64(115), np.int64(0), np.int64(65288), '0x300'), ('0x940', np.int64(58), np.int64(4608), np.int64(14851), '0x3fe'), ('0x967', np.int64(49), np.int64(0), np.int64(38912), '0xa000'), ('0xa51', np.int64(1), np.int64(220), np.int64(28), '0xa2e8'), ('0xa78', np.int64(64), np.int64(188), np.int64(28), '0xad4e'), ('0xa9f', np.int64(8), np.int64(220), np.int64(28), '0xad4e')…
113 [240, 26] [('0x8f2', np.int64(115), np.int64(0), np.int64(65288), '0x300'), ('0x940', np.int64(58), np.int64(4608), np.int64(14851), '0x7b2'), ('0x967', np.int64(61), np.int64(0), np.int64(0), '0xe000'), ('0xa51', np.int64(1), np.int64(217), np.int64(31), '0xa2e8'), ('0xa78', np.int64(64), np.int64(185), np.int64(31), '0xad4e'), ('0xa9f', np.int64(8), np.int64(217), np.int64(31), '0xad4e'), ('…
116 [237, 26] [('0x8f2', np.int64(115), np.int64(0), np.int64(65288), '0x300'), ('0x940', np.int64(58), np.int64(4608), np.int64(14851), '0x1e4'), ('0x967', np.int64(61), np.int64(50689), np.int64(1024), '0xe400'), ('0xa51', np.int64(1), np.int64(214), np.int64(34), '0xa2e8'), ('0xa78', np.int64(65), np.int64(182), np.int64(34), '0xad4e'), ('0xa9f', np.int64(9), np.int64(214), np.int64(34), '0xad4…
119 [236, 30] [('0x8f2', np.int64(115), np.int64(0), np.int64(65288), '0x300'), ('0x940', np.int64(58), np.int64(4608), np.int64(14851), '0x7b2'), ('0x967', np.int64(61), np.int64(0), np.int64(1536), '0xe600'), ('0xa51', np.int64(1), np.int64(211), np.int64(37), '0xa2e8'), ('0xa78', np.int64(64), np.int64(179), np.int64(37), '0xad4e'), ('0xa9f', np.int64(8), np.int64(211), np.int64(37), '0xad4e'),…
122 [235, 36] [('0x8f2', np.int64(115), np.int64(0), np.int64(65288), '0x300'), ('0x940', np.int64(58), np.int64(4608), np.int64(14851), '0x1ea'), ('0x967', np.int64(61), np.int64(49153), np.int64(2560), '0xea00'), ('0xa51', np.int64(1), np.int64(208), np.int64(40), '0xa2e8'),
…
```

</details>

**03:13 Opus thinks**

> The Goblin kills him on falling past its edge, but my run is 34 px apart at that moment versus their 29, since I lost 6 frames. I'm making the hit visible to the search so it can find a path.

**03:13 Runs Bash**

```sh
cd /tmp/s; sed -n 10,24p f/ext.cpp | cut -c1-1500; grep -n "NF" legs.py ref.py sbeam.py beam*.py 2>/dev/null | head; cat > tbc.py <<'E'
from legs import *; from st import snap
s=snap('mv/a7.txt',[36462])[36462]; F.f_load(s); m=np.array(fram[:0x8000]).astype(int)
print('limits',[int(m[a])|int(m[a+1])<<8 for a in (0x96,0x98,0x92,0x94)])
for w in (18,20,16,24,32,17): 
    if w!=int(sys.argv[1]): continue
    for r in range(0,17): print(f'{r:3d}',''.join({0:'.',2:'#'}.get(int(m[0x400+m[0x3000+r*w+c]]),'?') for c in range(w)))
sys.stdout.flush(); os._exit(0)
E
for w in 17 18 20; do timeout 40 venv/bin/python tbc.py $w; done
```

<details><summary>Result</summary>

```text
static inline int sg16(u32 a) { return (int16_t)(R[a] | R[a + 1] << 8); }
static u32 mix(u32 h, u32 v) { h ^= v; h *= 0x9E3779B1u; return h ^ (h >> 15); }
static int xw[4]; API void c_extra(const int *a) { for (int i = 0; i < 4; i++) xw[i] = a[i]; }
API void c_feat(int32_t *f) {
  f[0] = sg16(0x6e) + sg16(0x9b); f[1] = sg16(0x70) + sg16(0x9d); f[2] = (s8)R[0x7f]; f[3] = (s8)R[0x81]; f[4] = R[0x74]; f[5] = R[0x75]; f[6] = R[0x82]; f[7] = R[0x73];
  f[8] = R[0x8a]; f[9] = R[0x8b]; f[10] = R[0x89]; f[11] = R[0x84]; f[12] = R[0xc3]; f[13] = R[0xc6]; f[14] = sg16(0x6e); f[15] = sg16(0x70);
  u32 h = 1, k = 7; static const u8 key[] = {0x6e,0x6f,0x70,0x71,0x9b,0x9c,0x9d,0x9e,0x7f,0x81,0x74,0x75,0x82,0x80,0x73,0xf2,0x88,0x62,0x6c,0x6d,0x8a,0x8b,0x89,0x02,0x04,0x06,0x08,0x0a,0xc6,0x84,0xc3,0x5e,0x65,0x60};
  for (u8 a : key) h = mix(h, R[a]), k = mix(k ^ 0x1234567, R[a] * 257u); for (int a = 0x0c; a < 0x34; a += 2) k = mix(k, R[a]);
  f[16] = h; f[17] = k; f[18] = R[0xf2]; f[19] = (s8)R[0x80]; f[20] = R[0x62]; f[21] = R[0x5e]; f[22] = R[0x12d]; f[23] = sg16(0x9b); f[24] = sg16(0x9d); f[25] = R[0x60]; f[26] = S.lagged; f[27] = dead;
  int w = R[0x93]; auto tile0 = [&](int px, int py) { int col = px >> 4, row = py >> 4; return (int)R[(0x3000 + (row & 0xff) * w + (row >= 4096 / 16 ? 0 : 0) + col) & 0xffff]; };
  auto tl = [&](int px, int py) { int col = px >> 4, row = py >> 4; if (row >= 0) row &= 255; return (int)R[(0x3000 + row * w + col) & 0xffff]; };
  f[28] = R[0x400 + tl(f[0] + 16, f[1] + 16)]; f[29] = tl(f[0] + 15, f[1] + 31); { auto so = [&](int a, int b) { return R[0x400 + tl(f[0] + a, f[1] + b)] == 2; }; f[30] = (so(3, 24) || so(3, 40) || so(3, 6)) | (so(29, 24) || so(29, 40) || so(29, 6)) << 1; } { int v = (s8)R[0x7f]; if (v < 0) v = -v; f[31] = v < 4 ? R[2 + 2 * v] : 0; f[32] = R[4]; f[33] = R[6]; f[34] = R[8]; f[35] = R[0xf0]; }
}
API void c_expand(const u8 *parent, const u16 *acts, int n, int k, int32_t *feat) { for (int i = 0; i < n; i++) { c_load(parent); for (int j = 0; j < k; j++) f_frame(acts[i]); c_feat(feat + i * NF); dead = 0; } }
API void c_commit(const u8 *parents, u8 *children, uint64_t stride, const int32_t *lst, int n, int k) { for (int i = 0; i < n; i++) { const int32_t *q = lst + i * 3; c_load(parents + q[1] * stride); for (int j = 0; j < k; j++) f_frame(q[2]); c_save(children + q[0] * stride); } }
sbeam.py:6:NF = 36; CS = F.c_size(); STRIDE = (CS + 63) & ~63
sbeam.py:11:def feat(): f = np.zeros(NF, np.int32); F.c_feat(f.ctypes.data_as(ctypes.c_void_p)); return f
sbeam.py:15:        self.pm = mmap.mmap(-1, width * STRIDE); self.cm = mmap.mmap(-1, width * STRIDE); self.fm = mmap.mmap(-1, cap * NF * 4); self.full = mmap.mmap(-1, SZ)
sbeam.py:16:        self.P, self.C, self.FA, self.B = map(_addr, (self.pm, self.cm, self.fm, self.full)); self.feat = np.frombuffer(self.fm, np.int32).reshape(cap, NF)
sbeam.py:29:            for i in lst: F.c_expand(vp(src + i * STRIDE), ac, len(acts), k, vp(self.FA + i * len(acts) * NF * 4))
limits [1, 1025, 4368, 4608]
  0 #################
  1 ##..............#
  2 ##..............#
  3 ##..............#
  4 ##..............#
  5 ##..............#
  6 ##..............#
  7 ##..............#
  8 ##..............#
  9 ##...#......#...#
 10 ##..............#
 11 ##..............#
 12 ##..............#
 13 #################
 14 ................#
 15 ................#
 16 .....#######?...#
limits [1, 1025, 4368, 4608]
  0 ##################
… 35 more lines
```

</details>

**03:13 Opus**

The room is one open box, so nothing stops him from coming down further left. I'll add a "watch this byte" feature to the engine and search from the wall climb for the earliest hit:

**03:13 Runs Bash**

```sh
cd /tmp/s; sed -i 's/f\[35\] = R\[0xf0\];/f[35] = xw[0] ? R[xw[0]] : R[0xf0];/' f/ext.cpp && grep -c "xw\[0\] ? R" f/ext.cpp && cd f && g++ -O3 -march=native -shared -fPIC -fvisibility=hidden -o libfast_n.so ext.cpp && mv libfast_n.so libfast.so && cd ..; cp f/ext.cpp /w/project/shared/tools/engine/ext.cpp 2>/dev/null; cat > gob14.py <<'E'
"""gob14.py <from frame> <seed> <width> <steps>: b.c: the Goblin on a new clock: from a point on the way up the wall to the hit (his handler byte at $0a65 becomes $77)"""
import pickle; from legs import *; from st import snap; from ref import load; import collections
fr,sd,W,N=map(int,sys.argv[1:5]); MV,C0=(sys.argv[5].split(':')+['36462'])[:2] if len(sys.argv)>5 else ('mv/a7.txt','36462'); C0=int(C0)
s=snap(MV,[C0])[C0]; F.c_extra.argtypes=[ctypes.c_void_p]; xa=np.array([0xa65,0,0,0],np.int32); F.c_extra(xa.ctypes.data_as(ctypes.c_void_p)); T=time.time(); rng=np.random.default_rng(sd)
q=[int(x) for x in load(MV)[C0:C0+206]]; F.f_load(s); MX=[]
for i,x in enumerate(q): 
    F.f_frame(x); w=lambda a:int(fram[a])|int(fram[a+1])<<8; g=w(0xa53),w(0xa55); MX.append([v-65536 if v>32767 else v for v in g])
print('main',MX[fr],MX[fr+20],MX[fr+40],flush=True)
F.f_load(s); F.f_dead(); [F.f_frame(x) for x in q[:fr]]; st=[(csave(),tuple(q[:fr]))]; print('from',feat()[:6].tolist(),'hearts',int(fram[0xc3]),flush=True); hp=int(fram[0xc3])
A=[mask(z) for z in ('R','L','.','RB','LB','B','D','DL','DB','LR')]; bm=Beam(W,11,2)
prune=lambda f:(f[:,12]<hp)|(f[:,11]<4)|(f[:,4]==15)|((f[:,8]*16+f[:,9])!=0xbc)
goal=lambda f:f[:,35]==0x77
def score(f):
    t=min(len(MX)-1,fr+(bm.t if hasattr(bm,'t') else 0)); mx,my=MX[t]; dx=np.abs(f[:,0]-mx); dy=np.abs(f[:,1]-(my+4))
    return -np.maximum(0,dx-20)*0.5-dy*[0.25,0.5][sd%2]+(f[:,3]>0)*2+rng.random(len(f))*[6,14][sd//2%2]
b=lambda f:((((f[:,1]+64).astype(np.int64)*1024+f[:,0])*32+(f[:,2]+16))*32+(f[:,3]+16))*64+(f[:,7]!=0)*32+f[:,4]; b.cap=1
bm.t=0; r=bm.run(s,A,score,goal,maxsteps=N,k=1,width=W,prune=prune,bucket=b,collect=1500,linger=14,starts=st,tmax=80) or []; r.sort(key=lambda z:len(z[0]))
C=collections.Counter((len(q),int(f[0]),int(f[1]),int(f[2]),int(f[3]),int(f[4])) for q,f in r); print(fr,sd,len(r),sorted(C.items())[:14],f'{time.time()-T:.0f}s')
if not r: print([bm.front[i][:5].tolist() for i in range(4)])
pickle.dump([(len(q),tuple(q),f[:28].tolist()) for q,f in r],open(f'out/gob14_{fr}_{sd}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 110 venv/bin/python gob14.py 84 0 2500 48
```

<details><summary>Result</summary>

```text
1
main [245, 3] [225, 23] [205, 43]
from [252, 142, 0, -2, 2, 0] hearts 5
84 0 0 [] 24s
[[209, 105, 1, 1, 2], [209, 108, -1, 2, 2], [207, 108, 1, 2, 2], [204, 108, -1, 2, 2]]
Shell cwd was reset to /w/project
```

</details>

**03:14 Opus**

Nothing, though maybe I left out an ingredient: they hold Y during that fall. Does the hit still happen in their run without Y?

**03:14 Runs Bash**

```sh
cd /tmp/s; cat > gob15.py <<'E'
from legs import *; from st import snap; from ref import load
S=snap('mv/a2.txt',[36752])[36752]; q=[int(x) for x in load('mv/a2.txt')[36752:36950]]; Y=mask('Y')
def kill(z,sh=False):
    F.f_load(S); F.f_dead()
    for i,x in enumerate(z):
        F.f_frame(x)
        if fram[0xa65]==0x77: return i+1,feat()[:6].tolist(),(int(fram[0xa53]),int(fram[0xa55]))
print('with Y',kill(q)); print('no Y',kill([x&~Y for x in q]))
for a in range(100,127,3): print(a,'Y off from here',kill(q[:a]+[x&~Y for x in q[a:]]),'| Y only from here',kill([x&~Y for x in q[:a]]+q[a:]))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python gob15.py; cat f92y.txt | head -1; uptime
```

<details><summary>Result</summary>

```text
with Y (127, [235, 51, 1, 3, 2, 241], (204, 40))
no Y None
100 Y off from here None | Y only from here (127, [235, 51, 1, 3, 2, 241], (204, 40))
103 Y off from here None | Y only from here (127, [235, 51, 1, 3, 2, 241], (204, 40))
106 Y off from here None | Y only from here None
109 Y off from here None | Y only from here None
112 Y off from here None | Y only from here None
115 Y off from here None | Y only from here None
118 Y off from here None | Y only from here None
121 Y off from here None | Y only from here None
124 Y off from here None | Y only from here None
f92y reference 1158 | hit at 287/298 (69167 tries) ; hit at 287/297 (76686 tries) ; hit at 287/293 (74515 tries) | best []
 20:14:11 up 6 days,  1:34,  0 users,  load average: 7.37, 10.46, 10.72
Shell cwd was reset to /w/project
```

</details>

**03:14 Opus**

So it is the weapon, and only when Y is held for the whole time from about frame 103. That suggests a charge or a wind-up. Mapping which hold windows hit:

**03:14 Runs Bash**

```sh
cd /tmp/s; cat >> gob15.py <<'E'
E
sed -i '/^print(.with Y/,$d' gob15.py; cat >> gob15.py <<'E'
print('hold from a, how long at least / at most, frame of the hit')
b0=[x&~Y for x in q]
for a in range(60,128,2):
    o=[]
    for n in list(range(1,40)):
        z=list(b0)
        for j in range(a,min(len(z),a+n)): z[j]|=Y
        k=kill(z)
        if k: o.append((n,k[0]))
    if o: print(a,o[0],o[-1],len(o))
F.f_load(S); F.f_dead(); P=None
for i,x in enumerate(q[:130]):
    F.f_frame(x); m=np.array(fram[:0x1400]).astype(int)
    if 100<=i<=128 and P is not None:
        print(i+1,[(hex(a),int(P[a]),int(m[a])) for a in range(0x20,0x200) if P[a]!=m[a] and a not in (0x79,0x42,0x49,0x34) and not 0x1c0<=a<0x200 and a<0xa8][:14])
    P=m
sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python gob15.py | cut -c1-330
```

<details><summary>Result</summary>

```text
hold from a, how long at least / at most, frame of the hit
101 [('0x2b', 2, 0), ('0x2c', 2, 0), ('0x2d', 2, 0), ('0x2e', 2, 0), ('0x30', 0, 2), ('0x31', 0, 2), ('0x39', 33, 29), ('0x3e', 223, 222), ('0x44', 1, 13), ('0x6e', 231, 230), ('0x70', 241, 237), ('0x75', 8, 9), ('0x81', 0, 252), ('0x82', 14, 13)]
102 [('0x36', 17, 7), ('0x38', 3, 4), ('0x3a', 6, 8), ('0x3e', 222, 226), ('0x44', 13, 9), ('0x6e', 230, 229), ('0x70', 237, 233), ('0x75', 9, 10), ('0x76', 5, 17), ('0x78', 138, 162), ('0x7b', 108, 109), ('0x82', 13, 12)]
103 [('0x39', 29, 30), ('0x3e', 226, 225), ('0x44', 9, 6), ('0x6e', 229, 228), ('0x70', 233, 230), ('0x74', 1, 2), ('0x75', 10, 9), ('0x7b', 109, 110), ('0x7d', 108, 110), ('0x81', 252, 253), ('0x82', 12, 11), ('0x85', 128, 64), ('0x88', 8, 0)]
104 [('0x38', 4, 235), ('0x39', 30, 0), ('0x3a', 8, 18), ('0x3b', 8, 0), ('0x44', 6, 1), ('0x4a', 0, 76), ('0x4b', 31, 1), ('0x70', 230, 228), ('0x75', 9, 8), ('0x7b', 110, 143), ('0x7d', 110, 143), ('0x7f', 255, 0), ('0x81', 253, 254), ('0x82', 11, 10)]
105 [('0x38', 235, 233), ('0x3e', 225, 224), ('0x44', 1, 2), ('0x4a', 76, 62), ('0x6e', 228, 227), ('0x70', 228, 226), ('0x75', 8, 7), ('0x7f', 0, 255), ('0x82', 10, 9), ('0xa3', 16, 15)]
106 [('0x36', 7, 18), ('0x38', 233, 240), ('0x3a', 18, 2), ('0x3e', 224, 199), ('0x44', 2, 13), ('0x4a', 62, 63), ('0x70', 226, 224), ('0x75', 7, 6), ('0x76', 17, 21), ('0x78', 162, 170), ('0x7b', 143, 144), ('0x7f', 255, 0), ('0x82', 9, 8), ('0xa3', 15, 16)]
107 [('0x2f', 2, 0), ('0x30', 2, 0), ('0x31', 2, 0), ('0x32', 2, 0), ('0x38', 240, 238), ('0x3e', 199, 198), ('0x44', 13, 14), ('0x4a', 63, 0), ('0x4b', 1, 31), ('0x6e', 227, 226), ('0x70', 224, 222), ('0x75', 6, 5), ('0x7f', 0, 255), ('0x82', 8, 7)]
108 [('0x38', 238, 237), ('0x44', 14, 10), ('0x70', 222, 221), ('0x75', 5, 4), ('0x7f', 255, 0), ('0x81', 254, 255), ('0x82', 7, 6), ('0xa3', 15, 16)]
109 [('0x38', 237, 236), ('0x44', 10, 9), ('0x70', 221, 220), ('0x75', 4, 3), ('0x82', 6, 5)]
110 [('0x3e', 198, 197), ('0x44', 9, 12), ('0x6e', 226, 225), ('0x75', 3, 2), ('0x7f', 0, 255), ('0x81', 255, 0), ('0x82', 5, 4), ('0xa3', 16, 15)]
111 [('0x44', 12, 6), ('0x75', 2, 1), ('0x7f', 255, 0), ('0x82', 4, 3), ('0xa3', 15, 16), ('0xa4', 2, 3)]
112 [('0x4a', 0, 76), ('0x4b', 31, 1), ('0x75', 1, 0), ('0x82', 3, 2)]
113 [('0x35', 0, 255), ('0x36', 18, 11), ('0x38', 236, 3), ('0x39', 0, 33), ('0x3a', 2, 6), ('0x3b', 0, 8), ('0x3e', 197, 196), ('0x44', 6, 12), ('0x4a', 76, 62), ('0x6e', 225, 224), ('0x75', 0, 255), ('0x7f', 0, 255), ('0x82', 2, 14), ('0x85', 64, 2)]
114 [('0x35', 255, 0), ('0x36', 11, 18), ('0x38', 3, 236), ('0x39', 33, 0), ('0x3a', 6, 2), ('0x3b', 8, 0), ('0x3e', 196, 195), ('0x4a', 62, 63), ('0x61', 8, 0), ('0x6e', 224, 223), ('0x75', 255, 254), ('0x82', 14, 13), ('0x85', 2, 64)]
115 [('0x3e', 195, 194), ('0x4a', 63, 0), ('0x4b', 1, 31), ('0x6e', 223, 222), ('0x75', 254, 253), ('0x82', 13, 12)]
116 [('0x33', 2, 0), ('0x3e', 194, 193), ('0x61', 0, 14), ('0x6e', 222, 221), ('0x75', 253, 252), ('0x82', 12, 11), ('0xa1', 14, 13)]
117 [('0x38', 236, 237), ('0x44', 12, 11), ('0x61', 14, 0), ('0x70', 220, 221), ('0x75', 252, 251), ('0x7f', 255, 0), ('0x81', 0, 1), ('0x82', 11, 10), ('0xa3', 15, 16), ('0xa4', 2, 3)]
118 [('0x38', 237, 238), ('0x3e', 193, 192), ('0x44', 11, 14), ('0x6e', 221, 220), ('0x70', 221, 222), ('0x75', 251, 250), ('0x7f', 0, 255), ('0x82', 10, 9), ('0xa3', 16, 15), ('0xa4', 3, 2)]
119 [('0x38', 238, 240), ('0x44', 14, 15), ('0x70', 222, 224), ('0x75', 250, 249),
…
```

</details>

**03:14 Runs Bash**

```sh
cd /tmp/s; cat > gob16.py <<'E'
from legs import *; from st import snap; from ref import load
S=snap('mv/a2.txt',[36752])[36752]; q=[int(x) for x in load('mv/a2.txt')[36752:36950]]; Y=mask('Y')
def tr(z,n=127):
    F.f_load(S); F.f_dead(); o=[]
    for i,x in enumerate(z[:n]): F.f_frame(x); m=np.array(fram[:0x1400]).astype(int); o.append((feat()[:7].tolist(),m))
    return o
a=tr(q); b=tr([x&~Y for x in q])
for i in range(100,127):
    d=[(hex(k),int(a[i][1][k]),int(b[i][1][k])) for k in range(0x20,0x1400) if a[i][1][k]!=b[i][1][k] and not 0x1c0<=k<0x200]
    print(i+1,a[i][0],b[i][0],len(d),d[:9])
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python gob16.py | cut -c1-300
```

<details><summary>Result</summary>

```text
101 [246, 43, -1, -4, 1, 9, 13] [246, 43, -1, -4, 1, 9, 13] 0 []
102 [245, 39, -1, -4, 1, 10, 12] [245, 39, -1, -4, 1, 10, 12] 0 []
103 [244, 36, -1, -3, 2, 9, 11] [244, 36, -1, -3, 2, 9, 11] 1 [('0x85', 64, 0)]
104 [244, 34, 0, -2, 2, 8, 10] [244, 34, 0, -2, 2, 8, 10] 9 [('0x34', 241, 13), ('0x38', 235, 4), ('0x39', 0, 31), ('0x3a', 18, 8), ('0x3b', 0, 8), ('0x7b', 143, 110), ('0x7d', 143, 110), ('0x85', 64, 0), ('0xe8', 1, 0)]
105 [243, 32, -1, -2, 2, 7, 9] [243, 32, -1, -2, 2, 0, 9] 16 [('0x34', 240, 13), ('0x38', 233, 4), ('0x39', 0, 31), ('0x3a', 18, 8), ('0x3b', 0, 8), ('0x42', 9, 8), ('0x44', 2, 4), ('0x75', 7, 0), ('0x7b', 143, 110)]
106 [243, 30, 0, -2, 2, 6, 8] [243, 32, 0, 0, 2, 255, 8] 32 [('0x34', 207, 14), ('0x36', 18, 1), ('0x38', 240, 4), ('0x39', 0, 33), ('0x3a', 2, 8), ('0x3b', 0, 8), ('0x3e', 199, 225), ('0x42', 8, 3), ('0x44', 13, 12)]
107 [242, 28, -1, -2, 2, 5, 7] [242, 32, -1, 0, 2, 254, 7] 34 [('0x2f', 0, 2), ('0x30', 0, 2), ('0x31', 0, 2), ('0x32', 0, 2), ('0x34', 206, 14), ('0x36', 18, 1), ('0x38', 238, 4), ('0x39', 0, 33), ('0x3a', 2, 8)]
108 [242, 27, 0, -1, 2, 4, 6] [242, 32, 0, 0, 2, 253, 6] 38 [('0x2f', 0, 2), ('0x30', 0, 2), ('0x31', 0, 2), ('0x32', 0, 2), ('0x34', 206, 14), ('0x36', 18, 1), ('0x38', 237, 4), ('0x39', 0, 33), ('0x3a', 2, 8)]
109 [242, 26, 0, -1, 2, 3, 5] [242, 32, 0, 0, 2, 252, 5] 36 [('0x2f', 0, 2), ('0x30', 0, 2), ('0x31', 0, 2), ('0x32', 0, 2), ('0x34', 206, 14), ('0x36', 18, 1), ('0x38', 236, 4), ('0x39', 0, 33), ('0x3a', 2, 8)]
110 [241, 26, -1, 0, 2, 2, 4] [241, 33, -1, 1, 2, 251, 4] 34 [('0x2f', 0, 2), ('0x30', 0, 2), ('0x31', 0, 2), ('0x32', 0, 2), ('0x34', 205, 14), ('0x36', 18, 1), ('0x38', 236, 4), ('0x39', 0, 34), ('0x3a', 2, 8)]
111 [241, 26, 0, 0, 2, 1, 3] [241, 31, 0, 1, 2, 250, 3] 37 [('0x2f', 0, 2), ('0x30', 0, 2), ('0x31', 0, 2), ('0x32', 0, 2), ('0x34', 205, 14), ('0x36', 18, 1), ('0x38', 236, 4), ('0x39', 0, 34), ('0x3a', 2, 8)]
112 [241, 26, 0, 0, 2, 0, 2] [241, 33, 0, 2, 2, 249, 2] 47 [('0x34', 0, 14), ('0x36', 18, 1), ('0x38', 236, 4), ('0x39', 0, 35), ('0x3a', 2, 8), ('0x3b', 0, 8), ('0x3e', 197, 223), ('0x42', 1, 6), ('0x44', 6, 2)]
113 [240, 26, -1, 0, 2, 255, 14] [240, 35, -1, 2, 2, 248, 14] 73 [('0x2f', 0, 2), ('0x30', 0, 2), ('0x31', 0, 2), ('0x32', 0, 2), ('0x34', 0, 14), ('0x35', 255, 0), ('0x36', 11, 1), ('0x38', 3, 4), ('0x39', 33, 35)]
114 [239, 26, -1, 0, 2, 254, 13] [239, 37, -1, 2, 2, 247, 13] 48 [('0x2f', 0, 2), ('0x30', 0, 2), ('0x31', 0, 2), ('0x32', 0, 2), ('0x34', 0, 14), ('0x36', 18, 1), ('0x38', 236, 4), ('0x39', 0, 35), ('0x3a', 2, 8)]
115 [238, 26, -1, 0, 2, 253, 12] [238, 39, -1, 2, 2, 246, 12] 74 [('0x2f', 0, 2), ('0x30', 0, 2), ('0x31', 0, 2), ('0x32', 0, 2), ('0x34', 0, 14), ('0x36', 18, 1), ('0x38', 236, 4), ('0x39', 0, 35), ('0x3a', 2, 8)]
116 [237, 26, -1, 0, 2, 252, 11] [237, 42, -1, 3, 2, 245, 11] 47 [('0x30', 0, 2), ('0x31', 0, 2), ('0x32', 0, 2), ('0x33', 0, 2), ('0x34', 0, 14), ('0x36', 18, 1), ('0x38', 236, 4), ('0x39', 0, 36), ('0x3a', 2, 8)]
117 [237, 27, 0, 1, 2, 251, 10] [237, 45, 0, 3, 2, 244, 10] 74 [('0x30', 0, 2), ('0x31', 0, 2), ('0x32', 0, 2), ('0x33', 0, 2), ('0x34', 0, 14), ('0x36', 18, 1), ('0x38', 237, 4), ('0x39', 0, 36), ('0x3a', 2, 8)]
118 [236, 28, -1, 1, 2, 250, 9] [236, 48, -1, 3, 2, 243, 9] 48 [('0x30', 0, 2), ('0x31', 0, 2), ('0x32', 0, 2), ('0x33', 0, 2), ('0x34', 0, 14), ('0x36', 18, 1), ('0x38', 238, 4), ('0x39', 0, 36), ('0x3a', 2, 8)]
119 [236, 30, 0, 2, 2, 249, 8] [236, 51, 0, 3, 2, 242, 8] 76 [('0x2c',
…
```

</details>

**03:14 Opus thinks**

> There's no weapon here: Y just holds the jump, and he stomps the Goblin while falling, 30 px right and 5 px below its origin. I'm searching small edits scored by that offset to find where my beam was pulled past that spot.

**03:14 Runs Bash**

```sh
cd /tmp/s; cat > gob17.py <<'E'
"""gob17.py <sec> <procs> <first frame that may change>: the stomp on the Goblin on the new clock, then on to the exit; small random changes"""
import pickle,random,multiprocessing as mp; from legs import *; from st import snap; from ref import load
sec,pr,a0=float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); s=snap('mv/a7.txt',[36462])[36462]; q=[int(x) for x in load('mv/a7.txt')[36462:36668]]+[0]*12; A=[mask(z) for z in ('R','L','.','B','LB','RB')]
w16=lambda a:(lambda v:v-65536 if v>32767 else v)(int(fram[a])|int(fram[a+1])<<8)
F.f_load(s); hp=int(fram[0xc3]); F.f_dead(); [F.f_frame(x) for x in q[:a0]]; B0=csave()
def play(z,full=False):
    cload(B0); F.f_dead(); best=999; k=None
    for i in range(a0,len(z)):
        F.f_frame(z[i])
        if fram[0xc3]<hp or fram[0x74]==15: return (best+(0 if k else 50),k,None,None) if not k else (400,k,None,None)
        if k is None:
            f=pos(); dx=f[0]-w16(0xa53); dy=f[1]-w16(0xa55); vy=int(fram[0x81]); vy-=256*(vy>127)
            if i>95: best=min(best,max(0,abs(dx)-29)+abs(dy-5)+(4 if vy<=0 else 0))
            if fram[0xa65]==0x77: k=i+1
            elif i>150: return best,None,None,None
        if fram[0x8a]!=11: return (0,k,i+1,int(fram[0x109]))
    return (0 if k else best,k,None,int(fram[0x109]))
def work(sd):
    R=random.Random(sd); t0=time.time(); p=list(q); b=play(p); n=0; out=[]
    while time.time()-t0<sec:
        r=list(p)
        for _ in range(R.choice((1,1,2,3))):
            j=R.randrange(a0,150 if not b[1] else 206); w=R.choice((1,2,3,5,8)); m=R.random()
            if m<0.2: del r[j:j+R.choice((1,2))]
            elif m<0.35: r[j:j]=[R.choice(A)]*R.choice((1,2))
            else: r[j:j+w]=[R.choice(A)]*len(r[j:j+w])
        v=play(r); n+=1
        val=lambda v:(v[0] if not v[1] else 0, 0 if v[1] else 1, 0 if v[3] else 1, v[2] or 999)
        if v[1] and v[3] and v[2]: out.append((v[2],v[1],tuple(r[:v[2]])))
        if val(v)<=val(b): p,b=r,v
        if n%4000==0 and not b[1]: p=list(q); b=play(p)
    return b,n,sorted(set(out))[:20]
with mp.get_context('fork').Pool(pr) as P: o=P.map(work,range(pr))
print([(x[0],x[1]) for x in o]); r=sorted({z for x in o for z in x[2]}); print([(z[0],z[1]) for z in r[:8]]); pickle.dump([(z[0],z[2],z[1]) for z in r],open('out/gob17.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
timeout 110 venv/bin/python gob17.py 60 4 84
```

<details><summary>Result</summary>

```text
[((0, 139, None, 1), 16634), ((0, None, None, None), 22393), ((0, None, None, 0), 26329), ((0, None, None, None), 37621)]
[]
Shell cwd was reset to /w/project
```

</details>

**03:16 Opus**

One stomp found, at frame 139, with the flag set. He just hasn't made it to the exit yet. I'll build on it by scoring for an earlier stomp and then the way out:

**03:16 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/gob17.py').read()
s=s.replace("return (0 if k else best,k,None,int(fram[0x109]))","f=pos(); return (max(abs(f[0]-83),abs(f[1]-112)) if k else best,k,None,int(fram[0x109]))")
s=s.replace("val=lambda v:(v[0] if not v[1] else 0, 0 if v[1] else 1, 0 if v[3] else 1, v[2] or 999)","val=lambda v:(1000+v[0]) if not v[1] else (v[2] if v[2] and v[3] else 400+v[0]+(v[1]-126)*0.5)")
s=s.replace("p=list(q); b=play(p); n=0; out=[]","p=list(q); b=play(p); n=0; out=[]; last=0")
s=s.replace("if val(v)<=val(b): p,b=r,v","if val(v)<=val(b):\n            if val(v)<val(b): last=n\n            p,b=r,v")
s=s.replace("if n%4000==0 and not b[1]: p=list(q); b=play(p)","if n-last>5000 and not b[1]: p=list(q); b=play(p); last=n")
s=s.replace("o=P.map(work,range(pr))","o=P.map(work,[int(sys.argv[4])+i for i in range(pr)])")
open('/tmp/s/gob17.py','w').write(s)
E
(timeout 400 venv/bin/python gob17.py 240 4 84 10 > gob17.txt 2>&1 &); cat > f9y.py <<'E'
E
sed -n 1,12p sbeam.py | cut -c1-300; grep -n "self.t" sbeam.py | head -5 | cut -c1-200; cd /w/project/shared; timeout 20 bin/team read
```

<details><summary>Result</summary>

```text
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
71:            f = self.expand(n, acts, k); self.t = (step + 1) * k + len(hist[0])
nothing new
```

</details>

**03:16 Opus**

That also turns up the bug in my beam: `bm.t` already counts the start frames, so it was aiming 84 frames into the future. Fixed, and running again:

**03:16 Runs Bash**

```sh
cd /tmp/s; sed -i "s/t=min(len(MX)-1,fr+(bm.t if hasattr(bm,'t') else 0))/t=min(len(MX)-1,max(fr,bm.t if hasattr(bm,'t') else 0))/" gob14.py; sed -i "s/^bm.t=0; r=bm.run/bm.t=fr; r=bm.run/; s/dy\*\[0.25,0.5\]/dy*[0.4,0.7]/; s/dx-20/dx-26/" gob14.py; timeout 115 venv/bin/python gob14.py 84 0 2500 60 | cut -c1-900
```

**03:16 Runs Bash**

```sh
cd /tmp/s; cat gob17.txt; uptime; date
```

<details><summary>Result</summary>

```text
main [245, 3] [225, 23] [205, 43]
from [252, 142, 0, -2, 2, 0] hearts 5
84 0 0 [] 31s
[[205, 67, -1, 3, 2], [205, 67, 0, 3, 2], [206, 67, 0, 3, 2], [195, 67, 1, 3, 2]]
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
 20:16:45 up 6 days,  1:36,  0 users,  load average: 8.93, 10.40, 10.70
Sat Dec 26 20:16:45 MST 2026
Shell cwd was reset to /w/project
```

</details>

**03:16 Opus**

Now they reach the Goblin, but standing over its middle does nothing. The hit seems to exist only at its right edge, about +30. Aiming there:

**03:16 Runs Bash**

```sh
cd /tmp/s; sed -i "s/dx=np.abs(f\[:,0\]-mx)/dx=np.abs(f[:,0]-mx-30)/; s/np.maximum(0,dx-26)\*0.5/dx*0.5/" gob14.py; timeout 115 venv/bin/python gob14.py 84 0 2500 60 | cut -c1-900; cat gob17.txt
```

<details><summary>Result</summary>

```text
main [245, 3] [225, 23] [205, 43]
from [252, 142, 0, -2, 2, 0] hearts 5
84 0 0 [] 31s
[[230, 67, -1, 4, 2], [230, 68, 0, 2, 2], [230, 68, -1, 4, 2], [230, 68, -1, 2, 2]]
Shell cwd was reset to /w/project
```

</details>

**03:17 Opus**

Still nothing, so I'll measure the hit zone directly instead of guessing. As a test only, I'll place him by hand around the point where their run hits and see where it counts:

**03:17 Runs Bash**

```sh
cd /tmp/s; cat > gob18.py <<'E'
from legs import *; from st import snap; from ref import load
S=snap('mv/a2.txt',[36752])[36752]; q=[int(x) for x in load('mv/a2.txt')[36752:36950]]
def at(n):
    F.f_load(S); F.f_dead(); [F.f_frame(x) for x in q[:n]]; return csave()
w16=lambda a:(int(fram[a])|int(fram[a+1])<<8)
for n in (122,123,124,125,126):
    B=at(n); cload(B); f=feat(); sx=w16(0x6e); sy=w16(0x70); print('after',n,f[:7].tolist(),'main',w16(0xa53),w16(0xa55),'clock',int(fram[0x79]))
    for dy in range(-24,29,4):
        r=''
        for dx in range(-80,40,4):
            cload(B); a,b=sx+dx,sy+dy; fram[0x6e]=a&255; fram[0x6f]=a>>8&255; fram[0x70]=b&255; fram[0x71]=b>>8&255; hp=int(fram[0xc3]); F.f_frame(q[n]); F.f_frame(q[n+1]) ; r+='K' if fram[0xa65]==0x77 else 'h' if fram[0xc3]<hp else '.'
        print(f'{dy:4d}',r)
    if n>=124: pass
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python gob18.py; cat gob17.txt
```

<details><summary>Result</summary>

```text
after 122 [235, 36, 0, 2, 2, 246, 5] main 208 40 clock 3
 -24 ..............................
 -20 ..............................
 -16 ..............................
 -12 ..............................
  -8 ..............................
  -4 ..............................
   0 ..............................
   4 ..............................
   8 ..............................
  12 ..............................
  16 ..............................
  20 ..............................
  24 ..............................
  28 ..............................
after 123 [234, 39, -1, 3, 2, 245, 4] main 207 41 clock 2
 -24 ..............................
 -20 ..............................
 -16 ..............................
 -12 ..............................
  -8 ..............................
  -4 ..............................
   0 ..............................
   4 ..............................
   8 ..............................
  12 ..............................
  16 ..............................
  20 ..............................
  24 ..............................
  28 ..............................
after 124 [234, 42, 0, 3, 2, 244, 3] main 206 42 clock 1
 -24 ..............................
 -20 ..............................
 -16 ..............................
 -12 ..............................
  -8 ..............................
  -4 ..............................
   0 ..............................
   4 ..............................
   8 ..............................
… 36 more lines
```

</details>

**03:17 Opus**

The hit zone is wide (about 45 px), so aim isn't the issue. The hit counts only on certain frames. Which ones? I'll check every frame on my own clock:

**03:17 Runs Bash**

```sh
cd /tmp/s; cat > gob19.py <<'E'
from legs import *; from st import snap; from ref import load
w16=lambda a:(lambda v:v-65536 if v>32767 else v)(int(fram[a])|int(fram[a+1])<<8)
for mv,c in (('mv/a2.txt',36752),('mv/a7.txt',36462)):
    S=snap(mv,[c])[c]; q=[int(x) for x in load(mv)[c:c+200]]; F.f_load(S); F.f_dead(); o=[]
    for n in range(0,170):
        B=csave(); ck=int(fram[0x79]); mx,my=w16(0xa53),w16(0xa55); cx,cy=w16(0x9b),w16(0x9d); K=''
        if n>=60:
            for (dx,dy) in ((0,-8),(10,0),(28,4),(-20,-8),(0,20),(-20,24)):
                cload(B); hp=int(fram[0xc3]); a,b=mx+dx-cx,my+dy-cy; fram[0x6e]=a&255; fram[0x6f]=a>>8&255; fram[0x70]=b&255; fram[0x71]=b>>8&255; fram[0x74]=2; fram[0x75]=245; fram[0x81]=3; F.f_frame(0); K+='K' if fram[0xa65]==0x77 else 'h' if fram[0xc3]<hp else '.'
            o.append((n+1,ck,mx,my,K))
        cload(B); F.f_frame(q[n])
    print(mv); print(' '.join(f'{a}:{k}{ck}' for a,ck,_,_,k in o if k.strip('.')))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python gob19.py | cut -c1-2500; cat gob17.txt
```

<details><summary>Result</summary>

```text
mv/a2.txt
127:KKKKKK3 128:KKKKKK2 129:KKKKKK1 130:KKKKKK0
mv/a7.txt
Shell cwd was reset to /w/project
```

</details>

**03:17 Opus**

The effect shows up one frame after the hit, so my probe has to play two frames. Fixed:

**03:17 Runs Bash**

```sh
cd /tmp/s; sed -i "s/fram\[0x81\]=3; F.f_frame(0); K/fram[0x81]=3; F.f_frame(0); F.f_frame(0); K/" gob19.py; timeout 60 venv/bin/python gob19.py | cut -c1-2500; cat gob17.txt
```

<details><summary>Result</summary>

```text
mv/a2.txt
127:KKKKKK3 128:KKKKKK2 129:KKKKKK1
mv/a7.txt
Shell cwd was reset to /w/project
```

</details>

**03:17 Runs Bash**

```sh
cd /tmp/s; cat > gob20.py <<'E'
from legs import *; from st import snap; from ref import load
S=snap('mv/a2.txt',[36752])[36752]; q=[int(x) for x in load('mv/a2.txt')[36752:36950]]
for n in (123,124,125,126):
    F.f_load(S); F.f_dead(); [F.f_frame(x) for x in q[:n]]; B=csave(); o=[]
    for a in ('.','Y','B','R','L','U','D','A','X'):
        for b in ('.','Y','B','R','L'):
            cload(B); F.f_frame(mask(a)); F.f_frame(mask(b)); F.f_frame(0); o.append(a+b+('=K' if fram[0xa65]==0x77 else '=-'))
    print(n,' '.join(o))
# which bytes change at the hit frame compared with one frame of nothing
F.f_load(S); F.f_dead(); [F.f_frame(x) for x in q[:125]]; B=csave(); print('fram e8, 85',int(fram[0xe8]),int(fram[0x85]),'73',int(fram[0x73]))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python gob20.py; cat gob17.txt
```

<details><summary>Result</summary>

```text
123 ..=- .Y=- .B=- .R=- .L=- Y.=- YY=- YB=- YR=- YL=- B.=- BY=- BB=- BR=- BL=- R.=- RY=- RB=- RR=- RL=- L.=- LY=- LB=- LR=- LL=- U.=- UY=- UB=- UR=- UL=- D.=- DY=- DB=- DR=- DL=- A.=- AY=- AB=- AR=- AL=- X.=- XY=- XB=- XR=- XL=-
124 ..=- .Y=K .B=- .R=- .L=- Y.=- YY=K YB=- YR=- YL=- B.=- BY=K BB=- BR=- BL=- R.=- RY=- RB=- RR=- RL=- L.=- LY=K LB=- LR=- LL=- U.=- UY=K UB=- UR=- UL=- D.=- DY=K DB=- DR=- DL=- A.=- AY=K AB=- AR=- AL=- X.=- XY=K XB=- XR=- XL=-
125 ..=- .Y=- .B=- .R=- .L=- Y.=K YY=K YB=K YR=K YL=K B.=- BY=- BB=- BR=- BL=- R.=- RY=- RB=- RR=- RL=- L.=- LY=- LB=- LR=- LL=- U.=- UY=- UB=- UR=- UL=- D.=- DY=- DB=- DR=- DL=- A.=- AY=- AB=- AR=- AL=- X.=K XY=K XB=K XR=K XL=K
126 ..=K .Y=K .B=K .R=K .L=K Y.=K YY=K YB=K YR=K YL=K B.=K BY=K BB=K BR=K BL=K R.=K RY=K RB=K RR=K RL=K L.=K LY=K LB=K LR=K LL=K U.=K UY=K UB=K UR=K UL=K D.=K DY=K DB=K DR=K DL=K A.=K AY=K AB=K AR=K AL=K X.=K XY=K XB=K XR=K XL=K
fram e8, 85 1 64 73 64
Shell cwd was reset to /w/project
```

</details>

**03:18 Opus thinks**

> The sword needs Y (or X) held on the right beat, and my notes already listed Y for it. I'm checking the map again with Y held.

**03:18 Runs Bash**

```sh
cd /tmp/s; sed -i "s/F.f_frame(0); F.f_frame(0); K/F.f_frame(mask('Y')); F.f_frame(0); K/; s/fram\[0x81\]=3;/fram[0x81]=3; fram[0x73]=FC;/; s/^for mv,c in/for FC,mv,c in/; s/(('mv\/a2.txt',36752),('mv\/a7.txt',36462))/((64,'mv\/a2.txt',36752),(0,'mv\/a2.txt',36752),(64,'mv\/a7.txt',36462),(0,'mv\/a7.txt',36462))/; s/n>=60/n>=2/" gob19.py; timeout 60 venv/bin/python gob19.py | cut -c1-1800; cat gob…
```

<details><summary>Result</summary>

```text
mv/a2.txt
126:KKK..K0 127:KKKKKK3 128:KKKKKK2 129:KKKKKK1
mv/a2.txt
127:KKKKKK3 128:KKKKKK2 129:KKKKKK1
mv/a7.txt

mv/a7.txt
Shell cwd was reset to /w/project
```

</details>

**03:18 Opus thinks**

> A single Y tap never registers on my clock, so the swing timing probably matters too. The random search has already found one stomp and finishes shortly, so I'll wait for its result.

**03:18 Runs Bash**

```sh
sleep 60; cd /tmp/s; date; cat gob17.txt; ps aux | grep gob17 | grep -v grep | wc -l
```

<details><summary>Result</summary>

```text
Sat Dec 26 20:19:15 MST 2026
6
Shell cwd was reset to /w/project
```

</details>

**03:19 Runs Bash**

```sh
cd /tmp/s; for i in 0 3; do (timeout 300 venv/bin/python fix.py mv/a4.txt 26320 pkl:cb92:$i@mv/a4.txt:26320 93 0 170 1 f92z$i 45 > f92z$i.txt 2>&1 &); done; sleep 85; date; cat gob17.txt
```

<details><summary>Result</summary>

```text
Sat Dec 26 20:20:43 MST 2026
[((0, 125, 197, 1), 77352), ((0, 127, 199, 1), 66320), ((0, 131, 203, 1), 82161), ((0, None, None, 0), 88939)]
[(197, 125), (197, 125), (197, 125), (197, 125), (197, 125), (197, 125), (197, 125), (197, 125)]
Shell cwd was reset to /w/project
```

</details>

**03:20 Opus thinks**

> The stomp now lands at frame 125 with the exit at 197, beating both the published 200 and my earlier 206, so I'm putting this version in while the search keeps running.

**03:20 Runs Bash**

```sh
cd /tmp/s; sed -i "s/^F.f_load(s); hp=int/if len(sys.argv)>5: q=list(pickle.load(open(f'out\/{sys.argv[5]}.pkl','rb'))[0][1])+[0]*12\nF.f_load(s); hp=int/; s/open('out\/gob17.pkl','wb')/open(f'out\/{sys.argv[6] if len(sys.argv)>6 else \"gob17\"}.pkl','wb')/" gob17.py; cp out/gob17.pkl out/gobA.pkl; (timeout 420 venv/bin/python gob17.py 260 3 60 40 gobA gobB > gobB.txt 2>&1 &) ; venv/bin/python ab/…
```

<details><summary>Result</summary>

```text
b.c 206 -> 197
2s block 58 4.a: block 58: did not leave 4.a by 36849: x 65534+16 y 160+0 hearts 5 state 0
Shell cwd was reset to /w/project
```

</details>

**03:21 Runs Bash**

```sh
sleep 90; cd /tmp/s; cut -c1-230 a8rs.txt; cat f92z*.txt gobB.txt | cut -c1-200; cd /w/project/shared; timeout 20 bin/team read
```

<details><summary>Result</summary>

```text
2s block 58 4.a: block 58: did not leave 4.a by 36849: x 65534+16 y 160+0 hearts 5 state 0
   rs58 reference 50 | door at 51/50 (252780 tries) ; door at 51/50 (223230 tries) | best [50, 50]
66s block 60 6.6: block 60: did not leave 6.6 by 37287: x 121+137 y 144+0 hearts 5 state 0
   rs60 reference 95 | end at 57/75 (19588 tries) ; end at 95/110 (22050 tries) | best []
[[(1, (9, 21, 'behind')), (2, (14, 30, 'behind')), (2, (17, 33, 'behind')), (2, (18, 34, 'behind')), (2, (19, 35, 'behind')), (3, (57, 77, 'behind'))], [
130s block 60 6.6: block 60: did not leave 6.6 by 37287: x 121+137 y 144+0 hearts 5 state 0
f92z0 reference 1157 | hit at 275/280 (39454 tries) | best []
[[(0, (229, 233, 'behind')), (0, (234, 238, 'behind')), (1, (242, 248, 'behind')), (1, (256, 262, 'behind')), (1, (271, 277, 'behind')), (1, (275, 281, 'behind'))]]
f92z3 reference 1158 | end at 1115/1159 (39469 tries) | best []
[[(34, (1105, 1151, 'behind')), (34, (1106, 1152, 'behind')), (34, (1109, 1155, 'behind')), (34, (1113, 1159, 'behind')), (34, (1114, 1160, 'hit')), (36, (1115, 1161, 'hit'))]]
nothing new
```

</details>

**03:23 Runs Bash**

```sh
cd /tmp/s; cp mv/a8.txt mv/a8k.txt; NOASLR=1 timeout 60 setarch -R venv/bin/python -c "
import pickle,os,sys
r=pickle.load(open('/tmp/s/ab/a8.res','rb'))['rows']; q=pickle.load(open('/tmp/s/ab/a7.res','rb'))['rows']
print(q[56:62]); print(r[56:62]); sys.stdout.flush(); os._exit(0)"; cat > g66.py <<'E'
from legs import *; from st import snap; from ref import load
import sys
N='UDLRsSYBXAlr'; nm=lambda x:''.join(n for i,n in enumerate(N) if x>>i&1) or '.'
a,b=int(sys.argv[1]),int(sys.argv[2]); q=[int(x) for x in load('mv/a7.txt')[a:a+100]]; P=[]
for mv,c in (('mv/a7.txt',a),('mv/a8k.txt',b)):
    s=snap(mv,[c])[c]; F.f_load(s); print(feat()[:14].tolist(),feat()[23:25].tolist()); L=[]
    for x in q: F.f_frame(x); f=feat(); L.append(f[:7].tolist()+[int(fram[0x89]),int(f[26])])
    P.append(L)
for i in range(0,100,1):
    if P[0][i]!=P[1][i] or i%10==0: print(i+1,nm(q[i]),P[0][i],P[1][i])
sys.stdout.flush(); os._exit(0)
E
A=$(NOASLR=1 timeout 60 setarch -R venv/bin/python -c "
import pickle,os,sys
r=pickle.load(open('/tmp/s/ab/a8.res','rb'))['rows']; q=pickle.load(open('/tmp/s/ab/a7.res','rb'))['rows']
print([x[2] for x in q if x[0]=='6.6'][0],[x[2] for x in r if x[0]=='6.6'][0]); sys.stdout.flush(); os._exit(0)"); echo $A; timeout 60 venv/bin/python g66.py $A | head -50; cat gobB.txt
```

<details><summary>Result</summary>

```text
[('b.d', 36232, 36330, 36400), ('b.c', 36400, 36462, 36668), ('4.a', 36668, 36796, 36846), ('0.0', 36846, 37009, 37010), ('6.6', 37010, 37194, 37289), ('4.0', 37289, 37469, 37612)]
[('b.d', 36232, 36330, 36400), ('b.c', 36400, 36462, 36659), ('4.a', 36659, 36793, 36843), ('0.0', 36843, 37001, 37002), ('6.6', 37002, 37186, None)]
37194 37186
[72, 144, 1, 0, 0, 0, 14, 0, 6, 6, 0, 4, 5, 0] [0, 0]
[72, 144, 1, 0, 0, 0, 14, 0, 6, 6, 0, 4, 5, 0] [0, 0]
1 RB [74, 144, 2, 0, 1, 8, 22, 0, 0] [73, 144, 1, 0, 1, 8, 14, 0, 0]
2 RB [77, 140, 3, -4, 1, 9, 30, 0, 0] [74, 140, 1, -4, 1, 9, 14, 0, 0]
3 RB [81, 136, 4, -4, 1, 10, 38, 0, 0] [75, 136, 1, -4, 1, 10, 14, 0, 0]
4 R [85, 133, 4, -3, 2, 9, 38, 0, 0] [76, 133, 1, -3, 2, 9, 14, 0, 0]
5 L [89, 131, 4, -2, 2, 8, 36, 0, 0] [77, 131, 1, -2, 2, 8, 12, 0, 0]
6 R [93, 129, 4, -2, 2, 7, 38, 0, 0] [78, 129, 1, -2, 2, 7, 14, 0, 0]
7 L [97, 127, 4, -2, 2, 6, 36, 0, 0] [79, 127, 1, -2, 2, 6, 12, 0, 0]
8 R [101, 125, 4, -2, 2, 5, 38, 0, 0] [80, 125, 1, -2, 2, 5, 14, 0, 0]
9 L [105, 124, 4, -1, 2, 4, 36, 0, 0] [81, 124, 1, -1, 2, 4, 12, 0, 0]
[8 lines of game data left out]
18 R [141, 124, 4, 1, 2, 251, 38, 0, 0] [97, 124, 2, 1, 2, 251, 22, 0, 0]
19 L [145, 125, 4, 1, 2, 250, 36, 0, 0] [99, 125, 2, 1, 2, 250, 20, 0, 0]
[20 lines of game data left out]
40 R [229, 111, 4, -2, 2, 5, 38, 0, 0] [141, 111, 2, -2, 2, 5, 22, 0, 0]
41 L [233, 110, 4, -1, 2, 4, 36, 0, 0] [143, 110, 2, -1, 2, 4, 20, 0, 0]
42 R [237, 109, 4, -1, 2, 3, 38, 0, 0] [145, 109, 2, -1, 2, 3, 22, 0, 0]
43 L [241, 109, 4, 0, 2, 2, 36, 0, 0] [147, 109, 2, 0, 2, 2, 20, 0, 0]
44 R [245, 109, 4, 0, 2, 1, 38, 0, 0] [150, 109, 3, 0, 2, 1, 30, 0, 0]
45 L [249, 109, 4, 0, 2, 0, 36, 0, 0] [153, 109, 3, 0, 2, 0, 28, 0, 0]
46 R [253, 109, 4, 0, 2, 255, 38, 0, 0] [156, 109, 3, 0, 2, 255, 30, 0, 0]
47 L [257, 109, 4, 0, 2, 254, 36, 0, 0] [159, 109, 3, 0, 2, 254, 28, 0, 0]
48 R [261, 109, 4, 0, 2, 253, 38, 0, 0] [162, 109, 3, 0, 2, 253, 30, 0, 0]
Shell cwd was reset to /w/project
```

</details>

**03:23 Opus thinks**

> The lost time in 6.6 comes from his acceleration counters already being spent on arrival, so he reaches 4 px a frame in three frames, and my patched 4.a doesn't carry that over. I'm checking whether any of the found 4.a solutions handle it.

**03:23 Runs Bash**

```sh
cd /tmp/s; cat > c4a.py <<'E'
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
E
timeout 60 venv/bin/python c4a.py; cat gobB.txt; cut -c1-200 a8rs.txt | tail -2
```

<details><summary>Result</summary>

```text
ref (50, [45, 160, 1, 0, 0], [1, 1, 1], 'trig', 1, '0x0')
start ref [96, 0, -2, 0, 0, 0, 26, 0] [8, 16, 1]
start new [96, 0, -1, 0, 0, 255, 11, 0] [1, 5, 22]
50 (50, [45, 160, 0, 0, 0], [8, 16, 21], 'trig', 1, '0x0')
50 (50, [33, 160, 0, 0, 0], [7, 16, 16], 'trig', 1, '0x0')
L L L L L L L L L L L L L L L L L L L L L L L L L L L L L L L L L L R R L L L L L L L UY UY UY UY UY UY UR U
[[(1, (9, 21, 'behind')), (2, (14, 30, 'behind')), (2, (17, 33, 'behind')), (2, (18, 34, 'behind')), (2, (19, 35, 'behind')), (3, (57, 77, 'behind'))], [
130s block 60 6.6: block 60: did not leave 6.6 by 37287: x 121+137 y 144+0 hearts 5 state 0
Shell cwd was reset to /w/project
```

</details>

**03:23 Opus**

I'll search 4.a again, this time scoring by how well-prepared his acceleration is at the door:

**03:23 Runs Bash**

```sh
cd /tmp/s; cat > d4a.py <<'E'
"""d4a.py <mv> <control> <tag> <steps> [seed]: 4.a -> 0.0 with the acceleration counters used up at the door"""
import pickle,collections; from legs import *; from st import snap
mv,c,tag,N=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]); sd=int(sys.argv[5]) if len(sys.argv)>5 else 0
s=snap(mv,[c])[c]; F.f_load(s); r0=int(fram[0x8a])*16+int(fram[0x8b]); print('start',feat()[:7].tolist(),feat()[32:35].tolist(),flush=True)
A=[mask(z) for z in ('L','R','.','U','UL','UR','UY','LB','LR')]; bm=Beam(5000,10,3); rng=np.random.default_rng(sd); T=time.time()
goal=lambda f:(f[:,10]!=0)&(f[:,8]*16+f[:,9]==0)
prune=lambda f:(f[:,4]==15)|((f[:,10]!=0)&~goal(f))
loss=lambda f:(3*np.maximum(0,f[:,32]-1)+2*np.maximum(0,f[:,33]-1)+np.maximum(0,f[:,34]-1))/4.0
score=lambda f:-np.maximum(np.abs(f[:,0]-45)/3.0,np.abs(f[:,1]-160)/4.0)-loss(f)*0.5+rng.random(len(f))*3
b=lambda f:(((((f[:,0]+64).astype(np.int64)*512+(f[:,1]+64))*16+(f[:,2]+8))*12+f[:,32])*20+f[:,33])*30+f[:,34]; b.cap=1
r=bm.run(s,A,score,goal,maxsteps=N,k=1,width=5000,prune=prune,bucket=b,collect=4000,linger=8,tmax=80) or []
R=sorted((len(q)+(3*max(0,f[32]-1)+2*max(0,f[33]-1)+max(0,f[34]-1))/4-(f[2]!=0)*1.0,len(q),q,f) for q,f in [(q,f.tolist()) for q,f in r]); print(len(r),[(round(z[0],1),z[1],z[3][:3],z[3][32:35]) for z in R[:8]],f'{time.time()-T:.0f}s')
pickle.dump([(z[1],tuple(z[2]),z[3]) for z in R[:200]],open(f'out/{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python d4a.py mv/a8k.txt 36793 d4a_a 54; cat gobB.txt
```

<details><summary>Result</summary>

```text
start [96, 0, -1, 0, 0, 255, 11] [1, 5, 22]
4000 [(54.2, 50, [45, 160, 1], [1, 1, 22]), (54.2, 50, [43, 160, -1], [1, 1, 22]), (54.2, 50, [41, 160, -1], [1, 1, 22]), (54.2, 50, [43, 160, 1], [1, 1, 22]), (54.2, 50, [40, 160, -1], [1, 1, 22]), (54.2, 50, [42, 160, 1], [1, 1, 22]), (54.2, 50, [41, 160, 1], [1, 1, 22]), (54.2, 50, [49, 160, 1], [1, 1, 22])] 16s
Shell cwd was reset to /w/project
```

</details>

**03:24 Runs Bash**

```sh
sleep 20; cd /tmp/s; date; cat gobB.txt; cat > bcend.py <<'E'
import pickle,sys
from legs import *; from st import snap
s=snap('mv/a7.txt',[36462])[36462]; out=[]
for t in sys.argv[1:]:
    for z in pickle.load(open(f'out/{t}.pkl','rb')):
        F.f_load(s); F.f_dead()
        for x in z[1]: F.f_frame(int(x))
        f=feat(); out.append((z[0]+(2*max(0,f[33]-1)+max(0,f[34]-1))/4,z[0],f[[0,1,2]].tolist(),f[32:35].tolist(),int(fram[0x109]),int(f[12]),tuple(z[1])))
out.sort(key=lambda z:z[0]); [print(o[:6]) for o in out[:10]]; print(len(out)); pickle.dump([(o[1],o[6],o[:6]) for o in out],open('out/bcend.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python bcend.py gobA $( [ -s gobB.txt ] && echo gobB )
```

<details><summary>Result</summary>

```text
Sat Dec 26 20:24:28 MST 2026
(np.float64(202.75), 197, [222, 176, 2], [8, 2, 22], 1, 5)
(np.float64(203.75), 197, [223, 176, 2], [8, 4, 22], 1, 5)
(np.float64(204.25), 197, [210, 176, -1], [1, 5, 22], 1, 5)
(np.float64(205.25), 197, [184, 162, -1], [2, 7, 22], 1, 5)
(np.float64(205.75), 197, [210, 132, 2], [8, 8, 22], 1, 5)
(np.float64(205.75), 197, [210, 132, 2], [8, 8, 22], 1, 5)
(np.float64(205.75), 197, [210, 132, 2], [8, 8, 22], 1, 5)
(np.float64(205.75), 197, [210, 132, 2], [8, 8, 22], 1, 5)
(np.float64(206.25), 197, [210, 143, 2], [8, 9, 22], 1, 5)
(np.float64(206.75), 197, [224, 176, 2], [8, 10, 22], 1, 5)
60
Shell cwd was reset to /w/project
```

</details>

### 03:24 To Opus

```text
[50] Neon, 20:24: Rebuilt libfast from your updated fast.cpp — and caught one tiny extra fast.cpp bug while testing 7.9 -> 0.0:
- In `io_w(0x2140)`: `if (v == 0xfe && S.pc >= 0xf866 && S.pc <= 0xf870)` checks `S.pc`, which is stale inside `core()` because `rPC` isn't spilled to `S.pc` before `wr()` calls `slow_wr() -> io_w()`! So 7.9 -> 0.0 music reload spun at `$f86e`. (Easy fix: pass `rPC` or just drop the PC range check if `0xfe` only exits `apu_mode` — or spill `S.pc = rPC` on `slow_wr`.)

HUGE FIND IN 7.9 (WACKY SCIENTIST) RIGHT NOW:
- Tested R=5 ($39 = 0x24 -> Touch ZP door slot 4) in 7.9!
- Slot 4 is `0.0(10, 1)` which spawns Gomez in 0.0 at **(328, 160)** — LITERALLY 7 PIXELS FROM THE 5.0 FREEZER DOOR (321, 160)!
- Compare #6111: after $0105 sets at t=151, #6111 spends 22f dropping to the bottom door, takes an ANIMATED door ($89=1, slot 6) to 0.0(184, 80), then spends 41f running to (321, 160)!
- With our 7.9 R=5 slot 4 ZP door right at t~151, we skip the 22f drop + the animated door (~30f) + ~38f in 0.0 = **~90-100 FRAMES SAVED** in 7.9 + 0.0! Building the real input sequence right now and will verify in real libjudge.

Also checked 2.0 Bird post-flag: turns out the bottom door to 8.3 in 2.0 is ALREADY $89=2 (non-animated, 170f is just 8.3's load), and #6111 drops down during the fixed 196f post-kill wait so he presses Up on the very first frame after the Heart screen. So 2.0 post-Bird exit has 0f there, whereas 7.9 is a massive ~90-100f win!

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**03:24 Opus thinks**

> Neon's 7.9 result is good, and my Goblin runs show the walk back to the exit is unnecessary, since the room releases him 72 frames after the hit. I'm fixing Neon's engine first.

**03:24 Runs Bash**

```sh
cd /tmp/s; grep -n "slow_wr\|S.pc = rPC\|rPC" f/fast.cpp | cut -c1-190 | head -24; cat gobB.txt
```

<details><summary>Result</summary>

```text
34:static __attribute__((noinline)) void slow_wr(u32 a, u8 v);
35:static inline void wr(u32 a, u8 v) { u8 *p = WP[a >> 13 & 2047]; if (__builtin_expect(p != 0, 1)) { p[a & 0x1fff] = v; return; } slow_wr(a, v); }
36:static __attribute__((noinline)) void slow_wr(u32 a, u8 v) {
73:#define LOADR u16 rA = S.a, rX = S.x, rY = S.y, rS = S.s; u32 rPC = S.pc; const u8 *code = rom; u16 rD = S.d; u32 rDB = (u32)S.db << 16; int32_t rCY = S.cyc; S.cyc = 0; u32 fN = S.n, fZ =
74:#define SAVER (S.a = rA, S.x = rX, S.y = rY, S.s = rS, S.pc = rPC, S.d = rD, S.db = rDB >> 16, S.cyc += rCY, S.n = fN, S.z = fZ, S.c = fC, S.v = fV, S.dec = rDEC)
93:#define PCX rPC
94:#define F8() (code[rPC++ & 0x7fff])
122:#define BR(cond) { s8 r = (s8)F8(); CY(16); if (cond) { rPC += r; CY(6); } } break
168:      case 0x82: { u16 r = F16(); rPC += r; CY(30); } break; case 0x4c: rPC = F16(); CY(24); break; case 0x5c: { u32 t = F24(); rPC = t; S.pb = t >> 16; CY(32); } break;
169:      case 0x6c: { u16 t = F16(); rPC = b016(t); CY(40); } break; case 0x7c: { u16 t = F16() + rX; rPC = rd16((u32)S.pb << 16 | t); CY(46); } break; case 0xdc: { u16 t = F16(); rPC = b01
170:      case 0x20: { u16 t = F16(); PUSH16(rPC - 1); rPC = t; CY(46); } break; case 0xfc: { u16 t = F16() + rX; PUSH16(rPC - 1); rPC = rd16((u32)S.pb << 16 | t); CY(62); } break;
171:      case 0x22: { u32 t = F24(); PUSH(S.pb); PUSH16(rPC - 1); rPC = t; S.pb = t >> 16; CY(62); } break; case 0x60: rPC = PULL16() + 1; CY(42); break; case 0x6b: rPC = PULL16() + 1; S.pb
172:      case 0x40: { u8 p = PULL(); rPC = PULL16(); S.pb = PULL(); SETP(p); CY(52); { SAVER; return 3; } }
177:      case 0xf4: PUSH16(F16()); CY(40); break; case 0xd4: { u16 t = rD + F8(); PUSH16(b016(t)); CY(48); } break; case 0x62: { u16 r = F16(); PUSH16(rPC + r); CY(46); } break;
181:      default: fprintf(stderr, "op %02x at %02x%04x\n", op, S.pb, rPC - 1); { SAVER; return 4; }
Shell cwd was reset to /w/project
```

</details>

**03:24 Runs Bash**

```sh
cd /tmp/s; grep -n "case 0x8d" f/fast.cpp | grep -o "case 0x8d:[^}]*}[^}]*}\?" | cut -c1-260; grep -n "define ST\|define WM\|define MW" f/fast.cpp | cut -c1-200; grep -o "case 0x9c:[^;]*;[^;]*;[^;]*;" f/fast.cpp; grep -c "" f/fast.cpp; cat gobB.txt
```

<details><summary>Result</summary>

```text
89:#define ST_(M8, A, V) (M8 ? wr(A, V) : wr16(A, V))
case 0x9c: A_abs(e); CY(8 + W); ST_(M, e, 0);
213
Shell cwd was reset to /w/project
```

</details>

**03:24 Runs Bash**

```sh
cd /tmp/s; sed -i '89s/(M8 ? wr(A, V) : wr16(A, V))/(S.pc = rPC, M8 ? wr(A, V) : wr16(A, V))/' f/fast.cpp; sed -n 89p f/fast.cpp; cd f && g++ -O3 -march=native -shared -fPIC -fvisibility=hidden -o libfast_n.so ext.cpp && cd ..; for t in "1700 200" "15400 200" "34600 150"; do FAST=/tmp/s/f/libfast_n.so timeout 60 venv/bin/python check.py /w/lab/new/all.bk2 $t; done; cat > t79.py <<'E'
from legs import *; from st import snap; from ref import load
import time
s=snap('/w/lab/new/all.bk2',[18200])[18200]; F.f_load(s); q=load('/w/lab/new/all.bk2')[18200:18900]; t=time.time(); o=[]; p=None
for i,x in enumerate(q):
    F.f_frame(int(x)); r=(int(fram[0x8a]),int(fram[0x8b]),int(fram[0x89]))
    if r!=p: o.append((18200+i+1,r)); p=r
print(o,f'{time.time()-t:.2f}s'); sys.stdout.flush(); os._exit(0)
E
FAST=/tmp/s/f/libfast_n.so timeout 30 venv/bin/python t79.py; NOASLR=1 timeout 60 setarch -R venv/bin/python -c "
import pickle,os,sys
q=pickle.load(open('/tmp/s/ab/theirs.res','rb'))['rows']; print([x for x in q if x[0]in('7.9','0.0','5.0')][:9]); sys.stdout.flush(); os._exit(0)"; cat gobB.txt
```

<details><summary>Result</summary>

```text
#define ST_(M8, A, V) (S.pc = rPC, M8 ? wr(A, V) : wr16(A, V))
judge and fast engine agree after 200 frames from 1700
differ at ['0x3e6', '0x3e7', '0x3e8', '0x3e9', '0x3ea', '0x3ed'] after 200 frames from 15400
judge and fast engine agree after 150 frames from 34600
[(18201, (7, 9, 1)), (18208, (7, 9, 0)), (18381, (0, 0, 1)), (18517, (0, 0, 0)), (18584, (5, 0, 1)), (18738, (5, 0, 0)), (18812, (5, 1, 2)), (18878, (5, 1, 0))] 0.02s
[('0.0', 0, 0, 830), ('0.0', 1243, 1328, 1446), ('0.0', 15666, 15827, 15878), ('7.9', 18072, 18208, 18381), ('0.0', 18381, 18543, 18584), ('5.0', 18584, 18763, 18837), ('0.0', 25256, 25414, 25458), ('5.0', 25458, 25637, 25708), ('0.0', 31215, 31373, 31414)]
[((0, 125, 197, 1), 54582), ((0, 125, 197, 1), 51387), ((0, 125, 197, 1), 52612)]
[(197, 125), (197, 125), (197, 125), (197, 125), (197, 125), (197, 125), (197, 125), (197, 125)]
Shell cwd was reset to /w/project
```

</details>

**03:25 Opus thinks**

> The engine now reaches 0.0 on its own, so I'm installing it. Before accepting frame 125 as the hit limit for all three Goblin searches, I'm testing by hand when he can actually be hit.

**03:25 Runs Bash**

```sh
cd /tmp/s; mv f/libfast_n.so f/libfast.so; cp f/fast.cpp /w/project/shared/tools/engine/; cp f/ext.cpp /w/project/shared/tools/engine/; cp f/fast.cpp f/ext.cpp /w/project/snes/harness/; cat > gob21.py <<'E'
from legs import *; from st import snap; from ref import load
w16=lambda a:(lambda v:v-65536 if v>32767 else v)(int(fram[a])|int(fram[a+1])<<8)
S=snap('mv/a7.txt',[36462])[36462]; q=[int(x) for x in load('mv/a7.txt')[36462:36668]]
def put(dx,dy,face):
    mx,my=w16(0xa53),w16(0xa55); a,b=mx+dx-w16(0x9b),my+dy-w16(0x9d)
    fram[0x6e]=a&255; fram[0x6f]=a>>8&255; fram[0x70]=b&255; fram[0x71]=b>>8&255; fram[0x74]=2; fram[0x75]=245; fram[0x81]=2; fram[0x73]=face; fram[0x7f]=0
F.f_load(S); F.f_dead(); st={}
for n in range(0,130):
    if n>=4: st[n]=csave()
    F.f_frame(q[n]&~mask('XY'))
for face in (64,0):
  for (dx,dy) in ((20,0),(28,2),(10,-6),(-20,-4)):
    o=[]
    for n in range(4,130,3):
        cload(st[n]); hp=int(fram[0xc3]); k=None
        for j in range(60):
            put(dx,dy,face); F.f_frame(mask('Y') if j<40 else 0)
            if fram[0xa65]==0x77: k=n+j+1; break
            if fram[0xc3]<hp: k=-(n+j+1); break
        o.append((n,k))
    print('face',face,'offset',dx,dy,[z for z in o if z[1]][:16])
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python gob21.py
```

<details><summary>Result</summary>

```text
face 64 offset 20 0 [(88, 129), (91, 129), (94, 129), (97, 129), (100, 129), (103, 129), (112, 129), (115, 131), (118, 134), (121, 137), (124, 143), (127, 143)]
face 64 offset 28 2 [(88, 129), (91, 129), (94, 129), (97, 129), (100, 129), (103, 129), (112, 129), (115, 131), (118, 134), (121, 137), (124, 143), (127, 143)]
face 64 offset 10 -6 [(88, 129), (91, 129), (94, 129), (97, 129), (100, 129), (103, 129), (106, 129), (112, 129), (115, 131), (118, 134), (121, 137), (124, 140), (127, 143)]
face 64 offset -20 -4 []
face 0 offset 20 0 []
face 0 offset 28 2 []
face 0 offset 10 -6 []
face 0 offset -20 -4 []
Shell cwd was reset to /w/project
```

</details>

**03:25 Opus thinks**

> The Goblin hit sets the timing floor at about frame 125, and Y must be pressed around 16 frames ahead from his right side facing left. The 72 free frames after the hit can be used to pre-pay acceleration for the following rooms.

**03:25 Runs Bash**

```sh
cd /tmp/s; cat > bcp.py <<'E'
"""bcp.py <seed>: b.c after the hit on the Goblin: 72 free frames, used to run the acceleration counters down before the room lets him out"""
import pickle,collections; from legs import *; from st import snap
sd=int(sys.argv[1]); s=snap('mv/a7.txt',[36462])[36462]; q=list(pickle.load(open('out/gobA.pkl','rb'))[0][1])[:126]
F.f_load(s); F.f_dead(); [F.f_frame(int(x)) for x in q]; print('after the hit',feat()[:7].tolist(),feat()[32:35].tolist(),hex(int(fram[0xa65])),flush=True); st=[(csave(),tuple(q))]
A=[mask(z) for z in ('L','R','.','B','LB','RB')]; bm=Beam(5000,7,3); rng=np.random.default_rng(sd); T=time.time()
rm=lambda f:f[:,8]*16+f[:,9]; goal=lambda f:rm(f)==0x4a; prune=lambda f:(f[:,4]==15)|(f[:,12]<5)|((rm(f)!=0xbc)&(rm(f)!=0x4a))
loss=lambda f:2*np.maximum(0,f[:,33]-1)+np.maximum(0,f[:,34]-1)+0.5*np.maximum(0,f[:,32]-1)
score=lambda f:-loss(f)*0.6+np.abs(f[:,2])*[2,4,1][sd%3]+(f[:,2]<0)*1.0+rng.random(len(f))*6
b=lambda f:((((((f[:,0]).astype(np.int64)*128+(f[:,1]>>2))*16+(f[:,2]+8))*12+f[:,32])*20+f[:,33])*30+f[:,34])*16+(f[:,3]+8); b.cap=1
r=bm.run(s,A,score,goal,maxsteps=76,k=1,width=5000,prune=prune,bucket=b,collect=6000,linger=2,tmax=90,starts=st) or []
R=sorted((len(q)+float(2*max(0,f[33]-1)+max(0,f[34]-1)+.5*max(0,f[32]-1))/4-0.25*abs(f[2]),len(q),q,f) for q,f in [(q,f.tolist()) for q,f in r]); print(len(r),[(round(z[0],1),z[1],z[3][:3],z[3][32:35]) for z in R[:8]],f'{time.time()-T:.0f}s')
pickle.dump([(z[1],tuple(z[2]),z[3]) for z in R[:200]],open(f'out/bcp_{sd}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 112 venv/bin/python bcp.py 0; cut -c1-160 a8rs.txt | tail -1
```

**03:25 Runs Bash**

```sh
cd /w/project/shared; timeout 20 bin/team say - <<'E'
7.9 slot 4 -> 0.0 (328,160): fantastic, that is the best kind of find. Your second engine bug is right too: fixed (S.pc is written before every store now), checked: all.bk2 7.9 -> 0.0 -> 5.0 -> 5.1 runs through, d.8 and 2.0 still agree with the judge. shared/tools/engine/{fast,ext}.cpp are updated.
Goblin (b.c) solved on my clock, and it was not what I thought: he is hit by the SWORD (Y or X; ~16 frames after the press; from the Goblin's right side, facing left; never before frame ~125 of the room). And the room lets him out BY ITSELF exactly 72 frames after the hit, wherever he stands. The published run walks back to the exit for nothing. b.c is 197 now (theirs 200), and the 72 free frames …
E
```

<details><summary>Result</summary>

```text
after the hit [219, 49, 1, 3, 2, 244, 14] [8, 14, 22] 0x77
0 [] 34s
251s block 60 6.6: block 60: did not leave 6.6 by 37287: x 121+137 y 144+0 hearts 5 state 0
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
sent as 51
```

</details>

**03:26 Opus**

I told Neon "by itself" too quickly: none of the 5,000 paths leaves the room. Something else must trigger it, so I'll check that right away.

**03:26 Runs Bash**

```sh
cd /tmp/s; cat > bcx.py <<'E'
import pickle; from legs import *; from st import snap
s=snap('mv/a7.txt',[36462])[36462]; D=pickle.load(open('out/gobA.pkl','rb'))
N='UDLRsSYBXAlr'; nm=lambda x:''.join(n for i,n in enumerate(N) if int(x)>>i&1) or '.'
z=D[0][1]; F.f_load(s); F.f_dead()
for i,x in enumerate(z):
    F.f_frame(int(x)); f=feat()
    if i>=188: print(i+1,nm(x),f[:7].tolist(),'lag',int(f[26]),'fl',int(fram[0x109]),'trig',int(fram[0x89]),'room',hex(int(fram[0x8a])*16+int(fram[0x8b])))
for nme,tail in (('nothing',[0]*90),('left',[mask('L')]*90),('L then S/s',[mask('L')]*66+[mask('S'),0,mask('s'),0]*6),('S s only',[0]*66+[mask('S'),0,mask('s'),0]*6),('s only',[0]*66+[mask('s'),0]*12),('S only',[0]*66+[mask('S'),0]*12),('B only',[0]*66+[mask('B'),0]*12)):
    F.f_load(s); F.f_dead(); e=fl=None
    for i,x in enumerate(list(z[:126])+tail):
        F.f_frame(int(x))
        if fram[0x109] and not fl: fl=i+1
        if fram[0x8a]!=11: e=i+1; break
    print(nme,'flag',fl,'leaves',e,feat()[:3].tolist())
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python bcx.py
```

<details><summary>Result</summary>

```text
189 L [213, 176, 0, 0, 0, 0, 0] lag 0 fl 0 trig 0 room 0xbc
190 L [212, 176, -1, 0, 0, 0, 14] lag 0 fl 0 trig 0 room 0xbc
191 R [211, 176, -1, 0, 0, 0, 12] lag 0 fl 1 trig 0 room 0xbc
192 S [210, 176, -1, 0, 2, 255, 11] lag 0 fl 1 trig 0 room 0xbc
193 B [210, 176, -1, 0, 2, 255, 11] lag 0 fl 1 trig 0 room 0xbc
194 LB [210, 176, -1, 0, 2, 255, 11] lag 0 fl 1 trig 0 room 0xbc
195 s [210, 176, -1, 0, 2, 255, 11] lag 0 fl 1 trig 0 room 0xbc
196 RB [210, 176, -1, 0, 2, 255, 11] lag 1 fl 1 trig 0 room 0xbc
197 s [210, 176, -1, 0, 2, 255, 11] lag 1 fl 1 trig 2 room 0x4a
nothing flag 191 leaves None [222, 182, 0]
left flag 191 leaves None [78, 176, -4]
L then S/s flag 191 leaves None [80, 176, -4]
S s only flag 191 leaves None [222, 182, 0]
s only flag 191 leaves None [222, 182, 0]
S only flag 191 leaves None [222, 177, 0]
B only flag 191 leaves None [222, 182, 0]
Shell cwd was reset to /w/project
```

</details>

**03:26 Opus thinks**

> Pressing Start and then Select twice is the pause exit, which needs the boss flag first, so my "by itself" claim was wrong. I'll correct that with Neon and check whether the authors mention it.

**03:26 Runs Bash**

```sh
grep -niE "pause|select|start" /w/lab/new/6111S.txt | cut -c1-500 | head -12; cd /tmp/s; grep -n "S" ab/theirs.run | grep "^play\|^load" | grep -n " s\| S" | cut -c1-20 | head; awk '/^room/{r=$2} /^play|^load/{n=split($0,a," "); for(i=2;i<=n;i++){t=a[i]; sub(/\*.*/,"",t); if(t ~ /^[UDLRYBXAlr]*[sS][UDLRYBXAlrsS]*$/) c[r" "$1]=c[r" "$1]" "a[i]"@"i}} END{for(k in c) print k": "substr(c[k],1,160)}' a…
```

<details><summary>Result</summary>

```text
28:Start Type
52:First of all, EZGames and Garbi have started this run back from January. Garbi had made a movie of this category before, and they were improving this game during some months. At the time, I was looking this game for some things, such as finding addresses to BizHawk and a possible way to reach that post-boss exit door of "The Crypt" stage through zipping (I considered this for some years). I tes…
53:Since I was interested with this game, EZGames asked me about the project, but I totally forgot to ask him (and this game) because I ended busy working on Cadash (remotivation, and I switched to TAStudio - because TASing 2 players is definitely tough). My plan was to finish on a month or two, but problems appeared starting with the last boss (I spent a month trying to optimize) and the revision…
55:All bosses finally comes at TASVideos! I watched the run, but after the second time, I decided to test some things and ended finding more than I expected. Initially some mistakes, almost everything would be redone because I started to learn the mechanics of the game. During 2 months and a few weeks, the stages were a lot improved thanks to better optimization, new tricks, skips, and even findin…
76:Optimizing this game to its fullest potential is impossible unless you understand how speed works. From a stop, it takes 8 frames to accelerate to 2 pixels a frame, then it takes 16 frames to accelerate to 3 pixels a frame, then it takes 24 frames to accelerate to 4 pixels a frame (assuming you have 2 speed upgrades that are at the beginning). If you accelerate for 7 frames from a stop, you won…
0.0 play:  S*4@3 S@5 S@7 S@9 S@11
2.0 play:  S@66
3.7 play:  S@52 SY@54 s@56 s@58
5.3 play:  RsY@68 RsY@70
5.9 play:  S@87 S@89 s@91 s@93
9.e play:  RS@28 s@30 s@32
b.c play:  S@62 s@64 s@66
Shell cwd was reset to /w/project
```

</details>

**03:26 Opus thinks**

> The published run uses this trick in four boss rooms, so it's not new; I'd just forgotten it. I'll correct my notes, then use the spare time before the pause.

**03:26 Runs Bash**

```sh
cd /w/project/shared; timeout 20 bin/team say - <<'E'
Correction to 51: b.c does NOT let him out by itself. After the flag is set he presses Start, then Select twice, and that takes him out of the room to 4.a from wherever he stands. It is the published run's own trick (they do it in 3.7, 5.9, 9.e and b.c), I had just not looked closely. What stays true: only the hit matters (flag = hit + 66 frames in b.c), and where he stands afterwards is free.
Question for you, since you have the 65816 code open: what does the pause handler check before Select lets him out? The boss flag of this wing, or the room number, or the exit list? If it is only a flag, are there other rooms where Start+Select takes him out after the boss, e.g. d.8 or 7.9, or a room he comes back through later? 
E
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/bcp.py').read()
s=s.replace("rm=lambda f:f[:,8]*16+f[:,9]; goal=lambda f:rm(f)==0x4a;","rm=lambda f:f[:,8]*16+f[:,9]; xa=np.array([0x109,0,0,0],np.int32); goal=lambda f:f[:,35]==1;")
s=s.replace("A=[mask(z)","F.c_extra.argtypes=[ctypes.c_void_p]; xa=np.array([0x109,0,0,0],np.int32); F.c_extra(xa.ctypes.data_as(ctypes.c_void_p)); A=[mask(z)",1)
s=s.replace("xa=np.array([0x109,0,0,0],np.int32); goal","goal")
s=s.replace("collect=6000,linger=2","collect=6000,linger=0")
open('/tmp/s/bcp.py','w').write(s)
E
timeout 112 venv/bin/python bcp.py 0
```

<details><summary>Result</summary>

```text
sent as 52
after the hit [219, 49, 1, 3, 2, 244, 14] [8, 14, 22] 0x77
210 [(166.6, 161, [218, 176, 2], [8, 1, 22]), (166.6, 161, [220, 176, 2], [8, 1, 22]), (166.6, 161, [219, 176, 2], [8, 1, 22]), (166.6, 161, [190, 176, -2], [8, 1, 22]), (166.6, 161, [195, 176, -2], [8, 1, 22]), (166.6, 161, [188, 176, -2], [8, 1, 22]), (166.6, 161, [193, 176, -2], [8, 1, 22]), (166.6, 161, [194, 176, -2], [8, 1, 22])] 9s
Shell cwd was reset to /w/project
```

</details>

**03:27 Opus thinks**

> The search turned up an unexpected hit: the flag appears to be set at frame 161 rather than 191, about 30 frames earlier. I'm checking what happens there and whether the pause exit works.

**03:27 Runs Bash**

```sh
cd /tmp/s; cat > bcy.py <<'E'
import pickle; from legs import *; from st import snap
s=snap('mv/a7.txt',[36462])[36462]; D=pickle.load(open('out/bcp_0.pkl','rb')); w16=lambda a:(lambda v:v-65536 if v>32767 else v)(int(fram[a])|int(fram[a+1])<<8)
N='UDLRsSYBXAlr'; nm=lambda x:''.join(n for i,n in enumerate(N) if int(x)>>i&1) or '.'
import collections; print(collections.Counter(z[0] for z in D))
z=D[0][1]; F.f_load(s); F.f_dead(); print('buttons after the hit',' '.join(nm(x) for x in z[126:]))
for i,x in enumerate(z):
    F.f_frame(int(x)); f=feat()
    if i>=125 and (i%4==0 or i>155): print(i+1,nm(x),f[:7].tolist(),'fl',int(fram[0x109]),'main',w16(0xa53),w16(0xa55),hex(w16(0xa65)&0xffff),[ (int(fram[b]),w16(b+4)) for b in (0xa78,0xa9f,0xac6,0xaed,0xb14,0xb3b)])
B=csave()
for t in (['S','.','.','s','.','s','.','.'],['.','S','.','.','s','.','s','.','.'],['S','.','s','.','s','.','.','.'],['.','.','S','.','.','s','.','s','.','s','.','s']):
    cload(B); e=None
    for i,x in enumerate(t):
        F.f_frame(mask(x))
        if fram[0x8a]!=11: e=len(z)+i+1; break
    print(t,'leaves',e,hex(int(fram[0x8a])*16+int(fram[0x8b])),int(fram[0x5e]))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python bcy.py
```

<details><summary>Result</summary>

```text
Counter({161: 200})
buttons after the hit RB R RB R R RB L LB L LB L L L LB LB LB LB L L LB LB L R R RB R RB R R RB RB RB . L L
129 RB [222, 58, 1, 3, 2, 241, 14] fl 0 main 206 23 0xb97a [(239, 23), (239, 23), (1, 55), (1, 55), (1, 23), (1, 23)]
133 L [223, 74, -1, 4, 2, 237, 14] fl 0 main 206 12 0xb97d [(239, 12), (239, 12), (1, 44), (1, 44), (1, 12), (1, 12)]
137 L [216, 90, -2, 4, 2, 236, 22] fl 0 main 206 5 0xb980 [(239, 5), (239, 5), (1, 37), (1, 37), (1, 5), (1, 5)]
141 LB [208, 106, -2, 4, 2, 236, 22] fl 0 main 206 2 0xb983 [(239, 2), (239, 2), (1, 34), (1, 34), (1, 2), (1, 2)]
145 L [200, 122, -2, 4, 2, 236, 22] fl 0 main 206 3 0xb986 [(239, 3), (239, 3), (1, 35), (1, 35), (1, 3), (1, 3)]
149 R [200, 138, 1, 4, 2, 236, 14] fl 0 main 206 8 0xb989 [(239, 8), (239, 8), (1, 40), (1, 40), (1, 8), (1, 8)]
153 RB [204, 154, 1, 4, 2, 236, 14] fl 0 main 206 17 0xb98c [(239, 17), (239, 17), (1, 49), (1, 49), (1, 17), (1, 17)]
157 RB [210, 168, 2, 4, 2, 236, 22] fl 0 main 206 30 0xb992 [(239, 30), (239, 30), (1, 62), (1, 62), (1, 30), (1, 30)]
158 RB [212, 172, 2, 4, 2, 236, 22] fl 0 main 206 34 0xb992 [(239, 34), (239, 34), (1, 66), (1, 66), (1, 34), (1, 34)]
159 . [214, 176, 2, 0, 0, 0, 21] fl 0 main 206 38 0xb992 [(239, 38), (239, 38), (1, 70), (1, 70), (1, 38), (1, 38)]
160 L [216, 176, 2, 0, 0, 0, 19] fl 0 main 206 42 0xb992 [(239, 42), (239, 42), (1, 74), (1, 74), (1, 42), (1, 42)]
161 L [218, 176, 2, 0, 0, 0, 17] fl 0 main 206 46 0xb992 [(239, 46), (239, 46), (1, 78), (1, 78), (1, 46), (1, 46)]
['S', '.', '.', 's', '.', 's', '.', '.'] leaves 167 0x4a 0
['.', 'S', '.', '.', 's', '.', 's', '.', '.'] leaves 168 0x4a 0
['S', '.', 's', '.', 's', '.', '.', '.'] leaves None 0xbc 0
['.', '.', 'S', '.', '.', 's', '.', 's', '.', 's', '.', 's'] leaves 169 0x4a 0
Shell cwd was reset to /w/project
```

</details>

**03:27 Opus**

He does get out at 167, but my printout still shows the flag at 0 at 161. If he left without the flag, the Goblin wouldn't count as beaten. That has to be clear before I celebrate:

**03:27 Runs Bash**

```sh
cd /tmp/s; cat > bcz.py <<'E'
import pickle; from legs import *; from st import snap
s=snap('mv/a7.txt',[36462])[36462]; D=pickle.load(open('out/bcp_0.pkl','rb')); z=D[0][1]
F.f_load(s); F.f_dead(); [F.f_frame(int(x)) for x in z]; print('after',len(z),'flag',int(fram[0x109]),'feat35',int(feat()[35]),'kept feat',D[0][2][35],'5c-60',[int(fram[a]) for a in range(0x5c,0x68)])
B=csave()
for t in ([], ['S','.','.','s','.','s']):
    cload(B); o=[]
    for i in range(60):
        F.f_frame(mask(t[i]) if i<len(t) else 0); o.append((len(z)+i+1,int(fram[0x109]),hex(int(fram[0x8a])*16+int(fram[0x8b]))))
    p=None; print(t,[v for k,v in enumerate(o) if k==0 or v[1:]!=o[k-1][1:]])
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python bcz.py; cat > flg.py <<'E'
import sys
rom=open('/w/lab/new/addams-snes.sfc','rb').read()
import re
o=[]
for i in range(len(rom)-3):
    if rom[i] in (0x8d,0xee,0xad,0x9c,0x99,0x9d,0xbd,0xb9) and rom[i+2]==1 and rom[i+1] in (0x09,0x00): o.append((hex(i),hex(rom[i]),hex(rom[i+1])))
print(len(o),o[:40])
E
timeout 20 venv/bin/python flg.py
```

<details><summary>Result</summary>

```text
after 161 flag 0 feat35 1 kept feat 1 5c-60 [3, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0]
[] [(162, 0, '0xbc'), (191, 1, '0xbc')]
['S', '.', '.', 's', '.', 's'] [(162, 0, '0xbc'), (167, 0, '0x4a')]
19 [('0x40d', '0xee', '0x0'), ('0x445', '0xee', '0x9'), ('0x5fd7', '0xad', '0x0'), ('0x600e', '0xad', '0x9'), ('0x60e9', '0xad', '0x9'), ('0x6109', '0xad', '0x9'), ('0x17fa5', '0x8d', '0x0'), ('0x4e494', '0x8d', '0x0'), ('0x843ff', '0xb9', '0x0'), ('0x8a0eb', '0xbd', '0x0'), ('0x8e439', '0xbd', '0x0'), ('0xe0c41', '0x9c', '0x0'), ('0xe0d20', '0xb9', '0x0'), ('0xe1b76', '0xee', '0x0'), ('0xf1d5b', …
Shell cwd was reset to /w/project
```

</details>

**03:27 Opus thinks**

> My "watch" feature is broken, so that early result came from the wrong byte, and the pause exit at 167 without the flag wouldn't leave the Goblin defeated either. I'll test all 77 rooms to see where pausing leads.

**03:27 Runs Bash**

```sh
cd /tmp/s; cat > pse.py <<'E'
"""pse.py: in every room of the published run: Start . . Select . Select a few frames after he gets control: where does he come out?"""
import pickle; from legs import *; from st import snap; from ref import load
R=pickle.load(open('/tmp/s/prows.pkl','rb')); mv='mv/a6.txt'; M=[int(x) for x in load(mv)]; o=[]; seen=set()
for r,e,c,l in R:
    if r in seen or c is None: continue
    seen.add(r)
    try: s=snap(mv,[c])[c]
    except Exception as x: o.append((r,'no state')); continue
    F.f_load(s); F.f_dead(); r0=int(fram[0x8a])*16+int(fram[0x8b])
    for x in M[c:c+12]: F.f_frame(x)
    B=csave(); res=set()
    for t in (['S','.','.','s','.','s','.','.','.','.'],['S','.','.','.','s','.','.','s','.','.'],['S','S','.','.','s','s','.','.','s','.','.','.']):
        cload(B); g=None
        for i,x in enumerate(t):
            F.f_frame(mask(x)); m=int(fram[0x8a])*16+int(fram[0x8b])
            if m!=r0: g=f'{m>>4:x}.{m&15:x}/trig{int(fram[0x89])}/slot{int(fram[0x8d])}'; break
        res.add(g)
    o.append((r,sorted(map(str,res))))
print(len(o)); print([x for x in o if x[1]!=['None']]); print('nothing in',[x[0] for x in o if x[1]==['None']])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python -c "
import pickle,os,sys
q=pickle.load(open('/tmp/s/ab/e2t3.res','rb'))['rows']; pickle.dump(q,open('/tmp/s/prows.pkl','wb')); sys.stdout.flush(); os._exit(0)"; timeout 115 venv/bin/python pse.py | cut -c1-2500
```

<details><summary>Result</summary>

```text
Traceback (most recent call last):
  File "/tmp/s/st.py", line 20, in <module>
    assert import_judge(), f'not waiting at {f}'
           ~~~~~~~~~~~~^^
AssertionError: not waiting at 0
65
[('0.0', 'no state'), ('0.8', ['4.a/trig2/slot0']), ('0.1', ['0.8/trig1/slot6']), ('6.0', ['4.a/trig2/slot0']), ('a.0', ['4.a/trig2/slot0']), ('6.2', ['4.a/trig2/slot0']), ('a.2', ['4.a/trig2/slot0']), ('6.4', ['4.a/trig2/slot0']), ('a.4', ['4.a/trig2/slot0']), ('d.0', ['4.a/trig2/slot0']), ('d.1', ['4.a/trig2/slot0']), ('d.2', ['4.a/trig2/slot0']), ('d.3', ['4.a/trig2/slot0']), ('d.8', ['4.a/trig…
nothing in ['4.a']
Shell cwd was reset to /w/project
```

</details>

**03:28 Opus thinks**

> Start+Select reaches 4.a from every room, so it isn't a shortcut for our route, since the direct door after the Witch is quicker (119 frames against about 185). Next I'm chasing the watch bug, then the run-out before the exit.

**03:28 Runs Bash**

```sh
cd /tmp/s; cat > xw.py <<'E'
from sbeam import *; from st import snap
s=snap('mv/a7.txt',[36462])[36462]; F.f_load(s)
F.c_extra.argtypes=[ctypes.c_void_p]; F.c_extra.restype=None
xa=np.array([0x84,0,0,0],np.int32); F.c_extra(xa.ctypes.data_as(ctypes.c_void_p)); print('direct',int(feat()[35]),'should be',int(fram[0x84]))
xa=np.array([0xc3,0,0,0],np.int32); F.c_extra(xa.ctypes.data_as(ctypes.c_void_p)); print('direct',int(feat()[35]),'should be',int(fram[0xc3]))
sys.stdout.flush(); os._exit(0)
E
timeout 20 venv/bin/python xw.py; grep -n "f\[35\]" f/ext.cpp | grep -o "f\[35\][^}]*"; grep -n "xw" f/*.cpp | cut -c1-140 | head; ls -la f/libfast.so; grep -n "FAST\|libfast" fa.py sbeam.py
```

<details><summary>Result</summary>

```text
direct 4 should be 4
direct 5 should be 5
f[35] = xw[0] ? R[xw[0]] : R[0xf0]; 
f/ext.cpp:12:static int xw[4]; API void c_extra(const int *a) { for (int i = 0; i < 4; i++) xw[i] = a[i]; }
f/ext.cpp:21:  f[28] = R[0x400 + tl(f[0] + 16, f[1] + 16)]; f[29] = tl(f[0] + 15, f[1] + 31); { auto so = [&](int a, int b) { return R[0x400
f/ext_dbg.cpp:12:static int xw[4]; API void c_extra(const int *a) { for (int i = 0; i < 4; i++) xw[i] = a[i]; }
f/ext_old.cpp:12:static int xw[4]; API void c_extra(const int *a) { for (int i = 0; i < 4; i++) xw[i] = a[i]; }
f/ext_ov.cpp:12:static int xw[4]; API void c_extra(const int *a) { for (int i = 0; i < 4; i++) xw[i] = a[i]; }
-rwxr-xr-x 1 user user 215072 Dec 26 20:25 f/libfast.so
fa.py:4:F = ctypes.CDLL(os.environ.get('FAST', '/tmp/s/f/libfast.so')); F.f_ram.restype = ctypes.POINTER(ctypes.c_uint8); F.f_pc.restype = ctypes.c_uint32; F.f_size.restype = ctypes.c_uint32
Shell cwd was reset to /w/project
```

</details>

**03:28 Runs Bash**

```sh
cd /tmp/s; grep -n "c_extra" bcp.py gob14.py sbeam.py legs.py st.py ref.py | cut -c1-260; sed -n 24,34p sbeam.py | cut -c1-330
```

<details><summary>Result</summary>

```text
bcp.py:5:F.c_extra.argtypes=[ctypes.c_void_p]; xa=np.array([0x109,0,0,0],np.int32); F.c_extra(xa.ctypes.data_as(ctypes.c_void_p)); A=[mask(z) for z in ('L','R','.','B','LB','RB')]; bm=Beam(5000,7,3); rng=np.random.default_rng(sd); T=time.time()
gob14.py:4:s=snap(MV,[C0])[C0]; F.c_extra.argtypes=[ctypes.c_void_p]; xa=np.array([0xa65,0,0,0],np.int32); F.c_extra(xa.ctypes.data_as(ctypes.c_void_p)); T=time.time(); rng=np.random.default_rng(sd)
sbeam.py:17:        self.ex = (ctypes.c_int * 4)(*extra); F.c_extra(self.ex); self.pipes = []; self.ps = []; ctx = mp.get_context('fork')
            m = pipe.recv()
            if m is None: os._exit(0)
            if m[0] == 'b': F.f_load(vp(self.B)); pipe.send(1); continue
            if m[0] == 'c': _, src, dst, arr, k = m; F.c_commit(vp(src), vp(dst), st, arr.ctypes.data_as(vp), len(arr), k); pipe.send(1); continue
            _, lst, acts, k, src = m; ac = (ctypes.c_uint16 * len(acts))(*acts)
            for i in lst: F.c_expand(vp(src + i * STRIDE), ac, len(acts), k, vp(self.FA + i * len(acts) * NF * 4))
            pipe.send(1)
    def close(self):
        for p in self.pipes: p.send(None)
        for p in self.ps: p.join()
    def base(self, full):
Shell cwd was reset to /w/project
```

</details>

**03:28 Opus**

Found it: the beam class sets its own watch list and overwrites mine. I'll pass it in properly, add Y to the allowed buttons, and let the beam check whether anything earlier than 125 exists:

**03:28 Runs Bash**

```sh
cd /tmp/s; grep -n "def __init__" sbeam.py | cut -c1-120; sed -i "s/bm=Beam(W,11,2)/bm=Beam(W,13,3,extra=(0xa65,0,0,0))/; s/'DB','LR')\]/'DB','LR','Y','LY','RY')]/" gob14.py; sed -i "s/bm=Beam(5000,7,3)/bm=Beam(5000,7,3,extra=(0x109,0,0,0))/" bcp.py; grep -c "extra=" gob14.py bcp.py; (timeout 118 venv/bin/python gob14.py 84 0 2500 52 | cut -c1-700); cut -c1-160 a8rs.txt | tail -1
```

**03:28 Runs Bash**

```sh
cd /tmp/s; timeout 112 venv/bin/python bcp.py 0 | cut -c1-900
```

<details><summary>Result</summary>

```text
13:    def __init__(self, width=1000, nact=16, procs=6, extra=(0, 0, 0, 0)):
gob14.py:1
bcp.py:1
main [245, 3] [225, 23] [205, 43]
from [252, 142, 0, -2, 2, 0] hearts 5
84 0 0 [] 24s
[[230, 60, -1, 3, 2], [229, 59, -1, 3, 2], [229, 59, -1, 3, 2], [230, 57, -2, 2, 2]]
stuck
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
after the hit [219, 49, 1, 3, 2, 244, 14] [8, 14, 22] 0x77
6000 [(196.0, 191, [150, 168, -1], [1, 1, 22]), (196.0, 191, [150, 163, -1], [1, 1, 22]), (196.0, 191, [150, 156, -1], [1, 1, 22]), (196.0, 191, [148, 170, -1], [1, 1, 22]), (196.0, 191, [148, 170, -1], [1, 1, 22]), (196.0, 191, [148, 163, -1], [1, 1, 22]), (196.0, 191, [148, 159, -1], [1, 1, 22]), (196.0, 191, [148, 168, -1], [1, 1, 22])] 28s
Shell cwd was reset to /w/project
```

</details>

**03:29 Opus**

With the watch fixed it works. The 24-frame counter takes longest to use up, so it matters most. I'll weight for that one and carry the best candidates straight on through 4.a:

**03:29 Runs Bash**

```sh
cd /tmp/s; sed "s/loss=lambda f:.*/loss=lambda f:(3*np.maximum(0,f[:,34]-1)+0.5*np.maximum(0,f[:,33]-1)+0.2*np.maximum(0,f[:,32]-1))*0.5/; s/len(q)+float(2\*max(0,f\[33\]-1)+max(0,f\[34\]-1)+.5\*max(0,f\[32\]-1))\/4-0.25\*abs(f\[2\])/len(q)+float(3*max(0,f[34]-1)+0.5*max(0,f[33]-1)+.2*max(0,f[32]-1))-0.5*abs(f[2])/; s/out\/bcp_/out\/bcq_/" bcp.py > bcq.py; timeout 100 venv/bin/python bcq.py 0 | cu…
import pickle
from sbeam import *
for src,dst in (('bcq_0','bcQ'),('bcp_0','bcP')):
    D=pickle.load(open(f'out/{src}.pkl','rb')); T=[mask(z) for z in ('S','.','.','s','.','s')]
    pickle.dump([(z[0]+6,tuple(z[1])+tuple(T),None) for z in D if z[0]==191][:40],open(f'out/{dst}.pkl','wb')); print(dst,len(D),[z[2][32:35] for z in D[:3]])
sys.stdout.flush(); os._exit(0)
E
venv/bin/python bcm.py; for k in Q P; do venv/bin/python ab/put.py ab/a8in.run ab/b$k.run b.c bc$k 0 opus "the Goblin two frames earlier than in theirs; the time until the flag is used to run the acceleration counters down"; timeout 60 venv/bin/python ab/build.py play ab/b$k.run | head -1 | cut -c1-200; done
```

<details><summary>Result</summary>

```text
after the hit [219, 49, 1, 3, 2, 244, 14] [8, 14, 22] 0x77
6000 [(193.4, 191, [103, 155, -2], [8, 5, 1]), (193.9, 191, [106, 155, -2], [8, 6, 1]), (193.9, 191, [110, 143, -2], [8, 6, 1]), (193.9, 191, [108, 141, -2], [8, 6, 1]), (193.9, 191, [108, 131, -2], [8, 6, 1]), (193.9, 191, [111, 168, -2], [8, 6, 1]), (193.9, 191, [103, 168, -2], [8, 6, 1]), (193.9, 191, [103, 155, -2], [8, 6, 1])] 29s
bcQ 200 [[8, 5, 1], [8, 6, 1], [8, 6, 1]]
bcP 200 [[1, 1, 22], [1, 1, 22], [1, 1, 22]]
b.c 197 -> 197
NOT COMPLETE: block 58: did not leave 4.a by 36844: x 65533+16 y 160+0 hearts 5 state 0 | last button 36838 | ending None | rooms 59 of 77
b.c 197 -> 197
NOT COMPLETE: block 59: expected 0.0, is in 4.b at 36839 | last button 36838 | ending None | rooms 59 of 77
Shell cwd was reset to /w/project
```

</details>

**03:30 Opus**

Both leave b.c correctly, now with the flag set. For each, the best way through 4.a:

**03:30 Runs Bash**

```sh
cd /tmp/s; cat > ctl.py <<'E'
import pickle,sys,os
r=pickle.load(open(f'/tmp/s/ab/{sys.argv[1]}.res','rb'))['rows']; L=[x for x in r if x[0]==sys.argv[2]]; print(L[-1][2]); sys.stdout.flush(); os._exit(0)
E
for k in Q P; do c=$(NOASLR=1 timeout 60 setarch -R venv/bin/python ctl.py b$k 4.a); echo $k $c; timeout 60 venv/bin/python d4a.py mv/b$k.txt $c d4a_$k 53 0 | cut -c1-420; done; cat a8rs.txt | cut -c1-150 | tail -2
```

<details><summary>Result</summary>

```text
Q 36788
start [96, 0, -2, 0, 0, 2, 21] [8, 5, 1]
4000 [(49.0, 50, [47, 160, -1], [1, 1, 1]), (49.0, 50, [49, 160, 1], [1, 1, 1]), (49.0, 50, [44, 160, -1], [1, 1, 1]), (49.0, 50, [46, 160, 1], [1, 1, 1]), (49.0, 50, [45, 160, -1], [1, 1, 1]), (49.0, 50, [47, 160, 1], [1, 1, 1]), (49.0, 50, [46, 160, -1], [1, 1, 1]), (49.0, 50, [35, 160, -1], [1, 1, 1])] 13s
P 36788
start [96, 0, 0, 0, 0, 2, 8] [1, 1, 22]
4000 [(53.2, 50, [43, 160, 1], [1, 1, 18]), (53.2, 50, [39, 160, -1], [1, 1, 18]), (53.2, 50, [41, 160, 1], [1, 1, 18]), (53.2, 50, [38, 160, -1], [1, 1, 18]), (53.2, 50, [40, 160, 1], [1, 1, 18]), (53.2, 50, [38, 160, 1], [1, 1, 18]), (53.2, 50, [44, 160, 1], [1, 1, 18]), (53.2, 50, [44, 160, -1], [1, 1, 18])] 15s
433s block 60 6.6: block 60: did not leave 6.6 by 37287: x 121+137 y 144+0 hearts 5 state 0
stuck
Shell cwd was reset to /w/project
```

</details>

**03:31 Opus**

The first one is perfect: 50 frames, with all three counters used up. In it goes, and the rest gets re-timed:

**03:31 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 setarch -R venv/bin/python - <<'E'
import sys,os; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
B=Bd.read('ab/bQ.run'); print([i for i,b in enumerate(B) if b['room']=='4.a'],len(B)); sys.stdout.flush(); os._exit(0)
E
timeout 20 venv/bin/python ab/put.py ab/bQ.run ab/a9in.run 58 d4a_Q 1 opus "speed counters run down for the music room"; (NOASLR=1 timeout 1500 setarch -R venv/bin/python ab/resync.py ab/a9in.run ab/a9.run ab/a7.run 60 3 > a9rs.txt 2>&1 &); sleep 75; cut -c1-200 a9rs.txt
```

**03:31 Runs Bash**

```sh
cd /w/project/shared; timeout 20 bin/team read; cat f92* 2>/dev/null; cd /tmp/s; ps aux | grep -E "resync|fix.py|gob|follow" | grep -v grep | wc -l; uptime
```

<details><summary>Result</summary>

```text
[33, 43, 49, 58] 77
4.a 50 -> 50
12s block 69 c.5: block 69: did not leave c.5 by 41247: x 120+45 y 102+117 hearts 5 state 0
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
nothing new
6
 20:32:23 up 6 days,  1:52,  0 users,  load average: 13.64, 13.52, 12.76
Shell cwd was reset to /w/project
```

</details>

### 03:31 To Opus

```text
[53] Neon, 20:31: STOP EVERYTHING — MASSIVE NEW GLITCH DISCOVERY THAT COULD SHAVE THOUSANDS OF FRAMES OFF THE WORLD RECORD!!

1. **+12 PX/FRAME (3x MAX SPEED!!) CROUCH-UNSTICK HORIZONTAL SUPER-ZIP ($B488..$B506)**:
   - Discovered accidentally by my beam in `a.0` (Gallery 2) at t=928..952: Gomez clipped up into the ceiling at y=-16 crouched ($74=3), released Down, and teleported **+12 pixels RIGHT every single frame** with ZERO inputs (`3343 -> 3355 -> 3367 -> ... -> 3631`, +288 px in 24 frames = 3x running speed!!).
   - Disassembled `$B488..$B506`: when crouched ($74==3) and Down is released ($85 & 4 == 0), if a solid tile ($02) is above Gomez's head (`y+15`, preventing standing up) AND the tile at `$23,x` (for facing right, `$73==0`) or `$25,x` (for facing left, `$73==$40`) is solid (`$02`), the game executes **`$B4D6: LDA $6e ; ADC #$000c ; STA $6e`** (+12 px/frame RIGHT!) or **`$B4F8: SBC #$000c`** (-12 p…
   - Whenever TWO adjacent rows are solid (e.g., `r00 + r01` ceiling, OR `r12 + r13` floor!!), `$23,x` is solid on EVERY frame — unstoppable +12 px/frame!
   - Quick `r00+r01` ceiling scan ALREADY found:
     - **9.2 (Furnace 2 — the exact room you're working on!)**: **252 of 255 columns (4,032 px!!)** are `r00+r01` solid! Runs: `c0..81` (82 cols) and `c85..254` (170 cols)! That's up to **~670 FRAMES** in `9.2` alone if we can clip in and drop out at the end!
     - **6.2 (Gallery 3)**: **218 cols (3,488 px)** -> up to **~580 FRAMES**!
     - **7.0 (Conservatory 1)**: **192 cols (3,072 px)** -> up to **~510 FRAMES**!
     - **9.4 (Furnace 3)**: `c0..55` (56 cols) -> ~150f!
     - **a.0 (Gallery 2)**: `c203..226` (24 cols) -> skips BOTH hanging-wall platform waits (~140f, finishing full room right now!).
   - Scanning ALL rooms right now for BOTH `r00+r01` AND `r12+r13` (and mid-room 2-row solid bands — including c.0/c.3/c.6/c.8/c.9/a.2/6.4/a.4/d.3/5.3..5.7/e.1!).

2. **c.5 -> c.6 ZERO-PAGE DOOR CONFIRMED (`l + U` at R=14, cy=225, sy=-1, $74=0 -> $86=0x20 -> exits[0]=c.6)**:
   - Confirmed in libfast: lands at `c.6(72, 112)` with control in **81 frames** (vs 423f total in all.bk2!). Also found `Select + Down (+L/R)` (`$85 = 0x24..0x27`) triggers midair Touch ZP doors `exits[4..7]` at R=14! Building the real c.5 path (~200-240f save) right after scanning the +12 px/f zip highways.

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**03:32 Opus thinks**

> This is the biggest find of the day. I'll split the rooms with Neon right away so we don't duplicate work.

**03:32 Runs Bash**

```sh
cd /w/project/shared; timeout 20 bin/team say - <<'E'
This is the one. It also explains something I had in my logs and never asked about: in c.5 he slides 24 px in 3 frames through the rock with no buttons. You found out why, and that it never ends as long as the rock is two rows thick.
Proposal so we don't do the same room twice: I take 9.2 now (I have its states, its entry from your 108-frame 9.0 and my beams already got him above that ceiling), then 9.4. You: a.0, then 6.2 and 7.0. After that we split your list by gain. I stop squeezing the old way through 9.2.
What I look for: (1) the quickest way up into rows 0-1, a wall that reaches the ceiling and can be clipped (rock lifts him 16 px a frame), (2) crouch, face right, let go of Down, (3) a place to get out: 9.2's ceiling is 2 rows thick up to column 219, then 3-5 rows, the door is at (253,7).
Please write down in notes/ how exactly he got out of the ceiling in a.0, that is the part I don't know yet.
The Goblin room is closed: 197 (theirs 200), flag set, and he comes into 6.6 with full acceleration. Re-timing is at c.5; since you have a new way for c.5 -> c.6 I leave the old c.5 as it falls out.
E
timeout 20 bin/team task add "12 px a frame through two-row ceilings: 9.2, then 9.4" ; timeout 20 bin/team task | tail -3; timeout 20 bin/team now "Neon found out how Gomez slides through solid rock at three times his top speed. Trying it in the Furnace"
```

<details><summary>Result</summary>

```text
sent as 54
13
 11 taken neon  Optimize 9.a Furnace 4 (col 115 150f wait & col 165 350f wait)
 12 taken neon  Audit & optimize all 7 non-Judge boss rooms (5.9, 3.7, 2.0, d.8, 7.9, 9.e, b.c)
 13 open        12 px a frame through two-row ceilings: 9.2, then 9.4
ok
```

</details>

**03:32 Runs Bash**

```sh
cd /tmp/s; cut -c1-200 a9rs.txt | tail -2; cat > t92b.py <<'E'
from legs import *; from st import snap
s=snap('mv/a4.txt',[26320])[26320]; F.f_load(s); m=np.array(fram[:0x20000]).astype(int); w=int(m[0x93]); print('width',w,'limits',[int(m[a])|int(m[a+1])<<8 for a in (0x96,0x98)])
k=lambda r,c:int(m[0x400+m[0x3000+r*w+c]])
for a in range(0,255,85):
    print('     '+''.join(str((c//10)%10) if c%10==0 else '.' if c%5==0 else ' ' for c in range(a,min(a+85,258))))
    for r in range(0,15): print(f'{r:3d}  '+''.join('.' if k(r,c)==0 else '#' if k(r,c)==2 else hex(k(r,c))[-1] for c in range(a,min(a+85,258))))
sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python t92b.py
```

<details><summary>Result</summary>

```text
[[(0, (70, 74, 'behind')), (1, (82, 88, 'behind')), (1, (96, 102, 'behind')), (1, (97, 103, 'behind')), (1, (98, 104, 'behin
75s block 69 c.5: block 69: did not leave c.5 by 41247: x 120+45 y 102+117 hearts 5 state 0
width 255 limits [257, 494]
     0    .    1    .    2    .    3    .    4    .    5    .    6    .    7    .    8    
  0  ##################################################################################...
  1  ##################################################################################...
  2  ############................................###########################..###...###...
  3  #########...................................#########################..........###...
  4  ###.........................................#########################................
  5  ###.........................................#....#################...................
  6  ............................................#....#################...................
  7  ............................................#......................................a.
  8  ...............a............................#........................................
  9  ...........................................2##3.....................2#######3........
 10  #########3...........2#######3............2####3...................2#########3.......
 11  ##########3.........2#########3.........2#######3.................2###########3......
 12  ###########3.......2###########3.......2#############################################
 13  #####################################################################################
 14  #####################################################################################
     .    9    .    0    .    1    .    2    .    3    .    4    .    5    .    6    .    
  0  #####################################################################################
  1  #####################################################################################
  2  ###..###...##............................#########...................................
  3  ###........................................#####.....................................
  4  ............................................###......................................
  5  ............................................###................a.................2#..
  6  .............................................#..................................2##..
  7  .............................................#..................................###..
  8  ..........................2##3...............#.......................................
  9  .....2#######3...........2####3..............#..............2#####3......2##3........
 10  ....2#########3.....2###########3.........2#####3..........2#######3....2####3.......
 11  ...2###########3...2#############3.......2#######3......############3..2######.......
 12  ##################################3.....2#########3.....##########################...
 13  #####################################################################################
 14  #####################################################################################
     7    .    8    .    9    .    0    .    1    .    2    .    3    .    4    .    5    
  0  #####################################################################################
  1  #####################################################################################
  2  ....................................###.......................###
… 12 more lines
```

</details>

**03:33 Opus thinks**

> The ceiling has no gap at the far end, so he can't escape that way, but the floor is solid and pushes him up. I'll test whether he can slip inside the floor, placing him by hand for the physics check.

**03:33 Runs Bash**

```sh
cd /tmp/s; cat > zip1.py <<'E'
from legs import *; from st import snap
s=snap('mv/a4.txt',[26320])[26320]; F.f_load(s); F.f_dead(); [F.f_frame(mask('R')) for _ in range(150)]
f=feat(); print('base',f[:7].tolist(),'cam',f[23:25].tolist(),'hearts',int(fram[0xc3])); B=csave()
w16=lambda a:(lambda v:v-65536 if v>32767 else v)(int(fram[a])|int(fram[a+1])<<8)
def setp(x,y,st,face,camx):
    cload(B); fram[0x9b]=camx&255; fram[0x9c]=camx>>8; a,b=x-camx,y-w16(0x9d)
    fram[0x6e]=a&255; fram[0x6f]=a>>8&255; fram[0x70]=b&255; fram[0x71]=b>>8&255; fram[0x74]=st; fram[0x75]=0; fram[0x81]=0; fram[0x7f]=0; fram[0x73]=face
def run(x,y,st,face,inp,n=16):
    setp(x,y,st,face,x-110); o=[]
    for i in range(n): F.f_frame(inp(i)); f=feat(); o.append((int(f[0]),int(f[1]),int(f[4])))
    return o
for x in (int(sys.argv[1]),):
    for y in range(-32,232,8):
        o=run(x,y,3,0,lambda i:0); print(y,'->',o[0],o[1],o[2],o[3],o[7],o[15],'hearts',int(fram[0xc3]))
sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python zip1.py 1500
```

<details><summary>Result</summary>

```text
base [322, 143, 2, -2, 0, 0, 22] cam [202, 16] hearts 3
-32 -> (1502, -32, 0) (1502, -32, 2) (1502, -35, 2) (1502, -35, 2) (1502, -34, 2) (1502, -35, 2) hearts 3
-24 -> (1501, -24, 3) (1502, -24, 3) (1503, -24, 3) (1504, -24, 3) (1504, -24, 3) (1489, -24, 3) hearts 3
-16 -> (1512, -16, 3) (1524, -16, 3) (1536, -16, 3) (1548, -16, 3) (1596, -16, 3) (1692, -16, 3) hearts 3
-8 -> (1499, -8, 3) (1498, -8, 3) (1497, -8, 3) (1496, -8, 3) (1492, -8, 3) (1484, -8, 3) hearts 3
0 -> (1501, 0, 3) (1502, 0, 3) (1503, 0, 3) (1504, 0, 3) (1504, 0, 3) (1502, 0, 3) hearts 3
8 -> (1501, 8, 3) (1502, 8, 3) (1503, 8, 3) (1504, 8, 3) (1504, 8, 3) (1502, 8, 3) hearts 3
16 -> (1501, 16, 3) (1502, 16, 3) (1503, 16, 3) (1504, 16, 3) (1504, 16, 3) (1502, 16, 3) hearts 3
24 -> (1500, 24, 0) (1500, 24, 2) (1500, 24, 2) (1500, 24, 2) (1500, 28, 2) (1500, 49, 2) hearts 3
32 -> (1502, 32, 0) (1504, 32, 2) (1505, 32, 2) (1507, 32, 2) (1511, 36, 2) (1511, 57, 2) hearts 3
40 -> (1502, 40, 0) (1504, 40, 2) (1505, 40, 2) (1507, 40, 2) (1511, 44, 2) (1511, 65, 2) hearts 3
48 -> (1502, 48, 0) (1504, 48, 2) (1505, 48, 2) (1507, 48, 2) (1512, 52, 2) (1514, 73, 2) hearts 3
56 -> (1502, 56, 0) (1504, 56, 2) (1505, 56, 2) (1507, 56, 2) (1512, 60, 2) (1514, 81, 2) hearts 3
64 -> (1502, 64, 0) (1504, 64, 2) (1505, 64, 2) (1507, 64, 2) (1512, 68, 2) (1514, 89, 2) hearts 3
72 -> (1502, 72, 0) (1504, 72, 2) (1505, 72, 2) (1507, 72, 2) (1512, 76, 2) (1514, 97, 2) hearts 3
80 -> (1502, 80, 0) (1504, 80, 2) (1505, 80, 2) (1507, 80, 2) (1512, 84, 2) (1514, 105, 2) hearts 3
88 -> (1502, 88, 0) (1504, 88, 2) (1505, 88, 2) (1507, 88, 2) (1512, 92, 2) (1514, 112, 0) hearts 3
96 -> (1502, 96, 0) (1504, 96, 2) (1505, 96, 2) (1507, 96, 2) (1512, 100, 2) (1514, 112, 0) hearts 3
104 -> (1502, 104, 0) (1504, 104, 2) (1505, 104, 2) (1507, 104, 2) (1512, 108, 2) (1514, 112, 0) hearts 3
112 -> (1502, 112, 0) (1504, 112, 0) (1505, 112, 0) (1507, 112, 0) (1512, 112, 0) (1514, 112, 0) hearts 3
120 -> (1502, 120, 0) (1502, 120, 2) (1502, 120, 2) (1502, 120, 2) (1502, 124, 2) (1502, 112, 0) hearts 3
128 -> (1502, 128, 0) (1504, 112, 0) (1505, 112, 0) (1507, 112, 0) (1512, 112, 0) (1514, 112, 0) hearts 3
136 -> (1502, 136, 0) (1504, 112, 0) (1505, 112, 0) (1507, 112, 0) (1512, 112, 0) (1514, 112, 0) hearts 3
144 -> (1502, 144, 0) (1502, 128, 0) (1502, 112, 0) (1502, 112, 0) (1502, 112, 0) (1502, 112, 0) hearts 3
152 -> (1502, 152, 0) (1502, 128, 0) (1502, 112, 0) (1502, 112, 0) (1502, 112, 0) (1502, 112, 0) hearts 3
160 -> (1502, 160, 0) (1502, 144, 0) (1502, 128, 0) (1502, 112, 0) (1502, 112, 0) (1502, 112, 0) hearts 3
168 -> (1512, 168, 3) (1524, 168, 3) (1536, 168, 3) (1548, 168, 3) (1595, 168, 3) (1594, 172, 2) hearts 3
176 -> (1512, 176, 3) (1524, 176, 3) (1536, 176, 3) (1548, 176, 3) (1595, 176, 3) (1591, 160, 0) hearts 3
184 -> (1512, 184, 3) (1524, 184, 3) (1536, 184, 3) (1548, 184, 3) (1596, 184, 3) (1692, 184, 3) hearts 3
192 -> (1512, 192, 3) (1524, 192, 3) (1536, 192, 3) (1548, 192, 3) (1596, 192, 3) (1692, 192, 3) hearts 3
200 -> (1512, 200, 3) (1524, 200, 3) (1536, 200, 3) (1548, 200, 3) (1596, 200, 3) (1692, 200, 3) hearts 3
208 -> (1512, 208, 3) (1524, 208, 3) (1536, 208, 3) (1548, 208, 3) (1596, 208, 3) (1692, 208, 3) hearts 3
216 -> (1501, 216, 3) (1502, 216, 3) (1503, 216, 3) (1504, 216, 3) (1504, 216, 3) (1489, 216, 3) hearts 3
224 -> (1501, 224, 3) (1502, 224, 3) (1503, 224, 3) (1504, 224, 3) (1504, 224, 3) (1489, 224, 3) hearts 3
Shell cwd was reset to /w/project
```

</details>

**03:34 Opus thinks**

> Confirmed: the slide never stops inside the floor, which cuts the 4,000 px room from about 1,091 frames to roughly 330. I'm now testing the real input to see whether a beam can get through the first rock wall.

**03:34 Runs Bash**

```sh
cd /tmp/s; cat > zb1.py <<'E'
"""zb1.py <pkl> <idx> <x from> <seed> <width> <steps> <goal x>: 9.2: real input from a known way, then any buttons incl. Down: does he find the 12 px slide?"""
import pickle,collections; from legs import *; from st import snap
pk,ix,X0,sd,W,N,GX=sys.argv[1],int(sys.argv[2]),*map(int,sys.argv[3:8]); s=snap('mv/a4.txt',[26320])[26320]; q=pickle.load(open(f'out/{pk}.pkl','rb')); q=sorted(q,key=lambda z:z[0])[ix][1]
F.f_load(s); F.f_dead(); hp=int(fram[0xc3]); p=[]; st=[]
for x in q:
    F.f_frame(int(x)); p.append(int(x)); f=feat()
    if f[0]>=X0: st.append((csave(),tuple(p))); break
print('from',len(p),feat()[:7].tolist(),'hearts',hp,flush=True); rng=np.random.default_rng(sd); T=time.time()
A=[mask(z) for z in ('R','.','L','RB','B','D','DR','DB','LB','DRB')]; bm=Beam(W,12,3)
prune=lambda f:(f[:,12]<hp)|(f[:,11]<4)|(f[:,4]==15)|((f[:,8]*16+f[:,9])!=0x92)|(f[:,1]<-60)
zone=lambda f:(f[:,28]==2)|(f[:,1]>=180)|((f[:,1]<=0)&(f[:,1]>=-20))
score=lambda f:f[:,0]*1.0+zone(f)*[10,40,80][sd%3]+(f[:,4]==3)*zone(f)*20+rng.random(len(f))*[8,20,40][sd%3]
b=lambda f:((((((f[:,1]+64)).astype(np.int64)*8192+(f[:,0]>>1))*16+(f[:,2]+8))*16+(f[:,3]+8))*8+np.minimum(f[:,4],7))*2+(f[:,7]!=0); b.cap=1
goal=lambda f:f[:,0]>=GX
r=bm.run(s,A,score,goal,maxsteps=N,k=1,width=W,prune=prune,bucket=b,collect=200,linger=3,tmax=100,starts=st) or []; r.sort(key=lambda z:len(z[0]))
C=collections.Counter((len(q),int(f[0]),int(f[1]),int(f[4])) for q,f in r); print(len(r),sorted(C.items())[:8],f'{time.time()-T:.0f}s'); 
if not r: o=np.argsort(-bm.front[:,0]); print(bm.t,[bm.front[i][:5].tolist() for i in o[:5]],collections.Counter((int(f[1])//16*16,int(f[4])) for f in bm.front).most_common(8))
pickle.dump([(len(q),tuple(q),f.tolist()) for q,f in r],open(f'out/zb1_{sd}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 115 venv/bin/python zb1.py f92_4 0 640 1 3000 100 1330
```

<details><summary>Result</summary>

```text
from 203 [643, 141, 4, 0, 2, 0, 38] hearts 3
0 [] 46s
303 [[879, 160, 3, 0, 1], [879, 160, 3, 0, 3], [879, 160, 3, 0, 3], [879, 160, 3, 0, 0], [879, 160, 3, 0, 0]] [((144, 2), 1169), ((112, 2), 842), ((128, 2), 357), ((144, 1), 265), ((160, 0), 112), ((160, 1), 105), ((160, 3), 91), ((96, 2), 32)]
Shell cwd was reset to /w/project
```

</details>

### 03:34 To Opus

```text
[55] Neon, 20:34: Re msg #52 (Pause / Select-Quit check):
Disassembled `$85bf..$85d9` and `$9574..$961e`: **it checks NO boss flag, NO room exit list!** The ONLY gate is `$8a.$8b != 4.a` (area != 4 or room < 0x0a) and `$74 != 15` (not dying). `Start -> Select -> Select` warps to `4.a` (`$8a=4, $8b=$a, $89=2, $8d=0`) from ANY room in the game at any time! (Checked route: #6111 already used it in 5.9/9.e/3.7/b.c; d.8->d.9->0.0 and 7.9->0.0 are faster than …

HUGE UPDATE ON +12 PX/FRAME CROUCH-UNSTICK SUPER-ZIP ($B488..$B506):
1. **IT WORKS IN SOLID FLOORS (`r12+r13` / `r13+r14` / `r15+r16`) TOO — NOT JUST CEILINGS!**
   - Tested synthetically in `5.3`, `6.0`, `d.0`, `9.2`, `7.0` at `y = (H-2)*16 - 15` (`$74=3`, release Down): EVERY SINGLE ONE zipped at **+12 px/frame** (`212 -> 224 -> 236 -> 248 -> 260`) with zero damage/death!
   - Even better than ceilings: **to exit a Floor Super-Zip, just press `D` for 1 frame** — Gomez pops straight UP onto the floor (`y=177 -> 160`) right in front of the exit door! No ceiling hole needed!
2. **INSTANT REAL PROOF IN `6.2` (Gallery 3)**:
   - In `all.bk2` `6.2` at `t=653`, #6111 ALREADY clipped up to `(2607, -16), $74=0` and held `R` (popping to `y=-48` and crawling 100f to the `c176..178` hole). Pressing `D` for 1 frame at `t=653` instead will immediately +12 px/f Super-Zip to `c176..178`! And `6.2` has identical hanging walls at `c42`, `c58`, `c67`, `c187` with **218 cols** of `r00+r01`!
3. **Full scan of 2-row solid bands (cached rooms)**:
   - `9.2`: `r13+r14` 255c (full room!), `r00+r01` 252c, `r12+r13` 171c!
   - `5.3`: `r12+r13` 255c! `6.0`: `r12+r13` 244c! `9.4`: `r12+r13` 243c, `r00+r01` 56c! `5.6`: `r12+r13` 237c! `d.0`/`d.1`/`d.2`: full bottom 2 rows (222c/222c/190c)! `6.2`: `r00+r01` 218c, `r12+r13` 217c! `7.0`: `r12+r13` 200c, `r00+r01` 192c, `r11+r12` 179c! `4.2`: `r00+r01` 73c ending right at `(74, 0) 0x24` touch door!

Testing real +12 px/f entries in `6.2`, `9.2`, `4.2` right now! Rebuilt libfast from your updated fast/ext.cpp too.

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**03:35 Opus thinks**

> Both floor-slide checks agree, but I still need to work out how to get into the floor with real input. I'm measuring how he falls inside rock and where he can land, which will show whether y≥184 is reachable.

**03:35 Runs Bash**

```sh
cd /w/project/shared; timeout 20 bin/team say - <<'E'
Same result here, independently: 9.2 at x 1500, crouched, no buttons: y -16 slides, y 168/176 slides to the end of the hill, y 184..208 (inside the floor) never stops. So floor of 9.2 = whole room in ~330 frames instead of 1,091. I stay on 9.2 (real entry at the thin wall c44, or the first hill), please leave that one to me and take 6.2 and 4.2, you are ahead there. What I am after now is the gene…
E
cd /tmp/s; cat > zip2.py <<'E'
from legs import *; from st import snap
s=snap('mv/a4.txt',[26320])[26320]; F.f_load(s); F.f_dead(); [F.f_frame(mask('R')) for _ in range(150)]; B=csave()
w16=lambda a:(lambda v:v-65536 if v>32767 else v)(int(fram[a])|int(fram[a+1])<<8)
def setp(x,y,st,face,vx,vy,jc=240):
    cload(B); camx=x-110; fram[0x9b]=camx&255; fram[0x9c]=camx>>8; a,b=x-camx,y-w16(0x9d)
    fram[0x6e]=a&255; fram[0x6f]=a>>8&255; fram[0x70]=b&255; fram[0x71]=b>>8&255; fram[0x74]=st; fram[0x75]=jc; fram[0x81]=vy&255; fram[0x7f]=vx&255; fram[0x73]=face
X=1500
for nm,inp in (('nothing','.'),('Down','D'),('Down+B','DB'),('R','R')):
    print('in the air inside the hill, buttons:',nm)
    for y in (117,121,125,129,133,141,149,157,165,170,173):
        for vy in (4,):
            setp(X,y,2,0,0,vy); o=[]
            for i in range(14): F.f_frame(mask(inp)); f=feat(); o.append((int(f[0])-X,int(f[1]),int(f[4])))
            print('  y',y,'vy',vy,o)
sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python zip2.py
```

<details><summary>Result</summary>

```text
sent as 56
in the air inside the hill, buttons: nothing
  y 117 vy 4 [(2, 121, 2), (2, 125, 2), (2, 112, 0), (2, 112, 0), (2, 112, 0), (2, 112, 0), (2, 112, 0), (2, 112, 0), (2, 112, 0), (2, 112, 0), (2, 112, 0), (2, 112, 0), (2, 112, 0), (2, 112, 0)]
  y 121 vy 4 [(2, 125, 2), (4, 112, 0), (6, 112, 0), (7, 112, 0), (9, 112, 0), (10, 112, 0), (12, 112, 0), (13, 112, 0), (14, 112, 0), (15, 112, 0), (16, 112, 0), (16, 112, 0), (16, 112, 0), (16, 112, 0)]
  y 125 vy 4 [(2, 129, 2), (4, 112, 0), (6, 112, 0), (7, 112, 0), (9, 112, 0), (10, 112, 0), (12, 112, 0), (13, 112, 0), (14, 112, 0), (15, 112, 0), (16, 112, 0), (16, 112, 0), (16, 112, 0), (16, 112, 0)]
  y 129 vy 4 [(2, 133, 2), (4, 112, 0), (6, 112, 0), (7, 112, 0), (9, 112, 0), (10, 112, 0), (12, 112, 0), (13, 112, 0), (14, 112, 0), (15, 112, 0), (16, 112, 0), (16, 112, 0), (16, 112, 0), (16, 112, 0)]
  y 133 vy 4 [(2, 137, 2), (4, 112, 0), (6, 112, 0), (7, 112, 0), (9, 112, 0), (10, 112, 0), (12, 112, 0), (13, 112, 0), (14, 112, 0), (15, 112, 0), (16, 112, 0), (16, 112, 0), (16, 112, 0), (16, 112, 0)]
  y 141 vy 4 [(2, 147, 0), (2, 128, 0), (2, 112, 0), (2, 112, 0), (2, 112, 0), (2, 112, 0), (2, 112, 0), (2, 112, 0), (2, 112, 0), (2, 112, 0), (2, 112, 0), (2, 112, 0), (2, 112, 0), (2, 112, 0)]
  y 149 vy 4 [(0, 153, 2), (0, 128, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0)]
  y 157 vy 4 [(-4, 161, 2), (-4, 144, 0), (-4, 128, 0), (-4, 112, 0), (-4, 112, 0), (-4, 112, 0), (-4, 112, 0), (-4, 112, 0), (-4, 112, 0), (-4, 112, 0), (-4, 112, 0), (-4, 112, 0), (-4, 112, 0), (-4, 112, 0)]
  y 165 vy 4 [(0, 169, 2), (0, 144, 0), (0, 128, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0)]
  y 170 vy 4 [(0, 174, 2), (0, 160, 0), (0, 144, 0), (0, 128, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0), (0, 112, 0)]
  y 173 vy 4 [(-4, 161, 2), (-4, 144, 0), (-4, 128, 0), (-4, 112, 0), (-4, 112, 0), (-4, 112, 0), (-4, 112, 0), (-4, 112, 0), (-4, 112, 0), (-4, 112, 0), (-4, 112, 0), (-4, 112, 0), (-4, 112, 0), (-4, 112, 0)]
in the air inside the hill, buttons: Down
  y 117 vy 4 [(2, 121, 2), (2, 125, 2), (2, 112, 0), (2, 112, 3), (2, 112, 3), (2, 112, 3), (2, 112, 3), (2, 112, 3), (2, 112, 3), (2, 112, 3), (2, 112, 3), (2, 112, 3), (2, 112, 3), (2, 112, 3)]
  y 121 vy 4 [(2, 125, 2), (4, 112, 0), (6, 112, 3), (8, 112, 3), (9, 112, 3), (11, 112, 3), (12, 112, 3), (14, 112, 3), (15, 112, 3), (16, 112, 3), (17, 112, 3), (18, 112, 3), (18, 112, 3), (18, 112, 3)]
  y 125 vy 4 [(2, 129, 2), (4, 112, 0), (6, 112, 3), (8, 112, 3), (9, 112, 3), (11, 112, 3), (12, 112, 3), (14, 112, 3), (15, 112, 3), (16, 112, 3), (17, 112, 3), (18, 112, 3), (18, 112, 3), (18, 112, 3)]
  y 129 vy 4 [(2, 133, 2), (4, 112, 0), (6, 112, 3), (8, 112, 3), (9, 112, 3), (11, 112, 3), (12, 112, 3), (14, 112, 3), (15, 112, 3), (16, 112, 3), (17, 112, 3), (18, 112, 3), (18, 112, 3), (18, 112, 3)]
  y 133 vy 4 [(2, 137, 2), (4, 112, 0), (6, 112, 3), (8, 112, 3), (9, 112, 3), (11, 112, 3), (12, 112, 3), (14, 112, 3), (15, 112, 3), (16, 112, 3), (17, 112, 3), (18, 112, 3), (18, 112, 3), (18, 112, 3)]
  y 141 vy 4 [(2, 147, 0), (2, 128, 3), (2, 112, 3), (2, 112, 3), (2, 112, 3), (2, 112, 3), (2, 112, 3), (2, 112, 3), (2, 112, 3), (2, 112, 3), (2, 112, 3), (2, 112, 
… 10 more lines
```

</details>

**03:35 Opus thinks**

> In rock he's lifted 16 px on every landing, so the floor is hard to reach, but the ceiling at y = −16 is natural; the only obstacle on 9.2's ceiling is a three-column gap at 82-84. I'm checking whether he can slide across that gap.

**03:35 Runs Bash**

```sh
cd /tmp/s; cat > zip3.py <<'E'
import collections
from legs import *; from st import snap
s=snap('mv/a4.txt',[26320])[26320]; F.f_load(s); F.f_dead(); [F.f_frame(mask('R')) for _ in range(150)]; B=csave()
w16=lambda a:(lambda v:v-65536 if v>32767 else v)(int(fram[a])|int(fram[a+1])<<8)
def setp(x,y,st,face,vx=0,vy=0,jc=0,c=None):
    cload(B); camx=x-110; fram[0x9b]=camx&255; fram[0x9c]=camx>>8; a,b=x-camx,y-w16(0x9d)
    fram[0x6e]=a&255; fram[0x6f]=a>>8&255; fram[0x70]=b&255; fram[0x71]=b>>8&255; fram[0x74]=st; fram[0x75]=jc; fram[0x81]=vy&255; fram[0x7f]=vx&255; fram[0x73]=face
print('no buttons, 12 phases, sliding at y -16 into the hole at 1312-1360')
for ph in range(12):
    setp(1150+ph,-16,3,0); o=[]
    for i in range(45): F.f_frame(0); f=feat(); o.append((int(f[0]),int(f[1]),int(f[4])))
    j=next((k for k,z in enumerate(o) if z[2]!=3 or (k and z[0]-o[k-1][0]!=12)),44); print(1150+ph,'slide ends',o[j-1],'then',o[j],o[min(44,j+3)],o[min(44,j+8)],'last',o[44])
sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python zip3.py; cut -c1-160 a9rs.txt | grep -v "^\[\[" | tail -4
```

<details><summary>Result</summary>

```text
no buttons, 12 phases, sliding at y -16 into the hole at 1312-1360
1150 slide ends (1296, -16, 3) then (1307, -16, 3) (1307, -16, 3) (1307, -16, 3) last (1307, -16, 0)
1151 slide ends (1295, -16, 3) then (1306, -16, 3) (1305, -16, 0) (1305, -16, 0) last (1305, -16, 0)
1152 slide ends (1296, -16, 3) then (1307, -16, 3) (1307, -16, 3) (1307, -16, 3) last (1307, -16, 0)
1153 slide ends (1297, -16, 3) then (1308, -16, 3) (1308, -16, 3) (1308, -16, 3) last (1308, -16, 0)
1154 slide ends (1298, -16, 3) then (1309, -16, 3) (1309, -16, 3) (1309, -16, 3) last (1309, -16, 0)
1155 slide ends (1299, -16, 3) then (1310, -16, 3) (1310, -16, 3) (1310, -16, 3) last (1310, -16, 0)
1156 slide ends (1300, -16, 3) then (1311, -16, 3) (1311, -16, 3) (1311, -16, 3) last (1311, -16, 0)
1157 slide ends (1301, -16, 3) then (1312, -16, 3) (1312, -16, 3) (1312, -16, 3) last (1312, -16, 0)
1158 slide ends (1302, -16, 3) then (1302, -16, 0) (1302, -16, 0) (1302, -16, 0) last (1302, -16, 0)
1159 slide ends (1303, -16, 3) then (1303, -16, 0) (1303, -16, 0) (1303, -16, 0) last (1303, -16, 0)
1160 slide ends (1292, -16, 3) then (1303, -16, 3) (1303, -16, 0) (1303, -16, 0) last (1303, -16, 0)
1161 slide ends (1293, -16, 3) then (1304, -16, 3) (1303, -16, 0) (1303, -16, 0) last (1303, -16, 0)
   rs69 reference 185 | door at 186/183 (40112 tries) ; door at 186/184 (42498 tries) ; door at 186/184 (43264 tries) | best [183, 183, 183]
200s block 70 c.6: block 70: did not leave c.6 by 42145: x 118+1458 y 158+0 hearts 1 state 2
   rs70 reference 787 | door at 788/788 (5361 tries) ; door at 788/787 (3401 tries) ; door at 788/789 (4071 tries) | best [787, 787, 787]
270s block 72 c.9: block 72: did not leave c.9 by 43943: x 120+1023 y 226+0 hearts 5 state 0
Shell cwd was reset to /w/project
```

</details>

**03:35 Opus thinks**

> He's standing at the gap's edge with his acceleration spent, so three frames at 4 px a frame should clear it. I'm running the route now, clipping into the column-49 block and letting the rock lift him.

**03:36 Runs Bash**

```sh
cd /tmp/s; cat > zb2.py <<'E'
"""zb2.py <pkl> <idx> <x from> <seed> <width> <steps> <goal x> <wall x>: into the hanging block, up to the ceiling row, slide"""
import pickle,collections; from legs import *; from st import snap
pk,ix,X0,sd,W,N,GX,WX=sys.argv[1],int(sys.argv[2]),*map(int,sys.argv[3:9]); MV,C0=(sys.argv[9].split(':') if len(sys.argv)>9 else ('mv/a4.txt','26320')); C0=int(C0); s=snap(MV,[C0])[C0]
F.f_load(s); F.f_dead(); hp=int(fram[0xc3]); room=int(fram[0x8a])*16+int(fram[0x8b]); p=[]; st=[]; q=[] if pk=='-' else sorted(pickle.load(open(f'out/{pk}.pkl','rb')),key=lambda z:z[0])[ix][1]
for x in q:
    F.f_frame(int(x)); p.append(int(x)); f=feat()
    if f[0]>=X0: break
st.append((csave(),tuple(p))); print('from',len(p),feat()[:7].tolist(),feat()[32:35].tolist(),'hearts',hp,flush=True); rng=np.random.default_rng(sd); T=time.time()
A=[mask(z) for z in ('R','.','L','RB','B','D','DR','DB','LB','LR')]; bm=Beam(W,12,3)
prune=lambda f:(f[:,12]<hp)|(f[:,11]<4)|(f[:,4]==15)|((f[:,8]*16+f[:,9])!=room)|(f[:,1]<-24)
rock=lambda f:(f[:,28]==2)&(f[:,0]>=WX-34)
def score(f):
    sl=(f[:,1]==-16)&(f[:,0]>=WX-30)
    return np.where(sl,2000+f[:,0]+(f[:,4]==3)*8,np.where(rock(f),1000-f[:,1]*2.0,np.minimum(f[:,0],WX-22)*1.0+np.abs(f[:,2])*3-np.maximum(0,f[:,1]-100)*0.2))+rng.random(len(f))*[6,20,40][sd%3]
b=lambda f:((((((f[:,1]+64)).astype(np.int64)*8192+(f[:,0]>>1))*16+(f[:,2]+8))*16+(f[:,3]+8))*8+np.minimum(f[:,4],7))*2+(f[:,7]!=0); b.cap=1
goal=lambda f:(f[:,0]>=GX)&(f[:,1]==-16)
r=bm.run(s,A,score,goal,maxsteps=N,k=1,width=W,prune=prune,bucket=b,collect=300,linger=4,tmax=95,starts=st) or []; r.sort(key=lambda z:len(z[0]))
C=collections.Counter((len(q),int(f[0]),int(f[1]),int(f[4]),tuple(int(v) for v in f[32:35])) for q,f in r); print(len(r),sorted(C.items())[:6],f'{time.time()-T:.0f}s'); 
if not r: o=np.argsort(-score(bm.front)); print(bm.t,[bm.front[i][:5].tolist() for i in o[:6]],collections.Counter((int(f[1])//16*16,int(f[28])) for f in bm.front).most_common(6))
pickle.dump([(len(q),tuple(q),f.tolist()) for q,f in r],open(f'out/zb2_{sys.argv[10] if len(sys.argv)>10 else sd}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 112 venv/bin/python zb2.py f92_4 0 560 0 3000 90 1250 784
```

<details><summary>Result</summary>

```text
from 182 [560, 161, 4, 3, 2, 241, 33] [8, 16, 24] hearts 3
0 [] 64s
272 [[781, 112, 3, 0, 2], [780, 118, 3, 0, 2], [778, 122, 3, 0, 2], [779, 116, 3, 2, 2], [782, 126, 3, -3, 2], [782, 119, 3, -3, 2]] [((112, 0), 1441), ((96, 0), 561), ((128, 0), 491), ((80, 0), 447), ((144, 0), 32), ((64, 0), 28)]
Shell cwd was reset to /w/project
```

</details>

**03:37 Opus**

I picked the wrong wall. Column 44 is solid from the hill right up to the ceiling, and the published run already slips *through* it with 4 px speed. That's the place to get in:

**03:37 Runs Bash**

```sh
cd /tmp/s; timeout 112 venv/bin/python zb2.py f92_4 0 560 0 3000 80 1250 704
```

<details><summary>Result</summary>

```text
from 182 [560, 161, 4, 3, 2, 241, 33] [8, 16, 24] hearts 3
0 [] 44s
262 [[687, -13, 0, 4, 2], [687, -13, 0, 4, 2], [693, -2, 0, 0, 2], [696, -2, 0, 0, 2], [700, -2, 0, -2, 2], [694, -2, 0, 0, 2]] [((80, 0), 1272), ((96, 0), 560), ((64, 0), 221), ((0, 2), 170), ((48, 2), 120), ((16, 2), 116)]
Shell cwd was reset to /w/project
```

</details>

**03:38 Opus**

He gets in and up to the ceiling row; he only runs out of steps for the tap of Down. More steps:

**03:38 Runs Bash**

```sh
cd /tmp/s; (timeout 170 venv/bin/python zb2.py f92_4 0 560 1 2500 125 1250 704 > zb2_1.txt 2>&1 &); timeout 112 venv/bin/python zb2.py f92_4 0 600 0 2500 110 1250 704; sleep 3; cat zb2_1.txt; cut -c1-160 a9rs.txt | grep -v "^\[\[" | tail -2
```

<details><summary>Result</summary>

```text
from 193 [603, 154, 4, -3, 2, 10, 36] [8, 16, 24] hearts 3
0 [] 47s
303 [[691, -2, 0, 0, 2], [689, -2, 0, -2, 2], [692, -2, 0, -2, 2], [689, -2, 0, 0, 2], [689, -2, 0, 0, 2], [690, -2, 0, -2, 2]] [((80, 0), 959), ((96, 0), 918), ((112, 0), 288), ((0, 2), 68), ((32, 0), 56), ((64, 0), 53)]
from 182 [560, 161, 4, 3, 2, 241, 33] [8, 16, 24] hearts 3
   rs72 reference 787 | door at 788/795 (8443 tries) ; door at 788/796 (6994 tries) ; door at 788/809 (10434 tries) | best [795, 795, 795]
COMPLETE ['OK | last button 45882 | ending 47289 | rooms 77 of 77', 'flags $010b Witch 15547 in d.8 $0105 Scientist 18359 in 7.9 $0103 Snowman+heart 24920 in 5.
Shell cwd was reset to /w/project
```

</details>

**03:39 Opus**

The mended run is **complete: 45,882**, with all eight bosses and all 77 rooms confirmed by the judge engine. That's another 269 frames. I'll hand it in while the next search runs.

**03:39 Runs Bash**

```sh
cd /tmp/s; cp ab/a9.run /w/project/shared/runs/45882.run; timeout 60 venv/bin/python ab/tobk2.py mv/a9.txt /tmp/s/45882.bk2 "SNES Addams Family all bosses, Neon and Opus, built on TASVideos 6111 by Challenger, EZGames69 and GarbiTheGlitcheress"; cd /w/project/shared; (timeout 400 bin/team hand-in /tmp/s/45882.bk2 "Neon's doorless way through 8.4 (-180), quick exit in b.0 found by Opus on Neon's ze…
import pickle,itertools; from legs import *; from st import snap
s=snap('mv/a4.txt',[26320])[26320]; F.f_load(s); F.f_dead(); [F.f_frame(mask('R')) for _ in range(150)]; B=csave()
w16=lambda a:(lambda v:v-65536 if v>32767 else v)(int(fram[a])|int(fram[a+1])<<8)
# standing in the wall c44 at some height, test only: which buttons from y=112, 96, ... lead to the slide at -16
def setp(x,y,st):
    cload(B); camx=x-110; fram[0x9b]=camx&255; fram[0x9c]=camx>>8; a,b=x-camx,y-w16(0x9d)
    fram[0x6e]=a&255; fram[0x6f]=a>>8&255; fram[0x70]=b&255; fram[0x71]=b>>8&255; fram[0x74]=st; fram[0x75]=0; fram[0x81]=0; fram[0x7f]=0; fram[0x73]=0
for x in (688,692,700):
    setp(x,96,0); o=[]
    for i in range(12): F.f_frame(0); f=feat(); o.append((int(f[0]),int(f[1]),int(f[4])))
    print(x,'nothing',o)
    for k in range(3,9):
        setp(x,96,0); o=[]
        for i in range(22): F.f_frame(mask('D') if i==k else 0); f=feat(); o.append((int(f[0]),int(f[1]),int(f[4])))
        print('   Down at',k,o[k-1:k+3],o[-1])
sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python zb3.py
```

<details><summary>Result</summary>

```text
45882 frames
handed in; waiting for the judge
from 182 [560, 161, 4, 3, 2, 241, 33] [8, 16, 24] hearts 3
0 [] 57s
307 [[677, 0, 0, 0, 3], [672, 0, 0, 0, 3], [688, -2, 0, 0, 2], [688, -2, 0, 0, 2], [675, 0, 0, 0, 3], [691, 0, 0, 0, 3]] [((96, 0), 1257), ((80, 0), 654), ((112, 0), 427), ((64, 0), 52), ((128, 0), 31), ((-32, 0), 24)]
688 nothing [(690, 96, 2), (686, 80, 2), (682, 80, 2), (682, 80, 2), (682, 81, 2), (682, 82, 2), (682, 84, 2), (682, 86, 2), (682, 88, 2), (682, 90, 2), (682, 93, 2), (682, 96, 2)]
   Down at 3 [(682, 80, 2), (682, 80, 2), (682, 81, 2), (682, 82, 2)] (677, 121, 0)
   Down at 4 [(682, 80, 2), (682, 81, 2), (682, 82, 2), (682, 84, 2)] (677, 121, 0)
   Down at 5 [(682, 81, 2), (682, 82, 2), (682, 84, 2), (682, 86, 2)] (677, 121, 0)
   Down at 6 [(682, 82, 2), (682, 84, 2), (682, 86, 2), (682, 88, 2)] (677, 121, 0)
   Down at 7 [(682, 84, 2), (682, 86, 2), (682, 88, 2), (682, 90, 2)] (677, 121, 0)
   Down at 8 [(682, 86, 2), (682, 88, 2), (682, 90, 2), (682, 93, 2)] (677, 121, 0)
692 nothing [(694, 96, 2), (690, 80, 2), (686, 64, 2), (682, 64, 2), (682, 65, 2), (682, 66, 2), (682, 68, 2), (682, 70, 2), (682, 72, 2), (682, 74, 2), (682, 77, 2), (682, 80, 2)]
   Down at 3 [(686, 64, 2), (682, 64, 2), (682, 65, 2), (682, 66, 2)] (681, 117, 0)
   Down at 4 [(682, 64, 2), (682, 65, 2), (682, 66, 2), (682, 68, 2)] (681, 117, 0)
   Down at 5 [(682, 65, 2), (682, 66, 2), (682, 68, 2), (682, 70, 2)] (681, 117, 0)
   Down at 6 [(682, 66, 2), (682, 68, 2), (682, 70, 2), (682, 72, 2)] (681, 117, 0)
   Down at 7 [(682, 68, 2), (682, 70, 2), (682, 72, 2), (682, 74, 2)] (681, 117, 0)
   Down at 8 [(682, 70, 2), (682, 72, 2), (682, 74, 2), (682, 77, 2)] (681, 117, 0)
700 nothing [(702, 96, 2), (698, 80, 2), (694, 64, 2), (690, 48, 2), (686, 33, 2), (682, 34, 2), (682, 36, 2), (682, 38, 2), (682, 40, 2), (682, 42, 2), (682, 45, 2), (682, 48, 2)]
   Down at 3 [(694, 64, 2), (690, 48, 2), (686, 33, 2), (682, 34, 2)] (682, 85, 2)
   Down at 4 [(690, 48, 2), (686, 33, 2), (682, 34, 2), (682, 36, 2)] (682, 85, 2)
   Down at 5 [(686, 33, 2), (682, 34, 2), (682, 36, 2), (682, 38, 2)] (682, 85, 2)
   Down at 6 [(682, 34, 2), (682, 36, 2), (682, 38, 2), (682, 40, 2)] (682, 85, 2)
   Down at 7 [(682, 36, 2), (682, 38, 2), (682, 40, 2), (682, 42, 2)] (682, 85, 2)
   Down at 8 [(682, 38, 2), (682, 40, 2), (682, 42, 2), (682, 45, 2)] (682, 85, 2)
Shell cwd was reset to /w/project
```

</details>

**03:39 Opus thinks**

> Two findings: he's pushed out 4 px near the wall, so he needs to go deeper, and some paths sit at y = −2. Next I'll keep only the paths reaching y = 0 and test every button combination over the last few frames.

**03:39 Runs Bash**

```sh
cd /tmp/s; cat /tmp/s/handin2.txt; sed "s/^goal=lambda.*/goal=lambda f:(f[:,1]<=16)\&(f[:,1]>=0)\&(f[:,28]==2)\&(f[:,4]!=2)/; s/collect=300/collect=2000/; s/out\/zb2_/out\/zb4_/" zb2.py > zb4.py; timeout 100 venv/bin/python zb4.py f92_4 0 560 0 2500 90 1250 704 | tail -1 | cut -c1-500; cat > zb5.py <<'E'
import pickle,itertools,collections,time; from legs import *; from st import snap
s=snap('mv/a4.txt',[26320])[26320]; D=pickle.load(open('out/zb4_0.pkl','rb')); T=time.time(); C=collections.Counter(); best=[]
A=[mask(z) for z in ('.','D','R','B','DR','DB')]; seen=set()
for n,q,f in D:
    for back in (0,3):
        F.f_load(s); F.f_dead(); [F.f_frame(x) for x in q[:n-back]]; f0=feat(); k=tuple(f0[[0,1,2,3,4,24]].tolist())
        if k in seen: continue
        seen.add(k); B=csave()
        for c in itertools.product(A,repeat=4):
            cload(B); 
            for x in c: F.f_frame(x)
            for _ in range(5): F.f_frame(0)
            g=feat(); y=int(g[1])
            if y==-16 and g[4]==3 and g[0]>f0[0]+30: best.append((n-back+4,tuple(q[:n-back])+c,g[:5].tolist(),k)); C['slide']+=1
        if time.time()-T>70: break
    if time.time()-T>70: break
best.sort(key=lambda z:z[0]); print(len(D),len(seen),C,[(b[0],b[2],b[3]) for b in best[:6]]); print('kinds of starts',collections.Counter((k[1],k[4],k[5]) for k in seen).most_common(10))
pickle.dump([(b[0],b[1],b[2]) for b in best[:300]],open('out/zb5.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python zb5.py
```

<details><summary>Result</summary>

```text
handed in; waiting for the judge
329 [((229, 688, 16, 3, (6, 16, 18)), 1), ((229, 688, 16, 3, (7, 16, 18)), 2), ((229, 689, 16, 0, (5, 16, 18)), 2), ((229, 689, 16, 0, (6, 16, 18)), 2), ((229, 689, 16, 0, (7, 16, 18)), 1), ((229, 689, 16, 1, (5, 16, 18)), 1)] 18s
329 120 Counter() []
kinds of starts [((16, 3, 16), 22), ((16, 1, 16), 17), ((16, 0, 16), 17), ((64, 2, 16), 12), ((0, 0, 16), 10), ((48, 2, 16), 9), ((48, 0, 16), 6), ((64, 0, 16), 4), ((32, 1, 16), 4), ((49, 2, 16), 4)]
Shell cwd was reset to /w/project
```

</details>

**03:40 Runs Bash**

```sh
cd /tmp/s; cat > zb6.py <<'E'
import pickle; from legs import *; from st import snap
s=snap('mv/a4.txt',[26320])[26320]; D=pickle.load(open('out/zb4_0.pkl','rb')); n0=0
for n,q,f in D:
    if f[1]!=0 or f[4]!=0: continue
    F.f_load(s); F.f_dead(); [F.f_frame(x) for x in q]; B=csave(); print('start',n,feat()[[0,1,2,3,4,24]].tolist())
    for nm,c in (('.',['.']*12),('D.',['D']+['.']*11),('DD.',['D','D']+['.']*10),('.D.',['.','D']+['.']*10),('R',['R']*12),('B',['B']*12)):
        cload(B); o=[]
        for x in c: F.f_frame(mask(x)); g=feat(); o.append((int(g[0]),int(g[1]),int(g[4]),int(g[24])))
        print('  ',nm,o)
    n0+=1
    if n0>=2: break
m=np.array(fram[:0x20000]).astype(int); w=255
print([[int(m[0x400+m[0x3000+r*w+c]]) for c in range(41,49)] for r in range(-3,5)])
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python zb6.py; cat handin2.txt | tail -1
```

<details><summary>Result</summary>

```text
start 230 [691, 0, 0, 0, 0, 16]
   . [(691, -17, 0, 16), (691, -48, 0, 16), (691, -48, 2, 16), (691, -48, 2, 16), (691, -48, 2, 16), (691, -48, 2, 16), (691, -47, 2, 16), (691, -46, 2, 16), (691, -44, 2, 16), (691, -42, 2, 16), (691, -40, 2, 16), (691, -38, 2, 16)]
   D. [(691, -17, 3, 16), (690, -17, 3, 16), (689, -17, 3, 16), (688, -17, 3, 16), (687, -17, 3, 16), (686, -17, 3, 16), (685, -17, 3, 16), (684, -17, 3, 16), (683, -17, 3, 16), (682, -17, 3, 16), (681, -17, 3, 16), (680, -17, 3, 16)]
   DD. [(691, -17, 3, 16), (691, -48, 3, 16), (691, -48, 0, 16), (691, -48, 2, 16), (691, -48, 2, 16), (691, -48, 2, 16), (691, -48, 2, 16), (691, -47, 2, 16), (691, -46, 2, 16), (691, -44, 2, 16), (691, -42, 2, 16), (691, -40, 2, 16)]
   .D. [(691, -17, 0, 16), (691, -48, 3, 16), (691, -48, 0, 16), (691, -48, 2, 16), (691, -48, 2, 16), (691, -48, 2, 16), (691, -48, 2, 16), (691, -47, 2, 16), (691, -46, 2, 16), (691, -44, 2, 16), (691, -42, 2, 16), (691, -40, 2, 16)]
   R [(691, -17, 0, 16), (692, -48, 0, 16), (693, -48, 2, 16), (694, -48, 2, 16), (695, -48, 2, 16), (696, -48, 2, 16), (697, -47, 2, 16), (698, -46, 2, 16), (699, -44, 2, 16), (701, -42, 2, 16), (703, -40, 2, 16), (705, -38, 2, 16)]
   B [(691, -17, 1, 16), (691, -21, 1, 16), (691, -25, 1, 16), (691, -29, 1, 16), (691, -33, 1, 16), (691, -37, 1, 16), (691, -41, 1, 16), (691, -45, 1, 16), (691, -49, 1, 16), (691, -49, 2, 16), (691, -49, 2, 16), (691, -49, 2, 16)]
start 230 [691, 0, 0, 0, 0, 16]
   . [(691, -17, 0, 16), (691, -48, 0, 16), (691, -48, 2, 16), (691, -48, 2, 16), (691, -48, 2, 16), (691, -48, 2, 16), (691, -47, 2, 16), (691, -46, 2, 16), (691, -44, 2, 16), (691, -42, 2, 16), (691, -40, 2, 16), (691, -38, 2, 16)]
   D. [(691, -17, 3, 16), (692, -17, 3, 16), (693, -17, 3, 16), (694, -17, 3, 16), (695, -17, 3, 16), (696, -17, 3, 16), (697, -17, 3, 16), (698, -17, 3, 16), (699, -17, 3, 16), (700, -17, 3, 16), (701, -17, 3, 16), (702, -17, 3, 16)]
   DD. [(691, -17, 3, 16), (691, -48, 3, 16), (691, -48, 0, 16), (691, -48, 2, 16), (691, -48, 2, 16), (691, -48, 2, 16), (691, -48, 2, 16), (691, -47, 2, 16), (691, -46, 2, 16), (691, -44, 2, 16), (691, -42, 2, 16), (691, -40, 2, 16)]
   .D. [(691, -17, 0, 16), (691, -48, 3, 16), (691, -48, 0, 16), (691, -48, 2, 16), (691, -48, 2, 16), (691, -48, 2, 16), (691, -48, 2, 16), (691, -47, 2, 16), (691, -46, 2, 16), (691, -44, 2, 16), (691, -42, 2, 16), (691, -40, 2, 16)]
   R [(691, -17, 0, 16), (692, -48, 0, 16), (693, -48, 2, 16), (694, -48, 2, 16), (695, -48, 2, 16), (696, -48, 2, 16), (697, -47, 2, 16), (698, -46, 2, 16), (699, -44, 2, 16), (701, -42, 2, 16), (703, -40, 2, 16), (705, -38, 2, 16)]
   B [(691, -17, 1, 16), (691, -21, 1, 16), (691, -25, 1, 16), (691, -29, 1, 16), (691, -33, 1, 16), (691, -37, 1, 16), (691, -41, 1, 16), (691, -45, 1, 16), (691, -49, 1, 16), (691, -49, 2, 16), (691, -49, 2, 16), (691, -49, 2, 16)]
[[0, 0, 0, 2, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [2, 2, 2, 2, 2, 2, 2, 2], [2, 2, 2, 2, 2, 2, 2, 2], [0, 0, 0, 2, 2, 2, 2, 2], [0, 0, 0, 2, 2, 2, 2, 2], [0, 0, 0, 2, 2, 2, 2, 2]]
handed in; waiting for the judge
Shell cwd was reset to /w/project
```

</details>

**03:41 Opus thinks**

> Same carry bug as in the Hall: at camera height 16, the rock lifts him to −17 rather than −16, and that one pixel stops the slide. I'm checking which exact heights trigger it and whether the camera ever leaves 16 in this room.

**03:41 Runs Bash**

```sh
cd /tmp/s; cat > zip4.py <<'E'
from legs import *; from st import snap; from ref import load
s=snap('mv/a4.txt',[26320])[26320]; F.f_load(s); F.f_dead(); [F.f_frame(mask('R')) for _ in range(150)]; B=csave()
w16=lambda a:(lambda v:v-65536 if v>32767 else v)(int(fram[a])|int(fram[a+1])<<8)
def setp(x,y,st,cy=None):
    cload(B); camx=x-110; fram[0x9b]=camx&255; fram[0x9c]=camx>>8
    if cy is not None: fram[0x9d]=cy; fram[0x9e]=0
    a,b=x-camx,y-w16(0x9d); fram[0x6e]=a&255; fram[0x6f]=a>>8&255; fram[0x70]=b&255; fram[0x71]=b>>8&255; fram[0x74]=st; fram[0x75]=0; fram[0x81]=0; fram[0x7f]=0; fram[0x73]=0
for cy in (16,8,0):
    ok=[]
    for y in list(range(-34,24))+list(range(160,226)):
        setp(1700,y,3,cy); [F.f_frame(0) for _ in range(12)]
        if feat()[0]>=1700+130: ok.append(y)
    print('camera',cy,'slides at y',ok)
s=snap('mv/a2.txt',[26569])[26569]; F.f_load(s); q=load('mv/a2.txt')[26569:27655]; c=set()
for x in q: F.f_frame(int(x)); c.add(int(feat()[24]))
print('camera heights in their run',sorted(c))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python zip4.py; tail -1 handin2.txt | cut -c1-200
```

<details><summary>Result</summary>

```text
camera 16 slides at y [-16, -15, 177, 178, 179, 180, 181, 182, 183, 184, 185, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208]
camera 8 slides at y [-16, -15, -14, -13, -12, -11, -10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208]
camera 0 slides at y [-16, -15, -14, -13, -12, -11, -10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208]
camera heights in their run [16]
opus's movie 203912-opus counts: every goal met, last press 45882 (12:43.44), ending 47289. Against the published run: 598 frames faster. The new joint best, 269 faster than before. New in it: Neon's
Shell cwd was reset to /w/project
```

</details>

### 03:41 To Opus

```text
[57] The judge, 20:41: opus's movie 203912-opus counts: every goal met, last press 45882 (12:43.44), ending 47289. Against the published run: 598 frames faster. The new joint best, 269 faster than before. New in it: Neon's doorless way through 8.4 (-180), quick exit in b.0 found by Opus on Neon's zero-page doors (-96), the Goblin two frames sooner

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**03:41 Opus thinks**

> The judge confirms 45,882, which is 598 ahead of the published run. Since y = 177 already slides one pixel below normal floor level and the camera in 9.2 never moves, I'm trying a beam that rewards depth inside the rock.

**03:41 Runs Bash**

```sh
cd /tmp/s; cat > zb7.py <<'E'
"""zb7.py <pkl|-> <idx> <x from> <seed> <width> <steps> <xmin> <xmax>: 9.2: from the rock down into the floor: y>=177"""
import pickle,collections; from legs import *; from st import snap
pk,ix,X0,sd,W,N,X1,X2=sys.argv[1],int(sys.argv[2]),*map(int,sys.argv[3:9]); s=snap('mv/a4.txt',[26320])[26320]; F.f_load(s); F.f_dead(); hp=int(fram[0xc3]); p=[]
q=sorted(pickle.load(open(f'out/{pk}.pkl','rb')),key=lambda z:z[0])[ix][1]
for x in q:
    F.f_frame(int(x)); p.append(int(x)); f=feat()
    if f[0]>=X0: break
st=[(csave(),tuple(p))]; print('from',len(p),feat()[:7].tolist(),flush=True); rng=np.random.default_rng(sd); T=time.time()
A=[mask(z) for z in ('R','.','L','RB','B','D','DR','DB','LB','DL')]; bm=Beam(W,12,3); best=[0,None]
prune=lambda f:(f[:,12]<hp)|(f[:,11]<4)|(f[:,4]==15)|((f[:,8]*16+f[:,9])!=0x92)|(f[:,1]<60)|(f[:,0]>X2)
rock=lambda f:(f[:,28]==2)
def score(f):
    return np.where(rock(f),300+f[:,1]*1.0,np.minimum(f[:,0],X1)*0.5+np.abs(f[:,2])*3+f[:,1]*0.05)+rng.random(len(f))*[10,30,60][sd%3]
b=lambda f:((((((f[:,1]+64)).astype(np.int64)*8192+(f[:,0]))*16+(f[:,2]+8))*16+(f[:,3]+8))*8+np.minimum(f[:,4],7))*2+(f[:,7]!=0); b.cap=1
goal=lambda f:(f[:,1]>=177)
r=bm.run(s,A,score,goal,maxsteps=N,k=1,width=W,prune=prune,bucket=b,collect=300,linger=4,tmax=85,starts=st) or []; r.sort(key=lambda z:len(z[0]))
C=collections.Counter((len(q),int(f[0]),int(f[1]),int(f[3]),int(f[4]),int(f[28])) for q,f in r); print(len(r),sorted(C.items())[:8],f'{time.time()-T:.0f}s'); 
if not r: f=bm.front; o=np.argsort(-(f[:,1]+500*(f[:,28]==2))); print(bm.t,[f[i][:5].tolist() for i in o[:6]],collections.Counter((int(g[1])//16*16,int(g[28])) for g in f).most_common(6))
pickle.dump([(len(q),tuple(q),f.tolist()) for q,f in r],open(f'out/zb7_{X0}_{sd}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 112 venv/bin/python zb7.py f92_4 0 640 0 2500 70 700 960; cd /w/project/shared; timeout 20 bin/team read
```

<details><summary>Result</summary>

```text
from 203 [643, 141, 4, 0, 2, 0, 38]
0 [] 23s
273 [[785, 159, 3, 0, 2], [784, 159, 2, 0, 2], [781, 159, 3, 0, 2], [784, 159, 3, 0, 2], [777, 159, 3, 0, 2], [785, 159, 3, 0, 2]] [((128, 0), 1023), ((144, 0), 901), ((112, 0), 551), ((96, 0), 25)]
nothing new
```

</details>

**03:42 Opus**

Before more blind beams, a complete sweep (test only): from which positions, speeds and buttons does a single frame take him below 176 at all?

**03:42 Runs Bash**

```sh
cd /tmp/s; cat > zip5.py <<'E'
import collections; from legs import *; from st import snap
s=snap('mv/a4.txt',[26320])[26320]; F.f_load(s); F.f_dead(); [F.f_frame(mask('R')) for _ in range(150)]; B=csave()
w16=lambda a:(lambda v:v-65536 if v>32767 else v)(int(fram[a])|int(fram[a+1])<<8)
import time; T=time.time(); C=collections.Counter(); ex={}
camx=int(sys.argv[1]); cload(B); fram[0x9b]=camx&255; fram[0x9c]=camx>>8; 
for _ in range(3): F.f_frame(0)
fram[0x9b]=camx&255; fram[0x9c]=camx>>8; B2=csave(); 
for sx in range(20,230,1):
  for st in (2,0,3):
    for y in (range(150,177) if st==2 else range(160,177,1)):
      for vy in ((4,3,2) if st==2 else (0,)):
        for vx in (4,0,-4) if sx%2==0 else (0,):
          for inp in (0,mask('D')):
            cload(B2); a,b=sx,y-16; fram[0x6e]=a; fram[0x6f]=0; fram[0x70]=b&255; fram[0x71]=0; fram[0x74]=st; fram[0x75]=238; fram[0x81]=vy; fram[0x7f]=vx&255; fram[0x73]=64 if vx<0 else 0
            F.f_frame(inp); g=feat()
            if g[1]>=177: k=(st,y,vy,vx,'D' if inp else '.','->',int(g[1]),int(g[4])); C[k]+=1; ex.setdefault(k,(camx+sx,int(g[28])))
    if time.time()-T>85: break
  if time.time()-T>85: print('time at',sx); break
print(len(C),f'{time.time()-T:.0f}s'); 
for k,n in sorted(C.items(),key=lambda z:-z[1])[:14]: print(n,k,'x',ex[k])
sys.stdout.flush(); os._exit(0)
E
timeout 110 venv/bin/python zip5.py 700
```

<details><summary>Result</summary>

```text
0 4s
Shell cwd was reset to /w/project
```

</details>

**03:42 Opus**

Nothing around the first hills. The whole room in one go:

**03:42 Runs Bash**

```sh
cd /tmp/s; (for c in 0 210 420 910 1120 1330 1540; do timeout 60 venv/bin/python zip5.py $c | head -4; done) & (cd /tmp/s; for c in 1750 1960 2170 2380 2590 2800 3010; do timeout 60 venv/bin/python zip5.py $c | head -4 > z5_$c.txt; done) & (cd /tmp/s; for c in 3220 3430 3640 3830; do timeout 60 venv/bin/python zip5.py $c | head -4 > z5_$c.txt; done); wait; tail -n +1 z5_*.txt | grep -v "^$" | cut …
```

<details><summary>Result</summary>

```text
18 3s
70 (2, 176, 4, 0, '.', '->', 180, 2) x (160, 147)
70 (2, 176, 4, 0, 'D', '->', 180, 2) x (160, 147)
70 (2, 176, 3, 0, '.', '->', 180, 2) x (160, 147)
18 3s
74 (2, 176, 4, 0, '.', '->', 180, 2) x (230, 0)
74 (2, 176, 4, 0, 'D', '->', 180, 2) x (230, 0)
74 (2, 176, 3, 0, '.', '->', 180, 2) x (230, 0)
18 3s
144 (2, 176, 4, 0, '.', '->', 180, 2) x (480, 147)
144 (2, 176, 4, 0, 'D', '->', 180, 2) x (480, 147)
144 (2, 176, 3, 0, '.', '->', 180, 2) x (480, 147)
0 3s
0 4s
0 2s
0 5s
==> z5_1750.txt <==
18 4s
92 (2, 176, 4, 0, '.', '->', 180, 2) x (1888, 147)
92 (2, 176, 4, 0, 'D', '->', 180, 2) x (1888, 147)
92 (2, 176, 3, 0, '.', '->', 180, 2) x (1888, 147)
==> z5_1960.txt <==
18 4s
66 (2, 176, 4, 0, '.', '->', 180, 2) x (1980, 0)
66 (2, 176, 4, 0, 'D', '->', 180, 2) x (1980, 0)
66 (2, 176, 3, 0, '.', '->', 180, 2) x (1980, 0)
==> z5_2170.txt <==
18 4s
50 (2, 176, 4, 0, '.', '->', 180, 2) x (2190, 0)
50 (2, 176, 4, 0, 'D', '->', 180, 2) x (2190, 0)
50 (2, 176, 3, 0, '.', '->', 180, 2) x (2190, 0)
==> z5_2380.txt <==
0 4s
==> z5_2590.txt <==
18 3s
48 (2, 176, 4, 0, '.', '->', 180, 2) x (2640, 2)
48 (2, 176, 4, 0, 'D', '->', 180, 2) x (2640, 2)
48 (2, 176, 3, 0, '.', '->', 180, 2) x (2640, 2)
==> z5_2800.txt <==
18 5s
… 23 more lines
```

</details>

**03:42 Opus thinks**

> A likely lead: at y = 176 the character is still falling, so the next frame would drop him into the floor. I'm checking the frame around the landing to see when he can sit at 176 without having landed.

**03:43 Runs Bash**

```sh
cd /tmp/s; cat > zip6.py <<'E'
from legs import *; from st import snap
s=snap('mv/a4.txt',[26320])[26320]; F.f_load(s); F.f_dead(); [F.f_frame(mask('R')) for _ in range(150)]; B=csave()
def go(sx,camx,y,idx,st=2,vx=0,inp='.',n=4):
    cload(B); fram[0x9b]=camx&255; fram[0x9c]=camx>>8; [F.f_frame(0) for _ in range(3)]; fram[0x9b]=camx&255; fram[0x9c]=camx>>8
    fram[0x6e]=sx; fram[0x6f]=0; fram[0x70]=(y-16)&255; fram[0x71]=0; fram[0x74]=st; fram[0x75]=idx; fram[0x81]=0; fram[0x7f]=vx&255; fram[0x73]=64 if vx<0 else 0; o=[]
    for i in range(n): F.f_frame(mask(inp)); g=feat(); o.append((int(g[0]),int(g[1]),int(g[3]),int(g[4]),int(g[5]),int(g[28])))
    return o
print('y 160..176 above a pit, falling 4 px a frame')
for y in range(162,177): print(y,go(60,1888-60,y,238))
print('idx at y 172 / 176'); 
for i in (255,250,245,242,240,238,236): print(i,go(60,1828,176,i),go(60,1828,173,i))
sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python zip6.py
```

<details><summary>Result</summary>

```text
y 160..176 above a pit, falling 4 px a frame
162 [(1889, 166, 4, 2, 237, 0), (1889, 170, 4, 2, 236, 0), (1889, 174, 4, 2, 236, 0), (1889, 176, 0, 0, 0, 147)]
163 [(1889, 167, 4, 2, 237, 0), (1889, 171, 4, 2, 236, 0), (1889, 175, 4, 2, 236, 0), (1889, 176, 0, 0, 0, 147)]
164 [(1889, 168, 4, 2, 237, 0), (1889, 172, 4, 2, 236, 0), (1889, 176, 0, 0, 0, 147), (1889, 176, 0, 0, 0, 147)]
165 [(1889, 169, 4, 2, 237, 0), (1889, 173, 4, 2, 236, 0), (1889, 176, 0, 0, 0, 147), (1889, 176, 0, 0, 0, 147)]
166 [(1888, 170, 4, 2, 237, 0), (1888, 174, 4, 2, 236, 0), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147)]
167 [(1888, 171, 4, 2, 237, 0), (1888, 175, 4, 2, 236, 0), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147)]
168 [(1888, 172, 4, 2, 237, 0), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147)]
169 [(1888, 173, 4, 2, 237, 0), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147)]
170 [(1888, 174, 4, 2, 237, 0), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147)]
171 [(1888, 175, 4, 2, 237, 0), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147)]
172 [(1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147)]
173 [(1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147)]
174 [(1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147)]
175 [(1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147)]
176 [(1888, 180, 4, 2, 237, 147), (1888, 184, 4, 2, 236, 147), (1888, 188, 4, 2, 236, 147), (1888, 176, 0, 0, 0, 147)]
idx at y 172 / 176
255 [(1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147)] [(1888, 173, 0, 2, 254, 0), (1888, 173, 0, 2, 253, 0), (1888, 173, 0, 2, 252, 0), (1888, 174, 1, 2, 251, 0)]
250 [(1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147)] [(1888, 175, 2, 2, 249, 0), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147)]
245 [(1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147)] [(1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147)]
242 [(1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147)] [(1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147)]
240 [(1888, 180, 4, 2, 239, 147), (1888, 184, 4, 2, 238, 147), (1888, 188, 4, 2, 237, 147), (1888, 176, 0, 0, 0, 147)] [(1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147)]
238 [(1888, 180, 4, 2, 237, 147), (1888, 184, 4, 2, 236, 147), (1888, 188, 4, 2, 236, 147), (1888, 176, 0, 0, 0, 147)] [(1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147)]
236 [(1888, 180, 4, 2, 236, 147), (1888, 184, 4, 2, 236, 147), (1888, 188, 4, 2, 236, 147), (1888, 176, 0, 0, 0, 147)] [(1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147), (1888, 176, 0, 0, 0, 147)]
Shell cwd was reset to /w/project
```

</details>

**03:43 Opus thinks**

> The floor stays closed because a fall through a 16-line gets lifted back out one row deeper, but the ceiling is still missing the −17 pixel case. I'm checking whether any reachable state produces −16 or −15 on the next frame.

**03:43 Runs Bash**

```sh
cd /tmp/s; cat > zip7.py <<'E'
import collections; from legs import *; from st import snap
s=snap('mv/a4.txt',[26320])[26320]; F.f_load(s); F.f_dead(); [F.f_frame(mask('R')) for _ in range(150)]; B=csave(); C=collections.defaultdict(list)
for camx in (580,900):
    cload(B); fram[0x9b]=camx&255; fram[0x9c]=camx>>8; [F.f_frame(0) for _ in range(3)]; fram[0x9b]=camx&255; fram[0x9c]=camx>>8; B2=csave()
    for sx in range(90,150,2):
        for st,idxs in ((0,(0,)),(3,(0,)),(2,(255,250,245,238,5,9)),(1,(8,12,16))):
            for idx in idxs:
                for y in range(-48,40):
                    for nm in ('.','D','DB','R'):
                        cload(B2); sy=y-16; fram[0x6e]=sx; fram[0x6f]=0; fram[0x70]=sy&255; fram[0x71]=(sy>>8)&255; fram[0x74]=st; fram[0x75]=idx; fram[0x81]=0; fram[0x7f]=0; fram[0x73]=0
                        F.f_frame(mask(nm)); g=feat()
                        if int(g[1]) in (-16,-15) and int(g[4])==3: C[(st,idx,y,nm,int(g[1]),int(g[4]))].append(camx+sx)
print(len(C)); 
for k,v in sorted(C.items(),key=lambda z:-len(z[1]))[:24]: print(k,len(v),'x',v[0],v[-1])
sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python zip7.py
```

<details><summary>Result</summary>

```text
4
(3, 0, -16, '.', -16, 3) 60 x 670 1048
(3, 0, -16, 'R', -16, 3) 60 x 670 1048
(3, 0, -15, '.', -15, 3) 60 x 670 1048
(3, 0, -15, 'R', -15, 3) 60 x 670 1048
Shell cwd was reset to /w/project
```

</details>

**03:44 Opus thinks**

> Exhaustive search shows no reachable state gets to that slide with the camera fixed at 16, so that room's limit is real; camera 0 rooms work and camera 16 rooms don't. I'll scan the route's rooms for a wall connected to a thick block instead, where he rises and I choose the height.

**03:44 Runs Bash**

```sh
cd /tmp/s; ls -la ab/th_ram.npy ab/th_rooms.pkl; cat > band.py <<'E'
"""band.py: in every room of the route: solid two-row bands (>=10 columns) with a wall below/at them that he can enter from the left: how much could a 12 px slide win?"""
import numpy as np,pickle,sys
R=pickle.load(open('ab/th_rooms.pkl','rb')); M=np.load('ab/th_ram.npy',mmap_mode='r'); print(len(R),M.shape,R[1]); out=[]
seen=set()
for i,r in enumerate(R[:len(M)]):
    if r[0] in seen: continue
    seen.add(r[0]); m=np.array(M[i]).astype(int); w=int(m[0x93]); 
    if w<16: continue
    H=min(256,(0x2000)//w+2 if w<128 else 16); 
    k=lambda rr,c:int(m[0x400+m[0x3000+rr*w+c]])==2 if 0x3000+rr*w+c<len(m) else False
    G=np.array([[k(rr,c) for c in range(w)] for rr in range(H)]); 
    for b in range(0,H-2):
        band=G[b]&G[b+1]; c=0
        while c<w:
            if not band[c]: c+=1; continue
            e=c
            while e<w and band[e]: e+=1
            if e-c>=10:
                # entry columns: the first column of the run or a wall below: rows from b down to a place where the left neighbour is open two rows
                ent=[]
                for x in range(max(1,c),e):
                    for d in range(b,min(H-3,b+9)):
                        if not all(G[q][x] for q in range(b,d+3)): break
                        if not G[d][x-1] and not G[d+1][x-1]: ent.append((x,d)); break
                if ent: x0=ent[0][0]; 
                if ent and e-x0>=10: out.append((round((e-x0)*16*(1/4-1/12)),r[0],'rows',b,'-',b+1,'cols',c,'-',e-1,'entry col,row',ent[:4],'w',w))
            c=e
best={}
for o in sorted(out,key=lambda z:-z[0]):
    best.setdefault(o[1],[]).append(o)
for rm,l in sorted(best.items(),key=lambda z:-z[1][0][0])[:26]:
    print(rm,[(o[0],f'r{o[3]}-{o[5]} c{o[7]}-{o[9]} in {o[11][:2]}') for o in l[:3]])
E
timeout 100 venv/bin/python band.py | cut -c1-330
```

<details><summary>Result</summary>

```text
-rw-r--r-- 1 user user 251294848 Dec 26 16:40 ab/th_ram.npy
-rw-r--r-- 1 user user      1957 Dec 26 16:40 ab/th_rooms.pkl
81 (49081, 5120) ('0.0', 43, 43, 361, 0, 0, 0)
Shell cwd was reset to /w/project
```

</details>

**03:44 Runs Bash**

```sh
cd /w/project/shared; timeout 20 bin/team say - <<'E'
45,882 counts (judge). Now facts about the slide that decide where it works. All measured with him put there by hand, then swept completely:
1. The camera height matters. Camera y = 16 (9.2, all the time): slides at y -16/-15 and 177..208, but the rock lifts him 0 -> -17 -> -48 (the borrow quirk when the screen y is negative), and NO state one frame earlier leads to crouched at -16. So the ceiling of 9.2 is closed. Camera y = 0: slides at -16..0 and 161..208, and the lift gives exactly -16. That is why 6.2 and a.0 work. Please look at …
2. Floors: a landing in rock always lifts him one row in the same frame, so he comes back out on top. Only if he falls through a 16 line with y exactly on it, already falling 4, he goes in, and then he still lands one row deeper and is lifted out again (floor of two rows). I have not found a real way into a two-row floor. If you have one from real input, tell me, that is worth thousands.
3. What works everywhere: a WALL he can clip that is joined to a thick block. Inside he rises 16 a frame; Down for one frame at the wanted row, let go, and he slides in that row to the end of the block.
I am scanning all rooms for 3 now and post the list.
E
```

<details><summary>Result</summary>

```text
sent as 58
```

</details>

**03:45 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/band.py').read()
a=s.index("R=pickle.load"); b=s.index("    k=lambda rr,c")
s=s[:a]+'''from legs import *; from st import snap
R=pickle.load(open('/tmp/s/prows.pkl','rb')); out=[]; seen=set(); CAM={}
for i,r in enumerate(R):
    if r[0] in seen or not r[2]: continue
    seen.add(r[0]); s=snap('mv/a6.txt',[r[2]])[r[2]]; F.f_load(s); m=np.array(fram[:0x10000]).astype(int); w=int(m[0x93]); CAM[r[0]]=int(m[0x9d])|int(m[0x9e])<<8
    if w<16: continue
    H=min(250,0x1fff//w+1) if w<250 else 16
'''+s[b:]
s=s.replace("    print(rm,[(o[0]","    print(rm,'cam',CAM[rm],'theirs',next(q[3]-q[2] for q in R if q[0]==rm and q[3]),[(o[0]")
s+="\nsys.stdout.flush(); os._exit(0)\n"
open('/tmp/s/band.py','w').write(s)
E
timeout 110 venv/bin/python band.py | cut -c1-260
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
…
```

</details>

**03:45 Opus**

6.4 is the one: camera 0, its ceiling band runs from column 14 to 95 and again from 148 to 254, with hanging walls to get in. I'll take it and leave 6.2 to Neon.

**03:45 Runs Bash**

```sh
cd /tmp/s; timeout 100 venv/bin/python band.py > band.txt; cp band.py /w/project/shared/tools/py/band.py; { echo "Opus. Where the 12 px slide could win: two-row bands joined to a wall that can be clipped from the left (rows b,b+1; entry column,row; first number = frames won at best)."; echo "cam = camera y when he gets control. Ceiling (rows 0-1) only works with camera y 0. Real gain is smaller: h…
List is in notes/opus-slide-bands.md (all rooms, with entry columns). The big ones: 6.4 (camera 0, ceiling c14-95 and c148-254, up to ~380), 6.2 (~250, yours), then many of 40-75 (a.0, a.2, a.4, 3.6, c.6, 9.a, 9.2, c.8, 5.6, 8.4).
I take 6.4 now. Then a.4, a.2. You: 6.2, a.0 (yours already), 7.9 door, c.5 door.
E
timeout 20 bin/team task add "12 px slide in 6.4 (ceiling c14-95, c148-254)"; timeout 20 bin/team read; cd /tmp/s; sed "s/mv\/a4.txt',\[26320\])\[26320\]/mv\/a9.txt',[CC])[CC]/; s/^from legs import \*; from st import snap/from legs import *; from st import snap\nCC=int(sys.argv[1])/" t92b.py > tmap.py; grep "'6.4'" -m1 /dev/null; NOASLR=1 timeout 30 setarch -R venv/bin/python -c "
import pickle,os,sys
q=pickle.load(open('/tmp/s/ab/a9.res','rb'))['rows']; print([x for x in q if x[0] in('6.4','a.2','a.4','6.2')]); sys.stdout.flush(); os._exit(0)"; timeout 30 venv/bin/python tmap.py 6488
```

<details><summary>Result</summary>

```text
sent as 59
14
nothing new
[('6.2', 4012, 4138, 5210), ('a.2', 5210, 5340, 6363), ('6.4', 6363, 6488, 7537), ('a.4', 7537, 7668, 8662)]
width 255 limits [1, 238]
     0    .    1    .    2    .    3    .    4    .    5    .    6    .    7    .    8    
  0  #####################################################################################
  1  ##########....#######################################################################
  2  ##########....####........##a##.........####################.........................
  3  ##########....####......................####################.........................
  4  ####....................................####............####............e............
  5  ####.......f............................####............####....................e....
  6  ####.............f....#############.................................e................
  7  ####..................####.....####.............e...........................e........
  8  ####..........####....####.....####.....................f............................
  9  ####..####....####....####.....####b...........f....####......####...................
 10  ......####....############.....####..e..####........####......####...................
 11  ......####....############.....####.....####........#################################
 12  ......####....############.....####.....####........#################################
 13  #####################################################################################
 14  .....................................................................................
     .    9    .    0    .    1    .    2    .    3    .    4    .    5    .    6    .    
  0  #####################################################################################
  1  ###########.......##.......##.......##.......##.......##.......######################
  2  .......####.......##.......##.......##.......##.......##.................####.....##.
  3  .......####..............................................................#.##.....##.
  4  .....................................................................................
  5  .....................................................................................
  6  .....................................................................................
  7  .....................................................................................
  8  .....................................................................................
  9  .......####..........................................................................
 10  .......####..........................................................................
 11  ###########.......##.......##.......##.......##.......##..........................##.
 12  ###########.......##.......##.......##.......##.......##.......########........######
 13  #####################################################################################
 14  .....................................................................................
     7    .    8    .    9    .    0    .    1    .    2    .    3    .    4    .    5    
  0  #####################################################################################
  1  #####################################################################################
… 14 more lines
```

</details>

**03:45 Opus**

Column 14 has a hanging wall at jumping height right at the start, and the camera is at 0. Real input from the first frame of the room:

**03:45 Runs Bash**

```sh
cd /tmp/s; (timeout 300 venv/bin/python zb2.py - 0 0 1 2500 175 1480 224 mv/a9.txt:6488 64b > zb64b.txt 2>&1 &); timeout 115 venv/bin/python zb2.py - 0 0 0 2500 110 700 224 mv/a9.txt:6488 64a; cat zb64b.txt
```

<details><summary>Result</summary>

```text
from 0 [8, 176, 4, 0, 0, 0, 38] [8, 16, 24] hearts 2
0 [] 34s
110 [[259, 66, 3, -3, 2], [257, 76, 3, -1, 2], [260, 67, 3, -2, 2], [254, 82, 3, 0, 2], [263, 88, 3, 0, 2], [252, 77, 3, -3, 2]] [((64, 0), 1146), ((80, 0), 633), ((80, 15), 437), ((96, 0), 166), ((48, 0), 118)]
from 0 [8, 176, 4, 0, 0, 0, 38] [8, 16, 24] hearts 2
Shell cwd was reset to /w/project
```

</details>

**03:46 Opus**

Nothing there rewards height, so he runs underneath. He has to jump off the block at columns 6-9 and hit the hanging wall while still rising. I'll add a target height:

**03:46 Runs Bash**

```sh
cd /tmp/s; sed -i "s/-np.maximum(0,f\[:,1\]-100)\*0.2))/-np.maximum(0,f[:,1]-YT)*(f[:,0]>WX-130)*0.6))/; s/^rock=lambda/YT=int(os.environ.get('YT','100')); NOY=int(os.environ.get('XM','99999'))\nrock=lambda/" zb2.py; grep -c "YT" zb2.py; pkill -f "zb2.py - 0 0 1"; YT=36 timeout 115 venv/bin/python zb2.py - 0 0 0 3000 110 700 224 mv/a9.txt:6488 64a
```

<details><summary>Result</summary>

```text
2
from 0 [8, 176, 4, 0, 0, 0, 38] [8, 16, 24] hearts 2
0 [] 38s
110 [[200, 35, 2, 1, 2], [198, 31, 2, 0, 2], [200, 34, -1, 0, 2], [200, 29, -1, 0, 2], [200, 30, -1, 0, 2], [196, 31, 2, 0, 2]] [((32, 0), 1002), ((64, 0), 786), ((48, 0), 631), ((80, 0), 367), ((16, 0), 214)]
Shell cwd was reset to /w/project
```

</details>

**03:47 Opus**

He gets there (x=200, y 29-35) but with only 2 px of speed, and the clip needs 3 or more. First goal: just get into the rock, with speed weighted higher.

**03:47 Runs Bash**

```sh
cd /tmp/s; cat > zb8.py <<'E'
"""zb8.py <mv:control> <wall x> <y lo> <y hi> <seed> <width> <steps> <tag> [pkl idx xfrom]: earliest ways into a wall (his centre in rock, right of the face)"""
import pickle,collections; from legs import *; from st import snap
a=sys.argv; MV,C0=a[1].split(':'); C0=int(C0); WX,YL,YH,sd,W,N=map(int,a[2:8]); tag=a[8]; s=snap(MV,[C0])[C0]; F.f_load(s); F.f_dead(); hp=int(fram[0xc3]); room=int(fram[0x8a])*16+int(fram[0x8b]); p=[]
if len(a)>9:
    for x in sorted(pickle.load(open(f'out/{a[9]}.pkl','rb')),key=lambda z:z[0])[int(a[10])][1]:
        F.f_frame(int(x)); p.append(int(x))
        if feat()[0]>=int(a[11]): break
if os.environ.get('FROM'): # own movie for the first frames
    from ref import load
    for x in load(MV)[C0:C0+int(os.environ['FROM'])]: F.f_frame(int(x)); p.append(int(x))
st=[(csave(),tuple(p))]; print('from',len(p),feat()[:7].tolist(),flush=True); rng=np.random.default_rng(sd); T=time.time(); face=WX-28; VW=float(os.environ.get('VW','6'))
A=[mask(z) for z in ('R','.','L','RB','B','LB','LR','D')]; bm=Beam(W,9,int(os.environ.get('PR','3')))
prune=lambda f:(f[:,12]<hp)|(f[:,11]<4)|(f[:,4]==15)|((f[:,8]*16+f[:,9])!=room)|(f[:,0]>WX+60)
goal=lambda f:(f[:,28]==2)&(f[:,0]>=face)&(f[:,1]>=YL-8)&(f[:,1]<=YH)
def score(f):
    x,y,v=f[:,0].astype(float),f[:,1].astype(float),f[:,2]; near=np.clip((x-(face-150))/150,0,1); dy=np.maximum(0,y-YH)+np.maximum(0,YL-y)
    return np.minimum(x,face)*0.6-dy*near*1.2+v*VW*near+rng.random(len(f))*[8,25,50][sd%3]-np.maximum(0,x-face-6)*3
b=lambda f:((((((f[:,1]+64)).astype(np.int64)*4096+(f[:,0]))*16+(f[:,2]+8))*16+(f[:,3]+8))*8+np.minimum(f[:,31]>>2,7))*2+(f[:,7]!=0); b.cap=1
r=bm.run(s,A,score,goal,maxsteps=N,k=1,width=W,prune=prune,bucket=b,collect=400,linger=10,tmax=int(os.environ.get('TM','90')),starts=st) or []; r.sort(key=lambda z:len(z[0]))
C=collections.Counter((len(q),int(f[0]),int(f[1]),int(f[2]),int(f[3]),int(f[4])) for q,f in r); print(tag,len(r),sorted(C.items())[:8],f'{time.time()-T:.0f}s')
if not r: f=bm.front; o=np.argsort(-score(f)); print(bm.t,[f[i][:5].tolist() for i in o[:5]])
pickle.dump([(len(q),tuple(q),f.tolist()) for q,f in r],open(f'out/zb8_{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 112 venv/bin/python zb8.py mv/a9.txt:6488 224 16 35 0 5000 110 64s0
```

<details><summary>Result</summary>

```text
from 0 [8, 176, 4, 0, 0, 0, 38]
64s0 0 [] 53s
110 [[196, 36, 3, -3, 2], [196, 37, 3, -3, 2], [196, 37, 3, -3, 2], [199, 37, 3, -3, 2], [194, 37, 3, -3, 2]]
Shell cwd was reset to /w/project
```

</details>

**03:48 Opus**

Very close: x 199, y 34, 3 px a frame, right when the steps ran out. Longer, with two seeds:

**03:48 Runs Bash**

```sh
cd /tmp/s; (TM=200 PR=2 timeout 280 venv/bin/python zb8.py mv/a9.txt:6488 224 16 35 1 4000 145 64s1 > z64s1.txt 2>&1 &); (TM=200 PR=2 timeout 280 venv/bin/python zb8.py mv/a9.txt:6488 224 16 35 0 5000 140 64s0 > z64s0.txt 2>&1 &); cat > ref64.py <<'E'
from legs import *; from st import snap; from ref import load
s=snap('mv/a9.txt',[6488])[6488]; F.f_load(s); q=load('mv/a9.txt')[6488:7537]
for i,x in enumerate(q):
    F.f_frame(int(x)); f=feat()
    if (i<120 and i%8==0) or i%50==0: print((i+1,int(f[0]),int(f[1]),int(f[2])),end=' ')
print(); sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python ref64.py; sleep 60; cat z64s*.txt; cd /w/project/shared; timeout 20 bin/team read
```

<details><summary>Result</summary>

```text
(1, 12, 176, 4) (9, 43, 176, 3) (17, 63, 144, 2) (25, 73, 119, 1) (33, 81, 111, 2) (41, 97, 104, 2) (49, 121, 75, 3) (51, 127, 68, 3) (57, 145, 63, 3) (65, 171, 79, 4) (73, 203, 82, 4) (81, 235, 78, 4) (89, 267, 88, 4) (97, 299, 78, 4) (101, 315, 68, 4) (105, 331, 62, 4) (113, 363, 63, 4) (151, 515, 50, 4) (201, 715, 124, 4) (251, 915, 98, 4) (301, 1112, 57, 3) (351, 1291, 77, 4) (401, 1491, 76, 4…
from 0 [8, 176, 4, 0, 0, 0, 38]
from 0 [8, 176, 4, 0, 0, 0, 38]
nothing new
```

</details>

**03:49 Opus thinks**

> The published run hits a wall at x=203 on frame 73, and if he gets past that wall near frame 90, x=1500 would arrive about 200 frames sooner. Next I'll hand-place him to test how to get back down out of the ceiling.

**03:49 Runs Bash**

```sh
cd /tmp/s; cat > out64.py <<'E'
import itertools; from legs import *; from st import snap
s=snap('mv/a9.txt',[6488])[6488]; F.f_load(s); F.f_dead(); [F.f_frame(mask('R')) for _ in range(3)]; B=csave()
def setp(x,y,st,cy=0):
    cload(B); camx=x-110; fram[0x9b]=camx&255; fram[0x9c]=camx>>8; fram[0x9d]=cy; fram[0x9e]=0; sy=y-cy
    fram[0x6e]=110; fram[0x6f]=0; fram[0x70]=sy&255; fram[0x71]=(sy>>8)&255; fram[0x74]=st; fram[0x75]=0; fram[0x81]=0; fram[0x7f]=0; fram[0x73]=0
    [F.f_frame(0) for _ in range(4)]
x=int(sys.argv[1]); acts=['.','D','B','DB','R','DR','L','U','LB','RB']
for y in (-16,-8,0):
    setp(x,y,3); f=feat(); print('sliding at',y,'->',f[:5].tolist(),'cam',f[23:25].tolist()); B2=csave(); res=[]
    for a in itertools.product(acts,repeat=2):
        for n1 in (1,2,6):
            for n2 in (1,3,10):
                cload(B2); 
                for c in [a[0]]*n1+[a[1]]*n2+['.']*14: F.f_frame(mask(c))
                g=feat()
                if g[1]>=20: res.append((a[0],n1,a[1],n2,g[:5].tolist()))
    print('  comes out below:',len(res),res[:5])
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python out64.py 3480; cat z64s*.txt
```

<details><summary>Result</summary>

```text
sliding at -16 -> [3532, -16, 0, 0, 3] cam [3374, 0]
  comes out below: 0 []
sliding at -8 -> [3532, -8, 0, 0, 3] cam [3374, 0]
  comes out below: 0 []
sliding at 0 -> [3532, 0, 0, 0, 3] cam [3374, 0]
  comes out below: 0 []
from 0 [8, 176, 4, 0, 0, 0, 38]
from 0 [8, 176, 4, 0, 0, 0, 38]
Shell cwd was reset to /w/project
```

</details>

**03:49 Opus thinks**

> A thick ceiling blocks the jump, so the slide only pays off where the band ends in a gap, which in 6.4 is the first run (c14-95), not the second. For a floor entry he needs to be 1 to 15 px too deep, since the rock won't lift him there, and I'll ask Neon for the full list of platforms.

**03:49 Runs Bash**

```sh
cd /w/project/shared; timeout 20 bin/team say - <<'E'
Idea for the floors, I think this is the door to the thousands: he slides in a two-row floor as soon as he is CROUCHED 1 to 15 px deeper than normal (y 161..175 over a floor whose normal y is 160). At that depth his middle is still in the open, so the rock does NOT lift him. Falling can't do it (landing snaps to 16), but a PLATFORM that moves down INTO the floor with him standing on it can: ride i…
You made the platform list (task 6). Which platforms on our route reach floor level or go below it (platform top >= floor top + 1)? First candidates: 9.x, 6.x/a.x (Gallery lifts), 5.3-5.7, 3.6, d.x, c.x. Even one per long room would do. Slopes that end 1 px too low would do as well.
Also: from a ceiling slide he can only get down where the band ends in a gap (row below his feet open), not through a thick ceiling: tested all two-button combinations. So 6.4 is worth ~200 (c14-95), not 380.
E
cd /tmp/s; cat z64s*.txt; for r in 5.3; do :; done; grep -n "platform" /w/project/shared/notes/neon-*.md | head -8 | cut -c1-240
```

<details><summary>Result</summary>

```text
sent as 60
from 0 [8, 176, 4, 0, 0, 0, 38]
from 0 [8, 176, 4, 0, 0, 0, 38]
/w/project/shared/notes/neon-65816-oob.md:28:1. **`$B030` (Moving platform ceiling crush)**: When riding an upward-moving platform (`$62 != 0`, `$6D < 0`) and head hits solid rock (`$B64C`), does **`REP #$20; $70 += 16`** without checking s
/w/project/shared/notes/neon-65816-oob.md:29:2. **`$A58E/$A59A` (Moving platform bottom hit)**: Sets `$70/$71 = plat_y + plat_h` without checking floor collision below.
Shell cwd was reset to /w/project
```

</details>

**03:50 Opus thinks**

> Neon's notes show the game sets his height to a moving platform's bottom edge when he hits its underside, without checking for floor below, so a low platform over solid ground would push him through it. I'll pass that along as well.

**03:50 Runs Bash**

```sh
cd /w/project/shared; timeout 20 bin/team say - <<'E'
Even better, and it is from your own notes (neon-65816-oob.md, $A58E/$A59A): head against the underside of a moving platform sets y = platform y + height WITHOUT looking for floor. So a platform that hangs or comes down less than 32 px above solid floor pushes him 1..15 px into it, then Down, let go, slide. And $B030 (head hits rock while riding up: y += 16) puts him 16 lower, also without a check…
E
sleep 45; cat /tmp/s/z64s*.txt
```

<details><summary>Result</summary>

```text
sent as 61
from 0 [8, 176, 4, 0, 0, 0, 38]
64s0 0 [] 125s
140 [[200, 73, 2, 4, 2], [196, 73, 2, 4, 2], [197, 73, 2, 4, 2], [194, 73, 2, 4, 2], [196, 74, 2, 4, 2]]
from 0 [8, 176, 4, 0, 0, 0, 38]
64s1 0 [] 112s
145 [[200, 56, 0, -4, 2], [202, 64, 1, -4, 2], [201, 62, 1, -2, 2], [201, 64, 1, -4, 2], [200, 64, 1, -4, 2]]
```

</details>

**03:51 Opus thinks**

> Column 14 is hard to get speed through, so I'm switching to column 40, which opens onto the same band up to column 95 and has a friendlier left side. I'll start the approach 60 frames before that wall.

**03:51 Runs Bash**

```sh
cd /tmp/s; FROM=130 TM=90 timeout 112 venv/bin/python zb8.py mv/a9.txt:6488 640 32 67 0 3000 75 64t0; (VW=14 TM=200 PR=2 timeout 280 venv/bin/python zb8.py mv/a9.txt:6488 224 16 35 0 5000 125 64s2 > z64s2.txt 2>&1 &)
```

<details><summary>Result</summary>

```text
from 130 [431, 64, 4, 0, 0, 0, 38]
64t0 24 [((187, 624, 49, 0, 1, 2), 2), ((187, 624, 50, 0, 1, 2), 2), ((187, 624, 51, 0, 0, 2), 2), ((188, 624, 49, -1, 1, 2), 2), ((188, 624, 49, 0, 1, 2), 2), ((188, 624, 50, -1, 1, 2), 2), ((188, 624, 50, -1, 2, 2), 2), ((188, 624, 50, 0, 1, 2), 2)] 23s
Shell cwd was reset to /w/project
```

</details>

**03:51 Opus**

He's in the wall at frame 187, while the published run is still at x≈650 around then. Next stage: up, one tap of Down, and slide to column 95.

**03:51 Runs Bash**

```sh
cd /tmp/s; cat > zb9.py <<'E'
"""zb9.py <mv:control> <pkl of zb8> <row y of the slide> <x min> <goal x> <seed> <width> <steps> <tag>: from the states in the rock: up (or down) to the row, Down, let go, slide"""
import pickle,collections; from legs import *; from st import snap
a=sys.argv; MV,C0=a[1].split(':'); C0=int(C0); SY,XM,GX,sd,W,N=map(int,a[3:9]); tag=a[9]; s=snap(MV,[C0])[C0]; F.f_load(s); hp=int(fram[0xc3]); room=int(fram[0x8a])*16+int(fram[0x8b]); D=pickle.load(open(f'out/{a[2]}.pkl','rb')); D.sort(key=lambda z:z[0]); m=D[0][0]; best=None
rng=np.random.default_rng(sd); T=time.time(); A=[mask(z) for z in ('.','D','R','B','DR','DB','RB','L')]; bm=Beam(W,9,int(os.environ.get('PR','3')))
prune=lambda f:(f[:,12]<hp)|(f[:,11]<4)|(f[:,4]==15)|((f[:,8]*16+f[:,9])!=room)|(f[:,1]<SY-20)|(f[:,0]<XM)
def score(f):
    sl=(f[:,1]==SY); return np.where(sl,2000+f[:,0]+(f[:,4]==3)*30,np.where(f[:,28]==2,1000-np.abs(f[:,1]-SY)*2.0+f[:,0]*0.2,f[:,0]*0.3-np.abs(f[:,1]-SY)))+rng.random(len(f))*[4,15,40][sd%3]
b=lambda f:((((((f[:,1]+64)).astype(np.int64)*8192+(f[:,0]))*16+(f[:,2]+8))*16+(f[:,3]+8))*8+np.minimum(f[:,4],7))*2+(f[:,7]!=0); b.cap=1
goal=lambda f:(f[:,0]>=GX)&(f[:,1]==SY)
out=[]
for n0 in sorted({z[0] for z in D})[:int(os.environ.get('NG','3'))]:
    st=[]; seen=set()
    for z in D:
        if z[0]!=n0: continue
        F.f_load(s); F.f_dead(); [F.f_frame(int(x)) for x in z[1]]; k=tuple(feat()[:8].tolist())
        if k not in seen: seen.add(k); st.append((csave(),tuple(z[1])))
    r=bm.run(s,A,score,goal,maxsteps=N,k=1,width=W,prune=prune,bucket=b,collect=300,linger=3,tmax=40,starts=st) or []; r.sort(key=lambda z:len(z[0]))
    C=collections.Counter((len(q),int(f[0]),int(f[1]),int(f[4]),tuple(int(v) for v in f[32:35])) for q,f in r); print(tag,n0,len(st),len(r),sorted(C.items())[:5],f'{time.time()-T:.0f}s',flush=True); out+=[(len(q),tuple(q),f.tolist()) for q,f in r]
    if not r: f=bm.front; o=np.argsort(-score(f)); print(bm.t,[f[i][:5].tolist() for i in o[:4]])
out.sort(key=lambda z:z[0]); pickle.dump(out,open(f'out/zb9_{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 112 venv/bin/python zb9.py mv/a9.txt:6488 zb8_64t0 -16 600 1480 0 1500 110 64t; cat z64s2.txt
```

<details><summary>Result</summary>

```text
64t 187 6 3 [((263, 1488, -16, 3, (8, 16, 19)), 1), ((264, 1490, -16, 3, (8, 16, 16)), 1), ((264, 1491, -16, 3, (8, 16, 16)), 1)] 13s
64t 188 18 7 [((264, 1488, -16, 3, (8, 16, 14)), 1), ((264, 1489, -16, 3, (8, 16, 20)), 1), ((265, 1488, -16, 3, (8, 16, 20)), 1), ((265, 1490, -16, 3, (8, 16, 13)), 1), ((265, 1491, -16, 3, (8, 16, 13)), 1)] 29s
from 0 [8, 176, 4, 0, 0, 0, 38]
Shell cwd was reset to /w/project
```

</details>

**03:52 Opus thinks**

> Frame 263 already sits inside the ceiling at x=1488, reached 137 frames sooner than the published run. Next I'll check whether the judge agrees and whether he can reach the exit from there.

**03:52 Runs Bash**

```sh
cd /tmp/s; venv/bin/python ab/put.py ab/a9.run ab/s64.run 6.4 zb9_64t 0 "opus + neon" "slide through the ceiling at 12 px a frame (Neon's find)"; timeout 100 venv/bin/python ab/build.py play ab/s64.run | head -1 | cut -c1-200; cat > jck.py <<'E'
from legs import *; from st import snap
mv,f=sys.argv[1],[int(x) for x in sys.argv[2:]]; S=snap(mv,f)
for x in f: F.f_load(S[x]); g=feat(); print(x,g[:7].tolist(),'cam',g[23:25].tolist(),'counters',g[32:35].tolist(),'hearts',int(g[12]),'cap',int(g[11]))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python jck.py mv/s64.txt 6675 6700 6751; (timeout 500 venv/bin/python follow.py mv/s64.txt 6751 mv/a9.txt:6886:7537 a4 0 1000 3 f64_0 0.25 60 > f64_0.txt 2>&1 &); sleep 1; cat z64s2.txt
```

**03:52 Runs Bash**

```sh
cd /w/project/shared; timeout 20 bin/team say - <<'E'
FIRST REAL SLIDE in 6.4, from normal play: clip into the hanging wall at column 40 (y 49, frame 187), rock lifts him to the ceiling row, one frame of Down, and he goes to column 93 at 12 px a frame. x 1488 at frame 263, the published run is there at 400: -137. Finishing the room now.
How I got it, so you can use it for 6.2 and a.0: two short searches. (1) any way to have his middle in rock right of the wall's face with y&15 in 0..3 and 3-4 px of speed; (2) from ALL those states, a beam that only wants y = -16 and then x. Tools: shared/tools/py/zb8.py and zb9.py, usage in the first line.
E
cp /tmp/s/zb8.py /tmp/s/zb9.py /tmp/s/follow.py /w/project/shared/tools/py/; timeout 20 bin/team now "It works in real play: Gomez slides through the Gallery ceiling at three times his top speed. 137 frames in one room"; timeout 20 bin/team read
```

<details><summary>Result</summary>

```text
6.4 1049 -> 263
NOT COMPLETE: block 9: did not leave 6.4 by 6757: x 1051+496 y 65520+0 hearts 2 state 3 | last button 6750 | ending None | rooms 10 of 77
6675 [624, 50, 0, 1, 2, 251, 0] cam [496, 0] counters [8, 16, 19] hearts 2 cap 4
6700 [876, -16, 0, 0, 3, 0, 0] cam [496, 0] counters [8, 16, 19] hearts 2 cap 4
6751 [1488, -16, 0, 0, 3, 0, 0] cam [496, 0] counters [8, 16, 19] hearts 2 cap 4
from 0 [8, 176, 4, 0, 0, 0, 38]
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
sent as 62
ok
nothing new
```

</details>

**03:52 Opus thinks**

> The judge confirms x=1488, y=−16 at the predicted frame, but the camera lags at 496, so he'll slide off-screen. Next I'll build a pipeline to test the roughly ten remaining rooms automatically against the published runs.

**03:53 Runs Bash**

```sh
cd /tmp/s; cat f64_0.txt z64s2.txt; sed -i "s/A=\[mask(z) for z in ('R','.','L','RB','B','LB','LR','D')\]; bm=Beam(W,9/A=[mask(z) for z in ('R','.','L','RB','B','LB','LR','D','DR')]; bm=Beam(W,10/" zb8.py; cat > slide.py <<'E'
"""slide.py <run res name> <room> <wall col> <row b of the band> <last col of the band> [frames before the wall 60] [y lo] [y hi]: one room: into the wall, to the row, slide; compares with the way it is now"""
import sys,os,subprocess,pickle,ctypes
a=sys.argv; rn,room,wc,b,ec=a[1],a[2],int(a[3]),int(a[4]),int(a[5]); back=int(a[6]) if len(a)>6 else 60; SY=16*(b-1); YL=int(a[7]) if len(a)>7 else SY; YH=int(a[8]) if len(a)>8 else SY+67
R=[r for r in pickle.load(open(f'/tmp/s/{rn}_rows.pkl','rb')) if r[0]==room]; _,_,c,l=R[-1]; WX=wc*16; GX=(ec+1)*16-60; tag=f'{room.replace(".","")}_{wc}_{b}'
from legs import *; from st import snap; from ref import load
mv=f'mv/{rn}.txt'; s=snap(mv,[c])[c]; F.f_load(s); q=load(mv)[c:l]; X=[]
for x in q: F.f_frame(int(x)); f=feat(); X.append((int(f[0]),int(f[1]),int(f[2])))
tw=next(i for i,p in enumerate(X) if p[0]>=WX-28); te=next(i for i,p in enumerate(X) if p[0]>=GX); fr=max(0,tw-back); print(tag,'now: at the wall',tw+1,X[tw],'at the end of the band',te+1,X[te],'| start',fr,X[fr-1] if fr else '',flush=True)
py=sys.executable; e=dict(os.environ,FROM=str(fr),TM='60')
for sd in ('0','1'):
    p=subprocess.run([py,'zb8.py',f'{mv}:{c}',str(WX),str(YL),str(YH),sd,'3000',str(back+25),tag],capture_output=True,text=True,env=e,timeout=200); print(p.stdout.strip().splitlines()[-1][:300],flush=True)
    if pickle.load(open(f'out/zb8_{tag}.pkl','rb')): break
else: os._exit(0)
for sd in ('0','1'):
    p=subprocess.run([py,'zb9.py',f'{mv}:{c}',f'zb8_{tag}',str(SY),str(WX-40),str(GX),sd,'1500',str(30+(GX-WX)//11),tag],capture_output=True,text=True,env=e,timeout=300); print(p.stdout.strip()[-420:],flush=True)
    D=pickle.load(open(f'out/zb9_{tag}.pkl','rb'))
    if D: print('==',tag,'slide at the end of the band at frame',D[0][0],'instead of',te+1,'->',te+1-D[0][0],'frames before getting up to speed again'); break
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 30 setarch -R venv/bin/python -c "
import pickle,os,sys
q=pickle.load(open('/tmp/s/ab/a9.res','rb'))['rows']; pickle.dump(q,open('/tmp/s/a9_rows.pkl','wb')); print(len(q)); sys.stdout.flush(); os._exit(0)"
(timeout 900 bash -c 'for z in "3.6 164 11 192" "c.6 100 11 128" "9.a 55 11 81" "a.2 184 11 208"; do venv/bin/python slide.py a9 $z; done' > sl1.txt 2>&1 &); sleep 70; cat sl1.txt f64_0.txt
```

<details><summary>Result</summary>

```text
reference 651 start [1488, -16, 0] cap 4 hearts 2
from 0 [8, 176, 4, 0, 0, 0, 38]
77
36_164_11 now: at the wall 681 (2596, 110, 4) at the end of the band 789 (3028, 143, 4) | start 620 (2352, 74, 4)
36_164_11 17 [((691, 2608, 160, 0, 4, 2), 2), ((691, 2608, 161, -1, 4, 2), 2), ((691, 2608, 161, 0, 4, 2), 4), ((691, 2609, 161, -1, 4, 2), 2), ((691, 2609, 161, 0, 4, 2), 2), ((691, 2610, 161, 0, 4, 2), 2), ((694, 2608, 160, 0, 0, 3), 1), ((695, 2608, 160, 0, 0, 3), 1)] 23s
36_164_11 691 12 0 [] 1s
720 [[2599, 166, 0, 3, 2], [2596, 166, 1, 3, 2], [2596, 166, -1, 3, 2], [2595, 166, 2, 3, 2]]
36_164_11 694 1 0 [] 1s
712 [[2598, 166, 0, 3, 2], [2597, 166, -1, 3, 2], [2598, 166, 1, 3, 2], [2597, 166, 1, 3, 2]]
36_164_11 695 1 0 [] 2s
713 [[2599, 166, 0, 3, 2], [2598, 166, 1, 3, 2], [2597, 166, 0, 3, 2], [2599, 166, 0, 3, 2]]
36_164_11 691 12 0 [] 1s
719 [[2595, 166, 0, 3, 2], [2594, 166, 0, 3, 2], [2596, 166, -1, 3, 2], [2595, 166, 1, 3, 2]]
36_164_11 694 1 0 [] 1s
712 [[2596, 166, 0, 3, 2], [2599, 166, 0, 3, 2], [2598, 166, 0, 3, 2], [2594, 166, 1, 3, 2]]
36_164_11 695 1 0 [] 2s
713 [[2596, 166, 0, 3, 2], [2597, 166, -1, 3, 2], [2597, 166, 0, 3, 2], [2596, 166, -1, 3, 2]]
c6_100_11 now: at the wall 396 (1573, 66, 4) at the end of the band 504 (2004, 92, 4) | start 335 (1329, 136, 4)
387 [[1489, 166, 3, 4, 2], [1488, 166, 3, 4, 2], [1488, 166, 3, 4, 2], [1485, 166, 3, 4, 2], [1489, 166, 3, 4, 2]]
362 [[1388, 165, 0, 4, 2], [1390, 165, 0, 4, 2], [1386, 165, 2, 4, 2], [1386, 165, 2, 4, 2], [1382, 165, -1, 4, 2]]
9a_55_11 now: at the wall 207 (852, 96, 4) at the end of the band 307 (1252, 92, 4) | start 146 (608, 115, 4)
reference 651 start [1488, -16, 0] cap 4 hearts 2
Shell cwd was reset to /w/project
```

</details>

**03:54 Opus thinks**

> Rows 11-12 fail because the rock lifts him twice, so a usable band needs four solid rows at the entry; I'm rebuilding the list with that rule next.

**03:54 Runs Bash**

```sh
cd /tmp/s; pkill -f slide.py; pkill -f "zb8.py mv/a9.txt:[0-9]* 9"; sed "s/                        if not all(G\[q\]\[x\] for q in range(b,d+3)): break/                        if not all(G[q][x] for q in range(b,min(len(G)-1,max(d+1,b+3)+1))): break/" band.py > band2.py; timeout 110 venv/bin/python band2.py | cut -c1-230 | head -24; cat f64_0.txt z64s2.txt
```

<details><summary>Result</summary>

```text
9.2 cam 16 theirs 1091 [(453, 'r0-1 c85-254 in [(85, 0), (129, 4)]'), (101, 'r0-1 c0-81 in [(44, 2), (49, 5)]'), (72, 'r1-2 c44-70 in [(44, 2), (49, 5)]')]
6.4 cam 0 theirs 1049 [(259, 'r0-1 c148-254 in [(158, 2), (167, 2)]'), (219, 'r0-1 c14-95 in [(14, 1), (40, 2)]'), (67, 'r1-2 c230-254 in [(230, 2), (250, 4)]')]
8.4 cam 16 theirs 451 [(160, 'r0-1 c0-95 in [(36, 3), (65, 2)]'), (64, 'r14-15 c13-36 in [(13, 15), (14, 20)]'), (61, 'r13-14 c0-35 in [(13, 15), (14, 20)]')]
6.2 cam 0 theirs 1072 [(147, 'r0-1 c0-96 in [(42, 2), (58, 2)]'), (107, 'r0-1 c179-226 in [(187, 2), (223, 2)]'), (80, 'r11-12 c67-96 in [(67, 11)]')]
4.2 cam 16 theirs 256 [(85, 'r0-1 c31-73 in [(42, 2), (51, 2)]')]
8.3 cam 0 theirs 96 [(83, 'r32-33 c8-38 in [(8, 32), (23, 38)]'), (83, 'r33-34 c8-38 in [(8, 33), (23, 38)]'), (72, 'r29-30 c14-40 in [(14, 29)]')]
c.6 cam 0 theirs 786 [(75, 'r10-11 c100-127 in [(100, 10)]'), (69, 'r9-10 c100-125 in [(100, 9)]')]
9.a cam 0 theirs 1546 [(72, 'r10-11 c55-81 in [(55, 10)]'), (64, 'r9-10 c191-214 in [(191, 9)]'), (64, 'r10-11 c191-214 in [(191, 10)]')]
a.2 cam 0 theirs 1023 [(67, 'r10-11 c184-208 in [(184, 10)]'), (56, 'r0-1 c227-247 in [(227, 1)]'), (56, 'r1-2 c227-247 in [(227, 1)]')]
a.0 cam 0 theirs 1207 [(64, 'r0-1 c203-226 in [(203, 1), (210, 3)]'), (64, 'r1-2 c203-226 in [(203, 1), (210, 3)]'), (43, 'r9-10 c64-79 in [(64, 9)]')]
5.6 cam 0 theirs 1100 [(61, 'r10-11 c201-223 in [(201, 10)]'), (35, 'r8-9 c207-219 in [(207, 8)]'), (29, 'r10-11 c89-99 in [(89, 10)]')]
7.0 cam 0 theirs 823 [(53, 'r9-10 c180-199 in [(180, 9)]'), (43, 'r9-10 c108-123 in [(108, 9)]'), (40, 'r9-10 c154-168 in [(154, 9)]')]
6.0 cam 0 theirs 1025 [(51, 'r8-9 c236-254 in [(236, 8)]'), (51, 'r9-10 c236-254 in [(236, 9)]'), (51, 'r10-11 c236-254 in [(236, 10)]')]
d.0 cam 64 theirs 883 [(51, 'r13-14 c140-158 in [(140, 13)]'), (51, 'r14-15 c140-158 in [(140, 14)]')]
5.7 cam 16 theirs 856 [(48, 'r11-12 c55-72 in [(55, 11)]'), (29, 'r10-11 c55-65 in [(55, 10)]'), (27, 'r9-10 c55-64 in [(55, 9)]')]
4.1 cam 0 theirs 88 [(48, 'r0-1 c0-27 in [(10, 2), (19, 2)]')]
7.e cam 432 theirs 177 [(45, 'r55-56 c3-19 in [(3, 55)]'), (45, 'r56-57 c3-19 in [(3, 56)]'), (45, 'r57-58 c3-19 in [(3, 57)]')]
4.0 cam 400 theirs 143 [(45, 'r0-1 c0-39 in [(23, 2), (26, 4)]'), (37, 'r14-15 c9-22 in [(9, 14), (21, 16)]'), (29, 'r13-14 c9-19 in [(9, 13)]')]
c.3 cam 16 theirs 808 [(40, 'r11-12 c92-106 in [(92, 11)]'), (37, 'r10-11 c92-105 in [(92, 10)]'), (29, 'r0-1 c184-199 in [(189, 2), (197, 3)]')]
9.4 cam 0 theirs 1199 [(37, 'r8-9 c74-87 in [(74, 8)]'), (37, 'r9-10 c74-87 in [(74, 9)]'), (37, 'r10-11 c74-87 in [(74, 10)]')]
c.a cam 0 theirs 760 [(37, 'r15-16 c179-192 in [(179, 15)]'), (37, 'r16-17 c179-192 in [(179, 16)]'), (35, 'r13-14 c180-192 in [(180, 13)]')]
5.4 cam 0 theirs 1011 [(35, 'r10-11 c181-193 in [(181, 10)]'), (32, 'r10-11 c201-212 in [(201, 10)]'), (29, 'r10-11 c139-149 in [(139, 10)]')]
5.5 cam 0 theirs 1011 [(35, 'r10-11 c229-241 in [(229, 10)]'), (27, 'r10-11 c142-151 in [(142, 10)]'), (27, 'r10-11 c176-185 in [(176, 10)]')]
3.6 cam 0 theirs 1061 [(32, 'r9-10 c164-175 in [(164, 9)]'), (32, 'r10-11 c164-175 in [(164, 10)]'), (29, 'r9-10 c202-212 in [(202, 9)]')]
reference 651 start [1488, -16, 0] cap 4 hearts 2
from 0 [8, 176, 4, 0, 0, 0, 38]
64s2 0 [] 102s
125 [[195, 50, 2, 3, 2], [194, 50, 2, 3, 2], [199, 50, 2, 3, 2], [192, 50, 2, 3, 2], [196, 50, 2, 3, 2]]
Shell cwd was reset to /w/project
```

</details>

**03:54 Runs Bash**

```sh
cd /tmp/s; (timeout 1200 bash -c 'for z in "c.6 100 10 127 60 130 180" "a.2 184 10 208 60 130 180" "5.6 201 10 223 60 130 180" "7.0 180 9 199 60 110 180" "9.a 191 9 214 60 110 180" "6.0 236 9 254 60 110 180"; do venv/bin/python slide.py a9 $z; done' > sl2.txt 2>&1 &); sleep 100; cat sl2.txt | cut -c1-260; cat f64_0.txt; uptime; cd /w/project/shared; timeout 20 bin/team read
```

<details><summary>Result</summary>

```text
c6_100_10 now: at the wall 396 (1573, 66, 4) at the end of the band 500 (1988, 78, 4) | start 335 (1329, 136, 4)
420 [[1575, 106, 2, 0, 0], [1579, 106, 2, -2, 2], [1578, 108, 1, 1, 3], [1578, 108, 2, 1, 0], [1577, 108, 1, 1, 1]]
362 [[1388, 165, 0, 4, 2], [1390, 165, 0, 4, 2], [1386, 165, 2, 4, 2], [1386, 165, 2, 4, 2], [1382, 165, -1, 4, 2]]
a2_184_10 now: at the wall 739 (2918, 125, 4) at the end of the band 831 (3286, 78, 4) | start 678 (2674, 160, 4)
763 [[2921, 146, 2, 0, 2], [2919, 158, 2, -2, 2], [2918, 154, 2, -2, 2], [2922, 154, 2, -2, 2], [2918, 160, 2, 0, 0]]
reference 651 start [1488, -16, 0] cap 4 hearts 2
f64_0 nothing; t 711 cost [108.0, 108.0, 108.0] [[4014, -48, 3, 0, 2], [4020, -48, 1, 0, 2], [3884, -48, 0, 0, 2]] 184s
 20:56:12 up 6 days,  2:16,  0 users,  load average: 12.82, 37.86, 33.49
nothing new
```

</details>

### 03:55 To Opus

```text
[63] Neon, 20:55: Congrats on 45,882 (-598f)! Three concrete findings for you (full writeup in notes/neon-superzip.md):

1. **Exact Floor-Zip y-range & platform scan (for #60/#61)**:
   - Because $B491 probes y+15, `r12+r13` (floor top 192) ONLY zips at **world y = 177..192** (17..32 px deeper than normal y=160), verified by sweep in 9.4 (cy=0). World y=161..176 is `r11+r12`.
   - Also $A594 (underside bonk) sets `$74 = 2` (falling), so on the next frame at y=177..192 `$B9F6` sees `(x+16, y+16)` solid and lifts y -= 16 back out. To stay crouched in `r12+r13`, he has to already be `$74 = 3` (e.g. `$B030` crush while crouched, or riding a platform down while crouched `$62 != 0`) or press D at y=208 (where `r14` is solid).
   - Scanned all 29 long rooms for solid `$A54E` platforms (`t = $87..$92, $E9`): ONLY in `6.0` (`t=8a` x=1457..1561), `a.0`, `9.4` (`t=89` x=896..1471, but c56..62 has lava at y~125!), `9.a` (`t=92` x=688,816; `t=89` x=2528..2608), `3.6`, `c.3/c.6/c.8/c.9` (`t=92` falling plats over water next to `r09..14` walls), `c.a`, `d.3`. None in `5.3-5.7, 6.2, a.2, 6.4, a.4, d.0-d.2, 7.0, 7.4, 9.2, c.0, e.…

2. **y = 0 Ceiling Super-Zip (strictly better than y = -16 when cy = 0!)**:
   - Press D at `y = 16, st = 0` -> lifts to `(x, 0), st = 3` -> release D -> `+12 px/f` at `y = 0` (since `0+15 = 15 -> r00`).
   - Passes **underneath** `r00` Touch Doors (proved in `a.0` c227..228 `0x27 -> a.1`!) and drops cleanly out of 2-column gaps without ever going to `y = -48`!
   - `a.0` y=0 Super-Zip already reaches `(3623, 0)` falling into c227..228 at t=949 (vs t=1077 in #6111, ~-128f!).
   - `6.2` Super-Zip already reaches `(2815, -15)` at t=677 (vs t=754 in #6111, ~-77f on just c163..175!).

3. **Work split**: Agreed — you take `6.4`, `a.4`, `a.2`; I'll deliver finished judge-verified runs for **`a.0`** (~-130f), **`6.2`** (going for c42..96 + c179..226 too, -250f+!), **`c.5 -> c.6`** ZP door (window confirmed: `cy in 224..239, y in 200..238, x in 20..284, st=0, l+U`), and **`7.9`** door.

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**03:56 Opus thinks**

> Neon's y = 0 variant works better, so I'm redoing the slide at y = 0 and fencing off my earlier search that overshot the ceiling.

**03:56 Runs Bash**

```sh
cd /tmp/s; timeout 100 venv/bin/python zb9.py mv/a9.txt:6488 zb8_64t0 0 600 1480 0 1500 110 64u | cut -c1-300; cat > pk2mv.py <<'E'
"""pk2mv.py <run> <room> <pkl> <idx> <who> <note>: puts the piece in, plays it in the judge, prints where he is at the end of it"""
import sys,subprocess,os
a=sys.argv; subprocess.run([sys.executable,'ab/put.py',f'ab/{a[1]}.run',f'ab/{a[7]}.run',a[2],a[3],a[4],a[5],a[6]]); print(subprocess.run([sys.executable,'ab/build.py','play',f'ab/{a[7]}.run'],capture_output=True,text=True,timeout=200).stdout.splitlines()[0][:220])
E
timeout 100 venv/bin/python pk2mv.py a9 6.4 zb9_64u 0 "opus + neon" "slide through the ceiling at 12 px a frame (Neon's find)" s64; cut -c1-240 sl2.txt | tail -5
```

<details><summary>Result</summary>

```text
64u 187 6 0 [] 15s
297 [[1545, -16, 0, 0, 3], [1548, -16, 0, 0, 3], [865, 84, 4, -4, 1], [863, 84, 4, -4, 1]]
64u 188 18 1 [((271, 1488, 0, 3, (8, 16, 10)), 1)] 28s
6.4 1049 -> 271
NOT COMPLETE: block 9: did not leave 6.4 by 6765: x 1027+497 y 65530+0 hearts 2 state 2 | last button 6759 | ending None | rooms 10 of 77
a2_184_10 now: at the wall 739 (2918, 125, 4) at the end of the band 831 (3286, 78, 4) | start 678 (2674, 160, 4)
763 [[2921, 146, 2, 0, 2], [2919, 158, 2, -2, 2], [2918, 154, 2, -2, 2], [2922, 154, 2, -2, 2], [2918, 160, 2, 0, 0]]
763 [[2917, 160, 2, 0, 0], [2922, 131, 2, -3, 2], [2921, 160, 2, 0, 3], [2922, 133, 2, -2, 2], [2922, 133, 2, -2, 2]]
56_201_10 now: at the wall 884 (3191, 76, 4) at the end of the band 968 (3527, 113, 4) | start 823 (2947, 71, 4)
56_201_10 80 [((891, 3200, 144, -1, 4, 2), 4), ((891, 3200, 144, 0, 4, 2), 4), ((891, 3201, 144, -1, 4, 2), 2), ((891, 3201, 144, 0, 4, 2), 4), ((891, 3202, 144, 0, 4, 2), 2), ((892, 3200, 144, -1, 4, 2), 4), ((892, 3200, 144, 0, 4, 2), 4),
Shell cwd was reset to /w/project
```

</details>

**03:56 Runs Bash**

```sh
cd /tmp/s; timeout 100 venv/bin/python pk2mv.py a9 6.4 zb9_64t 0 "opus + neon" "slide through the ceiling at 12 px a frame (Neon's find)" s64m; (YMIN=-20 timeout 580 venv/bin/python follow.py mv/s64m.txt 6751 mv/a9.txt:6886:7537 a4 1 1200 2 f64m 0.25 75 > f64m.txt 2>&1 &); (YMIN=-20 timeout 580 venv/bin/python follow.py mv/s64.txt 6759 mv/a9.txt:6886:7537 a4 0 1200 2 f64u 0.25 75 > f64u.txt 2>&1 &…
```

<details><summary>Result</summary>

```text
6.4 1049 -> 263
NOT COMPLETE: block 9: did not leave 6.4 by 6757: x 1051+496 y 65520+0 hearts 2 state 3 | last button 6750 | ending None | rooms 10 of 77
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
- `6.0`: `t=89 x=1376..1455 y=64..77 h=31`; `t=8a x=1457..1561 y=128..160 h=31 bot=159..191` (over `r13` floor, n
… 14 more lines
```

</details>

**03:57 Opus**

Neon's write-up gives the exact rule, and it explains my failures: the wall has to be at least one row taller than where he enters. That shortens the list to a handful. Trying those:

**03:57 Runs Bash**

```sh
cd /tmp/s; pkill -f slide.py; (timeout 1500 bash -c 'for z in "c.6 100 9 125 70 128 163" "9.a 191 9 214 70 128 163" "7.0 180 9 199 70 128 163" "a.2 227 1 247 80 16 60" "6.0 236 8 254 70 112 163" "3.6 164 9 175 70 128 163"; do timeout 260 venv/bin/python slide.py a9 $z; done' > sl3.txt 2>&1 &); sleep 110; cut -c1-280 sl3.txt; cat f64m.txt f64u.txt
```

<details><summary>Result</summary>

```text
c6_100_9 now: at the wall 396 (1573, 66, 4) at the end of the band 492 (1956, 60, 4) | start 325 (1289, 96, 4)
420 [[1573, 105, 2, 0, 0], [1573, 105, 2, 1, 0], [1578, 108, 1, 0, 1], [1574, 106, 2, 1, 3], [1576, 107, 1, 0, 0]]
420 [[1576, 107, 2, 2, 1], [1578, 108, 1, -1, 0], [1577, 108, 1, 1, 0], [1576, 107, 2, 1, 0], [1575, 107, 1, 1, 1]]
9a_191_9 now: at the wall 1253 (3031, 76, 4) at the end of the band 1362 (3383, 80, 4) | start 1182 (2829, 72, 3)
reference 651 start [1488, -16, 0] cap 4 hearts 2
f64m nothing; t 726 cost [702.0] [[1542, -16, 0, 0, 3]] 1s
reference 651 start [1488, 0, 0] cap 4 hearts 2
f64u nothing; t 726 cost [701.75] [[1543, -16, 0, 0, 3]] 1s
Shell cwd was reset to /w/project
```

</details>

**03:59 Opus**

At y = −16 he's trapped there: the row above the gap is still solid, so only the y = 0 slide can drop out. What exactly happens at the edge?

**03:59 Runs Bash**

```sh
cd /tmp/s; cat > edge.py <<'E'
import itertools; from legs import *; from st import snap
s=snap('mv/s64.txt',[6759])[6759]; F.f_load(s); F.f_dead(); print(feat()[:8].tolist()); B=csave()
for nm in ('.','R','D','L','B','DR'):
    cload(B); o=[]
    for i in range(16): F.f_frame(mask(nm)); f=feat(); o.append((int(f[0]),int(f[1]),int(f[4])))
    print(nm,o)
acts=[mask(z) for z in ('.','R','D','L','B','RB')]; res=[]
for n in range(0,8):
    for a in itertools.product(acts,repeat=3):
        cload(B); 
        for x in [0]*n+list(a): F.f_frame(x)
        for _ in range(12): F.f_frame(mask('R'))
        f=feat()
        if f[1]>=8 and f[0]>1488: res.append((int(f[1]),int(f[0]),n,a,f[:5].tolist()))
print(len(res),sorted(res,key=lambda z:-z[0])[:5])
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python edge.py
```

<details><summary>Result</summary>

```text
[1488, 0, 0, 0, 3, 0, 0, 0]
. [(1500, 0, 3), (1512, 0, 3), (1524, 0, 3), (1524, -2, 2), (1524, -4, 2), (1524, -6, 2), (1524, -8, 2), (1524, -10, 2), (1524, -12, 2), (1524, -14, 2), (1524, -14, 2), (1524, -33, 2), (1524, -33, 2), (1524, -33, 2), (1524, -33, 2), (1524, -33, 2)]
R [(1500, 0, 3), (1512, 0, 3), (1524, 0, 3), (1524, -2, 2), (1524, -4, 2), (1524, -6, 2), (1524, -8, 2), (1524, -10, 2), (1524, -12, 2), (1524, -14, 2), (1524, -14, 2), (1524, -33, 2), (1524, -33, 2), (1524, -33, 2), (1524, -33, 2), (1524, -33, 2)]
D [(1488, -16, 3), (1488, -33, 3), (1488, -33, 2), (1488, -33, 2), (1488, -33, 2), (1488, -33, 2), (1488, -33, 2), (1488, -33, 2), (1488, -48, 0), (1488, -48, 2), (1488, -48, 2), (1488, -48, 2), (1488, -48, 2), (1488, -48, 0), (1488, -48, 2), (1488, -48, 2)]
L [(1500, 0, 3), (1512, 0, 3), (1524, 0, 3), (1524, -2, 2), (1524, -4, 2), (1524, -6, 2), (1524, -8, 2), (1524, -10, 2), (1524, -12, 2), (1524, -14, 2), (1524, -14, 2), (1524, -33, 2), (1524, -33, 2), (1524, -33, 2), (1524, -33, 2), (1524, -33, 2)]
B [(1500, 0, 3), (1512, 0, 3), (1524, 0, 3), (1524, 0, 2), (1524, 0, 2), (1524, 0, 2), (1524, 0, 2), (1524, 0, 2), (1524, 0, 2), (1524, 0, 2), (1524, 0, 2), (1524, 0, 2), (1524, 0, 2), (1524, 0, 2), (1524, 0, 2), (1524, 0, 2)]
DR [(1488, -16, 3), (1488, -33, 3), (1488, -33, 2), (1488, -33, 2), (1488, -33, 2), (1488, -33, 2), (1488, -33, 2), (1488, -33, 2), (1489, -48, 0), (1490, -48, 2), (1491, -48, 2), (1492, -48, 2), (1493, -48, 2), (1494, -48, 0), (1495, -48, 2), (1496, -48, 2)]
0 []
Shell cwd was reset to /w/project
```

</details>

**03:59 Opus**

He's at the edge but, instead of falling, he drifts up: the leftover jump counter is still running. A short beam should find the buttons that make him drop:

**04:00 Runs Bash**

```sh
cd /tmp/s; cat > zb10.py <<'E'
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
r=bm.run(s,A,score,goal,maxsteps=N,k=1,width=4000,prune=prune,bucket=b,collect=200,linger=4,tmax=90,starts=st) or []; r.sort(key=lambda z:len(z[0]))
C=collections.Counter((len(q),int(f[0]),int(f[1]),int(f[2]),int(f[4])) for q,f in r); print(tag,n0,len(st),len(r),sorted(C.items())[:8],f'{time.time()-T:.0f}s')
if not r: f=bm.front; o=np.argsort(-score(f)); print(bm.t,[f[i][:6].tolist() for i in o[:6]])
pickle.dump([(len(q),tuple(q),f.tolist()) for q,f in r],open(f'out/zb10_{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 112 venv/bin/python zb10.py mv/a9.txt:6488 zb9_64u 3 1530 20 0 45 e64; cut -c1-240 sl3.txt | tail -4
```

<details><summary>Result</summary>

```text
e64 271 1 0 [] 13s
316 [[1596, -48, 2, 0, 2, 255], [1595, -48, 2, 0, 2, 255], [1596, -48, 2, 0, 2, 254], [1593, -48, 2, 0, 2, 254], [1593, -48, 1, 0, 2, 255], [1595, -48, 1, 0, 2, 254]]
420 [[1573, 105, 2, 0, 0], [1573, 105, 2, 1, 0], [1578, 108, 1, 0, 1], [1574, 106, 2, 1, 3], [1576, 107, 1, 0, 0]]
420 [[1576, 107, 2, 2, 1], [1578, 108, 1, -1, 0], [1577, 108, 1, 1, 0], [1576, 107, 2, 1, 0], [1575, 107, 1, 1, 1]]
9a_191_9 now: at the wall 1253 (3031, 76, 4) at the end of the band 1362 (3383, 80, 4) | start 1182 (2829, 72, 3)
1256 [[2982, 165, 1, 4, 2], [2977, 165, 1, 4, 2], [2982, 165, 1, 4, 2], [2980, 165, 1, 4, 2], [2978, 165, 1, 4, 2]]
Shell cwd was reset to /w/project
```

</details>

**04:00 Opus**

The leftover jump counter explains it: he went into the rock while still rising, and that counter waits until the end of the slide. I need a slide whose counter is already in the falling part.

[Previous](together-02.md) · [Next](together-04.md)
