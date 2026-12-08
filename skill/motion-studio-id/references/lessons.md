# Lessons — indeks aturan dari kesalahan lama (baca selalu; ringkas)

Satu baris = satu aturan yang lahir dari kesalahan nyata. Kode di akhir baris (A0, H3, …) menunjuk baris lengkap di
`lessons-detail.md`: kronologi, angka terukur, dan cara verifikasinya. **Buka detail sebuah kode bila** sedang
menyentuh topik itu, aturannya kurang jelas, atau gerbang/QC gagal di area itu. Aturan baru: tulis baris lengkap di
detail (bagian proyek), lalu satu baris di indeks ini pada topik yang cocok. Jangan menulis aturan di indeks saja.

## 1. Arah, Q&A, dan revisi
- Q&A §0 wajib untuk produksi nyata, jawaban/default di `build/BRIEF.md` sebelum komposisi pertama. A0
- Tanyakan jenis + kepadatan aset di Q&A pertama, bukan setelah render. E4
- Bahan lengkap (VO + referensi) = bangun langsung, kirim progres tiap ≤15 mnt; tanya hanya yang memblokir. M1
- Referensi = ekstrak grammar dulu (`ref_study.sh`, STYLE.md terukur vs dugaan); gaya ditolak = jangan turunkan komposisi lama. A1
- Referensi video = tiru terukur (`camera_path.py`, `ref_match.py` LOLOS sebelum pass mahal); mata + energi global tidak cukup. Q7, Q5
- Bandingkan sheet hasil berdampingan dengan sheet referensi sebelum render. P2
- Bedah referensi pada 12 fps + tiap frame di transisi (`ref_study.sh` default); sampling 1-3 fps salah membaca pil yang masuk tiap 1-2 frame dan ganti tiap 2 frame, dan Afiq menolak kit S18 ronde 1 ("kurang ketat jarak frame-nya", 2026-12-04). R1
- Galeri/demo multi-kit: satu kit satu set gambar, tidak ada foto yang muncul di dua kit; 2D:3D ±50:50 lewat `_base.DEPTH`, A/B dengan `DEPTH['mode']='off'` sebelum menyalahkan kit. R3, R4
- Tiru referensi: satu kelompok objek satu bidang z, jangan tambah gerak yang tidak ada di referensi. I5
- Teks pesan inti (institusi, CTA) terbaca utuh walau di referensi tertutup. I6
- Ronde revisi: pasang semua → kirim sheet beat yang berubah + "ada lagi?" → baru render. D7
- Revisi = semua butir daftar cacat sendiri + butir Afiq, SATU render; yang dibiarkan ditulis alasannya. "Cukup" = berhenti. H1
- Cacat yang terlihat sebelum render final diperbaiki dulu; anomali di snapshot dipindai 0,1–0,3 s sebelum disebut wajar. H2
- Video tema campuran: kirim 1 sheet statis 3 frame (hook, isi, CTA) sebelum render panjang. N10
- Hook/CTA beda dari video sebelumnya; padukan beberapa gaya; karakter beragam (solo/duo/grup, pose, tidak semua berhijab). U1
- Audit hijau ≠ bagus: nilai 6 frame MASTER yang di-decode terhadap N1–N5 sebelum kirim. N7

## 2. Komposisi, kepadatan, kamera
- ≥2 adegan 3D/perspektif. A3 · Latar = gradien radial + tekstur + vinyet + cahaya, tak ada area >10% warna rata. A4
- ≥1 gerak kamera/objek bermakna tiap 3 s (kolom "kamera" di beat map). A8 · Ornamen selalu hidup, seed tetap, bukan `repeat:-1`. A9
- Zona aman longgar: hindari hanya kolom tombol kanan + strip caption; isi y 220–1440; bawah kosong (y>1248/1440) BUKAN cacat. J2, H11, catatan bawah tabel N
- Tengah layar (y 700–1250) jangan kosong menunggu kata VO: ikon hantu .10 / karakter naik lebih awal. H11
- Tiap adegan: dunia, kamera, tata letak beda; CSS 3D di sebagian besar; aset luar resmi ≥4. J3
- Posisi elemen berpasangan dari rect tetangga (probe `getBoundingClientRect`), satu margin kiri + satu sumbu tengah per adegan. N1
- Tiap elemen masuk di kata VO-nya, keluar sesudahnya; tumpang tindih sengaja ditulis di SPEC.md. N2
- Partikel: bentuk dikenali, di bawah teks, jalur menghindari judul. N3 · Ornamen kontras ≥20% dan utuh di frame. N4
- Payoff muncul utuh di kata VO-nya (≤0,5 dtk total), hold ≥2 dtk. N5 · Setelah hard cut payoff mendarat ≤0,3 dtk. L7
- Brand yang dibahas = warna dominan, tema isi = aksen; satu foto satu peran per adegan (SPEC.md). N6
- Wadah/kartu/chip tidak boleh kosong >0,5 dtk menunggu isi: masuk bersama isi pertama. J6, K4, L6
- Chrome vertikal hanya kiri, atau kanan x ≤980; angka lebar x ≤980, stiker CTA x ≤940. L10, M6
- Daftar VO cepat (≤1 dtk/item): tampilkan berdampingan + sorot bergantian, jangan pan satu-satu; panel tampil ≥0,8 dtk. M5
- Strip panel yang di-pan: grup panel+label tampil hanya saat di dalam frame. M4
- Kamera papan: rotateX kecil, zoom ≤1,04; zoom keluar diganti kilatan. K3
- Sinar berputar: sisi ≥ diagonal frame (2600 px untuk 1080×1920). E7 · Lantai 3D: origin bawah, tepi dekat di z=0. F9
- Dunia 3D: grid kertas datar + objek melayang, bukan lantai `rotateX` (tampak langit-langit). O8
- Perspektif CSS: skala = P/(P − z_obj − z_cam), hitung z dari ukuran referensi. I7
- Kata kunci utuh ≥0,5 s sebelum transisi menutup. E2 · Elemen pertama masuk di frame pertama adegan. F6
- Objek penutup layar: skala cepat + hard cut, bukan crossfade. G7 · Split wipe: isi masuk saat bilah masih bergerak. G8
- Zoom-through/flash: semua teks adegan diberi exit eksplisit (autoAlpha 0 + scale 1.6 + blur 10px, 0,24 dtk, power3.in). G11
- Transisi <0,6 s: `power2.in`/`power3.inOut`, mulai lebih awal; GSAP power1/2/3 = pangkat 2/3/4. B7, I10
- Mockup HP ≤450 px tidak membawa informasi: tambah callout zoom baris kunci (teks ≥28 px di 360 px). L9

## 3. Teks dan tipografi
- Ukur lebar teks (`getBoundingClientRect` / `fit()` dari file font) vs band 65–1015 dan wadah yang meng-clip; jangan rumus karakter×em. B1, E1
- Baris `big`: hitung lebar, `white-space:nowrap`, turunkan font bila >930 px. H5
- Kotak highlight: `background` gradien + `background-size` dianimasikan, atau teks di span `position:relative`; jangan `::before` absolut. D8
- Teks gradien: kelas gradien di span DALAM mask. L1 · Salin helper dari proyek lain = terapkan dulu perbaikan lessons proyek itu. M2
- Ketik per huruf: huruf dibungkus per kata (`nowrap`) + `word-spacing`; spasi biasa + `pre-wrap`, bukan `&nbsp;`. L3, K2
- Count-up/ketik: tumpukan `<i>`/`<b>` dengan `visibility`, bukan `onUpdate`. B8 · Playfair angka: `lining-nums`. B9
- Cocokkan kata ke VO: teks persis dulu, fallback tanpa tanda baca, `nth` untuk kata kembar. K1
- Stempel di atas latar gelap: beri latar kertas; kata pertama tanpa blur-in di frame 0. K5
- Logo lembaga ≥400 px lebar di alas terang + bayangan; halo/glow = `radial-gradient(closest-side)`, bukan PNG terpotong. D5, D10
- Selector tema di elemen yang sama: `.scene.dk .x`, bukan `.scene .dk .x`. J5 · Font di-embed base64 (audit mengukur font cadangan). J4

## 4. GSAP / HyperFrames teknis
- Pra-state tersembunyi: **di dalam timeline** `tl.set(el,{...},0)` (cold-seek worker memulihkan DOM, Q1, HF 0.10.10). Bila frame 0 salah, tambahkan juga `gsap.set` (B3, temuan HF lama). B2, B3, Q1
- `fromTo` yang `from`-nya membuat elemen terlihat: `immediateRender:false`; tujuan `fromTo` elemen tersembunyi memuat `autoAlpha:1`. O1, B2
- Tween ≥ `data-start` + 0,05 s. B4 · `clipPath`: set nilai awal `inset(...)` dulu. B5
- SVG terluar `transformOrigin:"50% 50%"`; anak SVG `svgOrigin:"cx cy"` (viewBox). B6 · Rotasi >1 putaran/dtk di 24 fps = strobing; jarum satu putaran selaras busur. H3
- Kata belum muncul: `autoAlpha:0` sampai gilirannya (bukan parkir di bawah mask). G6
- `left/width` → `scaleX`/`x`; durasi kamera = durasi adegan − 0,5. L5
- Lapisan di belakang `#cam` = saudara sebelum `#cam`, bukan di dalam overlay ber-z-index. O2
- Koordinat anak relatif ke parent (cek `escaped_container`). D9 · Id unik per elemen, grep `id="X"` = 1. P6
- Stroke round + dashoffset: sembunyikan path sampai digambar. F5
- Tiap adegan ber-CSS sendiri lulus `extra_css` ke `scene()`. L2
- Patch gen.py per adegan dengan jangkar unik, assert cocok = 1. N8 · `media-treatment --apply` dijalankan terakhir (menambah `data-hf-id`). G5
- Mulai video di tengah lagu: root `main.add(tl.tweenFromTo(OFF, TOTAL))`, jangan geser semua waktu. Q2

## 5. Motion blur, 3D, render
- Tier filter melewati wadah transparan: wadah yang di-whip diberi latar padat; zoom = tween `filter: blur` (tanpa latar padat stage); split = dua box sungguhan; jangan tier `capture`; shutter 720/samples 64. G10
- Panggung CSS 3D: root `data-motion-blur="off"`, blur = akumulasi sub-frame (`snaprender_mb.py`, `references/camera-3d.md`), maks 3 salinan, tekstur ≤2× ukuran tampil. I1, I2, I3, Q6
- Komposisi berat: render lewat snapshot per frame + ffmpeg; jalan teknis baru diuji render MP4 pendek, bukan snapshot. I4
- Wipe/whip layar penuh: `data-motion-blur="off"` atau ≥0,35 dtk. L8 · Blur animasi CSS: aset pra-blur ditukar opacity (rack focus). B13
- Blur kelihatan = waktu render ×2; uji blur dengan `snapshot --at`, bukan render. G12, G9
- Estimasi render dari jumlah mover (±160 ≈ 14 mnt, ±270 ≈ 77 mnt); >20 mnt lewati draft, render sekali `looks`. M7, H10
- Render background: `run_in_background` + `timeout` 7200000 + `wait_render.sh`; `nohup &` mati bersama shell. H9, F3, B14
- Matikan proses lewat PID (`pgrep -af`, TaskStop), jangan `pkill -f` (membunuh shell sendiri). F4, N9
- Render panjang: QC lewat klip `--start/--end`, tambal per segmen. F7

## 6. Footage, talking head, cutout
- Ukur luma footage per frame di awal (bagian hitam di ujung). G4
- Footage HLG/PQ (`color_transfer` arib-std-b67/smpte2084): tonemap ke BT.709 + render `--sdr`, uji 2 dtk dulu (overlay DOM hilang). O9
- Posisi iris/split/caption dari frame bergrid (`drawgrid`, tiap ±0,7 dtk), bukan tebakan; split di area kosong. O3
- Teks narasi tanpa VO cocok dengan isi potongan. O4 · Gestur penutup presenter tampil utuh lalu jadi transisi. P5
- Latar bersih = default; versi gelap+blur hanya 0–2 dtk + momen penekanan. P3
- Ubin di atas kepala = ikon/ilustrasi relevan, bukan potongan wajah; ikon Lucide berwarna: ganti `#FFFFFF` juga. P4, P7
- Matte di latar terang: klip matte terpisah, alpha erosi 2× + gblur 1,3. P8
- `remove-background` gagal: `chmod -R g-w,o-w ~/.cache/hyperframes/...`; ilustrasi flat: kurva alpha + tambal manual. G1, B10
- Pratinjau webm alpha: decode `libvpx-vp9` sebelum `-i`, komposit di PIL. G3
- Cutout Flow: upscale ESRGAN, buang matte putih tepi, ganti warna kain lewat mask HSV + bentuk. I9
- Pola dasar gaya S15 (talking head) dan S17 (riot 4:3) + waktu render: catatan di bawah tabel O dan Q (detail).

## 7. Aset, orang, fakta, klaim
- Asset hunt ≥4 aset luar CC0/bebas tercatat di CREDITS, dibuka dan dilihat. A2
- Konten kampus: orang = karakter Google Flow dari foto almamater (foto web ditolak, toga AI salah); foto resmi mahasiswa sebagai pelengkap; foto nyata Indonesia, bukan lukisan/ilustrasi rakitan. D1, D2, U2
- Konten pendaftaran/maba = foto almamater, wisuda hanya untuk kelulusan. P1
- Gedung = foto terbaru dan simetris, bukan render arsitek. D3 · Hero = foto studio/resmi bersih, foto acara hanya tile. D6
- Foto tempat bernama dari tempat itu dan sesuai zaman/konteks (`build/ASET_VALID.md`). E6
- Palet/aset brand yang dibahas dari aset resmi (warna diukur); catat lisensi. J1
- Kredit foto TIDAK di video: `build/CAPTION_KREDIT.txt`. D4
- Tanpa label "Ilustrasi" di konten promosi. A5 · CTA hanya karakter berekspresi positif. A6 · Blur karakter hanya bila tertutup objek. A7
- Fakta VO dicek sebelum build, status tiap klaim di FACTS.md (root); klaim visual (pin, peta, angka) sama. D11, E5, H7
- Angka klaim tanpa bukti disembunyikan ("terbatas") sampai file bukti ada. L4
- Nama kanal/grup di mock UI = nama resmi, jangan karangan; jangan "camaba" di teks layar. H4
- Posisi tombol di screenshot dihitung dari piksel asli. K6, B11
- Plate AI (Flow): orang dari belakang tanpa wajah, kredit sebagai AI. Q4
- Remake referensi (Flow): rasio dan ukuran orang setia referensi horizontal; tinggi orang diukur di grid vs frame referensi sebelum serah, bukan dikira. 9:16 dari referensi 16:9 ditolak Afiq (karakter ikut membesar). SW1

## 8. VO, transkrip, audio
- Teks layar dari naskah; kata yang beda antara naskah dan Whisper ditanyakan sebelum render. E11, L11
- Whisper tanpa `initial_prompt` (halusinasi); batas kata di jeda dari `silencedetect -32dB d=0.06`. F8, B15
- Whisper ragu (p<0,7): jangan tampilkan, tanyakan di Q&A, catat "Tidak ditampilkan" di FACTS.md. O7
- Puncak > −1 dBTP: `finish.sh` membangun ulang audio dari sumber (jangan limiter di file clipping). E3
- Setelah mux AAC ukur ulang true peak, turunkan sampai ≤ −0,5 dBTP. I8

## 9. Proses, alat, pengiriman
- Gerbang manual sebelum render ≥8 mnt: daftar §C di detail (juga dicetak `prerender_gate.sh` bagian 7). C
- Inspeksi otomatis di `prerender_gate.sh` (layout_audit + scan_frames); `check` bawaan tidak cukup. U3
- Ringkas tiap peringatan `check` (false-positive + alasan, atau perbaiki). B17
- `layout_audit`: id berawalan `sN-` per adegan; overlay sengaja = `data-qc-ignore` + alasan; beri jarak antar elemen. H6, J7, O5
- `layout_audit` di footage panjang: `waitUntil:'load'`, jangan bersamaan dengan Chrome lain. O6
- Temuan sheet mencurigakan dikonfirmasi dengan snapshot halus/probe sebelum ditambal (sheet bisa basi). Q3
- SPEC.md, `assets/sources.json`, STYLE.md ditulis saat scaffold, sebelum kode; FACTS.md di root. M3, H7, H8
- `Write` skrip dulu, pastikan sukses, baru jalankan (jangan di batch yang sama). E12
- `ffprobe` ukuran asli sebelum overlay; ffmpeg 6.1 tanpa `split` menggantung. B11, B12
- Lembar kontak ukuran campuran pakai PIL. E9 · Wikimedia 429: jeda ≥7 s. E10
- `icon.mjs get lucide:<nama> out.svg --color "#hex"`. G2
- Klip AI berkostum: QC crop kostum tiap 0,25 dtk sepanjang klip, terutama saat badan berputar; cek warna tiap bagian (kerah toga kuning-dalam) sama dengan frame lain, bukan hanya bentuk. Kerah full abu-abu lolos ke 720p final. SW2
- Komplain cacat: crop zoom frame yang dimaksud dan bandingkan dengan frame normal sebelum menamai cacatnya ("lancip" padahal "full abu-abu"). SW3
- Kirim final lewat `tg_send.sh`, klaim hanya setelah `TELEGRAM ok`; SendUserFile hanya preview kecil. B16, E8
- Halation: rantai `gbrp` + matriks bt709, pendar hanya dari tepi, logo dilindungi masker. F1, F2
- Ikon webp sering tanpa alpha: cek mode RGBA + pojok transparan sebelum dipakai; potong latar dengan flood-fill. S1
- Kode referal tidak pernah tampil di video: tutup kolom kode di screenshot, taruh kode di caption. S2
- Render `data-motion-blur="on"` ±24 frame/menit di VPS: jalankan di background, kerjakan arsip/lessons sambil menunggu. S3
- Enter pushX/pushY/whipV/iris/arc/diag/blur: adegan sebelumnya ditahan 0,5 s di bawah (`motion_kit.UNDERLAY`); cek luma sambungan, qc PROBE 1 = NONE. S4, T6
- Ada referensi video: `camera_path.py` + `ref_match.py` LOLOS sebelum render final; kamera dari `RIG()` (drift + reframe; punch hanya di beat untuk musik/lirik). S5, V1
- Ada `preserve-3d`: root blur off + `snaprender_mb.py`, tidak boleh "diterima" tanpa blur. S6
- Sebelum serah: `ls` tiap berkas wajib §1–§5 (STORYLINES, REVIEW, style-library, grain, qc --brand, sync_library); klaim tanpa bukti dilarang. S7
- Frame 0 = kalimat hook utuh (abu, `pre=True`) + visual terkuat. S8
- Tiap jenis isi yang Afiq sebut muncul di teks DAN visual (screenshot asli); cocokkan daftar prompt satu-satu. T1
- Sensor nama: ikuti aturan Afiq harfiah (default 2 bintang per kata). T2
- Kutipan pesan pribadi Afiq = parafrase pendek berlabel, bukan transkrip panjang. T3
- Label gaya asing (Spotify dll.) ditulis ulang ke ucapan sehari-hari; baca lantang, linter saja belum cukup. T4
- Sebelum memangkas font, grep keluarga font yang dirujuk kit/CSS. T5
- `assets/sources.json` = list objek berkunci `file`, bukan dict. T7
- Kamera selalu bergerak; stomp/shake per kata hanya untuk musik/lirik (dikunci beat), VO = gerak halus, ≥6 gerak berbeda. V1
- 3D default: tiap adegan STAGE3D ≥3 lapis z, ≥ separuh gerak kamera pakai z/rotasi 3D; adegan 2D beralasan di SPEC. V2
- Desain untuk frame terketat kamera: isi ≥6 % lebar dari tepi, ≤24 kata, isi ≤50 % frame; `layout_audit` EDGE/CROWD = 0. V3
- Gerak ≥1,2 dtk pakai speed ramp (`CAM(..., "ramp:slowmo")`), 3–6 key bersambung, ≥5 ease berbeda per video. V4
