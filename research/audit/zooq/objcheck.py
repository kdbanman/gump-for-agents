#!/usr/bin/env python3
"""Finite parts of the Z13 states, checked on reference/oracle.py and matched against the catalogues.

    python3 research/audit/zooq/objcheck.py        # ~1 min

1. Every moving finite part that z13.py certified (rank-0 direct-link component, exact free orbit, one-to-one
   projection): run on oracle.step in a padded cubic box (an array torus far larger than the part) for one full
   period, compared with the expected phase at every generation.
2. Match each such part, up to O_h, translation and phase, against research/atlas/catalogue.jsonl and
   research/clockwork/objects/*.cells of the same period (data only; nothing imported from those lines).
3. C52.33a (research/clockwork/objects/C52.33a.cells, the producer's free lift of state 23): its period on lat.py
   free space and on the oracle, and whether some O_h image, translate and phase of its orbit projects one-to-one onto
   the orbit of state 23 on the (1,4,12) slab torus.
"""
import glob, itertools, json, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..', '..')
sys.path.insert(0, os.path.join(ROOT, 'reference')); sys.path.insert(0, HERE)
import oracle  # noqa: E402
from lat import Space, FREE, torus_gens  # noqa: E402
from z13 import load, st_components, rank2d, own_period, M  # noqa: E402

GROUP = [(perm, sg) for perm in itertools.permutations(range(3)) for sg in itertools.product((1, -1), repeat=3)]


def act(g, p):
    perm, sg = g
    return tuple(sg[i] * p[perm[i]] for i in range(3))


def oracle_orbit_ok(q):
    """q: list of phases (sets of doubled points) of a claimed free orbit; True iff oracle.step reproduces it."""
    allp = set().union(*q)
    lo = [min(p[i] for p in allp) for i in range(3)]; hi = [max(p[i] for p in allp) for i in range(3)]
    sh = [8 - lo[i] - (lo[i] % 2) for i in range(3)]                      # even shift, margin >= 7
    H = max(hi[i] + sh[i] for i in range(3)) + 10; H += H % 2
    m = oracle.masks(H)

    def arr(x):
        h = np.zeros((H, H, H), np.int8)
        for p in x:
            h[p[0] + sh[0], p[1] + sh[1], p[2] + sh[2]] = 1
        return h
    h = arr(q[0])
    for t in range(1, len(q) + 1):
        h = oracle.step(h, m)
        if not (h == arr(q[t % len(q)])).all():
            return False, H
    return True, H


def same_up_to_symmetry(qa, b0):
    """Is the set b0 equal to g(qa[t]) + tau for some g in O_h, phase t, even translation tau?"""
    b0 = frozenset(map(tuple, b0)); mb = min(b0)
    for g in GROUP:
        for x in qa:
            if len(x) != len(b0):
                continue
            S = [act(g, p) for p in x]; ms = min(S)
            tau = tuple(mb[i] - ms[i] for i in range(3))
            if all(c % 2 == 0 for c in tau) and frozenset((p[0] + tau[0], p[1] + tau[1], p[2] + tau[2]) for p in S) == b0:
                return True
    return False


def library():
    lib = []
    for l in open(os.path.join(ROOT, 'research', 'atlas', 'catalogue.jsonl')):
        o = json.loads(l); lib.append((o['id'], o['period'], o['cells']))
    for fn in glob.glob(os.path.join(ROOT, 'research', 'clockwork', 'objects', '*.cells')):
        name = os.path.basename(fn)[:-6]
        cells = [tuple(map(int, l.split())) for l in open(fn) if l.strip() and not l.startswith('#')]
        try:
            P = int(name[1:].split('.')[0])
        except ValueError:
            continue
        lib.append((name, P, cells))
    return lib


def main():
    t0 = time.time(); free = Space(FREE); lib = library(); states = load()
    print(f'library: {len(lib)} objects')
    for n, st in enumerate(states):
        T = Space(torus_gens(*st['L']), walls=(1, 2 * M - 1)); P = st['P']
        ph = T.run(T.state(st['cells']), P - 1)
        for lift, diffs in st_components(ph, T):
            if diffs:
                continue
            q = [frozenset(p for (c, u), p in lift.items() if u == t) for t in range(P)]
            Pq = own_period(q)
            if Pq == 1:
                continue
            q = q[:Pq]
            exact = all(free.step(free.state(q[t])) == free.state(q[(t + 1) % Pq]) for t in range(Pq))
            inj = all(len(T.state(x)) == len(x) for x in q)
            ok, H = oracle_orbit_ok(q)
            names = [nm for nm, Pl, cells in lib if Pl == Pq and same_up_to_symmetry(q, cells)]
            U = set().union(*q)
            print(f'state {n:2d} part P{Pq} union {len(U)} pops {min(map(len, q))}-{max(map(len, q))}: '
                  f'lat.py exact {exact}, one-to-one {inj}, oracle (box H={H}) {ok}; matches {names}', flush=True)
    # C52.33a against state 23
    fn = os.path.join(ROOT, 'research', 'clockwork', 'objects', 'C52.33a.cells')
    c0 = frozenset(tuple(map(int, l.split())) for l in open(fn) if l.strip() and not l.startswith('#'))
    orb = free.run(free.state(c0), 60)
    Pc = next(p for p in range(1, 61) if orb[p] == orb[0])
    ok, H = oracle_orbit_ok(orb[:Pc])
    st = states[23]; T = Space(torus_gens(*st['L']), walls=(1, 2 * M - 1))
    ph = T.run(T.state(st['cells']), st['P'] - 1)
    hit = None
    for g in GROUP:
        img = [frozenset(act(g, p) for p in x) for x in orb[:Pc]]
        for t in range(Pc):
            a = min(img[t])
            for b in ph[0]:
                tau = tuple(b[i] - a[i] for i in range(3))
                if any(c % 2 for c in tau):
                    continue
                pr = [frozenset(T.canon((p[0] + tau[0], p[1] + tau[1], p[2] + tau[2])) for p in img[(t + u) % Pc])
                      for u in range(Pc)]
                if all(len(pr[u]) == len(img[(t + u) % Pc]) and pr[u] == ph[u % len(ph)] for u in range(Pc)):
                    hit = (g, t, tau); break
            if hit:
                break
        if hit:
            break
    print(f'C52.33a: lat.py free period {Pc}, oracle (box H={H}) {ok}; O_h image projecting one-to-one onto '
          f'state 23 phase by phase: {hit}')
    print(f'done in {time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
