#!/usr/bin/env python3
"""ref-four: rf.c against reference/oracle.py, and every replacement mode against a Python step written here.

  python3 research/blast/ref-four/validate.py RF_BINARY [GENS]

1. Gump: rf's lanes 0..2 (soups inside the R = 9 hull, no re-seeding) equal oracle.step on a box of side 2R+4,
   generation by generation (every hull cell; no live cell outside the hull). Seeds 101, 202. Negative control:
   RF_NEGCTL=1 must disagree.
2. Each replacement mode used in the review (FULL j-k; IMG a-b:c-d with coin or delay images): rf prints the state
   the next step reads (after replacement) and the image each step read. A Python step written here from
   oracle.offsets and the rule B45/S345, in which every cell at depth a..b under face 0 reads, in place of each
   neighbour q in CORE(c..d), the printed image of q (one per cell, shared by its readers), must give rf's next state
   for every cell (IMG), or for every cell outside the replaced set (FULL). Delay images must equal the printed real
   state of q G generations before the state the step would read; coin images (all 512 lanes) must have the depth's
   bias, no correlation with the previous generation's image, with the next image cell, with the next lane, or with
   the real state of q. Negative controls: the Python step with a wrong reader range or a wrong replaced set, the
   delay check with G + 1, the bias check against bias + 0.01: each must fail.
Exit status 0 iff every positive check passes and every negative control fails.
"""
import os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "reference"))
import oracle  # noqa: E402

R = 9
FACES = [(s0, s1, s2) for s0 in (1, -1) for s1 in (1, -1) for s2 in (1, -1)]
BIAS = "1:0.42797,2:0.41039,3:0.41448,4:0.41677,5:0.41677,6:0.41448"
BK = {int(t.split(":")[0]): float(t.split(":")[1]) for t in BIAS.split(",")}


def hexbits(hx, n):
    bits = []
    for ch in hx:
        v = int(ch, 16)
        bits += [(v >> j) & 1 for j in range(4)]
    return np.array(bits[:n], np.int8)


def run(binary, seed, gens, env_extra):
    env = {k: v for k, v in os.environ.items() if not k.startswith("RF_")}
    env.update(env_extra)
    out = subprocess.run([binary, str(R), "validate", str(seed), str(gens)], capture_output=True, text=True,
                         env=env, check=True).stdout.split("\n")
    cells = [tuple(map(int, l.split()[1:])) for l in out if l.startswith("C ")]
    st, im, iw = {}, {}, {}
    for l in out:
        if l.startswith("G "):
            _, g, lane, hx = l.split()
            st[(int(g), int(lane))] = hexbits(hx, len(cells))
        elif l.startswith("I "):
            _, g, lane, b = l.split()
            im[(int(g), int(lane))] = np.array([int(c) for c in b], np.int8)
        elif l.startswith("IW "):
            p = l.split()
            iw[(int(p[1]), int(p[2]))] = p[3:]
    return cells, st, im, iw


def geometry(cells, crange=(3, 10 ** 6)):
    index = {p: i for i, p in enumerate(cells)}
    dep = np.array([[(R - sum(d[k] * p[k] for k in range(3))) // 2 for p in cells] for d in FACES])
    mo = dep[1:].min(axis=0)
    core = (mo >= crange[0]) & (mo <= crange[1])
    nb = []
    for p in cells:
        a = [k for k in range(3) if p[k] % 2][0]
        nb.append([index.get(tuple(p[k] + o[k] for k in range(3)), -1) for o in oracle.offsets(a)])
    return dep[0], core, nb


def pystep(x, nb, img_of, edge):
    """x: state (0/1 per cell); img_of[q] = image value of q or None; edge(r, q) -> True if r reads q's image."""
    new = np.zeros_like(x)
    for r in range(len(x)):
        n = 0
        for q in nb[r]:
            if q < 0:
                continue
            n += img_of[q] if (img_of[q] is not None and edge(r, q)) else x[q]
        new[r] = 1 if (n in (4, 5) or (x[r] == 1 and n == 3)) else 0
    return new


def check_gump(binary, seed, gens, negctl):
    env = {"RF_NEGCTL": "1"} if negctl else {}
    cells, st, _, _ = run(binary, seed, gens, env)
    H, sh = 2 * R + 4, R + 1
    m = oracle.masks(H)
    idx = np.array([[x + sh, y + sh, z + sh] for x, y, z in cells])
    inhull = np.zeros((H, H, H), bool)
    inhull[idx[:, 0], idx[:, 1], idx[:, 2]] = True
    for lane in range(3):
        h = np.zeros((H, H, H), np.int8)
        h[idx[:, 0], idx[:, 1], idx[:, 2]] = st[(0, lane)]
        for g in range(gens + 1):
            if g:
                h = oracle.step(h, m)
            ost = h[idx[:, 0], idx[:, 1], idx[:, 2]]
            if not ((ost == st[(g, lane)]).all() and not (h.astype(bool) & ~inhull).any()):
                return (lane, g)
    return None


def check_mode(binary, seed, gens, env, py_img=None, py_full=None, delay=None, crange=(3, 10 ** 6)):
    """Returns dict of check -> bool. py_img = (a, b, c, d) the Python reading of the image spec; py_full = (j, k)."""
    cells, st, im, iw = run(binary, seed, gens, env)
    dep, core, nb = geometry(cells, crange)
    n = len(cells)
    res = {}
    # image cells in index order, as the Python reading of the spec defines them
    imgcells = []
    if py_img:
        a, b, c, d = py_img
        reads = lambda r, q: a <= dep[r] <= b and core[q] and c <= dep[q] <= d
        imgcells = [q for q in range(n) if core[q] and c <= dep[q] <= d and any(reads(r, q) for r in range(n) if q in nb[r])]
    full = set()
    if py_full:
        j, k = py_full
        full = {q for q in range(n) if core[q] and j <= dep[q] <= k}
    ok_step = True
    for lane in range(3):
        for g in range(1, gens + 1):
            img_of = [None] * n
            if py_img:
                v = im[(g, lane)]
                if len(v) != len(imgcells):
                    ok_step = False
                    break
                for i, q in enumerate(imgcells):
                    img_of[q] = int(v[i])
                edge = lambda r, q: a <= dep[r] <= b
            else:
                edge = lambda r, q: False
            exp = pystep(st[(g - 1, lane)], nb, img_of, edge)
            got = st[(g, lane)]
            mask = np.array([q not in full for q in range(n)])
            if not (exp[mask] == got[mask]).all():
                ok_step = False
                break
        if not ok_step:
            break
    res["step"] = ok_step
    if delay is not None and py_img:
        ok = True
        for lane in range(3):
            for g in range(1, gens + 1):
                t0 = g - 1 - delay
                if t0 < 0:
                    continue
                if not (im[(g, lane)] == st[(t0, lane)][imgcells]).all():
                    ok = False
                    break
        res["delay"] = ok
    # coin statistics: images over all 512 lanes (IW lines), or the replaced cells over lanes 0..2
    if iw:
        vals = {}
        for (g, i), words in iw.items():
            arr = np.zeros(512, np.int8)
            for w, hx in enumerate(words):
                v = int(hx, 16)
                for bit in range(64):
                    arr[64 * w + bit] = (v >> bit) & 1
            vals[(g, i)] = arr
        G = max(g for g, _ in vals)
        ni = len(imgcells)
        dev = []
        biasp = []
        for i, q in enumerate(imgcells):
            x = np.array([vals[(g, i)] for g in range(2, G + 1)], float)   # g = 1 reads real states
            p = BK[int(dep[q])]
            dev.append((x.mean() - p) / np.sqrt(p * (1 - p) / x.size))
            biasp.append((x.mean() - p - 0.01) / np.sqrt(p * (1 - p) / x.size))
        allx = np.array([[vals[(g, i)] for i in range(ni)] for g in range(2, G + 1)], float)  # g, cell, lane
        z = lambda u, v: np.corrcoef(u.ravel(), v.ravel())[0, 1] * np.sqrt(u.size)
        res["coin_bias_z_max"] = float(np.max(np.abs(dev)))
        res["coin_bias_plus01_z_min"] = float(np.min(np.abs(biasp)))
        res["coin_corr_time_z"] = float(z(allx[1:], allx[:-1]))
        res["coin_corr_cell_z"] = float(z(allx[:, 1:], allx[:, :-1]))
        res["coin_corr_lane_z"] = float(z(allx[:, :, 1:], allx[:, :, :-1]))
        real = np.array([[st[(g - 1, l)][q] for q in imgcells] for g in range(2, G + 1) for l in range(3)], float)
        imgl = np.array([[allx[g - 2, i, l] for i in range(ni)] for g in range(2, G + 1) for l in range(3)], float)
        res["coin_corr_real_z"] = float(z(real, imgl))
    if py_full:
        fl = sorted(full)
        x = np.array([[st[(g, l)][q] for q in fl] for g in range(1, gens + 1) for l in range(3)], float)
        ps = np.array([BK[int(dep[q])] for q in fl])
        res["full_bias_z"] = float(((x - ps).sum()) / np.sqrt((ps * (1 - ps)).sum() * x.shape[0]))
        res["full_bias_plus01_z"] = float(((x - ps - 0.01).sum()) / np.sqrt((ps * (1 - ps)).sum() * x.shape[0]))
        res["full_corr_time_z"] = float(np.corrcoef(x[3:].ravel(), x[:-3].ravel())[0, 1] * np.sqrt(x[3:].size))
    return res


def main():
    binary = sys.argv[1]
    gens = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    allok = True

    def report(name, ok, detail=""):
        nonlocal allok
        allok &= ok
        print(f"{'ok  ' if ok else 'FAIL'} {name} {detail}")

    for seed in (101, 202):
        bad = check_gump(binary, seed, 1200, False)
        report(f"gump R=9 seed {seed}: 3 soups x 1200 generations equal oracle.step", bad is None, "" if bad is None else f"first mismatch lane {bad[0]} gen {bad[1]}")
    bad = check_gump(binary, 101, 1200, True)
    report("negative control RF_NEGCTL=1 must disagree with the oracle", bad is not None, f"(first at lane {bad[0]} gen {bad[1]})" if bad else "")

    cases = [
        ("IMG 0-2:3-99 coin", {"RF_IMG": "0-2:3-99", "RF_SRC": "coin", "RF_BIAS": BIAS}, (0, 2, 3, 99), None, None),
        ("IMG 0-2:3-99 del:1", {"RF_IMG": "0-2:3-99", "RF_SRC": "del:1"}, (0, 2, 3, 99), None, 1),
        ("IMG 0-2:3-99 del:2", {"RF_IMG": "0-2:3-99", "RF_SRC": "del:2"}, (0, 2, 3, 99), None, 2),
        ("IMG 0-2:3-99 del:64", {"RF_IMG": "0-2:3-99", "RF_SRC": "del:64"}, (0, 2, 3, 99), None, 64),
        ("IMG 2-2:4-4 coin", {"RF_IMG": "2-2:4-4", "RF_SRC": "coin", "RF_BIAS": BIAS}, (2, 2, 4, 4), None, None),
        ("FULL 3-3", {"RF_FULL": "3-3", "RF_BIAS": BIAS}, None, (3, 3), None),
        ("FULL 4-4", {"RF_FULL": "4-4", "RF_BIAS": BIAS}, None, (4, 4), None),
        ("FULL 4-99", {"RF_FULL": "4-99", "RF_BIAS": BIAS}, None, (4, 99), None),
        ("FULL 1-1", {"RF_FULL": "1-1", "RF_BIAS": BIAS}, None, (1, 1), None),
    ]
    if len(sys.argv) > 3 and sys.argv[3] == "texture":   # RF_SRC=rnd:G:SPAN and cell:G:SPAN (added later)
        for src in ("rnd:64:64", "cell:64:64"):
            env = {"RF_IMG": "0-2:3-99", "RF_SRC": src}
            cells, st, im, iw = run(binary, 7, gens, env)
            dep, core, nb = geometry(cells)
            n = len(cells)
            imgcells = [q for q in range(n) if core[q] and 3 <= dep[q] <= 99 and any(0 <= dep[r] <= 2 for r in range(n) if q in nb[r])]
            out = subprocess.run([binary, str(R), "validate", "7", str(gens)], capture_output=True, text=True,
                                 env={**{k: v for k, v in os.environ.items() if not k.startswith("RF_")}, **env}).stdout.split("\n")
            gd = {int(l.split()[1]): int(l.split()[2]) for l in out if l.startswith("D ")}
            def delays(g, shift):
                return [(gd[g] if src.startswith("rnd") else 64 + (37 * i) % 64) + shift for i in range(len(imgcells))]
            def ok_delay(shift):
                good, checked = True, 0
                for lane in range(3):
                    for g in range(1, gens + 1):
                        ds = delays(g, shift)
                        if g - 1 - max(ds) < 0:
                            continue
                        checked += 1
                        exp = np.array([st[(g - 1 - d, lane)][q] for d, q in zip(ds, imgcells)])
                        if not (im[(g, lane)] == exp).all():
                            good = False
                return good and checked > 0
            step_ok = check_mode(binary, 7, gens, env, (0, 2, 3, 99), None, None)["step"]
            report(f"IMG 0-2:3-99 {src}: Python step with the stated replacement gives rf's next state", step_ok)
            report(f"IMG 0-2:3-99 {src}: images are the real states at the stated delays", ok_delay(0))
            report(f"IMG 0-2:3-99 {src}: negative control, every delay + 1 must fail", not ok_delay(1))
            if src.startswith("rnd"):
                vals = sorted(set(gd.values()))
                report(f"IMG 0-2:3-99 {src}: drawn delays span {vals[0]}..{vals[-1]} ({len(vals)} values)", vals[0] >= 64 and vals[-1] <= 127 and len(vals) > 50)
        print("VALIDATION PASSED" if allok else "VALIDATION FAILED")
        sys.exit(0 if allok else 1)
    if len(sys.argv) > 3 and sys.argv[3] == "core":   # the RF_CORE option (added later): the 3 central and the 6 other core cells of layer 4
        cases = [("FULL 4-4 RF_CORE=4-99", {"RF_FULL": "4-4", "RF_BIAS": BIAS, "RF_CORE": "4-99"}, None, (4, 4), None, (4, 10 ** 6), (3, 3)),
                 ("FULL 4-4 RF_CORE=3-3", {"RF_FULL": "4-4", "RF_BIAS": BIAS, "RF_CORE": "3-3"}, None, (4, 4), None, (3, 3), (4, 10 ** 6))]
        cases += [("IMG 2-2:4-4 coin RF_CORE=4-99", {"RF_IMG": "2-2:4-4", "RF_SRC": "coin", "RF_BIAS": BIAS, "RF_CORE": "4-99", "RF_IWORDS": "1"}, (2, 2, 4, 4), None, None, (4, 10 ** 6), (3, 3)),
                  ("IMG 2-2:4-4 coin RF_CORE=3-3", {"RF_IMG": "2-2:4-4", "RF_SRC": "coin", "RF_BIAS": BIAS, "RF_CORE": "3-3", "RF_IWORDS": "1"}, (2, 2, 4, 4), None, None, (3, 3), (4, 10 ** 6))]
        for name, env, pimg, pfull, delay, cr, wrong in cases:
            r = check_mode(binary, 7, gens, env, pimg, pfull, delay, cr)
            report(f"{name}: Python step with the stated replacement gives rf's next state", r["step"])
            if pimg:
                ok = r["coin_bias_z_max"] < 4.5 and all(abs(r[k]) < 4 for k in ("coin_corr_time_z", "coin_corr_cell_z", "coin_corr_lane_z", "coin_corr_real_z"))
                report(f"{name}: coin images: bias |z|max {r['coin_bias_z_max']:.2f}, corr z time {r['coin_corr_time_z']:+.2f} cell {r['coin_corr_cell_z']:+.2f} lane {r['coin_corr_lane_z']:+.2f} real {r['coin_corr_real_z']:+.2f}", ok)
                try:
                    rn_ok = check_mode(binary, 7, gens, {k: v for k, v in env.items() if k != "RF_IWORDS"}, pimg, pfull, delay, wrong)["step"]
                except KeyError:
                    rn_ok = False   # the image cells themselves differ
                report(f"{name}: negative control, Python step with the complementary core cells as images must fail", not rn_ok)
                continue
            report(f"{name}: replaced cells: bias z {r['full_bias_z']:+.2f}, corr z over time {r['full_corr_time_z']:+.2f}", abs(r["full_bias_z"]) < 4 and abs(r["full_corr_time_z"]) < 4)
            rn = check_mode(binary, 7, gens, env, pimg, pfull, delay, wrong)
            report(f"{name}: negative control, Python step with the complementary core cells replaced must fail", not rn["step"])
        print("VALIDATION PASSED" if allok else "VALIDATION FAILED")
        sys.exit(0 if allok else 1)
    for name, env, pimg, pfull, delay in cases:
        env = dict(env)
        if pimg and env.get("RF_SRC") == "coin":
            env["RF_IWORDS"] = "1"
        r = check_mode(binary, 7, gens, env, pimg, pfull, delay)
        report(f"{name}: Python step with the stated replacement gives rf's next state", r["step"])
        if "delay" in r:
            report(f"{name}: images are the real states {delay} generations before", r["delay"])
            rn = check_mode(binary, 7, gens, env, pimg, pfull, delay + 1)
            report(f"{name}: negative control, delay {delay + 1} must fail", not rn["delay"])
        if "coin_bias_z_max" in r:
            ok = r["coin_bias_z_max"] < 4.5 and all(abs(r[k]) < 4 for k in ("coin_corr_time_z", "coin_corr_cell_z", "coin_corr_lane_z", "coin_corr_real_z"))
            report(f"{name}: coin images (512 lanes): bias |z|max {r['coin_bias_z_max']:.2f}; corr z time {r['coin_corr_time_z']:+.2f} cell {r['coin_corr_cell_z']:+.2f} lane {r['coin_corr_lane_z']:+.2f} real state {r['coin_corr_real_z']:+.2f}", ok)
            report(f"{name}: negative control, bias + 0.01 must fail (|z|min {r['coin_bias_plus01_z_min']:.1f})", r["coin_bias_plus01_z_min"] > 4)
        if "full_bias_z" in r:
            ok = abs(r["full_bias_z"]) < 4 and abs(r["full_corr_time_z"]) < 4
            report(f"{name}: replaced cells (lanes 0..2): bias z {r['full_bias_z']:+.2f}, corr z over time {r['full_corr_time_z']:+.2f}", ok)
        if pimg:
            a, b, c, d = pimg
            rn = check_mode(binary, 7, gens, env, (a, b - 1 if b > a else b + 1, c, d), pfull, None)
            report(f"{name}: negative control, Python step with readers {a}-{b - 1 if b > a else b + 1} must fail", not rn["step"])
        if pfull:
            j, k = pfull
            rn = check_mode(binary, 7, gens, env, None, (j + 1, k + 1), None)
            report(f"{name}: negative control, Python step with replaced set {j + 1}-{k + 1} must fail", not rn["step"])
    print("VALIDATION PASSED" if allok else "VALIDATION FAILED")
    sys.exit(0 if allok else 1)


if __name__ == "__main__":
    main()
