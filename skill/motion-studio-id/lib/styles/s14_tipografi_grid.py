"""S14 — Tipografi gelap bercahaya + kolase kertas grid (DISETUJUI Afiq, proyek tipografi-grid 2026-11-29).

Kit ini MEMBUNGKUS lib/motion_kit.py (sumber komponen S14: MK BIG SCR CHIP ARROW FLYJS STRIP CONF star blob,
dunia light/blue/dark/grid/cork, transisi iris/whipV/pushX/pushY/blur/arc/diag). Yang ditambahkan di sini:
  1. palet sebagai PERAN, dipetakan ke token motion_kit;
  2. warna biru asisten AI yang masih tertanam di CSS/dunia motion_kit (bayangan, radial latar, cincin) diganti turunan
     palet saat adegan ditulis, jadi motion_kit dan uji sha-nya tidak berubah;
  3. adegan tercatat di _base (B.SCENES) supaya bisa dicampur dengan kit lain dan ditulis oleh B.index().

Grammar: dunia bergantian. Grid kertas (cutout/foto abu-abu berbayang kromatik, panah tangan, catatan tempel
+ selotip) · gelap (cincin 24 tick bercahaya, angka raksasa blur->tajam, garis glow) · papan gabus (foto di-pin
+ benang) · warna brand penuh (ubin huruf, kartu bukti 3D). Judul Inter Display 900 (gradien di dalam mask) +
frasa script Playfair miring. Kamera dorong pelan per adegan, bintang 4 sudut melayang.

Palet = PERAN (dari BRIEF):
  BG kertas/latar terang · INK teks di terang · DARK dunia gelap · ACC warna utama (gradien, panah, tombol)
  ACC2 pasangan terang ACC (ujung gradien, glow) · HI sorotan saja (stabilo, jarum jam, konfeti)

Pakai di build/gen.py:
    import sys, os; sys.path.insert(0, os.path.expanduser('~/.claude/skills/motion-studio-id/lib'))
    from styles import _base as B, s14_tipografi_grid as S
    B.init(__file__); K = S.use(dict(BG='#FAF9F6', INK='#12151C', DARK='#17181B', ACC='#0050E0', ACC2='#0084FF', HI='#F4FF00'))
    S.scene('s0', 0, 5.6, 'grid', body, js, enter='iris', enter_arg=(540, 900))   # body memakai K.BIG, K.SCR, ...
    B.index(total, bg=S.PAL['DARK'], audio=[...])
Fungsi motion_kit dipakai lewat K (modul motion_kit yang sudah disetel palet). Ikon: B.icon('nama').
"""
import math
import os

import motion_kit as K

from . import _base as B

DEMO_PAL = dict(BG='#F7F3EA', INK='#1E1A16', DARK='#16211C', ACC='#1F7A55', ACC2='#46C08A', HI='#FFC83D')
PAL = dict(DEMO_PAL)
REPL = {}


def _rgb(h):
    h = h.lstrip('#')
    return ','.join(str(int(h[i:i + 2], 16)) for i in (0, 2, 4))


def use(pal=None):
    """setel motion_kit ke palet peran ini; kembalikan modul motion_kit (K) untuk komponen."""
    PAL.clear()
    PAL.update(DEMO_PAL)
    PAL.update(pal or {})
    bg, ink, dk, a, a2, hi = (PAL[k] for k in ('BG', 'INK', 'DARK', 'ACC', 'ACC2', 'HI'))
    K.ROOT = B.ROOT
    K.TOTAL = 0
    K.PAL.clear()
    K.PAL.update(K.BRANDS['biru'])
    K.PAL.update(BG=bg, INK=ink, DARK=dk, B1=a, B2=a2, YEL=hi, G0=B.mix(a, dk, .18), G1=a, G2=a2,
                 PILL=B.mix(a2, '#ffffff', .78), logo=None)
    K._apply_pal()
    K.SCENES.clear()
    K.ORN_COUNT.clear()
    K.font = _font
    # warna tertanam motion_kit (biru asisten AI) -> turunan palet. Kunci = teks persis di CSS/WORLDS/komponen kit.
    REPL.clear()
    REPL.update({
        '#BFD8FF': B.mix(a2, '#ffffff', .72), 'rgba(191,216,255,0)': f'rgba({_rgb(B.mix(a2, "#ffffff", .72))},0)',
        '#E4EFFF': B.mix(a2, '#ffffff', .88), 'rgba(228,239,255,0)': f'rgba({_rgb(B.mix(a2, "#ffffff", .88))},0)',
        '#2E95FF': B.mix(a2, '#ffffff', .12), '#0038C4': B.mix(a, dk, .35), '#0C3A8C': B.mix(a, dk, .55),
        '#C9D6EE': B.mix(a2, bg, .8), '#9CC8FF': B.mix(a2, '#ffffff', .55), '#7FC0FF': B.mix(a2, '#ffffff', .45), '#CDE3FF': B.mix(a2, '#ffffff', .78),
        'rgba(0,80,224,': f'rgba({_rgb(a)},', 'rgba(0,100,224,': f'rgba({_rgb(a)},',
        'rgba(0,130,251,': f'rgba({_rgb(a2)},', 'rgba(0,50,160,': f'rgba({_rgb(B.mix(a, dk, .4))},',
        'rgba(0,30,90,': f'rgba({_rgb(dk)},', 'rgba(0,30,110,': f'rgba({_rgb(dk)},', 'rgba(0,30,120,': f'rgba({_rgb(dk)},',
        'rgba(244,255,0,': f'rgba({_rgb(hi)},',
    })
    B.use_fonts([(f, fn, w, st) for f, fn, w, st, _ in K.FONTS])
    return K


def _font(fn):
    from PIL import ImageFont
    if fn not in K._FONT:
        K._FONT[fn] = ImageFont.truetype(B.font_file(fn), 100)
    return K._FONT[fn]


def scene(id_, start, dur, world, body, js, enter=None, enter_arg=None, extra_css=''):
    """K.scene + ganti warna tertanam + catat di B.SCENES. world: light/blue/dark/grid/cork."""
    os.makedirs(f'{B.ROOT}/compositions', exist_ok=True)
    K.scene(id_, start, dur, world, body, js, enter=enter, enter_arg=enter_arg, extra_css=extra_css)
    K.SCENES.pop()
    p = f'{B.ROOT}/compositions/{id_}.html'
    s = open(p).read()
    for k, v in REPL.items():
        s = s.replace(k, v)
    B.write_scene(id_, start, dur, s)


def ring_svg(id_, cx, cy, r, t, d=1.6):
    """cincin tipis bercahaya + 24 tick (S14 dunia gelap)."""
    tk = ''
    for k in range(24):
        a = k / 24 * 2 * math.pi
        r1, r2 = (r - 34, r - 6) if k % 6 == 0 else (r - 20, r - 6)
        tk += (f'<line x1="{cx + r1 * math.sin(a):.1f}" y1="{cy - r1 * math.cos(a):.1f}" x2="{cx + r2 * math.sin(a):.1f}" '
               f'y2="{cy - r2 * math.cos(a):.1f}" stroke="#fff" stroke-width="{5 if k % 6 == 0 else 3}" stroke-linecap="round" opacity=".85"/>')
    return (f'<svg class="glow" data-qc-ignore style="position:absolute;left:0;top:0" width="1080" height="1920">'
            f'<circle cx="{cx}" cy="{cy}" r="{r + 60}" fill="none" stroke="rgba(255,255,255,.10)" stroke-width="2"/>'
            f'<circle class="draw" data-t="{t}" data-d="{d}" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#fff" stroke-width="5" transform="rotate(-90 {cx} {cy})"/>'
            f'<g id="{id_}-tk">{tk}</g></svg>')


def demo(start=0.0):
    """2 adegan ±6 dtk: grid (judul gradien + foto abu-abu di catatan + panah) -> gelap (cincin + angka raksasa)."""
    use(DEMO_PAL)
    a, b = start, start + 3.1
    photo = B.duotone('assets/demo/s14/city_night.jpg', '#2a2a2a', '#f2f2f2')
    body = f"""
      <div class="cam" id="d14a-cam">
        {K.CHIP('GAYA S14', 80, 236, a + .1)}
        {K.SCR('kerja terus walau', 80, 300, 74, a + .3)}
        {K.BIG('kamu tidur', 80, 390, K.fit('kamu tidur', 900, 160), a + .55, cls='grad', hl=a + .9)}
        <div class="note" id="d14a-n" style="left:250px;top:700px;width:560px;height:520px;transform:rotate(-3deg);padding:18px">
          <img src="{photo}" alt="Jam weker (foto abu-abu)" style="display:block;width:524px;height:400px;object-fit:cover">
          <div style="position:absolute;left:-16px;top:-14px;width:150px;height:40px;background:{PAL['HI']};opacity:.8;transform:rotate(-8deg)"></div>
          <div class="u" style="left:24px;top:440px;font-weight:800;font-size:40px;color:{PAL['INK']};white-space:nowrap">jam 2 pagi?</div></div>
        {K.ARROW('d14a', 700, 560, 170, 150, ('M150 10 C 170 60, 120 110, 40 120', 'M64 96 L 36 122 L 70 136'), a + 1.2, PAL['ACC'])}
      </div>
      {K.star('d14a', 960, 250, 50, PAL['ACC2'], .8)}{K.star('d14a', 60, 1250, 40, PAL['ACC'], .6)}
"""
    js = K.FLYJS('#d14a-n', a + .4, rx=50, ry=0, y0=160, ry2=0, dur=2.4) + f"""
gsap.set("#d14a-cam", {{ transformOrigin: "540px 900px" }});
tl.to("#d14a-cam", {{ scale: 1.04, duration: 3.1, ease: "sine.inOut" }}, 0.05);
"""
    scene('d14a', a, 3.1, 'grid', body, js)

    cx, cy, r = 540, 900, 300
    hand = (f'<div id="d14b-hand" data-qc-ignore style="position:absolute;left:{cx - 16}px;top:{cy - r - 16}px;width:32px;height:32px;'
            f'border-radius:50%;background:{PAL["HI"]};box-shadow:0 0 24px {PAL["HI"]};transform-origin:16px {r + 16}px"></div>')
    body = f"""
      {ring_svg('d14b', cx, cy, r, b + .15, 1.4)}
      <div class="cam" id="d14b-cam">
        {K.CHIP('NONSTOP', 80, 236, b + .2, dark=True)}
        {K.BIG('Jalan', 80, 300, 150, b + .3, color='#fff')}
        {K.SCR('terus.', 520, 318, 130, b + .6, color=K.PAL['PILL'])}
        {hand}
        <div id="d14b-24" style="position:absolute;left:0;right:0;top:{cy - 150}px;text-align:center;font-family:'Inter Display';font-weight:900;font-size:330px;line-height:.86;letter-spacing:-.05em;color:#fff;text-shadow:0 0 60px rgba(0,130,251,.9)">24</div>
        <div class="t big" style="left:0;right:0;top:{cy + 140}px;text-align:center;font-size:70px;color:{PAL['HI']};letter-spacing:.18em">{K.MK('JAM', b + 1.3)}</div>
      </div>
      {K.star('d14b', 960, 230, 44, K.PAL['PILL'], .8)}{K.star('d14b', 60, 640, 34, '#fff', .6)}
"""
    js = f"""
gsap.set("#d14b-24", {{ autoAlpha: 0, scale: 1.6, filter: "blur(30px)" }});
tl.to("#d14b-24", {{ autoAlpha: 1, scale: 1, filter: "blur(0px)", duration: 0.7, ease: "power3.out" }}, L({b + .5}));
gsap.set("#d14b-hand", {{ autoAlpha: 0, rotation: 0 }});
tl.to("#d14b-hand", {{ autoAlpha: 1, duration: 0.2 }}, L({b + 1.2}));
tl.to("#d14b-hand", {{ rotation: 300, duration: 1.7, ease: "none" }}, L({b + 1.2}));
gsap.set("#d14b-cam", {{ transformOrigin: "540px 900px" }});
tl.to("#d14b-cam", {{ scale: 1.05, duration: 2.9, ease: "sine.inOut" }}, 0.05);
"""
    scene('d14b', b, 2.9, 'dark', body, js, enter='blur')
    return b + 2.9
