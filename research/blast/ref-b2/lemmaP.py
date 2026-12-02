#!/usr/bin/env python3
"""ref-b2: exhaustive check of the deterministic part of b2drift PROOF.md Lemma P (Peierls count for sparse
closures on a path), written from the text of section 6 without b2drift's code.

  lemmaP.py n tmax     every W_0 subset of [1,n] with |W_0| >= n/2 and every closure pattern on levels 0..tmax-1;
                       the bad event (extinct at t <= tmax: case E; or |W_tmax| < n/2: case N with t = tmax);
                       a minimal K' (one-pass removal), the components A of S = K' u dry sites meeting D, and checks:
                       (c1) K' wet; no holes; K' n A = {sites of A with a parent outside A} u {wet sites of A at level 0};
                       l_A <= 10 k_A + 6 d0(A) - 2|A n D| + 2 (all cases);
                       l_A <= 14 k_A and sum k_A >= min(|D|, n/2) (case E, and case N for A not reaching level 0)
"""
import sys, itertools


def evolve(n, W0, K, t):
    """W_{r+1} = N[W_r minus K_r] on [1, n] (0-based 0..n-1); K: set of (j, r)"""
    W = [set(W0)]
    for r in range(t):
        S = {j for j in W[-1] if (j, r) not in K}
        W.append({i for j in S for i in (j - 1, j, j + 1) if 0 <= i < n})
    return W


def instances_exhaustive(n, tmax):
    sites = [(j, r) for r in range(tmax) for j in range(n)]
    W0s = [set(c) for k in range((n + 1) // 2, n + 1) for c in itertools.combinations(range(n), k)]
    for W0 in W0s:
        for mask in range(1 << len(sites)):
            yield W0, {sites[i] for i in range(len(sites)) if (mask >> i) & 1}


def instances_random(n, tmax, N, q, seed):
    """closures drawn only at wet sites (sites of W_r), each with probability qq"""
    import random
    rng = random.Random(seed)
    for _ in range(N):
        k = rng.randint((n + 1) // 2, n)
        W0 = set(rng.sample(range(n), k))
        qq = rng.choice(q)
        C, W = set(), set(W0)
        for r in range(tmax):
            Cr = {j for j in W if rng.random() < qq}
            C |= {(j, r) for j in Cr}
            W = {i for j in W - Cr for i in (j - 1, j, j + 1) if 0 <= i < n}
        yield W0, C


def instances_wall(n, tmax, N, seed):
    """adversarial closures for case N: a random set B of columns is closed at every wet site, plus sparse
    random closures elsewhere (so that |W_t| < n/2 without extinction, and dry components reach level 0)"""
    import random
    rng = random.Random(seed)
    for _ in range(N):
        k = rng.randint((n + 1) // 2, n)
        W0 = set(rng.sample(range(n), k))
        m = rng.randint(1, max(1, n // 2 - 1))
        B = set(range(m, n)) if rng.random() < 0.5 else set(range(0, n - m))
        if rng.random() < 0.3:
            B |= set(rng.sample(range(n), 1))
        qq = rng.choice([0.0, 0.0, 0.03, 0.1])
        start = rng.randint(0, 3)
        C, W = set(), set(W0)
        for r in range(tmax):
            Cr = {j for j in W if (j in B and r >= start) or rng.random() < qq}
            C |= {(j, r) for j in Cr}
            W = {i for j in W - Cr for i in (j - 1, j, j + 1) if 0 <= i < n}
        yield W0, C


def check(n, tmax, gen=None):
    viol = {}
    nbad = 0
    maxratio = 0.0
    cases = {'E': 0, 'N': 0, 'N, a component reaches level 0': 0}
    for (W0, Call) in (gen if gen is not None else instances_exhaustive(n, tmax)):
        if True:
            W = evolve(n, W0, Call, tmax)
            # canonical: only closures at wet sites matter; skip patterns with a closure at a dry site
            if any(j not in W[r] for (j, r) in Call):
                continue
            ext = [r for r in range(1, tmax + 1) if not W[r]]
            if ext:
                t, case = ext[0], 'E'
            elif len(W[tmax]) < n / 2:
                t, case = tmax, 'N'
            else:
                continue
            nbad += 1
            Cc = {(j, r) for (j, r) in Call if r < t}
            D = set(range(n)) - W[t]
            # minimal K'
            K = set(Cc)
            for s in sorted(Cc):
                K2 = K - {s}
                if not (evolve(n, W0, K2, t)[t] & D):
                    K = K2
            WK = evolve(n, W0, K, t)
            assert WK[t] == W[t]
            wet = lambda j, r: j in WK[r]
            if any(not wet(j, r) for (j, r) in K):
                viol['c1'] = viol.get('c1', 0) + 1
            S = set(K) | {(j, r) for r in range(t + 1) for j in range(n) if not wet(j, r)}
            # components (4-connected)
            comp = {}
            for s in S:
                if s in comp:
                    continue
                stack = [s]; comp[s] = s
                while stack:
                    (j, r) = stack.pop()
                    for q in ((j + 1, r), (j - 1, r), (j, r + 1), (j, r - 1)):
                        if q in S and q not in comp:
                            comp[q] = s; stack.append(q)
            roots = {}
            for s, c in comp.items():
                roots.setdefault(c, set()).add(s)
            As = [A for A in roots.values() if any(r == t and j in D for (j, r) in A)]
            sumk = 0
            for A in As:
                kA = len(A & K)
                AD = len([1 for (j, r) in A if r == t])
                d0 = len([1 for (j, r) in A if r == 0 and j not in W0])
                # edge boundary length in Z^2 (the box is levels -1..t, columns 0..n-1; everything else is non-A)
                lA = sum(1 for (j, r) in A for q in ((j + 1, r), (j - 1, r), (j, r + 1), (j, r - 1)) if q not in A)
                if lA > 10 * kA + 6 * d0 - 2 * AD + 2:
                    viol['l_A <= 10k+6d0-2|AD|+2'] = viol.get('l_A <= 10k+6d0-2|AD|+2', 0) + 1
                reaches0 = any(r == 0 for (j, r) in A)
                if case == 'E' or not reaches0 or tmax == 8 * n:
                    if lA > 14 * kA:
                        viol['l_A <= 14k (E or N not reaching 0)'] = viol.get('l_A <= 14k (E or N not reaching 0)', 0) + 1
                    maxratio = max(maxratio, lA / kA if kA else float('inf'))
                if kA < 1 and (case == 'E' or not reaches0 or tmax == 8 * n):
                    viol['k_A >= 1'] = viol.get('k_A >= 1', 0) + 1
                # K' n A determined by A
                det = {(j, r) for (j, r) in A if (r == 0 and wet(j, 0)) or
                       (r >= 1 and any((jj, r - 1) not in A for jj in (j - 1, j, j + 1) if 0 <= jj < n))}
                if det != (A & K):
                    viol['K n A determined'] = viol.get('K n A determined', 0) + 1
                # no holes: complement of A within a padded box is *-connected
                js = [j for (j, r) in A] + [-1, n]; rs = [r for (j, r) in A] + [-1, t + 1]
                box = [(j, r) for j in range(min(js) - 1, max(js) + 2) for r in range(min(rs) - 1, max(rs) + 2)]
                comp_c = [q for q in box if q not in A]
                start = comp_c[0]; seen = {start}; stack = [start]
                cs = set(comp_c)
                while stack:
                    (j, r) = stack.pop()
                    for dj in (-1, 0, 1):
                        for dr in (-1, 0, 1):
                            q = (j + dj, r + dr)
                            if q in cs and q not in seen:
                                seen.add(q); stack.append(q)
                if len(seen) != len(cs):
                    viol['no holes'] = viol.get('no holes', 0) + 1
                sumk += kA
            anyreach0 = any(any(r == 0 for (j, r) in A) for A in As)
            cases[case] += 1
            if case == 'N' and anyreach0:
                cases['N, a component reaches level 0'] += 1
            if (case == 'E' or not anyreach0 or tmax == 8 * n) and sumk < min(len(D), n / 2):
                viol['sum k_A >= min(|D|, n/2)'] = viol.get('sum k_A >= min(|D|, n/2)', 0) + 1
    print(f'n={n} tmax={tmax}: {nbad} bad (W_0, closure) instances checked; violations {viol or "none"}; '
          f'largest l_A/k_A (cases where 14 k_A is claimed) = {maxratio:.2f}; cases {cases}')
    return sum(viol.values())


if __name__ == '__main__':
    if sys.argv[1] == 'wall':     # lemmaP.py wall n N seed : t = 8n, adversarial closures (case N)
        n, N, seed = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        v = check(n, 8 * n, instances_wall(n, 8 * n, N, seed))
    elif sys.argv[1] == 'rand':     # lemmaP.py rand n N seed : t = 8n levels (the s_1 of Lemma P), random closures
        n, N, seed = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        qs = [float(a) for a in sys.argv[5].split(',')] if len(sys.argv) > 5 else [0.3, 0.45, 0.6]
        v = check(n, 8 * n, instances_random(n, 8 * n, N, qs, seed))
    else:
        v = check(int(sys.argv[1]), int(sys.argv[2]))
    print('PASS' if v == 0 else 'FAIL')
