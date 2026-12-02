#!/usr/bin/env python3
"""Monte Carlo for the block statement S(u,T,H,eps) on the tube (1,1)  [measured; heuristic adversaries only].

Region: 2u units; two extra units on each side hold the outside, overwritten every generation by a fixed policy
(dead / alive / coin). H = {m <= live cells of the half <= M}. Start: left half = a uniformly random state with
exactly c live cells (c = m..M scanned), right half = empty / full / coin.
    python3 blockmc.py u T m M reps seed
Prints the failure frequency (not both halves in H at time T) for every (outside, right start, c).
"""
import sys
import numpy as np
from tube import A, tube

AT = np.array([[float(x) for x in row] for row in A])


def run(u, T, m, M, reps, seed, cs=None, verbose=True):
    rng = np.random.default_rng(seed)
    Lr = 2 * u + 4
    nbi = np.array(tube(1, Lr + 6))[: 3 * Lr]          # a long ring; only units 0..Lr-1 are used, wrap never reached
    # units 0,1 and Lr-2,Lr-1 are the outside; the region is units 2..Lr-3
    nb_ok = (nbi < 3 * Lr)
    lo, mid, hi = 6, 6 + 3 * u, 6 + 6 * u
    worst = 0.0
    out = []
    for c in (cs if cs is not None else range(m, M + 1)):
        for rs in ('empty', 'full', 'coin'):
            for pol in ('dead', 'alive', 'coin'):
                x = np.zeros((reps, 3 * Lr + 18), dtype=np.uint8)
                # left half: exactly c live cells
                idx = np.argsort(rng.random((reps, 3 * u)), axis=1)[:, :c]
                np.put_along_axis(x[:, lo:mid], idx, 1, axis=1)
                if rs == 'full':
                    x[:, mid:hi] = 1
                elif rs == 'coin':
                    x[:, mid:hi] = rng.random((reps, 3 * u)) < 0.5
                for t in range(T):
                    if pol == 'dead':
                        x[:, :lo] = 0; x[:, hi:3 * Lr] = 0
                    elif pol == 'alive':
                        x[:, :lo] = 1; x[:, hi:3 * Lr] = 1
                    else:
                        x[:, :lo] = rng.random((reps, lo)) < 0.5
                        x[:, hi:3 * Lr] = rng.random((reps, 3 * Lr - hi)) < 0.5
                    x[:, 3 * Lr:] = 0
                    k = x[:, np.where(nb_ok, nbi, 3 * Lr)].sum(2)
                    p = AT[x[:, :3 * Lr], k]
                    x[:, :3 * Lr] = rng.random(p.shape) < p
                nl = x[:, lo:mid].sum(1); nr = x[:, mid:hi].sum(1)
                ok = (nl >= m) & (nl <= M) & (nr >= m) & (nr <= M)
                f = 1 - ok.mean()
                out.append((c, rs, pol, f))
                worst = max(worst, f)
                if verbose:
                    print('c %2d right %-5s outside %-5s fail %.4f' % (c, rs, pol, f), flush=True)
    print('u %d T %d H=[%d,%d] reps %d: worst failure frequency %.4f' % (u, T, m, M, reps, worst), flush=True)
    return worst, out


if __name__ == '__main__':
    u, T, m, M, reps, seed = [int(v) for v in sys.argv[1:7]]
    cs = [int(v) for v in sys.argv[7].split(',')] if len(sys.argv) > 7 else None
    run(u, T, m, M, reps, seed, cs)
