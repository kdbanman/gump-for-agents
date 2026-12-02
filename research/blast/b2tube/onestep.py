#!/usr/bin/env python3
"""Probe of route 1 of PROOF.md section 6 (a one-step comparison with a monotone automaton)  [exact up to float64].

Blocks of w units of the tube (1,1) (w = 3: 512 states). For a set H of block states ("good"), the bulk
persistence it certifies in ONE generation is

    p(H) = min over x in H, over left-neighbour states in H and right-neighbour states in H, of P(X'_block in H),

where the neighbours enter only through the five cells of each that touch the block. A monotone minorant whose
top class is H cannot keep a block good, between good neighbours, with probability above p(H).
The script takes several starting sets (all non-empty states; states with a live cell in each end unit; states with
block score >= theta) and prunes: H <- {x in H : min over neighbours in H of P(X' in H | x) >= p} until stable.
pi = empirical law of a block in the living tube (L = 60, 4000 generations after 300).
    python3 onestep.py [w]
"""
import sys
import numpy as np
from tube import A, tube

AT = np.array([[float(x) for x in row] for row in A])
w = int(sys.argv[1]) if len(sys.argv) > 1 else 3
n = 3 * w
N = 1 << n
Lr = w + 4
nb = np.array(tube(1, Lr + 6))                 # units 0..Lr-1 used: block = units 2..w+1
blk = [3 * (2 + b) + o for b in range(w) for o in range(3)]          # ring cells of the block, in block order
# outside cells that touch the block (five on each side)
outL = sorted({j for i in blk for j in nb[i] if j < 6})
outR = sorted({j for i in blk for j in nb[i] if j >= 3 * (w + 2) and j < 3 * Lr})
assert len(outL) == 5 and len(outR) == 5, (outL, outR)
# configuration code: x (n bits) | l (5 bits) << n | r (5 bits) << (n+5)
NC = 1 << (n + 10)
cfg = np.arange(NC, dtype=np.int64)
pos = {c: i for i, c in enumerate(blk)}
pos.update({c: n + i for i, c in enumerate(outL)})
pos.update({c: n + 5 + i for i, c in enumerate(outR)})
p_alive = np.zeros((n, NC), dtype=np.float32)
for i, c in enumerate(blk):
    k = np.zeros(NC, dtype=np.int64)
    for j in nb[c]:
        k += (cfg >> pos[j]) & 1
    p_alive[i] = AT[(cfg >> i) & 1, k]


def prob_in(H):
    """P(X' in H | configuration), for all configurations (float32 accumulate in float64 chunks)"""
    out = np.empty(NC, dtype=np.float64)
    h = H.astype(np.float64)
    ch = 1 << 14
    for a in range(0, NC, ch):
        W = np.broadcast_to(h, (ch, N)).copy()
        for i in range(n - 1, -1, -1):          # contract the highest remaining bit
            half = W.shape[1] // 2
            pi = p_alive[i, a:a + ch].astype(np.float64)[:, None]
            W = W[:, :half] * (1 - pi) + W[:, half:] * pi
        out[a:a + ch] = W[:, 0]
    return out


def edge_patterns(H):
    """five-bit patterns shown to the block by a left neighbour in H, and by a right neighbour in H"""
    xs = np.nonzero(H)[0]
    # the left neighbour is the block translated by -w units: cell c of the ring is its cell c + 3w
    L = np.zeros(len(xs), dtype=np.int64); R = np.zeros(len(xs), dtype=np.int64)
    for i, c in enumerate(outL):
        L |= ((xs >> pos[c + 3 * w]) & 1) << i
    for i, c in enumerate(outR):
        R |= ((xs >> pos[c - 3 * w]) & 1) << i
    return np.unique(L), np.unique(R)


def certified(H):
    P = prob_in(H).reshape(32, 32, N)            # [r, l, x]
    Ls, Rs = edge_patterns(H)
    m = P[np.ix_(Rs, Ls)].min(axis=(0, 1))
    return m, len(Ls), len(Rs)


def prune(H, p):
    H = H.copy()
    while H.any():
        m, nl, nr = certified(H)
        H2 = H & (m >= p)
        if (H2 == H).all():
            return H, m[H].min(), nl, nr
        H = H2
    return H, 0.0, 0, 0


def block_law():
    rng = np.random.default_rng(3)
    L = 60
    nbi = np.array(tube(1, L))
    x = (rng.random((64, 3 * L)) < 0.5).astype(np.uint8)
    cnt = np.zeros(N)
    wts = 1 << np.arange(n)
    for t in range(4300):
        k = x[:, nbi].sum(2)
        x = (rng.random(x.shape) < AT[x, k]).astype(np.uint8)
        if t >= 300 and t % 5 == 0:
            alive = x.any(1)
            for b0 in range(0, L - w + 1, w):
                codes = x[alive][:, 3 * b0:3 * b0 + n].astype(np.int64) @ wts
                cnt += np.bincount(codes, minlength=N)
    return cnt / cnt.sum()


if __name__ == '__main__':
    pi = block_law()
    xs = np.arange(N)
    bits = np.array([(xs >> i) & 1 for i in range(n)])
    # block score with outside dead: sum of alive probabilities
    score = p_alive[:, :N].astype(np.float64).sum(0)             # l = r = 0
    endL = bits[0:3].any(0); endR = bits[n - 3:n].any(0)
    seeds = {'all non-empty': xs > 0,
             'a live cell in each end unit': endL & endR}
    for th in (2.0, 3.0, 4.0):
        seeds['score >= %.0f' % th] = (score >= th) & (xs > 0)
        seeds['score >= %.0f and both end units live' % th] = (score >= th) & endL & endR
    print('w = %d (%d cells): pi(non-empty) = %.4f' % (w, n, pi[1:].sum()))
    for name, H0 in seeds.items():
        m, nl, nr = certified(H0)
        print('%-40s |H| %4d pi(H) %.3f: certified one-step persistence p(H) = %.4f (edge patterns %d, %d)'
              % (name, H0.sum(), pi[H0].sum(), m[H0].min(), nl, nr), flush=True)
        for p in (0.3, 0.5, 0.6, 0.7, 0.8):
            H, pm, nl, nr = prune(H0, p)
            print('    pruned at p = %.1f: |H| %4d pi(H) %.3f p(H) %.4f (edge patterns %d, %d)' % (p, H.sum(), pi[H].sum(), pm, nl, nr), flush=True)
            if not H.any():
                break
