#!/usr/bin/env python3
"""synth_score.py — code-composed music bed + beat-locked SFX (no paid audio APIs, deterministic).

  ~/.local/share/motion-studio/venv/bin/python synth_score.py --dur 20 --bpm 120 --out bed.wav \
      [--key A --mood bright|warm|tense] [--cues "whoosh@1.2,click@3.4,hit@5.0,tick@6.1,rise@9.0"] \
      [--sfx-out sfx.wav] [--intro-bars 1] [--outro 1.5] [--seed 7]

Outputs 48 kHz stereo WAV. --sfx-out writes the SFX on their own track (recommended: place
bed and SFX as separate <audio> elements so HyperFrames can duck the bed under a VO and the
SFX stay crisp). Without --sfx-out the SFX are mixed into the bed.
The bed is a placeholder-grade score: honest, tight, on-grid. Swap in a licensed track
whenever the brief has one.
"""
import argparse, math, wave
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
NOTE = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
PROG = {  # scale degrees (semitones from root) for 4-bar loops
    "bright": [[0, 4, 7, 11], [9, 12, 16, 19], [5, 9, 12, 16], [7, 11, 14, 17]],   # I maj7 - vi - IV - V
    "warm":   [[0, 4, 7, 14], [5, 9, 12, 16], [9, 12, 16, 19], [7, 11, 14, 17]],   # I - IV - vi - V
    "tense":  [[0, 3, 7, 10], [8, 12, 15, 19], [5, 8, 12, 15], [7, 10, 14, 17]],   # i - VI - iv - v
}


def hz(semi_from_a4):
    return 440.0 * 2 ** (semi_from_a4 / 12)


def lp(x, f):
    return sosfilt(butter(2, f, "low", fs=SR, output="sos"), x)


def hp(x, f):
    return sosfilt(butter(2, f, "high", fs=SR, output="sos"), x)


def env(n, a, r):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nr: e[-nr:] *= np.linspace(1, 0, nr)
    return e


def place(buf, sig, t):
    i = int(t * SR)
    if i >= len(buf): return
    j = min(len(buf), i + len(sig))
    buf[i:j] += sig[: j - i]


def kick():
    n = int(0.35 * SR); t = np.arange(n) / SR
    f = 50 + 90 * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)


def hat(rng):
    n = int(0.06 * SR); return hp(rng.standard_normal(n), 7000) * np.exp(-np.arange(n) / SR * 70) * 0.25


def sfx(kind, rng):
    if kind == "whoosh":
        n = int(0.55 * SR); t = np.arange(n) / SR; x = rng.standard_normal(n)
        sweep = np.concatenate([lp(x[: n // 2], 1800), lp(x[n // 2:], 5200)])
        return hp(sweep, 300) * np.sin(np.pi * t / t[-1]) ** 2 * 0.55
    if kind == "click":
        n = int(0.05 * SR); t = np.arange(n) / SR
        return (np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 160) + hp(rng.standard_normal(n), 3000) * np.exp(-t * 300) * 0.3) * 0.6
    if kind == "hit":
        n = int(0.9 * SR); t = np.arange(n) / SR
        sub = np.sin(2 * np.pi * np.cumsum(38 + 60 * np.exp(-t * 18)) / SR) * np.exp(-t * 4.5)
        return (sub + lp(rng.standard_normal(n), 900) * np.exp(-t * 14) * 0.35) * 0.9
    if kind == "tick":
        n = int(0.03 * SR); t = np.arange(n) / SR
        return np.sin(2 * np.pi * 3600 * t) * np.exp(-t * 260) * 0.35
    if kind == "rise":
        n = int(1.2 * SR); t = np.arange(n) / SR; x = rng.standard_normal(n)
        return hp(x, 600) * (t / t[-1]) ** 2.2 * 0.35
    if kind == "pop":
        n = int(0.12 * SR); t = np.arange(n) / SR
        return np.sin(2 * np.pi * np.cumsum(900 - 500 * t / t[-1]) / SR) * np.exp(-t * 40) * 0.5
    raise SystemExit(f"unknown sfx '{kind}' (whoosh, click, hit, tick, rise, pop)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dur", type=float, required=True)
    ap.add_argument("--bpm", type=float, default=120)
    ap.add_argument("--key", default="A")
    ap.add_argument("--mood", default="bright", choices=PROG)
    ap.add_argument("--cues", default="")
    ap.add_argument("--out", required=True)
    ap.add_argument("--sfx-out", default=None)
    ap.add_argument("--intro-bars", type=int, default=1, help="bars before drums enter")
    ap.add_argument("--outro", type=float, default=1.5, help="seconds of drums-out tail at the end")
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    N = int(a.dur * SR); spb = 60 / a.bpm; bar = 4 * spb
    root = NOTE[a.key.upper()] - 9 - 12  # semitones from A4, one octave down
    pad = np.zeros(N); bass = np.zeros(N); drums = np.zeros(N)

    t_bar, i = 0.0, 0
    while t_bar < a.dur:
        chord = PROG[a.mood][i % 4]; n = int(bar * SR); t = np.arange(n) / SR
        p = sum(np.sin(2 * np.pi * hz(root + s) * t + k) + 0.35 * np.sin(2 * np.pi * hz(root + s) * 2.003 * t)
                for k, s in enumerate(chord))
        place(pad, p * env(n, 0.25, 0.3) * 0.11, t_bar)
        for b in range(8):  # eighth-note bass pulse on chord root
            nb = int(spb / 2 * SR); tb = np.arange(nb) / SR
            place(bass, np.sin(2 * np.pi * hz(root - 12 + chord[0]) * tb) * np.exp(-tb * 7) * 0.32, t_bar + b * spb / 2)
        t_bar += bar; i += 1

    drums_end = a.dur - a.outro
    beat_t = a.intro_bars * bar
    while beat_t < drums_end:
        place(drums, kick() * 0.85, beat_t)
        place(drums, hat(rng), beat_t + spb / 2)
        beat_t += spb

    bed = lp(pad, 2600) + lp(bass, 400) + drums
    sfx_buf = np.zeros(N)
    for c in filter(None, (s.strip() for s in a.cues.split(","))):
        kind, t = c.split("@"); place(sfx_buf, sfx(kind, rng), float(t))

    fade = env(N, 0.4, 1.2)
    def write(path, mono, width=0.18):
        mono = mono / (np.max(np.abs(mono)) + 1e-9) * 0.89  # peak -1 dBFS; loudness is set at final mux
        d = int(0.012 * SR)  # tiny Haas offset for width
        L = mono; R = np.concatenate([np.zeros(d), mono[:-d]]) * (1 - width) + mono * width
        st = (np.stack([L, R], 1) * 32767).astype("<i2")
        with wave.open(path, "wb") as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
    if a.sfx_out:
        write(a.out, bed * fade); write(a.sfx_out, sfx_buf, width=0.0)
    else:
        write(a.out, bed * fade + sfx_buf)
    print(f"bed={a.out} dur={a.dur}s bpm={a.bpm} key={a.key} mood={a.mood} beats={int(a.dur/spb)} "
          f"cues={len([c for c in a.cues.split(',') if c.strip()])}" + (f" sfx={a.sfx_out}" if a.sfx_out else ""))


if __name__ == "__main__":
    main()
