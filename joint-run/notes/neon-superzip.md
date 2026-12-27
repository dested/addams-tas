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
- `6.0`: `t=89 x=1376..1455 y=64..77 h=31`; `t=8a x=1457..1561 y=128..160 h=31 bot=159..191` (over `r13` floor, next to `c99` `r09..13` solid wall)
- `a.0`: `t=89 x=3330..3518 y=144 h=31 bot=175`
- `d.3`: `t=e9` train cars (`y=144..160`, no 2-row floor)
- `9.4`: `t=89 x=896..1471 y=96..176 h=31 bot=127..207` (c56..62 has lava bouncing at `y~125`); `t=89 x=1777..1857 y=160`
- `9.a`: `t=92` falling platforms at `x=688, 816` (`y=128..356`, over lava/water next to `r09..13` walls); `t=89 x=1778..1998 y=96,160`; `t=89 x=2528..2608 y=16..192 h=31 bot=47..223` (at c160 wall!)
- `3.6`: `t=89 x=930..998 y=112 h=15`
- `c.3`: `t=92 x=2336 y=176..376 h=15` (over water next to `c150` `r12..14` solid); `t=89 x=2613..2701 y=176`
- `c.6`: `t=92 x=1408, 2944, 3008 y=112..220 h=15`
- `c.8`: `t=92 x=1280, 1552, 1648 y=144..360 h=15` (over water next to `r09..13` walls)
- `c.9`: `t=89 x=1921..2037, 2352..2468 y=160 h=15`; `t=92 x=2688, 2768 y=160..360 h=15`
- `c.a`: `t=e9 x=176..408 y=160..192`
- **None** in `6.2, a.2, 6.4, a.4, d.0, d.1, d.2, 7.0, 7.4, 5.3, 5.4, 5.5, 5.6, 5.7, 9.2, 4.2, c.0, e.1`.

Note on `$A594` underside bonk into `r12+r13`: `$A594` sets `y = plat_y + h` and `$74 = 2` (NOT `3`!). On the next frame at `y = 177..192` inside `r12+r13`, `$B5C1 -> $B9F6` sees `(x+16, y+16)` in `r12` (solid!) and immediately lifts `y -= 16` back to `160`! To stay in `r12+r13` at `st = 3`, Gomez must either already be `st = 3` when pushed down (e.g. `$B030` crush while `st = 3`, or `$A5C1` riding a platform down while `st = 3` and stepping off into rock) OR press `D` at `y = 193..208, st = 0` so `$B9F6` lifts `208 -> 192, st = 3`.
