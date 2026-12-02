#!/usr/bin/env python3
"""Exact layer structure of gump's neighbourhood, from reference/oracle.py's offsets alone.

    python3 research/blast/four/structure.py

Depth k of a cell under the face with outward diagonal d = (1,1,1): k = (C - d.p) / 2 (doubled coordinates).
Prints: (1) the number of neighbours of a cell by depth difference (T1) for the three orientations; (2) for a cell c
and each depth difference, which of its neighbours are neighbours of one another and how many neighbours c shares
with each (triangles); (3) the number of walks of g steps from a face cell to depth j on the half-space k >= 0, the
least number of generations for depth j to reach the face, and the number of walks at that least time; (4) the
same with a slab of real layers 0..d-1 over coins: walks from the face that reach a coin cell (depth >= d) for the
first time after g steps.
"""
import itertools, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'reference'))
import oracle

D = np.array((1, 1, 1))
def nbrs(p):
    a = int(np.argmax(np.array(p) % 2)); return [tuple(np.array(p) + np.array(o)) for o in oracle.offsets(a)]
def ddep(p, q): return int(-(D @ (np.array(q) - np.array(p))) // 2)     # depth of q minus depth of p

print('1. neighbours by depth difference (deeper = +):')
for p in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
    h = {}
    for q in nbrs(p): h[ddep(p, q)] = h.get(ddep(p, q), 0) + 1
    print('   normal', 'xyz'[int(np.argmax(np.array(p) % 2))], dict(sorted(h.items())))
p = (1, 0, 0); N = nbrs(p)
print('2. a cell c, its neighbours by depth difference, the neighbours each shares with c, and adjacency among them:')
for dd in (-2, -1, 0, 1, 2):
    qs = [q for q in N if ddep(p, q) == dd]
    for q in qs:
        common = [r for r in nbrs(q) if r in N]
        kind = 'coplanar, corner-touching' if int(np.argmax(np.array(q) % 2)) == 0 else 'perpendicular, edge-sharing'
        print(f'   depth {dd:+d}: {q} {kind}: shares {len(common)} neighbours with c, at depth differences {sorted(ddep(p, r) for r in common)}')
    adj = sum(1 for a, b in itertools.combinations(qs, 2) if b in nbrs(a))
    print(f'   depth {dd:+d}: {len(qs)} cells, {adj} adjacent pairs among them')
print('3. walks from a face cell (depth 0) on the half-space; T[k][k\'] = neighbours at depth k\' of a cell at depth k:')
K = 14; T = np.zeros((K, K), dtype=object)
for k in range(K):
    for dd, m in ((-2, 1), (-1, 2), (0, 6), (1, 2), (2, 1)):
        if 0 <= k + dd < K: T[k][k + dd] = m
P = np.eye(K, dtype=object); first = {}
print('   g : walks of g steps from depth 0 to depth j = 0..8')
for g in range(1, 6):
    P = P.dot(T); print(f'   {g} :', [int(P[0][j]) for j in range(9)])
    for j in range(9):
        if P[0][j] and j not in first: first[j] = (g, int(P[0][j]))
print('   depth j: least generations to the face, walks at that time:', {j: first[j] for j in sorted(first)})
print('4. slab of real layers 0..d-1 over coins: walks from a face cell that first enter the coins (depth >= d) at step g:')
for d in (1, 2, 3, 4, 5, 6):
    Tr = T[:d, :d]; out = np.array([sum(T[k][j] for j in range(d, K)) for k in range(d)], dtype=object)
    v = np.zeros(d, dtype=object); v[0] = 1; row = []
    for g in range(1, 6):
        row.append(int(v.dot(out))); v = v.dot(Tr)
    print(f'   d = {d}: coin reads reached at step 1..5: {row}   (per real layer: a cell at depth d-1 reads {int(out[d-1])} coins' + (f', at depth d-2 {int(out[d-2])}' if d > 1 else '') + ')')
print('5. the g-step dependency set of a face cell p = (1,0,0) (cells within g neighbour steps) at its deepest layers:')
ball = {p}
for g in range(1, 5):
    ball = ball | {q for c in ball for q in nbrs(c)}
    tip = sorted(tuple(int(v) for v in q) for q in ball if ddep(p, q) == 2 * g)
    sub = [q for q in ball if ddep(p, q) == 2 * g - 1]
    deeper = [q for q in ball if ddep(p, q) > 2 * g]
    print(f'   g = {g}: {len(ball)} cells; at depth {2 * g}: {tip} (= p + g (0,-2,-2)); at depth {2 * g - 1}: {len(sub)} cells; deeper: {len(deeper)}')
print('6. exact check of the sharp two-generation cone on random configurations (oracle.step on a torus of side 16):')
rng = np.random.default_rng(1); H = 32; m = oracle.masks(H); pc = np.array((17, 16, 16)); bad = 0; piv = 0; trials = 400
cc = np.indices((H, H, H)); dep = (int(D @ pc) - (cc[0] + cc[1] + cc[2])) // 2
for t in range(trials):
    x = ((rng.random((H, H, H)) < 0.42) & (m[0] | m[1] | m[2])).astype(np.int8)
    y = x.copy(); far2 = tuple(pc + 2 * np.array((0, -2, -2)))
    deep = (dep >= 4) & (m[0] | m[1] | m[2]); deep[far2] = False
    y[deep] = ((rng.random((H, H, H)) < 0.42) & (m[0] | m[1] | m[2])).astype(np.int8)[deep]      # everything at depth >= 4 redrawn, except p + 2 f
    a2 = oracle.step(oracle.step(x, m), m)[tuple(pc)]; b2 = oracle.step(oracle.step(y, m), m)[tuple(pc)]
    bad += int(a2 != b2)
    z = x.copy(); z[far2] ^= 1; piv += int(oracle.step(oracle.step(z, m), m)[tuple(pc)] != a2)
print(f'   depth >= 4 redrawn except the tip cell: the face cell after two generations changed in {bad} of {trials} trials (must be 0);')
print(f'   the tip cell alone flipped: changed in {piv} of {trials} (the only way depth 4 reaches the face in two generations)')
