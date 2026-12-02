#!/usr/bin/env python3
"""blast/b2free: checks of the Peierls bound of PROOF.md (Proposition 2) and of its certificates.

  check_peierls.py cert       exact (Fraction) verification of the certificates (eps, z, f) of Lemma 4:
                              u = eps z < 1, kappa f < 1, Psi(f) <= f; prints the rate ln z and delta_1(L)
  check_peierls.py exact      exact (Fraction) P_full(T = t), rings of 3..6 cells, against delta_1
  check_peierls.py float      float P_full(T = t), rings of 3..12 cells, t <= 60, against delta_1, for the
                              percolation chain (alive next iff an open site with a live cell among itself and its
                              two neighbours: the worst chain the proof covers) and for the line chain itself
"""
import sys
from fractions import Fraction as Fr
import numpy as np
import line


def psi(eps, z, f):
    u = eps * z
    kappa = u ** 3 / (z * z * (1 - u))
    assert 0 < u < 1 and kappa * f < 1
    return u / (1 - u) + (f / (z * z)) / ((1 - u) ** 2 * (1 - kappa * f)), kappa


def delta1(eps, L, z, f):
    """Proposition 2: P_full(T = t) <= eps^L + L z^-L x/(1-x), x = kappa f, for every t >= 1"""
    val, kappa = psi(eps, z, f)
    assert val <= f, "not a certificate"
    x = kappa * f
    return eps ** L + L * z ** (-L) * x / (1 - x)


# certificates: (eps, z, f).  First block: z = 1/(2 eps), f = 5, valid for every eps <= 1/5 (PROOF, Corollary 3).
CERTS = [(Fr(1, 5), Fr(5, 2), Fr(5)), (Fr(1, 10), Fr(5), Fr(5)), (Fr(1, 20), Fr(10), Fr(5)),
         (Fr(1, 100), Fr(50), Fr(5)),
         # second block: sharper rates, found by `search` below (z on a grid of 1/20) and verified here exactly
         (Fr(3, 20), Fr(9, 2), Fr(6)), (Fr(1, 10), Fr(79, 10), Fr(8)), (Fr(1, 20), Fr(359, 20), Fr(17)),
         (Fr(1, 50), Fr(959, 20), Fr(40)), (Fr(1, 100), Fr(1959, 20), Fr(80))]


def search(eps, zs, fs):
    best = None
    for z in zs:
        if eps * z >= 1:
            continue
        for f in fs:
            try:
                val, kappa = psi(eps, z, f)
            except AssertionError:
                continue
            if val <= f and (best is None or z > best[0]):
                best = (z, f)
    return best


def pt_float(L, a, tmax):
    P = line.kernel(L, a)
    v = np.zeros(1 << L); v[-1] = 1.0
    out, prev = [], 0.0
    for t in range(1, tmax + 1):
        v = v @ P
        out.append(v[0] - prev); prev = v[0]
    return out


def pt_exact(L, a, tmax):
    N = 1 << L
    rows = []
    for x in range(N):
        s = [((x >> ((j - 1) % L)) & 1) + ((x >> j) & 1) + ((x >> ((j + 1) % L)) & 1) for j in range(L)]
        row = [Fr(1)]
        for j in range(L):                      # after the loop index y has bit j = cell j
            row = [p * (1 - a[s[j]]) for p in row] + [p * a[s[j]] for p in row]
        rows.append(row)
    v = [Fr(0)] * N; v[N - 1] = Fr(1)
    out, prev = [], Fr(0)
    for t in range(1, tmax + 1):
        v = [sum(v[x] * rows[x][y] for x in range(N) if v[x]) for y in range(N)]
        out.append(v[0] - prev); prev = v[0]
    return out


def eps_row(r1, r2):
    """Theorem 2: sqrt of P(two cells of one cube both closed) = sqrt(1 - 2 r1^2 r2 + r1^3 r2^2)"""
    return (1 - 2 * r1 * r1 * r2 + r1 ** 3 * r2 ** 2) ** 0.5


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'row':
        worst = 0.0
        for rho in (0.965, 0.98):
            et = eps_row(rho, rho)
            assert et <= 0.2
            for L in range(4, 13, 2):
                d = et ** L + L * (2 * et) ** L * (5 * et * et) / (1 - 5 * et * et)      # delta_1 with z = 1/(2 eps), f = 5
                out = []
                for perc in (True, False):
                    P = line.row_kernel(L, rho, rho, perc=perc)
                    v = np.zeros(1 << L); v[-1] = 1.0
                    prev, m = 0.0, 0.0
                    for t in range(60):
                        v = v @ P
                        m = max(m, v[0] - prev); prev = v[0]
                    out.append(m)
                worst = max(worst, out[0] / d, out[1] / d)
                print(f'row, shared coins, rho={rho} (eps~={et:.4f}) L={L}: max_t P(T=t) comparison chain {out[0]:.4e}, '
                      f'row chain {out[1]:.4e}; delta_1 {d:.4e}; ratios {out[0] / d:.4f} {out[1] / d:.4f}')
                assert out[0] <= d and out[1] <= d
        print(f'PASS (largest ratio {worst:.4f})')
        sys.exit(0)
    if cmd == 'cert':
        for eps, z, f in CERTS:
            val, kappa = psi(eps, z, f)
            ok = val <= f
            print(f'eps={eps} z={z} f={f}: Psi(f)={float(val):.6f} <= f {ok}; x={float(kappa * f):.5f}; '
                  f'rate ln z={float(np.log(float(z))):.4f}; delta_1(L=20)={float(delta1(eps, 20, z, f)):.3e}')
            assert ok
        print('search (z on a grid of 1/20, f in 1..60): largest certified z')
        for eps in [Fr(k, 100) for k in (24, 22, 21, 20, 15, 10, 5, 2, 1)]:
            b = search(eps, [Fr(k, 20) for k in range(21, 2001)], [Fr(k) for k in list(range(1, 61)) + [80, 100, 200]])
            if b is None:
                print(f'  eps={float(eps):.2f}: no certificate on the grid')
                continue
            print(f'  eps={float(eps):.2f}: z={float(b[0]):.2f} f={b[1]} rate ln z={np.log(float(b[0])):.4f} '
                  f'(eps z = {float(eps * b[0]):.3f}; ln(1/eps) = {np.log(1 / float(eps)):.4f})')
        print('PASS')
    elif cmd == 'exact':
        worst = Fr(0)
        for eps in (Fr(1, 5), Fr(1, 10)):
            q = 1 - eps
            for L in range(3, 7):
                d = delta1(eps, L, 1 / (2 * eps), Fr(5))
                assert d <= (2 * eps) ** L * (1 + Fr(L, 4))
                pt = pt_exact(L, [Fr(0), q, q, q], 14 if L == 6 else 25)
                m = max(pt)
                worst = max(worst, m / d)
                print(f'eps={eps} L={L}: max_t P_full(T=t) = {float(m):.6e} (exact, t={pt.index(m) + 1}); '
                      f'delta_1 = {float(d):.6e}; ratio {float(m / d):.4f}')
                assert m <= d
        print(f'PASS (largest ratio {float(worst):.4f})')
    elif cmd == 'float':
        worst = 0.0
        for eps in (0.05, 0.1, 0.15, 0.2):
            q = 1 - eps
            rho = q ** (1 / 3)
            for L in range(3, 13):
                d = float(delta1(Fr(eps).limit_denominator(1000), L, 1 / (2 * Fr(eps).limit_denominator(1000)), Fr(5)))
                m1 = max(pt_float(L, [0.0, q, q, q], 60))
                m2 = max(pt_float(L, line.alive_prob(line.coin_law(rho, rho)), 60))
                worst = max(worst, m1 / d, m2 / d)
                print(f'eps={eps} L={L}: max_t P(T=t) percolation {m1:.4e}, line chain (rho={rho:.4f}) {m2:.4e}; '
                      f'delta_1 {d:.4e}; ratios {m1 / d:.4f} {m2 / d:.4f}')
                assert m1 <= d * (1 + 1e-9) and m2 <= d * (1 + 1e-9)
        print(f'PASS (largest ratio {worst:.4f})')


def thm_check():
    """Theorem 1 against the exact ln tau of data/line_tau.txt (rows with eps <= 1/5) and Theorem 2 against
    data/row_tau.txt: lower bound <= exact <= upper bound"""
    import re, math
    n = 0
    for fn, col, row in (('data/line_tau.txt', r'ln_tau=(\S+)', False),
                         ('data/row_tau.txt', r'shared coins=(\S+)', True)):
        for l in open(fn):
            m = re.match(r'rho1=(\S+) rho2=(\S+) L=(\d+)', l)
            r1, r2, L = float(m.group(1)), float(m.group(2)), int(m.group(3))
            q = r1 * r1 * r2
            e = eps_row(r1, r2) if row else 1 - q
            if e > 0.2:
                continue
            exact = float(re.search(col, l).group(1))
            lower = L * math.log(1 / (2 * e)) - math.log(1 + L / 4) - math.log(4 * math.log(2) + 2 * L * L * math.log(1 / q))
            upper = L * math.log(1 / ((1 - r1) ** 2 * (1 - r2)))
            print(f'{"row " if row else "line"} rho=({r1},{r2}) L={L}: {lower:8.3f} <= {exact:8.3f} <= {upper:8.3f}')
            assert lower <= exact <= upper
            n += 1
    print(f'PASS ({n} rows)')


if __name__ == '__main__' and sys.argv[1] == 'thm':
    thm_check()
