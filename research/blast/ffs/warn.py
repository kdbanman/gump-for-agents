#!/usr/bin/env python3
"""Where the warning of a fall sits (trig.c output with TRIG_NRP > 0).

    python3 research/blast/ffs/warn.py FILE

For each lookback k, over the replayed falls with x = 1 (the lane itself fell at exactly step k):
  P_X = own_fresh fraction = P(fall at exactly step k | the fall's own state at t - k), 512 x TRIG_OWNX fresh-coin copies;
  (LF = 0, deaths: P(F_k) = the brute death rate of the run, nu_fall of the END line);
  arithmetic mean, median, share with P_X = 0, and the "attempts per accepted clone" a rejection sampler pays,
  mean of 1/P_X over the falls (P_X = 0 replaced by 0.5/copies, so a lower bound);
  I_state = E_{X|F}[ln(P_X / P(F_k))] (P(F_k) = the pooled oth_fresh fraction): the information the state gives, nats;
  then least squares of ln((s + 0.5)/(copies + 1)) on the face's and layers' populations at t - k and t - k - 1 (R^2).
"""
import math, sys
from collections import defaultdict

f = sys.argv[1]
rp = defaultdict(dict); feat = {}; KR = None; LF = None; rate = None
for line in open(f):
    t = line.split()
    if not t: continue
    if t[0] == 'GEOM': KR = int(t[t.index('KR') + 1]); LF = float(t[t.index('LF') + 1])
    elif t[0] == 'END': rate = float(t[t.index('nu_fall') + 1])
    elif t[0] == 'F':
        key = (t[1], t[2], t[3]); P = t.index('P')
        pops = [[int(x) for x in t[P + 1:P + 2 + KR]]]
        for d in (1, 2, 3):
            k = t.index(f'L{d}'); pops.append([int(x) for x in t[k + 1:k + 2 + KR]])
        feat[key] = pops
    elif t[0] == 'RP':
        rp[(t[1], t[2], t[3])][(int(t[4]), t[5])] = (int(t[6]), int(t[7]), int(t[9]) if len(t) > 9 else 1)

def lstsq(X, y):
    n = len(X[0]); A = [[sum(r[i] * r[j] for r in X) for j in range(n)] for i in range(n)]; b = [sum(r[i] * v for r, v in zip(X, y)) for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(A[r][i])); A[i], A[p] = A[p], A[i]; b[i], b[p] = b[p], b[i]
        for r in range(n):
            if r != i:
                c = A[r][i] / A[i][i]; A[r] = [x - c * yv for x, yv in zip(A[r], A[i])]; b[r] -= c * b[i]
    return [b[i] / A[i][i] for i in range(n)]

ks = sorted(set(k for d in rp.values() for (k, v) in d))
for k in ks:
    of = [d[(k, 'oth_fresh')] for d in rp.values() if (k, 'oth_fresh') in d]
    PF = sum(s for s, e, _ in of) / sum(e for s, e, _ in of)
    if LF == 0: PF = rate      # deaths: P(D_k) = the death rate per counted lane-generation (the oth_fresh count is too small)
    rows = [(key, d[(k, 'own_fresh')][0], d[(k, 'own_fresh')][1]) for key, d in rp.items() if (k, 'own_own') in d and d[(k, 'own_own')][2] == 1]
    NE = rows[0][2]
    P = sorted(s / e for _, s, e in rows); n = len(P)
    att = sum(1 / max(p, 0.5 / NE) for p in P) / n
    I = sum(math.log(max(p, 0.5 / NE) / PF) for p in P) / n
    print(f'k {k}: {n} falls; P(F_k) = {PF:.5f}; P_X mean {sum(P) / n:.4f} median {P[n // 2]:.4f} quartiles {P[n // 4]:.4f} {P[3 * n // 4]:.4f}; '
          f'P_X = 0 in {sum(1 for p in P if p == 0)} ({NE} copies); attempts per acceptance >= {att:.1f} (1/P(F_k) = {1 / PF:.0f}); I_state = {I:.2f} nats (ln of mean {math.log(sum(P) / n / PF):.2f})')
    X = []; y = []
    for key, s, e in rows:
        if key not in feat: continue
        pops = feat[key]; j = KR - k
        if j == 0: continue          # no generation t - k - 1 in the record
        X.append([1.0] + [pops[d][j] for d in range(4)] + [pops[d][j] - pops[d][j - 1] for d in range(4)]); y.append(math.log((s + 0.5) / (e + 1)))
    if len(X) > 20:
        b = lstsq(X, y); my = sum(y) / len(y)
        ss = sum((v - my) ** 2 for v in y); res = sum((v - sum(bi * xi for bi, xi in zip(b, r))) ** 2 for r, v in zip(X, y))
        print(f'   ln P_X ~ populations (face, L1, L2, L3 at t-k; their changes from t-k-1): R^2 = {1 - res / ss:.3f}; coefficients ' + ' '.join(f'{c:+.3f}' for c in b[1:]))
