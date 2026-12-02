#!/usr/bin/env python3
"""Gump's skin chain on a wrapped slab, in numpy, and the cloned exponent of the front of an empty band of the face.

Chain (the one of research/blast/ffsw/README.md): 8 {111} layers, periodic in the plane under (H,K),(0,D); the state is
the layers 0..L-1 ("real"); one step: every cell of the layers L and L+1 is a fresh coin (thresholds in 1/4096), the
layers above are dead, then B45/S345 is applied to the real layers. Layer 0 is the face. Geometry: slabgeom.py (a copy
of research/blast/density/slabgeom.py, validated here on its own).

    python3 skin.py validate [GENS=1000]
        gump (all 8 layers real) on the slabs (2,2),(0,10) and (1,4),(0,21) against reference/oracle.py on the covering
        cubic torus, every cell, every generation, 3 lanes; negative control (one neighbour replaced) must fail;
        the skin chain L = 5 on (2,2),(0,10): each generation the full state with its coins is lifted into the oracle,
        the oracle steps once, and its layers 0..4 must equal the next real layers; negative control likewise.
    python3 skin.py clone H K D L M age burn T seed thr1 thr2 kappa1 kappa2 ...
        axial coordinate of a face cell: s = (j - i) mod D (a unit of s = 3H face cells for the loop vector (H,H)...
        valid for the tubes (2,2),(0,D): 6 cells a unit).  M replicas from a 0.35 soup, `age` generations; then the face
        is emptied on s >= D-BAND (the band; BAND = 110 unless set in the environment) and held dead on s < 3 (a wall that stops the band's other front);
        `burn` more generations; then for each kappa: T generations of cloning with weights exp(-kappa * increment
        of r), r = the largest s carrying a live face cell.  Prints Lambda(kappa) (mean of ln mean weight after 20
        tilted generations; error from blocks of 20) and the root.
    python3 skin.py tail H K D L M age T seed thr1 thr2
        plain running of M free fronts (band = s >= 45) for T generations (axial coordinate = the linear form that
        vanishes on the loop vector (H,K), divided by gcd; (2,2): j - i, 6 cells a unit; (4,0): j, 12 cells a unit);
        a line COUNTS1 with the raw one-generation retreat counts; the law of the front's increments over
        lags 1..20, the tail of its retreats, the root each lag's sample moment would give.
"""
import sys, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import slabgeom
BAND = int(os.environ.get('BAND', '110'))     # width of the emptied band, units of s


def rule(k, s):
    return ((k == 4) | (k == 5) | ((k == 3) & (s == 1))).astype(np.uint8)


def step_gump(x, nbr, n):
    """x: (M, n+1) uint8 with x[:, n] = 0; all 8 layers real."""
    k = x[:, nbr].sum(2, dtype=np.uint8)
    x[:, :n] = rule(k, x[:, :n])


def coins(x, L, A, n, thr, rng):
    M = x.shape[0]
    x[:, L * A:(L + 1) * A] = rng.integers(0, 4096, size=(M, A), dtype=np.int16) < thr[0]
    x[:, (L + 1) * A:(L + 2) * A] = rng.integers(0, 4096, size=(M, A), dtype=np.int16) < thr[1]
    x[:, (L + 2) * A:n] = 0


def step_real(x, L, A, nbrL):
    k = x[:, nbrL].sum(2, dtype=np.uint8)
    x[:, :L * A] = rule(k, x[:, :L * A])


def lift_map(H, K, D, oracle):
    N = H * D; G = 2 * N; m = oracle.masks(G)
    idx = np.full((G, G, G), -1, np.int64)
    for a in range(3):
        for x, y, z in np.argwhere(m[a]):
            c = [(x - (a == 0)) // 2, (y - (a == 1)) // 2, (z - (a == 2)) // 2]
            l = (c[0] + c[1] + c[2]) % N
            if l < 8:
                idx[x, y, z] = slabgeom.cid(l, c[0], c[1], a, H, K, D)
    return G, m, idx


def validate(gens):
    sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'reference'))
    import oracle
    ok = True
    for (H, K, D) in ((2, 2, 10), (1, 4, 21)):
        A, n, nbr = slabgeom.build(H, K, D)
        G, m, idx = lift_map(H, K, D, oracle); sel = idx >= 0
        for swap in (False, True):
            nb = nbr.copy()
            if swap:
                c = n // 2 + 5; nb[c, 0] = (int(nb[c, 0]) + 3) % n
            rng = np.random.default_rng(7 + H + D)
            x = np.zeros((3, n + 1), np.uint8); x[:, :n] = rng.random((3, n)) < 0.35
            hs = []
            for lane in range(3):
                h = np.zeros((G, G, G), np.int8); h[sel] = x[lane, idx[sel]]; hs.append(h)
            bad = None
            for g in range(1, gens + 1):
                step_gump(x, nb, n)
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
                print('   negative control (one neighbour replaced): %s' % ('NOT DETECTED (bad)' if bad is None else 'fails at generation %d, as it must' % bad), flush=True)
                ok &= bad is not None
    H, K, D, L = 2, 2, 10, 5
    A, n, nbr = slabgeom.build(H, K, D)
    G, m, idx = lift_map(H, K, D, oracle); sel = idx >= 0
    for swap in (False, True):
        nb = nbr.copy()
        if swap:
            c = (L - 1) * A + 7; nb[c, 3] = (int(nb[c, 3]) + 3) % n
        rng = np.random.default_rng(11)
        x = np.zeros((3, n + 1), np.uint8); x[:, :L * A] = rng.random((3, L * A)) < 0.35
        bad = None; share = [0, 0]
        for g in range(1, gens + 1):
            coins(x, L, A, n, (1660, 1778), rng)
            share[0] += x[:, L * A:(L + 1) * A].sum(); share[1] += x[:, (L + 1) * A:(L + 2) * A].sum()
            before = x.copy()
            step_real(x, L, A, nb[:L * A])
            for lane in range(3):
                h = np.zeros((G, G, G), np.int8); h[sel] = before[lane, idx[sel]]
                h = oracle.step(h, m)
                lifted = np.zeros(n, np.uint8); lifted[idx[sel]] = h[sel]
                if not (lifted[:L * A] == x[lane, :L * A]).all():
                    bad = g; break
            if bad:
                break
        if not swap:
            f = [s / (3 * A * gens) for s in share]
            print('skin chain L = 5 on (2,2),(0,10): %d generations x 3 lanes, each step checked in the oracle: %s; coin shares %.4f %.4f (biases 0.4053 0.4341)'
                  % (gens, 'ALL EQUAL' if bad is None else 'DIFFERS at generation %d' % bad, f[0], f[1]), flush=True)
            ok &= bad is None and abs(f[0] - 1660 / 4096) < 0.01 and abs(f[1] - 1778 / 4096) < 0.01
        else:
            print('   negative control (one neighbour of a cell of layer 4 replaced): %s' % ('NOT DETECTED (bad)' if bad is None else 'fails at generation %d, as it must' % bad), flush=True)
            ok &= bad is not None
    print('VALIDATION', 'PASSED' if ok else 'FAILED')


def clone(H, K, D, L, M, age, burn, T, seed, thr, kappas):
    rng = np.random.default_rng(seed)
    A, n, nbr = slabgeom.build(H, K, D)
    nbrL = nbr[:L * A]
    ids = np.arange(A)
    ii, jj = (ids // 3) // D, (ids // 3) % D
    s = (jj - ii) % D                                   # axial coordinate of the face cells
    order = np.argsort(s, kind='stable'); per = A // D
    assert (np.bincount(s, minlength=D) == per).all()
    wall = np.flatnonzero(s < 3)
    band = np.flatnonzero(s >= D - BAND)

    def stp(x):
        coins(x, L, A, n, thr, rng)
        step_real(x, L, A, nbrL)
        x[:, wall] = 0

    def front(x):
        occ = x[:, order].reshape(x.shape[0], D, per).any(2)
        return np.where(occ.any(1), D - 1 - np.argmax(occ[:, ::-1], axis=1), 0).astype(float)

    x0 = np.zeros((M, n + 1), np.uint8)
    x0[:, :L * A] = rng.random((M, L * A)) < 0.35
    for _ in range(age):
        stp(x0)
    dens = x0[:, :A].mean()
    x0[:, band] = 0
    rs = [front(x0)]
    for _ in range(burn):
        stp(x0); rs.append(front(x0))
    rs = np.array(rs)
    half = burn // 2
    v = (rs[-1] - rs[half]).mean() / (burn - half)
    var = (rs[-1] - rs[half]).var() / (burn - half)
    print('skin chain L=%d on (%d,%d),(0,%d): M = %d, face density after %d generations %.4f; untilted front: speed %.4f units of s per generation, variance %.4f; front at %.1f'
          % (L, H, K, D, M, age, dens, v, var, rs[-1].mean()), flush=True)
    out = []
    for kappa in kappas:
        x = x0.copy(); r = rs[-1].copy(); lz = []; ess = []
        for t in range(T):
            stp(x); r2 = front(x)
            w = np.exp(-kappa * (r2 - r))
            lz.append(np.log(w.mean())); ess.append(w.sum() ** 2 / (w ** 2).sum())
            c = np.cumsum(w); idx = np.minimum(np.searchsorted(c, (rng.random() + np.arange(M)) / M * c[-1]), M - 1)
            x = x[idx]; r = r2[idx]
        lz = np.array(lz[20:])
        blocks = lz[:len(lz) // 20 * 20].reshape(-1, 20).mean(1)
        lam, err = lz.mean(), blocks.std(ddof=1) / np.sqrt(len(blocks))
        out.append((kappa, lam, err))
        flag = '   WALL OR END REACHED: invalid' if r.min() < 12 or r.max() > D - 4 else ''
        print('  kappa %.3f: Lambda = %+.5f +- %.5f   final front %.1f (min %.0f max %.0f)   mean effective sample %.0f%s'
              % (kappa, lam, err, r.mean(), r.min(), r.max(), np.mean(ess), flag), flush=True)
    for (k1, l1, e1), (k2, l2, e2) in zip(out[:-1], out[1:]):
        if l1 < 0 <= l2:
            ks = k1 - l1 * (k2 - k1) / (l2 - l1)
            print('  root: kappa* = %.4f +- %.4f per unit of s (%d face cells): %.4f +- %.4f per cell'
                  % (ks, max(e1, e2) / ((l2 - l1) / (k2 - k1)), per, ks / per, max(e1, e2) / ((l2 - l1) / (k2 - k1)) / per), flush=True)


def tail(H, K, D, L, M, age, T, seed, thr):
    """plain running: increments of the front over lags, their die-back tail, and the roots a lag would give"""
    from math import gcd
    rng = np.random.default_rng(seed)
    A, n, nbr = slabgeom.build(H, K, D)
    nbrL = nbr[:L * A]
    ids = np.arange(A); ii, jj = (ids // 3) // D, (ids // 3) % D
    g0 = gcd(H, K) if K else H
    NB = H * D // g0                                    # number of values of the axial coordinate
    s = ((H * jj - K * ii) // g0) % NB                  # the linear form that vanishes on the loop vector (H,K)
    order = np.argsort(s, kind='stable'); per = A // NB
    assert (np.bincount(s, minlength=NB) == per).all()
    D = NB
    wall = np.flatnonzero(s < 3); band = np.flatnonzero(s >= 45)
    x = np.zeros((M, n + 1), np.uint8); x[:, :L * A] = rng.random((M, L * A)) < 0.35
    R = []
    for t in range(age + T):
        if t == age:
            x[:, band] = 0
        coins(x, L, A, n, thr, rng); step_real(x, L, A, nbrL); x[:, wall] = 0
        if t >= age + 20:
            occ = x[:, order].reshape(M, D, per).any(2)
            R.append(np.where(occ.any(1), D - 1 - np.argmax(occ[:, ::-1], axis=1), 0))
    R = np.array(R, dtype=float)
    assert R.max() < D - 4, 'front reached the end: enlarge D'
    print('skin chain L=%d on (%d,%d),(0,%d): %d replicas x %d generations of a free front; speed %.4f, variance per generation %.4f (lag 20)'
          % (L, H, K, D, M, R.shape[0], (R[-1] - R[0]).mean() / (R.shape[0] - 1), (R[20:] - R[:-20]).var() / 20))
    d1 = (R[1:] - R[:-1]).ravel()
    print('COUNTS1 cells_per_unit %d n %d v %.5f var20 %.5f var1 %.5f retreats>=g(1..20): %s'
          % (per, len(d1), (R[-1] - R[0]).mean() / (R.shape[0] - 1), (R[20:] - R[:-20]).var() / 20, d1.var(),
             ' '.join(str(int((d1 <= -g).sum())) for g in range(1, 21))))
    ks = np.linspace(0.02, 6.0, 600)
    for lag in (1, 3, 6, 10, 20):
        d = np.concatenate([R[t0 + lag] - R[t0] for t0 in range(0, R.shape[0] - lag, lag)])
        vals, cnt = np.unique(d, return_counts=True)
        neg = [(int(v_), c_ / len(d)) for v_, c_ in zip(vals, cnt) if v_ <= -1]
        mm = np.array([np.log(np.mean(np.exp(-k * d))) for k in ks])
        sg = np.where((mm[:-1] < 0) & (mm[1:] >= 0))[0]
        root = ks[sg[0]] if len(sg) else float('nan')
        cum = [(g, (d <= -g).mean()) for g in range(1, 13) if (d <= -g).sum() >= 5]
        print('  lag %2d: %d increments, mean %.3f var %.3f; P(retreat >= g): %s; root of the sample moment %.3f'
              % (lag, len(d), d.mean(), d.var(), '  '.join('%d: %.2e' % c for c in cum), root))
        if len(cum) >= 4:
            gs = np.array([c[0] for c in cum[1:]]); ps = np.log([c[1] for c in cum[1:]])
            sl = np.polyfit(gs, ps, 1)[0]
            print('          tail rate of the retreats (fit g >= 2): %.3f per unit of s = %.4f per cell' % (-sl, -sl / per))


if __name__ == '__main__':
    if sys.argv[1] == 'validate':
        validate(int(sys.argv[2]) if len(sys.argv) > 2 else 1000)
    elif sys.argv[1] == 'tail':
        H, K, D, L, M, age, T, seed, t1, t2 = [int(v) for v in sys.argv[2:12]]
        tail(H, K, D, L, M, age, T, seed, (t1, t2))
    else:
        H, K, D, L, M, age, burn, T, seed, t1, t2 = [int(v) for v in sys.argv[2:13]]
        clone(H, K, D, L, M, age, burn, T, seed, (t1, t2), [float(v) for v in sys.argv[13:]])
