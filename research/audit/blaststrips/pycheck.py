#!/usr/bin/env python3
"""The bookkeeping of sf.c (exposure, deaths, the wall booking) against a plain numpy simulation written from the
definitions: LANES lanes on the vessel graph from soups of density 0.4; a life ends at the first generation with an
empty face; a T3 wall (three cyclically consecutive dead layers of a winding diagonal, layers taken from the
coordinates) is looked for in every generation; lanes equal to their state at the last multiple of 64 generations
are censored at that snapshot.  Prints ln tau_face by all first deaths and with no wall before, and the wall share,
to set beside a run of sf with the same vessel and T0.

    python3 research/audit/blaststrips/pycheck.py prism 5 4 300 12000 [LANES=1000] [SEED=1]
"""
import math, sys
import numpy as np
import vessel as V

kind = sys.argv[1]
na = {'prism': 2, 'slab': 3, 'hull': 1}[kind]
a = tuple(int(v) for v in sys.argv[2:2 + na])
T0, GENS = int(sys.argv[2 + na]), int(sys.argv[3 + na])
LANES = int(sys.argv[4 + na]) if len(sys.argv) > 4 + na else 1000
SEED = int(sys.argv[5 + na]) if len(sys.argv) > 5 + na else 1
name, cells, nb, faces, key, periods = V.vessel(kind, *a)
n = len(cells)
P = np.array(cells)
lay = []                                            # per winding diagonal: layer index of every cell, number of layers
for d in V.DIAGS:
    G = 0
    for per in periods:
        G = math.gcd(G, abs(V.dot(d, per)))
    if G == 0 or G // 2 < 3:
        continue
    lay.append((((P @ np.array(d)) % G - 1) // 2, G // 2))
rng = np.random.default_rng(SEED)
X = np.zeros((LANES, n + 1), np.uint8)
X[:, :n] = rng.random((LANES, n)) < 0.4
age = np.zeros(LANES, np.int64); flag = np.zeros(LANES, bool); wallage = np.zeros(LANES, np.int64)
snap = X.copy(); snapage = age.copy()
D_all = D_wall = E_all = E_wall = walls = periodic = 0
expo = lambda t: np.maximum(t - T0 + 1, 0)


def reseed(idx):
    X[idx, :n] = rng.random((len(idx), n)) < 0.4
    age[idx] = 0; flag[idx] = False
    snap[idx, :n] = 1 - X[idx, :n]


for g in range(1, GENS + 1):
    cnt = X[:, nb].sum(2)
    X[:, :n] = np.where(X[:, :n] == 1, (cnt >= 3) & (cnt <= 5), (cnt >= 4) & (cnt <= 5))
    age += 1
    dead = np.zeros(LANES, bool)
    for f in faces:
        dead |= ~X[:, f].any(1)
    wall = np.zeros(LANES, bool)
    for li, m in lay:
        al = np.zeros((LANES, m), bool)
        for l in range(m):
            al[:, l] = X[:, :n][:, li == l].any(1)
        dd = ~al
        wall |= (dd & np.roll(dd, -1, 1) & np.roll(dd, -2, 1)).any(1)
    di = np.nonzero(dead)[0]
    ok = di[age[di] >= T0]
    D_all += len(ok); E_all += int(expo(age[ok]).sum())
    D_wall += int((~flag[ok]).sum()); E_wall += int(expo(np.where(flag[ok], wallage[ok], age[ok])).sum())
    if len(di):
        reseed(di); wall[di] = False
    new = wall & ~flag
    flag |= new; wallage[new] = age[new]; walls += int((new & (age >= T0)).sum())
    per = np.nonzero((X == snap).all(1))[0]
    if len(per):
        periodic += len(per)
        E_all += int(expo(snapage[per]).sum())
        E_wall += int(expo(np.where(flag[per] & (wallage[per] < snapage[per]), wallage[per], snapage[per])).sum())
        reseed(per)
    if g % 64 == 0:
        snap[:] = X; snapage[:] = age
E_all += int(expo(age).sum()); E_wall += int(expo(np.where(flag, wallage, age)).sum())
nf = len(faces)
print(f'pycheck {name} T0 {T0} lanes {LANES} gens {GENS} seed {SEED}: all {math.log(nf * E_all / D_all):.4f} ± {1 / math.sqrt(D_all):.4f} '
      f'({D_all} deaths)  no wall before {math.log(nf * E_wall / D_wall):.4f} ± {1 / math.sqrt(D_wall):.4f} ({D_wall} deaths)  '
      f'walls {walls}  share {100 * walls / (walls + D_wall):.1f}%  periodic {periodic}')
