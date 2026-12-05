"""S6 — Kolase kertas stop-motion (DISETUJUI Afiq, proyek kolase-kerja 2026-11).

Grammar: semua benda = potongan kertas bertekstur serat (Paper001 ambientCG CC0) dengan tepi sobek + inti serat
putih + bayangan tertanam. Gerak BERUNDAK 12 langkah/dtk (seperti difoto satu per satu), tanpa motion blur.
Masuk: slap (tamparan besar->pas), drop, left/right/up (lempar), pop, stamp (cap jatuh + guncang layar), fold
(lipat 3D dari bawah), wipe (sobekan teks terbuka). Keluar: flyL/flyR/flyU/flyD/shrink/cut. Tiap potongan
"mendidih" (boil) pelan. Teks League Gothic huruf besar di atas sobekan warna; cap tinta ber-grit; silang dua pita;
lingkaran angka; jam kertas; foto halftone duotone bersobek; cutout jadi stiker berbingkai putih; latar kertas
+ pita sobek + ornamen titik halftone/gelombang; sinar kertas berputar; transisi = 5 pita sobek menyapu layar.

Palet = PERAN (dari BRIEF): PAPER kertas terang/latar · INK tinta gelap (teks di terang, garis, cap)
  ACC warna utama (pita, foto duotone tidak, latar biru) · HI sorotan (teks utama di sobekan, pin, silang)
Teks di sobekan PAPER/HI = INK; di ACC/INK = PAPER.

Pakai di build/gen.py:
    from styles import _base as B, s06_kolase_kertas as S
    B.init(__file__); S.use(dict(PAPER=..., INK=..., ACC=..., HI=...))
    b = S.TX('a1', 0.4, 'SIBUK KERJA?', 60, 286, 960, 236, 214, 'HI') + S.IMG('a2', 1.0, 'slap', S.photo('assets/raw/x.jpg', 760, 560), 18, 530, 590, 438, -5)
    S.scene('s1', 0, 7.5, b, "c.to('#s1-c',4.3,{y:-1000},.5,'power3.inOut');", S.BG('PAPER', S.band_img('ACC', -260, 40, 1700, -13)))
    B.index(total, bg=S.PAL['PAPER'], motion_blur='off')     # stop-motion: motion blur MATI
Waktu di data-t/c.to = detik absolut proyek (sama dengan start adegan). API JS c: to from set init draw spin iris.
"""
import html as _html
import math
import os
import zlib

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

from . import _base as B

DEMO_PAL = dict(PAPER='#FBF6EC', INK='#2B1B3D', ACC='#E4572E', HI='#FFC93C')
PAL = dict(DEMO_PAL)
FONTS = [('League Gothic', 'LeagueGothic.ttf', 400, 'normal'), ('Poppins', 'Poppins-ExtraBold.ttf', 800, 'normal')]
TEX = 'assets/demo/s12/paper.jpg'   # Paper001 ambientCG CC0
WHITE = (255, 255, 250)
ENGINE = open(os.path.join(os.path.dirname(__file__), 's06_collage.js')).read()


def use(pal=None):
    PAL.clear()
    PAL.update(DEMO_PAL)
    PAL.update(pal or {})
    B.use_fonts(FONTS)
    return PAL


def _c(role):
    """peran ('HI') atau hex -> tuple rgb."""
    h = PAL.get(role, role).lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _hex(role):
    return PAL.get(role, role)


def _txt(role):
    return PAL['INK'] if role in ('PAPER', 'HI') else PAL['PAPER']


def _seed(*a):
    return zlib.crc32(repr(a).encode()) % 9973


# ------------------------------------------------------------------ generator kertas (cache di assets/gen)
def _rng(s):
    return np.random.default_rng(s)


def _noise(h, w, seed, scales=((60, 1.0), (18, .45), (5, .22), (1.6, .10))):
    from scipy import ndimage as ndi
    r = _rng(seed)
    out = np.zeros((h, w), np.float32)
    for s, a in scales:
        k = max(1, int(s / 2))
        n = ndi.gaussian_filter(r.standard_normal((h // k + 3, w // k + 3)).astype(np.float32), 1.0)
        n = ndi.zoom(n, (h / (n.shape[0] - 2), w / (n.shape[1] - 2)), order=1)[:h, :w]
        n = np.pad(n, ((0, max(0, h - n.shape[0])), (0, max(0, w - n.shape[1]))), mode='edge')
        out += a * (n / (n.std() + 1e-6))
    return out


_T = {}


def _tex(h, w, seed=0):
    if 't' not in _T:
        t = np.asarray(Image.open(B.asset(TEX)).convert('L').resize((1024, 1024)), np.float32)
        _T['t'] = t / t.mean()
    t = _T['t']
    ty, tx = _rng(seed).integers(0, 900, 2)
    rep = np.tile(np.roll(t, (int(ty), int(tx)), (0, 1)), (h // t.shape[0] + 1, w // t.shape[1] + 1))[:h, :w]
    return np.clip(1 + (rep - 1) * .55 + _noise(h, w, seed + 7, ((220, 1.0), (70, .4))) * .012, .82, 1.12)


def _paper(h, w, role, seed=0):
    return np.clip(np.array(_c(role), np.float32)[None, None] * _tex(h, w, seed)[..., None], 0, 255)


def _torn(rgb, seed=1, amp=11, core=11, margin=40, shadow=True):
    """rgb HxWx3 float -> RGBA: tepi sobek + inti serat putih + bayangan tertanam."""
    from scipy import ndimage as ndi
    h, w = rgb.shape[:2]
    H, W = h + 2 * margin, w + 2 * margin
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.minimum.reduce([xx - margin - amp, W - margin - amp - xx, yy - margin - amp, H - margin - amp - yy])
    outer = d + _noise(H, W, seed) * amp * .75
    inner = outer - core - _noise(H, W, seed + 3, ((24, 1), (6, .6), (2, .4))) * core * .42
    a = np.clip(outer + .5, 0, 1)
    ink = np.clip(inner + .5, 0, 1)[..., None]
    base = np.full((H, W, 3), 255., np.float32)
    base[margin:margin + h, margin:margin + w] = rgb
    fiber = np.array(WHITE, np.float32)[None, None] * (.97 + .03 * np.clip(_noise(H, W, seed + 5, ((3, 1), (1.5, .6))), -1, 1)[..., None])
    out = base * ink + fiber * (1 - ink)
    A = a
    if shadow:
        sh = ndi.shift(ndi.gaussian_filter(a, 9), (11, 7), order=1) * .34
        A = a + sh * (1 - a)
        out = out * (a / np.maximum(A, 1e-4))[..., None]
    return Image.fromarray(np.dstack([np.clip(out, 0, 255), np.clip(A * 255, 0, 255)]).astype(np.uint8), 'RGBA')


def _halftone(g, cell=7, angle=35):
    h, w = g.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = math.radians(angle)
    u = (xx * math.cos(t) + yy * math.sin(t)) / cell
    v = (-xx * math.sin(t) + yy * math.cos(t)) / cell
    dist = np.sqrt((u - np.round(u)) ** 2 + (v - np.round(v)) ** 2)
    return np.clip((np.sqrt(np.clip(1 - g, 0, 1)) * .72 - dist) * cell * .9 + .5, 0, 1)


def _duo(img, ink='INK', paper='PAPER', cell=6, mix=.5, contrast=1.25):
    g = np.asarray(ImageOps.autocontrast(img.convert('L'), cutoff=1), np.float32) / 255
    g = np.clip((g - .5) * contrast + .52, 0, 1)
    k = np.clip(_halftone(g, cell) * mix + (1 - g) * (1 - mix), 0, 1)[..., None]
    return np.array(_c(paper), np.float32)[None, None] * (1 - k) + np.array(_c(ink), np.float32)[None, None] * k


def _gen(name, key, make, ext='png'):
    rel = f'assets/gen/s06-{name}-{zlib.crc32(repr((key, PAL)).encode()):08x}.{ext}'
    p = f'{B.ROOT}/{rel}'
    if not os.path.exists(p):
        os.makedirs(os.path.dirname(p), exist_ok=True)
        im = make()
        if ext == 'jpg':
            im.convert('RGB').save(p, quality=86, subsampling=0)
        else:
            im.save(p, optimize=True)
    return rel


STRIP = {'a': (1000, 190), 'b': (760, 170), 'c': (520, 150)}


def paper_bg(role='PAPER'):
    return _gen(f'p{role}', role, lambda: Image.fromarray(_paper(1920, 1080, role, 11).astype(np.uint8)), 'jpg')


def strip(role, v='a'):
    w, h = STRIP[v]
    return _gen(f'st{role}{v}', (role, v), lambda: _torn(_paper(h, w, role, _seed(role, v) % 99), _seed(role, v, 1), 7, 8, 26))


def band(role):
    return _gen(f'band{role}', role, lambda: _torn(_paper(620, 1760, role, 5), 31 + _seed(role) % 50, 20, 17, 60))


def sheet(role):
    return _gen(f'sheet{role}', role, lambda: _torn(_paper(860, 860, role, 9), 91 + _seed(role) % 50, 14, 12, 40))


def dots(role, ink):
    def mk():
        g = np.tile(np.linspace(.05, .95, 900)[None], (420, 1)).astype(np.float32)
        k = _halftone(g, 15)[..., None]
        return _torn(_paper(420, 900, role, 3) * (1 - k) + np.array(_c(ink), np.float32)[None, None] * k, 71, 12, 10)
    return _gen(f'dots{role}{ink}', (role, ink), mk)


def wave(role='ACC', ink='PAPER'):
    def mk():
        wv = Image.new('L', (1800, 1000), 0)
        dw = ImageDraw.Draw(wv)
        for i in range(-2, 22):
            dw.line([(x, 46 * i + 34 * math.sin(x / 170 + i * .6) + 16 * math.sin(x / 57)) for x in range(0, 1801, 12)], fill=255, width=6)
        k = np.asarray(wv.filter(ImageFilter.GaussianBlur(.7)), np.float32)[..., None] / 255
        return _torn(_paper(1000, 1800, role, 2) * (1 - k) + np.array(_c(ink), np.float32)[None, None] * k, 55, 20, 16, 50)
    return _gen(f'wave{role}{ink}', (role, ink), mk)


def rays(a='ACC', b='INK'):
    def mk():
        S = 1500
        yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
        ang = np.arctan2(yy - S / 2, xx - S / 2) + _noise(S, S, 12, ((80, 1), (20, .4))) * .018
        k = np.clip(np.sin(ang * 11) * 40 + .5, 0, 1)[..., None]
        return Image.fromarray((_paper(S, S, a, 21) * k + _paper(S, S, b, 22) * (1 - k)).astype(np.uint8))
    return _gen(f'rays{a}{b}', (a, b), mk, 'jpg')


def grit():
    def mk():
        g = np.clip(_noise(420, 900, 3, ((5, 1), (2, .8), (1.2, .6))) * .55 + .74, 0, 1)
        g = np.where(g > .36, 255, 0).astype(np.uint8)
        return Image.fromarray(np.dstack([np.full_like(g, 255)] * 3 + [g]), 'RGBA')
    return _gen('grit', 0, mk)


def photo(src_rel, w=760, h=560, ink='INK', paper='PAPER', cx=.5, cy=.5):
    """foto -> halftone duotone palet + sobekan. Ganti duotone() untuk grammar S6."""
    def mk():
        im = ImageOps.fit(Image.open(B.asset(src_rel)).convert('RGB'), (w, h), Image.LANCZOS, centering=(cx, cy))
        return _torn(_duo(im, ink, paper, cell=5), _seed(src_rel) % 500 + 2, 10, 12)
    return _gen('ph', (src_rel, w, h, ink, paper, cx, cy), mk)


def sticker(src_rel, H=700, border=13, halftone=False):
    """cutout PNG ber-alpha -> stiker berbingkai putih goyah + bayangan. halftone=True: versi duotone (mimpi tertunda)."""
    from scipy import ndimage as ndi

    def mk():
        im = Image.open(B.asset(src_rel)).convert('RGBA')
        im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox())
        im = im.resize((int(im.width * H / im.height), H), Image.LANCZOS)
        if halftone:
            d = Image.fromarray(_duo(im.convert('RGB'), cell=7).astype(np.uint8)).convert('RGBA')
            d.putalpha(im.getchannel('A'))
            im = d
        m = border + 34
        C = Image.new('RGBA', (im.width + 2 * m, im.height + 2 * m), (0, 0, 0, 0))
        C.alpha_composite(im, (m, m))
        a = np.asarray(C.getchannel('A'), np.float32) / 255
        dist = ndi.distance_transform_edt(a < .5)
        b = np.maximum(np.clip(border + _noise(a.shape[0], a.shape[1], 5, ((40, 1), (12, .5))) * 2.2 - dist + .5, 0, 1), a)
        A = b + ndi.shift(ndi.gaussian_filter(b, 8), (10, 6), order=1) * .32 * (1 - b)
        col = np.asarray(C.convert('RGB'), np.float32) * a[..., None] + np.array(WHITE, np.float32) * (1 - a[..., None])
        col = col * (b / np.maximum(A, 1e-4))[..., None]
        return Image.fromarray(np.dstack([np.clip(col, 0, 255), A * 255]).astype(np.uint8), 'RGBA')
    return _gen('stk', (src_rel, H, border, halftone), mk)


def rip(side, role='INK'):
    """belahan sobek kiri/kanan selayar (adegan titik balik: dua belah terbang keluar)."""
    def mk():
        H, W = 1920, 1080
        seam = _noise(H, 1, 8, ((90, 1.0), (24, .5), (7, .28)))[:, 0] * 26 + W / 2
        p = _paper(H, W, role, 17)
        xx = np.arange(W, dtype=np.float32)[None]
        d = (seam[:, None] - xx) if side == 'l' else (xx - seam[:, None])
        fray = _noise(H, W, 44, ((10, 1), (3, .7))) * 5
        a = np.clip(d + 16 + fray + .5, 0, 1)
        ink = np.clip(d - 4 + fray + .5, 0, 1)[..., None]
        rgb = p * ink + np.array(WHITE, np.float32)[None, None] * (1 - ink)
        return Image.fromarray(np.dstack([rgb, a * 255]).astype(np.uint8), 'RGBA')
    return _gen(f'rip{side}{role}', (side, role), mk)


# ------------------------------------------------------------------ komponen
CSS = """
.SC{position:absolute;inset:0;overflow:hidden;font-family:Poppins,sans-serif;color:@INK@}
.SC .world,.SC .shake,.SC .cam,.SC .bgf{position:absolute;inset:0}.SC .bgf img{position:absolute}
.SC .p{position:absolute}.SC .b{position:absolute;inset:0}.SC .p img.f{position:absolute;left:0;top:0;width:100%;height:100%}
.SC .tx{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;text-align:center;font-family:'League Gothic',sans-serif;font-weight:400;text-transform:uppercase;letter-spacing:.012em;line-height:.94;white-space:nowrap;padding-top:.04em}
.SC .pop{font-family:Poppins,sans-serif;font-weight:800;text-transform:none;letter-spacing:-.01em}
.SC .stp{position:absolute;inset:0;border:9px solid currentColor;display:flex;align-items:center;justify-content:center;font-family:'League Gothic',sans-serif;text-transform:uppercase;white-space:nowrap;letter-spacing:.02em;padding-top:.05em;-webkit-mask-image:url(@GRIT@);mask-image:url(@GRIT@);-webkit-mask-size:100% 100%;mask-size:100% 100%}
.SC .ci{position:absolute;inset:0;border-radius:50%;border:9px solid #FFFFFA;box-shadow:6px 10px 16px rgba(@INK_RGB@,.34);display:flex;align-items:center;justify-content:center;font-family:'League Gothic',sans-serif;padding-top:.05em}
.SC .xa,.SC .xb{position:absolute;left:-4%;top:44%;width:108%;height:13%;background:@HI@;border:5px solid @INK@}.SC .xa{transform:rotate(9deg)}.SC .xb{transform:rotate(-9deg)}
.SC .pin{position:absolute;inset:0;border-radius:50% 50% 50% 4px;transform:rotate(-45deg);background:@HI@;border:7px solid @INK@;box-shadow:4px 8px 10px rgba(@INK_RGB@,.35)}.SC .pin:after{content:'';position:absolute;left:30%;top:30%;width:40%;height:40%;border-radius:50%;background:@INK@}
.SC .rt{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:visible}
"""


def _fit(text, size, w, k=.86):
    """ukuran terbesar yang muat di sobekan (diukur dari League Gothic asli)."""
    em = B.textw(text.upper(), 'LeagueGothic.ttf', 100) / 100 + len(text) * .012
    return min(size, int(w * k / em))


def _attrs(t, fx, r, o, ofx, boil):
    a = f' data-fx="{fx}" data-r="{r}"'
    if t is not None:
        a += f' data-t="{t}"'
    if o is not None:
        a += f' data-o="{o}" data-ofx="{ofx}"'
    if boil is not None:
        a += f' data-boil="{boil}"'
    return a


def P(id_, t, fx, l, top, w, h, inner, r=0, o=None, ofx='flyL', boil=None, z=None, cls=''):
    """potongan kertas generik. t=None = sudah ada sejak awal adegan. boil: None (kuat) / 's' (halus) / '0'."""
    st = f'left:{l}px;top:{top}px;width:{w}px;' + (f'height:{h}px;' if h else '') + (f'z-index:{z};' if z else '')
    return f'<div id="{id_}" class="p {cls}"{_attrs(t, fx, r, o, ofx, boil)} style="{st}"><div class="b">{inner}</div></div>\n'


def IMG(id_, t, fx, src_rel, l, top, w, h, r=0, o=None, ofx='flyL', boil=None, z=None, alt=''):
    return P(id_, t, fx, l, top, w, h, f'<img class="f" src="{src_rel}" alt="{_html.escape(alt)}">', r, o, ofx, boil, z)


def TX(id_, t, text, l, top, w, h, size, bg='HI', v='a', r=0, fx='wipe', o=None, ofx='flyL', z=None, cls='', col=None):
    """teks League Gothic di sobekan warna peran bg (PAPER/INK/ACC/HI), varian bentuk v a/b/c."""
    if 'pop' not in cls:
        size = _fit(text, size, w)
    inner = f'<img class="f" src="{strip(bg, v)}" alt=""><div class="tx {cls}" style="font-size:{size}px;color:{col or _txt(bg)}">{_html.escape(text)}</div>'
    return P(id_, t, fx, l, top, w, h, inner, r, o, ofx, 's', z)


def STAMP(id_, t, text, l, top, w, h, size, bg='INK', col=None, r=-6, o=None, ofx='shrink', z=30):
    """cap tinta ber-grit, jatuh + guncang layar."""
    size = _fit(text, size, w, .84)
    inner = (f'<img class="f" src="{strip(bg, "b")}" alt="" style="left:-5%;top:-12%;width:110%;height:124%">'
             f'<div class="stp" style="font-size:{size}px;color:{_hex(col or "HI")}">{_html.escape(text)}</div>')
    return P(id_, t, 'stamp', l, top, w, h, inner, r, o, ofx, 's', z)


def CROSS(id_, t, l, top, w, h, o=None):
    """silang dua pita HI di atas teks (dicoret)."""
    return P(id_, t, 'slap', l, top, w, h, '<div class="xa"></div><div class="xb"></div>', 0, o, 'cut', '0', 40)


def CIRC(id_, t, text, l, top, d, size, bg='HI', fx='pop', o=None, ofx='shrink'):
    """lingkaran angka bertekstur kertas."""
    return P(id_, t, fx, l, top, d, d, f'<div class="ci" style="background:{_hex(bg)} url({paper_bg(bg)}) center/cover;font-size:{size}px;color:{_txt(bg)}">{text}</div>', 0, o, ofx, 's', 25)


def CLOCK(id_, t, fx, l, top, d, o=None, ofx='flyL'):
    """jam kertas: jarum #id-h dan #id-m diputar dengan c.spin."""
    c, ink = d / 2, PAL['INK']
    ticks = ''.join(f'<rect x="{c - 5}" y="{d * .05}" width="10" height="{d * .075}" fill="{ink}" transform="rotate({a} {c} {c})"/>' for a in range(0, 360, 30))
    inner = (f'<div class="ci" style="background:{PAL["PAPER"]} url({paper_bg("PAPER")}) center/cover;border-color:{ink};border-width:{max(9, int(d * .028))}px"></div>'
             f'<svg viewBox="0 0 {d} {d}" style="position:absolute;inset:0;width:100%;height:100%">{ticks}</svg>'
             f'<div id="{id_}-h" style="position:absolute;left:{c - d * .017}px;top:{d * .27}px;width:{d * .034}px;height:{d * .24}px;background:{ink};transform-origin:50% {d * .23}px"></div>'
             f'<div id="{id_}-m" style="position:absolute;left:{c - d * .012}px;top:{d * .13}px;width:{d * .024}px;height:{d * .38}px;background:{PAL["ACC"]};transform-origin:50% {d * .37}px"></div>'
             f'<div style="position:absolute;left:{c - d * .04}px;top:{c - d * .04}px;width:{d * .08}px;height:{d * .08}px;border-radius:50%;background:{PAL["HI"]};border:5px solid {ink}"></div>')
    return P(id_, t, fx, l, top, d, d, inner, 0, o, ofx, 's')


def PIN(id_, t, x, y, d=68, z=12):
    """pin peta; (x, y) = ujung pin."""
    return P(id_, t, 'pop', x - d / 2, y - d * 1.26, d, d, '<div class="pin"></div>', boil='0', z=z)


def ROUTE(id_, d, col='HI', w=10):
    """jalur putus-putus; gambar dengan c.draw('#<id>-d', t, dur)."""
    return (f'<svg class="rt" id="{id_}" viewBox="0 0 1080 1920"><defs><mask id="{id_}-m" maskUnits="userSpaceOnUse" x="-400" y="-400" width="2600" height="2800">'
            f'<path id="{id_}-d" d="{d}" fill="none" stroke="#fff" stroke-width="44" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"/></mask></defs>'
            f'<path d="{d}" fill="none" stroke="{_hex(col)}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="26 22" mask="url(#{id_}-m)"/></svg>')


def deco(src_rel, l, top, w, rot=0, op=1, h=None, id_=None):
    """gambar latar statis (pita, ornamen) untuk BG()."""
    i = f' id="{id_}"' if id_ else ''
    hh = f'height:{h}px;' if h else ''
    return f'<img{i} src="{src_rel}" alt="" style="left:{l}px;top:{top}px;width:{w}px;{hh}transform:rotate({rot}deg);opacity:{op}">'


def BG(role='PAPER', extra=''):
    return f'<div class="bgf"><img src="{paper_bg(role)}" alt="" style="left:0;top:0;width:100%;height:100%;object-fit:cover">{extra}</div>'


def RAYS(id_, a='ACC', b='INK'):
    """latar sinar kertas; putar dengan c.spin('#<id_>', t0, 50, dur)."""
    return f'<div class="bgf">{deco(rays(a, b), -760, -340, 2600, h=2600, id_=id_)}</div>'


def strips_tr(id_, t_cut, roles=('ACC', 'HI', 'INK', 'PAPER', 'ACC')):
    """transisi 5 pita sobek menyapu layar menutupi potongan di t_cut. Kembalikan (body, js); tulis sebagai adegan
    sendiri (start t_cut-.5, dur 1.1) SETELAH adegan yang ditutupnya supaya z-index-nya di atas."""
    b, j = '', ''
    for i, r in enumerate(roles):
        sg = -1 if i % 2 else 1
        tid = f'{id_}{i}'
        b += f'<img id="{tid}" src="{band(r)}" alt="" style="position:absolute;left:-400px;top:{-260 + i * 430}px;width:1900px;height:640px">'
        t0 = round(t_cut - .34 + i * .025, 3)
        j += (f"c.init('#{tid}',{{x:{sg * 2000},rotation:-11,autoAlpha:1}});c.from('#{tid}',{t0},{{x:{sg * 2000},rotation:-11}},{{x:0,rotation:-11}},.3,'power3.out');"
              f"c.to('#{tid}',{round(t_cut + .12 + i * .02, 3)},{{x:{-sg * 2000}}},.3,'power3.in');")
    return b, j


def scene(id_, start, dur, body, js='', bg='', world=True):
    """satu adegan. Struktur: .world#<id>-w > .shake > [bg] .cam#<id>-c > body. js memakai c (API kolase)."""
    p = dict(PAL, GRIT=grit(), INK_RGB=','.join(map(str, _c('INK'))))
    css = B.tok(CSS, p).replace('.SC', '.' + id_)
    inner = (f'<div class="world" id="{id_}-w"><div class="shake">{bg}<div class="cam" id="{id_}-c">\n{body}</div></div></div>'
             if world else body)
    html = f"""<template>
<style>{css}</style>
<div id="root" data-composition-id="{id_}" data-width="1080" data-height="1920"><div class="{id_}">{inner}</div></div>
<script>
/* mesin didefinisikan ulang per komposisi: document di skrip komposisi HF terikat ke komposisi itu */
{ENGINE}
Collage.scene("{id_}",{start},{dur},function(tl,c){{{js}}});
</script>
</template>
"""
    B.write_scene(id_, start, dur, html)


# ------------------------------------------------------------------ demo
def demo(start=0.0):
    """2 adegan ±6 dtk + transisi pita: foto halftone dilempar + teks sobek + coret + cap -> sinar + cap SELESAI + stiker + jam."""
    use(DEMO_PAL)
    a, b = round(start, 2), round(start + 3.2, 2)
    x = TX('d06a1', None, 'SIBUK KERJA?', 60, 286, 960, 236, 214, 'HI', r=-1.5)
    x += IMG('d06a2', a + .3, 'slap', photo('assets/demo/s06/desk.jpg', 760, 560), 18, 530, 590, 438, -5, alt='Meja kerja (halftone)')
    x += TX('d06a3', a + .45, 'LEMBUR', 62, 850, 250, 104, 84, 'ACC', 'c', r=-4, fx='slap', z=6)
    x += IMG('d06a4', a + .9, 'right', photo('assets/demo/s06/folders.jpg', 760, 560), 476, 640, 590, 438, 4, alt='Tumpukan map (halftone)')
    x += TX('d06a5', a + 1.0, 'BIAYA', 716, 970, 250, 104, 84, 'ACC', 'c', r=3, fx='slap', z=6)
    x += TX('d06a6', a + 1.5, 'RESIGN', 64, 1180, 500, 176, 158, 'HI', 'b', r=1.5, fx='slap', z=7)
    x += CROSS('d06a7', a + 1.8, 110, 1194, 410, 150)
    x += STAMP('d06a8', a + 2.3, 'DITUNDA', 240, 1420, 600, 190, 166, r=-10)
    bg = BG('PAPER', deco(band('ACC'), -260, 40, 1700, -13) + deco(wave('ACC', 'PAPER'), -240, 1500, 1500, 9))
    scene('d06a', a, 3.3, x, f"c.to('#d06a-c',{a + 2.7},{{y:-80}},.4,'power3.inOut');", bg)

    x = TX('d06b1', b + .25, 'SEKARANG,', 120, 300, 840, 256, 236, 'HI', r=-2, fx='slap', o=b + 1.6, ofx='flyU')
    x += STAMP('d06b2', b + .9, 'SELESAI', 110, 690, 860, 260, 244, r=-4, z=30)
    x += IMG('d06b3', b + 1.7, 'fold', sticker('assets/demo/s06/typewriter.png', 640), 290, 600, 500, 650, 2, z=5, alt='Mesin ketik (stiker)')
    x += CLOCK('d06b4', b + 1.9, 'pop', 70, 1000, 240)
    x += CIRC('d06b5', b + 2.2, '1', 800, 1030, 190, 160)
    x += TX('d06b6', b + 2.4, 'BISA KULIAH', 54, 1270, 972, 170, 150, 'PAPER', 'a', r=-1, z=9)
    js = (f"c.to('#d06b2',{b + 1.6},{{y:-408,scale:.86}},.34,'power3.out');c.spin('#d06b-ray',{b},50,3.2);"
          f"c.spin('#d06b4-m',{b + 2.0},720,1.1);c.spin('#d06b4-h',{b + 2.0},60,1.1);")
    scene('d06b', b, 3.2, x, js, RAYS('d06b-ray', 'ACC', 'INK'))

    tb, tj = strips_tr('d06t', b)
    scene('d06t', round(b - .5, 2), 1.1, tb, tj, world=False)
    return b + 3.2
