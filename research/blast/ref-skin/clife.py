#!/usr/bin/env python3
"""ref-skin: the lifetime of the face of the Lean hull skin `ofHull R d` ("chain C": d real layers under the face
x+y+z = R, every hull cell at depth d and d+1 a fresh coin of bias p each generation, nothing else alive), in the
protocol of density/slab.c and noisy/nz.c (soup 0.35 on the real cells, 200 generations of ageing, a generation counts
when the age after the step exceeds 200, tau = exposure / deaths of the face; a lane restarts at once after a death).

  python3 research/blast/ref-skin/clife.py check R d             # stepper against oracle.step + mutant
  python3 research/blast/ref-skin/clife.py run R d GENS SEED [p]  # 2048 lanes

Stepper: 2048 lanes bit-packed in 32 uint64 words per cell; neighbour tables from oracle.offsets and the cell sets of
skin_ref.hull_skin; counts by bit-sliced adders. Counts only once it reproduces oracle.step (check).
"""
import os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from skin_ref import hull_skin, orient, oracle, HullStepper  # noqa: E402

W = 32
L = 64 * W


class Lanes:
    def __init__(self, R, d, mutant=False):
        real, coin = hull_skin(R, d)
        self.face = sorted(real[0])
        self.real = self.face + sorted(set().union(*real[1:])) if d > 1 else self.face
        self.coin = sorted(coin[0] | coin[1])
        self.A, self.M = len(self.real), len(self.coin)
        idx = {p: i for i, p in enumerate(self.real)}
        idx.update({p: self.A + j for j, p in enumerate(self.coin)})
        dead = self.A + self.M
        nb = []
        for p in self.real:
            row = [idx.get(tuple(p[i] + o[i] for i in range(3)), dead) for o in oracle.offsets(orient(p))]
            nb.append(row)
        if mutant:                                       # one neighbour of the busiest face cell swapped
            i = max(range(len(self.face)), key=lambda i: sum(v < self.A for v in nb[i]))
            k = [k for k in range(12) if nb[i][k] < self.A]
            nb[i][k[0]] = nb[i][k[1]]
        self.nb = np.array(nb)
        self.F = len(self.face)

    def step(self, S):
        """S: (A + M + 1, W) uint64, coins already written, last row 0. Returns the real rows' next state."""
        G = S[self.nb]                                   # (A, 12, W)
        c0 = np.zeros((self.A, W), np.uint64); c1 = c0.copy(); c2 = c0.copy(); c3 = c0.copy()
        for k in range(12):
            t = G[:, k, :]
            n0 = c0 ^ t; t = c0 & t; c0 = n0
            n1 = c1 ^ t; t = c1 & t; c1 = n1
            n2 = c2 ^ t; t = c2 & t; c2 = n2
            c3 = c3 ^ t
        alive = S[:self.A]
        b45 = ~c1 & c2 & ~c3                             # count 4 or 5
        e3 = c0 & c1 & ~c2 & ~c3                         # count 3
        return b45 | (alive & e3)


def pack(bits):
    """bool (n, L) -> uint64 (n, W), lane j = bit j % 64 of word j // 64."""
    return np.packbits(bits, axis=1, bitorder="little").view(np.uint64).reshape(bits.shape[0], W)


def unpack(words):
    return np.unpackbits(words.view(np.uint8), axis=1, bitorder="little").astype(bool)


def check(R, d):
    rng = np.random.default_rng(3)
    for mutant in (False, True):
        ln = Lanes(R, d, mutant)
        st = HullStepper(R, ln.real, ln.coin)
        S = np.zeros((ln.A + ln.M + 1, W), np.uint64)
        dens = rng.choice([0.1, 0.3, 0.5], size=L)
        xb = rng.random((ln.A, L)) < dens[None, :]
        wb = rng.random((ln.M, L)) < 0.42
        S[:ln.A] = pack(xb); S[ln.A:ln.A + ln.M] = pack(wb)
        Y = unpack(ln.step(S))
        bad = 0
        lanes = rng.choice(L, 150, replace=False)
        for j in lanes:
            x = sum(1 << i for i in range(ln.A) if xb[i, j])
            w = sum(1 << i for i in range(ln.M) if wb[i, j])
            y = st.next(x, w)
            bad += y != sum(1 << i for i in range(ln.A) if Y[i, j])
        print(f"hull {R} {d}{' MUTANT' if mutant else ''}: A={ln.A} M={ln.M}; 150 random (x, w) lanes against "
              f"oracle.step: {bad} differ")


def run(R, d, gens, seed, p=0.42):
    ln = Lanes(R, d)
    rng = np.random.default_rng(seed)
    S = np.zeros((ln.A + ln.M + 1, W), np.uint64)
    S[:ln.A] = pack(rng.random((ln.A, L)) < 0.35)
    age = np.zeros(L, np.int64)
    expo = np.zeros(8, np.int64); deaths = np.zeros(8, np.int64)
    grp = np.arange(L) * 8 // L
    last_change = np.zeros(L, np.int64)
    t0 = time.time()
    HL = 80
    hist = np.zeros((HL, ln.A, W), np.uint64)
    for g in range(1, gens + 1):
        S[ln.A:ln.A + ln.M] = pack(rng.random((ln.M, L)) < p)
        new = ln.step(S)
        changed = unpack(np.bitwise_or.reduce(new ^ S[:ln.A], axis=0)[None, :])[0]
        S[:ln.A] = new
        hist[g % HL] = new
        age += 1
        last_change[changed] = g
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
            last_change[dead] = g
        if g % 5000 == 0:
            print(f"  gen {g}: deaths {deaths.sum()}, exposure {expo.sum()}, {time.time() - t0:.0f}s", flush=True)
    tau_g = expo / np.maximum(deaths, 1)
    lt = np.log(expo.sum() / deaths.sum())
    err = np.std(np.log(tau_g), ddof=1) / np.sqrt(8)
    frozen = int(((gens - last_change) >= 1000).sum())
    print(f"hull {R} d={d} p={p} seed {seed}: {gens} generations x {L} lanes, deaths {deaths.sum()}, exposure "
          f"{expo.sum()}; ln tau = {lt:.4f} +- {err:.4f} (8 groups); lanes unchanged for the last 1000 generations "
          f"(frozen): {frozen}; oldest lane {age.max()}")
    # lanes whose real state has repeated with a period k <= 12 over the last 64 generations (debris-like)
    per = np.zeros(L, np.int64)
    for k in range(12, 0, -1):
        ok = np.ones(L, bool)
        for i in range(64):
            a, b = hist[(gens - i) % HL], hist[(gens - i - k) % HL]
            ok &= ~unpack(np.bitwise_or.reduce(a ^ b, axis=0)[None, :])[0]
        per[ok & (age >= 1000)] = k
    ages = np.sort(age)[::-1]
    print(f"  lanes with age >= 1000 periodic over the last 64 generations: {int((per > 0).sum())} "
          f"(periods {sorted(set(per[per > 0].tolist()))}); ages of the 10 oldest lanes {ages[:10].tolist()}; "
          f"lanes older than 2 tau: {int((age > 2 * expo.sum() / deaths.sum()).sum())}")
    X = unpack(S[:ln.A])
    for j in np.nonzero(per > 0)[0][:5]:
        cells = [ln.real[i] for i in range(ln.A) if X[i, j]]
        pops = {}
        for c in cells:
            pops[sum(c)] = pops.get(sum(c), 0) + 1
        print(f"  periodic lane {j} (period {per[j]}): age {age[j]}, live cells by layer "
              f"{dict(sorted(pops.items(), reverse=True))}: {cells[:40]}")
    for j in np.nonzero((gens - last_change) >= 1000)[0]:
        cells = [ln.real[i] for i in range(ln.A) if X[i, j]]
        pops = {}
        for c in cells:
            pops[sum(c)] = pops.get(sum(c), 0) + 1
        print(f"  frozen lane {j}: age {age[j]}, unchanged since generation {last_change[j]}, live cells by layer "
              f"{dict(sorted(pops.items(), reverse=True))}: {cells}")


def trajcheck(R, d, T=150, seed=5):
    """The run loop's coin writing and stepping against oracle.step along 150-generation trajectories of 3 lanes."""
    ln = Lanes(R, d)
    st = HullStepper(R, ln.real, ln.coin)
    rng = np.random.default_rng(seed)
    S = np.zeros((ln.A + ln.M + 1, W), np.uint64)
    X0 = rng.random((ln.A, L)) < 0.35
    S[:ln.A] = pack(X0)
    lanes = [0, 777, 2047]
    xs = {j: sum(1 << i for i in range(ln.A) if X0[i, j]) for j in lanes}
    bad = 0
    for g in range(T):
        Wb = rng.random((ln.M, L)) < 0.42
        S[ln.A:ln.A + ln.M] = pack(Wb)
        S[:ln.A] = ln.step(S)
        Y = unpack(S[:ln.A])
        for j in lanes:
            w = sum(1 << i for i in range(ln.M) if Wb[i, j])
            xs[j] = st.next(xs[j], w)
            bad += xs[j] != sum(1 << i for i in range(ln.A) if Y[i, j])
    pops = {j: bin(xs[j]).count("1") for j in lanes}
    print(f"hull {R} {d}: {T} generations x 3 lanes, lane stepper against oracle.step: {bad} differing states; "
          f"final populations {pops}")


if __name__ == "__main__":
    if sys.argv[1] == "traj":
        trajcheck(int(sys.argv[2]), int(sys.argv[3])); sys.exit()
    if sys.argv[1] == "check":
        check(int(sys.argv[2]), int(sys.argv[3]))
    else:
        R, d, gens, seed = map(int, sys.argv[2:6])
        p = float(sys.argv[6]) if len(sys.argv) > 6 else 0.42
        run(R, d, gens, seed, p)
