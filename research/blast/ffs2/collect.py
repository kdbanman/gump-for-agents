#!/usr/bin/env python3
"""ffs2: pool the replications of `rs R run ...` output files.

  python3 research/blast/ffs2/collect.py FILE [FILE ...]

Each REP line is one independent replication (own generator state, fresh soups): nu_i = score_i / exposure_i.
Prints ln tau = -ln(mean nu) with the standard error from the scatter of the replications (delta method:
se(mean nu) / mean nu), the same with exposure-weighted pooling, the brute-force value from the main lanes alone
(deaths_main / exposure, error 1/sqrt(deaths)) when there are any, and the cost."""
import sys, math
nu = []; ex = []; sc = []; dm = 0; dw = 0; secs = 0; lg = 0
for f in sys.argv[1:]:
    for l in open(f):
        t = l.split()
        if t and t[0] == "REP":
            d = {t[i]: float(t[i + 1]) for i in range(2, len(t) - 1, 2)}
            ex.append(d["expo"]); sc.append(d["score"]); nu.append(d["score"] / d["expo"])
            dm += d["deaths_main"]; dw += d["deaths_work"]; secs += d["secs"]; lg += d["worker_lanegens"]
n = len(nu)
if n == 0: sys.exit("no REP lines")
m = sum(nu) / n
pooled = sum(sc) / sum(ex)
if n > 1:
    se = math.sqrt(sum((x - m) ** 2 for x in nu) / (n - 1) / n)
    out = f"lntau {-math.log(m):.4f} +- {se / m:.4f} (n = {n} replications; pooled {-math.log(pooled):.4f})"
    # scatter of single replications in ln, and the largest share of the sum from one replication
    out += f"; sd of one replication {math.sqrt(sum((x - m) ** 2 for x in nu) / (n - 1)) / m:.3f}; largest share {max(nu) / sum(nu):.3f}"
else:
    out = f"lntau {-math.log(m):.4f} (one replication, no error)"
print(out)
if dm > 0:
    print(f"brute (main lanes only): lntau {math.log(sum(ex) / dm):.4f} +- {1 / math.sqrt(dm):.4f} ({dm:.0f} deaths)")
print(f"exposure {sum(ex):.4g} lane-generations, deaths scored main {dm:.0f} retrials {dw:.0f}, retrial lane-generations {lg:.4g}, cpu {secs:.0f} s")
