#!/usr/bin/env python3
"""sfx_guard.py — SFX dan musik tidak boleh menutupi kata VO. Baca semua <audio> di index.html proyek.

Ukuran: loudness momentary (jendela 400 ms, langkah 100 ms) di PITA BICARA 300–4000 Hz, untuk VO dan tiap klip
lain secara terpisah. Pita ini yang menentukan kata terdengar atau tidak; bass impact di bawahnya tidak menutupi kata.
"VO bicara" = momentary VO > median suaranya − 6 dB. Jeda VO tidak dijaga (aksen di jeda itu sengaja).
  - SFX saat VO bicara: tidak boleh lebih dari --margin dB di atas VO (default 0 = tidak lebih keras dari suara)
  - musik/latar saat VO bicara: minimal --bed-margin dB di bawah VO (default 10; konvensi ducking, belum dikalibrasi)
Kalibrasi 2026-12-04 pada 5 video yang disetujui Afiq (tipografi-grid, patung-glow, tablescape-daftar,
arsip-glow, profil-kampus): SFX terkeras -0,1 dB, median -12 dB, jadi semuanya LEWAT.
Peran ditebak dari id/src: vo|voice|narasi = VO; sfx/ atau id sx* = SFX; lainnya (musik, lagu, bgm) = latar.
Tanpa VO = tidak ada yang dijaga (exit 0). Pelanggaran = exit 1 + saran data-volume. Ubah volume di build/gen.py,
bukan di index.html (ditimpa saat ms gen).

pakai: venv-python sfx_guard.py [proyek] [--margin 0] [--bed-margin 10]
"""
import argparse
import os
import re
import subprocess
import sys

import numpy as np

SR = 16000
W, HOP = int(.4 * SR), int(.1 * SR)

ap = argparse.ArgumentParser()
ap.add_argument('project', nargs='?', default='.')
ap.add_argument('--margin', type=float, default=0.0)
ap.add_argument('--bed-margin', type=float, default=10.0)
A = ap.parse_args()
ROOT = os.path.abspath(A.project)
HTML = open(f'{ROOT}/index.html').read()


def decode(src, ms, du):
    cmd = ['ffmpeg', '-loglevel', 'error', '-ss', str(ms), '-t', str(du), '-i', f'{ROOT}/{src}',
           '-af', 'highpass=f=300,lowpass=f=4000', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32)


def role(tag, src):
    s = (re.search(r'id="([^"]+)"', tag) or [None, ''])[1].lower() + ' ' + src.lower()
    if re.search(r'\bvo\b|voice|narasi|/vo[._-]', s):
        return 'vo'
    if 'sfx/' in s or re.match(r'sx', s):
        return 'sfx'
    return 'bed'


clips = []
for tag in re.findall(r'<audio[^>]*>', HTML):
    g = lambda k, d=None: (re.search(rf'{k}="([^"]+)"', tag) or [None, d])[1]
    src = g('src')
    if not src or not os.path.exists(f'{ROOT}/{src}'):
        print(f'PERINGATAN: audio dilewati (file tidak ada): {src}')
        continue
    st, vol, ms = float(g('data-start', 0)), float(g('data-volume', 1)), float(g('data-media-start', 0))
    x = decode(src, ms, float(g('data-duration', 36000))) * vol
    clips.append(dict(id=g('id', src), src=src, st=st, vol=vol, x=x, role=role(tag, src)))

N = int(max((c['st'] * SR + len(c['x']) for c in clips), default=0)) + W + 1
K = np.arange(0, N - W, HOP)


def mom(cs):
    y = np.zeros(N, np.float64)
    for c in cs:
        a = int(c['st'] * SR)
        y[a:a + len(c['x'])] += c['x']
    cs2 = np.concatenate([[0], np.cumsum(y ** 2)])
    return 10 * np.log10(np.maximum((cs2[K + W] - cs2[K]) / W, 1e-12))


vo = [c for c in clips if c['role'] == 'vo']
if not vo:
    print('SFX-GUARD: tidak ada VO (id/src vo|voice|narasi) — tidak ada yang dijaga. LEWAT')
    sys.exit(0)
V = mom(vo)
med = float(np.median(V[V > -40])) if (V > -40).any() else -20.0
speak = V > med - 6
print(f'VO: {len(vo)} klip, bicara {speak.mean() * 100:.0f}% durasi, median {med:.1f} dB (pita bicara)')

bad, rows = 0, []
for c in clips:
    if c['role'] == 'vo':
        continue
    m = speak & (mom([c]) > -60)
    if not m.any():
        continue
    S = mom([c])
    lim = A.margin if c['role'] == 'sfx' else -A.bed_margin
    d = np.where(m, S - V, -99)
    k = int(d.argmax())
    over = d[k] - lim
    rows.append((d[k], c, k))
    if over > 0:
        bad += 1
        print(f'  GAGAL {c["role"]:<3} {c["id"]:<10} t={K[k] / SR:6.2f}s: {d[k]:+.1f} dB terhadap VO '
              f'(batas {lim:+.0f}) -> data-volume {c["vol"]:.2f} jadi <= {c["vol"] * 10 ** (-over / 20):.2f}  ({c["src"]})')
if not bad:
    for d, c, k in sorted(rows, key=lambda r: -r[0])[:3]:
        print(f'  terdekat {c["id"]:<10} t={K[k] / SR:6.2f}s {d:+.1f} dB terhadap VO')
print(f'SFX-GUARD: {sum(c["role"] != "vo" for c in clips)} klip non-VO, {bad} melanggar. ' + ('GAGAL' if bad else 'LEWAT'))
sys.exit(1 if bad else 0)
