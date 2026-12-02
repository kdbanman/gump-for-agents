#!/usr/bin/env python3
"""The ruin curve of a tube's front, by fixed-effort splitting (no tilt, no model of the die-back tail).

psi(x) = P(the front of an empty band retreats to r <= r_0 - x before it advances to r >= r_0 + a), r_0 its position
in a state drawn from the free front after a burn-in. Cramer-Lundberg: -ln psi(x) = kappa* x + O(1) for large x, for
stationary mixing increments, kappa* the positive root of Lambda (SWEEP.md section 1). Splitting at the levels
x = 1 .. K: stage k draws M stored states of level k uniformly with replacement, runs each on fresh randomness until
retreat >= k+1 (stored for level k+1) or advance >= a (failure); P_k = successes / M; psi(K) = prod P_k (unbiased:
the Feynman-Kac particle estimate). Prints ln psi(x), the stage probabilities, the number of distinct level-0
ancestors of each level's states, and the least-squares slope of -ln psi over x in [x1, x2].

    python3 ruin.py gump H K D L M Klev a seed thr1 thr2 [x1 x2]
        gump's skin chain with L real layers over fresh coins (thresholds in 1/4096) on the slab (H,K),(0,D); the
        functions coins / step_real of skin.py (validated against reference/oracle.py); axial coordinate and front as
        in `skin.py tail` (s = the linear form vanishing on (H,K), divided by gcd; r = largest s carrying a live face
        cell); face held dead on s < 3. Start: M replicas from a 0.35 soup, 70 generations, face emptied on s >= 45,
        30 more generations; the states then are level 0.
    python3 ruin.py dice H K D M Klev a seed [x1 x2]
        the one-layer dice surrogate (kern.py) on the tube (H,K),(0,D) as in `sweep.py clone`: wall b < 2 or
        b >= D - 2; start b in [2, 50) at density 1/2, 40 generations; r = largest occupied b.
    python3 ruin.py plain H K D L M T Hh a seed thr1 thr2 [Xmax]
        plain running of M free fronts with the fast stepper (docstring of run_plain): one-generation retreat counts
        (COUNTS1, for lundberg.py) and the ruin counts psi(x) by direct counting, x = 1..Xmax, with group errors.
    python3 ruin.py fast H K D L M Klev a seed thr1 thr2 [x1 x2]
        the splitting of `gump`, with the fast stepper FastSkin (cell-major; validated by `fastvalidate`).
    python3 ruin.py fastvalidate H K D [GENS]
        FastSkin against reference/oracle.py, every step lifted with its coins, 3 lanes; negative control.
    python3 ruin.py validate H K D [GENS]
        gump on the slab (H,K),(0,D) against reference/oracle.py on the covering cubic torus (3 lanes, every cell,
        every generation) and the skin chain L = 5 (every step lifted into the oracle with its coins), each with a
        negative control (one neighbour replaced) that must fail.
"""
import sys, os, time
from math import gcd
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
WALL = int(os.environ.get('WALL', '3'))     # face held dead on s < WALL (units of s); 3 unless set


def splitting(stp, front, x0, Klev, a, M, rng, x1, x2, label, per, tmax=600, ax=0):
    """x0: uint8 states with the replicas along axis `ax` (0: replica-major, 1: cell-major)."""
    r0 = front(x0)
    S, R0, ROOT = x0, r0, np.arange(len(r0))
    lnpsi = [0.0]; probs = []; roots = [len(r0)]; gens = 0
    for k in range(Klev):
        idx = rng.integers(0, len(R0), size=M)
        x = S.take(idx, axis=ax); r0k = R0[idx]; rt = ROOT[idx]
        keepS, keepR, keepT = [], [], []
        r = front(x)
        done = r <= r0k - (k + 1)
        if done.any():
            keepS.append(x.compress(done, axis=ax)); keepR.append(r0k[done]); keepT.append(rt[done])
        act = ~done
        x, r0k, rt = x.compress(act, axis=ax), r0k[act], rt[act]
        t = 0
        while len(r0k) and t < tmax:
            x = stp(x); t += 1; gens += len(r0k)
            r = front(x)
            succ = r <= r0k - (k + 1)
            fail = r >= r0k + a
            if succ.any():
                keepS.append(x.compress(succ, axis=ax)); keepR.append(r0k[succ]); keepT.append(rt[succ])
            go = ~(succ | fail)
            x, r0k, rt = x.compress(go, axis=ax), r0k[go], rt[go]
        ns = sum(len(v) for v in keepR)
        p = ns / M
        probs.append(p)
        if ns == 0:
            print('  level %d: no success; stop' % (k + 1), flush=True)
            break
        S = np.concatenate(keepS, axis=ax); R0 = np.concatenate(keepR); ROOT = np.concatenate(keepT)
        lnpsi.append(lnpsi[-1] + np.log(p)); roots.append(len(np.unique(ROOT)))
        print('  level %2d (%3d cells): P = %.4f  ln psi = %8.4f  distinct roots %5d  unfinished %d  replica-generations %d'
              % (k + 1, (k + 1) * per, p, lnpsi[-1], roots[-1], len(r0k), gens), flush=True)
    xs = np.arange(len(lnpsi))
    sel = (xs >= x1) & (xs <= x2)
    out = {}
    if sel.sum() >= 2:
        sl = -np.polyfit(xs[sel], np.array(lnpsi)[sel], 1)[0]
        out['slope'] = sl
        print('RESULT %s levels %d..%d: slope of -ln psi = %.4f per unit = %.5f per cell (%d cells a unit)'
              % (label, x1, x2, sl, sl / per, per), flush=True)
    for (u1, u2) in ((1, 5), (2, 6), (5, 10), (10, 15), (15, 20), (20, 25), (10, 20)):
        sel = (xs >= u1) & (xs <= u2)
        if sel.sum() >= 3 and xs.max() >= u2:
            sl = -np.polyfit(xs[sel], np.array(lnpsi)[sel], 1)[0]
            print('  local slope x = %2d..%2d: %.4f per unit = %.5f per cell' % (u1, u2, sl, sl / per))
    print('LNPSI ' + ' '.join('%.5f' % v for v in lnpsi), flush=True)
    return out


def run_gump(H, K, D, L, M, Klev, a, seed, thr, x1, x2):
    import slabgeom, skin
    rng = np.random.default_rng(seed)
    A, n, nbr = slabgeom.build(H, K, D)
    nbrL = nbr[:L * A]
    ids = np.arange(A); ii, jj = (ids // 3) // D, (ids // 3) % D
    g0 = gcd(H, K) if K else H
    NB = H * D // g0
    s = ((H * jj - K * ii) // g0) % NB
    order = np.argsort(s, kind='stable'); per = A // NB
    assert (np.bincount(s, minlength=NB) == per).all()
    wall = np.flatnonzero(s < 3); band = np.flatnonzero(s >= 45)
    W = L * A

    def stp(xr):
        x = np.zeros((xr.shape[0], n + 1), np.uint8); x[:, :W] = xr
        skin.coins(x, L, A, n, thr, rng); skin.step_real(x, L, A, nbrL); x[:, wall] = 0
        return x[:, :W].copy()

    def front(xr):
        occ = xr[:, :A][:, order].reshape(xr.shape[0], NB, per).any(2)
        return np.where(occ.any(1), NB - 1 - np.argmax(occ[:, ::-1], axis=1), -10 ** 6).astype(float)

    x = (rng.random((M, W)) < 0.35).astype(np.uint8)
    for _ in range(70):
        x = stp(x)
    x[:, band] = 0
    for _ in range(30):
        x = stp(x)
    r0 = front(x)
    print('ruin: gump skin chain L=%d on (%d,%d),(0,%d) (%d values of s, %d cells a unit), coins %d/4096 %d/4096, M = %d, a = %d, seed %d; start fronts %.1f +- %.1f (min %.0f max %.0f)'
          % (L, H, K, D, NB, per, thr[0], thr[1], M, a, seed, r0.mean(), r0.std(), r0.min(), r0.max()), flush=True)
    assert r0.min() - Klev > 6 and r0.max() + a < NB - 3, 'vessel too short'
    return splitting(stp, front, x, Klev, a, M, rng, x1, x2, 'gump (%d,%d)' % (H, K), per)


def run_dice(H, K, D, M, Klev, a, seed, x1, x2):
    from kern import torus_graph, AT
    rng = np.random.default_rng(seed)
    cells, nb = torus_graph(H, K, D)
    nbi = np.array(nb)
    bcoord = np.array([b for (o, a_, b) in cells])
    wall = (bcoord < 2) | (bcoord >= D - 2)
    order = np.argsort(bcoord, kind='stable'); per = 3 * H

    def stp(x):
        y = (rng.random(x.shape) < AT[x, x[:, nbi].sum(2)]).astype(np.uint8)
        y[:, wall] = 0
        return y

    def front(x):
        occ = x[:, order].reshape(x.shape[0], D, per).any(2)
        return np.where(occ.any(1), D - 1 - np.argmax(occ[:, ::-1], axis=1), -10 ** 6).astype(float)

    x = np.zeros((M, len(cells)), np.uint8)
    sel = (bcoord >= 2) & (bcoord < 50)
    x[:, sel] = rng.random((M, sel.sum())) < 0.5
    for _ in range(40):
        x = stp(x)
    r0 = front(x)
    print('ruin: dice surrogate on (%d,%d),(0,%d), %d cells a unit, M = %d, a = %d, seed %d; start fronts %.1f +- %.1f (min %.0f max %.0f)'
          % (H, K, D, per, M, a, seed, r0.mean(), r0.std(), r0.min(), r0.max()), flush=True)
    assert r0.min() - Klev > 4 and r0.max() + a < D - 4, 'vessel too short'
    return splitting(stp, front, x, Klev, a, M, rng, x1, x2, 'dice (%d,%d)' % (H, K), per)


def validate(H, K, D, gens):
    """skin.py's validation, for any slab: gump and the skin chain L = 5 against the oracle, with negative controls."""
    import slabgeom, skin
    sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'reference'))
    import oracle
    ok = True
    A, n, nbr = slabgeom.build(H, K, D)
    G, m, idx = skin.lift_map(H, K, D, oracle); sel = idx >= 0
    assert np.array_equal(np.unique(idx[sel]), np.arange(n)), 'lift map does not cover the slab'
    for swap in (False, True):
        nb = nbr.copy()
        if swap:
            c = n // 2 + 5; nb[c, 0] = (int(nb[c, 0]) + 3) % n
        rng = np.random.default_rng(5 + H + D)
        x = np.zeros((3, n + 1), np.uint8); x[:, :n] = rng.random((3, n)) < 0.35
        hs = []
        for lane in range(3):
            h = np.zeros((G, G, G), np.int8); h[sel] = x[lane, idx[sel]]; hs.append(h)
        bad = None
        for g in range(1, gens + 1):
            skin.step_gump(x, nb, n)
            for lane in range(3):
                hs[lane] = oracle.step(hs[lane], m)
                if (hs[lane][~sel] != 0).any() or not (hs[lane][sel] == x[lane, idx[sel]]).all():
                    bad = g; break
            if bad:
                break
        if not swap:
            print('gump on slab (%d,%d),(0,%d), %d cells: %d generations x 3 lanes against the oracle: %s'
                  % (H, K, D, n, gens, 'ALL EQUAL' if bad is None else 'DIFFERS at generation %d' % bad), flush=True)
            ok &= bad is None
        else:
            print('   negative control: %s' % ('NOT DETECTED (bad)' if bad is None else 'fails at generation %d, as it must' % bad), flush=True)
            ok &= bad is not None
    L = 5; thr = (1660, 1778)
    for swap in (False, True):
        nb = nbr.copy()
        if swap:
            c = (L - 1) * A + 7; nb[c, 3] = (int(nb[c, 3]) + 3) % n
        rng = np.random.default_rng(13)
        x = np.zeros((3, n + 1), np.uint8); x[:, :L * A] = rng.random((3, L * A)) < 0.35
        bad = None
        for g in range(1, gens + 1):
            skin.coins(x, L, A, n, thr, rng)
            before = x.copy()
            skin.step_real(x, L, A, nb[:L * A])
            for lane in range(3):
                h = np.zeros((G, G, G), np.int8); h[sel] = before[lane, idx[sel]]
                h = oracle.step(h, m)
                lifted = np.zeros(n, np.uint8); lifted[idx[sel]] = h[sel]
                if not (lifted[:L * A] == x[lane, :L * A]).all():
                    bad = g; break
            if bad:
                break
        if not swap:
            print('skin chain L = 5 on (%d,%d),(0,%d): %d generations x 3 lanes, each step lifted into the oracle: %s'
                  % (H, K, D, gens, 'ALL EQUAL' if bad is None else 'DIFFERS at generation %d' % bad), flush=True)
            ok &= bad is None
        else:
            print('   negative control (layer 4): %s' % ('NOT DETECTED (bad)' if bad is None else 'fails at generation %d, as it must' % bad), flush=True)
            ok &= bad is not None
    print('VALIDATION', 'PASSED' if ok else 'FAILED', flush=True)


def run_plain(H, K, D, L, M, T, Hh, a, seed, thr, Xmax=16, chunk=5000, band0=45, ngroups=10):
    """Plain running of M free fronts (the design of `skin.py tail`, fast stepper): 70 generations from a 0.35 soup,
    face emptied on s >= band0, 20 more generations, then T+1 recorded front positions. Prints the one-generation
    retreat counts (a COUNTS1 line, the format lundberg.py reads) and the ruin counts: for every start t0 <= T - Hh,
    depth = largest retreat r_t0 - r_t before the front first reaches r_t0 + a (within Hh generations; else censored);
    PSI line: starts, censored, number with depth >= x for x = 1..Xmax; PSIG lines: the same for ngroups groups of
    replicas (independent), for errors."""
    rng = np.random.default_rng(seed)
    fs = FastSkin(H, K, D, L, thr, rng)
    A, W = fs.A, fs.W
    ids = np.arange(A); ii, jj = (ids // 3) // D, (ids // 3) % D
    g0 = gcd(H, K) if K else H
    NB = H * D // g0
    s = ((H * jj - K * ii) // g0) % NB
    order = np.argsort(s, kind='stable'); per = A // NB
    assert (np.bincount(s, minlength=NB) == per).all()
    wall = np.flatnonzero(s < WALL); band = np.flatnonzero(s >= band0)

    def stp(X):
        Xn = fs.step(X); Xn[wall] = 0
        return Xn

    def front(X):
        occ = X[:A][order].reshape(NB, per, X.shape[1]).any(1)
        return np.where(occ.any(0), NB - 1 - np.argmax(occ[::-1], axis=0), -10 ** 4)

    Rs = []; Rbs = []; Dns = []
    prof = np.zeros((L, 60)); profn = np.zeros((L, 60))
    for c0 in range(0, M, chunk):
        m = min(chunk, M - c0)
        X = (rng.random((W, m)) < 0.35).astype(np.uint8)
        for _ in range(70):
            X = stp(X)
        X[band] = 0
        rb = [front(X)]                               # the fresh edge: positions from the moment of emptying
        for _ in range(20):
            X = stp(X); rb.append(front(X))
        Rbs.append(np.array(rb))
        R = np.empty((T + 1, m), np.int32); R[0] = front(X)
        Dn = np.empty((T + 1, m), np.float32)          # face density of the 4 units r-4 .. r-1 behind the front
        idxm = np.arange(m)

        def near(X, r):
            occ = X[:A][order].reshape(NB, per, X.shape[1]).mean(1)
            return np.mean([occ[np.clip(r - d, 0, NB - 1), idxm] for d in range(1, 5)], axis=0)
        Dn[0] = near(X, R[0])
        for t in range(1, T + 1):
            X = stp(X); R[t] = front(X); Dn[t] = near(X, R[t])
            if t in (T // 2, T):                       # density of each real layer at distance d behind the front
                r = R[t]
                for lay in range(L):
                    occ = X[lay * A:(lay + 1) * A][order].reshape(NB, per, m).mean(1)     # (NB, m)
                    for d in range(0, 60):
                        sd = r - d
                        ok = sd >= 3
                        prof[lay, d] += occ[np.clip(sd, 0, NB - 1), np.arange(m)][ok].sum(); profn[lay, d] += ok.sum()
        Rs.append(R); Dns.append(Dn)
    R = np.concatenate(Rs, axis=1).astype(np.int64)
    assert R.max() < NB - 4 and R.min() > 3, 'front reached the end or the wall: enlarge D'
    d1 = (R[1:] - R[:-1]).ravel()
    v = (R[-1] - R[0]).mean() / T
    var20 = (R[20:] - R[:-20]).var() / 20
    print('plain (fast stepper): gump skin chain L=%d on (%d,%d),(0,%d), %d cells a unit, coins %d/4096 %d/4096, %d replicas x %d generations, seed %d; speed %.4f, variance per generation %.4f (lag 20)'
          % (L, H, K, D, per, thr[0], thr[1], M, T, seed, v, var20), flush=True)
    print('COUNTS1 cells_per_unit %d n %d v %.5f var20 %.5f var1 %.5f retreats>=g(1..20): %s'
          % (per, len(d1), v, var20, d1.var(), ' '.join(str(int((d1 <= -g).sum())) for g in range(1, 21))), flush=True)
    n0 = T - Hh + 1
    base = R[:n0]
    depth = np.zeros_like(base); stopped = np.zeros(base.shape, bool)
    for h in range(1, Hh + 1):
        cur = R[h:h + n0]
        upd = ~stopped
        depth = np.where(upd, np.maximum(depth, base - cur), depth)
        stopped |= cur >= base + a
    cens = ~stopped
    grp = np.arange(M) % ngroups

    def counts(mask):
        dd = depth[:, mask]; cc = cens[:, mask]
        return [dd.size, int(cc.sum())] + [int((dd >= x).sum()) for x in range(1, Xmax + 1)]
    print('PSI a %d Hh %d: ' % (a, Hh) + ' '.join(str(v_) for v_ in counts(np.ones(M, bool))), flush=True)
    for g in range(ngroups):
        print('PSIG %d: ' % g + ' '.join(str(v_) for v_ in counts(grp == g)))
    # two fronts: replica i (left front) and replica i + M/2 (right front) as the two ends of one band of width a;
    # S = sum of their advances; depth2 = largest -S before S >= a (the band closes): the band's own ruin curve
    h2 = M // 2
    S0 = R[:, :h2] + R[:, h2:2 * h2]
    base2 = S0[:n0]
    depth2 = np.zeros_like(base2); stopped2 = np.zeros(base2.shape, bool)
    for h in range(1, Hh + 1):
        cur = S0[h:h + n0]
        depth2 = np.where(~stopped2, np.maximum(depth2, base2 - cur), depth2)
        stopped2 |= cur >= base2 + a
    print('PSI2 a %d Hh %d: %d %d ' % (a, Hh, depth2.size, int((~stopped2).sum())) + ' '.join(str(int((depth2 >= x).sum())) for x in range(1, Xmax + 1)), flush=True)
    g2 = np.arange(h2) % ngroups
    for g in range(ngroups):
        dd2 = depth2[:, g2 == g]
        print('PSI2G %d: %d %d ' % (g, dd2.size, int((~stopped2[:, g2 == g]).sum())) + ' '.join(str(int((dd2 >= x).sum())) for x in range(1, Xmax + 1)))
    # fresh edge: start = the generation the face beyond s = band0 - 1 was emptied (the edge of a 90-generation-old
    # living tube, no front history); depth before the front first stands a units ahead, within Hh generations
    Rf = np.concatenate([np.concatenate(Rbs, axis=1), R[1:].astype(np.int64)], axis=0)[:Hh + 1]
    dpt = np.zeros(M, np.int64); stp_ = np.zeros(M, bool)
    for h in range(1, Hh + 1):
        dpt = np.where(~stp_, np.maximum(dpt, Rf[0] - Rf[h]), dpt); stp_ |= Rf[h] >= Rf[0] + a
    print('FRESH a %d Hh %d: %d %d ' % (a, Hh, M, int((~stp_).sum())) + ' '.join(str(int((dpt >= x).sum())) for x in range(1, Xmax + 1)), flush=True)
    for g in range(ngroups):
        sel_ = grp == g
        print('FRESHG %d: %d %d ' % (g, sel_.sum(), int((~stp_[sel_]).sum())) + ' '.join(str(int((dpt[sel_] >= x).sum())) for x in range(1, Xmax + 1)))
    # the wake before a die-back: mean face density of the 4 units behind the front k generations before a
    # one-generation retreat of >= 3 units, against all generations
    Dn = np.concatenate(Dns, axis=1).astype(np.float64)
    big = np.zeros(R.shape, bool); big[1:] = (R[1:] - R[:-1]) <= -3
    out = []
    for k in range(1, 11):
        ev = big[k:]
        out.append('%d: %.4f (%d)' % (k, Dn[:-k][ev].mean() if ev.any() else float('nan'), int(ev.sum())))
    print('WAKE mean face density of the 4 units behind the front: all generations %.4f (sd %.4f); k generations before a retreat >= 3 units: %s'
          % (Dn.mean(), Dn.std(), '  '.join(out)), flush=True)
    pr = prof / np.maximum(profn, 1)
    for lay in range(L):
        print('PROFILE layer %d, density at d = 0..59 units behind the front (times T/2 and T): ' % lay + ' '.join('%.4f' % v_ for v_ in pr[lay]))
    # one-generation retreats by size, and the largest multi-generation drawdown below the running maximum
    run_max = np.maximum.accumulate(R, axis=0)
    dd = (run_max - R)[20:].ravel()
    print('DRAWDOWN (generations >= 20 of the record): ' + ' '.join(str(int((dd >= x).sum())) for x in range(1, Xmax + 1)) + ' of %d' % dd.size, flush=True)


class FastSkin:
    """The skin chain in cell-major layout (rows = cells of the real layers, columns = replicas): the same chain as
    skin.coins + skin.step_real (the coins are drawn differently: 16-bit words of the generator's raw output masked to
    12 bits, uniform on 0..4095, so a coin is alive with probability thr/4096 exactly). Validated against the oracle by
    `ruin.py validate` (each step lifted into reference/oracle.py with its coins)."""

    def __init__(self, H, K, D, L, thr, rng):
        import slabgeom
        A, n, nbr = slabgeom.build(H, K, D)
        self.A, self.n, self.L, self.W, self.thr, self.rng = A, n, L, L * A, thr, rng
        Z = (L + 2) * A                                   # one zero row stands for layers >= L+2 and the outside
        self.Z = Z
        self.nbr = np.ascontiguousarray(np.where(nbr[:L * A] >= Z, Z, nbr[:L * A]).T)   # (12, W)

    def coins(self, M):
        A = self.A
        raw = self.rng.bit_generator.random_raw(size=(2 * A * M + 3) // 4)
        u = (raw.view(np.uint16)[:2 * A * M] & 4095).reshape(2, A, M)
        return (u[0] < self.thr[0]).astype(np.uint8), (u[1] < self.thr[1]).astype(np.uint8)

    def step(self, X, c=None, nbr=None):
        W, A, Z = self.W, self.A, self.Z
        M = X.shape[1]
        c0, c1 = self.coins(M) if c is None else c
        Y = np.empty((Z + 1, M), np.uint8)
        Y[:W] = X; Y[W:W + A] = c0; Y[W + A:Z] = c1; Y[Z] = 0
        nb = self.nbr if nbr is None else nbr
        k = Y[nb[0]]
        for t in range(1, 12):
            k += Y[nb[t]]
        return ((k == 4) | (k == 5) | ((k == 3) & (X == 1))).astype(np.uint8)


def run_fast(H, K, D, L, M, Klev, a, seed, thr, x1, x2, band0=45):
    rng = np.random.default_rng(seed)
    fs = FastSkin(H, K, D, L, thr, rng)
    A, W = fs.A, fs.W
    ids = np.arange(A); ii, jj = (ids // 3) // D, (ids // 3) % D
    g0 = gcd(H, K) if K else H
    NB = H * D // g0
    s = ((H * jj - K * ii) // g0) % NB
    order = np.argsort(s, kind='stable'); per = A // NB
    assert (np.bincount(s, minlength=NB) == per).all()
    wall = np.flatnonzero(s < WALL); band = np.flatnonzero(s >= band0)

    def stp(X):
        Xn = fs.step(X); Xn[wall] = 0
        return Xn

    def front(X):
        occ = X[:A][order].reshape(NB, per, X.shape[1]).any(1)
        return np.where(occ.any(0), NB - 1 - np.argmax(occ[::-1], axis=0), -10 ** 6).astype(float)

    X = (rng.random((W, M)) < 0.35).astype(np.uint8)
    for _ in range(70):
        X = stp(X)
    X[band] = 0
    for _ in range(30):
        X = stp(X)
    r0 = front(X)
    print('ruin (fast stepper): gump skin chain L=%d on (%d,%d),(0,%d) (%d values of s, %d cells a unit), coins %d/4096 %d/4096, M = %d, a = %d, seed %d; start fronts %.1f +- %.1f (min %.0f max %.0f)'
          % (L, H, K, D, NB, per, thr[0], thr[1], M, a, seed, r0.mean(), r0.std(), r0.min(), r0.max()), flush=True)
    assert r0.min() - Klev > 6 and r0.max() + a < NB - 3, 'vessel too short'
    return splitting(stp, front, X, Klev, a, M, rng, x1, x2, 'gump (%d,%d)' % (H, K), per, ax=1)


def validate_fast(H, K, D, gens, L=5, thr=(1660, 1778)):
    """FastSkin against reference/oracle.py: every step, 3 lanes, the full state with the coins drawn lifted into the
    oracle; the oracle's layers 0..L-1 must equal the fast step. Negative control: one neighbour of a layer-(L-1) cell."""
    import slabgeom, skin
    sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'reference'))
    import oracle
    G, m, idx = skin.lift_map(H, K, D, oracle); sel = idx >= 0
    ok = True
    for swap in (False, True):
        rng = np.random.default_rng(17)
        fs = FastSkin(H, K, D, L, thr, rng)
        A, n, W = fs.A, fs.n, fs.W
        nb = fs.nbr.copy()
        if swap:
            c = (L - 1) * A + 7; nb[3, c] = (int(nb[3, c]) + 3) % W
        X = (rng.random((W, 3)) < 0.35).astype(np.uint8)
        bad = None; share = [0, 0]
        for g in range(1, gens + 1):
            c0, c1 = fs.coins(3); share[0] += c0.sum(); share[1] += c1.sum()
            Xn = fs.step(X, (c0, c1), nb)
            for lane in range(3):
                full = np.zeros(n, np.uint8)
                full[:W] = X[:, lane]; full[W:W + A] = c0[:, lane]; full[W + A:W + 2 * A] = c1[:, lane]
                h = np.zeros((G, G, G), np.int8); h[sel] = full[idx[sel]]
                h = oracle.step(h, m)
                lifted = np.zeros(n, np.uint8); lifted[idx[sel]] = h[sel]
                if not (lifted[:W] == Xn[:, lane]).all():
                    bad = g; break
            if bad:
                break
            X = Xn
        if not swap:
            f = [v / (3 * A * gens) for v in share]
            print('fast skin chain L = %d on (%d,%d),(0,%d): %d generations x 3 lanes, each step lifted into the oracle with its coins: %s; coin shares %.4f %.4f (biases %.4f %.4f); face density at the end %.3f'
                  % (L, H, K, D, gens, 'ALL EQUAL' if bad is None else 'DIFFERS at generation %d' % bad, f[0], f[1], thr[0] / 4096, thr[1] / 4096, X[:A].mean()), flush=True)
            ok &= bad is None and abs(f[0] - thr[0] / 4096) < 0.01 and abs(f[1] - thr[1] / 4096) < 0.01
        else:
            print('   negative control (one neighbour of a cell of layer %d replaced): %s' % (L - 1, 'NOT DETECTED (bad)' if bad is None else 'fails at generation %d, as it must' % bad), flush=True)
            ok &= bad is not None
    print('FAST VALIDATION', 'PASSED' if ok else 'FAILED', flush=True)


if __name__ == '__main__':
    t0 = time.time()
    if sys.argv[1] == 'validate':
        H, K, D = map(int, sys.argv[2:5]); validate(H, K, D, int(sys.argv[5]) if len(sys.argv) > 5 else 1000)
    elif sys.argv[1] == 'gump':
        H, K, D, L, M, Klev, a, seed, t1, t2 = [int(v) for v in sys.argv[2:12]]
        x1, x2 = (int(sys.argv[12]), int(sys.argv[13])) if len(sys.argv) > 13 else (10, 20)
        run_gump(H, K, D, L, M, Klev, a, seed, (t1, t2), x1, x2)
    elif sys.argv[1] == 'fastvalidate':
        H, K, D = map(int, sys.argv[2:5]); validate_fast(H, K, D, int(sys.argv[5]) if len(sys.argv) > 5 else 1000)
    elif sys.argv[1] == 'fast':
        H, K, D, L, M, Klev, a, seed, t1, t2 = [int(v) for v in sys.argv[2:12]]
        x1, x2 = (int(sys.argv[12]), int(sys.argv[13])) if len(sys.argv) > 13 else (10, 20)
        run_fast(H, K, D, L, M, Klev, a, seed, (t1, t2), x1, x2)
    elif sys.argv[1] == 'plain':
        H, K, D, L, M, T, Hh, a, seed, t1, t2 = [int(v) for v in sys.argv[2:13]]
        run_plain(H, K, D, L, M, T, Hh, a, seed, (t1, t2), Xmax=int(sys.argv[13]) if len(sys.argv) > 13 else 16)
    elif sys.argv[1] == 'dice':
        H, K, D, M, Klev, a, seed = [int(v) for v in sys.argv[2:9]]
        x1, x2 = (int(sys.argv[9]), int(sys.argv[10])) if len(sys.argv) > 10 else (8, 20)
        run_dice(H, K, D, M, Klev, a, seed, x1, x2)
    print('seconds %.0f' % (time.time() - t0))
