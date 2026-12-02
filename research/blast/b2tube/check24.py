#!/usr/bin/env python3
"""Check of the C engine on the 24-cell girth-one segment (the size of PROOF2.md's largest game) against a direct
sum over all 2^24 next states, with the neighbour counts read straight from geom.py's ring  [computed, float64].
For a random V and a few random states x: max over every outside pattern z of sum_y P_z(x -> y) V(y), where
P_z(x -> y) is the product over the 24 cells of a(x_i, k_i(x, z)) or its complement, against gamec.c's V'(x).
    python3 check24.py nstates
"""
import sys, itertools
import numpy as np
import game2, game18

ns = int(sys.argv[1])
tab = game2.alive_table(0.6, 0.7)
C = game18.CGame(8, 0, tab)
G = C.G
rng = np.random.default_rng(3)
V = rng.random(C.N)
Vn = C.step(V)
region = sorted(G.loc, key=lambda j: G.loc[j])
outs = sorted({j for c in region for j in G.ring[c] if j not in G.loc})
AT = np.array([[float(v) for v in row] for row in tab])
worst = 0.0
for x in [int(v) for v in rng.integers(1, C.N, ns)]:
    state = {c: (x >> G.loc[c]) & 1 for c in region}
    best = -1.0
    for z in itertools.product((0, 1), repeat=len(outs)):
        st = dict(state); st.update(zip(outs, z))
        p = [AT[state[c], sum(st[j] for j in G.ring[c])] for c in region]      # local index order = bit order
        P = np.ones(1)
        for i in range(len(region)):                                          # bit i is the most significant so far
            P = np.concatenate([P * (1 - p[i]), P * p[i]])                    # index = previous + bit_i << i
        best = max(best, float(P @ V))
    worst = max(worst, abs(best - Vn[x]))
    print('state %d: direct %.12f  gamec %.12f' % (x, best, Vn[x]), flush=True)
print('24-cell girth-one segment, %d random states, all %d outside patterns: largest |direct - gamec| = %.2e'
      % (ns, 1 << len(outs), worst))
