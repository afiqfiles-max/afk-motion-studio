# Panduan untuk kamu (manusia yang memakai skill ini)

Skill ini dipakai lewat ngobrol dengan agent AI. Kamu tidak perlu menulis kode. Tugasmu: kasih bahan, jawab
pertanyaan agent, lalu nilai hasilnya.

## 1. Sekali saja: pasang
Lihat `README.md` bagian Quick start. Perlu terminal (Linux, macOS, atau WSL di Windows) dan ±1,5 GB ruang kosong.
Minta bantuan teman/agent kalau belum biasa pakai terminal. Cek berhasil: `ms doctor` dan `ms selftest` OK.

## 2. Siapkan bahan (makin lengkap, makin sedikit tebakan)
- **Isi videonya**: naskah atau poin-poin. Ada voice over (VO)? Kirim file suaranya.
- **Durasi dan tempat tayang**: misal Reels 30 detik, 9:16.
- **Brand**: logo resmi (file asli, bukan screenshot buram), warna kalau ada, alamat situs resmi.
- **Referensi** (opsional): video atau gambar yang gayanya mau ditiru. Yang ditiru gaya dan geraknya,
  isinya tetap punyamu.
- **Fakta dan angka**: sumbernya (link resmi). Agent tidak boleh menampilkan angka tanpa sumber.
- Mau lihat contoh gaya yang tersedia? Buka `style-library/_gallery/GALLERY.jpg`.

Contoh perintah ke agent:
> Baca AGENTS.md di folder afk-motion-studio lalu ikuti alurnya. Buat Reels 30 detik promosi kelas
> desain kami. VO terlampir, logo di folder `logo/`, referensi gaya: video terlampir.

## 3. Agent akan bertanya dulu (ini wajib, jangan dilewati)
Sebelum membuat apa pun, agent menanyakan hal yang belum jelas, masing-masing dengan pilihan dan rekomendasi:
1. Gaya visual dan palet warna (dua hal terpisah)
2. Karakter/orang dan ekspresinya
3. Teks wajib (disclaimer, hashtag) atau label yang tidak boleh ada
4. Aset: boleh cari gambar/tekstur gratis di internet? Seberapa padat?
5. Audio: musik, efek suara, atau tanpa musik
6. Fakta dan angka: sudah final atau dicek dulu?
7. Hasil akhir: durasi, rasio, jumlah versi, kapan dianggap cukup

Jawab sebisanya. Kalau tidak tahu, pilih saja rekomendasinya. Semua jawaban dicatat agent di `build/BRIEF.md`.
Kalau agent langsung membuat video tanpa bertanya, hentikan dan minta dia mengikuti langkah Q&A.

## 4. Berapa lama
Render di komputer tanpa GPU lambat. Angka nyata dari proyek sebelumnya:
- 50-an detik video biasa: ±15-40 menit sekali render.
- Video dengan motion blur berat atau kamera 3D: 1-2 jam lebih.
Karena itu agent mengirim gambar diam (sheet beberapa frame) untuk kamu cek dulu sebelum render panjang.

## 5. Revisi
- Satu ronde revisi = satu kali render. Kumpulkan SEMUA koreksimu dalam satu pesan.
- Agent memasang perbaikan, mengirim gambar diam bagian yang berubah, lalu bertanya "ada lagi?". Baru setelah
  kamu bilang cukup, dia render.
- Mau kembali ke versi sebelumnya? Bilang "balikin yang tadi" (agent menyimpan riwayat versi).
- Sudah puas? Bilang "cukup". Agent berhenti dan tidak menawarkan perubahan lagi.

## 6. Yang perlu kamu tahu
- Agent menyertakan daftar cacat yang masih tersisa di hasil akhir. Baca: itu jujur, bukan alasan.
- Gerbang otomatis menahan kesalahan yang bisa diukur (teks terpotong, elemen bertabrakan, layar kosong).
  Bagus tidaknya cerita dan selera desain tetap tergantung kemampuan model AI yang kamu pakai.
- Kredit foto gratis ditulis di file `build/CAPTION_KREDIT.txt` untuk caption, bukan di dalam video.
- Gambar/karakter AI (Google Flow) butuh alat terpisah yang tidak ada di paket ini. Tanpa itu, agent memakai
  foto, ilustrasi, atau tipografi.
