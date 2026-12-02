#!/usr/bin/env python3
"""Two checks on the Z13 states whose moving part z13.py finds as an infinite line (rank-1 direct-link component).

    python3 research/audit/zooq/wiresearch.py [--pieces]     # ~1 min; --pieces: part A only, < 5 s

A. Decomposition: for each state, the torus orbit splits exactly into the moving line part, the finite moving parts
   and the remaining cells: each piece, stepped alone on the slab torus, reproduces its own restriction of the orbit.
B. Finite segments (a search the producer did not make): cut the lifted line to n = 1..5 consecutive repeats along its
   vector v, start from every phase, run in free space (lat.py) up to 1500 generations; success if it settles into a
   cycle whose restriction to the moving cells of the middle repeat equals the line's own orbit there, up to phase.
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lat import Space, FREE, torus_gens  # noqa: E402
from z13 import load, st_components, rank2d, own_period, M  # noqa: E402


def settle(x, step, maxg=1500):
    seen = {}; ph = []; cur = x
    while cur not in seen and len(ph) < maxg:
        seen[cur] = len(ph); ph.append(cur); cur = step(cur)
    return ph[seen[cur]:] if cur in seen else None


def main():
    t0 = time.time(); free = Space(FREE); states = load()
    for n, st in enumerate(states):
        T = Space(torus_gens(*st['L']), walls=(1, 2 * M - 1)); P = st['P']
        ph = T.run(T.state(st['cells']), P - 1)
        comps = st_components(ph, T)
        lines = []; pieces = []
        for lift, diffs in comps:
            q = [frozenset(p for (c, u), p in lift.items() if u == t) for t in range(P)]
            proj = [T.state(x) for x in q]
            pieces.append(proj)
            r, cube, _ = rank2d(diffs)
            if r == 1 and own_period(q) > 1:
                lines.append((q, cube[0]))
        # A: each piece alone reproduces its restriction (pieces = direct-link components; they partition the orbit)
        alone = all(T.step(pc[t]) == pc[(t + 1) % P] for pc in pieces for t in range(P))
        partition = all(frozenset().union(*[pc[t] for pc in pieces]) == ph[t] for t in range(P)) and \
            sum(len(pc[0]) for pc in pieces) == len(ph[0])
        desc = []
        for (lift, diffs), pc in zip(comps, pieces):
            r, cube, _ = rank2d(diffs)
            desc.append('%s P%d %dc' % (['finite', 'line', 'sheet'][r], own_period(pc), len(frozenset().union(*pc))))
        print(f'state {n:2d} P{P}: direct-link pieces {sorted(desc)}; partition {partition}; each alone exact on the torus {alone}')
        if '--pieces' in sys.argv:
            continue
        for q, v in lines:
            Pl = own_period(q); V = tuple(2 * c for c in v)
            mov = {p for p in set().union(*q) if own_period([p in x for x in q]) > 1}
            res = []
            for nrep in range(1, 6):
                mid = nrep // 2
                rotor = {(p[0] + mid * V[0], p[1] + mid * V[1], p[2] + mid * V[2]) for p in mov}
                target = [frozenset(p for p in rotor if (p[0] - mid * V[0], p[1] - mid * V[1], p[2] - mid * V[2]) in q[t])
                          for t in range(Pl)]
                hits = 0; periods = set()
                for t in range(Pl):
                    seg = frozenset((p[0] + k * V[0], p[1] + k * V[1], p[2] + k * V[2]) for k in range(nrep) for p in q[t])
                    cyc = settle(free.state(seg), free.step)
                    if cyc is None:
                        periods.add('>1500'); continue
                    periods.add(len(cyc))
                    rr = [frozenset(x & rotor) for x in cyc]
                    if len(cyc) % Pl == 0 and any(all(rr[(s + u) % len(cyc)] == target[u % Pl] for u in range(len(cyc)))
                                                  for s in range(len(cyc))):
                        hits += 1
                res.append((nrep, hits, sorted(periods, key=str)))
            print(f'state {n:2d} P{P}: line P{Pl} v={v} rotor cells {len(mov)}; pieces partition {partition}, each '
                  f'piece alone exact {alone}; segments (repeats, starts reproducing the rotor, settled periods): {res}',
                  flush=True)
    print(f'done in {time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
