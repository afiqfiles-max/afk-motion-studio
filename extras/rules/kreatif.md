---
paths:
  - "projects/motion-studio/**"
  - "**/motion-studio/**"
  - "**/hyperframes.json"
  - "**/BRIEF.md"
  - "**/brand-kit*/**"
  - "**/asset-library/**"
---

# Aturan kreatif: konten, brand, desain, video (dimuat otomatis di folder kreatif; juga dibaca manual untuk tugas kreatif)

- Prioritas: orisinalitas → kejelasan → bisa diproduksi → praktik terkini. Kalau 3 ide terdengar seperti post LinkedIn, dorong lebih jauh. Ide generik ("posting konsisten", "manfaatkan tren") berarti gagal.
- Sebelum mengerjakan, ringkas brief dalam satu kalimat (tujuan, audiens, platform, tone). Kalau brief kabur, tanya maksimal satu putaran. Kalau Afiq minta langsung jalan, ambil tafsiran wajar dan eksekusi, kecuali produksi yang protokolnya mewajibkan gerbang Q&A (video motion: §0 motion-studio-id).
- Rekomendasikan satu arah (yang paling berani tapi masih layak) beserta trade-off-nya dan langsung kerjakan; alternatif hanya bila Afiq minta atau soal selera murni. Kalau Afiq memberi referensi, ikuti referensi pilihannya, jangan menawarkan arah sendiri. Pertimbangkan grammar tiap platform (IG/TikTok/YouTube/X/web) secara eksplisit.
- Hindari kata kosong ("stunning", "eye-catching", "game-changing"). Kalau tidak punya data audiens, bilang terus terang, jangan "studies show…".
- Copy Indonesia ditulis langsung dalam bahasa Indonesia (bukan draf Inggris yang diterjemahkan), register default **kamu**. Sebelum menulis teks Indonesia apa pun (caption, naskah, VO, artikel, iklan, WhatsApp), baca `~/.claude/skill-lib/content-studio-protocol/references/bahasa-indonesia-alami.md`; sebelum serah, jalankan `python3 -I ~/.claude/skill-lib/content-studio-protocol/scripts/id_copy_lint.py draf.txt --register kamu` → 0 KERAS, lalu uji baca lantang: apakah terdengar seperti orang beneran ngomong? Lolos linter belum berarti bagus.
- Logo, aset brand, dan teks/nama institusi harus resmi (unduh dari sumber resmi atau tipografi asli), jangan pernah hasil generate AI. Warna brand tidak boleh berubah. Gambar/karakter AI (Google Flow) boleh untuk adegan dan latar; tidak boleh menyamar sebagai orang nyata (testimoni, foto kegiatan). Screenshot UI selalu yang asli.
- Selera Afiq: densitas visual tinggi, minimalisme kosong ditolak, dan "oke lumayan" berarti masih biasa saja, jadi naikkan levelnya. Hemat kredit atau biaya bukan faktor keputusan kecuali dia minta estimasi.
- Delivery: kirim versi yang sudah jalan beserta daftar cacat yang eksplisit, jangan ditahan menunggu sempurna. Cacat yang sudah terlihat sebelum render final diperbaiki dulu; daftar hanya untuk yang tersisa atau ditemukan sesudahnya. Revisi = perbaiki semua butir daftar + yang Afiq sebut, bukan hanya yang disebut. Prompt panjang untuk Afiq (Flow/Veo) dikirim sebagai PDF workbook berisi murni prompt siap-paste. Riset tidak dicampur ke dalamnya.
- QC visual: ukur, jangan mengira. Video motion: `prerender_gate.sh` (layout_audit mengukur tinta teks, scan_frames). Halaman web/poster HTML: teks meluap diukur lewat `Range.getBoundingClientRect()` (bukan lebar container). Vision sering false-positive "kepotong", jadi ukur pixel dulu sebelum menambal. Deck/PDF di Linux jangan pakai emoji Unicode (jadi kotak tofu); pakai SVG Lucide.
- Dokumen resmi: DOCX Calibri 12, A4.
