#!/usr/bin/env python3
"""Lemma P on the girth-one tube (1,0),(0,L) (PROOF2.md section 4, "the reduction on the girth-one tube"), checked
exhaustively for small L, as verifyP.py does for (1,1): from every state that can have a living successor, the state
u = 'all X alive' is reachable within ceil(L/2) + 4 generations; u -> u and u -> every state are possible.
A transition x -> y is possible iff y is a subset of M(x) = {cells that can be alive next}: alive with k <= 5 or dead
with 1 <= k <= 5 (k counted with multiplicity), valid for every coin density in (0,1)^2.
    python3 verifyP0.py [L ...]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'rigour'))
import geom


def check(L):
    nb, _ = geom.torus(1, 0, L)
    n = 3 * L
    N = 1 << n
    xs = np.arange(N, dtype=np.int64)
    bit = [(xs >> i) & 1 for i in range(n)]
    Mx = np.zeros(N, dtype=np.int64)
    for i in range(n):
        k = sum(bit[j] for j in nb[i])
        can = ((bit[i] == 1) & (k <= 5)) | ((bit[i] == 0) & (k >= 1) & (k <= 5))
        Mx |= can.astype(np.int64) << i
    u = sum(1 << (3 * b) for b in range(L))
    assert Mx[u] == N - 1, 'every state is a possible successor of u'
    living = Mx != 0
    reach = np.zeros(N, dtype=bool); reach[u] = True
    m = 0
    while not reach[living].all():
        f = reach.copy()
        for i in range(n):
            f2 = f.reshape(-1, 2, 1 << i)
            f2[:, 1, :] |= f2[:, 0, :]
        new = reach | f[Mx]
        m += 1
        assert new.sum() > reach.sum(), 'stuck'
        reach = new
    bound = (L + 1) // 2 + 4
    print('tube (1,0), L %d (%d cells): %d states with a possible living successor; u reached from all within %d '
          'generations (bound %d)' % (L, n, living.sum(), m, bound))
    assert m <= bound


if __name__ == '__main__':
    for L in ([int(v) for v in sys.argv[1:]] or [3, 4, 5]):
        check(L)
