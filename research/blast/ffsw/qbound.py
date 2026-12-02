#!/usr/bin/env python3
"""What any splitting on a given coordinate can gain, read from the committor along real death paths.

    python3 research/blast/ffsw/qbound.py NPZ [NPZ ...]       (NPZ = research/scratch/blast/ffsw/qfeat_H_K_D.npz from qfeat.py)

For a coordinate xi (oriented: larger = nearer death), a basin xi <= b (b = median of xi over the states with k >= 20)
and a level theta > b, take on every death path the state of its last first-crossing of theta since a visit to the
basin (the crossing a forward-flux run would store for this death); q = its measured committor. Over the deaths, with E_d the mean
over death paths:
  G = 1/E_d[q]           an upper bound on the variance gain over plain running of ANY estimator that counts first
                          crossings of theta by plain running and then estimates the death probability of the crossing
                          states, even at no cost (forward flux, fixed-effort splitting, look-ahead clones): such an
                          estimator is (crossings / exposure) x (mean of q over the crossing states); per crossing its
                          relative variance is 1 (the count) + (E_c[q^2] - E_c[q]^2)/E_c[q]^2 (the spread) = E_c[q^2]/E_c[q]^2,
                          while plain running has 1/E_c[q]; the ratio is E_c[q]/E_c[q^2] = 1/E_d[q], since the death paths
                          weight the crossing states by q (E_c[q^2]/E_c[q] = E_d[q], E_c[q] = 1/E_d[1/q]).
  C = E_d[q] E_d[1/q]     = E_c[q^2]/E_c[q]^2, the factor by which the spread of q among the crossing states inflates
                          the variance of a stage started from them (1 = all crossing states equally close to death).
A state with no dead clone counts as q = 0.5/run. Paths with no such crossing inside the 31 generations are left out.
"""
import sys
import numpy as np


def load(path):
    z = np.load(path); feat, lq, k, d, A = z['feat'], z['lq'], z['k'], z['d'], int(z['A'])
    nd, KB = d.max() + 1, k.max() + 1
    F = np.full((nd, KB, feat.shape[1]), np.nan); Q = np.full((nd, KB), np.nan)
    F[d, k] = feat; Q[d, k] = lq
    sel = (k >= 3) & (feat[:, 8] > 0)
    X = feat[sel] / A; X = np.column_stack([np.ones(sel.sum()), X, X[:, :9] ** 2]); coef, *_ = np.linalg.lstsq(X, lq[sel], rcond=None)
    Xa = feat / A; Xa = np.column_stack([np.ones(len(feat)), Xa, Xa[:, :9] ** 2]); fit = Xa @ coef; fit[feat[:, 8] == 0] = 0.0
    FIT = np.full((nd, KB), np.nan); FIT[d, k] = fit
    return A, Q, F, FIT


rng = np.random.default_rng(11)
for path in sys.argv[1:]:
    A, Q, F, FIT = load(path); nd, KB = Q.shape
    coords = {'ln q itself (measured; the ideal coordinate)': Q,
              'fitted score (least squares of ln q on deterministic features)': FIT,
              'minus face population now': -F[:, :, 0],
              'minus face population next generation (ffs)': -F[:, :, 5],
              'minus cluster score PHI of the next face (ffsphi)': -F[:, :, 9],
              'face population two generations ahead (the boom, upward)': F[:, :, 8],
              'share of 16 clones that die (binomial draw from the measured q: the predecessor\'s ladder at best)':
                  np.where(np.isnan(Q), np.nan, np.random.default_rng(5).binomial(16, np.exp(np.nan_to_num(Q, nan=-50))) / 16)}
    print(f'{path}: A = {A}, {nd} death paths, k = 1 .. {KB - 1}')
    for name, X in coords.items():
        print(f'  coordinate: {name}')
        vals = np.unique(np.nanpercentile(X[:, 1:], np.linspace(50, 99.5, 12)))
        if name.startswith('ln q'): vals = np.array([-9, -8, -7, -6, -5, -4, -3, -2, -1.0])
        if name.startswith('fitted'): vals = np.array([-8, -7, -6, -5, -4, -3, -2, -1.0])
        if name.startswith('share'): vals = np.array([1, 2, 4, 8, 12]) / 16 - 1e-9
        b = np.nanmedian(X[:, 20:])                                      # the basin: xi at or below its typical living value
        print(f'     basin: xi <= {b:.2f} (median over k >= 20)')
        print('     theta    paths  E_d[q]   G=1/E_d[q] (bootstrap sd)   C=E_d[q]E_d[1/q] (sd)  median k at crossing')
        for th in vals:
            if th <= b: continue
            qs, ks = [], []
            for i in range(nd):
                last = None; armed = False
                for k in range(KB - 1, 0, -1):                              # forward in time
                    x = X[i, k]
                    if np.isnan(x): continue
                    if x <= b: armed = True
                    elif armed and x >= th: last = k; armed = False
                if last is None: continue
                qs.append(np.exp(Q[i, last])); ks.append(last)
            if len(qs) < 20: continue
            qs = np.array(qs); Eq = qs.mean(); Ei = (1 / qs).mean()
            bs = rng.integers(0, len(qs), (400, len(qs))); gb = 1 / qs[bs].mean(1); cb = qs[bs].mean(1) * (1 / qs[bs]).mean(1)
            print(f'   {th:8.2f}   {len(qs):5d}   {Eq:.4f}   {1 / Eq:9.1f} +- {gb.std():6.1f}   {Eq * Ei:9.1f} +- {cb.std():7.1f}        {np.median(ks):.0f}')
