#!/usr/bin/env python3
"""One-link answer coefficients from a NZD_JT run of gump, and the linear importance recursion.

    python3 research/blast/four/answer.py [JTFILE = data/rows/jtgump_s4301.txt]

A(c <- q) = P(c dead, S = 3) + P(c alive, S = 2) - P(S = 5), S = the live cells among c's neighbours other than q: the
mean change of c's next state when q is switched from dead to alive (the rule's exact one-step sensitivity to one
neighbour, averaged over gump's joint law of (x_c, S)); over all counted hull-generations and over those with the
watched face at <= 15 cells.
Recursion (one generation per link, in-layer links ignored): the importance of the STATE of a cell of layer k for the
face, I_1 = 2 A_01, I_2 = A_02 + 2 A_12 I_1, I_k = A_(k-2,k) I_(k-2) + 2 A_(k-1,k) I_(k-1)   (A_jk = A(layer j <- layer k)).
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
f = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'data', 'rows', 'jtgump_s4301.txt')
res = {}; pers = {}
for l in open(f):
    if not l.startswith('JT ') or ' lag 0 ' not in l: continue
    t = l.split(); parts = l.split(' | ')
    tab = lambda s: {int(x.split(':')[0]): float(x.split(':')[1]) for x in s.split() if ':' in x and x.split(':')[0].isdigit()}
    dead, alive = tab(parts[3]), tab(parts[4])
    res[(t[1], t[2])] = (dead[3] + alive[2] - dead[5] - alive[5], dead[3], alive[2], dead[5] + alive[5])
    qd, qa = tab(parts[1]), tab(parts[2])           # P(q alive | c dead, S), P(q alive | c alive, S)
    k = int(t[1].split('<-')[0])                    # the reader's own persistence: P(exactly 3 live neighbours, q included)
    pers[(k, t[2])] = dead[3] * (1 - qd[3]) + dead[2] * qd[2] + alive[3] * (1 - qa[3]) + alive[2] * qa[2]
print(f'{"link":6s} | {"A, all":>8s} {"birth":>7s} {"surv":>7s} {"crowd":>7s} | {"A, low":>8s} {"birth":>7s} {"surv":>7s} {"crowd":>7s}')
for cls in ['0<-0', '0<-1', '0<-2', '1<-0', '1<-1', '1<-2', '1<-3', '2<-0', '2<-1', '2<-2', '2<-3', '2<-4', '3<-1', '3<-2', '3<-3', '3<-4', '3<-5', '4<-2', '4<-3', '4<-4', '4<-5', '4<-6', '5<-3', '5<-4', '5<-5', '5<-6']:
    a, b = res.get((cls, 'all')), res.get((cls, 'low'))
    if a: print(f'{cls:6s} | {a[0]:+8.4f} {a[1]:7.4f} {a[2]:7.4f} {a[3]:7.4f} | {b[0]:+8.4f} {b[1]:7.4f} {b[2]:7.4f} {b[3]:7.4f}')
# the full first-passage sum: I = a + B I, a_k = (face cells reading a layer-k cell) x A(0 <- k), B_kj = (layer-j cells
# reading a layer-k cell) x A(j <- k) for j >= 1, plus the cell's own persistence s_k = P(it has exactly 3 live
# neighbours) on the diagonal; layers deeper than the diagnostics reach take layer 5's coefficients.
import numpy as np
NREAD = {-2: 1, -1: 2, 0: 6, 1: 2, 2: 1}          # layer j = k + d cells reading one layer-k cell (T1)
for z in ('all', 'low'):
    K = 14
    def Acoef(j, k):
        jj, kk = j, k
        while (f'{jj}<-{kk}', z) not in res and jj > 1: jj -= 1; kk -= 1
        return res[(f'{jj}<-{kk}', z)][0]
    def selfs(k):
        kk = min(k, 5); return pers[(kk, z)]
    a = np.zeros(K + 1); B = np.zeros((K + 1, K + 1))
    for k in range(1, K + 1):
        if k <= 2: a[k] = NREAD[-k] * Acoef(0, k)
        for d, m in NREAD.items():
            j = k + d
            if 1 <= j <= K: B[k, j] += m * Acoef(j, k)
        B[k, k] += selfs(k)
    Ifull = np.linalg.solve(np.eye(K) - B[1:, 1:], a[1:])
    print(f'first-passage importance, all walks ({z}): ' + '  '.join(f'I_{k + 1} = {v:+.5f}' for k, v in enumerate(Ifull[:7])))
    print('   relative to layer 2: ' + '  '.join(f'{k + 1}: {v / Ifull[1]:+.3f}' for k, v in enumerate(Ifull[:7])) + f'   (persistence s_1..s_5: ' + ' '.join(f'{pers[(k, z)]:.3f}' for k in range(1, 6)) + ')')
for z in ('all', 'low'):
    A = lambda j, k: res[(f'{j}<-{k}', z)][0]
    I = {1: 2 * A(0, 1)}; I[2] = A(0, 2) + 2 * A(1, 2) * I[1]
    for k in (3, 4, 5, 6): I[k] = A(k - 2, k) * I[k - 2] + 2 * A(k - 1, k) * I[k - 1]
    print(f'importance of a cell\'s state by layer ({z}): ' + '  '.join(f'I_{k} = {v:+.5f}' for k, v in I.items()))
    print(f'   relative to layer 2: ' + '  '.join(f'{k}: {v / I[2]:+.3f}' for k, v in I.items()) + f';  links of a layer-4 cell: I_2 + 2 I_3 (weighted) = {I[4]:+.5f}')
# first arrival: the face's mean answer to one more live cell in layer k, at the first generation it can arrive
# (the shortest walks only: products of the mean answers along them)
print('first arrival of a flip at the face (shortest walks; generations 1, 1, 2, 2, 3, 3 for layers 1..6):')
for z in ('all', 'low'):
    A = lambda j, k: res[(f'{j}<-{k}', z)][0]
    R = {1: 2 * A(0, 1), 2: A(0, 2)}
    R[3] = A(1, 3) * R[1] + 2 * A(2, 3) * R[2]; R[4] = A(2, 4) * R[2]
    R[5] = A(3, 5) * R[3] + 2 * A(4, 5) * R[4]; R[6] = A(4, 6) * R[4]
    print(f'   {z}: ' + '  '.join(f'layer {k}: {v:+.5f}' for k, v in R.items()))
