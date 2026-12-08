# STYLE S19 — kata satu-satu krem↔hitam glow (grammar terukur dari R1; palet TIDAK ikut gaya)


## Grammar TERUKUR (sheet 12 fps + frame tiap cut, `build/ref/`)
- Cut (scene>0.28): 1.44 3.04 4.80 7.64 8.52 10.72 11.88 13.40 15.60 17.56 19.44 → shot 0,9–2,8 dtk (rata ±1,6).
- Dua dunia bergantian: krem #FAF6EF rata + objek hitam #1E1E1E, dan hitam #050505 dengan glow putih lembut di belakang subjek. 6 pergantian dunia dalam 21 dtk.
- Teks: sans neo-grotesk semibold kecil (±4% tinggi frame), muncul **per kata**: tiap kata masuk abu-abu terang + blur ±6 px lalu jadi tinta penuh dalam ±0,17 dtk (2 frame). Satu kata kunci per shot 2× lebih besar, warna aksen (merah #E0101E di ref), bobot bold.
- Kata kunci kadang diganti benda: huruf "o" → bola mata 3D, "O" merah raksasa menggantikan kepala.
- Transisi: (a) bilah hitam vertikal geser dari kanan menutup layar (4.83, 13.42), (b) punch zoom + blur gerak ke crop (1.42), (c) hard cut krem↔hitam (7.64, 15.58, 19.42), (d) blur-in dari putih (3.0, 8.5).
- Kamera (terukur `camera_path.py`/`ref_match.py`, R1 0–21 s | 21–40 s): laju rata-rata 13,3 | 14,0 %W/s; sentak 21,4 | 22,1 per 10 dtk; frame diam 28 | 26 %; rentang zoom terbesar 1,38×; putar terbesar 20,2°; median panjang shot 1,56 | 1,52 dtk. Pola: punch pendek (power3/4.out ±0,15 dtk) di tiap kata lalu drift pelan, reframe instan di potongan, roll sampai ±20° di akhir shot counter (15,0–15,5), dolly maju kuat di adegan kerumunan (7,6). Keyframe mentah: `build/ref/cam_ref.txt`.
- Kedalaman (DUGAAN cara buat, terukur hasilnya): objek latar depan besar abu-abu ter-blur (blok, ikon reels, lingkaran) di pojok, bergerak lebih cepat dari subjek = parallax; figur kerumunan depan blur, tengah tajam.
- Ornamen: barcode, deretan badge kecil "HD 4K", lingkaran halftone abu lembut di belakang teks, garis putus-putus melengkung, kurung siku [ ] di sekitar label.
- UI: profil IG (avatar, 3 angka, ikon tab, grid 3×3) yang tile-nya berubah ukuran (masonry) ±0,08 dtk sekali; angka hitung naik (0→94, 1923+→50000+) di dalam bar progres / di bawah ikon.
- Kartu gelap miring 3D yang berputar menuju datar sambil angka 0x→10x naik dan grafik garis tergambar.
- Penutup: hitam, teks glow putih per kata, satu kata aksen.

## Palet (ATURAN PALET: brand asisten AI, bukan merah ref)
Krem ref → asisten AI #FAF9F6; hitam ref → asisten AI DARK #17181B; merah aksen → gradien asisten AI #0040DC→#0064E0→#0082FB; glow putih + biru #0082FB.

## Peta adegan
| Adegan | Dunia | Grammar ref yang dipakai |
|---|---|---|
| s1 0–3,3 | krem | profil + grid tile masonry (0–1,4), punch zoom ke crop + kata per kata di kanan, kata kunci HABIS |
| s2 3,3–5,9 | krem 3D | blok abu blur latar depan + barcode + halftone, kata kunci LUDES dengan api 3D pengganti huruf (≈ bola mata), keluar lewat bilah hitam |
| s3 5,9–9,3 | hitam | maskot asisten AI di tengah + kata di atas kepala, garis neon bergerigi digambar (≈ starburst merah) |
| s4 9,3–13,7 | hitam 3D | kerumunan maskot: depan blur, tengah tajam, dolly maju |
| s5a 13,7–16,2 | krem 3D | ikon raksasa blur depan/belakang (≈ ikon reels) + kartu tugas |
| s5b 16,2–19,2 | krem | bar progres hitung naik (≈ "This exact 0→94") |
| s6 19,2–23,9 | hitam | pola logo raksasa redup (≈ pola mata) + counter glow + roll |
| s7 23,9–26,4 | krem 3D | kartu gelap miring berputar + grafik garis + [ KURUNG ] |
| s8a 26,4–29,9 | krem | lingkaran abu blur di pojok + batang tumbuh (≈ Growth/Day's) |
| s8b 29,9–31,9 | hitam | jam 3D + angka 48 JAM glow |
| s9a 31,9–34,2 | krem 3D | screenshot asli lembar undangan (kode ditutup) dimiringkan, kunci blur di depan |
| s9b 34,2–36,5 | krem | grid profil kembali (callback s1) → caption Reels |
| s10 36,5–40,4 | hitam | glow per kata + kata aksen CAPTION, maskot melambai |
