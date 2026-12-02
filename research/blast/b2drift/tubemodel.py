#!/usr/bin/env python3
"""Lifetimes of gump's loop^2 12 tubes against forms with a sweep route whose price per cell is fixed in advance.

Data: ln tau_face of the faces whose only loop below 20 has loop^2 12, as pooled by research/audit/wrap_haz_lead.py's
loader (54-120 cells; the 120-cell value is the card's), plus the 126- and 132-cell tubes of BRIEF-2026-12-02.md;
A >= AMIN only (shorter faces carry second loops of 21-28).

    [A120=cpu|none] python3 tubemodel.py KAPPA_PER_CELL [AMIN [POW]]    (A120: the 120-cell tube from the CPU code, or left out)      (POW: power of A/6 in the sweep's rate, default 1)

Forms (A = cells, l = A/6 units of length):
  LIN    a + c A
  LNA    a + c A + ln A                                   (ffsw's preferred form)
  TWO    -ln( exp(-aF - thF A) + (A/6) exp(-aS - KAPPA A) )   flash of the whole ring + nucleate-and-sweep at KAPPA
         (KAPPA fixed; aF, thF, aS fitted)
Prints chi2, parameters and the forms' values at 144, 162, 198, 240 cells.
"""
import sys
import numpy as np

KAP = float(sys.argv[1]); AMIN = int(sys.argv[2]) if len(sys.argv) > 2 else 60
POW = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0          # power of the length in the sweep's rate (entropy of the nucleus)
data = [(54, 11.1935, 0.0030), (60, 12.4219, 0.0011), (66, 13.6459, 0.0048), (72, 14.8755, 0.0029),
        (78, 16.0932, 0.0093), (84, 17.3190, 0.0027), (96, 19.7446, 0.0042), (108, 22.1599, 0.0086),
        (120, 24.5086, 0.0169), (126, 25.7572, 0.0320), (132, 26.9057, 0.0584)]
import os
if os.environ.get('A120') == 'cpu':
    data = [d if d[0] != 120 else (120, 24.594, 0.040) for d in data]
elif os.environ.get('A120') == 'none':
    data = [d for d in data if d[0] != 120]
A = np.array([d[0] for d in data if d[0] >= AMIN], float)
y = np.array([d[1] for d in data if d[0] >= AMIN]); e = np.array([d[2] for d in data if d[0] >= AMIN])
w = 1 / e ** 2


def linfit(X):
    b = np.linalg.solve(X.T @ (X * w[:, None]), X.T @ (w * y))
    return b, (((X @ b) - y) ** 2 * w).sum()


X = np.vstack([np.ones_like(A), A]).T
b1, c1 = linfit(X)
b2, c2 = linfit(X); yl = y - np.log(A)
b2 = np.linalg.solve(X.T @ (X * w[:, None]), X.T @ (w * yl)); c2 = (((X @ b2) + np.log(A) - y) ** 2 * w).sum()


def two(p, AA):
    aF, thF, aS = p
    return -np.logaddexp(-aF - thF * AA, POW * np.log(AA / 6) - aS - KAP * AA)


best = None
aSg = np.linspace(-15, 15, 121)[:, None, None]; aFg = np.linspace(-6, 6, 121)[None, :, None]
for thF in np.linspace(KAP + 0.0005, 0.25, 150):
    pred = -np.logaddexp(-aFg - thF * A[None, None, :], POW * np.log(A / 6)[None, None, :] - aSg - KAP * A[None, None, :])
    cs = ((pred - y) ** 2 * w).sum(2)
    i, j = np.unravel_index(np.argmin(cs), cs.shape)
    if best is None or cs[i, j] < best[0]:
        best = (cs[i, j], aFg[0, j, 0], thF, aSg[i, 0, 0])
c3, aF, thF, aS = best


def nelder_mead(f, x0, step, iters=3000):
    pts = [np.array(x0, float)] + [np.array(x0, float) + np.eye(len(x0))[k] * step[k] for k in range(len(x0))]
    vals = [f(p_) for p_ in pts]
    for _ in range(iters):
        o = np.argsort(vals); pts = [pts[k] for k in o]; vals = [vals[k] for k in o]
        c = np.mean(pts[:-1], axis=0); xr = c + (c - pts[-1]); fr = f(xr)
        if fr < vals[0]:
            xe = c + 2 * (c - pts[-1]); fe = f(xe)
            pts[-1], vals[-1] = (xe, fe) if fe < fr else (xr, fr)
        elif fr < vals[-2]:
            pts[-1], vals[-1] = xr, fr
        else:
            xc = c + 0.5 * (pts[-1] - c); fc = f(xc)
            if fc < vals[-1]:
                pts[-1], vals[-1] = xc, fc
            else:
                pts = [pts[0] + 0.5 * (p_ - pts[0]) for p_ in pts]; vals = [f(p_) for p_ in pts]
    k = int(np.argmin(vals))
    return pts[k], vals[k]


chi = lambda p_: ((two(p_, A) - y) ** 2 * w).sum() if p_[1] > KAP else 1e9
bestp, bestc = None, 1e18
for st in ([aF, thF, aS], [aF + 0.3, thF + 0.002, aS - 1], [aF - 0.3, thF - 0.001, aS + 1]):
    p_, c_ = nelder_mead(chi, st, [0.2, 0.002, 0.5])
    if c_ < bestc:
        bestp, bestc = p_, c_
aF, thF, aS = bestp
c3 = ((two((aF, thF, aS), A) - y) ** 2 * w).sum()
n = len(A)
print('loop^2 12 tubes, %d faces from %d to %d cells' % (n, A.min(), A.max()))
print('LIN  c = %.5f            chi2 %.2f on %d' % (b1[1], c1, n - 2))
print('LNA  c = %.5f            chi2 %.2f on %d' % (b2[1], c2, n - 2))
print('TWO  kappa fixed %.4f: aF %.3f thF %.5f aS %.3f   chi2 %.2f on %d' % (KAP, aF, thF, aS, c3, n - 3))
for AA in (120, 144, 162, 198, 240, 300):
    print('  A = %3d: LIN %.3f  LNA %.3f  TWO %.3f   (TWO local slope %.4f; sweep share of the rate %.2f)'
          % (AA, b1[0] + b1[1] * AA, b2[0] + b2[1] * AA + np.log(AA), two((aF, thF, aS), AA),
             two((aF, thF, aS), AA + 1) - two((aF, thF, aS), AA),
             1 / (1 + np.exp((-aF - thF * AA) - (POW * np.log(AA / 6) - aS - KAP * AA)))))
print('residuals (TWO): ' + ' '.join('%d:%+.1f' % (a_, r_) for a_, r_ in zip(A, (two((aF, thF, aS), A) - y) / e)))
