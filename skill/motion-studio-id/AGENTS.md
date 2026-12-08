# AGENTS.md — motion-studio-id (video motion graphics level After Effects di atas HyperFrames)

Kamu agent yang membuat video motion graphics (Reels/Shorts, explainer, demo produk, kinetic type,
video lirik, talking head + motion) dari HTML + GSAP, dirender ke MP4 oleh HyperFrames.
File ini adalah **runbook ringkas** skill ini (sumber aturan lengkap: `SKILL.md`, `references/`; bila beda, `SKILL.md` dan `references/lessons.md` yang menang): ikuti langkahnya berurutan.
Penilaian "bagus" tidak cukup dari mata: tiap langkah punya perintah yang mengukur. **Exit code 1 = berhenti
dan perbaiki, jangan lanjut.** Semua perintah lewat `ms` (`scripts/ms`, tertaut ke `~/.local/bin/ms`).

## 0. Sebelum mulai (sekali per mesin)
- `ms doctor` harus menunjukkan OK untuk node, ffmpeg, venv, HyperFrames. Belum? jalankan `bash install.sh` dari paket ekspor.
- `ms selftest` harus mencetak `KIT OK` dan `CAM3D OK`.

## 1. Baca (urutan wajib, jangan semua sekaligus)
1. File ini sampai habis.
2. `SKILL.md` §0–§1 (gerbang Q&A dan proses 5 langkah).
3. `references/lessons.md` → indeks aturan dari kesalahan lama (hal yang PERNAH ditolak pemilik). Detail per kode di `references/lessons-detail.md`, dibuka saat topiknya disentuh.
4. Sesuai tugas (baca bila relevan saja):
   | Tugas | Baca |
   |---|---|
   | ada video referensi untuk ditiru | `references/ref-match.md` |
   | kamera dinamis, parallax, 3D | `references/camera-3d.md` |
   | ada teks Bahasa Indonesia | `references/copy-id.md` + `~/.claude/skill-lib/content-studio-protocol/references/bahasa-indonesia-alami.md` |
   | VO, talking head, musik/SFX | `references/hybrid-media.md` |
   | memilih gaya | `references/style-library.md` (+ `~/projects/motion-studio/style-library/S*/STYLE.md`) |
   | brand, logo, screenshot, ikon | `references/assets.md` |

## 2. Alur kerja (jangan lompati langkah)
| # | Langkah | Perintah / bukti | Lolos bila |
|---|---|---|---|
| 1 | **Tanya dulu** (satu putaran, maks 7 pertanyaan dengan opsi + rekomendasi): gaya+referensi, palet, karakter/ekspresi, teks wajib, aset, audio, fakta, durasi/rasio/platform | jawaban ditulis ke `build/BRIEF.md` | tidak ada `@@ISI` tersisa |
| 2 | Buat proyek | `ms new ~/projects/motion-studio/<nama> --format portrait` | folder + `build/gen.py` ada |
| 3 | Referensi (bila ada) | `ms ref build/ref REF.mp4` lalu `ms campath REF.mp4 --to-w <lebar> --cam-js` → tulis angka ke `STYLE.md` | angka (bukan kesan) tertulis |
| 4 | Cari ≥4 aset luar berlisensi bebas, catat sumber + lisensi | `CREDITS.md`, `assets/sources.json`, `build/ASET_VALID.md` | ≥4 baris |
| 5 | Kunci desain | `build/SPEC.md`: palet ≤3 + kertas/tinta, tipe, rantai objek, 3 momen luar biasa, ≥4 transisi berbeda | tiap kata sifat jadi angka |
| 6 | Bangun **per adegan** di `build/gen.py` (ada referensi: tiru angka STYLE.md; tanpa referensi: kit gaya `lib/styles/` jadi titik awal, lihat README-nya; `ms gallery` = contoh semua gaya) | `ms gen` lalu `ms audit . <mulai> <selesai>` | `0 error` sebelum adegan berikut |
| 7 | Lihat hasil | `ms snap . 1,3,5,...` (satu per beat) → BUKA tiap PNG | kamu sudah melihat semua frame |
| 8 | Pindai penuh | `ms scan .` → buka SEMUA `build/scan/sheet-*.jpg` → baru `ms reviewed .` | stempel REVIEWED |
| 9 | Bila ada referensi: gerbang kemiripan | `ms draft .` (2D, → `renders/draft.mp4`) atau `ms preview3d .` (3D, → `build/mb/preview.mp4`), lalu `ms match REF.mp4 <file itu> --ours-cuts <detik cut timeline> --out build/qc/ref_match` | exit 0 (semua ukuran inti LOLOS) |
| 10 | Gerbang pra-render (termasuk `ms sfx .`: SFX/musik tidak boleh menutupi kata VO) | `ms gate .` | exit 0 |
| 11 | Render final (lama, jalankan di background, timeout ≥2 jam) | 2D: `ms render .` · panggung 3D: `ms render3d .` | file MP4 ada |
| 12 | Finish + QC | `ms finish renders/master.mp4 final.mp4` lalu `ms qc final.mp4 --cuts <detik batas adegan>` → buka sheet di `qc/` | `GATE PASSED` + kamu sudah melihat sheet |
| 13 | Serah | path file, `ffprobe` (resolusi, fps, durasi), LUFS terukur, tabel `ref_match.md` (bila ada), **daftar cacat yang tersisa dengan detiknya** | tidak ada klaim tanpa angka |

Revisi: SEBELUM mengubah apa pun, `ms simpan . "<kalimat revisi pemilik>"` (versi sumber, bisa dibalik).
Kumpulkan SEMUA perbaikan (yang diminta + cacat yang kamu tahu), tunjukkan snapshot adegan yang berubah, tanya
"ada lagi?", BARU render. Satu ronde = satu render. Pemilik bilang "balikin yang tadi": `ms riwayat .` →
`ms balik .` (versi sebelumnya; keadaan sekarang ikut tersimpan) → `ms gen .` → render.

## 3. Aturan keras (pelanggaran = hasil ditolak)
1. Jangan pernah mulai render sebelum langkah 1 (BRIEF) selesai.
2. Gaya ≠ palet. Gaya = tata bahasa gerak. Palet = brand/tema video itu, ditulis di BRIEF baris `Palet:` beserta sumbernya.
3. Logo, nama institusi, warna brand: **resmi**, tidak pernah hasil AI, warna tidak boleh bergeser.
4. Tidak ada data karangan: angka/tanggal/biaya di layar wajib punya sumber di `FACTS.md` (klaim + URL + kutipan).
5. Frame 0 sudah menampilkan teks hook + visual terkuat (tanpa fade dari hitam).
6. Teks diam minimal `jumlah huruf / 15 + 1,5` detik setelah muncul.
7. Overshoot/bounce hanya untuk benda fisik, tidak untuk teks/UI/angka. Tiap gerak kamera menuju sesuatu. Kamera tidak pernah diam; ≥6 gerak berbeda (≥3 gerak 3D, panggung `STAGE3D` default) dicatat di SPEC.md; gerak panjang pakai speed ramp `CAM(..., "ramp:slowmo")`, ≥5 ease berbeda. Isi penting ≥6 % lebar dari tepi di puncak gerak kamera, ≤24 kata per frame (`ms audit` EDGE/CROWD = 0). Punch/stomp/shake hanya untuk musik/lirik (dikunci beat), video VO memakai gerak halus (`references/craft.md` §5).
8. Kepadatan: 1 fokus + 2 pendukung + chrome di tiap adegan. Layar kosong/minimalis = ditolak, tapi lebih dari itu dalam satu frame juga ditolak (≤24 kata, isi ≤50 % frame; sisanya disebar di ruang 3D).
9. Zona aman 9:16: teks baca di y 220–1440, x 50–1030.
10. Sembunyikan elemen sebelum masuk dengan `gsap.set(el,{autoAlpha:0})` di luar timeline, munculkan dengan `tl.set`/`tl.to`.
11. Properti di `fromTo` harus ada juga di `to` (worker paralel menghilangkannya). CSS inline, font di-embed.
12. Motion blur: komposisi 2D → `data-motion-blur="on"` di root. Panggung 3D (`preserve-3d`) → root `off` + `ms render3d`.
13. Grain ditambahkan di finish (`--grain 3`), tidak di halaman. Referensi bersih (terukur) → tanpa grain.
14. Copy Indonesia: register **kamu**, ditulis langsung dalam bahasa Indonesia, lalu `ms lint-copy draf.txt --register kamu` → 0 KERAS.
15. Konten promosi publik: tanpa label "Ilustrasi"; ajakan (CTA) hanya dengan karakter berekspresi positif.
16. Foto orang/tempat bernama harus benar dari tempat itu: cek halaman sumbernya, catat di `build/ASET_VALID.md`.
17. Hanya peringatan `nested_structure_needs_subcomposition` dan `composition_file_too_large` dari `ms check` yang boleh dibiarkan.
18. Jangan bilang "selesai", "sudah bagus", atau "should work" tanpa output perintah yang membuktikannya.

## 4. Berhenti dan tanya pemilik bila
- Gerbang (`ms audit`, `ms gate`, `ms match`, `ms qc`) gagal 2 kali berturut-turut dengan perbaikan berbeda.
- Butuh aset/logo resmi yang tidak ada, atau fakta tanpa sumber.
- Render diperkirakan > 2 jam, atau disk/RAM hampir habis (`df -h`, `free -m`).
- Permintaan pemilik bertentangan dengan aturan di atas (tanyakan, jangan diam-diam memilih).

## 5. Batas mesin (ukur di mesinmu sendiri)
- Render tanpa GPU: 20 dtk ≈ 2,5–10 mnt; 53 dtk padat ≈ 40 mnt; panggung 3D + blur 21 dtk ≈ 2 j 15 mnt.
- Selalu `NODE_OPTIONS=--max-old-space-size=2048` (sudah diset oleh `ms`). OOM bisa tetap keluar dengan exit 0: cek file hasilnya.
- Jangan jalankan dua render atau pengukuran berat bersamaan.

## 6. Pemilik
Bila bekerja untuk Afiq: baca juga `profile-owner.md` (di skill ini). Pemilik lain: abaikan file itu; brand kampus klien
hanya salah satu brand kit, bukan default (palet selalu dari BRIEF).
