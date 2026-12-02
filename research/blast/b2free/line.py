#!/usr/bin/env python3
"""blast/b2free: the line face.  Gump's rule B45/S345 on a ring of L cells of one orientation along a line of a
{111} layer, the three cells beneath each cell replaced by fresh independent coins every generation.

  line.py geom L            geometry from reference/oracle.py's offsets: two in-layer neighbours on the line, three
                            cells beneath, no coin shared by two cells of the line (so shared coins = private dice)
  line.py validate L N      N random one-generation comparisons of the closed formula
                                alive next  <=>  x[j-1] + x[j] + x[j+1] + b[j] >= 4
                            with reference/oracle.py's step() on the legacy torus H = 2L (line + coins alive, all else
                            dead), and a negative control (one neighbour swapped must fail)
  line.py tau r1 r2 Lmin Lmax   exact ln tau = -ln(1 - lambda_1) of the killed chain (dense kernel, floats)
"""
import sys, os, random, itertools
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'reference'))
import oracle  # noqa: E402

DIR = (0, 2, -2)          # the line: cells p_j = (1, 2j, -2j), normal axis x, layer x + y + z = 1


def cell(j):
    return (1, 2 * j, -2 * j)


def geometry(L):
    """in-layer neighbours and cells beneath, read off oracle.offsets; returns (coin cells per j, report)"""
    offs = oracle.offsets(0)
    assert len(offs) == 12
    inlayer = [o for o in offs if sum(o) == 0]
    d1 = [o for o in offs if sum(o) == -2]
    d2 = [o for o in offs if sum(o) == -4]
    above = [o for o in offs if sum(o) > 0]
    assert (len(inlayer), len(d1), len(d2), len(above)) == (6, 2, 1, 3)
    on_line = [o for o in inlayer if o in (DIR, tuple(-c for c in DIR))]
    off_line = [o for o in inlayer if o not in on_line]
    assert len(on_line) == 2 and len(off_line) == 4
    for o in off_line:      # the four other in-layer neighbours are cells of the other two orientations
        q = tuple(a + b for a, b in zip(cell(0), o))
        assert [c % 2 for c in q].index(1) != 0
    H = 2 * L
    red = lambda p: tuple(c % H for c in p)
    line = [red(cell(j)) for j in range(L)]
    assert len(set(line)) == L
    coins = []
    for j in range(L):
        coins.append([red(tuple(a + b for a, b in zip(cell(j), o))) for o in d1 + d2])
    allc = [c for cs in coins for c in cs]
    assert len(set(allc)) == 3 * L, "a coin cell is shared"
    assert not set(allc) & set(line)
    # every neighbour of a line cell on the torus is: a line cell, one of its own three coins, or a cell held dead
    for j in range(L):
        nb = [red(tuple(a + b for a, b in zip(cell(j), o))) for o in offs]
        assert len(set(nb)) == 12
        assert sorted(q for q in nb if q in set(line)) == sorted([line[(j - 1) % L], line[(j + 1) % L]])
        assert sorted(q for q in nb if q in set(allc)) == sorted(coins[j])
    return line, coins, dict(inlayer=inlayer, on_line=on_line, depth1=d1, depth2=d2)


def formula(x, b):
    L = len(x)
    return [1 if x[(j - 1) % L] + x[j] + x[(j + 1) % L] + b[j] >= 4 else 0 for j in range(L)]


def validate(L, N, seed=1):
    line, coins, _ = geometry(L)
    H = 2 * L
    m = oracle.masks(H)
    rng = random.Random(seed)
    bad = badneg = 0
    for it in range(N):
        dens = rng.choice([0.2, 0.5, 0.8, 0.95])
        x = [1 if rng.random() < dens else 0 for _ in range(L)]
        c = [[1 if rng.random() < rng.choice([0.3, 0.6, 0.9]) else 0 for _ in range(3)] for _ in range(L)]
        h = np.zeros((H, H, H), np.int8)
        for j in range(L):
            h[line[j]] = x[j]
            for q, v in zip(coins[j], c[j]):
                h[q] = v
        new = oracle.step(h, m)
        y_or = [int(new[line[j]]) for j in range(L)]
        y_f = formula(x, [sum(cj) for cj in c])
        bad += (y_or != y_f)
        # negative control: count the cell two steps along the line instead of the right-hand neighbour
        y_neg = [1 if x[(j - 1) % L] + x[j] + x[(j + 2) % L] + sum(c[j]) >= 4 else 0 for j in range(L)]
        badneg += (y_or != y_neg)
    return bad, badneg


def coin_law(r1, r2):
    P = [0.0] * 4
    for c1 in range(3):
        for c2 in range(2):
            P[c1 + c2] += [1, 2, 1][c1] * r1 ** c1 * (1 - r1) ** (2 - c1) * (r2 if c2 else 1 - r2)
    return P


def alive_prob(P):
    """a[s] = P(b >= 4 - s), s = number of live cells among the cell and its two neighbours"""
    return [sum(P[b] for b in range(4) if s + b >= 4) for s in range(4)]


def kernel(L, a):
    """dense one-step kernel on {0,1}^L (state = bit mask, bit j = cell j); a[s] as in alive_prob"""
    N = 1 << L
    xs = np.arange(N)
    bits = np.array([(xs >> j) & 1 for j in range(L)])           # L x N
    s = bits + np.roll(bits, 1, axis=0) + np.roll(bits, -1, axis=0)
    A = np.asarray(a)[s]                                          # L x N alive probabilities
    P = np.ones((N, 1))
    for j in range(L - 1, -1, -1):                                # build y with bit j the j-th binary digit
        P = np.concatenate([P * (1 - A[j])[:, None], P * A[j][:, None]], axis=1) if j == L - 1 else \
            np.concatenate([P * (1 - A[j])[:, None], P * A[j][:, None]], axis=1).reshape(N, -1)
    # the concatenation order above makes the LAST processed bit (j = 0) the most significant block; re-index
    idx = np.zeros(N, dtype=np.int64)
    for y in range(N):
        k = 0
        for j in range(L):                                        # digit order: j = 0 outermost ... j = L-1 innermost
            k = (k << 1) | ((y >> j) & 1)
        idx[y] = k
    return P[:, idx]


def lntau(L, a, tol=1e-13, itmax=200000):
    """ln tau = -ln h, h = sum_x mu(x) P(x, empty) for the quasi-stationary law mu (power iteration on the killed
    kernel; h is computed from mu, so it keeps its relative accuracy when 1 - lambda is far below 1e-16)"""
    P = kernel(L, a)
    Q = P[1:, 1:]
    d = P[1:, 0]
    v = np.ones(Q.shape[0]) / Q.shape[0]
    for it in range(itmax):
        w = v @ Q
        w /= w.sum()
        err = np.abs(w - v).sum()
        v = w
        if err < tol and it > 50:
            break
    h = float(v @ d)
    return -np.log(h), h, it


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'geom':
        L = int(sys.argv[2])
        line, coins, rep = geometry(L)
        print('ring of', L, 'cells; in-layer neighbours on the line:', rep['on_line'])
        print('cells beneath: one layer in', rep['depth1'], ' two layers in', rep['depth2'])
        print('coin cells:', 3 * L, 'distinct, none shared, none on the line: OK')
    elif cmd == 'validate':
        L, N = int(sys.argv[2]), int(sys.argv[3])
        bad, badneg = validate(L, N)
        print(f'L={L} N={N}: formula vs oracle.step mismatches = {bad}; negative control mismatches = {badneg}')
        assert bad == 0 and badneg > 0
        print('PASS')
    elif cmd == 'tau':
        r1, r2, L0, L1 = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
        a = alive_prob(coin_law(r1, r2))
        prev = None
        for L in range(L0, L1 + 1):
            lt, h, it = lntau(L, a)
            print(f'rho1={r1} rho2={r2} L={L} ln_tau={lt:.6f} step={(lt - prev) if prev is not None else float("nan"):.4f} iters={it}')
            prev = lt


# ---------------------------------------------------------------------------------------------------------------
# The kagome row: cells p_m = (1 + m, -m, 0), m in Z_L (L even): X cells (m even) and Y cells (m odd) alternate,
# consecutive cells are nearest (edge-sharing, perpendicular) neighbours.  Over gump's real cells beneath, the X
# cell p_m and the Y cell p_{m-1} (m even) are two faces of one cube and share one cell one layer in.

def row_cell(m):
    return (1 + m, -m, 0)


def row_geometry(L):
    assert L % 2 == 0 and L >= 4
    H = L
    red = lambda p: tuple(c % H for c in p)
    row = [red(row_cell(m)) for m in range(L)]
    assert len(set(row)) == L
    coins = []
    for m in range(L):
        ax = [c % 2 for c in row_cell(m)].index(1)
        assert ax == (0 if m % 2 == 0 else 1)
        offs = oracle.offsets(ax)
        d1 = [o for o in offs if sum(o) == -2]; d2 = [o for o in offs if sum(o) == -4]
        assert len(d1) == 2 and len(d2) == 1
        coins.append([red(tuple(a + b for a, b in zip(row_cell(m), o))) for o in d1 + d2])
        nb = [red(tuple(a + b for a, b in zip(row_cell(m), o))) for o in offs]
        assert len(set(nb)) == 12
        assert sorted(q for q in nb if q in set(row)) == sorted([row[(m - 1) % L], row[(m + 1) % L]])
    owners = {}
    for m in range(L):
        for c in coins[m]:
            owners.setdefault(c, []).append(m)
    assert not set(owners) & set(row)
    shared = sorted(tuple(v) for v in owners.values() if len(v) > 1)
    # exactly the pairs (m - 1, m), m even, share exactly one cell (one layer in); nothing else is shared
    assert shared == sorted(tuple(sorted(((m - 1) % L, m))) for m in range(0, L, 2)), shared
    for c, v in owners.items():
        if len(v) > 1:
            assert all(coins[m].index(c) < 2 for m in v)        # the shared cell is one layer in for both
    for m in range(L):
        nbs = set(red(tuple(a + b for a, b in zip(row_cell(m), o)))
                  for o in oracle.offsets(0 if m % 2 == 0 else 1))
        assert sorted(q for q in nbs if q in owners) == sorted(coins[m])
    return row, coins, shared


def row_validate(L, N, seed=2):
    row, coins, shared = row_geometry(L)
    H = L
    m_ = oracle.masks(H)
    rng = random.Random(seed)
    allc = sorted(set(c for cs in coins for c in cs))
    bad = badneg = 0
    for it in range(N):
        dens = rng.choice([0.2, 0.5, 0.8, 0.95]); cd = rng.choice([0.3, 0.6, 0.9])
        x = [1 if rng.random() < dens else 0 for _ in range(L)]
        val = {c: (1 if rng.random() < cd else 0) for c in allc}
        h = np.zeros((H, H, H), np.int8)
        for m in range(L):
            h[row[m]] = x[m]
        for c, v in val.items():
            h[c] = v
        new = oracle.step(h, m_)
        y_or = [int(new[row[m]]) for m in range(L)]
        b = [sum(val[c] for c in coins[m]) for m in range(L)]
        bad += (y_or != formula(x, b))
        y_neg = [1 if x[(m - 1) % L] + x[m] + x[(m + 2) % L] + b[m] >= 4 else 0 for m in range(L)]
        badneg += (y_or != y_neg)
    return bad, badneg


def row_kernel(L, r1, r2, perc=False):
    """exact one-step kernel of the row over shared coins (floats): pairs (m-1, m), m even, share a coin.
    perc=True: the comparison chain 'alive next iff all three cells beneath alive and s >= 1' on the same coins"""
    N = 1 << L
    P = np.ones((N, 1))
    xs = np.arange(N)
    bit = lambda j: (xs >> (j % L)) & 1
    order = []
    for m in range(0, L, 2):
        a_, b_ = (m - 1) % L, m                       # the pair: Y cell a_, X cell b_
        sa = bit(a_ - 1) + bit(a_) + bit(a_ + 1); sb = bit(b_ - 1) + bit(b_) + bit(b_ + 1)
        pr = np.zeros((N, 4))                         # outcome index = 2 * y_a + y_b
        for e in (0, 1):                              # shared coin
            for ea in (0, 1):
                for za in (0, 1):
                    for eb in (0, 1):
                        for zb in (0, 1):
                            w = ((r1 if e else 1 - r1) * (r1 if ea else 1 - r1) * (r2 if za else 1 - r2)
                                 * (r1 if eb else 1 - r1) * (r2 if zb else 1 - r2))
                            if perc:
                                ya = ((sa >= 1) & (e + ea + za == 3)).astype(int)
                                yb = ((sb >= 1) & (e + eb + zb == 3)).astype(int)
                            else:
                                ya = (sa + e + ea + za >= 4).astype(int); yb = (sb + e + eb + zb >= 4).astype(int)
                            np.add.at(pr, (xs, 2 * ya + yb), w)
        P = (P[:, :, None] * pr[:, None, :]).reshape(N, -1)
        order.append((a_, b_))
    idx = np.zeros(N, dtype=np.int64)                 # column index of state y
    for y in range(N):
        k = 0
        for (a_, b_) in order:
            k = k * 4 + 2 * ((y >> a_) & 1) + ((y >> b_) & 1)
        idx[y] = k
    return P[:, idx]


def lntau_kernel(P, tol=1e-13, itmax=200000):
    Q = P[1:, 1:]; d = P[1:, 0]
    v = np.ones(Q.shape[0]) / Q.shape[0]
    for it in range(itmax):
        w = v @ Q
        w /= w.sum()
        err = np.abs(w - v).sum()
        v = w
        if err < tol and it > 50:
            break
    return -np.log(float(v @ d))


if __name__ == '__main__' and sys.argv[1] == 'rowtau':
    r1, r2, L0, L1 = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    a = alive_prob(coin_law(r1, r2))
    for L in range(L0, L1 + 1, 2):
        print(f'rho1={r1} rho2={r2} L={L} ln_tau row over shared coins={lntau_kernel(row_kernel(L, r1, r2)):.6f} '
              f'line (private coins)={lntau(L, a)[0]:.6f}')

if __name__ == '__main__' and sys.argv[1] in ('rowgeom', 'rowvalidate'):
    if sys.argv[1] == 'rowgeom':
        L = int(sys.argv[2])
        row, coins, shared = row_geometry(L)
        print(f'kagome row of {L} cells: two neighbours on the row each; cells beneath: '
              f'{len(set(c for cs in coins for c in cs))} distinct = 2.5 L; shared pairs: {shared}')
    else:
        L, N = int(sys.argv[2]), int(sys.argv[3])
        bad, badneg = row_validate(L, N)
        print(f'row L={L} N={N}: formula vs oracle.step mismatches = {bad}; negative control mismatches = {badneg}')
        assert bad == 0 and badneg > 0
        print('PASS')
