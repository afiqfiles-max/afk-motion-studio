#!/usr/bin/env python3
"""fixture kamera 3D (scripts/cam3d_selftest.sh): tiga lapis kotak warna, kamera geser x -300 linear 0.2-1.8 dtk.
Proyeksi: lapis di z bergeser x * P / (P - z) di layar -> depan (z 500) 1,83x, tengah 1x, belakang (z -600) 0,65x."""
import sys, os
sys.path.insert(0, os.path.expanduser('~/.claude/skills/motion-studio-id/lib'))
import motion_kit as K
K.init(__file__, brand='biru', total=2.0)
from motion_kit import *

def box(c, x, y):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:160px;height:160px;background:{c}"></div>'

def s0():
    layers = (LAYER('s0-back', -600, box('#ff0000', 300, 500)) + LAYER('s0-mid', 0, box('#00ff00', 460, 880))
              + LAYER('s0-front', 500, box('#0000ff', 620, 1260)))
    # y memakai speed ramp: progres 0.25 -> 0.4, 0.5 -> 0.5 (MotionRig.RAMPS.slowmo)
    js = CAM3D_JS(1100) + ('CAM("#s0-cam", [[0.2, 1.6, { x: -300 }, "none"]]);\n'
                           'CAM("#s0-cam", [[0.2, 1.6, { y: -200 }, "ramp:slowmo"]]);\n')
    scene('s0', 0, 2.0, 'light', STAGE3D('s0', layers), js)

if __name__ == '__main__':
    os.makedirs(f'{K.ROOT}/compositions', exist_ok=True)
    s0()
    K.index([], title='cam3d fixture', vo=None, motion_blur='off')
    print('ok')
