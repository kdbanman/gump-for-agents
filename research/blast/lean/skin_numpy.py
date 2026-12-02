#!/usr/bin/env python3
"""Floating-point numbers for the skin chains, to set beside the kernel-checked ones (`notes/skin.md`).

    python3 research/blast/lean/skin_numpy.py            # the certified skins and the 3-cell comparisons (seconds)
    python3 research/blast/lean/skin_numpy.py --long     # adds 12 real cells and 9-cell faces at d = 1 (tens of
                                                         # minutes: 4096-state eigenproblems, up to 2^18 coin patterns)
    python3 research/blast/lean/skin_numpy.py --still    # one-layer still lifes of small faces (all coins tails)

For each skin (coins of bias 21/50): the eigenvalue of the chain killed at the face's death and of the chain
killed at the empty skin, ln tau = -ln(1 - lambda), the number of states from which the dead face cannot be
reached at all, and for d = 1 the dice surrogate's value on the same face at the same bias (each cell's coin
neighbours made private: the product of the skin's one-cell marginals).
[measured]: numpy eigenvalues of the dense kernel; nothing here is checked by Lean.
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skin_lib as sl

NUM, DEN = 21, 50


def top(Q):
    return float(max(np.linalg.eigvals(Q).real)) if len(Q) else 0.0


def study(name, real, coin, red, F):
    nbR, nbC = sl.tables(real, coin, red)
    A = len(real)
    used = sl.used_coins(nbC, len(coin))
    remap = {j: k for k, j in enumerate(used)}
    nbC = [[remap[j] for j in l] for l in nbC]
    M = len(used)
    if A + M > 25:
        print(f'{name}: A={A}, coins read={M}: too large for this script'); return
    n = 1 << A
    P = np.zeros((n, n))
    wts = np.array(sl.weights(M, NUM, DEN), dtype=float) / float(DEN) ** M
    reach = np.zeros((n, n), dtype=bool)
    X = np.arange(n, dtype=np.int64)
    step = 1 << min(M, 12)
    for w0 in range(0, 1 << M, step):
        W = np.arange(w0, min(w0 + step, 1 << M), dtype=np.int64)
        out = np.zeros((n, len(W)), dtype=np.int64)
        for i in range(A):
            cnt = np.zeros((n, len(W)), dtype=np.int64)
            for j in nbR[i]:
                cnt += ((X >> j) & 1)[:, None]
            for j in nbC[i]:
                cnt += ((W >> j) & 1)[None, :]
            s = ((X >> i) & 1)[:, None]
            alive = np.where(s == 1, (cnt >= 3) & (cnt <= 5), (cnt == 4) | (cnt == 5))
            out |= alive.astype(np.int64) << i
        for k in range(len(W)):
            np.add.at(P, (X, out[:, k]), wts[w0 + k])
    face = np.array([x for x in range(n) if x % (1 << F) != 0])
    live = np.arange(1, n)
    lf, le = top(P[np.ix_(face, face)]), top(P[np.ix_(live, live)])
    # states from which the dead face has probability 0 for ever
    ok = np.zeros(n, dtype=bool); ok[[x for x in range(n) if x % (1 << F) == 0]] = True
    while True:
        new = ok | ((P[:, ok] > 0).any(axis=1))
        if (new == ok).all():
            break
        ok = new
    line = (f'{name}: A={A} coins read={M} face-killed: living {len(face)}, lambda {lf:.13f}, '
            f'ln tau {-np.log(1 - lf) if lf < 1 else float("inf"):.10f}; killed at the empty skin: lambda {le:.13f}; '
            f'states that never reach a dead face: {int((~ok).sum())}')
    if F == A:
        # the dice surrogate on the same face: independent cells with the skin's one-cell marginals
        marg = np.zeros((n, A))
        for i in range(A):
            marg[:, i] = P[:, [y for y in range(n) if (y >> i) & 1]].sum(axis=1)
        Pd = np.ones((n, n))
        for i in range(A):
            bit = (X >> i) & 1
            Pd *= np.where(bit[None, :] == 1, marg[:, i][:, None], 1 - marg[:, i][:, None])
        ld = top(Pd[1:, 1:])
        tv = 0.5 * np.abs(P - Pd).sum(axis=1).max()
        line += f'; dice at the same bias: lambda {ld:.13f}, ln tau {-np.log(1 - ld):.10f}, max TV of a row {tv:.4f}'
    print(line, flush=True)


def still(name, real, coin, red):
    """the non-empty states of a one-layer skin that are fixed when every coin shows tails."""
    nbR, _ = sl.tables(real, coin, red)
    A = len(real)
    X = np.arange(1 << A, dtype=np.int64)
    out = np.zeros(1 << A, dtype=np.int64)
    for i in range(A):
        cnt = np.zeros(1 << A, dtype=np.int64)
        for j in nbR[i]:
            cnt += (X >> j) & 1
        s = (X >> i) & 1
        alive = np.where(s == 1, (cnt >= 3) & (cnt <= 5), (cnt == 4) | (cnt == 5))
        out |= alive.astype(np.int64) << i
    fixed = np.where((out == X) & (X > 0))[0]
    print(f'{name}: {A} cells, {len(fixed)} one-layer still lifes', flush=True)
    for f in fixed[:3]:
        print('   ', [real[i] for i in range(A) if (f >> i) & 1])


if __name__ == '__main__':
    if '--still' in sys.argv:
        still('hull R=5 face', *sl.hull(5, 1))
        still('torus (2,0),(0,2)', *sl.wrapped(2, 0, 2, 1))
        still('torus (1,1),(0,3)', *sl.wrapped(1, 1, 3, 1))
        still('torus (1,0),(0,3)', *sl.wrapped(1, 0, 3, 1))
        sys.exit(0)
    for d in (1, 2, 3):
        study(f'torus (1,0),(0,1) d={d}', *sl.wrapped(1, 0, 1, d), F=3)
    study('hull R=1 d=1', *sl.hull(1, 1), F=3)
    study('hull R=1 d=2 (no coins)', *sl.hull(1, 2), F=3)
    if '--long' in sys.argv:
        study('torus (1,0),(0,1) d=4', *sl.wrapped(1, 0, 1, 4), F=3)
        for (H, K, D) in ((1, 0, 2), (1, 1, 2)):
            for d in (1, 2):
                study(f'torus ({H},{K}),(0,{D}) d={d}', *sl.wrapped(H, K, D, d), F=3 * H * D)
        study('torus (1,0),(0,3) d=1', *sl.wrapped(1, 0, 3, 1), F=9)
        study('torus (1,1),(0,3) d=1', *sl.wrapped(1, 1, 3, 1), F=9)
        study('hull R=3 d=1', *sl.hull(3, 1), F=9)
