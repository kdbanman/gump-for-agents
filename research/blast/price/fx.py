#!/usr/bin/env python3
"""fx.py (research/blast/price, successor of agent price): rule P, the population chain of a face of A_T cells built
from ingredients that need no death of that face, and its lifetime.

    python3 research/blast/price/fx.py pred BASE TARGET [PC]     ln tau of TARGET by rule P (BASE, TARGET: fw.py names)
    python3 research/blast/price/fx.py roots NAME [NAME ...]     Cramer roots theta(p) of the measured rows
    python3 research/blast/price/fx.py vee NAME [NAME ...]       V of a face's law: ln tau of the chain whose law is that
                                                                 face's, held fixed, at 63 ... 135 cells, and the slopes
    python3 research/blast/price/fx.py chim A B XS               chimeras: rows x < XS of law A with rows x >= XS of law
                                                                 B (both of the same area), and the reverse; their V
    python3 research/blast/price/fx.py eqd BIG SMALL X0 X1       theta of BIG's rows against SMALL's at equal density
                                                                 (interpolated), rows with >= 2,000 counts, X0 <= x <= X1
    python3 research/blast/price/fx.py ramp NAME [NAME ...]      ramp (x >= 0.25) and thin parts of sum theta / A
    python3 research/blast/price/fx.py account NAME [NAME ...]   the law carried to 84, 108, 135 cells: slope of sum theta
                                                                 (the ladder price), slope of ln tau (V), their difference
                                                                 (the finite-step loss), and the ramp part at the law's size
    python3 research/blast/price/fx.py seedslopes                rule P's slope 84 -> 108 over every single-seed choice of
                                                                 its four ingredients (p_c fixed at 11 and 16)
    python3 research/blast/price/fx.py falls NAME [NAME ...]     -ln(rate) of one-generation falls from >= lamA to <= y A
    NAME for vee: a face with all rows measured (9, 11, w48, w63), or LONG:SMALL (e.g. b13:11) = rows >= 6 from the long
    run LONG, rows <= 5 from SMALL at equal population.

Rule P (frozen in PREDICTIONS.md block 10 before any 84- or 108-cell value of it was computed):
  rows p >= p_c : the target's own measured rows (fw.kernel1 of its living-state run; p_c = lowest row with >= 2,000
                  counts, or PC);
  rows p <= 5   : the base face's measured rows at equal POPULATION (63-cell face unless BASE5 is set);
  rows 6 <= p < p_c : the base face's rows at equal DENSITY, Cramer-scaled: base row p_b = the integer nearest to
                  max(p A_b / A_T, 6), raised to the power r = p / p_b and renormalised, increments stretched by r (ln K
                  interpolated linearly between integer columns): the branching scaling (a row of p parents is the
                  r-fold convolution of a row of p_b parents in large-deviation form). The floor p_b >= 6 keeps the
                  small-number rows of the base (p <= 5) from being stretched.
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
            pb = int(round(max(p * Ab / AT, FLOOR))); r = p / pb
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


def law(name):
    if ':' in name:
        lg, sm = name.split(':'); return build(fw.tok(sm), fw.tok(lg), 6)[0]
    return fw.kernel1(fw.load(fw.tok(name))['H2'])


def qsd_eig(K):
    M = K[1:, 1:]; w, v = np.linalg.eig(M.T); i = int(np.argmax(w.real)); pi = np.abs(v[:, i].real); pi /= pi.sum()
    return pi, float(pi @ K[1:, 0])


def carried(Kb, AT):
    Ab = Kb.shape[0] - 1; L = np.log(np.maximum(Kb, 1e-300)); K = np.zeros((AT + 1, AT + 1)); K[0, 0] = 1
    for p in range(1, AT + 1):
        if p <= 5: K[p, :min(Ab, AT) + 1] = Kb[p, :min(Ab, AT) + 1]; K[p] /= K[p].sum()
        else:
            pb = int(round(max(p * Ab / AT, FLOOR))); K[p] = scaled_row(L, pb, p / pb, AT, p)
    return K


def cmd_account(names, Bs=(84, 108, 135)):
    for nm in names:
        Kb = law(nm); A = Kb.shape[0] - 1; out = []
        for B in Bs:
            K = carried(Kb, B); out.append((sum(root(K[p], p) for p in range(1, B + 1)), -math.log(qsd_eig(K)[1])))
        th = [root(Kb[p], p) for p in range(1, A + 1)]; ramp = sum(t for p, t in enumerate(th, 1) if p / A >= 0.25) / A
        res = []
        for i in range(len(Bs) - 1):
            d = Bs[i + 1] - Bs[i]; ls = (out[i + 1][0] - out[i][0]) / d; v = (out[i + 1][1] - out[i][1]) / d
            res.append(f'{Bs[i]}-{Bs[i + 1]}: ladder {ls:.4f}, V {v:.4f}, finite steps {ls - v:.4f}')
        print(f'law of {nm} (A {A}): ramp {ramp:.4f};  ' + ';  '.join(res), flush=True)


if __name__ == '__main__' and sys.argv[1] == 'account': cmd_account(sys.argv[2:])


def fixed_chain(Kb, AT):
    """The law Kb held fixed, carried to AT cells: rows <= 5 at equal population, rows >= 6 at equal density (rule P's map)."""
    Ab = Kb.shape[0] - 1; L = np.log(np.maximum(Kb, 1e-300)); K = np.zeros((AT + 1, AT + 1)); K[0, 0] = 1
    for p in range(1, AT + 1):
        if p <= 5: K[p, :min(Ab, AT) + 1] = Kb[p, :min(Ab, AT) + 1]; K[p] /= K[p].sum()
        else:
            pb = int(round(max(p * Ab / AT, FLOOR))); K[p] = scaled_row(L, pb, p / pb, AT, p)
    return -math.log(qsd_eig(K)[1])


def cmd_vee(names, Ats=(63, 84, 108, 135)):
    for nm in names:
        Kb = law(nm); v = [fixed_chain(Kb, a) for a in Ats]
        print(f'law of {nm} (A {Kb.shape[0] - 1}): ln tau at ' + ', '.join(f'{a}: {x:.3f}' for a, x in zip(Ats, v)) +
              ';  slopes ' + ', '.join(f'{Ats[i]}-{Ats[i + 1]}: {(v[i + 1] - v[i]) / (Ats[i + 1] - Ats[i]):.4f}' for i in range(len(Ats) - 1)), flush=True)


if __name__ == '__main__' and sys.argv[1] == 'vee': cmd_vee(sys.argv[2:])


def cmd_chim(a, b, xs, Ats=(63, 84, 108, 135)):
    Ka, Kb = law(a), law(b); A = Ka.shape[0] - 1
    assert Kb.shape == Ka.shape, 'chimeras need two faces of the same area'
    for nm, (thin, ramp) in ((f'{a}', (Ka, Ka)), (f'{b}', (Kb, Kb)), (f'{a} below {xs} + {b} above', (Ka, Kb)), (f'{b} below {xs} + {a} above', (Kb, Ka))):
        K = ramp.copy()
        for p in range(1, A + 1):
            if p / A < xs: K[p] = thin[p]
        v = [fixed_chain(K, t) for t in Ats]
        th = [root(K[p], p) for p in range(1, A + 1)]
        print(f'{nm:30s} ln tau at {A}: {v[0]:.3f}; slopes ' + ', '.join(f'{Ats[i]}-{Ats[i + 1]}: {(v[i + 1] - v[i]) / (Ats[i + 1] - Ats[i]):.4f}' for i in range(len(Ats) - 1)) +
              f';  sum theta/A below {xs}: {sum(t for p, t in enumerate(th, 1) if p / A < xs) / A:.4f}, above: {sum(t for p, t in enumerate(th, 1) if p / A >= xs) / A:.4f}', flush=True)


def cmd_falls(names):
    for nm in names:
        D = fw.load(fw.tok(nm)); H2 = D['H2']; A = D['A']; E = H2.sum(); lam = D['lamA']; out = []
        for y in (0.305, 0.25):
            L1 = int(math.floor(y * A + 0.5)); n = H2[lam:, :L1 + 1].sum()
            out.append(f'y {y}: {int(n)} falls, -ln rate {-math.log(n / E) if n > 0 else float("nan"):.3f}')
        print(f'{nm} (A {A}): ' + ';  '.join(out))


if __name__ == '__main__' and sys.argv[1] == 'falls': cmd_falls(sys.argv[2:])


def cmd_eqd(big, small, x0, x1):
    Db = fw.load(fw.tok(big)); Ds = fw.load(fw.tok(small)); Kb = fw.kernel1(Db['H2']); Ks = fw.kernel1(Ds['H2'])
    Ab, As = Db['A'], Ds['A']; rb = Db['H2'].sum(1); rs = Ds['H2'].sum(1)
    ths = np.array([root(Ks[p], p) if rs[p] >= 2000 else np.nan for p in range(1, As + 1)]); ex = []
    for p in range(1, Ab + 1):
        x = p / Ab
        if not (x0 <= x <= x1) or rb[p] < 2000: continue
        v = np.interp(x * As, np.arange(1, As + 1), ths); t = root(Kb[p], p); ex.append(t - v)
        print(f'{p:3d} x {x:.3f} theta_{big} {t:.4f} ({int(rb[p])} counts)  theta_{small} at {x * As:.2f}: {v:.4f}  diff {t - v:+.4f}')
    print(f'mean difference {np.nanmean(ex):+.4f} over {len(ex)} rows')


def cmd_ramp(names):
    for nm in names:
        D = fw.load(fw.tok(nm)); K = fw.kernel1(D['H2']); A = D['A']; rs = D['H2'].sum(1)
        th = {p: root(K[p], p) for p in range(1, A + 1) if rs[p] >= 2000}
        full = all(p in th for p in range(1, int(0.25 * A)))
        print(f'{nm} (A {A}): ramp sum_(x>=0.25) theta/A = {sum(t for p, t in th.items() if p / A >= 0.25) / A:.4f}; thin '
              + (f'{sum(t for p, t in th.items() if p / A < 0.25) / A:.4f}' if full else f'(rows from p = {min(th)} only)'))


if __name__ == '__main__' and sys.argv[1] == 'eqd': cmd_eqd(sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5]))
if __name__ == '__main__' and sys.argv[1] == 'ramp': cmd_ramp(sys.argv[2:])
def cmd_seedslopes():
    P = lambda b, t, pc: -math.log(qsd_eig(build(fw.tok(b), fw.tok(t), pc)[0])[1])
    p84 = {(b, t): P(b, t, 11) for b in ('11', 'h11') for t in ('b13', 'c13', 'n13')}
    p108 = {(b, t): P(b, t, 16) for b in ('b13', 'c13', 'n13') for t in ('b15', 'd15')}
    sl = np.array([(v2 - v1) / 24 for v1 in p84.values() for v2 in p108.values()])
    print('P84 by (63-cell base, 84-cell rows):', {k: round(v, 3) for k, v in p84.items()})
    print('P108 by (84-cell base, 108-cell rows):', {k: round(v, 3) for k, v in p108.items()})
    print(f'slope over {len(sl)} combinations: mean {sl.mean():.4f}, sd {sl.std():.4f}, range {sl.min():.4f} .. {sl.max():.4f} (gump 0.2166)')


if __name__ == '__main__' and sys.argv[1] == 'seedslopes': cmd_seedslopes()
if __name__ == '__main__' and sys.argv[1] == 'chim': cmd_chim(sys.argv[2], sys.argv[3], float(sys.argv[4]))
if __name__ == '__main__':
    if sys.argv[1] == 'pred': cmd_pred(sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else None)
    elif sys.argv[1] == 'roots':
        for nm in sys.argv[2:]:
            D = fw.load(fw.tok(nm)); K = fw.kernel1(D['H2']); rs = D['H2'].sum(1)
            print(nm, ' '.join(f'{p}:{root(K[p], p):.3f}' for p in range(1, D['A'] + 1) if rs[p] >= 2000))
