#!/usr/bin/env python3
"""ref-skin: lives of the skin `hull 5 4` (coins 0.42, soup 0.35) that neither die nor reach a firewall within
GMAX generations: what are they?

  python3 research/blast/ref-skin/capped.py [LIVES] [SEED] [GMAX]

For each such life, the state x at GMAX is tested exactly for being fixed by EVERY coin pattern: a real cell's
next state depends on x and on its own coin neighbours only (at most three: ofHull_three), so it suffices to step
(oracle.step) every real cell under each of the <= 8 patterns of its own coins, all other coins tails.
"""
import os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from skin_ref import oracle  # noqa: E402
from still_ring import Run  # noqa: E402


def coin_nbrs(r):
    cs = {p: j for j, p in enumerate(r.coin)}
    out = []
    for p in r.real:
        a = [v % 2 for v in p].index(1)
        out.append([cs[q] for q in (tuple(p[i] + o[i] for i in range(3)) for o in oracle.offsets(a)) if q in cs])
    return out


def fixed_by_every_pattern(r, h, cn):
    """True iff every coin pattern sends the real state of h to itself."""
    realcells = r.real
    for i, p in enumerate(realcells):
        u = tuple((v + r.c) % r.N for v in p)
        k = len(cn[i])
        assert k <= 3
        for b in range(1 << k):
            g = h.copy()
            g[~r.realmask] = 0
            for t, j in enumerate(cn[i]):
                if (b >> t) & 1:
                    g[tuple((v + r.c) % r.N for v in r.coin[j])] = 1
            n = oracle.step(g, r.m)
            if n[u] != h[u]:
                return False, (p, b)
    return True, None


def main():
    lives = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 11
    gmax = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
    r = Run(5, 4)
    cn = coin_nbrs(r)
    print(f"hull 5 4: real {len(r.real)}, coins {len(r.coin)}, coin neighbours per real cell "
          f"{sorted(set(len(c) for c in cn))}")
    fix = r.ix(r.face)
    below = [p for p in r.real if p not in r.face]
    bix = r.ix(below)
    layers = {}
    for p in r.real:
        layers.setdefault(sum(p), []).append(p)
    rng = np.random.default_rng(seed)
    stats = {"death": 0, "firewall": 0, "capped": 0}
    for life in range(lives):
        h = r.state([p for p in r.real if rng.random() < 0.35])
        t = 0
        while True:
            h = r.gen(h, rng, 0.42); t += 1
            if h[fix].sum() == 0:
                stats["death"] += 1; break
            if h[bix].sum() == 0:
                stats["firewall"] += 1; break
            if t >= gmax:
                stats["capped"] += 1
                pops = {s: int(h[r.ix(layers[s])].sum()) for s in sorted(layers, reverse=True)}
                ok, why = fixed_by_every_pattern(r, h, cn)
                live = sorted(p for p in r.real if h[tuple((v + r.c) % r.N for v in p)])
                print(f"  life {life}: alive at {gmax}, layer populations {pops}; fixed by every coin pattern: {ok}"
                      f"{'' if ok else ' (moved: cell %s by pattern %d)' % why}")
                print(f"     live cells: {live}")
                break
    print(f"{lives} lives: {stats}")


if __name__ == "__main__":
    main()
