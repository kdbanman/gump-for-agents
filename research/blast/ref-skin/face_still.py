#!/usr/bin/env python3
"""ref-skin: notes/skin.md section 3 says "with all coins tails the 18-cell hull face R = 5 has 7 one-layer still
lifes (three rings among them)".  Count the non-empty subsets S of the face of hull 5 d (any d >= 1) with every other
real cell dead and every coin tails that are fixed.

  python3 research/blast/ref-skin/face_still.py

A face cell's neighbours outside the face layer are at depth >= 1 (dead) or outside the hull (dead), and a cell at
depth >= 1 has at most 3 face neighbours (T1), so nothing is born below: S is fixed iff the face layer is fixed.
The count is by a vectorised stepper on the face alone (neighbour lists from oracle.offsets), checked first against
oracle.step on 300 random subsets (and a mutant that drops one neighbour must fail).
"""
import os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from skin_ref import hull_layer, orient, oracle  # noqa: E402
from still_ring import Run  # noqa: E402


def main(R=5):
    face = sorted(hull_layer(R, 0))
    F = len(face)
    pos = {p: i for i, p in enumerate(face)}
    nb = [[pos[q] for q in (tuple(p[i] + o[i] for i in range(3)) for o in oracle.offsets(orient(p))) if q in pos]
          for p in face]

    def step_masks(xs, nbl):
        cnt = np.zeros((F, len(xs)), np.int8)
        bits = np.array([(xs >> i) & 1 for i in range(F)], np.int8)
        for i in range(F):
            for j in nbl[i]:
                cnt[i] += bits[j]
        alive = bits == 1
        nxt = np.where(alive, (cnt >= 3) & (cnt <= 5), (cnt == 4) | (cnt == 5))
        out = np.zeros(len(xs), np.int64)
        for i in range(F):
            out |= nxt[i].astype(np.int64) << i
        return out

    # validation against oracle.step on the whole skin (coins tails, every other cell dead)
    r = Run(R, 1)
    rng = np.random.default_rng(5)
    xs = rng.integers(0, 1 << F, 300)
    mine = step_masks(xs, nb)
    busy = max(range(F), key=lambda i: len(nb[i]))
    nbm = [list(l) for l in nb]
    nbm[busy][0] = next(j for j in range(F) if j not in nb[busy] and j != busy)   # one neighbour swapped
    mut = step_masks(xs, nbm)
    bad = badm = 0
    for x, y, ym in zip(xs, mine, mut):
        cells = [face[i] for i in range(F) if (int(x) >> i) & 1]
        h = r.state(cells)
        n = oracle.step(h, r.m)
        yo = sum(1 << i for i in range(F) if n[tuple((v + r.c) % r.N for v in face[i])])
        bad += yo != int(y)
        badm += yo != int(ym)
    print(f"face of hull {R}: {F} cells; vectorised face stepper vs oracle.step on 300 subsets: {bad} differences; "
          f"mutant: {badm}")
    allx = np.arange(1 << F, dtype=np.int64)
    fixed = []
    for lo in range(0, 1 << F, 1 << 14):
        blk = allx[lo:lo + (1 << 14)]
        y = step_masks(blk, nb)
        fixed += [int(v) for v in blk[y == blk] if v]
    print(f"non-empty fixed subsets: {len(fixed)}; sizes {sorted(bin(v).count('1') for v in fixed)}")


if __name__ == "__main__":
    main()
