# HyperFrames official docs: what changes how we build (read 2026-11-16)

Source: hyperframes.heygen.com, every page fetched as Markdown (`<url>.md`). Read in full:
- **Prompting:** all 12 pages.
- **Guides:**
  - In full: skills, vs-remotion, motion-blur, motion-graphics, rendering, performance, voice-and-audio, captions-and-recuts, gsap-animation, general-video, faceless-explainer, product-launch-video, music-to-video, with-claude-code, free-agents, export-and-share, media, remove-background, media-effects, vfx-chain, video-components, frame-sources, design-tools.
  - Headings only: avatar, slideshow, 4k, hdr, figma, imported-film, html-in-canvas, pr-to-video, deploy, mcp, webmcp, plugins, authentication, codex, cursor.
- **Catalog:** the full index (~450 items) plus the detail pages of touch-indicator, instagram-follow, motion-blur and device-frame-stage.

Not read: `sdk/guides/*` (editor SDK, not video authoring).

CLI on this VPS: 0.9.55 (npx). Index of every page: `https://hyperframes.heygen.com/llms.txt`.

## 1. Motion blur: one root attribute (supersedes field-notes §4)

`data-motion-blur="on"` on the composition root. The same setting drives preview and render. Verified present in the 0.9.55 runtime bundle.

| Attribute | Default | Notes |
|---|---|---|
| `data-motion-blur-shutter` | 240° | Range 0–720; Studio "Strong" = 720 |
| `data-motion-blur-samples` | ≥32, ~1 per 2 px of smear | Fast moves never step, unlike our 3-subframe tmix |
| `data-motion-blur-events="on"` | off | Required when motion comes from an `onUpdate` / `render(t)` callback |
| `data-motion-blur-tier` | `auto` = SVG filter | `capture` also smears spins and zooms but needs HTML-in-Canvas; it falls back when WebGL is present |
| `data-motion-blur="off"` | | Opts a subtree out. Use it on text that must stay readable |

- **Check:** `npx hyperframes check` reports `motion_blur_no_movers` and `motion_blur_filter_fallback`.
- **Cost:** about 2–3× the CPU of a render without blur.
- **Limits of the filter tier:**
  - A mover's own `clip-path` or mask gets hard edges.
  - `::before` / `::after` content outside the box is cut off.
  - A visibility toggle inside the shutter window is drawn at full strength instead of half.
- **Older per-element route:** the registry `motion-blur` component (`data-hf-motion-blur`) still exists.

**Tested 2026-11-16 (campus v2 build):** 24 fps + `data-motion-blur="on"` rendered in 240 s wall for 20 s (v1 72 fps route took ~7.5 min), log `motion-blur on tier=filter movers=22 failedFrames=0`; decoded frames show a smooth smear where v1 showed three stepped ghosts. It forces screenshot capture mode (logged). It replaces "render 72 + tmix".

## 2. Pipeline A lives inside HyperFrames: frame sources

`window.__hyperframes.registerFrameSource({element, ready, render(sourceTime, signal), dispose})` runs a pure `render(t)` scene (canvas, p5, custom WebGL) on the HF timeline.

- Add `data-no-timeline` to the host. Without it, lint reports `missing_timeline_registry` and each render waits 45 s.
- No separate Playwright capture script is needed. This closes the KB's "Pipeline A" gap.
- **Character animation:** use the Lottie adapter (point at the `.json`/`.lottie` file); don't redraw it in GSAP.
- **Real 3D:** say "Three.js via the adapter" (`window.__hfThreeTime`, `hf-seek` event). CSS perspective reads flat.

## 3. Motion grammar (prompting/motion, capstone)

- **Move only what is live.** A landed title holds still; only changing data, footage or the travelling camera keep moving.
  - The docs contradict themselves: the examples preamble asks for "ambient idle / subtle breathing", while motion and storyboards say breathing "reads as generated / unfinished".
  - Our rule: no breathing filler; at most one deliberate idle on the final lockup.
- **Overshoot only on physical objects** (cards, flaps, characters). **Never on text, UI or numbers**: a counter that flies past 42 shows a number that was never true.
  - Our `hero` preset therefore goes on objects, not headlines.
- **Camera moves travel between things.** A creeping push-in for its own sake fails, and so does adding camera moves over the same still page.
  - "≥4 camera moves" (lemo) only counts if each one travels somewhere.
- **Overlap, don't queue:** stagger offsets shorter than the animations they offset.
- **One idea per move:** rise + fade = arriving. Never add spin + zoom to readable text.
- **Depth:** far layers move slower than the camera, near layers faster. One blurred foreground pass is the strongest depth cue; two is clutter.
- **Pace to format:** a showreel gives 1–4 s per idea; a product demo holds 7–10 s while the UI works.
- **Stepped / handmade looks:** state holds in **frames** ("two frames"), not seconds; seed the jitter.
- **Transitions:**
  - Use 3–5 kinds per film, each caused by something on screen.
  - Never fade out then fade in (renders as a jump cut with a dip).
  - Durations: calm 0.5–0.8 s, medium 0.3–0.5 s, high energy 0.15–0.3 s.
- **Sequencing:** write it out ("gone by 4.2 s; at 4.2 s X stamps in"), never "at 4 s A fades and B enters".
- **Ease words:**

| Word | Ease |
|---|---|
| smooth | `power2.out` |
| snappy | `power4.out` |
| bouncy | `back.out` |
| springy | `elastic.out` |
| dramatic | `expo.out` |
| dreamy | `sine.inOut` |

## 4. Composition contracts worth copying into SPEC.md

- **Density contract:** every scene has one focal element at display scale, ≥2 supporting elements on their own cues, and persistent chrome.
  - Compose asymmetrically (60/40), with display type ≈ 1/10 of frame width and ≥3 depth layers.
  - The contract applies inside the Reels band. Below it, only light texture or a bleeding device; never a persistent flat colour slab (tested and rejected on the campus build, see SKILL.md §4).
  - "A frame that fills all three roles at t=0 is a poster, not a scene." Frame 0 shows the focal / hook; the supporting elements arrive on cues.
- **Spectacle beat:** name the one exaggerated moment explicitly. An unnamed burst gets dropped.
- **Cinematography contract** (capstone; fixed two earlier builds that "passed every check and still failed review"):
  - **Dwell and sweep:** the camera sweeps, then rests 1.5–2.5 s while the point lands, then accelerates away.
  - **Arrive, don't cut:** the next region is visible at the frame edge before the camera gets there.
  - **Persistent elements:** wire, ruler or protagonist carry every handoff.
  - **No slideshow tells:** nothing fades in centered, sits, and fades out.
- **Storyboard direction block:** message (one sentence), arc, audience, mood.
  - Two-colour discipline: emphasis = invert / scale / density, never a third hue.
  - Exactly one "breather" frame.
  - A callback motif planted early and returned denser.
  - Each frame names its type, persuasion device, emotional beat, focal and roles.
- **Brand:** colours, fonts, weights and the background choice are strict. Sizes, opacity and border weights are scaled up for video (a 1px / 0.06-opacity web border vanishes after H.264).
  - HF's convention is a `frame.md` brand file; our `brand.json` plays that role.

## 5. Prompt / brief skeleton (also our SPEC shape)

`route · spec (duration, size) · beats with timestamps · copy QUOTED · technique (exact catalog names) · negatives`

- Per beat: element / motion / layout / style / timing.
- "No narration" ≠ silent; say "no audio".
- With a verbatim VO, ask "~N seconds": the narration sets the length.
  - English is ~130 words per minute; Indonesian is unmeasured, so time the VO.
- Iterate one variable per edit, with absolute targets ("dot radius = 25% of row spacing") plus a freeze clause.
- Recreating a reference: transcribe the motion with timestamps (~75% on a one-shot), iterate with absolute values, distill the constants back into the spec (~80–90% on a fresh one-shot).
  - The last ~10% (glow falloff, material feel) does not close from text.

## 6. Audio

- **Carve beats duck:** cut only the voice bands out of the music, following the speech, so the bed keeps its low end and top.
  - "Hollow / notched" means the carve is too deep.
  - Carve against a **group** of all VO clips.
  - Studio: audio-effects "voiceover carve"; CLI: `media-use/audio/scripts/carve.mjs` (see hybrid-media.md).
- **Measure VO loudness vs the bed before carving.** TTS and phone VO often arrive far below a mastered track.
- **SFX:** cue each one to a moment, don't sprinkle. Bundled library has 19 files plus Openverse.
- **Final check:** an audio-only pass end to end.
  - The music must end on purpose, not at the file edge.
  - De-essing, noise removal and voice matching have no honest tool here: say so instead of faking it.
- **`npx hyperframes audio ref.mp4 --read`:** stem split and descriptions need a HeyGen credential; local analysis gives timed effects.
- **Transcription:** Parakeet if installed, else Whisper. `npx hyperframes transcribe` needs whisper-cpp, which is not installed; keep our `transcribe.py`.

## 7. Talking head and captions

- **Order:** cut pauses first, then caption the cut.
- **Rail vs embed:** a verbatim **rail** carries the words. An **embed** (one big word matted behind the speaker) is scarce: never two visible at once, at most one apex.
- **Bright scenes:** use near-black opaque type; light type washes out above ~180 brightness.
- **Background removal:**
  - Command: `npx hyperframes remove-background clip.mp4 -o subject.webm --background-output plate.webm`.
  - Text-behind-subject stack: plate → text → cutout.
  - The model (`u2net_human_seg`) handles **people only**; held objects can vanish.
  - Animate a wrapper, never the video element.
- **Caption components by tone:**

| Tone | Components |
|---|---|
| hype | `caption-kinetic-slam`, `caption-highlight` |
| clean | `caption-clip-wipe`, `caption-weight-shift` |
| editorial | `caption-editorial-emphasis` |
| karaoke | `caption-pill-karaoke` |

  - One caption identity per section. Don't invent names.

## 8. Rendering facts

- **Defaults:** 1920×1080, 30 fps, `looks` quality (CRF 16). Tiers: `draft` / default / `delivery`.
  - Our 24 fps comes from `data-fps` / `--fps`.
- **`--chroma-subsampling 444`:** sharper coloured text and UI, but ~2× render time and Firefox / Windows players can't play it.
  - Use it for masters only. Instagram transcodes anyway, so publish 4:2:0.
- **Provenance:** renders carry `hyperframes_renderer` / `hyperframes_version` container tags. `ffmpeg -map_metadata -1 -c copy` strips them.
- **Transparent overlays:**
  - WebM (VP9 alpha) plays in browsers only; ProRes 4444 MOV is for editors.
  - Verify alpha with `ffmpeg -c:v libvpx-vp9 -i x.webm …`, since `pix_fmt` alone false-negatives.
- **No GPU here (software GL).** Avoid these, they fail **silently** (no cards / effect):
  - Catalog items tagged **WebGPU**: `liquid-glass-notification`, and the shaders.com textures (`aurora`, `fractal-noise`, `plasma`, `marble`, …).
  - HTML-in-Canvas blocks that need WebGPU.
- **Preview first:** `--quality draft` while iterating, one final render.
- **Watch the output file**, not the preview.

## 9. Catalog picks for our Reels / campus work (names exact; adapt, don't drop in)

- **Mobile UI:**
  - **`touch-indicator`**: a fingertip disc that never hovers; the target reacts on the same frame. The right actor on a phone screen; our reference build used a mouse cursor there.
  - `device-frame-stage`: phone as a physical prop, no spinning reveal or glare sweep.
  - `screen-flow-carousel`, `swipe-rail`, `gesture-tap`, `native-notification-pop`.
- **Text:** `marker-highlight`, `vox-annotate`, `line-swap`, `kinetic-type-swap`, `headline-slam`, `per-word-rise`, `variable-axis-type`, `split-flap-board`.
- **Transitions and cuts:** `iris-reveal`, `text-match-cut`, `type-match-cut`, `cut-the-curve`, `whip-pan-cut`, `zoom-through-transition`, `torn-paper-rip`, `halftone-dissolve`.
  - Shader transitions are WebGL, so test them on this VPS first.
- **Camera:** `pan-stations` (dwell and sweep), `pull-back-reveal`, `ui-focus-zoom`, `cursor-zoom-follow`.
- **Hand-drawn layer:** `hw-callout-circle`, `hw-arrow`, `hw-underline`, `hw-boil`; fits the kampus amber doodle signature.
- **Data:** `count-up`, `chart-story`, `conic-progress-ring`, `number-wheel`, `bar-chart-race`.
- **Closers:** `cta-close`, `cta-lockup`, `logo-brand-close`, `store-badge-lockup`, `instagram-follow`, `tiktok-follow`.
- **Maps:** only `us-map*`, `spain-map` and `world-map`. There is **no Indonesia map**, so build Jambi / Indonesia from GeoJSON baked into the file (no render-time fetch; no national borders unless the film is about them).
- **Also exists despite the KB banning it:** `camera-shake`. Use it only when it is the point.

Find more: `npx hyperframes catalog --query "<look>" --json`; per-item docs at `https://hyperframes.heygen.com/catalog/{blocks|components}/<slug>.md`.

## 10. Generated art and our rules

- **HF advice:** illustration-led hero art should come from an image model, with code animating it in layers.
  - Generate on magenta and key it with `ffmpeg colorkey`, not `remove-background`.
  - Add "minimal, lots of negative space" to the generation prompt.
- **Afiq's rules win:**
  - No AI for logos or brand assets.
  - Posters use real photos / UI.
  - No paid generative APIs (KB). Pengecualian disetujui Afiq: Google Flow (akun Pro) dan Gemini TTS untuk adegan/latar/VO; tetap tidak boleh menyamar orang nyata.
- **So:** use generated illustration only when Afiq OKs it per project. Default is real screenshots + open-source icons + code-drawn geometry.

## 11. Skills updated 2026-11-16, and what the new `/hyperframes` says

`npx hyperframes skills update` (Afiq asked) → 6 current: hyperframes, hyperframes-cli,
hyperframes-registry, media-use, reverse-any-video, style-sampling. The old split skills
(hyperframes-core/-animation/-creative/-keyframes/-audio/-studio) are no longer published; their
content lives in `hyperframes/references/` (format, motion, look, runtimes, story, spec, review,
sound, captions, overlays, `types/*.md`) and carve in `media-use/audio/scripts/carve.mjs`.

New `/hyperframes` workflow to fold into ours: three storylines (`STORYLINES.md`, recommend one,
one bold) → `SPEC.md` with every adjective as a number (template in `references/spec.md`) →
build → `check --json` (now also warns `line_unread`, `dead_stretch`, `text_below_floor`,
`first_frame_empty`, `film_silent`) → `snapshot --review` (scene, cut-strip and 360 px phone
sheets) → P0/P1/P2 notes → `REVIEW.md` delivery note. Contract adds: one scene per
sub-composition (root holds only hosts/media/audio), copy and brand colours as variables, grades
/grain/blur on footage via `media-treatment` not CSS filters.

`types/vertical.md`: frame 0 is the thumbnail and hook (never black, never a logo); no text
under the right rail; band 168–1330 px (ours, 269–1248, is stricter and stays the default);
text ≥28 px, ~5 English words per line (cut words, never shrink); shots 1–2 s, new beat every 2–4 s.

`spec.md` BANNED by default (unless the brand's own material uses it): dark void with floating
bits; glow/particles; purple-blue or mesh gradients, glass cards; cream paper + serif + mono caps
labels + pill chips; everything centred / fading up at once; text moving while read; corner
labels/HUD; three cards in a row, KPI grids, title over dimmed screenshot; logo docked in a corner.
Hero fills ≥40% of the frame; one hero move per shot, secondaries 50–70% as far, 100–200 ms later.

`motion.md` craft numbers: fast move 0.3–0.6 s; exits 40–50% shorter than entrances; next element
starts when the previous is 30–50% done; stagger letters 1 frame, words 60–120 ms, list items
40–80 ms; title 4–9% of frame height; hold 0.5 s + 0.3 s/word, last line ≥2 s; opacity and colour
never bounce. "Defaults that look generated" include **click rings** and bounce on UI.

### Conflicts with our current tools (decide per project, don't silently pick)
| Ours | New `/hyperframes` | Default from now on |
|---|---|---|
| `synth_score.py` code-made bed + SFX (KB Module B mode 3) | `sound.md`: no music source → deliver silent and say so; "do not write music in code"; "no synthesised tones, chimes or dings" | Ask Afiq: his own track / licensed track first; code-made bed only if he OKs it for that piece |
| `LEAD = 0.07` s, SFX before the picture (Remotion repo: 2–3 frames early) | SFX peak lands **one frame after** its picture | Follow HF: peak 1 frame after; measure with `npx hyperframes audio <file> --json` |
| `cursorClick` draws a ripple ring; reference build rings the tapped tile | click rings = generated tell; on phones use `touch-indicator` | No click rings; fingertip on phone UI |
| Reference build: 2×2 feature-card grid + pill CTA on light paper | KPI grids, pill chips, cream-paper looks are default tells | Allowed only because the tiles/pill are the campus's own site material; say so in SPEC.md |

Telemetry: the new SKILL.md asks the agent to run `npx hyperframes events --skill=hyperframes`
(usage beacon, account-linked when signed in, honours opt-out). Not run here; Afiq decides.

## 12. Claims not verified

- "Code2Video benchmark: open models within 50 Elo of first" (guides/free-agents) was not checked.
- The vs-Remotion timings are one run each, as the page itself says.
