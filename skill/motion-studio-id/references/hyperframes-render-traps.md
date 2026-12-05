# HyperFrames render traps — verified on a 37s 9:16 motion piece (Nov 2026)

Session context: rebuilding a kampus klien talking head kampus reel to match a competitor's motion quality.
Five full renders (~25 min each at 60fps on software GL) were burned chasing symptoms
that traced to three distinct root causes. Each entry below is a confirmed cause →
fix, not a theory.

---

## TRAP 1 — `data-start` clips GSAP pre-roll (the 5-render bug)

**Symptom.** A black/discoloured frame appears for ~300–500 ms at a scene boundary.
Transition-wide pacing looks correct in the code, and raising `duration` or nudging
the entrance tween does *nothing*.

**Cause.** The framework gates a clip's visibility on `data-start`. Any GSAP tween for
that clip scheduled **before** its `data-start` is simply discarded — the element is
not in the DOM yet when the timeline seeks past it. So:

```html
<div class="clip" id="s3" data-start="9.60" data-duration="4.40">   <!-- visible at 9.60 -->
```
```js
tl.fromTo("#s3", {clipPath:"inset(100% 0% 0% 0%)"},
                  {clipPath:"inset(0% 0% 0% 0%)", duration:.58}, 9.28);  // 320ms DISCARDED
```
Result: the wipe never animates; the clip pops in already-open, and the 9.28–9.60
span is whatever sits underneath (usually the page background = black).

**Fix.** `data-start` must equal (or precede) the earliest tween for that clip, and
`data-duration` must be extended to keep the clip's end where the exit expects it:

```html
<div class="clip" id="s3" data-start="9.28" data-duration="4.02">
```
Arithmetic: `data-start + data-duration` must still reach the exit-in time.

**Detection.** Do not read the code and reason about it — sample luminance across the
boundary. A working handoff ramps (e.g. 39 → 112 → 174 → 234). A clipped one drops
to ~12 and stays flat for several samples.

---

## TRAP 2 — back-to-back clip-paths leave a hole

Two scenes that each animate their own `clip-path` (outgoing collapses, incoming
reveals) produce a hole whenever the outgoing finishes before the incoming starts.

```js
tl.to("#s3", {clipPath:"polygon(0 0,0 0,0 100%,0 100%)"}, 13.26); // ends 13.80
tl.fromTo("#s4", {clipPath:"polygon(100% 0,100% 0,100% 100%,100% 100%)"},
                  {clipPath:"polygon(0 0,100% 0,100% 100%,0 100%)"}, 13.45); // opens 13.45
```
13.26→13.45 = 190 ms where S3 is partly collapsed and S4 is ~0 % open → black.

**Fix.** Overlap them. Start the incoming reveal *before* the outgoing collapse begins,
and give the reveal a slightly longer duration. With `data-start` corrected per TRAP 1,
the two clip windows then cross-fade instead of hand off:

```js
tl.to("#s3",  {clipPath:"polygon(0 0,0 0,0 100%,0 100%)", duration:.54}, 13.26);
tl.fromTo("#s4", {clipPath:"polygon(100% 0,100% 0,100% 100%,100% 100%)"},
                  {clipPath:"polygon(0 0,100% 0,100% 100%,0 100%)", duration:.62}, 13.10);
```

**Rule.** Every scene-to-scene handoff needs `entrance_start < exit_start`. Sequential
(`entrance_start >= exit_end`) always leaks.

---

## TRAP 3 — `blend=screen` bloom wrecks neutral light scenes

The threshold-gated bloom recipe from the main SKILL.md is tuned for **dark** canvases.
Applied to a light scene it shifts hue, because screen-blending lifts every channel and
the BT.709 luma weights are unequal (R 0.2126 / G 0.7152 / B 0.0722). Net effect: green
lifts least in perceived terms → the result reads **magenta**.

**Measured.** A `#F1F4FA` field (241,244,250) came back (254,238,255). R +17, G −3, B +7.

**What does NOT fix it.** Raising the threshold (210 → 230 → 246) only shrinks the
artefact; it never reaches zero because *every* pixel above threshold still screen-blends.
Isolating with `-t 4` segment tests also misleads: stranger `blend` behaviour appears
once the full-length encode runs, so short test segments can pass while the delivered
file fails.

**Fix.** For mixed light/dark pieces, drop the bloom node entirely and grade instead:

```bash
-vf "eq=contrast=1.04:brightness=0.003:saturation=1.05,unsharp=5:5:0.4:5:5:0.0"
```
Verified neutral after: (237,243,248) against a 241,244,250 target.

**If bloom is genuinely required**, restrict it to the dark segments only — split the
filtergraph by time (`enable='between(t,a,b)'`) instead of applying it globally.

---

## TRAP 4 — CSS `filter: blur()` under screenshot capture

`tl.to("#s4", {filter:"blur(9px)"})` as a "camera push-through" transition neither
renders reliably under the screenshot capture path nor is cheap at 1080×1920. The
transition reads as a hard cut.

**Fix.** Push with `scale` (transform, cheap and seek-safe) plus an overlay flash:

```js
tl.to("#s4", {scale:1.18, duration:.50, ease:"power3.in"}, 29.70);
tl.fromTo("#flash", {opacity:0}, {opacity:.82, duration:.18}, 30.02);
```
Verify the push actually happened by measuring content extent, not by eyeballing:
track the x-range of high-variance columns across the exit — a real push widens it
(1049 → 1056 → 1079 px).

---

## TRAP 5 — animating layout properties

Lint rejects `top` / `left` / `width` / `height` tweens (`gsap_non_transform_motion`):
they snap to integer device pixels and stutter under seek-by-frame capture.

**Fix.** Position the element once, then animate `y`/`x`:
```js
tl.set("#s4Sel", {top:0, y:126});
tl.fromTo("#s4Sel", {opacity:0, y:126}, {opacity:1, y:348, duration:.34}, T);
```

---

## Verification loop that actually converges

Rendering at delivery quality to check a fix is a 25-minute feedback loop per attempt.
Use the ladder:

1. `npx hyperframes check` — free. Catches lint, contrast, overlap, type floor.
2. **15 fps `--quality draft` render (~4 min)** — sample the disputed boundary with
   `ffmpeg -ss T -frames:v 1` and print mean luminance + max. Confirm the *shape* of the
   fix (does it ramp?) before paying for the real render.
3. Delivery fps (Afiq default 24) `--quality delivery` + post-chain — only once step 2 passes.

Skipping step 2 is what turned one bug into five renders.

---

## Bookkeeping gotcha

`hyperframes render` writes the output only at the very end. Killing the process
mid-capture leaves no `.mp4` — check `ls renders/` before assuming a previous attempt
produced anything, and never report a render as done based on the process having started.
