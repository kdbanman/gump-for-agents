#!/usr/bin/env python3
"""A search for a strip lift of the period-48 sheet of state 27 that the producer did not make: bands cut from the
sheet's periodic lift.

    python3 research/audit/zooq/sheetsearch.py     # ~2-4 min

The moving piece (rank-2 direct-link component, 28 cells per torus) is lifted to the plane (periodic under the torus
lattice).  For each of the 3 shortest primitive torus-lattice vectors v and a partner w with (v, w) a basis of the
torus lattice, the band of width n = 1, 2, 3 (n copies of the torus-cell set along w) is put on the strip periodic along
v only (other copies 300 w away) and run from each of the 48 phases for up to 1500 generations (lat.py).  Success: a
settled cycle whose restriction to the moving cells of the middle copy equals the sheet's orbit there, up to phase.
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lat import Space, FAR, torus_gens  # noqa: E402
from z13 import load, st_components, rank2d, own_period, M  # noqa: E402
from wiresearch import settle  # noqa: E402


def main():
    t0 = time.time(); st = load()[27]; L = st['L']; a, k, b = L
    T = Space(torus_gens(*L), walls=(1, 2 * M - 1)); P = st['P']
    ph = T.run(T.state(st['cells']), P - 1)
    sheet = None
    for lift, diffs in st_components(ph, T):
        r, cube, _ = rank2d(diffs)
        if r == 2:
            sheet = [frozenset(p for (c, u), p in lift.items() if u == t) for t in range(P)]
    mov = {p for p in set().union(*sheet) if own_period([p in x for x in sheet]) > 1}
    # torus lattice vectors (cube units, s = 0): (x, y, -x-y) with x % a == 0 and (y - (x // a) k) % b == 0
    vecs = []
    for x in range(-8, 9):
        for y in range(-16, 17):
            if (x, y) != (0, 0) and x % a == 0 and (y - (x // a) * k) % b == 0:
                vecs.append((x * x + y * y + (x + y) ** 2, (x, y)))
    vecs.sort(); prim = []
    inl = lambda x, y: x % a == 0 and (y - (x // a) * k) % b == 0
    for _, (x, y) in vecs:
        primitive = not any(x % d == 0 and y % d == 0 and inl(x // d, y // d) for d in range(2, 9))
        if primitive and (-x, -y) not in prim:
            prim.append((x, y))
    for v in prim[:3]:
        w = next(u for _, u in vecs if abs(v[0] * u[1] - v[1] * u[0]) == a * b)
        V = (2 * v[0], 2 * v[1], -2 * v[0] - 2 * v[1]); W = (2 * w[0], 2 * w[1], -2 * w[0] - 2 * w[1])
        S = Space([V, tuple(300 * c for c in W), (FAR, 0, 0)])
        out = []
        for n in (1, 2, 3):
            mid = n // 2
            rotor = S.state((p[0] + mid * W[0], p[1] + mid * W[1], p[2] + mid * W[2]) for p in mov)
            target = [S.state((p[0] + mid * W[0], p[1] + mid * W[1], p[2] + mid * W[2]) for p in sheet[t] if p in mov)
                      for t in range(P)]
            hits = 0; pers = set()
            for t in range(P):
                band = S.state((p[0] + j * W[0], p[1] + j * W[1], p[2] + j * W[2]) for j in range(n) for p in sheet[t])
                cyc = settle(band, S.step)
                if cyc is None:
                    pers.add('>1500'); continue
                pers.add(len(cyc)); rr = [x & rotor for x in cyc]
                if len(cyc) % P == 0 and any(all(rr[(s + u) % len(cyc)] == target[u % P] for u in range(len(cyc)))
                                             for s in range(len(cyc))):
                    hits += 1
            out.append((n, hits, sorted(pers, key=str)))
        print(f'v = {(v[0], v[1], -v[0] - v[1])}, w = {(w[0], w[1], -w[0] - w[1])}: (band width, starts reproducing the '
              f'sheet rotor, settled periods) {out}', flush=True)
    print(f'done in {time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
