#!/usr/bin/env python3
"""Small checks behind PROOF.md sections 3 and 4 [measured; tests that could fail].

    python3 checks.py n3      the identity (P w)(x) = 1 - exp(-U'(x)) for w = 1 - prod_B phi_B on the 12-cell torus
                              (2,0),(0,2), blocks = its 4 unit cells, random u_B; Lemma J on random laws; step (1)
    python3 checks.py n2 N    a half-empty state of the torus (N,0),(0,N): l1 distance between its (s,k) frequency
                              vector (14 numbers) and the mean of the next state's, against the same for a full
                              typical state and against the distance to the empty state
"""
import sys
import numpy as np
from kern import torus_graph, dense_kernel, AT, DSTAR, step, ksum


def n3():
    rng = np.random.default_rng(5)
    cells, nb = torus_graph(2, 0, 2)
    A = len(nb); N = 1 << A
    P = dense_kernel(nb)
    xs = np.arange(N)
    bit = np.array([(xs >> i) & 1 for i in range(A)])                     # bit[i][x]
    k = np.array([bit[nb[i]].sum(0) for i in range(A)])
    a = AT[bit, k]                                                        # a[i][x]
    worst = 0.0
    for trial in range(5):
        u = rng.random((4, 8)) * 2.0; u[:, 0] = 0.0                       # u_B(pattern), pattern = 3 bits
        pat = np.array([(xs >> (3 * B)) & 7 for B in range(4)])           # block pattern of x
        U = sum(u[B][pat[B]] for B in range(4))
        w = 1 - np.exp(-U)
        Up = np.zeros(N)
        for B in range(4):
            e = np.zeros(N)
            for y in range(8):
                pr = np.ones(N)
                for c in range(3):
                    ai = a[3 * B + c]
                    pr *= ai if (y >> c) & 1 else 1 - ai
                e += pr * np.exp(-u[B][y])
            Up += -np.log(e)
        worst = max(worst, abs(P @ w - (1 - np.exp(-Up))).max())
        mu = (P @ w)[1:] / w[1:]
        mu = mu[np.isfinite(mu)].min()                                    # best mu with P w >= mu w
        sel = (U - Up >= np.log(2)) & (U > 0)
        if sel.any() and mu < 1:
            assert -np.log(1 - mu) <= U[sel].min() + 1e-9
    print('n3: max |P w - (1 - exp(-U\'))| over 5 random block potentials: %.1e' % worst)
    bad = 0
    for trial in range(20000):
        m = rng.integers(2, 6); umax = rng.random() * 4 + 0.1
        y = np.concatenate([[0.0], rng.random(m - 1) * umax]); p = rng.dirichlet(np.ones(m))
        gap = (p * y).sum() + np.log((p * np.exp(-y)).sum())
        c1 = p[0] * np.exp(-umax) / (2 + umax ** 2)
        bad += gap < c1 * (p * y).sum() ** 2 - 1e-12
    print('n3: Lemma J violated in %d of 20000 random laws' % bad)


def freq(x):
    k = ksum(x)
    idx = (x.astype(int) * 7 + k).reshape(x.shape[0], -1)
    return np.stack([np.bincount(r, minlength=14) for r in idx]) / idx.shape[1]


def n2(N):
    rng = np.random.default_rng(3)
    reps = 200
    z = (rng.random((1, N, N, 3)) < 0.5).astype(np.uint8)
    for _ in range(80):
        z = step(z, rng)
    y = z.copy(); y[:, N // 2:] = 0
    e0 = np.zeros(14); e0[0] = 1
    for name, s in (('typical', z), ('half-empty', y)):
        f0 = freq(s)[0]
        f1 = freq(step(np.repeat(s, reps, axis=0), rng)).mean(0)
        print('n2: N %3d %-10s |nu - E nu(next)|_1 = %.4f   |nu - e_0|_1 = %.4f   sum_i a_i / A = %.4f'
              % (N, name, abs(f0 - f1).sum(), abs(f0 - e0).sum(), AT[s, ksum(s)].mean()))


if __name__ == '__main__':
    if sys.argv[1] == 'n3':
        n3()
    else:
        n2(int(sys.argv[2]))
