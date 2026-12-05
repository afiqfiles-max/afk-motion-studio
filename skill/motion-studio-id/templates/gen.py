#!/usr/bin/env python3
"""Generator @@ISI judul (tanggal): ~/.local/share/motion-studio/venv/bin/python build/gen.py
-> compositions/*.html + index.html. Waktu = detik absolut di VO (assets/audio/vo.wav, build/vo/phrases.json).
Helper: build/motion_kit.py (salinan kit skill; uji kit: scripts/kit_selftest.sh). Kunci desain: build/SPEC.md."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motion_kit as K
K.init(__file__, brand='biru', total=0.0)   # @@ISI brand + durasi VO (ffprobe)
from motion_kit import *


def s0():
    body = f"""
      <div class="cam" id="s0-cam">
        {CHIP('LABEL', 80, 236, 0.1)}
        {SCR('frasa pembuka', 80, 300, 76, 0.5)}
        {BIG('kata kunci', 80, 392, fit('kata kunci', 900, 150), 1.0, cls='grad', hl=1.3)}
      </div>
      {star('s0', 960, 230, 44, B2, .8)}
"""
    js = 'gsap.set("#s0-cam", { transformOrigin: "540px 900px" });\ntl.to("#s0-cam", { scale: 1.04, duration: 4.5, ease: "sine.inOut" }, 0.01);\n'
    scene('s0', 0, 5.0, 'grid', body, js)


SFX = [  # (nama file di assets/sfx tanpa .mp3, detik, volume[, durasi])
    ('pop', 1.0, .3),
]

if __name__ == '__main__':
    K.run([s0], SFX, title='@@ISI judul')
