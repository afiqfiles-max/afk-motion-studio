/* motion-rig.js — seek-safe motion primitives for HyperFrames + GSAP compositions.
 * Copy into the project (scripts/new_project.sh does it) and load BEFORE the timeline script:
 *   <script src="lib/motion-rig.js"></script>
 * Everything here is a pure function of time/progress: no clocks, no unseeded random,
 * no frame-accumulated state. Safe for random-access seek and parallel frame capture.
 */
(function (global) {
  "use strict";

  // ---------- 1. Closed-form damped spring (unit step response, 0 -> 1) ----------
  const PRESETS = {
    snappy: { stiffness: 210, damping: 22, mass: 0.8 },   // UI, cards, titles: no wild bounce
    hero:   { stiffness: 160, damping: 15, mass: 0.9 },   // hero: small overshoot, physical objects only (never text/UI/numbers, HF docs)
    camera: { stiffness: 90,  damping: 20, mass: 1.2 },   // camera push / pan: heavy, cinematic
    soft:   { stiffness: 120, damping: 18, mass: 1.0 },
  };

  function cfgOf(c) { return typeof c === "string" ? PRESETS[c] : Object.assign({}, PRESETS.snappy, c || {}); }

  function spring(t, c) {
    const { stiffness: k, damping: d, mass: m } = cfgOf(c);
    if (t <= 0) return 0;
    const w0 = Math.sqrt(k / m);
    const z = d / (2 * Math.sqrt(k * m));
    if (z < 1) {
      const wd = w0 * Math.sqrt(1 - z * z);
      return 1 - Math.exp(-z * w0 * t) * (Math.cos(wd * t) + (z * w0 / wd) * Math.sin(wd * t));
    }
    return 1 - Math.exp(-w0 * t) * (1 + w0 * t); // critically/over damped (approximated as critical)
  }

  // Time (s) after which |1 - spring| stays below eps. Deterministic scan, cached.
  const settleCache = {};
  function settleTime(c, eps) {
    eps = eps || 0.002;
    const key = JSON.stringify(cfgOf(c)) + eps;
    if (settleCache[key] != null) return settleCache[key];
    let last = 0;
    for (let i = 1; i <= 6000; i++) { const t = i / 1000; if (Math.abs(1 - spring(t, c)) > eps) last = t; }
    return (settleCache[key] = Math.max(0.05, last + 0.001));
  }

  // GSAP-compatible ease built from the spring. Use with duration = settleTime(cfg).
  //   tl.to(el, { y: 0, duration: R.settle("hero"), ease: R.springEase("hero") }, t)
  function springEase(c) {
    const T = settleTime(c);
    const end = spring(T, c);
    return function (p) { return p >= 1 ? 1 : spring(p * T, c) / end; };
  }

  // Retargeted value by superposition: keyframes [{time, value}] -> value at t.
  function retarget(t, keyframes, c) {
    let v = keyframes[0].value;
    for (let i = 1; i < keyframes.length; i++) {
      const dt = t - keyframes[i].time;
      if (dt > 0) v += (keyframes[i].value - keyframes[i - 1].value) * spring(dt, c);
    }
    return v;
  }

  // ---------- 2. Seeded PRNG ----------
  function mulberry32(seed) {
    let s = seed >>> 0;
    return function () {
      s = (s + 0x6D2B79F5) >>> 0;
      let t = s;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  // ---------- 3. Timing helpers ----------
  // Beat grid: beat(n) -> seconds at bpm, with optional offset (first downbeat).
  function beatGrid(bpm, offset) { const spb = 60 / bpm; return function (n) { return (offset || 0) + n * spb; }; }
  // Minimum dead-still hold for a landed line: 0.5s + 0.3s per word.
  function holdFor(text) { return 0.5 + 0.3 * String(text).trim().split(/\s+/).length; }
  // Visual lead before a spoken cue (anticipation 60–80ms).
  const LEAD = 0.07;

  // ---------- 4. Direct-manipulation cursor ----------
  // The cursor element should contain an inner node for scale so x/y and scale never fight:
  //   <div id="cur" class="cursor"><div class="cursor-body">...svg...</div></div>
  // move(): curved path by giving x and y different eases (classic AE arc trick), with
  // anticipation (pull back a few px opposite the direction before launching).
  function cursorMove(tl, sel, from, to, t, dur) {
    dur = dur || 0.7;
    const dx = to.x - from.x, dy = to.y - from.y;
    const len = Math.hypot(dx, dy) || 1;
    const ax = from.x - (dx / len) * 6, ay = from.y - (dy / len) * 6; // anticipation 6px
    tl.fromTo(sel, { x: from.x, y: from.y }, { x: ax, y: ay, duration: 0.12, ease: "power2.out" }, t);
    tl.to(sel, { x: to.x, duration: dur, ease: "power3.inOut" }, t + 0.12);
    tl.to(sel, { y: to.y, duration: dur, ease: "sine.inOut" }, t + 0.12);
    return t + 0.12 + dur;
  }
  // hover: +8% ; press: 0.85 within ~70ms (2 frames @24fps), release back to hover scale.
  function cursorHover(tl, bodySel, t) { tl.to(bodySel, { scale: 1.08, duration: 0.18, ease: "power2.out" }, t); return t + 0.18; }
  function cursorClick(tl, bodySel, t, rippleSel) {
    tl.to(bodySel, { scale: 0.85, duration: 0.07, ease: "power2.in" }, t);
    tl.to(bodySel, { scale: 1.0, duration: 0.32, ease: springEase("snappy") }, t + 0.07);
    if (rippleSel) tl.fromTo(rippleSel, { scale: 0.2, opacity: 0.55 }, { scale: 1.6, opacity: 0, duration: 0.45, ease: "expo.out" }, t + 0.03);
    return t + 0.07;
  }

  // ---------- 5. Reveals that are NOT opacity fades ----------
  // Split-line reveal: the text rises from behind a hard mask line. Wrap text in
  // <span class="mask"><span class="rise">WORD</span></span> with .mask{display:inline-block;overflow:hidden}
  function riseFromLine(tl, sel, t, opts) {
    opts = opts || {};
    tl.fromTo(sel, { yPercent: 110, rotate: opts.rotate || 4 },
      { yPercent: 0, rotate: 0, duration: settleTime(opts.spring || "snappy"), ease: springEase(opts.spring || "snappy"), stagger: opts.stagger || 0.06 }, t);
  }
  // Iris from a point (e.g. the cursor click) using a CSS variable radius (lint-safe).
  // CSS: #el { clip-path: circle(var(--r, 0px) at var(--cx, 50%) var(--cy, 50%)); }
  function irisOpen(tl, sel, t, cx, cy, toR, dur) {
    tl.set(sel, { "--cx": cx + "px", "--cy": cy + "px" }, t);
    tl.fromTo(sel, { "--r": "0px" }, { "--r": (toR || 2400) + "px", duration: dur || 0.8, ease: "expo.out" }, t);
  }
  // SVG stroke draw-on (signature doodles, blueprint lines). Generous dash constant.
  function drawStroke(tl, sel, t, dur, dash) {
    dash = dash || 2000;
    tl.fromTo(sel, { strokeDasharray: dash, strokeDashoffset: dash }, { strokeDashoffset: 0, duration: dur || 0.85, ease: "power2.inOut" }, t);
  }

  // ---------- 6. Camera rig ----------
  // Nest: #cam-push > #cam-drift > world. One camera move at a time: push() refuses to
  // schedule a move overlapping the previous one (throws so the bug is caught at build).
  function cameraRig(tl, pushSel) {
    let busyUntil = -1;
    return {
      push: function (t, vars, dur, preset) {
        if (t < busyUntil - 1e-6) throw new Error("cameraRig: two camera moves overlap at t=" + t);
        dur = dur || settleTime(preset || "camera");
        tl.to(pushSel, Object.assign({ duration: dur, ease: springEase(preset || "camera") }, vars), t);
        busyUntil = t + dur;
        return busyUntil;
      },
    };
  }
  // Slow parallax drift for a layer set: depth 0.4 (bg) / 1.0 (mid) / 1.4 (fg).
  function parallaxDrift(tl, layers, t0, t1, px) {
    layers.forEach(function (l) {
      tl.fromTo(l.sel, { x: 0, y: 0 }, { x: -(px || 40) * l.depth, y: -(px || 40) * 0.35 * l.depth, duration: t1 - t0, ease: "sine.inOut" }, t0);
    });
  }

  // ---------- 7. Film grain (seeded, stepped at 12 fps so it "boils" like film) ----------
  // Needs an oversized grain layer: <div id="grain" class="grain"></div> (see grainCSS()).
  function grainBoil(tl, sel, duration, seed, fps) {
    const r = mulberry32(seed || 7); const step = 1 / (fps || 12);
    for (let t = 0; t < duration; t += step) tl.set(sel, { x: Math.round((r() - 0.5) * 200), y: Math.round((r() - 0.5) * 200) }, t);
  }
  function grainSVG(opacity) {
    return "url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'>" +
      "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='3' stitchTiles='stitch'/>" +
      "<feColorMatrix values='0 0 0 0 0.5 0 0 0 0 0.5 0 0 0 0 0.5 0 0 0 " + (opacity || 0.5) + " 0'/></filter>" +
      "<rect width='100%' height='100%' filter='url(%23n)'/></svg>\")";
  }

  // ---------- Speed ramp: one tween, several speeds (After Effects "speed graph") ----------
  // points = [[timeFraction, progressFraction], ...] from [0,0] to [1,1]; slope between points = speed.
  // Monotone cubic (Fritsch–Carlson): smooth, never runs backwards, no overshoot. Pure function of p.
  //   ease: MotionRig.speedRamp(MotionRig.RAMPS.slowmo)   // fast in, slow-mo middle, fast out
  //   ease: MotionRig.speedRamp([[0,0],[0.2,0.6],[0.8,0.7],[1,1]])
  const RAMPS = {
    slowmo:   [[0, 0], [0.25, 0.4], [0.75, 0.6], [1, 1]],        // ngebut, melambat di tengah (lihat objek), ngebut lagi
    punchIn:  [[0, 0], [0.15, 0.7], [1, 1]],                  // lonjakan awal lalu meluncur panjang
    windUp:   [[0, 0], [0.7, 0.12], [1, 1]],                  // ancang-ancang pelan lalu lepas
    hitHold:  [[0, 0], [0.3, 0.85], [0.85, 0.93], [1, 1]],    // sampai cepat, nyaris diam (payoff), lalu lanjut
    stutter:  [[0, 0], [0.2, 0.35], [0.3, 0.38], [0.5, 0.7], [0.6, 0.72], [1, 1]], // dua tahan sesaat (musik)
  };
  function speedRamp(points) {
    const pts = points || RAMPS.slowmo, n = pts.length;
    const xs = pts.map((q) => q[0]), ys = pts.map((q) => q[1]);
    const d = [], m = new Array(n);
    for (let i = 0; i < n - 1; i++) d.push((ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i]));
    m[0] = d[0]; m[n - 1] = d[n - 2];
    for (let i = 1; i < n - 1; i++) m[i] = d[i - 1] * d[i] <= 0 ? 0 : (d[i - 1] + d[i]) / 2;
    for (let i = 0; i < n - 1; i++) {
      if (d[i] === 0) { m[i] = m[i + 1] = 0; continue; }
      const a = m[i] / d[i], b = m[i + 1] / d[i], h = a * a + b * b;
      if (h > 9) { const t = 3 / Math.sqrt(h); m[i] = t * a * d[i]; m[i + 1] = t * b * d[i]; }
    }
    return function (p) {
      if (p <= 0) return 0; if (p >= 1) return 1;
      let i = 0; while (i < n - 2 && p > xs[i + 1]) i++;
      const h = xs[i + 1] - xs[i], t = (p - xs[i]) / h, t2 = t * t, t3 = t2 * t;
      return (2 * t3 - 3 * t2 + 1) * ys[i] + (t3 - 2 * t2 + t) * h * m[i] + (-2 * t3 + 3 * t2) * ys[i + 1] + (t3 - t2) * h * m[i + 1];
    };
  }

  global.MotionRig = {
    speedRamp, RAMPS,
    PRESETS, spring, settle: settleTime, springEase, retarget, mulberry32,
    beatGrid, holdFor, LEAD,
    cursorMove, cursorHover, cursorClick,
    riseFromLine, irisOpen, drawStroke,
    cameraRig, parallaxDrift, grainBoil, grainSVG,
  };
})(typeof window !== "undefined" ? window : globalThis);
