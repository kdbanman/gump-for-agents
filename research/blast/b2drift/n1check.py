#!/usr/bin/env python3
r"""Exact check of Theorem N1 (T = 1) on a small wrapped face [a test that could have failed; it does not replace the proof].

Chain R_k = the cells of the first k unit cells (geom order).  kappa_k = min over states y dead on R_{k-1} of
P(X'|R_k = empty | y), computed exactly on the dense kernel; the theorem says, for EVERY set G of non-empty states,
    max_{x in G} P(x, G^c) >= min_k kappa_k / n,          hence 1 - beta_1 >= min_k kappa_k / n  (beta_1 from peeling),
and min_k kappa_k >= dstar^w with w = max_k (|R_k \ R_{k-1}| + |inner boundary of R_{k-1}|).
Also tried: 2000 random sets G (each state kept with probability 1/2) and the population-threshold sets.

    python3 n1check.py H K D
"""
import sys
import numpy as np
from kern import torus_graph, dense_kernel, DSTAR

H, K, D = [int(v) for v in sys.argv[1:4]]
cells, nb = torus_graph(H, K, D)
A = len(nb); N = 1 << A
P = dense_kernel(nb)
xs = np.arange(N)
n = A // 3
kap, wmax = [], 0
for k in range(1, n + 1):
    Rk = (1 << (3 * k)) - 1
    Rk1 = (1 << (3 * (k - 1))) - 1
    ys = xs[(xs & Rk1) == 0]
    tgt = xs[(xs & Rk) == 0]
    kap.append(P[np.ix_(ys, tgt)].sum(1).min())
    inner = [i for i in range(3 * (k - 1)) if any(j >= 3 * (k - 1) for j in nb[i])]
    wmax = max(wmax, 3 + len(inner))
bound = min(kap) / n
print('torus (%d,%d),(0,%d): n = %d stages, kappa_k = %s' % (H, K, D, n, ' '.join('%.3e' % v for v in kap)))
print('  theorem: every G has max exit >= min kappa / n = %.3e   (>= dstar^w / n = %.3e, w = %d)' % (bound, float(DSTAR) ** wmax / n, wmax))
Q = P[1:, 1:]
s = Q.sum(1); inG = np.ones(N - 1, dtype=bool); best = -1
M = Q.copy()
for it in range(N - 1):
    cand = np.where(inG, s, np.inf); x = int(cand.argmin())
    best = max(best, cand[x]); inG[x] = False; s -= M[:, x]
print('  smallest possible max exit over all G (peeling, exact): 1 - beta_1 = %.6f   >= bound: %s' % (1 - best, 1 - best >= bound))
rng = np.random.default_rng(0); worst = 1.0
for trial in range(2000):
    g = rng.random(N - 1) < 0.5
    if not g.any():
        continue
    worst = min(worst, (1 - Q[np.ix_(g, g)].sum(1)).max())
pop = np.array([bin(i + 1).count('1') for i in range(N - 1)])
for lo in range(1, A):
    g = pop >= lo
    worst = min(worst, (1 - Q[np.ix_(g, g)].sum(1)).max())
print('  2000 random G and %d population-threshold G: smallest max exit seen %.6f   >= bound: %s' % (A - 1, worst, worst >= bound))
