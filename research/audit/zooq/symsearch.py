#!/usr/bin/env python3
"""All symmetries g(p) = A p + tau (A in O_h, tau a doubled translation) that preserve the slab torus of a state and map
its orbit to itself with a time shift k:  g(phase t) = phase t+k for every t.

    python3 research/audit/zooq/symsearch.py 27       # state number (0-based, comments skipped); ~10 s
"""
import itertools, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from z13 import load, own_period, M  # noqa: E402
from lat import Space, torus_gens  # noqa: E402


def main():
    n = int(sys.argv[1]); st = load()[n]; L = st['L']; a, k_, b = L
    T = Space(torus_gens(*L), walls=(1, 2 * M - 1)); P = st['P']
    ph = T.run(T.state(st['cells']), P - 1)
    U = frozenset().union(*ph); cp = {c: own_period([c in x for x in ph]) for c in U}
    zero = T.canon((0, 0, 0)); found = []
    for perm in itertools.permutations(range(3)):
        for sg in itertools.product((1, -1), repeat=3):
            A = lambda p: tuple(sg[i] * p[perm[i]] for i in range(3))
            if any(T.canon(A(g)) != zero for g in torus_gens(*L)[:2]):
                continue                                   # A does not preserve the torus lattice
            ss = sum(A((1, 1, 1)))
            if abs(ss) != 3:
                continue                                   # A must map the slab normal to +-(1,1,1)
            base = (0, 0, 0) if ss == 3 else (2 * M, 0, 0)  # s -> 16 - s needs an s-shift of 16
            for x in range(a):
                for y in range(b):
                    tau = (base[0] + 2 * x, base[1] + 2 * y, base[2] - 2 * x - 2 * y)
                    g = lambda p: T.canon(tuple(A(p)[i] + tau[i] for i in range(3)))
                    for k in range(P):
                        if all(frozenset(map(g, ph[t])) == ph[(t + k) % P] for t in range(P)):
                            fixed = [c for c in U if g(c) == c]
                            det = sg[0] * sg[1] * sg[2] * (1 if perm in [(0, 1, 2), (1, 2, 0), (2, 0, 1)] else -1)
                            found.append((k, perm, sg, (x, y), det, len(fixed), sorted(cp[c] for c in fixed)))
    print(f'state {n} torus {L} period {P}: cell periods', {p: list(cp.values()).count(p) for p in sorted(set(cp.values()))})
    for f in sorted(found):
        print('  shift %2d  A: coordinate i <- %s with signs %s  tau=%s in-plane  det %+d  fixed cells %d periods %s' % f)


if __name__ == '__main__':
    main()
