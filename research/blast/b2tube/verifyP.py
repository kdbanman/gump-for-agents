#!/usr/bin/env python3
"""Check of Lemma P of PROOF.md on small tubes (1,1),(0,L): from every state that can have a living successor,
the state u = 'all X alive' is reachable in at most ceil(L/2) + 4 generations, u -> u is possible, and every state
is a possible successor of u. Exhaustive over the 2^(3L) states (L = 5, 6; L = 7 takes a few minutes).
A transition x -> y is possible iff y is a subset of M(x) = {cells that can be alive next}: alive with k <= 5 or
dead with 1 <= k <= 5 (every a(s,k) < 1, and a(s,k) > 0 exactly in these cases).
    python3 verifyP.py [L ...]
"""
import sys
import numpy as np
from tube import A, tube


def check(L):
    nb = tube(1, L)
    n = 3 * L
    N = 1 << n
    xs = np.arange(N, dtype=np.int64)
    bit = [(xs >> i) & 1 for i in range(n)]
    Mx = np.zeros(N, dtype=np.int64)
    for i in range(n):
        k = sum(bit[j] for j in nb[i])
        can = ((bit[i] == 1) & (k <= 5)) | ((bit[i] == 0) & (k >= 1) & (k <= 5))
        Mx |= can.astype(np.int64) << i
    for s in (0, 1):
        for k in range(7):
            assert (A[s][k] > 0) == ((s == 1 and k <= 5) or (s == 0 and 1 <= k <= 5)) and A[s][k] < 1
    u = sum(1 << (3 * b) for b in range(L))
    assert Mx[u] == N - 1, 'every state is a possible successor of u'
    living = Mx != 0                                   # the set called L in THEOREMS.md, Lemma 0
    reach = np.zeros(N, dtype=bool); reach[u] = True
    m = 0
    while not reach[living].all():
        f = reach.copy()                               # f[mask] = some reached y is a subset of mask
        for i in range(n):
            f2 = f.reshape(-1, 2, 1 << i)
            f2[:, 1, :] |= f2[:, 0, :]
        new = reach | f[Mx]
        m += 1
        assert new.sum() > reach.sum(), 'stuck'
        reach = new
    bound = (L + 1) // 2 + 4
    print('L %d (%d cells): %d states with a possible living successor; u reached from all of them within %d '
          'generations (Lemma P claims <= %d); min positive factor %s' % (L, n, living.sum(), m, bound, min(min(x for x in A[0] if x > 0), min(1 - x for r in A for x in r))))
    assert m <= bound


if __name__ == '__main__':
    for L in ([int(v) for v in sys.argv[1:]] or [5, 6]):
        check(L)
