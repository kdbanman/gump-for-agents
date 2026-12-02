#!/usr/bin/env python3
"""Fill SWEEP.md section 7.4-7.5 from the plain-counting runs (the numbers of the text are computed, not typed).

    python3 fill74.py TEMPLATE plain12_files...      > section text on stdout

Uses compound.py's own estimators by importing nothing: the same weighted slope and jackknife are re-done here.
"""
import sys
import numpy as np

tmpl = open(sys.argv[1]).read()
files = sys.argv[2:]
psi, psig, psi2, psi2g, fr, prof, wake = [], [], [], [], [], {}, []
for fn in files:
    for line in open(fn):
        v = line.split(':')
        if line.startswith('PSI '):
            psi.append(np.array([int(x) for x in v[1].split()]))
        elif line.startswith('PSIG'):
            psig.append(np.array([int(x) for x in v[1].split()]))
        elif line.startswith('PSI2 '):
            psi2.append(np.array([int(x) for x in v[1].split()]))
        elif line.startswith('PSI2G'):
            psi2g.append(np.array([int(x) for x in v[1].split()]))
        elif line.startswith('FRESH '):
            fr.append(np.array([int(x) for x in v[1].split()]))
        elif line.startswith('PROFILE layer'):
            prof.setdefault(int(line.split()[2].rstrip(',')), []).append(np.array([float(x) for x in v[1].split()]))
        elif line.startswith('WAKE'):
            wake.append(line.strip())
per = 6


def wslope(cn, n, x1, x2):
    xs = np.arange(x1, x2 + 1); c = np.array([cn[x - 1] for x in xs], float)
    if (c < 1).any():
        return float('nan')
    y = np.log(c / n); w = c
    X = np.vstack([np.ones_like(xs), xs]).T
    return -np.linalg.solve(X.T @ (X * w[:, None]), X.T @ (w * y))[1]


def window(P, G, x1, x2):
    tot = sum(P); n = tot[0]; cn = tot[2:]
    s = wslope(cn, n, x1, x2)
    gs = [sum(G[i::10]) for i in range(10)]
    jk = np.array([wslope(cn - g[2:], n - g[0], x1, x2) for g in gs])
    return s, np.sqrt(9 / 10 * ((jk - jk.mean()) ** 2).sum())


def f(v, e, d=4):
    return '%.*f ± %.*f' % (d, v, d, e)


s38, e38 = window(psi, psig, 3, 8); s49, e49 = window(psi, psig, 4, 9); b38, eb38 = window(psi2, psi2g, 3, 8)
P = sum(psi); P2 = sum(psi2)
rows = ['| x (units) | cells | ln ψ, one front | events | local slope per cell (x−1…x+1) | ln ψ₂, band | events |',
        '|---|---|---|---|---|---|---|']
for x in range(1, 11):
    loc = ''
    if x >= 2 and P[2 + x] >= 3:
        sl, el = window(psi, psig, x - 1, x + 1); loc = f(sl / per, el / per)
    rows.append('| %d | %d | %.3f | %d | %s | %s | %d |' % (x, x * per, np.log(P[1 + x] / P[0]), P[1 + x], loc,
                '%.3f' % np.log(P2[1 + x] / P2[0]) if P2[1 + x] else '', P2[1 + x]))
table = '%d runs, %d starts (one front), %d (bands).\n\n' % (len(psi), P[0], P2[0]) + '\n'.join(rows)
diff = 0.2018 - s38 / per
F = sum(fr)
fr1 = (F[2] / F[0]) / (P[2] / P[0]); fr2 = (F[3] / F[0]) / (P[3] / P[0])
wl = ''
if wake:
    # pool the WAKE lines: "k: mean (count)"
    tot = {}; allm = []
    for w_ in wake:
        allm.append(float(w_.split('all generations ')[1].split()[0]))
        for part in w_.split('retreat >= 3 units: ')[1].split('  '):
            k, rest = part.split(':'); m_, c_ = rest.split('(')
            c_ = int(c_.rstrip(')')); tot.setdefault(int(k), [0.0, 0]); tot[int(k)][0] += float(m_) * c_; tot[int(k)][1] += c_
    wl = ('before a one-generation retreat of ≥ 3 units (pooled WAKE lines, %d runs), the mean face density of the '
          'four units behind the front, k generations earlier, is %s, against %.4f over all generations.'
          % (len(wake), ', '.join('%.3f (k = %d)' % (tot[k][0] / tot[k][1], k) for k in sorted(tot)), np.mean(allm)))
rep = {'PLAIN12TABLE': table, 'SLOPE38C': f(s38 / per, e38 / per), 'SLOPE38': f(s38, e38, 3), 'SLOPE49C': f(s49 / per, e49 / per),
       'DIFF': '%.4f' % diff, 'ZSCORE': '%.1f' % (diff / (e38 / per)), 'BAND38': f(b38 / per, eb38 / per),
       'FRESH1': '%.2f ± %.2f' % (fr1, fr1 / np.sqrt(F[2])), 'FRESH2': '%.2f ± %.2f' % (fr2, fr2 / np.sqrt(F[3])),
       'WAKELINE': wl}
for k in sorted(rep, key=len, reverse=True):
    tmpl = tmpl.replace(k, rep[k])
print(tmpl, end='')
