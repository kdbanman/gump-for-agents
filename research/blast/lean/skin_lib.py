#!/usr/bin/env python3
"""Skins: d real layers of gump's own rule over cells that are fresh independent coins every generation.

A Python mirror of `Gump.Skin` (`mathlib/GumpMath/SkinDef.lean`), used only to find certificates and to compute
the floating-point numbers the Lean theorems are compared with. Nothing here is trusted by Lean: the kernel
checks every table against the definition (`Skin.Data.tabOK`), which is `Gump.step` on the configuration of
the real cells and the coins.

  wrapped(H, K, D, d)   (`Skin.ofTorus`) the skin under the wrapped face with period lattice (H,K),(0,D): real cells are the
                        layers x+y+z = 1, -1, ..., 3-2d (3HD cells each), coins the next two layers
  hull(R, d)            (`Skin.ofHull`) the skin under the face x+y+z = R of the octahedron |x|+|y|+|z| <= R: real cells the
                        cells of the hull with R-2(d-1) <= x+y+z <= R, coins those with x+y+z = R-2d, R-2d-2
A state is a bit mask over the real cells in order; a coin pattern a bit mask over the coin cells in order.
"""
import itertools
import numpy as np

# Gump.offsets of Gump/Basic.lean, in its order
OFF = {
    0: [(0, 2, 2), (0, 2, -2), (0, -2, 2), (0, -2, -2), (1, 1, 0), (1, -1, 0), (-1, 1, 0), (-1, -1, 0),
        (1, 0, 1), (1, 0, -1), (-1, 0, 1), (-1, 0, -1)],
    1: [(2, 0, 2), (2, 0, -2), (-2, 0, 2), (-2, 0, -2), (1, 1, 0), (-1, 1, 0), (1, -1, 0), (-1, -1, 0),
        (0, 1, 1), (0, 1, -1), (0, -1, 1), (0, -1, -1)],
    2: [(2, 2, 0), (2, -2, 0), (-2, 2, 0), (-2, -2, 0), (1, 0, 1), (-1, 0, 1), (1, 0, -1), (-1, 0, -1),
        (0, 1, 1), (0, -1, 1), (0, 1, -1), (0, -1, -1)]}


def axis(p):
    return 0 if p[0] % 2 else (1 if p[1] % 2 else 2)


def is_cell(p):
    return (p[0] % 2) + (p[1] % 2) + (p[2] % 2) == 1


def nbrs(p):
    return [(p[0] + o[0], p[1] + o[1], p[2] + o[2]) for o in OFF[axis(p)]]


def rule(s, n):
    return (3 <= n <= 5) if s else (n in (4, 5))


def ab_cell(o, a, b):
    """Gump.Dice.abCell: the cell of orientation o at (a, b) in the layer x+y+z = 1."""
    if o == 0:
        return (1 + 2 * a + 2 * b, -2 * a, -2 * b)
    if o == 1:
        return (2 * a + 2 * b, 1 - 2 * a, -2 * b)
    return (2 * a + 2 * b, -2 * a, 1 - 2 * b)


def coord_a(p):
    return -((p[1] - (1 if axis(p) == 1 else 0)) // 2)


def coord_b(p):
    return -((p[2] - (1 if axis(p) == 2 else 0)) // 2)


def wrapped(H, K, D, d):
    """real cells, coin cells, red: mirror of `Gump.Skin.ofTorus H K D d`."""
    def layer(j):
        return [(p[0] - 2 * j, p[1], p[2]) for a in range(H) for b in range(D) for o in range(3)
                for p in [ab_cell(o, a, b)]]

    def red(q):
        j = (1 - (q[0] + q[1] + q[2])) // 2          # Lean: Int division of an even number
        p = (q[0] + 2 * j, q[1], q[2])
        a, b = coord_a(p), coord_b(p)
        r = ab_cell(axis(p), a % H, (b - (a // H) * K) % D)
        return (r[0] - 2 * j, r[1], r[2])
    real = [p for j in range(d) for p in layer(j)]
    coin = [p for j in (d, d + 1) for p in layer(j)]
    return real, coin, red


def hull(R, d):
    """mirror of `Gump.Skin.ofHull R d`: layer by layer from the face down, each layer in the order x, then y,
    then z (each from -R to R)."""
    rng = range(-R, R + 1)
    oct_cells = [(x, y, z) for x in rng for y in rng for z in rng
                 if is_cell((x, y, z)) and abs(x) + abs(y) + abs(z) <= R]

    def layer(j):
        return [p for p in oct_cells if p[0] + p[1] + p[2] == R - 2 * j]
    real = [p for j in range(d) for p in layer(j)]
    coin = layer(d) + layer(d + 1)
    return real, coin, (lambda q: q)


def tables(real, coin, red):
    """for each real cell: the indices of its neighbours among the real cells and among the coin cells (with
    multiplicity, in the order of Gump.nbrs): mirror of `Skin.nbR`, `Skin.nbC`."""
    ir = {p: i for i, p in enumerate(real)}
    ic = {p: i for i, p in enumerate(coin)}
    assert len(ir) == len(real) and len(ic) == len(coin) and not (set(ir) & set(ic))
    nbR, nbC = [], []
    for p in real:
        assert is_cell(p) and red(p) == p
        qs = [red(q) for q in nbrs(p)]
        nbR.append([ir[q] for q in qs if q in ir])
        nbC.append([ic[q] for q in qs if q in ic])
    return nbR, nbC


def used_coins(nbC, M):
    used = sorted({j for l in nbC for j in l})
    return used


def next_states(nbR, nbC, M):
    """nxt[x, w] = next state from state x under coin pattern w (numpy, all pairs)."""
    A = len(nbR)
    X = np.arange(1 << A, dtype=np.int64)[:, None]
    W = np.arange(1 << M, dtype=np.int64)[None, :]
    out = np.zeros((1 << A, 1 << M), dtype=np.int64)
    for i in range(A):
        n = np.zeros((1 << A, 1 << M), dtype=np.int64)
        for j in nbR[i]:
            n = n + ((X >> j) & 1)
        for j in nbC[i]:
            n = n + ((W >> j) & 1)
        s = (X >> i) & 1
        alive = np.where(s == 1, (n >= 3) & (n <= 5), (n == 4) | (n == 5))
        out |= alive.astype(np.int64) << i
    return out


def weights(M, num, den):
    """integer weights num^heads (den-num)^tails of the coin patterns (all coins of bias num/den)."""
    pc = np.array([bin(w).count('1') for w in range(1 << M)])
    return [num ** int(k) * (den - num) ** int(M - k) for k in pc]


def kernel_float(nxt, wts, den_total):
    n = nxt.shape[0]
    P = np.zeros((n, n))
    w = np.array(wts, dtype=float) / float(den_total)
    for k in range(nxt.shape[1]):
        np.add.at(P, (np.arange(n), nxt[:, k]), w[k])
    return P


def reach_empty(nxt):
    """the least number of steps to the empty state from each state along coin patterns (-1: never)."""
    n = nxt.shape[0]
    dist = np.full(n, -1)
    dist[0] = 0
    t = 0
    while True:
        t += 1
        ok = (dist[nxt] >= 0).any(axis=1) & (dist < 0)
        if not ok.any():
            break
        dist[ok] = t
    return dist
