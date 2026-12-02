#!/usr/bin/env python3
"""The lead's own fit of a ruin curve from HIST lines (written without reading fit.py beyond its header): psi(x) =
share of starts pushed back x units or more; slope per face cell of -ln psi over x = X1..X2, least squares weighted
by the counts (the reviewed session's estimator) and the plain chord; error by deleting one HIST row (a file's group
of lanes) at a time.
  python3 research/audit/blastsweep/lead_fit.py CELLS_PER_UNIT X1 X2 FILE [FILE …]
"""
import sys, math
cpu = int(sys.argv[1]); x1 = int(sys.argv[2]); x2 = int(sys.argv[3])
rows = []
for f in sys.argv[4:]:
    for l in open(f):
        t = l.split()
        if t and t[0] == "HIST":
            n = int(t[3]); c = [int(v) for v in t[6:]]
            tail = [sum(c[x:]) for x in range(len(c))]
            rows.append((n, tail))


def fit(rs):
    n = sum(r[0] for r in rs)
    T = [sum(r[1][x] for r in rs) for x in range(x2 + 1)]
    xs = list(range(x1, x2 + 1)); y = [-math.log(T[x] / n) for x in xs]; w = [T[x] for x in xs]
    sw = sum(w); mx = sum(a * b for a, b in zip(w, xs)) / sw; my = sum(a * b for a, b in zip(w, y)) / sw
    slope = sum(a * (b - mx) * (c - my) for a, b, c in zip(w, xs, y)) / sum(a * (b - mx) ** 2 for a, b in zip(w, xs))
    chord = (y[-1] - y[0]) / (x2 - x1)
    return slope / cpu, chord / cpu, n, [-v for v in y], T[x2]


s, c, n, y, last = fit(rows)
k = len(rows)
jk = [fit(rows[:i] + rows[i + 1:])[:2] for i in range(k)]
es = math.sqrt((k - 1) / k * sum((a - s) ** 2 for a, _ in jk)); ec = math.sqrt((k - 1) / k * sum((b - c) ** 2 for _, b in jk))
print(f"{n:.3e} starts, {k} blocks, window {x1 * cpu}-{x2 * cpu} cells: weighted slope {s:.4f} +- {es:.4f}, chord {c:.4f} +- {ec:.4f} "
      f"per cell; ln psi at x={x1}..{x2}: " + " ".join(f"{v:.3f}" for v in y) + f"; events at x={x2}: {last}")
