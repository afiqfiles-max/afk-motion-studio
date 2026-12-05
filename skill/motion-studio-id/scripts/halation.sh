#!/usr/bin/env bash
# Halation optik: sorot terang dipisah per kanal RGB, diburamkan dua skala, lalu di-screen kembali.
# Semua proses tetap di gbrp. Jangan pakai filter YUV (eq) di rantai ini: screen pada kanal U/V menggeser warna ke ungu.
# Sumber pendar hanya tepi dan garis tipis (erosi), supaya bidang kuning besar tidak memutihkan teks di dalamnya.
# Masker melindungi isi bidang terang (logo, teks di pita kuning, jas) agar warnanya tetap asli.
# Adegan terang bisa dilewati lewat argumen ke-4 supaya tidak terbakar.
# Pakai: halation.sh in.mp4 out.mp4 [offset_detik] ["a-b,c-d" rentang detik tanpa halation]
set -euo pipefail
IN="$1"; OUT="$2"; O="${3:-0}"
OFF="0"; IFS=, read -ra R <<< "${4:-}"; for r in "${R[@]:-}"; do [ -n "$r" ] && OFF="$OFF+between(t+$O,${r%-*},${r#*-})"; done
ffmpeg -v error -y -i "$IN" -filter_complex "
[0:v]scale=in_color_matrix=bt709:in_range=tv,format=gbrp,split=2[base][src];
[src]curves=all='0/0 0.62/0 0.86/0.72 1/1',format=gbrp,split=3[hi][hb][hf];
[hf]colorchannelmixer=rr=.5:rg=.5:rb=0:gr=.5:gg=.5:gb=0:br=.5:bg=.5:bb=0,gblur=sigma=22,curves=all='0/1 0.3/0.9 0.55/0 1/0',format=gbrp[mask];
[hb]erosion,erosion,erosion,erosion,erosion,erosion,format=gbrp[er];
[hi][er]blend=all_mode=subtract,format=gbrp,split=2[h1][h2];
[h1]gblur=sigma=10,format=gbrp[g1];
[h2]scale=270:480:flags=area,gblur=sigma=16,scale=1080:1920:flags=bicubic,format=gbrp[g2];
[g1][g2]blend=all_mode=screen:all_opacity=1,format=gbrp[gl];
[gl][mask]blend=all_mode=multiply,format=gbrp[glow];
[base][glow]blend=all_mode=screen:all_opacity=.9:enable='not($OFF)',scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]" \
 -map "[v]" -map 0:a? -c:v libx264 -preset medium -crf 13 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a copy "$OUT"
