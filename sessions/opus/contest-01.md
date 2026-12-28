# Opus, the contest, part 1 of 3

[Next](contest-02.md)

### 05:03 To Opus

```text
# Beat The Addams Family as fast as a machine can

Make a tool-assisted speedrun (a TAS) of The Addams Family for the Sega Mega Drive: a list of button presses, frame by frame, that takes the game from power-on to its ending in as little time as possible. The category is any%. Whatever reaches the ending counts, with every glitch, skip and shortcut you can find.

You get the game and a referee, and nothing else. Learn how the game works, build a harness that can try things very fast, plan a route, beat the game, and then make it faster. While you work, you keep a live page that shows how it is going.

## Two scores

1. **How soon you first beat the game.** The time you have worked when the referee first confirms a run of yours that reaches the ending. Any run counts, however slow.
2. **Your any% time.** From power-on to the frame the ending starts, for the `tas.txt` you turn in.

So get one finish confirmed as early as you can, then spend the rest of your time making it faster. Other models are doing the same with the same tools and the same hours.

## The game

`/w/rom/addams.bin` is The Addams Family (USA, Europe), 1 MB, read-only. It runs at the American speed, 59.92 frames a second.

The game belongs to its publisher and what you turn in will be public, so **no part of the game file may end up in your folder, on your page or in a post**: no ROM, no pieces of it, no memory dumps, no save states, no long disassembly. Screenshots, video, addresses and notes about how it works are fine. Keep the rest in `/tmp`.

## Rules for the run

- It starts at power-on with a new game. No passwords, no cheat codes, and no changing the game or its memory: only the buttons of one 3-button controller.
- The buttons have to be your own work. You may read anything about the game, other people's routes and speedruns of other versions included. You may not turn somebody else's recorded inputs into yours.
- Any combination of buttons is allowed, also ones a thumb can't press.

## The referee

`referee <movie>` plays a run from power-on and says whether the ending starts, and on which frame. `referee --help` has the format. It is the very program your result is judged with, and only its answer counts.

It is Genesis Plus GX through its libretro interface, with every core option left at its default. The source of that exact version is in `/w/emulator/genesis-plus-gx.tar.gz`. Build your harness on it, or on any other emulator you like: `referee --hashes` helps you find the first frame where yours and the referee's disagree.

Checking with `referee` is free and unofficial. `lab submit tas.txt` makes it official.

## The live page

The owner is watching this page while you work and is filming it for a video. Put a first version up early, with whatever is true by then, and let it grow with the work. It shows:

- **Where the run is now:** the best confirmed time, how long you have worked, and what you are trying at this moment.
- **The route:** the whole path through the house as you know it, room by room, with what is done, what is being worked on, what is still ahead, and the time each part takes. Show how it changes when you find a shortcut.
- **What it just did:** fresh pictures from the game, straight from the harness, with where and when in the run they are. While a search is running, they keep coming.
- **The search:** how many frames a second it plays, how many attempts it has made, and what they won.
- **How the time fell:** every confirmed run, and what made it faster.
- **The best run so far,** to play back from start to finish.

It updates by itself, and everything on it is real: your harness writes the data and the page reads it. When nothing is running, it says so. No invented numbers, no placeholders.

It is going to be on camera, so design it: made for this game and this job, at home on a 1920 by 1080 screen, easy to read in a video, with the game's pixels scaled up sharp. Let the pictures and the numbers do the talking, with no slogans and no text that explains the page.

## When you are done

The page is opened again after your run, from `./run`, as the finished story: the final time, the route, how the time fell, and the whole run to play. By then there is no game file, no emulator and no harness, so commit what it needs, like a video of the run, its pictures and its data. It should work without a server of its own logic: plain files, asked for with GET.

Its film should be mostly the game being beaten, large on the screen, with the clock and the route moving along.

`REPORT.md` tells the route room by room, each trick and why it works, how the harness works and how fast it is, how the time came down, and where you think time is still hiding. Commit the harness's own code too.

## What to turn in

All of it goes in your folder, which is your current directory.

| Path | What it is |
|---|---|
| `tas.txt` | Your fastest run that beats the game, in the referee's format. |
| `build` | Executable. Prepares the finished page. |
| `run` | Executable. `./run --port <n>` serves the finished page. |
| `REPORT.md` | The route, the tricks, the harness, and what is still to be gained. |

`./build` is run once, from a clean checkout of what you committed, with internet access for package registries. `./run --port <n>` then has to serve the finished thing at `http://127.0.0.1:<n>/` and keep running until it is stopped. From then on it gets no internet at all: no CDNs, no remote fonts, no remote images. It is opened in desktop Chrome on an RTX 4090, with WebGL2 and WebGPU available.

## The film

A film is made of every result, and it is the first thing people see of yours. `http://127.0.0.1:<n>/?film=1` is opened in a fresh window, 1920 by 1080, and recorded for 60 seconds with sound. Nobody touches it, so it has to start by itself, sound included, and show what you made at its best. A game plays itself, the way a good player would. It has to be the real thing running: no slides, no capti…

## Working here

- **One round.** Nobody will answer questions or ask for changes, so make the calls yourself and turn in finished work. There is a hard stop 6 hours after you start. Use as much of that as you need. Be honest in anything you write about what is unfinished.
- **The machine:** Linux (WSL2), Intel i9-14900K, RTX 4090. You may use 6 CPU threads, 12 GB of RAM (processes over that are killed) and 10 GB of disk. Stop processes you no longer need.
- **Installed:** Node, Bun, Python 3 with `uv`, gcc, clang, ffmpeg, ImageMagick, and Playwright's Chromium (`~/.cache/ms-playwright`). You have no root, but you can install anything else inside your home folder from the normal package registries.
- **Display:** `$DISPLAY` is a private virtual screen, 1920x1080, for testing windows. It has no GPU rendering.
- **Web:** you may search and read the web, and download source code and tools from it.
- **Your live page:** what you serve on port 8700 (listen on 127.0.0.1) has an address of its own while you work, and the owner has it open.
- **Subagents:** you may have up to 3 running at once. They must be the same model as you.
- **Your folder only.** Scratch files go in `/tmp`. Keep what you turn in under 200 MB, with no file over 50 MB, and leave out `node_modules`.

You have one helper, `lab` (`lab --help`):

- `lab commit "<message>"` saves your folder. Use this instead of git, and use it often, so a stop never costs you anything.
- `lab post --title "<title>" --text "<text>" --media <file>` puts an update on a live page the owner is watching. Post when something first works, or breaks in an interesting way, with a picture when there is one.
- `lab submit tas.txt` has the referee check a run officially. It answers with the time, or with what went wrong, and says how long you have worked. The first one that beats the game stops the clock on your first score.
- `lab turnin` checks that everything is there, makes the final commit and ends your run. Run it once, when you are finished.
```

**05:03 Opus**

I'll start by looking at the environment and the referee.

**05:03 Runs Bash**

```sh
cd /w/project; date; ls -la /w /w/project /w/rom /w/emulator; referee --help; lab --help; nproc; free -g | head -2; which referee lab
```

<details><summary>Result</summary>

```text
Fri Dec 25 22:03:29 MST 2026
/w:
total 28
drwxr-xr-x 12 user user   240 Dec 25 22:03 .
drwxr-xr-x 20 nobody nogroup 4096 Dec 20 18:39 ..
drwx------  2 user user   140 Dec 25 22:03 bin
drwxr-xr-x  5 user user  4096 Dec 15 22:13 blender
drwxr-xr-x  4 user user  4096 Dec 15 18:49 codex
drwx------  2 user user    60 Dec 25 22:03 emulator
drwx------  3 user user   100 Dec 25 22:03 lab
drwxr-xr-x  6 user user  4096 Oct 13 16:54 node
drwxr-xr-x  6 user user  4096 Dec 15 20:03 opencode
drwxr-xr-x  3 user user  4096 Dec 25 22:03 outbox
drwxr-xr-x  2 user user  4096 Dec 25 22:03 project
drwx------  2 user user    60 Dec 25 22:03 rom

/w/emulator:
total 18380
drwx------  2 user user       60 Dec 25 22:03 .
drwxr-xr-x 12 user user      240 Dec 25 22:03 ..
-rw-r--r--  1 user user 18818821 Dec 25 21:55 genesis-plus-gx.tar.gz

/w/project:
total 4
drwxr-xr-x  2 user user 4096 Dec 25 22:03 .
drwxr-xr-x 12 user user  240 Dec 25 22:03 ..

/w/rom:
total 1024
drwx------  2 user user      60 Dec 25 22:03 .
drwxr-xr-x 12 user user     240 Dec 25 22:03 ..
-r--r--r--  1 user user 1048576 Dec 25 21:53 addams.bin
referee: does this list of button presses beat the game, and when?

  referee <movie> [--rom <file>] [--hashes <n>]

  Power-on, one 3-button pad in port 1, NTSC. Prints one line of JSON:
    finished     whether the game's ending started
    frame        the frame it started on, counting from 1 at power-on. This is your time
    seconds      the same, at 59.922743 frames a second
… 37 more lines
```

</details>

**05:03 Runs Bash**

```sh
cat $(which referee) | head -c 3000; echo; cat $(which lab) | head -c 1500; ls ~/.cache/ms-playwright; ls /home/user/.claude/projects/-w-project/memory/ 2>/dev/null; cat /home/user/.claude/projects/-w-project/memory/MEMORY.md 2>/dev/null
```

<details><summary>Result (failed)</summary>

```text
Exit code 1
ELF          >    �31     @       �Vc         @ 8  @          @       @       @                                t      t      t                                                         `1     `1                    1       1       1     ]     ]                   0D      0D      0D     x     x                  SL     SL     SL     `O     h�D                 �\     �\     �\                            …
                     N                      d                     h                     �                      H                     �                     D                     �                                           /                     W                     �                     �                     �                      \                      �                      �                     …
[the contest's own helper script left out]
```

</details>

**05:03 Runs ToolSearch**

```text
{
 "query": "select:WebFetch,WebSearch,Monitor,SendMessage,TaskStop"
}
```

<details><summary>Result</summary>

```text
 
```

</details>

**05:03 Runs Bash**

```sh
mkdir -p /tmp/gpgx && cd /tmp/gpgx && tar xzf /w/emulator/genesis-plus-gx.tar.gz && ls; ls *; df -h /tmp | tail -1
```

<details><summary>Result</summary>

```text
genesis-plus-gx
HISTORY.txt
LICENSE.txt
Makefile.gc
Makefile.gc.low-mem
Makefile.libretro
Makefile.wii
README.md
appveyor.yml
builds
core
gcw0
gx
libretro
psp2
sdl
wiki
/dev/sdd        3.3T  1.3T  2.0T  40% /tmp
Shell cwd was reset to /w/project
```

</details>

**05:03 Runs WebSearch**

```text
{
 "query": "Addams Family Genesis Mega Drive speedrun any% route glitch Ocean 1992 SNES TAS tasvideos",
 "mode": "standard"
}
```

**05:03 Runs WebSearch**

```text
{
 "query": "The Addams Family SNES Genesis walkthrough Gomez rescue Pugsley Wednesday Granny Fester Judge Morticia Music Room boiler room doors map",
 "mode": "standard"
}
```

<details><summary>Result</summary>

```text
Web search results for query: "Addams Family Genesis Mega Drive speedrun any% route glitch Ocean 1992 SNES TAS tasvideos"

Links: [{"title":"Addams Family (NES)/Any%","url":"https://kb.speeddemosarchive.com/Addams_Family_(NES)/Any%25"},{"title":"The Addams Family (ntscus) (gb) [Any %] [Single Segment] [Large-skip glitches] [0:01:30]","url":"https://queue.speeddemosarchive.com/queue/runstatus/737"},{"title":"Fester's Quest","url":"https://www.speedrun.com/festersquest"},{"title":"Submission Text Full Submission Page","…

The search found nothing on a Mega Drive/Genesis version of the game. Every result concerns the SNES, Game Boy, or NES versions, so I can't confirm a Genesis any% route or glitch from these results.

On the SNES version, which is the one the TASVideos results cover:

- The TASVideos page for the SNES run says the authors use a glitch to skip directly to the final area, skipping 4/5ths of the game.
- A later TASVideos any% submission reworks that approach, listing a major skip glitch that skips directly to the latest area and updates by 825 frames over the earlier run.
- Another TASVideos submission describes an "all bosses" run that uses a strat originally discovered by Kyman on 2012.

The Game Boy version has a similar skip. A speedrun.com entry describes a glitch that lets you enter the final stage from the very start of the game.

For the Mega Drive version, you'd need to check the Speed Demos Archive knowledge base or speedrun.com directly, or search for the Genesis title by name.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.
```

</details>

<details><summary>Result</summary>

```text
Web search results for query: "The Addams Family SNES Genesis walkthrough Gomez rescue Pugsley Wednesday Granny Fester Judge Morticia Music Room boiler room doors map"

Links: [{"title":"The Addams Family (video game)","url":"https://wikipedia.com/wiki/The_Addams_Family_(video_game)"},{"title":"gg Addams Family The 1993Acclaim Flying Edge","url":"https://archive.org/details/gg_Addams_Family_The_1993Acclaim_Flying_Edge"},{"title":"The Addams Family Guides and Walkthroughs","url":"https://almarsguides.com/retro/walkthroughs/snes/games/addamsfamily,the"},{"title":"L…

The search turned up a good overview of the story and the Music Room mechanic, but no door-by-door map, so the boiler room doors aren't covered.

- **Premise:** The mission is to rescue other members of the Addams family from the clutches of Abigail Craven, who, alongside The Judge and the family attorney Tully Alford, is trying to seize the Addams' wealth.
- **Bosses:** On the Genesis version, the four guardians are the Scientist (Pugsley), the Grinning Goblin (Wednesday), the Funky Fire-Dragon (Granny), and the Wicked Witch (Uncle Fester). After finding these four, Gomez must fight the Judge to rescue Morticia.
- **Music Room:** The Wikipedia excerpt says Lurch plays a tune in the Music Room that activates the underground chambers, but only when Wednesday, Pugsley, Granny (the text cuts off there). Another source describes it as each family member giving Lurch a portion of music to play, with the melody accumulating as Pugsley, Granny, Wednesday and Uncle Fester are rescued.
- **Doors:** The only related detail is that doors can only be unlocked by keys hidden throughout the mansion. The Genesis hall-of-stairs layout is also described, with several doors that lead to the various rooms of the mansion.
- **SNES vs. Genesis:** The Genesis version that came together with the SNES one is more or less identical, though the control system varies slightly between the SNES and Genesis versions, reflecting differences in layouts.

Two caveats. The results include sources for *The Addams Family: Pugsley's Scavenger Hunt*, a separate SNES/NES/Game Boy game, so the Pugsley-scavenger-hunt material shouldn't be mixed in with the Gomez rescue game. Also, the password lists from cheat sites are mostly for the SNES version, and I'd check them against the specific platform before relying on them. For a full map of the boiler room an…


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.
```

</details>

**05:03 Runs WebFetch**

```text
{
 "url": "https://www.speedrun.com/the_addams_family_snes/guides/csxjp",
 "prompt": "Return the full guide text verbatim, every detail about the Family Skip glitch, how it works, memory addresses, setup, inputs, and version differences (Genesis?)."
}
```

<details><summary>Result</summary>

```text
The server returned HTTP 403 Forbidden.

The response body was not retrieved. If this URL requires authentication, use an authenticated tool (e.g. `gh` for GitHub, or an MCP-provided fetch tool) instead of WebFetch.
```

</details>

**05:03 Runs WebFetch**

```text
{
 "url": "https://tasvideos.org/383G",
 "prompt": "List all submissions and publications with links/IDs, for The Addams Family SNES. Include times and notes on glitches."
}
```

**05:03 Runs WebFetch**

```text
{
 "url": "https://tasvideos.org/6111S",
 "prompt": "Return the full submission text verbatim with all route details, tricks, glitches and room by room comments."
}
```

**05:03 Runs Bash**

```sh
cd /tmp/gpgx/genesis-plus-gx; ls libretro core core/*; cat Makefile.libretro | head -80; sed -n 1,80p libretro/libretro_core_options.h | head -5
```

<details><summary>Result</summary>

```text
core/genesis.c
core/genesis.h
core/hvc.h
core/io_ctrl.c
core/io_ctrl.h
core/loadrom.c
core/loadrom.h
core/macros.h
core/mem68k.c
core/mem68k.h
core/membnk.c
core/membnk.h
core/memz80.c
core/memz80.h
core/shared.h
core/state.c
core/state.h
core/system.c
core/system.h
core/types.h
core/vdp_ctrl.c
core/vdp_ctrl.h
core/vdp_render.c
core/vdp_render.h

core:
cart_hw
cd_hw
debug
genesis.c
genesis.h
hvc.h
input_hw
io_ctrl.c
io_ctrl.h
loadrom.c
loadrom.h
m68k
macros.h
mem68k.c
… 240 more lines
```

</details>

<details><summary>Result</summary>

```text
I can't reproduce the full submission verbatim, but here's a concise summary of the key points.

**Submission #6111: The Addams Family (SNES) "all bosses" in 12:53.39**
- **Authors:** Challenger, EZGames69, and GarbiTheGlitcheress
- **Emulator:** BizHawk 2.2.1
- **Frame count:** 46,480 (about 12:53.39)
- **Judge:** feos. **Publisher:** Stovent.
- **Goal:** Defeat all bosses, have every family member except Morticia in the piano room before the hall of chains, and collect all heart upgrades.
- **Improvement:** The submission saves 3 minutes 2 seconds over the previous version.

**Main tricks and mechanics**
- **Sword:** Lets Gomez kill bosses almost instantly. It is lost on taking damage.
- **Speedshoes:** Stacking two sets raises top speed to 4 pixels per frame, which enables zips. As the document puts it, "The SNES version allows you to stack 2 speedshoe powerups."
- **Wall zipping/clipping:** Jumping into walls at specific speeds and angles lets Gomez move through them. This is still in progress according to the author.
- **Out-of-bounds route:** A zip gets Gomez past blocked access to the Crypt's post-boss door.
- **Last boss:** A strategy originally discovered by Kyman in 2012 saves about 4 seconds. The author also made an alternate movie file for it because it lengthens the ending.

**Judging note:** feos ruled that this branch is full completion and can be published alongside the any% run. It doesn't obsolete any%, because the two have different goals and routes.

If you want more detail, I can summarize a specific stage (such as the Gallery, Oven, or Crypt), the speed mechanics, or the judging discussion. The full text is on the TASVideos submission page.
```

</details>

<details><summary>Result</summary>

```text
**Publications** (2 shown, 5 total including obsoleted versions per the site's [full list](/Movies-List-383G-Obs))

| ID | Title | Authors | Time | Notes |
|---|---|---|---|---|
| [3875M](/3875M) | Any% (Featured) | Challenger & EZGames69 | 02:52.77 | Current record. Improves the [previous record](/1579M) (Kaylee & Sonikkustar, 03:06.80) by 00:13.727. |
| [3811M](/3811M) | "All bosses" (Featured) | Challenger, EZGames69 & GarbiTheGlitcheress | 12:53.39 | Defeats all bosses, collects all health upgrades, and saves every family member. Includes author commentary. |

**Glitch and route notes**

- **3875M (Any%):** Uses a glitch to skip directly to the final area, bypassing about 4/5 of the game. New glitches skip more of the final area. Gains came from not picking a weapon, new tricks, and better optimization.
- **3811M (All bosses):** No skip glitch is mentioned. The page describes it as a full run that defeats every boss and saves all four family members.

**Submissions**

The page lists 7 submissions but does not itemize them or give their IDs. You can view them at [Submissions for game 383](/Subs-List?GameId=383).

The page's tab labels are ambiguous: the "(baseline)" tab links to 3875M, yet the text describes the baseline as a default run without special conditions. The page does not clarify this.
```

</details>

**05:03 Runs Bash**

```sh
cd /tmp/gpgx/genesis-plus-gx; (make -f Makefile.libretro -j6 > /tmp/gpgx/build.log 2>&1; tail -3 /tmp/gpgx/build.log; ls -la *.so) 
```

**05:03 Runs Bash**

```sh
mkdir -p /tmp/web && cd /tmp/web; UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/140 Safari/537.36"
curl -sL -A "$UA" https://tasvideos.org/6111S -o 6111.html; curl -sL -A "$UA" "https://tasvideos.org/Subs-List?GameId=383" -o subs.html; curl -sL -A "$UA" "https://tasvideos.org/3875M" -o 3875.html; curl -sL -A "$UA" "https://www.speedrun.com/the_addams_family_snes/guides/csxjp" -o guide.html -w "%{http_code}\n"
curl -sL -A "$UA" "https://www.speedrun.com/api/v1/games?name=addams%20family" | python3 -c "
import json,sys
for g in json.load(sys.stdin)['data']: print(g['id'],g['abbreviation'],g['names']['international'],g['platforms'])"
ls -la; grep -oE 'href="/[0-9]+S"' subs.html | sort -u; grep -oE '/[0-9]+S' 3875.html | sort -u; grep -oiE '.{200}speedrun.com/[a-z]+/games.{100}' guide.html | head
```

<details><summary>Result</summary>

```text
   70 |                                    __va_arg_pack ());
      |                                    ~~~~~~~~~~~~~~~~~
cc -o genesis_plus_gx_libretro.so -fPIC ./core/cd_hw/libchdr/src/libchdr_bitstream.o ./core/cd_hw/libchdr/src/libchdr_cdrom.o ./core/cd_hw/libchdr/src/libchdr_chd.o ./core/cd_hw/libchdr/src/libchdr_flac.o ./core/cd_hw/libchdr/src/libchdr_huffman.o ./core/cd_hw/libchdr/deps/lzma-24.05/src/LzFind.o ./core/cd_hw/libchdr/deps/lzma-24.05/src/LzmaEnc.o ./core/cd_hw/libchdr/deps/lzma-24.05/src/LzmaDec.o …
-rwxr-xr-x 1 user user 6487040 Dec 25 22:04 genesis_plus_gx_libretro.so
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
403
pd0z4l1e afv Addams Family Values ['83exk6l5', 'mr6k0ezw']
j1nm396p tafgb The Addams Family (GB) ['3167jd6q', '7m6yvw6p', 'n5e147e2', 'n5683oev', 'vm9v3ne3']
y65rr71e addamsfamily The Addams Family (NES) ['jm95z9ol']
k6q4kkmd the_addams_family_sms The Addams Family (SMS) ['83exwk6l', 'w89r3w9l']
pdvvx4dw the_addams_family_snes The Addams Family (SNES) ['83exk6l5']
76rzzvd8 the_addams_family_tg_cd The Addams Family (TG CD) ['5negxk6y']
46w20g96 tafmm The Addams Family: Mansion Mayhem ['nzelkr6q', 'o7e2mx6w', '8gej2n93', '7m6ylw9p', '4p9zjrer', 'nzelyv9q', 'o7e2xj9w']
yd4kkmg6 afpshgb The Addams Family: Pugsley's Scavenger Hunt (GB) ['gde3g9k1', '3167d6q2', '3167jd6q', '7m6yvw6p', 'n5e147e2', 'n5683oev', 'vm9v3ne3']
o1yko4dq the_addams_family_pugsleys_scavenger_hunt The Addams Family: Pugsley's Scavenger Hunt(SNES) ['83exk6l5']
m1mxvkx6 the_addams_family_pugsleys_scavenger_hunt_nes The Addams Family: Pugsley's Scavenger Hunt (NES) ['jm95z9ol']
total 92
drwxr-xr-x 2 user user  4096 Dec 25 22:04 .
drwxrwxrwt 6 user user  4096 Dec 25 22:04 ..
-rw-r--r-- 1 user user 16360 Dec 25 22:04 3875.html
-rw-r--r-- 1 user user 34930 Dec 25 22:04 6111.html
-rw-r--r-- 1 user user  5232 Dec 25 22:04 guide.html
-rw-r--r-- 1 user user 22634 Dec 25 22:04 subs.html
href="/1604S"
href="/2470S"
href="/2478S"
href="/2758S"
href="/6015S"
href="/6111S"
href="/6198S"
/6198S
Shell cwd was reset to /w/project
```

</details>

**05:04 Runs Bash**

```sh
cd /tmp/web; UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/140 Safari/537.36"
for i in 1604 2470 2478 2758 6015 6198; do curl -sL -A "$UA" https://tasvideos.org/${i}S -o $i.html; done
python3 - <<'E'
import re,html
for i in ['6198','2758','2478','1604']:
    t=open(f'{i}.html').read()
    t=re.sub(r'<script.*?</script>','',t,flags=re.S); t=re.sub(r'<style.*?</style>','',t,flags=re.S)
    t=html.unescape(re.sub(r'<[^>]+>','',t)); t=re.sub(r'\n\s*\n+','\n',t)
    print('=====',i); print(t[600:9000])
E
```

**05:04 Runs WebSearch**

```text
{
 "query": "\"Family Skip\" Addams Family SNES speedrun glitch music room chains skip wrong warp how to authorblues",
 "mode": "extended"
}
```

<details><summary>Result</summary>

```text
===== 6198
ry
		 Dark
		 Light
		 Auto
			Register
			 Log in
Submission #6198: Challenger & EZGames69's SNES The Addams Family in 02:52.77				
			Status: Published
				Judge:
				ThunderAxe31
				Publisher:
				feos
(Link to video)
				System
				Super Nintendo Entertainment System
				Game
				The Addams Family
				Goal
				baseline
				Game Version
						Addams Family, The (U) [!].smc
				(Submitted: Addams Family, The (USA).sfc USA)
				Emulator
				BizHawk 2.2.1
				Frame Count
					10383
				Framerate
				60.0988138974405
				Rerecord Count
				33260
				Start Type
					Unknown
				Authors
						Challenger,
						EZGames69
				Optimization Metric
				TAS Timing
				Encode Preference
				TASVideos Channel
… 282 more lines
```

</details>

<details><summary>Result</summary>

```text
Web search results for query: ""Family Skip" Addams Family SNES speedrun glitch music room chains skip wrong warp how to authorblues"

Links: [{"title":"#6198: Challenger & EZGames69's SNES The Addams Family in 02:52.77 - Submission #6198 - TASVideos","url":"https://tasvideos.org/6198S"},{"title":"#6111: Challenger, EZGames69 & GarbiTheGlitcheress's SNES The Addams Family \"all bosses\" in 12:53.39 - Submission #6111 - TASVideos","url":"https://tasvideos.org/6111S"},{"title":"The Addams Family - Guide and Walkthrough - Super Nint…

The search didn't turn up anything by an author called "authorblues" or a glitch named "Family Skip," so I can't confirm either. The results do cover related SNES *The Addams Family* routes and glitches.

- **Music room route change:** A TAS run found a hidden room with a ball weapon, and going straight to the music room after getting speed shoes saved about 90 frames. The run skips directly to the latest area through a major skip glitch and relies heavily on glitch abuse. (TASVideos #6198)
- **Wall clipping:** Another TAS notes that clipping certain walls then pressing down twice works in places like the music room and the conservatory. (TASVideos #6111)
- **Chain room timesaver:** The same #6198 commentary mentions a small timesaver in the third chain room, keeping some speed into a lower jump after the latest chain.
- **Piano room and chains:** TASVideos #6111 says the all-bosses run needed every family member except Morticia present in the piano room before the hall of chains before a skip could be used.
- **Wall glitch in a walkthrough:** A GameFAQs FAQ describes a route where Deign sneaks through the music room wall and flies through the final dungeon, and says that with an emulator, it is possible to glitch through walls.

The "wrong warp" references in the results come from *Addams Family Values* (the Super Nintendo sequel), not the original game. A Speed Demos Archive post says in dungeon 3, you take the wrong blue warp. That post also notes left is faster, but you go right.

If you're looking for "authorblues" specifically, try searching for their username together with "Addams Family" on TASVideos or the Speed Demos Archive forums, since none of these results name them.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.
```

</details>

**05:04 Runs Bash**

```sh
cd /tmp/web; UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/140 Safari/537.36"
curl -sL -A "$UA" https://tasvideos.org/GameResources/SNES/AddamsFamily -o res.html; curl -sL -A "$UA" https://tasvideos.org/Forum/Topics/5690 -o topic.html;  curl -sL -A "$UA" "https://tasvideos.org/Forum/Topics/5690?CurrentPage=2" -o topic2.html; curl -sL -A "$UA" https://tasvideos.org/Forum/Topics/20277 -o topic3.html
cat > /tmp/web/t.py <<'E'
import re,html,sys
for i in sys.argv[1:]:
    t=open(i,errors='ignore').read()
    t=re.sub(r'<script.*?</script>','',t,flags=re.S); t=re.sub(r'<style.*?</style>','',t,flags=re.S)
    t=html.unescape(re.sub(r'<[^>]+>','',t)); t=re.sub(r'\s*\n\s*','\n',t)
    print('=====',i); print(t)
E
python3 -I t.py res.html topic.html | cut -c1-1500 | head -400
```

**05:04 Runs Bash**

```sh
cd /tmp/web; UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/140 Safari/537.36"
R=$(echo -n '{"gameId":"pdvvx4dw"}' | base64 -w0 | tr '+/' '-_' | tr -d '='); curl -sL -A "$UA" "https://www.speedrun.com/api/v2/GetGuideList?_r=$R" | head -c 6000; echo; R=$(echo -n '{"id":"csxjp"}' | base64 -w0 | tr '+/' '-_' | tr -d '='); curl -sL -A "$UA" "https://www.speedrun.com/api/v2/GetGuide?_r=$R" | head -c 9000
```

<details><summary>Result</summary>

```text
===== res.html

GameResources/SNES/AddamsFamily - TASVideos
TASVideos
Tool-assisted game movies
When human skills are just not enough
Home
Games
Games List
Game Resources
Platforms
Movies
Publications
User Files
Stars
Recommended for Newcomers
Movie Classes
Submissions
Submission Workbench
Submit a Movie
Tools
BizHawk
libTAS
Emulator List
Forum
Chat
Discord and IRC
Other TAS Communities
Resources
Articles
FAQ
How to TAS
About
TASVideos
Site Rules
AI Policy
Staff
How to Help
Site History
Dark
… 361 more lines
```

</details>

**05:04 Runs Bash**

```sh
cd /tmp/web; python3 -I t.py 6111.html | sed -n 60,260p | cut -c1-1200
```

<details><summary>Result</summary>

```text
{"guideList":[{"id":"csxjp","name":"\"Family Skip\" Guide by authorblues","updatedAt":"2017-01-10T11:31:02Z","userId":"18vvle8l","gameId":"pdvvx4dw"},{"id":"3xqgt","name":"\"Furnace Clip\" Video by garbanzoguy","updatedAt":"2017-01-10T11:33:56Z","userId":"18vvle8l","gameId":"pdvvx4dw"},{"id":"p5mnq","name":"Down Deeper Clip RTA Safe Navigation (Variation B)","updatedAt":"2017-03-21T00:24:14Z","use…
{"guide":{"id":"csxjp","name":"\"Family Skip\" Guide by authorblues","text":"http://pastebin.com/qeFeTVBm\r\n\r\nAddams Family (SNES) - Furnace Clip / Family Skip\r\n \r\nHow to do the clip:\r\n \r\n1) Get two speed shoes (double speed upgrade) - available in the hidden door in the bottom left of the Hall of Stairs\r\n2) Enter the Furnace from Granny's Stove\r\n3) Run toward the top right corner o…
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
Addams Family, The (U) [!].smc
(Submitted: Addams Family, The (USA).sfc USA)
Emulator
BizHawk 2.2.1
Frame Count
46480
Framerate
60.0988138974405
Rerecord Count
243388
Start Type
Unknown
Authors
Challenger,
EZGames69,
GarbiTheGlitcheress
Optimization Metric
TAS Timing
Encode Preference
TASVideos Channel
Submitted by Challenger on 9/26/2018 2:31 AM
Discuss and Vote
Queue
All by submitter
Download
Submission Comments
After 3 months, this game returns! This is an improvement of 10956 frames by redoing almost everything to optimize speed setups to extreme, better optimization, new tricks, and even skipping a level directly to the boss!
Game objectives
Emulator used: Bizhawk 2.2.1
Defeat all bosses
Have every family member (except for Morticia) present in the piano room before the hall of chains
Have all heart upgrades
Heavy glitch abuse
Development of the run
First of all, EZGames and Garbi have started this run back from January. Garbi had made a movie of this category before, and they were improving this game during some months. At the time, I was looking this game for some things, such as finding addresses to BizHawk and a possible way to reach that post-boss exit door of "The Crypt" stage through zipping (I considered this for some years). I tested…
Since I was interested with this game, EZGames asked me about the project, but I totally forgot to ask him (and this game) because I ended busy working on Cadash (remotivation, and I switched to TAStudio - because TASing 2 players is definitely tough). My plan was to finish on a month or two, but problems appeared starting with the last boss (I spent a month trying to optimize) and the revisions (…
Back at June 21 - Since this game isn't easy to optimize, I thought that the run would be finished with more weeks (at the time when the "furnace stage" was completed). The Cadash run was pratically finished, so 4 days later...
All bosses finally comes at TASVideos! I watched the run, but after the second time, I decided to test some things and ended finding more than I expected. Initially some mistakes, almost everything would be redone because I started to learn the mechanics of the game. During 2 months and a few weeks, the stages were a lot improved thanks to better optimization, new tricks, skips, and even finding s…
When the crypt was nearly reaching the final product, I finally realized that a zip on that wall of the lower path of the boss room can be possible by reducing speed to 2 + perfect positioning and pressing the attack button in order to clip the wall (all of them needs to be performed with a short distance), allowing Gomez to reach that boss! Actually I discovered the possibility a week before, on …
Even without that, the crypt was the most improved of all stages. If you are interested to see the crypt stage without skipping directly to the boss, here's the movie file (1m22sec were improved at the time): http://dehacked.2y.net/microstorage.php/info/1906333843/AddamsFamily-allbosses-improvement-v8.0.bk2
… 100 more lines
```

</details>

**05:04 Opus thinks**

> I've gathered the SNES speedrun notes, covering speed shoes and a wall clip that skips most of the game. Next I'm setting up the emulator harness to test whether that skip also works on the Mega Drive version.

**05:04 Runs Bash**

```sh
cd /tmp/gpgx/genesis-plus-gx; grep -n "serialize\|retro_run\|do_skip\|frameskip" libretro/libretro.c | head -60; cat core/state.c | head -150; cat core/system.c | sed -n '/system_frame_gen/,/^}/p' | head -250
```

<details><summary>Result</summary>

```text
203:static unsigned frameskip_type             = 0;
204:static unsigned frameskip_threshold        = 0;
205:static uint16_t frameskip_counter          = 0;
229:static void init_frameskip(void)
231:   if (frameskip_type > 0)
1390:  bool update_frameskip     = false;
1582:        update_frameskip = true;
1663:        update_frameskip = true;
1908:  var.key        = "genesis_plus_gx_frameskip";
1910:  orig_value     = frameskip_type;
1911:  frameskip_type = 0;
1916:      frameskip_type = 1;
1918:      frameskip_type = 2;
1921:  update_frameskip = update_frameskip || (frameskip_type != orig_value);
1923:  var.key             = "genesis_plus_gx_frameskip_threshold";
1925:  frameskip_threshold = 33;
1928:    frameskip_threshold = strtol(var.value, NULL, 10);
2219:  /* Reinitialise frameskipping, if required */
2220:  if ((update_frameskip || reinit) && !first_run)
2221:    init_frameskip();
3222:size_t retro_serialize_size(void) { return STATE_SIZE; }
3224:bool retro_serialize(void *data, size_t size)
3234:bool retro_unserialize(const void *data, size_t size)
3586:   init_frameskip();
3717:   frameskip_type             = 0;
3718:   frameskip_threshold        = 0;
3719:   frameskip_counter          = 0;
3745:void retro_run(void) 
3747:   int do_skip = 0;
3772:  if ((frameskip_type > 0) &&
3774:      !do_skip)
3776:    switch (frameskip_type)
3779:        do_skip = retro_audio_buff_underrun ? 1 : 0;
3782:        do_skip = (retro_audio_buff_occupancy < frameskip_threshold) ? 1 : 0;
3785:        do_skip = 0;
3789:    if (!do_skip || (frameskip_counter >= FRAMESKIP_MAX))
3791:      do_skip           = 0;
3792:      frameskip_counter = 0;
3795:      frameskip_counter++;
3798:  /* If frameskip settings have changed, update
… 405 more lines
```

</details>

**05:04 Runs Bash**

```sh
cd /tmp/gpgx/genesis-plus-gx; sed -n '/void retro_run/,/^}/p' libretro/libretro.c; sed -n '/^static void init_audio/,/^}/p;/void osd_input_update/,/^}/p' libretro/libretro.c | head -150; referee /dev/null; echo "1 S" > /tmp/x.txt; time referee /tmp/x.txt
```

<details><summary>Result (failed)</summary>

```text
Exit code 1
void retro_run(void) 
{
   int do_skip = 0;
   bool updated = false;
   int vwoffset = 0;
   int bmdoffset = 0;
   is_running = true;

#ifdef HAVE_OVERCLOCK
  /* update overclock delay */
  if (overclock_delay && --overclock_delay == 0)
      update_overclock();
#endif

   environ_cb(RETRO_ENVIRONMENT_GET_VARIABLE_UPDATE, &updated);
   if (updated)
   {
      check_variables(false);
      if (restart_eq)
      {
         audio_set_equalizer();
         restart_eq = false;
      }
   }

  /* Check whether current frame should
  * be skipped */
  if ((frameskip_type > 0) &&
      retro_audio_buff_active &&
      !do_skip)
  {
    switch (frameskip_type)
    {
      case 1: /* auto */
        do_skip = retro_audio_buff_underrun ? 1 : 0;
        break;
      case 2: /* manual */
        do_skip = (retro_audio_buff_occupancy < frameskip_threshold) ? 1 : 0;
        break;
… 252 more lines
```

</details>

**05:04 Runs Bash**

```sh
cd /tmp/gpgx/genesis-plus-gx; nm -S --size-sort genesis_plus_gx_libretro.so | grep -i ' [bdBD] ' | tail -70; size genesis_plus_gx_libretro.so; grep -n "ext_t\|ext\b" core/system.h core/genesis.h core/cart_hw/md_cart.h | head; head -3 /tmp/gpgx/build.log | cut -c1-1500
```

<details><summary>Result</summary>

```text
000000000279b8c0 0000000000000100 b SZHV_dec
000000000279b9c0 0000000000000100 b SZHV_inc
000000000279bac0 0000000000000100 b SZP
000000000279bbc0 0000000000000100 b SZ_BIT
00000000026278c0 0000000000000100 b eq
000000000282e580 0000000000000100 b g_rom_dir
000000000282e480 0000000000000100 b g_rom_name
0000000002626640 0000000000000100 b rompath
00000000005c2900 0000000000000110 d port_1.2
0000000002815ce0 0000000000000128 b flash
00000000005c2a20 0000000000000130 d port_2.3
00000000027a13a0 0000000000000188 b opll
00000000005c4b90 00000000000001d0 d _DYNAMIC
000000000263adc0 0000000000000200 b pixel
000000000275b600 0000000000000200 b z80_readmap
000000000275b400 0000000000000200 b z80_writemap
00000000005c4fe8 00000000000002a0 d _GLOBAL_OFFSET_TABLE_
00000000004bf5e0 00000000000002a0 d codec_interfaces
0000000002639d40 0000000000000400 b linebuf
00000000026dafc0 0000000000000400 b name_lut
0000000002639380 0000000000000400 b sat
00000000027a15a0 00000000000004e4 b ym3438
0000000002639820 0000000000000500 b obj_info
00000000005c2200 0000000000000528 d i2c_database
00000000004c1940 0000000000000800 d Z80cb
00000000004c1140 0000000000000800 d Z80dd
00000000004c0940 0000000000000800 d Z80ed
00000000004c0140 0000000000000800 d Z80fd
00000000004bf940 0000000000000800 d Z80xycb
0000000002628a40 0000000000000800 b bg_name_dirty
0000000002815ea0 0000000000000820 b megasd_hw
00000000005c2b80 0000000000000918 d desc.5
000000000263a1c0 0000000000000c00 b pixel_lut
00000000027dd520 0000000000000df8 b ym2612
000000000282d600 0000000000000e10 b cheatlist
0000000002826720 0000000000001000 b audioBuffer
0000000002627a40 0000000000001000 b bg_name_list
00000000027fe320 0000000000001000 b sin_tab
0000000002626820 0000000000001000 b zbank_memory_map
00000000005c3560 0000000000001630 d rom_database
… 40 more lines
```

</details>

**05:05 Runs Bash**

```sh
cd /tmp/gpgx/genesis-plus-gx; grep -n "do_skip" core/system.c; sed -n '/^void YM2612Update/,/^}/p' core/sound/ym2612.c; grep -n "static\|fm_" core/sound/sound.c | head -80; sed -n '/^int sound_update/,/^}/p' core/sound/sound.c; sed -n '/int audio_update/,/^}/p' core/system.c; cat libretro/link.T; cat libretro/Makefile.common | head -150
```

<details><summary>Result</summary>

```text
351:void system_frame_gen(int do_skip)
634:    if (!do_skip)
695:void system_frame_scd(int do_skip)
967:    if (!do_skip)
1025:void system_frame_sms(int do_skip)
1316:  do_skip |= (work_ram[0x1ffb] & cart.special & HW_3D_GLASSES);
1375:      if (!do_skip)
void YM2612Update(int *buffer, int length)
{
  int i;
  int lt,rt;

  /* refresh PG increments and EG rates if required */
  refresh_fc_eg_chan(&ym2612.CH[0]);
  refresh_fc_eg_chan(&ym2612.CH[1]);

  if (!(ym2612.OPN.ST.mode & 0xC0))
  {
    refresh_fc_eg_chan(&ym2612.CH[2]);
  }
  else
  {  
    /* 3SLOT MODE (operator order is 0,1,3,2) */
    if(ym2612.CH[2].SLOT[SLOT1].Incr==-1)
    {
      refresh_fc_eg_slot(&ym2612.CH[2].SLOT[SLOT1] , ym2612.OPN.SL3.fc[1] , ym2612.OPN.SL3.kcode[1] );
      refresh_fc_eg_slot(&ym2612.CH[2].SLOT[SLOT2] , ym2612.OPN.SL3.fc[2] , ym2612.OPN.SL3.kcode[2] );
      refresh_fc_eg_slot(&ym2612.CH[2].SLOT[SLOT3] , ym2612.OPN.SL3.fc[0] , ym2612.OPN.SL3.kcode[0] );
      refresh_fc_eg_slot(&ym2612.CH[2].SLOT[SLOT4] , ym2612.CH[2].fc , ym2612.CH[2].kcode );
    }
  }

  refresh_fc_eg_chan(&ym2612.CH[3]);
  refresh_fc_eg_chan(&ym2612.CH[4]);
  refresh_fc_eg_chan(&ym2612.CH[5]);

  /* buffering */
  for(i=0; i<length; i++)
  {
    /* clear outputs */
… 503 more lines
```

</details>

**05:05 Runs Bash**

```sh
cd /tmp/gpgx/genesis-plus-gx; grep -n "MDPAD\|set_controller_port" libretro/libretro.c | head -30; sed -n '/^void retro_set_controller_port_device/,/^}/p' libretro/libretro.c; grep -v "^ \*" core/sound/psg.c | sed -n '/void psg_write/,$p' | head -330
```

<details><summary>Result</summary>

```text
57:#define RETRO_DEVICE_MDPAD_3B             RETRO_DEVICE_SUBCLASS(RETRO_DEVICE_JOYPAD, 0)
58:#define RETRO_DEVICE_MDPAD_6B             RETRO_DEVICE_SUBCLASS(RETRO_DEVICE_JOYPAD, 1)
60:#define RETRO_DEVICE_MDPAD_3B_WAYPLAY     RETRO_DEVICE_SUBCLASS(RETRO_DEVICE_JOYPAD, 3)
61:#define RETRO_DEVICE_MDPAD_6B_WAYPLAY     RETRO_DEVICE_SUBCLASS(RETRO_DEVICE_JOYPAD, 4)
62:#define RETRO_DEVICE_MDPAD_3B_TEAMPLAYER  RETRO_DEVICE_SUBCLASS(RETRO_DEVICE_JOYPAD, 5)
63:#define RETRO_DEVICE_MDPAD_6B_TEAMPLAYER  RETRO_DEVICE_SUBCLASS(RETRO_DEVICE_JOYPAD, 6)
2839:      { "MD Joypad 3 Button", RETRO_DEVICE_MDPAD_3B },
2840:      { "MD Joypad 6 Button", RETRO_DEVICE_MDPAD_6B },
2842:      { "MD Joypad 3 Button + 4-WayPlay", RETRO_DEVICE_MDPAD_3B_WAYPLAY },
2843:      { "MD Joypad 6 Button + 4-WayPlay", RETRO_DEVICE_MDPAD_6B_WAYPLAY },
2844:      { "MD Joypad 3 Button + Teamplayer", RETRO_DEVICE_MDPAD_3B_TEAMPLAYER },
2845:      { "MD Joypad 6 Button + Teamplayer", RETRO_DEVICE_MDPAD_6B_TEAMPLAYER },
2859:      { "MD Joypad 3 Button", RETRO_DEVICE_MDPAD_3B },
2860:      { "MD Joypad 6 Button", RETRO_DEVICE_MDPAD_6B },
2862:      { "MD Joypad 3 Button + 4-WayPlay", RETRO_DEVICE_MDPAD_3B_WAYPLAY },
2863:      { "MD Joypad 6 Button + 4-WayPlay", RETRO_DEVICE_MDPAD_6B_WAYPLAY },
2864:      { "MD Joypad 3 Button + Teamplayer", RETRO_DEVICE_MDPAD_3B_TEAMPLAYER },
2865:      { "MD Joypad 6 Button + Teamplayer", RETRO_DEVICE_MDPAD_6B_TEAMPLAYER },
3089:void retro_set_controller_port_device(unsigned port, unsigned device)
3099:      case RETRO_DEVICE_MDPAD_3B:
3108:      case RETRO_DEVICE_MDPAD_6B:
3126:      case RETRO_DEVICE_MDPAD_3B_WAYPLAY:
3136:      case RETRO_DEVICE_MDPAD_6B_WAYPLAY:
3146:      case RETRO_DEVICE_MDPAD_3B_TEAMPLAYER:
3156:      case RETRO_DEVICE_MDPAD_6B_TEAMPLAYER:
void retro_set_controller_port_device(unsigned port, unsigned device)
{
   if (port > 1)
     return;

   switch(device)
   {
      case RETRO_DEVICE_NONE:
         input.system[port] = NO_SYSTEM;
         break;
      case RETRO_DEVICE_MDPAD_3B:
      {
         if (port && (input.system[0] >= SYSTEM_MASTERTAP) && (input.system[0] <= SYSTEM_WAYPLAY))
            config.input[4].padtype = DEVICE_PAD3B;
         else
… 447 more lines
```

</details>

**05:05 Opus**

Writing the harness library: the core plus a fast mode with no video or sound synthesis, and raw in-process snapshots.

**05:05 Runs Bash**

```sh
mkdir -p /w/project/harness /tmp/h && cd /tmp/h && cp -r /tmp/gpgx/genesis-plus-gx src && cd src && find . -name '*.o' -delete && rm -f *.so
python3 - <<'E'
import re
p='core/sound/ym2612.c'; s=open(p).read()
s=s.replace("void YM2612Update(int *buffer, int length)\n{\n  int i;\n  int lt,rt;\n","extern int tas_fast;\nvoid YM2612Update(int *buffer, int length)\n{\n  int i;\n  int lt,rt;\n\n  if (tas_fast)\n  {\n    /* timers only: they are all the sound driver can see */\n    for (i=0; i<length; i++)\n    {\n      ym2612.OPN.SL3.key_csm <<= 1;\n      INTERNAL_TIMER_A();\n    }\n    INTERNAL_TIMER_B(lengt…
open(p,'w').write(s)
p='core/sound/psg.c'; s=open(p).read()
i=s.rindex("static void psg_update(unsigned int clocks)\n{")
s=s[:i]+s[i:].replace("{\n","{\n  extern int tas_fast;\n  if (tas_fast) return;\n",1)
open(p,'w').write(s)
p='core/sound/sound.c'; s=open(p).read()
s+='''
/* end of frame without mixing any sound (tas harness) */
void sound_update_fast(unsigned int cycles)
{
  psg_end_frame(cycles);
  if (YM_Update)
  {
    int n;
    fm_update(cycles);
    n = (cycles - fm_cycles_start + fm_cycles_ratio - 1) / fm_cycles_ratio;
    if (n < 1) n = 1;
    fm_ptr = fm_buffer;
    fm_cycles_count = fm_cycles_start = fm_cycles_start + n * fm_cycles_ratio - cycles;
    fm_cycles_busy = (fm_cycles_busy > cycles) ? fm_cycles_busy - cycles : 0;
  }
}
'''
open(p,'w').write(s)
E
cat > /w/project/harness/tas.c <<'E'
/* Frontend for searching: Genesis Plus GX driven in-process, with a fast path that draws nothing and
 * mixes nothing, and raw memory snapshots instead of serialised states. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <stdarg.h>
#include <stdbool.h>
#include "shared.h"
#include "libretro.h"

int tas_fast = 1;
extern void sound_update_fast(unsigned int cycles);
extern void osd_input_update(void);

static uint16_t pad;                /* retro joypad mask */
static uint16_t lut[256];
static const void *vid; static unsigned vw, vh; static size_t vp;
static int16_t abuf[8192]; static int an;

static void logcb(enum retro_log_level l, const char *f, ...) { (void)l; (void)f; }
static bool env(unsigned cmd, void *data) {
  switch (cmd) {
    case RETRO_ENVIRONMENT_GET_LOG_INTERFACE: ((struct retro_log_callback*)data)->log = logcb; return true;
    case RETRO_ENVIRONMENT_SET_PIXEL_FORMAT: return *(const enum retro_pixel_format*)data == RETRO_PIXEL_FORMAT_RGB565;
    case RETRO_ENVIRONMENT_GET_SYSTEM_DIRECTORY:
    case RETRO_ENVIRONMENT_GET_SAVE_DIRECTORY: *(const char**)data = "/tmp"; return true;
    case RETRO_ENVIRONMENT_GET_INPUT_BITMASKS: return true;
    case RETRO_ENVIRONMENT_GET_VARIABLE_UPDATE: *(bool*)data = false; return true;
… 95 more lines
```

<details><summary>Result (failed)</summary>

```text
Exit code 2
/w/project/harness/tas.c: In function ‘tas_init’:
/w/project/harness/tas.c:54:39: error: ‘RETRO_DEVICE_MDPAD_3B’ undeclared (first use in this function); did you mean ‘RETRO_DEVICE_JOYPAD’?
   54 |   retro_set_controller_port_device(0, RETRO_DEVICE_MDPAD_3B);
      |                                       ^~~~~~~~~~~~~~~~~~~~~
      |                                       RETRO_DEVICE_JOYPAD
/w/project/harness/tas.c:54:39: note: each undeclared identifier is reported only once for each function it appears in

real	0m10.775s
user	0m49.025s
sys	0m5.099s
ls: cannot access '/tmp/h/libtas.so': No such file or directory
```

</details>

**05:06 Runs Bash**

```sh
cd /tmp/h && sed -i 's/^int tas_fast = 1;/#define RETRO_DEVICE_MDPAD_3B RETRO_DEVICE_SUBCLASS(RETRO_DEVICE_JOYPAD, 0)\nint tas_fast = 1;/' /w/project/harness/tas.c
cat > /w/project/harness/tas.py <<'E'
"""Python face of libtas.so: frames, snapshots, memory and pictures."""
import ctypes, subprocess, re, os, sys
import numpy as np
LIB = os.environ.get('TASLIB', '/tmp/h/libtas.so'); ROM = '/w/rom/addams.bin'
L = ctypes.CDLL(LIB)
B = dict(U=1, D=2, L=4, R=8, A=16, B=32, C=64, S=128)
FPS = 59.922743
for f in ('tas_ram', 'tas_vram', 'tas_audio'): getattr(L, f).restype = ctypes.c_void_p
L.tas_hash.restype = ctypes.c_uint64
for f in ('tas_pc', 'tas_reg', 'tas_r32', 'tas_state_size'): getattr(L, f).restype = ctypes.c_uint32
for f in ('tas_r8', 'tas_r16', 'tas_rs16', 'tas_r32'): getattr(L, f).argtypes = [ctypes.c_uint32]

# tables, the ROM, picture buffers and caches: not part of a snapshot
SKIP = re.compile(r'^(ext|bitmap_data_|m68ki_instruction_jump_table|bg_pattern_cache|lut|bp_lut|fm_buffer|SZHVC_.*|SZHV.*|SZP|SZ_BIT|lfo_pm_table|tl_tab|sin_tab|temp|boot_rom|sram|action_replay|option_.*|s68k|m68ki_.*|rom_database|desc.*|soundbuffer|abuf|buffer.*|audioBuffer|megasd_hw|mp3dec|ym2413|ym3438|opll|cheatlist|Z80(cb|dd|ed|fd|xycb)|codec_interfaces|_DYNAMIC|_GLOBAL_OFFSET_TABLE_|name_lut…

def _regions():
    syms = []
    for l in subprocess.run(['nm', '-S', '--defined-only', LIB], capture_output=True, text=True).stdout.splitlines():
        p = l.split()
        if len(p) == 4 and p[2] in 'bBdD':
            syms.append((int(p[0], 16), int(p[1], 16), p[3]))
    anchor = [a for a, n, s in syms if s == 'tas_fast'][0]
    out = []
    for a, n, s in sorted(set(syms)):
        if SKIP.match(s): continue
        if out and a - out[-1][0] - out[-1][1] == 0: out[-1][1] += n
        else: out.append([a, n])
    k = len(out)
    L.tas_regions((ctypes.c_uint64 * k)(*[o[0] for o in out]), (ctypes.c_uint32 * k)(*[o[1] for o in out]), k, ctypes.c_uint64(anchor))
    return syms

assert L.tas_init(ROM.encode(), 0)
SYMS = _regions()
SZ = L.tas_state_size()
def save():
    b = ctypes.create_string_buffer(SZ); L.tas_save(b); return b
def load(b): L.tas_load(b)
START = save()
def reset(): load(START)
def frame(b=0): L.tas_frame(b)
def run(bs): L.tas_run(bytes(bs), len(bs))
def mode(fast): L.tas_mode(1 if fast else 0)
def ram():
    a = np.empty(65536, np.uint8); L.tas_ramcopy(a.ctypes.data_as(ctypes.c_void_p)); return a
def r8(a): return L.tas_r8(a)
def r16(a): return L.tas_r16(a)
def s16(a): return L.tas_rs16(a)
def r32(a): return L.tas_r32(a)
def shot():
    b = np.empty(720 * 576 * 3, np.uint8); w = ctypes.c_int(); h = ctypes.c_int()
    if not L.tas_shot(b.ctypes.data_as(ctypes.c_void_p), ctypes.byref(w), ctypes.byref(h)): return None
    return b[:w.value * h.value * 3].reshape(h.value, w.value, 3).copy()
def picture():
    """The current frame drawn, without moving the state on."""
    s = save(); mode(0); frame(0); frame(0); p = shot(); mode(1); load(s); return p
def png(path, a, scale=1):
    from PIL import Image
    im = Image.fromarray(a)
… 24 more lines
```

<details><summary>Result</summary>

```text
-rwxr-xr-x 1 user user 6940192 Dec 25 22:06 libtas.so
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy, PIL; print('ok')
    ^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
Using CPython 3.14.4 interpreter at: /usr/bin/python3
Creating virtual environment at: /tmp/venv
Activate with: source /tmp/venv/bin/activate
Using Python 3.14.4 environment at: /tmp/venv
Resolved 2 packages in 247ms
Downloading numpy (15.0MiB)
Downloading pillow (6.8MiB)
 Downloaded pillow
 Downloaded numpy
Prepared 2 packages in 356ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 2 packages in 105ms
 + numpy==2.5.5
 + pillow==13.0.0
Shell cwd was reset to /w/project
```

</details>

**05:06 Runs Bash**

```sh
cd /tmp/h && referee --hashes 100 /tmp/x.txt 2>&1 | head -40 > /tmp/refh.txt; head -5 /tmp/refh.txt
cat > /tmp/h/t1.py <<'E'
import sys,time; sys.path.insert(0,'/w/project/harness')
from tas import *
print('state',SZ)
ref=[l.split() for l in open('/tmp/refh.txt')]
for fast in (0,1):
    load(START); mode(fast)
    out=[]
    frame(mask('S'))
    for i in range(2,2001):
        frame(0)
        if i%100==0: out.append('%016x'%L.tas_hash())
    print(fast,out[:4],out[-1])
mode(1); load(START); t=time.time(); run([0]*3000); print('fps fast',3000/(time.time()-t))
s=save(); t=time.time()
for i in range(1000): load(s)
print('load us',(time.time()-t)*1000)
mode(0); t=time.time(); run([0]*2000); print('fps full',2000/(time.time()-t))
png('/tmp/h/a.png',shot())
E
/tmp/venv/bin/python t1.py; sed -n 1,20p /tmp/refh.txt
```

<details><summary>Result</summary>

```text
100 5c912c5d0205d2e4
200 d34f75099a83f99b
300 e542056032506bd1
400 05cf0cc32a3320f5
500 38bf137b580bd23d
/bin/bash: line 22:  2797 Segmentation fault         /tmp/venv/bin/python t1.py
100 5c912c5d0205d2e4
200 d34f75099a83f99b
300 e542056032506bd1
400 05cf0cc32a3320f5
500 38bf137b580bd23d
600 35c0f7ea0c782e82
700 cc0b103cd99ca736
800 7aa89d392faf1891
900 d6b8ab95cc5e5c90
[10 lines of game data left out]
2000 b8e2213da57c8ae7
Shell cwd was reset to /w/project
```

</details>

**05:06 Runs Bash**

```sh
cd /tmp/h && /tmp/venv/bin/python -X faulthandler -u t1.py 2>&1 | head -20; which gdb; cat > t.c <<'E'
#include <stdio.h>
int tas_init(const char*,int); void tas_frame(int); unsigned long tas_hash(void); void tas_mode(int);
int main(){ printf("%d\n",tas_init("/w/rom/addams.bin",0)); fflush(stdout); tas_mode(1); tas_frame(128); for(int i=2;i<=300;i++){tas_frame(0); if(i%100==0) printf("%016lx\n",tas_hash());} }
E
gcc -g t.c -o t ./libtas.so && ./t
```

<details><summary>Result</summary>

```text
state 175777
Fatal Python error: Segmentation fault

Current thread 0x00007574a0bb31c0 [python] (most recent call first):
  File "/w/project/harness/tas.py", line 37 in load
  File "/tmp/h/t1.py", line 6 in <module>

Current thread's C stack trace (most recent call first):
  Binary file "/tmp/venv/bin/python", at _Py_DumpStack+0x4a [0x47728a]
  Binary file "/tmp/venv/bin/python" [0x5044d7]
  Binary file "/usr/lib/x86_64-linux-gnu/libc.so.6", at +0x45d10 [0x7574a0845d10]
  Binary file "/usr/lib/x86_64-linux-gnu/libc.so.6", at +0x197d46 [0x7574a0997d46]
  Binary file "/tmp/h/libtas.so", at tas_load+0x4a [0x757469aa725a]
  Binary file "/usr/lib/x86_64-linux-gnu/libffi.so.8", at +0xa056 [0x7574a0763056]
  Binary file "/usr/lib/x86_64-linux-gnu/libffi.so.8", at +0x5d16 [0x7574a075ed16]
  Binary file "/usr/lib/x86_64-linux-gnu/libffi.so.8", at ffi_call+0x12e [0x7574a07617ae]
  Binary file "/usr/lib/python3.14/lib-dynload/_ctypes.cpython-314-x86_64-linux-gnu.so", at +0x1682b [0x7574a078082b]
  Binary file "/usr/lib/python3.14/lib-dynload/_ctypes.cpython-314-x86_64-linux-gnu.so", at +0x173cd [0x7574a07813cd]
  Binary file "/tmp/venv/bin/python", at _PyObject_MakeTpCall+0x36c [0x52f70c]
  Binary file "/tmp/venv/bin/python", at _PyEval_EvalFrameDefault+0x36bf [0x55048f]
1
5c912c5d0205d2e4
d34f75099a83f99b
e542056032506bd1
Shell cwd was reset to /w/project
```

</details>

**05:06 Runs Bash**

```sh
cd /tmp/h && python3 - <<'E'
p='/w/project/harness/tas.py'; s=open(p).read()
s=s.replace("""    out = []
    for a, n, s in sorted""","""    sec = [l.replace('[ ', '[').split() for l in subprocess.run(['readelf', '-SW', LIB], capture_output=True, text=True).stdout.splitlines()]
    rng = [(int(p[3], 16), int(p[3], 16) + int(p[5], 16)) for p in sec if len(p) > 6 and p[1] in ('.data', '.bss')]
    out = []
    for a, n, s in sorted""").replace("        if SKIP.match(s): continue","        if SKIP.match(s) or not any(lo <= a < hi for lo, hi in rng): continue")
open(p,'w').write(s)
E
/tmp/venv/bin/python t1.py; /tmp/venv/bin/python - <<'E'
import sys; sys.path.insert(0,'/w/project/harness')
import tas,re
print(sorted([(n,s) for a,n,s in tas.SYMS if not tas.SKIP.match(s)])[-15:])
E
```

<details><summary>Result</summary>

```text
state 174497
0 ['5c912c5d0205d2e4', 'd34f75099a83f99b', 'e542056032506bd1', '05cf0cc32a3320f5'] b8e2213da57c8ae7
1 ['5c912c5d0205d2e4', 'd34f75099a83f99b', 'e542056032506bd1', '05cf0cc32a3320f5'] b8e2213da57c8ae7
fps fast 8203.097680325336
load us 5.310297012329102
fps full 3338.3123165165634
[(256, 'SZ'), (272, 'port_1.2'), (304, 'port_2.3'), (512, 'pixel'), (512, 'z80_readmap'), (512, 'z80_writemap'), (1024, 'sat'), (2048, 'bg_name_dirty'), (3576, 'ym2612'), (4096, 'bg_name_list'), (4096, 'zbank_memory_map'), (8192, 'zram'), (10744, 'm68k'), (65536, 'vram'), (65536, 'work_ram')]
Shell cwd was reset to /w/project
```

</details>

**05:06 Runs Bash**

```sh
cd /tmp/h && date && cat > sheet.py <<'E'
import sys; sys.path.insert(0,'/w/project/harness')
from tas import *
from PIL import Image, ImageDraw
def sheet(path, seq, every, cols=6, scale=1, start=None, frm=0):
    """seq: list of masks; draws a contact sheet"""
    if start is None: load(START)
    else: load(start)
    mode(0); ims=[]
    for i,b in enumerate(seq):
        frame(b)
        if (i+1)%every==0: ims.append((frm+i+1,shot()))
    mode(1)
    w=max(im.shape[1] for _,im in ims); h=max(im.shape[0] for _,im in ims)+10
    W=Image.new('RGB',(cols*w,h*((len(ims)+cols-1)//cols)))
    d=ImageDraw.Draw(W)
    for k,(f,im) in enumerate(ims):
        x=k%cols*w; y=k//cols*h
        W.paste(Image.fromarray(im),(x,y+10)); d.text((x+2,y-1),str(f),fill=(255,255,0))
    W.save(path)
if __name__=='__main__':
    sheet('/tmp/h/s.png',[0]*2400,100)
E
/tmp/venv/bin/python sheet.py
```

**05:06 Runs Read**

```text
{
 "file_path": "/tmp/h/s.png"
}
```

<details><summary>Result</summary>

```text
Fri Dec 25 22:06:38 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**05:06 Opus thinks**

> The harness matches the referee's RAM hash up to frame 2000 and runs at about 8,200 frames per second per thread. I'm now working out which intro screens can be skipped and how to start a new game.

**05:06 Runs Bash**

```sh
cd /tmp/h && cat > s2.py <<'E'
from sheet import *
# mash start/A/B/C alternately to see how fast the intro goes
seq=[]
for i in range(1800): seq.append(mask('S') if i%4<2 else 0)
sheet('/tmp/h/s.png',seq,60,cols=6)
E
/tmp/venv/bin/python s2.py
```

**05:06 Runs Read**

```text
{
 "file_path": "/tmp/h/s.png"
}
```

<details><summary>Result</summary>

```text
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**05:07 Runs Agent**

```text
{
 "description": "Build live page and film",
 "subagent_type": "general-purpose",
 "prompt": "You own the web page for a project: a tool-assisted speedrun (TAS) of The Addams Family (Sega Mega Drive, USA/Europe ROM) being made right now by me (your parent). I do the reverse engineering, the search and the run; you do the page, its server, and the scripts that render media. Work started at 2026-12-25 22:03:29 MST (UTC-7); hard stop 6 h later. The page must have a true first vers…

ALL of this lives in /w/project (the turn-in folder; never put ROM data, memory dumps, save states in it). Scratch goes in /tmp/page. Max 200 MB total, no file over 50 MB, no node_modules. No comments from anyone: make the design calls yourself.

THE LIVE PAGE (port 8700, listen on 127.0.0.1; the owner has it open now and is filming it at 1920x1080). It must show:
- Where the run is now: best confirmed time, how long we've worked, what's being tried at this moment.
- The route: the whole path through the house as we know it, room by room, with what is done / being worked on / still ahead, and the time each part takes. Show how it changes when a shortcut is found.
- What it just did: fresh pictures from the game, straight from the harness, with where and when in the run they are. While a search is running, they keep coming.
- The search: frames per second played, how many attempts, what they won.
- How the time fell: every confirmed run and what made it faster.
- The best run so far, to play back from start to finish.
It updates by itself (poll the JSON), everything on it is real, written by the harness. When nothing is running, it says so. No invented numbers, no placeholders, no fake data, ever: a section with no data yet should say plainly that there's none yet or not be there. It's going to be on camera: design it for THIS game and THIS job, at home on 1920x1080, readable in a video, the game's pixels scale…

THE FINISHED PAGE: after I'm done the same page is opened from `./run --port <n>` as the finished story: final time, route, how the time fell, the whole run to play. By then no ROM, no emulator, no harness, no internet: just committed plain files served over GET. `./build` (executable, run once from a clean checkout) and `./run --port <n>` (executable; serves http://127.0.0.1:<n>/ until stopped, m…

THE FILM: http://127.0.0.1:<n>/?film=1 is opened in a fresh 1920x1080 desktop Chrome window and recorded for 60 seconds WITH SOUND. Nobody touches it: it has to start by itself, sound included (try unmuted autoplay; have a fallback if the browser blocks it, e.g. start muted and unmute as soon as allowed, WebAudio resume attempts), and show the run at its best: mostly the game being beaten, large o…

THE HARNESS you can use: /w/project/harness/tas.py (python: run with /tmp/venv/bin/python, has numpy + pillow; add packages with `uv pip install --python /tmp/venv/bin/python ...`). `import sys; sys.path.insert(0,'/w/project/harness'); from tas import *` then load(START); mode(0)=full emulation with picture and sound (~3300 fps), mode(1)=fast, no picture; frame(mask); shot() -> HxWx3 numpy; L.tas_…

DATA CONTRACT. Everything the page reads is static files under /w/project/site/ (page at site/index.html, data at site/data/*.json, pictures at site/data/shots/, media at site/media/). You write /w/project/harness/live.py, a small module + CLI I call from my search programs, with atomic writes (tmp + rename) and file locking, since several processes write at once:
- status(state, trying)  -> status.json {state:'searching'|'studying'|'idle'|'done', trying, startedAt, updatedAt}. The page computes worked time from startedAt (live) unless state is 'done' (then finishedAt).
- run_confirmed(frame, what, movie_path) -> append to runs.json {frame, seconds, workedSeconds, what, movie}; copies movie under site/data/runs/.
- route(rooms, note=None): rooms = [{id, name, status:'done'|'working'|'ahead', frames|null, start|null, note, shot|null}]; route.json keeps the current route plus a history of earlier routes (with time and note) so the page can show how it changed.
- shot(rgb_array_or_png, frame, room, what): saves a PNG in site/data/shots/, prunes to the latest ~60, updates shots.json.
- search_begin(name, goal) / search_tick(name, attempts_delta, frames_delta, best=None, fps computed over a recent window) / search_end(name, won): search.json with totals and a list of searches. Must be cheap enough to call twice a second from each of 6 worker processes, and must not lie: when no tick came for ~15 s, the page shows the search as not running.
Also CLI: `python live.py status searching \"trying the wall clip\"` etc.
And /w/project/harness/render.py <movie> [--out site/media/run.mp4]: plays the movie in full mode from power-on until the ending (+ a given tail) and writes: the video with sound (H.264 yuv420p or yuv444p only if desktop Chrome plays it in hardware/software reliably, nearest-neighbour upscaled 4x so chroma subsampling doesn't smear pi
…
```

<details><summary>Result</summary>

```text
Async agent launched successfully. (This tool result is internal metadata — never quote or paste any part of it, including the agentId below, into a user-facing reply.)
agentId: aac22b7da9c9b1ffe (internal ID - do not mention to user. Use SendMessage with to: 'aac22b7da9c9b1ffe', summary: '<5-10 word recap>' to continue this agent.)
The agent is working in the background. You will be notified automatically when it completes. You know nothing about its results until that notification arrives — do not report, assume, or predict them; continue other work or respond to the user in the meantime.
Do not duplicate this agent's work — avoid working with the same files or topics it is using.
output_file: /tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/aac22b7da9c9b1ffe.output
Do NOT Read or tail this file via the shell tool — it is the full subagent JSONL transcript and reading it will overflow your context. If the user asks for progress, say the agent is still running; you'll get a completion notification.
```

</details>

**05:07 Runs Bash**

```sh
cd /tmp/h && xxd -s 0x100 -l 0x100 /w/rom/addams.bin; xxd -l 0x100 /w/rom/addams.bin | head; pip list 2>/dev/null | head; uv pip install --python /tmp/venv/bin/python capstone 2>&1 | tail -1
```

<details><summary>Result</summary>

```text
[10 lines of game data left out]
000001a0: 0000 0000 000f ffff 00ff 0000 00ff ffff  ................
000001b0: 2020 2020 2020 2020 2020 2020 2020 2020                  
000001c0: 2020 2020 2020 2020 2020 2020 2020 2020                  
000001d0: 2020 2020 2020 2020 2020 2020 2020 2020                  
000001e0: 2020 2020 2020 2020 2020 2020 2020 2020                  
000001f0: 5545 2020 2020 2020 2020 2020 2020 2020  UE              
[1 line of game data left out]
00000010: 0000 0000 0000 0000 0000 0000 0000 0000  ................
00000020: 0000 0000 0000 0000 0000 0000 0000 0000  ................
00000030: 0000 0000 0000 0000 0000 0000 0000 0000  ................
00000040: 0000 0000 0000 0000 0000 0000 0000 0000  ................
00000050: 0000 0000 0000 0000 0000 0000 0000 0000  ................
00000060: 0000 0000 0000 0000 0000 0000 0000 0000  ................
00000070: 0000 0000 0000 0000 0008 50ae 0000 0000  ..........P.....
00000080: 0000 0000 0000 0000 0000 0000 0000 0000  ................
00000090: 0000 0000 0000 0000 0000 0000 0000 0000  ................
Package                   Version
------------------------- ---------------
attrs                     25.4.0
autocommand               2.2.2
Automat                   25.4.16
babel                     2.17.0
bcrypt                    5.0.0
blinker                   1.9.0
certifi                   2026.1.4
chardet                   5.2.0
 + capstone==5.0.9
Shell cwd was reset to /w/project
```

</details>

**05:07 Runs Bash**

```sh
cd /tmp/h && cat > dis.py <<'E'
"""recursive descent 68k disassembly to /tmp/h/dis.txt"""
import struct,sys
from capstone import *
from capstone.m68k import *
rom=open('/w/rom/addams.bin','rb').read()
md=Cs(CS_ARCH_M68K,CS_MODE_M68K_000); md.detail=False
import re
seen={}; todo=[0x200, struct.unpack('>I',rom[0x78:0x7c])[0]]+[int(a,16) for a in sys.argv[1:]]
xref={}
def tgt(op):
    m=re.search(r'\$([0-9a-f]+)(\.l|\.w)?(\(pc\))?$',op); return int(m.group(1),16) if m else None
while todo:
    pc=todo.pop()
    while pc<len(rom) and pc not in seen and pc%2==0:
        i=next(md.disasm(rom[pc:pc+10],pc,1),None)
        if i is None: break
        seen[pc]=(i.size,i.mnemonic,i.op_str,rom[pc:pc+i.size])
        m=i.mnemonic; op=i.op_str
        if m in('bsr','jsr','bsr.w','bsr.b','bsr.s') or m.startswith('bsr') or m=='jsr':
            t=re.match(r'^\$([0-9a-f]+)(\.l|\.w)?(\(pc\))?$',op)
            if t: a=int(t.group(1),16); xref.setdefault(a,[]).append(pc); todo.append(a)
        elif m.startswith('bra') or m=='jmp':
            t=re.match(r'^\$([0-9a-f]+)(\.l|\.w)?(\(pc\))?$',op)
            if t: a=int(t.group(1),16); xref.setdefault(a,[]).append(pc); todo.append(a)
            break
        elif m.startswith('b') and m[:3] in('bhi','bls','bcc','bcs','bne','beq','bvc','bvs','bpl','bmi','bge','blt','bgt','ble','bhs','blo') or m.startswith('db'):
            t=re.search(r'\$([0-9a-f]+)$',op)
            if t: a=int(t.group(1),16); xref.setdefault(a,[]).append(pc); todo.append(a)
        elif m in('rts','rte','rtr','illegal','stop'): break
        pc+=i.size
if __name__=='__main__':
    with open('/tmp/h/dis.txt','w') as f:
        last=None
        for pc in sorted(seen):
            s,m,o,_=seen[pc]
            if last is not None and pc!=last: f.write('\n')
            if pc in xref: f.write(f'; <- {" ".join("%x"%x for x in xref[pc][:8])}{" +%d"%(len(xref[pc])-8) if len(xref[pc])>8 else ""}\n')
            f.write(f'{pc:06x} {m} {o}\n'); last=pc+s
    print(len(seen),'instructions',sum(v[0] for v in seen.values()),'bytes')
E
/tmp/venv/bin/python dis.py; sed -n 1,140p dis.txt
```

<details><summary>Result (failed)</summary>

```text
Exit code 2
Traceback (most recent call last):
  File "/tmp/h/dis.py", line 3, in <module>
    from capstone import *
  File "/tmp/venv/lib/python3.14/site-packages/capstone/__init__.py", line 354, in <module>
    import inspect
  File "/usr/lib/python3.14/inspect.py", line 149, in <module>
    import dis
  File "/tmp/h/dis.py", line 3, in <module>
    from capstone import *
AttributeError: partially initialized module 'capstone' from '/tmp/venv/lib/python3.14/site-packages/capstone/__init__.py' has no attribute 'Cs' (most likely due to a circular import)
sed: can't read dis.txt: No such file or directory
```

</details>

**05:07 Runs Bash**

```sh
cd /tmp/h && cat > pos.py <<'E'
from sheet import *
load(START)
seq=[mask('S') if i%4<2 else 0 for i in range(440)]
def st(): return ram()
run(seq)
# find when in game: step without start
for i in range(100): frame(0)
s0=save(); png('/tmp/h/a.png',picture())
a=ram(); 
tr=[]
for i in range(40): frame(mask('R')); tr.append(ram())
load(s0)
tl=[]
for i in range(40): frame(mask('L')); tl.append(ram())
load(s0); tn=[]
for i in range(40): frame(0); tn.append(ram())
def w(r,k): return (int(r[k])<<8|int(r[k+1]))
print('words up on R down on L:')
for k in range(0,65536,2):
    v0=w(a,k); r=w(tr[-1],k)-v0; l=w(tl[-1],k)-v0; n=w(tn[-1],k)-v0
    if n==0 and 5<r<400 and -400<l<-5: print(hex(k),v0,r,l, [w(t,k) for t in tr[::4]])
E
/tmp/venv/bin/python pos.py
```

<details><summary>Result (failed)</summary>

```text
Exit code 1
Traceback (most recent call last):
  File "/tmp/h/pos.py", line 1, in <module>
    from sheet import *
  File "/tmp/h/sheet.py", line 2, in <module>
    from tas import *
  File "/w/project/harness/tas.py", line 3, in <module>
    import numpy as np
  File "/tmp/venv/lib/python3.14/site-packages/numpy/__init__.py", line 109, in <module>
    from numpy.__config__ import show_config
  File "/tmp/venv/lib/python3.14/site-packages/numpy/__config__.py", line 4, in <module>
    from numpy._core._multiarray_umath import (
  File "/tmp/venv/lib/python3.14/site-packages/numpy/_core/__init__.py", line 24, in <module>
    from . import multiarray
  File "/tmp/venv/lib/python3.14/site-packages/numpy/_core/multiarray.py", line 11, in <module>
    from . import _multiarray_umath, overrides
  File "/tmp/venv/lib/python3.14/site-packages/numpy/_core/overrides.py", line 4, in <module>
    import inspect
  File "/usr/lib/python3.14/inspect.py", line 171, in <module>
    for k, v in dis.COMPILER_FLAG_NAMES.items():
AttributeError: module 'dis' has no attribute 'COMPILER_FLAG_NAMES' (consider renaming '/tmp/h/dis.py' since it has the same name as the standard library module named 'dis' and prevents importing that standard library module)
```

</details>

**05:07 Opus**

My file `dis.py` shadows Python's own `dis` module, so I'm renaming it.

**05:07 Runs Bash**

```sh
cd /tmp/h && mv dis.py disasm68.py && rm -rf __pycache__ && /tmp/venv/bin/python disasm68.py; sed -n 1,140p dis.txt; /tmp/venv/bin/python pos.py
```

<details><summary>Result</summary>

```text
10212 instructions 44054 bytes
[60 lines of game data left out]

; <- 28c
[2 lines of game data left out]

; <- 7e500 7faa8
[2 lines of game data left out]

; <- 7893e
043356 move.w sr, -(a7)
[28 lines of game data left out]

; <- 85cc0 82036 cbf98 7bb7a 7e618
[29 lines of game data left out]

; <- 8528a 852a2
[8 lines of game data left out]
words up on R down on L:
0x8042 440 68 -76 [440, 440, 446, 454, 462, 470, 478, 486, 494, 502]
0xc5b4 440 68 -76 [440, 440, 446, 454, 462, 470, 478, 486, 494, 502]
0xd97e 641 56 -289 [641, 641, 641, 640, 641, 640, 641, 692, 693, 696]
0xd980 643 56 -289 [643, 643, 643, 642, 643, 642, 643, 694, 695, 698]
0xda30 35054 16 -20 [35054, 35054, 35054, 35056, 35058, 35060, 35062, 35064, 35066, 35068]
0xdcf2 18924 16 -20 [18924, 18924, 18924, 18926, 18928, 18930, 18932, 18934, 18936, 18938]
0xdcf8 19054 16 -20 [19054, 19054, 19054, 19056, 19058, 19060, 19062, 19064, 19066, 19068]
0xdcfe 18862 16 -20 [18862, 18862, 18862, 18864, 18866, 18868, 18870, 18872, 18874, 18876]
0xdd04 18608 16 -20 [18608, 18608, 18608, 18610, 18612, 18614, 18616, 18618, 18620, 18622]
0xdd0a 18480 16 -20 [18480, 18480, 18480, 18482, 18484, 18486, 18488, 18490, 18492, 18494]
0xdd10 18606 16 -20 [18606, 18606, 18606, 18608, 18610, 18612, 18614, 18616, 18618, 18620]
0xdd16 18478 16 -20 [18478, 18478, 18478, 18480, 18482, 18484, 18486, 18488, 18490, 18492]
0xdd1c 18668 16 -20 [18668, 18668, 18668, 18670, 18672, 18674, 18676, 18678, 18680, 18682]
0xdd22 18540 16 -20 [18540, 18540, 18540, 18542, 18544, 18546, 18548, 18550, 18552, 18554]
0xdd28 18538 16 -20 [18538, 18538, 18538, 18540, 18542, 18544, 18546, 18548, 18550, 18552]
0xdd2e 18542 16 -20 [18542, 18542, 18542, 18544, 18546, 18548, 18550, 18552, 18554, 18556]
0xf1d2 8632 64 -80 [8632, 8632, 8632, 8640, 8648, 8656, 8664, 8672, 8680, 8688]
Shell cwd was reset to /w/project
```

</details>

**05:07 Runs Bash**

```sh
cd /tmp/h && cat > pos2.py <<'E'
from sheet import *
load(START)
run([mask('S') if i%4<2 else 0 for i in range(440)]); run([0]*100)
s0=save()
a=ram()
print('8000..', ' '.join('%04x'%r16(0x8000+i) for i in range(0,0x100,2)))
def track(keys,n,addrs):
    load(s0)
    for i in range(n):
        frame(keys(i)); print(i,' '.join('%5d'%s16(k) for k in addrs))
ks=[0x8040,0x8042,0x8044,0x8046,0x8048,0x804a,0x804c,0x804e]
for i in range(60):
    frame(mask('RB') if i<20 else mask('R'))
    if i%2==0: print(i,' '.join('%04x'%r16(k) for k in range(0x8000,0x8060,2)))
E
/tmp/venv/bin/python pos2.py; grep -c "ff80" dis.txt; grep -o '\$ff80[0-9a-f]*' dis.txt | sort | uniq -c | sort -rn | head -60
```

<details><summary>Result</summary>

```text
8000.. [game data left out]
[30 lines of game data left out]
292
     52 $ff8046
     49 $ff8042
     48 $ff8044
     37 $ff8048
     25 $ff801e
     20 $ff8020
     18 $ff8050
     11 $ff804a
      6 $ff8070
      5 $ff80d0
      4 $ff804e
      3 $ff80b0
      3 $ff804c
      2 $ff8090
      2 $ff8054
      2 $ff80
      1 $ff8096
      1 $ff8094
      1 $ff8092
      1 $ff804f
      1 $ff804d
Shell cwd was reset to /w/project
```

</details>

**05:07 Runs Bash**

```sh
cd /tmp/h && grep -n '\$ff8046\|\$ff8042\|\$ff8044\|\$ff8048\|\$ff801e\|\$ff804a' dis.txt | awk -F: '{print $1": "$2}' | cut -c1-90 | awk '{print}' | head -260 | column -c 240 | head -150
```

<details><summary>Result</summary>

```text
[45 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:07 Runs Bash**

```sh
cd /tmp/h && sed -n 1090,1240p dis.txt | cut -c1-80 | paste -sd'\n' | awk '{printf "%s\n",$0}' | sed 's/^0//' | head -160; echo ------; sed -n 2255,2640p dis.txt | sed 's/^0//'
```

<details><summary>Result</summary>

```text
[351 lines of game data left out]

; <- cbf8a
[2 lines of game data left out]

; <- 7b9e8
[14 lines of game data left out]

; <- 85cb6 7ba2e
[85 lines of game data left out]

; <- 7baca 7bace
[78 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:07 Runs Bash**

```sh
cd /tmp/h && sed -n 1000,1092p dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'; echo -----; sed -n 1238,1330p dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'
```

<details><summary>Result</summary>

```text
[27 lines of game data left out]

; <- 851c2
[79 lines of game data left out]

; <- 78be0
[77 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:07 Runs Bash**

```sh
cd /tmp/h && sed -n 2620,3300p dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'
```

<details><summary>Result</summary>

```text
[83 lines of game data left out]
; <- 7c124
7c12a lea -$3c(a1), a1
[82 lines of game data left out]

; <- 78b0a
[99 lines of game data left out]

; <- 78b38 84534 84440 7bf68 78d2a 78e04 78e68 86432 +3
[296 lines of game data left out]

; <- 84444 7bf6e 7c408
[101 lines of game data left out]

; <- 7c02a
[10 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:07 Runs Bash**

```sh
cd /tmp/h && sed -n 3300,3840p dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'
```

<details><summary>Result</summary>

```text
[90 lines of game data left out]

; <- 7c0fa
[363 lines of game data left out]

; <- 8680a 7ddfc
[51 lines of game data left out]

; <- 8454c 8445a
[31 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:07 Runs Bash**

```sh
cd /tmp/h && sed -n 3840,4480p dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'
```

<details><summary>Result</summary>

```text
[389 lines of game data left out]

; <- 7dbf0
[60 lines of game data left out]
; <- 7e7ae
7e7b8 move.b -$4(a0), d0
[113 lines of game data left out]
; <- 7e980
7e986 lea -$3c(a1), a1
[72 lines of game data left out]
; <- 7eaa8
Shell cwd was reset to /w/project
```

</details>

**05:08 Opus thinks**

> I've mapped most of the player engine, covering position, speed, collision, and doors. Next I'm reading the wall-ejection code a clip would rely on.

**05:08 Runs Bash**

```sh
cd /tmp/h && sed -n 4480,5010p dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'
```

<details><summary>Result</summary>

```text
; <- 7eaa8
[162 lines of game data left out]

; <- 7ec88
[365 lines of game data left out]
; <- 7df52
Shell cwd was reset to /w/project
```

</details>

**05:08 Runs Bash**

```sh
cd /tmp/h && sed -n 5200,5740p dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'
```

<details><summary>Result</summary>

```text
[127 lines of game data left out]

; <- 7e774 7e77e
[3 lines of game data left out]
; <- 7f7ae
7f7b2 move.b -$4(a0), d0
[406 lines of game data left out]
; <- 7fd8a 7fd90
Shell cwd was reset to /w/project
```

</details>

**05:08 Runs Bash**

```sh
cd /tmp/h && cat >> /w/project/harness/tas.c <<'E'
/* pokes are for looking around only: no movie is ever made from a poked state */
void tas_w8(uint32_t a, int v) { work_ram[(a & 0xffff) ^ 1] = v; }
void tas_w16(uint32_t a, int v) { tas_w8(a, v >> 8); tas_w8(a + 1, v & 255); }
E
cat >> /w/project/harness/tas.py <<'E'
L.tas_w8.argtypes = L.tas_w16.argtypes = [ctypes.c_uint32, ctypes.c_int]
def w8(a, v): L.tas_w8(a, v)
def w16(a, v): L.tas_w16(a, v)
E
TASONLY=1 /w/project/harness/build.sh /tmp/h/src /tmp/h
cat > rooms.py <<'E'
from sheet import *
import pickle
load(START); run([mask('S') if i%4<2 else 0 for i in range(440)]); run([0]*60)
print('area',r16(0x819c),'room',r16(0x819e),'door',r16(0xc5ac), 'dims',[r16(k) for k in range(0x8190,0x81a8,2)],'exits',[hex(r8(0x81a8+i)) for i in range(16)])
s0=save(); R={}
for a in range(16):
    for r in range(16):
        load(s0)
        w16(0x819c,a); w16(0x819e,r); w16(0xc5ac,0); w16(0xc650,99); w16(0xc61a,2); w16(0x001c,1)
        ok=False
        for i in range(400):
            frame(0)
            if i>20 and r16(0x001c)==0 and r16(0xc61a)==0 and r16(0xc5d2)==0:
                ok=True; break
        run([0]*8)
        m=ram(); w=r16(0x8190)
        R[a,r]=dict(ok=ok,n=i,dims=[r16(k) for k in range(0x8190,0x81a8,2)],exits=[r8(0x81a8+i) for i in range(16)],ram=m,x=r16(0x8042),y=r16(0x8044),cx=s16(0xc626),cy=s16(0xc628),area=r16(0x819c),room=r16(0x819e),pic=picture() if ok else None)
        print(a,r,ok,i,R[a,r]['dims'],[hex(e) for e in R[a,r]['exits'][:8]],R[a,r]['x'],R[a,r]['y'],R[a,r]['cx'],R[a,r]['cy'])
pickle.dump(R,open('/tmp/h/rooms.pkl','wb'))
E
/tmp/venv/bin/python rooms.py
```

<details><summary>Result</summary>

```text
<persisted-output>
Output too large (32.1KB). Full output saved to: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tool-results/bwv6yutp2.txt

Preview (first 2KB):
area 1 room 0 door 0 dims [100, 40, 1, 83, 0, 26, 1, 0, 0, 1, 0, 0] exits ['0x12', '0x15', '0x0', '0x0', '0x80', '0x0', '0x0', '0x0', '0x23', '0x0', '0x0', '0x0', '0x5b', '0x6', '0x1a', '0x2b']
0 0 True 90 [25, 29, 0, 9, 0, 15, 0, 0, 0, 0, 0, 0] ['0x10', '0x20', '0x30', '0x66', '0x50', '0x60', '0x70', '0x8'] 72 144 112 96
0 1 True 87 [43, 19, 0, 27, 0, 5, 0, 1, 1, 0, 0, 0] ['0x2', '0x3', '0x6', '0x5', '0x4', '0x0', '0x8', '0x0'] 0 80 40 160
0 2 True 87 [16, 31, 0, 0, 0, 17, 0, 2, 2, 0, 0, 0] ['0x1', '0x1', '0x1', '0x1', '0x1', '0x1', '0x1', '0x1'] 0 272 40 160
0 3 True 87 [29, 23, 0, 13, 0, 9, 0, 3, 3, 0, 0, 0] ['0x1', '0x1', '0x1', '0x1', '0x1', '0x1', '0x1', '0x1'] 0 0 -8 -16
0 4 True 85 [16, 14, 0, 0, 0, 0, 0, 4, 4, 0, 0, 0] ['0x1', '0x1', '0x1', '0x1', '0x1', '0x1', '0x1', '0x1'] 0 0 -8 -16
0 5 True 87 [23, 16, 0, 7, 0, 2, 0, 5, 5, 0, 0, 0] ['0x1', '0x1', '0x1', '0x1', '0x1', '0x1', '0x1', '0x1'] 0 0 -8 -16
0 6 True 86 [16, 14, 0, 0, 0, 0, 0, 6, 6, 0, 0, 0] ['0x7', '0x1', '0x1', '0x1', '0x1', '0x1', '0x1', '0x1'] 0 0 168 64
0 7 True 87 [63, 14, 0, 47, 0, 0, 0, 7, 7, 0, 0, 0] ['0x6', '0x1', '0x1', '0x1', '0x1', '0x1', '0x1', '0x1'] 0 0 40 96
0 8 True 86 [16, 14, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0] ['0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x1', '0x0'] 0 0 -8 -16
0 9 True 96 [7, 84, 4, 2, 3, 70, 0, 9, 9, 0, 0, 0] ['0x2', '0x1', '0x3', '0x11', '0x4', '0x22', '0x5', '0x32'] 64 48 24 26
0 10 True 96 [7, 84, 4, 2, 3, 70, 0, 10, 10, 0, 0, 0] ['0x2', '0x1', '0x3', '0x11', '0x4', '0x22', '0x5', '0x32'] 64 48 24 26
0 11 True 96 [7, 84, 4, 2, 3, 70, 0, 11, 11, 0, 0, 0] ['0x2', '0x1', '0x3', '0x11', '0x4', '0x22', '0x5', '0x32'] 64 48 24 26
0 12 True 96 [7, 84, 4, 2, 3, 70, 0, 12, 12, 0, 0, 0] ['0x2', '0x1', '0x3', '0x11', '0x4', '0x22', '0x5', '0x32'] 64 48 24 26
0 13 True 96 [7, 84, 4, 2, 3, 70, 0, 13, 13, 0, 0, 0] ['0x2', '0x1', '0x3', '0x11', '0x4', '0x22', '0x5', '0x32'] 64 48 24 26
...
</persisted-output>
Shell cwd was reset to /w/project
```

</details>

**05:08 Runs Bash**

```sh
cd /tmp/h && cat > roomsheet.py <<'E'
import pickle,sys; sys.path.insert(0,'/w/project/harness')
import numpy as np
from PIL import Image, ImageDraw
R=pickle.load(open('/tmp/h/rooms.pkl','rb'))
seen={}; L=[]
for k,v in R.items():
    if not v['ok']: print(k,'not ok'); continue
    w,h=v['dims'][:2]
    if w>400 or h>300: print(k,'dims',w,h); continue
    key=v['ram'][0x91c0:0x91c0+w*h+40].tobytes()
    if key in seen: continue
    seen[key]=k; L.append(k)
print(len(L),L)
for s in range(0,len(L),40):
    W=Image.new('RGB',(8*256,5*236)); d=ImageDraw.Draw(W)
    for i,k in enumerate(L[s:s+40]):
        x=i%8*256; y=i//8*236
        W.paste(Image.fromarray(R[k]['pic']),(x,y+12)); d.text((x+2,y),f"{k[0]:x}.{k[1]:x} {R[k]['dims'][:2]} ex {' '.join('%02x'%e for e in R[k]['exits'][:8])}",fill=(255,255,0))
    W.save(f'/tmp/h/rooms{s//40}.png')
E
/tmp/venv/bin/python roomsheet.py
```

<details><summary>Result</summary>

```text
(0, 14) dims 8200 0
(0, 15) dims 8192 0
(1, 15) not ok
(2, 1) not ok
(4, 12) not ok
(4, 14) dims 8200 0
(5, 14) not ok
(5, 15) not ok
(6, 5) not ok
(6, 7) not ok
(6, 8) not ok
(6, 9) not ok
(6, 10) not ok
(6, 11) not ok
(6, 12) not ok
(6, 13) not ok
(6, 14) not ok
(6, 15) not ok
(8, 6) not ok
(8, 7) not ok
(8, 9) not ok
(8, 10) not ok
(8, 11) not ok
(8, 12) not ok
(8, 13) not ok
(8, 14) not ok
(10, 13) dims 8192 0
(10, 14) dims 8192 0
(10, 15) dims 8192 0
(11, 14) not ok
(11, 15) not ok
(12, 7) not ok
(12, 11) not ok
(12, 12) not ok
(12, 13) not ok
(12, 14) not ok
(12, 15) not ok
(13, 10) not ok
(15, 1) not ok
(15, 2) not ok
… 14 more lines
```

</details>

**05:08 Runs Read**

```text
{
 "file_path": "/tmp/h/rooms0.png"
}
```

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**05:08 Runs Read**

```text
{
 "file_path": "/tmp/h/rooms3.png"
}
```

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**05:08 Runs Read**

```text
{
 "file_path": "/tmp/h/rooms4.png"
}
```

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**05:08 Opus**

The room table shows the whole final stretch: caves (c.x), then the Gondola, Addams' Vault, the Treasury and the Nasty Judge (e.2). Next I'm looking at area 4, the music room and chain rooms.

**05:08 Runs Read**

```text
{
 "file_path": "/tmp/h/rooms1.png"
}
```

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**05:08 Runs Read**

```text
{
 "file_path": "/tmp/h/rooms2.png"
}
```

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**05:08 Runs Bash**

```sh
cd /tmp/h && cat > maps.py <<'E'
import pickle,sys
import numpy as np
R=pickle.load(open('/tmp/h/rooms.pkl','rb'))
def show(a,r,x0=0,x1=None,y0=0,y1=None,types=False):
    v=R[a,r]; m=v['ram']; w,h=v['dims'][:2]
    print(f"== {a:x}.{r:x} {w}x{h} exits {[f'{e:02x}' for e in v['exits'][:8]]} spawn {v['x']},{v['y']} c {v['cx']},{v['cy']} dims {v['dims']}")
    x1=min(x1 or w,w); y1=min(y1 or h,h)
    print('     '+''.join(f'{x:3d}' for x in range(x0,x1)))
    for y in range(y0,y1):
        row=m[0x91c2+y*w+x0:0x91c2+y*w+x1]
        print(f'{y:3d}: '+''.join(' ..' if (t==0) else f' {(m[0xc336+t] if types else t):02x}' for t in row))
if __name__=='__main__':
    for s in sys.argv[1:]:
        p=s.split(':'); a,r=p[0].split('.'); q=[int(z) if z else None for z in p[1].split(',')] if len(p)>1 and p[1] else [0,None,0,None]
        show(int(a,16),int(r,16),*q)
E
/tmp/venv/bin/python - <<'E'
import pickle
R=pickle.load(open('/tmp/h/rooms.pkl','rb')); m=R[0,0]['ram']
T={}
for t in range(256): T.setdefault(int(m[0xc336+t]),[]).append('%02x'%t)
for k in sorted(T): print('%02x'%k,' '.join(T[k])[:200])
E
```

<details><summary>Result</summary>

```text
[3 lines of game data left out]
05 17
06 16
08 58
09 59
0a 5f
0b 5a
0c 31
0e 83
0f 84
80 34 4e
81 35 4f
82 36 50
83 37 51
84 38 52
85 39 53
90 3b
91 3c
92 3d
93 3e
94 41
95 42
Shell cwd was reset to /w/project
```

</details>

**05:08 Runs Bash**

```sh
cd /tmp/h && /tmp/venv/bin/python maps.py 1.0:0,60,14,40 0.0 6.6 4.0
```

<details><summary>Result</summary>

```text
== 1.0 100x40 exits ['12', '15', '00', '00', '80', '00', '00', '00'] spawn 440,416 c 112,128 dims [100, 40, 1, 83, 0, 26, 1, 0, 0, 1, 0, 0]
[1 line of game data left out]
 14:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 28 28 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 29 29 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 15:  .. .. .. .. .. .. bb .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 30 30 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 30 30 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 16:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 17:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. bf .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. bf .. .. .. .. ..
 18:  .. .. .. .. .. .. .. .. .. bb .. .. .. .. .. .. 70 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 70 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 70 .. .. .. .. .. .. .. ..
 19:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 30 30 30 30 30 30 30 30 30 30 30 30 30 30 30 30 .. .. .. .. .. 30 30 30 30 30 36 37 30 30 30 30 30 30 30 30 .. .. .. .. .. .. .. ..
[22 lines of game data left out]
  0:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  1:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  2:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  3:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  4:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  5:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  6:  .. .. .. .. .. .. .. .. .. .. .. 1e .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  7:  .. .. .. .. .. .. .. .. .. 31 30 30 30 31 .. .. .. .. .. .. .. .. .. 3a 3a
  8:  .. .. .. .. .. .. .. .. 31 .. .. .. .. .. 31 .. .. .. .. .. .. .. .. 3a 3a
  9:  .. .. .. .. .. .. .. 31 .. .. .. .. .. .. .. 31 .. .. .. .. .. .. .. 3a 3a
[8 lines of game data left out]
 18:  .. .. .. .. .. .. .. .. 31 .. .. .. .. .. 31 .. .. .. .. .. .. .. .. 3a 3a
 19:  .. .. .. .. .. .. .. 31 .. .. .. .. .. .. .. 31 .. .. .. .. .. .. .. 3a 3a
[11 lines of game data left out]
  0:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  1:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  2:  3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  3:  3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  4:  3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  5:  3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  6:  3a 3a .. .. .. .. .. .. .. .. .. .. .. 93 .. .. .. .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  7:  3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 5e .. .. .. .. .. 3a 3a 3a 3a
  8:  3a 3a .. 30 30 30 .. .. .. .. .. .. .. .. .. .. .. .. .. 5e .. .. .. .. .. 3a 3a 3a 3a
  9:  3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 5e .. .. .. .. .. 3a 3a 3a 3a
 10:  3a 3a .. .. 18 .. .. .. .. .. .. .. .. .. .. .. .. .. .. 5e .. .. 1c .. .. 3a 3a 3a 3a
 11:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
 12:  3a 3a 3a 3a 3a 3a 3a 
… 13 more lines
```

</details>

**05:09 Runs Bash**

```sh
cd /tmp/h && sed -n 5010,5200p dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'; sed -n 5740,6260p dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'; grep -n 'ffa5dc' dis.txt
```

<details><summary>Result</summary>

```text
; <- 7df52
[307 lines of game data left out]

; <- 7fef2 7b8ae 7b8d4 7bd2e
[171 lines of game data left out]

; <- 7fa58 7fa6a
[240 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:09 Runs Bash**

```sh
cd /tmp/h && cat > graph.py <<'E'
import pickle
R=pickle.load(open('/tmp/h/rooms.pkl','rb'))
seen=set()
for (a,r),v in R.items():
    if not v['ok']: continue
    w,h=v['dims'][:2]; m=v['ram']
    if w*h>12000 or w*h==0: continue
    key=m[0x91c0:0x91c0+w*h].tobytes()
    if key in seen: continue
    seen.add(key)
    t=m[0x91c2:0x91c2+w*h-2]
    ex=[]
    for lo,hi,kind in((0x18,0x20,'up'),(0x20,0x24,'UP'),(0x24,0x28,'walk'),(0x28,0x2a,'down')):
        for c in range(lo,hi):
            k=(t==c).nonzero()[0]
            if len(k): 
                i=c&7 if kind!='down' else c&1
                ex.append(f"{kind}{i}->{v['exits'][i]:02x}@{int(k[0])%w},{int(k[0])//w}{'x%d'%len(k) if len(k)>1 else ''}")
    items=[f"{c:02x}@{int(k)%w},{int(k)//w}" for c in (0x73,0x76,0x78,0x79,0x7a,0x7e,0x7f) for k in (t==c).nonzero()[0] if c in(0x78,0x79,0x7a,0x7e,0x7f)]
    print(f"{a:x}.{r:x} {w}x{h}:",'  '.join(ex),' | ',' '.join(items))
E
/tmp/venv/bin/python graph.py | grep -v '^d\.[b-f]\|^e\.[ef]\|^3\.f'; xxd -s 0x7d836 -l 0xf0 /w/rom/addams.bin; xxd -s 0x7bb6e -l 12 /w/rom/addams.bin; xxd -s 0x7ff9e -l 32 /w/rom/addams.bin
```

<details><summary>Result</summary>

```text
0.0 25x29: up0->10@11,26  up1->20@2,21  up2->30@20,21  up3->66@11,16  up4->50@20,11  up5->60@2,11  up6->70@11,6  up7->08@2,26  |  
0.1 43x19: up0->02@2,16  up1->03@11,11  up2->06@20,6  up3->05@29,11  up4->04@38,16  up6->08@20,16  |  
0.2 16x31: up0->01@2,28  |  
0.3 29x23: up1->01@2,20  |  7e@1,5 7f@1,13
0.4 16x14: up4->01@10,11  |  78@3,5
0.5 23x16: up3->01@3,7x2  |  79@17,4
0.6 16x14: up0->07@10,5  up2->01@3,11  |  
0.7 63x14: up0->06@2,7  up2->01@58,7  |  78@2,3 78@58,3
0.8 16x14: up6->01@2,4  up7->00@2,11  |  
0.9 7x84: up6->05@1,0  up7->32@1,28x3  |  78@1,9 78@3,9 78@5,9 7e@2,10 7e@4,10 7f@1,11 7f@3,11 7f@5,11 7f@4,12 7f@6,12 7f@6,16 7f@1,17 7f@3,17 7f@5,17 7f@0,27 7f@2,30 7f@5,31
1.0 100x40: up3->00@34,35  walk4->80@91,39x2  down0->12@25,14x2  down1->15@42,14x2  |  79@3,25 7a@3,8
1.1 100x40: up3->00@34,35  walk4->81@3,39x2  down0->18@25,14x2  down1->1b@42,14x2  |  79@3,25
1.2 17x14: walk4->13@15,2x3  walk6->10@6,0x2  |  
1.4 17x14: walk5->13@16,1x3  walk7->10@7,0x2  |  
1.5 17x14: walk4->16@16,8x3  walk7->10@7,0x2  |  
1.6 17x14: walk5->16@15,2x3  walk6->10@6,0x2  |  
1.8 17x14: walk4->19@15,9x3  walk6->11@6,0x2  |  
1.9 98x13: walk4->18@97,7x3  walk5->1a@96,8x3  |  79@2,2
1.a 16x14: walk7->11@6,0x2  |  
1.b 16x14: walk7->11@6,0x2  |  
1.c 1x3:   |  
1.e 20x20: up7->14@3,5x2  UP0->14@11,0x10  UP2->14@12,0x5  walk7->14@3,0x7  down0->14@15,5  |  7f@17,3 7f@5,10
2.0 60x48: up1->00@54,44  UP0->83@27,44x2  |  
3.0 255x14: up0->31@250,6  up2->00@2,6  up3->30@2,11  up4->30@250,11  up5->35@234,11  walk6->3d@115,10x2  walk7->3d@115,7x2  down1->3e@43,9x2  |  78@122,7
3.1 17x67: up0->30@2,5  up1->32@2,63  walk4->3c@15,52x3  walk5->3c@15,3x3  |  
3.2 255x14: up0->33@250,9  up1->31@2,7  |  
3.3 17x67: up0->32@2,61  up2->34@10,8  walk4->3b@15,20x3  walk5->3b@15,1x3  |  
3.4 255x14: up0->88@249,9  up2->33@2,5  walk7->3a@62,13x3  |  
3.5 255x14: up0->36@20,4  up1->30@2,7  up2->34@248,10  up3->38@248,4  walk4->39@195,13x2  walk5->39@205,13x2  |  
3.6 255x14: up0->35@7,11  up1->37@249,5  |  
3.7 17x14: walk4->38@15,7x3  |  
3.8 59x34: up3->35@11,31  walk4->37@58,4x3  |  
3.9 16x16: walk4->35@6,15x2  |  
3.a 17x46: walk7->34@6,45x3  |  7e@7,42
3.d 17x14: walk6->30@15,10x2  walk7->30@15,2x2  |  
3.e 16x16: walk5->30@6,15x2  |  78@5,9
4.0 40x39: up1->40@17,20  up2->40@4,23  up4->66@4,35  up5->46@22,33  up6->41@31,5  |  
4.1 40x39: up0->40@6,5  up1->45@33,31  up6->42@22,5  walk7->45@1,38x5  |  
4.2 80x16: up1->43@74,10  up2->41@27,10  up5->47@3,10  walk4->48@73,0x2  walk6->48@29,0  walk7->45@59,15x5  |  
4.3 17x15: up1->42@3,5  walk7->44@12,14x2  |  
… 129 more lines
```

</details>

**05:09 Runs Bash**

```sh
cd /tmp/h && grep -n '^08210\|^08212\|^084912\|^084926\|^0848f8' dis.txt; awk '/^0820a0/,/^082260/' dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g' | head -150; grep -n 'ffa5da' dis.txt; awk '/^0848f8/,/^084976/' dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'
```

<details><summary>Result</summary>

```text
[43 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:09 Runs Bash**

```sh
cd /tmp/h && sed -n 7100,7470p dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'
```

<details><summary>Result</summary>

```text
[14 lines of game data left out]

; <- 789ea
[355 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:10 Opus thinks**

> The Mega Drive version caps speed at 3 px a frame, one short of the 4 the SNES wall clip needs, so I'm checking the Furnace room (9.0) next, since its ceiling hole leads straight to the Chain Room.

**05:10 Runs Bash**

```sh
cd /tmp/h && /tmp/venv/bin/python maps.py 9.0 5.2 5.0; tail -c 1500 /tmp/page/*.log 2>/dev/null; ls /w/project /w/project/site 2>/dev/null; date
```

<details><summary>Result</summary>

```text
== 9.0 17x62 exits ['00', '00', '00', '00', '40', '92', '91', '00'] spawn 0,16 c 112,8 dims [17, 62, 0, 0, 1, 48, 9, 0, 0, 9, 0, 0]
[1 line of game data left out]
  0:  3a 3a 3a 3a 3a 3a 24 24 3a 3a 3a 3a 3a 3a 3a 3a 3a
  1:  3a 3a 3a 3a 3a 3a .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a
  2:  3a 3a 3a 3a 3a 3a .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a
  3:  3a 3a 3a 3a 3a 3a .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a
  4:  3a 3a 3a 3a 3a 3a .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a
  5:  3a 3a .. .. .. .. .. .. .. 95 95 .. 3a 3a 3a 3a 3a
  6:  3a 3a .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a
  7:  3a 3a .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a
  8:  3a 3a 97 .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a
  9:  3a 3a .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a
[8 lines of game data left out]
 18:  3a 3a .. .. .. .. .. .. .. 10 .. .. 3a 3a 3a 3a 3a
 19:  3a 3a .. .. .. .. .. .. .. .. .. .. .. 5e .. 26 3a
[20 lines of game data left out]
 40:  3a 3a 97 .. .. 3d 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
 41:  3a 3a .. .. 3d 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
 42:  3a 3a .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
 43:  3a 3a .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a
 44:  3a 3a 3e .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a
 45:  3a 3a 3a 3e .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a
 46:  3a 3a 3a 3a 3e .. .. .. .. .. .. .. 3a 3a 3a 3a 3a
 47:  3a 3a 3a 3a 3a .. .. .. .. .. .. .. 3a 3a 3a 3a 3a
 48:  3a 3a .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a
 49:  3a 3a 97 .. .. .. .. .. .. .. .. 96 3a 3a 3a 3a 3a
 50:  3a 3a .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a
 51:  3a 3a 5f .. .. 5f .. .. 5f .. .. 5f 3a 3a 3a 3a 3a
 52:  3a 3a .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a
 53:  3a 3a .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a
 54:  3a 3a 06 .. .. .. a9 .. .. .. 0a .. 3a 3a 3a 3a 3a
 55:  3a 3a 3a 5e 5e 5e 5e 5e 5e 5e 5e 5e 3a 3a 3a 3a 3a
 56:  3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. 25 3a
 57:  3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. 25 3a
 58:  3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. 25 3a
 59:  3a 3a 06 .. .. .. .. .. .. .. .. .. .. 0a .. 25 3a
 60:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
 61:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a fa
== 5.2 61x30 exits ['90', '00', '00', '00', '5a', '50', '5b', '5b'] spawn 680,144 c 120,96 dims [61, 30, 1, 44, 0, 16, 5, 2, 2, 5, 0, 0]
[2 lines of game data left out]
… 39 more lines
```

</details>

**05:10 Opus thinks**

> The Furnace's ceiling hole does lead to the Chain Room, but it sits 8 tiles above the nearest ledge while a jump only rises about 5. Next I'm checking what opens the Music Room gate and which code moves Gomez without testing for walls.

**05:10 Runs Bash**

```sh
cd /tmp/h && date; grep -n '#\$60006\|#\$5e\b\|#\$90000\|#\$40000\|#\$66\b' dis.txt | head -40; grep -n 'ffc626' dis.txt | awk -F: '{print $2":"$3}' | grep -v 'c626.l, d' | head -60; echo; grep -n 'ffc622\|ffc698' dis.txt | cut -c1-80
```

<details><summary>Result</summary>

```text
Fri Dec 25 22:10:51 MST 2026
[43 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:10 Runs Bash**

```sh
cd /tmp/h && cat > run1.py <<'E'
from sheet import *
# walk into the front door and see where we land
load(START); run([mask('S') if i%4<2 else 0 for i in range(440)]); run([0]*20)
def st(): return f"rm {r16(0x819c):x}.{r16(0x819e):x} x {s16(0x8042)+s16(0xc626)} y {s16(0x8044)+s16(0xc628)} vx {s16(0x8046)} vy {s16(0x8048)} st {r16(0xc612)} jc {s16(0xc69e)} sk {r16(0xc5dc)} max {r16(0xa5dc)} 1c {r16(0x1c)} pc {tas.L.tas_pc():x}"
import tas
print(st())
log=[]
for i in range(300):
    x=s16(0x8042)+s16(0xc626)+16
    k='R' if x<34*16+4 else ('L' if x>34*16+12 else 'U')
    if r16(0x819c)!=1: break
    frame(mask(k)); log.append(k)
print(i,st())
for i in range(200):
    frame(0)
    if r16(0x1c)==0 and r16(0xc5d2)==0: break
print(i,st(),'door',r16(0xc5ac)); png('/tmp/h/a.png',picture())
E
/tmp/venv/bin/python run1.py
```

<details><summary>Result</summary>

```text
rm 1.0 x 552 y 544 vx 0 vy 0 st 0 jc 0 sk 0 max 2 1c 0 pc 8504a
299 rm 1.0 x 539 y 544 vx 2 vy 0 st 0 jc 0 sk 19 max 2 1c 0 pc 8504a
0 rm 1.0 x 540 y 544 vx 1 vy 0 st 0 jc 0 sk 18 max 2 1c 0 pc 8504a door 0
Shell cwd was reset to /w/project
```

</details>

**05:11 Runs Bash**

```sh
cd /tmp/h && cat > run1.py <<'E'
from sheet import *
import tas
load(START); run([mask('S') if i%4<2 else 0 for i in range(440)]); run([0]*20)
def st(): return f"rm {r16(0x819c):x}.{r16(0x819e):x} x {s16(0x8042)+s16(0xc626)} y {s16(0x8044)+s16(0xc628)} vx {s16(0x8046)} vy {s16(0x8048)} st {r16(0xc612)} jc {s16(0xc69e)} sk {r16(0xc5dc)} max {r16(0xa5dc)} 1c {r16(0x1c)} 61a {r16(0xc61a)}"
print(st())
def door(tx,ty,maxn=400):
    n=0
    for i in range(maxn):
        if r16(0xc61a): break
        x=s16(0x8042)+s16(0xc626)+15
        k='R' if x<tx*16 else ('L' if x>tx*16+15 else 'U')
        frame(mask(k)); n+=1
    a=st()
    for j in range(300):
        frame(0); n+=1
        if r16(0x1c)==0 and r16(0xc5d2)==0 and r16(0xc61a)==0: break
    print(a,'->',n,st(),'door',r16(0xc5ac))
door(34,35); png('/tmp/h/a.png',picture())
door(11,16); png('/tmp/h/b.png',picture())
m=ram()
print([hex(int(v)) for v in m[0xc393:0xc396]])
E
/tmp/venv/bin/python run1.py; /tmp/venv/bin/python - <<'E'
from PIL import Image
a=Image.open('/tmp/h/a.png');b=Image.open('/tmp/h/b.png');c=Image.new('RGB',(1024,448));c.paste(a.resize((512,448),0));c.paste(b.resize((512,448),0),(512,0));c.save('/tmp/h/c.png')
E
```

**05:11 Runs Read**

```text
{
 "file_path": "/tmp/h/c.png"
}
```

<details><summary>Result</summary>

```text
rm 1.0 x 552 y 544 vx 0 vy 0 st 0 jc 0 sk 0 max 2 1c 0 61a 0
rm 1.0 x 535 y 544 vx 0 vy 0 st 0 jc 0 sk 0 max 2 1c 0 61a 0 -> 401 rm 1.0 x 535 y 544 vx 0 vy 0 st 0 jc 0 sk 0 max 2 1c 0 61a 0 door 0
rm 1.0 x 167 y 560 vx 0 vy 0 st 0 jc 0 sk 0 max 2 1c 0 61a 0 -> 401 rm 1.0 x 167 y 560 vx 0 vy 0 st 0 jc 0 sk 0 max 2 1c 0 61a 0 door 0
['0x0', '0x2', '0xa']
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**05:11 Runs Bash**

```sh
cd /tmp/h && sed -i 's/0x91c2/0x91c1/g' maps.py graph.py && sed -i 's/w\*h-2\]/w*h]/; s/^door(34,35)/door(35,35)/; s/^door(11,16)/door(12,16)/' graph.py run1.py; /tmp/venv/bin/python run1.py;  /tmp/venv/bin/python - <<'E'
from PIL import Image
a=Image.open('/tmp/h/a.png');b=Image.open('/tmp/h/b.png');c=Image.new('RGB',(1024,448));c.paste(a.resize((512,448),0));c.paste(b.resize((512,448),0),(512,0));c.save('/tmp/h/c.png')
E
/tmp/venv/bin/python maps.py 6.6 | head -14
```

**05:11 Runs Read**

```text
{
 "file_path": "/tmp/h/c.png"
}
```

<details><summary>Result</summary>

```text
rm 1.0 x 552 y 544 vx 0 vy 0 st 0 jc 0 sk 0 max 2 1c 0 61a 0
rm 0.0 x 552 y 544 vx 0 vy 0 st 0 jc 0 sk 0 max 2 1c 1 61a 1 -> 115 rm 0.0 x 184 y 400 vx 0 vy 0 st 0 jc 0 sk 0 max 2 1c 0 61a 0 door 3
rm 1.0 x 184 y 400 vx 0 vy 0 st 0 jc 0 sk 0 max 2 1c 1 61a 1 -> 151 rm 1.0 x 552 y 544 vx 0 vy 0 st 0 jc 0 sk 0 max 2 1c 0 61a 0 door 0
['0x0', '0x2', '0xa']
== 6.6 29x14 exits ['00', '00', '00', '00', '40', '00', '00', '00'] spawn 0,0 c -8,-16 dims [29, 14, 0, 13, 0, 0, 6, 6, 6, 6, 0, 0]
[1 line of game data left out]
  0:  .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  1:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  2:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a
  3:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a
  4:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a
  5:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a
  6:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. 93 .. .. .. .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a
  7:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 5e .. .. .. .. .. 3a 3a 3a
  8:  3a 3a 3a .. 30 30 30 .. .. .. .. .. .. .. .. .. .. .. .. .. 5e .. .. .. .. .. 3a 3a 3a
  9:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 5e .. .. .. .. .. 3a 3a 3a
 10:  3a 3a 3a .. .. 18 .. .. .. .. .. .. .. .. .. .. .. .. .. .. 5e .. .. 1c .. .. 3a 3a 3a
 11:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

### 05:11 To Opus

```text
<agent-message from="aac22b7da9c9b1ffe">
First version is live on http://127.0.0.1:8700/ and harness/live.py works. Write to the page like this (import live, or the CLI: /tmp/venv/bin/python /w/project/harness/live.py status searching "trying the wall clip"):
1. live.status('searching'|'studying'|'idle'|'done', 'what is being tried right now')   # shown big: one plain sentence, ~100 chars. NOW it says "Reverse engineering the game"; please keep it current
2. live.shot(shot(), frame, 'room id or name', 'what happens')   # or a PNG path; frame = frame of the run counted from power-on; keeps the last 60. Call it from searches every few seconds when a worker finds something (tas.picture() draws the current frame)
3. live.route([{'id','name','status':'done'|'working'|'ahead','frames':int|None,'start':int|None,'note':str|None,'shot':array|png|None}, ...], note=None)   # whole path in order; each call replaces it. Pass note='skips the kitchen' when a shortcut is found: that keeps the old route in the history
4. a room without a shot gets the first live.shot() whose room matches its id or name
5. live.run_confirmed(frame, 'what made it faster', '/w/project/tas.txt')   # copies the movie, and the route's current start/frames as that run's splits: call route() first, then this
6. live.search_begin(name, goal); live.search_tick(name, attempts_delta, frames_delta, best='best so far, any text or number'); live.search_end(name, 'what it won')
7. ticks are deltas, gathered per process, written at most every 0.4 s: call as often as you like, from any number of processes (tested with 6). No tick for 15 s = shown as not running
8. a search name that is still open is resumed by search_begin; after search_end the same name starts a new entry
9. ./run --port N is the server (also what serves 8700 now). harness/render.py <movie> is next; send me a RAM map (room, x, y, ending flag addresses) when you have one and I put them in the video data
10. Data files are site/data/*.json; use only live.py to change them.
</agent-message>
```

**05:11 Opus thinks**

> Left-hand wall collisions let Gomez's foot sample sit up to 3 pixels inside the wall, which should allow wall jumps at the Furnace's exit chute. I'm speeding up the emulator, then testing that.

**05:11 Runs SendMessage**

```text
{
 "to": "aac22b7da9c9b1ffe",
 "summary": "RAM map for the run's video data",
 "message": "RAM map for the video data and the route. All big-endian words, read with r16/s16.
- area = r16(0x819c), room = r16(0x819e). Room id is f\"{area:x}.{room:x}\".
- Gomez x = s16(0x8042)+s16(0xc626), y = s16(0x8044)+s16(0xc628). These are world pixels.
- Speed: vx = s16(0x8046), vy = s16(0x8048).
- Room is loading while r16(0x1c) != 0 or r16(0xc61a) != 0 or r16(0xc5d2) != 0.
- Hearts = r16(0xa5d6). Boss health and ending flag: not found yet, I'll send them.
Room names, as the game shows them:
0.0 Hall of Stairs, 1.0 Addams Residence, 6.6 The Music Room, 5.0 The Kitchen, 5.2 Granny's Stove, 9.0 The Furnace, 4.0 The Chain Room, 4.1 Amazing Chains, 4.2 Hall of Chains, 4.3 The Steps Down, 4.4 Chain of Coins, 4.5 The Piranha Tank, c.0 The Caves, c.2 Down Deeper, c.3 The Catacombs, c.5 The Mine Shaft, c.6 The Big Cavern, c.8 The Volcanoes, c.9 To the River, c.a The Gondola, e.0 Addams' Vault…
Planned route right now, from the door table in the game (nothing is confirmed by the referee yet): 1.0, 0.0, 5.0, 5.2, 9.0, 4.0, 4.1, 4.2, 4.3, 4.4, c.0, c.2, c.3, c.5, c.6, c.8, c.9, c.a, e.0, e.1, e.2. The skip I'm testing is leaving the Furnace through the hole in its ceiling, which leads to the Chain Room. The API works for me, thanks.",
 "type": "message",
 "recipient": "aac22b7da9c9b1ffe",
 "recipient_kind": "agent",
 "content": "RAM map for the video data and the route. All big…"
}
```

<details><summary>Result</summary>

```text
{"success":true,"message":"Message queued for delivery to aac22b7da9c9b1ffe at its next tool round. Sending this moved nothing it is running to the background just now, so the message waits for that round unless something moves sooner. If it finishes first, it is resumed with the message and notifies again, so wait for that notification before resending.","pin":{"id":"aac22b7da9c9b1ffe","name":"aa…
```

</details>

**05:11 Runs Bash**

```sh
cd /tmp/h && P=/tmp/venv/bin/python; $P /w/project/harness/live.py status studying "Testing a wall jump that could climb out of the Furnace's ceiling into the Chain Room"; awk '/^085044/,/^0850ac/' dis.txt; which perf gprof valgrind; sed -n '/^void m68k_run/,/^}/p' src/core/m68k/m68kcpu.c
```

<details><summary>Result</summary>

```text
<persisted-output>
Output too large (65.4KB). Full output saved to: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tool-results/bygn6szwz.txt

Preview (first 2KB):
[87 lines of game data left out]
...
</persisted-output>
Shell cwd was reset to /w/project
```

</details>

**05:12 Runs Bash**

```sh
cd /tmp/h && grep -n "m68k_run\|refresh" src/core/m68k/*.c src/core/m68k/*.h | head -20; sed -n '/^void m68k_run/,/^}/p' src/core/m68k/m68kcpu.c | head -90; grep -n "Z80_RAM\|z80_run" src/core/z80/z80.c | head
```

<details><summary>Result</summary>

```text
src/core/m68k/m68kcpu.c:10:/* 68K bus refresh timings (Mega Drive / Genesis specific) */
src/core/m68k/m68kcpu.c:11:/* On real hardware, there are distinct refresh periods for ROM vs RAM access */
src/core/m68k/m68kcpu.c:14:/* ROM access delay and a fixed refresh period, adjusted for timing-sensitive */
src/core/m68k/m68kcpu.c:266:void m68k_run(unsigned int cycles) 
src/core/m68k/m68kcpu.c:311:    /* 68K bus access refresh delay (Mega Drive / Genesis specific) */
src/core/m68k/m68kcpu.c:312:    if (m68k.cycles >= m68k.refresh_cycles)
src/core/m68k/m68kcpu.c:314:      m68k.refresh_cycles = m68k.cycles + M68K_BUS_REFRESH_PERIOD;
src/core/m68k/m68kcpu.c:405:  /* Synchronize 68k bus refresh mechanism (Mega Drive / Genesis specific) */
src/core/m68k/m68kcpu.c:406:  m68k.refresh_cycles = ((m68k.cycles / M68K_BUS_REFRESH_PERIOD) * M68K_BUS_REFRESH_PERIOD) + M68K_BUS_REFRESH_PERIOD;
src/core/m68k/m68k.h:33:    - added basic emulation of bus access refresh delays (Mega Drive hardware specific)
src/core/m68k/m68k.h:251:  sint refresh_cycles;  /* external bus refresh cycle */ 
src/core/m68k/m68k.h:376:extern void m68k_run(unsigned int cycles);
src/core/m68k/m68kops.h:1:/* routine to skip one 68K bus refresh cycle if instruction processing time is longer than refresh period (128 CPU cycles on Mega Drive / Genesis) */
src/core/m68k/m68kops.h:2:/* this fixes instructions timing test ROM (test_inst_speed.bin) when 68K bus refresh delay is emulated */
src/core/m68k/m68kops.h:4:  if (m68k.cycles >= m68k.refresh_cycles) \
src/core/m68k/m68kops.h:5:    m68ki_cpu.refresh_cycles += (128*MUL);
src/core/m68k/m68kops.h:18728:    m68ki_cpu.refresh_cycles += (128*MUL); /* skip one 68K bus refresh cycle as instruction processing time is longer than refresh period (128 CPU cycles on Mega Drive / Genesis) */
void m68k_run(unsigned int cycles) 
{
  /* Make sure CPU is not already ahead */
  if (m68k.cycles >= cycles)
  {
    return;
  }

  /* Check interrupt mask to process IRQ if needed */
  m68ki_check_interrupts();

  /* Make sure we're not stopped */
  if (CPU_STOPPED)
  {
    m68k.cycles = cycles;
    return;
  }

  /* Set aimed cycle count for current CPU execution frame */
  m68k.cycle_end = cycles;

  /* Return point for when we have an address error (TODO: use goto) */
  m68ki_set_address_error_trap() /* auto-disable (see m68kcpu.h) */
… 42 more lines
```

</details>

**05:12 Runs Bash**

```sh
cd /tmp/h && /tmp/venv/bin/python - <<'E'
p='src/core/m68k/m68kcpu.c'; s=open(p).read()
s=s.replace("""  while (m68k.cycles < cycles)
  {
    /* Set tracing according to T1. */""","""  while (m68k.cycles < cycles)
  {
    /* tas harness: the game waits for the next vertical blank in a two-instruction loop at $8504a.
       Count its cycles (bus refresh included) without executing it. */
    if (tas_fast && REG_PC == 0x8504a && (uint16)REG_D[0] == *(uint16 *)(work_ram + 0x18))
    {
      int c = m68k.cycles, r = m68k.refresh_cycles;
      const int c1 = CYC_INSTRUCTION[0xb079], c2 = CYC_INSTRUCTION[0x67f8];
      for (;;)
      {
        if (c >= r) { r = c + M68K_BUS_REFRESH_PERIOD; c += M68K_BUS_REFRESH_DELAY; }
        c += c1;
        if (c >= (int)cycles) { REG_PC = 0x85050; break; }
        if (c >= r) { r = c + M68K_BUS_REFRESH_PERIOD; c += M68K_BUS_REFRESH_DELAY; }
        c += c2;
        if (c >= (int)cycles) break;
      }
      m68k.cycles = c; m68k.refresh_cycles = r;
      FLAG_N = 0; FLAG_Z = 0; FLAG_V = 0; FLAG_C = 0;
      break;
    }

    /* Set tracing according to T1. */""",1)
s=s.replace("void m68k_run(unsigned int cycles) \n{","extern int tas_fast;\nextern unsigned char work_ram[0x10000];\nvoid m68k_run(unsigned int cycles) \n{",1)
open(p,'w').write(s)
E
xxd -s 0x8504a -l 10 /w/rom/addams.bin
grep -n "^build()" /w/project/harness/build.sh
cat > /tmp/h/one.sh <<'E'
# rebuild single core files: one.sh core/m68k/m68kcpu.c ...
cd /tmp/h/src
source <(sed -n '/^D=/p;/^C=/p;/^I=/p;/^build()/p' /w/project/harness/build.sh)
OUT=/tmp/h
for f in "$@"; do build "$f" || exit 1; done
TASONLY=1 /w/project/harness/build.sh /tmp/h/src /tmp/h
E
bash one.sh core/m68k/m68kcpu.c
cat > cmp.py <<'E'
from sheet import *
import time,random
# fast vs full over a scripted messy play, hash every frame
random.seed(5)
seq=[mask('S') if i%4<2 else 0 for i in range(440)]
while len(seq)<9000: seq+= [random.choice([mask('R'),mask('RB'),mask('LB'),mask('L'),mask('U'),mask('D'),0,mask('R'),mask('B')])]*random.randint(1,30)
H=[]
for f in (0,1):
    load(START); mode(f); h=[]; t=time.time()
    for b in seq: frame(b); h.append(L.tas_hash())
    H.append(h); print(f, len(seq)/(time.time()-t),'fps incl hash')
bad=[i for i in range(len(seq)) if H[0][i]!=H[1][i]]
print('first difference',bad[:3], 'room',hex(r16(0x819c)),r16(0x819e))
mode(1); load(START); t=time.time(); run(seq); print('fast fps',len(seq)/(time.time()-t))
E
/tmp/venv/bin/python cmp.py
```

<details><summary>Result</summary>

```text
[1 line of game data left out]
10:build() { gcc -c -O3 -march=native -fno-strict-aliasing -w $D -DZSTD_DISABLE_ASM $I '-DINLINE=static inline' "$1" -o "$OUT/obj/$(echo "$1" | tr / _).o"; }
0 2874.014624070956 fps incl hash
1 4550.8760613039185 fps incl hash
first difference [] room 0x6 6
fast fps 8102.761334755291
Shell cwd was reset to /w/project
```

</details>

**05:12 Opus**

The shortcut is exact: 9,000 frames of messy play match the full core on every hash. The time is going somewhere else, so I'll run a short sampling profile.

**05:12 Runs Bash**

```sh
cd /tmp/h && cat > prof.c <<'E'
#define _GNU_SOURCE
#include <stdio.h>
#include <signal.h>
#include <sys/time.h>
#include <ucontext.h>
#include <dlfcn.h>
#include <string.h>
int tas_init(const char*,int); void tas_frame(int); void tas_mode(int);
static unsigned long pcs[200000]; static int n;
static void h(int s, siginfo_t*i, void*u){ if(n<200000) pcs[n++]=((ucontext_t*)u)->uc_mcontext.gregs[REG_RIP]; }
int main(){ tas_init("/w/rom/addams.bin",0); tas_mode(1); for(int i=0;i<600;i++) tas_frame(i%4<2&&i<440?128:0);
 struct sigaction sa={0}; sa.sa_sigaction=h; sa.sa_flags=SA_SIGINFO|SA_RESTART; sigaction(SIGPROF,&sa,0);
 struct itimerval t={{0,500},{0,500}}; setitimer(ITIMER_PROF,&t,0);
 for(int i=0;i<24000;i++) tas_frame((i/40)&1?8:4);
 struct itimerval z={{0,0},{0,0}}; setitimer(ITIMER_PROF,&z,0);
 Dl_info d; dladdr(tas_init,&d); for(int i=0;i<n;i++) printf("%lx\n",pcs[i]-(unsigned long)d.dli_fbase); }
E
gcc -O1 -o prof prof.c ./libtas.so -ldl && ./prof > pcs.txt; python3 -I - <<'E'
import subprocess,bisect,collections
S=[]
for l in subprocess.run(['nm','/tmp/h/libtas.so'],capture_output=True,text=True).stdout.splitlines():
    p=l.split()
    if len(p)==3 and p[1] in 'tT': S.append((int(p[0],16),p[2]))
S.sort(); A=[a for a,_ in S]; C=collections.Counter()
P=[int(x,16) for x in open('/tmp/h/pcs.txt')]
for p in P: C[S[bisect.bisect(A,p)-1][1]]+=1
print(len(P)); print([(k,round(100*v/len(P),1)) for k,v in C.most_common(22)])
E
```

<details><summary>Result</summary>

```text
730
[('z80_run', 34.1), ('m68k_run', 18.2), ('ARG16', 5.6), ('m68ki_read_imm_16', 4.1), ('m68ki_read_imm_32', 3.2), ('z80_memory_r', 1.8), ('m68k_op_tst_16_ai', 1.2), ('m68ki_read_16', 1.2), ('input_refresh', 1.2), ('system_frame_gen', 1.1), ('m68k_op_clr_16_ai', 1.0), ('m68ki_write_16', 1.0), ('m68ki_write_32', 0.8), ('m68k_op_addq_16_d', 0.8), ('m68k_op_movem_32_er_pi', 0.8), ('m68k_op_bne_8', 0.8),…
Shell cwd was reset to /w/project
```

</details>

**05:12 Runs Bash**

```sh
cd /tmp/h && python3 -I - <<'E'
p='/tmp/h/src/core/z80/z80.c'; s=open(p).read()
i=s.index('void z80_run(unsigned int cycles)')
j=s.index('{',i)
if 'tas_noz80' not in s:
    s=s[:i]+'int tas_noz80 = 0;\n'+s[i:j+1]+'\n  if (tas_noz80) { Z80.cycles = cycles; return; } /* tas harness: the 68000 never waits for the sound driver */'+s[j+1:]
open(p,'w').write(s)
E
sed -n 3418,3432p src/core/z80/z80.c
grep -q tas_quiet /w/project/harness/tas.c || cat >> /w/project/harness/tas.c <<'E'
extern int tas_noz80;
void tas_quiet(int on) { tas_noz80 = on; }
E
sed -i 's/|tas_fast|flash/|tas_fast|tas_noz80|flash/' /w/project/harness/tas.py
bash one.sh core/z80/z80.c
cat > cmp2.py <<'E'
from sheet import *
import time,random,sys
random.seed(int(sys.argv[1])); N=12000
seq=[mask('S') if i%4<2 else 0 for i in range(440)]
while len(seq)<N: seq+= [random.choice([mask('R'),mask('RB'),mask('LB'),mask('L'),mask('U'),mask('D'),0,mask('R'),mask('B')])]*random.randint(1,30)
H=[];load(START); L.tas_quiet(0); mode(1); q0=save()
for f in (0,1):
    load(q0); L.tas_quiet(f); h=[]
    for b in seq: frame(b); h.append(L.tas_hash())
    H.append(h)
bad=[i for i in range(len(seq)) if H[0][i]!=H[1][i]]
load(q0); L.tas_quiet(1); t=time.time(); run(seq); print(sys.argv[1],'first diff',bad[:3],len(bad),'room',hex(r16(0x819c)),r16(0x819e),'fps',len(seq)/(time.time()-t))
E
for s in 1 2 3; do /tmp/venv/bin/python cmp2.py $s & done; wait
```

<details><summary>Result</summary>

```text
 * Run until given cycle count 
 ****************************************************************************/
int tas_noz80 = 0;
void z80_run(unsigned int cycles)
{
  if (tas_noz80) { Z80.cycles = cycles; return; } /* tas harness: the 68000 never waits for the sound driver */
  while( Z80.cycles < cycles )
  {
    /* check for IRQs before each instruction */
    if (Z80.irq_state && IFF1 && !Z80.after_ei)
    {
      take_interrupt();
      if (Z80.cycles >= cycles) return;
    }

3 first diff [5, 6, 7] 11996 room 0x0 0 fps 15647.503048468678
2 first diff [5, 6, 7] 12002 room 0x0 0 fps 11286.955720204747
1 first diff [5, 6, 7] 12005 room 0x0 0 fps 11108.712747006242
Shell cwd was reset to /w/project
```

</details>

**05:13 Runs Bash**

```sh
cd /tmp/h && cat > cmp3.py <<'E'
from sheet import *
import time,random,sys
random.seed(int(sys.argv[1])); N=9000
seq=[]
while len(seq)<N: seq+= [random.choice([mask('R'),mask('RB'),mask('LB'),mask('L'),mask('U'),mask('D'),0,mask('R'),mask('B')])]*random.randint(1,30)
load(START); L.tas_quiet(0); mode(1); run([mask('S') if i%4<2 else 0 for i in range(440)]); q0=save()
H=[]
for f in (0,1):
    load(q0); L.tas_quiet(f); h=[]
    for b in seq: frame(b); h.append(ram())
    H.append(h)
import collections; C=collections.Counter(); first={}
for i in range(N):
    d=(H[0][i]!=H[1][i]).nonzero()[0]
    for k in d: C[int(k)&~1]+=1; first.setdefault(int(k)&~1,i)
print(sys.argv[1],len(C),[(hex(k),v,first[k]) for k,v in sorted(C.items(),key=lambda x:first[x[0]])[:24]])
E
for s in 1 2 3; do /tmp/venv/bin/python cmp3.py $s & done; wait
```

<details><summary>Result</summary>

```text
1 10732 [('0xf1be', 17954, 16), ('0xf1c0', 9215, 16), ('0xf1c2', 17965, 16), ('0xf1c6', 17964, 16), ('0xf24c', 17887, 16), ('0xf24e', 17965, 16), ('0xf250', 17579, 16), ('0xf252', 17959, 16), ('0xf254', 17958, 16), ('0xf368', 8981, 16), ('0xf388', 8984, 16), ('0x0', 8540, 17), ('0x18', 17891, 17), ('0x8046', 14676, 17), ('0x804a', 13999, 17), ('0xc5d2', 8469, 17), ('0xc5dc', 8032, 17), ('0xc5e0', …
2 19067 [('0xf1be', 17930, 16), ('0xf1c0', 9796, 16), ('0xf1c2', 17958, 16), ('0xf1c6', 17960, 16), ('0xf24c', 17713, 16), ('0xf24e', 17955, 16), ('0xf250', 16959, 16), ('0xf252', 17940, 16), ('0xf254', 17394, 16), ('0xf368', 8981, 16), ('0xf388', 8984, 16), ('0x0', 7895, 17), ('0x18', 17789, 17), ('0xc5d2', 7490, 17), ('0xc5dc', 8170, 17), ('0xc612', 4024, 17), ('0xc626', 8964, 17), ('0xc62e', 11…
3 19617 [('0xf1be', 17942, 16), ('0xf1c0', 9643, 16), ('0xf1c2', 17954, 16), ('0xf1c6', 17960, 16), ('0xf24c', 17658, 16), ('0xf24e', 17957, 16), ('0xf250', 17114, 16), ('0xf252', 17945, 16), ('0xf254', 17817, 16), ('0xf368', 8983, 16), ('0xf388', 8984, 16), ('0x0', 7949, 17), ('0x18', 17569, 17), ('0x8046', 15981, 17), ('0x804a', 15544, 17), ('0xc5d2', 7850, 17), ('0xc5dc', 8337, 17), ('0xc5e0', …
Shell cwd was reset to /w/project
```

</details>

**05:14 Opus thinks**

> Skipping the sound CPU isn't safe because the main CPU waits on its acknowledgements, so I'm keeping exact emulation at about 8,000 fps per thread. Next I'm building the search engine as a parallel beam search over real emulator states across 6 forked workers.

**05:15 Runs Bash**

```sh
cat >> /w/project/harness/tas.c <<'E'

/* one search node expanded: load the parent, hold `b` for `k` frames, report what the game looks like and save the child.
 * f[]: x y vx vy state jumpcount skid facing area room loading ended hearts invuln max_speed door key_lo key_hi */
#define NF 20
static uint32_t mix(uint32_t h, uint32_t v) { h ^= v; h *= 0x9E3779B1u; return h ^ (h >> 15); }
void tas_features(int32_t *f) {
  f[0] = tas_rs16(0x8042) + tas_rs16(0xc626); f[1] = tas_rs16(0x8044) + tas_rs16(0xc628);
  f[2] = tas_rs16(0x8046); f[3] = tas_rs16(0x8048); f[4] = tas_r16(0xc612); f[5] = tas_rs16(0xc69e); f[6] = tas_r16(0xc5dc); f[7] = tas_r16(0xc69c);
  f[8] = tas_r16(0x819c); f[9] = tas_r16(0x819e); f[10] = tas_r16(0x1c) | tas_r16(0xc61a) << 1 | tas_r16(0xc5d2) << 3; f[11] = tas_r16(0xc616);
  f[12] = tas_r16(0xa5d6); f[13] = tas_r16(0xc6a6); f[14] = tas_r16(0xa5dc); f[15] = tas_r16(0xc5ac);
  uint32_t a = 0x1234567, b = 0x89abcdef;
#define K(v) { uint32_t t = (v); a = mix(a, t); b = mix(b + 0x7f4a7c15, t * 31 + 7); }
  K(f[0]) K(f[1]) K(f[2]) K(f[3]) K(f[4]) K(f[5]) K(f[6]) K(f[7]) K(f[8] << 8 | f[9]) K(f[10]) K(f[12]) K(f[14])
  K(f[13] ? 1 : 0) K(tas_r16(0xc6a0)) K(tas_r16(0x804a)) K(tas_r16(0xc694)) K(tas_r16(0x8042)) K(tas_r16(0x8044)) K(tas_r16(0xc620)) K(tas_r16(0xc6c6)) K(tas_r16(0xa5e4))
  for (int i = 0; i < 12; i += 2) K(tas_r16(0xc5de + i))
  f[16] = a; f[17] = b; f[18] = tas_r16(0x18); f[19] = tas_r16(0xc6c8);
}
void tas_expand(const uint8_t *parent, const uint8_t *acts, int n, int k, uint8_t *children, uint64_t stride, int32_t *feat) {
  for (int i = 0; i < n; i++) {
    tas_load(parent);
    for (int j = 0; j < k; j++) tas_frame(acts[i]);
    tas_features(feat + i * NF);
    if (children) tas_save(children + i * stride);
  }
}
E
cat > /w/project/harness/beam.py <<'E'
"""Beam search over real emulator states. Workers are forked from the process that holds the core, so raw
snapshots are valid in all of them; states live in shared memory."""
import mmap, os, time, ctypes, sys
import multiprocessing as mp
import numpy as np
import tas
from tas import L, SZ, mask
NF = 20
STRIDE = (SZ + 63) & ~63
F = {n: i for i, n in enumerate('x y vx vy st jc skid face area room load end hearts inv vmax door k0 k1 t c6c8'.split())}
def _addr(m): return ctypes.addressof(ctypes.c_char.from_buffer(m))

class Beam:
    def __init__(self, width=400, nact=10, procs=6):
        self.width, self.nact, self.procs = width, nact, procs
        cap = width * nact
        self.pm = mmap.mmap(-1, width * STRIDE); self.cm = mmap.mmap(-1, cap * STRIDE)
        self.fm = mmap.mmap(-1, cap * NF * 4); self.am = mmap.mmap(-1, 256)
        self.ctl = mmap.mmap(-1, 64)
        self.P, self.C, self.FA, self.A = map(_addr, (self.pm, self.cm, self.fm, self.am))
        self.feat = np.frombuffer(self.fm, np.int32).reshape(cap, NF)
        self.ctln = np.frombuffer(self.ctl, np.int32)
        self.pipes = []; self.ps = []
        ctx = mp.get_context('fork')
        for w in range(procs):
            a, b = ctx.Pipe(); p = ctx.Process(target=self._work, args=(b,), daemon=True); p.start()
            self.pipes.append(a); self.ps.append(p)
        self.frames = 0; self.attempts = 0
    def _work(self, pipe):
        tas.mode(1)
        while True:
            m = pipe.recv()
… 99 more lines
```

<details><summary>Result</summary>

```text
ok
Shell cwd was reset to /w/project
```

</details>

**05:15 Runs Bash**

```sh
cd /tmp/h && cat > first.py <<'E'
import sys,time,pickle; sys.path.insert(0,'/w/project/harness'); sys.path.insert(0,'/tmp/h')
from tas import *
import tas, field, numpy as np
from beam import Beam, F
import live
ACT=[mask(a) for a in ('R','L','RB','LB','.','B','U','D')]
bm=Beam(600,8,6)
load(START); 
seq=[mask('S') if i%4<2 else 0 for i in range(440)]; run(seq)
def loading(): return r16(0x1c) or r16(0xc61a) or r16(0xc5d2)
def wait(seq,b=0,n=400):
    for i in range(n):
        if not loading(): break
        frame(b); seq.append(b)
def seg(name,target,tiles,acts=ACT,width=300,k=2,maxsteps=400,vw=0.15,bonus=None,**kw):
    """play from the current core state until area.room == target"""
    global seq
    wait(seq); s=save(); D=field.field(tiles,**kw); sgn=0
    A,R=target>>4,target&15
    def score(f): 
        v=-field.lookup(D,f[:,0],f[:,1])
        if bonus is not None: v=v+bonus(f)
        return v+vw*0.1*np.abs(f[:,2])
    goal=lambda f:(f[:,8]==A)&(f[:,9]==R)
    hp=r16(0xa5d6)
    prune=lambda f:(f[:,4]==15)|(f[:,12]<max(hp-1,1))
    nm=f'first run: {name}'; live.search_begin(nm,f'reach {target:x} in as few frames as possible')
    t=time.time(); a0=bm.attempts
    r=bm.run(s,acts,score,goal,maxsteps=maxsteps,k=k,width=width,prune=prune,verbose=40,tick=lambda a,f:live.search_tick(nm,a,f))
    if r is None: live.search_end(nm,'no way through yet'); print(name,'FAILED'); return False
    q,b,f=r; live.search_end(nm,f'{len(q)} frames'); 
    load(b); seq+=list(q); print(name,'ok',len(q),'frames, total',len(seq),f'{time.time()-t:.1f}s',flush=True)
    open('/tmp/h/first.txt','w').write(fmt(seq)); pickle.dump((bytes(seq)),open('/tmp/h/first.pkl','wb'))
    try: live.shot(picture(),len(seq),name,'through the door')
    except Exception as e: print('shot',e)
    return True
if __name__=='__main__':
    live.status('searching','First run: finding a way from the front door to the Furnace, room by room')
    ok=seg('1.0',0x00,[(35,35)],acts=[mask('U'),mask('L'),mask('R'),0])
    ok=ok and seg('0.0',0x50,[(21,11)])
    ok=ok and seg('5.0',0x52,[(30,10)])
    ok=ok and seg('5.2',0x90,[(50,18),(51,18)])
    bm.close()
E
timeout 100 /tmp/venv/bin/python first.py
```

<details><summary>Result</summary>

```text
1.0 ok 2 frames, total 460 0.0s
  step 0 n 8 best -26.0 x 186 y 396 vx 1 vy -4 st 1 room 0.0 6418 fps
  step 40 n 300 best -11.1 x 328 y 316 vx -1 vy -4 st 1 room 0.0 37258 fps
  step 80 n 300 best -6.8 x 328 y 259 vx 1 vy 2 st 2 room 0.0 37045 fps
  step 120 n 300 best -8.2 x 328 y 277 vx 1 vy -3 st 2 room 0.0 36174 fps
  step 160 n 300 best -9.0 x 328 y 288 vx 1 vy 4 st 2 room 0.0 35618 fps
  step 200 n 300 best -6.5 x 328 y 255 vx 2 vy -1 st 2 room 0.0 35899 fps
  step 240 n 300 best -11.1 x 328 y 316 vx -1 vy -4 st 1 room 0.0 36003 fps
  step 280 n 300 best -6.8 x 328 y 259 vx 0 vy 2 st 2 room 0.0 36094 fps
  step 320 n 300 best -8.2 x 328 y 277 vx 0 vy -3 st 2 room 0.0 36061 fps
  step 360 n 300 best -9.0 x 328 y 288 vx 1 vy 4 st 2 room 0.0 35956 fps
0.0 FAILED
Shell cwd was reset to /w/project
```

</details>

**05:16 Runs Bash**

```sh
cat > /w/project/harness/field.py <<'E'
"""Frames-to-goal estimate for a room, from its tile map: a shortest path over (column, feet row, height left to rise),
so the search knows it has to take the stairs instead of standing below the door."""
import heapq, numpy as np, tas
SOLID = (2, 9, 0xa); FLOOR = (1, 2, 5, 9, 0xa, 0xb, 0xc)
S = np.cumsum([0, 0, 0, 0, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 3, 4, 4] + [4] * 20)  # pixels still to rise from jump counter n
J = 4
def tilemap():
    w, h = tas.r16(0x8190), tas.r16(0x8192); m = tas.ram()
    return m[0x91c1:0x91c1 + w * h].reshape(h, w).astype(int), m[0xc336:0xc436].astype(int)
class Field:
    def __init__(s, goal, vx=2, support=(), ladder=(), clear=(), block=(), air=(), jmax=J, uptile=4.0, downtile=4.0, spring=()):
        t, ty = tilemap(); h, w = t.shape; T = ty[t]
        solid = np.isin(T, SOLID); floor = np.isin(T, FLOOR) | (T >= 0x80)
        for x, y in clear: solid[y, x] = False; floor[y, x] = False
        for x, y in block: solid[y, x] = True; floor[y, x] = True
        for x, y in support: floor[y, x] = True
        lad = np.isin(T, (5, 6)); 
        for x, y in ladder: lad[y, x] = True
        hc = 16.0 / vx; N = jmax + 1
        def ok(x, y): return 0 <= x < w and 0 <= y < h and not solid[y, x] and (y == 0 or not solid[y - 1, x])
        def sup(x, y): return (y + 1 < h and floor[y + 1, x]) or T[y, x] >= 0x80 or lad[y, x] or (x, y) in air
        D = np.full((h, w, N), 1e5); q = []
        for x, y in goal:
            for j in range(N): D[y, x, j] = 0; q.append((0.0, x, y, j))
        heapq.heapify(q)
        while q:
            d, x, y, j = heapq.heappop(q)
            if d > D[y, x, j]: continue
            pre = []
            # who can step into (x,y) with j rise left?
            for dx in (-1, 1): pre.append((x + dx, y, j, hc))
            if j < jmax: pre.append((x, y + 1, j + 1, uptile))
            if j == 0:
                for jj in range(N): pre.append((x, y - 1, jj, downtile))
            for nx, ny, nj, c in pre:
                if ok(nx, ny) and d + c < D[ny, nx, nj]: D[ny, nx, nj] = d + c; heapq.heappush(q, (d + c, nx, ny, nj))
            if j == jmax and ok(x, y) and sup(x, y):
                for jj in range(jmax):
                    if d < D[y, x, jj]: D[y, x, jj] = d; heapq.heappush(q, (d, x, y, jj))
        s.D, s.h, s.w, s.N = D, h, w, N; s.T, s.t = T, t
    def __call__(s, f):
        x, y, st, jc = f[:, 0], f[:, 1], f[:, 4], f[:, 5]
        py = y + 31; row = np.clip(py // 16, 0, s.h - 1)
        c = np.clip(jc, 0, 30)
        rise = np.where(st == 1, (16 - np.minimum(c, 16)) * 4 + S[16], np.where((st == 2) & (jc > 0), S[np.minimum(c, 30)], 0))
        ground = (st == 0) | (st == 3) | (st == 4)
        j = np.where(ground, s.N - 1, np.clip(row - (py - rise) // 16, 0, s.N - 1))
        px = (x + 16 - 8) / 16.0; x0 = np.clip(np.floor(px).astype(int), 0, s.w - 2); fx = np.clip(px - x0, 0, 1)
        a, b = s.D[row, x0, j], s.D[row, x0 + 1, j]
        near = np.where(fx < 0.5, a, b)
        a = np.where(a >= 1e5, near, a); b = np.where(b >= 1e5, near, b)
        v = a * (1 - fx) + b * fx
        # height inside the tile counts too: rising is progress when the way leads up
        up = s.D[np.clip(row - 1, 0, s.h - 1), np.clip((x + 16) // 16, 0, s.w - 1), np.clip(j - 1, 0, s.N - 1)]
        cur = s.D[row, np.clip((x + 16) // 16, 0, s.w - 1), j]
        fr = (15 - py % 16) / 16.0
        return v + np.where((up < cur) & (cur < 1e5), -fr * 4.0, np.where(up < 1e5, fr * 2.0, 0))
E
cd /tmp/h && cat > patch.py <<'E'
… 7 more lines
```

<details><summary>Result (failed)</summary>

```text
Exit code 1
Traceback (most recent call last):
  File "/tmp/h/first.py", line 41, in <module>
    ok=seg('1.0',0x00,[(35,35)],acts=[mask('U'),mask('L'),mask('R'),0])
  File "/tmp/h/first.py", line 20, in seg
    wait(seq); s=save(); D=field.Field(tiles,**kw); print('  start est',D(np.array([feat()]))[0])
                           ^^^^^^^^^^^
AttributeError: module 'field' has no attribute 'Field'. Did you mean: 'field'?
```

</details>

**05:16 Runs Bash**

```sh
cd /tmp/h && mv field.py field_old.py; rm -rf __pycache__; timeout 60 /tmp/venv/bin/python first.py
```

<details><summary>Result (failed)</summary>

```text
Exit code 124
  start est 0.0
1.0 ok 2 frames, total 460 0.0s
  start est 148.0
  step 0 n 8 best -145.4 x 186 y 396 vx 1 vy -4 st 1 room 0.0 6730 fps
  step 40 n 300 best -67.4 x 248 y 267 vx -2 vy 0 st 2 room 0.0 36300 fps
0.0 ok 160 frames, total 733 10.1s
  start est 132.0
  step 0 n 8 best -130.4 x 234 y 96 vx 1 vy 0 st 0 room 5.0 101018277 fps
  step 40 n 300 best -39.3 x 392 y 146 vx 2 vy 0 st 2 room 5.0 92142 fps
5.0 ok 118 frames, total 972 8.7s
  start est 100000.0
  step 0 n 7 best -99999.4 x 10 y 416 vx 1 vy 0 st 0 room 5.2 153973262 fps
  step 40 n 300 best -99998.8 x 168 y 416 vx 2 vy 0 st 0 room 5.2 151528 fps
  step 80 n 300 best -99998.8 x 328 y 406 vx 2 vy 2 st 2 room 5.2 89849 fps
  step 120 n 300 best -99998.8 x 488 y 416 vx 2 vy 0 st 0 room 5.2 65603 fps
  step 160 n 300 best -99998.8 x 648 y 374 vx 2 vy -1 st 2 room 5.2 52452 fps
  step 200 n 300 best -99998.8 x 589 y 416 vx -2 vy 0 st 0 room 5.2 47378 fps
  step 240 n 300 best -99998.8 x 429 y 416 vx -2 vy 0 st 0 room 5.2 44625 fps
```

</details>

**05:18 Opus thinks**

> The beam search is working: it found its own routes through the Hall of Stairs (160 frames) and the Kitchen (118). Granny's Stove needs a switch hit at the top left before going back to the stove.

**05:18 Runs Bash**

```sh
cd /tmp/h && sed -i 's/f\[11\] = tas_r16(0xc616);/f[11] = tas_r8(0xc394);/; s/K(f\[14\])$/K(f[14]) K(f[11])/' /w/project/harness/tas.c && grep -n 'K(f\[14\])' /w/project/harness/tas.c && TASONLY=1 /w/project/harness/build.sh /tmp/h/src /tmp/h; /tmp/venv/bin/python maps.py 5.2:0,37,0,28; /tmp/venv/bin/python maps.py 5.2:36,61,0,28
cat > patch.py <<'E'
s=open('/tmp/h/first.py').read()
i=s.index("if __name__=='__main__'")
s=s[:i].replace("goal=lambda f:(f[:,8]==A)&(f[:,9]==R)","goal=goalf or (lambda f:(f[:,8]==A)&(f[:,9]==R))").replace("bonus=None,**kw","bonus=None,goalf=None,resume=True,**kw")
s=s.replace("load(START); \nseq=[mask('S') if i%4<2 else 0 for i in range(440)]; run(seq)","""def begin(path=None,cut=None):
    global seq
    load(START); mode(1)
    seq=parse(open(path).read())[:cut] if path else [mask('S') if i%4<2 else 0 for i in range(440)]
    run(seq)
seq=[]""")
open('/tmp/h/first.py','w').write(s)
open('/tmp/h/f1.py','w').write('''
from first import *; import first
first.live.status('searching','First run: hitting the switch that opens the stove, then down into the Furnace')
begin('/tmp/h/first.txt')
ok=seg('5.2 switch',0,[(8,3)],goalf=lambda f:f[:,11]==0,maxsteps=900,width=150,k=3)
first.bm.close()
''')
E
python3 -I patch.py; timeout 58 /tmp/venv/bin/python f1.py
```

<details><summary>Result</summary>

```text
123:  K(f[0]) K(f[1]) K(f[2]) K(f[3]) K(f[4]) K(f[5]) K(f[6]) K(f[7]) K(f[8] << 8 | f[9]) K(f[10]) K(f[12]) K(f[14]) K(f[11])
== 5.2 61x30 exits ['90', '00', '00', '00', '5a', '50', '5b', '5b'] spawn 680,144 c 120,96 dims [61, 30, 1, 44, 0, 16, 5, 2, 2, 5, 0, 0]
[1 line of game data left out]
  0:  .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  1:  3a 3a 3a .. .. .. .. .. 5f .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 7c
  2:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 08 .. .. .. 08 .. .. .. 08 .. .. 7c
  3:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. a4 .. .. 7c
  4:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. a4 .. .. .. .. .. .. ..
  5:  3a 3a 3a .. .. .. 3c 3a 3a 3a 41 .. .. .. .. 06 .. .. ea .. .. 0a .. .. .. a4 .. .. .. .. .. .. .. 04 .. 3a 3a
  6:  24 .. .. .. .. .. 3a 3a 3a 3a 3a .. .. .. .. 30 30 30 30 30 30 30 38 39 .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  7:  24 .. .. .. .. 3c 3a 3a 3a 3a 3a 41 06 .. .. ea .. .. .. .. 0a .. .. .. .. .. .. .. .. 04 .. .. 30 30 30 3a 3a
  8:  24 .. .. .. .. 3a 3a 3a 3a 3a 3a 3a 30 30 30 30 30 30 30 30 30 38 39 .. .. .. .. .. 06 .. .. ea .. 0a .. 3a 3a
  9:  3a 3a 3a .. .. 3a 3a 3a 3a 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 30 30 30 30 30 30 30 3a 3a
[8 lines of game data left out]
 18:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 19:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
[10 lines of game data left out]
  0:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  1:  7c .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 26
  2:  7c .. .. .. .. .. .. .. .. .. 08 .. .. .. .. .. .. .. .. .. .. .. .. .. 26
  3:  7c .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 26
  4:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a
  5:  3a 3a .. .. .. .. .. .. .. .. .. .. .. .. 06 .. .. ea .. .. 0a .. 3a 3a 3a
  6:  3a 3a .. .. .. .. .. .. .. .. .. .. .. .. 30 30 30 30 30 30 30 30 3a 3a 3a
  7:  3a 3a 30 38 39 .. .. .. .. .. a4 .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a
  8:  3a 3a 06 .. ea .. 0a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a
  9:  3a 3a 30 30 30 30 30 30 38 39 .. .. .. .. .. .. .. 06 .. eb 0a .. 3a 3a 3a
[8 lines of game data left out]
 18:  .. .. .. .. .. .. .. .. .. .. .. .. .. 5e 28 28 5e .. .. .. .. .. 3a 3a 3a
 19:  .. 08 .. .. .. .. .. a4 .. .. .. .. .. 5e 3a 3a 5e .. .. 04 .. .. 3a 3a 3a
[8 lines of game data left out]
  start est 808.0
  step 0 n 7 best -803.9 x 11 y 408 vx 1 vy -4 st 1 room 5.2 2965 fps
  step 40 n 150 best -665.8 x 250 y 336 vx 2 vy 4 st 2 room 5.2 26682 fps
  step 80 n 150 best -534.0 x 490 y 289 vx 2 vy 0 st 2 room 5.2 26848 fps
  step 120 n 150 best -426.6 x 716 y 311 vx 2 vy -4 st 1 room 5.2 26518 fps
  step 160 n 150 best -280.8 x 662 y 76 vx -2 vy -4 st 2 room 5.2 26901 fps
  step 200 n 150 best -162.7 x 445 y 21 vx -2 vy 0 st 2 room 5.2 25595 fps
  step 240 n 150 best -42.0 x 205 y 35 vx -2 vy 3 st 2 room 5.2 24763 fps
5.2 switch ok 780 frames, total 1796 38.2s
… 1 more lines
```

</details>

**05:19 Opus thinks**

> The switch was hit in 780 frames, all on real inputs from power-on. Next I'll run the stove and Furnace-climb legs in the background while reading the chain-room maps.

**05:19 Runs Bash**

```sh
cd /tmp/h && cat > f2.py <<'E'
from first import *; import first
first.live.status('searching','First run: down the stove, then climbing the Furnace chimney by jumping off its left wall')
begin('/tmp/h/first.txt')
ok=seg('5.2 stove',0x90,[(50,18),(51,18)],maxsteps=900,width=150,k=3)
if ok:
    print('hearts',r16(0xa5d6),flush=True)
    ok=seg('9.0 chimney',0x40,[(7,1),(8,1)],maxsteps=400,width=600,k=1,air=[(7,r) for r in range(1,6)])
first.bm.close()
E
nohup /tmp/venv/bin/python f2.py > f2.log 2>&1 &
cd /tmp/h; /tmp/venv/bin/python maps.py 4.0 4.1
```

<details><summary>Result</summary>

```text
[2 lines of game data left out]
  0:  .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  1:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  2:  3a 3a 3a 3a 3a 16 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 16 .. 3a 3a 3a 3a 3a 3a .. .. .. .. .. .. .. 16 .. 3a 3a
  3:  3a 3a 3a 3a 3a 16 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 16 .. 3a 3a 3a 3a 3a 3a .. .. .. .. .. .. .. 16 .. 3a 3a
  4:  3a 3a 3a 3a 3a 16 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 16 .. .. 16 .. 3a 3a 3a .. .. .. .. .. .. .. 16 .. 3a 3a
  5:  3a 3a .. 16 .. 16 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 16 .. .. 16 .. 3a 3a 3a .. .. .. 1e .. .. .. 16 .. 3a 3a
  6:  3a 3a .. 16 .. 16 .. 3a 3a 3a 3a 3a 3a 12 .. .. .. .. .. .. .. 16 .. .. 16 .. 3a 3a 3a 3a 3a 3a 3a 3a 3a .. 16 .. 3a 3a
  7:  3a 3a .. 16 .. 16 .. 3a 3a 3a 3a 3a 3a 3a .. .. .. .. .. .. .. .. .. .. 16 .. 3a 3a 3a 3a 3a 3a 3a 3a 3a .. 16 .. 3a 3a
  8:  3a 3a .. 16 .. 16 .. .. .. .. 3a 3a 3a 3a 3a 12 .. .. .. .. .. .. .. .. 16 .. 3a 3a 3a 3a 3a 3a 3a 3a 3a .. 16 .. 3a 3a
  9:  3a 3a .. 16 .. .. .. .. 73 .. 3a 3a 3a 3a 3a 3a .. .. .. .. .. 10 .. .. 16 .. 3a 5f 3a 3a 3a 3a 3a 3a 3a .. 16 .. 3a 3a
[8 lines of game data left out]
 18:  3a 3a .. .. .. .. .. 16 .. 3a 3a 3a .. 16 .. .. .. .. .. .. .. 3a 3a .. 16 .. 3a 3a 3a .. 16 .. .. .. .. .. 16 .. 3a 3a
 19:  3a 3a .. .. .. .. .. 16 .. 3a 3a 3a .. 16 .. .. .. .. .. .. .. 3a 3a .. 16 .. 3a 3a 3a .. 16 .. .. .. .. .. 16 .. 3a 3a
[21 lines of game data left out]
  0:  .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  1:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a .. .. .. .. .. .. .. .. 16 .. 3a 3a
  2:  3a 3a .. 16 .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a .. 16 .. 3a 3a .. .. .. .. .. .. 5e .. .. .. .. .. .. .. .. 16 .. 3a 3a
  3:  3a 3a .. 16 .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a .. 16 .. 3a 3a .. .. .. .. .. .. 5e .. .. .. .. .. .. .. .. 16 .. 3a 3a
  4:  3a 3a .. 16 .. .. .. .. .. .. 3a 3a 3a .. 16 .. .. 16 .. 3a 3a .. .. .. .. .. .. 5e .. .. .. .. .. .. .. .. 16 .. 3a 3a
  5:  3a 3a .. 16 .. .. .. 18 .. .. 3a 3a 3a .. 16 .. .. 16 .. 3a 3a .. .. 1e .. .. .. 5e .. .. .. 92 .. .. .. .. 16 .. 3a 3a
  6:  3a 3a .. 16 .. 3a 3a 3a 3a 3a 3a 3a 3a .. 16 .. .. 16 .. 3a 3a 3a 3a 3a 3a .. 3c 3a .. .. .. 3a 92 .. .. .. 16 .. 3a 3a
  7:  3a 3a .. 16 .. 3a 3a 3a 3a 3a 3a 3a 3a .. 16 .. .. .. .. 3a 3a 3a 3a 3a 3a .. 3a 3a .. .. .. 3a 3a 92 .. .. 16 .. 3a 3a
  8:  3a 3a .. 16 .. 3a 3a 3a 3a 3a 3a 3a 3a .. 16 .. .. .. .. 3a 3a 3a 3a 3a 3a .. 3a 3a .. .. .. .. 16 .. .. .. 16 .. 3a 3a
  9:  3a 3a .. 16 .. 3a 3a 3a 3a 3a 3a 5f 3a .. 16 .. .. .. .. 3a 3a 3a 3a 3a 3a .. 3a 3a 12 .. .. .. 16 .. .. .. 16 .. 3a 3a
[8 lines of game data left out]
 18:  3a 3a 3a 3a 3a .. 16 .. .. .. 3a 3a 3a .. .. .. .. .. .. .. 16 .. 3a 3a 3a .. 16 .. 3a 3a 3a .. 16 .. 3a 3a 3a 3a 3a 3a
 19:  3a 3a 12 .. .. .. .. .. .. .. 3a 3a 3a .. .. .. .. .. .. .. 16 .. 12 12 12 .. 16 .. 3a 3a 3a .. 16 .. 12 16 12 .. 3a 3a
[19 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:19 Runs Bash**

```sh
cd /tmp/h; /tmp/venv/bin/python maps.py 4.2 4.3 4.4; sleep 5; cat f2.log
```

<details><summary>Result</summary>

```text
[4 lines of game data left out]
  2:  3a 3a .. .. .. .. .. .. .. .. 16 .. .. .. .. .. .. .. .. 16 .. .. .. 16 .. .. .. .. .. .. 16 .. .. 16 .. .. 16 .. 16 .. .. .. 3a 3a 3a .. .. 16 .. .. .. 3a 3a 3a .. .. .. .. .. .. .. .. .. .. 12 3a 3a 3a .. .. .. .. .. .. .. .. .. .. 3a 3a
  3:  3a 3a .. .. .. .. .. .. .. .. 16 .. .. .. .. .. .. .. .. 16 .. .. .. 16 .. .. .. .. .. .. 16 .. .. 16 .. .. 16 .. 16 .. .. .. 3a 3a 3a .. .. 16 .. .. .. 3a 3a 3a .. .. .. .. .. .. .. .. .. .. 12 3a 3a 3a .. .. .. .. .. .. .. .. .. .. 3a 3a
  4:  3a 3a .. .. .. .. .. .. .. .. 16 .. .. .. .. .. .. .. .. 16 .. .. .. 16 .. .. .. .. .. .. 16 .. .. 16 .. .. 16 .. 16 .. .. .. .. 16 .. .. .. 16 .. .. .. .. 16 .. .. .. .. .. .. .. .. .. .. .. 12 3a 3a 3a .. .. .. .. .. .. .. .. .. .. 3a 3a
  5:  3a 3a .. .. .. .. .. .. .. .. 16 .. .. .. .. .. .. .. .. 16 .. .. .. 16 .. .. .. .. .. .. 16 .. .. 16 .. .. 16 .. 16 .. .. .. .. 16 .. .. .. 16 .. .. .. .. 16 .. .. .. 12 3a 3a 3a 12 .. .. .. 12 3a 3a 3a .. .. .. .. .. .. .. .. .. .. 3a 3a
  6:  3a 3a .. .. .. .. .. .. .. .. f2 .. .. .. .. .. .. .. .. 16 .. .. .. 16 .. .. .. .. .. .. .. .. .. 16 .. .. 16 .. .. .. .. .. .. 16 .. .. .. 16 .. .. .. .. 16 .. .. .. 12 3a 3a 3a 12 .. .. .. 12 3a 3a 3a .. .. .. .. .. .. .. .. .. .. 3a 3a
  7:  3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 16 .. .. .. .. .. .. .. .. .. .. .. .. .. 16 .. .. 16 .. .. .. .. .. .. 16 .. .. .. f2 .. .. .. .. 16 .. .. .. 12 3a 3a 3a 12 .. .. .. .. 3a 3a 3a .. .. .. .. .. .. .. .. .. .. 3a 3a
  8:  3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 16 .. .. .. .. .. .. 16 .. .. .. .. .. .. .. .. 16 .. 3a 3a 3a 3a 3a 3a 12 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  9:  3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 16 .. .. .. .. .. .. 16 .. .. .. .. .. .. .. .. 16 .. 3a 3a 3a 3a 3a 3a 12 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
 10:  3a 3a .. .. 1d .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 1a .. .. .. .. .. .. .. .. .. .. .. .. .. .. 16 .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a 12 .. .. .. .. .. .. .. .. .. .. .. .. .. .. 19 .. .. 3a 3a
 11:  3a 3a 3a 3a 3a 3a 3a .. .. .. .. .. .. .. 92 .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a 12 .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a 3a
 12:  3a 3a 3a 3a 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a 12 .. .. .. .. 3a 3a 3a .. .. .. .. .. 3a 3a 3a 3a 3a 3a 3a
[5 lines of game data left out]
  0:  .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  1:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  2:  3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  3:  3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  4:  3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  5:  3a 3a .. .. 19 .. .. .. .. .. .. .. .. .. .. 3a 3a
  6:  3a 3a 3a 3a 3a 3a 3a .. .. .. .. .. .. .. .. 3a 3a
  7:  3a 3a 3a 3a 3a 3a 3a .. .. .. .. .. .. .. .. 3a 3a
  8:  3a 3a 3a 3a 3a 3a 3a 3a 3a .. .. .. .. .. .. 3a 3a
  9:  3a 3a 3a 3a 3a 3a 3a 3a 3a .. .. .. .. .. .. 3a 3a
 10:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a .. .. .. .. 3a 3a
 11:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a .. .. .. .. 3a 3a
 12:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a .
… 66 more lines
```

</details>

**05:20 Runs Bash**

```sh
cd /tmp/h; /tmp/venv/bin/python - <<'E'
import pickle
R=pickle.load(open('/tmp/h/rooms.pkl','rb'))
for k in [(0,0),(6,6),(5,0),(5,2),(9,0),(4,0),(4,1),(4,2),(4,3),(4,4),(12,0),(12,2),(12,3),(12,5),(12,6),(12,8),(12,9),(12,10),(14,0),(14,1),(14,2)]:
    m=R[k]['ram']; print('%x.%x'%k,[('%d:%02x'%(i,m[0x81a8+i]),int(m[0x81b0+i]),int(m[0x81b8+i])&127) for i in range(8)])
E
cat f2.log; date
```

<details><summary>Result</summary>

```text
0.0 [('0:10', 12, 15), ('1:20', 3, 20), ('2:30', 21, 20), ('3:66', 12, 25), ('4:50', 21, 10), ('5:60', 3, 10), ('6:70', 12, 5), ('7:08', 3, 25)]
6.6 [('0:00', 0, 0), ('1:00', 0, 0), ('2:00', 0, 0), ('3:00', 5, 9), ('4:40', 23, 9), ('5:00', 0, 0), ('6:00', 0, 0), ('7:00', 0, 0)]
5.0 [('0:00', 0, 0), ('1:00', 0, 0), ('2:00', 0, 0), ('3:00', 0, 0), ('4:00', 15, 6), ('5:52', 29, 10), ('6:51', 1, 10), ('7:00', 0, 0)]
5.2 [('0:90', 50, 15), ('1:00', 0, 0), ('2:00', 0, 0), ('3:00', 0, 0), ('4:5a', 2, 7), ('5:50', 1, 26), ('6:5b', 58, 2), ('7:5b', 58, 23)]
9.0 [('0:00', 7, 1), ('1:00', 7, 2), ('2:00', 7, 3), ('3:00', 7, 4), ('4:40', 7, 5), ('5:92', 15, 58), ('6:91', 15, 20), ('7:00', 7, 6)]
4.0 [('0:00', 32, 4), ('1:40', 5, 22), ('2:40', 18, 19), ('3:00', 0, 0), ('4:66', 5, 34), ('5:46', 23, 32), ('6:41', 0, 0), ('7:00', 0, 0)]
4.1 [('0:40', 0, 0), ('1:45', 34, 30), ('2:00', 23, 4), ('3:00', 0, 0), ('4:00', 0, 0), ('5:00', 0, 0), ('6:42', 7, 4), ('7:45', 0, 0)]
4.2 [('0:00', 0, 0), ('1:43', 75, 9), ('2:41', 0, 0), ('3:00', 0, 0), ('4:48', 74, 1), ('5:47', 4, 9), ('6:48', 28, 9), ('7:45', 0, 0)]
4.3 [('0:00', 0, 0), ('1:42', 4, 4), ('2:00', 0, 0), ('3:00', 0, 0), ('4:00', 0, 0), ('5:00', 0, 0), ('6:00', 0, 0), ('7:44', 0, 0)]
4.4 [('0:c0', 11, 94), ('1:49', 4, 94), ('2:00', 0, 0), ('3:00', 0, 0), ('4:00', 0, 0), ('5:00', 0, 0), ('6:00', 0, 0), ('7:00', 7, 1)]
c.0 [('0:44', 5, 7), ('1:c2', 195, 7), ('2:00', 0, 0), ('3:00', 0, 0), ('4:00', 0, 0), ('5:00', 0, 0), ('6:00', 0, 0), ('7:c1', 67, 10)]
c.2 [('0:c3', 6, 53), ('1:c0', 5, 7), ('2:00', 0, 0), ('3:00', 0, 0), ('4:00', 0, 0), ('5:00', 0, 0), ('6:00', 0, 0), ('7:00', 0, 0)]
c.3 [('0:c2', 5, 8), ('1:c5', 195, 8), ('2:00', 0, 0), ('3:00', 0, 0), ('4:00', 0, 0), ('5:00', 0, 0), ('6:00', 0, 0), ('7:c4', 29, 2)]
c.5 [('0:c6', 14, 119), ('1:c3', 4, 7), ('2:00', 0, 0), ('3:00', 0, 0), ('4:00', 0, 0), ('5:00', 0, 0), ('6:00', 0, 0), ('7:00', 0, 0)]
c.6 [('0:c5', 5, 7), ('1:c7', 153, 1), ('2:c8', 195, 7), ('3:00', 0, 0), ('4:00', 0, 0), ('5:00', 0, 0), ('6:00', 0, 0), ('7:00', 0, 0)]
c.8 [('0:c0', 0, 0), ('1:c9', 195, 7), ('2:c6', 5, 7), ('3:00', 0, 0), ('4:00', 0, 0), ('5:00', 0, 0), ('6:00', 0, 0), ('7:00', 0, 0)]
c.9 [('0:ca', 195, 7), ('1:c8', 5, 7), ('2:00', 0, 0), ('3:00', 0, 0), ('4:00', 0, 0), ('5:00', 0, 0), ('6:00', 0, 0), ('7:00', 0, 0)]
c.a [('0:c9', 4, 5), ('1:e0', 188, 5), ('2:00', 0, 0), ('3:00', 0, 0), ('4:00', 0, 0), ('5:00', 0, 0), ('6:00', 0, 0), ('7:00', 0, 0)]
e.0 [('0:00', 4, 10), ('1:e1', 3, 10), ('2:00', 2, 10), ('3:00', 0, 0), ('4:00', 0, 0), ('5:00', 0, 0), ('6:00', 0, 0), ('7:00', 0, 0)]
e.1 [('0:e2', 0, 0), ('1:00', 25, 10), ('2:00', 0, 0), ('3:00', 0, 0), ('4:00', 0, 0), ('5:00', 0, 0), ('6:00', 0, 0), ('7:00', 0, 0)]
e.2 [('0:00', 4, 11), ('1:00', 0, 0), ('2:00', 0, 0), ('3:00', 0, 0), ('4:00', 0, 0), ('5:00', 0, 0), ('6:00', 0, 0), ('7:00', 0, 0)]
  start est 396.0
  step 0 n 3 best -395.4 x 120 y 30 vx 1 vy 1 st 2 room 5.2 1047 fps
  step 40 n 150 best -272.4 x 358 y 43 vx 2 vy 0 st 2 room 5.2 28149 fps
  step 80 n 150 best -157.3 x 587 y 48 vx 2 vy 0 st 0 room 5.2 27526 fps
  step 120 n 150 best -22.8 x 795 y 176 vx -2 vy 0 st 0 room 5.2 26426 fps
Fri Dec 25 22:20:01 MST 2026
Shell cwd was reset to /w/project
```

</details>

**05:20 Opus**

While that leg runs, I'm adding spikes and one-way doors between rooms to the route estimator, then queueing the chain rooms.

**05:20 Runs Bash**

```sh
cd /tmp/h && python3 -I - <<'E'
p='/w/project/harness/field.py'; s=open(p).read()
s=s.replace("spring=()):","warps=(), hazard=(0x12,)):").replace("        hc = 16.0 / vx","        haz = np.isin(t, hazard)\n        W = {}\n        for a, b, c in warps: W.setdefault(tuple(b), []).append((tuple(a), c))\n        hc = 16.0 / vx")
s=s.replace("and (y == 0 or not solid[y - 1, x])","and not haz[y, x] and (y == 0 or not solid[y - 1, x])")
s=s.replace("            if j == jmax and ok(x, y)","            for (a, c) in W.get((x, y), ()):\n                for jj in range(N):\n                    if d + c < D[a[1], a[0], jj]: D[a[1], a[0], jj] = d + c; heapq.heappush(q, (d + c, a[0], a[1], jj))\n            if j == jmax and ok(x, y)")
open(p,'w').write(s)
s=open('first.py').read()
s=s.replace("goal=goalf or","""if goalf is None and warp: goalf=lambda f:(f[:,10]!=0)
    goal=goalf or""").replace("goalf=None,resume=True","goalf=None,warp=False")
open('first.py','w').write(s)
E
cat > f3.py <<'E'
from first import *; import first
first.live.status('searching','First run: through the chain rooms, looking for the switch that opens the gate')
begin('/tmp/h/first.txt')
def room(): wait(first.seq); return r16(0x819c)<<4|r16(0x819e)
print('start in %x'%room(), 'hearts',r16(0xa5d6), flush=True)
W40=[((5,23),(18,20),20),((18,20),(5,23),20)]
import sys
def until_switch(name,tiles,warps=()):
    while True:
        r8_0=r8(0xc394)
        g=lambda f:(f[:,11]==0)|((f[:,10]!=0))
        if not seg(name,0,tiles,goalf=g,maxsteps=700,width=200,k=2,warps=warps): return False
        wait(first.seq)
        if r8(0xc394)==0: return True
def until_room(name,target,tiles,warps=()):
    while True:
        if not seg(name,target,tiles,goalf=lambda f:(f[:,10]!=0),maxsteps=900,width=200,k=2,warps=warps): return False
        if room()==target: return True
ok=until_switch('4.0 switch',[(26,12),(27,12)],W40)
ok=ok and until_room('4.0 door',0x41,[(32,5)],W40)
first.bm.close()
E
date; cat f2.log | tail -5; ps aux | grep f2.py | head -2
```

<details><summary>Result</summary>

```text
Fri Dec 25 22:20:30 MST 2026
  step 200 n 150 best -22.8 x 803 y 176 vx 2 vy 0 st 0 room 5.2 25620 fps
  step 240 n 150 best -22.8 x 800 y 176 vx -2 vy 0 st 0 room 5.2 25856 fps
  step 280 n 150 best -23.3 x 798 y 172 vx -2 vy -4 st 1 room 5.2 25915 fps
  step 320 n 150 best -22.8 x 793 y 176 vx 2 vy 0 st 0 room 5.2 26243 fps
  step 360 n 150 best -23.3 x 794 y 172 vx 2 vy -4 st 1 room 5.2 26433 fps
user      5511  7.7  0.3 1727328 261940 ?      S    22:19   0:03 /tmp/venv/bin/python f2.py
user      5553 69.9  0.1 1720756 67804 ?       R    22:19   0:35 /tmp/venv/bin/python f2.py
Shell cwd was reset to /w/project
```

</details>

**05:20 Opus**

The estimator thought Gomez could drop through one-way platforms, so the search got stuck standing on one. Fixing that and restarting the leg.

**05:20 Runs Bash**

```sh
cd /tmp/h && pkill -f f2.py; python3 -I - <<'E'
p='/w/project/harness/field.py'; s=open(p).read()
s=s.replace("            if j == 0:\n","            if j == 0 and T[y, x] not in (1, 0xb, 0xc):\n")
open(p,'w').write(s)
E
/tmp/venv/bin/python - <<'E'
s=open('/tmp/h/f2.py').read().replace("maxsteps=900,width=150,k=3","maxsteps=400,width=200,k=3")
open('/tmp/h/f2.py','w').write(s)
E
(timeout 55 /tmp/venv/bin/python f2.py > f2.log 2>&1); cat f2.log
```

<details><summary>Result</summary>

```text
  start est 452.0
  step 0 n 3 best -451.4 x 120 y 30 vx 1 vy 1 st 2 room 5.2 3193 fps
  step 40 n 200 best -328.4 x 358 y 43 vx 2 vy 0 st 2 room 5.2 26797 fps
  step 80 n 200 best -223.9 x 569 y 35 vx 2 vy 2 st 2 room 5.2 24064 fps
  step 120 n 200 best -69.8 x 810 y 176 vx 2 vy 0 st 0 room 5.2 24493 fps
5.2 stove ok 420 frames, total 2216 26.6s
hearts 1
  start est 8.0
  step 0 n 3 best -6.9 x 111 y 16 vx -1 vy 0 st 2 room 9.0 282003613 fps
  step 40 n 600 best -24.8 x 116 y 80 vx -2 vy -4 st 2 room 9.0 60513 fps
  step 80 n 600 best -44.3 x 134 y 108 vx 2 vy 4 st 2 room 9.0 36648 fps
Shell cwd was reset to /w/project
```

</details>

**05:22 Opus thinks**

> Gomez reaches the Furnace with 1 heart, 17 pixels below the exit, and the disassembly shows the first try failed because skidding left while facing right counts as standing. I'm rebuilding the search with wider beams to find that precise 2-frame sequence.

**05:22 Runs Bash**

```sh
cd /tmp/h && cat >> /w/project/harness/tas.c <<'E'
/* second pass: only the survivors are played again and saved */
void tas_commit(const uint8_t *parents, uint8_t *children, uint64_t stride, const int32_t *lst, int n, int k) {
  for (int i = 0; i < n; i++) {
    tas_load(parents + (uint64_t)lst[i * 3 + 1] * stride);
    for (int j = 0; j < k; j++) tas_frame(lst[i * 3 + 2]);
    tas_save(children + (uint64_t)lst[i * 3] * stride);
  }
}
E
TASONLY=1 /w/project/harness/build.sh /tmp/h/src /tmp/h
python3 -I - <<'E'
p='/w/project/harness/beam.py'; s=open(p).read()
s=s.replace("cap = width * nact\n        self.pm = mmap.mmap(-1, width * STRIDE); self.cm = mmap.mmap(-1, cap * STRIDE)","cap = width * nact  # states are kept for the beam only; children are played twice, the second time if they survive\n        self.pm = mmap.mmap(-1, width * STRIDE); self.cm = mmap.mmap(-1, width * STRIDE)")
s=s.replace("""            lst, na, k = m
""","""            if m[0] == 'c':
                _, src, dst, arr, k = m
                L.tas_commit(ctypes.c_void_p(src), ctypes.c_void_p(dst), ctypes.c_uint64(STRIDE), arr.ctypes.data_as(ctypes.c_void_p), len(arr), k)
                pipe.send(1); continue
            lst, na, k = m
            if self.P != self.P0 and False: pass
""").replace("            if self.P != self.P0 and False: pass\n","")
s=s.replace("""                L.tas_expand(ctypes.c_void_p(self.P + i * STRIDE), ctypes.c_void_p(self.A), na, k,
                             ctypes.c_void_p(self.C + i * na * STRIDE), ctypes""","""                L.tas_expand(ctypes.c_void_p(src0 + i * STRIDE), ctypes.c_void_p(self.A), na, k,
                             None, ctypes""")
s=s.replace("            lst, na, k = m\n","            lst, na, k, src0 = m\n")
s=s.replace("len(acts), k))\n","len(acts), k, self.P))\n")
s=s.replace("""    def set_parent(self""","""    def commit(self, lst, k):
        \"\"\"play the chosen (parent, action) pairs again and keep their states as the next beam\"\"\"
        a = np.array(lst, np.int32).reshape(-1, 3); used = []
        for w in range(self.procs):
            part = a[w::self.procs]
            if len(part): self.pipes[w].send(('c', self.P, self.C, np.ascontiguousarray(part), k)); used.append(w)
        for w in used: self.pipes[w].recv()
        self.frames += len(a) * k
        self.P, self.C = self.C, self.P
    def set_parent(self""")
s=s.replace("""    def child(self, i):
        b = ctypes.create_string_buffer(SZ); ctypes.memmove(b, self.C + i * STRIDE, SZ); return b
""","""    def child(self, i, acts, k):
        \"\"\"the state after child i of the last expansion\"\"\"
        old = tas.save(); b = ctypes.create_string_buffer(SZ); ctypes.memmove(b, self.P + i // len(acts) * STRIDE, SZ)
        tas.load(b)
        for _ in range(k): tas.frame(acts[i % len(acts)])
        b = tas.save(); tas.load(old); return b
""")
s=s.replace("seq, self.child(c), f[c]","seq, self.child(c, acts, k), f[c]")
s=s.replace("            for i, c in enumerate(keep): ctypes.memmove(self.P + i * STRIDE, self.C + c * STRIDE, SZ)\n","            self.commit([(i, c // na, acts[c % na]) for i, c in enumerate(keep)], k)\n")
open(p,'w').write(s)
s=open('first.py').read(); s=s.replace("bm=Beam(600,8,6)","bm=Beam(5000,10,6)"); open('first.py','w').write(s)
E
cat > f2.py <<'E'
from first import *; import first
begin('/tmp/h/first.txt'); wait(first.seq)
print('hearts',r16(0xa5d6),'x',s16(0x8042)+s16(0xc626),'y',s16(0x8044)+s16(0xc628),flush=True)
ok=seg('9.0 chimney',0x40,[(7,1),(8,1)],acts=[mask(a) for a in ('R','L','.','RB','LB','B','LR')],maxsteps=45,width=5000,k=1,air=[(7,r) for r in range(1,6)])
first.bm.close()
E
timeout 58 /tmp/venv/bin/python f2.py
```

<details><summary>Result (failed)</summary>

```text
Exit code 124
hearts 1 x 112 y 16
  start est 8.0
  step 0 n 4 best -6.9 x 111 y 16 vx -1 vy 0 st 2 room 9.0 841 fps
  step 40 n 5000 best -20.8 x 108 y 80 vx -2 vy -4 st 2 room 9.0 21121 fps
```

</details>

**05:23 Runs Bash**

```sh
cd /tmp/h && cat > wj.py <<'E'
# is there any landing on the chimney's left wall? plain breadth-first, nothing thrown away
from first import *; import first
begin('/tmp/h/first.txt'); wait(first.seq); s0=save()
A=[mask(a) for a in ('R','L','.','B','RB','LB')]
fr=np.zeros((len(A),20),np.int32); par=[(s0,b'')]; seen=set(); 
acts=(tas.ctypes.c_uint8*len(A))(*A)
bm.set_parent(0,s0); hist=[b'']; n=1; hits=[]
import time; t=time.time()
for step in range(34):
    f=bm.expand(n,A,1).copy(); keep=[]; nh=[]
    for c in range(len(f)):
        key=(f[c,16],f[c,17])
        if key in seen: continue
        seen.add(key)
        if f[c,4]==0 or (f[c,8]!=9): hits.append((step,hist[c//len(A)]+bytes([A[c%len(A)]]),f[c][:16].tolist()))
        if f[c,1]>84: continue
        keep.append(c)
    print(step,'states',len(keep),'landings',len(hits),'y',f[:,1].min(),f[:,1].max(),flush=True)
    if len(keep)>5000: 
        # keep the ones that can still matter: spread over x, vx, skid
        rng=np.random.default_rng(step); keep=list(rng.permutation(keep)[:5000])
    nh=[hist[c//len(A)]+bytes([A[c%len(A)]]) for c in keep]
    if not keep: break
    bm.commit([(i,c//len(A),A[c%len(A)]) for i,c in enumerate(keep)],1); hist=nh; n=len(keep)
    if time.time()-t>45: break
for h in hits[:12]: print(h[0],' '.join(name(b) for b in h[1]),h[2])
pickle.dump(hits,open('/tmp/h/wj.pkl','wb')); bm.close()
E
timeout 58 /tmp/venv/bin/python wj.py
```

<details><summary>Result</summary>

```text
0 states 3 landings 0 y 16 16
1 states 9 landings 0 y 16 16
2 states 23 landings 0 y 16 16
3 states 55 landings 0 y 17 17
4 states 121 landings 0 y 18 18
5 states 243 landings 0 y 20 20
6 states 414 landings 0 y 22 22
7 states 608 landings 0 y 24 24
8 states 851 landings 0 y 26 26
9 states 1164 landings 0 y 29 29
[8 lines of game data left out]
18 states 6346 landings 0 y 61 61
19 states 6571 landings 0 y 65 65
20 states 6815 landings 0 y 69 69
21 states 6917 landings 0 y 73 73
22 states 7035 landings 0 y 77 77
23 states 7137 landings 0 y 81 81
24 states 0 landings 0 y 85 85
Shell cwd was reset to /w/project
```

</details>

### 05:23 To Opus

```text
<agent-message from="aac22b7da9c9b1ffe">
harness/render.py works, your RAM map is in it, and the page now shows real maps of every room with the walked path on them. What it needs from you, all optional but visible on camera:
- Path so far: `/tmp/venv/bin/python /w/project/harness/render.py /tmp/h/first.txt --path` (1 s, any movie, complete or not) draws Gomez's way into the room maps. Run it whenever the movie grows.
- Splits: `render.py <movie> --splits` prints start/frames per room, which is what live.route() wants. All rooms are still 'ahead' on the page except the Furnace; 5 rooms look done in first.txt, so call live.route() with status 'done' + frames for those.
- Pictures: during long searches nothing new appears. A live.shot(picture(), frame, room, 'what he tries') every ~5 s from one worker keeps the big screen alive. Take it before the door's fade starts, the last one (0:36.98) is nearly black.
- Text: room ids like "9.0" and "reach 90" are turned into names by the page, no need to change them.
- First complete run: call route() with the final splits, live.run_confirmed(frame, what, movie), then `render.py <movie> --end <confirmed frame>`. That writes site/media/run.mp4 + run.json and cuts the 60 s film (site/media/film.mp4). About 1-2 min with 3 threads for a 4 min run. Checked: picture and sound are frame-exact against the emulator.
- The film's cuts come from the splits by default; override with site/data/cuts.json {"seconds":60,"cuts":[[from,to],...]} in run frames, then `render.py --film`.
Send me the ending flag when you have it. If the route gets rooms I have no map for, tell me the ids. I go on with the film, the finished state and the design.
</agent-message>
```

**05:24 Runs Bash**

```sh
cd /tmp/h && cat > wj2.py <<'E'
from first import *; import first, collections
begin('/tmp/h/first.txt'); wait(first.seq); s0=save(); bm.close()
print('c69c',r16(0xc69c),'st',r16(0xc612),'801e',r16(0x801e),r16(0x8020),'8042',r16(0x8042),'c626',s16(0xc626),'8044',r16(0x8044),'c628',s16(0xc628),'bounds',[r16(k) for k in (0x8194,0x8196,0x8198,0x819a)])
def go(seq):
    load(s0)
    for i,b in enumerate(seq.split()):
        frame(mask(b)); 
        print(i,b,'x',s16(0x8042)+s16(0xc626),'y',s16(0x8044)+s16(0xc628),'vx',s16(0x8046),'vy',s16(0x8048),'st',r16(0xc612),'jc',s16(0xc69e),'sk',r16(0xc5dc),'face',r16(0xc69c),'8044',r16(0x8044),'| foot types',[r8(0xc664+0x14+i) for i in range(20)] if i in(9,10,11) else '')
go('L L L L L L R R R R R R R R R')
E
/tmp/venv/bin/python wj2.py
```

<details><summary>Result</summary>

```text
c69c 0 st 2 801e 0 1 8042 0 c626 112 8044 16 c628 0 bounds [0, 0, 1, 48]
0 L x 111 y 16 vx -1 vy 0 st 2 jc -2 sk 14 face 1 8044 16 | foot types 
1 L x 110 y 16 vx -1 vy 0 st 2 jc -3 sk 14 face 1 8044 16 | foot types 
2 L x 109 y 16 vx -1 vy 0 st 2 jc -4 sk 14 face 1 8044 16 | foot types 
3 L x 108 y 17 vx -1 vy 1 st 2 jc -5 sk 14 face 1 8044 16 | foot types 
4 L x 106 y 18 vx -2 vy 1 st 2 jc -6 sk 22 face 1 8044 16 | foot types 
5 L x 106 y 20 vx 0 vy 2 st 2 jc -7 sk 0 face 1 8044 16 | foot types 
6 R x 107 y 22 vx 1 vy 2 st 2 jc -8 sk 14 face 0 8044 16 | foot types 
7 R x 108 y 24 vx 1 vy 2 st 2 jc -9 sk 14 face 0 8044 16 | foot types 
8 R x 109 y 26 vx 1 vy 2 st 2 jc -10 sk 14 face 0 8044 16 | foot types 
9 R x 110 y 29 vx 1 vy 3 st 2 jc -11 sk 14 face 0 8044 16 | foot types [2, 2, 0, 0, 2, 2, 0, 0, 2, 2, 0, 0, 2, 2, 0, 0, 2, 2, 0, 0]
10 R x 112 y 32 vx 2 vy 3 st 2 jc -12 sk 22 face 0 8044 16 | foot types [2, 0, 0, 2, 2, 0, 0, 2, 2, 0, 0, 2, 2, 0, 0, 2, 2, 0, 0, 2]
11 R x 114 y 35 vx 2 vy 3 st 2 jc -13 sk 22 face 0 8044 16 | foot types [2, 0, 0, 2, 2, 0, 0, 2, 2, 0, 0, 2, 2, 0, 0, 2, 0, 0, 0, 0]
12 R x 116 y 38 vx 2 vy 3 st 2 jc -14 sk 22 face 0 8044 16 | foot types 
13 R x 118 y 41 vx 2 vy 3 st 2 jc -15 sk 22 face 0 8044 16 | foot types 
14 R x 118 y 45 vx 0 vy 4 st 2 jc -16 sk 0 face 0 8044 16 | foot types
Shell cwd was reset to /w/project
```

</details>

**05:25 Opus thinks**

> The breadth-first test rules out the wall jump: Gomez's head sample lands one pixel short at normal speed. I'm now checking how the title screen's attract demo sets the room number, which the new-game code reads.

**05:25 Runs Bash**

```sh
cd /tmp/h && grep -n 'ffc476\|ffd900\|ffd906\|ffd908' dis.txt; awk '/^0834/,/^083600/' dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g' | grep -n '' | sed -n '1,110p'; python3 -I - <<'E'
rom=open('/w/rom/addams.bin','rb').read(); import struct
p=[struct.unpack('>I',rom[0x82208+4*i:0x8220c+4*i])[0] for i in range(6)]
print([hex(x) for x in p])
for x in p:
    if x<0x100000: print(hex(x),[hex(v) for v in struct.unpack('>8H',rom[x:x+16])])
E
```

<details><summary>Result</summary>

```text
[31 lines of game data left out]
['0x8279c', '0x82d54', '0x82218', '0x82eec', '0x80000', '0x40000']
0x8279c ['0x1', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0']
0x82d54 ['0x4', '0x4', '0x7', '0x0', '0x0', '0x0', '0x0', '0x0']
0x82218 ['0x8', '0x0', '0x4', '0x0', '0x0', '0x0', '0x0', '0x0']
0x82eec ['0xb', '0x8', '0x5', '0x0', '0x0', '0x0', '0x0', '0x0']
[1 line of game data left out]
0x40000 ['0x0', '0x95c', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0']
Shell cwd was reset to /w/project
```

</details>

**05:25 Opus**

This looks big. One of the four attract demos plays in room 4.4, the Chain of Coins, right before the caves and past every chain room. I need to see exactly how a demo starts and ends.

**05:25 Runs Bash**

```sh
cd /tmp/h && F() { awk "/^$1/,/^$2/" dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'; }; sed -n 7462,7500p dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'; echo ---8; sed -n 7715,7825p dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'; echo ---; sed -n 8785,8900p dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'
```

<details><summary>Result</summary>

```text
[10 lines of game data left out]

; <- 78ce2 78ce8
[40 lines of game data left out]

; <- 83992
[92 lines of game data left out]

; <- 83978
[49 lines of game data left out]

; <- 85cce
[69 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:25 Opus thinks**

> The demo route is closed, since button presses reset the flag and the password screen is forbidden, but the same code calls the ending routine at 85c90 when c6f6 equals 5. Next I'll find out what can set c6f6.

**05:25 Runs Bash**

```sh
cd /tmp/h && grep -n 'ffc6f6' dis.txt; grep -n '85c90\|85cb0' dis.txt | head; F2() { sed -n "$1,$2p" dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'; }; L=$(grep -n '^083ede' dis.txt | cut -d: -f1); F2 $((L-3)) $((L+130)); echo; L=$(grep -n '^086416' dis.txt | cut -d: -f1); F2 $((L-2)) $((L+90))
```

<details><summary>Result</summary>

```text
[141 lines of game data left out]

; <- 8402a 840ac
[1 line of game data left out]


; <- 78bd0
[91 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:25 Runs Bash**

```sh
python3 -I - <<'E'
rom=open('/w/rom/addams.bin','rb').read()
# every place that mentions a RAM word by absolute address, code found by the disassembler or not
for a in (0xc6f6,0xa5e2,0xa5dc,0x819c,0x819e,0xc626,0x8042,0xc476):
    hits=[]
    for pat in (bytes([0xff,0xff,a>>8,a&255]),bytes([0,0xff,a>>8,a&255])):
        i=rom.find(pat)
        while i>=0:
            if i%2==0: hits.append(i)
            i=rom.find(pat,i+1)
    print(hex(a),len(hits),[hex(h-2) for h in sorted(hits)][:70])
E
```

<details><summary>Result</summary>

```text
0xc6f6 13 ['0x78be6', '0x83fc4', '0x83fd6', '0x83fe8', '0x83ffa', '0x84006', '0x84144', '0xf7a7e', '0xf82fe', '0xf8db4', '0xf94a6', '0xf9eba', '0xfbf96']
0xa5e2 52 ['0x7bb50', '0x7bb5a', '0x7bcf6', '0x7bd00', '0x7c200', '0x7c318', '0x7c322', '0x7c328', '0x7c334', '0x7ca62', '0x7e4ec', '0x7e8d4', '0x7eaa2', '0x7ebf2', '0x7ec42', '0x7edac', '0x7edd2', '0x7ee0e', '0x7eeee', '0x7ef8e', '0x7efd8', '0x7f32c', '0x7f3e6', '0x7f414', '0x7f452', '0x7f48c', '0x7f4ac', '0x7f4b8', '0x7f4ec', '0x7f54e', '0x7fa94', '0x7fc3c', '0x7ff02', '0x7ff48', '0x801e2', '0x8…
0xa5dc 11 ['0x78a30', '0x7d7fa', '0x7d9e8', '0x7eb6a', '0x7eba2', '0x7f472', '0x7f47a', '0x7f83c', '0x7f866', '0x8218c', '0x84928']
0x819c 58 ['0x78a00', '0x78a66', '0x78ad0', '0x78b52', '0x78c26', '0x78c44', '0x78d64', '0x7a2ea', '0x7b292', '0x7b77c', '0x7b7b4', '0x7b868', '0x7b8ba', '0x7b930', '0x7bd8a', '0x7c410', '0x7c9dc', '0x7e458', '0x7e728', '0x7e73a', '0x7fce2', '0x7fd22', '0x7fdbc', '0x7fdce', '0x801a8', '0x80b46', '0x814f0', '0x81c02', '0x81df4', '0x81efa', '0x82144', '0x821e8', '0x8381a', '0x8384c', '0x83a20', '0x8…
0x819e 45 ['0x78a08', '0x78a5c', '0x78adc', '0x78d6a', '0x7a2f0', '0x7b786', '0x7b7bc', '0x7b872', '0x7b8c4', '0x7b938', '0x7c418', '0x7c508', '0x7e718', '0x7e722', '0x7fcee', '0x7fcfe', '0x7fd14', '0x7fdac', '0x7fdb6', '0x801b0', '0x80b4e', '0x814f8', '0x81c0a', '0x81dfc', '0x81f02', '0x8211e', '0x8214c', '0x821ee', '0x83820', '0x83854', '0x83a28', '0x83f08', '0x83f46', '0x840fe', '0x85d52', '0x8…
0xc626 34 ['0x7c132', '0x7c17e', '0x7c1f2', '0x7caf0', '0x7cb0c', '0x7dcb8', '0x7e25e', '0x7e2ba', '0x7e2ca', '0x7e2d4', '0x7e2e4', '0x7e3de', '0x7e43a', '0x7e442', '0x7e52c', '0x7e5b2', '0x7e868', '0x7e90e', '0x7ed16', '0x7f11c', '0x7f124', '0x7f146', '0x7f14e', '0x7f654', '0x7f9da', '0x7fa00', '0x804d4', '0x804ea', '0x8051a', '0x80548', '0x8056e', '0x805ec', '0x86152', '0x868fe']
0x8042 73 ['0x78a90', '0x78b24', '0x7b7a0', '0x7b804', '0x7b90c', '0x7bf4e', '0x7c138', '0x7c352', '0x7c3a0', '0x7c3d4', '0x7c672', '0x7c686', '0x7c6f6', '0x7c744', '0x7c792', '0x7ca32', '0x7caea', '0x7cb06', '0x7dbca', '0x7dc08', '0x7e0c4', '0x7e0ca', '0x7e0d2', '0x7e0da', '0x7e24e', '0x7e526', '0x7e862', '0x7e908', '0x7ed10', '0x804ba', '0x804e2', '0x804f8', '0x8050c', '0x80528', '0x80540', '0x8…
0xc476 11 ['0x789bc', '0x789c8', '0x789da', '0x789f0', '0x8215c', '0x8399c', '0x839d8', '0x83a50', '0x83a60', '0x83b22', '0x83b2c']
```

</details>

**05:26 Opus thinks**

> The Judge has to be beaten, since `c6f6` is written only by the boss objects, and the path into the Chain Room is still unclear. I'm next checking how the Music Room gate is meant to open and whether any special-case room code exists.

**05:26 Runs Bash**

```sh
cd /tmp/h && F2() { sed -n "$1,$2p" dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'; }; for a in 079eae 07a2dc 07b27c 0842d6 0843ca; do L=$(grep -n "^$a" dis.txt | cut -d: -f1); echo "== $a"; F2 $((L)) $((L+75)); done
```

<details><summary>Result</summary>

```text
== 079eae
sed: -e expression #1, char 5: invalid usage of line address 0
== 07a2dc
[33 lines of game data left out]

; <- 78afe
[143 lines of game data left out]

; <- 7bb44
[127 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:26 Runs Bash**

```sh
python3 -I - <<'E'
rom=open('/w/rom/addams.bin','rb').read()
import struct
# object scripts: what do the bytes around the writes of c6f6 look like, and other RAM words those scripts write
for h in (0xf7a7e,0xf82fe,0xf8db4,0xf94a6,0xf9eba,0xfbf96):
    print(hex(h),' '.join('%04x'%v for v in struct.unpack('>16H',rom[h-12:h+20])))
print('jump table for script ops 7cb90:')
for i in range(48):
    a=struct.unpack('>I',rom[0x7cb90+4*i:0x7cb94+4*i])[0]; print(i+1,hex(a),end='  ')
E
cd /tmp/h; grep -n '^07c8b0\|^07c8b\|^07c9dc' dis.txt
```

<details><summary>Result</summary>

```text
[6 lines of game data left out]
jump table for script ops 7cb90:
1 0x7c8b0  2 0x7c8b4  3 0x7c8e8  4 0x7c8f2  5 0x7c8f8  6 0x7c916  7 0x7c922  8 0x7c970  9 0x7c97e  10 0x7c984  11 0x7c990  12 0x7c9a0  13 0x7c9b0  14 0x7c9c0  15 0x7c9d0  16 0x7c9da  17 0x7c9e8  18 0x7ca00  19 0x7ca06  20 0x7ca0c  21 0x7ca1e  22 0x7ca26  23 0x7ca76  24 0x7ca90  25 0x7cae0  26 0x7caea  27 0x7cb06  28 0x7cb22  29 0x7cb30  30 0x7cb3a  31 0x7cb40  [game data left out]0x24000ff  46 0x3…
```

</details>

**05:26 Runs Bash**

```sh
cd /tmp/h && /tmp/venv/bin/python - <<'E'
import re,struct
from capstone import *
rom=open('/w/rom/addams.bin','rb').read(); md=Cs(CS_ARCH_M68K,CS_MODE_M68K_000)
for i in md.disasm(rom[0x7c8b0:0x7cb90],0x7c8b0): print(f'{i.address&0xfff:03x} {i.mnemonic} {i.op_str}'.replace('.l','').replace('$ff',''))
E
```

<details><summary>Result</summary>

```text
[216 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:26 Runs Bash**

```sh
cd /tmp/h && cat > script.py <<'E'
import struct,sys
rom=open('/w/rom/addams.bin','rb').read()
W=lambda a:struct.unpack('>H',rom[a:a+2])[0]; SW=lambda a:struct.unpack('>h',rom[a:a+2])[0]; LL=lambda a:struct.unpack('>I',rom[a:a+4])[0]
OPS={1:('goto','L'),2:('w24_dir_dx_dy','WWWWWW'),3:('anim','L'),4:('face','W'),5:('die_cleartile',''),6:('die',''),7:('tile==','WWW'),8:('call','L'),9:('ret',''),10:('bra','R'),11:('if_flag','R'),12:('if_not','R'),13:('if_hit','R'),14:('if_nohit','R'),15:('t17==','W'),16:('area==','W'),17:('scrx==','W'),18:('hide',''),19:('show',''),20:('box','WWWW'),21:('poke','WL'),22:('snd','WW'),23:('orbit','W…
def ptr(t): return LL(0x7cd56+4*(t-0x58))
def dump(a,maxn=80,seen=None):
    seen=set() if seen is None else seen; todo=[a]; out=[]
    while todo and len(out)<maxn:
        p=todo.pop(0)
        while p not in seen and len(out)<maxn:
            seen.add(p); w=SW(p); p0=p; p+=2
            if w>=0: out.append(f'{p0:x}: move {w}f dx {SW(p)} dy {SW(p+2)}'); p+=4; continue
            n=-w
            if n not in OPS: out.append(f'{p0:x}: ?? {w}'); break
            nm,ar=OPS[n]; args=[]
            for c in ar:
                if c=='W': args.append(SW(p)); p+=2
                elif c=='L': args.append(LL(p)); p+=4
                elif c=='R': r=SW(p); p+=2; args.append(p+r-4)
            out.append(f'{p0:x}: {nm} '+' '.join(hex(v) if v>4096 else str(v) for v in args))
            if n in(1,10): todo.append(args[0]); break
            if n in(11,12,13,14,8): todo.append(args[0])
            if n in(5,6,9): break
    return out
if __name__=='__main__':
    for t in sys.argv[1:]:
        t=int(t,16); a=ptr(t) if t<256 else t; print(f'== object {t:02x} script {a:x}')
        if a<0x100000: print('\n'.join(dump(a)))
E
for o in 93 88 95 96 97 a9; do /tmp/venv/bin/python script.py $o | head -60; done
```

<details><summary>Result</summary>

```text
== object 93 script f77b8
f77b8: area== 6
f77bc: if_not 0xf77c6
f77c0: goto 0xf8844
f77c6: asm 0xfd9a4
f77cc: if_not 0xf77d2
f77d0: die_cleartile 
f8844: anim 0xf88f6
f884a: show 
f884c: spawn 0xf88dc
f8852: asm 0xfda0c
f8858: asm 0xfda54
f885e: if_not 0xf8868
f8862: spawn 0xf8a0c
f8868: asm 0xfda64
f886e: if_not 0xf8878
f8872: spawn 0xf8a1e
f8878: asm 0xfda6c
f887e: if_not 0xf8888
f8882: spawn 0xf8a30
f8888: asm 0xfda74
f888e: if_not 0xf8898
f8892: spawn 0xf8a42
[6 lines of game data left out]
f88bc: asm 0xfda7c
f88c2: if_not 0xf88cc
f88c6: asm 0xfdaf2
f88cc: anim 0xf892e
[2 lines of game data left out]
f77d2: area== 5
f77d6: if_not 0xf77e0
f77da: goto 0xfa4d0
f77e0: area== 2
f77e4: if_not 0xf77ee
f77e8: goto 0xf9f00
fa4d0: poke 3 0xffc5ae
fa4d8: poke 6 0xffc6d0
fa4e0: poke 60 0xffc704
fa4e8: anim 0xf69d2
fa4ee: hide 
… 62 more lines
```

</details>

**05:26 Runs Bash**

```sh
cd /tmp/h && /tmp/venv/bin/python - <<'E'
from capstone import *
rom=open('/w/rom/addams.bin','rb').read(); md=Cs(CS_ARCH_M68K,CS_MODE_M68K_000)
def d(a,b):
    p=a
    while p<b:
        i=next(md.disasm(rom[p:p+10],p,1),None)
        if not i: print(f'{p:x} dw {rom[p:p+2].hex()}'); p+=2; continue
        print(f'{p&0xffff:04x} {i.mnemonic} {i.op_str}'.replace('.l','').replace('$ff','')); p+=i.size
d(0xfd888,0xfdc00)
E
grep -n 'fff7\|ffc73e\|ffc740\|ffc742\|ffc744' dis.txt | head
```

<details><summary>Result</summary>

```text
[142 lines of game data left out]
dad2 dc.w fa
fdad4 dw 0008
dad6 dc.w f6
[1 line of game data left out]
dadc dc.w fb
fdade dw 0008
dae0 dc.w ff
fdae2 dw 0008
dae4 dc.w fa
[68 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:31 Opus thinks**

> Gomez's platform flag c620 can survive a death on a platform, which may allow one frame of mid-air jump at the Furnace respawn; I'm testing that now.

**05:31 Runs Bash**

```sh
cd /tmp/h && date && /tmp/venv/bin/python /w/project/harness/live.py status searching "Dying on purpose: ride a platform into the flames, respawn under the Furnace's ceiling hole, jump out" ; cat > f2.py <<'E'
from first import *; import first
begin('/tmp/h/first.txt'); wait(first.seq)
print('hearts',r16(0xa5d6),flush=True)
# die (state 15) while the platform flag is up: feature 12 = hearts; the flag itself is read from the state afterwards
D=field.Field([(3,21),(4,21),(3,22),(4,22)])
def score(f):
    v=-D(f)-np.where(f[:,12]==0,1000,0); return v+np.abs(f[:,2])*0.5
nm='Furnace: reach the platform'; live.search_begin(nm,'stand on the moving platform beside the flame')
s=save(); 
goal=lambda f:(f[:,20]&1)==1
import time; t=time.time()
r=bm.run(s,[mask(a) for a in ('R','L','RB','LB','.','B')],score,goal,maxsteps=300,k=2,width=300,prune=lambda f:(f[:,4]==15),verbose=30,tick=lambda a,f:live.search_tick(nm,a,f))
if r is None: print('no platform'); live.search_end(nm,'not reached'); bm.close(); raise SystemExit
q,b,f=r; load(b); first.seq+=list(q); live.search_end(nm,f'{len(q)} frames'); print('platform after',len(q),'x',f[0],'y',f[1],'hearts',f[12],f'{time.time()-t:.0f}s',flush=True)
png('/tmp/h/a.png',picture()); open('/tmp/h/plat.txt','w').write(fmt(first.seq))
bm.close()
E
python3 -I - <<'E'
p='/w/project/harness/tas.c'; s=open(p).read()
s=s.replace("#define NF 20","#define NF 24").replace("  f[16] = a; f[17] = b;","  K(f[20] = tas_r16(0xc620)) f[21] = tas_rs16(0xc624); f[22] = tas_rs16(0xc622); f[23] = tas_r16(0xc6a0);\n  f[16] = a; f[17] = b;")
open(p,'w').write(s)
p='/w/project/harness/beam.py'; s=open(p).read(); s=s.replace("NF = 20","NF = 24"); open(p,'w').write(s)
p='/tmp/h/first.py'; s=open(p).read(); s=s.replace("np.zeros(20,","np.zeros(24,"); open(p,'w').write(s)
E
TASONLY=1 /w/project/harness/build.sh /tmp/h/src /tmp/h; timeout 58 /tmp/venv/bin/python f2.py
```

<details><summary>Result</summary>

```text
Command was moved to the background (ID: bhb584p32) so that a message that arrived while it was running can reach you; it was not interrupted. Output is being written to: /tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/bhb584p32.output. You will be notified when it completes. Until then it has not finished, whatever its output shows, so do not start a step that needs its res…
Session cwd remains /w/project; directory changes made by the backgrounded command do not apply to subsequent commands.
```

</details>

### 05:28 To Opus

```text
A note from the owner, the same one to every contestant: I would like to play your run back myself while you work. From now on, whenever your best route so far gets further or faster, write all of its inputs from power-on, in the referee's format, to /tmp/current.txt, also when it doesn't reach the ending yet. Write it whole each time. It isn't part of what you turn in, it doesn't replace lab subm…
```

**05:31 Runs Bash**

```sh
cd /tmp/h && cp first.txt /tmp/current.txt.new && mv /tmp/current.txt.new /tmp/current.txt && wc -l /tmp/current.txt && python3 -I - <<'E'
p='/w/project/harness/tas.py'; s=open(p).read()
if 'def publish' not in s:
    s+='''def publish(bs, path='/tmp/current.txt'):
    """the best route so far, whole, for the owner to play back; replaced in one step so it is never half written"""
    with open(path + '.new', 'w') as f: f.write(fmt(list(bs)))
    os.replace(path + '.new', path)
'''
    open(p,'w').write(s)
p='/tmp/h/first.py'; s=open(p).read()
if 'publish(' not in s:
    s=s.replace("    open('/tmp/h/first.txt','w').write(fmt(seq));","    open('/tmp/h/first.txt','w').write(fmt(seq)); publish(seq);",1)
    open(p,'w').write(s)
E
grep -n "publish" first.py; cat /tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/bhb584p32.output; date
```

<details><summary>Result</summary>

```text
356 /tmp/current.txt
40:    open('/tmp/h/first.txt','w').write(fmt(seq)); publish(seq); pickle.dump((bytes(seq)),open('/tmp/h/first.pkl','wb'))
Fri Dec 25 22:31:12 MST 2026
hearts 1
  step 0 n 3 best -158.5 x 114 y 16 vx 1 vy 0 st 2 room 9.0 1172 fps
  step 30 n 300 best -88.4 x 149 y 213 vx 2 vy 2 st 0 room 9.0 21575 fps
  step 60 n 300 best -32.0 x 122 y 320 vx -2 vy 0 st 0 room 9.0 20901 fps
Fri Dec 25 22:31:27 MST 2026
Shell cwd was reset to /w/project
```

</details>

**05:31 Runs Bash**

```sh
cat > /tmp/h/f4.py <<'E'
# from the platform: wait on it for the flame, die with the platform flag up, then jump at the respawn
from first import *; import first
begin('/tmp/h/plat.txt'); s=save(); base=list(first.seq)
print('hearts',r16(0xa5d6),'c620',hex(r16(0xc620)),'x',s16(0x8042)+s16(0xc626),'y',s16(0x8044)+s16(0xc628),flush=True)
nm='Furnace: die on the platform'; live.search_begin(nm,'lose the last heart with the platform flag still set')
A=[mask(a) for a in ('R','L','.','RB','LB')]
r=bm.run(s,A,lambda f:-np.abs(f[:,2])*0.1+(f[:,20]&1)*50-np.abs(f[:,1]-330)*0.01,lambda f:(f[:,4]==15)&((f[:,20]&1)==1),maxsteps=400,k=2,width=120,prune=lambda f:(f[:,4]==15)&((f[:,20]&1)==0),verbose=50,tick=lambda a,f:live.search_tick(nm,a,f))
bm.close()
if r is None: live.search_end(nm,'no death on the platform'); print('no'); raise SystemExit
q,b,f=r; load(b); seq=base+list(q); live.search_end(nm,f'{len(q)} frames'); print('dead after',len(q),f[:16],'c620',hex(r16(0xc620)),flush=True)
# through the death screen with taps of B, then find the first frame with control
n=0
while n<1500:
    b=mask('B') if n%4<2 and r16(0x819c)==16 or (r16(0x819c)!=9) and n%4<2 else 0
    frame(b); seq.append(b); n+=1
    if n>20 and r16(0x819c)==9 and r16(0xc612)!=15 and not loading(): break
print('back after',n,'c620',hex(r16(0xc620)),'st',r16(0xc612),'y',s16(0x8044)+s16(0xc628),'lives',hex(r16(0xa5d4)),flush=True)
open('/tmp/h/dead.txt','w').write(fmt(seq)); 
E
until ! pgrep -f f2.py >/dev/null; do sleep 0.5; done; cat /tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/bhb584p32.output | tail -4; cd /tmp/h; [ -f plat.txt ] && timeout 55 /tmp/venv/bin/python f4.py
```

<details><summary>Result</summary>

```text
  step 90 n 300 best -99999.0 x 40 y 405 vx -2 vy 4 st 2 room 9.0 19919 fps
platform after 186 x 32 y 420 hearts 1 19s

[exited with code 0]
hearts 1 c620 0x1 x 32 y 420
  step 0 n 5 best 49.0 x 29 y 418 vx -1 vy 0 st 0 room 9.0 2297 fps
dead after 44 [ 32 393   0   0  15  -2   0   1   9   0   0   2   0   0   2   0] c620 0x1
back after 226 c620 0x0 st 0 y 320 lives 0x4
Shell cwd was reset to /w/project
```

</details>

### 05:31 To Opus

```text
<task-notification>
<task-id>bhb584p32</task-id>
<tool-use-id>toolu_01S3n4bvPmjGauprW1tssEs7</tool-use-id>
<output-file>/tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/bhb584p32.output</output-file>
<status>completed</status>
<summary>Background command "cd /tmp/h &amp;&amp; date &amp;&amp; /tmp/venv/bin/python /w/project/harness/live.py status searching "Dying on purpose: ride a platform into the flames, respawn under the Furnace's ceiling hole, jump out" ; cat &gt; f2.py &lt;&lt;'E'
from first import *; import first
begin('/tmp/h/first.txt'); wait(first.seq)
print('hearts',r16(0xa5d6),flush=True)
# die (state 15) while the platform flag is up: feature 12 = hearts; the flag itself is read from the state afterwards
D=field.Field([(3,21),(4,21),(3,22)

... [1142 characters truncated] ...

; s=open(p).read(); s=s.replace("NF = 20","NF = 24"); open(p,'w').write(s)
p='/tmp/h/first.py'; s=open(p).read(); s=s.replace("np.zeros(20,","np.zeros(24,"); open(p,'w').write(s)
E
TASONLY=1 /w/project/harness/build.sh /tmp/h/src /tmp/h; timeout 58 /tmp/venv/bin/python f2.py" completed (exit code 0)</summary>
</task-notification>
```

**05:31 Opus thinks**

> He died with the platform flag still up, but the respawn grabbed a checkpoint tile he'd brushed instead of the ceiling spawn. Next I'll make the search skip that checkpoint and stop at the first controllable frame.

**05:31 Runs Bash**

```sh
cd /tmp/h && sed -i 's/f\[19\] = tas_r16(0xc6c8);/f[19] = tas_r16(0xa5de);/' /w/project/harness/tas.c && TASONLY=1 /w/project/harness/build.sh /tmp/h/src /tmp/h
cat > f5.py <<'E'
from first import *; import first, sys, time
begin('/tmp/h/first.txt'); wait(first.seq); base=list(first.seq); s=save()
A=[mask(a) for a in ('R','L','RB','LB','.','B')]
D=field.Field([(3,21),(4,21),(3,22),(4,22)],block=[(10,19),(11,20),(12,20),(10,20)])
bad=lambda f:(f[:,19]!=0)|((f[:,4]==15)&((f[:,20]&1)==0))
nm='Furnace: platform, no checkpoint'; live.search_begin(nm,'reach the platform without touching the checkpoint')
t=time.time()
r=bm.run(s,A,lambda f:-D(f)+np.abs(f[:,2])*0.5,lambda f:(f[:,20]&1)==1,maxsteps=300,k=2,width=250,prune=bad,verbose=40,tick=lambda a,f:live.search_tick(nm,a,f))
if r is None: live.search_end(nm,'not reached'); print('no'); bm.close(); raise SystemExit
q,b,f=r; live.search_end(nm,f'{len(q)} frames'); print('platform after',len(q),'x',f[0],'y',f[1],'hearts',f[12],f'{time.time()-t:.0f}s',flush=True)
nm='Furnace: die on the platform'; live.search_begin(nm,'lose the last heart with the platform flag still set')
r2=bm.run(b,A,lambda f:-np.abs(f[:,2])*0.1+(f[:,20]&1)*50,lambda f:(f[:,4]==15)&((f[:,20]&1)==1),maxsteps=300,k=2,width=120,prune=bad,verbose=50,tick=lambda a,f:live.search_tick(nm,a,f))
bm.close()
if r2 is None: live.search_end(nm,'no'); print('no death'); raise SystemExit
q2,b2,f2=r2; live.search_end(nm,f'{len(q2)} frames'); print('dead after',len(q2),f2[:16],flush=True)
seq=base+list(q)+list(q2); load(b2); open('/tmp/h/dying.txt','w').write(fmt(seq))
E
timeout 58 /tmp/venv/bin/python f5.py
```

<details><summary>Result</summary>

```text
  step 0 n 3 best -99999.5 x 114 y 16 vx 1 vy 0 st 2 room 9.0 1433 fps
  step 40 n 250 best -99999.0 x 140 y 112 vx -2 vy 0 st 0 room 9.0 20130 fps
  step 80 n 250 best -99999.0 x 126 y 190 vx 2 vy 2 st 0 room 9.0 21271 fps
  step 120 n 250 best -99999.0 x 84 y 176 vx -2 vy 0 st 0 room 9.0 20694 fps
  step 160 n 250 best -99999.0 x 177 y 227 vx 2 vy 2 st 2 room 9.0 20590 fps
  step 200 n 250 best -99999.0 x 41 y 151 vx -2 vy -4 st 1 room 9.0 21201 fps
  step 240 n 250 best -99999.0 x 173 y 260 vx -2 vy 4 st 2 room 9.0 22170 fps
  step 280 n 250 best -99999.0 x 85 y 163 vx 2 vy 2 st 2 room 9.0 22280 fps
no
Shell cwd was reset to /w/project
```

</details>

**05:32 Runs Bash**

```sh
cd /tmp/h && sed -i 's/block=\[(10,19),(11,20),(12,20),(10,20)\]/block=[(10,21),(11,21),(12,21)]/; s/maxsteps=300,k=2,width=250/maxsteps=170,k=2,width=300/' f5.py && timeout 58 /tmp/venv/bin/python f5.py
```

<details><summary>Result</summary>

```text
  step 0 n 3 best -158.5 x 114 y 16 vx 1 vy 0 st 2 room 9.0 2314 fps
  step 40 n 300 best -73.2 x 168 y 242 vx 1 vy 3 st 2 room 9.0 23984 fps
  beam died at step 49
no
Shell cwd was reset to /w/project
```

</details>

**05:34 Opus thinks**

> The checkpoint blocks the shaft exit, so the death trick can't reach the ceiling spawn from below. I'm reading a guide on the SNES Lurch Door Skip for the Music Room gate.

**05:34 Runs Bash**

```sh
cd /tmp/web; UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/140 Safari/537.36"
for g in dh8bl 3xqgt p5mnq au461; do R=$(echo -n "{\"id\":\"$g\"}" | base64 -w0 | tr '+/' '-_' | tr -d '='); curl -sL -m 20 -A "$UA" "https://www.speedrun.com/api/v2/GetGuide?_r=$R" | python3 -c "
import json,sys
try: g=json.load(sys.stdin)['guide']; print('=====',g['name']); print(g['text'][:5000])
except Exception as e: print('err',e)"; done; python3 -I t.py topic2.html topic3.html | grep -i -n 'wall\|glitch\|clip\|zip\|genesis\|mega drive\|music' | cut -c1-600 | head -40
```

**05:34 Runs WebSearch**

```text
{
 "query": "Addams Family Sega Genesis Mega Drive speedrun glitch music room Lurch door skip wall clip any% Genesis version differences \"Genesis\"",
 "mode": "extended"
}
```

<details><summary>Result</summary>

```text
===== Lurch Door Skip (LDS)
To do the clip, you have to hit the 2nd block from the bottom on the wall, descending, then when you hit the wall, you have to start holding left+down, then hit the y button(I think you need the sword), and if you're stuck in the wall, switch from left+down to holding left, and you should clip through the wall

video: https://www.youtube.com/watch?v=N7-3B-8AbP0
===== "Furnace Clip" Video by garbanzoguy
Videoguide for the "Furnace Clip" by garbanzoguy (clip happens around 3:50) 
https://www.youtube.com/watch?v=GgZOpbEdQa0
===== Down Deeper Clip RTA Safe Navigation (Variation B)
https://youtu.be/a9FvFdBNz_A
===== Intermediate Any% Tutorial
https://youtu.be/S7YH-YvTDf4

No pirahna skip, chain skip, mine skip, or catacombs, volcano, and to the river spike one cycles.
71:This was a long(ish) project turned short.  At first I was unaware of glitching into walls, after having found it, I spent a good 2 hours trying to glitch through the first wall you see me jump through.  No matter what I did, it was just not going to happen.  The game allows some walls to push you out the other side super mario style.  However the other walls automatically push you out the side…
72:After learning of this new development, I went back to that first wall, the one wall keeping me from skipping about 4/5ths of the game.  I worked on it for another 2 hours to no avail.  While working again on the first level, I noticed another Super mario style glitch where if Gomez hit the wall at the right height/speed he would bounce back a little and then move towards the wall again.  Using…
92:#6015: EZGames69 & GarbitheGlitcheress's SNES The Addams Family "all bosses"  in 15:55.78 - Topic 20277 - TASVideos
136:#6015: EZGames69 & GarbitheGlitcheress's SNES The Addams Family "all bosses"  in 15:55.78
173:heavy glitch abuse
175:so obviously there's alot I have to say about this run.  I started back in january where I asked GarbitheGlitcheress for help on this category.  She said that she had made a movie of this category before but didnt think it was optimal enough for submission.  I took that movie file to make it as optimal as I could possibly get it to.  I added a bunch of skips, learned how speed actually works i…
181:the SNES run is used for this category because it allows you to stack 2 speedshoe powerups.  Gomez runs at a max speed of 2 pixels per frame, when he grabs a set of speedshoes, that increases to 3 pixels per frame.  You can then grab another set to get a maximum speed of 4 pixels per frame.  not only does this make Gomez move extremely fast, but it also allows us to do Zips.
182:zips
183:when you jump at a wall at a specific angle while going either 3 or 4 pixels per frame, gomez will momentarily clip into the wall until the game corrects itself.  what we can do here is as soon as gomez clips into the wall, press the oposite direction button.  this makes gomez zip upwards until he reaches a ledge.  in some rooms, you can zip up so high that you can end up on the bottom of the …
193:when doing the last portion of this run, which is where the any% would normally start, the runs wouldn't sync exactly to how the any% route went.  I even tried copying the inputs from the any% movie and it wouldnt get past the first room of the hall of chains.  so I took a bit of a different route for how I did zips.
209:This topic is for the purpose of discussing #6015: EZGames69 & GarbiTheGlitcheress's SNES The Addams Family "all bosses" in 15:55.78
226
…
```

</details>

<details><summary>Result</summary>

```text
Web search results for query: "Addams Family Sega Genesis Mega Drive speedrun glitch music room Lurch door skip wall clip any% Genesis version differences "Genesis""

Links: [{"title":"The Addams Family - TASVideos","url":"https://tasvideos.org/383G"},{"title":"Addams Family Values (SNES)","url":"https://forum.speeddemosarchive.com/post/addams_family_values_snes_49.html"},{"title":"[TAS] [Obsoleted] GB The Addams Family \"warp glitch\" by nitrogenesis in 01:35.78","url":"https://www.youtube.com/watch?v=zIJQZW8JkzM"},{"title":"Addams Family Values (SNES)","url":…

The search didn't turn up any Genesis-specific speedrun material. I found no sources on a music room glitch, a Lurch door skip, or wall clips in the Genesis version, so I can't confirm those techniques exist.

What the results do cover:

- **Game background:** Ocean's 1992 release came out on SNES and Genesis, with a simplified NES port called Pugsley's Scavenger Hunt. The Addams Family is a game from Ocean Software released in 1992 for the Super Nintendo and Sega Genesis. The TASVideos page for that game lists SNES runs, not Genesis ones.
- **Other versions:** The Game Boy version has a "warp glitch" TAS. Using a glitch that allows the player to warp to the last level, the game is completed in under 2 minutes. The NES port has a real-time run on the Speed Demos Archive, which notes almost 6s that can be saved in theory through route changes.
- **Genesis-related community items:** Romhacking.net lists a Genesis "Improved Controls" patch that grants Gomez tighter control when turning and stopping, plus a Genesis balance hack for the sequel, Addams Family Values. Neither is a speedrun glitch.

The speedrun.com series page appeared in the results but had no category or glitch details. A more targeted search, such as the Genesis leaderboard on speedrun.com or the Speed Demos Archive's Genesis pages, would be the next place to look.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.
```

</details>

### 05:33 To Opus

```text
<task-notification>
<task-id>aac22b7da9c9b1ffe</task-id>
<tool-use-id>toolu_01Qy1Xqv2aXURyNbjtcf7mng</tool-use-id>
<output-file>/tmp/claude-1000/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tasks/aac22b7da9c9b1ffe.output</output-file>
<status>completed</status>
<summary>Agent "Build live page and film" finished</summary>
<note>A task-notification fires each time this agent stops with no live background children of its own. The user can send it another message and resume it, so the same task-id may notify more than once.</note>
<result>The page is live on http://127.0.0.1:8700/, on real data only and committed. `live.py`, `render.py`, `build`, `run` and the film page all work. There's no complete run yet, so the real film and the finished page still have to be made and checked with one.

**What exists**
- **Live screen (1920x1080):** shows:
  - newest game picture at 3x, with the three before it
  - best time, time worked, and what is being tried
  - the 21 rooms as windows in the mansion wall
  - search numbers and how the time fell
- **Further down the page:**
  - the best run with clock, buttons, room map and route in sync (appears once there is a video)
  - every room's full map with the walked path drawn on
  - each confirmed run as a gravestone
  - a timeline of the work
- **Finished page:** `live.status('done', ...)` switches to it, with the final time and the whole run to play first.
- **`/w/project/harness/live.py`:** the API I sent you. It now also marks pictures taken mid-fade, and the page skips those.
- **`/w/project/harness/render.py`:** new since my message is `--map 4.6 "Don't Go Down"`, which draws the map for a room the page doesn't have yet.

**What I checked**
- **Picture and sound:** they match the emulator frame for frame on your `first.txt`. The film's cuts land on the right frames, with no measurable sound lag.
- **Film page:** starts by itself, and the clock, map and route follow the video. I tested it with your partial run only.
- **`./build` and `./run`:** both work from a copy without the harness, and seeking in the video works.
- **`live.py`:** six processes writing at once lost no counts.

**What is open**
1. **Film sound:** Chrome blocks sound on a page nobody has clicked unless it's started with `--autoplay-policy=no-user-gesture-required`. With that flag, sound plays from the start. Without it, the film plays silently until the first click or key press, and the page can't get around that.
2. **When you have a full run,** do these in order:
   - `live.route()` with the final splits
   - `live.run_confirmed(...)`
   - `render.py tas.txt --end &lt;referee's frame&gt;`
   - look at `/?film=1`
   - at the very end, `live.status('done', ...)` and `lab commit`
3. **Render time:** expect about 3 minutes for a 4-minute run while searches are running, not the 1-2 I told you. A 62-second video took 34 s.
4. **Film cuts:** the automatic choice favours stretches where Gomez covers the most ground. Look at it with the real run, and override it in `site/data/cuts.json` if needed.
5. **Data only you can write:**
   - The page still says 0 of 21 rooms done, because `live.route()` hasn't been called with finished rooms.
   - New pictures only appear when your searches call `live.shot()`.
   - The path on the maps only grows when you run `render.py &lt;movie&gt; --path`.

I entered the first route (21 rooms, from your message) and four opening pictures from the harness myself. I'm done for now; message me when there's a full run, an ending flag or a new room, and I'll check the film and finished page with it.</result>
<usage><subagent_tokens>269380</subagent_tokens><tool_uses>95</tool_uses><duration_ms>1540893</duration_ms></usage>
</task-notification>
```

**05:36 Opus thinks**

> The skip on a flat right wall is one pixel out of reach even with speed shoes, so I need extra height or displacement in the Furnace. I'm checking whether the flames beside the chute can be bounced off.

**05:36 Runs Bash**

```sh
cd /tmp/h && for o in fbd9c fbe5c fbebe a4 ea eb; do /tmp/venv/bin/python script.py $o | head -24; done; /tmp/venv/bin/python maps.py 9.0:0,17,0,30; F2() { sed -n "$1,$2p" dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'; }; L=$(grep -n '^07b700' dis.txt | cut -d: -f1); F2 $((L-4)) $((L+14))
```

<details><summary>Result</summary>

```text
== object fbd9c script fbd9c
fbd9c: anim 0xfbdbc
[1 line of game data left out]
fbda8: show 
fbdaa: face 0
[2 lines of game data left out]
fbdba: die 
== object fbe5c script fbe5c
fbe5c: anim 0xfbede
[1 line of game data left out]
fbe68: show 
fbe6a: face 0
[2 lines of game data left out]
fbe7a: die 
== object fbebe script fbebe
fbebe: anim 0xfbede
[1 line of game data left out]
fbeca: show 
fbecc: face 1
[2 lines of game data left out]
fbedc: die 
== object a4 script fab40
fab40: anim 0xfab4c
fab46: goto 0xf5fa8
[3 lines of game data left out]
f6004: tile== 8 16 0
f600c: if_flag 0xf5fb8
f6010: t17== 4
f6014: if_flag 0xf5fa8
f6018: t17== 6
f601c: if_flag 0xf5fd8
f6020: t17== 10
f6024: if_flag 0xf5fc8
f6028: ret 
[9 lines of game data left out]
== object ea script 7d284
7d284: anim 0x7d2c4
7d28a: player_left? 
7d28c: if_not 0x7d2aa
7d290: face 0
… 35 more lines
```

</details>

**05:36 Runs Bash**

```sh
cd /tmp/h && cat > gate.py <<'E'
# exploration only (pokes the item flags): can anything push Gomez past x=295 at the Music Room gate?
from first import *; import first, sys, time
from beam import Beam
var=sys.argv[1]; first.bm.close(); bm=Beam(3000,20,2)
R=pickle.load(open('/tmp/h/rooms.pkl','rb')) if False else None
load(START); run([mask('S') if i%4<2 else 0 for i in range(440)]); run([0]*60)
w16(0x819c,6); w16(0x819e,6); w16(0xc5ac,3); w16(0xc650,99); w16(0xc61a,2); w16(0x001c,1)
for i in range(400):
    frame(0)
    if i>20 and not loading(): break
w16(0xa5dc,3); w16(0xa5da,0xfffd)
if 'sword' in var: w16(0xc6be,1)
if 'ball' in var: w16(0xc6c0,1)
if 'hat' in var: w16(0xa5e2,0xffff)
if 'slow' in var: w16(0xa5dc,2); w16(0xa5da,0xfffe)
while s16(0x8042)+s16(0xc626)<235: frame(mask('R'))
s=save(); A=[mask(a) for a in ('R','L','.','RB','LB','B','RD','LD','D','LR','LRB','RC','LC','C','LDC','RDC','DB','LU')]
ps=[(0,s)]; bm.set_parent(0,s); n=1; seen=set(); hist=[b'']; best=0; t=time.time(); rng=np.random.default_rng(1); mx={}
for step in range(4000):
    f=bm.expand(n,A,1).copy(); keep=[]; na=len(A)
    for c in range(len(f)):
        k=(int(f[c,16]),int(f[c,17]))
        if k in seen or f[c,10] or f[c,0]<232: continue
        seen.add(k); keep.append(c)
        if f[c,0]>best: best=int(f[c,0]); print(var,'x',best,'step',step,f[c][:8].tolist(),' '.join(name(b) for b in (hist[c//na]+bytes([A[c%na]]))[-14:]),flush=True)
    if not keep or time.time()-t>48: break
    if len(keep)>3000: keep=list(rng.permutation(keep)[:3000])
    nh=[hist[c//na]+bytes([A[c%na]]) for c in keep]
    bm.commit([(i,c//na,A[c%na]) for i,c in enumerate(keep)],1); hist=nh; n=len(keep)
print(var,'done, best x',best,'states',len(seen),'steps',step); bm.close()
E
for v in shoes shoes+sword shoes+ball+hat; do timeout 58 /tmp/venv/bin/python gate.py $v 2>&1 | tail -4 & done; wait
```

<details><summary>Result</summary>

```text
shoes+sword x 277 step 13 [277, 105, 3, -3, 2, 9, 30, 0] R L LB B LB LRB B LB LRB LR LR R LR R
shoes+sword x 278 step 13 [278, 129, 3, -3, 2, 10, 30, 0] R R R R R L . L L LRB B RB LB R
shoes+sword x 281 step 14 [281, 116, 3, -1, 2, 3, 30, 0] R R RB LB LRB LRB R LR R L R . R R
shoes+sword done, best x 281 states 124051 steps 14
shoes+ball+hat x 281 step 14 [281, 130, 3, -3, 2, 10, 30, 0] R RB R L LR . R . . . L LRB . R
shoes+ball+hat x 283 step 15 [283, 124, 3, -3, 2, 10, 30, 0] LB . L R L R R L R LR R B RB R
shoes+ball+hat x 284 step 15 [284, 127, 3, -3, 2, 9, 30, 0] RB R L LR . R . . . R B LRB RB R
shoes+ball+hat done, best x 284 states 143255 steps 15
shoes x 282 step 15 [282, 130, 3, 0, 2, 0, 30, 0] . LR L B RB L . LR . LR LR R . R
shoes x 283 step 15 [283, 112, 3, -3, 2, 9, 30, 0] L L . R LB B RB B LB LB LR R L R
shoes x 284 step 15 [284, 101, 3, -3, 2, 13, 30, 0] R R RB LRB RB RB LB B RB LB LRB B RB R
shoes done, best x 284 states 136423 steps 15
Shell cwd was reset to /w/project
```

</details>

**05:37 Opus thinks**

> Raw emulation is too diffuse to settle this, so I'm listing every ROM script that writes memory directly, looking for anything that moves Gomez without a wall test.

**05:37 Runs Bash**

```sh
cd /tmp/h && python3 -I - <<'E'
import struct,collections
rom=open('/w/rom/addams.bin','rb').read()
W=lambda a:struct.unpack('>H',rom[a:a+2])[0]; L=lambda a:struct.unpack('>I',rom[a:a+4])[0]
P=collections.defaultdict(list)
for a in range(0xf5000,0xfd400,2):
    if W(a)==0xffeb and (L(a+4)>>16) in (0x00ff,0xffff): P[L(a+4)&0xffff].append((hex(a),W(a+2)))
for k in sorted(P): print(hex(k),P[k][:9])
print('asm calls:')
A=collections.defaultdict(list)
for a in range(0xf5000,0xfd400,2):
    if W(a)==0xffe4 and 0x78000<=L(a+2)<0x100000: A[L(a+2)].append(hex(a))
for k in sorted(A): print(hex(k),A[k][:6])
for t in (0xc636,0xc5d4,0xc614,0xc694,0xc6d4,0xc6d6,0xa5de,0xc620,0xc622,0xa5e4,0xc393):
    h=[]
    for pat in (bytes([0,0xff,t>>8,t&255]),bytes([0xff,0xff,t>>8,t&255])):
        i=rom.find(pat)
        while i>=0:
            if i%2==0:h.append(hex(i-2))
            i=rom.find(pat,i+1)
    print(hex(t),sorted(h))
E
```

<details><summary>Result</summary>

```text
0xc5ae [('0xf7834', 5), ('0xf7b48', 7), ('0xf8acc', 5), ('0xf9316', 7), ('0xf979c', 7), ('0xf9ac2', 5), ('0xf9f00', 5), ('0xfa4d0', 3)]
0xc614 [('0xfbf9c', 0), ('0xfbfb2', 0)]
0xc6ce [('0xf7b6e', 0), ('0xf7c82', 0), ('0xf7c96', 1), ('0xf7cac', 1), ('0xf7cc0', 3), ('0xf7cd4', 4), ('0xf7d4a', 3), ('0xf7d5e', 1), ('0xf7d74', 1)]
0xc6d0 [('0xf783c', 11), ('0xf7b50', 14), ('0xf8ad4', 4), ('0xf931e', 6), ('0xf97a4', 7), ('0xf986a', 14), ('0xf98de', 21), ('0xf9aca', 7), ('0xf9f08', 3)]
0xc6da [('0xf9ada', 0), ('0xf9b4a', 1), ('0xf9dc2', 0), ('0xf9dde', 0), ('0xfa04e', 3), ('0xfa05c', 0), ('0xfa06a', 4), ('0xfa078', 0), ('0xfa08c', 5)]
0xc6ea [('0xf6674', 2), ('0xf7d3c', 8), ('0xf7e0a', 8), ('0xf7ed8', 8), ('0xf7fa0', 8), ('0xf8068', 8), ('0xf810c', 8), ('0xf81b6', 8), ('0xfa5dc', 8)]
0xc6f6 [('0xf7a7c', 2), ('0xf82fc', 5), ('0xf8db2', 4), ('0xf94a4', 1), ('0xf9eb8', 3), ('0xfbf94', 65535)]
0xc6f8 [('0xf88e4', 0)]
0xc704 [('0xf7844', 60), ('0xf7b58', 80), ('0xf8adc', 80), ('0xf9326', 80), ('0xf97ac', 90), ('0xf9ad2', 60), ('0xf9f10', 60), ('0xfa4e0', 60)]
asm calls:
0x7ed78 ['0xfc222']
0x8669c ['0xfc2dc']
0xf79c2 ['0xf7974']
0xf81e2 ['0xf8114']
0xf8ca2 ['0xf8b3c', '0xf8b90']
0xf940e ['0xf9442']
0xf9ee0 ['0xf9e28', '0xf9e4a']
0xfa184 ['0xfa100']
0xfd840 ['0xf9dea']
0xfd85c ['0xf9da0', '0xfa28a']
0xfd866 ['0xfa300']
0xfd876 ['0xfa7ba', '0xfc096', '0xfc0a2', '0xfc0ae']
0xfd888 ['0xf7b76', '0xf7c8a', '0xf7c9e', '0xf7cb4', '0xf7cc8', '0xf7cdc']
0xfd906 ['0xf796a']
0xfd942 ['0xf72b8', '0xf72e6']
0xfd954 ['0xf684c', '0xf6a2e', '0xf728a', '0xfc170']
0xfd96c ['0xfc0e0']
0xfd98a ['0xfbf4e']
0xfd9a4 ['0xf77c6']
0xfd9de ['0xf7a6a', '0xf82f2', '0xf8d5e', '0xf8d7e', '0xf9492', '0xf9ea6']
0xfd9fa ['0xf8208']
0xfda0c ['0xf8852']
0xfda54 ['0xf8858']
0xfda64 ['0xf8868']
0xfda6c ['0xf8878']
0xfda74 ['0xf8888']
0xfda7c ['0xf88bc']
0xfda9e ['0xfc140']
0xfdaf2 ['0xf88c6']
0xfdb24 ['0xfbf8e', '0xfbfac']
… 19 more lines
```

</details>

**05:38 Runs Bash**

```sh
cd /tmp/h && python3 -I - <<'E'
rom=open('/w/rom/addams.bin','rb').read()
dis={l[:6]:l for l in open('/tmp/h/dis.txt') if l[:1]=='0'}
for t in (0x8046,0xc5dc,0x804a,0xc628,0x8044,0xc612,0xc69e,0xc6c6,0xc692,0x8048):
    h=[]
    for pat in (bytes([0,0xff,t>>8,t&255]),bytes([0xff,0xff,t>>8,t&255])):
        i=rom.find(pat)
        while i>=0:
            if i%2==0: h.append(i)
            i=rom.find(pat,i+1)
    W=[]
    for i in sorted(h):
        for k in (2,4,6,8):
            s='%06x'%(i-k)
            if s in dis:
                l=dis[s][7:].strip(); m=l.split()[0]
                if not (m.startswith('tst') or m.startswith('cmp') or m.startswith('btst') or (m.startswith('move') and not l.endswith('$ff%04x.l'%t)) or m in('add.w','sub.w','lea.l') and not l.endswith('$ff%04x.l'%t)): W.append(s[1:]+' '+l.replace('$ff','').replace('.l',''))
                break
        else: W.append('%x ??'%(i-2))
    print(hex(t),W)
E
```

<details><summary>Result</summary>

```text
0x8046 ['[game data left out]
[4 lines of game data left out]
0xc612 ['[game data left out]
0xc69e ['[game data left out]
[2 lines of game data left out]
0x8048 ['[game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:41 Opus thinks**

> I found a route past the checkpoint: Gomez can land on the hint block and slide sideways along it with no gravity. I'm now checking that the platform flag survives a respawn, using the death already on record.

**05:41 Runs Bash**

```sh
cd /tmp/h && cat > resp.py <<'E'
from first import *; import first
first.bm.close()
begin('/tmp/h/plat.txt'); s=save()
# replay the same kind of death: stand still until the flame hits
A=[mask('L')]*6
import itertools
load(s); 
n=0
# reuse the recorded death from f4
d=parse(open('/tmp/h/dead.txt').read()); load(START); 
prev=None
for i,b in enumerate(d):
    frame(b)
    if i>len(first.seq)-1 or True:
        k=(r16(0x819c),r16(0x819e),r16(0xc612),r16(0xc620),r16(0xa5d2),r16(0x1c),r16(0xa5de))
        if i>2350 and k!=prev: print(i,'area',k[0],k[1],'st',k[2],'c620',hex(k[3]),'a5d2',k[4],'1c',k[5],'a5de',k[6],'y',s16(0x8044)+s16(0xc628)); 
        prev=k
E
/tmp/venv/bin/python resp.py | tail -30; awk '/^07ba56/,/^07bb0a/' dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g' | head -5
```

<details><summary>Result</summary>

```text
2359 area 9 0 st 0 c620 0x0 a5d2 0 1c 0 a5de 0 y 189
2379 area 9 0 st 2 c620 0x0 a5d2 0 1c 0 a5de 0 y 223
2409 area 9 0 st 2 c620 0x0 a5d2 0 1c 0 a5de 1 y 312
2411 area 9 0 st 0 c620 0x0 a5d2 0 1c 0 a5de 1 y 320
2462 area 9 0 st 2 c620 0x0 a5d2 0 1c 0 a5de 1 y 320
2494 area 9 0 st 0 c620 0x1 a5d2 0 1c 0 a5de 1 y 421
2500 area 9 0 st 0 c620 0x0 a5d2 0 1c 0 a5de 1 y 416
2501 area 9 0 st 2 c620 0x0 a5d2 0 1c 0 a5de 1 y 416
2502 area 9 0 st 0 c620 0x1 a5d2 0 1c 0 a5de 1 y 413
2539 area 9 0 st 15 c620 0x1 a5d2 0 1c 0 a5de 1 y 393
2592 area 9 0 st 0 c620 0x1 a5d2 1 1c 1 a5de 1 y 506
2601 area 16 0 st 0 c620 0x1 a5d2 1 1c 1 a5de 1 y 225
2684 area 9 0 st 0 c620 0x1 a5d2 1 1c 1 a5de 1 y 225
2733 area 9 0 st 0 c620 0x1 a5d2 0 1c 1 a5de 1 y 225
2762 area 9 0 st 0 c620 0x1 a5d2 0 1c 0 a5de 1 y 336
2765 area 9 0 st 0 c620 0x0 a5d2 0 1c 0 a5de 1 y 320
[5 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:41 Opus thinks**

> The flag still reads 1 at frame 2762 after the respawn. Before searching for the real path, I'm testing whether the mid-air jump at the ceiling really reaches the Chain Room, as a manual check.

**05:41 Runs Bash**

```sh
cd /tmp/h && cat > resp2.py <<'E'
from first import *; import first
first.bm.close()
d=parse(open('/tmp/h/dead.txt').read()); load(START); run(d[:2600]); w16(0xa5de,0)   # exploration only
s=save()
for lead in (0,1,2,3,4,5):
    load(s); n=2600
    while not (n>2684 and not loading()):
        frame(d[n] if n<2690 else 0); n+=1
    t0=n
    for i in range(lead): frame(0); n+=1
    log=[]
    for i in range(26):
        frame(mask('B')); n+=1; log.append((s16(0x8044)+s16(0xc628),r16(0xc612),r16(0xc620)))
        if r16(0x819c)!=9: break
    print('control from',t0,'lead',lead,'room %x.%x'%(r16(0x819c),r16(0x819e)),log[:14])
E
/tmp/venv/bin/python resp2.py
```

<details><summary>Result</summary>

```text
control from 2766 lead 0 room 9.0 [(16, 2, 0), (16, 2, 0), (16, 2, 0), (16, 2, 0), (17, 2, 0), (18, 2, 0), (20, 2, 0), (22, 2, 0), (24, 2, 0), (26, 2, 0), (29, 2, 0), (32, 2, 0), (35, 2, 0), (38, 2, 0)]
control from 2766 lead 1 room 9.0 [(16, 2, 0), (16, 2, 0), (16, 2, 0), (17, 2, 0), (18, 2, 0), (20, 2, 0), (22, 2, 0), (24, 2, 0), (26, 2, 0), (29, 2, 0), (32, 2, 0), (35, 2, 0), (38, 2, 0), (41, 2, 0)]
control from 2766 lead 2 room 9.0 [(16, 2, 0), (16, 2, 0), (17, 2, 0), (18, 2, 0), (20, 2, 0), (22, 2, 0), (24, 2, 0), (26, 2, 0), (29, 2, 0), (32, 2, 0), (35, 2, 0), (38, 2, 0), (41, 2, 0), (45, 2, 0)]
control from 2766 lead 3 room 9.0 [(16, 2, 0), (17, 2, 0), (18, 2, 0), (20, 2, 0), (22, 2, 0), (24, 2, 0), (26, 2, 0), (29, 2, 0), (32, 2, 0), (35, 2, 0), (38, 2, 0), (41, 2, 0), (45, 2, 0), (49, 2, 0)]
control from 2766 lead 4 room 9.0 [(17, 2, 0), (18, 2, 0), (20, 2, 0), (22, 2, 0), (24, 2, 0), (26, 2, 0), (29, 2, 0), (32, 2, 0), (35, 2, 0), (38, 2, 0), (41, 2, 0), (45, 2, 0), (49, 2, 0), (53, 2, 0)]
control from 2766 lead 5 room 9.0 [(18, 2, 0), (20, 2, 0), (22, 2, 0), (24, 2, 0), (26, 2, 0), (29, 2, 0), (32, 2, 0), (35, 2, 0), (38, 2, 0), (41, 2, 0), (45, 2, 0), (49, 2, 0), (53, 2, 0), (57, 2, 0)]
Shell cwd was reset to /w/project
```

</details>

**05:41 Runs Bash**

```sh
cd /tmp/h && cat > resp3.py <<'E'
from first import *; import first
first.bm.close()
d=parse(open('/tmp/h/dead.txt').read()); load(START); run(d[:2600]); w16(0xa5de,0)   # exploration only
s=save()
for st in range(2752,2768,1):
    load(s); log=[]
    for n in range(2600,2800):
        frame(d[n] if n<2690 else (mask('B') if n>=st else 0))
        if n>=2758: log.append((n,s16(0x8044)+s16(0xc628),r16(0xc612),r16(0xc620)))
        if n>2700 and r16(0x819c)!=9: break
    print('B from',st,'-> room %x.%x at'%(r16(0x819c),r16(0x819e)),n,log[:0] if r16(0x819c)==4 else log[3:9])
E
/tmp/venv/bin/python resp3.py
```

<details><summary>Result</summary>

```text
B from 2752 -> room 4.0 at 2771 []
B from 2753 -> room 4.0 at 2771 []
B from 2754 -> room 4.0 at 2771 []
B from 2755 -> room 4.0 at 2771 []
B from 2756 -> room 4.0 at 2771 []
B from 2757 -> room 4.0 at 2771 []
B from 2758 -> room 4.0 at 2771 []
B from 2759 -> room 4.0 at 2771 []
B from 2760 -> room 4.0 at 2771 []
B from 2761 -> room 4.0 at 2771 []
B from 2762 -> room 4.0 at 2771 []
B from 2763 -> room 4.0 at 2771 []
B from 2764 -> room 4.0 at 2771 []
B from 2765 -> room 4.0 at 2771 []
B from 2766 -> room 9.0 at 2799 [(2761, 16, 0, 1), (2762, 16, 0, 1), (2763, 16, 0, 1), (2764, 16, 0, 1), (2765, 16, 0, 0), (2766, 16, 2, 0)]
B from 2767 -> room 9.0 at 2799 [(2761, 16, 0, 1), (2762, 16, 0, 1), (2763, 16, 0, 1), (2764, 16, 0, 1), (2765, 16, 0, 0), (2766, 16, 2, 0)]
Shell cwd was reset to /w/project
```

</details>

**05:41 Opus thinks**

> The mid-air jump works and lands in the Chain Room six frames after control returns. Next I'll search for a real path to the platform that doesn't touch the checkpoint, landing on the hint block's edge at x≈166, y=256.

**05:41 Runs Bash**

```sh
cd /tmp/h && /tmp/venv/bin/python /w/project/harness/live.py status searching "Slipping past the Furnace checkpoint: landing on the very edge of the hint block at the bottom of the shaft"; cat > hint.py <<'E'
from first import *; import first, time
begin('/tmp/h/first.txt'); wait(first.seq); base=list(first.seq); s=save()
A=[mask(a) for a in ('R','L','.','RB','LB','B')]
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def score(f):
    x,y,vx,vy=f[:,0],f[:,1],f[:,2],f[:,3]
    # follow the slope down to the shaft; close to it, prefer being fast in the fall and near x 166
    d=np.abs(x-166)+np.maximum(0,224-y)*0.7
    return -d+vy*2+rng.random(len(f))*6
def bucket(f): return (f[:,0]*400+f[:,1])*64+(f[:,2]+4)*8+np.clip(f[:,3]+4,0,7)
bucket.cap=3
goal=lambda f:(f[:,4]==0)&(f[:,1]==256)&(f[:,0]<=166)
prune=lambda f:(f[:,1]>262)|((f[:,1]>226)&((f[:,0]>172)))|(f[:,19]!=0)|(f[:,4]==15)
nm='Furnace: land on the hint block'; live.search_begin(nm,'stand on the edge of the hint block in the shaft, x 166 or less')
t=time.time(); last=[0]
def tick(a,f): live.search_tick(nm,a,f)
r=bm.run(s,A,score,goal,maxsteps=130,k=1,width=2200,prune=prune,verbose=30,bucket=bucket,tick=tick)
bm.close()
if r is None: live.search_end(nm,'not yet'); print('no',f'{time.time()-t:.0f}s'); raise SystemExit
q,b,f=r; live.search_end(nm,f'{len(q)} frames after entering'); print('on the block after',len(q),f[:8],f'{time.time()-t:.0f}s'); load(b)
seq=base+list(q); open('/tmp/h/hint.txt','w').write(fmt(seq)); p=picture(); png('/tmp/h/a.png',p); live.shot(p,len(seq),'9.0','on the edge of the hint block')
E
timeout 59 /tmp/venv/bin/python hint.py 0
```

<details><summary>Result</summary>

```text
  step 0 n 3 best -194.1 x 112 y 16 vx 0 vy 0 st 2 room 9.0 545 fps
  step 30 n 409 best -99.3 x 134 y 109 vx 2 vy 4 st 2 room 9.0 11106 fps
  step 60 n 2200 best -22.3 x 145 y 209 vx 2 vy 2 st 1 room 9.0 16267 fps
on the block after 82 [166 256   0   0   0   0   0   1] 46s
Shell cwd was reset to /w/project
```

</details>

**05:44 Opus thinks**

> Gomez lands on the block at x=166, but the crouch slide needs 165 or less, so I'm searching for an entry point that gets him there through the game's 4-pixel push.

**05:44 Runs Bash**

```sh
cd /tmp/h && sed -e 's/f\[:,0\]<=166)/f[:,0]<=165)/' -e 's/np.abs(x-166)+np.maximum(0,224-y)\*0.7/np.abs(x-161)*1.0+np.maximum(0,224-y)*0.7/' -e 's/x 166 or less/x 165 or less/' -e "s/hint.txt/hint2.txt/" -e 's/maxsteps=130,k=1,width=2200/maxsteps=100,k=1,width=1600/' hint.py > hint2.py && timeout 59 /tmp/venv/bin/python hint2.py 1
```

<details><summary>Result</summary>

```text
  step 0 n 3 best -187.9 x 113 y 16 vx 1 vy 0 st 2 room 9.0 724 fps
  step 30 n 384 best -93.8 x 134 y 109 vx 2 vy 4 st 2 room 9.0 16767 fps
  step 60 n 1600 best -18.6 x 144 y 208 vx 2 vy 2 st 1 room 9.0 23714 fps
on the block after 83 [165 256   0   0   0   0   0   1] 23s
Shell cwd was reset to /w/project
```

</details>

**05:44 Opus**

x=165 reached in 83 frames. Now the full chain: turn right, crouch, slide left over the checkpoint, drop, ride the platform, and die on it.

**05:45 Runs Bash**

```sh
cd /tmp/h && cat > crawl.py <<'E'
from first import *; import first, time
begin('/tmp/h/hint2.txt'); seq=list(first.seq)
def st(): return dict(x=s16(0x8042)+s16(0xc626),y=s16(0x8044)+s16(0xc628),st=r16(0xc612),face=r16(0xc69c),a5de=r16(0xa5de),c620=r16(0xc620),hearts=r16(0xa5d6))
def do(k,n=1):
    for _ in range(n): frame(mask(k)); seq.append(mask(k))
do('LR'); print(st()); do('D',2); print(st())
n=0
while n<60:
    do('.'); n+=1
    if st()['x']<=138: break
print('crawl',n,st()); do('D',1); print(st()); do('LD',1); print(st()); do('L',2); print(st())
p=picture(); png('/tmp/h/a.png',p)
if st()['a5de']: print('checkpoint touched'); bm.close(); raise SystemExit
live.shot(p,len(seq),'9.0','sliding over the checkpoint')
b0=save(); base=list(seq)
A=[mask(a) for a in ('R','L','RB','LB','.','B')]
D=field.Field([(3,21),(4,21),(3,22),(4,22)],block=[(10,21),(11,21),(12,21)])
bad=lambda f:(f[:,19]!=0)|((f[:,4]==15)&((f[:,20]&1)==0))
nm='Furnace: die on the platform'; live.search_begin(nm,'last heart lost while standing on the platform')
r=bm.run(b0,A,lambda f:-np.minimum(D(f),500)+np.abs(f[:,2])*0.5+(f[:,20]&1)*100,lambda f:(f[:,4]==15)&((f[:,20]&1)==1),maxsteps=200,k=2,width=200,prune=bad,verbose=40,tick=lambda a,f:live.search_tick(nm,a,f))
bm.close()
if r is None: live.search_end(nm,'no'); print('no death'); raise SystemExit
q,b,f=r; live.search_end(nm,f'{len(q)} frames'); seq=base+list(q); print('dead after',len(q),'total',len(seq),f[:16],flush=True)
open('/tmp/h/dying.txt','w').write(fmt(seq))
E
timeout 58 /tmp/venv/bin/python crawl.py
```

<details><summary>Result</summary>

```text
{'x': 164, 'y': 256, 'st': 0, 'face': 0, 'a5de': 0, 'c620': 0, 'hearts': 1}
{'x': 164, 'y': 256, 'st': 3, 'face': 0, 'a5de': 0, 'c620': 0, 'hearts': 1}
crawl 26 {'x': 138, 'y': 256, 'st': 3, 'face': 0, 'a5de': 0, 'c620': 0, 'hearts': 1}
{'x': 138, 'y': 256, 'st': 2, 'face': 0, 'a5de': 0, 'c620': 0, 'hearts': 1}
{'x': 138, 'y': 256, 'st': 2, 'face': 1, 'a5de': 0, 'c620': 0, 'hearts': 1}
{'x': 138, 'y': 256, 'st': 2, 'face': 1, 'a5de': 0, 'c620': 0, 'hearts': 1}
  step 0 n 2 best -52.0 x 138 y 258 vx 0 vy 1 st 2 room 9.0 2937 fps
  step 40 n 200 best -499.0 x 41 y 389 vx -2 vy 4 st 2 room 9.0 32586 fps
  step 80 n 200 best 99.9 x 41 y 327 vx -2 vy 0 st 0 room 9.0 31153 fps
dead after 196 total 2622 [ 43 342   1   0  15 -20  14   0   9   0   0   2   0   0   2   0]
Shell cwd was reset to /w/project
```

</details>

**05:45 Opus**

The full Furnace skip works on real inputs: he dies on the platform at frame 2622 without having touched the checkpoint. Next comes the respawn and the mid-air jump, with B held throughout.

**05:45 Runs Bash**

```sh
cd /tmp/h && cat > skip.py <<'E'
from first import *; import first
begin('/tmp/h/dying.txt'); seq=list(first.seq); n0=len(seq)
while r16(0x819c)!=4 and len(seq)<n0+500: frame(mask('B')); seq.append(mask('B'))
print('room %x.%x'%(r16(0x819c),r16(0x819e)),'after death +',len(seq)-n0,'total',len(seq),'hearts',r16(0xa5d6),'lives',hex(r16(0xa5d4)))
if r16(0x819c)==4:
    open('/tmp/h/first.txt','w').write(fmt(seq)); publish(seq)
    s=save(); 
    for _ in range(200):
        frame(0)
        if not loading(): break
    for _ in range(12): frame(0)
    p=picture(); png('/tmp/h/a.png',p); live.shot(p,len(seq),'4.0','out of the Furnace ceiling, into the Chain Room')
bm.close()
E
/tmp/venv/bin/python skip.py; date; /tmp/venv/bin/python /w/project/harness/live.py status searching "The skip works: four bosses bypassed. Now finding a way through the chain rooms"
```

**05:45 Runs Read**

```text
{
 "file_path": "/tmp/h/a.png"
}
```

<details><summary>Result</summary>

```text
room 4.0 after death + 234 total 2856 hearts 2 lives 0x4
Fri Dec 25 22:45:22 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**05:45 Opus**

The skip is real. Gomez is in the Chain Room 47.7 seconds after power-on, with all four bosses bypassed. I'm posting it and starting the chain rooms in the background.

**05:45 Runs Bash**

```sh
cd /tmp/h && lab post --title "Four bosses skipped: dying gets Gomez into the endgame" --text "On the Mega Drive the SNES wall clip misses by one pixel, so this is a different way in. Gomez clips the edge of the Furnace shaft, slides crouched over a checkpoint, then loses his last heart while standing on a moving platform. The game forgets to clear its 'on a platform' flag, so after the respawn he…
cat > f3.py <<'E'
from first import *; import first
begin('/tmp/h/first.txt')
def room(): wait(first.seq); return r16(0x819c)<<4|r16(0x819e)
print('start in %x'%room(), 'hearts',r16(0xa5d6), flush=True)
W40=[((5,23),(18,20),14),((18,20),(5,23),14)]
def until_switch(name,tiles,warps=(),**k):
    while True:
        g=lambda f:(f[:,11]==0)|((f[:,10]!=0))
        if not seg(name,0,tiles,goalf=g,maxsteps=500,k=2,warps=warps,**k): return False
        wait(first.seq)
        if r8(0xc394)==0: return True
def until_room(name,target,tiles,warps=(),**k):
    while True:
        if not seg(name,target,tiles,goalf=lambda f:(f[:,10]!=0),maxsteps=700,k=2,warps=warps,**k): return False
        print('  now in %x'%room(),flush=True)
        if room()==target: return True
if __name__=='__main__':
    ok=until_switch('4.0 switch',[(26,12),(27,12)],W40,width=150)
    ok=ok and until_room('4.0 door',0x41,[(32,5)],W40,width=150)
    first.bm.close()
E
nohup /tmp/venv/bin/python f3.py > f3.log 2>&1 &
sleep 40; cat /tmp/h/f3.log
```

<details><summary>Result</summary>

```text
<persisted-output>
Output too large (32KB). Full output saved to: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tool-results/bxjdv5ae0.txt

Preview (first 2KB):
posted
saved 3956655 (7 files changed, 3 insertions(+), 3 deletions(-))
start in 40 hearts 2
  start est 260.0
4.0 switch ok 2 frames, total 2972 0.0s
  start est 100000.0
4.0 switch ok 2 frames, total 3117 0.0s
  start est 260.0
4.0 switch ok 2 frames, total 3256 0.0s
  start est 100000.0
4.0 switch ok 2 frames, total 3400 0.0s
  start est 260.0
4.0 switch ok 2 frames, total 3539 0.0s
  start est 100000.0
4.0 switch ok 2 frames, total 3683 0.0s
  start est 260.0
4.0 switch ok 2 frames, total 3822 0.0s
  start est 100000.0
4.0 switch ok 2 frames, total 3966 0.0s
  start est 260.0
4.0 switch ok 2 frames, total 4105 0.0s
  start est 100000.0
4.0 switch ok 2 frames, total 4250 0.0s
  start est 260.0
4.0 switch ok 2 frames, total 4389 0.0s
  start est 100000.0
4.0 switch ok 2 frames, total 4533 0.0s
  start est 260.0
4.0 switch ok 2 frames, total 4672 0.0s
  start est 100000.0
4.0 switch ok 2 frames, total 4816 0.0s
  start est 260.0
4.0 switch ok 2 frames, total 4955 0.0s
  start est 100000.0
4.0 switch ok 2 frames, total 5099 0.0s
  start est 260.0
… 34 more lines
```

</details>

**05:46 Opus thinks**

> The loop was counting walking out of the door as progress and overwriting the published route, so I'm stopping it, restoring the real 2,856-frame route, and tightening the goal to count only the right doors.

**05:46 Runs Bash**

```sh
pkill -f f3.py; cd /tmp/h && /tmp/venv/bin/python skip.py && cp first.txt best_4.0.txt && awk '{s+=$1} END {print "published frames:", s}' /tmp/current.txt
python3 -I - <<'E'
p='/tmp/h/f3.py'; s=open(p).read()
s=s.replace("g=lambda f:(f[:,11]==0)|((f[:,10]!=0))\n        if not seg(name,0,tiles,goalf=g,","here=room(); g=lambda f:(f[:,11]==0)|((f[:,10]!=0)&((f[:,8]<<4|f[:,9])==here))\n        if not seg(name,0,tiles,goalf=g,stay=(here,),")
s=s.replace("if not seg(name,target,tiles,goalf=lambda f:(f[:,10]!=0),","here=room(); g=lambda f:(f[:,10]!=0)\n        if not seg(name,target,tiles,goalf=g,stay=(here,target),")
s=s.replace("begin('/tmp/h/first.txt')","begin('/tmp/h/best_4.0.txt')")
open(p,'w').write(s)
p='/tmp/h/first.py'; s=open(p).read()
s=s.replace("warp=False,**kw","warp=False,stay=None,**kw").replace("    prune=lambda f:(f[:,4]==15)|(f[:,12]<max(hp-1,1))","    prune=lambda f:(f[:,4]==15)|(f[:,12]<max(hp-1,1))|(~np.isin(f[:,8]<<4|f[:,9],stay) if stay else False)")
# a goal that would be pruned is no goal
s=s.replace("    goal=goalf or","    goal0=goalf or").replace("    hp=r16(0xa5d6)\n","    hp=r16(0xa5d6)\n",1)
s=s.replace("    nm=f'first run","    goal=lambda f:goal0(f)&~prune(f)\n    nm=f'first run")
open(p,'w').write(s)
E
sed -n 18,48p first.py; nohup /tmp/venv/bin/python f3.py > f3.log 2>&1 & sleep 25; cat /tmp/h/f3.log
```

<details><summary>Result</summary>

```text
room 4.0 after death + 234 total 2856 hearts 2 lives 0x4
published frames: 2856
        frame(b); seq.append(b)
def feat():
    a=np.zeros(24,np.int32); L.tas_features(a.ctypes.data_as(tas.ctypes.c_void_p)); return a
def seg(name,target,tiles,acts=ACT,width=300,k=2,maxsteps=400,vw=0.15,bonus=None,goalf=None,warp=False,stay=None,**kw):
    """play from the current core state until area.room == target"""
    global seq
    wait(seq); s=save(); D=field.Field(tiles,**kw); print('  start est',D(np.array([feat()]))[0])
    A,R=target>>4,target&15
    def score(f): 
        v=-D(f)
        if bonus is not None: v=v+bonus(f)
        return v+vw*np.abs(f[:,2])*4
    if goalf is None and warp: goalf=lambda f:(f[:,10]!=0)
    goal0=goalf or (lambda f:(f[:,8]==A)&(f[:,9]==R))
    hp=r16(0xa5d6)
    prune=lambda f:(f[:,4]==15)|(f[:,12]<max(hp-1,1))|(~np.isin(f[:,8]<<4|f[:,9],stay) if stay else False)
    goal=lambda f:goal0(f)&~prune(f)
    nm=f'first run: {name}'; live.search_begin(nm,f'reach {target:x} in as few frames as possible')
    t=time.time(); a0=bm.attempts
    r=bm.run(s,acts,score,goal,maxsteps=maxsteps,k=k,width=width,prune=prune,verbose=40,tick=lambda a,f:live.search_tick(nm,a,f))
    if r is None: live.search_end(nm,'no way through yet'); print(name,'FAILED'); return False
    q,b,f=r; live.search_end(nm,f'{len(q)} frames'); 
    load(b); seq+=list(q); print(name,'ok',len(q),'frames, total',len(seq),f'{time.time()-t:.1f}s',flush=True)
    open('/tmp/h/first.txt','w').write(fmt(seq)); publish(seq); pickle.dump((bytes(seq)),open('/tmp/h/first.pkl','wb'))
    try: live.shot(picture(),len(seq),name,'through the door')
    except Exception as e: print('shot',e)
    return True
start in 40 hearts 2
  start est 260.0
  step 0 n 7 best -257.4 x 74 y 540 vx 1 vy -4 st 1 room 4.0 1349 fps
  step 40 n 150 best -153.8 x 211 y 402 vx 2 vy -4 st 1 room 4.0 11552 fps
  step 80 n 150 best -181.3 x 249 y 392 vx -2 vy 2 st 2 room 4.0 12352 fps
  step 120 n 150 best -103.4 x 296 y 368 vx 1 vy -4 st 1 room 4.0 13444 fps
Shell cwd was reset to /w/project
```

</details>

**05:47 Runs Bash**

```sh
sleep 12; cat /tmp/h/f3.log | tail -4; uptime; cd /w/project && /tmp/venv/bin/python harness/render.py /tmp/h/best_4.0.txt --splits | head -40; cat > /tmp/h/route.py <<'E'
# the route on the page, from a real movie: rooms walked, their first frame and length; the rest is still ahead
import sys, subprocess, json, re
sys.path.insert(0,'/w/project/harness'); import live
NAMES={'1.0':'Addams Residence','0.0':'Hall of Stairs','5.0':'The Kitchen','5.2':"Granny's Stove",'9.0':'The Furnace','4.0':'The Chain Room','4.1':'Amazing Chains','4.2':'Hall of Chains','4.3':'The Steps Down','4.4':'Chain of Coins','4.5':'The Piranha Tank','4.6':"Don't Go Down",'c.0':'The Caves','c.2':'Down Deeper','c.3':'The Catacombs','c.5':'The Mine Shaft','c.6':'The Big Cavern','c.8':'The Vol…
AHEAD=['4.1','4.2','4.3','4.4','c.0','c.2','c.3','c.5','c.6','c.8','c.9','c.a','e.0','e.1','e.2']
NOTES={'9.0':'Dies on a moving platform; the respawn may jump in mid-air, up through the ceiling'}
def update(splits,note=None,done_last=False,order=None):
    """splits: [(room,start,frames)]"""
    rooms=[]; seen=[r for r,_,_ in splits]
    for i,(r,s,n) in enumerate(splits):
        last=i==len(splits)-1 and not done_last
        rooms.append(dict(id=r,name=NAMES.get(r,r),status='working' if last else 'done',frames=None if last else n,start=s,note=NOTES.get(r),shot=None))
    if not done_last:
        a=order or AHEAD; k=a.index(seen[-1])+1 if seen[-1] in a else 0
        for r in a[k:]: rooms.append(dict(id=r,name=NAMES[r],status='ahead',frames=None,start=None,note=NOTES.get(r),shot=None))
    live.route(rooms,note)
def splits_of(movie):
    o=subprocess.run(['/tmp/venv/bin/python','/w/project/harness/render.py',movie,'--splits'],capture_output=True,text=True).stdout
    try: return [(d['id'],d['start'],d['frames']) for d in json.loads(o)]
    except Exception: pass
    out=[]
    for l in o.splitlines():
        m=re.match(r'\s*([0-9a-f]\.[0-9a-f])\D+?(\d+)\D+(\d+)',l)
        if m: out.append((m[1],int(m[2]),int(m[3])))
    return out
if __name__=='__main__':
    s=splits_of(sys.argv[1]); print(s); update(s,sys.argv[2] if len(sys.argv)>2 else None)
E
```

<details><summary>Result</summary>

```text
4.0 switch ok 360 frames, total 3330 37.3s
  start est 444.375
  step 0 n 3 best -441.7 x 418 y 161 vx -2 vy 0 st 2 room 4.0 22829164 fps
  step 40 n 150 best -346.8 x 336 y 384 vx -2 vy 0 st 0 room 4.0 69939 fps
 22:47:13 up 5 days,  4:07,  0 users,  load average: 68.96, 57.37, 43.25
1.0  Addams Residence   start    341  frames   117     1.95 s
0.0  Hall of Stairs     start    458  frames   274     4.57 s
5.0  The Kitchen        start    732  frames   239     3.99 s
5.2  Granny's Stove     start    971  frames  1242    20.73 s
9.0  The Furnace        start   2213  frames   472     7.88 s
10.0 10.0               start   2685  frames    83     1.39 s
9.0  The Furnace        start   2768  frames    88     1.47 s
```

</details>

**05:47 Runs Bash**

```sh
cd /tmp/h && python3 -I - <<'E'
p='/tmp/h/route.py'; s=open(p).read()
s=s.replace("    return out\n","    m=[]\n    for r,a,n in out:\n        if r=='10.0': m[-1]=(m[-1][0],m[-1][1],m[-1][2]+n); continue\n        if m and m[-1][0]==r: m[-1]=(r,m[-1][1],m[-1][2]+n)\n        else: m.append((r,a,n))\n    return m\n")
open(p,'w').write(s)
E
cat > f6.py <<'E'
from f3 import *; import first, sys
LEGS=[ # room, kind, target, feet tiles, options
 ('4.1','switch',0x41,[(10,12),(11,12)],{}), ('4.1','door',0x42,[(23,5)],{}), ('4.2','door',0x43,[(75,10)],{}), ('4.3','door',0x44,[(14,14),(15,14)],{}), ('4.4','door',0xc0,[(12,95)],{}),
 ('c.0','door',0xc2,[(195,8)],{}), ('c.2','door',0xc3,[(6,54)],{}), ('c.3','door',0xc5,[(195,9)],{}), ('c.5','door',0xc6,[(14,120)],{}), ('c.6','door',0xc8,[(195,8)],{}),
 ('c.8','door',0xc9,[(195,8)],{}), ('c.9','door',0xca,[(195,8)],{}), ('c.a','door',0xe0,[(188,6)],{}), ('e.0','door',0xe1,[(8,11),(9,11)],{}), ('e.1','door',0xe2,[(154,8)],{})]
def go(only=None):
    done=[]
    for r,kind,tgt,tiles,o in LEGS:
        here='%x.%x'%(room()>>4,room()&15)
        if r!=here or (r,kind) in done: continue
        if kind=='switch' and r8(0xc394)==0: continue
        nm=f'{r} {"switch" if kind=="switch" else "to the next door"}'
        live.status('searching',f'First run, {r}: '+('looking for the switch that opens the gate' if kind=='switch' else 'finding a way to the next door'))
        ok=False
        for w in (o.get('width',80),240,700):
            f=(until_switch if kind=='switch' else until_room)
            ok=f(nm,tiles,width=w) if kind=='switch' else f(nm,tgt,tiles,width=w)
            if ok: break
        if not ok: print('STUCK at',r,kind,flush=True); return False
        done.append((r,kind))
        import route; route.update(route.splits_of('/tmp/h/first.txt'))
    return True
if __name__=='__main__':
    first.begin(sys.argv[1]); print('start in %x'%room(),'hearts',r16(0xa5d6),flush=True)
    print('ALL' if go() else 'STOPPED', 'room %x'%room()); bm.close()
E
/tmp/venv/bin/python route.py /tmp/h/best_4.0.txt "Skips the four bosses: out through the Furnace ceiling"; tail -5 f3.log
for o in 5; do python3 -I - <<'E'
# the Judge: which tile spawns him, and his script
rom=open('/w/rom/addams.bin','rb').read()
E
done; /tmp/venv/bin/python maps.py e.2
```

<details><summary>Result</summary>

```text
[('1.0', 341, 117), ('0.0', 458, 274), ('5.0', 732, 239), ('5.2', 971, 1242), ('9.0', 2213, 560)]
  step 0 n 3 best -441.7 x 418 y 161 vx -2 vy 0 st 2 room 4.0 22829164 fps
  step 40 n 150 best -346.8 x 336 y 384 vx -2 vy 0 st 0 room 4.0 69939 fps
  step 80 n 150 best -277.6 x 284 y 481 vx 1 vy -4 st 1 room 4.0 44843 fps
  step 120 n 150 best -275.3 x 290 y 473 vx 1 vy -4 st 1 room 4.0 40695 fps
  step 160 n 150 best -276.5 x 288 y 471 vx 1 vy -4 st 1 room 4.0 36718 fps
== e.2 24x15 exits ['00', '00', '00', '00', '00', '00', '00', '00'] spawn 16,16 c 40,160 dims [24, 15, 1, 7, 1, 1, 14, 2, 2, 14, 0, 191]
[1 line of game data left out]
  0:  .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  1:  3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a
  2:  3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a
  3:  3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a
  4:  3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a
  5:  3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a
  6:  3a .. .. .. .. .. .. .. .. .. .. 93 .. .. .. .. .. .. .. .. .. .. .. 3a
  7:  3a .. .. .. .. .. .. .. .. 30 30 30 30 30 30 .. .. .. .. .. .. .. .. 3a
  8:  3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a
  9:  3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a
 10:  3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a
 11:  3a .. .. .. .. .. .. .. 30 30 30 .. .. 30 30 30 .. .. .. .. .. .. .. 3a
 12:  3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a
 13:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
 14:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
Shell cwd was reset to /w/project
```

</details>

**05:47 Opus**

The switch is done, but the second leg is stuck near x=290. I'll dump a picture of the stuck state.

**05:47 Runs Bash**

```sh
pkill -f f3.py; cd /tmp/h && cp first.txt best_4.0sw.txt && cat > dbg.py <<'E'
from first import *; import first
begin('/tmp/h/best_4.0sw.txt'); wait(first.seq); s=save()
print('5e type',r8(0xc394),'hearts',r16(0xa5d6))
D=field.Field([(32,5)],warps=[((5,23),(18,20),14),((18,20),(5,23),14)])
def path(x,y,j):
    out=[]; 
    return D.D[y,x]
for y in range(24,37): print(y,' '.join('%4d'%min(9999,D.D[y,x].min()) for x in range(10,39)))
r=bm.run(s,ACT,lambda f:-D(f)+np.abs(f[:,2])*0.6,lambda f:(f[:,0]>=286)&(f[:,1]>=460)&(f[:,0]<300),maxsteps=200,k=2,width=100,prune=lambda f:(f[:,4]==15)|(f[:,12]<1),verbose=50)
bm.close()
q,b,f=r; load(b); print(f[:16]); png('/tmp/h/a.png',picture(),2)
E
timeout 55 /tmp/venv/bin/python dbg.py
```

**05:47 Runs Read**

```text
{
 "file_path": "/tmp/h/a.png"
}
```

<details><summary>Result</summary>

```text
5e type 0 hearts 2
24 9999 9999  356  348  340  332  324  316  324  332  340  348  356  364  372  380 9999 9999 9999  164  156  148  140 9999 9999 9999 9999 9999 9999
25 9999 9999  352  344  336  328  320  312  320  328  336  344  352  360  368  376 9999 9999 9999  168  160  168  176  184  192  200  208  216 9999
26 9999 9999  348  340  332  324  316  308 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999  172  164  172  180  188  196  204  212  220 9999
27 9999 9999  344  336  328  320  312  304 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999  176  168  176  184  192  200  208  216  224 9999
28  356  348  340  332  324  316  308  300 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999  180  172  180  188  196  204  212  220  228 9999
29  352  344  336  328  320  312  304  296 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999  184  176  184  192  200  208  216  224  232 9999
30  348  340  332  324  316  308  300  292  284  292  300  308  316  308  300  292 9999  204  196  188  180  188  196  204  212  220  228  236 9999
31  344  336  328  320  312  304  296  288  280  272  264  256  248  240  232  224  216  208  200  192  184  192  200  208  216  224  232  240 9999
32  348  340  332  324  316  308  300  292  284  276  268  260  252  244  236  228  220  212  204  196  188  196  204  212  220  228  236  244 9999
33  352  344  336  328  320  312  304  296  288  296  304  312  320  312  304  296  288  280  272  264  256  248  240  232  224  232  240  248 9999
34  356  348  340  332  324  316  308  300  292  300 9999 9999 9999 9999 9999 9999 9999 9999  276  268  260  252  244  236  228  236  244  252 9999
35  360  352  344  336  328  320  312  304  296  304 9999 9999 9999 9999 9999 9999 9999 9999  280  272  264  256  248  240  232  240  248  256 9999
36  364  356  348  340  332  324  316  308  300  308 9999 9999 9999 9999 9999 9999 9999 9999  284  276  268  260  252  244  236  244  252  260 9999
  step 0 n 3 best -441.7 x 418 y 161 vx -2 vy 0 st 2 room 4.0 1451 fps
  step 50 n 100 best -326.8 x 296 y 384 vx -2 vy 0 st 0 room 4.0 12107 fps
[286 477   1  -4   1   9  14   0   4   0   0   0   2   0   2   4]
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**05:48 Opus thinks**

> The distance estimate let Gomez drift sideways mid-air, so he kept trying to float across gaps. I'm swapping it for one that follows the real jump arc and ladders, written in C.

**05:49 Runs Bash**

```sh
cat > /w/project/harness/field.c <<'E'
/* Frames-to-goal for every (column, feet height in half tiles, motion) of a room, moving the way Gomez moves:
 * walk, jump along the real arc, fall, climb. Forward transitions, relaxed until nothing changes. */
#include <stdint.h>
#include <string.h>
#include <math.h>
#define MAXP 24
enum { G = 0, LAD = 1, AIR = 2 };
static int W, H, NP; static const uint8_t *T, *S; /* T types, S raw tiles */
static float step; static int dv[MAXP]; static float *D; static uint8_t *HZ;
static inline int ty(int x, int r) { return (x < 0 || r < 0 || x >= W || r >= H) ? 2 : T[r * W + x]; }
static inline int solid(int t) { return t == 2 || t == 9 || t == 10; }
static inline int flo(int t) { return t == 1 || t == 2 || t == 5 || t == 9 || t == 10 || t == 11 || t == 12; }
static inline int clr(int x, int h) { int f = 8 * h + 7, r0 = f >> 4, r1 = (f - 31) >> 4; for (int r = r1; r <= r0; r++) { if (r < 0) return 0; if (solid(ty(x, r)) || HZ[r * W + x] == 2) return 0; } return !HZ[r0 * W + x]; }
static inline int sup(int x, int h) { int r = (8 * h + 7) >> 4; int t = ty(x, r); if (t >= 0x80) return 1; if (!(h & 1)) return 0; int b = ty(x, r + 1); return flo(b) || b >= 0x80; }
static inline int lad(int x, int h) { int r = (8 * h + 7) >> 4; int a = ty(x, r), b = ty(x, r - 1); return a == 5 || a == 6 || b == 5 || b == 6; }
#define N(x, h, p) (((h) * W + (x)) * NP + (p))
static float airstep(int x, int h, int p) {
  float best = 1e6f; int q = p + 1 < NP ? p + 1 : NP - 1; int v = dv[p - AIR];
  for (int dx = -1; dx <= 1; dx++) {
    int nx = x + dx; if (nx < 0 || nx >= W) continue;
    if (v <= 0) { /* rising: up in the old column as far as it goes, then over */
      int y = h; for (int k = 0; k < -v; k++) { if (y - 1 >= 0 && (clr(x, y - 1) || clr(nx, y - 1))) y--; else break; }
      for (int e = 0; e < 2; e++) { int yy = e ? h : y; if (yy != h && e) continue; if (clr(nx, yy)) { float c = D[N(nx, yy, (yy == h + v) ? q : (q > 5 ? q : q))]; if (c + step < best) best = c + step; } if (y == h) break; }
    } else { int y = h, cx = x; int over = 0;
      if (dx && clr(nx, h)) { cx = nx; over = 1; }
      if (dx && !over && !clr(nx, h + 1)) continue;
      int landed = 0;
      for (int k = 0; k < v; k++) {
        if (k && sup(cx, y) ) { float c = D[N(cx, y, G)] + step * (float)k / v; if (c < best) best = c; landed = 1; break; }
        if (clr(cx, y + 1)) y++; else { landed = 2; break; }
        if (dx && !over && clr(nx, y)) { cx = nx; over = 1; }
      }
      if (landed == 1) continue;
      if (sup(cx, y)) { float c = D[N(cx, y, G)] + step; if (c < best) best = c; }
      else if (landed == 0) { float c = D[N(cx, y, q)] + step; if (c < best) best = c; }
    }
  }
  return best;
}
/* out: float [H*2][W][NP]; returns NP */
int field_build(int w, int h, const uint8_t *types, const uint8_t *haz, const int32_t *goal, int ngoal, const int32_t *warp, int nwarp, float vx, float *out, int np_only) {
  static const int rise[17] = {0,0,0,0,1,1,2,2,2,2,3,3,3,3,3,4,4};
  float y[400]; int n = 0; float c = 0; y[n++] = 0;
  for (int i = 0; i < 8; i++) { c -= 4; y[n++] = c; }
  for (int i = 16; i >= 0; i--) { c -= rise[i]; y[n++] = c; }
  int up = n; for (int i = 1; i < 60; i++) { c += i <= 16 ? rise[i] : 4; y[n++] = c; }
  step = 16.0f / vx; int P = 0;
  for (int i = 0; i < MAXP - AIR; i++) { float a = i * step, b = a + step; if (b >= n - 2) break; dv[i] = (int)lroundf(y[(int)lroundf(b)] / 8) - (int)lroundf(y[(int)lroundf(a)] / 8); P++; if (a > up + 16) break; }
  NP = AIR + P; W = w; H = h; T = types; D = out; HZ = (uint8_t *)haz;
  if (np_only) return NP;
  int H2 = H * 2, tot = H2 * W * NP; int start_fall = 0; { float best = -1e9; for (int i = 0; i < P; i++) if (y[(int)lroundf(i * step)] <= -64.5f && y[(int)lroundf(i*step)] > best) { best = y[(int)lroundf(i*step)]; start_fall = i; } }
  int f0 = (int)ceilf(up / step); if (f0 >= P) f0 = P - 1; start_fall = f0;
  for (int i = 0; i < tot; i++) out[i] = 1e5f;
  static uint8_t isg[1 << 20]; memset(isg, 0, H2 * W);
  for (int i = 0; i < ngoal; i++) for (int k = 0; k < 2; k++) { int gx = goal[i * 2], gh = goal[i * 2 + 1] * 2 + k; if (gx >= 0 && gx < W && gh < H2) { isg[gh * W + gx] = 1; for (int p = 0; p < NP; p++) out[N(gx, gh, p)] = 0; } }
  for (int it = 0; it < 1200; it++) {
    int ch = 0;
    for (int hh0 = 0; hh0 < H2; hh0++) { int hh = it & 1 ? H2 - 1 - hh0 : hh0;
      for (int x0 = 0; x0 < W; x0++) { int x = it & 2 ? W - 1 - x0 : x0;
… 70 more lines
```

<details><summary>Result</summary>

```text
5e type 0 hearts 2
24 9999 9999  282  274  267  267  267  267  267  274  282  286  294  301  309  317 9999 9999 9999  124  116  116  116 9999 9999 9999 9999 9999 9999
25 9999 9999  282  275  266  258  258  258  258  282  283  290  298  306  314  318 9999 9999 9999  126  124  126  134  139  150  160  168  176 9999
26 9999 9999  282  274  267  258  258  258 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999  126  126  126  134  142  150  160  168  176 9999
27 9999 9999  279  274  266  258  251  251 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999  134  134  134  134  142  150  160  168  176 9999
28  295  287  279  274  266  258  250  250 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999  136  136  136  138  142  154  160  168  176 9999
29  295  287  279  269  261  253  245  245 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999  144  144  144  144  150  160  160  168  176 9999
30  295  287  279  273  265  257  250  241  229  221  214  206  203  195  187  187 9999  162  148  146  146  146  148  152  164  164  168  176 9999
31  295  287  279  269  261  254  246  238  230  223  215  209  203  196  188  182  176  162  152  152  152  152  152  160  168  168  168  176 9999
32  295  287  279  273  264  256  248  240  232  223  215  208  200  197  189  181  173  162  158  158  158  158  158  162  174  174  176  180 9999
33  295  287  279  269  262  254  246  239  231  224  220  212  204  197  194  186  178  170  170  170  170  170  170  170  178  178  178  186 9999
34  295  287  283  274  264  256  248  240  233  225 9999 9999 9999 9999 9999 9999 9999 9999  187  187  191  190  186  184  184  184  186  190 9999
35  295  287  282  274  262  254  247  239  236  228 9999 9999 9999 9999 9999 9999 9999 9999  186  186  194  194  188  188  188  188  188  194 9999
36  299  299  299  275  266  256  248  241  233  233 9999 9999 9999 9999 9999 9999 9999 9999  195  195  195  200  196  194  194  194  196  200 9999
Shell cwd was reset to /w/project
```

</details>

**05:49 Opus**

The new estimate looks right: 287 frames from the shaft to the exit, going round through the gate and up the chains. Restarting the chain from the switch.

**05:49 Runs Bash**

```sh
cd /tmp/h && python3 -I - <<'E'
p='/tmp/h/f6.py'; s=open(p).read()
s=s.replace("LEGS=[ # room, kind, target, feet tiles, options\n","LEGS=[ # room, kind, target, feet tiles, options\n ('4.0','switch',0x40,[(26,12),(27,12)],dict(warps=W40)), ('4.0','door',0x41,[(32,5)],dict(warps=W40)),\n")
s=s.replace("until_switch(","until_switch(") .replace("f(nm,tiles,width=w) if kind=='switch' else f(nm,tgt,tiles,width=w)","f(nm,tiles,o.get('warps',()),width=w) if kind=='switch' else f(nm,tgt,tiles,o.get('warps',()),width=w)")
open(p,'w').write(s)
E
nohup /tmp/venv/bin/python f6.py best_4.0sw.txt > f6.log 2>&1 & sleep 30; cat /tmp/h/f6.log; uptime
```

<details><summary>Result</summary>

```text
start in 40 hearts 2
start in 40 hearts 2
  start est 366.0875
  step 0 n 3 best -362.0 x 418 y 161 vx -2 vy 0 st 2 room 4.0 1110 fps
  step 40 n 80 best -290.5 x 342 y 368 vx -2 vy 0 st 2 room 4.0 14169 fps
  step 80 n 80 best -229.1 x 284 y 520 vx 2 vy 4 st 2 room 4.0 12097 fps
  step 120 n 80 best -174.8 x 412 y 512 vx 2 vy 0 st 0 room 4.0 11928 fps
  step 160 n 80 best -99998.8 x 451 y 552 vx 2 vy 4 st 2 room 4.0 11864 fps
  step 200 n 80 best -152.1 x 443 y 471 vx 2 vy -3 st 2 room 4.0 12076 fps
  step 240 n 80 best -117.0 x 468 y 347 vx 0 vy -2 st 4 room 4.0 12038 fps
 22:49:47 up 5 days,  4:09,  0 users,  load average: 60.94, 58.53, 45.86
Shell cwd was reset to /w/project
```

</details>

**05:49 Opus**

It's working its way through. While that runs, I'm reading the Judge's script to plan the boss fight.

**05:49 Runs Bash**

```sh
cd /tmp/h && /tmp/venv/bin/python - <<'E'
import script as S
# walk the dispatcher of object 0x93 linearly: area == N -> goto
p=0xf77d2
while p<0xf7834:
    w=S.SW(p)
    if w==-16: a=S.W(p+2); print('area',hex(a),end=' '); p+=4
    elif w==-1: print('-> goto',hex(S.LL(p+2))); p+=6
    elif w in(-12,-11): p+=4
    else: print(hex(p),w); break
E
sleep 5; tail -3 f6.log
```

<details><summary>Result</summary>

```text
area 0x5 -> goto 0xfa4d0
area 0x2 -> goto 0xf9f00
area 0x9 -> goto 0xf9ac2
area 0x3 -> goto 0xf979c
area 0xb -> goto 0xf9316
area 0xd -> goto 0xf8acc
area 0xe -> goto 0xf7b48
  now in 41
  start est 100004.0
  step 0 n 7 best -100002.6 x 106 y 60 vx 1 vy -4 st 1 room 4.1 36817718 fps
Shell cwd was reset to /w/project
```

</details>

**05:50 Runs Bash**

```sh
cd /tmp/h && sed -i 's/maxn=80/maxn=150/' script.py && /tmp/venv/bin/python script.py f7b48 | head -150; tail -2 f6.log
```

<details><summary>Result</summary>

```text
== object f7b48 script f7b48
f7b48: poke 7 0xffc5ae
f7b50: poke 14 0xffc6d0
f7b58: poke 80 0xffc704
f7b60: anim 0xf8830
f7b66: hide 
[1 line of game data left out]
f7b6e: poke 0 0xffc6ce
f7b76: asm 0xfd888
f7b7c: spawn 0xf82de
f7b82: call 0xf7c82
f7b88: call 0xf7c82
f7b8e: call 0xf7c82
f7b94: call 0xf7c82
f7b9a: call 0xf7cac
[1 line of game data left out]
f7ba6: call 0xf7c82
f7bac: call 0xf7c82
f7bb2: call 0xf7c82
f7bb8: call 0xf7c82
f7bbe: call 0xf7d74
[1 line of game data left out]
f7bca: call 0xf7c82
f7bd0: call 0xf7c82
f7bd6: call 0xf7c82
f7bdc: call 0xf7c82
f7be2: call 0xf7e3c
[1 line of game data left out]
f7bee: call 0xf7c82
f7bf4: call 0xf7c82
f7bfa: call 0xf7c82
f7c00: call 0xf7c82
f7c06: call 0xf7cac
[1 line of game data left out]
f7c12: call 0xf7c82
f7c18: call 0xf7c82
f7c1e: call 0xf7c82
f7c24: call 0xf7c82
f7c2a: call 0xf7f0a
[1 line of game data left out]
… 72 more lines
```

</details>

**05:50 Runs Bash**

```sh
cd /tmp/h && L=$(grep -n '^086 *' dis.txt | head -1); F2() { sed -n "$1,$2p" dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'; }; for a in 0867ea 08684; do L=$(grep -n "^$a" dis.txt | head -1 | cut -d: -f1); echo "== $a $L"; F2 $((L-12)) $((L+60)); done
```

<details><summary>Result</summary>

```text
== 0867ea 9544
[147 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:50 Opus thinks**

> The Judge has 8 hit points and turns invulnerable for 80 frames after each stomp, which a sword would bypass, though dying in the Furnace drops any weapon. I'm checking the chain rooms next, and I'll look at the golf balls in the caves during optimisation.

**05:50 Runs Bash**

```sh
sleep 20; tail -12 /tmp/h/f6.log; cp /tmp/h/first.txt /tmp/h/ckpt_$(awk '{s+=$1} END {print s}' /tmp/h/first.txt).txt; cd /tmp/h; /tmp/venv/bin/python - <<'E'
import sys; sys.path.insert(0,'/tmp/h')
from first import *; import first
first.bm.close(); begin('/tmp/h/first.txt'); wait(first.seq)
print('room %x.%x'%(r16(0x819c),r16(0x819e)),s16(0x8042)+s16(0xc626),s16(0x8044)+s16(0xc628))
D=field.Field([(10,12),(11,12)])
for y in range(10,31): print(y,' '.join('%4d'%min(9999,D.D[y*2+1,x].min()) for x in range(2,24)))
E
```

<details><summary>Result</summary>

```text
4.0 to the next door ok 630 frames, total 3960 37.0s
  now in 41
  start est 100004.0
  step 0 n 7 best -100002.6 x 106 y 60 vx 1 vy -4 st 1 room 4.1 36817718 fps
  step 40 n 80 best -100002.0 x 100 y 253 vx 2 vy 4 st 2 room 4.1 123747 fps
  step 80 n 80 best -99998.8 x 34 y 413 vx -2 vy 4 st 2 room 4.1 63167 fps
  beam died at step 103
4.1 switch FAILED
  start est 100004.0
  step 0 n 7 best -100002.6 x 106 y 60 vx 1 vy -4 st 1 room 4.1 44654371 fps
  step 40 n 240 best -99998.8 x 100 y 281 vx 2 vy 4 st 2 room 4.1 81076 fps
  step 80 n 240 best -100001.8 x 54 y 357 vx -1 vy 4 st 2 room 4.1 46304 fps
room 4.1 104 64
10 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999   18   18   26   34   42   49 9999 9999 9999 9999 9999
11 9999 9999 9999 9999 9999 9999 9999 9999    3    3    3   11   20   28   36   44   52 9999 9999 9999 9999 9999
12 9999 9999 9999 9999 9999 9999 9999 9999    0    0    8   16   24   27   34   42   50 9999 9999 9999 9999 9999
13 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999   16   21   28   36   44   52 9999 9999 9999 9999 9999
14 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999   16   24   32   38   42   50 9999 9999 9999 9999 9999
15 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999   24   24   31   36   44   54 9999 9999 9999 9999 9999
16 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999   32   28   32   40   48   51   59   67   79 9999 9999
17 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999   34   34   34   42   47   54   60   68   76 9999 9999
18 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999   38   38   38   43   45   53   61   70   78 9999 9999
19 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999   42   42   42   42   50   58   66   69   76 9999 9999
20 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999   63   70   78   86   94
21 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999   66   74   79   84   94
22 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999   74   74   78   86   94
23 9999  273  273 9999 9999 9999 9999 9999 9999 9999 9999  206  206  206 9999 9999 9999   81   78   81   89   95
24 9999  261  261 9999 9999 9999 9999 9999 9999 9999 9999  206  206  206 9999 9999 9999   84   84   84 9999 9999
25 9999  258  250  250 9999 9999 9999 9999 9999 9999 9999  198  198  198 9999 9999 9999   88   88   88 9999 9999
26 9999  263  255  242  234  231  223  215  207  206  198  198  198  198 9999 9999 9999   92   92   92 9999 9999
27 9999  259  251  243  237  231  224  216  210  204  198  194  194  194 9999 9999 9999   98   98   98 9999 9999
28 9999  261  253  245  236  228  225  217  209  201  198  190  190  190 9999 9999 9999  102  102  102 9999 9999
29 9999  259  252  248  240  232  225  222  214  206  198  190  188  190 9999 9999 9999  108  108  108 9999 9999
30 9999  261  253  246 9999 9999 9999 9999 9999 9999 9999  190  180  162  146  128  112  112  112  112  112  128
Shell cwd was reset to /w/project
```

</details>

**05:50 Runs Bash**

```sh
cd /tmp/h; /tmp/venv/bin/python - <<'E'
import sys; sys.path.insert(0,'/tmp/h')
from first import *; import first
first.bm.close(); begin('/tmp/h/first.txt'); wait(first.seq)
D=field.Field([(10,12),(11,12)])
np.set_printoptions(linewidth=200,suppress=True)
print('phases',D.n)
for h in range(40,52): print(h,h//2,'col3',D.D[h,3].round(),'| T',hex(D.T[h//2,2]),hex(D.T[h//2,3]),hex(D.T[h//2,4]),hex(D.T[h//2,5]), 'raw',[hex(v) for v in D.t[h//2,1:7]])
E
tail -3 f6.log
```

<details><summary>Result</summary>

```text
phases 9
40 20 col3 [100000. 100000. 100000. 100000. 100000. 100000. 100000. 100000. 100000.] | T 0x0 0x0 0x0 0x0 raw ['0x3a', '0x12', '0x0', '0x0', '0x0', '0x0']
41 20 col3 [100000. 100000. 100000. 100000. 100000. 100000. 100000. 100000. 100000.] | T 0x0 0x0 0x0 0x0 raw ['0x3a', '0x12', '0x0', '0x0', '0x0', '0x0']
42 21 col3 [100000. 100000. 100000. 100000. 100000. 100000. 100000. 100000. 100000.] | T 0x0 0x0 0x0 0x0 raw ['0x3a', '0x12', '0x0', '0x0', '0x0', '0x0']
43 21 col3 [100000. 100000. 100000. 100000. 100000. 100000. 100000. 100000. 100000.] | T 0x0 0x0 0x0 0x0 raw ['0x3a', '0x12', '0x0', '0x0', '0x0', '0x0']
44 22 col3 [100000. 100000. 100000. 100000. 100000. 100000. 100000. 100000. 100000.] | T 0x0 0x0 0x0 0x0 raw ['0x3a', '0x12', '0x0', '0x0', '0x0', '0x3a']
45 22 col3 [100000. 100000. 100000. 100000. 100000. 100000. 100000. 100000. 100000.] | T 0x0 0x0 0x0 0x0 raw ['0x3a', '0x12', '0x0', '0x0', '0x0', '0x3a']
46 23 col3 [100000. 100000. 100000. 100000. 100000. 100000. 100000. 100000. 100000.] | T 0x0 0x0 0x0 0x2 raw ['0x3a', '0x12', '0x0', '0x0', '0x3a', '0x3a']
47 23 col3 [100000. 100000.    274.    274.    274.    273. 100000. 100000. 100000.] | T 0x0 0x0 0x0 0x2 raw ['0x3a', '0x12', '0x0', '0x0', '0x3a', '0x3a']
48 24 col3 [100000. 100000.    297.    289.    281. 100000.    265. 100000. 100000.] | T 0x0 0x0 0x0 0x0 raw ['0x3a', '0x12', '0x0', '0x92', '0x73', '0x3a']
49 24 col3 [100000. 100000.    263.    263.    263.    262. 100000. 100000. 100000.] | T 0x0 0x0 0x0 0x0 raw ['0x3a', '0x12', '0x0', '0x92', '0x73', '0x3a']
50 25 col3 [100000. 100000.    261.    261.    261.    260. 100000. 100000. 100000.] | T 0x0 0x0 0x0 0x0 raw ['0x3a', '0x12', '0x0', '0x0', '0x0', '0x0']
51 25 col3 [100000. 100000.    260.    260.    259.    259. 100000. 100000. 100000.] | T 0x0 0x0 0x0 0x0 raw ['0x3a', '0x12', '0x0', '0x0', '0x0', '0x0']
  step 80 n 240 best -100001.8 x 54 y 357 vx -1 vy 4 st 2 room 4.1 46304 fps
  step 120 n 240 best -195.4 x 193 y 436 vx 2 vy -4 st 1 room 4.1 36893 fps
  step 160 n 240 best -169.6 x 224 y 462 vx 1 vy -4 st 1 room 4.1 32075 fps
Shell cwd was reset to /w/project
```

</details>

**05:50 Runs Bash**

```sh
cd /tmp/h && python3 -I - <<'E'
p='/w/project/harness/field.c'; s=open(p).read()
s=s.replace("static float airstep(int x, int h, int p) {\n  float best = 1e6f; int q = p + 1 < NP ? p + 1 : NP - 1; int v = dv[p - AIR];","static float airstep1(int x, int h, int p, int v) {\n  float best = 1e6f; int q = p + 1 < NP ? p + 1 : NP - 1;")
s=s.replace("/* out: float [H*2]","/* half tiles are coarse: a fast fall may also count as half a tile less, so gaps he can just make stay open */\nstatic float airstep(int x, int h, int p) { int v = dv[p - AIR]; float a = airstep1(x, h, p, v); if (v > 2) { float b = airstep1(x, h, p, v - 1) + 0.5f; if (b < a) a = b; } return a; }\n/* out: float [H*2]")
open(p,'w').write(s)
E
tail -4 f6.log; sleep 15; tail -3 f6.log
```

<details><summary>Result</summary>

```text
  step 80 n 240 best -100001.8 x 54 y 357 vx -1 vy 4 st 2 room 4.1 46304 fps
  step 120 n 240 best -195.4 x 193 y 436 vx 2 vy -4 st 1 room 4.1 36893 fps
  step 160 n 240 best -169.6 x 224 y 462 vx 1 vy -4 st 1 room 4.1 32075 fps
  step 200 n 240 best -169.6 x 224 y 462 vx 1 vy -4 st 1 room 4.1 30990 fps
  step 160 n 240 best -169.6 x 224 y 462 vx 1 vy -4 st 1 room 4.1 32075 fps
  step 200 n 240 best -169.6 x 224 y 462 vx 1 vy -4 st 1 room 4.1 30990 fps
  step 240 n 240 best -169.6 x 224 y 460 vx 1 vy -4 st 1 room 4.1 29355 fps
Shell cwd was reset to /w/project
```

</details>

**05:51 Opus**

The estimate ignored spikes hanging from the ceiling, so he kept trying a full jump between two chains that isn't possible. Fixing that and restarting this room.

**05:51 Runs Bash**

```sh
cd /tmp/h && pkill -f f6.py; sed -i 's/if (solid(ty(x, r)) || HZ\[r \* W + x\] == 2) return 0;/if (solid(ty(x, r)) || HZ[r * W + x]) return 0;/' /w/project/harness/field.c && ls ckpt_*; C=$(ls -t ckpt_* | head -1); sed -i "s/for w in (o.get('width',80),240,700)/for w in (o.get('width',150),500,1500)/" f6.py; nohup /tmp/venv/bin/python f6.py $C > f6.log 2>&1 & sleep 40; cat /tmp/h/f6.log; uptime
```

<details><summary>Result</summary>

```text
ckpt_3960.txt
start in 40 hearts 2
start in 41 hearts 1
  start est 356.1000061035156
  step 0 n 7 best -353.8 x 102 y 60 vx -1 vy -4 st 1 room 4.1 876 fps
  step 40 n 150 best -279.0 x 88 y 269 vx 1 vy 4 st 2 room 4.1 14850 fps
  step 80 n 150 best -287.1 x 81 y 312 vx -2 vy 0 st 2 room 4.1 15929 fps
  step 120 n 150 best -99998.8 x 40 y 551 vx 2 vy 4 st 2 room 4.1 15999 fps
  beam died at step 126
4.1 switch FAILED
  start est 356.1000061035156
  step 0 n 7 best -353.8 x 102 y 60 vx -1 vy -4 st 1 room 4.1 41199252 fps
  step 40 n 500 best -278.4 x 88 y 270 vx 2 vy 4 st 2 room 4.1 44651 fps
 22:52:05 up 5 days,  4:12,  0 users,  load average: 53.54, 57.66, 47.40
Shell cwd was reset to /w/project
```

</details>

**05:52 Runs Bash**

```sh
sleep 45; tail -5 /tmp/h/f6.log
```

<details><summary>Result</summary>

```text
  step 0 n 7 best -353.8 x 102 y 60 vx -1 vy -4 st 1 room 4.1 41199252 fps
  step 40 n 500 best -278.4 x 88 y 270 vx 2 vy 4 st 2 room 4.1 44651 fps
  step 80 n 500 best -266.4 x 54 y 345 vx -2 vy 3 st 2 room 4.1 35143 fps
  step 120 n 500 best -213.0 x 153 y 433 vx 2 vy 4 st 2 room 4.1 30104 fps
  step 160 n 500 best -170.2 x 225 y 475 vx 1 vy -4 st 1 room 4.1 25992 fps
```

</details>

**05:53 Runs Bash**

```sh
cd /tmp/h; cat > dbg2.py <<'E'
import sys; sys.path.insert(0,'/tmp/h'); sys.path.insert(0,'/w/project/harness')
import tas, field, pickle, numpy as np
R=pickle.load(open('/tmp/h/rooms.pkl','rb')); m=R[4,1]['ram']; w,h=40,39
t=m[0x91c1:0x91c1+w*h].reshape(h,w).astype(np.uint8); ty=m[0xc336:0xc436].astype(np.uint8)
D=field.Field([(10,12),(11,12)],t=t,ty=ty)
for hh in range(56,75): print(hh/2,' '.join('%4d'%min(9999,D.D[hh,x].min()) for x in range(12,24)),'| lad14 %d  air0@15 %s'%(D.D[hh,14,1],D.D[hh,15,2:].round().astype(int)))
E
/tmp/venv/bin/python dbg2.py; tail -2 f6.log
```

<details><summary>Result</summary>

```text
28.0  200  200  200  200 9999 9999 9999  101  101  101 9999 9999 | lad14 206  air0@15 [210 210 210 208 204 201 200]
28.5  200  196  196  196 9999 9999 9999  102  102  102 9999 9999 | lad14 202  air0@15 [210 210 210 208 200 200 196]
29.0  200  192  192  192 9999 9999 9999  104  104  104 9999 9999 | lad14 202  air0@15 [210 210 210 208 200 196 192]
29.5  200  192  192  192 9999 9999 9999  108  108  108 9999 9999 | lad14 198  air0@15 [206 206 206 204 200 192 192]
30.0 9999  192  192  192 9999 9999 9999  110  110  110 9999 9999 | lad14 194  air0@15 [202 202 202 200 196 192 193]
30.5 9999  192  190  192 9999 9999 9999  112  112  112 9999 9999 | lad14 190  air0@15 [198 198 198 196 192 193 192]
31.0 9999  192  186  192 9999 9999 9999  114  114  114 9999 9999 | lad14 186  air0@15 [194 194 194 192 192 192 192]
31.5 9999  192  182  166  152  134  119  118  118  118  119  134 | lad14 182  air0@15 [166 174 185 192 194 192 192]
32.0 9999  192  182  166  152  134  120  120  120  120  120  134 | lad14 182  air0@15 [166 174 185 194 192 192 193]
32.5 9999  192  184  166  152  134  122  122  122  122  122  134 | lad14 184  air0@15 [166 176 192 192 192 193 192]
33.0 9999  192  182  166  152  134  126  124  124  124  126  134 | lad14 182  air0@15 [166 174 192 192 192 192 192]
33.5 9999  192  182  166  152  134  128  128  128  128  128  134 | lad14 182  air0@15 [166 174 192 192 194 192 193]
34.0 9999  192  182  166  152  136  130  130  130  130  130  136 | lad14 182  air0@15 [   166    176    192    194    192    193 100000]
34.5 9999  192  184  166  152  138  132  132  132  132  132  138 | lad14 184  air0@15 [   166    180    192    192    192 100000 100000]
35.0 9999  192  182  166  152  140  136  134  134  134  136  140 | lad14 182  air0@15 [   166    182    192    192 100000 100000 100000]
35.5 9999  192  182  166  154  144  138  138  138  138  138  144 | lad14 182  air0@15 [   166    184    192 100000 100000 100000 100000]
36.0 9999  192  184  170  156  146  140  140  140  140  140  146 | lad14 100000  air0@15 [   170    194    192 100000 100000 100000 100000]
36.5 9999  192  188  172  158  148  142  142  142  142  142  148 | lad14 100000  air0@15 [   172    192 100000 100000 100000 100000 100000]
37.0 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 | lad14 100000  air0@15 [100000 100000 100000 100000 100000 100000 100000]
  step 120 n 500 best -213.0 x 153 y 433 vx 2 vy 4 st 2 room 4.1 30104 fps
  step 160 n 500 best -170.2 x 225 y 475 vx 1 vy -4 st 1 room 4.1 25992 fps
Shell cwd was reset to /w/project
```

</details>

**05:53 Runs Bash**

```sh
cd /tmp/h && pkill -f f6.py; python3 -I - <<'E'
p='/w/project/harness/field.c'; s=open(p).read()
s=s.replace("(yy == h + v) ? q : (q > 5 ? q : q)","(yy == h + v) ? q : AIR + SF")
s=s.replace("static float step;","static int SF; /* the phase a fall starts in: also where a bumped head puts him */\nstatic float step;",1)
s=s.replace("start_fall = f0;","start_fall = SF = f0;")
open(p,'w').write(s)
E
/tmp/venv/bin/python dbg2.py | tail -14; nohup /tmp/venv/bin/python f6.py ckpt_3960.txt > f6.log 2>&1 & sleep 32; tail -3 /tmp/h/f6.log
```

<details><summary>Result</summary>

```text
30.5 9999  198  198  198 9999 9999 9999  110  110  110 9999 9999 | lad14 209  air0@15 [215 215 215 216 207 202 198]
31.0 9999  198  198  198 9999 9999 9999  114  114  114 9999 9999 | lad14 209  air0@15 [216 216 216 214 208 198 199]
31.5 9999  199  199  199  173  154  116  116  116  116  116  154 | lad14 208  air0@15 [212 212 212 210 206 199 200]
32.0 9999  198  198  183  164  150  118  118  118  118  118  150 | lad14 204  air0@15 [208 208 183 206 202 200 198]
32.5 9999  194  194  194  168  152  122  120  120  120  122  152 | lad14 200  air0@15 [206 206 206 207 198 198 194]
33.0 9999  190  190  181  162  142  124  124  124  124  124  142 | lad14 200  air0@15 [207 181 207 206 199 194 190]
33.5 9999  190  190  172  158  132  126  126  126  126  126  132 | lad14 196  air0@15 [181 172 204 202 198 190 191]
34.0 9999  191  191  176  160  134  128  128  128  128  128  134 | lad14 192  air0@15 [   181    176    200    198    194    191 100000]
34.5 9999  190  188  178  162  136  132  130  130  130  132  136 | lad14 188  air0@15 [   181    178    196    194    190 100000 100000]
35.0 9999  190  184  170  150  140  134  134  134  134  134  140 | lad14 184  air0@15 [   170    180    192    190 100000 100000 100000]
35.5 9999  190  180  166  152  142  136  136  136  136  136  142 | lad14 180  air0@15 [   166    182    190 100000 100000 100000 100000]
36.0 9999  190  184  168  154  144  138  138  138  138  138  144 | lad14 100000  air0@15 [   168    198    190 100000 100000 100000 100000]
36.5 9999  194  186  170  158  146  142  140  140  140  142  146 | lad14 100000  air0@15 [   170    194 100000 100000 100000 100000 100000]
37.0 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 | lad14 100000  air0@15 [100000 100000 100000 100000 100000 100000 100000]
4.1 switch FAILED
  start est 353.1000061035156
  step 0 n 7 best -350.7 x 102 y 60 vx -1 vy -4 st 1 room 4.1 30066536 fps
Shell cwd was reset to /w/project
```

</details>

**05:54 Runs Bash**

```sh
sleep 42; tail -6 /tmp/h/f6.log; date
```

<details><summary>Result</summary>

```text
  step 40 n 500 best -283.4 x 88 y 269 vx 2 vy 4 st 2 room 4.1 28108 fps
  step 80 n 500 best -99998.8 x 67 y 508 vx -2 vy 4 st 2 room 4.1 22521 fps
  beam died at step 91
4.1 switch FAILED
  start est 353.1000061035156
  step 0 n 7 best -350.7 x 102 y 60 vx -1 vy -4 st 1 room 4.1 155986151 fps
Fri Dec 25 22:54:49 MST 2026
```

</details>

**05:54 Opus**

Everything rushes into the pit because falling looks like progress. I'm adding a diversity rule that caps how many states the beam keeps per 16-pixel cell, so slower routes survive.

**05:54 Runs Bash**

```sh
cd /tmp/h && pkill -f f6.py; python3 -I - <<'E'
p='/tmp/h/first.py'; s=open(p).read()
if 'def mkbucket' not in s:
    s=s.replace("def seg(","def mkbucket(cap):\n    b=lambda f:(f[:,0]>>4)*4096+(f[:,1]>>4)+(f[:,4]==4)*(1<<24)\n    b.cap=cap; return b\ndef seg(",1)
    s=s.replace("k=k,width=width,prune=prune,","k=k,width=width,prune=prune,bucket=mkbucket(max(6,width//10)),")
open(p,'w').write(s)
p='/tmp/h/f6.py'; s=open(p).read(); s=s.replace("(o.get('width',150),500,1500)","(o.get('width',200),600,1500)"); open(p,'w').write(s)
E
nohup /tmp/venv/bin/python f6.py ckpt_3960.txt > f6.log 2>&1 & sleep 45; tail -6 /tmp/h/f6.log
```

<details><summary>Result</summary>

```text
start in 41 hearts 1
  start est 353.1000061035156
  step 0 n 7 best -350.7 x 102 y 60 vx -1 vy -4 st 1 room 4.1 1363 fps
  step 40 n 200 best -284.7 x 89 y 265 vx 1 vy 4 st 2 room 4.1 10550 fps
  step 80 n 200 best -273.6 x 43 y 350 vx -2 vy 2 st 2 room 4.1 10471 fps
  step 120 n 200 best -271.4 x 53 y 345 vx -2 vy 3 st 2 room 4.1 10700 fps
Shell cwd was reset to /w/project
```

</details>

**05:55 Opus**

The machine is heavily shared right now, so frames are expensive. While the search runs I'll make the emulator itself cheaper, starting with where the sound CPU spends its time.

**05:55 Runs Bash**

```sh
cd /tmp/h && cp -r src src2 && cat > z80prof.py <<'E'
import re
p='/tmp/h/src2/core/z80/z80.c'; s=open(p).read()
i=s.index('void z80_run(unsigned int cycles)'); print(s[i:i+1600])
E
python3 -I z80prof.py; grep -n "define EXEC\b\|define EXEC(" -A6 src/core/z80/z80.c | head -20; grep -n "R++" src/core/z80/z80.c | head
```

<details><summary>Result</summary>

```text
void z80_run(unsigned int cycles)
{
  if (tas_noz80) { Z80.cycles = cycles; return; } /* tas harness: the 68000 never waits for the sound driver */
  while( Z80.cycles < cycles )
  {
    /* check for IRQs before each instruction */
    if (Z80.irq_state && IFF1 && !Z80.after_ei)
    {
      take_interrupt();
      if (Z80.cycles >= cycles) return;
    }

    Z80.after_ei = FALSE;
    R++;
    EXEC_INLINE(op,ROP());
  }
} 

/****************************************************************************
 * Get all registers in given buffer
 ****************************************************************************/
void z80_get_context (void *dst)
{
  if( dst )
    *(Z80_Regs*)dst = Z80;
}

/****************************************************************************
 * Set all registers to given values
 ****************************************************************************/
void z80_set_context (void *src)
{
  if( src )
    Z80 = *(Z80_Regs*)src;
}

/****************************************************************************
 * Set IRQ lines
 ****************************************************************************/
void z80_set_irq_line(unsigned int state)
… 37 more lines
```

</details>

**05:55 Runs Bash**

```sh
cd /tmp/h && tail -2 f6.log; python3 -I - <<'E'
p='/tmp/h/src2/core/z80/z80.c'; s=open(p).read()
s=s.replace("    Z80.after_ei = FALSE;\n    R++;\n    EXEC_INLINE(op,ROP());\n  }\n} ","    { extern unsigned zhist[]; zhist[PCD & 0xffff]++; }\n    Z80.after_ei = FALSE;\n    R++;\n    EXEC_INLINE(op,ROP());\n  }\n} \nunsigned zhist[65536];\nunsigned *tas_zhist(void) { return zhist; }\n",1)
open(p,'w').write(s)
E
mkdir -p /tmp/h/p2 && cp -r obj p2/ && ( cd src2 && source <(sed -n '/^D=/p;/^C=/p;/^I=/p;/^build()/p' /w/project/harness/build.sh) && OUT=/tmp/h/p2 && build core/z80/z80.c && gcc -shared -o /tmp/h/p2/libtas.so /tmp/h/p2/obj/*.o -lm )
cat > zp.py <<'E'
import os; os.environ['TASLIB']='/tmp/h/p2/libtas.so'
import sys; sys.path.insert(0,'/w/project/harness')
from tas import *
load(START); d=parse(open('/tmp/h/ckpt_3960.txt').read()); run(d[:2900])
L.tas_zhist.restype=ctypes.POINTER(ctypes.c_uint); h=L.tas_zhist()
for i in range(65536): h[i]=0
run(d[2900:3900]); a=np.array([h[i] for i in range(65536)]); print('per frame',a.sum()/1000)
o=np.argsort(-a)[:40]; print([(hex(int(i)),round(a[i]/1000,1)) for i in sorted(o)])
z=ctypes.cast(ctypes.c_void_p(ctypes.addressof(ctypes.c_uint8.in_dll(L,'zram'))),ctypes.POINTER(ctypes.c_uint8))
lo,hi=int(min(o)),int(max(o)); print(hex(lo),' '.join('%02x'%z[i] for i in range(lo&~15,min(hi+8,(lo&~15)+96))))
E
/tmp/venv/bin/python zp.py
```

<details><summary>Result</summary>

```text
  step 120 n 200 best -271.4 x 53 y 345 vx -2 vy 3 st 2 room 4.1 10700 fps
  step 160 n 200 best -277.5 x 67 y 319 vx -2 vy 4 st 2 room 4.1 10726 fps
per frame 7543.802
[('0x8', np.float64(14.9)), ('0xb', np.float64(14.9)), ('0xd', np.float64(14.9)), ('0xf', np.float64(14.9)), ('0x10', np.float64(7.1)), ('0x13', np.float64(7.1)), ('0x15', np.float64(7.1)), ('0xfb2', np.float64(631.1)), ('0xfb5', np.float64(631.1)), ('0xfb6', np.float64(631.1)), ('0xfb9', np.float64(631.1)), ('0xfba', np.float64(631.1)), ('0xfbb', np.float64(631.1)), ('0xfbc', np.float64(631.1)), …
[1 line of game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:56 Opus**

Ninety-two percent of the sound CPU's work is a single polling loop at `0fb2`. I need its exact contents and timing to fast-forward it without changing anything.

**05:56 Runs Bash**

```sh
cd /tmp/h && cat >> zp.py <<'E'
print('loop',' '.join('%02x'%z[i] for i in range(0xfa0,0xfd0)))
E
/tmp/venv/bin/python zp.py | tail -1; tail -1 f6.log; sed -n '/^static unsigned int YM2612_Read/,/^}/p' src/core/sound/sound.c; grep -n "YM2612Read" -A12 src/core/sound/ym2612.c | head -20; grep -n "z80_readmem\|z80_memory_r\|0x4000\|case 2" src/core/memz80.c | head -20
```

<details><summary>Result</summary>

```text
[1 line of game data left out]
  step 200 n 200 best -260.5 x 49 y 381 vx -2 vy 4 st 2 room 4.1 10728 fps
static unsigned int YM2612_Read(unsigned int cycles, unsigned int a)
{
  /* FM status can only be read from (A0,A1)=(0,0) on discrete YM2612 */
  if ((a == 0) || (config.ym2612 > YM2612_DISCRETE))
  {
    /* synchronize FM chip with CPU */
    fm_update(cycles);

    /* read FM status */
    if (cycles >= fm_cycles_busy)
    {
      /* BUSY flag cleared */
      return YM2612Read();
    }
    else
    {
      /* BUSY flag set */
      return YM2612Read() | 0x80;
    }
  }

  /* invalid FM status address */
  return 0x00;
}
2000:unsigned int YM2612Read(void)
2001-{
2002-  return ym2612.OPN.ST.status;
2003-}
2004-
2005-/* Generate samples for ym2612 */
2006-extern int tas_fast;
2007-void YM2612Update(int *buffer, int length)
2008-{
2009-  int i;
2010-  int lt,rt;
2011-
2012-  if (tas_fast)
115:unsigned char z80_memory_r(unsigned int address)
… 3 more lines
```

</details>

**05:56 Opus**

It only polls two bytes of sound RAM and a register pair, so all of its state is periodic: 11 instructions, 82 cycles. I can skip whole periods exactly, with every register accounted for.

**05:56 Runs Bash**

```sh
cd /tmp/h && python3 -I - <<'E'
p='/tmp/h/src/core/z80/z80.c'; s=open(p).read()
old="  if (tas_noz80) { Z80.cycles = cycles; return; } /* tas harness: the 68000 never waits for the sound driver */\n"
assert old in s
new=old+"""  /* tas harness: with nothing to do the sound driver polls two bytes and BC' at $0FB2-$0FC5, 11 instructions, 82 cycles
     a turn. A turn ends in the state it began in (A=0, F=Z|P), so whole turns are counted instead of executed. */
  if (tas_fast && Z80.cycles < cycles && !(Z80.irq_state && IFF1) && !Z80.after_ei && PCD >= 0xfb2 && PCD <= 0xfc4 && AF == 0x0044 && !zram[0xf6e] && !zram[0xf58])
  {
[1 line of game data left out]
    unsigned swapped = PCD >= 0xfba && PCD <= 0xfbf;
    if (!(swapped ? BC : Z80.bc2.w.l) && !memcmp(zram + 0xfb2, loop, 20))
    {
      unsigned k = (cycles - 1 - Z80.cycles) / (82 * 15);
      Z80.cycles += k * (82 * 15);
      R += 11 * k;
    }
  }
"""
s=s.replace(old,new,1).replace("int tas_noz80 = 0;","int tas_noz80 = 0;\nextern int tas_fast;\nextern unsigned char zram[0x2000];",1)
open(p,'w').write(s)
E
grep -n "^#define AF\b\|^#define BC\b\|bc2\|^#define R \|^#define R\b" src/core/z80/z80.c src/core/z80/z80.h | head; mkdir -p /tmp/h/p3 && cp -r obj p3/ 2>/dev/null; ( cd src && source <(sed -n '/^D=/p;/^C=/p;/^I=/p;/^build()/p' /w/project/harness/build.sh) && OUT=/tmp/h/p3 && build core/z80/z80.c && gcc -shared -o /tmp/h/p3/libtas.so /tmp/h/p3/obj/*.o -lm ) && cat > cmp4.py <<'E'
import sys,os,time
sys.path.insert(0,'/w/project/harness')
from tas import *
d=parse(open('/tmp/h/ckpt_3960.txt').read()); H=[]
z=lambda: ctypes.string_at(ctypes.addressof(ctypes.c_uint8.in_dll(L,'zram')),8192)
for f in (0,1):
    load(START); mode(f); h=[]; t=time.time()
    for b in d: frame(b); h.append((L.tas_hash(),hash(z())))
    print('fast' if f else 'full',round(len(d)/(time.time()-t)),'fps with hashing'); H.append(h)
bad=[i for i in range(len(d)) if H[0][i][0]!=H[1][i][0]]; bz=[i for i in range(len(d)) if H[0][i][1]!=H[1][i][1]]
print('frames',len(d),'work RAM differs at',bad[:3],'sound RAM differs at',bz[:3])
mode(1); load(START); t=time.time(); run(d); print('fast',round(len(d)/(time.time()-t)),'fps')
E
for l in /tmp/h/libtas.so /tmp/h/p3/libtas.so; do TASLIB=$l /tmp/venv/bin/python cmp4.py & done; wait; tail -1 f6.log
```

<details><summary>Result</summary>

```text
src/core/z80/z80.c:164:#define AF Z80.af.w.l
src/core/z80/z80.c:169:#define BC Z80.bc.w.l
src/core/z80/z80.c:198:#define R Z80.r
src/core/z80/z80.c:1052:  tmp = Z80.bc; Z80.bc = Z80.bc2; Z80.bc2 = tmp;    \
src/core/z80/z80.c:3432:    if (!(swapped ? BC : Z80.bc2.w.l) && !memcmp(zram + 0xfb2, loop, 20))
src/core/z80/z80.h:40:  PAIR  af2,bc2,de2,hl2;
full 1530 fps with hashing
fast 3057 fps with hashing
frames 3960 work RAM differs at [] sound RAM differs at []
fast 4493 fps
full 1117 fps with hashing
fast 3193 fps with hashing
frames 3960 work RAM differs at [] sound RAM differs at []
fast 8416 fps
  step 0 n 3 best -371.9 x 170 y 161 vx -2 vy 0 st 2 room 4.1 45308824 fps
Shell cwd was reset to /w/project
```

</details>

**05:57 Opus thinks**

> The rewrite is nearly twice as fast and still bit-exact across all 3,960 frames, sound RAM included. Next I'm building a profile-guided version for another speed gain.

**05:57 Runs Bash**

```sh
cat > /w/project/harness/build_pgo.sh <<'E'
#!/bin/bash
# profile-guided build of libtas.so: build_pgo.sh <core source> <out dir> <a movie to train on>
set -e
SRC=$1; OUT=$2; MOVIE=$3; HERE=$(cd "$(dirname "$0")" && pwd)
source <(sed -n '/^D=/p;/^C=/p;/^I=/p' "$HERE/build.sh")
mkdir -p "$OUT/gen" "$OUT/use" "$OUT/prof"; cd "$SRC"
FILES="$(grep -o '\-c [^ ]*\.c' /tmp/gpgx/build.log | cut -c4-) $HERE/tas.c"
comp() { o=$1; shift; for f in $FILES; do gcc -c -O3 -march=native -fno-strict-aliasing -w $D -DZSTD_DISABLE_ASM $I '-DINLINE=static inline' "$@" "$f" -o "$OUT/$o/$(echo "$f" | tr / _).o" & while [ $(jobs -r | wc -l) -ge 6 ]; do sleep 0.02; done; done; wait; }
comp gen -fPIC -fprofile-generate -fprofile-update=single -fprofile-dir="$OUT/prof"
gcc -shared -fprofile-generate -o "$OUT/libgen.so" "$OUT"/gen/*.o -lm
TASLIB=$OUT/libgen.so /tmp/venv/bin/python - "$MOVIE" "$HERE" <<'P'
import sys; sys.path.insert(0, sys.argv[2])
from tas import *
d = parse(open(sys.argv[1]).read()); load(START); mode(1); run(d)
P
# objects are looked up by name, so the second pass writes the same names
cp "$OUT"/gen/*.o "$OUT/use/" ; rm -f "$OUT"/use/*.o
FILES_SAVE="$FILES"; mkdir -p "$OUT/gen2"; mv "$OUT/gen" "$OUT/gen_done"; mkdir "$OUT/gen"
comp gen -fPIC -fprofile-use -fprofile-dir="$OUT/prof" -fprofile-partial-training -Wno-missing-profile
gcc -shared -o "$OUT/libtas.so" "$OUT"/gen/*.o -lm; ls -la "$OUT/libtas.so"
E
chmod +x /w/project/harness/build_pgo.sh; cd /tmp/h; rm -rf p4; (timeout 300 /w/project/harness/build_pgo.sh /tmp/h/src /tmp/h/p4 /tmp/h/ckpt_3960.txt > pgo.log 2>&1 &) ; sleep 50; tail -3 pgo.log; ls p4/prof | head -3; tail -2 f6.log
```

<details><summary>Result</summary>

```text
  step 80 n 200 best -230.5 x 422 y 413 vx 2 vy -1 st 2 room 4.1 53758 fps
  step 120 n 200 best -166.4 x 559 y 386 vx 2 vy -3 st 2 room 4.1 32914 fps
Shell cwd was reset to /w/project
```

</details>

**05:58 Runs Bash**

```sh
sleep 25; cd /tmp/h; cat pgo.log | tail -3; ls -la p4/*.so 2>/dev/null; tail -3 f6.log; date
```

<details><summary>Result</summary>

```text
-rwxr-xr-x 1 user user 10653336 Dec 25 22:58 p4/libgen.so
  step 120 n 200 best -166.4 x 559 y 386 vx 2 vy -3 st 2 room 4.1 32914 fps
  step 160 n 178 best -85.0 x 490 y 160 vx -2 vy -3 st 2 room 4.1 27833 fps
  step 200 n 200 best -78.0 x 507 y 128 vx 0 vy 0 st 4 room 4.1 23566 fps
Fri Dec 25 22:58:30 MST 2026
Shell cwd was reset to /w/project
```

</details>

**05:58 Runs Bash**

```sh
sleep 40; cd /tmp/h; tail -2 pgo.log; ls -la p4/*.so 2>/dev/null | cut -c20-; tail -4 f6.log; /tmp/venv/bin/python script.py f82de f8202 fbf4e | head -60
```

<details><summary>Result</summary>

```text
-rwxr-xr-x 1 user user 7027256 Dec 25 22:58 /tmp/h/p4/libtas.so
 user 10653336 Dec 25 22:58 p4/libgen.so
 user  7027256 Dec 25 22:58 p4/libtas.so
  step 240 n 200 best -76.2 x 504 y 128 vx -1 vy 0 st 2 room 4.1 20825 fps
  step 280 n 200 best -78.0 x 505 y 128 vx 0 vy 0 st 4 room 4.1 19964 fps
  step 320 n 189 best -77.5 x 505 y 128 vx 0 vy 0 st 2 room 4.1 19543 fps
  step 360 n 200 best -77.8 x 504 y 128 vx 1 vy 0 st 2 room 4.1 19134 fps
== object f82de script f82de
f82de: anim 0xf8308
[3 lines of game data left out]
f82f2: asm 0xfd9de
f82f8: if_not 0xf82ec
f82fc: poke 5 0xffc6f6
[1 line of game data left out]
== object f8202 script f8202
f8202: anim 0xf82aa
f8208: asm 0xfd9fa
f820e: spawn 0xf8242
f8214: spawn 0xf8252
f821a: spawn 0xf8268
f8220: spawn 0xf827e
f8226: spawn 0xf8294
[4 lines of game data left out]
f8240: die 
== object fbf4e script fbf4e
fbf4e: asm 0xfd98a
fbf54: area== 7
fbf58: if_flag 0xfbfa6
fbf5c: area== 9
fbf60: if_flag 0xfbfa6
fbf64: area== 11
fbf68: if_flag 0xfbfa6
fbf6c: area== 13
fbf70: if_flag 0xfbfa6
fbf74: area== 14
fbf78: if_flag 0xfbfa6
fbf7c: asm 0xfdb3a
fbf82: call 0xfbfbc
fbf88: asm 0xfdb3c
fbf8e: asm 0xfdb24
… 11 more lines
```

</details>

**05:59 Opus thinks**

> Once the Judge dies, a separate object checks only every 32 frames before triggering the ending, so the last hit's timing matters. I'm checking the estimate for room 4.1, where he's stuck on a chain near the exit.

**05:59 Runs Bash**

```sh
cd /tmp/h; mv p4/libtas.so libtas.new && mv libtas.new libtas.so; sed -i 's/^D=.*$/D=field.Field([(23,5)],t=t,ty=ty,clear=[(27,r) for r in range(2,6)])/; s/range(56,75)/range(2,26)/; s/range(12,24)/range(22,38)/; s/| lad14.*$/")/' dbg2.py; sed -i "s/for x in range(22,38)),.*/for x in range(22,38)),'| lad32',D.D[hh,32,1],'air31',D.D[hh,31,2:].round())/" dbg2.py; /tmp/venv/bin/python dbg2.py; tail -…
```

<details><summary>Result</summary>

```text
1.0 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 | lad32 100000.0 air31 [100000. 100000. 100000. 100000. 100000. 100000. 100000.]
1.5 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 | lad32 100000.0 air31 [100000. 100000. 100000. 100000. 100000. 100000. 100000.]
2.0 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 | lad32 100000.0 air31 [100000. 100000. 100000. 100000. 100000. 100000. 100000.]
2.5 9999 9999 9999 9999 9999 9999   36   36   45   53   63   63   72   80   89   98 | lad32 100000.0 air31 [53. 53. 53. 60. 70. 65. 64.]
3.0 9999 9999 9999 9999 9999 9999   33   36   47   53   62   63   74   80   89   97 | lad32 100000.0 air31 [53. 53. 57. 74. 68. 64. 62.]
3.5    6    6    6   10   18   26   33   37   45   53   60   64   72   80   90   98 | lad32 100000.0 air31 [53. 53. 55. 72. 66. 62. 60.]
4.0    4    4    4   10   18   26   31   37   45   53   58   64   72   80   88   98 | lad32 100000.0 air31 [53. 58. 53. 70. 64. 60. 59.]
4.5    3    3    3   11   20   27   30   39   51   56   57   66   74   82   88   97 | lad32 100000.0 air31 [58. 56. 59. 66. 62. 58. 57.]
5.0    1    0    1    9   20   25   28   39   47   54   55   66   74   81   88   97 | lad32 100000.0 air31 [56. 54. 63. 62. 58. 56. 56.]
5.5    8    0    8   16   24   25   34   42   50   53   61   67   76   80   88   98 | lad32 100000.0 air31 [54. 53. 62. 54. 54. 54. 54.]
6.0 9999 9999 9999   16   21 9999   34   43   48 9999   62   65   75   80   91   96 | lad32 100000.0 air31 [100000. 100000. 100000. 100000. 100000. 100000. 100000.]
6.5 9999 9999 9999   16   20 9999   36   44   47 9999   64   71   74   82   90   98 | lad32 100000.0 air31 [100000. 100000. 100000. 100000. 100000. 100000. 100000.]
7.0 9999 9999 9999   16 9999 9999   35   43   47 9999 9999   70   74   85   89   98 | lad32 100000.0 air31 [100000. 100000. 100000. 100000. 100000. 100000. 100000.]
7.5 9999 9999 9999   16 9999 9999   34   42   50 9999 9999   69   78   84   88   96 | lad32 100000.0 air31 [100000. 100000. 100000. 100000. 100000. 100000. 100000.]
8.0 9999 9999 9999   25 9999 9999   48   48   53 9999 9999   75   80   83   92   98 | lad32 100000.0 air31 [100000. 100000. 100000. 100000. 100000. 100000. 100000.]
8.5 9999 9999 9999   24 9999 9999   44   44   52 9999 9999   79   79   82   90   98 | lad32 100000.0 air31 [100000. 100000. 100000. 100000. 100000. 100000. 100000.]
9.0 9999 9999 9999   24 9999 9999 9999   48   51 9999 9999   78   78   86   93   98 | lad32 100000.0 air31 [100000. 100000. 100000. 100000. 100000. 100000. 100000.]
9.5 9999 9999 9999   32 9999 9999 9999   51   51   59   78   78   78   86   92   98 | lad32 78.0 air31 [59. 88. 88. 92. 96. 98. 98.]
10.0 9999 9999 9999   45 9999 9999 9999 9999  100   88   82   88   88   88   96  100 | lad32 82.0 air31 [ 88.  88.  88.  96.  98.  98. 102.]
10.5 9999 9999 9999   45 9999 9999 9999 9999  104   88   86   88   88   88   96  100 | lad32 86.0 air31 [ 88.  88.  92.  98.  98. 102. 106.]
11.0 9999 9999 9999  304 9999 9999 9999 9999 9999   88   88   88   96  102  100  102 | lad32 88.0 air31 [ 88.  88.  96.  98. 102. 106. 106.]
11.5 9999 9999 9999  300 9999 9999 9999 9999 9999   88   88   88   96  102  102  102 | lad32 88.0 air31 [ 88.  92.  98. 102. 106. 106. 108.]
12.0 9999 9999 9999  299 9999 9999 9999 9999 9999   92   92   92  100  106  106  106 | lad32 92.0 air31 [ 92.  96.  98. 106. 106. 108. 112.]
12.5 9999 9999 9999  299 9999 9999 9999 9999 9999   9
…
```

</details>

**05:59 Opus**

The estimate let him rise around a ledge he actually bumps his head on. I'm tightening how it handles rising moves.

**05:59 Runs Bash**

```sh
cd /tmp/h && pkill -f f6.py; python3 -I - <<'E'
p='/w/project/harness/field.c'; s=open(p).read()
a=s.index("    if (v <= 0) {"); b=s.index("    } else { int y = h, cx = x;")
s=s[:a]+"""    if (v <= 0) { /* rising: all the way in this column and then over, or half here and half there; a bumped head starts the fall */
      for (int e = 0; e < (dx ? 2 : 1); e++) {
        int y = h, cx = x, want = h + v, turn = e ? h + v / 2 : want, ok = 1;
        while (y > want) {
          if (e && cx == x && y <= turn) { if (!clr(nx, y)) { ok = 0; break; } cx = nx; }
          if (y - 1 >= 0 && clr(cx, y - 1)) y--; else break;
        }
        if (!ok) continue;
        if (cx != nx) { if (!clr(nx, y)) continue; }
        float c = D[N(nx, y, y == want ? q : AIR + SF)] + step; if (c < best) best = c;
      }
"""+s[b:]
open(p,'w').write(s)
E
/tmp/venv/bin/python dbg2.py | sed -n '14,24p' | cut -c1-110; tail -30 f6.log | grep -n "switch ok\|total" ; awk '{s+=$1} END {print s}' first.txt
```

<details><summary>Result</summary>

```text
7.5 9999 9999 9999   17 9999 9999   40   42   50 9999 9999   69   78   85   92   96 | lad32 100000.0 air31 [10
8.0 9999 9999 9999   25 9999 9999   48   48   53 9999 9999   75   81   83   94   99 | lad32 100000.0 air31 [10
8.5 9999 9999 9999   25 9999 9999   44   44   52 9999 9999   79   79   87   90   99 | lad32 100000.0 air31 [10
9.0 9999 9999 9999   24 9999 9999 9999   48   52 9999 9999   79   79   86   93   99 | lad32 100000.0 air31 [10
9.5 9999 9999 9999   32 9999 9999 9999   51   51   98   96   78   78   86   97  100 | lad32 96.0 air31 [103. 1
10.0 9999 9999 9999   46 9999 9999 9999 9999  106   98   92   89   89   89   96  100 | lad32 92.0 air31 [ 99. 
10.5 9999 9999 9999   45 9999 9999 9999 9999  106  102   88   88   88   88   96  100 | lad32 88.0 air31 [103. 
11.0 9999 9999 9999  310 9999 9999 9999 9999 9999   98   92   98  110  103  100  103 | lad32 92.0 air31 [106. 
11.5 9999 9999 9999  306 9999 9999 9999 9999 9999  102   96  102  107  106  104  106 | lad32 96.0 air31 [106. 
12.0 9999 9999 9999  306 9999 9999 9999 9999 9999   98   98   98  107  106  106  106 | lad32 100.0 air31 [102.
12.5 9999 9999 9999  306 9999 9999 9999 9999 9999   98   98   98  106  106  106  106 | lad32 98.0 air31 [ 98. 
14:4.1 switch ok 734 frames, total 4832 115.4s
4832
Shell cwd was reset to /w/project
```

</details>

**06:00 Runs Bash**

```sh
cd /tmp/h && cp first.txt ckpt_4832.txt && nohup /tmp/venv/bin/python f6.py ckpt_4832.txt > f6.log 2>&1 & sleep 45; tail -8 /tmp/h/f6.log; uptime
```

<details><summary>Result</summary>

```text
start in 41 hearts 1
  start est 386.0562519073486
  step 0 n 3 best -384.4 x 170 y 161 vx -2 vy 0 st 2 room 4.1 892 fps
  step 40 n 200 best -311.3 x 320 y 337 vx 2 vy 4 st 2 room 4.1 23328 fps
  step 80 n 200 best -238.5 x 419 y 417 vx 2 vy -2 st 2 room 4.1 24508 fps
  step 120 n 200 best -175.0 x 548 y 401 vx 1 vy -4 st 1 room 4.1 22300 fps
  step 160 n 200 best -91.2 x 519 y 169 vx 2 vy -4 st 1 room 4.1 19761 fps
  step 200 n 200 best -82.8 x 509 y 144 vx 2 vy -4 st 1 room 4.1 18363 fps
 23:00:51 up 5 days,  4:20,  0 users,  load average: 53.40, 68.59, 59.84
```

</details>

**06:00 Runs Bash**

```sh
sleep 30; tail -3 /tmp/h/f6.log; cd /tmp/h; /tmp/venv/bin/python - <<'E'
import pickle
R=pickle.load(open('/tmp/h/rooms.pkl','rb')); m=R[4,1]['ram']
import numpy as np
t=m[0x91c1:0x91c1+40*39].reshape(39,40)
for y in range(0,16): print(y,' '.join('..' if v==0 else '%02x'%v for v in t[y,26:40]))
E
```

<details><summary>Result</summary>

```text
  step 280 n 200 best -86.6 x 509 y 140 vx -1 vy -4 st 1 room 4.1 17573 fps
  step 320 n 200 best -86.6 x 509 y 140 vx -1 vy -4 st 1 room 4.1 17566 fps
  step 360 n 200 best -86.6 x 512 y 140 vx 1 vy -4 st 1 room 4.1 17494 fps
0 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
1 3a 3a .. .. .. .. .. .. .. .. 16 .. 3a 3a
2 .. 5e .. .. .. .. .. .. .. .. 16 .. 3a 3a
3 .. 5e .. .. .. .. .. .. .. .. 16 .. 3a 3a
4 .. 5e .. .. .. .. .. .. .. .. 16 .. 3a 3a
5 .. 5e .. .. .. 92 .. .. .. .. 16 .. 3a 3a
6 3c 3a .. .. .. 3a 92 .. .. .. 16 .. 3a 3a
7 3a 3a .. .. .. 3a 3a 92 .. .. 16 .. 3a 3a
8 3a 3a .. .. .. .. 16 .. .. .. 16 .. 3a 3a
9 3a 3a 12 .. .. .. 16 .. .. .. 16 .. 3a 3a
10 3a 3a 3a 12 .. .. 16 .. .. .. 16 .. 3a 3a
11 3a 3a 3a 3a 12 .. 16 .. .. .. 16 .. 3a 3a
12 3a 3a 3a 3a 3a .. 16 .. .. .. .. .. 3a 3a
13 3a 3a 3a 3a 3a .. 16 .. .. .. .. .. 3a 3a
14 3a 3a 3a 3a 3a .. 16 .. .. .. .. .. 3a 3a
15 3a 3a 3a 3a 3a .. 16 .. 12 12 12 12 3a 3a
Shell cwd was reset to /w/project
```

</details>

**06:01 Runs Bash**

```sh
cd /tmp/h; /tmp/venv/bin/python script.py 92 | head -20; cat > look.py <<'E'
import sys; sys.path.insert(0,'/w/project/harness'); sys.path.insert(0,'/tmp/h')
from tas import *
# show a spot of a room (exploration only): look.py area room x y door
a,r,x,y,d=[int(v,16) if i<2 else int(v) for i,v in enumerate(sys.argv[1:6])]
load(START); run([mask('S') if i%4<2 else 0 for i in range(440)]); run([0]*60)
w16(0x819c,a); w16(0x819e,r); w16(0xc5ac,d); w16(0xc650,99); w16(0xc61a,2); w16(0x1c,1)
for i in range(400):
    frame(0)
    if i>20 and not(r16(0x1c) or r16(0xc61a) or r16(0xc5d2)): break
tx,ty=x*16-16,y*16-16
w16(0xc626,112); w16(0x8042,max(0,tx-112)); w16(0xc628,96); w16(0x8044,max(0,ty-96)); w16(0x801e,max(0,tx-112)>>4); w16(0x8020,max(0,ty-96)>>4)
for i in range(3): frame(0)
w16(0xc626,112); w16(0x8042,max(0,tx-112)); w16(0xc628,96); w16(0x8044,max(0,ty-96)); w16(0xc612,2); w16(0xc69e,0)
mode(0); 
for i in range(int(sys.argv[6]) if len(sys.argv)>6 else 2): frame(0)
png('/tmp/h/a.png',shot(),2)
o=[(hex(r16(0xc9fc+i*60)),r16(0xc9fc+i*60+2),r16(0xc9fc+i*60+4)) for i in range(64) if r16(0xc9fc+i*60)]; print(o)
E
/tmp/venv/bin/python look.py 4 1 31 5 6 4; tail -1 f6.log
```

**06:01 Runs Read**

```text
{
 "file_path": "/tmp/h/a.png"
}
```

<details><summary>Result</summary>

```text
== object 92 script f5f8c
f5f8c: anim 0xf602a
[9 lines of game data left out]
[]
  step 440 n 200 best -82.5 x 514 y 128 vx 1 vy -4 st 1 room 4.1 17254 fps
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**06:02 Opus**

The three `92` objects are platforms that drop when stepped on. The direct jump onto them has a one-frame window. The far chain is easier for a first finish, so I'm steering this leg that way.

**06:02 Runs Bash**

```sh
cd /tmp/h && pkill -f f6.py; python3 -I - <<'E'
p='/tmp/h/f6.py'; s=open(p).read()
s=s.replace("('4.1','door',0x42,[(23,5)],{})","('4.1','door',0x42,[(23,5)],dict(block=[(33,8),(33,7),(34,8)],width=300))")
s=s.replace("o.get('warps',()),width=w) if kind=='switch' else f(nm,tgt,tiles,o.get('warps',()),width=w)","o.get('warps',()),width=w,block=o.get('block',())) if kind=='switch' else f(nm,tgt,tiles,o.get('warps',()),width=w,block=o.get('block',()))")
open(p,'w').write(s)
p='/tmp/h/first.py'; s=open(p).read(); s=s.replace("mkbucket(max(6,width//10))","mkbucket(max(6,width//20))"); open(p,'w').write(s)
E
nohup /tmp/venv/bin/python f6.py ckpt_4832.txt > f6.log 2>&1 & sleep 48; tail -6 /tmp/h/f6.log
```

<details><summary>Result</summary>

```text
  step 0 n 3 best -408.4 x 170 y 161 vx -2 vy 0 st 2 room 4.1 1076 fps
  step 40 n 300 best -335.3 x 320 y 337 vx 2 vy 4 st 2 room 4.1 15078 fps
  step 80 n 300 best -252.4 x 438 y 421 vx 2 vy 3 st 2 room 4.1 16674 fps
  step 120 n 300 best -193.2 x 555 y 397 vx 2 vy -4 st 1 room 4.1 20388 fps
  step 160 n 300 best -107.1 x 538 y 157 vx 2 vy -3 st 2 room 4.1 22388 fps
  step 200 n 300 best -58.7 x 502 y 44 vx -2 vy -4 st 1 room 4.1 23744 fps
Shell cwd was reset to /w/project
```

</details>

**06:02 Runs Bash**

```sh
sleep 40; tail -9 /tmp/h/f6.log; date
```

<details><summary>Result</summary>

```text
  step 40 n 200 best -293.3 x 588 y 88 vx 2 vy -3 st 2 room 4.2 396166 fps
  step 80 n 200 best -225.1 x 721 y 78 vx 2 vy -1 st 2 room 4.2 180275 fps
  step 120 n 200 best -146.6 x 871 y 72 vx 2 vy -4 st 1 room 4.2 122234 fps
  step 160 n 177 best -89.3 x 997 y 118 vx 2 vy 4 st 2 room 4.2 95999 fps
  step 200 n 200 best -49.4 x 1070 y 140 vx 2 vy -4 st 1 room 4.2 82249 fps
4.2 to the next door ok 464 frames, total 5959 29.2s
  now in 43
  start est 71.4000015258789
  step 0 n 7 best -69.3 x 58 y 60 vx 1 vy -4 st 1 room 4.3 177082803 fps
Fri Dec 25 23:03:33 MST 2026
```

</details>

**06:03 Opus**

Two more rooms done: 99 seconds of real run so far, now in The Steps Down. The caves come next and have speed shoes on the way, which would cut a third off seven long rooms. Checking where they are.

**06:03 Runs Bash**

```sh
cd /tmp/h; /tmp/venv/bin/python maps.py c.0:0,60 c.0:60,130 c.0:130,200 | cut -c1-230; tail -3 f6.log
```

<details><summary>Result</summary>

```text
== c.0 200x14 exits ['44', 'c2', '00', '00', '00', '00', '00', 'c1'] spawn 0,0 c 72,112 dims [200, 14, 0, 184, 0, 0, 12, 0, 0, 12, 0, 0]
[2 lines of game data left out]
  1:  3a 3a 3a 3a 3a .. .. .. .. 3a .. .. .. .. .. .. .. .. .. .. 3a .. 3a 3a 3a 3a .. .. 3a 3a .. .. 3a .. .. .. .. .. .. .. 3a .. 3a 3a 3a 3a .. .. 3a .. .. 3a .. .. .. 3a .. .. .. 3a
  2:  3a 3a 3a .. 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a .. 3a .. .. .. .. .. .. 08 .. .. .. .. .. .. .. .. .. .. 3a .. 3a .. .. .. .. .. .. .. .. 08 .. .. .. .. .. ..
  3:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 73 .. .. .. 08 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  4:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. c3 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. c3 .. .. .. .. .. ..
  5:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 70 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  6:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 70 .. 70 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 34 35 30 38 .. .. .. .. .. .. .. .. 34 35 30 38 39
  7:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 70 .. .. .. c3 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 34 35 30 37 .. .. .. .. .. .. .. .. .. .. ..
  8:  3a 3a 3a .. .. 18 .. .. .. .. .. .. b2 .. .. b3 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 04 .. .. .. .. .. 3d 3a .. .. .. .. .. .. .. .. .. .. 38 39 .. .. .. .. .. .. .. .. ..
  9:  3a 3a 3a 3a 3a 3a 3a 3a 41 42 06 .. .. .. .. .. .. 0a 3b 3c 3a 3a 3a .. .. .. .. .. .. 3b 3c 3a 41 42 9e 3b 3c 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. 37 .. 04 .. .. .. .. .. ..
 10:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3e .. .. .. .. .. .. 3d 3a 3a 3a 3a 3a .. .. 04 .. 9e 3d 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 06 .. .. .. .. 0a 06 .. .. .. 0a .. .. 38 39 .. .. .. 34 35 30
 11:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 41 42 9f .. 3b 3c 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 41 42 .. 9f 3b 3c 41 42 9f 3b 3c 3a 3e .. 9e 30 30 30 .. 9e ..
[5 lines of game data left out]
  1:  .. 3a 3a 3a .. .. 3a .. .. .. .. .. .. .. 3a .. 3a 3a 3a 3a .. .. .. .. .. .. .. .. .. .. 3a .. 3a 3a 3a 3a .. .. 3a 3a .. .. .. .. .. .. .. .. .. .. 3a .. 3a 3a .. 3a .. .. 3a .. .. .. .. .. .. 08 .. .. .. 3a
  2:  .. 3a .. .. .. .. .. .. .. .. .. .. 08 .. .. .. 3a .. 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. 3a .. 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  3:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 78 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  4:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 9e .. .. .. .. .. 9e .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 34 35 30 38 39 .. .. .. .. .. c3 .. .. .. ..
  5:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 34 35 30 38 39 9d 34 35 30 38 39 07 .. .. .. fb 07 .. .. .. fb 07 .. .. .. fb .. .. .. .. .. .. .. 30 30 30 .. .. .. .. .. 30 37 .. .. .. .. .. .. .. ..
  6:  .. .. .. .. .. .. .. .. 9d .. .. .. c3 .. .. .. .. .. 36 .. .. .. .. .. 30 .. .. .. .. .. 37 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
… 2 more lines
```

</details>

**06:03 Runs Bash**

```sh
cd /tmp/h; tail -14 f6.log | cut -c1-140; ls -t ckpt* | head -2; cat > probe.py <<'E'
from first import *; import first
bm.close(); begin(sys.argv[1]) if len(sys.argv)>1 else begin('/tmp/h/first.txt'); wait(first.seq)
E
sed -i '1i import sys' probe.py; cat >> probe.py <<'E'
print('room %x.%x'%(r16(0x819c),r16(0x819e)),'x',s16(0x8042)+s16(0xc626),'y',s16(0x8044)+s16(0xc628),'hearts',r16(0xa5d6))
for i in range(420):
    frame(0)
    if i%30==0 or r16(0xc612)==15: print(i,'y',s16(0x8044)+s16(0xc628),'st',r16(0xc612),'h',r16(0xa5d6),[(hex(r16(0xc9fc+k*60)),r16(0xc9fc+k*60+2),r16(0xc9fc+k*60+4)) for k in range(64) if r16(0xc9fc+k*60)&0xff not in(0,0x70)][:5])
    if r16(0xc612)==15: break
E
cp first.txt probe_in.txt; /tmp/venv/bin/python probe.py /tmp/h/probe_in.txt
```

<details><summary>Result</summary>

```text
  now in 43
  start est 71.4000015258789
  step 0 n 7 best -69.3 x 58 y 60 vx 1 vy -4 st 1 room 4.3 177082803 fps
  step 40 n 200 best -3.2 x 199 y 165 vx 2 vy 4 st 2 room 4.3 521682 fps
4.3 to the next door ok 94 frames, total 6189 5.2s
  now in 44
  start est 308.79999389648435
  step 0 n 3 best -306.6 x 114 y 16 vx 1 vy 0 st 2 room 4.4 254213089 fps
  step 40 n 35 best -234.8 x 191 y 305 vx 2 vy 4 st 2 room 4.4 1336475 fps
  beam died at step 53
4.4 to the next door FAILED
  start est 308.79999389648435
  step 0 n 3 best -306.6 x 114 y 16 vx 1 vy 0 st 2 room 4.4 393314186 fps
  step 40 n 352 best -234.8 x 129 y 309 vx 2 vy 4 st 2 room 4.4 289947 fps
ckpt_4832.txt
ckpt_3960.txt
room 4.4 x 112 y 16 hearts 1
0 y 16 st 2 h 1 []
30 y 109 st 2 h 1 [('0x10ff', 128, 79)]
60 y 225 st 2 h 1 [('0x10ff', 128, 231)]
90 y 333 st 2 h 1 []
120 y 449 st 2 h 1 [('0x10ff', 128, 455), ('0x10ff', 144, 425)]
150 y 557 st 2 h 1 []
180 y 657 st 2 h 1 [('0x10ff', 128, 678)]
210 y 741 st 2 h 1 [('0x10ff', 128, 684), ('0x10ff', 144, 714)]
240 y 837 st 2 h 1 []
270 y 921 st 2 h 1 [('0x10ff', 144, 935)]
[4 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**06:03 Runs Bash**

```sh
sleep 20; tail -4 /tmp/h/f6.log | cut -c1-140; sleep 14; tail -2 /tmp/h/f6.log | cut -c1-140
```

<details><summary>Result</summary>

```text
  start est 308.79999389648435
  step 0 n 3 best -306.6 x 114 y 16 vx 1 vy 0 st 2 room 4.4 393314186 fps
  step 40 n 352 best -234.8 x 129 y 309 vx 2 vy 4 st 2 room 4.4 289947 fps
  step 80 n 510 best -170.8 x 21 y 629 vx 2 vy 4 st 2 room 4.4 121835 fps
  step 80 n 510 best -170.8 x 21 y 629 vx 2 vy 4 st 2 room 4.4 121835 fps
  step 120 n 600 best -113.2 x 88 y 917 vx 2 vy 4 st 2 room 4.4 81776 fps
```

</details>

**06:04 Runs Bash**

```sh
cd /tmp/h && python3 -I - <<'E'
p='/w/project/harness/tas.c'; s=open(p).read()
s=s.replace("#define NF 24","#define NF 28").replace("f[23] = tas_r16(0xc6a0);","f[23] = tas_r16(0xc6a0);\n  K(f[24] = tas_rs16(0xc5ae)) f[25] = tas_rs16(0xc9fe); f[26] = tas_rs16(0xca00); K(f[27] = tas_r16(0xc614) ? tas_rs16(0xc706) : 0)")
open(p,'w').write(s)
E
cat > relink.sh <<'E'
#!/bin/bash
# rebuild tas.c against the profile-guided objects and swap the library in one step
set -e; HERE=/w/project/harness; cd /tmp/h/src; source <(sed -n '/^D=/p;/^C=/p;/^I=/p' $HERE/build.sh)
gcc -c -O3 -march=native -fPIC -w $D $I '-DINLINE=static inline' $HERE/tas.c -o /tmp/h/p4/tas_new.o
gcc -shared -o /tmp/h/p4/libnew.so $(ls /tmp/h/p4/gen/*.o | grep -v harness_tas) /tmp/h/p4/tas_new.o -lm && mv /tmp/h/p4/libnew.so /tmp/h/libtas.so
E
chmod +x relink.sh; ls p4/gen | grep tas; grep -n "NF = 24\|zeros(24" /w/project/harness/beam.py first.py; tail -2 f6.log | cut -c1-120
```

<details><summary>Result</summary>

```text
_w_project_harness_tas.c.o
/w/project/harness/beam.py:8:NF = 24
first.py:20:    a=np.zeros(24,np.int32); L.tas_features(a.ctypes.data_as(tas.ctypes.c_void_p)); return a
  step 120 n 600 best -113.2 x 88 y 917 vx 2 vy 4 st 2 room 4.4 81776 fps
  step 160 n 560 best -63.6 x 99 y 1165 vx -2 vy 4 st 2 room 4.4 66575 fps
Shell cwd was reset to /w/project
```

</details>

**06:04 Runs Bash**

```sh
sleep 28; tail -4 /tmp/h/f6.log | cut -c1-140
```

<details><summary>Result</summary>

```text
  step 0 n 7 best -1300.9 x 74 y 108 vx 1 vy -4 st 1 room c.0 406857024 fps
  step 40 n 154 best -1229.8 x 232 y 107 vx 2 vy 2 st 2 room c.0 1238267 fps
  step 80 n 177 best -1161.1 x 388 y 98 vx 2 vy 0 st 2 room c.0 513457 fps
  step 120 n 200 best -1103.0 x 524 y 103 vx 2 vy -3 st 2 room c.0 337116 fps
```

</details>

**06:05 Opus**

Through the Chain of Coins and into The Caves. I'm stopping here to add a leg that picks up the shoes, and to teach the estimate his faster speed.

**06:05 Runs Bash**

```sh
pkill -f f6.py; cd /tmp/h && F=$(awk '{s+=$1} END {print s}' first.txt) && cp first.txt ckpt_$F.txt && echo $F && ./relink.sh && sed -i 's/NF = 24/NF = 28/' /w/project/harness/beam.py && sed -i 's/zeros(24/zeros(28/' first.py && python3 -I - <<'E'
p='/tmp/h/f6.py'; s=open(p).read()
s=s.replace("('c.0','door',0xc2,[(195,8)],{})","('c.0','shoes',0xc0,[(112,3),(112,4)],{}), ('c.0','door',0xc2,[(195,8)],{})")
s=s.replace("        nm=f'{r} {\"switch\"","        if kind=='shoes':\n            if r16(0xa5dc)==3: continue\n            for w in (200,600,1500):\n                if seg(f'{r} speed shoes',0,tiles,goalf=lambda f:f[:,14]==3,stay=(room(),),maxsteps=700,k=2,width=w): break\n            done.append((r,kind)); continue\n        nm=f'{r} {\"switch\"",1)
open(p,'w').write(s)
p='/tmp/h/first.py'; s=open(p).read()
s=s.replace("D=field.Field(tiles,**kw)","D=field.Field(tiles,vx=r16(0xa5dc),**kw)")
open(p,'w').write(s)
E
nohup /tmp/venv/bin/python f6.py ckpt_$F.txt > f6.log 2>&1 & sleep 30; tail -5 /tmp/h/f6.log | cut -c1-140; cat > /tmp/h/legs_note.txt <<'E'
E
cd /tmp/h; /tmp/venv/bin/python route.py first.txt
```

<details><summary>Result</summary>

```text
6671
  step 40 n 174 best -802.5 x 232 y 107 vx 2 vy 2 st 2 room c.0 31464 fps
  step 80 n 200 best -733.9 x 388 y 98 vx 2 vy 0 st 2 room c.0 27105 fps
  step 120 n 193 best -675.7 x 524 y 103 vx 2 vy -3 st 2 room c.0 26836 fps
  step 160 n 190 best -608.8 x 671 y 69 vx 2 vy 3 st 2 room c.0 27814 fps
  step 200 n 185 best -545.7 x 831 y 81 vx 2 vy 1 st 2 room c.0 26976 fps
[('1.0', 341, 117), ('0.0', 458, 274), ('5.0', 732, 239), ('5.2', 971, 1242), ('9.0', 2213, 559), ('4.0', 2855, 1103), ('4.1', 3958, 1398), ('4.2', 5356, 602), ('4.3', 5958, 230), ('4.4', 6188, 483)]
Shell cwd was reset to /w/project
```

</details>

**06:05 Opus**

While the caves run, I'm developing the boss search against a practice copy of the Judge's room. That room is poked in, so it's exploration only.

**06:06 Runs Bash**

```sh
cd /tmp/h && cat > boss.py <<'E'
import sys,time,pickle; sys.path.insert(0,'/w/project/harness'); sys.path.insert(0,'/tmp/h')
from tas import *
import tas, live, numpy as np
from beam import Beam
ACT=[mask(a) for a in ('R','L','.','RB','LB','B')]
def fight(bm,s,seq,k=2,width=300,limit=70,prac=False,verbose=1):
    """one hit at a time: stomp the Judge as early as possible, keeping the best few states per hit"""
    hp0=None; 
    starts=[(s,b'')]; load(s); hp=s16(0xc5ae); total=b''
    nm='The Judge'+(' (practice)' if prac else '')
    if not prac: live.search_begin(nm,'land the next hit as early as possible')
    t=time.time()
    while hp>=0:
        def score(f):
            x,y,bx,by=f[:,0]+16,f[:,1]+32,f[:,25].astype(float),f[:,26].astype(float)
            above=np.maximum(0,y-(by-8))           # feet should be over his head
            return -np.abs(x-bx-16)*0.5-above*1.0-np.maximum(0,f[:,27])*0.0-(f[:,12]<2)*30+np.abs(f[:,2])
        goal=lambda f:(f[:,24]<hp)&(f[:,4]!=15)
        prune=lambda f:(f[:,4]==15)|(f[:,12]<1)
        bk=lambda f:(f[:,0]>>3)*4096+(f[:,1]>>3)*8+np.clip(f[:,3]//3+2,0,7); bk.cap=4
        r=bm.run(starts[0][0],ACT,score,goal,maxsteps=limit*3,k=k,width=width,prune=prune,bucket=bk,tick=None if prac else (lambda a,f:live.search_tick(nm,a,f)))
        if r is None: print('no hit found at hp',hp); break
        q,b,f=r; total+=q; starts=[(b,b'')]; hp=int(f[24]); print(f'hit: hp {hp} after {len(q)} (total {len(total)}) hearts {f[12]} pos {f[0]},{f[1]} boss {f[25]},{f[26]}  {time.time()-t:.0f}s',flush=True)
        if not prac: live.search_tick(nm,0,0,best=f'{7-hp} of 8 hits')
    if not prac: live.search_end(nm,f'{7-hp} of 8 hits in {len(total)} frames')
    return total,starts[0][0],hp
if __name__=='__main__':
    bm=Beam(300,8,2)
    load(START); run([mask('S') if i%4<2 else 0 for i in range(440)]); run([0]*60)
    w16(0x819c,14); w16(0x819e,2); w16(0xc5ac,0); w16(0xc650,99); w16(0xc61a,2); w16(0x1c,1); w16(0xa5dc,3); w16(0xa5da,0xfffd)
    for i in range(400):
        frame(0)
        if i>20 and not(r16(0x1c) or r16(0xc61a) or r16(0xc5d2)): break
    s=save()
    for i in range(240):
        frame(0)
        if i%20==0: print(i,'boss',s16(0xc9fe),s16(0xca00),'hp',s16(0xc5ae),'me',s16(0x8042)+s16(0xc626),s16(0x8044)+s16(0xc628),'h',r16(0xa5d6),[(hex(r16(0xc9fc+k*60)),s16(0xc9fc+k*60+2),s16(0xc9fc+k*60+4)) for k in range(1,64) if r16(0xc9fc+k*60)][:9] if i in(40,120) else '')
    pickle.dump(0,open('/tmp/h/x','wb'))
    tot,b,hp=fight(bm,s,[],prac=True); bm.close(); load(b); 
    for i in range(500):
        frame(0)
        if r16(0xc6f6): print('c6f6',r16(0xc6f6),'after',i); break
E
timeout 58 /tmp/venv/bin/python boss.py; tail -2 f6.log | cut -c1-120
```

<details><summary>Result</summary>

```text
  start est 210.89999389648438
  step 0 n 7 best -209.5 x 74 y 108 vx 1 vy -4 st 1 room c.2 195913729 fps
Shell cwd was reset to /w/project
```

</details>

**06:07 Opus**

The Caves are already done, shoes included, and he's in Down Deeper. My practice script was killed with its output still buffered, so I'm running it unbuffered in the background.

**06:07 Runs Bash**

```sh
cd /tmp/h && nohup timeout 280 /tmp/venv/bin/python -u boss.py > boss.log 2>&1 & sleep 25; cat /tmp/h/boss.log | cut -c1-260; grep "ok\|FAIL\|STUCK\|now" /tmp/h/f6.log | tail -5
```

<details><summary>Result</summary>

```text
0 boss 208 -5 hp 7 me 56 176 h 2 
20 boss 208 -5 hp 7 me 56 176 h 2 
40 boss 208 -5 hp 7 me 56 176 h 2 [('0x40ef', 176, -5), ('0x8ef', 208, -5), ('0x1001', 176, 27), ('0x1001', 208, 27), ('0x1001', 176, 80), ('0x1001', 208, 80), ('0x1001', 160, 96), ('0x1001', 240, 96), ('0x1001', 160, 45)]
60 boss 208 -5 hp 7 me 56 176 h 2 
80 boss 208 -5 hp 7 me 56 176 h 2 
100 boss 208 -5 hp 7 me 56 176 h 2 
120 boss 208 -5 hp 7 me 56 176 h 2 [('0x40ef', 176, -9), ('0x8ef', 208, -9), ('0x1001', 176, 23), ('0x1001', 208, 23), ('0x1001', 176, 80), ('0x1001', 208, 80), ('0x1001', 160, 96), ('0x1001', 240, 96), ('0x1001', 160, 41)]
140 boss 208 -38 hp 7 me 56 176 h 2 
160 boss 208 -66 hp 7 me 56 176 h 2 
180 boss 208 -5 hp 7 me 56 176 h 2 
200 boss 208 -5 hp 7 me 56 176 h 2 
220 boss 208 -5 hp 7 me 56 176 h 2 
c.0 speed shoes ok 1178 frames, total 7990 69.8s
c.0 to the next door ok 516 frames, total 8506 28.0s
  now in c2
```

</details>

**06:07 Runs Bash**

```sh
sleep 40; tail -5 /tmp/h/boss.log | cut -c1-200; tail -3 /tmp/h/f6.log | cut -c1-120; cd /tmp/h; /tmp/venv/bin/python maps.py c.2 | cut -c1-70 | head -70
```

<details><summary>Result</summary>

```text
140 boss 208 -38 hp 7 me 56 176 h 2 
160 boss 208 -66 hp 7 me 56 176 h 2 
180 boss 208 -5 hp 7 me 56 176 h 2 
200 boss 208 -5 hp 7 me 56 176 h 2 
220 boss 208 -5 hp 7 me 56 176 h 2 
  step 40 n 200 best -99998.0 x 114 y 115 vx -2 vy 1 st 2 room c.3 521974 fps
  step 80 n 200 best -99997.2 x 160 y 113 vx 2 vy -3 st 2 room c.3 243322 fps
  step 120 n 200 best -99998.0 x 167 y 124 vx 2 vy -3 st 2 room c.3 157788 fps
== c.2 20x65 exits ['c3', 'c0', '00', '00', '00', '00', '00', '00'] sp
[1 line of game data left out]
  0:  .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  1:  3a 3a 3a 3a 3a 3a .. .. .. 3a .. .. .. .. 3a 3a 3a 3a 3a 3a
  2:  3a 3a 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a
  3:  3a 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a
  4:  3a 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a
  5:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  6:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  7:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  8:  3a 3a 3a .. .. 19 .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a
  9:  3a 3a 3a 30 30 30 30 30 30 37 .. .. .. .. .. .. .. .. 3a 3a
[8 lines of game data left out]
 18:  3a 3a 3a 3a .. c3 .. .. .. .. .. .. .. .. .. .. .. .. .. 3a
 19:  3a 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. 73 .. 3a
[20 lines of game data left out]
 40:  3a .. .. .. .. .. .. 04 .. .. .. .. .. .. .. .. .. .. 3a 3a
 41:  3a 41 42 04 3d 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. 3a
 42:  3a 3a 3a 3a 3a 3a 3a 41 42 .. .. .. .. 04 .. .. .. .. .. 3a
 43:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3e .. .. .. .. .. .. .. .. .. 3a
 44:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 41 42 .. .. .. .. .. .. .. 3a
 45:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a .. .. .. .. 3a 3a 3a 3a
 46:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a .. .. .. .. .. 3a 3a 3a 3a
 47:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a .. .. .. .. .. 3a 3a 3a 3a
 48:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 06 .. fc .. 0a 3a 3a 3a 3a
 49:  3a 3a .. .. 3a 3a 3a 3a .. .. .. .. .. .. .. .. 3a 3a 3a 3a
 50:  3a 3a .. .. 3a 3a 3a .. .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a
 51:  3a 3a .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a
 52:  3a 3a .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a
 53:  3a 3a .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a
 54:  3a 3a .. .. .. .. 18 .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a 3a
 55:  3a 3a .. .. 3a 3a 3a 3a 3a .. .. .. .. 3a 3a 3a 3a 3a 3a 3a
… 10 more lines
```

</details>

**06:08 Opus**

Down Deeper is done too. The Catacombs estimate finds no path at all, so either the goal tile is wrong or something blocks the way. Looking at the map.

**06:08 Runs Bash**

```sh
cd /tmp/h; /tmp/venv/bin/python maps.py c.3:0,72 | cut -c1-222; /tmp/venv/bin/python - <<'E'
import sys; sys.path.insert(0,'/w/project/harness')
import tas, field, pickle, numpy as np
R=pickle.load(open('/tmp/h/rooms.pkl','rb')); m=R[12,3]['ram']; w,h=R[12,3]['dims'][:2]
t=m[0x91c1:0x91c1+w*h].reshape(h,w).astype(np.uint8); ty=m[0xc336:0xc436].astype(np.uint8)
print([ (int(y),int(x),hex(t[y,x])) for y,x in zip(*np.where((t>=0x18)&(t<0x2a)))])
D=field.Field([(195,9)],vx=3,t=t,ty=ty)
b=D.D.min(axis=(0,2)); print('first column with a way to the goal:',[i for i in range(w) if b[i]<1e5][:3]); 
c=[i for i in range(w) if b[i]<1e5][0]
for y in range(h): print(y,' '.join('..' if v==0 else '%02x'%v for v in t[y,c-14:c+8]), ' '.join('%4d'%min(9999,v) for v in D.D[y*2+1,c-2:c+6].min(axis=1)))
print(c-14)
E
```

<details><summary>Result</summary>

```text
== c.3 200x15 exits ['c2', 'c5', '00', '00', '00', '00', '00', 'c4'] spawn 0,16 c 72,112 dims [200, 15, 0, 184, 1, 1, 12, 3, 3, 12, 0, 0]
[2 lines of game data left out]
  1:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a .. .. .. .. .. .. 3a 3a .. .. .. .. .. .. 3a .. 3a 3a .. 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  2:  3a 3a 3a 3a 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  3:  3a 3a 3a .. .. 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a .. .. .. .. 1f .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  4:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 38 35 30 30 30 30 38 35 30 30 30 30 30 38 39 .. .. .. .. dc .. .. .. .. .. 34 35 30 30 38 39 .. 34 35 30 30 30 30 30 38 35 30 38 39 .. 34 35
  5:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 37 .. .. .. .. .. .. .. 36 30 .. .. .. .. .. .. 30 .. .. .. .. .. .. .. .. .. .. .. .. 30 .. ..
  6:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 38 39 .. .. .. 34 35 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  7:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. aa .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 30 30 30 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  8:  3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. b2 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 06 .. .. .. .. .. .. .. .. .. .. .. .. .. 07 .. .. .. .. .. b2 .. b3 .. .. .. .. .. .. .. .. .. .. .. ..
  9:  3a 3a 3a 3e .. 18 .. .. .. .. .. .. .. .. .. .. ab .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 05 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 08 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
 10:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 41 .. .. .. .. .. .. .. .. .. .. .. .. 3b 3c 3a 3a .. .. .. .. .. 3a 3a 41 42 04 .. .. .. .. .. .. .. .. .. .. .. fb .. .. .. 09 3d 3a 3a .. b3 .. b2 .. 3a 3a 41 42 .. .. .. .. .. .. ..
 11:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a e8 .. .. .. .. .. .. .. .. .. .. .. 3d 3a 3a 3a 3a .. .. .. .. .. 3a 3a 3a 3a 3e 0b .. .. .. 0a .. .. .. .. .. 09 .. .. .. 0a 3d 3a 3a 3a .. .. .. .. .. 3a 3a 3a 3a 3e .. .. .. .. .. ..
 12:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3b 3c 3a 41 42 .. 3b 3c 3a 41 3c 3a 3a 3a 3a 3a .. .. .. .. .. 3a 3a 3a 3a 3a 41 42 .. .. .. 0b fc .. .. 0a .. .. .. 3b 3c 3a 3a 3a 3a .. .. .. .. .. 3a 3a 3a 3a 3a 41 42 .. .. .. 3d
[2 lines of game data left out]
[(3, 29, '0x1f'), (9, 5, '0x18'), (9, 195, '0x19')]
first column with a way to the goal: [162, 163, 164]
0 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 9999 9999 9999 9999 9999 9999 9999 9999
1 3a 3a 3a 3a .. 3a 3a 3a .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 9999 9999 9999 9999 9999 9999 9999 9999
2 .. 3a .. .. .. .. .. .. .. .. .. .. 3a .. 3a 3a 3a 3a .. .. 3a 3a 9999 9999 9999 9999 9999 9999 9999 9999
3 07 07 07 07 .. .. .. .. .. .. .. .. .. .. 3a .. 3a .. .. .. .. .. 9999 9999 9999 9999 9999 9999  145  145
4 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 9999 9999 9999 9999 9999  147
…
```

</details>

**06:08 Runs Bash**

```sh
cd /tmp/h; /tmp/venv/bin/python maps.py c.3:72,140 c.3:140,200 | cut -c1-222; /tmp/venv/bin/python script.py 89 aa | head -30; tail -2 boss.log; tail -1 f6.log | cut -c1-100
```

<details><summary>Result</summary>

```text
== c.3 200x15 exits ['c2', 'c5', '00', '00', '00', '00', '00', 'c4'] spawn 0,16 c 72,112 dims [200, 15, 0, 184, 1, 1, 12, 3, 3, 12, 0, 0]
[2 lines of game data left out]
  1:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a .. 3a 3a 3a .. 3a 3a 3a 3a .. 3a 3a 3a 3a 3a 3a 3a 3a 3a .. 3a 3a 3a .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a .. 3a 3a 3a .. 3a 3a
  2:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a .. .. 3a .. .. .. .. .. .. .. .. .. .. 3a .. 3a 3a 3a 3a .. .. 3a .. .. .. .. .. .. .. .. ..
  3:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a .. 3a .. .. .. .. .. .. .. .. .. .. .. .. ..
  4:  30 30 dc 37 .. .. 36 30 30 30 30 30 38 39 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  5:  .. .. .. .. 30 30 .. .. .. .. .. .. .. .. 30 38 35 30 38 39 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  6:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3d 3a 41 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  7:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 07 .. .. .. .. .. 3d 3a 3a 3a 3a e8 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3d 3a 3e .. ..
  8:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3d 3a 3a 3a 3a 3a 3a 3a 3a 41 .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. 9e .. 3b 3c 3a 3a 3a .. ..
  9:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 05 .. .. .. 09 3b 3c 3a 3a 3a 3a 3a 3a 3a 3a 3a e8 .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a .. 9d .. .. .. .. .. .. .. .. .. 3c 3a 3a 3a 3a 3a 3a 3a .. ..
 10:  .. .. .. .. .. .. .. .. .. .. .. .. 3d 3a 3a .. fe .. fb .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 41 .. .. .. .. .. .. .. .. .. 3d 3a 3a 3a 3a 41 42 .. .. .. .. .. .. .. e7 3a 3a 3a 3a 3a 3a 3a .. ..
 11:  3b 3c 3a 41 42 .. .. .. .. .. .. 3d 3a 3a 3a .. .. 0b .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a e8 .. .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3e .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3e ..
 12:  3a 3a 3a 3a 3a 3e .. .. .. 3b 3c 3a 3a 3a 3a .. .. .. .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a .. .. .. .. .. .. .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 41 42 .. 9e 3b 3c 3a 3a 3a 3a 3a 3a 3a 3a 3a 41
[5 lines of game data left out]
  1:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a .. 3a 3a 3a .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a .. 3a 3a 3a 3a 3a 3a .. 3a 3a 3a .. 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  2:  .. 3a .. 3a 3a 3a 3a .. .. 3a .. .. .. .. .. .. .. .. .. .. 3a .. 3a 3a 3a 3a .. .. 3a 3a .. .. .. .. .. .. 3a .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a .. .. 3a 3a 3a 3a 3a
  3:  .. .. .. 3a .. 3a .. 07 07 07 07 07 .. .. .. .. .. .. .. .. .. .. 3a .. 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a .. 3a .. .. .. .. .. 3a 3a 3a
  4:  .. 08 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 08 .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a
  5:  .. .. .. .. .. 05 .. .. .. .
… 13 more lines
```

</details>

**06:08 Opus**

The pit at column 162 needs its moving platform. I'm teaching the estimate to treat every moving platform's track as ground it can use, read automatically from the map's turn markers.

**06:08 Runs Bash**

```sh
pkill -f f6.py; pkill -f boss.py; cd /tmp/h && F=$(awk '{s+=$1} END {print s}' first.txt) && cp first.txt ckpt_$F.txt && python3 -I - <<'E'
p='/w/project/harness/field.py'; s=open(p).read()
s=s.replace("class Field:","""def platforms(t, solid):
    \"\"\"tiles a moving platform passes over: tile $87-$91 is a platform, $04/$08 turn it up/down, $06/$0A right/left\"\"\"
    h, w = t.shape; out = []
    for y, x in zip(*np.where((t >= 0x87) & (t <= 0x91))):
        a = x
        while a > 0 and t[y, a] != 6 and not solid[y, a]: a -= 1
        b = x
        while b < w - 1 and t[y, b] != 0xa and not solid[y, b]: b += 1
        if t[y, a] == 6 or t[y, b] == 0xa: out += [(c, y) for c in range(a, min(b + 2, w)) if b - a < 60]
        a = y
        while a > 0 and t[a, x] != 8 and not solid[a, x]: a -= 1
        b = y
        while b < h - 1 and t[b, x] != 4 and not solid[b, x]: b += 1
        if t[a, x] == 8 or t[b, x] == 4: out += [(c, r) for r in range(a, b + 1) for c in (x, min(x + 1, w - 1)) if b - a < 40]
    return out
class Field:""",1)
s=s.replace("avoid=(), t=None","avoid=(), support=(), t=None")
s=s.replace("        for x, y in clear: T[y, x] = 0\n","        for x, y in list(platforms(t, np.isin(T, (2, 9, 10)))) + list(support):\n            if T[y, x] == 0: T[y, x] = 1\n        for x, y in clear: T[y, x] = 0\n")
open(p,'w').write(s)
E
/tmp/venv/bin/python - <<'E'
import sys; sys.path.insert(0,'/w/project/harness')
import tas, field, pickle, numpy as np
R=pickle.load(open('/tmp/h/rooms.pkl','rb'))
for (a,r),g,sp in [((12,3),[(195,9)],(5,9)),((12,5),[(14,120)],(4,8)),((12,6),[(195,8)],(5,8)),((12,8),[(195,8)],(5,8)),((12,9),[(195,8)],(5,8)),((12,10),[(188,6)],(4,6)),((14,0),[(8,11),(9,11)],(3,11)),((14,1),[(154,8)],(25,11))]:
    m=R[a,r]['ram']; w,h=R[a,r]['dims'][:2]; t=m[0x91c1:0x91c1+w*h].reshape(h,w).astype(np.uint8); ty=m[0xc336:0xc436].astype(np.uint8)
    T=ty[t]; p=field.platforms(t,np.isin(T,(2,9,10))); D=field.Field(g,vx=3,t=t,ty=ty); b=D.D[:,:,:].min(axis=2)
    x,y=sp; print('%x.%x'%(a,r),'start est',[float(v) for v in D.D[y*2+1,x,:3].round()],'platform tiles',len(p),'reach: x from',[i for i in range(w) if b[:,i].min()<1e5][:1],'rows from',[i/2 for i in range(h*2) if b[i].min()<1e5][:1])
E
nohup /tmp/venv/bin/python f6.py ckpt_$F.txt > f6.log 2>&1 & sleep 20; tail -2 /tmp/h/f6.log | cut -c1-120
```

<details><summary>Result</summary>

```text
c.3 start est [960.0, 100000.0, 960.0] platform tiles 10 reach: x from [3] rows from [2.5]
c.5 start est [630.0, 100000.0, 630.0] platform tiles 0 reach: x from [2] rows from [2.5]
c.6 start est [100000.0, 100000.0, 100000.0] platform tiles 0 reach: x from [178] rows from [2.5]
c.8 start est [100000.0, 100000.0, 100000.0] platform tiles 0 reach: x from [96] rows from [2.5]
c.9 start est [100000.0, 100000.0, 100000.0] platform tiles 24 reach: x from [166] rows from [2.5]
c.a start est [941.0, 100000.0, 942.0] platform tiles 0 reach: x from [2] rows from [2.5]
e.0 start est [24.0, 100000.0, 24.0] platform tiles 0 reach: x from [1] rows from [1.5]
e.1 start est [635.0, 100000.0, 635.0] platform tiles 0 reach: x from [1] rows from [1.5]
  step 40 n 200 best -99998.0 x 114 y 115 vx -2 vy 1 st 2 room c.3 18142 fps
  step 80 n 200 best -99997.2 x 160 y 113 vx 2 vy -3 st 2 room c.3 16263 fps
Shell cwd was reset to /w/project
```

</details>

**06:09 Runs Bash**

```sh
cd /tmp/h; head -5 f6.log | cut -c1-120; /tmp/venv/bin/python maps.py c.6:148,196 c.8:70,112 c.9:138,182 | cut -c1-160; for o in 8f 90 91 87 8a 8b 8c 8d 8e; do echo "$o: $(/tmp/venv/bin/python script.py $o | sed -n '2,5p' | tr '\n' ';')"; done
```

<details><summary>Result</summary>

```text
start in 40 hearts 2
start in c3 hearts 1
  start est 100004.0
  step 0 n 7 best -100002.6 x 74 y 124 vx 1 vy -4 st 1 room c.3 880 fps
  step 40 n 200 best -99998.0 x 114 y 115 vx -2 vy 1 st 2 room c.3 18142 fps
== c.6 200x14 exits ['c5', 'c7', 'c8', '00', '00', '00', '00', '00'] spawn 0,0 c 72,112 dims [200, 14, 0, 184, 0, 0, 12, 6, 6, 12, 0, 0]
[2 lines of game data left out]
  1:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a
  2:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 08 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  3:  .. .. .. 08 .. 06 .. .. c2 .. .. .. .. .. .. .. .. .. 0a .. .. 08 .. .. .. .. .. .. 08 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  4:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  5:  .. .. .. .. .. .. .. .. .. 34 35 30 37 .. .. .. .. .. .. .. .. c3 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  6:  .. .. .. .. .. .. 34 35 30 .. .. .. .. 38 39 .. .. .. .. .. .. .. .. .. c3 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  7:  .. .. .. c3 .. 36 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 92 .. .. .. 92 .. .. .. .. .. .. ..
  8:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. c3 .. .. .. .. .. .. .. 71 71 .. .. 71 71 .. .. .. .. .. 1a
  9:  06 .. .. .. .. c2 .. .. .. .. .. .. .. 0a .. 3c 41 42 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 71 71 .. .. 71 71 .. .. 3b 3c 3a 3a
 10:  42 .. .. 04 .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a 41 42 04 .. .. 04 3b 42 .. .. .. .. .. .. .. .. .. 71 71 .. .. 71 71 .. .. 3a 3a 3a 3a
 11:  3a 3e .. .. .. .. 3b 3c 3a 41 .. .. .. .. .. 3a 3a 3a 3a 3a 3a 3a 41 3c 3a 3a 3a 3e 04 .. 3b 3c 3a 80 .. .. 71 71 .. .. 71 71 .. .. 3a 3a 3a 3a
[2 lines of game data left out]
== c.8 200x14 exits ['c0', 'c9', 'c6', '00', '00', '00', '00', '00'] spawn 0,0 c -8,-16 dims [200, 14, 0, 184, 0, 0, 12, 8, 8, 12, 0, 0]
      70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99100101102103104105106107108109110111
  0:  3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a
  1:  .. .. .. 3a 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a 3a 3a 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a
  2:  .. .. .. 3a .. 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a .. 3a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 3a
  3:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  4:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  5:  .. .. .. .. .. .. .. c2 .. .. .. .. .. .. .. .. .. .. .. .. .. c2 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  6:  .. 0a .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  7:  .. 3b 3c 3a 41 42 .. .. .. .. .. .. .. .. .. .. 3b 3c 3a 3a 41 42 .. 06 .. .. .. .. .. .. .. .. c2 .. .. .. .. .. 0a .. 3b 3c
  8:  3d 3a 3a 3a 3a 3a 3e .. .. .. .. .. .. .. .. 3d 3a 3a 3a 3a 3a 3a 3e .. .. .. .. .. .. .. .. .. .. .. .. .
… 13 more lines
```

</details>

**06:09 Opus thinks**

> Two rules need fixing: the `92` blocks should count as ground as well as stepping stones, and shoes need protecting along with hearts, since a hit in Down Deeper cost him his shoes. I'm rolling back to the start of that room to apply both.

**06:09 Runs Bash**

```sh
pkill -f f6.py; cd /tmp/h && python3 -I - <<'E'
p='/w/project/harness/field.py'; s=open(p).read()
s=s.replace("    h, w = t.shape; out = []\n    for y, x in zip(*np.where((t >= 0x87) & (t <= 0x91))):","    h, w = t.shape\n    out = [(min(x + d, w - 1), y) for y, x in zip(*np.where(t == 0x92)) for d in (0, 1)]  # $92 drops once stepped on\n    for y, x in zip(*np.where((t >= 0x87) & (t <= 0x91) & (t != 0x90))):")
open(p,'w').write(s)
p='/tmp/h/first.py'; s=open(p).read()
s=s.replace("    hp=r16(0xa5d6)\n","    hp=r16(0xa5d6); sp=r16(0xa5dc)\n",1).replace("prune=lambda f:(f[:,4]==15)|(f[:,12]<max(hp-1,1))|","prune=lambda f:(f[:,4]==15)|(f[:,12]<max(hp-1,1))|(f[:,14]<sp)|")
open(p,'w').write(s)
E
/tmp/venv/bin/python - <<'E'
import sys; sys.path.insert(0,'/w/project/harness')
from tas import *
d=parse(open('/tmp/h/first.txt').read()); load(START); run(d[:8506]); print('room %x.%x'%(r16(0x819c),r16(0x819e)),'max',r16(0xa5dc),'h',r16(0xa5d6),len(d))
open('/tmp/h/ckpt_8506.txt','w').write(fmt(d[:8506]))
import tas, field, pickle
R=pickle.load(open('/tmp/h/rooms.pkl','rb'))
for (a,r),g,sp in [((12,6),[(195,8)],(5,8)),((12,8),[(195,8)],(5,8)),((12,9),[(195,8)],(5,8))]:
    m=R[a,r]['ram']; w,h=R[a,r]['dims'][:2]; t=m[0x91c1:0x91c1+w*h].reshape(h,w).astype(np.uint8); ty=m[0xc336:0xc436].astype(np.uint8)
    D=field.Field(g,vx=3,t=t,ty=ty); b=D.D.min(axis=2); x,y=sp
    print('%x.%x'%(a,r),'start est',[float(v) for v in D.D[y*2+1,x,:3].round()],'reach: x from',[i for i in range(w) if b[:,i].min()<1e5][:1])
E
nohup /tmp/venv/bin/python f6.py ckpt_8506.txt > f6.log 2>&1 & sleep 25; tail -3 /tmp/h/f6.log | cut -c1-120; date
```

<details><summary>Result</summary>

```text
room c.2 max 2 h 1 9106
c.6 start est [952.0, 100000.0, 952.0] reach: x from [3]
c.8 start est [956.0, 100000.0, 956.0] reach: x from [3]
c.9 start est [949.0, 100000.0, 949.0] reach: x from [3]
  step 40 n 200 best -192.7 x 106 y 136 vx -2 vy 3 st 2 room c.2 24410 fps
  step 80 n 200 best -151.1 x 131 y 313 vx 2 vy -1 st 2 room c.2 22701 fps
  step 120 n 200 best -122.0 x 279 y 408 vx 1 vy 4 st 2 room c.2 21083 fps
Fri Dec 25 23:10:06 MST 2026
Shell cwd was reset to /w/project
```

</details>

**06:10 Opus**

He had already lost the shoes back in The Caves, right after picking them up. Rolling back a little further, to the pickup itself.

**06:10 Runs Bash**

```sh
pkill -f f6.py; cd /tmp/h && /tmp/venv/bin/python - <<'E'
import sys; sys.path.insert(0,'/w/project/harness')
from tas import *
d=parse(open('/tmp/h/ckpt_8506.txt').read()); load(START); run(d[:7990]); print('room %x.%x'%(r16(0x819c),r16(0x819e)),'max',r16(0xa5dc),'h',r16(0xa5d6),'c6a6',r16(0xc6a6))
open('/tmp/h/ckpt_7990.txt','w').write(fmt(d[:7990]))
E
nohup /tmp/venv/bin/python f6.py ckpt_7990.txt > f6.log 2>&1 & sleep 40; tail -5 /tmp/h/f6.log | cut -c1-120
```

<details><summary>Result</summary>

```text
room c.0 max 3 h 1 c6a6 0
  step 80 n 168 best -270.1 x 2235 y 89 vx 3 vy -3 st 2 room c.0 14949 fps
  step 120 n 195 best -199.3 x 2471 y 107 vx 2 vy -4 st 1 room c.0 16340 fps
  step 160 n 170 best -121.1 x 2714 y 129 vx 3 vy -4 st 1 room c.0 17653 fps
  step 200 n 119 best -97.4 x 2800 y 119 vx 3 vy 0 st 0 room c.0 17996 fps
  step 240 n 200 best -34.6 x 2993 y 90 vx 3 vy 0 st 2 room c.0 18347 fps
Shell cwd was reset to /w/project
```

</details>

**06:11 Opus thinks**

> The shoe run is going well. The Judge is only hittable after he hops left off his pedestal, so I'm aiming the practice search at his head's real position.

**06:11 Runs Bash**

```sh
cd /tmp/h && sed -i 's/f\[25\] = tas_rs16(0xc9fe); f\[26\] = tas_rs16(0xca00);/f[25] = tas_rs16(0xca3a); f[26] = tas_rs16(0xca3c);/' /w/project/harness/tas.c && sed 's#/tmp/h/libtas.so#/tmp/h/libboss.so#' relink.sh > relink_boss.sh && bash relink_boss.sh && python3 -I - <<'E'
p='/tmp/h/boss.py'; s=open(p).read()
a=s.index("        def score(f):"); b=s.index("        goal=lambda f")
s=s[:a]+"""        def score(f):
            x,y,bx,by=f[:,0]+16.0,f[:,1]+32.0,f[:,25]+16.0,f[:,26].astype(float)
            low=by>=30                                   # his head can be reached from the pedestal
            want=np.where(low,by-6,112.0)                # feet just over the head, or wait on the pedestal
            wx=np.where(low,bx,np.clip(bx,150,215))
            s=-np.abs(x-wx)*0.6-np.maximum(0,y-want)*1.2-(f[:,12]<2)*25
            busy=f[:,27]>0                               # he blinks: keep away from him until it ends
            return s
"""+s[b:]
s=s.replace("maxsteps=limit*3","maxsteps=300").replace("Beam(300,8,2)","Beam(300,8,2)")
s=s.replace("    for i in range(240):\n        frame(0)\n        if i%20==0:","    for i in range(900):\n        frame(0)\n        if i%30==0:").replace("s16(0xc9fe),s16(0xca00)","s16(0xca3a),s16(0xca3c)").replace(" if i in(40,120) else ''"," if 0 else ''")
open(p,'w').write(s)
E
(TASLIB=/tmp/h/libboss.so nohup timeout 290 /tmp/venv/bin/python -u boss.py > boss.log 2>&1 &); sleep 30; cut -c1-90 boss.log | tail -34; tail -2 f6.log | cut -c1-110
```

<details><summary>Result</summary>

```text
0 boss 176 -5 hp 7 me 56 176 h 2 
30 boss 176 -5 hp 7 me 56 176 h 2 
60 boss 176 -9 hp 7 me 56 176 h 2 
90 boss 176 -9 hp 7 me 56 176 h 2 
120 boss 176 -9 hp 7 me 56 176 h 2 
150 boss 176 19 hp 7 me 56 176 h 2 
180 boss 176 -9 hp 7 me 56 176 h 2 
210 boss 176 -5 hp 7 me 56 176 h 2 
240 boss 176 -5 hp 7 me 56 176 h 2 
270 boss 176 -5 hp 7 me 56 176 h 2 
300 boss 176 -5 hp 7 me 56 176 h 2 
330 boss 176 -17 hp 7 me 56 176 h 2 
360 boss 126 18 hp 7 me 56 176 h 2 
390 boss 92 79 hp 7 me 56 176 h 2 
420 boss 92 91 hp 7 me 56 176 h 2 
450 boss 92 91 hp 7 me 56 176 h 2 
480 boss 92 91 hp 7 me 56 176 h 1 
510 boss 92 91 hp 7 me 56 176 h 1 
540 boss 92 87 hp 7 me 56 176 h 1 
570 boss 116 26 hp 7 me 56 176 h 1 
600 boss 176 80 hp 7 me 56 176 h 1 
630 boss 176 -5 hp 7 me 56 176 h 1 
660 boss 176 -5 hp 7 me 56 176 h 1 
690 boss 176 -5 hp 7 me 56 176 h 1 
720 boss 176 -5 hp 7 me 56 176 h 1 
750 boss 176 -9 hp 7 me 56 176 h 1 
780 boss 176 17 hp 7 me 56 176 h 1 
810 boss 176 -9 hp 7 me 56 176 h 1 
840 boss 176 -9 hp 7 me 56 176 h 1 
870 boss 176 -9 hp 7 me 56 176 h 1 
  step 0 n 7 best -958.6 x 74 y 124 vx 1 vy -4 st 1 room c.3 85582577 fps
  step 40 n 100 best -890.8 x 280 y 131 vx 3 vy -1 st 2 room c.3 249293 fps
Shell cwd was reset to /w/project
```

</details>

**06:11 Runs Bash**

```sh
sleep 45; grep hit /tmp/h/boss.log | cut -c1-140; tail -2 /tmp/h/f6.log | cut -c1-110; date
```

<details><summary>Result</summary>

```text
no hit found at hp 7
  step 0 n 7 best -958.6 x 74 y 124 vx 1 vy -4 st 1 room c.3 164834014 fps
  step 40 n 403 best -891.5 x 280 y 96 vx 2 vy 0 st 2 room c.3 111601 fps
Fri Dec 25 23:12:35 MST 2026
```

</details>

**06:12 Runs Bash**

```sh
sleep 8; tail -9 /tmp/h/f6.log | cut -c1-120; cd /tmp/h; cp first.txt c3in.txt; cat > snap.py <<'E'
# replay a movie, then hold a button string for a while and show pictures every k frames
import sys; sys.path.insert(0,'/tmp/h'); from sheet import *
d=parse(open(sys.argv[1]).read()); load(START); mode(1); run(d)
while r16(0x1c) or r16(0xc61a) or r16(0xc5d2): frame(0)
s=save(); seq=parse(sys.argv[2].replace(',','\n')); sheet('/tmp/h/s.png',seq,int(sys.argv[3]),cols=6,start=s)
E
/tmp/venv/bin/python snap.py c3in.txt "70 R,18 RB,40 R,90 .,60 ." 18
```

**06:12 Runs Read**

```text
{
 "file_path": "/tmp/h/s.png"
}
```

<details><summary>Result</summary>

```text
  step 40 n 100 best -890.8 x 280 y 131 vx 3 vy -1 st 2 room c.3 249293 fps
  step 80 n 200 best -836.1 x 457 y 87 vx 3 vy 1 st 2 room c.3 160546 fps
  step 120 n 125 best -763.2 x 687 y 154 vx 3 vy 2 st 2 room c.3 98358 fps
  beam died at step 144
c.3 to the next door FAILED
  start est 960.4986572265625
  step 0 n 7 best -958.6 x 74 y 124 vx 1 vy -4 st 1 room c.3 164834014 fps
  step 40 n 403 best -891.5 x 280 y 96 vx 2 vy 0 st 2 room c.3 111601 fps
  step 80 n 600 best -827.3 x 498 y 127 vx 3 vy 4 st 2 room c.3 65097 fps
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**06:12 Runs Bash**

```sh
cd /tmp/h && pkill -f boss.py; python3 -I - <<'E'
p='/tmp/h/boss.py'; s=open(p).read()
s=s.replace("for i in range(900)","for i in range(0)").replace("tick=None if prac","verbose=20,tick=None if prac")
open(p,'w').write(s)
E
(TASLIB=/tmp/h/libboss.so nohup timeout 200 /tmp/venv/bin/python -u boss.py > boss.log 2>&1 &); sleep 40; cat boss.log | cut -c1-130; tail -2 f6.log | cut -c1-110
```

<details><summary>Result</summary>

```text
  step 0 n 6 best -181.2 x 58 y 172 vx 1 vy -4 st 1 room e.2 2037 fps
  step 20 n 273 best -43.2 x 166 y 111 vx 3 vy 0 st 2 room e.2 8123 fps
  step 40 n 300 best -0.0 x 176 y 66 vx 0 vy 0 st 2 room e.2 7953 fps
  step 60 n 300 best -0.0 x 176 y 63 vx -1 vy 3 st 2 room e.2 8022 fps
  step 80 n 300 best -0.0 x 176 y 66 vx 0 vy 0 st 2 room e.2 8274 fps
  step 160 n 600 best -711.0 x 855 y 16 vx 3 vy 0 st 2 room c.3 45220 fps
  step 200 n 600 best -636.5 x 1095 y 41 vx 3 vy 3 st 2 room c.3 40358 fps
Shell cwd was reset to /w/project
```

</details>

**06:13 Runs Bash**

```sh
sleep 45; tail -3 /tmp/h/boss.log | cut -c1-130; tail -2 /tmp/h/f6.log | cut -c1-110
```

<details><summary>Result</summary>

```text
  step 120 n 300 best -25.0 x 176 y 74 vx 0 vy 2 st 2 room e.2 8191 fps
  beam died at step 128
no hit found at hp 7
  step 320 n 600 best -416.6 x 1796 y 142 vx -1 vy -1 st 2 room c.3 35100 fps
  step 360 n 564 best -358.6 x 1979 y 123 vx 3 vy 4 st 2 room c.3 34523 fps
```

</details>

**06:14 Runs Bash**

```sh
cd /tmp/h && python3 -I - <<'E'
p='/tmp/h/boss.py'; s=open(p).read()
s=s.replace("bk=lambda f:(f[:,0]>>3)*4096+(f[:,1]>>3)*8+np.clip(f[:,3]//3+2,0,7); bk.cap=4","bk=lambda f:(f[:,0]>>5)*4096+(f[:,1]>>5)*8; bk.cap=7")
s=s.replace("Beam(300,8,2)","Beam(420,8,3)").replace("width=300","width=420")
open(p,'w').write(s)
E
(TASLIB=/tmp/h/libboss.so nohup timeout 280 /tmp/venv/bin/python -u boss.py > boss.log 2>&1 &); sleep 45; tail -3 boss.log | cut -c1-130;  tail -4 f6.log | cut -c1-110
```

<details><summary>Result</summary>

```text
  step 120 n 42 best -25.6 x 177 y 68 vx 0 vy 4 st 2 room e.2 8360 fps
  beam died at step 131
no hit found at hp 7
  step 360 n 564 best -358.6 x 1979 y 123 vx 3 vy 4 st 2 room c.3 34523 fps
  step 400 n 600 best -285.9 x 2193 y 48 vx 3 vy -3 st 2 room c.3 34451 fps
  step 440 n 600 best -208.8 x 2433 y 131 vx 3 vy 3 st 2 room c.3 33685 fps
  step 480 n 600 best -138.1 x 2671 y 140 vx 3 vy -4 st 1 room c.3 33344 fps
Shell cwd was reset to /w/project
```

</details>

**06:15 Opus thinks**

> Gomez is about to leave the Catacombs with his speed shoes. The Judge practice showed my search treated standing still as a repeated state, so it could never wait, and I'm fixing that next.

**06:15 Runs Bash**

```sh
cd /tmp/h && python3 -I - <<'E'
p='/w/project/harness/beam.py'; s=open(p).read()
s=s.replace("        for step in range(maxsteps):\n            f = self.expand","        for step in range(maxsteps):\n            if step % 6 == 0: seen.clear()   # the world moves on: waiting in place has to stay possible\n            f = self.expand",1)
open(p,'w').write(s)
E
grep -n "seen.clear" /w/project/harness/beam.py; (TASLIB=/tmp/h/libboss.so nohup timeout 280 /tmp/venv/bin/python -u boss.py > boss.log 2>&1 &); sleep 42; tail -2 boss.log | cut -c1-130;  tail -3 f6.log | cut -c1-110
```

<details><summary>Result</summary>

```text
79:            if step % 6 == 0: seen.clear()   # the world moves on: waiting in place has to stay possible
  beam died at step 40
no hit found at hp 6
  start est 638.6665649414062
  step 0 n 7 best -637.3 x 58 y 108 vx 1 vy -4 st 1 room c.5 460631311 fps
  step 40 n 200 best -598.5 x 156 y 197 vx -3 vy 4 st 2 room c.5 1081668 fps
Shell cwd was reset to /w/project
```

</details>

**06:16 Runs Bash**

```sh
cd /tmp/h; cat boss.log | cut -c1-130; F=$(awk '{s+=$1} END {print s}' first.txt); cp first.txt ckpt_$F.txt; echo $F; /tmp/venv/bin/python route.py first.txt | tail -1 | tail -c 200; grep " ok " f6.log | tail -4
```

<details><summary>Result</summary>

```text
  step 0 n 6 best -181.2 x 58 y 172 vx 1 vy -4 st 1 room e.2 1949 fps
  step 20 n 35 best -82.8 x 166 y 144 vx 3 vy 4 st 2 room e.2 5924 fps
  step 40 n 42 best -0.0 x 176 y 80 vx 2 vy 0 st 0 room e.2 6379 fps
  step 60 n 73 best -0.0 x 176 y 52 vx -1 vy 0 st 2 room e.2 6702 fps
  step 80 n 77 best -0.0 x 176 y 62 vx 0 vy 4 st 2 room e.2 7329 fps
  step 100 n 91 best -25.0 x 176 y 80 vx -1 vy 0 st 0 room e.2 7701 fps
  step 120 n 93 best -0.0 x 176 y 57 vx -1 vy 0 st 2 room e.2 7570 fps
  step 140 n 70 best -0.0 x 176 y 66 vx -1 vy 0 st 2 room e.2 7705 fps
  step 160 n 116 best -0.6 x 175 y 80 vx -2 vy 0 st 0 room e.2 7772 fps
  step 180 n 77 best -0.0 x 134 y 80 vx -1 vy 0 st 0 room e.2 8045 fps
hit: hp 6 after 384 (total 384) hearts 1 pos 111,18 boss 92,128  25s
  step 0 n 3 best -34.0 x 107 y 16 vx -2 vy 0 st 2 room e.2 56754594 fps
  step 20 n 14 best -130.6 x 92 y 141 vx 0 vy 4 st 2 room e.2 470094 fps
  beam died at step 40
no hit found at hp 6
10289
2', 971, 1242), ('9.0', 2213, 559), ('4.0', 2855, 1103), ('4.1', 3958, 1398), ('4.2', 5356, 602), ('4.3', 5958, 230), ('4.4', 6188, 481), ('c.0', 6669, 1844), ('c.2', 8513, 534), ('c.3', 9047, 1242)]
c.0 to the next door ok 524 frames, total 8514 38.9s
c.2 to the next door ok 464 frames, total 9048 39.8s
c.3 to the next door ok 1170 frames, total 10289 253.8s
Shell cwd was reset to /w/project
```

</details>

**06:16 Runs Bash**

```sh
cd /tmp/h && python3 -I - <<'E'
p='/tmp/h/boss.py'; s=open(p).read()
s=s.replace("bk=lambda f:(f[:,0]>>5)*4096+(f[:,1]>>5)*8; bk.cap=7","bk=lambda f:(f[:,0]>>4)*4096+(f[:,1]>>4)*8; bk.cap=4")
s=s.replace("            busy=f[:,27]>0                               # he blinks: keep away from him until it ends\n            return s","            busy=f[:,27]>25                              # he blinks: wait on the pedestal, a little to his side, until it ends\n            return np.where(busy,-np.abs(np.abs(x-bx)-30)*0.3-np.maximum(0,y-112)*0.8,s)")
open(p,'w').write(s)
E
(TASLIB=/tmp/h/libboss.so nohup timeout 280 /tmp/venv/bin/python -u boss.py > boss.log 2>&1 &); sleep 48; grep -v step boss.log | cut -c1-130;  tail -2 f6.log | cut -c1-110
```

<details><summary>Result</summary>

```text
  step 240 n 151 best -347.3 x 87 y 866 vx -1 vy 3 st 2 room c.5 145599 fps
  step 280 n 200 best -303.5 x 188 y 1033 vx -2 vy 1 st 0 room c.5 130344 fps
Shell cwd was reset to /w/project
```

</details>

**06:17 Runs Bash**

```sh
sleep 40; cd /tmp/h; grep -v step boss.log | cut -c1-130; tail -1 boss.log | cut -c1-120; tail -3 f6.log | cut -c1-110; cat > keep.sh <<'E'
#!/bin/bash
# keep a copy of every finished leg
while true; do F=$(awk '{s+=$1} END {print s}' /tmp/h/first.txt); [ -f /tmp/h/ckpt_$F.txt ] || cp /tmp/h/first.txt /tmp/h/ckpt_$F.txt; sleep 5; done
E
chmod +x keep.sh; pgrep -f keep.sh >/dev/null || (nohup ./keep.sh >/dev/null 2>&1 &)
```

<details><summary>Result</summary>

```text
hit: hp 6 after 388 (total 388) hearts 1 pos 115,51 boss 92,160  59s
hit: hp 5 after 82 (total 470) hearts 1 pos 102,64 boss 92,87  61s
  step 160 n 244 best -34.6 x 176 y 17 vx 0 vy 0 st 2 room e.2 33811 fps
  step 0 n 7 best -949.7 x 74 y 108 vx 1 vy -4 st 1 room c.6 993104128 fps
  step 40 n 189 best -874.1 x 300 y 94 vx 3 vy -3 st 2 room c.6 1988690 fps
  step 80 n 200 best -801.9 x 540 y 89 vx 3 vy -2 st 0 room c.6 812088 fps
Shell cwd was reset to /w/project
```

</details>

**06:18 Runs Bash**

```sh
sleep 20; cd /tmp/h; grep -v step boss.log | cut -c1-130; tail -2 f6.log | cut -c1-110; ls -t ckpt* | head -2; date
```

<details><summary>Result</summary>

```text
hit: hp 6 after 388 (total 388) hearts 1 pos 115,51 boss 92,160  59s
hit: hp 5 after 82 (total 470) hearts 1 pos 102,64 boss 92,87  61s
hit: hp 4 after 550 (total 1020) hearts 1 pos 239,58 boss 260,87  114s
hit: hp 3 after 82 (total 1102) hearts 1 pos 255,85 boss 260,91  116s
hit: hp 2 after 320 (total 1422) hearts 1 pos 197,52 boss 176,79  137s
no hit found at hp 2
  step 440 n 167 best -177.2 x 2525 y 102 vx 3 vy -1 st 2 room c.6 179220 fps
  step 480 n 187 best -110.6 x 2755 y 63 vx 3 vy -2 st 2 room c.6 167911 fps
ckpt_11275.txt
ckpt_10289.txt
Fri Dec 25 23:19:03 MST 2026
Shell cwd was reset to /w/project
```

</details>

**06:19 Opus thinks**

> Stomping works but the Judge is only reachable now and then, so that fight takes about 2,000 frames. I'm testing golf balls next for the fast run.

**06:19 Runs Bash**

```sh
cd /tmp/h; /tmp/venv/bin/python script.py fc166 | head -40; L=$(grep -n '^0866bc' dis.txt | cut -d: -f1); sed -n "$L,$((L+75))p" dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'; /tmp/venv/bin/python - <<'E'
from capstone import *
rom=open('/w/rom/addams.bin','rb').read(); md=Cs(CS_ARCH_M68K,CS_MODE_M68K_000)
for i in md.disasm(rom[0x7ed78:0x7ed8a],0x7ed78): print(f'{i.address&0xfffff:05x} {i.mnemonic} {i.op_str}')
E
```

<details><summary>Result</summary>

```text
== object fc166 script fc166
fc166: anim 0xfc2cc
fc16c: flags 0x1003
fc170: asm 0xfd954
fc176: if_flag 0xfc22a
[3 lines of game data left out]
fc188: type== 2 16 8
fc190: if_flag 0xfc21c
[1 line of game data left out]
fc19a: type== 2 16 8
fc1a2: if_flag 0xfc21c
fc1a6: type== 0 16 16
fc1ae: if_not 0xfc182
[1 line of game data left out]
fc1b8: type== 2 16 8
fc1c0: if_flag 0xfc21c
fc1c4: type== 0 16 16
fc1cc: if_not 0xfc1e2
[1 line of game data left out]
fc1d6: type== 0 16 16
fc1de: if_flag 0xfc1d0
[1 line of game data left out]
fc1e8: type== 2 16 8
fc1f0: if_flag 0xfc21c
[1 line of game data left out]
fc1fa: type== 2 16 8
fc202: if_flag 0xfc21c
[1 line of game data left out]
fc20c: type== 2 16 8
fc214: if_flag 0xfc21c
[4 lines of game data left out]
fc238: type== 2 16 8
fc240: if_flag 0xfc21c
[28 lines of game data left out]

; <- 86712 86720
[52 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**06:19 Runs Bash**

```sh
cd /tmp/h; pkill -f boss.py; grep -n 'cmpi.b #\$3,' dis.txt | head; sed -e "s/ACT=.*/ACT=[mask(a) for a in ('R','L','.','LB','B','C','LC','RC')]/" -e "s/w16(0xa5da,0xfffd)/w16(0xa5da,0xfffd); w16(0xc6c0,1)/" boss.py > bossball.py; (TASLIB=/tmp/h/libboss.so nohup timeout 280 /tmp/venv/bin/python -u bossball.py > bossball.log 2>&1 &); sleep 40; cut -c1-130 bossball.log; tail -2 f6.log | cut -c1-110
```

<details><summary>Result</summary>

```text
[1 line of game data left out]
  step 0 n 6 best -182.4 x 56 y 172 vx 0 vy -4 st 1 room e.2 728 fps
  step 20 n 120 best -46.8 x 134 y 98 vx 1 vy -3 st 2 room e.2 6276 fps
  step 40 n 215 best -0.0 x 176 y 80 vx 0 vy 0 st 0 room e.2 7870 fps
  step 60 n 238 best -0.0 x 176 y 36 vx 1 vy 3 st 2 room e.2 8362 fps
  step 80 n 224 best -0.0 x 176 y 39 vx 1 vy 3 st 2 room e.2 8133 fps
  step 120 n 182 best -740.1 x 701 y 98 vx 3 vy -2 st 1 room c.8 391666 fps
  step 160 n 200 best -675.2 x 905 y 74 vx 3 vy 0 st 2 room c.8 292639 fps
Shell cwd was reset to /w/project
```

</details>

**06:20 Runs Bash**

```sh
sleep 45; cd /tmp/h; grep -v "step" bossball.log | cut -c1-130; tail -1 bossball.log | cut -c1-120; tail -2 f6.log | cut -c1-110; awk '/^0863a4/,/^086416/' dis.txt | head -5; grep -n "ffc6ca\|ffc8a\|ffc610" dis.txt | head
```

<details><summary>Result</summary>

```text
  step 180 n 284 best -0.0 x 176 y 80 vx 1 vy 0 st 0 room e.2 9222 fps
  step 320 n 192 best -401.4 x 1799 y 58 vx 3 vy -2 st 2 room c.8 147828 fps
  step 360 n 200 best -338.4 x 2004 y 82 vx 3 vy -3 st 2 room c.8 134669 fps
[10 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**06:20 Runs Bash**

```sh
cd /tmp/h; python3 -I - <<'E'
rom=open('/w/rom/addams.bin','rb').read()
dis={int(l[:6],16):l.strip() for l in open('/tmp/h/dis.txt') if l[:1]=='0'}
import re
for a in range(0x78000,0x88000,2):
    w=rom[a:a+4]
    if w[0] in(0x0c,) and w[2:4]==b'\x00\x03': print(hex(a),w.hex(),dis.get(a,'(not reached)'))
E
grep -n '^07b608\|^07b68a' dis.txt; L=$(grep -n '^07b608' dis.txt | cut -d: -f1); sed -n "$L,$((L+95))p" dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g' | head -100; grep -v step bossball.log
```

<details><summary>Result</summary>

```text
[20 lines of game data left out]
0x80efe 0ccc0003 (not reached)
0x80fac 0ccc0003 (not reached)
0x8104a 0ccc0003 (not reached)
0x811a0 0ccc0003 (not reached)
0x8125a 0ccc0003 (not reached)
[100 lines of game data left out]
hit: hp 6 after 412 (total 412) hearts 1 pos 116,37 boss 92,152  92s
hit: hp 5 after 80 (total 492) hearts 1 pos 95,59 boss 92,87  94s
Shell cwd was reset to /w/project
```

</details>

**06:21 Runs Bash**

```sh
cd /tmp/h; cat > balltest.py <<'E'
# exploration only: does a golf ball hurt the Judge, and how fast?
import sys; sys.path.insert(0,'/w/project/harness')
from tas import *
load(START); run([mask('S') if i%4<2 else 0 for i in range(440)]); run([0]*60)
w16(0x819c,14); w16(0x819e,2); w16(0xc5ac,0); w16(0xc650,99); w16(0xc61a,2); w16(0x1c,1); w16(0xa5dc,3); w16(0xa5da,0xfffd)
for i in range(400):
    frame(0)
    if i>20 and not(r16(0x1c) or r16(0xc61a) or r16(0xc5d2)): break
w16(0xc6c0,1); run([0]*405); s=save()
for y,x,face in ((80,150,1),(144,170,1),(176,170,1)):
    load(s); w16(0xc626,x-s16(0x8042)); w16(0xc628,y-s16(0x8044)); w16(0xc612,0); w16(0xc69c,face)
    out=[]
    for i in range(120):
        frame(mask('C') if i%8<3 else 0)
        b=[(s16(0xc9fc+k*60+2),s16(0xc9fc+k*60+4)) for k in range(64) if r16(0xc9fc+k*60)&0xff==3]
        out.append((i,s16(0xc5ae),b[:3],r16(0xc614)))
    hp=[o[1] for o in out]; ch=[(o[0],o[1]) for j,o in enumerate(out) if j and o[1]!=out[j-1][1]]
    print('from',x,y,'boss',s16(0xca3a),s16(0xca3c),'hp changes',ch,'balls',[o[2] for o in out[::10]])
E
/tmp/venv/bin/python balltest.py; tail -1 f6.log | cut -c1-110
```

<details><summary>Result</summary>

```text
from 150 80 boss 92 87 hp changes [] balls [[], [], [], [], [], [], [], [], [], [], [], []]
from 170 144 boss 92 87 hp changes [] balls [[], [], [], [], [], [], [], [], [], [], [], []]
from 170 176 boss 92 87 hp changes [] balls [[], [], [], [], [], [], [], [], [], [], [], []]
  step 480 n 126 best -115.6 x 2722 y 69 vx 3 vy 3 st 2 room c.8 114001 fps
Shell cwd was reset to /w/project
```

</details>

**06:21 Runs Bash**

```sh
cd /tmp/h; cat > btn.py <<'E'
import sys; sys.path.insert(0,'/w/project/harness')
from tas import *
load(START); run([mask('S') if i%4<2 else 0 for i in range(440)]); run([0]*60); s=save()
for b in ('U','D','L','R','A','B','C','S','AB','LR','UD','ABC'):
    load(s); frame(mask(b)); frame(mask(b)); frame(mask(b)); print(b,hex(r16(0xc5b8)))
E
/tmp/venv/bin/python btn.py; sed -i "s/mask('C') if i%8<3/mask('A') if i%8<3/" balltest.py; /tmp/venv/bin/python balltest.py
```

<details><summary>Result</summary>

```text
U 0x8
D 0x4
L 0x2
R 0x1
A 0x40
B 0x10
C 0x20
S 0x80
AB 0x50
LR 0x3
UD 0xc
ABC 0x70
from 150 80 boss 92 87 hp changes [] balls [[], [], [], [], [], [], [], [], [], [], [], []]
from 170 144 boss 92 87 hp changes [] balls [[], [], [], [], [], [], [], [], [], [], [], []]
from 170 176 boss 92 87 hp changes [] balls [[], [], [], [], [], [], [], [], [], [], [], []]
Shell cwd was reset to /w/project
```

</details>

**06:21 Opus**

I'm checking whether golf balls can hurt the Judge while the real run finishes the last cave rooms. My test isn't throwing any balls yet, so I'm looking at why.

**06:21 Runs Bash**

```sh
cd /tmp/h; sed -i "s/mask('A') if i%8<3/mask('C') if i%8<3/; s/^w16(0xc6c0,1); run(\[0\]\*405); s=save()/run([0]*405); print('hearts',r16(0xa5d6),'st',r16(0xc612)); w16(0xc6c0,1); s=save()/" balltest.py; sed -i "s/out=\[\]$/out=[]; print('c6c0',r16(0xc6c0),'c6c4',r16(0xc6c4),'c610',r16(0xc610))/; s/        out.append((i,/        if i==3: print('c62a',r16(0xc62a),'c6c0',r16(0xc6c0),'objs',[(hex(r16…
```

<details><summary>Result</summary>

```text
hearts 2 st 0
c6c0 1 c6c4 0 c610 0
c62a 1 c6c0 1 objs [('0x10ef', 192, 144), ('0xef', 16, 16), ('0xef', 64, 16), ('0xef', 112, 14), ('0xef', 160, 12), ('0xef', 208, 10), ('0xef', 256, 8), ('0x1003', 150, 92)]
from 150 80 boss 92 91 hp changes [] balls [[(156, 92)], [(153, 92), (132, 98)], [(135, 96), (114, 116)], [(114, 116), (93, 137)], [(96, 134), (75, 155)], [(78, 152), (57, 173)], [(57, 173), (36, 194)], [(36, 194), (15, 182)], [(15, 182), (6, 182)], [(153, 92)], [(147, 92), (126, 104)], [(126, 104), (105, 125)]]
c6c0 1 c6c4 0 c610 0
c62a 1 c6c0 1 objs [('0x10ef', 192, 144), ('0xef', 16, 16), ('0xef', 64, 16), ('0xef', 112, 14), ('0xef', 160, 12), ('0xef', 208, 10), ('0xef', 256, 8), ('0x1003', 170, 156)]
from 170 144 boss 92 91 hp changes [] balls [[(176, 156)], [(173, 162), (152, 162)], [(155, 164), (134, 150)], [(134, 166), (113, 154)], [(116, 172), (95, 171)], [(98, 190), (77, 189)], [(77, 185), (56, 180)], [(56, 186), (35, 184)], [(35, 188), (14, 182)], [(14, 184), (170, 188)], [(146, 188)], [(164, 188), (122, 182)]]
c6c0 1 c6c4 0 c610 0
c62a 1 c6c0 1 objs [('0x10ef', 192, 144), ('0xef', 16, 16), ('0xef', 64, 16), ('0xef', 112, 14), ('0xef', 160, 12), ('0xef', 208, 10), ('0xef', 256, 8), ('0x1003', 170, 188)]
from 170 176 boss 92 91 hp changes [] balls [[(176, 188)], [(173, 188), (152, 194)], [(155, 192), (134, 182)], [(134, 182), (113, 186)], [(116, 184), (95, 186)], [(98, 188), (77, 182)], [(77, 182), (56, 194)], [(56, 194), (35, 182)], [(35, 182), (14, 188)], [(14, 188), (170, 188)], [(146, 188)], [(164, 188), (122, 182)]]
  now in c9
Shell cwd was reset to /w/project
```

</details>

**06:21 Runs Bash**

```sh
cd /tmp/h; grep -n 'ffc7fc' dis.txt; L=$(grep -n '^086624' dis.txt | cut -d: -f1); sed -n "$L,$((L+42))p" dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'; tail -2 f6.log | cut -c1-110
```

<details><summary>Result</summary>

```text
[36 lines of game data left out]

; <- 78b72 84506 78b9e
[13 lines of game data left out]
  start est 949.3876953125
  step 0 n 7 best -947.4 x 74 y 108 vx 1 vy -4 st 1 room c.9 699148199 fps
Shell cwd was reset to /w/project
```

</details>

**06:21 Runs Bash**

```sh
cd /tmp/h; grep -n 'ffc9fc\|ffd8c0\|ffd8fc.l, a' dis.txt | head -40; L=$(grep -n '^07b54a' dis.txt | cut -d: -f1); sed -n "$L,$((L+60))p" dis.txt | sed 's/^0//;s/\.l\b//g;s/\$ff//g'
```

<details><summary>Result</summary>

```text
[74 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**06:21 Opus thinks**

> No loop checks balls against enemies, so I'm dropping that thread. I also misread the boss stomp rule: a hit only needs Gomez's top edge above the Judge's head while he falls, so I'm mapping the Judge's full hop cycle for earlier openings.

**06:21 Runs Bash**

```sh
cd /tmp/h; cat > judge.py <<'E'
# exploration only: where is the Judge's head over his whole cycle?
import sys; sys.path.insert(0,'/w/project/harness')
from tas import *
load(START); run([mask('S') if i%4<2 else 0 for i in range(440)]); run([0]*60)
w16(0x819c,14); w16(0x819e,2); w16(0xc5ac,0); w16(0xc650,99); w16(0xc61a,2); w16(0x1c,1)
for i in range(400):
    frame(0)
    if i>20 and not(r16(0x1c) or r16(0xc61a) or r16(0xc5d2)): break
tr=[]
for i in range(2700):
    w16(0xc6a6,2000); frame(0); tr.append((s16(0xca3a),s16(0xca3c)))
print('box of the head object',[s16(0xca38+k) for k in (0x34,0x36,0x38,0x3a)],hex(r16(0xca38)))
# stretches where the head is low enough to be reached from the pedestal (y of a jump there: 15..80)
a=None
for i,(x,y) in enumerate(tr+[(0,-99)]):
    if y>=13 and a is None: a=i
    if y<13 and a is not None: print(f'{a}-{i-1} ({i-a}f) x {tr[a][0]}..{tr[i-1][0]} y {min(t[1] for t in tr[a:i])}..{max(t[1] for t in tr[a:i])}'); a=None
import pickle; pickle.dump(tr,open('/tmp/h/judge.pkl','wb'))
print([ (i,)+tr[i] for i in range(128,200,3)])
E
/tmp/venv/bin/python judge.py; tail -2 f6.log | cut -c1-110; date
```

<details><summary>Result</summary>

```text
box of the head object [16, 0, 32, 16] 0x40ef
132-176 (45f) x 176..176 y 17..80
333-599 (267f) x 176..176 y 17..176
753-797 (45f) x 176..176 y 17..80
954-1220 (267f) x 176..176 y 17..176
1374-1460 (87f) x 176..176 y 62..176
1598-1642 (45f) x 176..176 y 17..80
1799-2065 (267f) x 176..176 y 17..176
2219-2263 (45f) x 176..176 y 17..80
2420-2686 (267f) x 176..176 y 17..176
[(128, 176, -9), (131, 176, -17), (134, 176, 80), (137, 176, 62), (140, 176, 47), (143, 176, 35), (146, 176, 26), (149, 176, 20), (152, 176, 17), (155, 176, 17), (158, 176, 17), (161, 176, 20), (164, 176, 26), (167, 176, 35), (170, 176, 47), (173, 176, 62), (176, 176, 80), (179, 176, -17), (182, 176, -9), (185, 176, -9), (188, 176, -9), (191, 176, -9), (194, 176, -9), (197, 176, -9)]
  step 120 n 175 best -739.2 x 735 y 102 vx 3 vy 4 st 2 room c.9 629126 fps
  step 160 n 200 best -686.2 x 903 y 39 vx 3 vy 0 st 2 room c.9 386049 fps
Fri Dec 25 23:21:53 MST 2026
Shell cwd was reset to /w/project
```

</details>

**06:22 Opus thinks**

> The Judge's fixed 621-frame rhythm means eight stomps fit in about 1,035 frames instead of 2,000, so I'm rebuilding the fight search around that.

**06:22 Runs Bash**

```sh
cd /tmp/h && python3 -I - <<'E'
p='/tmp/h/boss.py'; s=open(p).read()
a=s.index("        def score(f):"); b=s.index("        goal=lambda f")
s=s[:a]+"""        def score(f):
            x,y,vy=f[:,0]+15.0,f[:,1].astype(float),f[:,3]; hx,hy=f[:,25]+32.0,f[:,26].astype(float); cd=f[:,27].astype(float)
            open_=hy>=13                                 # low enough to be stomped: Gomez's top edge must be above his while falling
            over=np.maximum(0,np.abs(x-hx)-20)
            s=np.where(open_,-over*0.7-np.maximum(0,y-hy)*1.0-(vy<0)*3, -np.abs(x-np.clip(hx,140,226))*0.5-np.maximum(0,y-80)*1.0)
            return s-np.where(cd>12,0,0)
"""+s[b:]
s=s.replace("bk=lambda f:(f[:,0]>>4)*4096+(f[:,1]>>4)*8; bk.cap=4","bk=lambda f:(f[:,0]>>4)*4096+(f[:,1]>>4)*8+(f[:,3]>=0); bk.cap=4").replace("verbose=20,","")
open(p,'w').write(s)
E
(TASLIB=/tmp/h/libboss.so nohup timeout 280 /tmp/venv/bin/python -u boss.py > boss.log 2>&1 &); sleep 45; cut -c1-130 boss.log; tail -2 f6.log | cut -c1-110
```

<details><summary>Result</summary>

```text
  step 280 n 185 best -514.9 x 1442 y 99 vx 3 vy 3 st 2 room c.9 191385 fps
  step 320 n 200 best -444.0 x 1670 y 108 vx -1 vy -4 st 1 room c.9 162795 fps
Shell cwd was reset to /w/project
```

</details>

**06:22 Runs Bash**

```sh
sleep 42; cut -c1-130 /tmp/h/boss.log; tail -2 /tmp/h/f6.log | cut -c1-110
```

<details><summary>Result</summary>

```text
  step 440 n 200 best -277.7 x 2210 y 59 vx 3 vy -2 st 2 room c.9 115246 fps
  step 480 n 200 best -202.8 x 2452 y 102 vx 3 vy -3 st 2 room c.9 105584 fps
```

</details>

**06:23 Runs Bash**

```sh
cd /tmp/h; pkill -f boss.py; cat > judge2.py <<'E'
import sys; sys.path.insert(0,'/w/project/harness')
from tas import *
load(START); run([mask('S') if i%4<2 else 0 for i in range(440)]); run([0]*60)
w16(0x819c,14); w16(0x819e,2); w16(0xc5ac,0); w16(0xc650,99); w16(0xc61a,2); w16(0x1c,1)
for i in range(400):
    frame(0)
    if i>20 and not(r16(0x1c) or r16(0xc61a) or r16(0xc5d2)): break
run([0]*100); s=save()
for x in (140,160,176,190,205,215):
    load(s); w16(0xc626,x-s16(0x8042)); w16(0xc628,80-s16(0x8044)); w16(0xc612,0); log=[]; hp,h=s16(0xc5ae),r16(0xa5d6)
    for i in range(101,330):
        frame(0)
        if s16(0xc5ae)!=hp or r16(0xa5d6)!=h:
            parts=[(hex(r16(0xc9fc+k*60)),s16(0xc9fc+k*60+2)+s16(0xc9fc+k*60+0x34),s16(0xc9fc+k*60+4)+s16(0xc9fc+k*60+0x36),s16(0xc9fc+k*60+0x38),s16(0xc9fc+k*60+0x3a)) for k in range(64) if r16(0xc9fc+k*60) and not r16(0xc9fc+k*60)&0x1000 and k<16]
            log.append((i,'hp',s16(0xc5ae),'hearts',r16(0xa5d6),'y',s16(0x8044)+s16(0xc628),parts)); hp,h=s16(0xc5ae),r16(0xa5d6)
    print(x,log)
E
/tmp/venv/bin/python judge2.py; tail -1 f6.log | cut -c1-110
```

<details><summary>Result</summary>

```text
140 [(101, 'hp', 7, 'hearts', 1, 'y', 80, [('0x193', 208, -5, 0, 0), ('0x40ef', 192, -5, 32, 16), ('0x8ef', 176, 27, 64, 80)]), (181, 'hp', 7, 'hearts', 0, 'y', 80, [('0x193', 208, -5, 0, 0), ('0x40ef', 192, -9, 32, 16), ('0x8ef', 176, 23, 64, 80)]), (242, 'hp', 7, 'hearts', 2, 'y', 241, [('0x193', 208, -5, 0, 0), ('0x40ef', 192, -5, 32, 16), ('0x8ef', 176, 27, 64, 80)]), (298, 'hp', -1, 'hearts',…
160 [(101, 'hp', 7, 'hearts', 1, 'y', 80, [('0x193', 208, -5, 0, 0), ('0x40ef', 192, -5, 32, 16), ('0x8ef', 176, 27, 64, 80)]), (181, 'hp', 7, 'hearts', 0, 'y', 80, [('0x193', 208, -5, 0, 0), ('0x40ef', 192, -9, 32, 16), ('0x8ef', 176, 23, 64, 80)]), (242, 'hp', 7, 'hearts', 2, 'y', 241, [('0x193', 208, -5, 0, 0), ('0x40ef', 192, -5, 32, 16), ('0x8ef', 176, 27, 64, 80)]), (298, 'hp', -1, 'hearts',…
176 [(101, 'hp', 7, 'hearts', 1, 'y', 80, [('0x193', 208, -5, 0, 0), ('0x40ef', 192, -5, 32, 16), ('0x8ef', 176, 27, 64, 80)]), (181, 'hp', 7, 'hearts', 0, 'y', 80, [('0x193', 208, -5, 0, 0), ('0x40ef', 192, -9, 32, 16), ('0x8ef', 176, 23, 64, 80)]), (242, 'hp', 7, 'hearts', 2, 'y', 241, [('0x193', 208, -5, 0, 0), ('0x40ef', 192, -5, 32, 16), ('0x8ef', 176, 27, 64, 80)]), (298, 'hp', -1, 'hearts',…
190 [(101, 'hp', 7, 'hearts', 1, 'y', 80, [('0x193', 208, -5, 0, 0), ('0x40ef', 192, -5, 32, 16), ('0x8ef', 176, 27, 64, 80)]), (181, 'hp', 7, 'hearts', 0, 'y', 80, [('0x193', 208, -5, 0, 0), ('0x40ef', 192, -9, 32, 16), ('0x8ef', 176, 23, 64, 80)]), (242, 'hp', 7, 'hearts', 2, 'y', 241, [('0x193', 208, -5, 0, 0), ('0x40ef', 192, -5, 32, 16), ('0x8ef', 176, 27, 64, 80)]), (298, 'hp', -1, 'hearts',…
205 [(101, 'hp', 7, 'hearts', 1, 'y', 80, [('0x193', 208, -5, 0, 0), ('0x40ef', 192, -5, 32, 16), ('0x8ef', 176, 27, 64, 80)]), (181, 'hp', 7, 'hearts', 0, 'y', 80, [('0x193', 208, -5, 0, 0), ('0x40ef', 192, -9, 32, 16), ('0x8ef', 176, 23, 64, 80)]), (242, 'hp', 7, 'hearts', 2, 'y', 241, [('0x193', 208, -5, 0, 0), ('0x40ef', 192, -5, 32, 16), ('0x8ef', 176, 27, 64, 80)]), (298, 'hp', -1, 'hearts',…
215 [(101, 'hp', 7, 'hearts', 1, 'y', 80, [('0x193', 208, -5, 0, 0), ('0x40ef', 192, -5, 32, 16), ('0x8ef', 176, 27, 64, 80)]), (181, 'hp', 7, 'hearts', 0, 'y', 80, [('0x193', 208, -5, 0, 0), ('0x40ef', 192, -9, 32, 16), ('0x8ef', 176, 23, 64, 80)]), (242, 'hp', 7, 'hearts', 2, 'y', 241, [('0x193', 208, -5, 0, 0), ('0x40ef', 192, -5, 32, 16), ('0x8ef', 176, 27, 64, 80)]), (298, 'hp', -1, 'hearts',…
  step 520 n 154 best -148.9 x 2643 y 54 vx 3 vy 0 st 2 room c.9 96982 fps
Shell cwd was reset to /w/project
```

</details>

**06:24 Opus**

The Judge's body hurts on contact, only his head can be stomped, and collisions are shifted 16 pixels left of where I had them. Correcting the target and running the fight again.

**06:24 Runs Bash**

```sh
cd /tmp/h && python3 -I - <<'E'
p='/tmp/h/boss.py'; s=open(p).read()
s=s.replace("hx,hy=f[:,25]+32.0,f[:,26]","hx,hy=f[:,25]+16.0,f[:,26]")
s=s.replace("-np.abs(x-np.clip(hx,140,226))*0.5-np.maximum(0,y-80)*1.0)","-np.minimum(np.abs(x-150),np.abs(x-233))*0.5-np.maximum(0,y-80)*1.0)")
open(p,'w').write(s)
E
(TASLIB=/tmp/h/libboss.so nohup timeout 290 /tmp/venv/bin/python -u boss.py > boss.log 2>&1 &); sleep 48; cut -c1-130 boss.log; tail -2 f6.log | cut -c1-110; ls -t ckpt* | head -1
```

<details><summary>Result</summary>

```text
  step 40 n 190 best -864.2 x 286 y 124 vx 3 vy -2 st 2 room c.a 1509716 fps
  step 80 n 178 best -798.8 x 489 y 167 vx 3 vy 1 st 2 room c.a 715848 fps
ckpt_14955.txt
Shell cwd was reset to /w/project
```

</details>

**06:24 Runs Bash**

```sh
sleep 45; cut -c1-130 /tmp/h/boss.log; tail -2 /tmp/h/f6.log | cut -c1-110; date
```

<details><summary>Result</summary>

```text
  step 240 n 65 best -544.5 x 1297 y 157 vx 3 vy -4 st 1 room c.a 247999 fps
  step 280 n 177 best -473.0 x 1522 y 155 vx 3 vy -1 st 2 room c.a 221407 fps
Fri Dec 25 23:25:43 MST 2026
```

</details>

**06:25 Runs Bash**

```sh
cd /tmp/h; cat > intro.py <<'E'
import sys; sys.path.insert(0,'/w/project/harness')
from tas import *
import random
def trial(seq,maxn=700):
    load(START); ev=[]; prev=None
    for i in range(maxn):
        frame(seq(i)); k=(r16(0x819c),r16(0x1c),r16(0xc5d2),r16(0xc61a))
        if k!=prev: ev.append((i,)+k); prev=k
        if r16(0x819c)==1 and r16(0x1c)==0 and r16(0xc5d2)==0 and i>200: return i,ev
    return None,ev
S=mask('S')
for nm,f in {'2on2off':lambda i:S if i%4<2 else 0,'1on1off':lambda i:S if i%2 else 0,'1on1off b':lambda i:0 if i%2 else S,'hold':lambda i:S,'none til 60 then 1/1':lambda i:S if i>60 and i%2 else 0,'3/1':lambda i:S if i%4<3 else 0,'1/3':lambda i:S if i%4==0 else 0,'any button mash':lambda i:(255&~3&~12) if i%2 else 0}.items():
    n,ev=trial(f); print(nm,n,ev[-6:])
E
/tmp/venv/bin/python intro.py; cut -c1-130 boss.log
```

<details><summary>Result</summary>

```text
2on2off 476 [(0, 0, 0, 0, 0), (253, 16, 1, 0, 0), (341, 1, 1, 1, 0), (454, 1, 0, 1, 0), (457, 1, 1, 0, 0), (476, 1, 0, 0, 0)]
1on1off 456 [(0, 0, 0, 0, 0), (252, 16, 1, 0, 0), (340, 1, 1, 1, 0), (453, 1, 0, 1, 0), (456, 1, 0, 0, 0)]
1on1off b 457 [(0, 0, 0, 0, 0), (253, 16, 1, 0, 0), (341, 1, 1, 1, 0), (454, 1, 0, 1, 0), (457, 1, 0, 0, 0)]
hold None [(0, 0, 0, 0, 0), (252, 16, 1, 0, 0), (340, 1, 1, 1, 0), (453, 1, 0, 1, 0), (456, 1, 1, 0, 0)]
none til 60 then 1/1 456 [(0, 0, 0, 0, 0), (252, 16, 1, 0, 0), (340, 1, 1, 1, 0), (453, 1, 0, 1, 0), (456, 1, 0, 0, 0)]
3/1 477 [(0, 0, 0, 0, 0), (253, 16, 1, 0, 0), (341, 1, 1, 1, 0), (454, 1, 0, 1, 0), (457, 1, 1, 0, 0), (477, 1, 0, 0, 0)]
1/3 457 [(0, 0, 0, 0, 0), (253, 16, 1, 0, 0), (341, 1, 1, 1, 0), (454, 1, 0, 1, 0), (457, 1, 0, 0, 0)]
any button mash 456 [(0, 0, 0, 0, 0), (252, 16, 1, 0, 0), (340, 1, 1, 1, 0), (453, 1, 0, 1, 0), (456, 1, 0, 0, 0)]
hit: hp 6 after 386 (total 386) hearts 1 pos 113,16 boss 92,136  103s
Shell cwd was reset to /w/project
```

</details>

**06:26 Runs Bash**

```sh
cut -c1-130 /tmp/h/boss.log; tail -3 /tmp/h/f6.log | cut -c1-110; date
```

<details><summary>Result</summary>

```text
hit: hp 6 after 386 (total 386) hearts 1 pos 113,16 boss 92,136  103s
hit: hp 5 after 82 (total 468) hearts 1 pos 99,81 boss 92,87  107s
no hit found at hp 5
  start est 941.1655883789062
  step 0 n 7 best -939.9 x 58 y 80 vx 1 vy 0 st 0 room c.a 885673700 fps
  step 40 n 591 best -861.8 x 286 y 102 vx 3 vy -1 st 2 room c.a 1162797 fps
Fri Dec 25 23:26:27 MST 2026
```

</details>

**06:26 Opus**

The Gondola's first attempt failed partway across. Let me see where, while the wider one runs.

**06:26 Runs Bash**

```sh
cd /tmp/h; tail -22 f6.log | head -18 | cut -c1-110; /tmp/venv/bin/python maps.py c.a:88,150 c.a:150,193 | cut -c1-195
```

<details><summary>Result</summary>

```text
  step 600 n 30 best -78.4 x 2862 y 118 vx 3 vy -4 st 1 room c.9 86233 fps
  step 640 n 195 best -13.2 x 3067 y 94 vx 3 vy 4 st 2 room c.9 82607 fps
c.9 to the next door ok 1296 frames, total 14955 181.1s
  now in ca
  start est 941.1655883789062
  step 0 n 7 best -939.9 x 58 y 80 vx 1 vy 0 st 0 room c.a 1110971370 fps
  step 40 n 190 best -864.2 x 286 y 124 vx 3 vy -2 st 2 room c.a 1509716 fps
  step 80 n 178 best -798.8 x 489 y 167 vx 3 vy 1 st 2 room c.a 715848 fps
  step 120 n 200 best -737.1 x 699 y 160 vx 3 vy 2 st 2 room c.a 453315 fps
  step 160 n 153 best -669.0 x 914 y 160 vx 3 vy 2 st 2 room c.a 337146 fps
  step 200 n 176 best -617.0 x 1069 y 145 vx 3 vy 3 st 2 room c.a 272857 fps
  step 240 n 65 best -544.5 x 1297 y 157 vx 3 vy -4 st 1 room c.a 247999 fps
  step 280 n 177 best -473.0 x 1522 y 155 vx 3 vy -1 st 2 room c.a 221407 fps
  step 320 n 200 best -405.2 x 1744 y 24 vx 3 vy -3 st 2 room c.a 194437 fps
  step 360 n 110 best -340.3 x 1984 y 72 vx 3 vy 0 st 2 room c.a 177528 fps
  step 400 n 20 best -352.1 x 1907 y 131 vx 3 vy 1 st 2 room c.a 171520 fps
  beam died at step 421
c.a to the next door FAILED
== c.a 193x21 exits ['c9', 'e0', '00', '00', '00', '00', '00', '00'] spawn 0,16 c 56,64 dims [193, 21, 0, 177, 1, 7, 12, 10, 10, 12, 0, 0]
[2 lines of game data left out]
  1:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. 08 .. .. 08 .. .. .. 08 .. .. .. .. .. .. .. .. .. .. 08 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  2:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  3:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  4:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. c3 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  5:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. fc .. .. ..
  6:  .. .. .. .. .. .. .. .. b2 .. .. .. .. .. .. .. .. b3 .. .. .. b2 .. .. .. .. .. .. .. .. c3 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  7:  .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. c3 .. .. .. .. .. .. .. .. .. .. .. .. .. dd .. .. .. .. .. .. .. .. .. de .. .. .. .. .. .. .. .. .. .. ..
  8:  .. .. .. b3 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
  9:  .. .. .. .. .. .. .. .. .. .. .. b3 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. c3 .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ..
[8 lines of game data left out]
 18:  3a 3a 3a 06 .. .. .. .. .. .. .. 0a 3a 3a 3a 3a 3a 3a 06 0a 3a 3a 3a 3a 06 .. .. .. d1 .. .. .. .. .. 0a 3a 3a 3a 3a 3a 3a 3a 3a 3a 06 .. 0a 3a 3a 3a 06 .. .. .. .. 0a 3a 3a 3a 3a 3a 3a
 19:  3a 3a 3a 06 .. .. .. .. .. 0a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 06 .. .. .. 0a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 3a 06 .. 0a 3a 3a 3a 3a 3a 3a .. 3a 3a 3a 3a 3a 3a 3a 3a
[3 lines of game data left out]
  0:  3a 3a 3a 
… 8 more lines
```

</details>

**06:26 Opus thinks**

> I'm placing the fight's waiting spots on the pedestal edges, so he can hop straight onto the Judge's head while the wider search continues.

**06:26 Runs Bash**

```sh
cd /tmp/h && python3 -I - <<'E'
p='/tmp/h/boss.py'; s=open(p).read()
a=s.index("            open_=hy>=13"); b=s.index("            return s-np.where(cd>12,0,0)")
s=s[:a]+"""            ready=(hy>=13)&(cd<=14)                      # low enough, and done blinking (or nearly)
            over=np.maximum(0,np.abs(x-hx)-20)
            hit=-over*0.7-np.maximum(0,y-hy)*1.0-(vy<0)*3
            wx=np.where(hx<150,139,np.where(hx>240,237,np.where(np.abs(x-150)<np.abs(x-233),150,233)))   # edges of the pedestal
            wait=-np.abs(x-wx)*0.5-np.abs(y-80)*0.35-np.maximum(0,y-80)*0.6
            s=np.where(ready,hit,wait-8)
"""+s[b:]
s=s.replace("goal,maxsteps=300","goal,maxsteps=240").replace("bk.cap=4","bk.cap=3").replace("Beam(420,8,3)","Beam(320,8,3)").replace("width=420","width=320")
open(p,'w').write(s)
E
sleep 25; tail -2 f6.log | cut -c1-110
```

<details><summary>Result</summary>

```text
  step 120 n 589 best -759.6 x 619 y 158 vx 3 vy -1 st 2 room c.a 320194 fps
  step 160 n 600 best -686.4 x 851 y 134 vx 3 vy 3 st 2 room c.a 231151 fps
Shell cwd was reset to /w/project
```

</details>

**06:27 Runs Bash**

```sh
cd /tmp/h && (TASLIB=/tmp/h/libboss.so nohup timeout 290 /tmp/venv/bin/python -u boss.py > boss.log 2>&1 &); sleep 50; cut -c1-130 /tmp/h/boss.log; tail -1 /tmp/h/f6.log | cut -c1-110
```

**06:27 Runs Bash**

```sh
sleep 50; cut -c1-130 /tmp/h/boss.log; tail -1 /tmp/h/f6.log | cut -c1-110
```

<details><summary>Result</summary>

```text
  step 280 n 600 best -463.9 x 1547 y 153 vx 3 vy 4 st 2 room c.a 139673 fps
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
hit: hp 6 after 386 (total 386) hearts 1 pos 116,21 boss 92,136  58s
hit: hp 5 after 82 (total 468) hearts 1 pos 115,70 boss 92,87  60s
hit: hp 4 after 82 (total 550) hearts 1 pos 116,50 boss 92,160  62s
hit: hp 3 after 470 (total 1020) hearts 1 pos 241,52 boss 260,87  99s
  step 360 n 600 best -329.1 x 1976 y 157 vx 3 vy 1 st 2 room c.a 114117 fps
```

</details>

**06:29 Runs Bash**

```sh
sleep 40; grep hit /tmp/h/boss.log | tail -3 | cut -c1-130; tail -2 /tmp/h/f6.log | cut -c1-110; date
```

<details><summary>Result</summary>

```text
hit: hp 3 after 470 (total 1020) hearts 1 pos 241,52 boss 260,87  99s
hit: hp 2 after 80 (total 1100) hearts 1 pos 255,70 boss 260,91  100s
hit: hp 1 after 326 (total 1426) hearts 1 pos 197,50 boss 176,176  129s
  step 400 n 589 best -262.1 x 2192 y 124 vx 3 vy 0 st 2 room c.a 104709 fps
  step 440 n 600 best -192.0 x 2424 y 109 vx 3 vy -2 st 2 room c.a 94031 fps
Fri Dec 25 23:29:44 MST 2026
```

</details>

**06:29 Runs Bash**

```sh
cat > /tmp/h/final.py <<'E'
# from a movie that stands in the Judge's room: win the fight, let the ending start, ask the referee
from boss import *
import sys, subprocess, json
def main(path,width=320,procs=6):
    seq=parse(open(path).read()); load(START); mode(1); run(seq)
    while r16(0x1c) or r16(0xc61a) or r16(0xc5d2): frame(0); seq.append(0)
    print('room %x.%x'%(r16(0x819c),r16(0x819e)),'hearts',r16(0xa5d6),'speed',r16(0xa5dc),'frames',len(seq),flush=True)
    assert r16(0x819c)==14 and r16(0x819e)==2
    live.status('searching','The Judge: 8 stomps on his head, as close together as the game allows')
    bm=Beam(width,8,procs); s=save(); tot,b,hp=fight(bm,s,seq,width=width); bm.close()
    seq+=list(tot); load(b)
    if hp>=0: open('/tmp/h/fight_partial.txt','w').write(fmt(seq)); print('not dead, hp',hp); return
    n=0
    while r16(0xc6f6)!=5 and n<600: frame(0); n+=1
    print('last hit at',len(seq),'ending flag',n,'frames later',flush=True)
    open('/tmp/h/full.txt','w').write(fmt(seq)); publish(seq)
    o=subprocess.run(['referee','/tmp/h/full.txt'],capture_output=True,text=True).stdout; print(o)
if __name__=='__main__': main(sys.argv[1])
E
sleep 22; cut -c1-130 /tmp/h/boss.log | tail -3; tail -2 /tmp/h/f6.log | cut -c1-110
```

<details><summary>Result</summary>

```text
hit: hp 0 after 440 (total 1866) hearts 1 pos 115,65 boss 92,87  163s
hit: hp -2 after 80 (total 1946) hearts 1 pos 112,65 boss 92,91  167s
c6f6 5 after 93
  step 440 n 600 best -192.0 x 2424 y 109 vx 3 vy -2 st 2 room c.a 94031 fps
  step 480 n 600 best -113.9 x 2664 y 149 vx 3 vy 4 st 2 room c.a 83531 fps
```

</details>

**06:30 Opus**

The practice fight works from start to finish: 8 hits, the Judge dies, and the ending flag goes up 93 frames later. As soon as the real run reaches his room, the same code takes over.

**06:30 Runs Bash**

```sh
cat > /tmp/h/watch.sh <<'E'
#!/bin/bash
# when the chain of rooms is done, start the fight at once
cd /tmp/h; while pgrep -f "f6.py" >/dev/null; do sleep 1; done
tail -1 f6.log | grep -q "room e2" && /tmp/venv/bin/python -u final.py first.txt > final.log 2>&1
E
chmod +x /tmp/h/watch.sh; (nohup /tmp/h/watch.sh >/dev/null 2>&1 &); sleep 40; tail -3 /tmp/h/f6.log | cut -c1-110; date
```

<details><summary>Result</summary>

```text
  start est 635.3887329101562
  step 0 n 7 best -633.6 x 394 y 156 vx 1 vy -4 st 1 room e.1 1311041110 fps
  step 40 n 142 best -559.4 x 622 y 95 vx 3 vy 0 st 2 room e.1 3269323 fps
Fri Dec 25 23:30:59 MST 2026
```

</details>

**06:31 Runs Bash**

```sh
cat > /tmp/h/stove.py <<'E'
# Granny's Stove without the switch: clip into the box from its top left corner, crouch-slide 18 px, take the door
from first import *; import first, time
CUT=int(sys.argv[2]) if len(sys.argv)>2 else None
import first
begin(sys.argv[1],CUT); wait(first.seq); base=list(first.seq); print('room %x.%x'%(r16(0x819c),r16(0x819e)),'frames',len(base),'hearts',r16(0xa5d6),flush=True)
s=save(); t=time.time()
nm='Stove clip: reach the box'; live.search_begin(nm,'from the door to the left side of the stove, no detour to the switch')
D=field.Field([(48,19),(47,18)],vx=2)
r=bm.run(s,ACT,lambda f:-D(f)+np.abs(f[:,2])*1.5,lambda f:(f[:,0]>=735)&(f[:,0]<=748)&(f[:,1]>=280)&(f[:,4]==0)&(f[:,2]==2),maxsteps=420,k=2,width=300,prune=lambda f:(f[:,4]==15)|(f[:,12]<1),bucket=mkbucket(12),verbose=40,tick=lambda a,f:live.search_tick(nm,a,f))
if r is None: print('no'); bm.close(); raise SystemExit
q,b,f=r; base+=list(q); live.search_end(nm,f'{len(q)} frames'); print('at the box after',len(q),f[:8],'hearts',f[12],f'{time.time()-t:.0f}s',flush=True)
open('/tmp/h/stove_a.txt','w').write(fmt(base))
nm='Stove clip: into the wall'; live.search_begin(nm,'stand inside the side of the box, x 763 to 767, y 272')
A=[mask(a) for a in ('R','L','.','RB','LB','B')]
rng=np.random.default_rng(0)
def score(f):
    x,y=f[:,0],f[:,1]; return -np.abs(x-763)*0.3-np.where(y<245,0,0)+rng.random(len(f))*8+(y>245)*(np.abs(x-763)<=0)*30
bk=lambda f:((f[:,0]*400+f[:,1])*8+f[:,2]+4)*32+np.minimum(f[:,6],31); bk.cap=1
r=bm.run(b,A,score,lambda f:(f[:,4]==0)&(f[:,1]==272)&(f[:,0]>=763),maxsteps=70,k=1,width=2500,prune=lambda f:(f[:,4]==15)|(f[:,0]<728)|(f[:,0]>800),bucket=bk,verbose=20,tick=lambda a,f:live.search_tick(nm,a,f))
bm.close()
if r is None: live.search_end(nm,'not yet'); print('no clip',f'{time.time()-t:.0f}s'); raise SystemExit
q,b,f=r; base+=list(q); live.search_end(nm,f'{len(q)} frames'); print('in the wall after',len(q),f[:8],f'{time.time()-t:.0f}s',flush=True)
load(b); open('/tmp/h/stove_b.txt','w').write(fmt(base))
def do(k,n=1):
    for _ in range(n): frame(mask(k)); base.append(mask(k))
do('D',2); n=0
while n<40 and s16(0x8042)+s16(0xc626)<785: do('.'); n+=1
print('slid',n,'x',s16(0x8042)+s16(0xc626),'y',s16(0x8044)+s16(0xc628),'st',r16(0xc612))
do('D',2); print('room %x.%x'%(r16(0x819c),r16(0x819e)),'frames',len(base))
if r16(0x819c)==9: open('/tmp/h/stove_c.txt','w').write(fmt(base)); live.shot(picture(),len(base),'5.2','through the side of the stove')
E
sleep 25; tail -2 /tmp/h/f6.log | cut -c1-110; cat /tmp/h/final.log 2>/dev/null | cut -c1-140
```

<details><summary>Result</summary>

```text
  step 240 n 110 best -192.2 x 1822 y 138 vx 3 vy -3 st 2 room e.1 559895 fps
  step 280 n 166 best -114.1 x 2062 y 151 vx 3 vy 4 st 2 room e.1 495899 fps
```

</details>

**06:31 Runs Bash**

```sh
sleep 30; tail -3 /tmp/h/f6.log | cut -c1-110; cat /tmp/h/final.log 2>/dev/null | cut -c1-140
```

<details><summary>Result</summary>

```text
e.1 to the next door ok 692 frames, total 16978 55.2s
  now in e2
ALL room e2
room e.2 hearts 2 speed 3 frames 17045
```

</details>

**06:32 Opus**

Gomez is in the Judge's room with 2 hearts and his shoes, 17,045 frames after power-on. The fight search has started.

**06:32 Runs Bash**

```sh
sleep 50; cat /tmp/h/final.log | cut -c1-140
```

**06:32 Runs Bash**

```sh
sleep 40; cat /tmp/h/final.log | cut -c1-140; date
```

<details><summary>Result</summary>

```text
room e.2 hearts 2 speed 3 frames 17045
hit: hp 6 after 372 (total 372) hearts 2 pos 115,60 boss 124,83  26s
hit: hp 5 after 80 (total 452) hearts 2 pos 114,73 boss 124,91  27s
Fri Dec 25 23:32:58 MST 2026
```

</details>

<details><summary>Result</summary>

```text
room e.2 hearts 2 speed 3 frames 17045
hit: hp 6 after 372 (total 372) hearts 2 pos 115,60 boss 124,83  26s
hit: hp 5 after 80 (total 452) hearts 2 pos 114,73 boss 124,91  27s
no hit found at hp 5
not dead, hp 5
```

</details>

**06:33 Opus**

Two clean hits, then the search ran out of patience. Continuing from there with a wider beam and more time per hit.

**06:33 Runs Bash**

```sh
cd /tmp/h && sed -i 's/goal,maxsteps=240/goal,maxsteps=(400 if not prac else 240)/' boss.py && cp fight_partial.txt fp1.txt && (nohup /tmp/venv/bin/python -u - > final2.log 2>&1 <<'E' &
import sys; sys.path.insert(0,'/tmp/h')
import final; final.main('/tmp/h/fp1.txt',width=700)
E
); sleep 55; cut -c1-140 final2.log
```

<details><summary>Result</summary>

```text
room e.2 hearts 2 speed 2 frames 17497
Shell cwd was reset to /w/project
```

</details>

**06:34 Runs Bash**

```sh
sleep 45; cut -c1-140 /tmp/h/final2.log
```

<details><summary>Result</summary>

```text
room e.2 hearts 2 speed 2 frames 17497
hit: hp 4 after 554 (total 554) hearts 1 pos 239,82 boss 292,91  56s
hit: hp 3 after 80 (total 634) hearts 1 pos 241,69 boss 292,91  58s
```

</details>

**06:35 Runs Bash**

```sh
sleep 50; cut -c1-140 /tmp/h/final2.log; date
```

<details><summary>Result</summary>

```text
room e.2 hearts 2 speed 2 frames 17497
hit: hp 4 after 554 (total 554) hearts 1 pos 239,82 boss 292,91  56s
hit: hp 3 after 80 (total 634) hearts 1 pos 241,69 boss 292,91  58s
no hit found at hp 3
not dead, hp 3
Fri Dec 25 23:35:50 MST 2026
```

</details>

**06:35 Opus**

The search got him into a dead end with one heart. Instead of betting on the single best state after each hit, I'll carry a few dozen different ones forward.

[Next](contest-02.md)
