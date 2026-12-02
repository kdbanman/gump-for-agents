#!/usr/bin/env python3
"""Outside referee's exact computations for research/blast/b2free/PROOF.md.  Own code; nothing imported from
research/blast/.  The chain (PROOF.md section 1, re-derived in geom.py against reference/oracle.py):

    line Lambda_L:  x'_j = 1{ x_{j-1} + x_j + x_{j+1} + b_j >= 4 },  b_j = Bin(2, rho1) + Bin(1, rho2), independent
    row R_L over shared coins: the same, but cells (m-1, m), m even, share one of their two rho1-coins
    percolation chain (the extremal chain for (D), (O)): x'_j = 1{ site open and x_{j-1}+x_j+x_{j+1} >= 1 }

  chain.py thm                  Theorem 1: exact ln tau against both bounds, L = 3..LMAX, a grid of (rho1, rho2)
                                inside, at the edge of, and beyond the hypothesis rho1^2 rho2 >= 4/5
  chain.py full                 the from-the-full-line statements: max_t P_full(T=t) <= (2 eps)^L (1+L/4),
                                E_full T >= (2 eps)^-L / (8 (1+L/4)); line chain and percolation chain
  chain.py row                  Theorem 2: the same for the row over shared coins
  chain.py prec                 the float method against 60-digit decimal arithmetic (L = 3..6)
  chain.py rational             P_full(T = t) in exact rationals (L = 3..6) against delta_1, eps = 1/5 and 1/10
"""
import sys, math, itertools
from fractions import Fraction as Fr
import numpy as np

LN2 = math.log(2.0)


# ---------------------------------------------------------------- kernels
def coin_pmf(r1, r2):
    """P(b = 0..3), b = Bin(2, r1) + Bin(1, r2).  Works for floats, Fractions, Decimals."""
    one = r1 * 0 + 1
    a = [(one - r1) * (one - r1), 2 * r1 * (one - r1), r1 * r1]
    return [a[0] * (one - r2), a[1] * (one - r2) + a[0] * r2, a[2] * (one - r2) + a[1] * r2, a[2] * r2]


def alive_by_s_line(r1, r2):
    p = coin_pmf(r1, r2)
    return [p[0] * 0, p[3], p[2] + p[3], p[1] + p[2] + p[3]]          # P(b >= 4 - s), s = 0..3


def alive_by_s_perc(eps):
    return [eps * 0, 1 - eps, 1 - eps, 1 - eps]


def svec(L):
    """s[x, j] = x_{j-1} + x_j + x_{j+1} for every state x (bit j of the integer x is cell j)."""
    x = np.arange(1 << L)
    bits = (x[:, None] >> np.arange(L)[None, :]) & 1
    return bits + np.roll(bits, 1, axis=1) + np.roll(bits, -1, axis=1), bits


def kernel_product(L, a):
    """Dense kernel M[x, y] for independent cells with P(alive) = a[s_j(x)].  a: 4 floats."""
    s, _ = svec(L)
    A = np.asarray(a, float)[s]                                        # (2^L, L)
    M = np.ones((1 << L, 1))
    for j in range(L):
        M = np.concatenate([M * (1 - A[:, j, None]), M * A[:, j, None]], axis=1)
    return M


def kernel_row_shared(L, r1, r2):
    """Row over shared coins: pairs (m-1, m), m even, share one rho1-coin c; each cell has a private rho1-coin
    and a private rho2-coin besides.  alive iff s + c + b' >= 4."""
    assert L % 2 == 0
    s, _ = svec(L)
    pb = [(1 - r1) * (1 - r2), r1 * (1 - r2) + (1 - r1) * r2, r1 * r2]  # private b' = 0, 1, 2
    def g(c):                                                          # g[s] = P(b' >= 4 - s - c)
        return np.array([sum(pb[k] for k in range(3) if sv + c + k >= 4) for sv in range(4)])
    g0, g1 = g(0), g(1)
    M = np.ones((1 << L, 1)); cols = np.zeros(1, np.int64)
    for m in range(0, L, 2):
        i1, i2 = (m - 1) % L, m
        blocks = []; newcols = []
        for v1 in (0, 1):
            for v2 in (0, 1):
                pr = 0
                for c, pc, gg in ((0, 1 - r1, g0), (1, r1, g1)):
                    a1 = gg[s[:, i1]]; a2 = gg[s[:, i2]]
                    pr = pr + pc * (a1 if v1 else 1 - a1) * (a2 if v2 else 1 - a2)
                blocks.append(M * pr[:, None]); newcols.append(cols + (v1 << i1) + (v2 << i2))
        M = np.concatenate(blocks, axis=1); cols = np.concatenate(newcols)
    return M[:, np.argsort(cols)]


# ---------------------------------------------------------------- quasi-stationary quantities
def qsd(M, tol=1e-15, itmax=200000):
    """Left Perron vector mu of the killed kernel Q = M[1:, 1:] (state 0 = empty) by power iteration, and
    1 - lambda = sum_x mu(x) M[x, 0] (a sum of positive terms: no cancellation however small 1 - lambda is)."""
    Q = M[1:, 1:]; k = M[1:, 0]
    mu = np.full(Q.shape[0], 1.0 / Q.shape[0])
    for it in range(itmax):
        nu = mu @ Q
        nu /= nu.sum()
        d = np.max(np.abs(nu - mu) / np.maximum(nu, 1e-300))
        mu = nu
        if d < tol * 50:
            break
    one_minus_lam = float(mu @ k)
    return mu, one_minus_lam, it + 1


def right_vec(M, mu, tol=1e-14, itmax=200000):
    Q = M[1:, 1:]
    h = np.ones(Q.shape[0])
    for it in range(itmax):
        g = Q @ h
        g /= (mu @ g)
        d = np.max(np.abs(g - h) / np.maximum(g, 1e-300))
        h = g
        if d < tol * 50:
            break
    return h


def ln_E_full(M, mu, oml):
    """ln E_full T.  If 1 - lambda > 1e-7: the linear system (I - Q) e = 1.  Otherwise the system is singular to
    double precision and E_full T = h(full) / (1 - lambda) + O(mixing time), h the right Perron vector, mu.h = 1
    (relative error of order (1 - lambda) x mixing time < 1e-5)."""
    if oml > 1e-7:
        Q = M[1:, 1:]
        e = np.linalg.solve(np.eye(Q.shape[0]) - Q, np.ones(Q.shape[0]))
        return math.log(e[-1])
    h = right_vec(M, mu)
    return -math.log(oml) + math.log(h[-1])


def pfull_T(M, tmax):
    """P_full(T = t), t = 1..tmax (positive sums only)."""
    Q = M[1:, 1:]; k = M[1:, 0]
    v = np.zeros(Q.shape[0]); v[-1] = 1.0                              # full state = index 2^L - 2 after dropping 0
    out = []
    for t in range(1, tmax + 1):
        out.append(float(v @ k)); v = v @ Q
    return out


# ---------------------------------------------------------------- the paper's bounds
def thm1_bounds(L, eps, q, beta):
    lower = L * math.log(1 / (2 * eps)) - math.log(1 + L / 4) - math.log(4 * LN2 + 2 * L * L * math.log(1 / q))
    upper = L * math.log(1 / beta)
    return lower, upper


def delta1_cor3(L, eps):
    """delta_1 with the certificate (z, f) = (1/(2 eps), 5); and the weaker closed form (2 eps)^L (1 + L/4)."""
    kf = 5 * eps * eps
    return eps ** L + L * (2 * eps) ** L * kf / (1 - kf), (2 * eps) ** L * (1 + L / 4)


GRID = [  # (label, rho1, rho2)
    ("q=4/5 exactly, equal", 0.8 ** (1 / 3), 0.8 ** (1 / 3)),
    ("q=4/5, rho1=0.90", 0.90, 0.8 / 0.81),
    ("q=4/5, rho1=0.99", 0.99, 0.8 / 0.9801),
    ("q=4/5, rho2=0.9999", math.sqrt(0.8 / 0.9999), 0.9999),
    ("q=0.81 (just inside)", 0.81 ** (1 / 3), 0.81 ** (1 / 3)),
    ("q=0.90", 0.9 ** (1 / 3), 0.9 ** (1 / 3)),
    ("rho=0.9655 (eps~0.1)", 0.9655, 0.9655),
    ("q=0.99", 0.99 ** (1 / 3), 0.99 ** (1 / 3)),
    ("q=0.79 (just outside)", 0.79 ** (1 / 3), 0.79 ** (1 / 3)),
    ("q=0.75 (outside)", 0.75 ** (1 / 3), 0.75 ** (1 / 3)),
    ("q=0.60 (outside)", 0.60 ** (1 / 3), 0.60 ** (1 / 3)),
    ("rho=0.80 (outside)", 0.80, 0.80),
    ("rho=0.70 (outside)", 0.70, 0.70),
    ("gump (0.44,0.42)", 0.44, 0.42),
]


def cmd_thm(LMAX=10, row=False):
    viol_in = viol_out = 0; rows = 0
    name = "row R_L over shared coins (Theorem 2)" if row else "line Lambda_L (Theorem 1)"
    print(f"# {name}: exact ln tau (quasi-stationary) against the two bounds;  hyp = hypothesis of the theorem holds")
    print(f"# {'case':24s} {'rho1':>8s} {'rho2':>8s} {'epsU':>7s} hyp  L   lower      ln tau     upper    ln E_full T  verdict")
    for label, r1, r2 in GRID:
        q = r1 * r1 * r2; eps = 1 - q; beta = (1 - r1) ** 2 * (1 - r2)
        epsU = math.sqrt(1 - 2 * q + r1 ** 3 * r2 ** 2) if row else eps
        hyp = epsU <= 0.2 * (1 + 1e-12)
        for L in range(4 if row else 3, LMAX + 1, 2 if row else 1):
            M = kernel_row_shared(L, r1, r2) if row else kernel_product(L, alive_by_s_line(r1, r2))
            assert abs(M.sum(1) - 1).max() < 1e-12
            mu, oml, it = qsd(M)
            lntau = -math.log(oml)
            lnEfull = ln_E_full(M, mu, oml)
            lo, up = thm1_bounds(L, epsU, q, beta)
            ok = (lo <= lntau <= up)
            if hyp and not ok: viol_in += 1
            if (not hyp) and not ok: viol_out += 1
            rows += 1
            print(f"  {label:24s} {r1:8.5f} {r2:8.5f} {epsU:7.4f} {'yes' if hyp else 'no '} {L:2d} {lo:9.3f} {lntau:10.3f} {up:9.3f} {lnEfull:10.3f}"
                  f"   {'ok' if ok else ('VIOLATED' if hyp else 'fails (outside hypothesis)')}")
    print(f"# {rows} rows; violations inside the hypothesis: {viol_in}; rows outside the hypothesis where the "
          f"inequalities fail as formulas: {viol_out}")
    return viol_in


def cmd_full(LMAX=10):
    print("# from the full line: max_t P_full(T=t) against delta_1 (Corollary 3) and (2eps)^L(1+L/4);"
          " E_full T against 1/(8 delta_1)")
    print("# chain   eps      L   max_t P_full(T=t)  at t   delta_1(cor.3)   (2e)^L(1+L/4)   ratio max/delta_1   ln E_full T  >= ln 1/(8 d1)")
    worst = 0.0; bad = 0
    for chain in ("perc", "line"):
        for eps in (0.2, 0.15, 0.1, 0.05, 0.02):
            for L in range(3, LMAX + 1):
                if chain == "perc":
                    M = kernel_product(L, alive_by_s_perc(eps))
                else:
                    r = (1 - eps) ** (1 / 3)
                    M = kernel_product(L, alive_by_s_line(r, r))
                p = pfull_T(M, 80)
                mx = max(p); tt = p.index(mx) + 1
                d1, d1w = delta1_cor3(L, eps)
                mu, oml, it = qsd(M)
                lnE = ln_E_full(M, mu, oml)
                ok = mx <= d1 and lnE >= -math.log(8 * d1)
                bad += (not ok); worst = max(worst, mx / d1)
                print(f"  {chain}  {eps:5.3f}  {L:2d}   {mx:14.6e}  {tt:3d}   {d1:13.6e}   {d1w:13.6e}   {mx / d1:8.4f}"
                      f"          {lnE:9.3f}    {-math.log(8 * d1):8.3f}   {'ok' if ok else 'VIOLATED'}")
    print(f"# violations: {bad}; largest ratio max_t P_full(T=t) / delta_1 = {worst:.4f}")
    return bad


def cmd_prec():
    """The float computation of 1 - lambda against 60-digit decimals, to show the float figures are not noise."""
    from decimal import Decimal as Dc, getcontext
    getcontext().prec = 60
    print("# L  rho      ln tau (float)        ln tau (60-digit decimal)   difference")
    for L in (3, 4, 5, 6):
        for rho in ("0.9283", "0.9655", "0.7"):
            r = Dc(rho)
            a = alive_by_s_line(r, r)
            n = 1 << L
            s, _ = svec(L)
            rowsM = []
            for x in range(n):
                v = [Dc(1)]
                for j in range(L):
                    aj = a[int(s[x, j])]
                    v = [w * (1 - aj) for w in v] + [w * aj for w in v]
                rowsM.append(v)
            mu = [Dc(1) / (n - 1)] * (n - 1)
            for it in range(4000):
                nu = [sum(mu[x - 1] * rowsM[x][y] for x in range(1, n)) for y in range(1, n)]
                tot = sum(nu); nu = [w / tot for w in nu]
                d = max(abs(u - w) / u for u, w in zip(nu, mu))
                mu = nu
                if d < Dc(10) ** -45: break
            oml = sum(mu[x - 1] * rowsM[x][0] for x in range(1, n))
            lt_dec = float(-(oml.ln()))
            M = kernel_product(L, alive_by_s_line(float(rho), float(rho)))
            _, omlf, _ = qsd(M)
            print(f"  {L}  {rho:7s}  {-math.log(omlf):.12f}   {lt_dec:.12f}   {abs(-math.log(omlf) - lt_dec):.2e}   ({it + 1} decimal iterations)")


def cmd_rational():
    """P_full(T = t) in exact rationals against delta_1 of Corollary 3 (exact)."""
    print("# eps   L  chain   max_t P_full(T=t) (exact rational, t <= 14)  at t   delta_1 (exact)   ratio")
    bad = 0
    for eps in (Fr(1, 5), Fr(1, 10)):
        for L in (3, 4, 5, 6):
            n = 1 << L
            s, _ = svec(L)
            for chain in ("perc", "line"):
                if chain == "perc":
                    a = alive_by_s_perc(eps)
                else:                                                  # a rational coin law with rho1^2 rho2 = 1 - eps exactly
                    r1 = Fr(9, 10) if eps == Fr(1, 5) else Fr(19, 20)
                    r2 = (1 - eps) / (r1 * r1)
                    assert 0 < r2 < 1 and r1 * r1 * r2 == 1 - eps
                    a = alive_by_s_line(r1, r2)
                rowsM = []
                for x in range(n):
                    v = [Fr(1)]
                    for j in range(L):
                        aj = a[int(s[x, j])]
                        v = [w * (1 - aj) for w in v] + [w * aj for w in v]
                    rowsM.append(v)
                v = [Fr(0)] * n; v[n - 1] = Fr(1)
                best = (Fr(0), 0)
                for t in range(1, 15):
                    pt = sum(v[x] * rowsM[x][0] for x in range(1, n))
                    best = max(best, (pt, t))
                    v = [Fr(0)] + [sum(v[x] * rowsM[x][y] for x in range(1, n)) for y in range(1, n)]
                kf = 5 * eps * eps
                d1 = eps ** L + L * (2 * eps) ** L * kf / (1 - kf)
                ok = best[0] <= d1; bad += (not ok)
                print(f"  {str(eps):5s} {L}  {chain}   {float(best[0]):.9e}   {best[1]:2d}   {float(d1):.9e}   {float(best[0] / d1):.4f}   {'ok' if ok else 'VIOLATED'}")
    print(f"# violations: {bad}")
    return bad


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "thm": sys.exit(1 if cmd_thm(int(a[1]) if len(a) > 1 else 10) else 0)
    elif a[0] == "row": sys.exit(1 if cmd_thm(int(a[1]) if len(a) > 1 else 10, row=True) else 0)
    elif a[0] == "full": sys.exit(1 if cmd_full(int(a[1]) if len(a) > 1 else 10) else 0)
    elif a[0] == "prec": cmd_prec()
    elif a[0] == "rational": sys.exit(1 if cmd_rational() else 0)


def cmd_scan(n=3000, seed=7):
    """Random (rho1, rho2) with rho1^2 rho2 >= 4/5 (and the edge = 4/5 exactly for half of them), L = 3..8:
    smallest slack of each inequality of Theorem 1."""
    rng = np.random.default_rng(seed)
    best_lo = (1e9,); best_up = (1e9,); viol = 0; rows = 0
    for i in range(n):
        if i % 2 == 0:                                                 # on the edge q = 4/5
            r1 = rng.uniform(math.sqrt(0.8) + 1e-6, 1 - 1e-6); r2 = 0.8 / (r1 * r1)
        else:                                                          # inside
            while True:
                r1, r2 = rng.uniform(0.8, 1 - 1e-7, 2)
                if r1 * r1 * r2 >= 0.8: break
        q = r1 * r1 * r2; eps = 1 - q; beta = (1 - r1) ** 2 * (1 - r2)
        for L in range(3, 9):
            M = kernel_product(L, alive_by_s_line(r1, r2))
            mu, oml, it = qsd(M)
            lt = -math.log(oml)
            lo, up = thm1_bounds(L, eps, q, beta)
            rows += 1
            if not (lo <= lt <= up): viol += 1; print("VIOLATED", L, r1, r2, lo, lt, up)
            best_lo = min(best_lo, (lt - lo, L, r1, r2, lo, lt, up))
            best_up = min(best_up, ((up - lt) / up, L, r1, r2, lo, lt, up))
    print(f"# scan: {rows} (rho1, rho2, L) points inside or on the edge of the hypothesis, L = 3..8; violations: {viol}")
    print("# smallest ln tau - lower: %.3f at L=%d rho=(%.6f, %.6f): %.3f <= %.3f <= %.3f" % best_lo)
    print("# smallest (upper - ln tau)/upper: %.4f at L=%d rho=(%.6f, %.6f): %.3f <= %.3f <= %.3f" % best_up)
    return viol


if __name__ == "__main__" and sys.argv[1] == "scan":
    sys.exit(1 if cmd_scan() else 0)


def kernel_pair_perc(L, e2):
    """The extreme case of the 'dependent sites' remark (section 3 of the text): the two sites of a pair (m-1, m),
    m even, are closed TOGETHER with probability e2 = eps~^2 and open together otherwise; a cell is alive next iff
    its site is open and its closed neighbourhood has a live cell.  P(all of S closed) <= eps~^|S| holds."""
    assert L % 2 == 0
    s, _ = svec(L)
    M = np.ones((1 << L, 1)); cols = np.zeros(1, np.int64)
    for m in range(0, L, 2):
        i1, i2 = (m - 1) % L, m
        a1 = (s[:, i1] >= 1).astype(float); a2 = (s[:, i2] >= 1).astype(float)
        blocks = []; newcols = []
        for v1 in (0, 1):
            for v2 in (0, 1):
                closed = e2 * (1.0 if (v1 == 0 and v2 == 0) else 0.0)
                opened = (1 - e2) * (a1 if v1 else 1 - a1) * (a2 if v2 else 1 - a2)
                blocks.append(M * (closed + opened)[:, None]); newcols.append(cols + (v1 << i1) + (v2 << i2))
        M = np.concatenate(blocks, axis=1); cols = np.concatenate(newcols)
    return M[:, np.argsort(cols)]


def cmd_pperc():
    print("# pair-closed percolation chain (extreme case of the dependent-sites remark used by Theorem 2 and Corollary 7)")
    print("# eps~    L   max_t P_full(T=t)  at t   delta_1(eps~) (Cor. 3)   ratio   ln E_full T >= ln 1/(8 delta_1)")
    bad = 0
    for et in (0.2, 0.1, 0.05, 0.02):
        for L in range(4, 13, 2):
            M = kernel_pair_perc(L, et * et)
            assert abs(M.sum(1) - 1).max() < 1e-12
            p = pfull_T(M, 80); mx = max(p); tt = p.index(mx) + 1
            d1, _ = delta1_cor3(L, et)
            mu, oml, it = qsd(M); lnE = ln_E_full(M, mu, oml)
            ok = mx <= d1 and lnE >= -math.log(8 * d1); bad += (not ok)
            print(f"  {et:5.3f}  {L:2d}   {mx:.6e}   {tt:2d}   {d1:.6e}   {mx / d1:.4f}   {lnE:8.3f} >= {-math.log(8 * d1):7.3f}   {'ok' if ok else 'VIOLATED'}")
    print(f"# violations: {bad}")
    return bad


if __name__ == "__main__" and sys.argv[1] == "pperc":
    sys.exit(1 if cmd_pperc() else 0)
