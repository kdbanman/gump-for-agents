#!/usr/bin/env python3
"""ref-rowlife, after D2: the kagome row with its dead wall removed ("freed row").

Real cells: the row r_m = (m, 1 - m, 0), m < 2N, and the third face T_k = (2k, -2k, 1) of each cube (index 2N + k);
coins: the row's 5N cells beneath (`objects.row_coins`), fresh each generation; everything else dead; period
(2N, -2N, 0). One generation: gump's rule B45/S345 (n may now exceed 5), neighbours from the oracle's offsets.

  python3 freed.py check N [samples]   neighbour lists from the oracle's offsets; generic stepper vs oracle.step
                                       (torus embedding of objects.py), negative control; what else could be born
  python3 freed.py tau rho1 rho2 Nmax  ln tau of the freed row (killed when every real cell is dead) beside the
                                       walled row of Theorem 2, 2N = 4 .. 2 Nmax
"""
import sys, math, random, itertools
import numpy as np
import objects as o
import oracle
from lifenum import row_kernel, analyse


def vessel(N):
    red = lambda p: o.red_row(N, p)
    real = [(m, 1 - m, 0) for m in range(2 * N)] + [(2 * k, -2 * k, 1) for k in range(N)]
    coin = o.row_coins(N)
    reps = [red(p) for p in real]
    assert len(set(reps)) == len(reps) and not set(reps) & set(coin)
    nb = []
    for p in real:
        rn, cn = [], []
        for q in o.nbrs(p):
            r = red(q)
            if r in reps:
                rn.append(reps.index(r))
            elif r in coin:
                cn.append(coin.index(r))
        nb.append((rn, cn))
    return real, coin, reps, nb


def rule(alive, n):
    return (3 <= n <= 5) if alive else (n in (4, 5))


def step(nb, x, w):
    y = 0
    for i, (rn, cn) in enumerate(nb):
        n = sum((x >> j) & 1 for j in rn) + sum((w >> c) & 1 for c in cn)
        if rule((x >> i) & 1, n):
            y |= 1 << i
    return y


def check(N, samples=2000, seed=11):
    real, coin, reps, nb = vessel(N)
    A, M = len(real), len(coin)
    for i, (rn, cn) in enumerate(nb):
        print(f"freed N={N} cell {i} {real[i]}: real neighbours {rn}, coins {cn}")
    # generic stepper vs oracle.step on the torus embedding
    V = o.Vessel('row', N)
    V.real = real
    V.rimg = [o.images(p, V.v, V.H) for p in real]
    rnd = random.Random(seed)
    pairs = [(rnd.randrange(2 ** A), rnd.randrange(2 ** M)) for _ in range(samples)]
    mism = sum(V.oracle_next(x, w)[0] != step(nb, x, w) for x, w in pairs)
    bad = [list(t) for t in nb]
    bad[0] = (bad[0][0], bad[0][1][:-1] + [(bad[0][1][-1] + 5) % M])   # negative control: cell 0 reads a wrong coin
    neg = sum(V.oracle_next(x, w)[0] != step(bad, x, w) for x, w in pairs)
    print(f"freed N={N}: generic stepper vs oracle.step {mism} / {samples} mismatches; negative control {neg}")
    # anything else bearable?
    live = set(reps) | set(coin)
    red = lambda p: o.red_row(N, p)
    worst = {}
    for p in reps:
        for q in o.nbrs(p):
            r = red(q)
            if r in live:
                continue
            c = sum(1 for u in o.nbrs(r) if red(u) in live)
            d = o.LAYER(r) - 1
            worst[d] = max(worst.get(d, 0), c)
    print(f"freed N={N}: non-vessel neighbours of real cells, max vessel neighbours by layer offset {dict(sorted(worst.items()))}"
          f" ({'closed' if max(worst.values()) <= 3 else 'NOT closed: some can be born'})")


def kernel(N, r1, r2, wall=False):
    """P[x, y] = prod_k g_k(x, y restricted to pair k's three cells); coins of pair k reach only Y_k, X_k, T_k"""
    real, coin, reps, nb = vessel(N)
    A = len(real)
    for i, (rn, cn) in enumerate(nb):
        k = (i // 2) if i < 2 * N else i - 2 * N
        assert all(c // 5 == k for c in cn), (i, cn)
    n = 1 << A
    P = np.ones((n, n))
    ys = np.arange(n)
    for k in range(N):
        cells = [2 * k, 2 * k + 1, 2 * N + k]
        g = np.zeros((n, 8))
        for x in range(n):
            for v in range(32):
                wt = 1.0
                for r in range(5):
                    rr = r2 if r in (2, 4) else r1
                    wt *= rr if (v >> r) & 1 else 1 - rr
                w = v << (5 * k)
                b = 0
                for t, c in enumerate(cells):
                    rn, cn = nb[c]
                    m = sum((x >> j) & 1 for j in rn) + sum((w >> cc) & 1 for cc in cn)
                    if rule((x >> c) & 1, m) and not (wall and c >= 2 * N):
                        b |= 1 << t
                g[x, b] += wt
        idx = ((ys >> cells[0]) & 1) | (((ys >> cells[1]) & 1) << 1) | (((ys >> cells[2]) & 1) << 2)
        P *= g[:, idx]
    return P


def tau(r1, r2, Nmax):
    for N in range(2, Nmax + 1):
        Pw = row_kernel(N, r1, r2)
        Aw = analyse(Pw)
        Pf = kernel(N, r1, r2)
        assert np.allclose(Pf.sum(1), 1)
        Af = analyse(Pf)
        Pc = kernel(N, r1, r2, wall=True)   # control: T held dead must give the walled row's kernel back
        sub = Pc[:1 << (2 * N), :1 << (2 * N)]          # states with every T dead (closed under Pc)
        Ac = analyse(sub)
        dk = float(np.max(np.abs(sub - Pw)))
        print(f"rho=({r1},{r2}) 2N={2 * N}: ln tau walled row (Theorem 2's chain) {Aw['lntau']:.4f}; "
              f"freed row ({3 * N} cells) {Af['lntau']:.4f}; control (freed code, T held dead) {Ac['lntau']:.4f}, max kernel difference {dk:.1e}",
              flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        check(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 2000)
    elif sys.argv[1] == 'tau':
        tau(float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]))
