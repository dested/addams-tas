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
* **A jump also lowers `low`, 1 px per px**, because high in the "wrong" page the camera does not follow upwards. A jump of 42 px (B held 6 frames; possible heights are 8, 14, 21, 28, 35, 42, 48, 49) brings it to 255, and the first falling frame starts the chain again: rows 70, 86, 102, 118, through the lower shaft and past the spikes, onto the floor of the exit door (row 119).
* Found by: writing out the landing code ($B5DF) and the camera's subtraction, then an explorer that only keeps states whose chain is alive, then enumerating hops. Checked in the judge: door at 5,679, theirs 5,794.
* The price: he arrives without their pre-paid acceleration (about 17 frames in the next cave). The acceleration counters ($04,$06,$08 for speeds 1, 2, 3) keep what is already paid even when he turns round.
* The rooms after it could not be copied (enemies run on another clock): re-searched with a beam, 40 s a room: c.6 776, c.8 784, c.9 784, c.a 756, e.1 518 frames.

## Dead end: a zip in Chain of Coins (4.4), 382 frames of plain falling (12:40)
Behind the spikes is solid rock for 90 rows, ideal for a chain (would save ~250 frames). But the spike test point is (x+16, y+28) and runs one frame late, so he gets to x+21+speed = 236 at best before the hit; the rock begins at 240: **4 px short**.
A hit ($CF0A) always sets the speed cap to 2 (shoes lost), so taking the hit is no use: the next shoes are at column 113 of the Caves. Invincibility ($C5, item tile $7A) lasts 720 frames and the nearest one is in the first room, 2,300 frames earlier.
- 13:20 dscan: flat caves have working junk doors 4-9 rows BELOW the floor (RAM $4000+ junk, rows 17-23). c.0: quick door to c.2 at x 222-224, y 304-324, 150 px from the start. Open question: how to get below the floor (camera fixed, f=0, so no +256).

## 14:05 A fault in my fast engine, found and removed
The fast engine imitated the sound chip wrongly (after the first sound it kept answering with the command instead of $55). Harmless, except that the queue routine ($9482) leaves its carry flag behind, and `ADC $70` at $BD9E, 1 frame later, adds that carry: the table of tiles around him could begin one row too high. Seen in the Mine Shaft at frame 5,437. Fixed; now every room of the run 10,232 is byte-for-byte equal to the judge ($0000-$13FF). Loads always came from the judge, so no result was wrong, but some good inputs were missed.

## The route: shoes twice, but in other places (13:10, 10,232)
* Theirs: Living room -> Conservatory (both pairs) -> back through the Living room. The walk there and back is 414 frames between the two visits to the Hall.
* Mine: only the pair in the Living room (0.8), straight back to the Hall, so 3 px a frame from there. The second pair is in the side cave 4.8, whose door (touch door, `$26`) hangs over the chain at column 30 of the Hall of Chains (4.2), right on the way; 4.8 has a second exit that drops him near the end of 4.2.
* Cost and gain: 0.8 + 4.8 cost about 300 frames with loads, the walk they save is about 370; every room between is run at 3 instead of 4 px a frame. In all 73 frames ahead at Steps Down (4.3).
* Found by: listing every item tile `$79`-like (shoes) in all 90 room maps, then adding up walking distances and loads for each combination.
* With one pair of shoes both known zips still work: the gate in the Music Room (6.6) needs him to land at x = 301, y = 128, facing left; then crouch, and he creeps through at 1 px a frame.

## Doors without animation (13:00)
Tiles `$18-$1F` are doors with the walking-in animation (111-117 frames until control), `$20-$23` the same doors without it (Up, 82 frames), `$24-$27` open by touch (54-60). The unused ones are not in the levels, but the memory behind a level map (`$7E4000` on, old graphics) contains some by chance, and the program looks there as soon as he is outside the map. `harness/dscan.py` puts him on every spot and lists which junk doors work and where they lead.
* Down Deeper (c.2), 20 columns wide: beyond the right wall the map simply continues with the next row, so column 20+c is column c one row lower. Junk door `$20` at column 1, row 210 = x 338-350, y 3,360 outside. It leads to the Catacombs and saves the 33 frames of door animation.
* Under the floor of every long cave there are such doors too, some only 150 px from the entrance (c.0, c.3: x 222, y 304-324). That would save about 600 frames a cave. **Not reachable**: see next.

## Dead end: under the floor of the long caves (13:45)
What would be needed: y from 176 to about 224 or more. All ways I found in the program that change his height:
* falling: at most 4 px a frame, and the floor test covers 4 px of every 16, so no floor can be missed;
* lifts out of rock (`$BA49`, `$B5DF`): only upwards;
* the 256-px jump needs the camera between two rows; these rooms are exactly 14 rows high, the camera cannot scroll ($97 = $99), f is always 0. (c.3 is 15 rows high, but its limits are 1..1; c.a scrolls, but nowhere is there rock high enough.)
* a slope can put him 4 px up or down in one byte: would work within 4 px of the top of the screen, but the highest slope is 32 px too low;
* a platform that presses him against a ceiling moves him 16 px down ($B030) and hurts him: no such place here;
* the horizontal scroll ($C719..$C75A) moves either him or the camera, never subtracts, so there is no 256-px jump sideways.
* Doors choose where he arrives in the next room by their number (table $1419/$1421). Entering c.7 (a second copy of the Volcanoes) by door 1 would put him next to its exit, but the only way in is under the floor of c.6.

## Crouching in rock with Down+B: a jump inside rock (13:00)
While crouched in rock, Down+B starts a jump ($BCED). A lift that happens while he is **in the air** (state 2) rounds his height in one byte, a lift on the ground does not. So a jump inside the rock near the top of the screen makes the 256-px jump wherever he is in the wall. The jump itself pulls the camera up 2 px, so the clip has to be made with the camera at 3 or 4 px past a row (19 or 20 in Down Deeper), not 1 or 2.
* Crouch slide: 12 px a frame when he faces right and the tile below-left of the point (x+10, y+15) is rock too (facing left: below-right), otherwise 1 px. Holding Down lifts him 16 px a frame.

## Enemies as a floor (14:10)
In the narrow shaft of the Mine Shaft he needs a 42-px hop in mid-air to restart the chain. He gets it by landing on the enemy in the shaft with B held (jump from its back). The search found this by itself.

---

# The finished any% run (10,164 / 11,571, saved 17:41), trick by trick, so that a person can repeat it

"Theirs" is #3875M by Challenger and EZGames69. Their route from door to door, the idea of the wall clip, the gate in the Music Room, the jump out of the map in 4.0, Down Deeper and the Mine Shaft, the fight with the Judge: all of that is theirs. What is mine is said in each line.
x, y are his position in the room in pixels (screen + camera), "f" is the camera's height modulo 16. Frame numbers are of `runs/10164.bk2`.

1. **Hall (0.0), Living room (0.8), frames 596-1,191.** Take only the shoes in the Living room and go straight back. (Mine. Theirs goes on to the Conservatory for a second pair, 223 frames more.)
2. **Music Room (6.6), 1,191-1,496.** The gate, with ONE pair of shoes: jump at it with 3 px a frame, tap Left in the air so that he looks left while he still drifts right, and fall against it so that he lands at x = 301, y = 128. Press Down for one frame, let go. He is crouched in the wall, can't stand up and creeps right by 1 px a frame by himself. At x = 316 press Down+B for one frame to jump out. (Their gate trick; that one pair is enough is mine.)
3. **Chain Room (4.0), 1,496-1,856.** Their exit through the wall to the outside of the map, done with 3 px a frame. New is the approach (the wall jump comes 18 frames earlier than in my 10,232).
4. **Hall of Chains (4.2) and the side cave (4.8), 2,078-2,488.** Climb the chain at column 30: a door that opens by touch hangs over it. 4.8 has the second pair of shoes; its other exit drops him near the end of 4.2. From here 4 px a frame. (Mine.)
5. **Down Deeper (c.2), 4,202-4,346, 144 frames (theirs 137, but they pay 33 more for the door animation).** Clip into the right wall at x = 272 so that the camera is 3 px past a row (`c67,19`). Down, let go, facing right: he slides through the wall 12 px a frame. When he stands on top outside, walk right off the edge: every frame that the camera follows, he falls 256 px. Drop from row 33 to row 210 this way, then go left to x = 346 and press Up. The door there is no door of the level: it's leftover memory that happens to hold tile `$20`, "door without animation". (The way out of the map is theirs; the slide, the outside and the door are mine.)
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
