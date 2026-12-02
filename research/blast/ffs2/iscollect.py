#!/usr/bin/env python3
"""ffs2: pool the replications of `rs R is ...` (ISREP lines).

  python3 research/blast/ffs2/iscollect.py FILE [FILE ...]

ln tau = -ln(mean nu_i) with se from the scatter of the replications (each replication: its own generator state,
fresh soups, its own main lanes and starting states). Efficiency: (relative variance of one replication) x (its
CPU seconds), against brute force's 1/(deaths per CPU second) from the main lanes of the same runs."""
import sys, math
for f in sys.argv[1:]:
    nu = []; secs = []; dQ = dP = 0; md = 0; mx = 0; me = 0; fr = []; hdr = ""
    for l in open(f):
        t = l.split()
        if t and t[0] == "ISSETUP": hdr = " ".join(t[t.index("window"):t.index("classes")])
        if t and t[0] == "TILT": hdr += " tilt " + (" ".join(t[1:]) or "none")
        if t and t[0] == "SELSETUP": hdr = " ".join(t[t.index("K"):])
        if t and t[0] in ("ISREP", "SELREP"):
            d = {t[i]: float(t[i + 1]) for i in range(2, len(t) - 1, 2)}
            nu.append(d["nu"]); secs.append(d["secs"]); md += d["main_deaths"]; me += d["main_expo"]
            dQ += d.get("deathsQ", d.get("scored", 0)); dP += d.get("deathsP", 0)
            mx = max(mx, d["maxshare"]); fr.append(d.get("falls_rate", 0.0))
    n = len(nu)
    if n < 2: print(f, "fewer than 2 replications"); continue
    m = sum(nu) / n; sd = math.sqrt(sum((x - m) ** 2 for x in nu) / (n - 1)); se = sd / math.sqrt(n)
    fm = sum(fr) / n; fsd = math.sqrt(sum((x - fm) ** 2 for x in fr) / (n - 1))
    cpu = sum(secs) / n
    eff = (sd / m) ** 2 * cpu          # relative variance x seconds, one replication
    # brute force with the same CPU: relative variance = 1/deaths; deaths per second from a pure brute run must be
    # supplied separately; here: the IS run's own main lanes (which cost a fraction of the CPU) give a lower bound
    print(f"{f}: {hdr}\n  lntau {-math.log(m):.4f} +- {se / m:.4f} (n {n}; sd of one replication {sd / m:.3f}); fall rate {fm:.4e} +- {fsd / math.sqrt(n):.1e}; "
          f"scored deaths Q {dQ:.0f} P {dP:.0f}; largest single-copy share of a replication's score {mx:.3f}; cpu/replication {cpu:.1f} s; "
          f"relvar x s {eff:.3g}; main lanes: {md:.0f} deaths, lntau {math.log(me / md) if md else float('nan'):.3f}")
