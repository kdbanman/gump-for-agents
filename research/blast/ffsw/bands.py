#!/usr/bin/env python3
"""Band-hole spectrum of a wrapped face in gump's living state, from data/holes_H_K_D_s*.txt (ffsw ... dens ... holes).

    python3 research/blast/ffsw/bands.py H K D [NMIN=30] [NMAX=200] [new]

A band (b, w) is w consecutive bins of the coordinate across the shortest loop; it wraps the torus the short way and
holds n = w A / nbins cells on average. rho_w = (number of (face, lane, generation, b) with the band empty) /
(2 x nbins x lane-generations); "new" uses bands empty now and not one generation earlier. Printed: -ln rho_w, the
marginal cost per cell over one period of the bin pattern, and fits of -ln rho = a + c n + alpha ln n on
NMIN <= n <= NMAX (alpha free, and alpha fixed to 0). Errors: scatter of the per-file (per-seed) values.
"""
import glob, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
H, K, D = map(int, sys.argv[1:4])
NMIN = float(sys.argv[4]) if len(sys.argv) > 4 else 30
NMAX = float(sys.argv[5]) if len(sys.argv) > 5 else 200
col = 1 if len(sys.argv) > 6 and sys.argv[6] == 'new' else 0
A = 3 * H * D
runs = []
for f in sorted(glob.glob(os.path.join(HERE, 'data', f'holes_{H}_{K}_{D}_s*.txt'))):
    lg = None; cnt = {}; frozen = 0; per = 1; nb = None
    for line in open(f):
        t = line.split()
        if t[0] == 'BANDS':
            nb = int(t[t.index('nbins') + 1]); lg = float(t[t.index('lane_generations') + 1]); loop2 = int(t[t.index('loop2') + 1])
            cpb = [int(x) for x in t[t.index('cells_per_bin') + 1:t.index('lane_generations')]]
            per = next(p for p in range(1, len(cpb)) if cpb[:len(cpb) - p] == cpb[p:]) if len(set(cpb)) > 1 else 1
        elif t[0] == 'BAND':
            cnt[int(t[2])] = (float(t[4]), float(t[6]))
        elif t[0] == 'GUARD':
            frozen = int(t[-1])
    if lg:
        runs.append((lg, cnt, frozen))
if not runs:
    sys.exit('no rows')
print(f'({H},{K}),(0,{D}): A = {A}, shortest loop^2 {loop2}, {nb} bins of {A / nb:.2f} cells on average (pattern period {per}), '
      f'{len(runs)} files, {sum(r[0] for r in runs):.3e} lane-generations, frozen lanes {sum(r[2] for r in runs)}; counts: {"newly empty" if col else "empty"}')
wmax = max(w for r in runs for w in r[1])
tot = sum(r[0] for r in runs)


def lnrho(r, w):
    c = r[1].get(w, (0, 0))[col]
    return -np.log(c / (2 * nb * r[0])) if c > 0 else np.nan


print('   w  cells      count  -ln rho (pooled)  +-(files)   marginal cost per cell over the last period  +-')
rows = []
for w in range(1, wmax + 1):
    c = sum(r[1].get(w, (0, 0))[col] for r in runs)
    if c < 20:
        break
    y = -np.log(c / (2 * nb * tot)); ys = np.array([lnrho(r, w) for r in runs])
    e = np.nanstd(ys, ddof=1) / np.sqrt(np.sum(~np.isnan(ys))) if np.sum(~np.isnan(ys)) > 1 else np.nan
    m = me = np.nan
    if w > per:
        cp = sum(r[1].get(w - per, (0, 0))[col] for r in runs); m = np.log(cp / c) / (per * A / nb)
        ms = np.array([(lnrho(r, w) - lnrho(r, w - per)) / (per * A / nb) for r in runs])
        me = np.nanstd(ms, ddof=1) / np.sqrt(np.sum(~np.isnan(ms))) if np.sum(~np.isnan(ms)) > 1 else np.nan
    rows.append((w, w * A / nb, c, y, e, m, me))
    print(f'{w:4d} {w * A / nb:6.1f} {c:10.0f}  {y:9.4f}        {e:7.4f}    {m:8.5f}  {me:8.5f}')


def fit(r, free):
    ws = [w for w in range(1, wmax + 1) if NMIN <= w * A / nb <= NMAX and r[1].get(w, (0, 0))[col] >= 30 and w % per == 0]
    n = np.array([w * A / nb for w in ws]); y = np.array([lnrho(r, w) for w in ws]); sg = np.array([1 / np.sqrt(r[1][w][col]) for w in ws])
    X = np.stack([np.ones_like(n), n] + ([np.log(n)] if free else []), 1)
    p = np.linalg.lstsq(X / sg[:, None], y / sg, rcond=None)[0]
    return p, len(ws)


pooled = (tot, {w: tuple(sum(r[1].get(w, (0, 0))[q] for r in runs) for q in (0, 1)) for w in range(1, wmax + 1)}, 0)
for free in (True, False):
    p0, k = fit(pooled, free); ps = np.array([fit(r, free)[0] for r in runs]); er = ps.std(0, ddof=1) / np.sqrt(len(runs)) if len(runs) > 1 else ps[0] * np.nan
    s = f'fit -ln rho = a + c n' + (' + alpha ln n' if free else '') + f' on {NMIN:g} <= n <= {NMAX:g} ({k} widths): a = {p0[0]:.3f} +- {er[0]:.3f}, c = {p0[1]:.5f} +- {er[1]:.5f}'
    if free:
        s += f', alpha = {p0[2]:.3f} +- {er[2]:.3f}'
    print(s)

# ---- which form? (pooled counts, Poisson weights; chi2 here is relative: counts of neighbouring widths share holes) ----
ws = [w for w in range(1, wmax + 1) if NMIN <= w * A / nb <= NMAX and pooled[1][w][col] >= 30 and w % per == 0]
n = np.array([w * A / nb for w in ws]); y = np.array([lnrho(pooled, w) for w in ws]); sg = np.array([1 / np.sqrt(pooled[1][w][col]) for w in ws])


def lsq(cols):
    X = np.stack(cols, 1); p = np.linalg.lstsq(X / sg[:, None], y / sg, rcond=None)[0]
    return p, (((X @ p - y) / sg) ** 2).sum()


one = np.ones_like(n)
p, chi = lsq([one, n]); print(f'forms on {NMIN:g} <= n <= {NMAX:g} ({len(ws)} widths), relative chi2:  a + c n: c = {p[1]:.5f}, chi2 {chi:.0f}')
p, chi = lsq([one, n, np.log(n)]); print(f'   a + c n + alpha ln n: c = {p[1]:.5f}, alpha = {p[2]:.3f}, chi2 {chi:.1f}')
p, chi = lsq([one, n, np.sqrt(n)]); print(f'   a + c n + b sqrt(n): c = {p[1]:.5f}, b = {p[2]:.3f}, chi2 {chi:.1f}')
best = None
for n0 in np.arange(4, 80, 1.0):
    p, chi = lsq([one, n, np.exp(-n / n0)])
    if best is None or chi < best[1]: best = (p, chi, n0)
print(f'   a + c n + b exp(-n/n0): c = {best[0][1]:.5f}, n0 = {best[2]:.0f}, chi2 {best[1]:.1f}')
p, chi = lsq([one, n, 1 / n]); print(f'   a + c n + b/n: c = {p[1]:.5f}, chi2 {chi:.1f}')
