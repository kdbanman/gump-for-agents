#!/usr/bin/env python3
"""The importance sum of answer.py for the 2D relative, from a TOY_JT run of toy4.c without coins.

    python3 research/blast/four/toyanswer.py FILE

A(row j <- row k): the rule's mean answer of a row-j cell to one more live neighbour in row k (TJT lines).
I = a + B I: a_k = A(0 <- k) for k = 1, 2 (an edge cell reads one cell of each); B_kj = (row-j cells reading a row-k
cell) x A(j <- k), with the cell's own persistence on the diagonal; rows deeper than 7 take row 7's coefficients.
"""
import sys
import numpy as np
A = {}; self_ = {}; delta = {}
for l in open(sys.argv[1]):
    if l.startswith('TJT'):
        t = l.split(); A[(int(t[2]), t[4])] = float(t[10]); delta[(int(t[2]), t[4])] = float(t[12]); self_[int(t[2])] = float(t[14])
def a_(j, link): return A[(min(j, 7), link)]
K = 16; a = np.zeros(K + 1); B = np.zeros((K + 1, K + 1))
a[1] = a_(0, 'down1'); a[2] = a_(0, 'down2')
for k in range(1, K + 1):
    for j, link in ((k - 1, 'down1'), (k - 2, 'down2'), (k + 1, 'up1'), (k + 2, 'up2')):
        if 1 <= j <= K: B[k, j] += a_(j, link)
    B[k, k] += 2 * a_(k, 'row+-1') + 2 * a_(k, 'row+-2') + self_[min(k, 7)]
I = np.linalg.solve(np.eye(K) - B[1:, 1:], a[1:])
print('answers A: edge row <- row 1 %+.4f, <- row 2 %+.4f; row 3 <- row 4 %+.4f, <- row 5 %+.4f, in-row %+.4f, %+.4f; persistence %.3f' % (a[1], a[2], a_(3, 'down1'), a_(3, 'down2'), a_(3, 'row+-1'), a_(3, 'row+-2'), self_[3]))
print('delta (edge row <- row 1, 2; row 2 <- row 3, 4): %+.4f %+.4f %+.4f %+.4f' % (delta[(0, 'down1')], delta[(0, 'down2')], delta[(2, 'down1')], delta[(2, 'down2')]))
print('importance of a cell\'s state by row, all walks: ' + '  '.join(f'I_{k + 1} = {v:+.5f}' for k, v in enumerate(I[:7])))
print('   relative to row 2: ' + '  '.join(f'{k + 1}: {v / I[1]:+.3f}' for k, v in enumerate(I[:7])))
up = {1: a[1]}; up[2] = a[2] + a_(1, 'down1') * up[1]
for k in range(3, 8): up[k] = a_(k - 2, 'down2') * up[k - 2] + a_(k - 1, 'down1') * up[k - 1]
print('   upward walks only, relative to row 2: ' + '  '.join(f'{k}: {v / up[2]:+.3f}' for k, v in up.items()))
