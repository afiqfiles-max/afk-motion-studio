#!/usr/bin/env python3
"""retime_vo.py — pasang VO baru ke proyek HyperFrames yang sudah jadi TANPA menyusun ulang adegan.

Dipakai saat naskah hampir sama (ganti kode referal, TTS ulang). Peta waktu lama->baru dibuat dari
penjajaran kata transkrip lama vs baru (difflib); huruf kode (token 1 huruf/angka, "angka" dibuang)
dipasangkan per posisi. Lalu:
  - compositions/*.html: `const S0 = x;` dan `const L = ...` diganti agar semua L(t) memakai MAP(t)
  - compositions/cap.html (S0 = 0, posisi absolut `}, 12.3);`): angkanya dipetakan
  - index.html: data-start/data-duration tiap klip dipetakan; durasi root = durasi VO baru (+0.1)
Pakai:  retime_vo.py PROYEK OLD_transcript.json NEW_transcript.json NEW_DUR [--seg a:b=c:d ...]
  --seg: peta per rentang (untuk adegan yang dipindah urutannya): waktu lama a..b dipetakan linear ke c..d,
         menimpa peta global di rentang itu. Cetak tabel jangkar untuk dicek.
Catatan: durasi tween (duration: x) tidak diubah; posisi angka mentah di file adegan = waktu lokal, dibiarkan.
"""
import json, re, sys, difflib, glob, os, argparse

ap = argparse.ArgumentParser()
ap.add_argument('proj'); ap.add_argument('old'); ap.add_argument('new'); ap.add_argument('dur', type=float)
ap.add_argument('--seg', action='append', default=[])
ap.add_argument('--old-dur', type=float, default=None)
a = ap.parse_args()


def toks(path):
    out = []
    for w in json.load(open(path)):
        n = re.sub(r'[^0-9a-z]', '', w['text'].lower())
        if not n or n == 'angka':
            continue
        out.append(('<C>' if len(n) == 1 else n, w['start'], w['end']))
    return out


O, N = toks(a.old), toks(a.new)
sm = difflib.SequenceMatcher(None, [t[0] for t in O], [t[0] for t in N], autojunk=False)
anc = [(0.0, 0.0)]
for blk in sm.get_matching_blocks():
    for k in range(blk.size):
        o, n = O[blk.a + k], N[blk.b + k]
        anc.append((o[1], n[1]))
old_end = a.old_dur or O[-1][2]
anc.append((old_end, a.dur))
anc.sort()
mono = [anc[0]]
for p in anc[1:]:
    if p[0] > mono[-1][0] + 1e-3 and p[1] > mono[-1][1] + 1e-3:
        mono.append(p)
SEGS = []
for s in a.seg:
    l, r = s.split('=')
    a0, b0 = map(float, l.split(':')); c0, d0 = map(float, r.split(':'))
    SEGS.append((a0, b0, c0, d0))


def MAP(t):
    for a0, b0, c0, d0 in SEGS:
        if a0 <= t <= b0:
            return c0 + (t - a0) * (d0 - c0) / (b0 - a0)
    if t <= mono[0][0]:
        return t
    for (x0, y0), (x1, y1) in zip(mono, mono[1:]):
        if t <= x1:
            return y0 + (t - x0) * (y1 - y0) / (x1 - x0)
    return mono[-1][1] + (t - mono[-1][0])


def js_map():
    pts = json.dumps([[round(x, 3), round(y, 3)] for x, y in mono])
    segs = json.dumps([list(s) for s in SEGS])
    return ('const _P = ' + pts + ', _S = ' + segs + ';\n'
            'const MAP = (t) => { for (const [a,b,c,d] of _S) if (t >= a && t <= b) return c + (t - a) * (d - c) / (b - a);'
            ' if (t <= _P[0][0]) return t; for (let i = 1; i < _P.length; i++) { const [x0,y0] = _P[i-1], [x1,y1] = _P[i];'
            ' if (t <= x1) return y0 + (t - x0) * (y1 - y0) / (x1 - x0); } return _P[_P.length-1][1] + (t - _P[_P.length-1][0]); };\n')


R = lambda x: round(x, 3)
touched = 0
for f in sorted(glob.glob(f'{a.proj}/compositions/*.html')):
    s = open(f).read()
    if re.search(r'const L = \(t\) => Math\.max\(0\.01, t - S0\);', s):
        m = re.search(r'const S0 = ([0-9.]+);', s)
        assert m, f
        s0 = float(m.group(1))
        s = s.replace(m.group(0), f'const S0 = {R(MAP(s0))};', 1)
        s = s.replace('const L = (t) => Math.max(0.01, t - S0);', js_map() + 'const L = (t) => Math.max(0.01, MAP(t) - S0);', 1)
        touched += 1
    elif os.path.basename(f) == 'cap.html':
        s = re.sub(r'\}, ([0-9]+\.?[0-9]*)\);', lambda m: '}, %s);' % R(MAP(float(m.group(1)))), s)
        touched += 1
    else:
        print('PERINGATAN: tidak disentuh', f)
    open(f, 'w').write(s)

idx = open(f'{a.proj}/index.html').read()


def fix_tag(m):
    tag = m.group(0)
    st = re.search(r'data-start="([0-9.]+)"', tag); du = re.search(r'data-duration="([0-9.]+)"', tag)
    if not (st and du):
        return tag
    s0, d0 = float(st.group(1)), float(du.group(1))
    if 'id="root"' in tag or 'data-composition-id="main"' in tag or 'id="cap"' in tag:
        ns, nd = 0, a.dur + 0.1
    elif 'id="vo"' in tag:
        ns, nd = 0, a.dur
    else:
        ns = MAP(s0); nd = MAP(s0 + d0) - ns
        if re.search(r'assets/sfx/', tag):
            nd = d0  # sfx: panjang asli
    tag = tag.replace(st.group(0), f'data-start="{R(ns)}"', 1).replace(du.group(0), f'data-duration="{R(max(nd, 0.05))}"', 1)
    return tag


idx = re.sub(r'<[^>]+data-start="[^>]+>', fix_tag, idx)
open(f'{a.proj}/index.html', 'w').write(idx)
print(f'{touched} komposisi dipetakan, {len(mono)} jangkar, total baru {a.dur}')
for x, y in mono[:: max(1, len(mono) // 25)]:
    print(f'  {x:6.2f} -> {y:6.2f}')
