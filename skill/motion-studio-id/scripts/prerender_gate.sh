#!/usr/bin/env bash
# prerender_gate.sh <project_dir>
# Gerbang otomatis sebelum render panjang. Gagal (exit 1) bila ada error nyata; mencetak daftar manual.
set -u
P="${1:?usage: prerender_gate.sh <project_dir>}"; cd "$P" || exit 2; FAIL=0
H=index.html
[ -f "$H" ] || { echo "tidak ada index.html"; exit 2; }
echo "== 0. Q&A gate"
[ -f build/BRIEF.md ] && echo "  BRIEF.md ada" || { echo "  build/BRIEF.md TIDAK ADA: Q&A gate (SKILL.md §0) dilewati"; FAIL=1; }
grep -qiE "aset" build/BRIEF.md 2>/dev/null && echo "  BRIEF memuat jawaban aset" || { echo "  BRIEF.md belum memuat jawaban soal aset (Q&A butir 4)"; FAIL=1; }
grep -qE "^[[:space:]]*Palet:[[:space:]]*[^[:space:]@]" build/BRIEF.md 2>/dev/null && echo "  BRIEF memuat baris Palet: (satu palet, bersumber brand/brief/tema)" || { echo "  BRIEF.md belum punya baris 'Palet: <hex...> (sumber: ...)' (ATURAN PALET, references/style-library.md)"; FAIL=1; }
[ -f build/SPEC.md ] && echo "  SPEC.md ada" || { echo "  build/SPEC.md TIDAK ADA: kunci desain (palet, tipe, rantai objek, kamera) ditulis SEBELUM kode"; FAIL=1; }
[ -f FACTS.md ] && echo "  FACTS.md ada" || { echo "  FACTS.md (di ROOT proyek, bukan build/) TIDAK ADA: klaim naskah dan klaim visual belum dicek"; FAIL=1; }
[ -f build/ASET_VALID.md ] && echo "  ASET_VALID.md ada" || { echo "  build/ASET_VALID.md TIDAK ADA: lokasi dan lisensi foto luar belum divalidasi"; FAIL=1; }
{ [ -f assets/sources.json ] || [ -f assets/raw/ext/region/cands.json ]; } && echo "  sumber aset internet tercatat" || { echo "  assets/sources.json (di assets/, bukan build/) TIDAK ADA: catat aset internet baru (SKILL 1b)"; FAIL=1; }
left=$(grep -l "@@ISI" build/BRIEF.md build/SPEC.md build/ASET_VALID.md FACTS.md CREDITS.md STYLE.md 2>/dev/null || true)
[ -z "$left" ] && echo "  templat terisi (tanpa @@ISI)" || { echo "  TEMPLAT BELUM DIISI (@@ISI): $(echo $left)"; FAIL=1; }
echo "== 1. salinan terlarang / sisa"
for w in "Ilustrasi" "ILUSTRASI" "Lorem" "TODO" "placeholder" "@@ISI"; do c=$(grep -c "$w" "$H" || true); [ "$c" != 0 ] && { echo "  ADA '$w' ($c)"; FAIL=1; }; done
echo "== 2. aset yang dirujuk ada"
grep -oE '(src|href)="assets/[^"]+"|url\("assets/[^"]+"\)' "$H" | sed -E 's/^(src|href)="//; s/^url\("//; s/"\)?$//' | sort -u | while read -r f; do [ -e "$f" ] || { echo "  HILANG: $f"; echo 1 > /tmp/.pg_fail; }; done
[ -f /tmp/.pg_fail ] && { FAIL=1; rm -f /tmp/.pg_fail; }
echo "== 2b. footage HDR (HLG/PQ) memicu render 'HDR layered composite': overlay DOM HILANG (lessons O9)"
grep -oE 'src="assets/[^"]+\.(mp4|mov|webm|m4v)"' "$H" | sed -E 's/^src="//; s/"$//' | sort -u | while read -r f; do
  [ -f "$f" ] || continue; tr=$(ffprobe -v error -select_streams v:0 -show_entries stream=color_transfer -of default=nw=1:nk=1 "$f" 2>/dev/null)
  case "$tr" in arib-std-b67|smpte2084) echo "  HDR ($tr): $f -> tonemap ke bt709 (lessons O9) lalu render --sdr"; echo 1 > /tmp/.pg_hdr;; esac; done
[ -f /tmp/.pg_hdr ] && { FAIL=1; rm -f /tmp/.pg_hdr; } || echo "  tidak ada footage HDR"
echo "== 2c. SFX/musik tidak menutupi kata VO (sfx_guard.py, pita bicara 300-4000 Hz)"
"${MS_HOME:-$HOME/.local/share/motion-studio}/venv/bin/python" "$(dirname "$(readlink -f "$0")")/sfx_guard.py" . | sed 's/^/  /'
[ "${PIPESTATUS[0]}" = 0 ] || { echo "  turunkan data-volume di build/gen.py sesuai saran, ms gen, ulang gate"; FAIL=1; }
echo "== 3. CREDITS dan STYLE"
[ -f CREDITS.md ] || { echo "  CREDITS.md tidak ada"; FAIL=1; }
n=$(grep -ciE "cc0|ambientcg|wikimedia|openverse|polyhaven|unsplash|pexels|lucide|tabler|OFL|SIL" CREDITS.md 2>/dev/null || echo 0); echo "  sumber luar tercatat (baris): $n (minimal 4)"; [ "$n" -lt 4 ] && FAIL=1
[ -f STYLE.md ] || echo "  (STYLE.md tidak ada: wajib bila ada video/gambar referensi)"
echo "== 4. npx hyperframes check (safe-zone reels)"
npx hyperframes check --safe-zone=reels --json >/dev/null 2>&1
python3 - <<'PY' || FAIL=1
import json,glob,os,sys
ps=sorted(glob.glob('.hyperframes/artifacts/checks/*.json'),key=os.path.getmtime)
if not ps: print('  tidak ada laporan check'); sys.exit(1)
d=json.load(open(ps[-1])); bad=0
print('  ok =',d['ok'])
from collections import Counter
for sec in ['lint','runtime','layout','contrast','craft','audio']:
    fs=d[sec].get('findings',[]); c=Counter((f['severity'],f['code']) for f in fs)
    for (sev,code),n in sorted(c.items()):
        if sev=='error': bad=1
        if sev in('error','warning'): print(f'  [{sec}] {sev} {code} x{n}')
    for f in fs:
        if f['severity']=='error': print('     ->',f['code'],f['message'][:120],f.get('selector'),f.get('time'))
sys.exit(1 if bad or not d['ok'] else 0)
PY
echo "  (tiap peringatan: false-positive dengan alasan, atau perbaiki. Jangan abaikan kategori)"
S="$(dirname "$0")"
echo "== 5. audit tabrakan DOM tiap 0.25 s (layout_audit.sh)"
# Teks vs teks/kartu/gambar(alpha)/ornamen, kartu & logo keluar frame atau terpotong wadah.
# Elemen yang SENGAJA ditimpa: beri data-qc-ignore + komentar alasan di HTML, jangan matikan langkah ini.
bash "$S/layout_audit.sh" . 2>&1 | grep -E '^(ERROR|[0-9]+ sampel)|gagal|tidak' | sed 's/^/  /'
[ "${PIPESTATUS[0]}" = 0 ] || { echo "  audit tabrakan GAGAL: lihat build/qc/layout_audit.json, cek frame-nya, perbaiki"; FAIL=1; }
echo "== 6. pindai frame tiap 1 s sudah DIBACA (scan_frames.sh)"
bash "$S/scan_frames.sh" . --status | sed 's/^/  /'
[ "${PIPESTATUS[0]}" = 0 ] || FAIL=1
echo "== 7. centang manual (lihat references/lessons-detail.md §C)"
cat <<'TXT'
  [ ] tiap sheet build/scan dibaca: tabrakan, kepotong, properti cutout hilang, elemen bocor sebelum masuk
  [ ] cutout karakter baru lolos cutout_guard.py (laptop/buku/HP tidak hilang)
  [ ] teks diukur (tidak terpotong/menabrak), tidak ada objek menimpa wajah
  [ ] kamera bergerak tiap <=3 s, ornamen latar hidup, >=2 adegan 3D
  [ ] blur karakter hanya bila ada objek yang menimpa dada/wajah
  [ ] CTA: karakter positif, URL/kontak benar, tanpa label Ilustrasi
  [ ] aset luar >=4 di CREDITS, STYLE.md ada bila ada referensi
  [ ] semua perbaikan dikumpulkan, hanya SATU render per ronde
TXT
if [ "$FAIL" = 0 ]; then echo "GERBANG OTOMATIS: LOLOS (centang manual tetap wajib)"; exit 0; fi
echo "GERBANG OTOMATIS: GAGAL. Jangan render sebelum semua GAGAL di atas beres (PTN Unggul 2026-11-26: gerbang dilewati = cacat lolos ke Afiq)."
exit 1
