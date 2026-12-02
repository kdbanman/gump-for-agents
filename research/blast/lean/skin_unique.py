#!/usr/bin/env python3
"""Uniqueness certificates for the quasi-stationary law of the certified skin chains (`SkinUnique.lean`).

For each skin chain (coins of bias 21/50; killed at the face's death, or at "face dead or band dead" for the
firewall chain) this script finds, by exact reachability on the coin-pattern table:
  C   the class (strongly connected set of living states) of the top eigenvalue: the only class that returns to
      itself; every other living state is a class of one state that cannot return (checked here);
  dn  the living states outside C that C can reach ("downstream"); the others are "upstream";
  r   the longest path from a state through states outside C (it drops along every transition outside C);
  a root u in C with a coin pattern that returns it to itself, and two spanning trees of C at u: to the root
      (dt = distance to u, nt = a coin pattern one step closer) and from it (df = distance from u, pr = a
      predecessor one step closer, nf = the coin pattern from it);
and writes GumpMath/SkinUniqueSmall.lean (the four face chains of `skin_cert.py`) or
GumpMath/SkinTorus1014FwUnique.lean (the firewall chain of `skin_fwcert.py`): the kernel checks `Data.pairOK`
(every pair (x, coin pattern) in chunks of 64 states) and `Data.treeOK`, and the theorems
  <name>_unique         every quasi-stationary law with λ > 0 is the dominant one; the dominant one has λ > 0
                        and is positive on C;
  <name>_unique_lambda  every quasi-stationary law with λ > 0 has λ in the certified interval of <name>_rate.

    python3 research/blast/lean/skin_unique.py small     # -> GumpMath/SkinUniqueSmall.lean
    python3 research/blast/lean/skin_unique.py fw        # -> GumpMath/SkinTorus1014FwUnique.lean
"""
import sys, os, re
from collections import deque
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import skin_lib as sl  # noqa: E402
import skin_cert as sc  # noqa: E402

B = 16


def analyse(nxt, A, M, kill):
    n = 1 << A
    living = [x for x in range(n) if not kill(x)]
    L = set(living)
    succ = {x: sorted(set(int(y) for y in nxt[x] if int(y) in L)) for x in living}
    comps = sc.sccs(succ, living)
    returning = [c for c in comps if len(c) > 1 or c[0] in succ[c[0]]]
    assert len(returning) == 1, f'{len(returning)} returning classes'
    C = set(returning[0])
    # downstream: reachable from C, outside C
    dn = set()
    todo = list(C)
    seen = set(C)
    while todo:
        x = todo.pop()
        for y in succ[x]:
            if y not in seen:
                seen.add(y); todo.append(y)
                dn.add(y)
    assert not (dn & C)
    # rank: longest path through states outside C (a DAG: no class but C returns)
    N = [x for x in living if x not in C]
    order = []
    state = {}
    for s in N:
        if s in state:
            continue
        stack = [(s, iter(succ[s]))]
        state[s] = 1
        while stack:
            v, it = stack[-1]
            for w in it:
                if w in C:
                    continue
                if w not in state:
                    state[w] = 1; stack.append((w, iter(succ[w]))); break
                assert state[w] == 2, 'a cycle outside C'
            else:
                state[v] = 2; order.append(v); stack.pop()
    r = {}
    for v in order:                      # successors first
        r[v] = 1 + max([r[w] for w in succ[v] if w not in C] + [-1])
    for x in C:
        r[x] = 0
    # root with a self-loop
    u = next(x for x in sorted(C) if x in succ[x])
    wu = next(w for w in range(1 << M) if int(nxt[u, w]) == u)
    # tree to u (reverse BFS) and from u (BFS)
    pred = {x: [] for x in C}
    for x in C:
        for y in succ[x]:
            if y in C:
                pred[y].append(x)
    dt = {u: 0}
    q = deque([u])
    while q:
        y = q.popleft()
        for x in pred[y]:
            if x not in dt:
                dt[x] = dt[y] + 1; q.append(x)
    df = {u: 0}
    prv = {}
    q = deque([u])
    while q:
        x = q.popleft()
        for y in succ[x]:
            if y in C and y not in df:
                df[y] = df[x] + 1; prv[y] = x; q.append(y)
    assert len(dt) == len(C) == len(df)
    nt, nf = {}, {}
    for x in C:
        if x == u:
            continue
        nt[x] = next(w for w in range(1 << M) if int(nxt[x, w]) in C and dt[int(nxt[x, w])] == dt[x] - 1)
        nf[x] = next(w for w in range(1 << M) if int(nxt[prv[x], w]) == x)
    return dict(C=C, dn=dn, r=r, u=u, wu=wu, dt=dt, df=df, pr=prv, nt=nt, nf=nf, nliving=len(living),
                nup=len(N) - len(dn))


def bitmask(S):
    t = 0
    for x in S:
        t |= 1 << x
    return t


def packed(d):
    t = 0
    for y, a in d.items():
        assert 0 <= a < (1 << B)
        t |= a << (B * y)
    return t


def rate_bounds(name):
    """the λ interval of <name>_rate, read from its module"""
    s = open(os.path.join(HERE, 'mathlib', 'GumpMath', f'Skin{name}.lean')).read()
    m = re.search(r'\(([0-9.]+) : ℝ\) ≤ lam ∧ lam ≤ ([0-9.]+)', s)
    return m.group(1), m.group(2)


def instance(tag, skin, A, M, F, chain, klexpr, q_hkl, rate_name, rate_thm, C, N, a, rate_clause):
    """Lean text for one skin."""
    cl, dn = bitmask(a['C']), bitmask(a['dn'])
    r = packed(a['r'])
    dt, df = packed(a['dt']), packed(a['df'])
    pr = packed(a['pr'])
    nt, nf = packed(a['nt']), packed(a['nf'])
    lo, hi = rate_bounds(rate_name)
    clf = f'(fun x => Nat.testBit {tag}.CL x)'
    dnf = f'(fun x => Nat.testBit {tag}.DN x)'
    pkf = lambda v: f'(Data.pk {B} {tag}.{v})'
    pairpred = f'{tag}.data.pairOK {klexpr} {A} {M} {clf} {dnf} {pkf("RK")}'
    treepred = f'{tag}.data.treeOK {klexpr} {A} {M} {a["u"]} {clf} {pkf("DT")} {pkf("DF")} {pkf("PR")} {pkf("NT")} {pkf("NF")}'
    size = 64 if M <= 6 else max(1, 4096 >> M)
    out = f'''
/-! ### `{skin}`: {a["nliving"]} living states; the class C has {len(a["C"])}, downstream {len(a["dn"])}, upstream {a["nup"]} -/

namespace {tag}

def data : Data := ⟨21, 50, {C}, {N}⟩
def CL : ℕ := {hex(cl)}
def DN : ℕ := {hex(dn)}
def RK : ℕ := {hex(r)}
def DT : ℕ := {hex(dt)}
def DF : ℕ := {hex(df)}
def PR : ℕ := {hex(pr)}
def NT : ℕ := {hex(nt)}
def NF : ℕ := {hex(nf)}

theorem tab : data.tabOK ({skin}) = true := by decide +kernel
theorem hA : ({skin}).A = {A} := by decide +kernel
theorem hM : ({skin}).M = {M} := by decide +kernel

{sc.chunks(f'{tag}_pair', pairpred, A, size)}
{sc.chunks(f'{tag}_tree', treepred, A, 1 << A)}
theorem hρ : data.ρ = bias := by funext j; norm_num [Data.ρ, data, bias]

theorem hu : Nat.testBit CL {a["u"]} = true := by decide +kernel
theorem huu : ({skin}).next {a["u"]} {a["wu"]} = {a["u"]} := by rw [data.next_eq tab]; decide +kernel

end {tag}

open {tag} in
/-- **Uniqueness for `{skin}`** ({chain}): every quasi-stationary law with λ > 0 is the dominant one; the
dominant one has λ > 0 and is positive on the class of the top eigenvalue. -/
theorem {tag}_unique :
    ∃ μ lam, ({chain}).IsDominantQSD μ lam ∧ 0 < lam ∧
      ∀ ν l, ({chain}).IsQSD ν l → 0 < l → ν = μ ∧ l = lam := by
  {q_hkl}
  have hoc := data.oneClass_of {klexpr} ({chain}) (fun _ _ => rfl) hkl tab {clf} {dnf}
    {pkf("RK")} {pkf("DT")} {pkf("DF")} {pkf("PR")} {pkf("NT")} {pkf("NF")} u hu
    (by rw [hA, hM]; exact {tag}_pair) (by rw [hA, hM]; exact {tag}_tree)
  have hQuu : 0 < ({chain}).Q u u :=
    chainQ_pos (K := {skin}) ({chain}) (fun _ _ => rfl) (ω := {a["wu"]}) (by rw [hM]; norm_num) huu
  obtain ⟨μ, lam, hd, hl, -, huniq⟩ := hoc.dominant u hu hQuu
  exact ⟨μ, lam, hd, hl, huniq⟩

/-- Every quasi-stationary law of `{skin}` ({chain}) with λ > 0 has {lo} ≤ λ ≤ {hi}
(`{tag}_unique` with `{rate_thm}`). -/
theorem {tag}_unique_lambda : ∀ ν l, ({chain}).IsQSD ν l → 0 < l → ({lo} : ℝ) ≤ l ∧ l ≤ {hi} := by
  intro ν l hν hl
  obtain ⟨μ, lam, hd, -, huniq⟩ := {tag}_unique
  obtain ⟨-, rfl⟩ := huniq ν l hν hl
  exact ⟨({rate_clause} μ lam hd).1, ({rate_clause} μ lam hd).2.1⟩
'''
    return out


def face_q(tag, skin, A, F):
    return f'''have hkl : ∀ x : Fin (2 ^ ({skin}).A), (x : ℕ) % 2 ^ {F} ≠ 0 ↔ ((x : ℕ) % 2 ^ {F} == 0) = false := by
    intro x; simp
  have hu' : {{x : Fin (2 ^ ({skin}).A) // (x : ℕ) % 2 ^ {F} ≠ 0}} := ⟨⟨{{U}}, by rw [hA]; norm_num⟩, by norm_num⟩
  set u := hu'
  have hu : Nat.testBit CL u.1 = true := {tag}.hu'''


def main():
    mode = sys.argv[1]
    out = os.path.join(HERE, 'mathlib', 'GumpMath')
    cmd = 'python3 research/blast/lean/skin_unique.py ' + mode
    if mode == 'small':
        cases = [('Torus1011', 'ofTorus 1 0 1 1', sl.wrapped(1, 0, 1, 1)),
                 ('Torus1012', 'ofTorus 1 0 1 2', sl.wrapped(1, 0, 1, 2)),
                 ('Torus1013', 'ofTorus 1 0 1 3', sl.wrapped(1, 0, 1, 3)),
                 ('Hull11', 'ofHull 1 1', sl.hull(1, 1))]
        body = ''
        imports = ''
        for name, skin, (real, coin, red) in cases:
            A, M, F = len(real), len(coin), 3
            C, N = sc.lean_tables(real, coin, red)
            nxt = sc.next_table(C, N, A, M)
            a = analyse(nxt, A, M, lambda x: x % (1 << F) == 0)
            print(f'{skin}: living {a["nliving"]}, C {len(a["C"])}, downstream {len(a["dn"])}, upstream {a["nup"]}, '
                  f'max rank {max(a["r"].values())}, root {a["u"]}')
            tag = name[0].lower() + name[1:] + 'U'
            low = name[0].lower() + name[1:]
            chain = f'({skin}).faceChain {F}'
            klexpr = f'(fun x => x % 2 ^ {F} == 0)'
            q = (f'have hkl : ∀ x : Fin (2 ^ ({skin}).A), (x : ℕ) % 2 ^ {F} ≠ 0 ↔ ((x : ℕ) % 2 ^ {F} == 0) = false := by\n'
                 f'    intro x; simp\n'
                 f'  set u : {{x : Fin (2 ^ ({skin}).A) // (x : ℕ) % 2 ^ {F} ≠ 0}} :=\n'
                 f'    ⟨⟨{a["u"]}, by rw [hA]; norm_num⟩, by norm_num⟩')
            body += instance(tag, skin, A, M, F, chain, klexpr, q, name, f'{low}_rate',
                             '[' + ', '.join('true' if b else 'false' for b in C) + ']',
                             '[' + ', '.join(sc.lean_mt(e) for e in N) + ']', a, f'{low}_rate.2.1')
            imports += f'import GumpMath.Skin{name}\n'
        fname = 'SkinUniqueSmall'
        what = ('the four face chains certified by `skin_cert.py` (the thin wrapped face with d = 1, 2, 3 real layers; '
                'the hull face of radius 1 with d = 1), killed at the face\'s death')
    else:
        real, coin, red = sl.wrapped(1, 0, 1, 4)
        A, M, F = len(real), len(coin), 3
        C, N = sc.lean_tables(real, coin, red)
        nxt = sc.next_table(C, N, A, M)
        a = analyse(nxt, A, M, lambda x: x % 8 == 0 or x % 4096 < 8)
        print(f'fw ofTorus 1 0 1 4: living {a["nliving"]}, C {len(a["C"])}, downstream {len(a["dn"])}, '
              f'upstream {a["nup"]}, max rank {max(a["r"].values())}, root {a["u"]}')
        skin = 'ofTorus 1 0 1 4'
        kl = '(fun x => x % 2 ^ 3 == 0 || decide (x % 2 ^ 12 < 2 ^ 3))'
        chain = f'({skin}).killedBy bias {kl} bias_nonneg bias_le_one'
        q = (f'have hkl : ∀ x : Fin (2 ^ ({skin}).A), {kl} x = false ↔ {kl} x = false := fun _ => Iff.rfl\n'
             f'  set u : {{x : Fin (2 ^ ({skin}).A) // {kl} x = false}} :=\n'
             f'    ⟨⟨{a["u"]}, by rw [hA]; norm_num⟩, by decide⟩')
        body = instance('torus1014FwU', skin, A, M, F, chain, kl, q, 'Torus1014Fw', 'torus1014Fw_rate',
                        '[' + ', '.join('true' if b else 'false' for b in C) + ']',
                        '[' + ', '.join(sc.lean_mt(e) for e in N) + ']', a, 'torus1014Fw_rate_cheap')
        imports = 'import GumpMath.SkinTorus1014Fw\n'
        fname = 'SkinTorus1014FwUnique'
        what = ('the firewall chain of `ofTorus 1 0 1 4` (killed when the face is dead or the band is dead; stated with '
                'the cheap test of the killing set, equal to `fwKill` by `Torus1014FwData.kl_eq`)')
    with open(os.path.join(out, f'{fname}.lean'), 'w') as f:
        f.write(f'''/-
**Uniqueness of the quasi-stationary law** for {what}. Written by `{cmd}`; every check is
`decide +kernel` (`Data.pairOK` on every pair (state, coin pattern) in chunks, `Data.treeOK` for the two spanning
trees of the class C at its root), turned into `OneClass` by `Data.oneClass_of` (`SkinUnique.lean`).
For each skin: `<name>_unique` (every quasi-stationary law with λ > 0 is the dominant one; the dominant one has
λ > 0) and `<name>_unique_lambda` (hence every such law has λ in the certified interval).
-/
import GumpMath.SkinUnique
{imports}
set_option maxRecDepth 100000

namespace Gump.Skin
open Gump.Dice Gump.Chain Gump.Chain.KilledChain
{body}
end Gump.Skin
''')
    print(f'wrote GumpMath/{fname}.lean')


if __name__ == '__main__':
    main()
