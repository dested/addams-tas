# opus: the enemies of a room have only four timings ($79), and how to join rooms with it

What decides how a known input plays in a room, tested by copying the differing bytes of two entries one at a time (3.6 and 6.4):
- `$79` and 3 (counts 3,2,1,0 once per game frame; not during loads, pauses or lag frames). Every enemy that works "every 4th frame" hangs on it. `$d0`, `$12`, `$49`, the music bytes: no effect.
- his own carried state: `$7f/$80` speed (both must be set), `$82` coasting, `$f2` ice, `$81` fall speed, `$75` jump index, `$04/$06/$08` the three speed-up counters. Nothing else.

Across a door `$79` always moves by the same amount: +3 (mod 4) for every normal load, +2 from the pause screen (4.a) to the Hall. Load lengths are constant per door.

So: next `$79` = `$79` on leaving + 3. A table per room (entry state, `$79`) -> (frames, `$79` on leaving, exit state) is enough to find the cheapest chain through all 77 rooms exactly, in a second. A room that gets shorter no longer breaks the ones after it.

- A run waits free of trouble only at walk-in doors (one frame costs one frame). Through a touch door at full speed 1-3 frames of delay cost his speed, so there the room needs an input for the other value.
- A pause cannot be used to shift it: `$79` stands still, the pause costs at least 4 frames.

Rooms whose known input works at all four values: 0.x, 6.0, a.0, a.2, d.1, d.3, d.8, d.9, 7.0, 7.7, 7.e, 7.4, 5.0, 5.1, 5.4, 9.0, 9.2, 9.3, 9.4, 9.a, 9.e, 3.5, 8.3, 8.4, 8.8, b.0, b.d, 6.6, 4.0, 4.1, 4.2, 4.3, 4.4, all of c, e.0, e.1.
Only at one value so far: 6.2, 6.4, a.4, d.2, 7.9, 5.2, 5.3, 5.5, 5.6, 5.7, 3.6, b.c.

Added 27 December:
- **Start-up counters.** $04, $06, $08 count down (8, 16, 24 frames) while he holds a direction at speed 1, 2, 3, and jump back to full when the next speed is reached or he turns. They also count in the air and while he waits in front of a door. A room entered from standing with 1/1/1 instead of 8/16/24 is up to 45 frames of holding shorter; in practice 10-20 frames.
- The 50 frame fall in the pit (4.a) is long enough to earn 24 of them: arriving with (2,16,8) he can be in the Hall with (1,1,8). Entry (8,13,1) with speed -2: (1,1,1).
- **A trap in tables like these:** compare the goal flags with the run you know, not with the first try from that entry. My table for the Goblin's room (b.c) had a 182 frame way out from a faster entry; he simply fell past the living Goblin. The judge showed it (7 of 8 flags). The true number is 197, with the Goblin beaten at 124.
- 6.4 works at two of the four values (3: 1,049, 0: 1,050); at the others an enemy stands in the way at frame 234 or 368. That is why 6.2 in 954 (2 frames faster than used) does not help yet.
- **The load into the Hall (0.0) from the pit (4.a) is 158 or 159 frames.** It depends on when he leaves the pit, not on any button. $79 moves by the same amount either way, so the usual link between $79 and odd/even breaks there. Seen on leaving at 30,382-30,384 (158) and 30,385-30,386 (159); the pattern was not the same at the next Hall, so play it and look.
- **Rooms that want more than $79:** 9.0 an even $D0, b.0 an even $D0 and $F0 = 1, the Goblin (b.c) $79 = 3 and the right $F0. After every change before them the end of 8.8 has to be searched again.
- **3.7 -> 4.a loads 134 frames in our run and 129 in the published one**, with the same buttons. Not the moment of leaving (0 to 10 frames later: the same), not the money, not $F0 beyond 2 frames, not $49 or $D0. Unsolved; 5 frames.
