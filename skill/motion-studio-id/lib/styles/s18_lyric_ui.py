"""S18 — Lyric UI + kawanan pil (2 referensi Afiq 2026-12-04, style-library/S18-lyric-ui-pill-swarm/STYLE.md).

Ditulis ulang dari bedah ronde 2 (sheet 12 fps + tiap frame di transisi). Semua jeda di bawah = angka terukur dari
referensi, dalam frame 24 fps (F = 1/24 s). Kit sadar ukuran: tata letak memakai B.W/B.H saat dipanggil, jadi bisa
dipakai di 9:16 (demo) maupun kanvas lebar (hero README).

Ref A (showreel):
  PILLS    kawanan kapsul datar di grid gelap: pil pertama frame 1 sebagai blok polos, teks 1 frame kemudian, pil baru
           tiap 1-2 frame sampai penuh ±0,5 s; teks RGB split; kotak pelacak 1 px + titik hijau pindah tiap 2 frame;
           kamera dorong ±15%. Lalu: pil putih raksasa (DOF) -> whip -> frame merah penuh -> kata raksasa kabur lewat ->
           pil kait utuh ditarik mundur.
  WALL     dinding kata: lebar sel = panjang kata, tinggi baris tetap, sel foto di sela, isi berganti tiap 2 frame,
           zoom-out geometris kontinu sampai tekstur; ekor: kata jarang di atas foto ditile.
  BOARD    papan putih: potret abu-abu berbingkai tipis + kotak deteksi wajah hijau + garis penghubung + judul tulisan
           tangan; foto lompat/ganti tiap 2-3 frame; awalnya sisa sel kata larut.
  REPEAT   potret abu-abu layar penuh + maskot, wajah ganti tiap 2 frame (blok glitch), lalu step-repeat 3->5->6->10->14->20
           kolom tiap ±0,25 s dengan foto sumber berganti tiap langkah.
  WORLD    satu baris lirik per dunia: serif display rapat 2 baris (baris 2 menimpa baris 1) + keterangan kecil; kata
           masuk dengan blur fokus dan naik; partikel kupu-kupu lewat DI DEPAN; kamera dolly; keluar zoom blur.
  ORBIT    potret abu-abu tengah (ganti tiap 2 frame) + kotak wajah, cincin ubin duotone seperti bunga, garis putus-putus.
Ref B (phone lyric):
  POLAROID latar oranye + status bar iOS + polaroid miring berklip + stiker doodle; foto ganti tiap beat lewat 1 frame
           putih; gelembung chat diketik; lalu ledakan kolase 1-2 foto per frame + spin blur 4 frame.
  CHAT     layar sebelumnya MENGECIL jadi lampiran di thread iMessage (gelembung abu lirik, gelembung biru, kolom pesan,
           baris app, keyboard); isi lampiran terus bergerak; kamera zoom-in pelan.
  LOCK     lock screen gradien: tanggal, jam besar, widget cuaca; notifikasi gelap masuk dari bawah tiap ±0,1 s, isinya
           lirik diketik per kata; tumpukan bergeser + zoom out, frame terakhir hitam.
  CARDS    kartu viewer foto putih membuka dari kapsul (2->6 frame), menyusut ke kiri; kartu baru tiap ±0,7 s dari kanan,
           paralaks, kamera mengikuti, stiker pop.
  SCRAP    cutting mat di meja kayu + tali manik + foto ditempel per beat + kupu-kupu; lirik serif PUTIH tetap di kiri
           bawah (baris kecil berjarak lebar + baris besar rapat); light leak menyapu tiap ±0,5 s, kilat prisma,
           overexposure hangat -> kuning penuh.
  PIXFIELD kanvas putih, blok hijau kroma (1/30 lebar) acak TIAP FRAME; kartu video membuka dari garis tipis; lirik kecil
           diketik per kata; kupu-kupu piksel; stiker pertanyaan; subtitle samar.
  END      putih polos, lirik sans tebal kecil rata kiri diketik per kata, dua ilustrasi kecil + label mini "a × b".

Palet = PERAN (dari BRIEF): INK gelap · PAPER terang · ACC latar B (oranye ref) · HOT pil kait/frame merah · C2 limau ·
C3 biru · C4 magenta · C5 ungu · C6 kuning · C7 cyan · TRK kotak pelacak · PIX blok medan piksel · MSG gelembung biru.
Font: Inter Display 900 (pil, sel, jam), Inter 600/800 (UI), Gloock (lirik serif), JetBrains Mono (label), Caveat (judul
tulisan tangan).

Pakai di build/gen.py:
    from styles import _base as B, s18_lyric_ui as S
    B.init(__file__); S.use(dict(INK=..., ACC=..., HOT=...))
    t = S.PILLS('s1', 0.0, 2.5, ['kata', ...], hook='KAIT', sub=('Nama', 'Album@2026'))
    t = S.WALL('s2', t, 1.8, ['KATA', ...], faces)        # faces = path crop wajah persegi
    ...
    B.index(t, bg=S.PAL['INK'], audio=[...])
Waktu di dalam fungsi = detik LOKAL adegan. Keadaan awal memakai tl.set(..., 0) + CSS tersembunyi (worker render dingin
membuang gsap.set; lessons 2026-12-03). Gambar buatan PIL (dinding kata, maskot, medan piksel, kupu-kupu piksel) ditulis
ke assets/gen/ proyek.
"""
import hashlib
import math
import os
import random

from . import _base as B

SIZE = (1080, 1920)
FPS = 24
F = 1 / FPS
FONTS = [('Inter Display', 'InterDisplay-Black.otf', 900, 'normal'), ('Inter', 'Inter-SemiBold.otf', 600, 'normal'),
         ('Inter', 'Inter-ExtraBold.otf', 800, 'normal'), ('JetBrains Mono', 'JetBrainsMono-VF.ttf', '100 800', 'normal'),
         ('Gloock', 'Gloock.ttf', 400, 'normal'), ('Caveat', 'Caveat-VF.ttf', '400 700', 'normal')]
DEMO_PAL = dict(INK='#08090D', PAPER='#F7F5F0', ACC='#F2501E', HOT='#E8141B', C2='#7CF03A', C3='#1E2BFF', C4='#C21FB0',
                C5='#8A3CFF', C6='#FFE14D', C7='#22D3EE', TRK='#FF2A2A', PIX='#00FF00', MSG='#1D8BFF')
PAL = dict(DEMO_PAL)


def use(pal=None):
    PAL.clear()
    PAL.update(DEMO_PAL)
    PAL.update(pal or {})
    B.use_fonts(FONTS)
    return PAL


# ---------------------------------------------------------------- utilitas
def _lum(c):
    c = c.lstrip('#')
    r, g, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
    return .3 * r + .59 * g + .11 * b


def _fg(c):
    return PAL['INK'] if _lum(c) > 150 else '#FFFFFF'


def _pill_cols():
    """urutan warna pil ref A: biru, merah, limau, ungu, magenta, abu, putih, cokelat."""
    return [PAL['C3'], PAL['HOT'], PAL['C2'], PAL['C5'], PAL['C4'], '#3A3A3A', '#ECEAF2', B.mix(PAL['ACC'], '#1a0a04', .62)]


def _wall_cols():
    return [PAL[k] for k in ('C7', 'C2', 'C3', 'C5', 'HOT', 'C4', 'C6')]


def _gen(name, ext):
    """path relatif + absolut untuk aset buatan di assets/gen/."""
    rel = f'assets/gen/{name}.{ext}'
    os.makedirs(f'{B.ROOT}/assets/gen', exist_ok=True)
    return rel, f'{B.ROOT}/{rel}'


def _key(*a):
    return hashlib.sha1(repr(a).encode()).hexdigest()[:10]


def _scene(id_, start, dur, css, body, js, hidden=(), bg=None):
    W, H = B.W, B.H
    hid = ''.join(f'\n#{h}{{opacity:0;visibility:hidden}}' for h in hidden)
    init = ''.join(f'tl.set("#{h}",{{autoAlpha:0}},0);' for h in hidden)
    html = f"""<template>
  <style>
.{id_}{{position:absolute;inset:0;overflow:hidden;background:{bg or PAL['INK']};color:{PAL['PAPER']};font-family:Inter,sans-serif}}
.{id_} img{{display:block}}
{css}{hid}
  </style>
  <div id="root" data-composition-id="{id_}" data-width="{W}" data-height="{H}">
    <div class="{id_}">{body}</div>
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{paused: true}});
      {init}
{js}
      tl.set({{}}, {{}}, {dur} - 0.01);
      window.__timelines["{id_}"] = tl;
    }})();
  </script>
</template>
"""
    B.write_scene(id_, start, dur, html)
    return round(start + dur, 3)


def _show(i, t):
    return f'tl.set("#{i}",{{autoAlpha:1}},{t:.4f});'


def _hide(i, t):
    return f'tl.set("#{i}",{{autoAlpha:0}},{t:.4f});'


def _cycle(ids, t0, t1, every=2, seed=None, hold_last=True):
    """tampilkan satu dari `ids` (bertumpuk, tersembunyi di awal) bergantian tiap `every` frame dari t0 sampai t1.
    seed=None -> urut; seed angka -> acak tanpa mengulang yang sama berturut-turut."""
    r = random.Random(seed) if seed is not None else None
    js, prev, k = '', None, 0
    while t0 + k * every * F < t1 - 1e-6:
        t = t0 + k * every * F
        if r:
            i = r.randrange(len(ids))
            while len(ids) > 1 and i == prev:
                i = r.randrange(len(ids))
        else:
            i = k % len(ids)
        if prev is not None and prev != i:
            js += _hide(ids[prev], t)
        if prev != i:
            js += _show(ids[i], t)
        prev, k = i, k + 1
    if not hold_last and prev is not None:
        js += _hide(ids[prev], t1)
    return js


def _typed(sid, tag, words, t0, step, cls=''):
    """kata-kata sebagai span tersembunyi + js yang memunculkannya satu per satu (diketik per kata)."""
    html = ''.join(f'<span id="{sid}-{tag}{i}" class="{cls}">{w}</span> ' for i, w in enumerate(words))
    js = ''.join(_show(f'{sid}-{tag}{i}', t0 + i * step) for i in range(len(words)))
    return html, js, [f'{sid}-{tag}{i}' for i in range(len(words))]


# ---------------------------------------------------------------- aset buatan (PIL)
def mascot():
    """maskot kartun orisinal (kepala kucing bulat, mata besar, senyum) PNG transparan 420x420."""
    from PIL import Image, ImageDraw
    rel, ab = _gen('s18-mascot', 'png')
    if os.path.exists(ab):
        return rel
    s = 4
    im = Image.new('RGBA', (420 * s, 420 * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    k, L = (20, 20, 22, 255), 9 * s
    d.polygon([(70 * s, 150 * s), (95 * s, 30 * s), (180 * s, 95 * s)], fill='white', outline=k, width=L)
    d.polygon([(350 * s, 150 * s), (325 * s, 30 * s), (240 * s, 95 * s)], fill='white', outline=k, width=L)
    d.polygon([(100 * s, 120 * s), (108 * s, 62 * s), (152 * s, 98 * s)], fill=(255, 150, 190, 255))
    d.polygon([(320 * s, 120 * s), (312 * s, 62 * s), (268 * s, 98 * s)], fill=(255, 150, 190, 255))
    d.ellipse([40 * s, 80 * s, 380 * s, 400 * s], fill='white', outline=k, width=L)
    for cx in (150, 270):
        d.ellipse([(cx - 52) * s, 150 * s, (cx + 52) * s, 280 * s], fill='white', outline=k, width=L)
        d.ellipse([(cx - 22) * s, 196 * s, (cx + 26) * s, 266 * s], fill=k)
        d.ellipse([(cx - 8) * s, 206 * s, (cx + 8) * s, 224 * s], fill='white')
    d.ellipse([80 * s, 270 * s, 125 * s, 305 * s], fill=(255, 140, 170, 200))
    d.ellipse([295 * s, 270 * s, 340 * s, 305 * s], fill=(255, 140, 170, 200))
    d.pieslice([150 * s, 250 * s, 270 * s, 360 * s], 0, 180, fill=(30, 10, 14, 255), outline=k, width=L)
    d.chord([182 * s, 318 * s, 238 * s, 360 * s], 180, 360, fill=(255, 110, 130, 255))
    d.ellipse([196 * s, 268 * s, 224 * s, 286 * s], fill=k)
    im.resize((420, 420), Image.LANCZOS).save(ab, optimize=True)
    return rel


def _eye_band(src_rel):
    """pita mata dari crop wajah persegi (sel foto dinding kata)."""
    from PIL import Image
    im = Image.open(B.asset(src_rel)).convert('RGB')
    w, h = im.size
    return im.crop((int(w * .1), int(h * .28), int(w * .9), int(h * .48)))


def wall_tiles(words, faces, n=4, sparse=0, seed=19, rh=96, tw=2160, th=3840):
    """ubin dinding kata (JPEG padat, n varian) + varian jarang (PNG transparan). Lebar sel = lebar kata."""
    from PIL import Image, ImageDraw, ImageFont
    font = ImageFont.truetype(B.font_file('InterDisplay-Black.otf'), int(rh * .6))
    cols = _wall_cols()
    bands = [_eye_band(f) for f in faces]
    out = []
    for v in range(n + sparse):
        thin = v >= n
        k = _key(words, faces, v, thin, seed, rh, tw, th, tuple(cols))
        rel, ab = _gen(f's18-wall-{k}', 'png' if thin else 'jpg')
        out.append(rel)
        if os.path.exists(ab):
            continue
        r = random.Random(seed * 100 + v)
        im = Image.new('RGBA' if thin else 'RGB', (tw, th), (0, 0, 0, 0) if thin else (12, 10, 18))
        d = ImageDraw.Draw(im)
        for y in range(0, th, rh):
            x = -r.randint(0, rh * 3)
            while x < tw:
                if not thin and bands and r.random() < .07:
                    cw = int(rh * 4)
                    im.paste(r.choice(bands).resize((cw, rh)), (x, y))
                    x += cw
                    continue
                w = r.choice(words)
                cw = int(font.getlength(w) + rh * .36)
                if thin and r.random() > .22:
                    x += cw
                    continue
                c = r.choice(cols)
                d.rectangle([x, y, x + cw - 1, y + rh - 1], fill=c)
                fg = (12, 10, 18) if _lum(c) > 150 else (255, 255, 255)
                d.text((x + rh * .18, y + rh * .5), w, font=font, fill=fg, anchor='lm')
                x += cw
        im.save(ab, quality=84) if not thin else im.save(ab, optimize=True)
    return out[:n], out[n:]


def pix_masks(n=10, seed=30, cols=30):
    """medan blok hijau: n PNG transparan, ukuran blok = W/cols, gumpalan acak dengan kepadatan naik-turun."""
    from PIL import Image, ImageDraw
    W, H = B.W, B.H
    bs = W / cols
    rows = int(H / bs) + 1
    out = []
    for v in range(n):
        k = _key(v, seed, cols, W, H, PAL['PIX'])
        rel, ab = _gen(f's18-pix-{k}', 'png')
        out.append(rel)
        if os.path.exists(ab):
            continue
        r = random.Random(seed * 50 + v)
        g = [[r.random() for _ in range(cols + 2)] for _ in range(rows + 2)]
        dens = r.uniform(.24, .46)
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        for y in range(rows):
            for x in range(cols):
                a = (g[y][x + 1] + g[y + 2][x + 1] + g[y + 1][x] + g[y + 1][x + 2] + 2 * g[y + 1][x + 1]) / 6
                if a > 1 - dens * .9 or r.random() < dens * .18:
                    d.rectangle([round(x * bs), round(y * bs), round((x + 1) * bs) - 1, round((y + 1) * bs) - 1], fill=PAL['PIX'])
        im.save(ab, optimize=True)
    return out


def pix_butterfly(seed=31):
    """kupu-kupu mosaik (efek Mosaic): 2 frame kepak, PNG piksel besar."""
    from PIL import Image
    r = random.Random(seed)
    tones = [(70, 150, 255), (110, 190, 255), (150, 120, 255), (60, 90, 200), (190, 220, 255), (120, 80, 210)]
    out = []
    for fr, sx in enumerate((1.0, .45)):
        rel, ab = _gen(f's18-pbf{fr}-{_key(seed, sx)}', 'png')
        out.append(rel)
        if os.path.exists(ab):
            continue
        im = Image.new('RGBA', (18, 14), (0, 0, 0, 0))
        for y in range(14):
            for x in range(18):
                dx, dy = (x - 8.5) / (8.5 * sx), (y - 6.5) / 6.5
                up = dy < 0 and dx * dx / .9 + (dy + .25) ** 2 / .55 < 1
                lo = dy >= 0 and dx * dx / .5 + (dy - .2) ** 2 / .5 < 1
                body = abs(x - 8.5) < 1 and abs(dy) < .9
                if body:
                    im.putpixel((x, y), (40, 40, 90, 255))
                elif (up or lo) and abs(dx) > .08:
                    im.putpixel((x, y), (*r.choice(tones), 255))
        im.resize((18 * 12, 14 * 12), Image.NEAREST).save(ab, optimize=True)
    return out


def tile_portrait(src_rel, cx, cy, seed=0, w=480, h=600):
    """potret abu-abu 4:5 di sekitar wajah + maskot di samping (ubin step-repeat)."""
    from PIL import Image, ImageOps
    k = _key(src_rel, cx, cy, seed, w, h, 2)
    rel, ab = _gen(f's18-tile-{k}', 'jpg')
    if os.path.exists(ab):
        return rel
    im = ImageOps.grayscale(Image.open(B.asset(src_rel)))
    iw, ih = im.size
    ch = int(min(ih, iw * h / w) * .62)
    cw = int(ch * w / h)
    x0 = max(0, min(iw - cw, int(cx * iw - cw * .62)))
    y0 = max(0, min(ih - ch, int(cy * ih - ch * .42)))
    im = ImageOps.autocontrast(im.crop((x0, y0, x0 + cw, y0 + ch)).resize((w, h), Image.LANCZOS), cutoff=1).point(lambda v: 28 + v * .7).convert('RGB')
    m = Image.open(f'{B.ROOT}/{mascot()}').convert('LA').resize((int(w * .42), int(w * .42)))
    m = m.convert('RGBA')
    im.paste(m, (int(w * .01), int(h * .3)), m)
    im.save(ab, quality=86)
    return rel


# ---------------------------------------------------------------- SVG kecil
def _svg(kind, c='#fff', c2='#000'):
    S = {
        'star': f'<svg viewBox="0 0 100 100"><path d="M50 4 61 37 96 38 68 59 78 94 50 73 22 94 32 59 4 38 39 37Z" fill="{c}"/></svg>',
        'burst': '<svg viewBox="0 0 100 100"><path d="' + 'M' + ' '.join(
            f'{50 + (46 if i % 2 == 0 else 22) * math.cos(i * math.pi / 8):.1f} {50 + (46 if i % 2 == 0 else 22) * math.sin(i * math.pi / 8):.1f}'
            for i in range(16)) + f'Z" fill="{c}"/></svg>',
        'flower': '<svg viewBox="0 0 100 100">' + ''.join(
            f'<ellipse cx="50" cy="24" rx="15" ry="24" fill="{c}" transform="rotate({a} 50 50)"/>' for a in range(0, 360, 60))
                  + f'<circle cx="50" cy="50" r="15" fill="{c2}"/><circle cx="44" cy="47" r="2.5" fill="#222"/><circle cx="56" cy="47" r="2.5" fill="#222"/>'
                    '<path d="M43 55q7 6 14 0" stroke="#222" stroke-width="2.5" fill="none"/></svg>',
        'smile': f'<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="44" fill="{c}" stroke="#222" stroke-width="4"/>'
                 '<circle cx="36" cy="42" r="5" fill="#222"/><circle cx="64" cy="42" r="5" fill="#222"/>'
                 '<path d="M30 58q20 22 40 0" stroke="#222" stroke-width="5" fill="none" stroke-linecap="round"/></svg>',
        'rays': f'<svg viewBox="0 0 100 100"><g fill="{c}" stroke="#222" stroke-width="3">'
                '<path d="M10 20 60 8 62 26 14 34Z"/><path d="M8 44 58 40 58 56 8 60Z"/><path d="M12 70 60 66 56 84 16 92Z"/></g></svg>',
        'note': f'<svg viewBox="0 0 100 100"><path d="M30 80a10 8 0 1 1 0-1V22l40-10v56" stroke="{c}" stroke-width="7" fill="none"/>'
                f'<ellipse cx="62" cy="70" rx="11" ry="8" fill="{c}"/><ellipse cx="22" cy="80" rx="11" ry="8" fill="{c}"/></svg>',
        'wave': f'<svg viewBox="0 0 120 60"><rect x="4" y="4" width="112" height="52" rx="14" fill="{c}" stroke="#123" stroke-width="3"/>'
                '<path d="M16 34l8-12 8 16 8-16 8 16 8-16 8 16 8-16 8 16 8-12" stroke="#fff" stroke-width="5" fill="none" stroke-linejoin="round"/></svg>',
        'clip': f'<svg viewBox="0 0 60 120"><path d="M20 110V24a14 14 0 0 1 28 0v74a9 9 0 0 1-18 0V34" stroke="{c}" stroke-width="7" fill="none" stroke-linecap="round"/></svg>',
        'duck': '<svg viewBox="0 0 100 100"><path d="M20 70q0-30 30-32 4-22 22-18 14 4 10 20l14 6-14 6q-2 20-28 26-34 6-34-8Z" fill="#fff" stroke="#222" stroke-width="4"/>'
                '<circle cx="70" cy="34" r="4" fill="#222"/><path d="M82 46l14 6-14 6Z" fill="#FF9A1F" stroke="#222" stroke-width="3"/></svg>',
        'spiral': f'<svg viewBox="0 0 100 100"><path d="M50 50m0-6a6 6 0 1 1-6 6 12 12 0 0 1 12-12 18 18 0 0 1 18 18 24 24 0 0 1-24 24 30 30 0 0 1-30-30 36 36 0 0 1 36-36" stroke="{c}" stroke-width="8" fill="none" stroke-linecap="round"/></svg>',
        'butterfly': f'<svg viewBox="0 0 100 80"><path d="M50 40C38 6 8 0 6 18s18 26 44 22C24 46 10 66 26 74s22-14 24-34C52 60 58 82 74 74s2-28-24-34c26 4 46-4 44-22S62 6 50 40Z" fill="{c}" stroke="{c2}" stroke-width="2"/>'
                     f'<rect x="48" y="26" width="4" height="30" rx="2" fill="{c2}"/></svg>',
        'rainbow': '<svg viewBox="0 0 120 70">' + ''.join(
            f'<path d="M{10 + i * 7} 66a{50 - i * 7} {50 - i * 7} 0 0 1 {100 - i * 14} 0" stroke="{col}" stroke-width="7" fill="none"/>'
            for i, col in enumerate(['#E8141B', '#FF9A1F', '#FFE14D', '#3BC452', '#1D8BFF', '#8A3CFF'])) + '</svg>',
        'cassette': f'<svg viewBox="0 0 120 80"><rect x="4" y="4" width="112" height="72" rx="10" fill="{c}" stroke="#222" stroke-width="4"/>'
                    '<rect x="18" y="18" width="84" height="30" rx="6" fill="#fff" stroke="#222" stroke-width="3"/>'
                    '<circle cx="40" cy="33" r="8" fill="#222"/><circle cx="80" cy="33" r="8" fill="#222"/><path d="M30 76l8-16h44l8 16" fill="none" stroke="#222" stroke-width="3"/></svg>',
    }
    return S[kind]


IOS = {
    'sig': '<svg viewBox="0 0 34 20"><rect x="0" y="13" width="6" height="7" rx="1.5"/><rect x="9" y="9" width="6" height="11" rx="1.5"/>'
           '<rect x="18" y="5" width="6" height="15" rx="1.5"/><rect x="27" y="0" width="6" height="20" rx="1.5"/></svg>',
    'wifi': '<svg viewBox="0 0 28 20"><path d="M14 20l-5-5a7 7 0 0 1 10 0Z"/><path d="M4 11a14 14 0 0 1 20 0l-3 3a10 10 0 0 0-14 0Z"/>'
            '<path d="M0 7a20 20 0 0 1 28 0l-3 3a16 16 0 0 0-22 0Z"/></svg>',
    'bat': '<svg viewBox="0 0 46 22"><rect x="1" y="1" width="40" height="20" rx="6" fill="none" stroke="currentColor" stroke-width="2" opacity=".45"/>'
           '<rect x="4" y="4" width="34" height="14" rx="3.5"/><rect x="43" y="7" width="3" height="8" rx="1.5" opacity=".45"/></svg>',
}


def _statusbar(clock, u, color='#fff'):
    return (f'<div class="sb" style="color:{color};font:600 {15 * u:.0f}px Inter;height:{44 * u:.0f}px;padding:0 {26 * u:.0f}px">'
            f'<span>{clock}</span><span class="sbi" style="gap:{6 * u:.0f}px">'
            + ''.join(f'<i style="width:{w * u:.0f}px;height:{12 * u:.0f}px;fill:{color};color:{color}">{IOS[k]}</i>'
                      for k, w in (('sig', 18), ('wifi', 17), ('bat', 26))) + '</span></div>')


_st = 'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
ICON = {
    'cam': f'<svg viewBox="0 0 24 20" {_st}><path d="M2 6h5l2-3h6l2 3h5v12H2Z"/><circle cx="12" cy="11" r="4"/></svg>',
    'app': f'<svg viewBox="0 0 24 24" {_st}><circle cx="12" cy="12" r="10"/><path d="M8 17l4-10 4 10M9.5 13h5"/></svg>',
    'share': f'<svg viewBox="0 0 24 24" {_st}><path d="M12 3v12M7 8l5-5 5 5M5 12v8h14v-8"/></svg>',
    'heart': f'<svg viewBox="0 0 24 24" {_st}><path d="M12 20s-8-5-8-11a4.5 4.5 0 0 1 8-2.5A4.5 4.5 0 0 1 20 9c0 6-8 11-8 11Z"/></svg>',
    'info': f'<svg viewBox="0 0 24 24" {_st}><circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/></svg>',
    'adj': f'<svg viewBox="0 0 24 24" {_st}><path d="M4 7h10M18 7h2M4 17h2M10 17h10"/><circle cx="16" cy="7" r="2"/><circle cx="8" cy="17" r="2"/></svg>',
    'trash': f'<svg viewBox="0 0 24 24" {_st}><path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/></svg>',
    'cloud': '<svg viewBox="0 0 32 22"><path d="M8 21a7 7 0 0 1-1-14 9 9 0 0 1 17 2 6 6 0 0 1 0 12Z" fill="#F7EFD8"/></svg>',
}

SB_CSS = '.sb{position:absolute;left:0;right:0;top:0;display:flex;justify-content:space-between;align-items:center;z-index:50}' \
         '.sbi{display:flex;align-items:center}.sbi i{display:block}.sbi svg{width:100%;height:100%;display:block}'


# ================================================================ A1-2 PILLS
def PILLS(sid, start, dur, words, hook, sub=('', ''), seed=18, swarm=1.4):
    """kawanan pil (0..swarm) lalu dorong ke pil kait (swarm..dur; ref 1,18 s). words[0] = kata di pil putih raksasa."""
    W, H = B.W, B.H
    r = random.Random(seed)
    cols = _pill_cols()
    u = min(W, H * 1.33)
    ph0 = u * .12
    pills, spawn = [], []
    y = -H * .12
    row = 0
    while y < H * 1.12:
        x = -u * r.uniform(.05, .35)
        while x < W * 1.15:
            h = ph0 * r.choice([.75, .9, 1, 1.15, 1.3])
            w = h * r.uniform(3.6, 5.2)
            pills.append((x, y + r.uniform(-.15, .15) * h, w, h, row))
            x += w * r.uniform(.62, .95)
        y += ph0 * .78
        row += 1
    n = len(pills)
    cx, cy = W * .52, H * .38
    order = sorted(range(n), key=lambda i: math.hypot(pills[i][0] + pills[i][2] / 2 - cx, pills[i][1] - cy) * r.uniform(.6, 1.4))
    fr = {}
    for k, i in enumerate(order):
        fr[i] = 1 + round(12 * (k / max(1, n - 1)) ** .4)
    html, hidden, js = '', [], ''
    for i, (x, y, w, h, rw) in enumerate(pills):
        c = cols[(i * 3 + rw) % len(cols)]
        fg = _fg(c)
        word = r.choice(words)
        fs = h * .46
        blur = f'filter:blur({2.6 if y < H * .22 else 1.2:.1f}px);' if y < H * .3 else ''
        sm = (f'<small style="font-size:{h * .14:.0f}px">{sub[0]}<br>{sub[1]}</small>' if any(sub) else '')
        html += (f'<div class="pl" id="{sid}-p{i}" style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;z-index:{rw * 10 + i % 7};{blur}">'
                 f'<div class="bk" style="background:linear-gradient(180deg,{B.mix(c, "#ffffff", .22)},{c} 40%,{B.mix(c, "#000000", .3)})"></div>'
                 f'<div class="tx" id="{sid}-t{i}" style="color:{fg};font-size:{fs:.0f}px"><i class="dt" style="background:{fg}"></i><b>{word}</b>{sm}</div>'
                 f'<div class="tk" id="{sid}-k{i}"></div></div>')
        hidden += [f'{sid}-p{i}', f'{sid}-t{i}', f'{sid}-k{i}']
        js += _show(f'{sid}-p{i}', fr[i] * F) + _show(f'{sid}-t{i}', (fr[i] + 1) * F)
    # garis titik tipis di antara pil
    lines = ''.join(f'<i class="ln" style="left:{r.uniform(0, W):.0f}px;top:{r.uniform(0, H):.0f}px;width:{r.uniform(.3, .7) * W:.0f}px;'
                    f'transform:rotate({r.uniform(-50, 50):.0f}deg)"></i>' for _ in range(7))
    # kotak pelacak: tiap 2 frame pindah ke 5 pil acak yang sudah tampil (kadang satu kotak besar membingkai pil)
    on = []
    for f in range(2, int(swarm * FPS), 2):
        t = f * F
        for i in on:
            js += _hide(f'{sid}-k{i}', t)
        vis = [i for i in range(n) if fr[i] + 1 <= f]
        on = r.sample(vis, min(5, len(vis)))
        for j, i in enumerate(on):
            if j == 0 and r.random() < .3:
                st = 'left:"-2%",top:"-8%",width:"104%",height:"116%"'
            else:
                st = f'left:"{r.uniform(8, 60):.0f}%",top:"{r.uniform(22, 42):.0f}%",width:"{r.uniform(6, 22):.0f}%",height:"{r.uniform(26, 50):.0f}%"'
            js += f'tl.set("#{sid}-k{i}",{{autoAlpha:1,{st}}},{t:.4f});'
    js += ''.join(_hide(f'{sid}-k{i}', swarm) for i in on)
    js += (f'tl.fromTo("#{sid}-w",{{scale:1,x:0,y:0}},{{scale:1.16,x:{-W * .03:.0f},y:{H * .02:.0f},duration:{swarm},ease:"power1.inOut"}},0);'
           + _hide(f'{sid}-a', swarm))
    # ---- dorong ke pil kait (skala waktu ref 1,18 s)
    k = (dur - swarm) / 1.18
    T = lambda x: swarm + x * k  # noqa: E731
    big = words[0]
    bgp = ''.join(f'<div class="bp" style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;background:{c};color:{_fg(c)};font-size:{h * .46:.0f}px">'
                  f'<i class="dt" style="background:{_fg(c)}"></i>{wd}</div>'
                  for x, y, w, h, c, wd in [(-W * .2, H * .04, W * 1.0, u * .26, PAL['C2'], r.choice(words)),
                                            (W * .35, H * .2, W * .9, u * .24, PAL['C5'], r.choice(words)),
                                            (-W * .3, H * .33, W * .8, u * .22, PAL['C3'], r.choice(words))])
    q = (f'<div id="{sid}-q" class="lay"><div id="{sid}-qc" class="lay">{bgp}'
         f'<div class="gp" style="left:{-W * .06:.0f}px;top:{H * .54:.0f}px;width:{W * 1.6:.0f}px;height:{u * .4:.0f}px;font-size:{u * .2:.0f}px">'
         f'<i class="dt" style="background:{PAL["INK"]}"></i><b>{big}</b>'
         f'<span class="tk on" style="left:12%;top:30%;width:9%;height:40%"></span><span class="tk on" style="left:34%;top:52%;width:14%;height:26%"></span></div>'
         f'</div></div>')
    red = (f'<div id="{sid}-r" class="lay" style="background:radial-gradient(70% 60% at 45% 45%,{B.mix(PAL["HOT"], "#ffffff", .12)},{B.mix(PAL["HOT"], "#000000", .25)})">'
           f'<span class="tk on" style="left:22%;top:40%;width:12%;height:4%"></span><span class="tk on" style="left:48%;top:46%;width:20%;height:6%"></span>'
           f'<div id="{sid}-g" class="gw" style="font-size:{u * .6:.0f}px;top:{H * .5 - u * .36:.0f}px">{hook}</div></div>')
    hk_w = W * .9
    hk = (f'<div id="{sid}-h" class="lay">'
          + ''.join(f'<div class="bp" style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{u * .2:.0f}px;background:{c};color:{_fg(c)};'
                    f'font-size:{u * .09:.0f}px;filter:blur(5px)"><i class="dt" style="background:{_fg(c)}"></i>{wd}</div>'
                    for x, y, w, c, wd in [(-W * .25, H * .5 - u * .5, W * .8, PAL['C2'], r.choice(words)),
                                           (W * .45, H * .5 - u * .44, W * .8, PAL['C5'], r.choice(words)),
                                           (-W * .1, H * .5 + u * .3, W * .7, '#ECEAF2', r.choice(words)),
                                           (W * .55, H * .5 + u * .26, W * .6, PAL['C3'], r.choice(words))])
          + f'<div id="{sid}-hp" class="gp" style="left:{(W - hk_w) / 2:.0f}px;top:{H * .5 - u * .16:.0f}px;width:{hk_w:.0f}px;height:{u * .32:.0f}px;'
            f'background:linear-gradient(180deg,{B.mix(PAL["HOT"], "#ffffff", .2)},{PAL["HOT"]} 45%,{B.mix(PAL["HOT"], "#000000", .3)});'
            f'font-size:{B.fit(hook, "InterDisplay-Black.otf", hk_w * .72, int(u * .2))}px;justify-content:center">'
            f'<i class="dt" style="background:{PAL["INK"]}"></i><b>{hook}</b>'
            f'<span class="tk on" style="left:30%;top:24%;width:16%;height:52%"></span></div></div>')
    hidden += [f'{sid}-q', f'{sid}-r', f'{sid}-g', f'{sid}-h']
    js += (_show(f'{sid}-q', T(0)) + f'tl.fromTo("#{sid}-qc",{{scale:1,y:0,x:0,filter:"blur(0px)"}},{{scale:1.1,y:{-H * .03:.0f},x:0,filter:"blur(0px)",duration:{.52 * k:.3f},ease:"none"}},{T(0):.4f});'
           f'tl.to("#{sid}-qc",{{x:{-W * 1.3:.0f},filter:"blur(18px)",duration:{.08 * k:.3f},ease:"power2.in"}},{T(.52):.4f});'
           + _hide(f'{sid}-q', T(.6)) + _show(f'{sid}-r', T(.6))
           + _show(f'{sid}-g', T(.82)) + f'tl.fromTo("#{sid}-g",{{x:{W * .35:.0f},filter:"blur(12px)"}},{{x:{-W * .25:.0f},filter:"blur(9px)",duration:{.2 * k:.3f},ease:"none"}},{T(.82):.4f});'
           + _hide(f'{sid}-r', T(1.0)) + _show(f'{sid}-h', T(1.0))
           + f'tl.fromTo("#{sid}-hp",{{scale:2.1,filter:"blur(6px)"}},{{scale:1,filter:"blur(0px)",duration:{.16 * k:.3f},ease:"expo.out"}},{T(1.0):.4f});')
    css = f"""
.{sid}{{background:{PAL['INK']}!important}}
.{sid} .grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.07) 1px,transparent 1px);background-size:{u / 24:.0f}px {u / 24:.0f}px}}
#{sid}-a{{position:absolute;inset:0;perspective:{u * 1.4:.0f}px;overflow:hidden}}
#{sid}-w{{position:absolute;inset:0;transform-origin:50% 45%}}
#{sid}-w0{{position:absolute;inset:0;transform:rotateX(14deg) rotateY(-9deg) rotateZ(-4deg);transform-origin:50% 50%}}
.{sid} .pl{{position:absolute}}
.{sid} .bk{{position:absolute;inset:0;border-radius:999px;box-shadow:inset 0 {ph0 * -.08:.0f}px {ph0 * .12:.0f}px rgba(0,0,0,.25),inset 0 {ph0 * .06:.0f}px {ph0 * .1:.0f}px rgba(255,255,255,.28),0 {ph0 * .1:.0f}px {ph0 * .25:.0f}px rgba(0,0,0,.55)}}
.{sid} .tx{{position:absolute;inset:0;display:flex;align-items:center;gap:.28em;padding:0 .55em;white-space:nowrap;overflow:hidden;border-radius:999px}}
.{sid} .tx b,.{sid} .gp b{{font-family:"Inter Display";font-weight:900;letter-spacing:-.03em;text-shadow:-.045em 0 0 rgba(255,20,40,.75),.045em 0 0 rgba(30,90,255,.75)}}
.{sid} .tx small{{font-family:Inter;font-weight:600;line-height:1.12;margin-left:auto;padding-left:.8em;opacity:.85;letter-spacing:0}}
.{sid} .dt{{width:.24em;height:.24em;border-radius:50%;display:block;flex:none}}
.{sid} .tk{{position:absolute;border:1.5px solid {PAL['TRK']};z-index:5}}
.{sid} .tk::after{{content:"";position:absolute;left:50%;top:50%;width:5px;height:5px;margin:-2.5px;border-radius:50%;background:#3BFF5A}}
.{sid} .ln{{position:absolute;height:0;border-top:1.5px dotted rgba(255,255,255,.35);transform-origin:0 0;z-index:900}}
.{sid} .lay{{position:absolute;inset:0;overflow:hidden}}
#{sid}-q{{background:{PAL['INK']}}}
.{sid} .bp{{position:absolute;border-radius:999px;display:flex;align-items:center;gap:.3em;padding:0 .6em;font-family:"Inter Display";font-weight:900;letter-spacing:-.03em;filter:blur(7px);white-space:nowrap;overflow:hidden}}
.{sid} .gp{{position:absolute;border-radius:999px;display:flex;align-items:center;gap:.25em;padding:0 .45em;color:{PAL['INK']};white-space:nowrap;
  background:linear-gradient(180deg,#ffffff,#ECEAF2 45%,#B9B7C2);box-shadow:0 30px 70px rgba(0,0,0,.6)}}
.{sid} .gw{{position:absolute;left:0;white-space:nowrap;font-family:"Inter Display";font-weight:900;color:{PAL['INK']};letter-spacing:-.04em;line-height:1}}
#{sid}-h{{background:{PAL['INK']}}}
"""
    body = (f'<div id="{sid}-a"><div class="grid"></div><div id="{sid}-w"><div id="{sid}-w0">{html}{lines}</div></div></div>{q}{red}{hk}')
    return _scene(sid, start, dur, css, body, js, hidden)


# ================================================================ A3-4 WALL
def WALL(sid, start, dur, words, faces, tail=.55, seed=19):
    """dinding kata zoom-out geometris (0..dur-tail), lalu kata jarang di atas foto ditile (tail)."""
    W, H = B.W, B.H
    dense, thin = wall_tiles(words, faces, n=4, sparse=3, seed=seed)
    tw, th, rh = 2160, 3840, 96
    zoom = dur - tail
    avg = 2.4 * rh
    d0 = W / (6 * avg)
    d1 = max(5 / rh, W / 1080 * 7 / rh)
    R = d1 / d0
    dl = ''.join(f'<div class="wt" id="{sid}-d{i}" style="background-image:url({p})"></div>' for i, p in enumerate(dense))
    band_rel, band_ab = _gen(f's18-band-{_key(tuple(faces))}', 'jpg')
    if not os.path.exists(band_ab):
        from PIL import Image
        bt = Image.new('RGB', (960, 960))
        bands = [_eye_band(f).resize((480, 120)) for f in faces]
        for y in range(8):
            for x in range(-1, 3):
                bt.paste(bands[(x + y) % len(bands)], (x * 480 + (240 if y % 2 else 0), y * 120))
        bt.save(band_ab, quality=86)
    tl_ = ''.join(f'<div class="wt" id="{sid}-s{i}" style="background-image:url({p})"></div>' for i, p in enumerate(thin))
    ids_d = [f'{sid}-d{i}' for i in range(len(dense))]
    ids_s = [f'{sid}-s{i}' for i in range(len(thin))]
    js = (f'tl.fromTo("#{sid}-z",{{"--d":{d0:.4f}}},{{"--d":{d1:.4f},duration:{zoom:.3f},ease:function(t){{return (1-Math.pow({R:.5f},t))/(1-{R:.5f})}}}},0);'
          + _cycle(ids_d, 0, zoom, 2, seed=seed, hold_last=False)
          + _show(f'{sid}-t', zoom)
          + f'tl.fromTo("#{sid}-t",{{"--d":.30}},{{"--d":.26,duration:{tail:.3f},ease:"none"}},{zoom:.4f});'
          + _cycle(ids_s, zoom, dur - 2 * F, 2, seed=seed + 1, hold_last=False)
          + _hide(f'{sid}-t', dur - 2 * F) + _show(ids_d[0], dur - 2 * F)
          + f'tl.set("#{sid}-z",{{"--d":{d1 * 1.6:.4f}}},{dur - 2 * F:.4f});')
    css = f"""
#{sid}-z,#{sid}-t{{position:absolute;inset:0;--d:{d0:.4f}}}
.{sid} .wt{{position:absolute;inset:0;background-repeat:repeat;background-position:50% 50%;
  background-size:calc({tw}px * var(--d)) calc({th}px * var(--d))}}
#{sid}-t{{background-image:url({band_rel});background-repeat:repeat;background-position:50% 50%;background-size:calc(960px * var(--d)) calc(960px * var(--d))}}
"""
    body = f'<div id="{sid}-z">{dl}</div><div id="{sid}-t">{tl_}</div>'
    return _scene(sid, start, dur, css, body, js, ids_d + ids_s + [f'{sid}-t'])


# ================================================================ A5 BOARD
def BOARD(sid, start, dur, faces, title='SHOWREEL@2026', label='', seed=20, n=None, chips=()):
    """papan pelacak putih; faces = crop wajah persegi. chips = kata sisa dinding yang larut di 0..0,4 s."""
    W, H = B.W, B.H
    r = random.Random(seed)
    mas = mascot()
    n = n or (28 if H > W else 20)
    slots, tries = [], 0
    while len(slots) < n and tries < 4000:
        tries += 1
        s = W * r.choice([.09, .11, .13, .16, .19])
        x, y = r.uniform(W * .02, W * .98 - s), r.uniform(H * .08, H * .97 - s)
        if all(abs(x - a) > (s + b) * .55 or abs(y - c) > (s + b) * .55 for a, c, b in slots):
            slots.append((x, y, s))
    srcs = list(faces) + [mas]
    html, hidden, js = '', [], ''
    for i, (x, y, s) in enumerate(slots):
        src = srcs[i % len(srcs)]
        box = '' if src == mas else f'<i class="fb" style="left:24%;top:16%;width:52%;height:56%"></i>'
        html += (f'<div class="ph" id="{sid}-f{i}" style="left:{x:.0f}px;top:{y:.0f}px;width:{s:.0f}px;height:{s:.0f}px">'
                 f'<img id="{sid}-i{i}" src="{src}" alt="">{box}</div>')
    svg = '<svg class="lk" viewBox="0 0 %d %d">' % (W, H) + ''.join(
        f'<line x1="{slots[a][0] + slots[a][2] / 2:.0f}" y1="{slots[a][1] + slots[a][2] / 2:.0f}" x2="{slots[b][0] + slots[b][2] / 2:.0f}" y2="{slots[b][1] + slots[b][2] / 2:.0f}"/>'
        for a, b in [(r.randrange(len(slots)), r.randrange(len(slots))) for _ in range(len(slots))] if a != b) + '</svg>'
    # lompat/ganti tiap 2-3 frame
    f = 2
    while f * F < dur:
        t = f * F
        for i in r.sample(range(len(slots)), max(1, len(slots) * 2 // 5)):
            js += f'tl.set("#{sid}-f{i}",{{x:{r.uniform(-1, 1) * W * .012:.0f},y:{r.uniform(-1, 1) * W * .012:.0f}}},{t:.4f});'
            if r.random() < .45:
                js += f'tl.set("#{sid}-i{i}",{{attr:{{src:"{r.choice(srcs)}"}}}},{t:.4f});'
        f += r.choice([2, 3])
    ch = ''
    cols = _wall_cols()
    for i in range(46 if chips else 0):
        c = r.choice(cols)
        ch += (f'<b class="ch" id="{sid}-c{i}" style="left:{r.uniform(0, W * .9):.0f}px;top:{r.uniform(0, H * .95):.0f}px;background:{c};color:{_fg(c)};'
               f'font-size:{W * r.choice([.018, .024, .03]):.0f}px">{r.choice(chips)}</b>')
        js += _hide(f'{sid}-c{i}', r.randint(1, 10) * F)
    css = f"""
.{sid}{{background:#F6F6F4!important}}
.{sid} .paper{{position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.025) 0 1px,transparent 1px 7px)}}
.{sid} .lk{{position:absolute;inset:0;width:100%;height:100%}} .{sid} .lk line{{stroke:#9AA09A;stroke-width:1.2;opacity:.55}}
.{sid} .ph{{position:absolute;border:2px solid #BFE8C8;background:#ddd}}
.{sid} .ph img{{width:100%;height:100%;object-fit:cover;filter:grayscale(1) contrast(1.1)}}
.{sid} .fb{{position:absolute;border:2px solid #39D353;box-shadow:0 0 0 1px rgba(57,211,83,.35)}}
.{sid} .ttl{{position:absolute;left:{W * .05:.0f}px;top:{H * .035:.0f}px;font:500 {W * .05:.0f}px Caveat;color:#5d5d5d;letter-spacing:.04em}}
.{sid} .lbl{{position:absolute;left:0;right:0;bottom:{H * .02:.0f}px;text-align:center;font:600 {W * .014:.0f}px Inter;color:#777}}
.{sid} .ch{{position:absolute;font-family:"Inter Display";font-weight:900;padding:.05em .25em;letter-spacing:-.02em}}
"""
    body = (f'<div class="paper"></div>{svg}{html}<div class="ttl">{title}</div><div class="lbl">{label}</div>{ch}')
    return _scene(sid, start, dur, css, body, js, hidden)


# ================================================================ A6 REPEAT
def REPEAT(sid, start, photos, full=.8, steps=(3, 5, 6, 10, 14, 20), step=.25, seed=21):
    """photos = [(src, cx, cy)] potret (cx, cy = pusat wajah 0..1). Potret penuh ganti tiap 2 frame, lalu step-repeat."""
    W, H = B.W, B.H
    r = random.Random(seed)
    mas = mascot()
    tiles = [tile_portrait(s, cx, cy, seed=i) for i, (s, cx, cy) in enumerate(photos)]
    fulls = ''
    for i, (s, cx, cy) in enumerate(photos):
        n2, nx, ny = photos[(i + 1) % len(photos)]
        gl = ''
        for _ in range(3):
            a = r.uniform(25, 60)
            gl += (f'<img class="gl" src="{n2}" style="object-position:{nx * 100:.0f}% {ny * 100:.0f}%;clip-path:inset({a:.0f}% 0 {100 - a - r.uniform(2, 6):.0f}% 0);'
                   f'transform:translateX({r.uniform(-.06, .06) * W:.0f}px)" alt="">')
        fulls += (f'<div class="fu" id="{sid}-u{i}"><img src="{s}" style="object-position:{cx * 100:.0f}% {cy * 100:.0f}%" alt="">{gl}'
                  f'<img class="ms" src="{mas}" alt=""></div>')
    ids_u = [f'{sid}-u{i}' for i in range(len(photos))]
    js = _cycle(ids_u, 0, full, 2, hold_last=False)
    reps = ''
    for k, c in enumerate(steps):
        tw = W / c
        reps += f'<div class="rp" id="{sid}-r{k}" style="background-image:url({tiles[(k + 1) % len(tiles)]});background-size:{tw:.1f}px {tw * 1.25:.1f}px"></div>'
        js += _show(f'{sid}-r{k}', full + k * step) + (_hide(f'{sid}-r{k - 1}', full + k * step) if k else '')
    dur = round(full + len(steps) * step, 3)
    css = f"""
.{sid} .fu,.{sid} .rp{{position:absolute;inset:0}}
.{sid} .fu>img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:grayscale(1) contrast(.95) brightness(.82)}}
.{sid} .fu .ms{{position:absolute;inset:auto;left:{W * .03:.0f}px;top:{H * .42:.0f}px;width:{min(W, H * .5625) * .28:.0f}px;height:{min(W, H * .5625) * .28:.0f}px;filter:grayscale(.4)}}
.{sid} .fu>img.gl{{filter:grayscale(1) contrast(1.35)}}
.{sid} .rp{{background-repeat:repeat;background-position:50% 50%}}
"""
    return _scene(sid, start, dur, css, fulls + reps, js, ids_u + [f'{sid}-r{k}' for k in range(len(steps))], bg='#777')


# ================================================================ A7 WORLD
def WORLD(sid, start, dur, l1, l2, cap='', world='sky', img=None, seed=22, n_fly=64):
    """dunia lirik serif. world='sky' (langit + awan + daun, dibangun CSS) atau 'photo' (img + tint gelap/merah)."""
    W, H = B.W, B.H
    r = random.Random(seed)
    u = min(W, H * 1.33)
    if world == 'sky':
        bg = ('<div class="sky"></div>'
              + ''.join(f'<i class="cl" style="left:{r.uniform(-.2, .9) * W:.0f}px;top:{r.uniform(.1, .95) * H:.0f}px;width:{r.uniform(.4, .8) * u:.0f}px;'
                        f'height:{r.uniform(.2, .35) * u:.0f}px"></i>' for _ in range(9))
              + ''.join(f'<i class="lf" style="left:{x:.0f}px;top:{y:.0f}px;width:{s:.0f}px;height:{s:.0f}px"></i>'
                        for x, y, s in [(-u * .25, -u * .2, u * .7), (W - u * .4, -u * .25, u * .75), (-u * .35, H - u * .45, u * .8),
                                        (W - u * .45, H - u * .4, u * .8), (-u * .4, H * .45, u * .55), (W - u * .2, H * .5, u * .5)]
                        + [(r.choice([-.15, .8]) * W + r.uniform(-.1, .1) * W, r.uniform(-.1, 1) * H, u * r.uniform(.15, .35)) for _ in range(18)])
              + f'<i class="sun" style="left:{W * .62:.0f}px;top:{H * .14:.0f}px"></i>')
        fly_c = ['#FF8A3D', '#2EC4B6', '#E4572E', '#9BE564', '#F2C14E', '#47B5FF']
        tc = '#FFFFFF'
    else:
        bg = (f'<img class="wp" src="{img}" alt=""><div class="wtint"></div>')
        fly_c = ['#E8141B', '#FF6B6B', '#7A0A0A']
        tc = '#FFFFFF'
    fly = ''
    js = f'tl.fromTo("#{sid}-cam",{{scale:1}},{{scale:1.12,duration:{dur},ease:"none"}},0);'
    for i in range(n_fly):
        s = u * r.uniform(.05, .2)
        near = s > u * .15
        x0, y0 = r.uniform(-.1, 1.0) * W, r.uniform(0, 1) * H
        fly += (f'<i class="bf" id="{sid}-b{i}" style="width:{s:.0f}px;height:{s * .8:.0f}px;{"filter:blur(5px);" if near else ""}">'
                f'{_svg("butterfly", r.choice(fly_c), "#2a1a10")}</i>')
        js += (f'tl.fromTo("#{sid}-b{i}",{{x:{x0:.0f},y:{y0:.0f},rotation:{r.uniform(-40, 40):.0f}}},'
               f'{{x:{x0 + r.uniform(-.5, .5) * W:.0f},y:{y0 - r.uniform(.1, .5) * H:.0f},rotation:{r.uniform(-60, 60):.0f},duration:{dur},ease:"none"}},0);'
               f'tl.fromTo("#{sid}-b{i} svg",{{scaleX:1}},{{scaleX:.25,duration:{F * 2:.4f},repeat:{int(dur * FPS / 2)},yoyo:true,ease:"none"}},{r.uniform(0, .08):.3f});')
    w1, w2 = l1.split(), l2.split()
    fs = B.fit(max(l1, l2, key=len), 'Gloock.ttf', W * .84, int(min(u * .24, H * .19)))
    ly = (f'<div class="ly" style="font-size:{fs:.0f}px;color:{tc}"><div class="a">'
          + ''.join(f'<span id="{sid}-x{i}">{w}</span>' for i, w in enumerate(w1)) + '</div><div class="b">'
          + ''.join(f'<span id="{sid}-y{i}">{w}</span>' for i, w in enumerate(w2)) + f'</div><div class="cap">{cap}</div></div>')
    hid = [f'{sid}-x{i}' for i in range(len(w1))] + [f'{sid}-y{i}' for i in range(len(w2))]
    for k, i in enumerate(hid):
        js += (f'tl.fromTo("#{i}",{{autoAlpha:0,y:{fs * .3:.0f},filter:"blur(16px)"}},{{autoAlpha:1,y:0,filter:"blur(0px)",duration:.3,ease:"power3.out",immediateRender:false}},'
               f'{.06 + k * .09:.3f});')
    js += f'tl.to("#{sid}-all",{{scale:1.3,filter:"blur(10px)",duration:{3 * F:.4f},ease:"power2.in"}},{dur - 3 * F:.4f});'
    css = f"""
#{sid}-all,#{sid}-cam{{position:absolute;inset:0}}
.{sid} .sky{{position:absolute;inset:-10%;background:linear-gradient(180deg,#1F6FE0 0%,#4C9BF0 45%,#A9D3F7 100%)}}
.{sid} .cl{{position:absolute;border-radius:50%;background:radial-gradient(closest-side,#fff,rgba(255,255,255,.85) 55%,rgba(255,255,255,0));filter:blur(8px)}}
.{sid} .lf{{position:absolute;border-radius:45% 55% 40% 60%;background:radial-gradient(closest-side,#24501A,#3F7F25 45%,#6FA83A 62%,rgba(63,127,37,.0));filter:blur(2px)}}
.{sid} .sun{{position:absolute;width:{u * .16:.0f}px;height:{u * .16:.0f}px;border-radius:50%;background:radial-gradient(closest-side,#fff,rgba(230,230,255,.6) 50%,rgba(255,255,255,0))}}
.{sid} .wp{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:grayscale(1) contrast(1.15)}}
.{sid} .wtint{{position:absolute;inset:0;background:radial-gradient(60% 50% at 50% 40%,rgba(200,20,20,.45),rgba(40,0,0,.92));mix-blend-mode:multiply}}
.{sid} .bf{{position:absolute;left:0;top:0;z-index:30}} .{sid} .bf svg{{width:100%;height:100%;display:block}}
.{sid} .ly{{position:absolute;left:{W * .07:.0f}px;right:{W * .05:.0f}px;top:{H * .36:.0f}px;font-family:Gloock;line-height:.86;letter-spacing:-.05em;z-index:20;
  text-shadow:0 0 30px rgba(0,0,0,.25)}}
.{sid} .ly span{{display:inline-block;margin-right:.18em}}
.{sid} .ly .b{{margin:-.2em 0 0 .45em}}
.{sid} .ly .cap{{font:600 {u * .022:.0f}px Inter;letter-spacing:0;margin:.9em 0 0 .3em;opacity:.85;max-width:{W * .5:.0f}px;line-height:1.3}}
"""
    body = f'<div id="{sid}-all"><div id="{sid}-cam">{bg}</div>{ly}{fly}</div>'
    return _scene(sid, start, dur, css, body, js, hid, bg='#000')


# ================================================================ A9 ORBIT
def ORBIT(sid, start, dur, faces, tiles=12, seed=23):
    W, H = B.W, B.H
    r = random.Random(seed)
    u = min(W, H)
    duo = [(PAL['HOT'], '#FFD0D0'), (PAL['C3'], '#CFE0FF'), (PAL['C7'], '#E0FFFF'), ('#1E7A2E', PAL['C2']),
           ('#7A5A00', PAL['C6']), (PAL['C5'], '#E8D8FF')]
    ring = ''
    R = u * .4
    ts = u * .2
    for i in range(tiles):
        a = i * 2 * math.pi / tiles
        d1, d2 = duo[i % len(duo)]
        src = B.duotone(faces[i % len(faces)], d1, d2)
        ring += (f'<div class="rt" style="left:{W / 2 + R * math.cos(a) - ts / 2:.0f}px;top:{H / 2 + R * math.sin(a) - ts / 2:.0f}px;'
                 f'width:{ts:.0f}px;height:{ts:.0f}px;transform:rotate({math.degrees(a) + 90:.0f}deg)"><img src="{src}" alt=""></div>')
    cs = u * .44
    ctr = ''.join(f'<img class="cf" id="{sid}-c{i}" src="{f}" alt="">' for i, f in enumerate(faces))
    lines = '<svg class="dl" viewBox="0 0 %d %d">' % (W, H) + ''.join(
        f'<line x1="{W / 2:.0f}" y1="{H / 2 - cs * .05:.0f}" x2="{W / 2 + u * .9 * math.cos(a):.0f}" y2="{H / 2 + u * .9 * math.sin(a):.0f}"/>'
        for a in [r.uniform(0, 6.28) for _ in range(7)]) + '</svg>'
    ids = [f'{sid}-c{i}' for i in range(len(faces))]
    js = (f'tl.fromTo("#{sid}-ring",{{rotation:0,scale:.92}},{{rotation:24,scale:1.04,duration:{dur},ease:"none"}},0);'
          + _cycle(ids, 0, dur, 2))
    mas = mascot()
    css = f"""
.{sid}{{background:radial-gradient(60% 50% at 50% 50%,#2a2a2e,#0b0b0d)!important}}
#{sid}-ring{{position:absolute;inset:0;transform-origin:50% 50%}}
.{sid} .rt{{position:absolute;border-radius:{ts * .18:.0f}px;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.5)}}
.{sid} .rt img{{width:100%;height:100%;object-fit:cover}}
.{sid} .dl{{position:absolute;inset:0;width:100%;height:100%}} .{sid} .dl line{{stroke:rgba(255,255,255,.5);stroke-width:1.5;stroke-dasharray:6 8}}
.{sid} .ctr{{position:absolute;left:{W / 2 - cs / 2:.0f}px;top:{H / 2 - cs / 2:.0f}px;width:{cs:.0f}px;height:{cs:.0f}px;border:2px solid #ddd;background:#888}}
.{sid} .cf{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:grayscale(1) contrast(1.12)}}
.{sid} .ctr .fb{{position:absolute;left:24%;top:14%;width:52%;height:58%;border:2px solid #39D353}}
.{sid} .ctr .ms{{position:absolute;left:-30%;top:46%;width:46%;height:46%}}
"""
    body = (f'<div id="{sid}-ring">{ring}</div>{lines}<div class="ctr">{ctr}<i class="fb"></i><img class="ms" src="{mas}" alt=""></div>')
    return _scene(sid, start, dur, css, body, js, ids)


# ================================================================ B1-2 POLAROID
def POLAROID(sid, start, dur, photos, faces, title, chat, clock='12.21', beat=.5, burst=.9, seed=24):
    """polaroid di latar ACC (0..dur-burst), foto ganti tiap beat lewat 1 frame putih; lalu ledakan kolase + spin blur."""
    W, H = B.W, B.H
    r = random.Random(seed)
    u = W / 390
    pw = W * .62
    pol_t = dur - burst
    nb = max(1, int(pol_t / beat + .999))
    ph = ''.join(f'<img class="pp" id="{sid}-p{i}" src="{photos[i % len(photos)]}" alt="">' for i in range(nb))
    stk_sets = [
        [('rays', '#FFE14D', -pw * .1, pw * .35, pw * .22), ('note', '#2E9E6B', pw * .8, pw * .2, pw * .16), ('star', '#FF3EA5', pw * .82, pw * 1.0, pw * .14),
         ('wave', '#2F6FD0', -pw * .08, pw * .62, pw * .24)],
        [('burst', '#FFE14D', pw * .05, pw * 1.0, pw * .2), ('burst', '#FF3EA5', -pw * .12, pw * 1.02, pw * .12), ('burst', '#22D3EE', pw * .0, pw * 1.17, pw * .14),
         ('duck', '', pw * .72, pw * .9, pw * .2), ('flower', '#C04BFF', pw * .78, pw * .12, pw * .15)],
    ]
    stk, ids_k = '', []
    for si, st in enumerate(stk_sets):
        stk += f'<div class="ks" id="{sid}-k{si}">' + ''.join(
            f'<i style="left:{x:.0f}px;top:{y:.0f}px;width:{s:.0f}px;height:{s:.0f}px">{_svg(k, c, "#FFE14D")}</i>' for k, c, x, y, s in st) + '</div>'
        ids_k.append(f'{sid}-k{si}')
    js = ''
    for i in range(nb):
        t = i * beat
        if i:
            js += _hide(f'{sid}-p{i - 1}', t) + _show(f'{sid}-wf', t) + _hide(f'{sid}-wf', t + F)
            js += _hide(ids_k[(i - 1) % 2], t) + _show(ids_k[i % 2], t + F)
        js += _show(f'{sid}-p{i}', t + (F if i else 0))
    js += _show(ids_k[0], 0)
    js += f'tl.fromTo("#{sid}-pol",{{rotation:-9,y:{-W * .02:.0f}}},{{rotation:-7,y:{W * .01:.0f},duration:{pol_t:.3f},ease:"sine.inOut"}},0);'
    cw = chat.split()
    chat_h, cj, chid = _typed(sid, 'm', cw, .12, max(F * 2, pol_t * .8 / max(1, len(cw))))
    js += cj
    # ledakan kolase: 1-2 foto per frame
    col, cid = '', []
    nf = int((burst - 4 * F) * FPS)
    k = 0
    for f in range(nf):
        for _ in range(r.choice([1, 2])):
            s = W * r.uniform(.3, .5)
            col += (f'<img class="cc" id="{sid}-c{k}" src="{faces[k % len(faces)]}" style="left:{r.uniform(-.1, .85) * W - s / 2:.0f}px;'
                    f'top:{r.uniform(-.05, .95) * H - s / 2:.0f}px;width:{s:.0f}px;height:{s * r.uniform(1, 1.3):.0f}px" alt="">')
            js += (f'tl.fromTo("#{sid}-c{k}",{{autoAlpha:1,x:{r.uniform(-1, 1) * W * .06:.0f},filter:"blur(6px)"}},'
                   f'{{autoAlpha:1,x:0,filter:"blur(0px)",duration:{F * 2:.4f},ease:"none",immediateRender:false}},{pol_t + f * F:.4f});')
            cid.append(f'{sid}-c{k}')
            k += 1
    js += (f'tl.to("#{sid}-all",{{rotation:38,scale:1.35,filter:"blur(14px)",duration:{4 * F:.4f},ease:"power2.in"}},{dur - 4 * F:.4f});')
    css = f"""
.{sid}{{background:{PAL['ACC']}!important}}
#{sid}-all{{position:absolute;inset:0}}
{SB_CSS}
#{sid}-pol{{position:absolute;left:{(W - pw) / 2:.0f}px;top:{H * .5 - pw * .7:.0f}px;width:{pw:.0f}px;height:{pw * 1.22:.0f}px;background:linear-gradient(160deg,#fbfaf5,#e9e6dc);
  padding:{pw * .06:.0f}px {pw * .06:.0f}px {pw * .24:.0f}px;box-shadow:0 {u * 8:.0f}px {u * 20:.0f}px rgba(80,20,0,.35),inset 0 0 0 {u:.0f}px rgba(0,0,0,.06)}}
#{sid}-pol .win{{position:relative;width:100%;height:100%;overflow:hidden;background:#fff}}
.{sid} .pp{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
#{sid}-wf{{position:absolute;inset:0;background:#fff}}
.{sid} .sleeve{{position:absolute;inset:0;background:linear-gradient(115deg,rgba(255,255,255,.35),rgba(255,255,255,0) 30%,rgba(255,255,255,.18) 62%,rgba(255,255,255,0) 80%)}}
.{sid} .ks{{position:absolute;inset:0}} .{sid} .ks i{{position:absolute;display:block}} .{sid} .ks svg{{width:100%;height:100%;display:block}}
.{sid} .clip{{position:absolute;left:{pw * .02:.0f}px;top:{-pw * .16:.0f}px;width:{pw * .14:.0f}px;height:{pw * .28:.0f}px;transform:rotate(38deg)}}
.{sid} .clip svg{{width:100%;height:100%}}
.{sid} .ttl{{position:absolute;left:0;right:0;top:{H * .86:.0f}px;text-align:center;font:600 {12 * u:.0f}px Inter;color:rgba(255,255,255,.9)}}
.{sid} .bub{{position:absolute;left:{W * .14:.0f}px;top:{H * .5 + pw * .3:.0f}px;max-width:{W * .5:.0f}px;background:{PAL['MSG']};color:#fff;
  font:500 {13 * u:.0f}px Inter;padding:{7 * u:.0f}px {12 * u:.0f}px;border-radius:{17 * u:.0f}px;z-index:60;min-width:{60 * u:.0f}px;min-height:{30 * u:.0f}px}}
.{sid} .cc{{position:absolute;object-fit:cover;box-shadow:0 10px 30px rgba(0,0,0,.35)}}
"""
    body = (f'<div id="{sid}-all">{_statusbar(clock, u)}'
            f'<div id="{sid}-pol"><div class="win">{ph}<div id="{sid}-wf"></div><div class="sleeve"></div></div>'
            f'<i class="clip">{_svg("clip", "#FF7EC8")}</i>{stk}</div>'
            f'<div class="ttl">{title}</div>{col}<div class="bub">{chat_h}</div></div>')
    hidden = [f'{sid}-p{i}' for i in range(nb)] + [f'{sid}-wf'] + ids_k + chid + cid
    return _scene(sid, start, dur, css, body, js, hidden)


# ================================================================ B3 CHAT
def CHAT(sid, start, dur, name, left, right, inner, clock='12.21', title=''):
    """layar sebelumnya (ACC + kolase `inner`) mengecil jadi lampiran thread iMessage; left = gelembung abu (lirik)."""
    W, H = B.W, B.H
    u = W / 390
    aw = 132 * u
    ah = aw * H / W
    ax, ay = 375 * u - aw, 112 * u
    s0 = W / aw
    av = (f'<div class="av"><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="50" fill="#F7C8D8"/><circle cx="50" cy="46" r="24" fill="#FFD9B8"/>'
          f'<path d="M24 44q2-26 26-26t26 26q-8-12-26-12T24 44Z" fill="#E86FA0"/><circle cx="41" cy="48" r="3" fill="#333"/>'
          f'<circle cx="59" cy="48" r="3" fill="#333"/><path d="M42 58q8 6 16 0" stroke="#333" stroke-width="3" fill="none"/></svg></div>')
    lb = ''.join(f'<div class="gb" style="top:{(122 + i * 38) * u:.0f}px">{t}</div>' for i, t in enumerate(left))
    inn = ''.join(f'<img class="ii" id="{sid}-n{i}" src="{p}" style="left:{(i % 3) * 33 - 3:.0f}%;top:{(i // 3) * 30 + 6:.0f}%" alt="">' for i, p in enumerate(inner[:-1]))
    inn = f'<img class="ii" src="{inner[-1]}" style="left:28%;top:30%;width:46%;height:36%;transform:rotate(-6deg);border:{3 * u:.0f}px solid #fff" alt="">' + inn
    att = (f'<div id="{sid}-at" class="at" style="left:{ax:.0f}px;top:{ay:.0f}px;width:{aw:.0f}px;height:{ah:.0f}px">'
           f'<div class="sbm">{clock}</div>{inn}<div class="atl">{title}</div></div>')
    keys = ''.join(f'<div class="kr" style="top:{(530 + i * 46) * u:.0f}px;padding:0 {(4 + i * 16) * u:.0f}px">'
                   + ''.join(f'<b>{c}</b>' for c in row) + '</div>' for i, row in enumerate(['QWERTYUIOP', 'ASDFGHJKL', 'ZXCVBNM']))
    apps = ''.join(f'<i style="background:{c}"></i>' for c in ['conic-gradient(#f44,#fd4,#4d4,#4af,#a4f,#f44)', '#1D8BFF', '#FF3B5C', '#111',
                                                               '#8B5A2B', '#C0392B', '#FF2D55'])
    ui = (f'<div class="top">{av}<div class="nm">{name} ›</div><i class="bk">‹</i><i class="vc">'
          f'<svg viewBox="0 0 30 20"><rect x="1" y="2" width="19" height="16" rx="4" fill="none" stroke="{PAL["MSG"]}" stroke-width="2.4"/>'
          f'<path d="M21 8l8-5v14l-8-5Z" fill="none" stroke="{PAL["MSG"]}" stroke-width="2.4"/></svg></i></div>{lb}'
          f'<div class="dl" style="top:{ay + ah + 4 * u:.0f}px">Delivered</div>'
          f'<div class="bb" style="top:{ay + ah + 22 * u:.0f}px">{right}</div>'
          f'<div class="dl" style="top:{ay + ah + 58 * u:.0f}px">Read 12.20</div>'
          f'<div class="inp"><i class="ic">{ICON["cam"]}</i><i class="ic">{ICON["app"]}</i><div class="fld">iMessage<span>|||</span></div></div>'
          f'<div class="apps">{apps}</div><div class="kb"></div>{keys}')
    js = (f'tl.fromTo("#{sid}-at",{{x:{W / 2 - ax - aw / 2:.0f},y:{H / 2 - ay - ah / 2:.0f},scale:{s0:.3f},borderRadius:0}},'
          f'{{x:0,y:0,scale:1,borderRadius:{18 * u:.0f},duration:.34,ease:"power3.inOut"}},0);'
          f'tl.fromTo("#{sid}-cam",{{scale:1}},{{scale:1.1,duration:{dur},ease:"none"}},0);'
          + ''.join(_hide(f'{sid}-n{i}', .45 + k * .1) for k, i in enumerate(reversed(range(len(inner) - 1)))))
    css = f"""
.{sid}{{background:#fff!important;color:#111}}
#{sid}-cam{{position:absolute;inset:0;transform-origin:62% 26%}}
.{sid} .top{{position:absolute;left:0;right:0;top:0;height:{96 * u:.0f}px;background:rgba(246,246,246,.94);border-bottom:1px solid #ddd}}
.{sid} .av{{position:absolute;left:{W / 2 - 27 * u:.0f}px;top:{14 * u:.0f}px;width:{54 * u:.0f}px;height:{54 * u:.0f}px}} .{sid} .av svg{{width:100%;height:100%}}
.{sid} .nm{{position:absolute;left:0;right:0;top:{72 * u:.0f}px;text-align:center;font:500 {11 * u:.0f}px Inter;color:#333}}
.{sid} .bk{{position:absolute;left:{12 * u:.0f}px;top:{30 * u:.0f}px;font:300 {34 * u:.0f}px Inter;color:{PAL['MSG']};font-style:normal}}
.{sid} .vc{{position:absolute;right:{16 * u:.0f}px;top:{38 * u:.0f}px;width:{28 * u:.0f}px;height:{18 * u:.0f}px}} .{sid} .vc svg{{width:100%;height:100%}}
.{sid} .gb{{position:absolute;left:{12 * u:.0f}px;max-width:{180 * u:.0f}px;background:#E9E9EB;color:#111;font:400 {13 * u:.0f}px Inter;padding:{8 * u:.0f}px {12 * u:.0f}px;border-radius:{17 * u:.0f}px}}
.{sid} .at{{position:absolute;overflow:hidden;background:{PAL['ACC']};transform-origin:50% 50%;z-index:20}}
.{sid} .sbm{{position:absolute;left:8%;top:2%;font:600 {9 * u:.0f}px Inter;color:#fff}}
.{sid} .ii{{position:absolute;width:40%;height:34%;object-fit:cover;box-shadow:0 4px 10px rgba(0,0,0,.3)}}
.{sid} .atl{{position:absolute;left:0;right:0;bottom:3%;text-align:center;font:600 {6 * u:.0f}px Inter;color:#fff}}
.{sid} .dl{{position:absolute;right:{16 * u:.0f}px;font:500 {9 * u:.0f}px Inter;color:#8e8e93}}
.{sid} .bb{{position:absolute;right:{12 * u:.0f}px;max-width:{200 * u:.0f}px;background:{PAL['MSG']};color:#fff;font:400 {13 * u:.0f}px Inter;padding:{8 * u:.0f}px {12 * u:.0f}px;border-radius:{17 * u:.0f}px}}
.{sid} .inp{{position:absolute;left:{10 * u:.0f}px;right:{10 * u:.0f}px;top:{432 * u:.0f}px;display:flex;align-items:center;gap:{10 * u:.0f}px}}
.{sid} .ic{{width:{26 * u:.0f}px;height:{22 * u:.0f}px;color:#8e8e93}} .{sid} .ic svg{{width:100%;height:100%;display:block}}
.{sid} .fld{{flex:1;border:1px solid #ccc;border-radius:{18 * u:.0f}px;padding:{7 * u:.0f}px {12 * u:.0f}px;font:400 {14 * u:.0f}px Inter;color:#aaa;display:flex;justify-content:space-between}}
.{sid} .apps{{position:absolute;left:{10 * u:.0f}px;right:{10 * u:.0f}px;top:{476 * u:.0f}px;display:flex;justify-content:space-between}}
.{sid} .apps i{{width:{36 * u:.0f}px;height:{36 * u:.0f}px;border-radius:50%;display:block}}
.{sid} .kb{{position:absolute;left:0;right:0;top:{518 * u:.0f}px;bottom:0;background:#D2D4DA}}
.{sid} .kr{{position:absolute;left:0;right:0;display:flex;gap:{6 * u:.0f}px}}
.{sid} .kr b{{flex:1;height:{40 * u:.0f}px;background:#fff;border-radius:{6 * u:.0f}px;box-shadow:0 1px 0 #888;display:flex;align-items:center;justify-content:center;
  font:400 {20 * u:.0f}px Inter;color:#111}}
"""
    body = f'<div id="{sid}-cam">{ui}{att}</div>'
    return _scene(sid, start, dur, css, body, js, bg='#fff')


# ================================================================ B4 LOCK
def LOCK(sid, start, dur, notes, date='Friday 4 December', clock='12:57', wx=('6:00', '22°', 'Partly Cloudy', 'H:31° L:18°'), step=.1, wstep=.07):
    """lock screen; notes = [(judul app, lirik)]; notifikasi masuk dari bawah tiap `step`, isi diketik per kata."""
    W, H = B.W, B.H
    u = W / 390
    nts, js, hid = '', '', []
    for i, (a, b) in enumerate(notes):
        wh, wj, wid = _typed(sid, f'w{i}_', b.split(), .12 + i * step + .06, wstep)
        nts += (f'<div class="nt" id="{sid}-n{i}" style="top:{(300 + i * 56) * u:.0f}px"><i class="ico"><svg viewBox="0 0 20 30"><rect x="3" y="6" width="14" height="18" rx="5" fill="none" stroke="#fff" stroke-width="2.4"/>'
                f'<rect x="6" y="0" width="8" height="5" rx="1" fill="#fff"/><rect x="6" y="25" width="8" height="5" rx="1" fill="#fff"/></svg></i>'
                f'<div class="tx"><b>{a}</b><p>{wh}</p></div><em>15m ago</em></div>')
        js += (f'tl.fromTo("#{sid}-n{i}",{{autoAlpha:1,y:{H * .45:.0f}}},{{autoAlpha:1,y:0,duration:.16,ease:"power3.out",immediateRender:false}},{.04 + i * step:.3f});' + wj)
        hid += [f'{sid}-n{i}'] + wid
    t_out = dur * .62
    js += (f'tl.to("#{sid}-ph",{{scale:.84,y:{-H * .04:.0f},duration:{dur - t_out - 2 * F:.3f},ease:"power2.in"}},{t_out:.3f});'
           + ''.join(f'tl.to("#{sid}-n{i}",{{x:{(i * 10 - 6) * u:.0f},duration:.2,ease:"power2.out"}},{t_out:.3f});' for i in range(len(notes)))
           + _show(f'{sid}-blk', dur - 2 * F))
    css = f"""
#{sid}-ph{{position:absolute;inset:0;background:linear-gradient(170deg,{B.mix(PAL['HOT'], '#ff5050', .2)} 0%,{PAL['HOT']} 30%,{B.mix(PAL['HOT'], PAL['C4'], .7)} 75%,{B.mix(PAL['C4'], PAL['C5'], .4)} 100%);transform-origin:50% 40%}}
{SB_CSS}
.{sid} .dt{{position:absolute;left:0;right:0;top:{74 * u:.0f}px;text-align:center;font:600 {19 * u:.0f}px Inter;color:#F7EFD8}}
.{sid} .ck{{position:absolute;left:0;right:0;top:{96 * u:.0f}px;text-align:center;font:900 {96 * u:.0f}px/1 "Inter Display";color:#F7EFD8;letter-spacing:-.02em}}
.{sid} .wx{{position:absolute;left:0;right:0;top:{208 * u:.0f}px;display:flex;justify-content:center;gap:{18 * u:.0f}px;color:#F7EFD8;font:600 {12 * u:.0f}px/1.2 Inter}}
.{sid} .al{{width:{42 * u:.0f}px;height:{42 * u:.0f}px;border-radius:50%;background:rgba(0,0,0,.18);display:flex;align-items:center;justify-content:center}}
.{sid} .wx .cl{{display:inline-block;width:{16 * u:.0f}px;height:{11 * u:.0f}px;vertical-align:middle}} .{sid} .wx svg{{width:100%;height:100%;display:block}}
.{sid} .nl{{position:absolute;left:{22 * u:.0f}px;top:{272 * u:.0f}px;font:600 {14 * u:.0f}px Inter;color:rgba(255,255,255,.7)}}
.{sid} .nt{{position:absolute;left:{12 * u:.0f}px;right:{12 * u:.0f}px;height:{50 * u:.0f}px;border-radius:{18 * u:.0f}px;background:rgba(40,14,30,.62);
  display:flex;align-items:center;gap:{11 * u:.0f}px;padding:0 {14 * u:.0f}px;color:#fff}}
.{sid} .ico{{width:{14 * u:.0f}px;height:{22 * u:.0f}px;flex:none}} .{sid} .ico svg{{width:100%;height:100%}}
.{sid} .nt .tx{{flex:1;min-width:0}} .{sid} .nt b{{display:block;font:800 {13 * u:.0f}px Inter}}
.{sid} .nt p{{font:500 {13 * u:.0f}px Inter;white-space:nowrap;overflow:hidden;margin:0}}
.{sid} .nt em{{align-self:flex-start;margin-top:{9 * u:.0f}px;font:500 {10 * u:.0f}px Inter;opacity:.6;font-style:normal}}
.{sid} .bt{{position:absolute;bottom:{34 * u:.0f}px;width:{46 * u:.0f}px;height:{46 * u:.0f}px;border-radius:50%;background:rgba(0,0,0,.28)}}
.{sid} .hb{{position:absolute;bottom:{10 * u:.0f}px;left:{W / 2 - 68 * u:.0f}px;width:{136 * u:.0f}px;height:{5 * u:.0f}px;border-radius:9px;background:#fff}}
#{sid}-blk{{position:absolute;inset:0;background:#000}}
"""
    body = (f'<div id="{sid}-ph">{_statusbar("", u)}<div class="dt">{date}</div><div class="ck">{clock}</div>'
            f'<div class="wx"><div class="al">{wx[0]}</div><div><i class="cl">{ICON["cloud"]}</i> {wx[1]}<br>{wx[2]}<br>{wx[3]}</div></div>'
            f'<div class="nl">Notification</div>{nts}<i class="bt" style="left:{46 * u:.0f}px"></i><i class="bt" style="right:{46 * u:.0f}px"></i><i class="hb"></i></div>'
            f'<div id="{sid}-blk"></div>')
    return _scene(sid, start, dur, css, body, js, hid + [f'{sid}-blk'], bg=PAL['HOT'])


# ================================================================ B5 CARDS
def CARDS(sid, start, dur, photos, every=.7, seed=25):
    """kartu viewer foto: buka dari kapsul (frame 2->6), menyusut ke kiri, kartu baru tiap `every` dari kanan."""
    W, H = B.W, B.H
    r = random.Random(seed)
    u = W / 390
    cw = W * .66
    ch = cw * 1.25
    n = max(1, int((dur - .1) / every) + 1)
    cards, js, hid = '', '', []
    stickers = [('flower', '#FF3EA5', '#FFE14D'), ('smile', '#FFE14D', ''), ('spiral', '#2F8BD0', ''), ('star', '#FFE14D', ''),
                ('burst', '#22D3EE', ''), ('flower', '#C04BFF', '#FF3EA5')]
    for i in range(n):
        t0 = .08 + i * every
        st = ''.join(f'<i class="sk" id="{sid}-s{i}_{j}" style="left:{x:.0f}%;top:{y:.0f}%;width:{s:.0f}px;height:{s:.0f}px">{_svg(*stickers[(i * 2 + j) % len(stickers)])}</i>'
                     for j, (x, y, s) in enumerate([(-12, 12, cw * .2), (82, 22, cw * .14), (84, 72, cw * .12)]))
        cards += (f'<div class="cd" id="{sid}-c{i}" style="left:{W / 2 - cw / 2 + i * W * .52:.0f}px;top:{H / 2 - ch / 2:.0f}px">'
                  f'<div class="cv"><div class="hd"><i>‹</i><span>Today</span><i>×</i></div>'
                  f'<div class="im"><img src="{photos[i % len(photos)]}" alt=""><i class="pl">▶</i></div>'
                  f'<div class="ft">' + ''.join(f'<i>{ICON[k]}</i>' for k in ('share', 'heart', 'info', 'adj', 'trash')) + f'</div></div>{st}</div>')
        hid.append(f'{sid}-c{i}')
        js += (f'tl.fromTo("#{sid}-c{i} .cv",{{width:{cw * .62:.0f},height:{cw * .2:.0f},x:{cw * .19:.0f},y:{ch / 2 - cw * .1:.0f},borderRadius:{cw * .1:.0f}}},'
               f'{{width:{cw:.0f},height:{ch:.0f},x:0,y:0,borderRadius:{cw * .07:.0f},duration:{4 * F:.4f},ease:"power2.out",immediateRender:false}},{t0:.4f});'
               + _show(f'{sid}-c{i}', t0))
        for j in range(3):
            js += (f'tl.fromTo("#{sid}-s{i}_{j}",{{autoAlpha:0,scale:0,rotation:-40}},{{autoAlpha:1,scale:1,rotation:0,duration:.2,ease:"back.out(3)",immediateRender:false}},'
                   f'{t0 + .2 + j * .07:.3f});')
            hid.append(f'{sid}-s{i}_{j}')
        if i:
            js += (f'tl.to("#{sid}-cam",{{x:{-i * W * .52:.0f},duration:{every * .55:.3f},ease:"power2.inOut"}},{t0 - .05:.3f});')
            for k in range(i):
                js += f'tl.to("#{sid}-c{k}",{{scale:{.8 - (i - k - 1) * .08:.2f},x:{W * .2 * (i - k):.0f},filter:"blur({(i - k) * .8:.1f}px)",duration:{every * .55:.3f},ease:"power2.inOut"}},{t0 - .05:.3f});'
    js += f'tl.fromTo("#{sid}-wv",{{backgroundPosition:"0px 0px"}},{{backgroundPosition:"{W * .3:.0f}px {H * .1:.0f}px",duration:{dur},ease:"none"}},0);'
    css = f"""
.{sid}{{background:#101010!important}}
#{sid}-wv{{position:absolute;inset:0;background:repeating-linear-gradient(115deg,#121212 0 {W * .12:.0f}px,#1d1d1d {W * .2:.0f}px,#121212 {W * .3:.0f}px)}}
#{sid}-cam{{position:absolute;inset:0}}
.{sid} .cd{{position:absolute;width:{cw:.0f}px;height:{ch:.0f}px;transform-origin:50% 50%}}
.{sid} .cv{{position:absolute;left:0;top:0;width:{cw:.0f}px;height:{ch:.0f}px;background:#fff;overflow:hidden;box-shadow:0 {12 * u:.0f}px {30 * u:.0f}px rgba(0,0,0,.6);border-radius:{cw * .07:.0f}px}}
.{sid} .hd{{position:absolute;left:5%;right:5%;top:2.5%;height:7%;display:flex;justify-content:space-between;align-items:center;font:600 {11 * u:.0f}px Inter;color:#fff;z-index:3}}
.{sid} .hd i{{width:{20 * u:.0f}px;height:{20 * u:.0f}px;border-radius:50%;background:rgba(255,255,255,.55);color:#333;display:flex;align-items:center;justify-content:center;font-style:normal}}
.{sid} .im{{position:absolute;left:4%;right:4%;top:2%;bottom:13%;border-radius:{cw * .05:.0f}px;overflow:hidden}}
.{sid} .im img{{width:100%;height:100%;object-fit:cover}}
.{sid} .pl{{position:absolute;left:6%;bottom:5%;color:#fff;font-style:normal;font-size:{12 * u:.0f}px}}
.{sid} .ft{{position:absolute;left:7%;right:7%;bottom:3%;height:8%;display:flex;justify-content:space-between;align-items:center;color:{PAL['MSG']};font:400 {13 * u:.0f}px Inter}}
.{sid} .ft i{{width:{15 * u:.0f}px;height:{15 * u:.0f}px;display:block}} .{sid} .ft svg{{width:100%;height:100%;display:block}}
.{sid} .sk{{position:absolute;display:block;z-index:5}} .{sid} .sk svg{{width:100%;height:100%;display:block}}
"""
    body = f'<div id="{sid}-wv"></div><div id="{sid}-cam">{cards}</div>'
    return _scene(sid, start, dur, css, body, js, hid)


# ================================================================ B6 SCRAP
def SCRAP(sid, start, dur, photos, l1, l2, bg='assets/demo/s18/marble.jpg', beat=.5, seed=26):
    """scrapbook: lirik serif putih tetap di kiri bawah (l1 kecil berjarak lebar, l2 besar rapat), foto per beat, light leak."""
    W, H = B.W, B.H
    r = random.Random(seed)
    u = min(W, H * 1.33)
    ms = W * 1.0
    mat = (f'<div class="mat" style="left:{W * .5 - ms / 2:.0f}px;top:{H * .42 - ms * .62:.0f}px;width:{ms:.0f}px;height:{ms * 1.24:.0f}px"></div>')
    n = len(photos)
    ph, js, hid = '', '', []
    for i, p in enumerate(photos):
        s = W * r.uniform(.26, .36)
        gx, gy = i % 3, i // 3
        x = W * .12 + gx * W * .26 + r.uniform(-.04, .04) * W
        y = min(H * .14 + gy * s * 1.02 + r.uniform(-.03, .03) * H, H * .64 - s * 1.15)
        ph += (f'<img class="ph" id="{sid}-p{i}" src="{p}" style="left:{x:.0f}px;top:{y:.0f}px;width:{s:.0f}px;height:{s * 1.15:.0f}px;'
               f'transform:rotate({r.uniform(-7, 7):.1f}deg)" alt="">')
        t = min(dur - .3, i * beat / 2) if i >= 4 else 0
        if t > 0:
            js += f'tl.fromTo("#{sid}-p{i}",{{autoAlpha:1,scale:1.25}},{{autoAlpha:1,scale:1,duration:{2 * F:.4f},ease:"power2.out",immediateRender:false}},{t:.4f});'
            hid.append(f'{sid}-p{i}')
    # tali manik
    beads = ''
    bc = ['#E8141B', '#FFE14D', '#1D8BFF', '#3BC452', '#FF3EA5', '#FFFFFF', '#8A3CFF', '#FF9A1F']
    for i in range(22):
        t = i / 21
        x = W * (.44 - .18 * t + .05 * math.sin(t * 5))
        y = -H * .02 + t * H * .5
        s = u * r.uniform(.03, .042)
        c = r.choice(bc)
        beads += f'<i class="bd" style="left:{x:.0f}px;top:{y:.0f}px;width:{s:.0f}px;height:{s:.0f}px;background:radial-gradient(circle at 35% 30%,#fff8,{c} 45%,{B.mix(c, "#000000", .35)})"></i>'
    bfs = ''.join(f'<i class="rb" style="left:{x * W:.0f}px;top:{y * H:.0f}px;width:{u * .16:.0f}px;height:{u * .13:.0f}px;transform:rotate({a}deg)">{_svg("butterfly", "#B0121B", "#2a0505")}</i>'
                  for x, y, a in [(.72, .1, 20), (.08, .5, -25)])
    # lirik kiri bawah
    w1, w2 = l1.split(), l2.split()
    f1, f2 = u * .045, min(u * .1, B.fit(l2, 'Gloock.ttf', W * .66, int(u * .1)))
    ly = (f'<div class="ly" style="left:{W * .06:.0f}px;top:{H * .7:.0f}px"><div class="l1" style="font-size:{f1:.0f}px">'
          + ''.join(f'<span id="{sid}-a{i}">{w}</span>' for i, w in enumerate(w1))
          + f'</div><div class="l2" style="font-size:{f2:.0f}px">' + ''.join(f'<span id="{sid}-b{i}">{w}</span>' for i, w in enumerate(w2))
          + f'<i class="st" style="width:{f2 * 1.1:.0f}px;height:{f2 * .66:.0f}px">{_svg("rainbow")}</i>'
            f'<i class="st" style="width:{f2:.0f}px;height:{f2 * .66:.0f}px">{_svg("cassette", "#E58BD8")}</i></div></div>')
    for k in range(int(dur / beat) + 1):
        t = k * beat
        js += ''.join(f'tl.set("#{sid}-{a}{i}",{{x:{r.uniform(-1, 1) * fs * .06:.1f},y:{r.uniform(-1, 1) * fs * .08:.1f}}},{t:.3f});'
                      for a, ws, fs in (('a', w1, f1), ('b', w2, f2)) for i in range(len(ws)))
    # light leak tiap ±0,5 s + kilat prisma
    lk = ''
    for k in range(int(dur / .5) + 1):
        lk += f'<i class="lk" id="{sid}-l{k}"></i>'
        js += (f'tl.fromTo("#{sid}-l{k}",{{autoAlpha:.95,x:{-W * .6:.0f},y:{H * .55:.0f},rotation:-35}},{{autoAlpha:.95,x:{W * 1.0:.0f},y:{-H * .3:.0f},rotation:-35,duration:.36,ease:"none",immediateRender:false}},{k * .5 + .05:.3f});'
               + _hide(f'{sid}-l{k}', k * .5 + .42))
        hid.append(f'{sid}-l{k}')
    pr = ''.join(f'<i class="pr" id="{sid}-r{k}" style="left:{r.uniform(.4, .9) * W:.0f}px;top:{r.uniform(.6, .9) * H:.0f}px"></i>' for k in range(3))
    for k in range(3):
        t = r.uniform(.1, dur - .3)
        js += _show(f'{sid}-r{k}', t) + _hide(f'{sid}-r{k}', t + 3 * F)
        hid.append(f'{sid}-r{k}')
    js += (f'tl.fromTo("#{sid}-cam",{{rotation:-2.5,scale:1.06}},{{rotation:1.5,scale:1.12,duration:{dur},ease:"none"}},0);'
           f'tl.fromTo("#{sid}-ox",{{opacity:0}},{{opacity:.75,duration:{2 * F:.4f},yoyo:true,repeat:1,immediateRender:false}},{dur - .6:.3f});'
           f'tl.fromTo("#{sid}-ox",{{opacity:0}},{{opacity:.8,duration:{2 * F:.4f},immediateRender:false}},{dur - .14:.3f});'
           + _show(f'{sid}-ye', dur - 2 * F))
    css = f"""
#{sid}-cam{{position:absolute;inset:-6%}}
.{sid} .wd{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:saturate(1.1) brightness(.8)}}
.{sid} .mat{{position:absolute;background:#1F5E46;transform:rotate(-12deg);border-radius:{u * .02:.0f}px;box-shadow:0 20px 50px rgba(0,0,0,.5);
  background-image:linear-gradient(rgba(255,255,255,.22) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.22) 2px,transparent 2px),
  linear-gradient(rgba(255,255,255,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.08) 1px,transparent 1px);
  background-size:{u * .12:.0f}px {u * .12:.0f}px,{u * .12:.0f}px {u * .12:.0f}px,{u * .024:.0f}px {u * .024:.0f}px,{u * .024:.0f}px {u * .024:.0f}px}}
.{sid} .ph{{position:absolute;object-fit:cover;box-shadow:0 8px 18px rgba(0,0,0,.45)}}
.{sid} .bd{{position:absolute;border-radius:50%;box-shadow:0 3px 6px rgba(0,0,0,.4)}}
.{sid} .rb{{position:absolute;display:block}} .{sid} .rb svg{{width:100%;height:100%}}
.{sid} .ly{{position:absolute;font-family:Gloock;color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.6);z-index:20}}
.{sid} .ly span{{display:inline-block}}
.{sid} .l1{{letter-spacing:.05em;margin-left:.6em;display:flex;gap:.9em;margin-bottom:.12em}}
.{sid} .l2{{letter-spacing:-.05em;line-height:.9;margin-top:-.12em;display:flex;align-items:center;gap:.34em}}
.{sid} .st{{display:block}} .{sid} .st svg{{width:100%;height:100%}}
.{sid} .lk{{position:absolute;left:0;top:0;width:{W * .5:.0f}px;height:{H * .18:.0f}px;border-radius:50%;z-index:30;mix-blend-mode:screen;filter:blur({u * .03:.0f}px);
  background:radial-gradient(closest-side,rgba(255,230,140,.95),rgba(255,140,30,.8) 45%,rgba(255,60,0,0))}}
.{sid} .pr{{position:absolute;width:{u * .22:.0f}px;height:{u * .1:.0f}px;border-radius:50%;z-index:31;mix-blend-mode:screen;filter:blur({u * .012:.0f}px);
  background:linear-gradient(90deg,rgba(255,0,0,.7),rgba(255,200,0,.7),rgba(0,255,100,.7),rgba(0,140,255,.7),rgba(180,0,255,.7))}}
#{sid}-ox{{position:absolute;inset:0;background:radial-gradient(80% 70% at 50% 50%,#FFE7A0,#FF8A3D);mix-blend-mode:screen;opacity:0;z-index:40}}
#{sid}-ye{{position:absolute;inset:0;background:radial-gradient(70% 60% at 50% 45%,#FFFBD0,#F6E25A);z-index:41;opacity:.92}}
"""
    body = (f'<div id="{sid}-cam"><img class="wd" src="{bg}" alt="">{mat}{ph}{beads}{bfs}</div>{ly}{lk}{pr}'
            f'<div id="{sid}-ox"></div><div id="{sid}-ye"></div>')
    hid += [f'{sid}-ye']
    return _scene(sid, start, dur, css, body, js, hid, bg='#3a2414')


# ================================================================ B7 PIXFIELD
def PIXFIELD(sid, start, dur, video, lyric, sticker='tanya aku', subs=('',), seed=27):
    """medan blok PAL['PIX'] acak tiap frame + kartu video membuka dari garis; lirik kecil diketik per kata."""
    W, H = B.W, B.H
    r = random.Random(seed)
    k = min(W, H)  # sisi pendek: potret = W (tak berubah), lanskap = H supaya medan hijau tetap terlihat
    u = k / 390
    masks = pix_masks(10, seed)
    bfs = pix_butterfly(seed)
    fl = ''.join(f'<img class="pm" id="{sid}-m{i}" src="{m}" alt="">' for i, m in enumerate(masks))
    ids = [f'{sid}-m{i}' for i in range(len(masks))]
    js = _cycle(ids, 0, dur, 1, seed=seed)
    cw, ch = k * .86, k * .62
    cx, cy = (W - cw) / 2, max(H * .42 - ch / 2, 70 * u)  # 70u: lirik di atas kartu tidak menempel tepi atas lanskap
    js += (f'tl.fromTo("#{sid}-cd",{{scaleY:.015,scaleX:.7,filter:"blur(3px)"}},{{scaleY:1,scaleX:1,filter:"blur(0px)",duration:{5 * F:.4f},ease:"power2.out"}},{F:.4f});'
           + _show(f'{sid}-cd', F)
           + f'tl.fromTo("#{sid}-cd img",{{scale:1.05}},{{scale:1.15,duration:{dur},ease:"none"}},0);')
    lw = lyric.split()
    lh, lj, lid = _typed(sid, 'w', lw, .2, .14)
    js += lj
    bf = f'<div id="{sid}-bf" class="bfz"><img id="{sid}-f0" src="{bfs[0]}" alt=""><img id="{sid}-f1" src="{bfs[1]}" alt=""></div>'
    js += (f'tl.fromTo("#{sid}-bf",{{x:{cx - W * .1:.0f},y:{cy + ch * .7:.0f}}},{{x:{cx + cw * .8:.0f},y:{cy + ch * .15:.0f},duration:{dur},ease:"sine.inOut"}},0);'
           + _cycle([f'{sid}-f0', f'{sid}-f1'], 0, dur, 2))
    st = (f'<div class="qs" style="left:{cx + cw * .62:.0f}px;top:{cy + ch * .82:.0f}px"><i>{_svg("smile", "#FFB020")}</i><b>{sticker}</b><span></span></div>')
    sb = ''.join(f'<div class="sbt">{s}</div>' for s in subs)
    css = f"""
.{sid}{{background:#fff!important;color:#111}}
.{sid} .pm{{position:absolute;inset:0;width:100%;height:100%}}
#{sid}-cd{{position:absolute;left:{cx:.0f}px;top:{cy:.0f}px;width:{cw:.0f}px;height:{ch:.0f}px;border-radius:{cw * .07:.0f}px;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.15);z-index:5}}
#{sid}-cd img{{width:100%;height:100%;object-fit:cover}}
.{sid} .lyr{{position:absolute;left:{cx:.0f}px;width:{cw:.0f}px;top:{cy - 40 * u:.0f}px;text-align:center;font:600 {11 * u:.0f}px Inter;color:#111;z-index:6}}
.{sid} .bfz{{position:absolute;left:0;top:0;width:{u * 84:.0f}px;height:{u * 65:.0f}px;z-index:8}}
.{sid} .bfz img{{position:absolute;inset:0;width:100%;height:100%;image-rendering:pixelated}}
.{sid} .qs{{position:absolute;z-index:9;width:{k * .26:.0f}px;background:#fff;border-radius:{10 * u:.0f}px;box-shadow:0 4px 14px rgba(0,0,0,.2);padding:{6 * u:.0f}px;text-align:center;
  transform:rotate(-4deg)}}
.{sid} .qs i{{display:block;width:{22 * u:.0f}px;height:{22 * u:.0f}px;margin:-{16 * u:.0f}px auto 0}} .{sid} .qs svg{{width:100%;height:100%;display:block}}
.{sid} .qs b{{display:block;font:600 {8 * u:.0f}px Inter}} .{sid} .qs span{{display:block;height:{2 * u:.0f}px;background:#ddd;margin-top:{6 * u:.0f}px;border-radius:2px}}
.{sid} .subs{{position:absolute;left:{cx:.0f}px;width:{cw:.0f}px;top:{cy + ch + 34 * u:.0f}px;z-index:7;text-align:center;font:500 {8 * u:.0f}px Inter;color:rgba(0,0,0,.42)}}
"""
    body = (f'{fl}<div id="{sid}-cd"><img src="{video}" alt=""></div><div class="lyr">{lh}</div><div class="subs">{sb}</div>{st}{bf}')
    return _scene(sid, start, dur, css, body, js, ids + [f'{sid}-cd', f'{sid}-f0', f'{sid}-f1'] + lid, bg='#fff')


# ================================================================ B8 END
def END(sid, start, dur, words, labels=('a', 'b'), step=.5, seed=28):
    """putih polos, lirik sans tebal kecil rata kiri diketik per kata, dua ilustrasi kecil kanan bawah + label 'a × b'."""
    W, H = B.W, B.H
    u = min(W, H * .75) if H >= W else H * 1.3  # lanskap: teks tetap terbaca
    lh, lj, lid = _typed(sid, 'w', words.split(), .04, step)
    mas = mascot()
    il = (f'<div class="lb" id="{sid}-lb">{labels[0]} × {labels[1]}</div>'
          f'<img class="il" id="{sid}-i0" src="{mas}" style="right:{W * .26:.0f}px" alt="">'
          f'<i class="il" id="{sid}-i1" style="right:{W * .08:.0f}px">{_svg("flower", PAL["C4"], PAL["C6"])}</i>')
    js = lj + _show(f'{sid}-i0', 2 * F) + _show(f'{sid}-i1', 4 * F) + _show(f'{sid}-lb', 4 * F)
    css = f"""
.{sid} .ln{{position:absolute;left:{W * .09:.0f}px;right:{W * .3:.0f}px;top:{H * .22:.0f}px;font:800 {u * .05:.0f}px/1.25 Inter;color:#111;letter-spacing:-.01em}}
.{sid} .il{{position:absolute;bottom:{H * .3:.0f}px;width:{u * .16:.0f}px;height:{u * .16:.0f}px;display:block}} .{sid} .il svg{{width:100%;height:100%}}
.{sid} .lb{{position:absolute;right:{W * .1:.0f}px;bottom:{H * .3 + u * .19:.0f}px;font:600 {u * .022:.0f}px "JetBrains Mono";color:#555;letter-spacing:.06em}}
"""
    body = f'<div class="ln" data-motion-blur="off">{lh}</div>{il}'
    return _scene(sid, start, dur, css, body, js, lid + [f'{sid}-i0', f'{sid}-i1', f'{sid}-lb'], bg='#fff')


# ---------------------------------------------------------------- demo
def demo(start=0.0):
    """±18 dtk 9:16: kawanan pil -> dinding kata -> papan -> step-repeat -> dunia lirik -> orbit -> polaroid -> chat ->
    lock screen -> kartu viewer -> scrapbook -> medan piksel -> penutup. Kata sendiri, foto CC0 (assets/demo/s18)."""
    use(DEMO_PAL)
    D = 'assets/demo/s18'
    faces = [f'{D}/f0{i}.jpg' for i in range(1, 10)]
    pos = {'p01': (.49, .30), 'p02': (.52, .45), 'p03': (.53, .43), 'p04': (.50, .27), 'p05': (.53, .46), 'p07': (.50, .33),
           'p08': (.53, .40), 'p09': (.53, .47), 'p10': (.47, .45)}
    photos = [f'{D}/{k}.jpg' for k in pos]
    ports = [(f'{D}/{k}.jpg', a, b) for k, (a, b) in pos.items()]
    words = ['Midnight', 'Static', 'Neon', 'Echo', 'Replay', 'Afterglow', 'Signal', 'Loud', 'Encore', 'Side B']
    t = PILLS('d18a', start, 2.5, words, hook='TONIGHT', sub=('Static Bloom', 'Tour@2026'))
    t = WALL('d18b', t, 1.8, ['TONIGHT', 'ECHO', 'NEON', 'LOUD', 'REPLAY', 'SIGNAL', 'B-SIDE', 'ENCORE', 'STATIC'], faces[:4])
    t = BOARD('d18c', t, 1.0, faces, title='SHOWREEL@2026', label='static bloom', chips=['ECHO', 'NEON', 'LOUD', 'TONIGHT'])
    t = REPEAT('d18d', t, ports[:7], full=.6, step=.2)
    t = WORLD('d18e', t, 1.3, 'Lautan cahaya', 'di kota tidur', cap='Static Bloom — track 03, Side B', world='sky')
    t = ORBIT('d18f', t, .8, faces)
    t = POLAROID('d18g', t, 1.7, photos[:3], faces, 'Static Bloom - Pulang pelan', 'kenapa kamu selalu lucu?', beat=.4, burst=.7)
    t = CHAT('d18h', t, 1.2, 'nara', ['aku belum tidur', 'kenapa kamu selalu lucu?'], 'nih, udah jadi', faces[:6],
             title='Static Bloom - Pulang pelan')
    t = LOCK('d18i', t, 1.1, [('Static Bloom', 'aku gak bisa pura-pura gak lihat'), ('Static Bloom', 'aku gak bisa pura-pura gak lihat'),
                               ('Static Bloom', 'aku gak bisa pura-pura gak lihat')])
    t = CARDS('d18j', t, 1.5, photos[3:7], every=.6)
    t = SCRAP('d18k', t, 1.5, photos + faces[:3], 'kenapa kamu', 'bikin aku ketawa?', beat=.4)
    t = PIXFIELD('d18l', t, 1.3, photos[1], 'cukup buruk kita bisa akur begini', sticker='tanya aku apa aja',
                 subs=('cukup buruk kita bisa akur', 'begini'))
    return END('d18m', t, 1.5, 'bilang selamat malam lalu pergi', labels=('static', 'bloom'), step=.25)
