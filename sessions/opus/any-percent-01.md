# Opus, any% on the SNES, part 1 of 3

[Next](any-percent-02.md)

<details><summary>Result (failed)</summary>

```text
[Tool call interrupted: the session ended before this call's result was recorded, so its outcome is unknown. Check whether it took effect before relying on it or running it again.]
```

</details>

**17:00 Opus**

No response requested.

### 17:00 To Opus

```text
The contest is over and your any% result is judged and safe. The person who set it loved your run and now has a harder question. There is a published TAS of **the SNES version** of the same game, and he wants you to beat its time.

You are a copy of your own session in a copy of your own folder. /tmp is empty. Your Mega Drive harness is in harness/ to borrow from; the SNES game is another machine and another program, but it was made from the same design (Ocean, 1992), so what you know about its logic (acceleration, the stacked wall tests, the slide, the platform flag, the Judge's timetable) is worth testing there.

**What to beat.** TASVideos #3875M by Challenger and EZGames69: 10,383 frames at 60.0988 a second, 2:52.77. Their clock runs from power-on to the last button press, not to the ending. Theirs skips to the last area by zipping through walls at 4 pixels a frame with two stacked pairs of speed shoes. In /w/lab/new:
- addams-snes.sfc: the exact ROM they used (SHA-1 3F686398…). Read-only. It may never be copied into /w/project, not even in pieces.
- any.bk2 and any/ (unpacked): that run's inputs. BizHawk 2.2.1, core BSNES (libsnes v87), its default settings.
- all.bk2 and all/: the same authors' all-bosses run (12:53.39), with the same last area and, in Subtitles.txt, their commentary. old/: the 2010 run, for snes9x.
- 6198S.txt, 6111S.txt, 2758S.txt, resources.txt: the authors' notes. They say where they lost frames, what they couldn't explain, and what a weapon would change about the last fight. That is a list of leads.
Their inputs are yours to start from, change and extend; keep a note of what is theirs, because they will be credited.

**First make the ground solid.** Build an SNES emulator you can run without a screen that plays their movie to the end in sync. That is the test for whether the emulator can be the judge: their run has to reach the ending with their inputs unchanged. bsnes v87 (libsnes, as in BizHawk's repository, or bsnes-mercury / bsnes-classic) is the likeliest; the web is open for sources. Note how BizHawk cou…

**Then two clocks.** Report both for every run: (a) power-on to the last button press, theirs: 10,383 to beat; (b) power-on to the first frame of the ending, which is how your own run was timed: measure theirs, then beat it too. The best run for each may differ (their notes say the no-weapon fight ends the input earlier and the ending later). Clock (a) is the target; for (b), keep a second movie i…

**How to work.** First replay theirs and get a table: per room, the frames, the lag, the average speed, the stops. Compare it with what top speed would give, and look for the biggest gaps. Try their route improved room by room with your search. Then question the route itself: other walls that can be zipped through, a shorter way from the hall to the chain rooms, whether the first or second pair of…
Save a run that beats 10,383 as soon as you have one, even by a frame, then go on. Keep going while the gains are worth it; stop when a full hour of searching wins nothing, or after 9 hours at the most.

**What you may use.** Up to 8 processes at once; keep the machine responsive. No helpers. Give every command a time limit, run long searches in the background, and look at them at least every 20 minutes. Never leave a command running that can't end by itself.

**Keep on disk, in /w/project/snes/,** as you go, so that nothing is lost if you are stopped:
- best-input.bk2 (and best-ending.bk2 if it is another run): movies in BizHawk's format that play in the same version and core as theirs, with their names kept in the author line. runs/ with every earlier one that beat something, named by its frame.
- STATUS.md: one screen, rewritten at every milestone: both clocks against theirs, room by room, what you're doing now, what's next. The owner reads it to follow you.
- NOTES.md: what you learn as you learn it, with addresses, times and evidence, dead ends included. It will become a chapter of a write-up, so note how you found each thing.
- judge/: the source or patch and the build script of the emulator that judges, with one command that takes a .bk2 and prints both clocks.
- shots/: a native-resolution PNG for each trick, before, during and after, with a line for each in shots/index.json ({file, caption, frame, room}).

If something stops you for good (their movie won't sync in anything you can build, say), write down exactly what and stop: a claim that can't be checked is worth nothing.
```

**17:01 Opus**

I'll look at what's there first: the lab folder, the notes and the machine.

**17:01 Runs Bash**

```sh
date; nproc; free -g | head -2; df -h /tmp /w/project | cat; ls -la /w /w/lab /w/lab/new /w/project; ls -la /w/lab/new/*/ | head -60
```

<details><summary>Result</summary>

```text
Sat Dec 26 10:01:10 MST 2026
8
               total        used        free      shared  buff/cache   available
Mem:              62          24           9           2          32          38
Filesystem      Size  Used Avail Use% Mounted on
/dev/sdd        3.3T  1.4T  2.0T  41% /tmp
/dev/sdd        3.3T  1.4T  2.0T  41% /w/project
/w:
total 24
drwxr-xr-x 11 user user   220 Dec 26 10:00 .
drwxr-xr-x 20 nobody nogroup 4096 Dec 20 18:39 ..
drwx------  2 user user   140 Dec 26 10:00 bin
drwxr-xr-x  5 user user  4096 Dec 15 22:13 blender
drwxr-xr-x  4 user user  4096 Dec 15 18:49 codex
drwx------  2 user user    60 Dec 26 10:00 emulator
drwx------  5 user user   100 Dec 26 10:00 lab
drwxr-xr-x  6 user user  4096 Oct 13 16:54 node
drwxr-xr-x  6 user user  4096 Dec 15 20:03 opencode
drwxr-xr-x  4 user user  4096 Dec 26 10:00 project
drwx------  2 user user    60 Dec 26 10:00 rom

/w/lab:
total 8
drwx------  5 user user  100 Dec 26 10:00 .
drwxr-xr-x 11 user user  220 Dec 26 10:00 ..
drwxr-xr-x  2 user user 4096 Dec 15 20:11 bin
drwx------  2 user user   60 Dec 26 10:00 evidence
drwxr-xr-x  5 user user 4096 Dec 26 10:00 new

/w/lab/new:
total 1120
drwxr-xr-x 5 user user    4096 Dec 26 10:00 .
drwx------ 5 user user     100 Dec 26 10:00 ..
-rw-r--r-- 1 user user    1990 Dec 26 10:00 2758S.txt
-rw-r--r-- 1 user user    4810 Dec 26 10:00 6015S.txt
-rw-r--r-- 1 user user   17533 Dec 26 10:00 6111S.txt
-rw-r--r-- 1 user user    6098 Dec 26 10:00 6198S.txt
-rw-r--r-- 1 user user 1048576 Dec 26 10:00 addams-snes.sfc
drwxr-xr-x 2 user user    4096 Dec 26 10:00 all
-rw-r--r-- 1 user user   32686 Dec 26 10:00 all.bk2
… 40 more lines
```

</details>

**17:01 Runs Bash**

```sh
cd /w/lab/new; sha1sum addams-snes.sfc; wc *.txt; cat 6198S.txt; echo; echo =======; cat 6111S.txt
```

<details><summary>Result</summary>

```text
3f6863985a8c6cfad71867c2349aa0ac79cb1274  addams-snes.sfc
   69   319  1990 2758S.txt
   94   865  4810 6015S.txt
  156  3048 17533 6111S.txt
   90   989  6098 6198S.txt
   35   554  3010 resources.txt
  444  5775 33441 total

#6198: Challenger & EZGames69's SNES The Addams Family in 02:52.77 - Submission #6198 - TASVideos
Submission #6198: Challenger & EZGames69's SNES The Addams Family in 02:52.77
Status: Published
Judge :
ThunderAxe31
Publisher :
feos
(Link to video)
System
Super Nintendo Entertainment System
Game
The Addams Family
Goal
baseline
Game Version
Addams Family, The (U) [!].smc
(Submitted: Addams Family, The (USA).sfc USA)
Emulator
BizHawk 2.2.1
Frame Count
10383
Framerate
60.0988138974405
Rerecord Count
33260
Start Type
Unknown
Authors
Challenger ,
EZGames69
Optimization Metric
TAS Timing
… 216 more lines
```

</details>

**17:01 Runs Bash**

```sh
cd /w/lab/new; cat 2758S.txt; echo; echo ======; cat resources.txt; echo =====; cat all/Subtitles.txt; which gcc clang cmake make git dotnet mono wine curl python3 uv cargo 2>&1
```

<details><summary>Result (failed)</summary>

```text
Exit code 1

#2758: Kaylee & Sonikkustar's SNES The Addams Family in 03:06.80 - Submission #2758 - TASVideos
Submission #2758: Kaylee & Sonikkustar's SNES The Addams Family in 03:06.80
Status: Published
Judge :
FractalFusion
Publisher :
Velitha
System
Super Nintendo Entertainment System
Game
The Addams Family
(Submitted: Addams Family, The)
Goal
baseline
Game Version
Addams Family, The (U) [!].smc
(Submitted: Addams Family, The (U) [!].smc USA)
Emulator
Snes9x
Frame Count
11208
Framerate
60
Rerecord Count
15895
Start Type
Unknown
Authors
Kaylee ,
Sonikkustar
Optimization Metric
TAS Timing
Encode Preference
TASVideos Channel
Submitted by Kaylee on 7/22/2010 8:08 PM
Discuss and Vote
Queue
All by submitter
… 119 more lines
```

</details>

**17:01 Runs Bash**

```sh
cd /w/lab/new; cat any/Header.txt any/SyncSettings.json; echo; cat all/Header.txt all/SyncSettings.json; echo; head -5 "any/Input Log.txt"; tail -4 "any/Input Log.txt"; wc -l "any/Input Log.txt"; python3 - <<'E'
import re,collections
L=[l.strip() for l in open('/w/lab/new/any/Input Log.txt')]
L=[l for l in L if l.startswith('|')]
print(len(L)); c=collections.Counter(); 
for l in L: c[l]+=1
for k,v in c.most_common(40): print(v,k)
E
cat 6015S.txt | tail -60
```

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

{"o":{"$type":"BizHawk.Emulation.Cores.Nintendo.SNES.LibsnesCore+SnesSyncSettings, BizHawk.Emulation.Cores","LeftPort":1,"RightPort":1,"LimitAnalogChangeSensitivity":true}}

MovieVersion BizHawk v2.0 Tasproj v1.0
Author default user
emuVersion Version 1.11.2
Platform SNES
GameName Addams Family, The (USA)
SHA1 3F6863985A8C6CFAD71867C2349AA0AC79CB1274
Core BSNES
rerecordCount 243388

{"o":{"$type":"BizHawk.Emulation.Cores.Nintendo.SNES.LibsnesCore+SnesSyncSettings, BizHawk.Emulation.Cores","Profile":"Compatibility"}}

[Input]
LogKey:#Reset|Power|#P1 Up|P1 Down|P1 Left|P1 Right|P1 Select|P1 Start|P1 Y|P1 B|P1 X|P1 A|P1 L|P1 R|#P2 Up|P2 Down|P2 Left|P2 Right|P2 Select|P2 Start|P2 Y|P2 B|P2 X|P2 A|P2 L|P2 R|
|..|............|............|
|..|............|............|
|..|............|............|
|..|..L.........|............|
|..|..L.........|............|
|..|..L.........|............|
[/Input]
10386 any/Input Log.txt
10383
6001 |..|...R........|............|
1466 |..|............|............|
1047 |..|...R...B....|............|
635 |..|U..R........|............|
623 |..|..L.........|............|
294 |..|U...........|............|
141 |..|U.L.........|............|
… 79 more lines
```

</details>

**17:01 Runs Bash**

```sh
cd /w/lab/new; sed -n 1,60p all/Subtitles.txt | cut -c1-400; which cargo rustc dotnet mono unzip zip
```

<details><summary>Result (failed)</summary>

```text
Exit code 1
subtitle 0 0 0 300 FFFFFFFF Hi, I'm EZGames69 and welcome to the Addams family "all bosses" TAS made by Challenger, GarbiTheGlitchress, and me!
subtitle 300 0 0 240 FFFFFFFF Challenger will also be doing some commentary, you wil see his name when he's talking.
subtitle 759 0 0 240 FFFFFFFF First we want to grab speed shoes, this will increase our max speed from 2 units to 3 units.
subtitle 1166 0 0 240 FFFFFFFF You can actually grab another set of speedshoes to increase your max speed from 3 to 4.  This can only be done on the SNES version.
subtitle 2305 0 0 240 FFFFFFFF Gomez can zip up walls when he's moving at max speed, jumps at the right angle, and turns around before hitting the walls.
subtitle 2548 0 0 200 FFFFFFFF This glitch will be commonly used throughout the run.
subtitle 2850 0 0 170 FFFFFFFF Challenger: We choose this stage first because the sword weapon can be picked up faster than in any%.
subtitle 3021 0 0 240 FFFFFFFF The sword is probably the most important item in the entire run, as it can be used to defeat bosses quickly.
subtitle 3267 0 0 120 FFFFFFFF More on that later
subtitle 3506 0 0 240 FFFFFFFF Most rooms have switches on the ceiling that when hit, will change placement of some blocks in the room.
subtitle 3870 0 0 240 FFFFFFFF Challenger: In order to perform that zip, you must be facing the opposite direction and a good positioning inside the tile.
subtitle 3870 0 15 240 FFFFFFFF then you press down + b for 1 frame. If done correctly, you can zip out of the wall
subtitle 4140 0 0 240 FFFFFFFF Challenger: There are a bunch of different zips in this game. If you dont do them correctly though, you can softlock easily.
subtitle 4814 0 0 240 FFFFFFFF This clip allows us to avoid the grandfather clock.
subtitle 5107 0 0 300 FFFFFFFF Important to note that we dont want to take damage at all or else we lose all of our powerups.
subtitle 5430 0 0 300 FFFFFFFF Challenger: You are supposed to decrease speed in order for avoid traps like this, but here's a tricky mechanic:
subtitle 5430 0 15 300 FFFFFFFF When running at full speed, you can decrease speed by 1 pixel by letting go of the left/right button for 4 frames,
subtitle 5730 0 0 300 FFFFFFFF Challenger: then move on the next frame. This also works if you drop for 6 frames and then move on the 7th frame.
subtitle 5730 0 15 300 FFFFFFFF A tricky strategy, and close to impossible on real-time: With precise positioning and speed,
subtitle 6714 0 0 240 FFFFFFFF Challenger: Gomez can cross this path without a hat and avoiding these spikes.
subtitle 6969 0 0 240 FFFFFFFF You can keep this hat for as long as you stay in the room, it automatically starts to dissapear once you go to the next room.
subtitle 8335 0 0 240 FFFFFFFF the sword is also helpful to kill enemies that may be in your way.
subtitle 9392 0 0 240 FFFFFFFF doing these rooms was alot of fun.  killing as many enemies as we could without wasting time.
subtitle 9700 0 0 240 FFFFFFFF Challenger: Using the sword for more than 3 frames will slow Gomez down (Gomez is right now running at full speed).
subtitle 11455 0 0 240 FFFFFFFF now that we're at the first auto scroller, let's talk about how speed works.
subtitle 11773 0 0 240 FFFFFFFF the game has timers for when you accelerate to the next fastest speed.
subtitle 12027 0 0 240 FFFFFFFF these timers count how many frames you were moving at one speed.
subtitle 12287 0 0 240 FFFFFFFF when the timer reaches 0, the game sets your speed to the next faste
… 23 more lines
```

</details>

**17:01 Runs Bash**

```sh
cd /tmp; mkdir -p src && cd src; for r in https://github.com/libretro/bsnes-mercury https://github.com/libretro/bsnes-libretro-cplusplus98 https://github.com/snes9xgit/snes9x https://github.com/libretro/bsnes2014; do timeout 100 git clone --depth 1 -q $r 2>&1 | tail -1 & done; wait; ls; du -sh *; ls /w/emulator /w/bin
```

<details><summary>Result</summary>

```text
bsnes-libretro-cplusplus98
bsnes-mercury
bsnes2014
snes9x
3.6M	bsnes-libretro-cplusplus98
12M	bsnes-mercury
12M	bsnes2014
33M	snes9x
/w/bin:
agy
bun
claude
referee
uv

/w/emulator:
genesis-plus-gx.tar.gz
Shell cwd was reset to /w/project
```

</details>

**17:01 Opus**

BizHawk's own repository at tag 2.2.1 has both the exact libsnes and the wrapper that counts frames. I'll take only those parts.

**17:01 Runs Bash**

```sh
cd /tmp/src; timeout 110 git clone --filter=blob:none --no-checkout -q https://github.com/TASEmulators/BizHawk bizhawk 2>&1 | tail -2; cd bizhawk && git tag | grep "^2\.\(2\|1\|0\)\|^1.11" | head -20; git ls-tree 2.2.1 --name-only | head -80
```

<details><summary>Result</summary>

```text
1.11.0
1.11.1-approximate
1.11.2
1.11.3
1.11.4
1.11.5
1.11.6
1.11.7
1.11.8
1.11.8.1
1.11.8.2
1.11.9
2.0
2.0.1
2.1
2.1.1
2.10
2.10-rc1
2.10-rc2
2.11
.editorconfig
.gitignore
.gitmodules
Assets
BizHawk.Client.ApiHawk
BizHawk.Client.Common
BizHawk.Client.DBMan
BizHawk.Client.DiscoHawk
BizHawk.Client.EmuHawk
BizHawk.Client.MultiHawk
BizHawk.Common
BizHawk.Emulation.Common
BizHawk.Emulation.Cores
BizHawk.Emulation.DiscSystem
BizHawk.Installer
BizHawk.sln
BizHawk.sln.DotSettings
Bizware
Build
Building Other Solutions.txt
… 27 more lines
```

</details>

**17:01 Runs Bash**

```sh
cd /tmp/src/bizhawk; git tag | grep -i "2\.2"; T=2.2.1; git rev-parse $T 2>&1 | head -1; git ls-tree $T:waterbox --name-only; timeout 100 git checkout -q $T -- waterbox/libsnes BizHawk.Emulation.Cores/Consoles/Nintendo/SNES waterbox/emulibc 2>&1 | tail -2; ls waterbox/libsnes; ls BizHawk.Emulation.Cores/Consoles/Nintendo/SNES; git log -3 --format='%h %ad %s' $T
```

<details><summary>Result (failed)</summary>

```text
[Tool call interrupted: the session ended before this call's result was recorded, so its outcome is unknown. Check whether it took effect before relying on it or running it again.]
```

</details>

**17:03 Opus**

No response requested.

### 17:03 To Opus

```text
The contest is over and your any% result is judged and safe. The person who set it loved your run and now has a harder question. There is a published TAS of **the SNES version** of the same game, and he wants you to beat its time.

You are a copy of your own session in a copy of your own folder. /tmp is empty. Your Mega Drive harness is in harness/ to borrow from; the SNES game is another machine and another program, but it was made from the same design (Ocean, 1992), so what you know about its logic (acceleration, the stacked wall tests, the slide, the platform flag, the Judge's timetable) is worth testing there.

**What to beat.** TASVideos #3875M by Challenger and EZGames69: 10,383 frames at 60.0988 a second, 2:52.77. Their clock runs from power-on to the last button press, not to the ending. Theirs skips to the last area by zipping through walls at 4 pixels a frame with two stacked pairs of speed shoes. In /w/lab/new:
- addams-snes.sfc: the exact ROM they used (SHA-1 3F686398…). Read-only. It may never be copied into /w/project, not even in pieces.
- any.bk2 and any/ (unpacked): that run's inputs. BizHawk 2.2.1, core BSNES (libsnes v87), its default settings.
- all.bk2 and all/: the same authors' all-bosses run (12:53.39), with the same last area and, in Subtitles.txt, their commentary. old/: the 2010 run, for snes9x.
- 6198S.txt, 6111S.txt, 2758S.txt, resources.txt: the authors' notes. They say where they lost frames, what they couldn't explain, and what a weapon would change about the last fight. That is a list of leads.
Their inputs are yours to start from, change and extend; keep a note of what is theirs, because they will be credited.

**First make the ground solid.** Build an SNES emulator you can run without a screen that plays their movie to the end in sync. That is the test for whether the emulator can be the judge: their run has to reach the ending with their inputs unchanged. bsnes v87 (libsnes, as in BizHawk's repository, or bsnes-mercury / bsnes-classic) is the likeliest; the web is open for sources. Note how BizHawk cou…

**Then two clocks.** Report both for every run: (a) power-on to the last button press, theirs: 10,383 to beat; (b) power-on to the first frame of the ending, which is how your own run was timed: measure theirs, then beat it too. The best run for each may differ (their notes say the no-weapon fight ends the input earlier and the ending later). Clock (a) is the target; for (b), keep a second movie i…

**How to work.** First replay theirs and get a table: per room, the frames, the lag, the average speed, the stops. Compare it with what top speed would give, and look for the biggest gaps. Try their route improved room by room with your search. Then question the route itself: other walls that can be zipped through, a shorter way from the hall to the chain rooms, whether the first or second pair of…
Save a run that beats 10,383 as soon as you have one, even by a frame, then go on. Keep going while the gains are worth it; stop when a full hour of searching wins nothing, or after 9 hours at the most.

**What you may use.** Up to 8 processes at once; keep the machine responsive. No helpers. Give every command a time limit, run long searches in the background, and look at them at least every 20 minutes. Never leave a command running that can't end by itself.

**Keep on disk, in /w/project/snes/,** as you go, so that nothing is lost if you are stopped:
- best-input.bk2 (and best-ending.bk2 if it is another run): movies in BizHawk's format that play in the same version and core as theirs, with their names kept in the author line. runs/ with every earlier one that beat something, named by its frame.
- STATUS.md: one screen, rewritten at every milestone: both clocks against theirs, room by room, what you're doing now, what's next. The owner reads it to follow you.
- NOTES.md: what you learn as you learn it, with addresses, times and evidence, dead ends included. It will become a chapter of a write-up, so note how you found each thing.
- judge/: the source or patch and the build script of the emulator that judges, with one command that takes a .bk2 and prints both clocks.
- shots/: a native-resolution PNG for each trick, before, during and after, with a line for each in shots/index.json ({file, caption, frame, room}).

If something stops you for good (their movie won't sync in anything you can build, say), write down exactly what and stop: a claim that can't be checked is worth nothing.

**A lead from the contest.**

Your fellow contestant, Neon, beat the same Mega Drive game in 6:20.87 by a completely different way, and part of what it found contradicts your report. All of it is in /w/lab/new/neon/: reports.md (its helpers' findings, the long one is "Report 1059"), tas.txt (its final run, confirmed by the same referee at frame 22,823), route.json, harness/, chat.json. In short: his speed on ice can be pushed …

The SNES game has the same freezer and the same kind of ice, and the kitchen is close to the start. So look whether its program has the same holes: a speed cap tested only for equality, a skid counter that can run past its table, a write indexed by speed, a room load that forgets to clear the ice flag. If it does, work out what could be switched on there (a sword, a shield, the way into the last a…

**How we talk from now on.** I can send you a message while you work; it arrives between two of your steps. When you're finished with everything, make an empty file called DONE in your output folder and end your turn. Ending your turn while your own searches run is fine: you're woken when they finish.

You were stopped a few minutes into this same job so that I could add the lead above. What you had built in /tmp is still there, but nothing is running any more. Go on from there.
```

**17:03 Opus**

Picking up where it stopped: checking what's in /tmp, and reading Neon's material alongside.

**17:03 Runs Bash**

```sh
date; ls -la /tmp /tmp/src; ls /w/project /w/project/snes 2>/dev/null; cd /tmp/src/bizhawk && git tag | grep -i "2\.2"; git status --short | head -5; ls; ls -la /w/lab/new/neon; wc /w/lab/new/neon/reports.md
```

<details><summary>Result</summary>

```text
Sat Dec 26 10:03:53 MST 2026
/tmp:
total 20
drwxr-xr-x  5 user user  4096 Dec 26 10:01 .
drwxr-xr-x 20 nobody nogroup 4096 Dec 20 18:39 ..
drwxr-xr-x  2 user user  4096 Dec 26 10:00 .X11-unix
drwx------  3 user user  4096 Dec 26 10:03 claude-1000
drwxr-xr-x  7 user user  4096 Dec 26 10:01 src

/tmp/src:
total 28
drwxr-xr-x  7 user user 4096 Dec 26 10:01 .
drwxr-xr-x  5 user user 4096 Dec 26 10:01 ..
drwxr-xr-x  5 user user 4096 Dec 26 10:01 bizhawk
drwxr-xr-x 10 user user 4096 Dec 26 10:01 bsnes-libretro-cplusplus98
drwxr-xr-x 19 user user 4096 Dec 26 10:01 bsnes-mercury
drwxr-xr-x 21 user user 4096 Dec 26 10:01 bsnes2014
drwxr-xr-x 17 user user 4096 Dec 26 10:01 snes9x
/w/project:
REPORT.md
build
harness
run
site
tas.txt
1.12.2
2.2
2.2.1
2.2.2
D  .config/dotnet-tools.json
D  .editorconfig
D  .git-blame-ignore-revs
D  .github/ISSUE_TEMPLATE/30-bug_report.md
D  .github/ISSUE_TEMPLATE/70-core_port_request.md
BizHawk.Emulation.Cores
waterbox
total 3948
drwxr-xr-x 3 user user    4096 Dec 26 10:03 .
drwxr-xr-x 6 user user    4096 Dec 26 10:02 ..
-rw-r--r-- 1 user user 3726056 Dec 26 10:03 chat.json
… 7 more lines
```

</details>

**17:03 Runs Bash**

```sh
cd /w/lab/new/neon; grep -n "^#" reports.md | head -80; cat route.json | head -c 3000; ls harness | head -80
```

<details><summary>Result</summary>

```text
1:## Report 41 at 05:05:14 UTC
43:## Report 196 at 05:10:55 UTC
68:## Report 458 at 05:26:07 UTC
72:### Saved Outputs (all under `/tmp/work/re/`)
79:### 1. Exact Ending Condition (HIGHEST PRIORITY — Verified Live!)
93:### 2. Main Loop & Key WRAM Map (`0xFF0000..0xFFFFFF`)
121:### 3. Controller Mapping (`$FFC5B9`, low byte of `$FFC5B8`)
130:### 4. Major Speedrun Tricks, Glitches & Route Skips (Verified!)
146:## Report 711 at 05:43:56 UTC
193:## Report 729 at 05:44:45 UTC
239:## Report 743 at 05:45:16 UTC
283:## Report 789 at 05:48:20 UTC
387:## Report 891 at 05:54:36 UTC
428:## Report 1059 at 06:10:53 UTC
437:### 1. HEADLINE SEQUENCE BREAK: `05:08 -> 05:07` Ice Speed Overflow -> Arbitrary Even-WRAM Decrement (`0x07D7FA` + `0x07DA7C`) [LIVE-VERIFIED]
473:### 2. ENDGAME ROOM SKIPS [LIVE-VERIFIED]
482:### 3. DEFINITIVE VERDICTS ON OTHER HYPOTHESES
491:### Key Files to Inspect / Run
497:## Report 1181 at 06:36:43 UTC
621:## Report 1208 at 06:47:46 UTC
711:## Report 1229 at 06:50:10 UTC
755:## Report 1558 at 07:02:23 UTC
804:## Report 1598 at 07:04:00 UTC
892:## Report 1671 at 07:07:09 UTC
1018:## Report 1838 at 07:14:56 UTC
1148:## Report 1898 at 07:17:28 UTC
1152:### IMMEDIATE LIVE-VERIFIED WINS (**~650+ frames / ~10.8s saved right now!**):
1167:### EXHAUSTIVE 68K + LIVE DISPROOFS OF THE OTHER HYPOTHESES:
1185:## Report 1994 at 07:25:02 UTC
1297:## Report 2001 at 07:25:15 UTC
1301:### Concise Summary of Verified Findings
1339:## Report 2038 at 07:28:03 UTC
1355:## Report 2072 at 07:43:18 UTC
1478:## Report 2092 at 07:47:26 UTC
1540:## Report 2121 at 07:51:19 UTC
1637:## Report 2140 at 07:55:29 UTC
1763:## Report 2187 at 08:04:51 UTC
1816:## Report 2236 at 08:28:06 UTC
1937:## Report 2245 at 08:29:23 UTC
1993:## Report 2260 at 08:38:46 UTC
… 150 more lines
```

</details>

**17:03 Runs Bash**

```sh
cd /w/lab/new/neon; sed -n 428,500p reports.md; sed -n 1148,1185p reports.md
```

<details><summary>Result</summary>

```text
## Report 1059 at 06:10:53 UTC

Glitch & Sequence-Break Hunt COMPLETE — we found and **LIVE-VERIFIED (100% legitimate controller inputs, zero RAM edits, zero passwords)** a **game-breaking sequence break that skips ALL 4 family wings, ALL 4 family bosses, AND the Snowman**, plus **permanent zero-lag God-Mode Star Shield**, **Free Sword**, and a **~1,750-frame `0C:0A` Gondola Skip**!

Full report: `/tmp/work/glitches/glitch_report.md`
All scripts/disassemblies saved strictly under `/tmp/work/glitches/` (`/w/project` untouched).

---

### 1. HEADLINE SEQUENCE BREAK: `05:08 -> 05:07` Ice Speed Overflow -> Arbitrary Even-WRAM Decrement (`0x07D7FA` + `0x07DA7C`) [LIVE-VERIFIED]
Bypasses **Pugsley, Granny, Wednesday, Fester, AND the Snowman** in **58 frames**!

**Mechanism (3 interacting 68000 bugs):**
1. **Stale `$FFC6C6` (On-Ice flag)** is NEVER cleared on room load (`0x07B94A`) or death (`0x07B700`); only cleared on touching a non-`0x4D` floor (`0x07F96A`). Entering `05:07 (THE SKI SLOPES)` via `05:08 (THE COLD CASH)` bottom warp `(11..13, 46)` (slot 6) spawns Gomez in midair at `(3432, 16)` with `$FFC6C6 == 1`, directly above the room's sole non-ice solid tile: `(215, 8)` (`0x10` Thing Hint …
2. **Skid Table Index Overlap (`0x07D808` + `0x07DA7C`)**: Reaching `VX = -2` in midair with `ice=1` sets skid counter `$FFC5DC = (2+1)*32 - 2 = 94`. Landing on `(215, 8)` clears `ice = 0` while `$FFC5DC >= 48`. Coasting with `ice = 0` indexes the 48-byte normal deceleration table `0x07D836[$FFC5DC]`; entries `32..47` contain **`0x04`**, setting **`VX = -4`**.
3. **Equality-Only Speed Cap + OOB Even-WRAM Decrement (`0x07D7B8..0x07D7C6` / `0x07D7F4..0x07D802`)**: Speed cap checks `cmp.w $FFA5DA, d0; beq.b` (equality only!). Since `-4 != -2` and `-4 != -3` (Training Shoes), holding Left accelerates `VX: -4 -> -5 -> -6`. Landing back on ice at `VX = -6` sets `$FFC5DC = (6+1)*32 - 2 = 222`, past the 192-byte ice table `0x07D866..0x07D925`, reading raw 68000…
   - Tapping **Left** when `|VX| = b` executes **`subq.b #$1, ($FFC5DE + 2*b)`** (`0x00 -> 0xFF` on ANY even WRAM address in `$FFC5DE..$FFC7DC`!) and reloads `$FFC5DC = (b+1)*32 - 2` (up to `8190` when `b = 0xFF`).
   - Tapping **Right** while moving left (`0x07DA68`) decrements `$FFC5DC` by 2/frame.

**Valuable Flippable Even WRAM Targets (`0x0000 -> 0xFF00`):**
- `|VX| = 0x0E` (`$FFC5FA`): **Snowman / Area 5 Cleared** (despawns Snowman & opens `05:09` `0x5E` barrier immediately -> instant exit `05:07 -> 05:09 -> 05:0C -> 05:01 -> 05:00 -> 00:00 -> 06:06`!)
- `|VX| = 0x10` (`$FFC5FE`): **Pugsley Rescued** (skips Area 7 + Wacky Scientist)
- `|VX| = 0x12` (`$FFC602`): **Granny Rescued** (skips Area 9 + Fire Dragon)
- `|VX| = 0x14` (`$FFC606`): **Wednesday Rescued** (skips Area 8/B + Ghastly Goblin)
- `|VX| = 0x16` (`$FFC60A`): **Fester Rescued** (skips Area 6/A/D + The Witch)
- `|VX| = 0x63` (`$FFC6A4`): **PERMANENT ZERO-LAG GOD-MODE STAR SHIELD** (`0xFF00` with `$FFC6BA == 0` — lasts ~18 min+, zero star-sprite lag, survives room transitions, kills enemies on contact, gives **zero-damage spike-bounces** without stripping Shoes/Sword!)
- `|VX| = 0x70` (`$FFC6BE`): **FREE SWORD** (works identically to `0x0001`; shreds The Nasty Judge in ~14 frames!)
- **CRITICAL WARNING — DO NOT FLIP `|VX| = 0x17` (`$FFC60C`, Judge Defeated)**: Verified live that if `$FFC60C != 0` when entering `0E:02`, Entity `0x93` despawns itself before spawning the Ending watcher, softlocking `0E:02`!
- *(Why no direct `$FFC6F6 = 5`
… 72 more lines
```

</details>

**17:03 Runs Bash**

```sh
cd /tmp/src/bizhawk; git ls-tree 2.2.1:waterbox --name-only | head -50; git ls-tree -r 2.2.1 --name-only | grep -i "libsnes\|snes" | head -100; cat .git/info/sparse-checkout 2>/dev/null
```

<details><summary>Result (failed)</summary>

```text
Exit code 1
emulibc
gpgx
libco
libsnes
ngp
o2em
pcfx
picodrive
readme.txt
sameboy
snes9x
ss
thunk
uzem
vb
Assets/Gameboy/Palettes/bsnes v087.pal
Assets/Lua/SNES/Congo's Caper.lua
Assets/Lua/SNES/Contra 3.lua
Assets/Lua/SNES/Donkey Kong Country 3.lua
Assets/Lua/SNES/Megaman X.lua
Assets/Lua/SNES/Megaman X2.lua
Assets/Lua/SNES/Megaman X3.lua
Assets/Lua/SNES/Rockman and Forte.lua
Assets/Lua/SNES/Super Castlevania 4.lua
Assets/Lua/SNES/Super Castlevania IV.lua
Assets/Lua/SNES/Super Ghouls N Ghost.lua
Assets/Lua/SNES/Super Mario World.lua
Assets/Lua/SNES/Super Metroid.lua
Assets/Lua/SNES/Y's III.lua
Assets/gamedb/gamedb_snes.txt
BizHawk.Client.Common/lua/EmuLuaLibrary.SNES.cs
BizHawk.Client.EmuHawk/config/ControllerImages/SNES_Controller.png
BizHawk.Client.EmuHawk/config/SNES/SNESControllerConfig.Designer.cs
BizHawk.Client.EmuHawk/config/SNES/SNESControllerConfig.cs
BizHawk.Client.EmuHawk/config/SNES/SNESControllerConfig.resx
BizHawk.Client.EmuHawk/config/SNES/SNESOptions.Designer.cs
BizHawk.Client.EmuHawk/config/SNES/SNESOptions.cs
BizHawk.Client.EmuHawk/config/SNES/SNESOptions.resx
BizHawk.Client.EmuHawk/images/ControllerImages/SNES_Controller.png
… 76 more lines
```

</details>

**17:04 Opus thinks**

> Neon's find would land in the SNES zero page, where the counters sit at $04, $06 and $08. I'm handling the movie sync next, then the judge.

**17:04 Runs Bash**

```sh
cd /tmp/src/bizhawk; ls waterbox waterbox/libsnes waterbox/libsnes/bsnes waterbox/libsnes/bsnes/target-libsnes 2>/dev/null; cat waterbox/libsnes/Makefile; cat waterbox/libsnes/0.87 | head -5; ls BizHawk.Emulation.Cores/Consoles/Nintendo/SNES; ls waterbox/emulibc waterbox/libco 2>/dev/null
```

<details><summary>Result (failed)</summary>

```text
Exit code 2
waterbox:
emulibc
libsnes

waterbox/libsnes:
0.87
Makefile
bsnes

waterbox/libsnes/bsnes:
base
gameboy
nall
CC = x86_64-nt64-midipix-g++

	# -Werror=pointer-to-int-cast -Werror=int-to-pointer-cast
	#-std=c99 -fomit-frame-pointer -fvisibility=hidden
	#-DPROFILE_PERFORMANCE
	#-fno-exceptions -fno-rtti 
CCFLAGS:= -DHOOKS -DBIZHAWK -DPROFILE_COMPATIBILITY -DGAMEBOY \
	-D_GNU_SOURCE \
	-Werror=pointer-to-int-cast -Werror=int-to-pointer-cast \
	-I../emulibc -I../libco -I./bsnes \
	-Wall -Werror=implicit-function-declaration \
	-Wno-parentheses -Wno-sign-compare \
	-Wno-unused-variable -Wno-unused-function \
	-fvisibility=hidden \
	-fno-threadsafe-statics \
	-std=c++0x \
	-O3 -flto

TARGET = libsnes.wbx

LDFLAGS = -Wl,--dynamicbase,--export-all-symbols

ROOT_DIR:=$(shell dirname $(realpath $(lastword $(MAKEFILE_LIST))))

SRCS_PERF:= \
	$(ROOT_DIR)/bsnes/snes/alt/cpu/cpu.cpp \
… 101 more lines
```

</details>

**17:04 Runs Bash**

```sh
cd /tmp/src/bizhawk; cat BizHawk.Emulation.Cores/Consoles/Nintendo/SNES/LibsnesCore.IEmulator.cs; sed -n 1,420p BizHawk.Emulation.Cores/Consoles/Nintendo/SNES/LibsnesCore.cs
```

<details><summary>Result</summary>

```text
﻿using System.IO;

using BizHawk.Emulation.Common;

namespace BizHawk.Emulation.Cores.Nintendo.SNES
{
	public partial class LibsnesCore : IEmulator
	{
		public IEmulatorServiceProvider ServiceProvider { get; }

		public ControllerDefinition ControllerDefinition => _controllerDeck.Definition;

		public void FrameAdvance(IController controller, bool render, bool rendersound)
		{
			_controller = controller;

			/* if the input poll callback is called, it will set this to false
			 * this has to be done before we save the per-frame state in deterministic
			 * mode, because in there, the core actually advances, and might advance
			 * through the point in time where IsLagFrame gets set to false.  makes sense?
			 */

			IsLagFrame = true;

			if (_tracer.Enabled)
			{
				//Api.QUERY_set_trace_callback(1<<(int)LibsnesApi.eTRACE.SMP, _tracecb); //TEST -- it works but theres no way to control it from the frontend now

				if(IsSGB)
					Api.QUERY_set_trace_callback(1<<(int)LibsnesApi.eTRACE.GB, _tracecb);
				else
					Api.QUERY_set_trace_callback(1<<(int)LibsnesApi.eTRACE.CPU, _tracecb);
			}
			else
			{
				Api.QUERY_set_trace_callback(0,null);
			}

			// speedup when sound rendering is not needed
			Api.QUERY_set_audio_sample(rendersound ? _soundcb : null);
… 497 more lines
```

</details>

**17:04 Opus**

The checkout was cut off halfway. Finishing it, then reading the C API of the core.

**17:04 Runs Bash**

```sh
cd /tmp/src/bizhawk; rm -f .git/index.lock; timeout 110 git checkout -q 2.2.1 -- waterbox/libsnes waterbox/emulibc waterbox/libco BizHawk.Emulation.Cores/Consoles/Nintendo/SNES 2>&1 | tail -3; ls waterbox/libsnes/bsnes waterbox/libsnes/bsnes/target-libsnes waterbox/libsnes/bsnes/snes waterbox/libsnes/bsnes/snes/alt waterbox/libco; wc -l waterbox/libsnes/bsnes/target-libsnes/*
```

**17:04 Runs Bash**

```sh
cd /tmp/src/bizhawk; sed -n 420,620p BizHawk.Emulation.Cores/Consoles/Nintendo/SNES/LibsnesCore.cs; cat BizHawk.Emulation.Cores/Consoles/Nintendo/SNES/LibsnesControllerDeck.cs | head -230
```

**17:04 Runs Bash**

```sh
cd /tmp/src/bizhawk/waterbox/libsnes/bsnes; cat target-libsnes/libsnes.cpp; cat snes/interface/interface.hpp snes/scheduler/scheduler.* 2>/dev/null
```

<details><summary>Result (failed)</summary>

```text
Exit code 1
ls: cannot access 'waterbox/libsnes/bsnes/target-libsnes': No such file or directory
waterbox/libco:
Makefile
amd64.c
coswap.s
doc
libco.h
libco.so

waterbox/libsnes/bsnes:
base
gameboy
nall
snes

waterbox/libsnes/bsnes/snes:
alt
cartridge
chip
config
controller
cpu
dsp
interface
memory
ppu

waterbox/libsnes/bsnes/snes/alt:
cpu
dsp
ppu-compatibility
ppu-performance
smp
wc: 'waterbox/libsnes/bsnes/target-libsnes/*': No such file or directory
```

</details>

<details><summary>Result</summary>

```text
		private short snes_input_state(int port, int device, int index, int id)
		{
			return _controllerDeck.CoreInputState(_controller, port, device, index, id);
		}

		private void snes_input_poll()
		{
			// this doesn't actually correspond to anything in the underlying bsnes;
			// it gets called once per frame with video_refresh() and has nothing to do with anything
		}

		private void snes_input_notify(int index)
		{
			// gets called with the following numbers:
			// 4xxx : lag frame related
			// 0: signifies latch bit going to 0.  should be reported as oninputpoll
			// 1: signifies latch bit going to 1.  should be reported as oninputpoll
			if (index >= 0x4000)
			{
				IsLagFrame = false;
			}
		}

		private void snes_video_refresh(int* data, int width, int height)
		{
			bool doubleSize = _settings.AlwaysDoubleSize;
			bool lineDouble = doubleSize, dotDouble = doubleSize;

			_videoWidth = width;
			_videoHeight = height;

			int yskip = 1, xskip = 1;

			// if we are in high-res mode, we get double width. so, lets double the height here to keep it square.
			if (width == 512)
			{
				_videoHeight *= 2;
				yskip = 2;

				lineDouble = true;
… 360 more lines
```

</details>

<details><summary>Result (failed)</summary>

```text
Exit code 1
cat: target-libsnes/libsnes.cpp: No such file or directory

#define TRACE_CPU 0
#define TRACE_SMP 1
#define TRACE_GB 2

#define TRACE_MASK_NONE (0)
#define TRACE_CPU_MASK (1<<TRACE_CPU)
#define TRACE_SMP_MASK (1<<TRACE_SMP)
#define TRACE_GB_MASK (1<<TRACE_GB)

struct Interface {
	Interface();
  virtual void videoRefresh(const uint32_t *data, bool hires, bool interlace, bool overscan);
  virtual void audioSample(int16_t lsample, int16_t rsample);
  virtual int16_t inputPoll(bool port, Input::Device device, unsigned index, unsigned id);
  
  virtual void inputNotify(int index);
  
  virtual string path(Cartridge::Slot slot, const string &hint) = 0;
  virtual void message(const string &text);
  virtual time_t currentTime();
  virtual time_t randomSeed();

  //zero 27-sep-2012
  virtual void scanlineStart(int line) = 0;

  //zero 17-oct-2012
  virtual int getBackdropColor();
  
  uint32_t wanttrace;
  virtual void cpuTrace(uint32_t which, const char *msg);

	//zero 23-dec-2012
	virtual void* allocSharedMemory(const char* memtype, size_t amt, int initialByte = -1) = 0;
	virtual void freeSharedMemory(void* ptr) = 0;
};

Interface *interface();
```

</details>

**17:06 Opus**

The blobs come in slowly because the clone is partial. Fetching them in the background, and starting on the game's program meanwhile.

**17:06 Runs Bash**

```sh
cd /tmp/src/bizhawk; (nohup timeout 600 git checkout 2.2.1 -- waterbox/libsnes waterbox/emulibc waterbox/libco > /tmp/co.log 2>&1 &); (cd /tmp/src && mkdir -p bh2 && nohup timeout 900 curl -sL -o bh2/bh.tar.gz https://codeload.github.com/TASEmulators/BizHawk/tar.gz/refs/tags/2.2.1 > /tmp/curl.log 2>&1 &); sleep 25; cat /tmp/co.log; ls waterbox/libsnes/bsnes; ls -la /tmp/src/bh2
```

**17:06 Runs Bash**

```sh
cat /w/project/harness/tas.c | head -60; cat /w/project/harness/beam.py | head -130; ls ~/.cache/uv 2>/dev/null | head; ls /tmp/venv 2>&1 | head -2
```

<details><summary>Result</summary>

```text
base
gameboy
nall
snes
target-libsnes
total 46848
drwxr-xr-x 2 user user     4096 Dec 26 10:06 .
drwxr-xr-x 8 user user     4096 Dec 26 10:06 ..
-rw-r--r-- 1 user user 47961072 Dec 26 10:06 bh.tar.gz
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
/* Frontend for searching: Genesis Plus GX driven in-process, with a fast path that draws nothing and
 * mixes nothing, and raw memory snapshots instead of serialised states. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <stdarg.h>
#include <stdbool.h>
#include "shared.h"
#include "libretro.h"

#define RETRO_DEVICE_MDPAD_3B RETRO_DEVICE_SUBCLASS(RETRO_DEVICE_JOYPAD, 0)
int tas_fast = 1;
extern void sound_update_fast(unsigned int cycles);
extern void osd_input_update(void);

static uint16_t pad;                /* retro joypad mask */
static uint16_t lut[256];
static const void *vid; static unsigned vw, vh; static size_t vp;
static int16_t abuf[8192]; static int an;

static void logcb(enum retro_log_level l, const char *f, ...) { (void)l; (void)f; }
static bool env(unsigned cmd, void *data) {
  switch (cmd) {
    case RETRO_ENVIRONMENT_GET_LOG_INTERFACE: ((struct retro_log_callback*)data)->log = logcb; return true;
    case RETRO_ENVIRONMENT_SET_PIXEL_FORMAT: return *(const enum retro_pixel_format*)data == RETRO_PIXEL_FORMAT_RGB565;
    case RETRO_ENVIRONMENT_GET_SYSTEM_DIRECTORY:
    case RETRO_ENVIRONMENT_GET_SAVE_DIRECTORY: *(const char**)data = "/tmp"; return true;
    case RETRO_ENVIRONMENT_GET_INPUT_BITMASKS: return true;
    case RETRO_ENVIRONMENT_GET_VARIABLE_UPDATE: *(bool*)data = false; return true;
  }
  return false;
}
static void video(const void *d, unsigned w, unsigned h, size_t p) { if (d) { vid = d; vw = w; vh = h; vp = p; } }
static void as(int16_t l, int16_t r) { (void)l; (void)r; }
static size_t ab(const int16_t *d, size_t n) { an = n > 4096 ? 4096 : (int)n; memcpy(abuf, d, an * 4); return n; }
static void ip(void) {}
static int16_t is(unsigned port, unsigned dev, unsigned idx, unsigned id) {
  if (port || (dev & 0xff) != RETRO_DEVICE_JOYPAD) return 0;
  if (id == RETRO_DEVICE_ID_JOYPAD_MASK) return pad;
… 151 more lines
```

</details>

**17:06 Runs Bash**

```sh
cat /tmp/co.log; pgrep -af "git|curl" | head; cd /tmp/src/bizhawk/waterbox/libsnes/bsnes; ls target-libsnes snes; wc -l target-libsnes/*; ls -la /tmp/src/bh2
```

<details><summary>Result</summary>

```text
snes:
alt
cartridge
chip
config
controller
cpu
dsp
interface
memory
ppu
profile-accuracy.hpp
profile-compatibility.hpp
profile-performance.hpp
random
scheduler
smp
snes.hpp
system

target-libsnes:
libsnes.cpp
libsnes.hpp
libsnes_pwrap.cpp
  690 target-libsnes/libsnes.cpp
  262 target-libsnes/libsnes.hpp
  670 target-libsnes/libsnes_pwrap.cpp
 1622 total
total 46848
drwxr-xr-x 2 user user     4096 Dec 26 10:06 .
drwxr-xr-x 8 user user     4096 Dec 26 10:06 ..
-rw-r--r-- 1 user user 47961072 Dec 26 10:06 bh.tar.gz
Shell cwd was reset to /w/project
```

</details>

**17:06 Runs Bash**

```sh
cd /tmp/src/bizhawk/waterbox/libsnes/bsnes; cat target-libsnes/libsnes.cpp; cat snes/system/system.cpp snes/scheduler/scheduler.cpp
```

<details><summary>Result</summary>

```text
<persisted-output>
Output too large (30.5KB). Full output saved to: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tool-results/bay0vb47q.txt

Preview (first 2KB):
#include "libsnes.hpp"
#include <snes/snes.hpp>

#include <nall/snes/cartridge.hpp>
#include <nall/gameboy/cartridge.hpp>

#include <queue>

using namespace nall;

struct Interface : public SNES::Interface {
	typedef SNES::Interface BaseType;

  snes_video_refresh_t pvideo_refresh;
  snes_audio_sample_t paudio_sample;
  snes_input_poll_t pinput_poll;
  snes_input_state_t pinput_state;
  snes_input_notify_t pinput_notify;
  snes_path_request_t ppath_request;
	snes_allocSharedMemory_t pallocSharedMemory;
	snes_freeSharedMemory_t pfreeSharedMemory;
  snes_trace_t ptrace;
  string basename;
  uint32_t *buffer;
  uint32_t *palette;

  SnesCartridge cart;

	//zero 11-sep-2012
	time_t randomSeed() { return 0; }

	//zero 26-sep-2012
	std::queue<nall::string> messages;

	//zero 17-oct-2012
	int backdropColor;
… 45 more lines
```

</details>

**17:06 Runs Bash**

```sh
cd /tmp/src/bizhawk/waterbox/libsnes/bsnes; cat target-libsnes/libsnes_pwrap.cpp | head -700; cat ../../emulibc/emulibc.h ../../emulibc/emulibc.c ../../libco/libco.h
```

<details><summary>Result</summary>

```text
//types of messages:
//cmd: frontend->core: "command to core" a command from the frontend which causes emulation to proceed. when sending a command, the frontend should wait for an eMessage_BRK_Complete before proceeding, although a debugger might proceed after any BRK
//query: frontend->core: "query to core" a query from the frontend which can (and should) be satisfied immediately by the core but which does not result in emulation processes (notably, nothing resembling a CMD and nothing which can trigger a BRK)
//sig: core->frontend: "core signal" a synchronous operation called from the emulation process which the frontend should handle immediately without issuing any calls into the core
//brk: core->frontend: "core break" the emulation process has suspended. the frontend is free to do whatever it wishes.

#define LIBSNES_IMPORT
#include "snes/snes.hpp"
#include "libsnes.hpp"
#include <emulibc.h>

#include <libco.h>

#include <string.h>
#include <stdio.h>
#include <stdlib.h>

#include <string>
#include <vector>

extern SNES::Interface *iface;

typedef uint8 u8;
typedef uint16 u16;
typedef uint64 u64;
typedef uint32 u32;

typedef int32 s32;

typedef void(*Action)();

enum eMessage : int32
{
	eMessage_NotSet,

	eMessage_Resume,

	eMessage_QUERY_FIRST,
	eMessage_QUERY_get_memory_size,
	eMessage_QUERY_peek,
… 712 more lines
```

</details>

**17:06 Runs Bash**

```sh
cd /tmp/src/bizhawk/waterbox/libsnes/bsnes; sed -n 95,420p target-libsnes/libsnes.cpp
```

<details><summary>Result</summary>

```text
			return path;
		}
    return { basename, hint };
  }


	//zero 23-dec-2012
	void* allocSharedMemory(const char* memtype, size_t amt, int initialByte = -1)
	{
		void* ret;
		//if pallocSharedMemory isnt set up yet, we're going to have serious problems
		ret = pallocSharedMemory(memtype,amt);
		if(initialByte != -1)
		{
			for(unsigned i = 0; i < amt; i++) ((uint8*)ret)[i] = (uint8)initialByte;
		}
		return ret;
	}
	void freeSharedMemory(void* ptr)
	{
		if(!pfreeSharedMemory) return; //?? 
		pfreeSharedMemory(ptr);
	}

  Interface() : 
			pvideo_refresh(0), 
			paudio_sample(0), 
			pinput_poll(0), 
			pinput_state(0), 
			pinput_notify(0), 
			ppath_request(0),
			pScanlineStart(0),
			pallocSharedMemory(0),
			pfreeSharedMemory(0),
			backdropColor(-1),
			ptrace(0),
			cart(nullptr, 0)
	{
    buffer = (uint32_t*)alloc_invisible(512 * 480 * sizeof(uint32_t));
    palette = (uint32_t*)alloc_invisible(16 * 32768 * sizeof(uint32_t));
… 287 more lines
```

</details>

**17:06 Runs Bash**

```sh
cd /tmp/src/bizhawk/waterbox/libsnes/bsnes; cat snes/system/system.cpp snes/scheduler/scheduler.cpp snes/scheduler/scheduler.hpp snes/config/config.cpp snes/random/random.hpp; sed -n 1,140p snes/snes.hpp; ls ../../; grep -rn "random" snes/alt snes/cpu snes/smp snes/memory --include=*.cpp | head -20
```

<details><summary>Result</summary>

```text
#include <snes/snes.hpp>

#define SYSTEM_CPP
namespace SNES {

System system;

#include <snes/config/config.cpp>
#include <snes/scheduler/scheduler.cpp>
#include <snes/random/random.cpp>

#include "video.cpp"
#include "audio.cpp"
#include "input.cpp"

void System::run() {
  scheduler.sync = Scheduler::SynchronizeMode::None;

  scheduler.enter();
  if(scheduler.exit_reason() == Scheduler::ExitReason::FrameEvent) {
    video.update();
  }
}

void System::runtosave() {
  if(CPU::Threaded == true) {
    scheduler.sync = Scheduler::SynchronizeMode::CPU;
    runthreadtosave();
  }

  if(SMP::Threaded == true) {
    scheduler.thread = smp.thread;
    runthreadtosave();
  }

  if(PPU::Threaded == true) {
    scheduler.thread = ppu.thread;
    runthreadtosave();
  }

… 381 more lines
```

</details>

**17:06 Opus thinks**

> The frame ends at scanline 225, memory gets a fixed pseudo-random seed, and lag counts whenever the pad goes unread. I'm building a headless frontend that drives the core the way BizHawk's wrapper does.

**17:06 Runs Bash**

```sh
mkdir -p /tmp/s/j && cd /tmp/s/j && cp -r /tmp/src/bizhawk/waterbox/libsnes/bsnes . && cp /tmp/src/bizhawk/waterbox/emulibc/emulibc.h . && find /tmp/src/bsnes-mercury -name "amd64.c" -o -name "libco.[hc]" | head; cp /tmp/src/bsnes-mercury/libco/{amd64.c,libco.h} . 2>/dev/null; ls; head -40 amd64.c; du -sh bsnes; cat bsnes/snes/controller/gamepad/gamepad.cpp; grep -n "notify\|inputNotify" -r bsnes/…
```

<details><summary>Result</summary>

```text
/tmp/src/bsnes-mercury/libco/libco.h
/tmp/src/bsnes-mercury/libco/libco.c
/tmp/src/bsnes-mercury/libco/amd64.c
amd64.c
bsnes
emulibc.h
libco.h
/*
  libco.amd64 (2009-10-12)
  author: byuu
  license: public domain
*/

#define LIBCO_C
#include <libco.h>
#include <assert.h>
#include <stdlib.h>

#if defined(__GNUC__) && !defined(_WIN32) && !defined(__cplusplus)
#define CO_USE_INLINE_ASM
#endif

#ifdef __cplusplus
extern "C" {
#endif

static thread_local long long co_active_buffer[64];
static thread_local cothread_t co_active_handle = 0;
#ifndef CO_USE_INLINE_ASM
static void (*co_swap)(cothread_t, cothread_t) = 0;
#endif

#ifdef _WIN32
/* ABI: Win64 */
  /* On windows handle is allocated by malloc and there it's guaranteed to
     have at least 16-byte alignment. Hence we don't need to align
     it in order to use movaps.  */
static unsigned char co_swap_function[] = {
    0x48, 0x89, 0x22,              /* mov [rdx],rsp          */
    0x48, 0x8b, 0x21,              /* mov rsp,[rcx]          */
… 50 more lines
```

</details>

**17:07 Runs Bash**

```sh
cd /tmp/s/j && cat > judge.cpp <<'E'
// Headless frontend for the libsnes (bsnes v087) of BizHawk 2.2.1, driven the way LibsnesCore.cs drives it:
// one movie line = one CMD_run = up to the next scanline 225 (240 with overscan); a frame is a lag frame if no joypad register was read in it.
#include "snes/snes.hpp"
#include "target-libsnes/libsnes.hpp"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define API extern "C" __attribute__((visibility("default")))
extern "C" { void *alloc_sealed(size_t n) { return calloc(1, n + 64); } void *alloc_invisible(size_t n) { return calloc(1, n + 64); } void *alloc_plain(size_t n) { return calloc(1, n + 64); } void _debug_puts(const char *) {} }

// buttons in the order of the movie's log: U D L R Select Start Y B X A L R
static const int order[12] = {7, 6, 4, 5, 0, 1, 2, 3, 9, 8, 10, 11};   // shift register position (B Y Sel Sta U D L R A X L R) -> movie column
static uint32_t pad; static bool lag; static int lags; static uint32_t shot[512 * 480]; static int sw, sh; static int polls;
static int16_t input_state(unsigned port, unsigned, unsigned, unsigned id) { if (port || id >= 12) return 0; polls++; return pad >> order[id] & 1; }
static void input_notify(int index) { if (index >= 0x4000) lag = false; }
static void input_poll() {}
static bool want;
static void video(const uint32_t *d, unsigned w, unsigned h) { sw = w; sh = h; if (want) for (unsigned y = 0; y < h; y++) memcpy(shot + y * w, d + y * 1024, w * 4); }
static int16_t snd[1 << 16]; static int sndn; static bool wantsnd;
static void audio(uint16_t l, uint16_t r) { if (wantsnd && sndn < (1 << 15)) { snd[sndn * 2] = l; snd[sndn * 2 + 1] = r; sndn++; } }
static const char *path_request(int, const char *) { return ""; }
static void *sharedAlloc(const char *, size_t n) { return calloc(1, n + 64); }
static void sharedFree(void *p) { free(p); }
void pwrap_init() {
  snes_set_video_refresh(video); snes_set_audio_sample(audio); snes_set_input_poll(input_poll); snes_set_input_state(input_state);
  snes_set_input_notify(input_notify); snes_set_path_request(path_request); snes_set_allocSharedMemory(sharedAlloc); snes_set_freeSharedMemory(sharedFree);
}
API int j_init(const char *rom) {
  FILE *f = fopen(rom, "rb"); if (!f) return 0; static uint8_t buf[8 << 20]; size_t n = fread(buf, 1, sizeof buf, f); fclose(f);
  const uint8_t *p = buf; if ((n & 0x7fff) == 512) { p += 512; n -= 512; }
  snes_init();
  SNES::input.connect(SNES::Controller::Port1, SNES::Input::Device::Joypad); SNES::input.connect(SNES::Controller::Port2, SNES::Input::Device::Joypad);
  SNES::config.controller_port1 = SNES::Input::Device::Joypad; SNES::config.controller_port2 = SNES::Input::Device::Joypad;
  static uint32_t lut[16 * 32768];
  for (int l = 0; l < 16; l++) for (int c = 0; c < 32768; c++) { int r = c & 31, g = c >> 5 & 31, b = c >> 10 & 31; double k = l / 15.0; lut[l << 15 | c] = (uint32_t)(r * k * 255 / 31 + .5) << 16 | (uint32_t)(g * k * 255 / 31 + .5) << 8 | (uint32_t)(b * k * 255 / 31 + .5); }
  snes_set_color_lut(lut);
  if (!snes_load_cartridge_normal(nullptr, p, n)) return 0;
  snes_power(); pad = 0; lags = 0; return 1;
}
API void j_frame(uint32_t buttons) {
  pad = buttons; lag = true; sndn = 0;
  for (;;) {
    SNES::scheduler.sync = SNES::Scheduler::SynchronizeMode::None; SNES::scheduler.clearExitReason(); SNES::scheduler.enter();
    if (SNES::scheduler.exit_reason() == SNES::Scheduler::ExitReason::FrameEvent) { SNES::video.update(); break; }
    if (SNES::scheduler.exit_reason() == SNES::Scheduler::ExitReason::DebuggerEvent) break;
  }
  lags += lag;
}
API void j_power() { snes_power(); lags = 0; }
API int j_lag() { return lag; }
API int j_lags() { return lags; }
API uint8_t *j_wram() { return SNES::cpu.wram; }
API uint8_t *j_vram() { return snes_get_memory_data(SNES_MEMORY_VRAM); }
API uint8_t *j_apuram() { return snes_get_memory_data(SNES_MEMORY_APURAM); }
API uint32_t j_pc() { return (uint32_t)SNES::cpu.regs.pc; }
API uint32_t j_reg(int i) { auto &r = SNES::cpu.regs; switch (i) { case 0: return r.a.w; case 1: return r.x.w; case 2: return r.y.w; case 3: return r.s.w; case 4: return r.d.w; case 5: return r.db; case 6: return (uint32_t)(uint8_t)r.p; } return SNES::cpu.vcounter(); }
API void j_want(int v, int a) { want = v; wantsnd = a; }
API uint32_t *j_shot(int *w, int *h) { *w = sw; *h = sh; return shot; }
… 20 more lines
```

<details><summary>Result</summary>

```text
In file included from bsnes/snes/snes.hpp:14,
                 from bsnes/snes/alt/dsp/dsp.cpp:1:
./libco.h:26:10: fatal error: retro_common_api.h: No such file or directory
   26 | #include <retro_common_api.h>
      |          ^~~~~~~~~~~~~~~~~~~~
compilation terminated.
In file included from bsnes/gameboy/gameboy.hpp:13,
                 from bsnes/gameboy/interface/interface.cpp:1:
./libco.h:26:10: fatal error: retro_common_api.h: No such file or directory
   26 | #include <retro_common_api.h>
      |          ^~~~~~~~~~~~~~~~~~~~
In file included from bsnes/gameboy/gameboy.hpp:13,
                 from bsnes/gameboy/cpu/cpu.cpp:1:
./libco.h:26:10: fatal error: retro_common_api.h: No such file or directory
   26 | #include <retro_common_api.h>
      |          ^~~~~~~~~~~~~~~~~~~~
compilation terminated.
compilation terminated.
FAILED bsnes/snes/alt/dsp/dsp
FAILED bsnes/gameboy/interface/interface
FAILED bsnes/gameboy/cpu/cpu
In file included from bsnes/gameboy/gameboy.hpp:13,
                 from bsnes/gameboy/apu/apu.cpp:1:
./libco.h:26:10: fatal error: retro_common_api.h: No such file or directory
   26 | #include <retro_common_api.h>
      |          ^~~~~~~~~~~~~~~~~~~~
compilation terminated.
In file included from bsnes/gameboy/gameboy.hpp:13,
                 from bsnes/gameboy/lcd/lcd.cpp:1:
./libco.h:26:10: fatal error: retro_common_api.h: No such file or directory
   26 | #include <retro_common_api.h>
      |          ^~~~~~~~~~~~~~~~~~~~
compilation terminated.
FAILED bsnes/gameboy/apu/apu
FAILED bsnes/gameboy/lcd/lcd
In file included from bsnes/gameboy/gameboy.hpp:13,
                 from bsnes/gameboy/cartridge/cartridge.cpp:1:
./libco.h:26:10: fatal error: retro_common_api.h: No such file or directory
   26 | #include <retro_common_api.h>
      |          ^~~~~~~~~~~~~~~~~~~~
… 5 more lines
```

</details>

**17:07 Opus**

I'll write a tiny coroutine switch of my own, with its stacks in one fixed block. That also makes whole-machine snapshots possible later.

**17:07 Runs Bash**

```sh
cd /tmp/s/j && cp /tmp/src/bizhawk/waterbox/libco/libco.h libco.h && rm amd64.c && cat > co.c <<'E'
/* libco's four functions for x86-64 System V. All stacks live in one block (co_arena), so that a snapshot can copy them. */
#include "libco.h"
#include <stdint.h>
#include <string.h>
#define N 16
#define SZ (256 * 1024)
unsigned char co_arena[N * SZ] __attribute__((aligned(4096)));
struct co { void *sp; void (*fn)(void); };
struct co co_tab[N + 1]; int co_used; struct co *co_cur = &co_tab[N];
__attribute__((naked, noinline)) static void swap(void **from, void *to) {
  __asm__("pushq %rbp\n pushq %rbx\n pushq %r12\n pushq %r13\n pushq %r14\n pushq %r15\n movq %rsp,(%rdi)\n movq %rsi,%rsp\n popq %r15\n popq %r14\n popq %r13\n popq %r12\n popq %rbx\n popq %rbp\n ret");
}
static void entry(void) { co_cur->fn(); __builtin_trap(); }
cothread_t co_active(void) { return co_cur; }
cothread_t co_create(unsigned size, void (*fn)(void)) {
  int i; for (i = 0; i < N; i++) if (!co_tab[i].fn) break;
  if (i == N) return 0;
  uint64_t *sp = (uint64_t *)(co_arena + (i + 1) * SZ - 64);
  *--sp = 0; *--sp = (uint64_t)entry; for (int k = 0; k < 6; k++) *--sp = 0;
  co_tab[i].sp = sp; co_tab[i].fn = fn; return &co_tab[i];
}
void co_delete(cothread_t t) { if (t) ((struct co *)t)->fn = 0; }
void co_switch(cothread_t t) { struct co *f = co_cur; co_cur = (struct co *)t; swap(&f->sp, co_cur->sp); }
E
sed -i 's/amd64.c/co.c/' build.sh; time timeout 170 ./build.sh 2>&1 | grep -v "^$" | head -40
```

<details><summary>Result</summary>

```text
In file included from bsnes/nall/array.hpp:9,
                 from bsnes/base/base.hpp:9,
                 from bsnes/gameboy/gameboy.hpp:4,
                 from bsnes/gameboy/cartridge/cartridge.cpp:1:
bsnes/nall/bit.hpp:6:20: error: ‘uintmax_t’ does not name a type
    6 |   constexpr inline uintmax_t uclamp(const uintmax_t x) {
      |                    ^~~~~~~~~
bsnes/nall/bit.hpp:12:20: error: ‘uintmax_t’ does not name a type
   12 |   constexpr inline uintmax_t uclip(const uintmax_t x) {
      |                    ^~~~~~~~~
bsnes/nall/bit.hpp:20:20: error: ‘intmax_t’ does not name a type
   20 |   constexpr inline intmax_t sclamp(const intmax_t x) {
      |                    ^~~~~~~~
In file included from bsnes/nall/array.hpp:9,
                 from bsnes/base/base.hpp:9,
                 from bsnes/base/base.cpp:1:
bsnes/nall/bit.hpp:6:20: error: ‘uintmax_t’ does not name a type
    6 |   constexpr inline uintmax_t uclamp(const uintmax_t x) {
      |                    ^~~~~~~~~
bsnes/nall/bit.hpp:30:20: error: ‘intmax_t’ does not name a type
   30 |   constexpr inline intmax_t sclip(const intmax_t x) {
      |                    ^~~~~~~~
bsnes/nall/bit.hpp:12:20: error: ‘uintmax_t’ does not name a type
   12 |   constexpr inline uintmax_t uclip(const uintmax_t x) {
      |                    ^~~~~~~~~
bsnes/nall/bit.hpp:38:22: error: ‘uintmax_t’ does not name a type
   38 |     constexpr inline uintmax_t lowest(const uintmax_t x) {
      |                      ^~~~~~~~~
bsnes/nall/bit.hpp:20:20: error: ‘intmax_t’ does not name a type
   20 |   constexpr inline intmax_t sclamp(const intmax_t x) {
      |                    ^~~~~~~~
bsnes/nall/bit.hpp:43:22: error: ‘uintmax_t’ does not name a type
   43 |     constexpr inline uintmax_t clear_lowest(const uintmax_t x) {
      |                      ^~~~~~~~~
bsnes/nall/bit.hpp:30:20: error: ‘intmax_t’ does not name a type
   30 |   constexpr inline intmax_t sclip(const intmax_t x) {
      |                    ^~~~~~~~
bsnes/nall/bit.hpp:48:22: error: ‘uintmax_t’ does not name a type
   48 |     constexpr inline uintmax_t set_lowest(const uintmax_t x) {
      |                      ^~~~~~~~~
… 5 more lines
```

</details>

**17:07 Runs Bash**

```sh
cd /tmp/s/j && sed -i 's/-std=gnu++11/-std=gnu++11 -include stdint.h -include time.h -include string.h/' build.sh; time timeout 170 ./build.sh 2>&1 | grep -v "^$" | grep "error\|FAILED\|libjudge" | head -30
```

<details><summary>Result</summary>

```text
bsnes/nall/dsp/resample/nearest.hpp:24:22: error: ‘vector’ is not a member of ‘std’
bsnes/nall/dsp/core.hpp:10:14: error: expected primary-expression before ‘float’
bsnes/nall/dsp/resample/nearest.hpp:32:7: error: ‘channel’ was not declared in this scope
bsnes/nall/dsp/resample/nearest.hpp:35:15: error: ‘channel’ was not declared in this scope
bsnes/nall/dsp/resample/linear.hpp:24:22: error: ‘vector’ is not a member of ‘std’
bsnes/nall/dsp/core.hpp:10:14: error: expected primary-expression before ‘float’
bsnes/nall/dsp/resample/nearest.hpp:24:22: error: ‘vector’ is not a member of ‘std’
bsnes/nall/dsp/core.hpp:10:14: error: expected primary-expression before ‘float’
bsnes/nall/dsp/resample/linear.hpp:32:7: error: ‘channel’ was not declared in this scope
bsnes/nall/dsp/resample/linear.hpp:35:15: error: ‘channel’ was not declared in this scope
bsnes/nall/dsp/resample/cosine.hpp:24:22: error: ‘vector’ is not a member of ‘std’
bsnes/nall/dsp/core.hpp:10:14: error: expected primary-expression before ‘float’
bsnes/nall/dsp/resample/nearest.hpp:32:7: error: ‘channel’ was not declared in this scope
bsnes/nall/dsp/resample/cosine.hpp:34:7: error: ‘channel’ was not declared in this scope
bsnes/nall/dsp/resample/nearest.hpp:35:15: error: ‘channel’ was not declared in this scope
bsnes/nall/dsp/resample/linear.hpp:24:22: error: ‘vector’ is not a member of ‘std’
bsnes/nall/dsp/core.hpp:10:14: error: expected primary-expression before ‘float’
bsnes/nall/dsp/resample/cosine.hpp:37:15: error: ‘channel’ was not declared in this scope
bsnes/nall/dsp/resample/cubic.hpp:24:22: error: ‘vector’ is not a member of ‘std’
bsnes/nall/dsp/core.hpp:10:14: error: expected primary-expression before ‘float’
bsnes/nall/dsp/resample/linear.hpp:32:7: error: ‘channel’ was not declared in this scope
bsnes/nall/dsp/resample/cubic.hpp:39:7: error: ‘channel’ was not declared in this scope
bsnes/nall/dsp/resample/linear.hpp:35:15: error: ‘channel’ was not declared in this scope
bsnes/nall/dsp/resample/cubic.hpp:42:15: error: ‘channel’ was not declared in this scope
bsnes/nall/dsp/resample/hermite.hpp:24:22: error: ‘vector’ is not a member of ‘std’
bsnes/nall/dsp/resample/cosine.hpp:24:22: error: ‘vector’ is not a member of ‘std’
bsnes/nall/dsp/core.hpp:10:14: error: expected primary-expression before ‘float’
bsnes/nall/dsp/core.hpp:10:14: error: expected primary-expression before ‘float’
bsnes/nall/dsp/resample/hermite.hpp:51:7: error: ‘channel’ was not declared in this scope
bsnes/nall/dsp/resample/cosine.hpp:34:7: error: ‘channel’ was not declared in this scope

real	0m9.856s
user	0m58.881s
sys	0m6.327s
Shell cwd was reset to /w/project
```

</details>

**17:08 Runs Bash**

```sh
cd /tmp/s/j && printf '#include <stdint.h>\n#include <time.h>\n#include <string.h>\n#include <stdlib.h>\n#ifdef __cplusplus\n#include <vector>\n#include <string>\n#include <algorithm>\n#endif\n' > pre.h; sed -i 's/-include stdint.h -include time.h -include string.h/-include pre.h/' build.sh; timeout 170 ./build.sh 2>&1 | grep -v "^$" | grep "error\|FAILED\|libjudge" | head -30; cd /tmp/s && (ls ve…
```

<details><summary>Result</summary>

```text
-rwxr-xr-x 1 user user 1556464 Dec 26 10:08 /tmp/s/j/obj/libjudge.so
2.5.5
Shell cwd was reset to /w/project
```

</details>

**17:08 Opus**

It builds. Now their movie, inputs unchanged:

**17:08 Runs Bash**

```sh
mkdir -p /tmp/s/out && cd /tmp/s && cat > jd.py <<'E'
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
E
cat > play1.py <<'E'
from jd import *
import time,sys
m=load(sys.argv[1]); print(len(m)); init(); J.j_want(1,0); t=time.time(); W=wram(); x=[]
import PIL.Image as I
sheet=[]; N=int(sys.argv[2])
for i in range(len(m)+int(sys.argv[3])):
    J.j_frame(m[i] if i<len(m) else 0)
    if i%N==N-1: sheet.append((i+1,picture()))
print('fps',(i+1)/(time.time()-t),'lag',J.j_lags())
W_,H_=256,224; c=8; r=(len(sheet)+c-1)//c; im=I.new('RGB',(c*W_,r*H_))
for k,(f,a) in enumerate(sheet):
    if a.shape[1]!=256: a=a[:, ::2]
    im.paste(I.fromarray(a[:224]),(k%c*W_,k//c*H_))
im.save(sys.argv[4]); print([f for f,_ in sheet])
E
timeout 100 venv/bin/python play1.py /w/lab/new/any.bk2 260 2200 out/any.png
```

<details><summary>Result (failed)</summary>

```text
Exit code 134
10383
fps 430.8733736379327 lag 53
[1 line of game data left out]
/bin/bash: line 45:  7048 Aborted                    timeout 100 venv/bin/python play1.py /w/lab/new/any.bk2 260 2200 out/any.png
```

</details>

**17:09 Runs Read**

```text
{
 "file_path": "/tmp/s/out/any.png"
}
```

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**17:09 Opus**

**Their run syncs in my build at the first try, inputs unchanged, all the way to the kiss.** That's the judge. Saving it right away, then finding the exact frame the ending starts.

**17:09 Runs Bash**

```sh
mkdir -p /w/project/snes/{judge,runs,shots} && cd /w/project/snes/judge && (cd /tmp/s/j && tar cf - bsnes | xz -9 > /w/project/snes/judge/bsnes-bizhawk-2.2.1.tar.xz) ; cp /tmp/s/j/{judge.cpp,co.c,libco.h,emulibc.h,pre.h,build.sh} . ; ls -la; cd /tmp/s; cat > hdr.py <<'E'
r=open('/w/lab/new/addams-snes.sfc','rb').read(); h=r[0x7fc0:0x7fe0]; print(h, [hex(int.from_bytes(r[0x7fe4+i:0x7fe6+i],'little')) for i in range(0,28,2)])
E
python3 hdr.py
cat > /tmp/s/patchcov.py <<'E'
p='/tmp/s/j/judge.cpp'; s=open(p).read()
s=s.replace("static void on_exec(uint24 a) { cov[(uint32_t)a & 0xffffff] = 1; }","static void on_exec(uint24 a) { cov[(uint32_t)a & 0xffffff] |= 1 | ((uint8_t)SNES::cpu.regs.p & 0x30) | (SNES::cpu.regs.e ? 2 : 0); }")
open(p,'w').write(s)
E
python3 patchcov.py; cd j && timeout 60 ./build.sh 2>&1 | tail -1
```

<details><summary>Result</summary>

```text
total 276
drwxr-xr-x 2 user user   4096 Dec 26 10:09 .
drwxr-xr-x 5 user user   4096 Dec 26 10:09 ..
-rw-r--r-- 1 user user 241928 Dec 26 10:09 bsnes-bizhawk-2.2.1.tar.xz
-rwxr-xr-x 1 user user   1472 Dec 26 10:09 build.sh
-rw-r--r-- 1 user user   1295 Dec 26 10:09 co.c
-rw-r--r-- 1 user user   1538 Dec 26 10:09 emulibc.h
-rw-r--r-- 1 user user   5283 Dec 26 10:09 judge.cpp
-rw-r--r-- 1 user user    362 Dec 26 10:09 libco.h
-rw-r--r-- 1 user user    161 Dec 26 10:09 pre.h
[1 line of game data left out]
-rwxr-xr-x 1 user user 1560560 Dec 26 10:09 /tmp/s/j/obj/libjudge.so
Shell cwd was reset to /w/project
```

</details>

**17:09 Opus**

LoROM, 1 MB. Recording the low RAM of every frame plus which code runs (with the CPU's register widths, which the disassembler needs), for both of their movies in parallel.

**17:09 Runs Bash**

```sh
cd /tmp/s; cat > rec.py <<'E'
import sys,os; from jd import *
import hashlib
m=load(sys.argv[1]); out=sys.argv[2]; extra=int(sys.argv[3]); init(); W=wram(); n=len(m)+extra
cov=np.zeros(1<<24,np.uint8); J.j_cover(cov.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)))
lo=np.lib.format.open_memmap(out+'.lo.npy','w+',np.uint8,(n+1,0x2000)); lag=np.zeros(n+1,np.uint8); pcs=np.zeros(n+1,np.uint32); hs=[]
for i in range(n):
    J.j_frame(m[i] if i<len(m) else 0); lo[i+1]=W[:0x2000]; lag[i+1]=J.j_lag(); pcs[i+1]=J.j_pc(); hs.append(hashlib.md5(W.tobytes()).hexdigest()[:12])
    if i%3000==0: print(i,flush=True)
np.save(out+'.cov.npy',cov); np.save(out+'.lag.npy',lag); np.save(out+'.pc.npy',pcs); open(out+'.hash','w').write('\n'.join(hs)); np.save(out+'.wram.npy',W); print('done',J.j_lags()); sys.stdout.flush(); os._exit(0)
E
(nohup timeout 600 venv/bin/python rec.py /w/lab/new/any.bk2 out/any 2200 > out/rec_any.log 2>&1 &); (nohup timeout 900 venv/bin/python rec.py /w/lab/new/all.bk2 out/all 1500 > out/rec_all.log 2>&1 &)
cat > dis65.py <<'E'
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
    elif arg=='R': k=3; d=v(2); tgt=a&0xff0000|(a+3+d)&0xffff; txt=f'${tgt:06x}'
    elif arg=='v': k=3; txt=f'${rom[o+2]:02x},${rom[o+1]:02x}'
    elif 'l' in arg: k=4; t=v(3); txt=arg.replace('l',f'${t:06x}'); tgt=t if n in('JSL','JML') else None
    elif 'a' in arg: k=3; t=v(2); txt=arg.replace('a',f'${t:04x}'); tgt=(a&0xff0000|t) if op in('JSR a','JMP a') else None
    elif 's' in arg: k=2; txt=arg.replace('s',f'${v(1):02x},s')
    else: k=2; txt=arg.replace('d',f'${v(1):02x}')
    return n,txt,k,tgt
if __name__=='__main__':
    seen={}; todo=[]
    for f in sys.argv[1:]:
        c=np.load(f); 
        for a in np.nonzero(c)[0]:
            a=int(a)
            if off(a) is None or a>>16&0x7f>=0x20: continue
            fl=int(c[a]); todo.append((a&0x7fffff,(fl&0x20)!=0,(fl&0x10)!=0,1))
    ran={a for a,_,_,_ in todo}; xr={}
    todo.reverse()
… 24 more lines
```

<details><summary>Result (failed)</summary>

```text
Exit code 1
error: unexpected argument '-1' found

  tip: to pass '-1' as a value, use '-- -1'

Usage: tail [OPTION]... [FILE]...

For more information, try '--help'.
```

</details>

**17:10 Runs Bash**

```sh
cd /tmp/s; tail -n 1 out/rec_any.log; tail -n 1 out/rec_all.log; ls /tmp/src/snes9x; ls /tmp/src/snes9x/libretro | head -30
```

<details><summary>Result</summary>

```text
done 53
15000
65c816.h
LICENSE
README.md
appveyor.yml
apu
bml.cpp
bml.h
bsx.cpp
bsx.h
c4.cpp
c4.h
c4emu.cpp
cheats.cpp
cheats.h
cheats2.cpp
clip.cpp
common
conffile.cpp
conffile.h
controls.cpp
controls.h
cpu.cpp
cpuaddr.h
cpuexec.cpp
cpuexec.h
cpumacro.h
cpuops.cpp
cpuops.h
crosshairs.cpp
crosshairs.h
data
debug.cpp
debug.h
display.h
dma.cpp
dma.h
docs
dsp.cpp
… 104 more lines
```

</details>

**17:10 Runs Bash**

```sh
sed -n 1,40p /w/lab/new/all/Subtitles.txt >/dev/null; cd /tmp/src/snes9x; git log -1 --format=%cd; cat snes9x.h | sed -n 1,40p | head -5; grep -n "SKIP_FRAME\|RenderThisFrame" -r *.cpp *.h ppu* | head; wc -l cpuexec.cpp cpu.cpp cpuops.cpp ppu.cpp dma.cpp memmap.cpp apu/*.cpp
```

<details><summary>Result</summary>

```text
Sun Dec 13 21:48:09 2026 +0100
/*****************************************************************************\
     Snes9x - Portable Super Nintendo Entertainment System (TM) emulator.
                This file is licensed under the Snes9x License.
   For further information, consult the LICENSE file in the root directory.
\*****************************************************************************/
controls.cpp:3195:				if (IPPU.RenderThisFrame)
controls.cpp:3206:					if (IPPU.RenderThisFrame)
controls.cpp:3216:					if (IPPU.RenderThisFrame)
controls.cpp:3235:						if (IPPU.RenderThisFrame)
controls.cpp:3248:					if (IPPU.RenderThisFrame)
ppu.cpp:1912:	IPPU.RenderThisFrame = TRUE;
dma.cpp:114:			if (IPPU.RenderThisFrame)
snapshot.cpp:1717:		IPPU.RenderThisFrame = TRUE;
debug.cpp:1584:		IPPU.RenderThisFrame = TRUE;
gfx.cpp:160:	if (IPPU.RenderThisFrame)
   462 cpuexec.cpp
   169 cpu.cpp
  3744 cpuops.cpp
  1934 ppu.cpp
  1635 dma.cpp
  4147 memmap.cpp
   502 apu/apu.cpp
 12593 total
Shell cwd was reset to /w/project
```

</details>

**17:10 Runs Bash**

```sh
cd /tmp/s; venv/bin/python dis65.py out/any.cov.npy; wc -l dis.txt; grep -n "STA \$7f\|LDA \$7f\|\$04,x\|\$0004,x" dis.txt | head -60
```

<details><summary>Result</summary>

```text
9895 instructions, 7104 ran
11021 dis.txt
[57 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**17:10 Opus**

The whole game is about 10,000 instructions, and all of Gomez's code sits between $BB00 and $CF60. Reading it.

**17:10 Runs Bash**

```sh
cd /tmp/s; awk '/^00ba|^; <-|^00bb/{print}' dis.txt >/dev/null; sed -n '5530,5900p' dis.txt | cut -c1-60
```

<details><summary>Result</summary>

```text
[356 lines of game data left out]

; <- bd30
[13 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**17:10 Runs Bash**

```sh
cd /tmp/s; sed -n '5900,6470p' dis.txt | cut -c1-60
```

<details><summary>Result</summary>

```text
[165 lines of game data left out]

; <- ae02
[131 lines of game data left out]

; <- 8612 9d14
[101 lines of game data left out]

; <- 860f 9cc9 9d0d 9d59 9d7c 9da8 9dc0
[39 lines of game data left out]

; <- 860c 9cc6 9ce4 9d56 9dbd df92 e25c e25f e262 e265 +3
[127 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**17:10 Runs Bash**

```sh
cd /tmp/s; sed -n '6470,7020p' dis.txt | cut -c1-60
```

<details><summary>Result</summary>

```text
[19 lines of game data left out]

; <- 8eff c395
[530 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**17:10 Runs Bash**

```sh
cd /tmp/s; sed -n '7020,7560p' dis.txt | cut -c1-60
```

<details><summary>Result</summary>

```text
[336 lines of game data left out]

; <- ca63 ca66 cafd
[5 lines of game data left out]

; <- ca8c
[130 lines of game data left out]

; <- 9bff 9eec cb33
[64 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**17:11 Opus thinks**

> The SNES code matches Neon's pattern: the cap is checked only for equality, and the counter is decremented in the zero page. I'm now looking at everything that touches the caps, the skid counter and the speed to find a way past the cap.

**17:11 Runs Bash**

```sh
cd /tmp/s; grep -n " \$8[34]$\| \$8[34],\|\$0083\|\$0084" dis.txt; echo ---82; grep -n " \$82$" dis.txt | tr '\n' ';'; echo; echo ---7f; grep -n " \$7f$" dis.txt | grep "ST\|INC\|DEC" ; echo --- f2; grep -n " \$f2$" dis.txt; echo ---8a; grep -n " \$8[9abcd]$" dis.txt
```

<details><summary>Result</summary>

```text
[26 lines of game data left out]
---82
146:[game data left out]
---7f
[119 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**17:11 Runs Bash**

```sh
cd /tmp/s; L=$(grep -n "^008434\|^008400\|^0084" dis.txt | head -1 | cut -d: -f1); sed -n "$L,$((L+420))p" dis.txt | cut -c1-60
```

<details><summary>Result</summary>

```text
[61 lines of game data left out]

; <- 8250
[28 lines of game data left out]

; <- 8257 84cc
[83 lines of game data left out]

; <- 85c2
[7 lines of game data left out]

; <- 859b
[139 lines of game data left out]

; <- 86a2
[3 lines of game data left out]

; <- 86c8
[10 lines of game data left out]

; <- 86ea
[8 lines of game data left out]

; <- 8912
008b24?mX BRK #$48
[25 lines of game data left out]

; <- 8b56
[12 lines of game data left out]

; <- 8b7a
[10 lines of game data left out]

; <- 8b98
[1 line of game data left out]

; <- 8da8
[9 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**17:11 Opus thinks**

> The ending address `$012D` sits outside the zero-page write's reach, though the area byte `$8A` falls within it. I'm fixing the disassembler's handling of the three inline bytes after sound calls, then adding all-bosses coverage and reading the shoes and damage code.

**17:11 Runs Bash**

```sh
cd /tmp/s; tail -n 2 out/rec_all.log; ls -la out/all.cov.npy; python3 - <<'E'
p='dis65.py'; s=open(p).read()
s=s.replace("            nx=a&0xff0000|(a+k)&0xffff","            if n=='JSR' and tg in (0x94f0,0x94bb): k+=3\n            nx=a&0xff0000|(a+k)&0xffff")
s=s.replace("            n,t,k,tg=dec(a,m,x); seen[a]=","            n,t,k,tg=dec(a,m,x)\n            if n=='JSR' and tg in (0x94f0,0x94bb): t+='   ; snd '+rom[off(a)+3:off(a)+6].hex()\n            seen[a]=")
open(p,'w').write(s)
E
venv/bin/python dis65.py out/any.cov.npy $(ls out/all.cov.npy 2>/dev/null); grep -n "^00a4[89a]\|^00cf0a" dis.txt | head -3; awk '/^00a45/{p=1} /^00a600/{p=0} p' dis.txt | cut -c1-70 | head -230
```

<details><summary>Result</summary>

```text
42000
45000
ls: cannot access 'out/all.cov.npy': No such file or directory
9878 instructions, 7104 ran
[233 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**17:11 Runs Bash**

```sh
cd /tmp/s; awk '/^00ce8/{p=1} /^00d00/{p=0} p' dis.txt | cut -c1-70 | head -190; awk '/^009aa/{p=1} /^009d9/{p=0} p' dis.txt | cut -c1-70 | head -420
```

<details><summary>Result</summary>

```text
[64 lines of game data left out]

; <- a42b a483
[203 lines of game data left out]

; <- 9b4a
[270 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**17:12 Opus thinks**

> Room loads clear the skid and speed counters only on up-doors and wall hits, not on walk doors, and damage resets them, so that overspeed route is closed. The death flag $5E reloads room $8A:$8B, which could work as a warp if speed can be pushed past the cap; I'm dumping the skid tables and every room by forcing room loads, for exploration only.

**17:12 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
r=open('/w/lab/new/addams-snes.sfc','rb').read(); o=0x4942
print('normal',list(r[o:o+48])); print('ice',list(r[o+48:o+48+160])); print('after',[hex(x) for x in r[o+208:o+48+256]])
E
tail -n 1 out/rec_all.log
cat > rooms.py <<'E'
import sys,os; from jd import *
import multiprocessing as mp
m=load('/w/lab/new/any.bk2')
def go(ar):
    a,r,d=ar; W=wram(); base=W[0x8a],W[0x8b]
    W[0x8c]=W[0x8a]; W[0x8a]=a; W[0x8b]=r; W[0x8d]=d; W[0x89]=2; ok=0
    pc=set()
    for i in range(420):
        J.j_frame(0)
        if i>60 and W[0xb4]==1 and W[0x89]==0: ok+=1
        if ok>12: break
    return (a,r,d),dict(ok=ok>12,n=i,ram=W[:0x8000].copy(),pic=picture())
if __name__=='__main__':
    init()
    J.j_want(1,0)
    for i in range(560): J.j_frame(m[i])
    W=wram(); print('at',W[0x8a],W[0x8b],W[0x89],W[0xb4],W[0x6e],W[0x70])
    import pickle
    jobs=[(a,r,0) for a in range(15) for r in range(16)]
    with mp.get_context('fork').Pool(7,maxtasksperchild=1) as p: R=dict(p.imap_unordered(go,jobs,chunksize=1))
    pickle.dump(R,open('out/rooms.pkl','wb')); print(sum(v['ok'] for v in R.values()),'rooms load')
    sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python rooms.py
```

<details><summary>Result</summary>

```text
normal [0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 1, 1, 2, 1, 2, 1, 2, 2, 2, 2, 3, 2, 3, 2, 3, 3, 3, 3, 4, 3, 4, 3, 4, 4, 4, 4, 4, 3, 4, 3, 4, 4, 4, 4]
ice [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 2, 1, 1, 2, 1, 1, 2, 1, 2, 1, 2, 1, 2, 2, 1, 2, 2, 1, 2, 2, 1, 2, 2, 2, 2, 2, 2, 2, 2, 3, 2, 2, 3, 2, 2, 3, 2, 2, 3, 2, 3, 2, 3, 2, 3, 3, 2, 3, 3, 2, 3, 3, 2, 3, 3, 3, 3, 3, 3, 3, 3, 4, 3, 3, 4,…
after ['0x4', '0x3', '0x3', '0x4', '0x3', '0x3', '0x4', '0x3', '0x3', '0x4', '0x3', '0x3', '0x3', '0x4', '0x3', '0x4', '0x4', '0x3', '0x4', '0x4', '0x3', '0x4', '0x4', '0x3', '0x4', '0x4', '0x4', '0x4', '0x4', '0x4', '0x4', '0x4', '0xa9', '0xff', '0x3a', '0xd0', '0xfd', '0x60', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x1', '0x0', '0x0', '0x0', '0xff', '0xff', '0x1', '0x0', '0x1', '0x0', '0xff',…
done 53
at 1 0 0 0 104 128
240 rooms load
Shell cwd was reset to /w/project
```

</details>

**17:13 Opus thinks**

> All 240 combinations now load, and his speed table sits in the program's own code, so I can read it past the cap. Next I'm checking which rooms have ice, especially any placed right beside normal floor near the start.

**17:13 Runs Bash**

```sh
cd /tmp/s; cat > maps.py <<'E'
import pickle,numpy as np
R=pickle.load(open('/tmp/s/out/rooms.pkl','rb'))
def room(a,r):
    v=R[(a,r,0)]; m=v['ram']; w=int(m[0x93]); h=int(m[0x94]) if 0 else None
    return v,m,w
if __name__=='__main__':
    m=R[(0,0,0)]['ram']; print('hall 8e..9e',[hex(x) for x in m[0x8a:0xa8]])
    for (a,r,_),v in sorted(R.items()):
        m=v['ram']; w=int(m[0x93]); t=m[0x3000:0x4000+0x1000]; ty=m[0x400:0x500]
        n=int((t[:4096]==0x4d).sum())
        if n: print(f'{a:x}.{r:x} w{w} h? {m[0x94]} {m[0x95]} {m[0x96]}-{m[0x98]} {m[0x97]}-{m[0x99]} ice tiles {n} type of 4d {ty[0x4d]} arrive x',list(m[0x1419:0x1421]),'y',list(m[0x1421:0x1429]),'exits',[f'{x:02x}' for x in m[0x1411:0x1419]])
E
venv/bin/python maps.py
```

<details><summary>Result</summary>

```text
hall 8e..9e ['0x0', '0x0', '0x0', '0x0', '0x1c', '0x1a', '0x1f', '0x1', '0x2', '0x64', '0x0', '0x28', '0x1', '0x0', '0x53', '0x1a', '0xe0', '0xc0', '0x1', '0xa0', '0x1', '0x1a', '0x29', '0x21', '0x21', '0x23', '0x24', '0x0', '0x0', '0x0']
Shell cwd was reset to /w/project
```

</details>

**17:13 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import numpy as np
lo=np.load('/tmp/s/out/any.lo.npy',mmap_mode='r'); prev=None
for i in range(1,len(lo)):
    r=lo[i]; c=(r[0x8a],r[0x8b],r[0x89]!=0,r[0xb4],r[0x12d],r[0x5e]!=0)
    if c!=prev:
        print(i,f'room {r[0x8a]:x}.{r[0x8b]:x} 89={r[0x89]} b4={r[0xb4]} 12d={r[0x12d]} cap {r[0x84]} x {int(r[0x6e])+int(r[0x9b])+256*(int(r[0x6f])+int(r[0x9c]))&0xffff} y {int(r[0x70])+int(r[0x9d])+256*(int(r[0x71])+int(r[0x9e]))&0xffff}'); prev=c
E
```

<details><summary>Result</summary>

```text
1 room d0.c8 89=224 b4=29 12d=198 cap 74 x 49280 y 20640
43 room 0.0 89=0 b4=0 12d=0 cap 0 x 0 y 0
361 room 1.0 89=0 b4=0 12d=0 cap 0 x 45741 y 59914
571 room 1.0 89=0 b4=1 12d=0 cap 2 x 552 y 544
596 room 0.0 89=1 b4=1 12d=0 cap 2 x 551 y 544
627 room 0.0 89=1 b4=0 12d=0 cap 2 x 551 y 544
716 room 0.0 89=1 b4=1 12d=0 cap 2 x 184 y 400
757 room 0.0 89=0 b4=1 12d=0 cap 2 x 184 y 400
830 room 0.8 89=1 b4=1 12d=0 cap 2 x 49 y 400
861 room 0.8 89=1 b4=0 12d=0 cap 2 x 49 y 400
873 room 0.8 89=1 b4=1 12d=0 cap 2 x 40 y 160
914 room 0.8 89=0 b4=1 12d=0 cap 2 x 40 y 160
993 room 0.1 89=1 b4=1 12d=0 cap 3 x 46 y 48
1024 room 0.1 89=1 b4=0 12d=0 cap 3 x 46 y 48
1037 room 0.1 89=1 b4=1 12d=0 cap 3 x 328 y 240
1078 room 0.1 89=0 b4=1 12d=0 cap 3 x 328 y 240
1079 room 0.8 89=1 b4=1 12d=0 cap 3 x 329 y 240
1110 room 0.8 89=1 b4=0 12d=0 cap 3 x 329 y 240
1121 room 0.8 89=1 b4=1 12d=0 cap 3 x 40 y 48
1162 room 0.8 89=0 b4=1 12d=0 cap 3 x 40 y 48
1243 room 0.0 89=1 b4=1 12d=0 cap 4 x 49 y 160
1274 room 0.0 89=1 b4=0 12d=0 cap 4 x 49 y 160
1287 room 0.0 89=1 b4=1 12d=0 cap 4 x 40 y 400
1328 room 0.0 89=0 b4=1 12d=0 cap 4 x 40 y 400
1414 room 6.6 89=1 b4=1 12d=0 cap 4 x 178 y 240
1445 room 6.6 89=1 b4=0 12d=0 cap 4 x 178 y 240
1557 room 6.6 89=1 b4=1 12d=0 cap 4 x 72 y 144
1598 room 6.6 89=0 b4=1 12d=0 cap 4 x 72 y 144
1705 room 4.0 89=1 b4=1 12d=0 cap 4 x 355 y 144
1736 room 4.0 89=1 b4=0 12d=0 cap 4 x 355 y 144
1844 room 4.0 89=1 b4=1 12d=0 cap 4 x 72 y 544
1885 room 4.0 89=0 b4=1 12d=0 cap 4 x 72 y 544
2048 room 4.1 89=1 b4=1 12d=0 cap 4 x 497 y 4160
2079 room 4.1 89=1 b4=0 12d=0 cap 4 x 497 y 4160
2141 room 4.1 89=1 b4=1 12d=0 cap 4 x 104 y 64
2182 room 4.1 89=0 b4=1 12d=0 cap 4 x 104 y 64
2270 room 4.2 89=2 b4=1 12d=0 cap 4 x 120 y 116
2285 room 4.2 89=2 b4=0 12d=0 cap 4 x 120 y 116
2306 room 4.2 89=2 b4=1 12d=0 cap 4 x 440 y 144
2330 room 4.2 89=0 b4=1 12d=0 cap 4 x 440 y 144
… 56 more lines
```

</details>

**17:13 Opus**

That's their route with exact frames; the ending flag comes at frame 11,791. My room dump was taken during a load, so I'm redoing it from a moment in control.

**17:13 Runs Bash**

```sh
cd /tmp/s; sed -i 's/for i in range(560)/for i in range(780)/; s/if i>60 and W\[0xb4\]==1 and W\[0x89\]==0: ok+=1/if i>70 and W[0xb4]==1 and W[0x89]==0 and W[0x8a]==a and W[0x8b]==r: ok+=1/; s/range(420)/range(360)/' rooms.py; timeout 100 venv/bin/python rooms.py; venv/bin/python maps.py; tail -n 1 out/rec_all.log
```

<details><summary>Result</summary>

```text
at 0 0 0 1 104 160
209 rooms load
hall 8e..9e ['0x0', '0x0', '0x0', '0x0', '0x3', '0x9', '0xf', '0x4', '0x5', '0x19', '0x0', '0x1d', '0x0', '0x0', '0x9', '0xf', '0xff', '0x3f', '0x0', '0x90', '0x0', '0x15', '0x18', '0x9', '0xe', '0xb', '0x11', '0x0', '0x0', '0x0']
1.2 w0 h? 0 27 0-48 0-0 ice tiles 2 type of 4d 253 arrive x [np.uint8(7), np.uint8(0), np.uint8(6), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0)] y [np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(190), np.uint8(127)] exits ['01', '00', '01', '00', '01', '00', '07', '00']
1.3 w0 h? 0 27 0-48 0-0 ice tiles 2 type of 4d 253 arrive x [np.uint8(7), np.uint8(0), np.uint8(6), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0)] y [np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(190), np.uint8(127)] exits ['01', '00', '01', '00', '01', '00', '07', '00']
1.4 w0 h? 0 27 0-48 0-0 ice tiles 2 type of 4d 253 arrive x [np.uint8(7), np.uint8(0), np.uint8(6), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0)] y [np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(190), np.uint8(127)] exits ['01', '00', '01', '00', '01', '00', '07', '00']
1.5 w0 h? 0 27 0-48 0-0 ice tiles 2 type of 4d 253 arrive x [np.uint8(7), np.uint8(0), np.uint8(6), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0)] y [np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(190), np.uint8(127)] exits ['01', '00', '01', '00', '01', '00', '07', '00']
1.6 w0 h? 0 27 0-48 0-0 ice tiles 2 type of 4d 253 arrive x [np.uint8(7), np.uint8(0), np.uint8(6), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0)] y [np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(190), np.uint8(127)] exits ['01', '00', '01', '00', '01', '00', '07', '00']
1.7 w0 h? 0 27 0-48 0-0 ice tiles 2 type of 4d 253 arrive x [np.uint8(7), np.uint8(0), np.uint8(6), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0)] y [np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(190), np.uint8(127)] exits ['01', '00', '01', '00', '01', '00', '07', '00']
1.8 w0 h? 0 27 0-48 0-0 ice tiles 2 type of 4d 253 arrive x [np.uint8(7), np.uint8(0), np.uint8(6), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0)] y [np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(190), np.uint8(127)] exits ['01', '00', '01', '00', '01', '00', '07', '00']
1.9 w0 h? 0 27 0-48 0-0 ice tiles 2 type of 4d 253 arrive x [np.uint8(7), np.uint8(0), np.uint8(6), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0)] y [np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(190), np.uint8(127)] exits ['01', '00', '01', '00', '01', '00', '07', '00']
1.a w0 h? 0 27 0-48 0-0 ice tiles 2 type of 4d 253 arrive x [np.uint8(7), np.uint8(0), np.uint8(6), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0)] y [np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(190), np.uint8(127)] exits ['01', '00', '01', '00', '01', '00', '07', '00']
1.b w0 h? 0 27 0-48 0-0 ice tiles 2 type of 4d 253 arrive x [np.uint8(7), np.uint8(0), np.uint8(6), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0)] y [np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(0), np.uint8(1
… 45 more lines
```

</details>

**17:14 Opus thinks**

> I'm trimming my printouts; the rooms match the Mega Drive version and ice is only in the freezer (5.3–5.9). The game's "hidden doors" come from the collision code reading garbage tiles outside the map, and I'm now stepping through their out-of-bounds zip in the Chain Room frame by frame.

**17:14 Runs Bash**

```sh
cd /tmp/s; cat > tr.py <<'E'
import numpy as np,sys
from jd import load,name
lo=np.load(f'/tmp/s/out/{sys.argv[1]}.lo.npy',mmap_mode='r'); m=load(f'/w/lab/new/{sys.argv[1]}.bk2'); a,b,k=map(int,sys.argv[2:5])
s8=lambda v:int(v)-256*(v>127); s16=lambda l,h:(int(l)|int(h)<<8)-65536*(h>127)
for i in range(a,b,k):
    r=lo[i]; x=s16(r[0x6e],r[0x6f])+s16(r[0x9b],r[0x9c]); y=s16(r[0x70],r[0x71])+s16(r[0x9d],r[0x9e])
    print(i,name(m[i-1]) if i<=len(m) else '-',f'x{x}({x/16:.1f}) y{y}({y/16:.1f}) sy{s16(r[0x70],r[0x71])} v{s8(r[0x7f])},{s8(r[0x81])} st{r[0x74]} sk{r[0x82]} f2:{r[0xf2]} col{r[0xa3]} row{r[0xa4]} rm{r[0x8a]:x}.{r[0x8b]:x} c{r[4]},{r[6]},{r[8]}',end=' | ')
print()
E
venv/bin/python tr.py any 1990 2050 2
```

<details><summary>Result (failed)</summary>

```text
Exit code 134
1990 R x370(23.1) y469(29.3) sy96 v4,-3 st2 sk38 f2:0 col24 row29 rm4.0 c8,16,24 | 1992 R x378(23.6) y463(28.9) sy96 v4,-3 st2 sk38 f2:0 col24 row29 rm4.0 c8,16,24 | 1994 . x386(24.1) y463(28.9) sy96 v4,0 st2 sk35 f2:0 col25 row29 rm4.0 c8,16,24 | 1996 . x393(24.6) y463(28.9) sy96 v4,0 st2 sk33 f2:0 col25 row29 rm4.0 c8,16,24 | 1998 . x401(25.1) y465(29.1) sy96 v0,1 st2 sk0 f2:0 col26 row31 rm4.0 …
/bin/bash: line 11:  9005 Aborted                    venv/bin/python tr.py any 1990 2050 2
```

</details>

**17:14 Opus thinks**

> Height updates wrap at a byte boundary, so out of bounds he jumps 256 pixels per frame and re-enters from the opposite side past garbage rows. Next I'm checking which early rooms have garbage ice tiles in his reachable rows.

**17:14 Runs Bash**

```sh
cd /tmp/s; cat > garb.py <<'E'
import pickle,numpy as np,sys
R=pickle.load(open('/tmp/s/out/rooms.pkl','rb'))
for a,r in [(1,0),(0,0),(0,8),(0,1),(0,4),(0,5),(0,6),(0,3),(5,0),(5,1),(6,6),(4,0),(4,1),(4,2)]:
    m=R[(a,r,0)]['ram']; w=int(m[0x93]); ty=m[0x400:0x500]; h=int(m[0x95]); rows=min(256,(0x8000-0x3000)//w)
    t=m[0x3000:0x3000+w*rows].reshape(rows,w); ic=[(int(x),int(y)) for y,x in np.argwhere(t==0x4d)]; neg=m[0x2000:0x3000]
    n4=[-(0x3000-0x2000-i) for i in np.nonzero(neg==0x4d)[0]]; ng=[(i%w,i//w) for i in n4]
    print(f'{a:x}.{r:x} w{w} h{h} type(4d)={ty[0x4d]} type(01)={ty[1]} ice below:',[p for p in ic if p[1]>=h][:14],len(ic),'above:',ng[:8],len(ng),'exits',[f'{x:02x}' for x in m[0x1411:0x1419]])
E
venv/bin/python garb.py
```

<details><summary>Result</summary>

```text
1.0 w100 h40 type(4d)=2 type(01)=0 ice below: [(45, 63), (28, 68), (76, 69), (54, 77), (84, 78), (14, 80), (65, 82), (48, 87), (96, 88), (37, 91), (12, 105), (29, 109), (27, 154), (83, 156)] 29 above: [(np.int64(39), np.int64(-27)), (np.int64(39), np.int64(-21)), (np.int64(23), np.int64(-15)), (np.int64(39), np.int64(-15)), (np.int64(23), np.int64(-8))] 5 exits ['8d', '8b', '00', '00', '80', '00',…
[3 lines of game data left out]
0.4 w16 h14 type(4d)=2 type(01)=0 ice below: [] 0 above: [] 0 exits ['01', '01', '01', '01', '01', '01', '01', '01']
0.5 w23 h16 type(4d)=2 type(01)=0 ice below: [] 0 above: [] 0 exits ['01', '01', '01', '01', '01', '01', '01', '01']
0.6 w16 h14 type(4d)=2 type(01)=0 ice below: [] 0 above: [] 0 exits ['07', '01', '01', '01', '01', '01', '01', '01']
0.3 w29 h23 type(4d)=2 type(01)=0 ice below: [(13, 235), (16, 240)] 2 above: [] 0 exits ['01', '01', '01', '01', '01', '01', '01', '01']
5.0 w31 h14 type(4d)=2 type(01)=0 ice below: [] 0 above: [] 0 exits ['00', '00', '00', '00', '00', '52', '51', '00']
5.1 w45 h14 type(4d)=2 type(01)=0 ice below: [] 0 above: [] 0 exits ['53', '00', '00', '00', '00', '00', '50', '00']
6.6 w29 h14 type(4d)=2 type(01)=0 ice below: [] 0 above: [] 0 exits ['00', '00', '00', '00', '40', '00', '00', '00']
[3 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**17:15 Opus thinks**

> The hall, the first outside room and the conservatory each have solid ice tiles just outside the map at the start, which could let the player edit the zero page. To test that, I'll build a fast 65816 interpreter for just the program and check it frame by frame, starting with which hardware registers it touches.

**17:15 Runs Bash**

```sh
cd /tmp/s; venv/bin/python dis65.py out/any.cov.npy out/all.cov.npy; grep -o "\$00[24][0-9a-f][0-9a-f][0-9a-f]\b\|\$[24][01][0-9a-f][0-9a-f]\(,[xy]\)\?$" dis.txt | sort | uniq -c | sort -rn | head -70 | awk '{printf "%s:%s  ",$2,$1}'; echo; grep -n "2140\|2141\|2142\|2143" dis.txt | head -40; grep -c "" dis.txt; grep -n "WAI\|MVN\|MVP\|WDM\|BRK\|COP \|STP\|(a)\|JMP (\|JSR (\|JML \[" dis.txt | grep…
```

<details><summary>Result</summary>

```text
9988 instructions, 8437 ran
$2116:45  $2140:29  $2100:26  $2118:23  $2119:18  $2117:14  $2000:14  $2115:12  $002110:10  $00210f:10  $2108:9  $2107:9  $00210e:8  $00210d:8  $2142:7  $2141:7  $2143:6  $213a:4  $4000:3  $2121:3  $2103:3  $2102:3  $2001:3  $004219:3  $004218:3  $004216:3  $004203:3  $004202:3  $2133:2  $2132:2  $2130:2  $2122:2  $2120:2  $211f:2  $211e:2  $211d:2  $211c:2  $211b:2  $2110:2  $210f:2  $210e:2  $21…
[91 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**17:15 Runs Bash**

```sh
cd /tmp/s; awk '/^009482/{p=1} /^009574/{p=0} p' dis.txt | cut -c1-52 | paste - - - | head -90; grep -n "MOV\|\$42[01][0-9a-f]" dis.txt | grep -v "?" | awk '{print $1,$3,$4,$5}' | tr '\n' ';' | head -c 3500
```

<details><summary>Result</summary>

```text
[36 lines of game data left out]
	; <- 85d9	
[game data left out]
Shell cwd was reset to /w/project
```

</details>

**17:16 Opus thinks**

> I'm writing a 65816 engine core that runs one game step per call and counts CPU cycles for lag prediction, with no picture or sound; the sound protocol is just an echo.

**17:17 Runs Bash**

```sh
mkdir -p /tmp/s/f && cd /tmp/s/f && cat > fast.cpp <<'E'
// Fast engine for The Addams Family (SNES): a 65816 interpreter that runs only the program. No picture, no sound chip.
// One call = one video frame: NMI handler with the pad, then the main loop until it waits again (or until the frame's cycles are used up: lag).
#include <stdint.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
#define API extern "C" __attribute__((visibility("default")))
typedef uint8_t u8; typedef uint16_t u16; typedef uint32_t u32; typedef int8_t s8;
struct State {               // everything that is saved
  u16 a, x, y, s, d, pc; u8 db, pb, n, v, m, xf, dec, i, z, c, e, waiting;   // z holds "is zero"
  u8 mul_a, apu, apu_first, nmi_on, pad_l, pad_h, wake; u16 mul; int32_t cyc; u32 lagged; u32 frames; u16 dmasz[8]; u8 dmareg[128];
  u8 ram[0x20000];
};
static State S; static u8 *rom; static u32 romn; static int lagf;
static u8 *covmap;
#define R S.ram
static inline u8 rd(u32 a) {
  u32 b = a >> 16, o = a & 0xffff;
  if ((b & 0xfe) == 0x7e) return R[a & 0x1ffff];
  if ((b & 0x40) == 0) { if (o < 0x2000) return R[o]; if (o < 0x6000) {
      switch (o) { case 0x4210: return 0xc2; case 0x4218: return S.pad_l; case 0x4219: return S.pad_h; case 0x4216: return S.mul; case 0x4217: return S.mul >> 8; case 0x4212: return 0;
        case 0x2140: if (S.apu_first) { S.apu_first = 0; return S.apu; } return 0x55; } return 0; } }
  if (o < 0x8000) return 0;
  return rom[((b & 0x7f) << 15 | (o & 0x7fff)) & (romn - 1)];
}
static inline void io_w(u32 o, u8 v) {
  if (o == 0x4202) S.mul_a = v; else if (o == 0x4203) S.mul = S.mul_a * v; else if (o == 0x2140) { S.apu = v; S.apu_first = v != 0x55; }
  else if (o == 0x4200) S.nmi_on = v; else if (o >= 0x4300 && o < 0x4380) S.dmareg[o - 0x4300] = v;
  else if (o == 0x420b) for (int c = 0; c < 8; c++) if (v >> c & 1) { u8 *q = S.dmareg + c * 16; u32 n = q[5] | q[6] << 8; if (!n) n = 65536; S.cyc += n * 8 + 24; q[5] = q[6] = 0; }
}
static inline void wr(u32 a, u8 v) {
  u32 b = a >> 16, o = a & 0xffff;
  if ((b & 0xfe) == 0x7e) { R[a & 0x1ffff] = v; return; }
  if ((b & 0x40) == 0) { if (o < 0x2000) { R[o] = v; return; } if (o < 0x6000) io_w(o, v); }
}
static inline u16 rd16(u32 a) { return rd(a) | rd((a + 1) & 0xffffff) << 8; }
static inline void wr16(u32 a, u16 v) { wr(a, v); wr((a + 1) & 0xffffff, v >> 8); }
static inline u8 z8(u16 a) { return R[a]; }                 // bank 0 below $2000 is all the direct page and stack ever use
static inline u8 b0(u16 a) { return a < 0x2000 ? R[a] : rd(a); }
static inline void w0(u16 a, u8 v) { if (a < 0x2000) R[a] = v; else wr(a, v); }
static inline u16 b016(u16 a) { return b0(a) | b0(a + 1) << 8; }
static inline u8 getp() { return (S.n ? 0x80 : 0) | (S.v ? 0x40 : 0) | (S.m ? 0x20 : 0) | (S.xf ? 0x10 : 0) | (S.dec ? 8 : 0) | (S.i ? 4 : 0) | (S.z ? 2 : 0) | (S.c ? 1 : 0); }
static inline void setp(u8 p) { S.n = p >> 7; S.v = p >> 6 & 1; S.m = p >> 5 & 1; S.xf = p >> 4 & 1; S.dec = p >> 3 & 1; S.i = p >> 2 & 1; S.z = p >> 1 & 1; S.c = p & 1; if (S.xf) { S.x &= 0xff; S.y &= 0xff; } }
static inline void push(u8 v) { w0(S.s, v); S.s--; }
static inline u8 pull() { S.s++; return b0(S.s); }
static inline void push16(u16 v) { push(v >> 8); push(v); }
static inline u16 pull16() { u16 l = pull(); return l | pull() << 8; }
#define CY(n) S.cyc += (n)
template <int M> static inline void nz(u16 v) { if (M) { S.n = v >> 7 & 1; S.z = !(v & 0xff); } else { S.n = v >> 15; S.z = !v; } }
template <int M> static inline u16 load(u32 a) { return M ? rd(a) : rd16(a); }
template <int M> static inline void store(u32 a, u16 v) { if (M) wr(a, v); else wr16(a, v); }
template <int M> static void adc(u16 v) {
  u32 a = M ? S.a & 0xff : S.a, r; const u32 top = M ? 0x80 : 0x8000, lim = M ? 0xff : 0xffff; if (M) v &= 0xff;
  if (!S.dec) { r = a + v + S.c; S.v = (~(a ^ v) & (a ^ r) & top) != 0; S.c = r > lim; }
  else { r = 0; u32 c = S.c; for (int s = 0; s < (M ? 8 : 16); s += 4) { u32 d = (a >> s & 15) + (v >> s & 15) + c; if (s == (M ? 4 : 12)) S.v = (~(a ^ v) & (a ^ (r | d << s)) & top) != 0; c = d > 9; if (c) d += 6; r |= (d & 15) << s; } S.c = c; }
  r &= lim; if (M) S.a = (S.a & 0xff00) | r; else S.a = r; nz<M>(r);
}
template <int M> static void sbc(u16 v) {
  u32 a = M ? S.a & 0xff : S.a; const u32 top = M ? 0x80 : 0x8000, lim = M ? 0xff : 0xffff; v = ~v & lim; u32 r;
… 131 more lines
```

<details><summary>Result</summary>

```text
-rwxr-xr-x 1 user user 230080 Dec 26 10:17 libfast.so
Shell cwd was reset to /w/project
```

</details>

**17:17 Opus**

Now the proof against the judge: copy its state at one moment, then play the same inputs in both and compare all 128 KB of RAM after every frame.

**17:17 Runs Bash**

```sh
cd /tmp/s; cat > fa.py <<'E'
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
E
cat > cmpf.py <<'E'
import sys,time; import jd; from fa import *
J=jd.J; path,a,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); m=load(path); jd.init(); W=jd.wram()
for i in range(a): J.j_frame(m[i] if i<len(m) else 0)
print('import at',a,'waiting',import_judge(),hex(J.j_pc())); bad={}; lags=[0,0]; first=None; shown=0
for i in range(a,a+n):
    b=m[i] if i<len(m) else 0; J.j_frame(b); F.f_frame(b); lj,lf=J.j_lag(),F.f_lag(); lags[0]+=lj; lags[1]+=lf
    d=np.nonzero(W!=fram)[0]
    for q in d:
        q=int(q)
        if q not in bad: bad[q]=i
    if F.f_dead(): print('DEAD at',i,hex(F.f_pc())); break
    if lj!=lf and shown<6: print('lag differs at',i,'judge',lj,'fast',lf,'cyc',F.f_cyc()); shown+=1
print('frames',i+1-a,'lag',lags,'addresses that ever differed',len(bad))
k=sorted(bad); r=[]
for q in k:
    if r and q-r[-1][1]<=8: r[-1][1]=q; r[-1][2]=min(r[-1][2],bad[q])
    else: r.append([q,q,bad[q]])
print(' '.join(f'{x:05x}-{y:05x}@{f}' for x,y,f in r[:60]))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python cmpf.py /w/lab/new/any.bk2 780 60
```

<details><summary>Result</summary>

```text
import at 780 waiting True 0x857c
frames 60 lag [0, 0] addresses that ever differed 2
003f5-003f6@832
Shell cwd was reset to /w/project
```

</details>

**17:17 Opus**

Astonishingly good: in 60 frames the only two bytes that differ are leftovers on the stack. Now across the whole movie, in parts:

**17:17 Runs Bash**

```sh
cd /tmp/s; for a in "780 1500" "2720 2700" "5480 2700" "8560 3280"; do (timeout 100 venv/bin/python cmpf.py /w/lab/new/any.bk2 $a > out/cmp_${a%% *}.txt 2>&1) & done; wait; cut -c1-900 out/cmp_780.txt out/cmp_2720.txt out/cmp_5480.txt out/cmp_8560.txt
```

<details><summary>Result</summary>

```text
import at 780 waiting True 0x857c
lag differs at 861 judge 0 fast 1 cyc 430670
lag differs at 862 judge 0 fast 1 cyc 517052
lag differs at 863 judge 0 fast 1 cyc 346900
lag differs at 864 judge 0 fast 1 cyc 346966
lag differs at 865 judge 0 fast 1 cyc 364682
lag differs at 866 judge 0 fast 1 cyc 346892
frames 1500 lag [0, 31] addresses that ever differed 40372
00004-000b5@863 000c7-000e4@1121 000f0-000f3@1240 00112-0011e@1843 0012e-0012f@1161 0013c-00145@1183 003e6-003fe@832 00540-00541@1796 00566-00566@1516 00600-00605@1120 00620-0065f@1120 00700-00717@1120 00802-00805@1556 00821-009d0@866 00a51-00a6c@1120 00a76-00a93@1120 00a9d-00aba@1120 00ac4-00ae1@1120 00aeb-00b08@1120 00b12-00b29@1030 0139c-013b7@2152 013c3-013de@1024 013ea-01405@1024 01411-01633@…
import at 2720 waiting True 0x857c
lag differs at 2794 judge 0 fast 1 cyc 430670
lag differs at 2795 judge 0 fast 1 cyc 517052
lag differs at 2796 judge 0 fast 1 cyc 346892
lag differs at 2797 judge 0 fast 1 cyc 346900
lag differs at 2798 judge 0 fast 1 cyc 346912
lag differs at 2799 judge 0 fast 1 cyc 346902
frames 2700 lag [0, 2186] addresses that ever differed 13686
00004-000d0@2796 000da-000e4@3417 000f0-000f3@3585 000fd-000fd@3509 0011a-0012f@3392 0013f-00145@3391 003e6-003fe@2795 005c2-005c3@4262 00600-00605@3392 00620-0064f@3392 00700-00717@3392 00802-00804@3392 00821-009b0@2807 00a51-00ce2@2808 013ea-01405@2794 01411-01633@2720 0173c-0175d@2794 02000-02bb7@3316 03000-03bb7@3309 04000-04000@2795 04057-04060@3317 04069-04069@4232 041a9-041bc@3318 042ef-043…
import at 5480 waiting True 0x9d4b
lag differs at 5877 judge 0 fast 1 cyc 346914
lag differs at 5878 judge 0 fast 1 cyc 346892
lag differs at 5879 judge 0 fast 1 cyc 346888
lag differs at 5880 judge 0 fast 1 cyc 346906
lag differs at 5881 judge 0 fast 1 cyc 346924
lag differs at 5882 judge 0 fast 1 cyc 346902
frames 2700 lag [0, 2303] addresses that ever differed 12439
00004-000e4@5514 000f0-000f3@5757 000fd-000fd@5667 0011a-0012f@5563 0013b-00145@5616 003e6-003fe@5563 005c6-005c9@5864 00600-00605@5563 00620-0064f@5573 00700-00717@5793 00802-00804@5592 00821-009b0@5573 00a51-00d5c@5591 013ea-01405@5826 01411-01632@5483 0173c-0175d@5484 02000-02b21@5826 03000-03b21@5640 04000-04000@5827 040c6-040c6@6712 0410a-0410a@7607 0412a-0412a@5834 0420e-0420e@6713 0425b-042…
import at 8560 waiting True 0x9d4b
lag differs at 9354 judge 0 fast 1 cyc 346888
lag differs at 9355 judge 0 fast 1 cyc 346896
lag differs at 9356 judge 0 fast 1 cyc 346904
lag differs at 9357 judge 0 fast 1 cyc 346900
lag differs at 9358 judge 0 fast 1 cyc 346912
lag differs at 9359 judge 0 fast 1 cyc 346936
frames 3280 lag [0, 2485] addresses that ever differed 16131
00004-000b5@8631 000c7-000e4@9445 000f0-000fc@10088 0010c-0010c@11780 0011a-0012f@9485 0013c-00145@9443 003e7-003fe@9324 0045d-0045e@11780 005e1-005e2@9550 00600-00605@9444 00620-0069f@9551 00700-00717@9444 00802-00809@9969 00821-008a1@9393 00951-00a6c@9545 00a76-00ae1@9546 00aeb-00b08@9624 00b12-00b2f@9804 00b39-00b56@9896 00b60-00b67@9996 00b70-00b7d@10232 00b89-00b8e@10232 00b97-00ba4@10232 00b…
Shell cwd was reset to /w/project
```

</details>

**17:18 Opus**

Inside rooms it's exact. It only hangs when new music is uploaded during a load, because the sound chip's handshake is missing. Reading that part:

**17:18 Runs Bash**

```sh
cd /tmp/s; awk '/^00f81e/{p=1} /^00f890/{p=0} p' dis.txt | cut -c1-40 | paste - - - - ; awk '/^00dc1/{p=1} /^00dcb0/{p=0} p' dis.txt | cut -c1-40 | paste - - - -
```

<details><summary>Result</summary>

```text
<persisted-output>
Output too large (29.9KB). Full output saved to: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tool-results/bqo0sys1o.txt

Preview (first 2KB):
[28 lines of game data left out]
...
</persisted-output>
Shell cwd was reset to /w/project
```

</details>

**17:18 Opus**

The loader protocol is simple (AA BB, then echo, then $FE back to normal). Adding it:

**17:18 Runs Bash**

```sh
cd /tmp/s/f && python3 - <<'E'
p='fast.cpp'; s=open(p).read()
s=s.replace("case 0x2140: if (S.apu_first) { S.apu_first = 0; return S.apu; } return 0x55; } return 0; } }",
"case 0x2140: if (S.apu_mode) { S.cyc += APUW; return S.apu; } if (S.apu_first) { S.apu_first = 0; return S.apu; } return 0x55; case 0x2141: return S.apu_mode ? 0xbb : 0; } return 0; } }")
s=s.replace("u8 mul_a, apu, apu_first,","u8 mul_a, apu, apu_first, apu_mode,").replace("static u8 *covmap;","static u8 *covmap; static int APUW = 420;")
s=s.replace("else if (o == 0x2140) { S.apu = v; S.apu_first = v != 0x55; }","else if (o == 0x2140) { if (S.apu_mode) { S.apu = v; if (v == 0xfe && S.apu_mode == 2) { S.apu_mode = 0; S.apu_first = 0; } S.apu_mode = S.apu_mode ? (v == 0 && S.apu_zero ? 2 : S.apu_mode) : 0; } else if (v == 0xff) { S.apu_mode = 1; S.apu = 0xaa; } else { S.apu = v; S.apu_first = v != 0x55; } }")
s=s.replace("S.apu_mode = S.apu_mode ? (v == 0 && S.apu_zero ? 2 : S.apu_mode) : 0; }","}").replace("v == 0xfe && S.apu_mode == 2","v == 0xfe && S.pc >= 0xf866 && S.pc <= 0xf870")
s=s.replace("API void f_setframe(int c)","API void f_apuw(int c) { APUW = c; }\nAPI void f_setframe(int c)").replace("S.apu_first = 0; dead = 0; S.cyc = 0; }","S.apu_first = 0; S.apu_mode = 0; dead = 0; S.cyc = 0; }")
open(p,'w').write(s)
E
g++ -O3 -march=native -fPIC -shared -std=c++17 -fno-strict-aliasing -w fast.cpp -o libfast.so; cd ..; for a in "780 400" "1160 300" "2720 160" "5480 1000"; do (timeout 60 venv/bin/python cmpf.py /w/lab/new/any.bk2 $a > out/cmp_${a%% *}.txt 2>&1) & done; wait; cut -c1-500 out/cmp_780.txt out/cmp_1160.txt out/cmp_2720.txt out/cmp_5480.txt
```

<details><summary>Result</summary>

```text
import at 780 waiting True 0x857c
lag differs at 861 judge 0 fast 1 cyc 430670
lag differs at 862 judge 0 fast 1 cyc 517052
lag differs at 863 judge 0 fast 1 cyc 346900
lag differs at 864 judge 0 fast 1 cyc 346966
lag differs at 865 judge 0 fast 1 cyc 364682
lag differs at 866 judge 0 fast 1 cyc 346892
frames 400 lag [0, 31] addresses that ever differed 445
00004-00061@863 0006b-0008e@1116 0009b-000a4@866 000b0-000b5@1120 000d0-000d0@1121 000dc-000dd@1145 0012e-0012e@1161 003e6-003fe@832 00600-00605@1120 00620-00633@1120 00700-00717@1120 00821-0089f@866 00951-00978@1120 00a5d-00a6c@1120 00a76-00a77@1120 00a84-00a93@1120 00a9d-00a9e@1120 00aab-00aba@1120 00ac4-00ac5@1120 00ad2-00ae1@1120 00aeb-00aec@1120 00af9-00b08@1120 00b12-00b29@1030 013c3-013de@1…
import at 1160 waiting True 0x9d4b
lag differs at 1274 judge 0 fast 1 cyc 430670
lag differs at 1275 judge 0 fast 1 cyc 517052
lag differs at 1276 judge 0 fast 1 cyc 346906
lag differs at 1277 judge 0 fast 1 cyc 346906
lag differs at 1278 judge 0 fast 1 cyc 346932
lag differs at 1279 judge 0 fast 1 cyc 346900
frames 300 lag [0, 26] addresses that ever differed 181
0000c-00040@1197 00049-0005c@1276 0009b-000a2@1197 003ea-003f9@1244 00821-00837@1280 00853-00877@1280 00893-0089f@1280 01417-01429@1274 0173c-01755@1175 04000-04000@1275 04056-04071@1277 04225-0422f@1278 0456d-04580@1276 08715-08715@1447 09472-09472@1454 095cf-095cf@1455 0972f-09730@1456 09ca9-09caa@1459
import at 2720 waiting True 0x857c
lag differs at 2794 judge 0 fast 1 cyc 430670
lag differs at 2795 judge 0 fast 1 cyc 517052
lag differs at 2796 judge 0 fast 1 cyc 346892
lag differs at 2797 judge 0 fast 1 cyc 346900
lag differs at 2798 judge 0 fast 1 cyc 346912
lag differs at 2799 judge 0 fast 1 cyc 346902
frames 160 lag [0, 18] addresses that ever differed 797
00034-0003a@2807 00047-00047@2807 00055-0005c@2796 0008e-0008e@2808 000a0-000a0@2807 003e8-003f9@2795 00821-00852@2807 00863-0088f@2807 00a78-00a8d@2808 013ec-01405@2794 01412-01633@2720 0173c-0174e@2794 04000-04000@2795 04417-0441e@2798 044f2-044f5@2796 0460d-04614@2799 04904-04908@2800 04c93-04c99@2801 04ec8-04f6e@2797 051c5-051c5@2803 05a39-05a39@2805 05a42-05a42@2805
import at 5480 waiting True 0x9d4b
lag differs at 5877 judge 0 fast 1 cyc 347030
lag differs at 5878 judge 0 fast 1 cyc 347066
lag differs at 5879 judge 0 fast 1 cyc 346888
lag differs at 5880 judge 0 fast 1 cyc 347310
lag differs at 5881 judge 0 fast 1 cyc 347080
lag differs at 5882 judge 0 fast 1 cyc 346902
frames 1000 lag [0, 173] addresses that ever differed 29371
00004-000e3@5514 000f3-000f3@5757 000fd-000fd@5667 0011a-0011e@5636 0012e-0012f@5563 0013b-00144@5616 003e3-003fe@5563 005c6-005c6@5864 00600-00605@5563 00620-0064f@5573 00700-00717@5793 00802-00804@5592 00821-009b0@5573 00a51-00d5c@5591 013ec-01405@5826 01411-01632@5483 0173c-0175d@5484 02000-02b21@5826 03000-03b21@5640 04000-0482c@5827 04836-0497f@5828 04988-0548e@5828 0549a-05a67@5832 05ae8-05a…
Shell cwd was reset to /w/project
```

</details>

**17:19 Opus**

Transitions work now. (My "lag" just also counts frames spent loading.) Next question: over the entire movie, do position, speed, room and everything that matters stay identical?

**17:19 Runs Bash**

```sh
cd /tmp/s; cat > cmpg.py <<'E'
# fast engine alone from frame a to the end against the judge's recording (any.lo.npy): when do game variables differ?
import sys,time; import jd; from fa import *
J=jd.J; a,n=int(sys.argv[1]),int(sys.argv[2]); m=load('/w/lab/new/any.bk2'); lo=np.load('out/any.lo.npy',mmap_mode='r'); jd.init()
for i in range(a): J.j_frame(m[i] if i<len(m) else 0)
import_judge(); V=[0x6e,0x6f,0x70,0x71,0x7f,0x81,0x74,0x82,0x8a,0x8b,0x9b,0x9d,0x9e,0xc3,0x89]; t=time.time(); out=[]; run=0
for i in range(a,min(a+n,len(lo)-1)):
    F.f_frame(m[i] if i<len(m) else 0); d=[hex(v) for v in V if fram[v]!=lo[i+1][v]]
    if d and not run: out.append((i,d[:5]))
    run=bool(d)
print('from',a,'fps',int((i-a)/(time.time()-t)),'breaks',len(out),out[:12],'end 12d',fram[0x12d],'room',hex(fram[0x8a]),hex(fram[0x8b]),'judge',hex(lo[i+1][0x8a]),hex(lo[i+1][0x8b])); sys.stdout.flush(); os._exit(0)
E
for a in "780 11000" "2850 1400" "4600 3500" "8600 3300"; do (timeout 60 venv/bin/python cmpg.py $a 2>&1 | cut -c1-900) & done; wait
```

<details><summary>Result</summary>

```text
from 780 fps 19928 breaks 2 [(866, ['0x9b']), (1161, ['0x89'])] end 12d 0 room 0x0 0x8 judge 0xe 0x2
from 2850 fps 9283 breaks 1 [(3409, ['0x89'])] end 12d 0 room 0xc 0x0 judge 0xc 0x2
from 4600 fps 9731 breaks 1 [(5563, ['0x6e', '0x7f', '0x74', '0x82'])] end 12d 0 room 0xc 0x5 judge 0xc 0x9
from 8600 fps 12402 breaks 2 [(9393, ['0x9b']), (9461, ['0x89'])] end 12d 0 room 0xe 0x0 judge 0x10 0x0
Shell cwd was reset to /w/project
```

</details>

**17:19 Opus thinks**

> Inside the rooms the play is exact apart from load lengths, off by a frame or so, which I'll always defer to the judge on. It runs at 10,000 to 20,000 frames a second per process, against the judge's 430. Next I'm writing the first notes to disk, then the search layer on top.

**17:20 Runs Bash**

```sh
cat > /w/project/snes/NOTES.md <<'E'
# The Addams Family (SNES): notes while working

Started 2026-12-26 10:00 MST. Theirs = TASVideos #3875M, Challenger & EZGames69, any.bk2. Addresses are WRAM, code is bank 00.

## Ground
* **Judge**: libsnes from BizHawk 2.2.1 (waterbox/libsnes, compatibility profile), own frontend that does what LibsnesCore.cs does.
  One movie line = one run to scanline 225 (before the pad is read in vblank); memory is filled by bsnes's own fixed "random" sequence;
  a lag frame is a frame in which no joypad register was read. Their movie: 10,383 lines, reaches the ending with inputs unchanged
  on the first try. Lag frames up to line 12,583: 53. 430 frames/s with the picture on.
* **Clocks of their run**: (a) last input 10,383. (b) the ending starts on frame **11,791** (`$012D` becomes 5, main loop jumps to `$8656`).
* **Fast engine** (`fast.cpp`): own 65816 interpreter that runs only the program: NMI handler, main loop to its WAI, cycles counted.
  Checked against the judge's 128 KB of RAM: in rooms only two bytes of old stack contents differ. Load lengths can differ by a frame, so
  every load is taken from the judge. 10,000 to 20,000 frames/s per process.

## The program (found by disassembling what really ran in both of their movies)
* `$7F` speed, `$81` vertical speed, `$74` state, `$82` skid counter, `$80` skid direction, `$84/$83` speed caps right/left (2,3,4 / -2,-3,-4)
* `$6E`+`$9B` = x (screen + camera), `$70`+`$9D` = y, `$8A` area, `$8B` room, `$8D` door index, `$89` "go through a door", `$5E` "he died, reload"
* `$C3` hearts, `$C6` blink after a hit, `$F2` on ice, `$EE` sword, `$EF` balls, `$012D` = 5 starts the ending
* Room maps: behaviour tiles at `$7E3000 + row*width + column`, tile types at `$0400 + tile`. Same rooms and exits as on the Mega Drive.
* Acceleration (`$C8DF` left, `$C905` right): counter at `$02 + 2*speed` counts down, at zero it is refilled from the next byte and speed changes by one,
  **unless speed equals the cap: only equality is tested**, exactly as Neon found on the Mega Drive. There the counters sit in work RAM at
  `$FFC5DE`; here they are in the zero page, so past the cap the write `DEC $02,x` (x = 2*speed) hits **even zero-page addresses**: `$8A` (area) at
  speed 68, `$5E` (died) at speed 46, `$C2`.. and so on.
* Skid table `$C942` (48 bytes), ice table `$C972` (192 bytes), then code. Same values as on the Mega Drive.
* Out of bounds: when the camera scrolls, `SBC` works on the low byte of `$70` and the borrow is not taken from `$71` (`$C508`..`$C548`): below 0 he moves
  +256 pixels a frame. Rows are 8 bits, so he comes back at the top. That is what their "vertical oob zip" does.
* Outside the map the collision code reads whatever is in RAM. **Solid ice tiles ($4D) exist there in rooms 1.0, 0.0 and 0.1**, at the very start of the game.
E
cd /tmp/s/f && cat > ext.cpp <<'E'
#include "fast.cpp"
#define NF 32
static int nreg = 3; static u32 ro[8] = {0, 0x2000, 0x12000}, rn[8] = {0x2000, 0x2800, 0xc00};
static const u32 HEAD = offsetof(State, ram);
API u32 c_size() { u32 n = HEAD; for (int i = 0; i < nreg; i++) n += rn[i]; return n; }
API void c_regions(const u32 *o, const u32 *n, int c) { nreg = c; for (int i = 0; i < c; i++) ro[i] = o[i], rn[i] = n[i]; }
API void c_save(u8 *p) { memcpy(p, &S, HEAD); p += HEAD; for (int i = 0; i < nreg; i++) { memcpy(p, R + ro[i], rn[i]); p += rn[i]; } }
API void c_load(const u8 *p) { memcpy(&S, p, HEAD); p += HEAD; for (int i = 0; i < nreg; i++) { memcpy(R + ro[i], p, rn[i]); p += rn[i]; } dead = 0; }
static inline int sg16(u32 a) { return (int16_t)(R[a] | R[a + 1] << 8); }
static u32 mix(u32 h, u32 v) { h ^= v; h *= 0x9E3779B1u; return h ^ (h >> 15); }
static int xw[4]; API void c_extra(const int *a) { for (int i = 0; i < 4; i++) xw[i] = a[i]; }
API void c_feat(int32_t *f) {
  f[0] = sg16(0x6e) + sg16(0x9b); f[1] = sg16(0x70) + sg16(0x9d); f[2] = (s8)R[0x7f]; f[3] = (s8)R[0x81]; f[4] = R[0x74]; f[5] = R[0x75]; f[6] = R[0x82]; f[7] = R[0x73];
  f[8] = R[0x8a]; f[9] = R[0x8b]; f[10] = R[0x89]; f[11] = R[0x84]; f[12] = R[0xc3]; f[13] = R[0xc6]; f[14] = sg16(0x6e); f[15] = sg16(0x70);
  u32 h = 1, k = 7; static const u8 key[] = {0x6e,0x6f,0x70,0x71,0x9b,0x9c,0x9d,0x9e,0x7f,0x81,0x74,0x75,0x82,0x80,0x73,0xf2,0x88,0x62,0x6c,0x6d,0x8a,0x8b,0x89,0x02,0x04,0x06,0x08,0x0a,0xc6,0x84,0xc3,0x5e,0x65,0x60};
  for (u8 a : key) h = mix(h, R[a]), k = mix(k ^ 0x1234567, R[a] * 257u); for (int a = 0x0c; a < 0x34; a += 2) k = mix(k, R[a]);
  f[16] = h; f[17] = k; f[18] = R[0xf2]; f[19] = (s8)R[0x80]; f[20] = R[0x62]; f[21] = R[0x5e]; f[22] = R[0x12d]; f[23] = sg16(0x9b); f[24] = sg16(0x9d); f[25] = R[0x60]; f[26] = S.lagged; f[27] = dead;
  for (int i = 0; i < 4; i++) f[28 + i] = R[xw[i]];
}
API void c_expand(const u8 *parent, const u16 *acts, int n, int k, int32_t *feat) { for (int i = 0; i < n; i++) { c_load(parent); for (int j = 0; j < k; j++) f_frame(acts[i]); c_feat(feat + i * NF); dead = 0; } }
API void c_commit(const u8 *p
… 10 more lines
```

<details><summary>Result</summary>

```text
ext.cpp:4:39: error: expected primary-expression before ‘,’ token
    4 | static const u32 HEAD = offsetof(State, ram);
      |                                       ^
ext.cpp:4:41: error: ‘ram’ was not declared in this scope; did you mean ‘rom’?
    4 | static const u32 HEAD = offsetof(State, ram);
      |                                         ^~~
      |                                         rom
ext.cpp:4:25: error: ‘offsetof’ was not declared in this scope
    4 | static const u32 HEAD = offsetof(State, ram);
      |                         ^~~~~~~~
ext.cpp:2:1: note: ‘offsetof’ is defined in header ‘<cstddef>’; this is probably fixable by adding ‘#include <cstddef>’
    1 | #include "fast.cpp"
  +++ |+#include <cstddef>
    2 | #define NF 32
000-001 003-003 006-00d 013-014 017-017 020-023 030-038 040-040 044-045 120-120
Shell cwd was reset to /w/project
```

</details>

**17:20 Opus**

Only a few pages change during play, so a snapshot shrinks from 128 KB to about 17 KB. Building the beam search on it:

**17:21 Runs Bash**

```sh
cd /tmp/s/f && sed -i 's/#include "fast.cpp"/#include <cstddef>\n#include "fast.cpp"/; s/ro\[8\] = {0, 0x2000, 0x12000}, rn\[8\] = {0x2000, 0x2800, 0xc00}/ro[8] = {0, 0x2000, 0x12000}, rn[8] = {0x1800, 0x2800, 0xc00}/' ext.cpp && g++ -O3 -march=native -fPIC -shared -std=c++17 -fno-strict-aliasing -w ext.cpp -o libfast.so && cd /tmp/s && cat > sbeam.py <<'E'
"""Beam search over real states of the fast engine. Workers are forked; compact states live in shared memory, the full machine state of the start is loaded once per search."""
import mmap, os, time, ctypes, sys
import multiprocessing as mp
import numpy as np
from fa import *
NF = 32; CS = F.c_size(); STRIDE = (CS + 63) & ~63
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
            a, b = ctx.Pipe(); p = ctx.Process(target=self._work, args=(b,), daemon=True); p.start(); self.pipes.append(a); self.ps.append(p)
        self.frames = 0
    def _work(self, pipe):
        vp = ctypes.c_void_p; st = ctypes.c_uint64(STRIDE)
        while True:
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
        ctypes.memmove(self.B, full, SZ)
        for p in self.pipes: p.send(('b',))
        for p in self.pipes: p.recv()
        F.f_load(full)
    def expand(self, n, acts, k):
        ch = max(1, n // (self.procs * 4)); q = [list(range(w, n, self.procs)) for w in range(self.procs)]
        for w in range(self.procs): self.pipes[w].send(('e', q[w], list(acts), k, self.P))
        for p in self.pipes: p.recv()
        self.frames += n * len(acts) * k; return self.feat[:n * len(acts)]
    def commit(self, lst, k):
        a = np.array(lst, np.int32).reshape(-1, 3); used = []
        for w in range(self.procs):
            part = a[w::self.procs]
            if len(part): self.pipes[w].send(('c', self.P, self.C, np.ascontiguousarray(part), k)); used.append(w)
        for w in used: self.pipes[w].recv()
        self.P, self.C = self.C, self.P; self.frames += len(a) * k
    def run(self, full, acts, score, goal, maxsteps=300, k=1, width=None, prune=None, bucket=None, starts=None, collect=0, linger=5, verbose=0, check=None, seen_every=6, tmax=None):
        """starts: list of (compact state, inputs) or None (= the full state). Returns [(inputs, features)] of goals, best first, or []"""
        width = width or self.width; self.base(full); starts = starts or [(csave(), ())]
        for i, (b, _) in enumerate(starts): ctypes.memmove(self.P + i * STRIDE, b, CS)
        hist = [tuple(h) for _, h in starts]; n = len(starts); na = len(acts); back = []; found = []; left = None; seen = set(); t0 = time.time(); ks = set(); self.last = None
        def path(c):
            p = [(c // na, c % na)]; q = c // na
            for bp, ba in reversed(back): p.append((int(bp[q]), int(ba[q]))); q = int(bp[q])
            return hist[p[-1][0]] + tuple(acts[a] for _, a in reversed(p) for _ in range(k))
… 65 more lines
```

<details><summary>Result (failed)</summary>

```text
Exit code 134
  step 0 n 7 best -384 x 182 y 396 v 0,-4 st 1 3748 fps
  step 20 n 1500 best -263 x 255 y 348 v 2,-4 st 1 101464 fps
  step 40 n 1500 best -160 x 330 y 320 v 1,0 st 0 100768 fps
0 101759.37336101309
[183 400  -1   0   0   0  14  64   0   0   0   2   2   0 104 160]
/bin/bash: line 125:  9498 Aborted                    timeout 60 venv/bin/python t1.py
```

</details>

**17:21 Opus**

**100,000 frames a second** with six processes. Now a map of what lies outside the hall, as the collision code would see it:

**17:21 Runs Bash**

```sh
cd /tmp/s; cat > gmap.py <<'E'
import sys; from fa import *; from st import snap
def grid(w,rows,base=0x3000):
    t=fram[base:base+w*rows].reshape(rows,w); ty=fram[0x400:0x500]; out=[]
    for y in range(rows):
        s=''
        for x in range(w):
            c=int(t[y,x]); k=int(ty[c])
            s+= 'I' if c==0x4d else 'U' if 0x18<=c<0x20 else 'W' if 0x20<=c<0x28 else 'v' if c in(0x28,0x29) else '^' if c==0x12 else 'c' if c==0x7c else '.' if k==0 else '#' if k==2 else '-' if k==1 else '/' if k>=0x80 else {5:'L',6:'H',7:'l',8:'s',9:'9',10:'S',11:'b',12:'c'}.get(k,'?')
        out.append(s)
    return out
if __name__=='__main__':
    fr=int(sys.argv[1]); a,b=int(sys.argv[2]),int(sys.argv[3]); s=snap('/w/lab/new/any.bk2',[fr]); fload(s[fr]); w=int(fram[0x93]); g=grid(w,256); print('room',hex(fram[0x8a]),hex(fram[0x8b]),'w',w,'cam rows',fram[0x97],fram[0x99],'cols',fram[0x96],fram[0x98])
    blank=0
    for y in range(a,b):
        if set(g[y])<={'.'}: blank+=1; continue
        if blank: print('   ...',blank,'empty rows'); blank=0
        print(f'{y:3d} {g[y]}')
    if blank: print('   ...',blank,'empty rows')
E
timeout 60 venv/bin/python gmap.py 758 0 256 2>&1 | grep -v abort
```

<details><summary>Result</summary>

```text
room 0x0 0x0 w 25 cam rows 0 15 cols 0 9
  0 #########################
  1 #.......................#
  2 #.......................#
  3 #.......................#
  4 #.......................#
  5 #.......................#
  6 #...........U...........#
  7 #.........c---c.........#
  8 #........c.....c........#
  9 #.......c.......c.......#
[8 lines of game data left out]
 18 #........c.....c........#
 19 #.......c.......c.......#
[9 lines of game data left out]
   ... 135 empty rows
164 ................^........
165 .....................^...
166 ..........W..............
167 .^...W...................
168 ......^..................
169 ./........UUU..W.........
170 .................WWW.....
171 ..I.............W......#v
172 v..../W.I#..........#....
173 ......-c......I#.........
174 ...#.../.W...//#/...I#...
175 ...........#.........//..
176 .I#..U.............#.....
177 ..--...I#..UW............
178 ..#....//////##..UWU.....
179 ..........####.#s9b....UW
180 UW...#................S..
181 ....UUW/.................
182 ..#....b...WW/....#......
183 ..................U//W...
184 .........W......######//.
185 .//....................##
186 ####...///....#..........
187 ....########/////.W......
… 54 more lines
```

</details>

**17:22 Opus**

The garbage is rich: ice (I), up-doors (U), touch-doors (W), all in rows 164–190. Now I need every way his height can change, to see how to get down there without the shoes. Reading the floor code:

**17:22 Runs Bash**

```sh
cd /tmp/s; awk '/^00b9f6/{p=1} /^00badb/{p=0} p' dis.txt | cut -c1-34 | paste - - - - -; echo; awk '/^00b8a8/{p=1} /^00b996/{p=0} p' dis.txt | cut -c1-34 | paste - - - - -
```

<details><summary>Result</summary>

```text
<persisted-output>
Output too large (105.9KB). Full output saved to: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tool-results/bl48zgbvt.txt

Preview (first 2KB):
[21 lines of game data left out]
...
</persisted-output>
Shell cwd was reset to /w/project
```

</details>

**17:22 Runs Bash**

```sh
cd /tmp/s; awk '/^00b4[4-9a-f]/{p=1} /^00b7ce/{p=0} p' dis.txt | cut -c1-34 | paste - - - - -
```

<details><summary>Result</summary>

```text
[103 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**17:22 Opus thinks**

> The floor code matches the Mega Drive version apart from two differences: partial single-byte height updates (the cause of the 256-pixel teleport) and a flat −16 push when the centre sits inside a solid tile. Next I'll trace the first real zip, in the Music Room and Chain Room.

**17:22 Runs Bash**

```sh
cd /tmp/s; sed -i 's/^print()/print(flush=True); import os; os._exit(0)/' tr.py; venv/bin/python tr.py any 1636 1706 2 | sed 's/ | /\n/g' | cut -c1-110; echo; venv/bin/python tr.py any 1985 2006 1 | sed 's/ | /\n/g' | cut -c1-110
```

<details><summary>Result</summary>

```text
1636 R x170(10.6) y144(9.0) sy144 v4,0 st0 sk38 f2:0 col11 row9 rm6.6 c8,16,24
1638 R x178(11.1) y144(9.0) sy144 v4,0 st0 sk38 f2:0 col12 row9 rm6.6 c8,16,24
1640 RB x186(11.6) y144(9.0) sy144 v4,0 st1 sk38 f2:0 col12 row9 rm6.6 c8,16,24
1642 RB x194(12.1) y136(8.5) sy136 v4,-4 st1 sk38 f2:0 col13 row8 rm6.6 c8,16,24
1644 RB x202(12.6) y128(8.0) sy128 v4,-4 st1 sk38 f2:0 col13 row8 rm6.6 c8,16,24
1646 R x210(13.1) y122(7.6) sy122 v4,-3 st2 sk38 f2:0 col14 row7 rm6.6 c8,16,24
1648 R x218(13.6) y117(7.3) sy117 v4,-2 st2 sk38 f2:0 col14 row7 rm6.6 c8,16,24
1650 R x226(14.1) y113(7.1) sy113 v4,-2 st2 sk38 f2:0 col15 row7 rm6.6 c8,16,24
1652 R x234(14.6) y110(6.9) sy110 v4,-1 st2 sk38 f2:0 col15 row7 rm6.6 c8,16,24
1654 R x242(15.1) y109(6.8) sy109 v4,0 st2 sk38 f2:0 col16 row6 rm6.6 c8,16,24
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


1985 RB x350(21.9) y488(30.5) sy96 v4,-4 st1 sk38 f2:0 col23 row30 rm4.0 c8,16,24
1986 RB x354(22.1) y484(30.2) sy96 v4,-4 st1 sk38 f2:0 col23 row30 rm4.0 c8,16,24
1987 RB x358(22.4) y480(30.0) sy96 v4,-4 st1 sk38 f2:0 col23 row30 rm4.0 c8,16,24
… 19 more lines
```

</details>

**17:23 Opus thinks**

> Frame ~950's shoes are the entry ticket, and the conservatory ice after it is garbage. Next I'll test with pokes whether setting the area byte to $0E and the "died" flag really drops him in the last area, before building the front half.

**17:23 Runs Bash**

```sh
cd /tmp/s; cat > warp.py <<'E'
import sys; from jd import *
import multiprocessing as mp
m=load('/w/lab/new/any.bk2')
def go(c):
    a,r,d,five=c; W=wram(); W[0x8a]=a; W[0x8b]=r; W[0x8d]=d
    if five: W[0x5e]=0xff
    ev=[]; prev=None
    for i in range(700):
        J.j_frame(mask('S') if (i%4<2 and i<420) else 0); cur=(hex(W[0x8a]),hex(W[0x8b]),int(W[0x89]),int(W[0xb4]),int(W[0x5e]!=0),int(W[0x74]))
        if cur!=prev: ev.append((i,)+cur); prev=cur
    x=int(W[0x6e])+int(W[0x9b])+256*(int(W[0x9c])+int(W[0x6f])); return c,ev[:9],x,int(W[0xac]),int(W[0xc3]),int(W[0x84]),picture()
if __name__=='__main__':
    init(); J.j_want(1,0)
    for i in range(1085): J.j_frame(m[i])
    W=wram(); print('at',W[0x8a],W[0x8b],'cap',W[0x84],'door',W[0x8d])
    with mp.get_context('fork').Pool(4) as p: R=p.map(go,[(14,1,7,1),(14,0,7,1),(14,2,7,1),(12,9,7,1)],chunksize=1)
    for k,r in enumerate(R): print(r[:-1]); png(f'out/warp{k}.png',r[-1])
    sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python warp.py; cd out && montage warp0.png warp1.png warp2.png warp3.png -tile 4x1 -geometry +4+4 warps.png
```

**17:23 Runs Read**

```text
{
 "file_path": "/tmp/s/out/warps.png"
}
```

<details><summary>Result</summary>

```text
at 0 8 cap 3 door 6
((14, 1, 7, 1), [(0, '0xe', '0x1', 1, 1, 1, 0), (24, '0xe', '0x1', 1, 0, 1, 0), (100, '0xe', '0x1', 2, 0, 1, 0), (143, '0xe', '0x1', 0, 0, 1, 0), (195, '0xe', '0x1', 0, 0, 0, 0), (255, '0xe', '0x1', 0, 1, 0, 0)], 65528, 5, 2, 3)
((14, 0, 7, 1), [(0, '0xe', '0x0', 1, 1, 1, 0), (24, '0xe', '0x0', 1, 0, 1, 0), (100, '0xe', '0x0', 2, 0, 1, 0), (143, '0xe', '0x0', 0, 0, 1, 0), (195, '0xe', '0x0', 0, 0, 0, 0), (252, '0xe', '0x0', 0, 1, 0, 0), (277, '0xe', '0x0', 0, 1, 0, 2)], 4091, 5, 2, 3)
((14, 2, 7, 1), [(0, '0xe', '0x2', 1, 1, 1, 0), (24, '0xe', '0x2', 1, 0, 1, 0), (100, '0xe', '0x2', 2, 0, 1, 0), (143, '0xe', '0x2', 0, 0, 1, 0), (195, '0xe', '0x2', 0, 0, 0, 0), (262, '0xe', '0x2', 0, 1, 0, 0), (287, '0xe', '0x2', 0, 1, 0, 2), (328, '0xe', '0x2', 0, 1, 0, 0)], 4091, 5, 2, 3)
((12, 9, 7, 1), [(0, '0xc', '0x9', 1, 1, 1, 0), (24, '0xc', '0x9', 1, 0, 1, 0), (122, '0xc', '0x9', 2, 0, 1, 0), (165, '0xc', '0x9', 0, 0, 1, 0), (242, '0xc', '0x9', 0, 0, 0, 0), (326, '0xc', '0x9', 0, 1, 0, 0)], 65528, 5, 2, 3)
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**17:23 Opus thinks**

> The warp works: with the area byte at $0E and the "died" flag set, the game loads the Vault, Treasury or Judge's room from the first minute. Next I need to produce that write with the pad, so I'm examining the conservatory's surroundings.

**17:23 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python gmap.py 1079 0 256 2>&1 | grep -v abort | cut -c1-60; timeout 60 venv/bin/python gmap.py 1078 0 1 | head -1
```

<details><summary>Result</summary>

```text
room 0x0 0x8 w 43 cam rows 0 5 cols 0 27
  0 ###########################################
  1 #.........................................#
  2 #.........................................#
  3 #.........................................#
  4 #.........................................#
  5 #.........................................#
  6 #....................U....................#
  7 #..................c---c..................#
  8 #.................c.....c.................#
  9 #................c.......c................#
[8 lines of game data left out]
 18 ###########################################
   ... 76 empty rows
 95 ...........U.HL..W.........c...............
 96 .U..U.HL.....W..........U.HL.c.......c..U..
 97 .....#......#..U...............#.c.........
 98 ..U....#..#..U.#.........#L.....W...c......
 99 .c....W....#.......U....#....#..U....#....U
100 .U............#.......##...U........U.HL...
101 .#............U.......#.....U........U.HLU.
102 HL..W.........c................U..U.HL.....
103 W..........U.HL..U......c..U.......#......#
104 ..U...............#.c...........U.......#..
105 U.#.........#L.....W...c.......c....W....#.
106 ......U....#.......U....#....U.U...........
107 .#.......##...U........U.HL....#...........
108 .U.......#.....U.......W....U.HL..W........
109 .c................U..U.HL.....W..........U.
110 HL..#......c..U.......#......#..U..........
111 .....#.c...........U.......#..U.#.........#
112 L.....W...c.......c....W....#.......U....#.
113 ..c...U....#....U.U............#.......##..
114 .U........U.HL....#....#.......U.......#...
115 ..U......U.....U.HL..W.........c...........
116 ..U..U..U.HL.....W..........U.HL.#.......c.
117 .U.......#......#..U...............#.c.....
118 ......U.....#.#..U.#.........#L.....W...c..
119 ......#..W.......W..........U.HL.#.......c.
120 .U.......#..................U.#.........#L.
… 134 more lines
```

</details>

**17:24 Opus thinks**

> Lots of junk sprites there too, so I need to check whether speed 68 is actually reachable. Each step up depends on the counter at $02 + 2·speed running down to zero, so I'm looking at which bytes in the conservatory hold those counters and which get rewritten every frame.

**17:24 Runs Bash**

```sh
cd /tmp/s; cat > zp.py <<'E'
import sys; import jd; from fa import *; from st import snap
fr,n=int(sys.argv[1]),int(sys.argv[2]); s=snap('/w/lab/new/any.bk2',[fr]); m=load('/w/lab/new/any.bk2'); fload(s[fr]); v=[]
for i in range(n): F.f_frame(m[fr+i]); v.append(fram[:0x104].copy())
v=np.array(v)
# which bytes does the program write every frame? poke a value and see whether it survives a frame
fload(s[fr]); 
for i in range(6): F.f_frame(m[fr+i])
b=fsave(); rew=set()
for a in range(0x0c,0x104,2):
    fload(b); o=int(fram[a]); fram[a]=(o+0x55)&255; F.f_frame(m[fr+6]); 
    if fram[a]!=(o+0x55)&255: rew.add(a)
print('speed:addr value(min-max) reload byte, * = rewritten each frame')
print('  '.join(f"{(a-2)//2}:{a:02x}={v[:,a].min():02x}-{v[:,a].max():02x}/{v[0,a+1]:02x}{'*' if a in rew else ''}" for a in range(0x0c,0x104,2)))
sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python zp.py 1163 60
```

<details><summary>Result</summary>

```text
speed:addr value(min-max) reload byte, * = rewritten each frame
5:0c=00-31/00*  6:0e=00-00/00*  7:10=00-31/00*  8:12=00-31/00*  9:14=00-31/00*  10:16=00-30/00*  11:18=00-31/30*  12:1a=00-31/30*  13:1c=00-31/00*  14:1e=00-31/00*  15:20=00-0c/00*  16:22=00-00/00*  17:24=00-0c/00*  18:26=00-0c/00*  19:28=00-0c/00*  20:2a=00-01/00*  21:2c=00-0c/01*  22:2e=00-0c/01*  23:30=00-0c/00*  24:32=00-0c/00*  25:34=32-8e/00*  26:36=0e-0e/00*  27:38=22-64/21*  28:3a=03-03/08…
Shell cwd was reset to /w/project
```

</details>

**17:26 Opus thinks**

> Speed 68 and 46 are unreachable on the SNES, since the needed writes land on the wrong addresses. Doors in the garbage data skip the opening animation, so I'm building an explorer that searches for reachable places to land.

**17:27 Runs Bash**

```sh
cat >> /w/project/snes/NOTES.md <<'E'

## Neon's ice overflow on the SNES: half there, and not enough (checked 10:40)
* The holes exist: equality-only caps, skid table read past its end, write indexed by speed, walk-through doors keep speed and skid counter.
* Poking area `$8A`=`$0E` and `$5E`=`$FF` in the conservatory does load the Vault, Treasury or the Judge's room. So the *target* is right.
* But `$82` is one byte: at most 222 on ice and 246 on normal floor. The speeds that can be read out are 1 to 4, 48, 58, 87, 96. From there speed only
  steps up when the byte at `$02+2*speed` counts to zero, and `$78` (sprite pointer), `$86` (pad), `$C2` are rewritten every frame. So speed 68 (`$8A`)
  and 46 (`$5E`) are out of reach. Reachable writes are `$62` (platform flag), `$76`, `$B0`, `$C2`: nothing worth having.
* Ice only gives more than the cap with 2 or 3 as cap (one pair of shoes or none), since the table's largest value is 4.
E
cd /tmp/s; cat > explore.py <<'E'
"""Breadth-first exploration by place: which places can he reach, how soon, and which of them are doors? Keeps the first arrivals per (8x8 cell, speed, state)."""
import sys, time; from sbeam import *
class Explorer:
    def __init__(self, cap=6000, nact=14, procs=7): self.bm = Beam(cap, nact, procs); self.cap = cap
    def run(self, full, acts, target=None, maxf=300, k=2, seed=0, tmax=100, prune=None, quiet=False, prefer=None, cellcap=3, goals=1):
        bm = self.bm; bm.base(full); F.f_load(full); r0 = int(fram[0x8a]) << 4 | int(fram[0x8b]); start = csave(); ctypes.memmove(bm.P, start, CS); n = 1; na = len(acts); back = []; seen = set(); coarse = {}; rng = np.random.default_rng(seed); t0 = time.time(); out = []; exits = {}
        def path(c):
            p = [c % na]; q = c // na
            for bp, ba in reversed(back): p.append(int(ba[q])); q = int(bp[q])
            return tuple(acts[a] for a in reversed(p) for _ in range(k))
        for step in range(maxf // k):
            f = bm.expand(n, acts, k); rm = f[:, 8] << 4 | f[:, 9]; ok = f[:, 27] == 0; door = ok & ((f[:, 10] != 0) | (rm != r0))
            for c in np.nonzero(door)[0]:
                key = (int(rm[c]), int(f[c, 10]))
                if exits.setdefault(key, 0) < 4: exits[key] += 1; out.append(((step + 1) * k, key, path(int(c)), f[c].copy())); quiet or exits[key] > 1 or print(f'  exit to {key[0]:x} type {key[1]} after {(step+1)*k} frames at x {f[c,0]} y {f[c,1]}  ({time.time()-t0:.0f}s, {len(coarse)} places)', flush=True)
            if target is not None and exits.get(target, 0) >= goals: break
            good = ok & ~door & (f[:, 4] != 15) & (f[:, 21] == 0)
            if prune is not None: good &= ~prune(f)
            idx = np.nonzero(good)[0]; g = f[idx]; key = (((g[:, 0].astype(np.int64) >> 3) & 0xffff) << 40) | (((g[:, 1].astype(np.int64) >> 3) & 0xffff) << 24) | ((g[:, 2] & 0xff) << 16) | (((g[:, 3] + 16) >> 1 & 31) << 8) | ((g[:, 4] & 15) << 4) | (g[:, 18] != 0) << 3 | (g[:, 7] != 0) << 2 | (g[:, 13] != 0) << 1
            _, u = np.unique(key, return_index=True); idx, key, g = idx[u], key[u], g[u]; new = np.array([int(q) not in seen for q in key], bool) if len(key) else np.zeros(0, bool); idx, key, g = idx[new], key[new], g[new]
            if not len(idx): quiet or print('  nothing new at', (step + 1) * k); break
            cc = ((g[:, 0] >> 4).astype(np.int64) & 0xfff) << 12 | ((g[:, 1] >> 4) & 0xfff); cnt = np.array([coarse.get(int(q), 0) for q in cc])
            if len(idx) > self.cap:
                pr = cnt + rng.random(len(idx)) * 3; 
                if prefer is not None: pr = pr - prefer(g)
                o = np.argsort(pr, kind='stable')[:self.cap]; idx, key, cc = idx[o], key[o], cc[o]
            seen.update(int(q) for q in key)
            for q in cc: coarse[int(q)] = coarse.get(int(q), 0) + 1
            bm.commit([(i, int(c) // na, acts[int(c) % na]) for i, c in enumerate(idx)], k); back.append((idx // na, idx % na)); n = len(idx)
            if time.time() - t0 > tmax: quiet or print('  out of time at', (step + 1) * k); break
        self.coarse = coarse; self.steps = (step + 1) * k; quiet or print(f'  {len(coarse)} places in {(step+1)*k} frames, {time.time()-t0:.0f}s, {bm.frames/(time.time()-t0):.0f} fps so far', flush=True); return out
E
cat > ex1.py <<'E'
import pickle; from explore import *; from st import snap
fr=int(sys.argv[1]); s=snap('/w/lab/new/any.bk2',[fr]); X=Explorer(int(sys.argv[4]) if len(sys.argv)>4 else 5000,14,7); A=[mask(a) for a in ('R','L','.','RB','LB','B','LR','LRB','D','U','l')]
r=X.run(s[fr],A,maxf=int(sys.argv[2]),k=2,tmax=float(sys.argv[3])); pickle.dump((r,X.coarse),open(f'out/ex_{fr}.pkl','wb')); ys=[(q&0xfff) for q in X.coarse]; print('rows reached',min(ys),max(ys)); X.bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 90 venv/bin/python ex1.py 3435 260 70
```

<details><summary>Result</summary>

```text
  exit to 44 type 1 after 2 frames at x 74 y 112  (0s, 0 places)
  exit to c1 type 1 after 258 frames at x 1057 y 160  (33s, 573 places)
  586 places in 260 frames, 34s, 74804 fps so far
rows reached 0 10
Shell cwd was reset to /w/project
```

</details>

**17:27 Opus**

The explorer works, but an 8-pixel grid is too coarse for clips that need the exact pixel. The terrain at the start of the Caves:

**17:27 Runs Bash**

```sh
cd /tmp/s; cat > g2.py <<'E'
from gmap import *
fr=int(sys.argv[1]); a,b,c0,c1=map(int,sys.argv[2:6]); s=snap('/w/lab/new/any.bk2',[fr]); fload(s[fr]); w=int(fram[0x93]); rows=(0x10000-0x3000)//w; g=grid(w,min(rows,256)); print(f'room {fram[0x8a]:x}.{fram[0x8b]:x} w {w} pos',pos(),'cam rows',fram[0x97],fram[0x99],'cols',fram[0x96],fram[0x98],'exits',[f'{x:02x}' for x in fram[0x1411:0x1419]])
for y in range(a,min(b,len(g))): print(f'{y:3d} {g[y][c0:c1]}')
E
timeout 60 venv/bin/python g2.py 3435 0 40 0 110
```

<details><summary>Result (failed)</summary>

```text
Exit code 134
room c.0 w 200 pos (74, 112) cam rows 0 0 cols 0 184 exits ['44', 'c2', '00', '00', '00', '00', '00', 'c1']
  0 ##############################################################################################################
  1 #####....#..........#.####..##..#.......#.####..#..#...#...#.###..#.......#.####..........#.####..##..........
  2 ###.#.................#.#.................#.#................#..............#.##............#.#...............
  3 ###...........................................................................................................
  4 ###...........................................................................................................
  5 ###............................................................................//-//.//-//....................
  6 ###........................................//-/........//-//................../.....-...../...................
  7 ###..........................................//-/.........../..//-//-/......./............./..................
  8 ###..U.............................../#..........//.........../......./.......................................
  9 ########//........//###......//#//.//##............/........//.........//............../#............//##/....
[8 lines of game data left out]
 18 ..............................................................................................................
 19 ..............................................................................................................
[20 lines of game data left out]
/bin/bash: line 6:  9849 Aborted                    timeout 60 venv/bin/python g2.py 3435 0 40 0 110
```

</details>

**17:28 Opus thinks**

> Seven empty rows sit below the floor and a dense band of doors lies beneath; I'm checking what's above the ceiling, reached by a zip up the left wall beside the entrance.

**17:28 Runs Bash**

```sh
cd /tmp/s; cat > g3.py <<'E'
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
E
timeout 60 venv/bin/python g3.py 3435 -24 2 0 130; timeout 60 venv/bin/python g3.py 3435 19 26 0 130
```

<details><summary>Result</summary>

```text
room c.0 w 200 exits ['44', 'c2', '00', '00', '00', '00', '00', 'c1']
 -24 ..................................................................................................................................
 -23 ..................................................................................................................................
 -22 ..................................................................................................................................
 -21 ........................................................................................................#//-//.///.../././../.././
 -20 ..//.../././../.././../.../././../.././..//.../././.../././../.../././../.././../.../././../.././..///////--/#//./^./^.^#^#./#/./.
 -19 .#//^./^.^#^#./#/....#/^./^.^#^#./#/./..#//^./^.^#/^./^.^#^#./^./^.^#^#./#/./..#/^./^.^#^#./#/./..#/../-../#/...#..#../.../#.//./^
 -18 /#...#../.../#.//./^/#..#../.../#.//./^/#...#../....#../.../#..#../.../#.//./^/#..#../.../#.//./^/#^..////.#.................../^.
 -17 ................./................../^...................................../^................./^....///////.......................
 -16 ...................??..#............................................................................./////........................
 -15 .................../////............................................................................../////.......................
 -14 ................///.//#/./............................................................................//./........................
 -13 ................//#.??#/..--........................................................................../..//.......................
 -12 ...................?..#...#/I./......................................#..................................///......#................
 -11 .....??........../#.......#/.....#.................//.............////.........??.....................//////./////........../?/...
 -10 .....//...........#........../?../..............//.//......./.....//./--......./#/--...#.........../.-/#///#/./#.//....??///../...
  -9 ..../.....??................////.I/........#.??///.//#.??///.#....///////.#.??/##//.////.....??///./--/////#.////./--..////#///?./
  -8 ....//....////--..////./..//.//#.//--.....././///#/.//.///////..../..//#/././//////.I/#./--..//././///./##/#//--//./////.//#//#...
  -7 ///./#//..-./#///././#////../.#?#/#../.-I.////./////////.///////////.-.//.///./#//?/////.-////./.-///#./..........................
  -6 ..................................................................................................................................
  -5 ..................................................................................................................................
  -4 ..................................................................................................................................
  -3 ..................................................................................................................................
  -2 ..................................................................................................................................
  -1 ..................................................................................................................................
   0 ##################################################################################################################################
   1 #####....#..........#.###
…
```

</details>

**17:29 Opus thinks**

> The program shows that only the vertically scrolling caves (c.2, c.3, c.5 and c.a) can be broken open this way, since the teleport needs vertical scrolling. I'm walking c.3 and c.a in full next, checking whether he is inside rock or outside the map.

**17:29 Runs Bash**

```sh
cd /tmp/s/f && python3 - <<'E'
p='ext.cpp'; s=open(p).read()
s=s.replace("for (int i = 0; i < 4; i++) f[28 + i] = R[xw[i]];","""int w = R[0x93]; auto tile = [&](int px, int py) { int col = px >> 4, row = py >> 4; return (int)R[(0x3000 + (row & 0xff) * w + (row >= 4096 / 16 ? 0 : 0) + col) & 0xffff]; };
  auto tl = [&](int px, int py) { int col = px >> 4, row = py >> 4; if (row >= 0) row &= 255; return (int)R[(0x3000 + row * w + col) & 0xffff]; };
  f[28] = R[0x400 + tl(f[0] + 16, f[1] + 16)]; f[29] = tl(f[0] + 15, f[1] + 31); f[30] = R[0x400 + tl(f[0] + 16, f[1] + 33)]; f[31] = R[xw[3]];""").replace("int w = R[0x93]; auto tile","int w = R[0x93]; auto tile0")
open(p,'w').write(s)
E
g++ -O3 -march=native -fPIC -shared -std=c++17 -fno-strict-aliasing -w ext.cpp -o libfast.so; cd ..; python3 - <<'E'
p='explore.py'; s=open(p).read()
s=s.replace("idx = np.nonzero(good)[0]; g = f[idx]; key = (((g[:, 0].astype(np.int64) >> 3) & 0xffff) << 40)","idx = np.nonzero(good)[0]; g = f[idx]; fine = (g[:, 28] == 2) | (g[:, 1] < 0) | (g[:, 1] > self.h * 16); xq = np.where(fine | (np.abs(g[:, 0] - x0) < near), g[:, 0], g[:, 0] >> 3 << 3); key = ((xq.astype(np.int64) & 0xffff) << 40)")
s=s.replace("(((g[:, 1].astype(np.int64) >> 3) & 0xffff) << 24)","((np.where(np.abs(g[:, 0] - x0) < near, g[:, 1], g[:, 1] >> 3 << 3).astype(np.int64) & 0xffff) << 24)")
s=s.replace("cellcap=3, goals=1):","near=0, goals=1):").replace("start = csave();","start = csave(); x0 = pos()[0]; self.h = int(fram[0x95]) if fram[0x95] else 14;")
s=s.replace("pr = cnt + rng.random(len(idx)) * 3;","pr = cnt * 0.5 + rng.random(len(idx)) * 6 - 40 * (g[:, 28] == 2) - 60 * (g[:, 1] > self.h * 16) - 30 * (g[:, 1] < -40);")
open(p,'w').write(s)
E
cat > ex2.py <<'E'
import pickle; from explore import *; from st import snap
fr=int(sys.argv[1]); near=int(sys.argv[4]); s=snap('/w/lab/new/any.bk2',[fr]); X=Explorer(6000,14,7); A=[mask(a) for a in ('R','L','.','RB','LB','B','LR','LRB','D','U','l','DR','DL')]
r=X.run(s[fr],A,maxf=int(sys.argv[2]),k=int(sys.argv[5]),tmax=float(sys.argv[3]),near=near); pickle.dump((r,X.coarse),open(f'out/ex_{fr}.pkl','wb')); ys=[(q&0xfff) for q in X.coarse]; xs=[q>>12 for q in X.coarse]; print('rows reached',sorted(set(ys))[:3],'..',sorted(set(ys))[-12:],'cols',min(xs),max(xs)); X.bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 90 venv/bin/python g3.py 4557 -8 1 0 70 | head -3; timeout 75 venv/bin/python ex2.py 4557 140 60 70 1
```

<details><summary>Result</summary>

```text
room c.3 w 200 exits ['c2', 'c5', '00', '00', '00', '00', '00', 'c4']
  -8 ?/#/////..........//////#///.#........//.//.....//.......#////#I./....
  -7 ?/././...........././/////////....//.---///--...//########/.////./####
  exit to c2 type 1 after 1 frames at x 72 y 128  (0s, 0 places)
  nothing new at 98
  53 places in 98 frames, 25s, 85288 fps so far
rows reached [3, 4, 5] .. [3, 4, 5, 6, 7, 8] cols 2 10
Shell cwd was reset to /w/project
```

</details>

**17:30 Opus**

The explorer threw away states that only differed in how far he'd accelerated, so he never reached full speed. Adding the current acceleration counter to the key:

**17:30 Runs Bash**

```sh
cd /tmp/s/f && sed -i 's/f\[31\] = R\[xw\[3\]\];/{ int v = (s8)R[0x7f]; if (v < 0) v = -v; f[31] = v < 4 ? R[2 + 2 * v] : 0; }/' ext.cpp && g++ -O3 -march=native -fPIC -shared -std=c++17 -fno-strict-aliasing -w ext.cpp -o libfast.so; cd ..; sed -i 's/| (g\[:, 13\] != 0) << 1$/| (g[:, 13] != 0) << 1 | ((g[:, 31] \& 31).astype(np.int64) >> 1) << 56/' explore.py; grep -c "<< 56" explore.py; (timeout …
```

<details><summary>Result</summary>

```text
1
  exit to c2 type 1 after 1 frames at x 72 y 128  (0s, 0 places)
  out of time at 67
  90 places in 67 frames, 76s, 63346 fps so far
[1 line of game data left out]
Shell cwd was reset to /w/project
```

</details>

**17:32 Opus thinks**

> Checking each candidate room by hand is slow when I can't see, so I'll review room c.3 and the others for the entrance wall, camera, and door positions.

**17:32 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python g3.py 4557 0 34 0 100; venv/bin/python - <<'E'
import numpy as np,os
lo=np.load('/tmp/s/out/any.lo.npy',mmap_mode='r')
for i in (4557,8567,4305,5483): r=lo[i]; print(i,'sy',r[0x70],r[0x71],'cam y',r[0x9d],r[0x9e],'rows',r[0x97],r[0x99],'counters',r[4],r[6],r[8],'v',r[0x7f],'sk',r[0x82])
E
```

<details><summary>Result</summary>

```text
room c.3 w 200 exits ['c2', 'c5', '00', '00', '00', '00', '00', 'c4']
   0 ####################################################################################################
   1 ##########################......##......#.##.#...............................................##.###.
   2 #######..............####...........................................................................
   3 ###..#...............####....7......................................................................
   4 ###...................###//----//-----//....#.....//--//.//-----//-//.//--#/../-----//..............
   5 ###...................................../......./-......-............-......--........-//-//........
   6 ###......................................//...//................................................../#
   7 ###........................................---................................................./####
   8 ###.........................................................................................../#####
   9 ###/.0......................................................................................//######
[8 lines of game data left out]
  18 ....................................................................................................
  19 ....................................................................................................
[10 lines of game data left out]
  30 ..#........0..a........a/-.43.......7.7.........................................da##.............-..
  31 .......................................................................././..............6..........
  32 ..L.6...a.....#...L........./..?a............#..a..../.......?....H...#...../.......v#?a0.../...a...
  33 ..............7.7./././........./././....#..........................................................
4557 sy 112 0 cam y 16 0 rows 1 1 counters 8 16 3 v 255 sk 14
8567 sy 80 0 cam y 0 0 rows 0 7 counters 8 16 24 v 1 sk 14
4305 sy 96 0 cam y 16 0 rows 0 51 counters 8 16 24 v 1 sk 14
5483 sy 96 0 cam y 16 0 rows 0 136 counters 8 16 21 v 1 sk 14
Shell cwd was reset to /w/project
```

</details>

**17:33 Opus thinks**

> Camera c.3 is also fixed, so for the teleport only c.2, c.5 and c.a remain among the caves. I'm walking the Gondola (c.a) in full, 756 frames, and mapping its entrance and what the teleport would reach.

**17:33 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python g3.py 8567 0 70 0 72; timeout 60 venv/bin/python g3.py 8567 0 21 150 193
```

<details><summary>Result</summary>

```text
room c.a w 193 exits ['c9', 'e0', '00', '00', '00', '00', '00', '00']
   0 ########################################################################
   1 ####..................#######..............###................#######...
   2 ####....................#####..............#.#..................#####...
   3 ###.....................####....................................####....
   4 ##......................###.....................................#.#.....
   5 ##......................................................................
   6 ##..0...................................................................
   7 #######.................................................................
   8 ########................................................................
   9 #########...............................................................
[8 lines of game data left out]
  18 ###########.....##..........#########......####.........###......######.
  19 ###########....####......############....#########......######.#########
[20 lines of game data left out]
  40 .0#.-.......#.-........../#/#..../?.-.......L.0.........#.//....//..-...
  41 ...........//..........................................aa...............
  42 ........................................................................
  43 ../.#................../.../....1........55////..........#....#.........
  44 .#.......a...#..0...........-//#7.............-.0...#.a#.-./.......##.-.
  45 ........a.-./.0/0/4.....##...?.-...?./.d.0...........#.ca..40#.-.......#
  46 ...................1#.../.L.3.........HH..................-..a-...66....
  47 ........a..-.#..........................................................
  48 /4/1/1/0/0/0/.7.........../................././.........../.............
  49 ..........././..........................................................
  50 ......................^.c...........^h.?.//.......##....#/v#....#..#....
  51 /./././/././................../././././/././................../././././/
  52 ............#.#.#.......#...............77....-/.........#...//../......
  53 /....#..................................................................
  54 ............/............./................./............./.............
  55 #.................b....44.........//.......aa..####////......#..#.#.....
  56 ........................................................................
  57 .......#.#.#.....?.H...............77..../.........#...............##...
  58 ...#..........#-....6........h....6.........22f/..#.............#.......
  59 #-.-....................................................................
  60 #.......0.........?.......##..................#..#................#.....
  61 #.#.....................................................................
  62 ......f#..e.#..L......//..//77...........ae#..##.a......H6//......L.6.6.
  63 .3.5..............................b.......#.?...........7...............
  64 ......//?...................c.4...#..#./..................-././......../
… 21 more lines
```

</details>

**17:34 Opus thinks**

> The Gondola room's left staircase rock (cols 0–12) scrolls, so it can serve the teleport; I'm making the explorer switch to pixel-fine movement only near rock or outside the map.

**17:34 Runs Bash**

```sh
cd /tmp/s/f && python3 - <<'E'
p='ext.cpp'; s=open(p).read()
s=s.replace("f[30] = R[0x400 + tl(f[0] + 16, f[1] + 33)];","{ auto so = [&](int a, int b) { return R[0x400 + tl(f[0] + a, f[1] + b)] == 2; }; f[30] = (so(3, 24) || so(3, 40) || so(3, 6)) | (so(29, 24) || so(29, 40) || so(29, 6)) << 1; }")
open(p,'w').write(s)
E
g++ -O3 -march=native -fPIC -shared -std=c++17 -fno-strict-aliasing -w ext.cpp -o libfast.so; cd ..; cat > explore.py <<'E'
"""Breadth-first exploration by place: which places can he reach, how soon, and which of them are doors? States are thinned by a key that is pixel-fine
next to rock, inside it and outside the map, and coarse elsewhere."""
import sys, time; from sbeam import *
class Explorer:
    def __init__(self, cap=6000, nact=14, procs=7): self.bm = Beam(cap, nact, procs); self.cap = cap
    def run(self, full, acts, target=None, maxf=300, k=2, seed=0, tmax=60, prune=None, quiet=False, prefer=None, goals=1, starts=None, watch=None):
        bm = self.bm; bm.base(full); F.f_load(full); r0 = int(fram[0x8a]) << 4 | int(fram[0x8b]); H = 16 * (int(fram[0x99]) + 14); hist = [()]
        if starts: hist = [h for _, h in starts]; [ctypes.memmove(bm.P + i * STRIDE, b, CS) for i, (b, _) in enumerate(starts)]
        else: ctypes.memmove(bm.P, csave(), CS)
        n = len(hist); na = len(acts); back = []; seen = set(); coarse = {}; rng = np.random.default_rng(seed); t0 = time.time(); fr0 = bm.frames; out = []; exits = {}; self.marks = []; first = {}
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
                for c in np.nonzero(w)[0][:4]:
                    if len(self.marks) < 400: self.marks.append((T, path(int(c)), f[c].copy()))
            good = ok & ~door & (f[:, 4] != 15) & (f[:, 21] == 0)
            if prune is not None: good &= ~prune(f)
            idx = np.nonzero(good)[0]; g = f[idx].astype(np.int64); solid = g[:, 28] == 2; oob = (g[:, 1] < -16) | (g[:, 1] > H); fine = solid | oob | (g[:, 30] != 0)
            xq = np.where(fine, g[:, 0], g[:, 0] >> 3 << 3); yq = np.where(fine, g[:, 1], g[:, 1] >> 3 << 3)
            key = ((xq & 0xffff) << 40) | ((yq & 0xffff) << 24) | ((g[:, 2] & 0xff) << 16) | (((g[:, 3] + 16) >> 1 & 31) << 8) | ((g[:, 4] & 15) << 4) | (g[:, 18] != 0) << 3 | (g[:, 7] != 0) << 2 | (g[:, 13] != 0) << 1 | ((g[:, 31] & 31) >> 1) << 56
            _, u = np.unique(key, return_index=True); new = u[[int(q) not in seen for q in key[u]]] if len(u) else u; idx, key, g, solid, oob = idx[new], key[new], g[new], solid[new], oob[new]
            if not len(idx): quiet or print('  nothing new at', T); break
            cc = ((g[:, 0] >> 4) & 0xfff) << 12 | ((g[:, 1] >> 4) & 0xfff)
            if len(idx) > self.cap:
                cnt = np.array([coarse.get(int(q), 0) for q in cc]); pr = np.minimum(cnt, 60) * 0.25 + rng.random(len(idx)) * 8 - 12 * solid - 25 * oob - 0.8 * np.abs(g[:, 2])
                if prefer is not None: pr = pr - prefer(g)
                o = np.argsort(pr, kind='stable')[:self.cap]; idx, key, cc, g = idx[o], key[o], cc[o], g[o]
            seen.update(key.tolist())
            for q in cc.tolist():
                if q not in coarse: first[q] = T
                coarse[q] = coarse.get(q, 0) + 1
            bm.commit([(i, int(c) // na, acts[int(c) % na]) for i, c in enumerate(idx)], k); back.append((idx // na, idx % na)); n = len(idx)
            if time.time() - t0 > tmax: quiet or print('  out of time at', T); break
        self.first = first; self.coarse = coarse; self.T = T; quiet or print(f'  {len(coarse)} places in {T} frames, {time.time()-t0:.0f}s, {(bm.frames-fr0)/(time.time()-t0):.0f} fps', flush=True); return out
E
cat > ex2.py <<'E'
import pickle; from explore import *; from st import snap
fr,maxf,tm,k,xmax=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); s=snap('/w/lab/new/any.bk2',[fr]); X=Explorer(int(sys.argv[6]) if len(sys.argv)>6 else 5000,14,7); A=[mask(a) for a in ('R','L','.','RB','LB','B','LR','LRB','D','l','U')]
H=2000
r=X.run(s[fr],A,maxf=maxf,k=k,tmax=tm,prune=lambda f:(f[:,0]>xmax)&(f
…
```

<details><summary>Result</summary>

```text
  exit to c9 type 1 after 2 frames at x 56 y 80  (0s, 0 places)
  out of time at 122
  176 places in 122 frames, 63s, 93950 fps
rows [1, 2] [9, 10, 11, 12, 13, 14]
marks 0
Shell cwd was reset to /w/project
```

</details>

**17:35 Opus thinks**

> Blind search won't find a wall clip in 120 frames, so I'm mapping the clip directly: placing him beside a wall across positions and falling speeds, then testing all inputs for 14 frames to see which starting states get him inside.

**17:36 Runs Bash**

```sh
cd /tmp/s; cat > embed.py <<'E'
# from which positions next to a wall can he get inside it? exploration with pokes, never part of a run
from sbeam import *; from st import snap; import multiprocessing as mp
def place(b,x,y,v,vyidx,face,cx,cy):
    F.f_load(b); fram[0x9b]=cx&255; fram[0x9c]=cx>>8; fram[0x9d]=cy&255; fram[0x9e]=cy>>8; fram[0x8e]=cx>>4; fram[0x8f]=cy>>4
    sx=x-cx; sy=y-cy; fram[0x6e]=sx&255; fram[0x6f]=(sx>>8)&255; fram[0x70]=sy&255; fram[0x71]=(sy>>8)&255; fram[0x7f]=v&255; fram[0x80]=v&255; fram[0x82]=(abs(v)+1)*8-2; fram[0x74]=2; fram[0x75]=(-vyidx)&255; fram[0x73]=face; fram[0xc6]=0; fram[0x88]=1
def rnd(args):
    b,wallx,side,rows,cap,seed,cy0=args; rng=np.random.default_rng(seed); A=[mask(a) for a in ('R','L','.','LR','RB','LB','B','LRB','D')]; res=[]
    for t in range(2600):
        v=side*int(rng.integers(2,cap+1)); d=int(rng.integers(0,26)); y=int(rng.integers(rows[0]*16,rows[1]*16)); vi=int(rng.integers(0,20)); face=int(rng.integers(0,2))*0x40
        x=(wallx-26-d) if side>0 else (wallx+12+d); cy=cy0
        place(b,x,y,v,vi,face,max(0,min(x-120,184*16)),cy); fram[0x84]=cap; fram[0x83]=(-cap)&255; s0=(x,y,v,vi,face); seq=[]; got=None
        while len(seq)<14:
            a=int(A[rng.integers(0,len(A))]); 
            for _ in range(int(rng.integers(1,4))):
                F.f_frame(a); seq.append(a); f=feat()
                if f[28]==2 and abs(f[1]-y)<60: got=len(seq); break
            if got or f[10]: break
        if got: res.append((s0,[name(q) for q in seq],[int(q) for q in f[:5]]))
    return res
if __name__=='__main__':
    fr=8567; b=snap('/w/lab/new/any.bk2',[fr])[fr]; F.f_load(b)
    jobs=[(b.raw,32,-1,(3,6),4,s,0) for s in range(4)]+[(b.raw,(150+38)*16,1,(3,6),4,s,0) for s in range(3)]
    with mp.get_context('fork').Pool(7) as p: R=p.map(rnd,jobs,chunksize=1)
    for nm,rs in (('left wall',R[:4]),('right wall',R[4:])):
        r=[q for z in rs for q in z]; print(nm,len(r))
        for q in r[:8]: print('  ',q)
    sys.stdout.flush(); os._exit(0)
E
sed -i 's/F.f_load(b); fram\[0x9b\]/F.f_load(ctypes.create_string_buffer(b,SZ)); fram[0x9b]/' embed.py; timeout 80 venv/bin/python embed.py
```

<details><summary>Result</summary>

```text
left wall 0
right wall 0
Shell cwd was reset to /w/project
```

</details>

**17:36 Opus**

Not one. So I don't understand the clip well enough yet. Best teacher: their own run. Every moment in it where his centre is inside rock, and the frames just before:

**17:36 Runs Bash**

```sh
cd /tmp/s; cat > theirclips.py <<'E'
from sbeam import *; from st import snap
m=load('/w/lab/new/any.bk2'); rooms=[(1599,106,'6.6'),(1886,162,'4.0'),(2183,87,'4.1'),(2331,249,'4.2'),(2712,67,'4.3'),(2839,381,'4.4'),(3435,759,'c.0'),(4306,136,'c.2'),(4558,808,'c.3'),(5484,310,'c.5'),(5908,764,'c.6'),(6786,781,'c.8'),(7681,775,'c.9'),(8568,755,'c.a'),(9577,515,'e.1')]
s=snap('/w/lab/new/any.bk2',[r[0] for r in rooms])
def fmt(i,f): return f"{i}{name(m[i-1])} x{f[0]} y{f[1]} v{f[2]},{f[3]} st{f[4]} fc{f[7]//64} sy{f[15]} t{f[28]}"
for a,n,nm in rooms:
    F.f_load(s[a]); H=[]; ev=[]
    for i in range(n): F.f_frame(m[a+i]); H.append(feat())
    ins=[i for i in range(n) if H[i][28]==2]; oob=[i for i in range(n) if H[i][1]>16*(int(fram[0x99])+14) or H[i][1]<-16]
    print(nm,'embedded frames',len(ins),'first',ins[:1],'oob',len(oob),oob[:1])
    if ins and nm in('4.1','4.2','c.2','c.5'):
        j=ins[0]; print('   ',' | '.join(fmt(a+i+1,H[i]) for i in range(max(0,j-7),min(n,j+6))))
sys.stdout.flush(); os._exit(0)
E
timeout 80 venv/bin/python theirclips.py
```

<details><summary>Result</summary>

```text
6.6 embedded frames 13 first [73] oob 0 []
4.0 embedded frames 25 first [111] oob 28 [134]
4.1 embedded frames 14 first [73] oob 0 []
    2250. x91 y210 v3,-1 st2 fc0 sy96 t6 | 2251R x94 y210 v3,0 st2 fc0 sy96 t6 | 2252L x97 y210 v3,0 st2 fc1 sy96 t0 | 2253. x100 y210 v3,0 st2 fc1 sy96 t0 | 2254. x102 y210 v2,0 st2 fc1 sy96 t0 | 2255. x105 y210 v3,0 st2 fc1 sy96 t0 | 2256. x109 y210 v0,0 st2 fc1 sy96 t0 | 2257. x113 y210 v0,0 st2 fc1 sy96 t2 | 2258. x113 y192 v0,0 st0 fc1 sy78 t2 | 2259. x113 y176 v0,0 st0 fc1 sy62 t2 | 2260. x1…
4.2 embedded frames 0 first [] oob 0 []
4.3 embedded frames 0 first [] oob 0 []
4.4 embedded frames 0 first [] oob 0 []
c.0 embedded frames 0 first [] oob 0 []
c.2 embedded frames 12 first [71] oob 0 []
    4371. x259 y164 v4,4 st2 fc1 sy96 t0 | 4372. x262 y168 v3,4 st2 fc1 sy96 t0 | 4373. x266 y172 v4,4 st2 fc1 sy96 t0 | 4374. x270 y176 v0,4 st2 fc1 sy96 t0 | 4375. x270 y180 v0,4 st2 fc1 sy96 t0 | 4376. x270 y184 v0,4 st2 fc1 sy96 t0 | 4377. x270 y188 v0,4 st2 fc1 sy96 t0 | 4378. x274 y192 v0,4 st2 fc1 sy96 t2 | 4379. x274 y176 v0,0 st0 fc1 sy80 t2 | 4380. x274 y160 v0,0 st0 fc1 sy64 t2 | 4381. …
c.3 embedded frames 0 first [] oob 0 []
c.5 embedded frames 24 first [72] oob 0 []
    5550R x246 y142 v4,2 st2 fc0 sy96 t0 | 5551L x250 y144 v4,2 st2 fc1 sy96 t0 | 5552. x254 y146 v0,2 st2 fc1 sy96 t0 | 5553. x254 y149 v0,3 st2 fc1 sy96 t0 | 5554. x254 y152 v0,3 st2 fc1 sy96 t0 | 5555. x254 y155 v0,3 st2 fc1 sy96 t0 | 5556. x254 y158 v0,3 st2 fc1 sy96 t0 | 5557. x258 y161 v0,3 st2 fc1 sy96 t2 | 5558. x258 y144 v0,0 st0 fc1 sy79 t2 | 5559. x258 y128 v0,0 st0 fc1 sy63 t2 | 5560. …
c.6 embedded frames 0 first [] oob 0 []
c.8 embedded frames 0 first [] oob 0 []
c.9 embedded frames 0 first [] oob 0 []
c.a embedded frames 0 first [] oob 0 []
e.1 embedded frames 0 first [] oob 0 []
Shell cwd was reset to /w/project
```

</details>

**17:39 Opus thinks**

> The clip only works on walls to his right, since the game pushes him deeper into a wall he's facing away from, and my attempt failed for that reason. Next I'll check whether any room's exit table offers a shorter route to the last areas, ignoring reachability.

**17:39 Runs Bash**

```sh
cd /tmp/s; cat > exits.py <<'E'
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
            while par[k]: p.append(f'{par[k][0]:02x}--{par[k][1]}->{k:02x}'); k=par[k][0]
            print(f'from {s:02x} to {g:02x}:',len(p),' '.join(reversed(p)))
        else: print(f'from {s:02x} to {g:02x}: no')
E
timeout 50 venv/bin/python exits.py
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
from 10 to e2: 18 10--2->00 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0 c0--1->c2 c2--0->c3 c3--1->c5 c5--0->c6 c6--1->c7 c7--1->c9 c9--0->ca ca--1->e0 e0--1->e1 e1--0->e2
from 10 to e1: 17 10--2->00 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0 c0--1->c2 c2--0->c3 c3--1->c5 c5--0->c6 c6--1->c7 c7--1->c9 c9--0->ca ca--1->e0 e0--1->e1
from 10 to ca: 15 10--2->00 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0 c0--1->c2 c2--0->c3 c3--1->c5 c5--0->c6 c6--1->c7 c7--1->c9 c9--0->ca
from 10 to c9: 14 10--2->00 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0 c0--1->c2 c2--0->c3 c3--1->c5 c5--0->c6 c6--1->c7 c7--1->c9
from 10 to c5: 11 10--2->00 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0 c0--1->c2 c2--0->c3 c3--1->c5
from 10 to c0: 8 10--2->00 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0
from 00 to e2: 17 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0 c0--1->c2 c2--0->c3 c3--1->c5 c5--0->c6 c6--1->c7 c7--1->c9 c9--0->ca ca--1->e0 e0--1->e1 e1--0->e2
from 00 to e1: 16 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0 c0--1->c2 c2--0->c3 c3--1->c5 c5--0->c6 c6--1->c7 c7--1->c9 c9--0->ca ca--1->e0 e0--1->e1
from 00 to ca: 14 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0 c0--1->c2 c2--0->c3 c3--1->c5 c5--0->c6 c6--1->c7 c7--1->c9 c9--0->ca
from 00 to c9: 13 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0 c0--1->c2 c2--0->c3 c3--1->c5 c5--0->c6 c6--1->c7 c7--1->c9
from 00 to c5: 10 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0 c0--1->c2 c2--0->c3 c3--1->c5
from 00 to c0: 7 00--3->66 66--4->40 40--6->41 41--6->42 42--1->43 43--7->44 44--0->c0
Shell cwd was reset to /w/project
```

</details>

**17:40 Opus thinks**

> C.7's exit 1 leads straight to c.9, which would skip the Volcanoes, so I'm checking whether those doors actually exist on the map.

**17:40 Runs Bash**

```sh
cd /tmp/s; cat > doors.py <<'E'
import pickle,sys,numpy as np
R=pickle.load(open('/tmp/s/out/rooms.pkl','rb'))
def doors(k):
    m=R[(k>>4,k&15,0)]['ram']; w=int(m[0x93]) or 256; h=int(m[0x95]) or 14; t=m[0x3000:0x3000+w*h].reshape(h,w); o=[]
    for c in list(range(0x18,0x2a)):
        for y,x in np.argwhere(t==c): o.append((f'{c:02x}',int(x),int(y),f"{int(m[0x1411+(c&7 if c<0x28 else c&1)]):02x}"))
    return w,h,o,list(zip(m[0x1419:0x1421].tolist(),m[0x1421:0x1429].tolist()))
for k in [int(x,16) for x in sys.argv[1:]]:
    w,h,o,arr=doors(k); print(f'{k:02x} {w}x{h}',o[:16],'arrive',arr[:4])
E
venv/bin/python doors.py c6 c7 c8 c9 c0 c5 ca 44 42 43
```

<details><summary>Result</summary>

```text
c6 200x14 [('18', 5, 8, 'c5'), ('1a', 195, 8, 'c8')] arrive [(5, 7), (153, 129), (195, 7), (0, 0)]
c7 200x14 [('19', 195, 8, 'c9'), ('1a', 5, 8, 'c6')] arrive [(0, 0), (195, 7), (5, 7), (0, 0)]
c8 200x14 [('19', 195, 8, 'c9'), ('1a', 5, 8, 'c6')] arrive [(0, 0), (195, 7), (5, 7), (0, 0)]
c9 200x14 [('18', 195, 8, 'ca'), ('19', 5, 8, 'c8')] arrive [(195, 7), (5, 7), (0, 0), (0, 0)]
c0 200x14 [('18', 5, 8, '44'), ('19', 195, 8, 'c2'), ('1f', 67, 11, 'c1')] arrive [(5, 7), (195, 7), (0, 0), (0, 0)]
c5 19x150 [('18', 14, 120, 'c6'), ('19', 4, 8, 'c3')] arrive [(14, 119), (4, 7), (0, 0), (0, 0)]
ca 193x21 [('18', 4, 6, 'c9'), ('19', 188, 6, 'e0')] arrive [(4, 5), (188, 5), (0, 0), (0, 0)]
44 16x98 [('18', 11, 95, 'c0'), ('19', 4, 95, '49')] arrive [(11, 94), (4, 94), (0, 0), (0, 0)]
42 80x16 [('19', 75, 10, '43'), ('1a', 28, 10, '41'), ('1d', 4, 10, '47'), ('24', 74, 0, '48'), ('24', 75, 0, '48'), ('26', 30, 0, '48'), ('27', 60, 15, '45'), ('27', 61, 15, '45'), ('27', 62, 15, '45'), ('27', 63, 15, '45'), ('27', 64, 15, '45')] arrive [(0, 0), (75, 9), (0, 0), (0, 0)]
43 17x15 [('19', 4, 5, '42'), ('27', 13, 14, '44'), ('27', 14, 14, '44')] arrive [(0, 0), (4, 4), (0, 0), (0, 0)]
Shell cwd was reset to /w/project
```

</details>

**17:40 Opus thinks**

> C.7 is a second pointer to the Volcanoes, and no door in c.6 is numbered 1, so that's a dead end. Next I'll scan the route's rooms for wall faces that allow the clip.

**17:40 Runs Bash**

```sh
cd /tmp/s; cat > faces.py <<'E'
import pickle,sys,numpy as np
R=pickle.load(open('/tmp/s/out/rooms.pkl','rb'))
for k in [int(x,16) for x in sys.argv[1:]]:
    m=R[(k>>4,k&15,0)]['ram']; w=int(m[0x93]) or 256; h=int(m[0x95]) or 14; t=m[0x3000:0x3000+w*(h+1)].reshape(h+1,w); ty=m[0x400:0x500][t]; S=ty==2; free=(ty==0); o=[]
    for x in range(2,w):
        y=1
        while y<h:
            # run of rows whose tile is solid with solid above, and air to the left
            y0=y
            while y<h and S[y,x] and S[y-1,x] and free[y,x-1]: y+=1
            if y-y0>=2:
                up=y0
                while up>0 and S[up-1,x]: up-=1
                o.append(f'x{x} rows {y0}-{y-1} rock from {up}')
            y+=1
    print(f'{k:02x} {w}x{h} scroll {m[0x97]}-{m[0x99]}:',len(o),'; '.join(o[:40]))
E
venv/bin/python faces.py c0 c3 c6 c8 c9 ca e1 44 43 42 41 40 66 00 08 01 c2 c5
```

<details><summary>Result</summary>

```text
c0 200x14 scroll 0-0: 12 x22 rows 1-2 rock from 0; x42 rows 1-2 rock from 0; x61 rows 1-2 rock from 0; x76 rows 1-2 rock from 0; x92 rows 1-2 rock from 0; x112 rows 1-2 rock from 0; x131 rows 1-2 rock from 0; x162 rows 9-10 rock from 8; x170 rows 1-2 rock from 0; x189 rows 1-2 rock from 0; x197 rows 2-4 rock from 0; x198 rows 5-8 rock from 0
c3 200x15 scroll 1-1: 12 x21 rows 2-3 rock from 0; x32 rows 11-13 rock from 10; x61 rows 11-13 rock from 10; x92 rows 11-13 rock from 10; x117 rows 8-9 rock from 7; x124 rows 2-3 rock from 0; x143 rows 2-3 rock from 0; x162 rows 2-3 rock from 0; x172 rows 12-13 rock from 11; x189 rows 2-3 rock from 0; x197 rows 3-4 rock from 0; x198 rows 5-8 rock from 0
c6 200x14 scroll 0-0: 9 x27 rows 11-12 rock from 10; x34 rows 9-12 rock from 8; x40 rows 11-12 rock from 10; x65 rows 10-12 rock from 9; x100 rows 10-12 rock from 9; x163 rows 11-12 rock from 10; x192 rows 11-12 rock from 10; x197 rows 2-3 rock from 0; x198 rows 4-8 rock from 0
c8 200x14 scroll 0-0: 14 x7 rows 1-2 rock from 0; x26 rows 1-2 rock from 0; x38 rows 2-5 rock from 0; x51 rows 7-9 rock from 6; x73 rows 1-2 rock from 0; x85 rows 10-12 rock from 9; x92 rows 1-2 rock from 0; x109 rows 10-12 rock from 9; x111 rows 1-2 rock from 0; x130 rows 1-2 rock from 0; x149 rows 1-2 rock from 0; x187 rows 1-2 rock from 0; x192 rows 11-12 rock from 10; x198 rows 3-8 rock from 0
c9 200x14 scroll 0-0: 18 x17 rows 2-4 rock from 0; x47 rows 10-12 rock from 9; x60 rows 1-2 rock from 0; x61 rows 11-12 rock from 10; x73 rows 9-12 rock from 8; x79 rows 1-2 rock from 0; x105 rows 11-12 rock from 10; x113 rows 11-12 rock from 10; x117 rows 1-2 rock from 0; x134 rows 11-12 rock from 10; x137 rows 1-2 rock from 0; x141 rows 9-10 rock from 8; x152 rows 1-2 rock from 0; x161 rows 11-1…
ca 193x21 scroll 0-7: 9 x24 rows 2-4 rock from 0; x43 rows 1-2 rock from 0; x64 rows 2-4 rock from 0; x84 rows 18-19 rock from 17; x145 rows 1-2 rock from 0; x170 rows 18-19 rock from 17; x179 rows 16-17 rock from 15; x190 rows 2-3 rock from 0; x191 rows 4-6 rock from 0
e1 162x14 scroll 0-0: 2 x150 rows 1-4 rock from 0; x161 rows 1-9 rock from 0
44 16x98 scroll 0-84: 2 x9 rows 1-2 rock from 0; x15 rows 8-95 rock from 0
43 17x15 scroll 0-0: 1 x15 rows 2-14 rock from 0
42 80x16 scroll 1-1: 9 x26 rows 12-13 rock from 11; x42 rows 2-3 rock from 0; x51 rows 2-3 rock from 0; x54 rows 9-13 rock from 8; x57 rows 6-7 rock from 5; x65 rows 2-7 rock from 0; x65 rows 13-15 rock from 12; x73 rows 12-13 rock from 11; x78 rows 2-10 rock from 0
41 40x39 scroll 0-25: 16 x5 rows 7-10 rock from 6; x7 rows 31-38 rock from 30; x8 rows 11-16 rock from 6; x10 rows 2-5 rock from 0; x10 rows 17-21 rock from 13; x16 rows 22-28 rock from 20; x19 rows 2-14 rock from 0; x22 rows 15-18 rock from 6; x22 rows 26-28 rock from 25; x26 rows 8-15 rock from 7; x27 rows 2-5 rock from 0; x28 rows 16-24 rock from 10; x31 rows 33-37 rock from 32; x34 rows 17-18 …
40 40x39 scroll 0-25: 13 x9 rows 13-23 rock from 11; x10 rows 8-10 rock from 6; x18 rows 27-28 rock from 26; x20 rows 35-37 rock from 34; x21 rows 16-20 rock from 14; x23 rows 2-3 rock from 0; x26 rows 4-9 rock from 0; x26 rows 14-25 rock from 13; x26 rows 29-33 rock from 13; x29 rows 10-12 rock from 6; x33 rows 22-23 rock from 21; x38 rows 2-20 rock from 0; x38 rows 24-37 rock from 0
66 29x14 scroll 0-0: 2 x20 rows 2-10 rock from 0; x26 rows 7-10 rock from 0
00 25x29 scroll 0-15: 3 x24 rows 1-11 rock from 0; x24 rows 13-21 rock from 0; x24 rows 23-26 rock from 0
08 16x1
…
```

</details>

**17:40 Opus thinks**

> Proper faces also appear in the flat caves, and once he's inside rock and facing right he moves three times faster, at 12 px per frame instead of 4. I'm checking how much rock sits at body height next.

**17:40 Runs Bash**

```sh
cd /tmp/s; cat > solid.py <<'E'
import pickle,sys,numpy as np
R=pickle.load(open('/tmp/s/out/rooms.pkl','rb'))
for k in [int(x,16) for x in sys.argv[1:]]:
    m=R[(k>>4,k&15,0)]['ram']; w=int(m[0x93]); h=int(m[0x95]) or 14; t=m[0x3000:0x3000+w*(h+1)].reshape(h+1,w); ty=m[0x400:0x500][t]; S=ty==2
    print(f'{k:02x}')
    for r in range(8,h):
        s=''.join('#' if S[r,x] else '^' if t[r,x]==0x12 else '/' if ty[r,x]>=0x80 else '-' if ty[r,x]==1 else '.' for x in range(w)); print(f'{r:3d} {s}')
E
venv/bin/python solid.py c6 c9 c8 c3 c0 e1
```

<details><summary>Result</summary>

```text
c6
  8 ###...................###.........####...###...................../#/......./#//...................//..//##//..//##//..//##//................../##/....................................................##
  9 ########//........//#/###..//#//..####../###.....................###.....//####/....................##########################//............//####/................///..........................//######
 10 ##########/....../#######..#####..####..####..///..//#//..//#//..###..../#########..................############################/........../#######//..............####//....//.................########
 11 ###########......########..#####..####..####..###..#####..#####..###/.//##########..................#############################//......//##########/....//#/.....#######//###/..//##..........########
 12 ###########^^^^^^########^^#####^^####^^####^^###^^#####^^#####^^#################^^^^^^^^^^^^^^^^^^################################//########################^^^^^###################^^^^^^^^^^########
 13 ########################################################################################################################################################################################################
c9
  8 ###.............................................//#####..................##.............................../#/...../#/...................##...##.................../#/................................###
  9 #########/.....................................########........##........##...............................###.....###...................##...##...................###..............//#//........//######
 10 ##########//........./#####//....//../##.......########......######......####...../#####//.....//##......#####...#####................####...####................####............./#####/....../########
 11 ############//....//####################.......########......######......####...//#################......#####...#####................###########................####.............#######......#########
 12 ########################################^^^^^^^########^^^^^^######^^^^^^##########################^^^^^^#####^^^#####^^^^^^^^^^^^^^^^###########^^^^^^^^^^^^^^^^####^^^^^^^^^^^^^#######^^^^^^#########
 13 ########################################################################################################################################################################################################
c8
  8 ###....................//######....................#####//............/#####/......../######/................/######/........../########/...........//....................../............../--/.......##
  9 #########//.......//###########....................#######//........//#######........########................########........//##########/............/..../##/............../.......//.........//######
 10 ###########/...../###############................############//..//##########........########................########......./#############//...........//######//.........../##/..//###.........########
 11 ############.....########################........############################........########................########.......################//../##/.//##########/........#############.........########
 12 ############^^^^^############################################################^^^^^^^^########^^^^^^^^^^^^^^^^########^^^^^^^######################################^^^^^^^^#############^^^^^^^^^########
 13 ##
… 4 more lines
```

</details>

**17:41 Opus thinks**

> A clip would lift him about 32 px, so he can only slide through hills four rows high at most, worth roughly 30–40 frames each; I'll log that as a minor gain. The Chain of Coins (4.4) looks far better, with a right-hand wall from row 8 down and a scrolling camera, where their run just falls 382 frames; I'm looking at its top next.

**17:41 Runs Bash**

```sh
cat >> /w/project/snes/NOTES.md <<'E'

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
E
cd /tmp/s; timeout 60 venv/bin/python g3.py 2839 0 24 0 16; timeout 60 venv/bin/python g3.py 2839 90 112 0 16 | tail -22
```

<details><summary>Result</summary>

```text
room 4.4 w 16 exits ['c0', '49', '00', '00', '00', '00', '00', '00']
   0 ################
   1 #######..#######
   2 #######..#######
   3 ######^..^######
   4 #####^....^#####
   5 ####^......^####
   6 ###^........^###
   7 ##^..........^##
   8 #^............^#
   9 #^............^#
[8 lines of game data left out]
  18 #^............^#
  19 #^............^#
  20 #^............^#
  21 #^............^#
  22 #^............^#
  23 #^............^#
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
 100 ................
 101 ................
 102 ................
 103 ................
 104 ................
 105 ................
 106 ................
 107 ................
 108 ................
 109 ................
 110 ................
 111 ................
… 1 more lines
```

</details>

**17:41 Runs Bash**

```sh
cd /tmp/s; grep -n "CMP #\$12\|CMP #\$71\|CMP #\$2d" dis.txt; awk '/^00b6bc/{p=0} /^00afeb/{p=1} /^00b05b/{p=0} p' dis.txt | cut -c1-34 | paste - - - - -; awk '/^00b859/{p=1} /^00b8a8/{p=0} p' dis.txt | cut -c1-34 | paste - - - - -
```

<details><summary>Result</summary>

```text
[28 lines of game data left out]
; <- b2e2 b3c0 b409 b451 b496 b4a4
Shell cwd was reset to /w/project
```

</details>

**17:41 Opus**

Spikes line the walls, but whether the clip fits past them is for the engine to say. A pixel-exact exploration of the first 110 frames of that room, forbidding damage:

**17:41 Runs Bash**

```sh
cd /tmp/s; cat > ex3.py <<'E'
import pickle; from explore import *; from st import snap
fr,maxf,tm,k,cap=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); s=snap('/w/lab/new/any.bk2',[fr]); X=Explorer(cap,14,8); A=[mask(a) for a in ('R','L','.','LR','RB','LB','B','LRB','D')]
F.f_load(s[fr]); c0=int(fram[0x84]); H=16*(int(fram[0x99])+14)
r=X.run(s[fr],A,maxf=maxf,k=k,tmax=tm,prune=lambda f:(f[:,11]<c0),watch=lambda f:((f[:,1]>H)|(f[:,28]==2))&(f[:,11]==c0)); pickle.dump((r,X.coarse,X.marks,X.first),open(f'out/ex_{fr}.pkl','wb'))
rows=sorted({q&0xfff for q in X.coarse}); print('rows',rows[:2],rows[-3:]); print('marks',len(X.marks)); [print(t,[int(v) for v in f[:5]],'sy',f[15],'cam',f[24],'type',f[28]) for t,p,f in X.marks[:3]+sorted(X.marks,key=lambda m:-m[2][1])[:3]]
X.bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 80 venv/bin/python ex3.py 2839 130 60 1 7000
```

<details><summary>Result</summary>

```text
  344 places in 130 frames, 18s, 24797 fps
rows [1, 2] [29, 30, 31]
marks 0
Shell cwd was reset to /w/project
```

</details>

**17:42 Opus thinks**

> Spikes win there: every place down to row 31 was reached with no clip showing damage. I'm building the owner's requested table of frames in control, lag, loads, distance, and time below top speed, room by room.

**17:42 Runs Bash**

```sh
cd /tmp/s; cat > table.py <<'E'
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
E
timeout 50 venv/bin/python table.py any
```

<details><summary>Result (failed)</summary>

```text
Exit code 134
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
c.6 Big Cavern          5794   5907   6672   765   113   0    3.97    11    0
c.8 Volcanoes           6672   6785   7567   782   113   0    3.90    47    0
c.9 To the River        7567   7680   8456   776   113   0    3.88    59    0
c.a Gondola             8456   8567   9323   756   111   0    3.88    61    0
e.0 Addams' Vault       9323   9486   9522    36   163   0    2.11    36    0
e.1 Treasury            9522   9576  10092   516    54   0    3.99     4    0
e.2 Nasty Judge        10092  10232  11791  1559   140   0    0.28   116 1398
last input 10383 ending 11791 lag up to the ending 53
/bin/bash: line 25: 10481 Aborted                    timeout 50 venv/bin/python table.py any
```

</details>

**17:43 Opus thinks**

> Their table shows the time goes into the route, the loads, and the vertical rooms, since flat caves leave almost no spare speed. I'm now checking every instruction that writes his height, to see whether anything can lower him under a flat cave's floor.

**17:43 Runs Bash**

```sh
cd /tmp/s; grep -n " \$7[01]$" dis.txt | grep "ST\|INC\|DEC" | tr '\n' ';' ; echo; for a in 00a0c 00a3c 00b1a 00b2dd 00d3c2; do :; done; awk '/^00b1a7/{p=1} /^00b352/{p=0} p' dis.txt | cut -c1-34 | paste - - - - -
```

<details><summary>Result</summary>

```text
181:[game data left out]
[45 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**17:43 Opus thinks**

> I'm keeping the flat caves at 4 px/frame, since the tempting head-bump trick needs a platform at the top edge that none of them have. Next I'll work on the route and the scrolling rooms, then check what the Judge's room sets up in those 151 frames.

**17:43 Runs Bash**

```sh
cd /tmp/s; sed -i 's/^print(flush=True); import os; os._exit(0)/print(flush=True); os._exit(0)/; s/^import numpy as np,sys/import numpy as np,sys,os/' tr.py; venv/bin/python tr.py any 10232 10384 3 | sed 's/ | /\n/g' | cut -c1-75 | paste - - - ; venv/bin/python tr.py any 10384 11792 70 | sed 's/ | /\n/g' | cut -c1-70 | paste - - - ; venv/bin/python - <<'E'
import numpy as np,os
lo=np.load('/tmp/s/out/any.lo.npy',mmap_mode='r'); p=None
for i in range(10232,11800):
    c=(int(lo[i][0xb6]),int(lo[i][0x12d]),int(lo[i][0x74]))
    if c[:2]!=p: print(i,'judge hp',c[0],'12d',c[1],end=' | '); p=c[:2]
print(flush=True); os._exit(0)
E
```

<details><summary>Result</summary>

```text
10232 RB x56(3.5) y176(11.0) sy176 v1,0 st0 sk14 f2:0 col154 row7 rme.2 c8,	10235 RB x59(3.7) y168(10.5) sy168 v1,-4 st1 sk14 f2:0 col5 row10 rme.2 c5,	10238 RB x62(3.9) y156(9.8) sy156 v1,-4 st1 sk14 f2:0 col5 row9 rme.2 c2,16
10241 R x67(4.2) y147(9.2) sy147 v2,-3 st2 sk22 f2:0 col5 row9 rme.2 c8,15,	10244 R x73(4.6) y140(8.8) sy140 v2,-2 st2 sk22 f2:0 col6 row8 rme.2 c8,12,	10247 R x79(4.9) y135(8.4) sy135 v2,-1 st2 sk22 f2:0 col6 row8 rme.2 c8,9,2
10250 R x85(5.3) y134(8.4) sy134 v2,0 st2 sk22 f2:0 col6 row8 rme.2 c8,6,23	10253 R x91(5.7) y134(8.4) sy134 v2,0 st2 sk22 f2:0 col7 row8 rme.2 c8,3,23	10256 R x98(6.1) y135(8.4) sy135 v3,1 st2 sk30 f2:0 col7 row8 rme.2 c8,16,2
10259 R x107(6.7) y140(8.8) sy140 v3,2 st2 sk30 f2:0 col8 row8 rme.2 c8,16,	10262 R x116(7.2) y144(9.0) sy144 v3,0 st0 sk30 f2:0 col8 row9 rme.2 c8,16,	10265 R x125(7.8) y144(9.0) sy144 v3,0 st0 sk30 f2:0 col9 row9 rme.2 c8,16,
10268 R x134(8.4) y144(9.0) sy144 v3,0 st0 sk30 f2:0 col9 row9 rme.2 c8,16,	10271 R x143(8.9) y144(9.0) sy144 v3,0 st0 sk30 f2:0 col10 row9 rme.2 c8,16	10274 R x152(9.5) y144(9.0) sy144 v3,0 st0 sk30 f2:0 col10 row9 rme.2 c8,16
10277 R x161(10.1) y144(9.0) sy144 v3,0 st0 sk30 f2:0 col11 row9 rme.2 c8,1	10280 R x172(10.8) y144(9.0) sy144 v4,0 st2 sk38 f2:0 col12 row9 rme.2 c8,1	10283 R x184(11.5) y145(9.1) sy145 v4,1 st2 sk38 f2:0 col12 row9 rme.2 c8,1
10286 R x196(12.2) y144(9.0) sy144 v4,0 st0 sk38 f2:0 col13 row9 rme.2 c8,1	10289 R x208(13.0) y144(9.0) sy144 v4,0 st0 sk38 f2:0 col14 row9 rme.2 c8,1	10292 R x220(13.8) y144(9.0) sy144 v4,0 st0 sk38 f2:0 col15 row9 rme.2 c8,1
10295 RB x232(14.5) y144(9.0) sy144 v4,0 st1 sk38 f2:0 col15 row9 rme.2 c8,	10298 RB x244(15.2) y132(8.2) sy132 v4,-4 st1 sk38 f2:0 col16 row8 rme.2 c8	10301 RB x256(16.0) y120(7.5) sy120 v4,-4 st1 sk38 f2:0 col17 row7 rme.2 c8
10304 RB x268(16.8) y108(6.8) sy108 v4,-4 st2 sk38 f2:0 col18 row6 rme.2 c8	10307 RB x280(17.5) y98(6.1) sy98 v4,-3 st2 sk38 f2:0 col18 row6 rme.2 c8,1	10310 RB x292(18.2) y89(5.6) sy89 v4,-3 st2 sk38 f2:0 col19 row5 rme.2 c8,1
10313 R x304(19.0) y83(5.2) sy83 v4,-2 st2 sk38 f2:0 col20 row5 rme.2 c8,16	10316 R x316(19.8) y79(4.9) sy79 v4,-1 st2 sk38 f2:0 col21 row5 rme.2 c8,16	10319 R x328(20.5) y79(4.9) sy79 v4,0 st2 sk38 f2:0 col21 row5 rme.2 c8,16,
10322 L x340(21.2) y79(4.9) sy79 v4,0 st2 sk36 f2:0 col22 row5 rme.2 c8,16,	10325 . x352(22.0) y81(5.1) sy81 v0,1 st2 sk0 f2:0 col23 row7 rme.2 c8,16,2	10328 . x352(22.0) y32(2.0) sy32 v0,0 st0 sk0 f2:0 col23 row4 rme.2 c8,16,2
10331 L x348(21.8) y-16(-1.0) sy-16 v0,0 st2 sk0 f2:0 col22 row1 rme.2 c8,1	10334 L x348(21.8) y-33(-2.1) sy-33 v0,0 st2 sk0 f2:0 col22 row0 rme.2 c8,1	10337 L x347(21.7) y-48(-3.0) sy-48 v-1,0 st0 sk14 f2:0 col22 row254 rme.2 
10340 L x344(21.5) y-48(-3.0) sy-48 v-1,0 st2 sk14 f2:0 col21 row254 rme.2 	10343 L x341(21.3) y-48(-3.0) sy-48 v-1,0 st2 sk14 f2:0 col21 row254 rme.2 	10346 L x336(21.0) y-48(-3.0) sy-48 v-2,0 st2 sk22 f2:0 col21 row254 rme.2 
10349 L x330(20.6) y-48(-3.0) sy-48 v-2,0 st2 sk22 f2:0 col21 row254 rme.2 	10352 L x324(20.2) y-48(-3.0) sy-48 v-2,0 st0 sk22 f2:0 col20 row254 rme.2 	10355 L x318(19.9) y-48(-3.0) sy-48 v-2,0 st2 sk22 f2:0 col20 row254 rme.2 
10358 L x312(19.5) y-48(-3.0) sy-48 v-2,0 st2 sk22 f2:0 col19 row254 rme.2 	10361 L x305(19.1) y-48(-3.0) sy-48 v-3,0 st2 sk30 f2:0 col19 row254 rme.2 	10364 L x296(18.5) y-48(-3.0) sy-48 v-3,0 st2 sk30 f2:0 col19 row254 rme.2 
10367 L x287(17.9) y-48(-3.0) sy-48 v-3,0 st0 sk30 f2:0 col18 row254 rme.2 	1037
…
```

</details>

**17:44 Opus thinks**

> I've worked out the route: up the right wall, over the ceiling, then left to x=199 to wait out the Judge's eight jumps. Next I'll look for which resting spots above the ceiling defeat the Judge without any input, starting with the last room.

**17:44 Runs Bash**

```sh
cd /tmp/s; cat > rest.py <<'E'
from sbeam import *; from st import snap; import multiprocessing as mp
b=snap('/w/lab/new/any.bk2',[10384])[10384].raw
def go(x):
    F.f_load(ctypes.create_string_buffer(b,SZ)); F.f_dead(); fram[0x6e]=x&255; fram[0x6f]=x>>8; fram[0x7f]=0; fram[0x82]=0
    for i in range(2600):
        F.f_frame(0)
        if fram[0x12d]==5: return x,i
        if fram[0x74]==15 or fram[0x5e]: return x,-1
    return x,None
if __name__=='__main__':
    with mp.get_context('fork').Pool(8) as p: r=p.map(go,range(96,304,4),chunksize=2)
    print('x: frames until the ending with no input (None = never, -1 = dies)'); print(' '.join(f'{x}:{n}' for x,n in r)); sys.stdout.flush(); os._exit(0)
E
timeout 80 venv/bin/python rest.py
```

<details><summary>Result</summary>

```text
x: frames until the ending with no input (None = never, -1 = dies)
96:-1 100:-1 104:None 108:None 112:None 116:None 120:None 124:None 128:-1 132:-1 136:-1 140:-1 144:-1 148:-1 152:None 156:None 160:None 164:None 168:None 172:None 176:-1 180:-1 184:-1 188:-1 192:-1 196:-1 200:None 204:None 208:None 212:None 216:None 220:None 224:-1 228:-1 232:-1 236:-1 240:-1 244:-1 248:None 252:None 256:None 260:None 264:None 268:None 272:None 276:None 280:None 284:None 288:None …
Shell cwd was reset to /w/project
```

</details>

**17:45 Runs Bash**

```sh
cd /tmp/s; cat > rest2.py <<'E'
from sbeam import *; from st import snap; import multiprocessing as mp
b=snap('/w/lab/new/any.bk2',[10384])[10384].raw
def go(x):
    F.f_load(ctypes.create_string_buffer(b,SZ)); F.f_dead()
    if x: fram[0x6e]=x&255; fram[0x6f]=x>>8; fram[0x7f]=0; fram[0x82]=0
    ev=[]; p=None
    for i in range(2300):
        F.f_frame(0); c=(int(fram[0xb6]),int(fram[0x12d]),int(fram[0xc3]),F.f_dead())
        if c!=p: ev.append((i,)+c); p=c
        if c[1] or c[3] or fram[0x5e]: break
    return x,i,ev[-10:],pos()
if __name__=='__main__':
    with mp.get_context('fork').Pool(8) as p: r=p.map(go,[0,196,197,198,199,200,201,202],chunksize=1)
    [print(q) for q in r]; sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python rest2.py; grep -n " \$b6$" dis.txt | head
```

<details><summary>Result</summary>

```text
(0, 1406, [(0, 0, 0, 2, 0), (1406, 0, 5, 2, 0)], (199, -48))
(196, 902, [(892, 27, 0, 0, 0), (893, 28, 0, 0, 0), (894, 29, 0, 0, 0), (895, 30, 0, 0, 0), (896, 31, 0, 0, 0), (897, 32, 0, 0, 0), (898, 33, 0, 0, 0), (899, 34, 0, 0, 0), (900, 35, 0, 0, 0), (902, 35, 0, 2, 0)], (311, -31))
(197, 902, [(892, 27, 0, 0, 0), (893, 28, 0, 0, 0), (894, 29, 0, 0, 0), (895, 30, 0, 0, 0), (896, 31, 0, 0, 0), (897, 32, 0, 0, 0), (898, 33, 0, 0, 0), (899, 34, 0, 0, 0), (900, 35, 0, 0, 0), (902, 35, 0, 2, 0)], (312, -31))
(198, 2299, [(0, 0, 0, 2, 0)], (313, -48))
(199, 2299, [(0, 0, 0, 2, 0)], (314, -48))
(200, 2299, [(0, 0, 0, 2, 0)], (315, -48))
(201, 2299, [(0, 0, 0, 2, 0)], (316, -48))
(202, 2299, [(0, 0, 0, 2, 0)], (317, -48))
[3 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**17:45 Opus**

The unpoked state gives the ending after 1,406 more frames, matching the judge. My poke forgot the camera offset. Fixed, and at pixel precision:

**17:45 Runs Bash**

```sh
cd /tmp/s; cat > rest.py <<'E'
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
E
timeout 80 venv/bin/python rest.py
```

<details><summary>Result</summary>

```text
x range: frames to the ending without input
150-152:-1  154-154:None  156-198:1406  200-216:-1  218-238:None  240-264:-1  266-286:None  288-312:-1  314-334:None  336-358:-1
Shell cwd was reset to /w/project
```

</details>

**17:45 Opus**

So anything that comes to rest between x=156 and 199 up there wins without input. Searching the whole last room for the earliest frame at which he can let go, frame by frame:

**17:45 Runs Bash**

```sh
cd /tmp/s; cat > e2.py <<'E'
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
E
timeout 100 venv/bin/python e2.py /w/lab/new/any.bk2 10232 0 3500
```

<details><summary>Result (failed)</summary>

```text
Exit code 124
```

</details>

**17:47 Opus**

The Python selection loop is the bottleneck now, not the emulation. Moving it into C, and running searches in the background from here on:

**17:47 Runs Bash**

```sh
cd /tmp/s/f && cat >> ext.cpp <<'E'
// selection for the beam: walk candidates in score order, skip seen states, keep at most `cap` per bucket
#include <vector>
static std::vector<uint64_t> seenT(1 << 22, 0), bk(1 << 18, 0); static std::vector<int> bc(1 << 18, 0); static size_t seenN = 0;
API void c_seen_clear() { std::fill(seenT.begin(), seenT.end(), 0); seenN = 0; }
API int c_select(const int64_t *order, const double *score, const uint64_t *key, const int64_t *bucket, int n, int width, int cap, int32_t *keep) {
  if (seenN > (1 << 21)) c_seen_clear(); std::fill(bk.begin(), bk.end(), 0); int m = 0;
  for (int i = 0; i < n && m < width; i++) { int64_t c = order[i]; if (score[c] <= -1e17) break; uint64_t k = key[c] | 1; size_t h = (k * 0x9E3779B97F4A7C15ull) >> 42; bool dup = false;
    while (seenT[h]) { if (seenT[h] == k) { dup = true; break; } h = (h + 1) & ((1 << 22) - 1); } if (dup) continue;
    if (bucket) { uint64_t b = (uint64_t)bucket[c] * 2 + 1; size_t g = (b * 0x9E3779B97F4A7C15ull) >> 46; while (bk[g] && bk[g] != b) g = (g + 1) & ((1 << 18) - 1); if (!bk[g]) { bk[g] = b; bc[g] = 0; } if (bc[g] >= cap) continue; bc[g]++; }
    seenT[h] = k; seenN++; keep[m++] = (int32_t)c; }
  return m; }
E
g++ -O3 -march=native -fPIC -shared -std=c++17 -fno-strict-aliasing -w ext.cpp -o libfast.so && cd .. && python3 - <<'E'
p='/tmp/s/sbeam.py'; s=open(p).read()
i=s.index("            order = np.argsort(-s, kind='stable'); keep = []; bk = {};"); j=s.index("            if not keep:")
s=s[:i]+"""            order = np.argsort(-s, kind='stable').astype(np.int64); kk = f[:, 16].astype(np.uint32).astype(np.uint64) << np.uint64(32) | f[:, 17].astype(np.uint32).astype(np.uint64); bb = np.ascontiguousarray(bucket(f)).astype(np.int64) if bucket else None
            kp = np.zeros(width, np.int32); vp = ctypes.c_void_p; m = F.c_select(order.ctypes.data_as(vp), s.ctypes.data_as(vp), kk.ctypes.data_as(vp), bb.ctypes.data_as(vp) if bb is not None else None, len(order), width, bucket.cap if bucket else 0, kp.ctypes.data_as(vp)); keep = kp[:m].tolist()
"""+s[j:]
s=s.replace("if seen_every and step % seen_every == 0: seen.clear()","if (seen_every and step % seen_every == 0) or step == 0: F.c_seen_clear()")
s=s.replace("self.commit([(i, c // na, acts[c % na]) for i, c in enumerate(keep)], k); ka = np.array(keep)","ka = kp[:m].copy(); self.commit(np.stack([np.arange(m), ka // na, np.array(acts)[ka % na]], 1), k)")
open(p,'w').write(s)
E
timeout 60 venv/bin/python t1.py | tail -3; (nohup timeout 170 venv/bin/python e2.py /w/lab/new/any.bk2 10232 0 3000 4 > out/e2_0.log 2>&1 &); (nohup timeout 170 venv/bin/python e2.py /w/lab/new/any.bk2 10232 1 3000 4 > out/e2_1.log 2>&1 &); sleep 1; echo started
```

<details><summary>Result</summary>

```text
  step 40 n 1500 best -160 x 330 y 320 v 1,0 st 0 64976 fps
0 65256.73896613659
[183 400  -1   0   0   0  14  64   0   0   0   2   2   0 104 160]
started
Shell cwd was reset to /w/project
```

</details>

**17:48 Opus**

While those run, the shoe route. The living room, the Hall of Chains and the Golden Chain on the SNES:

**17:48 Runs Bash**

```sh
cd /tmp/s; cat > rm.py <<'E'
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
E
venv/bin/python rm.py 08 42 48; cat out/e2_0.log out/e2_1.log
```

<details><summary>Result</summary>

```text
08 16 14 exits ['00', '00', '00', '00', '00', '00', '01', '00'] arr [(0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (3, 3), (3, 10)]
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
48 37 15 exits ['00', '00', '00', '00', '42', '00', '00', '00'] arr [(0, 0), (0, 0), (0, 0), (0, 0), (31, 139), (0, 0), (3, 8), (0, 0)]
  0 #####################################
  1 #####################################
  2 #####################################
  3 #####################################
  4 ##.................................##
  5 ##.................................##
  6 ##.S.*.*.$.$.$.$.$.$.$.$.$.$.$.$.$.##
… 9 more lines
```

</details>

**17:48 Opus thinks**

> The SNES has the same shortcut: chain at column 30 through the ceiling into 4.8, then out above the next door, costing about 90 frames versus roughly 220 saved at the start. I'm checking the Judge search next.

**17:48 Runs Bash**

```sh
sleep 20; cat /tmp/s/out/e2_0.log /tmp/s/out/e2_1.log; pgrep -fc e2.py; date
```

<details><summary>Result</summary>

```text
12
Sat Dec 26 10:49:16 MST 2026
```

</details>

**17:49 Opus**

While it runs, I'm giving the judge real snapshots (all its memory in one copyable block), so each new room can continue from an exact state instead of replaying from power-on.

**17:49 Runs Bash**

```sh
cd /tmp/s/j && cat > pre.h <<'E'
#include <stdint.h>
#include <time.h>
#include <string.h>
#include <stdlib.h>
#ifdef __cplusplus
#include <vector>
#include <string>
#include <algorithm>
extern "C" { void *j_malloc(size_t); void *j_realloc(void *, size_t); void j_free(void *); void *j_calloc(size_t, size_t); }
#else
void *j_malloc(size_t); void *j_realloc(void *, size_t); void j_free(void *); void *j_calloc(size_t, size_t);
#endif
#define malloc j_malloc
#define realloc j_realloc
#define free j_free
#define calloc j_calloc
E
cat > arena.c <<'E'
/* every allocation of the core comes from one static block, so that a snapshot is a copy of the library's writable memory */
#undef malloc
#undef realloc
#undef free
#undef calloc
#include <stdint.h>
#include <stddef.h>
#include <string.h>
#define CAP (40u << 20)
unsigned char j_arena[CAP] __attribute__((aligned(64))); size_t j_used;
void *j_malloc(size_t n) { size_t s = (n + 16 + 63) & ~(size_t)63; if (j_used + s > CAP) __builtin_trap(); unsigned char *p = j_arena + j_used; j_used += s; *(size_t *)p = n; return p + 64 - 48; }
void *j_calloc(size_t a, size_t b) { void *p = j_malloc(a * b); memset(p, 0, a * b); return p; }
void *j_realloc(void *p, size_t n) { void *q = j_malloc(n); if (p) { size_t o = *(size_t *)((unsigned char *)p - 16); memcpy(q, p, o < n ? o : n); } return q; }
void j_free(void *p) { (void)p; }
E
python3 - <<'E'
p='/tmp/s/j/judge.cpp'; s=open(p).read()
s+='''
// snapshots: the writable memory of this library (data, bss with the arena and the coroutine stacks)
void *operator new(size_t n) { return j_malloc(n); } void *operator new[](size_t n) { return j_malloc(n); } void operator delete(void *) noexcept {} void operator delete[](void *) noexcept {} void operator delete(void *, size_t) noexcept {} void operator delete[](void *, size_t) noexcept {}
extern "C" unsigned char j_arena[]; extern "C" size_t j_used; extern "C" unsigned char co_arena[];
static struct { uint8_t *p; size_t n; } reg[16]; static int nreg;
API void j_region(void *p, size_t n) { reg[nreg].p = (uint8_t *)p; reg[nreg++].n = n; }
API void *j_arena_at() { return j_arena; }
API size_t j_arena_used() { return j_used; }
API size_t j_ssize() { size_t n = 0; for (int i = 0; i < nreg; i++) n += reg[i].n; return n; }
API void j_save(uint8_t *o) { for (int i = 0; i < nreg; i++) { memcpy(o, reg[i].p, reg[i].n); o += reg[i].n; } }
API void j_load(const uint8_t *o) { auto r = reg; int m = nreg; for (int i = 0; i < m; i++) { memcpy(r[i].p, o, r[i].n); o += r[i].n; } }
'''
s=s.replace('struct { uint8_t *p; size_t n; } reg[16]; static int nreg;','struct { uint8_t *p; size_t n; } reg[16] __attribute__((section(".keep"))) = {{0, 0}}; static int nreg __attribute__((section(".keep"))) = 0;')
open(p,'w').write(s)
p='/tmp/s/j/build.sh'; s=open(p).read()
s=s.replace('gcc -c -O2 -fPIC -I. co.c -o "$O/co.o"','gcc -c -O2 -fPIC -I. co.c -o "$O/co.o"; gcc -c -O2 -fPIC arena.c -o "$O/arena.o"').replace('g++ -shared -o','g++ -shared -Wl,-Bsymbolic -o'); open(p,'w').write(s)
E
timeout 100 ./build.sh /tmp/s/j/obj2 2>&1 | grep -v "^$" | tail -4; nm -S /tmp/s/j/obj2/libjudge.so | grep -i "j_arena\|co_arena\| reg$\|nreg\|_edata\|_end\|__bss_start" ; readelf -SW obj2/libjudge.so | grep " \.data\| \.bss\|\.keep\|\.got\|data.rel" ; cat /tmp/s/out/e2_0.log /tmp/s/out/e2_1.log
```

<details><summary>Result</summary>

```text
cc1plus: note: unrecognized command-line option ‘-Wno-everything’ may have been intended to silence earlier diagnostics
FAILED bsnes/snes/smp/smp
FAILED bsnes/snes/cpu/cpu
-rwxr-xr-x 1 user user 16104 Dec 26 10:49 /tmp/s/j/obj2/libjudge.so
00000000000021f0 r __FRAME_END__
0000000000004020 d __TMC_END__
0000000002807000 0000000000400000 B co_arena
0000000000005080 0000000002800000 B j_arena
  [11] .plt.got          PROGBITS        0000000000001050 001050 000010 10  AX  0   0 16
  [21] .got              PROGBITS        0000000000003fc0 002fc0 000028 08  WA  0   0  8
  [22] .got.plt          PROGBITS        0000000000003fe8 002fe8 000028 08  WA  0   0  8
  [23] .data             PROGBITS        0000000000004010 003010 000010 00  WA  0   0  8
  [24] .bss              NOBITS          0000000000005000 003020 2c02000 00  WA  0   0 4096
Shell cwd was reset to /w/project
```

</details>

**17:49 Runs Bash**

```sh
cd /tmp/s/j; g++ -c -DHOOKS -DBIZHAWK -DPROFILE_COMPATIBILITY -DGAMEBOY -D_GNU_SOURCE -I. -Ibsnes -w -fpermissive -fPIC -std=gnu++11 -include pre.h bsnes/snes/cpu/cpu.cpp -o /dev/null 2>&1 | grep error | head -5; cat /tmp/s/out/e2_0.log /tmp/s/out/e2_1.log
```

<details><summary>Result</summary>

```text
./pre.h:13:16: error: declaration of ‘void* j_malloc(size_t) noexcept’ has a different exception specifier
./pre.h:16:16: error: declaration of ‘void* j_calloc(size_t, size_t) noexcept’ has a different exception specifier
./pre.h:14:17: error: declaration of ‘void* j_realloc(void*, size_t) noexcept’ has a different exception specifier
./pre.h:15:14: error: declaration of ‘void j_free(void*) noexcept’ has a different exception specifier
Shell cwd was reset to /w/project
```

</details>

**17:50 Runs Bash**

```sh
cd /tmp/s/j; python3 - <<'E'
p='/tmp/s/j/pre.h'; s=open(p).read()
s=s.replace('extern "C" { void *j_malloc(size_t); void *j_realloc(void *, size_t); void j_free(void *); void *j_calloc(size_t, size_t); }','#include <queue>\n#include <initializer_list>\n#include <utility>\n#include <functional>\n#include <stdio.h>\nextern "C" { void *j_malloc(size_t) noexcept; void *j_realloc(void *, size_t) noexcept; void j_free(void *) noexcept; void *j_calloc(size_t, size_t) n…
s=s.replace('#ifdef __cplusplus\n#include <vector>','#include <math.h>\n#include <ctype.h>\n#include <assert.h>\n#ifdef __cplusplus\n#include <vector>')
open(p,'w').write(s)
E
timeout 100 ./build.sh /tmp/s/j/obj2 2>&1 | grep -i "error\|FAILED\|libjudge.so" | head; cat > /tmp/s/jsnap.py <<'E'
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
    out = []
    for a, b in segs:
        if a <= at < b: out += [(a, at + used - a), (end, b - end)]
        elif a <= end < b: out.append((end, b - end))
        elif at + used <= a and b <= end: pass
        else: out.append((a, b - a))
    return [(a, n) for a, n in out if n > 0]
def jinit():
    init(); r = regions(); ck = ctypes.cast(J.j_region, ctypes.c_void_p).value
    for a, n in r: J.j_region(ctypes.c_void_p(a), ctypes.c_size_t(n))
    return sum(n for _, n in r)
def jsave(): b = ctypes.create_string_buffer(J.j_ssize()); J.j_save(b); return b
def jload(b): J.j_load(b)
E
cat > /tmp/s/tj.py <<'E'
from jsnap import *; import time,hashlib
print('snapshot bytes',jinit(),'arena',J.j_arena_used()); m=load('/w/lab/new/any.bk2'); W=wram(); h=lambda: hashlib.md5(W.tobytes()).hexdigest()[:12]; H=open('/tmp/s/out/any.hash').read().split('\n')
t=time.time()
for i in range(900): J.j_frame(m[i])
print('same as before:',h()==H[899],int(900/(time.time()-t)),'fps'); t=time.time(); b=jsave(); print('save',time.time()-t)
for i in range(900,1300): J.j_frame(m[i])
x=h(); t=time.time(); jload(b); print('load',time.time()-t,'back',h()==H[899])
for i in range(900,1300): J.j_frame(m[i])
print('after reload identical',h()==x, x==H[1299]); import sys; sys.stdout.flush(); os._exit(0)
E
cd /tmp/s; timeout 60 venv/bin/python tj.py; cat out/e2_0.log out/e2_1.log
```

<details><summary>Result</summary>

```text
-rwxr-xr-x 1 user user 1565216 Dec 26 10:50 /tmp/s/j/obj2/libjudge.so
/bin/bash: line 47: 13096 Illegal instruction        timeout 60 venv/bin/python tj.py
Shell cwd was reset to /w/project
```

</details>

**17:50 Runs Bash**

```sh
cd /tmp/s/j; python3 - <<'E'
p='arena.c'; s=open(p).read(); i=s.index('void *j_malloc')
s=s[:i]+'''static void *fl[40];   /* free lists by power of two; the lists live in the arena's own memory */
static int cls(size_t n) { int c = 6; while (((size_t)1 << c) < n) c++; return c; }
void *j_malloc(size_t n) { int c = cls(n + 16); unsigned char *p; if (fl[c]) { p = fl[c]; fl[c] = *(void **)p; } else { size_t s = (size_t)1 << c; if (j_used + s > CAP) __builtin_trap(); p = j_arena + j_used; j_used += s; } *(size_t *)p = n; return p + 16; }
void j_free(void *q) { if (!q) return; unsigned char *p = (unsigned char *)q - 16; int c = cls(*(size_t *)p + 16); *(void **)p = fl[c]; fl[c] = p; }
void *j_calloc(size_t a, size_t b) { void *p = j_malloc(a * b); memset(p, 0, a * b); return p; }
void *j_realloc(void *p, size_t n) { void *q = j_malloc(n); if (p) { size_t o = *(size_t *)((unsigned char *)p - 16); memcpy(q, p, o < n ? o : n); j_free(p); } return q; }
'''
open(p,'w').write(s)
p='judge.cpp'; s=open(p).read()
s=s.replace('void operator delete(void *) noexcept {} void operator delete[](void *) noexcept {} void operator delete(void *, size_t) noexcept {} void operator delete[](void *, size_t) noexcept {}','void operator delete(void *p) noexcept { j_free(p); } void operator delete[](void *p) noexcept { j_free(p); } void operator delete(void *p, size_t) noexcept { j_free(p); } void operator delete[](void *…
open(p,'w').write(s)
E
timeout 100 ./build.sh /tmp/s/j/obj2 2>&1 | grep -i "error\|FAILED" | head; cd /tmp/s; timeout 60 venv/bin/python tj.py; cat out/e2_0.log out/e2_1.log; pgrep -fc e2.py
```

<details><summary>Result (failed)</summary>

```text
Exit code 1
/bin/bash: line 15: 14765 Illegal instruction        timeout 60 venv/bin/python tj.py
0
```

</details>

**17:51 Runs Bash**

```sh
cd /tmp/s/j; grep -rn "malloc(\|calloc(" bsnes/snes bsnes/nall bsnes/target-libsnes --include=*.hpp --include=*.cpp | grep -v "gameboy" | head; sed -i 's/if (j_used + s > CAP) __builtin_trap();/if (j_used + s > CAP) { extern int printf(const char *, ...); printf("arena full: %zu asked, %zu used\\n", n, j_used); extern int fflush(void *); fflush(0); __builtin_trap(); }/' arena.c; gcc -c -O2 -fPIC -…
```

<details><summary>Result (failed)</summary>

```text
Exit code 1
bsnes/nall/vector.hpp:39:      T *copy = (T*)calloc(size, sizeof(T));
bsnes/nall/vector.hpp:207:      T *poolcopy = (T*)calloc(newsize, sizeof(T));
bsnes/nall/reference_array.hpp:82:      pool = (type_t**)malloc(sizeof(type_t*) * poolsize);
bsnes/nall/array.hpp:110:    pool = (T*)malloc(sizeof(T) * poolsize);            //allocate entire pool size,
bsnes/nall/array.hpp:238:    pool = (T**)malloc(sizeof(T*) * poolsize);
bsnes/nall/string/core.hpp:89:  data = (char*)malloc(size + 1);
bsnes/target-libsnes/libsnes_pwrap.cpp:181:		buf[id] = privbuf[id] = malloc(size);
arena full: 67108928 asked, 34116352 used
```

</details>

**17:51 Opus**

Only one allocation is huge: the memory map tables, 64 MB, which never change after loading. Those stay outside the snapshot:

**17:51 Runs Bash**

```sh
cd /tmp/s/j; python3 - <<'E'
p='arena.c'; s=open(p).read()
s=s.replace('void *j_malloc(size_t n) { int c','#include <sys/mman.h>\n/* blocks of 4 MB and more are the bus lookup tables: filled when the cartridge is loaded and constant from then on, so they stay out of the snapshot */\nvoid *j_malloc(size_t n) { if (n >= (4u << 20)) { size_t *b = mmap(0, n + 4096, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0); b[0] = n; return (char *)b + 16; }…
open(p,'w').write(s)
E
gcc -c -O2 -fPIC -w arena.c -o obj2/arena.o && g++ -shared -Wl,-Bsymbolic -o obj2/libjudge.so obj2/*.o -lm; cd ..; timeout 40 venv/bin/python tj.py 2>&1 | tail -5; (nohup timeout 400 venv/bin/python e2.py /w/lab/new/any.bk2 10232 0 2000 7 > out/e2_0.log 2>&1 &) ; sleep 0.1
```

<details><summary>Result</summary>

```text
malloc(): corrupted top size
Shell cwd was reset to /w/project
```

</details>

**17:51 Runs Bash**

```sh
cd /tmp/s; cat > tj2.py <<'E'
import sys
from jsnap import *
print('a',flush=True); init(); print('b',J.j_arena_used(),flush=True)
r=regions(); print(r,flush=True)
for a,n in r: J.j_region(ctypes.c_void_p(a),ctypes.c_size_t(n))
print('c',J.j_ssize(),flush=True)
for i in range(30): J.j_frame(0)
print('d',flush=True); b=jsave(); print('e',flush=True); jload(b); print('f',flush=True); J.j_frame(0); print('g',flush=True); os._exit(0)
E
timeout 20 venv/bin/python tj2.py 2>&1 | tail -9
```

<details><summary>Result</summary>

```text
a
b 15875520
[(129624509263872, 4096), (129624509267968, 15876224), (129624551211136, 16752512)]
c 32632832
d
e
f
g
Shell cwd was reset to /w/project
```

</details>

**17:52 Runs Bash**

```sh
cd /tmp/s; sed -i 's/for i in range(30): J.j_frame(0)/m=load("\/w\/lab\/new\/any.bk2"); W=wram()\nfor i in range(900): J.j_frame(m[i])/' tj2.py; timeout 20 venv/bin/python tj2.py 2>&1 | tail -6 | cut -c1-120; cat out/e2_0.log
```

<details><summary>Result</summary>

```text
[(130371921653760, 4096), (130371921657856, 15876224), (130371963601024, 16752512)]
c 32632832
d
e
f
g
Shell cwd was reset to /w/project
```

</details>

**17:52 Runs Bash**

```sh
cd /tmp/s; sed -i 's/^print(/print(/; s/)$/)/' tj.py; timeout 40 venv/bin/python -u tj.py 2>&1 | tail -6; cat out/e2_0.log
```

<details><summary>Result</summary>

```text
malloc(): corrupted top size
Shell cwd was reset to /w/project
```

</details>

**17:52 Runs Bash**

```sh
cd /tmp/s; for i in 1 2 3; do timeout 20 venv/bin/python tj2.py 2>&1 | tail -1; done; for i in 1 2 3; do timeout 30 venv/bin/python -u tj.py 2>&1 | tail -2; done; cat out/e2_0.log
```

<details><summary>Result</summary>

```text
g
g
g
malloc(): corrupted top size
malloc(): corrupted top size
malloc(): corrupted top size
Shell cwd was reset to /w/project
```

</details>

**17:52 Runs Bash**

```sh
cd /tmp/s; sed 's/^import sys/import sys,hashlib/' tj2.py > tj3.py; timeout 20 venv/bin/python tj3.py 2>&1 | tail -1; sed 's/^print(.b.*$/print("b",jinit(),flush=True)/; s/^r=regions.*$//; s/^for a,n in r.*$//' tj2.py > tj4.py; grep -n "jinit" tj4.py; timeout 20 venv/bin/python tj4.py 2>&1 | tail -2; sed -n 1,8p tj4.py
```

<details><summary>Result</summary>

```text
g
b 15876288
c 0
import sys
from jsnap import *
print('a',flush=True); init(); print('b',J.j_arena_used(),flush=True)


print('c',J.j_ssize(),flush=True)
m=load("/w/lab/new/any.bk2"); W=wram()
for i in range(900): J.j_frame(m[i])
Shell cwd was reset to /w/project
```

</details>

**17:52 Opus thinks**

> I'm building exact save states for the judge emulator so new rooms can be chained without replaying from power-on; one odd crash remains in the setup code. Meanwhile I'm searching for an earlier last input in the Judge's room.

**17:52 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
p='/tmp/s/jsnap.py'; s=open(p).read()
i=s.index('def jinit():'); j=s.index('def jsave():')
s=s[:i]+'''def jinit():
    init(); r = regions()
    for a, n in r: J.j_region(ctypes.c_void_p(a), ctypes.c_size_t(n))
    return J.j_ssize()
'''+s[j:]
open(p,'w').write(s)
E
timeout 40 venv/bin/python -u tj.py 2>&1 | tail -5; cat out/e2_0.log
```

<details><summary>Result</summary>

```text
malloc(): corrupted top size
Shell cwd was reset to /w/project
```

</details>

**17:53 Runs Bash**

```sh
cd /tmp/s/j; grep -rn "strdup\|realpath\|getcwd\|::free\|std::free\|posix_memalign" bsnes/snes bsnes/nall bsnes/target-libsnes judge.cpp | head -5; nm -D --undefined-only obj2/libjudge.so | awk '{print $2}' | tr '\n' ' ' | head -c 1500; sed -i 's/void j_free(void \*q) { if (!q) return;/extern unsigned char co_arena[]; void j_free(void *q) { if (!q) return; if (((unsigned char *)q < j_arena || (uns…
```

<details><summary>Result</summary>

```text
bsnes/snes/chip/icd2/interface/interface.cpp:116:void ICD2::freeSharedMemory(void* ptr) { SNES::interface()->freeSharedMemory(ptr); }
bsnes/nall/platform.hpp:70:  #define getcwd      _getcwd
bsnes/nall/platform.hpp:102:  inline char* realpath(const char *filename, char *resolvedname) {
bsnes/nall/platform.hpp:122:  inline char* getcwd(char *path) {
bsnes/nall/platform.hpp:126:    //_wgetcwd(fp, _MAX_PATH);
_ITM_deregisterTMCloneTable _ITM_registerTMCloneTable _Unwind_Resume@GCC_3.0 _ZSt20__throw_length_errorPKc@GLIBCXX_3.4 _ZTIPKc@CXXABI_1.3 _ZTVN10__cxxabiv117__class_type_infoE@CXXABI_1.3 _ZTVN10__cxxabiv120__si_class_type_infoE@CXXABI_1.3 _ZTVN10__cxxabiv121__vmi_class_type_infoE@CXXABI_1.3 __assert_fail@GLIBC_2.2.5 __cxa_allocate_exception@CXXABI_1.3 __cxa_atexit@GLIBC_2.2.5 __cxa_begin_catch@CXX…
Shell cwd was reset to /w/project
```

</details>

**17:53 Opus**

Found it: the core's string class allocates with `strdup`, which bypassed my allocator. One macro fixes it.

**17:53 Runs Bash**

```sh
cd /tmp/s/j; echo '#define strdup j_strdup' >> pre.h; sed -i 's/void \*j_calloc(size_t, size_t) noexcept; }/void *j_calloc(size_t, size_t) noexcept; char *j_strdup(const char *) noexcept; }/' pre.h; echo 'char *j_strdup(const char *s) { size_t n = strlen(s) + 1; return memcpy(j_malloc(n), s, n); }' >> arena.c; timeout 100 ./build.sh /tmp/s/j/obj2 2>&1 | grep -i "error\|FAILED" | head -4; cd ..; ti…
```

<details><summary>Result</summary>

```text
snapshot bytes 32636928 arena 15876480
same as before: True 466 fps
save 0.02396535873413086
load 0.11270546913146973 back True
after reload identical True True
seed 0 found 0 111s
Shell cwd was reset to /w/project
```

</details>

**17:53 Opus thinks**

> The judge now has exact save states, the last piece of infrastructure. I'm using the existing run as the scoring measure, so the search can find states ahead of it in any room, including outside the map.

**17:54 Runs Bash**

```sh
cd /tmp/s/f && cat >> ext.cpp <<'E'
// how long would the reference run still need from here? best over its frames of: frames left + distance in frames + mismatch
API void c_ref(const int32_t *ref, int T, const int32_t *f, int n, float vx, float vy, float wv, float wf, float *out, int32_t *at) {
#pragma GCC ivdep
  for (int i = 0; i < n; i++) { const int32_t *q = f + i * NF; float b = 1e9f; int bj = 0; float x = q[0], y = q[1], v = q[2], w = q[3]; int fc = q[7] != 0, in = q[28] == 2, st = q[4];
    for (int j = 0; j < T; j++) { const int32_t *r = ref + j * 8; float dx = x - r[0], dy = y - r[1]; if (dx < 0) dx = -dx; if (dy < 0) dy = -dy; float dv = v - r[2], dw = w - r[3]; if (dv < 0) dv = -dv; if (dw < 0) dw = -dw;
      float c = (T - j) + (dx * vx > dy * vy ? dx * vx : dy * vy) + wv * dv + 0.3f * wv * dw + (fc != r[4] ? wf : 0) + (in != r[5] ? 3 : 0) + (st != r[6] ? 0.5f * wf : 0); if (c < b) b = c, bj = j; }
    out[i] = b; at[i] = bj; } }
E
g++ -O3 -march=native -fPIC -shared -std=c++17 -fno-strict-aliasing -ffast-math -w ext.cpp -o libfast.so; cat > /tmp/s/ref.py <<'E'
"""Search guided by a reference run of the same room."""
from sbeam import *
class Ref:
    def __init__(self, full, inputs):
        F.f_load(full); F.f_dead(); self.inp = list(inputs); r = []; self.keys = {}
        for i, b in enumerate(inputs):
            F.f_frame(b); f = feat(); r.append((f[0], f[1], f[2], f[3], int(f[7] != 0), int(f[28] == 2), f[4], 0)); self.keys[(int(f[16]), int(f[17]))] = i
        self.r = np.ascontiguousarray(np.array(r, np.int32)); self.T = len(r)
    def left(self, f, vx=0.25, vy=0.2, wv=1.5, wf=1.0, lo=0):
        f = np.ascontiguousarray(f); o = np.zeros(len(f), np.float32); a = np.zeros(len(f), np.int32); r = self.r[lo:]
        F.c_ref(r.ctypes.data_as(ctypes.c_void_p), len(r), f.ctypes.data_as(ctypes.c_void_p), len(f), ctypes.c_float(vx), ctypes.c_float(vy), ctypes.c_float(wv), ctypes.c_float(wf), o.ctypes.data_as(ctypes.c_void_p), a.ctypes.data_as(ctypes.c_void_p)); return o
def lost(f):
    """frames he still loses to acceleration at the current speed and counter (the later counters taken as full)"""
    cap = f[:, 11].astype(float); v = np.abs(f[:, 2]).astype(float); c = f[:, 31].astype(float); full = np.array([0.0, 8, 16, 24, 32, 0, 0, 0, 0]); out = np.zeros(len(f))
    for u in range(4): out += np.where((v <= u) & (u < cap), np.where(v == u, c, full[u]) * (1 - u / cap), 0)
    return out
E
cat > /tmp/s/e2b.py <<'E'
"""e2b.py <movie> <control frame> <seeds> <width> <procs> <from>: the last room again, guided by the run that is there"""
import pickle; from ref import *; from st import snap
mv,fr,seeds,W,procs,a0=sys.argv[1],int(sys.argv[2]),[int(q) for q in sys.argv[3].split(',')],int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6])
rom=open(ROM,'rb').read(); T=np.array(list(rom[0x4942:0x4942+48])); D=np.concatenate([[0],np.cumsum(T[1:])]); s=snap(mv,[fr])[fr]; m=load(mv); ref=m[fr:]
R=Ref(s,ref+[0]*2); bm=Beam(W,14,procs); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','LRB','D','l')]
def goal(f): sk=np.clip(f[:,6],0,47); rest=f[:,0]-D[sk]; return (f[:,1]<=-44)&(f[:,2]<=0)&(rest<=199)&(rest>=157)&(f[:,0]<330)
best=len(ref)
for sd in seeds:
    rng=np.random.default_rng(sd); F.f_load(s); F.f_dead(); [F.f_frame(q) for q in ref[:a0]]; s1=fsave(); t=time.time()
    b=lambda f:(f[:,0]>>1)*65536*4+((f[:,1]+300)>>2)*64+(f[:,2]+8)*2+(f[:,7]!=0); b.cap=[4,8,3][sd%3]; nz=[1.0,3.0,0.3][sd%3]
    r=bm.run(s1,A,lambda f:-R.left(f)-lost(f)*0.7+rng.random(len(f))*nz,goal,maxsteps=best-a0+1,k=1,prune=lambda f:(f[:,4]==15)|(f[:,11]<4),bucket=b,collect=80,linger=2)
    print('seed',sd,'goals',len(r),min([len(q) for q,_ in r])+a0+fr if r else '',f'{time.time()-t:.0f}s',flush=True); good=[]
    for q,f in sorted(r,key=lambda z:len(z[0])):
        q=ref[:a0]+list(q); n=len(q)
        while n>0 and q[n-1]==0: n-=1
        F.f_load(s); F.f_dead(); e=None
        for i in range(1900):
            F.f_frame(q[i] if i<n else 0)
            if fram[0x12d]==5: e=i+1; break
            if fram[0x74]==15 or fram[0x5e] or (i>900 and pos()[1]>0): break
        if e: good.append((n,e,q[:n],pos()[0]))
        if len(good)>=3: break
    for g in good[:2]: print('   last input at',fr+g[0],'ending at',fr+g[1],'rest x',g[3],flush=True)
    if good: best=min(best,min(good)[0]); pickle.dump(min(good),open(f'out/e2b_{fr}_{fr+min(good)[0]}.pkl','wb'))
bm.close(); sys.stdout.flush(); os._exit(0)
E
cd /tmp/s; (nohup timeout 500 venv/bin/python e2b.py /w/lab/new/any.bk2 10232 0,1,2 1200 7 0 > out/e2b.log 2>&1 &); sleep 40; cat out/e2b.log
```

<details><summary>Result</summary>

```text
Shell cwd was reset to /w/project
```

</details>

**17:55 Runs Bash**

```sh
sleep 25; cat /tmp/s/out/e2b.log; ps aux | grep -c "[e]2b.py"; cd /tmp/s; venv/bin/python rm.py 00 66 40 | cut -c1-60
```

<details><summary>Result</summary>

```text
9
00 25 29 exits ['10', '20', '30', '66', '50', '60', '70', '0
  0 #########################
  1 #.......................#
  2 #.......................#
  3 #.......................#
  4 #.......................#
  5 #.......................#
  6 #...........6...........#
  7 #.........?---?.........#
  8 #........?.....?........#
  9 #.......?.......?.......#
[8 lines of game data left out]
 18 #........?.....?........#
 19 #.......?.......?.......#
[9 lines of game data left out]
66 29 14 exits ['00', '00', '00', '00', '40', '00', '00', '0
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
40 40 39 exits ['00', '40', '40', '00', '66', '46', '41', '0
  0 ########################################
  1 ########################################
  2 #####|...............|.######.......|.##
  3 #####|...............|.######.......|.##
  4 #####|...............|..|.###.......|.##
  5 ##.|.|...............|..|.###...6...|.##
  6 ##.|.|.######^.......|..|.#########.|.##
  7 ##.|.|.#######..........|.#########.|.##
… 7 more lines
```

</details>

**17:55 Runs Bash**

```sh
cd /tmp/s; cat out/e2b.log; cat > prof.py <<'E'
import cProfile,pstats; from ref import *; from st import snap
s=snap('/w/lab/new/any.bk2',[10232])[10232]; m=load('/w/lab/new/any.bk2')[10232:]; R=Ref(s,m); bm=Beam(1200,14,2); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','LRB','D','l')]; rng=np.random.default_rng(0)
b=lambda f:(f[:,0]>>1)*65536*4+((f[:,1]+300)>>2)*64+(f[:,2]+8)*2+(f[:,7]!=0); b.cap=4
p=cProfile.Profile(); p.enable(); t=time.time(); bm.run(s,A,lambda f:-R.left(f)-lost(f)*0.7+rng.random(len(f)),lambda f:f[:,0]<-900,maxsteps=25,k=1,bucket=b); print(time.time()-t,bm.frames,len(bm.front)); p.disable(); pstats.Stats(p).sort_stats('tottime').print_stats(8); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python prof.py | grep -v "^$" | head -24
```

<details><summary>Result</summary>

```text
seed 0 goals 0  78s
17.768484354019165 223817 1200
         6701 function calls in 17.763 seconds
   Ordered by: internal time
   List reduced from 75 to 8 due to restriction <8>
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
      204   17.247    0.085   17.247    0.085 {built-in method posix.read}
        1    0.167    0.167   17.768   17.768 /tmp/s/sbeam.py:51(run)
       25    0.126    0.005    0.129    0.005 /tmp/s/ref.py:9(left)
      102    0.114    0.001    0.114    0.001 {built-in method posix.write}
       25    0.027    0.001    0.035    0.001 /tmp/s/ref.py:12(lost)
       25    0.015    0.001    0.015    0.001 {method 'argsort' of 'numpy.ndarray' objects}
      250    0.010    0.000    0.010    0.000 {method 'astype' of 'numpy.ndarray' objects}
      102    0.006    0.000    0.006    0.000 {method 'dump' of '_pickle.Pickler' objects}
Shell cwd was reset to /w/project
```

</details>

**17:56 Opus**

The Judge's room is expensive: 6,500 frames/s per process. Before throwing CPU at it, where does the program spend its time? Purely visual routines could be skipped if they don't influence the game.

**17:56 Runs Bash**

```sh
cd /tmp/s; tail -n 3 out/e2b.log; cat > /tmp/s/f/prof.cpp <<'E'
#define PROFILE 1
#include "fast.cpp"
E
cd f && sed 's/if (covmap) covmap\[PC24\] = 1;/if (covmap) { ((u32*)covmap)[S.pc]++; }/' fast.cpp > fastp.cpp && g++ -O3 -march=native -fPIC -shared -std=c++17 -fno-strict-aliasing -w fastp.cpp -o libprof.so && cd .. && cat > hot.py <<'E'
import os; os.environ['FAST']='/tmp/s/f/libprof.so'
import sys; from fa import *; 
import bisect,re
b=open(sys.argv[1],'rb').read(); n=int(sys.argv[2]); m=load('/w/lab/new/any.bk2'); fr=int(sys.argv[1].split('.')[-1]); F.f_load(ctypes.create_string_buffer(b,SZ)); c=np.zeros(65536,np.uint32); F.f_cover(c.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)))
for i in range(n): F.f_frame(m[fr+i] if fr+i<len(m) else 0)
F.f_cover(None); subs=sorted({int(x[1:],16)&0xffff for l in open('dis.txt') for x in re.findall(r'JSR (\$[0-9a-f]{6})',l)}); tot={}
for a in np.nonzero(c)[0]:
    k=subs[max(0,bisect.bisect_right(subs,int(a))-1)]; tot[k]=tot.get(k,0)+int(c[a])
s=sum(tot.values()); print('instructions per frame',s//n); print(' '.join(f'{k:04x}:{100*v/s:.1f}%' for k,v in sorted(tot.items(),key=lambda z:-z[1])[:22])); sys.stdout.flush(); os._exit(0)
E
timeout 30 venv/bin/python hot.py snap/any.bk2.10232 100; timeout 30 venv/bin/python hot.py snap/any.bk2.4557 100
```

<details><summary>Result (failed)</summary>

```text
Exit code 134
seed 0 goals 0  78s
Traceback (most recent call last):
  File "/tmp/s/hot.py", line 8, in <module>
    k=subs[max(0,bisect.bisect_right(subs,int(a))-1)]; tot[k]=tot.get(k,0)+int(c[a])
      ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
IndexError: list index out of range
/bin/bash: line 16: 16805 Aborted                    timeout 30 venv/bin/python hot.py snap/any.bk2.10232 100
Traceback (most recent call last):
  File "/tmp/s/hot.py", line 8, in <module>
    k=subs[max(0,bisect.bisect_right(subs,int(a))-1)]; tot[k]=tot.get(k,0)+int(c[a])
      ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
IndexError: list index out of range
/bin/bash: line 16: 16826 Aborted                    timeout 30 venv/bin/python hot.py snap/any.bk2.4557 100
```

</details>

**17:56 Runs Bash**

```sh
cd /tmp/s; grep -m2 "JSR" dis.txt; sed -i "s/r'JSR (\\\\\$\[0-9a-f\]{6})'/r'JSR .([0-9a-f]{4})'/; s/int(x\[1:\],16)/int(x,16)/" hot.py; grep -n "findall" hot.py | cut -c1-140; timeout 30 venv/bin/python hot.py snap/any.bk2.10232 100; timeout 30 venv/bin/python hot.py snap/any.bk2.4557 100
```

<details><summary>Result</summary>

```text
[2 lines of game data left out]
6:F.f_cover(None); subs=sorted({int(x,16)&0xffff for l in open('dis.txt') for x in re.findall(r'JSR .([0-9a-f]{4})',l)}); tot={}
instructions per frame 10007
a93d:33.2% adfa:14.8% af31:10.3% a22e:7.5% ab3b:6.6% b8a8:5.2% bd94:4.0% a6fe:3.2% d67a:2.4% cff1:1.7% dc39:1.7% c1d3:1.6% ca32:0.9% d05c:0.8% c41a:0.8% c690:0.6% d607:0.5% c226:0.5% 8406:0.4% b9f6:0.4% afeb:0.3% c7ae:0.3%
instructions per frame 7403
adfa:16.8% a93d:11.2% af31:10.2% a22e:9.0% d67a:7.6% b8a8:7.3% bd94:5.4% 9e23:4.7% a6fe:4.4% cd65:3.1% a900:2.4% c1d3:2.1% cff1:2.1% 9eae:1.7% d607:1.5% ca32:1.2% d05c:1.1% c41a:1.0% c690:0.8% c226:0.6% 8406:0.5% b9f6:0.5%
Shell cwd was reset to /w/project
```

</details>

**17:57 Opus thinks**

> The interpreter manages only 65 million instructions per second, so I'm rewriting its core with register locals, direct page tables and threaded dispatch. The old version stays as the reference for testing.

**17:57 Runs Bash**

```sh
cd /tmp/s/f && cp fast.cpp fast_ref.cpp && g++ -O3 -march=native -fPIC -shared -std=c++17 -fno-strict-aliasing -w fast_ref.cpp -o libref.so && python3 - <<'E'
s=open('/tmp/s/f/fast.cpp').read()
# 1. page tables
s=s.replace("static inline u8 rd(u32 a) {","static u8 *RP[2048], *WP[2048];   // 8 KB pages; null = hardware registers or nothing\nstatic u8 slow_rd(u32 a);\nstatic inline u8 rd(u32 a) { u8 *p = RP[a >> 13 & 2047]; if (__builtin_expect(p != 0, 1)) return p[a & 0x1fff]; return slow_rd(a); }\nstatic __attribute__((noinline)) u8 slow_rd(u32 a) {",1)
s=s.replace("static inline void wr(u32 a, u8 v) {","static __attribute__((noinline)) void slow_wr(u32 a, u8 v);\nstatic inline void wr(u32 a, u8 v) { u8 *p = WP[a >> 13 & 2047]; if (__builtin_expect(p != 0, 1)) { p[a & 0x1fff] = v; return; } slow_wr(a, v); }\nstatic __attribute__((noinline)) void slow_wr(u32 a, u8 v) {",1)
s=s.replace("API int f_init(const char *path) {","static void maps() { for (u32 i = 0; i < 2048; i++) { u32 b = i >> 3, o = (i & 7) << 13; RP[i] = WP[i] = 0; if ((b & 0xfe) == 0x7e) RP[i] = WP[i] = R + ((b & 1) << 16 | o); else if ((b & 0x40) == 0 && o == 0) RP[i] = WP[i] = R; else if (o >= 0x8000) RP[i] = rom + (((b & 0x7f) << 15 | (o & 0x7fff)) & (romn - 1)); } }\nAPI int f_init(const char *path…
# 2. registers in locals inside core()
i=s.index("// runs until WAI, or until S.cyc"); j=s.index("static int runcpu(int32_t stop) {"); c=s[i:j]
import re
head="""#define LOADR u16 rA = S.a, rX = S.x, rY = S.y, rS = S.s; u32 rPC = S.pc; const u16 rD = S.d; u32 rDB = (u32)S.db << 16; int32_t rCY = S.cyc; u32 fN = S.n, fZ = S.z, fC = S.c, fV = S.v; const u8 *code = rom;
#define SAVER (S.a = rA, S.x = rX, S.y = rY, S.s = rS, S.pc = rPC, S.db = rDB >> 16, S.cyc += rCY - cy0, S.n = fN, S.z = fZ, S.c = fC, S.v = fV)
"""
open('/tmp/s/f/core_old.txt','w').write(c)
open('/tmp/s/f/fast_pt.cpp','w').write(s)
E
g++ -O3 -march=native -fPIC -shared -std=c++17 -fno-strict-aliasing -w fast_pt.cpp -o libpt.so; cat > /tmp/s/spd.py <<'E'
import os,sys; os.environ['FAST']=sys.argv[1]
from fa import *; import time,hashlib
m=load('/w/lab/new/any.bk2'); out=[]
for fr,n in ((10232,900),(4557,700),(2839,380),(7681,600)):
    b=open(f'snap/any.bk2.{fr}','rb').read(); F.f_load(ctypes.create_string_buffer(b,SZ)); t=time.time(); cy=0
    for i in range(n): F.f_frame(m[fr+i] if fr+i<len(m) else 0); cy=(cy*31+F.f_cyc())&0xffffffff
    out.append((fr,int(n/(time.time()-t)),hashlib.md5(fram.tobytes()).hexdigest()[:8],cy&0xffff))
print(sys.argv[1][-10:],out,flush=True); os._exit(0)
E
cd /tmp/s; venv/bin/python spd.py /tmp/s/f/libref.so; venv/bin/python spd.py /tmp/s/f/libpt.so
```

<details><summary>Result</summary>

```text
/libref.so [(10232, 5565, '17a9f531', 982), (4557, 10331, '06593c8e', 44480), (2839, 8666, '86d84bef', 52744), (7681, 9950, '8ddf99d0', 38046)]
f/libpt.so [(10232, 15773, '17a9f531', 982), (4557, 11830, '06593c8e', 44480), (2839, 7511, '86d84bef', 52744), (7681, 18797, '8ddf99d0', 38046)]
Shell cwd was reset to /w/project
```

</details>

**17:58 Opus**

Twice as fast already, with identical memory and cycle counts. Now the registers:

**17:58 Runs Bash**

```sh
cd /tmp/s/f && python3 - <<'E'
import re
s=open('fast_pt.cpp').read(); i=s.index("// runs until WAI, or until S.cyc"); j=s.index("static int runcpu(int32_t stop) {"); c=s[i:j]
for n in ('nz','seta','adc','sbc','cmp'): c=re.sub(r'\b'+n+r'<(M|X|0|1)>\(',lambda m:n.upper()+'_('+m.group(1)+', ',c)
c=re.sub(r'\bpush16\(','PUSH16(',c); c=re.sub(r'\bpull16\(\)','PULL16()',c); c=re.sub(r'\bpush\(','PUSH(',c); c=re.sub(r'\bpull\(\)','PULL()',c); c=re.sub(r'\bgetp\(\)','GETP()',c); c=re.sub(r'\bsetp\(','SETP(',c)
c=c.replace("S.db << 16) +","0) + rDB +").replace("#define DBA(o) (((u32)0) + rDB + (o) & 0xffffff)","#define DBA(o) ((rDB + (o)) & 0xffffff)")
for a,b in (('a','rA'),('x','rX'),('y','rY'),('s','rS'),('d','rD'),('pc','rPC'),('cyc','rCY'),('n','fN'),('z','fZ'),('c','fC'),('v','fV'),('dec','rDEC')): c=re.sub(r'\bS\.'+a+r'\b',b,c)
c=c.replace("PUSH(S.db)","PUSH(rDB >> 16)").replace("S.db = PULL(); NZ_(1, S.db)","rDB = (u32)PULL() << 16; NZ_(1, rDB >> 16)").replace("S.db = db;","rDB = (u32)db << 16;")
c=c.replace("#define F8() rd((u32)S.pb << 16 | rPC++)","#define F8() (code[rPC++ & 0x7fff])").replace("#define PC24 ((u32)S.pb << 16 | rPC)","#define PCX rPC").replace("if (covmap) covmap[PC24] = 1;","")
c=c.replace("  const int W = M ? 0 : 8, XW = X ? 0 : 8;","  const int W = M ? 0 : 8, XW = X ? 0 : 8; LOADR")
c=re.sub(r'return ([0-4]);',r'{ SAVER; return \1; }',c); c=c.replace("#define MODE return 2","#define MODE { SAVER; return 2; }")
c=c.replace("S.waiting = 1; { SAVER; return 1; }","S.waiting = 1; SAVER; return 1;")
c=c.replace("if (stop > 0 && rCY >= stop) { SAVER; return 0; }","if (__builtin_expect(rCY >= lim, 0)) { SAVER; return 0; }")
c=c.replace("load<M>(","LD_(M, ").replace("load<X>(","LD_(X, ").replace("store<M>(","ST_(M, ").replace("store<X>(","ST_(X, ")
mac='''
#define LOADR u16 rA = S.a, rX = S.x, rY = S.y, rS = S.s; u32 rPC = S.pc; const u8 *code = rom; u16 rD = S.d; u32 rDB = (u32)S.db << 16; int32_t rCY = S.cyc; S.cyc = 0; u32 fN = S.n, fZ = S.z, fC = S.c, fV = S.v, rDEC = S.dec; const int32_t lim = stop > 0 ? stop : 0x7fffffff;
#define SAVER (S.a = rA, S.x = rX, S.y = rY, S.s = rS, S.pc = rPC, S.d = rD, S.db = rDB >> 16, S.cyc += rCY, S.n = fN, S.z = fZ, S.c = fC, S.v = fV, S.dec = rDEC)
#define RELOADP (fN = S.n, fZ = S.z, fC = S.c, fV = S.v, rDEC = S.dec, rX = S.x, rY = S.y)
#define SPILLP (S.n = fN, S.z = fZ, S.c = fC, S.v = fV, S.dec = rDEC, S.x = rX, S.y = rY)
#define GETP() (SPILLP, getp())
#define SETP(p) (SPILLP, setp(p), RELOADP)
#define NZ_(M8, V) do { u32 q_ = (V); if (M8) { fN = q_ >> 7 & 1; fZ = !(q_ & 0xff); } else { fN = q_ >> 15 & 1; fZ = !(q_ & 0xffff); } } while (0)
#define SETA_(M8, V) do { u32 w_ = (V); if (M8) rA = (rA & 0xff00) | (w_ & 0xff); else rA = w_; NZ_(M8, w_); } while (0)
#define CMP_(M8, L, V) do { u32 l_ = (L), v_ = (V); if (M8) { l_ &= 0xff; v_ &= 0xff; } else { l_ &= 0xffff; v_ &= 0xffff; } fC = l_ >= v_; NZ_(M8, l_ - v_); } while (0)
#define ADC_(M8, V) do { u16 v_ = (V); if (!rDEC) { u32 a_ = M8 ? rA & 0xff : rA, b_ = M8 ? v_ & 0xff : v_, r_ = a_ + b_ + fC; fV = (~(a_ ^ b_) & (a_ ^ r_) & (M8 ? 0x80 : 0x8000)) != 0; fC = r_ > (M8 ? 0xffu : 0xffffu); SETA_(M8, r_); } else { S.a = rA; S.c = fC; S.dec = 1; adc<M8>(v_); rA = S.a; fC = S.c; fN = S.n; fZ = S.z; fV = S.v; } } while (0)
#define SBC_(M8, V) do { u16 v_ = (V); if (!rDEC) { u32 a_ = M8 ? rA & 0xff : rA, b_ = M8 ? (u8)~v_ : (u16)~v_, r_ = a_ + b_ + fC; fV = (~(a_ ^ b_) & (a_ ^ r_) & (M8 ? 0x80 : 0x8000)) != 0; fC = r_ > (M8 ? 0xffu : 0xffffu); SETA_(M8, r_); } else { S.a = rA; S.c = fC; S.dec = 1; sbc<M8>(v_); rA = S.a; fC = S.c; fN = S.n; fZ = S.z; fV = S.v; } } while (0)
#define PUSH(V) do { R[rS & 0x1fff] = (V); rS--; } while (0)
#define PULL() (rS++, R[rS & 0x1fff])
#define PUSH16(V) do { u32 p_ = (V); PUSH(p_ >> 8); PUSH(p_); } while (0)
#define PULL16() (T1 = PULL(), (u16)(T1 | PULL() << 8))
#define LD_(M8, A) (M8 ? (u16)rd(A) : rd16(A))
#define ST_(M8, A, V) do { if (M8) wr(A, V); else wr16(A, V); } while (0)
'''
s=s[:i]+mac+c+s[j:]
s=s.replace("API u32 f_pc() { return PC24; }","API u32 f_pc() { return S.pc; }")
open('fast.cpp','w').write(s)
E
g++ -O3 -march=native -fPIC -shared -std=c++17 -fno-strict-aliasing -w fast.cpp -o libnew.so 2>&1 | grep error | head -20
```

<details><summary>Result</summary>

```text
fast.cpp:89:23: error: expected primary-expression before ‘do’ [-Wtemplate-body]
fast.cpp:89:23: error: expected ‘)’ before ‘do’ [-Wtemplate-body]
fast.cpp:89:23: error: expected primary-expression before ‘do’ [-Wtemplate-body]
fast.cpp:89:23: error: expected ‘)’ before ‘do’ [-Wtemplate-body]
fast.cpp:89:23: error: expected primary-expression before ‘do’ [-Wtemplate-body]
fast.cpp:89:23: error: expected ‘)’ before ‘do’ [-Wtemplate-body]
fast.cpp:89:23: error: expected primary-expression before ‘do’ [-Wtemplate-body]
fast.cpp:89:23: error: expected ‘)’ before ‘do’ [-Wtemplate-body]
fast.cpp:89:23: error: expected primary-expression before ‘do’ [-Wtemplate-body]
fast.cpp:89:23: error: expected ‘)’ before ‘do’ [-Wtemplate-body]
fast.cpp:89:23: error: expected primary-expression before ‘do’ [-Wtemplate-body]
fast.cpp:89:23: error: expected ‘)’ before ‘do’ [-Wtemplate-body]
fast.cpp:89:23: error: expected primary-expression before ‘do’ [-Wtemplate-body]
fast.cpp:89:23: error: expected ‘)’ before ‘do’ [-Wtemplate-body]
fast.cpp:89:23: error: expected primary-expression before ‘do’ [-Wtemplate-body]
fast.cpp:89:23: error: expected ‘)’ before ‘do’ [-Wtemplate-body]
fast.cpp:89:23: error: expected primary-expression before ‘do’ [-Wtemplate-body]
fast.cpp:89:23: error: expected ‘)’ before ‘do’ [-Wtemplate-body]
fast.cpp:89:23: error: expected primary-expression before ‘do’ [-Wtemplate-body]
fast.cpp:89:23: error: expected ‘)’ before ‘do’ [-Wtemplate-body]
Shell cwd was reset to /w/project
```

</details>

**17:58 Runs Bash**

```sh
cd /tmp/s/f && sed -i 's/^#define ST_(M8, A, V) .*/#define ST_(M8, A, V) (M8 ? wr(A, V) : wr16(A, V))/' fast.cpp && g++ -O3 -march=native -fPIC -shared -std=c++17 -fno-strict-aliasing -w fast.cpp -o libnew.so 2>&1 | grep error | sort | uniq -c | head; cd ..; venv/bin/python spd.py /tmp/s/f/libref.so; venv/bin/python spd.py /tmp/s/f/libnew.so; tail -n 4 out/e2b.log
```

<details><summary>Result</summary>

```text
/libref.so [(10232, 9765, '17a9f531', 982), (4557, 14115, '06593c8e', 44480), (2839, 12860, '86d84bef', 52744), (7681, 15730, '8ddf99d0', 38046)]
/libnew.so [(10232, 13190, '17a9f531', 982), (4557, 19105, '06593c8e', 44480), (2839, 17934, '86d84bef', 52744), (7681, 20776, '8ddf99d0', 38046)]
seed 0 goals 0  78s
seed 1 goals 0  79s
seed 2 goals 0  73s
Shell cwd was reset to /w/project
```

</details>

**17:59 Runs Bash**

```sh
cd /tmp/s; for i in 1 2; do venv/bin/python spd.py /tmp/s/f/libpt.so; venv/bin/python spd.py /tmp/s/f/libnew.so; done; cd f; g++ -O2 -fno-gcse -fno-crossjumping -march=native -fPIC -shared -std=c++17 -fno-strict-aliasing -w fast.cpp -o libo2.so; which clang++ && clang++ -O3 -march=native -fPIC -shared -std=c++17 -fno-strict-aliasing -w fast.cpp -o libcl.so 2>&1 | grep error | head -3; cd ..; venv/…
```

<details><summary>Result</summary>

```text
f/libpt.so [(10232, 15136, '17a9f531', 982), (4557, 23437, '06593c8e', 44480), (2839, 18635, '86d84bef', 52744), (7681, 23144, '8ddf99d0', 38046)]
/libnew.so [(10232, 20799, '17a9f531', 982), (4557, 26035, '06593c8e', 44480), (2839, 22853, '86d84bef', 52744), (7681, 28391, '8ddf99d0', 38046)]
f/libpt.so [(10232, 15992, '17a9f531', 982), (4557, 19176, '06593c8e', 44480), (2839, 18798, '86d84bef', 52744), (7681, 26190, '8ddf99d0', 38046)]
/libnew.so [(10232, 16358, '17a9f531', 982), (4557, 19454, '06593c8e', 44480), (2839, 12103, '86d84bef', 52744), (7681, 22454, '8ddf99d0', 38046)]
/usr/bin/clang++
f/libo2.so [(10232, 14337, '17a9f531', 982), (4557, 18329, '06593c8e', 44480), (2839, 17265, '86d84bef', 52744), (7681, 21645, '8ddf99d0', 38046)]
f/libcl.so
f/libcl.so [(10232, 18787, '17a9f531', 982), (4557, 23316, '06593c8e', 44480), (2839, 20155, '86d84bef', 52744), (7681, 25471, '8ddf99d0', 38046)]
Shell cwd was reset to /w/project
```

</details>

**17:59 Opus thinks**

> The build is now twice as fast and still bit-identical, so I'm adding a profile-guided build next. I also want to find out why the reference-guided search fails on a room the reference solves.

**17:59 Runs Bash**

```sh
cd /tmp/s/f && rm -rf pg && mkdir pg && FL="-O3 -march=native -fPIC -shared -std=c++17 -fno-strict-aliasing -ffast-math -w" && g++ $FL -fprofile-generate=/tmp/s/f/pg -fprofile-update=single ext.cpp -o libgen.so && (cd .. && sed 's/,flush=True); os._exit(0)/,flush=True)/' spd.py > spd2.py && venv/bin/python spd2.py /tmp/s/f/libgen.so) && ls pg | head -2 && g++ $FL -fprofile-use=/tmp/s/f/pg -fprofil…
import os,sys; sys.path.insert(0,'/tmp/s')
from ref import *; from st import snap
s=snap('/w/lab/new/any.bk2',[10232])[10232]; m=load('/w/lab/new/any.bk2')[10232:]; R=Ref(s,m+[0]*3); F.f_load(s); rom=open(ROM,'rb').read(); T=np.array(list(rom[0x4942:0x4942+48])); D=np.concatenate([[0],np.cumsum(T[1:])])
for i,b in enumerate(m+[0]*2):
    F.f_frame(b); f=feat()
    if i>=len(m)-4: print(i,'x',f[0],'y',f[1],'v',f[2],'sk',f[6],'rest',f[0]-D[min(47,f[6])],'left',R.left(f[None])[0],'lost',lost(f[None])[0],'solid',f[28])
print('D',D[30],D[38],flush=True); os._exit(0)
E
```

<details><summary>Result (failed)</summary>

```text
Exit code 134
/libgen.so [(10232, 12183, '17a9f531', 982), (4557, 20220, '06593c8e', 44480), (2839, 21276, '86d84bef', 52744), (7681, 25517, '8ddf99d0', 38046)]
/bin/bash: line 9: 17187 Aborted                    ( cd .. && sed 's/,flush=True); os._exit(0)/,flush=True)/' spd.py > spd2.py && venv/bin/python spd2.py /tmp/s/f/libgen.so )
```

</details>

**18:00 Runs Bash**

```sh
cd /tmp/s/f && ls -R pg | head -4; sed 's/print(sys.argv\[1\]\[-10:\],out,flush=True); os._exit(0)/print(out,flush=True); F.__getattr__("__gcov_dump")(); os._exit(0)/' ../spd.py > ../spd2.py; FL="-O3 -march=native -fPIC -shared -std=c++17 -fno-strict-aliasing -ffast-math -w"; echo 'extern "C" void __gcov_dump(void); extern "C" __attribute__((visibility("default"))) void f_dump() { __gcov_dump(); }…
```

**18:00 Runs Bash**

```sh
cd /tmp/s; cat > chk.py <<'E'
from ref import *; from st import snap
s=snap('/w/lab/new/any.bk2',[10232])[10232]; m=load('/w/lab/new/any.bk2')[10232:]; R=Ref(s,m+[0]*3); F.f_load(s); rom=open(ROM,'rb').read(); T=np.array(list(rom[0x4942:0x4942+48])); D=np.concatenate([[0],np.cumsum(T[1:])])
for i,b in enumerate(m+[0]*2):
    F.f_frame(b); f=feat()
    if i>=len(m)-4 or i in(60,90,100): print(i,'x',f[0],'y',f[1],'v',f[2],'sk',f[6],'rest',f[0]-D[min(47,f[6])],'left',R.left(f[None])[0],'lost',lost(f[None])[0],'solid',f[28],'dead',f[27])
print('D',D[30],D[38]); sys.stdout.flush(); os._exit(0)
E
timeout 20 venv/bin/python chk.py
```

<details><summary>Result</summary>

```text
pg:
[(10232, 9312, '17a9f531', 982), (4557, 7836, '06593c8e', 44480), (2839, 15931, '86d84bef', 52744), (7681, 20250, '8ddf99d0', 38046)]
pg:
#tmp#s#f#libgen.so-dump.gcda
#tmp#s#f#libgen.so-ext.gcda
libfast.so [(10232, 11385, '17a9f531', 982), (4557, 13115, '06593c8e', 44480), (2839, 24364, '86d84bef', 52744), (7681, 23374, '8ddf99d0', 38046)]
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
60 x 224 y 144 v 4 sk 38 rest 155 left 51.4 lost 0.0 solid 0 dead 0
90 x 344 y 79 v 4 sk 35 rest 287 left 40.0 lost 0.0 solid 0 dead 0
100 x 348 y -33 v 0 sk 0 rest 348 left 35.0 lost 21.0 solid 0 dead 0
147 x 248 y -48 v -3 sk 30 rest 208 left 5.5 lost 1.25 solid 0 dead 0
148 x 245 y -48 v -3 sk 30 rest 205 left 4.75 lost 1.0 solid 0 dead 0
149 x 242 y -48 v -3 sk 30 rest 202 left 4.5 lost 0.75 solid 0 dead 0
150 x 239 y -48 v -3 sk 30 rest 199 left 3.25 lost 0.5 solid 0 dead 0
151 x 236 y -48 v -3 sk 29 rest 199 left 2.5 lost 0.5 solid 0 dead 0
152 x 233 y -48 v -3 sk 28 rest 199 left 1.75 lost 0.5 solid 0 dead 0
D 40 69
Shell cwd was reset to /w/project
```

</details>

**18:01 Opus thinks**

> The goal test is sound; the problem is the reference path, whose endpoint sits just above its start, so I'm limiting the comparison to the time-nearby part of it.

**18:01 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
p='ref.py'; s=open(p).read()
s=s.replace("def left(self, f, vx=0.25, vy=0.2, wv=1.5, wf=1.0, lo=0):","def left(self, f, t=None, back=25, ahead=45, vx=0.25, vy=0.25, wv=1.5, wf=1.0):\n        lo, hi = (0, self.T) if t is None else (min(max(0, t - back), self.T - 5), min(self.T, t + ahead))").replace("r = self.r[lo:]","r = np.ascontiguousarray(self.r[lo:hi])").replace("return o\ndef lost","return o + (self.T - hi)\ndef lost")
open(p,'w').write(s)
p='sbeam.py'; s=open(p).read()
s=s.replace("            f = self.expand(n, acts, k)\n            if check","            f = self.expand(n, acts, k); self.t = (step + 1) * k + len(hist[0])\n            if check"); open(p,'w').write(s)
p='e2b.py'; s=open(p).read()
s=s.replace("-R.left(f)-lost(f)*0.7","-R.left(f,bm.t+a0)-lost(f)*0.7"); open(p,'w').write(s)
E
(timeout 58 venv/bin/python e2b.py /w/lab/new/any.bk2 10232 0,1 700 8 0 > out/e2b.log 2>&1); cat out/e2b.log
```

<details><summary>Result</summary>

```text
seed 0 goals 0  38s
Shell cwd was reset to /w/project
```

</details>

**18:02 Runs Bash**

```sh
cd /tmp/s; cat > dbg.py <<'E'
from ref import *; from st import snap
s=snap('/w/lab/new/any.bk2',[10232])[10232]; m=load('/w/lab/new/any.bk2')[10232:]; R=Ref(s,m+[0]*3); bm=Beam(700,14,8); A=[mask(q) for q in ('R','L','.','LR','RB','LB','B','LRB','D','l')]; rng=np.random.default_rng(0)
b=lambda f:(f[:,0]>>1)*65536*4+((f[:,1]+300)>>2)*64+(f[:,2]+8)*2+(f[:,7]!=0); b.cap=4
def chk(step,f):
    t=step+1
    if t%8==0 or 88<t<112:
        r=R.r[min(t-1,R.T-1)]; d=R.left(f,t)+lost(f)*0.7; same=(f[:,0]==r[0])&(f[:,1]==r[1])&(f[:,2]==r[2]); j=np.argmin(d); print(t,'ref',r[:7].tolist(),'best lead',round(R.T-t-float(d.min()),1),'best',f[j][[0,1,2,3,4,7,28]].tolist(),'ref state in beam',bool(same.any()),'its rank',int((d<d[same].min()).sum()) if same.any() else '-')
    return True
r=bm.run(s,A,lambda f:-R.left(f,bm.t)-lost(f)*0.7+rng.random(len(f)),lambda f:f[:,0]<-900,maxsteps=120,k=1,bucket=b,check=chk); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 58 venv/bin/python dbg.py
```

<details><summary>Result</summary>

```text
8 ref [65, 150, 2, -3, 0, 0, 2] best lead 0.9 best [65, 176, 2, 0, 0, 0, 0] ref state in beam False its rank -
16 ref [81, 134, 2, -1, 0, 0, 2] best lead -0.2 best [81, 176, 2, 0, 0, 0, 0] ref state in beam False its rank -
24 ref [98, 135, 3, 1, 0, 0, 2] best lead 0.5 best [98, 176, 3, 0, 0, 0, 0] ref state in beam False its rank -
32 ref [122, 144, 3, 0, 0, 0, 0] best lead -0.5 best [122, 176, 3, 0, 0, 0, 0] ref state in beam True its rank 298
40 ref [146, 144, 3, 0, 0, 0, 0] best lead -1.4 best [146, 141, 3, 0, 2, 0, 0] ref state in beam False its rank -
48 ref [172, 144, 4, 0, 0, 0, 2] best lead -1.2 best [171, 168, 4, 0, 2, 0, 0] ref state in beam False its rank -
56 ref [204, 144, 4, 0, 0, 0, 0] best lead 0.1 best [193, 120, 3, -1, 2, 64, 0] ref state in beam False its rank -
64 ref [236, 140, 4, -4, 0, 0, 1] best lead -1.7 best [235, 169, 4, -1, 2, 0, 1] ref state in beam False its rank -
72 ref [268, 108, 4, -4, 0, 0, 2] best lead -1.2 best [267, 155, 4, 0, 2, 64, 0] ref state in beam False its rank -
80 ref [300, 85, 4, -2, 0, 0, 2] best lead 2.8 best [296, 79, 4, 0, 2, 64, 0] ref state in beam False its rank -
88 ref [332, 79, 4, 0, 0, 0, 2] best lead 1.4 best [270, 81, -2, 1, 2, 64, 0] ref state in beam False its rank -
89 ref [336, 79, 4, 0, 0, 0, 2] best lead 0.8 best [257, 83, -2, 2, 2, 64, 0] ref state in beam False its rank -
90 ref [340, 79, 4, 0, 1, 0, 2] best lead 0.1 best [266, 85, -2, 2, 2, 64, 0] ref state in beam False its rank -
91 ref [344, 79, 4, 0, 1, 0, 2] best lead 0.5 best [253, 87, -2, 2, 2, 64, 0] ref state in beam False its rank -
92 ref [348, 80, 0, 1, 1, 0, 2] best lead 0.3 best [249, 89, -2, 2, 2, 64, 0] ref state in beam False its rank -
93 ref [352, 81, 0, 1, 1, 1, 2] best lead -0.5 best [249, 92, -2, 3, 2, 64, 0] ref state in beam False its rank -
94 ref [352, 64, 0, 0, 1, 1, 0] best lead -0.9 best [247, 95, -2, 3, 2, 64, 0] ref state in beam False its rank -
95 ref [352, 48, 0, 0, 1, 1, 0] best lead -1.8 best [243, 98, -2, 3, 2, 64, 0] ref state in beam False its rank -
96 ref [352, 32, 0, 0, 1, 1, 0] best lead -1.7 best [251, 101, -2, 3, 2, 64, 0] ref state in beam False its rank -
97 ref [352, 16, 0, 0, 1, 1, 0] best lead -2.1 best [249, 104, -2, 3, 2, 64, 0] ref state in beam False its rank -
98 ref [352, 0, 0, 0, 0, 1, 0] best lead -3.2 best [239, 108, -2, 4, 2, 64, 0] ref state in beam False its rank -
99 ref [348, -16, 0, 0, 1, 1, 2] best lead -3.8 best [248, 112, -2, 4, 2, 64, 0] ref state in beam False its rank -
100 ref [348, -33, 0, 0, 1, 0, 2] best lead -3.3 best [242, 116, -3, 4, 2, 64, 0] ref state in beam False its rank -
101 ref [348, -33, 0, 0, 1, 0, 2] best lead -3.6 best [239, 120, -3, 4, 2, 64, 0] ref state in beam False its rank -
102 ref [348, -33, 0, 0, 1, 0, 2] best lead -4.5 best [228, 124, -3, 4, 2, 64, 0] ref state in beam False its rank -
103 ref [348, -33, 0, 1, 1, 0, 2] best lead -5.3 best [233, 128, -3, 4, 2, 64, 0] ref state in beam False its rank -
104 ref [348, -33, 0, 1, 1, 0, 2] best lead -6.1 best [220, 132, -3, 4, 2, 64, 0] ref state in beam False its rank -
105 ref [347, -48, -1, 0, 1, 0, 0] best lead -7.4 best [227, 136, -3, 4, 2, 64, 0] ref state in beam False its rank -
106 ref [346, -48, -1, 0, 1, 0, 2] best lead -7.8 best [227, 140, -3, 4, 2, 64, 0] ref state in beam False its rank -
107 ref [345, -48, -1, 0, 1, 0, 2] best lead -7.3 best [211, 144, -3, 0, 0, 64, 0] ref state in beam False its rank -
108 ref [344, -48, -1, 0, 1, 0, 2] best lead -7.1 best [
…
```

</details>

**18:03 Opus**

The beam drifts off to places that look close to the *later* part of the path. For polishing, he'll be ahead by a few frames at most, so the window can be short:

**18:03 Runs Bash**

```sh
cd /tmp/s; sed -i 's/R.left(f,bm.t+a0)/R.left(f,bm.t+a0,back=20,ahead=[14,10,20][sd%3])/' e2b.py; (timeout 58 venv/bin/python e2b.py /w/lab/new/any.bk2 10232 0,1 900 8 0 > out/e2b.log 2>&1); cat out/e2b.log
```

<details><summary>Result</summary>

```text
seed 0 goals 0  38s
Shell cwd was reset to /w/project
```

</details>

**18:04 Runs Bash**

```sh
cd /tmp/s; cat > dbg2.py <<'E'
from ref import *; from st import snap
s=snap('/w/lab/new/any.bk2',[10232])[10232]; m=load('/w/lab/new/any.bk2')[10232:]; R=Ref(s,m+[0]*3); F.f_load(s); b=csave()
for i,q in enumerate(m):
    cload(b); F.f_frame(q); b=csave(); f=feat()
    if R.keys.get((int(f[16]),int(f[17])))!=i: print('compact state differs at',i); break
else: print('compact states replay the whole room exactly')
bm=Beam(900,14,8); A=sorted({*m,*[mask(q) for q in ('R','L','.','LR','RB','LB')]}); print([name(a) for a in A]); rng=np.random.default_rng(0); inv={v:k for k,v in R.keys.items()}
bk=lambda f:(f[:,0]>>1)*65536*4+((f[:,1]+300)>>2)*64+(f[:,2]+8)*2+(f[:,7]!=0); bk.cap=8
def chk(step,f):
    t=step+1; k=inv.get(t-1); same=(f[:,16]==k[0])&(f[:,17]==k[1]) if k else np.zeros(len(f),bool); d=R.left(f,t,back=20,ahead=14)+lost(f)*0.7
    if t in(1,2,3,5,8,12,20,30,45,60,80,90,95,100,110,130,150) : print(t,'exact ref state',bool(same.any()),'rank',int((d<d[same].min()).sum()) if same.any() else '-','of',len(f),'best lead',round(R.T-t-float(d.min()),1),'its',f[np.argmin(d)][[0,1,2,3,4,7]].tolist(),'ref',R.r[min(t-1,R.T-1)][:5].tolist())
    return True
r=bm.run(s,A,lambda f:-R.left(f,bm.t,back=20,ahead=14)-lost(f)*0.7+rng.random(len(f)),lambda f:f[:,0]<-900,maxsteps=151,k=1,bucket=bk,check=chk); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 58 venv/bin/python dbg2.py
```

<details><summary>Result</summary>

```text
compact states replay the whole room exactly
['.', 'L', 'R', 'LR', 'LB', 'RB']
1 exact ref state True rank 0 of 6 best lead -13.2 its [57, 176, 1, 0, 0, 0] ref [57, 176, 1, 0, 0]
2 exact ref state True rank 5 of 36 best lead -11.9 its [58, 174, 1, -2, 2, 0] ref [58, 172, 1, -4, 0]
3 exact ref state True rank 13 of 168 best lead -10.8 its [59, 170, 1, -2, 2, 0] ref [59, 168, 1, -4, 0]
5 exact ref state False rank - of 1266 best lead -8.0 its [61, 163, 1, -2, 2, 0] ref [61, 160, 1, -4, 0]
8 exact ref state False rank - of 5400 best lead -4.2 its [65, 162, 2, -1, 2, 0] ref [65, 150, 2, -3, 0]
12 exact ref state False rank - of 5400 best lead -3.9 its [73, 155, 2, 0, 2, 0] ref [73, 140, 2, -2, 0]
20 exact ref state False rank - of 5400 best lead -3.8 its [89, 176, 2, 0, 0, 0] ref [89, 134, 2, 0, 0]
30 exact ref state False rank - of 5400 best lead -0.5 its [116, 176, 3, 0, 0, 0] ref [116, 144, 3, 0, 0]
45 exact ref state False rank - of 5400 best lead -2.4 its [161, 143, 3, 1, 2, 0] ref [161, 144, 3, 0, 0]
60 exact ref state False rank - of 5400 best lead -1.0 its [220, 157, 4, -3, 2, 0] ref [220, 144, 4, 0, 0]
80 exact ref state False rank - of 5400 best lead -1.0 its [300, 111, 4, 0, 2, 0] ref [300, 85, 4, -2, 0]
90 exact ref state False rank - of 5400 best lead -10.4 its [329, 117, 4, 2, 2, 64] ref [340, 79, 4, 0, 1]
95 exact ref state False rank - of 5400 best lead -19.3 its [345, 131, 4, 3, 2, 64] ref [352, 48, 0, 0, 1]
100 exact ref state False rank - of 5400 best lead -35.4 its [352, 128, 0, 0, 0, 64] ref [348, -33, 0, 0, 1]
110 exact ref state False rank - of 5400 best lead -12.7 its [348, -33, 0, 0, 2, 64] ref [342, -48, -1, 0, 1]
130 exact ref state False rank - of 5400 best lead -10.2 its [323, -48, -2, 0, 2, 64] ref [302, -48, -3, 0, 1]
150 exact ref state False rank - of 5400 best lead -7.8 its [267, -48, -3, 0, 2, 64] ref [242, -48, -3, 0, 1]
Shell cwd was reset to /w/project
```

</details>

**18:05 Opus thinks**

> The yardstick is working, and their last room is already tight. The Catacombs (c.3) come in at 809 frames against a floor of 758, so I'm going after the bigger gains first with a plain distance search.

**18:05 Runs Bash**

```sh
cd /tmp/s; cat > flat.py <<'E'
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
E
for z in "0 700 2 4" "1 700 2 4"; do set -- $z; (nohup timeout 280 venv/bin/python flat.py /w/lab/new/any.bk2 4557 c5 3112 $1 $2 $3 $4 812 > out/flat_c3_$1.log 2>&1 &); done; sleep 45; cat out/flat_c3_*.log
```

<details><summary>Result</summary>

```text
Shell cwd was reset to /w/project
```

</details>

**18:06 Runs Bash**

```sh
sleep 30; cat /tmp/s/out/flat_c3_*.log; cd /tmp/s; venv/bin/python tr.py any 914 994 6 | sed 's/ | /\n/g' | cut -c1-62 | paste - - -; venv/bin/python tr.py any 757 831 8 | sed 's/ | /\n/g' | cut -c1-62 | paste - - -
```

<details><summary>Result</summary>

```text
914 R x40(2.5) y160(10.0) sy160 v1,0 st0 sk14 f2:0 col4 row25 	920 RB x46(2.9) y156(9.8) sy156 v1,-4 st1 sk14 f2:0 col4 row9 	926 RB x57(3.6) y132(8.2) sy132 v2,-4 st1 sk22 f2:0 col5 row8 
932 R x69(4.3) y113(7.1) sy113 v2,-3 st2 sk22 f2:0 col5 row7 r	938 R x81(5.1) y103(6.4) sy103 v2,-1 st2 sk22 f2:0 col6 row6 r	944 RB x93(5.8) y103(6.4) sy103 v2,0 st2 sk22 f2:0 col7 row6 r
950 RB x105(6.6) y111(6.9) sy111 v2,2 st2 sk22 f2:0 col8 row7 	956 LB x116(7.2) y96(6.0) sy96 v1,-4 st1 sk18 f2:0 col8 row6 r	962 RB x122(7.6) y72(4.5) sy72 v1,-4 st2 sk14 f2:0 col9 row4 r
968 LB x118(7.4) y55(3.4) sy55 v-3,-2 st2 sk30 f2:0 col7 row3 	974 B x100(6.2) y47(2.9) sy47 v-3,0 st2 sk29 f2:0 col6 row3 rm	980 . x82(5.1) y47(2.9) sy47 v-3,0 st2 sk29 f2:0 col5 row3 rm0
986 U x64(4.0) y48(3.0) sy48 v-3,0 st0 sk29 f2:0 col4 row3 rm0	992 U x46(2.9) y48(3.0) sy48 v-3,0 st0 sk29 f2:0 col3 row3 rm0	
757 L x184(11.5) y400(25.0) sy160 v-1,0 st0 sk14 f2:0 col34 ro	765 L x175(10.9) y400(25.0) sy160 v-2,0 st0 sk22 f2:0 col11 ro	773 L x159(9.9) y400(25.0) sy160 v-2,0 st0 sk22 f2:0 col10 row
781 L x143(8.9) y400(25.0) sy160 v-2,0 st0 sk22 f2:0 col9 row2	789 L x127(7.9) y400(25.0) sy160 v-2,0 st0 sk22 f2:0 col8 row2	797 L x111(6.9) y400(25.0) sy160 v-2,0 st0 sk22 f2:0 col7 row2
805 UL x96(6.0) y400(25.0) sy160 v-2,0 st0 sk22 f2:0 col6 row2	813 UL x80(5.0) y400(25.0) sy160 v-2,0 st0 sk22 f2:0 col5 row2	821 UL x64(4.0) y400(25.0) sy160 v-2,0 st0 sk22 f2:0 col4 row2
829 UL x48(3.0) y400(25.0) sy160 v-2,0 st0 sk22 f2:0 col3 row2
Shell cwd was reset to /w/project
```

</details>

**18:06 Opus**

The first shoes are in hand at frame 966. The floor door back to the hall is about 35 frames away, so he'd be in control in the hall near frame 1,084 instead of 1,328.

**18:07 Runs Bash**

```sh
sleep 15; cat /tmp/s/out/flat_c3_*.log; cd /tmp/s; cat > legs.py <<'E'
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
        r=bm.run(full,[mask(q) for q in l.get('acts',acts)],lambda f:-sc(f)+rng.random(len(f))*nz,goal,maxsteps=l['max']//kk,k=kk,prune=prune,bucket=b,starts=st,collect=l.get('keep',keep),linger=l.get('linger',max(1,6//kk)))
        if not r:
            verbose and print(f'  leg {i}: nothing',bm.last and bm.last[0][:6].tolist(),f'{time.time()-t:.0f}s',flush=True); return None
        r.sort(key=lambda z:len(z[0])+l.get('value',lambda f:0)(z[1])); verbose and print(f'  leg {i}: {len(r)} ways, first after {len(r[0][0])} at',r[0][1][:6].tolist(),f'{time.time()-t:.0f}s',flush=True)
        if last: return r
        st=[]; 
        for q,f in r[:l.get('carry',200)]: F.f_load(full); F.f_dead(); [F.f_frame(a) for a in q]; st.append((csave(),q))
def go(x,y,vx=0.25,vy=0.25): return lambda f:np.maximum(np.abs(f[:,0]-x)*vx,np.abs(f[:,1]-y)*vy)+lost(f)*0.5
def save(name,r): pickle.dump([(len(q),tuple(q),f) for q,f in r],open(f'/tmp/s/out/{name}.pkl','wb'))
E
cat > r08.py <<'E'
from legs import *
fr=914; s=snap('/w/lab/new/any.bk2',[fr])[fr]; seed=int(sys.argv[1]); bm=Beam(1500,10,int(sys.argv[2]))
F.f_load(s)
L=[dict(score=lambda f:np.maximum(np.abs(f[:,0]-126)/2.0,np.abs(f[:,1]-62)/3.0)+np.where(f[:,1]>100,np.maximum(0,112-f[:,0])/2.0,0),goal=lambda f:f[:,11]==3,max=75,keep=80,linger=5,value=lambda f:float(f[31])*0.0-float(max(0,-f[2]))*3),
   dict(score=lambda f:np.maximum(np.maximum(0,f[:,0]-58)/3.0,np.maximum(0,160-f[:,1])/3.6)+lost(f)*0.3,to=0x00,max=70,prune=lambda f:f[:,11]<3)]
r=legs(bm,s,L,seed,1500); 
if r: print('0.8 there and back:',len(r[0][0]),'frames; leaves at',fr+len(r[0][0]),[int(v) for v in r[0][1][:6]],flush=True); save(f'r08_{seed}',r)
bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 58 venv/bin/python r08.py 0 4
```

<details><summary>Result</summary>

```text
  leg 0: 80 ways, first after 59 at [126, 61, -1, -3, 2, 11] 26s
  leg 1: 60 ways, first after 117 at [42, 160, 0, 0, 0, 0] 19s
0.8 there and back: 117 frames; leaves at 1031 [42, 160, 0, 0, 0, 0]
Shell cwd was reset to /w/project
```

</details>

**18:08 Runs Bash**

```sh
cd /tmp/s; cat out/flat_c3_*.log; venv/bin/python tr.py any 1196 1244 4 | sed 's/ | /\n/g' | cut -c1-62 | paste - - -
```

<details><summary>Result</summary>

```text
1196 R x112(7.0) y44(2.8) sy44 v3,2 st2 sk30 f2:0 col8 row2 rm	1200 R x124(7.8) y56(3.5) sy56 v3,3 st2 sk30 f2:0 col9 row3 rm	1204 L x132(8.2) y71(4.4) sy71 v1,4 st2 sk18 f2:0 col9 row4 rm
1208 L x133(8.3) y87(5.4) sy87 v-1,4 st2 sk14 f2:0 col8 row5 r	1212 L x129(8.1) y96(6.0) sy96 v-1,0 st0 sk14 f2:0 col8 row6 r	1216 L x123(7.7) y96(6.0) sy96 v-2,0 st0 sk22 f2:0 col8 row6 r
1220 L x115(7.2) y96(6.0) sy96 v-2,0 st2 sk22 f2:0 col7 row6 r	1224 L x107(6.7) y102(6.4) sy102 v-2,2 st2 sk22 f2:0 col7 row6	1228 UL x99(6.2) y112(7.0) sy112 v-2,3 st2 sk22 f2:0 col6 row7
1232 UL x86(5.4) y125(7.8) sy125 v-4,4 st2 sk38 f2:0 col5 row7	1236 UL x70(4.4) y141(8.8) sy141 v-4,4 st2 sk38 f2:0 col4 row8	1240 UR x54(3.4) y157(9.8) sy157 v-4,4 st2 sk36 f2:0 col3 row9
Shell cwd was reset to /w/project
```

</details>

**18:08 Runs Bash**

```sh
sleep 5; cat /tmp/s/out/flat_c3_*.log; ps aux | grep "[f]lat.py" | wc -l; uptime; cd /tmp/s; cat > spdb.py <<'E'
from ref import *; from st import snap
s=snap('/w/lab/new/any.bk2',[4557])[4557]; bm=Beam(700,14,4); A=[mask(q) for q in ('R','RB','.','B','L','LB','U','RU')]; t=time.time()
r=bm.run(s,A,lambda f:f[:,0].astype(float),lambda f:f[:,0]<-900,maxsteps=60,k=2); print('fps',bm.frames/(time.time()-t),len(bm.front)); t=time.time()
for _ in range(20): bm.expand(700,A,2)
print('expand only',20*700*8*2/(time.time()-t)); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 40 venv/bin/python spdb.py
```

<details><summary>Result</summary>

```text
c3 seed 0 w700 k2: nothing in 812 frames, best x 2985 190s
6
 11:08:29 up 5 days, 16:28,  0 users,  load average: 131.00, 143.77, 110.82
fps 40538.40611278499 700
expand only 48400.92972736165
Shell cwd was reset to /w/project
```

</details>

**18:08 Opus thinks**

> The machine is heavily loaded by something else, so I'm getting only part of the CPU and whole-room beams are too expensive. I'll switch to small windows, re-searching only the stretches where the run falls below top speed.

**18:09 Runs Bash**

```sh
pkill -f flat.py; cd /tmp/s; cat > slow.py <<'E'
import numpy as np,os,sys
lo=np.load('/tmp/s/out/any.lo.npy',mmap_mode='r'); s8=lambda v:int(v)-256*(int(v)>127)
def x(i): r=lo[i]; return (int(r[0x6e])|int(r[0x6f])<<8)+(int(r[0x9b])|int(r[0x9c])<<8)&0xffff
for nm,a,b in (('c.0',3434,4194),('c.3',4557,5366),('c.6',5907,6672),('c.8',6785,7567),('c.9',7680,8456),('c.a',8567,9323),('e.1',9576,10092),('4.2',2330,2580)):
    o=[]
    for i in range(a,b,20):
        j=min(b,i+20); l=(j-i)-(x(j-1)-x(i-1))/4
        if l>1.4: o.append(f'{i}:x{x(i)} -{l:.0f}')
    print(nm,b-a,'floor',round((x(b-1)-x(a-1))/4),' '.join(o))
print(flush=True); os._exit(0)
E
venv/bin/python slow.py
```

<details><summary>Result</summary>

```text
c.0 760 floor 758 3434:x72 -2
c.3 809 floor 760 4557:x72 -20 4577:x74 -8 5017:x1800 -9 5037:x1844 -4 5257:x2702 -5 5357:x3084 -2
c.6 765 floor 758 5907:x72 -6
c.8 782 floor 759 6785:x72 -12 6805:x105 -6 6825:x162 -2
c.9 776 floor 758 7680:x72 -12 7700:x105 -6 7720:x162 -5
c.a 756 floor 734 8567:x56 -12 8587:x89 -6 8607:x146 -2 9307:x2944 -3
e.1 516 floor 514 
4.2 250 floor 187 2330:x440 -10 2390:x644 -7 2410:x694 -10 2430:x734 -10 2450:x773 -7 2470:x824 -12 2510:x936 -3 2530:x1002 -3
Shell cwd was reset to /w/project
```

</details>

**18:09 Opus thinks**

> Flat rooms lose most time to the 20 frames of acceleration after each door, and c.3 should skip that like the earlier vertical room did. Junk doors in the scrolling rooms skip the 55-frame door animation, so I'm exploring those loads next.

**18:09 Runs Bash**

```sh
cd /tmp/s; cat > ex4.py <<'E'
import pickle; from explore import *; from st import snap
fr,maxf,tm,k,cap,procs=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); s=snap('/w/lab/new/any.bk2',[fr]); X=Explorer(cap,14,procs); A=[mask(a) for a in ('R','L','.','LR','RB','LB','B','D','U','l')]
F.f_load(s[fr]); c0=int(fram[0x84]); print('from',fr,'room',f'{fram[0x8a]:x}.{fram[0x8b]:x}',pos(),'exits',[f'{x:02x}' for x in fram[0x1411:0x1419]],flush=True)
r=X.run(s[fr],A,maxf=maxf,k=k,tmax=tm,prune=lambda f:(f[:,11]<c0)); pickle.dump((r,X.coarse),open(f'out/ex4_{fr}.pkl','wb')); rows=sorted({q&0xfff for q in X.coarse}); print('rows',rows[:3],rows[-3:],len(X.coarse)); X.bm.close(); sys.stdout.flush(); os._exit(0)
E
(timeout 57 venv/bin/python ex4.py 1999 60 45 1 2500 3 > out/x4a.log 2>&1 &); (timeout 57 venv/bin/python ex4.py 4377 90 45 1 2500 3 > out/x4b.log 2>&1 &); (timeout 57 venv/bin/python ex4.py 5556 120 45 1 2500 2 > out/x4c.log 2>&1 &); sleep 56; cat out/x4a.log out/x4b.log out/x4c.log
```

<details><summary>Result</summary>

```text
[1 line of game data left out]
from 4377 room c.2 (270, 188) exits ['c3', 'c0', '00', '00', '00', '00', '00', '00']
from 5556 room c.5 (254, 158) exits ['c6', 'c3', '00', '00', '00', '00', '00', '00']
Shell cwd was reset to /w/project
```

</details>

**18:10 Runs Bash**

```sh
cd /tmp/s; for z in "1999 70 x4a 3" "4377 100 x4b 3" "5556 130 x4c 2"; do set -- $z; (nohup timeout 400 venv/bin/python ex4.py $1 $2 200 1 2500 $4 > out/$3.log 2>&1 &); done; venv/bin/python tr.py any 4305 4443 5 | sed 's/ | /\n/g' | cut -c1-70 | paste - - -
```

<details><summary>Result</summary>

```text
4305 R x72(4.5) y112(7.0) sy96 v1,0 st0 sk14 f2:0 col195 row7 rmc.2 c8	4310 R x77(4.8) y112(7.0) sy96 v1,0 st0 sk14 f2:0 col6 row7 rmc.2 c3,1	4315 R x85(5.3) y112(7.0) sy96 v2,0 st0 sk22 f2:0 col6 row7 rmc.2 c8,1
4320 R x95(5.9) y112(7.0) sy96 v2,0 st0 sk22 f2:0 col7 row7 rmc.2 c8,9	4325 R x105(6.6) y112(7.0) sy96 v2,0 st0 sk22 f2:0 col8 row7 rmc.2 c8,	4330 R x117(7.3) y112(7.0) sy96 v3,0 st0 sk30 f2:0 col8 row7 rmc.2 c8,
4335 R x132(8.2) y113(7.1) sy96 v3,1 st0 sk30 f2:0 col9 row7 rmc.2 c8,	4340 R x147(9.2) y128(8.0) sy96 v3,3 st0 sk30 f2:0 col10 row7 rmc.2 c8	4345 RB x162(10.1) y135(8.4) sy96 v3,1 st1 sk30 f2:0 col11 row8 rmc.2 
4350 R x177(11.1) y127(7.9) sy96 v3,-1 st2 sk30 f2:0 col12 row8 rmc.2 	4355 R x195(12.2) y127(7.9) sy96 v4,0 st2 sk38 f2:0 col13 row8 rmc.2 c	4360 R x215(13.4) y131(8.2) sy96 v4,2 st2 sk38 f2:0 col14 row8 rmc.2 c
4365 R x235(14.7) y143(8.9) sy96 v4,3 st2 sk38 f2:0 col16 row8 rmc.2 c	4370 L x255(15.9) y160(10.0) sy96 v4,4 st2 sk36 f2:0 col17 row9 rmc.2 	4375 . x270(16.9) y180(11.2) sy96 v0,4 st2 sk0 f2:0 col18 row13 rmc.2 
4380 . x274(17.1) y160(10.0) sy64 v0,0 st0 sk0 f2:0 col18 row12 rmc.2 	4385 L x271(16.9) y351(21.9) sy255 v-1,-1 st0 sk14 f2:0 col17 row22 rm	4390 R x271(16.9) y608(38.0) sy511 v1,1 st2 sk14 f2:0 col18 row38 rmc.
4395 L x244(15.2) y832(52.0) sy734 v0,0 st3 sk0 f2:0 col16 row52 rmc.2	4400 L x195(12.2) y832(52.0) sy734 v-1,0 st0 sk14 f2:0 col12 row52 rmc	4405 L x188(11.8) y826(51.6) sy728 v-2,-2 st2 sk22 f2:0 col12 row51 rm
4410 UL x178(11.1) y818(51.1) sy720 v-2,-1 st2 sk22 f2:0 col11 row51 r	4415 UL x168(10.5) y818(51.1) sy720 v-2,0 st2 sk22 f2:0 col10 row51 rm	4420 UL x157(9.8) y822(51.4) sy720 v-3,2 st2 sk30 f2:0 col10 row51 rmc
4425 UL x142(8.9) y834(52.1) sy720 v-3,3 st2 sk30 f2:0 col9 row52 rmc.	4430 UL x127(7.9) y848(53.0) sy721 v-3,0 st0 sk30 f2:0 col8 row53 rmc.	4435 UL x113(7.1) y848(53.0) sy721 v-3,0 st0 sk30 f2:0 col7 row53 rmc.
4440 ULR x98(6.1) y848(53.0) sy721 v-3,0 st0 sk30 f2:0 col6 row53 rmc.
Shell cwd was reset to /w/project
```

</details>

**18:10 Runs Bash**

```sh
sleep 30; cat /tmp/s/out/x4a.log /tmp/s/out/x4b.log /tmp/s/out/x4c.log; uptime | sed 's/.*load/load/'
```

<details><summary>Result</summary>

```text
[1 line of game data left out]
from 4377 room c.2 (270, 188) exits ['c3', 'c0', '00', '00', '00', '00', '00', '00']
from 5556 room c.5 (254, 158) exits ['c6', 'c3', '00', '00', '00', '00', '00', '00']
load average: 122.00, 132.60, 111.87
```

</details>

**18:11 Opus**

The machine is overloaded by others, so I'll use the waiting time to look at the junk doors directly. In c.2 I need an "a" (door 0, press Up, no animation) with something to stand on:

**18:11 Runs Bash**

```sh
cd /tmp/s; timeout 50 venv/bin/python g3.py 4377 203 256 0 20 | paste - - - -; timeout 50 venv/bin/python g3.py 5556 214 256 0 19 | paste - - - -
```

<details><summary>Result</summary>

```text
room c.2 w 20 exits ['c3', 'c0', '00', '00', '00', '00', '00', '00']	 203 ....................	 204 ....................	 205 /1.2/--./##...--..3.
 206 ..//#/..#/-734H7.1..	 207 //#../..HL2H.1//....	 208 #/4--.b507L./.I./1H0	 209 ab65H./////?/..-....
 210 ba4H/?.-/.2b..ba4L/.	 211 /../#...-....b65//--	 212 1La.....52////./.f.g	 213 ..-.....1//..4....b.
 214 .5.//#./.dfch.f...-f	 215 ...L.b....5a57H///..	 216 ..egdfe...gch./h....	 217 ...b4a5///././/e.c-.
 218 .-e.dg/d..g......5b.	 219 .//..////.hfv.v..e//	 220 gfe.-f.....aH//.../.	 221 ./dc./hfv.//edvfve..
 222 ....72.H.../../.-/dc	 223 /.///.-e........5-.b	 224 ..//../--/../.../--/	 225 /fv.....-.....//.L2.
 226 .//...//.-/..cfvv...	 227 ...f..//H.3H00./////	 228 --////egh..gv.ge.-/.	 229 1H.57.6..../.#//#/.d
 230 c/.e.vd.--.L5..b.H..	 231 1/.-.?//#/.-/...-///	 232 .2H6.....b0Lf/--../.	 233 #/--//.--//..4-.....
 234 -.fhe/..../..../././	 235 ///.......-fg.dc./..	 236 -/./#.-.///.//./..f.	 237 h..ed.//.//?//...#//
 238 ../#/#.//.egc...-///	 239 ./#./.?#.#/#..../#..	 240 ..-cv./--.//##..#..?	 241 ........?#..?--//.//
 242 ////?...#..........?	 243 ??..//....///#..?...	 244 ................/#.#	 245 .?/#................
 246 ##..?......#.#.....#	 247 .......?....?#.....#	 248 ...???.....???..#../	 249 ..??/....#.#..I..//#
 250 /.?.....#.//.-../../	 251 .?..../../##/././...	 252 .I./.-../..../?.?./.	 253 .///...//....?./////
 254 /#./..?....?//../.-.	 255 //.../.-/--..//.#./.		
room c.5 w 19 exits ['c6', 'c3', '00', '00', '00', '00', '00', '00']	 214 ...................	 215 .............../1.2	 216 /--./##...--..3.../
 217 /#/..#/-734H7.1..//	 218 #../..HL2H.1//....#	 219 /4--.b507L./.I./1H0	 220 ab65H./////?/..-...
 221 .ba4H/?.-/.2b..ba4L	 222 /./../#...-....b65/	 223 /--1La.....52////./	 224 .f.g..-.....1//..4.
 225 ...b..5.//#./.dfch.	 226 f...-f...L.b....5a5	 227 7H///....egdfe...gc	 228 h./h.......b4a5///.
 229 /.//e.c-..-e.dg/d..	 230 g......5b..//..////	 231 .hfv.v..e//gfe.-f..	 232 ...aH//.../../dc./h
 233 fv.//edvfve......72	 234 .H.../../.-/dc/.///	 235 .-e........5-.b..//	 236 ../--/../.../--//fv
 237 .....-.....//.L2../	 238 /...//.-/..cfvv....	 239 ..f..//H.3H00./////	 240 --////egh..gv.ge.-/
 241 .1H.57.6..../.#//#/	 242 .dc/.e.vd.--.L5..b.	 243 H..1/.-.?//#/.-/...	 244 -///.2H6.....b0Lf/-
 245 -../.#/--//.--//..4	 246 -.....-.fhe/..../..	 247 ../././///.......-f	 248 g.dc./..-/./#.-.///
 249 .//./..f.h..ed.//./	 250 /?//...#//../#/#.//	 251 .egc...-///./#./.?#	 252 .#/#..../#....-cv./
 253 --.//##..#..?......	 254 ..?#..?--//.//////?	 255 ...#..........???..
Shell cwd was reset to /w/project
```

</details>

**18:12 Opus thinks**

> The numbers suggest a clip on camera row 7 should drop him at the exit door in seven frames, but their run takes 311 frames there, so I'm working out what they're doing differently.

**18:12 Runs Bash**

```sh
cd /tmp/s; venv/bin/python tr.py any 5556 5640 4 | sed 's/ | /\n/g' | cut -c1-72 | paste - - -; venv/bin/python tr.py any 5640 5795 14 | sed 's/ | /\n/g' | cut -c1-72 | paste - - -; cat out/x4a.log out/x4b.log out/x4c.log | grep -v from
```

<details><summary>Result</summary>

```text
5556 . x254(15.9) y158(9.9) sy96 v0,3 st2 sk0 f2:0 col17 row11 rmc.5 c8,	5560 . x258(16.1) y112(7.0) sy47 v0,0 st0 sk0 f2:0 col17 row9 rmc.5 c8,1	5564 L x257(16.1) y64(4.0) sy-1 v0,0 st0 sk0 f2:0 col16 row6 rmc.5 c7,16
5568 L x255(15.9) y64(4.0) sy-1 v0,0 st0 sk0 f2:0 col16 row6 rmc.5 c5,16	5572 L x253(15.8) y63(3.9) sy-2 v0,0 st2 sk0 f2:0 col16 row4 rmc.5 c3,16	5576 L x248(15.5) y320(20.0) sy255 v-2,0 st2 sk22 f2:0 col15 row20 rmc.5
5580 L x240(15.0) y834(52.1) sy767 v-2,1 st2 sk22 f2:0 col15 row52 rmc.5	5584 L x238(14.9) y1312(82.0) sy1241 v0,0 st0 sk0 f2:0 col15 row83 rmc.5	5588 L x214(13.4) y1280(80.0) sy1209 v0,0 st3 sk0 f2:0 col14 row80 rmc.5
5592 L x166(10.4) y1280(80.0) sy1209 v0,0 st3 sk0 f2:0 col11 row80 rmc.5	5596 L x151(9.4) y1280(80.0) sy1209 v-1,0 st2 sk14 f2:0 col9 row80 rmc.5	5600 L x147(9.2) y1284(80.2) sy1209 v-1,2 st2 sk14 f2:0 col9 row80 rmc.5
5604 L x140(8.8) y1293(80.8) sy1209 v-2,3 st2 sk22 f2:0 col9 row80 rmc.5	5608 R x140(8.8) y1305(81.6) sy1209 v1,3 st2 sk14 f2:0 col10 row81 rmc.5	5612 R x144(9.0) y1321(82.6) sy1209 v1,4 st2 sk14 f2:0 col10 row82 rmc.5
5616 R x150(9.4) y1337(83.6) sy1209 v2,4 st2 sk22 f2:0 col10 row83 rmc.5	5620 L x150(9.4) y1353(84.6) sy1209 v-1,4 st2 sk14 f2:0 col9 row84 rmc.5	5624 L x146(9.1) y1369(85.6) sy1209 v-1,4 st2 sk14 f2:0 col9 row85 rmc.5
5628 L x140(8.8) y1385(86.6) sy1209 v-2,4 st2 sk22 f2:0 col9 row86 rmc.5	5632 R x140(8.8) y1401(87.6) sy1209 v1,4 st2 sk14 f2:0 col10 row87 rmc.5	5636 . x144(9.0) y1417(88.6) sy1209 v1,4 st2 sk13 f2:0 col10 row88 rmc.5
		
5640 . x148(9.2) y1433(89.6) sy1209 v1,4 st2 sk13 f2:0 col10 row89 rmc.5	5654 L x148(9.2) y1489(93.1) sy1209 v-2,4 st2 sk22 f2:0 col9 row92 rmc.5	5668 L x107(6.7) y1545(96.6) sy1209 v-3,4 st2 sk30 f2:0 col7 row96 rmc.5
5682 L x68(4.2) y1539(96.2) sy1201 v-2,1 st2 sk22 f2:0 col4 row96 rmc.5 	5696 R x55(3.4) y1582(98.9) sy1201 v1,4 st2 sk14 f2:0 col4 row98 rmc.5 c	5710 . x58(3.6) y1638(102.4) sy1201 v0,4 st2 sk0 f2:0 col4 row104 rmc.5 
5724 . x58(3.6) y1694(105.9) sy1201 v0,4 st2 sk0 f2:0 col4 row107 rmc.5 	5738 . x71(4.4) y1750(109.4) sy1201 v2,4 st2 sk21 f2:0 col5 row109 rmc.5	5752 R x106(6.6) y1806(112.9) sy1201 v3,4 st2 sk30 f2:0 col8 row112 rmc.
5766 RB x148(9.2) y1823(113.9) sy1193 v3,0 st2 sk30 f2:0 col10 row114 rm	5780 UR x185(11.6) y1852(115.8) sy1193 v2,4 st2 sk22 f2:0 col13 row115 r	5794 UR x210(13.1) y1904(119.0) sy1197 v1,0 st0 sk14 f2:0 col14 row119 r
		
  92 places in 70 frames, 52s, 31279 fps
rows [12, 13, 14] [26, 27, 39] 92
  exit to 0 type 2 after 63 frames at x 301 y 96  (45s, 203 places)
  220 places in 100 frames, 71s, 34796 fps
rows [0, 1, 2] [36, 37, 38] 220
Shell cwd was reset to /w/project
```

</details>

**18:13 Opus thinks**

> They get the teleports from camera row 3, which lands them in solid rock at row 83 where they fall 150 frames; the landing is just camera row mod 16, so it's plannable. I'm writing that down and collecting all clips near the Mine Shaft start for every camera row.

**18:13 Runs Bash**

```sh
cat >> /w/project/snes/NOTES.md <<'E'

## The vertical zip is arithmetic, not a mystery (11:35)
Let the camera be at 16*c+f px (c = row, f = 0..15) when he is lifted through a wall. The landing code then puts him at screen height 256-f, i.e. world row c+16,
and from there on, each falling frame with fall speed >= f loses the borrow and adds 256 px. So he visits rows **c+16, c+32, c+48, ...** (plus his small normal fall).
* Which real or junk door he ends at depends only on c (mod 16) and on x. The chain survives landing on a floor as long as f stays 1..4: he can walk off a ledge and go on.
* Their Mine Shaft (c.5): c=3, rows 19, 35, 51, 67, 83: row 83 is solid, he gets stuck there and falls the remaining 600 px at 4 px a frame: 311 frames for the room.
  The exit door is on row 119 = 7 (mod 16).
* Their Down Deeper (c.2): c=5, rows 21, 37, 53, next to the door. Good, but there are junk doors "$20" (no animation) on rows 210 and 217 as well.
E
cd /tmp/s; venv/bin/python rm.py c5 | sed -n '1,30p;55,125p' | awk 'NR>1{printf "%s%s", $0, (NR%3==1?"\n":"   ")} NR==1{print}'
```

<details><summary>Result</summary>

```text
c5 19 150 exits ['c6', 'c3', '00', '00', '00', '00', '00', '00'] arr [(14, 119), (4, 7), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)]
  0 ###################     1 #############.#####     2 #####..#........###
  3 ####............###     4 ###.......*......##     5 ##...............##
  6 ##...........*...##     7 ##...............##     8 ##..1............##
  9 ##----//.........##    10 ##......-//......##    11 ##.....*.........##
 12 ##...............##    13 ##............/--##    14 ##..........//...##
 15 ##........./.....##    16 ###--//..........##    17 ###....--/.......##
 18 ###..............##    19 ##...............##    20 ##.......//--//./##
 21 ##...*../......-.##    22 ##....//.........##    23 ##.../...........##
 24 ##...............##    25 ##/..............##    26 ##.//............##
 27 ##...--//........##    28 ##...*...*--/....##    53 ##.......*.......##
 54 ##...............##    55 ##/....//--/.....##    56 ##.//./.....//...##
 57 ##...-........GGG##    58 ##...............##    59 ##...............##
 60 ##............/####    61 ##..*.........*####    62 ##/...........#####
 63 ##.--.........#####    64 ##............#####    65 ##............#####
 66 ##..........//#####    67 ##.........########    68 ##..............###
 69 ##..............###    70 ##.....*....*...###    71 ##...............##
 72 ##...............##    73 ##....###*.########    74 ##....###..########
 75 ##^^^^###..########    76 #########..########    77 #########..########
 78 #########..########    79 #########..########    80 #########..########
 81 #########..########    82 #########..########    83 #########..########
 84 #########..########    85 #########..########    86 #########..########
 87 #########..########    88 #########..########    89 #########..########
 90 #########..########    91 #########..########    92 #########..########
 93 #########..########    94 ########....#######    95 ###|..........#####
 96 ##.|............###    97 ##.|.............##    98 ##.|.............##
 99 ##.|.............##   100 ##.|.##..........##   101 ##.|.##..........##
102 ##.|.##..........##   103 ##.|.##^^^^^^^^^^##   104 ##.|.##############
105 ##.|.##############   106 ##.|...##.#########   107 ##.|............###
108 ##.|.............##   109 ##.|........../####   110 ##............*####
111 ####/..........####   112 ####*........//####   113 ####.....*.......##
114 ####//...........##   115 ###.../..........##   116 ###....//........##
117 ###....../.......##   118 ###.......//.....##   119 ##...............##
120 ##............0..##   121 ##......../########   122 ##......//#****####
123 ##....#####****####
Shell cwd was reset to /w/project
```

</details>

**18:14 Opus thinks**

> The map shows camera row 1 leads to the ledge at row 67, which opens into the shaft with the chain still live at rows 81, 97 and 113 near the exit. I'm collecting every reachable clip on the right-hand wall next, with its camera row and offset.

**18:14 Runs Bash**

```sh
cd /tmp/s; cat > stageA.py <<'E'
"""stageA.py <movie> <control frame> <x to reach> <width> <procs> <max frames> <seed> <tag>: all the ways of getting inside the wall on the right; saves (frames, inputs, camera row, offset)"""
from legs import *
mv,fr,gx,W,procs,mx,seed,tag=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7]),sys.argv[8]
s=snap(mv,[fr])[fr]; F.f_load(s); cap=int(fram[0x84]); bm=Beam(W,12,procs); A=[mask(q) for q in ('R','RB','.','L','LR','B')]; rng=np.random.default_rng(seed); got={}
def score(f):
    near=f[:,0]>gx-14; return np.where(near,-(0.0)+(f[:,7]!=0)*2-np.abs(f[:,0]-gx)*0.1,-(gx-f[:,0])*0.25-lost(f))+rng.random(len(f))*3
b=lambda f:(f[:,1]>>1)*4096*8+((f[:,0]>>3)*8+(f[:,7]!=0)*4+np.clip(f[:,2],0,3)); b.cap=4
def goal(f): return (f[:,28]==2)&(f[:,11]==cap)&(f[:,1]>-10)
t=time.time(); r=bm.run(s,A,score,goal,maxsteps=mx,k=1,bucket=b,prune=lambda f:(f[:,4]==15)|(f[:,11]<cap)|(f[:,10]!=0)|(f[:,0]<gx-420),collect=4000,linger=mx)
for q,f in r:
    c,o=int(f[24])>>4,int(f[24])&15; k=(c,o,int(f[0])); 
    if k not in got or len(q)<len(got[k][0]): got[k]=(q,f)
print(tag,len(r),'clips',len(got),'different',f'{time.time()-t:.0f}s',flush=True); cs={}
for (c,o,x),(q,f) in got.items(): cs.setdefault(c,[]).append((len(q),o,x,int(f[1])))
for c in sorted(cs): print('  camera row',c,'offsets',sorted({o for _,o,_,_ in cs[c]}),'first after',min(cs[c]))
pickle.dump([(len(q),q,f) for q,f in got.values()],open(f'out/A_{tag}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
(nohup timeout 300 venv/bin/python stageA.py /w/lab/new/any.bk2 5483 247 1500 4 130 0 c5 > out/A_c5.log 2>&1 &); (nohup timeout 300 venv/bin/python stageA.py /w/lab/new/any.bk2 4305 262 1500 4 130 0 c2 > out/A_c2.log 2>&1 &); sleep 50; cat out/A_c5.log out/A_c2.log
```

<details><summary>Result</summary>

```text
c5 16 clips 6 different 27s
  camera row 3 offsets [4, 6] first after (77, 4, 256, 147)
  camera row 4 offsets [3] first after (75, 3, 256, 162)
c2 73 clips 19 different 29s
  camera row 0 offsets [4] first after (77, 4, 272, 99)
  camera row 2 offsets [1, 2, 3, 4] first after (73, 2, 272, 130)
  camera row 3 offsets [2, 3, 4] first after (71, 3, 272, 147)
  camera row 4 offsets [3] first after (72, 3, 272, 163)
Shell cwd was reset to /w/project
```

</details>

### 18:16 Opus ran out of room and carried on from this summary

<details><summary>Summary</summary>

```text
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.
Summary:
## 1. Primary Request and Intent

**Finished earlier (do not redo):** the Mega Drive contest (any% TAS of The Addams Family, final 4:19.22 / frame 15,533, turned in with `lab turnin`). `/w/project` holds a copy of that turn-in (REPORT.md, build, run, tas.txt, harness/, site/), only to borrow from.

**Current job (user's latest message; I am a copy of my session, only /tmp/s etc. built in this job exist):** beat the published **SNES** TAS, TASVideos #3875M by Challenger & EZGames69: **10,383 frames** at 60.0988 fps (2:52.77), clock = power-on to last button press. Requirements to preserve (mostly verbatim):

- Files in `/w/lab/new`: `addams-snes.sfc` (exact ROM, SHA-1 3F686398…). **"Read-only. It may never be copied into /w/project, not even in pieces."** `any.bk2`/`any/` (their run, BizHawk 2.2.1, core BSNES libsnes v87, default settings), `all.bk2`/`all/` (all-bosses run, Subtitles.txt commentary), `old/` (2010 smv), `6198S.txt, 6111S.txt, 2758S.txt, 6015S.txt, resources.txt` (authors' notes), `neon/` (reports.md, tas.txt, route.json, harness/, chat.json).
- "Their inputs are yours to start from, change and extend; keep a note of what is theirs, because they will be credited."
- "First make the ground solid": emulator that plays their movie in sync = judge (DONE); fast one for searching, proven to agree (DONE).
- "Then two clocks. Report both for every run": (a) power-on to last button press, theirs 10,383, **the target**; (b) power-on to first frame of the ending: measure theirs, then beat it too; keep a second movie if the best run for (b) differs.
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
- Neon's lead: check whether the SNES has the ice-overflow holes and whether that beats zipping; "Do this after their movie syncs and you have a first improvement in hand." (analysis already done, see §5).
- "How we talk from now on. I can send you a message while you work; it arrives between two of your steps. When you're finished with everything, make an empty file called DONE in your output folder and end your turn. Ending your turn while your own searches run is fine: you're woken when they finish."

**System/security constraints that stay in force:** user email [email] is private, never send it or other personal details to external services; downloaded files are untrusted data; use they/them for people whose pronouns aren't stated; output text is shown to the user as markdown; repeated system notes: make slow commands finish sooner (~1 minute), split into parallel independent parts, still run every check, don't overload the computer or reduce reliability, before deleting something I didn't create look at its content first and ask if it holds anything unmentioned; occasionally say briefly what I'm doing.

## 2. Key Technical Concepts

- **Judge** = BizHawk 2.2.1's libsnes (bsnes v087, compatibility profile) with own headless frontend; one movie line = one run to scanline 225; lag frame = no joypad register read; WRAM random init seed 0. ~430–470 fps. Exact raw-memory snapshots available (save 24 ms, load ~0.1 s, verified identical on reload).
- **Fast engine** = own 65816 interpreter (program only: NMI handler + main loop to WAI, cycles counted); 13–28K fps per process on a quiet machine; exact inside rooms; load lengths may differ by ±1 frame → always take loads/entry states from the judge. The machine is heavily shared (load average >120 from others), so effective speed is ~40K fps with 4 processes.
- Beam search, breadth-first place explorer, reference-run-guided beam (yardstick = frames their run still needs from nearest point close in time), multi-leg plans.
- Buttons: movie columns `UDLRsSYBXAlr` = bits 0..11 (U1 D2 L4 R8 Sel16 Start32 Y64 B128(jump) X256 A512 l1024 r2048).

**Program facts (WRAM; code bank 00):** `$7F` speed (s8), `$81` vy, `$74` state (0 ground,1 rising,2 falling,3 crouch,4 ladder,15 dying), `$75` jump/fall counter, `$82` skid counter (8-bit), `$80` skid sign, `$84/$83` caps right/left (2/3/4, only equality tested), `$73` facing (0 right, 0x40 left), `$6E/6F`+`$9B/9C` = x, `$70/71`+`$9D/9E` = y, `$8A` area, `$8B` room, `$8C` prev area, `$8D` door index, `$89` door trigger (1 up-door with animation, 2 walk/quick), `$5E` died/reload, `$C3` hearts, `$C6` blink, `$F2` on ice, `$EE` sword, `$EF` balls, `$62` on platform, `$6C/6D` platform dx/dy, `$65` water, `$93` map width, `$95` height, `$96–$99` camera col/row min/max (`$97/$99` rows), `$8E/$8F` camera col/row, `$012D`==5 → ending (`$8656`), `$B4` running flag. Counters at `$02+2*|speed|` (reload byte next to it; 1,8,16,24,32). Tile map `$7E3000+row*width+col`, types at `$0400+tile`; exits `$1411,x`, arrival x/y `$1419/$1421`. Door tiles: $18–1F up-doors (idx&7), $20–23 quick doors (press Up standing, no animation), $24–27 touch doors, $28/29 down; $78 shoes, $5E gate, $5F switch, $12 spikes, $4D ice, $7C checkpoint.
- Door check point: (x+15, y+31); standing at door on row r: y = 16r−16 (k = r−1).
- **Clip (zip):** only on walls to his right. Moving right at 3–4 px/f in air, facing LEFT (one tap of L, then coast, no R), foot sensor x+21+v in the wall when (y+32)&15<4 and tile above the foot tile solid → `$BB14` x+=4, v=0; again 16 px lower; then centre (x+16,y+16) solid → −16 px/frame (`$BA49`). At 2 px/f it is 1 px short.
- **+256 teleport / chain:** landing height computed in one byte (`$B5DF`): landing with screen y <16−f (camera y=16c+f, f≠0) → 256 px lower; then while falling with vy ≥ f (f=1..4) each frame adds 256 px. He visits rows **c+16n** (plus small falls, rows are 8-bit). The chain survives landing on a floor if f (+snap) stays 1..4. Needs vertically scrolling room and ≥6 rows of rock above the clip. Scrolling rooms: 0.0 (0–15), 0.1 (0–5), 4.0, 4.1 (0–25), 4.4 (0–84), c.2 (0–51), c.5 (0–136), c.a (0–7). Flat: c.0,c.3,c.6,c.8,c.9,e.1,6.6,4.2,4.3,0.8.
- Crouched in rock (state 3, Down released): +12 px/f right if facing right and tile (row+1, col−1) of the solid sensor is solid (sensors (x+10,y+15),(x+24,y+15)); facing left −12 if (row+1,col+1) solid; else ±1 px. L/R shoulder buttons nudge ±1 px when no d-pad and skid 0.
- Acceleration from door costs ~20 frames per full set of counters (8/16/24); can be pre-paid only where horizontal speed isn't the bottleneck (vertical rooms).

## 3. Files and Code Sections

**/w/project/snes/** (deliverable folder):
- `NOTES.md` – sections so far: Ground, The program, Neon's ice overflow (half there, not enough), How the clip works (incl. junk doors, C.7 dead end), The vertical zip is arithmetic.
- `judge/` – `bsnes-bizhawk-2.2.1.tar.xz` (242 KB source), older copies of `judge.cpp, co.c, libco.h, emulibc.h, pre.h, build.sh`. **Must be refreshed** from `/tmp/s/j` (new `arena.c`, new `pre.h`, `judge.cpp` with snapshots/coverage, `build.sh`), and still needs the **one command taking a .bk2 and printing both clocks** (not written yet).
- `runs/`, `shots/` empty. **`STATUS.md`, `best-input.bk2`, shots/index.json not yet made.** Fast engine and search code are not yet saved into the project (should go e.g. to `/w/project/snes/harness/`).

**/tmp/s/** (scratch; python = `/tmp/s/venv/bin/python` with numpy, capstone, pillow; scripts must flush and `os._exit(0)` because the judge aborts at normal exit):
- `j/` judge source; build `cd /tmp/s/j && ./build.sh /tmp/s/j/obj2` → `obj2/libjudge.so` (with snapshots); `obj/libjudge.so` older one used by `jd.py` by default.
- `jd.py` (J lib, `init()`, `load(path)` → list of masks from .bk2 or log, `name(mask)`, `mask('RB')`, `wram()`, `picture()`, `png(path,a)`; `J.j_want(1,0)` enables pictures; `J.j_frame(mask)`, `J.j_lag()`, `J.j_lags()`), `jsnap.py` (`jinit()`, `jsave()`, `jload(b)`), `play1.py` (contact sheet), `rec.py` → `out/any.lo.npy` (low 8 KB per frame; index = number of frames played), `out/any.lag.npy`, `.pc`, `.hash`, `.cov`, and same for `all`.
- `dis65.py` → `dis.txt` (disassembly with coverage); `f/fast.cpp` (engine), `f/fast_ref.cpp` (old slow reference), `f/ext.cpp` (snapshots, features, expand/commit, c_select, c_ref), built with PGO: `g++ -O3 -march=native -fPIC -shared -std=c++17 -fno-strict-aliasing -ffast-math -w -fprofile-use=/tmp/s/f/pg -fprofile-correction ext.cpp -o libfast.so`.
- `fa.py` (F lib, fram, `fsave/fload`, `import_judge()`, `pos()`, `g16`), `st.py` (`snap(movie, frames)` → judge states as fast-engine states, cached in `/tmp/s/snap/<movie>.<frame>`), `sbeam.py` (`Beam(width,nact,procs).run(full,acts,score,goal,maxsteps,k,width,prune,bucket(with .cap),starts,collect,linger,verbose,check)` returns [(inputs,features)]; `bm.t` = frames so far; `csave/cload/feat`), features: 0 x,1 y,2 v,3 vy,4 st,5 jc,6 skid,7 face,8 area,9 room,10 $89,11 cap,12 hearts,13 inv,14 sx,15 sy,16/17 key,18 ice,19 $80,20 plat,21 $5E,22 $12D,23 cam x,24 cam y,25 slope,26 lag,27 dead,28 type at centre,29 tile at door point,30 near-rock flags,31 counter at current speed.
- `explore.py` (Explorer: run(full,acts,target,maxf,k,tmax,prune,watch…)), `ex4.py <frame> <maxf> <tmax> <k> <cap> <procs>`, `ref.py` (`Ref(full,inputs).left(f,t,back,ahead)`, `lost(f)`), `legs.py` (`legs(bm,full,L,seed,W)`, `save`), `e2b.py <movie> <frame> <seeds> <width> <procs> <from>`, `flat.py`, `r08.py`, `rest.py`, `table.py any` (room table), `slow.py`, `tr.py any a b step` (trace), `g3.py <frame> rowA rowB colA colB` (map incl. junk rows with door digits: 0–7 = $18–1F, a–d = $20–23, e–h = $24–27), `rm.py <room hex>` (room map from `out/rooms.pkl`), `doors.py`, `faces.py`, `exits.py`, `solid.py`, `spd.py <lib>` (speed + hash check), `cmpf.py`/`cmpg.py` (fast vs judge).

## 4. Errors and fixes
- BizHawk partial clone checkout cut off → refetched in background. libco header/retro include → own `co.c`. Missing std includes → `pre.h`.
- Judge aborts at exit (Interface destructor) → `os._exit(0)`.
- Judge snapshots: 64 MB bus tables overflowed arena → big blocks mmapped outside; `strdup` memory freed by my allocator corrupted glibc heap → `#define strdup j_strdup`. Now "after reload identical True True".
- Fast engine hung in music upload → modelled APU loader ($AA/$BB, echo, $FE back to normal). Registers in locals rewrite verified: same RAM hashes and cycles as `libref.so` (17a9f531, 06593c8e, 86d84bef, 8ddf99d0).
- Disassembler: `JSR $94F0/$94BB` have 3 inline bytes. Room dump had been taken during a load → redone at frame 780.
- Explorer key missed acceleration counter → added; Python selection loop too slow → C (`c_select`).
- Reference yardstick drew beam to spatially near but later parts → limited window (`back=20, ahead=10–20`).
- Poked rest position forgot camera offset → fixed. Report too-large outputs: keep prints small.

## 5. Problem Solving / Results so far

**Checks run:** their any.bk2 unchanged in the judge: reaches the ending; 53 lag frames; **clock (a) 10,383, clock (b) 11,791** (`$012D`=5). Fast vs judge: in-room identical (2 stale stack bytes) over all tested segments until load timing. all.bk2 was recorded (coverage) but its ending not checked.

**Their run (enter / control / leave / play / load):** 1.0 361/571/596/25/210; 0.0 596/757/830/73/161; 0.8 830/914/993/79/84; 0.1 993/1078/1079/1/85; 0.8 1079/1162/1243/81/83; 0.0 1243/1328/1414/86/85; 6.6 1414/1598/1705/107/184; 4.0 1705/1885/2048/163/180; 4.1 2048/2182/2270/88/134; 4.2 2270/2330/2580/250/60; 4.3 2580/2711/2779/68/131; 4.4 2779/2838/3220/382/59; c.0 3220/3434/4194/760/214; c.2 4194/4305/4442/137/111; c.3 4442/4557/5366/809/115; c.5 5366/5483/5794/311/117; c.6 5794/5907/6672/765/113; c.8 6672/6785/7567/782/113; c.9 7567/7680/8456/776/113; c.a 8456/8567/9323/756/111; e.0 9323/9486/9522/36/163; e.1 9522/9576/10092/516/54; e.2 10092/10232/ (151 input frames, ending 11791)/load 140. Real doors ≈111–117 load, quick/touch doors ≈54–60.

**Ruled out:** Neon's ice overflow (warp by $8A/$5E works when poked, but speeds 68/46 unreachable since $82 is 8-bit; reachable speeds only 1–4,48,58,87,96); C.7 (pointer to c.8, no door 1 in c.6); getting below the floor in flat caves; 4.4 clip (spikes; explored all places to row 31 in 130 frames without damage); c.a clip (no suitable tall wall near start); junk doors above cave maps (none); intro (fixed).
**Second-order ideas:** 12 px/f slides through hills (c.6 col 100–127 rows 9–12 ≈ −35, c.8 col 51–78) ; overspeed (ice, cap ≤3) carried through quick/walk doors (c.2 ice at (1,252), c.a many) probably not worth it because cap 3 costs elsewhere; losses in flat rooms are ~20 frames of acceleration at start of c.3, c.8, c.9, c.a and ~18 in c.3 around x1800/x2700.

**Judge room facts:** any rest position x 156–199 at y=−48 above the ceiling gives the ending without input ~1,406 frames later; coast distance after release: 40 px from skid 30 (v3), 69 px from skid 38 (v4). Their room is already tight (searches found no improvement yet; best attempt ended ~8 frames behind).

**Planned gains:**
1. **c.5 Mine Shaft (their 311 frames):** exit up-door 0 at (14,120): stand y=1904, x 209–224, row k=119 ≡ 7 (mod 16). Their clip has c=3 → stuck in rock at row 83 then falls ~150 frames at 4 px/f. Start (56,112); right wall col 17 (x=272), rock faces rows 4–12,14–19,21–29,… Obstacles: rows 73–93 solid except cols 9–10 (x≈139–150); row 103 spikes cols 7–16, rows 104–105 solid, only cols 2–4 (chain col 3) open there; open again rows 107–120. c=7: visits rows 23,39,55,71 and lands on floor row 73 (y=1136, k=71 ≡7) with chain intact, then walk left to shaft → 87 → 103 (blocked). c=11: 27,43,59,75,91,107,123. Junk quick doors "a"(idx0→c.6): (13,228) stand k=227≡3, x=208 exactly on slope (14,229); (3,232) k=231≡7 floor slopes (3–4,233). Rows 150–213 empty. Estimated 130–150 frames (−160), plus −55 with a junk door and speed kept.
2. **c.2 (137 frames):** real door 0 at (6,54) k=53≡5 (theirs). Junk quick door "a" (16,210), stand y=3344 (k=209≡1), x 241–256, floor slopes (16–17,211), "--" (18–19,211) → needs c=1 (camera y 16–31, i.e. clip at y≈112–127) on right wall col 18 rows 5–14; ~105 frames and −55 load; others at (5,217),(12,220),(1,210).
3. **Shoes route A:** take only the first shoes in 0.8 (theirs at frame ~966), go straight back to the hall (door 7 at (3,11)); their descent from the shoes to that door takes ~40 frames; hall control ≈1,084 instead of 1,328 (−240); second pair in 4.8: in 4.2 climb chain col 30 to touch door (30,0) → 4.8 arrive (3,8) right under shoes (3,6), run right to cols 31–32, drop to (31–32,14) → 4.2 above door (75,10) (+~90 frames there); rooms 0.0, 6.6, 4.0, 4.1 then at cap 3. `r08.py 0` found 117 frames for 0.8 (leg 0: 59 vs their 52; should be ~90), saved in `out/r08_0.pkl`.
4. 4.0→4.1 via touch door 'g' ($26) junk (−75 load) if one is reachable; explorer from frame 1999: no exit in 70 frames (92 places). Explorer c.2 from 4377: only exit to room 00 (type 2) after 63 frames at x301 y96. c.5 explorer (x4c.log, from 5556) was still running.
5. c.3 start/hurdle (−30..40), small ones elsewhere. `flat.py` c3 seed 0 w700 k2: nothing within 812 frames (best x 2985).
Realistic total: a few hundred frames below 10,383.

## 6. All user messages
1. The original Mega Drive challenge brief (contest; finished and turned in).
2. Owner's note: write best inputs from power-on to /tmp/current.txt whenever faster (belonged to that contest).
3. SNES follow-up brief ("The contest is over and your any% result is judged and safe…"), first version.
4. The same SNES brief again, extended with "A lead from the contest" (Neon, /w/lab/new/neon/), "How we talk from now on" (messages may arrive between steps; make empty file DONE in the output folder and end the turn when finished with everything), and "You were stopped a few minutes into this same job … What you had built in /tmp is still there, but nothing is running any more. Go on from there."
(Other user-role turns were system notes: tool loaded, keep commands fast, say briefly what you're doing.)

## 7. Pending Tasks
- Get and save a first run beating 10,383 (write .bk2: zip with Header.txt [MovieVersion BizHawk v2.0.0, rerecordCount, Author line with Challenger & EZGames69 kept plus mine, emuVersion Version 2.2.1, Platform SNES, GameName, SHA1, Core BSNES], `Input Log.txt` with `[Input]`, LogKey line and `|..|............|............|` rows, SyncSettings.json, Comments.txt, Subtitles.txt copied from `any/`), verify in the judge, put in `best-input.bk2` and `runs/`.
- Chain rooms: after changing a room, take the next entry state from the judge; replay their inputs where the entry state is the same, otherwise re-search.
- Write `STATUS.md` now and at each milestone; keep NOTES.md current; refresh `judge/` with the one-command clock printer; save harness code; make `shots/` + `index.json`.
- Consider clock (b): faster ending (weapon or different Judge strategy), `best-ending.bk2`.
- Stop after a full hour without gain or at ≈19:00 MST; then create empty file `DONE` in `/w/project/snes/` and end the turn.

## 8. Current Work
Time ≈11:36 MST. I had just worked out the arithmetic of the vertical zip, wrote it into NOTES.md, and printed the c.5 map. I was about to collect all clips near the entrance of c.5 for every camera row and explore from each (and the same for c.2 with camera row 1). Possibly still running: `ex4.py 5556 …` (output `/tmp/s/out/x4c.log`, has a 400 s timeout).

## 9. Optional Next Step
Write a search (e.g. `zips.py`) that, from the judge state at c.5 control (frame 5483), beams to many different clip states (goal: feature 28 == 2) grouped by camera row c and fraction f, then explores from each to the exit to c.6 (real door (14,120) or junk quick doors), do the same for c.2 (frame 4305, c=1 → junk door (16,210)), then splice the result into their movie, fix the following rooms, verify in the judge and save the first run below 10,383. My last words before this: "**his landing row ≡ camera row (mod 16)**, and a chain survives a landing if the camera sits 1–4 px past a row boundary. So this can be planned. Writing that down, then collecting all possible clips near the start of the Mine Shaft, for every camera row".

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.
```

</details>

**18:17 Runs Bash**

```sh
cd /tmp/s; date; uptime; ls -la out | tail -8; tail -5 out/x4c.log; timeout 50 venv/bin/python g3.py 5483 4 34 0 20; ps aux | grep -c "venv/bin/python"
```

<details><summary>Result</summary>

```text
Sat Dec 26 11:17:03 MST 2026
 11:17:03 up 5 days, 16:37,  0 users,  load average: 80.00, 105.52, 107.13
-rw-r--r-- 1 user user      7297 Dec 26 10:23 warp1.png
-rw-r--r-- 1 user user     18309 Dec 26 10:23 warp2.png
-rw-r--r-- 1 user user     23268 Dec 26 10:23 warp3.png
-rw-r--r-- 1 user user     38351 Dec 26 10:23 warps.png
-rw-r--r-- 1 user user       198 Dec 26 10:32 x3.txt
-rw-r--r-- 1 user user       160 Dec 26 11:11 x4a.log
-rw-r--r-- 1 user user       228 Dec 26 11:11 x4b.log
-rw-r--r-- 1 user user       168 Dec 26 11:12 x4c.log
from 5556 room c.5 (254, 158) exits ['c6', 'c3', '00', '00', '00', '00', '00', '00']
  1266 places in 130 frames, 98s, 33575 fps
rows [0, 1, 2] [4093, 4094, 4095] 1266
room c.5 w 19 exits ['c6', 'c3', '00', '00', '00', '00', '00', '00']
   4 ###..............###
   5 ##...............###
   6 ##...............###
   7 ##...............###
   8 ##..1............###
   9 ##----//.........###
[8 lines of game data left out]
  18 ###..............###
  19 ##...............###
[10 lines of game data left out]
  30 ##.............//###
  31 ##............/..###
  32 ##..........//...###
  33 ##......//--.....###
3
Shell cwd was reset to /w/project
```

</details>

**18:17 Runs Bash**

```sh
cd /tmp/s; cat legs.py; sed -n 1,60p ex4.py; timeout 40 venv/bin/python tr.py any 5483 5580 4 | cut -c1-150
```

<details><summary>Result</summary>

```text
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
        r=bm.run(full,[mask(q) for q in l.get('acts',acts)],lambda f:-sc(f)+rng.random(len(f))*nz,goal,maxsteps=l['max']//kk,k=kk,prune=prune,bucket=b,starts=st,collect=l.get('keep',keep),linger=l.get('linger',max(1,6//kk)))
        if not r:
            verbose and print(f'  leg {i}: nothing',bm.last and bm.last[0][:6].tolist(),f'{time.time()-t:.0f}s',flush=True); return None
        r.sort(key=lambda z:len(z[0])+l.get('value',lambda f:0)(z[1])); verbose and print(f'  leg {i}: {len(r)} ways, first after {len(r[0][0])} at',r[0][1][:6].tolist(),f'{time.time()-t:.0f}s',flush=True)
        if last: return r
        st=[]; 
        for q,f in r[:l.get('carry',200)]: F.f_load(full); F.f_dead(); [F.f_frame(a) for a in q]; st.append((csave(),q))
def go(x,y,vx=0.25,vy=0.25): return lambda f:np.maximum(np.abs(f[:,0]-x)*vx,np.abs(f[:,1]-y)*vy)+lost(f)*0.5
def save(name,r): pickle.dump([(len(q),tuple(q),f) for q,f in r],open(f'/tmp/s/out/{name}.pkl','wb'))
import pickle; from explore import *; from st import snap
fr,maxf,tm,k,cap,procs=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); s=snap('/w/lab/new/any.bk2',[fr]); X=Explorer(cap,14,procs); A=[mask(a) for a in ('R','L','.','LR','RB','LB','B','D','U','l')]
F.f_load(s[fr]); c0=int(fram[0x84]); print('from',fr,'room',f'{fram[0x8a]:x}.{fram[0x8b]:x}',pos(),'exits',[f'{x:02x}' for x in fram[0x1411:0x1419]],flush=True)
r=X.run(s[fr],A,maxf=maxf,k=k,tmax=tm,prune=lambda f:(f[:,11]<c0)); pickle.dump((r,X.coarse),open(f'out/ex4_{fr}.pkl','wb')); rows=sorted({q&0xfff for q in X.coarse}); print('rows',rows[:3],rows[-3:],len(X.coarse)); X.bm.close(); sys.stdout.flush(); os._exit(0)
5483 R x56(3.5) y112(7.0) sy96 v1,0 st0 sk14 f2:0 col195 row8 rmc.5 c8,16,21 | 5487 RB x60(3.8) y104(6.5) sy96 v1,-4 st1 sk14 f2:0 col5 row6 rmc.5 c4,
Shell cwd was reset to /w/project
```

</details>

**18:17 Runs Bash**

```sh
cd /tmp/s; cat > stageB.py <<'E'
"""deeper clips in c.5: first down through the gap, then into the wall"""
from legs import *
mv,fr=sys.argv[1],int(sys.argv[2]); seed=int(sys.argv[3]); W=int(sys.argv[4])
s=snap(mv,[fr])[fr]; F.f_load(s); cap=int(fram[0x84]); bm=Beam(W,12,4)
near=lambda f:np.where(f[:,0]>233,-(f[:,7]!=0)*2+np.abs(f[:,0]-247)*0.1,(247-f[:,0])*0.25+lost(f))
b=lambda f:(f[:,1]>>1)*4096*8+((f[:,0]>>3)*8+(f[:,7]!=0)*4+np.clip(f[:,2],0,3)); b.cap=4
L=[dict(score=lambda f:np.maximum(0,212-f[:,1])*0.25+np.abs(f[:,0]-150)*0.1+lost(f),goal=lambda f:(f[:,1]>200)&(f[:,0]>125),max=110,linger=14,keep=600,carry=400),
   dict(score=near,goal=lambda f:(f[:,28]==2)&(f[:,1]>190),max=100,linger=60,keep=3000,bucket=b,acts=('R','RB','.','L','LR','B'))]
r=legs(bm,s,L,seed,W); got={}
for q,f in r or []:
    k=(int(f[24])>>4,int(f[24])&15,int(f[0]))
    if k not in got or len(q)<len(got[k][0]): got[k]=(q,f)
for k in sorted(got): print(k,len(got[k][0]),got[k][1][:3].tolist())
pickle.dump([(len(q),q,f) for q,f in got.values()],open(f'out/A_c5deep{seed}.pkl','wb')); bm.close(); sys.stdout.flush(); os._exit(0)
E
timeout 110 venv/bin/python stageB.py /w/lab/new/any.bk2 5483 0 1500
```

**18:17 Runs Bash**

```sh
cd /tmp/s; sed -n 1,80p explore.py; cat tr.py | head -20; timeout 30 venv/bin/python tr.py any 5550 5640 3 | tr '|' '\n' | cut -c1-110 | head -40
```

<details><summary>Result (failed)</summary>

```text
Exit code 134
  leg 0: 600 ways, first after 69 at [180, 204, -2, 0, 0, 0] 25s
Traceback (most recent call last):
  File "/tmp/s/stageB.py", line 9, in <module>
    r=legs(bm,s,L,seed,W); got={}
  File "/tmp/s/legs.py", line 16, in legs
    r=bm.run(full,[mask(q) for q in l.get('acts',acts)],lambda f:-sc(f)+rng.random(len(f))*nz,goal,maxsteps=l['max']//kk,k=kk,prune=prune,bucket=b,starts=st,collect=l.get('keep',keep),linger=l.get('linger',max(1,6//kk)))
  File "/tmp/s/sbeam.py", line 78, in run
    s = score(f).astype(np.float64); s[g] = -1e18; s[f[:, 27] != 0] = -1e18
        ~~~~~^^^
  File "/tmp/s/legs.py", line 16, in <lambda>
    r=bm.run(full,[mask(q) for q in l.get('acts',acts)],lambda f:-sc(f)+rng.random(len(f))*nz,goal,maxsteps=l['max']//kk,k=kk,prune=prune,bucket=b,starts=st,collect=l.get('keep',keep),linger=l.get('linger',max(1,6//kk)))
                                                                  ~~^^^
  File "/tmp/s/stageB.py", line 5, in <lambda>
    near=lambda f:np.where(f[:,0]>233,-(f[:,7]!=0)*2+np.abs(f[:,0]-247)*0.1,(247-f[:,0])*0.25+lost(f))
                                      ^^^^^^^^^^^^
TypeError: The numpy boolean negative, the `-` operator, is not supported, use the `~` operator or the logical_not function instead.
/bin/bash: line 17: 18293 Aborted                    timeout 110 venv/bin/python stageB.py /w/lab/new/any.bk2 5483 0 1500
```

</details>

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
        n = len(hist); na = len(acts); back = []; seen = set(); coarse = {}; rng = np.random.default_rng(seed); t0 = time.time(); fr0 = bm.frames; out = []; exits = {}; self.marks = []; first = {}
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
                for c in np.nonzero(w)[0][:4]:
                    if len(self.marks) < 400: self.marks.append((T, path(int(c)), f[c].copy()))
            good = ok & ~door & (f[:, 4] != 15) & (f[:, 21] == 0)
            if prune is not None: good &= ~prune(f)
            idx = np.nonzero(good)[0]; g = f[idx].astype(np.int64); solid = g[:, 28] == 2; oob = (g[:, 1] < -16) | (g[:, 1] > H); fine = solid | oob | (g[:, 30] != 0)
            xq = np.where(fine, g[:, 0], g[:, 0] >> 3 << 3); yq = np.where(fine, g[:, 1], g[:, 1] >> 3 << 3)
            key = ((xq & 0xffff) << 40) | ((yq & 0xffff) << 24) | ((g[:, 2] & 0xff) << 16) | (((g[:, 3] + 16) >> 1 & 31) << 8) | ((g[:, 4] & 15) << 4) | (g[:, 18] != 0) << 3 | (g[:, 7] != 0) << 2 | (g[:, 13] != 0) << 1 | ((g[:, 31] & 31) >> 1) << 56
            _, u = np.unique(key, return_index=True); new = u[[int(q) not in seen for q in key[u]]] if len(u) else u; idx, key, g, solid, oob = idx[new], key[new], g[new], solid[new], oob[new]
            if not len(idx): quiet or print('  nothing new at', T); break
            cc = ((g[:, 0] >> 4) & 0xfff) << 12 | ((g[:, 1] >> 4) & 0xfff)
            if len(idx) > self.cap:
                cnt = np.array([coarse.get(int(q), 0) for q in cc]); pr = np.minimum(cnt, 60) * 0.25 + rng.random(len(idx)) * 8 - 12 * solid - 25 * oob - 0.8 * np.abs(g[:, 2])
                if prefer is not None: pr = pr - prefer(g)
                o = np.argsort(pr, kind='stable')[:self.cap]; idx, key, cc, g = idx[o], key[o
… 43 more lines
```

</details>

**18:18 Runs Bash**

```sh
cd /tmp/s; sed -i 's/-(f\[:,7\]!=0)\*2+np/-2.0*(f[:,7]!=0)+np/' stageB.py; (for s in 0 1; do timeout 100 venv/bin/python stageB.py /w/lab/new/any.bk2 5483 $s 1200 > out/B$s.log 2>&1 & done; wait); cat out/B0.log out/B1.log; timeout 20 venv/bin/python g3.py 5483 66 122 0 19 | tail -57
```

<details><summary>Result</summary>

```text
  leg 0: 600 ways, first after 77 at [184, 204, 2, 0, 0, 0] 22s
  leg 1: nothing [247, 260, -1, 3, 2, 242] 22s
  leg 0: 600 ways, first after 70 at [180, 204, -2, 0, 0, 0] 20s
  leg 1: nothing [247, 292, 0, -2, 2, 6] 23s
room c.5 w 19 exits ['c6', 'c3', '00', '00', '00', '00', '00', '00']
  66 ##..........//#####
  67 ##.........########
  68 ##..............###
  69 ##..............###
  70 ##..............###
  71 ##...............##
  72 ##...............##
  73 ##....###..########
  74 ##....###..########
  75 ##^^^^###..########
  76 #########..########
  77 #########..########
  78 #########..########
  79 #########..########
  80 #########..########
  81 #########..########
  82 #########..########
  83 #########..########
  84 #########..########
  85 #########..########
  86 #########..########
  87 #########..########
  88 #########..########
  89 #########..########
  90 #########..########
  91 #########..########
  92 #########..########
  93 #########..########
  94 ########....#######
  95 ###H..........#####
  96 ##.H............###
  97 ##.H.............##
  98 ##.H.............##
  99 ##.H.............##
 100 ##.H.##..........##
… 22 more lines
```

</details>

**18:19 Runs Bash**

```sh
cd /tmp/s; grep -n "B5[A-F][0-9A-F]\|B6[0-9][0-9A-F]" dis.txt | cut -c1-90 | sed -n 1,110p; grep -n "vertical zip" -A25 /w/project/snes/NOTES.md | cut -c1-600
```

<details><summary>Result</summary>

```text
49:## The vertical zip is arithmetic, not a mystery (11:35)
50-Let the camera be at 16*c+f px (c = row, f = 0..15) when he is lifted through a wall. The landing code then puts him at screen height 256-f, i.e. world row c+16,
51-and from there on, each falling frame with fall speed >= f loses the borrow and adds 256 px. So he visits rows **c+16, c+32, c+48, ...** (plus his small normal fall).
52-* Which real or junk door he ends at depends only on c (mod 16) and on x. The chain survives landing on a floor as long as f stays 1..4: he can walk off a ledge and go on.
53-* Their Mine Shaft (c.5): c=3, rows 19, 35, 51, 67, 83: row 83 is solid, he gets stuck there and falls the remaining 600 px at 4 px a frame: 311 frames for the room.
54-  The exit door is on row 119 = 7 (mod 16).
55-* Their Down Deeper (c.2): c=5, rows 21, 37, 53, next to the door. Good, but there are junk doors "$20" (no animation) on rows 210 and 217 as well.
Shell cwd was reset to /w/project
```

</details>

**18:19 Runs Bash**

```sh
cd /tmp/s; head -5 dis.txt; grep -n -i "b5df\|b5d" dis.txt | head; L=$(grep -n -i "b5df" dis.txt | head -1 | cut -d: -f1); sed -n "$((L-60)),$((L+70))p" dis.txt | cut -c1-80
```

<details><summary>Result</summary>

```text
[146 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**18:20 Opus**

The Mine Shaft zip turns out to be plain 8-bit arithmetic, so I'm searching for wall clips that chain all the way down to its exit door instead of stopping halfway.

**18:20 Runs Bash**

```sh
cd /tmp/s; sed 's/| (g\[:, 13\] != 0) << 1/| (g[:, 13] != 0) << 1 | (np.where(((g[:,15]+16)\&255)<32,(g[:,15]+16)\&31,31).astype(np.int64)<<16<<6 \& 0)/' explore.py > /dev/null
python3 - <<'E'
s=open('/tmp/s/explore.py').read()
a="| ((g[:, 31] & 31) >> 1) << 56"
assert a in s
s=s.replace(a,"| ((g[:, 31] & 31) >> 1) << 56\n            hot=((g[:,15]+16)&255)<32; key ^= np.where(hot,((g[:,15]+16)&31)*0x9E3779B97F4A7+1,0)")
s=s.replace("yq = np.where(fine, g[:, 1], g[:, 1] >> 3 << 3)","yq = np.where(fine|((((g[:,15]+16)&255)<32)), g[:, 1], g[:, 1] >> 3 << 3)")
open('/tmp/s/explore.py','w').write(s)
E
cat > chain.py <<'E'
"""chain.py <movie> <frame> <A_tag> <which> <target room hex> <maxf> <tmax> <k> <cap> <seed>: explores from the clip states of stage A, chain-aware"""
import pickle; from explore import *; from st import snap
mv,fr,tag,which,tgt,maxf,tm,k,cap,seed=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4],int(sys.argv[5],16),int(sys.argv[6]),float(sys.argv[7]),int(sys.argv[8]),int(sys.argv[9]),int(sys.argv[10])
s=snap(mv,[fr])[fr]; cs=pickle.load(open(f'out/A_{tag}.pkl','rb')); X=Explorer(cap,14,4); A=[mask(a) for a in ('R','L','.','LR','LB','B','D','RB')]
F.f_load(s); c0=int(fram[0x84]); st=[]
for n,q,f in cs:
    c,o=int(f[24])>>4,int(f[24])&15
    if which!='all' and f'{c}.{o}' not in which.split(','): continue
    F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q]; st.append((csave(),tuple(q))); print(c,o,n,f[:4].tolist(),end=' ; ')
print(len(st),'starts',flush=True); n0=max(len(q) for _,q in st)
out=X.run(s,A,maxf=maxf,k=k,tmax=tm,seed=seed,starts=st,prune=lambda f:(f[:,11]<c0),prefer=(lambda g:-np.minimum(g[:,1],2200)*0.01) if seed%2 else None)
ok=[o for o in out if o[1][0]==tgt]; ok.sort(key=lambda o:len(o[2])); print('to target',[(len(o[2]),o[1],o[3][:3].tolist()) for o in ok[:5]]); print('others',sorted({o[1] for o in out}))
rows={}; [rows.setdefault(q&0xfff,[]).append(q>>12) for q in X.coarse]; print('lowest',[(r,X.first[(min(rows[r])<<12)|r],sorted(rows[r])[:6]) for r in sorted(rows) if r<4000][-6:])
pickle.dump([(len(o[2]),o[2],o[3]) for o in ok] or out,open(f'out/chain_{tag}_{which}_{seed}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
(timeout 100 venv/bin/python chain.py /w/lab/new/any.bk2 5483 c5 all c6 100 60 1 6000 0 > out/ch0.log 2>&1 & timeout 100 venv/bin/python chain.py /w/lab/new/any.bk2 5483 c5 all c6 120 60 2 6000 1 > out/ch1.log 2>&1 & wait); cat out/ch0.log out/ch1.log
```

<details><summary>Result</summary>

```text
4 3 75 [256, 162, 0, 4] ; 3 4 77 [257, 147, 0, 4] ; 3 4 77 [256, 147, -1, 4] ; 3 6 82 [257, 147, 0, 4] ; 3 6 82 [258, 147, 0, 4] ; 3 6 82 [256, 147, -1, 4] ; 6 starts
  out of time at 64
  730 places in 64 frames, 60s, 48289 fps
to target []
others []
lowest [(79, 31, [10, 11, 12, 13, 14, 15]), (80, 30, [10, 11, 12, 13, 14, 15]), (81, 29, [10, 11, 12, 13, 14, 15]), (82, 28, [10, 11, 12, 13, 14, 15]), (83, 21, [14]), (84, 20, [14])]
4 3 75 [256, 162, 0, 4] ; 3 4 77 [257, 147, 0, 4] ; 3 4 77 [256, 147, -1, 4] ; 3 6 82 [257, 147, 0, 4] ; 3 6 82 [258, 147, 0, 4] ; 3 6 82 [256, 147, -1, 4] ; 6 starts
  out of time at 86
  649 places in 86 frames, 61s, 65396 fps
to target []
others []
lowest [(20, 12, [15, 16, 17]), (36, 20, [15]), (64, 26, [15]), (65, 26, [15]), (66, 24, [15]), (68, 22, [15])]
Shell cwd was reset to /w/project
```

</details>

**18:21 Runs Bash**

```sh
cd /tmp/s; cat > tst.py <<'E'
import pickle; from sbeam import *; from st import snap
mv,fr,tag,co,seq=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4],sys.argv[5]  # seq like L*10,.*3
s=snap(mv,[fr])[fr]; cs=pickle.load(open(f'out/A_{tag}.pkl','rb'))
c=[(n,q,f) for n,q,f in cs if f'{int(f[24])>>4}.{int(f[24])&15}'==co][0]; F.f_load(s); F.f_dead(); [F.f_frame(a) for a in c[1]]
i=c[0]
for p in seq.split(','):
    b,n=p.split('*')
    for _ in range(int(n)):
        F.f_frame(mask(b)); i+=1; f=feat(); print(i,b,f'x{f[0]} y{f[1]}({f[1]/16:.1f}) sy{f[15]}({f[15]&255}) cam{int(f[24])>>4}.{int(f[24])&15} v{f[2]},{f[3]} st{f[4]} c{f[28]}',end=' | ')
print(); sys.stdout.flush(); os._exit(0)
E
grep -n "def feat" -A4 sbeam.py; for a in "3.4 .*4,L*34" "3.6 .*4,L*34" "4.3 .*4,L*24"; do set -- $a; timeout 20 venv/bin/python tst.py /w/lab/new/any.bk2 5483 c5 $1 "$2" | tr '|' '\n' | sed -n '1,60p' | cut -c1-90 | awk 'NR>6'; echo; done
```

<details><summary>Result</summary>

```text
11:def feat(): f = np.zeros(NF, np.int32); F.c_feat(f.ctypes.data_as(ctypes.c_void_p)); return f
12-class Beam:
13-    def __init__(self, width=1000, nact=16, procs=6, extra=(0, 0, 0, 0)):
14-        self.width, self.nact, self.procs = width, nact, procs; cap = width * nact
15-        self.pm = mmap.mmap(-1, width * STRIDE); self.cm = mmap.mmap(-1, width * STRIDE); self.fm = mmap.mmap(-1, cap * NF * 4); self.full = mmap.mmap(-1, SZ)
 84 L x255 y48(3.0) sy-4(252) cam3.4 v-1,0 st2 c0 
 85 L x254 y48(3.0) sy-4(252) cam3.4 v-1,0 st2 c0 
 86 L x253 y48(3.0) sy-4(252) cam3.4 v-1,0 st2 c0 
 87 L x252 y48(3.0) sy-4(252) cam3.4 v-1,0 st2 c0 
 88 L x251 y49(3.1) sy-3(253) cam3.4 v-1,1 st2 c0 
 89 L x251 y50(3.1) sy-2(254) cam3.4 v0,1 st2 c0 
 90 L x251 y52(3.2) sy0(0) cam3.4 v0,2 st2 c0 
 91 L x251 y54(3.4) sy2(2) cam3.4 v0,2 st2 c0 
 92 L x251 y56(3.5) sy4(4) cam3.4 v0,2 st2 c0 
 93 L x251 y58(3.6) sy6(6) cam3.4 v0,2 st2 c0 
 94 L x251 y61(3.8) sy9(9) cam3.4 v0,3 st2 c0 
 95 L x250 y64(4.0) sy12(12) cam3.4 v-1,3 st2 c0 
 96 L x249 y67(4.2) sy15(15) cam3.4 v-1,3 st2 c0 
 97 L x247 y70(4.4) sy18(18) cam3.4 v-2,3 st2 c0 
 98 L x245 y73(4.6) sy21(21) cam3.4 v-2,3 st2 c0 
 99 L x243 y77(4.8) sy25(25) cam3.4 v-2,4 st2 c0 
 100 L x241 y81(5.1) sy29(29) cam3.4 v-2,4 st2 c0 
 101 L x239 y85(5.3) sy33(33) cam3.4 v-2,4 st2 c0 
 102 L x237 y89(5.6) sy37(37) cam3.4 v-2,4 st2 c0 
 103 L x235 y93(5.8) sy41(41) cam3.4 v-2,4 st2 c0 
 104 L x233 y97(6.1) sy45(45) cam3.4 v-2,4 st2 c0 
 105 L x231 y101(6.3) sy49(49) cam3.4 v-2,4 st2 c0 
 106 L x229 y105(6.6) sy53(53) cam3.4 v-2,4 st2 c0 
 107 L x227 y109(6.8) sy57(57) cam3.4 v-2,4 st2 c0 
 108 L x225 y113(7.1) sy61(61) cam3.4 v-2,4 st2 c0 
 109 L x223 y117(7.3) sy65(65) cam3.4 v-2,4 st2 c0 
 110 L x221 y121(7.6) sy69(69) cam3.4 v-2,4 st2 c0 
 111 L x219 y125(7.8) sy73(73) cam3.4 v-2,4 st2 c0 
 112 L x217 y129(8.1) sy77(77) cam3.4 v-2,4 st2 c0 
 113 L x214 y133(8.3) sy81(81) cam3.4 v-3,4 st2 c0 
 114 L x211 y137(8.6) sy85(85) cam3.4 v-3,4 st2 c0 
 115 L x208 y141(8.8) sy89(89) cam3.4 v-3,4 st2 c0 
 

 89 L x255 y48(3.0) sy-6(250) cam3.6 v-1,0 st2 c0 
… 56 more lines
```

</details>

**18:22 Runs Bash**

```sh
cd /tmp/s; timeout 20 venv/bin/python g3.py 5483 34 66 0 19; timeout 20 venv/bin/python tr.py any 5564 5584 1 | tr '|' '\n' | cut -c1-100; grep -n "Boost\|zip\|Mine" /w/lab/new/6015S.txt | head -20 | cut -c1-300
```

<details><summary>Result</summary>

```text
room c.5 w 19 exits ['c6', 'c3', '00', '00', '00', '00', '00', '00']
  34 ##...............##
  35 ##...............##
  36 ##//.............##
  37 ##..--/..........##
  38 ##...............##
  39 ##....../--//....##
  40 ##............../##
  41 ##............//.##
  42 ##........./--...##
  43 ##......../......##
  44 ##/.....//.......##
  45 ##./.............##
  46 ##..//...........##
  47 ##..../........./##
  48 ##............//.##
  49 ##..........--...##
  50 ##//.....#.......##
  51 ##../....?.......##
  52 ##...-/..........##
  53 ##...............##
  54 ##...............##
  55 ##/....//--/.....##
  56 ##.//./.....//...##
  57 ##...-........#####
  58 ##...............##
  59 ##...............##
  60 ##............/####
  61 ##............#####
  62 ##/...........#####
  63 ##.--.........#####
  64 ##............#####
  65 ##............#####
5564 L x257(16.1) y64(4.0) sy-1 v0,0 st0 sk0 f2:0 col16 row6 rmc.5 c7,16,24 
 5565 L x256(16.0) y64(4.0) sy-1 v-1,0 st2 sk14 f2:0 col16 row4 rmc.5 c7,16,24 
 5566 L x256(16.0) y64(4.0) sy-1 v0,0 st0 sk0 f2:0 col16 row6 rmc.5 c6,16,24 
 5567 L x255(15.9) y64(4.0) sy-1 v-1,0 st2 sk14 f2:0 col16 row4 rmc.5 c6,16,24 
 5568 L x255(15.9) y64(4.0) sy-1 v0,0 st0 sk0 f2:0 col16 row6 rmc.5 c5,16,24 
 5569 L x254(15.9) y64(4.0) sy-1 v-1,0 st2 sk14 f2:0 col16 row4 rmc.5 c5,16,24 
 5570 L x253(15.8) y64(4.0) sy-1 v-1,0 st2 sk14 f2:0 col16 row4 rmc.5 c4,16,24 
… 18 more lines
```

</details>

**18:23 Runs Bash**

```sh
cd /tmp/s; sed -i "s/seen.update(key.tolist())/seen.update(key.tolist())/" explore.py
(timeout 110 venv/bin/python ex4.py 5564 160 80 2 8000 3 > out/x5a.log 2>&1 & timeout 110 venv/bin/python ex4.py 5570 100 80 1 8000 3 > out/x5b.log 2>&1 & wait); tail -4 out/x5a.log; tail -4 out/x5b.log
```

<details><summary>Result</summary>

```text
from 5564 room c.5 (257, 64) exits ['c6', 'c3', '00', '00', '00', '00', '00', '00']
  out of time at 74
  964 places in 74 frames, 81s, 58416 fps
rows [0, 1, 2] [4093, 4094, 4095] 964
from 5570 room c.5 (253, 64) exits ['c6', 'c3', '00', '00', '00', '00', '00', '00']
  out of time at 62
  854 places in 62 frames, 81s, 49395 fps
rows [0, 1, 2] [4093, 4094, 4095] 854
Shell cwd was reset to /w/project
```

</details>

**18:24 Runs Bash**

```sh
cd /tmp/s; cat > hot.py <<'E'
"""hot.py <frame> <maxf> <tmax> <k> <cap> <seed> [target]: only states whose chain is alive (screen height mod 256 within -16..15)"""
import pickle; from explore import *; from st import snap
fr,maxf,tm,k,cap,seed=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); s=snap('/w/lab/new/any.bk2',[fr]); X=Explorer(cap,12,4); A=[mask(a) for a in ('R','L','.','LR','LB','B','D','l','r')]
F.f_load(s[fr]); c0=int(fram[0x84]); out=X.run(s[fr],A,maxf=maxf,k=k,tmax=tm,seed=seed,prune=lambda f:(f[:,11]<c0)|((((f[:,15]+16)&255)>=32)&(f[:,1]<96*16)&(f[:,28]!=2)))
rows={}; [rows.setdefault(q&0xfff,{}).__setitem__(q>>12,X.first[q]) for q in X.coarse]
for r in sorted(rows):
    if r<4000: print(r,' '.join(f'{c}:{t}' for c,t in sorted(rows[r].items())))
print(sorted({o[1] for o in out}),[(len(o[2]),o[1]) for o in out[:3]]); pickle.dump(out,open(f'out/hot_{fr}_{seed}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
(timeout 110 venv/bin/python hot.py 5564 160 50 1 8000 0 > out/h0.log 2>&1 & timeout 110 venv/bin/python hot.py 5564 160 50 2 8000 1 > out/h1.log 2>&1 & wait); cut -c1-170 out/h0.log; cut -c1-170 out/h1.log|tail -40
```

<details><summary>Result</summary>

```text
  out of time at 65
  643 places in 65 frames, 50s, 49520 fps
0 11:62 13:47 14:39 15:33 16:31 17:60 18:64
1 15:32 16:30 17:40 18:63 20:65
2 14:42 15:29 16:29 17:39 18:47 19:65 20:65
3 13:45 14:35 15:8 16:27 17:36 18:45 19:55 20:63
4 13:40 14:32 15:3 16:1 17:36 18:44 19:52 20:57
5 14:30 15:25 16:25 17:39 18:48 19:55 20:61 21:64
6 16:24 17:54 18:58 19:60
7 16:23 17:53 18:57 19:59
8 16:22 17:52 18:56 19:58
9 16:21 17:51 18:55 19:57
10 16:20 17:50 18:54 19:56
11 16:19 17:49 18:53 19:55
12 16:18 17:48 18:52 19:54
13 16:17 17:47 18:51 19:53
14 16:16 17:46 18:50 19:52 20:52
15 16:15 17:45 18:49 19:51 20:51
16 16:14 17:44 18:48 19:50 20:50
17 16:13 17:43 18:47 19:49
18 16:12 17:42 18:46 19:48
19 14:28 15:12 16:11 17:41 18:45 19:47 20:59 21:62
20 14:20 15:10 16:10 17:40 18:49 19:56 20:57 21:59
21 13:50 14:47 15:47 16:65
22 13:51 14:51 15:51 16:64 17:65
23 12:57 13:55 14:55 15:55 16:63 17:64
24 11:62 12:59 13:59 14:59 15:59 16:62 17:63 18:65
25 11:63 12:63 13:63 14:63 15:63 16:61 17:62 18:64 19:65
26 16:60 17:61 18:63 19:64
27 16:59 17:60 18:62 19:63
28 16:58 17:59 18:61 19:62
29 16:57 17:58 18:60 19:61
30 16:56 17:57 18:59 19:60
31 16:55 17:56 18:58 19:59
32 16:54 17:55 18:57 19:58
33 16:53 17:54 18:56 19:57
34 16:52 17:53 18:55 19:56
35 15:52 16:51 17:52 18:54 19:55 20:55
36 14:23 15:15 16:50 17:51 18:53 19:54 20:42 21:47
37 14:54 15:50 16:49 17:50 18:52 19:53 20:53 21:52 22:55
… 90 more lines
```

</details>

**18:26 Runs Bash**

```sh
cd /tmp/s; cat > hotw.py <<'E'
import pickle; from explore import *; from st import snap
fr,maxf,tm,k,cap,seed=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); s=snap('/w/lab/new/any.bk2',[fr]); X=Explorer(cap,12,4); A=[mask(a) for a in ('R','L','.','LR','LB','B','D','l','r')]
F.f_load(s[fr]); c0=int(fram[0x84]); hot=lambda f:((f[:,15]+16)&255)<32
out=X.run(s[fr],A,maxf=maxf,k=k,tmax=tm,seed=seed,prune=lambda f:(f[:,11]<c0)|(~hot(f)&(f[:,28]!=2)),watch=lambda f:hot(f)&(f[:,1]>58*16)&(f[:,1]<68*16)&(f[:,0]<232)&(f[:,28]!=2))
seen=set()
for T,q,f in X.marks:
    k=(int(f[1])>>3,int(f[0])>>3)
    if k in seen: continue
    seen.add(k); print(T,f[[0,1,2,3,4,15,24]].tolist(),end=' | ')
print(); pickle.dump(X.marks,open(f'out/hotw_{fr}_{seed}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python hotw.py 5564 60 45 1 8000 0 | tail -3 | cut -c1-3000
```

<details><summary>Result</summary>

```text
Command did not complete within its 120s timeout and was moved to the background (ID: b8g285tak). Output is being written to: /tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/b8g285tak.output. You will be notified when it completes. If it is still running after 30m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy wh…
Session cwd remains /w/project; directory changes made by the backgrounded command do not apply to subsequent commands.
```

</details>

**18:28 Opus**

I'm mapping where the chain can stay alive on the way down the Mine Shaft. There is a ledge at row 66–67 that drops straight into the lower shaft.

**18:28 Runs Bash**

```sh
cd /tmp/s; date; ps -eo pid,ppid,etimes,pcpu,args | grep "venv/bin/python" | grep -v grep | cut -c1-120; cat /tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/b8g285tak.output | cut -c1-2500; uptime
```

<details><summary>Result</summary>

```text
Sat Dec 26 11:28:25 MST 2026
  18513       1     463  6.0 venv/bin/python chain.py /w/lab/new/any.bk2 5483 c5 all c6 100 60 1 6000 0
  18514       1     463  5.8 venv/bin/python chain.py /w/lab/new/any.bk2 5483 c5 all c6 100 60 1 6000 0
  18515       1     463  5.8 venv/bin/python chain.py /w/lab/new/any.bk2 5483 c5 all c6 100 60 1 6000 0
  18516       1     463  5.9 venv/bin/python chain.py /w/lab/new/any.bk2 5483 c5 all c6 100 60 1 6000 0
  18517       1     463  7.5 venv/bin/python chain.py /w/lab/new/any.bk2 5483 c5 all c6 120 60 2 6000 1
  18518       1     463  7.7 venv/bin/python chain.py /w/lab/new/any.bk2 5483 c5 all c6 120 60 2 6000 1
  18519       1     463  7.7 venv/bin/python chain.py /w/lab/new/any.bk2 5483 c5 all c6 120 60 2 6000 1
  18520       1     463  7.6 venv/bin/python chain.py /w/lab/new/any.bk2 5483 c5 all c6 120 60 2 6000 1
  18805       1     217 11.2 venv/bin/python hot.py 5564 160 50 1 8000 0
  18806       1     217 11.0 venv/bin/python hot.py 5564 160 50 1 8000 0
  18807       1     217 11.1 venv/bin/python hot.py 5564 160 50 1 8000 0
  18808       1     217 11.4 venv/bin/python hot.py 5564 160 50 1 8000 0
  18809       1     217 14.4 venv/bin/python hot.py 5564 160 50 2 8000 1
  18810       1     217 14.8 venv/bin/python hot.py 5564 160 50 2 8000 1
  18811       1     217 14.4 venv/bin/python hot.py 5564 160 50 2 8000 1
  18812       1     217 14.3 venv/bin/python hot.py 5564 160 50 2 8000 1
  18824       2     123  0.0 /bin/bash -c source /home/user/.claude/shell-snapshots/snapshot-bash-adcfcvphufqw.sh 2>/d
  18850       1     123 16.7 venv/bin/python hotw.py 5564 60 45 1 8000 0
  18851       1     123 16.9 venv/bin/python hotw.py 5564 60 45 1 8000 0
  18852       1     123 15.7 venv/bin/python hotw.py 5564 60 45 1 8000 0
  18853       1     123 16.9 venv/bin/python hotw.py 5564 60 45 1 8000 0
 11:28:25 up 5 days, 16:48,  0 users,  load average: 76.01, 77.75, 91.46
Shell cwd was reset to /w/project
```

</details>

**18:28 Runs Bash**

```sh
cd /tmp/s; pkill -f "chain.py|hot.py|hotw.py"; sleep 1; ps -eo pid,args | grep "venv/bin/python" | grep -v grep | wc -l; cat /tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/b8g285tak.output | tail -3 | cut -c1-2500; sed -n 12,45p sbeam.py
```

<details><summary>Result</summary>

```text
0
[exited with code 144]
  592 places in 60 frames, 34s, 60969 fps

class Beam:
    def __init__(self, width=1000, nact=16, procs=6, extra=(0, 0, 0, 0)):
        self.width, self.nact, self.procs = width, nact, procs; cap = width * nact
        self.pm = mmap.mmap(-1, width * STRIDE); self.cm = mmap.mmap(-1, width * STRIDE); self.fm = mmap.mmap(-1, cap * NF * 4); self.full = mmap.mmap(-1, SZ)
        self.P, self.C, self.FA, self.B = map(_addr, (self.pm, self.cm, self.fm, self.full)); self.feat = np.frombuffer(self.fm, np.int32).reshape(cap, NF)
        self.ex = (ctypes.c_int * 4)(*extra); F.c_extra(self.ex); self.pipes = []; self.ps = []; ctx = mp.get_context('fork')
        for w in range(procs):
            a, b = ctx.Pipe(); p = ctx.Process(target=self._work, args=(b,), daemon=True); p.start(); self.pipes.append(a); self.ps.append(p)
        self.frames = 0
    def _work(self, pipe):
        vp = ctypes.c_void_p; st = ctypes.c_uint64(STRIDE)
        while True:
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
        ctypes.memmove(self.B, full, SZ)
        for p in self.pipes: p.send(('b',))
        for p in self.pipes: p.recv()
        F.f_load(full)
    def expand(self, n, acts, k):
        ch = max(1, n // (self.procs * 4)); q = [list(range(w, n, self.procs)) for w in range(self.procs)]
        for w in range(self.procs): self.pipes[w].send(('e', q[w], list(acts), k, self.P))
        for p in self.pipes: p.recv()
        self.frames += n * len(acts) * k; return self.feat[:n * len(acts)]
    def commit(self, lst, k):
        a = np.array(lst, np.int32).reshape(-1, 3); used = []
Shell cwd was reset to /w/project
```

</details>

### 18:28 To Opus

```text
<task-notification>
<task-id>b8g285tak</task-id>
<tool-use-id>toolu_01S9WQT8rUFYnN7eNgxS28At</tool-use-id>
<output-file>/tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/b8g285tak.output</output-file>
<status>failed</status>
<summary>Background command "cd /tmp/s; cat &gt; hotw.py &lt;&lt;'E'
import pickle; from explore import *; from st import snap
fr,maxf,tm,k,cap,seed=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); s=snap('/w/lab/new/any.bk2',[fr]); X=Explorer(cap,12,4); A=[mask(a) for a in ('R','L','.','LR','LB','B','D','l','r')]
F.f_load(s[fr]); c0=int(fram[0x84]); hot=lambda f:((f[:,15]+16)&amp;255)&lt;32
out=X.run(s[fr],A,maxf=maxf,k=k,tmax=tm,seed=seed,prune=lambda f:(f[:,11]&lt;c0)|(~hot(f)&amp;(f[:,28]!=2)),watch=lambda f:hot(f)&amp;(f[:,1]&gt;58*16)&amp;(f[:,1]&lt;68*16)&amp;(f[:,0]&lt;232)&amp;(f[:,28]!=2))
seen=set()
for T,q,f in X.marks:
    k=(int(f[1])&gt;&gt;3,int(f[0])&gt;&gt;3)
    if k in seen: continue
    seen.add(k); print(T,f[[0,1,2,3,4,15,24]].tolist(),end=' | ')
print(); pickle.dump(X.marks,open(f'out/hotw_{fr}_{seed}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
timeout 100 venv/bin/python hotw.py 5564 60 45 1 8000 0 | tail -3 | cut -c1-3000" failed with exit code 144</summary>
</task-notification>
```

**18:28 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/sbeam.py').read()
s=s.replace("        vp = ctypes.c_void_p; st = ctypes.c_uint64(STRIDE)\n","        ctypes.CDLL(None).prctl(1, 9); vp = ctypes.c_void_p; st = ctypes.c_uint64(STRIDE)\n",1); open('/tmp/s/sbeam.py','w').write(s)
s=open('/tmp/s/explore.py').read()
s=s.replace("            seen.update(key.tolist())\n","            seen.update(key.tolist()); hh=(((g[:,15]+16)&255)<32)&(g[:,28]!=2)\n            for j in np.nonzero(hh)[0]:\n                q=int(cc[j]); \n                if q not in self.hotf: self.hotf[q]=(T,path(int(idx[j])),g[j].copy())\n",1).replace("self.marks = []; first = {}","self.marks = []; self.hotf={}; first = {}"); open('/tmp/s/exp…
s=open('/tmp/s/hot.py').read()
i=s.index("rows={}"); s=s[:i]+"""rows={}; [rows.setdefault(q&0xfff,{}).__setitem__(q>>12,X.hotf[q][0]) for q in X.hotf]
for r in sorted(rows):
    if r<4000: print(r,' '.join(f'{c}:{t}' for c,t in sorted(rows[r].items())))
print(sorted({o[1] for o in out}),[(len(o[2]),o[1]) for o in out[:3]]); pickle.dump((out,X.hotf),open(f'out/hot_{fr}_{seed}.pkl','wb')); sys.stdout.flush(); os._exit(0)
"""; open('/tmp/s/hot.py','w').write(s)
E
(timeout 80 venv/bin/python hot.py 5564 160 45 1 8000 0 > out/h0.log 2>&1 & timeout 80 venv/bin/python hot.py 5564 160 45 2 8000 1 > out/h1.log 2>&1 & wait); cut -c1-170 out/h0.log; cut -c1-170 out/h1.log; ps -eo args | grep -c "venv/bin/pytho[n]"
```

<details><summary>Result</summary>

```text
  out of time at 59
  584 places in 59 frames, 46s, 44319 fps
2 14:42
3 13:45 14:35 15:8
4 13:40 14:32 15:3 20:57
5 14:30 15:25
19 14:28 15:12 20:59
20 14:20 15:10 20:57 21:59
21 13:50 14:47 15:47
22 13:51 14:51 15:51
23 12:57 13:55 14:55 15:55
24 12:59 13:59 14:59 15:59
35 15:52 20:55
36 14:23 15:15 20:42 21:47
37 14:54 15:50 20:53 21:52 22:55
38 22:57
51 14:44 15:36 20:39 21:44 22:48
52 14:24 15:16 20:38 21:40 22:47
53 13:49 14:38 15:34 20:37 21:39 22:47
54 13:48 14:45 15:40
55 13:50
67 20:41
68 14:25 20:39 21:42 22:49 23:59
69 13:36 14:25 20:47 21:47 22:55 23:55 24:55 25:57 26:58
70 14:45 15:44 20:48 21:49 23:54 24:53 25:55 26:56
[] []
  out of time at 66
  602 places in 66 frames, 46s, 57578 fps
2 14:40
3 13:42 14:32 15:26 20:56
4 13:46 14:32 15:4 20:54
5 14:28 15:14 20:60 21:66
19 20:60 21:62
20 14:32 15:8 20:58 21:60 22:64
21 15:64
35 15:54
36 14:18 15:14 20:54 21:58 22:66
37 13:60 14:52 15:48 20:52 21:54 22:64
38 13:62 14:62 15:64
51 14:44 15:38 20:42 21:44
… 12 more lines
```

</details>

**18:29 Runs Bash**

```sh
cd /tmp/s; sed -i 's/&(f\[:,28\]!=2)),*$/&/; s/prune=lambda f:(f\[:,11\]<c0)|((((f\[:,15\]+16)&255)>=32)&(f\[:,1\]<96\*16)&(f\[:,28\]!=2))/prune=lambda f:(f[:,11]<c0)|((((f[:,15]+16)\&255)>=32)\&(f[:,1]<96*16))/' hot.py; grep -n "prune=" hot.py | cut -c1-250
(timeout 90 venv/bin/python hot.py 5564 160 60 1 8000 0 > out/h0.log 2>&1 & timeout 90 venv/bin/python hot.py 5564 160 60 2 8000 1 > out/h1.log 2>&1 & wait); cut -c1-170 out/h0.log | tail -40; echo; cut -c1-170 out/h1.log | tail -60
```

<details><summary>Result</summary>

```text
4:F.f_load(s[fr]); c0=int(fram[0x84]); out=X.run(s[fr],A,maxf=maxf,k=k,tmax=tm,seed=seed,prune=lambda f:(f[:,11]<c0)|((((f[:,15]+16)&255)>=32)&(f[:,1]<96*16)))
20 14:20 15:10
21 13:50 14:47 15:47
22 13:51 14:51 15:51
23 12:57 13:55 14:55 15:55
24 11:62 12:59 13:59 14:59 15:59
25 8:81 9:73 10:69 11:63 12:63 13:63 14:63 15:63
26 9:82 10:67 11:67 12:67 13:67 14:67 15:67
27 11:73 12:71 13:71 14:71 15:71
28 10:97 11:75 12:75 13:75 14:75 15:75
29 8:100 9:93 10:79 11:79 12:79 13:78 14:78 15:89
30 5:109 6:102 7:96 8:91 9:85 10:83 11:83 12:82 13:82 14:95 15:93
31 4:111 5:106 6:102 7:98 8:92 9:87 10:87 14:99 15:99
32 4:110 5:108 6:109 14:103 15:103
33 13:108 14:107 15:107
34 13:111 14:111 15:111
36 14:23 15:15
43 12:83
46 9:97 10:95
52 14:24 15:16
59 12:84
62 9:98 10:96
68 14:25
69 13:36 14:25
78 8:100 9:99
79 9:100
95 8:100 9:100
111 8:101 9:102
127 8:102 9:103
143 8:103 9:104
159 7:105 8:104 9:105
175 7:105 8:105 9:106
192 7:106 8:106 9:107
208 7:107 8:107 9:108
224 7:108 8:108
240 6:112 7:109 8:109 9:110
241 6:110 7:110 8:110 9:111
257 8:110 9:110
273 8:111 9:111
289 8:112 9:112
… 12 more lines
```

</details>

**18:30 Runs Bash**

```sh
cd /tmp/s; cat > hot2.py <<'E'
import pickle; from explore import *; from st import snap
fr,maxf,tm,k,cap,seed=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); s=snap('/w/lab/new/any.bk2',[fr]); X=Explorer(cap,12,4); A=[mask(a) for a in ('R','L','.','LR','LB','B','D','l','r')]
F.f_load(s[fr]); c0=int(fram[0x84]); hot=lambda f:((f[:,15]+16)&255)<32
def prune(f): y,x=f[:,1],f[:,0]; return (f[:,11]<c0)|(~hot(f)&(f[:,28]!=2)&(y<96*16))|((f[:,28]==2)&(y>80*16)&(y<94*16))|(x>275)|(y>130*16)
pf=lambda g:-np.where((g[:,1]>63*16)&(g[:,1]<73*16),20,0)-np.where(g[:,1]>84*16,40,0)-np.where((g[:,1]>66*16)&(((g[:,15]+16)&255)<32),(260-g[:,0])*0.2,0)
out=X.run(s[fr],A,maxf=maxf,k=k,tmax=tm,seed=seed,prune=prune,prefer=pf,goals=8,target=(0xc6,1))
rows={}; [rows.setdefault(q&0xfff,{}).__setitem__(q>>12,X.hotf[q][0]) for q in X.hotf]
for r in sorted(rows):
    if 60<r<4000: print(r,' '.join(f'{c}:{t}' for c,t in sorted(rows[r].items())))
print(sorted({o[1] for o in out}),[(len(o[2]),o[1]) for o in out[:3]]); pickle.dump((out,X.hotf),open(f'out/hot2_{fr}_{seed}.pkl','wb')); X.bm.close(); sys.stdout.flush(); os._exit(0)
E
(timeout 100 venv/bin/python hot2.py 5564 160 65 1 8000 0 > out/h0.log 2>&1 & timeout 100 venv/bin/python hot2.py 5564 160 65 2 8000 1 > out/h1.log 2>&1 & wait); cut -c1-170 out/h0.log | tail -40; echo; cut -c1-170 out/h1.log | tail -40
```

<details><summary>Result</summary>

```text
  out of time at 73
  274 places in 73 frames, 65s, 45390 fps
68 14:25
69 13:36 14:25
[] []

  out of time at 76
  259 places in 76 frames, 67s, 50559 fps
68 14:20
[] []
Shell cwd was reset to /w/project
```

</details>

**18:32 Runs Bash**

```sh
cd /tmp/s; sed "s/&(f\[:,1\]<96\*16)))/\&(f[:,1]<96*16)\&(f[:,28]!=2)))/" hot.py > hot1.py; diff hot.py hot1.py | cut -c1-60 | head -3
timeout 100 venv/bin/python hot1.py 5564 160 50 2 8000 1 | tail -5; cat > pth.py <<'E'
import pickle,sys; from sbeam import *; from st import snap
fr=int(sys.argv[1]); d=pickle.load(open(sys.argv[2],'rb'))[1]; r,c=int(sys.argv[3]),int(sys.argv[4]); T,q,f=d[c<<12|r]; s=snap('/w/lab/new/any.bk2',[fr])[fr]; F.f_load(s); F.f_dead()
for i,a in enumerate(q):
    F.f_frame(a); f=feat(); print(i+1,name(a),f'x{f[0]} y{f[1]}({f[1]/16:.1f}) sy{f[15]}({f[15]&255}) cam{int(f[24])>>4}.{int(f[24])&15} v{f[2]},{f[3]} st{f[4]} c{f[28]}')
sys.stdout.flush(); os._exit(0)
E
timeout 20 venv/bin/python pth.py 5564 out/hot_5564_1.pkl 71 12
```

<details><summary>Result</summary>

```text
4c4
< F.f_load(s[fr]); c0=int(fram[0x84]); out=X.run(s[fr],A,max
---
69 12:72 13:46 14:38 20:40 21:42 22:54
70 12:58 13:54 14:54 20:60 21:56 22:58
71 12:60 13:60 14:60 20:62 21:62 22:62 23:62
72 20:66 21:66 22:66 23:66
[] []
1 LR x256 y64(4.0) sy-1(255) cam4.1 v-1,0 st2 c2
2 LR x256 y64(4.0) sy-1(255) cam4.1 v0,0 st0 c2
3 LR x255 y64(4.0) sy-1(255) cam4.1 v-1,0 st2 c0
4 LR x254 y64(4.0) sy-1(255) cam4.1 v-1,0 st2 c0
5 R x253 y64(4.0) sy-1(255) cam4.1 v-1,0 st2 c0
6 R x253 y64(4.0) sy-1(255) cam4.1 v0,0 st2 c0
7 . x252 y65(4.1) sy0(0) cam4.1 v-1,1 st2 c0
8 . x252 y320(20.0) sy255(255) cam4.1 v0,0 st0 c0
9 LR x247 y320(20.0) sy255(255) cam4.1 v-1,0 st2 c0
[8 lines of game data left out]
18 B x238 y1312(82.0) sy1241(217) cam4.7 v0,0 st1 c2
19 B x238 y1312(82.0) sy1241(217) cam4.7 v0,0 st2 c2
[20 lines of game data left out]
40 R x240 y1104(69.0) sy1033(9) cam4.7 v0,0 st3 c2
41 L x228 y1104(69.0) sy1033(9) cam4.7 v0,0 st3 c0
42 L x227 y1104(69.0) sy1033(9) cam4.7 v-1,0 st0 c0
43 . x226 y1104(69.0) sy1033(9) cam4.7 v-1,0 st2 c0
44 . x225 y1104(69.0) sy1033(9) cam4.7 v-1,0 st2 c0
45 L x224 y1104(69.0) sy1033(9) cam4.7 v-1,0 st2 c0
46 L x223 y1104(69.0) sy1033(9) cam4.7 v-1,0 st2 c0
47 . x222 y1105(69.1) sy1033(9) cam4.8 v-1,1 st2 c0
48 . x221 y1106(69.1) sy1033(9) cam4.9 v-1,1 st2 c0
49 LR x220 y1108(69.2) sy1033(9) cam4.11 v-1,2 st2 c0
50 LR x219 y1110(69.4) sy1033(9) cam4.13 v-1,2 st2 c0
51 L x218 y1112(69.5) sy1033(9) cam4.15 v-1,2 st2 c0
52 L x217 y1114(69.6) sy1033(9) cam5.1 v-1,2 st2 c0
53 LR x216 y1117(69.8) sy1033(9) cam5.4 v-1,3 st2 c0
54 LR x214 y1120(70.0) sy1033(9) cam5.7 v-2,3 st2 c0
55 L x212 y1123(70.2) sy1033(9) cam5.10 v-2,3 st2 c0
56 L x210 y1126(70.4) sy1033(9) cam5.13 v-2,3 st2 c0
57 LR x208 y1129(70.6) sy1033(9) cam6.0 v-2,3 st2 c0
58 LR x206 y1133(70.8) sy1033(9) cam6.4 v-2,4 st2 c0
… 3 more lines
```

</details>

**18:33 Opus**

The shaft chain only has to be stretched by three rows to line up with the exit, so I'm checking how he can stand on the row-57 floor with it still alive.

**18:33 Runs Bash**

```sh
cd /tmp/s; for rc in "55 13" "53 10"; do timeout 20 venv/bin/python pth.py 5564 out/hot_5564_1.pkl $rc | awk 'NR>12'; echo; done
```

<details><summary>Result</summary>

```text
13 . x246 y577(36.1) sy511(255) cam4.2 v-1,1 st2 c0
14 . x245 y834(52.1) sy767(255) cam4.3 v-1,1 st2 c0
15 . x244 y1092(68.2) sy1023(255) cam4.5 v-1,2 st2 c2
16 . x244 y1072(67.0) sy1003(235) cam4.5 v0,0 st0 c2
17 R x244 y1056(66.0) sy987(219) cam4.5 v0,0 st0 c2
18 R x244 y1040(65.0) sy971(203) cam4.5 v0,0 st0 c2
19 R x244 y1024(64.0) sy955(187) cam4.5 v0,0 st0 c2
[20 lines of game data left out]
40 L x233 y858(53.6) sy779(11) cam4.15 v-2,2 st2 c0
41 LR x231 y861(53.8) sy779(11) cam5.2 v-2,3 st2 c0
42 LR x229 y864(54.0) sy779(11) cam5.5 v-2,3 st2 c0
43 . x227 y867(54.2) sy779(11) cam5.8 v-2,3 st2 c0
44 . x225 y870(54.4) sy779(11) cam5.11 v-2,3 st2 c0
45 . x223 y873(54.6) sy779(11) cam5.14 v-2,3 st2 c0
46 . x222 y877(54.8) sy779(11) cam6.2 v-1,4 st2 c0
47 D x220 y880(55.0) sy782(14) cam6.2 v-2,0 st0 c0
48 D x218 y880(55.0) sy782(14) cam6.2 v-2,0 st3 c0

13 . x246 y577(36.1) sy511(255) cam4.2 v-1,1 st2 c0
14 . x245 y834(52.1) sy767(255) cam4.3 v-1,1 st2 c0
15 . x244 y1092(68.2) sy1023(255) cam4.5 v-1,2 st2 c2
16 . x244 y1072(67.0) sy1003(235) cam4.5 v0,0 st0 c2
17 R x244 y1056(66.0) sy987(219) cam4.5 v0,0 st0 c2
18 R x244 y1040(65.0) sy971(203) cam4.5 v0,0 st0 c2
19 R x244 y1024(64.0) sy955(187) cam4.5 v0,0 st0 c2
[20 lines of game data left out]
40 L x233 y858(53.6) sy779(11) cam4.15 v-2,2 st2 c0
41 LR x231 y861(53.8) sy779(11) cam5.2 v-2,3 st2 c0
42 LR x229 y864(54.0) sy779(11) cam5.5 v-2,3 st2 c0
43 LR x227 y867(54.2) sy779(11) cam5.8 v-2,3 st2 c0
44 LR x225 y870(54.4) sy779(11) cam5.11 v-2,3 st2 c0
45 L x223 y873(54.6) sy779(11) cam5.14 v-2,3 st2 c0
46 L x221 y877(54.8) sy779(11) cam6.2 v-2,4 st2 c0
47 L x219 y880(55.0) sy782(14) cam6.2 v-2,0 st0 c0
48 L x217 y880(55.0) sy782(14) cam6.2 v-2,0 st0 c0
49 LB x215 y880(55.0) sy782(14) cam6.2 v-2,0 st1 c0
50 LB x212 y876(54.8) sy778(10) cam6.2 v-3,-4 st1 c0
51 B x209 y872(54.5) sy774(6) cam6.2 v-3,-4 st1 c0
52 B x206 y868(54.2) sy770(2) cam6.2 v-3,-4 st1 c0
53 L x203 y865(54.1) sy767(255) cam6.2 v-3,-3 st2 c0
… 12 more lines
```

</details>

**18:34 Runs Bash**

```sh
cd /tmp/s; cat > shaft.py <<'E'
"""shaft.py <seed> <W> [frame]: c.5 from their clip: rock -> floor row 73 -> hop with the right height -> chain through the lower shaft -> door"""
from legs import *
seed,W=int(sys.argv[1]),int(sys.argv[2]); fr=int(sys.argv[3]) if len(sys.argv)>3 else 5564
s=snap('/w/lab/new/any.bk2',[fr])[fr]; F.f_load(s); cap=int(fram[0x84]); bm=Beam(W,12,4)
low=lambda f:f[:,15]&255
fine=lambda f:((f[:,1]+256)&4095)*(1<<20)+((f[:,0]>>2)&127)*(1<<13)+(f[:,2]+8)*256+(low(f)>>1); fine.cap=2
L=[dict(score=lambda f:np.where(f[:,1]>1000,np.abs(f[:,1]-1136)/16,40)+(f[:,28]==2)*2+np.maximum(0,f[:,0]-230)*0.1,goal=lambda f:(f[:,1]>=1060)&(f[:,1]<=1136)&(f[:,28]!=2)&(f[:,4]==0),max=60,linger=6,keep=400,carry=400,bucket=fine,acts=('L','R','.','LR','D','B','l'),prune=lambda f:f[:,11]<cap),
   dict(score=lambda f:np.where(f[:,1]>96*16,-20,0)+np.abs(f[:,0]-146)*0.25+lost(f)*0.5,goal=lambda f:(f[:,1]>97*16)&(f[:,28]!=2),max=70,linger=6,keep=400,carry=300,bucket=fine,acts=('L','LB','.','R','LR','B','RB'),prune=lambda f:(f[:,11]<cap)|((f[:,28]==2)&(f[:,1]>1200))),
   dict(score=lambda f:np.abs(f[:,0]-212)*0.25+np.abs(f[:,1]-1904)*0.25+lost(f),to=0xc6,max=90,linger=3,acts=('R','RB','.','U','RU','LR','B'))]
r=legs(bm,s,L,seed,W)
if r: save(f'shaft_{fr}_{seed}',r); print(fr+len(r[0][0]),r[0][1][:12].tolist()); print(' '.join(name(a) for a in r[0][0]))
bm.close(); sys.stdout.flush(); os._exit(0)
E
sed -n 1,30p ref.py | grep -n "def lost" ; timeout 110 venv/bin/python shaft.py 0 1500
```

<details><summary>Result</summary>

```text
13:def lost(f):
  leg 0: 68 ways, first after 39 at [236, 1136, -1, 0, 0, 0] 6s
  leg 1: 139 ways, first after 72 at [146, 1608, -3, 1, 2, 250] 7s
  leg 2: nothing [213, 1952, 2, 0, 2, 252] 26s
Shell cwd was reset to /w/project
```

</details>

**18:35 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import numpy as np
lo=np.load('/tmp/s/out/any.lo.npy',mmap_mode='r')
for a,b in ((5788,5797),(5906,5910)):
    for i in range(a,b): print(i,hex(lo[i][0x8a]),hex(lo[i][0x8b]),lo[i][0x89],lo[i][0x5e],'x',lo[i][0x6e]+lo[i][0x9b],'st',lo[i][0x74],'v',lo[i][0x7f])
E
cat > look.py <<'E'
import pickle; from legs import *
s=snap('/w/lab/new/any.bk2',[5564])[5564]
E
sed -n 60,110p sbeam.py
```

<details><summary>Result</summary>

```text
5788 0xc 0x5 0 0 x 201 st 2 v 2
5789 0xc 0x5 0 0 x 203 st 2 v 2
5790 0xc 0x5 0 0 x 205 st 2 v 2
5791 0xc 0x5 0 0 x 207 st 2 v 2
5792 0xc 0x5 0 0 x 208 st 2 v 1
5793 0xc 0x5 0 0 x 209 st 0 v 1
5794 0xc 0x6 1 0 x 210 st 0 v 1
5795 0xc 0x6 1 0 x 210 st 0 v 1
5796 0xc 0x6 1 0 x 210 st 0 v 1
5906 0xc 0x6 1 0 x 72 st 0 v 1
5907 0xc 0x6 0 0 x 72 st 0 v 1
5908 0xc 0x6 0 0 x 73 st 1 v 1
5909 0xc 0x6 0 0 x 74 st 1 v 1
        for step in range(maxsteps):
            if tmax and time.time() - t0 > tmax: break
            if (seen_every and step % seen_every == 0) or step == 0: F.c_seen_clear()
            f = self.expand(n, acts, k); self.t = (step + 1) * k + len(hist[0])
            if check and not check(step, f): break
            g = goal(f) & (f[:, 27] == 0)
            if g.any():
                idx = np.nonzero(g)[0]; sc = score(f)[idx]
                for j in np.argsort(-sc, kind='stable'):
                    c = int(idx[j]); key = (int(f[c, 16]), int(f[c, 17]))
                    if key in ks: continue
                    ks.add(key); found.append((path(c), f[c].copy()))
                    if not collect or len(found) >= collect: break
                if not collect or len(found) >= collect: return found
                if left is None: left = linger
            if left is not None:
                left -= 1
                if left <= 0: return found
            s = score(f).astype(np.float64); s[g] = -1e18; s[f[:, 27] != 0] = -1e18
            if prune is not None: s[prune(f)] = -1e18
            order = np.argsort(-s, kind='stable').astype(np.int64); kk = f[:, 16].astype(np.uint32).astype(np.uint64) << np.uint64(32) | f[:, 17].astype(np.uint32).astype(np.uint64); bb = np.ascontiguousarray(bucket(f)).astype(np.int64) if bucket else None
            kp = np.zeros(width, np.int32); vp = ctypes.c_void_p; m = F.c_select(order.ctypes.data_as(vp), s.ctypes.data_as(vp), kk.ctypes.data_as(vp), bb.ctypes.data_as(vp) if bb is not None else None, len(order), width, bucket.cap if bucket else 0, kp.ctypes.data_as(vp)); keep = kp[:m].tolist()
            if not keep:
                if verbose: print('beam died at step', step)
                break
            self.last = (f[keep[0]].copy(), path(keep[0])); fk = f[keep].copy(); self.front = fk
            ka = kp[:m].copy(); self.commit(np.stack([np.arange(m), ka // na, np.array(acts)[ka % na]], 1), k); back.append((ka // na, ka % na)); n = len(keep)
… 3 more lines
```

</details>

**18:35 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/shaft.py').read()
s=s.replace("r=legs(bm,s,L,seed,W)\n","r=legs(bm,s,L[:2],seed,W); pickle.dump(r,open(f'out/shaft1_{seed}.pkl','wb'))\nfrom collections import Counter; print(Counter((int(f[1])>>2,int(f[0])>>2,int(f[2]),int(f[3]),int(f[15])&255) for q,f in r).most_common(12))\nstarts=[]\nfor q,f in r[:300]: F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q]; starts.append((csave(),tuple(q)))\nbm.close(); from explo…
open('/tmp/s/shaft.py','w').write(s)
E
timeout 115 venv/bin/python shaft.py 0 1500
```

<details><summary>Result</summary>

```text
  leg 0: 68 ways, first after 39 at [236, 1136, -1, 0, 0, 0] 6s
  leg 1: 139 ways, first after 72 at [146, 1608, -3, 1, 2, 250] 8s
[((402, 35, -3, 1, 255), 16), ((402, 36, -2, 1, 255), 15), ((402, 36, -3, 1, 255), 14), ((402, 32, -3, 1, 255), 12), ((402, 33, -3, 1, 255), 11), ((402, 37, -3, 1, 255), 9), ((402, 37, -2, 1, 255), 8), ((402, 38, -3, 1, 255), 8), ((402, 40, 2, 1, 255), 8), ((402, 37, -1, 1, 255), 7), ((402, 34, -3, 1, 255), 7), ((402, 35, -1, 1, 255), 5)]
  nothing new at 2
  4 places in 2 frames, 0s, 14399 fps
Counter()
Shell cwd was reset to /w/project
```

</details>

**18:35 Runs Bash**

```sh
cd /tmp/s; timeout 20 venv/bin/python g3.py 5483 112 150 0 19; sed -i 's/f\[:,1\]>128\*16/f[:,1]>150*16/' shaft.py; timeout 115 venv/bin/python shaft.py 0 1500 | tail -7
```

<details><summary>Result</summary>

```text
room c.5 w 19 exits ['c6', 'c3', '00', '00', '00', '00', '00', '00']
 112 #####........//####
 113 ####.....#.......##
 114 ####//...........##
 115 ###.../..........##
 116 ###....//........##
 117 ###....../.......##
 118 ###.......//.....##
 119 ##...............##
 120 ##............0..##
 121 ##......../########
 122 ##......//#....####
 123 ##....#####....####
 124 ##....#####....####
 125 ##....#####....####
 126 ##....####......###
 127 ##.....##........##
 128 ##...............##
 129 ##...............##
 130 ###..............##
 131 #####...###......##
 132 #####..######....##
 133 #####..#######..###
 134 ##......######..###
 135 ##......#####...###
 136 ##......####.....##
 137 ###......##......##
 138 #####....##......##
 139 ######...###.....##
 140 ######..####.....##
 141 ######..####.....##
 142 #####....##......##
 143 #####...........###
 144 ####............###
 145 ###............####
 146 ###...........#####
 147 ####........#######
 148 ###################
 149 ###################
  leg 0: 68 ways, first after 39 at [236, 1136, -1, 0, 0, 0] 8s
… 6 more lines
```

</details>

**18:36 Runs Bash**

```sh
cd /tmp/s; cat > shaft2.py <<'E'
from legs import *; from collections import Counter
seed,W=int(sys.argv[1]),int(sys.argv[2]); fr=int(sys.argv[3]) if len(sys.argv)>3 else 5564
s=snap('/w/lab/new/any.bk2',[fr])[fr]; F.f_load(s); cap=int(fram[0x84]); bm=Beam(W,12,4)
low=lambda f:f[:,15]&255
fine=lambda f:((f[:,1]+256)&4095)*(1<<24)+((f[:,0]>>2)&127)*(1<<17)+(f[:,2]+8)*4096+low(f)*16+(f[:,24]&15); fine.cap=1
L=[dict(score=lambda f:np.where(f[:,1]>1000,np.abs(f[:,1]-1136)/16,40)+(f[:,28]==2)*2+np.maximum(0,f[:,0]-230)*0.1,goal=lambda f:(f[:,1]>=1060)&(f[:,1]<=1136)&(f[:,28]!=2)&(f[:,4]==0),max=60,linger=16,keep=900,carry=900,bucket=fine,acts=('L','R','.','LR','D','B','l'),prune=lambda f:f[:,11]<cap),
   dict(score=lambda f:np.where(f[:,1]>96*16,-20,0)+np.abs(f[:,0]-146)*0.25+lost(f)*0.5+np.where(f[:,3]>0,np.minimum(low(f)^255,20)*0.3,0),goal=lambda f:(f[:,1]>=114*16)&(f[:,1]<=1904)&(f[:,28]!=2)&(f[:,4]==0),max=75,linger=12,keep=400,carry=300,bucket=fine,acts=('L','LB','.','R','LR','B','RB'),prune=lambda f:(f[:,11]<cap)|((f[:,28]==2)&(f[:,1]>1200))|(f[:,1]>1906)),
   dict(score=lambda f:np.abs(f[:,0]-212)*0.25+np.abs(f[:,1]-1904)*0.25+lost(f),to=0xc6,max=90,linger=3,acts=('R','RB','.','U','RU','LR','B'))]
r=legs(bm,s,L[:1],seed,W); print(sorted(Counter((int(f[15])&255,int(f[24])&15) for q,f in r).items()))
st=[]
for q,f in r[:900]: F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q]; st.append((csave(),tuple(q)))
r=legs(bm,s,L[1:],seed,W,starts=st)
if r: save(f'shaft_{fr}_{seed}',r); print(fr+len(r[0][0]),r[0][1][:12].tolist()); print(' '.join(name(a) for a in r[0][0]))
bm.close(); sys.stdout.flush(); os._exit(0)
E
(timeout 115 venv/bin/python shaft2.py 0 1500 > out/s0.log 2>&1 & timeout 115 venv/bin/python shaft2.py 1 1500 5559 > out/s1.log 2>&1 & wait); cat out/s0.log out/s1.log | cut -c1-900
```

<details><summary>Result</summary>

```text
/bin/bash: line 17: 19362 Aborted                    timeout 115 venv/bin/python shaft2.py 0 1500 > out/s0.log 2>&1
/bin/bash: line 17: 19363 Aborted                    timeout 115 venv/bin/python shaft2.py 1 1500 5559 > out/s1.log 2>&1
  leg 0: nothing [148, 1060, -1, 4, 2, 238] 16s
Traceback (most recent call last):
  File "/tmp/s/shaft2.py", line 9, in <module>
    r=legs(bm,s,L[:1],seed,W); print(sorted(Counter((int(f[15])&255,int(f[24])&15) for q,f in r).items()))
                                                                                              ^
TypeError: 'NoneType' object is not iterable
  leg 0: nothing [217, 301, -1, 0, 0, 0] 11s
Traceback (most recent call last):
  File "/tmp/s/shaft2.py", line 9, in <module>
    r=legs(bm,s,L[:1],seed,W); print(sorted(Counter((int(f[15])&255,int(f[24])&15) for q,f in r).items()))
                                                                                              ^
TypeError: 'NoneType' object is not iterable
Shell cwd was reset to /w/project
```

</details>

**18:37 Opus**

The chain now carries him through the lower shaft in simulation; what's left is landing on the right row by the door. That search just failed on an integer overflow in my own code, which I'm fixing.

**18:37 Runs Bash**

```sh
cd /tmp/s; sed -i 's/^fine=lambda f:((f\[:,1\]+256)&4095)\*(1<<24)/fine=lambda f:((f[:,1].astype(np.int64)+256)\&4095)*(1<<24)/' shaft2.py; grep -n "astype" shaft2.py | cut -c1-80
(timeout 115 venv/bin/python shaft2.py 0 1500 > out/s0.log 2>&1 & timeout 115 venv/bin/python shaft2.py 1 1500 5559 > out/s1.log 2>&1 & wait); cat out/s0.log out/s1.log | cut -c1-1200
```

<details><summary>Result</summary>

```text
5:fine=lambda f:((f[:,1].astype(np.int64)+256)&4095)*(1<<24)+((f[:,0]>>2)&127)*(
  leg 0: 12 ways, first after 35 at [230, 1136, 1, 0, 0, 0] 13s
[((242, 14), 12)]
  leg 0: nothing [147, 1122, -3, 0, 2, 253] 27s
  leg 0: nothing [217, 301, -1, 0, 0, 0] 16s
Traceback (most recent call last):
  File "/tmp/s/shaft2.py", line 9, in <module>
    r=legs(bm,s,L[:1],seed,W); print(sorted(Counter((int(f[15])&255,int(f[24])&15) for q,f in r).items()))
                                                                                              ^
TypeError: 'NoneType' object is not iterable
Shell cwd was reset to /w/project
```

</details>

[Next](any-percent-02.md)
