#!/usr/bin/env python3
"""Whole-state lifts of the Z13 states, assembled from their direct-link pieces (z13.st_components).

    python3 research/audit/zooq/statelift.py      # ~1 min

For each state: if no piece has rank 2, choose the target space (free space when every piece is finite, else the
strip periodic along the common vector v of the line pieces, other copies 300 torus generators away), keep each line piece at its own
lift, and place each finite piece at a torus-lattice translate a g1 + b g2, |a|, |b| <= 3 (g1, g2 the torus
generators), trying all combinations.  A placement is accepted when (i) the union projects one-to-one onto the torus
orbit, phase by phase, and (ii) it is an exact orbit of the target space (lat.py).  This is the producer's notion
("a lift X whose orbit projects one-to-one onto the slab orbit") restricted to lifts built from rigid pieces.
"""
import itertools, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lat import Space, FREE, FAR, torus_gens  # noqa: E402
from z13 import load, st_components, rank2d, own_period, far_partner, M  # noqa: E402


def main():
    t0 = time.time(); states = load(); summary = {}
    for n, st in enumerate(states):
        L = st['L']; T = Space(torus_gens(*L), walls=(1, 2 * M - 1)); P = st['P']
        ph = T.run(T.state(st['cells']), P - 1)
        pieces = []
        for lift, diffs in st_components(ph, T):
            r, cube, _ = rank2d(diffs)
            q = [frozenset(p for (c, u), p in lift.items() if u == t) for t in range(P)]
            pieces.append((r, cube, q))
        ranks = [r for r, _, _ in pieces]
        if 2 in ranks:
            print(f'state {n:2d}: has a rank-2 piece (sheet); not attempted'); summary[n] = 'sheet'; continue
        vs = {tuple(c[0]) for r, c, _ in pieces if r == 1}
        vs |= {tuple(-x for x in v) for v in vs}
        if len(vs) > 2:
            print(f'state {n:2d}: line pieces along different vectors {sorted(vs)}'); summary[n] = 'mixed'; continue
        if vs:
            v = max(vs); g1, g2 = torus_gens(*L)[:2]
            g = g1 if v[0] * g1[1] - v[1] * g1[0] != 0 else g2      # far partner inside the torus lattice, so that
            S = Space([tuple(2 * c for c in v), tuple(300 * c for c in g), (FAR, 0, 0)])   # projection is well defined
            target = 'strip along %s' % (v,)
        else:
            S = Space(FREE); target = 'free space'
        g1, g2 = torus_gens(*L)[:2]
        fixed = [q for r, _, q in pieces if r == 1]
        movable = [q for r, _, q in pieces if r == 0]
        shifts = [(a * g1[0] + b * g2[0], a * g1[1] + b * g2[1], a * g1[2] + b * g2[2])
                  for a in range(-3, 4) for b in range(-3, 4)]
        ok = None; tried = 0
        for combo in itertools.product(shifts, repeat=len(movable)) if movable else [()]:
            tried += 1
            X = [set().union(*[q[t] for q in fixed]) if fixed else set() for t in range(P)]
            for q, lam in zip(movable, combo):
                for t in range(P):
                    X[t] |= {(p[0] + lam[0], p[1] + lam[1], p[2] + lam[2]) for p in q[t]}
            Xs = [S.state(x) for x in X]
            if not all(len(T.state(x)) == len(x) and T.state(x) == ph[t] for t, x in enumerate(Xs)):
                continue
            if all(S.step(Xs[t]) == Xs[(t + 1) % P] for t in range(P)):
                ok = combo; break
            if tried > 3000:
                break
        res = 'LIFTS' if ok is not None else 'no lift found'
        summary[n] = (target.split()[0], res)
        print(f'state {n:2d} P{P}: pieces {[(r, own_period(q)) for r, _, q in pieces]} -> {target}: {res} '
              f'({tried} placements tried)', flush=True)
    print('summary', summary)
    print(f'done in {time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
