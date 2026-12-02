#!/usr/bin/env python3
"""Theorem B** of PROOF2.md section 3a: a computer-assisted threshold for the percolation lemma, beyond 1/9.

The recursion of Theorem B* (PROOF2.md section 3), G'^(s+1)_l = sum over subsets D of a line of l+1 sites whose runs are
>= 2 apart of eps^(l+1-|D|) prod_runs G'^(s)_|J|, satisfies EXACTLY (words of length 1 removed from Psi):

    y g_{s+1} = Psi(g_s) - eps y - y G'^(s)_1,   Psi(g) = c + ch^2 g / (1 - c2 g)                         (*)

(a = eps y < 1, c = a/(1-a), ch = 1/(1-a), c2 = a^2/(1-a), g_s = sum_l G'^(s)_l y^l, while c2 g_s < 1). G'^(s) is
non-decreasing in s (G'^(0) = 0 <= G'^(1), the map is monotone). G'^(s)_1 depends only on G'^(0)_l, l <= s+1, so it is
computed exactly by a finite recursion. Certificate for (eps, x), y = x:
  1. lower bounds lb_s <= G'^(s)_1 for s <= s0 (float64, every value multiplied by (1 - 1e-6): the computation is
     sums and products of non-negative numbers, at most ~1e8 operations deep, relative error far below 1e-6);
  2. upper bounds h_s >= g_s: h_0 = 0, h_{s+1} = (Psi(h_s) - eps y - y lb_s)(1 + 1e-12) / y (by (*) and monotonicity of
     Psi; requires c2 h_s < 1);
  3. a point g' >= h_{s0} with Psi(g') - eps y - y lb_{s0} <= y g' and c2 g' < 1.
Then g_s <= h_s <= h_{s0} <= g' for s <= s0, and for s >= s0, by (*) with G'^(s)_1 >= lb_{s0}:
y g_{s+1} <= Psi(g') - eps y - y lb_{s0} <= y g' whenever g_s <= g'. So g_s <= g' for all s, and Steps 5' of PROOF2.md
give P(D_t = Z_n, D_{t-1} != Z_n) <= eps^n + n x^-n K, K = c2 g'/(1 - c2 g').

    python3 verifyB2.py eps x s0            one certificate
    python3 verifyB2.py scan s0             the largest certified eps on a grid, with its x
"""
import sys
import numpy as np


def G1_lower(eps, s0):
    """lb[s] <= G'^(s)_1 for s = 0..s0"""
    Lm = s0 + 3
    G = np.zeros(Lm + 2)                      # G[j], j = 1..Lm+1
    lb = [0.0]
    for s in range(s0):
        M = Lm + 1
        st = np.zeros(M + 1); g1 = np.zeros(M + 1); g2 = np.zeros(M + 1); rn = np.zeros(M + 1)
        st[0] = 1.0
        for m in range(1, M + 1):
            g2[m] = eps * (st[m - 1] + g2[m - 1] + g1[m - 1])
            g1[m] = eps * rn[m - 1]
            j = np.arange(1, m + 1)
            rn[m] = np.dot(G[j], st[m - j] + g2[m - j])
        new = np.zeros(Lm + 2)
        new[1:Lm + 1] = (g1 + g2 + rn)[2:Lm + 2]
        G = new
        lb.append(G[1] * (1 - 1e-6))
    return lb


def certify(eps, x, s0, verbose=False, lb=None):
    a = eps * x
    if a >= 1:
        return None
    c = a / (1 - a); ch2 = 1 / (1 - a) ** 2; c2 = a * a / (1 - a)
    Psi = lambda g: c + ch2 * g / (1 - c2 * g)
    if lb is None:
        lb = G1_lower(eps, s0)
    h = 0.0
    for s in range(s0):
        if c2 * h >= 1:
            return None
        h = (Psi(h) - eps * x - x * lb[s]) * (1 + 1e-12) / x
        h = max(h, 0.0)
    L = lb[s0]
    # the set {g : Psi(g) - eps x - x L <= x g, c2 g < 1}: x c2 g^2 - beta g + (c - eps x - x L) <= 0 after
    # multiplying by (1 - c2 g) > 0, with Psi(g)(1 - c2 g) = c(1 - c2 g) + ch2 g
    k = c - eps * x - x * L
    beta = x + c * c2 - ch2 - x * L * c2 - eps * x * c2
    # x c2 g^2 - beta g + k <= 0
    disc = beta * beta - 4 * x * c2 * k
    if disc < 0 or beta <= 0:
        return None
    lo = (beta - disc ** 0.5) / (2 * x * c2); hi = (beta + disc ** 0.5) / (2 * x * c2)
    gp = max(h, lo) * (1 + 1e-9)
    if gp > hi * (1 - 1e-9) or c2 * gp >= 1:
        return None
    assert Psi(gp) - eps * x - x * L <= x * gp * (1 + 1e-12)
    K = c2 * gp / (1 - c2 * gp)
    if verbose:
        print('eps %.5f x %.4f s0 %d: G\'^(s0)_1 >= %.6f, h_s0 = %.6f, root interval [%.6f, %.6f], g\' = %.6f, '
              'c2 g\' = %.4f, K = %.4f: CERTIFIED' % (eps, x, s0, L, h, lo, hi, gp, c2 * gp, K))
    return gp, K


if __name__ == '__main__':
    if sys.argv[1] == 'scan':
        s0 = int(sys.argv[2])
        best = None
        for e in np.arange(0.100, 0.200, 0.0025):
            ok = None
            lb = G1_lower(float(e), s0)
            for x in np.arange(1.05, 6.0, 0.05):
                r = certify(float(e), float(x), s0, lb=lb)
                if r is not None and r[1] <= 10:
                    ok = (float(x), r)
            print('eps %.4f: %s' % (e, 'certified, largest x on grid %.2f (K = %.3f)' % (ok[0], ok[1][1]) if ok else 'no certificate'), flush=True)
            if ok:
                best = (e, ok)
        print('largest certified eps on the grid:', best[0] if best else None)
    else:
        e, x, s0 = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
        r = certify(e, x, s0, verbose=True)
        if r is None:
            print('no certificate')
