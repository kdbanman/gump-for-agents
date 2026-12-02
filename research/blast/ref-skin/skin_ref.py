#!/usr/bin/env python3
"""ref-skin: an independent check of the Lean skin chain (research/blast/lean/mathlib/GumpMath/Skin*.lean, d353469)
from reference/oracle.py alone (skin_lib.py is not imported or read).

  python3 research/blast/ref-skin/skin_ref.py sets      # Lean's real/coin lists against the skins built here
  python3 research/blast/ref-skin/skin_ref.py kernel    # Lean's `Skin.next` (every (x, w) of the four certified
                                                        # skins, samples of 12 larger ones) against oracle.step
  python3 research/blast/ref-skin/skin_ref.py red       # Lean's `red` on 1200 points against the quotient here
  python3 research/blast/ref-skin/skin_ref.py rates     # lambda and ln tau of the face chains, 30+ digits
  python3 research/blast/ref-skin/skin_ref.py mutant    # negative control: one neighbour offset of the oracle changed

Needs SkinEval.out (gen_eval.py, then `lake env lean SkinEval.lean`).

Skins built here from the prose of notes/skin.md and docs/AUTOMATON.md:
  hull R d : real = the cells of |x|+|y|+|z| <= R in the layers x+y+z = R, R-2, ..., R-2(d-1);
             coins = those in the layers R-2d and R-2d-2; every other point dead (T2: outside the hull is dead).
  torus H K D d : layer j = the cells of x+y+z = 1-2j modulo the in-plane lattice spanned by H E1 + K E2 and
             D E2 (E1 = (2,-2,0), E2 = (2,0,-2)); layers 0..d-1 real, d and d+1 coins, everything else dead.
Stepping: oracle.step on an array torus.  Hull: an array big enough that nothing wraps.  Torus: an array of
side N = 2 t H D >= 2d + 8, whose in-plane periods (N/2) E1, (N/2) E2 lie in the lattice, so the array holds
the periodic configuration; each array site is read as the point of its class in the window of depths
0 .. N/2 - 1 below the face.
"""
import os, sys, random
from fractions import Fraction
from decimal import Decimal, getcontext
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "reference"))
import oracle  # noqa: E402

getcontext().prec = 60


# ---------------------------------------------------------------- geometry from the prose
def is_cell(p):
    return [c % 2 for c in p].count(1) == 1


def orient(p):
    return [c % 2 for c in p].index(1)


def hull_layer(R, j):
    out = set()
    for x in range(-R, R + 1):
        for y in range(-R, R + 1):
            z = R - 2 * j - x - y
            p = (x, y, z)
            if abs(x) + abs(y) + abs(z) <= R and is_cell(p):
                out.add(p)
    return out


def hull_skin(R, d):
    real = [hull_layer(R, j) for j in range(d)]
    coin = [hull_layer(R, d), hull_layer(R, d + 1)]
    return real, coin


def tclass(p, H, K, D):
    """(depth, orientation, a, b) canonical modulo the lattice (H,K),(0,D) in the basis E1, E2."""
    s = sum(p)
    q = (p[0] + 1 - s, p[1], p[2])          # same orientation, layer 1
    o = orient(q)
    base = [(1, 0, 0), (0, 1, 0), (0, 0, 1)][o]
    v = tuple(q[i] - base[i] for i in range(3))
    assert sum(v) == 0 and all(c % 2 == 0 for c in v)
    a, b = -v[1] // 2, -v[2] // 2
    ar = a % H
    m = (a - ar) // H
    br = (b - m * K) % D
    return ((1 - s) // 2, o, ar, br)


def torus_nclasses(H, D):
    return 3 * H * D


# ---------------------------------------------------------------- the oracle on an array torus
class HullStepper:
    def __init__(self, R, real_list, coin_list):
        self.N = 2 * R + 10
        self.N += self.N % 2
        self.c = 2 * ((self.N // 2) // 2)
        assert self.c - R - 3 >= 0 and self.c + R + 3 < self.N
        self.m = oracle.masks(self.N)
        self.ri = [tuple((v + self.c) % self.N for v in p) for p in real_list]
        self.ci = [tuple((v + self.c) % self.N for v in p) for p in coin_list]
        self.rix = tuple(np.array(self.ri).T) if self.ri else None
        self.cix = tuple(np.array(self.ci).T) if self.ci else None

    def next(self, x, w, step=oracle.step):
        h = np.zeros((self.N,) * 3, np.int8)
        for i, u in enumerate(self.ri):
            if (x >> i) & 1:
                h[u] = 1
        for j, u in enumerate(self.ci):
            if (w >> j) & 1:
                h[u] = 1
        n = step(h, self.m)
        out = 0
        for i, u in enumerate(self.ri):
            if n[u]:
                out |= 1 << i
        return out


class TorusStepper:
    def __init__(self, H, K, D, d, real_list, coin_list):
        t = 1
        while 2 * t * H * D < 2 * d + 8:
            t += 1
        self.N = N = 2 * t * H * D
        self.H, self.K, self.D, self.d = H, K, D, d
        self.m = oracle.masks(N)
        ridx = {tclass(p, H, K, D): i for i, p in enumerate(real_list)}
        cidx = {tclass(p, H, K, D): j for j, p in enumerate(coin_list)}
        assert len(ridx) == len(real_list) and len(cidx) == len(coin_list)
        # every valid array site -> ('r', i) / ('c', j) / None
        self.sites_r = [[] for _ in real_list]
        self.sites_c = [[] for _ in coin_list]
        self.read = {}
        for u0 in range(N):
            for u1 in range(N):
                for u2 in range(N):
                    u = (u0, u1, u2)
                    if not is_cell(u):
                        continue
                    s = u0 + u1 + u2
                    k = -((1 - s) // N)          # ceil((s - 1) / N)
                    p = (u0 - N * k, u1, u2)
                    assert 1 - N < sum(p) <= 1
                    cl = tclass(p, H, K, D)
                    if cl in ridx:
                        self.sites_r[ridx[cl]].append(u)
                    elif cl in cidx:
                        self.sites_c[cidx[cl]].append(u)
        # each real cell's own site in the window (its representative's position mod N)
        self.own = [tuple(v % N for v in p) for p in real_list]
        self.sr = [tuple(np.array(l).T) for l in self.sites_r]
        self.sc = [tuple(np.array(l).T) for l in self.sites_c]

    def next(self, x, w, step=oracle.step):
        h = np.zeros((self.N,) * 3, np.int8)
        for i, ix in enumerate(self.sr):
            if (x >> i) & 1:
                h[ix] = 1
        for j, ix in enumerate(self.sc):
            if (w >> j) & 1:
                h[ix] = 1
        n = step(h, self.m)
        out = 0
        for i, ix in enumerate(self.sr):
            vals = n[ix]
            assert vals.min() == vals.max(), "the array does not hold a periodic configuration"
            if vals[0]:
                out |= 1 << i
        return out


# ---------------------------------------------------------------- Lean's output
def parse_eval(path=os.path.join(HERE, "SkinEval.out")):
    lists, full, samp, red = {}, {}, {}, {}
    pt = lambda s: tuple(int(v) for v in s.split(","))
    for line in open(path):
        line = line.rstrip("\n")
        if line.startswith("LISTS "):
            head, rest = line[6:].split(" REAL ")
            real, coin = rest.split(" COIN ")
            lists[head] = ([pt(s) for s in real.split(";")] if real else [],
                           [pt(s) for s in coin.split(";")] if coin else [])
        elif line.startswith("FULL "):
            toks = line[5:].split(" ")
            tag = " ".join(toks[:5] if toks[0] == "torus" else toks[:3])
            body = line[5 + len(tag) + 1:]
            full[tag] = [[int(v) for v in row.split(" ")] for row in body.split("|")]
        elif line.startswith("SAMP "):
            toks = line[5:].split(" ")
            n = 5 if toks[0] == "torus" else 3
            samp[" ".join(toks[:n])] = [int(v) for v in toks[n:]]
        elif line.startswith("RED "):
            toks = line[4:].split(" ")
            red[" ".join(toks[:5])] = [pt(s) for s in toks[5].split(";")]
    return lists, full, samp, red


def skin_of(tag):
    t = tag.split()
    return (t[0],) + tuple(int(v) for v in t[1:])


def my_sets(s):
    if s[0] == "hull":
        real, coin = hull_skin(s[1], s[2])
        return real, coin
    return None


def check_sets(lists):
    bad = 0
    for tag, (real, coin) in lists.items():
        s = skin_of(tag)
        if s[0] == "hull":
            R, d = s[1], s[2]
            mr, mc = hull_skin(R, d)
            face = len(mr[0])
            ok = (set(real) == set().union(*mr) and len(real) == len(set(real)) and
                  set(coin) == mc[0] | mc[1] and len(coin) == len(set(coin)) and
                  set(real[:face]) == mr[0])
            print(f"{tag}: A={len(real)} M={len(coin)} face={face} layers={[len(l) for l in mr]} "
                  f"coins={[len(l) for l in mc]} -> {'same sets, face first' if ok else 'DIFFERENT'}")
        else:
            H, K, D, d = s[1:]
            n = torus_nclasses(H, D)
            ok = len(real) == n * d and len(coin) == 2 * n
            for j in range(d):
                blk = real[j * n:(j + 1) * n]
                cls = {tclass(p, H, K, D) for p in blk}
                ok &= all(is_cell(p) and sum(p) == 1 - 2 * j for p in blk) and len(cls) == n
            for j in range(2):
                blk = coin[j * n:(j + 1) * n]
                cls = {tclass(p, H, K, D) for p in blk}
                ok &= all(is_cell(p) and sum(p) == 1 - 2 * (d + j) for p in blk) and len(cls) == n
            print(f"{tag}: A={len(real)} M={len(coin)}; each layer one representative of each of the {n} classes "
                  f"-> {'yes' if ok else 'NO'}")
        bad += not ok
    print("set mismatches:", bad)
    return bad


def stepper(tag, real, coin):
    s = skin_of(tag)
    if s[0] == "hull":
        return HullStepper(s[1], real, coin)
    return TorusStepper(s[1], s[2], s[3], s[4], real, coin)


def check_kernel(lists, full, samp, step=oracle.step, verbose=True):
    tot_bad = tot = 0
    for tag, rows in full.items():
        real, coin = lists[tag]
        st = stepper(tag, real, coin)
        bad = n = 0
        for x, row in enumerate(rows):
            for w, y in enumerate(row):
                n += 1
                if st.next(x, w, step) != y:
                    bad += 1
        if verbose:
            print(f"FULL {tag}: {n} (x, w) pairs, {bad} differ from oracle.step")
        tot_bad += bad; tot += n
    pairs = {}
    for line in open(os.path.join(HERE, "samples.txt")):
        t = line.split()
        n = 5 if t[0] == "torus" else 3
        pairs[" ".join(t[:n])] = [tuple(int(v) for v in s.split(",")) for s in t[n:]]
    for tag, ys in samp.items():
        real, coin = lists[tag]
        st = stepper(tag, real, coin)
        bad = 0
        changed = 0
        for (x, w), y in zip(pairs[tag], ys):
            z = st.next(x, w, step)
            bad += z != y
            changed += y != x
        if verbose:
            print(f"SAMP {tag}: {len(ys)} pairs ({changed} with y != x), {bad} differ from oracle.step")
        tot_bad += bad; tot += len(ys)
    print(f"total: {tot} (x, w) pairs, {tot_bad} differences")
    return tot_bad


def check_red(red):
    bad = 0
    for tag, pts in red.items():
        s = skin_of(tag)
        H, K, D, d = s[1:]
        src = None
        for line in open(os.path.join(HERE, "redpts.txt")):
            if line.startswith(tag + " "):
                src = [tuple(int(v) for v in q.split(",")) for q in line.split()[5].split(";")]
        assert src and len(src) == len(pts)
        for p, r in zip(src, pts):
            if not (sum(r) == sum(p) and tclass(r, H, K, D) == tclass(p, H, K, D)):
                bad += 1
        print(f"RED {tag}: {len(pts)} points; Lean's red(p) differs from p by a lattice vector in the same layer: "
              f"{len(pts) - sum(1 for p, r in zip(src, pts) if not (sum(r) == sum(p) and tclass(r, H, K, D) == tclass(p, H, K, D)))}/{len(pts)}")
    print("red mismatches:", bad)
    return bad


# ---------------------------------------------------------------- the chains and their rates
def kernel_int(rows, M, n=21, D=50):
    """P(x, y) * D^M as integers, from the table next[x][w]."""
    A2 = len(rows)
    W = [1] * (1 << M)
    for w in range(1 << M):
        h = bin(w).count("1")
        W[w] = n ** h * (D - n) ** (M - h)
    P = [dict() for _ in range(A2)]
    for x in range(A2):
        for w, y in enumerate(rows[x]):
            P[x][y] = P[x].get(y, 0) + W[w]
    return P, D ** M


def sccs(nodes, succ):
    idx, low, onst, st, out = {}, {}, set(), [], []
    counter = [0]
    sys.setrecursionlimit(100000)

    def strong(v):
        idx[v] = low[v] = counter[0]; counter[0] += 1
        st.append(v); onst.add(v)
        for w in succ[v]:
            if w not in idx:
                strong(w); low[v] = min(low[v], low[w])
            elif w in onst:
                low[v] = min(low[v], idx[w])
        if low[v] == idx[v]:
            comp = []
            while True:
                w = st.pop(); onst.discard(w); comp.append(w)
                if w == v:
                    break
            out.append(comp)
    for v in nodes:
        if v not in idx:
            strong(v)
    return out


def perron_hp(P, den, states, iters=4):
    """Perron root of the block P[states, states] / den (irreducible), refined in exact arithmetic:
    Newton steps on (Q - lam) v = 0, e.v = 1, residual exact (Fractions), correction by float64 solve."""
    n = len(states)
    pos = {s: i for i, s in enumerate(states)}
    Qf = np.zeros((n, n))
    for s in states:
        for y, v in P[s].items():
            if y in pos:
                Qf[pos[s], pos[y]] = v / den
    ev, V = np.linalg.eig(Qf)
    k = int(np.argmax(ev.real))
    lam = Fraction(float(ev[k].real))
    v = np.abs(V[:, k].real); v = v / v.sum()
    vv = [Fraction(float(t)) for t in v]
    rows = [[(pos[y], Fraction(c, den)) for y, c in P[s].items() if y in pos] for s in states]
    for it in range(iters):
        r = [sum(c * vv[j] for j, c in rows[i]) - lam * vv[i] for i in range(n)]
        r2 = sum(vv) - 1
        J = np.zeros((n + 1, n + 1))
        J[:n, :n] = Qf - float(lam) * np.eye(n)
        J[:n, n] = -np.array([float(t) for t in vv])
        J[n, :n] = 1.0
        rhs = -np.array([float(t) for t in r] + [float(r2)])
        dlt = np.linalg.solve(J, rhs)
        vv = [vv[i] + Fraction(float(dlt[i])) for i in range(n)]
        lam = lam + Fraction(float(dlt[n]))
    res = max(abs(sum(c * vv[j] for j, c in rows[i]) - lam * vv[i]) for i in range(n))
    return lam, float(res), min(vv)


def chain_rate(rows, M, F, label):
    P, den = kernel_int(rows, M)
    living = [x for x in range(len(rows)) if x % (1 << F) != 0]
    L = set(living)
    succ = {x: [y for y in P[x] if y in L] for x in living}
    comps = sccs(living, succ)
    best = None
    rads = []
    for c in comps:
        if len(c) == 1 and c[0] not in succ[c[0]]:
            rads.append((0.0, c)); continue
        cs = sorted(c)
        pos = {s: i for i, s in enumerate(cs)}
        Qf = np.zeros((len(cs), len(cs)))
        for s in cs:
            for y, v in P[s].items():
                if y in pos:
                    Qf[pos[s], pos[y]] = v / den
        r = max(abs(np.linalg.eigvals(Qf)))
        rads.append((r, cs))
    rads.sort(key=lambda t: -t[0])
    r0, cs = rads[0]
    r1 = rads[1][0] if len(rads) > 1 else 0.0
    lam, res, vmin = perron_hp(P, den, cs)
    getcontext().prec = 60
    lamD = Decimal(lam.numerator) / Decimal(lam.denominator)
    lntau = -(Decimal(1) - lamD).ln()
    print(f"{label}: living {len(living)}, classes {len(comps)}, dominant class {len(cs)} states "
          f"(next class radius {r1:.6f}); residual {res:.1e}, min Perron entry {float(vmin):.2e}")
    print(f"   lambda = {str(lamD)[:32]}")
    print(f"   ln tau = {str(lntau)[:32]}")
    return lamD, lntau


def oracle_tables(lists, tags):
    """next[x][w] from oracle.step, for the skins built here (the lists' order is Lean's, checked as sets)."""
    out = {}
    for tag in tags:
        real, coin = lists[tag]
        st = stepper(tag, real, coin)
        out[tag] = [[st.next(x, w) for w in range(1 << len(coin))] for x in range(1 << len(real))]
    return out


def rates(full, lists):
    out = {}
    specs = [("torus 1 0 1 1", 3), ("torus 1 0 1 2", 3), ("torus 1 0 1 3", 3), ("hull 1 1", 3)]
    full = oracle_tables(lists, [t for t, _ in specs])   # the oracle's tables, not Lean's
    for tag, F in specs:
        rows = full[tag]
        M = len(lists[tag][1])
        out[tag] = chain_rate(rows, M, F, f"{tag} face chain (F = {F})")
    for tag in ["torus 1 0 1 1", "torus 1 0 1 2", "torus 1 0 1 3"]:
        rows = full[tag]
        A = len(lists[tag][0]); M = len(lists[tag][1])
        chain_rate(rows, M, A, f"{tag} killed at the empty skin (F = A = {A})")
    return out


# ---------------------------------------------------------------- negative control
def mutant_step(h, m, birth=oracle.BIRTH, survive=oracle.SURVIVE):
    """oracle.step with one neighbour offset of axis 0 changed: (0,2,2) -> (0,2,-2) twice."""
    new = np.zeros_like(h)
    for a in range(3):
        cnt = np.zeros(h.shape, np.int8)
        offs = oracle.offsets(a)
        if a == 0:
            offs = list(offs); offs[0] = offs[1]
        for o in offs:
            cnt += np.roll(h, tuple(-d for d in o), axis=(0, 1, 2))
        born = (h == 0) & np.isin(cnt, birth)
        stay = (h == 1) & np.isin(cnt, survive)
        new[m[a] & (born | stay)] = 1
    return new


def surv_check(lists):
    """max over living x and t <= 400 of P_x(T > t) / r^t, against the constants of the four rate theorems."""
    specs = [("torus 1 0 1 1", 3, 45, 0.62), ("torus 1 0 1 2", 3, 59, 0.57), ("torus 1 0 1 3", 3, 217, 0.62),
             ("hull 1 1", 3, 36, 0.48)]
    full = oracle_tables(lists, [t for t, *_ in specs])
    for tag, F, C, r in specs:
        rows = full[tag]
        M = len(lists[tag][1])
        P, den = kernel_int(rows, M)
        n = len(rows)
        Q = np.zeros((n, n))
        for x in range(n):
            if x % (1 << F):
                for y, v in P[x].items():
                    if y % (1 << F):
                        Q[x, y] = v / den
        s = np.array([1.0 if x % (1 << F) else 0.0 for x in range(n)])
        worst = 0.0
        for t in range(401):
            worst = max(worst, float((s / r ** t).max()))
            s = Q @ s
        print(f"{tag}: max_x,t<=400 P_x(T > t) / {r}^t = {worst:.3f} (Lean's constant {C})")


def batched_step(h, m, birth=oracle.BIRTH, survive=oracle.SURVIVE, offsets=oracle.offsets):
    """oracle.step's code on an array (N, N, N, B): B configurations at once (axis 3 is the batch)."""
    new = np.zeros_like(h)
    for a in range(3):
        cnt = np.zeros(h.shape, np.int8)
        for o in offsets(a):
            cnt += np.roll(h, tuple(-d for d in o), axis=(0, 1, 2))
        born = (h == 0) & np.isin(cnt, birth)
        stay = (h == 1) & np.isin(cnt, survive)
        new[m[a][..., None] & (born | stay)] = 1
    return new


def mutant_offsets(a):
    offs = list(oracle.offsets(a))
    if a == 0:
        offs[0] = offs[1]
    return offs


def batched_row(st, x, M, offsets=oracle.offsets):
    """next(x, w) for every w < 2^M by one batched step on the torus stepper's array."""
    B = 1 << M
    h = np.zeros((st.N,) * 3 + (B,), np.int8)
    for i, ix in enumerate(st.sr):
        if (x >> i) & 1:
            h[ix] = 1
    for j, ix in enumerate(st.sc):
        col = np.array([(w >> j) & 1 for w in range(B)], np.int8)
        h[ix] = col[None, :]
    n = batched_step(h, st.m, offsets=offsets)
    out = np.zeros(B, np.int64)
    for i, ix in enumerate(st.sr):
        v = n[ix]                                   # (sites, B)
        assert (v.min(0) == v.max(0)).all()
        out |= v[0].astype(np.int64) << i
    return [int(t) for t in out]


def thin4(lists):
    """The thin wrapped face at d = 4 (notes, section 6: lambda = 0.9287984539, at the face or at the empty skin).
    The batched step is first checked against oracle.step itself: 64 rows of torus 1 0 1 3 and 32 rows of 1 0 1 4."""
    rng = random.Random(4)
    for tag, xs in (("torus 1 0 1 3", rng.sample(range(512), 64)), ("torus 1 0 1 4", rng.sample(range(4096), 32))):
        real, coin = lists[tag]
        st = stepper(tag, real, coin)
        bad = 0
        for x in xs:
            row = batched_row(st, x, len(coin))
            ref = [st.next(x, w) for w in range(1 << len(coin))]
            bad += sum(a != b for a, b in zip(row, ref))
        badm = 0
        for x in xs[:8]:
            row = batched_row(st, x, len(coin), offsets=mutant_offsets)
            ref = [st.next(x, w) for w in range(1 << len(coin))]
            badm += sum(a != b for a, b in zip(row, ref))
        print(f"batched step against oracle.step, {tag}: {len(xs)} rows x {1 << len(coin)}, {bad} differences; "
              f"mutant (8 rows): {badm} differences")
    tag = "torus 1 0 1 4"
    real, coin = lists[tag]
    st = stepper(tag, real, coin)
    full = {tag: [batched_row(st, x, len(coin)) for x in range(1 << len(real))]}
    rows = full[tag]
    M = len(lists[tag][1])
    A = len(lists[tag][0])
    chain_rate(rows, M, 3, f"{tag} face chain (F = 3)")
    chain_rate(rows, M, A, f"{tag} killed at the empty skin (F = A = {A})")


def check_reads(lists):
    """What each real cell reads: real, coin, outside the hull / above the face (dead in gump by T2), or a cell of
    the vessel that is neither real nor coin (would be a cell silently held dead)."""
    for tag, (real, coin) in lists.items():
        s = skin_of(tag)
        cnt = {"real": 0, "coin": 0, "dead (outside hull / above face)": 0, "SILENT": 0}
        deep = {"coin": 0, "dead (outside hull / above face)": 0, "other": 0}
        if s[0] == "hull":
            R, d = s[1], s[2]
            rs, cs = set(real), set(coin)
            for p in real:
                for o in oracle.offsets(orient(p)):
                    q = tuple(p[i] + o[i] for i in range(3))
                    k = ("real" if q in rs else "coin" if q in cs else
                         "dead (outside hull / above face)" if abs(q[0]) + abs(q[1]) + abs(q[2]) > R else "SILENT")
                    cnt[k] += 1
                    if sum(p) == R - 2 * (d - 1) and sum(q) < sum(p):
                        deep[k if k != "real" and k != "SILENT" else "other"] += 1
        else:
            H, K, D, d = s[1:]
            rc = {tclass(p, H, K, D) for p in real}
            cc = {tclass(p, H, K, D) for p in coin}
            for p in real:
                for o in oracle.offsets(orient(p)):
                    q = tuple(p[i] + o[i] for i in range(3))
                    cl = tclass(q, H, K, D)
                    k = ("real" if cl in rc else "coin" if cl in cc else
                         "dead (outside hull / above face)" if sum(q) > 1 else "SILENT")
                    cnt[k] += 1
                    if sum(p) == 1 - 2 * (d - 1) and sum(q) < sum(p):
                        deep[k if k != "real" and k != "SILENT" else "other"] += 1
        print(f"{tag}: neighbour reads of real cells {cnt}; deepest layer's reads below it {deep}")


def table1014(lists):
    """next[x][w] of torus 1 0 1 4 by the batched oracle step, cached under research/scratch (not in git)."""
    path = os.path.join(ROOT, "research", "scratch", "blast", "ref-skin", "next1014.npy")
    if os.path.exists(path):
        return np.load(path).tolist()
    tag = "torus 1 0 1 4"
    real, coin = lists[tag]
    st = stepper(tag, real, coin)
    rows = [batched_row(st, x, len(coin)) for x in range(1 << len(real))]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    np.save(path, np.array(rows, np.int64))
    return rows


def fw4(lists):
    """The successor's firewall chain on the thin face at d = 4 (SkinTorus1014Fw.lean): killed when the face
    (real cells 0-2) is dead or the band (real cells 3-11, layers 1-3) is dead."""
    rows = table1014(lists)
    P, den = kernel_int(rows, 6)
    living = [x for x in range(4096) if (x & 7) and (x >> 3)]
    L = set(living)
    # closedness of the killing set, from the table
    leak = sum(1 for x in range(4096) if x not in L for y in rows[x] if y in L)
    succ = {x: [y for y in P[x] if y in L] for x in living}
    comps = sccs(living, succ)
    rads = []
    for c in comps:
        if len(c) == 1 and c[0] not in succ[c[0]]:
            continue
        cs = sorted(c)
        pos = {q: i for i, q in enumerate(cs)}
        Qf = np.zeros((len(cs), len(cs)))
        for q in cs:
            for y, v in P[q].items():
                if y in pos:
                    Qf[pos[q], pos[y]] = v / den
        rads.append((max(abs(np.linalg.eigvals(Qf))), cs))
    rads.sort(key=lambda t: -t[0])
    lam, res, vmin = perron_hp(P, den, rads[0][1])
    lamD = Decimal(lam.numerator) / Decimal(lam.denominator)
    print(f"fw chain torus 1 0 1 4: living {len(living)}, killed-set exits {leak}, classes {len(comps)}, "
          f"classes with a cycle {len(rads)}, dominant {len(rads[0][1])} states, next radius "
          f"{rads[1][0] if len(rads) > 1 else 0:.6f}; residual {res:.1e}")
    print(f"   lambda = {str(lamD)[:32]}")
    print(f"   ln tau = {str(-(Decimal(1) - lamD).ln())[:32]}")


def dice(lists):
    """notes section 6: the dice surrogate at d = 1 (each cell's coins private: the product kernel of the skin's
    one-cell marginals) against the skin, on four faces; ln tau of both (killed at the empty face) and the largest
    total variation between corresponding rows."""
    from wrapped_still import layer
    specs = [("torus", 1, 0, 1), ("hull", 1, 1), ("torus", 1, 0, 2), ("torus", 1, 1, 2)]
    for sp in specs:
        if sp[0] == "hull":
            real, coin = lists["hull 1 1"]
            st = HullStepper(1, real, coin)
            rows = [[st.next(x, w) for w in range(1 << len(coin))] for x in range(1 << len(real))]
        else:
            H, K, D = sp[1:]
            real = layer(H, D, 0); coin = layer(H, D, 1) + layer(H, D, 2)
            st = TorusStepper(H, K, D, 1, real, coin)
            rows = [batched_row(st, x, len(coin)) for x in range(1 << len(real))]
        A, M = len(real), len(coin)
        P, den = kernel_int(rows, M)
        # one-cell marginals a_i(x) * den
        Pd = []
        for x in range(1 << A):
            a = [sum(v for y, v in P[x].items() if (y >> i) & 1) for i in range(A)]
            row = {}
            for y in range(1 << A):
                v = 1
                for i in range(A):
                    v *= a[i] if (y >> i) & 1 else den - a[i]
                if v:
                    row[y] = v
            Pd.append(row)
        dend = den ** A
        tv = max(sum(abs(Fraction(P[x].get(y, 0), den) - Fraction(Pd[x].get(y, 0), dend))
                     for y in range(1 << A)) / 2 for x in range(1 << A))
        out = []
        for PP, dd in ((P, den), (Pd, dend)):
            living = [x for x in range(1 << A) if x]
            L = set(living)
            succ = {x: [y for y in PP[x] if y in L] for x in living}
            best = None
            for c in sccs(living, succ):
                if len(c) == 1 and c[0] not in succ[c[0]]:
                    continue
                cs = sorted(c)
                pos = {q: i for i, q in enumerate(cs)}
                Qf = np.zeros((len(cs), len(cs)))
                for q in cs:
                    for y, v in PP[q].items():
                        if y in pos:
                            Qf[pos[q], pos[y]] = v / dd
                r = max(abs(np.linalg.eigvals(Qf)))
                if best is None or r > best[0]:
                    best = (r, cs)
            lam, res, _ = perron_hp(PP, dd, best[1], iters=3)
            lamD = Decimal(lam.numerator) / Decimal(lam.denominator)
            out.append(str(-(Decimal(1) - lamD).ln())[:13])
        print(f"{sp}: skin ln tau {out[0]}, dice ln tau {out[1]}, largest row total variation {float(tv):.4f}")


def class_structure(rows, M, living_test, label):
    """The successor's OneClass rows: size of the dominant class C, states upstream (reach C, not in C) and downstream
    (reached from C, not in C), others; whether every state outside C is on no cycle."""
    P, den = kernel_int(rows, M)
    living = [x for x in range(len(rows)) if living_test(x)]
    L = set(living)
    succ = {x: [y for y in P[x] if y in L] for x in living}
    comps = sccs(living, succ)
    cyc = [c for c in comps if len(c) > 1 or c[0] in succ[c[0]]]
    C = set(max(cyc, key=len))
    pred = {x: [] for x in living}
    for x in living:
        for y in succ[x]:
            pred[y].append(x)
    def closure(start, nb):
        seen, st = set(start), list(start)
        while st:
            v = st.pop()
            for w in nb[v]:
                if w not in seen:
                    seen.add(w); st.append(w)
        return seen
    down = closure(C, succ) - C
    up = closure(C, pred) - C
    other = L - C - down - up
    print(f"{label}: living {len(L)}, C {len(C)}, downstream {len(down)}, upstream {len(up)}, neither {len(other)}, "
          f"cyclic classes {len(cyc)}, both up and down {len(closure(C, succ) & closure(C, pred) - C)}")


def classes(lists):
    full = oracle_tables(lists, ["torus 1 0 1 1", "torus 1 0 1 2", "torus 1 0 1 3", "hull 1 1"])
    for tag in ["torus 1 0 1 1", "torus 1 0 1 2", "torus 1 0 1 3", "hull 1 1"]:
        class_structure(full[tag], len(lists[tag][1]), lambda x: x % 8 != 0, tag + " face chain")
    rows = table1014(lists)
    class_structure(rows, 6, lambda x: (x & 7) != 0 and (x >> 3) != 0, "torus 1 0 1 4 firewall chain")


def main():
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what == "classes":
        lists, *_ = parse_eval()
        classes(lists); return
    if what == "dice":
        lists, *_ = parse_eval()
        dice(lists); return
    if what == "fw4":
        lists, *_ = parse_eval()
        fw4(lists); return
    if what == "reads":
        lists, *_ = parse_eval()
        check_reads(lists); return
    if what == "surv":
        lists, *_ = parse_eval()
        surv_check(lists); return
    if what == "thin4":
        lists, *_ = parse_eval()
        thin4(lists); return
    lists, full, samp, red = parse_eval()
    if what in ("sets", "all"):
        check_sets(lists)
    if what in ("kernel", "all"):
        check_kernel(lists, full, samp)
    if what in ("red", "all"):
        check_red(red)
    if what in ("rates", "all"):
        rates(full, lists)
    if what == "mutant":
        check_kernel(lists, full, samp, step=mutant_step)


if __name__ == "__main__":
    main()
