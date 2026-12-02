#!/usr/bin/env python3
"""Rigorous upper bounds for the game of PROOF.md section 2 on a 4-unit segment (12 cells) of the tube (1,1), in
exact integer arithmetic with upward rounding (Proposition L of PROOF.md).

Every probability is an integer over DEN = 31250 (tube.py); every number v handled below is stored as an int64
V >= v * 2^28, every product is rounded UP after the shift, and all operations are sums and products of
non-negative numbers, so each printed value is a true upper bound of the game value
    Vbar_T(x) >= V_T(x) = max over adaptive adversaries of P(the segment is empty at time T | start x).
(No int64 overflow: every sum has at most 32 terms, each a product of two numbers <= 2^28 (1 + 2^-20); asserted.)
The graph, the action lists and the index bookkeeping are imported from game.py; `--mc` compares game.py's
float tables for the fixed outsides 'dead' and 'alive' with a direct simulation.
`--brute` recomputes V_1, V_2, V_3 at 40 random states by brute force over all 2^10 outside patterns, with the
neighbour counts taken directly from geom.py's ring, in exact Fractions for V_1 and float64 after.
    python3 gameup.py Tmax          python3 gameup.py --mc          python3 gameup.py --brute
"""
import sys
import numpy as np
import game as g
from tube import ANUM
from tube import DEN

SH = 28
S = 1 << SH
N, n, xs, bit, kin = g.N, g.n, g.xs, g.bit, g.kin
AN = np.array(ANUM, dtype=np.int64)
PUP = -((-AN * S) // DEN)                         # ceil(a * S)
QUP = -((-(DEN - AN) * S) // DEN)                 # ceil((1 - a) * S)


def up(prod):
    return (prod + (S - 1)) >> SH


def side(cells, incs):
    vec = np.full((N, len(incs), 1 << len(cells)), S, dtype=np.int64)
    pat = np.arange(1 << len(cells))
    for a, inc in enumerate(incs):
        for j, i in enumerate(cells):
            p = PUP[bit[i], kin[i] + inc[j]]; q = QUP[bit[i], kin[i] + inc[j]]
            b = (pat >> j) & 1
            vec[:, a, :] = up(vec[:, a, :] * np.where(b[None, :] == 1, p[:, None], q[:, None]))
    return vec


if __name__ == '__main__':
    if sys.argv[1] == '--mc':
        rng = np.random.default_rng(11)
        ATf = g.AT
        Lr = g.w + 4
        from tube import tube
        nbi = np.array(tube(1, Lr + 6))[:3 * Lr]
        nbx = np.where(nbi < 3 * Lr, nbi, 3 * Lr)
        for pol in ('dead', 'alive'):
            V = (xs == 0).astype(np.float64)
            vals = {}
            for T in range(1, 11):
                M = g.table(V); V = M[xs, g.pol[pol][1], g.pol[pol][0]]
                vals[T] = V[sum(1 << (3 * b) for b in range(g.w))]
            reps = 400000
            x = np.zeros((reps, 3 * Lr + 18), dtype=np.uint8)
            x[:, 6:6 + 3 * g.w:3] = 1                                   # all X of the segment
            for T in range(1, 11):
                x[:, :6] = (pol == 'alive'); x[:, 6 + 3 * g.w:3 * Lr] = (pol == 'alive'); x[:, 3 * Lr:] = 0
                k = x[:, nbx].sum(2)
                x[:, :3 * Lr] = rng.random((reps, 3 * Lr)) < ATf[x[:, :3 * Lr], k]
                if T in (2, 5, 10):
                    f = 1 - x[:, 6:6 + 3 * g.w].any(1).mean()
                    print('outside %-5s T %2d: P(empty) from all-X, game.py %.5f, simulation %.5f +- %.5f'
                          % (pol, T, vals[T], f, (f * (1 - f) / reps) ** 0.5))
        sys.exit()
    if sys.argv[1] == '--brute':
        import itertools
        from fractions import Fraction as Fr
        from tube import A as AF, tube
        w = g.w
        ringnb = tube(1, w + 10)
        cells = [3 * (b + g.OFF) + o for b in range(w) for o in range(3)]
        outs = sorted({j for c in cells for j in ringnb[c] if j not in cells})
        assert len(outs) == 10
        Vs = [(xs == 0).astype(np.float64)]
        for T in range(3):
            Vs.append(g.table(Vs[-1]).reshape(N, -1).max(1))
        rng = np.random.default_rng(2)
        worst = 0.0
        for x in [int(v) for v in rng.integers(1, N, 40)]:
            state = {c: (x >> i) & 1 for i, c in enumerate(cells)}
            best = [0.0, 0.0, 0.0]; best1 = Fr(0)
            for z in itertools.product((0, 1), repeat=10):
                st = dict(state); st.update(zip(outs, z))
                ks = [sum(st.get(j, 0) for j in ringnb[c]) for c in cells]
                pf = [AF[state[c]][k] for c, k in zip(cells, ks)]
                p = np.array([float(v) for v in pf])
                e1 = Fr(1)
                for v in pf:
                    e1 *= (1 - v)                                # P(empty next) exactly
                best1 = max(best1, e1)
                for T in range(3):
                    W = Vs[T].copy()
                    for i in range(n - 1, -1, -1):
                        h = len(W) // 2
                        W = W[:h] * (1 - p[i]) + W[h:] * p[i]
                    best[T] = max(best[T], W[0])
            assert abs(float(best1) - Vs[1][x]) < 1e-12
            worst = max(worst, max(abs(best[T] - Vs[T + 1][x]) for T in range(3)))
        print('brute force over the 1024 outside patterns at 40 random states: V_1 equals the exact Fraction to 1e-12; '
              'largest |brute - table| for V_1, V_2, V_3: %.2e' % worst)
        sys.exit()
    Tmax = int(sys.argv[1])
    Lv = side(g.Lcells, g.incL); Rv = side(g.Rcells, g.incR)
    pI = [PUP[bit[i], kin[i]] for i in g.interior]; qI = [QUP[bit[i], kin[i]] for i in g.interior]
    V = np.where(xs == 0, S, 0).astype(np.int64)
    allX = sum(1 << (3 * b) for b in range(g.w))
    print('segment of %d units (%d cells), %d x %d actions; upper bounds, scale 2^-%d' % (g.w, n, len(g.incL), len(g.incR), SH))
    print('  T   Vbar_T(all-X)   min over non-empty x of Vbar_T(x)')
    for T in range(1, Tmax + 1):
        Vp = V[g.inv]
        Vn = np.empty(N, dtype=np.int64)
        ch = 1 << 9
        for a0 in range(0, N, ch):
            W = np.broadcast_to(Vp, (ch, N)).copy()
            for t in range(len(g.interior) - 1, -1, -1):
                half = W.shape[1] // 2
                W = up(W[:, :half] * qI[t][a0:a0 + ch, None] + W[:, half:] * pI[t][a0:a0 + ch, None])
            W = W.reshape(ch, 32, 32)
            assert W.max() <= S + (S >> 20)
            A1 = np.matmul(Rv[a0:a0 + ch], W)
            assert A1.max() < (1 << 62) and A1.min() >= 0
            A1 = up(A1)
            A2 = np.matmul(A1, Lv[a0:a0 + ch].transpose(0, 2, 1))
            assert A2.max() < (1 << 62) and A2.min() >= 0
            Vn[a0:a0 + ch] = up(A2).reshape(ch, -1).max(1)
        V = np.minimum(Vn, S)                                   # a probability is at most 1
        if T <= 6 or T % 2 == 0:
            print('%3d   %.7f       %.7f' % (T, -(-int(V[allX]) * 10**7 // S) / 1e7, -(-int(V[1:].min()) * 10**7 // S) / 1e7), flush=True)
