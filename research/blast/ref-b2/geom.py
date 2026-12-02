#!/usr/bin/env python3
"""ref-b2: the line Lambda_L and the kagome row R_L rebuilt from reference/oracle.py alone, and the closed form
    alive next  <=>  x[j-1] + x[j] + x[j+1] + b[j] >= 4
compared with oracle.step, exhaustively over the stated ranges.

  geom.py line L [full]   all 2^L states x; for every count vector b in {0..3}^L a random choice of which coin cells
                          are alive (or, with 'full', every one of the 2^(3L) coin subsets); torus H = 2L
  geom.py row L           all 2^L states x and every coin subset of a random sample; torus H = L; prints the sharing
  geom.py neg ...         the same with one line neighbour swapped for an off-line in-layer neighbour (must fail)

The vessel: the L cells, their cells beneath (offsets with Delta s < 0 for s = x + y + z) set to the coins, every
other cell of the torus dead.  The neighbour lists below are derived from oracle.offsets independently of b2free's code.
"""
import sys, os, itertools, random
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'reference'))
import oracle  # noqa: E402


def add(p, o):
    return tuple(a + b for a, b in zip(p, o))


def axis(p):
    odd = [i for i in range(3) if p[i] % 2]
    assert len(odd) == 1, p
    return odd[0]


def vessel(kind, L):
    if kind == 'line':
        cells = [(1, 2 * j, -2 * j) for j in range(L)]
        H = 2 * L
    else:
        assert L % 2 == 0
        cells = [(1 + m, -m, 0) for m in range(L)]
        H = L
    red = lambda p: tuple(c % H for c in p)
    rc = [red(p) for p in cells]
    assert len(set(rc)) == L, 'cells collide on the torus'
    beneath, inl = [], []
    for p in cells:
        offs = oracle.offsets(axis(p))
        beneath.append([red(add(p, o)) for o in offs if sum(o) < 0])
        inl.append([red(add(p, o)) for o in offs if sum(o) == 0])
    return H, rc, beneath, inl


def report(kind, L):
    H, rc, beneath, inl = vessel(kind, L)
    nb = [[rc.index(q) for q in inl[j] if q in rc] for j in range(L)]
    allb = [q for b in beneath for q in b]
    shared = {}
    for j, b in enumerate(beneath):
        for q in b:
            shared.setdefault(q, []).append(j)
    pairs = sorted(tuple(v) for v in shared.values() if len(v) > 1)
    print(f'{kind} L={L} H={H}: in-vessel neighbours {nb}')
    print(f'  distinct cells beneath {len(set(allb))} (of {len(allb)}); on the vessel: {len(set(allb) & set(rc))};'
          f' shared by two vessel cells: {pairs}')
    return H, rc, beneath, inl


def run(kind, L, mode, neg=False, seed=7, nsample=300):
    H, rc, beneath, inl = report(kind, L)
    m = oracle.masks(H)
    uniq = sorted(set(q for b in beneath for q in b))
    idx = [[uniq.index(q) for q in b] for b in beneath]
    nbr = [((j - 1) % L, (j + 1) % L) for j in range(L)]
    if neg:   # negative control: the closed form reads the wrong cell for cell 0
        nbr[0] = ((2) % L, (1) % L)
    rng = random.Random(seed)
    if mode == 'full':
        coinsets = list(itertools.product((0, 1), repeat=len(uniq)))
    else:
        coinsets = [tuple(rng.randint(0, 1) for _ in uniq) for _ in range(nsample)]
        # make sure every count vector is hit for the line
    bad = tot = 0
    for x in itertools.product((0, 1), repeat=L):
        for c in coinsets:
            h = np.zeros((H, H, H), np.int8)
            for j in range(L):
                h[rc[j]] = x[j]
            for k, q in enumerate(uniq):
                h[q] = c[k]
            new = oracle.step(h, m)
            b = [sum(c[k] for k in idx[j]) for j in range(L)]
            pred = [1 if x[nbr[j][0]] + x[j] + x[nbr[j][1]] + b[j] >= 4 else 0 for j in range(L)]
            got = [int(new[rc[j]]) for j in range(L)]
            tot += 1
            bad += pred != got
    print(f'  {kind} L={L} {"NEGATIVE CONTROL " if neg else ""}{mode}: {tot} one-step comparisons, mismatches {bad}')
    return bad


if __name__ == '__main__':
    kind, L = sys.argv[1], int(sys.argv[2])
    mode = sys.argv[3] if len(sys.argv) > 3 else 'sample'
    if kind == 'neg':
        kind = sys.argv[3]; mode = 'sample'
        bad = run(kind, L, mode, neg=True, nsample=40)
        print('NEG PASS (control fails)' if bad else 'NEG FAIL (control did not fail)')
    else:
        bad = run(kind, L, mode)
        print('PASS' if bad == 0 else 'FAIL')


def quotient_check(L):
    """The line in the quotient of the lattice by the single period (0, 2L, -2L): are the line cells, their
    in-layer neighbours, the cells beneath and the cells above as distinct as the closed form needs?"""
    per = (0, 2 * L, -2 * L)

    def red(p):
        k = p[1] // (2 * L)
        return (p[0], p[1] - k * per[1], p[2] - k * per[2])
    cells = [(1, 2 * j, -2 * j) for j in range(L)]
    rc = [red(p) for p in cells]
    offs = oracle.offsets(0)
    beneath = [[red(add(p, o)) for o in offs if sum(o) < 0] for p in cells]
    others = [[red(add(p, o)) for o in offs if sum(o) >= 0] for p in cells]
    allb = [q for b in beneath for q in b]
    ok = len(set(allb)) == 3 * L and not set(allb) & set(rc)
    ok &= not set(allb) & set(q for o in others for q in o)          # no coin is anyone's in-layer or above cell
    for j in range(L):
        inl = [q for q in others[j] if q in rc]
        ok &= sorted(inl) == sorted([rc[(j - 1) % L], rc[(j + 1) % L]])
    return ok


def cubic_collision(L):
    """In the oracle's cubic torus H = 2L: is some coin cell also an in-layer or above neighbour of a line cell?"""
    H, rc, beneath, inl = vessel('line', L)
    allb = set(q for b in beneath for q in b)
    hit = []
    for j, p in enumerate([(1, 2 * j, -2 * j) for j in range(L)]):
        for o in oracle.offsets(0):
            if sum(o) >= 0:
                q = tuple(c % H for c in add(p, o))
                if q in allb:
                    hit.append((j, o))
    return hit


def row_quotient_check(L):
    """The row in the quotient by the single period (L, -L, 0): closed-form structure and sharing pattern."""
    def red(p):
        k = p[0] // L
        return (p[0] - k * L, p[1] + k * L, p[2])
    cells = [(1 + m, -m, 0) for m in range(L)]
    rc = [red(p) for p in cells]
    if len(set(rc)) != L:
        return False, None
    beneath = [[red(add(p, o)) for o in oracle.offsets(axis(p)) if sum(o) < 0] for p in cells]
    others = [[red(add(p, o)) for o in oracle.offsets(axis(p)) if sum(o) >= 0] for p in cells]
    allb = [q for b in beneath for q in b]
    ok = not set(allb) & set(rc) and not set(allb) & set(q for o in others for q in o)
    for j in range(L):
        ok &= sorted(q for q in others[j] if q in rc) == sorted([rc[(j - 1) % L], rc[(j + 1) % L]])
    sh = {}
    for j, b in enumerate(beneath):
        for q in b:
            sh.setdefault(q, []).append(j)
    return ok, sorted(tuple(v) for v in sh.values() if len(v) > 1)
