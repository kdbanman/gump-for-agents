#!/usr/bin/env python3
"""A second own stepper for objects that are not in one tube (SG41): a sparse one on the infinite lattice, in numpy.
A state is a sorted int64 array of cell keys; a generation is one np.unique over the 12 neighbours of every live cell
(offsets from tube.OFF, i.e. from the definition in docs/AUTOMATON.md section 2).  Nothing is cut off anywhere.

    python3 sparse.py        checks: against reference/oracle.py's step on random soups in a box where nothing wraps
                             (every generation), against tube.py on the SG36 line with E (700 generations), and that
                             a wrong rule is noticed

`Box` is the oracle harness: oracle.step unchanged on a rectangular array with masks by oracle.masks' formula, the four
outermost index planes on every side asserted dead after every generation (so no neighbour count holds a wrapped cell).
"""
import os, sys, time
import numpy as np
import tube as T

B = 1 << 19; M = 1 << 20
OFFK = np.array([[d[0] * M * M + d[1] * M + d[2] for d in T.OFF[a]] for a in range(3)], np.int64)
GUMP = T.GUMP


def enc(cells):
    a = np.array(list(cells), np.int64).reshape(-1, 3)
    return np.unique((a[:, 0] + B) * M * M + (a[:, 1] + B) * M + (a[:, 2] + B))


def dec(K):
    return frozenset(zip(((K // (M * M)) - B).tolist(), (((K // M) % M) - B).tolist(), ((K % M) - B).tolist()))


def step(K, n=1, rule=GUMP, cap=None):
    """n generations; None if the state ever has more than `cap` cells."""
    for _ in range(n):
        if len(K) == 0:
            return K
        ax = np.where((K // (M * M)) & 1 == 1, 0, np.where((K // M) & 1 == 1, 1, 2))
        u, cnt = np.unique((K[:, None] + OFFK[ax]).ravel(), return_counts=True)
        live = np.isin(u, K, assume_unique=True)
        K = u[(np.where(live, rule[1], rule[0]) >> cnt) & 1 == 1]
        if cap is not None and len(K) > cap:
            return None
    return K


def xor(A, C):
    return np.setxor1d(A, C, assume_unique=True)


def union(A, C):
    return np.union1d(A, C)


def minus(A, C):
    return np.setdiff1d(A, C, assume_unique=True)


def has(S, A):
    return bool(np.isin(A, S, assume_unique=True).all())


def same(A, C):
    return A is not None and C is not None and np.array_equal(A, C)


class Box:
    def __init__(self, cells, reach=(), pad=12):
        sys.path.insert(0, os.path.join(T.ROOT, 'reference'))
        import oracle
        self.oracle = oracle
        pts = np.array(list(cells) + list(reach), np.int64)
        lo = pts.min(0) - pad; lo -= lo % 2
        shape = pts.max(0) + pad - lo + 1; shape += shape % 2
        self.org = lo; self.shape = tuple(int(v) for v in shape)
        par = np.indices(self.shape) % 2
        self.m = [(par[a] == 1) & (par.sum(0) == 1) for a in range(3)]
        self.h = np.zeros(self.shape, np.int8)
        for c in cells:
            self.h[tuple(np.array(c) - lo)] = 1
        self.guard()

    def guard(self):
        h = self.h
        assert not (h[:4].any() or h[-4:].any() or h[:, :4].any() or h[:, -4:].any() or h[:, :, :4].any() or h[:, :, -4:].any()), 'a live cell within 4 sites of the seam'

    def step(self, n=1):
        for _ in range(n):
            self.h = self.oracle.step(self.h, self.m); self.guard()
        return self

    def flip(self, c):
        i = tuple(np.array(c) - self.org)
        assert all(4 <= i[a] < self.shape[a] - 4 for a in range(3))
        self.h[i] ^= 1

    def keys(self):
        p = np.argwhere(self.h).astype(np.int64) + self.org
        return np.unique((p[:, 0] + B) * M * M + (p[:, 1] + B) * M + (p[:, 2] + B))


def check():
    t0 = time.time(); ok = True
    rng = np.random.default_rng(5)
    for trial in range(8):
        n = 10 + 2 * trial; p = 0.15 + 0.05 * (trial % 5)
        cells = [(x, y, z) for x in range(2 * n) for y in range(2 * n) for z in range(2 * n) if T.is_cell((x, y, z)) and rng.random() < p]
        bx = Box(cells, pad=3 * 20 + 8); K = enc(cells); W = enc(cells); bad = None; wrong = None
        for g in range(1, 21):
            bx.step(); K = step(K); W = step(W, rule=(0x30, 0x18))
            if not np.array_equal(bx.keys(), K) and bad is None:
                bad = g
            if not np.array_equal(bx.keys(), W) and wrong is None:
                wrong = g
        ok &= bad is None and wrong is not None
        print(f'   open soup {trial}: {2 * n}^3 sites at density {p:.2f}, {len(cells)} cells -> {len(K)} at generation 20: sparse = oracle.step at every generation: {bad is None}; '
              f'B45/S34 noticed at generation {wrong}')
    import objs
    i, cap = objs.guns34()[0]; E = objs.kinds5f()['E']
    tb = T.Tube(-8, 100); s = tb.arr(objs.line(cap, 80)); K = enc(objs.line(cap, 80)); bad = None
    for g in range(1, 701):
        s = tb.step(s); K = step(K)
        if g == 1:
            fl = [T.tr(c, 32) for c in E]; tb.flip(s, fl); K = xor(K, enc(fl))
        if bad is None and not np.array_equal(enc(tb.cells(s)), K):
            bad = g
    ok &= bad is None
    print(f'   the line gun {i} + 80 units + end 70 with E alone, 700 generations: sparse = tube.py at every generation: {bad is None}')
    print(('ALL PASS' if ok else 'SOME FAIL') + f'; {time.time() - t0:.0f} s')
    return ok


if __name__ == '__main__':
    sys.exit(0 if check() else 1)
