#!/usr/bin/env python3
"""The Cramer-Lundberg exponent of a front from plain-running statistics [measured inputs, modelled tail].

Reads the COUNTS1 lines of `skin.py tail` outputs (one per replication) and pools them. Model of the front's
displacement per generation: a smooth part (drift v_s, variance s2_s, Gaussian) plus independent die-backs of
g >= G0 units with P(die-back >= g) = P0 * q^(g - G0) (P0 and q fitted on the pooled counts; q by the geometric
maximum likelihood on the retreats >= G0, i.e. q = m/(1+m), m = mean excess over G0). Then

    Lambda(kappa) = -kappa v_s + kappa^2 s2_s / 2 + P0 [ (1-q) e^(kappa G0) / (1 - q e^kappa) - 1 ],   kappa < theta = -ln q,

and kappa* is its positive root (the adjustment coefficient). v_s and s2_s are the measured speed and long-lag variance
with the die-backs' own mean and variance taken out. Errors: the scatter of the root over the replications taken one
at a time is printed, and the root for q moved by its binomial error.

    python3 lundberg.py G0 file1 file2 ...
"""
import sys
import numpy as np

G0 = int(sys.argv[1])
rows = []
for fn in sys.argv[2:]:
    for line in open(fn):
        if line.startswith('COUNTS1'):
            t = line.split()
            per, n, v, var20 = int(t[2]), int(t[4]), float(t[6]), float(t[8])
            c = np.array([int(x) for x in line.split(':')[1].split()])
            rows.append((per, n, v, var20, c))
per = rows[0][0]


def root(n, v, var, c):
    N0 = c[G0 - 1]                                   # retreats >= G0
    m = c[G0:].sum() / N0                            # mean excess
    q = m / (1 + m); P0 = N0 / n; theta = -np.log(q)
    mj = P0 * (G0 + q / (1 - q))                     # mean of the die-backs per generation
    ex2 = G0 ** 2 + (2 * G0 + 1) * q / (1 - q) + 2 * q * q / (1 - q) ** 2
    vs, s2 = v + mj, max(var - P0 * ex2, 1e-6)

    def lam(k, qq=q):
        return -k * vs + k * k * s2 / 2 + P0 * ((1 - qq) * np.exp(k * G0) / (1 - qq * np.exp(k)) - 1)
    lo, hi = 1e-6, theta - 1e-9
    for _ in range(200):
        mid = (lo + hi) / 2
        if lam(mid) < 0:
            lo = mid
        else:
            hi = mid
    k = lo
    dq = np.sqrt(q * (1 - q) ** 2 / N0)              # error of the geometric MLE
    ks = []
    for qq in (q - dq, q + dq):
        lo, hi = 1e-6, -np.log(qq) - 1e-9
        for _ in range(200):
            mid = (lo + hi) / 2
            if lam(mid, qq) < 0:
                lo = mid
            else:
                hi = mid
        ks.append(lo)
    gmax = max([g for g in range(1, 21) if c[g - 1] > 0])
    tail_beyond = P0 * (1 - q) * np.exp(k * G0) * (q * np.exp(k)) ** (gmax + 1 - G0) / (1 - q * np.exp(k))
    jump = P0 * ((1 - q) * np.exp(k * G0) / (1 - q * np.exp(k)) - 1)
    return dict(k=k, theta=theta, dtheta=dq / q, q=q, N0=N0, P0=P0, vs=vs, s2=s2, klo=min(ks), khi=max(ks), gmax=gmax,
                share=tail_beyond / jump)


singles = [root(n, v, var, c) for (_, n, v, var, c) in rows]
n = sum(r[1] for r in rows); c = sum(r[4] for r in rows)
v = sum(r[1] * r[2] for r in rows) / n; var = sum(r[1] * r[3] for r in rows) / n
p = root(n, v, var, c)
print('%d replications, %d front-generations, %d cells a unit; speed %.4f, long-lag variance %.4f; retreats >= g: %s'
      % (len(rows), n, per, v, var, ' '.join('%d:%d' % (g + 1, x) for g, x in enumerate(c) if x)))
print('die-backs >= %d units: %d events (%.2e a generation), q = %.4f, tail rate theta = %.3f +- %.3f per unit = %.4f +- %.4f per cell'
      % (G0, p['N0'], p['P0'], p['q'], p['theta'], p['dtheta'], p['theta'] / per, p['dtheta'] / per))
ks = np.array([s_['k'] for s_ in singles])
print('adjustment coefficient kappa* = %.3f per unit = %.4f per cell; with q -+ its error: %.3f .. %.3f (%.4f .. %.4f per cell); '
      'replications one at a time: mean %.3f, sd %.3f (%.4f +- %.4f per cell, error of the mean)'
      % (p['k'], p['k'] / per, p['klo'], p['khi'], p['klo'] / per, p['khi'] / per, ks.mean(), ks.std(ddof=1) if len(ks) > 1 else 0,
         ks.mean() / per, (ks.std(ddof=1) / np.sqrt(len(ks)) / per) if len(ks) > 1 else 0))
print('share of the die-back term at the root that comes from retreats larger than any observed (> %d units): %.2f'
      % (p['gmax'], p['share']))
