#!/usr/bin/env python3
"""blast/b2free: direct checks of the combinatorics of PROOF.md, sections 2 and 3.

  genealogy.py sim L eps deaths [line rho]   simulate the ring from the full state until it dies, rebuild the
                                genealogy of the fatal gap exactly as defined in section 2, and assert Lemma 2 on
                                every death: (1) own sites closed, (a) length identity, (b) separations >= 3,
                                (c) own sites distinct, (d) |S| = L + 2(|T| - 1), and that every gap of length >= 3
                                is the parent of exactly one node.  Default chain: "alive next iff open and a live
                                cell in the closed neighbourhood"; with `line rho`: the line chain with coins
                                (then eps is ignored and closed means b <= 2).
  genealogy.py w                the weights W_d(m) of the abstract trees by their recursion (exact rationals),
                                against (i) Lemma 4, W_d(m) <= f z^-m, and (ii) the exact probability that a given
                                arc is a gap at time d + 1 (ring of 10 cells, comparison chain), which they bound.
"""
import sys, random
from fractions import Fraction as Fr
import numpy as np


def gaps_of(G, L):
    """maximal arcs of the dry set G (a list of 0/1, 1 = dry), G != whole ring; returns [(start, length)]"""
    assert 0 < sum(G) < L or sum(G) == 0
    out = []
    for j in range(L):
        if G[j] and not G[(j - 1) % L]:
            m = 0
            while G[(j + m) % L]:
                m += 1
            out.append((j, m))
    return out


def arc(start, length, L):
    return [(start + i) % L for i in range(length)]


def one_death(L, eps, rng, line_rho=None):
    X = [1] * L
    hist_G = [[0] * L]          # hist_G[t][j] = 1 iff j dry at time t
    hist_C = [None]             # hist_C[t][j] = 1 iff site (j, t) closed
    while any(X):
        if line_rho is None:
            closed = [1 if rng.random() < eps else 0 for _ in range(L)]
            X = [1 if (not closed[j]) and (X[j - 1] or X[j] or X[(j + 1) % L]) else 0 for j in range(L)]
        else:
            b = [sum(rng.random() < line_rho for _ in range(3)) for _ in range(L)]
            closed = [1 if b[j] <= 2 else 0 for j in range(L)]
            X = [1 if X[j - 1] + X[j] + X[(j + 1) % L] + b[j] >= 4 else 0 for j in range(L)]
        hist_G.append([1 - v for v in X]); hist_C.append(closed)
    T = len(hist_G) - 1
    # ---- genealogy -------------------------------------------------------------------------------------------
    def eroded(t):
        G = hist_G[t]
        return [1 if G[j - 1] and G[j] and G[(j + 1) % L] else 0 for j in range(L)]
    nodes = [(None, T)]         # (gap as (start, length) or None for the root, time)
    S = set()
    n_nodes = 0
    stack = [(None, T)]
    while stack:
        g, s = stack.pop()
        n_nodes += 1
        sites = list(range(L)) if g is None else arc(g[0], g[1], L)
        E = eroded(s - 1)
        own = [j for j in sites if not E[j]]
        for j in own:                                   # (1): own sites are closed; (c): distinct
            assert hist_C[s][j] == 1
            assert (j, s) not in S
            S.add((j, s))
        parents = []
        if s - 1 >= 1:
            for (st, m) in gaps_of(hist_G[s - 1], L):
                if m >= 3:
                    inter = arc(st + 1, m - 2, L)
                    inside = [j in sites for j in inter]
                    assert all(inside) or not any(inside)          # an interior lies in one gap or misses it
                    if all(inside):
                        parents.append((st, m))
        # (a) length identity
        assert len(sites) == len(own) + sum(m - 2 for (_, m) in parents)
        # (b) separations: between consecutive interiors along the node at least 3 own sites
        if parents:
            mark = [0] * L
            for (st, m) in parents:
                for j in arc(st + 1, m - 2, L):
                    mark[j] = 1
            if g is None:
                runs = []                                # cyclic runs of own sites
                j0 = next(j for j in range(L) if mark[j])
                cur = 0
                for i in range(1, L + 1):
                    j = (j0 + i) % L
                    if mark[j]:
                        if cur:
                            runs.append(cur)
                        cur = 0
                    else:
                        cur += 1
                assert all(r >= 3 for r in runs) and len(runs) == len(parents)
            else:
                seq = [mark[j] for j in sites]
                inner, cur, seen = [], 0, False
                for v in seq:
                    if v:
                        if seen and cur:
                            inner.append(cur)
                        seen, cur = True, 0
                    else:
                        cur += 1
                assert all(r >= 3 for r in inner) and len(inner) == len(parents) - 1
        for p in parents:
            stack.append((p, s - 1))
    assert len(S) == L + 2 * (n_nodes - 1)              # (d)
    # every long gap is the parent of exactly one node: its interior is dry one generation later
    for t in range(1, T):
        E = eroded(t)
        assert all(hist_G[t + 1][j] for j in range(L) if E[j])
    return T, n_nodes, len(S)


def W_table(eps, D, M):
    """W[d][m], m = 1..M + 2 (D - d): total weight of abstract trees of depth <= d for length m (exact)"""
    W = []
    for d in range(D + 1):
        top = M + 2 * (D - d)
        Wd = {}
        for m in range(1, top + 1):
            tot = eps ** m
            if d > 0:
                prev = W[d - 1]
                # compositions c0, (l1, c1), ..., (lr, cr): dynamic programme over the position
                # state A[n] = weight of prefixes of total length n ending just after a parent interior
                A = [Fr(0)] * (m + 1)
                for c0 in range(0, m):
                    for l in range(1, m - c0 + 1):
                        A[c0 + l] += eps ** c0 * prev[l + 2]
                n = 1
                B = A[:]                                 # B accumulates all prefixes ending after an interior
                for n in range(1, m + 1):
                    if B[n] == 0:
                        continue
                    for c in range(3, m - n):
                        for l in range(1, m - n - c + 1):
                            B[n + c + l] += B[n] * eps ** c * prev[l + 2]
                for n in range(1, m + 1):
                    tot += B[n] * eps ** (m - n)         # final run c_r = m - n >= 0
            Wd[m] = tot
        W.append(Wd)
    return W


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'sim':
        L, eps, deaths = int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
        line_rho = float(sys.argv[6]) if len(sys.argv) > 6 and sys.argv[5] == 'line' else None
        rng = random.Random(7)
        Ts, ns, ss = [], [], []
        for _ in range(deaths):
            T, n, s = one_death(L, eps, rng, line_rho)
            Ts.append(T); ns.append(n); ss.append(s)
        print(f'L={L} eps={eps} line_rho={line_rho}: {deaths} deaths, Lemma 2 (1),(a),(b),(c),(d) hold on every one; '
              f'mean T = {np.mean(Ts):.1f}, mean nodes = {np.mean(ns):.2f} (max {max(ns)}), '
              f'mean closed sites in the genealogy = {np.mean(ss):.2f} (max {max(ss)}; L = {L})')
    elif cmd == 'w':
        import line
        eps, z, f = Fr(1, 5), Fr(5, 2), Fr(5)
        D, M = 5, 7
        W = W_table(eps, D, M)
        for d in range(D + 1):
            for m in range(1, M + 1):
                assert W[d][m] * z ** m <= f
        print('Lemma 4: W_d(m) z^m <= f for d <= 5, m <= 7 at (eps, z, f) = (1/5, 5/2, 5): OK; '
              f'sum_m<=7 W_5(m) z^m = {float(sum(W[5][m] * z ** m for m in range(1, M + 1))):.4f}')
        L = 10
        q = 1 - float(eps)
        P = line.kernel(L, [0.0, q, q, q])
        v = np.zeros(1 << L); v[-1] = 1.0
        xs = np.arange(1 << L)
        print('exact P(arc {0..m-1} is a gap at time s) on a ring of 10 against W_{s-1}(m):')
        for s in range(1, D + 2):
            v = v @ P
            row = []
            for m in range(1, M + 1):
                mask_dry = sum(1 << j for j in range(m))
                mask_wet = (1 << (m % L)) | (1 << ((L - 1) % L))
                sel = ((xs & mask_dry) == 0) & ((xs & mask_wet) == mask_wet)
                p = float(v[sel].sum())
                w = float(W[s - 1][m])
                assert p <= w * (1 + 1e-9), (s, m, p, w)
                row.append(f'{p:.2e}<={w:.2e}')
            print(f'  s={s}: ' + '  '.join(row))
        print('PASS')
