#!/usr/bin/env python3
"""The lead's own check of the face-death review's lifetimes: the four-layer chain at 45 cells, written from the
definitions in REVIEW-blast-facedeath.md section 1 and docs/AUTOMATON.md, sharing no code with fd.c, sk.c or the
other session's programs.

The hull is the cells (exactly one odd coordinate) with |x|+|y|+|z| <= R; cells outside it are dead. Each generation
every cell takes gump's rule (B45/S345 on the 12 neighbours of reference/oracle.py) except the cells of N (depth >= 4
under the watched face (+,+,+) and >= 3 under each of the other seven), which take a fresh independent coin. 512
hulls, bit-sliced in numpy. A life starts from a soup of density 0.35 and ends at the first generation at which any
of the eight faces is empty; hull-generations are counted from age 201; a death is a counted generation at which the
watched face is empty. Prints ln tau = ln(counted hull-generations / deaths) and its counting error.

It also counts the live coins of N, cell by cell, at lags 1 to 6 before every death, before every fall B of the
review (the face at 22 or more cells at t - 1 and at 14 or fewer at t, both generations counted; 45 cells only) and,
as a control, in every counted hull at every 64th generation; lag k is the coins standing in N in the state of
generation t - k. Printed per depth: mean coin minus bias in units of 1e-4, with z.

usage: lead_chain.py R MODE SEED GENERATIONS      MODE: gump | a number b (every coin of N at bias b) | shift:d
  LEAD_DO=4 ... 9 1 SEED GENERATIONS: the six cells under four real layers of all eight faces, held alive
  python3 research/audit/blastdeath/lead_chain.py 9 gump 1 300000
"""
import os, sys, math, itertools
import numpy as np

R = int(sys.argv[1]); MODE = sys.argv[2]; SEED = int(sys.argv[3]); GENS = int(sys.argv[4])
W = 8                                   # 8 words of 64 bits = 512 hulls
NH = 64 * W
# gump's mean density by depth under a face (the review's section 1; from the earlier reviewer's blastskin/dens/)
DENS = {9: {4: 0.41676, 5: 0.41678, 6: 0.41448},
        11: {4: 0.41655, 5: 0.41565, 6: 0.41564, 7: 0.41655, 8: 0.41490}}[R]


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
idx = {p: i for i, p in enumerate(cells)}
n = len(cells)
assert {9: 510, 11: 876}[R] == n, n
nb = np.full((n, 12), n, np.int64)      # index n = a row that is always dead
for p, i in idx.items():
    axis = [v % 2 for v in p].index(1)
    for j, o in enumerate(offsets(axis)):
        nb[i, j] = idx.get((p[0] + o[0], p[1] + o[1], p[2] + o[2]), n)
dirs = list(itertools.product((1, -1), repeat=3))


def depth(p, d):
    return (R - (d[0] * p[0] + d[1] * p[1] + d[2] * p[2])) // 2


faces = [np.array([i for p, i in idx.items() if depth(p, d) == 0]) for d in dirs]
assert all(len(f) == {9: 45, 11: 63}[R] for f in faces)
DO = int(os.environ.get("LEAD_DO", "3"))   # real layers kept under the other seven faces (4: the six-cell core)
N = [i for p, i in idx.items() if depth(p, dirs[0]) >= 4 and all(depth(p, d) >= DO for d in dirs[1:])]
Ndepth = np.array([depth(cells[i], dirs[0]) for i in N])
assert DO != 3 or len(N) == {9: 27, 11: 96}[R], len(N)
assert DO != 4 or R != 9 or len(N) == 6, len(N)
N = np.array(N)
if MODE == "gump":
    bias = np.array([DENS[d] for d in Ndepth])
elif MODE.startswith("shift:"):
    bias = np.array([DENS[d] for d in Ndepth]) + float(MODE[6:])
else:
    bias = np.full(len(N), float(MODE))

rng = np.random.default_rng(SEED)


def pack(boolarr):                      # (k, 512) bool -> (k, 8) uint64
    return np.packbits(boolarr, axis=1, bitorder="little").view(np.uint64)


def unpack(words):                      # (8,) uint64 -> (512,) bool
    return np.unpackbits(words.view(np.uint8), bitorder="little").astype(bool)


S = np.zeros((n + 1, W), np.uint64)
S[:n] = pack(rng.random((n, NH)) < 0.35)
age = np.zeros(NH, np.int64)
ONES = ~np.uint64(0)
expo = 0; deaths = 0; lives = 0
LAGS = 6
ring = np.zeros((8, len(N), W), np.uint64); ring[0] = S[N]
acc = {k: np.zeros((LAGS + 1, len(N)), np.int64) for k in ("death", "fallB", "control")}
nev = {"death": 0, "fallB": 0, "control": 0}
HI, LO = (22, 14) if R == 9 else (32, 20)


def facepop():                          # population of the watched face in each hull
    return np.unpackbits(S[faces[0]].view(np.uint8), axis=1, bitorder="little").sum(0, dtype=np.int64)


def tally(kind, mask_bool, T):
    m = int(mask_bool.sum())
    if not m:
        return
    nev[kind] += m
    E = pack(mask_bool[None, :])[0]
    for k in range(1, LAGS + 1):
        acc[kind][k] += np.unpackbits((ring[(T - k) % 8] & E).view(np.uint8), axis=1).sum(1, dtype=np.int64)


Fprev = facepop()
for g in range(GENS):
    G = S[nb]                           # (n, 12, W)
    b1 = np.zeros((n, W), np.uint64); b2 = b1.copy(); b4 = b1.copy(); b8 = b1.copy()
    for j in range(12):
        x = G[:, j]
        c1 = b1 & x; b1 ^= x
        c2 = b2 & c1; b2 ^= c1
        c4 = b4 & c2; b4 ^= c2
        b8 |= c4
    n45 = b4 & ~b2 & ~b8
    n3 = b1 & b2 & ~b4 & ~b8
    S[:n] = n45 | (S[:n] & n3)
    S[N] = pack(rng.random((len(N), NH)) < bias[:, None])
    T = g + 1
    ring[T % 8] = S[N]
    age += 1
    empty = [~np.bitwise_or.reduce(S[f], axis=0) for f in faces]
    counted = age >= 201
    expo += int(counted.sum())
    e0 = unpack(empty[0])
    deaths += int((e0 & counted).sum())
    Fnow = facepop()
    tally("death", e0 & counted, T)
    tally("fallB", (Fprev >= HI) & (Fnow <= LO) & (age >= 202), T)
    if T % 64 == 0:
        tally("control", age >= 208, T)
    Fprev = Fnow
    anyempty = empty[0]
    for e in empty[1:]:
        anyempty = anyempty | e
    if anyempty.any():
        dead = np.nonzero(unpack(anyempty))[0]
        lives += len(dead)
        soup = rng.random((n, len(dead))) < 0.35
        for k, h in enumerate(dead):
            w, b = divmod(int(h), 64)
            bit = np.uint64(1) << np.uint64(b)
            S[:n, w] = (S[:n, w] & ~bit) | (soup[:, k].astype(np.uint64) << np.uint64(b))
            age[h] = 0
lt = math.log(expo / deaths) if deaths else float("nan")
print(f"R {R} DO {DO} cells of N {len(N)} mode {MODE} seed {SEED} gens {GENS} hulls {NH} counted {expo} deaths {deaths} lives {lives} "
      f"lntau {lt:.4f} +- {1 / math.sqrt(max(deaths, 1)):.4f}")
old = np.sort(age[age > 30000])        # a life lasts about 2,300 generations: an older hull is frozen or cycling
print(f"hulls older than 30000 generations at the end: {len(old)} {old.tolist()[:20]}")
for kind in ("death", "fallB", "control"):
    m = nev[kind]
    print(f"coins before {kind}: events {m}")
    if not m:
        continue
    for d in sorted(set(Ndepth)):
        sel = Ndepth == d
        nc = int(sel.sum()); p = float(bias[sel].mean())
        row = []
        for k in range(1, LAGS + 1):
            c = int(acc[kind][k][sel].sum())
            dev = c / (nc * m) - p
            z = dev / math.sqrt(max(p * (1 - p), 1e-12) / (nc * m))
            row.append(f"lag{k} {1e4 * dev:+.1f} ({z:+.1f}) c={c}")
        print(f"  depth {d} cells {nc} bias {p:.5f}: " + "; ".join(row))
        l1 = np.array([sum(abs(v) for v in cells[i]) for i in N])
        for r in sorted(set(l1[sel])):  # the same, split by the cell's distance |x|+|y|+|z| from the hull's centre
            sub = sel & (l1 == r)
            if sub.sum() == sel.sum():
                continue
            row = []
            for k in range(1, LAGS + 1):
                c = int(acc[kind][k][sub].sum())
                dev = c / (int(sub.sum()) * m) - p
                row.append(f"lag{k} {1e4 * dev:+.1f} ({dev / math.sqrt(max(p * (1 - p), 1e-12) / (int(sub.sum()) * m)):+.1f})")
            print(f"    of them the {int(sub.sum())} at |p| = {r}: " + "; ".join(row))
