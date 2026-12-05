# S13 — Editorial patung + dunia navy glow (ref Afiq 2026-11-29)

Bedah dari `ref1_3fps_00.png` / `ref1_3fps_12.png` (sel = 1/3 dtk) + `ref_study.sh` (scene cut >0.28 hanya di 13,27 dtk).

## DIUKUR (dari sheet)
- Durasi 18,75 dtk, 30 fps, 720x1280. Satu hard cut saja (13,27 dtk); selebihnya pergantian lewat gerak/blur/wipe.
- Babak 1 (0–2,7 dtk) poster editorial TERANG: latar putih kebiruan bergradien + grid tipis, patung klasik (berpikir, laptop di pangkuan) di tengah, judul serif tinggi kontras "ARTIST" dalam kotak seleksi putus-putus + kursor panah navy, kata kecil "ak"/"ko" menempel di pojok judul, subjudul serif ketik huruf per huruf, pil navy kecil berisi italic kapital, paragraf mikro, barcode + tanggal pojok kanan atas, nama pojok kiri bawah, garis busur tipis melintang, daun navy BLUR besar masuk dari pojok (lapisan depan, depth of field).
- Babak 2 (2,7–12,3 dtk) GELAP: hitam → navy #0B3A6E-ish, orb/lingkaran biru blur besar, daun navy blur, chrome teks vertikal mikro di tepi kiri+kanan, tanda sudut (corner bracket) tipis.
  - Kartu post IG 3D miring meluncur dari bawah-kiri lalu tegak (≈1,3 dtk), tepi tebal (kartu berketebalan), label serif italic kapital ketik + pil bergaris putus-putus.
  - Cutout orang (penari, penyanyi, drummer) bergantian di dalam orb biru, pil navy putih-garis "NACHNE WALA" geser masuk dari kanan, kata serif kecil "Fhir chahe wo" diketik di atas.
  - Kartu komentar kaca (glassmorphism) berlapis, judul kecil diketik, keluar dengan blur.
- Babak 3 (13,3–18,75 dtk): tekstur debu/goresan film di hitam-navy, "I'M" sans tebal raksasa lalu mengecil + blur keluar, "ARTIST" geser dari kanan dengan motion blur, label serif italic mikro mengapit (nama, "VFX ARTIST", "Made with after effect").
- Tipe: serif display tinggi kontras (Playfair/Bodoni-ish) + sans grotesk tebal (Inter/Montserrat Black) + serif italic mikro.
- Palet proyek asal (bukan bagian gaya; ikut brand video berikutnya): putih kebiruan #EEF1FA, navy #0D2A57/#123E7A, hitam #050608, biru orb #1F5FA8, putih teks.

## DUGAAN
- Patung + cutout = foto stok yang di-remove-bg; daun = PNG silhouette diberi Gaussian blur.
- Kamera: dolly pelan + parallax antar lapisan daun/orb/subjek.
- Ada SFX whoosh/ketik (audio tidak dibedah).

## Pemetaan ke video asisten AI (proyek patung-glow)
Hook terang editorial (patung + laptop = "ragu coba AI") → masalah limit di dunia gelap (kartu UI 3D miring) → solusi asisten AI (orb biru, pil label per manfaat) → kode FTJBNF dengan kotak seleksi + kursor → penutup teks raksasa sans di tekstur debu.
