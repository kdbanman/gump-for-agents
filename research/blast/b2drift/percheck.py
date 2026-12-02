#!/usr/bin/env python3
"""Enumeration test of the deterministic part of Lemma P (PROOF.md, section 6) [a test that could fail; not a proof].

Random instances: a path of n sites, W_0 with at least n/2 wet sites, closed sites i.i.d. with density q on levels
0..8n-1, recursion W_{r+1} = N[W_r minus closed].  On every instance with |W_t| < n/2 (t = extinction level if any,
else 8n) the script builds a minimal K' by greedy deletion and checks, for the 4-connected components A of
S = K' + dry sites that meet the dry set D of level t:
  (c1) K' is wet;  every site of K' lies in such a component;
  h_a = |A n D| + h_b;  k_A >= |A n D| - d_0(A);  k_A >= 1;  boundary length l_A <= 14 k_A;  sum_A k_A >= n/2;
  K' n A = {sites of A at level >= 1 with a parent outside A} + {wet sites of A at level 0};
  the complement of A (in the rectangle padded by one layer) is 8-connected (no holes: one boundary circuit).

    python3 percheck.py n q instances seed [qwall]
        qwall: closure density of the column n//2 (default q), with W_0 = the columns >= n//2 plus random others:
        makes components that reach level 0 in case N.
"""
import sys, random

n, q, inst, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
qwall = float(sys.argv[5]) if len(sys.argv) > 5 else None
rnd = random.Random(seed)
FULL = (1 << n) - 1
S1 = 8 * n


def nbh(s):
    return (s | (s << 1) | (s >> 1)) & FULL


def run(w0, K, t):
    W = [w0]
    for r in range(t):
        W.append(nbh(W[r] & ~K[r]))
    return W


def pc(x):
    return bin(x).count('1')


stats = dict(bad=0, caseE=0, caseN=0, comps=0, maxratio=0.0, reach0=0)
fail = 0
for it in range(inst):
    while True:
        w0 = rnd.getrandbits(n)
        if qwall is not None:
            w0 = (FULL & ~((1 << (n // 2)) - 1)) | (w0 if rnd.random() < 0.3 else 0)
        if pc(w0) * 2 >= n:
            break
    C = [sum(1 << j for j in range(n) if rnd.random() < (qwall if (qwall is not None and j == n // 2) else q)) for _ in range(S1)]
    W = run(w0, C, S1)
    t = next((r for r in range(1, S1 + 1) if W[r] == 0), None)
    caseE = t is not None
    if not caseE:
        t = S1
    if pc(W[t]) * 2 >= n:
        continue
    stats['bad'] += 1; stats['caseE' if caseE else 'caseN'] += 1
    D = FULL & ~W[t]
    K = [C[r] & W[r] for r in range(t)]
    sites = [(r, j) for r in range(t) for j in range(n) if K[r] >> j & 1]
    rnd.shuffle(sites)
    for (r, j) in sites:                                  # greedy deletion -> minimal K'
        K[r] ^= 1 << j
        if run(w0, K, t)[t] & D:
            K[r] ^= 1 << j
    Wk = run(w0, K, t)
    ok = (FULL & ~Wk[t]) == D
    ok &= all((K[r] & ~Wk[r]) == 0 for r in range(t))                         # (c1)
    inS = lambda r, j: (0 <= r <= t and 0 <= j < n) and ((r < t and K[r] >> j & 1) or not (Wk[r] >> j & 1))
    seen = {}
    comps = []
    for j0 in range(n):
        if D >> j0 & 1 and (t, j0) not in seen:
            comp = []; stack = [(t, j0)]; seen[(t, j0)] = len(comps)
            while stack:
                r, j = stack.pop(); comp.append((r, j))
                for (r2, j2) in ((r + 1, j), (r - 1, j), (r, j + 1), (r, j - 1)):
                    if inS(r2, j2) and (r2, j2) not in seen:
                        seen[(r2, j2)] = len(comps); stack.append((r2, j2))
            comps.append(comp)
    ok &= all((r, j) in seen for r in range(t) for j in range(n) if K[r] >> j & 1)
    ksum = 0
    for comp in comps:
        A = set(comp)
        kA = sum(1 for (r, j) in A if r < t and K[r] >> j & 1)
        d0 = sum(1 for (r, j) in A if r == 0 and not (w0 >> j & 1))
        top = sum(1 for (r, j) in A if r == t)
        ha = sum(1 for (r, j) in A if (r - 1, j) not in A)
        hb = sum(1 for (r, j) in A if r < t and (r + 1, j) not in A)
        side = sum(1 for (r, j) in A for dj in (1, -1) if (r, j + dj) not in A)
        lA = ha + hb + top + side
        det = set((r, j) for (r, j) in A if r >= 1 and any(0 <= j + d < n and (r - 1, j + d) not in A for d in (-1, 0, 1)))
        det |= set((r, j) for (r, j) in A if r == 0 and (w0 >> j & 1))
        KA = set((r, j) for (r, j) in A if r < t and K[r] >> j & 1)
        # no holes: complement of A in the padded rectangle is 8-connected
        cells = [(r, j) for r in range(-1, t + 2) for j in range(-1, n + 1) if (r, j) not in A]
        cs = set(cells); st = [cells[0]]; vis = {cells[0]}
        while st:
            r, j = st.pop()
            for dr in (-1, 0, 1):
                for dj in (-1, 0, 1):
                    z = (r + dr, j + dj)
                    if z in cs and z not in vis:
                        vis.add(z); st.append(z)
        good = (ha == top + hb and kA >= top - d0 and kA >= 1 and lA <= 14 * kA and det == KA and len(vis) == len(cs))
        if any(r == 0 for (r, j) in A) and not caseE:
            stats['reach0'] += 1
            good &= kA >= n
        ok &= good
        ksum += kA
        stats['comps'] += 1
        stats['maxratio'] = max(stats['maxratio'], lA / kA)
    ok &= 2 * ksum >= n and (not caseE or len(comps) == 1)
    if not ok:
        fail += 1
        print('FAILURE at instance', it, 'n', n, 'w0', bin(w0), 't', t, 'caseE', caseE)
print('n %d q %.2f: %d instances, %d bad (case E %d, case N %d), %d components (%d reaching level 0 in case N), '
      'largest l_A/k_A %.2f, failures %d' % (n, q, inst, stats['bad'], stats['caseE'], stats['caseN'], stats['comps'],
                                              stats['reach0'], stats['maxratio'], fail))
