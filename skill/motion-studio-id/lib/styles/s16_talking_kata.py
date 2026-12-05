"""S16 — Talking head grammar kata-mengitari (DISETUJUI Afiq v3, proyek talking-kata 2026-12-03; sumber: arsip Drive).

Grammar: orang bicara (footage + matte) di tengah. Hampir tiap kata ucapan muncul TEPAT saat diucapkan, mengitari
badan, dalam 3 suara: putih Poppins SemiBold, aksen HI Poppins Black besar (masuk skala 1.5 + blur), script Playfair
italic (putih / HI). Frasa pembuka melengkung di jalur (textPath) dan tiap kata menyala saat diucapkan. Kata
RAKSASA League Gothic bergradasi + ekstrusi di BELAKANG orang (lapisan #behind, orang dari matte menutupinya).
Kamera: punch (skala kejut), shake, whip (geser + blur antar lokasi), bw sesaat, flash HI, light leak. Latar gelap
blur sesaat di awal dan di momen penekanan. Dunia sisipan: layar LED titik (tanggal/angka), dunia hitam + kartu foto
+ kata raksasa, dunia terang + pita garis di belakang orang, ubin ikon + tanda silang. End card: titik memantul,
cincin tergambar, logo bercahaya, pil URL.

Palet = PERAN (dari BRIEF): DARK latar gelap/dunia hitam · ACC brand utama (kata di dunia terang, pita, glow kartu)
· HI aksen kata, raksasa, flash, cincin · INK teks di dunia terang · LIGHT dunia terang/ubin/kartu.

Pakai di build/gen.py (waktu = detik root, sama dengan transcript VO):
    from styles import _base as B, s16_talking_kata as S
    B.init(__file__); S.use(dict(DARK=..., ACC=..., HI=..., INK=..., LIGHT=...))
    s = S.Scene('s0', 0.0, 5.84)
    s.person(video='assets/video/base_g.mp4', matte='assets/video/matte_g.webm', dark='assets/video/base_bg.mp4')
    s.giant('rpl', 'RPL', 560, 0.0, 5.66); s.cluster('a', 2.02, [('Pendaftaran', .46, 'w', 620, 740, 60, 5), ...])
    s.punch(4.26); s.flash(5.18); s.dark([(0, 2.0)]); s.write()
    B.index(total, audio=S.audio())   # SFX terkumpul di S.SFX
Footage asli (video + matte) = jalur produksi; s.person(still=..., cutout=...) = stand-in foto diam (demo).
Catatan: jalur video di dalam sub-komposisi belum diuji lewat kit ini (proyek asli satu index.html); uji dengan
snapshot di adegan pertama sebelum membangun sisanya.
"""
import html as _html

from . import _base as B

DEMO_PAL = dict(DARK='#0B0F1E', ACC='#0F6E5C', HI='#FF8A1F', INK='#10202A', LIGHT='#F5F1E8')
PAL = dict(DEMO_PAL)
FONTS = [('Poppins', 'Poppins-SemiBold.ttf', 600, 'normal'), ('Poppins', 'Poppins-Bold.ttf', 700, 'normal'),
         ('Poppins', 'Poppins-ExtraBold.ttf', 800, 'normal'), ('Poppins', 'Poppins-Black.ttf', 900, 'normal'),
         ('League Gothic', 'LeagueGothic.ttf', 400, 'normal'), ('Playfair Display', 'PlayfairDisplay-Italic-VF.ttf', 700, 'italic'),
         ('JetBrains Mono', 'JetBrainsMono-VF.ttf', 800, 'normal')]
SFX = []   # (nama, t_root, volume, durasi|None) -> audio()
SFXDUR = {'chime': 2.54, 'click-soft': .37, 'click': .26, 'impact-bass-1': 2.1, 'pop': .72, 'sparkle': 1.8, 'tap': .31,
          'whoosh-cinematic': 3.0, 'whoosh-short': .57}

# gaya kata: kelas, font (untuk ukur), ukuran default
STY = {'w': ('ww', 'Poppins-SemiBold.ttf', 66), 'a': ('wa', 'Poppins-Black.ttf', 112),
       's': ('ws', 'PlayfairDisplay-Italic-VF.ttf', 66), 'sy': ('wsy', 'PlayfairDisplay-Italic-VF.ttf', 70),
       'n': ('wn', 'Poppins-Bold.ttf', 66), 'nb': ('wnb', 'Poppins-Black.ttf', 96)}


def use(pal=None):
    PAL.clear()
    PAL.update(DEMO_PAL)
    PAL.update(pal or {})
    B.use_fonts(FONTS)
    SFX.clear()
    return PAL


def audio(sfx_dir='assets/sfx', total=None):
    """SFX terkumpul -> tuple audio untuk B.index (id, src, start, dur, vol)."""
    out = []
    for i, s in enumerate(sorted(SFX, key=lambda s: s[1])):
        n, t, v, d = s
        t0 = max(0, round(t - .03, 2))
        d = d or SFXDUR.get(n, 1.0)
        if total:
            d = min(d, total - t0)
        out.append((f'sx{i}', f'{sfx_dir}/{n}.mp3', t0, round(d, 2), v))
    return out


def _rgb(h):
    return ','.join(str(int(h.lstrip('#')[i:i + 2], 16)) for i in (0, 2, 4))


def _o(v):
    out = []
    for k, x in v.items():
        k = f'"{k}"' if '-' in k else k
        if isinstance(x, bool):
            out.append(f'{k}:{str(x).lower()}')
        elif isinstance(x, str) and not x.startswith('@'):
            out.append(f'{k}:"{x}"')
        elif isinstance(x, str):
            out.append(f'{k}:{x[1:]}')
        else:
            out.append(f'{k}:{x}')
    return '{' + ','.join(out) + '}'


def _qlen(d):
    n = [float(x) for x in d.replace('M', ' ').replace('Q', ' ').split()]
    (x0, y0, cx, cy, x1, y1), L, px, py = n, 0.0, n[0], n[1]
    for i in range(1, 101):
        t = i / 100
        x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t * t * x1
        y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t * t * y1
        L += ((x - px) ** 2 + (y - py) ** 2) ** .5
        px, py = x, y
    return L


CSS = """
.SC{position:absolute;inset:0;overflow:hidden;background:#000;font-family:Poppins,sans-serif}
.SC .cam{position:absolute;inset:0;background:@DARK@;transform-origin:50% 42%}
.SC .base,.SC .mt{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}
.SC .dk{position:absolute;inset:0}
.SC .behind{position:absolute;inset:0}
.SC .mwrap{position:absolute;inset:0}
.SC .person{position:absolute;height:auto;filter:drop-shadow(0 30px 40px rgba(0,0,0,.55))}
.SC .ov{position:absolute;inset:0;perspective:1600px}
.SC .arcs{position:absolute;left:0;top:0;overflow:visible}
.SC .arct{font-family:Poppins;font-weight:800;letter-spacing:-.01em;paint-order:stroke;stroke:rgba(@DARK_RGB@,.6);stroke-width:8px;stroke-linejoin:round}
.SC .aw{fill:#fff}.SC .ay{fill:@HI@;font-weight:900}
.SC .ai{fill:#fff;font-family:'Playfair Display';font-style:italic;font-weight:700}
.SC .wd{position:absolute;white-space:nowrap;line-height:1.12}
.SC .ww{font-weight:600;color:#fff;letter-spacing:-.01em;text-shadow:0 3px 12px rgba(@DARK_RGB@,.8),0 1px 2px rgba(0,0,0,.6)}
.SC .wa{font-weight:900;color:@HI@;letter-spacing:-.02em;line-height:1.0;text-shadow:3px 4px 0 @EXT@,0 0 26px rgba(@HI_RGB@,.35),0 14px 30px rgba(0,0,0,.6)}
.SC .ws,.SC .wsy{font-family:'Playfair Display',serif;font-style:italic;font-weight:700;color:#fff;text-shadow:0 3px 14px rgba(@DARK_RGB@,.85)}
.SC .wsy{color:@HI@}
.SC .wn{font-weight:700;color:@INK@;letter-spacing:-.01em}
.SC .wnb{font-weight:900;color:@ACC@;letter-spacing:-.01em;line-height:1.0;text-shadow:3px 4px 0 @HI@}
.SC .giant{position:absolute;left:0;width:1080px;text-align:center;line-height:1;white-space:nowrap;font-family:'League Gothic',sans-serif;letter-spacing:.005em}
.SC .gt{display:inline-block;background-clip:text;-webkit-background-clip:text;color:transparent}
.SC .gt.y{background-image:linear-gradient(180deg,@HI_L@ 0%,@HI@ 38%,@HI_D@ 78%,@HI_DD@ 100%);filter:@EXT_Y@ drop-shadow(0 0 50px rgba(@HI_RGB@,.35))}
.SC .gt.b{background-image:linear-gradient(180deg,@ACC_L@ 0%,@ACC@ 45%,@ACC_D@ 100%);filter:@EXT_B@}
.SC .strike{position:absolute;inset:0;width:1080px;height:1920px;overflow:visible;filter:drop-shadow(0 6px 12px rgba(0,0,0,.6))}
.SC .leak{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(@HI_L_RGB@,.85) 0%,rgba(@HI_RGB@,.45) 35%,rgba(@HI_RGB@,0) 70%);mix-blend-mode:screen;pointer-events:none}
.SC .flash{position:absolute;inset:0}
.SC .world{position:absolute;inset:0;overflow:hidden;perspective:1600px}
.SC .wled,.SC .wblack{background:@DARK_LO@}
.SC .ledgrid{position:absolute;inset:0;background-image:radial-gradient(circle,rgba(255,255,255,.07) 1.6px,transparent 2px);background-size:16px 16px}
.SC .ledcard{position:absolute;left:70px;top:420px;width:940px;height:1180px;border-radius:40px;background:radial-gradient(circle at 50% 40%,@ACC_DK@ 0%,@DARK_LO@ 75%);box-shadow:0 0 0 4px rgba(@HI_RGB@,.85),0 0 60px rgba(@HI_RGB@,.35),inset 0 0 80px rgba(@ACC_RGB@,.6);transform-style:preserve-3d}
.SC .ledlogo{position:absolute;left:40px;top:34px;height:64px;opacity:.85}
.SC .ledtag{position:absolute;right:44px;top:52px;font-weight:800;font-size:28px;letter-spacing:.12em;color:rgba(255,255,255,.6)}
.SC .led{position:absolute;left:0;width:940px;text-align:center;line-height:1;font-family:'League Gothic';-webkit-mask-image:radial-gradient(circle,#000 52%,transparent 58%);-webkit-mask-size:15px 15px;mask-image:radial-gradient(circle,#000 52%,transparent 58%);mask-size:15px 15px}
.SC .led.lg{color:rgba(255,255,255,.09)}
.SC .led.ly{color:@HI@;text-shadow:0 0 30px rgba(@HI_RGB@,.8)}
.SC .led.lw{color:#f4f6ff;text-shadow:0 0 24px rgba(@ACC_L_RGB@,.7)}
.SC .bglow3{position:absolute;left:-100px;top:300px;width:1280px;height:1280px;border-radius:50%;background:radial-gradient(circle,rgba(@ACC_RGB@,.5) 0%,rgba(0,0,0,0) 62%)}
.SC .pc{position:absolute;border-radius:36px;overflow:hidden;transform:rotate(var(--r));box-shadow:0 0 0 3px rgba(255,255,255,.9),0 30px 70px rgba(0,0,0,.7),0 0 50px rgba(@ACC_RGB@,.4)}
.SC .pc img{width:100%;height:100%;object-fit:cover;display:block}
.SC .wbg{position:absolute;inset:0;overflow:hidden}
.SC .wwhite{background:radial-gradient(circle at 45% 40%,#ffffff 0%,@LIGHT@ 55%,@LIGHT_D@ 100%)}
.SC .ribbon{position:absolute;inset:0;width:1080px;height:1920px;filter:drop-shadow(0 0 10px rgba(@ACC_RGB@,.35))}
.SC .itile{position:absolute;width:300px;height:300px;border-radius:36px;background:linear-gradient(160deg,#fff 0%,@LIGHT@ 100%);box-shadow:0 0 0 5px @HI@,0 24px 44px rgba(0,0,0,.5);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px}
.SC .itile i{display:block;width:150px;height:150px;color:@ACC@}
.SC .itile span{font-weight:900;font-size:32px;color:@ACC@;letter-spacing:.04em}
.SC .xmark{position:absolute;width:300px;height:300px;overflow:visible;filter:drop-shadow(0 4px 8px rgba(0,0,0,.6))}
.SC .iris{position:absolute;inset:0;background:@DARK_LO@}
.SC .wend{background:radial-gradient(circle at 540px 700px,@ACC_DK@ 0%,@DARK@ 45%,#000 100%)}
.SC .ecard{position:absolute;width:340px;height:260px;padding:10px;background:#fff;border-radius:22px;box-shadow:0 30px 50px rgba(0,0,0,.6);transform:rotate(var(--r))}
.SC .ecard img{width:100%;height:100%;object-fit:cover;border-radius:14px;display:block}
.SC .dot{position:absolute;left:520px;top:680px;width:40px;height:40px;border-radius:50%;background:#fff;box-shadow:0 0 30px #fff,0 0 80px @HI@}
.SC .ering{position:absolute;left:280px;top:440px;width:520px;height:520px;overflow:visible;filter:drop-shadow(0 0 16px rgba(@HI_RGB@,.9))}
.SC .elogo{position:absolute;left:360px;top:520px;width:360px;height:360px;object-fit:contain;filter:drop-shadow(0 0 30px rgba(@ACC_L_RGB@,.8))}
.SC .elogo svg{width:100%;height:100%;color:#fff}
.SC .etitle{position:absolute;left:0;width:1080px;top:1000px;text-align:center;font-weight:800;font-size:50px;letter-spacing:.06em;color:#fff}
.SC .etitle b{color:@HI@}
.SC .epill{position:absolute;left:0;right:0;margin:0 auto;top:1110px;width:max-content;padding:18px 44px;border-radius:999px;background:@HI@;color:@DARK@;font-family:'JetBrains Mono';font-weight:800;font-size:46px;box-shadow:0 0 40px rgba(@HI_RGB@,.5)}
.SC .enote{position:absolute;left:0;width:1080px;top:1222px;text-align:center;font-weight:600;font-size:34px;color:@LIGHT@}
"""

PRELUDE = """
const S=%(start)s;const T=t=>Math.max(0,t-S);
const tl=gsap.timeline({paused:true});
gsap.set("%(hide)s",{autoAlpha:0});
%(js)s
tl.set({},{},%(dur)s-0.01);
window.__timelines["%(id)s"]=tl;
"""


class Scene:
    """satu adegan = satu komposisi. Urutan lapisan (bawah -> atas):
    .cam [ base (footage/foto) -> .dk (latar gelap blur) -> .behind (raksasa) -> .wbg (dunia di belakang orang)
    -> .mwrap (orang) ] -> .ov (kata, jalur, dunia penuh, flash). Semua waktu = detik root."""

    def __init__(self, id_, start, dur):
        self.id, self.start, self.dur = id_, round(start, 3), round(dur, 3)
        self.base, self.dkl, self.beh, self.wbg, self.mw, self.ov = [], [], [], [], [], []
        self.arcs, self.js, self.hide = [], [], []
        self.n = 0
        self.has_dk = False

    # ---------------------------------------------------------------- tween
    def _t(self, t):
        return f'T({t:.3f})'

    def at(self, sel, t, **v):
        self.js.append(f'tl.to("{sel}",{_o(v)},{self._t(t)});')

    def st(self, sel, t, **v):
        self.js.append(f'tl.set("{sel}",{_o(v)},{self._t(t)});')

    def ft(self, sel, t, a, b):
        b = dict(b, immediateRender=b.get('immediateRender', False))
        self.js.append(f'tl.fromTo("{sel}",{_o(a)},{_o(b)},{self._t(t)});')

    def raw(self, s):
        """JS bebas; pakai T(detik_root) untuk posisi."""
        self.js.append(s)

    def sfx(self, name, t, vol=.4, dur=None):
        SFX.append((name, t, vol, dur))

    def _id(self, k):
        return f'{self.id}-{k}'

    # ---------------------------------------------------------------- orang
    def person(self, video=None, matte=None, dark=None, still=None, cutout=None, box=(90, 780, 900), dark_blur=16, alt='Orang'):
        """footage: video (latar ter-grade) + matte (orang ber-alpha, webm) + dark (versi latar gelap blur).
        stand-in diam: still (foto latar, di-duotone palet) + cutout PNG ber-alpha di box=(left, top, width)."""
        if video:
            self.base.append(f'<video class="base clip" src="{video}" data-start="0" data-duration="{self.dur}" data-track-index="0" muted playsinline></video>')
            if matte:
                self.mw.append(f'<video class="mt clip" src="{matte}" data-start="0" data-duration="{self.dur}" data-track-index="1" muted playsinline></video>')
            if dark:
                self.dkl.append(f'<video class="base clip" src="{dark}" data-start="0" data-duration="{self.dur}" data-track-index="2" muted playsinline></video>')
                self.has_dk = True
            return
        lo, hi = B.mix(PAL['DARK'], '#000000', .3), B.mix(PAL['LIGHT'], PAL['HI'], .2)
        bg = B.duotone(still, lo, hi, B.mix(PAL['ACC'], PAL['DARK'], .35), contrast=1.05)
        self.base.append(f'<img class="base" src="{bg}" alt="" style="filter:blur(3px) brightness(.72) saturate(1.1);transform:scale(1.04)">')
        self.dkl.append(f'<img class="base" src="{bg}" alt="" style="filter:blur({dark_blur}px) brightness(.32);transform:scale(1.1)">')
        self.has_dk = True
        if cutout:
            l, t, w = box
            self.mw.append(f'<img class="person" id="{self._id("person")}" src="{cutout}" alt="{_html.escape(alt)}" style="left:{l}px;top:{t}px;width:{w}px">')

    def dark(self, spans):
        """latar gelap blur muncul sesaat [(t0, t1)]; t0 <= start = sudah tampil dari awal."""
        first = True
        for a0, a1 in spans:
            if a0 > self.start:
                self.at(f'#{self._id("dk")}', a0 - .1, opacity=1, duration=.25, ease='power2.out')
            elif first:
                self.js.insert(0, f'gsap.set("#{self._id("dk")}",{{opacity:1}});')
            first = False
            self.at(f'#{self._id("dk")}', a1, opacity=0, duration=.35, ease='power2.inOut')

    # ---------------------------------------------------------------- kata per kata
    def cluster(self, cid, t_out, items, warn=True):
        """items: (teks, t, gaya, x, y[, ukuran, rotasi, jangkar 'l'|'c'|'r']). gaya: w a s sy n nb. Tiap kata muncul saat diucapkan."""
        ids = []
        for i, it in enumerate(items):
            text, t, sty, x, y = it[:5]
            size = it[5] if len(it) > 5 and it[5] else STY[sty][2]
            rot = it[6] if len(it) > 6 else 0
            anc = it[7] if len(it) > 7 else 'l'
            cls, fn, _ = STY[sty]
            w = B.textw(text, fn, size)
            left = x if anc == 'l' else (x - w / 2 if anc == 'c' else x - w)
            if warn and (left < 40 or left + w > 1040):
                print(f'  ! {self.id}-{cid}-{i} "{text}" keluar band x: {left:.0f}..{left + w:.0f}')
            id_ = self._id(f'{cid}-{i}')
            self.ov.append(f'<div class="wd {cls}" id="{id_}" style="left:{left:.0f}px;top:{y}px;font-size:{size}px">{_html.escape(text)}</div>')
            self.hide.append(f'#{id_}')
            if sty in ('a', 'nb'):
                self.ft(f'#{id_}', t - .02, {'autoAlpha': 0, 'scale': 1.5, 'rotation': rot, 'filter': 'blur(12px)'},
                        {'autoAlpha': 1, 'scale': 1, 'rotation': rot, 'filter': 'blur(0px)', 'duration': .24, 'ease': 'expo.out'})
                self.sfx('pop', t - .02, .3)
            else:
                self.ft(f'#{id_}', t - .02, {'autoAlpha': 0, 'y': 26, 'scale': .7, 'rotation': rot, 'filter': 'blur(8px)'},
                        {'autoAlpha': 1, 'y': 0, 'scale': 1, 'rotation': rot, 'filter': 'blur(0px)', 'duration': .22, 'ease': 'back.out(2)'})
            ids.append((f'#{id_}', t))
        if t_out:
            for s, t in ids:
                self.at(s, max(t_out, t + .24), autoAlpha=0, filter='blur(10px)', scale=.92, duration=.16, ease='power2.in')
        return [s for s, _ in ids]

    def arc(self, aid, d, words, size=70, t_out=None):
        """frasa melengkung (d = 'M x y Q cx cy x y'): meluncur di jalur, tiap kata menyala saat diucapkan.
        words: [(kata, t, 'w'|'y'|'i')]. Ukuran dipaskan ke panjang jalur."""
        id_ = self._id(aid)
        text = ' '.join(w for w, _, _ in words)
        size = min(size, int(0.9 * _qlen(d) * size / B.textw(text, 'Poppins-ExtraBold.ttf', size)))
        sp = ''.join(f'<tspan id="{id_}s{i}" class="{ {"w": "aw", "y": "ay", "i": "ai"}[c]}" fill-opacity="0">{_html.escape(w)} </tspan>'
                     for i, (w, t, c) in enumerate(words))
        self.arcs.append(f'<g id="{id_}"><path id="{id_}p" d="{d}" fill="none"/><text class="arct" text-anchor="middle" style="font-size:{size}px">'
                         f'<textPath id="{id_}tp" href="#{id_}p" startOffset="50%">{sp}</textPath></text></g>')
        self.hide.append(f'#{id_}')
        t0 = words[0][1]
        self.st(f'#{id_}', t0 - .04, autoAlpha=1)
        self.js.append(f'tl.fromTo("#{id_}tp",{{attr:{{startOffset:"64%"}}}},{{attr:{{startOffset:"50%"}},duration:{max(.5, words[-1][1] - t0 + .4):.2f},ease:"power3.out",immediateRender:false}},{self._t(t0 - .04)});')
        for i, (w, t, c) in enumerate(words):
            self.js.append(f'tl.fromTo("#{id_}s{i}",{{attr:{{"fill-opacity":0}}}},{{attr:{{"fill-opacity":1}},duration:.14,ease:"none",immediateRender:false}},{self._t(t - .04)});')
        if t_out:
            self.at(f'#{id_}', t_out, autoAlpha=0, y=-20, filter='blur(10px)', duration=.18, ease='power2.in')

    def giant(self, gid, text, cy, t_in, t_out, maxsize=820, maxw=1000, theme='y', sfx='impact-bass-1', intro=True, layer='behind'):
        """kata raksasa League Gothic di BELAKANG orang: gradasi + ekstrusi. theme 'y' (HI) | 'b' (ACC, dunia terang).
        layer 'behind' (default) | 'wbg' (di atas dunia terang, tetap di belakang orang)."""
        id_ = self._id(gid)
        size = B.fit(text, 'LeagueGothic.ttf', maxw, maxsize)
        top = cy - size * 0.6   # pusat tinggi huruf kapital
        (self.beh if layer == 'behind' else self.wbg).append(
            f'<div class="giant" id="{id_}" style="top:{top:.0f}px;font-size:{size}px"><span class="gt {theme}">{_html.escape(text)}</span></div>')
        if not (intro is False and t_in <= self.start):
            self.hide.append(f'#{id_}')
            self.st(f'#{id_}', t_in, autoAlpha=1)
        if intro:
            self.ft(f'#{id_}', t_in, {'scale': 1.5, 'filter': 'blur(18px)', 'opacity': 0},
                    {'scale': 1, 'filter': 'blur(0px)', 'opacity': 1, 'duration': .26, 'ease': 'expo.out'})
        self.at(f'#{id_}', t_in + .26, scale=1.05, duration=round(max(.1, t_out - t_in - .3), 3), ease='none')
        self.at(f'#{id_}', t_out, autoAlpha=0, scale=1.18, filter='blur(14px)', duration=.18, ease='power2.in')
        if sfx:
            self.sfx(sfx, t_in - .02, .38, 1.2)
        return id_

    def strike(self, sid, d, t, t_out, color='#fff', width=26):
        """garis coret digambar di lapisan raksasa (mencoret kata raksasa)."""
        id_ = self._id(sid)
        self.beh.append(f'<svg class="strike" id="{id_}" viewBox="0 0 1080 1920"><path id="{id_}p" d="{d}" fill="none" stroke="{color}" stroke-width="{width}" '
                        f'stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg>')
        self.hide.append(f'#{id_}')
        self.st(f'#{id_}', t, autoAlpha=1)
        self.js.append(f'tl.to("#{id_}p",{{attr:{{"stroke-dashoffset":0}},duration:.22,ease:"power2.out"}},{self._t(t)});')
        self.st(f'#{id_}', t_out, autoAlpha=0)
        self.sfx('whoosh-short', t - .02, .4)

    # ---------------------------------------------------------------- kamera & cahaya
    def punch(self, t, s=1.12, base=1.0, settle=.7):
        self.js.append(f'tl.to("#{self._id("cam")}",{{keyframes:[{{scale:{s},duration:.16,ease:"expo.out"}},{{scale:{base},duration:{settle},ease:"power2.out"}}]}},{self._t(t)});')

    def shake(self, t, amp=12):
        self.js.append(f'tl.to("#{self._id("cam")}",{{keyframes:[{{x:{-amp},duration:.04}},{{x:{amp * .8:.0f},duration:.04}},{{x:{-amp * .6:.0f},duration:.04}},'
                       f'{{x:{amp * .3:.0f},duration:.04}},{{x:0,duration:.04}}]}},{self._t(t)});')

    def whip_in(self, dirx=1):
        """masuk adegan dengan whip (pasangan whip_out di adegan sebelumnya)."""
        self.js.append(f'tl.fromTo("#{self._id("cam")}",{{x:{160 * dirx},filter:"blur(24px)"}},{{x:0,filter:"blur(0px)",duration:.24,ease:"power3.out",immediateRender:false}},0);')
        self.sfx('whoosh-short', self.start - .14, .5)

    def whip_out(self, dirx=1):
        self.js.append(f'tl.to("#{self._id("cam")}",{{x:{-160 * dirx},filter:"blur(24px)",duration:.12,ease:"power2.in"}},{self.dur - .12:.3f});')

    def flash(self, t, color=None, peak=.9, dur=.22):
        id_ = self._id(f'fl{self.n}')
        self.n += 1
        self.ov.append(f'<div class="flash" id="{id_}" style="background:{color or PAL["HI"]}"></div>')
        self.hide.append(f'#{id_}')
        self.ft(f'#{id_}', t, {'autoAlpha': peak}, {'autoAlpha': 0, 'duration': dur, 'ease': 'power2.out'})

    def leak(self, t, x, y, d=900, peak=.5):
        id_ = self._id(f'lk{self.n}')
        self.n += 1
        self.ov.append(f'<div class="leak" id="{id_}" style="left:{x - d / 2:.0f}px;top:{y - d / 2:.0f}px;width:{d}px;height:{d}px"></div>')
        self.hide.append(f'#{id_}')
        self.ft(f'#{id_}', t, {'autoAlpha': 0, 'scale': .6}, {'autoAlpha': peak, 'scale': 1, 'duration': .25, 'ease': 'power2.out'})
        self.at(f'#{id_}', t + .25, autoAlpha=0, scale=1.25, duration=.9, ease='power1.out')

    def bw(self, t0, t1):
        c = f'#{self._id("cam")}'
        self.js.append(f'tl.set("{c}",{{filter:"grayscale(1) contrast(1.3)"}},{self._t(t0)});tl.set("{c}",{{filter:"none"}},{self._t(t1)});')

    # ---------------------------------------------------------------- dunia sisipan
    def led(self, wid, t_in, t_out, rows, tag='', logo=None, sfx=True):
        """layar LED titik penuh. rows: [(teks, top, ukuran, 'lw'|'ly', t_nyala)] — ukuran None = dipaskan 820 px."""
        id_ = self._id(wid)
        g = r = ''
        for i, (tx, top, size, cls, t) in enumerate(rows):
            size = size or B.fit(tx, 'LeagueGothic.ttf', 820, 200)
            g += f'<div class="led lg" style="top:{top}px;font-size:{size}px">{_html.escape(tx)}</div>'
            r += f'<div class="led {cls}" id="{id_}-r{i}" style="top:{top}px;font-size:{size}px">{_html.escape(tx)}</div>'
            self.hide.append(f'#{id_}-r{i}')
            self.js.append(f'tl.fromTo("#{id_}-r{i}",{{autoAlpha:0}},{{keyframes:[{{autoAlpha:1,duration:.04}},{{autoAlpha:.25,duration:.04}},{{autoAlpha:1,duration:.05}}],immediateRender:false}},{self._t(t - .02)});')
            if sfx:
                self.sfx('click', t - .02, .45)
        lg = f'<img class="ledlogo" src="{logo}" alt="logo">' if logo else ''
        tg = f'<span class="ledtag">{_html.escape(tag)}</span>' if tag else ''
        self.ov.append(f'<div class="world wled" id="{id_}"><div class="ledgrid"></div><div class="ledcard" id="{id_}-card">{lg}{tg}{g}{r}</div></div>')
        self.hide.append(f'#{id_}')
        self.st(f'#{id_}', t_in, autoAlpha=1)
        self.ft(f'#{id_}-card', t_in, {'scale': 1.25, 'rotationX': 18}, {'scale': 1, 'rotationX': 0, 'duration': .5, 'ease': 'expo.out'})
        self.at(f'#{id_}-card', t_in + .6, scale=1.05, duration=round(max(.2, t_out - t_in - .6), 2), ease='none')
        self.st(f'#{id_}', t_out, autoAlpha=0)
        self.sfx('whoosh-cinematic', t_in - .04, .3, 1.2)
        return id_

    def black(self, wid, t_in, t_out, giants=(), cards=()):
        """dunia hitam: kata raksasa [(teks, top, t)] + kartu foto [(src, l, top, w, h, rot, t, dari 'up'|'right', alt)]. Buka = belah tengah."""
        id_ = self._id(wid)
        b = '<div class="bglow3"></div>'
        for i, (tx, top, t) in enumerate(giants):
            s = B.fit(tx, 'LeagueGothic.ttf', 1000, 400)
            b += f'<div class="giant" id="{id_}-g{i}" style="top:{top}px;font-size:{s}px"><span class="gt y">{_html.escape(tx)}</span></div>'
            self.hide.append(f'#{id_}-g{i}')
            self.ft(f'#{id_}-g{i}', t, {'autoAlpha': 0, 'scale': 1.4, 'filter': 'blur(16px)'}, {'autoAlpha': 1, 'scale': 1, 'filter': 'blur(0px)', 'duration': .26, 'ease': 'expo.out'})
        for i, (src, l, top, w, h, rot, t, frm, alt) in enumerate(cards):
            b += f'<div class="pc" id="{id_}-c{i}" style="left:{l}px;top:{top}px;width:{w}px;height:{h}px;--r:{rot}deg"><img src="{src}" alt="{_html.escape(alt)}"></div>'
            self.hide.append(f'#{id_}-c{i}')
            if frm == 'right':
                self.ft(f'#{id_}-c{i}', t, {'autoAlpha': 0, 'x': 300, 'rotation': rot * 3}, {'autoAlpha': 1, 'x': 0, 'rotation': rot, 'duration': .36, 'ease': 'back.out(1.6)'})
            else:
                self.ft(f'#{id_}-c{i}', t, {'autoAlpha': 0, 'y': 300, 'rotationX': -40, 'scale': .8}, {'autoAlpha': 1, 'y': 0, 'rotationX': 0, 'scale': 1, 'duration': .45, 'ease': 'expo.out'})
            self.sfx('click-soft', t, .5)
        self.ov.append(f'<div class="world wblack" id="{id_}">{b}</div>')
        self.hide.append(f'#{id_}')
        self.st(f'#{id_}', t_in, autoAlpha=1)
        self.ft(f'#{id_}', t_in, {'clipPath': 'inset(50% 0% 50% 0%)'}, {'clipPath': 'inset(0% 0% 0% 0%)', 'duration': .24, 'ease': 'expo.out'})
        self.at(f'#{id_}', t_out, autoAlpha=0, scale=1.25, filter='blur(14px)', duration=.18, ease='power2.in')
        self.sfx('whoosh-short', t_in - .04, .45)
        return id_

    def white(self, wid, t_in, t_out, at_xy=(400, 760), ribbon='M -60 380 C 360 120, 1160 300, 900 760 C 700 1110, 160 980, 260 1380 C 330 1660, 760 1760, 1140 1540'):
        """dunia terang DI BELAKANG orang (orang tetap di atas): buka lingkaran dari at_xy, pita ACC tergambar, keluar zoom-through."""
        id_ = self._id(wid)
        x, y = at_xy
        self.wbg.insert(0, f'<div class="wbg wwhite" id="{id_}"><svg class="ribbon" viewBox="0 0 1080 1920"><path id="{id_}-rb" d="{ribbon}" fill="none" '
                           f'stroke="{PAL["ACC"]}" stroke-width="12" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg></div>')
        self.hide.append(f'#{id_}')
        self.st(f'#{id_}', t_in, autoAlpha=1)
        self.ft(f'#{id_}', t_in, {'clipPath': f'circle(0px at {x}px {y}px)'}, {'clipPath': f'circle(2000px at {x}px {y}px)', 'duration': .45, 'ease': 'expo.inOut'})
        self.js.append(f'tl.to("#{id_}-rb",{{attr:{{"stroke-dashoffset":0}},duration:{min(1.8, t_out - t_in - .2):.2f},ease:"power2.inOut"}},{self._t(t_in + .1)});')
        self.at(f'#{id_}', t_out, scale=1.6, filter='blur(14px)', autoAlpha=0, duration=.16, ease='power3.in')
        self.sfx('whoosh-cinematic', t_in - .05, .35, 1.2)
        return id_

    def tiles(self, tid, t_in, t_out, items, cross=None):
        """ubin ikon [(x, y, ikon lucide, label)], masuk berurutan 0,1 s. cross=(indeks, t) = tanda silang HI tergambar di ubin itu."""
        id_ = self._id(tid)
        rots = (-5, 4, -3, 5)
        for i, (x, y, ic, lab) in enumerate(items):
            r = rots[i % 4]
            self.ov.append(f'<div class="itile" id="{id_}{i}" style="left:{x}px;top:{y}px"><i>{B.icon(ic)}</i><span>{_html.escape(lab)}</span></div>')
            self.hide.append(f'#{id_}{i}')
            self.ft(f'#{id_}{i}', t_in + i * .1, {'autoAlpha': 0, 'scale': .4, 'rotation': r * 2.4}, {'autoAlpha': 1, 'scale': 1, 'rotation': r, 'duration': .3, 'ease': 'back.out(2)'})
            self.at(f'#{id_}{i}', t_out, autoAlpha=0, scale=.8, filter='blur(8px)', duration=.14, ease='power2.in')
            self.sfx('click-soft', t_in + i * .1, .4)
        if cross:
            k, t = cross
            x, y = items[k][:2]
            hi = PAL['HI']
            self.ov.append(f'<svg class="xmark" id="{id_}x" viewBox="0 0 300 300" style="left:{x}px;top:{y}px">'
                           f'<path id="{id_}x1" d="M 50 60 L 250 250" fill="none" stroke="{hi}" stroke-width="22" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/>'
                           f'<path id="{id_}x2" d="M 250 56 L 56 248" fill="none" stroke="{hi}" stroke-width="22" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg>')
            self.hide.append(f'#{id_}x')
            self.st(f'#{id_}x', t, autoAlpha=1)
            self.js.append(f'tl.to("#{id_}x1",{{attr:{{"stroke-dashoffset":0}},duration:.12,ease:"power2.out"}},{self._t(t)});')
            self.js.append(f'tl.to("#{id_}x2",{{attr:{{"stroke-dashoffset":0}},duration:.12,ease:"power2.out"}},{self._t(t + .14)});')
            self.at(f'#{id_}x', t_out, autoAlpha=0, duration=.14)
            self.sfx('whoosh-short', t - .02, .35)

    def endcard(self, t, logo_html, title_html, pill, note='', cards=()):
        """end card: titik memantul -> pecah jadi cincin HI -> logo bercahaya -> judul, pil URL, catatan, 2 kartu foto.
        logo_html = '<img src=...>' atau svg; title_html boleh berisi <b>kata HI</b>. cards: [(src, alt)] maks 2."""
        id_ = self._id('end')
        hi = PAL['HI']
        cs = ''.join(f'<div class="ecard" id="{id_}-c{i}" style="left:{(50, 690)[i]}px;top:{(1340, 1320)[i]}px;--r:{(-8, 7)[i]}deg"><img src="{src}" alt="{_html.escape(alt)}"></div>'
                     for i, (src, alt) in enumerate(cards[:2]))
        self.ov.append(f'''<div class="world wend" id="{id_}">{cs}<div class="dot" id="{id_}-dot"></div>
  <svg class="ering" viewBox="0 0 520 520" id="{id_}-rs"><circle id="{id_}-rc" cx="260" cy="260" r="236" fill="none" stroke="{hi}" stroke-width="8" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1" transform="rotate(-90 260 260)"/></svg>
  <div class="elogo" id="{id_}-lg">{logo_html}</div>
  <div class="etitle" id="{id_}-t">{title_html}</div>
  <div class="epill" id="{id_}-p">{_html.escape(pill)}</div>
  {f'<div class="enote" id="{id_}-n">{_html.escape(note)}</div>' if note else ''}</div>''')
        self.hide += [f'#{id_}-dot', f'#{id_}-lg', f'#{id_}-t', f'#{id_}-p'] + ([f'#{id_}-n'] if note else []) + [f'#{id_}-c{i}' for i in range(len(cards[:2]))]
        self.ft(f'#{id_}-dot', t + .05, {'autoAlpha': 1, 'y': -700, 'scale': .6}, {'autoAlpha': 1, 'y': 0, 'scale': 1, 'duration': .45, 'ease': 'bounce.out'})
        self.sfx('tap', t + .36, .5)
        self.at(f'#{id_}-dot', t + .55, scale=9, autoAlpha=0, duration=.35, ease='power2.out')
        self.js.append(f'tl.to("#{id_}-rc",{{attr:{{"stroke-dashoffset":0}},duration:.6,ease:"power2.inOut"}},{self._t(t + .55)});')
        self.js.append(f'tl.to("#{id_}-rs",{{rotation:30,duration:2.4,ease:"none"}},{self._t(t + .55)});')
        self.ft(f'#{id_}-lg', t + .65, {'autoAlpha': 0, 'scale': .4, 'rotation': -20}, {'autoAlpha': 1, 'scale': 1, 'rotation': 0, 'duration': .55, 'ease': 'back.out(2)'})
        self.sfx('chime', t + .65, .4)
        self.ft(f'#{id_}-t', t + 1.0, {'autoAlpha': 0, 'y': 30}, {'autoAlpha': 1, 'y': 0, 'duration': .35, 'ease': 'power3.out'})
        self.ft(f'#{id_}-p', t + 1.25, {'autoAlpha': 0, 'scale': .6}, {'autoAlpha': 1, 'scale': 1, 'duration': .35, 'ease': 'back.out(2.2)'})
        if note:
            self.ft(f'#{id_}-n', t + 1.5, {'autoAlpha': 0, 'y': 20}, {'autoAlpha': 1, 'y': 0, 'duration': .3, 'ease': 'power3.out'})
        for i in range(len(cards[:2])):
            self.ft(f'#{id_}-c{i}', t + .8 + i * .12, {'autoAlpha': 0, 'y': 300, 'rotation': 0}, {'autoAlpha': .95, 'y': 0, 'rotation': (-8, 7)[i], 'duration': .55, 'ease': 'back.out(1.4)'})
            self.at(f'#{id_}-c{i}', t + 1.5, y=-14, duration=1.4, ease='sine.inOut')
        self.leak(t + .65, 540, 700, 1100, .5)

    # ---------------------------------------------------------------- tulis
    def write(self):
        P = PAL
        ext_y = ' '.join('drop-shadow(2px 2px 0 @EXT@)' for _ in range(5))
        ext_b = ' '.join('drop-shadow(2px 2px 0 @LIGHT_D@)' for _ in range(4))
        p = dict(P, DARK_RGB=_rgb(P['DARK']), HI_RGB=_rgb(P['HI']), ACC_RGB=_rgb(P['ACC']),
                 HI_L=B.mix(P['HI'], '#ffffff', .6), HI_D=B.mix(P['HI'], '#000000', .15), HI_DD=B.mix(P['HI'], '#000000', .5),
                 HI_L_RGB=_rgb(B.mix(P['HI'], '#ffffff', .5)), ACC_L=B.mix(P['ACC'], '#ffffff', .3), ACC_L_RGB=_rgb(B.mix(P['ACC'], '#ffffff', .5)),
                 ACC_D=B.mix(P['ACC'], '#000000', .6), ACC_DK=B.mix(P['ACC'], P['DARK'], .55), DARK_LO=B.mix(P['DARK'], '#000000', .55),
                 LIGHT_D=B.mix(P['LIGHT'], P['ACC'], .18), EXT=B.mix(P['DARK'], '#000000', .3))
        css = B.tok(CSS.replace('@EXT_Y@', ext_y).replace('@EXT_B@', ext_b), p).replace('.SC', '.' + self.id)
        i = self.id
        arcs = f'<svg class="arcs" viewBox="0 0 1080 1920" width="1080" height="1920">{"".join(self.arcs)}</svg>' if self.arcs else ''
        hide = ','.join(self.hide) or '#__none'
        dk = f'<div class="dk" id="{i}-dk" style="opacity:0">{"".join(self.dkl)}</div>' if self.has_dk else ''
        js = '\n'.join(self.js)
        pre = B.fmt(PRELUDE, start=self.start, id=i, dur=self.dur, js=js, hide=hide)
        html = f"""<template>
<style>{css}</style>
<div id="root" data-composition-id="{i}" data-width="1080" data-height="1920"><div class="{i}">
  <div class="cam" id="{i}-cam">
    {''.join(self.base)}
    {dk}
    <div class="behind">{''.join(self.beh)}</div>
    {''.join(self.wbg)}
    <div class="mwrap">{''.join(self.mw)}</div>
  </div>
  <div class="ov">{arcs}{''.join(self.ov)}</div>
</div></div>
<script>
(function(){{
{pre}
}})();
</script>
</template>
"""
        B.write_scene(i, self.start, self.dur, html)


# ------------------------------------------------------------------ demo
def demo(start=0.0):
    """4 adegan ±10 dtk. ORANG = STAND-IN (cutout foto CC0 di atas tekstur beton), bukan footage: kit asli
    memakai footage + matte. Teks contoh, bukan klaim nyata."""
    use(DEMO_PAL)
    cut, still = 'assets/demo/s16/speaker.png', 'assets/demo/s16/concrete.jpg'
    box = (90, 780, 900)
    a = round(start, 2)

    s = Scene('d16a', a, 3.4)
    s.person(still=still, cutout=cut, box=box, alt='Orang bicara (cutout foto CC0, stand-in)')
    s.dark([(a, a + 1.2), (a + 2.5, a + 3.4)])
    s.giant('g', 'MULAI', 900, a, a + 3.3, maxsize=640, intro=False, sfx=None)
    s.arc('arc', 'M 90 330 Q 540 120 990 330', [('Kalau', a + .1, 'i'), ('kamu', a + .35, 'w'), ('masih', a + .55, 'w'), ('ragu', a + .8, 'y')], size=80, t_out=a + 1.35)
    s.cluster('a', a + 2.4, [('pelan', a + 1.4, 's', 70, 540, 64, -5), ('tapi', a + 1.6, 'w', 80, 610, 64, -5),
                             ('PASTI', a + 1.85, 'a', 600, 540, 130, 5)])
    s.leak(a + 1.85, 540, 640, 1000, .55)
    s.punch(a + 1.85)
    s.cluster('b', None, [('mulai', a + 2.5, 'sy', 650, 300, 80, 4), ('SEKARANG', a + 2.7, 'a', 540, 420, 170, -4, 'c')])
    s.flash(a + 2.68)
    s.bw(a + 2.7, a + 3.4)
    s.shake(a + 2.72)
    s.whip_out()
    s.write()

    b = round(a + 3.4, 2)
    s = Scene('d16b', b, 2.6)
    s.person(still=still, cutout=cut, box=box, alt='Orang (cutout foto CC0, stand-in)')
    s.whip_in()
    s.led('led', b, b + 1.3, [('LANGKAH PERTAMA', 110, None, 'lw', b + .1), ('01', 170, 560, 'ly', b + .4), ('HARI INI', 760, None, 'lw', b + .6)],
          tag='CONTOH DEMO')
    c1 = B.duotone('assets/demo/s16/headphones_keys.jpg', B.mix(PAL['DARK'], '#000000', .4), PAL['LIGHT'], PAL['ACC'])
    c2 = B.duotone('assets/demo/s16/laptop_books.jpg', B.mix(PAL['DARK'], '#000000', .4), PAL['LIGHT'], PAL['ACC'])
    s.black('blk', b + 1.3, b + 2.5, giants=[('WAKTU', 150, b + 1.34), ('TERBATAS', 470, b + 1.6)],
            cards=[(c1, 150, 900, 720, 450, -4, b + 1.4, 'up', 'Jam weker (duotone)'), (c2, 560, 1190, 430, 290, 6, b + 1.85, 'right', 'Laptop dan buku (duotone)')])
    s.cluster('c', b + 2.45, [('jangan', b + 1.5, 's', 70, 1560, 70, -6), ('ditunda', b + 1.9, 'sy', 120, 1620, 120, -6)])
    s.write()

    c = round(b + 2.6, 2)
    s = Scene('d16c', c, 2.6)
    s.person(still=still, cutout=cut, box=box, alt='Orang (cutout foto CC0, stand-in)')
    s.whip_in(-1)
    s.tiles('t', c + .1, c + .95, [(60, 300, 'clock-alert', 'TUNDA'), (720, 280, 'calendar-x', 'BATAL'), (390, 470, 'briefcase', 'SIBUK')], cross=(0, c + .45))
    s.white('w', c + 1.0, c + 2.5, at_xy=(540, 900))
    s.cluster('d', c + 2.5, [('kamu', c + 1.05, 'n', 540, 220, 60, 0, 'c'), ('bisa', c + 1.3, 'nb', 540, 300, 110, 0, 'c')])
    for k, (w, t0, t1) in enumerate((('BELAJAR', c + 1.45, c + 1.85), ('BEKERJA', c + 1.9, c + 2.5))):
        s.giant(f'b{k}', w, 900, t0, t1, maxsize=520, theme='b', layer='wbg', sfx='impact-bass-1' if k == 0 else 'whoosh-short')
        s.punch(t0, 1.06, settle=.35)
    s.write()

    d = round(c + 2.6, 2)
    s = Scene('d16d', d, 2.6)
    s.endcard(d + .05, B.icon('graduation-cap'), 'NAMA BRAND <b>KAMU</b>', 'situs.contoh', 'Teks contoh demo kit',
              cards=[(B.duotone('assets/demo/s16/headphones_keys.jpg', PAL['DARK'], PAL['LIGHT'], PAL['ACC']), 'Headphone (duotone)'),
                     (B.duotone('assets/demo/s16/laptop_books.jpg', PAL['DARK'], PAL['LIGHT'], PAL['ACC']), 'Laptop dan buku (duotone)')])
    s.write()
    return d + 2.6
