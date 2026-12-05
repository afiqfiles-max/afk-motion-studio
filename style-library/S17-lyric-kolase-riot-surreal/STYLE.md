# STYLE.md — S17 lyric kolase riot surreal (referensi: TikTok <kreator> "lirik kolase")

## Grammar yang DIUKUR (sheet 2 fps, 33 dtk, 960×720 24 fps)
- Struktur: 8 dunia dalam 33 dtk, ganti tiap 3–6 dtk, tiap dunia = satu baris lirik.
- Dunia yang dipakai: plate AI surreal (taman + flare) · papan hijau bergaris kotak + doodle kapur + emoji pengganti kata + polaroid + paragraf bio + film strip foto band di bawah (kamera 3D miring) · footage konser + label kertas sobek teks hitam sans · panggung gelap merah + serif besar "penguasa" dengan kata kecil di atas · tiruan desktop macOS (jendela Photos, sidebar, menu klik kanan, dock) berisi klip + highlight pink · putih + foto halftone dalam bingkai ornamen + teks merah sans dua baris + emoji mengorbit · kolase kliping berita · footage dokumenter + caption bahasa Inggris berspasi lebar.
- Tipe: serif kontras tinggi lowercase untuk lirik puitis; script tulisan tangan untuk kata emosional; sans tebal merah untuk teriakan; sans kecil dengan jarak antar-kata lebar (rata kiri-kanan) untuk paragraf/caption.
- Chrome: footer 3 kolom (band · album · ©tahun) Inter kecil di bawah sepanjang video.
- Cahaya/tekstur: light leak oranye-merah, prisma pelangi di tepi saat transisi, bloom pada elemen terang; emoji melayang di semua dunia terang. Grain dan vinyet TIDAK ada (terukur, lihat bawah).
- Transisi: whip pan dengan motion blur, kamera miring 3D, potong keras (0 frame, tanpa dissolve) yang condong ke beat: rata-rata meleset 1,7 frame, tidak tepat di frame beat.

## Terukur alat (2026-12-03)
Sumber: `camera_path.py` / `ref_match.py` (0–21 dtk) dan video-sharingan (`sharingan/brief.md`, `sharingan/analysis.json`, 33,7 dtk).
- Musik referensi 140 BPM (`hyperframes beats` 139,9; sharingan 140,6). Lagu proyek lirik kita 114,3 BPM.
- 14 shot, median 1,94 dtk, ASL 2,4 dtk, 23 cut/menit; semua potong keras.
- Cut vs beat (13 cut): 10 cut dalam ±2 frame (77%, peluang kebetulan 39%), 5 cut dalam ±1 frame (38%, kebetulan ±33%). Artinya cut didekatkan ke beat, tapi tidak dikunci per frame. Sharingan memakai jendela ketat, jadi ia menyimpulkan "tidak sinkron".
- Kamera 0–21 dtk: laju 26,1 %W/s, sentak 16,7 per 10 dtk, zoom pull-out 3,07× (3,42–6,92 dtk), median shot 3,46 dtk. Sharingan: shot 2 laju 15,5 %W/s (pedestal turun + pull-out, power1.out); 7 dari 14 shot ada pull-out; push-in 5,8–35,9 %/dtk; ease dominan power1.out.
- Sharingan membaca laju ±0 di shot 7–14, padahal ada orbit dan punch-in. Pelacak LK-nya hanya membaca geser; untuk zoom dan putar pakai angka `camera_path.py`.
- Optik: 10 dari 14 shot DOF dangkal (pita tajam horizontal, tilt-shift) atau titik tajam di tengah; 4 shot tajam penuh. Tanpa rack focus.
- Look: grain σ 0,26 (bersih), vinyet tidak ada, bloom kemungkinan ada, tanpa aberasi kromatik.
- Audio: musik + SFX, SFX di luar beat (aksen); tanpa whoosh/hit di cut.

## DUGAAN
- Dibuat di After Effects/CapCut dengan kamera 3D; plate pembuka hasil AI (gaun putih, taman berlebihan).

## Pemetaan ke video ini (palet BRIEF, bukan palet referensi)
| Adegan | Dunia | Grammar |
|---|---|---|
| (s1 dibuang 2026-12-03: video mulai di "Kita terus berlari") | — | — |
| s2 2,5–6,45 | papan hijau grid 3D | emoji pengganti kata, polaroid, paragraf bio RRI, film strip |
| s3 6,45–10,7 | triptych footage vertikal (konser + 2 demo) di ruang gelap | label kertas sobek, "terputus" membelah layar |
| s4 10,7–14,1 | tiruan desktop (bukan macOS asli: ikon digambar sendiri) | jendela foto/video, menu klik kanan, highlight pink, script "tulus" |
| s5 14,1–18,55 | kertas putih + halftone Brimob dalam bingkai ornamen | teks merah sans dua baris, emoji mengorbit, kolase foto dilempar, selotip hitam |
| s6 18,55–23,6 | plate AI Flow (orang berkerudung dalam toples kaca, asap merah) + jeruji, etsa Goya 43 jadi kartu kecil | serif "ku terjebak" kecil + "melankolia" raksasa, flash di puncak 22,2 |
