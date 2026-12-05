# Brand identity verification — measure it, don't recall it

Triggered 2026-11-05 by *"udah bagus cuma yg kurang key visual dan brand color aja.
seharusnya sesuai dengan kampus klien"* — after a piece that had already passed
every technical gate (0 lint errors, no black frames, clean safe-zone, 60fps).

Technical correctness and brand fidelity are independent axes. A piece can pass all
mechanical checks and still read as "not this institution".

---

## 1. The failure mode: logo colors right, canvas wrong

In the rejected cut, the logo hex values were **already correct** (`#214395` blue,
`#FDDD04` yellow — sampled from the official PNG in an earlier step). What was wrong
was the *canvas*: a generic navy-black (`#070E24`) that appears in no kampus material,
plus a red alert palette inherited from a SaaS/dark-UI default.

A vision audit of that same cut returned **"SELARAS BRAND / consistent"**. It was
wrong. Vision reads palette *presence*, not palette *proportion*.

**The tell is share-of-frame, not hex equality.** Measure it:

```
before: brand yellow 0.0–0.6% of pixels (avg 0.7%)   <- effectively absent
after : brand yellow 16.4% avg, max 91%
```

A brand color at <1% of frame is decoration, not identity. Quantify per scene:

```python
a = np.asarray(Image.open(frame).convert("RGB")).astype(int)
n = a[:, :, 0].size
yellow = (np.abs(a - np.array([253, 221, 4])).sum(axis=2) < 70).sum() / n * 100
blue   = ((a[:,:,2] - a[:,:,0] > 40) & (a[:,:,2] > 70)).sum() / n * 100
white  = (a.min(axis=2) > 225).sum() / n * 100
```

Acceptance shape for a blue/yellow institutional brand: blue 40–55% avg, white
20–30%, yellow 10–20% avg with at least one scene near-total (the CTA). If yellow
sits under 2%, the brand is absent regardless of the logo being present.

---

## 2. Derive the palette from the live source, in two passes

Do not trust memory or taste. Two independent extractions, because they disagree:

**Pass A — logo PNG (exact identity colors):**
```python
px = [p[:3] for p in Image.open("logo.png").convert("RGBA").getdata() if p[3] > 220]
Counter(px).most_common(5)
# -> #214395 x2,928,474 px  |  #FDDD04 x287,558 px
```

**Pass B — the live website (rendered marketing colors):**
```python
a = np.asarray(Image.open("site.png").convert("RGB"))
for name, seg in {"top bar": a[0:40], "nav": a[45:110],
                  "icons": a[520:600, 400:1000], "banner": a[740:830]}.items():
    q = seg.reshape(-1, 3) // 12 * 12
    Counter(map(tuple, q)).most_common(3)
# -> top bar #F0D800 (web yellow, 78%)
# -> banner  #186CD8 / #1878E4 (web blue)
# -> icons   #3C78FC (bright accent)
```

The logo palette and the web palette are **different yellows and different blues**.
Logo yellow is `#FDDD04`; web yellow is `#F0D800`. Logo blue is `#214395`; the brighter
web blue is `#186CD8`. Use the bright web values for large fields, the logo values for
marks and type — do not collapse them into one.

**Scraping pitfall:** `curl` on a regional subdomain (`situs resmi lembaga`) returned
**0 bytes**. The national domain worked fine. When curl returns empty, screenshot with
Playwright instead of concluding the source has no palette.

---

## 3. A brand's signature is usually a GRAPHIC, not a color

The single most identity-carrying element on `situs resmi lembaga` was not a hex value — it was a
**hand-drawn yellow circle** scrawled around the word "Gayamu!" in the hero headline.
No amount of correct blue/yellow gets that association without the device itself.

Discover it by asking vision for *repeating graphic devices*, not colors:

> "(6) elemen grafis khas yang muncul berulang?" → *"garis coretan tangan (freehand
> doodle circle) berwarna kuning untuk menekankan teks, bentuk geometris melengkung"*

Rebuild as inline SVG and animate the stroke so it reads as drawn, not faded in:
```js
tl.fromTo("#doodlePath",
  { strokeDasharray: 1500, strokeDashoffset: 1500, opacity: 0 },
  { strokeDashoffset: 0, opacity: 1, duration: .85, ease: "power2.inOut" }, 1.62);
tl.fromTo("#s1Doodle", { rotate: -3, scale: .96 },
                        { rotate: 0, scale: 1, duration: .7, ease: "back.out(1.6)" }, 1.62);
```
Seed a generous dash constant (1500) rather than calling `getTotalLength()` — it only
needs to exceed the path length. A slightly overshooting constant is invisible; a
too-small one leaves the stroke permanently incomplete.

**Also check whether the brand is LIGHT or DARK.** kampus is a light identity: white-dominant
canvas, sky gradient, clouds. The rejected cut's dark navy canvas was the single biggest
brand mismatch — bigger than any color value. The competitor reference made this obvious:
sampled sky `(78,145,250)` at top → `(94,189,252)` at bottom, never dark.

---

## 4. Contrast trap: brand yellow on white is ~1.29:1

`#FDDD04` type on `#FFFFFF` fails WCAG hard and the linter catches it:

```
✗ div > ... > b  1.29:1 (need 3:1, t=10.556s)
```

Do not darken the yellow (it stops being the brand color). **Invert the roles** —
yellow as the *fill*, brand blue as the type:

```css
/* wrong */ .stp b { color:#FDDD04; }
/* right */ .stp b { background:#FDDD04; color:#0A2050; }
```

Same rule applies to brand-yellow-on-sky. On the S1 headline over the sky gradient,
white type with a hard blue offset shadow read far better than blue type on blue:
```css
color:#FFFFFF;
text-shadow:0 5px 0 #214395, 0 12px 30px rgba(16,42,96,.42);
```

---

## 5. Add structure, not just tint

Turning scenes from dark to brand-colored was not enough on its own — the bridge
scene stayed pale and text-heavy. Vision: *"text-heavy, kurang menarik secara visual"*.
The fix that resolved it added **information**, not color: a 4-card step strip
(1 Buka myUT → 2 Menu Ujian → 3 Jadwal → 4 Cetak) that both fills the frame and
reinforces the "empat langkah" promise already in the headline.

When a scene audits as "weak/pale/empty", check whether it lacks an *element* before
adding another gradient.

---

## 6. Checklist before claiming brand compliance

1. Sampled the official logo PNG for exact mark colors.
2. Sampled the live site for rendered field colors (two different palettes exist).
3. Confirmed light vs dark identity from real material — canvas choice follows it.
4. Identified the repeating graphic device, not just the hex values.
5. Measured share-of-frame per color across ≥12 sampled frames; brand accent ≥10%.
6. Verified brand yellow is never used as type on white/sky (contrast).
7. Asked one vision pass specifically for *repeating graphic devices* and *lightness*.
