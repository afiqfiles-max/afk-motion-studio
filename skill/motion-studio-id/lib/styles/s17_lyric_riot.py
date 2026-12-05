"""S17 — Lyric kolase riot surreal, 4:3 1440x1080 (DISETUJUI Afiq v3, proyek lyric-riot 2026-12-03).

Grammar: tiap baris lirik = dunia baru tiap 3-6 dtk. Papan tulis bergaris di atas meja kayu + doodle kapur yang
tergambar + polaroid jatuh + film strip berjalan; dunia krem kertas dengan cincin ornamen berputar, emoji di dua
busur 3D, teriakan sans/serif tebal ber-stroke tinta, kartu foto dilempar. Kata lirik muncul PER KATA (pop dari
besar), emoji pengganti kata. KAMERA 3D SUNGGUHAN: lapisan .L di kedalaman z (skala kompensasi, framing diam =
desain 2D), rantai keyframe CAM + guncangan handheld SHAKE ber-seed, latar depan kabur (depth of field).
Overlay: cahaya bocor + prisma di pergantian dunia, vinyet, footer HUD kecil, flash masuk.

Palet = PERAN (dari BRIEF): CH dasar gelap · PAPER kapur/teks terang · ACC teriakan/garis merah · BOARD papan
· CREAM dunia kertas terang · INK tinta (stroke teks, ornamen di krem)
Font: Inter (500/700/900 sebagai "InterL"), Gloock (serif), Mrs Saint Delafield (script), Archivo Black, Special Elite.
Emoji: dirender dari font Noto Color Emoji sistem saat build (emoji('🔥') -> assets/gen/emoji-*.png).

Pakai di build/gen.py (4:3):
    from styles import _base as B, s17_lyric_riot as S
    B.init(__file__, w=1440, h=1080); S.use(dict(CH=..., PAPER=..., ACC=..., BOARD=..., CREAM=..., INK=...))
    body = S.LAYER('s1-Lb', 0, S.BOARD('s1', doodle)) + S.LAYER('s1-Lt', 40, S.LYR('s1-l1', 150, 230, [('Kita', 2.5), ('🏃', 3.0)]))
    S.scene('s1', 2.4, 4.2, body, js, bg=S.PAL['CH'], foot=('Band', 'Judul lagu', '2026'))
    B.index(total, bg=S.PAL['CH'], audio=[('lagu', 'assets/audio/lagu.wav', 0, total, 1)], motion_blur='off')
JS: waktu absolut (detik lagu). CAM("#sN-cam", [[t, durasi, {z, rotationX, rotationY, rotation, x, y}, ease], ...]),
SHAKE("#sN-cam", t0, t1, amp, seed, [[t, amp], ...]). Keadaan awal WAJIB tl.set(..., 0), bukan gsap.set
(worker render dingin membuang gsap.set di luar timeline; lessons lirik 2026-12-03).
"""
import hashlib
import os
import random

from . import _base as B

SIZE = (1440, 1080)
P3 = 1100
FONTS = [('Gloock', 'Gloock.ttf', 400, 'normal'), ('Mrs Saint Delafield', 'MrsSaintDelafield.ttf', 400, 'normal'),
         ('Archivo Black', 'ArchivoBlack.ttf', 400, 'normal'), ('Special Elite', 'SpecialElite-Regular.ttf', 400, 'normal'),
         ('InterL', 'Inter-Medium.otf', 500, 'normal'), ('InterL', 'Inter-Bold.otf', 700, 'normal'), ('InterL', 'Inter-Black.otf', 900, 'normal')]
DEMO_PAL = dict(CH='#0F1220', PAPER='#EAF0F7', ACC='#FF6B1A', BOARD='#1F3F6B', CREAM='#F1ECE2', INK='#141520')
PAL = dict(DEMO_PAL)
EMOJI_FONT = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
WOOD = 'assets/demo/s17/cardboard.jpg'
PAPER_TEX = 'assets/demo/s12/paper.jpg'


def use(pal=None):
    PAL.clear()
    PAL.update(DEMO_PAL)
    PAL.update(pal or {})
    PAL['CHALK'] = B.mix(PAL['BOARD'], '#ffffff', .55)
    B.use_fonts(FONTS)
    return PAL


def _rgb(h):
    return ','.join(str(int(h.lstrip('#')[i:i + 2], 16)) for i in (0, 2, 4))


def emoji(ch):
    """karakter emoji -> PNG 128 px (Noto Color Emoji), path relatif."""
    from PIL import Image, ImageDraw, ImageFont
    rel = f'assets/gen/emoji-{hashlib.sha1(ch.encode()).hexdigest()[:10]}.png'
    if not os.path.exists(f'{B.ROOT}/{rel}'):
        f = ImageFont.truetype(EMOJI_FONT, 109)
        im = Image.new('RGBA', (160, 160), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((10, 10), ch, font=f, embedded_color=True)
        im = im.crop(im.getbbox())
        os.makedirs(f'{B.ROOT}/assets/gen', exist_ok=True)
        im.save(f'{B.ROOT}/{rel}', optimize=True)
    return rel


def EMO(ch, x, y, s, id_, cls='em', t=None, rot=0):
    """emoji lepas: cls 'em pop float' = muncul di t lalu melayang; 'em fgm' = benda latar depan."""
    dt = f' data-t="{t}"' if t is not None else ''
    return f'<img id="{id_}" class="{cls}" src="{emoji(ch)}"{dt} data-rot="{rot}" style="left:{x}px;top:{y}px;width:{s}px" alt="">'


def LAYER(lid, z, inner, blur=0, extra=''):
    """lapisan kedalaman di dalam kamera 3D: z>0 dekat kamera, z<0 latar belakang. blur = depth of field (px)."""
    f = f'filter:blur({blur}px);' if blur else ''
    return f'<div id="{lid}" class="L" data-z="{z}" style="{f}{extra}">{inner}</div>'


def LYR(id_, x, y, words, size=76, extra=''):
    """baris lirik per kata. words = [(teks, t)] atau [(teks, t, 'serif'|'script'|warna-hex)]; teks emoji tunggal = gambar."""
    out = ''
    for w in words:
        txt, t = w[0], w[1]
        mod = w[2] if len(w) > 2 else ''
        if len(txt) <= 2 and not txt.isalnum():
            out += f'<img class="wem" data-t="{t}" src="{emoji(txt)}" alt="">'
            continue
        cls = 'w serifw' if mod == 'serif' else 'w scriptw' if mod == 'script' else 'w'
        st = f' style="color:{mod}"' if mod.startswith('#') else ''
        out += f'<span class="{cls}" data-t="{t}"{st}>{txt}</span> '
    return f'<div id="{id_}" class="lyr" style="left:{x}px;top:{y}px;font-size:{size}px;{extra}" data-motion-blur="off">{out}</div>'


def BOARD(sid, doodle_svg='', left=-130, top=-110):
    return f'<div id="{sid}-board" class="board" style="left:{left}px;top:{top}px" data-layout-ignore>{doodle_svg}</div>'


def DOODLE(sid, paths, w=1700, h=1300):
    """paths = [(d, t)] coretan kapur yang tergambar pada detik t (path 'circle:cx,cy,r' juga boleh)."""
    g = ''
    for d, t in paths:
        if d.startswith('circle:'):
            cx, cy, r = d[7:].split(',')
            g += f'<circle class="draw" data-t="{t}" cx="{cx}" cy="{cy}" r="{r}"/>'
        else:
            g += f'<path class="draw" data-t="{t}" d="{d}"/>'
    return (f'<svg id="{sid}-doodle" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="position:absolute;left:0;top:0" data-layout-ignore>'
            f'<g fill="none" stroke="{PAL["PAPER"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" opacity=".8">{g}</g></svg>')


def POLAROID(id_, img, left, top, w=260, h=326, alt=''):
    return (f'<div id="{id_}" class="polaroid" style="left:{left}px;top:{top}px;width:{w}px;height:{h}px" data-layout-allow-overlap data-qc-ignore>'
            f'<img src="{img}" style="width:{w - 32}px;height:{h - 72}px;object-fit:cover" alt="{alt}"><i class="tape" style="left:{w // 2 - 55}px;top:-18px;transform:rotate(-6deg)"></i></div>')


def FILMSTRIP(sid, imgs, top=812, n=14):
    fr = ''.join(f'<div class="fr"><img src="{imgs[i % len(imgs)]}" alt=""></div>' for i in range(n))
    return f'<div id="{sid}-strip" class="strip" style="top:{top}px" data-layout-ignore data-qc-ignore><div id="{sid}-reel" class="reel">{fr}</div></div>'


def DUST(sid, n=46, seed=17):
    r = random.Random(seed)
    d = ''
    for _ in range(n):
        s = r.randint(3, 9)
        d += f'<i class="dust" style="left:{r.randint(-100, 1540)}px;top:{r.randint(-80, 1160)}px;width:{s}px;height:{s}px;opacity:{r.uniform(.35, .8):.2f}"></i>'
    return f'<div id="{sid}-dust" data-layout-ignore data-qc-ignore>{d}</div>'


def ORNAMENT(sid, left, top, size=760):
    petals = ''.join(f'<path d="M0 -300 q22 -34 0 -62 q-22 28 0 62" transform="rotate({i * 10})" />' for i in range(36))
    dots = ''.join(f'<circle cx="0" cy="-268" r="5" transform="rotate({i * 6 + 3})"/>' for i in range(60))
    return (f'<svg id="{sid}-orn" width="{size}" height="{size}" viewBox="-380 -380 760 760" style="position:absolute;left:{left}px;top:{top}px" data-layout-ignore data-qc-ignore>'
            f'<g fill="none" stroke="{PAL["INK"]}" stroke-width="3" opacity=".55">{petals}</g><g fill="{PAL["INK"]}" opacity=".5">{dots}</g>'
            f'<ellipse cx="0" cy="0" rx="252" ry="252" fill="none" stroke="{PAL["INK"]}" stroke-width="2" opacity=".6"/></svg>')


def ORBIT(sid, chars, cx=720, cy=530, rx=600, ry_top=-400, ry_bot=330):
    """emoji di dua busur (atas/bawah) yang bergeser 8 derajat; kembalikan (html_atas, html_bawah) untuk 2 lapisan z."""
    import math
    top, bot = '', ''
    half = (len(chars) + 1) // 2
    for i, ch in enumerate(chars):
        up = i < half
        a0 = math.radians(60 + (i % half) * (60 / max(1, half - 1) if half > 1 else 0))
        a1 = a0 + math.radians(8 if up else -8)
        ry = ry_top if up else ry_bot
        x0, y0, x1, y1 = rx * math.cos(a0), ry * math.sin(a0), rx * math.cos(a1), ry * math.sin(a1)
        o = (f'<div class="ob" style="left:{x0 - 40:.0f}px;top:{y0 - 40:.0f}px" data-dx="{x1 - x0:.1f}" data-dy="{y1 - y0:.1f}">'
             f'<img id="{sid}-o{i}" class="obi" src="{emoji(ch)}" alt=""></div>')
        if up:
            top += o
        else:
            bot += o
    wrap = lambda s, k: f'<div id="{sid}-orbit{k}" class="orbit" style="left:{cx}px;top:{cy}px" data-layout-ignore>{s}</div>'
    return wrap(top, 'T'), wrap(bot, 'B')


def SHOUT(id_, words, top, size, color=None, left=0, width=1440):
    """teriakan sans 900 ber-stroke tinta, per kata. words = [(teks, t)]."""
    sp = ' '.join(f'<span class="sw" data-t="{t}">{w}</span>' for w, t in words)
    return (f'<div id="{id_}" class="shout" style="left:{left}px;top:{top}px;width:{width}px;text-align:center;font-size:{size}px;color:{color or PAL["ACC"]}" '
            f'data-motion-blur="off" data-layout-allow-overlap>{sp}</div>')


def CARD(id_, img, left, top, w, h, rot):
    return f'<div id="{id_}" class="card" style="left:{left}px;top:{top}px;transform:rotate({rot}deg)" data-qc-ignore><img src="{img}" style="width:{w}px;height:{h}px;object-fit:cover" alt=""></div>'


CSS = """
.SC{position:absolute;left:0;top:0;width:1440px;height:1080px;overflow:hidden;perspective:1100px;perspective-origin:50% 50%}
.SC .cam{position:absolute;left:0;top:0;width:1440px;height:1080px;transform-style:preserve-3d}
.SC .L{position:absolute;left:0;top:0;width:1440px;height:1080px}
.SC .em{position:absolute;height:auto}
.SC .board{position:absolute;width:1700px;height:1300px;box-shadow:0 40px 90px rgba(0,0,0,.7);
  background-image:linear-gradient(rgba(@CHALK_RGB@,.22) 2px,transparent 2px),linear-gradient(90deg,rgba(@CHALK_RGB@,.22) 2px,transparent 2px),
  linear-gradient(rgba(@CHALK_RGB@,.10) 1px,transparent 1px),linear-gradient(90deg,rgba(@CHALK_RGB@,.10) 1px,transparent 1px),
  radial-gradient(70% 60% at 50% 45%, @BOARD_HI@, @BOARD@ 70%, @BOARD_LO@);
  background-size:96px 96px,96px 96px,24px 24px,24px 24px,100% 100%}
.SC .dust{position:absolute;border-radius:50%;background:@PAPER@}
.SC .lyr{position:absolute;white-space:nowrap;font-family:InterL;font-weight:900;line-height:1.1;color:@PAPER@;display:flex;align-items:center;gap:18px;letter-spacing:-.01em}
.SC .lyr .w{display:inline-block}
.SC .serifw{font-family:Gloock;font-weight:400;letter-spacing:-.02em;color:@ACC@;font-size:1.95em;-webkit-text-stroke:5px @CH@;paint-order:stroke fill;text-shadow:0 6px 0 rgba(@CH_RGB@,.55)}
.SC .scriptw{font-family:"Mrs Saint Delafield";font-weight:400;font-size:1.6em;padding:0 20px}
.SC .wem{height:1.1em;width:auto;display:inline-block;margin:0 6px}
.SC .polaroid{position:absolute;background:#F4EFE4;padding:16px 16px 56px;box-shadow:0 18px 40px rgba(0,0,0,.45)}
.SC .tape{position:absolute;width:110px;height:34px;background:rgba(@PAPER_RGB@,.62);box-shadow:0 1px 2px rgba(0,0,0,.2)}
.SC .strip{position:absolute;left:-40px;width:1520px;height:190px;background:#0d0c0d;transform:rotate(-2deg);box-shadow:0 -6px 30px rgba(0,0,0,.5);overflow:hidden}
.SC .strip:before,.SC .strip:after{content:"";position:absolute;left:0;right:0;height:14px;background:repeating-linear-gradient(90deg,transparent 0 14px,@PAPER@ 14px 26px,transparent 26px 40px);opacity:.7}
.SC .strip:before{top:6px} .SC .strip:after{bottom:6px}
.SC .reel{position:absolute;left:0;top:25px;display:flex;gap:14px}
.SC .fr{width:220px;height:140px;overflow:hidden;flex:none;border-radius:3px}
.SC .fr img{width:220px;height:140px;object-fit:cover}
.SC .orbit{position:absolute;width:0;height:0}
.SC .ob{position:absolute;width:80px;height:80px} .SC .obi{width:80px;height:80px;object-fit:contain}
.SC .card{position:absolute;background:#fff;padding:12px;box-shadow:0 14px 30px rgba(0,0,0,.35)}
.SC .shout{position:absolute;white-space:nowrap;font-family:InterL;font-weight:900;letter-spacing:-.01em;line-height:1;-webkit-text-stroke:4px @INK@;paint-order:stroke fill}
.SC .shout .sw{display:inline-block;margin:0 .13em}
.SC .script{position:absolute;white-space:nowrap;font-family:"Mrs Saint Delafield";line-height:1.1;padding:0 40px}
.SC .leak{position:absolute;left:-300px;top:-200px;width:1100px;height:900px;z-index:55;mix-blend-mode:screen;pointer-events:none;opacity:0;
  background:radial-gradient(closest-side, rgba(255,140,60,.85), rgba(@ACC_RGB@,.45) 45%, transparent)}
.SC .prism{position:absolute;left:0;top:0;width:260px;height:1400px;z-index:56;mix-blend-mode:screen;opacity:0;filter:blur(18px);
  background:linear-gradient(90deg,rgba(255,0,80,0),rgba(255,60,60,.7),rgba(255,200,40,.7),rgba(60,255,120,.6),rgba(40,160,255,.7),rgba(170,60,255,.6),rgba(255,0,200,0))}
.SC .vig{position:absolute;inset:0;z-index:58;background:radial-gradient(80% 75% at 50% 50%, transparent 60%, rgba(0,0,0,.45))}
.SC .foot{position:absolute;left:44px;right:44px;top:1034px;display:flex;justify-content:space-between;font-family:InterL;font-weight:700;font-size:16px;color:rgba(@PAPER_RGB@,.78);z-index:60;letter-spacing:.02em}
.SC .foot.ink{color:rgba(@INK_RGB@,.92)}
.SC .flash{position:absolute;inset:0;background:#FFFDF8;z-index:70;opacity:0;visibility:hidden}
"""

PRELUDE = """
const S0 = %(start)s, DUR = %(dur)s;
const L = (t) => Math.max(0, t - S0);
const q = (s) => Array.from(document.querySelectorAll(".%(id)s " + s));
const tl = gsap.timeline({ paused: true });
function rng(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function CAM(sel, keys) { keys.forEach(([t, d, p, e]) => tl.to(sel, Object.assign({ duration: d, ease: e || "sine.inOut" }, p), L(t))); }
function SHAKE(sel, t0, t1, amp, seed, bursts) { const r = rng(seed); let t = t0; tl.set(sel, { xPercent: 0, yPercent: 0 }, 0);
  while (t < t1 - 0.02) { let a = amp, d = 0.11;
    (bursts || []).forEach(([bt, ba]) => { if (t >= bt - 0.02 && t < bt + 0.35) { a = Math.max(a, ba * (1 - (t - bt) / 0.35)); d = 0.045; } });
    d = Math.min(d, t1 - t);
    tl.to(sel, { xPercent: (r() * 2 - 1) * a, yPercent: (r() * 2 - 1) * a * 1.33, duration: d, ease: "sine.inOut" }, L(t)); t += d; } }
q(".L").forEach((l) => { const z = +l.dataset.z; tl.set(l, { z: z, scale: (%(p3)s - z) / %(p3)s, transformOrigin: "50% 50%" }, 0); });
q(".w, .sw").forEach((e) => { const t = +e.dataset.t; tl.set(e, { autoAlpha: 0 }, 0);
  tl.fromTo(e, { autoAlpha: 0, y: 26, scale: 1.25 }, { autoAlpha: 1, y: 0, scale: 1, duration: 0.2, ease: "power4.out", immediateRender: false }, L(t - 0.04)); });
q(".wem").forEach((e) => { const t = +e.dataset.t; tl.set(e, { autoAlpha: 0 }, 0);
  tl.fromTo(e, { autoAlpha: 0, scale: 0.3, rotation: -25 }, { autoAlpha: 1, scale: 1, rotation: 0, duration: 0.3, ease: "back.out(2.4)", immediateRender: false }, L(t - 0.02)); });
q(".em").forEach((e, i) => { const r = +e.dataset.rot || 0; tl.set(e, { rotation: r }, 0);
  if (e.classList.contains("pop")) { const t = +e.dataset.t; tl.set(e, { autoAlpha: 0 }, 0);
    tl.fromTo(e, { autoAlpha: 0, scale: 0.2 }, { autoAlpha: 1, scale: 1, duration: 0.32, ease: "back.out(2.2)", immediateRender: false }, L(t)); }
  if (e.classList.contains("float")) { const s = 0.9 + (i %% 5) * 0.17; const t0 = e.classList.contains("pop") ? L(+e.dataset.t) : 0;
    tl.to(e, { y: (i %% 2 ? -14 : 14), rotation: r + (i %% 2 ? 6 : -6), duration: 1.6 * s, ease: "sine.inOut", yoyo: true, repeat: Math.ceil((DUR - t0) / (1.6 * s)) }, t0); } });
q(".draw").forEach((p) => { const n = p.getTotalLength(); const t = +p.dataset.t;
  tl.set(p, { strokeDasharray: n, strokeDashoffset: n, autoAlpha: 0 }, 0); tl.set(p, { autoAlpha: 1 }, L(t));
  tl.to(p, { strokeDashoffset: 0, duration: Math.min(0.6, 0.15 + n / 2200), ease: "power2.out" }, L(t)); });
q(".ob").forEach((o) => tl.fromTo(o, { x: 0, y: 0 }, { x: +o.dataset.dx, y: +o.dataset.dy, duration: DUR, ease: "none" }, 0));
q(".obi").forEach((e, i) => { tl.fromTo(e, { rotation: -14 }, { rotation: 14, duration: 1.15, ease: "sine.inOut", yoyo: true, repeat: Math.ceil(DUR / 1.15), immediateRender: false }, 0);
  tl.set(e, { scale: 0 }, 0); tl.fromTo(e, { scale: 0 }, { scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }, 0.08 + i * 0.07); });
// cahaya bocor + prisma saat masuk (pergantian dunia)
if (document.querySelector(".%(id)s .leak")) {
  tl.fromTo(".%(id)s .leak", { autoAlpha: 0, x: -300 }, { autoAlpha: 0.85, x: 300, duration: 0.35, ease: "power2.out", immediateRender: false }, 0);
  tl.to(".%(id)s .leak", { autoAlpha: 0, x: 560, duration: 0.6, ease: "power2.in" }, 0.35);
  tl.fromTo(".%(id)s .prism", { autoAlpha: 0, x: 1200, rotation: 14 }, { autoAlpha: 0.75, x: 450, duration: 0.18, ease: "none", immediateRender: false }, 0.04);
  tl.to(".%(id)s .prism", { autoAlpha: 0, x: -300, duration: 0.2, ease: "none" }, 0.22); }
%(js)s
window.__timelines["%(id)s"] = tl;
"""


def scene(id_, start, dur, body, js, bg=None, extra_css='', foot=None, foot_ink=False, overlays=True):
    """satu dunia = satu komposisi 1440x1080. body berisi lapisan LAYER di dalam <div class="cam" id="<id>-cam">."""
    import re
    p = dict(PAL, CHALK_RGB=_rgb(PAL['CHALK']), CH_RGB=_rgb(PAL['CH']), PAPER_RGB=_rgb(PAL['PAPER']), ACC_RGB=_rgb(PAL['ACC']),
             INK_RGB=_rgb(PAL['INK']), BOARD_HI=B.mix(PAL['BOARD'], '#ffffff', .18), BOARD_LO=B.mix(PAL['BOARD'], '#000000', .45))
    css = B.tok(CSS, p).replace('.SC', '.' + id_) + B.tok(extra_css, p).replace('.SC', '.' + id_)
    ov = ''
    if overlays:
        ov = '<div class="leak" data-layout-ignore></div><div class="prism" data-layout-ignore></div><div class="vig" data-layout-ignore></div>'
    if foot:
        ov += f'<div class="foot{" ink" if foot_ink else ""}" data-motion-blur="off" data-qc-ignore>' + ''.join(f'<span>{s}</span>' for s in foot) + '</div>'
    hid = []
    for m in re.finditer(r'tl\.set\("([^"]+)",\s*\{[^}]*autoAlpha:\s*0[,\s}][^)]*\),?\s*0\)', js):
        hid += [x.strip() for x in m.group(1).split(',')]
    css += ''.join(f'\n{h}{{opacity:0;visibility:hidden}}' for h in hid if h.startswith('#'))
    html = f"""<template>
  <style>
{css}
  </style>
  <div id="root" data-composition-id="{id_}" data-width="1440" data-height="1080">
    <div class="{id_}" style="background:{bg or PAL['CH']}">
      <div class="cam" id="{id_}-cam">
{body}
      </div>
      {ov}
    </div>
  </div>
  <script>
    (function () {{
{B.fmt(PRELUDE.replace('%%', '%'), start=start, id=id_, dur=dur, p3=P3, js=js)}
    }})();
  </script>
</template>
"""
    B.write_scene(id_, start, dur, html)


# ---------------------------------------------------------------- demo
def demo(start=0.0):
    """2 dunia ±6 dtk: papan kapur 3D di meja kayu (lirik per kata + polaroid + film strip) -> krem ornamen (teriakan + orbit emoji)."""
    use(DEMO_PAL)
    a, b = start, start + 3.3
    P = PAL
    wood = B.duotone(WOOD, B.mix(P['CH'], '#000000', .3), B.mix(P['BOARD'], P['ACC'], .35))
    ph = [B.duotone(f'assets/demo/s17/{n}.jpg', P['CH'], P['CREAM']) for n in ('audience', 'guitar', 'vinyl')]
    doodle = DOODLE('d17a', [('circle:1190,840,34', a + .2), ('M1185 876 L1160 990 M1172 920 L1240 950 L1270 905 M1172 920 L1110 905 L1085 950 M1160 990 L1215 1040 L1260 1110 M1160 990 L1110 1060 L1050 1070', a + .3),
                             ('M300 980 c40 -60 120 -60 140 0 s-80 120 -160 40 s40 -200 200 -150 s200 180 40 260 s-320 -40 -260 -260', a + .6),
                             ('M560 160 q160 -80 300 30 M840 150 l24 44 l-50 6', a + 1.1), ('M1450 250 l40 120 M1490 250 l-40 120 M1430 300 l80 20', a + 1.4)])
    body = (LAYER('d17a-Lwood', -460, f'<img src="{wood}" style="position:absolute;left:-760px;top:-560px;width:2960px;height:2200px;object-fit:cover" alt="">'
                  '<div style="position:absolute;left:-760px;top:-560px;width:2960px;height:2200px;background:radial-gradient(50% 50% at 50% 50%,transparent 40%,rgba(0,0,0,.75))"></div>')
            + LAYER('d17a-Lboard', 0, BOARD('d17a', doodle))
            + LAYER('d17a-Ldust', 260, DUST('d17a'), blur=1.5)
            + LAYER('d17a-Lstrip', 70, FILMSTRIP('d17a', ph + [B.duotone(f'assets/demo/s17/{n}.jpg', P['CH'], P['CREAM']) for n in ('band', 'guitar_girl', 'singer')] + ph))
            + LAYER('d17a-Ltext', 40, LYR('d17a-l1', 150, 230, [('Hari', a + .15), ('ini', a + .4), ('🏃', a + .7), ('kita', a + .9)])
                    + LYR('d17a-l2', 150, 370, [('terus', a + 1.4), ('🔥', a + 1.8), ('NYALA', a + 1.8, 'serif')]))
            + LAYER('d17a-Lpol', 120, POLAROID('d17a-pol', ph[0], 1110, 40))
            + LAYER('d17a-Lem', 200, EMO('👀', 600, 150, 92, 'd17a-e1', 'em pop float', t=a + .5) + EMO('🌻', 1290, 520, 90, 'd17a-e2', 'em pop float', t=a + .8, rot=10))
            + LAYER('d17a-Lfg', 560, EMO('🌻', -90, 900, 300, 'd17a-f1', 'em fgm') + EMO('🌹', 1180, -60, 260, 'd17a-f2', 'em fgm', rot=-30), blur=10))
    js = f"""
tl.fromTo("#d17a-board", {{x:40, y:0}}, {{x:-70, y:-20, duration:3.3, ease:"sine.inOut"}}, 0);
tl.fromTo("#d17a-reel", {{x:0}}, {{x:-560, duration:3.3, ease:"none"}}, 0);
tl.fromTo("#d17a-dust", {{x:0, y:0}}, {{x:-90, y:-140, duration:3.3, ease:"none"}}, 0);
tl.fromTo(["#d17a-f1", "#d17a-f2"], {{x:0, y:0}}, {{x:-160, y:40, duration:3.3, ease:"none"}}, 0);
tl.set("#d17a-pol", {{y:-520, rotation:-18, autoAlpha:0}}, 0);
tl.fromTo("#d17a-pol", {{y:-520, rotation:-18, autoAlpha:1}}, {{y:0, rotation:7, autoAlpha:1, duration:0.7, ease:"back.out(1.4)", immediateRender:false}}, L({a + .1}));
tl.set("#d17a-cam", {{transformOrigin:"50% 45%", z:380, rotationX:30, rotationY:-18, rotation:-10, x:380, y:230}}, 0);
CAM("#d17a-cam", [
  [{a}, 0.9, {{z:200, rotationX:24, rotationY:-10, rotation:-6, x:80, y:20}}, "power2.inOut"],
  [{a + .9}, 0.85, {{z:140, rotationX:14, rotationY:8, rotation:-2, x:-40, y:0}}],
  [{a + 1.75}, 0.15, {{z:290, rotation:4}}, "power4.out"],
  [{a + 1.9}, 1.05, {{z:-120, rotationX:34, rotationY:-8, rotation:4, x:-20, y:30}}],
  [{a + 2.95}, 0.3, {{z:60, rotationY:-42, rotationX:20, x:-380}}, "power3.in"],
]);
SHAKE("#d17a-cam", {a}, {a + 3.25}, 0.15, 17, [[{a + .7}, 0.5], [{a + 1.8}, 0.9]]);
"""
    scene('d17a', a, 3.3, body, js, bg=B.mix(P['CH'], '#000000', .3), foot=('Band', 'Judul Lagu · Album', '©2026'))

    orbT, orbB = ORBIT('d17b', ['🔥', '📣', '🚨', '💸', '👀', '🌹'])
    body = (LAYER('d17b-Lpaper', -420, f'<div style="position:absolute;left:-400px;top:-300px;width:2240px;height:1680px;background:{P["CREAM"]}"></div>'
                  f'<img src="{PAPER_TEX}" style="position:absolute;left:-400px;top:-300px;width:2240px;height:1680px;object-fit:cover;opacity:.5;mix-blend-mode:multiply" alt="">')
            + LAYER('d17b-Lorn', -170, ORNAMENT('d17b', 340, 150))
            + LAYER('d17b-LorbB', -90, orbB)
            + LAYER('d17b-Lc2', 90, CARD('d17b-c2', ph[1], 1040, 620, 220, 170, 9))
            + LAYER('d17b-LorbT', 170, orbT)
            + LAYER('d17b-Lc1', 210, CARD('d17b-c1', ph[2], 130, 104, 196, 176, -8))
            + LAYER('d17b-Ltext', 150, SHOUT('d17b-h1', [('JANGAN', b + .2), ('BERHENTI', b + .5)], 330, 110)
                    + f'<div id="d17b-sub" class="script" style="left:560px;top:470px;font-size:130px;color:{P["INK"]};transform:rotate(-4deg)" data-motion-blur="off">sekarang</div>'))
    js = f"""
tl.fromTo("#d17b-orn", {{rotation:0}}, {{rotation:30, duration:2.7, ease:"none"}}, 0);
tl.set(["#d17b-c1", "#d17b-c2", "#d17b-sub"], {{autoAlpha:0}}, 0);
tl.fromTo("#d17b-c1", {{x:-90, y:-30, scale:1.25, rotation:-30, autoAlpha:0}}, {{x:0, y:0, scale:1, rotation:-8, autoAlpha:1, duration:0.4, ease:"back.out(1.3)", immediateRender:false}}, L({b + .9}));
tl.fromTo("#d17b-c2", {{x:90, y:30, scale:1.25, rotation:30, autoAlpha:0}}, {{x:0, y:0, scale:1, rotation:9, autoAlpha:1, duration:0.4, ease:"back.out(1.3)", immediateRender:false}}, L({b + 1.1}));
tl.fromTo("#d17b-sub", {{autoAlpha:0, scale:1.4}}, {{autoAlpha:1, scale:1, duration:0.18, ease:"power4.out", immediateRender:false}}, L({b + 1.3}));
tl.set("#d17b-cam", {{transformOrigin:"50% 48%", z:-520, rotationY:-26, rotationX:12, rotation:-9}}, 0);
CAM("#d17b-cam", [
  [{b}, 0.5, {{z:0, rotationY:-8, rotationX:4, rotation:0}}, "power3.out"],
  [{b + .5}, 0.14, {{z:100, rotationY:-4, rotation:-1.5}}, "power4.out"],
  [{b + .64}, 1.2, {{z:80, rotationY:12, rotationX:4, rotation:1.5, x:-20}}],
  [{b + 1.84}, 0.14, {{z:170, rotationY:-8, rotationX:-4, rotation:2.5}}, "power4.out"],
  [{b + 1.98}, 0.7, {{z:150, rotationY:-14, rotation:1}}],
]);
SHAKE("#d17b-cam", {b}, {b + 2.7}, 0.12, 57, [[{b + .5}, 0.6], [{b + 1.84}, 0.9]]);
"""
    scene('d17b', b, 2.7, body, js, bg=P['CREAM'], foot=('Band', 'Judul Lagu · Album', '©2026'), foot_ink=True)
    return b + 2.7
