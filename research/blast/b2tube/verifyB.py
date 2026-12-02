#!/usr/bin/env python3
"""Checks of Theorem B of PROOF.md (the percolation estimate) on small rings, in exact arithmetic.

Objects (PROOF.md section 4): ring Z_n, rows s = 0..t-1, a history M = (M_0..M_{t-1}) of subsets of Z_n,
D_0 = {} and D_{s+1} = er_s(D_s u M_s), er_s(E) = {k: k, k+1 in E} (s even) or {k: k-1, k in E} (s odd).
calM_t = {M: D_t = Z_n}; its minimal elements with D_{t-1} != Z_n are the 'minimal histories'.

 (1) enumerates every history for small (n, t), extracts the minimal ones, checks properties (a)-(e) of Lemma B2,
     and checks  sum_{minimal M} eps^|M|  <=  sum_D eps^(n-|D|) prod_runs G^(t-1)  coefficient by coefficient
     (both are polynomials in eps with non-negative integer coefficients; the comparison is done at the level of
     the exact polynomial, and also at eps = 1/20, 1/12 as Fractions against delta_n of Theorem B);
 (2) checks the generating-function identity used in Lemma B3 against the recursion for G, as polynomials;
 (3) Monte Carlo of the process with INDEPENDENT closures of density eps: frequency of 'first D = Z_n at row t'
     against delta_n (a sanity check of the inequality's direction; --mc).
    python3 verifyB.py            (about a minute)      python3 verifyB.py --mc
"""
import sys, itertools
from fractions import Fraction as Fr
from math import sqrt


def er(E, n, s):
    full = (1 << n) - 1
    if E == full:
        return full
    if s % 2 == 0:      # k in er iff k and k+1 in E
        sh = ((E >> 1) | ((E & 1) << (n - 1))) & full
    else:               # k in er iff k-1 and k in E
        sh = ((E << 1) | (E >> (n - 1))) & full
    return E & sh


def runs(E, n):
    """cyclic maximal runs of the set E != Z_n, as lists of sites in cyclic order"""
    full = (1 << n) - 1
    if E == 0:
        return []
    assert E != full
    out = []
    start = next(k for k in range(n) if not (E >> k) & 1)
    k = (start + 1) % n; cur = []
    for _ in range(n):
        if (E >> k) & 1:
            cur.append(k)
        elif cur:
            out.append(cur); cur = []
        k = (k + 1) % n
    if cur:
        out.append(cur)
    return out


def D_seq(M, n):
    D = [0]
    for s, Ms in enumerate(M):
        D.append(er(D[-1] | Ms, n, s))
    return D


def poly_add(p, q):
    r = [0] * max(len(p), len(q))
    for i, c in enumerate(p): r[i] += c
    for i, c in enumerate(q): r[i] += c
    return r


def poly_mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                r[i + j] += a * b
    return r


def G_tables(smax, lmax):
    """G[s][l] as polynomials in eps (lists of integer coefficients), l = 1..lmax, by the recursion of Lemma B3:
       G^(0) = 0, G^(s+1)_l = sum over subsets D of a line of l+1 sites of eps^(l+1-|D|) prod_{runs J of D} G^(s)_|J|"""
    G = [[[0] for _ in range(lmax + 2)]]
    for s in range(smax):
        prev = G[-1]
        # line[m] = sum over subsets of a line of m sites; lineC[m]: last site not in D (or m = 0); lineD: last in D
        cur = [[0] for _ in range(lmax + 2)]
        need = lmax + 1
        endC = [[1]] + [[0]] * need      # words ending with a closure block (or empty)
        endD = [[0]] * (need + 1)        # words ending with a D-run
        endC = [list(p) for p in endC]; endD = [list(p) for p in endD]
        for m in range(1, need + 1):
            # last block is a closure block of length j >= 1 preceded by empty or a D-run
            accC = [0]; accD = [0]
            for j in range(1, m + 1):
                epsj = [0] * j + [1]
                before = endD[m - j] if m - j > 0 else [1]
                accC = poly_add(accC, poly_mul(epsj, before))
                if j <= lmax + 1 and j < len(prev) :
                    beforeD = endC[m - j]                     # a D-run of length j preceded by empty or closure block
                    accD = poly_add(accD, poly_mul(prev[j] if j < len(prev) else [0], beforeD))
            endC[m] = accC; endD[m] = accD
        for l in range(1, lmax + 1):
            cur[l] = poly_add(endC[l + 1], endD[l + 1])
        # G^(s)_l for l = lmax+1 is needed as a factor only up to index lmax+1; extend consistently with zeros
        G.append(cur)
    return G


def brute_G(prev, l):
    """direct sum over subsets of a line of l+1 sites"""
    tot = [0]
    m = l + 1
    for D in range(1 << m):
        w = [0] * (m - bin(D).count('1')) + [1]
        k = 0
        ok = True
        while k < m:
            if (D >> k) & 1:
                j = k
                while j < m and (D >> j) & 1:
                    j += 1
                if j - k >= len(prev):
                    ok = False; break
                w = poly_mul(w, prev[j - k]); k = j
            else:
                k += 1
        if ok:
            tot = poly_add(tot, w)
    return tot


def ev(p, x):
    return sum(Fr(c) * x ** i for i, c in enumerate(p))


def check_minimal(n, t):
    full = (1 << n) - 1
    dead = {}
    for M in itertools.product(range(1 << n), repeat=t):
        D = D_seq(M, n)
        if D[t] == full:
            dead[M] = D
    # minimal elements: no single site can be removed
    minimal = []
    for M, D in dead.items():
        mini = True
        for s in range(t):
            for k in range(n):
                if (M[s] >> k) & 1:
                    M2 = list(M); M2[s] &= ~(1 << k)
                    if tuple(M2) in dead:
                        mini = False; break
            if not mini:
                break
        if mini and D[t - 1] != full:
            minimal.append((M, D))
    lhs = [0]
    for M, D in minimal:
        size = sum(bin(m).count('1') for m in M)
        lhs = poly_add(lhs, [0] * size + [1])
        # (a) M_s and D_s disjoint; (b) E_{t-1} = Z_n; (c) E_s != Z_n for s <= t-2; (d) runs of E_s have length >= 2
        for s in range(t):
            assert M[s] & D[s] == 0, ('a', n, t, M)
            E = M[s] | D[s]
            if s == t - 1:
                assert E == full, ('b', n, t, M)
            else:
                assert E != full, ('c', n, t, M)
                assert all(len(r) >= 2 for r in runs(E, n)), ('d', n, t, M)
                # (e) runs of D_{s+1} <-> runs of E_s, one site shorter; |M| = n + sum_s r(E_s)
                assert sorted(len(r) - 1 for r in runs(E, n)) == sorted(len(r) for r in runs(D[s + 1], n)), ('e', n, t, M)
        assert size == n + sum(len(runs(M[s] | D[s], n)) for s in range(t - 1)), ('count', n, t, M)
    # the bound of Lemma B3: sum over D != Z_n of eps^(n-|D|) prod_{runs} G^(t-1)_{|run|}
    G = G_tables(t - 1, n)[t - 1]
    rhs = [0]
    for D in range(full):
        w = [0] * (n - bin(D).count('1')) + [1]
        for r in runs(D, n):
            w = poly_mul(w, G[len(r)])
        rhs = poly_add(rhs, w)
    L = max(len(lhs), len(rhs))
    lhs += [0] * (L - len(lhs)); rhs += [0] * (L - len(rhs))
    assert all(a <= b for a, b in zip(lhs, rhs)), (n, t, lhs, rhs)
    return len(dead), len(minimal), lhs, rhs


def fixed_point(eps, x):
    """c, g* of Theorem B for a real eps and x (floats); returns None if the condition fails"""
    c = eps * x / (1 - eps * x)
    b = x - 1 - 2 * c
    disc = b * b - 4 * x * c * c
    if b <= 0 or disc < 0:
        return None
    g = (b - sqrt(disc)) / (2 * x * c)
    return c, g


def delta(eps, x, n):
    c, g = fixed_point(eps, x)
    return eps ** n + n * x ** (-n) * c * g / (1 - c * g)


if __name__ == '__main__':
    if '--mc' in sys.argv:
        import numpy as np
        rng = np.random.default_rng(5)
        for (n, eps, x) in ((4, 0.09, 2.618), (6, 0.09, 2.618), (6, 0.05, 4.0), (8, 0.09, 2.618)):
            reps, tmax = 400000, 60
            D = np.zeros((reps, n), dtype=bool)
            first = np.zeros(tmax + 1)
            alive = np.ones(reps, dtype=bool)
            for s in range(tmax):
                E = D | (rng.random((reps, n)) < eps)
                full = E.all(1)
                Dn = E & np.roll(E, -1, axis=1) if s % 2 == 0 else E & np.roll(E, 1, axis=1)
                Dn[full] = True
                newly = alive & full
                first[s + 1] = newly.sum() / alive.sum()
                alive &= ~full
                D = Dn
            print('n %d eps %.3f: largest frequency of first death at a given row (given alive) %.3e +- %.1e;  delta_n = %.3e'
                  % (n, eps, first.max(), sqrt(first.max() / reps), delta(eps, x, n)))
        sys.exit()
    # (2) recursion against the brute-force subset sum
    Gt = G_tables(3, 6)
    for s in range(3):
        for l in range(1, 6):
            b = brute_G(Gt[s], l)
            g = Gt[s + 1][l]
            L = max(len(b), len(g))
            assert b + [0] * (L - len(b)) == g + [0] * (L - len(g)), (s, l)
    print('recursion for G agrees with the direct subset sum (s <= 3, l <= 5)')
    # (2') generating-function inequality x g_{s+1}(x) <= Phi(g_s(x)) and the fixed point, at rational points
    for eps, x in ((Fr(1, 20), Fr(4)), (Fr(9, 100), Fr(2618, 1000)), (Fr(1, 12), Fr(5, 2))):
        fp = fixed_point(float(eps), float(x))
        assert fp is not None
        c, gstar = fp
        G = G_tables(6, 14)
        for s in range(7):
            gs = float(sum(ev(G[s][l], eps) * x ** l for l in range(1, 15)))
            assert gs <= gstar + 1e-12, (eps, x, s, gs, gstar)
        print('eps %s x %s: c = %.5f, g* = %.5f, c g* = %.5f; truncated g_s(x) (l <= 14), s = 1..6: %s'
              % (eps, x, c, gstar, c * gstar, ' '.join('%.5f' % float(sum(ev(G[s][l], eps) * x ** l for l in range(1, 15))) for s in range(1, 7))))
    # (1) minimal histories
    for (n, t) in ((2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3), (3, 4), (4, 1), (4, 2), (4, 3), (4, 4), (5, 1), (5, 2), (5, 3), (6, 2), (6, 3), (7, 2)):
        nd, nm, lhs, rhs = check_minimal(n, t)
        for eps, x in ((Fr(1, 20), 4.0), (Fr(1, 12), 2.5)):
            assert float(ev(lhs, eps)) <= float(ev(rhs, eps)) <= delta(float(eps), x, n) * (1 + 1e-12), (n, t, eps)
        print('n %d t %d: %7d histories reach Z_n, %5d minimal with first death at row t; (a)-(e) hold; '
              'sum eps^|M| at eps=1/12: %.3e <= Lemma B3 %.3e <= delta_n %.3e'
              % (n, t, nd, nm, float(ev(lhs, Fr(1, 12))), float(ev(rhs, Fr(1, 12))), delta(1 / 12, 2.5, n)))
    print('ALL CHECKS PASSED')
