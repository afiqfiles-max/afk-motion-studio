# STYLE S10 — Q&A kotak tanya + garis perjalanan HUD (tingkat B, v1/v2 terkirim 2026-11-26, menunggu vonis)
Sumber: brief Afiq 2026-11-26 (Q&A camaba, 2 penutur Gemini, SOUNDFX saja), tanpa video referensi. Proyek: `<proyek asal, tidak dibundel>` (build/SPEC.md, gen.py). Sheet: `hasil_sheet.png` di folder ini.

## Grammar (bagian gaya)
- Sticker PENANYA berpita jadi pertanyaan tiap adegan; jawaban = headline Inter 900 + penanda.
- Garis perjalanan 6 stasiun persisten di atas, menyala per tahap (HUD).
- Latar kertas CC0 berganti per adegan; kartu UI HP 3D miring + kursor jari; 2 karakter die-cut di pojok bawah; CTA lingkaran + 4 karakter.

## Palet proyek asal (bukan bagian gaya)
Warna latar kertas berganti per adegan mengikuti brief kampus itu. Video lain: ATURAN PALET.

## Gerbang (dari cacat nyata)
- Paruh bawah adegan mudah kosong: isi karakter/ikon ghost, ukur dengan `layout_audit.sh`.
- Sticker jangan menabrak HUD saat kamera dorong; kursor jangan menimpa teks (cacat v2: "NIK terbaca" ±35 dtk).
- Serah-terima clip-path memicu false-positive audit (filter lintas-adegan sudah ada).
- Naik ke A hanya dengan vonis tertulis Afiq.
