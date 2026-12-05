#!/usr/bin/env python3
"""Render dengan motion blur sub-frame buatan sendiri, untuk komposisi berkamera 3D CSS (2026-12-03).

Kenapa: motion blur bawaan HyperFrames (data-motion-blur="on") melewati elemen di bawah
preserve-3d / perspective / matrix3d (runtime 0.10.10), jadi panggung 3D tidak pernah ter-blur.
Di sini tiap frame keluaran = rata-rata N snapshot di jendela shutter 180 derajat; N adaptif dari
pergeseran gambar terukur (phase correlation), supaya celah antar-salinan <= GAP px.
Root komposisi memakai data-motion-blur="off" (blur campuran 2D/3D terlihat aneh).

Pakai (venv python, dari akar proyek atau dengan --project):
  snaprender_mb.py base      # pass A: snapshot tengah tiap frame -> build/mb/base
  snaprender_mb.py plan      # ukur gerak -> build/mb/plan.json (N per frame)
  snaprender_mb.py preview   # base -> build/mb/preview.mp4 (bahan ref_match.py SEBELUM pass sub yang mahal)
  snaprender_mb.py sub       # pass B: sub-frame + rata-rata -> build/mb/out
  snaprender_mb.py encode    # PNG + campuran semua <audio> di index.html -> master.mp4
  snaprender_mb.py all       # base, plan, sub, encode berurutan
Bisa dilanjutkan: frame yang sudah ada dilewati. index.html berubah = tolak (hapus build/mb dulu).
Uji potongan: RANGE=a:b (indeks frame) + MB_DIR=/tmp/... supaya tidak mencampur render penuh.

Biaya terukur (proyek lirik v3, 1440x1080, 21,2 dtk, 509 frame): base 39 mnt, sub 94 mnt (364 frame ber-blur,
1157 sub-frame). Selalu run_in_background dengan timeout 7200000.
"""
import argparse, glob, hashlib, json, math, os, re, shutil, subprocess, sys
import numpy as np
from PIL import Image

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('cmd', choices=['base', 'plan', 'preview', 'sub', 'encode', 'all'])
ap.add_argument('--project', default='.', help='akar proyek (berisi index.html)')
ap.add_argument('--gap', type=float, default=6.0, help='celah maks antar sub-frame (px)')
ap.add_argument('--nmax', type=int, default=16, help='batas sub-frame per frame')
ap.add_argument('--shutter', type=float, default=180, help='sudut shutter (derajat)')
ap.add_argument('--out', default='master.mp4')
A = ap.parse_args()

ROOT = os.path.abspath(A.project)
HTML = open(f'{ROOT}/index.html').read()
_root = re.search(r'<div[^>]*data-composition-id="main"[^>]*>', HTML) or sys.exit('root data-composition-id="main" tidak ada')
_attr = lambda k, d=None: (re.search(rf'{k}="([^"]+)"', _root.group(0)) or [None, d])[1]
FPS = int(float(_attr('data-fps', 24)))
DUR = float(_attr('data-duration') or sys.exit('root tanpa data-duration'))
if _attr('data-motion-blur') == 'on':
    print('PERINGATAN: root data-motion-blur="on". Snapshot memakai blur HF juga (2D saja); set "off" untuk panggung 3D.')
MB = os.environ.get('MB_DIR', f'{ROOT}/build/mb')
NF = int(round(DUR * FPS))
RNG = range(*map(int, os.environ['RANGE'].split(':'))) if os.environ.get('RANGE') else range(NF)
SHUT = A.shutter / 360 / FPS
HFV = os.environ.get('HF_VERSION', '0.10.10')
HF = ['npx', '--yes', f'hyperframes@{HFV}', 'snapshot', '--at']
BATCH = 110   # snapshot per panggilan browser (lebih besar = RAM naik)


def snap(times):
    """snapshot daftar waktu -> (folder, list PNG urut sesuai times). Satu browser per panggilan."""
    r = subprocess.run(HF + [','.join(f'{t:.5f}' for t in times)], cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'snapshot gagal:\n{r.stdout[-2000:]}\n{r.stderr[-2000:]}')
    d = max(glob.glob(f'{ROOT}/.hyperframes/artifacts/snapshots/*/'), key=os.path.getmtime)
    files = sorted(glob.glob(f'{d}frame-*.png'), key=lambda p: int(os.path.basename(p).split('-')[1]))
    if len(files) < len(times):
        sys.exit(f'frame kurang: {len(files)} < {len(times)} di {d}')
    return d, files[:len(times)]


def guard():
    """frame dari index.html lain = basi: tolak, jangan dicampur."""
    h = hashlib.sha1(HTML.encode()).hexdigest()[:16]
    os.makedirs(MB, exist_ok=True)
    f = f'{MB}/html.sha'
    if os.path.exists(f) and open(f).read() != h:
        sys.exit(f'index.html berubah sejak frame di {MB} dibuat: hapus {MB} lalu ulangi dari base')
    open(f, 'w').write(h)


def base():
    guard()
    os.makedirs(f'{MB}/base', exist_ok=True)
    todo = [i for i in RNG if not os.path.exists(f'{MB}/base/f_{i:04d}.png')]
    for k in range(0, len(todo), BATCH):
        ids = todo[k:k + BATCH]
        d, files = snap([i / FPS for i in ids])
        for i, f in zip(ids, files):
            shutil.move(f, f'{MB}/base/f_{i:04d}.png')
        shutil.rmtree(d, ignore_errors=True)
        print(f'base {k + len(ids)}/{len(todo)}', flush=True)


def gray(i, s=4):
    im = Image.open(f'{MB}/base/f_{i:04d}.png').convert('L')
    return np.asarray(im.resize((im.width // s, im.height // s), Image.BILINEAR), dtype=np.float32)


def shift(a, b):
    """pergeseran (px) a->b dengan phase correlation; ~0 bila tidak ada tekstur."""
    win = np.outer(np.hanning(a.shape[0]), np.hanning(a.shape[1]))
    X, Y = np.fft.fft2((a - a.mean()) * win), np.fft.fft2((b - b.mean()) * win)
    R = X * np.conj(Y)
    R /= np.abs(R) + 1e-6
    c = np.abs(np.fft.ifft2(R))
    y, x = np.unravel_index(np.argmax(c), c.shape)
    if y > a.shape[0] // 2: y -= a.shape[0]
    if x > a.shape[1] // 2: x -= a.shape[1]
    return math.hypot(x, y)


def motion(a, b, s=4):
    """pergeseran per frame (px, resolusi penuh): persentil 80 dari blok 3x3 + global."""
    h, w = a.shape
    v = [shift(a, b)]
    for by in range(3):
        for bx in range(3):
            ys, xs = slice(by * h // 3, (by + 1) * h // 3), slice(bx * w // 3, (bx + 1) * w // 3)
            v.append(shift(a[ys, xs], b[ys, xs]))
    return float(np.percentile(v, 80)) * s


def plan():
    ids = list(RNG)
    g = {i: gray(i) for i in ids}
    d = {i: (motion(g[i - 1], g[i]) if i - 1 in g else 0.0) for i in ids}
    out, k = [], A.shutter / 360
    for i in ids:
        m = max(d[i], d.get(i + 1, 0.0))   # gerak di sekitar frame i
        n = 1 if m * k < 3 else min(A.nmax, max(2, math.ceil(m * k / A.gap)))
        out.append({'i': i, 'move': round(m, 1), 'n': n})
    json.dump(out, open(f'{MB}/plan.json', 'w'), indent=0)
    ns = [p['n'] for p in out]
    print(f'frame dengan blur: {sum(n > 1 for n in ns)}/{len(ids)}, total sub-frame: {sum(n for n in ns if n > 1)}, '
          f'gerak maks {max(p["move"] for p in out):.0f} px/frame')


def sub():
    guard()
    os.makedirs(f'{MB}/out', exist_ok=True)
    P = json.load(open(f'{MB}/plan.json'))
    for p in P:   # frame tanpa blur: salin base
        o = f'{MB}/out/f_{p["i"]:04d}.png'
        if p['n'] == 1 and not os.path.exists(o):
            shutil.copy(f'{MB}/base/f_{p["i"]:04d}.png', o)
    jobs = [p for p in P if p['n'] > 1 and not os.path.exists(f'{MB}/out/f_{p["i"]:04d}.png')]
    k = 0
    while k < len(jobs):
        grp, times = [], []
        while k < len(jobs) and (not grp or len(times) + jobs[k]['n'] <= BATCH):
            p = jobs[k]; t0 = p['i'] / FPS
            grp.append((p, len(times)))
            times += [t0 + ((j + 0.5) / p['n'] - 0.5) * SHUT for j in range(p['n'])]
            k += 1
        d, files = snap([max(0.0, min(DUR - 0.001, t)) for t in times])
        for p, s0 in grp:
            acc = None
            for f in files[s0:s0 + p['n']]:
                a = np.asarray(Image.open(f).convert('RGB'), dtype=np.float32)
                acc = a if acc is None else acc + a
            Image.fromarray(np.clip(acc / p['n'] + 0.5, 0, 255).astype(np.uint8)).save(f'{MB}/out/f_{p["i"]:04d}.png')
        shutil.rmtree(d, ignore_errors=True)
        print(f'sub {k}/{len(jobs)} frame', flush=True)


def preview():
    """frame base -> preview.mp4 (tanpa blur, tanpa audio) untuk gerbang ref_match.py."""
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-framerate', str(FPS), '-start_number', str(RNG.start),
                    '-i', f'{MB}/base/f_%04d.png', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast',
                    '-pix_fmt', 'yuv420p', f'{MB}/preview.mp4'], check=True)
    print(f'{MB}/preview.mp4 ok')


def audio_inputs():
    """semua <audio> di index.html -> argumen ffmpeg (adelay + volume + potong durasi)."""
    ins, fl = [], []
    for tag in re.findall(r'<audio[^>]*>', HTML):
        g = lambda k, d=None: (re.search(rf'{k}="([^"]+)"', tag) or [None, d])[1]
        src = g('src')
        if not src or not os.path.exists(f'{ROOT}/{src}'):
            print(f'PERINGATAN: audio dilewati (tidak ada): {src}'); continue
        st, du, vol, ms = float(g('data-start', 0)), float(g('data-duration', DUR)), float(g('data-volume', 1)), float(g('data-media-start', 0))
        t0 = RNG.start / FPS   # RANGE: video mulai di frame RNG.start, audio digeser sama
        if st < t0:
            ms, du, st = ms + t0 - st, du - (t0 - st), t0
        if du <= 0:
            continue
        st -= t0
        j = len(ins) // 2
        ins += ['-i', f'{ROOT}/{src}']
        fl.append(f'[{j + 1}:a]atrim={ms}:{ms + du},asetpts=PTS-STARTPTS,volume={vol},adelay={int(st * 1000)}:all=1[a{j}]')
    return ins, fl


def encode():
    n = len(glob.glob(f'{MB}/out/f_*.png'))
    assert n == len(RNG), f'frame keluaran {n} != {len(RNG)}'
    ins, fl = audio_inputs()
    cmd = ['ffmpeg', '-loglevel', 'error', '-y', '-framerate', str(FPS), '-start_number', str(RNG.start),
           '-i', f'{MB}/out/f_%04d.png'] + ins
    if fl:
        k = len(fl)
        cmd += ['-filter_complex', ';'.join(fl) + ';' + ''.join(f'[a{j}]' for j in range(k)) +
                (f'amix=inputs={k}:normalize=0:duration=longest[aout]' if k > 1 else 'anull[aout]'),
                '-map', '0:v', '-map', '[aout]', '-c:a', 'aac', '-b:a', '256k']
    cmd += ['-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p',
            '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
            '-t', f'{len(RNG) / FPS:.4f}', '-movflags', '+faststart', os.path.join(ROOT, A.out)]
    subprocess.run(cmd, check=True)
    print(f'{A.out} ok ({len(RNG)} frame, {len(fl)} audio)')


if __name__ == '__main__':
    steps = {'base': [base], 'plan': [plan], 'preview': [preview], 'sub': [sub], 'encode': [encode],
             'all': [base, plan, sub, encode]}[A.cmd]
    for s in steps:
        s()
