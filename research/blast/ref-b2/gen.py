#!/usr/bin/env python3
"""ref-b2: exhaustive check of b2free PROOF.md Lemmas 2-3 (genealogy of gaps, encoding, union bound), written from
the definitions in PROOF.md sections 2-3 without b2free's code.

  gen.py enum L t      every sequence G_0 = {} , G_1, ..., G_{t-1} != Z_L, G_t = Z_L of dry sets with
                       E(G_{s-1}) subset of G_s (the only property (1) gives); for each: build the genealogy, check
                       Lemma 2 (a)-(d), encode, decode, check the encoding is one the RHS of Lemma 3 counts;
                       then compare N_t(k) = #{distinct own-site sets S with |S| = k} with R_t(k) = coefficient of
                       eps^k in Lemma 3's right-hand side (computed here by an independent recursion).
  gen.py rhs L t eps   Lemma 3's RHS at a rational eps

Prints FAIL lines on any violation, PASS otherwise.
"""
import sys, itertools
from fractions import Fraction as Fr


# ---------- ring helpers ----------
def erosion(G, L):
    full = (1 << L) - 1
    rot = lambda g, k: ((g << k) | (g >> (L - k))) & full if k else g
    # j in E iff j-1, j, j+1 in G
    return G & rot(G, 1) & rot(G, L - 1)


def gaps(G, L):
    """maximal arcs of G (G != full) as (first, length)"""
    full = (1 << L) - 1
    assert G != full
    if G == 0:
        return []
    start = next(j for j in range(L) if not (G >> j) & 1)
    out, j, cur = [], 0, None
    for k in range(1, L + 1):
        p = (start + k) % L
        if (G >> p) & 1:
            if cur is None:
                cur = [p, 0]
            cur[1] += 1
        else:
            if cur is not None:
                out.append(tuple(cur)); cur = None
    if cur is not None:
        out.append(tuple(cur))
    return out


def arcset(a, m, L):
    return {(a + i) % L for i in range(m)}


# ---------- genealogy ----------
def genealogy(seq, L):
    """seq = [G_0, ..., G_t], G_t full. Returns (nodes, own, parents) for the tree reached from the root."""
    t = len(seq) - 1
    full = (1 << L) - 1
    root = ('root', t)
    own, par = {}, {}
    stack = [root]
    seen = set()
    while stack:
        nd = stack.pop()
        if nd in seen:
            raise AssertionError('node reached twice (not a tree)')
        seen.add(nd)
        if nd == root:
            s, gam = t, set(range(L))
        else:
            (a, m), s = nd
            gam = arcset(a, m, L)
        if s == 1 or s - 1 < 0:
            prev_gaps = []
            Eprev = 0
        else:
            prev_gaps = gaps(seq[s - 1], L)
            Eprev = erosion(seq[s - 1], L)
        if s == 1:
            Eprev = erosion(seq[0], L)
            prev_gaps = gaps(seq[0], L) if seq[0] != full else []
        ps = []
        for (a2, m2) in prev_gaps:
            if m2 >= 3:
                interior = arcset((a2 + 1) % L, m2 - 2, L)
                if interior <= gam:
                    ps.append(((a2, m2), s - 1))
                elif interior & gam:
                    raise AssertionError('parent interior straddles a gap')
        par[nd] = ps
        own[nd] = {j for j in gam if not (Eprev >> j) & 1}
        for p in ps:
            stack.append(p)
    return own, par, root


def check_lemma2(seq, L, own, par, root):
    t = len(seq) - 1
    errs = []
    # (a) disjoint union
    for nd, ps in par.items():
        gam = set(range(L)) if nd == root else arcset(nd[0][0], nd[0][1], L)
        pieces = [own[nd]] + [arcset((p[0][0] + 1) % L, p[0][1] - 2, L) for p in ps]
        tot = sum(len(x) for x in pieces)
        un = set().union(*pieces)
        if un != gam or tot != len(gam):
            errs.append('(a)')
    # (c) own sites distinct space-time sites
    S = set()
    n = 0
    for nd in par:
        s = t if nd == root else nd[1]
        for j in own[nd]:
            S.add((j, s)); n += 1
    if n != len(S):
        errs.append('(c)')
    # (d)
    if len(S) != L + 2 * (len(par) - 1):
        errs.append('(d)')
    # closedness of own sites under (1): own site (j,s) has j not in E(G_{s-1}) and j in G_s
    for (j, s) in S:
        if not (seq[s] >> j) & 1:
            errs.append('own site not dry')
        if (erosion(seq[s - 1], L) >> j) & 1:
            errs.append('own site in E(G_{s-1})')
    return S, errs


def encode(nd, L, own, par, root, t):
    """non-root: ('n', shape) with shape = (c0, [(l1, enc1, c1), ...]); root: ('r', None) or ('r', (a, [(l, enc, c)...]))"""
    if nd == root:
        ps = par[nd]
        if not ps:
            return ('r', None)
        starts = sorted(((p[0][0] + 1) % L, p) for p in ps)
        a = starts[0][0]
        seq_items = walk(a, L, L, own[nd], ps, L, own, par, root, t)
        return ('r', (a, seq_items))
    (a0, m), s = nd
    return ('n', walk(a0, m, L, own[nd], par[nd], L, own, par, root, t))


def walk(a, m, L, ownset, ps, L_, own, par, root, t):
    interiors = {}
    for p in ps:
        interiors[(p[0][0] + 1) % L] = p
    items = []   # alternating: ('c', n) and ('l', l, enc)
    i = 0
    cur = 0
    while i < m:
        j = (a + i) % L
        if j in interiors:
            p = interiors[j]
            items.append(('c', cur)); cur = 0
            l = p[0][1] - 2
            items.append(('l', l, encode(p, L, own, par, root, t)))
            i += l
        else:
            assert j in ownset, 'site neither own nor interior'
            cur += 1
            i += 1
    items.append(('c', cur))
    # normalise to (c0, [(l1, enc1, c1), ...])
    c0 = items[0][1]
    rest = []
    k = 1
    while k < len(items):
        _, l, enc = items[k]
        c = items[k + 1][1]
        rest.append((l, enc, c))
        k += 2
    return (c0, rest)


def check_shape(enc, isroot, depthmax):
    """True iff enc is in the family counted by Lemma 3 with subtree depth <= depthmax. Returns (ok, depth, weight)."""
    if isroot:
        if enc[1] is None:
            return True, 0, None
        a, (c0, rest) = enc[1]
        if c0 != 0 or not rest:
            return False, 0, None
        for (l, sub, c) in rest:
            if l < 1 or c < 3:
                return False, 0, None
            ok, d, _ = check_shape(sub, False, depthmax)
            if not ok or d > depthmax:
                return False, 0, None
        return True, 0, None
    c0, rest = enc[1]
    if c0 < 0:
        return False, 0, None
    dep = 0
    for idx, (l, sub, c) in enumerate(rest):
        if l < 1 or c < 0 or (idx < len(rest) - 1 and c < 3):
            return False, 0, None
        ok, d, _ = check_shape(sub, False, depthmax - 1)
        if not ok:
            return False, 0, None
        dep = max(dep, d + 1)
    if depthmax < dep:
        return False, dep, None
    return True, dep, None


def decode(enc, L, t):
    """own-site set from the encoding (root encoding)."""
    S = set()

    def dec_node(a, m, s, e):
        c0, rest = e[1]
        pos = a
        for k in range(c0):
            S.add(((pos + k) % L, s))
        pos += c0
        for (l, sub, c) in rest:
            dec_node((pos - 1) % L, l + 2, s - 1, sub)
            pos += l
            for k in range(c):
                S.add(((pos + k) % L, s))
            pos += c
        assert pos - a == m, 'decoded length mismatch'

    if enc[1] is None:
        for j in range(L):
            S.add((j, t))
        return S
    a, (c0, rest) = enc[1]
    pos = a
    for (l, sub, c) in rest:
        dec_node((pos - 1) % L, l + 2, t - 1, sub)
        pos += l
        for k in range(c):
            S.add(((pos + k) % L, t))
        pos += c
    assert pos - a == L
    return S


# ---------- Lemma 3 right-hand side, independent recursion (polynomials in eps as coefficient lists) ----------
def padd(p, q):
    n = max(len(p), len(q)); r = [0] * n
    for i, v in enumerate(p): r[i] += v
    for i, v in enumerate(q): r[i] += v
    return r


def pmul(p, q):
    if not p or not q: return []
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                r[i + j] += a * b
    return r


def mono(k):
    return [0] * k + [1]


def W_table(d, M):
    """W[d][m] for m = 0..M as polynomials; W_{-1} = 0."""
    if d < 0:
        return [[] for _ in range(M + 1)]
    if d == 0:
        return [[]] + [mono(m) for m in range(1, M + 1)]
    Wp = W_table(d - 1, M)
    Q = [[]] + [Wp[l + 2] if l + 2 <= M else [] for l in range(1, M + 1)]   # Q[l] = W_{d-1}(l+2)
    # T[n]: sequences l1 (c1>=3 l2) ... lr  (ending in an interior), total length n
    T = [[] for _ in range(M + 1)]
    for n in range(1, M + 1):
        acc = list(Q[n])
        for c in range(3, n):
            for l in range(1, n - c):
                prev = T[n - c - l]
                if prev and Q[l]:
                    acc = padd(acc, pmul(pmul(prev, mono(c)), Q[l]))
        T[n] = acc
    W = [[] for _ in range(M + 1)]
    for m in range(1, M + 1):
        acc = mono(m)
        for c0 in range(0, m):
            for cr in range(0, m - c0):
                if T[m - c0 - cr]:
                    acc = padd(acc, pmul(mono(c0 + cr), T[m - c0 - cr]))
        W[m] = acc
    return W


def rhs_poly(L, t):
    """Lemma 3: eps^L + L * sum_{r>=1} sum Prod eps^{c_i} W_{t-2}(l_i + 2), c_i >= 3, sum (l_i + c_i) = L."""
    W = W_table(t - 2, L)
    Q = [[]] + [W[l + 2] if l + 2 <= L else [] for l in range(1, L + 1)]
    # U[n]: sequences (l1 c1)(l2 c2)...(lr cr), every c >= 3, total n
    U = [[] for _ in range(L + 1)]
    U[0] = [1]
    for n in range(1, L + 1):
        acc = []
        for l in range(1, n):
            for c in range(3, n - l + 1):
                if U[n - l - c] and Q[l]:
                    acc = padd(acc, pmul(pmul(U[n - l - c], Q[l]), mono(c)))
        U[n] = acc
    seqs = U[L]   # includes r >= 1 only (U[0] used as base)
    return padd(mono(L), [L * v for v in seqs])


def peval(p, x):
    return sum(v * x ** i for i, v in enumerate(p))


def rhs_num(L, tmax, e):
    """Lemma 3's RHS evaluated at eps = e (float or Fraction) for t = 1..tmax; same recursion as rhs_poly."""
    M = L
    zero = e * 0
    out = []
    W = None   # W_{d}, d = t - 2
    for t in range(1, tmax + 1):
        d = t - 2
        if d < 0:
            W = [zero] * (M + 1)
        elif d == 0:
            W = [zero] + [e ** m for m in range(1, M + 1)]
        else:
            Q = [zero] + [W[l + 2] if l + 2 <= M else zero for l in range(1, M + 1)]
            T = [zero] * (M + 1)
            for n in range(1, M + 1):
                acc = Q[n]
                for c in range(3, n):
                    for l in range(1, n - c):
                        acc += T[n - c - l] * e ** c * Q[l]
                T[n] = acc
            W2 = [zero] * (M + 1)
            for m in range(1, M + 1):
                acc = e ** m
                for c0 in range(0, m):
                    for cr in range(0, m - c0):
                        acc += e ** (c0 + cr) * T[m - c0 - cr]
                W2[m] = acc
            W = W2
        Q = [zero] + [W[l + 2] if l + 2 <= L else zero for l in range(1, L + 1)]
        U = [zero] * (L + 1)
        U[0] = e ** 0
        for n in range(1, L + 1):
            acc = zero
            for l in range(1, n):
                for c in range(3, n - l + 1):
                    acc += U[n - l - c] * Q[l] * e ** c
            U[n] = acc
        out.append(e ** L + L * U[L])
    return out


# ---------- enumeration ----------
def enum(L, t, verbose=True):
    full = (1 << L) - 1
    nonfull = list(range(full))
    Ssets = {}
    nseq = 0
    bad = 0

    def rec(seq):
        nonlocal nseq, bad
        s = len(seq)
        if s == t:
            G = seq + [full]
            nseq += 1
            own, par, root = genealogy(G, L)
            S, errs = check_lemma2(G, L, own, par, root)
            enc = encode(root, L, own, par, root, t)
            ok, _, _ = check_shape(enc, True, t - 2)
            if not ok:
                errs.append('encoding outside the family of Lemma 3')
            if decode(enc, L, t) != S:
                errs.append('decode(encode) != S')
            if errs:
                bad += 1
                if bad <= 5:
                    print('FAIL', L, t, [bin(g) for g in G], errs)
            key = frozenset(S)
            Ssets[key] = len(S)
            return
        Ep = erosion(seq[-1], L)
        for G in nonfull:
            if G & Ep == Ep:
                rec(seq + [G])

    rec([0])
    N = {}
    for S, k in Ssets.items():
        N[k] = N.get(k, 0) + 1
    R = rhs_poly(L, t)
    over = [k for k in N if N[k] > (R[k] if k < len(R) else 0)]
    if verbose:
        print(f'L={L} t={t}: {nseq} sequences, {len(Ssets)} distinct S; Lemma 2 / encoding violations: {bad}; '
              f'k with N_t(k) > R_t(k): {over}')
        ks = sorted(N)
        print('   k: ' + ' '.join(f'{k}:{N[k]}/{R[k] if k < len(R) else 0}' for k in ks[:8]))
    return Ssets, R, bad + len(over)


if __name__ == '__main__':
    if sys.argv[1] == 'enum':
        L, t = int(sys.argv[2]), int(sys.argv[3])
        _, _, nb = enum(L, t)
        print('PASS' if nb == 0 else 'FAIL')
    elif sys.argv[1] == 'rhs':
        L, t, e = int(sys.argv[2]), int(sys.argv[3]), Fr(sys.argv[4])
        R = rhs_poly(L, t)
        print(f'L={L} t={t} eps={e}: RHS = {float(peval(R, e)):.6e}')


def rand_check(L, t, N, seed):
    """random dry-set sequences on long rings: G_s = E(G_{s-1}) u (random set), G_t = Z_L, G_s != Z_L for s < t;
    Lemma 2 (a)-(d), encoding in Lemma 3's family, decode(encode) = S"""
    import random
    rng = random.Random(seed)
    full = (1 << L) - 1
    bad = done = 0
    for _ in range(N):
        p = rng.choice([0.3, 0.5, 0.7, 0.85])
        seq = [0]
        ok = True
        for s in range(1, t):
            for _try in range(50):
                R = sum(1 << j for j in range(L) if rng.random() < p)
                G = erosion(seq[-1], L) | R
                if G != full:
                    break
            else:
                ok = False
            seq.append(G)
        if not ok:
            continue
        seq.append(full)
        own, par, root = genealogy(seq, L)
        S, errs = check_lemma2(seq, L, own, par, root)
        enc = encode(root, L, own, par, root, t)
        okk, _, _ = check_shape(enc, True, t - 2)
        if not okk:
            errs.append('encoding outside the family')
        if decode(enc, L, t) != S:
            errs.append('decode != S')
        done += 1
        if errs:
            bad += 1
            if bad <= 3:
                print('FAIL', L, t, errs)
    print(f'rand L={L} t={t}: {done} random sequences, violations {bad}')
    return bad


if __name__ == '__main__' and sys.argv[1] == 'rand':
    nb = rand_check(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
    print('PASS' if nb == 0 else 'FAIL')
