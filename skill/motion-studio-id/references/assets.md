# Assets — brand kits, real screenshots, icons, illustration

## Perpustakaan aset (cek pertama)
`~/projects/motion-studio/asset-library/` memuat aset semua proyek beserta lisensinya (`KATALOG.md`, `katalog.json`, `README.md`). Pakai ulang dari sini, lalu tetap cari aset baru yang relevan di internet. Temuan baru dicatat di `assets/sources.json` dan masuk perpustakaan lewat `tools/sync_library.py`.

## Brand kits (single source of truth)
`~/projects/brand-kits/<brand>/`
```
brand.json      palette (sampled, not recalled), fonts, signature device, verbatim claims, contacts
logo/           official files only (downloaded from the brand's own site or given by Afiq)
fonts/          local font files (HyperFrames lint requires @font-face to a shipped file)
reference/      dated screenshots of the live site/app
```
Existing: `contoh` (templat kosong; isi dengan langkah di bawah). Copy what the project needs into `assets/` with
`scripts/new_project.sh`; never hotlink.

### Building a new kit (≈10 min)
1. `node scripts/capture.mjs <site> reference/site_mobile.png --info` → logo URLs + font families.
2. Download logos from those URLs (official domain only). If the site has none usable, ask Afiq
   for the file. Never redraw, recolor, or generate a logo.
3. Sample colors twice: logo PNG (mark colors) and the rendered site (field colors). They differ;
   keep both (see `brand-identity-verification.md`). Note light vs dark identity.
4. Find the signature graphic device (kampus: hand-drawn amber ellipse around the key word).
5. Fonts: download the same families from github.com/google/fonts (OFL) when they are Google
   fonts; otherwise use the closest licensed local font and say so.
6. Copy verbatim claims + contacts from the live site the same day.

## Real screenshots
`node scripts/capture.mjs <url> out.png [--device mobile|desktop] [--selector "css"] [--full] [--hide ".chat-bubble"]`
- Use as the reference you rebuild as animated DOM when the screen must move (a pasted static
  screenshot inside a phone frame reads as a slideshow). A static screenshot is fine for a quick
  B-roll card or a background plate.
- Re-capture at production time; a stale UI is a silent error.
- `situs resmi lembaga` HTTPS cert is broken: capture over `http://`.

## Icons (open source, recolored)
`node scripts/icon.mjs search <term>` then
`node scripts/icon.mjs get lucide:<name> assets/icons/x.svg --color "#214395" --stroke 1.75`
Packs: lucide (ISC), tabler (MIT), simple (CC0 third-party brand marks: WhatsApp, Instagram,
YouTube...). Never emoji. Put icons inside a designed container; a bare stock icon is slop.

## Illustration
Order of preference: (1) client's real photos/assets, (2) hand-built layered SVG in the
composition (paths, masks, stroke draw-ons) — budget the lines it needs, (3) public-domain
engravings (Wikimedia Commons, check license on the file page) recolored to the palette,
(4) Three.js procedural geometry for cutaways. Check `/hyperframes-registry` before
hand-building any named effect.

## Photos of Indonesian people (umum)
- **Wikimedia Commons** API, query in Indonesian (`nenek`, `pedagang pasar tradisional`, `petani sawah`, `belajar bersama`). Ask `extmetadata` for `Artist` + `LicenseShortName`; CC BY/BY-SA → credit in caption file. Rate limit: one search per call with a descriptive User-Agent; burst loops get "too many requests".
- Blocked from this VPS (Cloudflare/403): Unsplash napi, Openverse API, Art Institute of Chicago API. Met Museum search moved to `/public/collection/v1.1/search` (v1 retired 2026-10-01); objects still at `/v1/objects/<id>`.
- Never execute JS from downloaded packages (refused, and unsafe). Need SVG data from an npm asset package → read the source as text and extract paths with Python.

## Credits placement
Photo/asset credits go in `build/CAPTION_KREDIT.txt` for the post caption, not on screen (Afiq, 2026-11-18). `CREDITS.md` still lists every source and licence.
