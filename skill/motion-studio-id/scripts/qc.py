#!/usr/bin/env python3
"""qc.py — decoded-MP4 QC for a finished motion piece. Run on the FINAL file, never on browser stills.

  ~/.local/share/motion-studio/venv/bin/python qc.py final.mp4 --out-dir qc \
      [--cuts 3.2,6.8,11.5] [--brand ~/projects/brand-kits/<brand>/brand.json] [--bg-probe t,R,G,B]

Produces (all decoded from the MP4 itself):
  sheet_3x3.png        9 evenly spaced frames, timestamp-labelled (the KB's mandatory check)
  sheet_1fps.png       every second of the piece (whole-arc read)
  cut_<t>.png          18 frames @20fps around each scene boundary (1-3 frame black flashes and
                       pops are invisible at 1fps)
  report.txt           frozen-run scan, near-empty frames, brand share-of-frame
then runs final_delivery_gate.py (empty frames, 9:16 safe zone, colour integrity).
Vision on the sheets is a LEAD generator; confirm any claim against pixels before patching.
"""
import argparse, glob, json, os, shutil, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont

GATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "final_delivery_gate.py")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def probe(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                   "stream=width,height,r_frame_rate:format=duration", "-of", "json", path])
    j = json.loads(out); s = j["streams"][0]; n, d = s["r_frame_rate"].split("/")
    return s["width"], s["height"], float(n) / float(d), float(j["format"]["duration"])


def grab(path, t, dst):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", path, "-frames:v", "1", dst], check=True)
    return dst


def sheet(frames, labels, cols, thumb_w, dst):
    ims = [Image.open(f).convert("RGB") for f in frames]
    w = thumb_w; h = int(ims[0].height * w / ims[0].width); pad = 6
    rows = (len(ims) + cols - 1) // cols
    canvas = Image.new("RGB", (cols * (w + pad) + pad, rows * (h + pad) + pad), (24, 24, 24))
    try: font = ImageFont.truetype(FONT, max(14, w // 14))
    except OSError: font = ImageFont.load_default()
    d = ImageDraw.Draw(canvas)
    for i, (im, lab) in enumerate(zip(ims, labels)):
        x = pad + (i % cols) * (w + pad); y = pad + (i // cols) * (h + pad)
        canvas.paste(im.resize((w, h), Image.LANCZOS), (x, y))
        d.rectangle([x, y, x + font.getlength(lab) + 10, y + font.size + 8], fill=(0, 0, 0))
        d.text((x + 5, y + 4), lab, fill=(255, 255, 0), font=font)
    canvas.save(dst)
    return dst


def hexrgb(h):
    h = h.lstrip("#"); return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("--out-dir", default="qc")
    ap.add_argument("--cuts", default=""); ap.add_argument("--brand", default=None, help="path ke brand.json (bukan daftar hex)")
    ap.add_argument("--bg-probe", default=None); ap.add_argument("--no-gate", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)
    W, H, fps, dur = probe(a.video)
    rep = [f"video {a.video}: {W}x{H} @ {fps:.2f}fps, {dur:.2f}s"]
    tmp = tempfile.mkdtemp()
    try:
        ts = [dur * (i + 0.5) / 9 for i in range(9)]
        fr = [grab(a.video, t, f"{tmp}/n{i}.png") for i, t in enumerate(ts)]
        sheet(fr, [f"t={t:.2f}" for t in ts], 3, 360 if H > W else 480, f"{a.out_dir}/sheet_3x3.png")

        # full 4fps dump once: 1fps sheet + frozen-run + empty scan + brand share
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", a.video, "-vf", "fps=4,scale=270:-1", f"{tmp}/d_%05d.png"], check=True)
        dump = sorted(glob.glob(f"{tmp}/d_*.png"))
        sec = dump[2::4]
        sheet(sec, [f"{i}s" for i in range(len(sec))], 8 if H > W else 6, 180 if H > W else 260, f"{a.out_dir}/sheet_1fps.png")

        arr = [np.asarray(Image.open(f).convert("RGB")).astype(np.int16) for f in dump]
        frozen, run = [], 0
        for i in range(1, len(arr)):
            if np.abs(arr[i] - arr[i - 1]).mean() < 0.15: run += 1
            else:
                if run >= 8: frozen.append(((i - run - 1) / 4, (i - 1) / 4))
                run = 0
        if run >= 8: frozen.append(((len(arr) - run - 1) / 4, (len(arr) - 1) / 4))
        rep.append("frozen runs >=2s (intentional holds are fine; a frozen MID-scene is a bug): " +
                   (", ".join(f"{x:.2f}-{y:.2f}s" for x, y in frozen) or "none"))
        flat = [i / 4 for i, f in enumerate(arr) if f.std() < 4]
        rep.append("near-flat frames (std<4, possible blank/flash): " + (", ".join(f"{t:.2f}s" for t in flat[:20]) or "none"))

        if a.brand and not os.path.isfile(os.path.expanduser(a.brand)):
            rep.append(f"brand dilewati: {a.brand} bukan file brand.json")
        elif a.brand:
            b = json.load(open(os.path.expanduser(a.brand))); pal = b.get("palette", {})
            shares = {}
            for k, hx in pal.items():
                c = hexrgb(hx); shares[k] = np.mean([(np.abs(f - c).sum(axis=2) < 60).mean() * 100 for f in arr])
            top = sorted(shares.items(), key=lambda x: -x[1])
            rep.append("brand share-of-frame avg %: " + ", ".join(f"{k} {v:.1f}" for k, v in top))
            yel = max(v for k, v in shares.items() if "yellow" in k or "amber" in k) if any("yellow" in k or "amber" in k for k in shares) else None
            if yel is not None:
                rep.append(f"  accent (yellow/amber) best {yel:.1f}% -> " + ("OK" if yel >= 10 else "LOW: brand accent <10% reads as decoration, not identity"))

        for c in filter(None, a.cuts.split(",")):
            t = float(c); start = max(0, t - 0.45)
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{start:.3f}", "-i", a.video, "-t", "0.9", "-vf", "fps=20,scale=200:-1", f"{tmp}/c_%03d.png"], check=True)
            cf = sorted(glob.glob(f"{tmp}/c_*.png"))[:18]
            sheet(cf, [f"{start + i / 20:.2f}" for i in range(len(cf))], 6, 200, f"{a.out_dir}/cut_{t:.2f}.png")
            for f in cf: os.remove(f)
        open(f"{a.out_dir}/report.txt", "w").write("\n".join(rep) + "\n")
        print("\n".join(rep)); print(f"sheets -> {a.out_dir}/")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    if not a.no_gate and os.path.exists(GATE):
        cmd = [sys.executable, GATE, a.video] + (["--bg-probe", a.bg_probe] if a.bg_probe else [])
        print("== final_delivery_gate =="); r = subprocess.run(cmd)
        sys.exit(r.returncode)


if __name__ == "__main__":
    main()
