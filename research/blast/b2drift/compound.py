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
import sys, os
import numpy as np

G0 = int(sys.argv[1]); a = int(sys.argv[2]); files = sys.argv[3:]
rows, psi, psig, psi2, psi2g, fr, frg = [], [], [], [], [], [], []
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
        elif line.startswith('FRESHG'):
            frg.append(np.array([int(x) for x in line.split(':')[1].split()]))
        elif line.startswith('FRESH '):
            fr.append(np.array([int(x) for x in line.split(':')[1].split()]))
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


def wslope(cnts, n, x1, x2):
    xs = np.arange(x1, x2 + 1); c = np.array([cnts[x - 1] for x in xs], float)
    if (c < 1).any():
        return float('nan')
    y = np.log(c / n); w = c                                  # Poisson: var(ln c) = 1/c
    X = np.vstack([np.ones_like(xs), xs]).T
    b = np.linalg.solve(X.T @ (X * w[:, None]), X.T @ (w * y))
    return -b[1]


def window(P, G, x1, x2, label):
    tot = sum(P); n = tot[0]; cn = tot[2:]
    s_all = wslope(cn, n, x1, x2)
    Gs = np.array(G); ng = 10
    gsum = [sum(Gs[i::ng]) for i in range(ng)]                 # group g of every file pooled
    jk = [wslope(cn - g_[2:], n - g_[0], x1, x2) for g_ in gsum]
    jk = np.array(jk); err = np.sqrt((ng - 1) / ng * ((jk - jk.mean()) ** 2).sum())
    print('WINDOW %s x = %d..%d (%d-%d cells): weighted slope of -ln psi %.4f +- %.4f per unit = %.5f +- %.5f per cell (jackknife over %d groups)'
          % (label, x1, x2, x1 * per, x2 * per, s_all, err, s_all / per, err / per, ng))


W1, W2 = (int(os.environ.get('X1', 3)), int(os.environ.get('X2', 8)))
for label, P, G, fronts in (('one front', psi, psig, 1), ('two fronts (band)', psi2, psi2g, 2), ('fresh edge', fr, frg, 1)):
    if P:
        window(P, G, W1, W2, label)
        for u in range(1, 9):
            if 2 + u + 1 < len(sum(P)) and sum(P)[2 + u + 1] >= 3:
                window(P, G, u, u + 2, label)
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
if fr:
    F = sum(fr); P = sum(psi)
    print('fresh edge (FRESH lines, %d files, %d starts) against the free front (PSI): ln psi_fresh(x), ln psi(x), ratio' % (len(fr), F[0]))
    for x in range(1, len(F) - 1):
        if F[x + 1] == 0:
            break
        print('  x = %2d: fresh %8.3f (%5d events)   free %8.3f   ratio %.2f +- %.2f' % (x, np.log(F[x + 1] / F[0]), F[x + 1], np.log(P[x + 1] / P[0]),
              (F[x + 1] / F[0]) / (P[x + 1] / P[0]), (F[x + 1] / F[0]) / (P[x + 1] / P[0]) / np.sqrt(F[x + 1])))
prof = {}
for fn in files:
    for line in open(fn):
        if line.startswith('PROFILE layer'):
            lay = int(line.split()[2].rstrip(','))
            prof.setdefault(lay, []).append(np.array([float(x) for x in line.split(':')[1].split()]))
if prof:
    print('density of each real layer at d units behind the front (mean of %d files; bulk = mean over d = 30..59):' % len(prof[0]))
    for lay in sorted(prof):
        pr = np.mean(prof[lay], axis=0)
        print('  layer %d: d = 0..8: %s   bulk %.4f' % (lay, ' '.join('%.4f' % v_ for v_ in pr[:9]), pr[30:].mean()))
