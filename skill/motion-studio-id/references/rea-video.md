# rea-video: bedah forensik video referensi

Sumber: https://github.com/JuneYaooo/rea-video (Apache-2.0), commit `cf12cc7` (main, 2026-11-19), dipasang 2026-11-20.
CLI: `~/.local/share/rea-video/venv/bin/rea-video` (tidak ada di PATH; venv 385 MB, model di `~/.cache/rea-video` 207 MB).
Terpasang: inti + `[ocr]`. TIDAK dipasang: `[asr]` (SenseVoice tidak bisa bahasa Indonesia; pakai `scripts/transcribe.py`), skill Mandarin bawaannya (ada promo ChatCut), capsule-cinema (berbayar).

## Kapan dipakai (vs `ref_study.sh`)
- Referensi motion graphics murni → cukup `scripts/ref_study.sh` (lebih cepat, sudah teruji).
- Referensi **style editan** berisi syuting, AI, rekaman layar, atau campuran, atau Afiq tanya "ini AI bukan / lighting-nya gimana / musiknya apa / SFX di mana" → rea-video. Hasilnya tetap dimasukkan ke `STYLE.md` langkah 1a (ukuran vs dugaan).

Yang hanya rea-video bisa: asal gambar per shot (syuting / AI / 3D / kode / rekaman layar, berdasarkan bukti noise, pola frame, tag AIGC), subtitle → `packaging/subtitles.srt` + `overlays.ass` + gaya (warna, outline, cara masuk), sticker/PiP, pemisahan audio (`stems/vocals|music|effects.wav`), SFX dan cut yang kena beat, lighting/kamera/grade untuk footage syuting (`video/look.md`), prompt per shot AI (`video/remake.md`).

## Biaya terukur di VPS ini (2026-11-20, sampel 19 s, 2 core)
- `decompose` penuh: **5 m 48 s, RAM puncak 2.8 GB** (swap terpakai). Pemisahan audio saja: 2 m 14 s, 2.7 GB.
- Terukur: referensi S5 70 s 1080p = **12 m 29 s**, puncak 2.8 GB. Jalankan di background, satu video saja per kali, jangan bersamaan dengan render HyperFrames.
- Audio tidak penting → `--no-stems` (memangkas sebagian besar puncak RAM). Tidak butuh subtitle → `--no-packaging`.

## Alur
```bash
RV=~/.local/share/rea-video/venv/bin/rea-video
OUT=~/projects/motion-studio/style-library/S<n>-<nama>/rea   # simpan bersama referensinya
$RV decompose ref.mp4 -o $OUT --lang en      # laporan hanya zh/en; terjemahkan sendiri ke Afiq
$RV summary $OUT/breakdown.json
$RV review $OUT    # lalu lihat gambar di review_tasks.json, isi review_answers.json (wajib: tanpa VLM akurasinya terbatas)
$RV apply-review $OUT --by claude
~/.local/share/motion-studio/venv/bin/python scripts/transcribe.py $OUT/stems/vocals.wav --out-dir $OUT --lang id
```
- Baca `$OUT/VIDEO.md` (±2k token) dulu, lalu `video/timeline.md`, lalu `video/<aspek>.md` bila perlu. Jangan baca `breakdown.json` (sangat besar).
- Tanpa VLM: shot yang meragukan WAJIB aku cek sendiri dari gambarnya (`shots/shot_XXX.jpg`, `rea-video tiles ref.mp4 --start a --end b --every 0.1 -o x.jpg`). Angka "confidence" tool di bawah 0.6 = belum bisa diklaim.
- Terbukti di S5 (2026-11-20): talking head asli dari YouTube dicap "AI video" hanya karena 24 fps; `apply-review` tidak sepenuhnya membalik (penggabungan menghormati bukti frame rate). Kesimpulan akhir ditulis dari cek visualku, bukan angka penggabungan.
- Video download dari platform (IG/TikTok) sudah dikompres ulang: akurasi tool saja turun ke ±89% (klaim repo `eval/RESULTS.md`), jadi pengecekan visual itu wajib.
- `--lang id` di transcribe hanya untuk VO Indonesia; bahasa lain pakai kodenya (`en`, `zh`, ...), kalau tidak, hasilnya ngaco (terbukti pada sampel Mandarin).

## Menyalurkan hasil
- Shot kode/MG → HyperFrames: `video/rhythm.md` (cut + keyframe dengan nomor frame), palet dari laporan, `packaging/timeline.json`.
- Shot AI → `google-flow-studio`: prompt di `video/remake.md` ditulis ulang untuk Omni/Nano Banana (rencana generate mereka untuk Seedance dll., abaikan).
- Shot syuting → rencana syuting untuk Afiq dari `video/look.md` (lighting, kamera, alat).
- Jangan jalankan `remake-run` / `remake-plan` (capsule-cinema, berbayar) dan jangan menawarkan ChatCut.
- Tiru grammar-nya, bukan footage/musik/karakter aslinya.

## Update / copot
- Update: `git clone --depth 1 https://github.com/JuneYaooo/rea-video /tmp/rv && ~/.local/share/rea-video/venv/bin/pip install "/tmp/rv[ocr]"`, lalu ulangi perbaikan opencv: `pip uninstall -y opencv-python && pip install --force-reinstall --no-deps "opencv-python-headless>=4.8,<5"`. Perbarui commit di atas.
- Copot: `rm -rf ~/.local/share/rea-video ~/.cache/rea-video ~/.rea-video`, hapus file ini dan dua barisnya di `SKILL.md`.
