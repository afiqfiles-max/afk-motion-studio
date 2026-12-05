#!/usr/bin/env bash
# ref_study.sh <outdir> <video> [video...]
# Bedah video referensi: durasi/fps, titik potong (scene detect), sheet 1 fps (ikhtisar), sheet 12 fps per 2,5 s
# (video <= 60 s; lebih panjang: 3 fps per 12 s) dan SETIAP frame 0,3 s di sekitar tiap titik potong.
# 1-3 fps saja salah membaca grammar cepat (pil masuk tiap 1-2 frame, ganti tiap 2 frame): ditolak Afiq 2026-12-04.
# Hasilnya dibaca MANUAL lalu ditulis ke STYLE.md (diukur vs dugaan). Jangan menyalin isi, hanya tata bahasa.
set -euo pipefail
OUT="${1:?usage: ref_study.sh <outdir> <video>...}"; shift; mkdir -p "$OUT"
i=0
for V in "$@"; do
  i=$((i+1)); N="ref$i"
  D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V"); F=$(ffprobe -v error -select_streams v -show_entries stream=r_frame_rate -of csv=p=0 "$V")
  echo "== $N  dur=${D}s fps=$F  $(basename "$V" | cut -c1-60)"
  # Video panjang (tutorial): sheet 3 fps per 12 s jadi ratusan file. Buat ikhtisar dulu, lalu bedah segmen yang relevan.
  if [ "$(echo "$D > 180" | bc -l)" = 1 ]; then
    ffmpeg -loglevel error -y -i "$V" -vf "fps=1/8,scale=320:-1,tile=8x7" -q:v 3 "$OUT/${N}_ikhtisar_%02d.jpg"
    echo "   video panjang: ikhtisar 1 frame per 8 s di $OUT/${N}_ikhtisar_*.jpg. Pilih segmen, potong dengan ffmpeg -ss/-t, lalu jalankan ulang skrip pada potongan itu."
    continue
  fi
  echo -n "   cuts(scene>0.28): "; ffmpeg -hide_banner -i "$V" -vf "select='gt(scene,0.28)',showinfo" -an -f null - 2>&1 | grep -o "pts_time:[0-9.]*" | sed 's/pts_time://' | tr '\n' ' '; echo
  CUTS=$(ffmpeg -hide_banner -i "$V" -vf "select='gt(scene,0.28)',showinfo" -an -f null - 2>&1 | grep -o "pts_time:[0-9.]*" | sed 's/pts_time://')
  ffmpeg -loglevel error -y -i "$V" -vf "fps=1,scale=216:-1,tile=9x6" -frames:v 1 "$OUT/${N}_1fps.png"
  if [ "$(echo "$D <= 60" | bc -l)" = 1 ]; then
    # 12 fps, 30 frame per sheet (2,5 s), label waktu di tiap frame
    ffmpeg -loglevel error -y -i "$V" -vf "fps=12,scale=240:-1,drawtext=text='%{pts\\:hms}':x=4:y=4:fontsize=14:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=6x5" -q:v 3 "$OUT/${N}_12fps_%02d.jpg"
  else
    s=0; while [ "$(echo "$s < $D" | bc -l)" = 1 ]; do
      ffmpeg -loglevel error -y -ss "$s" -t 12 -i "$V" -vf "fps=3,scale=200:-1,tile=6x6" -frames:v 1 "$OUT/${N}_3fps_$(printf %02d "$s").png" || true; s=$((s+12)); done
  fi
  # tiap frame asli di sekitar titik potong (maks 24 potongan)
  k=0; for c in $CUTS; do k=$((k+1)); [ $k -gt 24 ] && break
    a=$(echo "if ($c < 0.15) 0 else $c - 0.15" | bc -l)
    ffmpeg -loglevel error -y -copyts -ss "$a" -t 0.33 -i "$V" -vf "scale=240:-1,drawtext=text='%{pts\\:hms}':x=4:y=4:fontsize=14:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=5x2" -frames:v 1 -q:v 3 "$OUT/${N}_cut$(printf %02d $k).jpg" || true
  done
done
echo "sheet di $OUT. Baca semuanya (Read), tulis STYLE.md: palet, tipe, transisi, panjang shot, kamera, tekstur."
