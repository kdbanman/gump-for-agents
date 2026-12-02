#!/usr/bin/env python3
"""Rigorous certificate for the block statement S(u, T, H, eps) of PROOF.md section 3 (PROOF2.md), on a segment of
w = 2u units of a tube (Hh,K),(0,L), at rational coin densities (rho1, rho2), in integer arithmetic with upward
rounding (the method of gameup.py, generalised).

Every a(s,k) is an exact Fraction (game2.alive_table on Fractions). A number v in [0, 1] is carried as an int64
V >= v * 2^SH. Rounding directions, every one UP:
  - p = a(s,k) and q = 1 - a(s,k) are stored as ceil(p * 2^SH), ceil(q * 2^SH) (separately: p~ + q~ >= 1);
  - a product of two carried numbers A*B (both >= 0) is stored as ceil(A*B / 2^SH);
  - a sum of carried numbers is exact (int64; overflow excluded by assertions);
  - the max over actions is exact; a carried value above 2^SH is replaced by 2^SH (every true value is <= 1).
Every operation is monotone and maps upper bounds to upper bounds, so by induction on s the stored V_s(x) is an
upper bound of the true game value V^f_s(x) = max over adaptive adversaries of E[f(X_s) | X_0 = x], for
f = f_H = 1[left half not in H or right half not in H] (V_0 = 2^SH * f exactly).
The certificate is the inequality V_T(x) * eps_den <= eps_num * 2^SH, checked in exact integers, for every x
with a half in H.

The geometry (exposed cells, distinct action vectors, the bit permutation) comes from game2.Game; `--brute`
recomputes V_1 at random states in exact Fractions by brute force over ALL outside patterns, with neighbour counts
read directly from geom.py's ring, and compares with the float table of game2 (a check of that bookkeeping).

    python3 certify.py w K Hh T eps rho1 rho2 Hlist      (eps, rho as fractions like 9/100; Hlist = comma-separated
                                                        half-states, or 'find' = game2.largest_H in floats first)
    python3 certify.py --brute w K Hh rho1 rho2 nstates
"""
import sys, itertools
from fractions import Fraction as Fr
import numpy as np
import game2

SH = 28
S = 1 << SH


def up(prod):
    return (prod + (S - 1)) >> SH


class IntGame:
    def __init__(self, G, table):
        self.G = G
        AN = [[Fr(v) for v in row] for row in table]
        self.PUP = np.array([[-((-v.numerator * S) // v.denominator) for v in row] for row in AN], dtype=np.int64)
        self.QUP = np.array([[-((-(v.denominator - v.numerator) * S) // v.denominator) for v in row] for row in AN],
                            dtype=np.int64)
        assert (self.PUP >= 0).all() and (self.QUP >= 0).all() and (self.PUP <= S).all() and (self.QUP <= S).all()
        self.Lv = self.side(G.Lcells, G.incL)
        self.Rv = self.side(G.Rcells, G.incR)
        bit, kin = G.bit, G.kin
        self.pI = [self.PUP[bit[i], kin[i]] for i in G.interior]
        self.qI = [self.QUP[bit[i], kin[i]] for i in G.interior]

    def side(self, cells, incs):
        G = self.G
        vec = np.full((G.N, len(incs), 1 << len(cells)), S, dtype=np.int64)
        pat = np.arange(1 << len(cells))
        for a, inc in enumerate(incs):
            for j, i in enumerate(cells):
                p = self.PUP[G.bit[i], G.kin[i] + inc[j]]; q = self.QUP[G.bit[i], G.kin[i] + inc[j]]
                b = (pat >> j) & 1
                vec[:, a, :] = up(vec[:, a, :] * np.where(b[None, :] == 1, p[:, None], q[:, None]))
        return vec

    def step(self, V, ch=1 << 9):
        G = self.G
        N = G.N
        nL, nR = len(G.Lcells), len(G.Rcells)
        Vp = V[G.inv]
        Vn = np.empty(N, dtype=np.int64)
        for a0 in range(0, N, ch):
            W = np.broadcast_to(Vp, (min(ch, N - a0), N)).copy()
            for t in range(len(G.interior) - 1, -1, -1):
                half = W.shape[1] // 2
                W = up(W[:, :half] * self.qI[t][a0:a0 + ch, None] + W[:, half:] * self.pI[t][a0:a0 + ch, None])
            W = W.reshape(-1, 1 << nR, 1 << nL)
            assert W.max() <= S + (S >> 16)
            A1 = np.matmul(self.Rv[a0:a0 + ch], W)
            assert A1.max() < (1 << 62) and A1.min() >= 0
            A1 = up(A1)
            A2 = np.matmul(A1, self.Lv[a0:a0 + ch].transpose(0, 2, 1))
            assert A2.max() < (1 << 62) and A2.min() >= 0
            Vn[a0:a0 + ch] = up(A2).reshape(len(W), -1).max(1)
        return np.minimum(Vn, S)


def brute(w, K, Hh, r1, r2, nstates, seed=5):
    """V_1 for f = 1[some half empty] at random states: exact Fractions over all outside patterns vs game2's floats"""
    tab = game2.alive_table(r1, r2)
    G = game2.Game(w, K, [[float(v) for v in row] for row in tab], H=Hh)
    hb = game2.half_bits(G)
    f = (((G.xs & ((1 << hb) - 1)) == 0) | ((G.xs >> hb) == 0)).astype(np.float64)
    V1 = G.step(f)
    region = sorted(G.loc, key=lambda j: G.loc[j])
    outs = sorted({j for c in region for j in G.ring[c] if j not in G.loc})
    rng = np.random.default_rng(seed)
    worst = 0.0
    for x in [int(v) for v in rng.integers(1, G.N, nstates)]:
        state = {c: (x >> G.loc[c]) & 1 for c in region}
        best = Fr(0)
        for z in itertools.product((0, 1), repeat=len(outs)):
            st = dict(state); st.update(zip(outs, z))
            ps = [tab[state[c]][sum(st[j] for j in G.ring[c])] for c in region]     # cell c alive next
            ph = [ps[:hb], ps[hb:]]
            e = Fr(0)
            # P(left empty or right empty) = P(L empty) + P(R empty) - P(both empty)
            pe = []
            for part in ph:
                q = Fr(1)
                for v in part:
                    q *= 1 - v
                pe.append(q)
            e = pe[0] + pe[1] - pe[0] * pe[1]
            best = max(best, e)
        worst = max(worst, abs(float(best) - V1[x]))
    print('brute force over all %d outside patterns (%d outside cells) at %d random states, f = 1[some half empty]: '
          'largest |exact V_1 - game2 V_1| = %.2e' % (1 << len(outs), len(outs), nstates, worst))
    return worst


if __name__ == '__main__':
    if sys.argv[1] == '--brute':
        w, K, Hh = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        brute(w, K, Hh, Fr(sys.argv[5]), Fr(sys.argv[6]), int(sys.argv[7]))
        sys.exit()
    w, K, Hh, T = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    eps, r1, r2 = Fr(sys.argv[5]), Fr(sys.argv[6]), Fr(sys.argv[7])
    tab = game2.alive_table(r1, r2)
    G = game2.Game(w, K, [[float(v) for v in row] for row in tab], H=Hh)
    hb = game2.half_bits(G)
    if sys.argv[8] == 'find':
        Hm, _, _ = game2.largest_H(G, T, float(eps) * 0.999, verbose=True)
    else:
        Hm = np.zeros(1 << hb, dtype=bool)
        Hm[[int(v) for v in sys.argv[8].split(',')]] = True
    assert not Hm[0], 'H must not contain the empty half'
    print('tube (%d,%d), segment of %d units (%d cells), u = %d, T = %d, eps = %s, rho = (%s, %s)' % (
        Hh, K, w, G.n, w // 2, T, eps, r1, r2))
    print('a(1,k) =', ' '.join(str(v) for v in tab[1]))
    print('a(0,k) =', ' '.join(str(v) for v in tab[0]))
    print('H (%d of %d non-empty half-states): %s' % (Hm.sum(), (1 << hb) - 1, ','.join(str(i) for i in np.flatnonzero(Hm))))
    IG = IntGame(G, tab)
    fH = 1 - (Hm[G.xs & ((1 << hb) - 1)] & Hm[G.xs >> hb]).astype(np.int64)
    V = fH * S
    for t in range(1, T + 1):
        V = IG.step(V)
    starts = Hm[G.xs & ((1 << hb) - 1)] | Hm[G.xs >> hb]
    worst = int(V[starts].max())
    ok = worst * eps.denominator <= eps.numerator * S
    print('max over the %d states with a half in H of the upper bound on V_T^f: %d / 2^%d = %.7f  (eps = %.7f)' % (
        starts.sum(), worst, SH, worst / S, float(eps)))
    print('CERTIFIED: S(%d, %d, H, %s) holds' % (w // 2, T, eps) if ok else 'NOT CERTIFIED')
