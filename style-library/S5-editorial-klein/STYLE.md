# STYLE — bedah referensi (2026-11-18)

Referensi: YouTube `<id privat>` "How to Edit VIRAL Talking Head Videos Using ONLY Claude! (New Minimal Style)" — hasil reel 18:49–19:58 (`build/study/reel_2fps.png`, `reel_big.png`), analisis 0:46–6:06 (`analisis.png`), eksekusi 11:44–17:49 (`eksekusi.png`). Referensi kedua (cari sendiri): situs resmi situs resmi lembaga (palet, foto, rekognisi) + build lama `kursor-reels`.
Tiru grammar, bukan isi. Referensi = talking head; kita tanpa wajah, jadi "A-roll" diganti plate foto/arsip kampus.

## Diukur (dari sheet)
| Unsur | Nilai di referensi |
|---|---|
| Potong adegan | 11 cut dalam 64 s (scene>0.28): rata-rata 5,8 s per dunia, tapi di dalamnya kata baru tiap 0,3–0,6 s |
| Caption | Selalu ada. Kata pengantar kecil (≈2,2% tinggi frame, sans 500) + SATU kata kunci raksasa (≈6–8% tinggi, sans 800–900, tracking rapat −3%). Kata kunci kadang serif italic (≈Playfair italic) — "steady.", "San Diego.", "brutal.", "courage" — biasanya biru |
| Masuk kata | Kata per kata, blur → tajam (≈0,15 s), tanpa geser posisi. Kata raksasa muncul blur lalu fokus ("secure", "spirals", "agility") |
| Dunia (plate) | (a) Foto/lukisan klasik berbutir, tepi gelap; (b) kertas putih tulang bertekstur awan + grid titik; (c) hitam pekat grid titik; (d) biru Klein penuh + grid titik/vinyet |
| Warna aksen | Satu biru Klein (≈#1E4BFF). Highlight = kotak biru di belakang angka ("42 years") |
| Grafik | Garis putih tipis + titik biru menyala di ujung, sumbu tipis, menggambar diri |
| Ilustrasi | Figur dicat biru kasar (tepi kuas, noise) di kertas; potret halftone biru di latar biru + cincin orbit tipis + label kecil yang muncul di sekeliling |
| Foto pribadi | Polaroid/foto berbingkai putih, miring 3–6°, ditumpuk, masuk bergantian |
| Transisi | Busur garis biru tebal menyapu frame (arc wipe), whip blur antar lukisan, potong keras ke plate baru di batas frasa, dip ke gelap |
| Kamera | Push lambat konstan di plate foto/lukisan; teks diam setelah mendarat |
| Suara (dari daftar Claude di tutorial) | musik sinematik, klik untuk teks, highlight untuk grafik, whoosh untuk transisi, 74 SFX |

## Dugaan (tidak bisa diukur dari sheet)
- Font: Inter (tutorial menyebut "Inter" di analisis) + serif italic mirip Playfair/Instrument Serif.
- Grain/tekstur kertas ≈ 3–6% opacity; vinyet ≈ 25–35%.

## Pemetaan ke video kita
| Grammar referensi | Adegan kita |
|---|---|
| Caption lead kecil + kata raksasa, serif italic biru | SEMUA adegan (rail VO kata per kata, kata kunci per frasa) |
| Kertas putih tulang + grid titik | S1 hook, S3 peta, S4 akses, S8 biaya, latar dasar |
| Navy pekat + grid titik + grafik garis titik nyala | S7 CPNS (grafik 2019) |
| Arsip/lukisan berbutir tepi gelap | S2 foto sejarah, S4 lukisan PD (siapa saja / usia / kerja) |
| Potret halftone biru + cincin orbit + label | S2 Presiden → Keppres 41/1984 |
| Figur dicat biru kasar | S5 wisudawan (2 juta alumni) |
| Polaroid miring bertumpuk | S5 wisuda + lembaga rekor, S6 sertifikat |
| Kotak highlight di belakang angka | "ke-45", "850 RIBU+", "#1" (pakai kuning #F4FF00 di atas navy, biru di atas kertas) |
| Busur garis biru menyapu | transisi S4→S5 dan S8→S9 |

Palet proyek asal (Tentang kampus; bukan bagian gaya, lihat ATURAN PALET di style-library.md): kertas `#FFFFF7` · biru `#0153FF` · kuning `#F4FF00` · navy `#003466`.

## Tambahan bedah rea-video (2026-11-20, `rea/`, + cek visual Claude)
Catatan: sumbernya rekaman layar YouTube 1920×1080 dengan reel 9:16 kecil di tengah, jadi ukuran teks relatif terhadap frame penuh dan OCR (kata nempel, "米") kurang akurat. Yang dipakai di sini cuma pola dan waktunya.

| Unsur | Diukur rea-video | Catatan |
|---|---|---|
| Asal gambar | A-roll = **talking head syuting asli** (host di depan mic RODE + potongan podcast tamu, ±21–47% durasi); b-roll = plate kode/MG ±51%; foto arsip B&W berbutir + push (shot 9, 13, 14) | Tool mencap 43% "AI" hanya karena bukti 24 fps (noise sensor hilang di transcode YouTube); dari cek visual semuanya syuting asli. Penggabungan (fusion) tetap menyisakan 26% "AI", abaikan |
| Ritme | 26 shot dalam 70 s, **21,4 cut/menit, rata-rata 2,69 s**; A-roll dan b-roll berselang-seling, tamu dipotong punch-in (CU ↔ ECU) | lebih rapat daripada ukuran lama (11 cut/64 s dengan scene>0.28), karena punch-in ikut terhitung |
| Framing talking head | CU 83%, ECU 13%, MCU 4%; kamera diam 53%, gerak halus 38% | |
| Lighting talking head | key ¾ dari kiri setinggi subjek + fill, rasio ±2,2:1, lembut, ±5000K, latar beda suhu warna (lampu praktis hangat), latar bokeh | relevan untuk syuting talking head talking head kampus |
| Grade | gelap, kontras rendah, sejuk | |
| Subtitle | 46 baris; masuk: muncul langsung ×14, ketik ×12, **scale pop ×8**, fade ×3; kata kunci ganti warna saat diucapkan | `rea/packaging/subtitles.srt`, `overlays.ass` |
| SFX | **38 hit, 15 jenis** (whoosh, click, ding, dll.); 8 di subtitle masuk, 7 di label masuk, 5 di cut; **tidak kena beat** | sampel per jenis: `rea/sfx/` (atau `stems/effects.wav`) |
| Musik | **tidak ada bed musik yang terdeteksi terus-menerus** | bertentangan dengan "musik sinematik" dari daftar Claude di tutorial. Kemungkinan musiknya sangat pelan; anggap minimal |
