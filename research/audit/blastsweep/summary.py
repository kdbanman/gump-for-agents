#!/usr/bin/env python3
"""summary.py CPU LABEL::GLOB[,GLOB] ...: one line a protocol from HIST files (results/hist/...): starts, ln psi at some depths,
and count-weighted slopes of -ln psi per cell over several windows of x (units), each with a delete-one jackknife
error over 32 groups of lanes.  Windows: env WIN="3-8 5-9 6-10 8-12" (units of s)."""
import sys, os, glob
import numpy as np
cpu = int(sys.argv[1])
wins = [tuple(map(int, w.split("-"))) for w in os.environ.get("WIN", "3-8 5-9 6-10 8-12").split()]
X0 = [int(v) for v in os.environ.get("XS", "3 8").split()]
print(f"{'protocol':34s} {'starts':>9s} " + " ".join(f"lnpsi({x})".rjust(9) for x in X0) + "  " +
      "  ".join(f"W {a * cpu}-{b * cpu} cells".ljust(17) for a, b in wins))
for arg in sys.argv[2:]:
    label, pat = arg.split("::", 1)
    rows = []
    for fn in sorted(f for q in pat.split(",") for f in glob.glob(q)):
        for ln in open(fn):
            if ln.startswith("HIST"):
                t = ln.split()
                if len(t) == 47: rows.append([float(v) for v in t[3:]])
    if not rows:
        print(f"{label:34s} no data"); continue
    R = np.array(rows); nst = R[:, 0]; tail = R[:, 3:][:, ::-1].cumsum(1)[:, ::-1]
    NJ = min(32, len(R)); g = np.arange(len(R)) % NJ
    Tg = np.array([tail[g == k].sum(0) for k in range(NJ)]); Ng = np.array([nst[g == k].sum() for k in range(NJ)])
    T = Tg.sum(0); N = Ng.sum()
    def ws(t, n, a, b):
        xs = np.arange(a, b + 1)
        if (t[xs] < 1).any(): return np.nan
        y = np.log(t[xs] / n); w = t[xs]; A = np.vstack([np.ones_like(xs), xs]).T.astype(float)
        return -np.linalg.solve(A.T @ (A * w[:, None]), A.T @ (w * y))[1] / cpu
    out = []
    for a, b in wins:
        s = ws(T, N, a, b); jk = np.array([ws(T - Tg[k], N - Ng[k], a, b) for k in range(NJ)])
        e = np.sqrt((NJ - 1) / NJ * ((jk - jk.mean()) ** 2).sum())
        out.append(f"{s:.4f} +- {e:.4f}")
    lp = " ".join((f"{np.log(T[x] / N):9.4f}" if T[x] > 0 else "        -") for x in X0)
    print(f"{label:34s} {N:9.3g} {lp}  " + "  ".join(o.ljust(17) for o in out))
