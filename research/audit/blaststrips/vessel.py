#!/usr/bin/env python3
"""Vessels for the review of research/blast/strips, built from the lattice definition with reference/oracle.py's own
neighbour offsets; and the check of this directory's stepper and bookkeeping primitives (sf.c) against the oracle.
Slab and hull builders are the lead's (research/audit/blast/geom.py); the prism and everything about firewalls is new.

  prism R L : cells with |x+y| + |z| <= R (doubled coordinates, R = 2w - 1 odd), periodic under L*(2,-2,0);
              four faces d.p = R for d = (1,1,1), (1,1,-1), (-1,-1,1), (-1,-1,-1); 3wL cells a face.
  slab h k d: the lead's 8-layer slab torus (3hd cells a layer; faces = layers 0 and 7).
  hull R    : the octahedron, 8 faces.

    python3 research/audit/blaststrips/vessel.py prism 7 6            # writes research/scratch/audit_strips/prism_7_6.bin
    python3 research/audit/blaststrips/vessel.py check prism 7 5 [GENS]   # oracle = numpy on the graph = sf.c, state for
                                                                          # state; faces, T3 walls and the dead 9-core
                                                                          # of sf.c against python from the coordinates

File format (int32 LE): n; nbr[n][12] (n = outside, always dead); nfaces; per face: size, cells (the face layer);
ndiag; per transverse diagonal: nlayers; per layer (in cyclic order of d.p): size, cells.
A transverse diagonal is one of the four diagonal axes whose layers wind round a period of the vessel: d.P != 0 for a
period P.  With G = gcd of |d.P| over the periods, its layers are the odd residues of d.p mod G (G/2 of them).
"""
import itertools, math, os, struct, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'reference'))
sys.path.insert(0, os.path.join(ROOT, 'research', 'audit', 'blast'))
import oracle  # noqa: E402
import geom    # noqa: E402  (the lead's slab and hull)
SCR = os.path.join(ROOT, 'research', 'scratch', 'audit_strips')
DIAGS = [(1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)]


def axis_of(p):
    return [i for i in range(3) if p[i] % 2][0]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def prism(R, L):
    assert R % 2 == 1

    def key(p):
        x, y, z = p
        m = (x - y) // (4 * L)
        return (x - 2 * L * m, y + 2 * L * m, z)
    cells = []
    for u in range(-R, R + 1):
        for z in range(-(R - abs(u)), R - abs(u) + 1):
            for v in range(4 * L):
                if (u + v) % 2:
                    continue
                p = ((u + v) // 2, (u - v) // 2, z)
                if sum(c % 2 for c in p) == 1:
                    assert key(p) == p
                    cells.append(p)
    idx = {p: i for i, p in enumerate(cells)}
    n = len(cells)
    nb = np.full((n, 12), n, np.int32)
    for i, p in enumerate(cells):
        for j, o in enumerate(oracle.offsets(axis_of(p))):
            q = tuple(a + b for a, b in zip(p, o))
            if abs(q[0] + q[1]) + abs(q[2]) <= R:
                nb[i, j] = idx[key(q)]
    faces = [[i for i, p in enumerate(cells) if dot(d, p) == R]
             for d in [(1, 1, 1), (1, 1, -1), (-1, -1, 1), (-1, -1, -1)]]
    return cells, nb, faces, key, [(2 * L, -2 * L, 0)]


def diag_layers(cells, periods):
    out = []
    for d in DIAGS:
        G = 0
        for P in periods:
            G = math.gcd(G, abs(dot(d, P)))
        if G == 0 or G // 2 < 3:
            continue
        lay = [[] for _ in range(G // 2)]
        for i, p in enumerate(cells):
            s = dot(d, p) % G
            assert s % 2 == 1
            lay[(s - 1) // 2].append(i)
        assert all(lay)
        out.append(lay)
    return out


def vessel(kind, *a):
    if kind == 'prism':
        cells, nb, faces, key, periods = prism(*a)
    elif kind == 'slab':
        h, k, d = a
        cells, nb, f6, key = geom.slab(h, k, d)
        faces = [f[0] for f in f6]
        periods = [(2 * h, 2 * k, -2 * h - 2 * k), (0, 2 * d, -2 * d)]
    else:
        cells, nb, f6, key = geom.hull(*a)
        faces = [f[0] for f in f6]
        periods = []
    return kind + '_' + '_'.join(map(str, a)), cells, nb, faces, key, periods


def write(name, cells, nb, faces, diags):
    os.makedirs(SCR, exist_ok=True)
    out = [len(cells)] + nb.reshape(-1).tolist() + [len(faces)]
    for f in faces:
        out += [len(f)] + list(f)
    out += [len(diags)]
    for lay in diags:
        out += [len(lay)]
        for l in lay:
            out += [len(l)] + list(l)
    path = os.path.join(SCR, name + '.bin')
    open(path, 'wb').write(struct.pack(f'<{len(out)}i', *out))
    return path


def build():
    exe = os.path.join(SCR, 'sf')
    src = os.path.join(HERE, 'sf.c')
    os.makedirs(SCR, exist_ok=True)
    if not os.path.exists(exe) or os.path.getmtime(exe) < os.path.getmtime(src):
        subprocess.check_call(['gcc', '-O3', '-march=native', '-o', exe, src, '-lm'])
    return exe


def torus_copies(kind, a, cells, key):
    """H and, for every cell, the sites of the oracle's H-torus that are its copies."""
    n = len(cells)
    idx = {p: i for i, p in enumerate(cells)}
    pos = [[] for _ in range(n)]
    if kind == 'prism':
        R, L = a
        k = 1
        while 2 * k * L < 2 * R + 8:
            k += 1
        H = 2 * k * L
        c = lambda t: (t + H // 2) % H - H // 2
        for q in itertools.product(range(H), repeat=3):
            if sum(t % 2 for t in q) != 1:
                continue
            u, z = c(q[0] + q[1]), c(q[2])
            if abs(u) + abs(z) <= R:
                pos[idx[key((q[0], u - q[0], z))]].append(q)
    elif kind == 'slab':
        h, kk, d = a
        N = h * d
        assert N >= 11
        H = 2 * N
        for q in itertools.product(range(H), repeat=3):
            if sum(t % 2 for t in q) != 1:
                continue
            s = sum(q) % H
            if (s - 1) // 2 >= 8:
                continue
            pos[idx[key((q[0], q[1], s - q[0] - q[1]))]].append(q)
    else:
        R = a[0]
        H = 2 * (R + 6)
        H += H % 4
        pos = [[tuple(t + H // 2 for t in p)] for p in cells]
    assert len({len(x) for x in pos}) == 1 and len(pos[0]) >= 1
    return H, pos


def py_t3(cells, periods, x):
    """Three cyclically consecutive dead layers of a winding diagonal, from the coordinates (not the vessel file)."""
    for d in DIAGS:
        G = 0
        for P in periods:
            G = math.gcd(G, abs(dot(d, P)))
        if G == 0 or G // 2 < 3:
            continue
        m = G // 2
        alive = [False] * m
        for i, p in enumerate(cells):
            if x[i]:
                alive[(dot(d, p) % G - 1) // 2] = True
        if any(not (alive[l] or alive[(l + 1) % m] or alive[(l + 2) % m]) for l in range(m)):
            return 1
    return 0


def py_core(nb, x):
    """Size of the largest dead sealed set (cells with at most 3 neighbours outside it; the outside belongs to it)."""
    n = len(nb)
    S = np.append(x[:n] == 0, True)
    while True:
        out = (~S[nb]).sum(1)
        S2 = np.append(S[:n] & (out <= 3), True)
        if (S2 == S).all():
            return int(S[:n].sum())
        S = S2


def check(kind, a, gens=1200, neg=False, dens=0.4, seed=0):
    name, cells, nb, faces, key, periods = vessel(kind, *a)
    n = len(cells)
    diags = diag_layers(cells, periods)
    H, pos = torus_copies(kind, a, cells, key)
    flat = np.array([np.ravel_multi_index(np.array(x).T, (H, H, H)) for x in pos])
    m = oracle.masks(H)
    rng = np.random.default_rng(777 + sum(a) + seed)
    live = rng.random(n) < dens
    grid = np.zeros(H ** 3, np.int8); grid[flat[live].ravel()] = 1; grid = grid.reshape(H, H, H)
    x = np.zeros(n + 1, np.int8); x[:n] = live
    NB = nb.copy()
    wname = name
    if neg:
        i0 = next(i for i in range(n) if NB[i, 0] != NB[i + 1, 0] and NB[i, 0] < n and NB[i + 1, 0] < n)
        NB[i0, 0] = nb[i0 + 1, 0]
        wname = name + '_neg'
    path = write(wname, cells, NB, faces, diags)
    ini = os.path.join(SCR, f'ini_{os.getpid()}.txt')
    open(ini, 'w').write('\n'.join(map(str, np.nonzero(live)[0])) + '\n')
    tr = os.path.join(SCR, f'trace_{os.getpid()}.bin')
    subprocess.check_call([build(), path, 'trace', ini, str(gens), tr])
    ctrace = np.unpackbits(np.fromfile(tr, np.uint8).reshape(gens + 1, -1), axis=1, bitorder='little')[:, :n]
    cev = np.loadtxt(tr + '.ev', dtype=np.int64).reshape(gens + 1, 4)        # g, dead-face mask, T3, |K|
    os.remove(ini); os.remove(tr); os.remove(tr + '.ev')
    bad = None; badev = None; pops = []; nfd = nt3 = nk = 0
    for g in range(gens + 1):
        og = grid.reshape(-1)
        cop = og[flat]
        same = (cop == cop[:, :1]).all() and int(og.sum()) == int(cop.sum())
        if not same or not (cop[:, 0] == x[:n]).all() or not (ctrace[g] == cop[:, 0]).all():
            bad = g; break
        fmask = sum(1 << f for f in range(len(faces)) if not x[faces[f]].any())
        t3 = py_t3(cells, periods, x)
        kk = py_core(nb, x)
        nfd += fmask != 0; nt3 += t3; nk += kk > 0
        if badev is None and (cev[g, 1] != fmask or cev[g, 2] != t3 or cev[g, 3] != kk):
            badev = g
        pops.append(int(x.sum()))
        cnt = x[NB].sum(1)
        x = np.append(np.where(x[:n] == 1, (cnt >= 3) & (cnt <= 5), (cnt >= 4) & (cnt <= 5)).astype(np.int8), 0)
        grid = oracle.step(grid, m)
    ok = bad is None and badev is None
    print(f'check {kind} {a} soup {dens} seed {seed}: n = {n}, {len(faces)} faces of {len(faces[0])} cells, '
          f'{len(diags)} winding diagonals {[len(l) for l in diags]} layers, oracle H = {H}, {len(pos[0])} copies'
          f'{"; NEGATIVE CONTROL" if neg else ""}: '
          f'states {"MATCH over %d generations" % gens if bad is None else "MISMATCH at generation %d" % bad}; '
          f'faces/T3/9-core of sf.c against python {"MATCH" if badev is None else "MISMATCH at %d" % badev} '
          f'(generations with an empty face {nfd}, a T3 wall {nt3}, a dead sealed set {nk}); '
          f'populations {pops[0]}..{pops[-1]}, {len(set(pops))} distinct', flush=True)
    return ok


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        kind = sys.argv[2]
        na = {'prism': 2, 'slab': 3, 'hull': 1}[kind]
        a = tuple(int(v) for v in sys.argv[3:3 + na])
        rest = sys.argv[3 + na:]
        gens = int(rest[0]) if rest else 1200
        dens = float(rest[1]) if len(rest) > 1 else 0.4
        seed = int(rest[2]) if len(rest) > 2 else 0
        ok = check(kind, a, gens, dens=dens, seed=seed)
        okneg = not check(kind, a, min(gens, 300), neg=True, dens=dens, seed=seed)
        print('PASS' if ok and okneg else 'FAIL')
        sys.exit(0 if ok and okneg else 1)
    kind = sys.argv[1]
    a = tuple(int(v) for v in sys.argv[2:])
    name, cells, nb, faces, key, periods = vessel(kind, *a)
    diags = diag_layers(cells, periods)
    deg = (nb < len(cells)).sum(1)
    print(write(name, cells, nb, faces, diags), len(cells), 'cells;', len(faces), 'faces of', len(faces[0]),
          'cells; winding diagonals with', [len(l) for l in diags], 'layers; cells by neighbours inside:',
          dict(zip(*np.unique(deg, return_counts=True))))
