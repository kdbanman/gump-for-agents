#!/usr/bin/env python3
"""Transplant replays (trig.c, TRIG_MIX): which depths of the state k generations before a death carry its warning.

    python3 research/blast/ffs/tx.py FILE

For each k and variant v (own_fresh = the whole dying state; mixM = the dying state's real cells of the depth classes
in mask M on independent living lanes, bit d = depth d, d = 0..3, bit 4 = depth >= 4): L_v(k) = ln(mean over deaths of
s/e / P(D)), P(D) = the run's death rate per counted lane-generation; bootstrap error over deaths (200 resamples);
and the share L_v / L_own.
"""
import math, random, sys
from collections import defaultdict
f = sys.argv[1]; rp = defaultdict(dict); rate = None; x1 = {}
for line in open(f):
    t = line.split()
    if not t: continue
    if t[0] == 'END': rate = float(t[t.index('nu_fall') + 1])
    elif t[0] == 'RP':
        key = (t[1], t[2], t[3]); rp[key][(int(t[4]), t[5])] = (int(t[6]), int(t[7]))
        if t[5] == 'own_own': x1[(key, int(t[4]))] = int(t[9])
random.seed(2)
names = {1: 'face', 3: 'face+L1', 7: 'depths 0-2', 15: 'depths 0-3', 31: 'all (check)', 30: 'all but the face', 28: 'depths >= 2', 24: 'depths >= 3', 16: 'depths >= 4'}
if len(sys.argv) > 2 and sys.argv[2] == 'rim':      # runs with TRIG_MIXC=1
    names = {1: 'face+L1 outer band (dmo 0)', 2: 'face+L1 interior (dmo >= 1)', 3: 'face+L1', 15: 'all (check)'}
ks = sorted(set(k for d in rp.values() for (k, v) in d))
print(f'{f}: {len(rp)} deaths, P(D) = {rate:.4e}')
for k in ks:
    keys = [key for key in rp if x1.get((key, k)) == 1]
    vs = [v for v in ['own_fresh'] + [f'mix{m}' for m in names] if (k, v) in rp[keys[0]]]
    L = {}
    for v in vs:
        P = [rp[key][(k, v)][0] / rp[key][(k, v)][1] for key in keys]; n = len(P)
        m = sum(P) / n
        bs = []
        for _ in range(200):
            mm = sum(P[random.randrange(n)] for _ in range(n)) / n
            if mm > 0: bs.append(math.log(mm / rate))
        mb = sum(bs) / len(bs) if bs else 0.0; sb = math.sqrt(sum((x - mb) ** 2 for x in bs) / (len(bs) - 1)) if len(bs) > 1 else float("nan")
        L[v] = (math.log(m / rate) if m > 0 else float('-inf'), sb, m)
    lo = L['own_fresh'][0]
    print(f'k {k} ({len(keys)} deaths): ' + '; '.join(f'{v if v == "own_fresh" else names[int(v[3:])]}: {L[v][0]:.2f} +- {L[v][1]:.2f} ({L[v][0] / lo:.2f})' for v in vs))
