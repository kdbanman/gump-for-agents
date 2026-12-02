#!/usr/bin/env python3
"""Outside referee's test of sections 2-3 of research/blast/b2free/PROOF.md (the genealogy of gaps, Lemma 2, the
encoding, Lemma 3, Lemma 4, Proposition 2).  Own code, written from the definitions in the text; nothing imported
from research/blast/.

  peierls.py exhaust            for small (L, t): EVERY trajectory full = X_0, X_1, ..., X_t = empty of a process
                                satisfying (D) (X_s inside the neighbourhood of X_{s-1}); the genealogy is rebuilt
                                from the definitions; asserted: (1), Lemma 2 (a)-(d), that every gap of length >= 3
                                is the parent of exactly one node, that the encoding decodes to the set S of own
                                sites and has weight eps^|S|; then, coefficient by coefficient in eps,
                                #{distinct S with |S| = k}  <=  [eps^k] (right-hand side of Lemma 3),
                                the right-hand side being computed independently by the recursion for W_d(m) with
                                integer polynomials in eps.  This is Lemma 3's injection, tested exactly.
  peierls.py chainrule          Lemma 3's right-hand side (exact, floats) against exact P_full(T = t) of the
                                percolation chain and against delta_1 of Proposition 2, L = 3..10, t = 1..40
  peierls.py cert               Lemma 4 / Theorem 1': for each eps the largest z admitting a certificate (closed
                                form), a rational certificate checked in exact arithmetic just below it, the
                                session's six quoted rates, and the smallest L from which delta_1 <= 1/4
"""
import sys, math, itertools
from fractions import Fraction as Fr
import numpy as np


# ------------------------------------------------------------------ genealogy from the definitions
def gaps_of(G, L):
    """Maximal arcs of G (a proper subset of Z_L), each a tuple of sites in ring order."""
    if not G: return []
    assert len(G) < L
    start = next(j for j in range(L) if j not in G)
    out = []; cur = []
    for d in range(1, L + 1):
        j = (start + d) % L
        if j in G: cur.append(j)
        else:
            if cur: out.append(tuple(cur))
            cur = []
    assert not cur
    return out


def erosion(G, L):
    return {j for j in G if (j - 1) % L in G and (j + 1) % L in G}


def genealogy(traj, L):
    """traj = [X_0 = full, ..., X_t = empty] as frozensets of live sites.  Returns (S, encoding, nnodes) after
    asserting (1) and Lemma 2."""
    t = len(traj) - 1
    ring = set(range(L))
    G = [ring - set(x) for x in traj]
    assert not G[0] and G[t] == ring and all(G[s] != ring for s in range(t))
    for s in range(1, t + 1):                                       # (1), first half
        assert erosion(G[s - 1], L) <= G[s]
    gaps = [gaps_of(G[s], L) if s < t else None for s in range(t + 1)]
    # every gap of length >= 3 at time s-1 has its interior inside exactly one gap of G_s (or the root)
    for s in range(2, t):
        for gp in gaps[s - 1]:
            if len(gp) >= 3:
                I = set(gp[1:-1])
                assert sum(1 for g in gaps[s] if I <= set(g)) == 1 and sum(1 for g in gaps[s] if I & set(g)) == 1
    S = set(); nn = [0]

    def node(gamma, s, is_root):
        """gamma: tuple of sites in ring order (for the root: the ring read from the chosen site).  Returns shape."""
        nn[0] += 1
        gset = set(gamma)
        Eprev = erosion(G[s - 1], L)
        parents = [gp for gp in gaps[s - 1] if len(gp) >= 3 and set(gp[1:-1]) <= gset] if s - 1 >= 1 else []
        own = [j for j in gamma if j not in Eprev]
        for j in own:                                               # (1), second half: an own site is closed,
            assert j in G[s] and any(((j + d) % L) not in G[s - 1] for d in (-1, 0, 1))   # i.e. dry with a live cell above
            assert (j, s) not in S                                  # Lemma 2 (c)
            S.add((j, s))
        inter = [set(gp[1:-1]) for gp in parents]
        assert sum(len(i) for i in inter) + len(own) == len(gamma)  # Lemma 2 (a)
        assert set(own) | set().union(*inter) == gset if inter else set(own) == gset
        if is_root and parents:                                     # read the ring from the first interior site of a parent
            a = parents[0][1]
            k = gamma.index(a)
            gamma = gamma[k:] + gamma[:k]
        # walk along gamma
        shape = []; c = 0; i = 0; pos_parent = {gp[1]: gp for gp in parents}
        runs = []
        while i < len(gamma):
            j = gamma[i]
            if j in pos_parent:
                gp = pos_parent[j]
                assert tuple(gamma[i:i + len(gp) - 2]) == gp[1:-1]
                runs.append(("c", c)); c = 0
                runs.append(("p", gp)); i += len(gp) - 2
            else:
                assert j not in Eprev
                c += 1; i += 1
        runs.append(("c", c))
        cs = [r[1] for r in runs if r[0] == "c"]; ps = [r[1] for r in runs if r[0] == "p"]
        assert len(cs) == len(ps) + 1
        if is_root and ps:
            assert cs[0] == 0 and all(x >= 3 for x in cs[1:])       # Lemma 2 (b), cyclic, and the single-parent case
            enc = ("root", gamma[0], tuple((len(gp) - 2, node(gp, s - 1, False), cc) for gp, cc in zip(ps, cs[1:])))
        elif is_root:
            enc = ("root0",)
        else:
            assert all(x >= 3 for x in cs[1:-1])                    # Lemma 2 (b)
            enc = (cs[0], tuple((len(gp) - 2, node(gp, s - 1, False), cc) for gp, cc in zip(ps, cs[1:])))
        return enc

    enc = node(tuple(range(L)), t, True)
    assert len(S) == L + 2 * (nn[0] - 1)                            # Lemma 2 (d)
    return frozenset(S), enc, nn[0]


def decode(enc, L, t):
    """The set of own sites determined by an encoding (the claim 'the encoding determines S')."""
    S = set(); wsum = [0]

    def dn(e, first, s):
        c0, parts = e
        pos = first
        for _ in range(c0): S.add((pos % L, s)); pos += 1
        wsum[0] += c0
        for (l, sub, c) in parts:
            dn(sub, pos - 1, s - 1)                                 # the parent is the interior plus both neighbours
            pos += l
            for _ in range(c): S.add((pos % L, s)); pos += 1
            wsum[0] += c

    if enc[0] == "root0":
        S.update((j, t) for j in range(L)); wsum[0] = L
    else:
        _, a, parts = enc
        pos = a
        for (l, sub, c) in parts:
            dn(sub, pos - 1, t - 1)
            pos += l
            for _ in range(c): S.add((pos % L, t)); pos += 1
            wsum[0] += c
        assert pos - a == L
    return frozenset(S), wsum[0]


# ------------------------------------------------------------------ Lemma 3's right-hand side, as a polynomial in eps
def mul(a, b):
    """Product of two series in z with polynomial-in-eps coefficients: arrays [z-degree][eps-degree], truncated."""
    N, K = a.shape
    out = np.zeros((N, K), dtype=object)
    for i in range(N):
        if not a[i].any(): continue
        for j in range(N - i):
            if not b[j].any(): continue
            out[i + j] += np.convolve(a[i], b[j])[:K]
    return out


def lemma3_rhs_poly(L, t, K):
    """Integer coefficients of eps^k, k < K, of  eps^L + L * sum_{r>=1} [z^L] (Q_{t-2}(z) B(z))^r,
    B = sum_{c>=3} (eps z)^c, Q_d(z) = sum_{l>=1} W_d(l+2) z^l, W_d from the recursion of section 3."""
    N = L + 2 * t + 3
    z = lambda: np.zeros((N, K), dtype=object)
    out = np.zeros(K, dtype=object)
    if L < K: out[L] += 1
    if t < 2: return out
    A = z(); B = z(); C1 = z()
    for c in range(0, min(N, K)): A[c, c] = 1
    for c in range(3, min(N, K)): B[c, c] = 1
    for c in range(1, min(N, K)): C1[c, c] = 1
    W = C1.copy()                                                   # W_0(m) = eps^m
    def Qof(W):
        Q = z(); Q[1:N - 2] = W[3:N]; return Q
    for d in range(t - 2):                                          # W_{d+1} from W_d; correct for m <= N-1-2(d+1)
        Q = Qof(W); BQ = mul(B, Q)
        geo = z(); geo[0, 0] = 1; term = geo.copy()
        while True:
            term = mul(term, BQ)
            if not term.any(): break
            geo += term
        W = C1 + mul(mul(mul(A, A), Q), geo)
    Q = Qof(W); BQ = mul(B, Q)
    term = BQ.copy()
    while term.any():
        out += L * term[L]
        term = mul(term, BQ)
    return out


def W_table(eps, D, N):
    """W_d(m), d = 0..D, m = 0..N (valid for m <= N - 2d), for a number eps (float or Fraction)."""
    def mul1(a, b):
        out = [0 * eps] * (N + 1)
        for i, x in enumerate(a):
            if x == 0: continue
            for j, y in enumerate(b[:N + 1 - i]):
                if y != 0: out[i + j] += x * y
        return out
    A = [eps ** c for c in range(N + 1)]
    B = [0 * eps] * 3 + [eps ** c for c in range(3, N + 1)]
    C1 = [0 * eps] + [eps ** c for c in range(1, N + 1)]
    Ws = [C1]
    for d in range(D):
        W = Ws[-1]
        Q = [0 * eps] + [W[l + 2] if l + 2 <= N else 0 * eps for l in range(1, N + 1)]
        BQ = mul1(B, Q)
        geo = [1 + 0 * eps] + [0 * eps] * N; term = geo[:]
        for r in range(N // 4 + 2):
            term = mul1(term, BQ); geo = [g + x for g, x in zip(geo, term)]
        Ws.append([c + x for c, x in zip(C1, mul1(mul1(mul1(A, A), Q), geo))])
    return Ws, B


def lemma3_rhs(L, t, eps, Ws, B, N):
    if t < 2: return eps ** L
    W = Ws[t - 2]
    Q = [0 * eps] + [W[l + 2] if l + 2 <= N else 0 * eps for l in range(1, N + 1)]
    def mul1(a, b):
        out = [0 * eps] * (L + 1)
        for i, x in enumerate(a[:L + 1]):
            if x == 0: continue
            for j, y in enumerate(b[:L + 1 - i]):
                if y != 0: out[i + j] += x * y
        return out
    BQ = mul1(B, Q); term = BQ[:]; tot = eps ** L
    for r in range(L // 4 + 2):
        tot += L * term[L]; term = mul1(term, BQ)
    return tot


# ------------------------------------------------------------------ commands
def cmd_exhaust(cases=None):
    if cases is None:
        cases = [(L, t) for t in (1, 2, 3) for L in range(3, 10)] + [(L, 4) for L in range(3, 8)] + [(4, 5), (5, 5), (4, 6)]
    print("# L  t   trajectories   distinct S   max nodes   sizes |S| seen (count of distinct S : Lemma 3 coefficient)   verdict")
    bad = 0
    for L, t in cases:
        ring = frozenset(range(L))
        nbh = lambda x: frozenset(j for j in range(L) if any(((j + d) % L) in x for d in (-1, 0, 1)))
        states = [frozenset(j for j in range(L) if (m >> j) & 1) for m in range(1, 1 << L)]
        ntraj = 0; Sset = {}; maxn = 0
        def rec(traj):
            nonlocal ntraj, maxn
            s = len(traj) - 1
            if s == t - 1:
                tr = traj + [frozenset()]
                S, enc, nn = genealogy(tr, L)
                S2, w = decode(enc, L, t)
                assert S2 == S and w == len(S), (tr, enc)
                ntraj += 1; maxn = max(maxn, nn)
                Sset.setdefault(S, enc)
                return
            reach = nbh(traj[-1])
            for x in states:
                if x <= reach: rec(traj + [x])
        rec([ring])
        K = L * t + 1
        rhs = lemma3_rhs_poly(L, t, K)
        cnt = {}
        for S in Sset: cnt[len(S)] = cnt.get(len(S), 0) + 1
        ok = all(cnt[k] <= rhs[k] for k in cnt)
        bad += (not ok)
        desc = " ".join(f"{k}:({cnt[k]}:{rhs[k]})" for k in sorted(cnt))
        if len(desc) > 110: desc = desc[:110] + " ..."
        print(f"  {L}  {t}   {ntraj:9d}   {len(Sset):9d}   {maxn:4d}   {desc}   {'ok' if ok else 'INJECTION FAILS'}")
    print(f"# all assertions of (1), Lemma 2 (a)-(d), the encoding and its decoding passed; coefficient failures: {bad}")
    return bad


def cmd_chainrule():
    sys.path.insert(0, ".")
    import chain
    print("# percolation chain from the full ring: exact P_full(T=t) <= Lemma 3's right-hand side <= delta_1 (z=1/(2eps), f=5)")
    print("# eps    L   max over t<=40 of P/RHS3   at t    max over t of RHS3/delta_1   at t   verdict")
    bad = 0
    for eps in (0.2, 0.15, 0.1, 0.05, 0.02):
        for L in range(3, 11):
            N = L + 2 * 40 + 3
            Ws, B = W_table(eps, 38, N)
            M = chain.kernel_product(L, chain.alive_by_s_perc(eps))
            p = chain.pfull_T(M, 40)
            d1, _ = chain.delta1_cor3(L, eps)
            r1 = (0, 0); r2 = (0, 0); ok = True
            for t in range(1, 41):
                rhs = lemma3_rhs(L, t, eps, Ws, B, N)
                r1 = max(r1, (p[t - 1] / rhs, t)); r2 = max(r2, (rhs / d1, t))
                ok &= p[t - 1] <= rhs * (1 + 1e-12) and rhs <= d1 * (1 + 1e-12)
            bad += (not ok)
            print(f"  {eps:5.3f}  {L:2d}   {r1[0]:10.6f}   {r1[1]:3d}      {r2[0]:10.6f}   {r2[1]:3d}   {'ok' if ok else 'VIOLATED'}")
    print(f"# violations: {bad}")
    return bad


def best_z(eps):
    """sup of z admitting a certificate f (Lemma 4): Psi(f) <= f, kappa f < 1, u = eps z < 1.
    Psi(f) <= f  <=>  kappa f^2 - (1 + A kappa - B) f + A <= 0,  A = u/(1-u), B = 1/(z^2 (1-u)^2)."""
    def feas(z):
        u = eps * z
        if u >= 1: return None
        k = u ** 3 / (z * z * (1 - u)); A = u / (1 - u); Bc = 1 / (z * z * (1 - u) ** 2)
        b = 1 + A * k - Bc
        disc = b * b - 4 * k * A
        if b <= 0 or disc < 0: return None
        f = (b - math.sqrt(disc)) / (2 * k)
        return f if (f > 0 and k * f < 1) else None
    lo, hi = None, 1 / eps
    zs = [1 / eps * i / 20000 for i in range(1, 20000)]
    ok = [z for z in zs if feas(z) is not None]
    if not ok: return None, None
    lo = max(ok); hi = lo + 1 / eps / 20000
    for _ in range(80):
        mid = (lo + hi) / 2
        if feas(mid) is not None: lo = mid
        else: hi = mid
    return lo, feas(lo)


def exact_cert(eps, z, f):
    u = eps * z
    k = u ** 3 / (z * z * (1 - u))
    psi = u / (1 - u) + f / (z * z * (1 - u) ** 2 * (1 - k * f))
    return (0 < u < 1) and (k * f < 1) and (psi <= f), k * f, psi


def cmd_cert():
    """The session's six certificates (b2free/data/check_cert.txt), re-checked here in exact rationals with this
    file's own Psi; the rate each certifies against the rate quoted in PROOF.md section 0 and against the supremum
    over all certificates; then Theorem 1' (i), (ii) against the exact chain, L = 3..10, rho1 = rho2 = (1-eps)^(1/3)."""
    sys.path.insert(0, ".")
    import chain
    sess = [(Fr(1, 5), Fr(5, 2), Fr(5), 0.916), (Fr(3, 20), Fr(9, 2), Fr(6), 1.504), (Fr(1, 10), Fr(79, 10), Fr(8), 2.067),
            (Fr(1, 20), Fr(359, 20), Fr(17), 2.888), (Fr(1, 50), Fr(959, 20), Fr(40), 3.870), (Fr(1, 100), Fr(1959, 20), Fr(80), 4.585)]
    bad = 0
    print("# eps    session's (z, f)     exact: u<1, kappa f<1, Psi(f)<=f   ln z certified   quoted in sec. 0   sup ln z over all certificates   quoted <= certified?   L0 (delta_1 <= 1/4 from L0 on)")
    for eps, z, f, qr in sess:
        ok, kf, psi = exact_cert(eps, z, f)
        zb, fb = best_z(float(eps))
        d1 = lambda L: eps ** L + L * z ** (-L) * kf / (1 - kf)
        L0 = next(L for L in range(3, 400) if all(d1(M) <= Fr(1, 4) for M in range(L, L + 40)))
        bad += (not ok)
        print(f"  {str(eps):6s} ({str(z):8s}, {str(f):3s})   {ok} (kappa f = {float(kf):.4f}, Psi = {float(psi):.4f})   {math.log(z):.5f}   {qr:<6}   "
              f"{math.log(zb):.6f}   {'yes' if qr <= math.log(z) else 'NO: quoted exceeds certified by %.4f' % (qr - math.log(z))}"
              f"{'' if qr <= math.log(zb) else ' AND exceeds the supremum'}   L0={L0}")
    lo, hi = 0.2, 0.3
    for _ in range(60):
        mid = (lo + hi) / 2
        zb, _ = best_z(mid)
        if zb is not None and zb > 1: lo = mid
        else: hi = mid
    print(f"# largest eps with a certificate at some z > 1 (float search): {lo:.6f}; (sqrt 2 - 1)/2 = {(math.sqrt(2) - 1) / 2:.6f}")
    print("# Theorem 1' (i), (ii) with the session's certificates against the exact chain (rho1 = rho2 = (1-eps)^(1/3)):")
    print("# eps    L   delta_1     max_t P_full(T=t)   bound (ii) on ln tau   exact ln tau   verdict")
    for eps, z, f, qr in sess:
        e = float(eps); zf = float(z); ff = float(f)
        u = e * zf; k = u ** 3 / (zf * zf * (1 - u)); kf = k * ff
        r = (1 - e) ** (1 / 3); q = 1 - e
        for L in range(3, 11):
            M = chain.kernel_product(L, chain.alive_by_s_line(r, r))
            d1 = e ** L + L * zf ** (-L) * kf / (1 - kf)
            mx = max(chain.pfull_T(M, 80))
            mu, oml, _ = chain.qsd(M)
            lt = -math.log(oml)
            bound = L * math.log(zf) - math.log(L * kf / (1 - kf) + u ** L) - math.log(4 * math.log(2) + 2 * L * L * math.log(1 / q))
            ok = d1 <= 0.25 and mx <= d1 and bound <= lt
            bad += (not ok)
            print(f"  {e:5.3f}  {L:2d}   {d1:.3e}   {mx:.3e}   {bound:9.3f}   {lt:9.3f}   {'ok' if ok else 'VIOLATED'}")
    print(f"# failures: {bad}")
    return bad


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "exhaust":                                            # optional: explicit cases  L,t L,t ...
        cs = [tuple(int(v) for v in c.split(",")) for c in a[1:]] or None
        sys.exit(1 if cmd_exhaust(cs) else 0)
    elif a[0] == "chainrule": sys.exit(1 if cmd_chainrule() else 0)
    elif a[0] == "cert": sys.exit(1 if cmd_cert() else 0)
