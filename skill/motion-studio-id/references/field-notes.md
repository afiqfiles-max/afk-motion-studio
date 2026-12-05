# Field notes: what the KB's sources actually say (opened and read 2026-11-16)

The KB cites galleries and repos. These notes come from opening them, not from the KB's
summary of them. Where the KB and the source disagree, the source wins.

## 1. Claims checked

| KB claim | Source says | Verdict |
|---|---|---|
| claudevideo.org: 1,276 videos, 457 prompts, 247 skill repos | homepage stats: 1276 videos, 457 with prompt, 247 skills | true |
| Spec prompts get ~20x the views, so write specs | [guide](https://claudevideo.org/guides/claude-opus-5-5-video-prompts): 150–500-word prompts median 6,675 views vs 358 for one-liners, BUT "Don't [read it as longer prompts make better videos]. Views depend mostly on who's posting." 500+ words: median only 1,050 | KB overstates; correlation, not cause. Write specs because they lock decisions, not for views |
| claudevideo pipeline guide covers subframe motion blur | [html-animation-to-mp4](https://claudevideo.org/guides/html-animation-to-mp4) covers screen-record / `seek(t)` + Playwright / framework, `-crf 18`, `-movflags +faststart`; no motion blur | blur technique actually comes from @twoclipping's prompt (tmix) |
| "intricacy comes from the spec" + 5-prompt studio process (prompt-motion) | not found on prompt-motion.com home, promptmotion.org home, or the example pages opened | unverified wording; the process itself matches real prompts (stills before film) |
| All 7 GitHub repos exist | all exist and active (stars 2026-11-16): hyperframes 84.7k, lemo-opuscar 16.8k, remotion skills 7.3k, ClaudeAnimationBase 3.0k, iart motion-skills 1.6k, claude-remotion-skill 1.0k, Sunwood motion-reel 188 | true |
| 9:16 safe zone: top 150 / bottom 280 px | Meta ads guidance as repeated by checkers: 14% top / 35% bottom / 6% sides = 269 / 672 / 65 px ([inro](https://www.inro.social/tools/instagram-reels-safe-zone-checker), [firstpier](https://www.firstpier.com/resources/instagram-ad-safe-zones)); HyperFrames `--safe-zone=reels` uses the same band. Meta publishes it for ads only; organic Reels has no official number (iart uses ~310 px bottom) | KB too loose. Keep the strict band as default |
| Retention stats (87% decide in 3 s, 70% view-through) | iart tiktok skill states them with no source | unsourced; do not quote as fact |

## 2. What the real example prompts do (each page opened)

- **@twoclipping**, photo print app ([page](https://promptmotion.org/twoclipping-221cab)): single take, 54 beats @120 BPM, 60 fps.
  - Opens with an `<inputs>` block (wordmark, 9–12 photos, 120 BPM song, stock wall clip).
  - Delivers the beat map + **4 stills before writing the film**.
  - Holds are **capped at 1 s**; something happens on every beat.
  - The cursor drives every change; the camera zooms Screen-Studio style.
  - The last frame matches the first.
  - Banned: crossfades, blur-ins, brightness fades, 3D flips, particles, glows.
  - Pipeline: Playwright + tmix subframes + all-intra re-encode + −14 LUFS.
- **@heyiamnick**, pencil-line showreel ([page](https://skillry.dev/ai-videos/opus-5-5/heyiamnick-119558)): 15 bars × 2 s @120 BPM, scene change every beat, seamless loop.
  - **Camera locked front-on the whole film**: objects move, the camera does not. A camera rig is a choice, not a mandatory layer.
  - Critically damped springs only; Geist 900/600–800.
  - Recurring mascot redrawn in each "ink"; corner labels ("FIG. 07 — GEAR", "BEAT 27 / 60").
- **@Gdgtify**, "Speech built as architecture" ([page](https://promptmotion.org/gdgtify-287ddf)): every key word has a structural job (lintel, suspended load, support, opening, platform).
  - Periodic timeline: render(0) = render(20).
  - Quality gate: inspect 8 frames for reading order and legibility mid-transform.
  - "Never destroy a line before the audience can read it."
  - No attributing lines to real people.
- **@daniel_haida**, Taxtello ([page](https://promptmotion.org/daniel-haida-8691d4)): Remotion, 15 s, arc chaos → control → clarity → brand.
  - **Product on screen by ~2 s**, no slow logo intro.
  - Real screens rebuilt from the design system (not scaled screenshots).
  - "One shot = one idea", "three extraordinary moments over ten mediocre".
  - Asks for a vertical variant too.
- **@LeowenAI**, LongCat ([page](https://skillry.dev/ai-videos/opus-5-5/leowenai-125931)): Remotion; cat eyes = visual anchor that lands on the real logo; music synthesized in Python.
  - Got there by iterating notes like "less like a powerpoint".
- **@tetsu_tetsu333**, Kotosearch (skillry list): the agent logs in, writes a feature spec **including expressions that must not be said**, captures 38 screenshots (PC / mobile / cropped parts), storyboards, builds in Remotion, then checks its own stills for clipped/overlapping text.
  - The VO is split into 32 phrases and synced; the BGM is code-made and auto-ducked.
  - The VO used Gemini TTS (paid): the KB's "zero paid API" rule is stricter than the source.

## 3. Repo lessons adopted

**lemo-opuscar** (`DIRECTOR.md`, `TECHNIQUE.md`):
- **Judging order:** sound, rhythm, camera, directing; pretty frames are only the start.
- **Before writing:**
  - Benchmark 1–2 real works first (what to learn / what not to take).
  - Write 3 candidate structures, pick one with a reason: the first idea is usually the cliché.
- **Story shape:**
  - Hook in the first 3 s.
  - An ending that echoes the opening.
  - One "native move" at the emotional peak.
- **Sound:**
  - Every visible action has a sound.
  - 3 layers: ambience / foley / music.
  - **≥2 real silences before the turn or peak.**
  - Sound as transition ≥2× (J-cut / L-cut).
  - Low end 20–120 Hz around −3 dB vs the rest.
- **Rhythm:** vary pace; one breath (held take); don't cut on every beat.
- **Reading time:** after text lands, hold ≥ letters ÷ 15 + 1.5 s (min 1.5 s); subtitles ≥1.8 s.
  - Their `readcheck.mjs` automates it via `window.TEXTS(t)`.
- **Camera:** ≥4 different moves plus real framing changes; one signature shot; at key moments the subject fills ≥ 1/3 of frame height.
- **One world → screen function** for anything that follows a subject (iris, zoom, spotlight). Never hand-type screen coords.
- **Grain:** add it in ffmpeg at mux, not in the page (in-page grain makes frames incompressible and slow).
- **Delivery and files:**
  - 24 fps default (matches Afiq).
  - −14 LUFS with two-pass loudnorm + true-peak limit.
  - Deliver `CREDITS` (every third-party asset + licence) and `FACTS.md` (each claim + source URL + quoted wording).
- **ffmpeg 7+:** 6.x under-reports audio length through loudnorm. This VPS has 6.1.1; the reference build came out 20.1 s.
- **One fix round** after review; later notes are new rounds.

**Sunwood hyperframes-motion-reel** (HyperFrames traps):
- **`fromTo` from-only props:** a property written only in the `from` of a `fromTo` vanishes under parallel workers in the real render, even though the snapshot looks right. Repeat it in `to`.
- **Fonts:** CSS must be inline `<style>`. A `font-family` in an external stylesheet falls back to another font in the render; check the log for `Injected deterministic @font-face`.
- **Compare the MP4 to the snapshot:** extract `ffmpeg -ss t -frames:v 1` from the MP4 and compare it with the snapshot; they can differ.
- **Intentional bleed:** mark headlines that bleed off-frame on purpose with `data-layout-bleed="true"`.
- **Beat grid:** write everything as beat numbers `b(n)`, never raw seconds.
- **Motion blur:** HyperFrames has a registry **`motion-blur` component** and an engine `motionBlur` option; see §4.

**ClaudeAnimationBase** (`ANIMATION_GUIDE.md`):
- **Write the "reads":** list what the viewer must understand per shot; one read at a time; fast actions, slow meanings; lead the eye before each read.
- **Avoid twinning:** no mirrored arms, no synchronized blinks or bounces.
- **Every seam gets a transition**, never the same one twice by default; rhyme the ending with the opening.

**claude-remotion-skill** (haidrrrry): adopted the parts below, rejected one.
- **SFX lead:** start SFX 2–3 frames BEFORE the visual lands.
- **Exits** faster than entrances.
- **Hero colour** on ≤1 element per frame.
- **Holds:** ≥3 moments of stillness.
- **Review** suspicious easing at 0.25×.
- **Rejected:** its "premium entrance" (opacity + translateY + scale) is exactly the web-UI fade the KB bans.

**iart tiktok-video-skills** (short-form):
- **Frame 0:** the hook text is on screen at frame 1 and the strongest visual is frame 0 (no fade-up).
- **Pattern interrupts:** one every ~2–4 s, at uneven intervals.
- **One idea per short**; open a loop early, close it last.
- **Loop seam:** last frame matches the first.

## 4. Motion blur

Route resmi: atribut root `data-motion-blur="on"` (hyperframes-docs §1); jebakan dan perbaikannya di `lessons.md` G10–G11. Komponen per-elemen `data-hf-motion-blur` dan rute 72 fps + tmix sudah ditinggalkan.

## 5. Reference build audited against these rules (measured on the delivered MP4)

| Rule | Result |
|---|---|
| Frame 0 = hook | frame 0 is near-empty paper; "KERJA" appears ~0.5 s → FAIL |
| ≥2 silences before the peak | `silencedetect -40 dB / 0.3 s` finds none → FAIL |
| ≥4 camera moves | 1 push + return → FAIL |
| Reading-time holds | not measured yet (no `TEXTS(t)` probe) |
| Fast moves smeared cleanly | 3-subframe ghosts on the phone drop → FAIL (see §4) |
| Phone UI driven by a fingertip (HF `touch-indicator` law) | a mouse cursor taps the phone screen → FAIL |
| Overshoot only on objects, not text (HF motion rules) | headlines use the `hero` spring with overshoot → FAIL (not measured per tween) |
