// layout_audit.mjs — audit tabrakan teks per waktu untuk project HyperFrames (dipanggil layout_audit.sh).
//
// Kenapa ada: `hyperframes check` (layout pass) punya toleransi dan hanya membandingkan teks-vs-teks
// dan teks-vs-elemen opak tanpa transform. Di PTN Unggul v2 lolos: tag UNGGUL miring nempel "atau",
// ornamen * nempel tag, logo terpotong lingkaran. Skrip ini mengukur DOM sungguhan tiap STEP detik.
//
// Aturan (error = gerbang gagal):
//   T-T   dua teks beda unit berjarak < GAP px (termasuk bertumpuk)
//   T-B   teks bertumpuk dengan kotak opak lain (kartu, tag, badge) yang bukan wadahnya
//   T-I   teks bertumpuk dengan piksel tak transparan gambar (alpha PNG dicek, bukan kotak gambar)
//   T-O   teks/ornamen SVG: tepi ornamen memotong teks (teks sebagian di dalam, sebagian di luar)
//   OUT   teks atau kotak opak keluar frame lebih dari 2 px
//   LOGO  gambar logo (src mengandung "logo") terpotong frame atau wadah overflow:hidden
// Pasangan yang muncul di < MINHIT sampel berturut dianggap transisi sesaat → warning.
// Opt-out per elemen: atribut data-qc-ignore (elemen + turunannya tidak diaudit). Pakai seperlunya,
// tulis alasannya di komentar HTML.
//
// Pakai: node layout_audit.mjs <serverUrl> <projectId> <outJson> [step=0.25] [gap=8] [t0=0] [t1=durasi]
import { createRequire } from 'node:module';
const require = createRequire(process.env.MS_NODE_MODULES + '/');
const { chromium } = require('playwright');

const [, , server, proj, outJson, stepArg, gapArg, t0Arg, t1Arg] = process.argv;
const STEP = Number(stepArg || 0.25), GAP = Number(gapArg || 8), MINHIT = 2, OPA = 0.5;

const browser = await chromium.launch({ executablePath: process.env.HF_CHROME });
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
await page.goto(`${server}/api/projects/${encodeURIComponent(proj)}/preview`, { waitUntil: 'load', timeout: 120000 }); // networkidle tak pernah tercapai saat footage panjang streaming (produk camilan 2026-12-01)
await page.waitForFunction(() => window.__player?.renderSeek, null, { timeout: 60000 });
await page.evaluate(() => document.fonts.ready);
const dur = await page.evaluate(() => window.__player.getDuration());
const size = await page.evaluate(() => {
  const r = document.querySelector('[data-composition-id]').getBoundingClientRect();
  return { W: Math.round(r.width), H: Math.round(r.height), x: r.x, y: r.y };
});

const sample = (opts) => page.evaluate(async ({ t, GAP, OPA, size }) => {
  await window.__player.renderSeek(t);
  await window.__hfWaitForSeekCompletion?.();
  const out = [];
  const R = (r) => ({ x0: r.left - size.x, y0: r.top - size.y, x1: r.right - size.x, y1: r.bottom - size.y });
  const inter = (a, b) => ({ x0: Math.max(a.x0, b.x0), y0: Math.max(a.y0, b.y0), x1: Math.min(a.x1, b.x1), y1: Math.min(a.y1, b.y1) });
  const area = (r) => Math.max(0, r.x1 - r.x0) * Math.max(0, r.y1 - r.y0);
  const gap = (a, b) => Math.max(a.x0 - b.x1, b.x0 - a.x1, a.y0 - b.y1, b.y0 - a.y1);
  const name = (el) => {
    if (el.id) return '#' + el.id;
    const host = el.closest('[id]');
    const txt = (el.textContent || '').trim().slice(0, 24);
    return (host ? '#' + host.id + ' ' : '') + el.tagName.toLowerCase() + (txt ? ` "${txt}"` : '') + (el.tagName === 'IMG' ? ' ' + el.getAttribute('src').split('/').pop() : '');
  };
  const effOpacity = (el) => { let o = 1; for (let e = el; e && e.nodeType === 1; e = e.parentElement) o *= Number(getComputedStyle(e).opacity); return o; };
  const alphaOf = (c) => { const m = (c || '').match(/[\d.]+/g); return !m ? 0 : m.length < 4 ? 1 : Number(m[3]); };
  // tinta teks: alpha warna isi atau stroke. Huruf hantu (color transparent + stroke tipis) = dekorasi, bukan teks baca.
  const inkAlpha = (el) => { const cs = getComputedStyle(el); const sw = parseFloat(cs.webkitTextStrokeWidth) || 0; return Math.max(alphaOf(cs.color), sw > 0 ? alphaOf(cs.webkitTextStrokeColor) : 0) * effOpacity(el); };
  const visible = (el) => {
    let o = 1;
    for (let e = el; e && e.nodeType === 1; e = e.parentElement) {
      const cs = getComputedStyle(e);
      if (cs.display === 'none' || cs.visibility === 'hidden') return false;
      o *= Number(cs.opacity);
      if (o < OPA) return false;
    }
    return true;
  };
  const opaqueBg = (el) => {
    const c = getComputedStyle(el).backgroundColor.match(/[\d.]+/g);
    return c && (c.length < 4 || Number(c[3]) > 0.5);
  };
  const all = [...document.querySelectorAll('[data-composition-id] *')].filter((e) => !e.closest('[data-qc-ignore]'));
  const fullBleed = (r) => (r.x1 - r.x0) * (r.y1 - r.y0) > 0.45 * size.W * size.H;

  // teks: per text node, kotak glyph lewat Range (bukan kotak container)
  const texts = [];
  const tw = document.createTreeWalker(document.querySelector('[data-composition-id]'), NodeFilter.SHOW_TEXT);
  for (let n; (n = tw.nextNode());) {
    if (!n.textContent.trim()) continue;
    const el = n.parentElement;
    if (!el || el.closest('[data-qc-ignore],script,style,svg') || !visible(el) || inkAlpha(el) < 0.35) continue;
    const rg = document.createRange(); rg.selectNodeContents(n);
    // Kotak Range = content area font (±1.2em), bukan tinta. Huruf kapital raksasa punya ruang kosong besar
    // di atasnya, jadi tinta vertikal diukur dengan measureText lalu diskalakan (ikut transform).
    const cs = getComputedStyle(el);
    window.__qcCtx = window.__qcCtx || document.createElement('canvas').getContext('2d');
    const cx = window.__qcCtx; cx.font = cs.font; cx.letterSpacing = cs.letterSpacing === 'normal' ? '0px' : cs.letterSpacing;
    let str = n.textContent.trim();
    if (cs.textTransform === 'uppercase') str = str.toUpperCase();
    const m = cx.measureText(str), fh = m.fontBoundingBoxAscent + m.fontBoundingBoxDescent;
    const lines = [...rg.getClientRects()].filter((q) => q.width >= 1 && q.height >= 1);
    for (const q of lines) {
      const k = q.height / fh;
      const r = { left: q.left, right: q.right, top: q.top + k * (m.fontBoundingBoxAscent - m.actualBoundingBoxAscent), bottom: q.top + k * (m.fontBoundingBoxAscent + m.actualBoundingBoxDescent) };
      texts.push({ el, r: R(r), id: name(el) });
    }
  }
  for (const t of texts) {
    const el = t.el;
    let unit = el; // unit = wadah opak terdekat (tag/kartu) supaya teks di dalam tag tidak dibandingkan dengan tag-nya
    for (let e = el; e && e.hasAttribute && !e.hasAttribute('data-composition-id'); e = e.parentElement) if (opaqueBg(e) && !fullBleed(R(e.getBoundingClientRect()))) { unit = e; break; }
    t.unit = unit;
  }
  const boxes = [], imgs = [], orns = [];
  for (const el of all) {
    if (!visible(el)) continue;
    const r = R(el.getBoundingClientRect()); if (area(r) < 4 || fullBleed(r)) continue;
    if (el.tagName === 'IMG') imgs.push({ el, r, id: name(el) });
    else if (el.tagName === 'svg' && !el.closest('[data-qc-ignore]')) orns.push({ el, r, id: name(el) });
    else if (el.namespaceURI === 'http://www.w3.org/1999/xhtml' && opaqueBg(el)) boxes.push({ el, r, id: name(el) });
  }
  const rel = (a, b) => a.contains(b) || b.contains(a);

  // Ornamen SVG. Lingkaran ber-stroke dinilai sebagai cincin: masalah hanya bila cincin MELINTASI tinta teks
  // (teks utuh di dalam cincin = sengaja dilingkari). Stroke yang dash-nya belum tergambar dilewati.
  // Bentuk lain: masalah bila kotak ornamen memotong sebagian kotak teks.
  const crosses = (tr, o) => {
    const shapes = [...o.el.querySelectorAll('circle,ellipse,path,polygon,polyline,rect,line')];
    const list = shapes.length ? shapes : [o.el];
    for (const sh of list) {
      const cs = getComputedStyle(sh);
      if (cs.display === 'none' || Number(cs.opacity) < 0.3) continue;
      const da = parseFloat((cs.strokeDasharray || '').split(/[ ,]+/)[0]) || 0, off = Math.abs(parseFloat(cs.strokeDashoffset) || 0);
      const strokeOn = cs.stroke !== 'none' && (parseFloat(cs.strokeWidth) || 0) > 0 && !(da > 0 && off >= 0.97 * da);
      const fillOn = cs.fill !== 'none' && alphaOf(cs.fill.startsWith('rgb') ? cs.fill : 'rgb(0,0,0)') > 0.3;
      if (!strokeOn && !fillOn) continue;
      const b = R(sh.getBoundingClientRect());
      if (sh.tagName === 'circle' && strokeOn && !fillOn) {
        const ccx = (b.x0 + b.x1) / 2, ccy = (b.y0 + b.y1) / 2, rad = (b.x1 - b.x0) / 2;
        const sc = rad / (parseFloat(sh.getAttribute('r')) || rad), hw = (parseFloat(cs.strokeWidth) * sc) / 2;
        const nx = Math.max(tr.x0, Math.min(ccx, tr.x1)), ny = Math.max(tr.y0, Math.min(ccy, tr.y1));
        const dmin = Math.hypot(nx - ccx, ny - ccy);
        const dmax = Math.max(...[[tr.x0, tr.y0], [tr.x1, tr.y0], [tr.x0, tr.y1], [tr.x1, tr.y1]].map(([x, y]) => Math.hypot(x - ccx, y - ccy)));
        if (dmin < rad + hw && dmax > rad - hw) return true;
        continue;
      }
      const s = area(inter(tr, b));
      if (s > 4 && s < area(tr) - 4) return true;
    }
    return false;
  };

  // alpha gambar: cache mask kecil per src
  window.__qcMask = window.__qcMask || {};
  const mask = (img) => {
    const k = img.currentSrc || img.src; if (window.__qcMask[k]) return window.__qcMask[k];
    const w = Math.max(1, Math.round(img.naturalWidth / 4)), h = Math.max(1, Math.round(img.naturalHeight / 4));
    const c = document.createElement('canvas'); c.width = w; c.height = h;
    const g = c.getContext('2d'); g.drawImage(img, 0, 0, w, h);
    let d; try { d = g.getImageData(0, 0, w, h).data; } catch { d = null; }
    return (window.__qcMask[k] = { w, h, d });
  };
  const solidIn = (im, r) => {
    const m = mask(im.el); if (!m.d) return true;
    const fx = (x) => Math.floor(((x - im.r.x0) / (im.r.x1 - im.r.x0)) * m.w), fy = (y) => Math.floor(((y - im.r.y0) / (im.r.y1 - im.r.y0)) * m.h);
    let hit = 0;
    for (let y = Math.max(0, fy(r.y0)); y < Math.min(m.h, fy(r.y1) + 1); y++)
      for (let x = Math.max(0, fx(r.x0)); x < Math.min(m.w, fx(r.x1) + 1); x++) if (m.d[(y * m.w + x) * 4 + 3] > 60) hit++;
    return hit >= 3;
  };

  for (let i = 0; i < texts.length; i++) {
    const a = texts[i];
    for (let j = i + 1; j < texts.length; j++) {
      const b = texts[j];
      if (a.unit === b.unit || rel(a.unit, b.unit) || a.el.parentElement === b.el.parentElement) continue;
      const g = gap(a.r, b.r);
      if (g < GAP) out.push({ code: 'T-T', a: a.id, b: b.id, v: Math.round(g) });
    }
    for (const b of boxes) {
      if (rel(b.el, a.el) || rel(b.el, a.unit)) continue;
      const s = area(inter(a.r, b.r)); if (s > 4) out.push({ code: 'T-B', a: a.id, b: b.id, v: Math.round(s) });
    }
    for (const im of imgs) {
      if (rel(im.el, a.el)) continue;
      const it = inter(a.r, im.r); if (area(it) > 4 && solidIn(im, it)) out.push({ code: 'T-I', a: a.id, b: im.id, v: Math.round(area(it)) });
    }
    for (const o of orns) {
      if (rel(o.el, a.el)) continue;
      if (crosses(a.r, o)) out.push({ code: 'T-O', a: a.id, b: o.id, v: Math.round(area(inter(a.r, o.r))) });
    }
    const r = a.r;
    if (r.x0 < -2 || r.y0 < -2 || r.x1 > size.W + 2 || r.y1 > size.H + 2) out.push({ code: 'OUT', a: a.id, b: 'frame', v: 0 });
  }
  for (const b of boxes) {
    // kotak dekoratif polos (cakram, pita) boleh keluar frame; kartu/tag berisi teks atau gambar tidak
    if (!texts.some((t) => b.el.contains(t.el)) && !b.el.querySelector('img')) continue;
    const r = b.r; if (r.x0 < -2 || r.y0 < -2 || r.x1 > size.W + 2 || r.y1 > size.H + 2) out.push({ code: 'OUT', a: b.id, b: 'frame', v: 0 });
  }
  for (const im of imgs) {
    if (!/logo/i.test(im.el.getAttribute('src') || '')) continue;
    const r = im.r; if (r.x0 < -2 || r.y0 < -2 || r.x1 > size.W + 2 || r.y1 > size.H + 2) out.push({ code: 'LOGO', a: im.id, b: 'frame', v: 0 });
    for (let e = im.el.parentElement; e && !e.hasAttribute('data-composition-id'); e = e.parentElement) {
      if (getComputedStyle(e).overflow === 'visible') continue;
      const p = R(e.getBoundingClientRect());
      if (r.x0 < p.x0 - 1 || r.y0 < p.y0 - 1 || r.x1 > p.x1 + 1 || r.y1 > p.y1 + 1) { out.push({ code: 'LOGO', a: im.id, b: name(e), v: 0 }); break; }
    }
  }
  return out;
}, opts);

const pairs = new Map();
const times = [];
const T0 = Number(t0Arg || 0), T1 = Math.min(dur, t1Arg ? Number(t1Arg) : dur);
for (let t = T0; t <= T1 - 0.02; t += STEP) times.push(Math.round(t * 1000) / 1000);
let prev = new Set();
for (const t of times) {
  const f = await sample({ t, GAP, OPA, size });
  const now = new Set();
  for (const x of f) {
    // pasangan lintas-adegan (#sN- vs #sM-) = serah-terima reveal clip-path: adegan baru menutup yang lama, bukan tabrakan
    const sa = /^#?(s\d+)-/.exec(x.a)?.[1], sb = /^#?(s\d+)-/.exec(x.b)?.[1];
    if (sa && sb && sa !== sb) continue;
    const k = `${x.code}|${x.a}|${x.b}`; now.add(k);
    const p = pairs.get(k) || { ...x, first: t, hits: 0, run: 0, maxRun: 0, worst: x.v };
    p.hits++; p.run = prev.has(k) ? p.run + 1 : 1; p.maxRun = Math.max(p.maxRun, p.run);
    p.worst = x.code === 'T-T' ? Math.min(p.worst, x.v) : Math.max(p.worst, x.v);
    pairs.set(k, p);
  }
  prev = now;
}
await browser.close();

const list = [...pairs.values()].map((p) => ({ ...p, severity: p.maxRun >= MINHIT ? 'error' : 'warning' }))
  .sort((a, b) => a.first - b.first);
const fs = await import('node:fs');
fs.writeFileSync(outJson, JSON.stringify({ duration: dur, step: STEP, gap: GAP, samples: times.length, findings: list }, null, 1));
const err = list.filter((p) => p.severity === 'error');
const unit = { 'T-T': 'jarak px', 'T-B': 'px²', 'T-I': 'px²', 'T-O': 'px²', OUT: '', LOGO: '' };
for (const p of list) console.log(`${p.severity === 'error' ? 'ERROR' : 'warn '} ${p.code.padEnd(4)} ${p.first.toFixed(2).padStart(6)}s x${p.hits}  ${p.a}  vs  ${p.b}  ${unit[p.code] ? `(${unit[p.code]} ${p.worst})` : ''}`);
console.log(`\n${times.length} sampel tiap ${STEP}s, ${err.length} error, ${list.length - err.length} warning → ${outJson}`);
process.exit(err.length ? 1 : 0);
