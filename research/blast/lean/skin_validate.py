#!/usr/bin/env python3
"""`skin_lib.py` against `reference/oracle.py`, state for state, with a negative control.

    python3 research/blast/lean/skin_validate.py

For a skin, a random state x of the real cells and a random coin pattern w: the configuration is written into
the oracle's array torus (H = 16), stepped once by `oracle.step`, and read back at the real cells; the result must
equal the next state computed from `skin_lib.tables`. Hull skins are free patterns in the torus. The thin wrapped
face (three cells a layer) is the configuration that depends only on a point's layer (x+y+z mod 16) and
orientation, which the array torus carries exactly (layers 6 and 7 of its 8 stay dead). Other wrapped faces are
not covered. Negative control: with one neighbour index of the table changed, the comparison must fail.
Lean trusts none of this (its kernel checks every table against `Gump.step`); this validates the [measured] rows.
"""
import sys, os, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'reference'))
import oracle  # noqa: E402
import skin_lib as sl  # noqa: E402

H = 16
MASKS = oracle.masks(H)


def table_next(nbR, nbC, x, w):
    y = 0
    for i in range(len(nbR)):
        n = sum((x >> j) & 1 for j in nbR[i]) + sum((w >> j) & 1 for j in nbC[i])
        if sl.rule((x >> i) & 1, n):
            y |= 1 << i
    return y


def oracle_next(real, coin, x, w, thin):
    h = np.zeros((H, H, H), np.int8)
    if thin:
        # alive iff the point is a cell whose (layer, orientation) is a live real cell or a coin showing heads
        lay = {}
        for i, p in enumerate(real):
            lay[((1 - sum(p)) // 2 % (H // 2), sl.axis(p))] = (x >> i) & 1
        for j, p in enumerate(coin):
            lay[((1 - sum(p)) // 2 % (H // 2), sl.axis(p))] = (w >> j) & 1
        for a in range(3):
            for q in zip(*np.nonzero(MASKS[a])):
                if lay.get(((1 - int(sum(q))) // 2 % (H // 2), a), 0):
                    h[q] = 1
    else:
        for i, p in enumerate(real):
            if (x >> i) & 1:
                h[p[0] % H, p[1] % H, p[2] % H] = 1
        for j, p in enumerate(coin):
            if (w >> j) & 1:
                h[p[0] % H, p[1] % H, p[2] % H] = 1
    h2 = oracle.step(h, MASKS)
    return sum(int(h2[p[0] % H, p[1] % H, p[2] % H]) << i for i, p in enumerate(real))


def run(name, real, coin, red, thin, trials, rng):
    nbR, nbC = sl.tables(real, coin, red)
    A, M = len(real), len(coin)
    bad = 0
    for _ in range(trials):
        x, w = rng.getrandbits(A), rng.getrandbits(M)
        bad += oracle_next(real, coin, x, w, thin) != table_next(nbR, nbC, x, w)
    # negative control: one neighbour of one cell replaced by another real cell
    i = max(range(A), key=lambda k: len(nbR[k]))
    mut = [list(l) for l in nbR]
    mut[i][0] = (mut[i][0] + 1) % A
    caught = 0
    for _ in range(trials):
        x, w = rng.getrandbits(A), rng.getrandbits(M)
        caught += oracle_next(real, coin, x, w, thin) != table_next(mut, nbC, x, w)
    ok = bad == 0 and caught > 0
    print(f'{name}: {trials} random (state, coins) pairs, {bad} mismatches with the oracle; '
          f'mutant caught on {caught} pairs: {"PASS" if ok else "FAIL"}', flush=True)
    return ok


if __name__ == '__main__':
    rng = random.Random(20261202)
    ok = True
    for d in (1, 2, 3, 4):
        ok &= run(f'torus (1,0),(0,1) d={d}', *sl.wrapped(1, 0, 1, d), True, 300, rng)
    for (R, d) in ((1, 1), (1, 2), (3, 1), (3, 2), (5, 1)):
        ok &= run(f'hull R={R} d={d}', *sl.hull(R, d), False, 300, rng)
    print('skin_lib against reference/oracle.py:', 'PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)
