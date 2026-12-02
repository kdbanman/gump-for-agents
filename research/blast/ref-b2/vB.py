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


# ---------------- Theorem B* (b2tube PROOF2.md section 3) ----------------
def cstar(eps, x):
    a = eps * x
    if a >= 1:
        return -1
    return x * (1 - a) - (1 + a + a * a) - 2 * a * math.sqrt(a * x)


def bstar_threshold():
    """largest eps with some x > 1 satisfying (C*), by bisection over eps and a fine grid in x"""
    import numpy as np
    def ok(e):
        xs = np.linspace(1.0000001, min(60, 1 / e - 1e-9), 200001)
        a = e * xs
        v = xs * (1 - a) - (1 + a + a * a) - 2 * a * np.sqrt(a * xs)
        return v.max() >= 0, xs[v.argmax()]
    lo, hi = 0.05, 0.2
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if ok(mid)[0] else (lo, mid)
    print(f'(C*) threshold by bisection: eps = {lo:.8f} (1/9 = {1 / 9:.8f}), maximiser x = {ok(lo)[1]:.5f}')
    print(f'(C*) at (1/9, 9/4) exactly: {Fr(9, 4) * (1 - Fr(1, 4)) - (1 + Fr(1, 4) + Fr(1, 16))} vs 2 a sqrt(a x) = 3/8')
    for e in (0.035, 0.05, 1 / 12, 0.09, 0.1):
        xs = np.linspace(1.0000001, min(60, 1 / e - 1e-9), 200001)
        a = e * xs
        v = xs * (1 - a) - (1 + a + a * a) - 2 * a * np.sqrt(a * xs)
        print(f'   eps = {e:.4f}: largest x with (C*) = {xs[v >= 0].max():.3f}')


def gprime(n, t):
    """G'^{(s)}_l for s = t-1 as polynomials (coefficient lists) in eps, l = 1..n (subsets of a line of l+1 sites
    whose runs are pairwise >= 2 apart)"""
    def padd(p, q):
        r = [0] * max(len(p), len(q))
        for i, v in enumerate(p): r[i] += v
        for i, v in enumerate(q): r[i] += v
        return r

    def pmul(p, q):
        if not p or not q: return []
        r = [0] * (len(p) + len(q) - 1)
        for i, a in enumerate(p):
            if a:
                for j, b in enumerate(q):
                    r[i + j] += a * b
        return r
    G = {l: [] for l in range(1, n + 2)}       # G^(0) = 0
    for s in range(t - 1):
        G2 = {}
        for l in range(1, n + 2):
            m = l + 1
            acc = []
            for D in range(1 << m):
                rs = []
                cur = 0
                for i in range(m):
                    if (D >> i) & 1:
                        cur += 1
                    else:
                        if cur: rs.append((i - cur, cur))
                        cur = 0
                if cur: rs.append((m - cur, cur))
                if any(rs[k + 1][0] - (rs[k][0] + rs[k][1]) < 2 for k in range(len(rs) - 1)):
                    continue
                term = [0] * (m - bin(D).count('1')) + [1]
                for (_, L) in rs:
                    term = pmul(term, G.get(L, []))
                    if not term: break
                if term:
                    acc = padd(acc, term)
            G2[l] = acc
        G = G2
    return G, padd, pmul


def bstar_enum(n, t):
    """coefficientwise: sum over minimal histories eps^|M|  <=  sum_{D eroded} eps^{n-|D|} prod G'^{(t-1)}"""
    full = (1 << n) - 1
    rows = range(1 << n)
    hist = list(itertools.product(rows, repeat=t))
    inM = {M: Dseq(M, n)[t] == full for M in hist}
    cnt = {}
    for M in hist:
        if not inM[M] or Dseq(M, n)[t - 1] == full:
            continue
        if any(inM[tuple(M[:s] + (M[s] & ~(1 << j),) + M[s + 1:])] for s in range(t) for j in range(n) if (M[s] >> j) & 1):
            continue
        k = sum(bin(m).count('1') for m in M)
        cnt[k] = cnt.get(k, 0) + 1
    G, padd, pmul = gprime(n, t)
    rhs = []
    for D in range(1 << n):
        if D == full:
            continue
        rs = runs(D, n)
        if any(l > n - 2 for (_, l) in rs) and D != 0:
            continue
        # cyclic separation >= 2
        if len(rs) > 1:
            ends = sorted(rs)
            bad = False
            for k in range(len(ends)):
                a1, l1 = ends[k]; a2, _ = ends[(k + 1) % len(ends)]
                if (a2 - (a1 + l1)) % n < 2:
                    bad = True
            if bad:
                continue
        term = [0] * (n - bin(D).count('1')) + [1]
        for (_, l) in rs:
            term = pmul(term, G.get(l, []))
            if not term: break
        if term or D == 0:
            rhs = padd(rhs, term if D else [0] * n + [1])
    over = [k for k in cnt if cnt[k] > (rhs[k] if k < len(rhs) else 0)]
    e, x = Fr(1, 9), Fr(9, 4)
    tot = sum(v * e ** k for k, v in cnt.items())
    print(f'B* n={n} t={t}: minimal-history counts {dict(sorted(cnt.items()))}; RHS coefficients '
          f'{ {k: rhs[k] for k in sorted(cnt)} }; k with count > RHS: {over}; at (1/9, 9/4): sum = {float(tot):.4e} '
          f'<= eps^n + n x^-n = {float(e ** n + n * x ** -n):.4e}: {tot <= e ** n + n * x ** -n}')
    return len(over) + (0 if tot <= e ** n + n * x ** -n else 1)


if __name__ == '__main__' and sys.argv[1] == 'bstar':
    bstar_threshold()
    bad = 0
    for (n, t) in ((3, 2), (3, 3), (4, 2), (4, 3), (5, 2), (5, 3), (6, 2), (4, 4)):
        bad += bstar_enum(n, t)
    print('PASS' if bad == 0 else 'FAIL')
