"""S11 — Tutorial langkah demi langkah, kartu UI terang (DISETUJUI Afiq, proyek tutorial-ui v3 2026-11-27).

Grammar: satu kanvas tanpa cut keras, latar gradien terang tanpa tekstur. Tiap langkah: chip "LANGKAH n / N",
lead kecil + kata kunci Inter Display 900 bergradien dengan penanda tumbuh, titik progres 5 di kanan atas,
kartu UI tiruan 3D (form, daftar, tombol) dengan jari sentuh + riak + kilau 4 sudut, kamera di dalam kartu
zoom ke titik yang disentuh, ketik per huruf, konfeti saat berhasil. Bukti screenshot asli di kartu 3D.
Mesin dan palet sama dengan S14 (motion_kit + palet peran): lihat s14_tipografi_grid.py.

Palet = PERAN (sama dengan S14): BG INK DARK ACC ACC2 HI.

Pakai di build/gen.py:
    from styles import _base as B, s11_tutorial_langkah as S
    B.init(__file__); K = S.use(dict(BG=..., INK=..., DARK=..., ACC=..., ACC2=..., HI=...))
    body = S.HEAD3(1, 'Buka aplikasi lalu', 'daftar akun', 4.2, 4.6, of=5) + S.DOTS5(0) + ...
    S.scene('s1', 4.0, 6.2, 'light', body, js, enter='arc', extra_css=S.CSS_EXTRA)
"""
import json

from . import _base as B
from . import s14_tipografi_grid as S14

DEMO_PAL = dict(BG='#F7F6FB', INK='#17142A', DARK='#1A1530', ACC='#5B3DF5', ACC2='#9A7BFF', HI='#FFD84D')
PAL = S14.PAL
K = S14.K
scene = S14.scene

CSS_EXTRA = """
.SC .dots5 { position:absolute; top:256px; height:22px; }
.SC .dots5 b { position:absolute; top:0; height:22px; width:22px; border-radius:11px; background:rgba(@ACC_RGB@,.22); }
.SC.dk .dots5 b { background:rgba(255,255,255,.28); }
.SC .dots5 b.on, .SC .dots5 b.cur { background:linear-gradient(100deg,@G0@,@ACC2@); }
.SC .dots5 b.cur { width:62px; }
"""


def use(pal=None):
    k = S14.use(dict(DEMO_PAL, **(pal or {})))
    return k


def css(id_):
    p = dict(PAL, ACC_RGB=S14._rgb(PAL['ACC']), G0=K.PAL['G0'])
    return B.tok(CSS_EXTRA, p).replace('.SC', '.' + id_)


def DOTS5(i, n=5):
    b, x = '', 0
    for k in range(n):
        cls = 'cur' if k == i else ('on' if k < i else '')
        b += f'<b class="{cls}" style="left:{x}px"></b>'
        x += (62 if k == i else 22) + 12
    return f'<div class="dots5" data-qc-ignore style="left:{1000 - x + 12}px;width:{x - 12}px">{b}</div>'


def HEAD3(n, lead, kw, t_lead, t_kw, of=5, kwmax=150, color=None, lead_color=None, label='LANGKAH'):
    size = K.fit(kw, 900, kwmax)
    kc = f'color:{color}' if color else ''
    kcls = '' if color else 'grad'
    return (f'<div class="chip" style="left:80px;top:244px">{K.MK(f"{label} {n:02d} / {of:02d}", t_lead - 0.1)}</div>'
            f'<div class="lead" style="top:322px;color:{lead_color or PAL["INK"]}">{K.MK(lead, t_lead)}</div>'
            f'<div class="kw big" style="top:384px;font-size:{size}px;{kc}"><span class="hlw bi" data-t="{t_kw}"><span class="{kcls}">{kw}</span>'
            f'<i class="hlb" data-qc-ignore data-t="{t_kw + 0.25}"></i></span></div>')


def TAPFX(taps):
    """riak + 3 kilau per sentuhan [(t, x, y)] (koordinat di dalam kartu)."""
    fx = ''
    for t, x, y in taps:
        fx += f'<div class="rip" data-t="{t}" style="left:{x}px;top:{y}px"></div>'
        for k, (dx, dy, s) in enumerate([(-62, -48, 32), (58, -56, 26), (66, 34, 20)]):
            fx += f'<div class="spk" data-t="{t + 0.04 * k}" style="left:{x + dx - s // 2}px;top:{y + dy - s // 2}px;width:{s}px;height:{s}px">{K.STAR}</div>'
    return fx


def FLY(sel, rx, ry, t_in, dur, rx2=0, ry2=0, y0=90):
    """kartu 3D: naik masuk lalu berputar pelan sepanjang langkah."""
    return f"""
gsap.set("{sel}", {{ transformPerspective: 1500, rotationX: {rx}, rotationY: {ry}, y: {y0}, autoAlpha: 0, transformOrigin: "50% 45%" }});
tl.to("{sel}", {{ y: 0, autoAlpha: 1, duration: 0.6, ease: "power3.out" }}, L({t_in}));
tl.to("{sel}", {{ rotationX: {rx2}, rotationY: {ry2}, duration: {dur}, ease: "sine.inOut" }}, L({t_in}));
"""


def touchjs(sel, taps):
    return f'touch("{sel}", {json.dumps([[t, x, y] for t, x, y in taps])});\n'


def demo(start=0.0):
    """2 langkah ±6 dtk: form diisi + dicentang + tombol berhasil -> daftar pilihan disentuh (push)."""
    use()
    a, b = start, start + 3.3
    P = PAL
    cw, ch = 860, 560
    nm = K.TYPE('Nama Kamu', a + .7, 0.06)
    inner = f"""
        <div class="lbl" style="left:40px;top:30px">Nama lengkap</div>
        <div class="fld" id="d11a-f1" style="left:34px;top:68px;width:792px;height:100px;line-height:100px">{nm}</div>
        <div class="u" id="d11a-cb" style="left:40px;top:212px;width:60px;height:60px;border-radius:18px;box-shadow:inset 0 0 0 4px #9AA3B2"></div>
        <div class="u" id="d11a-ck" style="left:48px;top:220px;width:44px;height:44px;color:#fff">{B.icon('check')}</div>
        <div class="u" style="left:124px;top:220px;font-weight:600;font-size:32px;color:#3A4352;white-space:nowrap">Saya setuju Syarat &amp; Ketentuan</div>
        <div class="btn" id="d11a-btn" style="left:34px;top:330px;width:792px;height:108px;line-height:108px;font-size:42px">Daftar</div>
        <div class="btn ok" id="d11a-btn2" style="left:34px;top:330px;width:792px;height:108px;line-height:108px;font-size:42px">Akun berhasil dibuat</div>
"""
    taps = [(a + .55, 430, 118), (a + 1.6, 70, 242), (a + 2.3, 430, 384)]
    body = f"""
      {HEAD3(1, 'Isi formulir', 'daftar akun', a + .1, a + .3)}{DOTS5(0)}
      <div class="tilt" id="d11a-tilt" style="left:110px;top:720px;width:{cw}px;height:{ch}px"><div class="card" style="left:0;top:0;width:{cw}px;height:{ch}px">
        <div class="u" id="d11a-ci" style="left:0;top:0;width:{cw}px;height:{ch}px">{inner}{TAPFX(taps)}<div class="touch" id="d11a-f" data-qc-ignore></div></div></div></div>
      {K.CONF('d11a', 540, 1250, a + 2.35, 24, 480, 360, 7)}
      {K.blob('d11a', -200, 1280, 520, '#9CC8FF', .45)}{K.star('d11a', 950, 210, 50, P['ACC2'], .8)}
"""
    js = FLY('#d11a-tilt', 18, 10, a + .15, 3.0, 2, -3) + f"""
gsap.set("#d11a-btn2, #d11a-ck", {{ autoAlpha: 0 }});
tl.to("#d11a-f1", {{ boxShadow: "inset 0 0 0 4px {P['ACC']}", duration: 0.1 }}, L({a + .55}));
tl.set("#d11a-ck", {{ autoAlpha: 1 }}, L({a + 1.6})); tl.to("#d11a-cb", {{ backgroundColor: "{P['ACC']}", boxShadow: "inset 0 0 0 4px {P['ACC']}", duration: 0.1 }}, L({a + 1.6}));
tl.set("#d11a-btn", {{ autoAlpha: 0 }}, L({a + 2.3})); tl.set("#d11a-btn2", {{ autoAlpha: 1 }}, L({a + 2.3}));
{touchjs('#d11a-f', taps)}
zoomc("#d11a-ci", 430, 280, 300, 250, 1.06, {a + 1.2}, 0.5);
zoomc("#d11a-ci", 430, 280, 430, 280, 1.0, {a + 2.0}, 0.4);
"""
    scene('d11a', a, 3.3, 'light', body, js, extra_css=css('d11a'))

    rows = [('mail', 'Verifikasi email', b + .5), ('user', 'Lengkapi profil', b + .7), ('gift', 'Tukar kode undangan', b + .9)]
    rh = ''.join(f'<div class="row3 pop" id="d11b-r{i}" data-t="{t}" style="top:{40 + i * 120}px"><div class="i">{B.icon(ic)}</div><div class="t2">{tx}</div><div class="c">{B.icon("chevron-right")}</div></div>'
                 for i, (ic, tx, t) in enumerate(rows))
    taps = [(b + 1.7, 290, 328)]
    body = f"""
      {HEAD3(2, 'Lalu pilih', 'tukar kode', b + .15, b + .35)}{DOTS5(1)}
      <div class="tilt" id="d11b-tilt" style="left:250px;top:760px;width:580px;height:440px"><div class="card" style="left:0;top:0;width:580px;height:440px">
        <div class="u" id="d11b-ci" style="left:0;top:0;width:580px;height:440px">{rh}{TAPFX(taps)}<div class="touch" id="d11b-f" data-qc-ignore></div></div></div></div>
      {K.blob('d11b', 700, 1300, 520, '#9CC8FF', .45)}{K.star('d11b', 70, 690, 40, P['ACC'], .7)}
"""
    js = FLY('#d11b-tilt', 10, -16, b + .3, 2.6, 0, 6) + f"""
{touchjs('#d11b-f', taps)}
tl.to("#d11b-r2", {{ backgroundColor: "{K.PAL['PILL']}", duration: 0.12 }}, L({b + 1.7}));
"""
    scene('d11b', b, 2.7, 'light', body, js, enter='pushX', extra_css=css('d11b'))
    return b + 2.7
