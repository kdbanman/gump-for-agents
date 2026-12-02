#!/usr/bin/env python3
"""Coin biases by depth from a gump layer run (nzd with NZD_LAYERS=1, no noise): the mean density, over all counted
hull-generations, of the cells at depth k under the watched face and at depth >= 3 under the other seven (the cells
column A replaces). Prints "k:v,..." for k = 1 .. (the deepest layer with such cells) and each group's size.

    python3 research/blast/ffs/biases.py FILE [DMIN]        (DMIN: print only depths >= DMIN)
"""
import sys
from collections import defaultdict
tot = defaultdict(float); cnt = defaultdict(int); ful = defaultdict(float); fcnt = defaultdict(int)
for l in open(sys.argv[1]):
    if l.startswith('CELL '):
        t = l.split(); dep, dmo, v = int(t[5]), int(t[6]), float(t[8])
        ful[dep] += v; fcnt[dep] += 1
        if dmo >= 3: tot[dep] += v; cnt[dep] += 1
    if l.startswith('CELLN'): print('# counted hull-generations', l.split()[2], file=sys.stderr)
dmin = int(sys.argv[2]) if len(sys.argv) > 2 else 1
print(','.join(f'{k}:{tot[k] / cnt[k]:.4f}' for k in sorted(cnt) if k >= dmin and k >= 1))
print('# sizes ' + ' '.join(f'{k}({cnt[k]})' for k in sorted(cnt) if k >= 1), file=sys.stderr)
print('# face density %.4f; whole layers ' % (ful[0] / fcnt[0]) + ' '.join(f'{k}:{ful[k] / fcnt[k]:.4f}' for k in sorted(fcnt) if 1 <= k <= 8), file=sys.stderr)
