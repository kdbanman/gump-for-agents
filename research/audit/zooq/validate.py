#!/usr/bin/env python3
"""Validate lat.py against reference/oracle.py: random soups on even cubic array tori, every generation.

    python3 research/audit/zooq/validate.py        # ~20 s

Checks (1) gump B45/S345 and the other rules used for Q4 (oracle.step takes birth/survive sets) agree bit for bit;
(2) the comparison notices a wrong rule (B4/S345, B45/S45, B345/S345 against gump) and a wrong neighbourhood
(edge-sharing coplanar four instead of corner-touching four)."""
import os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'reference'))
sys.path.insert(0, HERE)
import oracle  # noqa: E402
from lat import Space  # noqa: E402


def to_set(h):
    return frozenset(tuple(int(c) for c in p) for p in np.argwhere(h == 1))


def compare(H, dens, gens, seed, mine_rule, mine_nbhd='gump', oracle_rule=((4, 5), (3, 4, 5))):
    rng = np.random.default_rng(seed)
    m = oracle.masks(H)
    h = ((rng.random((H, H, H)) < dens) & (m[0] | m[1] | m[2])).astype(np.int8)
    sp = Space([(H, 0, 0), (0, H, 0), (0, 0, H)], rule=mine_rule, nbhd=mine_nbhd)
    cur = sp.state(to_set(h))
    for g in range(1, gens + 1):
        h = oracle.step(h, m, birth=oracle_rule[0], survive=oracle_rule[1])
        cur = sp.step(cur)
        if sp.state(to_set(h)) != cur:
            return g, int(h.sum())
    return None, int(h.sum())


def main():
    t0 = time.time(); bad = 0
    G = ((4, 5), (3, 4, 5))
    rules = [G, ((3, 4, 5), (3, 4, 5)), ((3, 4), (3, 4, 5)), ((3,), (3, 4, 5)), ((3, 5), (3, 4, 5))]
    print('agreement (should be none-diverging):')
    for rule in rules:
        for H, dens, seed in [(10, 0.3, 1), (12, 0.2, 2), (14, 0.45, 3), (16, 0.1, 4)]:
            g, pop = compare(H, dens, 40, seed, rule, oracle_rule=rule)
            print(f'  B{"".join(map(str, rule[0]))}/S{"".join(map(str, rule[1]))} H={H} dens={dens}: '
                  f'{"agree 40 gens" if g is None else "DIVERGE at gen %d" % g} (final pop {pop})')
            bad += g is not None
    print('sensitivity (each must diverge from the oracle running gump):')
    for name, rule, nb in [('B4/S345', ((4,), (3, 4, 5)), 'gump'), ('B45/S45', ((4, 5), (4, 5)), 'gump'),
                           ('B345/S345', ((3, 4, 5), (3, 4, 5)), 'gump'), ('edge-sharing coplanar four', G, 'edge4')]:
        g, pop = compare(12, 0.3, 40, 7, rule, mine_nbhd=nb)
        print(f'  {name}: {"NOT NOTICED" if g is None else "diverges at gen %d" % g}')
        bad += g is None
    print(f'{"PASS" if bad == 0 else "FAIL"} in {time.time() - t0:.1f} s')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
