#!/usr/bin/env python3
"""ref-four: "in step" from gump's own joint statistics (rf RF_JT=1 rows).

  python3 research/blast/ref-four/delta.py ROW [ROW ...]

For every link instance (reader c at depth a <= 5 under the watched face, neighbour q in the core), from the counts of
(x_c, S, x_q) over exposure lane-generations of gump (S = live cells among c's 11 other neighbours):
  δ(c ← q) = Σ P(x,S) [ρ_q − P(x_q = 1 | x,S)] [f(x,S+1) − f(x,S)]     (= −Cov(x_q, f(x_c,S+1) − f(x_c,S)), exactly)
the one-step change of c's chance to be alive if q alone were an independent coin of its own density; split into
its birth (x = 0, S = 3), survival (x = 1, S = 2) and crowding (S = 5) parts; with Corr(x_q, S) and Corr(x_q, x_c).
Instances are grouped by (reader depth, read depth, link kind: far = two layers, edge = one layer or in-layer
perpendicular, corner = in-layer coplanar); the mean over instances is printed, and with two rows, the half
difference of the two rows' group means as an error.
"""
import sys
from collections import defaultdict
import numpy as np


def f(x, n):
    return 1 if (n in (4, 5) or (x == 1 and n == 3)) else 0


def instances(path):
    out = []
    for line in open(path):
        if not line.startswith("JT "):
            continue
        p = line.split()
        r, q = tuple(map(int, p[1:4])), tuple(map(int, p[4:7]))
        dr, dq, rcore, j = int(p[7]), int(p[8]), int(p[9]), int(p[10])
        N = np.array(list(map(float, p[11:])), float).reshape(2, 12, 2)
        out.append((r, q, dr, dq, rcore, j, N))
    return out


def stats(N):
    tot = N.sum()
    rho = N[:, :, 1].sum() / tot
    d = {"birth": 0.0, "surv": 0.0, "crowd": 0.0}
    for x in (0, 1):
        for s in range(12):
            n = N[x, s].sum()
            if n == 0:
                continue
            pxs = n / tot
            pq = N[x, s, 1] / n
            g = (f(x, s + 1) if s + 1 <= 11 else 0) - f(x, s)
            if g == 0:
                continue
            term = pxs * (rho - pq) * g
            key = "birth" if (x == 0 and s == 3) else "surv" if (x == 1 and s == 2) else "crowd"
            d[key] += term
    S = np.arange(12)
    pS = N.sum(axis=(0, 2)) / tot
    ES = (pS * S).sum()
    EqS = (N[:, :, 1].sum(axis=0) / tot * S).sum()
    VS = (pS * S * S).sum() - ES ** 2
    corr_qS = (EqS - rho * ES) / np.sqrt(VS * rho * (1 - rho))
    px = N[1].sum() / tot
    pxq = N[1, :, 1].sum() / tot
    corr_qx = (pxq - px * rho) / np.sqrt(px * (1 - px) * rho * (1 - rho))
    return sum(d.values()), d, corr_qS, corr_qx, rho


def kind(dr, dq, j):
    if abs(dq - dr) == 2:
        return "far"
    if dq == dr and j < 4:
        return "corner"
    return "edge"


def groups(path, core_readers_only=False):
    g = defaultdict(list)
    for r, q, dr, dq, rcore, j, N in instances(path):
        if core_readers_only and dr > 0 and not rcore:
            continue
        g[(dr, dq, kind(dr, dq, j))].append(stats(N))
    return g


def main():
    paths = sys.argv[1:]
    gs = [groups(p) for p in paths]
    keys = sorted(set().union(*[set(g) for g in gs]), key=lambda k: (k[0], k[1] - k[0], k[2]))
    print("reader depth <- read depth (kind) [instances]: δ (birth, survival, crowding parts); Corr(x_q,S); Corr(x_q,x_c); ρ_q")
    for k in keys:
        vals = [g[k] for g in gs if k in g]
        means = []
        for v in vals:
            means.append((np.mean([s[0] for s in v]), np.mean([s[1]["birth"] for s in v]), np.mean([s[1]["surv"] for s in v]),
                          np.mean([s[1]["crowd"] for s in v]), np.mean([s[2] for s in v]), np.mean([s[3] for s in v]), np.mean([s[4] for s in v])))
        m = np.mean(means, axis=0)
        err = abs(means[0][0] - means[1][0]) / 2 if len(means) > 1 else float("nan")
        n = len(vals[0])
        print(f"{k[0]} <- {k[1]} ({k[2]:6s}) [{n:3d}]: δ {m[0]:+.5f} ± {err:.5f} ({m[1]:+.5f}, {m[2]:+.5f}, {m[3]:+.5f}); "
              f"Corr(q,S) {m[4]:+.4f}; Corr(q,c) {m[5]:+.4f}; ρ_q {m[6]:.4f}")


if __name__ == "__main__":
    main()
