#!/usr/bin/env python3
"""Which features of the state k generations before a death (or fall) carry its warning? (trig.c replay output)

    python3 research/blast/ffs/feat.py FILE [k ...]

Target: y = ln((s + 0.5)/(e + 1)), s/e = own_fresh = P(death at exactly step k | the event's own state at t - k).
Feature sets, each fitted by least squares over the replayed events (R^2 in-sample and by 2-fold cross-validation):
  pops   the populations of the face and layers 1-3 at t - k
  look   + the face and layer 1 at t - k + 1 (functions of the real cells at t - k when d = 4: no coin reaches them)
  holes  + from the face's own bits at t - k (in-face adjacency = the face's 6 in-layer neighbours): dead cells with all
         six in-face neighbours dead, the largest dead and live clusters, the number of live clusters, the population
         of the outer row (cells with an in-face neighbour count < 6), and the counts of face cells by (state, number of
         live in-face neighbours 0..6)
  regions  pops + look + the densities of the face's four sub-triangles (three corners, centre), sorted
Bootstrap errors of the ln-mean enrichment profile are printed too (deaths: P(D) from the END line).
"""
import math, random, sys
from collections import defaultdict

f = sys.argv[1]; ks_want = [int(x) for x in sys.argv[2:]]
cells = []; rp = defaultdict(dict); rec = {}; KR = None; A = None; rate = None; LF = None
for line in open(f):
    t = line.split()
    if not t: continue
    if t[0] == 'GEOM': KR = int(t[t.index('KR') + 1]); A = int(t[t.index('A') + 1]); LF = float(t[t.index('LF') + 1])
    elif t[0] == 'CELL': cells.append(tuple(int(x) for x in t[2:5]))
    elif t[0] == 'END': rate = float(t[t.index('nu_fall') + 1])
    elif t[0] == 'F':
        key = (t[1], t[2], t[3]); P = t.index('P')
        pops = [[int(x) for x in t[P + 1:P + 2 + KR]]]
        for d in (1, 2, 3):
            k = t.index(f'L{d}'); pops.append([int(x) for x in t[k + 1:k + 2 + KR]])
        fa = t.index('FA'); rec[key] = (pops, t[fa + 1:fa + 2 + KR])
    elif t[0] == 'RP':
        rp[(t[1], t[2], t[3])][(int(t[4]), t[5])] = (int(t[6]), int(t[7]), int(t[9]) if len(t) > 9 else 1)
idx = {c: i for i, c in enumerate(cells)}
nbr = [[] for _ in cells]
for i, (x, y, z) in enumerate(cells):
    ax = 0 if x & 1 else 1 if y & 1 else 2; bx, cx = (ax + 1) % 3, (ax + 2) % 3
    offs = []
    for sb in (2, -2):
        for sc in (2, -2):
            o = [0, 0, 0]; o[bx] = sb; o[cx] = sc; offs.append(o)
    for sa in (1, -1):
        for tt in (bx, cx):
            for st in (1, -1):
                o = [0, 0, 0]; o[ax] = sa; o[tt] = st; offs.append(o)
    for o in offs:
        j = idx.get((x + o[0], y + o[1], z + o[2]))
        if j is not None: nbr[i].append(j)
outer = [len(nbr[i]) < 6 for i in range(A)]
Rf = sum(cells[0])          # the face is x + y + z = R; corner sub-triangle q: coordinate q above R/2; centre: none
regions = [[i for i in range(A) if cells[i][q] > Rf / 2] for q in range(3)] + [[i for i in range(A) if max(cells[i]) <= Rf / 2]]

def bits(h):
    b = bytes.fromhex(h); return [(b[i >> 3] >> (i & 7)) & 1 for i in range(A)]

def clusters(alive, val):
    seen = [False] * A; sizes = []
    for i in range(A):
        if alive[i] == val and not seen[i]:
            st = [i]; seen[i] = True; n = 0
            while st:
                u = st.pop(); n += 1
                for v in nbr[u]:
                    if alive[v] == val and not seen[v]: seen[v] = True; st.append(v)
            sizes.append(n)
    return sizes

def features(key, k):
    pops, fa = rec[key]; j = KR - k
    base = [pops[d][j] for d in range(4)]
    look = [pops[0][j + 1], pops[1][j + 1]]
    b = bits(fa[j])
    deep = sum(1 for i in range(A) if not b[i] and all(not b[v] for v in nbr[i]))
    dc = clusters(b, 0); lc = clusters(b, 1)
    hol = [deep, max(dc) if dc else 0, max(lc) if lc else 0, len(lc), sum(b[i] for i in range(A) if outer[i])]
    loc = [0] * 14         # face cells by (alive, number of live in-face neighbours 0..6)
    for i in range(A):
        loc[7 * b[i] + sum(b[v] for v in nbr[i])] += 1
    reg = sorted(sum(b[i] for i in g) / len(g) for g in regions)     # the four sub-triangles' densities, sorted
    return base, look, hol + loc, reg

def lstsq(X, y):
    n = len(X[0]); M = [[sum(r[i] * r[j] for r in X) + (1e-9 if i == j else 0) for j in range(n)] for i in range(n)]; v = [sum(r[i] * w for r, w in zip(X, y)) for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i])); M[i], M[p] = M[p], M[i]; v[i], v[p] = v[p], v[i]
        for r in range(n):
            if r != i:
                c = M[r][i] / M[i][i]; M[r] = [a - c * bb for a, bb in zip(M[r], M[i])]; v[r] -= c * v[i]
    return [v[i] / M[i][i] for i in range(n)]

def r2(X, y, Xt=None, yt=None):
    b = lstsq(X, y)
    if Xt is None: Xt, yt = X, y
    m = sum(yt) / len(yt); ss = sum((w - m) ** 2 for w in yt)
    res = sum((w - sum(bi * xi for bi, xi in zip(b, r))) ** 2 for r, w in zip(Xt, yt)); return 1 - res / ss, b

ks = sorted(set(k for d in rp.values() for (k, v) in d))
random.seed(1)
print(f'{f}: A {A} LF {LF} KR {KR}, {len(rp)} replayed events')
for k in ks:
    rows = [(key, d[(k, 'own_fresh')]) for key, d in rp.items() if (k, 'own_own') in d and d[(k, 'own_own')][2] == 1 and key in rec]
    P = [s / e for _, (s, e, _) in rows]; n = len(P); PF = rate if LF == 0 else None
    if PF:
        boots = []
        for _ in range(200):
            smp = [P[random.randrange(n)] for _ in range(n)]; m = sum(smp) / n
            if m > 0: boots.append(math.log(m / PF))
        mb = sum(boots) / len(boots); sb = math.sqrt(sum((x - mb) ** 2 for x in boots) / (len(boots) - 1))
        print(f'k {k:2d}: ln(mean P_X / P(D)) = {math.log(sum(P) / n / PF):6.2f} +- {sb:.2f} (bootstrap, {n} events)', end='')
    else: print(f'k {k:2d}:', end='')
    if ks_want and k not in ks_want: print(); continue
    if KR - k + 1 > KR: print(); continue
    y = [math.log((s + 0.5) / (e + 1)) for _, (s, e, _) in rows]
    F = [features(key, k) for key, _ in rows]
    sets = {'pops': [[1.0] + a for a, b, c, d in F], 'look': [[1.0] + a + b for a, b, c, d in F], 'holes': [[1.0] + a + b + c for a, b, c, d in F],
            'regions': [[1.0] + a + b + d for a, b, c, d in F]}
    out = []
    for nm, X in sets.items():
        ri, _ = r2(X, y)
        h = n // 2; ia = list(range(n)); random.shuffle(ia); A1, B1 = ia[:h], ia[h:]
        rc1, _ = r2([X[i] for i in A1], [y[i] for i in A1], [X[i] for i in B1], [y[i] for i in B1])
        rc2, _ = r2([X[i] for i in B1], [y[i] for i in B1], [X[i] for i in A1], [y[i] for i in A1])
        out.append(f'{nm} {ri:.3f}/{(rc1 + rc2) / 2:.3f}')
    _, b = r2(sets['holes'], y)
    print('   R^2 (in-sample/cross-validated): ' + '  '.join(out) + '   holes-fit coefficients ' + ' '.join(f'{c:+.3f}' for c in b[1:]))
