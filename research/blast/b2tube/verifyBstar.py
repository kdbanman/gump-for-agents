#!/usr/bin/env python3
"""Checks of Theorem B* of PROOF2.md section 3 (Theorem B of PROOF.md with the eroded-set constraint kept in the
counting; threshold 1/9 instead of phi^-5), in exact arithmetic on small rings, reusing verifyB.py.

 (1) G'^(s)_l (subsets of a line of l+1 sites whose runs are pairwise separated by at least two sites) by brute
     force, as polynomials in eps; checks G' <= G (verifyB's tables) coefficient by coefficient;
 (2) for every ring (n, t) of verifyB.py: sum over minimal histories of eps^|M| (verifyB.check_minimal, which also
     re-checks Lemma B2 (a)-(e)) <= sum over D != Z_n with cyclic run separation >= 2 of eps^(n-|D|) prod G'^(t-1),
     coefficient by coefficient, and both <= eps^n + n x^-n at (eps, x) = (1/9, 9/4) and (1/12, best x), exactly;
 (3) the fixed point: the truncated g_s(x) = sum_{l <= 14} G'^(s)_l x^l stays below g* (s <= 6) at three points;
 (4) the condition: x(1 - eps x) - (1 + eps x + eps^2 x^2) >= 2 eps^(3/2) x^2 holds at (1/9, 9/4) with equality,
     and the largest eps for which some x > 1 satisfies it is 1/9 (scan).
    python3 verifyBstar.py          (about two minutes)
"""
import sys
from fractions import Fraction as Fr
from math import sqrt
import verifyB as vb


def sep2_line_subsets(m):
    """subsets of {0..m-1} whose runs are pairwise separated by >= 2 sites, with their run lengths"""
    out = []
    for D in range(1 << m):
        runs, k, ok, last_end = [], 0, True, None
        while k < m:
            if (D >> k) & 1:
                j = k
                while j < m and (D >> j) & 1:
                    j += 1
                if last_end is not None and k - last_end < 2:
                    ok = False
                runs.append(j - k); last_end = j; k = j
            else:
                k += 1
        if ok:
            out.append((bin(D).count('1'), runs))
    return out


def Gp_tables(smax, Lm):
    """G'[s][l], l = 1..Lm - s, polynomials in eps"""
    subs = {m: sep2_line_subsets(m) for m in range(1, Lm + 2)}
    G = [[[0] for _ in range(Lm + 2)]]
    for s in range(smax):
        prev = G[-1]
        cur = [[0] for _ in range(Lm + 2)]
        for l in range(1, Lm - s):
            tot = [0]
            for size, runs in subs[l + 1]:
                w = [0] * (l + 1 - size) + [1]
                for r in runs:
                    w = vb.poly_mul(w, prev[r])
                tot = vb.poly_add(tot, w)
            cur[l] = tot
        G.append(cur)
    return G


def cond(eps, x):
    """the condition of Theorem B*: x > 1, a = eps x < 1, x(1-a) - (1+a+a^2) >= 2 a sqrt(a x)"""
    a = eps * x
    return x > 1 and a < 1 and x * (1 - a) - (1 + a + a * a) >= 2 * a * sqrt(a * x) - 1e-15


def gstar(eps, x):
    a = eps * x
    c = a / (1 - a); ch2 = 1 / (1 - a) ** 2; c2 = a * a / (1 - a)
    beta = x + c * c2 - ch2
    disc = beta * beta - 4 * x * c2 * c
    assert beta > 0 and disc >= -1e-15
    return c2, (beta - sqrt(max(disc, 0))) / (2 * x * c2)


def best_x(eps):
    xs = [1 + i / 1000 for i in range(1, 60000)]
    good = [x for x in xs if cond(eps, x)]
    return max(good) if good else None


if __name__ == '__main__':
    # (4) the threshold
    a = Fr(1, 4); x = Fr(9, 4)
    assert x * (1 - a) - (1 + a + a * a) == Fr(3, 8) and 2 * a * Fr(3, 4) == Fr(3, 8)   # sqrt(a x) = 3/4
    lo, hi = 0.0, 0.2
    for _ in range(40):
        mid = (lo + hi) / 2
        if any(cond(mid, 1 + i / 2000) for i in range(1, 40000)):
            lo = mid
        else:
            hi = mid
    print('(4) condition: equality at eps = 1/9, x = 9/4 (exact); largest eps with some x in (1, 21) satisfying it: '
          '%.6f' % lo)
    for e in (0.035, 0.05, 1 / 12, 0.09, 0.1, 1 / 9):
        print('    eps = %.4f: largest x (grid 0.001) = %.3f' % (e, best_x(e)))
    # (1) G' <= G
    Gp = Gp_tables(4, 12)
    G = vb.G_tables(4, 8)
    for s in range(5):
        for l in range(1, 8 - s):
            p, q = Gp[s][l], G[s][l]
            L = max(len(p), len(q))
            p = p + [0] * (L - len(p)); q = q + [0] * (L - len(q))
            assert all(0 <= u <= v for u, v in zip(p, q)), (s, l)
    print("(1) G'^(s)_l <= G^(s)_l coefficientwise for s <= 4, l <= 7 - s")
    # (2) rings
    pts = [(Fr(1, 9), Fr(9, 4)), (Fr(1, 12), Fr(best_x(1 / 12)).limit_denominator(1000))]
    for (n, t) in ((2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3), (3, 4), (4, 1), (4, 2), (4, 3), (4, 4),
                   (5, 1), (5, 2), (5, 3), (6, 2), (6, 3), (7, 2)):
        nd, nm, lhs, rhs_old = vb.check_minimal(n, t)
        Gt = Gp_tables(t - 1, n + t + 2)[t - 1]
        full = (1 << n) - 1
        rhs = [0]
        for D in range(full):
            rs = vb.runs(D, n)
            # cyclic separation >= 2 between consecutive runs (only matters with >= 2 runs)
            if len(rs) >= 2:
                gaps_ok = True
                for i in range(len(rs)):
                    end = rs[i][-1]; nxt = rs[(i + 1) % len(rs)][0]
                    if (nxt - end - 1) % n < 2:
                        gaps_ok = False
                if not gaps_ok:
                    continue
            w = [0] * (n - bin(D).count('1')) + [1]
            for r in rs:
                w = vb.poly_mul(w, Gt[len(r)])
            rhs = vb.poly_add(rhs, w)
        L = max(len(lhs), len(rhs))
        l2 = lhs + [0] * (L - len(lhs)); r2 = rhs + [0] * (L - len(rhs))
        assert all(u <= v for u, v in zip(l2, r2)), (n, t)
        for eps, xx in pts:
            assert cond(float(eps), float(xx))
            bound = eps ** n + n * xx ** (-n)
            assert vb.ev(lhs, eps) <= vb.ev(rhs, eps) <= bound, (n, t, eps)
        print('(2) n %d t %d: %5d minimal histories; at eps = 1/9: sum eps^|M| = %.3e <= sum over D of G\' = %.3e <= '
              'eps^n + n x^-n = %.3e' % (n, t, nm, float(vb.ev(lhs, pts[0][0])), float(vb.ev(rhs, pts[0][0])),
                                         float(pts[0][0] ** n + n * pts[0][1] ** (-n))))
    # (3) fixed point
    Gp = Gp_tables(6, 22)
    for eps, x in ((Fr(1, 9), Fr(9, 4)), (Fr(1, 12), Fr(3)), (Fr(1, 20), Fr(6))):
        assert cond(float(eps), float(x))
        c2, g = gstar(float(eps), float(x))
        vals = [float(sum(vb.ev(Gp[s][l], eps) * x ** l for l in range(1, 15))) for s in range(1, 7)]
        assert all(v <= g + 1e-12 for v in vals)
        print("(3) eps %s x %s: g* = %.5f, c2 g* = %.4f; truncated g_s(x), s = 1..6: %s"
              % (eps, x, g, c2 * g, ' '.join('%.5f' % v for v in vals)))
    print('ALL CHECKS PASSED')
