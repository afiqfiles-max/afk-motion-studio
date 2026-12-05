#!/usr/bin/env python3
"""riwayat.py — versi sumber proyek per ronde revisi, supaya "balikin yang tadi" aman dan cepat.

  simpan <proyek> "kalimat revisi Afiq"   salin sumber ke build/riwayat/NNN/ (lewat bila isinya sama dengan versi terakhir)
  daftar <proyek>                         semua versi: nomor, waktu, catatan, jumlah file
  balik  <proyek> [N]                     simpan keadaan sekarang dulu ("sebelum balik"), lalu pulihkan versi N
                                          (default: versi terakhir yang isinya beda dari sekarang)
  beda   <proyek> [N]                     file apa saja yang beda antara sekarang dan versi N

Yang disimpan = sumber kecil: index.html, compositions/, build/*.py|md|json|txt, *.md di akar, assets/*.css|json.
Render, frame, audio dan gambar tidak (besar, dan tidak berubah antar-revisi). File > 2 MB dilewati.
Batas: 40 versi; yang tertua dihapus otomatis. Sesudah balik: ms gen lalu render seperti biasa.
"""
import datetime
import glob
import hashlib
import json
import os
import shutil
import sys

KEEP, MAXB = 40, 2 * 1024 * 1024
PATS = ['index.html', 'compositions/**/*.html', 'build/*.py', 'build/*.md', 'build/*.json', 'build/*.txt',
        '*.md', 'assets/*.css', 'assets/*.json']


def tracked(root):
    out = set()
    for p in PATS:
        for f in glob.glob(os.path.join(root, p), recursive=True):
            if os.path.isfile(f) and os.path.getsize(f) <= MAXB and '/build/riwayat/' not in f:
                out.add(os.path.relpath(f, root))
    return sorted(out)


def manifest(root, files):
    return {f: hashlib.sha1(open(os.path.join(root, f), 'rb').read()).hexdigest() for f in files}


def versions(rd):
    return sorted(int(d) for d in os.listdir(rd) if d.isdigit()) if os.path.isdir(rd) else []


def meta(rd, n):
    return json.load(open(f'{rd}/{n:03d}/riwayat.json'))


def simpan(root, note, quiet=False):
    rd = f'{root}/build/riwayat'
    files = tracked(root)
    man = manifest(root, files)
    vs = versions(rd)
    if vs and meta(rd, vs[-1])['files'] == man:
        if not quiet:
            print(f'sama dengan versi {vs[-1]:03d}, tidak disimpan ulang')
        return vs[-1]
    n = (vs[-1] + 1) if vs else 1
    d = f'{rd}/{n:03d}'
    for f in files:
        os.makedirs(os.path.dirname(f'{d}/src/{f}'), exist_ok=True)
        shutil.copy2(os.path.join(root, f), f'{d}/src/{f}')
    json.dump({'n': n, 'waktu': datetime.datetime.now().isoformat(timespec='seconds'), 'catatan': note, 'files': man},
              open(f'{d}/riwayat.json', 'w'), ensure_ascii=False, indent=1)
    for old in versions(rd)[:-KEEP]:
        shutil.rmtree(f'{rd}/{old:03d}')
    print(f'versi {n:03d} tersimpan ({len(files)} file): {note}')
    return n


def daftar(root):
    rd = f'{root}/build/riwayat'
    cur = manifest(root, tracked(root))
    for n in versions(rd):
        m = meta(rd, n)
        tag = '  <- sama dengan sekarang' if m['files'] == cur else ''
        print(f'{n:03d}  {m["waktu"]}  {len(m["files"]):3d} file  {m["catatan"]}{tag}')
    if not versions(rd):
        print('belum ada versi (ms simpan <proyek> "catatan")')


def target(root, arg):
    rd = f'{root}/build/riwayat'
    vs = versions(rd)
    if arg:
        n = int(arg)
        if n not in vs:
            sys.exit(f'versi {n:03d} tidak ada; lihat ms riwayat')
        return n
    cur = manifest(root, tracked(root))
    for n in reversed(vs):
        if meta(rd, n)['files'] != cur:
            return n
    sys.exit('tidak ada versi lain yang beda dari sekarang')


def beda(root, arg):
    n = target(root, arg)
    old, cur = meta(f'{root}/build/riwayat', n)['files'], manifest(root, tracked(root))
    for f in sorted(set(old) | set(cur)):
        if old.get(f) != cur.get(f):
            print(('ubah ' if f in old and f in cur else 'baru ' if f in cur else 'hilang ') + f)
    return n


def balik(root, arg):
    n = target(root, arg)
    simpan(root, f'sebelum balik ke {n:03d}', quiet=True)
    rd = f'{root}/build/riwayat'
    old = meta(rd, n)['files']
    for f in tracked(root):
        if f not in old:
            os.remove(os.path.join(root, f))
    for f in old:
        os.makedirs(os.path.dirname(os.path.join(root, f)) or root, exist_ok=True)
        shutil.copy2(f'{rd}/{n:03d}/src/{f}', os.path.join(root, f))
    assert manifest(root, tracked(root)) == old, 'pemulihan tidak cocok dengan manifest'
    print(f'dipulihkan ke versi {n:03d} ({meta(rd, n)["catatan"]}). Keadaan sebelumnya tersimpan; lanjut: ms gen lalu render')


if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] not in ('simpan', 'daftar', 'balik', 'beda'):
        sys.exit(__doc__)
    cmd, root = sys.argv[1], os.path.abspath(sys.argv[2])
    if not os.path.isfile(f'{root}/index.html'):
        sys.exit(f'bukan proyek HyperFrames (tidak ada index.html): {root}')
    if cmd == 'simpan':
        simpan(root, ' '.join(sys.argv[3:]) or '(tanpa catatan)')
    elif cmd == 'daftar':
        daftar(root)
    elif cmd == 'beda':
        beda(root, sys.argv[3] if len(sys.argv) > 3 else None)
    else:
        balik(root, sys.argv[3] if len(sys.argv) > 3 else None)
