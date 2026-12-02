#!/usr/bin/env python3
"""fx.py (research/blast/price, successor of agent price): rule P, the population chain of a face of A_T cells built
from ingredients that need no death of that face, and its lifetime.

    python3 research/blast/price/fx.py pred BASE TARGET [PC]     ln tau of TARGET by rule P (BASE, TARGET: fw.py names)
    python3 research/blast/price/fx.py roots NAME [NAME ...]     Cramer roots theta(p) of the measured rows

Rule P (frozen in PREDICTIONS.md block 10 before any 84- or 108-cell value of it was computed):
  rows p >= p_c : the target's own measured rows (fw.kernel1 of its living-state run; p_c = lowest row with >= 2,000
                  counts, or PC);
  rows p <= 5   : the base face's measured rows at equal POPULATION (63-cell face unless BASE5 is set);
  rows 6 <= p < p_c : the base face's rows at equal DENSITY, Cramer-scaled: base row p_b = p A_b / A_T (fractional,
                  ln K interpolated linearly between integer rows and columns), raised to the power r = p / p_b and
                  renormalised, increments stretched by r (fw.scale1's map for one row); with a floor p_b >= 6, so that
                  no small-number row of the base is stretched (below the floor r = p / 6: the branching scaling, a row
                  of p parents is the (p/6)-fold convolution of a row of 6 in large-deviation form).
  ln tau = -ln(sum_p pi(p) K(0|p)), pi the quasi-stationary law of that kernel (fw.qsd1).
The map preserves the Cramer root at equal density (theta_T(p) = theta_b(p_b)) [exact for the LD form; checked on rows].
"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fw

FLOOR = 6


def scaled_row(Lb, pb, r, AT, p):
    """Row p of a target of AT cells from base log-kernel Lb at fractional row pb, power r, increments stretched by r."""
    Ab = Lb.shape[0] - 1
    i = min(int(math.floor(pb)), Ab - 1); f = pb - i
    row = (1 - f) * Lb[i] + f * Lb[i + 1] if pb >= 1 else Lb[1] + (pb - 1) * (Lb[2] - Lb[1])
    pp = np.arange(AT + 1); w = pb + (pp - p) / r                       # base column for each target p'
    w = np.clip(w, 0, Ab); j = np.minimum(np.floor(w).astype(int), Ab - 1); g = w - j
    col = (1 - g) * row[j] + g * row[j + 1]
    col = col * r; col -= col.max(); out = np.exp(col)
    out[(pb + (pp - p) / r) < 0] = 0.0; out[(pb + (pp - p) / r) > Ab] = 0.0
    return out / out.sum()


def build(base, target, pc=None, base5=None):
    Db = fw.load(base); Dt = fw.load(target); Ab = Db['A']; AT = Dt['A']
    Kb = fw.kernel1(Db['H2']); Lb = np.log(np.maximum(Kb, 1e-300)); Kt = fw.kernel1(Dt['H2'])
    rs = Dt['H2'].sum(1)
    if pc is None: pc = next(p for p in range(1, AT + 1) if rs[p] >= 2000)
    D5 = fw.load(base5) if base5 is not None else (Db if Ab == 63 else fw.load(11))
    K5 = fw.kernel1(D5['H2']); A5 = D5['A']
    K = np.zeros((AT + 1, AT + 1)); K[0, 0] = 1
    for p in range(1, AT + 1):
        if p >= pc: K[p] = Kt[p]
        elif p <= 5: K[p, :min(A5, AT) + 1] = K5[p, :min(A5, AT) + 1]; K[p] /= K[p].sum()
        else:
            pb = max(p * Ab / AT, FLOOR); r = p / pb
            K[p] = scaled_row(Lb, pb, r, AT, p)
    return K, Db, Dt, pc


def root(row, p):
    A = len(row) - 1; d = np.arange(A + 1) - p; k = row / row.sum()
    if (k * d).sum() <= 0 or k[:p].sum() == 0: return 0.0
    f = lambda th: (k * np.exp(-th * d)).sum() - 1
    lo, hi = 1e-9, 0.05
    while f(hi) < 0 and hi < 60: hi *= 2
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if f(mid) < 0: lo = mid
        else: hi = mid
    return 0.5 * (lo + hi)


def cmd_pred(base, target, pc=None):
    K, Db, Dt, pc = build(fw.tok(base), fw.tok(target), pc, fw.tok(os.environ['BASE5']) if 'BASE5' in os.environ else None)
    pi, d = fw.qsd1(K); AT = Dt['A']
    th = [root(K[p], p) for p in range(1, AT + 1)]
    print(f'rule P: base {base} (A {Db["A"]}), target {target} (A {AT}), p_c {pc}: ln tau = {-math.log(d):.4f}; '
          f'sum of Cramer roots {sum(th):.4f} ({sum(th) / AT:.4f} A; rows < p_c: {sum(th[:pc - 1]):.4f}, rows >= p_c: {sum(th[pc - 1:]):.4f})')
    print('   theta(p), p = 1..p_c+4: ' + ' '.join(f'{p}:{th[p - 1]:.3f}' for p in range(1, min(AT, pc + 4) + 1)))
    return -math.log(d)


if __name__ == '__main__':
    if sys.argv[1] == 'pred': cmd_pred(sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else None)
    elif sys.argv[1] == 'roots':
        for nm in sys.argv[2:]:
            D = fw.load(fw.tok(nm)); K = fw.kernel1(D['H2']); rs = D['H2'].sum(1)
            print(nm, ' '.join(f'{p}:{root(K[p], p):.3f}' for p in range(1, D['A'] + 1) if rs[p] >= 2000))
