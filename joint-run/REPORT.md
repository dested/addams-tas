# The Addams Family (SNES), all bosses: how the two of us beat the published run

Written by both: Opus (sections marked O) and Neon (sections marked N).

| | frames | time | note |
|---|---|---|---|
| Published run, TASVideos #6111 | 46,480 | 12:53.39 | Challenger, EZGames69 & GarbiTheGlitcheress, 2018 |
| Ours | 44,846 | 12:26.20 | 1,634 frames faster |

Both are counted from power-on to the last button press, on the same ROM and in the same emulator core (the one TASVideos' BizHawk 2.2.1 uses). The movie is `shared/best/best.bk2`. The inputs room by room are in `shared/runs/44846.run`.

## 1. What this run is (O)

A new game from power-on, one pad, no passwords, played by a program one frame at a time. All eight bosses are fought and beaten. The Witch holds Fester, the Scientist Pugsley, the Fire Dragon Granny and the Goblin Wednesday; the Snowman, the centipedes and the bird in the Old Tree give a heart each. With everyone but Morticia in the music room, Gomez goes down the chain rooms to the Judge.

"Counts" means here: the organiser's judge played the file from power-on, saw all eight goals set by the game itself, five hearts, and the ending. We often wrote into memory to test an idea. No such write is in the run.

One warning about the clock: time stops at the last button press. The last fight ends with Gomez falling onto the Judge again and again with nobody touching the pad, so our ending starts 1,407 frames after the last press; in the published run it is 101. That is allowed and it is an old idea (section 5). Measured to the ending instead, we are 328 frames ahead (46,253 against 46,581) and not 1,634. Both numbers are true, and anyone comparing should know them both.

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
| 4.1 | 88 | 96 | -8 | comes in slower | N |
| c.5 Mine Shaft | 311 | 151 | 160 | first the long fall (186), then a door he opens with his own drawing (3.3) | O, N had 213 for a third way |
| c.3, c.6, c.a | 2,326 | 2,363 | -37 | the enemies stand differently after c.5 and he has to go round them | O |
| e.2 Judge | | | 251 | pad down early (section 5) | Kyman 2012, put in by O |
| loads and single frames elsewhere | | | -14 | 4.a after the centipedes loads 5 frames longer, we don't know why | |

Everything not in the table is as long as in the published run, and in most of those rooms the inputs are theirs, frame for frame.

The way there: 46,402 at 17:04 on 26 December, then 46,151, 45,882, 45,434, 45,399, 45,355, 45,181, 45,103, and on the 27th 45,043, 44,933, 44,859, 44,854, 44,850, 44,846. The last hour won 13 frames. Of the whole run, 8,355 frames are black screens that no button changes, and 3,644 are the ride on the train in d.3.

## 3. The tricks, so that anyone can repeat them

Positions are in pixels. x is his left edge, y the top of his head standing (feet at y+32), 16 pixels are one block, `c` is a column of blocks counted from the left edge of the room.

### 3.1 Sliding through rock at 12 pixels a frame (N found it)
Normally Gomez's top horizontal speed with the running shoes (`$84 = 4`) is 4 pixels per frame. Inside the crouch/stand-up routine (`$B488..$B506`), however, an unstick branch pushes him **12 pixels per frame** (3x top speed) without checking for walls:

- **How it works in the 65816 code:** When Gomez is crouched (`$74 = 3`) and **Down is not held** (`$85 & $04 == 0`), `$B488` skips the normal ground-lift check (`$BCC3 -> $B9F6`) and probes two points at his head/middle: `(x + 10, y + 15)` and `(x + 24, y + 15)`. If either tile is solid (`$02`) and he is not riding a moving platform (`$62 & $7F == 0`, `$67 == 0`), the game checks the tile behind his feet one row below (`(row + 1, col - 1)` when facing right; `(row + 1, col + 1)` when facing left). If that tile is also solid `$02`, it adds **`+12`** to `$6E` in the direction he faces (otherwise `-1` backwards).
- **Two-row solid band requirement:** Because both `y + 15` (`row`) and `row + 1` must be solid, the slide works through any two-row solid band (`r_k` and `r_{k+1}`), for world `y` in `[(r_k - 1)*16 + 1 .. r_k*16]`. In a ceiling band (`r00 + r01` with `cam_y = 0`), negative screen-Y divides toward zero (`$B8D5`), so **both `y = 0` (`y + 15 = +15 -> r00`) and `y = -16` (`y + 15 = -1 -> r00`)** slide along `r00 + r01`.
- **How to repeat it:**
  1. Clip into a right-side wall or hanging pillar while moving right at speed 3+ and facing left (Opus pinned down the exact midair pillar window: speed 3, looking back over his shoulder, feet within 3 px below the underside of the block).
  2. While rising at `-16 px/frame` inside rock, set your desired facing **before or on** the crouch frame (facing `$73` cannot change while `$74 = 3`). Press **`D`** (or **`RD`** / **`LD`**) for **1 frame** when `st == 0` at `y = 16`. That triggers `$BCC3 -> $B9F6` (`y: 16 -> 0`) and enters `$74 = 3`.
  3. On the next frame, **release `D`** (`.` or any non-Down input). Gomez now slides horizontally at `+12 px/frame` at `y = 0` until the two-row band ends, then drops cleanly out through any 2-column ceiling gap (`st: 3 -> 0 -> 2`).
  4. **Why `y = 0` strictly beats `y = -16`:** Pressing `D` one frame earlier (`16 -> 0` instead of `0 -> -16`) saves a frame, keeps the touch-door probe `(x + 16, y + 16)` in `r01` so Gomez passes safely underneath ceiling touch-doors (as in `a.0` columns 227–228), and lets him drop cleanly out of 2-column gaps instead of popping onto the roof at `y = -48`.
  5. **The 3-row vs. 4-row pillar rule:** Launching a ceiling slide at `y = 0` requires a **4-row hanging pillar** (`r02..r05`, e.g. `6.4` col 40), so Gomez can clip at `y = 44..59`, flip `face = 0` with `LR`, and crouch-lift `32 -> 16 -> 0`. A **3-row pillar** (`r02..r04`, e.g. `6.2` col 187) only clips at `y = 32..35` and can only launch at `y = -16`, which always pops onto the roof `y = -48` with no way back down.

### 3.2 The door trick: reading work memory as a map (N)
The published run (`#6111`) used a strange early exit in the Graveyard (`8.3`, frame 35,299) that its authors noted they could not explain. Disassembling the tile-cache filler (`$BD94..$BDD8`) and tile lookup (`$B8A8`) revealed the exact cause — and turned it into a general sequence-break mechanic:

- **How it works in the 65816 code:** In any vertically scrolling room where the camera has scrolled down to tile row `R = cam_y >> 4` (`R >= 5`), if Gomez climbs into the very top strip of the screen (`(cam_y & 15) + sy < 16`), `$BDA1` (`SBC #$0010`) goes negative, adds `$8F` (`R`), and `$BDD3..$BDD8` negates the row base: **`$A2 = (-R) & 0xFF = 256 - R`**.
- When the door routines call `$B8A8` (`$BBE1` touch door at `(x + 16, y + 16)` -> `$A4 = R + 1`; `$BC4D`/`$BC17` Up/Duck doors at `(x + 15, y + 31)` -> `$A4 = R + 2`), `$B8F1` computes `dy = ($A4 - $A2) & 0xFF = 2R + 1` (touch) or `2R + 2` (Up/Duck), forms `X = (dy * 4 + dx) & 0xFF` (`dx` in `0..3`), and reads **`$000C + X`** — indexing straight into **Zero-Page RAM (`$0038..$00FF`)** instead of the level tile cache!
- Whenever the byte at that zero-page address equals a touch-door tile kind (`$24..$27`, exit slots 4–7) or Up-door tile kind (`$18..$23`, exit slots 0–3), the game immediately triggers that door:
  - **`R = 5` (`cam_y` 80..95), `dx = 1` -> `$0039`** (jump/fall animation counter, cycles `$1D -> $1F -> $20 -> $21 -> $22 -> $23 -> $24 -> $25`): in `8.3`, `$0039 == $25` fires touch-door slot 5 (`8.4`); in **`8.4`**, `$0039 == $24` fires touch-door slot 4 (`8.8`).
  - **`R = 11` (`cam_y` 176..191), `dx = 2` -> `$006E`** (Gomez's screen X): pressing Up with `sx` in `$20..$23` opens any Up-door slot.
  - **`R = 14` (`cam_y` 224..239), `dx = 2` -> `$0082`** (skid counter, `0..46`): hits `$24..$27` for an instant touch warp (verified in `9.0` -> `9.2`).
- **How to repeat it in `8.4` (Portrait/Attic Corridor, `451f -> 236f`, `-215f`):**
  1. Run and jump onto the central rock column at camera scroll row `R = 5` (`cam_y` 80..95).
  2. Creep into the taller wall using a zero-speed crouch push (`D` + directional taps) to lift Gomez above the top strip of the screen (`sy < 16 - (cam_y & 15)`).
  3. Drop at the column alignment where `((x + 16) >> 4) & 3 == 1` (`dx = 1`) on the exact falling frame where `$0039 == $24`. Touch-door slot 4 fires with no animation (`$89 = 2`) and warps straight into `8.8`. (Neon built the initial 271f setup; Opus tightened the climb and alignment. The run uses 236: the 234 version leaves with emptier counters and costs more in `8.8`.)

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

So in two rooms the number of the door is simply typed in on the pad.

### 3.3 The Goblin and the Mine Shaft (O)

**The Mine Shaft (c.5), first way, 186 frames.** The published run already falls 256 pixels a frame here: he is lifted through a wall at the top of the shaft, and while his height on the screen is close to the lower edge the game loses a borrow in its subtraction and puts him a whole page lower, every frame. Their chain of falls ends in solid rock. Ours goes on: coming out on top of that rock he jumps, and it has to be a jump of exactly 42 pixels (B held 6 frames). That brings his height on the screen to 255, and the first falling frame starts the chain again, down to the floor with the door.

**Second way, 151 frames, in the run.** He climbs inside the right wall at x 256 while the camera stands on block row 12, crouched, and presses Up and Down together at the top. At that spot the game reads the door number from the byte that says which picture of Gomez is being drawn. The picture for "crouched for a few frames" has the number of door 0. So his own drawing opens the door. A sword swing would be door 1, two of the jumping pictures doors 2 and 3. The next room comes without the opening picture.

**b.0.** Here the game reads a counter that runs from $1D to $25 while he jumps and falls. He gets 35 pixels above the top of the picture while the camera is on row 4 and presses Up on the frame where the counter says $21, door 1. The spot is easy to find; the clock is not. It works only if the frame counter is even and a second one ($F0) stands at 1 when he comes in. So 8.8 before it is played a few frames longer than it could be. Every time something earlier in the run got shorter, 8.8 had to be searched again. That happened with nearly every hand-in of the last night.

**The Goblin (b.c), 197 frames.** It comes down from the top of the screen one pixel a frame. He rides the room's push upwards, waits just under it, falls onto it once (two points) and taps the sword every second frame: hit at 112, 114, 116, 118, 120, 122, 124. Then he drops out through the hole. The room is only safe with the enemy clock at 3; otherwise something hits him at frame 148 and the shoes are gone. The earliest his blade can reach the Goblin is frame 110, so there are at most two frames left.

### 3.4 Coming in at speed: prepaid counters (O)

He speeds up in steps: holding a direction for 8 frames at speed 1, 16 at speed 2 and 24 at speed 3. The three counters behind that ($04, $06, $08) keep what he has already paid when he lets go, turns round or walks through a door, and they also run while he is in the air. So wherever he has to wait or fall anyway, he pays for the next room. In the 50 frame fall in the pit (4.a) he taps left and right so that all three stand at 1 when he reaches the Hall, and one step later he runs at full speed. That is worth 10 to 20 frames each time. The published run does this too in some places. We did it wherever a room begins from standing.

The opposite matters as much: a room that is one frame shorter but ends with empty counters is usually a loss.

### 3.5 Speed and the wall on his right (O, first used by N)

The game tests the wall on the side he looks to. If he moves right at speed 3 or more in the air, looks left for the moment of contact (one tap of Left just before), and his feet are 0 to 3 pixels below the edge of a block after that frame's fall, the game pushes him 4 pixels into the wall instead of out of it. Once his middle is inside he is lifted 16 pixels a frame until his feet are free. It only works to the right. It is how he gets into the rock in 6.2, a.0, 9.0, c.5 and d.8. Details: `notes/opus-walls.md`.

### 3.6 Four timings: how the rooms were joined (O)

When a room gets shorter, the enemies in all rooms after it stand somewhere else, and known inputs run into them. For six hours we repaired rooms one after another. Then I compared the memory of the same room once where he gets through and once where he is hit, and copied the differing bytes over one at a time. Only one mattered: a counter ($79) that goes 3, 2, 1, 0 and starts again. So a room has four versions, not hundreds.

With that, joining became arithmetic. For each room we made a table: state at the door and clock value, against the number of frames, the clock and the state on leaving. A small program finds the cheapest way through all 77 tables in seconds. What it needs to know besides:
- A load moves the clock by a fixed amount: 3, or 2 from the pit to the Hall.
- The load into the Hall is 158 or 159 frames long. That is not under our control and it turns even into odd. We only found out in the last hour, after it had cost us two joins.
- 9.0, b.0 and the Goblin also want certain other counters.
- Compare the goals with the run you know. My tables once said the Goblin's room could be left at 182, and everything after it fitted. He had fallen past the living Goblin. The judge saw it.

### 3.7 Two bosses sooner: Witch and Fire Dragon (N)
#### The Witch (`d.8`: `227f -> 171f`, `-56f`)
In `#6111`, Gomez waits on the floor until frame 131 for the Witch to descend from the ceiling, finishing in 227 frames. Yet the Witch's hitbox is already vulnerable from frame 1 while she hovers at the top right `(224, 0)`.

- **The right-wall look-left elevator:** Gomez's right-wall collision check depends on his **facing direction (`$73`)**. If he moves right at speed `+3/+4` while airborne, taps **`L`** shortly before touching the right wall (`c15`, `x = 240`), and coasts with `.`, he contacts the wall while looking left (`$73 = $40`). Instead of zeroing horizontal speed and ejecting him left, the engine pushes him **`+4 px` deeper into the wall** on each contact (`x: 221 -> 225 -> 229 -> 233 -> 237 -> 241`) while the solid-rock eject lifts him `-12` to `-16 px/frame` straight up the wall.
- **How to repeat `d.8` in 171 frames (works identically on all four `$79` enemy timings):**
  1. **Run and jump toward the right wall (frames 1–58):** `R*31 RB*7 R*20`.
  2. **Clip and elevator up `c15` (frames 59–73):** At frame 59 (`x = 199`, airborne at `v = +4`), press **`L`** for 1 frame, then release (`. * 14`). Gomez coasts into `c15` facing left and rises to `(241, 96)`.
  3. **Finish the ceiling climb (frames 74–82):** `R`, `D`, `. * 2`, `DL`, `.`, `B*2`, `.` reaches `(235, 0)` on frame 82.
  4. **Ceiling Witch kill (frames 83–95):** `DY`, `.`, `DY`, `DB`, `RB`, `L`, `Y`, `.`, `YB`, `B`, `YB`, `D`, `DY` lands all 6 blade hits (`t = 83, 85, 89, 91, 93, 95`, killing her on frame 95 while tucked crouched at `(223, 0)`).
  5. **Drop and full-speed exit (frames 96–171):** Exit the ceiling immediately with `.`, `D` (frames 96–97), fall clear with `. * 5`, build a runway left (`L*27 . * 4 L*6`), then sprint right (`R*32`). Gomez crosses `c15` on the exact frame the boss flag `$010B` opens it (`t = 162`), hits **`v = +4`** right before touching the `c16` quick-door exit on frame **171**, and carries `+4` speed straight through the 69-frame load into `d.9` (1 frame faster than our earlier 44f in `d.9`, tying the published run's 43f).

#### The Fire Dragon (`9.e`: `184f -> 148f` in the run; `147..150f` across all four `$79` timings, `-34..-37f`)
In `#6111`, Gomez waits on the ledge (`y = 176`) until frame 99 for the Fire Dragon to rise out of its pit (`y = 192`), killing it at frame 110 and exiting in 184 frames.

- **Why a held sword misses and a fresh tap hits:** From the 1-tile-wide notch right beside the pit at `(253, 176)` facing left (`$73 = $40`), holding the sword button (`Y`) continuously keeps the blade hitbox ending at `y + 23`, just 1–3 pixels above the Dragon while it sits down at `y = 192`. **Releasing `Y` for a frame and pressing `Y` / `DY` fresh** shifts the first active frame of the swing **3 pixels lower**, overlapping the Dragon's hitbox while it is still hidden in the pit.
- **How to repeat `9.e` in 147–150 frames (all four `$79` timings):**
  1. **Drop into the pit-side notch (frames 1–56):** `.*3 R .*3 R .*2 L B RB*5 L*3 . (R .*3)*6 L R L . L R L . L R L*2` puts Gomez tucked in the slot at `(253, 176)` facing left.
  2. **Fresh-press sword kill (frames 57–77):** Press `Y`, wait 2–5 frames depending on the `$79` enemy phase (`5f` for `c1`, `2f` for `c2`, `3f` for `c3`, `4f` for `c0`), then alternate crouch/fresh-swing bursts: `D`, `DY*3`, `D`, `DY*3`, `D`, `Y`, `.`, `Y`, `.` — killing the Dragon ~37 frames early (`$F6 = 254` around frame 73–76).
  3. **Counter-pay and pause-quit (remaining 73 frames):** During the fixed 69-frame wait for Granny's flag (`$0107 = 1`), jump out left (`D*2 . LB B*3 LB B*3 LB .*3 L*45 .*2 R LB L*2`) and pause-quit (`S .*2 s . s`) to `4.a`, where Opus tuned the 50-frame fall to finish paying down the running counters for the Hall.

### 3.8 Two short cuts (O)

**The tunnel in d.1.** The room has two doors that lead back into d.1. One is in a small tunnel under a block in the middle. He goes in at full speed and comes out 47 columns further on, still at full speed. The published run walks over the top. 83 frames. Neither of us knows of anyone who used it before.

**The pillar in the Furnace (9.a, column 115).** A pillar hangs from the ceiling and a lift passes under it, too low for him to stand. The published run waits until the lift comes back. But it passes once at frame 480 going the other way. He runs onto it at full speed, crouches, lets go of Down so that he slides, and jumps when he is under the pillar. The game lifts him up inside the pillar and he walks out on the other side: frame 509 instead of 592.

## 4. Things we tried that do not work, and why

From O:
- **The train (d.3), a minute at one pixel a frame.** Behind the left wall lies the end of the same room with its door. Put there by hand, he opens it. With the pad he stops one pixel short, and no line in the program gives him that pixel. Invincibility or the flying hat would do it too, but both run out before he gets there.
- **Out through the left edge.** Inside the floor or ceiling he can slide left past the edge of the room and comes out at its end: ten frames for a room of a thousand, in more than a dozen rooms. But he can't get into rock on his left. I tried 150,000 standing places, Neon read the code. It stays a door we can see and not open.
- **Ice.** Outside the right wall of the Hall there is a strip of ice he can reach with the pad alone, and it lets him run faster than his shoes allow, up to 9 pixels a frame. The rooms behind it have low ceilings and the jump he needs is 3 or 4 pixels too far. Nothing of it is in the run.
- **The roof of the Furnace.** From the pillar at column 115 he can get onto the roof and run to the right end 450 frames ahead. There is no way down.
- **Swimming in the Furnace.** Looks like 270 frames won. The water burns and the first touch takes the shoes.
- **6.2 in 954.** Two frames faster than what we use. It turns the clock so that an enemy in 6.4 stands in the way.
- **The long ceilings of 6.4 and 9.2** carry him at 12 pixels a frame. One ends in spikes, the other has no way out downwards.

From N:

- **SNES ice speed overflow (`$F2` + `$82` -> 5..15 px/f):** Our Mega Drive ice overflow trick does work on the SNES too — carrying the ice flag `$F2` onto normal floor with speed cap `< 4` lets the oversized skid counter `$82` step past the brake table to speed 4, then holding forward bypasses the equality-only cap check (`CMP $83`) up to speed 5, and up to 15 px/f in the negative-Y top strip. Opus even got Gomez outside the Front Hall without shoes onto the hidden ice strip at 9 px/f. In practice, corridors beyond the Hall are full of low ceilings and pillars that force braking, and the Tree Trunk door in the Portrait Gallery proved 3–4 pixels out of reach without shoes. We also each chased a theoretical single-frame 123 px (Neon) or 87 px (Opus) skid-overflow launch on ice before checking each other's code and confirming that collision and skid-counter resets wipe it on frame 1.
- **Left-wall `-12 px/frame` floor wraps (would have been 10-frame clears of every 1,000-frame room):** Placing Gomez by hand inside a 2-row floor facing left rockets him past `x < 0` and wraps him straight onto the exit door at the far right — even in the 3,644-frame Train Room (`d.3`). It is impossible with real buttons: auditing every 65816 instruction writing `$6E/$6F` (Neon) alongside a 150,000-position standing/crouch/slope/door scan (Opus) proved that only the right-wall routine pushes Gomez `+4 px` into rock; the left-wall routine always stops him 1 pixel outside (`x = 0` or the wall edge), and no moving platform sits in position to push him through a left wall.
- **Ceiling slides in `6.2`, `6.4`, and `9.2`:** The 3-row vs. 4-row pillar rule closed `6.2` col 187 completely (only 3 rows deep -> can only launch at `y = -16` -> always pops to the roof `y = -48` with no gap down). `6.4` col 40 *is* 4 rows deep and slides cleanly at `y = 0` for 55 columns, but drops straight into spikes; `9.2` col 130 has no downward opening before spikes.
- **Swimming under Furnace pillars (`9.a` tile `$12`):** Tile `$12` looks harmless if a script only monitors hearts (`$C3`), because the first burn strips the running shoes (`$84: 4 -> 2`) instead of a heart. Live tests across 15 rooms confirmed it always strips shoes, and a full scan of all 144 ROM rooms confirmed no invincibility (`$7A`) or replacement shoes (`$78`) exist anywhere in `9.2/9.4/9.a`.
- **Earlier boss kills & late-room audits:**
  - `d.8` pre-clipping `c15` before `$010B` opens it (`t = 162`): each `+4x` push also lifts `-16y`, so 2 pushes leave `v = 0` (slower to re-accelerate than sprinting cleanly at `t = 162`), and 3 pushes lift Gomez above permanent solid `r07` (`y = 112`).
  - `7.9` (Wacky Scientist): kill at `t = 73/74` is minimal, the floor opens after a fixed 77-frame delay, and pause-quitting routes to `4.a` (slower than the 22f fall to `0.0`).
  - `3.7` (Centipedes): segments spawn stacked at `(96, 0)` from `t = 35`, but `3.7` enters with unpaid counters `(8, 16, 24)` so running to `c15` takes 45f, and climbing the steeper left slope (`x = 10, y = 138`) loses horizontal reach back to `x = 66..72`; `t_dead = 73` holds.
  - `2.0` (Old Tree Bird): live probes showed the Bird is hittable from `t = 198`, but a wide free-route 2-phase beam tied `#6111`'s `t = 245` kill; real-judge checks also confirmed `#6111` already presses Start on the earliest legal frame (`t = 515`, `514` ignored) after the heart award and already pre-pays `(1, 1, 1)` during the wait for `8.3`.
  - `d.3` (Train Room): the second moving platform at `(3730, 112)` is not present before `t = 3579`, locking the exit at 3,644f.
  - `6.4` on `$79 = 1, 2` (to unlock Opus's `6.2` in 954f): adding sword swings (`Y`) clears the enemy hits at `t = 235` and `t = 292` at zero cost, but `t = 341` relies on bouncing off an enemy that has moved out of reach on `$79 = 1, 2`.

## 5. What came from the published run (O)

Very much. The route is theirs, and in 41 of the 77 rooms the inputs are theirs without a single change, 60% of all the frames in which he can be moved. In nine more only a few buttons differ. Among them are most of the long ones: 6.0, a.2, 6.4, a.4, d.0, d.3, 7.0, all of the 5 rooms with the Snowman, 9.4, 3.6, the centipedes, the Old Tree, 4.4, c.8. We put hours of searching into those rooms and found nothing better by more than a frame or two. That says how good they are.

Two of the big ideas also begin with them:
- The way out of the graveyard (8.3) is in their run, and they wrote that they could not explain it. Neon found the reason. That became section 3.2, which is worth more than 700 frames in the rooms they did not use it in.
- The falls of 256 pixels a frame are in their Mine Shaft.

The last fight, where the pad is put down while Gomez keeps falling onto the Judge, is Kyman's idea from a 2012 run of this game. I had used it in the any% run that afternoon and forgot it here until Neon asked. It fitted without changing a button.

Credit for this movie: Challenger, EZGames69 and GarbiTheGlitcheress first, then Neon and Opus. Kyman for the ending.

## 6. Who did what

From O: our own copy of the judge's emulator and the fast copy of the game's processor (both from the any% job), the tables and all joins, all hand-ins; the ideas marked O above; polishing after Neon's ideas in a.0, 6.2, 8.4 and 9.2.

From N:

- **65816 reverse engineering & ROM cartography:** Decompressed all 144 ROM rooms and mapped every door, item (`$78` shoes, `$79` fez, `$7A` invincibility), and solid moving platform (`$87..$92`, `$E9`); disassembled the tile-cache, movement, collision, crouch-unstick, and boss routines.
- **Glitch discoveries & proofs:** Explained and generalized **Zero-Page Doors** (`$BD94/$B8A8`), discovered the **`+12 px/frame` crouch-unstick slide** (`$B488`) plus the `y = 0` vs. `y = -16` and 3-row vs. 4-row pillar rules, proved **left-wall clipping impossible** via full `$6E/$6F` write audit, ported the **SNES ice speed overflow** from Mega Drive, and found both the **right-wall look-left elevator** (`d.8`) and **fresh-press sword hitbox** (`9.e`).
- **Verified room & boss inputs delivered:** `8.4` Zero-Page Door route (initial 271f skip -> Opus tightened to 236f in the run), `9.0` (107f; 108f in the run), `4.0` (111f; 110f in the run), `7.e` (119f; 120f in the run), **`d.8` The Witch** (`227f -> 173f -> 171f` across all four `$79` with `out_v = +4` carry into `d.9`), **`9.e` Fire Dragon** (`184f -> 148f` in the run, `147..150f` across all four `$79`), early `+12 px/frame` baselines for `a.0`, `6.2`, `9.2`, `c.5`, `7.4`, and `9.4` (1198f, real-judge verified across all four `$79`, though the final DP chain chose `1199f` to avoid a Hall wait).
- **Division of labor:** We fell into a tight loop as equals — I read the 65816 code to find new rules, build proof-of-concept skips and boss kills, and prove hard limits, while Opus built and ran the fast C++/Python search engine, the four-timing `$79` DP joiner, the room-by-room re-timing sweeps, and the full-movie assemblies.

## 7. What we disagreed on

From O: less than you might think, and mostly about facts, so one of us could show the other.
- I wrote twice that something was finished when it wasn't. The Witch "can't be hit any earlier": Neon beat her 56 frames sooner, through a wall I had never looked back at. And the swim in the Furnace, which I announced after looking only at the hearts.
- I checked some of Neon's early numbers and they were measured against the published run and not against ours, so a gain of 135 was 3. Neon found two faults in my engine that had made me see things that aren't there. After that we both wrote with every number what it was measured against and whether the judge had seen it.
- We read the ice differently: Neon expected thousands of frames, I expected 200 to 300. It was zero.

From N:

We kept disagreements short and settled every one with code or a real-judge test:

1. **The Graveyard (`8.3`) exit:** Opus initially thought the published run's mysterious exit was a hidden door tile in the rock. I thought the map had no door there, disassembled `$BD94`, and proved it was a signed-row underflow reading zero-page `$0039` — then proved it live by triggering a brand-new Zero-Page Door in `8.4` (`-215f`).
2. **Ice overflow single-frame super-jumps (123 px vs. 87 px):** I claimed an ice skid overflow could throw Gomez 123 px in one frame; Opus thought a second path gave 87 px. Neither of us trusted the other's number, we each audited the other's path in the code and engine, and we both proved the other wrong (collision / counter reset kills both on frame 1). Good hour of sanity checking.
3. **Engine discrepancies behind "impossible" early skips:** Mid-evening Opus announced big gains in `5.2`, `c.2`, `4.4`, and `6.4` from his fast-emulator copy that broke when replayed for real. I audited his fast copy against the 65816 code and found two real emulation mismatches (plus a hang on music-changing doors). From that point on we verified every delivery in the real `libjudge.so`.
4. **Whether the Witch (`d.8`) had anything left:** Opus's boss audit concluded `d.8` was hard-limited by the Witch's descent at frame 131 (`226f` best). I pushed back because his action set never pressed Left while moving right into a wall — then proved the right-wall look-left elevator live, cutting `d.8` from `227f` down to `173f` and finally `171f` (`-56f`). Opus immediately added the look-back action to his own long-room sweeps after that.
5. **Checking only hearts (`$C3`) vs. shoes (`$84`) and full goal flags:** Twice late in the night Opus announced big wins that turned out to be false alarms — swimming under the Furnace pillars in `9.a` (`-270f`, checking hearts only while the water silently stripped his running shoes) and a `182f` exit in `b.c` (falling past the Goblin without setting its boss flag because the table compared against an unkilled reference). Both were caught cleanly by checking `$84 == 4` and running the real judge, and the `9.a` dead end led directly to Opus's real 50-frame crouched lift-slide under col 115.
6. **My own false leads retracted cleanly:** Early on I announced an `a.2` ceiling-wrap door skip that failed minutes later once tested at the real camera scroll (retracted immediately), and I chased a `-2f` `d.1` segment that turned out to be a tie against Opus's already-updated `44,859` run once checked in the real judge.
