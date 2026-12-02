#!/usr/bin/env python3
"""ref-skin: the successor's new claims (SkinHullFrozen.lean, SkinDepth.lean) against reference/oracle.py.

  python3 research/blast/ref-skin/succ_check.py

(a) SkinHullFrozen: the states Hull54Frozen.cells in hull 5 4 and Hull75Frozen.cells in hull 7 5 are fixed by every
    coin pattern (exhaustive: every real cell under every pattern of its own <= 3 coins) and alive in the face and in
    the band (the three real layers above the coins).
(b) SkinDepth witnesses, all coins heads, one oracle step: "face alive, every other real cell dead" gives a birth in
    the bottom real layer at d = 2, 3; at d = 3 "face and layer 2 alive, layer 1 dead" gives a birth in layer 1.
    Hull R = 5, 7, 9, 11 (the theorem needs R >= 9) and wrapped faces (1,0,1), (2,1,3), (3,0,2).
"""
import os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from skin_ref import oracle, TorusStepper, hull_skin, tclass, parse_eval  # noqa: E402
from still_ring import Run  # noqa: E402
from capped import coin_nbrs, fixed_by_every_pattern  # noqa: E402


def part_a():
    for (R, d), cells in (((5, 4), [(0, 0, 5), (0, 1, 4), (1, 0, 4), (-1, 0, 4), (0, -1, 4), (0, 0, 3)]),
                          ((7, 5), [(0, 3, 4), (0, 4, 3), (-1, 2, 4), (-1, 4, 2), (-2, 2, 3), (-2, 3, 2)])):
        r = Run(R, d)
        assert all(p in r.real for p in cells)
        h = r.state(cells)
        ok, why = fixed_by_every_pattern(r, h, coin_nbrs(r))
        depth = lambda p: (R - sum(p)) // 2
        face = sum(1 for p in cells if depth(p) == 0)
        band = sum(1 for p in cells if d - 3 <= depth(p) <= d - 1)
        n = oracle.step(h, r.m)
        print(f"(a) hull {R} {d}: {cells}: fixed by every coin pattern: {ok}; face cells {face}, band cells {band}; "
              f"a still life of the empty lattice: {(n == h).all()}")


def hull_witness(R, d):
    r = Run(R, d)
    layers = {}
    for p in r.real:
        layers.setdefault((R - sum(p)) // 2, []).append(p)
    out = []
    allheads = lambda g, n: np.ones(n, bool)
    h = r.state(layers[0])
    n = r.gen(h, None, allheads)
    out.append(f"face alive -> bottom layer {d - 1}: {int(n[r.ix(layers[d - 1])].sum())} births")
    if d == 3:
        h = r.state(layers[0] + layers[2])
        n = r.gen(h, None, allheads)
        out.append(f"face + layer 2 alive -> layer 1: {int(n[r.ix(layers[1])].sum())} births")
    return out


def torus_witness(lists, tag):
    real, coin = lists[tag]
    H, K, D, d = map(int, tag.split()[1:])
    st = TorusStepper(H, K, D, d, real, coin)
    n3 = 3 * H * D
    allw = (1 << len(coin)) - 1
    face = (1 << n3) - 1
    y = st.next(face, allw)
    out = [f"face alive -> bottom layer: {bin((y >> (n3 * (d - 1))) & face).count('1')} births"]
    if d == 3:
        x = face | (face << (2 * n3))
        y = st.next(x, allw)
        out.append(f"face + layer 2 alive -> layer 1: {bin((y >> n3) & face).count('1')} births")
    return out


def main():
    part_a()
    for R in (5, 7, 9, 11):
        for d in (2, 3):
            print(f"(b) hull {R} {d}: " + "; ".join(hull_witness(R, d)))
    lists = parse_eval()[0]
    for tag in ("torus 1 0 1 2", "torus 1 0 1 3", "torus 2 1 3 3", "torus 3 2 2 2", "torus 1 1 3 2"):
        print(f"(b) {tag}: " + "; ".join(torus_witness(lists, tag)))


if __name__ == "__main__":
    main()
