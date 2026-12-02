#!/usr/bin/env python3
"""Committor pilot: how well can the configuration of the face and layers 1-2, k generations before a death, predict
the replayed probability of that death? (trig.c output with TRIG_LBITS=1 and own_fresh replays; numpy)

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 research/blast/ffs/pilot.py FILE

Target y = ln((s + 0.5)/(e + 1)), s/e = own_fresh = P(death at exactly step k | the state at t - k), over the replayed
deaths with x = 1. Models: ridge regression on standardised features, penalty chosen by generalised cross-validation
on the training part; scored by R^2 on held-out data (3-fold outer cross-validation, the mean over folds):
  pops    populations of the face, layer 1, layer 2, and the face's next population (computed by the rule: the face
          reads only the face, layer 1 and layer 2)
  cells   + every cell's bit (face, layer 1, layer 2) and the face's next-generation bits
  pairs   + products of the bits of every neighbouring pair (face-face, face-layer 1, face-layer 2, layer 1-layer 1,
          layer 1-layer 2)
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
Adj = np.zeros((N, nF))
for i in range(nF):
    for v in nbr[i]: Adj[v, i] = 1
pairs = np.array(sorted(set((min(i, j), max(i, j)) for i in range(N) for j in nbr[i] if not (cells[i][0] == 2 and cells[j][0] == 2))))

def unpack(hs, n):
    b = np.frombuffer(bytes.fromhex(''.join(hs)), dtype=np.uint8).reshape(len(hs), -1)
    return np.unpackbits(b, axis=1, bitorder='little')[:, :n].astype(float)

def design(keys, k):
    j = KR - k
    X = np.hstack([unpack([ev[key][0][j] for key in keys], nF), unpack([ev[key][1][j] for key in keys], n1), unpack([ev[key][2][j] for key in keys], n2)])
    cnt = X @ Adj; me = X[:, :nF]
    nxt = ((me == 1) & (cnt >= 3) & (cnt <= 5)) | ((me == 0) & (cnt >= 4) & (cnt <= 5))
    P = np.column_stack([X[:, :nF].sum(1), X[:, nF:nF + n1].sum(1), X[:, nF + n1:].sum(1), nxt.sum(1)])
    C = np.hstack([P, X, nxt.astype(float)])
    Q = np.hstack([C, X[:, pairs[:, 0]] * X[:, pairs[:, 1]]])
    return {'pops': P, 'cells': C, 'pairs': Q}

def ridge_gcv(X, y, lams=10.0 ** np.arange(-2, 5.5, 0.5)):
    mu, sd = X.mean(0), X.std(0); keep = sd > 0; Z = (X[:, keep] - mu[keep]) / sd[keep]; ym = y.mean()
    U, s, Vt = np.linalg.svd(Z, full_matrices=False); uy = U.T @ (y - ym); n = len(y); best = None
    for lam in lams:
        f_ = s ** 2 / (s ** 2 + lam); rss = ((y - ym) - U @ (f_ * uy)) @ ((y - ym) - U @ (f_ * uy)); df = f_.sum()
        g = n * rss / (n - df) ** 2
        if best is None or g < best[0]: best = (g, lam)
    lam = best[1]; w = Vt.T @ (s / (s ** 2 + lam) * uy)
    return lambda Xn: ((Xn[:, keep] - mu[keep]) / sd[keep]) @ w + ym

def cv_r2(X, y, rng):
    perm = rng.permutation(len(y)); folds = np.array_split(perm, 3); r = []
    for fo in folds:
        tr = np.setdiff1d(perm, fo); pr = ridge_gcv(X[tr], y[tr])(X[fo])
        r.append(1 - ((pr - y[fo]) ** 2).sum() / ((y[fo] - y[fo].mean()) ** 2).sum())
    return float(np.mean(r))

rng = np.random.default_rng(3)
ks = sorted(set(k for d in rp.values() for (k, v) in d))
print(f'{f}: face {nF}, layer 1 {n1}, layer 2 {n2} cells; {len(pairs)} neighbour pairs; {len(ev)} events')
for k in ks:
    keys = [key for key, d in rp.items() if (k, 'own_own') in d and d[(k, 'own_own')][2] == 1 and key in ev]
    y = np.array([np.log((rp[key][(k, 'own_fresh')][0] + 0.5) / (rp[key][(k, 'own_fresh')][1] + 1)) for key in keys])
    D = design(keys, k)
    print(f'k {k} ({len(keys)} deaths; var of y {y.var():.2f}): ' + '  '.join(f'{nm} ({X.shape[1]}) R^2 {cv_r2(X, y, rng):.3f}' for nm, X in D.items()), flush=True)
