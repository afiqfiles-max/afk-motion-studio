# S18 lyric UI + pill swarm (2 referensi, kreator sama dengan S17)

Bedah 2026-12-04 ronde 2: sheet 12 fps seluruh video + tiap frame (24/30 fps) di transisi kunci
(`/tmp/s18study`, dibangun ulang dengan `ffmpeg -vf fps=12,...,tile=6x5`). Ronde 1 (1 fps + 3 fps) salah membaca
banyak grammar: Afiq menolak hasilnya ("kurang ketat jarak frame-nya"). Semua angka di bawah dari frame bernomor.

- A `ref_a_showreel.mp4` 960x720 (4:3) 24 fps 35,9 s. 0–21 s motion, 21–35 s footage HP + caption warna, logo pudar.
- B `ref_b_phone_lyric.mp4` 720x720 (1:1) 30 fps 20,6 s. Lagu: baris lirik dipakai sebagai teks UI.
- Isi kata, wajah, merek, slogan referensi TIDAK disalin (A memuat slogan politik; B memuat wajah orang nyata).

## A — showreel (urutan, detik terukur)
1. **Kawanan pil, 0–1,40 s.** Latar hitam + grid tipis abu (garis 1 px tiap ±40 px, opasitas rendah). Frame 0 kosong;
   pil pertama masuk di frame 1 sebagai BLOK WARNA polos, teksnya muncul 1 frame kemudian. Tiap 1–2 frame pil baru
   (atau 2–3 sekaligus) masuk sampai frame penuh pada ±0,5 s. Pil = kapsul datar horizontal (radius = ½ tinggi), BUKAN
   ekstrusi tebal; tumpang tindih rapat dalam baris-baris miring tipis (perspektif ringan, sedikit rotasi Y).
   Isi pil: titik bulat + kata besar sans tebal + 2 baris kecil di kanan (judul/tahun). Teks kata kena RGB split
   (pinggir merah/biru) dan kadang garis pindai. Kotak pelacak merah kecil (1 px, berisi titik hijau) menempel di
   huruf, pindah tiap 2 frame, kadang kotak besar membingkai satu pil. Warna pil: biru #1E2BFF, merah #E8141B,
   limau #7CF03A, ungu #8A3CFF, magenta #C21FB0, abu #3A3A3A, putih/krem, cokelat. Kamera dorong pelan (skala naik
   ±15% dalam 1 s) + gambar sedikit kabur (DOF) di pil jauh.
2. **Dorong ke pil kait, 1,40–2,58 s.** 1,40: satu pil putih raksasa di bawah ("• Kata" hitam) memenuhi ½ frame,
   pil lain di atas kabur DOF. 1,92: whip. 2,00–2,17: frame penuh merah (masuk ke pil merah, blur). 2,25–2,5:
   kata raksasa hitam lewat kabur di atas merah, lalu pil merah "• KAIT" utuh terlihat (jarak menjauh).
3. **Dinding kata + foto, 2,58–4,92 s.** Potong keras ke dinding: sel lebar = panjang kata (bukan grid seragam),
   tinggi baris tetap, warna sel jenuh campur (cyan, limau, biru, ungu, merah, magenta, kuning) + SEL FOTO (crop mata
   berkacamata) di sela. Zoom-out kontinu 2,3 s (bukan 1 s) dari ±6 sel per baris ke tekstur (sel < 3 px) di 4,5 s.
4. **Kata di atas foto, 4,92–5,92 s.** Mosaik jadi foto wajah ditile; sel kata tersisa jarang (titik-titik warna)
   di atasnya, berganti tiap 2 frame; 5,83 kembali ke dinding padat sel kecil.
5. **Papan pelacak, 6,0–8,0 s.** 6,0–6,4 dinding kata larut ke papan putih. Foto potret abu-abu (± 20, ukuran campur)
   berbingkai tipis, kotak deteksi wajah hijau di wajah, garis tipis abu menghubungkan foto, judul tulisan tangan kecil
   di kiri atas ("SHOWREEL@2026"). Foto berganti/bergeser tiap 2–3 frame (jitter, bukan geser lambat).
6. **Potret + step-repeat, 8,08–10,2 s.** Potret abu-abu layar penuh + maskot kartun di samping wajah; tiap 2 frame
   wajah ditukar (glitch blok). 8,9: 3 baris; 9,0 5 kolom; 9,25 6; 9,5 10; 9,67 14; 10,0 ±20 kolom: jumlah kolom ±naik
   1,5–2x tiap 0,25 s dan foto sumber BERGANTI tiap langkah.
7. **Dunia lirik serif, 10,25–17,4 s.** Satu baris lirik per dunia, dunia ganti tiap 1,0–1,6 s:
   langit+daun+kupu-kupu (10,25), meja kayu+kaleng film (11,58), merah gelap (12,08), kolase putih (12,92),
   taman bunga (13,83), bukit ungu (15,0), panggung (16,67). Lirik: serif display rapat (tracking negatif), 2 baris
   besar (baris 2 menimpa sebagian baris 1), keterangan kecil di bawah. Kata masuk per kata dengan blur fokus (DOF) dan
   naik sedikit; partikel kupu-kupu/daun lewat di DEPAN teks; kamera dolly maju; transisi = whip/zoom blur.
   Kolase putih memakai sans kapital biru tipis sebagai ganti serif.
8. **Poster grafiti, 17,4–18,8 s**; potret ilustrasi gelap vignet (18,8–19,7).
9. **Orbit wajah, 19,75–21,0 s.** Potret abu-abu di tengah + maskot + kotak deteksi wajah; cincin ubin duotone
   (merah, biru, cyan, hijau, kuning, ungu) mengelilingi seperti bunga; potret tengah ganti tiap 2 frame; garis
   putus-putus tipis keluar dari wajah.
10. 21–35,9 s: footage HP vertikal di tengah kanvas putih + caption warna "nama : pesan" (pink, biru, hijau, merah
    sans tipis), logo grafiti abu pudar ke putih.

## B — phone lyric (urutan, detik terukur, 30 fps)
1. **Polaroid di oranye, 0–1,0 s.** Latar oranye #F2501E penuh + status bar iOS (jam kiri, sinyal kanan) + judul lagu
   kecil putih di bawah. Kartu foto polaroid miring ±8° dengan klip kertas pink + stiker doodle (sinar kuning, not
   musik, bunga, gelombang biru). Tiap beat (±0,5 s) isi foto berganti lewat 1 frame putih kosong; stiker ikut ganti
   (burst kuning/pink/cyan, bebek). Gelembung chat biru kecil di kiri bawah berisi baris lirik, diketik.
2. **Ledakan kolase, 1,0–1,9 s.** Foto crop wajah menumpuk 1–2 per frame sampai frame penuh (blur gerak tiap foto baru),
   gelembung chat tetap di depan. 1,9–2,0: spin blur (rotasi + zoom kabur) 3–4 frame.
3. **Layar jadi pesan, 2,0–3,8 s.** Seluruh frame (oranye+kolase) MENGECIL jadi gambar lampiran di thread iMessage
   putih (avatar memoji + nama di atas, gelembung abu = lirik di kiri, gelembung biru di kanan, kolom iMessage +
   baris app + keyboard QWERTY di bawah). Kamera chat zoom-in pelan; gambar di dalam pesan terus beranimasi
   (kolase menyusut jadi 1 polaroid).
4. **Lock screen, 3,83–4,9 s.** Potong keras. Gradien merah-magenta, tanggal + jam besar + widget cuaca. Notifikasi
   gelap tembus pandang (ikon kiri, judul app tebal, "15m ago" kanan) masuk dari bawah tiap ±0,1 s sampai 3 bertumpuk;
   ISI notifikasi = lirik yang diketik per kata ("It's impossible to ignore you"). 4,5–4,83: tumpukan bergeser/zoom
   out, 4,92 hitam.
5. **Kartu viewer foto, 5,0–8,3 s.** Latar hitam bergelombang halus. Kartu putih membulat (UI viewer: "Today", ×,
   ikon bawah) MEMBUKA dari kapsul kecil (5,08) ke kartu penuh (5,25) lalu menyusut kiri; kartu baru masuk dari kanan
   tiap ±0,7 s, bertumpuk horizontal dengan paralaks; kamera dolly mengikuti kartu terbaru; stiker bunga/bintang/smiley
   pop di sudut kartu. Isi kartu = video.
6. **Scrapbook lirik, 8,33–12,7 s.** Cutting mat hijau di meja kayu, tali manik-manik warna dari atas, foto ditempel
   satu per beat (miring), kupu-kupu merah. Lirik serif PUTIH tetap di KIRI BAWAH selama adegan: baris 1 kecil
   berjarak lebar "must you make", baris 2 besar rapat "me laugh so much?" + stiker pelangi/kaset di kanannya;
   kata bergeser sedikit per beat. Overlay cahaya: api/light leak oranye menyapu diagonal tiap ±0,5 s, kilat pelangi
   (lens prism). 11,75 dan 12,25: flash overexposure hangat → 12,33 kuning penuh.
7. **Medan piksel hijau, 12,75–17,1 s.** Kanvas putih; blok hijau kroma #00FF00 (±1/30 lebar frame) berkedip ACAK
   TIAP FRAME, kepadatan naik-turun (bukan wipe sekali). Kartu video membulat membuka dari GARIS tipis (12,77) jadi
   kartu (12,83–13,0). Lirik kecil sans hitam di atas tengah, diketik per kata. Kupu-kupu PIKSEL (mosaik biru/ungu)
   terbang melintas kartu. Stiker pertanyaan gaya IG di kanan bawah kartu. Subtitle samar di bawah kartu.
8. **Penutup, 17,17–20,6 s.** Putih polos. Lirik sans tebal kecil RATA KIRI di sepertiga atas, diketik per kata tiap
   ±0,5 s ("say" / "goodnight" / "and" / "go"). Dua ilustrasi kecil di kanan bawah (masuk 17,25 dan 17,33) + label
   mini di atasnya ("a × b").

## Dugaan
- A di After Effects (#aftereffects): pil = shape layer 2.5D, kamera AE + DOF, RGB split efek.
- B: UI iOS = screen recording/mockup asli yang dianimasikan; medan hijau = layer kotak acak ber-expression `random()`
  per frame; kupu-kupu piksel = efek Mosaic pada klip kupu-kupu.

## Pemetaan ke kit `lib/styles/s18_lyric_ui.py`
PILLS (A1–2), WALL (A3–4), BOARD (A5), REPEAT (A6), WORLD (A7), ORBIT (A9) · POLAROID (B1–2), CHAT (B3),
LOCK (B4), CARDS (B5), SCRAP (B6), PIXFIELD (B7), END (B8). Footage/caption (A10) memakai S16.
