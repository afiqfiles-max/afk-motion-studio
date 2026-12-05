# STYLE — S7 Vox arsip + glow/halation

Sumber: 4 tutorial dari Afiq, contoh jadinya dibedah dari sheet 1 fps di `style-library/S7-vox-arsip-glow/`.

## Diukur dari referensi
| Referensi | Grammar yang terlihat |
|---|---|
| Lilly (Y2K, 52 s, 4 potongan keras) | Latar peta gelap, foto cetak berbingkai miring, angka berputar, coretan dan lingkaran marker, label mono kecil, titik bercahaya, garis bercahaya melintas |
| RandomAI utang AS (33 s, 11 potongan) | Satu kata kunci raksasa condensed + italic serif + highlighter kuning, stempel miring, ikon berulang jadi data, adegan terakhir pindah ke gelap total |
| RandomAI matahari | Skala objek yang tumbuh, kartu label di bawah objek |
| FRMWRKD diorama | Kamera dolly 3D melewati objek berlapis, parallax kuat |

## Dugaan (belum terukur)
Easing dan durasi transisi persisnya; tiap cuplikan hanya dilihat pada 1 fps.

## Yang dipakai
Foto cetak berbingkai, duotone navy, kata kunci League Gothic + Playfair italic + JetBrains Mono, highlighter, stempel, titik kuning sebagai benang merah, kamera 3D, gelap total sebelum titik balik.

## Yang sengaja tidak dipakai
Kertas sobek (larangan Afiq), warna merah/oranye referensi (palet proyek asal hanya 4 warna; palet video lain ikut ATURAN PALET), peta (tidak dipilih Afiq), gambar AI.

## Tambahan Afiq
Glow dan halation kuat dengan warna palet video itu: glow di halaman lewat `text-shadow`, halation optik lewat pass ffmpeg `build/halation.sh` pada dunia gelap dan biru.
