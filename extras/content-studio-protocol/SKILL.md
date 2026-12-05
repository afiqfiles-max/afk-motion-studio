---
name: content-studio-protocol
description: "Gate and process for Afiq's content and copy production: Q&A intake, brief in one sentence, three ideas with one bold recommendation, hook and copy deck, Indonesian anti-slop blacklist, read-aloud test, truth rules, and an honest delivery note. Use before writing captions, Reels/TikTok/Shorts scripts, carousels, taglines, brand voice, ad concepts, WhatsApp closing copy or any marketing text."
---

# content-studio-protocol: gerbang dan proses untuk copy dan konten

Dipakai SEBELUM menulis. Isi domain (brand, hook, funnel, harga) ada di skill sumber di router `creative-content`; baca bagian yang relevan lewat `grep -n '^#'` lalu `sed -n`, jangan seluruh file (beberapa ribuan baris).

**Hukum prioritas:** orisinalitas → kejelasan → bisa diproduksi → praktik terkini. Ide yang terdengar seperti post LinkedIn berarti gagal: dorong lebih jauh. Hemat biaya bukan faktor keputusan kecuali Afiq minta estimasi.

## 0. Gerbang Q&A (untuk produksi nyata)
Satu putaran `AskUserQuestion` (maks 4 pertanyaan per panggilan; tiap pertanyaan beri opsi + rekomendasi). Lewati hanya yang SUDAH dijawab tertulis oleh Afiq. Kalau Afiq bilang "langsung jalan", ambil tafsiran wajar dan **sebut asumsinya di awal balasan**, bukan setelah selesai.
1. **Tujuan & aksi**: orang harus melakukan apa setelah melihat ini (daftar, DM, klik, ingat)?
2. **Audiens**: siapa persisnya, dan rasa sakit/keinginan nyatanya apa? Tidak ada data audiens → katakan terus terang, jangan "studies show…".
3. **Platform & format**: IG Reels / TikTok / YouTube / X / carousel / web / video (motion graphic + VO, talking head, campuran); durasi, rasio, siapa penuturnya. Grammar tiap platform dipertimbangkan eksplisit.
4. **Tone & register**: default **kamu** bila brief diam (klien freelance: brand voice doc/materi klien menang, lalu kompetitor, lalu tanya klien; lihat referensi §2b); lo/gue hanya bila persona brand memang Jakarta-santai; Anda untuk formal/B2B/surat; "Kak" untuk chat jualan WhatsApp. Satu karya = satu register. Dialek Melayu Jambi hanya bila diminta. Tabel lengkap: `references/bahasa-indonesia-alami.md` §2.
5. **Fakta**: angka, tanggal, biaya, kontak sudah final atau harus dicek ke sumber resmi? Jangan hardcode jadwal akademik, harga promo, tanggal.
6. **Aset & larangan**: logo/warna brand resmi, kata/label wajib atau terlarang, foto atau UI nyata yang tersedia.
7. **Tahap funnel**: TOFU (kenal), MOFU (mempertimbangkan), atau BOFU (memutuskan)? Satu karya satu tahap. Aturan dan contoh lintas segmen: `references/funnel-dan-lintas-segmen.md` §1-§2.
8. **Keluaran**: berapa varian, kapan "cukup" (satu ronde revisi?).
Catat jawaban atau default di `BRIEF.md` (atau blok awal balasan) bersama **brief satu kalimat**: tujuan, audiens, platform, tone. Brief kabur → tanya maksimal satu putaran.

## 1. Proses
1. **Riset referensi nyata**: ambil contoh sungguhan dari platform yang dituju (bukan tebakan). Catat apa yang bekerja secara terukur vs dugaanmu. Untuk teks berbahasa Indonesia, kumpulkan juga 5-10 kutipan asli audiens (komentar, ulasan, chat, subtitle video lokal) dan pakai kosakata mereka.
1b. **Tulis langsung dalam bahasa Indonesia.** Jangan menyusun draf Inggris lalu menerjemahkannya; kalau sumbernya Inggris, lakukan transkreasi (ambil maksudnya, tulis ulang dengan struktur Indonesia). Baca `references/bahasa-indonesia-alami.md` (§1 kalke, §4 teknik penulis lokal, §5 per format) sebelum draf pertama.
2. **Tiga arah, satu rekomendasi**: tawarkan 2-3 ide dengan trade-off; rekomendasikan yang paling berani tapi masih layak diproduksi. Uji tiap ide: apakah ini bisa tertukar dengan brand lain? Jika ya, buang.
3. **Hook**: kata/gambar pertama sudah memuat inti (frame 0 / baris pertama), konkret, bukan pertanyaan retoris generik.
4. **Copy deck** (tabel): bagian · teks · tugas kata kunci · CTA. Kinetic/Reels 2-4 kata per shot, baris penjelas maks 5-7 kata, satu ide per shot.
4b. **Diagnosa dulu**: situasi A (kosong/klise), B (suara asli ada: pertahankan), atau C (edit titik: ubah hanya yang diminta). Sebut satu baris beserta buktinya (referensi funnel §5a).
5. **Arc**: kondisi awal (rasa sakit konkret) → belokan (produk/layanan masuk) → hasil nyata → CTA dengan kontak resmi.
5b. **Periksa dengan tujuh sapuan** (jelas, suara, terus kenapa, buktikan, spesifik, rasa, nol risiko) dan tiga pertanyaan per baris (bisa dibayangkan, bisa dibuktikan, tidak bisa ditulis pesaing), lalu uji biarkan (funnel §5b-§5d).
6. **Uji baca-lantang (wajib)**: ucapkan tiap baris seolah mengetik ke teman. Terdengar seperti siaran pers, buku teks, atau Google Translate → tulis ulang.

## 2. Daftar larangan (tempel ke brief; ini "negative prompt" untuk copy)
- **Kata slop**: revolusioner, membuka potensi penuh, di era digital yang serba cepat ini, game-changer, groundbreaking, transformatif, solusi terpadu/all-in-one, mulus/seamless, tingkatkan ke level berikutnya, masa depan telah tiba, memberdayakan, tanpa batas, holistik, tentu saja, dengan senang hati.
- **Terjemahan kaku**: "Memperkenalkan cara baru untuk…", "Apakah Anda lelah dengan…", "Hal tersebut dapat membantu Anda untuk…", "yang mana", "di mana" sebagai penghubung, "memungkinkan kamu untuk", "melakukan pendaftaran", "ini adalah", "sebuah" di tiap frasa, "dalam rangka", "adalah merupakan". Perbaikan: "Capek input data berulang?", bukan "Apakah Anda lelah…". Daftar lengkap + gantinya: referensi §1.
- **Pola retoris AI**: "Bukan sekadar X, tapi Y" berulang, "Ini bukan tentang X. Ini tentang Y.", tiga fragmen dramatis ("Cepat. Mudah. Aman."), tanya-jawab sendiri di tiap paragraf, statistik "90% orang…" tanpa sumber, superlatif tanpa bukti (melanggar EPI).
- **Kata kosong**: stunning, eye-catching, game-changing, "terbaik", "terpercaya" tanpa bukti. Ganti dengan fakta spesifik.
- **Ide generik**: "posting konsisten", "manfaatkan tren", "engage dengan audiens". Ide yang tidak bisa dieksekusi besok pagi = gagal.
- **Klaim tanpa sumber**: angka, testimoni, "terbukti", "studi menunjukkan". Semua klaim, angka, fitur, hashtag harus verbatim dari materi klien atau situs resmi yang ditangkap hari yang sama.
- **Hardcode yang berubah**: tanggal akademik, biaya, kuota, deadline. Arahkan ke halaman resmi ("Cek jadwal di pmb.kampus.ac.id").
- **Slang paksa**: "gaskeun" dan sejenisnya hanya bila brand sudah bicara begitu.
- **Aset brand buatan AI**: logo dan aset brand harus unduhan resmi, warna brand tidak diubah. Poster memakai foto/UI nyata.
- **Pembuka basa-basi** di balasan ke Afiq ("Tentu saja!", "Dengan senang hati").

## 3. Gerbang sebelum serah
- [ ] Brief satu kalimat ada dan semua varian menjawabnya.
- [ ] Tidak ada `[NEED: ...]` tersisa. Bukti yang belum ada ditandai dan dikembalikan ke klien dengan daftar "klaim ditolak + bukti yang membuka" (funnel §3), bukan diisi karangan.
- [ ] Setiap fakta punya sumber (URL + kutipan) di `FACTS.md` atau tabel di balasan; kontak hanya dari kanal resmi, diverifikasi dari HTML situs aslinya.
- [ ] Teks Indonesia: `python3 -I ~/.claude/skill-lib/content-studio-protocol/scripts/id_copy_lint.py draf.txt --register kamu` (ganti register sesuai brief) → **0 KERAS**; tiap CEK dibaca dan diputuskan. Lint lolos ≠ bagus: linter hanya menangkap pola, bukan rasa.
- [ ] Lolos uji baca-lantang: terdengar seperti orang Indonesia ngomong ke audiens itu, bukan terjemahan. Bandingkan satu baris dengan kutipan audiens dari langkah 1.
- [ ] Panjang/format sesuai grammar platform; tidak ada teks yang tidak muat.
- [ ] Ide terbaik bukan ide yang akan dipilih tiap brand lain di kategori ini.

## 4. Catatan serah (tiap kali)
Versi yang sudah jalan lebih dulu (jangan ditahan menunggu sempurna), lalu: asumsi yang kuambil, **daftar cacat/keraguan eksplisit**, fakta yang belum diverifikasi, dan pilihan yang kutolak beserta alasannya. Prompt panjang untuk Flow/Veo dikirim sebagai **PDF workbook berisi murni prompt siap-paste**, riset tidak dicampur ke dalamnya.

## 5. Berhenti
Afiq bilang "cukup", "ini aja dulu", atau "case closed" → berhenti total, tanpa saran tambahan, jangan buka topiknya lagi.

## Sumber tambahan
- `references/bahasa-indonesia-alami.md`: panduan bahasa Indonesia alami untuk copy, konten, artikel, dan naskah (kalke struktur Inggris, register, ejaan, teknik penulis lokal, contoh sebelum→sesudah, sumber riset 2026-11-25). Baca sebelum menulis teks Indonesia apa pun.
- `scripts/id_copy_lint.py`: linter pola terjemahan/AI. Jalankan, jangan dibaca. `--register kamu|lo|anda|kak` menandai campuran sapaan. Exit 1 bila ada KERAS.
- `references/funnel-dan-lintas-segmen.md`: TOFU/MOFU/BOFU untuk copy, pola lintas segmen (kampus, kafe, jasa, SaaS), bukti dan kepercayaan di Indonesia, sumber riset audiens, diagnosa A/B/C, tujuh sapuan, penawaran. Baca bila menulis untuk tahap funnel tertentu atau mengedit draf.
- `references/video-vo-talking-head.md`: copy untuk video (motion graphic + VO, talking head, takarir): bahasa lisan vs tulis, durasi dari kata per detik (hasil ukur), pembagian VO dan layar, versi ucap untuk TTS, alur kerja ke `vo_tighten.sh`. Wajib dibaca bila keluarannya video.
- `scripts/vo_check.py`: hitung kata, perkiraan durasi, kalimat kepanjangan, token rawan salah ucap; `--eja` mencetak versi ucap (angka, Rp, persen, S1). Jalankan, jangan dibaca.