#!/usr/bin/env python3
"""ref-b2: exact kernels of the line / row chains (written from the closed form, not from b2free's code), and the
bounds of b2free PROOF.md Theorems 1, 1', 2 and Proposition 2 against them.

Chains (state x in {0,1}^L on a ring; s_j = x[j-1] + x[j] + x[j+1]):
  line  r1 r2      x'_j = 1 iff s_j + b_j >= 4, b_j ~ Bin(2, r1) + Bin(1, r2) independent        (Theorem 1)
  perc  eps        x'_j = 1 iff s_j >= 1 and site open (prob 1 - eps), independent               (remark 'generality')
  row   r1 r2      as line, but cells (m-1, m), m even, share one depth-1 coin                       (Theorem 2)
  pperc e2         'pair percolation': pairs (m-1, m), m even, closed together with prob e2 (= eps~^2), one coin
                   per pair; x'_j = 1 iff s_j >= 1 and the pair is open                              (remark 'dependent sites')

  exact.py pt KIND args... L tmax            P_full(T = t), t <= tmax: max over t against (2 eps)^L (1 + L/4),
                                             against delta_1 of the certificate (1/(2eps), 5), and against
                                             Lemma 3's exact right-hand side (gen.rhs_poly)
  exact.py tau KIND args... Lmin Lmax        ln tau = -ln(1 - lambda) of the quasi-stationary law (power iteration,
                                             1 - lambda = mu . kill), against Theorem 1/2's bounds
  exact.py ptq KIND args... L tmax           P_full(T = t) in exact rationals (Fractions), L <= 7
"""
import sys, math
from fractions import Fraction as Fr
import numpy as np
import gen


def bdist(r1, r2):
    """law of b = Bin(2, r1) + Bin(1, r2) as [P(b=0..3)] (works for floats and Fractions)"""
    p = [(1 - r1) ** 2 * (1 - r2),
         2 * r1 * (1 - r1) * (1 - r2) + (1 - r1) ** 2 * r2,
         r1 ** 2 * (1 - r2) + 2 * r1 * (1 - r1) * r2,
         r1 ** 2 * r2]
    return p


def site_table(kind, args):
    """A[s] = P(alive next | s) for s = 0..3"""
    if kind == 'line':
        p = bdist(*args)
        return [0 * p[0], p[3], p[2] + p[3], p[1] + p[2] + p[3]]
    if kind == 'perc':
        e = args[0]
        return [0 * e, 1 - e, 1 - e, 1 - e]
    raise ValueError


def pair_table(kind, args):
    """J[sa][sb][ya][yb] for a pair sharing coins"""
    one = args[0] ** 0
    J = [[[[0 * one for _ in range(2)] for _ in range(2)] for _ in range(4)] for _ in range(4)]
    if kind == 'row':
        r1, r2 = args
        # coins: shared c (r1); a: u1 (r1), v1 (r2); b: u2 (r1), v2 (r2)
        for c in (0, 1):
            for u1 in (0, 1):
                for v1 in (0, 1):
                    for u2 in (0, 1):
                        for v2 in (0, 1):
                            w = ((r1 if c else 1 - r1) * (r1 if u1 else 1 - r1) * (r2 if v1 else 1 - r2)
                                 * (r1 if u2 else 1 - r1) * (r2 if v2 else 1 - r2))
                            ba, bb = c + u1 + v1, c + u2 + v2
                            for sa in range(4):
                                for sb in range(4):
                                    J[sa][sb][int(sa + ba >= 4)][int(sb + bb >= 4)] += w
        return J
    if kind == 'pperc':
        e2 = args[0]
        for sa in range(4):
            for sb in range(4):
                J[sa][sb][0][0] += e2
                J[sa][sb][int(sa >= 1)][int(sb >= 1)] += 1 - e2
        return J
    raise ValueError


def pairs_of(L):
    # (m-1, m) for m even: (L-1, 0), (1, 2), (3, 4), ...
    return [((m - 1) % L, m) for m in range(0, L, 2)]


def svec(L):
    N = 1 << L
    xs = np.arange(N)
    bits = (xs[:, None] >> np.arange(L)[None, :]) & 1
    s = bits + np.roll(bits, 1, axis=1) + np.roll(bits, -1, axis=1)
    return bits, s


def kernel(kind, args, L):
    N = 1 << L
    bits, s = svec(L)
    K = np.ones((N, N))
    if kind in ('line', 'perc'):
        A = np.array([float(a) for a in site_table(kind, args)])
        for j in range(L):
            a = A[s[:, j]][:, None]
            yb = bits[:, j][None, :]
            K *= np.where(yb == 1, a, 1 - a)
    else:
        J = pair_table(kind, args)
        Jn = np.array([[[[float(J[sa][sb][ya][yb]) for yb in range(2)] for ya in range(2)]
                        for sb in range(4)] for sa in range(4)])
        for (ja, jb) in pairs_of(L):
            K *= Jn[s[:, ja][:, None], s[:, jb][:, None], bits[:, ja][None, :], bits[:, jb][None, :]]
    return K


def kernel_q(kind, args, L):
    """exact rational kernel as dict-of-lists (small L)"""
    N = 1 << L
    bits = [[(x >> j) & 1 for j in range(L)] for x in range(N)]
    K = [[None] * N for _ in range(N)]
    if kind in ('line', 'perc'):
        A = site_table(kind, args)
    else:
        J = pair_table(kind, args)
    for x in range(N):
        b = bits[x]
        s = [b[j - 1] + b[j] + b[(j + 1) % L] for j in range(L)]
        for y in range(N):
            c = bits[y]
            if kind in ('line', 'perc'):
                w = Fr(1)
                for j in range(L):
                    w *= A[s[j]] if c[j] else 1 - A[s[j]]
            else:
                w = Fr(1)
                for (ja, jb) in pairs_of(L):
                    w *= J[s[ja]][s[jb]][c[ja]][c[jb]]
            K[x][y] = w
    return K


def eps_of(kind, args):
    """(eps used by the bound, q for Lemma 5(b), beta for the upper bound)"""
    if kind == 'line':
        r1, r2 = args
        q = r1 * r1 * r2
        return 1 - q, q, (1 - r1) ** 2 * (1 - r2)
    if kind == 'perc':
        return args[0], 1 - args[0], args[0]
    if kind == 'row':
        r1, r2 = args
        q = r1 * r1 * r2
        et = (1 - 2 * q + r1 ** 3 * r2 ** 2)
        if isinstance(et, Fr):
            n, d = math.isqrt(et.numerator), math.isqrt(et.denominator)
            assert n * n == et.numerator and d * d == et.denominator, 'eps~^2 not a rational square'
            return Fr(n, d), q, (1 - r1) ** 2 * (1 - r2)
        return math.sqrt(et), q, (1 - r1) ** 2 * (1 - r2)
    if kind == 'pperc':
        e2 = args[0]
        if isinstance(e2, Fr):
            return Fr(math.isqrt(e2.numerator), math.isqrt(e2.denominator)), 1 - e2, e2
        return math.sqrt(e2), 1 - e2, e2


def bounds_pt(eps, L):
    """(2 eps)^L (1 + L/4) and delta_1 of the certificate z = 1/(2eps), f = 5 (needs eps <= 1/5)"""
    simple = (2 * eps) ** L * (1 + L / 4)
    z = 1 / (2 * eps); u = eps * z; kap = u ** 3 / (z * z * (1 - u)); f = 5
    d1 = eps ** L + L * z ** (-L) * kap * f / (1 - kap * f)
    return simple, d1


def cmd_pt(kind, args, L, tmax):
    K = kernel(kind, args, L)
    N = 1 << L
    v = np.zeros(N); v[N - 1] = 1.0
    best, tbest, pts = 0.0, 0, []
    for t in range(1, tmax + 1):
        w = v @ K
        pt = w[0]
        pts.append(pt)
        if pt > best:
            best, tbest = pt, t
        w[0] = 0.0
        v = w
    eps = eps_of(kind, args)[0]
    simple, d1 = bounds_pt(eps, L)
    rhs = gen.rhs_num(L, tbest, float(eps))[-1]
    tail_dec = pts[-1] < best
    print(f'{kind} {args} L={L}: max_t P(T=t) = {best:.6e} at t={tbest} (t<={tmax}; P(T={tmax})={pts[-1]:.3e}, '
          f'{"below max" if tail_dec else "NOT below max"}); eps={eps:.6f}; ratio to (2eps)^L(1+L/4) = '
          f'{best / simple:.4f}; to delta_1 = {best / d1:.4f}; to Lemma-3 RHS at t* = {best / rhs:.4f}')
    return best / simple, best / d1


def lemma3_all_t(kind, args, L, tmax):
    """ratio P(T = t)/RHS_t(eps) for every t <= tmax (the sharpest form of the union bound)"""
    K = kernel(kind, args, L)
    N = 1 << L
    v = np.zeros(N); v[N - 1] = 1.0
    eps = eps_of(kind, args)[0]
    RH = gen.rhs_num(L, tmax, float(eps))
    worst = (0, 0)
    for t in range(1, tmax + 1):
        w = v @ K
        r = w[0] / RH[t - 1]
        if t >= 2 and r > worst[0]:
            worst = (r, t)
        w[0] = 0.0
        v = w
    print(f'{kind} {args} L={L}: max over 2<=t<={tmax} of P(T=t)/RHS_t(Lemma 3) (t=1: ratio 1 for perc, P=eps^L=RHS) = {worst[0]:.4f} at t={worst[1]}')
    return worst[0]


def qsd(kind, args, L, iters=20000, rtol=1e-13):
    """power iteration from the full state; stops when the killing rate mu.kill has changed by < rtol (relative)
    over 50 consecutive iterations (a criterion on the L1 change of mu does NOT control the tiny components that
    dominate mu.kill at high density)."""
    K = kernel(kind, args, L)
    kill = K[1:, 0].copy()
    Q = K[1:, 1:]
    mu = np.zeros(Q.shape[0]); mu[-1] = 1.0
    hist = []
    for it in range(iters):
        nu = mu @ Q
        nu /= nu.sum()
        mu = nu
        hist.append(float(mu @ kill))
        if it > 60 and all(abs(hist[-1] - h) <= rtol * hist[-1] for h in hist[-50:]):
            break
    return -math.log(hist[-1]), it


def cmd_tau(kind, args, Lmin, Lmax):
    eps, q, beta = eps_of(kind, args)
    for L in range(Lmin, Lmax + 1):
        if kind in ('row', 'pperc') and L % 2:
            continue
        lt, it = qsd(kind, args, L)
        up = L * math.log(1 / beta)
        lo = None
        if eps <= 0.2:
            lo = L * math.log(1 / (2 * eps)) - math.log(1 + L / 4) - math.log(4 * math.log(2) + 2 * L * L * math.log(1 / q))
        los = f'{lo:9.3f}' if lo is not None else '      n/a'
        flag = '' if (lo is None or lo <= lt) and lt <= up else '  VIOLATION'
        print(f'{kind} {args} L={L:2d}: lower {los} <= ln tau {lt:9.4f} <= upper {up:9.3f}  (ln tau / upper = '
              f'{lt / up:.4f}; power iterations {it}){flag}')


def cmd_ptq(kind, args, L, tmax):
    K = kernel_q(kind, args, L)
    N = 1 << L
    v = [Fr(0)] * N; v[N - 1] = Fr(1)
    eps = eps_of(kind, args)[0]
    best, tb = Fr(0), 0
    for t in range(1, tmax + 1):
        w = [sum(v[x] * K[x][y] for x in range(N) if v[x]) for y in range(N)]
        if w[0] > best:
            best, tb = w[0], t
        w[0] = Fr(0)
        v = w
    simple = (2 * eps) ** L * (1 + Fr(L, 4))
    rhs = gen.rhs_num(L, tb, eps)[-1]
    print(f'{kind} {args} L={L} [exact]: max_t<={tmax} P(T=t) = {float(best):.10e} at t={tb}; '
          f'(2eps)^L(1+L/4) = {float(simple):.6e}; ratio {float(best / simple):.6f}; Lemma-3 RHS ratio '
          f'{float(best / rhs):.6f}; bound holds exactly: {best <= simple}')


def parse(argv):
    kind = argv[0]
    na = 2 if kind in ('line', 'row') else 1
    args = tuple(Fr(a) if '/' in a else float(a) for a in argv[1:1 + na])
    return kind, args, argv[1 + na:]


if __name__ == '__main__':
    cmd = sys.argv[1]
    kind, args, rest = parse(sys.argv[2:])
    if cmd == 'pt':
        cmd_pt(kind, tuple(float(a) for a in args), int(rest[0]), int(rest[1]))
    elif cmd == 'l3':
        lemma3_all_t(kind, tuple(float(a) for a in args), int(rest[0]), int(rest[1]))
    elif cmd == 'tau':
        cmd_tau(kind, tuple(float(a) for a in args), int(rest[0]), int(rest[1]))
    elif cmd == 'ptq':
        cmd_ptq(kind, tuple(Fr(a) for a in args), int(rest[0]), int(rest[1]))
