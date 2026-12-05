# S12 — gabungan dua referensi agregator (Afiq 2026-11-28)

Catatan nama file: "tablescape" dan "side hustle" TIDAK cocok dengan isinya (dicek lewat sheet 1 fps dan 3 fps). Ref A = video MG gelap + talking head tentang cold outreach editor (37,9 dtk). Ref B = sejarah resleting/penemuan gaya foto-komposit vintage + CTA aplikasi (40,2 dtk). Keduanya 720x1280, 30 fps, dengan audio.

## Ref A (DIUKUR dari sheet; angka warna dari piksel)
- Potongan keras: 6,7 · 8,2 · 11,0 · 14,1 · 16,5 · 17,9 · 25,1 dtk. Antar potongan, teks berpindah di dalam adegan (tidak cut).
- Dua dunia: gelap (hitam ke navy) dan krem `#FCF1D0` (diukur). Pindah dunia lewat kilatan putih/oranye (light leak) sekitar 0,2 dtk.
- Teks: kata demi kata muncul kecil (±5% tinggi frame), kata kunci tebal dan lebih besar ("editor." tebal, "as a video" tipis kecil di bawahnya), tracking rapat, sans netral tanpa dekorasi.
- Garis jalur bercahaya (amber di gelap, oranye tebal di krem) melintasi beberapa adegan = jangkar visual, bergerak dan menikung.
- Chrome HUD: tanda siku di tepi, tick vertikal, teks mikro koordinat vertikal di tepi kanan ("455 JK / 785 O").
- Kursor outline berklik, kotak seleksi biru di atas teks ("thousands of editors"), bubble chat biru mengetik di dalam lingkaran hitam.
- Talking head disela adegan MG; caption satu-dua kata putih di bawah dagu.
## Ref B (DIUKUR dari sheet)
- Potongan: 2,5 · 8,2 · 15,8 · 17,5 · 19,7 · 21,5 · 28,9 · 29,5 · 31,3 · 34,9 · 35,1 dtk. Rata-rata satu "bidang" ±3 dtk.
- Dunia: flat-lay meja kayu dilihat dari atas, kertas perkamen bertepi sobek, vinyet spotlight oval di atas kertas, foto potret dan gedung tonal sepia. Aksen merah bata untuk angka dan kata kunci, tinta navy untuk teks utama.
- Teks: mesin ketik (Special Elite-like) kecil + serif/sans tebal besar; huruf mengetik di pita kertas sobek; angka tahun besar merah.
- Objek cutout (sepatu bot, tangan, jam, lentera, jaket) masuk dengan gerak fisik; tangan melempar objek sebagai transisi bermotion blur.
- Papan pin + benang, tiket bernomor (hitung angka), buku terbuka memunculkan mockup HP (CTA).
## Yang dibawa ke video kita (grammar, bukan isi)
1. Hook dunia gelap: kata kecil muncul satu-satu, kata kunci tebal, garis kuning bercahaya, chrome HUD, kilatan sebagai transisi (Ref A).
2. Dunia kertas: meja flat-lay, objek cutout berpindah dengan tangan/gerak fisik, pita sobek berisi teks ketik, benang pin (Ref B).
3. CTA: buku terbuka memunculkan HP dengan layar admisi asli, kursor/jari mengklik (Ref B + kursor Ref A).
4. Garis kuning = jangkar: garis jalur (A) → benang pin (B) → garis bawah URL.
## Palet proyek asal (tablescape-daftar; ditetapkan Afiq 2026-11-28 untuk video kampus itu — BUKAN bagian gaya, jangan disalin ke video lain; lihat ATURAN PALET di style-library.md)
`#FFFFF7` kertas · `#0153FF` biru · `#F4FF00` kuning (isi/garis bercahaya, tidak jadi teks di kertas) · `#003466` navy (tinta + dunia gelap). Padanan: krem Ref A → kertas #FFFFF7; amber/oranye → kuning #F4FF00 di gelap dan biru #0153FF di kertas; sepia/coklat Ref B → duotone navy-kertas (foto dan kayu di-gradasi ke palet), merah bata → biru. Tidak ada coklat/oranye/merah di layar.
## Cara praktik (hasil riset, sumber dicek 2026-11-28)
Dicek lewat WebSearch; tutorial AE mengonfirmasi teknik, sedangkan implementasi mengikuti stack HyperFrames + GSAP:
- Kolase kertas AE: rotoscope/cutout objek, tekstur kertas asli di atas solid, "paper lift" = skala dan jarak bayangan dianimasikan bersama ([Tuts+ collage](https://photography.tutsplus.com/collage-animation-in-after-effects--ytc-45c), [Tuts+ Saul Bass](https://photography.tutsplus.com/tutorials/how-to-create-a-saul-bass-style-title-animation-in-after-effects--cms-109184)). Di sini: PNG cutout + `filter: drop-shadow` yang di-tween dengan skala; tekstur Paper001-006 CC0.
- HUD AE: shape layer + stroke animasi + glow ([AEJuice HUD](https://aejuice.com/blog/how-to-create-a-hud-animation-in-after-effects/)). Di sini: SVG path + DrawSVG-style `stroke-dashoffset` (sembunyikan path sebelum digambar, lessons F5) dan komponen `telemetry-hud` (kurung sudut menggambar diri, nilai berdetak) sebagai acuan kode.
- UI + kursor AE: ketik, kursor, rampa gradasi ([SozAI Apple UI masterclass](https://sozai.app/transcript/create-viral-apple-style-ui-animations-after-effects-masterclass/index.md)). Di sini: `lib/motion-rig.js` cursorMove/Click + `agent-cursor`/`cursor-text-select` registry.
- Kinetic type: kata per span, pekerjaan struktural per kata ([School of Motion kinetic type](https://www.schoolofmotion.com/tutorials/kinetic-typography-after-effects-part-1)); GSAP stagger per kata, bukan SplitText berbayar.
- Registry HyperFrames (dibaca source-nya): `typewriter` (kemajuan huruf lewat max-width, caret berkedip deterministik), `torn-paper-rip` (tepi sobek dari tabel seeded LCG, jalur clip-path murni fungsi waktu), `organic-light-leak-overlay` (CSS), `vignette`, `inline-highlight`. WebGPU (lens-flare, light-leak shader) gagal di VPS tanpa GPU: pendar dibuat CSS + `halation.sh`.
