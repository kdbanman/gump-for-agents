#!/usr/bin/env python3
"""A dead sealed set across a prism that is not a wall of three layers: find one and describe it.
Plain numpy on the vessel graph (300 lanes from soups of 0.4); every 8 generations the largest dead sealed set of each
lane older than 300 generations with no empty face is computed from the definition (a cell stays in the set while at
most 3 of its 12 neighbours are outside it; the outside of the vessel belongs to the set).  For the first lanes where
it is non-empty and no diagonal has three consecutive dead layers: its size, and how its cells and the live cells sit
on the layers of the two winding diagonals s1 = x - y + z and s2 = x - y - z (mod 4L).

    python3 research/audit/blaststrips/kink.py 5 6 [EXAMPLES=2]      # 3 unit rows, L = 6: about 10 s
"""
import sys
import numpy as np
import vessel as V

R, L = int(sys.argv[1]), int(sys.argv[2])
want = int(sys.argv[3]) if len(sys.argv) > 3 else 2
name, cells, nb, faces, key, periods = V.vessel('prism', R, L)
n = len(cells); P = np.array(cells); G = 4 * L
s1 = (P @ np.array((1, -1, 1))) % G; s2 = (P @ np.array((1, -1, -1))) % G
rng = np.random.default_rng(5)
LN = 300
X = np.zeros((LN, n + 1), np.uint8); X[:, :n] = rng.random((LN, n)) < 0.4
age = np.zeros(LN, int)
shown = sealed = walls = 0


def core(x):
    S = np.append(x[:n] == 0, True)
    while True:
        S2 = np.append(S[:n] & ((~S[nb]).sum(1) <= 3), True)
        if (S2 == S).all():
            return S[:n]
        S = S2


for g in range(1, 20000):
    cnt = X[:, nb].sum(2)
    X[:, :n] = np.where(X[:, :n] == 1, (cnt >= 3) & (cnt <= 5), (cnt >= 4) & (cnt <= 5)); age += 1
    if g % 8:
        continue
    for r in range(LN):
        x = X[r]
        dead_face = any(not x[f].any() for f in faces)
        if age[r] >= 300 and not dead_face:
            K = core(x)
            if K.any():
                sealed += 1
                if V.py_t3(cells, periods, x):
                    walls += 1
                elif shown < want:
                    shown += 1
                    print(f'{name}, generation {g}: a dead sealed set of {int(K.sum())} cells, no three consecutive dead layers '
                          f'(a layer holds {n // (2 * L)} cells, a straight wall {3 * n // (2 * L)})')
                    for nm, s in (('s1', s1), ('s2', s2)):
                        print(f'   cells of the set per layer of {nm}: {[int((K & (s == 1 + 2 * j)).sum()) for j in range(2 * L)]}')
                        print(f'   live cells per layer of {nm}:        {[int(x[:n][s == 1 + 2 * j].sum()) for j in range(2 * L)]}')
                    print(f'   cells of the set in the four face layers: {[int(K[f].sum()) for f in faces]} of {len(faces[0])}')
                dead_face = True                      # restart the lane
        if dead_face:
            X[r, :n] = rng.random(n) < 0.4; age[r] = 0
    if shown >= want:
        break
print(f'first sealed sets seen: {sealed}, of them with a straight wall already there: {walls}')
