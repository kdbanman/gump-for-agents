#!/usr/bin/env python3
"""ref-skin: two questions about `ofHull R d` that the Lean files do not ask.

  python3 research/blast/ref-skin/rim_freeze.py rim      # ofHull's cells against the measured chains A and B
  python3 research/blast/ref-skin/rim_freeze.py freeze   # d = 4: do lives from a soup end frozen (face alive forever)?

rim: research/blast/density/README.md, third task section 2: column A = coins at depth >= d under the watched face
and >= 3 under each of the other seven faces; column B = coins at depth >= d under every face; all eight faces are
real and another face's death ends a life.  `ofHull R d` (SkinFaces.lean) = real at depth < d under the watched face,
coins at depth d and d + 1 under it (rim included), no other face.  Counts of the cells where they differ.

freeze: the skin `hull R 4` (built here, stepped by oracle.step), coins of bias 0.42 every generation, lives from a
soup of density 0.35 on the real cells.  A life ends when the face is empty (death) or when the three real layers
under the face are all dead while the face lives (a firewall, Layered.next_of_firewall: from then on the face
evolves alone, as if every coin showed tails).  After a firewall the face is run alone until it dies or repeats.
A frozen life is an exhibited path of positive probability from the soup state to a state whose face never dies.
"""
import os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from skin_ref import hull_layer, is_cell, oracle  # noqa: E402
from still_ring import Run  # noqa: E402

DIAGS = [(a, b, c) for a in (1, -1) for b in (1, -1) for c in (1, -1)]


def depth(p, R, dg):
    return (R - (dg[0] * p[0] + dg[1] * p[1] + dg[2] * p[2])) // 2


def rim():
    for R in (9, 11):
        hull = [p for j in range(R + 1) for p in hull_layer(R, j)]
        hull = [p for p in hull if abs(p[0]) + abs(p[1]) + abs(p[2]) <= R]
        allc = set()
        for x in range(-R, R + 1):
            for y in range(-R, R + 1):
                for z in range(-R, R + 1):
                    if abs(x) + abs(y) + abs(z) <= R and is_cell((x, y, z)):
                        allc.add((x, y, z))
        w = (1, 1, 1)
        others = [dg for dg in DIAGS if dg != w]
        for d in (1, 2, 3, 4):
            real_L = {p for p in allc if depth(p, R, w) < d}
            coin_L = {p for p in allc if depth(p, R, w) in (d, d + 1)}
            NA = {p for p in allc if depth(p, R, w) >= d and all(depth(p, R, f) >= 3 for f in others)}
            NB = {p for p in allc if all(depth(p, R, f) >= d for f in DIAGS)}
            # cells read by a real cell of ofHull
            read = set()
            for p in real_L:
                a = [v % 2 for v in p].index(1)
                for o in oracle.offsets(a):
                    q = tuple(p[i] + o[i] for i in range(3))
                    if q in allc:
                        read.add(q)
            cA = coin_L - NA       # coins in ofHull, real gump cells in column A
            cB = coin_L - NB
            readers_A = sum(1 for p in real_L if any(tuple(p[i] + o[i] for i in range(3)) in cA
                                                     for o in oracle.offsets([v % 2 for v in p].index(1))))
            readers_B = sum(1 for p in real_L if any(tuple(p[i] + o[i] for i in range(3)) in cB
                                                     for o in oracle.offsets([v % 2 for v in p].index(1))))
            rB = {p for p in allc if any(depth(p, R, f) < d for f in DIAGS)}
            print(f"R={R} d={d}: ofHull real {len(real_L)}, coins {len(coin_L)}; of those coins, real in A: {len(cA)}, "
                  f"real in B: {len(cB)}; ofHull real cells reading one of them: A {readers_A}, B {readers_B}; "
                  f"ofHull real cells that are coins in B: {len(real_L & NB)}")


def freeze(R=5, lives=300, seed=1, maxgen=20000):
    r = Run(R, 4)
    face = r.face
    below = [p for p in r.real if p not in face]
    fix, bix = r.ix(face), r.ix(below)
    rng = np.random.default_rng(seed)
    out = {"death": 0, "firewall_then_death": 0, "frozen": 0, "cap": 0}
    lens = []
    example = None
    for life in range(lives):
        h = r.state([p for p in r.real if rng.random() < 0.35])
        t = 0
        while True:
            h = r.gen(h, rng, 0.42); t += 1
            if h[fix].sum() == 0:
                out["death"] += 1; lens.append(t); break
            if h[bix].sum() == 0:
                # firewall: the face alone, coins irrelevant (tails)
                seen = {}
                g = h.copy(); k = 0; fate = None
                while fate is None:
                    key = g[fix].tobytes()
                    if g[fix].sum() == 0:
                        fate = "firewall_then_death"
                    elif key in seen:
                        fate = "frozen"
                    else:
                        seen[key] = k
                        g = r.gen(g, rng, 0.0); k += 1
                        assert g[bix].sum() == 0
                out[fate] += 1
                if fate == "frozen":
                    period = k - seen[g[fix].tobytes()]
                    if example is None:
                        example = (life, t, int(h[fix].sum()), period,
                                   sorted(face[i] for i in range(len(face)) if h[fix][i]))
                else:
                    lens.append(t + k)
                break
            if t >= maxgen:
                out["cap"] += 1; break
    print(f"hull R={R} d=4, {lives} lives from a 0.35 soup, coins 0.42: {out}; mean length of ended lives "
          f"{np.mean(lens):.1f}")
    if example:
        print(f"  first frozen life: life {example[0]}, firewall at generation {example[1]}, face {example[2]} cells "
              f"alive, then period {example[3]}: {example[4]}")


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("rim", "all"):
        rim()
    if what in ("freeze", "all"):
        freeze(5, 300, 1)
        freeze(7, 100, 2)
