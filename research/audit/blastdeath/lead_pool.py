#!/usr/bin/env python3
"""Pools the lead's own runs of lead_chain.py (outputs in lead_out/) and sets them beside the reviewer's figures.
  python3 research/audit/blastdeath/lead_pool.py
"""
import glob, math, os, re
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lead_out")


def head(f):
    L = open(f).read().splitlines()
    m = re.search(r"counted (\d+) deaths (\d+)", L[0])
    e, d = int(m.group(1)), int(m.group(2))
    old = []
    for l in L[1:3]:
        m = re.search(r"older than 30000 generations at the end: \d+ \[(.*)\]", l)
        if m and m.group(1).strip():
            old = [int(v) for v in m.group(1).split(",")]
    return e - sum(a - 200 for a in old), d, len(old), L


def lt(files):
    E = Dd = O = 0
    for f in files:
        e, d, o, _ = head(f); E += e; Dd += d; O += o
    return math.log(E / Dd), 1 / math.sqrt(Dd), Dd, O


rows = [("gump's biases (27-cell core)", sorted(glob.glob(D + "/gump_*.txt") + glob.glob(D + "/coins_gump_*.txt")), "9.8223 +- 0.0005"),
        ("biases + 0.10", glob.glob(D + "/coins_shift010_*.txt"), "9.8342 +- 0.0014"),
        ("biases - 0.10", glob.glob(D + "/coins_shift-010_*.txt"), "9.8067 +- 0.0014"),
        ("dead 27-cell core (seeds 31, 32; hulls that never die removed)", sorted(glob.glob(D + "/dead_3*.txt")), "9.7000 +- 0.0024"),
        ("six-cell core held alive", glob.glob(D + "/six_alive_*.txt"), "9.7258 +- 0.0024"),
        ("six-cell core held dead", glob.glob(D + "/six_dead_*.txt"), "9.8256 +- 0.0026")]
val = {}
print("ln tau of the watched face, 45 cells: the lead's own code against the reviewer's fd.c")
for name, files, theirs in rows:
    v, e, d, o = lt(files); val[name] = (v, e)
    print(f"  {name:62s} {v:.4f} +- {e:.4f}  ({d} deaths, {len(files)} runs, {o} immortal hulls removed)   reviewer {theirs}")
g = val[rows[0][0]]
for i, th in ((3, "-0.122 +- 0.002"), (4, "-0.097 +- 0.004")):
    v = val[rows[i][0]]
    print(f"  {rows[i][0]} minus gump's: {v[0] - g[0]:+.4f} +- {math.hypot(v[1], g[1]):.4f}   reviewer {th}")
up, dn = val[rows[1][0]], val[rows[2][0]]
print(f"  slope d ln tau / d bias from the two shifted runs: {(up[0] - dn[0]) / 0.2:+.3f} +- {math.hypot(up[1], dn[1]) / 0.2:.3f}   reviewer +0.134 +- 0.009")

print("\nmean coin minus bias, units of 1e-4, the nine coins of depth 4 (runs at gump's biases pooled)")
ref = {"death": {2: "+6.2 +- 0.8", 3: "-21.1 +- 0.8", 4: "+12.8 +- 0.8", 5: "-1.4 +- 0.8"},
       "fallB": {2: "-5.7 +- 0.3", 3: "+36.7 +- 0.3", 4: "-36.4 +- 0.3", 5: "+5.9 +- 0.3"}, "control": {}}
for kind in ("death", "fallB", "control"):
    n = 0; c = [0] * 7; p = None
    for f in sorted(glob.glob(D + "/coins_gump_*.txt")):
        L = head(f)[3]
        i = next(j for j, l in enumerate(L) if l.startswith(f"coins before {kind}:"))
        m = int(L[i].split()[-1]); n += m
        l4 = L[i + 1]; p = float(re.search(r"bias ([0-9.]+)", l4).group(1))
        for k in range(1, 7):
            c[k] += int(re.search(rf"lag{k} \S+ \(\S+\) c=(\d+)", l4).group(1))
    out = []
    for k in range(1, 7):
        dev = c[k] / (9 * n) - p; se = math.sqrt(p * (1 - p) / (9 * n))
        out.append(f"lag {k}: {1e4 * dev:+.1f} +- {1e4 * se:.1f}" + (f" [reviewer {ref[kind][k]}]" if k in ref[kind] else ""))
    print(f"  before a {kind} ({n} events): " + "; ".join(out))
