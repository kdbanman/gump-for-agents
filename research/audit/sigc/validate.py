#!/usr/bin/env python3
"""The audit's stepper (tube.py, gstep.c) against reference/oracle.py's `step`, state for state at every generation.

    python3 validate.py soup      random soup on the array-index torus (H = 12, 16; five densities; three seeds each;
                                  60 generations): the C core and the numpy gather, both against oracle.step
    python3 validate.py wrong     the same comparison with a wrong rule (B45/S34; B45/S3456; B345/S345) and with a wrong
                                  neighbourhood (the edge-sharing four in place of the corner-touching four): each must
                                  be noticed; prints the first generation at which it is
    python3 validate.py gun       gun 723 on 50 units of train, E put on at generation 1: the open tube against
                                  oracle.step on a rectangular array where nothing wraps (margins asserted dead), 110
                                  generations, every cell
    python3 validate.py line [G [N]]
                                  the line gun 723 + N units (default 80) + end 70 with E alone, G generations (default
                                  700: the onset and more than one period of the clock at N = 80), the same way
    python3 validate.py linewrong the line again with the rule S34 in my stepper: must be noticed

oracle.step is called unchanged.  For the rectangular array its masks are built as oracle.masks builds them (parity of
the index; the origin is even).
"""
import sys, os, time
import numpy as np
import tube as T, objs
sys.path.insert(0, os.path.join(T.ROOT, 'reference'))
import oracle  # noqa: E402


def soup_run(H, p, seed, gens, rule=T.GUMP, off=T.OFF, graph=None):
    """Returns the first generation at which my state differs from the oracle's (None: equal at every generation)."""
    G, sites = graph or T.torus_graph(H, off)
    m = oracle.masks(H); valid = m[0] | m[1] | m[2]
    rng = np.random.default_rng(seed)
    h = ((rng.random((H, H, H)) < p) & valid).astype(np.int8)
    ix = np.array(sites).T
    s = G.zeros(); s[:-1] = h[ix[0], ix[1], ix[2]]
    s2 = s.copy()
    for g in range(1, gens + 1):
        h = oracle.step(h, m); s = G.step(s, 1, rule); s2 = G.step_py(s2, rule)
        if not (np.array_equal(h[ix[0], ix[1], ix[2]], s[:-1]) and int(h.sum()) == int(s.sum()) and np.array_equal(s, s2)):
            return g
    POPS.append(int(s.sum()))
    return None


POPS = []


def soup():
    t0 = time.time(); n = 0; ok = True
    for H in (12, 16):
        gr = T.torus_graph(H)
        for p in (0.1, 0.2, 0.3, 0.4, 0.5):
            for seed in (1, 2, 3):
                bad = soup_run(H, p, 1000 * H + seed, 60, graph=gr); n += 1; ok &= bad is None
                if bad is not None:
                    print(f'FAIL H={H} p={p} seed={seed}: differs at generation {bad}')
    print(('ALL PASS' if ok else 'SOME FAIL') + f': {n} soups (H = 12, 16; p = 0.1..0.5; 3 seeds), 60 generations each, C core = numpy gather = '
          f'oracle.step at every generation; live cells at generation 60: {min(POPS)}..{max(POPS)} ({sum(1 for x in POPS if x == 0)} soups dead); {time.time() - t0:.0f} s')
    return ok


def wrong():
    ok = True
    for name, rule in (('B45/S34', (0x30, 0x18)), ('B45/S3456', (0x30, 0x78)), ('B345/S345', (0x38, 0x38))):
        bad = [soup_run(12, p, 7, 60, rule=rule) for p in (0.2, 0.4)]
        print(f'wrong rule {name}: first differing generation at p = 0.2, 0.4: {bad}'); ok &= all(b is not None for b in bad)
    off = []
    for a in range(3):
        b, c = [i for i in range(3) if i != a]
        o = [d for d in T.OFF[a] if d[a] != 0]
        for ax in (b, c):
            for sg in (2, -2):
                d = [0, 0, 0]; d[ax] = sg; o.append(tuple(d))
        off.append(o)
    bad = [soup_run(12, p, 7, 60, off=off) for p in (0.2, 0.4)]
    print(f'wrong neighbourhood (edge-sharing four): first differing generation at p = 0.2, 0.4: {bad}'); ok &= all(b is not None for b in bad)
    print('ALL NOTICED' if ok else 'SOMETHING WRONG WAS NOT NOTICED')
    return ok


class Box:
    """A rectangular oracle array holding units ua..ub-1 of the 5 x 5 tube with a margin; nothing wraps."""

    def __init__(self, tb, pad=8):
        self.tb = tb; ua, ub = tb.ua, tb.ub
        cells = [T.tr(c, u) for u in (ua, ub - 1) for c in tb.base]
        lo = [min(c[a] for c in cells) - pad for a in range(3)]; hi = [max(c[a] for c in cells) + pad for a in range(3)]
        self.org = [l - (l % 2) for l in lo]
        self.shape = tuple((hi[a] - self.org[a] + 2) // 2 * 2 for a in range(3))
        par = np.indices(self.shape) % 2
        self.m = [(par[a] == 1) & (par.sum(0) == 1) for a in range(3)]
        all_cells = np.array([T.tr(c, u) for u in range(ua, ub) for c in tb.base]) - np.array(self.org)
        self.ix = all_cells.T

    def arr(self, cells):
        h = np.zeros(self.shape, np.int8)
        for c in cells:
            h[tuple(c[a] - self.org[a] for a in range(3))] = 1
        return h

    def flip(self, h, cells):
        for c in cells:
            h[tuple(c[a] - self.org[a] for a in range(3))] ^= 1

    def margin_dead(self, h, w=4):
        return not (h[:w].any() or h[-w:].any() or h[:, :w].any() or h[:, -w:].any() or h[:, :, :w].any() or h[:, :, -w:].any())

    def same(self, h, s):
        """Every tube site equal, and the oracle has no live cell anywhere else."""
        return np.array_equal(h[self.ix[0], self.ix[1], self.ix[2]], s[:-1]) and int(h.sum()) == int(s.sum())


def compare(tb, cells, flips, gens, rule=T.GUMP, label=''):
    B = Box(tb); h = B.arr(cells); s = tb.arr(cells); t0 = time.time()
    assert B.same(h, s)
    pops = []
    for g in range(1, gens + 1):
        h = oracle.step(h, B.m); s = tb.step(s, 1, rule)
        if g in flips:
            B.flip(h, flips[g]); tb.flip(s, flips[g])
        assert B.margin_dead(h), 'the oracle array is too small'
        if not B.same(h, s):
            print(f'{label}: DIFFERS at generation {g} ({time.time() - t0:.0f} s)')
            return g
        assert tb.ends_dead(s)
        pops.append(int(s.sum()))
    print(f'{label}: equal to oracle.step on the array {B.shape} at every one of {gens} generations, cell for cell (no live cell outside the tube, '
          f'margins dead); cells {min(pops)}..{max(pops)}, last {pops[-1]}; {time.time() - t0:.0f} s')
    return None


def gun():
    i, cap = objs.guns34()[0]
    E = objs.kinds5f()['E']
    tb = T.Tube(-165, 30)
    cells = objs.train0('5f', -50, objs.KS) | frozenset(cap)
    return compare(tb, cells, {1: [T.tr(c, -18) for c in E]}, 110, label=f'gun {i} on the train of units -50..5, E at unit -18 at generation 1')


def line(G=700, rule=T.GUMP, N=80):
    i, cap = objs.guns34()[0]
    E = objs.kinds5f()['E']
    tb = T.Tube(-8, N + 20)
    cells = objs.line(cap, N)
    return compare(tb, cells, {1: [T.tr(c, 32) for c in E]}, G, rule, label=f'line: gun {i}, {N} units, end 70, E alone at unit 32' + ('' if rule == T.GUMP else ' WITH THE RULE B45/S34'))


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'soup':
        sys.exit(0 if soup() else 1)
    elif mode == 'wrong':
        sys.exit(0 if wrong() else 1)
    elif mode == 'gun':
        sys.exit(0 if gun() is None else 1)
    elif mode == 'line':
        sys.exit(0 if line(int(sys.argv[2]) if len(sys.argv) > 2 else 700, N=int(sys.argv[3]) if len(sys.argv) > 3 else 80) is None else 1)
    elif mode == 'linewrong':
        sys.exit(0 if line(60, (0x30, 0x18)) is not None else 1)
