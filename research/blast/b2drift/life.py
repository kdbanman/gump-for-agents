#!/usr/bin/env python3
"""Quasi-stationary lifetime of the surrogate on a wrapped face (H,K),(0,D) by Fleming-Viot [measured].

R replicas from density 1/2; a replica that dies is replaced by a copy of a living one chosen at random; after `burn`
generations, h = deaths / replica-generations, ln tau = -ln h, error = 1/sqrt(deaths).

    python3 life.py H K D R burn steps seed
"""
import sys
import numpy as np
from kern import torus_graph, AT

H, K, D, R, burn, steps, seed = [int(v) for v in sys.argv[1:8]]
rng = np.random.default_rng(seed)
cells, nb = torus_graph(H, K, D)
nbi = np.array(nb)
x = (rng.random((R, len(cells))) < 0.5).astype(np.uint8)
deaths = 0; expo = 0; dens = 0.0
for t in range(burn + steps):
    x = (rng.random(x.shape) < AT[x, x[:, nbi].sum(2)]).astype(np.uint8)
    dead = ~x.any(1)
    nd = int(dead.sum())
    if t >= burn:
        deaths += nd; expo += R
        if t % 50 == 0:
            dens += x[~dead].mean() * 50
    if nd:
        live = np.flatnonzero(~dead)
        x[dead] = x[rng.choice(live, nd)]
print('torus (%d,%d),(0,%d): %d cells, deaths %d in %d replica-generations: ln tau = %.4f +- %.4f, density %.4f'
      % (H, K, D, len(cells), deaths, expo, np.log(expo / max(deaths, 1)), 1 / np.sqrt(max(deaths, 1)), dens / steps))
