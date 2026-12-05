"""S7 — Arsip gelap ke terang + halation (DISETUJUI Afiq v1 "oke bagus", proyek arsip-glow 2026-11-18).

Grammar: dunia malam (radial gelap + debu cahaya melayang + vinyet). Kata kunci League Gothic huruf besar BERCAHAYA
(glow HI) bergantian dengan kalimat Playfair italic bercahaya ACC; teks masuk show (naik), slam (skala turun),
keluar hide (naik + hilang). Kalender bercahaya berjejer di kedalaman 3D, kamera MENEMBUS satu per satu (tahun
berganti). Foto cetak duotone berbingkai kertas + label mono. Bingkai NEON berkedip berisi kutipan bergaris tepi.
Siluet orang (tepi cahaya rim) berjalan di tempat dengan jejak kaki menyala. Titik cahaya mekar -> layar putih ->
dunia terang: siluet BERUBAH jadi orang asli + logo + kata kunci + garis sorot. Pasca-render: scripts/halation.sh.

Palet = PERAN (dari BRIEF): DARK malam · LIGHT dunia terang/kertas · INK teks di terang · ACC glow kalimat, neon
garis kalender, rim · HI glow kata kunci, titik, jejak, garis sorot.

Pakai di build/gen.py:
    from styles import _base as B, s07_arsip_glow as S
    B.init(__file__); S.use(dict(DARK=..., LIGHT=..., INK=..., ACC=..., HI=...))
    body = S.T('s1-a', 'it gc', 286, 78, 'Coba ingat-ingat,') + S.CAL3D('s1', ['2024', '2025', '2026'], 'STATUS: BELUM')
    S.scene('s1', 0, 5.7, body, js)   # js: show/slam/hide/flick(tl, sel, t_absolut), T(t), motes
    B.index(total, bg=S.PAL['DARK'])
Orang: SIL(cutout) membuat siluet + rim dari cutout PNG ber-alpha (foto orang asli untuk konten kampus, lessons D1).
"""
import html as _html

from . import _base as B

DEMO_PAL = dict(DARK='#1A0B24', LIGHT='#FFF6EC', INK='#3A1240', ACC='#C026D3', HI='#FFB547')
PAL = dict(DEMO_PAL)
FONTS = [('League Gothic', 'LeagueGothic.ttf', 400, 'normal'), ('Playfair Display', 'PlayfairDisplay-Italic-VF.ttf', 700, 'italic'),
         ('JetBrains Mono', 'JetBrainsMono-VF.ttf', 700, 'normal')]


def use(pal=None):
    PAL.clear()
    PAL.update(DEMO_PAL)
    PAL.update(pal or {})
    B.use_fonts(FONTS)
    return PAL


def _rgb(h):
    return ','.join(str(int(h.lstrip('#')[i:i + 2], 16)) for i in (0, 2, 4))


CSS = """
.SC{position:absolute;inset:0;overflow:hidden;font-family:'League Gothic',sans-serif;color:@LIGHT@;background:radial-gradient(ellipse 90% 70% at 50% 42%,@DARK_HI@ 0%,@DARK@ 60%,@DARK_LO@ 100%)}
.SC .fill{position:absolute;inset:0}
.SC .tx{position:absolute;left:65px;width:950px;text-align:center}
.SC .big{font-family:'League Gothic',sans-serif;font-weight:400;text-transform:uppercase;line-height:.96;letter-spacing:.005em;white-space:nowrap}
.SC .it{font-family:'Playfair Display',serif;font-style:italic;font-weight:700;line-height:1.08;font-variant-numeric:lining-nums}
.SC .mono{font-family:'JetBrains Mono',monospace;font-weight:700;letter-spacing:.04em;text-transform:uppercase}
.SC .gy{color:@HI@;text-shadow:0 0 6px rgba(@HI_RGB@,.9),0 0 30px rgba(@HI_RGB@,.6),0 0 86px rgba(@HI_RGB@,.42)}
.SC .gc{color:@LIGHT@;text-shadow:0 0 8px rgba(@LIGHT_RGB@,.55),0 0 34px rgba(@ACC_RGB@,.95),0 0 96px rgba(@ACC_RGB@,.7)}
.SC .dot{position:absolute;width:30px;height:30px;border-radius:50%;background:@HI@;box-shadow:0 0 12px 4px rgba(@HI_RGB@,.95),0 0 60px 22px rgba(@HI_RGB@,.5),0 0 150px 60px rgba(@HI_RGB@,.2)}
.SC .print{position:absolute;background:@LIGHT@;padding:16px 16px 58px;box-shadow:0 24px 50px rgba(0,0,0,.7),0 0 46px rgba(@ACC_RGB@,.55)}
.SC .print img{display:block;width:100%;height:100%;object-fit:cover}
.SC .tag{position:absolute;left:18px;bottom:9px;font:700 30px/1.3 'JetBrains Mono',monospace;color:@INK@;letter-spacing:.03em}
.SC .vig{position:absolute;inset:0;background:radial-gradient(ellipse 72% 62% at 50% 46%,rgba(@DARK_RGB@,0) 52%,rgba(@DARK_LO_RGB@,.72) 100%)}
.SC .stage{position:absolute;inset:0;perspective:1050px;perspective-origin:50% 44%;overflow:hidden}
.SC .cam3{position:absolute;inset:0;transform-style:preserve-3d}
.SC .cal{position:absolute;left:220px;top:470px;width:640px;height:780px;background:linear-gradient(180deg,@CAL1@,@CAL2@);border:4px solid @LIGHT@;box-shadow:0 0 22px rgba(@LIGHT_RGB@,.5),0 0 80px rgba(@ACC_RGB@,.95),0 0 190px rgba(@ACC_RGB@,.55)}
.SC .cal .rings{position:absolute;left:70px;right:70px;top:-26px;height:52px;display:flex;justify-content:space-between}
.SC .cal .rings i{width:22px;height:52px;border-radius:12px;background:@LIGHT@;box-shadow:0 0 16px rgba(@LIGHT_RGB@,.8)}
.SC .cal .yr{position:absolute;left:0;right:0;top:50px;text-align:center;font-size:270px;line-height:1;color:@LIGHT@;text-shadow:0 0 10px rgba(@LIGHT_RGB@,.7),0 0 44px @ACC@,0 0 110px rgba(@ACC_RGB@,.8)}
.SC .cal .grid{position:absolute;left:62px;right:62px;top:345px;display:grid;grid-template-columns:repeat(7,1fr);gap:20px 0;justify-items:center}
.SC .cal .grid b{width:18px;height:18px;border-radius:50%;background:rgba(@LIGHT_RGB@,.34)}
.SC .cal .grid b.on{background:@HI@;box-shadow:0 0 10px 4px rgba(@HI_RGB@,.95),0 0 44px 16px rgba(@HI_RGB@,.55)}
.SC .cal .st{position:absolute;left:34px;right:34px;bottom:30px;height:86px;background:@HI@;color:@INK@;font:800 38px/86px 'JetBrains Mono',monospace;text-align:center;letter-spacing:.02em;box-shadow:0 0 26px rgba(@HI_RGB@,.8),0 0 80px rgba(@HI_RGB@,.4)}
.SC .neon{position:absolute;border:6px solid @ACC@;box-shadow:0 0 14px @ACC@,0 0 60px rgba(@ACC_RGB@,.95),inset 0 0 60px rgba(@ACC_RGB@,.5)}
.SC .nl{position:absolute;left:0;right:0;text-align:center;color:transparent;-webkit-text-stroke:4px @HI@;text-shadow:0 0 12px rgba(@HI_RGB@,.95),0 0 44px rgba(@HI_RGB@,.75),0 0 120px rgba(@HI_RGB@,.5)}
.SC .hero{position:absolute;height:auto}
.SC .herow{position:absolute;left:0;top:0;width:1080px;height:1920px}
.SC .floor{position:absolute;left:0;right:0;height:420px;background:linear-gradient(180deg,rgba(@DARK_RGB@,0),@DARK@ 40%)}
.SC .ftw{position:absolute;width:70px;height:128px}
.SC .ftw svg{width:100%;height:100%;fill:@HI@;filter:drop-shadow(0 0 10px rgba(@HI_RGB@,.95)) drop-shadow(0 0 30px rgba(@HI_RGB@,.6))}
.SC .mir{transform:scaleX(-1)}
.SC .light{position:absolute;inset:0;background:radial-gradient(ellipse 80% 60% at 50% 45%,#ffffff 0%,@LIGHT@ 55%,@LIGHT_LO@ 100%)}
.SC .halo{position:absolute;left:0;width:1080px;height:1080px;background:radial-gradient(closest-side,rgba(@HI_RGB@,.85),rgba(@HI_RGB@,.34) 52%,rgba(@HI_RGB@,0) 100%)}
.SC .bloom{position:absolute;width:200px;height:200px;margin:-100px;border-radius:50%;background:radial-gradient(closest-side,@LIGHT@ 0 34%,@HI@ 62%,rgba(@HI_RGB@,0) 100%)}
.SC .wash{position:absolute;inset:0;background:@LIGHT@}
.SC .bl{color:@ACC@;text-shadow:0 0 26px rgba(@ACC_RGB@,.42)}
.SC .nv{color:@INK@}
.SC .mark{position:absolute;height:15px;background:@HI@;box-shadow:0 0 24px rgba(@HI_RGB@,.9);transform-origin:0 50%}
"""

PRELUDE = """
const S=%(start)s;const T=t=>Math.max(0,t-S);
const host=document.querySelector('[data-composition-id="%(id)s"]')||document;
const show=(tl,sel,t,o={})=>tl.fromTo(sel,{autoAlpha:0,y:o.y??42},{autoAlpha:1,y:0,duration:o.d??.3,ease:o.e??'power3.out',immediateRender:false},T(t));
const slam=(tl,sel,t,o={})=>tl.fromTo(sel,{autoAlpha:0,scale:o.s??1.2},{autoAlpha:1,scale:1,duration:o.d??.2,ease:'power4.out',immediateRender:false},T(t));
const hide=(tl,sel,t,o={})=>tl.to(sel,{autoAlpha:0,y:o.y??-26,duration:o.d??.14,ease:'power2.in'},T(t));
const flick=(tl,sel,t)=>[[0,1],[.05,.15],[.09,1],[.15,.3],[.2,1]].forEach(k=>tl.set(sel,{autoAlpha:k[1]},T(t)+k[0]));
const FOOT='<svg viewBox="0 0 70 128" aria-hidden="true"><ellipse cx="36" cy="82" rx="27" ry="42"/><ellipse cx="13" cy="28" rx="10" ry="13"/><ellipse cx="30" cy="16" rx="9" ry="12"/><ellipse cx="46" cy="19" rx="8" ry="10"/><ellipse cx="59" cy="29" rx="7" ry="9"/></svg>';
function motes(hostId,n,seed,dur){let s=seed;const r=()=>{s=(s*16807)%%2147483647;return s/2147483647};const h=host.querySelector('#'+hostId),out=[];for(let i=0;i<n;i++){const d=document.createElement('i'),z=2+r()*5;d.style.cssText='position:absolute;left:'+(r()*1080)+'px;top:'+(r()*1920)+'px;width:'+z+'px;height:'+z+'px;border-radius:50%%;background:'+(i%%3?'%(light)s':'%(hi)s')+';opacity:'+(.16+r()*.36)+';box-shadow:0 0 '+(z*3)+'px '+z+'px rgba(%(hi_rgb)s,.22)';h.appendChild(d);out.push([d,-30-r()*90,(r()-.5)*60]);}return tl=>out.forEach(a=>tl.to(a[0],{y:a[1],x:a[2],duration:dur,ease:'none'},0));}
host.querySelectorAll('.ftw').forEach(f=>f.innerHTML=FOOT);
host.querySelectorAll('.cal .grid').forEach((g,k)=>{let h='';for(let i=0;i<28;i++)h+='<b class="'+(i===(9+k*5)%%28?'on':'')+'"></b>';g.innerHTML=h;});
const tl=gsap.timeline({paused:true});
motes("%(id)s-m",26,%(seed)s,%(dur)s)(tl);
%(js)s
tl.set({},{},%(dur)s-0.01);
window.__timelines["%(id)s"]=tl;
"""


def T(id_, cls, top, size, text, extra=''):
    """teks: cls 'big gy' (kata kunci glow HI) / 'it gc' (kalimat glow ACC) / 'big bl' / 'it nv' (dunia terang)."""
    return f'<div class="tx {cls}" id="{id_}" style="top:{top}px;font-size:{size}px;{extra}">{_html.escape(text)}</div>'


def CAL3D(id_, years, status, gap=1250):
    """kalender bercahaya berjejer ke belakang (z). Kembalikan (body, js_set, js_fly(t0, step)).
    Kamera menembus: tl.to('#<id>-cam3', {z: k*gap}) per tahun; kalender yang dilewati dimatikan."""
    n = len(years)
    cals = ''.join(f'<div class="cal" data-layout-allow-overlap id="{id_}-c{k}"><div class="rings"><i></i><i></i><i></i><i></i></div>'
                   f'<div class="yr" data-layout-allow-overlap>{_html.escape(str(y))}</div><div class="grid"></div><div class="st">{_html.escape(status)}</div></div>'
                   for k, y in reversed(list(enumerate(years))))
    body = f'<div class="stage"><div class="cam3" id="{id_}-cam3">{cals}</div></div>'
    off = [(0, 0, 0), (150, -40, -12), (-210, 30, 12), (0, 0, 0), (150, -40, -12)]
    js = ''.join(f'gsap.set("#{id_}-c{k}",{{z:{-gap * k},x:{off[k % 5][0]},y:{off[k % 5][1]},rotationY:{off[k % 5][2]}}});' for k in range(1, n))

    def fly(t0, step=.4):
        s = f'tl.fromTo("#{id_}-cam3",{{z:-210,rotationZ:-1.2}},{{z:-40,rotationZ:.4,duration:{max(.3, t0 - .05):.2f},ease:"sine.inOut"}},0);\n'
        for k in range(1, n):
            t = t0 + (k - 1) * step
            ox, oy = off[k % 5][:2]
            s += (f'tl.to("#{id_}-cam3",{{z:{gap * k - 40},x:{-ox},y:{-oy},rotationZ:{.8 if k % 2 else -.8},duration:{step:.2f},ease:"power2.inOut"}},T({t}));'
                  f'tl.to("#{id_}-c{k - 1}",{{autoAlpha:0,duration:.1}},T({t + step * .55:.2f}));\n')
        return s
    return body, js, fly


def PRINT(id_, src_rel, l, top, w, h, rot=-3, tag='', alt=''):
    """foto cetak duotone berbingkai + label mono (src dari B.duotone(foto, DARK, LIGHT))."""
    tg = f'<div class="tag">{_html.escape(tag)}</div>' if tag else ''
    return f'<div class="print" id="{id_}" style="left:{l}px;top:{top}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)"><img src="{src_rel}" alt="{_html.escape(alt)}">{tg}</div>'


def NEON(id_, l, top, w, h, lines):
    """bingkai neon + kutipan bergaris tepi. lines = [(id, teks, top, size)]; nyalakan dengan flick(tl, '#id', t)."""
    q = ''.join(f'<div class="nl big" id="{i}" style="top:{tp}px;font-size:{s}px">{_html.escape(tx)}</div>' for i, tx, tp, s in lines)
    return f'<div class="neon" id="{id_}" style="left:{l}px;top:{top}px;width:{w}px;height:{h}px">{q}</div>'


def SIL(cutout_rel, rim_color=None):
    """cutout orang -> (siluet gelap, rim bercahaya) PNG palet. Orang asli = cutout itu sendiri."""
    sil = B.tint(cutout_rel, B.mix(PAL['DARK'], '#000000', .35))
    rim = B.tint(cutout_rel, rim_color or PAL['ACC'], blur=10)
    return sil, rim


def HERO(id_, cutout_rel, l, top, w, alt='Siluet orang'):
    """siluet + rim bertumpuk (rim di belakang). Ukuran: lebar w, tinggi ikut gambar."""
    sil, rim = SIL(cutout_rel)
    from PIL import Image
    im = Image.open(f'{B.ROOT}/{rim}')
    s0 = Image.open(B.asset(cutout_rel))
    pad = (im.width - s0.width) / 2 * w / s0.width
    h = w * s0.height / s0.width
    m = f'linear-gradient(#000 {top + h * .76:.0f}px,transparent {top + h * .9:.0f}px)'   # kaki memudar ke lantai (siluet + rim sekaligus)
    return (f'<div class="herow" style="-webkit-mask-image:{m};mask-image:{m}">'
            f'<img class="hero" id="{id_}-r" src="{rim}" alt="" style="left:{l - pad:.0f}px;top:{top - pad:.0f}px;width:{w + 2 * pad:.0f}px">'
            f'<img class="hero" id="{id_}-h" src="{sil}" alt="{_html.escape(alt)}" style="left:{l}px;top:{top}px;width:{w}px"></div>')


def WALK(id_, hero_sel, t0, dur, x=420, top=1560):
    """jejak kaki menyala bergantian + badan naik-turun (jalan di tempat). Kembalikan (body, js)."""
    b = f'<div class="ftw" id="{id_}-fl" style="left:{x}px;top:{top}px"></div><div class="ftw mir" id="{id_}-fr" style="left:{x + 170}px;top:{top}px"></div>'
    n = int(dur / .25)
    js = f'tl.fromTo("{hero_sel}",{{y:0}},{{y:-16,duration:.25,ease:"sine.inOut",repeat:{n - 1},yoyo:true,immediateRender:false}},T({t0}));\n'
    js += f'for(let i=0;i<{n};i++){{const t=T({t0})+i*.25,a=i%2?"#{id_}-fl":"#{id_}-fr",b=i%2?"#{id_}-fr":"#{id_}-fl";tl.set(a,{{autoAlpha:1}},t);tl.set(b,{{autoAlpha:.14}},t);}}\n'
    return b, js


def REVEAL(id_, cutout_rel, t, cx=540, cy=640, full_left=-120, full_top=640, full_w=1320, halo_top=760, alt='Orang asli'):
    """titik mekar -> layar putih -> dunia terang dengan orang asli (siluet hilang). Kembalikan (body_bawah, body_atas, js).
    body_bawah diletakkan SEBELUM HERO, body_atas SESUDAHnya (bloom + wash menutupi siluet)."""
    low = (f'<div class="fill" id="{id_}-light"><div class="light"></div><div class="halo" style="top:{halo_top}px"></div>'
           f'<img id="{id_}-full" src="{cutout_rel}" alt="{_html.escape(alt)}" style="position:absolute;left:{full_left}px;top:{full_top}px;width:{full_w}px;height:auto;max-width:none"></div>')
    top = (f'<div class="dot" id="{id_}-dot" style="left:{cx - 15}px;top:{cy - 15}px"></div>'
           f'<div class="bloom" id="{id_}-bloom" style="left:{cx}px;top:{cy}px"></div><div class="wash" id="{id_}-wash"></div>')
    js = (f'gsap.set("#{id_}-light,#{id_}-wash",{{autoAlpha:0}});gsap.set("#{id_}-bloom",{{scale:.04}});\n'
          f'tl.to("#{id_}-bloom",{{scale:26,duration:.46,ease:"power3.in"}},T({t}));\n'
          f'tl.to("#{id_}-wash",{{autoAlpha:1,duration:.1,ease:"none"}},T({t + .32}));\n'
          f'tl.set("#{id_}-light",{{autoAlpha:1}},T({t + .52}));tl.set("#{id_}-dot,#{id_}-bloom",{{autoAlpha:0}},T({t + .52}));\n'
          f'tl.to("#{id_}-wash",{{autoAlpha:0,duration:.6,ease:"power2.out"}},T({t + .54}));\n'
          f'tl.fromTo("#{id_}-full",{{scale:1.12,y:70}},{{scale:1,y:0,duration:1.5,ease:"power3.out",immediateRender:false}},T({t + .52}));\n')
    return low, top, js


def MARK(id_, l, top, w, t):
    """garis sorot HI di bawah kata kunci (dunia terang)."""
    return (f'<div class="mark" id="{id_}" style="left:{l}px;top:{top}px;width:{w}px"></div>',
            f'gsap.set("#{id_}",{{scaleX:0,autoAlpha:0}});tl.set("#{id_}",{{autoAlpha:1}},T({t}));tl.to("#{id_}",{{scaleX:1,duration:.3,ease:"power3.inOut"}},T({t}));\n')


def scene(id_, start, dur, body, js, vig=True, seed=11):
    p = dict(PAL, HI_RGB=_rgb(PAL['HI']), ACC_RGB=_rgb(PAL['ACC']), LIGHT_RGB=_rgb(PAL['LIGHT']), DARK_RGB=_rgb(PAL['DARK']),
             DARK_HI=B.mix(PAL['DARK'], PAL['ACC'], .22), DARK_LO=B.mix(PAL['DARK'], '#000000', .45),
             DARK_LO_RGB=_rgb(B.mix(PAL['DARK'], '#000000', .45)), LIGHT_LO=B.mix(PAL['LIGHT'], PAL['HI'], .25),
             CAL1=B.mix(PAL['ACC'], PAL['DARK'], .55), CAL2=B.mix(PAL['ACC'], PAL['DARK'], .8))
    css = B.tok(CSS, p).replace('.SC', '.' + id_)
    pre = B.fmt(PRELUDE.replace('%%', '%'), start=start, id=id_, dur=dur, js=js, seed=seed,
                light=PAL['LIGHT'], hi=PAL['HI'], hi_rgb=p['HI_RGB'])
    html = f"""<template>
<style>{css}</style>
<div id="root" data-composition-id="{id_}" data-width="1080" data-height="1920"><div class="{id_}">
  <div class="fill" id="{id_}-m"></div>
{body}
  {'<div class="vig"></div>' if vig else ''}
</div></div>
<script>
(function(){{
{pre}
}})();
</script>
</template>
"""
    B.write_scene(id_, start, dur, html)


# ------------------------------------------------------------------ demo
def demo(start=0.0):
    """2 adegan ±6,8 dtk: kalender 3D ditembus kamera + teks glow -> siluet jalan di tempat + neon berkedip ->
    titik mekar, layar putih, orang asli (stand-in patung CC0) di dunia terang + garis sorot."""
    use(DEMO_PAL)
    a, b = round(start, 2), round(start + 3.2, 2)
    cal, cset, fly = CAL3D('d07a', ['2024', '2025', '2026'], 'STATUS: MENUNDA')
    ph = B.duotone('assets/demo/s07/lamp_books.jpg', PAL['DARK'], PAL['LIGHT'])
    body = (cal + T('d07a-a', 'it gc', 286, 78, 'Coba ingat-ingat,') + T('d07a-c', 'big gy', 276, 178, 'Tahun berganti')
            + PRINT('d07a-p', ph, 610, 1330, 380, 300, 5, 'JAM 02.14', 'Lampu meja dan buku (duotone)'))
    js = (cset + 'gsap.set("#d07a-c",{autoAlpha:0});\n' + fly(a + 1.0, .45)
          + f'hide(tl,"#d07a-a",{a + .9});slam(tl,"#d07a-c",{a + 1.0});'
          + f'tl.fromTo("#d07a-p",{{autoAlpha:0,y:80,rotation:12}},{{autoAlpha:1,y:0,rotation:5,duration:.5,ease:"power4.out",immediateRender:false}},T({a + 1.9}));\n')
    scene('d07a', a, 3.2, body, js)

    cut = 'assets/demo/s07/walker.png'
    walk, wjs = WALK('d07b', '#d07b-body', b + .1, 1.6, 410, 1600)
    low, top, rjs = REVEAL('d07b', cut, b + 2.0, 540, 900, 250, 700, 580, 600, 'Orang berjalan (foto CC0)')
    mark, mjs = MARK('d07b-mk', 140, 560, 800, b + 3.0)
    body = (low + f'<div id="d07b-body">{HERO("d07b", cut, 320, 900, 440, "Siluet orang berjalan")}</div>'
            + '<div class="floor" style="top:1400px"></div>' + walk
            + NEON('d07b-neon', 44, 300, 992, 560, [('d07b-q1', 'Nanti saja', 40, 220), ('d07b-q2', 'tunggu siap.', 270, 200)])
            + top + T('d07b-d', 'big bl', 380, 196, 'Mulai sekarang') + mark)
    js = (wjs + 'gsap.set("#d07b-neon,#d07b-q1,#d07b-q2,#d07b-d",{autoAlpha:0});\n'
          + f'flick(tl,"#d07b-neon",{b + .2});flick(tl,"#d07b-q1",{b + .35});flick(tl,"#d07b-q2",{b + .8});\n'
          + f'[[0,.2],[.05,1],[.1,.12],[.14,0]].forEach(k=>tl.set("#d07b-neon",{{autoAlpha:k[1]}},T({b + 1.8})+k[0]));\n'
          + rjs + f'tl.set("#d07b-body,.d07b .ftw,.d07b .floor",{{autoAlpha:0}},T({b + 2.52}));slam(tl,"#d07b-d",{b + 2.7},{{s:1.12}});\n' + mjs)
    scene('d07b', b, 3.6, body, js, seed=37)
    return b + 3.6
