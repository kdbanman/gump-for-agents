#!/usr/bin/env python3
"""The game of PROOF.md section 2 on a segment of w units of the tube (1,K),(0,L), for ANY coin densities
(rho1, rho2): the float64 engine of the density scan (PROOF2.md)  [computed, float64; not a proof].

a(s,k) = P(B45/S345 fires on k + b), b = Bin(2, rho1) + Bin(1, rho2).  Segment R = units 0..w-1 (3w cells, local
index 3b + o), outside = the cells not in R with a neighbour in R (five on each side for K = 1).  One step of the
recursion: V'(x) = max over (left action, right action) of E[V(X') | x, actions]; an action is the vector of
increments the outside adds to the neighbour counts of the exposed cells of its side (distinct vectors only; the
two sides act on disjoint sets of cells, so E[V] is bilinear in the two sides' laws).

    G = Game(w, K, table)          table[s][k], s = 0, 1, k = 0..6 (floats)
    G.step(V) -> V'                one step of the adversarial recursion (max over actions)
    G.step_policy(V, aL, aR)       one step with the actions given per state (index arrays)

Command line (the scan of PROOF2.md step 1):
    python3 game2.py scan w K Tmax rho1,rho1,... rho2,rho2,...
prints, per density and T, three numbers for f0 = 1[some half empty] (halves = units 0..w/2-1 and w/2..w-1):
    lo  = min over non-empty x of V_T(x)                      (the necessary condition of b2free/README.md)
    nec = min over half-states h != 0 of max over the other half h' of max(V_T(h,h'), V_T(h',h))
          (S(w/2, T, H, eps) for some H forces nec <= eps, because f_H >= f0 and the value is monotone in f)
    hi  = max over x != 0 of V_T(x)                           (S holds with H = all non-empty halves iff hi <= eps)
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
    def __init__(self, w, K, table, OFF=4, H=1):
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
        bit = self.bit = np.array([(xs >> i) & 1 for i in range(n)])
        self.kin = np.array([sum(bit[j] for j in inn[i]) for i in range(n)])
        ordr = Lc + Rc + Ic
        newcode = np.zeros(N, dtype=np.int64)
        for posn, i in enumerate(ordr):
            newcode |= bit[i] << posn
        self.inv = np.empty(N, dtype=np.int64); self.inv[newcode] = xs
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
        nI = len(self.interior)
        PI = np.ones((self.N, 1 << nI))
        pat = np.arange(1 << nI)
        for j, i in enumerate(self.interior):
            p = AT[bit[i], kin[i]]
            b = (pat >> j) & 1
            PI *= np.where(b[None, :] == 1, p[:, None], 1 - p[:, None])
        self.PI = PI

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

    def table(self, V, ch=1 << 12):
        """M[x, aR, aL] = E[V(X') | x, actions]"""
        nL, nR = len(self.Lcells), len(self.Rcells)
        Vp = V[self.inv].reshape(-1, (1 << nR) * (1 << nL))         # [interior pattern, (R, L) pattern]
        M = np.empty((self.N, len(self.incR), len(self.incL)))
        for a0 in range(0, self.N, ch):
            W = (self.PI[a0:a0 + ch] @ Vp).reshape(-1, 1 << nR, 1 << nL)
            M[a0:a0 + ch] = self.Rvec[a0:a0 + ch] @ W @ self.Lvec[a0:a0 + ch].transpose(0, 2, 1)
        return M

    def step(self, V):
        return self.table(V).reshape(self.N, -1).max(1)


def halves_view(V, w):
    h = 3 * (w // 2)
    return V.reshape(1 << h, 1 << h)            # [right half, left half]


def scan_quantities(V, w):
    Vh = halves_view(V, w)                       # Vh[hr, hl]
    lo = V[1:].min()
    hi = V[1:].max()
    m = np.maximum(Vh.max(0), Vh.max(1))        # m[h] = max over the other half, h in either position
    nec = m[1:].min()
    return lo, nec, hi, int(np.argmin(m[1:]) + 1)


if __name__ == '__main__':
    if sys.argv[1] == 'scan':
        w, K, Tmax = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        r1s = [float(v) for v in sys.argv[5].split(',')]
        r2s = [float(v) for v in sys.argv[6].split(',')]
        G = None
        for r1 in r1s:
            for r2 in r2s:
                tab = alive_table(r1, r2)
                if G is None:
                    G = Game(w, K, tab)
                else:
                    G.set_table(tab)
                h = 3 * (w // 2)
                V = ((G.xs & ((1 << h) - 1)) == 0) | ((G.xs >> h) == 0)
                V = V.astype(np.float64)
                best = (9, 0, 0, 0)
                rows = []
                for T in range(1, Tmax + 1):
                    V = G.step(V)
                    lo, nec, hi, harg = scan_quantities(V, w)
                    rows.append((T, lo, nec, hi, harg))
                    if nec < best[0]:
                        best = (nec, T, lo, hi)
                print('rho %.3f %.3f | best nec %.5f at T %d (lo %.5f, hi %.5f) | nec by T: %s' % (
                    r1, r2, best[0], best[1], best[2], best[3],
                    ' '.join('%.3f' % r[2] for r in rows)), flush=True)
