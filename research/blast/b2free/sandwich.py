#!/usr/bin/env python3
"""blast/b2free: the sandwich (bounding) chain of the one-layer dice surrogate on a wrapped face.

Each cell is known alive (1), known dead (0) or unknown (2).  One uniform U per cell and generation drives every
chain at once: the true chain has  alive next <=> U <= a(s, k);  the sandwich chain has
    known alive next <=> U <= min a(s, k),   known dead next <=> U > max a(s, k),   unknown otherwise,
min and max over every (s, k) compatible with what is known (k from the known-alive neighbours up to these plus the
unknown ones).  More knowledge now gives more knowledge next, and the true chain always agrees with the known
cells: so "unknown outside a block" is the worst outside whatever the outside really does.

  sandwich.py check                    neighbour lists against reference/oracle.py's offsets; consistency of the
                                       sandwich with the true chain over 2000 generations (and a negative control)
  sandwich.py disc N R r1 r2 seeds     N x N unit cells; exact knowledge of a typical living state inside a
                                       rhombus of R x R unit cells, unknown outside; prints the counts over time
  sandwich.py hole N R r1 r2 seeds     the reverse: everything known except an R x R rhombus of unknown cells
"""
import sys, os
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'reference'))

NB = {0: [(0, -1, 1), (0, 1, -1), (1, 0, 0), (1, 1, 0), (2, 0, 0), (2, 0, 1)],
      1: [(1, 0, 1), (1, 0, -1), (0, 0, 0), (0, -1, 0), (2, 0, 0), (2, -1, 1)],
      2: [(2, 1, 0), (2, -1, 0), (0, 0, 0), (0, 0, -1), (1, 0, 0), (1, 1, -1)]}


def check_nb():
    from oracle import offsets
    ab = lambda o, a, b: [(1 + 2 * a + 2 * b, -2 * a, -2 * b), (2 * a + 2 * b, 1 - 2 * a, -2 * b),
                          (2 * a + 2 * b, -2 * a, 1 - 2 * b)][o]
    inv = {ab(o, a, b): (o, a, b) for o in range(3) for a in range(-3, 4) for b in range(-3, 4)}
    return all(sorted(inv[tuple(p + d for p, d in zip(ab(o, 0, 0), D))] for D in offsets(o) if sum(D) == 0)
               == sorted(NB[o]) for o in range(3))


def atable(r1, r2):
    P = [0.0] * 4
    for c1 in range(3):
        for c2 in range(2):
            P[c1 + c2] += [1, 2, 1][c1] * r1 ** c1 * (1 - r1) ** (2 - c1) * (r2 if c2 else 1 - r2)
    a = np.zeros((2, 7))
    for s in range(2):
        for k in range(7):
            a[s, k] = sum(P[b] for b in range(4) if (3 if s else 4) <= k + b <= 5)
    return a


def counts(st, val):
    """number of neighbours equal to val, for every cell; st has shape (3, N, N)"""
    out = np.zeros(st.shape, dtype=np.int64)
    ind = (st == val).astype(np.int64)
    for o in range(3):
        for (o2, da, db) in NB[o]:
            out[o] += np.roll(ind[o2], (-da, -db), axis=(0, 1))
    return out


def step_true(x, U, a):
    k = counts(x, 1)
    return (U <= a[x, k]).astype(np.int8)


def minmax_tables(a):
    """lo[s3, m1, mu], hi[s3, m1, mu]: min and max of a(s, k), s in {0}, {1} or {0,1} (s3 = 2), k in [m1, m1+mu]"""
    lo = np.zeros((3, 7, 7)); hi = np.zeros((3, 7, 7))
    for s3 in range(3):
        ss = [s3] if s3 < 2 else [0, 1]
        for m1 in range(7):
            for mu in range(7 - m1):
                vals = [a[s, k] for s in ss for k in range(m1, m1 + mu + 1)]
                lo[s3, m1, mu] = min(vals); hi[s3, m1, mu] = max(vals)
    return lo, hi


def step_sand(st, U, lo, hi):
    m1 = counts(st, 1); mu = counts(st, 2)
    new = np.full(st.shape, 2, dtype=np.int8)
    new[U <= lo[st, m1, mu]] = 1
    new[U > hi[st, m1, mu]] = 0
    return new


def typical(N, a, rng, burn=300):
    while True:
        x = (rng.random((3, N, N)) < 0.5).astype(np.int8)
        for _ in range(burn):
            x = step_true(x, rng.random((3, N, N)), a)
        if x.sum() > 0:
            return x


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'check':
        print('neighbour lists match oracle offsets:', check_nb())
        assert check_nb()
        a = atable(0.44, 0.42); lo, hi = minmax_tables(a)
        rng = np.random.default_rng(5)
        N = 8
        x = typical(N, a, rng); st = x.copy(); st[:, :3, :3] = 2
        viol = 0; violneg = 0
        for t in range(2000):
            U = rng.random((3, N, N))
            x2 = step_true(x, U, a)
            st2 = step_sand(st, U, lo, hi)
            viol += int(((st2 != 2) & (st2 != x2)).sum())
            # negative control: a sandwich that ignores the unknown neighbours (treats them as dead) must disagree
            stn = st.copy(); stn[stn == 2] = 0
            violneg += int((step_true(stn, U, a) != x2).sum())
            x, st = x2, st2
            if x.sum() == 0:
                x = typical(N, a, rng); st = x.copy(); st[:, :3, :3] = 2
            elif (st == 2).sum() == 0 or (st == 2).sum() == st.size or t % 50 == 49:
                st = x.copy(); st[:, :3, :3] = 2
        print(f'2000 generations: known cells contradicting the true chain = {viol}; negative control = {violneg}')
        assert viol == 0 and violneg > 0
        print('PASS')
    else:
        N, R, r1, r2, seeds = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6])
        a = atable(r1, r2); lo, hi = minmax_tables(a)
        times = [0, 1, 2, 3, 5, 8, 12, 20, 40, 80, 160]
        acc = np.zeros((len(times), 4))
        for seed in range(seeds):
            rng = np.random.default_rng(1000 + seed)
            x = typical(N, a, rng)
            st = x.copy()
            if cmd == 'disc':
                mask = np.ones((3, N, N), bool); mask[:, :R, :R] = False
                st[mask] = 2
            else:
                st[:, :R, :R] = 2
            for t in range(times[-1] + 1):
                if t in times:
                    i = times.index(t)
                    acc[i] += [(st == 1).sum(), (st == 0).sum(), (st == 2).sum(), x.sum()]
                U = rng.random((3, N, N))
                x = step_true(x, U, a)
                st = step_sand(st, U, lo, hi)
        acc /= seeds
        print(f'# {cmd} N={N} R={R} rho=({r1},{r2}) seeds={seeds} cells={3 * N * N}; means over seeds')
        print('# t  known_alive  known_dead  unknown  true_alive')
        for i, t in enumerate(times):
            print(f'{t:4d} {acc[i, 0]:10.2f} {acc[i, 1]:10.2f} {acc[i, 2]:10.2f} {acc[i, 3]:10.2f}')
