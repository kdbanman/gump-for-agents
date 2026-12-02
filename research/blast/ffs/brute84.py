#!/usr/bin/env python3
"""Pool brute-force counts of the watched face's deaths: nzd.c BRUTE lines (watched, exposure) and trig.c END lines
(deaths, exposure) per file group; ln tau = ln(sum exposure / sum deaths) +- 1/sqrt(deaths).

    python3 research/blast/ffs/brute84.py FILE [FILE ...]
"""
import math, sys
E = 0.0; n = 0
for f in sys.argv[1:]:
    for line in open(f):
        t = line.split()
        if not t: continue
        kv = {t[i]: t[i + 1] for i in range(1, len(t) - 1, 2)}
        if t[0] == 'BRUTE': E += float(kv['exposure']); n += int(kv['watched'])
        if t[0] == 'END': E += float(kv['exposure']); n += int(kv['deaths'])
print(f'{len(sys.argv) - 1} files: exposure {E:.4e} lane-generations, {n} deaths, ln tau = {math.log(E / n):.4f} +- {1 / math.sqrt(n):.4f}')
