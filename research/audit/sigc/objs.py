#!/usr/bin/env python3
"""Initial data for the audit, read from committed files (cells only; no code of theirs is imported):

  research/signals/push7/objects7.json      the two train bases; the push's line record (for the mirrored end 70)
  research/signals/push7/signals7_5f.json   the cells of the signal kinds on the (5f) train (generation 1, even unit)
  research/signals/push7/wireB_caps.json    125 receiving caps and 5 guns at C <= 37
  research/audit/signals7/guns_changed.json the review's 34 guns (cap cells, the review's ids 723..756)

Reused conventions (stated in REVIEW-signals-c-rows.md): unit(p) = p.x >> 1, one unit = (2,0,-2); a gun is given as
the cells of units >= 6 at generation 0 with the (5f) train on units < 6; the names of the kinds in file order
(the review's census7a.NAMES['5f']); the mirror (x,y,z) -> (z-4, y, x+4) between the absorber and the gun frame.
"""
import os, json
from tube import ROOT, unit, tr

PUSH = os.path.join(ROOT, 'research', 'signals', 'push7')
KS = 6
NAMES_5F = ['K0', 'H', 'D2', 'D3', 'N4', 'D5', 'U', 'N1', 'E', 'EE']
_c = {}


def _load(path):
    if path not in _c:
        _c[path] = json.load(open(path))
    return _c[path]


def bases():
    return {k: [[tuple(c) for c in par] for par in v] for k, v in _load(os.path.join(PUSH, 'objects7.json'))['bases'].items()}


def train0(frame, ua, ub):
    B = bases()[frame]
    return frozenset(tr(c, u) for u in range(ua, ub) for c in B[u % 2])


def kinds5f():
    k = _load(os.path.join(PUSH, 'signals7_5f.json'))['kinds']
    assert len(k) == len(NAMES_5F)
    return {n: [tuple(c) for c in x['cells']] for n, x in zip(NAMES_5F, k)}


def guns34():
    g = _load(os.path.join(ROOT, 'research', 'audit', 'signals7', 'guns_changed.json'))['guns']
    return [(x['i'], [tuple(c) for c in x['cap']]) for x in g]


def caps():
    return _load(os.path.join(PUSH, 'wireB_caps.json'))


def record(name):
    return next(r for r in _load(os.path.join(PUSH, 'objects7.json'))['records'] if r['name'] == name)


def push_line_end():
    """The mirrored end 70 as it stands in the push's line record (N = 80, gun 4): the cells below the first unit
    from which eight units are the plain (5f) train.  Returns (cells, utop): the train starts at utop + 1."""
    y0 = frozenset(tuple(c) for c in record('line-N80-gun4-end70-alone')['y0'])
    lo = min(unit(c) for c in y0)
    for u in range(lo, lo + 40):
        if frozenset(c for c in y0 if u <= unit(c) < u + 8) == train0('5f', u, u + 8):
            return frozenset(c for c in y0 if unit(c) < u), u - 1
    raise AssertionError('no train found in the record')


def line(gcap, N, end=None):
    """end (cells, utop) + the (5f) train on units utop+1 .. N-1 + the gun with its first free unit at N."""
    cells, utop = end or push_line_end()
    assert N % 2 == 0
    return frozenset(cells) | train0('5f', utop + 1, N) | frozenset(tr(tuple(c), N - KS) for c in gcap)
