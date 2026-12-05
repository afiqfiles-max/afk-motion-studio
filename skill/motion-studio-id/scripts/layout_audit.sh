#!/usr/bin/env bash
# layout_audit.sh <project-dir> [step=0.25] [gap=8] [t0] [t1]
# t0 t1 = audit rentang detik saja (cek tiap adegan selesai dibangun, mis. `layout_audit.sh . 0.25 8 24.7 31.5`);
#   laporan rentang ke build/qc/layout_audit_range.json, laporan penuh (dipakai gerbang) tidak tersentuh.
# Audit tabrakan teks/gambar/ornamen/out-of-frame tiap STEP detik (lihat layout_audit.mjs untuk aturannya).
# Menyalakan preview HyperFrames sementara di port kosong 4500-4599 (BUKAN 3002: dipakai Firecrawl),
# mematikannya lagi bila skrip ini yang menyalakan. Laporan: <project>/build/qc/layout_audit.json.
# Exit 0 = bersih, 1 = ada error tabrakan, 2 = gagal jalan.
set -uo pipefail
P=$(cd "${1:?pakai: layout_audit.sh <project-dir> [step] [gap]}" && pwd) || exit 2
STEP=${2:-0.25}; GAP=${3:-8}; T0=${4:-}; T1=${5:-}
OUT=build/qc/layout_audit.json; [ -n "$T0" ] && OUT=build/qc/layout_audit_range.json
HERE=$(cd "$(dirname "$0")" && pwd)
export MS_NODE_MODULES=$HOME/.local/share/motion-studio/node_modules
export HF_CHROME=$(find ~/.cache/hyperframes/chrome -maxdepth 4 -type f -name chrome-headless-shell 2>/dev/null | sort -V | tail -1)
[ -x "$HF_CHROME" ] || { echo "chrome-headless-shell HyperFrames tidak ketemu"; exit 2; }
[ -d "$MS_NODE_MODULES/playwright" ] || { echo "playwright tidak ada di $MS_NODE_MODULES"; exit 2; }
cd "$P"
HF=$(grep -o 'hyperframes@[0-9][0-9.]*' package.json 2>/dev/null | head -1); HF=${HF:-hyperframes}

url=$(npx --yes "$HF" preview --status --json 2>/dev/null | python3 -c 'import json,sys
try:
  r=json.load(sys.stdin)["result"]; print(r["serverUrl"] if r.get("state")=="running" and r.get("ready") else "")
except Exception: print("")')
started=0
if [ -z "$url" ]; then
  port=""; for p in $(seq 4500 4599); do ss -tln | grep -q ":$p " || { port=$p; break; }; done
  [ -n "$port" ] || { echo "tidak ada port kosong 4500-4599"; exit 2; }
  npx --yes "$HF" preview --background --no-open --port "$port" >/dev/null 2>&1 || { echo "preview gagal"; exit 2; }
  started=1; url="http://127.0.0.1:$port"
  trap 'npx --yes "$HF" preview --stop >/dev/null 2>&1' EXIT
  for i in $(seq 1 40); do curl -s -o /dev/null "$url/api/projects" && break; sleep 0.5; done
fi
id=$(curl -s "$url/api/projects" | python3 -c 'import json,sys,os
d=json.load(sys.stdin)["projects"]; p=sys.argv[1]
print(next((x["id"] for x in d if os.path.realpath(x["dir"])==p), ""))' "$(realpath "$P")")
[ -n "$id" ] || { echo "project tidak terdaftar di preview $url"; exit 2; }
mkdir -p build/qc
node "$HERE/layout_audit.mjs" "$url" "$id" "$OUT" "$STEP" "$GAP" $T0 $T1
