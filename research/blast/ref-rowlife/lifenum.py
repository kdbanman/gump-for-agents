#!/usr/bin/env python3
"""ref-rowlife: exact chains of the line and the row (closed form of Lemma 1, validated against reference/oracle.py
by objects.py), and every numerical inequality of the RowLife headline theorems, at chosen rational densities.

  python3 lifenum.py run Lmax     table of truth vs bound for the line (L = 1..Lmax) and the row (2N = 2..Lmax)
  python3 lifenum.py mp L [i]     ln tau and inc_max in 50-digit decimal arithmetic, one small L, density i

Quantities (all from the full start or the quasi-stationary law of the chain killed at the empty ring):
  inc_max = max_t P_full(alive at t, dead at t + 1)   (line_peierls2, line_peierls_cert, row_peierls2)
  ln tau  = -ln(1 - lambda), 1 - lambda = sum_x mu(x) P(x, empty)  (positive sums only: relative accuracy kept)
  E_full T                                            (ET_full_ge)
"""
import sys, math
from fractions import Fraction as F
import numpy as np


def bdist(r1, r2):
    """law of b = Bin(2, r1) + Bin(1, r2)"""
    p = [0.0] * 4
    for a in range(3):
        pa = math.comb(2, a) * r1 ** a * (1 - r1) ** (2 - a)
        for c in range(2):
            pc = r2 if c else 1 - r2
            p[a + c] += pa * pc
    return p


def line_kernel(L, r1, r2):
    """P[x, y] for the line: cells independent given x; cell alive next iff s + b >= 4"""
    pb = bdist(r1, r2)
    alive = [sum(pb[b] for b in range(4) if s + b >= 4) for s in range(4)]   # P(alive | s)
    n = 1 << L
    xs = np.arange(n)
    bits = (xs[:, None] >> np.arange(L)[None, :]) & 1                          # n x L
    s = bits + np.roll(bits, 1, axis=1) + np.roll(bits, -1, axis=1)            # x[i-1] + x[i] + x[i+1]
    pa = np.array(alive)[s]                                                    # n x L: P(cell i alive next)
    # P[x, y] = prod_i (pa if y_i else 1 - pa)
    P = np.ones((n, n))
    for i in range(L):
        yi = bits[:, i][None, :]
        P *= np.where(yi == 1, pa[:, i][:, None], 1 - pa[:, i][:, None])
    return P


def row_kernel(N, r1, r2):
    """P[x, y] for the row of 2N cells; pair k = cells (2k, 2k+1) share coin c0 (r1); Y cell 2k has private c1 (r1),
    c2 (r2); X cell 2k+1 has c3 (r1), c4 (r2)"""
    L = 2 * N
    # joint law of (bY, bX)
    joint = np.zeros((4, 4))
    for v in range(32):
        c = [(v >> r) & 1 for r in range(5)]
        pr = 1.0
        for r in range(5):
            rr = r2 if r in (2, 4) else r1
            pr *= rr if c[r] else 1 - rr
        joint[c[1] + c[0] + c[2], c[3] + c[0] + c[4]] += pr
    n = 1 << L
    xs = np.arange(n)
    bits = (xs[:, None] >> np.arange(L)[None, :]) & 1
    s = bits + np.roll(bits, 1, axis=1) + np.roll(bits, -1, axis=1)
    P = np.ones((n, n))
    for k in range(N):
        sY, sX = s[:, 2 * k], s[:, 2 * k + 1]
        # q[a][b](x) = P(Y alive = a, X alive = b | sY, sX)
        q = {}
        for a in (0, 1):
            for b in (0, 1):
                m = np.zeros((4, 4))   # indexed by (sY, sX)
                for sy in range(4):
                    for sx in range(4):
                        tot = 0.0
                        for by in range(4):
                            for bx in range(4):
                                if (sy + by >= 4) == bool(a) and (sx + bx >= 4) == bool(b):
                                    tot += joint[by, bx]
                        m[sy, sx] = tot
                q[a, b] = m[sY, sX]       # vector over x
        yY = bits[:, 2 * k][None, :]
        yX = bits[:, 2 * k + 1][None, :]
        fac = np.zeros((n, n))
        for a in (0, 1):
            for b in (0, 1):
                fac += np.where((yY == a) & (yX == b), q[a, b][:, None], 0.0)
        P *= fac
    return P


def analyse(P, tol=1e-14, tmax=200000):
    n = P.shape[0]
    full = n - 1
    Q = P[1:, 1:]
    d = P[1:, 0]
    # quasi-stationary law by power iteration (positive arithmetic: relative accuracy entrywise)
    mu = np.ones(n - 1) / (n - 1)
    for it in range(tmax):
        m2 = mu @ Q
        m2 /= m2.sum()
        if np.max(np.abs(m2 - mu) / m2) < tol:
            mu = m2
            break
        mu = m2
    haz = float(mu @ d)            # 1 - lambda, from positive terms
    lntau = -math.log(haz)
    # inc_t = P_full(alive at t, dead at t + 1), t = 0, 1, ... until v_t / |v_t| = mu; after that inc_t is
    # |v_t| * haz up to the tolerance and decreases (|v_{t+1}| = lambda |v_t|)
    v = np.zeros(n - 1)
    v[full - 1] = 1.0
    inc_max, t_arg = 0.0, 0
    ET = 0.0
    for t in range(tmax):
        sv = v.sum()
        inc = float(v @ d)
        if inc > inc_max:
            inc_max, t_arg = inc, t
        if t > 0 and np.max(np.abs(v / sv - mu) / mu) < 1e-10:
            break
        ET += sv
        v = v @ Q
    ET += v.sum() / haz            # tail: P(T > t') = |v_t| lambda^(t' - t) for t' >= t
    return dict(inc_max=inc_max, t_arg=t_arg, lntau=lntau, ET=ET, it=it, tconv=t)


def bounds_line(L, r1, r2):
    q = r1 * r1 * r2
    eps = 1 - q
    beta = (1 - r1) ** 2 * (1 - r2)
    out = {}
    C = math.log(4 * math.log(2) + 2 * L * L * math.log(1 / q))
    if q >= 0.8 - 1e-15:
        out['peierls2'] = (2 * eps) ** L * (1 + L / 4)
        if L >= 3:
            out['paper_lo'] = L * math.log(1 / (2 * eps)) - math.log(1 + L / 4) - C
            out['simple_lo'] = L * math.log(1 / (2 * eps)) - 3 * math.log(L) - 2
            out['ET_lo'] = 1 / (8 * (2 * eps) ** L * (1 + L / 4))
    out['paper_hi'] = L * math.log(1 / beta)
    for name, e0, z, f in CERTS:
        if eps <= e0 + 1e-15:
            u = e0 * z
            c = f / z ** 2 * max(u ** 3, u ** 6 * (1 + f))
            delta = (u ** L + L * c) / z ** L
            out['cert_' + name] = delta
            out['lncert_' + name] = L * math.log(z) - math.log(u ** L + L * c) - C
    return out


def bounds_row(N, r1, r2):
    L = 2 * N
    q = r1 * r1 * r2
    et = math.sqrt(1 - 2 * q + r1 ** 3 * r2 ** 2)
    beta = (1 - r1) ** 2 * (1 - r2)
    out = {'epsT': et}
    if et <= 0.2 + 1e-15:
        out['peierls2'] = (2 * et) ** L * (1 + L / 4)
        if N >= 2:
            C = math.log(4 * math.log(2) + 2 * L * L * math.log(1 / q))
            out['paper_lo'] = L * math.log(1 / (2 * et)) - math.log(1 + L / 4) - C
    out['paper_hi'] = L * math.log(1 / beta)
    return out


CERTS = [('3_20', 3 / 20, 9 / 2, 289 / 50), ('tenth', 1 / 10, 79 / 10, 9.0), ('1_20', 1 / 20, 179 / 10, 721 / 50),
         ('1_50', 1 / 50, 959 / 20, 199 / 5), ('1_100', 1 / 100, 97.0, 747 / 20), ('wide', 207 / 1000, 2.0, 9 / 2)]

# densities: rational pairs (rho1, rho2) with rho1^2 rho2 exactly at the thresholds, and splits at the extremes
DENS = [
    ('q=4/5 a', F(9, 10), F(80, 81)), ('q=4/5 b', F(20, 21), F(441, 500)), ('q=4/5 c', F(999, 1000), F(800000, 998001)),
    ('q=4/5 d', F(8945, 10000), None),
    ('q=0.793 a', F(9, 10), F(793, 810)), ('q=0.793 b', F(999, 1000), F(793000, 998001)),
    ('q=17/20', F(19, 20), F(17 * 400, 20 * 361)), ('q=9/10', F(19, 20), F(9 * 400, 10 * 361)),
    ('q=19/20', F(99, 100), F(19 * 10000, 20 * 9801)), ('q=49/50', F(995, 1000), F(49 * 1000000, 50 * 990025)),
    ('q=99/100', F(9975, 10000), F(99 * 100000000, 100 * 99500625)),
    ('rho=0.9655', F(9655, 10000), F(9655, 10000)), ('rho=0.965', F(965, 1000), F(965, 1000)),
    ('rho=0.98', F(98, 100), F(98, 100)), ('rho=0.9284', F(9284, 10000), F(9284, 10000)),
]


def dens():
    out = []
    for name, a, b in DENS:
        if b is None:      # q = 4/5 with rho2 as close to 1 as possible: rho1 = sqrt(0.8/rho2); here rho2 = 0.8/a^2
            b = F(4, 5) / (a * a)
        assert 0 < a < 1 and 0 < b < 1, (name, a, b)
        out.append((name, a, b))
    return out


def upd(worst, k, val, name, L, mode):
    """keep the worst case: mode 'max' for ratios truth/bound of upper bounds, 'min' for margins and ratios of lower
    bounds"""
    if k not in worst or (val > worst[k][0] if mode == 'max' else val < worst[k][0]):
        worst[k] = (val, name, L)


def run(Lmax):
    print('# line: truth vs bound; ratios r = truth/bound for upper-type bounds on probabilities, '
          'margins m = truth - bound for lower bounds on ln tau (must be >= 0)')
    worst = {}
    for name, a, b in dens():
        r1, r2 = float(a), float(b)
        q = a * a * b
        for L in range(1, Lmax + 1):
            P = line_kernel(L, r1, r2)
            assert np.allclose(P.sum(1), 1)
            A = analyse(P)
            B = bounds_line(L, r1, r2)
            parts = [f"line {name:11s} q={float(q):.6f} L={L:2d} lntau={A['lntau']:9.4f} inc_max={A['inc_max']:.3e}"
                     f"(t={A['t_arg']})"]
            for k, val in B.items():
                if k in ('peierls2',) or k.startswith('cert_'):
                    r = A['inc_max'] / val
                    parts.append(f"{k}:r={r:.3g}")
                    upd(worst, k, r, name, L, 'max')
                    assert r <= 1, ('VIOLATION', name, L, k, A['inc_max'], val)
                elif k == 'ET_lo':
                    r = A['ET'] / val
                    parts.append(f"ET_full={A['ET']:.4g}:r={r:.3g}")
                    assert r >= 1, ('VIOLATION', name, L, k)
                    upd(worst, k, r, name, L, 'min')
                elif k == 'paper_hi':
                    m = val - A['lntau']
                    parts.append(f"hi:{val:.3f}(m={m:.3f})")
                    assert m >= -1e-9, ('VIOLATION', name, L, k)
                    upd(worst, k, m, name, L, 'min')
                else:
                    m = A['lntau'] - val
                    parts.append(f"{k}:{val:.3f}(m={m:.3f})")
                    assert m >= 0, ('VIOLATION', name, L, k, A['lntau'], val)
                    upd(worst, k, m, name, L, 'min')
            print(' '.join(parts), flush=True)
    for name, a, b in dens():
        r1, r2 = float(a), float(b)
        for N in range(1, Lmax // 2 + 1):
            P = row_kernel(N, r1, r2)
            assert np.allclose(P.sum(1), 1)
            A = analyse(P)
            B = bounds_row(N, r1, r2)
            parts = [f"row  {name:11s} epsT={B['epsT']:.5f} L={2 * N:2d} lntau={A['lntau']:9.4f} "
                     f"inc_max={A['inc_max']:.3e}(t={A['t_arg']})"]
            for k, val in B.items():
                if k == 'epsT':
                    continue
                if k == 'peierls2':
                    r = A['inc_max'] / val
                    parts.append(f"row_peierls2:r={r:.3g}")
                    assert r <= 1, ('VIOLATION row', name, N)
                    upd(worst, 'row_' + k, r, name, 2 * N, 'max')
                elif k == 'paper_hi':
                    m = val - A['lntau']
                    parts.append(f"hi:{val:.3f}(m={m:.3f})")
                    assert m >= -1e-9
                    upd(worst, 'row_hi', m, name, 2 * N, 'min')
                else:
                    m = A['lntau'] - val
                    parts.append(f"lo:{val:.3f}(m={m:.3f})")
                    assert m >= 0, ('VIOLATION row lo', name, N)
                    upd(worst, 'row_lo', m, name, 2 * N, 'min')
            print(' '.join(parts), flush=True)
    print('# worst case per bound (largest truth/bound ratio for probability bounds; smallest margin or ratio for '
          'lower bounds):')
    for k, v in worst.items():
        print('#  ', k, v)
    print('NO VIOLATION')


def mp_check(L, which=0, iters=3000):
    """the line's ln tau and inc_max at one density in 50-digit decimal arithmetic, against the float code"""
    import decimal
    from decimal import Decimal as D
    decimal.getcontext().prec = 50
    name, a, b = dens()[which]
    r1, r2 = D(a.numerator) / D(a.denominator), D(b.numerator) / D(b.denominator)
    pb = [D(0)] * 4
    for x in range(3):
        for c in range(2):
            pb[x + c] += math.comb(2, x) * r1 ** x * (1 - r1) ** (2 - x) * (r2 if c else 1 - r2)
    alive = [sum((pb[bb] for bb in range(4) if s + bb >= 4), D(0)) for s in range(4)]
    n = 1 << L
    P = [[D(0)] * n for _ in range(n)]
    for x in range(n):
        bx = [(x >> i) & 1 for i in range(L)]
        for y in range(n):
            pr = D(1)
            for i in range(L):
                s = bx[(i - 1) % L] + bx[i] + bx[(i + 1) % L]
                pr *= alive[s] if (y >> i) & 1 else 1 - alive[s]
            P[x][y] = pr
    mu = [D(1) / (n - 1)] * (n - 1)
    for it in range(iters):
        m2 = [sum((mu[x - 1] * P[x][y] for x in range(1, n)), D(0)) for y in range(1, n)]
        lam = sum(m2)
        mu = [v / lam for v in m2]
    haz = sum((mu[x - 1] * P[x][0] for x in range(1, n)), D(0))
    v = [D(0)] * (n - 1)
    v[n - 2] = D(1)
    best = D(0)
    for t in range(300):
        inc = sum((v[x - 1] * P[x][0] for x in range(1, n)), D(0))
        best = max(best, inc)
        v = [sum((v[x - 1] * P[x][y] for x in range(1, n)), D(0)) for y in range(1, n)]
    A = analyse(line_kernel(L, float(a), float(b)))
    print(f"decimal-50 line {name} L={L}: lntau = {-haz.ln():.15f} (float code {A['lntau']:.15f}); "
          f"inc_max = {best:.15e} (float code {A['inc_max']:.15e})")


if __name__ == '__main__':
    if sys.argv[1] == 'run':
        run(int(sys.argv[2]))
    elif sys.argv[1] == 'mp':
        mp_check(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 0)


def negative_control():
    """the checker must reject false bounds: ln tau <= (1/2) L ln(1/beta), and inc_max <= (1 - lambda)/10 (false: the
    increments settle at about 1 - lambda), at q = 4/5"""
    name, a, b = dens()[0]
    r1, r2 = float(a), float(b)
    caught = []
    for L in (3, 6, 9):
        A = analyse(line_kernel(L, r1, r2))
        beta = (1 - r1) ** 2 * (1 - r2)
        eps = 1 - r1 * r1 * r2
        caught.append((L, A['lntau'] > 0.5 * L * math.log(1 / beta), A['inc_max'] > math.exp(-A['lntau']) / 10))
    print('negative control (False bounds must be caught):', caught)


if __name__ == '__main__' and sys.argv[1] == 'neg':
    negative_control()
