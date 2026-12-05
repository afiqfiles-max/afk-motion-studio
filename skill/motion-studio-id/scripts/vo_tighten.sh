#!/usr/bin/env bash
# vo_tighten.sh — rapikan voice over mentah (TTS/rekaman): pangkas jeda panjang, lalu percepat bila perlu.
# Pakai: vo_tighten.sh IN.wav OUT.wav [MAX_DETIK]
#   1) silenceremove: jeda >0.3 s dipendekkan jadi 0.18 s (ambang -35 dB)
#   2) bila MAX_DETIK diberi dan hasil masih lebih panjang: atempo = durasi/MAX (pitch tetap)
# Mencetak durasi sebelum/sesudah. Tempo >1.25x diberi peringatan (suara menipis; generate ulang
# dengan style "speaking rapidly" lebih bersih).
set -euo pipefail
in="${1:?IN.wav}"; out="${2:?OUT.wav}"; max="${3:-}"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
dur() { ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"; }
d0=$(dur "$in")
ffmpeg -y -hide_banner -loglevel error -i "$in" \
  -af "silenceremove=stop_periods=-1:stop_duration=0.3:stop_threshold=-35dB:stop_silence=0.18" "$tmp/t.wav"
d1=$(dur "$tmp/t.wav")
if [ -n "$max" ] && awk "BEGIN{exit !($d1 > $max)}"; then
  r=$(awk "BEGIN{printf \"%.3f\", $d1/$max}")
  awk "BEGIN{exit !($r > 1.25)}" && echo "PERINGATAN: tempo ${r}x >1.25, suara bisa menipis" >&2
  ffmpeg -y -hide_banner -loglevel error -i "$tmp/t.wav" -af "atempo=$r" "$out"
else
  r=1.000; cp "$tmp/t.wav" "$out"
fi
echo "asli=${d0}s  trim=${d1}s  tempo=${r}x  hasil=$(dur "$out")s  -> $out"
