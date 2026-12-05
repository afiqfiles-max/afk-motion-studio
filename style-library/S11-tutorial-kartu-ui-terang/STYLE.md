# S11 — Tutorial langkah demi langkah, kartu UI terang + caption tebal

Ref: SUMBER.txt. Dibedah 2026-11-27 (ref_study manual + transcribe.py + ffmpeg).

## DIUKUR
- 75,5 s, 1080x1920, 30 fps. Scene detect >0,2: **0 cut**. Satu kanvas terus-menerus; pergantian adegan = fade/rise di tempat + punch-in kamera (zoom ±1,3x di hook 9–11 s, langkah 5 di 53 s).
- Latar: gradien terang (tanpa tekstur) dari referensi: #F2F6FC → #E5EEF8; aksen biru #0663FB (angka referensi, bukan palet video; palet ikut brand produk yang dibahas, lihat ATURAN PALET); merah untuk badge "Paling penting"/ikon hadiah; hijau untuk sukses/"+1 M token". Tinta hampir hitam.
- Tipe: headline sans tebal (Inter-like) 2–3 baris, kata kunci biru. Eyebrow pil putih kecil ("Tutorial · asisten AI AI", "Langkah 1 dari 5", "Bukti nyata", "Catatan penting").
- Caption bawah (y ±78%): font kondensed berat kapital (Anton/Bebas-like), putih outline hitam, kata aktif disorot biru/hijau, 2–4 kata per frasa, sinkron VO.
- Struktur (VO TTS Indonesia, 5 frasa/menit tinggi): hook 0–5 s (judul + kartu angka besar +1.000.000.000) → peta 5 langkah 7–11 s (checklist muncul satu-satu) → 5 langkah @ ±8 s/langkah (12–55 s) → bukti screenshot HP asli gelap 55–61 s → catatan (toggle VPN) 61–70 s → CTA kode besar + tombol simpan/bagikan 70–75 s.
- Tiap langkah: kartu UI tiruan (mock) putih, radius besar, bayangan lembut; kursor bulat mengklik tombol; mengetik email/OTP karakter per karakter; toast hint di bawah kartu.
- Audio: celah VO −40 s.d. −47 dB → **tanpa musik**, VO saja (+ SFX sangat tipis, dugaan).
- Watermark @handle kiri atas sepanjang video.

## DUGAAN / KELEMAHAN (peluang "lebih bagus")
- Kartu UI kecil (±55% lebar layar, teks isi ±12 px pada 1080): tidak terbaca di HP. Separuh bawah layar kosong hampir sepanjang video.
- Tanpa variasi transisi; ritme datar setelah hook. Tanpa musik/SFX terasa sepi.
- Hook lemah secara visual (kartu putih di latar putih). Bukti hanya 6 s dan kecil.
- Caption menimpa tidak ada, tapi font caption dan headline bersaing (dua sistem tipe).

## Pemetaan ke versi kita
- Pertahankan: satu kanvas, peta langkah sebagai objek berantai (checklist jadi HUD progres), kursor + ketik, eyebrow pil, caption karaoke.
- Naikkan: UI 85–90% lebar + zoom ke elemen yang diklik, layar HP 3D sebagai bingkai, hook kontras (angka raksasa/counter), SFX klik/ketik/whoosh, ≥4 transisi berbeda, bukti layar asli diperbesar dengan sorotan.
