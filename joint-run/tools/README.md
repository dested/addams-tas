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

## Building the joint run
`runs/theirs.run` is #6111 as text, one block for each room (who made it, buttons while loading, buttons from the first frame he can act). `build.py play x.run` plays it, checks the 8 flags and prints both clocks;
`build.py cmp a.run b.run` compares room by room. Rooms can be exchanged without touching the rest: loads are waited for. States at the room changes are kept, so only what changed is played again.
First run: `mkdir -p /tmp/s/cache`. Write your name in the `who` field of a room you change; that's how we keep track of the credits.
