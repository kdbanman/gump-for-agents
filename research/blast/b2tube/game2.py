#!/usr/bin/env python3
"""The game of PROOF.md section 2 on a segment of w units of a tube (H,K),(0,L), for ANY coin densities
(rho1, rho2): the float64 engine of the density scan of PROOF2.md  [computed, float64; not a proof].

a(s,k) = P(B45/S345 fires on k + b), b = Bin(2, rho1) + Bin(1, rho2).  Segment R = units 0..w-1 (3Hw cells, local
index (b*H + a)*3 + o), outside = the cells not in R with a neighbour in R.  One step of the recursion:
V'(x) = max over (left action, right action) of E[V(X') | x, actions]; an action is the vector of increments the
outside adds to the neighbour counts of the exposed cells of its side (distinct vectors only: the max over them is
the max over all outside patterns); the two sides act on disjoint sets of cells.

    G = Game(w, K, table, H=1)     table[s][k], s = 0, 1, k = 0..6
    G.step(V) -> V'                one step of the adversarial recursion
    largest_H(G, T, eps)           the largest set H of half-states with S(w/2, T, H, eps), by deletion

    python3 game2.py scan w K Tmax rho1,rho1,... rho2,rho2,... [H]
prints, per density, for f0 = 1[some half empty] (halves = units 0..w/2-1 and w/2..w-1) and T = 1..Tmax:
    lo  = min over non-empty x of V_T(x)                      (the necessary condition of b2free/README.md)
    nec = min over half-states h != 0 of max over the other half h' of max(V_T(h,h'), V_T(h',h))
          (S(w/2, T, H, eps) for some H forces nec <= eps, because f_H >= f0 and the value is monotone in f)
    hi  = max over x != 0 of V_T(x)                           (S holds with H = all non-empty halves iff hi <= eps)
    python3 game2.py H w K T eps rho1 rho2 [H]        the largest H by deletion, with its worst value
"""
import os, sys, itertools
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'rigour'))
import geom


def coin_law(r1, r2):
    """P(b = 0..3), b = Bin(2, r1) + Bin(1, r2); works for floats and Fractions"""
    q1, q2 = 1 - r1, 1 - r2
    return [q1 * q1 * q2, 2 * r1 * q1 * q2 + q1 * q1 * r2, r1 * r1 * q2 + 2 * r1 * q1 * r2, r1 * r1 * r2]


def alive_table(r1, r2):
    pb = coin_law(r1, r2)
    a = [[0 * r1 for _ in range(7)] for _ in range(2)]
    for k in range(7):
        for b in range(4):
            if k + b in (4, 5):
                a[0][k] = a[0][k] + pb[b]
            if k + b in (3, 4, 5):
                a[1][k] = a[1][k] + pb[b]
    return a


class Game:
    def __init__(self, w, K, table, OFF=4, H=1, light=False):
        """segment of w units of the tube (H,K),(0,L) (3H cells per unit, local index (b*H + a)*3 + o)"""
        self.w, self.K, self.H = w, K, H
        c = self.c = 3 * H
        n = self.n = c * w
        N = self.N = 1 << n
        D = w + 2 * OFF + 2
        ring, _ = geom.torus(H, K, D)
        cells = [(o, a, b) for a in range(H) for b in range(D) for o in range(3)]
        unit = lambda j: cells[j][2]
        loc = {j: (cells[j][2] - OFF) * c + 3 * cells[j][1] + cells[j][0]
               for j in range(len(cells)) if OFF <= cells[j][2] < OFF + w}
        self.ring, self.loc, self.cells = ring, loc, cells
        order = sorted(loc, key=lambda j: loc[j])
        self.inn = inn = [[loc[j] for j in ring[i] if j in loc] for i in order]
        self.outn = outn = [[j for j in ring[i] if j not in loc] for i in order]
        allout = {j for l in outn for j in l}
        self.range = max(max(OFF - unit(j), unit(j) - (OFF + w - 1)) for j in allout)
        assert self.range <= 2 and all(OFF - 2 <= unit(j) < OFF or OFF + w <= unit(j) < OFF + w + 2 for j in allout)
        self.outL = outL = sorted(j for j in allout if unit(j) < OFF)
        self.outR = outR = sorted(j for j in allout if unit(j) >= OFF + w)
        self.Lcells = Lc = [i for i in range(n) if any(j in outL for j in outn[i])]
        self.Rcells = Rc = [i for i in range(n) if any(j in outR for j in outn[i])]
        assert not set(Lc) & set(Rc)
        self.interior = Ic = [i for i in range(n) if i not in Lc and i not in Rc]
        self.incL, self.mapL = self._actions(outL, Lc)
        self.incR, self.mapR = self._actions(outR, Rc)
        xs = self.xs = np.arange(N, dtype=np.int64)
        if light:                                    # geometry only (for the C engine on large segments)
            return
        bit = self.bit = np.array([(xs >> i) & 1 for i in range(n)])
        self.kin = np.array([sum(bit[j] for j in inn[i]) for i in range(n)])
        ordr = Lc + Rc + Ic
        newcode = np.zeros(N, dtype=np.int64)
        for posn, i in enumerate(ordr):
            newcode |= bit[i] << posn
        self.inv = np.empty(N, dtype=np.int64); self.inv[newcode] = xs
        if table is not None:
            self.set_table(table)

    def _actions(self, outs, cells):
        acts = {}
        for z in itertools.product((0, 1), repeat=len(outs)):
            zz = dict(zip(outs, z))
            inc = tuple(sum(zz[j] for j in self.outn[i] if j in zz) for i in cells)
            acts.setdefault(inc, z)
        return list(acts.keys()), acts

    def set_table(self, table):
        AT = self.AT = np.array([[float(v) for v in row] for row in table])
        bit, kin = self.bit, self.kin
        self.Lvec = self._side(self.Lcells, self.incL)
        self.Rvec = self._side(self.Rcells, self.incR)
        self.p_int = [AT[bit[i], kin[i]] for i in self.interior]       # [interior cell][x]

    def PI(self, a0, a1):
        """PI[x, pattern] = P(interior cells of X' = pattern | x) for x in a0..a1-1 (bit j = interior cell j)"""
        P = np.ones((a1 - a0, 1))
        for p in self.p_int:
            pp = p[a0:a1, None]
            P = np.concatenate([P * (1 - pp), P * pp], axis=1)
        return P

    def _side(self, cells, incs):
        AT, bit, kin = self.AT, self.bit, self.kin
        vec = np.ones((self.N, len(incs), 1 << len(cells)))
        pat = np.arange(1 << len(cells))
        for a, inc in enumerate(incs):
            for j, i in enumerate(cells):
                p = AT[bit[i], kin[i] + inc[j]]
                b = (pat >> j) & 1
                vec[:, a, :] *= np.where(b[None, :] == 1, p[:, None], 1 - p[:, None])
        return vec

    def table(self, V, ch=1 << 10):
        """M[x, aR, aL] = E[V(X') | x, actions]"""
        nL, nR = len(self.Lcells), len(self.Rcells)
        Vp = V[self.inv].reshape(-1, (1 << nR) * (1 << nL))         # [interior pattern, (R, L) pattern]
        M = np.empty((self.N, len(self.incR), len(self.incL)))
        for a0 in range(0, self.N, ch):
            W = (self.PI(a0, min(a0 + ch, self.N)) @ Vp).reshape(-1, 1 << nR, 1 << nL)
            M[a0:a0 + ch] = self.Rvec[a0:a0 + ch] @ W @ self.Lvec[a0:a0 + ch].transpose(0, 2, 1)
        return M

    def step(self, V):
        return self.table(V).reshape(self.N, -1).max(1)


def scan_quantities(G, V):
    m = worst_given_half(G, V)
    return V[1:].min(), m[1:].min(), V[1:].max(), int(np.argmin(m[1:]) + 1)


def half_bits(G):
    assert G.w % 2 == 0
    return G.c * (G.w // 2)


def f_of(G, Hmask):
    """f_H(x) = 1[left half not in H or right half not in H]; Hmask: bool array over the 2^(half cells) half-states"""
    h = half_bits(G)
    return 1.0 - (Hmask[G.xs & ((1 << h) - 1)] & Hmask[G.xs >> h]).astype(np.float64)


def worst_given_half(G, V):
    """m[h] = max over the other half h' of max(V(h, h'), V(h', h))"""
    h = half_bits(G)
    Vh = V.reshape(1 << h, 1 << h)                # [right, left]
    return np.maximum(Vh.max(0), Vh.max(1))


def largest_H(G, T, eps, Hmask=None, verbose=False):
    """the largest H with S(u, T, H, eps), by deletion (float64): returns (Hmask, V_T^{f_H}, iterations).
    Deleting every half h with m[h] > eps keeps the largest good set H* inside H (f_H <= f_H* when H* is in H)."""
    h = half_bits(G)
    if Hmask is None:
        Hmask = np.ones(1 << h, dtype=bool); Hmask[0] = False
    it = 0
    while True:
        it += 1
        V = f_of(G, Hmask)
        for _ in range(T):
            V = G.step(V)
        m = worst_given_half(G, V)
        bad = Hmask & (m > eps)
        if verbose:
            print('  iteration %d: |H| = %d, max over H of m = %.5f, deleting %d' % (
                it, Hmask.sum(), m[Hmask].max() if Hmask.any() else -1, bad.sum()), flush=True)
        if not bad.any() or not Hmask.any():
            return Hmask, V, it
        Hmask = Hmask & ~bad


if __name__ == '__main__':
    if sys.argv[1] == 'scan':
        w, K, Tmax = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        r1s = [float(v) for v in sys.argv[5].split(',')]
        r2s = [float(v) for v in sys.argv[6].split(',')]
        Hh = int(sys.argv[7]) if len(sys.argv) > 7 else 1
        G = None
        for r1 in r1s:
            for r2 in r2s:
                tab = alive_table(r1, r2)
                if G is None:
                    G = Game(w, K, tab, H=Hh)
                else:
                    G.set_table(tab)
                hb = half_bits(G)
                V = ((G.xs & ((1 << hb) - 1)) == 0) | ((G.xs >> hb) == 0)
                V = V.astype(np.float64)
                best = (9, 0, 0, 0)
                rows = []
                for T in range(1, Tmax + 1):
                    V = G.step(V)
                    lo, nec, hi, harg = scan_quantities(G, V)
                    rows.append((T, lo, nec, hi, harg))
                    if nec < best[0]:
                        best = (nec, T, lo, hi)
                print('rho %.3f %.3f | best nec %.5f at T %d (lo %.5f, hi %.5f) | nec by T: %s' % (
                    r1, r2, best[0], best[1], best[2], best[3],
                    ' '.join('%.3f' % r[2] for r in rows)), flush=True)
    elif sys.argv[1] == 'H':
        # python3 game2.py H w K T eps rho1 rho2 [Hh]: the largest H by deletion
        w, K, T, eps, r1, r2 = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7])
        Hh = int(sys.argv[8]) if len(sys.argv) > 8 else 1
        G = Game(w, K, alive_table(r1, r2), H=Hh)
        Hm, V, it = largest_H(G, T, eps, verbose=True)
        m = worst_given_half(G, V)
        print('largest H: %d half-states; max over H of the T-step failure %.6f' % (Hm.sum(), m[Hm].max() if Hm.any() else float('nan')))
