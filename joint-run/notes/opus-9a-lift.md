Owner: Opus. 9.a, columns 158-170: why the lift can't be skipped (run 45,103, row 41)

- Block c160-162 (top y=32), hanging pillar c165-166 rows 1-4 (underside y=80), water rows 11-12 c158-168 that burns: the first touch takes his shoes, later ones a heart (I first called it spikes; tested 27 Dec, 05:30), far floor from c169 (y=128). Row 0 is solid everywhere, no way over the pillar.
- Lift (type 89) is created at frame 733 (camera), always at x 2575 going left; loop 2528 -> up -> 2608 -> down, 1 px/frame.
- Drop into the shaft: landing on the block's side at x 2599-2601, y 64/80/96/112 works (falling, facing right, speed < 0, (y+32)&15 < 4). It zeroes speed and fall speed. Next frame the foot sensor (x+9) is outside, so he falls again: no jump there.
- Upper limit (counters set to 1/1/1 in the engine, Right at once, landing y=80): x 2679 at y=129. Needed: 4 px more. y=64/96: 5-17 px less.
- Leaving the lift: standing height in the air needs y >= 78 at x 2638. We have exactly 78. Crouch only helps while he is on the lift.
