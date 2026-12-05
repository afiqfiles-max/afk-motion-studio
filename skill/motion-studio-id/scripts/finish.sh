#!/usr/bin/env bash
# finish.sh — post chain for a HyperFrames render: (optional) subframe blur, colour-safe grade,
# two-pass loudness to -14 LUFS / -1.5 dBTP, faststart MP4.
#
#   finish.sh <render.mp4> <final.mp4> [--blur 3] [--fps 24] [--audio mix.wav] [--grade on|off] [--grain N]
#
# --blur N  : render was made at fps*N (default delivery 24fps: render 72 + --blur 3) -> tmix N subframes = honest motion blur.
#             Omit (or 1) when the render is already at delivery fps.
# --audio   : external audio to use instead of the render's own track.
# --grain N : seeded STATIC paper grain added here instead of in the page (in-page grain slows the
#             render). Static on purpose: temporal grain (allf=t) made a 20 s Reel 206 MB at CRF 16
#             vs 12 MB (measured 2026-11-16); static grain 3 costs ~2x. Light canvases: 3.
# Never adds bloom: screen-blend bloom tints light canvases magenta (measured, see
# references/hyperframes-render-traps.md TRAP 3).
set -euo pipefail
IN="${1:?usage: finish.sh <render.mp4> <final.mp4> [--blur N] [--fps 24] [--audio a.wav] [--grade on|off (default off)]}"
OUT="${2:?missing output}"; shift 2
BLUR=1; FPS=24; AUD=""; GRADE=off; GRAIN=0  # grade on shifts G +3 on light brand canvases (measured); opt in only for footage
while [ $# -gt 0 ]; do case "$1" in
  --blur) BLUR="$2"; shift 2;; --fps) FPS="$2"; shift 2;;
  --audio) AUD="$2"; shift 2;; --grade) GRADE="$2"; shift 2;; --grain) GRAIN="$2"; shift 2;;
  *) echo "unknown arg $1" >&2; exit 2;; esac; done

VF=""
if [ "$BLUR" -gt 1 ]; then W=$(printf '1 %.0s' $(seq 1 "$BLUR")); VF="tmix=frames=${BLUR}:weights='${W% }',fps=${FPS}"; fi
if [ "$GRADE" = on ]; then VF="${VF:+$VF,}eq=contrast=1.03:saturation=1.04,unsharp=5:5:0.35:5:5:0.0"; fi
if [ "$GRAIN" -gt 0 ]; then VF="${VF:+$VF,}noise=alls=${GRAIN}:all_seed=7"; fi
[ -z "$VF" ] && VF="null"
# Trim to the picture length: AAC priming/padding otherwise stretches the file (+0.1 s measured).
VDUR=$(ffprobe -v error -select_streams v:0 -show_entries stream=duration -of csv=p=0 "$IN")

# Keep BT.709 tags: HyperFrames masters are tagged bt709; untagged output is decoded as BT.601
# and shifts green (+3..+15 G measured on campus yellow/paper, 2026-11-16).
CT="-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv"
SRC_A="$IN"; [ -n "$AUD" ] && SRC_A="$AUD"
if ! ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$SRC_A" | grep -q .; then
  echo "WARN: no audio stream in $SRC_A — delivering silent video"; NOA=1; else NOA=0; fi

if [ "$NOA" = 0 ]; then
  # pass 1: measure
  M=$(ffmpeg -hide_banner -nostats -i "$SRC_A" -map 0:a:0 -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
  g(){ echo "$M" | python3 -c "import sys,json;print(json.load(sys.stdin)['$1'])"; }
  LN="loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000"
  if [ -n "$AUD" ]; then
    ffmpeg -y -v error -i "$IN" -i "$AUD" -vf "$VF" -af "$LN" -map 0:v:0 -map 1:a:0 \
      -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p $CT -r "$FPS" -c:a aac -b:a 192k -t "$VDUR" -movflags +faststart "$OUT"
  else
    ffmpeg -y -v error -i "$IN" -vf "$VF" -af "$LN" -map 0:v:0 -map 0:a:0 \
      -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p $CT -r "$FPS" -c:a aac -b:a 192k -t "$VDUR" -movflags +faststart "$OUT"
  fi
else
  ffmpeg -y -v error -i "$IN" -vf "$VF" -map 0:v:0 -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p $CT -r "$FPS" -movflags +faststart "$OUT"
fi

# Pengaman puncak: pass linear bisa berakhir di atas 0 dBTP saat gain besar (terukur +1,1 dBTP, proyek kolase-kerja).
# Bila puncak > -1 dBTP, audio dibangun ulang dari sumber dengan loudnorm dinamis, video tidak di-encode ulang.
if [ "$NOA" = 0 ]; then
  P=$(ffmpeg -hide_banner -nostats -i "$OUT" -map 0:a:0 -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+Peak:" | tail -1 | awk '{print $2}')
  if python3 -c "import sys; sys.exit(0 if float('$P') > -1.0 else 1)"; then
    echo "WARN: true peak $P dBFS setelah pass linear, audio dibangun ulang (loudnorm dinamis TP -2)"
    TMPF="${OUT%.*}.fixaudio.mp4"
    ffmpeg -y -v error -i "$OUT" -i "$SRC_A" -map 0:v:0 -map 1:a:0 -c:v copy -af "loudnorm=I=-14:TP=-2:LRA=11,aresample=48000" -c:a aac -b:a 256k -t "$VDUR" -movflags +faststart "$TMPF"
    mv "$TMPF" "$OUT"
  fi
fi

echo "== final =="
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate -show_entries format=duration,size -of default=noprint_wrappers=1 "$OUT"
if [ "$NOA" = 0 ]; then
  ffmpeg -hide_banner -nostats -i "$OUT" -map 0:a:0 -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)" | sed 's/^ */  measured /'
fi
echo "FINISH_DONE $OUT  -> next: ~/.local/share/motion-studio/venv/bin/python -I ~/.claude/skills/motion-studio-id/scripts/qc.py $OUT --cuts <scene boundaries>"
