#!/usr/bin/env python3
"""Pool independent replications of `ruin.py` (their LNPSI lines): slopes of -ln psi(x) per unit and per cell.

    python3 ruinsum.py CELLS_PER_UNIT X1 X2 file1 file2 ...

Prints, for the pre-registered window [X1, X2] and for 4-unit windows: (i) the mean over replications of the
least-squares slope of -ln psi_hat (= the slope of the mean curve; error = sd / sqrt(n)); (ii) the slope of
-ln(mean psi_hat) (the unbiased estimates averaged before the log; error by a bootstrap over replications).
"""
import sys
import numpy as np

per = int(sys.argv[1]); X1, X2 = int(sys.argv[2]), int(sys.argv[3])
curves = []
for fn in sys.argv[4:]:
    for line in open(fn):
        if line.startswith('LNPSI'):
            curves.append(np.array([float(v) for v in line.split()[1:]]))
K = min(len(c) for c in curves) - 1
C = np.array([c[:K + 1] for c in curves])
n = len(C)
xs = np.arange(K + 1)
rng = np.random.default_rng(1)


def slope(y, a, b):
    s = (xs >= a) & (xs <= b)
    return -np.polyfit(xs[s], y[s], 1)[0]


def lnmean(Cs):
    m = Cs.max(0)
    return m + np.log(np.exp(Cs - m).mean(0))


def report(a, b, tag=''):
    if b > K:
        return
    per_rep = np.array([slope(c, a, b) for c in C])
    m, e = per_rep.mean(), per_rep.std(ddof=1) / np.sqrt(n) if n > 1 else float('nan')
    s2 = slope(lnmean(C), a, b)
    boot = [slope(lnmean(C[rng.integers(0, n, n)]), a, b) for _ in range(2000)]
    e2 = np.std(boot)
    print('%sx = %2d..%2d (%3d-%3d cells): mean slope %.4f +- %.4f per unit = %.5f +- %.5f per cell | slope of ln(mean psi) %.4f +- %.4f = %.5f +- %.5f per cell | replications: %s'
          % (tag, a, b, a * per, b * per, m, e, m / per, e / per, s2, e2, s2 / per, e2 / per,
             ' '.join('%.3f' % v for v in per_rep)))


print('%d replications, levels 0..%d, %d cells a unit' % (n, K, per))
print('mean ln psi: ' + ' '.join('%.2f' % v for v in C.mean(0)))
print('sd   ln psi: ' + ' '.join('%.2f' % v for v in C.std(0, ddof=1)) if n > 1 else '')
report(X1, X2, 'PRE-REGISTERED ')
for a in range(1, K - 3, 2):
    report(a, a + 4)
