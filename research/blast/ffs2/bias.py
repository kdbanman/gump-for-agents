#!/usr/bin/env python3
"""ffs2: the bias string of the skin chain from a gump density run.

  python3 research/blast/ffs2/bias.py research/blast/ffs2/data/dens_R17.txt

Reads the DENS lines of `rs R dens SEED GENS` (gump's mean density, over exposure, of the cells at depth k under
the watched face and >= 3 under the other seven) and prints k:p for k = 3 .. R-3, with depths k and R-k averaged
(the two groups are images of each other under the hull's central inversion). Also prints the largest difference
between the two halves of the run and between a depth and its mirror (a measure of the error)."""
import sys
R = None; d = {}
for l in open(sys.argv[1]):
    t = l.split()
    if t and t[0] == "DENSRUN": R = int(t[2])
    if t and t[0] == "DENS": d[int(t[1])] = (float(t[5]), float(t[7]), float(t[9]))
ks = [k for k in sorted(d) if 3 <= k <= R - 3]
half = max(abs(d[k][0] - d[k][1]) for k in ks)
mir = max(abs(d[k][2] - d[R - k][2]) for k in ks)
print(",".join(f"{k}:{(d[k][2] + d[R - k][2]) / 2:.4f}" for k in ks))
print(f"# R {R}: max |first half - second half| {half:.5f}, max |depth k - depth R-k| {mir:.5f}", file=sys.stderr)
