#!/usr/bin/env python3
"""validate.py (ref-price): hp.c against reference/oracle.py, state for state.

    python3 research/blast/ref-price/validate.py HPBIN R GENS FLOOR [SEED]

For each generation and lanes 0..2: A_t (hp's state after the step) must equal oracle.step(R_t) on every real cell
(every cell for FLOOR = gump), R_{t+1} must equal A_t on every real cell, and R_t on the floor cells must be all dead
(FLOOR dead) or all alive (full); for p:X the floor frequency is printed. The hull is embedded in an even torus with a
margin of 4 doubled units beyond its tips, so the oracle's array torus never couples across the seam.
Prints PASS or FAIL (first failing generation). Run with HP_NEG=1 in the environment for the negative control.
"""
import os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'reference'))
import oracle

hp, R, G, FL = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
seed = sys.argv[5] if len(sys.argv) > 5 else '7'
cells = subprocess.run([hp, str(R), 'cells'], capture_output=True, text=True, env=dict(os.environ)).stdout.split('\n')
NC = int(cells[0].split()[1]); C = np.array([[int(v) for v in l.split()] for l in cells[1:NC + 1]])
off = R + 5; H = 2 * R + 10
assert off % 2 == 0 and H % 2 == 0
m = oracle.masks(H)
ix = (C[:, 0] + off, C[:, 1] + off, C[:, 2] + off)
assert all(m[0][ix] | m[1][ix] | m[2][ix])
real = C[:, 3] == 0; flo = ~real
out = subprocess.run([hp, str(R), 'validate', seed, str(G), FL], capture_output=True, text=True, env=dict(os.environ)).stdout.split('\n')


def bits(h):
    v = np.zeros(NC, np.int8)
    for i, ch in enumerate(h):
        d = int(ch, 16)
        for j in range(4):
            if 4 * i + j < NC: v[4 * i + j] = (d >> j) & 1
    return v


st = {}
for l in out[1:]:
    if not l: continue
    t, g, ln, h = l.split(); st[(t, int(g), int(ln))] = bits(h)
bad = None; ffreq = []; live = []
for g in range(G):
    for ln in range(3):
        Rt = st[('R', g, ln)]; At = st[('A', g, ln)]
        arr = np.zeros((H, H, H), np.int8); arr[ix] = Rt
        nxt = oracle.step(arr, m)
        if nxt.sum() != nxt[ix].sum(): bad = bad or (g, ln, 'live cell outside the hull')
        on = nxt[ix]
        if not np.array_equal(on[real], At[real]): bad = bad or (g, ln, 'step')
        if FL == 'gump' and not np.array_equal(on, At): bad = bad or (g, ln, 'step (floor cells)')
        if g + 1 < G and not np.array_equal(st[('R', g + 1, ln)][real], At[real]): bad = bad or (g, ln, 'real cells changed by the floor')
        if FL == 'dead' and Rt[flo].any(): bad = bad or (g, ln, 'floor not dead')
        if FL == 'full' and not Rt[flo].all(): bad = bad or (g, ln, 'floor not full')
        if flo.any(): ffreq.append(Rt[flo].mean())
        live.append(Rt[real].mean())
print(f'R {R} floor {FL} gens {G} lanes 0-2 NC {NC} real {real.sum()} floor {flo.sum()} NEG {os.environ.get("HP_NEG", "0")}: '
      f'mean real density {np.mean(live):.4f}; floor frequency {np.mean(ffreq) if ffreq else float("nan"):.4f}')
print('FAIL at', bad if bad else '') if bad else print('PASS')
