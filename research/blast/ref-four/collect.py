#!/usr/bin/env python3
"""ref-four: the table. Δ = ln τ − gump's, both from rf (rd.c's estimator: ln(exposure/deaths) ± 1/sqrt(deaths)).

  python3 research/blast/ref-four/collect.py

Gump reference: my row gump_s41001 pooled with rd.c's three R = 9 gump rows (ref-density, bit-identical to rf in
gump mode: checked on seed 9601 at 500,000 generations, row ximgdel0_s9601 and the stored row). Rows of the same tag
with different seeds are pooled (exposures and deaths added). "theirs" = research/blast/four/README.md at 416014e.
"""
import glob, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
RD = os.path.join(HERE, "..", "ref-density", "data", "rows")


def last_result(path):
    res = None
    for line in open(path):
        if line.startswith("RESULT"):
            res = line
    if res is None:
        return None
    m = re.search(r"gens (\d+) expo (\d+) deaths (\d+)", res)
    return int(m.group(1)), float(m.group(2)), float(m.group(3))


def pool(paths):
    E = D = G = 0
    for p in paths:
        r = last_result(p)
        if r:
            G += r[0]; E += r[1]; D += r[2]
    return (math.log(E / D), 1 / math.sqrt(D), D, G) if D else None


THEIRS = {  # tag: (value, error, what)
    "only1": (0.364, 0.005, "core of layer 1 alone coins (full replacement)"),
    "only2": (0.227, 0.005, "core of layer 2 alone coins"),
    "only3": (0.185, 0.005, "core of layer 3 alone coins"),
    "only4": (0.0114, 0.0028, "core of layer 4 alone coins"),
    "only5": (0.003, 0.005, "core of layer 5 alone coins"),
    "A4": (0.0046, 0.0028, "core of layers >= 4 coins (the d = 4 chain)"),
    "E24": (0.0271, 0.0028, "layer 2 alone reads coins at core 4"),
    "U3": (0.197, 0.005, "layers 0-2 read coins at core >= 3"),
    "U3del1": (0.285, 0.005, "layers 0-2 read core >= 3 one generation late"),
    "U3del2": (0.141, 0.005, "... two generations late"),
    "U3del64": (0.192, 0.005, "... 64 generations late"),
    "E13": (0.095, 0.005, "layer 1 alone reads coins at core 3 (far link)"),
    "E23": (0.168, 0.005, "layer 2 alone reads coins at core 3 (triangle)"),
    "U33": (0.199, 0.004, "layers 0-2 read coins at core 3"),
    "only6": (0.014, 0.005, "core of layer 6 alone coins (layer 3 of the opposite face)"),
    "U3rnd": (0.188, 0.005, "layers 0-2 read core >= 3 at a random past time (theirs 64-191, mine 64-127)"),
    "U3cell": (0.201, 0.005, "layers 0-2 read core >= 3, each cell its own fixed delay (theirs up to 127 shifted, mine 64-127)"),
}


def rows():
    files = sorted(glob.glob(os.path.join(HERE, "data", "rows", "*.txt")))
    tags = {}
    for f in files:
        tag = os.path.basename(f).split("_s")[0]
        tags.setdefault(tag, []).append(f)
    return tags


def main():
    tags = rows()
    gpaths = tags.get("gump", []) + [os.path.join(RD, f) for f in ("r9_gump_s9001.txt", "r9_gump_s9601.txt", "r9_gump_s9602.txt")]
    g = pool(gpaths)
    mine_g = pool(tags.get("gump", []))
    rdg = pool(gpaths[len(tags.get("gump", [])):])
    print(f"gump reference: pooled {g[0]:.4f} ± {g[1]:.4f} ({g[2]:.0f} deaths); rd.c's three rows {rdg[0]:.4f} ± {rdg[1]:.4f}" +
          (f"; my row(s) {mine_g[0]:.4f} ± {mine_g[1]:.4f} ({mine_g[3] / 1e6:.0f}M gen.)" if mine_g else "; my gump row not finished"))
    print(f"{'row':9s} {'theirs':>16s} {'mine':>16s} {'diff/σ':>7s}  gens   ln τ")
    out = {}
    for tag in ["only1", "only2", "only3", "only4", "only5", "only6", "A4", "E24", "U3", "U3del1", "U3del2", "U3del64", "E13", "E23", "U33",
                "only4c", "only4r", "E24c", "E24r", "U3hi", "U3rnd", "U3cell"]:
        if tag not in tags:
            continue
        r = pool(tags[tag])
        d, e = r[0] - g[0], math.hypot(r[1], g[1])
        t = THEIRS.get(tag)
        z = (d - t[0]) / math.hypot(e, t[1]) if t else float("nan")
        out[tag] = (d, e)
        th = f"{t[0]:+8.4f} ± {t[1]:.4f}" if t else f"{'—':>16s}"
        print(f"{tag:9s} {th} {d:+8.4f} ± {e:.4f} {z:+7.2f}  {r[3] / 1e6:4.1f}M {r[0]:.4f} ± {r[1]:.4f}  ({len(tags[tag])} seed{'s' if len(tags[tag]) > 1 else ''})")
    # differences of interest (errors: the rows are independent; the common gump reference cancels)
    def diff(a, b, theirs):
        if a in tags and b in tags:
            ra, rb = pool(tags[a]), pool(tags[b])
            d, e = ra[0] - rb[0], math.hypot(ra[1], rb[1])
            print(f"{a} − {b}: mine {d:+.4f} ± {e:.4f} ({d / e:+.1f} σ from 0); theirs {theirs}")
    print()
    diff("E24", "A4", "+0.0225 ± 0.004")
    diff("E24", "only4", "+0.0157 ± 0.004")
    diff("only4", "A4", "+0.0068 ± 0.004")
    diff("U3del1", "U3", "+0.088 ± 0.007")
    diff("U3", "U3del2", "+0.056 ± 0.007")
    diff("U3", "U3del64", "+0.005 ± 0.007")
    diff("only3", "only4", "+0.174 ± 0.006")
    diff("only4c", "only4r", "—")
    diff("E24c", "E24r", "—")
    diff("U3hi", "U3del64", "—")
    diff("U3", "U3hi", "—")
    diff("U3", "U3rnd", "+0.009 ± 0.007")
    diff("U3", "U3cell", "−0.004 ± 0.007")
    diff("U3cell", "U3rnd", "+0.013 ± 0.007")
    if "A4R11" in tags:
        r = pool(tags["A4R11"])
        g11 = pool([os.path.join(RD, f) for f in ("gump_R11_s1001.txt", "gump_R11_s1206.txt")])
        print(f"A4 at R = 11 (63 cells): ln τ {r[0]:.4f} ± {r[1]:.4f} ({r[3] / 1e6:.1f}M gen.); against the anchor 13.633 ± 0.001: "
              f"{r[0] - 13.633:+.4f} ± {math.hypot(r[1], 0.001):.4f}; against rd.c's two R = 11 gump rows {g11[0]:.4f} ± {g11[1]:.4f}: {r[0] - g11[0]:+.4f} ± {math.hypot(r[1], g11[1]):.4f}")
    if "only3" in out and "only4" in out:
        (a, ea), (b, eb) = out["only3"], out["only4"]
        rat = a / b
        print(f"only3 / only4 = {rat:.1f} (1σ range {(a - ea) / (b + eb):.1f} .. {(a + ea) / max(b - eb, 1e-9):.1f}); theirs 16 ± 4")


if __name__ == "__main__":
    main()
