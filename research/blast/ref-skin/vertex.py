#!/usr/bin/env python3
"""ref-skin: debris that no coin reaches WITHOUT three dead real layers: the closed cube S6a at the octahedron's
vertex (R, 0, 0), three of its faces in the hull face and three one layer down.

  python3 research/blast/ref-skin/vertex.py

For hull R d (built here), the state "the six faces of the cube centred at (R-1, 0, 0) alive, every other real cell
dead" is tested exactly for being fixed by every coin pattern (capped.fixed_by_every_pattern: every real cell under
every pattern of its own <= 3 coin neighbours, oracle.step), and so is the six-cell ring of SkinGeom.lean.
"""
import os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from still_ring import Run, ring  # noqa: E402
from capped import coin_nbrs, fixed_by_every_pattern  # noqa: E402


def cube(R):
    c = (R - 1, 0, 0)
    return [(c[0] + 1, 0, 0), (c[0] - 1, 0, 0), (c[0], 1, 0), (c[0], -1, 0), (c[0], 0, 1), (c[0], 0, -1)]


def main():
    for R in (5, 7, 9, 11):
        for d in (2, 3, 4, 5):
            r = Run(R, d)
            cn = coin_nbrs(r)
            res = []
            for name, cells in (("vertex cube", cube(R)), ("ring", ring(R))):
                assert all(p in r.real for p in cells)
                h = r.state(cells)
                ok, why = fixed_by_every_pattern(r, h, cn)
                nface = sum(1 for p in cells if p in r.face)
                res.append(f"{name} ({nface} face cells): {'FIXED by every pattern' if ok else 'moved by some pattern'}")
            print(f"R={R} d={d}: " + "; ".join(res))


if __name__ == "__main__":
    main()
