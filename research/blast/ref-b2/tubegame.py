#!/usr/bin/env python3
"""ref-b2: b2tube PROOF.md Proposition L recomputed with independent code.

The tube (1,1),(0,L) of the {111} layer x + y + z = 1: cells (o, a, b) = base_o + a(2,-2,0) + b(2,0,-2) with
base_X = (1,0,0), base_Y = (0,1,0), base_Z = (0,0,1); the period (1,1) identifies (a, b) ~ (a+1, b+1), so the unit
of a cell is u = b - a. In-layer neighbours from reference/oracle.py's offsets (sum zero).

  tubegame.py nb           prints the neighbour lists N(X_u), N(Y_u), N(Z_u) as (orientation, unit offset)
  tubegame.py game tmax    the R-game on 4 units (12 cells), f = 1[x empty], adversary on the cells outside R with a
                           neighbour in R; prints V_t(x_X) (x_X = the four X cells alive) for t <= tmax, floats
"""
import sys, os, itertools
from fractions import Fraction as Fr
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'reference'))
import oracle  # noqa: E402

BASE = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
NAMES = 'XYZ'


def cell(o, a, b):
    return tuple(BASE[o][i] + a * (2, -2, 0)[i] + b * (2, 0, -2)[i] for i in range(3))


def ident(p):
    o = [i for i in range(3) if p[i] % 2].pop()
    a = -(p[1] - BASE[o][1]) // 2
    b = -(p[2] - BASE[o][2]) // 2
    assert cell(o, a, b) == tuple(p)
    return o, a, b


def nblist():
    out = {}
    for o in range(3):
        p = cell(o, 0, 0)
        lst = []
        for off in oracle.offsets(o):
            if sum(off) == 0:
                q = tuple(p[i] + off[i] for i in range(3))
                o2, a2, b2 = ident(q)
                lst.append((o2, b2 - a2))
        out[o] = sorted(lst)
    return out


def rates():
    r1, r2 = Fr(11, 25), Fr(21, 50)
    p = [(1 - r1) ** 2 * (1 - r2), 2 * r1 * (1 - r1) * (1 - r2) + (1 - r1) ** 2 * r2,
         r1 ** 2 * (1 - r2) + 2 * r1 * (1 - r1) * r2, r1 ** 2 * r2]
    a = [[sum(p[b] for b in range(4) if k + b in ((4, 5) if s == 0 else (3, 4, 5))) for k in range(7)] for s in (0, 1)]
    return a


def game(tmax, units=4, terminal='empty'):
    nb = nblist()
    a = rates()
    af = np.array([[float(v) for v in row] for row in a])
    cells = [(o, u) for u in range(units) for o in range(3)]          # index = 3u + o
    idx = {c: i for i, c in enumerate(cells)}
    # boundary cells: outside R with a neighbour in R
    bd = sorted({(o2, u + du) for (o, u) in cells for (o2, du) in nb[o] if not 0 <= u + du < units})
    left = [c for c in bd if c[1] < 0]
    right = [c for c in bd if c[1] >= units]
    # cells of R seeing the left boundary / the right boundary
    seesL = sorted({idx[c] for c in cells for (o2, du) in nb[c[0]] if (o2, c[1] + du) in left})
    seesR = sorted({idx[c] for c in cells for (o2, du) in nb[c[0]] if (o2, c[1] + du) in right})
    assert not set(seesL) & set(seesR)
    Lc = [i for i in range(len(cells)) if i < len(cells) // 2]
    Rc = [i for i in range(len(cells)) if i >= len(cells) // 2]
    assert set(seesL) <= set(Lc) and set(seesR) <= set(Rc)
    print(f'R = {units} units ({len(cells)} cells); boundary {len(left)} + {len(right)} cells: left {left} right {right}')
    nR = len(cells)
    N = 1 << nR
    xs = np.arange(N)
    xb = (xs[:, None] >> np.arange(nR)[None, :]) & 1
    zl = np.arange(1 << len(left)); zr = np.arange(1 << len(right))
    zlb = (zl[:, None] >> np.arange(len(left))[None, :]) & 1
    zrb = (zr[:, None] >> np.arange(len(right))[None, :]) & 1
    # neighbour count of each R cell: from R (depends on x) + from boundary (depends on z)
    kR = np.zeros((N, nR), int)
    kL = np.zeros((len(zl), nR), int)
    kRt = np.zeros((len(zr), nR), int)
    for i, (o, u) in enumerate(cells):
        for (o2, du) in nb[o]:
            c = (o2, u + du)
            if c in idx:
                kR[:, i] += xb[:, idx[c]]
            elif c in left:
                kL[:, i] += zlb[:, left.index(c)]
            else:
                kRt[:, i] += zrb[:, right.index(c)]
    # alive probabilities: half 1 (cells 0..5) depends on (x, zl); half 2 (cells 6..11) on (x, zr)
    h = nR // 2
    k1 = kR[:, None, :h] + kL[None, :, :h]                 # N x |zl| x h
    k2 = kR[:, None, h:] + kRt[None, :, h:]
    p1 = af[xb[:, None, :h], k1]
    p2 = af[xb[:, None, h:], k2]
    ys = np.arange(1 << h)
    yb = (ys[:, None] >> np.arange(h)[None, :]) & 1        # 64 x h
    # product laws: P1[x, zl, y1] = prod_i p^y (1-p)^(1-y)
    P1 = np.prod(np.where(yb[None, None, :, :] == 1, p1[:, :, None, :], 1 - p1[:, :, None, :]), axis=3)
    P2 = np.prod(np.where(yb[None, None, :, :] == 1, p2[:, :, None, :], 1 - p2[:, :, None, :]), axis=3)
    V = np.zeros(N); V[0] = 1.0                            # f = 1[x empty]; state index y = y1 + 64 y2
    if terminal == 'halfempty':                            # f_0 = 1[some half empty] (b2tube PROOF2.md Lemma M (d))
        V = (((xs & ((1 << h) - 1)) == 0) | ((xs >> h) == 0)).astype(float)
    xX = sum(1 << idx[(0, u)] for u in range(units))
    out = []
    for t in range(1, tmax + 1):
        Vm = V.reshape(1 << h, 1 << h).T                   # Vm[y1, y2] = V[y1 + 64 y2]
        Vm = V.reshape(1 << h, 1 << h)                     # row = y2, col = y1
        newV = np.empty(N)
        for c0 in range(0, N, 256):
            A = P1[c0:c0 + 256]                            # b x zl x y1
            B = P2[c0:c0 + 256]                            # b x zr x y2
            M = np.einsum('bzy,wy->bzw', A, Vm)            # b x zl x y2
            E = np.einsum('bzw,bvw->bzv', M, B)            # b x zl x zr
            newV[c0:c0 + 256] = E.reshape(E.shape[0], -1).max(1)
        V = newV
        out.append(V[xX])
        if terminal == 'halfempty':
            Vm2 = V.reshape(1 << h, 1 << h)                # [y2, y1]
            m0 = np.maximum(Vm2.max(axis=0), Vm2.max(axis=1))   # half-state hh: max over the other half, both sides
            print(f'T={t:2d}  nec = min over non-empty half-states of m_0 = {m0[1:].min():.4f}', flush=True)
            continue
        print(f't={t:2d}  V_t(x_X) = {V[xX]:.7f}   min over non-empty starts {V[1:].min():.6f}', flush=True)
    return out


if __name__ == '__main__':
    if sys.argv[1] == 'nb':
        nb = nblist()
        for o in range(3):
            print(f'N({NAMES[o]}_u) = ' + ', '.join(f'{NAMES[o2]}_(u{du:+d})' for (o2, du) in nb[o]))
    elif sys.argv[1] == 'nec':
        game(int(sys.argv[2]), terminal='halfempty')
    else:
        game(int(sys.argv[2]))
