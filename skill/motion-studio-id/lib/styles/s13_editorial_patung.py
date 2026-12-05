"""S13 — Editorial patung + dunia gelap glow (DISETUJUI Afiq, proyek patung-glow 2026-11-29).

Grammar: pembuka poster terang (patung klasik cutout, judul serif Playfair 900 di dalam kotak seleksi putus-putus
+ 4 pegangan, kursor panah mengeklik, daun blur di lapisan depan, chrome teks vertikal + tanda sudut, barcode +
tanggal, busur garis tipis) -> dunia gelap (orb blur, grid tipis, kartu 3D miring, pil label, kartu kaca) ->
penutup sans raksasa di debu film stop-motion. Teks ketik per huruf (mono eyebrow, Playfair italic).

Palet = PERAN (dari BRIEF):
  PAPER latar terang · INK teks utama di terang · INK2 teks kedua/chrome/pil gelap · ACC warna utama (seleksi aktif,
  gradien, pil CTA) · ACC2 ujung terang gradien/glow · DEEP dasar dunia gelap · ALERT peringatan (coret, limit)
Font: Playfair Display 900 + Playfair Display Italic 500, Inter Display 900, Inter 600-800, JetBrains Mono.
Aset: patung = cutout netral abu-abu (tidak diwarnai); daun = siluet diwarnai palet + blur saat build (B.tint).

Pakai di build/gen.py:
    from styles import _base as B, s13_editorial_patung as S
    B.init(__file__); S.use(dict(PAPER=..., INK=..., INK2=..., ACC=..., ACC2=..., DEEP=..., ALERT=...))
    body = S.chrome('s0', False, 'BRAND · DES 2026', 'CATATAN') + S.SEL('s0-sel', x, y, w, h, S.PAL['INK2']) + ...
    S.scene('s0', 0, 7.2, 'light', body, js, cam=(1.0, 1.06, 0, -10))   # dunia: light | dark | acc | dust
    B.index(total, bg=S.PAL['DEEP'], audio=[...])
JS adegan: L(t), q(), cur(sel, [[t, x, y, klik?], ...]), drift; kelas .mi .ch .pill .sel .strike .lf otomatis.
"""
import os
import random

import motion_kit as K
from PIL import ImageFont

from . import _base as B

FONTS = [('Inter', 'Inter-SemiBold.otf', 600, 'normal'), ('Inter', 'Inter-Bold.otf', 700, 'normal'),
         ('Inter', 'Inter-ExtraBold.otf', 800, 'normal'), ('Inter Display', 'InterDisplay-Black.otf', 900, 'normal'),
         ('Playfair Display', 'PlayfairDisplay-VF.ttf', '400 900', 'normal'),
         ('Playfair Display Italic', 'PlayfairDisplay-Italic-VF.ttf', '400 900', 'italic'),
         ('JetBrains Mono', 'JetBrainsMono-VF.ttf', '100 800', 'normal')]
DEMO_PAL = dict(PAPER='#F6F1E7', INK='#1D1612', INK2='#4A2418', ACC='#C2410C', ACC2='#F59E0B', DEEP='#120806', ALERT='#DC2626')
PAL = dict(DEMO_PAL)
THINKER = 'assets/demo/s13/thinker.png'
LEAF = 'assets/demo/s13/leaf_mask.png'
_LEAF = {}
_FV = {}


def use(pal=None, leaf=None):
    PAL.clear()
    PAL.update(DEMO_PAL)
    PAL.update(pal or {})
    PAL['GRAD'] = f'linear-gradient(100deg,{B.mix(PAL["ACC"], PAL["DEEP"], .2)} 0%,{PAL["ACC"]} 50%,{PAL["ACC2"]} 100%)'
    for k in ('INK', 'INK2', 'ACC', 'ACC2', 'DEEP', 'PAPER'):
        PAL[k + '_RGB'] = ','.join(str(int(PAL[k].lstrip('#')[i:i + 2], 16)) for i in (0, 2, 4))
    global LEAF
    LEAF = leaf or LEAF
    _LEAF.clear()
    ORN_N.clear()
    B.use_fonts(FONTS)
    return PAL


def pf_w(text, size, italic=False, wght=900):
    """lebar teks Playfair (VF diatur ke wght) dalam px."""
    k = (italic, wght)
    if k not in _FV:
        f = ImageFont.truetype(B.font_file('PlayfairDisplay-Italic-VF.ttf' if italic else 'PlayfairDisplay-VF.ttf'), 100)
        f.set_variation_by_axes([wght])
        _FV[k] = f
    return _FV[k].getlength(text) / 100 * size


def pf_fit(text, max_w, hi):
    return min(hi, int(max_w / pf_w(text, 1)))


# ---------------------------------------------------------------- teks
def TYPE(text, t0, per=0.035):
    out, i = [], 0
    for w in text.split(' '):
        out.append('<span style="white-space:nowrap">' + ''.join(
            f'<b class="ch" data-t="{round(t0 + (i + k) * per, 3)}">{c}</b>' for k, c in enumerate(w)) + '</span>')
        i += len(w) + 1
    return ' '.join(out)


def MK(html, t, style=''):
    return f'<span class="mk" style="{style}"><span class="mi" data-t="{t}">{html}</span></span>'


# ---------------------------------------------------------------- ornamen
ORN_N = {}


def ORN(sid, x, y, w, h, html, style='', drift=10, cls=''):
    k = ORN_N.get(sid, 0)
    ORN_N[sid] = k + 1
    return (f'<div class="orn {cls}" id="{sid}-o{k}" data-qc-ignore data-layout-ignore data-amp="{drift}" '
            f'style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{html}</div>')


def leaf(sid, x, y, w, rot, kind='light', op=1, drift=26, flip=False):
    """daun blur lapisan depan. kind light = warna INK2, dark = campuran ACC/DEEP (di dunia gelap)."""
    if kind not in _LEAF:
        col = PAL['INK2'] if kind == 'light' else B.mix(PAL['ACC'], PAL['DEEP'], .45)
        _LEAF[kind] = B.tint(LEAF, col, blur=14)
    fl = 'scaleX(-1) ' if flip else ''
    return ORN(sid, x, y, w, int(w * 1.02), f'<img src="{_LEAF[kind]}" alt="" style="width:100%;height:100%;transform:{fl}rotate({rot}deg);opacity:{op}">',
               drift=drift, cls='lf')


def orb(sid, x, y, d, c1, op=1, drift=30):
    return ORN(sid, x, y, d, d, f'<div style="width:100%;height:100%;border-radius:50%;background:radial-gradient(closest-side,{c1} 0%,{c1}cc 35%,rgba(0,0,0,0) 100%);opacity:{op}"></div>', drift=drift)


def chrome(sid, dark, left='EDISI · 2026', right='CATATAN · RUANG EKSPERIMEN'):
    """teks vertikal di dua tepi + 4 tanda sudut (bingkai editorial)."""
    c = 'rgba(255,255,255,.55)' if dark else f'rgba({PAL["INK2_RGB"]},.55)'
    v = "font-family:'JetBrains Mono';font-weight:600;font-size:17px;letter-spacing:.22em;color:" + c + ';white-space:nowrap;'
    out = ORN(sid, 18, 760, 24, 520, f'<div style="{v}transform:rotate(-90deg) translate(-250px,0);transform-origin:0 0;position:absolute;left:0;top:260px">{left}</div>', drift=0)
    out += ORN(sid, 1040, 700, 24, 520, f'<div style="{v}transform:rotate(90deg);transform-origin:0 0;position:absolute;left:22px;top:0">{right}</div>', drift=0)
    for (x, y, r) in [(60, 214, 0), (996, 214, 90), (60, 1404, 270), (996, 1404, 180)]:
        out += ORN(sid, x, y, 24, 24, f'<div style="width:24px;height:24px;border-left:2px solid {c};border-top:2px solid {c};transform:rotate({r}deg)"></div>', drift=0)
    return out


def barcode(sid, x, y, label, dark=False):
    c = '#fff' if dark else PAL['INK2']
    bars = ''.join(f'<i style="display:inline-block;width:{w}px;height:34px;background:{c};margin-right:{g}px"></i>'
                   for w, g in [(3, 2), (1, 3), (4, 1), (2, 2), (1, 4), (3, 1), (1, 2), (2, 3), (4, 2), (1, 1), (2, 3), (3, 2), (1, 2), (2, 1), (4, 3), (1, 2), (3, 1), (2, 2)])
    return ORN(sid, x, y, 150, 64, f'<div style="line-height:0">{bars}</div><div style="font-family:\'JetBrains Mono\';font-weight:600;font-size:14px;letter-spacing:.2em;color:{c};margin-top:6px;opacity:.8">{label}</div>', drift=0)


def SEL(sid, x, y, w, h, color, t_in=None, dashed=True, cls=''):
    """kotak seleksi putus-putus + 4 pegangan (jangkar visual)."""
    st = 'dashed' if dashed else 'solid'
    hd = ''.join(f'<i style="position:absolute;{p};width:14px;height:14px;background:#fff;border:2px solid {color}"></i>'
                 for p in ['left:-8px;top:-8px', 'right:-8px;top:-8px', 'left:-8px;bottom:-8px', 'right:-8px;bottom:-8px'])
    ta = f' data-t="{t_in}"' if t_in is not None else ''
    return f'<div class="sel {cls}" id="{sid}" data-qc-ignore{ta} style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border:3px {st} {color}">{hd}</div>'


CURSOR = '<svg viewBox="0 0 40 48" width="100%" height="100%"><path d="M3 2 L3 38 L13 29 L20 45 L27 42 L20 27 L34 27 Z" fill="currentColor" stroke="#fff" stroke-width="2.6" stroke-linejoin="round"/></svg>'


def cursor(sid, color):
    return f'<div class="cur" id="{sid}" data-qc-ignore style="color:{color}">{CURSOR}</div>'


def dust_frames(n=3, seed=7):
    """debu film (bintik + goresan putih) n frame PNG transparan, dibuat sekali di assets/gen."""
    from PIL import Image, ImageDraw
    out = []
    for k in range(n):
        rel = f'assets/gen/s13-dust{seed}-{k}.png'
        out.append(rel)
        if os.path.exists(f'{B.ROOT}/{rel}'):
            continue
        r = random.Random(seed * 100 + k)
        im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        for _ in range(160):
            x, y, s = r.uniform(0, 1080), r.uniform(0, 1920), r.choice((1, 1, 2, 2, 3, 4))
            d.ellipse((x, y, x + s, y + s), fill=(255, 255, 255, r.randint(60, 200)))
        for _ in range(5):
            x, y = r.uniform(0, 1080), r.uniform(0, 1920)
            d.line((x, y, x + r.uniform(-30, 30), y + r.uniform(40, 160)), fill=(255, 255, 255, r.randint(50, 120)), width=1)
        os.makedirs(f'{B.ROOT}/assets/gen', exist_ok=True)
        im.save(f'{B.ROOT}/{rel}', optimize=True)
    return out


# ---------------------------------------------------------------- CSS + dunia
CSS = """
.SC, .SC .rv, .SC .bg, .SC .cam { position:absolute; left:0; top:0; width:1080px; height:1920px; }
.SC { overflow:hidden; font-family: Inter, sans-serif; color:@INK@; }
.SC .orn { position:absolute; }
.SC .mk { display:inline-block; overflow:hidden; padding:.12em .06em .2em; margin:-.12em -.06em -.2em; vertical-align:top; }
.SC .mi { display:inline-block; }
.SC .ch { display:inline-block; font-weight:inherit; }
.SC .t { position:absolute; white-space:nowrap; z-index:12; }
.SC .pill { z-index:13; }
.SC .pf { font-family:'Playfair Display', serif; font-weight:900; letter-spacing:-.01em; line-height:.92; font-variant-numeric: lining-nums; }
.SC .pfi { font-family:'Playfair Display Italic', serif; font-style:italic; font-weight:500; line-height:1.05; font-variant-numeric: lining-nums; }
.SC .big { font-family:'Inter Display', Inter, sans-serif; font-weight:900; letter-spacing:-.035em; line-height:.9; }
.SC .mono { font-family:'JetBrains Mono', monospace; font-weight:600; letter-spacing:.18em; }
.SC .grad { background:@GRAD@; -webkit-background-clip:text; background-clip:text; color:transparent; }
.SC .gradw { background:linear-gradient(180deg,#FFFFFF 10%,color-mix(in srgb,@ACC2@ 55%,#fff) 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.SC .sel { position:absolute; z-index:20; }
.SC .cur { position:absolute; left:0; top:0; width:58px; height:70px; z-index:40; filter: drop-shadow(0 8px 14px rgba(@DEEP_RGB@,.35)); }
.SC .pill { position:absolute; display:inline-block; white-space:nowrap; border-radius:999px; font-weight:800; letter-spacing:.06em; }
.SC .pill.nv { background:@INK2@; color:#fff; box-shadow: inset 0 0 0 3px rgba(255,255,255,.85), 0 14px 30px rgba(@DEEP_RGB@,.35); }
.SC .pill.bl { background:linear-gradient(100deg,@ACC@,@ACC2@); color:#fff; box-shadow: inset 0 0 0 3px rgba(255,255,255,.9), 0 16px 34px rgba(@ACC_RGB@,.45); }
.SC .pill.dsh { background:rgba(255,255,255,.06); color:#fff; border:2px dashed rgba(255,255,255,.8); }
.SC .pill.ink { background:@INK@; color:#fff; }
.SC .glass { position:absolute; border-radius:36px; background:linear-gradient(160deg,rgba(255,255,255,.16),rgba(255,255,255,.05)); border:1.5px solid rgba(255,255,255,.28); box-shadow: 0 30px 60px rgba(0,0,0,.45), inset 0 1px 0 rgba(255,255,255,.35); }
.SC .lf img { display:block; }
.SC .grid { position:absolute; background-image: linear-gradient(rgba(@INK2_RGB@,.07) 1.5px, transparent 1.5px), linear-gradient(90deg, rgba(@INK2_RGB@,.07) 1.5px, transparent 1.5px); background-size: 54px 54px; }
.SC .gridd { position:absolute; background-image: linear-gradient(rgba(255,255,255,.05) 1.5px, transparent 1.5px), linear-gradient(90deg, rgba(255,255,255,.05) 1.5px, transparent 1.5px); background-size: 54px 54px; }
.SC img.cut { position:absolute; display:block; }
.SC .strike { position:absolute; height:8px; border-radius:4px; transform-origin:0 50%; }
"""

EXTRA_JS = """
q(".sel").forEach((e) => { if (!e.dataset.t) return; const t = +e.dataset.t; gsap.set(e, { autoAlpha: 0, scale: 1.08 }); tl.to(e, { autoAlpha: 1, scale: 1, duration: 0.22, ease: "power3.out" }, L(t)); });
q(".pill").forEach((c) => { const m = c.querySelector(".mi, .ch"); if (!m) return; const t = +m.dataset.t;
  gsap.set(c, { autoAlpha: 0, scale: 0.85 }); tl.to(c, { autoAlpha: 1, scale: 1, duration: 0.3, ease: "back.out(1.5)" }, L(t - 0.12)); });
q(".strike").forEach((e) => { const t = +e.dataset.t; gsap.set(e, { scaleX: 0 }); tl.to(e, { scaleX: 1, duration: 0.3, ease: "power3.inOut" }, L(t)); });
q(".lf").forEach((e, i) => tl.fromTo(e, { rotation: -3 }, { rotation: 4, duration: %(dur)s, ease: "sine.inOut", immediateRender: false }, 0));
function cur(sel, pts) {
  gsap.set(sel, { x: pts[0][1], y: pts[0][2], autoAlpha: 0 });
  tl.to(sel, { autoAlpha: 1, duration: 0.15 }, L(pts[0][0]));
  for (let i = 1; i < pts.length; i++) {
    const [t, x, y, c] = pts[i]; const t0 = pts[i - 1][0] + (pts[i - 1][3] ? 0.18 : 0.02); const d = Math.max(0.2, t - t0);
    tl.to(sel, { x, duration: d, ease: "power2.inOut" }, L(t0));
    tl.to(sel, { y, duration: d, ease: "power3.inOut" }, L(t0));
    if (c) { tl.to(sel, { scale: 0.82, duration: 0.07, ease: "power2.in" }, L(t)); tl.to(sel, { scale: 1, duration: 0.16, ease: "power2.out" }, L(t + 0.07)); }
  }
}
"""


def worlds():
    a, a2, d, p = PAL['ACC'], PAL['ACC2'], PAL['DEEP'], PAL['PAPER']
    soft, soft2 = B.mix(a2, '#ffffff', .72), B.mix(a2, '#ffffff', .86)
    rgb = lambda h: ','.join(str(int(h.lstrip('#')[i:i + 2], 16)) for i in (0, 2, 4))
    g1, g2 = B.mix(a, d, .35), B.mix(a, d, .5)
    return {
        'light': (f'radial-gradient(ellipse 120% 50% at 50% 108%, {soft} 0%, rgba({rgb(soft)},0) 70%), radial-gradient(ellipse 80% 40% at 85% 6%, {soft2} 0%, rgba({rgb(soft2)},0) 70%), '
                  f'linear-gradient(180deg,{B.mix(p, soft2, .5)} 0%,{p} 60%,{B.mix(p, soft, .4)} 100%)', ''),
        'dark': (f'radial-gradient(ellipse 85% 45% at 70% 30%, {g1} 0%, rgba({rgb(g1)},0) 70%), radial-gradient(ellipse 90% 40% at 20% 100%, {g2} 0%, rgba({rgb(g2)},0) 72%), '
                 f'linear-gradient(180deg,{B.mix(d, "#000000", .3)} 0%,{d} 55%,{B.mix(d, "#000000", .5)} 100%)', 'dk'),
        'acc': (f'radial-gradient(ellipse 90% 55% at 50% 36%, {B.mix(a2, "#ffffff", .1)} 0%, {a} 52%, {B.mix(a, d, .3)} 100%)', 'dk'),
        'dust': (f'radial-gradient(ellipse 90% 50% at 60% 92%, {g1} 0%, rgba({rgb(g1)},0) 70%), radial-gradient(ellipse 70% 40% at 10% 10%, {g2} 0%, rgba({rgb(g2)},0) 70%), {B.mix(d, "#000000", .6)}', 'dk'),
    }


def enter_js(id_, kind, arg=None):
    rv = f'"#{id_}-rv"'
    if kind == 'orbwipe':  # lingkaran membesar dari satu titik (biasanya kanan atas)
        x, y = arg
        return (f'gsap.set({rv}, {{ clipPath: "circle(0% at {x}px {y}px)" }});\n'
                f'tl.to({rv}, {{ clipPath: "circle(170% at {x}px {y}px)", duration: 0.7, ease: "power2.inOut" }}, 0.01);\n')
    if kind == 'zoomin':
        return (f'gsap.set({rv}, {{ scale: 0.55, autoAlpha: 0, borderRadius: 60 }});\n'
                f'tl.to({rv}, {{ autoAlpha: 1, duration: 0.12 }}, 0.01);\n'
                f'tl.to({rv}, {{ scale: 1, duration: 0.5, ease: "power3.inOut" }}, 0.01);\n')
    if kind == 'portal':
        return (f'gsap.set({rv}, {{ scale: 3.2, autoAlpha: 0 }});\n'
                f'tl.to({rv}, {{ autoAlpha: 1, duration: 0.1 }}, 0.01);\n'
                f'tl.to({rv}, {{ scale: 1, duration: 0.55, ease: "power3.out" }}, 0.01);\n')
    if kind == 'split':
        return (f'gsap.set({rv}, {{ clipPath: "inset(50% 0% 50% 0%)" }});\n'
                f'tl.to({rv}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.5, ease: "power3.inOut" }}, 0.01);\n')
    return K.enter_js(id_, kind, arg)


def scene(id_, start, dur, world, body, js, enter=None, enter_arg=None, extra_css='', cam=None):
    """cam = (skala awal, skala akhir, x akhir, y akhir) dorongan kamera sepanjang adegan."""
    import re
    bg, wcls = worlds()[world]
    css = B.tok(CSS, PAL).replace('.SC', '.' + id_) + B.tok(extra_css, PAL).replace('.SC', '.' + id_)
    js = js + B.fmt(EXTRA_JS, dur=dur)
    if cam:
        s0, s1, x1, y1 = cam
        js += (f'gsap.set("#{id_}-cam", {{ scale: {s0}, transformOrigin: "50% 45%" }});\n'
               f'tl.to("#{id_}-cam", {{ scale: {s1}, x: {x1}, y: {y1}, duration: {round(dur - 0.5, 2)}, ease: "sine.inOut" }}, 0.01);\n')
    hid = []
    for m in re.finditer(r'gsap\.set\("([^"]+)",\s*\{[^}]*autoAlpha:\s*0[,\s}]', js):
        hid += [x.strip() for x in m.group(1).split(',')]
    css += ''.join(f'\n{h}{{opacity:0;visibility:hidden}}' for h in hid if h.startswith('#'))
    html = f"""<template>
  <style>
{css}
  </style>
  <div id="root" data-composition-id="{id_}" data-width="1080" data-height="1920">
    <div class="{id_} {wcls}">
      <div class="rv" id="{id_}-rv">
        <div class="bg" style="background:{bg}"></div>
        <div class="cam" id="{id_}-cam">
{body}
        </div>
      </div>
    </div>
  </div>
  <script>
    (function () {{
{B.fmt(K.PRELUDE, start=start, id=id_, dur=dur, js=enter_js(id_, enter, enter_arg) + js)}
    }})();
  </script>
</template>
"""
    B.write_scene(id_, start, dur, html)


# ---------------------------------------------------------------- demo
def demo(start=0.0):
    """2 adegan ±6 dtk: poster terang (patung + judul serif terseleksi + kursor + daun) -> debu gelap (sans raksasa + pil)."""
    use(DEMO_PAL)
    a, b = start, start + 3.2
    P = PAL
    sid = 'd13a'
    word = 'RAGU?'
    rs = pf_fit(word, 600, 230)
    rw = int(pf_w(word, rs))
    rx = (1080 - rw) // 2
    body = '<div class="grid" style="left:150px;top:640px;width:780px;height:660px"></div>\n'
    body += ORN(sid, 0, 0, 1080, 1920, f'<svg width="1080" height="1920"><path id="{sid}-arc" d="M -60 760 C 300 300, 760 260, 1160 520" fill="none" stroke="rgba({P["INK2_RGB"]},.45)" stroke-width="2"/></svg>', drift=0)
    body += chrome(sid, False, 'GAYA S13 · DEMO', 'EDITORIAL · PATUNG') + barcode(sid, 860, 236, '04.12.2026')
    body += orb(sid, 600, 540, 700, B.mix(P['ACC2'], '#ffffff', .6), op=.8)
    body += f'<div class="t mono" style="left:0;width:1080px;text-align:center;top:300px;font-size:28px;color:{P["INK2"]}">{TYPE("LAGI RAMAI DIBAHAS", a + .05, .03)}</div>\n'
    body += f'<div class="t pfi" style="left:{rx - 10}px;top:392px;font-size:54px;color:{P["INK2"]}">masih</div>\n'
    body += f'<div class="t pf" id="{sid}-h" style="left:{rx}px;top:452px;font-size:{rs}px;color:{P["INK"]}">{word}</div>\n'
    body += SEL(f'{sid}-sel', rx - 26, 440, rw + 52, int(rs * .92) + 34, P['INK2'])
    body += f'<img class="cut" id="{sid}-th" src="{THINKER}" alt="Patung Sang Pemikir (cutout)" style="left:{(1080 - 520) // 2}px;top:730px;width:520px">\n'
    pw = int(B.textw('WAJAR KOK.', 'Inter-ExtraBold.otf', 40)) + 70
    body += f'<div class="pill nv" data-qc-ignore style="left:{(1080 - pw) // 2}px;top:1290px;font-size:40px;padding:14px 35px 16px">{MK("WAJAR KOK.", a + 2.0)}</div>\n'
    body += leaf(sid, -300, -230, 640, 160, op=.95, drift=30) + leaf(sid, 700, 1430, 620, -20, op=.9, drift=34)
    body += cursor(f'{sid}-cur', P['INK2'])
    sx, sy = rx + rw + 26, 440 + int(rs * .92) + 34
    js = f"""
gsap.set("#{sid}-arc", {{ strokeDasharray: 1600, strokeDashoffset: 1600 }});
tl.to("#{sid}-arc", {{ strokeDashoffset: 0, duration: 1.6, ease: "power2.out" }}, 0.05);
gsap.set("#{sid}-th", {{ y: 26 }});
tl.to("#{sid}-th", {{ y: -6, duration: 3.2, ease: "sine.inOut" }}, 0.01);
cur("#{sid}-cur", [[{a + .5}, 1100, 900, 0], [{a + 1.4}, {sx - 10}, {sy - 12}, 1], [{a + 2.6}, {sx + 60}, {sy + 120}, 0]]);
tl.to("#{sid}-sel", {{ borderColor: "{P['ACC']}", duration: 0.15 }}, L({a + 1.4}));
tl.to("#{sid}-h", {{ color: "{P['ACC']}", duration: 0.2 }}, L({a + 1.42}));
tl.fromTo("#{sid}-h", {{ scale: 1 }}, {{ scale: 1.04, duration: 0.12, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }}, L({a + 1.4}));
"""
    scene(sid, a, 3.2, 'light', body, js, cam=(1.0, 1.05, 0, -10))

    sid = 'd13b'
    body = ''
    for k, p in enumerate(dust_frames()):
        body += f'<img id="{sid}-d{k}" data-qc-ignore src="{p}" alt="" style="position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:.9">\n'
    body += orb(sid, 380, 260, 820, P['ACC'], op=.45, drift=40)
    body += chrome(sid, True, 'GAYA S13 · DEMO', 'PENUTUP · DEBU FILM')
    word = 'COBA DULU'
    cs = min(230, int(860 / (B.textw(word, 'InterDisplay-Black.otf', 100) / 100)))
    cw = int(B.textw(word, 'InterDisplay-Black.otf', cs))
    cy = 760
    v = "font-family:'Playfair Display Italic';font-style:italic;font-size:32px;color:rgba(255,255,255,.85);position:absolute;white-space:nowrap"
    body += f'<div class="t mono" style="left:0;width:1080px;text-align:center;top:560px;font-size:28px;color:rgba(255,255,255,.75)">{TYPE("SATU LANGKAH KECIL", b + .1, .025)}</div>\n'
    body += f'<div class="t big gradw" id="{sid}-w" style="left:{540 - cw // 2}px;top:{cy}px;font-size:{cs}px">{word}</div>\n'
    body += SEL(f'{sid}-sel', 540 - cw // 2 - 30, cy - 26, cw + 60, int(cs * .9) + 52, '#fff', t_in=b + .9)
    body += f'<div id="{sid}-l1" style="{v};left:{540 - cw // 2 - 20}px;top:{cy - 80}px">tanpa ribet</div>\n'
    body += f'<div id="{sid}-l2" style="{v};left:{540 + cw // 2 - 200}px;top:{cy + int(cs * .9) + 46}px">mulai hari ini</div>\n'
    pw = int(B.textw('MULAI SEKARANG', 'Inter-ExtraBold.otf', 40)) + 80
    body += f'<div class="pill bl" id="{sid}-cta" style="left:{(1080 - pw) // 2}px;top:1180px;font-size:40px;padding:16px 40px 18px">{MK("MULAI SEKARANG", b + 1.4)}</div>\n'
    body += leaf(sid, 760, -240, 600, 200, kind='dark', drift=26)
    body += cursor(f'{sid}-cur', P['ACC'])
    js = f"""
for (let i = 0; i < 36; i++) {{ const k = i % 3; tl.set("#{sid}-d0", {{ autoAlpha: k === 0 ? .9 : 0, x: (i * 37) % 9 - 4 }}, i / 12); tl.set("#{sid}-d1", {{ autoAlpha: k === 1 ? .9 : 0, y: (i * 53) % 9 - 4 }}, i / 12); tl.set("#{sid}-d2", {{ autoAlpha: k === 2 ? .9 : 0 }}, i / 12); }}
gsap.set("#{sid}-w", {{ x: 1200, autoAlpha: 0 }});
tl.to("#{sid}-w", {{ autoAlpha: 1, duration: 0.05 }}, L({b + .45}));
tl.to("#{sid}-w", {{ x: 0, duration: 0.45, ease: "power4.out" }}, L({b + .45}));
gsap.set("#{sid}-l1, #{sid}-l2", {{ autoAlpha: 0 }});
tl.to("#{sid}-l1", {{ autoAlpha: 1, duration: 0.2 }}, L({b + 1.0}));
tl.to("#{sid}-l2", {{ autoAlpha: 1, duration: 0.2 }}, L({b + 1.1}));
cur("#{sid}-cur", [[{b + 1.5}, 1000, 1500, 0], [{b + 2.2}, {540 + pw // 2 - 14}, 1250, 1]]);
tl.fromTo("#{sid}-cta", {{ scale: 1 }}, {{ scale: 0.94, duration: 0.08, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }}, L({b + 2.2}));
tl.to("#{sid}-sel", {{ borderColor: "{P['ACC2']}", backgroundColor: "rgba({P['ACC_RGB']},.25)", duration: 0.15 }}, L({b + 2.24}));
"""
    scene(sid, b, 2.8, 'dust', body, js, enter='orbwipe', enter_arg=(900, 260), cam=(1.0, 1.05, 0, 0))
    return b + 2.8
