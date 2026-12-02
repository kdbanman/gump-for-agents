#!/usr/bin/env python3
"""Committor pilot: how well can the configuration of the face and layers 1-2, k generations before a death, predict
the replayed probability of that death? (trig.c output with TRIG_LBITS=1 and own_fresh replays; numpy)

    python3 research/blast/ffs/pilot.py FILE

Target y = ln((s + 0.5)/(e + 1)), s/e = own_fresh = P(death at exactly step k | the state at t - k), over the replayed
deaths with x = 1. Models, ridge regression (penalty chosen by 5-fold cross-validation on the training part), scored by
R^2 on held-out folds (5-fold outer cross-validation):
  pops    populations of the face, layer 1, layer 2 (and the face's next population, computed by the rule)
  cells   + every cell's bit (face, layer 1, layer 2) and the face's next-generation bits (the face reads only the face,
          layer 1 and layer 2, so its next state is computed exactly)
  pairs   + products of the bits of every neighbouring pair (face-face, face-layer 1, layer 1-layer 1, layer 1-layer 2)
"""
import sys
import numpy as np
from collections import defaultdict

f = sys.argv[1]
face, lay = [], {1: [], 2: []}; KR = None; rp = defaultdict(dict); ev = {}
for line in open(f):
    t = line.split()
    if not t: continue
    if t[0] == 'GEOM': KR = int(t[t.index('KR') + 1])
    elif t[0] == 'CELL': face.append(tuple(int(x) for x in t[2:5]))
    elif t[0] == 'LAYER': lay[int(t[1])].append(tuple(int(x) for x in t[3:6]))
    elif t[0] == 'F':
        fa = t.index('FA'); b1 = t.index('B1'); b2 = t.index('B2')
        ev[(t[1], t[2], t[3])] = (t[fa + 1:fa + 2 + KR], t[b1 + 1:b1 + 2 + KR], t[b2 + 1:b2 + 2 + KR])
    elif t[0] == 'RP':
        rp[(t[1], t[2], t[3])][(int(t[4]), t[5])] = (int(t[6]), int(t[7]), int(t[9]) if len(t) > 9 else 1)
cells = [(0, c) for c in face] + [(1, c) for c in lay[1]] + [(2, c) for c in lay[2]]
nF, n1, n2 = len(face), len(lay[1]), len(lay[2]); N = len(cells)
idx = {c: i for i, (_, c) in enumerate(cells)}

def offsets(x, y, z):
    ax = 0 if x & 1 else 1 if y & 1 else 2; bx, cx = (ax + 1) % 3, (ax + 2) % 3; out = []
    for sb in (2, -2):
        for sc in (2, -2):
            o = [0, 0, 0]; o[bx] = sb; o[cx] = sc; out.append(o)
    for sa in (1, -1):
        for tt in (bx, cx):
            for st in (1, -1):
                o = [0, 0, 0]; o[ax] = sa; o[tt] = st; out.append(o)
    return out
nbr = [[idx[(c[0] + o[0], c[1] + o[1], c[2] + o[2])] for o in offsets(*c) if (c[0] + o[0], c[1] + o[1], c[2] + o[2]) in idx] for _, c in cells]
pairs = sorted(set((min(i, j), max(i, j)) for i in range(N) for j in nbr[i] if cells[i][0] <= 1 and cells[j][0] <= 2 and not (cells[i][0] == 2 and cells[j][0] == 2)))
# the face's next state: every neighbour of a face cell is in the face, layer 1 or layer 2 (outside the hull = dead)
for i in range(nF): assert len(offsets(*cells[i][1])) == 12

def bits(h, n):
    b = bytes.fromhex(h); return np.array([(b[i >> 3] >> (i & 7)) & 1 for i in range(n)], dtype=float)

def design(keys, k):
    j = KR - k; P, C, Q = [], [], []
    for key in keys:
        fa, b1, b2 = ev[key]
        x = np.concatenate([bits(fa[j], nF), bits(b1[j], n1), bits(b2[j], n2)])
        nxt = np.array([1.0 if ((x[i] and 3 <= sum(x[v] for v in nbr[i]) <= 5) or (not x[i] and 4 <= sum(x[v] for v in nbr[i]) <= 5)) else 0.0 for i in range(nF)])
        P.append([x[:nF].sum(), x[nF:nF + n1].sum(), x[nF + n1:].sum(), nxt.sum()])
        C.append(np.concatenate([x, nxt])); Q.append(np.array([x[a] * x[b] for a, b in pairs]))
    P, C, Q = np.array(P), np.array(C), np.array(Q)
    return {'pops': P, 'cells': np.hstack([P, C]), 'pairs': np.hstack([P, C, Q])}

def ridge_fit(X, y, lam):
    mu, sd = X.mean(0), X.std(0) + 1e-9; Z = (X - mu) / sd; ym = y.mean()
    w = np.linalg.solve(Z.T @ Z + lam * np.eye(Z.shape[1]), Z.T @ (y - ym)); return mu, sd, ym, w

def ridge_pred(m, X):
    mu, sd, ym, w = m; return ((X - mu) / sd) @ w + ym

def cv_r2(X, y, rng, lams=(0.1, 1, 10, 100, 1000, 10000)):
    n = len(y); perm = rng.permutation(n); folds = np.array_split(perm, 5); pred = np.zeros(n)
    for fo in folds:
        tr = np.setdiff1d(perm, fo); inner = np.array_split(rng.permutation(tr), 5); best = None
        for lam in lams:
            err = 0.0
            for fi in inner:
                tt = np.setdiff1d(tr, fi); m = ridge_fit(X[tt], y[tt], lam); err += ((ridge_pred(m, X[fi]) - y[fi]) ** 2).sum()
            if best is None or err < best[0]: best = (err, lam)
        m = ridge_fit(X[tr], y[tr], best[1]); pred[fo] = ridge_pred(m, X[fo])
    return 1 - ((pred - y) ** 2).sum() / ((y - y.mean()) ** 2).sum()

rng = np.random.default_rng(3)
ks = sorted(set(k for d in rp.values() for (k, v) in d))
print(f'{f}: face {nF}, layer 1 {n1}, layer 2 {n2} cells; {len(pairs)} neighbour pairs; {len(ev)} events')
for k in ks:
    keys = [key for key, d in rp.items() if (k, 'own_own') in d and d[(k, 'own_own')][2] == 1 and key in ev]
    y = np.array([np.log((rp[key][(k, 'own_fresh')][0] + 0.5) / (rp[key][(k, 'own_fresh')][1] + 1)) for key in keys])
    D = design(keys, k)
    print(f'k {k} ({len(keys)} deaths; var of y {y.var():.2f}): ' + '  '.join(f'{nm} R^2 {cv_r2(X, y, rng):.3f}' for nm, X in D.items()))
