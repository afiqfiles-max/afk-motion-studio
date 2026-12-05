"""S12 — Gelap HUD kinetik + meja flat-lay kertas sobek (DISETUJUI Afiq 2026-11-28, proyek tablescape-daftar).

Grammar: hook gelap (kata kecil + kata kunci raksasa dipilih kursor dengan kotak seleksi, garis bercahaya, chrome
HUD, kilatan keluar) -> dunia meja (tekstur kayu/kertas): pita kertas sobek berisi teks diketik per huruf, foto
berbingkai dengan selotip/pin, papan fakta dengan pin + benang bercahaya, stempel, kalender yang disobek,
kamera dorong pelan. Bintang 4 sudut melayang.

Palet = PERAN (isi dari BRIEF, bukan dari gaya):
  PAPER kertas/teks di gelap · INK teks di kertas · ACC stempel/pin/kotak seleksi · HI garis bercahaya/selotip
  DEEP latar gelap (gradien) · VIG pinggir gelap adegan meja
Font: Inter (900/700/600) + Special Elite (mesin ketik) + JetBrains Mono (label HUD).

Pakai di build/gen.py:
    import sys, os; sys.path.insert(0, os.path.expanduser('~/.claude/skills/motion-studio-id/lib'))
    from styles import _base as B, s12_tablescape as S
    B.init(__file__); S.use(dict(PAPER='#fffff7', INK='#003466', ACC='#0153ff', HI='#f4ff00', DEEP='#00152c'))
    S.scene('s1', 0, 5.6, 'dark', body, js)   # atau plate='assets/img/kayu.jpg'
    B.index(total, bg=S.PAL['DEEP'], audio=[...])
Waktu data-t = detik absolut (VO). JS adegan memakai L(t), cam(), draw(), qa() dari PRELUDE.
"""
import random

from . import _base as B

FONTS = [('Inter', 'Inter-SemiBold.otf', 600, 'normal'), ('Inter', 'Inter-Bold.otf', 700, 'normal'),
         ('Inter', 'Inter-Black.otf', 900, 'normal'), ('Elite', 'SpecialElite-Regular.ttf', 400, 'normal'),
         ('JetBrains Mono', 'JetBrainsMono-VF.ttf', '100 800', 'normal')]
DEMO_PAL = dict(PAPER='#fffff7', INK='#2b1d14', ACC='#d0402b', HI='#ffd23f', DEEP='#1a0f0a', VIG='rgba(30,10,0,.55)')
PAL = dict(DEMO_PAL)
PAPER_TEX = 'assets/demo/s12/paper.jpg'   # tekstur kertas pita/kartu; timpa dengan aset proyek bila ada


def use(pal=None, paper_tex=None):
    """set palet peran (wajib dari BRIEF) dan tekstur kertas."""
    global PAPER_TEX
    PAL.clear(); PAL.update(DEMO_PAL); PAL.update(pal or {})
    PAL.setdefault('VIG', 'rgba(0,10,40,.55)')
    if paper_tex:
        PAPER_TEX = paper_tex
    B.use_fonts(FONTS)


def tear_poly(seed, w, h, amp=7, step=14, edges='tb'):
    """clip-path tepi sobek (px), seeded."""
    r = random.Random(seed)
    pts, x = [], 0
    while x <= w:
        pts.append((x, (r.random() * amp) if 't' in edges else 0)); x += step + r.random() * 6
    pts.append((w, pts[-1][1]))
    bot, x = [], w
    while x >= 0:
        bot.append((x, h - ((r.random() * amp) if 'b' in edges else 0))); x -= step + r.random() * 6
    bot.append((0, bot[-1][1]))
    return 'polygon(' + ','.join(f'{x:.0f}px {y:.0f}px' for x, y in pts + bot) + ')'


CSS = """
.SC, .SC .cam, .SC .bg, .SC .layer { position:absolute; inset:0; }
.SC { overflow:hidden; font-family: Inter, sans-serif; color: var(--ink); }
.SC .bg img { width:100%; height:100%; object-fit:cover; }
.SC .vig { position:absolute; inset:0; background: radial-gradient(ellipse 85% 62% at 50% 44%, transparent 52%, var(--vig) 100%); }
.SC .w { display:inline-block; position:relative; white-space:nowrap; }
.SC .orn { position:absolute; }
.SC .hud { position:absolute; inset:0; pointer-events:none; }
.SC .hud .br { position:absolute; width:46px; height:46px; border:3px solid color-mix(in srgb, @PAPER@ 75%, transparent); }
.SC .hud .tl { left:46px; top:206px; border-right:none; border-bottom:none; }
.SC .hud .tr { right:46px; top:206px; border-left:none; border-bottom:none; }
.SC .hud .bl { left:46px; bottom:470px; border-right:none; border-top:none; }
.SC .hud .brr { right:46px; bottom:470px; border-left:none; border-top:none; }
.SC .hud .ticks { position:absolute; left:46px; top:300px; width:14px; height:700px; background: repeating-linear-gradient(to bottom, color-mix(in srgb, @PAPER@ 55%, transparent) 0 2px, transparent 2px 14px); }
.SC .hud .side { position:absolute; right:52px; top:300px; font-family:'JetBrains Mono',monospace; font-weight:600; font-size:20px; letter-spacing:.3em; color:color-mix(in srgb, @PAPER@ 70%, transparent); writing-mode:vertical-rl; }
.SC .strip { position:absolute; background:@PAPER@ url(@TEX@); color:@INK@; font-family:'Elite', monospace; box-shadow:0 10px 22px rgba(0,10,40,.35); }
.SC .strip .tx { position:absolute; inset:0; display:flex; align-items:center; padding:0 22px; white-space:nowrap; }
.SC .ty i { font-style:normal; visibility:hidden; }
.SC .card { position:absolute; background:@PAPER@; padding:16px 16px 54px; box-shadow:0 22px 44px rgba(0,10,40,.45); }
.SC .card img.ph { display:block; width:100%; }
.SC .card .cap { position:absolute; left:0; right:0; bottom:10px; text-align:center; font-family:'Elite',monospace; font-size:30px; color:@INK@; }
.SC .tape { position:absolute; width:150px; height:46px; background:color-mix(in srgb, @HI@ 82%, transparent); box-shadow:0 3px 8px rgba(0,10,40,.25); }
.SC .pin { position:absolute; width:30px; height:30px; border-radius:50%; background:radial-gradient(circle at 35% 30%, color-mix(in srgb, @ACC@ 45%, white), @ACC@ 55%, color-mix(in srgb, @ACC@ 60%, black)); box-shadow:0 8px 12px rgba(0,10,40,.5); }
.SC .stamp { position:absolute; font-family:Inter,sans-serif; font-weight:900; color:@ACC@; border:8px solid @ACC@; border-radius:14px; padding:6px 24px 4px; letter-spacing:.04em; white-space:nowrap; background:@PAPER@; }
.SC .glow { position:absolute; left:0; top:0; width:1080px; height:1920px; overflow:visible; }
.SC .glow path { fill:none; stroke:@HI@; stroke-linecap:round; stroke-linejoin:round; filter: drop-shadow(0 0 8px @HI@) drop-shadow(0 0 22px color-mix(in srgb, @HI@ 75%, transparent)); }
"""

PRELUDE = """
const S0 = %(start)s;
const qa = (s) => Array.from(document.querySelectorAll(".%(id)s " + s));
const L = (t) => Math.max(0.01, t - S0);
const tl = gsap.timeline({ paused: true });
function rnd(seed) { return function () { seed |= 0; seed = (seed + 0x6d2b79f5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
function drift(el, seed, from, to, amp) { const r = rnd(seed); let t = from; while (t < to) { const d = 1.4 + r() * 1.1; tl.to(el, { x: (r() - 0.5) * amp, y: (r() - 0.5) * amp, rotation: (r() - 0.5) * 16, duration: d, ease: "sine.inOut" }, t); t += d; } }
qa(".ty i").forEach((c) => { gsap.set(c, { visibility: "hidden" }); tl.set(c, { visibility: "visible" }, L(+c.dataset.t)); });
qa(".w").forEach((w) => { if (w.classList.contains("now")) { gsap.set(w, { autoAlpha: 1 }); return; } gsap.set(w, { autoAlpha: 0, filter: "blur(10px)" }); tl.to(w, { autoAlpha: 1, filter: "blur(0px)", duration: 0.16, ease: "power3.out" }, L(+w.dataset.t - 0.06)); });
qa(".pop").forEach((e) => { const rot = +(e.dataset.rot || 0); const fr = e.dataset.from || "s"; if (fr === "x") { gsap.set(e, { autoAlpha: 0, x: -140, rotation: rot - 2 }); tl.to(e, { autoAlpha: 1, x: 0, rotation: rot, duration: 0.3, ease: "power3.out" }, L(+e.dataset.t - 0.04)); } else { gsap.set(e, { autoAlpha: 0, scale: 0.5, y: 120, rotation: rot - 8 }); tl.to(e, { autoAlpha: 1, scale: 1, y: 0, rotation: rot, duration: 0.42, ease: "back.out(1.7)" }, L(+e.dataset.t - 0.04)); } });
qa(".fcin").forEach((e) => { gsap.set(e, { autoAlpha: 0, scale: 0.92 }); tl.to(e, { autoAlpha: 1, scale: 1, duration: 0.3, ease: "back.out(1.6)" }, L(+e.dataset.t - 0.04)); });
qa(".drift").forEach((e) => drift(e, +e.dataset.seed, 0.05, %(dur)s, 18));
function cam(sel, list, org) { gsap.set(sel, { transformOrigin: org || "50% 40%" }); list.forEach(([t, x, y, s, d]) => tl.to(sel, { x, y, scale: s, duration: d, ease: "power2.inOut" }, L(t))); }
function draw(sel, t, d) { gsap.set(sel, { autoAlpha: 0, strokeDasharray: 1, strokeDashoffset: 1 }); tl.set(sel, { autoAlpha: 1 }, L(t)); tl.to(sel, { strokeDashoffset: 0, duration: d, ease: "power2.inOut" }, L(t)); }
function select(cur, box, x0, y0, x1, y1, t, tOut) { gsap.set(box, { scaleX: 0, autoAlpha: 0 }); gsap.set(cur, { autoAlpha: 0, x: x1 + 300, y: y0 - 160 });
  tl.set(cur, { autoAlpha: 1 }, L(t)); tl.to(cur, { x: x0, y: y0, duration: 0.45, ease: "power2.inOut" }, L(t));
  tl.set(box, { autoAlpha: 1 }, L(t + 0.45)); tl.to(box, { scaleX: 1, duration: 0.5, ease: "power2.inOut" }, L(t + 0.45));
  tl.to(cur, { x: x1, y: y1, duration: 0.5, ease: "power2.inOut" }, L(t + 0.45));
  if (tOut) tl.to([cur, box], { autoAlpha: 0, duration: 0.2 }, L(tOut)); }
function tear(sel, t) { tl.to(sel, { x: 900, y: -500, rotation: 28, duration: 0.55, ease: "power3.in" }, L(t)); tl.set(sel, { autoAlpha: 0 }, L(t + 0.58)); }
function flashOut(sel, t) { tl.to(sel, { opacity: 1, duration: 0.22, ease: "power2.in" }, L(t)); }
function flashIn(sel) { tl.to(sel, { opacity: 0, duration: 0.35, ease: "power2.out" }, 0.05); }
%(js)s
window.__timelines["%(id)s"] = tl;
"""


def T(s):
    return B.tok(s.replace('@TEX@', PAPER_TEX), PAL)


# ------------------------------------------------------------------ komponen
def W(txt, t, extra=''):
    """kata muncul blur->tajam di detik t (kelas 'now' = sudah tampil di frame 0)."""
    return f'<span class="w {extra}" data-t="{t}">{txt}</span>'


def TYW(id_, parts):
    """teks diketik per huruf, waktu per potongan [(teks, t0, t1)]."""
    out = ''
    for text, t0, t1 in parts:
        n = max(1, len(text) - 1)
        for k, ch in enumerate(text):
            out += f'<i data-t="{t0 + (t1 - t0) * k / n:.3f}">{ch}</i>'
    return f'<span class="ty" id="{id_}">{out}</span>'


def STRIP(id_, text, left, top, w, h, rot, t_in, parts=None, seed=1, hi=44, torn=False):
    """pita kertas, teks mesin ketik. parts=[(potongan, t0, t1)] untuk sinkron per kata VO. torn=True = tepi sobek (versi disetujui: tepi lurus)."""
    size = B.fit(text, 'SpecialElite-Regular.ttf', w - 52, hi)
    inner = TYW(id_ + '-ty', parts or [(text, t_in, t_in + 0.9)])
    return (f'<div class="strip pop" id="{id_}" data-t="{t_in - 0.12}" data-rot="{rot}" data-from="x" '
            f'style="left:{left}px;top:{top}px;width:{w}px;height:{h}px;font-size:{size}px;'
            f'clip-path:{tear_poly(seed, w, h) if torn else "none"};transform:rotate({rot}deg)"><div class="tx">{inner}</div></div>')


def CARD(id_, img, left, top, w, rot, t, cap='', tape=True, pin=False, alt=''):
    """foto berbingkai kertas, selotip (HI) atau pin (ACC), keterangan mesin ketik."""
    deco = ''
    if tape:
        deco += f'<div class="tape" style="left:{w // 2 - 75}px;top:-26px;transform:rotate({-3 if rot < 0 else 3}deg)"></div>'
    if pin:
        deco += f'<div class="pin" style="left:{w // 2 - 15}px;top:-14px"></div>'
    c = f'<div class="cap">{cap}</div>' if cap else ''
    return (f'<div class="card pop" id="{id_}" data-t="{t}" data-rot="{rot}" style="left:{left}px;top:{top}px;'
            f'width:{w}px;transform:rotate({rot}deg)"><img class="ph" src="{img}" alt="{alt}" />{deco}{c}</div>')


def FACT(id_, left, top, w, h, rot, t_card, t_in, inner, pin_left=None):
    """kartu fakta di papan: kertas + pin muncul di t_card, isi muncul di t_in (kata kunci VO)."""
    pl = pin_left if pin_left is not None else w // 2
    return (f'<div class="card pop" id="{id_}" data-t="{t_card}" data-rot="{rot}" style="left:{left}px;top:{top}px;'
            f'width:{w}px;height:{h}px;padding:0;transform:rotate({rot}deg)">'
            f'<div style="position:absolute;inset:0;background:{PAL["PAPER"]} url({PAPER_TEX})"></div>'
            f'<div class="fcin" data-t="{t_in}" style="position:absolute;inset:0">{inner}</div>'
            f'<div class="pin" style="left:{pl - 15}px;top:-14px"></div></div>')


def STAMP(id_, text, left, top, size, t, rot=-6):
    return (f'<div class="stamp pop" id="{id_}" data-t="{t}" data-rot="{rot}" '
            f'style="left:{left}px;top:{top}px;font-size:{size}px">{text}</div>')


def HUD(label):
    return (f'<div class="hud" data-qc-ignore data-layout-ignore><div class="br tl"></div><div class="br tr"></div>'
            f'<div class="br bl"></div><div class="br brr"></div><div class="ticks"></div><div class="side">{label}</div></div>')


def GLOW(id_, d, sw=10):
    """garis/benang bercahaya (HI). Gambar di JS: draw("#id", t, durasi)."""
    return (f'<svg class="glow" data-qc-ignore data-layout-allow-overlap viewBox="0 0 1080 1920">'
            f'<path id="{id_}" d="{d}" pathLength="1" stroke-width="{sw}"/></svg>')


def SPARK(id_, x, y, s, color, seed, op=1):
    """bintang 4 sudut melayang."""
    return (f'<svg class="orn drift" data-seed="{seed}" id="{id_}" data-qc-ignore style="left:{x}px;top:{y}px;opacity:{op}" '
            f'width="{s}" height="{s}" viewBox="-28 -28 56 56"><path d="M0-26 C3-6 6-3 26 0 C6 3 3 6 0 26 C-3 6 -6 3 -26 0 '
            f'C-6 -3 -3 -6 0 -26Z" fill="{color}"/></svg>')


def SELECT(id_, left, top, w, h):
    """kotak seleksi + kursor; animasikan di JS: select("#id-cur", "#id-box", x0, y0, x1, y1, t, tKeluar)."""
    return (f'<div id="{id_}-box" style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px;'
            f'background:color-mix(in srgb, {PAL["ACC"]} 55%, transparent);border:3px solid {PAL["ACC"]};transform-origin:0 50%" '
            f'data-layout-allow-overlap data-qc-ignore></div>'
            f'<svg id="{id_}-cur" data-qc-ignore data-layout-allow-overlap style="position:absolute;left:0;top:0;width:60px;height:70px;z-index:5" '
            f'viewBox="0 0 24 28"><path d="M3 2 L3 22 L8 17 L12 26 L15 25 L11 16 L18 16 Z" fill="{PAL["PAPER"]}" '
            f'stroke="{PAL["INK"]}" stroke-width="1.6" stroke-linejoin="round"/></svg>')


def FLASH(id_, start_visible=False):
    """kilatan transisi: flashOut("#id", t) di adegan keluar, FLASH(id, True) + flashIn("#id") di adegan masuk."""
    return (f'<div id="{id_}" data-qc-ignore data-layout-allow-overlap style="position:absolute;inset:-60px;z-index:30;'
            f'background:radial-gradient(ellipse 70% 45% at 55% 52%, {PAL["PAPER"]} 0%, '
            f'color-mix(in srgb, {PAL["HI"]} 85%, transparent) 35%, color-mix(in srgb, {PAL["PAPER"]} 90%, transparent) 100%);'
            f'opacity:{1 if start_visible else 0}"></div>')


def CALENDAR(id_, left, top, t_in, sheet_text, reveal_html, seed=41):
    """kalender berpin; lembar atasnya disobek di JS: tear("#id-sheet", t) memperlihatkan reveal_html."""
    dots = ''.join(f'<i style="display:inline-block;width:26px;height:26px;margin:14px 17px;border-radius:50%;'
                   f'background:{PAL["INK"]};opacity:.18"></i>' for _ in range(28))
    return (f'<div class="pop" id="{id_}" data-t="{t_in}" data-rot="-2" style="position:absolute;left:{left}px;top:{top}px;'
            f'width:800px;height:700px;background:{PAL["PAPER"]};box-shadow:0 26px 54px rgba(0,10,40,.4);border-radius:10px">'
            f'<div style="position:absolute;left:0;right:0;top:0;height:120px;background:{PAL["INK"]};border-radius:10px 10px 0 0"></div>'
            f'<div class="pin" style="left:385px;top:-14px"></div>'
            f'<div style="position:absolute;left:30px;right:30px;top:150px;line-height:1">{dots}</div>'
            f'<div style="position:absolute;left:0;right:0;top:140px;bottom:0;display:flex;align-items:center;justify-content:center">{reveal_html}</div>'
            f'<div id="{id_}-sheet" style="position:absolute;left:0;right:0;top:120px;bottom:0;background:{PAL["PAPER"]} url({PAPER_TEX});'
            f'clip-path:{tear_poly(seed, 800, 580, 8, 16, "b")}">'
            f'<div style="position:absolute;left:0;right:0;top:150px;text-align:center;font-family:Elite,monospace;font-size:62px;color:{PAL["INK"]}">{sheet_text}</div>'
            f'<div style="position:absolute;left:60px;right:60px;top:300px;height:10px;background:{PAL["INK"]};opacity:.2"></div>'
            f'<div style="position:absolute;left:60px;right:60px;top:350px;height:10px;background:{PAL["INK"]};opacity:.2"></div></div></div>')


def scene(id_, start, dur, plate, body, js, ink=None, vig=None, extra_css=''):
    """plate: 'dark' (gradien DEEP/ACC dari palet) atau path gambar tekstur (kayu/kertas)."""
    if plate == 'dark':
        bg = (f'<div class="bg" style="background:radial-gradient(ellipse 70% 45% at 52% 40%, '
              f'color-mix(in srgb, {PAL["ACC"]} 30%, {PAL["DEEP"]}) 0%, {PAL["DEEP"]} 75%)"></div>')
        ink, vig = ink or PAL['PAPER'], vig or 'rgba(0,0,0,.6)'
    else:
        bg = f'<div class="bg"><img src="{plate}" alt="" /></div>'
        ink, vig = ink or PAL['INK'], vig or PAL['VIG']
    css = T(CSS + extra_css).replace('.SC', '.' + id_)
    html = f"""<template>
  <style>
{css}
  </style>
  <div id="root" data-composition-id="{id_}" data-width="1080" data-height="1920">
    <div class="{id_}" style="--ink:{ink};--vig:{vig}">
      <div class="layer rv" id="{id_}-rv">
      {bg}
      <div class="vig"></div>
      <div class="cam" id="{id_}-cam">
{body}
      </div>
      </div>
    </div>
  </div>
  <script>
    (function () {{
{B.fmt(PRELUDE, start=start, id=id_, dur=dur, js=js)}
    }})();
  </script>
</template>
"""
    B.write_scene(id_, start, dur, html)


# ------------------------------------------------------------------ demo (gallery, bukan hasil kirim)
def demo(start=0.0):
    """dua adegan 6 dtk: hook gelap (kursor memilih kata kunci) -> meja (pita ketik, foto, papan, stempel)."""
    use()
    P = PAL
    a, b = start, start + 2.6
    big = B.fit('TELAT', 'Inter-Black.otf', 860, 260)
    bw = int(B.textw('TELAT', 'Inter-Black.otf', big))
    body1 = '\n'.join([
        HUD('CONTOH GAYA  S12'),
        GLOW('d12a-line', 'M -40 330 C 260 250 520 420 470 700 C 430 960 250 1130 560 1330 C 760 1450 980 1400 1130 1500', 12),
        f'<div style="position:absolute;left:96px;top:300px;font-weight:600;font-size:54px;color:{P["PAPER"]}">'
        + W('Kenapa', a, 'now') + ' ' + W('baru', a + .25) + ' ' + W('sadar', a + .45) + '</div>',
        f'<div style="position:absolute;left:92px;top:370px;font-weight:900;font-size:{big}px;line-height:1;letter-spacing:-.045em;color:{P["PAPER"]}">'
        + W('TELAT', a + .6) + '</div>',
        SELECT('d12a-sel', 92, 392, bw + 8, big),
        f'<div style="position:absolute;left:96px;top:{370 + big + 20}px;font-weight:600;font-size:54px;color:{P["PAPER"]}">'
        + W('setelah', a + 1.0) + ' ' + W('semuanya', a + 1.2) + '</div>',
        f'<div style="position:absolute;left:84px;top:1000px;font-weight:900;font-size:170px;line-height:1;letter-spacing:-.045em;'
        f'color:{P["HI"]};text-shadow:0 0 28px color-mix(in srgb, {P["HI"]} 55%, transparent)">' + W('LEWAT', a + 1.5) + '</div>',
        SPARK('d12a-o1', 880, 330, 60, P['HI'], 5), SPARK('d12a-o2', 130, 1560, 50, P['PAPER'], 9, .8),
        FLASH('d12a-flash'),
    ])
    js1 = f"""
draw("#d12a-line", {a}, 1.3);
cam("#d12a-cam", [[{a + .1}, 0, 0, 1.0, 0.01], [{a + .4}, 0, -20, 1.05, 1.6], [{a + 2.0}, 10, -80, 1.12, 0.6]]);
select("#d12a-sel-cur", "#d12a-sel-box", 96, 560, {92 + bw - 20}, 600, {a + .7}, {a + 1.9});
flashOut("#d12a-flash", {a + 2.38});
"""
    scene('d12a', a, 2.75, 'dark', body1, js1)
    pts = [('Teks ', b + .2, b + .4), ('diketik ', b + .45, b + .75), ('di sobekan', b + .8, b + 1.1)]
    fact = (f'<div style="position:absolute;left:0;right:0;top:60px;text-align:center;font-weight:900;font-size:120px;'
            f'line-height:1;letter-spacing:-.04em;color:{P["INK"]}">24/7</div><div style="position:absolute;left:0;right:0;'
            f'top:200px;text-align:center;font-family:Elite,monospace;font-size:34px;color:{P["INK"]}">kapan saja</div>')
    body2 = '\n'.join([
        HUD('CONTOH GAYA  S12'),
        GLOW('d12b-str', 'M 300 560 C 420 470 560 470 780 1120', 7),
        STRIP('d12b-a', 'Teks diketik di sobekan', 80, 250, 920, 112, -1.5, b + .2, parts=pts, seed=11, hi=58),
        CARD('d12b-clock', B.duotone('assets/demo/s12/camera_coffee.jpg', P['DEEP'], P['PAPER']), 90, 440, 470, -5, b + .5, alt='kamera dan kopi'),
        STRIP('d12b-b', 'foto berselotip', 600, 560, 420, 100, 3, b + .9, seed=12),
        CARD('d12b-coins', B.duotone('assets/demo/s12/headphones_ipad.jpg', P['DEEP'], P['PAPER']), 80, 1060, 440, 4, b + 1.4, cap='jeda', tape=False, pin=True, alt='headphone dan tablet'),
        FACT('d12b-f', 580, 1120, 430, 300, -3, b + 1.3, b + 1.7, fact),
        STAMP('d12b-st', 'PASTI BISA?', 300, 1460, 56, b + 2.2),
        SPARK('d12b-o1', 940, 980, 70, P['HI'], 3),
        FLASH('d12b-flash', True),
    ])
    js2 = f"""
flashIn("#d12b-flash");
cam("#d12b-cam", [[{b + .05}, 0, 0, 1.12, 0.01], [{b + .4}, 0, 0, 1.0, 1.2], [{b + 1.6}, -20, -30, 1.06, 1.4]]);
draw("#d12b-str", {b + 1.8}, 0.6);
"""
    scene('d12b', b, 3.4, B.duotone('assets/demo/s12/wood.jpg', P['DEEP'], B.mix(P['DEEP'], P['ACC'], .55), contrast=1.0), body2, js2)
    return b + 3.4
