#!/usr/bin/env python3
"""
9:16 social safe-zone probe — run on EXPORTED frames, not the DOM.

Usage:
    python3 safe_zone_probe.py <frames_dir_or_glob> [--width 1080] [--height 1920]

Flags only TEXT-like pixels (local high-pass) so deliberate device-mockup bleed off the
right edge is not confused with text breaching the caption strip. Triage every hit by eye
before moving layout: mockup bleed is intentional, a lockup inside the caption block is not.

Safe zones applied (1080x1920 reference, AUTO-SCALED from the real frame size):
    bottom 250px  -> Reels/TikTok caption + audio strip
    right  120px  -> action rail (like / comment / share)
    top    220px  -> platform header + username

Non-vertical frames (h <= w) return SKIP instead of a false OK: the 9:16 zones are
meaningless on landscape, and slicing them from hardcoded numbers yields an empty
array that reads as "clean" (fixed 2026-11-05).
"""
import sys, glob, argparse
import numpy as np
from PIL import Image
import scipy.ndimage as ndi


def probe(path, w, h, open_px=250, right_px=120, top_px=220, thresh=42, blob_cap=12000):
    a = np.asarray(Image.open(path).convert("L")).astype(float)
    # DERIVE from the real frame — 9:16 zones are meaningless on a landscape export.
    # A hardcoded 1080x1920 on a 1920x1080 file slices an empty array and reports "OK",
    # which is a false pass (verified 2026-11-05).
    fh, fw = a.shape
    if fh <= fw:
        return {"path": path, "skipped": f"non-vertical {fw}x{fh}"}
    sc = fh / float(h)
    open_px, right_px, top_px = int(open_px * sc), int(right_px * sc), int(top_px * sc)
    w, h = fw, fh
    # high-pass: text and hard edges survive, gradients and soft glows fade out
    hp = np.abs(a - ndi.gaussian_filter(a, 9))
    mask = ndi.binary_opening(hp > thresh, np.ones((2, 2)))

    # drop large blobs -> device mockups / photos / bright focal shapes
    lbl, n = ndi.label(mask)
    if n:
        sizes = ndi.sum(mask, lbl, range(1, n + 1))
        mask = mask & np.isin(lbl, np.where(sizes < blob_cap)[0] + 1)

    ys, xs = np.where(mask)
    if len(ys) == 0:
        return None

    bottom_limit = h - open_px
    right_limit = w - right_px
    bad = []
    if ys.max() > bottom_limit:
        bad.append(f"BOTTOM(text to y={ys.max()}, limit {bottom_limit})")
    if xs.max() > right_limit:
        bad.append(f"RIGHT(x={xs.max()}, limit {right_limit})")
    if ys.min() < top_px:
        bad.append(f"TOP(text from y={ys.min()}, limit {top_px})")

    return {
        "path": path, "y_min": int(ys.min()), "y_max": int(ys.max()),
        "x_max": int(xs.max()),
        "px_bottom": int(mask[bottom_limit:, :].sum()),
        "px_right": int(mask[:, right_limit:].sum()),
        "breaches": bad,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target", help="frames directory or glob pattern")
    ap.add_argument("--width", type=int, default=1080)
    ap.add_argument("--height", type=int, default=None,
                    help="reference height the zone constants were authored against (default 1920)")
    ap.add_argument("--text-height", type=int, default=None,
                    help="alias for --height; use if frames are scaled down")
    args = ap.parse_args()

    # --text-height was dead: `args.height or args.text_height` never fell through because
    # --height had a non-None default of 1920. Both flags now default to None and resolve
    # to the 1920 reference, so either one actually works (fixed 2026-11-05).
    ref_h = args.text_height or args.height or 1920

    if any(c in args.target for c in "*?["):
        files = sorted(glob.glob(args.target))
    else:
        files = sorted(glob.glob(f"{args.target}/*.png") + glob.glob(f"{args.target}/*.jpg"))

    if not files:
        print("no frames found for", args.target)
        return 1

    fails = 0
    for f in files:
        r = probe(f, args.width, ref_h)
        name = f.rsplit("/", 1)[-1]
        if r is not None and r.get("skipped"):
            print(f"{name:32s} SKIP {r['skipped']}")
            continue
        if r is None:
            print(f"{name:32s} no text detected")
            continue
        if r["breaches"]:
            fails += 1
            print(f"{name:32s} y={r['y_min']}-{r['y_max']:<5d} x_max={r['x_max']:<5d} "
                  f"bottom_px={r['px_bottom']:<6d} right_px={r['px_right']:<5d} "
                  f"⚠ {' + '.join(r['breaches'])}")
        else:
            print(f"{name:32s} y={r['y_min']}-{r['y_max']:<5d} x_max={r['x_max']:<5d} OK")

    print(f"\n{fails}/{len(files)} frames flagged. Triage before patching:")
    print("  - device mockup bleeding off an edge  -> intentional breakout, leave it")
    print("  - lockup / paragraph / footer chip    -> real breach, raise it")
    return 0


if __name__ == "__main__":
    sys.exit(main())
