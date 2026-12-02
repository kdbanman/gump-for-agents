#!/usr/bin/env python3
"""ref-b2: independent check of b2tube PROOF.md Theorem B (brick-lattice percolation on a ring, product bound on
closures), written from the statement in PROOF.md section 4 without b2tube's code.

  vB.py enum n t       every history (C_0, ..., C_{t-1}), C_s subset of Z_n: D_0 = {}, D_{s+1} = er_s(D_s u C_s);
                       the minimal histories M with D_t = Z_n, D_{t-1} != Z_n; checks Lemma B2 (a)-(e) and
                       |M| = n + sum_{s<=t-2} #runs(E_s); prints sum_M eps^|M| at eps = 1/20, 1/12, 0.09 against
                       eps^n + n x^-n c g*/(1 - c g*)
  vB.py chain n eps tmax   independent closures: exact P(D_t = Z_n, D_{t-1} != Z_n) (Markov chain on D) against
                       the bound eps^n + n x^-n
  vB.py x              x(eps) for the values quoted in the proof
"""
import sys, math, itertools
from fractions import Fraction as Fr


def er(E, s, n):
    full = (1 << n) - 1
    rotm = ((E >> 1) | ((E & 1) << (n - 1))) & full     # bit k <- bit k+1
    rotp = ((E << 1) | (E >> (n - 1))) & full          # bit k <- bit k-1
    return E & rotm if s % 2 == 0 else E & rotp


def runs(E, n):
    full = (1 << n) - 1
    if E == 0:
        return []
    if E == full:
        return [(0, n)]
    st = next(j for j in range(n) if not (E >> j) & 1)
    out, cur = [], None
    for k in range(1, n + 1):
        p = (st + k) % n
        if (E >> p) & 1:
            if cur is None:
                cur = [p, 0]
            cur[1] += 1
        elif cur is not None:
            out.append(tuple(cur)); cur = None
    if cur is not None:
        out.append(tuple(cur))
    return out


def Dseq(M, n):
    D = [0]
    for s, C in enumerate(M):
        D.append(er(D[-1] | C, s, n))
    return D


def xof(eps):
    """x = v^2, v the larger root of eps v^2 (v+1) = v - 1 (None if eps > phi^-5)"""
    f = lambda v: eps * v * v * (v + 1) - (v - 1)
    phi = (1 + 5 ** 0.5) / 2
    if f(phi) > 0:
        return None
    lo, hi = phi, 1 / eps ** 0.5 + 10
    while f(hi) < 0:
        hi *= 2
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(mid) <= 0:
            lo = mid
        else:
            hi = mid
    return lo * lo


def bound_terms(eps, n):
    x = xof(eps)
    y = x
    c = eps * y / (1 - eps * y)
    beta = y - 1 - 2 * c
    disc = beta * beta - 4 * y * c * c
    g = (beta - math.sqrt(max(disc, 0))) / (2 * y * c)
    return x, eps ** n + n * x ** (-n) * c * g / (1 - c * g), eps ** n + n * x ** (-n)


def enum(n, t):
    full = (1 << n) - 1
    rows = range(1 << n)
    inM = {}
    hist = list(itertools.product(rows, repeat=t))
    for M in hist:
        D = Dseq(M, n)
        inM[M] = D[t] == full
    star = []
    for M in hist:
        if not inM[M]:
            continue
        D = Dseq(M, n)
        if D[t - 1] == full:
            continue
        minimal = True
        for s in range(t):
            for j in range(n):
                if (M[s] >> j) & 1:
                    M2 = list(M); M2[s] &= ~(1 << j)
                    if inM[tuple(M2)]:
                        minimal = False; break
            if not minimal:
                break
        if minimal:
            star.append(M)
    bad = []
    for M in star:
        D = Dseq(M, n)
        E = [D[s] | M[s] for s in range(t)]
        if any(M[s] & D[s] for s in range(t)): bad.append(('a', M))
        if E[t - 1] != full: bad.append(('b', M))
        if any(E[s] == full for s in range(t - 1)): bad.append(('c', M))
        if any(l < 2 for s in range(t - 1) for (_, l) in runs(E[s], n)): bad.append(('d', M))
        # (e) E_s = union of par_s(I) over runs I of D_{s+1}
        for s in range(t - 1):
            par = 0
            for (a, l) in runs(D[s + 1], n):
                for i in range(l):
                    par |= 1 << ((a + i) % n)
                extra = (a + l) % n if s % 2 == 0 else (a - 1) % n
                par |= 1 << extra
            if par != E[s]:
                bad.append(('e', M)); break
        size = sum(bin(m).count('1') for m in M)
        if size != n + sum(len(runs(E[s], n)) for s in range(t - 1)):
            bad.append(('count', M))
    print(f'n={n} t={t}: {len(hist)} histories, {len(star)} minimal (D_t full, D_(t-1) not); violations {len(bad)}'
          + (f' first {bad[0]}' if bad else ''))
    for e in (1 / 20, 1 / 12, 0.09):
        tot = sum(e ** sum(bin(m).count('1') for m in M) for M in star)
        x, b1, b2 = bound_terms(e, n)
        print(f'   eps={e:.4f}: sum over minimal M of eps^|M| = {tot:.4e}  <=  eps^n + n x^-n cg/(1-cg) = {b1:.4e}'
              f' (x = {x:.3f}): {tot <= b1}')
    return len(bad)


def chain(n, eps, tmax):
    full = (1 << n) - 1
    N = 1 << n
    # transition D -> er_s(D u C), C independent with density eps
    import numpy as np
    pc = np.array([eps ** bin(C).count('1') * (1 - eps) ** (n - bin(C).count('1')) for C in range(N)])
    v = np.zeros(N); v[0] = 1.0
    x, b1, b2 = bound_terms(eps, n)
    worst = 0
    for t in range(1, tmax + 1):
        s = t - 1
        w = np.zeros(N)
        for D in range(N):
            if v[D] == 0 or D == full:
                continue
            for C in range(N):
                w[er(D | C, s, n)] += v[D] * pc[C]
        pt = w[full]
        worst = max(worst, pt)
        w[full] = 0
        v = w
    print(f'chain n={n} eps={eps}: max_t<={tmax} P(D_t = Z_n, D_(t-1) != Z_n) = {worst:.4e}; bound eps^n + n x^-n = '
          f'{b2:.4e} (x = {x:.3f}); ratio {worst / b2:.4f}')


if __name__ == '__main__':
    if sys.argv[1] == 'enum':
        nb = enum(int(sys.argv[2]), int(sys.argv[3]))
        print('PASS' if nb == 0 else 'FAIL')
    elif sys.argv[1] == 'chain':
        chain(int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]))
    else:
        phi = (1 + 5 ** 0.5) / 2
        print(f'phi^-5 = {phi ** -5:.5f}')
        for e in (0.035, 0.05, 1 / 12, 0.09, 0.044, 0.0901):
            print(f'eps = {e:.4f}: x = {xof(e)}')
