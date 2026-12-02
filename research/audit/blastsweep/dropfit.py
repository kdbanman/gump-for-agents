#!/usr/bin/env python3
"""dropfit.py FILE CPU: pool the DROP lines of `sw drop` by M; P_die(M) = dead / trials (binomial error), the share
already empty at the cut (generation 0), the local slope of -ln P_die per cell between M-1 and M, and the weighted
least-squares slope over M = M1..M2 (argv 3, 4; default 4..10)."""
import sys, math
import numpy as np
fn, cpu = sys.argv[1], int(sys.argv[2])
M1 = int(sys.argv[3]) if len(sys.argv) > 3 else 4; M2 = int(sys.argv[4]) if len(sys.argv) > 4 else 10
acc = {}
for ln in open(fn):
    if not ln.startswith("DROP"): continue
    t = ln.split(); kv = {t[i]: t[i + 1] for i in range(1, 26, 2)}
    M = int(kv["M"]); td = [float(v) for v in ln.split("tdead:")[1].split()]
    a = acc.setdefault(M, [0.0, 0.0, 0.0, 0.0, np.zeros(len(td))])
    a[0] += float(kv["trials"]); a[1] += float(kv["dead"]); a[2] += float(kv["alive_small"]); a[3] += td[0]; a[4] += np.array(td)
print("  M cells      trials     dead  undecided   ln P_die   +-     empty at the cut   median t of death   local slope/cell (M-1..M)")
prev = None; xs = []; ys = []; ws = []
for M in sorted(acc):
    n, d, sm, d0, td = acc[M]
    if d == 0:
        print(f"  {M:2d} {M * cpu:4d} {int(n):12d} {0:8d}"); continue
    y = math.log(d / n); e = 1 / math.sqrt(d)
    med = int(np.searchsorted(np.cumsum(td), d / 2))
    ls = ""
    if prev: ls = f"{(prev[0] - y) / cpu:.4f} +- {math.hypot(prev[1], e) / cpu:.4f}"
    print(f"  {M:2d} {M * cpu:4d} {int(n):12d} {int(d):8d} {int(sm):6d}   {y:9.4f} {e:.4f}   {int(d0):8d}   {med:6d}            {ls}")
    prev = (y, e)
    if M1 <= M <= M2: xs.append(M); ys.append(y); ws.append(d)
if len(xs) >= 2:
    xs, ys, ws = map(np.array, (xs, ys, ws))
    A = np.vstack([np.ones_like(xs), xs]).T.astype(float)
    cov = np.linalg.inv(A.T @ (A * ws[:, None])); b = cov @ (A.T @ (ws * ys))
    chi2 = float((ws * (ys - A @ b) ** 2).sum())
    print(f"  weighted slope of -ln P_die over M = {xs[0]}..{xs[-1]} ({xs[0] * cpu}-{xs[-1] * cpu} cells): {-b[1] / cpu:.4f} +- {math.sqrt(cov[1, 1]) / cpu:.4f} per cell (chi2 {chi2:.1f} on {len(xs) - 2})")
