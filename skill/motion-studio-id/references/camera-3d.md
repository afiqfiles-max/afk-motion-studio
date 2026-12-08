# Kamera 3D berlapis + motion blur sub-frame (dari proyek lirik v3, disetujui Afiq 2026-12-03)

Pakai untuk SETIAP adegan secara default (aturan Afiq 2026-12-08: "kebanyakan 2D"). Kamera 2D (menggeser
satu bidang datar) sudah tiga kali ditolak ("kurang dinamis"), lessons Q5, Q6, V2. Adegan yang sengaja 2D
ditulis alasannya di SPEC.md. Perbendaharaan gerak 3D, speed ramp, ease dan ruang kamera: `craft.md` §5.

## Susunan
```
.scene / STAGE3D      perspective: 1100px          (P; satu nilai per video)
  #<sid>-cam          transform-style: preserve-3d  <- CAM() dan SHAKE() menggerakkan ini
    LAYER z=-600      latar belakang  (kabur 6–14 px = DOF)
    LAYER z=0         subjek          (tajam)
    LAYER z=+300..560 latar depan     (kabur, sering keluar frame)
```
- Tiap lapis diberi skala kompensasi `(P − z) / P`. Akibatnya frame diam sama persis dengan tata letak 2D
  yang didesain (diuji: galat 0,7 px), jadi `layout_audit` dan desain per adegan tetap berlaku.
- Saat kamera bergeser `x`, lapis di `z` bergeser `x · P / (P − z)` di layar. Dengan P 1100: z +500 = 1,83×,
  z 0 = 1×, z −600 = 0,65× (diuji `scripts/cam3d_selftest.sh`).
- Dolly: `z` kamera. Zoom setara referensi `S` = `z = P · (1 − 1/S)` (angka ini dicetak `camera_path.py`).

## Helper
| Di mana | Apa |
|---|---|
| `lib/motion_kit.py` | `LAYER(lid, z, inner, blur=0)`, `STAGE3D(sid, layers, persp, w, h)`, `CAM3D_JS(persp)` → JS `CAM(sel, [[t, dur, {x,y,z,rotation,rotationX,rotationY}, ease]])` dan `SHAKE(sel, t0, t1, amp%, seed, [[t, amp%]])`. Waktu absolut, lewat `L()` PRELUDE |
| proyek gen.py sendiri (non-kit, mis. 4:3) | salin pola di `<proyek asal, tidak dibundel>` (fungsi `L`, `LAYERS`, `CAM`, `SHAKE`, CSS `.scene{perspective}` `.cam{preserve-3d}`) |
| `lib/motion-rig.js` `speedRamp`/`RAMPS` | speed ramp untuk `CAM`: ease `"ramp:slowmo"` (atau `punchIn`, `windUp`, `hitHold`, `stutter`) atau titik `[[waktu, progres], ...]`. Build kit memuat `lib/motion-rig.js` otomatis bila ada di proyek (`new_project.sh` menyalinnya); proyek lama: salin dulu |
| `scripts/snaprender_mb.py` | render dengan motion blur sub-frame |
| `scripts/cam3d_selftest.sh` | uji fungsional helper 3D di browser HF (±1 mnt) |

## Aturan gerak (terukur dari referensi S17 dan v1–v3)
- Kamera tidak boleh diam lama: porsi frame diam ≤ ref + 0,05. Antar-key pakai ease yang tidak berhenti
  di nol bila referensi `never_stops`.
- `CAM` key tidak boleh tumpang tindih di properti yang sama. `SHAKE` memakai `xPercent/yPercent`, jadi aman
  ditumpuk di atas `x/y` CAM.
- Kamera tidak pernah diam, tapi sentakan dan guncangan ikut jenis video (lessons V1, `craft.md` §5):
  - Musik/lirik: punch/whip dikunci ke beat dan kata lirik yang ditekan; `SHAKE` dasar 0,12–0,6 %, burst 0,6–1,3 % di drop/reff.
  - VO/narasi: tanpa punch per kata, tanpa `SHAKE` handheld terus-menerus. Pakai drift dan rantai gerak halus (push, truck, orbit, pedestal, tilt); sentak ≤1 per 8–10 dtk; `SHAKE` ≤0,3 % hanya untuk benturan di layar.
- Sumber keyframe terbaik = referensi itu sendiri: `camera_path.py REF.mp4 --to-w <lebar> --cam-js` → geser
  waktunya ke beat/lirik kita, pertahankan amplitudo dan ease.
- Teks yang harus terbaca ditaruh di lapis z 0 (subjek) atau di luar panggung 3D; lapis depan untuk objek.
- Ruang kamera: periksa frame di puncak tiap gerak (skala/orbit terbesar), bukan frame awal. Isi penting ≥ 6 % lebar
  dari tepi; daftar panjang dipecah ke posisi berbeda di ruang 3D, kamera berpindah antar-posisi (`craft.md` §5,
  lessons V3). `layout_audit.sh` EDGE/CROWD/OUT = 0 error.

## Motion blur
- Blur bawaan HF (`data-motion-blur="on"`) melewati elemen di bawah `preserve-3d`/`perspective`/`matrix3d`
  (runtime 0.10.10). Root memakai `data-motion-blur="off"`; blur dibuat `snaprender_mb.py`:
  tiap frame = rata-rata N snapshot di shutter 180°, N adaptif dari gerak terukur (celah ≤ 6 px, maks 16).
- Alur (venv python, dari akar proyek, `run_in_background` + timeout 7200000):
  1. `snaprender_mb.py base` → `plan` → `preview`
  2. `ref_match.py REF build/mb/preview.mp4 --ours-cuts …` (gerbang kemiripan, sebelum pass mahal)
  3. `snaprender_mb.py sub` → `encode` (audio = campuran semua `<audio>` di index.html) → `master.mp4`
  4. `finish.sh master.mp4 final.mp4` → `qc.py`
- Uji potongan dulu: `RANGE=a:b MB_DIR=/tmp/mbtest snaprender_mb.py all --out /tmp/mbtest/t.mp4`.
  Frame terakhir rentang memakai N lebih kecil (tidak ada frame sesudahnya untuk diukur), jadi beda dari render penuh.
- Biaya (proyek lirik v3, 1440×1080, 21,2 dtk): base 39 mnt, sub 94 mnt. Kira-kira 6× render HF biasa: jalankan sekali
  setelah sheet disetujui (D7), jangan untuk draft.
- `index.html` berubah setelah `base` = skrip menolak lanjut. Hapus `build/mb` lalu ulang dari `base`.
