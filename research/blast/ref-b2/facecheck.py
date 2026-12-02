#!/usr/bin/env python3
"""ref-b2: b2drift PROOF.md section 2's table (ln tau and the best return-set certificate on two small faces),
recomputed with independent code (face graph from reference/oracle.py's offsets).

  facecheck.py H K D Tmax    wrapped face (H,K),(0,D) of the one-layer dice surrogate at (11/25, 21/50):
                             ln tau of the quasi-stationary law, and for T = 1..Tmax the best set certificate
                             beta_T = max_G min_{x in G} P^T(x, G) (peeling: exact for this max-min, P^T(x, G) is
                             increasing in G), certified ln tau = -ln(1 - beta_T^(1/T)) (b2drift Lemma C)
"""
import sys, math
import numpy as np
import tubegame


def face(H, K, D):
    def red(o, a, b):
        q, a2 = divmod(a, H)
        return (o, a2, (b - q * K) % D)
    cells = [(o, a, b) for a in range(H) for b in range(D) for o in range(3)]
    ix = {c: i for i, c in enumerate(cells)}
    nb = []
    for (o, a, b) in cells:
        p = tubegame.cell(o, a, b)
        lst = []
        for off in tubegame.oracle.offsets(o):
            if sum(off) == 0:
                q = tuple(p[i] + off[i] for i in range(3))
                lst.append(ix[red(*tubegame.ident(q))])
        nb.append(lst)
    return nb


def kernel(nb):
    a = tubegame.rates()
    af = np.array([[float(v) for v in row] for row in a])
    A = len(nb)
    N = 1 << A
    xs = np.arange(N)
    bits = (xs[:, None] >> np.arange(A)[None, :]) & 1
    k = np.zeros((N, A), int)
    for i, l in enumerate(nb):
        for j in l:
            k[:, i] += bits[:, j]
    p = af[bits, k]                                     # N x A alive probabilities
    K = np.ones((N, N))
    for i in range(A):
        K *= np.where(bits[None, :, i] == 1, p[:, i][:, None], 1 - p[:, i][:, None])
    return K


def main(H, K_, D, Tmax):
    nb = face(H, K_, D)
    K = kernel(nb)
    N = K.shape[0]
    Q = K[1:, 1:]
    kill = K[1:, 0]
    mu = np.ones(N - 1) / (N - 1)
    for _ in range(20000):
        nu = mu @ Q; nu /= nu.sum()
        if np.abs(nu - mu).max() < 1e-16:
            mu = nu; break
        mu = nu
    lt = -math.log(float(mu @ kill))
    print(f'face ({H},{K_}),(0,{D}), {len(nb)} cells: ln tau = {lt:.4f}')
    PT = np.eye(N)
    for T in range(1, Tmax + 1):
        PT = PT @ K
        M = PT[1:, 1:]                                  # non-empty states only
        alive = np.ones(N - 1, bool)
        s = M.sum(1)                                    # s(x) = P^T(x, G), G = all non-empty states
        best = -1.0
        for _ in range(N - 1):
            idx = np.where(alive)[0]
            j = idx[np.argmin(s[idx])]
            best = max(best, s[j])
            alive[j] = False
            s -= M[:, j]
        cert = -math.log(1 - best ** (1 / T))
        print(f'  T={T}: beta_T = {best:.6f}, certified ln tau = {cert:.3f} ({100 * cert / lt:.0f}% of ln tau)')


if __name__ == '__main__':
    main(*[int(a) for a in sys.argv[1:5]])
