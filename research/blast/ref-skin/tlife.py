#!/usr/bin/env python3
"""ref-skin: the lifetime of the face of the Lean wrapped skin `ofTorus H K D d` (d real layers modulo the period
lattice (H,K),(0,D) in the basis E1 = (2,-2,0), E2 = (2,0,-2); coin layers d and d+1 with biases p_d, p_{d+1}), in
the protocol of density/slab.c (soup 0.35, 200 generations of ageing, tau = exposure / deaths of the face).
The slab rows' torus (H,K),(0,D) in cube units (x, y, -x-y) is this one under p -> sigma(-p), sigma the cyclic
permutation of the axes (it maps H E1 + K E2 to (2H, 2K, -2H-2K) and D E2 to (0, 2D, -2D)).

  python3 research/blast/ref-skin/tlife.py check H K D d
  python3 research/blast/ref-skin/tlife.py run H K D d GENS SEED p_d p_{d+1}
"""
import os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from skin_ref import tclass, orient, oracle, TorusStepper  # noqa: E402
from wrapped_still import layer  # noqa: E402
from clife import W, L, pack, unpack  # noqa: E402


class TLanes:
    def __init__(self, H, K, D, d, mutant=False):
        self.real = [p for j in range(d) for p in layer(H, D, j)]
        self.coin = layer(H, D, d) + layer(H, D, d + 1)
        self.A, self.M, self.F = len(self.real), len(self.coin), 3 * H * D
        idx = {tclass(p, H, K, D): i for i, p in enumerate(self.real)}
        idx.update({tclass(p, H, K, D): self.A + j for j, p in enumerate(self.coin)})
        assert len(idx) == self.A + self.M
        dead = self.A + self.M
        nb = []
        for p in self.real:
            row = []
            for o in oracle.offsets(orient(p)):
                q = tuple(p[i] + o[i] for i in range(3))
                row.append(idx.get(tclass(q, H, K, D), dead) if sum(q) <= 1 else dead)
            nb.append(row)
        if mutant:
            i = max(range(self.F), key=lambda i: sum(v < self.A for v in nb[i]))
            k = [k for k in range(12) if nb[i][k] < self.A]
            nb[i][k[0]] = next(v for v in range(self.A) if v not in nb[i])
        self.nb = np.array(nb)
        self.H, self.K, self.D, self.d = H, K, D, d

    def step(self, S):
        G = S[self.nb]
        c0 = np.zeros((self.A, W), np.uint64); c1 = c0.copy(); c2 = c0.copy(); c3 = c0.copy()
        for k in range(12):
            t = G[:, k, :]
            n0 = c0 ^ t; t = c0 & t; c0 = n0
            n1 = c1 ^ t; t = c1 & t; c1 = n1
            n2 = c2 ^ t; t = c2 & t; c2 = n2
            c3 = c3 ^ t
        alive = S[:self.A]
        return (~c1 & c2 & ~c3) | (alive & c0 & c1 & ~c2 & ~c3)


def check(H, K, D, d):
    rng = np.random.default_rng(4)
    for mutant in (False, True):
        ln = TLanes(H, K, D, d, mutant)
        st = TorusStepper(H, K, D, d, ln.real, ln.coin)
        S = np.zeros((ln.A + ln.M + 1, W), np.uint64)
        dens = rng.choice([0.1, 0.3, 0.5], size=L)
        xb = rng.random((ln.A, L)) < dens[None, :]
        wb = rng.random((ln.M, L)) < 0.4
        S[:ln.A] = pack(xb); S[ln.A:ln.A + ln.M] = pack(wb)
        Y = unpack(ln.step(S))
        bad = 0
        for j in rng.choice(L, 100, replace=False):
            x = sum(1 << i for i in range(ln.A) if xb[i, j])
            w = sum(1 << i for i in range(ln.M) if wb[i, j])
            bad += st.next(x, w) != sum(1 << i for i in range(ln.A) if Y[i, j])
        print(f"torus {H} {K} {D} {d}{' MUTANT' if mutant else ''}: A={ln.A} M={ln.M}; 100 random lanes against "
              f"oracle.step: {bad} differ", flush=True)


def run(H, K, D, d, gens, seed, p1, p2):
    ln = TLanes(H, K, D, d)
    rng = np.random.default_rng(seed)
    S = np.zeros((ln.A + ln.M + 1, W), np.uint64)
    S[:ln.A] = pack(rng.random((ln.A, L)) < 0.35)
    bias = np.array([p1] * ln.F + [p2] * ln.F)[:, None]
    age = np.zeros(L, np.int64)
    expo = np.zeros(8, np.int64); deaths = np.zeros(8, np.int64)
    grp = np.arange(L) * 8 // L
    t0 = time.time()
    for g in range(1, gens + 1):
        S[ln.A:ln.A + ln.M] = pack(rng.random((ln.M, L)) < bias)
        new = ln.step(S)
        S[:ln.A] = new
        age += 1
        facealive = unpack(np.bitwise_or.reduce(new[:ln.F], axis=0)[None, :])[0]
        counted = age > 200
        np.add.at(expo, grp[counted], 1)
        dead = ~facealive
        np.add.at(deaths, grp[dead & counted], 1)
        if dead.any():
            soup = pack(rng.random((ln.A, L)) < 0.35)
            mask = pack(np.broadcast_to(dead, (1, L)).copy())[0]
            S[:ln.A] = (S[:ln.A] & ~mask) | (soup & mask)
            age[dead] = 0
        if g % 10000 == 0:
            print(f"  gen {g}: deaths {deaths.sum()}, {time.time() - t0:.0f}s", flush=True)
    lt = np.log(expo.sum() / deaths.sum())
    err = np.std(np.log(expo / np.maximum(deaths, 1)), ddof=1) / np.sqrt(8)
    print(f"torus {H} {K} {D} d={d} biases {p1}, {p2} seed {seed}: {gens} x {L} lanes, deaths {deaths.sum()}, "
          f"exposure {expo.sum()}; ln tau = {lt:.4f} +- {err:.4f} (8 groups), Poisson {1 / np.sqrt(deaths.sum()):.4f}")


if __name__ == "__main__":
    a = sys.argv
    if a[1] == "check":
        check(*map(int, a[2:6]))
    else:
        H, K, D, d, gens, seed = map(int, a[2:8])
        run(H, K, D, d, gens, seed, float(a[8]), float(a[9]))
