#!/usr/bin/env python3
"""Sensitivity of a death's fate to one cell (trig.c with TRIG_NFLIP).

    python3 research/blast/ffs/flip.py FILE

For each death and k: P0 = own_fresh (the dying state, fresh coins), P_c = the same with cell c inverted (flipF_c: a face
cell, flipL_c: a layer-1 cell). Over pairs where both counts are at least 10: the mean |ln P_c - ln P0|, the same expected
from binomial noise alone (sqrt(1/s0 + 1/s_c) x sqrt(2/pi)), the share with a ratio beyond 2 either way; over all pairs:
ln(mean P_c / mean P0), the average effect of a random one-cell perturbation on the death's probability.
"""
import math, sys
from collections import defaultdict
rp = defaultdict(dict)
for line in open(sys.argv[1]):
    t = line.split()
    if t and t[0] == 'RP': rp[(t[1], t[2], t[3])][(int(t[4]), t[5])] = (int(t[6]), int(t[7]), int(t[9]) if len(t) > 9 else 1)
ks = sorted(set(k for d in rp.values() for (k, v) in d))
for k in ks:
    for kind in ('F', 'L'):
        d_abs, d_noise, big, n, s0sum, scsum, m0, mc = [], [], 0, 0, 0.0, 0.0, 0, 0
        for key, d in rp.items():
            if d.get((k, 'own_own'), (0, 0, 0))[2] != 1: continue
            s0, e0, _ = d[(k, 'own_fresh')]
            for (kk, v), (sc, ec, _) in d.items():
                if kk != k or not v.startswith('flip' + kind): continue
                s0sum += s0 / e0; scsum += sc / ec; m0 += 1
                if s0 >= 10 and sc >= 10:
                    dl = math.log(sc / ec) - math.log(s0 / e0); d_abs.append(abs(dl)); d_noise.append(math.sqrt(1 / s0 + 1 / sc) * math.sqrt(2 / math.pi))
                    big += abs(dl) > math.log(2)
        nm = 'face' if kind == 'F' else 'layer 1'
        if d_abs:
            print(f'k {k}, one {nm} cell inverted: {len(d_abs)} resolved pairs of {m0}; mean |d ln P| {sum(d_abs) / len(d_abs):.3f} (binomial noise alone {sum(d_noise) / len(d_noise):.3f}); '
                  f'ratio beyond 2: {big / len(d_abs):.3f}; ln(mean P_flipped / mean P) over all pairs {math.log(scsum / s0sum):+.3f}')
