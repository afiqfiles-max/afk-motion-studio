#!/usr/bin/env bash
# new_project.sh — scaffold a HyperFrames project wired for motion-studio-id.
#   new_project.sh <dir> [--brand <nama>] [--format portrait|landscape|square] [--assets-from <proyek lama>]
# Result: HyperFrames blank project + lib/motion-rig.js + assets/{logo,fonts} from the brand kit
#         + assets/brand.json + assets/fonts.css (@font-face for every shipped font)
#         + build/motion_kit.py (salinan kit) + build/gen.py starter
#         + templat BRIEF/SPEC/ASET_VALID (build/), FACTS/CREDITS/STYLE (root), assets/sources.json [].
# Templat berisi penanda @@ISI: prerender_gate.sh GAGAL selama penanda masih ada (dokumen wajib diisi, bukan sekadar ada).
# --assets-from: salin assets/{fonts,icons,sfx,tex} dari proyek lama (mis. <proyek asal, tidak dibundel>).
set -euo pipefail
DIR="${1:?usage: new_project.sh <dir> [--brand name] [--format portrait|landscape|square]}"; shift
BRAND=""; FORMAT=portrait; FROM=""
while [ $# -gt 0 ]; do case "$1" in --brand) BRAND="$2"; shift 2;; --format) FORMAT="$2"; shift 2;; --assets-from) FROM="$2"; shift 2;; *) echo "unknown $1"; exit 2;; esac; done
SK="$(cd "$(dirname "$0")/.." && pwd)"
[ -e "$DIR/index.html" ] && { echo "refusing: $DIR already has index.html"; exit 1; }
HYPERFRAMES_SKIP_SKILLS=1 npx -y hyperframes init "$DIR" --resolution "$FORMAT" --non-interactive --skip-transcribe >/dev/null
mkdir -p "$DIR/lib" "$DIR/assets/icons" "$DIR/build"
cp "$SK/lib/motion-rig.js" "$DIR/lib/"
mkdir -p "$DIR/assets/fonts"; cp -n "$SK"/assets/fonts/*.otf "$SK"/assets/fonts/*.ttf "$DIR/assets/fonts/"   # font default kit (OFL), brand kit menimpa/menambah
if [ -n "$BRAND" ]; then
  K=~/projects/brand-kits/$BRAND; [ -f "$K/brand.json" ] || { echo "no brand kit $K"; exit 1; }
  cp -r "$K/logo" "$K/fonts" "$DIR/assets/"; cp "$K/brand.json" "$DIR/assets/"
  : > "$DIR/assets/fonts.css"
  for f in "$DIR"/assets/fonts/*.ttf; do
    b=$(basename "$f" .ttf); fam=${b%%-*}; [ "$fam" = JetBrainsMono ] && fam="JetBrains Mono"
    w=400; case "$b" in *-Medium) w=500;; *-SemiBold) w=600;; *-Bold) w=700;; *-ExtraBold) w=800;; *-Black) w=900;; *-VF) w="300 900";; esac
    printf '@font-face{font-family:"%s";src:url("assets/fonts/%s.ttf") format("truetype");font-weight:%s;font-display:block}\n' "$fam" "$b" "$w" >> "$DIR/assets/fonts.css"
  done
fi
T="$SK/templates"
cp "$SK/lib/motion_kit.py" "$DIR/build/motion_kit.py"
rsync -a --exclude __pycache__ "$SK/lib/styles/" "$DIR/build/styles/"   # kit gaya: from styles import _base as B, sNN_... as S
[ -e "$DIR/build/gen.py" ] || cp "$T/gen.py" "$DIR/build/gen.py"
for f in BRIEF SPEC ASET_VALID; do [ -e "$DIR/build/$f.md" ] || cp "$T/$f.md" "$DIR/build/$f.md"; done
for f in FACTS CREDITS STYLE; do [ -e "$DIR/$f.md" ] || cp "$T/$f.md" "$DIR/$f.md"; done
[ -e "$DIR/assets/sources.json" ] || echo '[]' > "$DIR/assets/sources.json"
if [ -n "$FROM" ]; then
  for d in fonts icons sfx tex; do [ -d "$FROM/assets/$d" ] && { mkdir -p "$DIR/assets/$d"; cp -rn "$FROM/assets/$d/." "$DIR/assets/$d/"; }; done
fi
[ -n "$BRAND" ] && sed -i "s/brand='biru'/brand='$BRAND'/" "$DIR/build/gen.py"
echo "isi semua @@ISI (grep -rn @@ISI $DIR --include=*.md --include=gen.py) SEBELUM menulis adegan"
echo "project: $DIR (format $FORMAT${BRAND:+, brand $BRAND})"
ls "$DIR" "$DIR/assets"
