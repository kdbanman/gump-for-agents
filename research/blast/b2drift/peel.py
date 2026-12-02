#!/usr/bin/env python3
"""Exact: the best "invariant set" certificate on a small wrapped face [measured, exact up to float rounding].

For a set G of non-empty states, min_{x in G} P^T(x, G) =: beta(G) gives lambda^T >= beta(G) (Collatz-Wielandt with the
indicator of G), i.e. tau >= 1/(1 - beta^(1/T)).  beta_T := max_G beta(G) is found exactly by peeling: start from all
non-empty states, repeatedly delete a state of smallest P^T(x, G); the largest minimum met on the way is beta_T
(if G* is optimal, when its first state is deleted the current G contains G*, so the current minimum is >= beta(G*)).

    python3 peel.py H K D [Tmax]
"""
import sys
import numpy as np
from kern import torus_graph, dense_kernel

H, K, D = [int(v) for v in sys.argv[1:4]]
Tmax = int(sys.argv[4]) if len(sys.argv) > 4 else 4
cells, nb = torus_graph(H, K, D)
A = len(nb)
P = dense_kernel(nb)
Q = P[1:, 1:].copy()
v = np.ones(Q.shape[0]) / Q.shape[0]
for _ in range(5000):
    w = v @ Q; lam = w.sum(); v = w / lam
lntau = -np.log(1 - lam)
print('torus (%d,%d),(0,%d): A = %d, lambda = %.12f, ln tau = %.6f' % (H, K, D, A, lam, lntau))
pop = np.array([bin(i + 1).count('1') for i in range(Q.shape[0])])
QT = np.eye(Q.shape[0])
for T in range(1, Tmax + 1):
    QT = QT @ Q
    M = QT.copy()
    s = M.sum(1)
    inG = np.ones(len(s), dtype=bool)
    best, bestsize, bestset = -1.0, 0, None
    order = []
    for it in range(len(s)):
        cand = np.where(inG, s, np.inf)
        x = int(cand.argmin())
        if cand[x] > best:
            best, bestsize = cand[x], int(inG.sum())
            bestset = inG.copy()
        inG[x] = False
        s -= M[:, x]
    lb = -np.log(1 - best ** (1.0 / T))
    print('T = %d: beta_T = %.9f, |G*| = %d of %d, certified ln tau >= %.4f  (%.1f%% of ln tau); '
          'populations in G*: min %d max %d; mean population %.2f'
          % (T, best, bestsize, len(s), lb, 100 * lb / lntau, pop[bestset].min(), pop[bestset].max(), pop[bestset].mean()))
