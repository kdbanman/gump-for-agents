#!/usr/bin/env python3
"""The auditor's own reading of the Lean definitions, in Python (no Lean is run here).

Everything is transliterated by hand from the Lean sources under review
(research/scratch/blast-wt3/research/blast/lean/Gump/, commit 2acf2af), except the data lists (offsets, cell
lists), which are parsed from the Lean files. A statement checked with this file is checked against *this reading*
of the Lean text and against reference/oracle.py's rule (rule_tie.py ties the two); it is not a check of the proofs.
"""
import os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
LEAN = os.environ.get('BLAST_LEAN', os.path.join(ROOT, 'research', 'scratch', 'blast-wt3', 'research', 'blast', 'lean'))
PT = re.compile(r'⟨\s*(-?\d+),\s*(-?\d+),\s*(-?\d+)\s*⟩')


def src(name):
    return open(os.path.join(LEAN, 'Gump', name), encoding='utf-8').read()


def lean_list(fname, defname):
    """`def NAME : List Pt := [⟨..⟩, ...]` from Gump/FNAME, as a list of triples."""
    s = src(fname)
    m = re.search(r'^def ' + re.escape(defname) + r'\s*:\s*List Pt\s*:=\s*\[(.*?)\]', s, re.M | re.S)
    if not m:
        raise KeyError(f'{defname} not in {fname}')
    return [tuple(map(int, t)) for t in PT.findall(m.group(1))]


def lean_offsets():
    """Gump.offsets from Basic.lean: {axis index: [12 triples]} (own parser, not difftest.py's)."""
    s = src('Basic.lean')
    blk = s[s.index('def offsets : Axis → List Pt'):s.index('def nbrs')]
    out = {}
    for ax, body in re.findall(r'\|\s*\.(X|Y|Z)\s*=>\s*\[(.*?)\]', blk, re.S):
        out['XYZ'.index(ax)] = [tuple(map(int, t)) for t in PT.findall(body)]
    return out


OFFS = lean_offsets()


# --- Gump/Basic.lean, by hand ---------------------------------------------------------------------------------
def is_cell(p):          # Pt.isCell: exactly one odd coordinate (Lean's Int % is non-negative, as Python's)
    x, y, z = p
    return (x % 2 != 0 and y % 2 == 0 and z % 2 == 0) or (x % 2 == 0 and y % 2 != 0 and z % 2 == 0) or \
           (x % 2 == 0 and y % 2 == 0 and z % 2 != 0)


def axis(p):             # Pt.axis: X if x odd, else Y if y odd, else Z
    return 0 if p[0] % 2 != 0 else (1 if p[1] % 2 != 0 else 2)


def nbrs(p):             # nbrs p = (offsets p.axis).map (p + ·)
    return [(p[0] + o[0], p[1] + o[1], p[2] + o[2]) for o in OFFS[axis(p)]]


def rule(alive, n):      # rule: if alive then 3 ≤ n ≤ 5 else n = 4 ∨ n = 5
    return (3 <= n <= 5) if alive else (n == 4 or n == 5)


def step(live):
    """Gump.step on a finite set of live points (the candidates are those of Gump.stepFin)."""
    cand = set(live)
    for p in live:
        cand.update(nbrs(p))
    return frozenset(p for p in cand
                     if is_cell(p) and rule(p in live, sum(1 for q in nbrs(p) if q in live)))


def run(live, n):
    live = frozenset(live)
    for _ in range(n):
        live = step(live)
    return live


# --- Gump/TapeBase.lean, Tape.lean, Unzip.lean, by hand ---------------------------------------------------------
def unit_of(p):          # unitOf p = p.x / 2 (floor)
    return p[0] // 2


def shift_pt(k, p):      # shiftPt k p = (x + 2k, y, z − 2k)
    return (p[0] + 2 * k, p[1], p[2] - 2 * k)


CELLS = {'C': [(0, 1, 2), (0, 1, 4), (0, 2, 3), (1, 0, 0), (1, 0, 2)],      # Tape.cellsOf
         'B': [(0, 1, 2), (0, 1, 4), (1, 0, 0), (1, 0, 2), (1, 0, 4)]}


def hex_cells(h):        # Unzip.hexCells
    out = [(0, 1, 2), (0, 1, 4)]
    for bit, c in ((0, (1, 0, 0)), (1, (1, 0, 2)), (2, (1, 0, 4)), (3, (0, 2, 3))):
        if h >> bit & 1:
            out.append(c)
    return out


def ucfg(f, lo, hi):
    """Tape.Signals.ucfg f restricted to the units lo .. hi: unit u holds f(u) moved u units."""
    return frozenset(shift_pt(u, c) for u in range(lo, hi + 1) for c in f(u))


def tape(w, lo, hi):     # Tape.tape w on the units lo .. hi
    return ucfg(lambda u: CELLS[w(u)], lo, hi)


def window(live, lo, hi):
    return frozenset(p for p in live if lo <= unit_of(p) <= hi)


def pulses(k, lead):     # Unzip.pulses
    return lambda u: 'C' if (lead <= u < lead + 2 * k and (u - lead) % 2 == 0) else 'B'


def store_word(k):       # Unzip.storeWord: d^k f on the units 0 .. k in wire B
    return lambda u: 13 if 0 <= u < k else (15 if u == k else 7)


def oracle():
    sys.path.insert(0, os.path.join(ROOT, 'reference'))
    import oracle as o
    return o
