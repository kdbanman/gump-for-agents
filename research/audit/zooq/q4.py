#!/usr/bin/env python3
"""Audit of CLAIMS row Q4: does birth at 3 break the {111} confinement (T2) that holds for gump?

    python3 research/audit/zooq/q4.py            # ~3-5 min, one core

1. T2's counting step, per rule: the largest number of neighbours a dead cell just outside a {111} half-space
   (layer C+2, resp. C+4) can have inside it, enumerated from the offsets (lat.OFFS); with min B <= that number a single
   generation can put a live cell outside, and a 3-cell witness is stepped with lat.py.
2. Growth of finite seeds in a large array (oracle.step with the rule's birth/survival sets; validate.py shows lat.py
   and oracle.step agree on these rules): seeds are random soups in a box of 6^3 cubes (density 0.4, 4 seeds), the 6
   faces of one cube, the 12 faces at one vertex, and a closed cube of side 3.  Per generation: the largest excess over the seed's own diagonal
   hull, max over the 8 signed body diagonals d of (max_p d.p - max_p0 d.p) in doubled units; the run stops when a
   live cell comes within 6 of the array edge (H = 96) or after 60 generations.
"""
import itertools, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..', '..')
sys.path.insert(0, os.path.join(ROOT, 'reference')); sys.path.insert(0, HERE)
import oracle  # noqa: E402
from lat import Space, FREE, OFFS  # noqa: E402

H = 96
DIAGS = list(itertools.product((1, -1), repeat=3))
RULES = [('B45/S345 (gump)', (4, 5)), ('B3/S345', (3,)), ('B34/S345', (3, 4)), ('B35/S345', (3, 5)),
         ('B345/S345', (3, 4, 5)), ('B36/S345', (3, 6)), ('B37/S345', (3, 7)), ('B3456/S345', (3, 4, 5, 6))]


def outside_counts():
    """For d = (1,1,1): max number of neighbours with s <= C of a cell at s = C + 2 and C + 4 (all axes)."""
    res = {}
    for a in range(3):
        for ds in (2, 4):
            res[(a, ds)] = sum(1 for o in OFFS[a] if sum(o) <= -ds)
    return max(v for (a, ds), v in res.items() if ds == 2), max(v for (a, ds), v in res.items() if ds == 4)


def witness(birth):
    """Cell x at s = C + 2 (C = 1) plus its 3 neighbours with s <= C, all live except x: is x born after one step
    (lat.py, free space, survival 345)?"""
    x = (1, 2, 0)                                       # s = 3
    below = [(x[0] + o[0], x[1] + o[1], x[2] + o[2]) for o in OFFS[0] if sum(o) < 0]
    sp = Space(FREE, rule=(birth, (3, 4, 5)))
    nxt = sp.step(frozenset(below))
    return len(below), x in nxt, max((sum(p) for p in nxt), default=None)


def seeds():
    m = oracle.masks(H); valid = m[0] | m[1] | m[2]; c = H // 2
    out = []
    for k in range(4):
        rng = np.random.default_rng(100 + k)
        h = np.zeros((H, H, H), np.int8); box = np.zeros((H, H, H), bool)
        box[c - 6:c + 6, c - 6:c + 6, c - 6:c + 6] = True
        h[valid & box & (rng.random((H, H, H)) < 0.4)] = 1
        out.append((f'soup 6^3 cubes d=0.4 #{k}', h))
    out.append(('one cube (6 faces)', oracle.fill_box(H, c + 1, c + 3, m)))
    out.append(('12 faces at one vertex', oracle.fill_box(H, c, c + 2, m)))
    out.append(('closed cube side 3', oracle.fill_box(H, c - 1, c + 5, m)))
    return out, m


def supports(h):
    p = np.argwhere(h == 1)
    if len(p) == 0:
        return None
    return np.array([(p @ np.array(d)).max() for d in DIAGS])


def main():
    t0 = time.time()
    n2, n4 = outside_counts()
    print(f'T2 counting step: a dead cell 2 (4) layers outside a (111) half-space has at most {n2} ({n4}) live '
          f'neighbours inside it, so the half-space is invariant iff min B > {n2}')
    for name, B in RULES:
        k, born, smax = witness(B)
        print(f'  {name}: witness ({k} cells at s <= 1, all below cell (1,2,0) at s = 3) -> cell born: {born}; '
              f'max s after one step {smax}')
    sd, m = seeds()
    for name, B in RULES:
        print(name, flush=True)
        for sname, h0 in sd:
            h = h0.copy(); s0 = supports(h); pop0 = int(h.sum()); traj = []; status = 'gen cap 60'
            for g in range(1, 61):
                h = oracle.step(h, m, birth=B, survive=(3, 4, 5))
                s = supports(h)
                if s is None:
                    status = f'died at {g}'; break
                ex = int((s - s0).max()); traj.append(ex)
                idx = np.argwhere(h == 1)
                if idx.min() < 6 or idx.max() > H - 7:
                    status = f'reached array edge zone at gen {g}'; break
            pop = int(h.sum())
            show = {g: traj[g - 1] for g in (5, 10, 15, 20, 30, 40, 60) if g <= len(traj)}
            print(f'   {sname:26s} pop {pop0} -> {pop} ({status}); max hull excess (doubled) by gen {show}; '
                  f'max over run {max(traj) if traj else None}', flush=True)
    print(f'done in {time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
