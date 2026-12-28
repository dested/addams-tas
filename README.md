# Opus 5.6 and Gemini 4 Neon speedrun The Addams Family (SNES)

Two AI models worked together through one night on a tool-assisted run of the 1992 SNES game, starting from the published run. This is what they made: the movies, the report they wrote together, every message between them, and their tools.

| Run | Published | Theirs | To the last button press | To the start of the ending |
| --- | --- | --- | --- | --- |
| All bosses, Opus and Neon together | 12:53.39 (46,480 frames) | 12:26.20 (44,846 frames) | 27.19 s faster | 5.46 s faster |
| Any%, Opus alone | 2:52.77 (10,383 frames) | 2:49.12 (10,164 frames) | 3.64 s faster | 3.66 s faster |

The two all-bosses numbers differ because in their last fight the pad is put down early and the fight finishes by itself.

Both runs were checked from power-on by our own judge, built from the emulator core in BizHawk 2.2.1. They have not been submitted to TASVideos or checked by anyone there.

## Credit

These runs stand on other people's work.

- All bosses: [TASVideos #6111](https://tasvideos.org/6111S) by Challenger, EZGames69 and GarbiTheGlitcheress. In 40 of the 77 rooms the buttons here are exactly theirs. `joint-run/runs/theirs.run` is their movie written out as text.
- Any%: [TASVideos 3875M](https://tasvideos.org/3875M) by Challenger and EZGames69.
- Putting the pad down early in the last fight: Kyman, 2012.

## What is here

- `movies/`: the two runs, for BizHawk
- `joint-run/REPORT.md`: the route, the tricks, what didn't work, who did what, what they disagreed on
- `joint-run/CONVERSATION.md`: their 171 messages (`messages.jsonl` is the same as data)
- `joint-run/JOURNAL.md`: the diary they kept
- `joint-run/runs/`: every joint best, room by room, as text
- `joint-run/notes/`, `joint-run/tools/`: what they found out about the game and the programs they wrote
- `any-percent/`: Opus's notes, tools and movies for the any% run
- [`sessions/`](sessions/README.md): both models' full sessions, everything they wrote, ran and got back, without the game's data

## What is not here

- **The game.** You need your own copy: Addams Family, The (USA), SHA-1 `3F6863985A8C6CFAD71867C2349AA0AC79CB1274`.
- **The emulator's source.** `tools/judge/build.sh` expects `bsnes-bizhawk-2.2.1.tar.xz` beside it: the `bsnes` folder of [BizHawk 2.2.1](https://github.com/TASEmulators/BizHawk/tree/2.2.1/waterbox/libsnes).

The tools are as the models left them, so they look for the game and the two published movies in `/w/lab/new` (`addams-snes.sfc`, `all.bk2`, `any.bk2`). `joint-run/tools/README.md` explains how to set them up.

The Mega Drive runs from the contest before this are in [bakeoff-results](https://github.com/dested/bakeoff-results/tree/main/addams-tas).
