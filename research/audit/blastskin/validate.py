#!/usr/bin/env python3
"""Checks of sk.c (this directory's chain for the skin claim of research/blast/density).

  python3 research/audit/blastskin/validate.py            (a few minutes, one core)

 1. sizes: the layers and the noise regions against the numbers quoted in research/blast (depth convention).
 2. coins off: sk's states = reference/oracle.py's, every cell, 4 hulls, 1,200 generations, R = 9, 11, 13;
    negative control (one swapped neighbour entry) must fail.
 3. coins on (full replacement): sk's states = a slow reference that steps with oracle.step and then overwrites
    every cell of N, built here from the definition, with (U < T), U assembled as an integer from the same
    generator (xoshiro256++ re-implemented here).  Negative controls: thresholds + 64 in the reference; coins
    before the step; two cells of N swapped; must fail.
 3b. the same with SK_ONLY0=1 SK_RELEVANT=1 (only the watched face looked at; coins only on the cells of N that have
    a real neighbour), N = every cell at depth >= DW under the watched face (DO = 0): the real cells and the drawn
    coins equal the slow reference in which only those coins are drawn.
 4. the coins' law: per-cell frequency against T / 65536, successive draws and neighbouring hulls uncorrelated;
    negative control: the frequencies tested against bias + 0.01 must fail.
 6. (validate.py darts) SK_M > 0: sk's states = oracle.step followed by the same darts (binomial number by the
    same thresholds, checked here against the binomial law; uniform cells by multiply-and-reject; the hit cell
    takes its coin); negative control: darts before the step.
 7. (validate.py slab) the wrapped faces (1,4),(0,15) and (1,4),(0,21): sk = oracle.step on a covering cubic torus,
    without coins and with coins from layer 3 or 4 (SK_ONLY0, SK_RELEVANT); negative control (a neighbour entry).
 5. the bookkeeping: exposure, deaths by face, ties, young lives, dips, descents to one cell, censored ones and
    the population sum of a run are recounted here from a dump of every hull's watched population and empty-face
    mask, and must equal sk's RES line number for number (gump and a skin, R = 9); the bit-sliced population
    counter against per-cell counts (SK_DENS=1).
"""
import math, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import skgeom  # noqa: E402
from skgeom import oracle, SCR  # noqa: E402
os.makedirs(SCR, exist_ok=True)
SK = os.path.join(SCR, 'sk')
if not os.path.exists(SK) or os.path.getmtime(SK) < os.path.getmtime(os.path.join(HERE, 'sk.c')):
    subprocess.check_call(['gcc', '-O3', '-march=native', '-o', SK, os.path.join(HERE, 'sk.c'), '-lm'])
M64 = (1 << 64) - 1
G1, G2 = 0x9e3779b97f4a7c15, 0x632be59bd9b4e019
TR = [0, 77, 300, 511]


def mix64(z):
    z = ((z ^ (z >> 30)) * 0xbf58476d1ce4e5b9) & M64
    z = ((z ^ (z >> 27)) * 0x94d049bb133111eb) & M64
    return z ^ (z >> 31)


class Coins:
    """sk.c's coin generator: eight xoshiro256++, word w serving hulls 64w .. 64w + 63."""
    def __init__(self, seed):
        c = mix64((~seed + G2) & M64)
        st = []
        for k in range(4):
            row = []
            for w in range(8):
                c = (c + G1) & M64
                row.append(mix64(c))
            st.append(np.array(row, np.uint64))
        self.s = st

    def word(self):
        s0, s1, s2, s3 = self.s
        with np.errstate(over='ignore'):
            x = s0 + s3
            r = ((x << np.uint64(23)) | (x >> np.uint64(41))) + s0
            t = s1 << np.uint64(17)
            s2 = s2 ^ s0; s3 = s3 ^ s1; s1 = s1 ^ s2; s0 = s0 ^ s3; s2 = s2 ^ t
            s3 = (s3 << np.uint64(45)) | (s3 >> np.uint64(19))
        self.s = [s0, s1, s2, s3]
        return r

    def U(self):
        """One coin's 16-bit integers for the four traced hulls."""
        u = [0, 0, 0, 0]
        for j in range(16):
            w = self.word()
            for q, r in enumerate(TR):
                u[q] = (u[q] << 1) | ((int(w[r >> 6]) >> (r & 63)) & 1)
        return u


def fake_dens(dep):
    return 0.12 + 0.07 * (dep[:, 0] % 9) + 0.01 * (dep[:, 1] % 3)


def trace_check(R, DW, DO, gens, seed, key='depth', neg=None, opt=False):
    cells, nb, dep = skgeom.hull(R)
    n = len(cells)
    nbw = nb
    name = f'v_hull_{R}'
    if neg == 'nbr':
        nbw = nb.copy()
        i0 = next(i for i in range(n) if nbw[i, 0] != nbw[i + 1, 0] and nbw[i, 0] < n and nbw[i + 1, 0] < n)
        nbw[i0, 0] = nb[i0 + 1, 0]
        name += '_neg'
    path = skgeom.write_vessel(R, nbw, name)[0]
    _, _, inN, T, rows = skgeom.plan(R, DW, DO, fake_dens(dep), key)
    ppath = os.path.join(SCR, f'v_plan_{os.getpid()}.bin')
    skgeom.write_plan(ppath, T)
    # N from the definition, independently of skgeom.region
    N = [i for i, p in enumerate(cells) if DW > 0 and (R - sum(p)) // 2 >= DW and
         min((R - sum(a * b for a, b in zip(s, p))) // 2 for s in skgeom.SIG[1:]) >= DO]
    assert N == list(np.nonzero(inN)[0])
    env = dict(os.environ)
    keep = np.ones(n, bool)
    Nall = len(N)
    if opt:      # SK_ONLY0 and SK_RELEVANT: coins only on the cells of N with a real neighbour; the others are not compared
        env.update(SK_ONLY0='1', SK_RELEVANT='1')
        rel = [i for i in N if any(nb[i, j] < n and not inN[nb[i, j]] for j in range(12))]
        keep = ~inN; keep[rel] = True
        N = rel
    info = subprocess.check_output([SK, path, ppath, 'info'], env=env).split()
    assert int(info[1]) == n and int(info[5]) == len(N) and int(info[7]) == n - Nall and int(info[13]) == Nall, info
    Tn = [int(T[i]) for i in N]
    if neg == 'thr':
        Tn = [t + 64 for t in Tn]
    if neg == 'swapN':
        k = next(k for k in range(len(N) - 1) if Tn[k] != Tn[k + 1]) if len(set(Tn)) > 1 else 0
        N[k], N[k + 1] = N[k + 1], N[k]
    H = 2 * (R + 6); H += H % 4
    flat = np.array([np.ravel_multi_index(tuple(c + H // 2 for c in p), (H, H, H)) for p in cells])
    m = oracle.masks(H)
    rng = np.random.default_rng(1000 * R + 10 * DW + DO + seed)
    live = rng.random((4, n)) < 0.35
    ini = os.path.join(SCR, f'v_ini_{os.getpid()}.txt'); tr = os.path.join(SCR, f'v_tr_{os.getpid()}.bin')
    with open(ini, 'w') as f:
        for q in range(4):
            for c in np.nonzero(live[q])[0]:
                f.write(f'{TR[q]} {c}\n')
    subprocess.check_call([SK, path, ppath, 'trace', ini, str(gens), tr, str(seed)], env=env)
    ct = np.unpackbits(np.fromfile(tr, np.uint8).reshape(gens + 1, 4, -1), axis=2, bitorder='little')[:, :, :n]
    os.remove(ini); os.remove(tr); os.remove(ppath)
    grids = []
    for q in range(4):
        g = np.zeros(H ** 3, np.int8); g[flat[live[q]]] = 1; grids.append(g.reshape(H, H, H))
    gen = Coins(seed)
    bad = None; ncoin = 0; nchg = 0
    for g in range(gens + 1):
        if g:
            coins = [gen.U() for _ in N]
            for q in range(4):
                if neg == 'before':
                    for k, c in enumerate(N):
                        grids[q].reshape(-1)[flat[c]] = int(coins[k][q] < Tn[k])
                grids[q] = oracle.step(grids[q], m)
                if neg != 'before':
                    fl = grids[q].reshape(-1)
                    for k, c in enumerate(N):
                        v = int(coins[k][q] < Tn[k])
                        ncoin += 1; nchg += int(fl[flat[c]] != v)
                        fl[flat[c]] = v
        for q in range(4):
            og = grids[q].reshape(-1)
            if int(og.sum()) != int(og[flat].sum()) or not (ct[g, q] == og[flat])[keep].all():
                bad = g; break
        if bad is not None:
            break
    tag = {None: '', 'nbr': '; NEGATIVE CONTROL (neighbour entry)', 'thr': '; NEGATIVE CONTROL (thresholds + 64)',
           'swapN': '; NEGATIVE CONTROL (two cells of N swapped)', 'before': '; NEGATIVE CONTROL (coins before the step)'}[neg]
    res = 'MATCH over %d generations' % gens if bad is None else 'MISMATCH at generation %d' % bad
    print(f'R {R} n {n} DW {DW} DO {DO} |N| {Nall}{" (watched face only; coins on the %d with a real neighbour, %d cells compared)" % (len(N), int(keep.sum())) if opt else ""} key {key}{tag}: {res}; coins written in the 4 hulls: {ncoin} '
          f'({nchg} changed a cell)', flush=True)
    return bad is None


def darts_check(R, DW, DO, Md, gens, seed, neg=None):
    """SK_M > 0: step every cell, then darts.  Reference: oracle.step, then the same darts from the same streams."""
    cells, nb, dep = skgeom.hull(R)
    n = len(cells)
    path = skgeom.write_vessel(R)[0]
    _, _, inN, T, rows = skgeom.plan(R, DW, DO, fake_dens(dep), 'depth')
    ppath = os.path.join(SCR, f'v_plan_{os.getpid()}.bin')
    skgeom.write_plan(ppath, T)
    N = [int(i) for i in np.nonzero(inN)[0]]; nN = len(N); Tn = [int(T[i]) for i in N]
    B = 1
    while B < 4 * nN:
        B *= 2
    env = dict(os.environ, SK_M=str(Md))
    cdf = [int(x) for x in subprocess.check_output([SK, path, ppath, 'cdf'], env=env).split()]
    pr = nN / B; acc = 0.0
    for k in range(Md + 1):
        acc += math.comb(Md, k) * pr ** k * (1 - pr) ** (Md - k)
        assert abs(cdf[k] / 2.0 ** 64 - acc) < 1e-12, (k, cdf[k] / 2.0 ** 64, acc)
    H = 2 * (R + 6); H += H % 4
    flat = np.array([np.ravel_multi_index(tuple(c + H // 2 for c in p), (H, H, H)) for p in cells])
    m = oracle.masks(H)
    rng = np.random.default_rng(5000 * R + Md + seed)
    live = rng.random((4, n)) < 0.35
    ini = os.path.join(SCR, f'v_ini_{os.getpid()}.txt'); tr = os.path.join(SCR, f'v_tr_{os.getpid()}.bin')
    with open(ini, 'w') as f:
        for q in range(4):
            for c in np.nonzero(live[q])[0]:
                f.write(f'{TR[q]} {c}\n')
    subprocess.check_call([SK, path, ppath, 'trace', ini, str(gens), tr, str(seed)], env=env)
    ct = np.unpackbits(np.fromfile(tr, np.uint8).reshape(gens + 1, 4, -1), axis=2, bitorder='little')[:, :, :n]
    os.remove(ini); os.remove(tr); os.remove(ppath)
    grids = []
    for q in range(4):
        g = np.zeros(H ** 3, np.int8); g[flat[live[q]]] = 1; grids.append(g.reshape(H, H, H))
    gen = Coins(seed)
    sm = [mix64((seed + G1) & M64)]

    def rnd():
        sm[0] = (sm[0] + G1) & M64
        return mix64(sm[0])
    tmod = ((1 << 32) - nN) % nN
    bad = None; nd = 0; nchg = 0; ksum = 0
    for g in range(gens + 1):
        if g:
            hits = {r: set() for r in TR}
            for r in range(512):
                u = rnd()
                K = next(k for k in range(Md + 1) if u < cdf[k] or k == Md)
                ksum += K
                for j in range(K):
                    x = rnd() & 0xffffffff
                    pp = x * nN
                    if (pp & 0xffffffff) < nN:
                        while (pp & 0xffffffff) < tmod:
                            x = rnd() & 0xffffffff; pp = x * nN
                    if r in hits:
                        hits[r].add(pp >> 32)
            coins = [gen.U() for _ in N]
            for q, r in enumerate(TR):
                if neg == 'before':
                    for k in hits[r]:
                        grids[q].reshape(-1)[flat[N[k]]] = int(coins[k][q] < Tn[k])
                grids[q] = oracle.step(grids[q], m)
                if neg != 'before':
                    fl = grids[q].reshape(-1)
                    for k in hits[r]:
                        v = int(coins[k][q] < Tn[k])
                        nd += 1; nchg += int(fl[flat[N[k]]] != v)
                        fl[flat[N[k]]] = v
        for q in range(4):
            og = grids[q].reshape(-1)
            if int(og.sum()) != int(og[flat].sum()) or not (ct[g, q] == og[flat]).all():
                bad = g; break
        if bad is not None:
            break
    res = 'MATCH over %d generations' % gens if bad is None else 'MISMATCH at generation %d' % bad
    q1 = 1 - (1 - 1 / B) ** Md
    print(f'darts R {R} DW {DW} DO {DO} |N| {nN} B {B} M {Md}{"; NEGATIVE CONTROL (darts before the step)" if neg else ""}: {res}; '
          f'cells hit in the 4 hulls: {nd} ({nchg} changed a cell); mean darts on N per hull {ksum / max(1, 512 * (g if bad else gens)):.3f} '
          f'(law {Md * nN / B:.3f}); hit share {nd / max(1, 4 * nN * (g if bad else gens)):.4f} (law {q1:.4f})', flush=True)
    return bad is None


def slab_check(h, k, d, L, gens, seed, neg=False):
    """A wrapped face (skgeom.slab) against oracle.step on a covering cubic torus of N = h d cubes a side (the slab
    recurs every N layers; layers 8..N-1 are dead and stay so by T2).  L = 0: no coins.  L > 0: SK_ONLY0, SK_RELEVANT,
    every layer >= L in N; compared: the real cells and the coins that a real cell reads."""
    import itertools
    cells, nb, dep, key = skgeom.slab(h, k, d)
    n = len(cells); spec = f's{h}-{k}-{d}'
    nbw = nb
    if neg:
        nbw = nb.copy()
        i0 = next(i for i in range(n) if nbw[i, 0] != nbw[i + 1, 0] and nbw[i, 0] < n and nbw[i + 1, 0] < n)
        nbw[i0, 0] = nb[i0 + 1, 0]
    path = skgeom.write_vessel(spec, nbw, f'v_slab_{h}_{k}_{d}' + ('_neg' if neg else ''))[0]
    _, _, inN, T, rows = skgeom.plan(spec, L, 0, fake_dens(dep), 'depth')
    ppath = os.path.join(SCR, f'v_plan_{os.getpid()}.bin')
    skgeom.write_plan(ppath, T)
    assert list(np.nonzero(inN)[0]) == [i for i in range(n) if L > 0 and (sum(cells[i]) - 1) // 2 >= L]
    N = [int(i) for i in np.nonzero(inN)[0]]
    env = dict(os.environ)
    keep = np.ones(n, bool)
    if L:
        env.update(SK_ONLY0='1', SK_RELEVANT='1')
        N = [i for i in N if any(nb[i, j] < n and not inN[nb[i, j]] for j in range(12))]
        keep = ~inN; keep[N] = True
    Tn = [int(T[i]) for i in N]
    NN = h * d
    assert NN >= 11
    H = 2 * NN
    pos = [[] for _ in range(n)]
    idx = {p: i for i, p in enumerate(cells)}
    for q in itertools.product(range(H), repeat=3):
        if sum(c % 2 for c in q) != 1:
            continue
        sq = sum(q) % H
        if (sq - 1) // 2 >= 8:
            continue
        pos[idx[key((q[0], q[1], sq - q[0] - q[1]))]].append(q)
    assert len({len(x) for x in pos}) == 1
    flat = np.array([np.ravel_multi_index(np.array(x).T, (H, H, H)) for x in pos])        # n x copies
    m = oracle.masks(H)
    rng = np.random.default_rng(31 * h + 7 * d + L + seed)
    live = rng.random((4, n)) < 0.35
    ini = os.path.join(SCR, f'v_ini_{os.getpid()}.txt'); tr = os.path.join(SCR, f'v_tr_{os.getpid()}.bin')
    with open(ini, 'w') as f:
        for q in range(4):
            for c in np.nonzero(live[q])[0]:
                f.write(f'{TR[q]} {c}\n')
    subprocess.check_call([SK, path, ppath, 'trace', ini, str(gens), tr, str(seed)], env=env)
    ct = np.unpackbits(np.fromfile(tr, np.uint8).reshape(gens + 1, 4, -1), axis=2, bitorder='little')[:, :, :n]
    os.remove(ini); os.remove(tr); os.remove(ppath)
    grids = []
    for q in range(4):
        g = np.zeros(H ** 3, np.int8); g[flat[live[q]].ravel()] = 1; grids.append(g.reshape(H, H, H))
    gen = Coins(seed)
    bad = None
    for g in range(gens + 1):
        if g:
            coins = [gen.U() for _ in N]
            for q in range(4):
                grids[q] = oracle.step(grids[q], m)
                fl = grids[q].reshape(-1)
                for kk, c in enumerate(N):
                    fl[flat[c]] = int(coins[kk][q] < Tn[kk])
        for q in range(4):
            og = grids[q].reshape(-1)
            cop = og[flat]
            if not (cop == cop[:, :1]).all() or int(og.sum()) != int(cop.sum()) or not (ct[g, q] == cop[:, 0])[keep].all():
                bad = g; break
        if bad is not None:
            break
    res = 'MATCH over %d generations' % gens if bad is None else 'MISMATCH at generation %d' % bad
    print(f'slab ({h},{k}),(0,{d}) n {n}, {len(pos[0])} copies in the oracle torus of side {H}, coins from layer {L if L else "none"} '
          f'({len(N)} drawn, {int(keep.sum())} cells compared){"; NEGATIVE CONTROL (neighbour entry)" if neg else ""}: {res}', flush=True)
    return bad is None


def cstat(R, DW, DO, ng, seed):
    cells, nb, dep = skgeom.hull(R)
    path = skgeom.write_vessel(R)[0]
    _, _, inN, T, rows = skgeom.plan(R, DW, DO, fake_dens(dep), 'depth')
    ppath = os.path.join(SCR, f'v_plan_{os.getpid()}.bin')
    skgeom.write_plan(ppath, T)
    out = subprocess.check_output([SK, path, ppath, 'cstat', str(ng), str(seed)]).decode().split('\n')
    os.remove(ppath)
    rowsC = np.array([[int(x) for x in l.split()[1:]] for l in out if l.startswith('CSTAT')], float)
    p = rowsC[:, 2] / 65536
    tot = ng * 512
    z = (rowsC[:, 3] / tot - p) / np.sqrt(p * (1 - p) / tot)
    zneg = (rowsC[:, 3] / tot - (p + 0.01)) / np.sqrt(p * (1 - p) / tot)
    zs = (rowsC[:, 4] / ((ng - 1) * 512) - p * p) / np.sqrt(p * p * (1 - p * p) / ((ng - 1) * 512))
    za = (rowsC[:, 5] / (ng * 504) - p * p) / np.sqrt(p * p * (1 - p * p) / (ng * 504))
    chi = float((z ** 2).sum())
    k = len(z)
    ok = (abs(z).max() < 4.5 and abs(chi - k) < 5 * math.sqrt(2 * k) and abs(zs).max() < 4.5 and abs(za).max() < 4.5
          and abs(zs.sum() / math.sqrt(k)) < 4 and abs(za.sum() / math.sqrt(k)) < 4)
    okneg = abs(zneg).min() > 6
    print(f'coins R {R} DW {DW} DO {DO}: {k} cells x {tot} draws, {len(set(rowsC[:, 2]))} different thresholds: '
          f'frequency against T/65536 max |z| {abs(z).max():.2f}, chi2 {chi:.1f} on {k}; successive draws max |z| '
          f'{abs(zs).max():.2f} (pooled {zs.sum() / math.sqrt(k):+.2f}); neighbouring hulls max |z| {abs(za).max():.2f} '
          f'(pooled {za.sum() / math.sqrt(k):+.2f}): {"ok" if ok else "FAIL"}; against bias + 0.01 min |z| '
          f'{abs(zneg).min():.1f}: {"fails as it must" if okneg else "NEGATIVE CONTROL DID NOT FAIL"}', flush=True)
    return ok and okneg


def recount(R, DW, DO, gens, seed, burn=200, opt=False):
    cells, nb, dep = skgeom.hull(R)
    path = skgeom.write_vessel(R)[0]
    _, _, inN, T, rows = skgeom.plan(R, DW, DO, np.full(len(cells), 0.4166), 'depth')
    ppath = os.path.join(SCR, f'v_plan_{os.getpid()}.bin'); dpath = os.path.join(SCR, f'v_dump_{os.getpid()}.bin')
    dens = os.path.join(SCR, f'v_dens_{os.getpid()}.txt')
    skgeom.write_plan(ppath, T)
    env = dict(os.environ, SK_DUMP=dpath, SK_DENS='1', SK_DENSOUT=dens)
    if opt:
        env.update(SK_ONLY0='1', SK_RELEVANT='1')
    out = subprocess.check_output([SK, path, ppath, 'run', str(seed), str(gens), str(burn), str(gens)], env=env).decode().split('\n')
    w = [l for l in out if l.startswith('RES')][-1].split()
    get = lambda k, m=1: [int(x) for x in w[w.index(k) + 1:w.index(k) + 1 + m]]
    A = get('A')[0]; H = get('H')[0]
    dm = np.fromfile(dpath, np.uint8).reshape(gens, 512, 2)
    os.remove(ppath); os.remove(dpath)
    age = np.zeros(512, np.int64); inexc = np.zeros(512, bool); h1 = np.zeros(512, bool)
    c = dict(exposure=0, d=[0] * 8, ties=0, young=0, dips=0, cdip=0, hit1=0, chit1=0, popsum=0)
    consistent = True
    for g in range(gens):
        p = dm[g, :, 0].astype(np.int64); fm = dm[g, :, 1].astype(np.int64)
        consistent &= bool((((fm & 1) == 1) == (p == 0)).all())
        age += 1
        cnt = age > burn
        c['exposure'] += int(cnt.sum()); c['popsum'] += int(p[cnt].sum())
        low = p < H
        c['dips'] += int((low & ~inexc & cnt).sum())
        h1 &= low
        le1 = p <= 1
        c['hit1'] += int((le1 & ~h1 & cnt).sum())
        h1 |= le1; inexc = low
        end = fm != 0
        nfd = sum((fm >> f) & 1 for f in range(8))
        for f in range(8):
            c['d'][f] += int((((fm >> f) & 1) == 1)[cnt].sum())
        c['ties'] += int((cnt & ((fm & 1) == 1) & (nfd > 1)).sum())
        other = end & cnt & ((fm & 1) == 0)
        c['cdip'] += int((other & inexc).sum()); c['chit1'] += int((other & h1).sum())
        c['young'] += int((end & ~cnt).sum())
        age[end] = 0; inexc[end] = False; h1[end] = False
    mine = [c['exposure']] + c['d'] + [c['ties'], c['young'], c['dips'], c['cdip'], c['hit1'], c['chit1'], c['popsum']]
    theirs = get('exposure') + get('d', 8) + get('ties') + get('young') + get('dips') + get('cdip') + get('hit1') + get('chit1') + get('popsum')
    dd = skgeom.read_dens(dens) * float(open(dens).readline().split()[1]); os.remove(dens)
    facesum = int(round(dd[dep[:, 0] == 0].sum()))
    ok = mine == theirs and consistent and get('settled')[0] == 0 and facesum == c['popsum']
    print(f'recount R {R} DW {DW} DO {DO}{" (watched face only)" if opt else ""} seed {seed}, {gens} generations x 512 hulls, H {H}: exposure {mine[0]}, deaths '
          f'{c["d"]}, ties {c["ties"]}, young {c["young"]}, dips {c["dips"]} (cut {c["cdip"]}), to one cell {c["hit1"]} '
          f'(cut {c["chit1"]}), population sum {c["popsum"]} (per-cell counts: {facesum}): '
          f'{"equal to the RES line" if ok else "DIFFERENT: " + str(theirs)}', flush=True)
    return ok


if __name__ == '__main__':
    ok = True
    if 'slab' in sys.argv[1:]:         # the wrapped faces only
        ok = slab_check(1, 4, 15, 0, 600, 3) and slab_check(1, 4, 21, 0, 400, 4) and slab_check(1, 4, 15, 4, 300, 5)
        ok &= slab_check(1, 4, 21, 4, 200, 6) and slab_check(1, 4, 21, 3, 150, 7)
        ok &= not slab_check(1, 4, 15, 0, 100, 3, neg=True)
        print('SLAB VALIDATION PASSED' if ok else 'SLAB VALIDATION FAILED')
        sys.exit(0 if ok else 1)
    if 'darts' in sys.argv[1:]:        # the darts mode only (used for the density control)
        ok = darts_check(9, 1, 3, 64, 150, 21) and darts_check(11, 1, 3, 256, 60, 22) and darts_check(11, 6, 3, 16, 100, 23)
        ok &= not darts_check(9, 1, 3, 64, 60, 21, neg='before')
        print('DARTS VALIDATION PASSED' if ok else 'DARTS VALIDATION FAILED')
        sys.exit(0 if ok else 1)
    quoted = {9: ([45, 45, 54, 54, 57, 57], 42, 27, 9), 11: ([63, 63, 75, 75, 81, 81], 132, 96, 57), 13: ([84, 84, 99, 99, 108, 108], None, None, 168)}
    for R, (full, n1, n4, n6) in quoted.items():
        cells, nb, dep = skgeom.hull(R)
        f = [int((dep[:, 0] == k).sum()) for k in range(6)]
        s = [int(skgeom.region(dep, d, 3).sum()) for d in (1, 4, 6)]
        good = f == full and (n1 is None or s[0] == n1) and (n4 is None or s[1] == n4) and s[2] == n6
        print(f'sizes R {R}: n {len(cells)}, layers 0..5 under face 0 {f}, |N| at DO = 3 and DW = 1, 4, 6: {s}: '
              f'{"as quoted in research/blast" if good else "DIFFERENT"}', flush=True)
        ok &= good
    core11 = [int(((skgeom.hull(11)[2][:, 0] == k) & (skgeom.hull(11)[2][:, 1:].min(1) >= 3)).sum()) for k in range(1, 9)]
    ok &= core11 == [9, 9, 18, 18, 21, 21, 18, 18]
    print(f'sizes R 11: replaced cells by depth 1..8 {core11} (quoted: 9, 9, 18, 18, 21 and 57 deeper)')
    for R in (9, 11, 13):
        ok &= trace_check(R, 0, 0, 1200, 3)
    ok &= not trace_check(11, 0, 0, 300, 3, neg='nbr')
    for R, DW, DO, gens, key in ((9, 4, 3, 300, 'depth'), (9, 1, 3, 300, 'depth'), (11, 4, 3, 300, 'depth'), (11, 3, 3, 200, 'orbit'),
                                 (11, 1, 3, 200, 'depth'), (11, 4, 4, 300, 'orbit'), (13, 4, 3, 120, 'depth'), (13, 5, 5, 200, 'orbit'),
                                 (13, 4, 4, 200, 'orbit'), (13, 6, 6, 300, 'orbit')):
        ok &= trace_check(R, DW, DO, gens, 41 + R + DW, key)
    for neg in ('thr', 'before', 'swapN'):
        ok &= not trace_check(11, 4, 3, 200, 9, neg=neg)
    for R, DW, DO, gens, key in ((9, 4, 0, 300, 'orbit'), (11, 4, 0, 200, 'orbit'), (11, 4, 3, 200, 'depth'), (13, 5, 0, 100, 'orbit')):
        ok &= trace_check(R, DW, DO, gens, 77 + R + DW, key, opt=True)
    ok &= not trace_check(11, 4, 0, 100, 9, 'orbit', neg='thr', opt=True)
    ok &= cstat(11, 1, 3, 4000, 5)
    ok &= cstat(13, 4, 3, 2000, 6)
    ok &= recount(9, 0, 0, 30000, 11)
    ok &= recount(9, 4, 3, 30000, 12)
    ok &= recount(9, 1, 1, 30000, 13)
    ok &= recount(9, 4, 0, 30000, 14, opt=True)
    print('VALIDATION PASSED' if ok else 'VALIDATION FAILED')
    sys.exit(0 if ok else 1)
