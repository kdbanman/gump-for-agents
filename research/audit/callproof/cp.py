#!/usr/bin/env python3
"""cp (referee of the call-law proof, REVIEW-signals-9.md section 3): my own stepper and my own geometry helpers.

Stepper.  Written from the semantics of reference/oracle.py (doubled coordinates, exactly one odd coordinate, the 12
offsets of a face, B45/S345), not from any stepper under research/audit/signals9/ or research/signals/.  It is a
sparse stepper on the INFINITE lattice (H=None) or on the oracle's array-index torus of even side H: live cells are
int64 keys, every live cell pushes one count to each of its 12 neighbours, np.unique counts them.  check_stepper.py
compares it with oracle.step.

Reused from the repository (and nothing else): the initial cells in research/signals/push9/objects/call9.json
(capL, capR, stators, sites, runs[0].extra = the 162 cells of the line at rest, runs[0].ops[3][2] = the two cells of
the CALL, runs[0].crossings[0] + 4 = the crossing unit c = 35) and the conventions that go with them: unit u = cells
with x in {2u, 2u + 1}; one unit along the wire is (x + 2, y, z - 2); a hex letter = stators + the sites whose bit is
set, capL four units before the first letter and capR right after the last.
"""
import os, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
SCRATCH = os.path.join(ROOT, 'research', 'scratch', 'audit_callproof')

# ------------------------------------------------------------------ the stepper
OFF = 1 << 19                      # coordinates are shifted by an even constant so that keys are non-negative
SH = 21
MASK = (1 << SH) - 1


def enc(c):
    return ((int(c[0]) + OFF) << (2 * SH)) | ((int(c[1]) + OFF) << SH) | (int(c[2]) + OFF)


def dec(k):
    k = int(k)
    return ((k >> (2 * SH)) - OFF, ((k >> SH) & MASK) - OFF, (k & MASK) - OFF)


def my_offsets(axis):
    """the 12 neighbours of a face with normal `axis`: 4 coplanar faces met at a corner, 8 perpendicular faces met at
    an edge (docs/AUTOMATON.md section 2; asserted equal to oracle.offsets in check_stepper.py)"""
    others = [i for i in range(3) if i != axis]
    out = []
    for s in (-2, 2):
        for t in (-2, 2):
            o = [0, 0, 0]; o[others[0]] = s; o[others[1]] = t; out.append(tuple(o))
    for s in (-1, 1):
        for b in others:
            for t in (-1, 1):
                o = [0, 0, 0]; o[axis] = s; o[b] = t; out.append(tuple(o))
    return out


_DELTA = [np.array([(o[0] << (2 * SH)) + (o[1] << SH) + o[2] for o in my_offsets(a)], np.int64) for a in range(3)]
_OFFS = [np.array(my_offsets(a), np.int64) for a in range(3)]


def keys_of(cells):
    return np.unique(np.array([enc(c) for c in cells], np.int64)) if len(cells) else np.zeros(0, np.int64)


def cells_of(keys):
    return frozenset(dec(k) for k in keys.tolist())


def step_keys(keys, H=None, birth=(4, 5), survive=(3, 4, 5)):
    """one generation; keys = sorted unique int64 keys of the live cells"""
    if len(keys) == 0:
        return keys
    x = (keys >> (2 * SH)) & 1; y = (keys >> SH) & 1
    ax = np.where(x == 1, 0, np.where(y == 1, 1, 2))
    parts = []
    for a in range(3):
        ka = keys[ax == a]
        if len(ka) == 0:
            continue
        if H is None:
            parts.append((ka[:, None] + _DELTA[a][None, :]).ravel())
        else:                                   # the array-index torus of even side H: coordinates taken mod H
            cx = (ka >> (2 * SH)) - OFF; cy = ((ka >> SH) & MASK) - OFF; cz = (ka & MASK) - OFF
            for o in _OFFS[a]:
                parts.append((((cx + o[0]) % H + OFF) << (2 * SH)) | (((cy + o[1]) % H + OFF) << SH) | ((cz + o[2]) % H + OFF))
    nb = np.concatenate(parts)
    u, n = np.unique(nb, return_counts=True)
    live = np.isin(u, keys, assume_unique=True)
    keep = np.where(live, np.isin(n, survive), np.isin(n, birth))
    return u[keep]


def step(cells, H=None, **kw):
    return cells_of(step_keys(keys_of(cells), H, **kw))


def orbit(cells, T, events=None, H=None):
    """states at generations 0..T as frozensets; events = {t: cells made live in the state of generation t}"""
    k = keys_of(cells); out = []
    for t in range(T + 1):
        if events and t in events:
            add = keys_of(events[t])
            assert not np.isin(add, k).any(), 'a cell to be made live is live'
            k = np.union1d(k, add)
        out.append(cells_of(k))
        if t < T:
            k = step_keys(k, H)
    return out


# ------------------------------------------------------------------ the objects
_D = json.load(open(os.path.join(ROOT, 'research', 'signals', 'push9', 'objects', 'call9.json')))
CAPL = [tuple(q) for q in _D['capL']]
CAPR = [tuple(q) for q in _D['capR']]
STATORS = [tuple(q) for q in _D['stators']]
SITES = [tuple(q) for q in _D['sites']]
LINE = frozenset(tuple(q) for q in _D['runs'][0]['extra'])
CALL = [tuple(q) for q in _D['runs'][0]['ops'][3][2]]
assert _D['runs'][0]['ops'][3][1] == [] and len(CALL) == 2 and len(LINE) == 162
C = 4 + _D['runs'][0]['crossings'][0]          # the crossing unit, 35
W = C + 1                                      # first unit of the stretch
E1 = (1 + 2 * C, 2, 0 - 2 * C)                 # the cell (1,2,0) of unit c: (71, 2, -70)
T0 = 29                                        # the generation at which E1 is made live in V_k


def along(q, n):
    return (q[0] + 2 * n, q[1], q[2] - 2 * n)


def letter_cells(ch, u=0):
    h = int(ch, 16)
    return frozenset(along(q, u) for q in STATORS) | frozenset(along(SITES[j], u) for j in range(4) if h >> j & 1)


def wire(word, first, caps=True):
    """the letters of `word` on units first, first + 1, ..; with caps: capL moved to unit first - 4, capR to the unit
    after the last letter (the convention of call9.json's note, where first = 4)"""
    cells = set()
    for i, ch in enumerate(word):
        cells |= letter_cells(ch, first + i)
    if caps:
        cells |= {along(q, first - 4) for q in CAPL} | {along(q, first + len(word)) for q in CAPR}
    return frozenset(cells)


def store(k, nL, nR):
    """capped wire 7^nL d^k f 7^nR with the first d at unit W; returns cells, first unit, last unit"""
    word = '7' * nL + 'd' * k + 'f' + '7' * nR
    first = W - nL
    return wire(word, first), first, first + len(word) - 1


def unit(q):
    return q[0] >> 1


def slab(cells, u):
    """the cells of unit u, moved to unit 0"""
    return frozenset(along(q, -u) for q in cells if q[0] >> 1 == u)


def slabs(cells, lo, hi):
    d = {u: set() for u in range(lo, hi + 1)}
    for q in cells:
        u = q[0] >> 1
        if lo <= u <= hi:
            d[u].add(along(q, -u))
    return {u: frozenset(s) for u, s in d.items()}


L7 = letter_cells('7'); LB = letter_cells('b')


def tape_letters(cells, lo, hi):
    """the word on units lo..hi if every one of those slabs holds exactly the cells of a 7 or of a b; else None"""
    s = slabs(cells, lo, hi); out = []
    for u in range(lo, hi + 1):
        if s[u] == L7: out.append('7')
        elif s[u] == LB: out.append('b')
        else: return None
    return ''.join(out)


def lead(t):
    return C + 3 - (t - 28) // 2


def nbrs(q):
    a = 0 if q[0] & 1 else 1 if q[1] & 1 else 2
    return [(q[0] + o[0], q[1] + o[1], q[2] + o[2]) for o in my_offsets(a)]


def in_tube(q):
    """the wire's diagonal hull widened to hold E1"""
    return 1 <= q[0] + q[1] + q[2] <= 5 and -1 <= q[0] - q[1] + q[2] <= 5


def _oracle():
    import sys
    p = os.path.join(ROOT, 'reference')
    if p not in sys.path:
        sys.path.insert(0, p)
    import oracle
    return oracle


class Box:
    """oracle.step on a rectangular array in which nothing wraps (my own construction)"""
    def __init__(self, cells, pad=14):
        pts = np.array(list(cells), np.int64)
        lo = pts.min(0) - pad; lo -= lo % 2
        shape = pts.max(0) + pad + 1 - lo; shape += shape % 2
        self.org = tuple(int(v) for v in lo); self.shape = tuple(int(v) for v in shape)
        par = np.indices(self.shape) % 2
        self.m = [(par[a] == 1) & (par.sum(0) == 1) for a in range(3)]       # oracle.masks' formula
        self.h = np.zeros(self.shape, np.int8)
        for q in cells:
            self.set(q)

    def set(self, q):
        i = tuple(q[a] - self.org[a] for a in range(3))
        assert (self.m[0] | self.m[1] | self.m[2])[i] and self.h[i] == 0
        self.h[i] = 1

    def step(self):
        self.h = _oracle().step(self.h, self.m); h = self.h
        assert not (h[:4].any() or h[-4:].any() or h[:, :4].any() or h[:, -4:].any() or h[:, :, :4].any() or h[:, :, -4:].any()), 'near the seam'

    def cells(self):
        return frozenset((int(a) + self.org[0], int(b) + self.org[1], int(c) + self.org[2]) for a, b, c in zip(*np.nonzero(self.h)))


class Tally:
    def __init__(self): self.ok = True
    def say(self, ok, text):
        self.ok &= bool(ok)
        print(('PASS  ' if ok else 'FAIL  ') + text, flush=True)
    def end(self):
        print('ALL PASS' if self.ok else 'SOME FAIL', flush=True)
        return 0 if self.ok else 1
