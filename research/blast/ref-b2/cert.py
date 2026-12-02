#!/usr/bin/env python3
"""ref-b2: b2free's Lemma 4 certificates and Corollary 3 in exact rationals (own code), and the constants of
Theorems 1, 2 and Corollary 7.

  cert.py      prints each check and PASS/FAIL
"""
import sys
from fractions import Fraction as Fr
import math


def certificate(eps, z, f):
    u = eps * z
    if not u < 1:
        return False, None
    kap = u ** 3 / (z * z * (1 - u))
    if not kap * f < 1:
        return False, None
    psi = u / (1 - u) + f / (z * z * (1 - u) ** 2 * (1 - kap * f))
    return psi <= f, psi


def main():
    ok = True
    # Theorem 1' rates (b2free PROOF.md section 0 and data/check_cert.txt)
    certs = [(Fr(1, 5), Fr(5, 2), 5), (Fr(3, 20), Fr(9, 2), 6), (Fr(1, 10), Fr(79, 10), 8),
             (Fr(1, 20), Fr(359, 20), 17), (Fr(1, 50), Fr(959, 20), 40), (Fr(1, 100), Fr(1959, 20), 80)]
    claimed = [0.916, 1.504, 2.067, 2.888, 3.870, 4.585]
    for (e, z, f), c in zip(certs, claimed):
        good, psi = certificate(e, z, f)
        r = math.log(z)
        print(f'eps={e} z={z} f={f}: Psi(f)={float(psi):.6f} <= f: {good}; ln z = {r:.4f} (claimed {c}); '
              f'eps z = {float(e * z):.4f}')
        ok &= good and abs(round(r, 3) - c) < 1.5e-3
    # Corollary 3 at the threshold and just inside
    for e in (Fr(1, 5), Fr(199, 1000), Fr(201, 1000)):
        good, psi = certificate(e, 1 / (2 * e), 5)
        print(f'Corollary 3 certificate (1/(2eps), 5) at eps={e}: Psi(5)={float(psi):.6f}, valid: {good}')
        if e <= Fr(1, 5):
            ok &= good
        else:
            ok &= not good
    # largest certified z near 1/5: scan z on a fine grid and f in a fine grid at eps = 0.21 (claim: none)
    found = None
    for e in (Fr(21, 100), Fr(205, 1000)):
        for zi in range(1001, 4000, 7):
            z = Fr(zi, 1000)
            for fi in range(1, 400):
                f = Fr(fi, 10)
                g, _ = certificate(e, z, f)
                if g:
                    found = (e, z, f); break
            if found: break
        print(f'eps={e}: certificate found on grid z in [1.001, 4), f in (0, 40): {found}')
        found = None
    # Theorem 1 constants
    rho = (Fr(4, 5)) ** 1  # q
    r = 0.8 ** (1 / 3)
    print(f'(4/5)^(1/3) = {r:.6f} (claimed 0.92832)')
    print(f'ln(5/2) = {math.log(2.5):.5f} (claimed 0.9163); ln(1/q) at q=4/5: {math.log(1.25):.4f} (claimed 0.2231)')
    worst = max(math.log(1 + L / 4) + math.log(4 * math.log(2) + 2 * L * L * math.log(1.25)) - 3 * math.log(L) - 2
                for L in range(3, 100000))
    print(f'max over 3<=L<1e5 of ln(1+L/4)+ln(4ln2+2L^2 ln(5/4)) - (3 ln L + 2) = {worst:.4f} (must be <= 0)')
    ok &= worst <= 0
    print(f'delta_1 <= (2/5)^3 (1 + 3/4) = {0.4 ** 3 * 1.75:.4f} (claimed 0.112 <= 1/4)')
    # Theorem 2 threshold for equal densities: 1 - 2 rho^3 + rho^5 = 1/25
    lo, hi = 0.9, 1.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if 1 - 2 * mid ** 3 + mid ** 5 > 1 / 25:
            lo = mid
        else:
            hi = mid
    print(f'equal densities: eps~ = 1/5 at rho = {hi:.6f} (claimed 0.9647)')
    # eps <= eps~ (needed for (0)): eps^2 = 1 - 2q + q^2 <= 1 - 2q + r1^3 r2^2
    # Corollary 7 constant at N = 3, 6, 9
    for N in (3, 6, 9, 12):
        print(f'Corollary 7 at N={N}: (5/2)^N / (8(1+N/4)) = {2.5 ** N / (8 * (1 + N / 4)):.4f}; '
              f'(2/5)^N(1+N/4) = {0.4 ** N * (1 + N / 4):.4f} (needs <= 1/4)')
    # Proposition 6 constant
    x = Fr(1, 8)
    val = 7 * x * (1 - (1 - x) ** 6)
    print(f'Proposition 6: 7 (1/8)(1 - (7/8)^6) = {float(val):.6f} (claimed 0.4823)')
    print('PASS' if ok else 'FAIL')


if __name__ == '__main__' and len(sys.argv) == 1:
    main()


def certificate_range():
    """F-R1: a certificate exists iff eps <= u(1-u)/(1+u^2) for some u in (0,1); max at u = sqrt2 - 1.
    Cross-check by bisection on a float grid of (z, f)."""
    import numpy as np
    g = lambda u: u * (1 - u) / (1 + u * u)
    u0 = math.sqrt(2) - 1
    print(f'analytic: max_u u(1-u)/(1+u^2) = {g(u0):.7f} at u = {u0:.6f}; (sqrt2-1)/2 = {(math.sqrt(2) - 1) / 2:.7f}')

    def ok(e, z, f):
        u = e * z
        if u >= 1:
            return False
        k = u ** 3 / (z * z * (1 - u))
        return k * f < 1 and u / (1 - u) + f / (z * z * (1 - u) ** 2 * (1 - k * f)) <= f

    def exists(e):
        for z in np.linspace(1.0001, 1 / e - 1e-6, 3000):
            for f in np.linspace(0.01, 60, 1500):
                if ok(e, z, f):
                    return True
        return False
    lo, hi = 0.2, 0.21
    for _ in range(14):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if exists(mid) else (lo, mid)
    print(f'grid bisection: last certified eps = {lo:.7f}')
    for e in (0.1, 0.2):
        us = (1 + math.sqrt(1 - 4 * e * (1 + e))) / (2 * (1 + e))
        print(f'best rate at eps={e}: u* = {us:.5f}, ln z* = {math.log(us / e):.4f}')


if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'range':
    certificate_range()
