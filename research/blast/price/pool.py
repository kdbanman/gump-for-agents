#!/usr/bin/env python3
"""pool.py (successor): pool two pk/pkw runs of the same face into a new name for fw.py / fx.py.
    python3 research/blast/price/pool.py OUT IN1 IN2      e.g.  pool.py eR15 bR15 dR15
Sums the order-3 histograms h3_IN*.bin (an order-4 h4_IN.bin is summed down to order 3) (uint64 accumulation, checked to fit uint32) and writes pk_OUT.txt with the
summed exposure and deaths (other fields from IN1; NK lines summed)."""
import os, sys
import numpy as np
S = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'scratch', 'blast', 'price')
out, a, b = sys.argv[1:4]
def h3(nm):
    f3 = os.path.join(S, f'h3_{nm}.bin')
    if os.path.exists(f3): return np.fromfile(f3, np.uint32).astype(np.uint64)
    H4 = np.fromfile(os.path.join(S, f'h4_{nm}.bin'), np.uint32); A1 = int(round(len(H4) ** 0.25))   # order-4 run
    return H4.reshape(A1, A1, A1, A1).sum(0, dtype=np.uint64).ravel()
H = h3(a) + h3(b)
assert H.max() < 2 ** 32
H.astype(np.uint32).tofile(os.path.join(S, f'h3_{out}.bin'))
def parse(nm):
    L = open(os.path.join(S, f'pk_{nm}.txt')).read().split('\n'); t = L[0].split()
    nk = {}
    for l in L:
        if l.startswith('NK'): nk = {int(x.split(':')[0]): float(x.split(':')[1]) for x in l.split()[1:]}
    return t, nk
ta, na = parse(a); tb, nb = parse(b)
kv = lambda t, k: float(t[t.index(k) + 1])
E = kv(ta, 'exposure_facegens') + kv(tb, 'exposure_facegens'); D = kv(ta, 'deaths') + kv(tb, 'deaths')
t = list(ta); t[t.index('exposure_facegens') + 1] = f'{E:.6e}'; t[t.index('deaths') + 1] = f'{D:.0f}'
t[t.index('seed') + 1] = f'{t[t.index("seed") + 1]}+{tb[tb.index("seed") + 1]}'; t[t.index('gens') + 1] = f'{int(kv(ta, "gens") + kv(tb, "gens"))}'
lt = t.index('lntau'); t[lt + 1] = f'{np.log(E / D):.4f}' if D > 0 else '0.0000'; t[lt + 3] = f'{1 / np.sqrt(D):.4f}' if D > 0 else '0.0000'
nk = {k: na.get(k, 0) + nb.get(k, 0) for k in sorted(set(na) | set(nb))}
open(os.path.join(S, f'pk_{out}.txt'), 'w').write(' '.join(t) + '\nNK ' + ' '.join(f'{k}:{v:.0f}' for k, v in nk.items()) + '\n')
print('pooled', a, b, '->', out, 'exposure', E, 'deaths', D)
