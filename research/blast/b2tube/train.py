#!/usr/bin/env python3
"""One-sided optimal adversaries on a 4-unit segment of the tube (1,1), to be used as outside policies in
blockmc2.py (policy names 'tr:kill-dead', 'tr:kill-copy', 'tr:pop-dead', 'tr:pop-copy')  [computed, float64].

For the LEFT policy the adversary controls the five outside cells on the left of a 4-unit segment; the right
outside follows a fixed rule (dead, or a copy of the segment's edge units, standing for a tube that goes on).
Objective 'kill': maximise P(segment empty after 12 generations); 'pop': minimise the expected population after 12
generations. The action it takes with 12 generations to go is stored as a function of the segment's 4096 states;
the RIGHT policy is the same with sides exchanged. In blockmc2.py the left policy reads the region's first four
units and the right policy its last four. Writes policies.npz next to this file (small).
    python3 train.py
"""
import numpy as np
import game as g

N, n, xs = g.N, g.n, g.xs
pop = np.array([bin(int(x)).count('1') for x in xs], dtype=np.float64)
out = {}
for obj in ('kill', 'pop'):
    f = (xs == 0).astype(np.float64) if obj == 'kill' else (n - pop) / n
    for other in ('dead', 'copy'):
        for side in ('L', 'R'):
            V = f.copy()
            for s in range(12):
                M = g.table(V)                                  # [x, aR, aL]
                if side == 'L':
                    Mx = M[xs, g.pol[other][1], :]              # right side fixed
                else:
                    Mx = M[xs, :, g.pol[other][0]]
                act = Mx.argmax(1); V = Mx.max(1)
            incs, amap, outs = (g.incL, g.mapL, g.outL) if side == 'L' else (g.incR, g.mapR, g.outR)
            # pattern over the six cells of the two outside units, in the cell order of blockmc2.py (unit, orientation)
            base = (g.OFF - 2) if side == 'L' else (g.OFF + g.w)
            pat = np.zeros((N, 6), dtype=np.uint8)
            for a, inc in enumerate(incs):
                z = amap[inc]
                row = np.zeros(6, dtype=np.uint8)
                for j, zz in zip(outs, z):
                    row[j - 3 * base] = zz
                pat[act == a] = row
            out['%s-%s-%s' % (obj, other, side)] = pat
            print('%s, other side %s, adversary on %s: value from the best start %.4f, from all-X %.4f'
                  % (obj, other, side, V[1:].min(), V[sum(1 << (3 * b) for b in range(g.w))]), flush=True)
np.savez_compressed('policies.npz', **out)
