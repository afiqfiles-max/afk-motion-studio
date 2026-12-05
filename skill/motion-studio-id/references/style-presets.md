# Visual style presets (starting points, not templates)

Max 3 colors + paper/ink. Hex di preset hanya contoh tampilan, bukan aturan: palet video ditentukan ATURAN PALET di `style-library.md` (brief Afiq → brand kit/brand resmi → tema), dan itu selalu menang atas preset. Before choosing, check
`~/.claude/skills/hyperframes/assets/frame-presets/` (biennale-yellow, cobalt-grid, editorial-forest...; see `/hyperframes` `references/look.md`) — they
ship tested type scales and caption skins.

| # | Preset | Ground | Ink / accent | Type | Signature move |
|---|---|---|---|---|---|
| 1 | Editorial warm paper | `#EDE6D5` paper + grain | `#141413` ink, `#D94E34` vermilion | serif display + mono labels | split-line rises, ink stroke draw-ons |
| 2 | Technical blueprint | `#122C91` | `#EAF0FF` lines, `#45F0DD` cyan | monospace | line promotion, exploded cutaway with leader lines |
| 3 | Dark precision SaaS | `#07080A` / surface `#12151E` | `#3B82F6`, `#10B981` | Plus Jakarta Sans | cursor-driven UI, portal zoom into a metric |
| 4 | Vox data journalism | `#F5F2EB` | `#FFE600` highlighter, `#111` offset shadow 6px | grotesk + tabular nums | highlighter swipes, halftone photo cut-outs, count-ups |
| 5 | Kinetic minimalist | `#FAFAFA` or `#0A0A0A` + subtle grain | one accent | oversized tight type (−0.04em) | typography as architecture |
| 6 | Halftone xerox + anchor | high-contrast grain | duotone accent | condensed grotesk | living mascot/eye anchor that becomes the logo |
| 7 | 3D glass | dark gradient room | rim-lit glass, one accent | clean sans | Three.js MeshPhysicalMaterial cutaway (static-seeded) |
| 8 | Indonesian social reel 9:16 | brand field (light if the brand is light) | brand palette | heavy sans 2–4 word hooks | punchy beats, safe-zone aware, PiP when footage |
| 9 | Watercolor ink boil | paper | 2 inks | hand lettering | 12 fps line boil (p5.brush), no text storytelling |
| 10 | Math/physics vector | `#111317` | `#58C4DD` cyan, `#F4D03F` gold | serif math | path tracing, Manim-style reveals |

## kampus editorial biru Klein ("Salah Besar", diterima 2026-11-18)
Proyek acuan: `<proyek asal, tidak dibundel>` (68 s, VO, 9 adegan di `compositions/`).
- Palet proyek asal (Tentang kampus; bukan bagian gaya, jangan disalin ke video lain): kertas `#FFFFF7`, biru `#0153FF`, kuning `#F4FF00` (isi/highlight saja), navy `#003466` (tinta + dunia gelap). Peran warna yang ikut gaya: kertas = latar terang, biru = dunia penuh/garis anchor, kuning = highlight, navy = tinta + dunia gelap; isi dengan warna brand video berikutnya.
- Tipe: Inter 900 kata kunci raksasa + Inter 600 lead 46 px + Playfair Display italic untuk kata emosi; kata blur-in mengikuti VO (`data-t` per kata, `.grp[data-out]`).
- Dunia: kertas bertekstur + grid titik, navy grid titik, biru penuh. Anchor: garis biru dengan titik nyala (coret, cincin, garis waktu, grafik, garis bawah URL).
- Transisi yang lolos: colour flood, push, iris dari titik, blur swap, arc wipe tebal, whip vertikal, dip cut, objek jadi dunia.
- Gambar orang = foto resmi almamater/foto Indonesia nyata (lessons D1–D2). Aset manual: `build/make_assets.py` (plate, halftone, cat biru, peta titik Natural Earth).

## kampus kolase kertas stop-motion (diterima 2026-11-18)
Proyek acuan: `<proyek asal, tidak dibundel>` (87 s, VO, 14 adegan). Palet proyek asal (Sibuk Kerja; bukan bagian gaya, ATURAN PALET berlaku): `#FFFFF7`, `#0153FF`, `#F4FF00`, `#003466`.
- Medium: kertas sobek dengan inti serat putih, foto pekerjaan halftone navy, foto daerah warna penuh, mahasiswa sebagai stiker bertepi putih, peta dari potongan per kabupaten.
- Gerak: 12 langkah/detik tanpa motion blur, jitter kertas kecil, tipe League Gothic pada sobekan.
- Transisi yang lolos: sapuan pita sobek, halaman terlipat, lubang sobek, pintu kertas yang dirobek, dorong dunia.
- Kode: `lib/collage.js` skill ini (grammar `.p`); contoh lengkap di proyek `kolase-kerja`: `build/scenes.py` (generator adegan dan `fit()`), `build/make_assets.py`, `build/make_foley.py`.
