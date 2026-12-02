#!/usr/bin/env python3
"""The replays of fd.c (claims 2 and 3 of the review; the coins-alone test of claim 1).

  python3 research/audit/blastdeath/rep.py OUT.rep PD [XW=24]
      PD = the watched face's death rate per counted hull-generation (1 / tau) of the same chain.

Lines of OUT.rep: "R id ev variant k nelig censored j:count ..." (see the head of fd.c).
Deaths (ev D), per k:
  F   P_k = (copies of the dying hull's state at t - k, fresh coins, whose first empty generation is step k) / 512.
      L(k) = ln(mean over deaths of P_k / PD)  [the session's statistic];  errors: bootstrap over deaths (200 draws).
      near: the same with steps k - 2 .. k + 2;  ever: steps 1 .. k + XW, against a typical state's (k + XW) PD.
  c   every hull's own state at t - k, fresh coins: the law of a death at step j from a typical state (must be PD at every j).
  T1, T2, T4   the dying hull's layers of depth < 1, 2, 4 transplanted into the other hulls: L'(k), and the share L'/L.
  C   the other hulls' states driven by the dying hull's coins: deaths at exactly step k against c (fresh coins) and
      against nelig * PD: 1 + chi-square of the coins' law given a death.
Falls (ev A, B): F, C, c at exactly step k.
"""
import sys, math
import numpy as np

fn, PD = sys.argv[1], float(sys.argv[2])
XW = int(sys.argv[3]) if len(sys.argv) > 3 else 24
rng = np.random.default_rng(1)
data = {}       # (ev, var, k) -> list of (id, nelig, cens, {j: c})
for l in open(fn):
    w = l.split()
    if not w or w[0] != 'R' or len(w) < 7:
        continue
    try:
        h = {int(a.split(':')[0]): int(a.split(':')[1]) for a in w[7:]}
        data.setdefault((w[2], w[3], int(w[4])), []).append((int(w[1]), int(w[5]), int(w[6]), h))
    except ValueError:
        continue      # a line cut short at the end of a running file


def dense(rows, m):
    H = np.zeros((len(rows), m + 1)); ne = np.array([r[1] for r in rows], float)
    for a, r in enumerate(rows):
        for j, c in r[3].items():
            if j <= m:
                H[a, j] = c
    return H, ne


def boot(x, w=None, B=200):
    """mean of x (or sum x / sum w) and its bootstrap standard error over rows"""
    x = np.asarray(x, float); n = len(x)
    idx = rng.integers(0, n, (B, n))
    if w is None:
        return x.mean(), x[idx].mean(1).std()
    w = np.asarray(w, float)
    return x.sum() / w.sum(), (x[idx].sum(1) / w[idx].sum(1)).std()


print(f'{fn}: PD = {PD:.4e} (ln tau = {-math.log(PD):.3f})')
ks = sorted(k for (e, v, k) in data if e == 'D' and v == 'F')
LF = {}; QQ = {}
if ks:
    print(f'\nDEATHS, own state at t - k, fresh coins (512 copies each; {len(data[("D", "F", ks[0])])} deaths)')
    print('   k | mean P(dies at exactly k)   L(k)=ln(mean/PD) | median P  P=0 in | steps k-2..k+2: mean  ln(/5PD) | dies within k+%d: mean   ln(/typical) | earlier than k   later (to k+%d)' % (XW, XW))
    for k in ks:
        rows = data[('D', 'F', k)]
        H, ne = dense(rows, k + XW)
        P = H[:, k] / ne
        m, s = boot(P)
        near = H[:, max(1, k - 2):k + 3].sum(1) / ne; mn, sn = boot(near)
        ever = H[:, 1:].sum(1) / ne; me, se = boot(ever)
        early = H[:, 1:k].sum(1) / ne; late = H[:, k + 1:].sum(1) / ne
        LF[k] = (math.log(m / PD), s / m)
        QQ[k] = (np.median(ever), np.quantile(ever, 0.9), np.mean(ever >= 0.5), np.mean(ever >= 0.1), np.mean(ever >= 5 / 512))
        typ = 1 - math.exp(-(k + XW) * PD)
        print(f'  {k:2d} | {m:.5f} +- {s:.5f}   {math.log(m / PD):6.3f} +- {s / m:.3f} | {np.median(P):.4f}  {np.mean(P == 0):.3f} | '
              f'{mn:.5f}  {math.log(mn / (5 * PD)):6.3f} +- {sn / mn:.3f} | {me:.5f} +- {se:.5f}  {math.log(me / typ):6.3f} +- {se / me:.3f} | {early.mean():.5f}  {late.mean():.5f}')
if ks:
    print(f'\nDEATHS, the same copies: the law over deaths of q = P(dies within k + {XW} | state at t - k) (512 copies: resolution 0.002)')
    print('   k | median q   90th percentile | share of deaths with q >= 0.5   >= 0.1   >= 5/512 | typical state: (k + XW) PD')
    for k in ks:
        a = QQ[k]
        print(f'  {k:2d} | {a[0]:.4f}   {a[1]:.4f} | {a[2]:.3f}   {a[3]:.3f}   {a[4]:.3f} | {(k + XW) * PD:.4f}')
ck = sorted(k for (e, v, k) in data if e == 'D' and v == 'c')
if ck:
    print('\nDEATHS: a typical state (every counted hull at t - k), fresh coins: deaths per hull at step j, in units of PD (must be 1)')
    for k in ck:
        rows = data[('D', 'c', k)]
        H, ne = dense(rows, k)
        tot = H.sum(0) / ne.sum() / PD
        err = np.sqrt(np.maximum(H.sum(0), 1)) / ne.sum() / PD
        print(f'  k = {k}: ' + ' '.join(f'{j}:{tot[j]:.2f}' for j in range(1, k + 1)) + f'   (each +- {err[1:].mean():.2f}); all steps pooled {H[:, 1:].sum() / ne.sum() / k / PD:.3f} +- {math.sqrt(H[:, 1:].sum()) / ne.sum() / k / PD:.3f}')
    print('\nDEATHS: the dying hull\'s coins C(t-k..t-1) on the other hulls\' states (C) against fresh coins on the same states (c)')
    print('   k | deaths at exactly step k: C   c   expected nelig*PD | C/expected (bootstrap over deaths) | C/c | any step <= k: C  c')
    pool = [0, 0, 0.0]
    for k in ck:
        rC = data[('D', 'C', k)]; rc = data[('D', 'c', k)]
        HC, ne = dense(rC, k); Hc, ne2 = dense(rc, k)
        nC, nc, ex = HC[:, k].sum(), Hc[:, k].sum(), ne.sum() * PD
        r, s = boot(HC[:, k], ne * PD)
        if k >= 8:
            pool[0] += nC; pool[1] += nc; pool[2] += ex
        print(f'  {k:2d} | {int(nC)}  {int(nc)}  {ex:.1f} | {r:.3f} +- {s:.3f} | {nC / max(nc, 1):.3f} +- {nC / max(nc, 1) * math.sqrt(1 / max(nC, 1) + 1 / max(nc, 1)):.3f} | {int(HC[:, 1:].sum())}  {int(Hc[:, 1:].sum())}')
    if pool[2]:
        print(f'  pooled k >= 8: C/expected = {pool[0] / pool[2]:.3f} +- {math.sqrt(pool[0]) / pool[2]:.3f} (Poisson), C/c = {pool[0] / pool[1]:.3f} +- {pool[0] / pool[1] * math.sqrt(1 / pool[0] + 1 / pool[1]):.3f}, c/expected = {pool[1] / pool[2]:.3f}')
tk = sorted(k for (e, v, k) in data if e == 'D' and v == 'T1')
if tk:
    print('\nDEATHS: transplants into the other hulls (their own cells elsewhere), fresh coins: L\'(k) = ln(mean P(dies at exactly k) / PD), share = L\'/L(k)')
    for k in tk:
        out = []
        for v in ('T1', 'T2', 'T4'):
            rows = data[('D', v, k)]
            H, ne = dense(rows, k)
            ok = ne > 0
            m, s = boot(H[ok, k], ne[ok])
            if m > 0:
                L = math.log(m / PD)
                out.append(f'{v}: {m:.2e} L\' = {L:5.2f} +- {s / m:.2f} share {L / LF[k][0]:.2f}' if k in LF else f'{v}: L\' = {L:5.2f} +- {s / m:.2f}')
            else:
                out.append(f'{v}: none')
        print(f'  k = {k:2d} (L = {LF[k][0]:.2f}): ' + ' | '.join(out) if k in LF else f'  k = {k}: ' + ' | '.join(out))
for ev, nm in (('A', 'FALLS A (first passage to <= LF)'), ('B', 'FALLS B (one-generation drop)')):
    fk = sorted(k for (e, v, k) in data if e == ev and v == 'F')
    if not fk:
        continue
    print(f'\n{nm}: {len(data[(ev, "F", fk[0])])} falls replayed')
    print('   k | P(falls at exactly k | own state at t-k, fresh coins) | typical state (c) | other states: own coins / fresh coins at step k   (counts)')
    for k in fk:
        H, ne = dense(data[(ev, 'F', k)], k); m, s = boot(H[:, k] / ne)
        HC, n1 = dense(data[(ev, 'C', k)], k); Hc, n2 = dense(data[(ev, 'c', k)], k)
        ok = n1 > 0
        r, rs = boot(HC[ok, k], Hc[ok, k] + 1e-12)
        t, ts = boot(Hc[ok, k], n2[ok])
        print(f'  {k:2d} | {m:.4f} +- {s:.4f} | {t:.5f} +- {ts:.5f} | {r:.4f} +- {rs:.4f}   ({int(HC[:, k].sum())} / {int(Hc[:, k].sum())})')
