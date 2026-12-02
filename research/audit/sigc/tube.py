#!/usr/bin/env python3
"""Own stepper for the audit of ledger rows SG36, SG41, SG27 (research/audit/REVIEW-signals-c-rows.md).

Written from docs/AUTOMATON.md section 2 and reference/oracle.py's semantics; imports nothing from research/signals/ or
research/audit/signals*/.  The design is a gather over a neighbour table (a graph), not the oracle's array rolls:

  nbrs(p)            the 12 neighbours of a cell in doubled coordinates, by brute force over offsets from the definition
  Graph(sites, f)    any finite set of sites with a neighbour function (used for the torus of the soup tests)
  Tube(ua, ub, ..)   units ua..ub-1 of the tube lo <= x+y+z, x-y+z <= hi along v = (1,0,-1); unit(p) = p.x >> 1 and
                     one unit is the translation (2,0,-2) (the convention of the objects' files).  Open: cells outside
                     the tube and beyond the two end units are dead.  Outside the tube that is exact for the infinite
                     lattice when the state starts inside it (T2, four half-spaces).  Beyond the ends it is exact as
                     long as the two outermost units at each end are dead, which `Tube.ends_dead` tests and the
                     callers assert.  ring=True closes the units into a ring instead (the tube modulo ub - ua units).

The core is gstep.c (cc -O2), with `step_py` the same gather in numpy; both are compared with reference/oracle.py's
`step` at every generation by validate.py.
"""
import os, sys, ctypes, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
GUMP = (0x30, 0x38)                     # B45 / S345 as bit masks over the neighbour count


def is_cell(p):
    return (p[0] & 1) + (p[1] & 1) + (p[2] & 1) == 1


def offsets_of(axis):
    """From the definition: same normal axis and touching only at a corner (0 on the normal, 2 and 2 in the plane), or
    perpendicular and sharing an edge (1 on the normal, 1 on one in-plane axis, 0 on the other)."""
    out = []
    b, c = [i for i in range(3) if i != axis]
    R = range(-2, 3)
    for dx in R:
        for dy in R:
            for dz in R:
                d = (dx, dy, dz)
                same = d[axis] == 0 and abs(d[b]) == 2 and abs(d[c]) == 2
                perp = abs(d[axis]) == 1 and sorted((abs(d[b]), abs(d[c]))) == [0, 1]
                if same or perp:
                    out.append(d)
    assert len(out) == 12
    return out


OFF = [offsets_of(a) for a in range(3)]


def nbrs(p, off=OFF):
    a = 0 if p[0] & 1 else (1 if p[1] & 1 else 2)
    return [(p[0] + d[0], p[1] + d[1], p[2] + d[2]) for d in off[a]]


_lib = None


def lib():
    global _lib
    if _lib is None:
        so = os.path.join(HERE, 'gstep.so'); src = os.path.join(HERE, 'gstep.c')
        if not os.path.exists(so) or os.path.getmtime(so) < os.path.getmtime(src):
            subprocess.check_call(['cc', '-O2', '-shared', '-fPIC', '-o', so, src])
        _lib = ctypes.CDLL(so)
        _lib.gstep.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int]
        _lib.gstep.restype = None
    return _lib


class Graph:
    """n sites; self.nb is int32 [n, 12], n meaning dead."""

    def __init__(self, sites=None, nbfun=None, nb=None):
        if nb is None:
            self.index = {s: i for i, s in enumerate(sites)}
            n = len(sites)
            nb = np.full((n, 12), n, np.int32)
            for i, s in enumerate(sites):
                qs = nbfun(s); assert len(qs) == 12
                for k, q in enumerate(qs):
                    if q is not None:
                        nb[i, k] = self.index[q]
        self.nb = np.ascontiguousarray(nb, np.int32); self.n = self.nb.shape[0]

    def zeros(self):
        return np.zeros(self.n + 1, np.uint8)

    def step(self, s, n=1, rule=GUMP):
        """n generations; the input is never written to."""
        L = lib(); a = np.ascontiguousarray(s)
        if n == 0:
            return a.copy()
        cur = np.empty_like(a)
        L.gstep(a.ctypes.data, cur.ctypes.data, self.nb.ctypes.data, self.n, rule[0], rule[1])
        if n > 1:
            oth = np.empty_like(a)
            for _ in range(n - 1):
                L.gstep(cur.ctypes.data, oth.ctypes.data, self.nb.ctypes.data, self.n, rule[0], rule[1])
                cur, oth = oth, cur
        return cur

    def step_py(self, s, rule=GUMP):
        cnt = s[self.nb].sum(1)
        o = np.zeros_like(s)
        o[:-1] = np.where(s[:-1] == 1, (rule[1] >> cnt) & 1, (rule[0] >> cnt) & 1)
        return o


def torus_graph(H, off=OFF):
    """All cells of the array-index torus of side H (H even: a proper torus of (H/2)^3 cubes)."""
    assert H % 2 == 0
    sites = [(x, y, z) for x in range(H) for y in range(H) for z in range(H) if is_cell((x, y, z))]
    return Graph(sites, lambda p: [tuple(c % H for c in q) for q in nbrs(p, off)]), sites


def unit(p):
    return p[0] >> 1


def tr(p, u):
    return (p[0] + 2 * u, p[1], p[2] - 2 * u)


def in_tube(p, lo=-1, hi=7):
    return lo <= p[0] + p[1] + p[2] <= hi and lo <= p[0] - p[1] + p[2] <= hi


class Tube(Graph):
    def __init__(self, ua, ub, lo=-1, hi=7, ring=False, off=OFF):
        self.ua, self.ub, self.lo, self.hi, self.ring = ua, ub, lo, hi, ring
        w = hi - lo + 4
        base = sorted(p for p in ((x, y, z) for x in (0, 1) for y in range(-w, w + 1) for z in range(-2 * w, 2 * w + 1))
                      if is_cell(p) and in_tube(p, lo, hi))
        self.base = base; self.bi = {c: i for i, c in enumerate(base)}
        nc = self.nc = len(base); nu = self.nu = ub - ua
        # template: neighbour k of base site i is (du, j) or absent
        du = np.zeros((nc, 12), np.int64); jj = np.full((nc, 12), -1, np.int64)
        for i, c in enumerate(base):
            for k, q in enumerate(nbrs(c, off)):
                if in_tube(q, lo, hi):
                    u = unit(q); du[i, k] = u; jj[i, k] = self.bi[tr(q, -u)]
        n = nu * nc
        U = np.arange(nu)[:, None, None] + du[None]
        if ring:
            U %= nu
        ok = (jj[None] >= 0) & (U >= 0) & (U < nu)
        nb = np.where(ok, U * nc + jj[None], n).reshape(n, 12)
        Graph.__init__(self, nb=nb)

    def idx(self, c):
        u = unit(c); j = self.bi[tr(c, -u)]          # KeyError: the cell is outside the tube
        k = u - self.ua
        if self.ring:
            k %= self.nu
        assert 0 <= k < self.nu, (c, 'outside the units of the array')
        return k * self.nc + j

    def arr(self, cells):
        s = self.zeros()
        for c in cells:
            c = tuple(c); assert is_cell(c)
            s[self.idx(c)] = 1
        return s

    def flip(self, s, cells):
        for c in cells:
            s[self.idx(tuple(c))] ^= 1

    def units(self, s):
        return s[:-1].reshape(self.nu, self.nc)

    def cells(self, s):
        U = self.units(s)
        return frozenset(tr(self.base[i], int(k) + self.ua) for k, i in zip(*np.nonzero(U)))

    def ends_dead(self, s, w=2):
        U = self.units(s)
        return not U[:w].any() and not U[-w:].any()

    def ucells(self, s, a, b):
        """Cells of units a..b-1."""
        U = self.units(s)[a - self.ua:b - self.ua]
        return frozenset(tr(self.base[i], int(k) + a) for k, i in zip(*np.nonzero(U)))
