#!/usr/bin/env python3
"""The lead's own exact lifetimes of the row chain, in code that shares nothing with chain.py (2026-12-02).

  python3 research/audit/blastrow/lead_exact.py

X'(j) = 1{X(j-1) + X(j) + X(j+1) + b_j >= 4} on a ring of L cells, b_j = Bern(r1) + Bern(r1) + Bern(r2) fresh every
generation; tau = 1 / (the killing rate under the quasi-stationary law).  The law is found by power iteration on the
kernel restricted to the non-empty states, stopped on the largest RELATIVE change of a component: the killing rate is
carried by states of tiny weight, and stopping on absolute change gives ln tau too small at high density (61.964 for
62.105 in the fourth row).  Every operation is a sum or product of positive numbers, so each component keeps its
relative accuracy in double precision.
"""
import numpy as np, itertools, math
def lntau(L, r1, r2):
    pb = np.zeros(4)
    for a, b, c in itertools.product((0, 1), repeat=3):
        pb[a + b + c] += (r1 if a else 1 - r1) * (r1 if b else 1 - r1) * (r2 if c else 1 - r2)
    tail = [pb[k:].sum() for k in range(4)]                       # P(b >= k), k = 0..3
    N = 1 << L; X = (np.arange(N)[:, None] >> np.arange(L)) & 1
    s = X + np.roll(X, 1, axis=1) + np.roll(X, -1, axis=1)
    p = np.array([[tail[4 - v] if v >= 1 else 0.0 for v in row] for row in s])   # P(cell alive next), needs b >= 4 - s
    P = np.ones((N, N))
    for j in range(L):
        P *= np.where(X[:, j][None, :] == 1, p[:, j][:, None], (1 - p[:, j])[:, None])
    Q = P[1:, 1:]; k = P[1:, 0]
    mu = np.ones(N - 1) / (N - 1)
    for it in range(200000):
        m2 = mu @ Q; m2 /= m2.sum()
        if np.abs(m2 / mu - 1).max() < 1e-13: mu = m2; break
        mu = m2
    return -math.log(mu @ k), it
if __name__ == '__main__':
    print(" L  rho1     rho2      lower   exact ln tau   upper   iterations")
    for L, r1, r2 in [(3, .92832, .92832), (8, .92832, .92832), (8, .90, .98765), (8, .96549, .96549), (8, .92443, .92443),
                      (10, .92832, .92832), (12, .44, .42)]:
        e = 1 - r1 * r1 * r2; q = r1 * r1 * r2; b = (1 - r1) ** 2 * (1 - r2)
        lo = L * math.log(1 / (2 * e)) - math.log(1 + L / 4) - math.log(4 * math.log(2) + 2 * L * L * math.log(1 / q))
        v, it = lntau(L, r1, r2)
        print(f"{L:2d}  {r1:.5f}  {r2:.5f}  {lo:7.3f}   {v:8.3f}     {L * math.log(1 / b):7.3f}   {it}")
