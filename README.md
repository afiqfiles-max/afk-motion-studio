<div align="center">

<a href="docs/hero.mp4"><img src="docs/hero.webp" alt="Showreel wall rendered by the skill: five vertical screens cycle through ten style kits, from editorial type, paper collage and neon archive to 3D UI cards, a statue in a dark world, talking-head words in orbit, lyric videos and a lock screen whose notifications carry the lyric" width="100%"></a>

# afk-motion-studio

**You go AFK. The agent ships the motion graphics video.**

A production skill for coding agents (Claude Code, Codex, OpenCode, Antigravity) that turns a brief into a
24 fps MP4 built from editable HTML + GSAP on [HyperFrames](https://github.com/heygen-com/hyperframes),
and refuses to render until measurable checks pass. Every screen in the banner above is one of its renders.

[![License: MIT](https://img.shields.io/badge/license-MIT-FF5A1F?style=flat-square&labelColor=08090D)](LICENSE)
[![HyperFrames](https://img.shields.io/badge/HyperFrames-0.10.10-B6FF3B?style=flat-square&labelColor=08090D)](https://github.com/heygen-com/hyperframes)
[![Agents](https://img.shields.io/badge/agents-Claude%20Code%20·%20Codex%20·%20OpenCode-8B4DFF?style=flat-square&labelColor=08090D)](#quick-start)
[![Output](https://img.shields.io/badge/output-24%20fps%20MP4-FF3EA5?style=flat-square&labelColor=08090D)](#what-you-get)
[![GPU](https://img.shields.io/badge/GPU-not%20required-2B3BFF?style=flat-square&labelColor=08090D)](#honest-limits)

[What it makes](#what-it-makes) · [Styles](#10-styles-ready-to-run) · [Lyric motion](#lyric-motion) · [How it works](#how-it-works) · [Quick start](#quick-start) · [Commands](#the-ms-command) · [Limits](#honest-limits)

</div>

---

## What it makes

One skill, many kinds of motion piece. Each is a brief away:

| Piece | What the agent builds |
|---|---|
| **Ads and explainers** (Reels, Shorts, TikTok) | Hook, problem, proof, CTA on the beat; type as architecture, data that counts up, real photos |
| **UI and product tutorials** | Real screenshots as 3D cards, finger taps and cursors on measured positions, live typing |
| **Data stories** | Lollipop charts that draw on, number wheels, sources written to `FACTS.md` |
| **Talking head + motion** | Your footage with a matte; words orbit and pass behind the speaker |
| **Lyric videos** | Pill swarms, word walls, lyric as chat and lock-screen UI, serif lyric worlds |
| **Kinetic type and title cards** | Ghost words that ink in as they are spoken, strike-throughs, stop-motion paper |

**2D and 3D, half and half.** Scenes run on a layered 3D stage: background, content and overlays sit at
different depths under one camera that orbits and dollies, so parallax is real, not faked. Flat scenes stay
in the mix for contrast. In the bundled demos, 20 of 34 scenes are 3D (measured, `ms gallery`).

## Why this exists

Ask a coding agent for a motion video and you usually get one of two things: a pretty first frame that
falls apart in motion, or a render that took an hour and still has text cut off at second 14.

This skill is the process a motion studio would use, written so an agent can follow it and **prove** each step:

- **It asks before it builds.** A Q&A gate covers style, palette, characters, required text, assets, audio,
  facts and output. Answers go into `build/BRIEF.md`. No brief, no render.
- **It measures instead of guessing.** Layout is checked in a real browser DOM every 0.25 s
  (text collisions, cropped cards, ornaments cutting through words). Reference videos are studied for cut
  points, palette, type and camera, then matched with a score.
- **It checks the file you receive,** not the preview: decoded-MP4 contact sheets, frozen and blank frame
  scans, loudness to −14 LUFS, brand share of frame.
- **It remembers.** 110 rules distilled from 150+ logged production mistakes are read before every project,
  each with how it was caught and how to check for it.

## 10 styles, ready to run

Each style is a code kit (`lib/styles/`): a grammar of type, motion, texture and camera, with **no colors
baked in**. Your palette comes from your brief or brand kit. Every tile below was rendered by the kit's own demo.

<table>
<tr><td align="center" valign="top" width="33%"><img src="docs/styles/s05.webp" alt="Editorial words style demo" width="100%"><br><b>S05 · Editorial words</b><br><sub>Ghost words ink in as they are spoken, strike-throughs, number wheels</sub></td><td align="center" valign="top" width="33%"><img src="docs/styles/s06.webp" alt="Paper collage style demo" width="100%"><br><b>S06 · Paper collage</b><br><sub>Stop-motion cut paper at 12 steps per second</sub></td><td align="center" valign="top" width="33%"><img src="docs/styles/s07.webp" alt="Archive glow style demo" width="100%"><br><b>S07 · Archive glow</b><br><sub>3D calendar fly-through, neon, walking silhouette, halation</sub></td></tr>
<tr><td align="center" valign="top" width="33%"><img src="docs/styles/s11.webp" alt="UI tutorial style demo" width="100%"><br><b>S11 · UI tutorial</b><br><sub>3D UI cards, finger taps, live typing</sub></td><td align="center" valign="top" width="33%"><img src="docs/styles/s12.webp" alt="Tablescape style demo" width="100%"><br><b>S12 · Tablescape</b><br><sub>Dark HUD over a flat-lay table</sub></td><td align="center" valign="top" width="33%"><img src="docs/styles/s13.webp" alt="Statue noir style demo" width="100%"><br><b>S13 · Statue noir</b><br><sub>Classical statue in a dark, glowing world</sub></td></tr>
<tr><td align="center" valign="top" width="33%"><img src="docs/styles/s14.webp" alt="Type grid style demo" width="100%"><br><b>S14 · Type grid</b><br><sub>Typography as architecture: light, dark and grid worlds</sub></td><td align="center" valign="top" width="33%"><img src="docs/styles/s16.webp" alt="Talking head style demo" width="100%"><br><b>S16 · Talking head</b><br><sub>Words orbit the speaker (footage + matte)</sub></td><td align="center" valign="top" width="33%"><img src="docs/styles/s17.webp" alt="Lyric riot style demo" width="100%"><br><b>S17 · Lyric riot</b><br><sub>4:3 lyric video, hand-made board texture</sub></td></tr>
<tr><td align="center" valign="top" width="33%"><img src="docs/styles/s18.webp" alt="Lyric UI style demo" width="100%"><br><b>S18 · Lyric UI</b><br><sub>Pill swarm, word-wall zoom, step-and-repeat, lyric as chat + lock-screen notifications, green pixel field</sub></td></tr>
</table>

Catalog with measured notes per style: [`skill/motion-studio-id/references/style-library.md`](skill/motion-studio-id/references/style-library.md)
(18 styles reviewed, 10 shipped as kits).

<p align="center"><img src="docs/gallery.webp" alt="All ten style kit demos playing side by side" width="100%"></p>

## Lyric motion

Kinetic lyric edits are the hardest thing to fake: every word has to land on the beat, and the frame changes
world every second. Kit S18 is built from that grammar, studied frame by frame from reference edits
(cut points, shot length, type, transitions) and rebuilt in code. No footage, no AI video, no After Effects.
It ships as kit **S18 · Lyric UI** (9:16), so your agent can use it on your song.

<table>
<tr>
<td align="center" width="33%"><img src="docs/lyric/pills.webp" alt="Flat pill labels pile into the frame with red tracking boxes, then the camera pushes into one hook pill" width="100%"><br><b>Pill swarm</b><br><sub>A new pill every 1 to 2 frames, text one frame after its pill, tracking boxes jump every 2 frames, push into the hook word</sub></td>
<td align="center" width="33%"><img src="docs/lyric/wall.webp" alt="A word wall of coloured cells and eye crops zooming out into texture" width="100%"><br><b>Word wall</b><br><sub>Cells as wide as their word, photo cells in between, one continuous geometric zoom-out to texture</sub></td>
<td align="center" width="33%"><img src="docs/lyric/repeat.webp" alt="A face-tracking board, then a grey portrait tiled into more and more columns" width="100%"><br><b>Board + step-and-repeat</b><br><sub>Face boxes jitter every 2 to 3 frames, then the portrait tiles 3 → 20 columns, new photo each step</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/lyric/world.webp" alt="Big serif lyric in a sky world with butterflies flying in front of the words" width="100%"><br><b>Lyric world</b><br><sub>One line per world, tight serif, words focus in one by one, butterflies pass in front of the type</sub></td>
<td align="center"><img src="docs/lyric/phone.webp" alt="A chat thread and a lock screen whose notifications carry the lyric" width="100%"><br><b>Lyric as phone UI</b><br><sub>The frame shrinks into a chat attachment, then lock-screen notifications type the lyric word by word</sub></td>
<td align="center"><img src="docs/lyric/pixel.webp" alt="Green pixel blocks flicker around a video card, then a white end card types the last line" width="100%"><br><b>Pixel field + end card</b><br><sub>Chroma-green blocks re-randomise every frame, a pixel butterfly crosses the card, the end card types per word</sub></td>
</tr>
</table>

## How it works

<p align="center"><a href="docs/process.mp4"><img src="docs/process.webp" alt="An agent types a prompt, answers a Q&A gate with four checked answers, builds the video, and shows its checks passing" width="100%"></a></p>

<p align="center"><img src="docs/pipeline.svg" alt="Pipeline: Q&A gate, refs and assets, build per scene, layout audit, pre-render gate, render, MP4 QC" width="100%"></p>

| Step | What the agent does | What stops it |
|---|---|---|
| 1. Q&A gate | Asks up to 7 questions with options and a recommendation, writes `BRIEF.md` | `ms gate` fails without a complete brief |
| 2. Reference + assets | Cuts and samples your reference video, writes measured `STYLE.md`; finds 4+ free assets and logs licenses | Missing `CREDITS.md` / asset validation |
| 3. Build per scene | Writes one scene at a time in Python + GSAP, audits that scene before the next | — |
| 4. Layout audit | Seeks the timeline in Chromium, reads real element rects | Any text collision or crop = exit 1 |
| 5. Pre-render gate | Brief, facts with sources, credits, banned copy, frame-scan stamp | Exit 1 = do not render |
| 6. Render | HyperFrames, 24 fps, sub-frame motion blur | — |
| 7. MP4 QC | Decoded contact sheets per cut, frozen/blank scan, loudness, brand share | Exit 1 = do not ship |

## What you get

- **A brief and a spec**, not a guess: `BRIEF.md`, `SPEC.md` (every adjective as a number), `FACTS.md` with sources.
- **Editable source.** Every frame is HTML/CSS/GSAP. Change a word, re-render the beat, keep the rest.
- **Version history** for revisions: `ms simpan` (save), `ms riwayat` (log), `ms beda` (diff), `ms balik` (revert).
- **Reference matching**: `ms ref` studies a video you like, `ms match` scores your render against it.
- **VO sync**: local Whisper word timestamps drive the beats. Beat-locked sound effects from code (`scripts/synth_score.py`), no stock library needed.
- **Brand kits**: logo, fonts and palette in one folder (`brand-kits/contoh/` is the template).
- **A guide for humans**: [`PANDUAN.md`](PANDUAN.md) explains what to prepare, what the agent will ask, how long renders take, and how to request revisions.

## How it compares

| | Text-to-video models | HyperFrames alone | **afk-motion-studio** |
|---|---|---|---|
| Output you can edit | No (pixels) | Yes (HTML) | Yes (HTML + generator script) |
| Exact text, logos, numbers | Often garbled | Yes | Yes, plus a facts file with sources |
| Asks for the brief first | No | Up to the agent | Required gate |
| Catches overlapping / cropped text | No | `check` (static rules) | DOM audit every 0.25 s + frame scan |
| Learns from past mistakes | No | No | 110 rules, read every project |
| Photoreal footage, people | **Yes** | No | No (uses photos, illustration, type) |
| Cost per render | Credits | Free, local | Free, local |

Use a text-to-video model when you need photoreal footage. Use this when the words, numbers and brand must be right.

## Quick start

```bash
git clone https://github.com/afiqfiles-max/afk-motion-studio.git
cd afk-motion-studio
bash install.sh            # core: Python venv, Node packages, Chromium, faster-whisper (~1.5 GB)
ms doctor && ms selftest   # both should print OK
```

Needs Python 3.10+, Node 20+, ffmpeg and git. Linux, macOS or WSL. No GPU.

Then tell your agent:

> Read AGENTS.md in afk-motion-studio and follow it. Make a 20-second 9:16 launch reel for our design class.
> VO attached, logo in `logo/`, style reference attached.

- **Claude Code** picks the skill up from `~/.claude/skills/motion-studio-id` after install.
- **Codex / OpenCode / Antigravity**: point the agent at `AGENTS.md` (copy, link, or name the path in the prompt).

## The `ms` command

One entry point, 27 subcommands. Exit code 1 always means "stop, do not go to the next step".

| Command | Does |
|---|---|
| `ms doctor` | Checks node, ffmpeg, venv, Chromium, RAM and brand kits |
| `ms new <dir>` | Scaffolds a project with brief/spec/facts templates and the kit |
| `ms audit <dir>` | DOM layout audit (whole film or one scene) |
| `ms scan` / `ms reviewed` | 1 fps frame sheets, then a stamp that you actually read them |
| `ms gate <dir>` | Pre-render gate |
| `ms render` / `ms draft` | Final and draft renders |
| `ms finish` / `ms qc` | Grade, grain, −14 LUFS; decoded-MP4 QC |
| `ms ref` / `ms match` / `ms campath` | Study a reference, score against it, extract its camera path |
| `ms transcribe` / `ms sfx` | Word-level VO timing; checks no sound effect masks a spoken word |
| `ms gallery` | Renders every style kit and builds the sheet (also a regression test) |

Full list: `ms help`.

## Repo layout

```
AGENTS.md              start here (agent)
PANDUAN.md             start here (human, Indonesian)
install.sh             one-shot setup
skill/motion-studio-id/
  SKILL.md             the process
  references/          lessons, craft, copy, style library, render traps
  lib/styles/          10 style kits + shared base
  scripts/             31 tools behind `ms`
  assets/              OFL fonts, CC0 demo images
brand-kits/contoh/     brand kit template
style-library/         measured notes per style + gallery
extras/                optional deep reference analysis tools
```

## Honest limits

- **Render time is real.** Measured on a 2-core, 4 GB VPS without GPU: a 20 s draft ≈ 2.5 min; a dense 53 s
  1080×1920 film ≈ 40 min; heavy motion blur or 3D camera can pass 1.5 h. The agent sends stills for review before long renders.
- **Gates catch what can be measured.** Story and taste still depend on the model driving the agent.
- **Internal docs are in Indonesian** (the skill was built for Indonesian content). Agents read them fine;
  this README and the commands are in English.
- **No AI image or video generation** is bundled. Without it the agent works with photos, illustration and type.
- Official HyperFrames skills (`hyperframes`, `hyperframes-cli`, `media-use`) install separately; `install.sh` prints the command.

## Credits

- [HyperFrames](https://github.com/heygen-com/hyperframes) by HeyGen (Apache 2.0): the rendering engine.
- [GSAP](https://gsap.com): animation.
- [faster-whisper](https://github.com/SYSTRAN/faster-whisper): local transcription.
- Fonts under SIL OFL / Apache 2.0 (`assets/fonts/LISENSI.md`); demo images CC0 (`assets/demo/CREDITS.md`).
- Everything in this README, including the banner and style tiles, was rendered by this skill.

## License

Code and docs: [MIT](LICENSE) © Afiq. Fonts keep their own licenses. `style-library/` holds measured notes
only; reference videos and their sources are not included.

<div align="center">

**Made by Afiq (AFK)** · motion designer & videographer, Indonesia

[![Star History Chart](https://api.star-history.com/svg?repos=afiqfiles-max/afk-motion-studio&type=Date)](https://star-history.com/#afiqfiles-max/afk-motion-studio&Date)

</div>
