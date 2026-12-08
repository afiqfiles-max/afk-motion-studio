---
name: motion-studio-id
description: "Afiq's house style for After-Effects-grade motion graphics on top of HyperFrames: shared-object chains, cursor-driven UI, typography as architecture, beat/VO-locked springs, Indonesian anti-slop copy, brand kits, real screenshots, local Whisper VO sync, code-made music, 24fps delivery + decoded-MP4 QC, layered 3D camera with sub-frame motion blur, measured reference matching (camera path, cut-on-beat, look). Use for any Reels/Shorts, explainer, product/UI demo, kinetic type, data story or talking-head motion piece."
---

> Aturan wajib Afiq untuk tugas ini: baca `~/.claude/rules/kreatif.md` dulu.

# motion-studio-id — house style over HyperFrames

HyperFrames owns the engine (composition contract, render, audio mix, captions). This skill
owns **taste, process and proof**: what to build, in what order, and how to verify it. Read
`/hyperframes` (its Contract, then `references/format.md`, `motion.md`, `types/vertical.md`) before writing composition HTML. Prior production lessons (render traps,
brand fidelity, safe-zone probes) live in this skill: read
`references/hyperframes-render-traps.md` before the first render of any project;
brand fidelity in `references/brand-identity-verification.md`; safe-zone probe
`scripts/safe_zone_probe.py`.

Priority law: **proper studio output > token thrift.** Never cut layers, springs, secondary
motion or illustration detail to shorten code. Save tokens through architecture instead:
reuse `lib/motion-rig.js`, edit only the beat being revised, load only the references the
project needs.

## 0. Q&A gate (WAJIB, sebelum file apa pun)
**Tidak boleh dilewati untuk produksi nyata**, juga bila Afiq sudah melampirkan skrip/VO/gambar atau bilang "bikin beneran"/"langsung jalan". Kesalahan 2026-11-16: gerbang ini dilewati dengan alasan "brief dan disk sudah menjawab", lalu gaya, referensi, palet, musik, ekspresi CTA, dan label salah dan harus dirender 3 kali.
Cara: satu putaran `AskUserQuestion` (maks 4 pertanyaan per panggilan, dua panggilan bila perlu), setiap pertanyaan dengan opsi dan rekomendasi (agent tanpa `AskUserQuestion`: tanyakan di chat sebagai daftar bernomor, tiap butir dengan opsi + rekomendasi, lalu BERHENTI menunggu jawaban; jangan menjawab sendiri). Pilih dari daftar baku ini; lewati hanya yang SUDAH dijawab tertulis oleh Afiq:
1. **Gaya visual dan palet (dua keputusan terpisah)**: ada video/gambar referensi? (bila ada → langkah 1a). Bila tidak ada: usulkan gaya dari `references/style-library.md` (tingkat A, lewat rotasi, opsi pertama = rekomendasi dengan bukti barisnya), jangan bertanya kosong. **Palet ditanyakan sendiri** dan mengikuti ATURAN PALET di style-library.md (palet dari Afiq → brand kit/brand resmi → tema isi); gaya tidak pernah membawa warna.
2. **Karakter & ekspresi**: karakter mana, ekspresi di hook dan CTA (CTA harus positif), boleh ada adegan 3D? Untuk konten kampus, karakter orang default = generate di Google Flow dari foto produk almamater (almamater dominan, toga sedikit; lessons "PTN Unggul"), foto resmi mahasiswa berlatar polos boleh sebagai pelengkap (D2); foto web/kerumunan/ilustrasi rakitan ditolak.
3. **Label/teks wajib**: "Ilustrasi", disclaimer, hashtag; boleh dihilangkan untuk konten publik?
4. **Aset**: boleh dan diharapkan cari aset luar (CC0)? ada aset resmi lain (logo, foto)? **Jenis dan kepadatan elemen yang diinginkan** (foto lokasi nyata, objek kertas/ilustrasi, ornamen, UI)? Kredit foto di video atau di caption (default: caption, lessons D4)?
5. **Audio**: musik dari Afiq / lisensi bebas / tanpa musik? SFX boleh?
6. **Fakta**: angka/tanggal/biaya di skrip sudah final atau harus dicek ke sumber resmi?
7. **Keluaran**: durasi, rasio, platform, jumlah versi, kapan "cukup" (satu ronde revisi?).
Jawaban dicatat di `build/BRIEF.md` (tanggal + kutipan jawaban). `scripts/prerender_gate.sh` menggagalkan proyek tanpa BRIEF.md.
Tidak ada jawaban → ambil default tertulis di BRIEF.md dan beri tahu Afiq SEBELUM membangun, bukan sesudahnya.
**Render tidak boleh dimulai sebelum semua butir di atas terjawab atau tercatat sebagai default.** Pakai dua panggilan `AskUserQuestion` bila butirnya lebih dari 4 (lessons E4: Afiq harus mengingatkan "jangan lupa qna" dan render pertama terbuang).

### Aturan Afiq yang selalu berlaku (dari `references/lessons.md`, 2026-11-16)
- **Gaya ≠ palet** (Afiq, 2026-11-29): gaya hanya grammar; palet = brand/tema video itu, satu palet per video, ditulis di `build/BRIEF.md` baris `Palet:` beserta sumbernya. Hex di STYLE.md gaya lama tidak disalin. Tiap video berurutan beda gaya (rotasi di style-library.md).
- Konten promosi publik: **tanpa label "Ilustrasi"**, CTA hanya **karakter berekspresi positif** (bukan sedih).
- Ada video/gambar referensi → langkah **1a Reference intake** wajib sebelum storyline. Dia menolak gaya baru yang hanya meniru permukaan.
- "Cari aset tambahan" bukan saran: langkah **1b Asset hunt** wajib (≥4 aset luar tercatat).
- Satu ronde = satu render. Kumpulkan semua perbaikan dulu; jalankan `scripts/prerender_gate.sh`.
- Afiq bilang "cukup"/"case closed" (tanpa minta revisi) → berhenti total, simpan pelajaran ke memori, jangan buka lagi. Bila dia MINTA revisi: perbaiki SEMUA butir daftar cacat sendiri + butir yang dia sebut dalam satu render, bukan hanya yang disebut (lessons H1).
- Cacat yang sudah terlihat di snapshot sebelum render final diperbaiki SEBELUM render; daftar cacat di catatan serah hanya untuk yang tersisa (mahal) atau ditemukan sesudahnya. Anomali di snapshot dipindai halus (0,1–0,3 s) sebelum disebut wajar (lessons H2).
- Ronde revisi (setelah v1): `ms simpan . "<kalimat Afiq>"` dulu (versi sumber, `ms balik` = "balikin yang tadi"), pasang semua perubahan, kirim sheet snapshot beat yang berubah (SendUserFile, atau `tg_send.sh` bila gagal), tanya "ada lagi?", BARU render (lessons D7).
- Gambar orang/gedung untuk kampus: foto nyata terbaru, bukan lukisan/ilustrasi/render (lessons D1–D3).
- "Pastikan valid" (Afiq, 2026-11-18): foto yang mewakili tempat bernama harus benar dari tempat itu. Buka tiap foto, cek lokasi dari judul/deskripsi halaman sumber, catat lisensi dan URL di `build/ASET_VALID.md` (lessons E6).
- Klaim juga bisa muncul dari gambar: pin, peta, angka, centang, logo. Masukkan klaim visual ke `FACTS.md` dan tanyakan bila tidak ada sumbernya (lessons E5).

## 1. Five-step studio process
0. **1a Reference intake** (bila ada video/gambar referensi): SETIAP referensi dari Afiq disimpan permanen — buat folder `~/projects/motion-studio/style-library/S<n>-<nama>/` (SUMBER.txt, sheet, cuplikan ≤30 MB, STYLE.md) dan baris baru di `references/style-library.md` saat itu juga, sebelum hasilnya dinilai. `bash scripts/ref_study.sh build/ref <video>...`, baca semua sheet, tulis `STYLE.md`: per referensi, grammar yang DIUKUR (titik potong, palet, tipe, transisi, tekstur, cahaya, kamera) vs DUGAAN; lalu pemetaan ke adegan kita. Tiru grammar, bukan isi. Referensi yang bukan MG murni (syuting/AI/campuran): tambahkan bedah `rea-video` (`references/rea-video.md`) ke STYLE.md. **Referensi video = tiru terukur** (`references/ref-match.md`): jalur kamera referensi dari `scripts/camera_path.py` (angka + keyframe `--cam-js`) dan video-sharingan (optik/DOF, grain, vinyet, BPM; perintah di `references/ref-match.md`) masuk STYLE.md, dan `scripts/ref_match.py` atas pratinjau murah wajib LOLOS (atau keputusan Afiq tercatat di BRIEF.md) sebelum render final. Minta tiru persis (video yang sama) = skill `reverse-any-video` + `hyperframes diff`. Jangan turunkan komposisi lama bila Afiq menolak gayanya.
0. **1b Asset hunt** (wajib): cari ≥4 aset luar berlisensi bebas yang menopang cerita (tekstur ambientCG CC0, pola/ilustrasi Wikimedia CC0, Openverse, ikon Lucide/Tabler, font OFL, foto/objek CC0). Lihat tiap aset sebelum dipakai; catat di CREDITS.md. Aset dari Afiq saja tidak cukup.
   **Perpustakaan aset (Afiq, 2026-11-18):** mulai dari `~/projects/motion-studio/asset-library/KATALOG.md`, lalu **tetap wajib cari aset baru di internet yang relevan dengan video itu**. Simpan temuan di `assets/raw/ext/`, catat di `assets/sources.json`, dan jalankan `asset-library/tools/sync_library.py` saat video selesai supaya perpustakaan terus bertambah.
1. **Inspect** assets + live references (`scripts/capture.mjs --info`). Re-capture real UI.
2. **Three storylines** (`STORYLINES.md`, recommend one, one bold; `/hyperframes` `references/story.md`),
   then **lock the design system** in `build/SPEC.md` using the `/hyperframes` `references/spec.md` template
   (every adjective as a number) plus ours: feeling in one line, palette (≤3 + paper/ink),
   type, **shared-object chain written as a sentence**, visual anchor, 3 extraordinary moments,
   transition plan (≥4 distinct, never same twice in a row), banned list (`references/craft.md` §6).
3. **Beat map + copy deck** (table: beat/time · on-screen words · job of the key word · cue SFX).
   Beats at 120 BPM via `MotionRig.beatGrid`, or VO phrases from `scripts/transcribe.py`. Copy
   rules: `references/copy-id.md`. Show Afiq the map when the brief is open-ended; when he said
   go, proceed and include it in the delivery note.
4. **Bangun per adegan**: tulis adegan di `build/gen.py` (motion_kit), jalankan, lalu `layout_audit.sh . 0.25 8 <mulai> <selesai>` untuk adegan itu sampai 0 error sebelum pindah ke adegan berikutnya. **Key stills before video** (jalankan `bash scripts/prerender_gate.sh <proyek>` sebelum SETIAP render final; gagal = jangan render. Urutan: `layout_audit.sh` sampai 0 error → `scan_frames.sh` → baca semua sheet → `--mark-reviewed` → gate): `npx hyperframes check` (temuan safe-zone ditriase menurut references/craft.md, bukan nol-error kaku), then
   `npx hyperframes snapshot --at <one per beat>`; read the contact sheet. Measure, don't guess,
   positions for anchors/cursors (Playwright rect probe, see §3). Render <10 menit: `-f 24 --quality draft` + transisi lewat `scripts/qc.py`. Render >20 menit (lihat tabel §4): LEWATI draft, QC dari snapshot halus + `scan_frames`, render sekali (lessons H10). Then `npx hyperframes snapshot
   --review` (incl. the 360 px phone sheet), P0/P1/P2 notes, and `REVIEW.md` (`references/review.md`).
5. **Final**: render `-f 24 --quality looks` (CRF 16, default HF; `delivery` hanya bila Afiq minta bitrate lebih tinggi; hasil 53 dtk = 36 MB master, 45 MB final berbutir, di bawah batas Telegram 50 MB) with `data-motion-blur="on"` on the root →
   `scripts/finish.sh master.mp4 final.mp4 --grain 3` (static seeded paper grain; tanpa `--grain` bila referensi terukur bersih, −14 LUFS, BT.709, trimmed to picture length) → `scripts/qc.py final.mp4 --cuts … --brand …`.
   Fallback if the engine blur misbehaves: render `-f 72` + `finish.sh --blur 3` (known ghosting).
   Ship the file the moment it verifies, with an explicit defect list.

## 2. Load on demand
| Need | Read |
|---|---|
| Aturan dari kesalahan proyek lalu (indeks satu baris per aturan) | `references/lessons.md` (always) |
| Kronologi, angka terukur, dan cara verifikasi satu kode lesson (A0, H3, …), gerbang §C | `references/lessons-detail.md` (buka per kode saat menyentuh topiknya atau QC gagal di sana) |
| Patterns, AE-grade table, transitions, layers, timing, banned list | `references/craft.md` (always) |
| What the KB's real sources say, repo lessons, KB corrections, audit of the reference build | `references/field-notes.md` (always; it overrides the KB where they differ) |
| HyperFrames official docs: motion blur attr, frame sources, motion grammar, density contract, carve, captions, catalog picks, no-GPU traps | `references/hyperframes-docs.md` (always; overrides field-notes where they differ) |
| Indonesian copy, register, truth rules | `references/copy-id.md` (always when there is text) |
| Ada video referensi yang harus ditiru (gaya atau persis): alur terukur, ambang, batas alat, angka acuan | `references/ref-match.md` |
| Kamera (default 3D untuk tiap adegan): parallax depan/belakang, dolly/orbit, motion blur di panggung 3D ("kurang dinamis"); perbendaharaan gerak, speed ramp, ease, ruang kamera di `references/craft.md` §5 | `references/camera-3d.md` |
| User VO, talking head, music/SFX, ducking | `references/hybrid-media.md` |
| Brand kits, screenshots, icons, illustration | `references/assets.md` |
| Katalog gaya yang sudah dinilai Afiq + cara memilih gaya sendiri (WAJIB saat menentukan gaya; perbarui di akhir tiap proyek) | `references/style-library.md` |
| Style starting points | `references/style-presets.md` |
| Referensi style editan berisi syuting/AI/rekaman layar, atau pertanyaan "ini AI bukan / lighting / musik / SFX / subtitle" | `references/rea-video.md` |

## 3. Tools (all tested 2026-11-16 on this VPS)
| Script | Does |
|---|---|
| `scripts/env_probe.sh` | read-only readiness report (node, ffmpeg, venv, Playwright, icons, HF chrome, QC gate, RAM/GPU, brand kits) |
| `scripts/new_project.sh <dir> [--brand <nama>] [--format portrait] [--assets-from <proyek lama>]` | HyperFrames init + `lib/motion-rig.js` + brand logo/fonts/brand.json + `assets/fonts.css` + **`build/motion_kit.py` + `build/gen.py` starter + templat BRIEF/SPEC/ASET_VALID (build/), FACTS/CREDITS/STYLE (root), `assets/sources.json`**. `--assets-from` menyalin fonts/icons/sfx/tex. Templat berisi `@@ISI`: gerbang GAGAL sampai semua diisi, jadi isi saat scaffold, sebelum kode (lessons M3) |
| `lib/motion_kit.py` | helper generator bersama (ganti pola salin `gen.py` proyek lama): palet per brand (`K.init(__file__, brand='biru'\|'navy', total=…)`), `MK` `BIG` (gradien di dalam mask, L1) `SCR` `CHIP` `ARROW` `FLYJS` `STRIP` (grup panel tampil hanya di frame, M4) `CONF` `star` `blob` `scene` (`extra_css`, L2) `K.run`/`index`, dunia light/blue/dark/grid/cork. Proyek memakai SALINANNYA di `build/`; perbaikan baru masuk ke kit skill, bukan hanya ke proyek |
| `scripts/ms <perintah>` (tertaut `~/.local/bin/ms`) | satu pintu untuk semua skrip di bawah dengan argumen baku (`ms help`); dipakai runbook `AGENTS.md` dan paket ekspor (`~/projects/motion-studio-export/build.sh`) |
| `lib/styles/` + `scripts/style_gallery.py` (`ms gallery`) | kit kode per gaya yang disetujui (S5 S6 S7 S11 S12 S13 S14 S16 S17), palet = peran dari BRIEF. **Titik awal saja**: Q&A tetap wajib, ada referensi = tiru referensi terukur (alur 1a) yang menang. Aturan pakai: `lib/styles/README.md`. `ms gallery` = lembar contoh + uji regresi |
| `scripts/kit_selftest.sh [--update]` | uji regresi kit: fixture video asli pemilik, TIDAK dibundel di repo publik (skrip selalu SKIP); uji kit gaya lewat `ms gallery` |
| `scripts/riwayat.py simpan\|daftar\|beda\|balik` (`ms simpan/riwayat/beda/balik`) | versi sumber proyek per ronde revisi di `build/riwayat/NNN/` (index.html, compositions, build/*.py/md/json, *.md, assets/*.css/json; maks 40 versi). `balik` menyimpan keadaan sekarang dulu, jadi selalu bisa maju lagi |
| `scripts/sfx_guard.py` (`ms sfx`, juga langkah 2c gate) | SFX tidak boleh lebih keras dari VO, musik ≥10 dB di bawah VO, diukur momentary 400 ms di pita bicara 300–4000 Hz saat VO bicara. Kalibrasi: 5 video disetujui Afiq lolos (terkeras −0,1 dB). Gagal = saran `data-volume` baru, ubah di gen.py |
| `scripts/cam3d_selftest.sh` | uji fungsional kamera 3D kit (`LAYER`/`STAGE3D`/`CAM3D_JS`) di browser HF: frame diam = tata letak 2D, parallax = proyeksi `x·P/(P−z)`. ±1 mnt |
| `lib/motion-rig.js` | speed ramps as GSAP eases (`speedRamp(points)`, `RAMPS` slowmo/punchIn/windUp/hitHold/stutter; kit `CAM(..., "ramp:slowmo")`), closed-form springs as GSAP eases (`springEase`, `settle`, presets snappy/hero/camera), `retarget`, `mulberry32`, `beatGrid`, `holdFor`, cursor move/hover/click, `riseFromLine`, `irisOpen`, `drawStroke`, `cameraRig` (throws on overlapping moves), `parallaxDrift`, seeded `grainBoil` |
| `scripts/capture.mjs <url> out.png [--device] [--selector] [--full] [--hide] [--info]` | real screenshots / element crops |
| `scripts/icon.mjs search|get` | lucide / tabler / simple-icons, recolored to palette |
| `scripts/transcribe.py` (venv python) | faster-whisper word timestamps → `transcript.json` (HF shape) + `phrases.json` |
| `scripts/synth_score.py` (venv python) | beat-locked SFX (`--sfx-out`); the music bed it also writes is NOT used (Afiq 2026-11-22: SOUNDFX only, no music bed); SFX peak 1 frame after the picture |
| `scripts/halation.sh <in> <out> [offset] ["a-b,c-d"]` | halation optik di RGB: pendar dari tepi dan garis tipis, isi bidang terang (logo, pita teks, jas) dilindungi masker; rentang detik adegan krem dilewati. Jalankan sebelum `finish.sh` |
| `scripts/finish.sh` | tmix subframe blur, colour-safe grade, two-pass loudnorm −14 LUFS, prints measured loudness; bila puncak > −1 dBTP audio otomatis dibangun ulang dengan loudnorm dinamis |
| `scripts/ref_study.sh` | bedah video referensi: titik potong, sheet ikhtisar 1 fps, sheet 12 fps berlabel waktu (video ≤60 s; lebih panjang 3 fps) + tiap frame di sekitar tiap potongan (bahan STYLE.md; baca SEMUA sheet 12 fps, jangan menilai grammar cepat dari 1-3 fps); video >3 menit hanya dapat ikhtisar 1 frame per 8 s, lalu potong segmen yang relevan |
| `~/.local/share/rea-video/venv/bin/rea-video` | bedah forensik referensi: asal gambar per shot (syuting/AI/3D/kode), subtitle → SRT/ASS, pemisahan audio, SFX/beat, lighting/kamera. Berat (19 s video = ±6 menit, RAM 2.8 GB); cara pakai `references/rea-video.md` |
| `~/.local/share/motion-studio/venv/bin/yt-dlp` | unduh referensi YouTube (tidak ada di PATH). Subtitle sering kena HTTP 429: unduh video dengan `--no-write-subs --no-write-auto-subs`, subtitle terpisah |
| `scripts/prerender_gate.sh` | gerbang pra-render: BRIEF memuat jawaban aset, `FACTS.md`, `build/ASET_VALID.md`, salinan terlarang, aset hilang, CREDITS, `check`, audit tabrakan DOM, stempel pindai frame, daftar centang manual. Exit 1 = JANGAN render |
| `scripts/layout_audit.sh <proyek> [step] [gap] [t0 t1]` | `t0 t1` = audit satu adegan saja begitu adegan itu selesai dibangun (±55 dtk per adegan; laporan `build/qc/layout_audit_range.json`, laporan penuh tak tersentuh). Tanpa rentang: audit tabrakan tiap 0.25 s lewat DOM sungguhan (preview sementara port 4500-4599): teks vs teks (jarak < 8 px), teks vs kartu opak, teks vs piksel PNG (alpha), cincin/ornamen SVG memotong teks, kartu/logo keluar frame atau terpotong wadah, `EDGE` teks < 4 % lebar dari tepi (`MS_EDGE`), `CROWD` isi > 50 % frame atau > 24 kata terbaca (`MS_CROWD`, `MS_WORDS`; nilai per sampel di `density`). ±40 s. Laporan `build/qc/layout_audit.json`. Menangkap yang dilewatkan `check` bawaan (elemen dirotasi, ornamen SVG). Pasangan lintas-adegan (`#sN-` vs `#sM-`, serah-terima clip-path) dibuang otomatis. Sengaja ditimpa: `data-qc-ignore` + komentar alasan |
| `scripts/scan_frames.sh <proyek> [--mark-reviewed\|--status]` | snapshot tiap 1 s → `build/scan/sheet-NN.jpg` (4x3, label detik), ±3.5 menit. `--mark-reviewed` HANYA setelah semua sheet dibuka dengan Read; stempel = hash HTML, sumber berubah = basi |
| `scripts/cutout_guard.py SRC.jpg MODEL.png OUT.png --preview CEK.png` (venv python) | setelah `remove-background`: cari benda yang ikut terhapus (laptop perak, buku) dengan membandingkan latar warna-tepi vs alpha model, pulihkan, tulis banding di latar hijau. MODEL.png belum di-trim. `--check` = lapor saja (exit 3) |
| `scripts/send_telegram.sh <video> [caption]` | kirim video ke Telegram Afiq (bot Telegram pemilik); >50 MB di-encode 2-pass ke ~45 MB tanpa ubah resolusi/fps; token tidak dicetak |
| `scripts/chk_summary.py [from to]` | ringkas laporan `check` terbaru: satu baris per kode+selector, bisa dibatasi rentang waktu |
| `scripts/camera_path.py REF.mp4 [--to-w 1440] [--cam-js] [--png]` (venv python) | jalur kamera referensi per shot: geser/zoom(=z CSS)/putar per frame, sentak, keyframe + ease GSAP terdekat (diuji sintetis: galat ≤3%) |
| `scripts/ref_match.py REF.mp4 HASIL.mp4 --ours-cuts …` (venv python) | gerbang kemiripan tiru gaya: kamera, energi, look, ritme potong → `build/qc/ref_match.md` LOLOS/KURANG + sheet ref\|hasil; exit 1 = jangan render final (`references/ref-match.md`) |
| `scripts/snaprender_mb.py base\|plan\|preview\|sub\|encode\|all` (venv python) | render dengan motion blur sub-frame untuk panggung 3D CSS (blur HF melewati 3D); durasi/fps/audio dibaca dari index.html; `RANGE=a:b MB_DIR=…` untuk uji potongan. Mahal (21 dtk = ±2 j 15 mnt) |
| `scripts/wait_render.sh <log> <mp4>` | menunggu render dengan benar (baris `rendered in` + file); jangan pakai `grep failed`/`pgrep -f` |
| `scripts/qc.py` (venv python) | decoded-MP4 3×3 sheet, 1 fps sheet, 20 fps sheet per cut, frozen/blank scan, brand share-of-frame, then `final_delivery_gate.py`. `--brand` menerima path `brand.json`, bukan daftar hex |
Venv python: `~/.local/share/motion-studio/venv/bin/python`. Node packages: `~/.local/share/motion-studio/node_modules`.

Anchor/cursor placement probe (seek the timeline in plain Chromium, read real rects):
add `window.__timelines = {}` as an init script, load `file://…/index.html`, `await document.fonts.ready`,
`__timelines.main.seek(t,false)`, then `getBoundingClientRect()` of the target word.

## 4. Hard-won rules for this stack
- Safe zones: aturan Afiq (2026-11-27) di `references/craft.md` (zona longgar, bukan band Reels kaku). `check --safe-zone=...` hanya probe: temuan di strip dikelompokkan, mockup/transisi sengaja = boleh, teks/lockup di strip = tambal.
  Zona kerja 9:16: konten y 220–1440, x 50–1030, caption y ±1478 ≤760 px.
  Same as Meta's ads guidance 14% / 35% / 6%; organic Reels has no official number, so this strict
  band is the default.
  All reading text lives in that band; devices/photos may bleed below it. An empty bottom 35% is
  NOT a defect (Instagram paints caption + buttons there): never fill it with a heavy flat colour
  block. v2 of the reference build put a static brand-blue slab over 41% of the frame for 20 s; Afiq:
  "mengganggu dari awal sampai akhir" (it out-weighed the focal and cut the phone in half). Density
  is judged inside the band; brand share-of-frame is a check, never a goal.
- Hide pre-entrance states (`tl.set(el,{autoAlpha:0},0)` then `autoAlpha:1` at entrance) — text
  parked under a mask or off-canvas triggers occlusion/safe-zone errors otherwise.
- Transient overlaps in flight: `data-layout-allow-overlap` on the moving element (not the scene root).
- Masks need descender room: `.mask{padding-bottom:.14em;margin-bottom:-.14em}`.
- Camera push expands everything above the origin: check the pushed frame against the headline.
- Delivery fps is 24 (Afiq, 2026-11-16). Render 24 + `data-motion-blur="on"`; iterate at 24 draft.
- `finish.sh` keeps BT.709 tags and has the grade OFF by default: untagged output read as BT.601
  shifted brand yellow +15 G, and the eq grade alone shifted paper +3 G (both measured raw vs final).
  Always compare a raw-master patch against the final patch, not against a guessed hex.
- Render budget on this VPS (software GL, 1 worker, motion blur root), TERUKUR: 20 s draft ≈ 2,5 mnt tanpa blur berat; 68 s/9 scene draft 8 mnt (2026-11-18); 71 s tanpa blur berat ≈ 28 mnt; 60,5 s talking head kampus dengan blur terlihat 1 j 41 mnt; **53 s 1080×1920 24 fps scene padat = ±40 mnt per render, draft dan `looks` sama lama**. Selalu `run_in_background` dengan `timeout` 7200000 (default 30 mnt membunuh render), `NODE_OPTIONS=--max-old-space-size=2048`, tunggu dengan `wait_render.sh`.
- `npx hyperframes snapshot`: `--at`, `--range`, `--composition` are mutually exclusive; `--at` uses root time. Summarize the saved check report with `scripts/chk_summary.py [from to]` (latest `.hyperframes/artifacts/checks/*.json`, one line per code+selector).
- Only `nested_structure_needs_subcomposition` (and `composition_file_too_large`) warnings are shippable; an intentional exit leaving the safe zone must be named in the delivery note.
- Panggung 3D CSS (`preserve-3d`/`perspective`): blur bawaan HF tidak menyentuhnya. Root `data-motion-blur="off"`, render lewat `scripts/snaprender_mb.py` (`references/camera-3d.md`).
- Fast moves: `data-motion-blur="on"` on the root (240° shutter, ≥32 samples, preview = render;
  in the 0.9.55 runtime) and `data-motion-blur="off"` on text that must read. Replaces 72 fps +
  tmix (which ghosts). Tested on the campus v2 build: 240 s render for 20 s, 0 failed frames, no ghosts.
- Overshoot only on physical objects, never on text/UI/numbers; no "breathing" filler; every
  camera move travels somewhere. Density contract: 1 focal + 2 supporting on cues + chrome, not more in one frame (≤24 readable words, content ≤50 % of frame; more = spread across 3D space, `craft.md` §5).
- On a phone screen the actor is a fingertip (`touch-indicator`), not a mouse cursor.
- No GPU here: WebGPU catalog items (liquid-glass-notification, shaders.com textures) fail silently.
- From the real sources (`references/field-notes.md`), checked on every build:
  frame 0 already shows the hook text + strongest visual (no fade-up); ≥2 real silences before
  the peak; camera never stops, ≥6 different camera moves with ≥3 in 3D (list in SPEC.md; stomp/shake per word only for music/lyrics, VO = smooth moves; speed ramps + ≥5 eases; layout sized for the tightest camera frame, `craft.md` §5);
  text holds ≥ letters ÷ 15 + 1.5 s after it lands; SFX 2–3 frames before the visual.
- HF traps: a prop only in a `fromTo` `from` vanishes under parallel render workers (repeat it in
  `to`); keep CSS inline; compare an MP4-extracted frame with the snapshot.
- Grain belongs in ffmpeg at finish, not in-page (in-page grain bloats and slows the render).
- Deliver `CREDITS` (assets + licences) and `FACTS.md` (claim + source URL + quoted wording).
- ffmpeg here is 6.1.1; lemo-opuscar reports 6.x under-reports audio length through loudnorm:
  check final duration against the composition.

### Aturan tambahan
Aturan teknis per kesalahan (GSAP `gsap.set`/`immediateRender`/`clipPath`/`svgOrigin`, count-up, lining-nums, cutout + `cutout_guard.py`, teks dalam wadah, kata kunci diam ≥1 s, latar berputar ≥2600 px, blur karakter, kamera tiap ≤3 s, ornamen hidup, ≥2 adegan 3D, latar bertekstur) ada di `references/lessons.md` (indeks) dan `references/lessons-detail.md` tabel A, B, E dan H; jangan diulang di sini. Yang tidak ada di sana:
- Cutout: `remove-background` bagus pada render 3D, gagal pada ilustrasi flat; ukur piksel asli dengan `ffprobe` dulu, dan selalu lewatkan ke `scripts/cutout_guard.py` lalu lihat CEK.png.
- Gaya stop-motion: jangan pakai `data-motion-blur`; gerak dibuat berundak 12 langkah/detik (`lib/collage.js` di skill ini, asal proyek `kolase-kerja`).
- Berkas wajib di proyek: `build/BRIEF.md`, `build/SPEC.md` (sebelum kode), `build/ASET_VALID.md`, `FACTS.md` di ROOT, `CREDITS.md`, `assets/sources.json`. Id elemen berawalan `sN-` per adegan (audit lintas-adegan bergantung padanya).

## 5. Delivery note (every time)
Kirim final ke **Telegram** Afiq: `bash ~/.claude/scripts/tg_send.sh <final.mp4> "<caption>"` (bot Telegram pemilik; video diteruskan ke `scripts/send_telegram.sh`, encode ulang ≤45 MB bila >50 MB, resolusi/fps tetap; jalankan di background karena encode bisa >5 menit, dan baru klaim terkirim setelah melihat baris `TELEGRAM ok`). Sheet/preview kecil: SendUserFile bila jalan di sesi ini, kalau gagal lewat `tg_send.sh`. Unggah versi penuh ke folder arsip video pemilik (memori `arsip-video-drive`), cocokkan md5, lalu **hapus file versi penuh di lokal** (Afiq, 2026-11-18: "asal sudah dikirim versi penuh ke drive langsung hapus yang ada di local"). Jangan hapus file yang md5-nya belum cocok. Jalankan `asset-library/tools/sync_library.py`. Lalu arsipkan gaya: `hasil_sheet.jpg` ke `~/projects/motion-studio/style-library/S<n>-*/` dan perbarui `references/style-library.md`.
File path + `ffprobe` facts (resolution, fps, duration, measured LUFS) + QC sheet paths +
**known defects with timestamps** + what was not verified. Send the final via `tg_send.sh` (above); SendUserFile only for small previews and only when it works in this session (it rejects >30 MB and fails in non-thread sessions). Daftar juga fakta yang belum diverifikasi (angka, tanggal) dan aset AI pada plate.
Offer the Studio preview (`npx hyperframes preview --background --port 4xxx`) for hand edits.

## 5b. Penutupan proyek (WAJIB tiap video, tanpa diminta ulang)
Saat video selesai/terkirim, dan lagi saat Afiq bilang "tutup sesi"/"case closed":
1. Catat tiap kesalahan sesi ini + penanganannya sebagai baris lengkap di `references/lessons-detail.md` (kesalahan, aturan, verifikasi; proyek sendiri satu bagian per proyek), lalu satu baris ringkas berakhiran kodenya di `references/lessons.md` pada topik yang cocok. Kesalahan yang terulang ditandai di barisnya, bukan baris baru. Cek: tiap kode di detail ada di indeks.
2. Audit aturan yang relevan (`SKILL.md`, `AGENTS.md` (runbook ringkas untuk agent lain: aturan yang berubah ikut diubah di sana), `references/*`, `~/.claude/rules/kreatif.md`, memori `motion-studio.md` + `feedback-motion-video-konten.md`, `CLAUDE.md`) dari aturan basi, dobel, dan bertabrakan; tulis ulang di tempat, satu aturan satu tempat.
3. Perbarui memori (`now.md`, `arsip-video-drive.md`), commit repo memori. Setelah itu lapor singkat dan berhenti.
