#!/usr/bin/env python3
"""fw.py (research/blast/price): the population chain of a hull face, its Cramer scaling in the area, and the price.

    python3 research/blast/price/fw.py tab   R [R ...]      living state, dips, tangent ingredients, falls (from pk output)
    python3 research/blast/price/fw.py path  R [R ...]      cheapest death path of the population chain and its step costs
    python3 research/blast/price/fw.py scale R1 A2 [A2 ...]  lifetime at A2 cells from the kernel measured at radius R1
    python3 research/blast/price/fw.py gauss R1 A2 [...]     the same from the two functions m(x), v(x) only (Gaussian steps)

Files read: research/scratch/blast/price/pk_R{R}.txt, h4_R{R}.bin (or h3_R{R}.bin) written by pk.c (run_hull.sh).
PREFIX in the environment (default "") selects other rows: pk_{PREFIX}R..., h4_{PREFIX}R... (wrapped faces: PREFIX=w).

The chain.  H2[p][p'] = counts of (population at t, population at t+1) of one face in the running hull;
K_A(p'|p) = H2[p][p'] / sum_p' H2[p][p'].  In a quasi-stationary run the law pi of p among living faces is a left
eigenvector of K_A restricted to p, p' >= 1 with eigenvalue 1 - 1/tau EXACTLY (the survivors of pi are pi again), so
the population chain has the face's lifetime at its own size by construction: there is no closure test at one size.
What can fail is the scaling in A.

The scaling (the formula under test).  If the population after one generation is a sum over the face of weakly
dependent local terms, K_A(x'A | xA) = exp(-A I(x'|x) + o(A)) with one function I for every A.  Then
    K_A2(p2'|p2)  is proportional to  K_A1(p2' A1/A2 | p2 A1/A2) ^ (A2/A1)           (normalised over p2'),
ln K_A1 being interpolated bilinearly between integers (rows below 1 extrapolated from rows 1 and 2), and
    ln tau(A2) = -ln( sum_p pi2(p) K_A2(0|p) ),   pi2 the quasi-stationary law of K_A2  (power iteration),
    c = lim ln tau / A = V = min over paths x0 (living), x1, ..., xn = 0 of sum_i I(x_{i+1}|x_i).
Second order (mode scale2): the same with K(p''|p,p') from H3, shrunk towards K(p''|p') with weight KAPPA = 5.
Empty bins: every row gets DELTA = 0.5 counts spread as a discrete Gaussian of the row's own mean and variance.
"""
import math, os, sys
import numpy as np

S = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'scratch', 'blast', 'price')
PRE = os.environ.get('PREFIX', '')
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
DELTA, KAPPA = 0.5, 5.0
AOF = {5: 18, 7: 30, 9: 45, 11: 63, 13: 84, 15: 108, 17: 135}


def load(R):
    pre = PRE
    if isinstance(R, str) and not R.isdigit(): pre, R = R[0], R[1:]          # "w63": wrapped face of 63 cells
    ft = os.path.join(S, f'pk_{pre}R{R}.txt')
    if not os.path.exists(ft): ft = os.path.join(DATA, f'pk_{pre}R{R}.txt')
    txt = open(ft).read().split('\n')
    t = txt[0].split(); kv = {t[i]: t[i + 1] for i in range(1, len(t) - 1, 2) if t[i + 1] != '+-'}
    A = int(kv['A']); A1 = A + 1
    nk = {}
    for l in txt:
        if l.startswith('NK'):
            nk = {int(s.split(':')[0]): float(s.split(':')[1]) for s in l.split()[1:]}
    f4 = os.path.join(S, f'h4_{pre}R{R}.bin'); f3 = os.path.join(S, f'h3_{pre}R{R}.bin')
    H4 = None
    if os.path.exists(f4):
        H4 = np.fromfile(f4, np.uint32).reshape(A1, A1, A1, A1); H3 = H4.sum(0, dtype=np.float64); H2 = H3.sum(0)
    elif os.path.exists(f3):
        H3 = np.fromfile(f3, np.uint32).reshape(A1, A1, A1).astype(np.float64); H2 = H3.sum(0)
    else:                                   # only the pair histogram kept in the repository (data/H2_*.txt)
        H3 = None; H2 = np.loadtxt(os.path.join(DATA, f'H2_{pre}R{R}.txt'))
    return dict(R=R, A=A, kv=kv, nk=nk, H4=H4, H3=H3, H2=H2, E=float(kv['exposure_facegens']), deaths=float(kv['deaths']), lamA=int(kv['lamA']))


def gfill(mean, var, A):
    p = np.arange(A + 1); g = np.exp(-(p - mean) ** 2 / (2 * max(var, 0.25))); return g / g.sum()


def kernel1(H2):
    """K[p][p'] with the Gaussian fill; rows never visited get the fill only (mean and variance of the nearest visited row)."""
    A = H2.shape[0] - 1; p = np.arange(A + 1); K = np.zeros_like(H2); last = None
    rs = H2.sum(1)
    stats = []
    for i in range(A + 1):
        if rs[i] > 0: m = (H2[i] * p).sum() / rs[i]; v = (H2[i] * p * p).sum() / rs[i] - m * m; last = (m - i, v)
        stats.append(last)
    for i in range(A, -1, -1):
        if stats[i] is None: stats[i] = nxt
        nxt = stats[i]
    for i in range(1, A + 1):
        dm, v = stats[i]; K[i] = (H2[i] + DELTA * gfill(i + dm, v, A)) / (rs[i] + DELTA)
    K[0, 0] = 1.0
    return K


def qsd1(K, iters=4000):
    """Quasi-stationary law of K on p >= 1 and the death rate sum pi(p) K(0|p)."""
    A = K.shape[0] - 1; pi = np.ones(A + 1); pi[0] = 0; pi /= pi.sum()
    for _ in range(iters):
        q = pi @ K; q[0] = 0; q /= q.sum()
        if np.abs(q - pi).max() < 1e-15 * q.max(): pi = q; break
        pi = q
    return pi, float(pi @ K[:, 0])


def interp_rows(L, u):
    """ln K at fractional row u >= 0 (rows 1..A1; below 1 extrapolated from rows 1, 2)."""
    A1 = L.shape[0] - 1
    if u <= 1: return L[1] + (u - 1) * (L[2] - L[1])
    i = min(int(math.floor(u)), A1 - 1); f = u - i
    return (1 - f) * L[i] + f * L[i + 1]


def scale1(K1, A2):
    A1 = K1.shape[0] - 1; L = np.log(np.maximum(K1, 1e-300)); r = A1 / A2; K2 = np.zeros((A2 + 1, A2 + 1)); K2[0, 0] = 1
    w = np.arange(A2 + 1) * r; j = np.minimum(np.floor(w).astype(int), A1 - 1); g = w - j
    for p2 in range(1, A2 + 1):
        row = interp_rows(L, p2 * r); col = (1 - g) * row[j] + g * row[j + 1]
        col = col / r; col -= col.max(); K2[p2] = np.exp(col); K2[p2] /= K2[p2].sum()
    return K2


def kernel2(H3, K1):
    H2 = H3.sum(2)
    return (H3 + KAPPA * K1[None, :, :]) / (H2[:, :, None] + KAPPA)


def qsd2(T, iters=6000):
    A = T.shape[0] - 1; v = np.ones((A + 1, A + 1)); v[0, :] = 0; v[:, 0] = 0; v /= v.sum()
    for _ in range(iters):
        q = np.einsum('ab,abc->bc', v, T); q[:, 0] = 0; q[0, :] = 0; q /= q.sum()
        if np.abs(q - v).max() < 1e-14 * q.max(): v = q; break
        v = q
    return v, float(np.einsum('ab,ab->', v, T[:, :, 0]))


def scale2(T1, A2):
    A1 = T1.shape[0] - 1; L = np.log(np.maximum(T1, 1e-300)); r = A1 / A2; T2 = np.zeros((A2 + 1,) * 3)
    w = np.arange(A2 + 1) * r; j = np.clip(np.floor(w).astype(int), 1, A1 - 1); g = w - j     # rows/cols >= 1 (extrapolating below 1)
    j0 = np.minimum(np.floor(w).astype(int), A1 - 1); g0 = w - j0                                # last index: 0 allowed
    for a in range(1, A2 + 1):
        La = (1 - g[a]) * L[j[a]] + g[a] * L[j[a] + 1]                    # (A1+1, A1+1)
        Lab = (1 - g[:, None]) * La[j] + g[:, None] * La[j + 1]            # (A2+1, A1+1)
        Labc = (1 - g0[None, :]) * Lab[:, j0] + g0[None, :] * Lab[:, j0 + 1]
        Labc = Labc / r; Labc -= Labc.max(1, keepdims=True); X = np.exp(Labc); T2[a] = X / X.sum(1, keepdims=True)
    return T2


def minpath(K, pi, lamA, rel=False, src=None):
    """Cheapest path basin (p >= lamA, cost -ln pi) -> 0 through the first-order chain; returns (cost, path, step costs)."""
    A = K.shape[0] - 1; C = -np.log(np.maximum(K, 1e-300)); d = np.full(A + 1, np.inf); prev = np.full(A + 1, -1)
    pi = np.array(pi, float)
    if rel: C = C - C.min(1, keepdims=True); pi = pi / pi.max()      # costs relative to each row's most likely transition
    for p in range(lamA if src is None else src[0], A + 1 if src is None else src[1] + 1): d[p] = -math.log(max(pi[p], 1e-300))
    for _ in range(A + 2):
        nd = d[:, None] + C; nd[:, lamA:] = np.inf                      # after leaving the basin never return to it
        b = nd.argmin(0); m = nd.min(0); upd = m < d - 1e-12
        d = np.where(upd, m, d); prev = np.where(upd, b, prev)
        if not upd.any(): break
    path = [0]
    while prev[path[-1]] >= 0 and len(path) < A + 3: path.append(int(prev[path[-1]]))
    path = path[::-1]
    steps = [-math.log(max(pi[path[0]], 1e-300))] + [C[path[i], path[i + 1]] for i in range(len(path) - 1)]
    return float(d[0]), path, steps


def mv(H2, minrow=2000):
    """Conditional mean and variance per cell of p' given p, for rows with at least minrow counts."""
    A = H2.shape[0] - 1; p = np.arange(A + 1); rs = H2.sum(1); out = []
    for i in range(1, A + 1):
        if rs[i] < minrow: continue
        m = (H2[i] * p).sum() / rs[i]; v = (H2[i] * p * p).sum() / rs[i] - m * m
        out.append((i / A, m / A, v / A, rs[i], H2[i, 0] / rs[i]))
    return np.array(out)


def gauss_kernel(mvt, A2):
    """Kernel at A2 cells from m(x), v(x) alone: p' | p discrete Gaussian of mean A2 m(p/A2), variance A2 v(p/A2)."""
    x = mvt[:, 0]; K = np.zeros((A2 + 1, A2 + 1)); K[0, 0] = 1
    for p in range(1, A2 + 1):
        xx = p / A2
        if xx < x[0]: m = mvt[0, 1] * xx / x[0]; v = mvt[0, 2] * xx / x[0]            # branching limit: m, v proportional to x
        else: m = np.interp(xx, x, mvt[:, 1]); v = np.interp(xx, x, mvt[:, 2])
        K[p] = gfill(A2 * m, A2 * v, A2)
    return K


def cmd_tab(Rs):
    for R in Rs:
        D = load(R); A = D['A']; H2 = D['H2']; E = H2.sum(); pi = H2.sum(1) / E; p = np.arange(A + 1)
        lt = math.log(D['E'] / D['deaths']) if D['deaths'] else float('nan')
        mean = (pi * p).sum() / pi[1:].sum() if True else 0; var = (pi * p * p).sum() - mean ** 2
        print(f'== R {R} A {A}: exposure {D["E"]:.3e} face-generations, deaths {D["deaths"]:.0f}, ln tau {lt:.4f} +- {1 / math.sqrt(max(D["deaths"], 1)):.4f}; '
              f'rho {mean / A:.4f} s2 {var / A:.4f} (mean {mean:.3f} sd {math.sqrt(var):.3f})')
        K = kernel1(H2); pq, d = qsd1(K); print(f'   population chain at its own size: ln tau {-math.log(d):.4f}')
        nk = D['nk']
        if nk:
            print('   level k: -ln nu(k)   q(k)=N0/Nk   -ln q    -ln pi(k)   P(0|k)   E[p\'|k]')
            for k in sorted(nk):
                if nk[k] > 0 and (k <= 14 or k % 3 == 0):
                    rs = H2[k].sum(); e1 = (H2[k] * p).sum() / rs if rs else float('nan'); p0 = H2[k, 0] / rs if rs else float('nan')
                    print(f'   {k:3d} {-math.log(nk[k] / D["E"]):9.4f} {nk[0] / nk[k]:10.4e} {-math.log(nk[0] / nk[k]) if nk[0] else float("nan"):8.4f} {-math.log(pi[k]) if pi[k] > 0 else float("nan"):9.4f} {p0:8.4f} {e1:8.3f}')
            # tail price: slope of -ln nu(k) between k = 3 and k = round(0.2 A)
            k1, k2 = 3, max(5, int(round(0.2 * A)))
            lam = (math.log(max(nk[k2], 0.5)) - math.log(max(nk[k1], 0.5))) / (k2 - k1); rho = mean / A; s2 = var / A
            print(f'   tail price lambda (slope of ln nu between {k1} and {k2}) {lam:.4f};  tangent c = lambda rho - lambda^2 s2 / 2 = {lam * rho - lam * lam * s2 / 2:.4f};  ln tau / A = {lt / A:.4f}')
        m = mv(H2)
        print('   x=p/A   m(x)=E[p\']/A   v(x)=Var[p\']/A   rows')
        for row in m:
            if int(round(row[0] * A)) % max(1, A // 15) == 0:
                print(f'   {row[0]:.3f} {row[1]:.4f} {row[2]:.4f} {row[3]:.3g}')
        if D['H4'] is not None:
            H4 = D['H4']; lamA = D['lamA']; L1 = int(math.floor(0.305 * A + 0.5))
            F = H4[lamA:, :L1 + 1].sum(axis=(0, 1), dtype=np.float64)          # [p2][p3] after a fall p0 >= lamA, p1 <= L1
            Fp1 = H4[lamA:, :L1 + 1].sum(axis=(0, 2, 3), dtype=np.float64); Fp0 = H4[lamA:, :L1 + 1].sum(axis=(1, 2, 3), dtype=np.float64)
            n = F.sum(); pp = np.arange(A + 1); q1 = np.arange(L1 + 1); q0 = np.arange(lamA, A + 1)
            p2 = F.sum(1) / n; p3 = F.sum(0) / n
            print(f'   falls (p_t >= {lamA}, p_t+1 <= {L1}): rate {n / E:.4e} per face-generation (-ln/A {-math.log(n / E) / A:.4f}); mean p_t {(Fp0 * q0).sum() / n:.2f}, p_t+1 {(Fp1 * q1).sum() / n:.2f}, '
                  f'p_t+2 {(p2 * pp).sum():.2f} (sd {math.sqrt((p2 * pp * pp).sum() - (p2 * pp).sum() ** 2):.2f}), p_t+3 {(p3 * pp).sum():.2f} (sd {math.sqrt((p3 * pp * pp).sum() - (p3 * pp).sum() ** 2):.2f})')
            for frac in (0.25, 0.20, 0.15, 0.10, 0.05):
                l = int(math.floor(frac * A + 0.5)); a2 = p2[:l + 1].sum(); a3 = p3[:l + 1].sum()
                print(f'      P(p_t+2 <= {l:2d} = {frac:.2f} A | fall) {a2:.3e} (-ln/A {-math.log(a2) / A if a2 > 0 else float("nan"):.4f});  P(p_t+3 <= {l:2d} | fall) {a3:.3e} (-ln/A {-math.log(a3) / A if a3 > 0 else float("nan"):.4f})')


def cmd_path(Rs):
    for R in Rs:
        D = load(R); A = D['A']; K = kernel1(D['H2']); pi, d = qsd1(K)
        c0, path0, steps0 = minpath(K, pi, D['lamA'])
        print(f'== R {R} A {A}: ln tau {-math.log(d):.4f} = {-math.log(d) / A:.4f} A; cheapest path by -ln K (as forecast 6 defined it): cost {c0:.4f} = {c0 / A:.4f} A, path ' + '-'.join(str(x) for x in path0))
        c, path, steps = minpath(K, pi, D['lamA'], True)
        print(f'   cheapest path by cost relative to each row\'s mode (the large-deviation cost): {c:.4f} = {c / A:.4f} A')
        print('   path (population): ' + ' -> '.join(str(x) for x in path))
        print('   path (density):    ' + ' -> '.join(f'{x / A:.3f}' for x in path))
        print('   step costs:        start ' + ', '.join(f'{s:.3f}' for s in steps) + '    per cell: ' + ', '.join(f'{s / A:.4f}' for s in steps))
        m = mv(D['H2'], 50); md = {int(round(r[0] * A)): r for r in m}
        zs = []
        for i in range(len(path) - 1):
            r = md.get(path[i])
            if r is not None: zs.append(f'{(path[i + 1] - r[1] * A) / math.sqrt(r[2] * A):+.2f}')
        print('   each step in standard deviations of its own row: ' + ', '.join(zs))


def cmd_scale(R1, A2s, second=False):
    D = load(R1); A1 = D['A']; K1 = kernel1(D['H2']); pi, d = qsd1(K1)
    print(f'== from R {R1} (A {A1}), measured ln tau {math.log(D["E"] / D["deaths"]):.4f}, chain {-math.log(d):.4f}')
    T1 = kernel2(D['H3'], K1) if second else None
    if second: v, d2 = qsd2(T1); print(f'   second-order chain at its own size (shrunk, KAPPA {KAPPA}): {-math.log(d2):.4f}')
    for A2 in A2s:
        K2 = scale1(K1, A2); pi2, dd = qsd1(K2)
        lamA2 = int(math.floor(0.496 * A2 + 0.5)); c, path, steps = minpath(K2, pi2, lamA2)
        s = f'   A2 {A2:4d}: first order ln tau {-math.log(dd):8.4f} ({-math.log(dd) / A2:.4f} A2); proportional rule {math.log(D["E"] / D["deaths"]) * A2 / A1:8.4f}; cheapest path {c / A2:.4f} A2 [{"-".join(str(x) for x in path)}]'
        if second:
            T2 = scale2(T1, A2); v2, d3 = qsd2(T2); s += f'; second order ln tau {-math.log(d3):8.4f}'
        print(s, flush=True)


def cmd_gauss(R1, A2s):
    D = load(R1); A1 = D['A']; m = mv(D['H2'], 2000)
    print(f'== Gaussian steps from m(x), v(x) of R {R1} (A {A1}), rows x in [{m[0, 0]:.3f}, {m[-1, 0]:.3f}]')
    for A2 in A2s:
        K = gauss_kernel(m, A2); pi, d = qsd1(K)
        print(f'   A2 {A2:4d}: ln tau {-math.log(d):8.4f} ({-math.log(d) / A2:.4f} A2)')


def mvfun(mvt):
    x = mvt[:, 0]
    def m(xx): xx = np.asarray(xx, float); return np.where(xx < x[0], mvt[0, 1] * xx / x[0], np.interp(xx, x, mvt[:, 1]))
    def v(xx): xx = np.asarray(xx, float); return np.where(xx < x[0], mvt[0, 2] * xx / x[0], np.interp(xx, x, mvt[:, 2]))
    return m, v


def quasi(mvt, N=1500):
    """The two prices of the Gaussian density map x' = m(x) + sqrt(v(x)/A) xi:
    F1 = integral_0^x* 2 (m(x) - x) / v(x) dx  (diffusion form; x* = the fixed point of m);
    F2 = min over x0 = x*, x1, ..., xn = 0 of sum (x_{i+1} - m(x_i))^2 / (2 v(x_i))  (discrete time, Bellman-Ford on N points).
    Also lam0 = 2 (g - 1) / w at the lowest rows, the branching price per live cell."""
    m, v = mvfun(mvt); xs = np.linspace(0, 1, N + 1)[1:]; mm = m(xs); vv = np.maximum(v(xs), 1e-9)
    dr = mm - xs; pos = np.where((dr[:-1] > 0) & (dr[1:] <= 0))[0]; istar = int(pos[-1]) if len(pos) else int(np.argmax(dr <= 0))
    lam = 2 * dr / vv; F1 = float(np.sum(np.clip(lam[:istar + 1], None, None)) / N)
    # Bellman-Ford towards 0: d[j] = cheapest cost from xstar to xs[j]; target x = 0 (node -1)
    xa = np.concatenate([[0.0], xs]); d = np.full(N + 1, np.inf); d[istar + 1] = 0.0
    C = (xa[None, :] - mm[:, None]) ** 2 / (2 * vv[:, None])              # from xs[i] (row i) to xa[j]
    for _ in range(400):
        nd = (d[1:, None] + C).min(0); nd[istar + 1:] = np.minimum(nd[istar + 1:], d[istar + 1:]); upd = nd < d - 1e-13
        if not upd.any(): break
        d = np.where(upd, nd, d)
    return F1, float(d[0]), float(xs[istar]), lam, xs


def cmd_quasi(Rs):
    for R in Rs:
        D = load(R); A = D['A']; t = mv(D['H2'], 2000); F1, F2, xstar, lam, xs = quasi(t)
        lo = [r for r in t if 0.08 <= r[0] <= 0.25]
        g = np.mean([r[1] / r[0] for r in lo]); w = np.mean([r[2] / r[0] for r in lo])
        print(f'== R {R} A {A}: fixed point of m at x* = {xstar:.4f}; F1 = integral 2(m-x)/v = {F1:.4f}; F2 (discrete-time cheapest path) = {F2:.4f}; '
              f'thin face (x in 0.08..0.25): g = {g:.4f}, w = {w:.4f}, 2(g-1)/w = {2 * (g - 1) / w:.4f}; rows from x = {t[0, 0]:.3f}')
        print('   x: lambda(x) = 2(m-x)/v :  ' + '  '.join(f'{x:.2f}:{np.interp(x, xs, lam):.3f}' for x in (0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5)))


def cmd_mv(Rs):
    T = {R: mv(load(R)['H2'], 2000) for R in Rs}
    print('x      ' + '   '.join(f'm,v,g-1,w,lam (R {R})'.ljust(38) for R in Rs))
    for x in (0.03, 0.05, 0.08, 0.1, 0.125, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.75):
        s = f'{x:.3f}  '
        for R in Rs:
            t = T[R]
            if x < t[0, 0] or x > t[-1, 0]: s += ' ' * 41; continue
            m = np.interp(x, t[:, 0], t[:, 1]); v = np.interp(x, t[:, 0], t[:, 2])
            s += f'{m:.4f} {v:.4f} {m / x - 1:+.4f} {v / x:.4f} {2 * (m - x) / v:+.4f}   '
        print(s)


def theta_rows(H2, minrow=2000):
    """theta(p) = the positive root of sum_p' K(p'|p) exp(-theta (p' - p)) = 1 for rows with E[p'] > p (0 otherwise)."""
    A = H2.shape[0] - 1; pp = np.arange(A + 1); rs = H2.sum(1); out = []
    for p in range(1, A + 1):
        if rs[p] < minrow: continue
        k = H2[p] / rs[p]; d = pp - p; mean = (k * d).sum()
        if mean <= 0 or k[:p].sum() == 0: out.append((p, 0.0, mean, rs[p])); continue
        f = lambda th: (k * np.exp(-th * d)).sum() - 1.0
        lo, hi = 1e-9, 0.05
        while f(hi) < 0 and hi < 60: hi *= 2
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            if f(mid) < 0: lo = mid
            else: hi = mid
        out.append((p, 0.5 * (lo + hi), mean, rs[p]))
    return np.array(out)


def cmd_theta(Rs):
    res = {}
    for R in Rs:
        D = load(R); A = D['A']; t = theta_rows(D['H2']); K = kernel1(D['H2']); pi, d = qsd1(K); lt = -math.log(d)
        pos = t[t[:, 1] > 0]; pstar = int(pos[:, 0].max()); S0 = pos[:, 1].sum(); missing = [p for p in range(1, pstar) if p not in set(t[:, 0].astype(int))]
        m = mv(D['H2'], 2000); md = {int(round(r[0] * A)): r for r in m}
        SG = sum(2 * (md[p][1] * A - p) / (md[p][2] * A) for p in pos[:, 0].astype(int) if p in md)
        plat = np.mean([r[1] for r in t if 0.10 <= r[0] / A <= 0.25])
        print(f'== {PRE}R {R} A {A}: sum of theta over p = 1..{pstar}: {S0:.4f} = {S0 / A:.4f} A (Gaussian form sum 2(m-p)/v: {SG:.4f} = {SG / A:.4f} A); ln tau chain {lt:.4f}, protocol {math.log(D["E"] / max(D["deaths"], 0.5)):.4f}; '
              f'prefactor ln tau - sum = {lt - S0:.4f}; plateau (0.10 <= x <= 0.25) {plat:.4f}; x* = {pstar / A:.3f}; rows missing {missing}')
        res[R] = (A, t)
    print('theta by density x = p/A (interpolated):')
    print('x      ' + '  '.join(f'{str(R):<6s}' for R in Rs))
    for x in (0.02, 0.04, 0.06, 0.08, 0.10, 0.125, 0.15, 0.175, 0.2, 0.225, 0.25, 0.275, 0.3, 0.325, 0.35, 0.375, 0.4, 0.425, 0.45, 0.475, 0.5, 0.525):
        s = f'{x:.3f}  '
        for R in Rs:
            A, t = res[R]; xs = t[:, 0] / A
            s += (f'{np.interp(x, xs, t[:, 1]):.4f}  ' if xs[0] <= x <= xs[-1] else '   -    ')
        print(s)
    return res


def gauss_kernel_f(m, v, A2):
    K = np.zeros((A2 + 1, A2 + 1)); K[0, 0] = 1
    for p in range(1, A2 + 1): K[p] = gfill(A2 * float(m(p / A2)), A2 * float(v(p / A2)), A2)
    return K


def cmd_hybrid(Rb, Rts):
    """Rule H and H' of PREDICTIONS.md block 3: base face Rb (63 cells), targets Rts (their own living-state rows above x_c)."""
    Db = load(Rb); B = mv(Db['H2'], 2000); mb, vb = mvfun(B); Kb = kernel1(Db['H2']); _, db = qsd1(Kb)
    _, dg = qsd1(gauss_kernel_f(mb, vb, Db['A'])); off = -math.log(dg) + math.log(db)
    print(f'== base R {Rb} A {Db["A"]}: measured kernel ln tau {-math.log(db):.4f}, Gaussian chain {-math.log(dg):.4f}, offset {off:+.4f}')
    for Rt in Rts:
        Dt = load(Rt); A2 = Dt['A']; T = mv(Dt['H2'], 2000); mt, vt = mvfun(T); xc = T[0, 0]
        rm = (float(mt(xc)) - xc) / (float(mb(xc)) - xc); rv = float(vt(xc)) / float(vb(xc))
        mH = lambda x: mt(x) if x >= xc else mb(x); vH = lambda x: vt(x) if x >= xc else vb(x)
        mP = lambda x: mt(x) if x >= xc else x + rm * (float(mb(x)) - x); vP = lambda x: vt(x) if x >= xc else rv * float(vb(x))
        out = []
        for nm, (mm, vv) in (('H', (mH, vH)), ("H'", (mP, vP)), ('collapse', (mb, vb))):
            _, d = qsd1(gauss_kernel_f(mm, vv, A2)); out.append(f'{nm}: {-math.log(d):.4f} - offset = {-math.log(d) - off:.4f}')
        # rule H2 (written after H was scored at 84 cells): thin rows transferred at equal POPULATION p, not equal density
        pc = int(round(xc * A2)); Ab = Db['A']; K = np.zeros((A2 + 1, A2 + 1)); K[0, 0] = 1
        for p in range(1, A2 + 1):
            if p >= pc: K[p] = gfill(A2 * float(mt(p / A2)), A2 * float(vt(p / A2)), A2)
            else: K[p] = gfill(Ab * float(mb(p / Ab)), Ab * float(vb(p / Ab)), A2)
        _, d = qsd1(K); out.append(f'H2 (equal p below p_c = {pc}): {-math.log(d):.4f} - offset = {-math.log(d) - off:.4f}')
        # H3: as H2, but the thin rows are the base face's MEASURED rows (not Gaussian), again at equal p
        K3 = K.copy()
        for p in range(1, min(pc, Ab)): K3[p] = 0; K3[p, :Ab + 1] = Kb[p]; K3[p] /= K3[p].sum()
        _, d = qsd1(K3); out.append(f'H3 (measured rows below p_c): {-math.log(d):.4f}')
        # rule H4 (PREDICTIONS.md block 5): rows p <= 5 at equal population, rows 6 <= p < p_c at equal density, rows >= p_c the target's own
        K4 = np.zeros((A2 + 1, A2 + 1)); K4[0, 0] = 1
        for p in range(1, A2 + 1):
            if p >= pc: K4[p] = gfill(A2 * float(mt(p / A2)), A2 * float(vt(p / A2)), A2)
            elif p <= 5: K4[p] = gfill(Ab * float(mb(p / Ab)), Ab * float(vb(p / Ab)), A2)
            else: K4[p] = gfill(A2 * float(mb(p / A2)), A2 * float(vb(p / A2)), A2)
        _, d = qsd1(K4); out.append(f'H4: {-math.log(d):.4f} - offset = {-math.log(d) - off:.4f}')
        # rule H5 (block 6): MEASURED rows, no Gaussian: target's own rows for p >= p_c5; base rows at equal p for p <= 5;
        # base kernel scaled at equal density (scale1) for 6 <= p < p_c5.  PC in the environment overrides p_c5 (calibration).
        pc5 = int(os.environ.get('PC', pc)); Kt = kernel1(Dt['H2']); K5 = scale1(Kb, A2)
        for p in range(1, A2 + 1):
            if p >= pc5: K5[p] = Kt[p]
            elif p <= 5: K5[p] = 0; K5[p, :min(Ab, A2) + 1] = Kb[p, :min(Ab, A2) + 1]; K5[p] /= K5[p].sum()
        _, d = qsd1(K5); out.append(f'H5 (measured rows; p_c = {pc5}): {-math.log(d):.4f}')
        comp = np.vstack([B[B[:, 0] < xc], T]); F1, F2, xstar, _, _ = quasi(comp)
        out.append(f'price of the composite functions (target rows above x_c, base below at equal density): F1 {F1:.4f}, V {F2:.4f}, x* {xstar:.4f}; base alone: V {quasi(B)[1]:.4f}')
        print(f'   target R {Rt} A {A2}: x_c = {xc:.4f} (p = {xc * A2:.0f}); ratios at x_c: drift {rm:.4f}, variance {rv:.4f};  ' + ';  '.join(out), flush=True)


def cmd_save(Rs):
    """Copy what the repository keeps: the text output of pk and the pair histogram H2 (integers)."""
    os.makedirs(DATA, exist_ok=True)
    for R in Rs:
        D = load(R); name = f'R{R}' if isinstance(R, int) else f'{R[0]}R{R[1:]}'
        np.savetxt(os.path.join(DATA, f'H2_{name}.txt'), D['H2'], fmt='%d')
        src = os.path.join(S, f'pk_{name}.txt')
        if os.path.exists(src): open(os.path.join(DATA, f'pk_{name}.txt'), 'w').write(open(src).read())
        for o in (3, 4):
            ls = os.path.join(S, f'h{o}_{name}.bin.land')
            if os.path.exists(ls): open(os.path.join(DATA, f'land_{name}.txt'), 'w').write(open(ls).read())
        print('saved', name)


def cmd_ruin(Rs):
    """The kill as a ruin problem of the population chain: h(p) = P(0 before >= lamA | p) from the measured kernel
    (a linear system), and the chain's q(k) = sum_p LAND[k][p] h(p) / N[k] against the measured q(k) = N[0] / N[k]
    (LAND = where first falls to <= k land; this comparison is NOT an identity: it tests that the population alone
    carries the fate of a fallen face)."""
    for R in Rs:
        D = load(R); A = D['A']; lamA = D['lamA']; K = kernel1(D['H2']); nk = D['nk']
        Kl = K[1:lamA, 1:lamA]; h = np.linalg.solve(np.eye(lamA - 1) - Kl, K[1:lamA, 0]); h = np.concatenate([[1.0], h])
        name = f'R{R}' if isinstance(R, int) else f'{R[0]}R{R[1:]}'
        fl = [os.path.join(S, f'h4_{name}.bin.land'), os.path.join(S, f'h3_{name}.bin.land'), os.path.join(DATA, f'land_{name}.txt')]
        fl = [x for x in fl if os.path.exists(x)]
        land = [np.array(l.split(), float) for l in open(fl[0])] if fl else None
        t = {int(r[0]): r[1] for r in theta_rows(D['H2'])}
        print(f'== {name} A {A} lamA {lamA}:  k   h(k)   -ln h(k)   step   theta(k)   q(k) measured   q(k) chain   ratio')
        for k in range(1, lamA):
            if k > 16 and k % 3: continue
            qm = nk[0] / nk[k] if nk.get(k) else float('nan'); qc = float((land[k] * h[:k + 1]).sum() / land[k].sum()) if land is not None and land[k].sum() > 0 else float('nan')
            print(f'   {k:3d} {h[k]:10.3e} {-math.log(h[k]):8.4f} {math.log(h[k - 1] / h[k]):7.4f} {t.get(k, float("nan")):8.4f} {qm:12.4e} {qc:12.4e} {qc / qm:7.3f}')


def tok(x): return int(x) if x.isdigit() else x


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'tab': cmd_tab([tok(x) for x in sys.argv[2:]])
    elif mode == 'path': cmd_path([tok(x) for x in sys.argv[2:]])
    elif mode == 'scale': cmd_scale(tok(sys.argv[2]), [int(x) for x in sys.argv[3:]])
    elif mode == 'scale2': cmd_scale(tok(sys.argv[2]), [int(x) for x in sys.argv[3:]], True)
    elif mode == 'gauss': cmd_gauss(tok(sys.argv[2]), [int(x) for x in sys.argv[3:]])
    elif mode == 'theta': cmd_theta([tok(x) for x in sys.argv[2:]])
    elif mode == 'hybrid': cmd_hybrid(tok(sys.argv[2]), [tok(x) for x in sys.argv[3:]])
    elif mode == 'ruin': cmd_ruin([tok(x) for x in sys.argv[2:]])
    elif mode == 'save': cmd_save([tok(x) for x in sys.argv[2:]])
    elif mode == 'quasi': cmd_quasi([tok(x) for x in sys.argv[2:]])
    elif mode == 'mv': cmd_mv([tok(x) for x in sys.argv[2:]])


def cmd_boom(Rs):
    """Channel test on the measured population chain: forbid the over-full states (entering p >= f A removes the face
    without a death) and recompute the lifetime. ln tau(no boom) - ln tau = -ln(share of the deaths that do NOT pass
    through an over-full face on their last excursion), in the chain."""
    for R in Rs:
        D = load(R); A = D['A']; K = kernel1(D['H2']); pi, d = qsd1(K); pp = np.arange(A + 1)
        s = f'== {R} A {A}: ln tau {-math.log(d):.4f};'
        for f in (0.60, 0.65, 0.70, 0.75, 0.80):
            c = int(math.ceil(f * A)); K2 = K.copy(); K2[:, c:] = 0; K2[c:, :] = 0
            q = np.ones(A + 1); q[0] = 0; q[c:] = 0; q /= q.sum()
            for _ in range(20000):
                r = q @ K2; r[0] = 0; tot = r.sum(); r /= tot
                if np.abs(r - q).max() < 1e-15: q = r; break
                q = r
            dm = float(q @ K[:, 0]); s += f'  no p >= {c} ({f:.2f} A; living share {pi[c:].sum():.2e}): {-math.log(dm) + math.log(d):+.3f}'
        print(s)


def cmd_routes(Rs):
    """Two routes to an empty face in the measured chain, by large-deviation cost (each step relative to its row's mode,
    the start relative to the mode of the living law): FADE = start at lamA <= p < 0.6 A; BOOM = start at p >= f A."""
    for R in Rs:
        D = load(R); A = D['A']; K = kernel1(D['H2']); pi, d = qsd1(K); lamA = D['lamA']; lt = -math.log(d)
        c, path, st = minpath(K, pi, lamA, True, (lamA, int(0.6 * A) - 1))
        s = f'== {R} A {A}: ln tau {lt:.3f} ({lt / A:.4f} A); FADE {c:.3f} ({c / A:.4f} A) [{"-".join(str(x) for x in path)}]'
        for f in (0.65, 0.70, 0.75, 0.80):
            c0 = int(math.ceil(f * A)); c, path, st = minpath(K, pi, lamA, True, (c0, A))
            s += f';  BOOM >= {f:.2f} A: {c:.3f} ({c / A:.4f} A) = start {st[0]:.2f} + bust {st[1]:.2f} + rest {c - st[0] - st[1]:.2f} [{"-".join(str(x) for x in path[:3])}..]'
        print(s)


if __name__ == '__main__' and sys.argv[1] == 'boom': cmd_boom([tok(x) for x in sys.argv[2:]])
if __name__ == '__main__' and sys.argv[1] == 'routes': cmd_routes([tok(x) for x in sys.argv[2:]])


def hybrid_kernel(Rb, Rt):
    """Rule H5's kernel for the target face: its own measured rows for p >= p_c (rows with >= 2,000 counts in its
    living-state run), the base face's measured rows at equal population for p <= 5, the base kernel scaled at equal
    density for 6 <= p < p_c."""
    Db = load(Rb); Dt = load(Rt); A2 = Dt['A']; Ab = Db['A']; Kb = kernel1(Db['H2']); Kt = kernel1(Dt['H2'])
    T = mv(Dt['H2'], 2000); pc = int(os.environ.get('PC', int(round(T[0, 0] * A2)))); K5 = scale1(Kb, A2)
    for p in range(1, A2 + 1):
        if p >= pc: K5[p] = Kt[p]
        elif p <= 5: K5[p] = 0; K5[p, :min(Ab, A2) + 1] = Kb[p, :min(Ab, A2) + 1]; K5[p] /= K5[p].sum()
    return K5, Dt, pc


def cmd_hroutes(Rb, Rts):
    """Routes (as cmd_routes) on the hybrid kernel of each target; the start cost uses the target's own living law."""
    for Rt in Rts:
        K, D, pc = hybrid_kernel(Rb, Rt); A = D['A']; lamA = D['lamA']; pi5, d = qsd1(K)
        pil = D['H2'].sum(1); pil = pil / pil.sum()
        pi = np.where(np.arange(A + 1) >= pc, pil, pi5 * (pil[pc] / max(pi5[pc], 1e-300)))
        c, path, st = minpath(K, pi, lamA, True, (lamA, int(0.6 * A) - 1))
        s = f'== {Rt} A {A} (thin rows below p_c = {pc} from {Rb}): H5 ln tau {-math.log(d):.3f} ({-math.log(d) / A:.4f} A); FADE {c:.3f} ({c / A:.4f} A) [{"-".join(str(x) for x in path)}]'
        for f in (0.65, 0.70, 0.75):
            c0 = int(math.ceil(f * A)); c, path, st = minpath(K, pi, lamA, True, (c0, A))
            s += f';  BOOM >= {f:.2f} A: {c:.3f} ({c / A:.4f} A) = start {st[0]:.2f} + bust {st[1]:.2f} + rest {c - st[0] - st[1]:.2f} [{"-".join(str(x) for x in path[:3])}..]'
        t = mv(D['H2'], 2000); mm, vv = mvfun(t)
        s += f';  bust map m(0.65), m(0.70), m(0.75), m(0.80): ' + ', '.join(f'{float(mm(x)):.4f}' for x in (0.65, 0.70, 0.75, 0.80)) + f' (rows up to x = {t[-1, 0]:.3f})'
        print(s, flush=True)


if __name__ == '__main__' and sys.argv[1] == 'hroutes': cmd_hroutes(tok(sys.argv[2]), [tok(x) for x in sys.argv[3:]])
