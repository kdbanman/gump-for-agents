#!/usr/bin/env python3
"""Pool isd.c rows: per tilt setting, the estimate of P(death at exactly step T) with its replication error, the
per-sample relative variance S2/m^2 - 1 (m = the untilted setting's estimate, the common target), the deviation of each
setting from the untilted one in combined errors, and the gain over the untilted setting (ratio of relative variances;
the cost per sample is the same).

    python3 research/blast/ffs/isan.py is45_*.txt
"""
import math, sys
rows = {}
for f in sys.argv[1:]:
    g = None; R = []
    for line in open(f):
        t = line.split()
        if t and t[0] == 'GEOM': g = {t[i]: t[i + 1] for i in range(1, len(t) - 1, 2)}
        if t and t[0] == 'RESULT': R.append({t[i]: float(t[i + 1]) for i in range(1, len(t) - 1, 2)})
    if R: rows[(float(g['q4']) - float(g['p4']), float(g['q5']) - float(g['p5']))] = (g, R)
allw = sum(r['eligible'] for _, R in rows.values() for r in R)
m = sum(r['est'] * r['eligible'] for _, R in rows.values() for r in R) / allw
bd = sum(r['basin_deaths'] for _, R in rows.values() for r in R); be = sum(r['basin_exposure'] for _, R in rows.values() for r in R)
print(f'pooled estimate of P(death at exactly step T) over all settings: {m:.4e} (not used below); basin death rate per lane-generation {bd / be:.4e} ({bd:.0f} deaths)')
def est(R):
    n = len(R); e = [r['est'] for r in R]; me = sum(e) / n; return me, math.sqrt(sum((x - me) ** 2 for x in e) / (n - 1) / n)
m, m_se = est(rows[(0.0, 0.0)][1])
base = None
for key in sorted(rows, key=lambda k: (k != (0.0, 0.0), k)):
    g, R = rows[key]; n = len(R); me, se = est(R)
    s2 = sum(r['s2'] * r['eligible'] for r in R) / sum(r['eligible'] for r in R)
    rv = s2 / m ** 2 - 1
    if base is None: base = rv
    print(f'delta4 {key[0]:+.4f} delta5 {key[1]:+.4f}: estimate {me:.4e} +- {se:.1e} ({n} replications, {sum(r["scores"] for r in R):.0f} scoring lanes); '
          f'(estimate - untilted)/combined error {(me - m) / math.sqrt(se ** 2 + m_se ** 2) if key != (0.0, 0.0) else 0.0:+.2f}; relative variance per sample {rv:.3e}; gain over no tilt {base / rv:.3f}')
