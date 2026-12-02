#!/usr/bin/env python3
"""check_stepper: cp.py's stepper against reference/oracle.py's step, bit for bit.

    python3 check_stepper.py          (about 1 min)

1  offsets: cp.my_offsets = oracle.offsets as sets, 12 each.
2  soup filling the oracle's torus (even H = 16, 20, 24; densities 0.2, 0.35, 0.5; 60 generations): torus mode of cp
   equals oracle.step at every generation, every site.
3  soup in a cube at the centre of a torus of side 72 (the infinite-lattice mode of cp; the four outer index planes of
   the oracle's array are asserted dead at every generation, so nothing wraps): equal at every generation.
4  a wrong rule (B45/S34, B4/S345, a missing neighbour) is noticed by the same comparison.
5  the objects of the proof on the oracle: X_3 (store d^3 f, line, CALL) 0..110 on a rectangular array in which nothing
   wraps (masks by oracle.masks' formula for the array's shape), cp = oracle.step at every generation.
"""
import sys, os, time
import numpy as np
import cp
sys.path.insert(0, os.path.join(cp.ROOT, 'reference'))
import oracle

T = cp.Tally()
t0 = time.time()

ok = all(sorted(cp.my_offsets(a)) == sorted(oracle.offsets(a)) and len(set(cp.my_offsets(a))) == 12 for a in range(3))
T.say(ok, '1  the 12 offsets of each axis equal oracle.offsets')


def arr_cells(h, org=(0, 0, 0)):
    return frozenset((int(a) + org[0], int(b) + org[1], int(c) + org[2]) for a, b, c in zip(*np.nonzero(h)))


def soup(H, dens, seed, box=None):
    rng = np.random.default_rng(seed)
    m = oracle.masks(H); valid = m[0] | m[1] | m[2]
    h = ((rng.random((H, H, H)) < dens) & valid).astype(np.int8)
    if box is not None:
        keep = np.zeros((H, H, H), bool); keep[box[0]:box[1], box[0]:box[1], box[0]:box[1]] = True
        h[~keep] = 0
    return h, m


runs = 0; bad = []; pops = []
for H in (16, 20, 24):
    for dens in (0.2, 0.35, 0.5):
        for seed in (1, 2):
            h, m = soup(H, dens, 1000 * H + int(dens * 100) + seed)
            k = cp.keys_of(arr_cells(h))
            for g in range(60):
                h = oracle.step(h, m); k = cp.step_keys(k, H)
                if cp.cells_of(k) != arr_cells(h):
                    bad.append((H, dens, seed, g + 1)); break
            runs += 1; pops.append(int(h.sum()))
T.say(not bad, f'2  torus soups: {runs} runs x 60 generations, cp (torus mode) = oracle.step at every generation; '
      f'final populations {min(pops)}..{max(pops)} (so the runs were not empty: {sum(p > 0 for p in pops)} of {runs} alive); bad: {bad[:3]}')

runs = 0; bad = []; pops = []
H = 72
for dens in (0.3, 0.45, 0.6):
    for seed in (1, 2, 3):
        h, m = soup(H, dens, 7000 + int(dens * 100) + seed, box=(26, 46))
        k = cp.keys_of(arr_cells(h))
        for g in range(80):
            h = oracle.step(h, m); k = cp.step_keys(k)
            assert not (h[:4].any() or h[-4:].any() or h[:, :4].any() or h[:, -4:].any() or h[:, :, :4].any() or h[:, :, -4:].any())
            if cp.cells_of(k) != arr_cells(h):
                bad.append((dens, seed, g + 1)); break
        runs += 1; pops.append(int(h.sum()))
T.say(not bad, f'3  confined soups: {runs} runs x 80 generations, cp (infinite lattice) = oracle.step with nothing wrapping; '
      f'final populations {pops}; bad: {bad[:3]}')

# 4 mutations
h, m = soup(20, 0.35, 99)
noticed = {}
for name, kw in (('B45/S34', dict(survive=(3, 4))), ('B4/S345', dict(birth=(4,)))):
    hh = h.copy(); k = cp.keys_of(arr_cells(hh)); noticed[name] = None
    for g in range(10):
        hh = oracle.step(hh, m); k = cp.step_keys(k, 20, **kw)
        if cp.cells_of(k) != arr_cells(hh):
            noticed[name] = g + 1; break
        k = cp.keys_of(arr_cells(hh))
save = cp._OFFS[1].copy(), cp._DELTA[1].copy()
cp._OFFS[1] = cp._OFFS[1][:-1]; cp._DELTA[1] = cp._DELTA[1][:-1]
hh = h.copy(); k = cp.keys_of(arr_cells(hh)); noticed['11 neighbours on axis 1'] = None
for g in range(10):
    hh = oracle.step(hh, m); k = cp.step_keys(k, 20)
    if cp.cells_of(k) != arr_cells(hh):
        noticed['11 neighbours on axis 1'] = g + 1; break
cp._OFFS[1], cp._DELTA[1] = save
T.say(all(v is not None for v in noticed.values()), f'4  wrong rules are noticed (generation of first difference): {noticed}')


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
        self.h = oracle.step(self.h, self.m); h = self.h
        assert not (h[:4].any() or h[-4:].any() or h[:, :4].any() or h[:, -4:].any() or h[:, :, :4].any() or h[:, :, -4:].any()), 'near the seam'

    def cells(self):
        return arr_cells(self.h, self.org)


if __name__ == '__main__':
    wcells, first, last = cp.store(3, 30, 8)
    start = wcells | cp.LINE | frozenset(cp.CALL)
    mine = cp.orbit(start, 110)
    b = Box(start); bad = []
    for t in range(111):
        if b.cells() != mine[t]:
            bad.append(t); break
        if t < 110:
            b.step()
    T.say(not bad, f'5  X_3 (capped wire 7^30 ddd f 7^8, line, CALL; {len(start)} cells) on the oracle, array {b.shape}: cp = oracle.step at every generation 0..110; bad: {bad}')
    print(f'{time.time() - t0:.0f} s')
    sys.exit(T.end())
