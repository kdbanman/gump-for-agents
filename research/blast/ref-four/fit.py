#!/usr/bin/env python3
"""ref-four: "a fixed factor per link" against claims 1 and 4 of research/blast/four.

  python3 research/blast/ref-four/fit.py [only1 only2 only3 only4 only5]   (my Δ's per layer; default: theirs)

Exact part (from reference/oracle.py's offsets, R = 9 hull): for a core cell q at depth k, the number of cells at
depth <= 2 that read q (by link kind), the length L of the shortest walks from q to the face, and the number w of
such walks (q -> ... -> a face cell, each step to a neighbour).
Fits (least squares in ln y, two parameters C, r; y_k = C r^L_k, or C w_k r^L_k): to claim 1 (cost of the core of
layer k as coins, per layer and per coin cell) and to claim 4 (the face's answer to one cell at first arrival, |a|).
Printed: fitted r, the largest misfit factor, and every ratio y_k / y_{k+1} measured and fitted.
"""
import itertools, math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "reference"))
import oracle  # noqa: E402

R = 9
FACES = [(s0, s1, s2) for s0 in (1, -1) for s1 in (1, -1) for s2 in (1, -1)]


def hull():
    cells = [(x, y, z) for x in range(-R, R + 1) for y in range(-R, R + 1) for z in range(-R, R + 1)
             if (x & 1) + (y & 1) + (z & 1) == 1 and abs(x) + abs(y) + abs(z) <= R]
    S = set(cells)
    dep = {p: [(R - sum(d[i] * p[i] for i in range(3))) // 2 for d in FACES] for p in cells}
    nb = {}
    for p in cells:
        a = [i for i in range(3) if p[i] % 2][0]
        nb[p] = [tuple(p[i] + o[i] for i in range(3)) for o in oracle.offsets(a) if tuple(p[i] + o[i] for i in range(3)) in S]
    core = {p for p in cells if min(dep[p][1:]) >= 3}
    return cells, dep, nb, core


def structure():
    cells, dep, nb, core = hull()
    rows = {}
    for k in range(1, 7):
        qs = [p for p in core if dep[p][0] == k]
        if not qs:
            continue
        reads, Ls, ws = [], [], []
        for q in qs:
            rd = {"face": 0, "l1": 0, "l2": 0}
            for r in nb[q]:
                d = dep[r][0]
                if d <= 2:
                    rd[["face", "l1", "l2"][d]] += 1
            reads.append(tuple(rd.values()))
            # shortest walks to depth 0: BFS layers
            frontier = {q: 1}
            L = 0
            while not any(dep[p][0] == 0 for p in frontier):
                nxt = {}
                for p, c in frontier.items():
                    for r in nb[p]:
                        nxt[r] = nxt.get(r, 0) + c
                frontier = nxt
                L += 1
            Ls.append(L)
            ws.append(sum(c for p, c in frontier.items() if dep[p][0] == 0))
        from collections import Counter
        rows[k] = (len(qs), sorted(set(reads)), sorted(set(Ls)), sorted(set(ws)), sorted(Counter(zip(Ls, ws)).items()))
    return rows


def fit(y, L, w=None):
    y, L = np.array(y, float), np.array(L, float)
    w = np.ones_like(y) if w is None else np.array(w, float)
    # ln y = ln C + ln w + L ln r
    A = np.vstack([np.ones_like(L), L]).T
    sol, *_ = np.linalg.lstsq(A, np.log(y) - np.log(w), rcond=None)
    lnC, lnr = sol
    yf = np.exp(lnC + np.log(w) + L * lnr)
    return math.exp(lnr), yf


def show(name, y, yf, r):
    mis = max(max(a / b, b / a) for a, b in zip(y, yf))
    rat_m = " ".join(f"{y[i] / y[i + 1]:6.2f}" for i in range(len(y) - 1))
    rat_f = " ".join(f"{yf[i] / yf[i + 1]:6.2f}" for i in range(len(y) - 1))
    print(f"  {name:44s} r = {r:.4f} (1/r = {1 / r:5.1f}); worst misfit ×{mis:5.2f}; ratios k:k+1 measured [{rat_m}] fitted [{rat_f}]")


def face_walks():
    cells, dep, nb, core = hull()
    face = [p for p in cells if dep[p][0] == 0]
    out = {}
    for k in (3, 4):
        out[k] = sum(1 for f in face for a in nb[f] for b in nb[a] if b in core and dep[b][0] == k)
    return len(face), out


def main():
    global R
    for RR in (9, 11, 13):
        R = RR
        A, fw = face_walks()
        print(f"R = {RR} ({A}-cell face): two-step walks from face cells to core cells of layer 3: {fw[3]}, of layer 4: {fw[4]} (ratio {fw[3] / fw[4]:.1f})")
    R = 9
    st = structure()
    print("Exact (R = 9 hull, core cells): k: cells; reads by (face, layer 1, layer 2); shortest-walk length L; walks w")
    for k, v in st.items():
        print(f"  layer {k}: {v[0]} cells; reads {v[1]}; (L, w): number of cells {v[4]}")
    cells_n = [3, 3, 9, 9, 9]
    d1 = [float(x) for x in sys.argv[1:6]] if len(sys.argv) >= 6 else [0.364, 0.227, 0.185, 0.0114, 0.003]
    a4 = [0.1061, 0.0848, 0.0328, 0.0028]
    Lw = [st[k][2][0] for k in range(1, 6)]
    ww = [st[k][3][0] for k in range(1, 6)]
    models = {
        "task's counts L = (1,2,2,3,4)": [1, 2, 2, 3, 4],
        "task's counts L = (2,2,2,3,4)": [2, 2, 2, 3, 4],
        f"shortest walks L = {tuple(Lw)}": Lw,
    }
    for title, y, n in (("claim 1, cost per layer (layers 1-4; layer 5 is 0.6 σ from 0)", d1[:4], None),
                        ("claim 1, cost per coin cell (layers 1-4)", [d1[i] / cells_n[i] for i in range(4)], None),
                        ("claim 4, |answer| per cell at first arrival (layers 1-4)", a4, None)):
        print(title + ":")
        for name, L in models.items():
            r, yf = fit(y, L[:len(y)])
            show(name, y, yf, r)
        r, yf = fit(y, Lw[:len(y)], ww[:len(y)])
        show(f"walk count w r^L, w = {tuple(ww[:len(y)])}", y, yf, r)
    # every cell with its own (L, w): y_k = C * sum over the layer's core cells of w r^L (per layer), fitted by a grid in r
    print("claim 1 per layer, every core cell with its own shortest walks (sum of w r^L over the layer's cells):")
    for lo, hi in ((0, 4), (0, 5)):
        y = np.array(d1[lo:hi])
        best = None
        for r in np.exp(np.linspace(np.log(1e-3), np.log(1.0), 4000)):
            m = np.array([sum(c * w * r ** L for (L, w), c in st[k][4]) for k in range(lo + 1, hi + 1)])
            lnC = np.mean(np.log(np.maximum(y, 1e-6)) - np.log(m))
            res = np.sum((np.log(np.maximum(y, 1e-6)) - lnC - np.log(m)) ** 2)
            if best is None or res < best[0]:
                best = (res, r, np.exp(lnC) * m)
        show(f"per-cell walks, layers {lo + 1}-{hi}", list(y), list(best[2]), best[1])
    # claim 4 at first arrival, per cell that the flip can reach then: layer 4 has 3 of 9
    reach = {k: sum(c for (L, w), c in st[k][4] if L == min(LL for (LL, ww_), cc in st[k][4])) for k in range(1, 5)}
    a4r = [a4[k - 1] * st[k][0] / reach[k] for k in range(1, 5)]
    print(f"claim 4 per cell the flip reaches at first arrival (reachable cells {[reach[k] for k in range(1, 5)]} of {[st[k][0] for k in range(1, 5)]}):"
          f" {['%.4f' % v for v in a4r]}; layer 3 : layer 4 = {a4r[2] / a4r[3]:.2f} ± {a4r[2] / a4r[3] * math.hypot(0.00023 / 0.03282, 0.00005 / 0.00281):.2f}"
          f" (theirs as published: {a4[2] / a4[3]:.1f}; products of mean answers, their block 11: {0.0237 / 0.0072:.1f}; walk count 4)")


if __name__ == "__main__":
    main()
