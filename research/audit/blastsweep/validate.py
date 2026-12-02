#!/usr/bin/env python3
"""validate.py: sw.c against reference/oracle.py, cell for cell.

  python3 validate.py SW H K D L T1 T2 WALL CUT BURN REC SEED SGN [break]
  python3 validate.py SW H K D L T1 T2 C    W   BURN REC SEED 1 band      (the band protocol of `sw band`)

Runs `SW trace ...` (with SW_BREAK=1 if `break` is given: the negative control, which must FAIL), and for every
generation g and each of the 4 traced lanes: lifts the program's whole state (real layers and the coins it drew)
onto a covering cubic torus of N cubes a side, steps reference/oracle.py once, sets the wall (and the cut, at
g+1 = BURN) dead, and compares the layers 0..L-1 with the program's state at g+1.  Also: layers >= L+2 dead, the
coin layers' shares within 5 sigma of T/4096, and the recorded front against the largest occupied s recomputed here.
Exit status 0 = everything equal.
"""
import os, subprocess, sys, math
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "reference"))
import oracle

sw = sys.argv[1]
H, K, D, L, T1, T2, WALL, CUT, BURN, REC, SEED, SGN = map(int, sys.argv[2:14])
brk = len(sys.argv) > 14 and sys.argv[14] == "break"
band = len(sys.argv) > 14 and sys.argv[14] == "band"     # then WALL is the band's centre C, CUT its width W, SGN 1
env = dict(os.environ)
if brk:
    env["SW_BREAK"] = "1"
if band:
    BC, BW = WALL, CUT; WALL = 0; SGN = 1
    out = subprocess.run([sw, "btrace"] + [str(v) for v in (H, K, D, L, T1, T2, BC, BW, BURN, REC, SEED)],
                         capture_output=True, text=True, env=env, check=True).stdout.splitlines()
else:
    out = subprocess.run([sw, "trace"] + [str(v) for v in (H, K, D, L, T1, T2, WALL, CUT, BURN, REC, SEED, SGN)],
                         capture_output=True, text=True, env=env, check=True).stdout.splitlines()

g = math.gcd(H, K); NS = D * H // g; HD = H * D; per = 3 * HD
# covering torus: N with (N,0) and (0,N) in the lattice spanned by (H,K),(0,D), N >= 11 (three dead layers), N even
def inlat(x, y):
    if x % H: return False
    return (y - (x // H) * K) % D == 0
N = next(n for n in range(12, 10000, 2) if inlat(n, 0) and inlat(0, n))
HO = 2 * N
m = oracle.masks(HO)

# index maps torus cell -> slab cell id (or -1), and s of each slab cell
ids = -np.ones((HO, HO, HO), np.int64)
sof = np.zeros(8 * per, np.int64)
for i in range(N):
    for j in range(N):
        for k in range(N):
            l = (i + j + k) % N
            if l > 7: continue
            q, ip = divmod(i, H)
            jp = (j - q * K) % D
            for a in range(3):
                cid = ((l * H + ip) * D + jp) * 3 + a
                p = [2 * i, 2 * j, 2 * k]; p[a] += 1
                ids[p[0], p[1], p[2]] = cid
                sof[cid] = (SGN * ((j * H - i * K) // g)) % NS
valid = ids >= 0
assert set(ids[valid].tolist()) == set(range(8 * per)), "lift does not cover the slab"
layer = np.arange(8 * per) // per

def lift(bits):
    h = np.zeros((HO, HO, HO), np.int8)
    h[valid] = bits[ids[valid]]
    return h
def project(h):
    """every copy of a slab cell on the torus must agree; return the slab vector"""
    v = np.zeros(8 * per, np.int8); v[ids[valid]] = h[valid]
    assert (h[valid] == v[ids[valid]]).all(), "oracle state not periodic under the slab's lattice"
    assert h[~valid].sum() == 0, "oracle wrote outside the 8 layers"
    return v

states = {}
fronts = {}
for ln in out:
    if ln.startswith("S "):
        _, gg, lane, r, bits = ln.split()
        states[(int(gg), int(lane))] = np.frombuffer(bits.encode(), np.uint8).astype(np.int8) - 48
        fronts[(int(gg), int(lane))] = int(r)
    if ln.startswith("B "):
        _, gg, lane, ra, rb, bits = ln.split()
        states[(int(gg), int(lane))] = np.frombuffer(bits.encode(), np.uint8).astype(np.int8) - 48
        fronts[(int(gg), int(lane))] = (int(ra), int(rb))
lanes = sorted({k[1] for k in states}); G = max(k[0] for k in states)
assert G == BURN + REC and len(lanes) == 4
bad = 0; first = None; ncoin = [0, 0]; scoin = [0, 0]; ncmp = 0; nfront = 0
face = layer == 0
for lane in lanes:
    for gg in range(G + 1):
        x = states[(gg, lane)]
        # layers >= L+2 dead
        if x[layer >= L + 2].sum(): bad += 1; first = first or ("deadlayers", gg, lane)
        for c in range(2):
            if L + c <= 7:
                ncoin[c] += per; scoin[c] += int(x[layer == L + c].sum())
        # the front
        occ = np.zeros(NS, bool); np.logical_or.at(occ, sof[face], x[face] > 0)
        occ[:WALL] = False
        if band:
            lo = np.nonzero(occ[:BC])[0]; hi = np.nonzero(occ[BC:])[0]
            rr = (int(lo.max()) if len(lo) else 255, int(hi.min()) + BC if len(hi) else 255)
        else:
            rr = (np.nonzero(occ)[0].max() if occ.any() else (WALL - 1) & 255)
        nfront += 1
        if rr != fronts[(gg, lane)]: bad += 1; first = first or ("front", gg, lane, rr, fronts[(gg, lane)])
        # wall respected
        if x[face & (sof < WALL)].sum(): bad += 1; first = first or ("wall", gg, lane)
        if gg == G: continue
        y = project(oracle.step(lift(x), m))
        y[face & (sof < WALL)] = 0
        if gg + 1 == BURN:
            if band: y[face & (sof >= BC - BW // 2) & (sof < BC - BW // 2 + BW)] = 0
            else: y[face & (sof >= CUT)] = 0
        z = states[(gg + 1, lane)]
        ncmp += 1
        if not (y[layer < L] == z[layer < L]).all():
            bad += 1; first = first or ("step", gg + 1, lane, int((y[layer < L] != z[layer < L]).sum()))
ok = bad == 0
for c in range(2):
    if ncoin[c]:
        T = (T1, T2)[c]; p = T / 4096; z = (scoin[c] - ncoin[c] * p) / math.sqrt(ncoin[c] * p * (1 - p))
        print(f"coin layer {L + c}: share {scoin[c] / ncoin[c]:.5f} against {p:.5f} ({z:+.2f} sigma, {ncoin[c]} coins)")
        if abs(z) > 5: ok = False
pop = np.mean([states[(G, ln)][face].mean() for ln in lanes])
print(f"slab ({H},{K}),(0,{D}) L={L} SGN={SGN} torus N={N}: {ncmp} steps compared over {len(lanes)} lanes, {nfront} fronts; "
      f"face density at the end {pop:.3f}; mismatches {bad}; first {first}")
print(("NEGATIVE CONTROL " if brk else "") + ("VALIDATION PASSED" if ok else "VALIDATION FAILED"))
sys.exit(0 if ok else 1)
