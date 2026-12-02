#!/usr/bin/env python3
"""Certificates for the rate at which a skin's face dies, checked in Lean's kernel.

The skin chain (`mathlib/GumpMath/SkinDef.lean`): d real layers evolving by gump's own rule over two layers of
cells that are fresh independent coins of bias 21/50 every generation; killed when the face (the first F real
cells, the top layer) is empty. For one skin this script
  1. builds the tables Lean's `Skin.Data.tabOK` compares with the definition (which real and coin cells each
     real cell and each of its twelve neighbours is), and the exact integer kernel
     N(x, y) = sum over coin patterns w with next(x, w) = y of 21^heads 29^tails  (P = N / 50^M);
  2. finds the classes of the killed chain with the largest eigenvalue, the right Perron vector r on the states
     that can reach them (a float eigenvector refined by exact integer power iteration), and on the remaining
     states Z a float solution of (lambda - Q_Z) s = 1;
  3. rounds to integer vectors V_lo = r (zero on Z) and V_up = r + s (positive on every living state) and takes
     decimal bounds mu_lo <= min (N V_lo)/(50^M V_lo) over r > 0 and lam_up >= max (N V_up)/(50^M V_up),
     verified here in exact arithmetic before anything is written;
  4. writes GumpMath/Skin<Name>Data.lean (tables, vectors as binary trees, bounds) and GumpMath/Skin<Name>.lean
     (the theorems; every check `decide +kernel`).

    python3 research/blast/lean/skin_cert.py torus 1 0 1 2     # -> GumpMath/SkinTorus1012{Data,}.lean
    python3 research/blast/lean/skin_cert.py hull 1 1          # -> GumpMath/SkinHull11{Data,}.lean
"""
import sys, os
from fractions import Fraction
from decimal import Decimal, getcontext
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import skin_lib as sl  # noqa: E402

NUM, DEN = 21, 50
DIG = 19
getcontext().prec = 60


def lean_tables(real, coin, red):
    """C, N of `Skin.Data`: is each real cell a cell; the real and the coin indices of its neighbours (`Skin.mt`
    of the neighbours' representatives, flattened in the order of `Gump.nbrs`)."""
    def mt(q):
        return ([i for i, p in enumerate(real) if p == q], [j for j, p in enumerate(coin) if p == q])
    C = [sl.is_cell(p) for p in real]
    N = []
    for i, p in enumerate(real):
        assert mt(red(p)) == ([i], [])
        es = [mt(red(q)) for q in sl.nbrs(p)]
        assert all(len(e[0]) + len(e[1]) <= 1 for e in es)
        N.append(([k for e in es for k in e[0]], [k for e in es for k in e[1]]))
    return C, N


def next_table(C, N, A, M):
    """the table stepper, as Lean's `Data.next`: nxt[x][w]."""
    nxt = np.zeros((1 << A, 1 << M), dtype=np.int64)
    for x in range(1 << A):
        base = [sum((x >> k) & 1 for k in N[i][0]) for i in range(A)]
        for w in range(1 << M):
            y = 0
            for i in range(A):
                n = base[i] + sum((w >> k) & 1 for k in N[i][1])
                if C[i] and (3968 >> (2 * n + ((x >> i) & 1))) & 1:
                    y |= 1 << i
            nxt[x, w] = y
    return nxt


def sccs(succ, nodes):
    """strongly connected components (iterative Tarjan); returns a list of lists."""
    index, low, on, stack, out = {}, {}, set(), [], []
    counter = [0]
    for root in nodes:
        if root in index:
            continue
        work = [(root, iter(succ[root]))]
        index[root] = low[root] = counter[0]; counter[0] += 1
        stack.append(root); on.add(root)
        while work:
            v, it = work[-1]
            advanced = False
            for u in it:
                if u not in index:
                    index[u] = low[u] = counter[0]; counter[0] += 1
                    stack.append(u); on.add(u)
                    work.append((u, iter(succ[u])))
                    advanced = True
                    break
                elif u in on:
                    low[v] = min(low[v], index[u])
            if advanced:
                continue
            work.pop()
            if work:
                low[work[-1][0]] = min(low[work[-1][0]], low[v])
            if low[v] == index[v]:
                comp = []
                while True:
                    u = stack.pop(); on.discard(u); comp.append(u)
                    if u == v:
                        break
                out.append(comp)
    return out


def certificate(nxt, A, M, F, log=print):
    n = 1 << A
    W = DEN ** M
    wts = sl.weights(M, NUM, DEN)
    living = [x for x in range(n) if x % (1 << F) != 0]
    isliving = np.zeros(n, dtype=bool); isliving[living] = True
    rows = []                      # rows[x] = {y: integer weight}, y living
    for x in range(n):
        d = {}
        if isliving[x]:
            for w in range(1 << M):
                y = int(nxt[x, w])
                if isliving[y]:
                    d[y] = d.get(y, 0) + wts[w]
        rows.append(d)

    def Qv(v):
        return {x: sum(c * v[y] for y, c in rows[x].items()) for x in living}

    # classes and their eigenvalues (floats)
    comps = sccs({x: list(rows[x].keys()) for x in living}, living)
    radii = []
    for comp in comps:
        if len(comp) == 1 and comp[0] not in rows[comp[0]]:
            radii.append(0.0); continue
        Qc = np.array([[rows[x].get(y, 0) / W for y in comp] for x in comp])
        radii.append(float(max(np.linalg.eigvals(Qc).real)))
    lam_f = max(radii)
    dom = [c for c, r in zip(comps, radii) if r > lam_f - 1e-9]
    second = max([r for r in radii if r <= lam_f - 1e-9], default=0.0)
    log(f'  living states {len(living)}, classes {len(comps)}, dominant classes {len(dom)} '
        f'(sizes {[len(c) for c in dom]}), lambda ~ {lam_f:.15f}, next class {second:.6f}')
    # states that can reach a dominant class
    pred = {x: [] for x in living}
    for x in living:
        for y in rows[x]:
            pred[y].append(x)
    Rp = set(x for c in dom for x in c)
    todo = list(Rp)
    while todo:
        y = todo.pop()
        for x in pred[y]:
            if x not in Rp:
                Rp.add(x); todo.append(x)
    Z = [x for x in living if x not in Rp]
    log(f'  states reaching a dominant class {len(Rp)}, others {len(Z)}')
    # float Perron vector on Rp, then exact integer power iteration
    idx = {x: k for k, x in enumerate(living)}
    Qf = np.zeros((len(living), len(living)))
    for x in living:
        for y, c in rows[x].items():
            Qf[idx[x], idx[y]] = c / W
    vf = np.ones(len(living))
    for _ in range(4000):
        vf = Qf @ vf
        vf /= vf.max()
    B = 230
    v = {x: 0 for x in living}
    for x in Rp:
        v[x] = max(1, int(vf[idx[x]] * (1 << 60))) << (B - 60)
    lo = hi = None
    for it in range(1, 20001):
        q = Qv(v)
        if it % 25 == 0 or it == 1:
            lo = min(Fraction(q[x], W * v[x]) for x in Rp)
            hi = max(Fraction(q[x], W * v[x]) for x in Rp)
            if hi - lo < Fraction(1, 10 ** (DIG + 3)):
                break
        top = max(q.values())
        sh = max(0, top.bit_length() - B)
        v = {x: (q[x] >> sh) for x in living}
        for x in Rp:
            assert v[x] > 0
    log(f'  exact power iteration: {it} steps, spread {float(hi - lo):.3e}')
    Vlo = dict(v)
    Llo = (lo.numerator * 10 ** DIG) // lo.denominator
    # upper vector: v on Rp plus a resolvent solution on Z
    Vup = dict(v)
    if Z:
        zi = {x: k for k, x in enumerate(Z)}
        QZ = np.zeros((len(Z), len(Z)))
        for x in Z:
            for y, c in rows[x].items():
                assert y in zi, 'a state outside the reach set leads into it'
                QZ[zi[x], zi[y]] = c / W
        s = np.linalg.solve(lam_f * np.eye(len(Z)) - QZ, np.ones(len(Z)))
        assert s.min() > 0
        for x in Z:
            Vup[x] = max(1, int(round(s[zi[x]] * (1 << 40))))
    q = Qv(Vup)
    hi_all = max(Fraction(q[x], W * Vup[x]) for x in living)
    Lup = -((-hi_all.numerator * 10 ** DIG) // hi_all.denominator)
    Mten = 10 ** DIG
    # exact verification of what Lean will check
    for x in living:
        assert Mten * q[x] <= Lup * W * Vup[x]
    ql = Qv(Vlo)
    for x in living:
        assert Llo * W * Vlo[x] <= Mten * ql[x]
    assert all(Vup[x] > 0 for x in living) and Llo < Lup < Mten
    x0 = max(living, key=lambda x: Vlo[x])
    # a third vector for the survival bound with a readable constant: (lam_s - Q) v = 1, lam_s a little above
    Ls, Ms = int(lam_f * 100) + 3, 100
    sv = np.linalg.solve(Ls / Ms * np.eye(len(living)) - Qf, np.ones(len(living)))
    assert sv.min() > 0
    Vs = {x: int(round(sv[idx[x]] * (1 << 40))) for x in living}
    qs = Qv(Vs)
    for x in living:
        assert Ms * qs[x] <= Ls * W * Vs[x]
    return dict(Vup=Vup, Vlo=Vlo, Lup=Lup, Llo=Llo, Mten=Mten, vmin=min(Vup[x] for x in living),
                Vs=Vs, Ls=Ls, Ms=Ms, smin=min(Vs.values()), smax=max(Vs.values()),
                wmax=max(Vlo[x] for x in living), x0=x0, wx=Vlo[x0],
                lam_f=lam_f, second=second, nliving=len(living), nZ=len(Z), ndom=[len(c) for c in dom])


PK = 256


def packed(v, A):
    """the vector as one natural number, PK bits per state (Lean's `Data.pk`), in hexadecimal."""
    t = 0
    for y, a in v.items():
        assert 0 <= a < (1 << PK)
        t |= a << (PK * y)
    return hex(t)


def chunks(nm, pred, A, size):
    """Lean text: the check `pred x = true` for every state x < 2^A, in chunks of `size` rows, one kernel
    declaration each (the kernel's memory grows with the rows of one declaration), then joined."""
    n = 1 << A
    k = (n + size - 1) // size
    out = []
    for q in range(k):
        lo, m = q * size, min(size, n - q * size)
        out.append(f'theorem {nm}_{q} : Data.rowsFrom ({pred}) {lo} {m} = true := by\n  decide +kernel\n')
    term = f'Data.rows_zero _'
    for q in range(k):
        term = f'Data.rows_step (by norm_num) ({term}) {nm}_{q}'
    out.append(f'theorem {nm} : ∀ x < 2 ^ {A}, ({pred}) x = true :=\n  {term}\n')
    return '\n'.join(out)


def dec(numer, digits=DIG):
    s = str(numer).rjust(digits + 1, '0')
    return s[:-digits] + '.' + s[-digits:]


def exp_bounds(a, k, n):
    """Lean's expSum (a/k) n ± expErr (a/k) n, exactly."""
    x = Fraction(a) / k
    fact = 1
    s = Fraction(0)
    for m in range(n):
        if m > 0:
            fact *= m
        s += x ** m / fact
    nfact = fact * (n - 1) if n > 1 else 1
    err = x ** n * Fraction(n + 1, nfact * n)
    return s + err, s - err


def lean_pt_list(l):
    return '[' + ', '.join(str(i) for i in l) + ']'


def lean_mt(e):
    return f'({lean_pt_list(e[0])}, {lean_pt_list(e[1])})'


def main():
    kind = sys.argv[1]
    args = [int(a) for a in sys.argv[2:]]
    if kind == 'torus':
        H, K, D, d = args
        real, coin, red = sl.wrapped(H, K, D, d)
        F = 3 * H * D
        skin = f'ofTorus {H} {K} {D} {d}'
        name = f'Torus{H}{K}{D}{d}'
        what = f'the skin of {d} real layer{"s" if d > 1 else ""} under the wrapped face ({H},{K}),(0,{D})'
    else:
        R, d = args
        real, coin, red = sl.hull(R, d)
        F = sum(1 for p in real if p[0] + p[1] + p[2] == R)
        skin = f'ofHull {R} {d}'
        name = f'Hull{R}{d}'
        what = f'the skin of {d} real layer{"s" if d > 1 else ""} under the face of the hull of radius {R}'
    low = name[0].lower() + name[1:]
    A, M = len(real), len(coin)
    CH = max(1, 4096 >> M) if M <= 12 else 1      # rows per kernel declaration: about 4096 coin patterns each
    print(f'{skin}: A = {A} real cells, M = {M} coin cells, face F = {F}')
    C, N = lean_tables(real, coin, red)
    nxt = next_table(C, N, A, M)
    # the table stepper against the library's (two transcriptions of the same definition)
    nbR, nbC = sl.tables(real, coin, red)
    assert (nxt == sl.next_states(nbR, nbC, M)).all()
    c = certificate(nxt, A, M, F)
    lam_lo, lam_up = Fraction(c['Llo'], c['Mten']), Fraction(c['Lup'], c['Mten'])
    lt_lo = -(Decimal(1) - Decimal(c['Llo']) / Decimal(c['Mten'])).ln()
    lt_up = -(Decimal(1) - Decimal(c['Lup']) / Decimal(c['Mten'])).ln()
    ta = int(lt_lo * 10 ** 10)                 # floor
    tb = int(lt_up * 10 ** 10) + 1
    a_s, b_s = dec(ta, 10), dec(tb, 10)
    k = max(2, int(float(lt_up) * 2) + 1)
    nT = 15
    up_a, _ = exp_bounds(Fraction(ta, 10 ** 10), k, nT)
    _, lo_b = exp_bounds(Fraction(tb, 10 ** 10), k, nT)
    assert (1 - lam_lo) * up_a ** k < 1 and 1 < (1 - lam_up) * lo_b ** k and lo_b > 0
    Cs = -((-c['smax']) // c['smin'])         # ceil(smax / smin)
    ls = dec(c['Ls'], 2)
    print(f'  lambda in [{dec(c["Llo"])}, {dec(c["Lup"])}], ln tau in ({a_s}, {b_s}) '
          f'[{lt_lo:.18f}, {lt_up:.18f}], survival constant {Cs}')
    print(f'  numpy: lambda {c["lam_f"]:.15f}, ln tau {-np.log(1 - c["lam_f"]):.12f}')
    out = os.path.join(HERE, 'mathlib', 'GumpMath')
    cmd = 'python3 research/blast/lean/skin_cert.py ' + ' '.join(sys.argv[1:])
    with open(os.path.join(out, f'Skin{name}Data.lean'), 'w') as f:
        f.write(f'''/-
Certificate data for `{skin}` ({what}; coins of bias {NUM}/{DEN}; killed when the
{F} cells of the face are dead), written by `{cmd}` (do not edit by hand).
Checked in the kernel by `GumpMath/Skin{name}.lean`; nothing here is trusted.
-/
import GumpMath.SkinChain

set_option maxRecDepth 100000

namespace Gump.Skin.{name}Data
open Gump.Dice

/-- is real cell i a cell of the lattice -/
def C : List Bool := [{', '.join('true' if b else 'false' for b in C)}]

/-- the real cells and the coin cells that are neighbours of each real cell (with multiplicity) -/
def N : List (List ℕ × List ℕ) := [{', '.join(lean_mt(e) for e in N)}]

/-- the tables, with coins of bias {NUM}/{DEN} -/
def data : Gump.Skin.Data := ⟨{NUM}, {DEN}, C, N⟩

/-- the upper vector (positive on every state with a live face cell), {PK} bits per state -/
def Vup : ℕ := {packed(c['Vup'], A)}

/-- the lower vector -/
def Vlo : ℕ := {packed(c['Vlo'], A)}

def Lup : ℕ := {c['Lup']}
def Mup : ℕ := {c['Mten']}
def Llo : ℕ := {c['Llo']}
def Mlo : ℕ := {c['Mten']}
def vmin : ℕ := {c['vmin']}

/-- the vector of the survival bound -/
def Vs : ℕ := {packed(c['Vs'], A)}

def Ls : ℕ := {c['Ls']}
def Ms : ℕ := {c['Ms']}
def smin : ℕ := {c['smin']}
def smax : ℕ := {c['smax']}
def wmax : ℕ := {c['wmax']}
def wx : ℕ := {c['wx']}

end Gump.Skin.{name}Data
''')
    lu, ll = dec(c['Lup']), dec(c['Llo'])
    with open(os.path.join(out, f'Skin{name}.lean'), 'w') as f:
        f.write(f'''/-
The rate at which the face of `{skin}` dies: {what},
gump's own rule (`Gump.step`) on the real cells, every coin cell a fresh coin of bias {NUM}/{DEN} each generation,
killed when the {F} cells of the face are all dead. Written by `{cmd}`
with its certificate `GumpMath/Skin{name}Data.lean`; every check is run by the kernel (`decide +kernel`).
  `{low}_rate`: a dominant quasi-stationary law exists; every dominant law has
  {ll} ≤ λ ≤ {lu} and {a_s} < ln τ < {b_s} (τ = E_μ T);
  every quasi-stationary law has λ ≤ {lu}; and from every state with a live face cell
  P_x(T > t) ≤ {Cs} · {ls} ^ t: the face dies with probability 1.
-/
import GumpMath.Skin{name}Data
import GumpMath.SkinFaces
import GumpMath.SkinRate

set_option maxRecDepth 100000

namespace Gump.Skin
namespace {name}Data
open Gump.Dice Gump.Chain

theorem hA : ({skin}).A = {A} := by decide +kernel
theorem hM : ({skin}).M = {M} := by decide +kernel

theorem tab : data.tabOK ({skin}) = true := by decide +kernel

{chunks('up', f'data.rowUp {F} {A} {M} Lup Mup (Data.pk {PK} Vup)', A, CH)}
{chunks('lo', f'data.rowLo {F} {A} {M} Llo Mlo (Data.pk {PK} Vlo)', A, CH)}
{chunks('sv', f'data.rowUp {F} {A} {M} Ls Ms (Data.pk {PK} Vs)', A, CH)}
{chunks('vu', f'Data.vecGe {F} (Data.pk {PK} Vup) vmin', A, 1 << A)}
{chunks('vl', f'Data.vecLe {F} (Data.pk {PK} Vlo) wmax', A, 1 << A)}
{chunks('svG', f'Data.vecGe {F} (Data.pk {PK} Vs) smin', A, 1 << A)}
{chunks('svL', f'Data.vecLe {F} (Data.pk {PK} Vs) smax', A, 1 << A)}
theorem vx : Data.pk {PK} Vlo {c['x0']} = wx := by decide +kernel

theorem hρ : data.ρ = bias := by
  funext j; norm_num [Data.ρ, data, bias]

/-- a state with a live face cell: the one that maximises the lower vector -/
def x0 : ({skin}).Living {F} :=
  ⟨⟨{c["x0"]}, by rw [hA]; norm_num⟩, by show ({c["x0"]} : ℕ) % 2 ^ {F} ≠ 0; norm_num⟩

instance : Nonempty (({skin}).Living {F}) := ⟨x0⟩

end {name}Data
open {name}Data Gump.Chain Gump.Dice

/-- **The rate at which the face of `{skin}` dies.** -/
theorem {low}_rate :
    (∃ μ lam, (({skin}).faceChain {F}).IsDominantQSD μ lam) ∧
    (∀ μ lam, (({skin}).faceChain {F}).IsDominantQSD μ lam →
      ({ll} : ℝ) ≤ lam ∧ lam ≤ {lu} ∧
      {a_s} < Real.log ((({skin}).faceChain {F}).lifetime μ) ∧
      Real.log ((({skin}).faceChain {F}).lifetime μ) < {b_s}) ∧
    (∀ μ lam, (({skin}).faceChain {F}).IsQSD μ lam → lam ≤ {lu}) ∧
    (∀ t x, (({skin}).faceChain {F}).survFrom t x ≤ {Cs} * ({ls} : ℝ) ^ t) := by
  have key := data.rate (K := {skin}) {F} (Data.pk {PK} Vup) (Data.pk {PK} Vlo) Lup Mup Llo Mlo vmin wmax tab
    (by rw [hA, hM]; exact up) (by rw [hA, hM]; exact lo) (by rw [hA]; exact vu) (by rw [hA]; exact vl)
    (by norm_num [Mup]) (by norm_num [Mlo]) (by norm_num [vmin]) x0
    (by show 0 < Data.pk {PK} Vlo {c['x0']}; rw [vx]; norm_num [wx])
  have ks := data.surv (K := {skin}) {F} (Data.pk {PK} Vs) Ls Ms smin smax tab (by rw [hA, hM]; exact sv)
    (by rw [hA]; exact svG) (by rw [hA]; exact svL) (by norm_num [Ms]) (by norm_num [smin])
  rw [faceChain_eq data {F} tab hρ] at key ks
  obtain ⟨kq, -, kd⟩ := key
  have eL : ((Llo : ℕ) : ℝ) / (Mlo : ℕ) = {ll} := by norm_num [Llo, Mlo]
  have eU : ((Lup : ℕ) : ℝ) / (Mup : ℕ) = {lu} := by norm_num [Lup, Mup]
  rw [eU] at kq kd
  rw [eL] at kd
  refine ⟨KilledChain.exists_qsd _, fun μ lam hd => ?_, kq, fun t x => ?_⟩
  · obtain ⟨l1, l2⟩ := kd μ lam hd
    rw [log_lifetime hd.qsd (by linarith)]
    refine ⟨l1, l2, ?_, ?_⟩
    · refine lt_neg_log (1 - lam) _ {k} (by linarith) (by norm_num) (by norm_num) (by norm_num) {nT}
        (by norm_num) ?_
      have hs : 0 ≤ expSum ({a_s} / {k}) {nT} + expErr ({a_s} / {k}) {nT} := by
        simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
      calc (1 - lam) * (expSum ({a_s} / {k}) {nT} + expErr ({a_s} / {k}) {nT}) ^ {k}
          ≤ (1 - {ll}) * (expSum ({a_s} / {k}) {nT} + expErr ({a_s} / {k}) {nT}) ^ {k} := by
            gcongr
        _ < 1 := by
            simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
    · have hs : 0 ≤ expSum ({b_s} / {k}) {nT} - expErr ({b_s} / {k}) {nT} := by
        simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
      refine neg_log_lt (1 - lam) _ {k} (by linarith) (by norm_num) (by norm_num) (by norm_num) {nT}
        (by norm_num) hs ?_
      calc (1 : ℝ) < (1 - {lu}) * (expSum ({b_s} / {k}) {nT} - expErr ({b_s} / {k}) {nT}) ^ {k} := by
            simp only [expSum, expErr, Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]; norm_num
        _ ≤ (1 - lam) * (expSum ({b_s} / {k}) {nT} - expErr ({b_s} / {k}) {nT}) ^ {k} := by
            gcongr
  · refine le_trans (ks t x) ?_
    have h1 : ((smax : ℕ) : ℝ) / (smin : ℕ) ≤ {Cs} := by norm_num [smax, smin]
    have h2 : ((Ls : ℕ) : ℝ) / (Ms : ℕ) = {ls} := by norm_num [Ls, Ms]
    rw [h2]
    gcongr

end Gump.Skin
''')
    print(f'  wrote GumpMath/Skin{name}Data.lean and GumpMath/Skin{name}.lean')


if __name__ == '__main__':
    main()
