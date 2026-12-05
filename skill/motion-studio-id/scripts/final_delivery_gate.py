#!/usr/bin/env python3
"""
Final delivery gate for a rendered motion piece.

Runs the three programmatic probes that vision CANNOT be trusted for, on the
EXPORTED file (post-mux). Run this BEFORE claiming a video is done.

Usage:
    python3 final_delivery_gate.py OUT.mp4 [--fps 3] [--width 1080] [--height 1920]
                               [--bg-probe 11.0,237,243,248]

Probes:
  1. EMPTY FRAME      - high-pass text mask; flags frames with almost no content.
                        Also reports max() so dark-but-full scenes are not
                        misread as blank (the classic vision false positive).
  2. SAFE ZONE        - text intruding into platform chrome zones.
                        bottom 250px = Reels caption/audio, right 120px = rail.
                        Device mockup bleed is intentional -> classify before patching.
  3. COLOUR INTEGRITY - optional. Pass --bg-probe t,R,G,B with the expected
                        background of a known patch; reports delta. >12 in any
                        channel means a post-chain filter destroyed the colour
                        (typically blend=screen bloom on a light canvas).

Exit code 1 if any probe finds a hard defect, else 0.
"""
import argparse
import glob
import os
import shutil
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image

try:
    import scipy.ndimage as ndi
except ImportError:
    sys.exit("pip install scipy pillow numpy")

# --- thresholds (tuned on 1080x1920 vertical, 2026-11) ---
EMPTY_CONTENT_PX = 3000
EMPTY_MAX_LUM = 70          # a real scene almost always has some bright pixel
SAFE_BOTTOM_PX = 1670       # bottom 250px of 1920 = caption/audio strip
SAFE_RIGHT_PX = 960         # right 120px of 1080 = action rail
SAFE_TOLERANCE = 2500       # px of text allowed inside the strip before flagging
COLOUR_DELTA = 12           # per-channel delta that counts as a visible shift


def dump_frames(video, fps, outdir):
    os.makedirs(outdir, exist_ok=True)
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", video, "-vf", f"fps={fps}",
         os.path.join(outdir, "p_%04d.png")],
        check=True,
    )
    return sorted(glob.glob(os.path.join(outdir, "p_*.png")))


def probe_frames(files, safe_bottom, safe_right):
    empties, unsafe = [], []
    for i, f in enumerate(files):
        t = round(i / 3.0, 2)
        g = np.asarray(Image.open(f).convert("L")).astype(float)
        hp = np.abs(g - ndi.gaussian_filter(g, 9))
        content = int((hp > 34).sum())
        max_lum = float(g.max())

        if content < EMPTY_CONTENT_PX and max_lum < EMPTY_MAX_LUM:
            empties.append((t, content, round(max_lum)))

        tm = ndi.binary_opening(hp > 42, np.ones((2, 2)))
        if tm.any():
            lbl, n = ndi.label(tm)
            sizes = ndi.sum(tm, lbl, range(1, n + 1))
            tm = tm & np.isin(lbl, np.where(sizes < 12000)[0] + 1)
        nb = int(tm[safe_bottom:, :].sum())
        nr = int(tm[:, safe_right:].sum())
        if nb > SAFE_TOLERANCE:
            unsafe.append((t, "bottom", nb))
        if nr > SAFE_TOLERANCE:
            unsafe.append((t, "right", nr))
    return empties, unsafe


def probe_colour(files, spec):
    t, er, eg, eb = spec
    idx = min(int(round(t * 3)), len(files) - 1)
    a = np.asarray(Image.open(files[idx]).convert("RGB")).astype(int)
    patch = a[180:260, 900:1040].reshape(-1, 3).mean(axis=0)
    exp = np.array([er, eg, eb], float)
    delta = patch - exp
    return t, patch, exp, delta


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--fps", type=int, default=3)
    ap.add_argument("--bg-probe", default=None,
                    help="t,R,G,B expected background patch, e.g. 11.0,237,243,248")
    args = ap.parse_args()

    tmp = tempfile.mkdtemp(prefix="gate_")
    fails = 0
    try:
        files = dump_frames(args.video, args.fps, tmp)
        print(f"dumped {len(files)} frames @ {args.fps}fps from {args.video}")

        empties, unsafe = probe_frames(files, SAFE_BOTTOM_PX, SAFE_RIGHT_PX)

        print("\n=== PROBE 1: empty / near-black frames ===")
        if empties:
            fails += 1
            for t, c, m in empties:
                print(f"  ✗ t={t}s content_px={c} max_lum={m}")
            print("  -> open each frame at full res before patching; a dark terminal")
            print("     scene has content but scores low on naive thresholds.")
        else:
            print("  NONE ✓")

        print("\n=== PROBE 2: safe-zone intrusion ===")
        if unsafe:
            for t, edge, px in unsafe:
                print(f"  ? t={t}s {edge} strip px={px}")
            print("  -> CLASSIFY: device-mockup bleed = intentional; lockup/paragraph")
            print("     inside the strip = real breach. Only patch the latter.")
        else:
            print("  NONE ✓")

        if args.bg_probe:
            t, er, eg, eb = [float(x) for x in args.bg_probe.split(",")]
            t, patch, exp, delta = probe_colour(files, (t, er, eg, eb))
            print(f"\n=== PROBE 3: colour integrity @ t={t}s ===")
            print(f"  measured {patch.round(1)}  expected {exp.round(0)}  delta {delta.round(1)}")
            if np.abs(delta).max() > COLOUR_DELTA:
                fails += 1
                print("  ✗ ✗ COLOUR SHIFTED — post-chain filter destroyed the canvas.")
                print("     Usual cause: blend=screen bloom on a light background.")
                print("     Fix: drop bloom, use eq/unsharp grade only.")
            else:
                print("  ✓ colour preserved")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print(f"\n{'FAIL — fix before delivery' if fails else 'GATE PASSED (probes only; vision audit still required)'}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
