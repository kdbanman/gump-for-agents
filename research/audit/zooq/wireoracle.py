#!/usr/bin/env python3
"""The oscillating lines of the Z13 states on reference/oracle.py: each rank-1 moving direct-link piece W (periodic
along its vector v) is written into the cubic array torus of side H = 48 as the union of W + mu, mu in 48 Z^3 (48 is a
multiple of what makes 48 Z^3 meet the line in multiples of v for every v here; other copies are >= 0.98 H away
sideways or 48 apart in s), and stepped with oracle.step for one period, compared with W's phases at every generation.

    python3 research/audit/zooq/wireoracle.py      # ~1-2 min
"""
import os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..', '..')
sys.path.insert(0, os.path.join(ROOT, 'reference')); sys.path.insert(0, HERE)
import oracle  # noqa: E402
from lat import Space, torus_gens  # noqa: E402
from z13 import load, st_components, rank2d, own_period, M  # noqa: E402

H = 48


def main():
    t0 = time.time(); m = oracle.masks(H); states = load(); allok = True
    for n, st in enumerate(states):
        T = Space(torus_gens(*st['L']), walls=(1, 2 * M - 1)); P = st['P']
        ph = T.run(T.state(st['cells']), P - 1)
        for lift, diffs in st_components(ph, T):
            r, cube, _ = rank2d(diffs)
            q = [frozenset(p for (c, u), p in lift.items() if u == t) for t in range(P)]
            if r != 1 or own_period(q) == 1:
                continue
            V = tuple(2 * c for c in cube[0]); Pl = own_period(q)
            assert all((H * e) % 1 == 0 for e in V)

            def arr(x):
                h = np.zeros((H, H, H), np.int8)
                for p in x:
                    for k in range(-H, H):
                        h[(p[0] + k * V[0]) % H, (p[1] + k * V[1]) % H, (p[2] + k * V[2]) % H] = 1
                return h
            exp = [arr(q[t]) for t in range(Pl)]
            h = exp[0]; ok = True
            for g in range(1, Pl + 1):
                h = oracle.step(h, m)
                if not (h == exp[g % Pl]).all():
                    ok = False; break
            allok &= ok
            print(f'state {n:2d}: line P{Pl} along {cube[0]}, {len(set().union(*q))} cells per repeat: oracle exact orbit {ok}', flush=True)
    print(f'{"all exact" if allok else "SOME NOT EXACT"}; done in {time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
