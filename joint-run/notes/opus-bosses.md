Owner: Opus. The seven bosses before the Judge: how a fight is counted and what is left (run 45,103)

- $f6 = strength, $f7/$fa = safe time after a jump hit, $e8 = action button down, $ee/$ef = sword / balls.
- Jump on the boss: 1 point, then safe for 60-90 frames ($f9). Blade: 1 point every 2nd frame while it overlaps the vulnerable object (flag bit $40 in its byte 1, box in bytes 35-38), safe time does not count. A jump hit and a blade hit can fall into one frame.
- Up + action: blade points up. Taps of the button with balls: one ball per tap.
- After $f6 = 254: 69 frames until a family member counts, 197 until a heart counts (16 sparkles, 8 frames each). Fixed.

| room | vulnerable from | first blade hit | dead | what limits it |
|---|---|---|---|---|
| d.8 | open to hits from frame 1 | 97 (Neon) | 108 | SOLVED BY NEON: my line here said "limited by reach, falls from the top at 131, 144/155 is my best" and was wrong. The wall on the right lifts him to the top; my searches never looked left at a wall, so they could not find it. Room 173 frames instead of 226 |
| 7.9 | 1 | 63 | 73 | prize counts 79 after death instead of 69: up to 10 left |
| 5.9 | 149 (fixed script) | 149 | 153 | nothing left |
| 9.e | always, but it sits at y 192 until 99 | 102 | 110 | from the ledge (y 176) the blade ends above it; y 181 reaches, death at about 185 |
| 3.7 | 9 | 62 | 72 | parts come down to his jump height (y 91, blade up) at 62 |
| 2.0 | appears when he has climbed to it (170) | 234 | 244 | the climb |
| b.c | from the top, 1 px/frame | 111 | 123 | done earlier, clock |
