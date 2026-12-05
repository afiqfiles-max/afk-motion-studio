# Hybrid media — talking head, Afiq's own VO, music/SFX

Load only when the project has footage or VO. Afiq records VO himself: **never replace his audio
with TTS**. If no VO is provided and the piece needs narration, ask; do not synthesize a voice
on your own initiative.

## A. User VO → phrase clock
```bash
PY=~/.local/share/motion-studio/venv/bin/python
$PY ~/.claude/skills/motion-studio-id/scripts/transcribe.py assets/vo.wav --out-dir build/vo --model small --max-words 4
```
- `transcript.json` = HyperFrames word shape `[{text,start,end,p}]` (works with media-use tools).
- `phrases.json` = on-screen phrase units (the "32-phrase sync"). Every visual change is keyed to
  a phrase `start - 0.07` (anticipation lead). The VO is the master clock: never estimate.
- Low-confidence words are printed: check them by ear (acronyms like FKIP/UPBJJ are often wrong)
  and correct the JSON before building captions.
- Bandingkan transkrip dengan naskah Afiq. Teks layar mengikuti naskah, dan kata yang berbeda tidak ditampilkan sebelum dicek (lessons E11).
- Model: `small` default (~25 s for 37 s audio on this VPS). `medium` only for noisy files, in background.

## B. Talking-head footage
1. Transcribe (same script works on .mp4/.mov).
2. Cut silences/fillers with HyperFrames media-use:
   `node ~/.claude/skills/media-use/scripts/transcript-cut.mjs --input raw.mp4 --transcript build/vo/transcript.json --cut-silence 0.45 --out assets/cut.mp4`
   (`--plan` first to see kept ranges). Re-transcribe the cut file so timings match.
3. Route: designed overlays on footage = HyperFrames `/talking-head-recut`; plain captions =
   `/embedded-captions`; anything with re-timing/reframing = `/general-video`.
4. Three overlay modes: (1) full-frame face + punch-in 1.0→1.12 on key phrases, lower-thirds and
   callouts beside the shoulder (never over the face); (2) PiP morph: face frame springs to a
   corner (radius 24, soft shadow) while 80% becomes UI/graphics; (3) full B-roll takeover 3–6 s
   with voice continuing. Animate the inner crop wrapper, not the timed `<video>` clip.

## C. Music and SFX
- Beat-locked SFX (no paid APIs). Afiq's decision 2026-11-22: SOUNDFX only, no music bed — `synth_score.py` also writes a bed to `--out`; do not place it in the timeline:
  `$PY scripts/synth_score.py --dur 20 --bpm 120 --mood bright --out assets/bed.wav --sfx-out assets/sfx.wav --cues "whoosh@1.20,click@3.40,hit@6.00"`
  Cue times = the same beat/phrase times used in the timeline.
- Place SFX (and any music only if Afiq supplies it) as separate `<audio id=…>` elements (every `<audio>` needs an `id` or the
  render is silent).
- Ducking under VO: `node ~/.claude/skills/media-use/scripts/audio-duck.mjs --meta build/vo/transcript.json --target "#bgm" --composition index.html`
  → paste the generated `data-automation` lane (HyperFrames mixes it at render), THEN carve the bed:
  `node ~/.claude/skills/media-use/audio/scripts/carve.mjs --comp index.html` (needs ffmpeg +
  `npm i -D @hyperframes/core` in the project; `--dry-run` first; never carve the voice track).
  Rules: `media-use/references/mixing.md`. Music under voice ≈ 0.14 volume.
- Final loudness: `scripts/finish.sh` does two-pass loudnorm to -14 LUFS / -1.5 dBTP and prints
  the measured value.

## KB correction
The KB's one-line ffmpeg ducking command uses `[0:a]` twice without `asplit` and fails. Use the
media-use automation lane above (or `asplit` the VO into sidechain + mix inputs).
