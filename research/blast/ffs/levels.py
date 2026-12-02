#!/usr/bin/env python3
"""Dips and their deadliness by level, from the stages of ffs.c / ffr.c replications (a by-product of the estimator).

    python3 research/blast/ffs/levels.py FILE [FILE ...]        (rows of one chain: same R, d)

For a level L (a watched-face population, when the coordinate is the population itself):
  nu(L) = rate, per hull-generation, of first entries into {population <= L} since the face was last at or above
          lamA (the living mean): flux x the product of the stage probabilities down to L; each replication that used
          L as a level gives one unbiased estimate; the mean and its standard error over those replications.
  q(L)  = the chance that such an entry ends in the face's death before it is back at lamA
        = (death rate pooled over ALL replications of the files) / nu(L).
"""
import math, sys
from collections import defaultdict

reps = {}
for f in sys.argv[1:]:
    for l in open(f):
        t = l.split()
        if not t: continue
        if t[0] == 'BASIN':
            kv = {t[i]: t[i + 1] for i in range(1, len(t) - 1, 2)}
            reps[(f, kv['seed'])] = dict(flux=float(kv['flux']), lam0=float(kv['lam0']), lamA=float(kv['lamA']), A=int(kv['A']), st=[], rate=None)
        elif t[0] == 'STAGE':
            kv = {t[i]: t[i + 1] for i in range(1, len(t) - 1, 2)}
            reps[(f, kv['seed'])]['st'].append((float(kv['to']), float(kv['p'])))
        elif t[0] == 'RESULT':
            kv = {t[i]: t[i + 1] for i in range(1, len(t) - 1, 2)}
            reps[(f, kv['seed'])]['rate'] = float(kv['rate'])
done = [r for r in reps.values() if r['rate'] is not None]
rate = sum(r['rate'] for r in done) / len(done)
nu = defaultdict(list)
for r in done:
    v = r['flux']; nu[r['lam0']].append(v)
    for lam, p in r['st']:
        if lam < 0: break
        v *= p; nu[lam].append(v)
A = done[0]['A']
print(f'{len(done)} replications, A = {A}, lamA = {sorted(set(r["lamA"] for r in done))}, pooled ln tau = {-math.log(rate):.4f}')
print(f'{"level L":>8s} {"L/A":>6s} {"reps":>5s} {"nu(L) per hull-generation":>28s} {"-ln nu":>8s} {"q(L)":>11s} {"-ln q":>7s}')
for L in sorted(nu, reverse=True):
    x = nu[L]; n = len(x)
    if n < 3: continue
    m = sum(x) / n; se = math.sqrt(sum((y - m) ** 2 for y in x) / (n - 1) / n)
    print(f'{L:8.1f} {L / A:6.3f} {n:5d} {m:14.4e} +- {se:9.2e} {-math.log(m):8.3f} {rate / m:11.3e} {-math.log(rate / m):7.3f}')
