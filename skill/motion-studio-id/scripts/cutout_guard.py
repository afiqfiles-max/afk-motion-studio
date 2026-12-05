#!/usr/bin/env python3
"""cutout_guard.py — cek dan pulihkan properti yang ikut terhapus saat hapus background.

Kenapa: `hyperframes remove-background` (model) menghapus benda terang/perak yang warnanya mirip
latar putih, misalnya laptop dan tablet (kasus PTN Unggul 2026-11-26: laptop FHISIP hilang).

Cara kerja: latar = piksel yang warnanya dekat dengan warna tepi foto (median piksel tepi).
(seperti floodfill). Semua yang bukan latar = subjek menurut floodfill. Bagian subjek floodfill yang
transparan di hasil model = "hilang". Gumpalan hilang yang cukup besar dan tidak di area lantai
dipulihkan ke alpha.

Pakai (venv motion-studio):
  python cutout_guard.py SRC.jpg MODEL.png OUT.png [--preview CEK.png] [--check] [--fuzz 30] [--min 0.002] [--floor 0.82]
  Lihat CEK.png sebelum dipakai: kotak merah harus properti (laptop/buku), bukan latar.
  MODEL.png harus belum di-trim (ukuran sama dengan SRC). OUT.png di-trim otomatis.
  --check : hanya lapor, tidak menulis. Exit 3 bila ada gumpalan hilang.
"""
import argparse, sys
import numpy as np
from PIL import Image
from scipy import ndimage

ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('model'); ap.add_argument('out', nargs='?')
ap.add_argument('--check', action='store_true')
ap.add_argument('--preview', help='tulis PNG banding model vs hasil di latar hijau, kotak merah = dipulihkan')
ap.add_argument('--fuzz', type=float, default=30.0, help='jarak warna RGB ke warna latar tepi')
ap.add_argument('--min', type=float, default=0.002, help='luas minimum gumpalan, fraksi gambar')
ap.add_argument('--floor', type=float, default=0.82, help='abaikan gumpalan yang pusatnya di bawah fraksi tinggi ini (bayangan lantai)')
a = ap.parse_args()

src = np.asarray(Image.open(a.src).convert('RGB')).astype(np.float32)
mod = Image.open(a.model).convert('RGBA')
if mod.size != (src.shape[1], src.shape[0]):
    sys.exit(f'ukuran beda: {a.model} {mod.size} vs {a.src} {src.shape[1]}x{src.shape[0]} (jangan trim sebelum cek)')
alpha = np.asarray(mod)[..., 3].astype(np.float32)
H, W = alpha.shape

border = np.concatenate([src[0], src[-1], src[:, 0], src[:, -1]])
bgcol = np.median(border, axis=0)
near = np.linalg.norm(src - bgcol, axis=2) < a.fuzz
# Semua piksel berwarna latar dianggap latar, termasuk celah tertutup (antara kaki, lengan-pinggang).
# Kaus putih ikut dianggap latar, tapi itu aman: model memang tidak menghapusnya. Yang dicari benda
# yang warnanya BEDA dari latar (laptop abu, buku) tapi dibuang model.
bg = near
fg = ndimage.binary_opening(~bg, iterations=2)

missing = fg & (alpha < 128)
ml, n = ndimage.label(missing)
keep = np.zeros_like(missing)
found = []
for i, sl in enumerate(ndimage.find_objects(ml), 1):
    blob = ml[sl] == i; area = int(blob.sum())
    if area < a.min * H * W: continue
    cy = (sl[0].start + sl[0].stop) / 2 / H
    if cy > a.floor: continue
    keep[sl] |= blob
    found.append((sl[1].start, sl[0].start, sl[1].stop - sl[1].start, sl[0].stop - sl[0].start, area))

name = a.src.rsplit('/', 1)[-1]
if not found:
    print(f'OK   {name}: tidak ada properti hilang')
else:
    for x, y, w, h, ar in found:
        print(f'HILANG {name}: gumpalan {w}x{h} di ({x},{y}), {ar} px ({ar / (H * W) * 100:.1f}%)')
if a.check:
    sys.exit(3 if found else 0)
if not a.out:
    sys.exit('OUT.png wajib tanpa --check')
rec = ndimage.gaussian_filter(keep.astype(np.float32), 0.8) * 255
na = np.maximum(alpha, rec).clip(0, 255).astype(np.uint8)
rgba = np.dstack([src.astype(np.uint8), na])
img = Image.fromarray(rgba, 'RGBA')
bbox = img.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox()
img.crop(bbox).save(a.out)
if a.preview:
    # kiri: hasil model, kanan: hasil pulih; latar hijau limau supaya bagian yang hilang/putih kelihatan
    bgimg = Image.new('RGBA', (W, H), (60, 200, 90, 255))
    left = Image.alpha_composite(bgimg, mod); right = Image.alpha_composite(bgimg, img)
    sheet = Image.new('RGB', (W * 2 + 20, H), (255, 255, 255))
    sheet.paste(left.convert('RGB'), (0, 0)); sheet.paste(right.convert('RGB'), (W + 20, 0))
    from PIL import ImageDraw
    d = ImageDraw.Draw(sheet)
    for x, y, w, h, _ in found:
        d.rectangle([W + 20 + x, y, W + 20 + x + w, y + h], outline=(255, 0, 0), width=4)
    sheet.save(a.preview)
print(f'tulis {a.out} {img.crop(bbox).size[0]}x{img.crop(bbox).size[1]}' + (f' (+{len(found)} gumpalan dipulihkan)' if found else ''))
