#!/usr/bin/env python3
"""fit.py: ruin curve and its slope from the HIST lines of `an`.

    python3 fit.py CPU X1 X2 [LABEL] < hist-lines

CPU = face cells a unit of s.  Prints ln psi(x) = ln P(depth >= x) with its jackknife error, the local slope per cell
over x-1..x+1, and three slopes of -ln psi over x = X1..X2 per cell: W (least squares weighted by the counts, the
reviewed session's estimator), U (unweighted least squares), C (chord between X1 and X2); each with a delete-one
jackknife error over NJ groups (the (file, lane mod 16) rows dealt round-robin into at most 32 groups; lanes are
independent), and the scatter of the W slope file by file.
"""
import sys
import numpy as np

cpu = int(sys.argv[1]); X1 = int(sys.argv[2]); X2 = int(sys.argv[3]); label = sys.argv[4] if len(sys.argv) > 4 else ""
rows = []; files = []
for ln in sys.stdin:
    if not ln.startswith("HIST"): continue
    t = ln.split()
    files.append(t[1]); rows.append([float(v) for v in t[3:]])
if not rows:
    print(label, "no data"); sys.exit(0)
R = np.array(rows)                      # nstart ncens nskip c_0..c_40
nst, ncen, nskip, C = R[:, 0], R[:, 1], R[:, 2], R[:, 3:]
tail = C[:, ::-1].cumsum(1)[:, ::-1]    # tail[g, x] = starts with depth >= x
NJ = min(32, len(R))
gidx = np.arange(len(R)) % NJ
Tg = np.array([tail[gidx == g].sum(0) for g in range(NJ)]); Ng = np.array([nst[gidx == g].sum() for g in range(NJ)])
T = Tg.sum(0); N = Ng.sum()

def lnpsi(t, n):
    with np.errstate(divide="ignore"):
        return np.log(np.maximum(t, 1e-300) / n)
def slopes(t, n):
    y = lnpsi(t, n); xs = np.arange(X1, X2 + 1)
    if (t[xs] < 1).any(): return np.array([np.nan] * 3)
    yy = y[xs]; w = t[xs]
    A = np.vstack([np.ones_like(xs), xs]).T.astype(float)
    bw = np.linalg.solve(A.T @ (A * w[:, None]), A.T @ (w * yy))
    bu = np.linalg.lstsq(A, yy, rcond=None)[0]
    return np.array([-bw[1], -bu[1], (yy[0] - yy[-1]) / (X2 - X1)]) / cpu
def jack(fn):
    full = fn(T, N)
    jk = np.array([fn(T - Tg[g], N - Ng[g]) for g in range(NJ)])
    err = np.sqrt((NJ - 1) / NJ * ((jk - jk.mean(0)) ** 2).sum(0))
    return full, err

print(f"== {label}: {len(set(files))} files, {int(N)} starts, censored {int(ncen.sum())}, lanes skipped {int(nskip.sum())}, jackknife over {NJ} groups")
y, ye = jack(lambda t, n: lnpsi(t, n))
xmax = max(x for x in range(41) if T[x] >= 1)
loc, loce = jack(lambda t, n: np.array([np.nan] + [(lnpsi(t, n)[x - 1] - lnpsi(t, n)[x + 1]) / 2 / cpu for x in range(1, 40)] + [np.nan]))
print("  x cells   ln psi   +-      events   local slope/cell (x-1..x+1)")
for x in range(1, min(xmax, 16) + 1):
    ls = f"{loc[x]:.4f} +- {loce[x]:.4f}" if x < xmax and T[x + 1] >= 1 else ""
    print(f"  {x:2d} {x * cpu:4d} {y[x]:9.4f} {ye[x]:.4f} {int(T[x]):10d}   {ls}")
s, se = jack(slopes)
print(f"  slope of -ln psi per cell over x = {X1}..{X2} ({X1 * cpu}-{X2 * cpu} cells): W {s[0]:.4f} +- {se[0]:.4f}   U {s[1]:.4f} +- {se[1]:.4f}   C {s[2]:.4f} +- {se[2]:.4f}")
fl = sorted(set(files))
if len(fl) > 2:
    fa = np.array(files)
    v = np.array([slopes(tail[fa == f].sum(0), nst[fa == f].sum())[0] for f in fl])
    v = v[np.isfinite(v)]
    if len(v) > 2:
        print(f"  W slope file by file: mean {v.mean():.4f}, sd {v.std(ddof=1):.4f}, error of the mean {v.std(ddof=1) / np.sqrt(len(v)):.4f} ({len(v)} files)")
