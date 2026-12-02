#!/usr/bin/env python3
"""Which basin crossings carry the deaths? From the feature file of ffs.c (env FFS_FEAT=file): one line per basin
crossing that has a stage-1 success or a death among its descendants, and a 2% sample of the others, with its number
of death descendants, the populations of layers 0..7 under the watched face in the stored state (one generation before
the crossing when K = 1, at the crossing when K = 0) and the face's last 40 populations up to the crossing.

    python3 research/blast/ffs/carriers.py FILE
"""
import sys
import numpy as np
rows = []
for l in open(sys.argv[1]):
    t = l.split(); d = int(t[4]); s1 = int(t[6]); lay = [int(x) for x in t[10:18]]; h = [int(x) for x in t[19:]]
    if len(h) < 40: continue
    rows.append((d, s1, lay, h))
D = np.array([r[0] for r in rows]); S1 = np.array([r[1] for r in rows]); L = np.array([r[2] for r in rows], float); H = np.array([r[3] for r in rows], float)
bg = (D == 0) & (S1 == 0); car = D > 0; w = D[car].astype(float)
np.set_printoptions(precision=2, suppress=True, linewidth=200)
print(f'background sample {bg.sum()}, crossings with a death among their descendants {car.sum()}, deaths {D.sum()}, effective number of carriers (sum w)^2/sum w^2 = {w.sum() ** 2 / (w ** 2).sum():.1f}')
print('populations of layers 0..7 in the stored state:')
print('  background mean     ', L[bg].mean(0)); print('  background s.d.     ', L[bg].std(0))
print('  carriers, unweighted', L[car].mean(0)); print('  carriers, by deaths ', (L[car] * w[:, None]).sum(0) / w.sum())
print('face population, last 6 generations up to the crossing:')
print('  background          ', H[bg].mean(0)[-6:]); print('  carriers, unweighted', H[car].mean(0)[-6:]); print('  carriers, by deaths ', ((H[car] * w[:, None]).sum(0) / w.sum())[-6:])
