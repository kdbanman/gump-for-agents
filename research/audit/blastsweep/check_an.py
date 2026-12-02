#!/usr/bin/env python3
"""check_an.py AN FRONTFILE BANDFILE: the counting of an.c against a direct, slow recount in Python (small files).
Exit 0 if every histogram agrees."""
import subprocess, sys
import numpy as np
an, ff, bf = sys.argv[1:4]

def load(fn):
    raw = np.fromfile(fn, np.uint8); hdr = raw[:64].view(np.int32); REC = int(hdr[10]); NS = int(hdr[15])
    nrow = 2 if hdr[0] == 0x53570002 else 1
    body = raw[64:].reshape(-1, REC + 1, nrow, 512).astype(int)
    return body, REC, NS

def direct(w, A, HZ, T0A, T0B, MODE):
    """w: (T,) one trajectory whose decrease is the ruin direction; returns list of depths of the counted starts"""
    out = []
    for t0 in range(T0A, T0B + 1):
        if MODE == 1 and not (t0 >= 10 and all(w[t] < w[t0] for t in range(t0 - 10, t0))): continue
        if MODE == 2 and not (t0 >= 1 and w[t0] < w[t0 - 1]): continue
        if MODE == 3 and not (t0 >= 1 and w[t0] > w[t0 - 1]): continue
        if MODE == 4 and not (t0 >= 1 and w[t0] == w[t0 - 1]): continue
        if MODE == 5 and t0 != T0A: continue
        d = 0
        for t in range(t0 + 1, t0 + HZ + 1):
            if A > 0 and w[t] >= w[t0] + A: break
            d = max(d, w[t0] - w[t])
        out.append(min(d, 40))
    return out

def hist_an(kind, A, HZ, T0A, T0B, MODE, fn):
    o = subprocess.run([an, kind, str(A), str(HZ), str(T0A), str(T0B), str(MODE), fn], capture_output=True, text=True, check=True).stdout
    h = np.zeros((16, 41)); sk = np.zeros(16)
    for ln in o.splitlines():
        t = ln.split(); h[int(t[2])] = [float(v) for v in t[6:]]; sk[int(t[2])] = float(t[5])
    return h, sk

ok = True
body, REC, NS = load(ff)
for (A, HZ, T0A, T0B, MODE) in [(3, 60, 20, 100, 0), (0, 80, 20, 100, 0), (5, 100, 20, 100, 1), (2, 60, 30, 90, 2), (3, 60, 20, 100, 3), (3, 60, 20, 100, 4), (3, 60, 0, 0, 5)]:
    h = np.zeros((16, 41))
    for cyc in range(body.shape[0]):
        for lane in range(512):
            w = body[cyc, :, 0, lane]
            if w[T0B + HZ] >= NS - 3: continue
            for d in direct(w, A, HZ, T0A, T0B, MODE): h[lane % 16, d] += 1
    ha, _ = hist_an("front", A, HZ, T0A, T0B, MODE, ff)
    same = (h == ha).all(); ok &= same
    print("front", (A, HZ, T0A, T0B, MODE), "starts", int(h.sum()), "equal" if same else "DIFFERENT")
for (A, HZ, T0A, T0B) in [(3, 60, 20, 80), (6, 60, 20, 80)]:
    h = np.zeros((16, 41))
    for cyc in range(body.shape[0]):
        for u in range(256):
            w = body[cyc, :, 0, 2 * u] + body[cyc, :, 0, 2 * u + 1]
            for d in direct(w, A, HZ, T0A, T0B, 0): h[u % 16, d] += 1
    ha, _ = hist_an("pair", A, HZ, T0A, T0B, 0, ff)
    same = (h == ha).all(); ok &= same
    print("pair", (A, HZ, T0A, T0B), "starts", int(h.sum()), "equal" if same else "DIFFERENT")
body, REC, NS = load(bf)
for (A, HZ, T0A, T0B) in [(3, 60, 20, 80), (6, 40, 20, 60)]:
    h = np.zeros((16, 41)); sk = np.zeros(16)
    for cyc in range(body.shape[0]):
        for u in range(512):
            a, b = body[cyc, :, 0, u], body[cyc, :, 1, u]
            if (a[T0A:T0B + HZ + 1] == 255).any() or (b[T0A:T0B + HZ + 1] == 255).any(): sk[u % 16] += 1; continue
            for d in direct(-(b - a), A, HZ, T0A, T0B, 0): h[u % 16, d] += 1
    ha, ska = hist_an("band", A, HZ, T0A, T0B, 0, bf)
    same = (h == ha).all() and (sk == ska).all(); ok &= same
    print("band", (A, HZ, T0A, T0B), "starts", int(h.sum()), "skipped lanes", int(sk.sum()), "equal" if same else "DIFFERENT")
print("AN CHECK PASSED" if ok else "AN CHECK FAILED")
sys.exit(0 if ok else 1)
