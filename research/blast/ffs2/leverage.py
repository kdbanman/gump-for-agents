#!/usr/bin/env python3
"""ffs2: the coin law's leverage (README A7).

  python3 research/blast/ffs2/leverage.py run FILE ...      brute lifetimes (`rs R run ... "*:b" -` outputs)
  python3 research/blast/ffs2/leverage.py fate FILE ...     q(L) of plain copies (0-31) and tilted copies (32-63)

run: ln tau = ln(exposure / watched deaths) +- 1/sqrt(deaths), from the REP line; the bias is read from the BIAS line.
fate: FATE lines of `RS_FATETILT=... rs R falls ...`; for each L, passages with now <= L < min; q = mean over
passages of (watched deaths among the 32 copies) / 32, +- se over passages; the difference hi - lo is paired."""
import sys, math


def ms(xs):
    n = len(xs); m = sum(xs) / n
    return m, (math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1) / n) if n > 1 else float("nan")), n


mode = sys.argv[1]
for f in sys.argv[2:]:
    if mode == "run":
        bias = "?"; rep = None
        for l in open(f):
            t = l.split()
            if t and t[0] == "BIAS": bias = " ".join(sorted(set(x.split(":")[1] for x in t[1:] if not x.startswith(("0:", "1:", "2:")))))
            if t and t[0] == "SETUP": R = int(t[2])
            if t and t[0] == "REP": rep = {t[i]: float(t[i + 1]) for i in range(2, len(t) - 1, 2)}
        if rep is None: print(f, "unfinished"); continue
        d = rep["deaths_main"]; e = rep["expo"]; a = rep["any_main"]
        lt = f"{math.log(e / d):.3f} +- {1 / math.sqrt(d):.3f}" if d > 0 else f"> {math.log(e / 3):.2f} (no death; 95% bound)"
        print(f"{f}: R {R} coin bias(es) {bias}: ln tau {lt} ({d:.0f} watched deaths, {a:.0f} life ends, exposure {e:.3g})")
    else:
        ev = []; tilt = ""
        for l in open(f):
            t = l.split()
            if t and t[0] == "FATETILT": tilt = " ".join(t[1:])
            if t and t[0] == "FATE" and "watchedHI" in t:
                d = {t[i]: int(t[i + 1]) for i in range(2, len(t) - 1, 2)}
                ev.append(d)
        print(f"{f}: tilt {tilt}: {len(ev)} passages")
        for L in (2, 4, 6, 8, 10):
            e = [d for d in ev if d["now"] <= L < d["min"]]
            if len(e) < 2: continue
            lo = ms([(d["watched"] - d["watchedHI"]) / 32 for d in e]); hi = ms([d["watchedHI"] / 32 for d in e])
            df = ms([(d["watchedHI"] - (d["watched"] - d["watchedHI"])) / 32 for d in e])
            print(f"  L {L}: n {lo[2]}  q plain {lo[0]:.4f} +- {lo[1]:.4f}   q tilted {hi[0]:.4f} +- {hi[1]:.4f}   tilted - plain {df[0]:+.4f} +- {df[1]:.4f}")
