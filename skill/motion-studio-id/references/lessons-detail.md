# Lessons DETAIL — kesalahan per proyek, aturan, cara verifikasi (indeks ringkas: `lessons.md`)

Asal: proyek kampus maba 2027 (v1 riso, v2 flat, v3 referensi A/B/C), 2026-11-16, lalu tiap proyek sesudahnya.

Setiap baris: kesalahan → aturan → cara memverifikasi SEBELUM render panjang.
Afiq menutup proyek dengan "cukup" dan menilai banyak iterasi terbuang karena kesalahan yang bisa dicegah.

## A. Kesalahan arah (penyebab ditolaknya v1 dan v2)
| # | Kesalahan | Aturan | Verifikasi |
|---|---|---|---|
| A0 | **Q&A gate §0 dilewati** (alasan "brief dan disk sudah cukup") | Gerbang wajib untuk produksi nyata; satu putaran pertanyaan dari daftar baku SKILL.md §0; jawaban/default di `build/BRIEF.md` | `build/BRIEF.md` ada sebelum file komposisi pertama |
| A1 | Referensi video dipakai di permukaan saja (kursor, stiker), struktur adegan lama dipakai ulang | Referensi = ekstrak grammar dulu (`scripts/ref_study.sh`), tulis `STYLE.md` (diukur vs dugaan), baru bangun. Bila Afiq menolak gaya, JANGAN turunkan komposisi lama | `STYLE.md` ada; tiap adegan menyebut teknik referensi yang dipakai |
| A2 | Permintaan "cari aset tambahan dari internet" tidak dijalankan sebagai langkah wajib | Langkah wajib "asset hunt" sebelum build: ≥4 aset luar (CC0/lisensi bebas) tercatat di CREDITS | CREDITS memuat ≥4 sumber luar, dibuka dan dilihat |
| A3 | Semua adegan datar/poster | Minimal 2 adegan dengan kedalaman 3D (perspektif CSS, kamera di ruang, objek berayun) | Beat map menandai adegan 3D |
| A4 | Latar polos | Latar = gradient radial + tekstur + vinyet + cahaya, selalu | Snapshot: tidak ada area >10% warna rata |
| A5 | Label "Ilustrasi" di konten publik | Jangan pasang untuk konten promosi (merusak daya tarik); tanya/abaikan jika skrip menyuruh | grep `Ilustrasi` di index.html = 0 |
| A6 | Karakter sedih muncul di CTA | CTA hanya karakter berekspresi positif; sama pada thumbnail/frame 0 bila perlu hook | Cek frame CTA: ekspresi |
| A7 | Blur badan karakter sebagai default | Blur HANYA bila dada/wajah benar-benar tertutup objek lain di frame itu. Tidak ada tumpang tindih = karakter tajam utuh | Per adegan: daftar objek yang menimpa karakter (kosong = tanpa blur) |
| A8 | Kamera terlalu statis | Kuota: ≥1 gerakan kamera/objek bermakna tiap 3 s (push, pan, dolly, parallax, perspektif). Hitung di beat map | Tabel beat memiliki kolom "kamera" tanpa sel kosong >3 s |
| A9 | Ornamen diam | Ornamen latar selalu hidup (floating, jiggle, rotasi lambat, kilau) dengan seed tetap, bukan `repeat:-1` | Tiap adegan punya ≥1 ornamen bergerak; periksa dua snapshot berbeda 1 s |

## B. Kesalahan teknis (yang menghabiskan render ulang)
| # | Kesalahan | Aturan |
|---|---|---|
| B1 | Teks terpotong / tidak rapi (kata raksasa terpotong tepi, caption menabrak label, "Rp100.00" terpotong) | Ukur SEBELUM render: lebar teks via `getBoundingClientRect` pada tiap sampel waktu vs band aman 65–1015 dan vs container yang meng-clip. Perkiraan lebar dengan rumus karakter×em hanya awal; selalu ukur |
| B2 | Elemen tersembunyi bocor karena `tl.fromTo` (immediateRender) menimpa `set` awal | Sembunyikan dengan `gsap.set` di luar timeline, tampilkan dengan `tl.set(...)`, dan pakai `immediateRender:false` pada `fromTo` yang tidak boleh terlihat awal |
| B3 | `tl.set(...,0)` untuk keadaan awal tidak dirender di frame 0 | Keadaan awal = `gsap.set` langsung |
| B4 | Tween dimulai sebelum `data-start` section: dibuang diam-diam | Mulai tween ≥ `data-start`; beri margin 0.05 s |
| B5 | `clipPath` tween dari `none` tidak terinterpolasi | Beri nilai awal `inset(...)` dengan `gsap.set` dulu |
| B6 | `svgOrigin` pada `<svg>` terluar tidak bekerja; sebaliknya `transformOrigin:"260px 260px"` pada anak SVG (jarum jam `<g>`) memutar di titik salah dan jarum terbang keluar (H3) | `transformOrigin:"50% 50%"` untuk svg terluar; anak SVG (`<g>`, `<line>`) pakai `svgOrigin:"cx cy"` dalam koordinat viewBox |
| B7 | `power3.in` pada transisi pendek terlalu lambat di awal (portal tak terlihat) | Transisi <0.6 s: mulai lebih awal dan pakai `power2.in`/`power3.inOut`; cek frame di tengah transisi |
| B8 | Count-up/ketik lewat `onUpdate` tidak aman saat seek paralel | Pakai tumpukan `<i>` dengan `visibility` per langkah (count-up) dan `<b>` per huruf (ketik) |
| B9 | Angka Playfair tampil old-style (3 turun) | `font-variant-numeric: lining-nums` |
| B10 | Cutout otomatis (`remove-background`) gagal pada ilustrasi flat (badan transparan), bagus pada render 3D | Uji dulu pada alpha; perbaiki dengan kurva alpha (`curves`) + tambal poligon manual untuk objek putih (notebook) |
| B11 | Overlay ffmpeg pada kanvas lebih kecil dari gambar memotong gambar; koordinat dari gambar tampil ≠ piksel asli (1792 vs 1493) | Selalu `ffprobe` ukuran asli dulu; hitung koordinat dalam piksel asli |
| B12 | Filter `split` dengan output tak terpakai gagal di ffmpeg 6.1 | Pakai `color=...[c];[0]alphaextract,gblur[m];[c][m]alphamerge` tanpa `split` yang menggantung |
| B13 | Blur animasi dengan CSS filter berisiko di capture | Blur = aset pra-blur (`format=rgba,premultiply=inplace=1,gblur,unpremultiply=inplace=1`), ditukar lewat opacity (rack focus) |
| B14 | Penunggu render salah: `grep "failed"` kena `failed_frames`, `pgrep -f` kena perintahnya sendiri | Pakai `scripts/wait_render.sh` (menunggu baris `rendered in` + file) |
| B15 | Kata di layar tidak sinkron dengan VO karena timestamp Whisper tak akurat di jeda | Gabungkan dengan `silencedetect -32dB d=0.06` untuk batas kata di sekitar jeda |
| B16 | File >30 MB gagal dikirim ke HP | Kirim final lewat `tg_send.sh` (Telegram); SendUserFile hanya untuk preview kecil bila jalan | baris `TELEGRAM ok` + msg_id |
| B17 | Peringatan `check` diabaikan massal sebagai "transisi" | Ringkas tiap peringatan: false-positive (alasan) atau perbaiki; jangan abaikan kategori |

## C. Gerbang sebelum render panjang (≥8 menit)
Jalankan `scripts/prerender_gate.sh <proyek>`; lalu centang manual:
1. Snapshot satu per beat dilihat semua (bukan hanya contact sheet pertama).
2. Tidak ada teks terpotong/menabrak (ukur), tidak ada elemen menimpa wajah.
3. Kuota kamera & ornamen hidup terpenuhi; ada ≥2 adegan 3D.
4. CTA: karakter positif, kontak/URL benar, tanpa label "Ilustrasi".
5. Aset luar ≥4 dan tercatat di CREDITS; `STYLE.md` ada bila ada referensi.
6. Satu render saja per ronde: kumpulkan SEMUA perbaikan dulu.

## D. Proyek "Salah Besar" / Tentang kampus (2026-11-18, v1 → v2 diterima)
| # | Kesalahan | Aturan | Verifikasi |
|---|---|---|---|
| D1 | Referensi pakai lukisan klasik, aku tiru isinya; Afiq minta foto orang Indonesia | Grammar referensi boleh ditiru (caption, garis, tekstur, transisi), tapi **gambar orang/tempat untuk konten kampus = foto nyata Indonesia** | Tiap gambar orang di beat map punya sumber foto nyata |
| D2 | Hook kosong di bawah; aku rakit ilustrasi Open Peeps, Afiq tolak | "Orang/karakter" untuk kampus = karakter Google Flow dari foto almamater (aturan terbaru, lihat "PTN Unggul"); foto resmi mahasiswa berjas almamater (cutout situs resmi lembaga `v2/images/mahasiswa-*.webp`, `mahasiswi-min.webp`) sebagai pelengkap. Ilustrasi rakitan hanya bila Afiq minta | Q&A §0 butir 2 menanyakan jenis gambar orang |
| D3 | Foto gedung lama/render dipakai | Gedung = **foto terbaru** dan **simetris** bila ada (kampus klien `kantor-kampus.webp`; kampus pusat `2025/03/Gerbang-Universitas-Terbuka-2025.jpg`). Render arsitek ≠ foto | Cek tanggal media + lihat apakah itu render |
| D4 | Kredit foto tercetak di video | **Kredit tidak masuk video**; tulis `build/CAPTION_KREDIT.txt` untuk caption/deskripsi (wajib untuk CC BY/BY-SA) | grep `CC BY` di compositions = 0 |
| D5 | Logo lembaga kecil di atas foto pudar (lembaga rekor) | Logo lembaga ≥ 400 px lebar, di atas alas kertas/putih dengan bayangan | Snapshot: logo terbaca di 360 px |
| D6 | Foto acara ramai berspanduk dipakai sebagai hero | Hero = foto studio/resmi yang bersih; foto acara hanya sebagai tile/montase | Lihat hero tiap adegan |
| D7 | Render revisi dimulai, lalu Afiq menyusulkan revisi lagi (2 render dihentikan) | Ronde revisi: pasang semua perubahan → **kirim sheet snapshot beat yang berubah (SendUserFile) + tanya "ada lagi?"** → baru render ~10 menit | Ada sheet terkirim sebelum render ronde ≥2 |
| D8 | Teks "RIBU+" hilang di kotak highlight | Kotak highlight: pakai `background: linear-gradient(...) no-repeat` dengan `background-size` yang dianimasikan, ATAU semua teks di dalam span `position:relative`. Jangan `::before` absolut + teks inline | Snapshot angka/kotak kuning |
| D9 | Elemen anak diberi `top` absolut layar padahal parent sudah ber-offset (sumber grafik jatuh di y 1870) | Koordinat anak = relatif ke parent; cek `escaped_container`/`canvas_overflow` di check | `chk_summary.py` bersih dari `escaped_container` |
| D10 | Halo PNG terpotong rata di tepi | Halo/glow = `radial-gradient(closest-side, …)` CSS, bukan PNG yang dipotong | Snapshot frame 0 |
| D11 | VO berisi klaim yang tidak cocok data resmi (860 ribu vs 856.444; CPNS 2021 tak ada data) | Cek fakta VO SEBELUM build, tanya Afiq teks layarnya (VO tidak bisa diubah); catat di FACTS.md | FACTS.md ada status tiap klaim |

## E. Proyek "Sibuk Kerja & Di Daerah" / kolase kertas (2026-11-18, v1 diterima)
| # | Kesalahan | Aturan | Verifikasi |
|---|---|---|---|
| E1 | Teks lebih lebar dari sobekan kertas lalu terpotong | Hitung ukuran huruf dari file font asli saat generate (`fit()` di `build/scenes.py`) | Snapshot tiap strip teks |
| E2 | Kata kunci FLEKSIBEL utuh kurang dari 0,5 s karena transisi datang terlalu cepat | Hitung kapan huruf terakhir mendarat dan kapan transisi mulai menutup | Ekstrak frame 8 fps di sekitar kata kunci dari MP4 |
| E3 | `finish.sh` menghasilkan puncak +1 dBTP; limiter pada file jadi tidak menolong | Sudah ditambal: `finish.sh` membangun ulang audio dari sumber dengan loudnorm dinamis bila puncak > −1 dBTP. Jangan membatasi file yang sudah clipping | `ebur128=peak=true` pada file akhir |
| E4 | Afiq minta Q&A diulang dan aset diperbanyak setelah render dimulai | Tanyakan jenis dan kepadatan aset di Q&A pertama, sebelum render | `prerender_gate.sh` gagal bila BRIEF tidak memuat jawaban aset |
| E5 | Pin ujian di 11 wilayah menyiratkan klaim yang tidak ada sumbernya | Klaim visual diperlakukan sama dengan klaim teks: cek sumber, tanya Afiq, catat di FACTS.md | FACTS.md memuat klaim visual |
| E6 | Foto kantor awalnya foto lama yang tidak cocok konteks; foto daerah belum ada | Foto tempat bernama harus dari tempat itu, dan foto harus cocok dengan zaman serta konteks cerita | `build/ASET_VALID.md` memuat lokasi, lisensi, URL |
| E7 | Sinar latar berputar membuka sudut kosong | Sisi gambar berputar ≥ diagonal frame (2600 px untuk 1080×1920) | Snapshot awal, tengah, dan akhir putaran |
| E8 | `send_telegram.sh` gagal diam-diam (`csv=p=0:s=' '` ditolak ffprobe) dan `tail` menyembunyikannya | Skrip sudah ditambal; klaim terkirim hanya setelah baris `TELEGRAM ok` | Output memuat `TELEGRAM ok` dan `msg_id` |
| E9 | Lembar kontak `ffmpeg tile` rusak pada gambar beda ukuran | Lembar kontak foto campuran dibuat dengan PIL | Lembar menampilkan semua kandidat |
| E10 | Unduhan thumbnail Wikimedia kena HTTP 429 | Jeda ≥7 s antar-unduhan, jalankan di background, batasi kandidat per daerah | Jumlah file sama dengan daftar kandidat |
| E12 | `Write` ke `/tmp/dk-build/up.py` gagal, tetapi perintah unggah di batch yang sama tetap jalan dan mengunggah file lama | Skrip dan perintah yang menjalankannya tidak boleh dikirim bersamaan; baca skrip lama, tulis, pastikan berhasil, baru jalankan | Hasil `Write` sukses sebelum perintah dikirim |
| E11 | Whisper menulis "keluarga", naskah menulis "warga" | Teks layar mengikuti naskah; kata yang berbeda antara naskah dan transkrip jangan ditampilkan sebelum dicek | Bandingkan transcript.json dengan SKRIP.txt |

## F. Proyek "Tunggu Siap" / Vox arsip + halation (2026-11-18)
| # | Kesalahan | Aturan | Verifikasi |
|---|---|---|---|
| F1 | Halation memakai `eq` di tengah rantai: blend screen berjalan di YUV dan seluruh video bergeser ungu | Seluruh rantai tetap `gbrp`; konversi masuk dan keluar menyebut matriks bt709 (`scripts/halation.sh`) | Bandingkan patch latar mentah dan hasil: selisih RGB ≤2 pada latar gelap dan krem |
| F2 | Pendar memutihkan logo resmi dan teks di pita kuning | Sumber pendar hanya tepi (erosi), isi bidang terang dilindungi masker | Selisih rata-rata area logo <2 level, piksel tergelap logo tidak terangkat |
| F3 | Render `nohup ... &` batal dengan `render_cancelled_parent_exited` saat panggilan Bash selesai | Jalankan render sebagai perintah foreground di dalam tugas `run_in_background` | Log memuat `"code":"capture"` dan file akhir ada |
| F4 | `pkill -f nama` mematikan shell sendiri karena perintahnya memuat nama itu (dilanggar lagi 2026-11-26) | Hentikan proses dengan PID dari `ps` | `ps -eo pid,cmd` dengan pola `[h]yperframes` |
| F5 | Garis `stroke-linecap: round` dengan dashoffset meninggalkan titik sebelum digambar | Sembunyikan path sampai saat digambar | Ekstrak frame sebelum garis muncul |
| F6 | Adegan dimulai beberapa frame sebelum elemen pertama masuk: layar kosong 4 frame | Elemen pertama masuk pada frame pertama adegan | Ukur simpangan luma frame di sekitar tiap potongan |
| F7 | Render penuh 66 s butuh 48 menit (profil memori rendah, 1 worker) | QC gerak lewat klip `--start/--end`; cacat kecil dirender per segmen, diberi halation dengan offset, lalu disambung per nomor frame | Jumlah frame tetap, PSNR frame di luar tambalan ≥45 dB |
| F8 | `initial_prompt` naskah membuat Whisper berhalusinasi pada sebagian VO | Transkripsi kata tanpa prompt, teks layar tetap dari naskah | Cocokkan urutan kata dengan SKRIP.txt |
| F9 | Lantai 3D dengan origin atas melewati kamera dan tampil terbalik | Origin bawah, tepi dekat kamera di z=0, ujung menjauh ke cakrawala | Snapshot lantai |

## G. Proyek talking head kampus / talking head + b-roll MG (2026-11-20)
| # | Kesalahan | Aturan | Verifikasi |
|---|---|---|---|
| G1 | `remove-background` bilang "needs onnxruntime-node, installing failed" padahal terpasang: CLI menolak folder group-writable (umask 0002) | `chmod -R g-w,o-w ~/.cache/hyperframes/optional ~/.cache/hyperframes/background-removal` | Cutout 1 frame berhasil |
| G2 | `icon.mjs get lucide name` gagal | Sintaks: `node scripts/icon.mjs get lucide:<nama> out.svg --color "#FFFFFF"` | File svg ada |
| G3 | Pratinjau cutout webm alpha lewat ffmpeg overlay keluar kuning polos (alpha tak terbaca) | Decode dengan `-c:v libvpx-vp9` SEBELUM `-i`, `-vf format=rgba`, komposit di PIL | Tepi rambut terlihat di sheet |
| G4 | Footage mentah ternyata hitam (audio saja) di 4,5 s terakhir; iris end card membuka ke layar hitam | Ukur luma footage per frame di awal proyek (`ffmpeg ... format=gray` rata-rata); adegan B harus menutup penuh sebelum frame hitam pertama | Luma frame potongan > 10 |
| G5 | `media-treatment --apply` menulis ulang index.html dan menambah `data-hf-id` ke semua elemen: patch `str.replace` persis gagal | Jalankan media-treatment terakhir, atau patch pakai regex/selector id | `grep -c data-hf-id index.html` |
| G6 | Kata caption yang belum muncul (masih di bawah mask) dibaca `check` sebagai `text_occluded` | Kata disembunyikan `autoAlpha:0` sampai gilirannya, lalu `tl.set` visible + tween | Check 0 error |
| G7 | Portal objek memudar (`autoAlpha` 0 lewat 0,28 s) di atas footage = crossfade keruh | Objek penutup layar: skala cepat lalu hard cut (`tl.set autoAlpha 0`) | Frame potongan tanpa semi-transparan |
| G8 | Split wipe dua bilah meninggalkan 0,2 s biru kosong sebelum isi adegan | Objek utama masuk saat bilah masih bergerak | Sheet potongan qc.py |
| G9 | Durasi render di VPS ini (60,5 s, 24 fps, motion blur root, 3 cutout webm, 55 SFX): draft 50 menit | Jadwalkan 1 draft + 1 delivery saja; QC potongan dari draft | Log `rendered in` |
- **G10 Motion blur yang tak terlihat (talking head kampus, 2026-11-20).** Root `data-motion-blur="on"` sudah dipasang, tapi log mencatat cuma `movers=11` dan Afiq bertanya "motion blur memang gak ada ya?". Penyebab yang terbukti lewat snapshot:
  - Tier filter **melewati wadah besar yang transparan**. Ini terjadi pada `#cam` (berisi video) dan pada scene `.clip` yang di-whip, misalnya `#s2` atau `#s8`, yang hanya berisi `.gnd`. Begitu wadahnya diberi `background` padat (warna ground), coretannya muncul tegas.
  - Panel split yang dibelah dengan `clip-path` tetap bertepi keras. Gantinya, buat dua box setengah layar sungguhan (`bottom:50%` / `top:50%`).
  - Zoom-through (scale) di tier filter cuma dilembutkan, tidak tercoret. Tambal manual: tween `filter: blur(0→16px)` di stage dengan ease yang sama seperti scale-nya; tween ini terbukti terbaca di snapshot dan di MP4. **Jangan** beri stage latar padat untuk zoom: latar itu menutup foto di belakangnya dan meletup di frame pertama zoom (S12 talking head kampus).
  - Tier `capture` (Chrome 158) **jangan dipakai** di komposisi berlapis: lapisan HP dan split wipe hilang, ketimpa footage.
  - Shutter yang dipakai `data-motion-blur-shutter="720"` + `samples="64"` (preset Strong di Studio), sesuai permintaan Afiq agar blur terasa "hasil After Effects".
  - Cara uji tanpa render: `npx hyperframes snapshot --at <puncak tiap whip/zoom>` sudah menerapkan blur. Range render `--start/--end` gagal `PLAN_TOO_LARGE` di proyek berfootage.
- **G11 Teks di luar stage yang di-zoom (talking head kampus v2).** Judul/caption yang tidak ikut di dalam stage tetap diam saat stage membesar, sehingga tertabrak objek yang di-zoom (jam S12, 51 dtk) atau muncul samar di atas flash putih (judul S4, 17,8 dtk, dibiarkan di v2). Aturan: setiap zoom-through atau flash memberi exit eksplisit untuk semua teks adegan itu (autoAlpha 0 + scale 1.6 + blur 10px, 0,24 dtk, `power3.in`, mulai bersamaan dengan zoom). Cek di snapshot pada frame zoom +0,1/+0,25/+0,4.
- **G12 Biaya dan jalur kerja (talking head kampus v2).** Blur yang benar-benar kelihatan menggandakan waktu render: 1 j 41 mnt untuk 60,5 dtk (v1 53 mnt). Masukkan ke estimasi. Uji blur dan transisi pakai `hyperframes snapshot --at` (±1 mnt), jangan render. `qc.py` butuh numpy: jalankan dengan venv python (`~/.local/share/motion-studio/venv/bin/python -I .../qc.py`), karena `python` tidak ada di PATH. Probe Playwright manual: `NODE_PATH=~/.npm/_npx/<hash>/node_modules` + `executablePath` Chrome HF di `~/.cache/hyperframes/chrome/...`, tapi `__hfMotionBlur.report()` di preview melaporkan movers 0 sebelum ada render. Snapshot adalah bukti yang sahih.

## U. PTN Unggul 4 Fakultas (2026-11-26, v1 → v3)
- **U1 Hook/CTA wajib beda dari video kampus sebelumnya**; cek style-library dulu, padukan beberapa style, bukan satu. Karakter beragam (solo/duo/grup, pose, cewek tidak semua berhijab).
- **U2 Karakter**: foto web (penjual/berita) ditolak Afiq dan tidak berlisensi. Generate di Google Flow dari foto produk almamater, latar putih; unduh `=s2048`; toga hasil AI salah, jangan dipakai. Setiap cutout lewat `cutout_guard.py` (SKILL §4).
- **U3 Inspeksi sebelum kirim otomatis di `prerender_gate.sh`** (dibangun 2026-11-26 setelah Afiq bertanya kenapa cacat terus lolos): `layout_audit.sh` (DOM tiap 0.25 s) + `scan_frames.sh` (sheet tiap 1 s, stempel hash). `npx hyperframes check` bawaan TIDAK cukup: di v2a ia melewatkan tag miring yang nempel "atau" dan cincin yang memotong huruf A (toleransi 2 px, tidak paham rotasi/ornamen SVG). Laporan "tidak ada bug" tanpa pindai penuh ditolak Afiq dua kali. Cek: tulisan menimpa ikon/tag, cincin/ornamen tidak sejajar objek, logo terpotong, tengah layar kosong, karakter kecil, properti terpotong tepi frame.

## H. Proyek Q&A Pendaftaran Maba (2026-11-26, v1 → v2)
Afiq menutup dengan "case closed" dan menegur: revisi seharusnya memperbaiki SEMUA cacat kecil, bukan hanya yang dia sebut.
| # | Kesalahan | Aturan | Verifikasi |
|---|---|---|---|
| H1 | Ronde revisi hanya memperbaiki jarum jam (yang Afiq sebut); cacat lain di daftar cacat buatanku sendiri (kursor menimpa "NIK terbaca", tengah layar lega) dibiarkan | Ronde revisi = semua butir daftar cacat sendiri + butir dari Afiq, dalam SATU render. Butir yang sengaja tidak diperbaiki ditulis dengan alasan. "Cukup" (tanpa revisi) tetap = berhenti | Catatan serah v2 memuat tiap butir daftar cacat v1 dengan status diperbaiki/dibiarkan+alasan |
| H2 | Anomali di snapshot (jarum hilang, garis liar di 38 s) kuanggap "animasi sedang berjalan" tanpa dipindai halus; cacat murah yang sudah kulihat sebelum render ikut terkirim | Anomali di snapshot: pindai ulang tiap 0,1–0,3 s di sekitarnya sebelum menyebutnya wajar. Cacat yang sudah terlihat sebelum render final DIPERBAIKI dulu; daftar cacat hanya untuk yang tersisa karena mahal atau ditemukan setelah render | Sheet snapshot halus di tiap elemen yang bergerak cepat (jarum, hitung mundur, spin) |
| H3 | Jarum jam berputar 1080° dalam 3,1 s di 24 fps (strobing), `transformOrigin` px di anak SVG memutarnya di titik salah, busur tidak selaras | Jarum: `svgOrigin`, SATU putaran selaras busur (durasi dan ease sama), berhenti sebelum angka muncul. Rotasi >1 putaran/detik di 24 fps = strobing (lihat B6) | Snapshot tiap 0,3 s sepanjang putaran + frame MP4 final |
| H4 | Mock notifikasi memakai nama kanal karangan "Grup Camaba kampus" | Nama kanal/akun/grup di mock UI memakai nama resmi atau yang Afiq pakai ("Mahasiswa Baru kampus klien"); jangan menciptakan nama kanal. Teks layar tidak memakai "camaba"/"grup camaba" | grep teks layar di compositions |
| H5 | Dua kata di satu baris `big` 150px membungkus; kata ke-2 tersembunyi di bawah highlight baris berikutnya ("ENGGAK ADA TES.": ADA hilang); snapshot tidak menangkapnya | Hitung lebar baris sebelum build, `white-space:nowrap`, turunkan font bila lebar >930 px | `layout_audit.sh` 0 error + baca teks tiap baris di snapshot |
| H6 | Audit memberi 96 error palsu pada serah-terima reveal clip-path (adegan lama masih terukur di bawah adegan baru) | `layout_audit.mjs` membuang pasangan lintas-adegan `#sN-` vs `#sM-`; id elemen wajib berawalan `sN-` per adegan. Overlay yang sengaja menimpa (bubble di HP, coretan, label di foto, highlight, angka di jam) = `data-qc-ignore` + alasan | audit 0 error tanpa menurunkan sensitivitas dalam adegan |
| H7 | `FACTS.md` dan `assets/sources.json` kutaruh di `build/`; gate gagal | `FACTS.md` di ROOT proyek, `sources.json` di `assets/` (pesan gate kini menyebut lokasinya) | gate bagian 0 hijau |
| H8 | `build/SPEC.md` ditulis sesudah kode | SPEC.md ditulis sebelum kode pertama; gate kini gagal bila tidak ada | gate bagian 0 |
| H9 | Render background mati di 62% oleh batas default 30 menit (30 menit terbuang) | Render panjang: `run_in_background` dengan `timeout` 7200000; pakai `wait_render.sh` | log `rendered in` |
| H10 | Draft 40 menit + master 40 menit + master revisi 41 menit (±2 jam), draft tidak menemukan cacat baru | Estimasi render >20 menit (53 dtk, 24 fps, blur root ≈ 40 menit): LEWATI draft; QC dari snapshot + `scan_frames`, render satu kali kualitas `looks`, QC `qc.py` dari final. Draft hanya untuk render <10 menit | Log render hanya satu per ronde |
| H11 | Tengah layar (band y 700–1250) kosong sebelum kata VO muncul | Isi ikon hantu opacity .10 + karakter naik lebih awal; bagian bawah (y>1248) kosong BUKAN cacat (SKILL §4) | Sheet `scan_frames`: tidak ada area >10% kosong di band baca |

## I. Proyek "kampus Dibuka 3D" / tiru reel kampus lain, kolase cutout + kamera 3D (2026-11-26, draft1 → draft3 diterima "belum proper tapi cukup")
Afiq menegur "kelewatan mutar-mutar": tiga ronde, dua render terbuang, karena tiap jalan teknis baru diuji di snapshot saja lalu gagal di render MP4.
| # | Kesalahan / temuan | Aturan (berlaku juga untuk motion graphic dan talking head) | Verifikasi |
|---|---|---|---|
| I1 | Tier motion blur HyperFrames: tier filter melewati wadah transparan (`#cam` 3D), tier `capture` menghapus seluruh panggung CSS 3D (hanya latar yang ter-render) | Panggung CSS 3D: root `data-motion-blur="off"`, blur dibuat sendiri. Lihat juga G10 | Snapshot frame whip: ada coretan |
| I2 | `feGaussianBlur` saja = zoom terlihat defokus, bukan coretan radial After Effects | Blur kamera = akumulasi sub-frame: salin lapisan adegan NS=3 kali, tiap salinan timeline sama tertinggal k/NS x shutter 180 derajat (1/60 dtk di 30 fps), opasitas 1/(k+1); celah dihaluskan gaussian searah gerak (0,45 x gerak/NS, maks 20 px; zoom maks 6 px). Shutter 360 derajat = huruf berlapis/stroboskopik. Bisa dipakai untuk whip/zoom di MG dan punch-in talking head | Sheet ref vs hasil di frame whip dan zoom |
| I3 | 7 salinan, atau tekstur x4 (2168 px) x 4 lapisan: tile GPU tidak ter-raster (karakter/latar hilang, kotak wajah) | Maks 3 salinan; tekstur gambar maks ±2x ukuran tampil terbesar; lebar CSS gambar = lebar tekstur (raster mengikuti ukuran CSS) | Render tes pendek, bukan snapshot |
| I4 | Snapshot benar tapi `hyperframes render` MP4 ACAK di frame bergerak (PSNR 14-17 dB antar dua render identik); `decoding=sync` dan toggle opacity tidak menolong | Komposisi berat (salinan, 3D, tekstur besar): render final lewat snapshot per frame + ffmpeg (`kolase-3d/build/snaprender.sh`, 300 frame ±21 mnt). Snapshot terbukti deterministik (AE 0 antar-run). Jalan teknis baru wajib diuji dengan render MP4 pendek (`--start/--end` atau komposisi durasi 2,5 dtk), bukan hanya snapshot | `ffmpeg psnr` dua render, atau AE dua snapshot |
| I5 | Toa diberi tween z sendiri saat kamera zoom: gerak "beda sendiri" (keluhan Afiq). Karakter diberi goyangan padahal referensi foto diam | Tiru referensi: objek dalam satu kelompok satu bidang z, tanpa animasi yang tidak ada di referensi. Talking head: jangan beri gerak liar pada orang | Bandingkan sheet ref di frame zoom |
| I6 | Tulisan papan tertutup kepala karena posisi tiru referensi | Teks pesan inti (nama institusi, CTA) harus terbaca utuh, walau di referensi tertutup | Baca tiap kata di frame terpanjang papan tampil |
| I7 | Perspektif CSS sangat peka dekat P: kamera z 475 → 540 membuat close-up 2,5x | Skala = P/(P - z_obj - z_cam); hitung z target dari ukuran referensi, jangan menebak | Ukur tinggi huruf ref vs hasil di sheet |
| I8 | AAC menaikkan true peak WAV asli ke +0,8 dBTP | Setelah mux AAC, ukur ulang `loudnorm`; turunkan volume (mis. -1,6 dB) sampai ≤ -0,5 dBTP | `loudnorm` summary pada MP4 final |
| I9 | Cutout Flow: halo putih, resolusi rendah, warna hijab terbalik dari referensi | Upscale Real-ESRGAN ONNX (`~/.cache/esrgan/x4.onnx`, `build/up/upscale.py`), buang matte putih di pita 28 px tepi + kikis alpha 8 px, ganti warna kain lewat mask HSV + komponen terbesar + opening 1D profil bawah (`build/up/fixchar.py`). Warna yang sama persis dengan latar (bayangan kemeja = krem) dipisah lewat bentuk, bukan warna | Crop 100% tepi dan batas kain di latar hijau |
| I10 | GSAP power1/2/3 = pangkat 2/3/4 (power2 = kubik), bukan kuadrat | Cocokkan kecepatan antar-segmen dengan pangkat yang benar | — |

## J. Proyek "asisten AI AI token" / tutorial produk pihak ketiga (2026-11-27, v1 dan v2 ditolak, v3 terkirim)
| # | Kesalahan / temuan | Aturan | Verifikasi |
|---|---|---|---|
| J1 | v1 meniru satu referensi dan elemen saling tumpang tindih; v2 memakai palet kampus, bukan asisten AI | Palet dan aset diambil dari brand resmi produk yang dibahas (press kit/newsroom), warnanya diukur dari aset asli. asisten AI aslinya terang, bukan gelap. Catat lisensi di CREDITS.md | Sampel warna dari aset resmi, bandingkan dengan sheet |
| J2 | Zona aman TikTok/IG dipatuhi kaku: frame kosong | Zona longgar: hindari hanya kolom tombol kanan dan strip caption; isi y 220-1440 | Sheet: tidak ada separuh frame kosong tanpa alasan |
| J3 | Semua adegan memakai satu pola kartu, tanpa 3D, tanpa aset luar | Tiap adegan: dunia, kamera, dan tata letak beda; CSS 3D di sebagian besar; aset luar resmi >=4 | Baca semua sheet scan_frames |
| J4 | layout_audit mengukur font cadangan (CORS, origin null) | Embed font base64 di index.html | Lebar teks audit = lebar render |
| J5 | Selector `.scene .dk .x` tidak kena karena kelas tema ada di elemen yang sama dengan kelas scene; sorotan pucat di atas teks putih | Tulis `.scene.dk .x` | Snapshot adegan gelap |
| J6 | Chip/pill berlatar terlihat kosong sebelum teksnya masuk | Fade chip bersama teks pertamanya | Sheet di detik sebelum teks masuk |
| J7 | layout_audit OUT/T-B tidak paham clip/overflow; teks tersembunyi dihitung tumpang tindih | Beri jarak antar elemen; dekorasi `data-qc-ignore` (hlb, svg cincin, ornamen) | `layout_audit` 0 error |

## K. Proyek "Nyesel telat daftar kampus" / gelap HUD + flat-lay kertas, S12 (2026-11-28, v1 terkirim)
| # | Salah | Benar | Cek |
|---|---|---|---|
| K1 | `WT()` mencocokkan kata dengan tanda baca dibuang: `.kampus` cocok ke "kampus," di 2,28 dtk, URL terketik di detik salah | Cocokkan teks persis dulu, baru fallback tanpa tanda baca; pakai `nth` untuk kata kembar (baru, dan, tidak, atau, daftar) | Snapshot di tiap detik kata kunci |
| K2 | Huruf diketik dengan `&nbsp;` tidak bisa wrap, teks meluber ke halaman sebelah | Spasi biasa + `white-space:pre-wrap` pada wadah; bar URL diukur PIL ke lebar dalam bar | `npm run check` text_occluded 0 |
| K3 | Kamera CSS 3D (rotateY) + zoom 1.1 mendorong kartu tepi keluar frame | Kamera papan cukup rotateX kecil dan zoom ≤1.04; zoom keluar adegan diganti kilatan | layout_audit OUT 0 |
| K4 | Papan fakta kosong 3 dtk menunggu kata kunci | Kartu kosong + pin muncul lebih awal, isi (`.fcin`) muncul tepat di kata VO | Sheet 1 dtk, cari detik hampir kosong |
| K5 | Stempel biru di atas kayu navy tak terbaca; kata pertama blur di frame 0 | Stempel berlatar kertas; kata `now` tanpa blur-in | Sheet frame 0 dan zoom 100% |
| K6 | Posisi tombol di screenshot HP ditebak | Hitung dari piksel asli (tombol y 610–730 dari 1864, skala lebar layar) | Snapshot saat kursor mengetuk |
Render 10 mnt untuk 39 dtk (software GL, 28 mover motion blur). `nohup` di foreground dibunuh saat shell induk keluar ("render_cancelled_parent_exited"): pakai `run_in_background` tool dengan timeout 7200000.


## L. Proyek "asisten AI layak dijajal" / editorial patung + navy glow, S13 (2026-11-29, v1 final, Afiq: "keren style nya")
| # | Salah | Benar | Cek |
|---|---|---|---|
| L1 | Teks gradien (`background-clip:text`) tak terlihat bila kelasnya di wadah yang anak-anaknya di-transform (mask rise) | Kelas gradien di span DALAM mask, bukan di wadah luarnya | Snapshot di detik teks gradien mendarat |
| L2 | Kartu satu adegan tak muncul: CSS adegan tidak dimasukkan (`scene(..., extra_css=css)` lupa) | Tiap adegan yang punya CSS sendiri lulus `extra_css` ke `scene()`; cek elemen berkelas khusus tampil | Baca sheet scan_frames per adegan |
| L3 | Ketik per huruf (`inline-block` per karakter) patah di tengah kata | Bungkus huruf per kata dalam span `white-space:nowrap`, plus `word-spacing` supaya audit tidak salah lapor jarak <8 px | Snapshot baris panjang |
| L4 | Angka klaim kuota ("23 slot") dari naskah tanpa bukti | Sembunyikan di layar (tulis "terbatas") sampai screenshot masuk; generator membaca keberadaan file bukti (`SLOT_PROOF`), potongan bukti ditampilkan di samping angka | FACTS.md berisi file bukti + kutipan |
| L5 | Tween `left/width` dan kamera yang ekor tween-nya melewati exit gagal `check` (`gsap_non_transform_motion`, `gsap_tween_tail`) | Pakai `scaleX`/`x`; durasi kamera = durasi adegan − 0,5 | `npx hyperframes check` 0 error |
| L6 | Cacat final: kartu chat kosong 12–13 dtk menunggu gelembung pertama | Kartu masuk bersama gelembung pertama, atau isi titik "mengetik" sejak kartu muncul (lihat J6, K4) | Sheet 1 dtk: tidak ada wadah kosong >0,5 dtk |
| L7 | Cacat final: CTA 63,5–64,6 dtk layar gelap, label "KUOTANYA" diketik sendirian ±1 dtk sebelum angka | Setelah hard cut, payoff (angka) mendarat ≤0,3 dtk; label pendamping tampil utuh atau diketik ≤0,4 dtk | Sheet 20 fps di cut terakhir |
| L8 | Cacat final: transisi layar penuh (7, 22, 26 dtk) meninggalkan seretan motion blur | Wipe/whip layar penuh diberi `data-motion-blur="off"` atau durasi ≥0,35 dtk; blur hanya untuk objek bergerak | Cut sheet qc.py tiap transisi |
| L9 | Cacat final: teks screenshot di mockup HP (42–46 dtk) terlalu kecil dibaca | Mockup HP ≤450 px lebar tidak boleh membawa informasi: tambah potongan zoom baris kunci (callout) | Uji 360 px: teks kunci ≥28 px |
| L10 | Cacat final: chrome vertikal kanan ("CATATAN · RUANG EKSPERIMEN") jatuh di kolom tombol Reels | Chrome vertikal hanya di kiri, atau kanan di x ≤980 | qc.py "right strip" kosong kecuali mockup |
| L11 | Kata VO ambigu ("Ibarat" vs "Di Barat" kata Whisper) ditanyakan setelah render dan tak terjawab sampai final | Kata yang transkripnya beda dari naskah ditanyakan di ronde Q&A atau saat kirim VO tighten, sebelum render | Bandingkan transcript.json vs naskah sebelum build |
Render 77 mnt untuk 68,5 dtk (269 mover motion blur, 12 adegan); final 71,5 MB (>50 MB: Telegram lewat `send_telegram.sh` 2-pass → 44 MB).

## M. Proyek "asisten AI VM vs VPS" / gabungan R1 tipografi gelap + R2 kolase kertas (2026-11-29, v1 disetujui tanpa revisi)
| # | Salah | Benar | Cek |
|---|---|---|---|
| M1 | VO + referensi sudah masuk, aku berhenti tanya "lanjut?"; Afiq menunggu ±1 jam tanpa hasil | Bahan lengkap = bangun langsung, kirim progres (sheet ke Telegram), tanya hanya yang memblokir (feedback-jangan-berhenti-produksi) | Tiap ≤15 mnt ada keluaran baru ke Afiq |
| M2 | L1 terulang: helper `BIG` disalin dari proyek lama tanpa perbaikan L1, teks gradien hilang lagi | Saat menyalin helper dari proyek lain, baca tabel lessons proyek itu dulu dan terapkan perbaikannya ke helper | Snapshot pertama tiap teks `grad` |
| M3 | SPEC.md, `assets/sources.json`, STYLE.md (root) baru ditulis setelah gate GAGAL di akhir | Tulis ketiganya saat scaffold, sebelum kode; sources.json diisi tiap unduh aset | `prerender_gate.sh` bagian 0 dan 3 hijau sebelum snapshot pertama |
| M4 | Strip panel digeser (pan) meninggalkan panel+label di luar frame: 15 error OUT | Bungkus panel+label dalam satu grup; grup tampil hanya saat di dalam frame (`autoAlpha` setelah pan mendarat, pudar saat pan keluar) | layout_audit 0 OUT |
| M5 | Cacat final: panel "cloud" hanya tampil ±0,4 dtk karena pan dikunci ke daftar VO yang cepat | Daftar VO cepat (≤1 dtk per item) jangan dipan satu-satu: tampilkan semua item berdampingan dan sorot bergantian | Tiap panel tampil ≥0,8 dtk di sheet 1 dtk |
| M6 | Cacat final: odometer 1.000.000.000 (23 dtk) dan kartu Jolly (64 dtk) masuk strip kanan | Angka lebar dibatasi x ≤980 (ukur lebar ink), stiker CTA di x ≤940 | qc.py PROBE 2 kosong |
| M7 | Estimasi render 40 mnt, nyatanya 14 mnt (66 dtk, 159 mover, 10 adegan) | Estimasi dari jumlah mover: ±160 mover ≈ 14 mnt, ±270 mover ≈ 77 mnt (L) | Catat waktu render tiap proyek di sini |
SendUserFile gagal di sesi tanpa thread project → progres dan final lewat `tg_send.sh`.

## N. Pelajaran lintas-gaya dari "asisten AI x aplikasi VPN Tokyo" (2026-11-29, v1 terkirim, Afiq: "banyak posisi elemen kurang presisi"; berlaku untuk SEMUA video, bukan gaya itu saja)
| # | Salah | Benar | Cek |
|---|---|---|---|
| N1 | Posisi elemen ditebak dalam px (chip label tidak sejajar bulatan yang dilabeli, lencana "GRATIS" menimpa pil toko, cincin sorot meleset dari baris target, lencana bookmark menggantung di tepi bulatan, hanko/pil menempel acak di bulatan latar) | Elemen yang berpasangan diposisikan dari rect objek tetangganya (probe Playwright `getBoundingClientRect`), bukan angka tebakan; pakai satu margin kiri dan satu sumbu tengah per adegan; sorot/cincin dihitung dari koordinat nyata di screenshot sumber | Di frame sorot, cincin tepat melingkupi baris; sejajar tepi/tengah diukur, bukan dipandang |
| N2 | Elemen muncul tanpa peran di detik itu (hanko dan pil status tetap tampil setelah langkahnya lewat, stempel menumpang di foto, pin menimpa chip) | Tiap elemen masuk pada kata VO-nya dan keluar sesudahnya, atau jadi bagian grup tata letak; tumpang tindih sengaja ditulis di SPEC.md | Sheet 1 dtk: tiap elemen punya alasan di detik itu |
| N3 | Partikel dekoratif (kelopak, konfeti) berupa bentuk polos dan jatuh di atas teks utama, menutupi huruf | Partikel dibuat dari bentuk yang dikenali, z-index di bawah teks, jalurnya menghindari blok judul | Sheet 1 dtk: tidak ada partikel menimpa teks |
| N4 | Ornamen latar opacity 6-10% terpotong tepi terbaca sebagai noda; foto bulat terpotong tepi frame dan tertutup kartu terlihat kotor | Ornamen yang mau dikenali: kontras ≥20% dan utuh di dalam frame; elemen yang tertutup objek lain dipindah atau dihapus | Squint test: ornamen terbaca sebagai bentuk |
| N5 | Penutup menampilkan kode ubin sebagian (dua dari enam) saat VO sudah menyebutnya, sisanya muncul belakangan dan buram bergerak | Elemen payoff muncul utuh pada kata VO-nya (stempel berurutan ≤0,5 dtk total) dan dihold ≥2 dtk | Sheet 20 fps di jendela kata itu |
| N6 | Peran aset foto tidak direncanakan: palet tema isi dibuat dominan padahal brand yang dibahas, foto jadi kartu album, lalu SEMUA adegan jadi latar beropacity | Brand yang dibahas = warna dominan, tema isi = aksen kecil. Satu foto satu peran (latar penuh di 1-2 adegan, di dalam bentuk di 1, sisanya ornamen buatan), dipilih per adegan di SPEC.md sebelum kode | SPEC.md: tidak ada dua adegan berurutan dengan peran foto sama |
| N7 | `audit 0 error` + gerbang lolos dipakai sebagai bukti bagus; audit tidak mengukur kesejajaran, kejelasan ornamen, atau partikel di atas teks | Setelah audit hijau, lembar thumbnail 6 frame dari MASTER yang di-decode dinilai terhadap N1-N5 sebelum kirim | Lembar thumbnail dilihat |
| N8 | Patch regex `count=1` menghapus latar adegan yang salah karena pola muncul dua kali; ketahuan hanya karena sheet dibaca | Patch gen.py per adegan dengan jangkar unik, assert jumlah kecocokan = 1 dan cetak adegan yang tersentuh | Diff gen.py; sheet adegan tersentuh |
| N9 | `pkill -f "hyperframes render"` ikut membunuh shell yang perintahnya memuat kata itu (exit 144), patch di perintah yang sama tidak jalan | Matikan render lewat PID dari `pgrep -af` atau TaskStop | Cek patch terterap sebelum render |
| N10 | Render panjang dimulai sebelum Afiq melihat arah palet/foto; satu ronde terbuang | Video tema campuran: kirim 1 sheet statis 3 frame (hook, isi, CTA) ke Telegram sebelum render panjang | Sheet statis terkirim |
Catatan: ruang kosong di bawah frame (±y>1440) WAJAR, itu zona aman sosmed; jangan dipaksa diisi. Render 15 mnt untuk 50 dtk (1 worker, motion blur). Afiq tidak meminta render ulang; cacat N1-N5 tetap di versi terkirim.

## O. Proyek "produk camilan skit" / talking head skit UGC + MG produk, S15 (2026-12-01, v1 dirender)
Aturan talking head yang belum ada sebelumnya. Afiq belum yakin aku bisa talking head; ini set dasarnya.
| # | Salah | Benar | Cek |
|---|---|---|---|
| O1 | `tl.fromTo(el, {autoAlpha:1}, {autoAlpha:0}, 14.2)` untuk flash putih: fromTo me-render nilai `from` SAAT DIBANGUN, jadi 0–14 dtk tertutup putih total (check tetap ok=True) | Setiap fromTo yang `from`-nya membuat elemen terlihat diberi `immediateRender:false`; tujuan fromTo untuk elemen yang awalnya tersembunyi wajib memuat `autoAlpha:1` (error `gsap_cold_seek_hidden_fromto_missing_reveal`) | Snapshot di detik awal dan tengah, bukan cuma di momen yang diedit |
| O2 | Dunia latar orbit (harus di BELAKANG footage) ditaruh di dalam lapisan overlay ber-z-index: z-index anak tidak bisa keluar dari stacking context induknya | Lapisan di belakang `#cam` ditulis sebagai saudara sebelum `#cam` (daftar `BACK` di generator), bukan di dalam `.ov` | Frame orbit: footage di dalam lingkaran, cincin dan node di sekelilingnya |
| O3 | Lingkaran iris dan kartu split diletakkan dengan angka tebakan; pertama kali lingkaran berisi dinding, orangnya di tepi | Sebelum menaruh iris/split/caption, ambil frame footage tiap ±0,7 dtk dengan `drawgrid` (27×48 px = 1/40 frame) dan ukur posisi wajah/aksi; split = kartu di area kosong (plafon/dinding), bukan menggeser kamera | Lembar frame bergrid di build/peek |
| O4 | Teks script "lagi serius nugas" ditaruh di potongan orang yang baru masuk pintu | Teks narasi tanpa VO harus cocok dengan isi potongan itu; lihat frame potongan dulu | Sheet 1 dtk: teks cocok dengan gambar |
| O5 | Kata kunci di atas bilah merah dilaporkan `layout_audit` sebagai tabrakan teks vs kotak (7 error) | Bilah latar kata kunci diberi `data-qc-ignore` (bilah = latar teks, sengaja); gambar di dalam kartu berlabel juga | Audit 0 error tanpa mematikan langkah |
| O6 | `layout_audit` gagal `page.goto: Timeout 30000ms` di footage 45 dtk (`networkidle` tidak pernah tercapai saat video streaming); percobaan pertama bersamaan dengan restart container (penyebab restart belum pasti) | `layout_audit.mjs` kini `waitUntil:'load', timeout:120000` (diubah 2026-12-01). Jangan jalankan audit bersamaan dengan proses Chrome lain | `183 sampel ... 0 error` |
| O7 | Kalimat Whisper ragu (p<0,7: "Stop/Stok", "kos kamu", "baik/balik lagi") | Teks layar hanya bagian yang pasti ("CEMILAN WAJIB", "FOKUS"); kalimat hook dan kata ambigu ditanyakan ke Afiq di Q&A; catat di FACTS.md | FACTS.md baris "Tidak ditampilkan" |
| O8 | Grid lantai `rotateX` di dunia 3D tampak seperti langit-langit | Grid kertas datar di latar + pudar radial; kedalaman dari objek melayang (z + rotationY), bukan lantai miring | Frame adegan krem |
| O9 | Footage iPhone ber-tag HLG/BT.2020 (meski 8-bit h264) memicu "HDR auto-promotion" → jalur "HDR layered composite": SEMUA overlay DOM hilang dan motion blur mati; render 49 mnt terbuang, snapshot/check/gate tetap lolos karena memakai browser biasa | Sebelum render, `ffprobe -show_entries stream=color_transfer`: `arib-std-b67`/`smpte2084` → tonemap ke BT.709 (`zscale=t=linear:npl=203,…,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv`, hable paling natural, mobius terlalu terang) dan render pakai `--sdr`; uji dulu render 2 dtk `--start/--end` | `render.log` tanpa "HDR auto-promotion", ada `[motion-blur] on`; frame render pendek berisi overlay |
Pola dasar talking head (S15): caption dada y 1110–1390 di x 96; punch-in kamera pada kata kunci (≤1,15 untuk 720p), drift pelan di antaranya, whip-blur di tiap pindah dunia; cutaway penuh hanya saat dialog sepi atau kalimat daftar (pilih rasa); kemasan resmi jadi objek berantai (node → kartu → kipas penutup).

## P. Proyek "RPL kampus talking head" / gaya kata-mengitari kata mengitari, S16 (2026-12-03, v3 disetujui: "oke dah bagus")
| # | Salah | Benar | Cek |
|---|---|---|---|
| P1 | v1: konten pendaftaran maba diisi foto wisuda/toga ("foto wisuda mulu, cari yg pake almet") | Konten pendaftaran/maba = foto almamater (jaket kuning) dari `asset-library/foto/foto-resmi`; wisuda hanya untuk konten kelulusan | ASET_VALID.md menyebut almamater, nol foto toga |
| P2 | v1 "masih kurang mirip style referensi": beberapa blok teks template + kartu kertas infografik di footage mentah | Gaya kata-mengitari = hampir tiap kata ucapan tampil per kata mengitari badan (3 rupa), kata raksasa kondensed bergradasi di BELAKANG orang (matte di atas), dunia pengganti (LED, hitam + kartu foto, putih + garis lengkung), tanpa kertas | Sheet hasil dibandingkan berdampingan dengan sheet 1 fps referensi sebelum render |
| P3 | v2: seluruh footage digelapkan + diblur ("gak wajib semua pake latar gelap") | Latar bersih (grade saja) jadi default; versi gelap+blur di wrapper terpisah, opacity naik HANYA di 0–2 dtk + momen penekanan (kata raksasa, DITUTUP, logo), turun lagi sesudahnya | Snapshot di sela momen: footage tampil normal |
| P4 | v2: 3 ubin potongan wajah di atas kepala (11 dtk) | Ubin di atas kepala = ikon/ilustrasi yang relevan narasi (topi wisuda dicoret, jam, kalender-x) | Frame 11,7 dtk |
| P5 | v2: end card menutup gestur tangan "kampus" presenter di akhir footage | Gestur/aksi penutup presenter tampil utuh, lalu jadi transisi ke CTA (zoom ke tangan → flash → end card). Gestur kebalik ("TU") dijadikan lelucon: raksasa "TU" → "eh, KEBALIK!" → huruf bertukar jadi "kampus" | Tonton 2 dtk terakhir footage |
| P6 | Id elemen bentrok (`#s5-url` dipakai giant DAN teks URL ketik): `textContent` URL mendarat di huruf raksasa, kotak URL kosong; lint tidak menangkap | Id unik per elemen; grep `id="X"` = 1 setelah generate | `grep -c 'id="…"' index.html` |
| P7 | Ikon Lucide di folder aset sudah diwarnai `#FFFFFF`, `replace('currentColor')` tidak berpengaruh → ikon putih di kartu putih | Warnai ulang dengan mengganti `#FFFFFF` juga, atau ambil ulang lewat `icon.mjs` dengan warna tujuan | Crop frame kartu ikon |
| P8 | Pinggiran matte gelap/bernoda terlihat di dunia putih | Untuk potongan di latar terang: klip matte terpisah dengan alpha di-erosi 2× + gblur 1,3 (ffmpeg `alphaextract,erosion,erosion,gblur` → `alphamerge`), dipasang hanya di rentang dunia putih; sisa noda kecil tetap ada (cacat yang diketahui) | Frame dunia putih di 2 titik |
Render: 50,7 dtk 1080×1920 dengan 3 video (latar bersih, latar gelap, matte VP9 alpha) = 64 mnt; 48,5 dtk = 57 mnt.

## Q. Proyek "lagu band (lirik)" / riot anarki surreal 4:3, S17 (2026-12-03, v1 dikoreksi: kamera kurang dinamis; v2 dikoreksi: belum 3D, tanpa blur; v3 kamera 3D + blur sub-frame DISETUJUI Afiq: "udah bagus menurutku")
| # | Salah | Benar | Cek |
|---|---|---|---|
| Q1 | Pra-state (`autoAlpha:0`, posisi awal) ditulis dengan `gsap.set(...)` di luar timeline: preview dan seek berurutan tampak benar, tapi worker yang cold-seek ke tengah memulihkan DOM tulisan lalu menjalankan timeline dari situ, jadi elemen yang belum waktunya masuk bisa tampil | Semua pra-state ditulis `tl.set(el, {...}, 0)` di dalam timeline (24 panggilan diganti); `fromTo` dengan `immediateRender:false` juga butuh `tl.set` tersembunyi eksplisit | Probe Playwright seek dingin ke detik sebelum entrance: elemen `opacity 0` |
| Q2 | Afiq minta video mulai dari lirik tengah ("mulai dari kata 'kita terus berlari sampai mampus'"); menggeser semua waktu di generator = puluhan angka diubah dan rawan meleset | Timeline dalam tetap memakai detik lagu; root `main = gsap.timeline({paused:true}); main.add(tl.tweenFromTo(OFF, TOTAL, {ease:"none"}), 0)`, root `data-duration = TOTAL-OFF`, `data-start` video dikurangi OFF, audio dipotong dari OFF dengan fade-in 20 ms (`lagu_kita.wav`) | Snapshot root 0 dtk = frame lagu OFF; vokal masuk ±0,14 dtk |
| Q3 | `scan_frames.sh` memaksa sel 360×640: video 4:3 jadi gepeng di sheet, dan satu sheet lama sempat menampilkan "melankolia" 1 dtk terlalu awal yang tidak terulang di probe maupun snapshot ulang (penyebab pasti tidak diketahui; dugaan sheet basi) | Sel kini ikut rasio frame (portrait 360 lebar, landscape 480 lebar; diperbaiki 2026-12-03). Temuan sheet yang mencurigakan dikonfirmasi dulu dengan snapshot `--at` halus atau probe seek sebelum ditambal | Sheet 4:3 tidak gepeng; temuan terulang di 2 alat |
| Q4 | Plate AI ditunda karena PC Flow offline | Begitu Afiq membuka Flow: `flow_create_project` → `flow_generate_image` (Nano Banana 2.1, rasio 4:3) → `flow_download_latest`, upscale + unsharp ringan, catat di CREDITS/ASET_VALID sebagai AI, orang dari belakang tanpa wajah | Plate tampil di adegan akhir, kredit Flow 0 |
| Q5 | v1 ditolak "pergerakan kamera gak dinamis, sangat berbanding terbalik" dengan referensi: tiap adegan hanya push pelan (skala 1,0→1,12), referensi terus bergerak. Energi gerak terukur: referensi median 28, v1 9 | Kamera per adegan ditulis sebagai rantai keyframe `CAM(sel, [[t, dur, props, ease]])`: buka dekat + miring (skala 1,4–1,7, rotasi ±10°, rotationY ±12–18), tarik mundur mengikuti kata, whip 0,25 dtk antarbaris, sentak power4 0,14 dtk di kata teriakan, push di kata kunci, rack focus (`filter: blur` di root adegan) saat masuk; handheld seeded `SHAKE` lewat `xPercent/yPercent` (tidak bertabrakan dengan x/y kamera) + guncangan di potongan; emoji raksasa blur di latar depan. Hitung posisi lirik aktif di skala puncak (`asal + (X−asal)×skala + x`) supaya kata yang sedang dinyanyikan tidak terpotong | `scripts/ref_match.py` sebelum render (Q7; `motion_energy.py` lama memberi v2 0,75× = tampak cukup, padahal laju kamera 0,36× dan ditolak); `layout_audit` 0 error; lembar 4 fps dibandingkan dengan lembar referensi |
| Q6 | v2 masih "kurang dinamis dan belum ada motion blur": kamera 2D menggeser satu bidang datar, tanpa lapis depan/belakang; blur bawaan HF tidak menyentuh panggung 3D (fungsi `Ire` di runtime 0.10.10 melewati mover di bawah `preserve-3d`/`perspective`/`matrix3d`, sama dengan I1) | Panggung 3D sungguhan: `.scene{perspective:P}` > `.cam{transform-style:preserve-3d}` (kamera = x/y/z/rotationX/Y/rotation) > lapis `.L` dengan `z` + skala kompensasi `(P−z)/P`, jadi frame diam sama dengan desain 2D. Tiap adegan: latar −420..−600, isi −170..+330, partikel +260..+460 (blur kecil), latar depan +560..+620 (blur 9–12 px, lewat dekat lensa). Lirik yang harus terbaca ditaruh DI DEPAN jeruji/lapis penghalang. Root `data-motion-blur="off"`; blur = akumulasi sub-frame dari `hyperframes snapshot` (deterministik): `build/snaprender_mb.py base→plan→sub→encode` (sekarang umum di `scripts/`, cara pakai `references/camera-3d.md`), N per frame dari pergeseran terukur (phase correlation blok 3×3, persentil 80), shutter 180°, celah ≤6 px, N 2–16. `minterpolate` ffmpeg terlalu lambat (>2 mnt per 1 dtk) | Uji 24 frame dulu (`RANGE=40:64 MB_DIR=/tmp/...`): 23/24 frame ber-blur, N=10 halus, N=5 tepi ganda samar; `layout_audit` 0 error; frame diam v3 = desain v2. Biaya terukur v3 (21 dtk, 1440×1080): `base` 39 mnt (509 frame), `sub` 94 mnt (364 frame ber-blur, 1157 sub-frame), master 31 MB, final 30,6 MB tanpa grain |
| Q7 | Kemiripan dengan referensi dinilai dari mata atas sheet + energi global; v1 dan v2 lolos mataku, keduanya ditolak "kurang dinamis" | Referensi video = tiru terukur (`references/ref-match.md`): `camera_path.py` mengukur jalur kamera referensi (v3 dibangun sebelum alat ini ada), `ref_match.py` atas pratinjau frame base (`snaprender_mb.py preview`) dengan `--ours-cuts` sebelum pass mahal. proyek lirik: v2 laju 0,36×, v3 0,54× dan zoom 0,55× (ref tarik mundur 3× dari close-up ekstrem dalam satu shot), cut di beat 25% vs ref 71% (cut ditaruh di batas baris lirik; aturan baru craft §7) | `build/qc/ref_match*/ref_match.md` VONIS LOLOS, atau keputusan Afiq di BRIEF.md |
Pola dasar riot surreal (S17): papan hijau bergaris → kolase polaroid di arang → jendela OS palsu → krem berlingkar emoji → plate AI gelap berjeruji; kata lirik pop per kata dengan emoji ikut, leak pelangi + prisma di tiap ganti dunia, footer kecil bertinta yang berganti warna per dunia.
Render: 21,2 dtk 1440×1080 24 fps `looks` + motion blur (46 mover, 4 video) = 20 mnt (29,8 MB master, 35,8 MB final berbutir).
Render v2 (kamera dinamis): 21,2 dtk = 16,5 mnt (31,4 MB master, 44,4 MB final berbutir: gerak lebih banyak = berkas lebih besar, mendekati batas Telegram 50 MB).

## R. Kit S18 lyric UI dari 2 referensi TikTok lirik (2026-12-04, ronde 1 ditolak: "kok gak sesuai 2 lirik itu, kamu pake vision kurang ketat jarak frame nya")
| # | Salah | Benar | Cek |
|---|---|---|---|
| R1 | Ronde 1 membedah referensi dari sheet 1 fps + 3 fps. Akibatnya grammar cepat salah dibaca: pil dibuat ekstrusi 3D tebal (aslinya kapsul datar), dinding kata zoom 1 s (aslinya 2,3 s), step-and-repeat 1→8 kolom (aslinya 3→20 dengan foto berganti tiap langkah), dan adegan B (chat, lock screen, kartu viewer, scrapbook, medan piksel) hampir tidak tertangkap | `ref_study.sh` sekarang membuat sheet 12 fps berlabel waktu + tiap frame 0,3 s di sekitar tiap potongan; STYLE.md menulis detik terukur per adegan | Tiap angka di STYLE.md menunjuk frame bernomor; kit dibandingkan per adegan dengan sheet 12 fps sebelum render |
| R2 | Kit 9:16 dipakai ulang di kanvas lanskap (hero README 1600×800): ukuran dari W membuat maskot lebih tinggi dari frame, kartu menutup medan piksel, teks penutup terlalu kecil | Ukuran adegan dari sisi pendek (`min(W, H)`), font dibatasi tinggi frame | Snapshot tiap adegan di ukuran kanvas tujuan sebelum render |
| R3 | Galeri README memakai foto yang sama di beberapa kit (jam, koin, halftone, meja); Afiq: "ada aset atau gambar yg redundant, aku gak mau" | Tiap kit punya `assets/demo/sNN/` sendiri (CC0 Unsplash via Commons, tekstur ambientCG), dicatat di CREDITS.md | `grep` path aset di semua kit: tidak ada path yang muncul di dua kit |
| R4 | Demo terlihat "cuma 2D"; Afiq minta 2D:3D 50:50. Injeksi 3D pertama memotong teks di tepi: panggung memakai placeholder luar sebagai root, dan wadah teks penuh ikut di-overscan sebagai latar | `_base.DEPTH`: turun ke wadah adegan, lapisan penuh bertek = konten (skala 1x), adegan pertama tiap kit 2D lalu bergantian | Snapshot A/B (`DEPTH['mode']='off'` vs bawaan) di detik yang sama; teks harus utuh di keduanya; hitung `preserve-3d` per komposisi |
