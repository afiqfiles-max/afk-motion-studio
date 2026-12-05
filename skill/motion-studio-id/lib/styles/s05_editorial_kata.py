"""S5 — Editorial kata raksasa (DISETUJUI Afiq v2, proyek profil-kampus 2026-11; dipakai lagi di PTN Unggul).

Grammar: kalimat VO tampil per kata (blur -> tajam) atau sudah ada sebagai TINTA HANTU yang menebal saat diucapkan.
Kata kunci Inter 900 raksasa + lead kecil Inter 600 + aksen Playfair italic. Dunia: kertas grid titik (terang) /
gelap grid titik pudar / warna penuh. Garis anchor dengan titik nyala di ujung mencoret klaim, lalu warna MEMBANJIR
dari ujung garis (lingkaran clip-path). Foto cetak halftone duotone, cincin + label mengorbit, grafik batang dengan
titik menumpang ujung garis, angka roda 00 -> 45 di kotak sorot, arc wipe (stroke tebal menyapu, isi berganti di
bawahnya). Ornamen asterisk/bintang 4 sudut melayang (drift ber-seed). Kamera dorong pelan per kalimat.

Palet = PERAN (dari BRIEF): PAPER kertas terang · INK tinta/dunia gelap · ACC garis anchor, banjir, batang utama,
arc wipe · HI sorotan (kotak angka, italic di gelap, ornamen).

Pakai di build/gen.py:
    from styles import _base as B, s05_editorial_kata as S
    B.init(__file__); S.use(dict(PAPER=..., INK=..., ACC=..., HI=...))
    body = S.ROW('lead', 300, [('Kuliah', 0.4), ('sambil', 0.6)], ghost=True) + S.STRIKE('s1-x', 120, 560, 840) + ...
    S.scene('s1', 0, 5.2, 'paper', body, js)       # js: tl, L(t) (detik absolut), qa, rnd, drift + helper di PRELUDE
    B.index(total, bg=S.PAL['PAPER'])
Waktu data-t / data-out = detik absolut proyek.
"""
import html as _html
import math

from . import _base as B

DEMO_PAL = dict(PAPER='#F6F2E9', INK='#14213D', ACC='#2A9D8F', HI='#F4A261')
PAL = dict(DEMO_PAL)
FONTS = [('Inter', 'Inter-SemiBold.otf', 600, 'normal'), ('Inter', 'Inter-ExtraBold.otf', 800, 'normal'),
         ('Inter', 'Inter-Black.otf', 900, 'normal'), ('Playfair Display', 'PlayfairDisplay-Italic-VF.ttf', 700, 'italic'),
         ('JetBrains Mono', 'JetBrainsMono-VF.ttf', 600, 'normal')]
PAPER_TEX = 'assets/demo/s12/paper.jpg'


def use(pal=None):
    PAL.clear()
    PAL.update(DEMO_PAL)
    PAL.update(pal or {})
    B.use_fonts(FONTS)
    return PAL


def _rgb(h):
    return ','.join(str(int(h.lstrip('#')[i:i + 2], 16)) for i in (0, 2, 4))


CSS = """
.SC, .SC .cam, .SC .bg, .SC .layer { position:absolute; inset:0; }
.SC { overflow:hidden; font-family:Inter,sans-serif; }
.SC .bg img { width:100%; height:100%; object-fit:cover; }
.SC .grid { position:absolute; inset:0; background-image:radial-gradient(circle, rgba(@INK_RGB@,.12) 1.7px, transparent 2.2px); background-size:34px 34px; }
.SC .grid.lite { background-image:radial-gradient(circle, rgba(@PAPER_RGB@,.13) 1.7px, transparent 2.2px); }
.SC .vig { position:absolute; inset:0; background:radial-gradient(ellipse 75% 60% at 50% 42%, transparent 50%, rgba(@INK_RGB@,.14) 100%); }
.SC .row { position:absolute; left:65px; right:65px; text-align:center; }
.SC .lead { font-weight:600; font-size:46px; line-height:1.1; letter-spacing:-.01em; }
.SC .mid { font-weight:800; font-size:82px; line-height:1; letter-spacing:-.035em; }
.SC .big { font-weight:900; font-size:176px; line-height:.92; letter-spacing:-.045em; }
.SC .ital { font-family:'Playfair Display',serif; font-style:italic; font-weight:700; font-variant-numeric:lining-nums; letter-spacing:-.01em; }
.SC .w, .SC .k { display:inline-block; position:relative; }
.SC .k { color:rgba(@INK_RGB@,.3); }
.SC .strike { position:absolute; height:15px; margin-top:-7px; border-radius:8px; background:@ACC@; transform-origin:0 50%; box-shadow:0 0 18px rgba(@ACC_RGB@,.45); }
.SC .strike i { position:absolute; right:-12px; top:50%; width:30px; height:30px; margin-top:-15px; border-radius:50%; background:@ACC@; box-shadow:0 0 0 7px rgba(@ACC_RGB@,.22), 0 0 26px @ACC_HI@; }
.SC .flood { position:absolute; inset:0; }
.SC .orn { position:absolute; }
.SC .box { position:relative; display:inline-flex; padding:0 26px; align-items:center; }
.SC .box::before { content:""; position:absolute; inset:0; background:@HI@; transform:scaleX(var(--hx, 1)); transform-origin:0 50%; }
.SC .wheel { position:relative; display:inline-block; overflow:hidden; font-weight:900; letter-spacing:-.05em; width:.62em; text-align:center; }
.SC .wheel .col { position:absolute; left:0; right:0; top:0; display:flex; flex-direction:column; }
.SC .axis { position:absolute; background:currentColor; opacity:.55; }
.SC .gl { position:absolute; height:6px; border-radius:3px; background:currentColor; opacity:.85; transform-origin:0 50%; }
.SC .gl.hi { height:12px; border-radius:6px; background:@ACC_HI@; opacity:1; box-shadow:0 0 22px rgba(@ACC_RGB@,.9); }
.SC .gd { position:absolute; width:22px; height:22px; margin:-11px 0 0 -11px; border-radius:50%; background:currentColor; }
.SC .gd.hi { width:40px; height:40px; margin:-20px 0 0 -20px; background:@ACC_HI@; box-shadow:0 0 0 10px rgba(@ACC_RGB@,.28), 0 0 40px @ACC_HI@; }
.SC .gk { position:absolute; text-align:right; font-weight:800; font-size:46px; letter-spacing:-.02em; }
.SC .gv { position:absolute; font-weight:700; font-size:38px; font-variant-numeric:tabular-nums; opacity:.9; }
.SC .gv.hi { color:@HI@; font-weight:900; font-size:52px; opacity:1; }
.SC .src { position:absolute; font:600 28px/1.3 'JetBrains Mono',monospace; opacity:.7; }
.SC .print { position:absolute; background:@PAPER@; padding:14px 14px 40px; box-shadow:0 22px 48px rgba(@INK_RGB@,.3); }
.SC .print img { display:block; width:100%; height:100%; object-fit:cover; }
.SC .arc { position:absolute; inset:0; pointer-events:none; }
"""

PRELUDE = """
      const S0 = %(start)s;
      const host = document.querySelector('[data-composition-id="%(id)s"]') || document;
      const qa = (s) => Array.from(host.querySelectorAll(".%(id)s " + s));
      const L = (t) => Math.max(0.01, t - S0);
      const tl = gsap.timeline({ paused: true });
      function rnd(seed) { return function () { seed |= 0; seed = (seed + 0x6d2b79f5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
      function drift(sel, seed, from, to, amp) { const r = rnd(seed); let t = from; while (t < to) { const d = 1.4 + r() * 1.1; tl.to(sel, { x: (r() - 0.5) * amp, y: (r() - 0.5) * amp, rotation: (r() - 0.5) * 16, duration: d, ease: "sine.inOut" }, t); t += d; } }
      // tinta hantu -> tinta saat diucapkan
      qa(".k").forEach((w) => tl.to(w, { color: w.dataset.c, duration: 0.12, ease: "power2.out" }, L(+w.dataset.t - 0.04)));
      // kata diucapkan: blur -> tajam
      qa(".w").forEach((w) => { tl.set(w, { opacity: 0, filter: "blur(10px)" }, 0); tl.to(w, { opacity: 1, filter: "blur(0px)", duration: 0.16, ease: "power3.out" }, L(+w.dataset.t - 0.06)); });
      // grup keluar: blur + hilang
      qa(".grp[data-out]").forEach((g) => { const t = L(+g.dataset.out); tl.to(g, { opacity: 0, filter: "blur(8px)", duration: 0.14, ease: "power2.in" }, t - 0.14); tl.set(g, { visibility: "hidden" }, t); });
      // coretan anchor: garis tumbuh dari kiri, titik nyala di ujung
      qa(".strike[data-t]").forEach((s) => { tl.set(s, { scaleX: 0 }, 0); tl.to(s, { scaleX: 1, duration: +(s.dataset.d || 0.24), ease: "power3.inOut" }, L(+s.dataset.t)); });
      // banjir warna dari titik (data-x, data-y)
      qa(".flood[data-t]").forEach((f) => { const c = f.dataset.x + "px " + f.dataset.y + "px"; tl.set(f, { clipPath: "circle(0%% at " + c + ")" }, 0); tl.to(f, { clipPath: "circle(150%% at " + c + ")", duration: 0.42, ease: "power2.inOut" }, L(+f.dataset.t)); });
      // pukulan skala untuk kata besar di dalam banjir
      qa(".punch[data-t]").forEach((p) => { tl.set(p, { scale: 1.14 }, 0); tl.to(p, { scale: 1, duration: 0.24, ease: "power4.out" }, L(+p.dataset.t)); });
      // kotak sorot + roda angka
      qa(".box[data-t]").forEach((b) => { tl.set(b, { "--hx": 0 }, 0); tl.to(b, { "--hx": 1, duration: 0.24, ease: "power3.out" }, L(+b.dataset.t)); });
      qa(".wheel .col").forEach((c, i) => { tl.set(c, { y: 0 }, 0); tl.to(c, { y: -(+c.dataset.n) * (+c.dataset.h), duration: 0.5 + i * 0.12, ease: "power3.out" }, L(+c.dataset.t)); });
      // ornamen hidup
      qa(".orn").forEach((o, i) => drift(o, 11 + i * 7, 0.01, %(dur)s, 20));
%(js)s
      tl.set({}, {}, %(dur)s - 0.01);
      window.__timelines["%(id)s"] = tl;
"""


def _w(text, t, style='', cls=''):
    st = f' style="{style}"' if style else ''
    return f'<span class="w {cls}" data-t="{t}"{st}>{text}</span>'


def ROW(cls, top, words, ghost=False, color=None, style=''):
    """satu baris kalimat. words = [(teks, t)] atau [(teks, t, style_css)]. ghost=True: kata sudah tampil pudar
    di frame 0 dan menebal saat diucapkan (hook). cls: lead / mid / big / ital (boleh digabung)."""
    col = color or PAL['INK']
    out = []
    for w in words:
        tx, t, st = (w + ('',))[:3]
        tx = _html.escape(tx)
        if ghost:
            out.append(f'<span class="k" data-t="{t}" data-c="{col}" style="{st}">{tx}</span>')
        else:
            out.append(_w(tx, t, st))
    return f'<div class="row {cls}" style="top:{top}px;color:{col};{style}">{" ".join(out)}</div>'


def GRP(inner, out=None, id_=''):
    """grup kalimat; out = detik absolut grup hilang (blur)."""
    o = f' data-out="{out}"' if out is not None else ''
    i = f' id="{id_}"' if id_ else ''
    return f'<div class="grp"{i}{o}>{inner}</div>'


def STRIKE(id_, l, top, w, t, d=.24):
    """garis anchor bertitik nyala; mencoret klaim di y=top."""
    return f'<div class="strike" id="{id_}" data-t="{t}" data-d="{d}" style="left:{l}px;top:{top}px;width:{w}px"><i></i></div>'


def FLOOD(id_, t, x, y, inner, color=None):
    """dunia warna penuh membanjir dari titik (x, y) — taruh di ujung STRIKE."""
    return (f'<div class="flood" id="{id_}" data-t="{t}" data-x="{x}" data-y="{y}" style="background:{color or PAL["ACC"]}">'
            f'<div class="grid lite"></div>{inner}</div>')


def PUNCH(text, t, size, color=None, top=0, cls='big'):
    return f'<div class="row {cls}" style="top:{top}px"><span class="w punch" data-t="{t}" style="font-size:{size}px;color:{color or PAL["PAPER"]}">{_html.escape(text)}</span></div>'


def WHEEL_NUM(value, t, size=250, prefix='', prefix_t=None, top=0):
    """'ke-45': prefix italic + kotak sorot HI + roda angka berputar 0 -> digit."""
    h = round(size * .944)
    cols = ''
    for i, ch in enumerate(str(value)):
        digits = ''.join(f'<span style="display:block;height:{h}px">{d}</span>' for d in range(10))
        cols += (f'<span class="wheel" style="height:{h}px;font-size:{size}px;line-height:{h}px;color:{PAL["INK"]}">'
                 f'<span class="col" data-t="{t + .02}" data-n="{ch}" data-h="{h}">{digits}</span></span>')
    pre = _w(prefix, prefix_t if prefix_t is not None else t - .08, f'font-size:{round(size * .56)}px;line-height:1;color:{PAL["ACC"]}', 'ital') if prefix else ''
    return (f'<div class="row" style="top:{top}px"><span style="display:inline-flex;align-items:center;gap:18px">{pre}'
            f'<span class="w box" data-t="{t}" style="height:{h}px">{cols}</span></span></div>')


def GRAPH(id_, top, rows, t0, ink=None, axis_t=None, src='', left=100):
    """grafik batang garis bertitik. rows = [(label, nilai_teks, panjang_px, t, hi)]; titik menumpang ujung garis.
    Tulis sumber data di src (wajib untuk data nyata)."""
    ink = ink or PAL['PAPER']
    x0 = left + 200
    b = (f'<div id="{id_}" style="position:absolute;left:0;top:{top}px;width:1080px;height:{140 * len(rows) + 160}px;color:{ink}">'
         f'<div class="axis" id="{id_}-ax1" style="left:{x0 - 8}px;top:20px;width:4px;height:{140 * len(rows) + 20}px"></div>'
         f'<div class="axis" id="{id_}-ax2" style="left:{x0 - 8}px;top:{140 * len(rows) + 36}px;width:700px;height:4px"></div>')
    js = (f'tl.set("#{id_}-ax1", {{ scaleY: 0, transformOrigin: "50% 100%" }}, 0); tl.set("#{id_}-ax2", {{ scaleX: 0, transformOrigin: "0% 50%" }}, 0);\n'
          f'tl.to("#{id_}-ax1", {{ scaleY: 1, duration: 0.6, ease: "power3.inOut" }}, L({axis_t if axis_t is not None else t0 - .6}));\n'
          f'tl.to("#{id_}-ax2", {{ scaleX: 1, duration: 0.8, ease: "power3.inOut" }}, L({(axis_t if axis_t is not None else t0 - .6) + .2}));\n')
    for i, (lab, val, w, t, hi) in enumerate(rows):
        y = 84 + i * 140
        c = ' hi' if hi else ''
        b += (f'<div class="gk" id="{id_}-k{i}" style="left:{left}px;width:170px;top:{y - 22}px">{_html.escape(lab)}</div>'
              f'<div class="gl{c}" id="{id_}-l{i}" style="left:{x0}px;top:{y}px;width:{w}px"></div>'
              f'<div class="gd{c}" id="{id_}-d{i}" style="left:{x0}px;top:{y + 6}px"></div>'
              f'<div class="gv{c}" id="{id_}-v{i}" style="left:{x0 + w + 40}px;top:{y - (80 if hi else 22)}px">{_html.escape(val)}</div>')
        d = 1.6 if hi else .8
        js += (f'tl.set(["#{id_}-k{i}", "#{id_}-v{i}"], {{ opacity: 0 }}, 0); tl.set("#{id_}-l{i}", {{ scaleX: 0 }}, 0);\n'
               f'tl.to("#{id_}-k{i}", {{ opacity: 1, duration: 0.25 }}, L({t}) - 0.1);\n'
               f'tl.to("#{id_}-l{i}", {{ scaleX: 1, duration: {d}, ease: "power2.inOut" }}, L({t}));\n'
               f'tl.to("#{id_}-d{i}", {{ x: {w}, duration: {d}, ease: "power2.inOut" }}, L({t}));\n'
               f'tl.to("#{id_}-v{i}", {{ opacity: 1, duration: 0.25 }}, L({t + d}) - 0.1);\n')
    if src:
        b += f'<div class="src" id="{id_}-src" style="left:{left}px;right:80px;top:{140 * len(rows) + 60}px">{_html.escape(src)}</div>'
    return b + '</div>', js


def PRINT(id_, src_rel, l, top, w, h, rot=-4, alt=''):
    """foto cetak berbingkai kertas (pakai foto halftone dari photo_halftone())."""
    return f'<div class="print" id="{id_}" style="left:{l}px;top:{top}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)"><img src="{src_rel}" alt="{_html.escape(alt)}"></div>'


def photo_halftone(src_rel, w=900, h=700, ink='INK', paper='PAPER'):
    """foto -> halftone duotone palet (tanpa sobekan; mesin titik sama dengan S6)."""
    from . import s06_kolase_kertas as S6
    from PIL import Image, ImageOps
    import numpy as np
    S6.PAL.clear()
    S6.PAL.update(PAL)
    return S6._gen('ht5', (src_rel, w, h, ink, paper), lambda: Image.fromarray(
        S6._duo(ImageOps.fit(Image.open(B.asset(src_rel)).convert('RGB'), (w, h), Image.LANCZOS), ink, paper, cell=6, mix=.62).astype(np.uint8)), 'jpg')


def RING(id_, cx, cy, r, t, labels=(), color=None):
    """cincin anchor tergambar + label mengorbit masuk. labels = [(teks, sudut_derajat, t)]. Kembalikan (body, js)."""
    col = color or PAL['ACC']
    b = (f'<svg class="layer" viewBox="0 0 1080 1920" width="1080" height="1920" data-layout-ignore><g id="{id_}" style="transform-origin:{cx}px {cy}px">'
         f'<circle id="{id_}-c" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round"/>'
         f'<circle cx="{cx}" cy="{cy}" r="{r + 34}" fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="4 14" opacity=".6"/></g></svg>')
    L_ = 2 * math.pi * r
    js = (f'tl.set("#{id_}-c", {{ strokeDasharray: {L_:.0f}, strokeDashoffset: {L_:.0f} }}, 0);\n'
          f'tl.to("#{id_}-c", {{ strokeDashoffset: 0, duration: 0.9, ease: "power3.inOut" }}, L({t}));\n'
          f'tl.set("#{id_}", {{ rotation: -40, scale: 0.9 }}, 0); tl.to("#{id_}", {{ rotation: 30, duration: 4.6, ease: "none" }}, L({t}));\n'
          f'tl.to("#{id_}", {{ scale: 1, duration: 0.9, ease: "power3.out" }}, L({t}));\n')
    for i, (tx, ang, tt) in enumerate(labels):
        a = math.radians(ang)
        x, y = cx + (r + 34) * math.cos(a), cy + (r + 34) * math.sin(a)
        b += (f'<div id="{id_}-l{i}" style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;transform:translate(-50%,-50%);'
              f'background:{PAL["HI"]};color:{PAL["INK"]};font-weight:800;font-size:34px;padding:8px 18px;border-radius:40px;white-space:nowrap">{_html.escape(tx)}</div>')
        js += (f'tl.set("#{id_}-l{i}", {{ opacity: 0, x: {-60 * math.cos(a):.0f}, y: {-60 * math.sin(a):.0f} }}, 0);\n'
               f'tl.to("#{id_}-l{i}", {{ opacity: 1, x: 0, y: 0, duration: 0.3, ease: "expo.out" }}, L({tt}));\n')
    return b, js


def ARC_WIPE(id_, color=None):
    """arc wipe masuk: stroke tebal menyapu, isi berganti di bawahnya, stroke bersih. Taruh PALING ATAS di body."""
    b = (f'<svg class="arc" viewBox="0 0 1080 1920" width="1080" height="1920" data-layout-ignore style="z-index:50">'
         f'<path id="{id_}" d="M-260 140 C 260 520, 820 1180, 1360 1820" fill="none" stroke="{color or PAL["ACC"]}" stroke-width="520" stroke-linecap="round"/></svg>')
    js = (f'const A_{id_.replace("-", "_")} = 2600; tl.set("#{id_}", {{ strokeDasharray: 2600, strokeDashoffset: 2600 }}, 0);\n'
          f'tl.to("#{id_}", {{ strokeDashoffset: 0, duration: 0.34, ease: "power2.inOut" }}, 0.01);\n'
          f'tl.to("#{id_}", {{ strokeDashoffset: -2600, duration: 0.42, ease: "power3.out" }}, 0.36);\n')
    return b, js


def ORN(kind, l, top, size, color=None):
    """ornamen melayang: 'ast' asterisk 3 garis / 'star' bintang 4 sudut."""
    c = color or PAL['HI']
    if kind == 'ast':
        g = f'<g stroke="{c}" stroke-width="7" stroke-linecap="round"><path d="M0-28 L1 27"/><path d="M-25-13 L24 14"/><path d="M-24 15 L26-12"/></g>'
        vb = '-35 -35 70 70'
    else:
        g = f'<path d="M0-26 C3-6 6-3 26 0 C6 3 3 6 0 26 C-3 6-6 3-26 0 C-6-3-3-6 0-26Z" fill="{c}"/>'
        vb = '-28 -28 56 56'
    return f'<svg class="orn" data-qc-ignore style="left:{l}px;top:{top}px" width="{size}" height="{size}" viewBox="{vb}">{g}</svg>'


def scene(id_, start, dur, world, body, js='', extra_css=''):
    """world: 'paper' (kertas + grid titik + vinyet) / 'dark' (INK + grid pudar) / 'acc' (warna penuh ACC)."""
    p = dict(PAL, INK_RGB=_rgb(PAL['INK']), PAPER_RGB=_rgb(PAL['PAPER']), ACC_RGB=_rgb(PAL['ACC']),
             ACC_HI=B.mix(PAL['ACC'], '#ffffff', .3))
    css = B.tok(CSS + extra_css, p).replace('.SC', '.' + id_)
    if world == 'paper':
        tex = B.duotone(PAPER_TEX, B.mix(PAL['PAPER'], PAL['INK'], .08), PAL['PAPER'], contrast=.5)
        bg = f'<div class="bg"><img src="{tex}" alt=""></div><div class="grid"></div><div class="vig"></div>'
        base = PAL['PAPER']
    elif world == 'dark':
        bg = '<div class="grid lite"></div>'
        base = PAL['INK']
    else:
        bg = '<div class="grid lite"></div>'
        base = PAL['ACC']
    html = f"""<template>
  <style>
{css}
  </style>
  <div id="root" data-composition-id="{id_}" data-width="1080" data-height="1920">
    <div class="{id_}" style="background:{base}">
      {bg}
      <div class="cam" id="{id_}-cam">
{body}
      </div>
    </div>
  </div>
  <script>
    (function () {{
{B.fmt(PRELUDE.replace('%%', '%'), start=start, id=id_, dur=dur, js=js)}
    }})();
  </script>
</template>
"""
    B.write_scene(id_, start, dur, html)


# ------------------------------------------------------------------ demo
def demo(start=0.0):
    """2 adegan ±6,6 dtk: hook tinta hantu + coret + banjir warna -> (arc wipe) dunia gelap: grafik + roda angka."""
    use(DEMO_PAL)
    P = PAL
    a, b = round(start, 2), round(start + 3.4, 2)
    body = (ROW('lead', 300, [('Kuliah', a + .2), ('sambil', a + .4), ('kerja', a + .6), ('itu', a + .8)], ghost=True)
            + ROW('big', 380, [('MUSTAHIL?', a + 1.0)], ghost=True, style='font-size:150px')
            + STRIKE('d05a-x', 110, 466, 860, a + 1.6)
            + ORN('ast', 880, 640, 64) + ORN('star', 120, 700, 50, P['ACC'])
            + PRINT('d05a-ph', photo_halftone('assets/demo/s05/books.jpg', 700, 520), 220, 760, 640, 470, -4, 'Tumpukan buku (halftone)')
            + FLOOD('d05a-fl', a + 1.9, 970, 466,
                    PUNCH('SALAH.', a + 1.95, 236, top=760) + ROW('ital', 1010, [('banyak yang bisa', a + 2.3)], color=P['HI'], style='font-size:96px')
                    + ORN('ast', 860, 620, 64, P['HI']) + ORN('star', 150, 1240, 54, P['PAPER'])))
    js = (f'tl.set("#d05a-cam", {{ transformOrigin: "50% 45%" }}, 0);\n'
          f'tl.to("#d05a-cam", {{ scale: 1.04, y: 24, duration: 0.7, ease: "power2.inOut" }}, L({a + .9}));\n'
          f'tl.set("#d05a-ph", {{ opacity: 0, y: 60, rotation: 6 }}, 0); tl.to("#d05a-ph", {{ opacity: 1, y: 0, rotation: -4, duration: 0.5, ease: "power4.out" }}, L({a + .3}));\n')
    scene('d05a', a, 3.4, 'paper', body, js)

    arc, arcjs = ARC_WIPE('d05b-arc')
    g, gjs = GRAPH('d05b-g', 860, [('KAMI', '9.436', 500, b + .9, True), ('B', '3.452', 210, b + 1.1, False), ('C', '3.318', 200, b + 1.3, False)],
                   b + .9, axis_t=b + .3, src='DATA CONTOH demo kit, bukan data nyata')
    body = (GRP(ROW('lead', 300, [('lulusan', b + .4), ('lolos', b + .55), ('seleksi', b + .7)], color=P['PAPER'])
                + ROW('big', 380, [('TERBANYAK', b + .85)], color=P['HI'], style='font-size:150px'), out=b + 2.0)
            + WHEEL_NUM(45, b + 2.1, 230, 'ke-', top=360)
            + g + ORN('ast', 930, 700, 60) + ORN('star', 110, 690, 48, P['PAPER']) + arc)
    js = gjs + arcjs + f'tl.fromTo("#d05b-g", {{ scale: 1, y: 30 }}, {{ scale: 1.05, y: 0, duration: 3.2, ease: "power1.inOut", transformOrigin: "60% 30%", immediateRender: false }}, 0.3);\n'
    scene('d05b', b, 3.2, 'dark', body, js)
    return b + 3.2
