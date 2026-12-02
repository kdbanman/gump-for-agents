#!/usr/bin/env python3
"""The predecessor's first experiment for route 2 (PROOF.md section 6): is the optimal adversary's kill probability
multiplicative over separated clumps, i.e. is -ln V_T additive?  [computed, float64]

18-cell segment of the tube (1,1) (gamec.c), f = 1[segment empty], V_T = the optimal adversary's probability of
emptying the segment within T generations. For every left clump a (units 0-1, 63 non-empty states) and right clump b
(units 4-5), with units 2-3 empty: compare V_T(a u b) with V_T(a) V_T(b). Prints quantiles of
r = ln V_T(a u b) / ln(V_T(a) V_T(b)) (r = 1: additive potential -ln V), and the same with the clumps adjacent
(a in units 1-2, b in units 3-4: no empty unit between them).
    python3 additive.py T rho1 rho2
"""
import sys
import numpy as np
import game2, game18

T, r1, r2 = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
C = game18.CGame(6, 1, game2.alive_table(r1, r2))
V = (C.xs == 0).astype(np.float64)
for t in range(T):
    V = C.step(V)
for name, offa, offb in (('separated by 2 empty units', 0, 12), ('adjacent', 3, 9)):
    r = []
    for a in range(1, 64):
        for b in range(1, 64):
            xa, xb = a << offa, b << offb
            va, vb, vab = V[xa], V[xb], V[xa | xb]
            if va * vb > 0 and vab > 0:
                r.append(np.log(vab) / np.log(va * vb))
    r = np.array(r)
    print('T %d rho (%g, %g), clumps %s: %d pairs; r = ln V(a u b) / ln(V(a) V(b)): quantiles 0, 0.1, 0.5, 0.9, 1: %s'
          % (T, r1, r2, name, len(r), ' '.join('%.3f' % q for q in np.quantile(r, [0, 0.1, 0.5, 0.9, 1]))))
