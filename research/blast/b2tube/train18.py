#!/usr/bin/env python3
"""One-sided optimal adversaries on a 6-unit segment (18 cells) of the tube (1,1), for blockmc2.py's policies
'tr18:<name>' (name = kill-dead, pop-dead)  [computed, float64; heuristic players for the Monte Carlo, not a proof].

As train.py, one size up, with the C engine (gamec.c, step1: one side fixed, the other maximising, argmax kept):
the LEFT player controls the five outside cells on the left of an 18-cell segment whose right outside is dead;
objective 'kill' = P(segment empty after 12 generations), 'pop' = expected number of dead cells after 12 generations
(normalised); the action with 12 generations to go is stored per state as a pattern of the six cells of the two
outside units (blockmc2.py's cell order). The RIGHT player likewise. Densities rho = (11/25, 21/50).
Writes research/scratch/blast/b2tube/policies18.npz (bulk, not in git).
    python3 train18.py
"""
import os
import numpy as np
import game2, game18

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'scratch', 'blast', 'b2tube', 'policies18.npz')
C = game18.CGame(6, 1, game2.alive_table(0.44, 0.42))
G = C.G
N, n, xs = C.N, C.n, C.xs
pop = np.zeros(N)
for i in range(n):
    pop += (xs >> i) & 1
out = {}
for obj in ('kill', 'pop'):
    f = (xs == 0).astype(np.float64) if obj == 'kill' else (n - pop) / n
    for side in ('L', 'R'):
        V = f.copy()
        for s in range(12):
            V, act = game18.step_onesided(C, V, side, 0)
        incs, amap, outs = (G.incL, G.mapL, G.outL) if side == 'L' else (G.incR, G.mapR, G.outR)
        base = (4 - 2) if side == 'L' else (4 + G.w)
        pat = np.zeros((N, 6), dtype=np.uint8)
        for a, inc in enumerate(incs):
            row = np.zeros(6, dtype=np.uint8)
            for j, zz in zip(outs, amap[inc]):
                row[j - 3 * base] = zz
            pat[act == a] = row
        out['%s-dead-%s' % (obj, side)] = pat
        print('%s, other side dead, adversary on %s: value from the best start %.4f, from all-X %.4f'
              % (obj, side, V[1:].min(), V[sum(1 << (3 * b) for b in range(G.w))]), flush=True)
np.savez_compressed(OUT, **out)
print('wrote', OUT)
