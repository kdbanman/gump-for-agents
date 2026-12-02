#!/usr/bin/env python3
"""The lead's own check of one statement of the other session's `price` study: "a face's lifetime is very nearly that
of its population chain". Gump itself on the octahedral hull (no coins), written from docs/AUTOMATON.md and
reference/oracle.py, sharing no code with that session or its referee.

  run:  lead_popchain.py run R SEED GENERATIONS OUT.npy   counts K[n, m] = face-generations in which a face with n
        live cells has m the generation after, over all eight faces of 512 hulls, from age 201 on; a life starts
        from a soup of density 0.35 and ends at the first generation at which any face is empty.
  fit:  lead_popchain.py fit OUT.npy [OUT.npy …]          ln tau three ways: direct (face-generations / deaths);
        the boundary formula sum_n pi(n) K(n, 0) with pi the measured law of n (exact by construction); and the
        population chain's own quasi-stationary death rate (K row-normalised, absorbed at 0), with a jackknife over
        the files.
"""
import sys, math, itertools
import numpy as np


def run(R, SEED, GENS, OUT):
    W = 8; NH = 64 * W

    def offsets(axis):
        b, c = [i for i in range(3) if i != axis]
        out = []
        for sb in (2, -2):
            for sc in (2, -2):
                o = [0, 0, 0]; o[b] = sb; o[c] = sc; out.append(tuple(o))
        for sa in (1, -1):
            for t in (b, c):
                for st in (1, -1):
                    o = [0, 0, 0]; o[axis] = sa; o[t] = st; out.append(tuple(o))
        return out

    cells = [p for p in itertools.product(range(-R, R + 1), repeat=3)
             if sum(abs(v) for v in p) <= R and sum(v % 2 for v in p) == 1]
    idx = {p: i for i, p in enumerate(cells)}; n = len(cells)
    assert n == {9: 510, 11: 876}[R]
    nb = np.full((n, 12), n, np.int64)
    for p, i in idx.items():
        axis = [v % 2 for v in p].index(1)
        for j, o in enumerate(offsets(axis)):
            nb[i, j] = idx.get((p[0] + o[0], p[1] + o[1], p[2] + o[2]), n)
    dirs = list(itertools.product((1, -1), repeat=3))
    faces = [np.array([i for p, i in idx.items() if d[0] * p[0] + d[1] * p[1] + d[2] * p[2] == R]) for d in dirs]
    A = len(faces[0]); assert A == {9: 45, 11: 63}[R]
    rng = np.random.default_rng(SEED)
    pack = lambda b: np.packbits(b, axis=1, bitorder="little").view(np.uint64)
    S = np.zeros((n + 1, W), np.uint64); S[:n] = pack(rng.random((n, NH)) < 0.35)
    age = np.zeros(NH, np.int64)
    pops = lambda: np.array([np.unpackbits(S[f].view(np.uint8), axis=1, bitorder="little").sum(0, dtype=np.int64) for f in faces])
    K = np.zeros((A + 1, A + 1), np.int64)
    P = pops()
    for g in range(GENS):
        G = S[nb]
        b1 = np.zeros((n, W), np.uint64); b2 = b1.copy(); b4 = b1.copy(); b8 = b1.copy()
        for j in range(12):
            x = G[:, j]
            c1 = b1 & x; b1 ^= x
            c2 = b2 & c1; b2 ^= c1
            c4 = b4 & c2; b4 ^= c2
            b8 |= c4
        S[:n] = (b4 & ~b2 & ~b8) | (S[:n] & b1 & b2 & ~b4 & ~b8)
        Q = pops()
        ok = age >= 201                  # the step from a counted generation
        np.add.at(K, (P[:, ok].ravel(), Q[:, ok].ravel()), 1)
        age += 1
        dead = np.nonzero((Q == 0).any(0))[0]
        if len(dead):
            soup = rng.random((n, len(dead))) < 0.35
            for k, h in enumerate(dead):
                w, b = divmod(int(h), 64); bit = np.uint64(1) << np.uint64(b)
                S[:n, w] = (S[:n, w] & ~bit) | (soup[:, k].astype(np.uint64) << np.uint64(b))
                age[h] = 0
            Q = pops()
        P = Q
    np.save(OUT, K)
    print(f"R {R} seed {SEED} gens {GENS}: face-generations {K.sum()} deaths {K[1:, 0].sum()} "
          f"lntau {math.log(K[1:].sum() / K[1:, 0].sum()):.4f}")


def three(K):
    Kp = K[1:].astype(float)             # rows n >= 1
    expo = Kp.sum(); deaths = Kp[:, 0].sum()
    direct = math.log(expo / deaths)
    pi = Kp.sum(1) / expo; rows = Kp / np.maximum(Kp.sum(1, keepdims=True), 1)
    boundary = -math.log(float(pi @ rows[:, 0]))
    T = rows[:, 1:]                      # the chain restricted to n >= 1
    v = pi.copy()
    for _ in range(200000):
        w = v @ T; lam = w.sum(); w /= lam
        if np.abs(w - v).max() < 1e-15 * v.max():
            break
        v = w
    chain = -math.log(1 - lam)
    return direct, boundary, chain, int(deaths)


def fit(files):
    Ks = [np.load(f) for f in files]
    d, b, c, deaths = three(sum(Ks))
    print(f"{len(files)} files, deaths {deaths}: ln tau direct {d:.4f} +- {1 / math.sqrt(deaths):.4f}; boundary formula {b:.4f}; "
          f"population chain {c:.4f}; chain minus direct {c - d:+.4f}", end="")
    if len(Ks) > 1:
        jk = []
        for i in range(len(Ks)):
            dd, _, cc, _ = three(sum(Ks[:i] + Ks[i + 1:])); jk.append(cc - dd)
        k = len(jk); m = sum(jk) / k
        print(f" +- {math.sqrt((k - 1) / k * sum((x - m) ** 2 for x in jk)):.4f} (jackknife over files)")
    else:
        print()


if sys.argv[1] == "run":
    run(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
else:
    fit(sys.argv[2:])
