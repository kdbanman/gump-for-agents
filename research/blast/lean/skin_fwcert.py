#!/usr/bin/env python3
"""Certificate for the rate of the FIREWALL chain of a wrapped skin, checked in Lean's kernel (`SkinKillCert.lean`).

The firewall chain (`Skin.fwKill`, `SkinKill.lean`): the skin of d >= 4 real layers under a wrapped face, coins of
bias 21/50, killed when the face is dead OR the three real layers just above the coins (layers d-3, d-2, d-1) are
all dead. Both sets are closed (`ofTorus_fw_closed`); once the band is dead the skin no longer hears the coins.
On a wrapped skin the real cells are listed layer by layer (F = 3HD cells each), so with A = dF real cells:
    killed  <=>  x % 2^F == 0  or  x % 2^A < 2^((d-3)F)        (`klT` below; `Skin.low_bits_iff`)

For one skin this script
  1. builds the tables (`skin_cert.lean_tables`, which Lean's `Data.tabOK` compares with the definition) and the
     exact integer kernel N(x, y) = sum of 21^heads 29^tails over the coin patterns with next(x, w) = y;
  2. finds the classes of the killed chain, the states Rp that can reach a class of the top eigenvalue and the
     others Z; the right Perron vector on Rp by float inverse iteration (the second eigenvalue is close: at d = 4
     on the thin face 0.92697 against 0.92880), rounded to integers; on Z a float solution of (lam - Q_Z) s = 1;
  3. takes decimal bounds Llo <= min (N Vlo)/(50^M Vlo) over Rp and Lup >= max (N Vup)/(50^M Vup) over the living
     states, verified here in exact integer arithmetic before anything is written (Vlo = r on Rp, 0 on Z;
     Vup = r on Rp, s on Z);
  4. writes GumpMath/Skin<Name>FwData.lean and GumpMath/Skin<Name>Fw.lean: one kernel pass per chunk of 64 states
     evaluates both vectors at once (`Data.rowK`: the summand U(y) 2^E + V(y)).

    python3 research/blast/lean/skin_fwcert.py 1 0 1 4      # -> GumpMath/SkinTorus1014Fw{Data,}.lean
"""
import sys, os
from fractions import Fraction
from decimal import Decimal, getcontext
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import skin_lib as sl  # noqa: E402
import skin_cert as sc  # noqa: E402

NUM, DEN = 21, 50
getcontext().prec = 60
PK = 128          # bits per packed entry
SCALE = 120       # the Perron part: float vector (max 1) times 2^SCALE (inside PK bits)


def certificate(nxt, A, M, kill, log=print):
    n = 1 << A
    W = DEN ** M
    wts = sl.weights(M, NUM, DEN)
    living = [x for x in range(n) if not kill(x)]
    isliving = np.zeros(n, dtype=bool); isliving[living] = True
    rows = []
    for x in range(n):
        d = {}
        if isliving[x]:
            for w in range(1 << M):
                y = int(nxt[x, w])
                if isliving[y]:
                    d[y] = d.get(y, 0) + wts[w]
        rows.append(d)
    idx = {x: k for k, x in enumerate(living)}
    L = len(living)
    Qf = np.zeros((L, L))
    for x in living:
        for y, c in rows[x].items():
            Qf[idx[x], idx[y]] = c / W
    comps = sc.sccs({x: list(rows[x].keys()) for x in living}, living)
    radii = []
    for comp in comps:
        if len(comp) == 1 and comp[0] not in rows[comp[0]]:
            radii.append(0.0); continue
        ci = [idx[x] for x in comp]
        radii.append(float(max(abs(np.linalg.eigvals(Qf[np.ix_(ci, ci)])))))
    lam_f = max(radii)
    dom = [c for c, r in zip(comps, radii) if r > lam_f - 1e-9]
    second = max([r for r in radii if r <= lam_f - 1e-9], default=0.0)
    log(f'  living {L}, classes {len(comps)}, dominant classes {len(dom)} (sizes {[len(c) for c in dom]}), '
        f'lambda ~ {lam_f:.15f}, next class {second:.6f}')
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
    # right Perron vector on Rp: inverse iteration on Q restricted to Rp
    rl = sorted(Rp)
    ri = [idx[x] for x in rl]
    QR = Qf[np.ix_(ri, ri)]
    shift = lam_f * (1 + 1e-10)
    Mx = QR - shift * np.eye(len(rl))
    v = np.ones(len(rl))
    for _ in range(4):
        v = np.linalg.solve(Mx, v)
        v = v / np.abs(v).max()
    v = np.abs(v)
    assert v.min() > 0
    Vlo = {x: 0 for x in living}
    for k, x in enumerate(rl):
        Vlo[x] = max(1, int(v[k] * 2.0 ** 52)) << (SCALE - 52)

    def Qv(vec):
        return {x: sum(c * vec[y] for y, c in rows[x].items()) for x in living}
    q = Qv(Vlo)
    lo = min(Fraction(q[x], W * Vlo[x]) for x in Rp)
    hi = max(Fraction(q[x], W * Vlo[x]) for x in Rp)
    log(f'  rounded Perron vector: ratio spread {float(hi - lo):.3e}')
    Vup = dict(Vlo)
    if Z:
        zi = {x: k for k, x in enumerate(Z)}
        QZ = np.zeros((len(Z), len(Z)))
        for x in Z:
            for y, c in rows[x].items():
                assert y in zi
                QZ[zi[x], zi[y]] = c / W
        s = np.linalg.solve(lam_f * np.eye(len(Z)) - QZ, np.ones(len(Z)))
        assert s.min() > 0
        # scale the Z part so that its contribution to a row of Rp stays below 1e-19 of lambda v(x):
        # (Q_{x,Z} s)(x) * zs <= 1e-19 * lam * Vlo(x) for every x in Rp
        zs = None
        for x in Rp:
            m = sum(cc / W * s[zi[y]] for y, cc in rows[x].items() if y in zi)
            if m > 0:
                b = 1e-19 * lam_f * Vlo[x] / m
                zs = b if zs is None or b < zs else zs
        zs = 2.0 ** 60 if zs is None else min(zs, 2.0 ** 60)
        log(f'  Z part scaled by 2^{np.log2(zs):.1f} (the Rp part by 2^{SCALE})')
        for x in Z:
            Vup[x] = max(1, int(s[zi[x]] * zs))
    qu = Qv(Vup)
    hi_all = max(Fraction(qu[x], W * Vup[x]) for x in living)
    return dict(Vup=Vup, Vlo=Vlo, lo=lo, hi=hi_all, lam_f=lam_f, second=second, living=living, Rp=Rp, Z=Z,
                q=q, qu=qu, W=W)


def main():
    H, K, D, d = [int(a) for a in sys.argv[1:5]]
    assert d >= 4
    real, coin, red = sl.wrapped(H, K, D, d)
    F = 3 * H * D
    A, M = len(real), len(coin)
    B = (d - 3) * F
    skin = f'ofTorus {H} {K} {D} {d}'
    name = f'Torus{H}{K}{D}{d}Fw'
    low = name[0].lower() + name[1:]

    def kill(x):
        return x % (1 << F) == 0 or x % (1 << A) < (1 << B)
    print(f'{skin}: A = {A}, M = {M}, face F = {F}, band from real cell {B}')
    C, N = sc.lean_tables(real, coin, red)
    nxt = sc.next_table(C, N, A, M)
    nbR, nbC = sl.tables(real, coin, red)
    assert (nxt == sl.next_states(nbR, nbC, M)).all()
    # the killing set is closed (proved in Lean by `ofTorus_fw_closed`; checked here as a sanity test)
    for x in range(1 << A):
        if kill(x):
            assert all(kill(int(y)) for y in nxt[x])
    c = certificate(nxt, A, M, kill)
    W = c['W']
    DIG = 16
    Mten = 10 ** DIG
    Llo = (c['lo'].numerator * Mten) // c['lo'].denominator
    Lup = -((-c['hi'].numerator * Mten) // c['hi'].denominator)
    Vup, Vlo, living = c['Vup'], c['Vlo'], c['living']
    for x in living:
        assert Mten * c['qu'][x] <= Lup * W * Vup[x]
        assert Llo * W * Vlo[x] <= Mten * c['q'][x]
    assert Llo < Lup < Mten
    vmin = min(Vup[x] for x in living)
    vmax = max(Vup[x] for x in living)
    wmax = max(Vlo[x] for x in living)
    E = (W * wmax).bit_length() + 1
    assert W * wmax < (1 << E)
    assert max(max(Vup.values()), wmax) < (1 << PK)
    x0 = max(living, key=lambda x: Vlo[x])
    lt_lo = -(Decimal(1) - Decimal(Llo) / Decimal(Mten)).ln()
    lt_up = -(Decimal(1) - Decimal(Lup) / Decimal(Mten)).ln()
    ta = int(lt_lo * 10 ** 10)
    tb = int(lt_up * 10 ** 10) + 1
    a_s, b_s = sc.dec(ta, 10), sc.dec(tb, 10)
    k = max(2, int(float(lt_up) * 2) + 1)
    nT = 15
    up_a, _ = sc.exp_bounds(Fraction(ta, 10 ** 10), k, nT)
    _, lo_b = sc.exp_bounds(Fraction(tb, 10 ** 10), k, nT)
    assert (1 - Fraction(Llo, Mten)) * up_a ** k < 1 and 1 < (1 - Fraction(Lup, Mten)) * lo_b ** k and lo_b > 0
    Cs = -((-vmax) // vmin)
    ll, lu = sc.dec(Llo, DIG), sc.dec(Lup, DIG)
    print(f'  lambda in [{ll}, {lu}], ln tau in ({a_s}, {b_s}); numpy lambda {c["lam_f"]:.15f}, '
          f'ln tau {-np.log(1 - c["lam_f"]):.12f}; survival constant {Cs}; E = {E}')

    def packed(v):
        t = 0
        for y, a in v.items():
            t |= a << (PK * y)
        return hex(t)
    out = os.path.join(HERE, 'mathlib', 'GumpMath')
    cmd = 'python3 research/blast/lean/skin_fwcert.py ' + ' '.join(sys.argv[1:])
    kl = f'(fun x => x % 2 ^ {F} == 0 || decide (x % 2 ^ {A} < 2 ^ {B}))'
    with open(os.path.join(out, f'Skin{name}Data.lean'), 'w') as f:
        f.write(f'''/-
Certificate data for the firewall chain of `{skin}` (coins of bias {NUM}/{DEN}; killed when the face is dead or the
three real layers above the coins are dead), written by `{cmd}` (do not edit by hand).
Checked in the kernel by `GumpMath/Skin{name}.lean`; nothing here is trusted.
-/
import GumpMath.SkinChain

set_option maxRecDepth 100000

namespace Gump.Skin.{name}Data
open Gump.Dice

/-- is real cell i a cell of the lattice -/
def C : List Bool := [{', '.join('true' if b else 'false' for b in C)}]

/-- the real cells and the coin cells that are neighbours of each real cell (with multiplicity) -/
def N : List (List ℕ × List ℕ) := [{', '.join(sc.lean_mt(e) for e in N)}]

/-- the tables, with coins of bias {NUM}/{DEN} -/
def data : Gump.Skin.Data := ⟨{NUM}, {DEN}, C, N⟩

/-- the upper vector (positive on every living state), {PK} bits per state -/
def Vup : ℕ := {packed(Vup)}

/-- the lower vector -/
def Vlo : ℕ := {packed(Vlo)}

def Lup : ℕ := {Lup}
def Llo : ℕ := {Llo}
def Mten : ℕ := {Mten}
def vmin : ℕ := {vmin}
def vmax : ℕ := {vmax}
def wmax : ℕ := {wmax}
def wx : ℕ := {Vlo[x0]}

end Gump.Skin.{name}Data
''')
    rowpred = f'data.rowK {kl} {A} {M} {E} Lup Mten Llo Mten (Data.pk {PK} Vup) (Data.pk {PK} Vlo)'
    entpred = f'Data.entK {kl} (Data.pk {PK} Vup) (Data.pk {PK} Vlo) vmin vmax wmax'
    with open(os.path.join(out, f'Skin{name}.lean'), 'w') as f:
        f.write(f'''/-
The rate of the FIREWALL chain of `{skin}`: the skin of {d} real layers under the wrapped face ({H},{K}),(0,{D}),
gump's own rule (`Gump.step`) on the real cells, every coin cell a fresh coin of bias {NUM}/{DEN} each generation,
killed when the face is dead OR the three real layers just above the coins are all dead (`Skin.fwKill`, a closed
set: `ofTorus_fw_closed`; behind a dead band the skin no longer hears the coins). Written by `{cmd}` with its
certificate `GumpMath/Skin{name}Data.lean`; every check is run by the kernel (`decide +kernel`), one pass over the
coin patterns per chunk of 64 states for both vectors (`Data.rowK`).
  `{low}_rate`: a dominant quasi-stationary law exists; every dominant law has
  {ll} ≤ λ ≤ {lu} and {a_s} < ln τ < {b_s} (τ = E_μ T, T the first entrance into the killing set);
  every quasi-stationary law has λ ≤ {lu}; and from every living state P_x(T > t) ≤ {Cs} · λ_up ^ t.
-/
import GumpMath.Skin{name}Data
import GumpMath.SkinKillCert
import GumpMath.SkinFaces

set_option maxRecDepth 100000

namespace Gump.Skin
namespace {name}Data
open Gump.Dice Gump.Chain

theorem hA : ({skin}).A = {A} := by decide +kernel
theorem hM : ({skin}).M = {M} := by decide +kernel

theorem tab : data.tabOK ({skin}) = true := by decide +kernel

/-- The real cells above the band are exactly the first {B}: d111·cell i > {7 - 2 * d} iff i < {B}. -/
theorem band_cells : ∀ i < {A}, decide ((1 - 2 * ({d} : ℤ)) + 6 < d111.dot (({skin}).cell i)) = decide (i < {B}) := by
  decide +kernel

/-- The killing set of the firewall chain, by its cheap test. -/
theorem kl_eq : ({skin}).fwKill {F} d111 (1 - 2 * {d}) = {kl} := by
  funext x
  unfold fwKill
  congr 1
  have h1 := ({skin}).bandDead_iff d111 (1 - 2 * {d}) x
  have h2 := low_bits_iff x {B} {A} (by norm_num)
  rw [hA] at h1
  have h3 : (∀ i < {A}, x.testBit i = true → (1 - 2 * ({d} : ℤ)) + 6 < d111.dot (({skin}).cell i)) ↔
      (∀ i < {A}, x.testBit i = true → i < {B}) := by
    constructor
    · intro h i hi hb
      have := band_cells i hi
      have h' := h i hi hb
      simp only [decide_eq_decide] at this
      exact this.mp h'
    · intro h i hi hb
      have := band_cells i hi
      simp only [decide_eq_decide] at this
      exact this.mpr (h i hi hb)
  push_cast at h1
  rw [Bool.eq_iff_iff, h1, h3, h2, decide_eq_true_iff]

{sc.chunks('rows', rowpred, A, 64)}
{sc.chunks('ent', entpred, A, 1 << A)}
theorem vx : Data.pk {PK} Vlo {x0} = wx := by decide +kernel

theorem hρ : data.ρ = bias := by
  funext j; norm_num [Data.ρ, data, bias]

/-- a living state: the one that maximises the lower vector -/
def x0 : ({skin}).LivingBy {kl} :=
  ⟨⟨{x0}, by rw [hA]; norm_num⟩, by decide⟩

instance : Nonempty (({skin}).LivingBy {kl}) := ⟨x0⟩

end {name}Data
open {name}Data Gump.Chain Gump.Dice

/-- **The rate of the firewall chain of `{skin}`** (killed when the face is dead or the band of three real
layers above the coins is dead). -/
theorem {low}_rate :
    (∃ μ lam, (({skin}).killedBy bias (({skin}).fwKill {F} d111 (1 - 2 * {d})) bias_nonneg bias_le_one).IsDominantQSD μ lam) ∧
    (∀ μ lam, (({skin}).killedBy bias (({skin}).fwKill {F} d111 (1 - 2 * {d})) bias_nonneg bias_le_one).IsDominantQSD μ lam →
      ({ll} : ℝ) ≤ lam ∧ lam ≤ {lu} ∧
      {a_s} < Real.log ((({skin}).killedBy bias (({skin}).fwKill {F} d111 (1 - 2 * {d})) bias_nonneg bias_le_one).lifetime μ) ∧
      Real.log ((({skin}).killedBy bias (({skin}).fwKill {F} d111 (1 - 2 * {d})) bias_nonneg bias_le_one).lifetime μ) < {b_s}) ∧
    (∀ μ lam, (({skin}).killedBy bias (({skin}).fwKill {F} d111 (1 - 2 * {d})) bias_nonneg bias_le_one).IsQSD μ lam → lam ≤ {lu}) ∧
    (∀ t x, (({skin}).killedBy bias (({skin}).fwKill {F} d111 (1 - 2 * {d})) bias_nonneg bias_le_one).survFrom t x ≤
      {Cs} * ({lu} : ℝ) ^ t) := by
  rw [kl_eq]
  have key := data.rateK (K := {skin}) {kl} tab {E} Lup Mten Llo Mten vmin vmax wmax
    (Data.pk {PK} Vup) (Data.pk {PK} Vlo) (by rw [hA, hM]; exact rows) (by rw [hA]; exact ent)
    (by rw [hM]; norm_num [data, wmax]) (by norm_num [Mten]) (by norm_num [Mten]) (by norm_num [vmin]) x0
    (by show 0 < Data.pk {PK} Vlo {x0}; rw [vx]; norm_num [wx])
  rw [Data.chainK_eq _ _ tab hρ] at key
  obtain ⟨kq, ks, kd⟩ := key
  have eL : ((Llo : ℕ) : ℝ) / (Mten : ℕ) = {ll} := by norm_num [Llo, Mten]
  have eU : ((Lup : ℕ) : ℝ) / (Mten : ℕ) = {lu} := by norm_num [Lup, Mten]
  rw [eU] at kq kd ks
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
    have h1 : ((vmax : ℕ) : ℝ) / (vmin : ℕ) ≤ {Cs} := by
      rw [div_le_iff₀ (by norm_num [vmin])]; norm_num [vmax, vmin]
    gcongr

end Gump.Skin
''')
    print(f'  wrote GumpMath/Skin{name}Data.lean and GumpMath/Skin{name}.lean')


if __name__ == '__main__':
    main()
