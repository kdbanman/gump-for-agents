#!/usr/bin/env python3
"""ref-b2: b2free PROOF.md Proposition 6 (the one-step certified comparison on a face with six neighbours).

  prop6.py table          a(s,k) for gump's rule over b ~ Bin(2,r1)+Bin(1,r2) on a grid of densities: checks
                          alpha_- <= min(P(b=0), P(b=3)) <= 1/8, alpha_+ = 1 - min(P(b=0), P(b=3)) >= 7/8 and
                          7 alpha_- (1 - alpha_+^6) <= 0.48231
  prop6.py sim r1 r2 n T  the dice surrogate on a 6-regular graph (triangular-lattice torus n x n, six distinct
                          neighbours) realised with uniforms U; zeta as defined in Prop. 6 from zeta_0 = X_0;
                          checks zeta_t subset of X_t at every step; prints mean |zeta_t| against 7|zeta_0| 0.4823^(t-1)
"""
import sys
import numpy as np


def bdist(r1, r2):
    return np.array([(1 - r1) ** 2 * (1 - r2), 2 * r1 * (1 - r1) * (1 - r2) + (1 - r1) ** 2 * r2,
                     r1 ** 2 * (1 - r2) + 2 * r1 * (1 - r1) * r2, r1 ** 2 * r2])


def atab(r1, r2):
    p = bdist(r1, r2)
    a = np.zeros((2, 7))
    for s in (0, 1):
        for k in range(7):
            ok = (4, 5) if s == 0 else (3, 4, 5)
            a[s, k] = sum(p[b] for b in range(4) if k + b in ok)
    return a, p


def table():
    worst = 0
    bad = 0
    for r1 in np.linspace(0.01, 0.99, 99):
        for r2 in np.linspace(0.01, 0.99, 99):
            a, p = atab(r1, r2)
            am = min(a[s, k] for s in (0, 1) for k in range(6) if (s, k) != (0, 0))
            ap = a.max()
            m = min(p[0], p[3])
            if not (am <= m + 1e-15 and m <= 1 / 8 + 1e-15 and abs(ap - (1 - m)) < 1e-12):
                bad += 1
            v = 7 * am * (1 - ap ** 6)
            worst = max(worst, v)
    print(f'grid 99 x 99 of (r1, r2): violations of the alpha claims {bad}; max 7 a_- (1 - a_+^6) = {worst:.5f} '
          f'(bound 0.48231)')
    a, p = atab(0.44, 0.42)
    am = min(a[s, k] for s in (0, 1) for k in range(6) if (s, k) != (0, 0))
    print(f'at (0.44, 0.42): alpha_- = {am:.4f}, alpha_+ = {a.max():.4f}, 7 a_-(1 - a_+^6) = '
          f'{7 * am * (1 - a.max() ** 6):.4f}')
    print('PASS' if bad == 0 and worst <= 0.48231 else 'FAIL')


def sim(r1, r2, n, T, reps=200, seed=3):
    rng = np.random.default_rng(seed)
    N = n * n
    idx = lambda i, j: (i % n) * n + (j % n)
    nb = np.array([[idx(i + di, j + dj) for (di, dj) in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-1, 1))]
                   for i in range(n) for j in range(n)])
    assert all(len(set(r)) == 6 for r in nb)
    a, p = atab(r1, r2)
    am = min(a[s, k] for s in (0, 1) for k in range(6) if (s, k) != (0, 0))
    ap = a.max()
    sizes = np.zeros(T + 1)
    viol = 0
    for r in range(reps):
        X = (rng.random(N) < 0.5).astype(int)
        Z = X.astype(bool).copy()
        sizes[0] += Z.sum()
        Uprev = None
        for t in range(1, T + 1):
            k = X[nb].sum(1)
            U = rng.random(N)
            Xn = (U <= a[X, k]).astype(int)
            if t == 1:
                deadnb = (X[nb] == 0).any(1)
            else:
                deadnb = (Uprev[nb] > ap).any(1)
            closed = Z | Z[nb].any(1)
            Zn = (U <= am) & deadnb & closed
            viol += int((Zn & (Xn == 0)).sum())
            X, Z, Uprev = Xn, Zn, U
            sizes[t] += Z.sum()
    sizes /= reps
    print(f'sim r=({r1},{r2}) {n}x{n} torus, {reps} runs: zeta_t not in X_t: {viol} cells')
    for t in range(T + 1):
        b = 7 * sizes[0] * 0.48231 ** (t - 1) if t >= 1 else sizes[0]
        print(f'  t={t:2d}: mean |zeta_t| = {sizes[t]:9.3f}   bound {b:9.3f}')
    print('PASS' if viol == 0 and all(sizes[t] <= 7 * sizes[0] * 0.48231 ** (t - 1) for t in range(1, T + 1)) else 'FAIL')


if __name__ == '__main__':
    if sys.argv[1] == 'table':
        table()
    else:
        sim(float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
