#!/usr/bin/env python3
"""Negative controls: the exactness tests used for Z13 must reject a wrong orbit.

    python3 research/audit/zooq/controls.py      # ~5 s

1. objcheck.oracle_orbit_ok on the finite P9 piece of state 3 with one cell removed from phase 0, and with phases
   in the wrong order (shifted by one).
2. lat.py exactness on a strip for the P19 line of state 0 with one cell removed from phase 0.
3. statelift-style projection test: the P9 piece of state 3 translated by a vector not in the torus lattice.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lat import Space, FREE, FAR, torus_gens  # noqa: E402
from z13 import load, st_components, rank2d, own_period, far_partner, M  # noqa: E402
from objcheck import oracle_orbit_ok  # noqa: E402


def pieces(n):
    st = load()[n]; T = Space(torus_gens(*st['L']), walls=(1, 2 * M - 1)); P = st['P']
    ph = T.run(T.state(st['cells']), P - 1); out = []
    for lift, diffs in st_components(ph, T):
        r, cube, _ = rank2d(diffs)
        out.append((r, cube, [frozenset(p for (c, u), p in lift.items() if u == t) for t in range(P)]))
    return T, ph, out


def main():
    bad = 0
    T, ph, ps = pieces(3)
    q = next(q for r, _, q in ps if r == 0 and own_period(q) > 1)
    ok, _ = oracle_orbit_ok(q); print('state 3 P9 piece as found: oracle exact', ok); bad += not ok
    q1 = [q[0] - {min(q[0])}] + q[1:]
    ok, _ = oracle_orbit_ok(q1); print('  one cell removed from phase 0: oracle exact', ok); bad += ok
    ok, _ = oracle_orbit_ok([q[0]] + q[2:] + [q[1]]); print('  phases out of order: oracle exact', ok); bad += ok
    tau = (2, -2, 0)                                          # cube vector (1, -1, 0): not in the (1,3,12) lattice
    moved = [T.state((p[0] + tau[0], p[1] + tau[1], p[2] + tau[2]) for p in x) for x in q]
    same = all(moved[t] == T.state(q[t]) for t in range(len(q)))
    print('  translated by (1,-1,0) cubes, projection still equals the original:', same); bad += same
    T, ph, ps = pieces(0)
    r, cube, q = next((r, c, q) for r, c, q in ps if r == 1 and own_period(q) > 1)
    v = cube[0]; S = Space([tuple(2 * c for c in v), far_partner(v), (FAR, 0, 0)])
    qs = [S.state(x) for x in q]
    ok = all(S.step(qs[t]) == qs[(t + 1) % len(qs)] for t in range(len(qs))); print('state 0 P19 line: strip exact', ok); bad += not ok
    qs[0] = qs[0] - {min(qs[0])}
    ok = all(S.step(qs[t]) == qs[(t + 1) % len(qs)] for t in range(len(qs))); print('  one cell removed: strip exact', ok); bad += ok
    print('PASS' if bad == 0 else 'FAIL')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
