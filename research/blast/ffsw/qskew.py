#!/usr/bin/env python3
"""What one forward-flux replication can hold: the law of (1/N) sum q over N crossing states, read from death paths.

    python3 research/blast/ffsw/qskew.py NPZ PHIA PHI0 N [NPZ PHIA PHI0 N ...]   (NPZ from qfeat.py; PHIA, PHI0 the ffsphi levels)

On each death path, q at its last first crossing of PHI <= PHI0 since a visit to PHI >= PHIA (the ffsphi rule) is a draw from the
crossing law weighted by q. Reweighting those draws by 1/q gives the crossing law of q itself (states that never die
contribute 0 and do not matter). A replication with N crossing states, each of whose death chance were estimated
exactly, returns S = (1/N) sum q_i: printed are n_eff = N/C, the scatter of ln S over replications, and the median of
ln(S / E S), i.e. how far above the truth the typical replication's ln tau lies (all from 20,000 simulated replications).
"""
import sys
import numpy as np
rng = np.random.default_rng(3)
args = sys.argv[1:]
for a in range(0, len(args), 4):
    path, phia, phi0, N = args[a], float(args[a + 1]), float(args[a + 2]), int(args[a + 3])
    z = np.load(path); feat, lq, k, d = z['feat'], z['lq'], z['k'], z['d']
    nd, KB = d.max() + 1, k.max() + 1
    X = np.full((nd, KB), np.nan); Q = np.full((nd, KB), np.nan); X[d, k] = -feat[:, 9]; Q[d, k] = lq
    b = -phia; th = -phi0; qs = []
    for i in range(nd):
        last = None; armed = False
        for kk in range(KB - 1, 0, -1):
            x = X[i, kk]
            if np.isnan(x): continue
            if x <= b: armed = True
            elif armed and x >= th: last = kk; armed = False
        if last is not None: qs.append(np.exp(Q[i, last]))
    qs = np.array(qs); w = 1 / qs; w /= w.sum(); Ec = (w * qs).sum(); C = (w * qs ** 2).sum() / Ec ** 2
    S = np.array([qs[rng.choice(len(qs), N, p=w)].mean() for _ in range(20000)]) / Ec
    l = np.log(np.maximum(S, 1e-300))
    print(f'{path} PHIA {phia} PHI0 {phi0} N {N}: {len(qs)} paths; C = {C:.0f}, n_eff = N/C = {N / C:.1f}; sd of ln S {l.std():.3f}; '
          f'median ln(S/ES) {np.median(l):+.3f} (the typical replication reads ln tau that much too high); P(S < ES/2) {np.mean(S < 0.5):.3f}')
