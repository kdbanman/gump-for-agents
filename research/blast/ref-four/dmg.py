#!/usr/bin/env python3
"""ref-four: the face's answer to the flip of one core cell (rf RF_DMG rows), per layer and per kind of cell.

  python3 research/blast/ref-four/dmg.py ROW [ROW ...]

A DMG line: cell, depth under the watched face, smallest depth under the other faces (dmin), regime (all / low:
face <= 15 at the flip), number of lane-flips, then t:mean(err) for t = 1..T. Per layer: the mean over its core
cells at each t (error: from the per-cell errors), split into cells with dmin = 3 and dmin >= 4 where both occur.
"""
import math, re, sys
from collections import defaultdict

rows = defaultdict(list)
for path in sys.argv[1:]:
    last = {}   # the row prints its cumulative DMG block at every checkpoint: keep the last one per cell and regime
    for line in open(path):
        if line.startswith("DMG "):
            p = line.split()
            last[(path, p[1], p[2], p[3], p[8])] = line
    for line in last.values():
        p = line.split()
        depth, dmin, regime = int(p[5]), int(p[7]), p[8]
        vals = [(float(m), float(e)) for m, e in re.findall(r"\d+:([+-][\d.]+)\(([\d.]+)\)", line)]
        rows[(depth, regime)].append((dmin, vals))


def mean(cells, t):
    if not cells:
        return None
    m = sum(v[t][0] for _, v in cells) / len(cells)
    e = math.sqrt(sum(v[t][1] ** 2 for _, v in cells)) / len(cells)
    return m, e


for (depth, regime), cells in sorted(rows.items()):
    T = len(cells[0][1])
    groups = [("all cells", cells)]
    if len({d for d, _ in cells}) > 1:
        groups += [(f"dmin {d}", [c for c in cells if c[0] == d]) for d in sorted({d for d, _ in cells})]
    for name, cs in groups:
        s = "  ".join("t%d %+.5f ± %.5f" % ((t + 1,) + mean(cs, t)) for t in range(T))
        print(f"layer {depth} {regime:3s} {name:9s} ({len(cs):2d} cells): {s}")
