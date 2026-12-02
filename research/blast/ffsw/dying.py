#!/usr/bin/env python3
"""How a wrapped face of the skin chain dies, from the movies written by `ffsw H K D brute SEED GENS L BIASES hist MOVIE`
(the last 48 generations of layers 0 and 1 before every death).   python3 research/blast/ffsw/dying.py MOVIE [NBINS]

Positions: face cell (i, j, a) sits at hex coordinates (6x, 6y) = (6i + 3[a=0] - 1, 6j + 3[a=1] - 1) (sixths); v = a shortest
vector of the period lattice; the coordinate across v, 6x v2 - 6y v1 mod 6HD, is cut into NBINS equal bands that wrap the
torus along v (on a tube: slices along its axis).
"""
import sys
import numpy as np
path = sys.argv[1]
f = open(path, 'rb'); A, T, nl, hkd = np.frombuffer(f.read(16), np.int32); d = np.frombuffer(f.read(), np.uint8).reshape(-1, T, nl, A)
H, K, D = hkd // 1000000, (hkd // 1000) % 1000, hkd % 1000; n = H * D
best = None
for m in range(-12, 13):
    for j in range(-40, 41):
        x, y = m * H, m * K + j * D; q = x * x + x * y + y * y
        if q > 0 and (best is None or q < best[0]): best = (q, x, y)
q, v1, v2 = best
NB = int(sys.argv[2]) if len(sys.argv) > 2 else max(4, round(n / np.sqrt(q) * np.sqrt(3) / 2))      # about one bin a lattice unit
pos = np.zeros(A, int)
for i in range(H):
    for j in range(D):
        for a in range(3):
            pos[(i * D + j) * 3 + a] = ((6 * i + 3 * (a == 0) - 1) * v2 - (6 * j + 3 * (a == 1) - 1) * v1) % (6 * n)
bins = (pos * NB) // (6 * n)
nd = len(d); face = d[:, :, 0, :].astype(bool); pop = face.sum(-1); p1 = d[:, :, 1, :].sum(-1)
print(f'{path}: ({H},{K}),(0,{D}), A = {A}, shortest loop^2 {q}, {nd} deaths, {NB} bands of {A / NB:.1f} cells across the shortest loop')
ref = pop[:, :8]; mu, sd = ref.mean(), ref.std()
print(f'living face (lags -47..-40): {mu:.2f} +- {sd:.2f} cells; layer 1: {p1[:, :8].mean():.2f}')
W = 30; seg = pop[:, -W:]; am = seg.argmax(1); mx = seg.max(1); lag = W - 1 - am
after = np.array([seg[i, am[i] + 1] if am[i] < W - 1 else 0 for i in range(nd)]); before = np.array([seg[i, am[i] - 1] for i in range(nd)])
qs = lambda x: ' '.join(f'{v:.0f}' for v in np.percentile(x, [5, 25, 50, 75, 95]))
print(f'largest population in the last {W} generations (quantiles 5 25 50 75 95): {qs(mx)}  = {np.median(mx) / A:.3f} A in the median; living state exceeds the median value with frequency {(ref >= np.median(mx)).mean():.5f}')
print(f'   one generation before it: {qs(before)}; one after: {qs(after)}; layer 1 at it: {qs(np.array([p1[i, T - W + am[i]] for i in range(nd)]))}; generations from it to death: {qs(lag)}')
print(f'   deaths with a step from >= 0.70 A to <= 0.32 A in the last {W} generations: {np.mean([((s[:-1] >= 0.70 * A) & (s[1:] <= 0.32 * A)).any() for s in seg]):.3f}')
# band occupancy before death
occ = np.zeros((nd, T, NB), bool)
for b in range(NB): occ[:, :, b] = face[:, :, bins == b].any(-1)
nocc = occ.sum(-1)
print('lag before death: mean population, mean number of occupied bands (of %d), share of deaths with all cells inside one band / two adjacent bands' % NB)
for k in range(1, 13):
    o = occ[:, T - 1 - k, :]; one = (o.sum(1) == 1).mean()
    two = np.mean([(r.sum() <= 2) and (r.sum() == 1 or any(r[b] and r[(b + 1) % NB] for b in range(NB))) for r in o])
    print(f'  -{k:2d}: {pop[:, T - 1 - k].mean():6.2f}  {nocc[:, T - 1 - k].mean():5.2f}   {one:.3f} / {two:.3f}')
# last-alive time of each band after the fall, and whether the emptying runs along the axis
spread = []; corr = []; null = []; rng = np.random.default_rng(1)
for i in range(nd):
    t0 = T - W + am[i] + 1                                   # the generation after the largest population
    if t0 >= T - 1: continue
    last = np.full(NB, np.nan)
    for b in range(NB):
        w = np.where(occ[i, t0:, b])[0]
        if len(w): last[b] = t0 + w.max() - (T - 1)          # <= -1; nan: empty ever since the fall
    ok = ~np.isnan(last)
    if ok.sum() < 3: continue
    spread.append(-1 - np.nanmin(last))
    bstar = int(np.nanargmax(last)); dist = np.minimum((np.arange(NB) - bstar) % NB, (bstar - np.arange(NB)) % NB)
    sel = ok & (np.arange(NB) != bstar)
    if sel.sum() >= 3 and last[sel].std() > 0 and dist[sel].std() > 0:
        corr.append(np.corrcoef(dist[sel], last[sel])[0, 1]); null.append(np.corrcoef(rng.permutation(dist[sel]), last[sel])[0, 1])
print(f'after the fall: generations between the first band to empty for good and the death (quantiles): {qs(np.array(spread))} ({len(spread)} deaths)')
print(f'correlation between a band\'s last-alive time and its distance from the last band alive: mean {np.mean(corr):+.3f} +- {np.std(corr) / np.sqrt(len(corr)):.3f} (shuffled distances: {np.mean(null):+.3f}); negative = bands empty in order away from... toward the last one')
