#!/usr/bin/env python3
"""The ruin curve of a front: measured by plain counting (`ruin.py plain`, PSI / PSI2 lines) against the compound
model of lundberg.py (smooth Gaussian advance + independent one-generation die-backs >= G0 with a geometric tail),
whose ruin curve is computed here by Monte Carlo under the Lundberg tilt (exact for the model: the likelihood ratio
of the tilted walk is exp(kappa* S), so psi(x) = E_Q[exp(kappa* S_tau) ; S reaches -x before +a]).

    python3 compound.py G0 a file1 file2 ...       (files: outputs of `ruin.py plain`)

Prints: the model's parameters and kappa*; for one front (PSI) and for two fronts summed (PSI2: the width of a band
whose two ends are independent fronts), ln psi(x) measured (pooled counts; error from the scatter of the groups of
replicas, PSIG / PSI2G lines, over all files) and ln psi(x) of the model; local slopes of -ln psi over x..x+2.
"""
import sys
import numpy as np

G0 = int(sys.argv[1]); a = int(sys.argv[2]); files = sys.argv[3:]
rows, psi, psig, psi2, psi2g = [], [], [], [], []
for fn in files:
    for line in open(fn):
        if line.startswith('COUNTS1'):
            t = line.split()
            per, n, v, var20 = int(t[2]), int(t[4]), float(t[6]), float(t[8])
            c = np.array([int(x) for x in line.split(':')[1].split()])
            rows.append((per, n, v, var20, c))
        elif line.startswith('PSI '):
            psi.append(np.array([int(x) for x in line.split(':')[1].split()]))
        elif line.startswith('PSIG'):
            psig.append(np.array([int(x) for x in line.split(':')[1].split()]))
        elif line.startswith('PSI2 '):
            psi2.append(np.array([int(x) for x in line.split(':')[1].split()]))
        elif line.startswith('PSI2G'):
            psi2g.append(np.array([int(x) for x in line.split(':')[1].split()]))
per = rows[0][0]
n = sum(r[1] for r in rows); c = sum(r[4] for r in rows)
v = sum(r[1] * r[2] for r in rows) / n; var = sum(r[1] * r[3] for r in rows) / n
N0 = c[G0 - 1]; m = c[G0:].sum() / N0
q = m / (1 + m); P0 = N0 / n; theta = -np.log(q)
mj = P0 * (G0 + q / (1 - q))
ex2 = G0 ** 2 + (2 * G0 + 1) * q / (1 - q) + 2 * q * q / (1 - q) ** 2
vs, s2 = v + mj, max(var - P0 * ex2, 1e-6)


def lam(k):
    return -k * vs + k * k * s2 / 2 + P0 * ((1 - q) * np.exp(k * G0) / (1 - q * np.exp(k)) - 1)


lo, hi = 1e-6, theta - 1e-9
for _ in range(200):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if lam(mid) < 0 else (lo, mid)
ks = lo
print('%d files, %d front-generations, %d cells a unit; speed %.4f, long-lag variance %.4f; die-backs >= %d: %d, q = %.4f, theta = %.3f per unit (%.4f per cell); smooth part: drift %.4f, variance %.4f; kappa* = %.4f per unit = %.5f per cell'
      % (len(files), n, per, v, var, G0, N0, q, theta, theta / per, vs, s2, ks, ks / per))

# tilted law: Gaussian N(vs - ks s2, s2); jump 0 w.p. (1-P0)/Zj, else G0 + Geom(r), r = q e^ks
Zj = (1 - P0) + P0 * (1 - q) * np.exp(ks * G0) / (1 - q * np.exp(ks))
pJ0 = (1 - P0) / Zj; r = q * np.exp(ks)
rng = np.random.default_rng(7)
XMAX = 30


def model(fronts, npaths=400000):
    acc = np.zeros(XMAX + 1)
    for _ in range(npaths // 100000):
        S = np.zeros(100000); alive = np.ones(100000, bool); crossed = np.zeros((XMAX + 1, 100000), bool)
        for t in range(4000):
            idx = np.flatnonzero(alive)
            if not len(idx):
                break
            d = np.zeros(len(idx))
            for _f in range(fronts):
                J = np.where(rng.random(len(idx)) < pJ0, 0, G0 + rng.geometric(1 - r, len(idx)) - 1)
                d += rng.normal(vs - ks * s2, np.sqrt(s2), len(idx)) - J
            S[idx] += d
            up = S[idx] >= a
            for x in range(1, XMAX + 1):
                new = (~crossed[x, idx]) & (S[idx] <= -x) & ~up
                if new.any():
                    acc[x] += np.exp(ks * S[idx[new]]).sum(); crossed[x, idx[new]] = True
            alive[idx[up | (S[idx] <= -XMAX)]] = False
    return np.log(np.maximum(acc / npaths, 1e-300))


def measured(P, G):
    P = sum(P); lp = np.log(np.maximum(P[2:], 0.5) / P[0])
    G = np.array(G); gl = np.log(np.maximum(G[:, 2:], 0.5) / G[:, :1])
    err = gl.std(0, ddof=1) / np.sqrt(len(G))
    return lp, err, P[2:]


for label, P, G, fronts in (('one front', psi, psig, 1), ('two fronts (band)', psi2, psi2g, 2)):
    if not P:
        continue
    lp, err, cnt = measured(P, G)
    mod = model(fronts)
    print('%s: ln psi(x), x = units of retreat (cells = %d x); measured (count) vs model' % (label, per))
    for x in range(1, len(lp) + 1):
        if cnt[x - 1] == 0 and x > 1 and cnt[x - 2] == 0:
            break
        sl = ''
        if x + 2 <= len(lp) and cnt[x + 1] >= 5:
            sm = (lp[x - 1] - lp[x + 1]) / 2; mm = (mod[x] - mod[x + 2]) / 2
            sl = '   local slope x..x+2: measured %.3f (%.4f per cell), model %.3f (%.4f per cell)' % (sm, sm / per, mm, mm / per)
        print('  x = %2d (%3d cells): measured %8.3f +- %.3f (%7d events)   model %8.3f%s' % (x, x * per, lp[x - 1], err[x - 1], cnt[x - 1], mod[x], sl))
    print('  model beyond: ' + ' '.join('%d:%.2f' % (x, mod[x]) for x in range(len(lp) + 1, XMAX + 1, 1)))
    print('  model local slopes per cell (x..x+2): ' + ' '.join('%d:%.4f' % (x, (mod[x] - mod[x + 2]) / 2 / per) for x in range(1, XMAX - 1)))
