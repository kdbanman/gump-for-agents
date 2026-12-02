#!/usr/bin/env python3
"""Monte Carlo of the surrogate on the untwisted torus (Na,0),(0,Nb) [measured; not part of any proof].

    python3 front.py speed Na Nb w T reps seed
        start: unit-cell columns a < w at density 1/2, the rest empty. Prints, every T/10 generations, the share of
        replicas alive and the mean number of occupied columns (a column is occupied if one of its 3*Nb cells lives).
    python3 front.py drop L N T reps seed outside [inside]
        start: the block of L x L unit cells (a, b < L) filled, the rest per `outside`:
        empty | full | p<number> (product measure) | xy (all X and Y cells alive, Z dead).
        inside: half (density 1/2, default) | qsd (cut from a torus run 60 generations from density 1/2) | xy | full
        Good block := at least a quarter of its 3 L^2 cells alive.  Prints at t = T/4, T/2, T: P(nothing alive in the
        (3L)^2 region around the block), P(block not good), P(block or one of its four neighbour blocks not good).
"""
import sys
import numpy as np
from kern import step


def speed(Na, Nb, w, T, reps, seed):
    rng = np.random.default_rng(seed)
    x = np.zeros((reps, Na, Nb, 3), dtype=np.uint8)
    x[:, :w] = rng.random((reps, w, Nb, 3)) < 0.5
    for t in range(T + 1):
        if t % max(1, T // 10) == 0:
            alive = x.reshape(reps, -1).any(1)
            occ = x.any(axis=(2, 3)).sum(1)
            dens = x[alive].mean() * Na / max(1e-9, occ[alive].mean()) if alive.any() else 0
            print('t %4d alive %.4f occupied columns (alive replicas) %.2f density inside %.3f' %
                  (t, alive.mean(), occ[alive].mean() if alive.any() else 0, dens), flush=True)
        x = step(x, rng)


def fill(kind, shape, rng):
    if kind == 'empty':
        return np.zeros(shape, dtype=np.uint8)
    if kind == 'full':
        return np.ones(shape, dtype=np.uint8)
    if kind == 'xy':
        v = np.zeros(shape, dtype=np.uint8); v[..., 0] = 1; v[..., 1] = 1; return v
    if kind == 'half':
        return (rng.random(shape) < 0.5).astype(np.uint8)
    if kind[0] == 'p':
        return (rng.random(shape) < float(kind[1:])).astype(np.uint8)
    if kind == 'qsd':
        v = (rng.random(shape) < 0.5).astype(np.uint8)
        for _ in range(60):
            v = step(v, rng)
        return v
    raise SystemExit('unknown fill ' + kind)


def drop(L, N, T, reps, seed, outside, inside='half'):
    rng = np.random.default_rng(seed)
    x = fill(outside, (reps, N, N, 3), rng)
    if inside == 'qsd':
        src = fill('qsd', (reps, N, N, 3), rng)
        x[:, :L, :L] = src[:, :L, :L]
    else:
        x[:, :L, :L] = fill(inside, (reps, L, L, 3), rng)
    thr = (3 * L * L + 3) // 4
    marks = sorted(set([max(1, T // 4), max(1, T // 2), T]))
    for t in range(1, T + 1):
        x = step(x, rng)
        if t in marks:
            xs = np.roll(np.roll(x, L, axis=1), L, axis=2)          # block now at [L,2L)^2, region [0,3L)^2
            reg = xs[:, :3 * L, :3 * L]
            dead = ~reg.reshape(reps, -1).any(1)
            cnt = reg.reshape(reps, 3, L, 3, L, 3).sum(axis=(2, 4, 5))   # 3 x 3 blocks
            good = cnt >= thr
            b0 = ~good[:, 1, 1]
            cross = ~(good[:, 1, 1] & good[:, 0, 1] & good[:, 2, 1] & good[:, 1, 0] & good[:, 1, 2])
            print('L %d N %d outside %-6s inside %-4s t %3d: P(region dead) %.5f  P(block bad) %.5f  P(cross bad) %.5f  (reps %d)'
                  % (L, N, outside, inside, t, dead.mean(), b0.mean(), cross.mean(), reps), flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'speed':
        speed(*[int(v) for v in sys.argv[2:8]])
    else:
        L, N, T, reps, seed = [int(v) for v in sys.argv[2:7]]
        drop(L, N, T, reps, seed, sys.argv[7], *(sys.argv[8:9]))
