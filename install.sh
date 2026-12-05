#!/usr/bin/env bash
# install.sh — pasang paket motion-studio-id di mesin baru (Linux / macOS / WSL).
#   bash install.sh            # inti: venv Python, paket Node, tautan path, cek alat
#   bash install.sh --full     # + video-sharingan dan rea-video (bedah referensi lanjutan, ±2 GB)
# Aman diulang. Tidak menimpa file yang sudah ada: tautan hanya dibuat bila path kosong.
set -euo pipefail
PK="$(cd "$(dirname "$0")" && pwd)"
MS_HOME="${MS_HOME:-$HOME/.local/share/motion-studio}"
FULL=0; [ "${1:-}" = "--full" ] && FULL=1
say(){ printf '\n== %s\n' "$*"; }
need(){ command -v "$1" >/dev/null || { echo "BUTUH: $1 ($2)"; MISS=1; }; }

say "1/6 cek alat sistem"
MISS=0
need python3 "3.10+"; need node "20+"; need npx "ikut node"; need ffmpeg "dengan libx264"; need ffprobe "ikut ffmpeg"; need git "untuk --full"
[ "$MISS" = 1 ] && { echo "Pasang yang kurang dulu (apt install python3-venv nodejs ffmpeg git / brew install ...), lalu ulangi."; exit 1; }
node -e 'process.exit(+process.versions.node.split(".")[0] >= 20 ? 0 : 1)' || { echo "Node harus 20+"; exit 1; }

say "2/6 venv Python di $MS_HOME/venv"
mkdir -p "$MS_HOME"
[ -x "$MS_HOME/venv/bin/python" ] || python3 -m venv "$MS_HOME/venv"
"$MS_HOME/venv/bin/pip" install -q --upgrade pip
"$MS_HOME/venv/bin/pip" install -q -r "$PK/requirements.txt"

say "3/6 paket Node di $MS_HOME/node_modules"
cp "$PK/node-package.json" "$MS_HOME/package.json"
( cd "$MS_HOME" && npm install --silent --no-fund --no-audit )
( cd "$MS_HOME" && npx --yes playwright install chromium >/dev/null ) || echo "PERINGATAN: Chromium Playwright gagal dipasang (capture.mjs butuh ini)"

say "4/6 tautan path yang dipakai skill"
link(){ src="$1"; dst="$2"; mkdir -p "$(dirname "$dst")"
  if [ -e "$dst" ] || [ -L "$dst" ]; then echo "  ada: $dst (dibiarkan)"; else ln -s "$src" "$dst"; echo "  tautan: $dst -> $src"; fi; }
link "$PK/skill/motion-studio-id"               "$HOME/.claude/skills/motion-studio-id"
link "$PK/extras/content-studio-protocol"       "$HOME/.claude/skill-lib/content-studio-protocol"
link "$PK/extras/rules/kreatif.md"              "$HOME/.claude/rules/kreatif.md"
link "$PK/style-library"                        "$HOME/projects/motion-studio/style-library"
for k in "$PK"/brand-kits/*/; do link "${k%/}" "$HOME/projects/brand-kits/$(basename "$k")"; done
mkdir -p "$HOME/.local/bin"; link "$PK/skill/motion-studio-id/scripts/ms" "$HOME/.local/bin/ms"
case ":$PATH:" in *":$HOME/.local/bin:"*) ;; *) echo "  tambahkan ke PATH: export PATH=\"\$HOME/.local/bin:\$PATH\"";; esac

say "5/6 HyperFrames (CLI dipanggil lewat npx, versi terkunci 0.10.10)"
# HyperFrames menolak ~/.cache yang bisa ditulis grup/lain (umask 002, default banyak Ubuntu)
mkdir -p "$HOME/.cache"
if [ -O "$HOME/.cache" ] && [ -n "$(find "$HOME/.cache" -maxdepth 0 -perm /022)" ]; then chmod go-w "$HOME/.cache"; echo "  chmod go-w ~/.cache"; fi
npx --yes hyperframes@0.10.10 --version || { echo "HyperFrames gagal jalan"; exit 1; }
npx --yes hyperframes@0.10.10 browser ensure >/dev/null || { echo "Chrome HyperFrames gagal diunduh"; exit 1; }
echo "  Skill resmi HyperFrames (hyperframes, hyperframes-cli, media-use, reverse-any-video) dipasang oleh PEMILIK agent:"
echo "  npx hyperframes skills update hyperframes hyperframes-cli hyperframes-registry media-use reverse-any-video"

if [ "$FULL" = 1 ]; then
  say "5b/6 bedah referensi lanjutan"
  V="$HOME/.local/share/video-sharingan"
  if [ ! -d "$V" ]; then git clone -q https://github.com/nikolasfaria/video-sharingan "$V" && git -C "$V" checkout -q c7c2458
    python3 -m venv "$V/venv" && "$V/venv/bin/pip" install -q -r "$V/requirements.txt"; fi
  R="$HOME/.local/share/rea-video"
  if [ ! -d "$R" ]; then git clone -q https://github.com/JuneYaooo/rea-video "$R/src" && git -C "$R/src" checkout -q cf12cc7
    python3 -m venv "$R/venv" && "$R/venv/bin/pip" install -q "$R/src[ocr]" \
      && "$R/venv/bin/pip" uninstall -q -y opencv-python && "$R/venv/bin/pip" install -q --force-reinstall --no-deps "opencv-python-headless>=4.8,<5"; fi
fi

say "6/6 uji"
bash "$PK/skill/motion-studio-id/scripts/env_probe.sh" || true
bash "$PK/skill/motion-studio-id/scripts/cam3d_selftest.sh"
echo; echo "SELESAI. Agent mulai dari: $PK/AGENTS.md"
