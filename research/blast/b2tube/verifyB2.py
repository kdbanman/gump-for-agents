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
Then g_s <= g_{s0} <= h_{s0} <= g' for s <= s0 (g_s <= h_s by (*), and g_s is non-decreasing in s), and for s >= s0, by (*) with G'^(s)_1 >= lb_{s0}:
y g_{s+1} <= Psi(g') - eps y - y lb_{s0} <= y g' whenever g_s <= g'. So g_s <= g' for all s, and Steps 5' of PROOF2.md
give P(D_t = Z_n, D_{t-1} != Z_n) <= eps^n + n x^-n K, K = c2 g'/(1 - c2 g').

    python3 verifyB2.py eps x s0            one certificate
    python3 verifyB2.py scan s0             the largest certified eps on a grid, with its x
"""
import sys, warnings
from fractions import Fraction as Fr
import numpy as np
warnings.filterwarnings('ignore', category=RuntimeWarning)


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


def G1_lower_exact(eps, s0, P=64):
    """rigorous lower bounds lb[s] <= G'^(s)_1, s = 0..s0, as Fractions: the same dynamic programme in Python
    integers at scale 2^P, every product rounded DOWN (floor of non-negative integers), every input a lower bound,
    every operation monotone; so each value is a lower bound of the exact one (no floating point anywhere)."""
    eps = Fr(eps)
    E = (eps.numerator << P) // eps.denominator             # floor(eps 2^P)
    ONE = 1 << P
    Lm = s0 + 3
    G = [0] * (Lm + 2)
    lb = [Fr(0)]
    for s in range(s0):
        M = Lm + 1
        st = [0] * (M + 1); g1 = [0] * (M + 1); g2 = [0] * (M + 1); rn = [0] * (M + 1)
        st[0] = ONE
        sg = [0] * (M + 1)                                   # st + g2
        sg[0] = ONE
        for m in range(1, M + 1):
            g2[m] = (E * (sg[m - 1] + g1[m - 1])) >> P        # st[m-1] + g2[m-1] = sg[m-1]
            g1[m] = (E * rn[m - 1]) >> P
            rn[m] = sum(G[j] * sg[m - j] for j in range(1, m + 1)) >> P
            sg[m] = g2[m]                                    # st[m] = 0 for m >= 1
        new = [0] * (Lm + 2)
        for l in range(1, Lm + 1):
            new[l] = g1[l + 1] + g2[l + 1] + rn[l + 1]
        G = new
        lb.append(Fr(G[1], ONE))
    return lb


def certify(eps, x, s0, verbose=False, lb=None):
    """eps, x: Fractions (or floats, converted exactly). The scalar part is exact rational arithmetic; h is rounded up
    to a multiple of 2^-40 at every step; lb comes from G1_lower at a float eps' <= eps (G' is increasing in eps)."""
    eps, x = Fr(eps), Fr(x)
    a = eps * x
    if a >= 1 or x <= 1:
        return None
    c2 = a * a / (1 - a); ch2 = 1 / (1 - a) ** 2
    if lb is None:
        lb = G1_lower(np.nextafter(float(eps), 0.0), s0)
    if not all(isinstance(v, Fr) or np.isfinite(v) for v in lb):
        return None                           # the recursion overflowed: G' diverges at this eps
    lbF = [v if isinstance(v, Fr) else Fr(float(v)) for v in lb]
    Q = 1 << 40
    # Psi(g) - eps x = c2 + ch2 g / (1 - c2 g)   (c - eps x = c2 exactly)
    h = Fr(0)
    for s in range(s0):
        if c2 * h >= 1:
            return None
        v = (c2 + ch2 * h / (1 - c2 * h) - x * lbF[s]) / x
        h = max(Fr(-((-v.numerator * Q) // v.denominator), Q), Fr(0))       # round up to the 2^-40 grid
    L = lbF[s0]
    # the condition Psi(g) - eps x - x L <= x g, c2 g < 1, at g' = h or at the smallest point >= h where it holds
    cond = lambda g: c2 * g < 1 and c2 + ch2 * g / (1 - c2 * g) - x * L <= x * g
    gp = h
    if not cond(gp):
        # smallest root of x c2 g^2 - beta g + k = 0 (float guess, then checked exactly, nudged upward)
        k = float(c2 - x * L); beta = float(x + c2 * c2 - ch2 - x * L * c2)
        disc = beta * beta - 4 * float(x * c2) * k
        if disc < 0 or beta <= 0:
            return None
        lo = (beta - disc ** 0.5) / (2 * float(x * c2))
        gp = Fr(max(lo, float(h)) * (1 + 1e-9))
        if not cond(gp):
            return None
    K = c2 * gp / (1 - c2 * gp)
    if verbose:
        print("eps %s x %s s0 %d: G'^(s0)_1 >= %.6f, h_s0 <= %.6f, g' = %.6f, c2 g' = %.4f, K = %.4f: CERTIFIED "
              "(exact check of Psi(g') - eps x - x L <= x g')" % (eps, x, s0, float(L), float(h), float(gp), float(c2 * gp), float(K)))
    return gp, float(K)


def full_tables(eps, s0, Lm):
    """G'^(s)_l for s <= s0, l <= Lm (lengths above Lm + 1 truncated to 0, exact for l <= Lm + 1 - s)"""
    G = np.zeros(Lm + 2); out = [G.copy()]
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
        G = new; out.append(G.copy())
    return out


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        # (i) the DP against verifyBstar's brute-force subset sums; (ii) G' non-decreasing in s; (iii) the identity (*)
        import verifyBstar as vbs, verifyB as vb
        e = 0.12
        Gp = vbs.Gp_tables(4, 12)
        T = full_tables(e, 4, 40)
        worst = 0.0
        for s in range(5):
            for l in range(1, 8 - s):
                worst = max(worst, abs(float(vb.ev(Gp[s][l], Fr(e))) - T[s][l]))
        print('(i) DP against brute-force subset sums (eps = 0.12, s <= 4, l <= 7 - s): largest difference %.1e' % worst)
        T = full_tables(e, 60, 400)
        mono = all((T[s + 1][1:300 - s] >= T[s][1:300 - s] - 1e-300).all() for s in range(59))
        print('(ii) G\'^(s)_l non-decreasing in s for s < 60, l < 300 - s:', mono)
        for y in (1.5, 2.5):
            a = e * y; c2 = a * a / (1 - a); ch2 = 1 / (1 - a) ** 2
            for s in (5, 20, 59):
                gs = sum(T[s][l] * y ** l for l in range(1, 300 - s))
                gs1 = sum(T[s + 1][l] * y ** l for l in range(1, 299 - s))
                lhs = y * gs1; rhs = c2 + ch2 * gs / (1 - c2 * gs) - y * T[s][1]
                print('(iii) eps 0.12, y %.1f, s %2d: y g_(s+1) = %.12f, Psi(g_s) - eps y - y G_1 = %.12f' % (y, s, lhs, rhs))
        sys.exit()
    if sys.argv[1] == 'scan':
        s0 = int(sys.argv[2])
        best = None
        for e in np.arange(0.100, 0.200, 0.0025):
            ok = None
            e = Fr(int(round(e * 10000)), 10000)
            lb = G1_lower(np.nextafter(float(e), 0.0), s0)
            for x in np.arange(1.05, 6.0, 0.05):
                r = certify(e, Fr(int(round(x * 100)), 100), s0, lb=lb)
                if r is not None and r[1] <= 10:
                    ok = (float(x), r)
            print('eps %.4f: %s' % (float(e), 'certified, largest x on grid %.2f (K = %.3f)' % (ok[0], ok[1][1]) if ok else 'no certificate'), flush=True)
            if ok:
                best = (e, ok)
        print('largest certified eps on the grid:', best[0] if best else None)
    elif sys.argv[1] == 'exact':
        # python3 verifyB2.py exact eps x s0: the certificate with lb from G1_lower_exact (no floating point)
        import time
        e, x, s0 = Fr(sys.argv[2]), Fr(sys.argv[3]), int(sys.argv[4])
        t0 = time.time(); lb = G1_lower_exact(e, s0)
        lbf = G1_lower(float(e), s0)
        print('lower bounds in integers (scale 2^-64, rounded down): G\'^(s0)_1 >= %.9f (float version %.9f), %.0f s'
              % (float(lb[-1]), lbf[-1] / (1 - 1e-6), time.time() - t0))
        r = certify(e, x, s0, verbose=True, lb=lb)
        if r is None:
            print('no certificate')
    else:
        e, x, s0 = Fr(sys.argv[1]), Fr(sys.argv[2]), int(sys.argv[3])
        r = certify(e, x, s0, verbose=True)
        if r is None:
            print('no certificate')
