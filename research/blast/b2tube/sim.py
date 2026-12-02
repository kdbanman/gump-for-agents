#!/usr/bin/env python3
"""Monte Carlo of S on a tube (1,K),(0,L) [measured; not part of any proof].
    python3 sim.py spread K L steps reps seed    # start: units 0..7 at density 1/2, rest empty; prints extent/density
    python3 sim.py life K L reps seed maxsteps   # lifetime from a density-1/2 start (mean, ln)
"""
import sys
import numpy as np
from tube import A, tube

AT = np.array([[float(x) for x in row] for row in A])


def step(x, nbi, rng):
    k = x[:, nbi].sum(2)
    p = AT[x, k]
    return (rng.random(x.shape) < p).astype(np.uint8)


def spread(K, L, steps, reps, seed):
    rng = np.random.default_rng(seed)
    nbi = np.array(tube(K, L))
    x = np.zeros((reps, 3 * L), dtype=np.uint8)
    x[:, :24] = rng.random((reps, 24)) < 0.5
    for t in range(steps + 1):
        if t % (steps // 10) == 0:
            alive = x.any(1)
            u = x.reshape(reps, L, 3).any(2)
            ext = u.sum(1)[alive].mean() if alive.any() else 0
            dens = x[alive].mean() if alive.any() else 0
            print('t %5d alive %.3f  occupied units (mean over alive) %.1f  density %.4f' % (t, alive.mean(), ext, dens), flush=True)
        x = step(x, nbi, rng)


def life(K, L, reps, seed, maxsteps):
    rng = np.random.default_rng(seed)
    nbi = np.array(tube(K, L))
    x = (rng.random((reps, 3 * L)) < 0.5).astype(np.uint8)
    T = np.zeros(reps, dtype=np.int64)
    alive = np.ones(reps, dtype=bool)
    for t in range(1, maxsteps + 1):
        x = step(x, nbi, rng)
        a2 = x.any(1)
        T[alive & ~a2] = t
        alive &= a2
        if not alive.any():
            break
    d = T[T > 0]
    print('K %d L %d: %d of %d dead by %d; mean T of the dead %.1f; survival at end %.4f' % (K, L, len(d), reps, maxsteps, d.mean() if len(d) else -1, alive.mean()))


if __name__ == '__main__':
    if sys.argv[1] == 'spread':
        spread(*[int(v) for v in sys.argv[2:7]])
    else:
        life(*[int(v) for v in sys.argv[2:7]])
