#!/usr/bin/env python3
"""Hull vessels and coin plans for sk.c (research/audit/blastskin), from docs/AUTOMATON.md and reference/oracle.py.

  hull R (R odd): every cell p (doubled coordinates, exactly one odd) with |x| + |y| + |z| <= R; neighbours are the
  oracle's twelve offsets, a neighbour outside the hull is dead.  Face f is s_f.p = R for the sign pattern s_f
  (f = 0 is (+,+,+), the watched face); depth of p under face f = (R - s_f.p) / 2, so a face's own cells have depth 0.

  slab s<h>-<k>-<d>: a wrapped face, 8 layers on a torus (see slab()); R below may be such a name, e.g. s1-4-21.

  python3 skgeom.py vessel R                  writes scratch/audit_skin/hull_R.bin, prints the layer sizes
  python3 skgeom.py plan R DW DO OUT [--dens FILE] [--key depth|orbit] [--shift X] [--fair] [--p P]
      N = cells at depth >= DW under face 0 and >= DO under each of faces 1..7 (DW = 0: no coins, gump).
      Column A of the claim: DO = 3.  Column B: DO = DW.
      The bias of a cell of N: the mean, over the cells of N with the same key, of gump's per-cell density in FILE
      (a DEN dump of sk.c).  key depth: the depth under face 0 (the claim's convention).  key orbit: the sorted
      tuple of the eight depths (an invariant of the hull's 48 symmetries; keeps the eight faces equivalent when N is).
      --shift X adds X to every bias, --fair sets 1/2, --p P sets P.  The coin is U < T, U uniform on 0..65535,
      T = round(bias * 65536): the plan file holds T for a cell of N and -1 for a real cell.

Vessel file (int32 LE): n; nbr[n][12] (n = outside); dep[n][8].   Plan file (int32 LE): n; T[n].
"""
import itertools, os, struct, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'reference'))
import oracle  # noqa: E402
SCR = os.path.join(ROOT, 'research', 'scratch', 'audit_skin')
SIG = list(itertools.product((1, -1), repeat=3))


def hull(R):
    assert R % 2 == 1
    rng = range(-R - 1, R + 2)
    cells = [p for p in itertools.product(rng, rng, rng)
             if sum(c % 2 for c in p) == 1 and sum(abs(c) for c in p) <= R]
    idx = {p: i for i, p in enumerate(cells)}
    n = len(cells)
    nb = np.full((n, 12), n, np.int32)
    for i, p in enumerate(cells):
        a = [k for k in range(3) if p[k] % 2][0]
        for j, o in enumerate(oracle.offsets(a)):
            nb[i, j] = idx.get(tuple(u + v for u, v in zip(p, o)), n)
    dep = np.array([[(R - sum(a * b for a, b in zip(s, p))) // 2 for s in SIG] for p in cells], np.int32)
    assert dep.min() == 0
    return cells, nb, dep


def slab(h, k, d, T=8):
    """A wrapped face: T {111} layers t = (x+y+z-1)/2 = 0..T-1, periodic under the cube steps (a, b, -a-b) for (a, b)
    in Z(h,k) + Z(0,d); 3hd cells a layer.  The construction is the lead's (research/audit/blast/geom.py, slab).
    Face 0 is layer 0; the other face is layer T-1 (dep columns 1..7 all hold the depth under it)."""
    def key(p):
        x, y, z = p
        t = (x + y + z - 1) // 2
        m = x // (2 * h)
        x -= 2 * h * m; y -= 2 * k * m
        y %= 2 * d
        return (x, y, 2 * t + 1 - x - y)
    cells = []
    for t in range(T):
        for x in range(2 * h):
            for y in range(2 * d):
                p = (x, y, 2 * t + 1 - x - y)
                if sum(c % 2 for c in p) == 1:
                    assert key(p) == p
                    cells.append(p)
    idx = {p: i for i, p in enumerate(cells)}
    n = len(cells)
    assert n == 3 * h * d * T
    nb = np.full((n, 12), n, np.int32)
    for i, p in enumerate(cells):
        a = [q for q in range(3) if p[q] % 2][0]
        for j, o in enumerate(oracle.offsets(a)):
            q = tuple(u + v for u, v in zip(p, o))
            if 0 <= (sum(q) - 1) // 2 < T:
                nb[i, j] = idx[key(q)]
    t = np.array([(sum(p) - 1) // 2 for p in cells], np.int32)
    dep = np.stack([t] + [T - 1 - t] * 7, 1).astype(np.int32)
    return cells, nb, dep, key


def get(spec):
    """spec: an odd integer R (hull) or 's<h>-<k>-<d>' (slab torus of 8 layers)."""
    if str(spec).startswith('s'):
        return slab(*[int(v) for v in str(spec)[1:].split('-')])[:3]
    return hull(int(spec))


def write_vessel(R, nb=None, name=None):
    cells, nb0, dep = get(R)
    nb = nb0 if nb is None else nb
    os.makedirs(SCR, exist_ok=True)
    path = os.path.join(SCR, (name or f'hull_{R}') + '.bin')
    n = len(cells)
    open(path, 'wb').write(struct.pack('<i', n) + nb.astype('<i4').tobytes() + dep.astype('<i4').tobytes())
    return path, cells, nb0, dep


def region(dep, DW, DO):
    if DW <= 0:
        return np.zeros(len(dep), bool)
    return (dep[:, 0] >= DW) & (dep[:, 1:].min(1) >= DO)


def read_dens(path):
    den = None; cnt = {}
    for l in open(path):
        w = l.split()
        if w and w[0] == 'DEN':
            den = float(w[1])
        elif w and w[0] == 'CELL':
            cnt[int(w[1])] = float(w[2])
    return np.array([cnt[i] for i in range(len(cnt))]) / den


def plan(R, DW, DO, dens=None, key='depth', shift=0.0, fair=False, p=None):
    cells, nb, dep = get(R)
    inN = region(dep, DW, DO)
    T = -np.ones(len(cells), np.int32)
    groups = {}
    for i in np.nonzero(inN)[0]:
        k = int(dep[i, 0]) if key == 'depth' else tuple(sorted(dep[i].tolist()))
        groups.setdefault(k, []).append(i)
    rows = []
    for k in sorted(groups):
        g = groups[k]
        b = 0.5 if fair else (p if p is not None else float(np.mean(dens[g])))
        b += shift
        t = int(round(b * 65536)); assert 0 <= t <= 65535
        T[g] = t
        rows.append((k, len(g), b, t))
    return cells, dep, inN, T, rows


def write_plan(path, T):
    open(path, 'wb').write(struct.pack('<i', len(T)) + T.astype('<i4').tobytes())


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'vessel':
        R = sys.argv[2]
        path, cells, nb, dep = write_vessel(R)
        full = [int((dep[:, 0] == k).sum()) for k in range(dep[:, 0].max() + 1)]
        core = [int(((dep[:, 0] == k) & (dep[:, 1:].min(1) >= 3)).sum()) for k in range(dep[:, 0].max() + 1)]
        print(f'{path}: n {len(cells)}; cells at depth k under face 0, k = 0..{R}: {full}; of them at depth >= 3 under '
              f'the other seven: {core}')
    elif cmd == 'plan':
        R, DW, DO, out = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
        a = sys.argv[6:]
        opt = lambda f, d=None: (a[a.index(f) + 1] if f in a else d)
        dens = read_dens(opt('--dens')) if '--dens' in a else None
        cells, dep, inN, T, rows = plan(R, DW, DO, dens, opt('--key', 'depth'), float(opt('--shift', 0)), '--fair' in a,
                                        float(opt('--p')) if '--p' in a else None)
        write_plan(out, T)
        print(f'PLAN R {R} DW {DW} DO {DO} nN {int(inN.sum())} key {opt("--key", "depth")} shift {opt("--shift", 0)} groups '
              + ' '.join((f'{k}' if isinstance(k, int) else 'o' + ''.join(map(str, k))) + f':{m}:{b:.5f}' for k, m, b, t in rows))
