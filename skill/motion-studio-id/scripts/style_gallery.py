#!/usr/bin/env python3
"""style_gallery.py — render demo tiap kit gaya (lib/styles/s*.py) jadi satu lembar contoh, sekaligus uji regresi.

  venv-python style_gallery.py [S12 S13 ...] [--out DIR] [--hf 0.10.10]
Tanpa daftar = semua kit. Hasil: <out>/GALLERY.jpg (baris per gaya, 3 frame per baris, berlabel) + frame PNG.
Default out: ~/projects/motion-studio/style-library/_gallery. Proyek sementara per ukuran kanvas di <out>/proj/WxH
(aset demo disalin; kit menyatakan SIZE = (w, h), default 1080x1920).
Proyek sementara dihapus bila lolos (--keep untuk menyimpan). Exit 1 bila ada kit yang gagal dibangun, snapshot gagal, atau frame hampir kosong (satu warna).
"""
import argparse
import glob
import importlib
import os
import re
import shutil
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

SK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, f'{SK}/lib')
from styles import _base as B  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('styles', nargs='*')
ap.add_argument('--out', default=os.path.expanduser('~/projects/motion-studio/style-library/_gallery'))
ap.add_argument('--keep', action='store_true', help='simpan proyek sementara <out>/proj (default dihapus bila lolos)')
ap.add_argument('--hf', default=os.environ.get('HF_VERSION', '0.10.10'))
A = ap.parse_args()

mods = sorted(os.path.basename(p)[:-3] for p in glob.glob(f'{SK}/lib/styles/s[0-9]*_*.py'))
want = [s.lower() for s in A.styles]
mods = [m for m in mods if not want or m.split('_')[0] in want]
if not mods:
    sys.exit(f'tidak ada kit cocok: {A.styles}')

env = dict(os.environ, NODE_OPTIONS=os.environ.get('NODE_OPTIONS', '--max-old-space-size=2048'))
mods_by_size = {}
for m in mods:
    try:
        mods_by_size.setdefault(getattr(importlib.import_module(f'styles.{m}'), 'SIZE', (1080, 1920)), []).append(m)
    except Exception as e:
        print(f'GAGAL impor {m}: {type(e).__name__}: {e}')
rows, bad = [], 0   # rows: (modul, [path frame x3])
shutil.rmtree(f'{A.out}/proj', ignore_errors=True)
for (w, h), group in mods_by_size.items():
    # satu proyek sementara per ukuran kanvas (HF: satu ukuran per index.html)
    P = f'{A.out}/proj/{w}x{h}'
    os.makedirs(f'{P}/assets', exist_ok=True)
    shutil.copytree(f'{SK}/assets/demo', f'{P}/assets/demo')  # server snapshot HF tidak mengikuti symlink
    B.init(root=P, w=w, h=h)
    built, t = [], 0.0
    for m in group:
        try:
            t0 = t
            t = importlib.import_module(f'styles.{m}').demo(t0)
            built.append((m, t0, t))
        except Exception as e:  # satu kit rusak jangan menghentikan yang lain
            print(f'GAGAL bangun {m}: {type(e).__name__}: {e}')
            bad += 1
    if not built:
        continue
    B.index(round(t, 2), bg='#000', title='gallery kit gaya')
    print(f'{w}x{h}: {len(built)} kit, total {t:.1f} dtk')
    ats = [round(a + (b - a) * f, 2) for _, a, b in built for f in (.3, .62, .93)]
    r = subprocess.run(['npx', '--yes', f'hyperframes@{A.hf}', 'snapshot', '--at', ','.join(map(str, ats))],
                       cwd=P, capture_output=True, text=True, env=env)
    m_ = re.findall(r'/\S*contact-sheet[-0-9]*\.jpg', r.stdout + r.stderr)
    if r.returncode or not m_:
        print((r.stdout + r.stderr)[-1500:])
        print(f'GAGAL snapshot {w}x{h}')
        bad += 1
        continue
    src = os.path.dirname(m_[-1])
    got = {round(float(re.search(r'-at-([\d.]+)s', p).group(1)), 2): p for p in glob.glob(f'{src}/frame-*-at-*.png')}
    miss = [x for x in ats if x not in got]
    if miss:
        print(f'GAGAL {w}x{h}: frame tidak ada untuk detik {miss}')
        bad += 1
        continue
    for k, (m, _, _) in enumerate(built):   # HF bisa menambah frame ekstra: pakai yang diminta saja
        rows.append((m, [got[x] for x in ats[k * 3:k * 3 + 3]]))
if not rows:
    sys.exit('GALLERY GAGAL: tidak ada kit yang terbangun')
rows.sort()

try:
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
    small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 17)
except OSError:
    font = small = ImageFont.load_default()
LW, TH = 230, 520   # tinggi baris tetap; lebar thumbnail ikut rasio kanvas
sizes = []
for m, fr in rows:
    w0, h0 = Image.open(fr[0]).size
    sizes.append(round(TH * w0 / h0))
sheet = Image.new('RGB', (LW + 3 * (max(sizes) + 10) + 10, len(rows) * (TH + 20) + 20), (18, 18, 18))
d = ImageDraw.Draw(sheet)
os.makedirs(f'{A.out}/frames', exist_ok=True)
for i, ((m, fr), TW) in enumerate(zip(rows, sizes)):
    y = 20 + i * (TH + 20)
    d.text((14, y + 10), m.split('_')[0].upper(), fill=(255, 255, 255), font=font)
    d.text((14, y + 46), m.split('_', 1)[1].replace('_', ' ')[:22], fill=(170, 170, 170), font=small)
    for j, p in enumerate(fr):
        im = Image.open(p).convert('RGB')
        sd = float(np.asarray(im.resize((64, 64))).std())
        if sd < 6:
            print(f'GAGAL {m} frame {j + 1} hampir kosong (std {sd:.1f})')
            bad += 1
        im.save(f'{A.out}/frames/{m}-{j + 1}.jpg', quality=88)
        sheet.paste(im.resize((TW, TH), Image.LANCZOS), (LW + 10 + j * (TW + 10), y))
sheet.save(f'{A.out}/GALLERY.jpg', quality=86)
print(f'{A.out}/GALLERY.jpg ({len(rows)} baris)')
if not bad and not A.keep:
    shutil.rmtree(f'{A.out}/proj', ignore_errors=True)   # hasil bangun ulang; gagal = disimpan untuk diperiksa
print('GALLERY ' + ('GAGAL' if bad else 'OK'))
sys.exit(1 if bad else 0)
