#!/usr/bin/env python3
"""The one-layer dice surrogate on a wrapped face: exact kernel table, graph, numpy stepper, checks.

Cells are (o, a, b): orientation o in {0,1,2} = X, Y, Z over the unit cell (a, b) of the torus
Z^2/<(H,K),(0,D)> (the convention of research/blast/rigour/geom.py: p = base_o + a E1 + b E2).
In-layer neighbours (derived from the 12 offsets; checked against geom.torus by `check`):
    X(a,b): X(a-1,b+1) X(a+1,b-1) Y(a,b) Y(a+1,b) Z(a,b) Z(a,b+1)
    Y(a,b): Y(a,b+1)   Y(a,b-1)   X(a,b) X(a-1,b) Z(a,b) Z(a-1,b+1)
    Z(a,b): Z(a+1,b)   Z(a-1,b)   X(a,b) X(a,b-1) Y(a,b) Y(a+1,b-1)
Kernel: given x, cell i is alive next with probability a(x_i, k_i), independently over cells;
a(s,k) = P(rule B45/S345 fires on k + b), b = Bin(2, 11/25) + Bin(1, 21/50).

    python3 kern.py table          exact a(s,k) as fractions and decimals
    python3 kern.py check          graph against rigour/geom.py; stepper's k against the graph; negative control;
                                   dense kernel against rigour/dense.py on two small tori
"""
import sys, os, itertools
from fractions import Fraction as Fr
import numpy as np

R1, R2 = Fr(11, 25), Fr(21, 50)


def a_exact(r1=R1, r2=R2):
    """a[s][k], k = 0..6, exact."""
    pb = [Fr(0)] * 4
    for c in itertools.product((0, 1), repeat=3):
        w = Fr(1)
        for t, ci in enumerate(c):
            r = r1 if t < 2 else r2
            w *= r if ci else 1 - r
        pb[sum(c)] += w
    a = [[Fr(0)] * 7 for _ in range(2)]
    for k in range(7):
        for b in range(4):
            n = k + b
            if n in (4, 5):
                a[0][k] += pb[b]
            if n in (3, 4, 5):
                a[1][k] += pb[b]
    return a


AEX = a_exact()
AT = np.array([[float(v) for v in row] for row in AEX])
DSTAR = min(1 - v for row in AEX for v in row)          # smallest death probability of a cell = rho1^2 rho2

# neighbour offsets (o', da, db) of a cell of orientation o
NB = [
    [(0, -1, 1), (0, 1, -1), (1, 0, 0), (1, 1, 0), (2, 0, 0), (2, 0, 1)],
    [(1, 0, 1), (1, 0, -1), (0, 0, 0), (0, -1, 0), (2, 0, 0), (2, -1, 1)],
    [(2, 1, 0), (2, -1, 0), (0, 0, 0), (0, 0, -1), (1, 0, 0), (1, 1, -1)],
]


def torus_graph(H, K, D):
    """cells in geom.py's order: for a in range(H) for b in range(D) for o in range(3); neighbour lists."""
    def red(o, a, b):
        q, a2 = divmod(a, H)
        return (o, a2, (b - q * K) % D)
    cells = [(o, a, b) for a in range(H) for b in range(D) for o in range(3)]
    ix = {c: i for i, c in enumerate(cells)}
    nb = [[ix[red(o2, a + da, b + db)] for (o2, da, db) in NB[o]] for (o, a, b) in cells]
    return cells, nb


def ksum(x):
    """x: uint8 array (..., H, D, 3) on the untwisted torus (H,0),(0,D); returns the neighbour counts."""
    X, Y, Z = x[..., 0], x[..., 1], x[..., 2]
    r = lambda v, da, db: np.roll(np.roll(v, -da, axis=-2), -db, axis=-1)      # value at (a+da, b+db)
    k = np.empty(x.shape, dtype=np.uint8)
    k[..., 0] = r(X, -1, 1) + r(X, 1, -1) + Y + r(Y, 1, 0) + Z + r(Z, 0, 1)
    k[..., 1] = r(Y, 0, 1) + r(Y, 0, -1) + X + r(X, -1, 0) + Z + r(Z, -1, 1)
    k[..., 2] = r(Z, 1, 0) + r(Z, -1, 0) + X + r(X, 0, -1) + Y + r(Y, 1, -1)
    return k


def step(x, rng):
    return (rng.random(x.shape) < AT[x, ksum(x)]).astype(np.uint8)


def dense_kernel(nb):
    """exact-table float kernel P[x, y] on 2^A states (bit i = cell i), A <= 12."""
    A = len(nb); N = 1 << A
    xs = np.arange(N)
    bit = [(xs >> i) & 1 for i in range(A)]
    P = np.ones((N, N))
    for i in range(A):
        k = sum(bit[j] for j in nb[i])
        a = AT[bit[i], k]
        P *= np.where(bit[i][None, :] == 1, a[:, None], 1 - a[:, None])
    return P


def check():
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.join(here, '..', 'rigour'))
    import geom, dense
    ok = True
    for (H, K, D) in [(1, 0, 3), (1, 1, 3), (2, 0, 2), (3, 0, 3), (4, 1, 5), (5, 2, 7), (1, 4, 21), (6, 0, 6)]:
        nb_ref, _ = geom.torus(H, K, D)
        _, nb = torus_graph(H, K, D)
        same = all(sorted(u) == sorted(v) for u, v in zip(nb, nb_ref))
        ok &= same
        print('graph (%d,%d),(0,%d): %d cells, neighbour multisets equal to geom.torus: %s' % (H, K, D, 3 * H * D, same))
    rng = np.random.default_rng(1)
    for (H, D) in [(3, 3), (4, 7), (6, 6)]:
        cells, nb = torus_graph(H, 0, D)
        x = (rng.random((50, H, D, 3)) < 0.5).astype(np.uint8)
        flat = x.reshape(50, -1)                       # index = (a*D + b)*3 + o = geom order
        kref = flat[:, np.array(nb)].sum(2)
        same = np.array_equal(ksum(x).reshape(50, -1), kref)
        nb2 = [list(l) for l in nb]; nb2[0][0], nb2[0][2] = nb2[0][2], (nb2[0][0] + 3) % len(nb)   # one wrong neighbour
        kneg = flat[:, np.array(nb2)].sum(2)
        neg = not np.array_equal(ksum(x).reshape(50, -1), kneg)
        ok &= same and neg
        print('stepper counts on (%d,0),(0,%d): equal to graph %s; negative control (one wrong neighbour) differs %s' % (H, D, same, neg))
    for (H, K, D) in [(1, 1, 3), (2, 0, 2)]:
        nb_ref, m = geom.torus(H, K, D)
        P_ref = dense.kernel(len(nb_ref), nb_ref, m, 0.44, 0.42)
        P = dense_kernel(torus_graph(H, K, D)[1])
        err = abs(P - P_ref).max()
        Q = P[1:, 1:]; v = np.ones(Q.shape[0]) / Q.shape[0]
        for _ in range(3000):
            w = v @ Q; z = w.sum(); v = w / z
        ok &= err < 1e-13
        print('dense kernel (%d,%d),(0,%d): max |P - rigour dense.py| = %.1e; ln tau = %.10f' % (H, K, D, err, -np.log(1 - z)))
    print('ALL OK' if ok else 'FAILED')


if __name__ == '__main__':
    if sys.argv[1] == 'table':
        for s in (1, 0):
            print('a(%d,k), k=0..6: ' % s + '  '.join('%s' % v for v in AEX[s]))
            print('            ' + '  '.join('%.6f' % float(v) for v in AEX[s]))
        print('d* = min(1-a) = %s = %.6f, -ln d* = %.6f' % (DSTAR, float(DSTAR), -np.log(float(DSTAR))))
    else:
        check()
