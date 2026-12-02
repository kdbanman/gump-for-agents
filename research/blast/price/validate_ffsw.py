#!/usr/bin/env python3
"""Validate ffsw.c against reference/oracle.py on a covering cubic torus.

    python3 research/blast/ffsw/validate.py GENS H,K,D[:lanes] ...      (default: 1000 1,4,21 1,12,28 6,0,6:1)

The slab torus with in-plane lattice (H,K),(0,D) is covered by the oracle's cubic torus of N = H D cubes a side
(doubled grid 2N): the oracle's +a face of cube (c0,c1,c2) with l = (c0+c1+c2) mod N in 0..7 is slab cell
cid(l, c0, c1, a); layers 8..N-1 are dead and stay dead (T2).
 (1) gump (L = 8): a 0.35 soup, every cell, every generation, against the oracle; negative control (one neighbour
     entry replaced) must fail.
 (2) the skin chain (L = 4, 5, 6 on the first lattice): at every generation the full state of ffsw.c (real layers and
     the coins it drew) is lifted into the oracle, the oracle steps once, and its layers 0..L-1 must equal ffsw.c's
     next real layers, cell for cell. Negative control as above. The coins: bias of each coin layer within 5 sigma,
     no correlation between successive draws of a cell or between two lanes, layers >= L+2 stay dead.
 (3) lane tools: bit-sliced population counts and the comparison mask against direct counts; store/load of a lane.
"""
import ctypes, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
sys.path.insert(0, os.path.join(ROOT, 'reference'))
import oracle

GENS = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
LATS = sys.argv[2:] or ['1,4,21', '1,12,28', '6,0,6:1']
S = os.path.join(ROOT, 'research', 'scratch', 'blast', 'price'); os.makedirs(S, exist_ok=True)
so = os.path.join(S, 'libffsw.so')
subprocess.check_call(['gcc', '-O3', '-march=native', '-shared', '-fPIC', '-DLIB', '-o', so, os.path.join(HERE, 'ffsw.c'), '-lm'])
VP = ctypes.c_void_p
ok = True


def cid(l, i, j, a, H, K, D):
    q = i // H
    return (l * H * D + (i - q * H) * D + (j - q * K) % D) * 3 + a


def lift_map(H, K, D):
    N = H * D; G = 2 * N; m = oracle.masks(G)
    idx = np.full((G, G, G), -1, np.int64)
    for a in range(3):
        for x, y, z in np.argwhere(m[a]):
            c = [(x - (a == 0)) // 2, (y - (a == 1)) // 2, (z - (a == 2)) // 2]
            l = (c[0] + c[1] + c[2]) % N
            if l < 8:
                idx[x, y, z] = cid(l, c[0], c[1], a, H, K, D)
    return G, m, idx


def load(H, K, D):
    # a fresh copy of the library for each geometry (its state is global)
    import shutil, tempfile
    tmp = tempfile.NamedTemporaryFile(suffix='.so', dir=S, delete=False).name; shutil.copy(so, tmp)
    lib = ctypes.CDLL(tmp); os.unlink(tmp)
    lib.seed_all.argtypes = [ctypes.c_ulonglong]
    n = lib.geom(H, K, D); return lib, n, lib.v_A()


def gump(H, K, D, lanes, swap):
    lib, n, A = load(H, K, D)
    if swap:
        c = n // 2 + 5; lib.v_swap(c, 0, (lib.v_nb(c, 0) + 3) % n)
    G, m, idx = lift_map(H, K, D); sel = idx >= 0
    assert np.bincount(idx[sel], minlength=n).min() >= 1
    rng = np.random.default_rng(7 + H + D); xs = []; buf = np.zeros(n, np.uint8)
    lib.v_chain(8, 0, 0); lib.v_clear()
    for lane in lanes:
        s = (rng.random(n) < 0.35).astype(np.uint8); lib.v_set(lane, s.ctypes.data_as(VP))
        h = np.zeros((G, G, G), np.int8); h[sel] = s[idx[sel]]; xs.append(h)
    for g in range(1, GENS + 1):
        lib.step()
        for k, lane in enumerate(lanes):
            xs[k] = oracle.step(xs[k], m)
            lib.v_get(lane, buf.ctypes.data_as(VP))
            if (xs[k][~sel] != 0).any():
                return f'oracle has live cells outside the 8 layers at generation {g}'
            if not (xs[k][sel] == buf[idx[sel]]).all():
                return f'state differs at generation {g}, lane {lane} ({int((xs[k][sel] != buf[idx[sel]]).sum())} sites)'
    alive = [int(x.sum()) for x in xs]
    return None if min(alive) > 0 or swap else f'a lane died out ({alive}); the test is weak'


def chain(H, K, D, L, swap):
    lib, n, A = load(H, K, D)
    if swap:
        c = (L - 1) * A + 5; lib.v_swap(c, 9, (lib.v_nb(c, 9) + 3) % n)
    G, m, idx = lift_map(H, K, D); sel = idx >= 0
    th = (1703, 1662); lib.v_chain(L, th[0], th[1]); lib.seed_all(12345 + L); lib.v_clear()
    rng = np.random.default_rng(70 + L); lanes = [0, 200, 511]; cur = []; buf = np.zeros(n, np.uint8)
    for lane in lanes:
        s = (rng.random(n) < 0.35).astype(np.uint8); s[L * A:] = 0; lib.v_set(lane, s.ctypes.data_as(VP))
    lib.coins()
    for lane in lanes:
        lib.v_get(lane, buf.ctypes.data_as(VP)); cur.append(buf.copy())
    ncoin = min(L + 2, 8) * A - L * A; csum = np.zeros(ncoin); lag = 0.0; cross = 0.0; cnt = 0
    for g in range(1, GENS + 1):
        lib.step(); lib.coins(); new = []
        for k, lane in enumerate(lanes):
            h = np.zeros((G, G, G), np.int8); h[sel] = cur[k][idx[sel]]
            h = oracle.step(h, m)
            lib.v_get(lane, buf.ctypes.data_as(VP)); nw = buf.copy(); new.append(nw)
            want = np.zeros(n, np.int8); want[idx[sel]] = h[sel]
            if not (want[:L * A] == nw[:L * A]).all():
                return f'real layers differ at generation {g}, lane {lane} ({int((want[:L * A] != nw[:L * A]).sum())} cells)'
            if nw[(L + 2) * A:].any():
                return f'a cell of a layer >= L+2 is alive at generation {g}'
        c0, c1 = new[0][L * A:L * A + ncoin].astype(float), new[1][L * A:L * A + ncoin].astype(float)
        p0 = cur[0][L * A:L * A + ncoin].astype(float)
        csum += c0; lag += ((c0 - c0.mean()) * (p0 - p0.mean())).mean(); cross += ((c0 - c0.mean()) * (c1 - c1.mean())).mean(); cnt += 1
        cur = new
    if swap:
        return None
    for q in range(ncoin // A):
        p = th[q] / 4096; f = csum[q * A:(q + 1) * A].mean() / cnt; sg = np.sqrt(p * (1 - p) / (A * cnt))
        if abs(f - p) > 5 * sg:
            return f'coin layer {L + q}: share {f:.5f} against bias {p:.5f} ({(f - p) / sg:+.1f} sigma)'
    sg = 0.25 / np.sqrt(ncoin * cnt)
    if abs(lag / cnt) > 5 * sg or abs(cross / cnt) > 5 * sg:
        return f'coins correlated: lag {lag / cnt:.2e}, between lanes {cross / cnt:.2e} (sigma {sg:.1e})'
    if min(int(c[:A].sum()) for c in cur) == 0:
        return 'a face died; the test is weak'
    return None


def lanetools(H, K, D, L):
    lib, n, A = load(H, K, D); lib.v_chain(L, 1703, 1662); lib.seed_all(5); lib.v_clear()
    rng = np.random.default_rng(3); st = {}; buf = np.zeros(n, np.uint8)
    for lane in range(512):
        s = (rng.random(n) < rng.random() * 0.6).astype(np.uint8); s[L * A:] = 0
        if lane % 37 == 0: s[:A] = 0
        st[lane] = s; lib.v_set(lane, s.ctypes.data_as(VP))
    pops = (ctypes.c_int * 512)(); msk = np.zeros(512, np.uint8)
    for layer in (0, 1, L - 1):
        lib.v_pops(layer, pops); want = np.array([int(st[l][layer * A:(layer + 1) * A].sum()) for l in range(512)])
        if not (np.array(pops[:]) == want).all(): return f'populations of layer {layer} wrong'
        for c in (0, 1, 2, 17, want.max(), want.max() + 1, 511, 512):
            lib.v_lt(layer, int(c), msk.ctypes.data_as(VP))
            if not (msk == (want < c)).all(): return f'mask pop < {c} wrong on layer {layer}'
    lib.v_roundtrip(17, 300)
    for lane in range(512):
        lib.v_get(lane, buf.ctypes.data_as(VP)); want = st[17] if lane == 300 else st[lane]
        if not (buf[:L * A] == want[:L * A]).all(): return f'store/load: lane {lane} wrong'
    return None


for spec in LATS:
    hkd, _, nl = spec.partition(':'); H, K, D = map(int, hkd.split(',')); lanes = [0, 200, 511][:int(nl) if nl else 3]
    r = gump(H, K, D, lanes, False)
    print(f'gump on the slab ({H},{K}),(0,{D}) [A = {3 * H * D}]: {GENS} generations x {len(lanes)} lanes against the oracle on its cover: ' + ('ALL EQUAL' if r is None else 'FAILED: ' + r), flush=True)
    ok &= r is None
    r = gump(H, K, D, lanes[:1], True)
    print(f'   negative control (one neighbour replaced): ' + ('NOT DETECTED (bad)' if r is None else 'fails as it must: ' + r), flush=True)
    ok &= r is not None
H, K, D = map(int, LATS[0].partition(':')[0].split(','))
for L in (4, 5, 6):
    r = chain(H, K, D, L, False)
    print(f'skin chain L = {L} on ({H},{K}),(0,{D}): {GENS} generations x 3 lanes, real layers against the oracle fed the same coins: ' + ('ALL EQUAL; coins unbiased, uncorrelated' if r is None else 'FAILED: ' + r), flush=True)
    ok &= r is None
    r = chain(H, K, D, L, True)
    print(f'   negative control (one neighbour of a cell of layer L-1 replaced): ' + ('NOT DETECTED (bad)' if r is None else 'fails as it must: ' + r), flush=True)
    ok &= r is not None
    r = lanetools(H, K, D, L)
    print(f'   lane tools (population counts, masks, store/load): ' + ('OK' if r is None else 'FAILED: ' + r), flush=True)
    ok &= r is None
print('VALIDATION', 'PASSED' if ok else 'FAILED')
sys.exit(0 if ok else 1)
