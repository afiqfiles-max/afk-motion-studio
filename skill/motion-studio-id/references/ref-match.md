# Tiru referensi secara terukur (ref-match), 2026-12-03

Target Afiq: kalau ada referensi, hasilnya harus mirip **terukur**, tidak cukup "terasa mirip". Analoginya reverse engineering aplikasi.
Penilaian lewat mata atas sheet sudah dua kali gagal: v1 dan v2 proyek lirik lolos mataku, tapi ditolak Afiq karena "kamera kurang dinamis".
Angka di bawah menangkap masalah yang sama sebelum render.

## Dua mode
| Mode | Kapan | Alat ukur |
|---|---|---|
| **Tiru gaya** (default) | isi/topik kita beda, grammar referensi ditiru (S17 proyek lirik) | `scripts/ref_match.py`: statistik jendela (kamera, energi, look, ritme potong) + sheet berdampingan |
| **Tiru persis** | Afiq minta video yang SAMA dibangun ulang (plek-ketiplek) | skill `reverse-any-video` + `npx hyperframes@0.10.10 diff REF HASIL` (SSIM per frame, cut yang hilang/lebih, momen terburuk). `reverse start` butuh HeyGen Pro (belum login, 2026-12-03); `measure` dan `diff` jalan lokal tanpa login |

## Alur tiru gaya
1. **Bedah** (langkah 1a): `ref_study.sh` (sheet), lalu `npx hyperframes@0.10.10 measure cuts REF` untuk cut berikut frame-nya.
2. **Jalur kamera referensi**: `camera_path.py REF.mp4 --to-w <lebar kita> --png build/ref/cam_ref.png --cam-js`.
   - Keluarannya per shot: geser x/y, zoom (dinyatakan sebagai z kamera CSS, `z = P(1 − 1/skala)`), putar, sentak, dan keyframe dengan ease GSAP terdekat.
   - Tulis angkanya ke STYLE.md: laju rata-rata, rentang zoom per shot, sentak per 10 dtk.
   - Keyframe `--cam-js` jadi titik awal `CAM()` tiap adegan. Waktunya digeser ke beat atau lirik kita; amplitudo dan ease-nya dipertahankan.
3. **Bangun**, lalu jalankan `layout_audit` seperti biasa.
4. **Gerbang kemiripan SEBELUM render final**. Bahannya pratinjau murah:
   - panggung 3D: `scripts/snaprender_mb.py base`, `plan`, lalu `preview` (frame base tanpa blur, ±40 dtk encode);
   - komposisi 2D: render draft.

   Lalu jalankan:
   `ref_match.py REF.mp4 build/mb/preview.mp4 --seconds N --ours-cuts <cut asli dari timeline> --out build/qc/ref_match`
   - Exit 1 (ada ukuran inti KURANG): perbaiki dulu, atau tulis keputusan Afiq di BRIEF.md sebelum pass mahal (`sub` / render final).
   - Jangan lupa `--ours-cuts`. Tanpa itu, kilatan, pop lirik besar, dan cut di dalam klip yang diputar di jendela memecah jalur kamera kita. Contoh proyek lirik v3: median shot terbaca 1,2 dtk, aslinya 4,25 dtk.
5. Lampirkan tabel `ref_match.md` di catatan serah.

## Ukuran dan ambang batas (rasio hasil/ref)
| Ukuran | Inti | Lolos | Arti bila kurang |
|---|---|---|---|
| Laju kamera rata-rata (%W/s = laju/lebar frame x 100, sebanding antar-resolusi) | ya | 0,8–1,25 | gerak terlalu pelan/kecil, gerak antar-key terlalu jarang |
| Porsi durasi di shot yang tak pernah berhenti | ya bila ref ≥ 0,5 | ≥ ref − 0,1 | kamera berhenti/ease melambat ke nol padahal referensi terus mengalir |
| Sentak per 10 dtk | ya | 0,7–1,4 | kurang atau kebanyakan punch/whip |
| Porsi frame diam | ya | ≤ ref + 0,05 | ada frame yang diam (keluhan "gak dinamis") |
| Rentang zoom terbesar dalam satu shot | ya | 0,6–1,6 | dolly kurang dalam; referensi sering tarik mundur 3× dari close-up ekstrem |
| Energi piksel (`measure energy` mean_ratio) | ya | 0,8–1,25 | isi layar kurang hidup |
| Median panjang shot | ya | 0,6–1,6 | terlalu sering atau terlalu jarang potong |
| Porsi cut di beat ±2 frame (`--ours-audio`; beat dari `hyperframes beats`) | ya bila ref ≥ kebetulan + 0,2 | ≥ ref − 0,15 | potong mengikuti baris lirik, bukan ketukan. Peluang kebetulan (jendela 4/24 dtk ÷ jarak beat) ikut dicetak: lagu 140 BPM = 0,39 |
| Rentang putar, terang, kontras, saturasi | info | — | grammar sekunder |
| Warmth | info | — | palet ikut BRIEF (gaya ≠ palet), bukan referensi |

## Batas alat (sudah diuji)
- **Akurasi `camera_path.py`** diuji di video sintetis dengan gerak yang diketahui, lebar ukur 640:

  | | Terukur | Sebenarnya |
  |---|---|---|
  | Pan | 300,9 | 300 |
  | Zoom | 1,475 | 1,5 |
  | Geser y | −96,9 | −100 |
  | Putar | 10,09° | 10° |

  Ease pan terbaca tepat. Ease zoom bisa meleset satu tingkat (terbaca `power4` padahal `power3`).
  Pada lebar 320, geser y meleset 17% dan putar meleset 13%. Jangan turunkan `--width`.
- Yang diukur adalah gerak **dominan** gambar. Pada parallax berlapis, yang terbaca adalah lapis dengan tekstur terbanyak. Area polos tidak terukur; kalau blok bertekstur kurang dari 3, alat jatuh ke geser global saja.
- HF `measure cuts` melewatkan transisi kilat. Contohnya referensi proyek lirik 3,42 dtk (dunia bunga ke papan): zoom kumulatif terbaca 8×, padahal sebenarnya 3×. Karena itu `camera_path` menambah cut dari lonjakan beda-frame satu frame (lebih dari 1,8× kedua tetangga). Whip tidak ikut kena karena tetangganya juga tinggi.
- `scripts/motion_energy.py` lama (energi global) memberi v2 = 0,75× referensi, sehingga dianggap hampir cukup. Padahal laju kamera v2 hanya 0,36×, dan Afiq menolaknya. Skrip itu sudah diganti `ref_match.py`.
- Waktu proses: `camera_path` ±3 mnt untuk 21 dtk video 960 px (lebar ukur 640, saat render jalan). `ref_match` total ±4 mnt.

## Angka acuan S17 (referensi "Lautan Bunga", 0–21 dtk, px pada lebar 1440)
- Laju kamera 26,1 %W/s (15,6 px/frame), sentak 16,7 per 10 dtk, porsi diam 0,12. Shot tak pernah berhenti: 0,33 durasi.
- Musik ref 140 BPM. Cut di beat ±2 frame: 71% (0–21 dtk) / 77% (33 dtk), kebetulan 39%; ±1 frame hanya 38%. Cut didekatkan ke beat, tidak dikunci per frame.
- Look: grain bersih (σ 0,26), tanpa vinyet, 10 dari 14 shot DOF dangkal (pita tilt-shift). Jadi `finish.sh` tanpa `--grain` untuk S17.
- Zoom maksimal 3,07× dalam satu shot: pull-out papan 3,42→6,92 dtk.
- Median panjang shot 3,46 dtk.
- Hasil proyek lirik: v2 laju 0,36 (ditolak Afiq). v3 laju 0,54, zoom 0,55, cut di beat 25% vs 71%, sisanya lolos.

## Sumber dan alat luar
- Ide `never_stops`, %W/s, dan cut-saat-bergerak diambil dari [nikolasfaria/video-sharingan](https://github.com/nikolasfaria/video-sharingan) (MIT), lalu ditulis ulang di `camera_path.py`. Kodenya tidak disalin.
  - Repo itu juga mengukur DOF/rack focus, look (grain σ, vignette, bloom, aberasi kromatik), dan audio (kelas musik/SFX, cut di beat). Hasilnya berupa `brief.md` dengan aturan terukur dan bagian **Deviations** (beda yang disengaja).
  - Terpasang di `~/.local/share/video-sharingan` (commit c7c2458, venv sendiri, opencv 5.1). Afiq mengizinkan menjalankannya (2026-12-03).
  - Perintah: `nice -n 19 ~/.local/share/video-sharingan/venv/bin/python -I ~/.local/share/video-sharingan/scripts/sharingan.py analyze REF.mp4 -o <folder style-library>/sharingan --title "<nama>"`. Hasil `brief.md` + `analysis.json`; ringkasannya ditulis ke STYLE.md (bagian "Terukur alat"). Waktu: 9 mnt untuk 33 dtk 960 px saat render jalan.
  - Pakai untuk: optik (DOF per shot, rack focus), look (grain, vinyet, bloom, aberasi), kelas audio + BPM, kosakata gerak per shot.
  - Jangan pakai untuk zoom/putar: pelacak LK-nya hanya membaca geser, jadi shot orbit/punch-in terbaca laju ±0 (S17 shot 7–14). Angka kamera tetap dari `camera_path.py`.
  - "Cut di beat"-nya memakai jendela ±1 frame, jadi lebih ketat dari `ref_match` (S17: 0,385 vs 0,77). Baca keduanya bersama angka peluang kebetulan.
- Format brief dari repo yang sama dipakai di STYLE.md: tiap aturan berupa target mutlak yang bisa diuji ("dolly 3x dalam 3,5 dtk, ease power2.inOut"), bukan "zoom sedikit lagi". Beda yang disengaja dicatat di bagian Deviations.

