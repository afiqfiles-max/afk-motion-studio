"""_base.py — dasar bersama kit gaya (lib/styles/sNN_*.py). Lihat lib/styles/README.md.

Kit gaya = komponen khas satu gaya yang sudah disetujui Afiq, di-port dari generator proyeknya, dengan palet
sebagai PERAN (bukan hex tetap). Satu proyek boleh memakai beberapa kit; tiap adegan memakai satu kit.
"""
import base64
import os
import re
from PIL import ImageFont

SKILL = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if not os.path.isdir(f'{SKILL}/lib/styles'):   # salinan di proyek (build/styles): font/aset demo dari skill terpasang
    SKILL = os.environ.get('MS_SKILL') or os.path.expanduser('~/.claude/skills/motion-studio-id')
ROOT = None
W, H = 1080, 1920
SCENES = []        # (id, start, dur)
FONTS_USED = {}    # family -> (file, weight, style)
# Kedalaman 3D (Afiq 2026-12-04: "banyakin 3d ... harus seimbang 50:50"). 'balance' = adegan 2D diberi panggung 3D
# (lapisan translateZ + kamera orbit/dolly) sampai separuh adegan 3D; adegan yang sudah 3D (preserve-3d) ikut dihitung.
# 'off' = tanpa suntikan, 'all' = semua adegan. Per adegan: write_scene(..., depth=True/False).
DEPTH = {'mode': 'balance', 'cnt': {}}   # cnt: kit (modul pemanggil) -> [adegan, adegan 3D]


def init(gen_file=None, root=None, w=1080, h=1920):
    """ROOT = induk build/ (proyek/build/gen.py -> proyek), atau root eksplisit."""
    global ROOT, W, H
    ROOT = os.path.abspath(root) if root else os.path.dirname(os.path.dirname(os.path.abspath(gen_file)))
    W, H = w, h
    SCENES.clear()
    FONTS_USED.clear()
    DEPTH['cnt'].clear()


def asset(rel):
    """path aset proyek; bila tidak ada, aset demo/font skill (dipakai gallery)."""
    p = f'{ROOT}/{rel}'
    return p if os.path.exists(p) else f'{SKILL}/{rel}'


def font_file(fn):
    for d in (f'{ROOT}/assets/fonts', f'{SKILL}/assets/fonts'):
        if os.path.exists(f'{d}/{fn}'):
            return f'{d}/{fn}'
    raise FileNotFoundError(f'font {fn} tidak ada di proyek maupun skill assets/fonts')


_F = {}


def textw(text, fn, size):
    k = (fn, size)
    if k not in _F:
        _F[k] = ImageFont.truetype(font_file(fn), size)
    return _F[k].getlength(text)


def fit(text, fn, max_w, hi, lo=18):
    s = hi
    while s > lo and textw(text, fn, s) > max_w:
        s -= 1
    return s


def fmt(t, **k):
    for a, b in k.items():
        t = t.replace('%(' + a + ')s', str(b))
    return t


def tok(s, pal):
    """isi token @KEY@ dari palet peran."""
    for k, v in pal.items():
        s = s.replace(f'@{k}@', str(v))
    return s


def use_fonts(fonts):
    """fonts = [(family, file, weight, style)] — dicatat untuk index()."""
    for fam, fn, w, st in fonts:
        FONTS_USED[(fam, w, st)] = fn


def icon(name, root_dirs=('assets/icons',)):
    for d in root_dirs:
        p = asset(f'{d}/{name}.svg')
        if os.path.exists(p):
            s = open(p).read()
            s = re.sub(r'stroke="#[0-9a-fA-F]{3,6}"', 'stroke="currentColor"', s)
            s = re.sub(r'fill="#[0-9a-fA-F]{3,6}"', 'fill="currentColor"', s)
            return re.sub(r'(width|height)="\d+"', r'\1="100%"', s, count=2)
    lu = os.path.expanduser(f'~/.local/share/motion-studio/node_modules/lucide-static/icons/{name}.svg')
    if os.path.exists(lu):
        return re.sub(r'(width|height)="\d+"', r'\1="100%"', open(lu).read(), count=2)
    raise FileNotFoundError(f'ikon {name}')


def mix(a, b, t):
    """campur dua hex (t=0 -> a, t=1 -> b)."""
    x = [int(a.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)]
    y = [int(b.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)]
    return '#' + ''.join(f'{round(p + (q - p) * t):02x}' for p, q in zip(x, y))


def duotone(src_rel, dark, light, mid=None, contrast=1.15):
    """foto -> duotone palet (gelap->terang, opsional mid). Hasil di assets/gen/, path relatif dikembalikan.
    Dipakai supaya foto/tekstur ikut palet BRIEF, bukan warna yang dipanggang di proyek lama."""
    import hashlib
    from PIL import Image, ImageOps
    key = hashlib.sha1(f'{src_rel}{dark}{light}{mid}{contrast}'.encode()).hexdigest()[:10]
    out = f'assets/gen/{os.path.splitext(os.path.basename(src_rel))[0]}-{key}.jpg'
    if not os.path.exists(f'{ROOT}/{out}'):
        g = ImageOps.autocontrast(Image.open(asset(src_rel)).convert('L'), cutoff=1)
        if contrast != 1:
            g = g.point(lambda v: max(0, min(255, round((v - 128) * contrast + 128))))
        c = ImageOps.colorize(g, dark, light, mid) if mid else ImageOps.colorize(g, dark, light)
        os.makedirs(f'{ROOT}/assets/gen', exist_ok=True)
        c.save(f'{ROOT}/{out}', quality=86)
    return out


def tint(src_rel, color, blur=0, op=1.0):
    """siluet (PNG ber-alpha, atau masker L) -> PNG satu warna palet, opsional blur. Hasil di assets/gen/.
    Dipakai untuk ornamen yang dulu dipanggang warnanya (daun S13): bentuk tetap, warna ikut BRIEF."""
    import hashlib
    from PIL import Image, ImageFilter
    key = hashlib.sha1(f'{src_rel}{color}{blur}{op}'.encode()).hexdigest()[:10]
    out = f'assets/gen/{os.path.splitext(os.path.basename(src_rel))[0]}-{key}.png'
    if not os.path.exists(f'{ROOT}/{out}'):
        im = Image.open(asset(src_rel))
        a = im.getchannel('A') if im.mode in ('RGBA', 'LA') else im.convert('L')
        if op != 1:
            a = a.point(lambda v: round(v * op))
        if blur:
            pad = blur * 3
            big = Image.new('L', (a.width + 2 * pad, a.height + 2 * pad), 0)
            big.paste(a, (pad, pad))
            a = big.filter(ImageFilter.GaussianBlur(blur))
        c = Image.new('RGBA', a.size, color)
        c.putalpha(a)
        os.makedirs(f'{ROOT}/assets/gen', exist_ok=True)
        c.save(f'{ROOT}/{out}', optimize=True)
    return out


DEPTH_JS = r"""
  <script>
    /* panggung 3D (lib/styles/_base.py DEPTH): bungkus lapisan adegan dengan translateZ, kamera orbit + dolly */
    (function () {
      var ID = "%(id)s", DUR = %(dur)s, W = %(w)s, H = %(h)s, SG = %(sg)s;
      var P = Math.round(Math.max(W, H) * 1.15), ZB = Math.round(Math.min(W, H) * 1.1), ZF = Math.round(Math.min(W, H) * .16);
      var root = document.querySelector('[data-composition-id="' + ID + '"]');
      if (!root || !root.firstElementChild) return;
      /* turun ke wadah adegan sebenarnya: placeholder luar -> #root -> .sNN (satu anak penuh berturut-turut) */
      var host = root, RR = root.getBoundingClientRect();
      while (true) {
        var ks = Array.prototype.filter.call(host.children, function (c) { return !/^(SCRIPT|STYLE|TEMPLATE|AUDIO)$/.test(c.tagName); });
        if (ks.length !== 1) break;
        var r0 = ks[0].getBoundingClientRect(); if (r0.width < RR.width * .9 || r0.height < RR.height * .9) break;
        host = ks[0];
      }
      var stage = document.createElement("div");
      stage.style.cssText = "position:absolute;inset:0;transform-style:preserve-3d";
      while (host.firstChild) stage.appendChild(host.firstChild);
      host.appendChild(stage);
      host.style.perspective = P + "px";
      var hr = host.getBoundingClientRect(), HW = hr.width || W, HH = hr.height || H;
      function full(e) { var r = e.getBoundingClientRect(); return r.width >= HW * .9 && r.height >= HH * .9; }
      function abs(e) { var p = getComputedStyle(e).position; return p === "absolute" || p === "fixed"; }
      function kids(e) { return Array.prototype.filter.call(e.children, function (c) { return !/^(SCRIPT|STYLE|TEMPLATE|AUDIO)$/.test(c.tagName); }); }
      function flat(e) { var cs = getComputedStyle(e); return cs.overflow === "visible" && cs.filter === "none" && cs.opacity === "1" && cs.mixBlendMode === "normal" && cs.clipPath === "none" && cs.maskImage === "none" && cs.transform === "none"; }
      var layers = [];
      (function walk(el, lvl) {
        kids(el).forEach(function (c) {
          var k = kids(c);
          if (lvl < 2 && k.length >= 3 && full(c) && flat(c) && k.every(abs)) { c.style.transformStyle = "preserve-3d"; walk(c, lvl + 1); }
          else layers.push(c);
        });
      })(stage, 0);
      var seenContent = false, items = layers.map(function (e, i) {
        /* lapisan penuh = dekor (latar/overlay, boleh di-overscan) hanya bila tanpa teks dan semua gambarnya juga penuh;
           wadah teks/kartu berukuran penuh (mis. .cam yang sudah bertransform di t=0) tetap konten, skala bersih 1x */
        var cs = getComputedStyle(e), z = parseInt(cs.zIndex, 10) || 0;
        var f = full(e) && !e.textContent.trim() && Array.prototype.every.call(e.querySelectorAll("img,video,canvas,svg"), full);
        var kind = f ? (seenContent ? "over" : "bg") : "c"; if (!f) seenContent = true;
        return { e: e, i: i, z: z, kind: kind, ok: abs(e) && cs.mixBlendMode === "normal" };
      });
      var cont = items.filter(function (o) { return o.kind === "c" && o.ok; }).sort(function (a, b) { return a.z - b.z || a.i - b.i; });
      function wrap(o, z, ov) {
        var w = document.createElement("div"), s = (P - z) / P * (ov || 1);
        w.style.cssText = "position:absolute;inset:0;pointer-events:none;transform-style:preserve-3d;transform:translateZ(" + z + "px) scale(" + s.toFixed(4) + ")";
        o.e.parentNode.insertBefore(w, o.e); w.appendChild(o.e);
      }
      /* host tetap berlatar (latar adegan ikut berputar): salin latar host/lapisan latar pertama supaya tepi tidak bolong */
      var hcs = getComputedStyle(host), bg0 = items.filter(function (o) { return o.kind === "bg"; })[0];
      if ((hcs.backgroundColor === "rgba(0, 0, 0, 0)" || hcs.backgroundColor === "transparent") && hcs.backgroundImage === "none") {
        var src = bg0 ? getComputedStyle(bg0.e) : null;
        host.style.background = src && (src.backgroundImage !== "none" || src.backgroundColor !== "rgba(0, 0, 0, 0)") ? src.background : getComputedStyle(root).backgroundColor;
      }
      items.forEach(function (o) { if (o.ok && o.kind === "bg") wrap(o, -ZB, 1.32); if (o.ok && o.kind === "over") wrap(o, ZF, 1.15); });
      cont.forEach(function (o, k) { wrap(o, Math.round(-ZB * .3 + (ZB * .3 + ZF * .6) * (cont.length > 1 ? k / (cont.length - 1) : .5))); });
      var tl = window.__timelines && window.__timelines[ID];
      if (!tl) return;
      tl.fromTo(stage, { rotationY: -6 * SG, rotationX: 3.5, z: 0 }, { rotationY: 6 * SG, rotationX: -3, z: Math.round(Math.min(W, H) * .08), duration: DUR, ease: "sine.inOut" }, 0);
    })();
  </script>
"""


def _kit():
    import inspect
    for f in inspect.stack()[2:]:
        if os.path.abspath(f.filename) != os.path.abspath(__file__):
            return os.path.basename(f.filename)
    return '?'


def _depth(id_, dur, html):
    """seimbang 50:50 PER KIT: adegan 3D bawaan (preserve-3d) dihitung, sisanya diberi panggung bergantian."""
    native = 'preserve-3d' in html
    c = DEPTH['cnt'].setdefault(_kit(), [0, 0])
    m = DEPTH['mode']
    want = m == 'all' or (m == 'balance' and c[1] < c[0] / 2)   # adegan pertama 2D, lalu bergantian
    c[0] += 1
    if native or want:
        c[1] += 1
    if native or not want or '</template>' not in html:
        return html
    js = DEPTH_JS % dict(id=id_, dur=dur, w=W, h=H, sg=1 if c[1] % 2 else -1)
    i = html.rindex('</template>')
    return html[:i] + js + html[i:]


def write_scene(id_, start, dur, html, depth=None):
    """depth=None: ikut DEPTH['mode'] (seimbang 50:50); True/False: paksa per adegan."""
    os.makedirs(f'{ROOT}/compositions', exist_ok=True)
    if depth is None:
        html = _depth(id_, dur, html)
    elif depth and 'preserve-3d' not in html:
        mode = DEPTH['mode']; DEPTH['mode'] = 'all'; html = _depth(id_, dur, html); DEPTH['mode'] = mode
    open(f'{ROOT}/compositions/{id_}.html', 'w').write(html)
    SCENES.append((id_, start, dur))


def index(total, bg='#000', audio=(), fps=24, motion_blur='on', title=''):
    """tulis index.html: semua adegan + font yang dipakai (base64) + audio [(id, src, start, dur, vol)]."""
    ff = ''
    for (fam, w, st), fn in FONTS_USED.items():
        p = font_file(fn)
        fm, mt = ('opentype', 'otf') if fn.endswith('.otf') else ('truetype', 'ttf')
        b = base64.b64encode(open(p, 'rb').read()).decode()
        ff += f'@font-face{{font-family:"{fam}";src:url("data:font/{mt};base64,{b}") format("{fm}");font-weight:{w};font-style:{st};font-display:block}}\n'
    comps = ''.join(
        f'      <div id="{i}" data-composition-id="{i}" data-composition-src="compositions/{i}.html" data-start="{s}" '
        f'data-duration="{d}" data-track-index="{1 + k % 2}" data-track-kind="graphics" data-width="{W}" data-height="{H}" '
        f'style="z-index:{k + 1}"></div>\n' for k, (i, s, d) in enumerate(SCENES))
    au = ''.join(
        f'      <audio id="{a}" class="clip" src="{src}" data-start="{st}" data-duration="{du}" data-track-index="{10 + k}" '
        f'data-volume="{v}"></audio>\n' for k, (a, src, st, du, v) in enumerate(audio))
    res = 'portrait' if H > W else 'landscape' if W > H else 'square'
    html = f"""<!doctype html>
<html lang="id" data-resolution="{res}">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
{ff}      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: {bg}; }}
      #root {{ width: 100%; height: 100%; position: relative; background: {bg}; }}
    </style>
  </head>
  <body>
    <!-- {title}. Generator: kit gaya lib/styles -->
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}" data-fps="{fps}" data-motion-blur="{motion_blur}">
{comps}{au}    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
    open(f'{ROOT}/index.html', 'w').write(html)
