#!/usr/bin/env python3
"""ref-skin: SkinCorner.lean's vertex cube (centred at (0, 0, R-1)) in ofHull R 4 for larger R, by the exhaustive
per-cell check of capped.fixed_by_every_pattern (oracle.step). python3 research/blast/ref-skin/vertex_z.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from still_ring import Run  # noqa: E402
from capped import coin_nbrs, fixed_by_every_pattern  # noqa: E402

for R in (13, 15, 17):
    r = Run(R, 4)
    c = (0, 0, R - 1)
    cells = [(c[0] + dx, c[1] + dy, c[2] + dz) for dx, dy, dz in
             ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
    ok, why = fixed_by_every_pattern(r, r.state(cells), coin_nbrs(r))
    print(f"R={R} d=4: real {len(r.real)}, coins {len(r.coin)}; cube at (0,0,{R - 1}) fixed by every coin pattern: {ok}")
