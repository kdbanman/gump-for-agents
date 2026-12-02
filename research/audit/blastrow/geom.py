#!/usr/bin/env python3
"""Outside referee's geometry check for research/blast/b2free/PROOF.md (the line Lambda_L and the row R_L).

Built only from docs/AUTOMATON.md and reference/oracle.py (offsets, masks, step). Nothing is imported from
research/blast/.

  geom.py roles                 the 12 neighbours of a line cell and of the two kinds of row cell, by layer
  geom.py exist  LMAX           for L = 3..LMAX: is the line / the row realised (no two roles on one cell)
                                in (a) the oracle's cubic torus H = 2L (line) or H = L (row),
                                   (b) the quotient of the lattice by the single period vector (infinite cylinder)
  geom.py validate L N [k]      N random generations: oracle.step on the torus H = 2Lk (line) with the state and
                                the coins made periodic with period L, everything else dead, against the closed form
                                x'_j = 1{x_{j-1}+x_j+x_{j+1}+b_j >= 4};  k = 1 is the session's own torus
  geom.py rowvalidate L N [k]   the same for the row on the torus H = Lk
  geom.py open  L               shows that the line is not a closed vessel of gump: a cell of the same layer off
                                the line is born in one oracle step when its own three cells beneath are alive
"""
import sys, os, itertools
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "reference"))
import oracle                                                    # ground truth: offsets, masks, step

D = (1, 1, 1)                                                    # the body diagonal; layer s = x + y + z


def axis_of(p):
    odd = [i for i in range(3) if p[i] % 2]
    assert len(odd) == 1, p
    return odd[0]


def nbrs(p):
    return [tuple(p[i] + o[i] for i in range(3)) for o in oracle.offsets(axis_of(p))]


def line_cells(L, n=None):
    return [(1, 2 * j, -2 * j) for j in range(L if n is None else n)]


def row_cells(L, n=None):
    return [(1 + m, -m, 0) for m in range(L if n is None else n)]


def classify(cells, idx_period):
    """For a list of vessel cells (an infinite periodic family is passed as its first idx_period members; the
    neighbours on the vessel are recognised in the unquotiented lattice by membership of the infinite family).
    Returns per cell: dict role -> list of lattice points, roles 'vessel', 'coin1', 'coin2', 'dead'."""
    out = []
    for p in cells:
        r = {"vessel": [], "coin1": [], "coin2": [], "dead": []}
        s0 = sum(p)
        for q in nbrs(p):
            ds = sum(q) - s0
            if ds == 0:
                r["vessel" if on_family(q, cells) else "dead"].append(q)
            elif ds == -2:
                r["coin1"].append(q)
            elif ds == -4:
                r["coin2"].append(q)
            else:
                r["dead"].append(q)
        out.append(r)
    return out


FAMILY = None


def on_family(q, cells):
    return FAMILY(q)


def is_line(q):
    return q[0] == 1 and q[1] % 2 == 0 and q[1] + q[2] == 0


def is_row(q):
    return q[2] == 0 and q[0] + q[1] == 1


def canon_torus(H):
    return lambda p: tuple(c % H for c in p)


def canon_cyl(v):
    """Quotient of Z^3 by the rank-one lattice Z v (v has a non-zero coordinate i): reduce coordinate i."""
    i = next(k for k in range(3) if v[k])
    def f(p):
        k = p[i] // v[i] if v[i] > 0 else -((-p[i]) // (-v[i]))
        k = (p[i] - (p[i] % abs(v[i]))) // v[i]
        return tuple(p[a] - k * v[a] for a in range(3))
    return f


def realised(cells, fam, canon):
    """Is the vessel with its roles realised in the quotient given by canon?  Returns (ok, list of problems)."""
    global FAMILY
    FAMILY = fam
    roles = classify(cells, len(cells))
    prob = []
    vs = [canon(p) for p in cells]
    if len(set(vs)) != len(vs):
        prob.append("vessel cells collide")
    where = {}                                                   # quotient cell -> set of roles it plays
    for j, (p, r) in enumerate(zip(cells, roles)):
        qs = [canon(q) for k in r for q in r[k]]
        if len(set(qs)) != 12 or canon(p) in qs:
            prob.append(f"cell {j}: its 12 neighbours are not 12 distinct other cells")
        if sorted(canon(q) for q in r["vessel"]) != sorted([vs[(j - 1) % len(vs)], vs[(j + 1) % len(vs)]]) or \
                len(r["vessel"]) != 2 or vs[(j - 1) % len(vs)] == vs[(j + 1) % len(vs)]:
            prob.append(f"cell {j}: vessel neighbours are not the two distinct ring neighbours")
        if len(r["coin1"]) != 2 or len(r["coin2"]) != 1:
            prob.append(f"cell {j}: coins beneath are not 2 + 1")
        for k in ("coin1", "coin2", "dead"):
            for q in r[k]:
                where.setdefault(canon(q), set()).add(k)
    for v in vs:
        where.setdefault(v, set()).add("vessel")
    for c, ks in where.items():
        if len(ks) > 1:
            prob.append(f"cell {c} plays roles {sorted(ks)}")
    return (not prob), prob, roles


def sharing(cells, roles, canon):
    """Which pairs of vessel cells share a coin cell, and how many distinct coin cells there are."""
    owner = {}
    for j, r in enumerate(roles):
        for k in ("coin1", "coin2"):
            for q in r[k]:
                owner.setdefault((canon(q), k), []).append(j)
    shared = sorted(tuple(v) for v in owner.values() if len(v) > 1)
    return len(owner), shared


def cmd_roles():
    for name, p in (("line cell p_0 = (1,0,0)", (1, 0, 0)), ("row cell p_0 = (1,0,0) [normal x]", (1, 0, 0)),
                    ("row cell p_1 = (2,-1,0) [normal y]", (2, -1, 0))):
        fam = is_line if name.startswith("line") else is_row
        print(name)
        for q in nbrs(p):
            ds = sum(q) - sum(p)
            tag = {0: "same layer", -2: "one layer in ", -4: "two layers in", 2: "one layer out", 4: "two layers out"}[ds]
            print(f"   {str(q):>14}  ds={ds:+d}  {tag}{'   ON THE VESSEL' if ds == 0 and fam(q) else ''}")


def cmd_exist(LMAX):
    print("line Lambda_L: cells (1,2j,-2j), period (0,2L,-2L)")
    for L in range(2, LMAX + 1):
        cells = line_cells(L)
        a, pa, ra = realised(cells, is_line, canon_torus(2 * L))
        b, pb, rb = realised(cells, is_line, canon_cyl((0, 2 * L, -2 * L)))
        n, sh = sharing(cells, rb, canon_cyl((0, 2 * L, -2 * L)))
        print(f"  L={L:2d}  torus H=2L: {'OK ' if a else 'NOT REALISED'}  cylinder: {'OK ' if b else 'NOT REALISED'}"
              f"  coin cells (cylinder): {n} distinct, shared pairs: {sh}" + ("" if a else f"   e.g. {pa[-1]}"))
    print("row R_L: cells (1+m,-m,0), period (L,-L,0), L even")
    for L in range(2, LMAX + 1, 2):
        cells = row_cells(L)
        a, pa, ra = realised(cells, is_row, canon_torus(L))
        b, pb, rb = realised(cells, is_row, canon_cyl((L, -L, 0)))
        n, sh = sharing(cells, rb, canon_cyl((L, -L, 0)))
        kinds = sorted({k for (c, k), v in _owners(cells, rb, canon_cyl((L, -L, 0))).items() if len(v) > 1})
        print(f"  L={L:2d}  torus H=L: {'OK ' if a else 'NOT REALISED'}  cylinder: {'OK ' if b else 'NOT REALISED'}"
              f"  coin cells (cylinder): {n} distinct = {n / L:.2f} L, shared pairs: {sh} of kind {kinds}"
              + ("" if a else f"   e.g. {pa[-1]}") + ("" if b else f"   cyl: {pb[-1]}"))


def _owners(cells, roles, canon):
    owner = {}
    for j, r in enumerate(roles):
        for k in ("coin1", "coin2"):
            for q in r[k]:
                owner.setdefault((canon(q), k), []).append(j)
    return owner


def closed_form(x, b):
    L = len(x)
    return np.array([1 if x[(j - 1) % L] + x[j] + x[(j + 1) % L] + b[j] >= 4 else 0 for j in range(L)], np.int8)


def run_validate(kind, L, N, k, seed=1):
    """oracle.step on the cubic torus H, state and coins periodic with period L along the vessel."""
    global FAMILY
    fam, cellsf, H = (is_line, line_cells, 2 * L * k) if kind == "line" else (is_row, row_cells, L * k)
    FAMILY = fam
    cells = cellsf(L, L * k)                                     # k periods of the vessel
    roles = classify(cells, L)
    m = oracle.masks(H)
    canon = canon_torus(H)
    okgeo, prob, _ = realised(cells, fam, canon)
    rng = np.random.default_rng(seed)
    # coin cells, identified up to the period: the coin "slot" (j mod L, which neighbour) -> one random bit;
    # two slots that are the same lattice cell get the same bit (the row's shared cells).
    slot = {}
    for j, r in enumerate(roles):
        for kk in ("coin1", "coin2"):
            for q in r[kk]:
                slot.setdefault(canon(q), []).append((j, kk))
    # union-find of coin cells under the period shift (copies of one cell of the quotient ring get one bit)
    cls = {}
    for c, lst in slot.items():
        key = None
        for (j, kk) in lst:
            q0 = [q for q in roles[j][kk] if canon(q) == c][0]
            base = cells[j]
            rel = tuple(q0[a] - base[a] for a in range(3))
            cand = (j % L, rel)
            # canonical name of this physical coin up to the period: the smallest (j mod L, offset) naming it
            key = cand if key is None else min(key, cand)
        cls[c] = key
    names = sorted(set(cls.values()))
    mism = neg = 0
    for g in range(N):
        x = rng.integers(0, 2, L).astype(np.int8)
        bit = {nm: int(rng.integers(0, 2)) for nm in names}
        # all names of a physical coin must carry one bit: merge names that denote the same quotient cell
        h = np.zeros((H, H, H), np.int8)
        for j, p in enumerate(cells):
            h[canon(p)] = x[j % L]
        for c in slot:
            h[c] = bit[cls[c]]
        n = oracle.step(h, m)
        got = np.array([n[canon(cells[j])] for j in range(L)], np.int8)
        b = [sum(h[canon(q)] for kk in ("coin1", "coin2") for q in roles[j][kk]) for j in range(L)]
        want = closed_form(x, b)
        mism += int((got != want).sum())
        # negative control: closed form with the wrong ring neighbour (j+2 for j+1)
        wrong = np.array([1 if x[(j - 1) % L] + x[j] + x[(j + 2) % L] + b[j] >= 4 else 0 for j in range(L)], np.int8)
        neg += int((got != wrong).sum())
    print(f"{kind} L={L} torus H={H} (k={k} periods) geometry realised: {okgeo}"
          + ("" if okgeo else f" [{prob[-1]}]")
          + f"; {N} random generations: oracle.step vs closed form mismatches = {mism}; negative control = {neg}"
          + ("   PASS" if mism == 0 and neg > 0 else "   FAIL"))
    return mism


def cmd_open(L):
    """Full line, all its coins alive, and additionally the three cells beneath ONE off-line cell of the layer."""
    H = 2 * L
    m = oracle.masks(H); canon = canon_torus(H)
    global FAMILY
    FAMILY = is_line
    cells = line_cells(L)
    roles = classify(cells, L)
    h = np.zeros((H, H, H), np.int8)
    for p in cells: h[canon(p)] = 1
    for r in roles:
        for kk in ("coin1", "coin2"):
            for q in r[kk]: h[canon(q)] = 1
    c = (2, -1, 0)                                               # = p_0 + (1,-1,0): same layer, normal y, off the line
    assert sum(c) == 1 and not is_line(c)
    n1 = oracle.step(h, m)
    off = [canon(q) for r in roles for q in r["dead"] if sum(q) == 1]
    print(f"L={L}: line full, its 3L coins alive, the rest dead: off-line cells of the layer alive after one step: "
          f"{sum(int(n1[q]) for q in set(off))} (cell c={c} has {sum(int(h[canon(q)]) for q in nbrs(c))} live neighbour)")
    for q in nbrs(c):
        if sum(q) < 1: h[canon(q)] = 1                           # c's own three cells beneath
    n2 = oracle.step(h, m)
    print(f"      the same with c's own three cells beneath alive too: c has "
          f"{sum(int(h[canon(q)]) for q in nbrs(c))} live neighbours and is "
          f"{'BORN' if n2[canon(c)] else 'not born'} in one oracle step")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "roles": cmd_roles()
    elif a[0] == "exist": cmd_exist(int(a[1]))
    elif a[0] in ("validate", "rowvalidate"):
        r = run_validate("line" if a[0] == "validate" else "row", int(a[1]), int(a[2]), int(a[3]) if len(a) > 3 else 1)
        sys.exit(1 if r else 0)
    elif a[0] == "open": cmd_open(int(a[1]))


def cmd_wall(L):
    """Is 'every other cell dead' kept by gump's rule itself, or is it a wall that the rule would break?
    For every lattice cell outside (vessel + its coin cells): the number of its 12 neighbours inside that set
    (quotient by the single period).  A cell with >= 4 can be born from the model's own cells."""
    global FAMILY
    for kind, fam, cellsf, v in (("line", is_line, line_cells, (0, 2 * L, -2 * L)),
                                 ("row", is_row, row_cells, (L, -L, 0))):
        if kind == "row" and L % 2: continue
        FAMILY = fam
        canon = canon_cyl(v)
        cells = cellsf(L)
        roles = classify(cells, L)
        inside = {canon(p) for p in cells} | {canon(q) for r in roles for kk in ("coin1", "coin2") for q in r[kk]}
        cnt = {}
        for p in inside:                                   # candidates: all neighbours of the set
            for q in nbrs(p):
                c = canon(q)
                if c in inside: continue
                cnt[c] = sum(1 for w in nbrs(q) if canon(w) in inside)
        by_layer = {}
        for c, n in cnt.items():
            s = sum(c)
            by_layer.setdefault(s, []).append(n)
        print(f"{kind} L={L}: cells outside (vessel + coins), by layer s (vessel layer is s=1): max number of neighbours inside the set")
        for s in sorted(by_layer, reverse=True):
            mx = max(by_layer[s]); n4 = sum(1 for n in by_layer[s] if n >= 4)
            print(f"    s={s:+d}: {len(by_layer[s]):3d} cells, max {mx}, cells with >= 4 (can be born): {n4}"
                  + ("   <-- in the vessel's own layer: the model needs a WALL here" if s == 1 and n4 else ""))
        # one oracle step from 'vessel full, all coins alive' on a torus that realises the vessel
        k = 2 if (kind == "line" and L == 4) or (kind == "row" and L == 4) else 1
        H = (2 * L if kind == "line" else L) * k
        m = oracle.masks(H); ct = canon_torus(H)
        cl = cellsf(L, L * k); rl = classify(cl, L * k)
        h = np.zeros((H, H, H), np.int8)
        for p in cl: h[ct(p)] = 1
        for r in rl:
            for kk in ("coin1", "coin2"):
                for q in r[kk]: h[ct(q)] = 1
        n1 = oracle.step(h, m)
        ins = {ct(p) for p in cl} | {ct(q) for r in rl for kk in ("coin1", "coin2") for q in r[kk]}
        born1 = [c for c in map(tuple, np.argwhere(n1 == 1)) if c not in ins]
        lay = lambda c: next(s for s in (1, 3, 5, -1, -3, -5, -7, 7) if (sum(c) - s) % H == 0) if H > 8 else None
        inl = [c for c in born1 if (sum(c) - 1) % H == 0] if H >= 12 else born1
        print(f"    oracle.step (torus H={H}) from 'vessel full, all coins alive': {len(born1)} cells born outside the set"
              f", of which in the vessel's layer (s = 1 mod H): {len(inl)}")


if __name__ == "__main__" and sys.argv[1] == "wall":
    cmd_wall(int(sys.argv[2]))
