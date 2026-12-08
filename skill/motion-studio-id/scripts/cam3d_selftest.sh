#!/usr/bin/env bash
# cam3d_selftest.sh — uji fungsional kamera 3D motion_kit (LAYER/STAGE3D/CAM3D_JS) di browser HyperFrames sungguhan.
# Lolos bila: (1) frame awal = tata letak 2D yang didesain (skala kompensasi benar, galat <= 3 px);
# (2) geser kamera -300 px menghasilkan parallax sesuai proyeksi x*P/(P-z): depan 1,83x, tengah 1x, belakang 0,65x (galat <= 6%).
# (3) CAM dengan ease "ramp:slowmo" (MotionRig.speedRamp) mengikuti titik ramp: y -80 px di 0,6 dtk, -100 px di 1,0 dtk (galat <= 6 px).
# ±1 menit. Jalankan tiap LAYER/STAGE3D/CAM3D_JS atau speedRamp diubah.
set -euo pipefail
SK="$(cd "$(dirname "$0")/.." && pwd)"; PY=~/.local/share/motion-studio/venv/bin/python
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
mkdir -p "$T/build" "$T/assets"; cp "$SK/tests/cam3d_fixture/gen.py" "$T/build/gen.py"; mkdir -p "$T/lib"; cp "$SK/lib/motion-rig.js" "$T/lib/"
echo '{"name":"cam3d-selftest","private":true,"type":"module"}' > "$T/package.json"
echo '{"id":"cam3d-selftest","name":"cam3d-selftest"}' > "$T/meta.json"
$PY "$T/build/gen.py" >/dev/null
( cd "$T" && npx --yes hyperframes@${HF_VERSION:-0.10.10} snapshot --at 0.1,0.6,1.0,1.9 >/dev/null 2>&1 ) || { echo "CAM3D GAGAL: snapshot error"; exit 1; }
D=$(ls -d "$T"/.hyperframes/artifacts/snapshots/*/ | tail -1)
$PY - "$D" <<'PYEOF'
import sys, glob, numpy as np
from PIL import Image
def cx(img, ch):
    a = np.asarray(Image.open(img).convert('RGB')).astype(int)
    o = [c for c in range(3) if c != ch]
    m = (a[..., ch] > 200) & (a[..., o[0]] < 60) & (a[..., o[1]] < 60)
    ys, xs = np.nonzero(m)
    return (xs.mean(), ys.mean()) if len(xs) else (None, None)
fr = sorted(glob.glob(sys.argv[1] + 'frame-*.png'))
a, b = fr[0], fr[-1]
design = {0: (380, 580), 1: (540, 960), 2: (700, 1340)}   # pusat kotak di tata letak 2D
want = {0: 1100 / 1700, 1: 1.0, 2: 1100 / 600}
ok = True
for ch, nm in ((0, 'belakang'), (1, 'tengah'), (2, 'depan')):
    x0, y0 = cx(a, ch); x1, _ = cx(b, ch)
    if x0 is None or x1 is None:
        print(f'{nm}: kotak tidak terlihat'); ok = False; continue
    dx, dy = x0 - design[ch][0], y0 - design[ch][1]
    # t=0.1 belum ada gerak kamera (mulai 0.2)
    e0 = (dx * dx + dy * dy) ** .5
    r = (x0 - x1) / 300
    good = e0 <= 3 and abs(r / want[ch] - 1) <= .06
    ok &= good
    print(f'{nm}: awal galat {e0:.1f} px, geser {x0 - x1:.0f} px = {r:.2f}x (harus {want[ch]:.2f}x) {"OK" if good else "SALAH"}')
for f, want_dy in ((fr[1], -80), (fr[2], -100)):
    _, y0 = cx(a, 1); _, y1 = cx(f, 1)
    good = y1 is not None and abs((y1 - y0) - want_dy) <= 6
    ok &= good
    print(f'speed ramp: geser y {(y1 or 0) - y0:.0f} px (harus {want_dy}) {"OK" if good else "SALAH"}')
print('CAM3D OK' if ok else 'CAM3D GAGAL'); sys.exit(0 if ok else 1)
PYEOF
