#!/usr/bin/env python3
"""Outside referee's simulations for research/blast/b2free/PROOF.md.  Own code.

  sim.py oracle L rho1 rho2 NDEATHS [seed]   the line driven LITERALLY by reference/oracle.py: every generation the
                                 torus H = 2L is rebuilt (line state, fresh coins on the 3L cells beneath, all else
                                 dead), oracle.step is called, the line is read off.  Mean lifetime from the full
                                 line over NDEATHS deaths against the exact E_full T of chain.py (linear system).
  sim.py big L eps R N [seed]    plain simulation of the closed form at a larger L, R replicas x N generations from
                                 the full line, equal densities rho = (1-eps)^(1/3); and of the percolation chain;
                                 deaths observed against the number Theorem 1 allows (R N (2 eps)^L (1 + L/4)).
"""
import sys, os, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geom, chain
oracle = geom.oracle


def cmd_oracle(L, r1, r2, nd, seed=3):
    H = 2 * L
    assert L != 4
    geom.FAMILY = geom.is_line
    cells = geom.line_cells(L); roles = geom.classify(cells, L)
    ok, prob, _ = geom.realised(cells, geom.is_line, geom.canon_torus(H))
    assert ok, prob
    ct = geom.canon_torus(H)
    m = oracle.masks(H)
    li = tuple(np.array([ct(p) for p in cells]).T)
    c1 = tuple(np.array([ct(q) for r in roles for q in r["coin1"]]).T)
    c2 = tuple(np.array([ct(q) for r in roles for q in r["coin2"]]).T)
    rng = np.random.default_rng(seed)
    lifetimes = []; steps = 0
    while len(lifetimes) < nd:
        x = np.ones(L, np.int8); t = 0
        while x.any():
            h = np.zeros((H, H, H), np.int8)
            h[li] = x
            h[c1] = rng.random(2 * L) < r1
            h[c2] = rng.random(L) < r2
            x = oracle.step(h, m)[li]; t += 1
        lifetimes.append(t); steps += t
    lt = np.array(lifetimes, float)
    M = chain.kernel_product(L, chain.alive_by_s_line(r1, r2))
    Q = M[1:, 1:]
    e = np.linalg.solve(np.eye(Q.shape[0]) - Q, np.ones(Q.shape[0]))[-1]
    mu, oml, _ = chain.qsd(M)
    se = lt.std(ddof=1) / math.sqrt(nd)
    print(f"line L={L} rho=({r1},{r2}) on the oracle's torus H={H}: {nd} deaths in {steps} oracle generations; "
          f"mean lifetime from the full line {lt.mean():.2f} +- {se:.2f} (s.e.); exact E_full T = {e:.2f}; "
          f"z = {(lt.mean() - e) / se:+.2f};  exact tau (quasi-stationary) = {1 / oml:.2f}")


def cmd_big(L, eps, R, N, seed=5):
    rng = np.random.default_rng(seed)
    r = (1 - eps) ** (1 / 3)
    allowed = R * N * (2 * eps) ** L * (1 + L / 4)
    for name in ("line (gump's coins, rho1 = rho2 = %.5f)" % r, "percolation chain (open w.p. %.2f)" % (1 - eps)):
        x = np.ones((R, L), np.int8); alive = np.ones(R, bool); deaths = 0; minpop = L
        for t in range(N):
            s = x + np.roll(x, 1, axis=1) + np.roll(x, -1, axis=1)
            if name.startswith("line"):
                b = (rng.random((R, L)) < r).astype(np.int8) + (rng.random((R, L)) < r) + (rng.random((R, L)) < r)
                x = (s + b >= 4).astype(np.int8)
            else:
                x = ((rng.random((R, L)) < 1 - eps) & (s >= 1)).astype(np.int8)
            pop = x.sum(1)
            dead_now = alive & (pop == 0)
            deaths += int(dead_now.sum()); alive &= ~dead_now
            if alive.any(): minpop = min(minpop, int(pop[alive].min()))
        print(f"L={L} eps={eps}: {name}: {R} replicas x {N} generations from the full ring: deaths {deaths} "
              f"(Theorem 1 / Proposition 2 allow at most {allowed:.1f} in expectation); smallest population seen {minpop}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "oracle": cmd_oracle(int(a[1]), float(a[2]), float(a[3]), int(a[4]), *(int(v) for v in a[5:]))
    elif a[0] == "big": cmd_big(int(a[1]), float(a[2]), int(a[3]), int(a[4]), *(int(v) for v in a[5:]))


def cmd_kernel(L, r1, r2):
    """The whole kernel from the oracle: every (state, coin pattern) of the line on the torus H = 2L through
    oracle.step, weighted by the coin law, against chain.kernel_product (the closed form).  2^(4L) oracle steps."""
    H = 2 * L
    geom.FAMILY = geom.is_line
    cells = geom.line_cells(L); roles = geom.classify(cells, L)
    ok, prob, _ = geom.realised(cells, geom.is_line, geom.canon_torus(H)); assert ok
    ct = geom.canon_torus(H); m = oracle.masks(H)
    li = tuple(np.array([ct(p) for p in cells]).T)
    coins = [ct(q) for r in roles for q in r["coin1"]] + [ct(q) for r in roles for q in r["coin2"]]
    cidx = tuple(np.array(coins).T)
    w1 = np.array([r1] * (2 * L) + [r2] * L)
    P = np.zeros((1 << L, 1 << L))
    for xi in range(1 << L):
        x = np.array([(xi >> j) & 1 for j in range(L)], np.int8)
        for ci in range(1 << (3 * L)):
            c = np.array([(ci >> j) & 1 for j in range(3 * L)], np.int8)
            h = np.zeros((H, H, H), np.int8); h[li] = x; h[cidx] = c
            y = oracle.step(h, m)[li]
            P[xi, int(sum(int(v) << j for j, v in enumerate(y)))] += float(np.prod(np.where(c == 1, w1, 1 - w1)))
    M = chain.kernel_product(L, chain.alive_by_s_line(r1, r2))
    print(f"line L={L} rho=({r1},{r2}): kernel summed over all {1 << (4 * L)} (state, coin pattern) pairs through "
          f"oracle.step on the torus H={H} against the closed-form kernel: max |difference| = {np.abs(P - M).max():.2e}")


def cmd_fast(L, r1, r2, R, seed=9):
    """Closed-form simulation, R replicas run to death from the full line: mean lifetime against exact E_full T."""
    rng = np.random.default_rng(seed)
    x = np.ones((R, L), np.int8); T = np.zeros(R, np.int64); alive = np.ones(R, bool); t = 0
    while alive.any():
        t += 1
        xa = x[alive]
        s = xa + np.roll(xa, 1, axis=1) + np.roll(xa, -1, axis=1)
        n = xa.shape[0]
        b = (rng.random((n, L)) < r1).astype(np.int8) + (rng.random((n, L)) < r1) + (rng.random((n, L)) < r2)
        xn = (s + b >= 4).astype(np.int8)
        x[alive] = xn
        idx = np.flatnonzero(alive)
        died = idx[xn.sum(1) == 0]
        T[died] = t; alive[died] = False
    M = chain.kernel_product(L, chain.alive_by_s_line(r1, r2))
    Q = M[1:, 1:]
    e = np.linalg.solve(np.eye(Q.shape[0]) - Q, np.ones(Q.shape[0]))[-1]
    se = T.std(ddof=1) / math.sqrt(R)
    print(f"closed form L={L} rho=({r1},{r2}): {R} deaths; mean lifetime from the full line {T.mean():.2f} +- {se:.2f}; "
          f"exact E_full T = {e:.2f}; z = {(T.mean() - e) / se:+.2f}")


if __name__ == "__main__" and sys.argv[1] == "kernel":
    cmd_kernel(int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]))
if __name__ == "__main__" and sys.argv[1] == "fast":
    cmd_fast(int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]))
