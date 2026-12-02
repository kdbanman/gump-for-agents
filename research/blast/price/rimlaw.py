#!/usr/bin/env python3
"""rimlaw.py (successor): is a thin hull face's one-generation law a function of (p, r) alone (p live cells, r of them
on the rim)?  Reads data/pkr2_R{9,11}.txt (pkr2.c's "Q p r n mean var" rows).
    python3 research/blast/price/rimlaw.py          (45 -> 63 cells)
    python3 research/blast/price/rimlaw.py 11 13    (63 -> 84 cells; data/pkr2_R13.txt; 13b the second run, 13p both)
Prints, for 6 <= p <= 10: the (p, r) means and variances at 45 and 63 cells side by side, and the 63-cell g(p), w(p)
predicted from the 45-cell (p, r) rows reweighted by the 63-cell distribution of r given p (law of total variance),
against the measured ones; and theta = 2(g - 1)/w for both."""
import os
import numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
def read(R):
    Q = {}
    for l in open(os.path.join(D, f'pkr2_R{R}.txt')):  # R may be '13p' (the two 84-cell runs pooled)
        if l.startswith('Q '):
            _, p, r, n, m, v = l.split(); Q[(int(p), int(r))] = (float(n), float(m), float(v))
    return Q
import sys
ra, rb = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ('9', '11')
a, b = read(ra), read(rb)
AOF = {'7': 30, '9': 45, '11': 63, '13': 84, '13b': 84, '13p': 84}
worst = 0
for p in range(6, 11):
    print(f'p = {p}:  r   n, mean, var (R {ra})  |  n, mean, var (R {rb})   diff of means')
    for r in range(0, p + 1):
        if (p, r) in a and (p, r) in b:
            na, ma, va = a[(p, r)]; nb, mb, vb = b[(p, r)]
            flag = ''
            if na >= 20000 and nb >= 20000: worst = max(worst, abs(mb - ma)); flag = '*'
            print(f'      {r:2d} {na:9.0f} {ma:7.3f} {va:6.3f} | {nb:9.0f} {mb:7.3f} {vb:6.3f}   {mb - ma:+.3f} {flag}')
    rs = [r for r in range(p + 1) if (p, r) in b]; w63 = np.array([b[(p, r)][0] for r in rs]); w63 /= w63.sum()
    m63 = sum(w * b[(p, r)][1] for w, r in zip(w63, rs)); v63 = sum(w * (b[(p, r)][2] + b[(p, r)][1] ** 2) for w, r in zip(w63, rs)) - m63 ** 2
    ok = [(w, r) for w, r in zip(w63, rs) if (p, r) in a]; ws = np.array([w for w, r in ok]); ws /= ws.sum()
    mp = sum(w * a[(p, r)][1] for w, (_, r) in zip(ws, ok)); vp = sum(w * (a[(p, r)][2] + a[(p, r)][1] ** 2) for w, (_, r) in zip(ws, ok)) - mp ** 2
    rs45 = [r for r in range(p + 1) if (p, r) in a]; w45 = np.array([a[(p, r)][0] for r in rs45]); w45 /= w45.sum()
    m45 = sum(w * a[(p, r)][1] for w, r in zip(w45, rs45)); v45 = sum(w * (a[(p, r)][2] + a[(p, r)][1] ** 2) for w, r in zip(w45, rs45)) - m45 ** 2
    th = lambda m, v: 2 * (m / p - 1) / (v / p)
    na_, nb_ = AOF[ra], AOF[rb]
    print(f'   g, w, 2(g-1)/w:  {na_} measured {m45 / p:.4f} {v45 / p:.4f} {th(m45, v45):.4f};  {nb_} measured {m63 / p:.4f} {v63 / p:.4f} {th(m63, v63):.4f};'
          f'  {nb_} predicted from {na_} by the r-mix {mp / p:.4f} {vp / p:.4f} {th(mp, vp):.4f};  mean rim share {na_} {sum(w * r for w, r in zip(w45, rs45)) / p:.3f}, {nb_} {sum(w * r for w, r in zip(w63, rs)) / p:.3f}')
print(f'largest |difference of (p, r) means| with >= 20,000 counts at both sizes: {worst:.3f}')
