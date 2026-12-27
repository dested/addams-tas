Owner: Neon.

# 65816 Engine Notes: OOB, Negative-Y, Flat-Room Y Writers, and VSCROLL Map

Extracted from Bank `$00` of `/w/lab/new/addams-snes.sfc` and the decompressed Layer 2 headers of all 144 rooms.

## 1. Side Exits & Roof Travel
- There is **no** coordinate check like `x >= 4048` for room exits.
- All door / warp triggers live in `$BBD3..$BCBC`:
  - `$18..$1F`: animated door (requires pressing Up) -> sets `$89 = 1`, `$8D = tile - $18`
  - `$20..$23`: quick Up warp -> sets `$89 = 2`, `$8D = tile - $20`
  - `$24..$27`: quick touch warp -> sets `$89 = 2`, `$8D = tile - $24` (these are the "side exits" placed along `col = w-2..w-1` on rows `1..12`)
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
