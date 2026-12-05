#!/usr/bin/env bash
# send_telegram.sh <video.mp4> [caption]
# Kirim video ke Telegram Afiq lewat bot Telegram pemilik (~/.claude/channels/telegram/.env: TELEGRAM_BOT_TOKEN,
# TELEGRAM_HOME_CHANNEL[, _THREAD_ID]). Bot API menolak >50 MB: file lebih besar di-encode ulang 2-pass ke ~45 MB
# dengan resolusi/fps tetap (<nama>_telegram.mp4). Token tidak pernah dicetak.
set -euo pipefail
IN="${1:?usage: send_telegram.sh <video.mp4> [caption]}"; CAP="${2:-$(basename "$IN")}"
SIZE=$(stat -c %s "$IN"); OUT="$IN"
if [ "$SIZE" -gt 49000000 ]; then
  DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
  VB=$(python3 -c "print(int(45e6*8/float('$DUR')/1000)-180)")   # kbps, audio 160k + margin
  OUT="${IN%.*}_telegram.mp4"; LOG=$(mktemp -u /tmp/ff2pass.XXXX)
  ffmpeg -v error -y -i "$IN" -c:v libx264 -preset slow -b:v ${VB}k -pass 1 -passlogfile "$LOG" -an -f mp4 /dev/null
  ffmpeg -v error -y -i "$IN" -c:v libx264 -preset slow -b:v ${VB}k -pass 2 -passlogfile "$LOG" -pix_fmt yuv420p \
    -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 160k -movflags +faststart "$OUT"
  rm -f "$LOG"*
fi
IFS=x read -r W H < <(ffprobe -v error -select_streams v -show_entries stream=width,height -of csv=p=0:s=x "$OUT")
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT" | cut -d. -f1)
set -a; . "$HOME/.claude/channels/telegram/.env"; set +a
[ -n "${TELEGRAM_BOT_TOKEN:-}" ] && [ -n "${TELEGRAM_HOME_CHANNEL:-}" ] || { echo "TELEGRAM env kosong"; exit 1; }
TH=(); [ -n "${TELEGRAM_HOME_CHANNEL_THREAD_ID:-}" ] && TH=(--form-string "message_thread_id=$TELEGRAM_HOME_CHANNEL_THREAD_ID")
curl -s -X POST "https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}/sendVideo" --form-string "chat_id=$TELEGRAM_HOME_CHANNEL" "${TH[@]}" \
  -F "video=@${OUT};type=video/mp4" --form-string "supports_streaming=true" --form-string "width=$W" --form-string "height=$H" \
  --form-string "duration=$D" --form-string "caption=$CAP" \
 | python3 -c "import json,sys; d=json.load(sys.stdin); r=d.get('result',{}); v=r.get('video') or r.get('document') or {}; print('TELEGRAM', 'ok' if d.get('ok') else 'GAGAL', d.get('description',''), 'msg_id', r.get('message_id'), 'bytes', v.get('file_size')); sys.exit(0 if d.get('ok') else 1)"
echo "file terkirim: $OUT"  # hanya tercetak bila TELEGRAM ok (pipefail + exit 1 saat GAGAL)
