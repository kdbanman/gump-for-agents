#!/usr/bin/env python3
"""Monte Carlo for the block statement S(u,T,H,eps) on the tube (1,1)  [measured; heuristic adversaries only].

Region: 2u units; two extra units on each side hold the outside, overwritten every generation by a fixed policy
(dead / alive / coin of density 1/2). H = {m <= live cells of the half <= M}. Start: left half with exactly c live
cells, placed 'rand' (uniform), 'outer' (the c cells nearest the outside), 'inner' (nearest the other half) or
'spread' (every (3u/c)-th cell); right half empty / full / coin.
    python3 blockmc.py u T reps seed c1,c2,...  [m,M;m,M;...]
Prints, for each window [m,M] and each start in H, the largest failure frequency (not both halves in H at time T).
"""
import sys
import numpy as np
from tube import A, tube

AT = np.array([[float(x) for x in row] for row in A])


def simulate(u, T, reps, rng, c, place, rs, pol):
    Lr = 2 * u + 4
    nbi = np.array(tube(1, Lr + 6))[: 3 * Lr]
    nbx = np.where(nbi < 3 * Lr, nbi, 3 * Lr)
    lo, mid, hi = 6, 6 + 3 * u, 6 + 6 * u
    x = np.zeros((reps, 3 * Lr + 18), dtype=np.uint8)
    if place == 'rand':
        idx = np.argsort(rng.random((reps, 3 * u)), axis=1)[:, :c]
        np.put_along_axis(x[:, lo:mid], idx, 1, axis=1)
    elif place == 'outer':
        x[:, lo:lo + c] = 1
    elif place == 'inner':
        x[:, mid - c:mid] = 1
    else:
        x[:, lo + (np.arange(c) * 3 * u) // c] = 1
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
        k = x[:, nbx].sum(2)
        p = AT[x[:, :3 * Lr], k]
        x[:, :3 * Lr] = rng.random(p.shape) < p
    return x[:, lo:mid].sum(1), x[:, mid:hi].sum(1)


if __name__ == '__main__':
    u, T, reps, seed = [int(v) for v in sys.argv[1:5]]
    cs = [int(v) for v in sys.argv[5].split(',')]
    wins = [tuple(int(v) for v in w.split(',')) for w in sys.argv[6].split(';')]
    rng = np.random.default_rng(seed)
    worst = {w: (0.0, None) for w in wins}
    hist = np.zeros(3 * u + 1)
    for c in cs:
        for place in ('rand', 'outer', 'inner', 'spread'):
            for rs in ('empty', 'full', 'coin'):
                for pol in ('dead', 'alive', 'coin'):
                    nl, nr = simulate(u, T, reps, rng, c, place, rs, pol)
                    hist += np.bincount(nl, minlength=3 * u + 1) + np.bincount(nr, minlength=3 * u + 1)
                    for (m, M) in wins:
                        if m <= c <= M:
                            f = 1 - ((nl >= m) & (nl <= M) & (nr >= m) & (nr <= M)).mean()
                            if f > worst[(m, M)][0]:
                                worst[(m, M)] = (f, (c, place, rs, pol))
    hist /= hist.sum()
    print('u %d T %d reps %d: law of the live count of a half at time T (all runs pooled):' % (u, T, reps))
    print(' '.join('%d:%.3f' % (i, h) for i, h in enumerate(hist) if h > 0.0005))
    for w in wins:
        print('H=[%d,%d]: worst failure frequency %.4f at start %s' % (w[0], w[1], worst[w][0], worst[w][1]), flush=True)
