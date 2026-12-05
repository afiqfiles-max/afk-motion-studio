# Copy untuk video: motion graphic, voice over, dan talking head

Pelengkap `bahasa-indonesia-alami.md` (cara menulis kalimat Indonesia) dan `funnel-dan-lintas-segmen.md` (apa yang ditulis untuk tahap apa). File ini mengatur hal yang hanya ada di video: naskah yang **diucapkan**, teks di layar yang **dibaca**, dan keduanya harus jatuh di detik yang tepat. Dipakai untuk semua segmen (kampus klien, klien freelance, konten pribadi) dan semua jenis video: motion graphic dengan VO, talking head, campuran keduanya.

Contoh di sini adalah bentuk. Angka, nama, dan klaim di dalamnya wajib diganti dengan data asli klien.

## 0. Aturan dasar

1. **Tulis untuk telinga, lalu cek untuk mata.** Naskah video bukan artikel yang dibacakan. Telinga tidak bisa membaca ulang, jadi kalimat harus selesai dalam satu napas dan satu gagasan.
2. **VO dan layar membawa hal yang berbeda.** VO membawa kalimat utuh. Layar membawa kata kunci, angka, nama, atau label yang tidak mungkin dipahami lewat telinga saja. Layar yang menyalin VO kata demi kata membuat penonton membaca dan mendengar hal yang sama, dan salah satunya terbuang.
3. **Pembicaranya menentukan kosakata.** Naskah talking head ditulis dalam mulut orang yang akan bicara, bukan dalam gaya penulis. Untuk klien yang tampil sendiri, rekam satu menit ia bicara spontan, lalu pakai kata-katanya.
4. **Register dan pola bahasa tetap mengikuti panduan bahasa.** Linter tetap dijalankan pada teks (VO dan teks layar dijadikan satu file). Sebagian aturan tulis tidak berlaku di lisan (lihat §1), dan sebagian temuan linter di naskah lisan memang disengaja; putuskan manual.

## 1. Bahasa lisan versus bahasa tulis

| Hal | Di tulisan | Di naskah yang diucapkan |
|---|---|---|
| Panjang kalimat | Boleh panjang bila rapi | Usahakan ≤ 12-15 kata, satu napas. Lebih dari itu pecah. |
| Letak informasi penting | Di mana saja | Di **akhir** kalimat. Telinga mengingat kata terakhir; kata kunci di tengah anak kalimat hilang. |
| Pengulangan | Dianggap boros | Boleh untuk kata kunci, karena penonton tidak bisa membaca ulang. Jangan lebih dari tiga kali. |
| Penghubung | "oleh karena itu", "selain itu" | "Nah", "jadi", "terus", "soalnya", sesuai register [S: ujaran Kok Bisa, Raymond Chin; korpus 2026-11-25]. Jangan di tiap kalimat. |
| Anak kalimat | Bisa bertingkat | Satu klausa utama per kalimat. Anak kalimat yang disisipkan di tengah membuat pendengar kehilangan subjek. |
| Pertanyaan | Retoris, hati-hati | Boleh bertanya ke penonton bila pertanyaannya persis seperti yang mereka pikirkan. |
| Kata benda bentukan (-an, pe-an) | Lazim | Ganti kata kerja: "kerja jadi lebih cepat", bukan "peningkatan efisiensi pengerjaan". |
| Singkatan dan angka | Boleh disingkat | Tulis cara ucap (§4). |
| Istilah Inggris | Cetak miring atau biasa | Pakai bila memang diucapkan audiens ("deadline", "upload"); ejaan ucapnya harus yang dikenal lidah mereka. |
| Kata yang mirip bunyinya berdampingan | Tidak masalah | Hindari ("sistem siswa", "pesan pesanan"): sulit diucapkan dan memantul di telinga. |

Tetap berlaku di lisan: tidak ada kalke Inggris ("yang mana", "memungkinkan kamu untuk", "melakukan pendaftaran"), tidak ada pembuka kosong, tidak ada statistik karangan, satu register.

## 2. Durasi: kata per detik

Durasi naskah = jumlah kata ÷ kecepatan bicara. Jangan menebak "kira-kira 30 detik".

**Hasil ukur, bukan standar.** Dari enam video kreator Indonesia di korpus riset 2026-11-25 (jumlah kata transkrip bersih ÷ durasi seluruh video, termasuk jeda alami):

| Video | Kata/detik | Kata/menit |
|---|---|---|
| paling lambat | 1,77 | 106 |
| | 2,13 | 128 |
| | 2,22 | 133 |
| | 2,50 | 150 |
| | 2,93 | 176 |
| paling cepat | 3,18 | 191 |

Median sekitar 2,4 kata/detik (±140 kata/menit); rentang 1,8-3,2. Sebagai pembanding, satu studi akademik berbahasa Indonesia mengukur bicara percakapan orang dewasa rata-rata sekitar 104-119 kata/menit (±1,7-2,0 kata/detik) [S: Poltekkes Surakarta, via pencarian 2026-11-25; sekunder, sampel percakapan]. Patokan umum 130-160 kata/menit untuk narasi bahasa Inggris tidak boleh dianggap berlaku untuk bahasa Indonesia tanpa diukur.

Angka kerja awal (hanya untuk menyusun draf, lalu **ukur penutur sebenarnya**):

| Gaya | Kata/detik | 15 dtk | 30 dtk | 60 dtk |
|---|---|---|---|---|
| Pelan, emosional, dramatis | 1,8-2,0 | 27-30 kata | 54-60 | 108-120 |
| Santai, explainer | 2,2-2,5 | 33-38 | 66-75 | 132-150 |
| Padat, Reels cepat | 2,8-3,2 | 42-48 | 84-96 | 168-192 |

Cara mengukur penutur: suruh ia membaca satu paragraf 60-80 kata dengan gaya yang akan dipakai, ukur dengan stopwatch, hitung kata ÷ detik, lalu pakai angka itu (`vo_check.py --rate`). TTS punya lajunya sendiri (sering lebih lambat dengan jeda panjang; lihat `vo_tighten.sh`). Setelah rekaman jadi, hitung ulang dari file, bukan dari perkiraan.

Pemeriksa otomatis: `python3 -I ~/.claude/skill-lib/content-studio-protocol/scripts/vo_check.py naskah.txt --target-sec 30 [--rate 2.3] [--eja]` menghitung kata, perkiraan durasi, kalimat yang kepanjangan, dan token rawan salah ucap; `--eja` mencetak versi ucap.

## 3. Talking head (bicara ke kamera)

- **Hook = kalimat pertama yang keluar dari mulut**, dalam 3 detik pertama. Bentuknya situasi atau pikiran penonton, bukan salam. Bukan "Halo guys, kali ini saya mau bahas...". Contoh bentuk: "Jam sepuluh malam, kamu masih kepikiran S1?" [S: pola Raymond Chin, Kok Bisa; `bahasa-indonesia-alami.md` §4]
- **Satu video, satu gagasan, satu CTA.** Naskah 30 detik yang membahas tiga hal tidak ingat satu pun.
- **Naskah berupa kerangka dan kalimat kunci, bukan hafalan.** Tulis penuh kalimat pembuka, kalimat kunci tiap bagian, dan CTA. Sisanya poin. Orang yang membaca teleprompter dengan suara membaca terdengar kaku; baca keras beberapa kali sampai kalimat sudah jadi milik mulutnya.
- **Tandai napas dan tekanan.** Pakai `/` untuk jeda pendek, `//` untuk jeda panjang, huruf KAPITAL untuk satu kata yang ditekan. Ini penanda kerja, dibuang dari teks layar.
- **Ganti kata yang membuat lidah tersandung.** Baca keras; kata yang ia salahkan dua kali diganti, bukan dilatih.
- **Buang pengisi yang memang tidak berfungsi** ("eee", "anu", "gitu loh" di tiap kalimat) saat edit, tapi pertahankan kata khas pembicara yang membuatnya terdengar seperti orang itu.
- **Ganti tampilan tiap ±3-5 detik** (potongan, zoom, teks, B-roll) agar tidak monoton. Ini praktik editor video, bukan hasil riset kuantitatif; ukur retensi di platform.
- **Mata ke kamera, naskah di bawah lensa** bila memakai teleprompter. Tidak ada teleprompter: poin-poin, bukan paragraf.
- Penutur adalah klien? Tanya satu hal sebelum menulis: "kalau ngomong ke pelanggan langsung, kamu bilang apa?" lalu pakai jawabannya.

## 4. VO untuk motion graphic dan TTS

**Pembagian tugas VO dan layar** (selaras dengan `motion-studio-id/references/copy-id.md`: kinetic 2-4 kata per shot, baris penjelas ≤ 5-7 kata):

| Beat | VO (diucapkan) | Layar (dibaca) | Catatan |
|---|---|---|---|
| Hook | Kalimat situasi utuh | Kata kunci situasinya, 2-4 kata | Teks tampil pada kata kuncinya, bukan di awal kalimat |
| Isi | Satu gagasan per beat | Angka, nama, label yang sulit dicerna telinga | Angka besar tampil bersamaan dengan ucapannya |
| Bukti | Sebut sumber atau kejadiannya | Angka atau kutipan, bersumber | Tanpa sumber, tidak tampil |
| CTA | Satu langkah, cara paling mudah | Kontak resmi atau alamat | Alamat ditampilkan; diucapkan hanya yang mudah (§ di bawah) |

**Sinkron.** Teks muncul pada ketukan kata kuncinya (beat-lock), hilang sebelum beat berikutnya, dan tidak tumpang-tindih. Tahan minimal 5/6 detik per teks (Netflix, Timed Text Style Guide: General Requirements, minimal 5/6 detik dan maksimal 7 detik per peristiwa subtitle; dibaca 2026-11-25 di https://backlothelp.netflix.com/hc/en-us/articles/215758617). Untuk teks pendek kinetic, tahan lebih lama dari itu bila bisa; uji dengan orang yang belum melihat naskahnya.

**Tulis versi ucap untuk TTS (dan juga untuk penutur).** TTS membaca apa yang tertulis. Yang rawan salah, tulis cara ucapnya di naskah suara (bukan di teks layar):

| Tertulis di layar | Tulis di naskah suara |
|---|---|
| Rp189.000 | seratus delapan puluh sembilan ribu rupiah |
| 30% | tiga puluh persen |
| 2.600.000 | dua juta enam ratus ribu |
| 2,6 juta | dua koma enam juta |
| 2027 | dua ribu dua puluh tujuh |
| 3x | tiga kali |
| S1, D3 | es satu, de tiga |
| kampus, PMB, SIA | uji dengar; tulis "u te" atau sebut nama lengkapnya bila TTS salah |
| pmb.kampus.ac.id | tampilkan di layar; ucapkan "alamat lengkapnya ada di layar" atau ejaan yang mudah |
| &, @, / | "dan", "et", "garis miring": biasanya hindari diucapkan |
| Istilah Inggris | ejaan lisan yang diucapkan audiens, uji dengar |

`vo_check.py --eja` melakukan konversi angka, Rp, persen, kali, dan S/D sebagai titik awal. Singkatan huruf dan URL tidak diubah otomatis; putuskan manual.

**Gemini 3.8 TTS (dokumen resmi dibaca 2026-11-26: https://ai.google.dev/gemini-api/docs/speech-generation; format kerja Afiq di AI Studio).** Jangan menebak sintaks.
- Format yang Afiq pakai dan terbukti jalan di AI Studio (contohnya sendiri): ekspresi **bahasa Inggris** dalam `<...>` inline tepat sebelum kalimat, boleh beberapa kata dipisah koma, dan boleh berganti di tengah giliran: `<confident, clear> Kualitasnya bukan main-main. <short pause> <enthusiastic, emphatic> Faktanya, ...`. Tag emosi dalam bahasa Indonesia (`<bingung>`) dan arahan dalam `[ ]` TIDAK dipakai.
- Singkatan dieja per huruf dengan tanda hubung (`U-T`, `B-K-N`, `I-C-D-E`; `BAN-P-T`), angka ditulis dengan kata ("sembilan ribu empat ratus tiga puluh enam"). Bukan "u te" fonetik.
- Dokumen API membedakan: `style` (emosi/laju per giliran, Inggris, pendek) dan tag `<...>` untuk bunyi sesaat (`<breath> <sigh> <laugh> <chuckle> <short pause> <long pause>`). Style panjang ("Director's Notes") membuat suara melayang; pendek saja.
- Penekanan: HURUF KAPITAL pada kata kunci. Kata isian ("hmm", "eh", "...") membuat natural. Maks 2 penutur per permintaan.
- Naskah TTS selalu diawali tiga blok Inggris (format Afiq): **Voice Profile** (umur, gaya, nada per penutur; mis. "Young adult Indonesian male/female, energetic, articulate, modern presenter style"), **Pacing** (kata per menit + durasi target reel; mis. "Fast-paced and dynamic (around 155 words per minute), matching a 60-second social media motion graphic reel"), **Pronunciation Rules** ("Read all text in natural Indonesian accent. Keep hyphenated acronyms like U-T, P-T-N, C-P-N-S crisp and clear per letter in Indonesian phonetic."). Lalu skrip. Hitung kata per menit dari jumlah kata naskah dan durasi target (`vo_check.py`), jangan menyalin angka contoh.
- Contoh jadi: `<proyek asal, tidak dibundel>`.
- Blok Voice Profile/Pacing/Pronunciation, tag `<...>`, dan ejaan U-T HANYA untuk TTS. VO yang direkam orang sungguhan (Afiq, klien, talking head) memakai naskah bersih: tulisan biasa, tanda baca sebagai napas, target durasi, dan catatan jeda/tekanan seperlunya.

**Tanda baca = pengaturan napas TTS.** Koma jeda pendek, titik jeda lebih panjang. Pecah kalimat dengan titik, bukan dengan menambah koma. Tiga titik beruntun tidak dipakai untuk "menggantung"; pakai kalimat pendek.

**Alur kerja.** Tulis VO dan teks layar → linter bahasa (0 KERAS) → `vo_check.py` (durasi, kalimat panjang, token rawan) → versi ucap → TTS atau rekaman → `~/.claude/skills/motion-studio-id/scripts/vo_tighten.sh` (pangkas jeda, atempo ke durasi) → transkripsi hasil (`transcribe.py`) dibandingkan dengan naskah dan teks layar → kunci waktu beat → render. Jangan mengunci beat sebelum audio final.

## 5. Teks layar dan takarir (subtitle)

- **Kata kunci, bukan kalimat.** 2-4 kata per shot (aturan motion-studio-id). Satu gagasan per shot; bila perlu koma, itu dua shot.
- **Huruf besar-kecil biasa untuk lebih dari satu baris.** Semua huruf KAPITAL hanya untuk satu atau dua kata penekanan; baris panjang kapital sulit dibaca.
- **Takarir mengikuti ucapan, dirapikan.** Buang pengisi yang tidak bermakna, pertahankan kata khas penutur. Auto-caption wajib diperiksa manual untuk nama orang, merek, istilah Inggris, dan kata dialek: mesin sering salah, dan salah ejaan terlihat besar di layar.
- **Maksimal dua baris**, patah di batas frasa, bukan di tengah frasa. Satu kata tidak digantung sendirian di baris kedua (praktik umum; ukuran karakter per baris disesuaikan dengan desain, belum ada standar Indonesia yang kuverifikasi).
- **Konsistensi ejaan** sepanjang video: "nggak" atau "enggak" atau "gak" (pilih satu), "udah" atau "sudah" (sesuai register). Linter menandai campuran.
- **Elipsis satu karakter** (…) untuk jeda ≥ 2 detik atau kalimat terpotong; jangan tiga titik berbaris (Netflix Indonesian Timed Text Style Guide, dibaca 2026-11-25: https://backlothelp.netflix.com/hc/en-us/articles/216009727).
- **Jangan menutupi wajah atau area aman platform.** Sisakan area aman atas dan bawah sesuai platform (lihat `motion-studio-id` untuk zona aman).
- **Takarir berbahasa asing** (bila ada): tidak diterjemahkan setengah-setengah; pilih satu bahasa per video.

## 6. Contoh: satu naskah, tiga segmen (bentuk, bukan fakta)

**Talking head 30 detik (kampus/pendidikan).** Penutur kamu-santai, laju 2,3 kata/detik ≈ 70 kata:

| Detik | Ucapan | Layar |
|---|---|---|
| 0-3 | "Jam sepuluh malam, laptop kantor baru ditutup. Kamu masih kepikiran S1?" | "S1 nanti-nanti?" |
| 3-12 | "Banyak yang ngerasa kuliah itu nunggu longgar dulu. Aku ngerti. Kerja, urusan rumah, capek numpuk. Terus S1 geser lagi ke tahun depan. Masalahnya, longgarnya kapan?" | — (wajah, potongan zoom) |
| 12-24 | "Di kampus, kuliahnya ngikut jam kamu. Nggak harus nunggu hidupmu sepi dulu. Materinya bisa dibuka pas istirahat siang." | "Ikut jam kamu" |
| 24-30 | "Syarat dan jadwal terbaru cek di pmb.kampus.ac.id. Bingung? Chat admin kampus klien." | alamat lengkap + kontak resmi |

**Motion graphic dengan VO ±13 detik (kafe).** VO mengucapkan kalimat utuh; layar hanya kata kunci dan label:

| Detik | VO | Layar |
|---|---|---|
| 0-3 | "Pernah kopi susu andalanmu rasanya beda tiap ganti kedai?" | "BEDA TIAP KEDAI?" |
| 3-8 | "Bukan perasaanmu. Biji yang disangrai beda hari, rasanya beda." | "Sangrai: tiap Selasa" |
| 8-11 | "Di sini bijinya selalu baru dari sangrai Selasa." | label hari + tanggal sangrai (bila benar) |
| 11-13 | "Datang pagi, masih hangat." | nama kedai + lokasi |

**Talking head 30 detik (jasa renovasi, penutur pemilik usaha).** Kerangka, bukan hafalan:
- Hook: "Dapur baru jadi, tapi kompornya jauh dari wastafel. Kamu sadar setelah semen kering."
- Isi: tiga hal yang dicek sebelum pasang (kalimat kunci tiap hal, sisanya dari penutur).
- CTA: "Survei lokasi gratis. Chat, sebut ukuran dapurmu." (hanya bila benar)

Pemeriksaan 2026-11-25: ketiga contoh 0 KERAS di linter bahasa; `vo_check.py` menghitung talking head kampus 72 kata (±31 dtk pada 2,3 kata/dtk) dan VO kafe 30 kata (±13 dtk). Teks layar tidak ikut dihitung durasinya. Memindahkan ke segmen lain: ganti situasi dan bukti, pertahankan pembagian VO-layar-beat.

## 7. Gerbang sebelum rekam atau render

- [ ] Satu tahap funnel, satu gagasan, satu CTA (`funnel-dan-lintas-segmen.md`).
- [ ] Linter bahasa 0 KERAS pada VO dan teks layar (satu file per karya, satu register).
- [ ] `vo_check.py`: durasi sesuai target pada laju penutur sebenarnya; tidak ada kalimat > 15 kata yang tidak sengaja; tidak ada token rawan yang belum ditulis cara ucapnya.
- [ ] Layar tidak menyalin VO; angka dan nama yang tampil sudah bersumber (`[NEED]` tidak tersisa).
- [ ] Baca-lantang dengan stopwatch oleh penutur yang akan tampil; kata yang membuat tersandung diganti.
- [ ] Setelah audio final: transkripsi dibandingkan dengan naskah dan teks layar; beat dikunci pada audio itu.
- [ ] Tidak ada kontak, alamat, harga, atau tanggal selain dari sumber resmi klien.

## 8. Sumber dan batas

- Hasil ukur kecepatan bicara: enam video kreator Indonesia di korpus riset (transkrip bersih ÷ durasi seluruh video); termasuk jeda dan segmen non-ucapan, sehingga cenderung lebih rendah dari kecepatan bicara murni. Ukur penutur sebenarnya sebelum dipakai untuk menjadwalkan beat.
- Netflix Timed Text Style Guide: General Requirements dan Indonesian (dibaca 2026-11-25). Batas karakter per baris dan kecepatan baca untuk bahasa Indonesia tidak ditemukan di halaman yang kubaca; jangan mengutip angka dari memori.
- Studi kecepatan bicara dewasa Indonesia (Poltekkes Surakarta): sekunder, dari hasil pencarian; belum dibuka sumber aslinya.
- Praktik editor (ganti tampilan tiap 3-5 detik, tahan teks lebih lama dari 5/6 detik) bukan hasil riset kuantitatif di sini. Ukur retensi di platform klien.
- Aturan hook dan pola bahasa lisan dari korpus Kok Bisa, Raymond Chin, Narasi (lihat `bahasa-indonesia-alami.md` §4 dan §10).
- Hasil uji ucap TTS berbeda antar versi model, jadi dengar sebelum percaya. Format Gemini 3.8 sudah dicocokkan ke dokumentasi resmi (2026-11-26), tapi ejaan fonetik Indonesia belum teruji dengan audio.
