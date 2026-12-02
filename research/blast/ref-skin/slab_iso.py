#!/usr/bin/env python3
"""ref-skin: is density/slabgeom.py's slab torus (H,K),(0,D) the Lean wrapped skin ofTorus H K D under
q = phi^-1(p) + (2,0,0), phi(p) = sigma(-p), sigma(a,b,c) = (b,c,a)?  Compares, cell by cell, the neighbour
classes (layer-1-relative depth and Lean class) of layers 0..3 against TLanes' table.
  python3 research/blast/ref-skin/slab_iso.py H K D"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "density"))
import slabgeom  # noqa: E402
from skin_ref import tclass  # noqa: E402
from tlife import TLanes  # noqa: E402


def to_lean(p):
    a, b, c = p                      # phi^-1(p) = -sigma^-1(p) = (-c, -a, -b)
    return (-c + 2, -a, -b)


def main(H, K, D, d=4):
    A, n, nbr = slabgeom.build(H, K, D)
    ln = TLanes(H, K, D, d)
    key = {}
    for idx, p in enumerate(ln.real + ln.coin):
        key[tclass(p, H, K, D)] = idx
    # slab cell id -> point
    pts = {}
    for l in range(8):
        for i in range(H):
            for j in range(D):
                k = l - i - j
                for a in range(3):
                    p = [2 * i, 2 * j, 2 * k]; p[a] += 1
                    pts[slabgeom.cid(l, i, j, a, H, K, D)] = tuple(p)
    bad = 0; checked = 0
    for cid_, p in pts.items():
        l = (sum(p) - 1) // 2
        if l >= d:
            continue
        q = to_lean(p)
        assert sum(q) == 1 - 2 * l
        me = key[tclass(q, H, K, D)]
        mine = sorted(int(v) for v in ln.nb[me])
        theirs = []
        for t in range(12):
            v = int(nbr[cid_, t])
            if v >= n:
                theirs.append(ln.A + ln.M); continue
            lv = v // (3 * H * D)
            if lv > d + 1:
                theirs.append(ln.A + ln.M); continue      # deeper coins: never read anyway
            theirs.append(key[tclass(to_lean(pts[v]), H, K, D)])
        bad += sorted(theirs) != mine
        checked += 1
    print(f"slab ({H},{K}),(0,{D}) vs ofTorus {H} {K} {D} {d}: {checked} real cells compared, {bad} neighbour lists differ")


if __name__ == "__main__":
    main(*map(int, sys.argv[1:4]))
