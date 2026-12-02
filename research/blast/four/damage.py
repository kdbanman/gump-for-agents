#!/usr/bin/env python3
"""The face's measured answer to the flip of one cell (rows run with NZD_DAMAGE), against the products of mean answers.

    python3 research/blast/four/damage.py

Per layer and regime (all counted lanes / lanes whose face had <= 15 live cells at the flip): the mean signed change
of the watched face's population t generations after one core cell of the layer is made alive rather than dead, at
its first arrival and summed over the first 8 and 16 generations (errors: the per-generation errors added in
quadrature, which ignores their correlation and is too small for the sums).
"""
import glob, math, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
out = {}
for f in sorted(glob.glob(os.path.join(HERE, 'data', 'rows', 'dmg*.txt'))):
    for l in open(f):
        if l.startswith('DMG'):
            t = l.split(); k = int(t[2]); z = t[5]; n = float(t[7])
            v = [(float(a.split(':')[1].split('(')[0]), float(a.split('(')[1].rstrip(')'))) for a in t[9:] if ':' in a]
            out[(k, z)] = (n, v)
print(f'{"layer":5s} {"regime":6s} {"flips":>9s} | first arrival (t, value +- error) | sum t <= 8 | sum t <= 16')
for (k, z), (n, v) in sorted(out.items()):
    t0 = next(i for i, (m, e) in enumerate(v) if e > 0)
    s8 = sum(m for m, e in v[:8]); e8 = math.sqrt(sum(e * e for m, e in v[:8])); s16 = sum(m for m, e in v); e16 = math.sqrt(sum(e * e for m, e in v))
    print(f'{k:5d} {z:6s} {n:9.3e} | t = {t0 + 1}: {v[t0][0]:+.5f} +- {v[t0][1]:.5f} | {s8:+.4f} +- {e8:.4f} | {s16:+.4f} +- {e16:.4f}')
for z in ('all', 'low'):
    if (2, z) in out:
        base = sum(m for m, e in out[(2, z)][1][:8])
        print(f'sum t <= 8 relative to layer 2 ({z}): ' + '  '.join(f'{k}: {sum(m for m, e in out[(k, z)][1][:8]) / base:+.3f}' for k in (1, 2, 3, 4, 5) if (k, z) in out))
