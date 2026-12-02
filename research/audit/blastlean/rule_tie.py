#!/usr/bin/env python3
"""Is the Lean rule gump's? The auditor's hand transliteration of Gump/Basic.lean (leanlib.py) against
reference/oracle.py. No Lean is run: this ties the Lean *text*, as read by the auditor, to the oracle.

    python3 -B research/audit/blastlean/rule_tie.py        (about 1 minute, one core)

1. the 36 offset triples parsed from Basic.lean equal oracle.offsets(axis) as sets, 12 distinct per axis;
2. every one of the 3 x 2^13 states of a cell and its twelve neighbours: Lean-reading step at the centre equals
   the oracle's step at the centre (the whole input space of the rule at a cell, each orientation);
3. soups (several shapes and densities, coordinates straddling zero for the Lean reading): every generation of
   the Lean-reading step equals oracle.step as a set, up to 40 generations or a repeat;
4. the points that are not cells stay dead (step from a state with live non-cells).
Exit 0 iff all hold.
"""
import itertools, sys
import numpy as np
import leanlib as L

o = L.oracle()
ok = True

# 1
for a in range(3):
    lo, oo = L.OFFS[a], o.offsets(a)
    good = len(lo) == 12 and len(set(lo)) == 12 and set(lo) == set(oo)
    ok &= good
    print(f'offsets axis {"XYZ"[a]}: {len(lo)} in Basic.lean, {len(set(lo))} distinct, equal to oracle.offsets as a set: {good}')
print('rule: B', [n for n in range(13) if L.rule(False, n)], 'S', [n for n in range(13) if L.rule(True, n)],
      '; oracle B', list(o.BIRTH), 'S', list(o.SURVIVE))
ok &= [n for n in range(13) if L.rule(False, n)] == list(o.BIRTH) and [n for n in range(13) if L.rule(True, n)] == list(o.SURVIVE)

# 2: one small torus per state would be slow; the oracle side is done in batches of copies far apart
H = 20
m = o.masks(H)
bad = 0
tested = 0
for a in range(3):
    unit = np.eye(3, dtype=int)[a]
    centres = [np.array([4 + 8 * i, 4 + 8 * j, 4 + 8 * k]) + unit for i in range(2) for j in range(2) for k in range(2)]
    offs = o.offsets(a)                       # the oracle's own order; states are over the oracle's offsets
    for base in range(0, 1 << 13, 8):
        h = np.zeros((H, H, H), np.int8)
        for c, mask in zip(centres, range(base, base + 8)):
            if mask >> 12 & 1:
                h[tuple(c)] = 1
            for b, off in enumerate(offs):
                if mask >> b & 1:
                    h[tuple(c + np.array(off))] = 1
        hn = o.step(h, m)
        live = frozenset(map(tuple, np.argwhere(h == 1) - 10))     # shifted by an even vector: negative coords
        ln = L.step(live)
        for c in centres:
            tested += 1
            if bool(hn[tuple(c)]) != (tuple(c - 10) in ln):
                bad += 1
print(f'local: {tested} neighbourhood states (3 axes x 8192), mismatches at the centre: {bad}')
ok &= bad == 0 and tested == 3 * 8192

# 3
rng_cases = [(3, 3, 3, 0.4, 1), (5, 5, 5, 0.3, 2), (5, 5, 5, 0.5, 3), (6, 6, 6, 0.4, 4), (8, 2, 2, 0.6, 5),
             (1, 7, 7, 0.5, 6), (4, 4, 4, 0.9, 7), (4, 4, 4, 1.0, 8), (7, 7, 7, 0.15, 9), (6, 6, 6, 0.65, 10)]
gens = 0
sbad = 0
for hx, hy, hz, d, seed in rng_cases:
    H = 2 * (hx + hy + hz) + 16
    m = o.masks(H)
    c = H // 2
    box = np.zeros((H, H, H), bool)
    box[c - hx:c + hx + 1, c - hy:c + hy + 1, c - hz:c + hz + 1] = True
    h = ((np.random.default_rng(seed).random((H, H, H)) < d) & (m[0] | m[1] | m[2]) & box).astype(np.int8)
    shift = (H // 2) & ~1
    live = frozenset(map(tuple, np.argwhere(h == 1) - shift))
    seen = {h.tobytes()}
    for g in range(40):
        h = o.step(h, m)
        live = L.step(live)
        gens += 1
        assert not (h[:2].any() or h[-2:].any() or h[:, :2].any() or h[:, -2:].any() or h[:, :, :2].any() or h[:, :, -2:].any())
        if frozenset(map(tuple, np.argwhere(h == 1) - shift)) != live:
            sbad += 1
        if h.tobytes() in seen:
            break
        seen.add(h.tobytes())
print(f'soups: {len(rng_cases)} seeds, {gens} generations compared state for state, mismatching generations: {sbad}')
ok &= sbad == 0

# 4
junk = frozenset([(0, 0, 0), (1, 1, 0), (1, 1, 1), (2, 2, 2), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)])
after = L.step(junk)
good = all(L.is_cell(p) for p in after) and after == frozenset([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)])
print(f'non-cells: live non-cells are dead after one step and do not disturb the cube still life: {good}')
ok &= good
print('rule_tie:', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
