#!/usr/bin/env python3
"""Jalur kamera dari video referensi: geser x/y, zoom, putar per frame, per shot -> keyframe CAM + statistik.

Kenapa (2026-12-03): v1 proyek lirik ditolak "kamera gak dinamis" karena gerak kamera referensi ditebak dari sheet.
`hyperframes measure` punya cuts/energy/look/curve, tapi tidak ada jalur kamera. Skrip ini mengisinya.

Cara: tiap pasangan frame berurutan dalam satu shot, grid blok 5x4 diukur pergeserannya (phase correlation,
subpiksel), lalu dicocokkan ke transformasi similarity (tx, ty, skala, putar) dengan kuadrat terkecil berbobot +
buang pencilan. Itu gerak ISI gambar = gerak `.cam` di CSS (kamera membawa isi). Jalur diakumulasi per shot,
dipecah jadi segmen di titik kecepatan rendah / arah berbalik, tiap segmen diberi ease GSAP terdekat.

Potongan shot: `hyperframes measure cuts` (atau --cuts) DIGABUNG lonjakan beda-frame satu frame (transisi kilat
yang tidak dianggap cut oleh HF, mis. proyek lirik 3,42 dtk).
Pakai (venv python):
  camera_path.py REF.mp4 [--start a --end b] [--cuts 6.9,10.5] [--to-w 1440] [--persp 1100] [--out cam.json] [--png cam.png]
  camera_path.py REF.mp4 --compare HASIL.mp4 [--compare-start s]    # tabel statistik ref vs hasil
Batas: mengukur gerak DOMINAN gambar. Parallax berlapis -> lapis dengan tekstur terbanyak; teks besar yang
bergerak sendiri bisa ikut terbaca sebagai kamera (pakai --roi untuk latar saja). Dominan polos tanpa tekstur = 0.
"""
import argparse, json, math, subprocess, sys
import numpy as np

EASES = {
    'none': lambda u: u,
    **{f'power{k}.{m}': f for k in (1, 2, 3, 4) for m, f in (
        ('in', (lambda k: lambda u: u ** (k + 1))(k)),
        ('out', (lambda k: lambda u: 1 - (1 - u) ** (k + 1))(k)),
        ('inOut', (lambda k: lambda u: np.where(u < .5, (2 * u) ** (k + 1) / 2, 1 - (2 - 2 * u) ** (k + 1) / 2))(k)))},
}  # GSAP powerN = pangkat N+1 (lessons I10)


def probe(path):
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                        'stream=width,height,r_frame_rate', '-of', 'json', path], capture_output=True, text=True, check=True)
    s = json.loads(o.stdout)['streams'][0]
    a, b = map(int, s['r_frame_rate'].split('/'))
    return s['width'], s['height'], a / b


def frames(path, start, end, w, roi):
    W, H, fps = probe(path)
    vf = []
    if roi:
        x, y, cw, ch = roi
        vf.append(f'crop={cw}:{ch}:{x}:{y}')
        W, H = cw, ch
    h = int(round(H * w / W / 2)) * 2
    vf.append(f'scale={w}:{h}:flags=area,format=gray')
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(start)] + (['-to', str(end)] if end else []) + \
          ['-i', path, '-vf', ','.join(vf), '-f', 'rawvideo', '-']
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    F = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)
    return F, fps, W / w   # faktor ke piksel asli (lebar ROI/video)


def pc(a, b):
    """pergeseran a->b (px) + kekuatan puncak (0..1), subpiksel parabola."""
    win = np.outer(np.hanning(a.shape[0]), np.hanning(a.shape[1]))
    A = np.fft.fft2((a - a.mean()) * win); B = np.fft.fft2((b - b.mean()) * win)
    R = np.conj(A) * B
    R /= np.abs(R) + 1e-6
    c = np.real(np.fft.ifft2(R))
    y, x = np.unravel_index(np.argmax(c), c.shape)
    def sub(cm, cz, cp):
        d = cm - 2 * cz + cp
        return 0.0 if abs(d) < 1e-9 else 0.5 * (cm - cp) / d
    hh, ww = c.shape
    dy = y + sub(c[(y - 1) % hh, x], c[y, x], c[(y + 1) % hh, x])
    dx = x + sub(c[y, (x - 1) % ww], c[y, x], c[y, (x + 1) % ww])
    if dy > hh / 2: dy -= hh
    if dx > ww / 2: dx -= ww
    return dx, dy, float(c[y, x])


def similarity(a, b, gx=6, gy=5):
    """tx, ty, skala, putar(rad) isi gambar a->b dari grid blok; None bila tekstur kurang."""
    h, w = a.shape
    bh, bw = h // gy, w // gx
    P, D, Wt = [], [], []
    for j in range(gy):
        for i in range(gx):
            ys, xs = slice(j * bh, (j + 1) * bh), slice(i * bw, (i + 1) * bw)
            if a[ys, xs].std() < 4:   # blok polos: tidak bisa diukur
                continue
            dx, dy, s = pc(a[ys, xs], b[ys, xs])
            if s < 0.08:
                continue
            P.append(((i + .5) * bw - w / 2, (j + .5) * bh - h / 2)); D.append((dx, dy)); Wt.append(s)
    if len(P) < 3:
        dx, dy, s = pc(a, b)   # cadangan: geser global saja
        return (dx, dy, 1.0, 0.0, 'global') if s > 0.05 else None
    P, D, Wt = np.array(P), np.array(D), np.array(Wt)
    keep = np.ones(len(P), bool)
    for _ in range(3):
        px, py = P[keep, 0], P[keep, 1]
        # dx = tx + a*px - b*py ; dy = ty + b*px + a*py  (a = s*cos-1, b = s*sin)
        M = np.zeros((2 * keep.sum(), 4)); v = np.zeros(2 * keep.sum())
        M[0::2] = np.c_[np.ones_like(px), np.zeros_like(px), px, -py]
        M[1::2] = np.c_[np.zeros_like(px), np.ones_like(px), py, px]
        v[0::2], v[1::2] = D[keep, 0], D[keep, 1]
        sw = np.repeat(np.sqrt(Wt[keep]), 2)
        sol = np.linalg.lstsq(M * sw[:, None], v * sw, rcond=None)[0]
        tx, ty, A, Bv = sol
        pred = np.c_[tx + A * P[:, 0] - Bv * P[:, 1], ty + Bv * P[:, 0] + A * P[:, 1]]
        res = np.hypot(*(pred - D).T)
        lim = max(1.0, 2.5 * np.median(res[keep]))
        nk = res <= lim
        if nk.sum() < 3 or (nk == keep).all():
            break
        keep = nk
    s = math.hypot(1 + A, Bv)
    return tx, ty, s, math.atan2(Bv, 1 + A), 'sim'


def hf_cuts(path, start, end):
    """potongan dari `hyperframes measure cuts` (menangkap jump cut/punch-in); None bila gagal."""
    try:
        o = subprocess.run(['npx', '--yes', 'hyperframes@0.10.10', 'measure', 'cuts', path, '--start', str(start)]
                           + (['--end', str(end)] if end else []), capture_output=True, text=True, timeout=300)
        return [c['t'] for c in json.loads(o.stdout[o.stdout.index('{'):])['cuts']]
    except Exception:
        return None


def find_cuts(F, thr=25.0):
    """lonjakan beda-frame SATU frame (>thr dan >1,8x kedua tetangga) = cut/transisi kilat yang dilewatkan HF.
    Whip pan tidak kena: tetangganya ikut tinggi."""
    t = F[:, ::4, ::4]
    d = np.abs(np.diff(t, axis=0)).mean(axis=(1, 2))
    out = []
    for i in range(len(d)):
        nb = max(d[i - 1] if i else 0, d[i + 1] if i + 1 < len(d) else 0)
        if d[i] > thr and d[i] > 1.8 * nb:
            out.append(i + 1)
    return out


def fit_ease(prog):
    u = np.linspace(0, 1, len(prog))
    best = min(EASES, key=lambda k: float(np.mean((EASES[k](u) - prog) ** 2)))
    return best


def segments(t, X, Y, S, R, W, fps, persp=1100):
    """pecah jalur satu shot di titik lambat/berbalik -> keyframe."""
    n = len(t)
    if n < 3:
        return []
    zs = np.log(S) * W / 2; rs = np.radians(R) * W / 2   # zoom & putar dalam 'px setara' di tepi frame
    comp = np.c_[X, Y, zs, rs]
    vel = np.diff(comp, axis=0)
    spd = np.linalg.norm(vel, axis=1)
    k = max(1, int(fps // 8))
    sm = np.convolve(spd, np.ones(k) / k, mode='same')
    peak = sm.max()
    if peak < 0.6:   # diam
        return []
    cut = [0]
    for i in range(1, len(sm) - 1):
        h = max(2, int(fps // 2))
        local = sm[max(0, i - h):i + h + 1].max()   # puncak lokal, bukan global (lonjakan sentak menelan gerak pelan)
        slow = sm[i] < 0.25 * local and sm[i] <= sm[i - 1] and sm[i] <= sm[i + 1]
        dom = np.argmax(np.abs(vel[i]))
        flip = np.sign(vel[i, dom]) != np.sign(vel[i - 1, dom]) and abs(vel[i, dom]) > 0.3 * peak
        if (slow or flip) and i - cut[-1] >= max(3, fps // 6):
            cut.append(i)
    cut.append(n - 1)
    keys = []
    for a, b in zip(cut, cut[1:]):
        dlt = comp[b] - comp[a]
        if np.linalg.norm(dlt) < 2:
            continue
        dom = int(np.argmax(np.abs(dlt)))
        seg = comp[a:b + 1, dom]
        prog = (seg - seg[0]) / (seg[-1] - seg[0])
        keys.append({'t': round(float(t[a]), 3), 'dur': round(float(t[b] - t[a]), 3),
                     'x': round(float(X[b] - X[a]), 1), 'y': round(float(Y[b] - Y[a]), 1),
                     'scale': round(float(S[b] / S[a]), 4), 'rotation': round(float(R[b] - R[a]), 2),
                     'ease': fit_ease(np.clip(prog, -0.2, 1.2)), 'driver': ['x', 'y', 'zoom', 'rot'][dom],
                     # nilai AKHIR absolut relatif awal shot, siap untuk CAM(): zoom -> z kamera CSS (P/(P-z) = skala)
                     'abs': {'x': round(float(X[b]), 1), 'y': round(float(Y[b]), 1),
                             'z': round(persp * (1 - 1 / float(S[b])), 1), 'rotation': round(float(R[b]), 2)}})
    return keys


def analyse(path, start=0.0, end=None, w=640, roi=None, cuts=None, to_w=None, persp=1100, exact=False):
    F, fps, f2o = frames(path, start, end, w, roi)
    k = (to_w / (w * f2o)) if to_w else 1.0          # px pengukuran -> px target
    pxs = f2o * k                                     # px pengukuran -> px keluaran
    if cuts is None:
        cuts = hf_cuts(path, start, end)
    # exact: cut diketahui dari timeline sendiri -> jangan tambah lonjakan (pop lirik, kilatan, cut di klip dalam jendela)
    idx = sorted(set(int(round((c - start) * fps)) for c in (cuts or [])) | (set() if exact else set(find_cuts(F))))
    cut_idx = [c for i, c in enumerate(idx) if i == 0 or c - idx[i - 1] > 2]   # gabung yang berdempet
    bounds = [0] + [c for c in cut_idx if 0 < c < len(F)] + [len(F)]
    shots, per = [], []
    for a, b in zip(bounds, bounds[1:]):
        X, Y, S, R, T = [0.0], [0.0], [1.0], [0.0], [start + a / fps]
        for i in range(a + 1, b):
            r = similarity(F[i - 1], F[i])
            tx, ty, s, rot = (r[:4] if r else (0.0, 0.0, 1.0, 0.0))
            X.append(X[-1] + tx * pxs); Y.append(Y[-1] + ty * pxs)
            S.append(S[-1] * s); R.append(R[-1] + math.degrees(rot)); T.append(start + i / fps)
            per.append({'t': round(T[-1], 3), 'dx': round(tx * pxs, 2), 'dy': round(ty * pxs, 2),
                        'ds': round(s, 5), 'drot': round(math.degrees(rot), 3)})
        X, Y, S, R, T = map(np.array, (X, Y, S, R, T))
        Wout = w * pxs
        sp = np.sqrt(np.diff(X) ** 2 + np.diff(Y) ** 2 + (np.diff(np.log(S)) * Wout / 2) ** 2 +
                     (np.radians(np.diff(R)) * Wout / 2) ** 2) if len(X) > 1 else np.zeros(1)
        # "tak pernah berhenti" (ide video-sharingan, MIT, ditulis ulang): laju halus tidak pernah < ambang diam
        # DAN frame paling pelan >= 25% median shot (ease yang melambat sampai hampir nol ikut gagal)
        k = max(1, int(fps // 6))
        smp = np.convolve(sp, np.ones(k) / k, mode='valid') if len(sp) > k else sp
        stop = 0.002 * Wout   # 0,2 %W per frame
        never = bool(len(sp) >= fps // 2 and smp.min() >= stop and smp.min() >= 0.25 * np.median(smp))
        shots.append({
            'start': round(float(T[0]), 3), 'end': round(start + b / fps, 3), 'frames': int(b - a),
            'never_stops': never, 'enters_moving': bool(sp[0] >= stop), 'exits_moving': bool(sp[-1] >= stop),
            'speed_pctW_s': round(float(sp.mean()) * fps / Wout * 100, 2),
            'speed_mean': round(float(sp.mean()), 2), 'speed_p90': round(float(np.percentile(sp, 90)), 2),
            'still_share': round(float((sp < 1.0).mean()), 2),
            'punches': int(((sp > 3 * max(np.median(sp), 1.0)) & (sp > 15)).sum()),
            'pan': [round(float(X.min()), 1), round(float(X.max()), 1), round(float(Y.min()), 1), round(float(Y.max()), 1)],
            'zoom': [round(float(S.min()), 3), round(float(S.max()), 3)],
            'z_equiv': [round(persp * (1 - 1 / float(S.min())), 1), round(persp * (1 - 1 / float(S.max())), 1)],
            'rot': [round(float(R.min()), 2), round(float(R.max()), 2)],
            'keys': segments(T, X, Y, S, R, Wout, fps, persp),
            '_path': {'t': T.round(3).tolist(), 'x': X.round(1).tolist(), 'y': Y.round(1).tolist(),
                      's': S.round(4).tolist(), 'r': R.round(2).tolist()},
        })
    dur = len(F) / fps
    allsp = [s['speed_mean'] for s in shots for _ in range(max(1, s['frames']))]
    summary = {'video': path, 'start': start, 'seconds': round(dur, 3), 'fps': fps, 'px_scale_to': to_w or 'asli',
               'shots': len(shots), 'shot_len_median': round(float(np.median([s['frames'] / fps for s in shots])), 2),
               'speed_mean': round(float(np.mean(allsp)), 2),
               # %W/s = laju / lebar frame x 100: bisa dibanding antar-resolusi (1080p: 19,2 px/s = 1 %W/s)
               'speed_pctW_s': round(float(np.average([s['speed_pctW_s'] for s in shots], weights=[s['frames'] for s in shots])), 2),
               'never_stops_share': round(sum(s['frames'] for s in shots if s['never_stops']) / max(1, sum(s['frames'] for s in shots)), 2),
               'cut_while_moving_share': round(float(np.mean([s['exits_moving'] for s in shots[:-1]])) if len(shots) > 1 else 0.0, 2),
               'punch_per_10s': round(sum(s['punches'] for s in shots) / dur * 10, 2),
               'still_share': round(float(np.average([s['still_share'] for s in shots], weights=[s['frames'] for s in shots])), 2),
               'zoom_range_max': round(max(s['zoom'][1] / s['zoom'][0] for s in shots), 3),
               'rot_range_max': round(max(s['rot'][1] - s['rot'][0] for s in shots), 2)}
    return {'summary': summary, 'shots': shots, 'per_frame': per}


def plot(res, out):
    from PIL import Image, ImageDraw
    rows = [('x', (230, 80, 80)), ('y', (80, 160, 230)), ('s', (240, 200, 60)), ('r', (120, 220, 120))]
    Wd, Hr = 1600, 140
    im = Image.new('RGB', (Wd, Hr * 4 + 30), (18, 18, 18)); d = ImageDraw.Draw(im)
    t0, t1 = res['summary']['start'], res['summary']['start'] + res['summary']['seconds']
    X = lambda t: int((t - t0) / (t1 - t0) * (Wd - 20)) + 10
    for ri, (key, col) in enumerate(rows):
        y0 = 25 + ri * Hr
        d.text((12, y0), {'x': 'geser x', 'y': 'geser y', 's': 'zoom', 'r': 'putar'}[key], fill=col)
        vals = [v for sh in res['shots'] for v in sh['_path'][key]]
        lo, hi = min(vals), max(vals)
        if hi - lo < 1e-6: hi = lo + 1
        for sh in res['shots']:
            p = sh['_path']
            pts = [(X(t), y0 + Hr - 12 - int((v - lo) / (hi - lo) * (Hr - 30))) for t, v in zip(p['t'], p[key])]
            if len(pts) > 1: d.line(pts, fill=col, width=2)
            d.line([(X(sh['start']), y0), (X(sh['start']), y0 + Hr - 8)], fill=(70, 70, 70))
            for kf in sh['keys']:
                d.ellipse([X(kf['t']) - 2, y0 + 2, X(kf['t']) + 2, y0 + 6], fill=(255, 255, 255))
    for s in range(int(t0), int(t1) + 1):
        d.text((X(s), Hr * 4 + 14), str(s), fill=(150, 150, 150))
    im.save(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('video'); ap.add_argument('--start', type=float, default=0); ap.add_argument('--end', type=float)
    ap.add_argument('--width', type=int, default=640); ap.add_argument('--roi')
    ap.add_argument('--cuts', help='detik potong dipisah koma (mis. dari `hyperframes measure cuts`)')
    ap.add_argument('--to-w', type=int, help='nyatakan px dalam lebar target (mis. 1440)')
    ap.add_argument('--persp', type=float, default=1100)
    ap.add_argument('--exact-cuts', action='store_true', help='pakai --cuts saja (cut sendiri yang sudah diketahui)')
    ap.add_argument('--compare'); ap.add_argument('--compare-start', type=float, default=0)
    ap.add_argument('--compare-end', type=float)
    ap.add_argument('--out'); ap.add_argument('--png')
    ap.add_argument('--cam-js', action='store_true', help='cetak keyframe per shot dalam format CAM(sel, [[t, dur, props, ease]])')
    a = ap.parse_args()
    roi = tuple(map(int, a.roi.split(','))) if a.roi else None
    cuts = [float(c) for c in a.cuts.split(',')] if a.cuts else None
    to_w = a.to_w or (probe(a.compare)[0] if a.compare else None)
    r = analyse(a.video, a.start, a.end, a.width, roi, cuts, to_w, a.persp, a.exact_cuts and cuts is not None)
    if a.out:
        json.dump(r, open(a.out, 'w'), indent=1)
    if a.png:
        plot(r, a.png)
    if a.compare:
        c = analyse(a.compare, a.compare_start, a.compare_end, a.width, None, None, to_w, a.persp)
        print(f"{'ukuran':<18}{'ref':>10}{'hasil':>10}{'rasio':>8}")
        for k in ('speed_pctW_s', 'speed_mean', 'punch_per_10s', 'still_share', 'never_stops_share', 'zoom_range_max', 'rot_range_max', 'shot_len_median'):
            rv, cv = r['summary'][k], c['summary'][k]
            print(f"{k:<18}{rv:>10}{cv:>10}{(cv / rv if rv else float('nan')):>8.2f}")
        print('target: rasio 0,8-1,25 untuk speed_mean/punch_per_10s; still_share hasil <= ref')
    elif a.cam_js:
        for i, sh in enumerate(r['shots']):
            ks = ', '.join(f"[{k['t']:.3f},{k['dur']:.3f},{{x:{k['abs']['x']},y:{k['abs']['y']},z:{k['abs']['z']},"
                           f"rotation:{k['abs']['rotation']}}},\"{k['ease']}\"]" for k in sh['keys'])
            print(f"// shot {i} {sh['start']:.2f}-{sh['end']:.2f} (detik referensi; geser ke beat sendiri)\nCAM(\"#cam{i}\", [{ks}]);")
    else:
        s = dict(r['summary']); print(json.dumps(s, indent=1))
        for sh in r['shots']:
            print(f"shot {sh['start']:.2f}-{sh['end']:.2f}  laju {sh['speed_mean']} px/f  zoom {sh['zoom']}  "
                  f"putar {sh['rot']}  sentak {sh['punches']}  keys {len(sh['keys'])}")


if __name__ == '__main__':
    main()
