#!/usr/bin/env python3
"""The coins before a death or a fall (claim 1 of the review), from the .sum files of fd.c (counts of several
seeds are added).

  python3 research/audit/blastdeath/anat.py OUT1.sum [OUT2.sum ...] [--lags 24] [--dump OUT1.dump ...]

For each kind of event e (0 deaths, 2 falls A, 3 falls B; 1 = the control, every counted hull at a death's generation):
  p_i = T_i / 65536 the coin's bias (exact), p'_ik = the frequency of a live coin i at lag k over the N events.
  z table: by depth under the watched face (and by the least depth under another face) and lag,
           z = (sum of ones - N m p) / sqrt(N m p (1 - p)), m the number of cells pooled.
  D_prod(L) = sum over i and lags 1..L of D(p'_ik || p_i) - (#terms) / (2N)   [nats; the subtraction is the mean of
           the plug-in estimate under the product law; its error under that law is sqrt(2 #terms) / (2N)].
  excess(L) = sum over i and lags 1..L of (p'_ik - p_i): the mean number of extra live coins per event, +- sqrt(sum p(1-p) / N).
           score(L) = the same with each term divided by p_i (1 - p_i): by the score identity its limit over all lags is
           d ln(rate of the event) / d(bias), all biases shifted together.
With --dump (death records of fd.c): pair correlations of the coins at lags 1..L before a death, and the law of the
  face's population at each lag against the control records.
"""
import sys, math
import numpy as np

args = sys.argv[1:]
L0 = 24
dumps = []
if '--dump' in args:
    j = args.index('--dump'); dumps = args[j + 1:]; args = args[:j]
if '--lags' in args:
    j = args.index('--lags'); L0 = int(args[j + 1]); del args[j:j + 2]
files = args

par = None; NC = {}; EV = {}; CNT = {}; PS = {}
for f in files:
    for l in open(f):
        w = l.split()
        if w[0] == 'PAR':
            p = dict(zip(w[1::2], w[2::2]))
            if par is None:
                par = {k: int(v) for k, v in p.items()}
            else:
                assert all(int(p[k]) == par[k] for k in ('n', 'A', 'nN', 'K', 'KF', 'LF', 'LA', 'HI', 'LO')), 'runs differ'
                par['exposure'] += int(p['exposure']); par['d0'] += int(p['d0']); par['gens'] += int(p['gens'])
        elif w[0] == 'NC':
            NC[int(w[1])] = (int(w[2]), int(w[3]), int(w[4]), int(w[5]))
        elif w[0] == 'EV':
            EV[int(w[1])] = EV.get(int(w[1]), 0) + int(w[2])
        elif w[0] == 'CNT':
            k = (int(w[1]), int(w[2]), int(w[3])); CNT[k] = CNT.get(k, 0) + int(w[4])
        elif w[0] == 'PS':
            k = (int(w[1]), int(w[2]), int(w[3])); PS[k] = PS.get(k, 0) + int(w[4])
nN, K, KF, A = par['nN'], par['K'], par['KF'], par['A']
p = np.array([NC[i][1] / 65536 for i in range(nN)])
d0 = np.array([NC[i][2] for i in range(nN)]); mo = np.array([NC[i][3] for i in range(nN)])
print(f'runs {len(files)}: n {par["n"]} A {A} nN {nN} K {K}; exposure {par["exposure"]} watched deaths {par["d0"]}: '
      f'ln tau = {math.log(par["exposure"] / par["d0"]):.4f} +- {1 / math.sqrt(par["d0"]):.4f}')
print(f'coin cells by depth under face 0: {dict(zip(*np.unique(d0, return_counts=True)))}; by least depth under another face: '
      f'{dict(zip(*np.unique(mo, return_counts=True)))}; biases {sorted(set(np.round(p, 5)))}')
names = {0: 'DEATHS', 1: 'CONTROL (counted hulls at the deaths\' generations)', 2: f'FALLS A (first passage to <= {par["LF"]} since >= {par["LA"]})',
         3: f'FALLS B (F(t-1) >= {par["HI"]}, F(t) <= {par["LO"]})'}


def kl(q, p):
    q = np.clip(q, 1e-300, 1 - 1e-16)
    return q * np.log(q / p) + (1 - q) * np.log((1 - q) / (1 - p))


for e in (1, 0, 2, 3):
    N = EV.get(e, 0)
    if not N:
        continue
    lags = K if e < 2 else KF
    ones = np.array([[CNT[(e, k, i)] for i in range(nN)] for k in range(1, lags + 1)], float)    # [lag-1][cell]
    q = ones / N
    z = (ones - N * p) / np.sqrt(N * p * (1 - p))
    print(f'\n=== {names[e]}: N = {N}')
    print(f'  per coin and lag: {z.size} tests, chi2 = {float((z ** 2).sum()):.1f} (expect {z.size} +- {math.sqrt(2 * z.size):.0f}), '
          f'max |z| = {float(np.abs(z).max()):.2f} at lag {int(np.unravel_index(np.abs(z).argmax(), z.shape)[0]) + 1}')
    for L in sorted(set(x for x in (1, 6, 12, 24, 48, lags) if x <= lags)):
        nt = L * nN
        Dp = float(kl(q[:L], p).sum()); corr = nt / (2 * N); err = math.sqrt(2 * nt) / (2 * N)
        ex = float((q[:L] - p).sum()); exe = math.sqrt(L * float((p * (1 - p)).sum()) / N)
        sc = float(((q[:L] - p) / (p * (1 - p))).sum()); sce = math.sqrt(L * float((1 / (p * (1 - p))).sum()) / N)
        print(f'  lags 1..{L:3d}: D_prod = {Dp - corr:+.6f} +- {err:.6f} nats (plug-in {Dp:.6f}, {nt} terms; per face cell {(Dp - corr) / A:+.2e} +- {err / A:.1e}); '
              f'excess live coins per event {ex:+.5f} +- {exe:.5f}; score sum {sc:+.4f} +- {sce:.4f}')
    # by depth and lag
    for nm, key in (('depth under the watched face', d0), ('least depth under another face', mo)):
        cls = sorted(set(key.tolist()))
        print(f'  mean coin minus bias, in units of 1e-4, (z) by lag and {nm} {cls} [m = {[int((key == c).sum()) for c in cls]} cells]:')
        tests = []
        for k in range(1, lags + 1):
            row = []
            for c in cls:
                s = key == c
                o = ones[k - 1, s].sum(); m = N * p[s].sum(); v = N * (p[s] * (1 - p[s])).sum()
                zz = (o - m) / math.sqrt(v); tests.append(zz)
                row.append(f'{(o - m) / (N * s.sum()) * 1e4:+7.2f} ({zz:+5.2f})')
            if k <= 16 or k % 8 == 0:
                print(f'    lag {k:3d}: ' + '  '.join(row))
        tests = np.array(tests)
        print(f'    {len(tests)} tests: chi2 = {float((tests ** 2).sum()):.1f}, max |z| = {float(np.abs(tests).max()):.2f}, beyond 2: {int((np.abs(tests) > 2).sum())} (expect {0.0455 * len(tests):.1f}), beyond 3: {int((np.abs(tests) > 3).sum())} (expect {0.0027 * len(tests):.2f})')
    # all cells pooled, by lag; and cumulated
    tot = ones.sum(1) - N * p.sum(); sd = math.sqrt(N * float((p * (1 - p)).sum()))
    print('  all coin cells pooled, z by lag 1..%d: ' % min(lags, 32) + ' '.join(f'{x / sd:+.1f}' for x in tot[:32]))
    # populations
    print('  mean population of the face and of layers 1-3 at lags 0..: (lag: face l1 l2 l3)')
    out = []
    for k in list(range(0, min(lags, 30) + 1)) + [x for x in (40, 48, 64) if x <= lags]:
        out.append(f'{k}: ' + ' '.join(f'{PS[(e, d, k)] / N:.2f}' for d in range(4)))
    print('    ' + ' | '.join(out))

# ---------------------------------------------------------------- dumps
if dumps:
    rec = 1 + 4 * (K + 1) + (K * nN + 7) // 8
    raw = np.concatenate([np.fromfile(f, np.uint8).reshape(-1, rec) for f in dumps])
    typ = raw[:, 0]; pops = raw[:, 1:1 + 4 * (K + 1)].reshape(-1, K + 1, 4)
    print(f'\n=== dumps: {int((typ == 0).sum())} deaths, {int((typ == 1).sum())} controls; lags 1..{L0}')
    for t, nm in ((0, 'deaths'), (1, 'controls')):
        sel = np.nonzero(typ == t)[0]
        nb = L0 * nN
        G = np.zeros((nb, nb)); s1 = np.zeros(nb); tot = np.zeros((2, L0))
        sd = np.sqrt(p * (1 - p))
        for c0 in range(0, len(sel), 20000):
            idx = sel[c0:c0 + 20000]
            bits = np.unpackbits(raw[idx, 1 + 4 * (K + 1):], axis=1, bitorder='little')[:, :nb].astype(np.float32)
            x = (bits.reshape(len(idx), L0, nN) - p.astype(np.float32)) / sd.astype(np.float32)
            tl = x.sum(2) / math.sqrt(nN)                       # standardized total of live coins per lag (variance 1 under the product law)
            tot[0] += tl.sum(0); tot[1] += (tl ** 2).sum(0)
            x = x.reshape(len(idx), nb)
            G += (x.T.astype(np.float64) @ x.astype(np.float64)); s1 += x.sum(0)
        N = len(sel)
        C = G / N                                               # second moments about the exact bias
        iu = np.triu_indices(nb, 1)
        r = C[iu]; npairs = len(r)
        stat = float((N * r ** 2 - 1).sum())
        print(f'  {nm}: N = {N}; {npairs} pairs of coins (lags 1..{L0}): sum(N r^2 - 1) = {stat:+.0f} +- {math.sqrt(2 * npairs):.0f}; '
              f'in nats (sum r^2 / 2, corrected): {stat / (2 * N):+.5f} +- {math.sqrt(2 * npairs) / (2 * N):.5f}; max |r| sqrt(N) = {float(np.abs(r).max()) * math.sqrt(N):.2f}')
        var = tot[1] / N
        print(f'    variance of the standardized number of live coins per lag (1 under the product law, +- {math.sqrt(2 / N):.4f}): '
              + ' '.join(f'{v:.3f}' for v in var[:min(L0, 16)]))
    # the face's population before a death against the controls
    print('  D( law of the population at lag k | death  ||  the controls\' ) in nats, face and layer 1 (plug-in; bias about bins / 2N):')
    dth = pops[typ == 0]; ctl = pops[typ == 1]
    out = []
    for k in list(range(0, 31)) + [x for x in (36, 40, 48, 56, 64) if x <= K]:
        row = []
        for d in (0, 1):
            h1 = np.bincount(dth[:, k, d], minlength=128).astype(float); h0 = np.bincount(ctl[:, k, d], minlength=128).astype(float)
            # controls at lag k are stationary: pool the controls over all lags for the reference law
            h0 = np.bincount(ctl[:, :, d].ravel(), minlength=128).astype(float)
            m = h1 > 0
            q1 = h1 / h1.sum(); q0 = (h0 + 1e-9) / h0.sum()
            row.append(float((q1[m] * np.log(q1[m] / q0[m])).sum()))
        out.append(f'{k}: {row[0]:.3f} {row[1]:.3f}')
    print('    ' + ' | '.join(out))
