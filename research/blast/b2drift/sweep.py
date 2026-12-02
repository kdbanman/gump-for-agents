#!/usr/bin/env python3
"""Statistics of the boundary between the living and the empty phase of the surrogate [measured].

    python3 sweep.py tube H K D steps reps seed [burn]
        wrapped face (H,K),(0,D) read as a tube along b (H small, D long). Start: the unit cells with
        |b - D/2| < 6 at density 1/2, the rest empty. Records, per replica and generation, the largest and the smallest
        occupied b (r_t, l_t).  Prints: speed v (unit cells of length per generation, per front), D = d Var(r_t)/dt,
        the Gaussian root 2v/D, and the root kappa* of the exponential moment: psi(-kappa) = 0 where psi is read off
        the growth in the lag of ln E exp(-kappa (r_{t+lag} - r_t)).
    python3 sweep.py front Na Nb steps reps seed [burn]
        untwisted torus (Na,0),(0,Nb), strip of 12 columns in the middle; position of a front = sum over the Nb rows
        of the leading occupied column. Prints v and D per unit cell of front length, 2v/D, and 2v/(3D) per cell.
    python3 sweep.py clone H K D burn T M seed kappa1 kappa2 ...
        the exponent Lambda(kappa) = lim (1/t) ln E exp(-kappa (r_t - r_0)) of ONE front of the tube (H,K),(0,D), by
        cloning: M replicas, weights exp(-kappa * increment of r) each generation, systematic resampling;
        Lambda = mean of ln(mean weight) after 30 tilted generations (error from blocks of 20 generations).
        Cells with b < 2 or b >= D-2 are held dead (a wall); start: b in [2, D - 75) at density 1/2; `burn`
        untilted generations first. Its positive root kappa* is the price per unit of length at which
        exp(-kappa * length of the living phase) stops being a supermartingale (Cramer-Lundberg exponent).
Replicas that die or whose phase breaks are not removed, except dead ones (counted).
"""
import sys
import numpy as np
from kern import torus_graph, AT, ksum, step


def roots(pos, burn, label, lags=(1, 2, 5, 10, 20, 40)):
    """pos[t, sample]: front positions. For each lag L: root kappa_L > 0 of E exp(-kappa (pos[t+L] - pos[t])) = 1 over
    non-overlapping blocks (the martingale root if blocks of length L were independent; kappa* is the limit in L),
    with the effective sample size of the tilted mean at the root, and the tail of the increment."""
    ks = np.linspace(0.01, 4.0, 400)
    out = {}
    for L in lags:
        d = np.concatenate([pos[s + L] - pos[s] for s in range(burn, pos.shape[0] - L, L)])
        m = np.array([np.log(np.mean(np.exp(-k * d))) for k in ks])
        sg = np.where((m[:-1] < 0) & (m[1:] >= 0))[0]
        if len(sg):
            i = sg[0]; kst = ks[i] - m[i] * (ks[i + 1] - ks[i]) / (m[i + 1] - m[i])
            wgt = np.exp(-kst * d); ess = wgt.sum() ** 2 / (wgt ** 2).sum()
        else:
            kst, ess = float('nan'), 0
        out[L] = kst
        print('%s lag %2d: %8d increments, mean %.4f var %.4f min %.0f  P(<=0) %.5f  P(<=-3) %.6f  root %.4f (effective sample %.0f)'
              % (label, L, len(d), d.mean(), d.var(), d.min(), (d <= 0).mean(), (d <= -3).mean(), kst, ess))
    return out


def tube(H, K, D, steps, reps, seed, burn=40):
    rng = np.random.default_rng(seed)
    cells, nb = torus_graph(H, K, D)
    nbi = np.array(nb)
    bcoord = np.array([b for (o, a, b) in cells])
    x = np.zeros((reps, len(cells)), dtype=np.uint8)
    sel = np.abs(bcoord - D // 2) < 6
    x[:, sel] = rng.random((reps, sel.sum())) < 0.5
    order = np.argsort(bcoord, kind='stable')                    # cells grouped by b
    per = 3 * H
    R = np.zeros((steps + 1, reps), dtype=np.int32); Lf = np.zeros((steps + 1, reps), dtype=np.int32)
    alive = np.ones(reps, dtype=bool)
    for t in range(steps + 1):
        occ = x[:, order].reshape(reps, D, per).any(2)
        any_ = occ.any(1)
        alive &= any_
        R[t] = D - 1 - np.argmax(occ[:, ::-1], axis=1)
        Lf[t] = np.argmax(occ, axis=1)
        assert not (occ[alive][:, :4].any() or occ[alive][:, -4:].any()), 'front reached the wrap: enlarge D'
        if t < steps:
            x = (rng.random(x.shape) < AT[x, x[:, nbi].sum(2)]).astype(np.uint8)
    R = R[:, alive].astype(float); Lf = Lf[:, alive].astype(float)
    pos = np.concatenate([R, -Lf], axis=1)                       # two fronts per replica
    ts = np.arange(burn, steps + 1)
    v = np.polyfit(ts, pos[burn:].mean(1), 1)[0]
    inc = pos[burn:] - pos[burn]
    Dc = np.polyfit(ts[5:], inc[5:].var(1), 1)[0]
    print('tube (%d,%d),(0,%d), %d cells per unit of length: %d of %d replicas alive at the end; v = %.4f, D = %.4f, 2v/D = %.4f'
          % (H, K, D, per, alive.sum(), reps, v, Dc, 2 * v / Dc))
    roots(pos, burn, 'tube (%d,%d)' % (H, K))
    d1 = (pos[burn + 1:] - pos[burn:-1]).ravel()
    # (a) are the increments independent in time?  ln M_L(kappa) / L for moderate tilts
    for kappa in (0.2, 0.3, 0.4, 0.5):
        row = []
        for L in (1, 2, 5, 10):
            d = np.concatenate([pos[s_ + L] - pos[s_] for s_ in range(burn, pos.shape[0] - L, L)])
            wgt = np.exp(-kappa * d)
            row.append('L=%d: %+.5f (ess %.0f)' % (L, np.log(wgt.mean()) / L, wgt.sum() ** 2 / (wgt ** 2).sum()))
        print('   ln E exp(-%.1f increment)/L   ' % kappa + '   '.join(row))
    # (b) lag-1 root with the geometric tail of the die-backs continued beyond the sample
    vals0, cnt0 = np.unique(d1, return_counts=True)
    pr = dict(zip(vals0.astype(int), cnt0 / len(d1)))
    gs = [g for g in range(4, 11) if -g in pr]
    if len(gs) >= 4:
        slope, icpt = np.polyfit(gs, [np.log(pr[-g]) for g in gs], 1)
        rho0, c0 = np.exp(slope), np.exp(icpt)
        def m1(k):
            body = sum(p * np.exp(-k * v_) for v_, p in pr.items() if v_ >= -10)
            q_ = rho0 * np.exp(k)
            return body + (c0 * q_ ** 11 / (1 - q_) if q_ < 1 else np.inf)
        ks = np.linspace(0.01, -np.log(rho0) - 1e-3, 2000)
        mm = np.array([m1(k) for k in ks])
        i = np.where((mm[:-1] < 1) & (mm[1:] >= 1))[0]
        print('   die-back tail P(-g) = %.4f * %.4f^g (fit g = 4..10): tail rate theta = %.4f; lag-1 root with the tail continued: %.4f'
              % (c0, rho0, -np.log(rho0), ks[i[0]] if len(i) else float('nan')))
    vals, cnt = np.unique(d1, return_counts=True)
    print('   one-generation increments of a front: ' + '  '.join('%d: %.2e' % (v_, c_ / len(d1)) for v_, c_ in zip(vals, cnt)))


def front(Na, Nb, steps, reps, seed, burn=40):
    rng = np.random.default_rng(seed)
    x = np.zeros((reps, Na, Nb, 3), dtype=np.uint8)
    lo, hi = Na // 2 - 6, Na // 2 + 6
    x[:, lo:hi] = rng.random((reps, hi - lo, Nb, 3)) < 0.5
    R = np.zeros((steps + 1, reps)); Lf = np.zeros((steps + 1, reps))
    alive = np.ones(reps, dtype=bool)
    for t in range(steps + 1):
        occ = x.any(3)                                           # reps, Na, Nb
        alive &= occ.reshape(reps, -1).any(1)
        rowalive = occ.any(1)                                    # reps, Nb
        alive &= rowalive.all(1)                                 # every row carries the strip
        R[t] = (Na - 1 - np.argmax(occ[:, ::-1], axis=1)).sum(1)
        Lf[t] = np.argmax(occ, axis=1).sum(1)
        assert not (occ[alive][:, :3].any() or occ[alive][:, -3:].any()), 'front reached the wrap: enlarge Na'
        if t < steps:
            x = step(x, rng)
    R = R[:, alive]; Lf = Lf[:, alive]
    pos = np.concatenate([R, -Lf], axis=1)
    ts = np.arange(burn, steps + 1)
    v = np.polyfit(ts, pos[burn:].mean(1), 1)[0] / Nb
    inc = pos[burn:] - pos[burn]
    Dc = np.polyfit(ts[5:], inc[5:].var(1), 1)[0] / Nb
    print('front of %d unit cells on (%d,0),(0,%d): %d of %d replicas kept; v = %.4f, D = %.4f per unit cell of front, '
          '2v/D = %.4f per unit cell of area, 2v/(3D) = %.4f per cell' % (Nb, Na, Nb, alive.sum(), reps, v, Dc, 2 * v / Dc, 2 * v / (3 * Dc)))
    if Nb <= 4:
        roots(pos, burn, 'front Nb=%d (kappa per unit cell of area)' % Nb)


def clone(H, K, D, burn, T, M, seed, kappas):
    rng = np.random.default_rng(seed)
    cells, nb = torus_graph(H, K, D)
    nbi = np.array(nb)
    bcoord = np.array([b for (o, a, b) in cells])
    wall = (bcoord < 2) | (bcoord >= D - 2)
    order = np.argsort(bcoord, kind='stable'); per = 3 * H

    def stp(x):
        y = (rng.random(x.shape) < AT[x, x[:, nbi].sum(2)]).astype(np.uint8)
        y[:, wall] = 0
        return y

    def front_pos(x):
        occ = x[:, order].reshape(x.shape[0], D, per).any(2)
        return np.where(occ.any(1), D - 1 - np.argmax(occ[:, ::-1], axis=1), 2).astype(float)

    x0 = np.zeros((M, len(cells)), dtype=np.uint8)
    sel = (bcoord >= 2) & (bcoord < D - 75)
    x0[:, sel] = rng.random((M, sel.sum())) < 0.5
    for _ in range(burn):
        x0 = stp(x0)
    r0 = front_pos(x0)
    print('clone: tube (%d,%d),(0,%d), M = %d, burn %d, T = %d; front after burn at %.1f +- %.1f' % (H, K, D, M, burn, T, r0.mean(), r0.std()))
    out = []
    for kappa in kappas:
        x = x0.copy(); r = r0.copy(); lz = []; ess = []
        for t in range(T):
            x = stp(x); r2 = front_pos(x)
            w = np.exp(-kappa * (r2 - r))
            lz.append(np.log(w.mean())); ess.append(w.sum() ** 2 / (w ** 2).sum())
            c = np.cumsum(w); idx = np.searchsorted(c, (rng.random() + np.arange(M)) / M * c[-1])
            idx = np.minimum(idx, M - 1)
            x = x[idx]; r = r2[idx]
        lz = np.array(lz[30:])
        blocks = lz[:len(lz) // 20 * 20].reshape(-1, 20).mean(1)
        lam, err = lz.mean(), blocks.std(ddof=1) / np.sqrt(len(blocks))
        out.append((kappa, lam, err))
        print('  kappa %.3f: Lambda = %+.5f +- %.5f   final front %.1f (min %.0f max %.0f)   mean effective sample per step %.0f%s'
              % (kappa, lam, err, r.mean(), r.min(), r.max(), np.mean(ess), '   WALL REACHED: invalid' if r.min() < 12 or r.max() > D - 6 else ''), flush=True)
    for (k1, l1, e1), (k2, l2, e2) in zip(out[:-1], out[1:]):
        if l1 < 0 <= l2:
            ks = k1 - l1 * (k2 - k1) / (l2 - l1)
            print('  root: kappa* = %.4f +- %.4f per unit of length (%d cells): %.4f per cell'
                  % (ks, max(e1, e2) / ((l2 - l1) / (k2 - k1)), per, ks / per))


if __name__ == '__main__':
    if sys.argv[1] == 'clone':
        H, K, D, burn, T, M, seed = [int(v) for v in sys.argv[2:9]]
        clone(H, K, D, burn, T, M, seed, [float(v) for v in sys.argv[9:]])
        sys.exit()
    a = [int(v) for v in sys.argv[2:]]
    if sys.argv[1] == 'tube':
        tube(*a)
    else:
        front(*a)
