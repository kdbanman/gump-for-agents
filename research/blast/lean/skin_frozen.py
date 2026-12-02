#!/usr/bin/env python3
"""Coin-proof states of hull skins that keep the face alive AND the band (the three real layers above the coins)
alive: the firewall chain of a hull skin still has lambda = 1 (`notes/skin.md`, section 9).

    python3 research/blast/lean/skin_frozen.py search 5 4 [7 5 ...]   # SAT: least such states (needs python-sat)
    python3 research/blast/lean/skin_frozen.py lean                  # writes GumpMath/SkinHullFrozen.lean
    python3 research/blast/lean/skin_frozen.py torus                 # wrapped faces: no such state (SAT, a minute)
    python3 research/blast/lean/skin_frozen.py surround              # the "surround" hull skin: none (SAT, minutes)

A state x is *frozen* when every coin pattern sends it to itself. Cell by cell (the coins of a hull skin are
distinct cells): with r live real neighbours and c coin neighbours, a dead cell stays dead for every coin pattern
iff no r + h with 0 <= h <= c is 4 or 5, and a live cell stays alive iff every r + h is 3, 4 or 5. `search` encodes
this as SAT (pysat, sequential counters) with "a live face cell" and "a live band cell" as clauses and increases
an at-most-k bound until satisfiable; `lean` writes the kernel checks (`Data.frozenOK`, `SkinKill.lean`) for the
states listed in FROZEN. Every state written is first checked here by brute force over all coin patterns of the
coins it touches (exact; the stepper is skin_lib's, validated against reference/oracle.py by skin_validate.py).
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import skin_lib as sl  # noqa: E402
import skin_cert as sc  # noqa: E402

# (R, d, cells): found by `search` (least size with a live face cell and a live band cell)
FROZEN = [
    (5, 4, [(0, 0, 5), (0, 1, 4), (1, 0, 4), (-1, 0, 4), (0, -1, 4), (0, 0, 3)]),
    (7, 5, [(0, 3, 4), (0, 4, 3), (-1, 2, 4), (-1, 4, 2), (-2, 2, 3), (-2, 3, 2)]),
]


def is_frozen(R, d, cells):
    real, coin, red = sl.hull(R, d)
    nbR, nbC = sl.tables(real, coin, red)
    ir = {p: i for i, p in enumerate(real)}
    x = sum(1 << ir[p] for p in cells)
    for i in range(len(real)):
        r = sum((x >> j) & 1 for j in nbR[i])
        s = (x >> i) & 1
        for h in range(len(nbC[i]) + 1):
            if sl.rule(s, r + h) != bool(s):
                return False, x
    return True, x


def search(R, d):
    from pysat.card import CardEnc, EncType
    from pysat.solvers import Cadical153 as Solver
    from pysat.formula import IDPool
    real, coin, red = sl.hull(R, d)
    nbR, nbC = sl.tables(real, coin, red)
    A = len(real)
    F = sum(1 for p in real if sum(p) == R)
    band = [i for i, p in enumerate(real) if sum(p) <= R - 2 * (d - 3)]
    pool = IDPool(start_from=A + 1)
    cnf = []
    for i in range(A):
        lits = [j + 1 for j in nbR[i]]
        K = 7
        prev = [None] * (K + 1)
        for jj, l in enumerate(lits):
            cur = [None] * (K + 1)
            for k in range(1, K + 1):
                v = pool.id(('s', i, jj, k)); cur[k] = v
                pk, pk1 = prev[k], (prev[k - 1] if k > 1 else 'T')
                base = [pk] if pk is not None else []
                if pk1 == 'T':
                    cnf.append([-v] + base + [l]); cnf.append([-l, v])
                elif pk1 is None:
                    cnf.append([-v] + base)
                else:
                    cnf.append([-v] + base + [pk1]); cnf.append([-v] + base + [l]); cnf.append([-pk1, -l, v])
                if pk is not None:
                    cnf.append([-pk, v])
            prev = cur
        n = len(lits)

        def ge(k):
            return 'T' if k <= 0 else ('F' if k > K or k > n else prev[k])

        def clause(*ts):
            out = []
            for t in ts:
                neg = isinstance(t, tuple)
                u = t[1] if neg else t
                if u == 'T':
                    if neg: continue
                    return
                if u == 'F':
                    if neg: return
                    continue
                out.append(-u if neg else u)
            cnf.append(out)
        c, x = len(nbC[i]), i + 1
        clause(x, ('n', ge(4 - c)), ge(6))          # dead stays dead: r not in [4 - c, 5]
        clause(-x, ge(3))                            # alive stays alive: r in [3, 5 - c]
        clause(-x, ('n', ge(6 - c)))
    cnf.append([i + 1 for i in range(F)])
    cnf.append([i + 1 for i in band])
    top = pool.top
    for k in range(1, 40):
        card = CardEnc.atmost(lits=list(range(1, A + 1)), bound=k, top_id=top, encoding=EncType.seqcounter)
        s = Solver(bootstrap_with=cnf + card.clauses)
        if s.solve():
            m = s.get_model()
            return [real[i] for i in range(A) if m[i] > 0]
    return None


def lean():
    out = []
    for R, d, cells in FROZEN:
        ok, x = is_frozen(R, d, cells)
        assert ok
        real, coin, red = sl.hull(R, d)
        F = sum(1 for p in real if sum(p) == R)
        assert x % (1 << F) != 0
        assert any((x >> i) & 1 and sum(p) <= R - 2 * (d - 3) for i, p in enumerate(real))
        C, N = sc.lean_tables(real, coin, red)
        nm = f'{R}{d}'
        pts = ', '.join(f'⟨{a}, {b}, {c}⟩' for a, b, c in cells)
        out.append(f'''
/-! ### `ofHull {R} {d}`: {len(real)} real cells, {len(coin)} coins -/

namespace Hull{nm}Frozen

def C : List Bool := [{', '.join('true' if b else 'false' for b in C)}]

def N : List (List ℕ × List ℕ) := [{', '.join(sc.lean_mt(e) for e in N)}]

def data : Data := ⟨21, 50, C, N⟩

/-- The cells of the state (by layer: {', '.join(str((R - sum(p)) // 2) for p in cells)} under the face). -/
def cells : List Pt := [{pts}]

/-- The state: exactly the listed cells alive. -/
def x : ℕ := bits (fun i => lcfg cells ((ofHull {R} {d}).cell i)) (ofHull {R} {d}).A

theorem tab : data.tabOK (ofHull {R} {d}) = true := by decide +kernel

theorem frozen : data.frozenOK (ofHull {R} {d}).A x = true := by decide +kernel

theorem living : (ofHull {R} {d}).fwKill (hFace {R}) d111 ({R} - 2 * {d}) x = false := by decide +kernel

theorem x_lt : x < 2 ^ (ofHull {R} {d}).A := bits_lt _ _

end Hull{nm}Frozen
''')
    head = '''/-
**The firewall chain of a hull skin still has λ = 1.** Under the hull face of radius R with d real layers, a state
alive in the face AND in the band (the three real layers above the coins) that every coin pattern sends to itself:
the chain killed at "face dead or band dead" (`fwKill`, a closed set by `ofHull_fw_closed`) has a living state it
never leaves, so every dominant quasi-stationary law has λ = 1 (`fixed_lambda_one`).

  `ofHull 5 4`: the six faces of the cube centred at (0, 0, 4), at the vertex (0, 0, 5) of the hull: three cells in
  the face, three in layer 1 (the band at d = 4 is layers 1–3). In the full lattice it is gump's smallest still
  life; here it is also deaf to the coins, because near the hull's vertex the layers under it are truncated by
  the hull: the one real cell of layer 3 that sees it has only two coin neighbours (1 + 2 < 4).
  `ofHull 7 5`: a hexagon ring in the hull's adjacent face −x + y + z = 7, through the layers 0, 1, 2 of the
  face x + y + z = 7 (the band at d = 5 is layers 2–4).
Both found by SAT as the least such states (`skin_frozen.py search`); the same search finds such states for
d = 6 (R = 9, 8 cells) and d = 7 (R = 11, 10 cells), not checked here (`notes/skin.md`, section 9).
Written by `python3 research/blast/lean/skin_frozen.py lean` (tables from `skin_cert.py`); every check is
`decide +kernel` against the definition (`Data.tabOK`: the tables are those of `ofHull R d`).
-/
import GumpMath.SkinDepth
import Gump.Certify

set_option maxRecDepth 100000

namespace Gump.Skin
open Gump.Dice Gump.Chain
'''
    tail = ''
    for R, d, cells in FROZEN:
        nm = f'{R}{d}'
        tail += f'''
/-- **The firewall chain of `ofHull {R} {d}` has λ = 1.** The state `Hull{nm}Frozen.x` (the cells
`Hull{nm}Frozen.cells` alive, every other real cell dead) has a live face cell and a live band cell, and every coin
pattern sends it to itself; so it never enters the killing set, and every dominant quasi-stationary law of the
firewall chain (coins of bias 21/50) has eigenvalue exactly 1. -/
theorem hull{nm}_fw_lambda_one :
    (∀ ω, (ofHull {R} {d}).next Hull{nm}Frozen.x ω = Hull{nm}Frozen.x) ∧
    (ofHull {R} {d}).fwKill (hFace {R}) d111 ({R} - 2 * {d}) Hull{nm}Frozen.x = false ∧
    ∀ μ lam, ((ofHull {R} {d}).killedBy bias ((ofHull {R} {d}).fwKill (hFace {R}) d111 ({R} - 2 * {d}))
      bias_nonneg bias_le_one).IsDominantQSD μ lam → lam = 1 := by
  have hfix := fun ω => Hull{nm}Frozen.data.frozen_spec Hull{nm}Frozen.tab Hull{nm}Frozen.frozen ω
  refine ⟨hfix, Hull{nm}Frozen.living, fun μ lam hd => ?_⟩
  exact fixed_lambda_one _ ⟨⟨Hull{nm}Frozen.x, Hull{nm}Frozen.x_lt⟩, Hull{nm}Frozen.living⟩
    (killedBy_fixed _ _ _ _ _ ⟨⟨Hull{nm}Frozen.x, Hull{nm}Frozen.x_lt⟩, Hull{nm}Frozen.living⟩ hfix) hd
'''
    with open(os.path.join(HERE, 'mathlib', 'GumpMath', 'SkinHullFrozen.lean'), 'w') as f:
        f.write(head + ''.join(out) + tail + '\nend Gump.Skin\n')
    print('wrote GumpMath/SkinHullFrozen.lean')


def counter(pool, cnf, lits, tag, K=8):
    """sequential counter: ge(k) is a literal true iff at least k of lits are true ('T'/'F' for constants)."""
    prev = [None] * (K + 1)
    for jj, l in enumerate(lits):
        cur = [None] * (K + 1)
        for k in range(1, K + 1):
            v = pool.id((tag, jj, k)); cur[k] = v
            pk, pk1 = prev[k], (prev[k - 1] if k > 1 else 'T')
            base = [pk] if pk is not None else []
            if pk1 == 'T':
                cnf.append([-v] + base + [l]); cnf.append([-l, v])
            elif pk1 is None:
                cnf.append([-v] + base)
            else:
                cnf.append([-v] + base + [pk1]); cnf.append([-v] + base + [l]); cnf.append([-pk1, -l, v])
            if pk is not None:
                cnf.append([-pk, v])
        prev = cur
    n = len(lits)
    return lambda k: 'T' if k <= 0 else ('F' if k > K or k > n else prev[k])


def clause(cnf, *ts):
    out = []
    for t in ts:
        neg = isinstance(t, tuple)
        u = t[1] if neg else t
        if u == 'T':
            if neg: continue
            return
        if u == 'F':
            if neg: return
            continue
        out.append(-u if neg else u)
    cnf.append(out)


def coin_proof_cycle(real, coin, red, F, band, period):
    """SAT: states x_0 -> x_1 -> ... -> x_0 (period 1 or 2) such that EVERY coin pattern sends x_t to x_{t+1},
    with a live face cell and a live band cell in x_0. On a wrapped skin two neighbours of a cell can be the same
    coin cell (small tori), so the attainable numbers of heads are the subset sums of the multiplicities."""
    from pysat.formula import IDPool
    from pysat.solvers import Cadical153 as Solver
    nbR, nbC = sl.tables(real, coin, red)
    A = len(real)
    pool = IDPool(start_from=period * A + 1)
    cnf = []
    var = lambda t, i: t * A + i + 1
    for t in range(period):
        u = (t + 1) % period
        for i in range(A):
            mult = {}
            for j in nbC[i]:
                mult[j] = mult.get(j, 0) + 1
            hs = {0}
            for m in mult.values():
                hs = {h + e for h in hs for e in (0, m)}
            ge = counter(pool, cnf, [var(t, j) for j in nbR[i]], ('c', t, i))
            x, y = var(t, i), var(u, i)
            for h in hs:
                clause(cnf, -y, -x, ge(3 - h)); clause(cnf, -y, -x, ('n', ge(6 - h)))
                clause(cnf, -y, x, ge(4 - h)); clause(cnf, -y, x, ('n', ge(6 - h)))
                clause(cnf, y, -x, ('n', ge(3 - h)), ge(6 - h))
                clause(cnf, y, x, ('n', ge(4 - h)), ge(6 - h))
    cnf.append([var(0, i) for i in range(F)])
    cnf.append([var(0, i) for i in band])
    return Solver(bootstrap_with=cnf).solve()


def torus():
    # control: the same encoding finds the hull's state at R = 5, d = 4
    real, coin, red = sl.hull(5, 4)
    F = 18
    band = [i for i, p in enumerate(real) if sum(p) <= 5 - 2]
    assert coin_proof_cycle(real, coin, red, F, band, 1) and coin_proof_cycle(real, coin, red, F, band, 2)
    print('control: ofHull 5 4 has a coin-proof fixed state and a coin-proof period-2 pair (as it must)')
    for (H, K, D) in ((1, 0, 1), (1, 0, 2), (1, 1, 2), (2, 0, 2), (1, 0, 3), (1, 1, 3), (2, 1, 3), (3, 0, 3),
                      (2, 0, 4), (4, 1, 4)):
        for d in (4, 5):
            real, coin, red = sl.wrapped(H, K, D, d)
            F = 3 * H * D
            band = list(range((d - 3) * F, d * F))
            r = [coin_proof_cycle(real, coin, red, F, band, p) for p in (1, 2)]
            more = ''
            if d == 4 and H * D <= 9:
                r3 = [coin_proof_cycle(real, coin, red, F, band, p) for p in (3, 4, 6)]
                more = ', coin-proof cycles of period 3, 4, 6: ' + ' '.join('FOUND' if v else 'none' for v in r3)
            print(f'torus ({H},{K}),(0,{D}) d={d}: coin-proof fixed state {"FOUND" if r[0] else "none"}, '
                  f'coin-proof period-2 pair {"FOUND" if r[1] else "none"}' + more, flush=True)


def surround_skin(R, d, kind='surround'):
    """Two other skins under the hull face x+y+z = R (not in Lean). Real cells: the face's own pyramid, the hull
    cells with x, y, z >= 0 in layers 0..d-1. 'pyramid': coins only in the pyramid's layers d, d+1, everything else
    dead. 'surround': every other hull cell of layers 0..d+1 is a coin as well (the neighbouring faces' cells,
    whose own chaos the coins stand for)."""
    rng = range(-R, R + 1)
    oc = [(x, y, z) for x in rng for y in rng for z in rng if sl.is_cell((x, y, z)) and abs(x) + abs(y) + abs(z) <= R]
    lay = lambda p: (R - sum(p)) // 2
    pyr = lambda p: min(p) >= 0
    real = [p for k in range(d) for p in oc if lay(p) == k and pyr(p)]
    if kind == 'pyramid':
        coin = [p for k in (d, d + 1) for p in oc if lay(p) == k and pyr(p)]
    else:
        coin = [p for k in range(d + 2) for p in oc if lay(p) == k and (k >= d or not pyr(p))]
    return real, coin, (lambda q: q)


def surround():
    for kind in ('pyramid', 'surround'):
        for d in (4, 5, 6):
            for R in (7, 9, 11, 13):
                real, coin, red = surround_skin(R, d, kind)
                F = sum(1 for p in real if sum(p) == R)
                band = [i for i, p in enumerate(real) if sum(p) <= R - 2 * (d - 3)]
                r1 = coin_proof_cycle(real, coin, red, F, band, 1)
                r2 = coin_proof_cycle(real, coin, red, F, band, 2) if kind == 'surround' and R <= 11 else None
                r3 = (coin_proof_cycle(real, coin, red, F, list(range(len(real))), 1)
                      if kind == 'surround' and d <= 5 and R >= 9 else None)
                print(f'{kind} R={R} d={d} (real {len(real)}, coins {len(coin)}): coin-proof fixed state with live '
                      f'face and band {"FOUND" if r1 else "none"}' +
                      ('' if r2 is None else f', period-2 pair {"FOUND" if r2 else "none"}') +
                      ('' if r3 is None else f', coin-proof fixed state with a live face at all '
                       f'{"FOUND" if r3 else "none"}'), flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'search':
        a = [int(t) for t in sys.argv[2:]]
        for R, d in zip(a[0::2], a[1::2]):
            cells = search(R, d)
            ok, _ = is_frozen(R, d, cells)
            print(R, d, len(cells), 'frozen' if ok else 'NOT FROZEN', cells, flush=True)
    elif sys.argv[1] == 'torus':
        torus()
    elif sys.argv[1] == 'surround':
        surround()
    else:
        lean()
