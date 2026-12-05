#!/usr/bin/env python3
"""Skor kemiripan hasil vs video referensi, SEBELUM render final (2026-12-03).

Kenapa: Afiq ingin skill meniru referensi "proper dan semirip mungkin" (ibarat reverse engineering aplikasi).
Dulu kemiripan dinilai dari mata atas sheet; v1 proyek lirik lolos mataku tapi kameranya ditolak. Skrip ini mengukur
grammar yang bisa diukur dan memberi LOLOS/KURANG per ukuran.

Ukuran (semua alat lokal, tanpa login):
  kamera   scripts/camera_path.py --compare   laju rata-rata, sentak/10 dtk, porsi diam, rentang zoom & putar
  energi   hyperframes measure energy          seberapa banyak piksel bergerak (mean_ratio)
  look     hyperframes measure look --compare  terang, kontras, saturasi (warmth = palet: hanya info, gaya != palet)
  potong   hyperframes measure cuts            median panjang shot
  sheet    build/qc/ref_match_sbs.jpg          referensi | hasil di 8 titik proporsional, untuk mata
Mode tiru gaya (isi beda, default): dibandingkan statistik jendela, bukan per momen.
Mode tiru persis (video yang sama dibangun ulang): pakai `npx hyperframes@0.10.10 diff REF HASIL` (SSIM per frame).

Pakai (venv python, dari akar proyek):
  ref_match.py REF.mp4 HASIL.mp4 [--ref-start a] [--seconds n] [--ours-start b] [--ours-cuts 4.05,8.3] [--out build/qc]
--ours-cuts disarankan: tanpa itu, kilatan, pop lirik besar, dan cut di klip dalam jendela memecah jalur kamera hasil.
HASIL boleh pratinjau murah: video dari frame base `snaprender_mb.py preview`, atau render draft.
Exit 0 = semua inti LOLOS, 1 = ada yang KURANG (jangan render final sebelum ditangani atau diputuskan).
"""
import argparse, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable
HF = ['npx', '--yes', 'hyperframes@0.10.10']


def hf(args):
    o = subprocess.run(HF + args, capture_output=True, text=True, timeout=900, cwd='/tmp')
    try:
        return json.loads(o.stdout[o.stdout.index('{'):])
    except Exception:
        sys.exit(f'hyperframes {" ".join(args[:2])} gagal:\n{o.stdout[-800:]}\n{o.stderr[-800:]}')


def dur(path):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                                capture_output=True, text=True, check=True).stdout)


def shot_median(path, a, b):
    c = hf(['measure', 'cuts', path, '--start', str(a), '--end', str(b)])
    if 'shots' not in c:
        sys.exit(f'measure cuts tanpa shots: {json.dumps(c)[:500]}')
    L = sorted(s['seconds'] for s in c['shots'] if s['seconds'] >= 0.2)   # kilatan 1-3 frame bukan shot
    return (L[len(L) // 2] if L else b - a), len(c['cuts'])


def band(v, lo, hi):
    return 'LOLOS' if lo <= v <= hi else 'KURANG'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ref'); ap.add_argument('ours')
    ap.add_argument('--ref-start', type=float, default=0); ap.add_argument('--ours-start', type=float, default=0)
    ap.add_argument('--seconds', type=float)
    ap.add_argument('--ours-audio', help='audio hasil (WAV/MP4) bila HASIL tanpa suara, untuk cek cut di beat')
    ap.add_argument('--ours-cuts', help='cut asli hasil (detik, koma) dari timeline: kilatan/pop/klip di jendela tidak dihitung')
    ap.add_argument('--out', default='build/qc')
    a = ap.parse_args()
    a.ref, a.ours = os.path.abspath(a.ref), os.path.abspath(a.ours)   # hf() jalan di /tmp
    os.makedirs(a.out, exist_ok=True)
    n = a.seconds or min(dur(a.ref) - a.ref_start, dur(a.ours) - a.ours_start)
    re, oe = a.ref_start + n, a.ours_start + n

    # kamera (px dinyatakan di lebar video hasil)
    cam = {}
    for k, (p, s, e) in {'ref': (a.ref, a.ref_start, re), 'ours': (a.ours, a.ours_start, oe)}.items():
        out = f'{a.out}/cam_{k}.json'
        extra = ['--cuts', a.ours_cuts, '--exact-cuts'] if (k == 'ours' and a.ours_cuts) else []
        subprocess.run([PY, f'{HERE}/camera_path.py', p, '--start', str(s), '--end', str(e), '--out', out] + extra + [
                        '--png', f'{a.out}/cam_{k}.png', '--to-w',
                        subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width',
                                        '-of', 'csv=p=0', a.ours], capture_output=True, text=True).stdout.strip()],
                       check=True, capture_output=True)
        cam[k] = json.load(open(out))['summary']
    en = hf(['measure', 'energy', a.ref, a.ours, '--start', str(a.ref_start), '--yours-start', str(a.ours_start),
             '--seconds', str(n)])
    lk = hf(['measure', 'look', a.ref, '--start', str(a.ref_start), '--end', str(re), '--compare', a.ours,
             '--compare-start', str(a.ours_start)])
    rs, rc = shot_median(a.ref, a.ref_start, re)
    if a.ours_cuts:
        cs = [a.ours_start] + sorted(float(c) for c in a.ours_cuts.split(',')) + [oe]
        L = sorted(y - x for x, y in zip(cs, cs[1:]))
        os_, oc = L[len(L) // 2], len(cs) - 2
    else:
        os_, oc = shot_median(a.ours, a.ours_start, oe)

    def ratio(k):
        r = cam['ref'][k]
        return cam['ours'][k] / r if r else float('nan')
    rows = [  # (ukuran, ref, hasil, rasio, status, inti?)
        ('kamera: laju rata-rata (%W/s)', cam['ref']['speed_pctW_s'], cam['ours']['speed_pctW_s'], ratio('speed_pctW_s'),
         band(ratio('speed_pctW_s'), .8, 1.25), True),
        ('kamera: porsi durasi di shot yang tak pernah berhenti', cam['ref']['never_stops_share'],
         cam['ours']['never_stops_share'], ratio('never_stops_share'),
         'LOLOS' if cam['ours']['never_stops_share'] >= cam['ref']['never_stops_share'] - .1 else 'KURANG',
         cam['ref']['never_stops_share'] >= .5),
        ('kamera: sentak per 10 dtk', cam['ref']['punch_per_10s'], cam['ours']['punch_per_10s'], ratio('punch_per_10s'),
         band(ratio('punch_per_10s'), .7, 1.4), True),
        ('kamera: porsi frame diam', cam['ref']['still_share'], cam['ours']['still_share'], ratio('still_share'),
         'LOLOS' if cam['ours']['still_share'] <= cam['ref']['still_share'] + .05 else 'KURANG', True),
        ('kamera: rentang zoom terbesar (x)', cam['ref']['zoom_range_max'], cam['ours']['zoom_range_max'],
         ratio('zoom_range_max'), band(ratio('zoom_range_max'), .6, 1.6), True),
        ('kamera: rentang putar terbesar (deg)', cam['ref']['rot_range_max'], cam['ours']['rot_range_max'],
         ratio('rot_range_max'), band(ratio('rot_range_max'), .6, 1.6), False),
        ('energi gerak piksel (mean_ratio)', 1.0, en['mean_ratio'], en['mean_ratio'], band(en['mean_ratio'], .8, 1.25), True),
        ('potong: median panjang shot (dtk)', rs, os_, os_ / rs if rs else float('nan'), band(os_ / rs if rs else 1, .6, 1.6), True),
        ('look: terang', lk['reference']['luma'], lk['other']['luma'], lk['luma_ratio'], band(lk['luma_ratio'], .8, 1.25), False),
        ('look: kontras', lk['reference']['contrast'], lk['other']['contrast'], lk['contrast_ratio'],
         band(lk['contrast_ratio'], .8, 1.25), False),
        ('look: saturasi', lk['reference']['saturation'], lk['other']['saturation'], lk['saturation_ratio'],
         band(lk['saturation_ratio'], .75, 1.33), False),
    ]
    # cut jatuh di beat? (porsi cut <= 2 frame dari beat terdekat; beat dari `hyperframes beats`)
    if a.ours_audio:
        def beats(p, s0, e0):
            b = hf(['beats', p, '--json'])['beatTimes']
            return [t for t in b if s0 <= t <= e0]
        def onbeat(cuts, bt):
            return sum(1 for c in cuts if bt and min(abs(c - t) for t in bt) <= 2 / 24) / len(cuts) if cuts else 0.0
        rcuts = [c['t'] for c in hf(['measure', 'cuts', a.ref, '--start', str(a.ref_start), '--end', str(re)])['cuts']]
        meas = [c['t'] for c in hf(['measure', 'cuts', a.ours, '--start', str(a.ours_start), '--end', str(oe)])['cuts']]
        if a.ours_cuts:   # cut dari timeline bisa meleset beberapa frame: tempel ke cut terukur terdekat (<=3 frame)
            ocuts = [min(meas, key=lambda m: abs(m - c)) if meas and min(abs(m - c) for m in meas) <= 3 / 24 else c
                     for c in (float(x) for x in a.ours_cuts.split(','))]
        else:
            ocuts = meas
        rbt = beats(a.ref, a.ref_start, re)
        rb, ob = onbeat(rcuts, rbt), onbeat(ocuts, beats(os.path.abspath(a.ours_audio), a.ours_start, oe))
        # peluang kebetulan: jendela +-2 frame dibagi jarak beat. Lagu 140 BPM = ±0.39, jadi 0.5 belum berarti sinkron
        gaps = sorted(y - x for x, y in zip(rbt, rbt[1:]))
        chance = min(1.0, (4 / 24) / gaps[len(gaps) // 2]) if gaps else 0.0
        rows.append((f'potong: porsi cut di beat (+-2 frame, kebetulan {chance:.2f})', round(rb, 2), round(ob, 2),
                     ob / rb if rb else float('nan'), 'LOLOS' if ob >= rb - .15 else 'KURANG', rb >= chance + .2))
    # sheet referensi | hasil di 8 titik proporsional
    sbs = f'{a.out}/ref_match_sbs.jpg'
    ins, fc = [], []
    for i in range(8):
        f = (i + .5) / 8
        ins += ['-ss', f'{a.ref_start + f * n:.3f}', '-i', a.ref, '-ss', f'{a.ours_start + f * n:.3f}', '-i', a.ours]
        fc.append(f'[{2*i}:v]trim=end_frame=1,scale=480:360,setsar=1[r{i}];[{2*i+1}:v]trim=end_frame=1,scale=480:360,setsar=1[o{i}];'
                  f'[r{i}][o{i}]hstack[p{i}];')
    fc.append(''.join(f'[p{i}]' for i in range(8)) + 'vstack=8,scale=960:-1')
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', ''.join(fc), '-frames:v', '1', sbs], check=True)

    bad = [r for r in rows if r[5] and r[4] == 'KURANG']
    md = [f'# ref_match — {os.path.basename(a.ref)} vs {os.path.basename(a.ours)}', '',
          f'Jendela: ref {a.ref_start:.2f}–{re:.2f} dtk, hasil {a.ours_start:.2f}–{oe:.2f} dtk ({n:.2f} dtk). '
          f'Cut: ref {rc}, hasil {oc}. Energi r={en["r"]} (isi beda = r tak bermakna).', '',
          '| ukuran | ref | hasil | rasio | status | inti |', '|---|---|---|---|---|---|']
    for u, rv, ov, ra, st, core in rows:
        md.append(f'| {u} | {round(rv, 3)} | {round(ov, 3)} | {ra:.2f} | {st} | {"ya" if core else "info"} |')
    md += ['', f'Warmth beda {lk["warmth_diff"]} (palet ikut BRIEF, bukan referensi: info saja).',
           f'Kurva kamera: `{a.out}/cam_ref.png` vs `{a.out}/cam_ours.png`. Sheet: `{sbs}` (kiri ref, kanan hasil).', '',
           f'**VONIS: {"LOLOS" if not bad else "KURANG di " + str(len(bad)) + " ukuran inti"}**']
    open(f'{a.out}/ref_match.md', 'w').write('\n'.join(md) + '\n')
    print('\n'.join(md))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
