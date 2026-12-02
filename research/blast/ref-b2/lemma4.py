#!/usr/bin/env python3
"""ref-b2: b2free Lemma 4 checked directly: F_d(z) = sum_m W_d(m) z^m from the definition of abstract trees
(W_d by the shape recursion, truncated at m <= M), against the certificate's f.

  lemma4.py eps z f dmax M
"""
import sys
import numpy as np


def F_values(e, z, dmax, M):
    m = np.arange(M + 1)
    W = np.where(m >= 1, e ** m.astype(float), 0.0)            # W_0
    out = [float((W * z ** m).sum())]
    ec = np.where(m >= 3, e ** m.astype(float), 0.0)            # e^c, c >= 3
    for d in range(1, dmax + 1):
        Q = np.zeros(M + 1); Q[1:M - 1] = W[3:M + 1]            # Q[l] = W_{d-1}(l + 2), l >= 1
        R = np.convolve(ec, Q)[:M + 1]                          # sum_{c>=3, l>=1, c+l=k} e^c Q[l]
        T = np.zeros(M + 1)
        for n in range(1, M + 1):
            T[n] = Q[n] + np.dot(T[1:n][::-1], R[1:n]) if n > 1 else Q[n]
        ends = (m + 1) * e ** m.astype(float)                   # sum over c0 + cr = j of e^j: (j+1) e^j
        W = np.where(m >= 1, e ** m.astype(float), 0.0) + np.convolve(ends, T)[:M + 1]
        W[0] = 0.0
        out.append(float((W * z ** m).sum()))
    return out


if __name__ == '__main__':
    e, z, f, dmax, M = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    F = F_values(e, z, dmax, M)
    print(f'eps={e} z={z} f={f} M={M}: F_d for d = 0..{dmax}: ' + ' '.join(f'{v:.4f}' for v in F[::max(1, dmax // 10)]))
    print('PASS (F_d <= f for all d)' if max(F) <= f else f'FAIL: max F_d = {max(F):.4f}')
