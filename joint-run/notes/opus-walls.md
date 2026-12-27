Owner: Opus. Walls that lift him, and walls he can slide through (what works with real buttons, what does not)

**1. The lift in a wall on his right** (Neon first used it in a run: d.8, 173 frames)
- What he does: falls past the wall at speed 3 or more, pressing Left for a moment just before he touches it, so that he looks LEFT while he still moves right.
- What the game does: the wall test uses the side he looks to. Looking left, his right side goes 4 px into the wall at each contact. Once inside, the "he stands in rock" rule moves him up 16 px every frame until his feet are free.
- When it works: x = wall minus 24 or 23, his feet in the first 4 px of a tile row AFTER this frame's fall step (y + fall speed, not y; I had that wrong for hours and missed spots), the tile at his feet and the one above both solid.
- What it costs: speed drops to 1 or 0, and starting again takes up to 24+16+8 frames unless the start-up counters were already paid ($04, $06, $08, see opus-four-timings.md).
- Placement scan of every right wall in the long rooms: near the floor it works at a.2 c226, 9.a c250, a.0 c250, c.3 c92, c.8 c85 and c109, d.1 c90, a.4 c63. Most other walls only lift him onto the roof of the room, and there is no way down from there.

**2. Sliding right through rock** (Neon): crouched, Down let go, solid tile at his middle and solid tile behind his feet: 12 px a frame to the side he looks to, no wall test. Used in many rooms of the run.

**3. Sliding LEFT out of a room: does not work with real buttons.**
- Placed by hand it is wonderful: inside the floor at x < 0 the game reads the wrong door and he comes out in the NEXT room. True for 6.2, a.0, a.2, d.0, d.1, 5.3, 5.4, 5.5, 5.6, 8.4, 9.2, 9.4, 9.a and more.
- He cannot get into a wall on his left. The 4 px push only exists for a move to the right; to the left the wall test always stops him 1 px before it. Tried: 150,000 standing places, the doors he touches in every state, moving platforms, the ceilings. Neon went through the game code separately and says the same.

**4. Ceilings:** 9.2 (columns 130-254) and 6.4 (14-95) carry him at 12 px a frame when he is placed there. 9.2 has no way out downwards; the one in 6.4 ends in a row of spikes. Neither is used.

**5. Carried up through a hanging pillar on a lift** (9.a column 115, 27 December; used in the run since 44,859)
- The pillar hangs from the ceiling and the lift passes below it, too low to stand under it. He runs onto the lift at full speed, crouches and lets go of Down so that he slides under the pillar on the lift, then jumps while he is under it. The "he stands in rock" rule carries him up inside the pillar, 16 px a frame, and at the top he walks out to the right.
- In our run: on the lift at frame 480, through at 509. The usual way waits for the lift to come back: 592.
- On the roof he could run on to the right end of the Furnace 450 frames ahead, but there is no door and no hole up there (every column checked). He has to come down again right after the pillar.

**6. The water in the Furnace burns.** First touch: the running shoes are gone, hearts unchanged. Later touches: a heart each. Swimming under the pillars looks like a 270 frame gain and is a loss. When testing, look at $84 (4 = shoes on) as well as the hearts.
