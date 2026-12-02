#!/usr/bin/env python3
"""ref-rowlife: the line and the kagome row rebuilt from reference/oracle.py alone, stepped by oracle.step.

The vessel (paper §0, Lean `RowLife.line`, `Row.row`): real cells R, coin cells C (the cells beneath R found from
oracle.offsets by layer), everything else dead, the configuration periodic under one period v.  A periodic
configuration that is bounded transversally is embedded in the oracle's array torus of side H (H a multiple of the
period's length, H >= 12 so that the torus copies of the strip are more than one neighbour offset apart); then
oracle.step on that torus, read at R, is gump's step on the periodic configuration of the infinite lattice.

  python3 objects.py geom          neighbour classification from the oracle's offsets, both objects
  python3 objects.py line L [n]    exhaustive (all x, all coins) if n omitted, else n random (x, omega)
  python3 objects.py row N [n]     the same for the row of 2N cells
  python3 objects.py free L n      what the vessel suppresses: births the oracle makes outside the vessel
  python3 objects.py lean FILE     compare Lean's #eval output (RefRowEval.out) with this file's objects
Coins are indexed as in Lean (line: coin 3j+k, k = 0, 1 one layer in, k = 2 two layers in; row: coin 5k+r).
"""
import sys, os, random, itertools
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'reference'))
import oracle  # noqa: E402

LAYER = lambda p: p[0] + p[1] + p[2]


def axis(p):
    return [i for i in range(3) if p[i] % 2 != 0][0]


def nbrs(p):
    return [tuple(p[i] + o[i] for i in range(3)) for o in oracle.offsets(axis(p))]


# ---- the objects, from the oracle's offsets ------------------------------------------------------------------

def line_obj(L):
    v = (0, 2 * L, -2 * L)
    real = [(1, 2 * j, -2 * j) for j in range(L)]
    return real, v


def row_obj(N):
    v = (2 * N, -2 * N, 0)
    real = [(m, 1 - m, 0) for m in range(2 * N)]
    return real, v


def red_line(L, p):
    y = p[1] % (2 * L)
    return (p[0], y, p[1] + p[2] - y)


def red_row(N, p):
    x = p[0] % (2 * N)
    return (x, p[0] + p[1] - x, p[2])


def beneath(p):
    """the neighbours of p in lower layers, in the order (one layer in sorted, two layers in)"""
    s = LAYER(p)
    b1 = sorted(q for q in nbrs(p) if LAYER(q) == s - 2)
    b2 = sorted(q for q in nbrs(p) if LAYER(q) == s - 4)
    return b1, b2


def line_coins(L):
    """coin 3j+k: the paper / Lean order; checked against beneath() from the oracle's offsets"""
    out = []
    for j in range(L):
        p = (1, 2 * j, -2 * j)
        lean = [(0, 2 * j - 1, -2 * j), (0, 2 * j, -2 * j - 1), (1, 2 * j - 2, -2 * j - 2)]
        b1, b2 = beneath(p)
        assert sorted(lean[:2]) == b1 and [lean[2]] == b2, (p, b1, b2)
        out += [red_line(L, q) for q in lean]
    return out


def row_coins(N):
    out = []
    for k in range(N):
        raw = [(2 * k, -2 * k, -1), (2 * k - 1, -2 * k, 0), (2 * k - 2, 1 - 2 * k, -2),
               (2 * k, -2 * k - 1, 0), (2 * k + 1, -2 * k - 2, -2)]
        pY, pX = (2 * k, 1 - 2 * k, 0), (2 * k + 1, -2 * k, 0)
        b1, b2 = beneath(pY)
        assert sorted([raw[0], raw[1]]) == b1 and [raw[2]] == b2, (pY, b1, b2)
        b1, b2 = beneath(pX)
        assert sorted([raw[0], raw[3]]) == b1 and [raw[4]] == b2, (pX, b1, b2)
        out += [red_row(N, q) for q in raw]
    return out


def cell_coins_line(j):
    return [3 * j, 3 * j + 1, 3 * j + 2]


def cell_coins_row(m):
    k = m // 2
    return [5 * k + 1, 5 * k, 5 * k + 2] if m % 2 == 0 else [5 * k + 3, 5 * k, 5 * k + 4]


# ---- torus embedding ------------------------------------------------------------------------------------------

def torus_H(per):
    H = per
    while H < 12:
        H += per
    return H


def images(p, v, H):
    per = max(abs(c) for c in v)
    return {tuple((p[i] + t * v[i]) % H for i in range(3)) for t in range(H // per)}


class Vessel:
    def __init__(self, kind, n, H=None):
        self.kind = kind
        if kind == 'line':
            self.real, self.v = line_obj(n)
            self.coin = line_coins(n)
            self.cc = cell_coins_line
            per = 2 * n
        else:
            self.real, self.v = row_obj(n)
            self.coin = row_coins(n)
            self.cc = cell_coins_row
            per = 2 * n
        self.H = H or torus_H(per)
        self.m = oracle.masks(self.H)
        self.rimg = [images(p, self.v, self.H) for p in self.real]
        self.cimg = [images(p, self.v, self.H) for p in self.coin]

    def config(self, x, w):
        h = np.zeros((self.H,) * 3, np.int8)
        for i, S in enumerate(self.rimg):
            if (x >> i) & 1:
                for q in S:
                    h[q] = 1
        for j, S in enumerate(self.cimg):
            if (w >> j) & 1:
                for q in S:
                    h[q] = 1
        return h

    def oracle_next(self, x, w):
        h = self.config(x, w)
        n = oracle.step(h, self.m)
        H = self.H
        y = 0
        for i, p in enumerate(self.real):
            if n[tuple(c % H for c in p)]:
                y |= 1 << i
        return y, h, n

    def closed_form(self, x, w):
        A = len(self.real)
        y = 0
        for i in range(A):
            s = ((x >> ((i - 1) % A)) & 1) + ((x >> i) & 1) + ((x >> ((i + 1) % A)) & 1)
            b = sum((w >> c) & 1 for c in self.cc(i))
            if s + b >= 4:
                y |= 1 << i
        return y


def check(kind, n, samples=None, seed=1):
    V = Vessel(kind, n)
    A, M = len(V.real), len(V.coin)
    # sanity: coins distinct, none a real cell, under the period
    reps = [(red_line(n, p) if kind == 'line' else red_row(n, p)) for p in V.real]
    assert len(set(V.coin)) == M and not set(V.coin) & set(reps), 'coin collision'
    if samples is None:
        pairs = itertools.product(range(2 ** A), range(2 ** M))
        total = 2 ** (A + M)
    else:
        rnd = random.Random(seed)
        pairs = ((rnd.randrange(2 ** A), rnd.randrange(2 ** M)) for _ in range(samples))
        total = samples
    mism = 0
    for x, w in pairs:
        yo, _, _ = V.oracle_next(x, w)
        if yo != V.closed_form(x, w):
            mism += 1
    # negative control: swap the roles of two coins of cell 0 with a coin of cell 1 in the closed form
    print(f"{kind} n={n} H={V.H} A={A} M={M}: {'exhaustive' if samples is None else 'random'} {total} pairs, "
          f"oracle.step vs closed form mismatches = {mism}")
    return mism


def negative(kind, n, samples=2000, seed=2):
    """negative control: one coin of cell 0 replaced by a coin of cell 1 in the closed form must fail"""
    V = Vessel(kind, n)
    A, M = len(V.real), len(V.coin)
    orig = V.cc
    V.cc = lambda i: ([orig(0)[0], orig(0)[1], orig(1 % A)[2]] if i == 0 else orig(i))
    rnd = random.Random(seed)
    mism = sum(V.oracle_next(x, w)[0] != V.closed_form(x, w)
               for x, w in ((rnd.randrange(2 ** A), rnd.randrange(2 ** M)) for _ in range(samples)))
    print(f"{kind} n={n}: negative control (cell 0 reads a coin of cell 1) mismatches = {mism} / {samples}")
    return mism


def array_torus(kind, n, samples=3000, seed=3):
    """the oracle's own torus H = 2L (line) / H = 2N (row), period lattice H Z^3 (ref-b2 F1)"""
    per = 2 * n
    if per < 4:
        return None
    V = Vessel(kind, n, H=per)
    A, M = len(V.real), len(V.coin)
    # coins as torus sites: distinct?
    sites = [tuple(c % per for c in p) for p in V.coin] + [tuple(c % per for c in p) for p in V.real]
    coll = len(sites) - len(set(sites))
    rnd = random.Random(seed)
    mism = sum(V.oracle_next(x, w)[0] != V.closed_form(x, w)
               for x, w in ((rnd.randrange(2 ** A), rnd.randrange(2 ** M)) for _ in range(samples)))
    print(f"{kind} n={n} in the oracle's array torus H={per}: site collisions {coll}; closed-form mismatches "
          f"{mism} / {samples}")
    return mism


def free(kind, n, samples, rho1, rho2, seed=4):
    """Births and survivals the oracle makes OUTSIDE the vessel in one step from (x, coins), x and coins drawn at
    the given densities (x uniform).  Reports, per real cell, the mean number of live cells among its in-layer
    non-vessel neighbours and among its cells above after one oracle step (the vessel holds them dead)."""
    V = Vessel(kind, n)
    A, M = len(V.real), len(V.coin)
    H = V.H
    rnd = random.Random(seed)
    reps = set(V.real)
    inl = []
    abv = []
    for p in V.real:
        s = LAYER(p)
        rp = [(red_line(n, q) if kind == 'line' else red_row(n, q)) for q in nbrs(p)]
        inl.append([q for q, r in zip(nbrs(p), rp) if LAYER(q) == s and r not in reps])
        abv.append([q for q in nbrs(p) if LAYER(q) > s])
    tot_in = tot_ab = 0
    any_in = 0
    changed = 0
    for _ in range(samples):
        x = rnd.randrange(2 ** A)
        w = 0
        for j in range(M):
            r = rho2 if (j % 3 == 2 if kind == 'line' else j % 5 in (2, 4)) else rho1
            if rnd.random() < r:
                w |= 1 << j
        y, h, nxt = V.oracle_next(x, w)
        a = sum(int(nxt[tuple(c % H for c in q)]) for L_ in inl for q in L_)
        b = sum(int(nxt[tuple(c % H for c in q)]) for L_ in abv for q in L_)
        tot_in += a
        tot_ab += b
        any_in += a > 0
        # would the line's NEXT step differ if those cells were left alive?  (count of real cells whose
        # live-neighbour count changes)
        if a:
            changed += 1
    print(f"{kind} n={n} rho=({rho1},{rho2}) {samples} steps: live in-layer non-vessel neighbours after one "
          f"oracle step: mean {tot_in / samples:.3f} per step (steps with any: {any_in}); live cells above: "
          f"{tot_ab}")


def geom():
    for kind, n in [('line', 3), ('line', 4), ('row', 2), ('row', 3)]:
        real = line_obj(n)[0] if kind == 'line' else row_obj(n)[0]
        red = (lambda p: red_line(n, p)) if kind == 'line' else (lambda p: red_row(n, p))
        coins = line_coins(n) if kind == 'line' else row_coins(n)
        reps = [red(p) for p in real]
        for i, p in enumerate(real):
            cls = []
            for q in nbrs(p):
                r = red(q)
                d = LAYER(q) - LAYER(p)
                tag = ('real%d' % reps.index(r)) if r in reps else (('coin%d' % coins.index(r)) if r in coins
                                                                       else 'dead')
                cls.append(f"{d:+d}:{tag}")
            print(kind, n, 'cell', i, p, ' '.join(cls))


def lean(path):
    """parse RefRowEval.out and compare lists, neighbour reps and next tables with this file"""
    ok = True
    for line in open(path):
        line = line.strip()
        if line.startswith('LINE ') or line.startswith('ROW '):
            parts = line.split()
            kind, n = parts[0].lower(), int(parts[1])
            real = [tuple(map(int, t.split(','))) for t in parts[3].split(';')]
            coin = [tuple(map(int, t.split(','))) for t in parts[5].split(';')]
            nb = [[tuple(map(int, t.split(','))) for t in blk.split(';')] for blk in parts[7].split('|')]
            if kind == 'line':
                my_real, my_coin = line_obj(n)[0], line_coins(n)
                red = lambda p: red_line(n, p)
            else:
                my_real, my_coin = row_obj(n)[0], row_coins(n)
                red = lambda p: red_row(n, p)
            r1 = real == my_real
            r2 = coin == my_coin
            r3 = all(sorted(nb[i]) == sorted(red(q) for q in nbrs(p)) for i, p in enumerate(my_real))
            print(f"lean {kind} {n}: real list equal {r1}; coin list equal (order too) {r2}; "
                  f"12 neighbours through red equal as multisets (oracle offsets) {r3}")
            ok &= r1 and r2 and r3
        elif line.startswith('FULL '):
            parts = line.split(' ', 3)
            kind, n = parts[1], int(parts[2])
            tab = [list(map(int, blk.split())) for blk in parts[3].split('|')]
            V = Vessel(kind, n)
            mism_o = mism_c = 0
            for x in range(len(tab)):
                for w in range(len(tab[x])):
                    yo = V.oracle_next(x, w)[0]
                    mism_o += tab[x][w] != yo
                    mism_c += tab[x][w] != V.closed_form(x, w)
            print(f"lean next table {kind} {n}: {len(tab)}x{len(tab[0])} entries; vs oracle.step {mism_o} "
                  f"mismatches; vs closed form {mism_c}")
            ok &= mism_o == 0 and mism_c == 0
        elif line.startswith('BIAS'):
            print('lean', line)
    print('LEAN COMPARISON', 'PASS' if ok else 'FAIL')


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'geom':
        geom()
    elif cmd in ('line', 'row'):
        n = int(sys.argv[2])
        s = int(sys.argv[3]) if len(sys.argv) > 3 else None
        check(cmd, n, s)
        negative(cmd, n)
        array_torus(cmd, n)
    elif cmd == 'free':
        kind, n, s = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
        free(kind, n, s, float(sys.argv[5]), float(sys.argv[6]))
    elif cmd == 'lean':
        lean(sys.argv[2])


def outside(kind, n, samples=None, seed=5):
    """Does oracle.step, from (x, coins) with everything else dead, make any cell alive OUTSIDE the real cells?
    Classified by layer relative to the real cells (0: in-layer non-vessel cells; +: above; -: below)."""
    V = Vessel(kind, n)
    A, M = len(V.real), len(V.coin)
    H = V.H
    realsites = set().union(*V.rimg)
    s0 = LAYER(V.real[0])
    lay = np.zeros((H,) * 3, np.int64)
    # layer of a torus site, taken from its nearest preimage: the strip lies within |layer - s0| <= 8
    idx = np.indices((H,) * 3)
    lay = (idx[0] + idx[1] + idx[2])
    if samples is None:
        pairs = itertools.product(range(2 ** A), range(2 ** M))
    else:
        rnd = random.Random(seed)
        pairs = ((rnd.randrange(2 ** A), rnd.randrange(2 ** M)) for _ in range(samples))
    from collections import Counter
    cnt = Counter()
    steps = 0
    bad = 0
    mask_real = np.zeros((H,) * 3, bool)
    for q in realsites:
        mask_real[q] = True
    for x, w in pairs:
        steps += 1
        _, h, nxt = V.oracle_next(x, w)
        out = nxt.astype(bool) & ~mask_real
        if out.any():
            bad += 1
            for q in zip(*np.nonzero(out)):
                d = (int(lay[q]) - s0) % H
                d = d - H if d > H // 2 else d
                cnt[d] += 1
    print(f"{kind} n={n} H={H}: {steps} (x, coins) pairs {'exhaustive' if samples is None else 'random'}; "
          f"steps with a live cell outside the real cells after oracle.step: {bad}; by layer offset {dict(cnt)}")


if __name__ == '__main__' and sys.argv[1] == 'outside':
    outside(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else None)


def potential(kind, n):
    """For every cell q NOT in the vessel (one period window, layers s0-6..s0+6): the number of its 12 neighbours that
    are real cells or coin cells (through the period).  A dead cell with at most 3 such neighbours can never be born
    from any (x, coins); one with >= 4 can.  Reported by layer offset and kind of cell."""
    if kind == 'line':
        real, v = line_obj(n); coin = line_coins(n); red = lambda p: red_line(n, p)
    else:
        real, v = row_obj(n); coin = row_coins(n); red = lambda p: red_row(n, p)
    live = set(red(p) for p in real) | set(coin)
    s0 = LAYER(real[0])
    from collections import defaultdict
    best = defaultdict(int)
    nborn = defaultdict(int)
    seen = set()
    for p in list(live):
        for q in nbrs(p):
            r = red(q)
            if r in live or r in seen:
                continue
            seen.add(r)
            c = sum(1 for u in nbrs(r) if red(u) in live)
            d = LAYER(r) - s0
            best[d] = max(best[d], c)
            if c >= 4:
                nborn[d] += 1
    print(f"{kind} n={n}: non-vessel cells adjacent to the vessel, by layer offset: max number of real+coin "
          f"neighbours {dict(sorted(best.items()))}; cells with >= 4 (can be born) {dict(sorted(nborn.items()))}")


if __name__ == '__main__' and sys.argv[1] == 'potential':
    potential(sys.argv[2], int(sys.argv[3]))


def wall(kind, n, steps, rho1, rho2, seed=6):
    """Run the vessel chain itself (closed form) from the full ring at densities (rho1, rho2); at every step build
    the configuration (state + fresh coins), apply oracle.step, and count the in-layer cells OUTSIDE the vessel that
    gump makes alive (the vessel holds them dead)."""
    V = Vessel(kind, n)
    A, M = len(V.real), len(V.coin)
    H = V.H
    s0 = LAYER(V.real[0])
    realsites = set().union(*V.rimg)
    idx = np.indices((H,) * 3)
    lay = (idx[0] + idx[1] + idx[2] - s0) % H
    inlayer = (lay == 0)
    mask_real = np.zeros((H,) * 3, bool)
    for q in realsites:
        mask_real[q] = True
    rnd = random.Random(seed)
    x = 2 ** A - 1
    tot = 0
    steps_with = 0
    alive_steps = 0
    for t in range(steps):
        w = 0
        for j in range(M):
            r = rho2 if (j % 3 == 2 if kind == 'line' else j % 5 in (2, 4)) else rho1
            if rnd.random() < r:
                w |= 1 << j
        y, h, nxt = V.oracle_next(x, w)
        assert y == V.closed_form(x, w)
        c = int((nxt.astype(bool) & inlayer & ~mask_real).sum()) * (2 * n) // (H)   # torus holds H/(2n) copies
        tot += c
        steps_with += c > 0
        alive_steps += 1
        x = y
        if x == 0:
            x = 2 ** A - 1
    print(f"{kind} n={n} rho=({rho1},{rho2}): {steps} steps of the vessel chain (restart from full at death): "
          f"in-layer non-vessel cells gump makes alive per step {tot / steps:.3f} (per period), "
          f"steps with at least one {steps_with}")


if __name__ == '__main__' and sys.argv[1] == 'wall':
    wall(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]))


def fullcoins(kind, n):
    """If EVERY cell one and two layers beneath were a coin (not only those beneath the vessel), how many vessel or
    coin neighbours could an in-layer non-vessel cell have?  (>= 4: it could be born.)"""
    if kind == 'line':
        real, v = line_obj(n); red = lambda p: red_line(n, p)
    else:
        real, v = row_obj(n); red = lambda p: red_row(n, p)
    reps = set(red(p) for p in real)
    s0 = LAYER(real[0])
    best = 0
    for p in real:
        for q in nbrs(p):
            r = red(q)
            if r in reps or LAYER(r) != s0:
                continue
            c = sum(1 for u in nbrs(r) if red(u) in reps or LAYER(u) in (s0 - 2, s0 - 4))
            best = max(best, c)
    print(f"{kind} n={n}: with full coin layers beneath, an in-layer non-vessel neighbour of the vessel has up to "
          f"{best} live-able neighbours ({'can' if best >= 4 else 'cannot'} be born)")


if __name__ == '__main__' and sys.argv[1] == 'fullcoins':
    fullcoins(sys.argv[2], int(sys.argv[3]))


def twoH(kind, n, H2, samples=300, seed=7):
    """the torus embedding does not depend on H: H = torus_H vs H2 (another multiple of the period)"""
    V1, V2 = Vessel(kind, n), Vessel(kind, n, H=H2)
    A, M = len(V1.real), len(V1.coin)
    rnd = random.Random(seed)
    mism = sum(V1.oracle_next(x, w)[0] != V2.oracle_next(x, w)[0]
               for x, w in ((rnd.randrange(2 ** A), rnd.randrange(2 ** M)) for _ in range(samples)))
    print(f"{kind} n={n}: oracle.step read at the vessel, H={V1.H} vs H={H2}: {mism} / {samples} differ")


if __name__ == '__main__' and sys.argv[1] == 'twoH':
    twoH(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))


def bearable(kind, n):
    """list the non-vessel cells with >= 4 vessel (real or coin) neighbours, with those neighbours"""
    if kind == 'line':
        real, v = line_obj(n); coin = line_coins(n); red = lambda p: red_line(n, p)
    else:
        real, v = row_obj(n); coin = row_coins(n); red = lambda p: red_row(n, p)
    reps = [red(p) for p in real]
    live = set(reps) | set(coin)
    out = set()
    for p in real:
        for q in nbrs(p):
            r = red(q)
            if r in live:
                continue
            c = [u for u in nbrs(r) if red(u) in live]
            if len(c) >= 4:
                out.add((r, LAYER(r), 'XYZ'[axis(r)], tuple(sorted(('real%d' % reps.index(red(u))) if red(u) in reps
                                                              else ('coin%d' % coin.index(red(u))) for u in c))))
    for o in sorted(out):
        print(f"{kind} n={n}: non-vessel cell {o[0]} (layer {o[1]}, normal {o[2]}) has vessel neighbours {o[3]}")
    if not out:
        print(f"{kind} n={n}: no non-vessel neighbour of a real cell has >= 4 vessel neighbours")


if __name__ == '__main__' and sys.argv[1] == 'bearable':
    bearable(sys.argv[2], int(sys.argv[3]))
