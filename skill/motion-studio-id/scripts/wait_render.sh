#!/usr/bin/env bash
# wait_render.sh <render.log> <output.mp4> [timeout_s]
# Menunggu render HyperFrames selesai dengan benar: baris "rendered in" di log DAN file ada.
# Jangan pakai grep "failed" (kena "failed_frames") atau pgrep -f (kena perintahnya sendiri).
set -u
LOG="${1:?usage: wait_render.sh <render.log> <output.mp4> [timeout_s]}"; OUT="${2:?missing output}"; TMO="${3:-1800}"
t0=$(date +%s)
while true; do
  if grep -q "rendered in" "$LOG" 2>/dev/null && [ -s "$OUT" ]; then
    grep -E "rendered in" "$LOG" | head -1 | cut -c1-140; ls -la "$OUT"; exit 0; fi
  if grep -qE "^\s*(✗|Error:|Render failed|ERROR)" "$LOG" 2>/dev/null; then echo "RENDER GAGAL:"; grep -E "^\s*(✗|Error:|Render failed|ERROR)" "$LOG" | head -5; exit 1; fi
  [ $(( $(date +%s) - t0 )) -gt "$TMO" ] && { echo "TIMEOUT ${TMO}s"; tail -3 "$LOG" | cut -c1-160; exit 2; }
  sleep 8
done
