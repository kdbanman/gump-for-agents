#!/usr/bin/env python3
"""Common definitions for blast/b2tube: the one-layer dice surrogate S on tubes (1,K),(0,L).

Cells are indexed 3*b + o (unit b = 0..L-1, orientation o = 0,1,2 = X,Y,Z), neighbour lists with multiplicity are
taken from research/blast/rigour/geom.py (torus(1, K, L)), the alive probabilities a(s,k) are exact rationals:
a(s,k) = P(rule B45/S345 fires on k + b),  b = Bin(2, 11/25) + Bin(1, 21/50).
"""
import os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'rigour'))
import geom

R1, R2 = Fr(11, 25), Fr(21, 50)
DEN = 31250                      # 25*25*50: every a(s,k) is an integer over DEN


def coin_law():
    pb = [Fr(0)] * 4
    for c1 in (0, 1):
        for c2 in (0, 1):
            for c3 in (0, 1):
                w = (R1 if c1 else 1 - R1) * (R1 if c2 else 1 - R1) * (R2 if c3 else 1 - R2)
                pb[c1 + c2 + c3] += w
    return pb


def alive_table():
    """a[s][k], k = 0..6, exact Fractions"""
    pb = coin_law()
    a = [[Fr(0)] * 7 for _ in range(2)]
    for k in range(7):
        for b in range(4):
            n = k + b
            if n in (4, 5):
                a[0][k] += pb[b]
            if n in (3, 4, 5):
                a[1][k] += pb[b]
    return a


A = alive_table()
ANUM = [[int(x * DEN) for x in row] for row in A]      # integer numerators over DEN
assert all(Fr(n, DEN) == x for rn, rx in zip(ANUM, A) for n, x in zip(rn, rx))


def tube(K, L):
    nb, m = geom.torus(1, K, L)
    assert all(mm == (2, 1) for mm in m)
    return nb


if __name__ == '__main__':
    for s in (1, 0):
        print('a(%d,k) =' % s, ' '.join('%d/%d' % (n, DEN) for n in ANUM[s]), ' = ', ' '.join('%.4f' % float(x) for x in A[s]))
    for K in (0, 1):
        nb = tube(K, 6)
        print('tube (1,%d),(0,6): neighbours of unit 2 (cells 6,7,8):' % K, nb[6], nb[7], nb[8])
