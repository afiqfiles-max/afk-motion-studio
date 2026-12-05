#!/usr/bin/env bash
# env_probe.sh — what is ready on this machine for motion-studio-id. Read-only.
MS=~/.local/share/motion-studio
ok(){ printf '  \033[32mOK\033[0m   %-22s %s\n' "$1" "$2"; }
no(){ printf '  \033[31mMISS\033[0m %-22s %s\n' "$1" "$2"; }
chk(){ if eval "$2" >/dev/null 2>&1; then ok "$1" "$(eval "$2" 2>&1 | head -1)"; else no "$1" "$3"; fi; }
echo "== motion-studio-id environment =="
chk node        "node --version"                                   "install Node 20+"
chk ffmpeg      "ffmpeg -version | head -1 | cut -d' ' -f1-3"     "apt install ffmpeg"
chk python-venv "$MS/venv/bin/python -c 'import faster_whisper,numpy,PIL,scipy;print(\"faster-whisper\",faster_whisper.__version__)'" \
                "python3 -m venv $MS/venv && $MS/venv/bin/pip install faster-whisper numpy pillow scipy"
chk playwright  "ls $MS/node_modules/playwright/package.json && echo playwright \$(node -p \"require('$MS/node_modules/playwright/package.json').version\")" \
                "cd $MS && npm i playwright && npx playwright install chromium-headless-shell"
chk icons       "ls -d $MS/node_modules/lucide-static $MS/node_modules/@tabler/icons $MS/node_modules/simple-icons | wc -l | sed 's/$/ icon packs/'" \
                "cd $MS && npm i lucide-static @tabler/icons simple-icons"
chk hyperframes "npx -y hyperframes@${HF_VERSION:-0.10.10} --version" "npx hyperframes (auto-installs)"
chk hf-chrome   "ls -d ~/.cache/hyperframes/chrome/chrome-headless-shell/*/ 2>/dev/null | grep -m1 ." "npx hyperframes browser ensure"
chk cache-perm  "[ ! -e ~/.cache ] || [ -z \"\$(find ~/.cache -maxdepth 0 -perm /022)\" ] && echo '~/.cache tidak bisa ditulis grup/lain'" "chmod go-w ~/.cache (HyperFrames menolak cache yang bisa ditulis grup)"
chk qc-gate      "ls ~/.claude/skills/motion-studio-id/scripts/final_delivery_gate.py" \
                "final_delivery_gate.py missing: QC gate unavailable"
echo "== hardware =="
echo "  RAM  : $(free -h | awk '/Mem:/{print $2" total, "$7" available"}')"
echo "  Disk : $(df -h ~ | awk 'NR==2{print $4" free"}')"
echo "  GPU  : $(nvidia-smi -L 2>/dev/null || echo 'none (software GL: render is slow, see budget table in SKILL.md)')"
echo "== brand kits =="
ls -1 ~/projects/brand-kits 2>/dev/null | sed 's/^/  /' || echo "  (none)"
