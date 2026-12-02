#!/usr/bin/env python3
"""The exact game of PROOF.md section 2 on a small segment of the tube (1,1)  [computed, float64].

Segment R = w units (w = 4, 5: 12, 15 cells). Terminal function f = 1[X_T = empty]. For every T it prints
min over non-empty starts x of the probability that R is empty at time T, when the ten outside cells are played
  opt    : by the optimal adaptive adversary (the recursion V_{s+1} = max_z P_z V_s),
  dead   : always dead,        alive : always alive,
  copy   : a copy of the segment's two edge units,
  greedy : per side, whichever of dead/alive/copy minimises the expected population of the segment's two edge units
  myopic : per side, the outside pattern (of all 32) that minimises the expected population of those edge units
(dead, alive, copy, greedy and myopic are the policies of blockmc2.py, evaluated exactly), and the same from the start
'all X alive'. All numbers are sums and products of non-negative float64, so they carry a relative rounding error
below 1e-11; they are not exact rationals.
    python3 game.py w Tmax [policy,policy,...]
"""
import sys, itertools
import numpy as np
from tube import A, tube

AT = np.array([[float(x) for x in row] for row in A])
w, Tmax = (int(sys.argv[1]), int(sys.argv[2])) if __name__ == '__main__' else (4, 0)
assert w >= 4
n = 3 * w
N = 1 << n
OFF = 4
ring = tube(1, w + 10)
cell = lambda b, o: 3 * (b + OFF) + o                       # ring index of region cell (b, o)
loc = {cell(b, o): 3 * b + o for b in range(w) for o in range(3)}
inn = [[loc[j] for j in ring[c] if j in loc] for c in sorted(loc)]          # in-region neighbours, local indices
outn = [[j for j in ring[c] if j not in loc] for c in sorted(loc)]          # outside neighbours, ring indices
outL = sorted({j for l in outn for j in l if j < 3 * OFF})
outR = sorted({j for l in outn for j in l if j >= 3 * (OFF + w)})
Lcells = [i for i in range(n) if any(j in outL for j in outn[i])]
Rcells = [i for i in range(n) if any(j in outR for j in outn[i])]
assert len(outL) == 5 and len(outR) == 5 and not set(Lcells) & set(Rcells), (outL, outR, Lcells, Rcells)
interior = [i for i in range(n) if i not in Lcells and i not in Rcells]


def actions(outs, cells):
    acts = {}
    for z in itertools.product((0, 1), repeat=len(outs)):
        zz = dict(zip(outs, z))
        inc = tuple(sum(zz[j] for j in outn[i] if j in zz) for i in cells)
        acts.setdefault(inc, z)
    return list(acts.keys()), acts


incL, mapL = actions(outL, Lcells)
incR, mapR = actions(outR, Rcells)
xs = np.arange(N, dtype=np.int64)
bit = np.array([(xs >> i) & 1 for i in range(n)])
kin = np.array([sum(bit[j] for j in inn[i]) for i in range(n)])
p_int = np.array([AT[bit[i], kin[i]] for i in interior])                     # [cell, x]


def side_vectors(cells, incs):
    """vec[x, a, pattern] = prod over the side's cells of P(cell = pattern bit | x, action a)"""
    vec = np.ones((N, len(incs), 1 << len(cells)))
    pat = np.arange(1 << len(cells))
    for a, inc in enumerate(incs):
        for j, i in enumerate(cells):
            p = AT[bit[i], kin[i] + inc[j]]                                   # [x]
            b = (pat >> j) & 1
            vec[:, a, :] *= np.where(b[None, :] == 1, p[:, None], 1 - p[:, None])
    return vec


Lvec = side_vectors(Lcells, incL)
Rvec = side_vectors(Rcells, incR)
# permutation of the y-code: new code = (interior bits high) | (R pattern) << 5 | (L pattern)
order = Lcells + Rcells + interior                                           # new bit position -> old cell
newcode = np.zeros(N, dtype=np.int64)
for posn, i in enumerate(order):
    newcode |= bit[i] << posn
inv = np.empty(N, dtype=np.int64); inv[newcode] = xs                         # inv[new] = old


def table(V):
    """M[x, aR, aL] = E[V(X') | x, actions]"""
    Vp = V[inv]
    M = np.empty((N, len(incR), len(incL)))
    ch = 1 << 9
    for a0 in range(0, N, ch):
        W = np.broadcast_to(Vp, (ch, N)).copy()
        for t in range(len(interior) - 1, -1, -1):
            half = W.shape[1] // 2
            p = p_int[t, a0:a0 + ch][:, None]
            W = W[:, :half] * (1 - p) + W[:, half:] * p
        W = W.reshape(ch, 32, 32)                                            # [x, R pattern, L pattern]
        M[a0:a0 + ch] = Rvec[a0:a0 + ch] @ W @ Lvec[a0:a0 + ch].transpose(0, 2, 1)
    return M


def act_index(side, zfun):
    """action index per x for an outside that is a function of x (zfun: ring cell -> array of bits over x)"""
    outs, cells, incs = (outL, Lcells, incL) if side == 'L' else (outR, Rcells, incR)
    idx = {inc: a for a, inc in enumerate(incs)}
    inc_arr = [sum(zfun(j) for j in outn[i] if j in outs) for i in cells]
    code = np.zeros(N, dtype=np.int64)
    for arr in inc_arr:
        code = code * 4 + arr
    lut = {}
    for inc, a in idx.items():
        c = 0
        for v in inc:
            c = c * 4 + v
        lut[c] = a
    return np.array([lut[c] for c in code])


zero = lambda j: np.zeros(N, dtype=np.int64)
one = lambda j: np.ones(N, dtype=np.int64)
copyL = lambda j: bit[loc[j + 6]]            # outside units -2, -1 := region units 0, 1
copyR = lambda j: bit[loc[j - 6]]            # outside units w, w+1 := region units w-2, w-1
pol = {'dead': (act_index('L', zero), act_index('R', zero)),
       'alive': (act_index('L', one), act_index('R', one)),
       'copy': (act_index('L', copyL), act_index('R', copyR))}
# greedy: expected population of the two edge units under each candidate, per side
edgeL = [i for i in range(n) if i < 6]; edgeR = [i for i in range(n) if i >= n - 6]


def edge_pop(side, aidx):
    cells, incs, edge = (Lcells, incL, edgeL) if side == 'L' else (Rcells, incR, edgeR)
    inc = np.array(incs)[aidx]                                               # [x, cell-of-side]
    tot = np.zeros(N)
    for i in edge:
        d = inc[:, cells.index(i)] if i in cells else 0
        tot += AT[bit[i], kin[i] + d]
    return tot


gl = np.stack([edge_pop('L', pol[c][0]) for c in ('dead', 'alive', 'copy')]).argmin(0)
gr = np.stack([edge_pop('R', pol[c][1]) for c in ('dead', 'alive', 'copy')]).argmin(0)
pol['greedy'] = (np.choose(gl, [pol[c][0] for c in ('dead', 'alive', 'copy')]),
                 np.choose(gr, [pol[c][1] for c in ('dead', 'alive', 'copy')]))

def myopic(side):
    cells, incs, edge = (Lcells, incL, edgeL) if side == 'L' else (Rcells, incR, edgeR)
    pops = np.stack([edge_pop(side, np.full(N, a)) for a in range(len(incs))])
    return pops.argmin(0)


pol['myopic'] = (myopic('L'), myopic('R'))
names = ['opt', 'dead', 'alive', 'copy', 'greedy', 'myopic']
if __name__ == '__main__':
    if len(sys.argv) > 3:
        names = sys.argv[3].split(',')
    V = {k: (xs == 0).astype(np.float64) for k in names}
    allX = sum(1 << (3 * b) for b in range(w))
    print('w %d (%d cells): %d left and %d right actions, %d interior cells' % (w, n, len(incL), len(incR), len(interior)))
    print('  T | min over non-empty starts of P(empty at T): ' + ' '.join('%9s' % k for k in names) + ' | from all-X: ' + ' '.join('%9s' % k for k in names))
    for T in range(1, Tmax + 1):
        for k in names:
            M = table(V[k])
            if k == 'opt':
                V[k] = M.reshape(N, -1).max(1)
            else:
                V[k] = M[xs, pol[k][1], pol[k][0]]
        if T <= 4 or T % 2 == 0:
            print('%3d | %s | %s' % (T, ' '.join('%9.5f' % V[k][1:].min() for k in names), ' '.join('%9.5f' % V[k][allX] for k in names)), flush=True)
