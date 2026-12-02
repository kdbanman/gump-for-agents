#!/usr/bin/env python3
"""Anatomy of the coins before a fall or a death (output of trig.c).

    python3 research/blast/ffs/anat.py FILE [FILE ...]     (files of one geometry: same R, DW, LF, KR)

Prints, for each event type (F = fall, C = control lane at the same time, D = watched death):
  * the face and real layers 1-3 by lag (mean populations);
  * the coins by lag and depth group: mean excess of live coins over the bias, in cells per event, and z = excess / s.e.
    (s.e. from the binomial law of independent coins: the null hypothesis is exactly the product law);
  * the same by distance from the rim (dmo = the coin's least depth under the other seven faces);
  * D_prod: the relative entropy of the product of the conditioned marginals, sum over coins i and lags k of
    D(p'_ik || p_i), p'_ik = the mean of coin i at lag k over the events; minus its finite-sample bias (#cells / 2N);
  * replays (RP lines): per lookback k and variant, the mean fraction of lanes that fall at exactly step k;
    and the split -ln P(F_k) = D(P(C|F_k) || P(C)) + E_{C|F_k}[-ln phi_k(C)], phi_k(C) = the fraction of independent
    eligible states that fall when given the coins C (oth_own), P(F_k) = the pooled oth_fresh fraction.
"""
import math, sys
from collections import defaultdict

def hexbits(h, nbits):
    b = bytes.fromhex(h); return [(b[i >> 3] >> (i & 7)) & 1 for i in range(nbits)]

def kl(q, p):
    s = 0.0
    if q > 0: s += q * math.log(q / p)
    if q < 1: s += (1 - q) * math.log((1 - q) / (1 - p))
    return s

def main(files):
    coins = []; geom = None; ev = defaultdict(list); rp = defaultdict(list); END = []; lev = None
    for f in files:
        for line in open(f):
            t = line.split()
            if not t: continue
            if t[0] == 'GEOM' and geom is None:
                geom = {t[i]: t[i + 1] for i in range(1, 22, 2)}
            elif t[0] == 'COIN' and len(coins) < int(geom['ncoin']):
                coins.append(dict(i=int(t[1]), x=int(t[2]), y=int(t[3]), z=int(t[4]), dep=int(t[6]), dmo=int(t[8]), p=float(t[10])))
            elif t[0] == 'LEVELS': lev = line.strip()
            elif t[0] in 'FCD' and len(t[0]) == 1:
                ev[t[0]].append(t)
            elif t[0] == 'RP':
                rp[(int(t[4]), t[5])].append((int(t[6]), int(t[7]), int(t[9]) if len(t) > 9 else 1))
            elif t[0] == 'END': END.append(line.strip())
    KR = int(geom['KR']); A = int(geom['A']); nc = len(coins)
    print(f"R {geom['R']} A {A} DW {geom['DW']} LF {geom['LF']} KR {KR} coins {nc}; {lev}")
    for e in END: print(e)
    groups = sorted(set(min(c['dep'], 6) for c in coins))
    for typ in 'FCD':
        E = ev[typ]
        if not E: continue
        N = len(E)
        pops = [[0.0] * (KR + 1) for _ in range(4)]
        S = [[0.0] * nc for _ in range(KR)]          # sum of coin i at lag index j (j = 0 -> lag KR)
        for t in E:
            k = t.index('P'); P = [int(x) for x in t[k + 1:k + 2 + KR]]
            L = []
            for d in (1, 2, 3):
                kk = t.index(f'L{d}'); L.append([int(x) for x in t[kk + 1:kk + 2 + KR]])
            for j in range(KR + 1):
                pops[0][j] += P[j]
                for d in range(3): pops[d + 1][j] += L[d][j]
            kc = t.index('CO')
            for j in range(KR):
                b = hexbits(t[kc + 1 + j], nc)
                Sj = S[j]
                for i in range(nc): Sj[i] += b[i]
        print(f"\n== {typ}: {N} events")
        print('lag      ' + ' '.join(f'{KR - j:6d}' for j in range(KR + 1)))
        for d, nm in enumerate(['face', 'L1', 'L2', 'L3']):
            print(f'{nm:8s} ' + ' '.join(f'{pops[d][j] / N:6.2f}' for j in range(KR + 1)))
        print('coins: excess of live coins over the bias, cells per event (z) by lag and depth group')
        for gdep in groups:
            idx = [i for i in range(nc) if min(coins[i]['dep'], 6) == gdep]
            row = []
            for j in range(KR):
                ex = sum(S[j][i] - N * coins[i]['p'] for i in idx) / N
                se = math.sqrt(sum(coins[i]['p'] * (1 - coins[i]['p']) for i in idx) / N)
                row.append(f'{ex:+6.3f}({ex / se:+5.1f})')
            print(f'  depth {gdep}{"+" if gdep == 6 else " "} ({len(idx):3d}) ' + ' '.join(row) + f'   lags {KR}..1')
        print('  by distance from the rim (dmo), depths 4-5 only, excess per coin (z):')
        for dm in sorted(set(c['dmo'] for c in coins if c['dep'] <= 5)):
            idx = [i for i in range(nc) if coins[i]['dep'] <= 5 and coins[i]['dmo'] == dm]
            row = []
            for j in range(KR):
                ex = sum(S[j][i] - N * coins[i]['p'] for i in idx) / N
                se = math.sqrt(sum(coins[i]['p'] * (1 - coins[i]['p']) for i in idx) / N)
                row.append(f'{ex / len(idx):+6.3f}({ex / se:+5.1f})')
            print(f'    dmo {dm:2d} ({len(idx):3d}) ' + ' '.join(row))
        if 'PU' in E[0]:
            sums = [[0.0] * 5 for _ in range(KR)]; sq = [[0.0] * 5 for _ in range(KR)]
            for t in E:
                kp = t.index('PU')
                for j in range(KR):
                    v = [float(x) for x in t[kp + 1 + j].split(',')]
                    for q in range(5): sums[j][q] += v[q]; sq[j][q] += v[q] * v[q]
            print('  pushes: H = sum_i (c_i - p_i) e_i (e_i = the coin\'s effect on its readers\' next states; > 0 helps), mean (z) by lag')
            for q, nm in enumerate(['H depth 2', 'H depth 3', 'H other', 'pivotal', 'harmful']):
                row = []
                for j in range(KR):
                    m = sums[j][q] / N; sd = math.sqrt(max(sq[j][q] / N - m * m, 0)); z = m / (sd / math.sqrt(N)) if sd > 0 else 0
                    row.append(f'{m:+6.3f}({z:+5.1f})' if q < 3 else f'{m:6.2f}')
                print(f'    {nm:10s} ' + ' '.join(row) + f'   lags {KR}..1')
        Dlag = []
        for j in range(KR):
            Dlag.append(sum(kl(S[j][i] / N, coins[i]['p']) for i in range(nc)) - nc / (2 * N))
        print('  D_prod by lag (nats, bias-corrected): ' + ' '.join(f'{KR - j}:{Dlag[j]:.4f}' for j in range(KR)))
        print(f'  D_prod total {sum(Dlag):.4f} nats = {sum(Dlag) / A:.5f} per face cell; lags >= 2: {sum(Dlag[:-1]):.4f}')
    if rp:
        print('\n== replays: mean fraction falling at exactly step k (own variants: falls with x = 1 only)')
        ks = sorted(set(k for k, _ in rp))
        names = []
        for k, v in rp:
            if v not in names: names.append(v)
        for k in ks:
            out = []
            xs = {}
            for v in names:
                L = rp.get((k, v));
                if not L: continue
                if v.startswith('own'):
                    own = rp[(k, 'own_own')]
                    L = [z for z, o in zip(L, own) if o[2] == 1]
                fr = [s / e for s, e, _ in L if e > 0]
                xs[v] = fr
                out.append(f'{v} {sum(fr) / len(fr):.4f}')
            print(f'k {k} ({len(rp[(k, "own_own")])} falls): ' + '  '.join(out))
            oo = rp[(k, 'oth_own')]; of = rp[(k, 'oth_fresh')]
            Pf = sum(s for s, e, _ in of) / sum(e for s, e, _ in of)
            if Pf == 0: print(f'   no success with fresh coins on other states at k = {k}: no baseline'); continue
            phis = [(s + 0.5) / (e + 1) for s, e, _ in oo if e > 0]
            zero = sum(1 for s, e, _ in oo if s == 0)
            mlnphi = sum(-math.log(x) for x in phis) / len(phis)
            enr = (sum(s / e for s, e, _ in oo if e) / len(phis)) / Pf
            print(f'   P(F_k) = {Pf:.5f} (-ln {-math.log(Pf):.3f}); coins alone: mean phi = {sum(s / e for s, e, _ in oo if e) / len(phis):.4f}, enrichment {enr:.1f}, '
                  f'phi = 0 in {zero}/{len(oo)}; E[-ln phi] = {mlnphi:.3f}; D(P(C|F)||P(C)) = {-math.log(Pf) - mlnphi:.3f} nats')

if __name__ == '__main__':
    main(sys.argv[1:])
