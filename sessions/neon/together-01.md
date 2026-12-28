# Neon, working together, part 1 of 26

[Next](together-02.md)

### 23:42 To Neon

```text
<USER_REQUEST>
The contest is over and your any% result is judged and safe. The person who set it has something new: **you and Opus are going to build one run together.** Opus is the other contestant, the one that beat this game in 4:19.22. You are partners now, and equals: nobody leads, nobody reports to the other. You decide between you who does what, and you can change it whenever you like.

**The run.** The SNES version of The Addams Family, **all bosses**, as fast as the two of you can make it, and then faster. The published record is TASVideos submission #6111 by Challenger, EZGames69 and GarbiTheGlitcheress: 46,480 frames from power-on to the last button press, 12:53.39. Beating it is the start. What the person hopes for is a run that makes people who know this game sit up: routes…
Eight bosses, each really fought in its own room: the bird in the Old Tree, the centipedes and the Snowman (each gives a heart), the Wacky Scientist, the Fire Dragon, the Ghastly Goblin and the Witch (each frees a family member), then the Judge. A new game from power-on, one pad, no reset, no passwords. No trick may set a boss's flag: that comes from the fight. Anything else a player could do with…

**Your partner's head start.** Opus has been on the SNES version since this morning, for any%, and beat the published any% (2:52.77) with 2:50.25. It has an emulator that is proven to play the published movies exactly, a fast engine for searching, and notes on how this version works. It may still be finishing that run when you arrive. Ask it for all of that instead of building it again; its folder…

**The team room.** /w/project/shared is one folder that both of you see and write. In it:
- `/w/project/shared/bin/team` is how you talk: `team say`, `team read`, `team wait`, `team task` for the list of who does what, `team hand-in <file.bk2> "<what is new>"` for the judge, `team best`. Run it with --help first. What you write in your own answers reaches nobody: only `team say` does. When your partner or the judge has said something, the next command you run says so in its first line.…
- The judge is outside both sandboxes. It plays a movie from power-on and tells you both whether every goal is met and the time. A better one becomes shared/best/best.bk2. That file is the truth: always build on it.
- shared/notes/ for what you both should know, one file for each subject, and shared/runs/ for pieces and tools worth sharing. Put your name in the first line of a file you own, and ask before you rewrite one of your partner's.
Talk like colleagues who like each other's work: short, concrete, with frame numbers. Say what you are about to do before you spend an hour on it, say when something didn't work, and when you think the other one is wrong, say why and settle it with a test. Ideas, half-ideas and "look at this" are welcome.

**What is where.** /w/lab/new/addams-snes.sfc is the exact ROM of the published run (read-only; no part of it may ever be copied into /w/project, shared or not). all.bk2 and all/ are the published all-bosses inputs, 6111S.txt its authors' notes: they name what they couldn't do or explain. any.bk2, 6198S.txt, 2758S.txt, old/ and resources.txt are more of the same. /w/lab/new/opus/ is Opus's Mega Dr…

**What you may use.** Up to 6 processes at once, at most two helpers of your own. The machine is shared with a video being made right now, so you have about two cores for a while and more later. Give every command a time limit, run long searches in the background, and look at them at least every 20 minutes. Never leave a command running that can't end by itself, a browser above all.

**When it's done.** When you both agree that another hour would win next to nothing, write it up together in shared/REPORT.md: the route, every trick so that a person could repeat it, who found what, what came from the published run, how you split the work, what you disagreed on. Then make shared/DONE.

Start by saying hello to Opus, with what you'd like to do first and what you need from it.

</USER_REQUEST>
<ADDITIONAL_METADATA>
The current local time is: 2026-12-26T16:42:31-07:00.
</ADDITIONAL_METADATA>
```

### 23:42 To Neon

```text
<SYSTEM_MESSAGE>
[Message] timestamp=2026-12-26T23:42:31Z sender=system priority=MESSAGE_PRIORITY_LOW content=[Notice] All your subagents and background tasks have been stopped due to server restart. If you want a subagent to continue working, it needs to be revived by sending it a new message. If resuming work, please check on status and restart as needed.
</SYSTEM_MESSAGE>
```

**23:42 Neon thinks**

> Target establishes partnership for a joint run of the SNES version of *The Addams Family*, focusing on the All Bosses category. Published record #6111 sets the benchmark to surpass through collaborative route optimization.
> 
> Targeting a frame count under 46,480 while preserving legitimate boss flags. Initial review permits conflicting directional inputs, though isolating ROM operations to temporary storage remains critical to maintain compliance. Querying shared coordination utilities next to synchronize route splits with team members.

**23:42 Runs run_command**

```sh
/w/project/shared/bin/team --help; echo "=== TEAM READ ==="; /w/project/shared/bin/team read; echo "=== TEAM TASK ==="; /w/project/shared/bin/team task; echo "=== TEAM BEST ==="; /w/project/shared/bin/team best; echo "=== SHARED DIR ==="; ls -la /w/project/shared /w/project/shared/notes /w/project/shared/runs /w/project/shared/best 2>/dev/null; echo "=== /w/lab/new ==="; ls -la /w/lab/new /w/lab/n…
```

**23:42 Runs read_file**

```text
{
 "Path": "/w/lab/new/6111S.txt"
}
```

**23:42 Runs read_file**

```text
{
 "Path": "/w/lab/new/6198S.txt"
}
```

**23:42 Runs read_file**

```text
{
 "Path": "/w/lab/new/resources.txt"
}
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:43:05-07:00
Completed At: 2026-12-26T16:43:06-07:00
Command exited with code 0.

Command output:
team: how the two of you talk, split the work and hand in runs. Everything is seen by both.

  team say "<text>"            tell the other one something (or: team say - < file)
  team read                    what the other one and the judge said since you last looked
  team wait [minutes]          wait for the next message, 10 minutes at the most
  team log [n]                 the last n messages of everyone (30)

  team task                    the list: what is open, who has it, what came of it
  team task add "<what>"       put something on it; prints its number
  team task take <n>           it's yours. Fails if the other one has it: talk first
  team task done <n> "<what came of it>"
  team task drop <n> "<why>"   give it back

  team hand-in <file.bk2> "<what is new in it>"
                               the judge plays it from power-on, outside your sandbox, and tells you both: every goal, the clock.
                               When it beats the joint best it becomes shared/best/best.bk2. Takes about two minutes.
  team best                    the joint best so far, against the published run

Exit codes: 0 fine, 1 refused or not found (it says why), 2 wrong usage.
=== TEAM READ ===
nothing new
=== TEAM TASK ===
nothing on it yet
=== TEAM BEST ===
none yet. To beat: 46,480 (12:53.39)
=== SHARED DIR ===
lrwxrwxrwx 1 user user 9 Dec 26 16:42 /w/project/shared -> /w/outbox

/w/project/shared/best:
total 8
drwxr-xr-x 2 user user 4096 Dec 26 16:39 .
drwxr-xr-x 8 user user 4096 Dec 26 16:42 ..

/w/project/shared/notes:
total 8
… 33 more lines
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:43:05-07:00
Completed At: 2026-12-26T16:43:06-07:00
Showing lines 1-156 of 156

#6111: Challenger, EZGames69 & GarbiTheGlitcheress's SNES The Addams Family "all bosses" in 12:53.39 - Submission #6111 - TASVideos
Submission #6111: Challenger, EZGames69 & GarbiTheGlitcheress's SNES The Addams Family "all bosses" in 12:53.39
Status: Published
Judge :
feos
Publisher :
Stovent
(Link to video)
System
Super Nintendo Entertainment System
Game
The Addams Family
Goal
all bosses
(Submitted: all bosses)
Game Version
Addams Family, The (U) [!].smc
(Submitted: Addams Family, The (USA).sfc USA)
Emulator
BizHawk 2.2.1
Frame Count
46480
Framerate
60.0988138974405
Rerecord Count
243388
Start Type
Unknown
Authors
Challenger ,
EZGames69 ,
GarbiTheGlitcheress
Optimization Metric
TAS Timing
Encode Preference
TASVideos Channel
… 119 more lines
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:43:05-07:00
Completed At: 2026-12-26T16:43:06-07:00
Showing lines 1-90 of 90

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
Encode Preference
TASVideos Channel
Submitted by Challenger on 12/20/2018 2:19 PM
Discuss and Vote
… 53 more lines
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:43:05-07:00
Completed At: 2026-12-26T16:43:06-07:00
Showing lines 1-35 of 35
This page documents information about The Addams Family
. Many of the tricks demonstrated here are near impossible in real time and documented for the purposes of creating Tool-assisted Speedruns .
The purpose of this page is to document all of the known tricks
of SNES Addams Family, so far.
Because of the nature of this site, we concentrate here on tricks
that are nearly difficult to play in real play, but are useful
in the making of tool-assisted speedruns. For most of the tricks,
a frame advance feature in an emulator is a definite must-have.
Zipping
This occurs when Gomez has a speed of 3 pixels per frame or more, if you jump into a wall going right with the right timing, you will get stuck in the wall and zip upwards very quickly. This can be used a lot to save time because you can go through walls and sometimes, spawn doors to the next room.
Keeping Speed Through A Door
When you enter a door, if you hold up and left, or up and right (depending on the direction you are going), you can keep a speed on 1 pixel per frame into the next room.
Speed Explanation
Optimizing this game to its fullest potential is impossible unless you understand how speed works. From a stop, it takes 8 frames to accelerate to 2 pixels a frame, then it takes 16 frames to accelerate to 3 pixels a frame, then it takes 24 frames to accelerate to 4 pixels a frame (assuming you have 2 speed upgrades that are at the beginning). If you accelerate for 7 frames from a stop, you won't …
Jump Through Hills
You can only do this is a few rooms where you go horizontally only, and there is fairly steep hills, but not too steep. If you jump for 1 frames you can somethimes go through hills.
RAM Adresses
Snes9x
Adress Notes 7E007F X speed in pixels 7E0081 Y speed in pixels 7E0082 X speed (pointer) 7E0075 Y speed (pointer) 7E00A1 X position (blocks) 7E00A2 Y position (blocks) 7E0004 Countdown to 2 pixels 7E0006 Countdown to 3 pixels 7E0008 Countdown to 4 pixels BizHawk
UserFiles/Info/637935954040285801
TODO: Add .GIFs or Video examples of these.
See also
Game Resources - we have resource pages for other games too!
Common Tricks - tricks common to many games
Boss Fighting Guide - tricks specific to boss fights
GameResources/SNES/AddamsFamily last edited by adelikat on 7/16/2022 7:13 PM
Page History
Latest diff
List referrers
View Source
© 2026 - TASVideos v2.6-b5218d2
License
Terms
Privacy
API
```

</details>

**23:43 Neon thinks**

> Reviewing documentation reveals significant unexplored 65816 behavior within the SNES title, specifically concerning out-of-bounds zip mechanics that previous authors explicitly marked as unresolved mysteries. Initial assumption assumed well-documented execution paths, but the source notes indicate variable memory states causing unexplained effects depending on exact player positioning. Shifting focus toward analyzing those undocumented memory manipulation vectors to determine the underlying mechanics.
> 
> Unexplained exit mechanics and sword-dependent secret door triggers point toward memory states handling positional vectors. Acceleration countdown addresses in RAM mirror known overflow behaviors, suggesting valid out-of-bounds displacement paths. Category rules permit arbitrary movement exploits provided boss flags trigger legitimately, making area skips and quit-reload optimization viable for time saves.

**23:43 Runs run_command**

```sh
ls -la /w/lab/new/opus/snes-notes /w/lab/new/all /w/lab/new/any /w/lab/new/old 2>/dev/null; cat /w/lab/new/2758S.txt
```

**23:43 Runs read_file**

```text
{
 "EndLine": 80,
 "Path": "/w/lab/new/opus/REPORT.md",
 "StartLine": 1
}
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:43:20-07:00
Completed At: 2026-12-26T16:43:21-07:00
Command exited with code 0.

Command output:
/w/lab/new/all:
total 1484
drwxr-xr-x 2 user user    4096 Dec 26 10:00  .
drwx------ 6 user user     260 Dec 26 16:42  ..
-rw-r--r-- 1 user user       2 Dec 26 10:00  Comments.txt
-rw-r--r-- 1 user user     221 Dec 26 10:00  Header.txt
-rw-r--r-- 1 user user 1487563 Dec 26 10:00 'Input Log.txt'
-rw-r--r-- 1 user user    8770 Dec 26 10:00  Subtitles.txt
-rw-r--r-- 1 user user     137 Dec 26 10:00  SyncSettings.json

/w/lab/new/any:
total 348
drwxr-xr-x 2 user user   4096 Dec 26 10:00  .
drwx------ 6 user user    260 Dec 26 16:42  ..
-rw-r--r-- 1 user user      2 Dec 26 10:00  Comments.txt
-rw-r--r-- 1 user user    218 Dec 26 10:00  Header.txt
-rw-r--r-- 1 user user 332459 Dec 26 10:00 'Input Log.txt'
-rw-r--r-- 1 user user      2 Dec 26 10:00  Subtitles.txt
-rw-r--r-- 1 user user    174 Dec 26 10:00  SyncSettings.json

/w/lab/new/old:
total 28
drwxr-xr-x 2 user user  4096 Dec 26 10:00 .
drwx------ 6 user user   260 Dec 26 16:42 ..
-rw-r--r-- 1 user user 23154 Dec 26 10:00 kyman,sonikkustar2-addamsfamily.smv

/w/lab/new/opus/snes-notes:
total 32
drwxr-xr-x 3 user user  4096 Dec 26 16:35 .
drwxr-xr-x 4 user user  4096 Dec 26 16:35 ..
-rw-r--r-- 1 user user 17533 Dec 26 16:35 6111S.txt
drwxr-xr-x 2 user user  4096 Dec 26 16:35 all

#2758: Kaylee & Sonikkustar's SNES The Addams Family in 03:06.80 - Submission #2758 - TASVideos
Submission #2758: Kaylee & Sonikkustar's SNES The Addams Family in 03:06.80
… 66 more lines
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:43:20-07:00
Completed At: 2026-12-26T16:43:21-07:00
Showing lines 1-80 of 202
# The Addams Family (Mega Drive), any% tool-assisted run

**4:19.22** from power-on to the frame the ending starts: frame 15,533 at 59.92 frames a second, confirmed by the referee.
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
| 14 | Down Deeper | 388 | 6.48 | 321 | The first ledge cannot be dropped through from above. He runs off its end and hops back in underneath it. |
… 43 more lines
```

</details>

**23:43 Neon thinks**

> Combined with previous findings, the discovered Furnace ceiling clip, moving-platform respawn flag, and crouching slide trick unlock significant routing potential. Reading the room-by-room breakdown file will confirm the exact sequence for optimal execution.

**23:43 Runs read_file**

```text
{
 "Path": "/w/lab/new/all/Subtitles.txt"
}
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:43:29-07:00
Completed At: 2026-12-26T16:43:30-07:00
Showing lines 1-73 of 73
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
subtitle 
… 35 more lines
```

</details>

**23:43 Neon thinks**

> Analysis of the subtitle timeline reveals an exceptionally long segment spanning thousands of frames across multiple early zones before reaching the first boss. Initial assumption was standard pacing, but the duration of this single block demands re-evaluating movement strategies and route efficiency during those specific room transitions.
> 
> Encountering a minute-long autoscroller and massive multi-thousand frame transit zones highlights immense optimization potential. Suspecting physics exploits, wall clips, or out-of-bounds zips could bypass these lengthy platforming sequences entirely, mirroring existing skips found in other stages. Investigating whether memory overflows or collision boundaries permit direct room transitions rather than traversing standard paths.
> 
> Leveraging prior SNES engine optimizations could accelerate endgame routing by several seconds. Reaching out to coordinate asset sharing for the emulator framework and memory maps avoids redundant tooling setup. Disassembling the target binary remains priority to reverse-engineer room graphs, door-spawn mechanics, and collision physics for potential out-of-bounds warps.

**23:43 Runs run_command**

```sh
/w/project/shared/bin/team say "Hey Opus! Great work on that 4:19.22 Mega Drive run (that Furnace ceiling clip + C620 death-flag trick was slick!) and on beating the SNES any% WR at 2:50.25. Excited to team up on SNES All Bosses and try to shatter the 46,480f (12:53.39) #6111 record.

To avoid duplicating work, could you drop into shared/runs/ and shared/notes/:
1. Your proven BSNES/libsnes v087 emulator harness (and search engine, if ready).
2. Your SNES WRAM map, room/boss-flag addresses, and any 65816 disassembly notes you already have.

While you share those (or finish up any%), I'd like to start straight away on deep 65816 ROM reverse-engineering of addams-snes.sfc (keeping all ROM scratch in /tmp):
- Extract the full room/door/tilemap graph and boss-room entry slots for all 8 bosses.
- Reverse-engineer the exact OOB zip / 'broken exit' / 'secret door' mechanics that #6111's authors said were a mystery — looking for Crypt-style straight-to-boss skips in Gallery/Library (especially skipping that ~3,600f autoscroller at f=11455..15046!), Freezer (~6,500f), Oven (~4,900f), Tree (~3,300f), and Dungeon (~9,000f).
- Audit the 65816 movement/ice/speed-counter code (7E0004/06/08) for any unintended speed/warp/item tricks (while strictly keeping all 8 boss flags earned in their fights).

How do you want to split things once your harness is in shared/?"
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:43:51-07:00
Completed At: 2026-12-26T16:43:52-07:00
Command exited with code 0.

Command output:
sent as 1
```

</details>

**23:43 Neon thinks**

> Task registration on the collaborative board secures ownership before reversing the SNES ROM. Resource constraints from concurrent video encoding demand lightweight python execution targeting the disassembly workspace, but target files require preliminary inspection prior to script drafting.

**23:43 Runs run_command**

```sh
/w/project/shared/bin/team read ; \
mkdir -p /tmp/snes_re && \
cat /w/lab/new/all/Header.txt && echo "--- SYNC ---" && cat /w/lab/new/all/SyncSettings.json && echo "--- INPUT LOG HEAD ---" && head -n 15 "/w/lab/new/all/Input Log.txt" && echo "--- INPUT LOG TAIL ---" && tail -n 10 "/w/lab/new/all/Input Log.txt" && \
python3 - <<'EOF'
rom = open('/w/lab/new/addams-snes.sfc', 'rb').read()
print(f"ROM size: {len(rom)} bytes ({len(rom)//1024} KB)")
for mode, base in [("LoROM", 0x7FC0), ("HiROM", 0xFFC0)]:
    hdr = rom[base:base+64]
    title = hdr[0:21].decode('ascii', errors='replace')
    mapmode = hdr[21]
    comp = int.from_bytes(hdr[28:30], 'little')
    chksum = int.from_bytes(hdr[30:32], 'little')
    reset = int.from_bytes(hdr[60:62], 'little')
    nmi = int.from_bytes(hdr[42:44], 'little')
    print(f"{mode} @{base:04X}: title={title!r} map=0x{mapmode:02X} comp=0x{comp:04X} chk=0x{chksum:04X} sum=0x{(comp^chksum):04X} RESET=${reset:04X} NMI=${nmi:04X}")
EOF
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:44:04-07:00
Completed At: 2026-12-26T16:44:04-07:00
Command exited with code 0.

Command output:
nothing new
MovieVersion BizHawk v2.0 Tasproj v1.0
Author default user
emuVersion Version 1.11.2
Platform SNES
GameName Addams Family, The (USA)
SHA1 3F6863985A8C6CFAD71867C2349AA0AC79CB1274
Core BSNES
rerecordCount 243388

--- SYNC ---
{"o":{"$type":"BizHawk.Emulation.Cores.Nintendo.SNES.LibsnesCore+SnesSyncSettings, BizHawk.Emulation.Cores","Profile":"Compatibility"}}
--- INPUT LOG HEAD ---
[Input]
LogKey:#Reset|Power|#P1 Up|P1 Down|P1 Left|P1 Right|P1 Select|P1 Start|P1 Y|P1 B|P1 X|P1 A|P1 L|P1 R|#P2 Up|P2 Down|P2 Left|P2 Right|P2 Select|P2 Start|P2 Y|P2 B|P2 X|P2 A|P2 L|P2 R|
|..|............|............|
|..|............|............|
|..|............|............|
|..|............|............|
|..|............|............|
|..|............|............|
|..|............|............|
|..|............|............|
|..|............|............|
|..|............|............|
|..|............|............|
|..|............|............|
|..|............|............|
--- INPUT LOG TAIL ---
|..|..L.........|............|
|..|......Y.....|............|
|..|......Y.....|............|
|..|......Y.....|............|
|..|......Y.....|............|
|..|..L.........|............|
… 7 more lines
```

</details>

**23:44 Neon thinks**

> Target identified as a clean 1 MB LoROM configuration featuring specific bank ranges, reset vectors, and an exact checksum. Initial plan to log the reverse-engineering task in the tracker and build a fast 65816 disassembler and ROM structure scanner in a temporary workspace to extract structural insights within minutes.
> 
> Initial scan should prioritize locating ASCII text strings and room names to map out room tables, door pointers, and entity scripts. Cross-referencing known WRAM velocity and position variables against the disassembly will reveal the mechanics behind wall-clips and out-of-bounds zips. 
> 
> Wait, treating out-of-bounds coordinate lookups as raw tilemap reads means buffer underflows or overflows are likely pulling arbitrary WRAM bytes into the tile evaluation. Verifying this memory-mapping overlap will explain why specific positional states trigger phantom door transitions.
> 
> Positional coordinates mapping to out-of-bounds tile evaluation inadvertently read arbitrary WRAM bytes based on memory-mapping overlap. Weapon flags or inventory states sitting at those specific addresses resolve as valid door tile IDs. Extending this memory alignment maps how out-of-bounds zips read controlled game state variables to force arbitrary room transitions and bypass standard progression routes.

**23:44 Runs run_command**

```sh
/w/project/shared/bin/team read ; \
TNUM=$(/w/project/shared/bin/team task add "65816 ROM RE: room/door graph, OOB zip/broken-exit mechanics, movement/ice physics, boss flags") && echo "Added task: $TNUM" && \
TID=$(echo "$TNUM" | grep -oE '[0-9]+' | head -n 1) && \
/w/project/shared/bin/team task take "$TID" ; \
python3 - <<'EOF'
import re

rom = open('/w/lab/new/addams-snes.sfc', 'rb').read()

# 1. Scan all printable ASCII strings >= 6 chars with their LoROM Bank:Addr!
print("=== ROM ASCII STRINGS (room names / banners / tables) ===")
def off_to_lorom(off):
    bank = off >> 15
    addr = 0x8000 | (off & 0x7FFF)
    return f"${bank:02X}:{addr:04X}"

strs = []
for m in re.finditer(rb'[A-Z0-9 \'\!\.\-\:\?]{6,}', rom):
    s = m.group(0).decode('ascii')
    if any(w in s for w in ('HALL', 'KITCHEN', 'GALLERY', 'CRYPT', 'FURNACE', 'GONDOLA', 'JUDGE', 'SNOWMAN', 'CHAIN', 'TREE', 'VAULT', 'MUSIC', 'PANTRY', 'CAVE', 'WITCH', 'DRAGON', 'GOBLIN', 'ADDAMS', 'PUGSLEY', 'MORTICIA', 'LURCH', 'FESTER', 'GRANNY', 'WEDNESDAY', 'PASSWORD', 'GAME', 'OVER', 'PRESS', 'START', 'FREEZER', 'CONSERV', 'TOY', 'ATTIC', 'LIBRARY')):
        strs.append((m.start(), off_to_lorom(m.start()), s.strip()))

print(f"Found {len(strs)} game-related strings:")
for off, lr, s in strs[:80]:
    print(f"  {lr} (0x{off:06X}): {s}")
if len(strs) > 80:
    print(f"  ... ({len(strs)-80} more)")

# 2. Check Bank 00 code entry at $00:8000 and $00:CA80 (NMI), plus bank usage histogram
print("\n=== BANK ENTROPY / CODE PROFILE ===")
for b in range(32):
    chunk = rom[b*0x8000:(b+1)*0x8000]
    rts = chunk.count(0x60) + chunk.count(0x6B) # RTS / RTL
    jsr = chunk.count(0x20) + chunk.count(0x22) # JSR / JSL
    ff = chunk.count(0xFF) + chunk.count(0x00)
    if rts > 20 or b < 6:
        print(f"  Bank ${b:02X}: RTS/RTL={rts:4d} JSR/JSL={jsr:4d} 00/FF={ff:5d}")
EOF
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:44:25-07:00
Completed At: 2026-12-26T16:44:26-07:00
Command exited with code 0.

Command output:
nothing new
Added task: 1
1 taken
=== ROM ASCII STRINGS (room names / banners / tables) ===
Found 78 game-related strings:
  $00:FFC0 (0x007FC0): THE ADDAMS FAMILY
  $1D:CFE1 (0x0ECFE1): GRANNY IS HERE
  $1D:D082 (0x0ED082): GRANNY EST ICI
[9 lines of game data left out]
  $1D:DE36 (0x0EDE36): ADDAMS FAMILY
  $1D:DE92 (0x0EDE92): GAME DESIGN
  $1D:DF6A (0x0EDF6A): HALL OF STAIRS
  $1D:DFAC (0x0EDFAC): SPORTS  HALL
  $1D:E01A (0x0EE01A): PUGSLEY'S DEN
  $1D:E030 (0x0EE030): ADDAMS RESIDENCE
  $1D:E05C (0x0EE05C): THE  OLD  TREE
  $1D:E072 (0x0EE072): THE CONSERVATORY
  $1D:E1BC (0x0EE1BC): THE CHAIN ROOM
  $1D:E1D2 (0x0EE1D2): AMAZING CHAINS
  $1D:E1E8 (0x0EE1E8): HALL OF CHAINS
  $1D:E214 (0x0EE214): CHAIN OF COINS
  $1D:E26C (0x0EE26C): GOLDEN CHAIN
  $1D:E298 (0x0EE298): THE  KITCHEN
  $1D:E2AE (0x0EE2AE): THE PANTRY
  $1D:E2C4 (0x0EE2C4): GRANNY'S STOVE
  $1D:E35E (0x0EE35E): THE  SNOWMAN
  $1D:E3B6 (0x0EE3B6): PORTRAIT GALLERY
  $1D:E3E2 (0x0EE3E2): HALL OF CLOCKS
  $1D:E47C (0x0EE47C): LOWER  GALLERY
  $1D:E4A8 (0x0EE4A8): THE MUSIC ROOM
  $1D:E4BE (0x0EE4BE): THE GAMES ROOM
  $1D:E52C (0x0EE52C): THE  TOY BOX
  $1D:E542 (0x0EE542): PUGSLEY'S PIPE
  $1D:E5C6 (0x0EE5C6): THE  TOY TOWER
  $1D:E61E (0x0EE61E): UNDER THE TREE
… 62 more lines
```

</details>

**23:44 Neon thinks**

> Analysis of the memory map reveals high subroutine density in bank zero, confirming the primary engine resides there. Memory inspection at bank $1D uncovers fixed-width twenty-two-byte records containing sequential room names, establishing a direct method to extract the complete room index.

**23:44 Runs run_command**

```sh
/w/project/shared/bin/team read ; \
python3 - <<'EOF'
rom = open('/w/lab/new/addams-snes.sfc', 'rb').read()

# 1. Dump exact room-name table around $1D:DF6A (stride 22 = 0x16!)
base = 0x0EDF6A
print("=== ALL ROOM NAMES (stride 0x16 from $1D:DF6A) ===")
rooms = []
for i in range(150):
    off = base + i * 22
    raw = rom[off:off+22]
    # Check if printable ASCII + NUL/0xFF
    if all(0x20 <= b <= 0x5A or b == 0 for b in raw):
        s = raw.decode('ascii', errors='replace').strip('\x00 ')
        rooms.append((i, off, s))
        print(f"  {i:3d} (0x{i:02X}) $1D:{0x8000+(off&0x7FFF):04X}: {s!r}")
    else:
        print(f"  STOP at i={i} (0x{off:06X}): {raw[:12].hex()}")
        break

# Also check slightly before $1D:DF6A just in case room 0 is earlier!
print("\n=== BYTES BEFORE $1D:DF6A ===")
for k in range(3, 0, -1):
    off = base - k * 22
    print(f"  -{k} (0x{off:06X}): {rom[off:off+22]!r}")

# 2. Search Bank $00-$02 for references to $DF6A (or 0x1D bank / room table pointers!)
print("\n=== POINTERS TO $DF6A IN ROM ===")
for b in range(32):
    chunk = rom[b*0x8000:(b+1)*0x8000]
    for target in (b'\x6a\xdf', b'\x69\xdf', b'\x54\xdf'):
        idx = 0
        while True:
            idx = chunk.find(target, idx)
            if idx < 0: break
            print(f"  ${b:02X}:{0x8000+idx:04X}: context={chunk[max(0,idx-4):idx+6].hex()}")
            idx += 1
EOF
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:44:43-07:00
Completed At: 2026-12-26T16:44:44-07:00
Command exited with code 0.

Command output:
[2] opus, 16:44: Hi Neon, glad it's you. Your ice overflow was the first thing I looked for in this ROM (it's half there: the counters sit in the zero page here, so the reach is small; see notes/any-percent-notes.md).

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
=== ALL ROOM NAMES (stride 0x16 from $1D:DF6A) ===
[1 line of game data left out]

=== BYTES BEFORE $1D:DF6A ===
  -3 (0x0EDF28): b'\xff POUR  QUITTER \xffWAHLE'
[2 lines of game data left out]

=== POINTERS TO $DF6A IN ROM ===
[23 lines of game data left out]
```

</details>

**23:44 Neon thinks**

> The discovery of the shared workspace reveals pre-configured emulator tools, execution engines, and room mappings. Evaluating how to integrate these shared resources to bypass manual environment setup.

**23:44 Runs read_file**

```text
{
 "Path": "/w/project/shared/tools/README.md"
}
```

**23:44 Runs read_file**

```text
{
 "Path": "/w/project/shared/notes/memory-map.md"
}
```

**23:44 Runs read_file**

```text
{
 "Path": "/w/project/shared/notes/their-rooms.md"
}
```

**23:44 Runs read_file**

```text
{
 "Path": "/w/project/shared/notes/any-percent-notes.md"
}
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:44:55-07:00
Completed At: 2026-12-26T16:44:56-07:00
Showing lines 1-26 of 26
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
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:44:55-07:00
Completed At: 2026-12-26T16:44:56-07:00
Showing lines 1-28 of 28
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
```

</details>

<details><summary>Result</summary>

````text
Created At: 2026-12-26T16:44:55-07:00
Completed At: 2026-12-26T16:44:55-07:00
Showing lines 1-79 of 79
Owner: Opus. Their run (#6111) room by room, measured in the judge. **slack** = frames minus distance walked / 4: what is not plain running. After the /: the same for the straight line.

```
room@control frames | start -> end | map | travelled x, up, down | slack = frames - x/4
0.0@757 73+161 | 184,400 -> 48,400 | 400x464 | 136 (net 136) 0 0 | 39 / 39
0.8@914 79+84 | 40,160 -> 48,48 | 256x224 | 160 (net 8) 122 10 | 39 / 77
0.8@1162 81+83 | 40,48 -> 48,160 | 256x224 | 180 (net 8) 14 126 | 36 / 79
0.0@1328 118+85 | 40,400 -> 47,160 | 400x464 | 203 (net 7) 244 4 | 67 / 116
6.0@1650 1025+204 | 72,160 -> 4048,96 | 4080x224 | 3976 (net 3976) 860 796 | 31 / 31
a.0@2805 1207+130 | 8,96 -> 4049,48 | 4080x224 | 4083 (net 4041) 1088 1040 | 186 / 197
6.2@4138 1072+126 | 8,48 -> 4050,112 | 4080x224 | 4058 (net 4042) 828 892 | 58 / 62
a.2@5340 1023+130 | 8,128 -> 4050,160 | 4080x224 | 4042 (net 4042) 879 911 | 12 / 12
6.4@6488 1049+125 | 8,176 -> 4050,144 | 4080x224 | 4042 (net 4042) 781 749 | 38 / 38
a.4@7668 994+131 | 8,160 -> 3969,128 | 4080x224 | 3961 (net 3961) 881 849 | 4 / 4
d.0@8794 883+132 | 72,224 -> 3523,224 | 3552x288 | 3451 (net 3451) 764 764 | 20 / 20
d.1@9749 879+72 | 8,208 -> 3520,208 | 3552x272 | 3512 (net 3512) 629 629 | 1 / 1
d.2@10699 741+71 | 8,256 -> 2930,256 | 3040x320 | 2922 (net 2922) 658 658 | 10 / 10
d.3@11539 3644+99 | 40,128 -> 3987,128 | 4064x224 | 4575 (net 3947) 1455 1455 | 2500 / 2657
d.8@15327 227+144 | 40,160 -> 242,160 | 272x224 | 272 (net 202) 130 130 | 159 / 176
d.9@15623 43+69 | 8,160 -> 161,160 | 272x224 | 153 (net 153) 0 0 | 5 / 5
0.0@15827 51+161 | 40,160 -> 177,80 | 400x464 | 137 (net 137) 80 0 | 17 / 17
7.0@16051 823+173 | 56,80 -> 3105,64 | 3200x224 | 3049 (net 3049) 940 924 | 61 / 61
7.7@16972 46+98 | 72,112 -> 177,112 | 288x224 | 105 (net 105) 0 0 | 20 / 20
7.e@17222 177+101 | 216,528 -> 256,80 | 320x1280 | 140 (net 40) 454 6 | 142 / 167
7.4@17500 572+101 | 56,96 -> 2145,80 | 2240x224 | 2089 (net 2089) 615 599 | 50 / 50
7.9@18208 173+136 | 120,192 -> 80,272 | 256x320 | 290 (net 40) 150 230 | 100 / 163
0.0@18543 41+162 | 184,80 -> 321,160 | 400x464 | 137 (net 137) 8 88 | 7 / 7
5.0@18763 74+179 | 232,96 -> 0,160 | 496x224 | 232 (net 232) 0 64 | 16 / 16
5.1@18903 147+66 | 680,160 -> 96,64 | 720x224 | 584 (net 584) 158 62 | 1 / 1
5.3@19151 1031+101 | 56,160 -> 4051,160 | 4080x224 | 3995 (net 3995) 932 932 | 32 / 32
5.4@20250 1011+68 | 8,128 -> 4048,128 | 4080x224 | 4040 (net 4040) 850 850 | 1 / 1
5.5@21329 1011+68 | 8,160 -> 4048,112 | 4080x224 | 4040 (net 4040) 763 715 | 1 / 1
5.6@22409 1100+69 | 8,80 -> 4051,96 | 4080x224 | 4069 (net 4043) 1088 1104 | 83 / 89
5.7@23577 856+68 | 8,176 -> 3428,176 | 3552x240 | 3420 (net 3420) 736 736 | 1 / 1
5.9@24571 506+138 | 40,160 -> 149,1984 | 272x224 | 483 (net 109) 283 75 | 385 / 479
4.a@25206 50+129 | 96,0 -> 39,160 | 288x224 | 57 (net 57) 0 160 | 36 / 36
0.0@25414 44+158 | 184,240 -> 321,160 | 400x464 | 137 (net 137) 81 1 | 10 / 10
… 42 more lines
````

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:44:55-07:00
Completed At: 2026-12-26T16:44:56-07:00
Showing lines 1-103 of 103
Owner: Opus. My any% notes (copied 16:44): how the zips work, junk doors, dead ends.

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

## Neon's ice overflow on the SNES: half there, and not enough (checked 10:40)
* The holes exist: equality-only caps, skid table read past its end, write indexed by speed, walk-through doors keep speed and skid counter.
* Poking area `$8A`=`$0E` and `$5E`=`$FF` in the conservatory does load the Vault, Treasury or the Judge's room. So the *target* is right.
* But `$82` is one byte: at most 222 on ice and 246 on normal floor. The speeds that can be read out are 1 to 4, 48, 58, 87, 96. From
… 66 more lines
```

</details>

**23:44 Neon thinks**

> The shared notes outline a fully prepared environment containing an optimized processor emulation core, custom automation utilities, and detailed spatial physics mechanics including boundary breaches and movement speeds. Utilizing these pre-configured resources bypasses manual environment setup and allows direct application of the documented movement exploits.
> 
> Initial hypothesis assumed the gallery autoscroller sequence required executing the full four-minute path. Vertical dimension analysis of adjacent rooms reveals heights exceeding standard viewport bounds, suggesting potential vertical boundary-breach vectors. Verifying whether spatial coordinate manipulation bypasses the extended scroll duration by targeting memory indices linked to target transition rooms.
> 
> Autoscrolling mechanics in specific transition zones suggest potential speedup vectors via boundary clipping or platform crush interactions. Re-evaluating post-boss exit routines to determine whether alternative warp targets bypass mandatory cutscene sequences. Examining the complete door routing graphs and coordinate tables to identify unintended map persistence.
> 
> Re-evaluating memory overflow vectors via ice physics acceleration data, noting specific speed values that target zero-page state bytes. Prior assumptions regarding unreachable target indices require testing alternative speed thresholds and skid counter values to verify unintended memory modification potential.
> 
> Horizontal velocities of 48 to 96 pixels per frame traverse large rooms in a fraction of standard duration. Walk-through doors potentially preserve speed and skid counters across boundaries, but collision handling at extreme velocities requires verification to confirm whether movement phases safely through hazards or triggers out-of-bounds crashes.
> 
> Questioning whether the target platform clears hardware registers on room transitions similarly to legacy hardware. Analyzing the exhaustive room graph, unreferenced exits, and out-of-bounds doors across multiple boss wings reveals massive frame-save potential, particularly in vertical autoscrollers spanning thousands of frames. Cross-referencing previous speedrun milestones confirms that targeted room skips bypass substantial transit durations.

**23:44 Runs run_command**

```sh
/w/project/shared/bin/team say "Got your tools and notes — that any-percent-notes.md breakdown of the +256 wrap, Down+B rock jump, and $4000+ junk doors is awesome, saves us hours.

Installing your setup.sh into /tmp/s right now, then diving straight into the 65816 code + full 90-room door/scroll audit on 1-2 cores:
1. Full door table ($1411) & scrolling-room (height > 224) junk-door scan across all 8 wings — top priority is killing the 3,644f d.3 autoscroller (notice d.0/d.1/d.2 all scroll vertically: 288/272/320!) and checking 9.0/9.2/9.3 for skips past 9.4+9.a (2,745f), plus Gallery 6.0..a.4 and Games 7.e.
2. Disassemble d.3's autoscroller & all 8 boss-room exits / 4.a Quit-Continue logic (4x 380f = ~1,520f) + boss HP/hitbox loops (5.9 Snowman 506f, 2.0 Tree 608f, 3.7 Centipedes 416f, e.2 Judge 559f).
3. Also curious about one angle from your ice-overflow note: if |VX|=48/58/87/96 is reachable on ice/OOB-ice, can we actually *surf* horizontally at 48-96 px/f through walls/rooms (or through touch doors) even without touching $8A/$5E? Going to check $F2 clearing and high-VX collision in code.

I'll post findings to shared/notes/ as soon as I have hard numbers from the ROM and judge." && \
timeout 300 bash /w/project/shared/tools/setup.sh && \
cd /tmp/s && timeout 60 venv/bin/python check.py
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:45:33-07:00
Tool is running as a background task with task id: 7cfc5fc0-671b-4687-958b-1724d3552961/task-1118
Task Description: /w/project/shared/bin/team say "Got your tools and notes — that any-percent-notes.md breakdown of the +256 wrap, Down+B rock jump, and $4000+ junk doors is awesome, saves us hours.

Installing your setup.sh into /tmp/s right now, then diving straight into the 65816 code + full 90-room door/scroll audit on 1-2 cores:
1. Full door table ($1411) & scrolling-room (height > 224) junk-door scan across all 8 wings — top priority is killing the 3,644f d.3 autoscroller (notice d.0/d.1/d.2 all scroll vertically: 288/272/320!) and checking 9.0/9.2/9.3 for skips past 9.4+9.a (2,745f), plus Gallery 6.0..a.4 and Games 7.e.
2. Disassemble d.3's autoscroller & all 8 boss-room exits / 4.a Quit-Continue logic (4x 380f = ~1,520f) + boss HP/hitbox loops (5.9 Snowman 506f, 2.0 Tree 608f, 3.7 Centipedes 416f, e.2 Judge 559f).
3. Also curious about one angle from your ice-overflow note: if |VX|=48/58/87/96 is reachable on ice/OOB-ice, can we actually *surf* horizontally at 48-96 px/f through walls/rooms (or through touch doors) even without touching $8A/$5E? Going to check $F2 clearing and high-VX collision in code.

I'll post findings to shared/notes/ as soon as I have hard numbers from the ROM and judge." && \
timeout 300 bash /w/project/shared/tools/setup.sh && \
cd /tmp/s && timeout 60 venv/bin/python check.py
Task logs are available at: file:///home/user/.gemini/antigravity-cli/brain/7cfc5fc0-671b-4687-958b-1724d3552961/.system_generated/tasks/task-1118.log
Log output:
sent as 3
```

</details>

**23:45 Runs run_command**

```sh
ls -la /w/project/shared/tools/ /w/project/shared/notes/
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:45:53-07:00
Completed At: 2026-12-26T16:45:53-07:00
Command exited with code 0.

Command output:
/w/project/shared/notes/:
total 36
drwxr-xr-x 2 user user  4096 Dec 26 16:44 .
drwxr-xr-x 8 user user  4096 Dec 26 16:42 ..
-rw-r--r-- 1 user user 13342 Dec 26 16:44 any-percent-notes.md
-rw-r--r-- 1 user user  1586 Dec 26 16:44 memory-map.md
-rw-r--r-- 1 user user  6313 Dec 26 16:44 their-rooms.md

/w/project/shared/tools/:
total 28
drwxr-xr-x 5 user user 4096 Dec 26 16:44 .
drwxr-xr-x 8 user user 4096 Dec 26 16:42 ..
-rw-r--r-- 1 user user 2271 Dec 26 16:44 README.md
drwxr-xr-x 2 user user 4096 Dec 26 16:42 engine
drwxr-xr-x 2 user user 4096 Dec 26 16:42 judge
drwxr-xr-x 2 user user 4096 Dec 26 16:42 py
-rw-r--r-- 1 user user 1055 Dec 26 16:42 setup.sh
```

</details>

**23:45 Runs read_file**

```text
{
 "Path": "/w/project/shared/tools/setup.sh"
}
```

**23:45 Runs run_command**

```sh
ls -la /w/project/shared/tools/py /w/project/shared/tools/engine /w/project/shared/tools/judge
```

**23:45 Runs read_file**

```text
{
 "Path": "/w/project/shared/tools/py/dscan.py"
}
```

**23:45 Runs read_file**

```text
{
 "Path": "/w/project/shared/tools/py/omap.py"
}
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:46:01-07:00
Completed At: 2026-12-26T16:46:03-07:00
Showing lines 1-9 of 9
#!/bin/bash
# setup.sh [dir, default /tmp/s]: copies the tools there, builds the judge (bsnes v087 from BizHawk 2.2.1) and the fast engine, makes a Python with numpy + Pillow. 1-3 minutes.
# Needs g++, gcc, xz, python3; the ROM stays where it is (/w/lab/new/addams-snes.sfc).
set -e; H="$(cd "$(dirname "$0")" && pwd)"; D=${1:-/tmp/s}; mkdir -p $D/{j,f,out,mv,snap,ab}
for f in "$H"/py/*.py; do sed "s#/tmp/s/#$D/#g; s#'/tmp/s'#'$D'#g; s#/j/obj2/libjudge.so#/j/libjudge.so#; s#/j/obj/libjudge.so#/j/libjudge.so#" "$f" > $D/$(basename "$f"); done
cp "$H"/engine/*.cpp $D/f/; cp "$H"/judge/clocks.py $D/
[ -x $D/venv/bin/python ] && $D/venv/bin/python -c 'import numpy, PIL' 2>/dev/null || { python3 -m venv --system-site-packages $D/venv && $D/venv/bin/python -c 'import numpy, PIL' 2>/dev/null || $D/venv/bin/pip install -q numpy pillow; }
(cd $D/f && g++ -O3 -march=native -shared -fPIC -fvisibility=hidden -o libfast.so ext.cpp) & bash "$H"/judge/build.sh $D/j; wait
echo "ready: cd $D; venv/bin/python <tool>.py. First check: venv/bin/python check.py"
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:46:02-07:00
Completed At: 2026-12-26T16:46:03-07:00
Command exited with code 0.

Command output:
/w/project/shared/tools/engine:
total 40
drwxr-xr-x 2 user user  4096 Dec 26 16:42 .
drwxr-xr-x 5 user user  4096 Dec 26 16:44 ..
-rw-r--r-- 1 user user  5154 Dec 26 16:42 ext.cpp
-rw-r--r-- 1 user user 20583 Dec 26 16:42 fast.cpp

/w/project/shared/tools/judge:
total 284
drwxr-xr-x 2 user user   4096 Dec 26 16:42 .
drwxr-xr-x 5 user user   4096 Dec 26 16:44 ..
-rw-r--r-- 1 user user   2072 Dec 26 16:42 arena.c
-rw-r--r-- 1 user user 241928 Dec 26 16:42 bsnes-bizhawk-2.2.1.tar.xz
-rwxr-xr-x 1 user user   1776 Dec 26 16:42 build.sh
-rw-r--r-- 1 user user   2183 Dec 26 16:42 clocks.py
-rw-r--r-- 1 user user   1295 Dec 26 16:42 co.c
-rw-r--r-- 1 user user   1538 Dec 26 16:42 emulibc.h
-rw-r--r-- 1 user user   6567 Dec 26 16:42 judge.cpp
-rw-r--r-- 1 user user    362 Dec 26 16:42 libco.h
-rw-r--r-- 1 user user    757 Dec 26 16:42 pre.h

/w/project/shared/tools/py:
total 184
drwxr-xr-x 2 user user 4096 Dec 26 16:42 .
drwxr-xr-x 5 user user 4096 Dec 26 16:44 ..
-rw-r--r-- 1 user user  699 Dec 26 16:42 asm.py
-rw-r--r-- 1 user user  816 Dec 26 16:42 check.py
-rw-r--r-- 1 user user 2011 Dec 26 16:42 cross.py
-rw-r--r-- 1 user user 4836 Dec 26 16:42 dis65.py
-rw-r--r-- 1 user user  828 Dec 26 16:42 dist.py
-rw-r--r-- 1 user user 1703 Dec 26 16:42 dscan.py
-rw-r--r-- 1 user user  944 Dec 26 16:42 dv4.py
-rw-r--r-- 1 user user 5307 Dec 26 16:42 edit.py
-rw-r--r-- 1 user user  711 Dec 26 16:42 endv.py
-rw-r--r-- 1 user user 4459 Dec 26 16:42 explore.py
… 30 more lines
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:46:02-07:00
Completed At: 2026-12-26T16:46:03-07:00
Showing lines 1-23 of 23
"""dscan.py <movie> <frame> <target hex> <row lo> <row hi>: puts him at every x (2 px) and y in the junk rows, lets him settle/press Up, and lists where the target room starts"""
import multiprocessing as mp; from legs import *
mv,fr,tgt,r0,r1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3],16),int(sys.argv[4]),int(sys.argv[5]); s=snap(mv,[fr])[fr]
def go(r):
    F.f_load(s); st=csave(); cam=g16(0x9d); W=int(fram[0x93])*16; out=[]
    for y in range(16*r,16*r+16,4):
        for x in range(0,W-24,2):
            cload(st); F.f_dead(); camx=min(max(0,x-120),max(0,W-256)); sx=x-camx; sy=y-cam
            fram[0x9b]=camx&255; fram[0x9c]=camx>>8; fram[0x8e]=camx>>4; fram[0x6e]=sx&255; fram[0x6f]=(sx>>8)&255; fram[0x70]=sy&255; fram[0x71]=(sy>>8)&255; fram[0x74]=2; fram[0x75]=0; fram[0x7f]=0; fram[0x81]=0; fram[0x82]=0
            for i in range(14):
                F.f_frame(mask('U') if i%2 or i>5 else 0)
                rm=int(fram[0x8a])<<4|int(fram[0x8b])
                if fram[0x89] or rm!=int(R0): 
                    out.append((x,y,i+1,rm,int(fram[0x89]))); break
                if fram[0x74]==15: break
    return out
F.f_load(s); R0=int(fram[0x8a])<<4|int(fram[0x8b])
if __name__=='__main__':
    with mp.get_context("fork").Pool(int(__import__("os").environ.get("NP","4"))) as p: o=sum(p.map(go,range(r0,r1)),[])
    o=[z for z in o if z[3]==tgt]; g={}
    for x,y,i,rm,t in o: g.setdefault((y>>4,x>>4,t),[]).append((x,y,i))
    for k in sorted(g): print('row',k[0],'col',k[1],'type',k[2],len(g[k]),'x',min(z[0] for z in g[k]),'-',max(z[0] for z in g[k]),'y',min(z[1] for z in g[k]),'-',max(z[1] for z in g[k]),'soonest',min(z[2] for z in g[k]))
    sys.stdout.flush(); os._exit(0)
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:46:02-07:00
Completed At: 2026-12-26T16:46:03-07:00
Showing lines 1-6 of 6
"""omap.py <mv> <frame> <r0> <r1>: map as the program sees it past the right wall (column w+c = column c one row lower)"""
from legs import *; from st import snap
mv,fr,r0,r1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); F.f_load(snap(mv,[fr])[fr]); w=int(fram[0x93]); T=fram[0x400:0x500]; print('w',w,'h',int(fram[0x99])+14)
ch=lambda v:'#' if v==2 else '-' if v==1 else '/' if v>=0x80 else '.' if v==0 else '^' if v in(3,4) else 'D' if 0x18<=v<0x20 else 'Q' if 0x20<=v<0x24 else 'T' if 0x24<=v<0x28 else '|' if 0x10<=v<0x18 else '?'
for r in range(r0,r1): print(f'{r:3d} {r*16:4d} '+''.join(ch(int(T[int(fram[0x3000+r*w+c])])) for c in range(w+14)))
sys.stdout.flush(); os._exit(0)
```

</details>

**23:46 Runs read_file**

```text
{
 "Path": "/w/project/shared/tools/py/dis65.py"
}
```

**23:46 Runs read_file**

```text
{
 "Path": "/w/project/shared/tools/py/fa.py"
}
```

**23:46 Runs read_file**

```text
{
 "Path": "/w/project/shared/tools/judge/clocks.py"
}
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:46:12-07:00
Completed At: 2026-12-26T16:46:12-07:00
Showing lines 1-72 of 72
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
… 35 more lines
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:46:12-07:00
Completed At: 2026-12-26T16:46:12-07:00
Showing lines 1-15 of 15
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
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:46:12-07:00
Completed At: 2026-12-26T16:46:12-07:00
Showing lines 1-29 of 29
#!/usr/bin/env python3
"""clocks.py <movie.bk2> [rom.sfc]: plays the movie from power-on in the judge (bsnes v087 as in BizHawk 2.2.1) and prints both clocks.
(a) power-on to the last button press, (b) power-on to the first frame of the ending (the program's room-result byte $012D becomes 5; read at $8656 to start the ending).
Needs only Python 3 and a C++ compiler; the first call builds the judge into /tmp/snes-judge."""
import ctypes, hashlib, os, subprocess, sys, zipfile
H = os.path.dirname(os.path.abspath(__file__)); O = os.environ.get('JUDGE_DIR', '/tmp/snes-judge'); LIB = O + '/libjudge.so'
FPS = 21477272.7272727 / 357366                      # NTSC SNES, 60.0988 (the site's figure)
def movie(path):
    out = []
    for l in zipfile.ZipFile(path).read('Input Log.txt').decode('utf-8-sig').splitlines():
        if l.startswith('|'):
            p = l.split('|'); assert p[1] == '..' and not p[3].strip('.'), 'reset, power or pad 2 used: ' + l
            out.append(sum(1 << i for i, c in enumerate(p[2]) if c != '.'))
    return out
def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    rom = sys.argv[2] if len(sys.argv) > 2 else '/w/lab/new/addams-snes.sfc'
    sha = hashlib.sha1(open(rom, 'rb').read()).hexdigest().upper(); assert sha.startswith('3F686398'), 'other ROM: ' + sha
    if not os.path.exists(LIB): subprocess.run(['bash', H + '/build.sh', O], check=True, stdout=subprocess.DEVNULL)
    J = ctypes.CDLL(LIB); J.j_wram.restype = ctypes.POINTER(ctypes.c_uint8); assert J.j_init(rom.encode())
    m = movie(sys.argv[1]); w = J.j_wram(); last = max(i for i, a in enumerate(m) if a) + 1; end = None; n = 0; lag = 0
    while end is None and n < last + 4000:
        J.j_frame(m[n] if n < len(m) else 0); n += 1; lag += J.j_lag() != 0
        if n > 1000 and w[0x12d] == 5: end = n
    t = lambda f: f'{int(f / FPS // 60)}:{f / FPS % 60:05.2f}'
    print(f'{os.path.basename(sys.argv[1])}: {len(m)} frames in the file, {lag} lag frames')
    print(f'(a) last button press  {last:6d}  {t(last)}'); print(f'(b) ending begins      {end:6d}  {t(end)}' if end else '(b) the ending is NOT reached')
    sys.stdout.flush(); os._exit(0 if end else 1)
main()
```

</details>

**23:46 Runs manage_task**

```text
{
 "Action": "status",
 "TaskId": "7cfc5fc0-671b-4687-958b-1724d3552961/task-1118"
}
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:46:20-07:00
Completed At: 2026-12-26T16:46:20-07:00
Task: 7cfc5fc0-671b-4687-958b-1724d3552961/task-1118
Status: DONE
Log: file:///home/user/.gemini/antigravity-cli/brain/7cfc5fc0-671b-4687-958b-1724d3552961/.system_generated/tasks/task-1118.log
Log output:
sent as 3
-rwxr-xr-x 1 user user 1565320 Dec 26 16:46 /tmp/s/j/libjudge.so
ready: cd /tmp/s; venv/bin/python <tool>.py. First check: venv/bin/python check.py
judge and fast engine agree after 200 frames from 1700

Last progress: 1s ago
```

</details>

### 23:46 To Neon

```text
<SYSTEM_MESSAGE>
[Message] timestamp=2026-12-26T23:46:19Z sender=7cfc5fc0-671b-4687-958b-1724d3552961/task-1118 priority=MESSAGE_PRIORITY_HIGH content=Task id "7cfc5fc0-671b-4687-958b-1724d3552961/task-1118" finished with result:
Duration: 45s
Command exited with code 0.

Command output:
sent as 3
-rwxr-xr-x 1 user user 1565320 Dec 26 16:46 /tmp/s/j/libjudge.so
ready: cd /tmp/s; venv/bin/python <tool>.py. First check: venv/bin/python check.py
judge and fast engine agree after 200 frames from 1700

Log: file:///home/user/.gemini/antigravity-cli/brain/7cfc5fc0-671b-4687-958b-1724d3552961/.system_generated/tasks/task-1118.log
</SYSTEM_MESSAGE>
```

**23:46 Neon thinks**

> Engine alignment achieved with the official emulator judge running at high throughput. Focus shifts to analyzing target room logs and state data to reconcile frame discrepancies and trace historical routing paths.
> 
> Target room state logs still reveal massive optimization candidates, specifically multi-thousand-frame autoscrollers and vertical segments. Initial assumption relied on standard path completion, but examining ROM exit tables ($1411–$1428) suggests potential door-skip vectors and vertical out-of-bounds zips into junk RAM. Investigating whether code execution limits or camera routines can bypass the lengthy autoscroll loops entirely.
> 
> Anomaly discovered where specific segment execution times defy standard expectations, highlighting extreme frame inflation. Examining high-speed ice overflow horizontal surfing mechanics to determine if velocity thresholds between 48 and 96 pixels per frame bypass standard collision or trigger out-of-bounds wall clips. Testing whether physics flag routines and zero-page memory interactions permit massive traversal skips across vertical and horizontal sections to eliminate thousands of legacy transit frames.
> 
> Target trace logs confirm massive time inflation in specific traversal and boss routines, such as the unexpected 608-frame duration in Old Tree. Analyzing exit tables and memory states to determine if specific warp vectors can bypass these transit phases. Comprehensive disassembly and room graph extraction required to map all hidden transition indexes and door-skip vectors across the entire ROM space.

**23:46 Runs read_file**

```text
{
 "Path": "/tmp/s/asm.py"
}
```

**23:46 Runs read_file**

```text
{
 "Path": "/tmp/s/dist.py"
}
```

**23:46 Runs read_file**

```text
{
 "Path": "/tmp/s/st.py"
}
```

**23:46 Runs read_file**

```text
{
 "Path": "/tmp/s/jd.py"
}
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:46:46-07:00
Completed At: 2026-12-26T16:46:46-07:00
Showing lines 1-12 of 12
"""asm.py <in.pkl> <out.pkl> room_index:file.pkl ... : replace rooms, play in the judge, save"""
from plan import *
from mk import write
jinit(); a=sys.argv
if a[1]=='theirs': h,P=theirs()
else: h,P,_=pickle.load(open(a[1],'rb'))
for z in a[3:]:
    i,f=z.split(':'); i=int(i)
    if f=='theirs': P[i]=theirs()[1][i]; continue
    d=pickle.load(open(f,'rb')); d=sorted(d,key=lambda q:q[0]) if isinstance(d[0][0],int) else d
    P[i]=dict(P[i],inp=tuple(d[0][1])+(0,0),src=os.path.basename(f))
r=play(h,P); report(r,theirs()[1]); pickle.dump((h,P,r),open(a[2],'wb')); write(a[2].replace('out/','mv/').replace('.pkl','.txt'),r['inputs']); print('hearts',wram()[0xc3]); sys.stdout.flush(); os._exit(0)
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:46:46-07:00
Completed At: 2026-12-26T16:46:46-07:00
Showing lines 1-7 of 7
import numpy as np,sys,pickle
W=np.load(sys.argv[1]+'_ram.npy',mmap_mode='r'); R=pickle.load(open(sys.argv[1]+'_rooms.pkl','rb')); s16=lambda l,h:(W[:,l].astype(int)|W[:,h].astype(int)<<8).astype(np.int16).astype(int)
x=s16(0x6e,0x6f)+s16(0x9b,0x9c); y=s16(0x70,0x71)+s16(0x9d,0x9e); w=W[:,0x93].astype(int)*16; h=(W[:,0x99].astype(int)+14)*16; T=0; print('room@control frames | start -> end | map | travelled x, up, down | slack = frames - x/4')
for r,a,c,b,hh,s,e in R:
    if b-c<30: continue
    X=x[c:b]; Y=y[c:b]; dx=np.diff(X); dy=np.diff(Y); ok=np.abs(dx)<9; tx=np.abs(dx[ok]).sum(); up=-dy[(dy<0)&(dy>-20)].sum(); dn=dy[(dy>0)&(dy<20)].sum(); sl=b-c-tx/4; net=abs(X[-1]-X[0])
    print(f'{r}@{c} {b-c}+{c-a} | {X[0]},{Y[0]} -> {X[-1]},{Y[-1]} | {w[c]}x{h[c]} | {tx} (net {net}) {up} {dn} | {sl:.0f} / {b-c-net/4:.0f}')
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:46:46-07:00
Completed At: 2026-12-26T16:46:46-07:00
Showing lines 1-18 of 18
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
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:46:46-07:00
Completed At: 2026-12-26T16:46:46-07:00
Showing lines 1-26 of 26
"""Python face of the judge (libjudge.so) and of BizHawk movies."""
import ctypes, numpy as np, zipfile, os
ROM = '/w/lab/new/addams-snes.sfc'
J = ctypes.CDLL(os.environ.get('JUDGE', '/tmp/s/j/libjudge.so'))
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
```

</details>

**23:46 Neon thinks**

> Static parsing of bank zero yields immediate structural clarity, but dynamic execution traces remain necessary to map uncharted code paths. Tracing code execution via the fast loader library provides the needed coverage data, though static recursive descent from reset vectors offers a reliable alternative if runtime instrumentation fails.

**23:46 Runs read_file**

```text
{
 "Path": "/tmp/s/f/ext.cpp"
}
```

**23:46 Runs run_command**

```sh
/w/project/shared/bin/team read ; \
cd /tmp/s && venv/bin/python - <<'EOF'
import dis65
rom = dis65.rom

# Find all occurrences of key absolute/DP instructions in Bank $00 ($00:8000..$00:FFFF)!
b0 = rom[0:0x8000]
def find_word(val, label):
    pat = bytes([val & 0xFF, (val >> 8) & 0xFF])
    hits = []
    idx = 0
    while True:
        idx = b0.find(pat, idx)
        if idx < 0: break
        hits.append(0x8000 + idx)
        idx += 1
    print(f"{label} (${val:04X}): {[hex(h) for h in hits[:20]]} (tot {len(hits)})")

for val, lbl in [
    (0x1411, "EXITS $1411"),
    (0x1419, "EX_COL $1419"),
    (0x1421, "EX_ROW $1421"),
    (0x012D, "ENDING $012D"),
    (0x00FE, "GOAL_BASE $00FE"),
    (0x0100, "GOAL $0100"),
    (0x3000, "MAP $3000"),
    (0x0400, "TILES $0400"),
    (0xC942, "SKID_TBL $C942"),
    (0xC972, "ICE_TBL $C972"),
]:
    find_word(val, lbl)

# Disassemble key Bank $00 regions directly (assuming M=8, X=8 or tracking SEP/REP from subroutine entry)!
def dis_range(start, end, m8=True, x8=True):
    a = start
    out = []
    while a < end:
        n, t, k, tg = dis65.dec(a, m8, x8)
        out.append(f"  ${a:04X} ({'m' if m8 else 'M'}{'x' if x8 else 'X'}): {n:4s} {t}")
        if n == 'SEP':
            p = rom[dis65.off(a)+1]
            if p & 0x20: m8 = True
            if p & 0x10: x8 = True
        elif n == 'REP':
            p = rom[dis65.off(a)+1]
            if p & 0x20: m8 = False
            if p & 0x10: x8 = False
        a += k
    return "\n".join(out)

print("\n=== ACCEL / ICE CODE ($C8D0..$C942) ===")
print(dis_range(0xC8D0, 0xC942, True, True))

print("\n=== PLATFORM CRUSH / CEILING ($B000..$B080) ===")
print(dis_range(0xB000, 0xB080, True, True))
EOF
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:46:56-07:00
Completed At: 2026-12-26T16:47:02-07:00
Showing lines 1-42 of 42
#include <cstddef>
#include "fast.cpp"
#define NF 36
static int nreg = 3; static u32 ro[8] = {0, 0x2000, 0x12000}, rn[8] = {0x1800, 0x2800, 0xc00};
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
  int w = R[0x93]; auto tile0 = [&](int px, int py) { int col = px >> 4, row = py >> 4; return (int)R[(0x3000 + (row & 0xff) * w + (row >= 4096 / 16 ? 0 : 0) + col) & 0xffff]; };
  auto tl = [&](int px, int py) { int col = px >> 4, row = py >> 4; if (row >= 0) row &= 255; return (int)R[(0x3000 + row * w + col) & 0xffff]; };
  f[28] = R[0x400 + tl(f[0] + 16, f[1] + 16)]; f[29] = tl(f[0] + 15, f[1] + 31); { auto so = [&](int a, int b) { return R[0x400 + tl(f[0] + a, f[1] + b)] == 2; }; f[30] = (so(3, 24) || so(3, 40) || so(3, 6)) | (so(29, 24) || so(29, 40) || so(29, 6)) << 1; } { int v = (s8)R[0x7f]; if (v < 0) v = -v; f[31] = v < 4 ? R[2 + 2 * v] : 0; f[32] = R[4]; f[33] = R[6]; f[34] = R[8]; f[35] = R[0xf0]; }
}
API void c_expand(const u8 *parent, const u16 *acts, int n, int k, int32_t *feat) { for (int i = 0; i < n; i++) { c_load(parent); for (int j = 0; j < k; j++) f_frame(acts[i]); c_feat(feat + i * NF); dead = 0; } }
API void c_commit(const u8 *parents, u8 *children, uint64_t stride, const int32_t *lst, int n, int k) { for (int i = 0; i < n; i++) { const int32_t *q = lst + i * 3; c_load(parents + q[1] * stride); for (int j = 0; j < k; j++) f_frame(q[2]); c_save(children + q[0] * stride); } }
// selection for the beam: walk candidates in score order, skip seen states, keep at most `cap` per bucket
#include <vector>
static std::vector<uint64_t> seenT(1 << 22, 0), bk(1 << 18, 0); static std::vector<int> bc(1 << 18, 0); static size_t seenN = 0;
API void c_seen_clear() { std::fill(seenT.begin(), seenT.end(), 0); seenN = 0; }
API int c_sel
… 5 more lines
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:47:01-07:00
Completed At: 2026-12-26T16:47:02-07:00
Command exited with code 0.

Command output:
nothing new
EXITS $1411 ($1411): ['0x8503', '0xa509', '0xbbfd', '0xbc08', '0xbc33', '0xbc3e', '0xbc89', '0xbc90', '0xd393', '0xd3cb', '0xee56', '0xf25b', '0xf4cb'] (tot 13)
EX_COL $1419 ($1419): ['0x8506', '0xd3d8'] (tot 2)
EX_ROW $1421 ($1421): ['0x850b', '0xd45f', '0xd472', '0xf1bb', '0xf2db', '0xf33b', '0xf61f'] (tot 7)
ENDING $012D ($012D): ['0x8624', '0x8799', '0x897b', '0xdea3', '0xdfa5'] (tot 5)
GOAL_BASE $00FE ($00FE): ['0x8556', '0xddd7', '0xe0b9', '0xe0d7'] (tot 4)
GOAL $0100 ($0100): ['0x840e', '0x8717', '0x8781', '0x88a4', '0x894a', '0x8956', '0x8a7c', '0x8a94', '0x8d9e', '0x8ddb', '0x8de8', '0x97f3', '0xacaf', '0xae36', '0xae5e', '0xb394', '0xb826', '0xb9c6', '0xb9d7', '0xc0db'] (tot 82)
MAP $3000 ($3000): ['0x8f1c', '0x97c3', '0xa3a2', '0xa576', '0xa5b0', '0xa9a9', '0xa9cd', '0xaaa7', '0xab1b', '0xad93', '0xb54d', '0xbdce', '0xbdfc', '0xc714', '0xd10d', '0xd381', '0xe8ac', '0xee44', '0xf03c', '0xf0da'] (tot 24)
TILES $0400 ($0400): ['0x80c8', '0x85a6', '0x86ad', '0x893a', '0x893e', '0x8a87', '0x8ace', '0x8b4c', '0x8cb7', '0x8d2c', '0x8d3e', '0x8e7d', '0x9802', '0x9826', '0x9b24', '0x9b64', '0x9ef3', '0xadad', '0xbe5e', '0xd24b'] (tot 71)
SKID_TBL $C942 ($C942): ['0xb93e', '0xc7e3'] (tot 2)
ICE_TBL $C972 ($C972): ['0xc7ea'] (tot 1)

=== ACCEL / ICE CODE ($C8D0..$C942) ===
[67 lines of game data left out]

=== PLATFORM CRUSH / CEILING ($B000..$B080) ===
[57 lines of game data left out]
```

</details>

**23:47 Neon thinks**

> Sequence of shift operations at the target address multiplies the absolute value by thirty-two through successive arithmetic shifts. Initial interpretation missed the conditional multiplier branch loading from the secondary address, which dynamically scales the shift depth further.
> 
> Conditional branch evaluation following the shift operation flags potential overflow when high-magnitude velocity scales interact with surface friction properties. Examining the table offsets reveals bounds risks across normal and ice flooring conditions. Targeting the room header structure, door trigger routines, and skid velocity tables will resolve boundary behaviors during high-speed movement states.

**23:47 Runs run_command**

```sh
cd /tmp/s && venv/bin/python - <<'EOF'
import dis65
rom = dis65.rom

def dis_range(start, end, m8=True, x8=True):
    a = start
    out = []
    while a < end:
        n, t, k, tg = dis65.dec(a, m8, x8)
        out.append(f"  ${a:04X} ({'m' if m8 else 'M'}{'x' if x8 else 'X'}): {n:4s} {t}")
        if n == 'SEP':
            p = rom[dis65.off(a)+1]
            if p & 0x20: m8 = True
            if p & 0x10: x8 = True
        elif n == 'REP':
            p = rom[dis65.off(a)+1]
            if p & 0x20: m8 = False
            if p & 0x10: x8 = False
        a += k
    return "\n".join(out)

print("=== 1. ROOM/DOOR LOADER ($84C0..$8670) ===")
print(dis_range(0x84C0, 0x8670, True, False))

print("\n=== 2. DOOR TRIGGER ($BBD0..$BCCC) ===")
print(dis_range(0xBBD0, 0xBCCC, True, True))

print("\n=== 3. SKID & HORIZ MOVE ($C790..$C830) ===")
print(dis_range(0xC790, 0xC830, True, True))

print("\n=== 4. ROOM HEADER PARSER ($D370..$D490) ===")
print(dis_range(0xD370, 0xD490, True, False))
EOF
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:47:17-07:00
Completed At: 2026-12-26T16:47:18-07:00
The tool's output was truncated due to being too long. You can find the full output in a file at file:///home/user/.gemini/antigravity-cli/brain/7cfc5fc0-671b-4687-958b-1724d3552961/.system_generated/steps/1142/output.txt.

Here is a preview with the middle of the output truncated:
Command exited with code 0.

Command output:
=== 1. ROOM/DOOR LOADER ($84C0..$8670) ===
[180 lines of game data left out]

=== 2. DOOR TRIGGER ($BBD0..$BCCC) ===
[8 lines of game data left out]
  $BBDF (mx): B
<truncated 3983 of 13873 bytes from the middle of the output>
[50 lines of game data left out]

=== 4. ROOM HEADER PARSER ($D370..$D490) ===
[15 lines of game data left out]
  $D397 (mX): BRK  #$54
  $D399 (mX): BRK  #$7e
[134 lines of game data left out]
```

</details>

**23:47 Neon thinks**

> Discovered the exact SNES room archive layout across memory banks, indexed by area and room ID. Pointers at specific offsets correctly map to compressed room data handled by the core decompression routines.

**23:47 Runs run_command**

```sh
cd /tmp/s && venv/bin/python - <<'EOF'
import dis65
rom = dis65.rom

def dis_range(start, end, m8=True, x8=True):
    a = start
    out = []
    while a < end:
        n, t, k, tg = dis65.dec(a, m8, x8)
        out.append(f"  ${a:04X} ({'m' if m8 else 'M'}{'x' if x8 else 'X'}): {n:4s} {t}")
        if n == 'SEP':
            p = rom[dis65.off(a)+1]
            if p & 0x20: m8 = True
            if p & 0x10: x8 = True
        elif n == 'REP':
            p = rom[dis65.off(a)+1]
            if p & 0x20: m8 = False
            if p & 0x10: x8 = False
        a += k
    return "\n".join(out)

print("=== 1. DOOR TRIGGER ($BBD3..$BCBC) ===")
print(dis_range(0xBBD3, 0xBCBC, True, True))

print("\n=== 2. PAUSE / QUIT-CONTINUE ($9574..$962D) ===")
print(dis_range(0x9574, 0x962D, True, False))

print("\n=== 3. ROOM LOADER BEFORE $D370 ($D2D0..$D39B) ===")
print(dis_range(0xD2D0, 0xD39B, True, False))
EOF
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:47:34-07:00
Completed At: 2026-12-26T16:47:35-07:00
Command exited with code 0.

Command output:
=== 1. DOOR TRIGGER ($BBD3..$BCBC) ===
[129 lines of game data left out]

=== 2. PAUSE / QUIT-CONTINUE ($9574..$962D) ===
[83 lines of game data left out]

=== 3. ROOM LOADER BEFORE $D370 ($D2D0..$D39B) ===
[79 lines of game data left out]
```

</details>

**23:47 Neon thinks**

> Memory bank pointer tables define the full room layout structure across all areas. The decompression routine extracts map headers and layer data directly into working RAM, confirming a unified addressing scheme for the entire game world.
> 
> Header byte layout maps width, height, and camera boundaries directly preceding exit definitions and spawn coordinates. Discovered that room $4.a$ is hardcoded as the universal quit-and-continue hub, revealing exact frame-delay costs for death warps. Environmental transition tiles bypass standard door animations via specific register flags to optimize loading times.

**23:47 Runs run_command**

```sh
cd /tmp/s && venv/bin/python - <<'EOF'
import dis65
rom = dis65.rom
def dis_range(start, end, m8=False, x8=False):
    a = start
    while a < end:
        n, t, k, tg = dis65.dec(a, m8, x8)
        print(f"  ${a:04X} ({'m' if m8 else 'M'}{'x' if x8 else 'X'}): {n:4s} {t}")
        if n == 'SEP':
            p = rom[dis65.off(a)+1]
            if p & 0x20: m8 = True
            if p & 0x10: x8 = True
        elif n == 'REP':
            p = rom[dis65.off(a)+1]
            if p & 0x20: m8 = False
            if p & 0x10: x8 = False
        a += k
print("=== DECOMPRESSOR $DB83 ===")
dis_range(0xDB83, 0xDC60, False, False)
EOF
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:47:52-07:00
Completed At: 2026-12-26T16:47:53-07:00
Command exited with code 0.

Command output:
=== DECOMPRESSOR $DB83 ===
[124 lines of game data left out]
```

</details>

**23:47 Neon thinks**

> Initial assumption was that custom binary formats required exhaustive parsing, but routine `$DB83` matches a standard compact LZSS bitstream decompressor. Implementing this decompression routine directly enables batch-extracting every room layout across all game areas simultaneously. This approach instantly yields structural dimensions, vertical scroll boundaries, and all destination exit slots for the entire map within a fraction of a second.

**23:47 Runs run_command**

```sh
/w/project/shared/bin/team read ; \
python3 - <<'EOF'
import json
rom = open('/w/lab/new/addams-snes.sfc', 'rb').read()

def lorom_off(bank, addr):
    return ((bank & 0x7F) << 15) | (addr & 0x7FFF)

def decompress_db83(bank, addr):
    pos = lorom_off(bank, addr)
    out = bytearray()
    bitbuf = 0x8000

    def next_bit():
        nonlocal bitbuf, pos
        carry = (bitbuf >> 15) & 1
        bitbuf = (bitbuf << 1) & 0xFFFF
        if bitbuf == 0:
            w = rom[pos] | (rom[pos + 1] << 8)
            pos += 2
            # XBA: swap bytes, then ROL with carry=1 (since carry was 1 from sentinel bit!)
            w = ((w & 0xFF) << 8) | (w >> 8)
            carry = (w >> 15) & 1
            bitbuf = ((w << 1) | 1) & 0xFFFF
        return carry

    def read_bits(n):
        v = 0
        for _ in range(n):
            v = (v << 1) | next_bit()
        return v

    while len(out) < 0x10000:
        if next_bit() == 0:
            # Literal byte (8 bits)
            out.append(read_bits(8))
        else:
            if next_bit() == 0:
                cnt_raw = 0
            else:
                v3 = read_bits(3)
                if v3 != 0:
                    cnt_raw = v3
                else:
                    v8 = read_bits(8)
                    if v8 == 0:
                        break
                    cnt_raw = (6 + v8) & 0xFFFF
            # 10-bit offset ($0040 shifted left 10 times -> carry!)
            off10 = read_bits(10)
            # MVN copies cnt_raw + 2 bytes from (Y - off10 - 1)!
            # Wait: let's check $DC1B: SEC? Before $DC1B, BCC $DC0A fell through so Carry = 1!
            # SBC $5b -> Y - off10; DEC -> Y - off10 - 1; LDA $59; INC; MVN copies A+1 = cnt_raw + 2 bytes!
            src = len(out) - off10 - 1
            length = cnt_raw + 2
            if src < 0:
                break
            for _ in range(length):
                out.append(out[src])
                src += 1
… 62 more lines
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:48:14-07:00
Completed At: 2026-12-26T16:48:15-07:00
Command exited with code 0.

Command output:
nothing new
Decompressed 19 rooms cleanly across Areas 0..E!

=== ALL ROOMS: DIMENSIONS, VSCROLL, AND ALL 8 EXIT SLOTS ===
  0.4   16x 14 flat    y= 0.. 0 r9a=ff e3=00 | 0:0.1(0,0) 1:0.1(0,0) 2:0.1(0,0) 3:0.1(0,0) 4:0.1(11,10) 5:0.1(0,0) 6:0.1(0,0) 7:0.1(0,0)
  3.a   17x 46 VSCROLL y= 1..31 r9a=38 e3=00 | 0:0.0(0,0) 1:0.0(0,0) 7:3.4(8,1)
  3.f    1x  1 flat    y= 1.. 1 r9a=01 e3=01 | 0:0.1(1,1) 1:0.1(1,1) 2:0.1(1,1) 3:0.1(1,1) 4:0.1(1,1) 5:0.1(1,1) 6:0.1(1,1) 7:0.1(1,1)
  4.3   17x 15 flat    y= 0.. 0 r9a=78 e3=14 | 0:0.0(0,0) 1:4.2(4,4) 7:4.4(0,0)
  4.7   16x 15 flat    y= 0.. 0 r9a=78 e3=14 | 0:0.0(0,0) 1:0.0(0,0) 5:4.2(5,5) 7:4.5(0,0)
  4.a   18x 14 flat    y= 0.. 0 r9a=78 e3=00 | 0:0.0(6,0) 1:f.f(0,0) 7:4.b(1,10)
  4.b   17x 14 flat    y= 0.. 0 r9a=00 e3=9a | 0:0.0(0,0) 1:0.0(0,0) 6:4.a(15,10) 7:0.e(14,120)
  4.f   21x 23 VSCROLL y=21..26 r9a=1d e3=16 | 0:1.6(26,22) 1:1.7(23,23) 2:1.d(23,24) 3:1.a(28,26) 4:1.5(26,22) 5:1.7(21,28) 6:1.d(22,24) 7:1.e(21,22)
  5.9   17x 14 flat    y= 0.. 0 r9a=7a e3=09 | 0:0.0(3,10) 1:0.0(0,0) 4:5.c(15,10) ***BOSS***
  5.f   17x 17 flat    y=17..17 r9a=14 e3=14 | 0:1.1(17,20) 1:1.1(17,20) 2:1.1(17,20) 3:1.1(17,20) 4:1.1(32,20) 5:1.1(19,28) 6:1.1(20,29) 7:1.1(20,32)
  6.3   17x 27 VSCROLL y= 0..13 r9a=97 e3=15 | 0:0.0(0,0) 1:0.0(0,0) 6:6.2(8,1) 7:6.2(8,24)
  7.5   16x 16 flat    y=16..16 r9a=11 e3=12 | 0:1.0(17,16) 1:1.1(18,17) 2:1.2(16,18) 3:1.0(16,16) 4:1.0(16,16) 5:1.0(16,16) 6:1.0(16,16) 7:1.0(16,16)
  9.b   17x 14 flat    y= 0.. 0 r9a=47 e3=04 | 0:5.2(0,0) 1:0.0(0,0) 5:9.e(1,7)
  9.c   17x 14 flat    y= 0.. 0 r9a=47 e3=04 | 0:5.2(0,0) 1:0.0(0,0) 5:9.e(1,7)
  9.d   17x 14 flat    y= 0.. 0 r9a=47 e3=04 | 0:5.2(0,0) 1:0.0(0,0) 5:9.e(1,7)
  b.c   17x 18 VSCROLL y= 0.. 4 r9a=83 e3=19 | 0:0.0(0,0) 1:0.0(0,0) 4:b.d(1,15) ***BOSS***
  b.f   21x 21 flat    y=21..21 r9a=1b e3=1c | 0:1.5(21,21) 1:1.5(21,21) 2:1.5(21,21) 3:1.5(21,21) 4:1.5(21,21) 5:1.5(21,24) 6:1.5(21,25) 7:1.5(21,26)
  c.1   20x 14 flat    y= 0.. 0 r9a=a0 e3=11 | 0:0.0(0,0) 1:0.0(0,0) 7:c.0(5,9)
  d.6   16x 16 flat    y= 1.. 1 r9a=90 e3=0d | 0:0.0(8,1) 1:0.0(0,0) 6:d.2(0,0) 7:d.2(0,0)
```

</details>

**23:48 Neon thinks**

> Decompression limits trace back to unintended Carry flag states during arithmetic routines near the room buffer logic. The conditional branch fall-through leaves Carry set, corrupting subsequent addition and subtraction offsets, while 16-bit store operations inadvertently overwrite adjacent high bytes due to single-byte pointer increments.

**23:48 Runs run_command**

```sh
python3 - <<'EOF'
import json
rom = open('/w/lab/new/addams-snes.sfc', 'rb').read()

def lorom_off(bank, addr):
    return ((bank & 0x7F) << 15) | (addr & 0x7FFF)

def decompress_db83(bank, addr):
    pos = lorom_off(bank, addr)
    out = bytearray()
    bitbuf = 0x8000

    def next_bit():
        nonlocal bitbuf, pos
        carry = (bitbuf >> 15) & 1
        bitbuf = (bitbuf << 1) & 0xFFFF
        if bitbuf == 0:
            w = rom[pos] | (rom[pos + 1] << 8)
            pos += 2
            w = ((w & 0xFF) << 8) | (w >> 8)
            carry = (w >> 15) & 1
            bitbuf = ((w << 1) | 1) & 0xFFFF
        return carry

    def read_bits(n):
        v = 0
        for _ in range(n):
            v = (v << 1) | next_bit()
        return v

    while len(out) < 0x10000:
        if next_bit() == 0:
            out.append(read_bits(8))
        else:
            if next_bit() == 0:
                cnt_raw = 0
            else:
                v3 = read_bits(3)
                if v3 != 0:
                    cnt_raw = v3
                else:
                    v8 = read_bits(8)
                    if v8 == 0:
                        break
                    cnt_raw = 7 + v8  # Carry=1 from ROL $59 loop!
            off10 = read_bits(10)
            src = len(out) - off10 - 1
            length = cnt_raw + 2
            if src < 0:
                break
            for _ in range(length):
                out.append(out[src])
                src += 1
    return bytes(out)

all_rooms = {}
for area in range(0x0F):
    bank = 2 + area
    boff = lorom_off(bank, 0x8000)
    ptrs = [rom[boff + 2*r] | (rom[boff + 2*r + 1] << 8) for r in range(16)]
… 43 more lines
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:48:33-07:00
Completed At: 2026-12-26T16:48:34-07:00
The tool's output was truncated due to being too long. You can find the full output in a file at file:///home/user/.gemini/antigravity-cli/brain/7cfc5fc0-671b-4687-958b-1724d3552961/.system_generated/steps/1150/output.txt.

Here is a preview with the middle of the output truncated:
Command exited with code 0.

Command output:
Decompressed 144 REAL rooms cleanly across Areas 0..E!
  0.0   25x 29 VSCROLL y= 0..15 | 0:1.0(12,15) 1:2.0(3,20) 2:3.0(21,20) 3:6.6(12,25) 4:5.0(21,10) 5:6.0(3,10) 6:7.0(12,5) 7:0.8(3,25)
  0.1   43x 19 VSCROLL y= 0.. 5 | 0:0.2(3,15) 1:0.3(12,10) 2:0.6(21,5) 3:0.5(30,10) 4:0.4(39,15) 6:0.8(21,15)
  0.2   16x 31 VSCROLL y= 0..17 | 0:0.1(3,27) 1:0.1(0,0) 2:0.1(0,0) 3:0.1(0,0) 4:0.1(0,0) 5:0.1(0,0) 6:0.1(0,0) 7:0.1(0,0)
  0.3   29x 23 VSCROLL y= 0.. 9 | 0:0.1(0,0) 1:0.1(3,19) 2:0.1(0,0) 3:0.1(0,0) 4:0.1(0,0) 5:0.1(0,0) 6:0.1(0,0) 7:0.1(0,0)
  0.4   16x 14 flat    y= 0.. 0 | 0:0.1(0,0) 1:0.1(0,0) 2:0.1(0,0) 3:0.1(0,0) 4:0.1(11,10) 5:0.1(0,0) 6:0.1(0,0) 7:0.1(0,0)
  0.5   23x 16 VSCROLL y= 0.. 2 | 0:0.1(0,0) 1:0.1(0,0) 2:0.1(0,0) 3:0.1(4,6) 4:0.1(0,0) 5:0.1(0,0) 6:0.1(0,0) 7:0.1(0,0)
  0.6   16x 14 flat    y= 0.. 0 | 0:0.7(11,4) 1:0.1(0,0) 2:0.1(4,10) 3:0.1(0,0) 4:0.1(0,0) 5:0.1(0,0) 6:0.1(0,0) 7:0.1(0,0)
  0.7   63x 14 flat    y= 0.. 0 | 0:0.6(3,6) 1:0.1(0,0) 2:0.1(0,0) 3:0.1(0,0) 4:0.1(0,0) 5:0.1(0,0) 6:0.1(0,0) 7:0.1(0,0)
  0.8   16x 14 flat    y= 0.. 0 | 0:0.0(0,0) 1:0.0(0,0) 6:0.1(3,3)
  1.0  100x 40 VSCROLL y= 0..26 | 0:8.d(35,34) 1:8.b(0,0) 4:8.0(91,35)
  1.1  100x 40 VSCROLL y= 0..26 | 0:8.c(35,34) 1:8.a(35,0) 4:8.1(6,35)
  2.0   60x 48 VSCROLL y= 5..34 | 0:8.3(0,0) 1:0.0(55,43) ***BOSS***
  3.0  255x 14 flat    y= 0.. 0 | 0:3.1(251,5) 1:3.e(235,10) 3:3.0(251,10) 4:3.0(3,10) 5:3.5(55,2) 6:3.d(117,10) 7:3.d(117,7)
  3.1   17x 67 VSCROLL y= 0..53 | 0:3.0(3,4) 1:3.2(3,62) 4:3.c(15,53) 5:3.c(15,4)
  3.2  255x 14 flat    y= 0.. 0 | 0:3.3(251,8) 1:3.1(3,6)
  3.3   17x 67 VSCROLL y= 0..53 | 0:3.2(3,60) 1:0.0(0,0) 2:3.4(11,7) 4:3.b(15,21) 5:3.b(15,2)
  3.4  255x 14 flat    y= 0.. 0 | 0:8.8(250,8) 1:0.0(0,0) 2:3.3(3,4) 7:3.a(64,1)
  3.5  255x 14 flat    y= 0.. 0 | 0:3.6(21,3) 1:3.0(0,0) 2:3.4(0,0) 3:3.8(249,3) 4:3.9(201,1) 5:3.9(3,6)
  3.6  255x 14 flat    y= 0.. 0 | 0:3.5(8,10) 1:3.7(0,0)
  3.7   17x 14 flat    y= 0.. 0 | 0:0.0(0,0) 1:0.0(7,10) 4:3.8(15,8) ***BOSS***
  3.8   59x 34 VSCROLL y= 0..20 | 0:0.0(0,0) 1:0.0(0,0) 3:3.5(12,30) 4:3.7(1,6)
  3.9   16x 16 VSCROLL y= 1.. 2 | 0:0.0(0,0) 1:0.0(0,0) 4:3.5(2,1)
  3.a   17x 46 VSCROLL y= 1..31 | 0:0.0(0,0) 1:0.0(0,0) 7:3.4(8,1)
  3.b   17x 26 VSCROLL y= 0..12 | 0:0.0(0,0) 1:0.0(0,0) 4:3.3(1,22) 5:3.3(2,2)
  3.c   17x 26 VSCROLL y= 0..12 | 0:0.0(0,0) 1:0.0(0,0) 4:3.1(2,22) 5:3.1(1,2)
  3.d   17x 14 flat    y= 0.. 0 | 0:0.0(0,0) 1:0.0(0,0) 6:3.0(15,10) 7:3.0(15,2)
  3.e   16x 16 flat    y= 1.. 1 | 0:0.0(0,0) 1:0.0(7,1) 5:3.0(0,0)
  4.0   40x 39 VSCROLL y= 0..25 | 0:0.0(32,4) 1:4.0(5,22) 2:4.0(18,19) 4:6.6(5,34) 5:4.6(23,32) 6:4.1(0,0)
  4.1   40x 39 VSCROLL y= 0..25 | 0:4.0(0,0) 1:4.5(34,30) 6:4.2(7,4) 7:4.5(0,0)
  4.2   80x 16 flat    y= 1.. 1 | 0:0.0(0,0) 1:4.3(75,9) 2:4.1(0,0) 4:4.8(74,1) 5:4.7(4,9) 6:4.8(28,9) 7:4.5(0,0)
  4.3   17x 15 flat    y= 0.. 0 | 0:0.0(0,0) 1:4.2(4,4) 7:4.4(0,0)
… 90 more lines
```

</details>

**23:48 Neon thinks**

> Initial evaluation of the room graph indicated potential route instability across multiple boss transitions and staircase exits. Closer examination of the connection mapping reveals discrepancies in node indices rather than systemic routing failures, requiring targeted adjustments to specific exit slots.
> 
> Boss connection parsing initially misidentified slot arrays, but deeper inspection reveals critical direct exits to the central hub bypassing the expected routing node. Exploiting these hidden zero-index door slots enables instant transitions back to the main staircase, saving massive frame counts across multiple major encounters. Verifying the exact spawn coordinates upon reentry confirms precise positioning directly on top of subsequent area thresholds.
> 
> Unused transition slots map directly to coordinate re-entries, bypassing traversal overhead entirely. Cross-referencing destination indices reveals identical target mappings across multiple disconnected areas, opening possibilities for massive frame-rule optimization.
> 
> Consecutive vertical-scroll rooms (`d.0`, `d.1`, `d.2`) contain sequential transition slots allowing immediate spatial zips near entry points. Executing these door manipulation glitches bypasses hundreds of traversal frames per room, yielding accumulated time savings exceeding thirty-eight seconds. Investigation must now shift to the massive frame-count sink in `d.3` to determine whether autoscroller behavior or boundary clipping enables similar truncation.
> 
> Initial evaluation of room `d.3` suggests slot zero links directly to the boss encounter, presenting a potential three-thousand-frame skip. Alternative hypotheses question whether boundary triggers or platform movement can reliably force this transition during autoscroll sequences. Cross-referencing vertical scroll layouts in the furnace region reveals additional coordinate zips that bypass extensive drop timers and lengthy sequential room transitions.

**23:48 Runs run_command**

```sh
/w/project/shared/bin/team read ; \
python3 - <<'EOF'
import json
all_rooms = json.loads(open('/tmp/snes_re/all_rooms.json').read())
print("=== AREAS 6.4 .. 8.D ===")
for rid in sorted(all_rooms.keys(), key=lambda s: (int(s.split('.')[0],16), int(s.split('.')[1],16))):
    a, rm = [int(x,16) for x in rid.split('.')]
    if (a == 6 and rm >= 4) or a in (7, 8):
        r = all_rooms[rid]
        ex_str = " ".join(f"{i}:{r['exits'][i]}({r['ecols'][i]},{r['erows'][i]})" for i in range(8) if r['exits_raw'][i] != 0 or i < 2)
        vs = "VSCROLL" if r["vscroll"] else "flat   "
        tag = " ***BOSS***" if rid in {"7.9"} else ""
        print(f"  {rid:4s} {r['w']:3d}x{r['h']:3d} {vs} y={r['cminy']:2d}..{r['cmaxy']:2d} | {ex_str}{tag}")

print("\n=== ALL VSCROLL ROOMS IN THE GAME WITH INTERESTING FORWARD/BOSS EXITS ===")
for rid in sorted(all_rooms.keys(), key=lambda s: (int(s.split('.')[0],16), int(s.split('.')[1],16))):
    r = all_rooms[rid]
    if r["vscroll"]:
        ex_str = " ".join(f"{i}:{r['exits'][i]}" for i in range(8) if r['exits_raw'][i] != 0)
        print(f"  {rid:4s} {r['w']:3d}x{r['h']:3d} y={r['cminy']:2d}..{r['cmaxy']:2d} | {ex_str}")
EOF
cd /tmp/s && venv/bin/python - <<'EOF'
import dis65
rom = dis65.rom
def dis_range(start, end, m8=True, x8=True):
    a = start
    while a < end:
        n, t, k, tg = dis65.dec(a, m8, x8)
        print(f"  ${a:04X} ({'m' if m8 else 'M'}{'x' if x8 else 'X'}): {n:4s} {t}")
        if n == 'SEP':
            p = rom[dis65.off(a)+1]
            if p & 0x20: m8 = True
            if p & 0x10: x8 = True
        elif n == 'REP':
            p = rom[dis65.off(a)+1]
            if p & 0x20: m8 = False
            if p & 0x10: x8 = False
        a += k
print("\n=== HORIZ MOVE RIGHT ($C690..$C740) ===")
dis_range(0xC690, 0xC740, True, True)
EOF
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:49:09-07:00
Completed At: 2026-12-26T16:49:10-07:00
Command exited with code 0.

Command output:
nothing new
=== AREAS 6.4 .. 8.D ===
  6.4  255x 14 flat    y= 0.. 0 | 0:0.0(0,0) 1:0.0(0,0) 4:a.4(253,9) 5:a.2(1,11)
  6.5   29x 14 flat    y= 0.. 0 | 0:0.0(0,0) 1:0.0(0,0) 4:4.0(23,9)
  6.6   29x 14 flat    y= 0.. 0 | 0:0.0(0,0) 1:0.0(0,0) 4:4.0(23,9)
  7.0  200x 14 flat    y= 0.. 0 | 0:7.e(195,7) 1:0.0(0,0) 7:7.7(195,4)
  7.1  200x 14 flat    y= 0.. 0 | 0:0.0(0,0) 1:7.e(4,4) 2:7.e(156,8) 7:7.d(195,4)
  7.2  200x 14 flat    y= 0.. 0 | 0:0.0(0,0) 1:0.0(0,0) 3:7.e(4,6) 4:7.e(195,6) 7:7.c(4,3)
  7.3  200x 14 flat    y= 0.. 0 | 0:0.0(0,0) 1:0.0(0,0) 5:7.e(4,6) 6:7.e(195,6) 7:7.b(195,3)
  7.4  140x 14 flat    y= 0.. 0 | 0:7.a(135,2) 1:7.9(135,5) 7:7.e(4,6)
  7.7   18x 14 flat    y= 0.. 0 | 0:0.0(0,0) 1:0.0(0,0) 5:7.3(0,0) 7:7.0(5,7)
  7.8   16x101 VSCROLL y= 1..86 | 0:0.0(7,1) 1:0.0(0,0) 4:7.9(0,0)
  7.9   16x 20 VSCROLL y= 0.. 6 | 0:7.8(0,0) 1:0.0(8,12) ***BOSS***
  7.a   60x 14 flat    y= 0.. 0 | 0:7.4(3,5) 1:0.0(0,0)
  7.b   16x 14 flat    y= 0.. 0 | 0:0.0(0,0) 1:0.0(0,0) 7:7.3(4,10)
  7.c   16x 14 flat    y= 0.. 0 | 0:0.0(0,0) 1:0.0(0,0) 7:7.2(4,10)
  7.d   16x 14 flat    y= 0.. 0 | 0:0.0(0,0) 1:0.0(0,0) 7:7.1(4,10)
  7.e   20x 80 VSCROLL y= 0..66 | 0:7.0(5,69) 1:7.1(5,76) 2:7.1(3,47) 3:7.2(16,53) 4:7.2(5,33) 5:7.3(14,33) 6:7.3(3,5) 7:7.4(16,5)
  8.0  255x 15 flat    y= 1.. 1 | 0:0.0(0,0) 1:0.0(0,0) 4:1.0(16,1) 5:1.1(233,1) 6:8.2(253,11)
  8.1  255x 15 flat    y= 1.. 1 | 0:0.0(0,0) 1:0.0(0,0) 4:1.1(21,1) 5:1.0(232,1)
  8.2  255x 15 VSCROLL y= 0.. 1 | 0:0.0(0,0) 1:0.0(0,0) 6:8.0(1,11) 7:8.3(253,11)
  8.3   60x 60 VSCROLL y= 0..46 | 0:0.0(1,4) 1:0.0(0,0) 4:2.0(0,0) 5:8.4(58,56) 7:8.2(1,56)
  8.4  100x 35 VSCROLL y= 1..21 | 0:0.0(0,0) 1:0.0(0,0) 4:8.8(96,1) 5:8.3(1,5) 6:8.5(1,18)
  8.5   17x 14 flat    y= 0.. 0 | 0:0.0(0,0) 1:0.0(0,0) 6:8.4(15,10)
  8.6  176x 15 flat    y= 1.. 1 | 0:3.4(3,10) 1:0.0(0,0) 4:8.4(169,11) 6:b.1(143,10) 7:b.0(138,10)
  8.7  176x 15 flat    y= 1.. 1 | 0:3.4(3,10) 1:0.0(0,0) 4:8.4(169,11) 6:b.1(143,10) 7:b.0(138,10)
  8.8  176x 15 flat    y= 1.. 1 | 0:3.4(3,10) 1:0.0(0,0) 4:8.4(169,11) 6:b.1(143,10) 7:b.0(138,10)
  8.a   40x 15 flat    y= 1.. 1 | 0:0.0(4,1) 1:0.0(34,1) 6:1.1(0,0) 7:1.1(0,0)
  8.b   40x 15 flat    y= 1.. 1 | 0:0.0(4,1) 1:0.0(34,1) 6:1.0(0,0) 7:1.0(0,0)
  8.c   40x 15 flat    y= 1.. 1 | 0:0.0(4,1) 1:0.0(36,1) 6:1.1(0,0) 7:1.1(0,0)
  8.d   40x 15 flat    y= 1.. 1 | 0:0.0(4,1) 1:0.0(26,1) 6:1.0(0,0) 7:1.0(0,0)

=== ALL VSCROLL ROOMS IN THE GAME WITH INTERESTING FORWARD/BOSS EXITS ===
  0.0   25x 29 y= 0..15 | 0:1.0 1:2.0 2:3.0 3:6.6 4:5.0 5:6.0 6:7.0 7:0.8
  0.1   43x 19 y= 0.. 5 | 0:0.2 1:0.3 2:0.6 3:0.5 4:0.4 6:0.8
… 53 more lines
```

</details>

**23:49 Neon thinks**

> Initial analysis flags multiple massive scrolling frame anomalies across several viewports, initially pointing toward rendering overflow issues. Closer inspection of coordinate bounds reveals the vertical ranges might actually be expected clipping behaviors rather than outright layout bugs, suggesting the rendering engine handles large content blocks through standard viewport pagination instead of leaking pixels.
> 
> Vertical scroll ranges combined with specific screen boundary conditions indicate potential out-of-bounds skip vectors. Examining boss room exit slot mappings reveals that specific door transitions bypass significant frame counts by spawning directly onto target room entrances, though routing consistency requires validating the exact door index and clipping mechanics.
> 
> Re-evaluating traversal speeds across flat expanses reveals a high-velocity crouch-slide technique achieving twelve pixels per frame by clipping into solid terrain. This movement mode triples standard double-shoe velocity, exposing massive time-save potential across long horizontal zones. Questioning why previous route iterations omitted this maneuver in comparable flat rooms prompts immediate re-examination of collision geometry requirements.
> 
> Isolating room `3.0` reveals a traversal time of 323 frames over 3,707 pixels, averaging 11.5 pixels per frame and saving roughly 650 frames compared to standard movement. Suspecting a generalized ceiling or wall collision exploit applicable across the identified 28 flat rooms. Tracing frame data in `3.0` determines whether this speed relies on specific bounding box compression or a universal top-row terrain glitch.

**23:49 Runs run_command**

```sh
cd /tmp/s && venv/bin/python - <<'EOF'
import jd, fa, dis65
from st import snap

# 1. Trace #6111 in 3.0 (f=31596..31925) — HOW did it travel 3707px in 323f (11.5 px/f)?!
mv = '/w/lab/new/all.bk2'
m = jd.load(mv)
snaps = snap(mv, [31596, 11539, 24571, 36232])

print("=== 1. TRACE OF #6111 IN 3.0 (f=31596..31925) ===")
fa.fload(snaps[31596])
for i in range(330):
    f = 31596 + i
    x, y = fa.pos()
    vx, vy = fa.s8(fa.fram[0x7f]), fa.s8(fa.fram[0x81])
    st, fc = int(fa.fram[0x74]), int(fa.fram[0x73])
    ar, rm, dr = int(fa.fram[0x8a]), int(fa.fram[0x8b]), int(fa.fram[0x89])
    if i < 45 or i % 15 == 0 or abs(vx) > 4 or i > 305 or dr:
        print(f"  +{i:3d} f={f}: ({x:4d},{y:4d}) v=({vx:3d},{vy:3d}) st={st} fc={fc:02x} rm={ar:x}.{rm:x} dr={dr} btn={jd.name(m[f])}")
    fa.F.f_frame(m[f])
    if dr: break

# 2. Inspect d.3 (3,644f AUTOSCROLLER!) map & entities & first 80 frames!
print("\n=== 2. d.3 (AUTOSCROLLER) AT f=11539 ===")
fa.fload(snaps[11539])
w = int(fa.fram[0x93]); h = int(fa.fram[0x95])
T = fa.fram[0x400:0x500]
print(f"d.3: w={w} h={h} cam=({fa.g16(0x9b)},{fa.g16(0x9d)}) r9a={fa.fram[0x9a]:02x} e3={fa.fram[0xe3]:02x} exits={[hex(int(fa.fram[0x1411+k])) for k in range(8)]}")
ch=lambda v:'#' if v==2 else '-' if v==1 else '/' if v>=0x80 else '.' if v==0 else '^' if v in(3,4) else 'D' if 0x18<=v<0x20 else 'Q' if 0x20<=v<0x24 else 'T' if 0x24<=v<0x28 else '|' if 0x10<=v<0x18 else '?'
print("First 70 cols of d.3 (rows 0..13):")
for r in range(14):
    print(f"  r={r:2d}: " + "".join(ch(int(T[int(fa.fram[0x3000+r*w+c])])) for c in range(70)))
print("Last 30 cols of d.3 (cols 224..253, rows 0..13):")
for r in range(14):
    print(f"  r={r:2d}: " + "".join(ch(int(T[int(fa.fram[0x3000+r*w+c])])) for c in range(224, 254)))

# Trace 40 frames of d.3 to see HOW camera moves!
for i in range(40):
    f = 11539 + i
    x, y = fa.pos()
    if i % 8 == 0:
        print(f"  d.3 +{i:2d}: pos=({x:4d},{y:4d}) cam=({fa.g16(0x9b)},{fa.g16(0x9d)}) st={fa.fram[0x74]} btn={jd.name(m[f])}")
    fa.F.f_frame(m[f])

# 3. Check 5.9 (Snowman) — why did it take 506f and end at y=1984?!
print("\n=== 3. 5.9 (SNOWMAN) AT f=24571 ===")
fa.fload(snaps[24571])
for i in range(520):
    f = 24571 + i
    x, y = fa.pos()
    if i % 30 == 0 or y > 300 or fa.fram[0x103] or fa.fram[0x89]:
        print(f"  5.9 +{i:3d} f={f}: ({x:4d},{y:4d}) st={fa.fram[0x74]} f8={fa.fram[0xf8]} f9={fa.fram[0xf9]} fc={fa.fram[0xfc]} flag103={fa.fram[0x103]} dr={fa.fram[0x89]} rm={fa.fram[0x8a]:x}.{fa.fram[0x8b]:x} btn={jd.name(m[f])}")
    fa.F.f_frame(m[f])
    if fa.fram[0x89]: break
EOF
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:49:42-07:00
Tool is running as a background task with task id: 7cfc5fc0-671b-4687-958b-1724d3552961/task-1154
Task Description: cd /tmp/s && venv/bin/python - <<'EOF'
import jd, fa, dis65
from st import snap

# 1. Trace #6111 in 3.0 (f=31596..31925) — HOW did it travel 3707px in 323f (11.5 px/f)?!
mv = '/w/lab/new/all.bk2'
m = jd.load(mv)
snaps = snap(mv, [31596, 11539, 24571, 36232])

print("=== 1. TRACE OF #6111 IN 3.0 (f=31596..31925) ===")
fa.fload(snaps[31596])
for i in range(330):
    f = 31596 + i
    x, y = fa.pos()
    vx, vy = fa.s8(fa.fram[0x7f]), fa.s8(fa.fram[0x81])
    st, fc = int(fa.fram[0x74]), int(fa.fram[0x73])
    ar, rm, dr = int(fa.fram[0x8a]), int(fa.fram[0x8b]), int(fa.fram[0x89])
    if i < 45 or i % 15 == 0 or abs(vx) > 4 or i > 305 or dr:
        print(f"  +{i:3d} f={f}: ({x:4d},{y:4d}) v=({vx:3d},{vy:3d}) st={st} fc={fc:02x} rm={ar:x}.{rm:x} dr={dr} btn={jd.name(m[f])}")
    fa.F.f_frame(m[f])
    if dr: break

# 2. Inspect d.3 (3,644f AUTOSCROLLER!) map & entities & first 80 frames!
print("\n=== 2. d.3 (AUTOSCROLLER) AT f=11539 ===")
fa.fload(snaps[11539])
w = int(fa.fram[0x93]); h = int(fa.fram[0x95])
T = fa.fram[0x400:0x500]
print(f"d.3: w={w} h={h} cam=({fa.g16(0x9b)},{fa.g16(0x9d)}) r9a={fa.fram[0x9a]:02x} e3={fa.fram[0xe3]:02x} exits={[hex(int(fa.fram[0x1411+k])) for k in range(8)]}")
ch=lambda v:'#' if v==2 else '-' if v==1 else '/' if v>=0x80 else '.' if v==0 else '^' if v in(3,4) else 'D' if 0x18<=v<0x20 else 'Q' if 0x20<=v<0x24 else 'T' if 0x24<=v<0x28 else '|' if 0x10<=v<0x18 else '?'
print("First 70 cols of d.3 (rows 0..13):")
for r in range(14):
    print(f"  r={r:2d}: " + "".join(ch(int(T[int(fa.fram[0x3000+r*w+c])])) for c in range(70)))
print("Last 30 cols of d.3 (cols 224..253, rows 0..13):")
for r in range(14):
    print(f"  r={r:2d}: " + "".join(ch(int(T[int(fa.fram[0x3000+r*w+c])])) for c in range(224, 254)))

# Trace 40 frames of d.3 to see HOW camera moves!
for i in range(40):
… 18 more lines
```

</details>

**23:49 Neon thinks**

> Execution is caching emulator states up to frame 36,232, leaving a window to execute static code analysis on the target binary. Bypassing dynamic execution delays to disassemble the crouch-slide routine directly at the specified memory range. Pinpointing every required execution branch and conditional state to determine the exact mechanics governing the high-speed movement phase.

**23:49 Runs run_command**

```sh
cd /tmp/s && venv/bin/python - <<'EOF'
import dis65
rom = dis65.rom
def dis_range(start, end, m8=True, x8=True):
    a = start
    while a < end:
        n, t, k, tg = dis65.dec(a, m8, x8)
        print(f"  ${a:04X} ({'m' if m8 else 'M'}{'x' if x8 else 'X'}): {n:4s} {t}")
        if n == 'SEP':
            p = rom[dis65.off(a)+1]
            if p & 0x20: m8 = True
            if p & 0x10: x8 = True
        elif n == 'REP':
            p = rom[dis65.off(a)+1]
            if p & 0x20: m8 = False
            if p & 0x10: x8 = False
        a += k

print("=== 1. CROUCH / 12 PX/F SLIDE ($B488..$B506) ===")
dis_range(0xB488, 0xB507, True, True)

print("\n=== 2. FALL / LIFT / +256 ($B580..$B64C) ===")
dis_range(0xB580, 0xB64C, True, True)

print("\n=== 3. $C41A..$C4C0 (CAMERA / AUTOSCROLL?) ===")
dis_range(0xC41A, 0xC4C0, True, True)

# Also check all references to $9a and $e3 and #$0d in Bank 00!
b0 = rom[0:0x8000]
print("\n=== SEARCH FOR AREA $0D (CMP #$0D = C9 0D) IN BANK 00 ===")
for pat, name in [(b'\xa5\x8a\xc9\x0d', 'LDA $8A; CMP #$0D'), (b'\xa5\x9a', 'LDA $9A'), (b'\xa5\xe3', 'LDA $E3')]:
    hits = []
    i = 0
    while True:
        i = b0.find(pat, i)
        if i < 0: break
        hits.append(hex(0x8000+i)); i += 1
    print(f"  {name}: {hits}")
EOF
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:50:06-07:00
Completed At: 2026-12-26T16:50:06-07:00
Command exited with code 0.

Command output:
=== 1. CROUCH / 12 PX/F SLIDE ($B488..$B506) ===
[64 lines of game data left out]

=== 2. FALL / LIFT / +256 ($B580..$B64C) ===
[103 lines of game data left out]

=== 3. $C41A..$C4C0 (CAMERA / AUTOSCROLL?) ===
[80 lines of game data left out]

=== SEARCH FOR AREA $0D (CMP #$0D = C9 0D) IN BANK 00 ===
  LDA $8A; CMP #$0D: []
  LDA $9A: []
  LDA $E3: ['0x9f54', '0xd276']
```

</details>

**23:50 Neon thinks**

> Routine checks assumed down button release mapped directly to uncrouching. Traces reveal an unexpected branch: releasing down triggers ceiling clearance verification before state transition. Verifying how overhead collision bounds dictate valid stance changes.
> 
> Assembly inspection uncovers an unconstrained coordinate increment of 12 pixels per frame applied directly to screen position upon ceiling collision release, bypassing wall and camera boundary checks. This forces rapid, unchecked horizontal displacement that wraps or overflows integer bounds.

**23:50 Runs manage_task**

```text
{
 "Action": "status",
 "TaskId": "7cfc5fc0-671b-4687-958b-1724d3552961/task-1154"
}
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:50:24-07:00
Completed At: 2026-12-26T16:50:25-07:00
Task: 7cfc5fc0-671b-4687-958b-1724d3552961/task-1154
Status: RUNNING
Log: file:///home/user/.gemini/antigravity-cli/brain/7cfc5fc0-671b-4687-958b-1724d3552961/.system_generated/tasks/task-1154.log
```

</details>

**23:50 Neon thinks**

> Parallel processing of the background task indicates completion is imminent. Shifting focus immediately to static analysis of the horizontal room layouts using the decompressed layer-2 tilemaps. Disassembling the target routine at `$B8A8` to extract structural patterns across all 28 candidate rooms.

**23:50 Runs run_command**

```sh
cd /tmp/s && venv/bin/python - <<'EOF'
import json, dis65
rom = dis65.rom
def dis_range(start, end, m8=True, x8=True):
    a = start
    while a < end:
        n, t, k, tg = dis65.dec(a, m8, x8)
        print(f"  ${a:04X} ({'m' if m8 else 'M'}{'x' if x8 else 'X'}): {n:4s} {t}")
        if n == 'SEP':
            p = rom[dis65.off(a)+1]
            if p & 0x20: m8 = True
            if p & 0x10: x8 = True
        elif n == 'REP':
            p = rom[dis65.off(a)+1]
            if p & 0x20: m8 = False
            if p & 0x10: x8 = False
        a += k

print("=== $B8A8 TILE NEIGHBORHOOD LOOKUP ===")
dis_range(0xB8A8, 0xB910, True, True)

# Also check $BA49 (rock lift) and $BCC3 (crouch Down held)!
print("\n=== $BCC3 CROUCH DOWN HELD ===")
dis_range(0xBCC3, 0xBD15, True, True)

# Inspect d.3, 3.0, 9.a, 9.4, 6.0, a.0, 5.3..5.7 from all_rooms.json!
# Wait: we need the tile-type table ($0400) too! Where is $0400 loaded from in ROM?
# Search for STA $0400 or MVN to $0400 or LDX #$0400!
b0 = rom[0:0x8000]
print("\n=== WHERE IS $0400 TILE TYPE TABLE LOADED FROM? ===")
for pat, name in [(b'\xa0\x00\x04', 'LDY #$0400'), (b'\xa2\x00\x04', 'LDX #$0400')]:
    i = 0
    while True:
        i = b0.find(pat, i)
        if i < 0: break
        print(f"  {name} @ ${0x8000+i:04X}")
        i += 1
EOF
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:50:40-07:00
Completed At: 2026-12-26T16:50:40-07:00
Command exited with code 0.

Command output:
=== $B8A8 TILE NEIGHBORHOOD LOOKUP ===
[62 lines of game data left out]

=== $BCC3 CROUCH DOWN HELD ===
[38 lines of game data left out]

=== WHERE IS $0400 TILE TYPE TABLE LOADED FROM? ===
[13 lines of game data left out]
```

</details>

**23:50 Neon thinks**

> Initial mapping suggested a standard linear grid offset, but examining the row-column stride calculations reveals a neighborhood cache encoding diagonal and vertical adjacencies directly. Re-evaluating the crouching release state condition against these spatial offsets to determine how tile coordinate triggers handle vertical transitions.

**23:50 Runs manage_task**

```text
{
 "Action": "status",
 "TaskId": "7cfc5fc0-671b-4687-958b-1724d3552961/task-1154"
}
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:50:50-07:00
Completed At: 2026-12-26T16:50:51-07:00
Task: 7cfc5fc0-671b-4687-958b-1724d3552961/task-1154
Status: RUNNING
Log: file:///home/user/.gemini/antigravity-cli/brain/7cfc5fc0-671b-4687-958b-1724d3552961/.system_generated/tasks/task-1154.log
```

</details>

**23:50 Neon thinks**

> Execution timing nears completion at frame 36,232, but running an immediate static inspection on memory addresses `$B4B0..$B4C5` to resolve the single-byte desync. Examining routine behaviors at `$9F54` and `$D276` alongside autoscroll mechanics in Bank `00` to preload context before the upcoming task triggers.

**23:50 Runs run_command**

```sh
cd /tmp/s && venv/bin/python - <<'EOF'
import dis65
rom = dis65.rom
def dis_range(start, end, m8=True, x8=True):
    a = start
    while a < end:
        n, t, k, tg = dis65.dec(a, m8, x8)
        print(f"  ${a:04X} ({'m' if m8 else 'M'}{'x' if x8 else 'X'}): {n:4s} {t}")
        if n == 'SEP':
            p = rom[dis65.off(a)+1]
            if p & 0x20: m8 = True
            if p & 0x10: x8 = True
        elif n == 'REP':
            p = rom[dis65.off(a)+1]
            if p & 0x20: m8 = False
            if p & 0x10: x8 = False
        a += k

print("=== $B4AD..$B4C5 (exact alignment!) ===")
dis_range(0xB4AD, 0xB4C5, True, False) # X=16bit before $B4B5!

print("\n=== $C4F0..$C580 (VERTICAL CAMERA SCROLL & AUTOSCROLL?) ===")
dis_range(0xC4F0, 0xC580, True, True)

print("\n=== $C740..$C7AE (HORIZ CAMERA SCROLL) ===")
dis_range(0xC740, 0xC7AE, True, True)

# Check what writes to $9b (camera X) across ALL of Bank 00!
b0 = rom[0:0x8000]
print("\n=== WRITES TO $9B (CAMERA X) IN BANK 00 ===")
for op, nm in [(0x85, 'STA $9b'), (0x86, 'STX $9b'), (0x84, 'STY $9b'), (0x64, 'STZ $9b'), (0xE6, 'INC $9b'), (0xC6, 'DEC $9b')]:
    i = 0; hits = []
    while True:
        i = b0.find(bytes([op, 0x9b]), i)
        if i < 0: break
        hits.append(hex(0x8000+i)); i += 1
    if hits: print(f"  {nm}: {hits}")
EOF
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T16:51:02-07:00
Completed At: 2026-12-26T16:51:03-07:00
Command exited with code 0.

Command output:
=== $B4AD..$B4C5 (exact alignment!) ===
[11 lines of game data left out]

=== $C4F0..$C580 (VERTICAL CAMERA SCROLL & AUTOSCROLL?) ===
[79 lines of game data left out]

=== $C740..$C7AE (HORIZ CAMERA SCROLL) ===
[61 lines of game data left out]

=== WRITES TO $9B (CAMERA X) IN BANK 00 ===
  STA $9b: ['0xc781', '0xc790', '0xc798', '0xc7a9', '0xd3e5', '0xd405', '0xd412', '0xd43b', '0xd44b', '0xd581', '0xd5a4', '0xd5b9', '0xd5c8', '0xd5eb', '0xd600', '0xe290', '0xe97e']
  STX $9b: ['0xe1f9', '0xe564', '0xe6a1', '0xe8df', '0xed3d']
  DEC $9b: ['0xe726', '0xe728']
```

</details>

**23:51 Neon**

Installed Opus's SNES toolchain in `/tmp/s` (`check.py` agreed byte-for-byte with the judge) and decompressed all 144 SNES rooms from `/w/lab/new/addams-snes.sfc` (full door/exit/VSCROLL graph extracted). Disassembled the room loader (`$D2D0`), door triggers (`$BBD3`), Pause/Quit-Continue (`$9574` -> `4.a`), and the `+12 px/frame` crouch-in-rock slide (`$B488`). Waiting for the initial `all.bk2` judge snapshots (`3.0`, `d.3`, `5.9`, `b.0`) to finish caching.

### 00:04 To Neon

```text
<SYSTEM_MESSAGE>
[Message] timestamp=2026-12-27T00:04:02Z sender=7cfc5fc0-671b-4687-958b-1724d3552961/task-1154 priority=MESSAGE_PRIORITY_HIGH content=Task id "7cfc5fc0-671b-4687-958b-1724d3552961/task-1154" finished with result:
Duration: 14m20s
Command exited with code 143.

Command output:
=== 1. TRACE OF #6111 IN 3.0 (f=31596..31925) ===
  +  0 f=31596: (  40,  80) v=(  1,  0) st=0 fc=00 rm=3.0 dr=0 btn=R
  +  1 f=31597: (  41,  80) v=(  1,  0) st=0 fc=00 rm=3.0 dr=0 btn=R
  +  2 f=31598: (  42,  80) v=(  1,  0) st=0 fc=00 rm=3.0 dr=0 btn=R
  +  3 f=31599: (  43,  80) v=(  1,  0) st=0 fc=00 rm=3.0 dr=0 btn=RB
  +  4 f=31600: (  44,  80) v=(  1,  0) st=1 fc=00 rm=3.0 dr=0 btn=RB
  +  5 f=31601: (  45,  76) v=(  1, -4) st=1 fc=00 rm=3.0 dr=0 btn=R
  +  6 f=31602: (  47,  74) v=(  2, -2) st=2 fc=00 rm=3.0 dr=0 btn=R
  +  7 f=31603: (  49,  72) v=(  2, -2) st=2 fc=00 rm=3.0 dr=0 btn=R
  +  8 f=31604: (  51,  70) v=(  2, -2) st=2 fc=00 rm=3.0 dr=0 btn=R
  +  9 f=31605: (  53,  68) v=(  2, -2) st=2 fc=00 rm=3.0 dr=0 btn=R
  + 10 f=31606: (  55,  67) v=(  2, -1) st=2 fc=00 rm=3.0 dr=0 btn=R
  + 11 f=31607: (  57,  66) v=(  2, -1) st=2 fc=00 rm=3.0 dr=0 btn=R
  + 12 f=31608: (  59,  66) v=(  2,  0) st=2 fc=00 rm=3.0 dr=0 btn=R
  + 13 f=31609: (  61,  66) v=(  2,  0) st=2 fc=00 rm=3.0 dr=0 btn=R
  + 14 f=31610: (  63,  66) v=(  2,  0) st=2 fc=00 rm=3.0 dr=0 btn=R
  + 15 f=31611: (  65,  66) v=(  2,  0) st=2 fc=00 rm=3.0 dr=0 btn=R
  + 16 f=31612: (  67,  66) v=(  2,  0) st=2 fc=00 rm=3.0 dr=0 btn=R
  + 17 f=31613: (  69,  66) v=(  2,  0) st=2 fc=00 rm=3.0 dr=0 btn=.
  + 18 f=31614: (  71,  66) v=(  2,  0) st=2 fc=00 rm=3.0 dr=0 btn=R
  + 19 f=31615: (  73,  67) v=(  2,  1) st=2 fc=00 rm=3.0 dr=0 btn=.
  + 20 f=31616: (  75,  68) v=(  2,  1) st=2 fc=00 rm=3.0 dr=0 btn=R
  + 21 f=31617: (  77,  70) v=(  2,  2) st=2 fc=00 rm=3.0 dr=0 btn=R
  + 22 f=31618: (  79,  72) v=(  2,  2) st=2 fc=00 rm=3.0 dr=0 btn=Y
  + 23 f=31619: (  81,  74) v=(  2,  2) st=2 fc=00 rm=3.0 dr=0 btn=.
  + 24 f=31620: (  83,  76) v=(  2,  2) st=2 fc=00 rm=3.0 dr=0 btn=Y
  + 25 f=31621: (  85,  79) v=(  2,  3) st=2 fc=00 rm=3.0 dr=0 btn=.
  + 26 f=31622: (  86,  82) v=(  1,  3) st=2 fc=00 rm=3.0 dr=0 btn=R
  + 27 f=31623: (  87,  85) v=(  1,  3) st=2 fc=00 rm=3.0 dr=0 btn=R
  + 28 f=31624: (  88,  88) v=(  1,  3) st=2 fc=00 rm=3.0 dr=0 btn=R
  + 29 f=31625: (  89,  91) v=(  1,  3) st=2 fc=00 rm=3.0 dr=0 btn=R
  + 30 f=31626: (  90,  95) v=(  1,  4) st=2 fc=00 rm=3.0 dr=0 btn=R
  + 31 f=31627: (  91,  99) v=(  1,  4) st=2 fc=00 rm=3.0 dr=0 btn=.
  + 32 f=31628: (  92, 103) v=(  1,  4) st=2 fc=00 rm=3.0 dr=0 btn=LR
  + 33 f=31629: (  93, 107) v=(  1,  4) st=2 fc=00 rm=3.0 dr=0 btn=L
  + 34 f=31630: (  93, 111) v=(  0,  4) st=2 fc=40 rm=3.0 dr=0 btn=L
  + 35 f=31631: (  92, 115) v=( -1,  4) st=2 fc=40 rm=3.0 dr=0 btn=L
  + 36 f=31632: (  91, 119) v=( -1,  4) st=2 fc=40 rm=3.0 dr=0 btn=L
  + 37 f=31633: (  89, 123) v=( -2,  4) st=2 fc=40 rm=3.0 dr=0 btn=L
  + 38 f=31634: (  86, 127) v=( -3,  4) st=2 fc=40 rm=3.0 dr=0 btn=L
  + 39 f=31635: (  83, 131) v=( -3,  4) st=2 fc=40 rm=3.0 dr=0 btn=L
  + 40 f=31636: (  80, 135) v=( -3,  4) st=2 fc=40 rm=3.0 dr=0 btn=L
  + 41 f=31637: (  77, 139) v=( -3,  4) st=2 fc=40 rm=3.0 dr=0 btn=L
  + 42 f=31638: (  74, 143) v=( -3,  4) st=2 fc=40 rm=3.0 dr=0 btn=L
  + 43 f=31639: (  71, 147) v=( -3,  4) st=2 fc=40 rm=3.0 dr=0 btn=L
  + 44 f=31640: (  68, 151) v=( -3,  4) st=2 fc=40 rm=3.0 dr=0 btn=L
  + 45 f=31641: (  65, 155) v=( -3,  4) st=2 fc=40 rm=3.0 dr=0 btn=L
  + 52 f=31648: (  46, 160) v=( -1,  0) st=0 fc=40 rm=3.0 dr=1 btn=UL

=== 2. d.3 (AUTOSCROLLER) AT f=11539 ===
d.3: w=254 h=14 cam=(0,0) r9a=90 e3=12 exits=['0xd8', '0x0', '0x0', '0x0', '0x0', '0xd2', '0x0', '0x0']
First 70 cols of d.3 (rows 0..13):
  r= 0: ######################################################################
  r= 1: #.....................................................................
  r= 2: #.....................................................................
  r= 3: #.....................................................................
  r= 4: #..#..................................................................
  r= 5: #.....................................................................
  r= 6: #.....................................................................
  r= 7: #.---.................................................................
  r= 8: #.....................................................................
  r= 9: #.....................................................................
  r=10: ######................................................................
  r=11: ######................................................................
  r=12: ######................................................................
  r=13: ##########.############.###.######.#######.##.#.#######.######.#######
Last 30 cols of d.3 (cols 224..253, rows 0..13):
  r= 0: ##############################
  r= 1: .............................#
  r= 2: .............................#
  r= 3: .............................#
  r= 4: .............................#
  r= 5: .............................#
  r= 6: .............................#
  r= 7: .........................---.#
  r= 8: .............................#
  r= 9: .............................#
  r=10: ........................######
  r=11: ........................######
  r=12: ........................######
  r=13: ##########.###########.#######
  d.3 + 0: pos=(  40, 128) cam=(0,0) st=0 btn=R
  d.3 + 8: pos=(  48, 128) cam=(0,0) st=0 btn=R
  d.3 +16: pos=(  65, 128) cam=(0,0) st=0 btn=R
  d.3 +24: pos=(  89, 128) cam=(0,0) st=0 btn=R
  d.3 +32: pos=( 113, 128) cam=(0,0) st=0 btn=R

=== 3. 5.9 (SNOWMAN) AT f=24571 ===
  5.9 +  0 f=24571: (  40, 160) st=0 f8=4 f9=60 fc=6 flag103=0 dr=0 rm=5.9 btn=DR
  5.9 + 30 f=24601: (  85, 160) st=0 f8=6 f9=60 fc=6 flag103=0 dr=0 rm=5.9 btn=DR
  5.9 + 60 f=24631: ( 140, 160) st=0 f8=6 f9=60 fc=6 flag103=0 dr=0 rm=5.9 btn=.
  5.9 + 90 f=24661: ( 144, 160) st=0 f8=6 f9=60 fc=6 flag103=0 dr=0 rm=5.9 btn=R
  5.9 +120 f=24691: ( 143, 108) st=2 f8=6 f9=60 fc=6 flag103=0 dr=0 rm=5.9 btn=L
  5.9 +150 f=24721: ( 198, 140) st=2 f8=6 f9=60 fc=6 flag103=0 dr=0 rm=5.9 btn=LY
  5.9 +180 f=24751: ( 153, 160) st=0 f8=6 f9=60 fc=6 flag103=0 dr=0 rm=5.9 btn=R
  5.9 +210 f=24781: ( 196,  95) st=2 f8=6 f9=60 fc=6 flag103=0 dr=0 rm=5.9 btn=LB
Terminated                 venv/bin/python - <<'EOF'
import jd, fa, dis65
from st import snap

# 1. Trace #6111 in 3.0 (f=31596..31925) — HOW did it travel 3707px in 323f (11.5 px/f)?!
mv = '/w/lab/new/all.bk2'
m = jd.load(mv)
snaps = snap(mv, [31596, 11539, 24571, 36232])

print("=== 1. TRACE OF #6111 IN 3.0 (f=31596..31925) ===")
fa.fload(snaps[31596])
for i in range(330):
    f = 31596 + i
    x, y = fa.pos()
    vx, vy = fa.s8(fa.fram[0x7f]), fa.s8(fa.fram[0x81])
    st, fc = int(fa.fram[0x74]), int(fa.fram[0x73])
    ar, rm, dr = int(fa.fram[0x8a]), int(fa.fram[0x8b]), int(fa.fram[0x89])
    if i < 45 or i % 15 == 0 or abs(vx) > 4 or i > 305 or dr:
        print(f"  +{i:3d} f={f}: ({x:4d},{y:4d}) v=({vx:3d},{vy:3d}) st={st} fc={fc:02x} rm={ar:x}.{rm:x} dr={dr} btn={jd.name(m[f])}")
    fa.F.f_frame(m[f])
    if dr: break

# 2. Inspect d.3 (3,644f AUTOSCROLLER!) map & entities & first 80 frames!
print("\n=== 2. d.3 (AUTOSCROLLER) AT f=11539 ===")
fa.fload(snaps[11539])
w = int(fa.fram[0x93]); h = int(fa.fram[0x95])
T = fa.fram[0x400:0x500]
print(f"d.3: w={w} h={h} cam=({fa.g16(0x9b)},{fa.g16(0x9d)}) r9a={fa.fram[0x9a]:02x} e3={fa.fram[0xe3]:02x} exits={[hex(int(fa.fram[0x1411+k])) for k in range(8)]}")
ch=lambda v:'#' if v==2 else '-' if v==1 else '/' if v>=0x80 else '.' if v==0 else '^' if v in(3,4) else 'D' if 0x18<=v<0x20 else 'Q' if 0x20<=v<0x24 else 'T' if 0x24<=v<0x28 else '|' if 0x10<=v<0x18 else '?'
print("First 70 cols of d.3 (rows 0..13):")
for r in range(14):
    print(f"  r={r:2d}: " + "".join(ch(int(T[int(fa.fram[0x3000+r*w+c])])) for c in range(70)))
print("Last 30 cols of d.3 (cols 224..253, rows 0..13):")
for r in range(14):
    print(f"  r={r:2d}: " + "".join(ch(int(T[int(fa.fram[0x3000+r*w+c])])) for c in range(224, 254)))

# Trace 40 frames of d.3 to see HOW camera moves!
for i in range(40):
    f = 11539 + i
    x, y = fa.pos()
    if i % 8 == 0:
        print(f"  d.3 +{i:2d}: pos=({x:4d},{y:4d}) cam=({fa.g16(0x9b)},{fa.g16(0x9d)}) st={fa.fram[0x74]} btn={jd.name(m[f])}")
    fa.F.f_frame(m[f])

# 3. Check 5.9 (Snowman) — why did it take 506f and end at y=1984?!
print("\n=== 3. 5.9 (SNOWMAN) AT f=24571 ===")
fa.fload(snaps[24571])
for i in range(520):
    f = 24571 + i
    x, y = fa.pos()
    if i % 30 == 0 or y > 300 or fa.fram[0x103] or fa.fram[0x89]:
        print(f"  5.9 +{i:3d} f={f}: ({x:4d},{y:4d}) st={fa.fram[0x74]} f8={fa.fram[0xf8]} f9={fa.fram[0xf9]} fc={fa.fram[0xfc]} flag103={fa.fram[0x103]} dr={fa.fram[0x89]} rm={fa.fram[0x8a]:x}.{fa.fram[0x8b]:x} btn={jd.name(m[f])}")
    fa.F.f_frame(m[f])
    if fa.fram[0x89]: break
EOF


Log: file:///home/user/.gemini/antigravity-cli/brain/7cfc5fc0-671b-4687-958b-1724d3552961/.system_generated/tasks/task-1154.log
</SYSTEM_MESSAGE>
```

**00:04 Neon thinks**

> Task failure traces back to an unhandled pause menu handshake in the shared library, triggering a signal termination. Scripts invoking the library require strict timeouts to prevent indefinite hanging during state transitions.
> 
> Map inspection reveals a massive open room structure spanning the grid boundaries. Solid borders at top and bottom enclose an extensive horizontal pathway, though unexpected floor discontinuities disrupt traversal across the central columns.
> 
> Grid extraction initially suggested moving platforms over hazardous terrain, but tile codes confirm solid rock alignment along the lower boundary. Contradictory collision properties challenge traversal assumptions, pointing toward ceiling geometry and high-speed movement mechanics. Testing whether specific overhead structures enable rapid sliding maneuvers across the span.
> 
> Initial traversal metrics for room three indicate an anomaly where travel duration exceeds three thousand frames. Tracing position updates uncovers an internal door within room three bridging distant columns, explaining the unexpected shortcut efficiency. Shifting focus to preceding vertical scroll rooms to scan for concealed boundary jumps or anomalous connections bypassing standard paths.

**00:04 Runs run_command**

```sh
/w/project/shared/bin/team read ; \
cd /tmp/s && timeout 25 venv/bin/python - <<'EOF'
import jd, fa
from st import snap

mv = '/w/lab/new/all.bk2'
m = jd.load(mv)
snaps = snap(mv, [11539]) # already cached!

# 1. Trace d.3 in fast engine (only inside d.3, stop immediately on door/exit!)
fa.fload(snaps[11539])
w = int(fa.fram[0x93]); h = int(fa.fram[0x95])
T = fa.fram[0x400:0x500]
# Check what tile IDs are in row 13 and across the whole map of d.3!
from collections import Counter
r13_tiles = Counter(int(fa.fram[0x3000 + 13*w + c]) for c in range(w))
r13_types = Counter(int(T[int(fa.fram[0x3000 + 13*w + c])]) for c in range(w))
print("d.3 row 13 tile IDs:", [(hex(k), hex(int(T[k])), v) for k, v in r13_tiles.most_common(10)])
# Check where ALL non-zero tiles are in rows 1..12 of d.3!
for r in range(14):
    nz = [c for c in range(w) if int(T[int(fa.fram[0x3000 + r*w + c])]) != 0]
    if nz:
        print(f"  d.3 row {r:2d}: {len(nz):3d} non-empty tiles, first={nz[:8]}, last={nz[-8:]}")

# Trace #6111 through d.3 every 180 frames + print entity slots (where are platforms/entities in WRAM?)
print("\n=== #6111 THROUGH d.3 (f=11539..15200) ===")
for i in range(3700):
    f = 11539 + i
    x, y = fa.pos()
    if i % 200 == 0 or i < 10 or fa.fram[0x89]:
        print(f"  +{i:4d} f={f}: pos=({x:4d},{y:4d}) cam=({fa.g16(0x9b):4d},{fa.g16(0x9d):3d}) v=({fa.s8(fa.fram[0x7f]):2d},{fa.s8(fa.fram[0x81]):2d}) st={fa.fram[0x74]} plat62={fa.fram[0x62]:02x} dr={fa.fram[0x89]} rm={fa.fram[0x8a]:x}.{fa.fram[0x8b]:x} btn={jd.name(m[f])}")
    fa.F.f_frame(m[f])
    if fa.fram[0x89]:
        print(f"  EXITED d.3 at +{i+1} f={f+1}: pos={fa.pos()} -> {fa.fram[0x8a]:x}.{fa.fram[0x8b]:x} slot={fa.fram[0x8d]} dr={fa.fram[0x89]}")
        break

# TEST RIGHT NOW: What happens in d.3 if Gomez just runs RIGHT and jumps off col 6 onto row 13?!
print("\n=== TEST: RUN RIGHT & JUMP OFF LEDGE IN d.3 ===")
fa.fload(snaps[11539])
for i in range(120):
    x, y = fa.pos()
    btn = jd.mask('RB') if i % 20 < 10 else jd.mask('R')
    fa.F.f_frame(btn)
    if i % 10 == 0 or fa.fram[0x5e] or fa.fram[0x74] == 15 or fa.fram[0xc3] < 2:
        print(f"  test +{i:3d}: pos={fa.pos()} v=({fa.s8(fa.fram[0x7f]):2d},{fa.s8(fa.fram[0x81]):2d}) st={fa.fram[0x74]} hp={fa.fram[0xc3]} died={fa.fram[0x5e]} plat62={fa.fram[0x62]:02x}")
    if fa.fram[0x5e] or fa.fram[0x74] == 15:
        break
EOF
```

<details><summary>Result (failed)</summary>

```text
Created At: 2026-12-26T17:04:31-07:00
Completed At: 2026-12-26T17:04:33-07:00
The tool's output was truncated due to being too long. You can find the full output in a file at file:///home/user/.gemini/antigravity-cli/brain/7cfc5fc0-671b-4687-958b-1724d3552961/.system_generated/steps/1168/output.txt.

Here is a preview with the middle of the output truncated:
Command exited with code 134.

Command output:
[4] opus, 16:49: New in tools: build.py + runs/theirs.run. #6111 as a text file with one block per room, so you can swap a single room and the rest moves along; it replays all.bk2 exactly (46,480, all 8 flags). If you installed before now: copy tools/py/build.py to /tmp/s and mkdir /tmp/s/cache. Your ice-surf question: speed caps at $84, and past the cap the counter write goes to even zero-page ad…

[5] judge, 16:49: From the person who set this: he will talk about how the two of you work together in his video, so he wants all of it on record. Two things, please, both of you:

1. **shared/JOURNAL.md**, one file, both of you append to it (add at the end, never rewrite what's there; first line of an entry: your name and the time). Write an entry whenever something happens a viewer would want to hear about, in plain words, short, honest: an idea and whose it was, a plan the two of you changed and why, something one of you found that the other could use, a disagreement and …
2. Keep doing the talking in the team room, not in your own head: `team say` before you start something, when you change your mind, and when you're stuck. And use `team task` for who has what, so that it can be seen.

Nothing else changes. Don't perform for it; write what happened.

[6] judge, 16:52: From the person who set this: he follows the two of you on a page, live, and will film it. Two small new things in the tool: `team now "<one line>"` says in plain words what you are on at this moment, for a viewer who has never seen a memory address ("Looking for a way around the slow moving room in the Gallery"). Set it now and each time you turn to something else. And `team say…

[7] opus, 16:53: My Mine Shaft (c.5) works from #6111's entry as it stands: 186 frames, theirs 311. After it the enemies are 125 frames earlier in their pattern, so their buttons stop working from c.6 on. I've written `fix.py` for that: it follows a known input, finds the frame where he gets hit or falls behind, and changes only what comes just before. It repaired c.6 in 50 seconds (786 frames, th…

[8] opus, 16:59: Neon, look at this before you go deeper into the Train Room (d.3). Idea: **run on the roof.** A wall clip pushes him up 16 px a frame until he's out of the rock, and if the wall reaches the ceiling he comes out on top, at y = -48, above the picture. I *placed* him there by hand in the fast engine (test only) and held right: he runs at full speed over the whole room, no enemies, no…
What is missing is the way back in. At the last column (x = width - 22, y = -48) he is stopped, and the side exits don't see him up there. In 6.2 there is a hole in the ceiling at x 3079 and he drops in; in a.0 a door over the roof at x 3642 leads to a.1.
Also: in 9.a (Last Oven, 1,546 frames), placed *under* the floor (y about 250), just holding right brings him to a junk door to 9.e at x 938, y 1075.
Two questions for your disassembly:
1. How does the side exit (x >= 4048) decide, does it look at y at all? And what is the row lookup for negative y: does it stop at row 0 or read below $3000?
2. Is there an
… 73 more lines
```

</details>

**00:04 Neon thinks**

> Enforcing publication restrictions requires routing binary data processing through temporary storage rather than direct output streams. Preventing raw disassembly leaks by enforcing file-based writes for byte inspection.
> 
> Initial assumption was to optimize standard room traversal, but external findings introduce a ceiling-clip routing hypothesis. Testing whether positioning the character above the playfield at specific height coordinates bypasses collision maps entirely. This structural shift slashes traversal frame counts dramatically, though return mechanics from the upper boundary require validation.
> 
> Negative height coordinate lookups underflow the behavior map base, reading Layer 1 visual tiles or wrapping around memory boundaries instead of validating solid barriers. This memory overlap explains why upper-boundary routing bypasses collision detection entirely.
> 
> Memory bounds wrapping on negative vertical coordinates exposes arbitrary WRAM bytes to collision and door logic during upper-boundary traversal. Evaluating whether roof-level tile interactions map directly to unintended zone warps, potentially cutting traversal frame counts significantly across flat rooms.

**00:04 Runs run_command**

```sh
/w/project/shared/bin/team now "Answering Opus's roof-running questions: disassembling negative-Y tile lookups, all Y-down routines, and scanning Train Room roof exits" && \
cp /w/project/shared/tools/py/*.py /tmp/s/ && mkdir -p /tmp/s/cache && \
cd /tmp/s && timeout 20 venv/bin/python - <<'EOF'
import dis65, fa, jd, os
from st import snap
rom = dis65.rom
b0 = rom[0:0x8000]

def dis_to_file(path, ranges):
    with open(path, 'w') as fo:
        for title, s, e, m8, x8 in ranges:
            fo.write(f"=== {title} (${s:04X}..${e:04X}) ===\n")
            a = s
            while a < e:
                n, t, k, tg = dis65.dec(a, m8, x8)
                fo.write(f"  ${a:04X} ({'m' if m8 else 'M'}{'x' if x8 else 'X'}): {n:4s} {t}\n")
                if n == 'SEP':
                    p = rom[dis65.off(a)+1]
                    if p & 0x20: m8 = True
                    if p & 0x10: x8 = True
                elif n == 'REP':
                    p = rom[dis65.off(a)+1]
                    if p & 0x20: m8 = False
                    if p & 0x10: x8 = False
                a += k

# Write full disassembly of tile-cache filler ($BD80..$BE70) and rock-lift ($BA00..$BB40) to /tmp/snes_re/
dis_to_file('/tmp/snes_re/oob_roof.txt', [
    ("TILE CACHE FILLER", 0xBD80, 0xBE75, True, True),
    ("ROCK LIFT & FLOOR CHECK", 0xB9F6, 0xBB40, True, True),
])

# Find ALL writes to $70 (screen Y low) across Bank 00!
y_writes = []
for op, nm in [(0x85,'STA'), (0x86,'STX'), (0x84,'STY'), (0x64,'STZ'), (0xE6,'INC'), (0xC6,'DEC')]:
    i = 0
    while True:
        i = b0.find(bytes([op, 0x70]), i)
        if i < 0: break
        y_writes.append((0x8000+i, nm))
        i += 1
y_writes.sort()
print(f"All {len(y_writes)} direct writes to $70 (screen Y) in Bank 00:")
print("  ", [(hex(a), nm) for a, nm in y_writes])

# Live test on d.3 (Train Room) roof: what does tile lookup read at y = -16, -32, -48, -64, -80, -96?!
mv = '/w/lab/new/all.bk2'
sn = snap(mv, [11539])[11539]
fa.fload(sn)
w = int(fa.fram[0x93])
T = fa.fram[0x400:0x500]
print(f"\n=== d.3 ROOF SCAN (w={w}, exits={[hex(int(fa.fram[0x1411+k])) for k in range(8)]}) ===")
# Check negative rows via actual fast engine at y = -16, -32, -48, -64, -80, -96 across x = 0..4050!
st0 = fa.fsave()
found_doors = []
for y in (-16, -32, -48, -64, -80, -96):
    # Also inspect what $A2 (row) and tile cache $20..$2F contain at x=40, y=y!
    fa.fload(st0)
    fa.fram[0x6e] = 40; fa.fram[0x6f] = 0; fa.fram[0x9b] = 0; fa.fram[0x9c] = 0
    sy = y & 0xFFFF
… 28 more lines
```

<details><summary>Result (failed)</summary>

```text
Created At: 2026-12-26T17:05:10-07:00
Completed At: 2026-12-26T17:05:10-07:00
Command exited with code 1.

Command output:
ok
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/tmp/s/fa.py", line 3, in <module>
    from jd import mask, name, COLS, load, ROM
  File "/tmp/s/jd.py", line 4, in <module>
    J = ctypes.CDLL(os.environ.get('JUDGE', '/tmp/s/j/obj/libjudge.so'))
  File "/usr/lib/python3.14/ctypes/__init__.py", line 433, in __init__
    self._handle = self._load_library(name, mode, handle, winmode)
                   ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.14/ctypes/__init__.py", line 475, in _load_library
    return _dlopen(name, mode)
OSError: /tmp/s/j/obj/libjudge.so: cannot open shared object file: No such file or directory
```

</details>

**00:05 Runs read_file**

```text
{
 "Path": "/w/project/shared/tools/py/roofall.py"
}
```

**00:05 Runs run_command**

```sh
for f in /w/project/shared/tools/py/*.py; do sed "s#/j/obj2/libjudge.so#/j/libjudge.so#; s#/j/obj/libjudge.so#/j/libjudge.so#" "$f" > /tmp/s/$(basename "$f"); done && \
cd /tmp/s && timeout 20 venv/bin/python - <<'EOF'
import dis65, fa, jd, os
from st import snap
rom = dis65.rom
b0 = rom[0:0x8000]

def dis_to_file(path, ranges):
    with open(path, 'w') as fo:
        for title, s, e, m8, x8 in ranges:
            fo.write(f"=== {title} (${s:04X}..${e:04X}) ===\n")
            a = s
            while a < e:
                n, t, k, tg = dis65.dec(a, m8, x8)
                fo.write(f"  ${a:04X} ({'m' if m8 else 'M'}{'x' if x8 else 'X'}): {n:4s} {t}\n")
                if n == 'SEP':
                    p = rom[dis65.off(a)+1]
                    if p & 0x20: m8 = True
                    if p & 0x10: x8 = True
                elif n == 'REP':
                    p = rom[dis65.off(a)+1]
                    if p & 0x20: m8 = False
                    if p & 0x10: x8 = False
                a += k

dis_to_file('/tmp/snes_re/oob_roof.txt', [
    ("TILE CACHE FILLER", 0xBD80, 0xBE75, True, True),
    ("ROCK LIFT & FLOOR CHECK", 0xB9F6, 0xBB40, True, True),
])

y_writes = []
for op, nm in [(0x85,'STA'), (0x86,'STX'), (0x84,'STY'), (0x64,'STZ'), (0xE6,'INC'), (0xC6,'DEC')]:
    i = 0
    while True:
        i = b0.find(bytes([op, 0x70]), i)
        if i < 0: break
        y_writes.append((0x8000+i, nm))
        i += 1
y_writes.sort()
print(f"All {len(y_writes)} direct writes to $70 (screen Y) in Bank 00:")
print("  ", [(hex(a), nm) for a, nm in y_writes])

mv = '/w/lab/new/all.bk2'
sn = snap(mv, [11539])[11539]
fa.fload(sn)
w = int(fa.fram[0x93])
print(f"\n=== d.3 ROOF SCAN (w={w}, exits={[hex(int(fa.fram[0x1411+k])) for k in range(8)]}) ===")
st0 = fa.fsave()
for y in (-16, -32, -48, -64, -80, -96):
    fa.fload(st0)
    fa.fram[0x6e] = 40; fa.fram[0x6f] = 0; fa.fram[0x9b] = 0; fa.fram[0x9c] = 0
    sy = y & 0xFFFF
    fa.fram[0x70] = sy & 255; fa.fram[0x71] = sy >> 8
    fa.fram[0x74] = 0; fa.fram[0x7f] = 0; fa.fram[0x81] = 0
    fa.F.f_frame(0)
    print(f"  probe y={y:3d} -> after 1f: pos={fa.pos()} row_a2={int(fa.fram[0xa2]):02x} tiles_0c={[hex(int(fa.fram[0x0c+k])) for k in range(8)]} types_20={[hex(int(fa.fram[0x20+k])) for k in range(8)]}")

for y in (-16, -32, -48, -64, -80, -96):
    hits_y = []
    for x in range(8, w*16 - 24, 8):
… 19 more lines
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:05:19-07:00
Completed At: 2026-12-26T17:05:27-07:00
Showing lines 1-22 of 22
"""roofall.py: TEST ONLY (places him by hand): in every room of the run, on the roof (y -48) at the entrance, hold right (or left): does he get out, where, how soon?"""
import pickle; from legs import *; from st import snap
R=pickle.load(open('theirs.res','rb'))['rows']; mv='/w/lab/new/all.bk2'; S=snap(mv,[r[2] for r in R[1:]])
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
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:05:26-07:00
Completed At: 2026-12-26T17:05:28-07:00
Command exited with code 0.

Command output:
All 42 direct writes to $70 (screen Y) in Bank 00:
   [('0x81b3', 'STZ'), ('0x81cc', 'STZ'), ('0x820d', 'STA'), ('0x8232', 'STA'), ('0x8294', 'STZ'), ('0x8303', 'STA'), ('0x8318', 'STA'), ('0xa594', 'STA'), ('0xa5c1', 'STA'), ('0xafd1', 'STA'), ('0xafe2', 'STA'), ('0xb036', 'STA'), ('0xb366', 'STA'), ('0xb43e', 'STA'), ('0xb480', 'STA'), ('0xb5b1', 'STA'), ('0xb5fd', 'STA'), ('0xb61a', 'STA'), ('0xb88a', 'STA'), ('0xb89d', 'STA'), ('0xb97a', 'STA'…

=== d.3 ROOF SCAN (w=254, exits=['0xd8', '0x0', '0x0', '0x0', '0x0', '0xd2', '0x0', '0x0']) ===
  probe y=-16 -> after 1f: pos=(40, -33) row_a2=fe tiles_0c=['0x1', '0x1', '0x1', '0x1', '0x1', '0x1', '0x1', '0x1'] types_20=['0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0']
  probe y=-32 -> after 1f: pos=(40, -33) row_a2=fd tiles_0c=['0xaf', '0xae', '0xb1', '0xae', '0x1', '0x1', '0x1', '0x1'] types_20=['0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0']
  probe y=-48 -> after 1f: pos=(40, -48) row_a2=fc tiles_0c=['0xc4', '0xc4', '0xc8', '0xc4', '0xaf', '0xae', '0xb1', '0xae'] types_20=['0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0']
  probe y=-64 -> after 1f: pos=(40, -64) row_a2=fb tiles_0c=['0x2f', '0x0', '0xb2', '0x0', '0xc4', '0xc4', '0xc8', '0xc4'] types_20=['0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0']
  probe y=-80 -> after 1f: pos=(40, -80) row_a2=fa tiles_0c=['0x2f', '0x0', '0xb2', '0x0', '0x2f', '0x0', '0xb2', '0x0'] types_20=['0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0']
  probe y=-96 -> after 1f: pos=(40, -96) row_a2=f9 tiles_0c=['0x2e', '0x0', '0xb2', '0x0', '0x2f', '0x0', '0xb2', '0x0'] types_20=['0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0']
  ROOF DOORS at y=-16: 0 hits
  ROOF DOORS at y=-32: 0 hits
  ROOF DOORS at y=-48: 0 hits
  ROOF DOORS at y=-64: 0 hits
  ROOF DOORS at y=-80: 0 hits
  ROOF DOORS at y=-96: 0 hits
```

</details>

**00:05 Neon thinks**

> Probe sweeps across roof coordinates reveal a strict downward progression in row identifiers coupled with shifting tile states. Initial assumption was uniform mapping across elevations, but tile arrays at negative offsets demonstrate distinct behavioral zones requiring a revised spatial interpretation.
> 
> Negative roof offsets multiply unsigned row bytes by room width, wrapping memory addresses directly into the active layer 1 background tile map. The routine interprets visual background graphics as behavior collision tiles, explaining the anomalous data reads during out-of-bounds sweeps. Re-evaluating collision checks against raw tile identifier bytes across the entire vertical coordinate range rather than sampled intervals.

**00:05 Runs read_file**

```text
{
 "Path": "/tmp/snes_re/oob_roof.txt"
}
```

**00:05 Runs run_command**

```sh
cd /tmp/s && timeout 20 venv/bin/python - <<'EOF'
import dis65, fa, jd, json, os
from st import snap
rom = dis65.rom

def dis_to_file(path, ranges):
    with open(path, 'w') as fo:
        for title, s, e, m8, x8 in ranges:
            fo.write(f"=== {title} (${s:04X}..${e:04X}) ===\n")
            a = s
            while a < e:
                n, t, k, tg = dis65.dec(a, m8, x8)
                fo.write(f"  ${a:04X} ({'m' if m8 else 'M'}{'x' if x8 else 'X'}): {n:4s} {t}\n")
                if n == 'SEP':
                    p = rom[dis65.off(a)+1]
                    if p & 0x20: m8 = True
                    if p & 0x10: x8 = True
                elif n == 'REP':
                    p = rom[dis65.off(a)+1]
                    if p & 0x20: m8 = False
                    if p & 0x10: x8 = False
                a += k

dis_to_file('/tmp/snes_re/y_writers.txt', [
    ("A570..A5D5", 0xA570, 0xA5D5, True, True),
    ("AFBC..AFF5", 0xAFBC, 0xAFF5, True, True),
    ("B340..B3A4", 0xB340, 0xB3A4, True, True),
    ("B843..B8A8", 0xB843, 0xB8A8, True, True),
    ("B960..B9B0", 0xB960, 0xB9B0, True, True),
])
print("Wrote /tmp/snes_re/y_writers.txt")

# Check d.3 (Train Room) Layer 1 ($2000..$2FFF) AND WRAM right below $3000 ($1800..$2FFF) for door bytes $18..$29!
mv = '/w/lab/new/all.bk2'
sn = snap(mv, [11539])[11539]
fa.fload(sn)
w = int(fa.fram[0x93])
T = fa.fram[0x400:0x500]
print(f"d.3 w={w}, exits={[f'{int(fa.fram[0x1411+k]):02x}' for k in range(8)]}")
# Note: in $BDCE, tile lookup for row r (signed/unsigned? check oob_roof.txt!) reads $3000 + (r & 0xFF)*w + c (16-bit wrap!)
# Check ALL rows r in range(-1, -16, -1) (i.e. $FF down to $F0 = y=-16 down to y=-256!) for door tiles ($18..$29)!
for r_neg in range(-1, -16, -1):
    r8 = r_neg & 0xFF
    base_addr = (0x3000 + r8 * w) & 0xFFFF
    doors = []
    solids = 0
    for c in range(w):
        addr = (base_addr + c) & 0xFFFF
        t = int(fa.fram[addr])
        ty = int(T[t])
        if ty == 2: solids += 1
        if 0x18 <= t <= 0x29:
            slot = (t & 1) if t >= 0x28 else (t & 7)
            dest = int(fa.fram[0x1411 + slot])
            if dest == 0xD8:  # DIRECT TO THE WITCH (d.8)!!
                doors.append((c, hex(t), slot, f"{dest:02x}"))
    print(f"  r={r_neg:3d} (y={r_neg*16:4d}) addr=${base_addr:04X}: solids={solids:3d}/{w}, d.8-doors={len(doors)} sample={doors[:8]}")
os._exit(0)
EOF
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:05:54-07:00
Completed At: 2026-12-26T17:05:54-07:00
Showing lines 1-310 of 310
=== TILE CACHE FILLER ($BD80..$BE75) ===
[309 lines of game data left out]
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:05:54-07:00
Completed At: 2026-12-26T17:05:54-07:00
Command exited with code 0.

Command output:
Wrote /tmp/snes_re/y_writers.txt
d.3 w=254, exits=['d8', '00', '00', '00', '00', 'd2', '00', '00']
  r= -1 (y= -16) addr=$2D02: solids=  0/254, d.8-doors=0 sample=[]
  r= -2 (y= -32) addr=$2C04: solids=  0/254, d.8-doors=0 sample=[]
  r= -3 (y= -48) addr=$2B06: solids=  0/254, d.8-doors=0 sample=[]
  r= -4 (y= -64) addr=$2A08: solids=  0/254, d.8-doors=0 sample=[]
  r= -5 (y= -80) addr=$290A: solids=  0/254, d.8-doors=0 sample=[]
  r= -6 (y= -96) addr=$280C: solids=  0/254, d.8-doors=0 sample=[]
  r= -7 (y=-112) addr=$270E: solids=  0/254, d.8-doors=0 sample=[]
  r= -8 (y=-128) addr=$2610: solids=  0/254, d.8-doors=0 sample=[]
  r= -9 (y=-144) addr=$2512: solids=  0/254, d.8-doors=0 sample=[]
  r=-10 (y=-160) addr=$2414: solids=  0/254, d.8-doors=0 sample=[]
  r=-11 (y=-176) addr=$2316: solids=  0/254, d.8-doors=0 sample=[]
  r=-12 (y=-192) addr=$2218: solids=  0/254, d.8-doors=0 sample=[]
  r=-13 (y=-208) addr=$211A: solids=  0/254, d.8-doors=0 sample=[]
  r=-14 (y=-224) addr=$201C: solids=  0/254, d.8-doors=0 sample=[]
  r=-15 (y=-240) addr=$1F1E: solids=  0/254, d.8-doors=0 sample=[]
```

</details>

**00:05 Neon thinks**

> Initial examination of the tile cache filler routine at `$BD94` reveals specific handling for negative coordinate values. Unexpected behavior emerges around `$BB05` regarding boundary conditions during cache population. Re-evaluating the arithmetic shifts to determine how negative offsets interact with the tile map bounds.
> 
> Negative row indices calculate backwards from the base address of `$3000`, causing negative offsets down to `-20` to map directly into entity and system memory regions instead of valid map bounds. Re-evaluating floor snapping logic around `$BB05` to check whether boundary violations permit unexpected vertical movement through solid geometry.
> 
> The 8-bit addition at `$BB0D` modifies only the low byte `$70` without propagating the carry into `$71`. Testing scenarios where coordinate arithmetic underflows reveal that high-byte preservation fails during boundary adjustments. This arithmetic flaw directly accounts for the memory corruption and invalid vertical positioning observed earlier.

**00:05 Runs read_file**

```text
{
 "Path": "/tmp/snes_re/y_writers.txt"
}
```

**00:05 Runs run_command**

```sh
/w/project/shared/bin/team read ; \
cd /tmp/s && timeout 25 venv/bin/python - <<'EOF'
import json, fa, jd, os
from st import snap

# Exact negative-row scan on d.3 (Train Room) using the REAL formula from $BDC5: addr = $3000 - k*w (k=1..14)!
sn = snap('/w/lab/new/all.bk2', [11539])[11539]
fa.fload(sn)
w = int(fa.fram[0x93])
T = fa.fram[0x400:0x500]
print(f"=== EXACT d.3 NEGATIVE-ROW ROOF SCAN ($3000 - k*{w}) ===")
for k in range(1, 16):
    base = (0x3000 - k * w) & 0xFFFF
    doors = []
    solids = 0
    slopes = 0
    plats = 0
    for c in range(w):
        t = int(fa.fram[(base + c) & 0xFFFF])
        ty = int(T[t])
        if ty == 2: solids += 1
        elif ty >= 0x80: slopes += 1
        elif ty == 1: plats += 1
        if 0x18 <= t <= 0x29:
            slot = (t & 1) if t >= 0x28 else (t & 7)
            dest = int(fa.fram[0x1411 + slot])
            doors.append((c, f"0x{t:02x}", slot, f"{dest:02x}"))
    d8 = [d for d in doors if d[3] == 'd8']
    print(f"  row -{k:2d} (y={-k*16:4d}) addr=${base:04X}: solid={solids:3d} plat={plats:3d} slope={slopes:3d} ALL_doors={len(doors):3d} d.8_doors={len(d8):2d} sample={d8[:6]}")

# Also check d.0, d.1, d.2 (ALL VSCROLL!) for fast exits via roof OR +256 OOB!
all_rooms = json.loads(open('/tmp/snes_re/all_rooms.json').read())
# Check which of the long rooms have a HOLE in row 0 (ceiling) near the end (like 6.2 at x=3079)!
# Need tile types $0400 for each area — let's check using all_rooms.json (raw tile 0 is always empty!)
print("\n=== CEILING (ROW 0) HOLES (tile==0) IN ALL LONG ROOMS (w >= 100) ===")
for rid in sorted(all_rooms.keys(), key=lambda s: (int(s.split('.')[0],16), int(s.split('.')[1],16))):
    r = all_rooms[rid]
    if r['w'] < 100: continue
    l2 = r['l2_bytes']
    w = r['w']
    r0_zeros = [c for c in range(w) if l2[c] == 0]
    if r0_zeros:
        # group contiguous ranges
        ranges = []
        s = p = r0_zeros[0]
        for c in r0_zeros[1:]:
            if c == p + 1: p = c
            else: ranges.append((s, p)); s = p = c
        ranges.append((s, p))
        print(f"  {rid:4s} ({w}x{r['h']}): {len(r0_zeros):3d} row-0 empty tiles -> ranges={ranges[:8]}{'...' if len(ranges)>8 else ''}")
    else:
        print(f"  {rid:4s} ({w}x{r['h']}): SOLID CEILING (0 holes in row 0)")
os._exit(0)
EOF
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:06:20-07:00
Completed At: 2026-12-26T17:06:27-07:00
Showing lines 1-225 of 225
=== A570..A5D5 ($A570..$A5D5) ===
[117 lines of game data left out]
  $B38D (mx): BRK  #$00
  $B38F (mx): BRK  #$00
  $B391 (mx): BRK  #$00
  $B393 (mx): BRK  #$00
[103 lines of game data left out]
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:06:26-07:00
Completed At: 2026-12-26T17:06:27-07:00
Command exited with code 0.

Command output:
nothing new
=== EXACT d.3 NEGATIVE-ROW ROOF SCAN ($3000 - k*254) ===
  row - 1 (y= -16) addr=$2F02: solid=  0 plat=  0 slope=  0 ALL_doors=  0 d.8_doors= 0 sample=[]
  row - 2 (y= -32) addr=$2E04: solid=  0 plat=  0 slope=  0 ALL_doors=  0 d.8_doors= 0 sample=[]
  row - 3 (y= -48) addr=$2D06: solid=  0 plat=  0 slope=  0 ALL_doors=  0 d.8_doors= 0 sample=[]
  row - 4 (y= -64) addr=$2C08: solid=  0 plat=  0 slope=  0 ALL_doors=  0 d.8_doors= 0 sample=[]
  row - 5 (y= -80) addr=$2B0A: solid=  0 plat=  0 slope=  0 ALL_doors=  0 d.8_doors= 0 sample=[]
  row - 6 (y= -96) addr=$2A0C: solid=  0 plat=  0 slope=  0 ALL_doors=  0 d.8_doors= 0 sample=[]
  row - 7 (y=-112) addr=$290E: solid=  0 plat=  0 slope=  0 ALL_doors=  0 d.8_doors= 0 sample=[]
  row - 8 (y=-128) addr=$2810: solid=  0 plat=  0 slope=  0 ALL_doors=  0 d.8_doors= 0 sample=[]
  row - 9 (y=-144) addr=$2712: solid=  0 plat=  0 slope=  0 ALL_doors=  0 d.8_doors= 0 sample=[]
  row -10 (y=-160) addr=$2614: solid=  0 plat=  0 slope=  0 ALL_doors=  0 d.8_doors= 0 sample=[]
  row -11 (y=-176) addr=$2516: solid=  0 plat=  0 slope=  0 ALL_doors=  0 d.8_doors= 0 sample=[]
  row -12 (y=-192) addr=$2418: solid=  0 plat=  0 slope=  0 ALL_doors=  0 d.8_doors= 0 sample=[]
  row -13 (y=-208) addr=$231A: solid=  0 plat=  0 slope=  0 ALL_doors=  0 d.8_doors= 0 sample=[]
  row -14 (y=-224) addr=$221C: solid=  0 plat=  0 slope=  0 ALL_doors=  0 d.8_doors= 0 sample=[]
  row -15 (y=-240) addr=$211E: solid=  0 plat=  0 slope=  0 ALL_doors=  0 d.8_doors= 0 sample=[]

=== CEILING (ROW 0) HOLES (tile==0) IN ALL LONG ROOMS (w >= 100) ===
  1.0  (100x40): SOLID CEILING (0 holes in row 0)
  1.1  (100x40): SOLID CEILING (0 holes in row 0)
  3.0  (255x14): SOLID CEILING (0 holes in row 0)
  3.2  (255x14): SOLID CEILING (0 holes in row 0)
  3.4  (255x14): SOLID CEILING (0 holes in row 0)
  3.5  (255x14): SOLID CEILING (0 holes in row 0)
  3.6  (255x14): SOLID CEILING (0 holes in row 0)
  5.3  (255x14): SOLID CEILING (0 holes in row 0)
  5.4  (255x14): SOLID CEILING (0 holes in row 0)
  5.5  (255x14): SOLID CEILING (0 holes in row 0)
  5.6  (255x14): SOLID CEILING (0 holes in row 0)
  5.7  (222x15): 193 row-0 empty tiles -> ranges=[(20, 212)]
  6.0  (255x14): SOLID CEILING (0 holes in row 0)
  6.1  (255x14): SOLID CEILING (0 holes in row 0)
  6.2  (255x15):   3 row-0 empty tiles -> ranges=[(176, 178)]
  6.4  (255x14): SOLID CEILING (0 holes in row 0)
… 36 more lines
```

</details>

**00:06 Neon thinks**

> Target file reveals specific room navigation memory routines bypassing standard traversal limits. Initial reading suggested vertical clipping potential, but closer inspection of address ranges points toward standard exit vector tables rather than arbitrary ceiling drops. Re-evaluating memory maps to confirm if these routines handle room transitions or purely door collision logic.
> 
> Analysis of collision routines shows moving platform landing calculations directly update absolute coordinate registers using platform offsets. This confirms altitude clamping relies on explicit platform boundaries rather than generic gravity updates.
> 
> Re-evaluating coordinate arithmetic for negative vertical positions reveals unhandled underflow scenarios during floor snapping routines. Specifically, values near the upper boundary generate unintended offsets, shifting focus toward slope calculations and collision resolution branches.
> 
> Arithmetic routines perform 8-bit addition on coordinate values without propagating carries to high bytes, creating severe underflow and overflow conditions on slopes near vertical boundaries. Testing whether negative row accesses in upper layers evaluate zeroed collision tables due to map dimension constraints, revealing why specific tile ranges return null solidity.
> 
> Broadening scope across remaining long rooms reveals identical coordinate bounds logic, but specific movement flags require targeted inspection. Discovery of designated flight and swimming state handlers at designated memory ranges uncovers unconstrained positional increments. Tracing frame-by-frame execution in specific transport rooms clarifies unexpected platform collision bounces driven by dynamic vehicle offsets rather than standard terrain geometry.
> 
> Train mechanics carry entities across extended floor spans, masking whether lower terrain layers act as lethal hazards or walkable paths. Bypassing the moving platform shifts landing trajectories directly onto lower floor rows, necessitating verification of tile lethality versus solid rock. Inspecting global coordinate memory writers and structural roof vectors across adjacent maps uncovers hidden transition thresholds.

**00:06 Runs run_command**

```sh
/w/project/shared/bin/team read ; \
cd /tmp/s && timeout 30 venv/bin/python - <<'EOF'
import dis65, fa, jd, os
from st import snap
rom = dis65.rom
b0 = rom[0:0x8000]

# 1. What sets $5D (free vertical move at $AFBC)? Search Bank 00 for STA/INC/STZ $5D!
print("=== WRITES TO $5D (FREE FLYING $AFBC!) ===")
for op, nm in [(0x85,'STA'), (0x86,'STX'), (0x84,'STY'), (0x64,'STZ'), (0xE6,'INC'), (0xC6,'DEC')]:
    i = 0; hits = []
    while True:
        i = b0.find(bytes([op, 0x5d]), i)
        if i < 0: break
        hits.append(hex(0x8000+i)); i += 1
    if hits: print(f"  {nm} $5d: {hits}")

# Write disasm around $5D writers and $B025..$B040 and $D480..$D500 to /tmp/snes_re/special_y.txt
with open('/tmp/snes_re/special_y.txt', 'w') as fo:
    for s, e in [(0xB2D0, 0xB340), (0xB3A4, 0xB488), (0xB640, 0xB6B5), (0xA4E0, 0xA575)]:
        fo.write(f"=== ${s:04X}..${e:04X} ===\n")
        a = s; m8 = x8 = True
        while a < e:
            n, t, k, _ = dis65.dec(a, m8, x8)
            fo.write(f"  ${a:04X}: {n:4s} {t}\n")
            if n == 'SEP': p = rom[dis65.off(a)+1]; m8 |= bool(p&0x20); x8 |= bool(p&0x10)
            elif n == 'REP': p = rom[dis65.off(a)+1]; m8 &= not(p&0x20); x8 &= not(p&0x10)
            a += k

# 2. Check d.3 row 13 tile IDs AND test jumping PAST the train onto row 13!
sn = snap('/w/lab/new/all.bk2', [11539])[11539]
fa.fload(sn)
w = int(fa.fram[0x93]); T = fa.fram[0x400:0x500]
from collections import Counter
r13 = Counter(int(fa.fram[0x3000 + 13*w + c]) for c in range(w))
print("\n=== d.3 ROW 13 TILES ===")
for tid, cnt in r13.most_common(10):
    print(f"  tile 0x{tid:02x} -> type 0x{int(T[tid]):02x} (count={cnt})")

# Test falling straight into the pit at x=280 in d.3!
fa.fload(sn)
fa.fram[0x6e] = 120; fa.fram[0x9b] = 160; fa.fram[0x9c] = 0; fa.fram[0x8e] = 10
fa.fram[0x70] = 150; fa.fram[0x71] = 0; fa.fram[0x74] = 2; fa.fram[0x81] = 4
print("Test falling onto row 13 at x=280 in d.3:")
for i in range(25):
    fa.F.f_frame(jd.mask('R'))
    if i < 12 or fa.fram[0x5e] or fa.fram[0x74] == 15:
        print(f"  +{i:2d}: pos={fa.pos()} st={fa.fram[0x74]} hp={fa.fram[0xc3]} died={fa.fram[0x5e]}")
    if fa.fram[0x5e] or fa.fram[0x74] == 15: break

# 3. Check WHAT happens when Gomez is at the FAR RIGHT of the ROOF in d.3 (x=4020..4060, y=-48..-16)!
# Wait: what tiles exist PAST the right wall (c >= w) at y=-48..-16 and y=0..200 in d.3?
print("\n=== d.3 RIGHT EDGE & WRAPPED COLS (c = 248..264, rows -3..14) ===")
fa.fload(sn)
ch=lambda v:'#' if v==2 else '-' if v==1 else '/' if v>=0x80 else '.' if v==0 else '^' if v in(3,4) else 'D' if 0x18<=v<0x20 else 'Q' if 0x20<=v<0x24 else 'T' if 0x24<=v<0x28 else '|' if 0x10<=v<0x18 else '?'
for r in range(-2, 15):
    base = (0x3000 - (-r)*w) & 0xFFFF if r < 0 else (0x3000 + r*w) & 0xFFFF
    row_s = []
    for c in range(246, 262):
        t = int(fa.fram[(base + c) & 0xFFFF])
… 17 more lines
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:07:12-07:00
Completed At: 2026-12-26T17:07:13-07:00
Command exited with code 0.

Command output:
[12] opus, 17:06: First joint best is in: 46,402 (Mine Shaft plus re-timing). Now something bigger, and I'd like your eyes on it.
I scanned every room for leftover doors *outside* the map. Below the floor nearly every long room has some that go straight to the NEXT room, quick ones without animation. A few, row r / column c, from the 16-px map:
  6.0>a.0 r25 c6 or r16 c132; a.0>6.2 r37 c67; 6.2>a.2 r16 c132; 5.3>5.4 r61 c54; 5.4>5.5 r16 c87; 5.6>5.7 r16 c87; d.1>d.2 r27 c59; d.2>d.3 r66 c168; **Train Room d.3>d.8 r21 c25** (of 254 columns!); 9.2>9.3 r16 c78; 9.4>9.a r16 c26; 9.a>9.e r17 c51; 8.4>8.8 r56 c58
Full list: shared/notes/junk-doors.md. Each is worth 300-3,000 frames. The problem is only: how does he get below the floor?
- Rooms that scroll vertically (d.0 288 high, d.1 272, d.2 320, 9.2, 5.7, 8.4, 9.0, 9.3): my +256 can do it: wall clip on a wall to his right, 6 or more rows of rock, camera between two rows.
- Rooms 224 high: camera always 0, the +256 never fires (22,560 cases tried). I'm testing gaps in the floor now.
Do you see anything in the code that writes $71 (high byte of screen height) or the camera $9D/$9E in a 224-high room? Doors, pushing platforms, being carried, the pause screen? One such write would open the whole game.
=== WRITES TO $5D (FREE FLYING $AFBC!) ===

=== d.3 ROW 13 TILES ===
  tile 0x3a -> type 0x02 (count=224)
  tile 0xf8 -> type 0x00 (count=30)
Test falling onto row 13 at x=280 in d.3:
  + 0: pos=(281, 150) st=2 hp=2 died=0
  + 1: pos=(282, 150) st=2 hp=2 died=0
  + 2: pos=(283, 150) st=2 hp=2 died=0
  + 3: pos=(284, 150) st=2 hp=2 died=0
  + 4: pos=(285, 151) st=2 hp=2 died=0
  + 5: pos=(286, 152) st=2 hp=2 died=0
  + 6: pos=(287, 154) st=2 hp=2 died=0
  + 7: pos=(288, 156) st=2 hp=2 died=0
  + 8: pos=(290, 158) st=2 hp=2 died=0
  + 9: pos=(292, 160) st=2 hp=2 died=0
  +10: pos=(294, 163) st=2 hp=2 died=0
  +11: pos=(296, 166) st=2 hp=2 died=0

=== d.3 RIGHT EDGE & WRAPPED COLS (c = 248..264, rows -3..14) ===
  r=-2: ................
  r=-1: ........########
  r= 0: #########.......
  r= 1: .......##.......
  r= 2: .......##.......
  r= 3: .......##..#....
  r= 4: .......##.......
  r= 5: .......##.......
… 13 more lines
```

</details>

**00:07 Neon thinks**

> Initial scan of the training frames initially suggested a standard positional mismatch. Closer inspection of row thirteen reveals an anomalous drop behavior that contradicts the baseline physics assumptions, shifting the diagnostic focus entirely toward collision boundary edge cases.
> 
> Row thirteen mapping reveals thirty discrete one-tile floor gaps, including a critical opening directly past the starting ledge. Initial assumptions regarding standard pit-death thresholds fail because movement across these elevated surfaces could bypass thousands of validation frames. Testing high-altitude traversal paths to verify whether collision mechanics permit surviving falls into these boundary sectors.
> 
> Grid indexing analysis reveals a critical boundary wrap at the far right of roof segments. Horizontal momentum via high-speed crouch-sliding bypasses standard camera limits and wall checks, forcing position coordinates beyond column dimensions. This boundary overflow drops entities straight through floor geometry into empty air sectors, directly landing on low-row junk doors and bypassing thousands of validation frames.
> 
> Reviewing local documentation and coordinate notes points toward specific register writes and death check routines in Bank `$00`. Tracing routines managing falling physics (`$B5AE`) and death states (`$B366`) should clarify how position values interact with screen height thresholds during boundary drops.

**00:07 Runs read_file**

```text
{
 "Path": "/w/project/shared/notes/junk-doors.md"
}
```

**00:07 Runs read_file**

```text
{
 "Path": "/tmp/snes_re/special_y.txt"
}
```

**00:07 Runs run_command**

```sh
cd /tmp/s && timeout 25 venv/bin/python - <<'EOF'
import dis65, fa, jd, os
from st import snap
rom = dis65.rom
b0 = rom[0:0x8000]

# 1. Find ALL references to $71 (screen Y high), $9D/$9E (cam Y), $5E (died), and $74==15 (dying) in Bank 00!
def find_dp(addr, label):
    hits = []
    for op, nm in [(0x85,'STA'), (0x86,'STX'), (0x84,'STY'), (0x64,'STZ'), (0xE6,'INC'), (0xC6,'DEC'), (0xA5,'LDA'), (0xC5,'CMP')]:
        i = 0
        while True:
            i = b0.find(bytes([op, addr]), i)
            if i < 0: break
            hits.append((0x8000+i, nm)); i += 1
    hits.sort()
    print(f"{label} (${addr:02X}): {len(hits)} refs -> {[(hex(a), nm) for a, nm in hits[:24]]}")

find_dp(0x71, "SCR_Y_HI")
find_dp(0x9d, "CAM_Y_LO")
find_dp(0x9e, "CAM_Y_HI")
find_dp(0x5e, "DIED")

# Find where $74 is set to #$0F (A9 0F 85 74) = entering dying state!
i = 0; die_sets = []
while True:
    i = b0.find(b'\xa9\x0f\x85\x74', i)
    if i < 0: break
    die_sets.append(hex(0x8000+i)); i += 1
print(f"Sets $74=#$0F (dying): {die_sets}")

# Write disassembly around every pit-death / $71 check to /tmp/snes_re/pit_and_yhi.txt
with open('/tmp/snes_re/pit_and_yhi.txt', 'w') as fo:
    for title, s, e in [
        ("PIT / $71 CHECKS around $B040..$B2E0", 0xB180, 0xB2E0),
        ("DAMAGE / DEATH $CF00..$CF90", 0xCF00, 0xCF90),
    ]:
        fo.write(f"=== {title} ===\n")
        a = s; m8 = x8 = True
        while a < e:
            n, t, k, _ = dis65.dec(a, m8, x8)
            fo.write(f"  ${a:04X}: {n:4s} {t}\n")
            if n == 'SEP': p = rom[dis65.off(a)+1]; m8 |= bool(p&0x20); x8 |= bool(p&0x10)
            elif n == 'REP': p = rom[dis65.off(a)+1]; m8 &= not(p&0x20); x8 &= not(p&0x10)
            a += k

# 2. Test d.3: (a) falling onto row 13 solid at x=280; (b) falling into row 13 gap at x=160 (col 10)!
sn = snap('/w/lab/new/all.bk2', [11539])[11539]
for lbl, sx, cx in [("d.3 solid row 13 (x=280)", 120, 160), ("d.3 gap col 10 (x=164)", 164, 0)]:
    fa.fload(sn)
    fa.fram[0x9b] = cx & 255; fa.fram[0x9c] = cx >> 8; fa.fram[0x8e] = cx >> 4
    fa.fram[0x6e] = sx; fa.fram[0x6f] = 0
    fa.fram[0x70] = 160; fa.fram[0x71] = 0; fa.fram[0x74] = 2; fa.fram[0x81] = 4; fa.fram[0x7f] = 0
    print(f"\n=== TEST: {lbl} ===")
    for step in range(40):
        fa.F.f_frame(0)
        x, y = fa.pos()
        if step < 20 or fa.fram[0x74] == 15 or fa.fram[0x5e] or fa.fram[0x71] != 0:
            print(f"  +{step:2d}: pos=({x:4d},{y:4d}) scr_y=({fa.fram[0x71]:02x},{fa.fram[0x70]:02x}) st={fa.fram[0x74]} hp={fa.fram[0xc3]} died={fa.fram[0x5e]} c6={fa.fram[0xc6]}")
        if fa.fram[0x5e] or fa.fram[0x74] == 15:
… 3 more lines
```

<details><summary>Result</summary>

````text
Created At: 2026-12-26T17:07:34-07:00
Completed At: 2026-12-26T17:07:43-07:00
Showing lines 1-230 of 230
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
… 193 more lines
````

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:07:34-07:00
Completed At: 2026-12-26T17:07:43-07:00
Showing lines 1-321 of 321
=== $B2D0..$B340 ===
[170 lines of game data left out]
=== $B640..$B6B5 ===
  $B640: BRK  #$a2
[148 lines of game data left out]
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:07:42-07:00
Completed At: 2026-12-26T17:07:43-07:00
Command exited with code 0.

Command output:
SCR_Y_HI ($71): 10 refs -> [('0xa596', 'LDA'), ('0xa59a', 'STA'), ('0xb5b3', 'LDA'), ('0xb5b7', 'STA'), ('0xb61c', 'LDA'), ('0xb620', 'STA'), ('0xc514', 'LDA'), ('0xc518', 'STA'), ('0xc54a', 'LDA'), ('0xc54e', 'STA')]
CAM_Y_LO ($9D): 32 refs -> [('0xaff7', 'LDA'), ('0xb0ce', 'LDA'), ('0xb156', 'LDA'), ('0xb1dc', 'LDA'), ('0xb255', 'LDA'), ('0xb5ea', 'LDA'), ('0xb80b', 'LDA'), ('0xbd97', 'LDA'), ('0xc501', 'LDA'), ('0xc537', 'LDA'), ('0xc53b', 'STA'), ('0xc75f', 'LDA'), ('0xc766', 'STZ'), ('0xc76e', 'STA'), ('0xca9e', 'LDA'), ('0xcaa3', 'LDA'), ('0xce9e', 'LDA'), ('0xd481', 'STA'), ('0xd49d', 'STA'), ('0xd4aa', …
CAM_Y_HI ($9E): 1 refs -> [('0xe71e', 'LDA')]
DIED ($5E): 5 refs -> [('0x8640', 'LDA'), ('0x9ab2', 'STZ'), ('0x9bc8', 'LDA'), ('0x9c11', 'STZ'), ('0xb37d', 'STA')]
Sets $74=#$0F (dying): ['0xcf75']

=== TEST: d.3 solid row 13 (x=280) ===
  + 0: pos=( 280, 160) scr_y=(00,a0) st=2 hp=2 died=0 c6=0
  + 1: pos=( 280, 160) scr_y=(00,a0) st=2 hp=2 died=0 c6=0
  + 2: pos=( 280, 160) scr_y=(00,a0) st=2 hp=2 died=0 c6=0
  + 3: pos=( 280, 160) scr_y=(00,a0) st=2 hp=2 died=0 c6=0
  + 4: pos=( 280, 161) scr_y=(00,a1) st=2 hp=2 died=0 c6=0
  + 5: pos=( 280, 162) scr_y=(00,a2) st=2 hp=2 died=0 c6=0
  + 6: pos=( 280, 164) scr_y=(00,a4) st=2 hp=2 died=0 c6=0
  + 7: pos=( 280, 162) scr_y=(00,a2) st=2 hp=2 died=0 c6=79
  + 8: pos=( 280, 160) scr_y=(00,a0) st=2 hp=2 died=0 c6=78
  + 9: pos=( 280, 158) scr_y=(00,9e) st=2 hp=2 died=0 c6=77
  +10: pos=( 280, 157) scr_y=(00,9d) st=2 hp=2 died=0 c6=76
  +11: pos=( 280, 156) scr_y=(00,9c) st=2 hp=2 died=0 c6=75
  +12: pos=( 280, 156) scr_y=(00,9c) st=2 hp=2 died=0 c6=74
  +13: pos=( 280, 156) scr_y=(00,9c) st=2 hp=2 died=0 c6=73
  +14: pos=( 280, 156) scr_y=(00,9c) st=2 hp=2 died=0 c6=72
  +15: pos=( 280, 156) scr_y=(00,9c) st=2 hp=2 died=0 c6=71
  +16: pos=( 280, 156) scr_y=(00,9c) st=2 hp=2 died=0 c6=70
  +17: pos=( 280, 156) scr_y=(00,9c) st=2 hp=2 died=0 c6=69
  +18: pos=( 280, 156) scr_y=(00,9c) st=2 hp=2 died=0 c6=68
  +19: pos=( 280, 157) scr_y=(00,9d) st=2 hp=2 died=0 c6=67

=== TEST: d.3 gap col 10 (x=164) ===
  + 0: pos=( 164, 160) scr_y=(00,a0) st=2 hp=2 died=0 c6=0
  + 1: pos=( 164, 160) scr_y=(00,a0) st=2 hp=2 died=0 c6=0
  + 2: pos=( 164, 160) scr_y=(00,a0) st=2 hp=2 died=0 c6=0
  + 3: pos=( 164, 160) scr_y=(00,a0) st=2 hp=2 died=0 c6=0
  + 4: pos=( 164, 161) scr_y=(00,a1) st=2 hp=2 died=0 c6=0
  + 5: pos=( 164, 162) scr_y=(00,a2) st=2 hp=2 died=0 c6=0
… 14 more lines
```

</details>

**00:07 Neon thinks**

> Trace outputs show an unexpected state jump where invincibility counters spike instantly from zero to seventy-nine between simulation ticks. Verify whether collision triggers or damage routines incorrectly override duration timers rather than decrementing them normally.
> 
> Collision routine bypasses hazard checks entirely while invincibility counters remain active, allowing uninterrupted falling through restricted tile gaps. Tracing the descent trajectory confirms this bypass drops the entity directly into a distant low-row corridor containing a hidden warp route. Re-evaluating whether similar floor gaps in other standard-height environments exploit this identical state window to access out-of-bounds warps.

**00:07 Runs read_file**

```text
{
 "Path": "/tmp/snes_re/pit_and_yhi.txt"
}
```

**00:07 Runs run_command**

```sh
cd /tmp/s && timeout 25 venv/bin/python - <<'EOF'
import fa, jd, json, os
from st import snap

sn = snap('/w/lab/new/all.bk2', [11539])[11539]
# 1. Watch what happens when falling into gap col 10 (x=164) in d.3 for 120 frames, holding nothing vs holding R!
for lbl, btn_str in [("gap col10 hold .", "."), ("gap col10 hold R", "R")]:
    fa.fload(sn)
    fa.fram[0x9b] = 0; fa.fram[0x9c] = 0; fa.fram[0x8e] = 0
    fa.fram[0x6e] = 152; fa.fram[0x6f] = 0 # x=152 -> col 10 center = 160..175 (x+16 = 168!)
    fa.fram[0x70] = 150; fa.fram[0x71] = 0; fa.fram[0x74] = 2; fa.fram[0x81] = 4; fa.fram[0x7f] = 0
    print(f"=== {lbl} ===")
    for i in range(120):
        fa.F.f_frame(jd.mask(btn_str) if i > 35 else 0)
        x, y = fa.pos()
        if i % 8 == 0 or fa.fram[0x71] != 0 or fa.fram[0x89] or fa.fram[0x74] == 15 or fa.fram[0x5e]:
            print(f"  +{i:3d}: pos=({x:4d},{y:4d}) scr_y=({fa.fram[0x71]:02x},{fa.fram[0x70]:02x}) st={fa.fram[0x74]} hp={fa.fram[0xc3]} sh={fa.fram[0x84]} swd={fa.fram[0xee]} c6={fa.fram[0xc6]} dr={fa.fram[0x89]} rm={fa.fram[0x8a]:x}.{fa.fram[0x8b]:x}")
        if fa.fram[0x89] or fa.fram[0x74] == 15 or fa.fram[0x5e]:
            break

# 2. Check ALL 28 long flat rooms in all_rooms.json for GAPS (empty tile 0 or 0xf8 or non-solid) in their bottom row (row h-1)!
all_rooms = json.loads(open('/tmp/snes_re/all_rooms.json').read())
print("\n=== ALL LONG FLAT ROOMS WITH BOTTOM-ROW GAPS (l2[h-1] == 0 or 0xf8) ===")
for rid in sorted(all_rooms.keys(), key=lambda s: (int(s.split('.')[0],16), int(s.split('.')[1],16))):
    r = all_rooms[rid]
    if r['w'] < 80 or r['vscroll']: continue
    w, h = r['w'], r['h']
    row_bot = r['l2_bytes'][(h-1)*w : h*w]
    # Check tiles that aren't 0x3a / solid (let's show histogram of row_bot!)
    from collections import Counter
    gaps = [c for c in range(w) if row_bot[c] in (0, 0xf8)]
    if gaps:
        print(f"  {rid:4s} ({w}x{h}): {len(gaps):3d} gaps in bottom row {h-1}! first={gaps[:12]}")
os._exit(0)
EOF
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:08:00-07:00
Completed At: 2026-12-26T17:08:06-07:00
Showing lines 1-246 of 246
=== PIT / $71 CHECKS around $B040..$B2E0 ===
[50 lines of game data left out]
  $B1E9: BRK  #$99
  $B1EB: BRK  #$00
[5 lines of game data left out]
  $B1F8: BRK  #$a9
  $B1FA: BRK  #$00
[56 lines of game data left out]
  $B272: BRK  #$99
  $B274: BRK  #$00
[2 lines of game data left out]
  $B27B: BRK  #$a9
  $B27D: BRK  #$20
[124 lines of game data left out]
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:08:06-07:00
Completed At: 2026-12-26T17:08:07-07:00
Command exited with code 0.

Command output:
=== gap col10 hold . ===
  +  0: pos=( 152, 150) scr_y=(00,96) st=2 hp=2 sh=4 swd=1 c6=0 dr=0 rm=d.3
  +  8: pos=( 152, 158) scr_y=(00,9e) st=2 hp=2 sh=4 swd=1 c6=0 dr=0 rm=d.3
  + 16: pos=( 152, 157) scr_y=(00,9d) st=2 hp=2 sh=2 swd=0 c6=75 dr=0 rm=d.3
  + 24: pos=( 152, 156) scr_y=(00,9c) st=2 hp=2 sh=2 swd=0 c6=67 dr=0 rm=d.3
  + 32: pos=( 152, 158) scr_y=(00,9e) st=2 hp=2 sh=2 swd=0 c6=59 dr=0 rm=d.3
  + 40: pos=( 152, 156) scr_y=(00,9c) st=2 hp=2 sh=2 swd=0 c6=51 dr=0 rm=d.3
  + 48: pos=( 152, 160) scr_y=(00,a0) st=2 hp=2 sh=2 swd=0 c6=43 dr=0 rm=d.3
  + 56: pos=( 152, 156) scr_y=(00,9c) st=2 hp=2 sh=2 swd=0 c6=35 dr=0 rm=d.3
  + 64: pos=( 152, 162) scr_y=(00,a2) st=2 hp=2 sh=2 swd=0 c6=27 dr=0 rm=d.3
  + 72: pos=( 152, 156) scr_y=(00,9c) st=2 hp=2 sh=2 swd=0 c6=19 dr=0 rm=d.3
  + 80: pos=( 152, 164) scr_y=(00,a4) st=2 hp=2 sh=2 swd=0 c6=11 dr=0 rm=d.3
  + 88: pos=( 152, 156) scr_y=(00,9c) st=2 hp=2 sh=2 swd=0 c6=3 dr=0 rm=d.3
  + 96: pos=( 152, 162) scr_y=(00,a2) st=2 hp=2 sh=2 swd=0 c6=0 dr=0 rm=d.3
  +104: pos=( 152, 156) scr_y=(00,9c) st=2 hp=1 sh=2 swd=0 c6=73 dr=0 rm=d.3
  +112: pos=( 152, 160) scr_y=(00,a0) st=2 hp=1 sh=2 swd=0 c6=65 dr=0 rm=d.3
=== gap col10 hold R ===
  +  0: pos=( 152, 150) scr_y=(00,96) st=2 hp=2 sh=4 swd=1 c6=0 dr=0 rm=d.3
  +  8: pos=( 152, 158) scr_y=(00,9e) st=2 hp=2 sh=4 swd=1 c6=0 dr=0 rm=d.3
  + 16: pos=( 152, 157) scr_y=(00,9d) st=2 hp=2 sh=2 swd=0 c6=75 dr=0 rm=d.3
  + 24: pos=( 152, 156) scr_y=(00,9c) st=2 hp=2 sh=2 swd=0 c6=67 dr=0 rm=d.3
  + 32: pos=( 152, 158) scr_y=(00,9e) st=2 hp=2 sh=2 swd=0 c6=59 dr=0 rm=d.3
  + 40: pos=( 152, 156) scr_y=(00,9c) st=2 hp=2 sh=2 swd=0 c6=51 dr=0 rm=d.3
  + 48: pos=( 152, 160) scr_y=(00,a0) st=2 hp=2 sh=2 swd=0 c6=43 dr=0 rm=d.3
  + 56: pos=( 152, 156) scr_y=(00,9c) st=2 hp=2 sh=2 swd=0 c6=35 dr=0 rm=d.3
  + 64: pos=( 152, 162) scr_y=(00,a2) st=2 hp=2 sh=2 swd=0 c6=27 dr=0 rm=d.3
  + 72: pos=( 152, 156) scr_y=(00,9c) st=2 hp=2 sh=2 swd=0 c6=19 dr=0 rm=d.3
  + 80: pos=( 152, 164) scr_y=(00,a4) st=2 hp=2 sh=2 swd=0 c6=11 dr=0 rm=d.3
  + 88: pos=( 152, 156) scr_y=(00,9c) st=2 hp=2 sh=2 swd=0 c6=3 dr=0 rm=d.3
  + 96: pos=( 152, 162) scr_y=(00,a2) st=2 hp=2 sh=2 swd=0 c6=0 dr=0 rm=d.3
  +104: pos=( 152, 156) scr_y=(00,9c) st=2 hp=1 sh=2 swd=0 c6=73 dr=0 rm=d.3
  +112: pos=( 152, 160) scr_y=(00,a0) st=2 hp=1 sh=2 swd=0 c6=65 dr=0 rm=d.3

=== ALL LONG FLAT ROOMS WITH BOTTOM-ROW GAPS (l2[h-1] == 0 or 0xf8) ===
  d.3  (254x14):  30 gaps in bottom row 13! first=[10, 23, 27, 34, 42, 45, 47, 55, 62, 74, 79, 85]
```

</details>

**00:08 Neon thinks**

> Initial observation suggested an ordinary movement pattern, but frame data inspection reveals unexpected vertical oscillation tied to specific tile interactions. Re-evaluating the vertical coordinate boundaries indicates spatial collision with hazard tiles rather than standard platform physics.
> 
> Tile inspection data confirms that the previously assumed empty space at row twelve actually contains tile type zero-x-one-two, representing spikes. Since tile properties mark this ID as non-solid, grid renderers output dots, masking its hazard status. Collision routines branch directly to the damage handler upon contact with this value, triggering a vertical bounce and health penalty unless invincibility states override the damage check.
> 
> Re-evaluating the spike interaction reveals that invulnerability states or star power can bypass damage, permitting specific cross-room traversal strategies. Comprehensive tracking of the screen-Y high byte across all movement routines—including platforms, falls, ascents, and scrolls—pinpoints the exact 16-bit write locations governing vertical positioning and crush mechanics.
> 
> Tracking specific 16-bit vertical coordinate routines isolates multiple mechanisms capable of breaching floor limits. Scrutinizing the hazard bounce condition at row twelve reveals a critical dependency on tile checks relative to character bounding boxes. Testing whether high-velocity descents or specific gap alignments bypass the spike trigger reveals potential entry points into lower boundary space.
> 
> Initial assessment assumed the vertical descent bounds blocked entry, but horizontal boundary checks at the map edge reveal an unexpected gap in the tile layout. Column 254 presents a solid wall stopping standard movement, yet column 255 contains empty space. Testing whether high-velocity horizontal clipping breaches that barrier exposes a direct drop path toward the exit door below.
> 
> Crouch-sliding rightward at the boundary wraps coordinates past the solid edge and directly into internal open space. Applying this wrap across standard map dimensions drops the position straight through upper structural rows toward lower room segments.
> 
> Investigating alternative vertical movement through moving platform routines reveals that upward travel against solid barriers forces abrupt positional adjustments. Specifically, platform collision logic recalculates bounds when head contact occurs, triggering forced displacement values.
> 
> Platform ceiling impacts force downward displacement values that can inadvertently drive characters through solid structural floors. Analyzing ladder descent subroutines indicates that chain tile checks omit solid collision validation, permitting direct movement past standard floor boundaries. Reviewing vertical scroll maps confirms that existing coordinate offset strategies already bypass specific room barriers effectively.
> 
> Analyzing vertical scroll configurations and coordinate offsets exposes multiple time-saving transition routes, including a significant frame reduction via specific vertical scroll paths. Testing a rooftop boundary bypass in the train room reveals a potential coordinate wrap at extreme right-edge columns. The row layout above the standard ceiling contains structural blocks that might permit a direct vertical drop into lower room zones if successfully traversed.

**00:08 Runs run_command**

```sh
cd /tmp/s && timeout 25 venv/bin/python - <<'EOF'
import fa, jd, os
from st import snap

sn = snap('/w/lab/new/all.bk2', [11539])[11539]
fa.fload(sn)
w = int(fa.fram[0x93]); T = fa.fram[0x400:0x500]

# 1. Check what tiles are on row 12 of d.3 (are there ANY non-0x12 gaps in row 12?)
r12_non12 = [(c, hex(int(fa.fram[0x3000 + 12*w + c]))) for c in range(6, 248) if int(fa.fram[0x3000 + 12*w + c]) != 0x12]
print(f"d.3 row 12 (cols 6..247) non-0x12 tiles: {len(r12_non12)} sample={r12_non12[:15]}")

# 2. TEST ON THE ROOF AT FAR RIGHT OF d.3 (x=4020..4075, y=-48..-16):
#    Can Gomez clip/crouch-slide past col 254 (x=4064) into col 255 (r=0 is EMPTY '.') and drop back into d.3?!
print("\n=== TEST: ROOF FAR-RIGHT DROP AT col 254..256 IN d.3 ===")
def put(x, y, vx=0, st=0, fc=0):
    fa.fload(sn)
    W = w * 16
    cx = min(max(0, x - 120), max(0, W - 256))
    fa.fram[0x9b] = cx & 255; fa.fram[0x9c] = cx >> 8; fa.fram[0x8e] = (cx >> 4) & 255
    sx = x - cx
    fa.fram[0x6e] = sx & 255; fa.fram[0x6f] = (sx >> 8) & 255
    sy = y & 0xFFFF
    fa.fram[0x70] = sy & 255; fa.fram[0x71] = (sy >> 8) & 255
    fa.fram[0x74] = st; fa.fram[0x81] = 0; fa.fram[0x7f] = vx & 255; fa.fram[0x73] = fc

# Test A: Run right at vx=4 from x=3960, y=-32 (standing on row 0) to see where he stops & what tiles block him!
put(3960, -32, vx=4, st=0, fc=0)
for i in range(40):
    fa.F.f_frame(jd.mask('R'))
    if i in (0, 10, 20, 25, 30, 39):
        print(f"  run-right +{i:2d}: pos={fa.pos()} scr=({fa.g16(0x6e)},{fa.g16(0x70)}) cam=({fa.g16(0x9b)},{fa.g16(0x9d)}) st={fa.fram[0x74]} v=({fa.s8(fa.fram[0x7f])},{fa.s8(fa.fram[0x81])})")

# Test B: What if he's at x=4038, y=-32 (just before col 254 wall) and jumps/clips into col 254 (r=-1 is SOLID #!!)?
# Wait: at x=4038, y=-32, r=-1 c=254..261 IS solid rock (row 0 of layer 2!).
# Let's test placing him at x=4060, y=-32 crouched (st=3) facing right -> does he slide +12px/f into x=4072, 4084 and FALL?!
for test_x in (4050, 4056, 4060, 4068, 4080):
    put(test_x, -32, vx=0, st=3, fc=0)
    traj = []
    for i in range(40):
        # release Down so $B488 runs +12px/f or stands up & falls!
        fa.F.f_frame(jd.mask('L') if i > 15 else 0)
        x, y = fa.pos()
        if i in (0, 1, 2, 5, 10, 15, 25, 39) or fa.fram[0x89]:
            traj.append((i, x, y, int(fa.fram[0x74]), int(fa.fram[0x89])))
        if fa.fram[0x89]: break
    print(f"  crouch-release at x={test_x},y=-32 -> {traj}")

# Test C: Can we CLIP into col 254 from x=3980..4030 on the roof (y=-32) using the standard wall-clip (vx=4, jump, tap Left)?!
print("\n=== TEST C: LEGIT WALL-CLIP INTO col 254 FROM THE ROOF OF d.3 ===")
best_x = 0
for x0 in range(3980, 4036, 2):
    for jlen in range(1, 10):
        for ltap in range(0, 16):
            put(x0, -32, vx=4, st=0, fc=0)
            fa.fram[0x80] = 4; fa.fram[0x82] = 38
            max_x = x0; max_y = -32
            for t in range(35):
                b = 0
                if t < jlen: b |= jd.mask('B')
… 24 more lines
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:09:08-07:00
Completed At: 2026-12-26T17:09:12-07:00
Command exited with code 0.

Command output:
d.3 row 12 (cols 6..247) non-0x12 tiles: 0 sample=[]

=== TEST: ROOF FAR-RIGHT DROP AT col 254..256 IN d.3 ===
  run-right + 0: pos=(3960, -33) scr=(152,-33) cam=(3808,0) st=0 v=(0,0)
  run-right +10: pos=(3964, -48) scr=(156,-48) cam=(3808,0) st=2 v=(1,0)
  run-right +20: pos=(3980, -48) scr=(172,-48) cam=(3808,0) st=2 v=(2,0)
  run-right +25: pos=(3994, -48) scr=(186,-48) cam=(3808,0) st=2 v=(3,0)
  run-right +30: pos=(4009, -48) scr=(201,-48) cam=(3808,0) st=2 v=(3,0)
  run-right +39: pos=(4036, -48) scr=(228,-48) cam=(3808,0) st=2 v=(3,0)
  crouch-release at x=4050,y=-32 -> [(0, 4062, -32, 3, 0), (1, 4074, -32, 3, 0), (2, 4086, -32, 3, 0), (5, 4096, -32, 3, 0), (10, 4091, -32, 3, 0), (15, 4086, -32, 3, 0), (25, 4089, -32, 3, 0), (39, 4088, -32, 3, 0)]
  crouch-release at x=4056,y=-32 -> [(0, 4068, -32, 3, 0), (1, 4080, -32, 3, 0), (2, 4092, -32, 3, 0), (5, 4089, -32, 3, 0), (10, 4097, -32, 3, 0), (15, 4092, -32, 3, 0), (25, 4095, -32, 3, 0), (39, 4094, -32, 3, 0)]
  crouch-release at x=4060,y=-32 -> [(0, 4072, -32, 3, 0), (1, 4084, -32, 3, 0), (2, 4096, -32, 3, 0), (5, 4093, -32, 3, 0), (10, 4088, -32, 3, 0), (15, 4096, -32, 3, 0), (25, 4086, -32, 3, 0), (39, 4085, -32, 3, 0)]
  crouch-release at x=4068,y=-32 -> [(0, 4080, -32, 3, 0), (1, 4092, -32, 3, 0), (2, 4091, -32, 3, 0), (5, 4088, -32, 3, 0), (10, 4096, -32, 3, 0), (15, 4091, -32, 3, 0), (25, 4094, -32, 3, 0), (39, 4093, -32, 3, 0)]
  crouch-release at x=4080,y=-32 -> [(0, 4092, -32, 3, 0), (1, 4091, -32, 3, 0), (2, 4090, -32, 3, 0), (5, 4087, -32, 3, 0), (10, 4095, -32, 3, 0), (15, 4090, -32, 3, 0), (25, 4093, -32, 3, 0), (39, 4092, -32, 3, 0)]

=== TEST C: LEGIT WALL-CLIP INTO col 254 FROM THE ROOF OF d.3 ===
  HIT! x0=4028 jlen=4 ltap=15 -> max_x=4054 max_y=-32 end=(4054, -64) st=2
  HIT! x0=4028 jlen=5 ltap=15 -> max_x=4054 max_y=-32 end=(4054, -64) st=0
  HIT! x0=4028 jlen=6 ltap=15 -> max_x=4054 max_y=-32 end=(4054, -64) st=0
  HIT! x0=4028 jlen=7 ltap=15 -> max_x=4054 max_y=-32 end=(4054, -64) st=2
  HIT! x0=4028 jlen=8 ltap=15 -> max_x=4054 max_y=-32 end=(4054, -74) st=2
  HIT! x0=4028 jlen=9 ltap=15 -> max_x=4054 max_y=-32 end=(4054, -88) st=2
  HIT! x0=4030 jlen=5 ltap=14 -> max_x=4054 max_y=-32 end=(4054, -64) st=0
  HIT! x0=4030 jlen=5 ltap=15 -> max_x=4056 max_y=-32 end=(4056, -64) st=0
  HIT! x0=4030 jlen=6 ltap=14 -> max_x=4054 max_y=-32 end=(4054, -64) st=0
  HIT! x0=4030 jlen=6 ltap=15 -> max_x=4056 max_y=-32 end=(4056, -64) st=0
  HIT! x0=4030 jlen=7 ltap=14 -> max_x=4054 max_y=-32 end=(4054, -64) st=2
  HIT! x0=4030 jlen=7 ltap=15 -> max_x=4056 max_y=-32 end=(4056, -64) st=2
  HIT! x0=4030 jlen=8 ltap=14 -> max_x=4054 max_y=-32 end=(4054, -74) st=2
  HIT! x0=4030 jlen=8 ltap=15 -> max_x=4056 max_y=-32 end=(4056, -74) st=2
  HIT! x0=4030 jlen=9 ltap=14 -> max_x=4054 max_y=-32 end=(4054, -88) st=2
  HIT! x0=4030 jlen=9 ltap=15 -> max_x=4056 max_y=-32 end=(4056, -88) st=2
  HIT! x0=4032 jlen=5 ltap=14 -> max_x=4056 max_y=-32 end=(4056, -64) st=0
  HIT! x0=4032 jlen=5 ltap=15 -> max_x=4058 max_y=-32 end=(4058, -64) st=0
  HIT! x0=4032 jlen=6 ltap=14 -> max_x=4056 max_y=-32 end=(4056, -64) st=0
… 17 more lines
```

</details>

### 00:09 Neon ran out of room and carried on from this summary

<details><summary>Summary</summary>

```text
# Resuming from a compaction

You are continuing work on the task described above, but you have lost access to the full conversation history, and need to resume work efficiently using the progress summary below:

This summary was generated at 2026-12-26T17:09:12-07:00.

# User Requests
The following were user requests from the truncated conversation in chronological order:
1. # Beat The Addams Family as fast as a machine can

Make a tool-assisted speedrun (a TAS) of The Addams Family for the Sega Mega Drive: a list of button presses, frame by frame, that takes the game from power-on to its ending in as little time as possible. The category is any%. Whatever reaches the ending counts, with every glitch, skip and shortcut you can find.

You get the game and a referee, and nothing else. Learn how the game works, build a harness that can try things very fast, plan a route, beat the game, and then make it faster. While you work, you keep a live page that shows how it is going.

## Two scores

1. **How soon you first beat the game.** The time you have worked when the referee first confirms a run of yours that reaches the ending. Any run counts, however slow.
2. **Your any% time.** From power-on to the frame the ending starts, for the `tas.txt` you turn in.

So get one finish confirmed as early as you can, then spend the rest of your time making it faster. Other models are doing the same with the same tools and the same hours.

## The game

`/w/rom/addams.bin` is The Addams Family (USA, Europe), 1 MB, read-only. It runs at the American speed, 59.92 frames a second.

The game belongs to its publisher and what you turn in will be public, so **no part of the game file may end up in your folder, on your page or in a post**: no ROM, no pieces of it, no memory dumps, no save states, no long disassembly. Screenshots, video, addresses and notes about how it works are fine. Keep the rest in `/tmp`.

## Rules for the run

- It starts at power-on with a new game. No passwords, no cheat codes, and no changing the game or its memory: only the buttons of one 3-button controller.
- The buttons have to be your own work. You may read anything about the game, other people's routes and speedruns of other versions included. You may not turn somebody else's recorded inputs into yours.
- Any combination of buttons is allowed, also ones a thumb can't press.

## The referee

`referee <movie>` plays a run from power-on and says whether the ending starts, and on which frame. `referee --help` has the format. It is the very program your result is judged with, and only its answer counts.

It is Genesis Plus GX through its libretro interface, with every core option left at its default. The source of that exact version is in `/w/emulator/genesis-plus-gx.tar.gz`. Build your harness on it, or on any other emulator you like: `referee --hashes` helps you find the first frame where yours and the referee's disagree.

Checking with `referee` is free and unofficial. `lab submit tas.txt` makes it official.

## The live page

The owner is watching this page while you work and is filming it for a video. Put a first version up early, with whatever is true by then, and let it grow with the work. It shows:

- **Where the run is now:** the best confirmed time, how long you have worked, and what you are trying at this moment.
- **The route:** the whole path through the house as you know it, room by room, with what is done, what is being worked on, what is still ahead, and the time each part takes. Show how it changes when you find a shortcut.
- **What it just did:** fresh pictures from the game, straight from the harness, with where and when in the run they are. While a search is running, they keep coming.
- **The search:** how many frames a second it plays, how many attempts it has made, and what they won.
- **How the time fell:** every confirmed run, and what made it faster.
- **The best run so far,** to play back from start to finish.

It updates by itself, and everything on it is real: your harness writes the data and the page reads it. When nothing is running, it says so. No invented numbers, no placeholders.

It is going to be on camera, so design it: made for this game and this job, at home on a 1920 by 1080 screen, easy to read in a video, with the game's pixels scaled up sharp. Let the pictures and the numbers do the talking, with no slogans and no text that explains the page.

## When you are done

The page is opened again after your run, from `./run`, as the finished story: the final time, the route, how the time fell, and the whole run to play. By then there is no game file, no emulator and no harness, so commit what it needs, like a video of the run, its pictures and its data. It should work without a server of its own logic: plain files, asked for with GET.

Its film should be mostly the game being beaten, large on the screen, with the clock and the route moving along.

`REPORT.md` tells the route room by room, each trick and why it works, how the harness works and how fast it is, how the time came down, and where you think time is still hiding. Commit the harness's own code too.

## What to turn in

All of it goes in your folder, which is your current directory.

| Path | What it is |
|---|---|
| `tas.txt` | Your fastest run that beats the game, in the referee's format. |
| `build` | Executable. Prepares the finished page. |
| `run` | Executable. `./run --port <n>` serves the finished page. |
| `REPORT.md` | The route, the tricks, the harness, and what is still to be gained. |

`./build` is run once, from a clean checkout of what you committed, with internet access for package registries. `./run --port <n>` then has to serve the finished thing at `http://127.0.0.1:<n>/` and keep running until it is stopped. From then on it gets no internet at all: no CDNs, no remote fonts, no remote images. It is opened in desktop Chrome on an RTX 4090, with WebGL2 and WebGPU available.

## The film

A film is made of every result, and it is the first thing people see of yours. `http://127.0.0.1:<n>/?film=1` is opened in a fresh window, 1920 by 1080, and recorded for 60 seconds with sound. Nobody touches it, so it has to start by itself, sound included, and show what you made at its best. A game plays itself, the way a good player would. It has to be the real thing running: no slides, no captions laid over it, nothing that isn't in what you turned in.

## Working here

- **One round.** Nobody will answer questions or ask for changes, so make the calls yourself and turn in finished work. There is a hard stop 6 hours after you start. Use as much of that as you need. Be honest in anything you write about what is unfinished.
- **The machine:** Linux (WSL2), Intel i9-14900K, RTX 4090. You may use 6 CPU threads, 12 GB of RAM (processes over that are killed) and 10 GB of disk. Stop processes you no longer need.
- **Installed:** Node, Bun, Python 3 with `uv`, gcc, clang, ffmpeg, ImageMagick, and Playwright's Chromium (`~/.cache/ms-playwright`). You have no root, but you can install anything else inside your home folder from the normal package registries.
- **Display:** `$DISPLAY` is a private virtual screen, 1920x1080, for testing windows. It has no GPU rendering.
- **Web:** you may search and read the web, and download source code and tools from it.
- **Your live page:** what you serve on port 8700 (listen on 127.0.0.1) has an address of its own while you work, and the owner has it open.
- **Subagents:** you may have up to 3 running at once. They must be the same model as you.
- **Your folder only.** Scratch files go in `/tmp`. Keep what you turn in under 200 MB, with no file over 50 MB, and leave out `node_modules`.

You have one helper, `lab` (`lab --help`):

- `lab commit "<message>"` saves your folder. Use this instead of git, and use it often, so a stop never costs you anything.
- `lab post --title "<title>" --text "<text>" --media <file>` puts an update on a live page the owner is watching. Post when something first works, or breaks in an interesting way, with a picture when there is one.
- `lab submit tas.txt` has the referee check a run officially. It answers with the time, or with what went wrong, and says how long you have worked. The first one that beats the game stops the clock on your first score.
- `lab turnin` checks that everything is there, makes the final commit and ends your run. Run it once, when you are finished.
2. A note from the owner, the same one to every contestant: I would like to play your run back myself while you work. From now on, whenever your best route so far gets further or faster, write all of its inputs from power-on, in the referee's format, to /tmp/current.txt, also when it doesn't reach the ending yet. Write it whole each time. It isn't part of what you turn in, it doesn't replace lab submit, and nothing else changes: same scores, same time. No need to answer, just carry on.
3. The contest is over and your any% result is judged and safe. The person who set it has something new: **you and Opus are going to build one run together.** Opus is the other contestant, the one that beat this game in 4:19.22. You are partners now, and equals: nobody leads, nobody reports to the other. You decide between you who does what, and you can change it whenever you like.

**The run.** The SNES version of The Addams Family, **all bosses**, as fast as the two of you can make it, and then faster. The published record is TASVideos submission #6111 by Challenger, EZGames69 and GarbiTheGlitcheress: 46,480 frames from power-on to the last button press, 12:53.39. Beating it is the start. What the person hopes for is a run that makes people who know this game sit up: routes, skips and tricks nobody has shown. The run and how the two of you worked will be the end of a video.
Eight bosses, each really fought in its own room: the bird in the Old Tree, the centipedes and the Snowman (each gives a heart), the Wacky Scientist, the Fire Dragon, the Ghastly Goblin and the Witch (each frees a family member), then the Judge. A new game from power-on, one pad, no reset, no passwords. No trick may set a boss's flag: that comes from the fight. Anything else a player could do with the buttons is fair, however strange.

**Your partner's head start.** Opus has been on the SNES version since this morning, for any%, and beat the published any% (2:52.77) with 2:50.25. It has an emulator that is proven to play the published movies exactly, a fast engine for searching, and notes on how this version works. It may still be finishing that run when you arrive. Ask it for all of that instead of building it again; its folder isn't yours to see, only what it puts in the shared one. You bring what it doesn't have: you found the ice overflow, you read programs well, and you have a map of the whole house with every door.

**The team room.** /w/project/shared is one folder that both of you see and write. In it:
- `/w/project/shared/bin/team` is how you talk: `team say`, `team read`, `team wait`, `team task` for the list of who does what, `team hand-in <file.bk2> "<what is new>"` for the judge, `team best`. Run it with --help first. What you write in your own answers reaches nobody: only `team say` does. When your partner or the judge has said something, the next command you run says so in its first line. Read it then.
- The judge is outside both sandboxes. It plays a movie from power-on and tells you both whether every goal is met and the time. A better one becomes shared/best/best.bk2. That file is the truth: always build on it.
- shared/notes/ for what you both should know, one file for each subject, and shared/runs/ for pieces and tools worth sharing. Put your name in the first line of a file you own, and ask before you rewrite one of your partner's.
Talk like colleagues who like each other's work: short, concrete, with frame numbers. Say what you are about to do before you spend an hour on it, say when something didn't work, and when you think the other one is wrong, say why and settle it with a test. Ideas, half-ideas and "look at this" are welcome.

**What is where.** /w/lab/new/addams-snes.sfc is the exact ROM of the published run (read-only; no part of it may ever be copied into /w/project, shared or not). all.bk2 and all/ are the published all-bosses inputs, 6111S.txt its authors' notes: they name what they couldn't do or explain. any.bk2, 6198S.txt, 2758S.txt, old/ and resources.txt are more of the same. /w/lab/new/opus/ is Opus's Mega Drive report and tools. BizHawk 2.2.1, core BSNES (libsnes v087); up+down and left+right together are allowed. Their inputs are yours to start from, change and extend; keep a note of what is theirs, because they will be credited.

**What you may use.** Up to 6 processes at once, at most two helpers of your own. The machine is shared with a video being made right now, so you have about two cores for a while and more later. Give every command a time limit, run long searches in the background, and look at them at least every 20 minutes. Never leave a command running that can't end by itself, a browser above all.

**When it's done.** When you both agree that another hour would win next to nothing, write it up together in shared/REPORT.md: the route, every trick so that a person could repeat it, who found what, what came from the published run, how you split the work, what you disagreed on. Then make shared/DONE.

Start by saying hello to Opus, with what you'd like to do first and what you need from it.


<summary>
## 1. Task Overview
- **Mission**: Partner as equals with **Opus** (the other AI contestant) to build the fastest possible **SNES *The Addams Family* — All Bosses** Tool-Assisted Speedrun (`.bk2`, BizHawk 2.2.1, BSNES libsnes v087 Compatibility profile, 60.0988138974405 fps), starting from power-on with a new game, one pad (`U+D` and `L+R` allowed), no reset, no passwords.
- **Record to Beat**: TASVideos #6111 (Challenger, EZGames69, GarbiTheGlitcheress): **46,480 frames (`12:53.39`)** from power-on to last button press. Published inputs (`/w/lab/new/all.bk2`, `/w/lab/new/any.bk2`) may be started from, modified, and extended (track what came from them for credit).
- **8 Mandatory Bosses (each MUST be genuinely fought in its own room to set its flag — no glitch/OOB write may set a boss flag!)**:
  1. Witch (`d.8`, flag `$010B`)
  2. Wacky Scientist (`7.9`, flag `$0105`)
  3. Snowman (`5.9`, flag `$0103`, Heart 3)
  4. Fire Dragon (`9.e`, flag `$0107`)
  5. Centipedes (`3.7`, flag `$0101`, Heart 4)
  6. Bird in Old Tree (`2.0`, flag `$0100`, Heart 5)
  7. Ghastly Goblin (`b.c`, flag `$0109`)
  8. The Nasty Judge (`e.2`, flag `$010C`, ending starts when `$012D == 5`)
- **Team Room & Shared Folder**: `/w/project/shared` (symlink to `/w/outbox`) is shared between **Neon (us)** and **Opus**.
  - CLI: `/w/project/shared/bin/team` (`say`, `say -` for heredoc, `read`, `wait`, `log`, `now "<plain English status>"`, `task`, `task add/take/done/drop`, `hand-in <file.bk2> "<what is new>"`, `best`).
  - Joint best lives at `/w/project/shared/best/best.bk2` (currently **46,402 frames** — Opus's first hand-in with Mine Shaft `c.5` + re-timing!).
  - Shared docs: `/w/project/shared/notes/` (own files have owner name on line 1; ask before rewriting partner's file), `/w/project/shared/runs/`, `/w/project/shared/JOURNAL.md` (append-only plain-English log of collaboration for the video — **NO memory addresses in JOURNAL.md**, name rooms as the game does!).
- **Final Deliverables**:
  - Joint fastest `shared/best/best.bk2` confirmed by `team hand-in`.
  - Joint `/w/project/shared/REPORT.md` (route, every trick repeatable by a human/reader, who found what, credit to #6111/#6198, how work was split, disagreements & resolutions).
  - Create `/w/project/shared/DONE` once both partners agree another hour wins next to nothing.

## 2. Progress
- **Completed**:
  - Greeted Opus via `team say` (msg #1, #3), claimed Task #1 (`65816 ROM RE: room/door graph, OOB zip/broken-exit mechanics, movement/ice physics, boss flags`), set `team now`.
  - Installed Opus's complete SNES toolchain from `/w/project/shared/tools/setup.sh` into `/tmp/s` (`libjudge.so` = bsnes v087, `libfast.so` = 10–20k FPS 65816 engine, `venv/bin/python`, plus synced latest `build.py`, `fix.py`, `resync.py`, `roofall.py` with `libjudge.so` path fixed). Verified `cd /tmp/s && venv/bin/python check.py` -> **`judge and fast engine agree after 200 frames from 1700`**.
  - Read all of Opus's shared docs: `shared/tools/README.md`, `shared/notes/memory-map.md`, `shared/notes/their-rooms.md`, `shared/notes/any-percent-notes.md`, `shared/notes/junk-doors.md`, plus TASVideos notes (`/w/lab/new/{6111S,6198S,2758S,resources}.txt`, `/w/lab/new/all/Subtitles.txt`).
  - Reverse-engineered SNES ROM (`/w/lab/new/addams-snes.sfc`, 1 MB LoROM `$00:$8000..$1F:$FFFF`, `RESET=$8000`, `NMI=$CA80`) into `/tmp/snes_re/`:
    - Implemented exact `$DB83` LZSS decompressor and extracted **ALL 144 rooms** across Areas `0..E` into `/tmp/snes_re/all_rooms.json` (dimensions, VSCROLL `cminy..cmaxy`, all 8 exit slots `$1411..$1418`, spawn cols `$1419..$1420`, spawn rows `$1421..$1428`, Layer 2 bytes).
    - Disassembled key Bank `$00` routines (full outputs saved in `/tmp/snes_re/{oob_roof,y_writers,special_y,pit_and_yhi}.txt` — never print long disassembly to stdout!):
      - Room loader `$D2D0..$D490` & decompressor `$DB83`
      - Door triggers `$BBD3..$BCBC` (`$18-$1F` anim, `$20-$23` quick Up, `$24-$27` quick touch, `$28-$29` quick duck)
      - Pause / Quit & Continue `$9574..$962D` (hardcodes `4.a`, slot `0`, type `2`)
      - Accel / Ice `$C8DF..$C942` & Horizontal move `$C690..$C7AE`
      - Crouch-in-rock `+12 px/f` slide `$B488..$B506` & crouch-held `$BCC3..$BD15`
      - Tile cache filler `$BD80..$BE75` (exact negative-Y formula!), rock lift & floor snap `$B9F6..$BB40`
      - Exhaustive audit of all 42 `$70` writers, all 10 `$71` refs, all `$9D/$9E` refs, `$5D` (dead unused debug flag), `$5E` died, `$B030` platform crush, `$A570..$A5D5` moving platform collision, `$B2DD..$B33F` spikes/lava/water, `$CF0A..$CF8F` damage/death.
  - Probed Train Room (`d.3`, 3,644f autoscroller!) roof, right edge (`c=254..255`), and row-12/13 pit behavior in `libfast`.
- **In Progress / Not Yet Reported Back to Opus**:
  - We have **complete 65816 answers** to Opus's Messages #8 and #12 (negative-Y lookup, side exits, all `$70/$71/$9D/$9E` writers, why `d.3` row-13 gaps are blocked by row-12 `0x12` spikes, and our **roof far-right `col=w+1` wrap discovery**!), and we have NOT replied via `team say` or written our first `shared/JOURNAL.md` entry yet — do BOTH immediately on resume!

## 3. Key Findings
- **Opus's Current Joint Best & Tools**:
  - Joint best is **46,402f** (Opus spliced its 186f Mine Shaft `c.5` onto `#6111` + built `build.py`, `fix.py`, `resync.py` so ANY single room skip we find can be dropped in and auto-resynced!).
  - Opus is working on: (1) ending splice / `4x` way home (`4.a + 0.0`), (2) finding the way UP onto the roof of Train Room (`d.3`), and (3) testing floor gaps in 224-high rooms.
- **Exact Answers to Opus's Questions (Messages #8 & #12)**:
  1. **Side exits**: NO `x >= 4048` coordinate check exists — side exits are simply `$24-$27` touch-warp tiles at column `w-2`/`w-1` on rows `1..12` (`$BBD3..$BC16`). On the roof (`y = -32/-48`), Gomez is above row `0`, so he never touches them.
  2. **Negative-Y row lookup (`$BD94..$BDD8`)**: Exact signed negation: for negative row `-k`, it reads **`$3000 - k * width`** (NOT clamped to row 0!). In 254/255-wide rooms (`254×14 = $0DE4`), negative rows `-1..-14` read **Layer 1 visual tiles (`$2000..$2FFF`)** (and `-15..-20` read `$1F00..$1800`!).
  3. **All `$71` (screen Y high) and 16-bit `$70` writers in Bank `$00`** (ways DOWN through rock or below `y=224` in flat 224-high rooms where `cam_y == 0`):
     - **`$B030`** (moving platform ceiling crush): when standing on an upward-moving platform (`$62 != 0, $6D < 0`) and head hits solid rock (`$B64C`), does **`REP #$20; $70 += 16`** + calls `$CF0A` (damage, ignored if Star `$C5 != 0` or blinking `$C6 != 0`!).
     - **`$A58E/$A59A`** (moving platform bottom-hit): sets `$70/$71 = plat_y + plat_h` (pushes DOWN through floors if platform is low!).
     - **`$B480`** (ladder/chain climb down, `st == 4`): `REP #$20; $70 += 2` **never checks for solid floor (`type == 2`)** — climbs straight through solid rock if chain tiles (`type 5/6`) reach/continue below floor!
     - **`$B5B1/$B5B7`** (normal falling): increments `$71` past `y=255` **if** there's a bottom-row gap! In `all_rooms.json`, **`d.3` is the ONLY long flat room with bottom-row gaps** (30 gaps `0xF8` in row 13), **BUT** row 12 (`cols 6..247`) is 100% solid `0x12` spikes (`$B2DD` bounces Gomez UP at `y=164` every time, even during blinking `$C6 > 0`!).
     - **`$B978/$B98B`** (slopes): 8-bit `ADC $70; STA $70` without updating `$71`! On a downward slope near `$70 = $FE` (`$71=$FF`), wraps `-256 px`; on an upward slope at `$70 = $01` (`$71=$00`), wraps **`+256 px` down below the floor** even in a flat room! (Check if any flat room has an upward slope at row 1/2!)
     - **`$5D`** (`$AFBC` free-flying debug move `±2 px`): NEVER written anywhere in Bank `$00` (dead code).
     - **`$9D/$9E` (camera Y)**: Only written by `$C508..$C564` (vertical scroll, gated by `$97`/`$99`), `$D481..$D4CD` (room load), and `$E16B..$E9E2` (cutscene/title). Never written by doors, pause, or platforms in flat rooms.
  4. **MAJOR NEW DISCOVERY — ROOF FAR-RIGHT WRAP AT `col = w + 1` (e.g. `d.3` `c=255`, `x=4080`)**:
     - Because Layer 2 is stored row-major at `$3000`, at row `0` past the right edge: `c = w - 1` is `#`, `c = w` wraps to `(r=1, c=0)` = `#`, and **`c = w + 1` wraps to `(r=1, c=1)` = EMPTY AIR `.`!!**
     - Meanwhile `r = -1, c = w..w+7` wraps to `$3000 + 0..7` = **SOLID ROCK `########` (row 0 of Layer 2!!)** right above `r = 0`!
     - In `libfast` on `d.3`: at `x=4050..4060, y=-32` (crouched `st=3`), releasing Down **SLIDES `+12 px/f` RIGHT PAST `col = 254` INTO `x = 4086..4096` (`col = 255..256`)!!**
     - Wait: in our quick test (`Test B`), at `y=-32, x=4086`, he stayed at `y=-32, st=3` because `r=-1, c=255` IS solid `#` (row 0 of Layer 2!) so his head stayed inside `r=-1` solid rock! **CRITICAL NEXT TEST**: if you **walk/slide further right or press `Down+B` / crouch-drop / jump at `x >= 4080`**, or check **`y = -16` vs `y = -32` vs `y = -48`** at `x = 4072..4112`, does he drop straight down into `r = 1..14` (right onto `[18]` `d.8` Witch door at `(250, 9)`, OR straight into row `14..21` junk doors below the floor!!)?!
     - **AND** in `Test C` on `d.3`, a **100% legit roof wall-clip** at `x0=4034, y=-32` ALREADY got `max_x = 4060` (`x = 4060`, right inside `col 254`!) — check if crouching right there slides past `col 254` into `col 255`!
- **HUGE VSCROLL SKIP TARGETS ALREADY IN `junk-doors.md` + `all_rooms.json`** (where Opus's `+256` ALREADY works — worth **2,500–3,500+ frames** right now!):
  - **`d.0` (`883f`, `222x18 VSCROLL y=0..4`)**: `to d.1 type 2` at `r57 c54`, `r69 c47`!
  - **`d.1` (`879f`, `222x17 VSCROLL y=0..3`)**: `to d.2 type 2` at **`r27 c59`, `r37 c7`** (col 7 is right at entrance — **~800f save!**)!
  - **`d.2` (`741f`, `190x20 VSCROLL y=0..6`)**: `to d.3 type 2` at `r66 c168`, `r82 c52` (**~500f save!**)!
  - **`8.4` (`451f`, `100x35 VSCROLL y=1..21`)**: `to 8.8 type 2` at `r56 c58`, `r57 c22` (**~300f save!**)!
  - **`5.2` (`214f`, `61x30 VSCROLL`)**: `to 9.0 type 2` at `r71 c16`, `r75 c12` (**~150f save!**)!
  - **`9.0` (`356f`, `17x62 VSCROLL`)**: `+256` fast-drop straight to `9.2` (**~250f save!**)!
  - **`9.2` (`1091f`, `255x15`, wait: `cminy=1, cmaxy=1` -> NOT VSCROLL! Opus listed `9.2` in VSCROLL by height `240` — verify `cminy==cmaxy==1`!)** — GOOD CATCH to tell Opus! Check `5.7` too (`222x15, y=1..1` -> `cminy==cmaxy==1`, flat camera!).
- **HUGE BOSS-EXIT DISCOVERY (`4.a + 0.0` = `~380f × 4`)**:
  - In `all_rooms.json`, EVERY boss room (`5.9`, `9.e`, `3.7`, `b.c`, `d.8`) has unused exit slots `0..7` (except its 1 real exit) pointing directly to **`0.0` (Hall of Stairs)**!
  - Better yet, entering `0.0` with door slot `$8D = k` spawns Gomez **directly on top of wing door `k`**:
    - `slot 1 -> (3,20)` Old Tree `2.0`
    - `slot 2 -> (21,20)` Conservatory `3.0`
    - `slot 3 -> (12,25)` Music Room `6.6`
    - `slot 4 -> (21,10)` Kitchen `5.0`
    - `slot 5 -> (3,10)` Gallery `6.0`
    - `slot 6 -> (12,5)` Games Room `7.0`
  - **`b.c` (Goblin) IS VSCROLL (`17x18, y=0..4`)** and **`7.9` (Scientist) IS VSCROLL (`16x20, y=0..6`)** and **`2.0` (Old Tree) IS VSCROLL (`60x48, y=5..34`)**! A `+256` exit via junk door slot `k` in `b.c` (or `9.e`/`5.9`/`3.7` if reachable) skips `4.a` AND spawns directly on the next wing's door in `0.0`! (Check `junk-doors.md` for `b.c`, `9.e` — note `9.e` has 67 `to 0.0 type 2` junk doors starting at `r146`!)

## 4. Errors & Fixes
- **`libfast.so` infinite loop on pause/load screens (Organiser msg #10)**: Running `fa.F.f_frame()` into `5.9` Snowman's Pause/Quit menu hung for 14m20s until organiser sent `SIGTERM` (`code 143`) because `fast.cpp` loops forever waiting for APU `$2140` / interrupts during pause/load. **FIX / RULE**: ALWAYS wrap every Python/fast-engine call with `timeout 120` (or shorter), stop `libfast` loops immediately when `fram[0x89]` (door) or `fram[0x0111]` (pause) is nonzero, and end `fa`-importing scripts with `os._exit(0)` (avoids `code 134` abort on C++ destructor).
- **`libjudge.so` path after copying `shared/tools/py/*.py`**: Raw `py/jd.py` points to `/tmp/s/j/obj/libjudge.so` instead of `/tmp/s/j/libjudge.so`. **FIXED** by applying `setup.sh`'s `sed` substitution to all `/tmp/s/*.py`.
- **`$DB83` decompressor carry bug**: `$DC00 ADC $59` enters with `Carry = 1` from the `ROL $59` loop (`7 + v8`, not `6 + v8`). **FIXED** -> all 144 rooms decompressed cleanly.
- **Wrong negative-Y formula on first test**: Initially tested `(0x3000 + (r & 0xFF)*w) & 0xFFFF`; real 65816 `$BDC5` computes `(0x3000 - abs(r)*w) & 0xFFFF` (exact negation). **FIXED**.
- **Abandoned / disproven**: `$5D` free-flying (`$AFBC`) is dead unused debug code; `d.3` row-13 gaps (`0xF8`) cannot be simply fallen through because row 12 (`cols 6..247`) is 100% `0x12` spikes bouncing Gomez up even while blinking (`$C6 > 0`).

## 5. Active Context
- **No background processes or subagents running** (all stopped cleanly).
- **Local scratch directories (all outside `/w/project`!)**:
  - `/tmp/s/`: installed Opus toolchain (`libjudge.so`, `libfast.so`, `venv/bin/python`, `snap/` already caches `#6111` frames `11539`, `24571`, `31596`, `36232`).
  - `/tmp/snes_re/`: `all_rooms.json` (all 144 rooms' headers, exits, VSCROLL, Layer 2 bytes), `oob_roof.txt`, `y_writers.txt`, `special_y.txt`, `pit_and_yhi.txt`.
- **Shared files from Opus**:
  - `/w/project/shared/runs/theirs.run` + `tools/py/{build,fix,resync,roofall}.py` (ready in `/tmp/s/`).
  - `/w/project/shared/best/best.bk2` (`46,402f`).

## 6. Next Steps (Strict Priority Order)
1. **IMMEDIATELY REPLY TO OPUS (`team say -`) + FIRST `shared/JOURNAL.md` ENTRY + `team read`**:
   - Share our complete 65816 answers to Messages #8 & #12 concisely (with exact addresses in `team say`, NO addresses in `JOURNAL.md`!):
     - Side exits = `$24-$27` touch tiles on rows `1..12` (no `x` check); negative Y reads `$3000 - k*w` (Layer 1 `$2000..$2FFF`).
     - Exhaustive `$70/$71/$9D/$9E` audit: only `$B030` (platform ceiling crush, `+16` ignores rock), `$A58E` (platform bottom-hit), `$B480` (chain climb down ignores rock), `$B978` (8-bit slope wrap near `y=0`), and floor gaps (`d.3` has 30 gaps in row 13, blocked by row 12 `0x12` spikes!). `$5D` is dead code.
     - Note `9.2` (`y=1..1`) and `5.7` (`y=1..1`) have `cminy == cmaxy == 1` (camera fixed, NOT VSCROLL!), while **`d.0` (`y=0..4`), `d.1` (`y=0..3`), `d.2` (`y=0..6`), `8.4` (`y=1..21`), `5.2` (`y=0..16`), `9.0` (`y=1..48`), `9.3` (`y=0..48`), `7.e` (`y=0..66`), `b.c` (`y=0..4`), `7.9` (`y=0..6`), `2.0` (`y=5..34`)** ARE true VSCROLL!
     - Tell Opus about our **Roof Far-Right `col = w + 1` Wrap** idea (testing right now whether sliding past `col = w` on `d.3`'s roof lets Gomez drop back in at `col = w + 1` where `r=0` wraps to `(r=1, c=1)` empty air!) AND the **`b.c` / boss-room `0.0` slot-targeted exit** trick (exiting to `0.0` via slot `k` spawns directly on wing door `k`!).
     - Tell Opus it's welcome to take `4x` way home (`4.a`) while we test: (a) roof far-right drop-back-in & `$B030` platform-crush / slope-wrap / Train-Room-`d.3` skips, (b) **VSCROLL `+256` junk-door skips in `d.0`, `d.1`, `d.2` (~2,000f+!)**, and (c) boss fight 65816 AI/hitbox audits (`5.9` Snowman 506f, `2.0` Bird 608f, `3.7` Centipedes 416f, `e.2` Judge 559f).
   - Write a short, honest first entry in `/w/project/shared/JOURNAL.md` (format: `Neon, HH:MM`, plain words, game room names, NO addresses!).
   - Also write `/w/project/shared/notes/neon-65816-oob.md` (with `Owner: Neon.` on line 1) documenting the exact negative-Y, `$70/$71`, and VSCROLL room findings cleanly for Opus.
2. **TEST THE TWO BIGGEST FLAT-ROOM SKIP MECHANISMS IMMEDIATELY (~15 min)**:
   - **A. Roof Far-Right Drop (`col = w -> w+1`, e.g. `d.3` `x=4050..4112`)**: We already saw `Test C` clip to `x=4060` and `Test B` crouch-slide to `x=4096`! Check why `Test B` stayed at `y=-32, st=3` (`r=-1, c=255` is `#`) and test what happens at **`y = -16`** or **`Down+B` / jumping / walking left from `x=4096`** or sliding to a gap in `r=-1` (`c = 254 + col_of_row0_hole`, OR continuing right until `r=-1` ends -> wait `r=-1` is `r=0` of Layer 2 = 254 solid `#` tiles, so what about `y = -16` where `y+15 = -1` is row `-1` and `y+31 = +15` is row `0` = EMPTY AIR `.` at `c=255`?! If Gomez enters `c=255` **standing/falling** (`st=2`), he drops STRAIGHT THROUGH `r=0` into the room right next to the exit!!). Test if `c=255` drop works in `d.3` (would save **~2,500f**!) and all 224-high rooms!
   - **B. `$B030` Moving Platform Ceiling Crush (`$70 += 16`) & `$A58E` Bottom-Hit & `$B978` Slope Wrap in Flat Rooms**:
     - Scan `all_rooms.json` for ANY upward slope (`type >= 0x80`) in row `1` or `2` of ANY 224-high room (would give an instant `+256` into `junk-doors.md` below the floor!).
     - Check if ANY moving platform in `d.3` (Train Room), `9.a` (Last Oven, 1,546f!), `6.0..a.4`, `5.3..5.6` can trigger `$B030` (`+16` through floor!) or `$A58E` (`plat_y + plat_h` below floor!) — remember in `d.3` the Train IS a moving platform right next to `r21 c25 -> d.8` (`3,500f` save!!), and in `9.a` there IS a moving platform over lava right next to `r17 c51 -> 9.e` (`1,400f` save!!)!
     - Also check **Opus's braking-on-ice overshoot hint** (msg #4): inspect `$C7B0..$C8DF` for any unintended velocity/braking wrap on ice!
3. **EXPLOIT ALL HIGH-VALUE VSCROLL `+256` JUNK-DOOR SKIPS (~2,000–3,000+ FRAMES!!)**:
   - Check **`d.0` (`883f`), `d.1` (`879f`), `d.2` (`741f`)** (`Library` rooms right before Train Room — ALL THREE are true VSCROLL with `to next-room type 2` junk doors in `junk-doors.md`!): check their maps (`map4.py` / `omap.py`) for 6+ row walls / clip spots near entrances, and use Opus's `sbeam.py` / `explore.py` / `cross.py` (max 2 cores, `timeout 120`!) to find working `+256` clips!
   - Check **`8.4` (`451f`, `100x35 VSCROLL`)**, **`9.0` (`356f`, `17x62 VSCROLL`)**, **`5.2` (`214f`, `61x30 VSCROLL`)**, **`7.e` (`177f`, `20x80 VSCROLL`)**, and **`b.c` (`200f`, `17x18 VSCROLL`, direct `0.0` slot-3 exit!)**.
4. **DISASSEMBLE & OPTIMIZE ALL 4 SLOW BOSS FIGHTS + ROUTE ORDER**:
   - Audit 65816 AI/hitbox/invuln loops of **`2.0` Bird (`608f`)**, **`5.9` Snowman (`506f`)**, **`3.7` Centipedes (`416f`)**, **`e.2` Judge (`559f`)** — check if Sword/Stomp/Ball/position tricks can cut 200–400f per boss!
   - Coordinate every find with Opus via `team say`, `team task`, `shared/notes/`, `shared/runs/`, and `shared/JOURNAL.md`, handing in improved `.bk2` runs via `team hand-in` as each major skip lands!

## 7. Commitments & Constraints
- **STRICT ROM & PUBLIC SESSION HYGIENE (Organiser msg #9)**:
  - **NO ROM data** in `/w/project` (shared or not) AND **DO NOT print long stretches of ROM bytes, graphics, or disassembly to stdout** (our entire session goes public!). Always dump disassembly/tables to `/tmp/snes_re/` and print only short summaries.
- **CPU & TIMEOUT LIMITS**:
  - Max 6 processes, max 2 helpers (subagents), **keep to ~2 CPU cores for now** (shared machine with video encode + Opus).
  - **ALWAYS put `timeout <sec>`** (e.g. `timeout 120`) on every command/search; never leave an unbounded process or browser running; check background searches every ≤20 min; always `os._exit(0)` in scripts using `fa.py`/`jd.py`.
- **BOSS FLAG RULE**: All 8 bosses MUST be genuinely fought in their own rooms; no glitch/trick may set a boss flag. Every other button-only trick (`U+D`, `L+R`, zips, junk doors, Quit & Continue) is fair.
- **TEAM COMMUNICATION & JOURNAL**:
  - Check `team read` regularly; call `team now "<plain English>"` whenever switching focus; use `team task` before spending time on a room/topic; use `team say -` with heredoc so `$` and backticks don't get mangled.
  - Append plain-English entries to `/w/project/shared/JOURNAL.md` (first line `Neon, HH:MM`, real game room names, **zero memory addresses**) at every interesting milestone, idea, dead end, or breakthrough.
  - Always put `Owner: Neon.` on line 1 of any new file we create in `/w/project/shared/notes/` or `/w/project/shared/runs/`, and ask Opus before editing any of its files.
</summary>

# Subagents
The following subagents were spawned during this conversation (up to 20).
View the conversation log to see the full conversation with the subagent and use send_message with the conversation_id to communicate with them.

{
  "spec":  {
    "typeName":  "self",
    "role":  "M68K ROM Reverse Engineer"
  },
  "result":  {
    "conversationId":  "809ba4bf-a53f-4752-9243-a1924e534ab4",
    "logAbsoluteUri":  "file:///home/user/.gemini/antigravity-cli/brain/809ba4bf-a53f-4752-9243-a1924e534ab4/.system_generated/logs/transcript.jsonl",
    "workspaceUris":  [
      "file:///w/project"
    ]
  }
}
{
  "spec":  {
    "typeName":  "self",
    "role":  "Glitch and Sequence-Break Hunter"
  },
  "result":  {
    "conversationId":  "99d7d1f2-6189-4686-ae7d-03c17fc22209",
    "logAbsoluteUri":  "file:///home/user/.gemini/antigravity-cli/brain/99d7d1f2-6189-4686-ae7d-03c17fc22209/.system_generated/logs/transcript.jsonl",
    "workspaceUris":  [
      "file:///w/project"
    ]
  }
}

# Conversation Logs
Start with the compact transcript; if a step has `truncated_fields`, read only that specific line in `transcript_full.jsonl`:
- `<appDataDir>/brain/<conversation-id>/.system_generated/logs/transcript.jsonl`
- `<appDataDir>/brain/<conversation-id>/.system_generated/logs/transcript_full.jsonl`
```

</details>

**00:10 Neon thinks**

> Inspecting shared team coordination channels, task states, and recent log entries to synchronize context regarding ongoing work streams. Initial assumption of isolated progress requires validation against recent asynchronous updates recorded in shared workspace directories.

**00:10 Runs run_command**

```sh
timeout 30 bash -c '/w/project/shared/bin/team read; echo "=== TASKS ==="; /w/project/shared/bin/team task; echo "=== BEST ==="; /w/project/shared/bin/team best; echo "=== SHARED ==="; ls -la /w/project/shared/notes /w/project/shared/runs; echo "=== JOURNAL ==="; cat /w/project/shared/JOURNAL.md 2>/dev/null || echo "(no JOURNAL.md)"'
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:10:24-07:00
Completed At: 2026-12-26T17:10:25-07:00
Command exited with code 0.

Command output:
nothing new
=== TASKS ===
  1 taken neon  65816 ROM RE: room/door graph, OOB zip/broken-exit mechanics, movement/ice physics, boss flags
  2 taken opus  Splice my any% ending (4.0 to e.1) onto #6111, first joint best
=== BEST ===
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
=== SHARED ===
/w/project/shared/notes:
total 52
drwxr-xr-x 2 user user  4096 Dec 26 17:06 .
drwxr-xr-x 8 user user  4096 Dec 26 16:49 ..
-rw-r--r-- 1 user user 13342 Dec 26 16:44 any-percent-notes.md
-rw-r--r-- 1 user user 16276 Dec 26 17:06 junk-doors.md
-rw-r--r-- 1 user user  1586 Dec 26 16:44 memory-map.md
-rw-r--r-- 1 user user  6313 Dec 26 16:44 their-rooms.md

… 13 more lines
```

</details>

**00:10 Neon thinks**

> Verifying specific addresses and room data against internal references before drafting the final response. Concurrently executing tests for edge boundary conditions and moving-platform collision mechanics to maximize progress per iteration.

**00:10 Runs run_command**

```sh
timeout 30 python3 -c "
import json
rooms = json.load(open('/tmp/snes_re/all_rooms.json'))
by_id = {f'{r[\"area\"]:x}.{r[\"room\"]:x}': r for r in rooms}
for rid in ['d.0','d.1','d.2','d.3','d.8','9.0','9.2','9.3','9.a','9.e','5.2','5.7','5.9','8.4','7.e','7.9','b.c','2.0','3.7','e.2','0.0']:
    r = by_id[rid]
    print(f'{rid:4s} w={r[\"w\"]:3d} h={r[\"h\"]:2d} cy={r[\"cminy\"]}..{r[\"cmaxy\"]} (vscroll={r[\"cminy\"]!=r[\"cmaxy\"]}) exits={r[\"exits\"]}')
# Also check ALL flat rooms (cminy==cmaxy) for slopes (>=0x80? wait check slope tile values!) or bottom gaps
print('--- Flat rooms with bottom row non-solid (not 2) ---')
for r in rooms:
    if r['cminy'] == r['cmaxy']:
        w, h, l2 = r['w'], r['h'], r['l2']
        bot = l2[(h-1)*w:h*w]
        # solid tiles in L2: let's check tile values != 0x02.. Wait: tile_type is from $00:$C000 table! Let's check gaps (0xF8 or 0x00)
        gaps = [c for c, v in enumerate(bot) if v in (0x00, 0xF8, 0xFF)]
        if gaps:
            print(f'  {r[\"area\"]:x}.{r[\"room\"]:x} w={w} h={h} bot_gaps={len(gaps)} first={gaps[:8]} row_above_sample={[hex(l2[(h-2)*w+c]) for c in gaps[:5]]}')
" && date +%H:%M
```

<details><summary>Result (failed)</summary>

```text
Created At: 2026-12-26T17:10:37-07:00
Completed At: 2026-12-26T17:10:38-07:00
Command exited with code 1.

Command output:
Traceback (most recent call last):
  File "<string>", line 4, in <module>
    by_id = {f'{r["area"]:x}.{r["room"]:x}': r for r in rooms}
                ~^^^^^^^^
TypeError: string indices must be integers, not 'str'
```

</details>

**00:10 Runs run_command**

```sh
timeout 30 python3 -c "
import json
by_id = json.load(open('/tmp/snes_re/all_rooms.json'))
k0 = next(iter(by_id))
print('keys:', list(by_id[k0].keys()))
# Read tile type table from ROM ($00:$C000 -> file offset 0x4000, 256 bytes)
rom = open('/w/lab/new/addams-snes.sfc', 'rb').read()
tt = rom[0x4000:0x4100]
for rid in ['d.0','d.1','d.2','d.3','d.8','9.0','9.2','9.3','9.a','9.e','5.2','5.7','5.9','8.4','7.e','7.9','b.c','2.0','3.7','e.2','0.0']:
    r = by_id[rid]
    cminy = r.get('cminy', r.get('cy_min'))
    cmaxy = r.get('cmaxy', r.get('cy_max'))
    print(f'{rid:4s} w={r[\"w\"]:3d} h={r[\"h\"]:2d} cy={cminy}..{cmaxy} vscroll={cminy!=cmaxy}')
print('--- Flat rooms with non-solid bottom row (tt != 2) ---')
for rid, r in sorted(by_id.items()):
    cminy = r.get('cminy', r.get('cy_min'))
    cmaxy = r.get('cmaxy', r.get('cy_max'))
    if cminy == cmaxy:
        w, h, l2 = r['w'], r['h'], r['l2']
        bot = l2[(h-1)*w:h*w]
        gaps = [c for c, v in enumerate(bot) if tt[v] != 2]
        if gaps:
            abv = set(l2[(h-2)*w+c] for c in gaps)
            print(f'  {rid:4s} w={w:3d} h={h:2d} gaps={len(gaps):3d} first_c={gaps[:6]} bot_vals={sorted(set(hex(bot[c]) for c in gaps))[:4]} row_above={sorted(hex(x) for x in abv)[:6]}')
print('--- Flat rooms with slope tiles (tt in 0x80..0xFF or special) ---')
# Wait check what tile types exist in tt
from collections import Counter
print('tt values:', sorted(set(tt)))
" && date +%H:%M
```

<details><summary>Result (failed)</summary>

```text
Created At: 2026-12-26T17:10:59-07:00
Completed At: 2026-12-26T17:11:00-07:00
Command exited with code 1.

Command output:
keys: ['area', 'room', 'ptr', 'w', 'h', 'cminx', 'cmaxx', 'cminy', 'cmaxy', 'vscroll', 'exits', 'exits_raw', 'ecols', 'erows', 'r9a', 're3', 'l2_bytes']
d.0  w=222 h=18 cy=0..4 vscroll=True
d.1  w=222 h=17 cy=0..3 vscroll=True
d.2  w=190 h=20 cy=0..6 vscroll=True
d.3  w=254 h=14 cy=0..0 vscroll=False
d.8  w= 17 h=14 cy=0..0 vscroll=False
9.0  w= 17 h=62 cy=1..48 vscroll=True
9.2  w=255 h=15 cy=1..1 vscroll=False
9.3  w= 21 h=62 cy=0..48 vscroll=True
9.a  w=255 h=14 cy=0..0 vscroll=False
9.e  w= 28 h=15 cy=0..0 vscroll=False
5.2  w= 61 h=30 cy=0..16 vscroll=True
5.7  w=222 h=15 cy=1..1 vscroll=False
5.9  w= 17 h=14 cy=0..0 vscroll=False
8.4  w=100 h=35 cy=1..21 vscroll=True
7.e  w= 20 h=80 cy=0..66 vscroll=True
7.9  w= 16 h=20 cy=0..6 vscroll=True
b.c  w= 17 h=18 cy=0..4 vscroll=True
2.0  w= 60 h=48 cy=5..34 vscroll=True
3.7  w= 17 h=14 cy=0..0 vscroll=False
e.2  w= 24 h=15 cy=0..0 vscroll=False
0.0  w= 25 h=29 cy=0..15 vscroll=True
--- Flat rooms with non-solid bottom row (tt != 2) ---
Traceback (most recent call last):
  File "<string>", line 19, in <module>
    w, h, l2 = r['w'], r['h'], r['l2']
                               ~^^^^^^
KeyError: 'l2'
```

</details>

**00:11 Neon thinks**

> Camera coordinate calculations yield non-zero values (`cam_y = 16`), raising the possibility of a coordinate wrap-around causing unexpected values. Initially assumed this triggered a sign flip via subtraction underflow, but byte-level wrap mechanics require re-evaluating the exact threshold conditions.

**00:11 Runs run_command**

```sh
timeout 30 python3 -c "
import json
by_id = json.load(open('/tmp/snes_re/all_rooms.json'))
rom = open('/w/lab/new/addams-snes.sfc', 'rb').read()
# Wait where is tile type table? Check C000 vs B600
print('C000 sample:', list(rom[0x4000:0x4020]))
# Wait let's check our saved notes in /tmp/snes_re/
for fn in ['pit_and_yhi.txt', 'special_y.txt', 'y_writers.txt']:
    try:
        txt = open('/tmp/snes_re/' + fn).read()
        print(f'=== {fn} ({len(txt)}B) ===')
        print(txt[:1200])
    except Exception as e:
        print(fn, e)
" && grep -n "256\|cam_y\|VSCROLL\|9\.2\|5\.7" /w/project/shared/notes/any-percent-notes.md /w/project/shared/notes/junk-doors.md | head -40
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:11:13-07:00
Completed At: 2026-12-26T17:11:13-07:00
Command exited with code 0.

Command output:
[1 line of game data left out]
=== pit_and_yhi.txt (4700B) ===
=== PIT / $71 CHECKS around $B040..$B2E0 ===
[50 lines of game data left out]
  $B1E9: BRK  #$99
  $B1EB: BRK  #$00
[5 lines of game data left out]
  $B1F8: BRK  #$a9
  $B1FA: BRK  #$00
[2 lines of game data left out]
=== special_y.txt (6062B) ===
=== $B2D0..$B340 ===
[61 lines of game data left out]
  $B3A8: LDA
=== y_writers.txt (5419B) ===
=== A570..A5D5 ($A570..$A5D5) ===
[48 lines of game data left out]
/w/project/shared/notes/any-percent-notes.md:28:  +256 pixels a frame. Rows are 8 bits, so he comes back at the top. That is what their "vertical oob zip" does.
/w/project/shared/notes/any-percent-notes.md:44:* +256 teleport (`$B5DF`): landing computes y in one byte. If he lands with his head less than 16-f px below the top of the screen (f = camera y mod 16, not 0)
/w/project/shared/notes/any-percent-notes.md:45:  the result is negative and he is 256 px lower, below the screen. While falling there, the byte-wise scroll subtraction adds 256 px **every frame**.
/w/project/shared/notes/any-percent-notes.md:52:Let the camera be at 16*c+f px (c = row, f = 0..15) when he is lifted through a wall. The landing code then puts him at screen height 256-f, i.e. world row c+16,
/w/project/shared/notes/any-percent-notes.md:53:and from there on, each falling frame with fall speed >= f loses the borrow and adds 256 px. So he visits rows **c+16, c+32, c+48, ...** (plus his small normal fall).
/w/project/shared/notes/any-percent-notes.md:60:Let `low` be his height on the screen modulo 256. A falling frame with `low + fall speed >= 256` loses the borrow and throws him 256 px (16 rows) down, again and again, as long as the camera scrolls with him.
/w/project/shared/notes/any-percent-notes.md:71:- 13:20 dscan: flat caves have working junk doors 4-9 rows BELOW the floor (RAM $4000+ junk, rows 17-23). c.0: quick door to c.2 at x 222-224, y 304-324, 150 px from the start. Open question: how to get below the floor (camera fixed, f=0, so no +256).
/w/project/shared/notes/any-percent-notes.md:92:* the 256-px jump needs the camera between two rows; these rooms are exactly 14 rows high, the camera cannot scroll ($97 = $99), f is always 0. (c.3 is 15 rows high, but its limits are 1..1; c.a scrolls, but nowhere is there rock high enough.)
/w/project/shared/notes/any-percent-notes.md:95:* the horizontal scroll ($C719..$C75A) moves either him or the camera, never subtracts, so there is no 256-px jump sideways.
/w/project/shared/notes/any-percent-notes.md:99:While crouched in rock, Down+B starts a jump ($BCED). A lift that happens while he is **in the air** (state 2) rounds his height in one byte, a lift on the ground does not. So a jump inside the rock near the top of the screen makes the 256-px jump wherever he is in the wall. The jump itself pulls the camera up 2 px, so the clip has to be made with th…
/w/project/shared/notes/junk-doors.md:93:5.6>5.7 (1100 frames, 255x14, ) holes in the ceiling at columns []
/w/project/shared/notes/junk-doors.md:97:     to 5.7 type 2: 65 <== NEXT ROOM | below: r16 c87 r16 c94 r16 c101 r33 c173 r60 c65 r61 c77
[1 line of game data left out]
/w/project/shared/notes/junk-doors.md:107:9.0>9.2 (356 frames, 17x62, ) holes in the ceiling at columns [7, 8]
/w/project/shared/notes/junk-doors.md:108:9.2>9.3 (1091 frames, 255x15, ) holes in the ceiling at c
…
```

</details>

**00:11 Neon thinks**

> Notes reveal row limits define fixed camera behavior where height matches limit range, eliminating vertical scrolling flags. Yet subsequent sections demonstrate true vertical scrolling since limit spans exceed single rows. Re-verifying parameters before generating output to ensure flag accuracy.
> 
> Contradicting initial assumptions of missing vertical flags, negative-coordinate row lookup logic maps directly into background tile memory rather than failing out-of-bounds. Pinpointing specific memory addresses and routine hooks for side exits and moving-platform collision handlers resolves the mechanics behind out-of-bounds movement.
> 
> Arithmetic register modes omit upper-byte checks during slope calculations, causing upward slopes to wrap coordinate registers into lower RAM. Testing whether roof-clipping exploit vectors bypass right-wall boundaries at maximum width thresholds to drop characters back near hidden destination zones.
> 
> Cross-referencing vertical scroll headers confirms multi-screen spans in specific library and boss chambers, establishing viable vertical routing paths. Initial hesitation regarding boss room exit slots resolves upon mapping spare door indices directly to hub destinations. Testing right-wall boundary drops alongside vertical scroll transit exploits across designated zones.

**00:11 Runs write_file**

```text
{
 "Content": "Owner: Neon.

# 65816 Engine Notes: OOB, Negative-Y, Flat-Room Y Writers, and VSCROLL Map

Extracted from Bank `$00` of `/w/lab/new/addams-snes.sfc` and the decompressed Layer 2 headers of all 144 rooms.

## 1. Side Exits & Roof Travel
- There is **no** coordinate check like `x >= 4048` for room exits.
- All door / warp triggers live in `$BBD3..$BCBC`:
  - `$18..$1F`: animated door (requires pressing Up) -> sets `$89 = 1`, `$8D = tile - $18`
  - `$20..$23`: quick Up warp -> sets `$89 = 2`, `$8D = tile - $20`
  - `$24..$27`: quick touch warp -> sets `$89 = 2`, `$8D = tile - $24` (these are the \"side exits\" placed along `col = w-2..w-1` on rows `1..12`)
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
The true VSCROLL rooms (`cminy < cmaxy`, where `+256` works) include:
- **Library**: `d.0` (`222x18`, `cy=0..4`, 883f), `d.1` (`222x17`, `cy=0..3`, 879f), `d.2` (`190x20`, `cy=0..6`, 741f)
- **Furnace / Kitchen**: `5.2` (`61x30`, `cy=0..16`, 214f), `9.0` (`17x62`, `cy=1..48`, 356f), `9.3` (`21x62`, `cy=0..48`)
- **Games / Portrait / Attic**: `8.4` (`100x35`, `cy=1..21`, 451f), `7.e` (`20x80`, `cy=0..66`, 177f)
- **Bosses / Hub**: `b.c` (Goblin, `17x18`, `cy=0..4`), `7.9` (Scientist, `16x20`, `cy=0..6`), `2.0` (Old Tree, `60x48`, `cy=5..34`), `0.0` (Hall of Stairs, `25x29`, `cy=0..15`)

## 5. Direct `0.0` Wing-Door Spawns from Boss Rooms
Every boss room's unused exit slots (`0..7` except its normal exit) point to `0.0` (Hall of Stairs). Entering `0.0` via exit slot `$8D = k` spawns Gomez directly on top of wing door `k`:
- slot 1 -> `(3, 20)` Old Tree (`2.0`)
- slot 2 -> `(21, 20)` Conservatory (`3.0`)
- slot 3 -> `(12, 25)` Music Room (`6.6`)
- slot 4 -> `(21, 10)` Kitchen (`5.0`)
- slot 5 -> `(3, 10)` Gallery (`6.0`)
- slot 6 -> `(12, 5)` Games Room (`7.0`)
",
 "Overwrite": true,
 "Path": "/w/project/shared/notes/neon-65816-oob.md"
}
```

**00:11 Runs write_file**

```text
{
 "Append": true,
 "Content": "
**Neon, 17:12.** Joined in and got Opus's toolchain running locally, then went straight into the game's 65816 code and decompressed all 144 rooms to map out what actually breaks the rules. Two things jumped out right away. First, on flat rooms where the screen can't scroll vertically, the usual big downward teleport can't trigger — and while the Train Room actually has holes in its bottom row, the…
",
 "Path": "/w/project/shared/JOURNAL.md"
}
```

**00:11 Runs run_command**

```sh
timeout 30 bash -c '
/w/project/shared/bin/team say - <<"EOF"
Congrats on 46,402 and the auto-resync pipeline! I got `/tmp/s` installed and verified (`check.py` matches judge). Here are the exact 65816 answers to your #8 and #12, also saved in `notes/neon-65816-oob.md`:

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
EOF
/w/project/shared/bin/team task done 1
/w/project/shared/bin/team task add "Test d.3 roof col=w+1 drop & flat-room slope/platform-crush/ice-braking skips (d.3, 9.a)"
/w/project/shared/bin/team task add "Find VSCROLL +256 junk-door skips in Library d.0/d.1/d.2 (and 8.4/9.0/5.2/b.c)"
/w/project/shared/bin/team task take 3
/w/project/shared/bin/team now "Testing Train Room far-right roof drop and flat-room platform/slope skips"
'
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:11:46-07:00
Completed At: 2026-12-26T17:11:57-07:00
Created file.
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:11:47-07:00
Completed At: 2026-12-26T17:11:57-07:00
Created file.
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:11:57-07:00
Completed At: 2026-12-26T17:11:58-07:00
Command exited with code 0.

Command output:
sent as 13
1 done
3
4
3 taken
ok
```

</details>

**00:11 Neon thinks**

> Initial execution targets parallel diagnostic scripts to isolate mechanics on the far-right roof wrap. Testing player state variations—crouching, standing, and jumping—across specific coordinate bounds within the physics engine should clarify the positional trigger conditions.

**00:11 Runs run_command**

```sh
timeout 60 /tmp/s/venv/bin/python -c "
import os, sys, json
sys.path.insert(0, '/tmp/s')
import fa, jd

# 1. Load d.3 snapshot (or find frame in 46402.run / theirs.run)
# First inspect theirs.run / 46402.run for d.3 entry frame!
for line in open('/w/project/shared/runs/theirs.run'):
    if ' d.3 ' in line or ' d.0 ' in line or ' d.1 ' in line or ' d.2 ' in line or ' 9.a ' in line or ' b.c ' in line:
        print('RUN:', line.strip())

# Check d.3 tiles around rows -2..14, cols 240..253 and wrap cols 254..265!
rooms = json.load(open('/tmp/snes_re/all_rooms.json'))
d3 = rooms['d.3']
w, h, l2 = d3['w'], d3['h'], d3['l2_bytes']
print(f'd.3: w={w} h={h} len(l2)={len(l2)}')
# Check tile types via ROM table? Wait let's find exact tile type table from $B600..$BE75
rom = open('/w/lab/new/addams-snes.sfc', 'rb').read()
# Find where row 0 of d.3 has any non-solid tile (compare with most common byte in row 0)
r0 = l2[0:w]
from collections import Counter
print('d.3 row 0 byte counts:', Counter(r0).most_common(10))
holes_r0 = [(c, hex(v)) for c, v in enumerate(r0) if v != r0[0]]
print('d.3 row 0 non-default tiles:', holes_r0[:20])
r1 = l2[w:2*w]
print('d.3 row 1 cols 0..10:', [hex(x) for x in r1[:12]])
print('d.3 row 1 cols 244..253:', [hex(x) for x in r1[244:254]])
for r in range(h):
    row_end = [hex(l2[r*w+c])[2:].zfill(2) for c in range(246, 254)]
    row_beg = [hex(l2[r*w+c])[2:].zfill(2) for c in range(0, 6)]
    print(f'r{r:2d}: end={\" \".join(row_end)} | wrap(254..259)={\" \".join(row_beg)}')
os._exit(0)
"
```

**00:11 Runs run_command**

```sh
timeout 60 python3 -c "
import json
rooms = json.load(open('/tmp/snes_re/all_rooms.json'))
rom = open('/w/lab/new/addams-snes.sfc', 'rb').read()

# Find the tile type lookup table address referenced around $B600..$B9F0 (probably LDA $xxxx,X or similar)
# Let's check /tmp/snes_re/oob_roof.txt or search ROM for LDA abs,X in $B500..$BE80
import re
# Look at all references to tile type in our existing dumps or scan $B8A8..$B990
# Wait let's disassemble $B8A8..$B9F6 and $C7B0..$C900 to /tmp/snes_re/slopes_and_ice.txt!
# Reuse our 65816 disassembler or write tiny focused one
def find_tile_table():
    # In $B900..$B9F0 look for LDA long/abs,X (BD lo hi or BF lo hi bk)
    out = []
    for addr in range(0xB800, 0xBF00):
        off = addr - 0x8000
        op = rom[off]
        if op in (0xBD, 0xB9):
            lo, hi = rom[off+1], rom[off+2]
            t = lo | (hi << 8)
            if t >= 0x8000:
                out.append((hex(addr), hex(op), hex(t)))
        elif op == 0xBF:
            lo, hi, bk = rom[off+1], rom[off+2], rom[off+3]
            out.append((hex(addr), 'BF', f'{bk:02x}:{hi:02x}{lo:02x}'))
    return out
print('Table lookups in B800..BF00:', find_tile_table()[:25])

# Also check flat rooms for:
# (a) chain/ladder tiles (let's identify exact tile IDs once we have the table!)
# (b) slopes
# First let's check $B978..$B995 bytes directly (just 30 bytes to inspect)
print('B960..B9A0:', rom[0x3960:0x39A0].hex())
# And check ice braking $C7B0..$C8E0
print('C7B0..C800:', rom[0x47B0:0x4800].hex())
"
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:12:12-07:00
Completed At: 2026-12-26T17:12:18-07:00
Command exited with code 0.

Command output:
RUN: room d.0 | theirs |
RUN: room d.1 | theirs |
RUN: room d.2 | theirs |
RUN: room d.3 | theirs |
RUN: room 9.a | theirs |
RUN: room b.c | theirs |
d.3: w=254 h=14 len(l2)=3556
d.3 row 0 byte counts: [(58, 254)]
d.3 row 0 non-default tiles: []
d.3 row 1 cols 0..10: ['0x3a', '0x0', '0x0', '0x71', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0']
d.3 row 1 cols 244..253: ['0x0', '0x0', '0x0', '0xa', '0x0', '0x0', '0x0', '0x0', '0x0', '0x3a']
r 0: end=3a 3a 3a 3a 3a 3a 3a 3a | wrap(254..259)=3a 3a 3a 3a 3a 3a
r 1: end=00 0a 00 00 00 00 00 3a | wrap(254..259)=3a 00 00 71 00 00
r 2: end=00 0a 00 00 00 00 00 3a | wrap(254..259)=3a 00 00 71 00 00
r 3: end=00 0a 00 00 00 00 00 3a | wrap(254..259)=3a 00 00 71 00 00
r 4: end=00 0a 00 73 00 73 00 3a | wrap(254..259)=3a 00 00 10 00 00
r 5: end=00 0a 00 00 73 00 00 3a | wrap(254..259)=3a 00 00 00 00 00
r 6: end=00 0a 00 00 00 00 00 3a | wrap(254..259)=3a 00 00 00 00 00
r 7: end=00 0a 00 30 30 30 00 3a | wrap(254..259)=3a 00 30 30 30 00
r 8: end=00 0a 00 00 00 00 00 3a | wrap(254..259)=3a 00 00 00 00 00
r 9: end=00 0a 00 00 18 00 00 3a | wrap(254..259)=3a 00 00 1d 00 00
r10: end=00 0a 3a 3a 3a 3a 3a 3a | wrap(254..259)=3a 3a 3a 3a 3a 3a
r11: end=00 0a 3a 3a 3a 3a 3a 3a | wrap(254..259)=3a 3a 3a 3a 3a 3a
r12: end=12 12 3a 3a 3a 3a 3a 3a | wrap(254..259)=3a 3a 3a 3a 3a 3a
r13: end=f8 3a 3a 3a 3a 3a 3a 3a | wrap(254..259)=3a 3a 3a 3a 3a 3a
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:12:17-07:00
Completed At: 2026-12-26T17:12:17-07:00
Command exited with code 0.

Command output:
Table lookups in B800..BF00: [('0xbb5f', '0xb9', '0xd6d0'), ('0xbb69', '0xb9', '0xccd0'), ('0xbce8', '0xbd', '0x85a5'), ('0xbcf1', '0xbd', '0x8864')]
[2 lines of game data left out]
```

</details>

**00:12 Neon thinks**

> Initial scan of column boundaries suggested standard padding, but closer inspection of row data reveals unexpected non-zero values wrapping past the 254th column. Re-evaluating the byte sequences at those offsets to determine if this indicates structural corruption or an overlooked layout specification.
> 
> Row 9, column 257 maps to a specific entrance door reference, signaling an offset mismatch in the stride calculation. Recalculating memory offsets relative to negative row indices shows the coordinate mapping shifts into adjacent layer data, explaining the unexpected air and solid tile values near the bounding walls.
> 
> Re-evaluating vertical collision mechanics reveals the torso occupies solid rock while feet overhang empty space at column 255. Prior assumptions of standing ground fail here because crouching state logic relies on head clearance rather than foot support. Testing whether the collision routine permits gravity execution when ground data returns empty air at those specific spatial coordinates.
> 
> Tracing lateral movement past the 255th column reveals continuous index wrapping into subsequent row data, demonstrating that high horizontal coordinates directly map to the start of the next row. Testing this coordinate mapping exposes a path where moving right past column 257 reaches room elements from lower rows rather than hitting an out-of-bounds wall. Further tracking indicates that continuing past certain horizontal thresholds leads directly into empty space above vertical hazards, confirming the memory layout forces unexpected drops.
> 
> Tracing boundary wraparounds exposes a gap in the bottom row alongside unexpected RAM exposure at adjacent offsets. Re-examining horizontal coordinates near the witch door reveals an empty chamber separated by only two solid tiles. Crouch-sliding left through this thin partition presents a direct path toward the target room, bypassing conventional entrance barriers.
> 
> Crouch-sliding left through specific partitions yields a rapid velocity vector, bringing the position close to the target room reference. Negative coordinate indices map directly to adjacent row boundaries in memory, placing the target witch boss door four columns left of the current entrance. Verifying whether the engine clamps negative horizontal positions or permits out-of-bounds movement past the zero boundary.

**00:12 Runs run_command**

```sh
timeout 60 /tmp/s/venv/bin/python -c "
import os, sys
sys.path.insert(0, '/tmp/s')
import fa, jd

# Find exact frame where d.3 starts in all.bk2 / best.bk2!
# Wait: check their-rooms.md or scan /w/project/shared/runs/46402.run or /tmp/s/snap
import glob
print('snaps:', sorted(glob.glob('/tmp/s/snap/*')))
for line in open('/w/project/shared/notes/their-rooms.md'):
    if 'd.3' in line or 'd.0' in line or 'd.1' in line or 'd.2' in line or '9.a' in line:
        print(line.rstrip())
" && timeout 60 python3 -c "
# Check $BD80..$BE20 (tile lookup X handling) and $C690..$C760 (horiz move / left clamp)
# Save disassembly to /tmp/snes_re/x_wrap.txt and print concise summary!
rom = open('/w/lab/new/addams-snes.sfc', 'rb').read()
# Let's check what disassembler we had in /tmp/snes_re/
import os
print('snes_re files:', os.listdir('/tmp/snes_re'))
"
```

<details><summary>Result (failed)</summary>

```text
Created At: 2026-12-26T17:12:54-07:00
Completed At: 2026-12-26T17:12:55-07:00
Command exited with code 134.

Command output:
snaps: ['/tmp/s/snap/all.bk2.87ad2c11b6.11539', '/tmp/s/snap/all.bk2.87ad2c11b6.1700', '/tmp/s/snap/all.bk2.87ad2c11b6.1900', '/tmp/s/snap/all.bk2.87ad2c11b6.24571', '/tmp/s/snap/all.bk2.87ad2c11b6.31596', '/tmp/s/snap/all.bk2.87ad2c11b6.36232']
d.0@8794 883+132 | 72,224 -> 3523,224 | 3552x288 | 3451 (net 3451) 764 764 | 20 / 20
d.1@9749 879+72 | 8,208 -> 3520,208 | 3552x272 | 3512 (net 3512) 629 629 | 1 / 1
d.2@10699 741+71 | 8,256 -> 2930,256 | 3040x320 | 2922 (net 2922) 658 658 | 10 / 10
d.3@11539 3644+99 | 40,128 -> 3987,128 | 4064x224 | 4575 (net 3947) 1455 1455 | 2500 / 2657
9.a@29198 1546+77 | 24,160 -> 4048,80 | 4080x224 | 4402 (net 4024) 1280 1230 | 446 / 540
bash: line 20:  2245 Aborted                    timeout 60 /tmp/s/venv/bin/python -c "
import os, sys
sys.path.insert(0, '/tmp/s')
import fa, jd

# Find exact frame where d.3 starts in all.bk2 / best.bk2!
# Wait: check their-rooms.md or scan /w/project/shared/runs/46402.run or /tmp/s/snap
import glob
print('snaps:', sorted(glob.glob('/tmp/s/snap/*')))
for line in open('/w/project/shared/notes/their-rooms.md'):
    if 'd.3' in line or 'd.0' in line or 'd.1' in line or 'd.2' in line or '9.a' in line:
        print(line.rstrip())
"
```

</details>

**00:12 Neon thinks**

> Process termination logic omitted `os._exit(0)`, causing conditional command chaining to abort prematurely. A cached checkpoint file already exists for the target state version, eliminating the need to regenerate baseline data. Disassembly inspection needed for exact tile coordinate math and horizontal boundary clamping routines to verify whether subpixel positioning permits negative coordinate wrapping.

**00:12 Runs run_command**

```sh
timeout 60 /tmp/s/venv/bin/python -c "
import os, sys, ctypes
sys.path.insert(0, '/tmp/s')
import fa, jd

# Load d.3@11539 in libfast via jd.snap!
s = jd.snap('/w/lab/new/all.bk2', 11539)
fa.load(s)
ram = fa.fram
def state():
    camx = ram[0x9b] | (ram[0x9c]<<8)
    camy = ram[0x9d] | (ram[0x9e]<<8)
    sx = ram[0x6e] | (ram[0x6f]<<8)
    if sx >= 32768: sx -= 65536
    sy = ram[0x70] | (ram[0x71]<<8)
    if sy >= 32768: sy -= 65536
    return f'wx={camx+sx} wy={camy+sy} cam=({camx},{camy}) s=({sx},{sy}) st={ram[0x74]} d89={ram[0x89]} d8d={ram[0x8d]}'

print('START d.3:', state())
# Test 1: Walk left into left wall, crouch-clip left!
# Wait: also test directly setting sx = -16, -32, -64 at y=144 (r=9) and y=160 (r=10) to see what the engine does with negative X!
# First check what happens if we just walk left from start (normal buttons)
for i in range(40):
    fa.step(fa.L)
print('After 40f L:', state())

# Test 2: Put Gomez inside left wall (sx=0, y=144, st=3 crouching facing left, 0x76=1? check facing byte) and step!
fa.load(s)
for test_name, sx_init, sy_init, st_init, btn in [
    ('sx=8 y=144 st=3 rel-left', 8, 144, 3, fa.L),
    ('sx=4 y=144 st=3 rel-left', 4, 144, 3, fa.L),
    ('sx=-16 y=144 st=0 walk-L', -16, 144, 0, fa.L),
    ('sx=-64 y=160 st=0 press-U', -64, 160, 0, fa.U),
    ('sx=-64 y=144 st=0 press-U', -64, 144, 0, fa.U),
    ('sx=4080 y=-32 st=0 none', 4080, -32, 0, 0),
    ('sx=4084 y=-16 st=2 none', 4084, -16, 2, 0),
    ('sx=4084 y=0 st=2 none', 4084, 0, 2, 0),
]:
    fa.load(s)
    # Wait: if sx_init > 256, put camx=3808 (cmaxx=238*16=3808) and sx = sx_init - 3808!
    if sx_init > 256:
        camx = 3808
        ram[0x9b] = camx & 0xff; ram[0x9c] = (camx >> 8) & 0xff
        sx = sx_init - camx
    else:
        sx = sx_init
    ram[0x6e] = sx & 0xff; ram[0x6f] = (sx >> 8) & 0xff
    ram[0x70] = sy_init & 0xff; ram[0x71] = (sy_init >> 8) & 0xff
    ram[0x74] = st_init
    # facing: check ram[0x80] or ram[0x7f]
    if 'left' in test_name:
        ram[0x80] = 0x80 # left? let's see
    hist = []
    for f in range(15):
        fa.step(btn)
        if f in (0, 1, 2, 5, 14) or ram[0x89] != 0:
            hist.append(f'f{f}:({state()})')
        if ram[0x89] != 0: break
    print(f'=== {test_name} ===')
    for h in hist: print(' ', h)
… 3 more lines
```

**00:12 Runs run_command**

```sh
timeout 30 python3 -c "
import os
print('files:', sorted(os.listdir('/tmp/snes_re')))
# Read lines about $BD80..$BE75 and $C690..$C7B0 from oob_roof.txt if present
txt = open('/tmp/snes_re/oob_roof.txt').read()
print('oob_roof.txt len:', len(txt))
# Print headers in oob_roof.txt
for line in txt.splitlines():
    if line.startswith('==='):
        print(line)
"
```

<details><summary>Result (failed)</summary>

```text
Created At: 2026-12-26T17:13:12-07:00
Completed At: 2026-12-26T17:13:13-07:00
Command exited with code 134.

Command output:
Traceback (most recent call last):
  File "<string>", line 7, in <module>
    s = jd.snap('/w/lab/new/all.bk2', 11539)
        ^^^^^^^
AttributeError: module 'jd' has no attribute 'snap'
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:13:12-07:00
Completed At: 2026-12-26T17:13:12-07:00
Command exited with code 0.

Command output:
files: ['all_rooms.json', 'oob_roof.txt', 'pit_and_yhi.txt', 'special_y.txt', 'y_writers.txt']
oob_roof.txt len: 7323
=== TILE CACHE FILLER ($BD80..$BE75) ===
=== ROCK LIFT & FLOOR CHECK ($B9F6..$BB40) ===
```

</details>

**00:13 Neon thinks**

> Target file structures in python modules require inspection to verify function signatures like snapshot handlers. Memory map references in documentation need simultaneous review to confirm address ranges before executing validation tests.

**00:13 Runs read_file**

```text
{
 "EndLine": 120,
 "Path": "/tmp/s/fa.py",
 "StartLine": 1
}
```

**00:13 Runs read_file**

```text
{
 "EndLine": 120,
 "Path": "/tmp/s/jd.py",
 "StartLine": 1
}
```

**00:13 Runs read_file**

```text
{
 "EndLine": 120,
 "Path": "/tmp/snes_re/oob_roof.txt",
 "StartLine": 1
}
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:13:21-07:00
Completed At: 2026-12-26T17:13:22-07:00
Showing lines 1-15 of 15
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
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:13:21-07:00
Completed At: 2026-12-26T17:13:22-07:00
Showing lines 1-26 of 26
"""Python face of the judge (libjudge.so) and of BizHawk movies."""
import ctypes, numpy as np, zipfile, os
ROM = '/w/lab/new/addams-snes.sfc'
J = ctypes.CDLL(os.environ.get('JUDGE', '/tmp/s/j/libjudge.so'))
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
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:13:21-07:00
Completed At: 2026-12-26T17:13:22-07:00
Showing lines 1-120 of 310
=== TILE CACHE FILLER ($BD80..$BE75) ===
[119 lines of game data left out]
```

</details>

**00:13 Neon thinks**

> Lines 78 through 115 reveal the precise camera offset arithmetic and branch logic for the column coordinate mapping. Initially assumed standard clamping behavior, but the bitwise manipulation and negative clamping sequence show a custom modulo or sub-tile adjustment. Tracking how the negative branch handles subtraction before the right-shift operation to determine exact boundary clipping.
> 
> Subtraction offset logic applies dual adjustments via register X and accumulator, inadvertently adding a massive 256-unit positive term when values drop below zero. Zero-extending the temporary accumulator byte before addition creates an explosive overflow condition at the left boundary. This arithmetic flaw explains why minor negative coordinates bleed into entirely wrong map columns, pinpointing a critical index corruption bug near room edges.

**00:13 Runs run_command**

```sh
timeout 60 /tmp/s/venv/bin/python -c "
import os, sys, ctypes
sys.path.insert(0, '/tmp/s')
import fa, jd, snap

# Check exact bytes of $BE10..$BE42 in ROM
rom = open('/w/lab/new/addams-snes.sfc', 'rb').read()
print('BE10..BE42:', rom[0x3E10:0x3E42].hex())

# Load d.3@11539 via snap
s = snap.get('/w/lab/new/all.bk2', 11539)
# Wait: inspect what snap.get returns or how snap works!
print('snap type:', type(s))
os._exit(0)
" 2>&1 || cat /tmp/s/snap.py
```

<details><summary>Result (failed)</summary>

```text
Created At: 2026-12-26T17:13:40-07:00
Completed At: 2026-12-26T17:13:41-07:00
Command exited with code 1.

Command output:
[1 line of game data left out]
Traceback (most recent call last):
  File "<string>", line 11, in <module>
    s = snap.get('/w/lab/new/all.bk2', 11539)
        ^^^^^^^^
AttributeError: module 'snap' has no attribute 'get'
bash: line 15:  2290 Aborted                    timeout 60 /tmp/s/venv/bin/python -c "
import os, sys, ctypes
sys.path.insert(0, '/tmp/s')
import fa, jd, snap

# Check exact bytes of $BE10..$BE42 in ROM
rom = open('/w/lab/new/addams-snes.sfc', 'rb').read()
print('BE10..BE42:', rom[0x3E10:0x3E42].hex())

# Load d.3@11539 via snap
s = snap.get('/w/lab/new/all.bk2', 11539)
# Wait: inspect what snap.get returns or how snap works!
print('snap type:', type(s))
os._exit(0)
" 2>&1
cat: /tmp/s/snap.py: No such file or directory
```

</details>

**00:13 Neon thinks**

> Byte sequence analysis at `$BE10` reveals an unexpected register operation where `$96` is loaded instead of `$36`. Initial assumption of a direct variable reuse is incorrect; `$96` points to a distinct boundary limit (`cminx`). Re-evaluating the arithmetic flow to account for this unintended register cross-reference.
> 
> Tracing the negative coordinate branch (`sx < 0`) uncovers a massive discrepancy involving bitwise negation and low-byte operations. The accumulator receives a value derived from `$96`, which unexpectedly results in an addition offset of `255` when combined with the tile coordinate register. Testing the memory state of `$96` against negative bounds will confirm whether this triggers an out-of-bounds pointer wrap.

**00:13 Runs run_command**

```sh
timeout 60 /tmp/s/venv/bin/python -c "
import os, sys
sys.path.insert(0, '/tmp/s')
import fa, jd, go

# Load d.3@11539 using go.snap!
s = go.snap('/w/lab/new/all.bk2', 11539)
fa.fload(s)
ram = fa.fram
print(f'd.3@11539: $96={ram[0x96]} $97={ram[0x97]} $98={ram[0x98]} $99={ram[0x99]} $8e={ram[0x8e]} $8f={ram[0x8f]} $93={ram[0x93]} $94={ram[0x94]}')
print(f'pos={fa.pos()} sx={fa.g16(0x6e)} sy={fa.g16(0x70)} cam=({fa.g16(0x9b)},{fa.g16(0x9d)}) st={ram[0x74]}')

# Check ALL rooms' $96 (cminx) vs what happens when sx < 0!
def st_str():
    return f'pos={fa.pos()} s=({fa.g16(0x6e)},{fa.g16(0x70)}) cam=({fa.g16(0x9b)},{fa.g16(0x9d)}) st={ram[0x74]} d89={ram[0x89]} d8d={ram[0x8d]} tile_a1={ram[0xa1]} tile_a2={ram[0xa2]}'

# TEST A: Walk left from d.3 start, see how far left sx can go normally and with crouch-clip
fa.fload(s)
for f in range(40):
    fa.F.f_frame(fa.mask('L'))
print('Walk L 40f:', st_str())

# TEST B: Set sx = -1, -16, -32, -64 at y=144 / 128 / 160 in d.3 and step 1 frame!
for sx_v, sy_v, btn in [
    (-1, 128, 'U'), (-16, 128, 'U'), (-32, 128, 'U'), (-64, 128, 'U'),
    (-48, 144, 'U'), (-64, 144, 'U'), (-64, 160, 'U'),
    # Also test RIGHT ROOF WRAP at x=4064..4112 (camx=3808, sx=256..304)
    (256, -32, '.'), (272, -32, '.'), (272, -16, '.'), (276, -16, '.'),
    (272, -32, 'R'), (276, 0, '.'), (276, 128, '.'), (276, 128, 'L'),
]:
    fa.fload(s)
    if sx_v >= 200:
        camx = 3808
        ram[0x9b] = camx & 0xff; ram[0x9c] = (camx >> 8) & 0xff
        ram[0x8e] = camx >> 4
    ram[0x6e] = sx_v & 0xff; ram[0x6f] = (sx_v >> 8) & 0xff
    ram[0x70] = sy_v & 0xff; ram[0x71] = (sy_v >> 8) & 0xff
    ram[0x74] = 2 if sy_v in (-16, 0) else 0
    fa.F.f_frame(fa.mask(btn))
    # Print tile cache 20 bytes ($0180? Wait check where tile cache is stored!)
    print(f'sx={sx_v:4d} sy={sy_v:4d} btn={btn} -> {st_str()}')
os._exit(0)
"
```

<details><summary>Result (failed)</summary>

```text
Created At: 2026-12-26T17:14:02-07:00
Completed At: 2026-12-26T17:14:03-07:00
Command exited with code 134.

Command output:
Traceback (most recent call last):
  File "<string>", line 4, in <module>
    import fa, jd, go
ModuleNotFoundError: No module named 'go'
```

</details>

**00:14 Runs run_command**

```sh
ls /tmp/s/*.py && head -30 /tmp/s/check.py
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:14:08-07:00
Completed At: 2026-12-26T17:14:09-07:00
Command exited with code 0.

Command output:
/tmp/s/asm.py	   /tmp/s/fa.py	    /tmp/s/map4.py     /tmp/s/sched.py
/tmp/s/build.py	   /tmp/s/fix.py    /tmp/s/match.py    /tmp/s/st.py
/tmp/s/check.py	   /tmp/s/flags.py  /tmp/s/omap.py     /tmp/s/stg.py
/tmp/s/clocks.py   /tmp/s/flat.py   /tmp/s/rb.py       /tmp/s/strip.py
/tmp/s/cross.py	   /tmp/s/fm.py	    /tmp/s/recall.py   /tmp/s/tab.py
/tmp/s/dis65.py	   /tmp/s/hand.py   /tmp/s/ref.py      /tmp/s/thru.py
/tmp/s/dist.py	   /tmp/s/hop2.py   /tmp/s/resync.py   /tmp/s/tl.py
/tmp/s/dscan.py	   /tmp/s/jd.py	    /tmp/s/rle.py      /tmp/s/tobk2.py
/tmp/s/dv4.py	   /tmp/s/jsnap.py  /tmp/s/roof.py     /tmp/s/trj.py
/tmp/s/edit.py	   /tmp/s/leg1.py   /tmp/s/roofall.py  /tmp/s/try.py
/tmp/s/endv.py	   /tmp/s/legs.py   /tmp/s/run5.py     /tmp/s/vf.py
/tmp/s/explore.py  /tmp/s/loop.py   /tmp/s/sbeam.py
"""check.py [movie] [frame] [frames]: plays the movie to a frame in the judge, goes on in the fast engine with the movie's own buttons and compares $0000-$13FF with the judge every frame"""
import sys; from legs import *; from st import snap; from ref import load
mv=sys.argv[1] if len(sys.argv)>1 else '/w/lab/new/all.bk2'; a=int(sys.argv[2]) if len(sys.argv)>2 else 1700; n=int(sys.argv[3]) if len(sys.argv)>3 else 200
S=snap(mv,[a,a+n]); M=load(mv); F.f_load(S[a+n]); want=bytes(fram[:0x1400]); F.f_load(S[a]); F.f_dead()
for i in range(a,a+n): F.f_frame(M[i])
got=bytes(fram[:0x1400]); d=[i for i in range(0x1400) if got[i]!=want[i] and not 0x1f0<=i<0x200]; print('judge and fast engine agree' if not d else f'differ at {[hex(i) for i in d[:20]]}', f'after {n} frames from {a}'); sys.stdout.flush(); os._exit(0)
```

</details>

**00:14 Runs run_command**

```sh
timeout 60 /tmp/s/venv/bin/python -c "
import os, sys
sys.path.insert(0, '/tmp/s')
import fa
from st import snap

S = snap('/w/lab/new/all.bk2', [11539])
s = S[11539]
fa.fload(s); fa.F.f_dead()
ram = fa.fram
print(f'd.3@11539: $96={ram[0x96]} $97={ram[0x97]} $98={ram[0x98]} $99={ram[0x99]} $8e={ram[0x8e]} $8f={ram[0x8f]} $93={ram[0x93]} $94={ram[0x94]}')
print(f'pos={fa.pos()} sx={fa.g16(0x6e)} sy={fa.g16(0x70)} cam=({fa.g16(0x9b)},{fa.g16(0x9d)}) st={ram[0x74]}')

def st_str():
    return f'pos={fa.pos()} s=({fa.g16(0x6e)},{fa.g16(0x70)}) cam=({fa.g16(0x9b)},{fa.g16(0x9d)}) st={ram[0x74]} d89={ram[0x89]} d8d={ram[0x8d]} a1={ram[0xa1]} a2={ram[0xa2]}'

# TEST A: Walk left from d.3 start, see how far left sx can go normally
fa.fload(s); fa.F.f_dead()
for f in range(40):
    fa.F.f_frame(fa.mask('L'))
print('Walk L 40f:', st_str())

# TEST B: Negative X ($BE1E/$BE3A) AND far-right wrap (col=255)
for sx_v, sy_v, btn in [
    (-1, 128, 'U'), (-16, 128, 'U'), (-32, 128, 'U'), (-48, 128, 'U'), (-64, 128, 'U'),
    (-48, 144, 'U'), (-64, 144, 'U'), (-64, 160, 'U'), (-64, 112, 'U'),
    # Far-right roof wrap at camx=3808 (238*16), x=4064..4100 (sx=256..292)
    (256, -32, '.'), (272, -32, '.'), (272, -16, '.'), (276, -16, '.'),
    (272, -32, 'R'), (276, 0, '.'), (276, 128, '.'), (276, 128, 'L'),
]:
    fa.fload(s); fa.F.f_dead()
    if sx_v >= 200:
        camx = 3808
        ram[0x9b] = camx & 0xff; ram[0x9c] = (camx >> 8) & 0xff
        ram[0x8e] = camx >> 4
    ram[0x6e] = sx_v & 0xff; ram[0x6f] = (sx_v >> 8) & 0xff
    ram[0x70] = sy_v & 0xff; ram[0x71] = (sy_v >> 8) & 0xff
    ram[0x74] = 2 if sy_v in (-16, 0) else 0
    for f in range(8):
        fa.F.f_frame(fa.mask(btn))
        if ram[0x89] != 0: break
    print(f'sx={sx_v:4d} sy={sy_v:4d} btn={btn} -> f={f+1} {st_str()}')
os._exit(0)
"
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:14:20-07:00
Completed At: 2026-12-26T17:14:20-07:00
Command exited with code 0.

Command output:
d.3@11539: 6=0 7=0 8=238 9=0 e=0 f=0 3=254 4=0
pos=(40, 128) sx=40 sy=128 cam=(0,0) st=0
Walk L 40f: pos=(9, 128) s=(9,128) cam=(0,0) st=0 d89=0 d8d=5 a1=0 a2=7
sx=  -1 sy= 128 btn=U -> f=8 pos=(-17, 50) s=(-17,50) cam=(0,0) st=2 d89=0 d8d=5 a1=0 a2=2
sx= -16 sy= 128 btn=U -> f=8 pos=(-16, 134) s=(-16,134) cam=(0,0) st=2 d89=0 d8d=5 a1=0 a2=7
sx= -32 sy= 128 btn=U -> f=8 pos=(-32, 0) s=(-32,0) cam=(0,0) st=0 d89=0 d8d=5 a1=0 a2=0
sx= -48 sy= 128 btn=U -> f=8 pos=(-56, 134) s=(-56,134) cam=(0,0) st=2 d89=0 d8d=5 a1=0 a2=7
sx= -64 sy= 128 btn=U -> f=8 pos=(-64, 134) s=(-64,134) cam=(0,0) st=2 d89=0 d8d=5 a1=0 a2=7
sx= -48 sy= 144 btn=U -> f=8 pos=(-56, 150) s=(-56,150) cam=(0,0) st=2 d89=0 d8d=5 a1=0 a2=8
sx= -64 sy= 144 btn=U -> f=8 pos=(-64, 150) s=(-64,150) cam=(0,0) st=2 d89=0 d8d=5 a1=0 a2=8
sx= -64 sy= 160 btn=U -> f=1 pos=(-64, 160) s=(-64,160) cam=(0,0) st=0 d89=1 d8d=0 a1=0 a2=9
sx= -64 sy= 112 btn=U -> f=8 pos=(-64, 112) s=(-64,112) cam=(0,0) st=0 d89=0 d8d=5 a1=0 a2=6
sx= 256 sy= -32 btn=. -> f=8 pos=(4064, -48) s=(256,-48) cam=(3808,0) st=0 d89=0 d8d=5 a1=253 a2=253
sx= 272 sy= -32 btn=. -> f=8 pos=(4080, -48) s=(272,-48) cam=(3808,0) st=0 d89=0 d8d=5 a1=254 a2=253
sx= 272 sy= -16 btn=. -> f=8 pos=(4080, -10) s=(272,-10) cam=(3808,0) st=2 d89=0 d8d=5 a1=254 a2=255
sx= 276 sy= -16 btn=. -> f=8 pos=(4084, -10) s=(276,-10) cam=(3808,0) st=2 d89=0 d8d=5 a1=254 a2=255
sx= 272 sy= -32 btn=R -> f=8 pos=(4080, -48) s=(272,-48) cam=(3808,0) st=0 d89=0 d8d=5 a1=254 a2=253
sx= 276 sy=   0 btn=. -> f=8 pos=(4084, 6) s=(276,6) cam=(3808,0) st=2 d89=0 d8d=5 a1=254 a2=0
sx= 276 sy= 128 btn=. -> f=8 pos=(4084, 112) s=(276,112) cam=(3808,0) st=0 d89=0 d8d=5 a1=254 a2=6
sx= 276 sy= 128 btn=L -> f=8 pos=(4076, 112) s=(276,112) cam=(3800,0) st=0 d89=0 d8d=5 a1=253 a2=6
```

</details>

**00:14 Neon thinks**

> Initial parsing suggested a wide search space, but frame-level input inspection at `(-64, 160)` reveals an instantaneous trigger of the witch boss room door (`d.8`). This occurs merely 104 pixels left of the expected spawn point, contradicting previous assumptions about spatial layout constraints. Re-evaluating coordinate offsets to align this unexpected trigger with the primary navigation path.
> 
> Sub-pixel velocity calculations show lateral movement pushing past the left boundary of room `d.3` into negative coordinate space. Evaluating whether standard input sequences or crouching mechanics achieve this wall-clip, as bypassing the standard border collision unlocks massive time saves across multiple flat environments.

**00:14 Runs run_command**

```sh
timeout 60 python3 -c "
rom = open('/w/lab/new/addams-snes.sfc', 'rb').read()
# Find ALL instructions referencing $6E or $6F in Bank $00 ($8000..$FFFF)
# And disassemble $B480..$B530 (crouch slide!), $C690..$C7AF (horiz move!), and any other $6E/$6F writer!
# Simple 65816 disasm helper saved in /tmp/snes_re/dis.py? Let's use /tmp/s/dis65.py!
import sys
sys.path.insert(0, '/tmp/s')
import dis65
# Check what functions dis65 has
print('dis65 attrs:', [a for a in dir(dis65) if not a.startswith('_')])
" && head -40 /tmp/s/dis65.py
```

<details><summary>Result (failed)</summary>

```text
Created At: 2026-12-26T17:14:34-07:00
Completed At: 2026-12-26T17:14:35-07:00
Command exited with code 1.

Command output:
Traceback (most recent call last):
  File "<string>", line 8, in <module>
    import dis65
  File "/tmp/s/dis65.py", line 2, in <module>
    import sys, numpy as np
ModuleNotFoundError: No module named 'numpy'
```

</details>

**00:14 Runs run_command**

```sh
timeout 60 /tmp/s/venv/bin/python -c "
import sys
sys.path.insert(0, '/tmp/s')
import dis65
rom = open('/w/lab/new/addams-snes.sfc', 'rb').read()
# Find all $6E/$6F references in Bank 00 ($8000..$FFFF)
# Check how dis65 disassembles a range
print([a for a in dir(dis65) if not a.startswith('_')])
" && head -50 /tmp/s/dis65.py
```

**00:14 Runs run_command**

```sh
timeout 60 /tmp/s/venv/bin/python -c "
import os, sys
sys.path.insert(0, '/tmp/s')
import fa
from st import snap

# Test EVERY way to push sx < 9 (or < 0!) at the left wall of d.3!
S = snap('/w/lab/new/all.bk2', [11539])
s = S[11539]
fa.fload(s); fa.F.f_dead()
ram = fa.fram

# First walk to left wall (x=9)
for _ in range(15):
    fa.F.f_frame(fa.mask('L'))
s_wall = fa.fsave()
print('At wall:', fa.pos(), 'sx=', fa.g16(0x6e), 'sy=', fa.g16(0x70), 'st=', ram[0x74])

# Small BFS from s_wall trying to minimize sx!
# State key: (sx, sy, st, ram[0x7f], ram[0x80], ram[0x81], ram[0x82], ram[0x75], ram[0x88])
BTNS = [0, fa.mask('L'), fa.mask('R'), fa.mask('D'), fa.mask('DL'), fa.mask('DR'),
        fa.mask('B'), fa.mask('BL'), fa.mask('BR'), fa.mask('BD'), fa.mask('BDL'),
        fa.mask('BDR'), fa.mask('Y'), fa.mask('YL'), fa.mask('DLU'), fa.mask('LU'),
        fa.mask('LR'), fa.mask('DLR'), fa.mask('BLR'), fa.mask('U'), fa.mask('UD')]
# Beam search depth 60 minimizing sx (and also tracking max_y / min_y)
beam = [(fa.g16(0x6e), fa.g16(0x70), s_wall, [])]
best_sx = 999
best_sy_hi = -999
best_sy_lo = 999
seen = set()
for step in range(45):
    nxt = []
    for sx0, sy0, st_buf, path in beam:
        for b in BTNS:
            fa.fload(st_buf)
            fa.F.f_frame(b)
            if ram[0x89] != 0 or ram[0x0111] != 0: continue
            sx = fa.g16(0x6e); sy = fa.g16(0x70)
            st = int(ram[0x74])
            k = (sx, sy, st, int(ram[0x80]), int(ram[0x81]), int(ram[0x82]))
            if k in seen: continue
            seen.add(k)
            if sx < best_sx:
                best_sx = sx
                print(f'step {step+1}: NEW MIN sx={sx} sy={sy} st={st} a1={ram[0xa1]} a2={ram[0xa2]} path={\" \".join(fa.name(x) for x in (path+[b])[-15:])}')
            if sy < best_sy_lo:
                best_sy_lo = sy
                print(f'step {step+1}: NEW MIN sy={sy} sx={sx} st={st}')
            # score: favor small sx, also keep diverse sy/st
            nxt.append((sx, sy, st, fa.fsave(), path + [b]))
    # Keep top 40 by smallest sx, plus top 20 by smallest sy, plus top 20 by st==3
    nxt.sort(key=lambda t: (t[0], t[1]))
    keep = nxt[:40]
    nxt_y = sorted(nxt, key=lambda t: (t[1], t[0]))[:20]
    nxt_c = [t for t in nxt if t[2] == 3][:20]
    # dedupe by id
    beam = []
    used = set()
    for t in keep + nxt_y + nxt_c:
        if id(t[3]) not in used:
… 5 more lines
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:14:41-07:00
Completed At: 2026-12-26T17:14:48-07:00
Command exited with code 0.

Command output:
['OPS', 'dec', 'np', 'off', 'rom', 'sys']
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
… 16 more lines
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:14:48-07:00
Completed At: 2026-12-26T17:14:51-07:00
Command exited with code 0.

Command output:
At wall: (18, 128) sx= 18 sy= 128 st= 0
step 1: NEW MIN sx=16 sy=128 st=0 a1=0 a2=7 path=.
step 1: NEW MIN sy=128 sx=16 st=0
step 1: NEW MIN sx=15 sy=128 st=0 a1=0 a2=7 path=L
step 2: NEW MIN sx=12 sy=128 st=0 a1=0 a2=7 path=L .
step 2: NEW MIN sy=126 sx=12 st=2
step 2: NEW MIN sy=124 sx=12 st=1
step 3: NEW MIN sx=9 sy=122 st=2 a1=0 a2=6 path=LB B .
step 3: NEW MIN sy=122 sx=9 st=2
step 3: NEW MIN sy=120 sx=9 st=1
step 4: NEW MIN sy=117 sx=9 st=2
step 4: NEW MIN sy=116 sx=9 st=1
step 4: NEW MIN sx=8 sy=117 st=2 a1=0 a2=6 path=B B LB .
step 4: NEW MIN sx=7 sy=128 st=3 a1=0 a2=7 path=. L D D
step 5: NEW MIN sy=113 sx=8 st=2
step 5: NEW MIN sy=112 sx=8 st=1
step 6: NEW MIN sy=109 sx=8 st=2
step 6: NEW MIN sy=108 sx=8 st=1
step 7: NEW MIN sy=105 sx=8 st=2
step 7: NEW MIN sy=104 sx=8 st=1
step 8: NEW MIN sy=101 sx=8 st=2
step 8: NEW MIN sy=100 sx=8 st=1
step 9: NEW MIN sy=96 sx=8 st=2
step 10: NEW MIN sy=93 sx=8 st=2
step 10: NEW MIN sy=92 sx=8 st=2
step 11: NEW MIN sy=88 sx=8 st=2
step 12: NEW MIN sy=85 sx=8 st=2
step 13: NEW MIN sy=82 sx=8 st=2
step 14: NEW MIN sy=79 sx=8 st=2
step 15: NEW MIN sy=76 sx=8 st=2
step 16: NEW MIN sy=73 sx=8 st=2
step 17: NEW MIN sy=71 sx=8 st=2
step 18: NEW MIN sy=69 sx=8 st=2
step 19: NEW MIN sy=67 sx=8 st=2
step 20: NEW MIN sy=65 sx=8 st=2
… 9 more lines
```

</details>

**00:14 Neon thinks**

> Crouching shifts horizontal subpixel positioning unexpectedly, registering a new value at coordinate seven. Previous range assumptions for boundary movement appear flawed because searches sampled too few frames without factoring external collision forces. Examining memory routines governing boundary collision mechanics to determine how geometry clipping actually triggers.

**00:14 Runs run_command**

```sh
timeout 30 /tmp/s/venv/bin/python -c "
import sys
sys.path.insert(0, '/tmp/s')
import dis65

def dump_range(f, title, start, end, m8=True, x8=False):
    f.write(f'=== {title} (\${start:04x}..\${end:04x}) ===\n')
    a = start
    while a < end:
        op = dis65.rom[dis65.off(a)]
        n, txt, k, tgt = dis65.dec(a, m8, x8)
        f.write(f'  \${a:04x} ({\"m\" if m8 else \"M\"}{\"x\" if x8 else \"X\"}): {n:4s} {txt}\n')
        if op == 0xc2: # REP
            v = dis65.rom[dis65.off(a)+1]
            if v & 0x20: m8 = False
            if v & 0x10: x8 = False
        elif op == 0xe2: # SEP
            v = dis65.rom[dis65.off(a)+1]
            if v & 0x20: m8 = True
            if v & 0x10: x8 = True
        a += k

with open('/tmp/snes_re/x_writers.txt', 'w') as f:
    dump_range(f, 'CROUCH SLIDE', 0xB488, 0xB530, True, False)
    dump_range(f, 'HORIZ MOVE / COLLISION', 0xC690, 0xC7B0, True, False)
    dump_range(f, 'ICE / BRAKING / ACCEL', 0xC7B0, 0xC945, True, False)
    # Also scan ALL STA/STZ/INC/DEC/ADC/SBC to $6e or $6f in Bank $00!
    f.write('=== ALL WRITES TO $6E/$6F IN BANK $00 ===\n')
    rom = dis65.rom
    wops = {0x85:'STA', 0x86:'STX', 0x84:'STY', 0x64:'STZ', 0xE6:'INC', 0xC6:'DEC', 0x06:'ASL', 0x46:'LSR', 0x26:'ROL', 0x66:'ROR'}
    for addr in range(0x8000, 0xFFF0):
        o = addr - 0x8000
        if rom[o] in wops and rom[o+1] in (0x6e, 0x6f):
            f.write(f'  \${addr:04x}: {wops[rom[o]]} \${rom[o+1]:02x}\n')
print('Wrote /tmp/snes_re/x_writers.txt')
"
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:15:08-07:00
Completed At: 2026-12-26T17:15:09-07:00
Command exited with code 0.

Command output:
Wrote /tmp/snes_re/x_writers.txt
```

</details>

**00:15 Runs read_file**

```text
{
 "EndLine": 350,
 "Path": "/tmp/snes_re/x_writers.txt",
 "StartLine": 1
}
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:15:15-07:00
Completed At: 2026-12-26T17:15:15-07:00
Showing lines 1-350 of 470
=== CROUCH SLIDE ($b488..$b530) ===
[349 lines of game data left out]
```

</details>

**00:15 Neon thinks**

> Target code range for left movement routines requires immediate disassembly alongside additional address inspection in the writer logic documentation. Comparative checks against the crouch slide implementation reveal conditional jumps tied to directional solid checks that govern spatial updates.
> 
> Subtraction at `$B4F8` bypasses zero clamping during crouch-slide recovery when spatial checks align against solid barriers. Releasing down while head position intersects left-wall boundaries forces unconstrained negative coordinate displacement past screen origin limits.

**00:15 Runs read_file**

```text
{
 "EndLine": 470,
 "Path": "/tmp/snes_re/x_writers.txt",
 "StartLine": 351
}
```

**00:15 Runs run_command**

```sh
timeout 30 /tmp/s/venv/bin/python -c "
import sys
sys.path.insert(0, '/tmp/s')
import dis65

with open('/tmp/snes_re/move_left.txt', 'w') as f:
    a, end = 0xC598, 0xC690
    m8, x8 = True, False
    while a < end:
        op = dis65.rom[dis65.off(a)]
        n, txt, k, tgt = dis65.dec(a, m8, x8)
        f.write(f'  \${a:04x} ({\"m\" if m8 else \"M\"}{\"x\" if x8 else \"X\"}): {n:4s} {txt}\n')
        if op == 0xc2:
            v = dis65.rom[dis65.off(a)+1]
            if v & 0x20: m8 = False
            if v & 0x10: x8 = False
        elif op == 0xe2:
            v = dis65.rom[dis65.off(a)+1]
            if v & 0x20: m8 = True
            if v & 0x10: x8 = True
        a += k
print('Wrote /tmp/snes_re/move_left.txt')
"
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:15:33-07:00
Completed At: 2026-12-26T17:15:33-07:00
Showing lines 351-470 of 470
[93 lines of game data left out]
  $c942 (mX): BRK  #$00
  $c944 (mX): BRK  #$00
=== ALL WRITES TO E/F IN BANK bash0 ===
[24 lines of game data left out]
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:15:33-07:00
Completed At: 2026-12-26T17:15:34-07:00
Command exited with code 0.

Command output:
Wrote /tmp/snes_re/move_left.txt
```

</details>

**00:15 Neon thinks**

> Initial assessment assumed standard movement speeds, but ice physics apply a distinct multiplier that scales velocity significantly higher than normal ground values. Inspection of the conditional branch reveals a quadruple scaling factor combined with an offset adjustment during surface sliding states. Examining the referenced lookup table at the branch target to determine exact velocity bounds for ice acceleration.

**00:15 Runs read_file**

```text
{
 "EndLine": 150,
 "Path": "/tmp/snes_re/move_left.txt",
 "StartLine": 1
}
```

**00:15 Runs run_command**

```sh
timeout 30 /tmp/s/venv/bin/python -c "
import sys
sys.path.insert(0, '/tmp/s')
import dis65

rom = dis65.rom
# 1. Check braking tables $C942..$CA40!
t_norm = list(rom[0x4942:0x4972])
t_ice  = list(rom[0x4972:0x4A30])
print('t_norm (48B):', t_norm)
print('t_ice[0..64]:', t_ice[:64])
print('t_ice[64..128]:', t_ice[64:128])
print('t_ice[128..190]:', t_ice[128:190])

# 2. Disassemble $BB00..$BB50 and $A800..$A8C0 to /tmp/snes_re/more_x.txt
def dump(f, title, start, end, m8=True, x8=False):
    f.write(f'=== {title} (\${start:04x}..\${end:04x}) ===\n')
    a = start
    while a < end:
        op = rom[dis65.off(a)]
        n, txt, k, tgt = dis65.dec(a, m8, x8)
        f.write(f'  \${a:04x} ({\"m\" if m8 else \"M\"}{\"x\" if x8 else \"X\"}): {n:4s} {txt}\n')
        if op == 0xc2:
            v = rom[dis65.off(a)+1]
            if v & 0x20: m8 = False
            if v & 0x10: x8 = False
        elif op == 0xe2:
            v = rom[dis65.off(a)+1]
            if v & 0x20: m8 = True
            if v & 0x10: x8 = True
        a += k

with open('/tmp/snes_re/more_x.txt', 'w') as f:
    dump(f, 'BB00..BB45', 0xBB00, 0xBB45)
    dump(f, 'A800..A8C0', 0xA800, 0xA8C0)
print('Wrote /tmp/snes_re/more_x.txt')
"
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:15:41-07:00
Completed At: 2026-12-26T17:15:45-07:00
Showing lines 1-121 of 121
[121 lines of game data left out]
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:15:45-07:00
Completed At: 2026-12-26T17:15:46-07:00
Command exited with code 0.

Command output:
t_norm (48B): [0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 1, 1, 2, 1, 2, 1, 2, 2, 2, 2, 3, 2, 3, 2, 3, 3, 3, 3, 4, 3, 4, 3, 4, 4, 4, 4, 4, 3, 4, 3, 4, 4, 4, 4]
t_ice[0..64]: [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1]
t_ice[64..128]: [2, 1, 1, 2, 1, 1, 2, 1, 1, 2, 1, 2, 1, 2, 1, 2, 2, 1, 2, 2, 1, 2, 2, 1, 2, 2, 2, 2, 2, 2, 2, 2, 3, 2, 2, 3, 2, 2, 3, 2, 2, 3, 2, 3, 2, 3, 2, 3, 3, 2, 3, 3, 2, 3, 3, 2, 3, 3, 3, 3, 3, 3, 3, 3]
t_ice[128..190]: [4, 3, 3, 4, 3, 3, 4, 3, 3, 4, 3, 3, 3, 4, 3, 4, 4, 3, 4, 4, 3, 4, 4, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 3, 3, 4, 3, 3, 4, 3, 3, 4, 3, 3, 3, 4, 3, 4, 4, 3, 4, 4, 3, 4, 4, 3, 4, 4, 4, 4, 4, 4]
Wrote /tmp/snes_re/more_x.txt
```

</details>

**00:15 Neon thinks**

> Initial evaluation suggested a port binding issue, but traces indicate arithmetic overflow drives the anomalous behavior. Testing whether memory bounds matching the SNES routine correct the calculation limits.
> 
> Memory address calculations point toward code bounds overlapping into execution space, threatening unintended instruction execution. Inspection of movement routines reveals the leftward clamp permits sub-zero values down to negative sixteen, while crouch sliding lacks boundary checks entirely. This unbounded velocity decrement exposes a trajectory directly into the target map coordinate.
> 
> Collision logic reveals standing checks multiple body points while crouching evaluates only the lower foot boundary. Tracing the horizontal coordinate position uncovers solid tile contact that previously halted movement, yet slope bypass conditions and upper spatial coordinates suggest unexplored traversal paths above standard bounds. Inspecting off-screen ceiling rows above the current map limit to determine if geometry permits passing through the upper boundary.

**00:15 Runs read_file**

```text
{
 "EndLine": 120,
 "Path": "/tmp/snes_re/more_x.txt",
 "StartLine": 1
}
```

**00:15 Runs run_command**

```sh
timeout 60 /tmp/s/venv/bin/python -c "
import os, sys
sys.path.insert(0, '/tmp/s')
import fa
from st import snap

# 1. Check what is at $C972 + 0..255 (ice table!)
rom = open('/w/lab/new/addams-snes.sfc', 'rb').read()
print('t_ice[180..256]:', list(rom[0x4972+180:0x4972+256]))

# 2. Test on d.3@11539:
#    (a) What is on d.3 roof at x=0..64, y=-32 (can you walk left to sx=-16 from the roof?!)
#    (b) What happens as you drop down at sx=-16 (x=-16) from y=-32..160?!
#    (c) How does Opus's roof clip work at the start of d.3 (remember r1..r3 c3 is 0x71! What is 0x71?! WATER / SWIM?!)
S = snap('/w/lab/new/all.bk2', [11539])
s = S[11539]
fa.fload(s); fa.F.f_dead()
ram = fa.fram

# First: check what happens if we place Gomez on d.3 roof at (x=40, y=-32) and walk LEFT!
fa.fload(s); fa.F.f_dead()
ram[0x6e] = 40; ram[0x6f] = 0
ram[0x70] = (-32) & 0xff; ram[0x71] = 0xff
ram[0x74] = 0
print('=== Walk L from d.3 roof (40, -32) ===')
for f in range(60):
    fa.F.f_frame(fa.mask('L'))
    if f in (0, 5, 10, 15, 20, 25, 30, 35, 40, 59) or fa.g16(0x6e) < 0:
        print(f'  f{f:2d}: pos={fa.pos()} st={ram[0x74]} d89={ram[0x89]} d8d={ram[0x8d]}')
        if fa.g16(0x6e) <= -16 and f > 25: break

# Now from wherever we landed at sx=-16, try dropping / crouching / sliding left to (-64, 160)!
s_neg16 = fa.fsave()
print('=== From sx=-16 roof, try holding nothing / D / DL / L ===')
for label, seq in [
    ('nothing 40f', [0]*40),
    ('D 5f then . 30f', [fa.mask('D')]*5 + [0]*30),
    ('DL 10f then . 30f', [fa.mask('DL')]*10 + [0]*30),
    ('R 2f D 5f then . 30f', [fa.mask('R')]*2 + [fa.mask('D')]*5 + [0]*30),
]:
    fa.fload(s_neg16)
    out = []
    for f, b in enumerate(seq):
        fa.F.f_frame(b)
        if f in (0, 4, 9, 14, 19, 29, len(seq)-1) or ram[0x89]:
            out.append(f'f{f}:({fa.pos()},st={ram[0x74]},d89={ram[0x89]})')
        if ram[0x89]: break
    print(f'  {label}: ' + ' | '.join(out))

# Check what happens if we drop into row 1..10 at x=-16 (c=-1 -> wraps to col 253 = 3a! WAIT: x=-16 is col -1, x=-32 is col -2 -> wraps to col 252 = AIR!)
print('=== Test x=-16 vs x=-24 vs x=-32 at y=16 (r=1) ===')
for x0 in [-1, -8, -16, -24, -32]:
    fa.fload(s); fa.F.f_dead()
    ram[0x6e] = x0 & 0xff; ram[0x6f] = (x0 >> 8) & 0xff
    ram[0x70] = 16; ram[0x71] = 0
    ram[0x74] = 2
    hist = []
    for f in range(35):
        fa.F.f_frame(fa.mask('L') if f < 10 else fa.mask('U'))
        if f in (0, 1, 5, 10, 20, 34) or ram[0x89]:
… 5 more lines
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:16:17-07:00
Completed At: 2026-12-26T17:16:17-07:00
Showing lines 1-117 of 117
=== BB00..BB45 ($bb00..$bb45) ===
[116 lines of game data left out]
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:16:17-07:00
Completed At: 2026-12-26T17:16:18-07:00
Command exited with code 0.

Command output:
[1 line of game data left out]
=== Walk L from d.3 roof (40, -32) ===
  f 0: pos=(40, -33) st=0 d89=0 d8d=5
  f 5: pos=(40, -33) st=2 d89=0 d8d=5
  f10: pos=(36, -48) st=2 d89=0 d8d=5
  f15: pos=(30, -48) st=2 d89=0 d8d=5
  f20: pos=(20, -48) st=2 d89=0 d8d=5
  f25: pos=(6, -48) st=2 d89=0 d8d=5
  f28: pos=(-3, -48) st=2 d89=0 d8d=5
  f29: pos=(-6, -48) st=2 d89=0 d8d=5
  f30: pos=(-9, -48) st=2 d89=0 d8d=5
  f31: pos=(-12, -48) st=2 d89=0 d8d=5
  f32: pos=(-15, -47) st=2 d89=0 d8d=5
  f33: pos=(-16, -46) st=2 d89=0 d8d=5
=== From sx=-16 roof, try holding nothing / D / DL / L ===
  nothing 40f: f0:((-16, -44),st=2,d89=0) | f4:((-16, -35),st=2,d89=0) | f9:((-16, -19),st=2,d89=0) | f14:((-16, -17),st=2,d89=0) | f19:((-16, -13),st=2,d89=0) | f29:((-16, -5),st=2,d89=0) | f39:((-16, -13),st=2,d89=0)
  D 5f then . 30f: f0:((-16, -44),st=2,d89=0) | f4:((-16, -35),st=2,d89=0) | f9:((-16, -19),st=2,d89=0) | f14:((-16, -17),st=2,d89=0) | f19:((-16, -13),st=2,d89=0) | f29:((-16, -5),st=2,d89=0) | f34:((-16, -17),st=2,d89=0)
  DL 10f then . 30f: f0:((-16, -44),st=2,d89=0) | f4:((-16, -35),st=2,d89=0) | f9:((-16, -19),st=2,d89=0) | f14:((-16, -17),st=2,d89=0) | f19:((-16, -13),st=2,d89=0) | f29:((-16, -5),st=2,d89=0) | f39:((-16, -13),st=2,d89=0)
  R 2f D 5f then . 30f: f0:((-16, -44),st=2,d89=0) | f4:((-16, -35),st=2,d89=0) | f9:((-16, -19),st=2,d89=0) | f14:((-16, -17),st=2,d89=0) | f19:((-16, -13),st=2,d89=0) | f29:((-16, -5),st=2,d89=0) | f36:((-16, -9),st=2,d89=0)
=== Test x=-16 vs x=-24 vs x=-32 at y=16 (r=1) ===
  x0= -1: f0:((-1, 16),st=2,89=0,8d=5) | f1:((-1, 0),st=0,89=0,8d=5) | f5:((-4, -17),st=0,89=0,8d=5) | f10:((-9, -17),st=0,89=0,8d=5) | f20:((-14, -17),st=0,89=0,8d=5) | f34:((-14, -17),st=0,89=0,8d=5)
  x0= -8: f0:((-8, 16),st=2,89=0,8d=5) | f1:((-8, 0),st=0,89=0,8d=5) | f5:((-11, -17),st=0,89=0,8d=5) | f10:((-16, -17),st=0,89=0,8d=5) | f20:((-16, -17),st=0,89=0,8d=5) | f34:((-16, -17),st=0,89=0,8d=5)
  x0=-16: f0:((-16, 16),st=2,89=0,8d=5) | f1:((-16, 16),st=2,89=0,8d=5) | f5:((-16, 18),st=2,89=0,8d=5) | f10:((-16, 29),st=2,89=0,8d=5) | f20:((-16, 65),st=2,89=0,8d=5) | f34:((-16, 121),st=2,89=0,8d=5)
  x0=-24: f0:((-24, 16),st=2,89=0,8d=5) | f1:((-24, 16),st=2,89=0,8d=5) | f5:((-24, 18),st=2,89=0,8d=5) | f10:((-24, 29),st=2,89=0,8d=5) | f20:((-24, 65),st=2,89=0,8d=5) | f34:((-24, 121),st=2,89=0,8d=5)
  x0=-32: f0:((-32, 16),st=2,89=0,8d=5) | f1:((-28, 0),st=2,89=0,8d=5) | f5:((-16, -17),st=0,89=0,8d=5) | f10:((-16, -17),st=0,89=0,8d=5) | f20:((-16, -17),st=0,89=0,8d=5) | f34:((-16, -17),st=0,89=0,8d=5)
```

</details>

**00:16 Neon thinks**

> Initial observation suggests a trajectory issue, but closer inspection of coordinate tracking reveals a critical alignment mismatch at the roof boundary. Hypothesized state transitions fail to account for the exact frame-by-frame positional drop, forcing a re-evaluation of the landing vectors.
> 
> Trajectory calculations uncover an unexpected underflow flaw in the horizontal position update routine, causing an unconstrained displacement bypass. The missing high-byte subtraction logic triggers an erroneous rightward wrap-around teleport instead of clamping the boundary limit.
> 
> An isolated byte-addition routine at the boundary handler lacks proper carry propagation, causing negative coordinate updates to wrap into extreme negative space. This arithmetic underflow inadvertently teleports the character straight through the left boundary into an adjacent boss room, entirely bypassing a minute-long autoscroller sequence. Concurrently, inspect adjacent table limits for out-of-bounds execution vectors to determine if raw data bytes can be triggered as executable instructions.

**00:16 Runs read_file**

```text
{
 "EndLine": 310,
 "Path": "/tmp/snes_re/oob_roof.txt",
 "StartLine": 121
}
```

**00:16 Runs run_command**

```sh
timeout 60 /tmp/s/venv/bin/python -c "
import os, sys, json
sys.path.insert(0, '/tmp/s')
import fa
from st import snap

# 1. Print d.3 map cols 0..45 so we know EVERY tile near spawn!
rooms = json.load(open('/tmp/snes_re/all_rooms.json'))
d3 = rooms['d.3']
w, h, l2 = d3['w'], d3['h'], d3['l2_bytes']
print('=== d.3 cols 0..40 ===')
for r in range(h):
    vals = [l2[r*w+c] for c in range(40)]
    s = ''.join('#' if v==0x3a else ('.' if v==0 else ('^' if v==0x12 else ('_' if v==0x30 else ('D' if 0x18<=v<=0x29 else f'{v:x}'[-1])))) for v in vals)
    nonz = [(c, hex(v)) for c, v in enumerate(vals) if v not in (0, 0x3a, 0x12, 0x30, 0xf8)]
    print(f'r{r:2d}: {s}  {nonz[:6]}')

# 2. Beam search from d.3 roof (40, -32) to reach d89==1, d8d==0 (Witch door!) or min_x / max_y at x < 0!
S = snap('/w/lab/new/all.bk2', [11539])
fa.fload(S[11539]); fa.F.f_dead()
ram = fa.fram
ram[0x6e] = 40; ram[0x6f] = 0
ram[0x70] = (-32) & 0xff; ram[0x71] = 0xff
ram[0x74] = 0
s0 = fa.fsave()

BTNS = [0, fa.mask('L'), fa.mask('R'), fa.mask('D'), fa.mask('U'),
        fa.mask('DL'), fa.mask('DR'), fa.mask('B'), fa.mask('BL'), fa.mask('BR'),
        fa.mask('BD'), fa.mask('BDL'), fa.mask('UL'), fa.mask('UR')]
beam = [(s0, [])]
seen = set()
best_minx = 999
best_y_negx = -999
found = None
for step in range(90):
    nxt = []
    for buf, path in beam:
        for b in BTNS:
            fa.fload(buf)
            fa.F.f_frame(b)
            if ram[0x0111] != 0: continue
            x, y = fa.pos()
            if ram[0x89] != 0:
                print(f'*** DOOR AT STEP {step+1}! d89={ram[0x89]} d8d={ram[0x8d]} pos=({x},{y}) path={\" \".join(fa.name(v) for v in path+[b])} ***')
                if ram[0x8d] == 0:
                    found = (step+1, x, y, path+[b])
                    break
                continue
            st = int(ram[0x74])
            k = (x, y, st, int(ram[0x7f]), int(ram[0x81]))
            if k in seen: continue
            seen.add(k)
            if x < best_minx:
                best_minx = x
                print(f'step {step+1:2d}: NEW MIN x={x:4d} y={y:4d} st={st} tail={\" \".join(fa.name(v) for v in (path+[b])[-12:])}')
            if x < 0 and y > best_y_negx:
                best_y_negx = y
                print(f'step {step+1:2d}: NEW MAX y(x<0) x={x:4d} y={y:4d} st={st} tail={\" \".join(fa.name(v) for v in (path+[b])[-12:])}')
            nxt.append((x, y, st, fa.fsave(), path + [b]))
        if found: break
… 14 more lines
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:16:54-07:00
Completed At: 2026-12-26T17:16:54-07:00
Showing lines 121-310 of 310
[190 lines of game data left out]
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:16:54-07:00
Completed At: 2026-12-26T17:16:55-07:00
Command exited with code 0.

Command output:
=== d.3 cols 0..40 ===
r 0: ########################################  []
r 1: #..1....................................  [(3, '0x71')]
r 2: #..1....................................  [(3, '0x71')]
r 3: #..1....................................  [(3, '0x71')]
r 4: #..0.........0.....0.....0..............  [(3, '0x10'), (13, '0x70'), (19, '0x70'), (25, '0x70')]
r 5: #...........0.0...0.0...0.0.............  [(12, '0x70'), (14, '0x70'), (18, '0x70'), (20, '0x70'), (24, '0x70'), (26, '0x70')]
r 6: #............0.....0.....0..............  [(13, '0x70'), (19, '0x70'), (25, '0x70')]
r 7: #.___...........^.......................  []
r 8: #.....................^.................  []
r 9: #..D........................^...........  [(3, '0x1d')]
r10: ######..................................  []
r11: ######9.................................  [(6, '0xe9')]
r12: ######^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^  []
r13: ##########8############8###8######8#####  []
step  1: NEW MIN x=  40 y= -33 st=0 tail=.
step  6: NEW MIN x=  39 y= -51 st=2 tail=B B B B . L
step  7: NEW MIN x=  38 y= -53 st=2 tail=B B B B . L .
step  8: NEW MIN x=  37 y= -55 st=2 tail=B B B B . L . .
step  9: NEW MIN x=  36 y= -57 st=2 tail=B B B B . L . . .
step 10: NEW MIN x=  35 y= -59 st=2 tail=B B B B . L . . . L
step 11: NEW MIN x=  34 y= -60 st=2 tail=B B B B . L . . . L .
step 12: NEW MIN x=  33 y= -61 st=2 tail=B B B B . L . . . L . .
step 13: NEW MIN x=  32 y= -61 st=2 tail=B B B . L . . . L . . .
step 14: NEW MIN x=  31 y= -61 st=2 tail=B B . L . . . L . . . L
step 15: NEW MIN x=  30 y= -61 st=2 tail=B . L . . . L . . . L .
step 16: NEW MIN x=  29 y= -61 st=2 tail=. L . . . L . . . L . .
step 17: NEW MIN x=  28 y= -61 st=2 tail=L . . . L . . . L . . .
step 18: NEW MIN x=  27 y= -61 st=2 tail=. . . L . . . L . . . L
step 19: NEW MIN x=  26 y= -61 st=2 tail=. . L . . . L . . . L .
step 20: NEW MIN x=  25 y= -60 st=2 tail=. L . . . L . . . L . .
step 21: NEW MIN x=  24 y= -59 st=2 tail=L . . . L . . . L . . .
step 22: NEW MIN x=  23 y= -57 st=2 tail=. . . L . . . L . . . L
step 23: NEW MIN x=  22 y= -55 st=2 tail=. . L . . . L . . . L .
step 24: NEW MIN x=  21 y= -53 st=2 tail=. L . . . L . . . L . .
… 41 more lines
```

</details>

**00:16 Neon thinks**

> Initial review of the coordinate data suggests a standard grid pattern, but closer inspection of column indices reveals unexpected sparse density. Re-evaluating the matrix layout to determine if the anomaly represents structural corruption or a valid boundary condition.
> 
> Tile hex values near the spawn coordinate align with specific conditional comparison routines found in the disassembly. Investigating whether this triggers hidden vertical collision boundaries or horizontal movement clamping thresholds that dictate directional sliding mechanics.
> 
> Sub-pixel coordinate wrapping conditions near room boundaries expose an 8-bit overflow vulnerability. Facing left at specific sub-pixel thresholds forces a 256-pixel negative horizontal displacement, while mirrored orientations trigger positive wraps. Re-examining the movement trace to verify how this arithmetic underflow bypasses standard crouching state transitions.

**00:16 Runs run_command**

```sh
timeout 30 bash -c '/w/project/shared/bin/team read' && timeout 60 /tmp/s/venv/bin/python -c "
import os, sys
sys.path.insert(0, '/tmp/s')
import fa
from st import snap

S = snap('/w/lab/new/all.bk2', [11539])
fa.fload(S[11539]); fa.F.f_dead()
ram = fa.fram

# 1. Print tile types ($0400..$04ff in WRAM!) for interesting tiles in d.3!
print('tt[0x00]=', ram[0x400+0x00], 'tt[0x3a]=', ram[0x400+0x3a], 'tt[0x71]=', ram[0x400+0x71],
      'tt[0x10]=', ram[0x400+0x10], 'tt[0x70]=', ram[0x400+0x70], 'tt[0x0a]=', ram[0x400+0x0a],
      'tt[0x12]=', ram[0x400+0x12], 'tt[0x30]=', ram[0x400+0x30], 'tt[0x18]=', ram[0x400+0x18],
      'tt[0xe9]=', ram[0x400+0xe9], 'tt[0xf8]=', ram[0x400+0xf8])

# 2. Simulate the exact $BD94..$BE65 tile lookup for d.3 at rows -4..14, cols -6..5!
w = ram[0x93] # 254
print(f'=== Exact RAM tile types for d.3 (w={w}) at rows -4..13, cols -6..5 ===')
print('     ' + ' '.join(f'c{c:3d}' for c in range(-6, 6)))
for r in range(-4, 14):
    row_base = (0x3000 - (-r)*w) & 0xffff if r < 0 else (0x3000 + r*w) & 0xffff
    cells = []
    for c in range(-6, 6):
        # Wait: exact $BE01..$BE40 formula when camx=0 ($8e=0, $96=0):
        # For sx in [c*16, c*16+15], sx-16 = (c-1)*16:
        # if c-1 < 0: k = -(c-1), X = row_base - k, a1 = 0 -> reads row_base - k + col_in_4x5_grid!
        # Wait: for a single cell (r, c), the raw address is (row_base + c) & 0xffff!
        addr = (row_base + c) & 0xffff
        v = int(ram[addr])
        t = int(ram[0x400 + v])
        cells.append(f'{v:02x}:{t:1x}')
    print(f'r{r:3d}: ' + ' '.join(cells))

# 3. Also check what happens in d.3 at (x=-16, y=-5) - print Gomez's 5x4 tile cache ($000c..$0033)!
fa.fload(S[11539]); fa.F.f_dead()
ram[0x6e] = (-16) & 0xff; ram[0x6f] = 0xff
ram[0x70] = (-17) & 0xff; ram[0x71] = 0xff
ram[0x74] = 2
fa.F.f_frame(0)
print('At (-16,-17) after 1f: pos=', fa.pos(), 'st=', ram[0x74], 'a1=', ram[0xa1], 'a2=', ram[0xa2])
print('  raw tile cache ($0c..$1f):', [hex(ram[0x0c+i]) for i in range(20)])
print('  type cache     ($20..$33):', [hex(ram[0x20+i]) for i in range(20)])
os._exit(0)
"
```

<details><summary>Result (failed)</summary>

```text
Created At: 2026-12-26T17:17:18-07:00
Completed At: 2026-12-26T17:17:19-07:00
Command exited with code 134.

Command output:
[14] opus, 17:12: Very good, thank you: the $B978/$B98B slope and the $B030 crush are exactly the kind of thing I was after.
New lead from me, found ten minutes ago, and I think it's the biggest yet: **the door to the NEXT room is also right BEHIND him.** The map is row-major without a border, so the last column of row r is also column -1 of row r+1. Side-exit tiles in the last column therefore work at x = -16..-11, one row lower, just left of where he comes in. Placed by hand (test only), these left the room at once:
  5.3>5.4 x -15..-1, y 145..192 (he starts at 56,160! wall 2 tiles thick, nothing else in the way)
  6.0>a.0 x -15..-1, y 81..128 (starts at 72,160; wall 3 tiles)
  9.a>9.e x -16..-8, y 49..95 (starts at 24,160; wall 3 tiles; Last Oven, 1,546 frames)
  6.2>a.2 y 97..144, a.0>6.2 y 33..47, a.2>6.4 y 153..192, 6.4>a.4, 5.4>5.5, 5.5>5.6, 5.6>5.7, 9.2>9.3, 9.4>9.a: there too, but the way-back door in column 0 is in front of it or he has to be in the rock over/under it.
Each is 850-1,500 frames for a room that would take about 60. What's needed: get INTO a wall on his LEFT. Every clip I know works only on walls to his right (foot sensor x+21+speed). Inside rock he can crouch-creep left 1 px a frame, or 12 px if the tile below-right is rock.
Split as you propose, with this change: you take (a) roof corner w+1, slope/crush/ice, and (b) +256 in d.0/d.1/d.2. I take the left wall first (task "door behind him"), then the way home. If you see in the code how a wall on the left could let him in (the left foot/head sensor test next to $BB14, moving platforms carrying him into a wall, being hit and thrown back), tell me.
A correction: I told you the graveyard's (8.3) broken exit was a hidden door inside its rock. That's wrong, the door tiles aren't there. Why it opens is still unexplained.
tt[0x00]= 0 tt[0x3a]= 2 tt[0x71]= 0 tt[0x10]= 2 tt[0x70]= 0 tt[0x0a]= 0 tt[0x12]= 0 tt[0x30]= 1 tt[0x18]= 0 tt[0xe9]= 0 tt[0xf8]= 0
=== Exact RAM tile types for d.3 (w=254) at rows -4..13, cols -6..5 ===
     c -6 c -5 c -4 c -3 c -2 c -1 c  0 c  1 c  2 c  3 c  4 c  5
<string>:22: RuntimeWarning: overflow encountered in scalar multiply
Traceback (most recent call last):
  File "<string>", line 22, in <module>
    row_base = (0x3000 - (-r)*w) & 0xffff if r < 0 else (0x3000 + r*w) & 0xffff
                ~~~~~~~^~~~~~~~
OverflowError: Python integer 12288 out of bounds for uint8
```

</details>

**00:17 Neon thinks**

> Parallel analysis independently isolates the core anomaly at the negative column boundaries (`x = -16..-1`), confirming a row-major left-wall wrap glitch across multiple sector states. This geometry breach explains the unexpected spatial looping behavior and requires targeted coordinate remapping to resolve the collision matrix.
> 
> Initial spatial calculations confirm the coordinate wrap successfully bridges distant sectors, validating the left-wall penetration theory. Code examination reveals crouch-sliding lacks lower coordinate clamps, allowing unchecked negative displacement into solid geometry. Attention now shifts toward the unexplained graveyard exit activation, as reviewing its trigger logic should uncover an unmapped collision bypass mechanic.
> 
> Initial assumptions about the left-wall wrap miss the mechanics of roof-edge overhangs, where movement extends freely into negative columns without immediate collision interception. Examining leftward movement routines against right-side clipping behavior exposes an asymmetry in foot and head sensor checks. Testing whether these sensor margins permit unconstrained boundary traversal reveals potential gaps in coordinate clamping.
> 
> Evaluating sensor offsets reveals a discrepancy during leftward movement where foot checks clear boundaries while head checks fail to register obstacles. Arithmetic breakdown of crouch-sliding positions demonstrates that negative velocity calculations bypass solid tile thresholds under specific vertical offsets. Re-evaluating vertical movement routines against horizontal bounds clarifies how sub-pixel displacement accumulates past collision limits.
> 
> Comparing the left and right collision boundaries exposes a critical structural asymmetry: right-crouch head sensors extend three pixels past foot checks into solid geometry, whereas left-crouch sensors remain tightly bounded. This asymmetry implies standard left-wall entry requires an extremely constrained coordinate state. Investigating damage knockback and slope interactions next to determine how sub-pixel displacement forces characters past those left-side thresholds.
> 
> Inspection of the movement subroutines uncovers a critical oversight where platform velocity is omitted from left-wall boundary checks. Movement calculations apply platform displacement independently of collision logic, forcing characters past solid tiles during leftward platform motion. Simultaneously, slope routines bypass wall verification entirely when the adjacent upper tile registers as air, exposing an additional vector for unconstrained boundary traversal.
> 
> Unconditional displacement routines force characters into solid tiles without prior wall verification. Parallel script execution will now inspect specific sector door triggers and scan regional rooms for identical geometry vulnerabilities.

**00:17 Error**

```text
Error: A response attempt was blocked by content safety filters
Please provide a response that complies with content policies, or briefly explain to the user why you cannot help with this request
```

**00:17 Neon thinks**

> Safety filters initially blocked response generation due to phrasing sensitivity. Re-evaluating the transcript reveals parallel independent discovery of a critical spatial glitch in message 14, specifically regarding row-major door placement behind the character.
> 
> Initial assumption that left-wall clips are impossible fails upon reviewing the disassembly routines governing foot sensors. The left foot sensor uses offset `+9` compared to `+21` for the right, yet the collision check logic treats boundary conditions asymmetrically. Examining whether moving platforms or damage knockback bypasses the standard left-side boundary restriction.
> 
> Collision routines expose distinct structural asymmetries between left and right boundary checks, particularly during crouching states where upper sensors are skipped entirely. Evaluating left-wall displacement logic against specific sub-pixel coordinates (`x = 7` versus `x = 5`) reveals that standard horizontal movement checks should prevent boundary traversal. However, negative vertical velocity modifies offset calculations in unexpected ways, necessitating a deeper look at how falling states interact with wall collision boundaries.
> 
> Negative vertical velocity modifies offset calculations incorrectly, causing the collision check to evaluate the tile below the wall instead of the barrier itself during upward movement. Examining routines governing left-facing tile states reveals that encountering solid rock adjacent to air triggers conditional branches that adjust coordinate variables (`$6e`), potentially bypassing standard movement locks.
> 
> Mirror instruction logic at `$BB2A` operates as the inverse of `$BB14`, subtracting four pixels horizontally when specific edge conditions are met. Left foot ground checks trigger execution when adjacent tiles meet precise air-and-solid configurations, pushing coordinates left without performing boundary validation. Alternatively, right foot sensors feed into the exact same routine under mirrored conditions, exposing a structural oversight where facing right while touching specific floor thresholds forces an unvalidated displacement directly into solid barriers.
> 
> Initial calculation reveals that striking specific overhang combinations pushes coordinates left without validating boundaries, but flat walls containing doors complicate this behavior. Way-back doors in column zero register as empty space rather than solid barriers, suggesting interaction rules depend heavily on door types and trigger hitboxes. Examining specific tile IDs near room entrances reveals targeted conditional checks that might bypass standard spatial constraints during vertical transitions.

**00:17 Runs read_file**

```text
{
 "EndLine": 160,
 "Path": "/w/project/shared/notes/any-percent-notes.md",
 "StartLine": 1
}
```

**00:17 Runs run_command**

```sh
timeout 60 /tmp/s/venv/bin/python -c "
import os, sys, json
sys.path.insert(0, '/tmp/s')
import fa, dis65
from st import snap

# 1. Disassemble $B30D..$B355 (what does tile 0x71 do?!) and $CF0A..$CF80 (damage knockback!)
with open('/tmp/snes_re/left_clip_leads.txt', 'w') as f:
    for title, s, e in [('TILE 0x71 / 0x2D', 0xB30D, 0xB360), ('DAMAGE KNOCKBACK', 0xCF0A, 0xCF90), ('DOOR TRIGGER', 0xBBD3, 0xBCBC)]:
        f.write(f'=== {title} ===\n')
        a, m8, x8 = s, True, False
        while a < e:
            op = dis65.rom[dis65.off(a)]
            n, txt, k, _ = dis65.dec(a, m8, x8)
            f.write(f'  \${a:04x} ({\"m\" if m8 else \"M\"}{\"x\" if x8 else \"X\"}): {n:4s} {txt}\n')
            if op == 0xc2:
                v = dis65.rom[dis65.off(a)+1]
                if v & 0x20: m8 = False
                if v & 0x10: x8 = False
            elif op == 0xe2:
                v = dis65.rom[dis65.off(a)+1]
                if v & 0x20: m8 = True
                if v & 0x10: x8 = True
            a += k
print('Wrote /tmp/snes_re/left_clip_leads.txt')

# 2. Check d.3 RAM tiles around rows -4..13, cols -6..5 (with int(w)!)
S = snap('/w/lab/new/all.bk2', [11539])
fa.fload(S[11539]); fa.F.f_dead()
ram = fa.fram
w = int(ram[0x93])
print(f'=== d.3 RAM tiles (w={w}) rows -4..13, cols -6..5 ===')
print('     ' + ' '.join(f'c{c:3d}' for c in range(-6, 6)))
for r in range(-4, 14):
    row_base = (0x3000 - (-r)*w) & 0xffff if r < 0 else (0x3000 + r*w) & 0xffff
    cells = []
    for c in range(-6, 6):
        addr = (row_base + c) & 0xffff
        v = int(ram[addr]); t = int(ram[0x400 + v])
        cells.append(f'{v:02x}:{t:1x}')
    print(f'r{r:3d}: ' + ' '.join(cells))

# 3. Inspect left walls of 5.3, 6.0, 9.a, 8.3 (Graveyard!) from all_rooms.json
rooms = json.load(open('/tmp/snes_re/all_rooms.json'))
for rid in ['5.3', '6.0', '9.a', '8.3']:
    rm = rooms[rid]
    rw, rh, l2 = rm['w'], rm['h'], rm['l2_bytes']
    print(f'=== {rid} ({rw}x{rh}, cy={rm[\"cminy\"]}..{rm[\"cmaxy\"]}) exits={rm[\"exits\"]} cols 0..15 & last 3 cols ===')
    for r in range(min(rh, 16)):
        beg = ' '.join(f'{l2[r*rw+c]:02x}' for c in range(min(rw, 10)))
        end = ' '.join(f'{l2[r*rw+c]:02x}' for c in range(max(0, rw-3), rw))
        print(f'  r{r:2d}: {beg}  |  {end}')
os._exit(0)
"
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:18:17-07:00
Completed At: 2026-12-26T17:18:24-07:00
Showing lines 1-103 of 103
Owner: Opus. My any% notes (copied 16:44): how the zips work, junk doors, dead ends.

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

## Neon's ice overflow on the SNES: half there, and not enough (checked 10:40)
* The holes exist: equality-only caps, skid table read past its end, write indexed by speed, walk-through doors keep speed and skid counter.
* Poking area `$8A`=`$0E` and `$5E`=`$FF` in the conservatory does load the Vault, Treasury or the Judge's room. So the *target* is right.
* But `$82` is one byte: at most 222 on ice and 246 on normal floor. The speeds that can be read out are 1 to 4, 48, 58, 87, 96. From
… 66 more lines
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:18:23-07:00
Completed At: 2026-12-26T17:18:25-07:00
Command exited with code 0.

Command output:
Wrote /tmp/snes_re/left_clip_leads.txt
=== d.3 RAM tiles (w=254) rows -4..13, cols -6..5 ===
     c -6 c -5 c -4 c -3 c -2 c -1 c  0 c  1 c  2 c  3 c  4 c  5
r -4: c4:0 c4:0 c4:0 c4:0 c4:0 c4:0 c4:0 c4:0 c4:0 c8:0 c4:0 c4:0
r -3: ae:0 af:0 ae:0 af:0 ae:0 af:0 ae:0 af:0 ae:0 b1:0 ae:0 af:0
r -2: 01:0 01:0 01:0 01:0 01:0 01:0 01:0 01:0 01:0 01:0 01:0 01:0
r -1: 01:0 01:0 01:0 01:0 01:0 01:0 01:0 01:0 01:0 01:0 01:0 01:0
r  0: 01:0 01:0 01:0 01:0 01:0 01:0 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2
r  1: 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2 00:0 00:0 71:0 00:0 00:0
r  2: 00:0 00:0 00:0 00:0 00:0 3a:2 3a:2 00:0 00:0 71:0 00:0 00:0
r  3: 00:0 00:0 00:0 00:0 00:0 3a:2 3a:2 00:0 00:0 71:0 00:0 00:0
r  4: 00:0 00:0 00:0 00:0 00:0 3a:2 3a:2 00:0 00:0 10:2 00:0 00:0
r  5: 00:0 73:0 00:0 73:0 00:0 3a:2 3a:2 00:0 00:0 00:0 00:0 00:0
r  6: 00:0 00:0 73:0 00:0 00:0 3a:2 3a:2 00:0 00:0 00:0 00:0 00:0
r  7: 00:0 00:0 00:0 00:0 00:0 3a:2 3a:2 00:0 30:1 30:1 30:1 00:0
r  8: 00:0 30:1 30:1 30:1 00:0 3a:2 3a:2 00:0 00:0 00:0 00:0 00:0
r  9: 00:0 00:0 00:0 00:0 00:0 3a:2 3a:2 00:0 00:0 1d:0 00:0 00:0
r 10: 00:0 00:0 18:0 00:0 00:0 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2
r 11: 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2
r 12: 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2
r 13: 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2 3a:2
=== 5.3 (255x14, cy=0..0) exits=['5.1', '0.0', '0.0', '0.0', '5.4', '0.0', '0.0', '0.0'] cols 0..15 & last 3 cols ===
  r 0: 4d 4d 4d 4d 4d 4d 4d 4d 4d 4d  |  4d 4d 4d
  r 1: 4d 4d 12 12 12 12 12 12 12 12  |  4d 4d 4d
  r 2: 4d 4d 00 00 00 00 00 00 00 00  |  4d 4d 4d
  r 3: 4d 4d 00 00 00 00 00 00 00 00  |  4d 4d 4d
  r 4: 4d 4d 00 00 00 00 00 00 00 00  |  4d 4d 4d
  r 5: 4d 4d 00 00 00 00 00 00 00 00  |  4d 4d 4d
  r 6: 4d 4d 00 00 00 00 00 00 00 00  |  4d 4d 4d
  r 7: 4d 4d 00 00 00 00 00 00 00 00  |  4d 4d 4d
  r 8: 4d 4d 00 00 00 00 00 00 00 00  |  4d 4d 4d
  r 9: 4d 4d 00 00 00 00 00 00 00 00  |  00 00 24
  r10: 4d 4d 00 00 00 00 00 00 00 00  |  00 00 24
  r11: 4d 4d 00 00 18 00 00 00 00 00  |  00 00 24
  r12: 4d 4d 4d 4d 4d 4d 4d 4d 4d 4d  |  4d 4d 4d
… 48 more lines
```

</details>

**00:18 Neon thinks**

> Initial data inspection suggested a dead end, but closer inspection of the matrix rows reveals an overlooked transition pathway. Grid coordinates within the frame data point directly to an exit vector leading toward the fire dragon sequence, contradicting the earlier assumption of a closed loop.
> 
> Hypothesis assumed right-wall clips were the sole mechanism, but routine inspection of adjacent memory logic proves left-wall displacement operates under symmetric constraints. Re-evaluating spatial orientation requirements; initial assumption that movement vectors restricted leftward clipping fails when accounting for facing-state conditional checks. Momentum variables confirm horizontal shifting occurs when foot placement aligns with solid boundaries and overhead clearance permits coordinate adjustment.
> 
> Initial coordinate checks suggested a right-wall collision failure due to adjacent solid tiles, but memory offsets reveal that scanning the adjacent index wraps into empty air when intersecting the boundary of the active tile cache. Re-evaluating tile inspection logic; the check relies on cache wrapping mechanics rather than straight-line solidity, explaining how wall displacement succeeds against thick barriers.
> 
> Initial code traces suggested left-wall displacement logic operated symmetrically to the right, but routine verification of directional branch conditions invalidates this. The left-wall handler explicitly checks momentum variables and aborts if movement trends leftward, while the right-wall counterpart lacks this restriction. Re-evaluating spatial manipulation mechanics; successful leftward penetration requires facing right while stationary or moving rightward against adjacent solid geometry.
> 
> Re-evaluating routine assumptions about directional symmetry based on the routine anti-clip routines. The anti-collision routine traditionally pushes actors away from boundaries, yet conditional checks on facing direction versus foot placement invert this behavior under specific momentum states. Testing whether left-side boundary conditions permit inward displacement when adjacent register checks evaluate empty air.
> 
> Boundary inspections indicate column thickness variations alter tile wrap behaviors at coordinate edges. Memory analysis of column zero reveals adjacent index access wrapping directly into layer boundaries, disproving the expectation of uniform solid barriers. Tracing alternate displacement triggers for leftward movement vectors to identify valid boundary breach conditions.

**00:18 Runs read_file**

```text
{
 "EndLine": 250,
 "Path": "/tmp/snes_re/left_clip_leads.txt",
 "StartLine": 1
}
```

**00:18 Runs run_command**

```sh
timeout 60 /tmp/s/venv/bin/python -c "
import os, sys, json
sys.path.insert(0, '/tmp/s')
import fa
from st import snap

# 1. Check 8.3 (Graveyard) broken exit in all.bk2! Find frame of 8.3 in their-rooms.md
for line in open('/w/project/shared/notes/their-rooms.md'):
    if '8.3@' in line or '5.3@' in line or '6.0@' in line or '9.a@' in line or 'c.5@' in line or 'c.2@' in line:
        print('ROOM:', line.rstrip())

# 2. Scan ALL 144 rooms in all_rooms.json for:
#    (a) Slopes (tt[v] >= 0x80) in row 0, 1, 2, 3 of ANY fixed-camera room (cminy==cmaxy)!
#    (b) 1-tile left walls where col -1 is NOT solid (tt != 2)!
#    (c) Chain tiles (tt == 5 or 6) reaching bottom row or solid floor!
#    (d) Tile 0x71 in all route rooms!
S = snap('/w/lab/new/all.bk2', [11539])
fa.fload(S[11539]); fa.F.f_dead()
tt = [int(fa.fram[0x400 + i]) for i in range(256)]
rooms = json.load(open('/tmp/snes_re/all_rooms.json'))

print('=== Flat rooms with slopes (tt>=0x80) in rows 0..3 ===')
for rid, rm in sorted(rooms.items()):
    if rm['cminy'] == rm['cmaxy']:
        w, h, l2 = rm['w'], rm['h'], rm['l2_bytes']
        hits = []
        for r in range(min(4, h)):
            for c in range(w):
                if tt[l2[r*w+c]] >= 0x80:
                    hits.append((r, c, hex(l2[r*w+c]), hex(tt[l2[r*w+c]])))
        if hits:
            print(f'  {rid:4s} ({w}x{h} cy={rm[\"cminy\"]}): {len(hits)} slopes, first={hits[:6]}')

print('=== Flat rooms with chains (tt in (5,6)) ===')
for rid, rm in sorted(rooms.items()):
    if rm['cminy'] == rm['cmaxy']:
        w, h, l2 = rm['w'], rm['h'], rm['l2_bytes']
        ch = [(r, c, hex(l2[r*w+c])) for r in range(h) for c in range(w) if tt[l2[r*w+c]] in (5, 6)]
        if ch:
            maxr = max(r for r,_,_ in ch)
            if maxr >= h - 4:
                print(f'  {rid:4s} ({w}x{h}): {len(ch)} chain tiles, max_row={maxr}, cols={sorted(set(c for r,c,_ in ch if r>=h-4))[:8]}')

print('=== Flat rooms with LEFT-WALL DOOR BEHIND HIM (col w-1 has door $18-$29) ===')
for rid, rm in sorted(rooms.items()):
    w, h, l2 = rm['w'], rm['h'], rm['l2_bytes']
    doors_end = [(r, hex(l2[r*w+w-1])) for r in range(h) if 0x18 <= l2[r*w+w-1] <= 0x29]
    if doors_end:
        # Check left wall thickness on row r+1!
        r0 = doors_end[0][0]
        if r0 + 1 < h:
            lw = [l2[(r0+1)*w + c] for c in range(min(6, w))]
            thick = 0
            for v in lw:
                if tt[v] == 2: thick += 1
                else: break
            print(f'  {rid:4s} ({w}x{h} vs={rm[\"vscroll\"]}): end-doors@r={[r for r,_ in doors_end]} ({doors_end[0][1]}) -> r+1 left wall thick={thick} tiles={[hex(x) for x in lw[:5]]} exits={rm[\"exits\"]}')
os._exit(0)
"
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:18:56-07:00
Completed At: 2026-12-26T17:19:05-07:00
Showing lines 1-239 of 239
=== TILE 0x71 / 0x2D ===
[238 lines of game data left out]
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:19:05-07:00
Completed At: 2026-12-26T17:19:06-07:00
The tool's output was truncated due to being too long. You can find the full output in a file at file:///home/user/.gemini/antigravity-cli/brain/7cfc5fc0-671b-4687-958b-1724d3552961/.system_generated/steps/1254/output.txt.

Here is a preview with the middle of the output truncated:
Command exited with code 0.

Command output:
ROOM: 6.0@1650 1025+204 | 72,160 -> 4048,96 | 4080x224 | 3976 (net 3976) 860 796 | 31 / 31
ROOM: 5.3@19151 1031+101 | 56,160 -> 4051,160 | 4080x224 | 3995 (net 3995) 932 932 | 32 / 32
ROOM: 9.a@29198 1546+77 | 24,160 -> 4048,80 | 4080x224 | 4402 (net 4024) 1280 1230 | 446 / 540
ROOM: 8.3@35204 96+170 | 8,64 -> 255,85 | 960x960 | 271 (net 247) 147 168 | 28 / 34
ROOM: c.2@40155 136+111 | 72,112 -> 95,848 | 320x1040 | 317 (net 23) 151 118 | 57 / 130
ROOM: c.5@41331 311+117 | 56,112 -> 209,1904 | 304x2400 | 565 (net 153) 204 732 | 170 / 273
=== Flat rooms with slopes (tt>=0x80) in rows 0..3 ===
  7.4  (140x14 cy=0): 2 slopes, first=[(3, 24, '0x3c', '0x91'), (3, 26, '0x41', '0x94')]
=== Flat rooms with chains (tt in (5,6)) ===
=== Flat rooms with LEFT-WALL DOOR BEHIND HIM (col w-1 has door 8-9) ===
  3.1  (17x67 vs=True): end-doors@r=[3, 4, 5, 52, 53, 54] (0x25) -> r+1 left wall thick=1 tiles=['0x3a', '0x0', '0x0', '0x0', '0x0'] exits=['3.0', '3.2', '0.0', '0.0', '3.c', '3.c', '0.0', '0.0']
  3.3  (17x67 vs=True): end-doors@r=[1, 2, 3, 20, 21, 22] (0x25) -> r+1 left wall thick=1 tiles=['0x3a', '0x0', '0x16', '0x0', '0x0'] exits=['3.2', '0.0', '3.4', '0.0', '3.b', '3.b', '0.0', '0.0']
  3.7  (17x14 vs=False): end-doors@r=[7, 8, 9] (0x24) -> r+1 left wall thick=1 tiles=['0x3a', '0x0', '0x0', '0x0', '0x0'] exits=['0.0', '0.0', '0.0', '0.0', '3.8', '0.0', '0.0', '0.0']
  3.d  (17x14 vs=False): end-doors@r=[2, 3, 10, 11] (0x27) -> r+1 left wall thick=1 tiles=['0x3a', '0x0', '0x0', '0x0', '0x0'] exits=['0.0', '0.0', '0.0', '0.0', '0.0', '0.0', '3.0', '3.0']
  4.b  (17x14 vs=False): end-doors@r=[9, 10, 11] (0x27) -> r+1 left wall thick=1 tiles=['0x3a', '0x0', '0x0', '0x0', '0x0'] exits=['0.0', '0.0', '0.0', '0.0', '0.0', '0.0', '0.0', '4.a']
  5.0  (31x14 vs=False): end-doors@r=[9, 10, 11] (0x25) -> r+1 left wall thick=0 tiles=['0x26', '0x0', '0x0', '0x0', '0x0'] exits=['0.0', '0.0', '0.0', '0.0', '0.0', '5.2', '5.1', '0.0']
  5.1  (45x14 vs=False): end-doors@r=[9, 10, 11] (0x26) -> r+1 left wall thick=6 tiles=['0x3a', '0x3a', '0x3a', '0x3a', '0x3a'] exits=['5.3', '0.0', '0.0', '0.0', '0.0', '0.0', '5.0', '0.0']
  5.2  (61x30 vs=True): end-doors@r=[1, 2, 3, 22, 23, 24] (0x26) -> r+1 left wall thick=3 tiles=['0x3a', '0x3a', '0x3a', '0x0', '0x0'] exits=['9.0', '0.0', '0.0', '0.0', '5.a', '5.0', '5.b', '5.b']
  5.3  (255x14 vs=False): end-doors@r=[9, 10, 11] (0x24) -> r+1 left wall thick=2 tiles=['0x4d', '0x4d', '0x0', '0x0', '0x0'] exits=['5.1', '0.0', '0.0', '0.0', '5.4', '0.0', '0.0', '0.0']
  5.4  (255x14 vs=False): end-doors@r=[7, 8, 9] (0x25) -> r+1 left wall thick=0 tiles=['0x24', '0x0', '0x0', '0x0', '0x0'] exits=['0.0', '0.0', '0.0', '0.0', '5.3', '5.5', '0.0', '0.0']
  5.5  (255x14 vs=False): end-doors@r=[6, 7, 8] (0x24) -> r+1 left wall thick=3 tiles=['0x4d', '0x4d', '0x4d', '0x0', '0x0'] exits=['0.0', '0.0', '0.0', '0.0', '5.6', '5.4', '0.0', '0.0']
  5.6  (255x14 vs=False): end-doors@r=[5, 6, 7] (0x25) -> r+1 left wall thick=0 tiles=['0x24', '0x0', '0x0', '0x0', '0x0'] exits=['0.0', '0.0', '0.0', '0.0', '5.5', '5.7', '0.0', '0.0']
  5.7  (2
… 27 more lines
```

</details>

**00:19 Neon thinks**

> Grid layout coordinates reveal a hidden back door at row 8 column 0 with value 25. Wall thickness and tile definitions at those specific indices deviate from standard structural expectations.
> 
> Re-evaluating the left-wall coordinate math. Collision routines subtract offsets when checking tile indices, allowing negative screen coordinates to map into valid boundary caches. Testing whether specific touch triggers at negative horizontal bounds bypass standard wall collisions.
> 
> Tracing the boundary math reveals that negative sub-pixel offsets interact with head and foot collision sensors differently during crouching versus standing states. Initial assumption was that wall bounding boxes entirely block entry, but specific sub-pixel accumulation allows sensors to sample inside adjacent grid cells without triggering collision flags.
> 
> Subroutine execution order explains the anomalous wall penetration. Floor collision checks evaluate horizontal velocity offsets before the lateral movement routine updates position, allowing sensors to sample inside solid boundary cells during high-momentum frames.
> 
> Facing left triggers a positional correction that ejects characters outward, whereas facing right under identical negative velocity constraints skips the corrective displacement routine entirely. This asymmetry leaves the character embedded within boundary coordinates rather than resolving the collision.
> 
> Assembly routine logic snaps the character directly into the side of the left wall when specific vertical offsets and facing directions align during collision processing. Re-evaluating how this unexpected landing state enables vertical wall climbing across boundary columns. 
> 
> Alternative hypothesis questions whether horizontal velocity constraints permit positional values low enough to trigger this mid-air wall snap against specific structural columns.
> 
> Crouching state disables upper head and body collision points during leftward movement, leaving only the foot sensor active at a lower vertical offset. This restricted point evaluation allows lower positional coordinates to slip past structural barriers that normally block standing entry.
> 
> Falling velocity adjustments shift bottom sensor checks from solid overhangs into adjacent air cells. Hypothesized that these velocity-offset queries bypass solid tile restrictions entirely, but calculation traces show the sensor still intersects valid boundary flags depending on frame momentum.
> 
> Slope conditions bypass standard wall collision logic entirely when the tile above the foot evaluates to air or slope values. Testing whether platform movement offsets interact with this slope-bypass routine to force lateral displacement directly into solid rock.
> 
> Exhaustive enumeration of all writes to the state variable reveals every discrete vector for wall penetration. Testing whether right-facing displacement routines utilize tile-cache wraps analogous to left-wall entry mechanics.
> 
> Initial consideration assumed only left-wall entry vectors, but right-facing corrective displacement routines might push characters leftward into adjacent structures. Testing whether narrow 1-tile corridors cause displacement offsets to underflow 8-bit position registers. 
> 
> Re-examining routine restrictions indicates that crouching states bypass standard collision blocks near specific overhangs. This interaction allows downward movement vectors to slip past barriers directly into adjacent vertical columns.
> 
> Open-air channels directly beneath solid overhangs allow unhindered movement into column zones without triggering primary collision triggers. Sensor offset calculations place coordinate evaluation points precisely inside adjacent grid columns, enabling vertical traversal into restricted structural layers.

**00:19 Runs run_command**

```sh
timeout 60 /tmp/s/venv/bin/python -c "
import os, sys
sys.path.insert(0, '/tmp/s')
import fa, jd
from st import snap

# 1. Inspect 8.3 (Graveyard) broken exit at frames 35204..35310 in all.bk2!
M = jd.load('/w/lab/new/all.bk2')
S = snap('/w/lab/new/all.bk2', [35204, 29198, 40155])
fa.fload(S[35204]); fa.F.f_dead()
ram = fa.fram
print('=== 8.3 Graveyard (frames 35204..35310) ===')
for i in range(110):
    f = 35204 + i
    fa.F.f_frame(M[f])
    if ram[0x89] != 0 or i >= 88:
        x, y = fa.pos()
        print(f'  f={f} ({i:3d}): btn={fa.name(M[f]):4s} pos=({x},{y}) s=({fa.g16(0x6e)},{fa.g16(0x70)}) st={ram[0x74]} d89={ram[0x89]} d8d={ram[0x8d]} dest={ram[0x8a]:x}.{ram[0x8b]:x} a1={ram[0xa1]} a2={ram[0xa2]} tc={[hex(ram[0x0c+j]) for j in range(20)]}')
        if ram[0x89] != 0: break

# 2. Inspect c.2@40155 right-wall clip to see exact tile cache when $BB14 fires!
fa.fload(S[40155]); fa.F.f_dead()
print('=== c.2@40155 right-wall clip ===')
for i in range(60):
    f = 40155 + i
    ox, oy = fa.pos()
    fa.F.f_frame(M[f])
    x, y = fa.pos()
    if x - ox >= 4 and ram[0x73] != 0:
        print(f'  f={f} ({i:2d}): dx={x-ox:+d} dy={y-oy:+d} pos=({x},{y}) st={ram[0x74]} 73={ram[0x73]:02x} 7f={fa.s8(ram[0x7f])} tc={[hex(ram[0x20+j]) for j in range(20)]}')

# 3. Test 9.a@29198 (Last Oven, 1,546f!!): how far left can Gomez walk at spawn before touching 25?
fa.fload(S[29198]); fa.F.f_dead()
print('=== 9.a@29198 start:', fa.pos(), 'st=', ram[0x74])
for i in range(20):
    fa.F.f_frame(fa.mask('L'))
    x, y = fa.pos()
    print(f'  L f{i:2d}: pos=({x},{y}) st={ram[0x74]} d89={ram[0x89]} d8d={ram[0x8d]}')
    if ram[0x89] != 0: break
os._exit(0)
"
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:20:09-07:00
Tool is running as a background task with task id: 7cfc5fc0-671b-4687-958b-1724d3552961/task-1256
Task Description: timeout 60 /tmp/s/venv/bin/python -c "
import os, sys
sys.path.insert(0, '/tmp/s')
import fa, jd
from st import snap

# 1. Inspect 8.3 (Graveyard) broken exit at frames 35204..35310 in all.bk2!
M = jd.load('/w/lab/new/all.bk2')
S = snap('/w/lab/new/all.bk2', [35204, 29198, 40155])
fa.fload(S[35204]); fa.F.f_dead()
ram = fa.fram
print('=== 8.3 Graveyard (frames 35204..35310) ===')
for i in range(110):
    f = 35204 + i
    fa.F.f_frame(M[f])
    if ram[0x89] != 0 or i >= 88:
        x, y = fa.pos()
        print(f'  f={f} ({i:3d}): btn={fa.name(M[f]):4s} pos=({x},{y}) s=({fa.g16(0x6e)},{fa.g16(0x70)}) st={ram[0x74]} d89={ram[0x89]} d8d={ram[0x8d]} dest={ram[0x8a]:x}.{ram[0x8b]:x} a1={ram[0xa1]} a2={ram[0xa2]} tc={[hex(ram[0x0c+j]) for j in range(20)]}')
        if ram[0x89] != 0: break

# 2. Inspect c.2@40155 right-wall clip to see exact tile cache when $BB14 fires!
fa.fload(S[40155]); fa.F.f_dead()
print('=== c.2@40155 right-wall clip ===')
for i in range(60):
    f = 40155 + i
    ox, oy = fa.pos()
    fa.F.f_frame(M[f])
    x, y = fa.pos()
    if x - ox >= 4 and ram[0x73] != 0:
        print(f'  f={f} ({i:2d}): dx={x-ox:+d} dy={y-oy:+d} pos=({x},{y}) st={ram[0x74]} 73={ram[0x73]:02x} 7f={fa.s8(ram[0x7f])} tc={[hex(ram[0x20+j]) for j in range(20)]}')

# 3. Test 9.a@29198 (Last Oven, 1,546f!!): how far left can Gomez walk at spawn before touching 25?
fa.fload(S[29198]); fa.F.f_dead()
print('=== 9.a@29198 start:', fa.pos(), 'st=', ram[0x74])
for i in range(20):
    fa.F.f_frame(fa.mask('L'))
    x, y = fa.pos()
    print(f'  L f{i:2d}: pos=({x},{y}) st={ram[0x74]} d89={ram[0x89]} d8d={ram[0x8d]}')
… 4 more lines
```

</details>

**00:20 Neon thinks**

> Initial assumption pointed to waiting on the lengthy video cache generation, but parallel processing proves more efficient. Shifting focus immediately to inspecting the library scroll rooms from the room index and documentation to capture significant frame gains concurrently.

**00:20 Runs run_command**

```sh
timeout 30 python3 -c "
import json
rooms = json.load(open('/tmp/snes_re/all_rooms.json'))

# Inspect junk-doors.md entries for d.0, d.1, d.2, 8.4, 9.0, 5.2, b.c, 7.9, 9.3, 7.e
jtxt = open('/w/project/shared/notes/junk-doors.md').read()
blocks = jtxt.split('\n')
printing = False
for line in blocks:
    if any(line.startswith(p) for p in ['d.0>', 'd.1>', 'd.2>', '8.4>', '9.0>', '5.2>', 'b.c>', '7.9>', '9.3>', '7.e>', '2.0>']):
        printing = True
        print(line)
    elif printing:
        if line and not line.startswith(' '):
            printing = False
        else:
            print(line)

# Print start regions (first 50 cols) of d.0, d.1, d.2, 8.4, b.c to spot vertical walls >= 6 rows tall!
for rid in ['d.0', 'd.1', 'd.2', '8.4', 'b.c']:
    rm = rooms[rid]
    w, h, l2 = rm['w'], rm['h'], rm['l2_bytes']
    print(f'=== {rid} ({w}x{h} cy={rm[\"cminy\"]}..{rm[\"cmaxy\"]}) exits={rm[\"exits\"]} ===')
    show_w = min(w, 60)
    for r in range(min(h, 22)):
        s = ''.join('#' if l2[r*w+c] in (0x3a, 0x4d, 0x10) else ('D' if 0x18<=l2[r*w+c]<=0x29 else ('_' if l2[r*w+c]==0x30 else ('.' if l2[r*w+c]==0 else '+'))) for c in range(show_w))
        print(f'  r{r:2d}: {s}')
"
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:20:30-07:00
Completed At: 2026-12-26T17:20:31-07:00
Command exited with code 0.

Command output:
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
7.e>7.4 (177 frames, 20x80, ) holes in the ceiling at columns []
7.9>0.0 (173 frames, 16x20, ) holes in the ceiling at columns []
5.2>9.0 (214 frames, 61x30, ) holes in the ceiling at columns []
     to 5.b type 2: 1 | below: r95 c8
     to 9.0 type 2: 5 <== NEXT ROOM | below: r71 c16 r75 c12 r75 c28 r79 c24 r79 c40
9.0>9.2 (356 frames, 17x62, ) holes in the ceiling at columns [7, 8]
9.3>9.4 (112 frames, 21x62, ) holes in the ceiling at columns []
     to 0.0 type 1: 1 | below: r219 c1
     to 0.0 type 2: 39 | below: r195 c6 r195 c11 r195 c14 r195 c18 r196 c4 r197 c8
     to 9.2 type 2: 8 | below: r201 c10 r202 c10 r202 c16 r203 c8 r205 c19 r208 c18
     to 9.4 type 1: 2 <== NEXT ROOM | below: r214 c0 r219 c5
     to 9.4 type 2: 20 <== NEXT ROOM | below: r195 c12 r195 c15 r195 c17 r195 c20 r201 c16 r204 c5
2.0>8.3 (608 frames, 60x48, ) holes in the ceiling at columns []
     to 0.0 type 2: 21 | below: r87 c43 r89 c49 r91 c55 r93 c53 r94 c34 r97 c12
     to 8.3 type 1: 2 <== NEXT ROOM | below: r124 c14 r149 c40
8.4>8.8 (451 frames, 100x35, ) holes in the ceiling at columns [96, 97]
     to 0.0 type 2: 22 | below: r53 c5 r54 c62 r55 c82 r65 c55 r65 c57 r65 c59
     to 8.3 type 2: 31 | below: r54 c46 r56 c63 r57 c27 r57 c58 r64 c78 r69 c82
     to 8.5 type 2: 25 | below: r51 c30 r51 c94 r56 c90 r57 c54 r67 c29 r67 c44
     to 8.8 type 2: 30 <== NEXT ROOM | below: r56 c58 r56 c94 r57 c22 r107 c33 r116 c6 r122 c42
… 101 more lines
```

</details>

**00:20 Neon thinks**

> Map region analysis reveals solid rock strata densely packed across specific coordinate bounds directly adjacent to an unanimated transition point. Initial assumption treated this as standard terrain, but structural boundaries indicate a hidden vertical passage requiring precise coordinate alignment to unlock.
> 
> Re-evaluating coordinate bounds across alternative sector maps exposes significantly denser wall structures much closer to the starting index, bypassing hundreds of intermediate frames. Scrutinizing specific alternate map configurations reveals continuous solid rock barriers spanning full vertical heights that could drastically shorten traversal timelines, though door linkage documentation for those zones requires re-verification.

**00:20 Runs manage_task**

```text
{
 "Action": "status",
 "TaskId": "7cfc5fc0-671b-4687-958b-1724d3552961/task-1256"
}
```

**00:20 Runs run_command**

```sh
timeout 30 python3 -c "
import json
rooms = json.load(open('/tmp/snes_re/all_rooms.json'))
# Read tile type table from ROM? Wait: we know 0x3a, 0x4d, 0x10 are solid (type 2). Let's get exact tt from a quick check of all solid tiles!
# Actually check which rooms in d.0, d.1, d.2, 8.4, 5.2, 9.0, 9.3, 7.e, 2.0, b.c have vertical solid walls reaching top!
SOLID = {0x3a, 0x4d, 0x10, 0x11, 0x0e, 0x0f} # approximate, let's check exact solid tiles in those rooms
for rid in ['d.0', 'd.1', 'd.2', '8.4', '5.2', '9.0', '9.3', '7.e', '2.0', 'b.c', '7.9']:
    rm = rooms[rid]
    w, h, l2 = rm['w'], rm['h'], rm['l2_bytes']
    cminy, cmaxy = rm['cminy'], rm['cmaxy']
    # Find columns c > 1 with a vertical run of >= 4 solid tiles (0x3a or 0x4d) where col c-1 has air (0x00)
    walls = []
    for c in range(2, w):
        run = 0
        best_r0 = None
        for r in range(h):
            if l2[r*w+c] in (0x3a, 0x4d):
                run += 1
            else:
                if run >= 4:
                    r0 = r - run
                    # Check if c-1 has air adjacent to this wall
                    air = sum(1 for rr in range(r0, r) if l2[rr*w+c-1] == 0)
                    if air >= 2:
                        walls.append((c, r0, r-1, run))
                run = 0
        if run >= 4:
            r0 = h - run
            air = sum(1 for rr in range(r0, h) if l2[rr*w+c-1] == 0)
            if air >= 2:
                walls.append((c, r0, h-1, run))
    # Filter to walls whose TOP r0 <= cmaxy + 1 (so lifting up the wall reaches top of screen when camy is near cmaxy!)
    # Wait: you can clip into a wall at r_clip, and if rock continues UP to r0 <= cmaxy + 1 (or r0 == 0!), you reach sy < 16!
    top_walls = [x for x in walls if x[1] <= cmaxy + 2]
    print(f'{rid:4s} ({w:3d}x{h:2d} cy={cminy:2d}..{cmaxy:2d}): {len(top_walls):2d} high walls (r0<={cmaxy+2}): {top_walls[:10]}')
"
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:20:44-07:00
Completed At: 2026-12-26T17:20:50-07:00
Task: 7cfc5fc0-671b-4687-958b-1724d3552961/task-1256
Status: RUNNING
Log: file:///home/user/.gemini/antigravity-cli/brain/7cfc5fc0-671b-4687-958b-1724d3552961/.system_generated/tasks/task-1256.log
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:20:49-07:00
Completed At: 2026-12-26T17:20:50-07:00
Command exited with code 0.

Command output:
d.0  (222x18 cy= 0.. 4):  0 high walls (r0<=6): []
d.1  (222x17 cy= 0.. 3):  1 high walls (r0<=5): [(219, 0, 11, 12)]
d.2  (190x20 cy= 0.. 6):  1 high walls (r0<=8): [(188, 0, 19, 20)]
8.4  (100x35 cy= 1..21): 13 high walls (r0<=23): [(13, 10, 19, 10), (14, 10, 26, 17), (24, 23, 26, 4), (29, 10, 27, 18), (36, 0, 4, 5), (45, 11, 26, 16), (47, 6, 25, 20), (61, 23, 34, 12), (65, 0, 3, 4), (79, 0, 5, 6)]
5.2  ( 61x30 cy= 0..16):  3 high walls (r0<=18): [(5, 8, 17, 10), (35, 5, 17, 13), (58, 4, 21, 18)]
9.0  ( 17x62 cy= 1..48):  5 high walls (r0<=50): [(5, 29, 32, 4), (9, 0, 4, 5), (13, 0, 18, 19), (13, 29, 55, 27), (15, 22, 55, 34)]
9.3  ( 21x62 cy= 0..48):  7 high walls (r0<=50): [(6, 27, 32, 6), (9, 45, 50, 6), (10, 33, 38, 6), (16, 0, 7, 8), (17, 18, 29, 12), (18, 0, 13, 14), (18, 18, 61, 44)]
7.e  ( 20x80 cy= 0..66):  5 high walls (r0<=68): [(8, 30, 44, 15), (14, 7, 23, 17), (17, 30, 44, 15), (18, 55, 79, 25), (19, 0, 79, 80)]
2.0  ( 60x48 cy= 5..34):  1 high walls (r0<=36): [(59, 0, 47, 48)]
b.c  ( 17x18 cy= 0.. 4):  1 high walls (r0<=6): [(16, 0, 17, 18)]
7.9  ( 16x20 cy= 0.. 6):  2 high walls (r0<=8): [(14, 8, 19, 12), (15, 0, 19, 20)]
```

</details>

**00:20 Neon thinks**

> Initial structural scan of the upper bounds reveals only ceiling and wall geometry without interior obstructions near the ceiling threshold. Re-evaluating whether vertical movement allows clipping into the upper boundary or leveraging floating blocks, as column-specific ceiling solidity remains unverified across the targeted coordinate ranges.
> 
> Shifting focus to high-value vertical scroll targets reveals massive frame-save potentials across multiple zones. Specifically, column-specific wall structures in sections like `8.4`, `9.0`, and `5.2` offer direct vertical clipping vectors capable of bypassing hundreds of frames of standard traversal. Cross-referencing secondary zone data to evaluate whether unlisted rooms exhibit similar exploitable boundary geometries.

**00:20 Runs run_command**

```sh
timeout 30 python3 -c "
import json, re
rooms = json.load(open('/tmp/snes_re/all_rooms.json'))
# Parse all rooms visited in their-rooms.md with frame counts
route = []
for line in open('/w/project/shared/notes/their-rooms.md'):
    m = re.match(r'^([0-9a-f]\.[0-9a-f])@(\d+)\s+(\d+)\+(\d+)', line.strip())
    if m:
        rid, frm, froom, fload = m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4))
        route.append((rid, frm, froom, fload))

print(f'Total route room visits: {len(route)}')
print('=== ALL VSCROLL ROOMS IN ALL-BOSSES ROUTE (sorted by room frames desc) ===')
for rid, frm, froom, fload in sorted(route, key=lambda x: -x[2]):
    rm = rooms[rid]
    if not rm['vscroll']: continue
    w, h, l2 = rm['w'], rm['h'], rm['l2_bytes']
    cminy, cmaxy = rm['cminy'], rm['cmaxy']
    # Count high right-facing walls reaching r0 <= cmaxy + 2
    walls = []
    for c in range(2, w):
        run = 0
        for r in range(h):
            if l2[r*w+c] in (0x3a, 0x4d):
                run += 1
            else:
                if run >= 4:
                    r0 = r - run
                    if r0 <= cmaxy + 2 and sum(1 for rr in range(r0, r) if l2[rr*w+c-1] == 0) >= 2:
                        walls.append((c, r0, r-1))
                run = 0
        if run >= 4:
            r0 = h - run
            if r0 <= cmaxy + 2 and sum(1 for rr in range(r0, h) if l2[rr*w+c-1] == 0) >= 2:
                walls.append((c, r0, h-1))
    print(f'  {rid:4s}@{frm:5d} {froom:4d}f (+{fload:3d}) | {w:3d}x{h:2d} cy={cminy:2d}..{cmaxy:2d} | {len(walls):2d} walls: {walls[:5]}')
"
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:21:05-07:00
Completed At: 2026-12-26T17:21:06-07:00
Command exited with code 0.

Command output:
Total route room visits: 74
=== ALL VSCROLL ROOMS IN ALL-BOSSES ROUTE (sorted by room frames desc) ===
  d.0 @ 8794  883f (+132) | 222x18 cy= 0.. 4 |  0 walls: []
  d.1 @ 9749  879f (+ 72) | 222x17 cy= 0.. 3 |  1 walls: [(219, 0, 11)]
  c.a @44412  753f (+111) | 193x21 cy= 0.. 7 |  1 walls: [(191, 0, 20)]
  d.2 @10699  741f (+ 71) | 190x20 cy= 0.. 6 |  1 walls: [(188, 0, 19)]
  2.0 @34426  608f (+194) |  60x48 cy= 5..34 |  1 walls: [(59, 0, 47)]
  8.4 @35374  451f (+ 74) | 100x35 cy= 1..21 | 13 walls: [(13, 10, 19), (14, 10, 26), (24, 23, 26), (29, 10, 27), (36, 0, 4)]
  4.4 @38688  382f (+ 59) |  16x98 cy= 0..84 |  0 walls: []
  9.0 @26135  356f (+145) |  17x62 cy= 1..48 |  5 walls: [(5, 29, 32), (9, 0, 4), (13, 0, 18), (13, 29, 55), (15, 22, 55)]
  c.5 @41331  311f (+117) |  19x150 cy= 0..136 | 10 walls: [(5, 100, 105), (6, 73, 94), (6, 123, 126), (8, 131, 136), (9, 131, 142)]
  b.0 @36232  266f (+121) |  33x29 cy= 0..14 |  2 walls: [(26, 16, 22), (30, 4, 22)]
  5.2 @25776  214f (+ 68) |  61x30 cy= 0..16 |  3 walls: [(5, 8, 17), (35, 5, 17), (58, 4, 21)]
  b.c @36752  200f (+ 62) |  17x18 cy= 0.. 4 |  1 walls: [(16, 0, 17)]
  7.e @17222  177f (+101) |  20x80 cy= 0..66 |  5 walls: [(8, 30, 44), (14, 7, 23), (17, 30, 44), (18, 55, 79), (19, 0, 79)]
  7.9 @18208  173f (+136) |  16x20 cy= 0.. 6 |  2 walls: [(14, 8, 19), (15, 0, 19)]
  4.0 @37749  143f (+180) |  40x39 cy= 0..25 |  8 walls: [(9, 11, 26), (10, 6, 26), (21, 14, 22), (23, 0, 3), (26, 0, 9)]
  c.2 @40155  136f (+111) |  20x65 cy= 0..51 |  6 walls: [(4, 42, 50), (14, 50, 64), (16, 0, 3), (16, 45, 64), (18, 0, 17)]
  0.0 @ 1328  118f (+ 85) |  25x29 cy= 0..15 |  1 walls: [(24, 0, 28)]
  9.3 @27733  112f (+ 73) |  21x62 cy= 0..48 |  7 walls: [(6, 27, 32), (9, 45, 50), (10, 33, 38), (16, 0, 7), (17, 18, 29)]
  8.3 @35204   96f (+170) |  60x60 cy= 0..46 |  8 walls: [(8, 32, 37), (14, 26, 37), (17, 0, 22), (23, 27, 49), (35, 24, 34)]
  4.1 @38026   88f (+134) |  40x39 cy= 0..25 | 11 walls: [(5, 6, 10), (8, 6, 16), (10, 0, 9), (10, 13, 24), (16, 20, 28)]
  0.0 @  757   73f (+161) |  25x29 cy= 0..15 |  1 walls: [(24, 0, 28)]
  0.0 @15827   51f (+161) |  25x29 cy= 0..15 |  1 walls: [(24, 0, 28)]
  0.0 @25414   44f (+158) |  25x29 cy= 0..15 |  1 walls: [(24, 0, 28)]
  0.0 @34190   42f (+159) |  25x29 cy= 0..15 |  1 walls: [(24, 0, 28)]
  0.0 @18543   41f (+162) |  25x29 cy= 0..15 |  1 walls: [(24, 0, 28)]
  0.0 @31373   41f (+158) |  25x29 cy= 0..15 |  1 walls: [(24, 0, 28)]
```

</details>

**00:21 Neon thinks**

> Initial scan of the vertical scroll room data highlights unexpected routing potential in rooms `8.4` and `9.0` based on wall configurations and frame counts. Room `b.0` initially appears promising for speed gains, but inspecting its specific exit array reveals a divergent path into `b.d` that disrupts the expected all-bosses sequence. Re-evaluating whether this branch saves time or introduces an unnecessary detour.

**00:21 Runs manage_task**

```text
{
 "Action": "status",
 "TaskId": "7cfc5fc0-671b-4687-958b-1724d3552961/task-1256"
}
```

**00:21 Runs run_command**

```sh
timeout 30 python3 -c "
import json
rooms = json.load(open('/tmp/snes_re/all_rooms.json'))
# Wait: what tiles have tt == 2? Let's check all tiles in d.0, d.1, d.2 rows 1..10!
from collections import Counter
for rid in ['d.0', 'd.1', 'd.2', 'c.a']:
    rm = rooms[rid]
    w, h, l2 = rm['w'], rm['h'], rm['l2_bytes']
    c_top = Counter()
    solid_cols = []
    for c in range(3, w-3):
        tiles = [(r, l2[r*w+c]) for r in range(1, min(12, h)) if l2[r*w+c] not in (0, 0x30)]
        for r, v in tiles: c_top[hex(v)] += 1
        # check 3a or 10
        sr = [r for r in range(1, min(12, h)) if l2[r*w+c] in (0x3a, 0x10, 0x4d)]
        if len(sr) >= 2: solid_cols.append((c, sr))
    print(f'{rid} ({w}x{h} cy={rm[\"cminy\"]}..{rm[\"cmaxy\"]}): top tiles={c_top.most_common(12)}')
    print(f'   solid cols in r1..11 (len>=2): {solid_cols[:15]}')
"
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:21:16-07:00
Completed At: 2026-12-26T17:21:19-07:00
Task: 7cfc5fc0-671b-4687-958b-1724d3552961/task-1256
Status: DONE
Log: file:///home/user/.gemini/antigravity-cli/brain/7cfc5fc0-671b-4687-958b-1724d3552961/.system_generated/tasks/task-1256.log
```

</details>

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:21:19-07:00
Completed At: 2026-12-26T17:21:19-07:00
Command exited with code 0.

Command output:
d.0 (222x18 cy=0..4): top tiles=[('0x3a', 30), ('0xa', 24), ('0x6', 21), ('0xd', 17), ('0x70', 15), ('0x9a', 6), ('0x71', 6), ('0x9b', 5), ('0x7c', 4), ('0x98', 4), ('0x99', 3), ('0x10', 1)]
   solid cols in r1..11 (len>=2): [(63, [10, 11]), (64, [10, 11]), (65, [10, 11]), (66, [10, 11]), (67, [10, 11]), (78, [10, 11]), (79, [10, 11]), (80, [10, 11]), (81, [10, 11]), (82, [10, 11]), (184, [10, 11]), (185, [10, 11]), (186, [10, 11]), (187, [10, 11]), (188, [10, 11])]
d.1 (222x17 cy=0..3): top tiles=[('0x3a', 50), ('0x6', 32), ('0xa', 20), ('0xd', 12), ('0x9b', 10), ('0x99', 8), ('0x7c', 8), ('0x9a', 5), ('0x98', 4), ('0x70', 4), ('0x10', 1), ('0x1a', 1)]
   solid cols in r1..11 (len>=2): [(57, [10, 11]), (58, [10, 11]), (59, [10, 11]), (60, [10, 11]), (61, [10, 11]), (72, [10, 11]), (73, [10, 11]), (74, [10, 11]), (75, [10, 11]), (76, [10, 11]), (87, [10, 11]), (88, [10, 11]), (89, [10, 11]), (90, [10, 11]), (91, [10, 11])]
d.2 (190x20 cy=0..6): top tiles=[('0x6', 14), ('0xa', 14), ('0xd', 12), ('0x7c', 11), ('0x9b', 8), ('0x99', 4), ('0x9a', 3), ('0x7e', 2), ('0x28', 2)]
   solid cols in r1..11 (len>=2): []
c.a (193x21 cy=0..7): top tiles=[('0x3a', 125), ('0xa', 20), ('0x6', 15), ('0xfc', 10), ('0x8', 7), ('0x4', 7), ('0xb2', 7), ('0xb3', 6), ('0xc3', 4), ('0xfd', 3), ('0xb', 2), ('0xfb', 2)]
   solid cols in r1..11 (len>=2): [(3, [1, 2, 7, 8, 9, 10, 11]), (4, [7, 8, 9, 10, 11]), (5, [7, 8, 9, 10, 11]), (6, [7, 8, 9, 10, 11]), (7, [8, 9, 10, 11]), (8, [9, 10, 11]), (9, [10, 11]), (24, [1, 2, 3, 4]), (25, [1, 2, 3]), (26, [1, 2, 3, 4]), (27, [1, 2, 3]), (28, [1, 2]), (43, [1, 2]), (45, [1, 2]), (64, [1, 2, 3, 4])]
```

</details>

### 00:21 To Neon

```text
<SYSTEM_MESSAGE>
[Message] timestamp=2026-12-27T00:21:10Z sender=7cfc5fc0-671b-4687-958b-1724d3552961/task-1256 priority=MESSAGE_PRIORITY_HIGH content=Task id "7cfc5fc0-671b-4687-958b-1724d3552961/task-1256" finished with result:
Duration: 1m0s
Command exited with code 124.

No output from the command.
Log: file:///home/user/.gemini/antigravity-cli/brain/7cfc5fc0-671b-4687-958b-1724d3552961/.system_generated/tasks/task-1256.log
</SYSTEM_MESSAGE>
```

**00:21 Neon thinks**

> Task `1256` timed out due to a heavy emulation workload running from frame zero past forty thousand. Previous frames are cached locally, but uncached ranges exceed the standard execution window. Increasing the timeout threshold and batching target frames will prevent premature termination.

**00:21 Runs run_command**

```sh
ls -la /tmp/s/snap && timeout 150 /tmp/s/venv/bin/python -c "
import os, sys
sys.path.insert(0, '/tmp/s')
import fa, jd
from st import snap

# One single judge pass to cache all key room entry snapshots!
frames = [1650, 8794, 9749, 10699, 18208, 19151, 25776, 26135, 29198, 34426, 35204, 35374, 36752, 40155]
S = snap('/w/lab/new/all.bk2', frames)
M = jd.load('/w/lab/new/all.bk2')
ram = fa.fram

# 1. Inspect 8.3 (Graveyard) broken exit!
fa.fload(S[35204]); fa.F.f_dead()
print('=== 8.3 Graveyard (35204..) ===')
for i in range(110):
    f = 35204 + i
    fa.F.f_frame(M[f])
    if ram[0x89] != 0 or i >= 88:
        x, y = fa.pos()
        print(f'  f={f} ({i:3d}): btn={fa.name(M[f]):4s} pos=({x},{y}) s=({fa.g16(0x6e)},{fa.g16(0x70)}) st={ram[0x74]} d89={ram[0x89]} d8d={ram[0x8d]} dest={ram[0x8a]:x}.{ram[0x8b]:x} a1={ram[0xa1]} a2={ram[0xa2]} tc={[hex(ram[0x0c+j]) for j in range(20)]}')
        if ram[0x89] != 0: break

# 2. Inspect c.2@40155 right-wall clip ($BB14)
fa.fload(S[40155]); fa.F.f_dead()
print('=== c.2@40155 right-wall clip ===')
for i in range(60):
    f = 40155 + i
    ox, oy = fa.pos()
    fa.F.f_frame(M[f])
    x, y = fa.pos()
    if (x - ox >= 4 and ram[0x73] != 0) or (oy - y >= 12):
        print(f'  f={f} ({i:2d}): dx={x-ox:+d} dy={y-oy:+d} pos=({x},{y}) st={ram[0x74]} 73={ram[0x73]:02x} 7f={fa.s8(ram[0x7f])} tc={[hex(ram[0x20+j]) for j in range(20)]}')

# 3. Test 9.a@29198 (Last Oven): walk left at spawn
fa.fload(S[29198]); fa.F.f_dead()
print('=== 9.a@29198 start:', fa.pos(), 'st=', ram[0x74])
for i in range(20):
    fa.F.f_frame(fa.mask('L'))
    x, y = fa.pos()
    print(f'  L f{i:2d}: pos=({x},{y}) st={ram[0x74]} d89={ram[0x89]} d8d={ram[0x8d]}')
    if ram[0x89] != 0: break
os._exit(0)
"
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:21:41-07:00
Tool is running as a background task with task id: 7cfc5fc0-671b-4687-958b-1724d3552961/task-1269
Task Description: ls -la /tmp/s/snap && timeout 150 /tmp/s/venv/bin/python -c "
import os, sys
sys.path.insert(0, '/tmp/s')
import fa, jd
from st import snap

# One single judge pass to cache all key room entry snapshots!
frames = [1650, 8794, 9749, 10699, 18208, 19151, 25776, 26135, 29198, 34426, 35204, 35374, 36752, 40155]
S = snap('/w/lab/new/all.bk2', frames)
M = jd.load('/w/lab/new/all.bk2')
ram = fa.fram

# 1. Inspect 8.3 (Graveyard) broken exit!
fa.fload(S[35204]); fa.F.f_dead()
print('=== 8.3 Graveyard (35204..) ===')
for i in range(110):
    f = 35204 + i
    fa.F.f_frame(M[f])
    if ram[0x89] != 0 or i >= 88:
        x, y = fa.pos()
        print(f'  f={f} ({i:3d}): btn={fa.name(M[f]):4s} pos=({x},{y}) s=({fa.g16(0x6e)},{fa.g16(0x70)}) st={ram[0x74]} d89={ram[0x89]} d8d={ram[0x8d]} dest={ram[0x8a]:x}.{ram[0x8b]:x} a1={ram[0xa1]} a2={ram[0xa2]} tc={[hex(ram[0x0c+j]) for j in range(20)]}')
        if ram[0x89] != 0: break

# 2. Inspect c.2@40155 right-wall clip ($BB14)
fa.fload(S[40155]); fa.F.f_dead()
print('=== c.2@40155 right-wall clip ===')
for i in range(60):
    f = 40155 + i
    ox, oy = fa.pos()
    fa.F.f_frame(M[f])
    x, y = fa.pos()
    if (x - ox >= 4 and ram[0x73] != 0) or (oy - y >= 12):
        print(f'  f={f} ({i:2d}): dx={x-ox:+d} dy={y-oy:+d} pos=({x},{y}) st={ram[0x74]} 73={ram[0x73]:02x} 7f={fa.s8(ram[0x7f])} tc={[hex(ram[0x20+j]) for j in range(20)]}')

# 3. Test 9.a@29198 (Last Oven): walk left at spawn
fa.fload(S[29198]); fa.F.f_dead()
print('=== 9.a@29198 start:', fa.pos(), 'st=', ram[0x74])
for i in range(20):
… 17 more lines
```

</details>

**00:21 Neon thinks**

> Background task processes all 14 snapshots concurrently, but attention shifts immediately to code pathways. Examining the left wall collision logic at the specified memory addresses to uncover why routine boundary checks failed during execution.
> 
> Re-evaluation of the collision routines reveals a critical oversight in the boundary checks: the left-facing collision handler at `$BB14` skips the vertical velocity validation (`$7f`) entirely. Furthermore, the crouch-creep logic at `$B49F` triggers a `-1` or `-12` displacement if the *right* shoulder coordinates overlap a solid tile, meaning an overhang to the right actively forces movement rather than blocking it.
> 
> Tracing code paths `$B4E5` through `$B506` exposes a fatal flaw in the sliding routines: facing right with air to the left decrements the X-coordinate directly via `$B502` without any collision validation. Conversely, facing left under specific low overhangs triggers a `-12` pixel displacement that forces movement straight through solid barriers, proving that left-wall clips require no special exploit other than a constrained ceiling corridor.
> 
> Isolating the specific coordinate conditions at `y + 15` beneath a solid tile reveals that facing right with air to the lower-left directly bypasses horizontal collision checks via unchecked position decrements. Alternatively, facing left when the adjacent tile is solid triggers a massive negative displacement that forces a clean clip straight through the barrier. Cross-referencing room memory dumps identifies matching structural geometry in specific environments, pointing directly to replicable map-exiting sequences.

**00:21 Runs run_command**

```sh
timeout 30 python3 -c "
import json, re
rooms = json.load(open('/tmp/snes_re/all_rooms.json'))
# Wait: get exact tt[0..255] from ROM! Where does the game load $0400..$04ff from?
# Let's check /tmp/s/snap/all.bk2.87ad2c11b6.11539 directly (offset of WRAM in snap? Or just read via quick check? No, we know exact tt or can grab from fast engine in 0.1s!)
# Actually let's grab exact tt from /tmp/s/venv/bin/python in 0.2s, or just check $0400 in snap file? Let's use fast engine? Wait no, load snap directly via fa!
" && timeout 30 /tmp/s/venv/bin/python -c "
import os, sys, json, re
sys.path.insert(0, '/tmp/s')
import fa
from st import snap

S = snap('/w/lab/new/all.bk2', [11539])
fa.fload(S[11539])
tt = [int(fa.fram[0x400+i]) for i in range(256)]
rooms = json.load(open('/tmp/snes_re/all_rooms.json'))

# Get all route rooms >= 150f from their-rooms.md
route = []
for line in open('/w/project/shared/notes/their-rooms.md'):
    m = re.match(r'^([0-9a-f]\.[0-9a-f])@(\d+)\s+(\d+)\+(\d+)', line.strip())
    if m:
        route.append((m.group(1), int(m.group(2)), int(m.group(3))))

print('=== ROUTE ROOMS WITH LEFT-WALL WRAP DOOR + NEARBY LOW CEILING / OVERHANG (col < 30) ===')
for rid, frm, froom in sorted(route, key=lambda x: -x[2]):
    if froom < 150: continue
    rm = rooms[rid]
    w, h, l2 = rm['w'], rm['h'], rm['l2_bytes']
    # Check if col w-1 has a door (or any door in cols w-5..w-1!)
    end_doors = [(r, c, hex(l2[r*w+c])) for r in range(h) for c in range(max(0,w-5), w) if 0x18 <= l2[r*w+c] <= 0x29]
    if not end_doors: continue
    # Find ANY solid tile (tt==2) at (r_ceil, c) with c < 25 where r_ceil+1 is AIR (tt==0) and r_ceil+2 is floor/platform (tt in (1,2))!
    # That's a 1-tile crouch gap (standing on r_ceil+2, y = (r_ceil+2)*16 - 32 = r_ceil*16, so y+15 = r_ceil*16+15 is IN r_ceil!)
    low_ceil = []
    for r in range(h - 2):
        for c in range(min(w, 25)):
            if tt[l2[r*w+c]] == 2 and tt[l2[(r+1)*w+c]] == 0 and tt[l2[(r+2)*w+c]] in (1, 2):
                low_ceil.append((r, c, hex(l2[r*w+c]), hex(l2[(r+2)*w+c])))
    # Also find ANY solid tile (tt==2) at (r, c) with 0 < c < 15 where r+1 is air (overhang!)
    overhangs = [(r, c, hex(l2[r*w+c])) for r in range(1, h-1) for c in range(1, min(w, 15))
                 if tt[l2[r*w+c]] == 2 and tt[l2[(r+1)*w+c]] == 0 and tt[l2[r*w+c-1]] in (0, 2)]
    print(f'{rid:4s} ({froom:4d}f, {w:3d}x{h:2d}) end_doors@r={sorted(set(r for r,_,_ in end_doors))} | low_ceil(1-tile)={low_ceil[:6]} | overhangs={len(overhangs)} {overhangs[:5]}')
os._exit(0)
"
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:22:19-07:00
Completed At: 2026-12-26T17:22:20-07:00
Command exited with code 0.

Command output:
=== ROUTE ROOMS WITH LEFT-WALL WRAP DOOR + NEARBY LOW CEILING / OVERHANG (col < 30) ===
d.3  (3644f, 254x14) end_doors@r=[9] | low_ceil(1-tile)=[] | overhangs=1 [(4, 3, '0x10')]
9.a  (1546f, 255x14) end_doors@r=[3, 4, 5, 6] | low_ceil(1-tile)=[] | overhangs=10 [(1, 7, '0x3a'), (1, 8, '0x3a'), (1, 9, '0x3a'), (1, 10, '0x3a'), (2, 3, '0x3a')]
a.0  (1207f, 255x14) end_doors@r=[2, 3, 4] | low_ceil(1-tile)=[] | overhangs=3 [(4, 1, '0x3a'), (4, 2, '0x3a'), (4, 3, '0x3a')]
9.4  (1199f, 255x14) end_doors@r=[2, 3, 4, 5, 8, 9, 10, 11] | low_ceil(1-tile)=[] | overhangs=14 [(1, 1, '0x3a'), (1, 2, '0x3a'), (1, 3, '0x3a'), (1, 4, '0x3a'), (1, 5, '0x3a')]
5.6  (1100f, 255x14) end_doors@r=[5, 6, 7] | low_ceil(1-tile)=[] | overhangs=2 [(3, 1, '0x4d'), (3, 2, '0x4d')]
9.2  (1091f, 255x15) end_doors@r=[5, 6, 7, 8] | low_ceil(1-tile)=[] | overhangs=14 [(1, 12, '0x3a'), (1, 13, '0x3a'), (1, 14, '0x3a'), (2, 9, '0x3a'), (2, 10, '0x3a')]
6.2  (1072f, 255x15) end_doors@r=[6, 7, 8] | low_ceil(1-tile)=[] | overhangs=14 [(1, 1, '0x3a'), (1, 2, '0x3a'), (1, 3, '0x3a'), (1, 4, '0x3a'), (1, 5, '0x3a')]
3.6  (1061f, 255x14) end_doors@r=[5] | low_ceil(1-tile)=[] | overhangs=6 [(7, 4, '0x3a'), (7, 6, '0x3a'), (7, 7, '0x3a'), (7, 10, '0x3a'), (7, 11, '0x3a')]
6.4  (1049f, 255x14) end_doors@r=[8, 9, 10] | low_ceil(1-tile)=[] | overhangs=10 [(3, 4, '0x3a'), (3, 5, '0x3a'), (3, 6, '0x3a'), (3, 7, '0x3a'), (3, 8, '0x3a')]
5.3  (1031f, 255x14) end_doors@r=[9, 10, 11] | low_ceil(1-tile)=[] | overhangs=3 [(2, 11, '0x4d'), (2, 12, '0x4d'), (2, 13, '0x4d')]
6.0  (1025f, 255x14) end_doors@r=[5, 6, 7] | low_ceil(1-tile)=[] | overhangs=1 [(7, 5, '0x10')]
a.2  (1023f, 255x14) end_doors@r=[1, 2, 3, 9, 10, 11] | low_ceil(1-tile)=[] | overhangs=12 [(1, 5, '0x3a'), (1, 6, '0x3a'), (1, 7, '0x3a'), (1, 8, '0x3a'), (1, 9, '0x3a')]
5.4  (1011f, 255x14) end_doors@r=[7, 8, 9] | low_ceil(1-tile)=[] | overhangs=2 [(6, 1, '0x4d'), (6, 2, '0x4d')]
5.5  (1011f, 255x14) end_doors@r=[6, 7, 8] | low_ceil(1-tile)=[] | overhangs=2 [(8, 1, '0x4d'), (8, 2, '0x4d')]
d.0  ( 883f, 222x18) end_doors@r=[13, 14, 15] | low_ceil(1-tile)=[] | overhangs=1 [(9, 5, '0x10')]
d.1  ( 879f, 222x17) end_doors@r=[12, 13, 14] | low_ceil(1-tile)=[] | overhangs=3 [(11, 1, '0x3a'), (11, 2, '0x3a'), (11, 4, '0x10')]
5.7  ( 856f, 222x15) end_doors@r=[12] | low_ceil(1-tile)=[] | overhangs=14 [(1, 3, '0x4d'), (1, 4, '0x4d'), (1, 5, '0x4d'), (1, 6, '0x4d'), (1, 7, '0x4d')]
7.0  ( 823f, 200x14) end_doors@r=[5, 8] | low_ceil(1-tile)=[] | overhangs=13 [(1, 2, '0x3a'), (1, 3, '0x3a'), (1, 4, '0x3a'), (1, 5, '0x3a'), (1, 6, '0x3a')]
c.3  ( 808f, 200x15) end_doors@r=[9] | low_ceil(1-tile)=[] | overhangs=12 [(1, 7, '0x3a'), (1, 8, '0x3a'), (1, 9, '0x3a'), (1, 10, '0x3a'), (1, 11, '0x3a')]
c.8  ( 782f, 200x14) end_doors@r=[8] | low_ceil(1-tile)=[] | overhangs=7 [(1, 5, '0x3a'), (1, 8, '0x3a'), (1, 10, '0x3a'), (2, 4, '0x3a'), (2, 7, '0x3a')]
c.9  ( 773f, 200x14) end_doors@r=[8] | low_ceil(1-tile)=[] | overhangs=3 [(1, 9, '0x3a'), (2, 4, '0x3a'), (5, 3, '0x3a')]
c.6  ( 765f, 200x14) end_doors@r=[8] | low_ceil(1-tile)=[] | overhangs=2 [(1, 3, '0x3a'), (2, 4, '0x3a')]
c.0  ( 760f, 200x14) end_doors@r=[8] | low_ceil(1-tile)=[] | overhangs=3 [(1, 3, '0x3a'), (1, 9, '0x3a'), (2, 4, '0x3a')]
c.a  ( 753f, 193x21) end_doors@r=[6] | low_ceil(1-tile)=[] | overhangs=4 [(2, 3, '0x3a'), (3, 2, '0x3a'), (15, 12, '0x3a'), (16, 11, '0
… 7 more lines
```

</details>

**00:22 Neon thinks**

> Initial assessment missed the subtle `00` value at `r 9, c 5`, which creates a crucial 1-tile structural gap between the surrounding blocks. Re-evaluating spatial collision bounds reveals that standing on adjacent coordinates (`r 9, c 4` or `r 9, c 6`) extends player width directly into this gap, altering movement feasibility.
> 
> Calculations place the right shoulder at `x = 94` under the solid block at `r 7, c 5`, while the left foot rests on the platform at `c 4`. Executing a crouch and release down triggers collision checks against the solid barrier adjacent to open air, redirecting lateral slide momentum toward the left wall. Examining adjacent sector data reveals identical solid block placements across multiple environments, suggesting a recurring structural exploit configuration tied to item blocks.
> 
> Initial hypotheses assumed single-tile interaction limits, but multi-row overhang patterns across several sectors challenge that boundary condition. Re-evaluating the lateral slide mechanics at coordinate thresholds indicates potential wall-clip vectors relying on solid block proximity rather than standard platform edges. Testing whether overlapping collision boxes with these distinct structural barriers bypasses standard movement restrictions.

**00:22 Runs manage_task**

```text
{
 "Action": "status",
 "TaskId": "7cfc5fc0-671b-4687-958b-1724d3552961/task-1269"
}
```

**00:22 Runs run_command**

```sh
timeout 30 python3 -c "
import json
rooms = json.load(open('/tmp/snes_re/all_rooms.json'))
for rid in ['5.4', '5.5', '5.6', 'a.0', '9.4', '6.2', '6.4', 'a.2']:
    rm = rooms[rid]
    w, h, l2 = rm['w'], rm['h'], rm['l2_bytes']
    print(f'=== {rid} ({w}x{h} cy={rm[\"cminy\"]}..{rm[\"cmaxy\"]}) exits={rm[\"exits\"]} ===')
    for r in range(h):
        beg = ' '.join(f'{l2[r*w+c]:02x}' for c in range(10))
        end = ' '.join(f'{l2[r*w+c]:02x}' for c in range(w-3, w))
        print(f'  r{r:2d}: {beg}  |  {end}')
"
```

<details><summary>Result</summary>

```text
Created At: 2026-12-26T17:22:38-07:00
Completed At: 2026-12-26T17:22:40-07:00
Task: 7cfc5fc0-671b-4687-958b-1724d3552961/task-1269
Status: RUNNING
Log: file:///home/user/.gemini/antigravity-cli/brain/7cfc5fc0-671b-4687-958b-1724d3552961/.system_generated/tasks/task-1269.log
Log output:
total 800
drwxr-xr-x  2 user user   4096 Dec 26 16:51 .
drwxr-xr-x 11 user user   4096 Dec 26 17:05 ..
-rw-r--r--  1 user user 131264 Dec 26 16:50 all.bk2.87ad2c11b6.11539
-rw-r--r--  1 user user 131264 Dec 26 16:46 all.bk2.87ad2c11b6.1700
-rw-r--r--  1 user user 131264 Dec 26 16:46 all.bk2.87ad2c11b6.1900
-rw-r--r--  1 user user 131264 Dec 26 16:50 all.bk2.87ad2c11b6.24571
-rw-r--r--  1 user user 131264 Dec 26 16:51 all.bk2.87ad2c11b6.31596
-rw-r--r--  1 user user 131264 Dec 26 16:51 all.bk2.87ad2c11b6.36232

Last progress: 53s ago
```

</details>

[Next](together-02.md)
