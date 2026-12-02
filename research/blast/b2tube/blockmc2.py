#!/usr/bin/env python3
"""Monte Carlo evidence for the block statement S(u,T,theta,eps) on the tube (1,1)  [measured; heuristic adversaries
and heuristic worst starts only; this is NOT a proof of S].

Half = u units. Score e(x) of a half = sum over its cells i of a(x_i, k_i), k_i counted INSIDE the half only
(cells outside the half count as dead): a function of the half alone. With mode 'core' the sum runs over the core
cells only (units 2..u-3 of the half, whose six neighbours all lie in the half: there e is the expected number of
live core cells one generation later). H_theta = {e >= theta}. Region = two adjacent halves; the outside (two
units on each side) is overwritten every generation by a policy: dead / alive / coin 1/2 / copy (= the adjacent
edge units) / greedy (per replica and per side, whichever of dead, alive, copy gives the smallest expected number
of live cells in the two edge units of the region one generation later) / tr:<name> (the one-sided optimal
adversaries of train.py, <name> = kill-dead, kill-copy, pop-dead, pop-copy: the left one reads the region's first
four units, the right one its last four).
Starts: left half drawn from a zoo (coins of several densities, blobs, stripes), kept if theta <= e < theta + width;
right half empty / full / coin.
    python3 blockmc2.py u T theta width nstarts reps seed [core|half] [policy,policy,...] [weak]
With 'weak', 20 x nstarts starts are drawn in the score band and the nstarts with the lowest mean score six
generations later (16 replicas each, outside dead, right half empty) are kept: a search for fragile states of H.
"""
import sys
import numpy as np
from tube import A, tube

AT = np.array([[float(x) for x in row] for row in A])


class Region:
    def __init__(self, u, mode='core'):
        self.u = u; self.mode = mode
        self.Lr = Lr = 2 * u + 4
        nbi = np.array(tube(1, Lr + 6))[: 3 * Lr]
        self.nbx = np.where(nbi < 3 * Lr, nbi, 3 * Lr)
        self.lo, self.mid, self.hi = 6, 6 + 3 * u, 6 + 6 * u
        self.coreL = np.arange(self.lo + 6, self.mid - 6)
        self.coreR = np.arange(self.mid + 6, self.hi - 6)
        inL = (nbi >= self.lo) & (nbi < self.mid); inR = (nbi >= self.mid) & (nbi < self.hi)
        self.nbL = np.where(inL, nbi, 3 * Lr)[self.lo:self.mid]
        self.nbR = np.where(inR, nbi, 3 * Lr)[self.mid:self.hi]

    def probs(self, x):
        k = x[:, self.nbx].sum(2)
        return AT[x[:, :3 * self.Lr], k]

    def scores(self, x):
        if self.mode == 'core':
            p = self.probs(x)
            return p[:, self.coreL].sum(1), p[:, self.coreR].sum(1)
        kL = x[:, self.nbL].sum(2); kR = x[:, self.nbR].sum(2)
        return AT[x[:, self.lo:self.mid], kL].sum(1), AT[x[:, self.mid:self.hi], kR].sum(1)

    def run(self, x, T, pol, rng):
        Lr, lo, hi = self.Lr, self.lo, self.hi
        for t in range(T):
            if pol == 'dead':
                x[:, :lo] = 0; x[:, hi:3 * Lr] = 0
            elif pol == 'alive':
                x[:, :lo] = 1; x[:, hi:3 * Lr] = 1
            elif pol == 'coin':
                x[:, :lo] = rng.random((len(x), lo)) < 0.5
                x[:, hi:3 * Lr] = rng.random((len(x), 3 * Lr - hi)) < 0.5
            elif pol.startswith('tr18:'):                    # 18-cell one-sided players of train18.py (successor)
                if not hasattr(self, 'trained18'):
                    import os
                    self.trained18 = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..',
                                                          'scratch', 'blast', 'b2tube', 'policies18.npz'))
                    self.wts18 = (1 << np.arange(18)).astype(np.int64)
                cl = x[:, lo:lo + 18].astype(np.int64) @ self.wts18
                cr = x[:, hi - 18:hi].astype(np.int64) @ self.wts18
                x[:, :lo] = self.trained18[pol[5:] + '-L'][cl]
                x[:, hi:hi + 6] = self.trained18[pol[5:] + '-R'][cr]
            elif pol.startswith('tr:'):
                if not hasattr(self, 'trained'):
                    self.trained = np.load(__file__.replace('blockmc2.py', 'policies.npz'))
                    self.wts = (1 << np.arange(12)).astype(np.int64)
                cl = x[:, lo:lo + 12].astype(np.int64) @ self.wts
                cr = x[:, hi - 12:hi].astype(np.int64) @ self.wts
                x[:, :lo] = self.trained[pol[3:] + '-L'][cl]
                x[:, hi:hi + 6] = self.trained[pol[3:] + '-R'][cr]
            elif pol == 'copy':                     # outside = the adjacent edge units
                x[:, :lo] = x[:, lo:2 * lo]; x[:, hi:3 * Lr] = x[:, hi - 6:hi]
            else:                                   # greedy
                cl = x[:, lo:2 * lo].copy(); cr = x[:, hi - 6:hi].copy()
                best = None
                for cand in ('dead', 'alive', 'copy'):
                    if cand == 'dead':
                        x[:, :lo] = 0; x[:, hi:3 * Lr] = 0
                    elif cand == 'alive':
                        x[:, :lo] = 1; x[:, hi:3 * Lr] = 1
                    else:
                        x[:, :lo] = cl; x[:, hi:3 * Lr] = cr
                    p = self.probs(x)
                    sl = p[:, lo:2 * lo].sum(1); sr = p[:, hi - 6:hi].sum(1)
                    if best is None:
                        bl, br = sl.copy(), sr.copy()
                        ol, orr = x[:, :lo].copy(), x[:, hi:3 * Lr].copy()
                        best = 1
                    else:
                        ml = sl < bl; mr = sr < br
                        ol[ml] = x[:, :lo][ml]; orr[mr] = x[:, hi:3 * Lr][mr]
                        bl[ml] = sl[ml]; br[mr] = sr[mr]
                x[:, :lo] = ol; x[:, hi:3 * Lr] = orr
            x[:, 3 * Lr:] = 0
            p = self.probs(x)
            x[:, :3 * Lr] = rng.random(p.shape) < p
        return x


def zoo(u, n, rng):
    """n candidate states of a half (3u cells)"""
    N = 3 * u
    out = np.zeros((n, N), dtype=np.uint8)
    for i in range(n):
        kind = rng.integers(5)
        if kind == 0:                                # coin
            out[i] = rng.random(N) < rng.uniform(0.05, 0.95)
        elif kind == 1:                              # one blob of coins
            a = rng.integers(0, N - 3); b = rng.integers(a + 3, N + 1)
            out[i, a:b] = rng.random(b - a) < rng.uniform(0.2, 1.0)
        elif kind == 2:                              # blob plus sparse dust
            a = rng.integers(0, N - 3); b = rng.integers(a + 3, min(N, a + 12) + 1)
            out[i, a:b] = 1
            out[i] |= (rng.random(N) < rng.uniform(0, 0.3)).astype(np.uint8)
        elif kind == 3:                              # one orientation only, or two
            o = rng.integers(3)
            out[i, o::3] = rng.random(u) < rng.uniform(0.2, 1.0)
            if rng.random() < 0.5:
                o2 = (o + 1 + rng.integers(2)) % 3
                out[i, o2::3] = rng.random(u) < rng.uniform(0.1, 1.0)
        else:                                        # crowded with holes
            out[i] = rng.random(N) < rng.uniform(0.7, 1.0)
    return out


if __name__ == '__main__':
    u, T = int(sys.argv[1]), int(sys.argv[2])
    theta, width = float(sys.argv[3]), float(sys.argv[4])
    nstarts, reps, seed = [int(v) for v in sys.argv[5:8]]
    rng = np.random.default_rng(seed)
    mode = sys.argv[8] if len(sys.argv) > 8 else 'core'
    POLS = sys.argv[9].split(',') if len(sys.argv) > 9 else ['dead', 'alive', 'coin', 'copy', 'greedy']
    WEAK = len(sys.argv) > 10 and sys.argv[10] == 'weak'
    nstarts0 = nstarts
    if WEAK:
        nstarts = 20 * nstarts
    R = Region(u, mode)
    # collect near-threshold starts
    keep = []
    tries = 0
    while len(keep) < nstarts and tries < 400:
        cand = zoo(u, 20000, rng); tries += 1
        x = np.zeros((len(cand), 3 * R.Lr + 18), dtype=np.uint8)
        x[:, R.lo:R.mid] = cand
        eL, _ = R.scores(x)
        sel = cand[(eL >= theta) & (eL < theta + width)]
        keep.extend(list(sel[: nstarts - len(keep)]))
    starts = np.array(keep)
    if WEAK:
        x = np.zeros((len(starts) * 16, 3 * R.Lr + 18), dtype=np.uint8)
        x[:, R.lo:R.mid] = np.repeat(starts, 16, axis=0)
        x = R.run(x, 6, 'dead', rng)
        e6 = R.scores(x)[0].reshape(len(starts), 16).mean(1)
        starts = starts[np.argsort(e6)[:nstarts0]]
        print('weak selection: kept the %d of %d band starts with the lowest mean score after 6 generations (%.2f to %.2f)'
              % (len(starts), len(e6), np.sort(e6)[0], np.sort(e6)[nstarts0 - 1]))
    print('mode %s; ' % mode + 'u %d T %d theta %.2f: %d starts with score in [theta, theta+%.2f) (from %d candidates)' % (u, T, theta, len(starts), width, tries * 20000))
    worst = (0.0, None); tot = []; pooled = []; allf = []
    for rs in ('empty', 'full', 'coin'):
        for pol in POLS:
            x = np.zeros((len(starts) * reps, 3 * R.Lr + 18), dtype=np.uint8)
            x[:, R.lo:R.mid] = np.repeat(starts, reps, axis=0)
            if rs == 'full':
                x[:, R.mid:R.hi] = 1
            elif rs == 'coin':
                x[:, R.mid:R.hi] = rng.random((len(x), 3 * u)) < 0.5
            x = R.run(x, T, pol, rng)
            eL, eR = R.scores(x)
            pooled.append(np.concatenate([eL, eR]))
            fail = ~((eL >= theta) & (eR >= theta))
            f = fail.reshape(len(starts), reps).mean(1)
            j = int(f.argmax())
            tot.append(f.mean())
            print('right %-5s outside %-12s: mean failure %.4f, largest over starts %.4f (start %d, live %d)' % (rs, pol, f.mean(), f.max(), j, starts[j].sum()), flush=True)
            for jj in np.argsort(-f)[:3]:
                allf.append((f[jj], rs, pol, int(jj)))
            if f.max() > worst[0]:
                worst = (f.max(), (rs, pol, ''.join(map(str, starts[j]))))
    pooled = np.concatenate(pooled)
    qs = [0.5, 2, 4, 5, 6, 8, 10, 12, 14]
    print('pooled law of the score at time T: P(e < q) for q =', qs, ':', ' '.join('%.4f' % (pooled < q).mean() for q in qs))
    print('WORST failure frequency %.4f (reps %d per start, so its own noise is about %.3f) at %s' % (worst[0], reps, (worst[0] * (1 - worst[0]) / reps) ** 0.5, worst[1]))
    print('MEAN failure over starts and policies %.4f' % np.mean(tot))
    # the five worst (start, scenario) pairs again, with fresh randomness and 2000 replicas (removes the selection bias)
    reps2 = 2000
    for f0, rs, pol, j in sorted(allf, reverse=True)[:5]:
        x = np.zeros((reps2, 3 * R.Lr + 18), dtype=np.uint8)
        x[:, R.lo:R.mid] = starts[j]
        if rs == 'full':
            x[:, R.mid:R.hi] = 1
        elif rs == 'coin':
            x[:, R.mid:R.hi] = rng.random((reps2, 3 * u)) < 0.5
        x = R.run(x, T, pol, rng)
        eL, eR = R.scores(x)
        f1 = 1 - ((eL >= theta) & (eR >= theta)).mean()
        print('RERUN start %3d right %-5s outside %-12s: first pass %.4f, fresh %d replicas %.4f +- %.4f   left half %s'
              % (j, rs, pol, f0, reps2, f1, (f1 * (1 - f1) / reps2) ** 0.5, ''.join(map(str, starts[j]))), flush=True)
