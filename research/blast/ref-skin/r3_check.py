#!/usr/bin/env python3
"""ref-skin: SkinDepthSmall.lean's remark "at R = 3 with d = 3, 'layers 1 and 2 dead' is closed": every state of
ofHull 3 3 with depths 1 and 2 dead, under every coin pattern, one oracle.step: are depths 1 and 2 still dead?
  python3 research/blast/ref-skin/r3_check.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from skin_ref import hull_skin, HullStepper  # noqa: E402
real, coin = hull_skin(3, 3)
face = sorted(real[0]); rest = sorted(real[1] | real[2]); R = face + rest; C = sorted(coin[0] | coin[1])
st = HullStepper(3, R, C)
F = len(face); bad = 0
for x in range(1 << F):
    for w in range(1 << len(C)):
        y = st.next(x, w)
        if y >> F:
            bad += 1
print(f"hull 3 3: face {F}, layers 1-2 {len(rest)} cells, coins {len(C)}; states with layers 1-2 dead x coin patterns: "
      f"{(1 << F) * (1 << len(C))}; transitions that make a cell of layers 1-2 alive: {bad}")
