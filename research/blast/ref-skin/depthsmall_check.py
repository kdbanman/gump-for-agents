#!/usr/bin/env python3
"""ref-skin: SkinDepthSmall.lean's witness cells at R = 5, 7 under oracle.step, all coins heads:
W1: face alive, every other real cell dead -> (-1, 0, R-1) born (d = 2), (-2, 1, R-3) born (d = 3);
W2 (d = 3): face and layer 2 alive, layer 1 dead -> (-1, 0, R-1) born.
  python3 research/blast/ref-skin/depthsmall_check.py"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from still_ring import Run  # noqa: E402
heads = lambda g, n: np.ones(n, bool)
for R in (5, 7):
    for d, cell in ((2, (-1, 0, R - 1)), (3, (-2, 1, R - 3))):
        r = Run(R, d)
        layers = {}
        for p in r.real:
            layers.setdefault((R - sum(p)) // 2, []).append(p)
        n = r.gen(r.state(layers[0]), None, heads)
        u = tuple((v + r.c) % r.N for v in cell)
        print(f"R={R} d={d}: W1 cell {cell} in layer {(R - sum(cell)) // 2}, real: {cell in r.real}, born: {bool(n[u])}")
        if d == 3:
            c2 = (-1, 0, R - 1)
            n = r.gen(r.state(layers[0] + layers[2]), None, heads)
            u = tuple((v + r.c) % r.N for v in c2)
            print(f"R={R} d=3: W2 cell {c2} in layer {(R - sum(c2)) // 2}, born: {bool(n[u])}")
