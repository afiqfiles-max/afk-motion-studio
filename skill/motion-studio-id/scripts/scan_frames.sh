#!/usr/bin/env bash
# scan_frames.sh <project-dir> [--every 1] | --mark-reviewed | --status
# Pindai wajib sebelum render: snapshot tiap N detik (default 1) → lembar kontak 4x3 berlabel waktu
# di <project>/build/scan/sheet-NN.jpg. Stempel = hash index.html + compositions/*.html.
#
#   scan_frames.sh <proj>                  buat lembar kontak (stempel SCANNED)
#   scan_frames.sh <proj> --mark-reviewed  tandai SUDAH DIBACA SEMUA lembar (stempel REVIEWED).
#                                          Jalankan hanya setelah tiap sheet dibuka dengan Read dan dicek
#                                          dengan daftar cek di SKILL.md (tabrakan, kepotong, kosong, bocor).
#   scan_frames.sh <proj> --status         exit 0 bila REVIEWED cocok dengan sumber sekarang, 1 bila basi
#
# Kenapa: PTN Unggul v1-v3 lolos gerbang otomatis tapi cacat visual (logo kepotong, ornamen menimpa
# teks, laptop hilang) karena pindai frame jarang dan opsional. Sumber berubah = stempel basi = scan ulang.
set -uo pipefail
P=$(cd "${1:?pakai: scan_frames.sh <project-dir> [--every N|--mark-reviewed|--status]}" && pwd) || exit 2
shift; MODE=scan; EVERY=1
while [ $# -gt 0 ]; do case "$1" in
  --every) EVERY=$2; shift 2;; --mark-reviewed) MODE=mark; shift;; --status) MODE=status; shift;; *) echo "opsi tak dikenal: $1"; exit 2;; esac; done
cd "$P"; S=build/scan; mkdir -p "$S"
hash_src() { cat index.html compositions/*.html 2>/dev/null | sha256sum | cut -c1-16; }
H=$(hash_src)

case $MODE in
status)
  r=$(cat "$S/REVIEWED" 2>/dev/null)
  if [ "$r" = "$H" ]; then echo "SCAN OK: lembar kontak sudah dibaca untuk sumber $H"; exit 0; fi
  echo "SCAN BASI: sumber $H, REVIEWED '${r:-belum ada}'. Jalankan scan_frames.sh $P lalu baca semua sheet"; exit 1;;
mark)
  s=$(cat "$S/SCANNED" 2>/dev/null)
  [ "$s" = "$H" ] || { echo "lembar kontak basi atau belum ada (SCANNED '${s:-}' vs sumber $H). Scan ulang dulu"; exit 1; }
  echo "$H" > "$S/REVIEWED"; echo "REVIEWED $H ($(ls $S/sheet-*.jpg | wc -l) sheet)"; exit 0;;
esac

HF=$(grep -o 'hyperframes@[0-9][0-9.]*' package.json 2>/dev/null | head -1); HF=${HF:-hyperframes}
DUR=$(python3 - <<'EOF'
import re
s=open('index.html').read()
m=re.search(r'data-composition-id[^>]*data-duration="([\d.]+)"',s) or re.search(r'data-duration="([\d.]+)"',s)
print(m.group(1) if m else '')
EOF
)
[ -n "$DUR" ] || { echo "durasi root tidak terbaca dari index.html"; exit 2; }
AT=$(python3 -c "d=float('$DUR');e=float('$EVERY');n=int(d//e);print(','.join(f'{min(i*e+0.04,d-0.05):.2f}' for i in range(n+1)))")
rm -f "$S"/sheet-*.jpg "$S/REVIEWED" "$S/SCANNED"
out=$(npx --yes "$HF" snapshot --at "$AT" 2>&1) || { echo "$out" | tail -5; exit 2; }
DIR=$(dirname "$(echo "$out" | grep -o '/[^ ]*contact-sheet[-0-9]*\.jpg' | tail -1)")
[ -d "$DIR" ] || { echo "folder snapshot tidak ketemu"; echo "$out" | tail -5; exit 2; }
~/.local/share/motion-studio/venv/bin/python -I - "$DIR" "$S" <<'EOF'
import sys, glob, re
from PIL import Image, ImageDraw, ImageFont
src, dst = sys.argv[1], sys.argv[2]
fr = sorted(glob.glob(src + '/frame-*-at-*.png'), key=lambda p: float(re.search(r'-at-([\d.]+)s', p).group(1)))
try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
except Exception: font = ImageFont.load_default()
C, R = 4, 3
if not fr: sys.exit("tidak ada frame snapshot")
w0, h0 = Image.open(fr[0]).size  # sel ikut rasio frame (dulu dipaksa 360x640: 4:3/16:9 jadi gepeng)
TW = 360 if h0 > w0 else 480; TH = round(TW * h0 / w0)
for k in range(0, len(fr), C * R):
    sheet = Image.new('RGB', (C * TW + (C + 1) * 8, R * (TH + 44) + 8), (20, 20, 20)); d = ImageDraw.Draw(sheet)
    for i, p in enumerate(fr[k:k + C * R]):
        t = re.search(r'-at-([\d.]+)s', p).group(1)
        im = Image.open(p).convert('RGB').resize((TW, TH)); x = 8 + (i % C) * (TW + 8); y = 8 + (i // C) * (TH + 44)
        sheet.paste(im, (x, y + 40)); d.text((x, y + 4), f'{float(t):.2f}s', fill=(255, 230, 0), font=font)
    sheet.save(f'{dst}/sheet-{k // (C * R):02d}.jpg', quality=88)
print(f'{len(fr)} frame -> {(len(fr) + C * R - 1) // (C * R)} sheet di {dst}')
EOF
rm -rf "$DIR"  # frame mentah tidak disimpan (±70 MB per scan); sheet sudah cukup
echo "$H" > "$S/SCANNED"
echo "Baca SEMUA $S/sheet-*.jpg dengan Read, catat cacat per detik, lalu: scan_frames.sh $P --mark-reviewed"
