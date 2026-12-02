#!/usr/bin/env python3
"""Validate the authors' research/blast/density/nzd.c (unmodified, commit 7c64966) at R = 13 in the configuration of
research/audit/REVIEW-skin-84.md: DW = DO = d (d real layers under every face), NZD_FULL=1 (every cell of N a fresh coin
every generation).

    python3 research/audit/blastskin84/validate84.py [GENS=300]

Builds research/scratch/skin84/libnzd.so (-DLIB) from nzd.c and checks, against reference/oracle.py:
 1. coins off: lanes 0, 37, 511 from 0.35 soups equal oracle.step on every cell for GENS generations at R = 13 (and the
    watched population / empty-face bookkeeping); negative control: one neighbour entry swapped must fail;
 2. the region: for d = 4, 5, 6 the cells of N are exactly {depth >= d under each of the eight faces}, 114 / 36 / 6 cells;
 3. coins on (d = 4, 5, 6): one full-replacement call sets N's cells alive with the bias given (5 sigma), leaves every
    cell outside N alone, and two calls are independent; stepping + full replacement equals oracle.step outside N
    for GENS/2 generations; negative control: the coins read as bias + 0.02 must fail.
The checks are copied from research/blast/density/validate.py (oracle_check, full_check) with DO = DW instead of DO = 3.
"""
import ctypes, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'reference'))
import oracle

GENS = int(sys.argv[1]) if len(sys.argv) > 1 else 300
S = os.path.join(ROOT, 'research', 'scratch', 'skin84'); os.makedirs(S, exist_ok=True)
so = os.path.join(S, 'libnzd.so')
subprocess.check_call(['gcc', '-O3', '-march=native', '-shared', '-fPIC', '-DLIB', '-o', so,
                       os.path.join(ROOT, 'research', 'blast', 'density', 'nzd.c'), '-lm'])
SIG = [np.array((1 - 2 * (f & 1), 1 - 2 * ((f >> 1) & 1), 1 - 2 * ((f >> 2) & 1))) for f in range(8)]
VP = ctypes.c_void_p
R = 13
ok_all = True


def report(name, err, neg=False):
    global ok_all
    if neg:
        print(f'{name} (negative control): ' + ('NOT DETECTED (bad)' if err is None else 'fails as it must: ' + err), flush=True)
        ok_all &= err is not None
    else:
        print(f'{name}: ' + ('OK' if err is None else 'FAILED: ' + err), flush=True)
        ok_all &= err is None


def lib_geom(DW, DO):
    lib = ctypes.CDLL(so)   # a fresh handle shares the globals; geom_init re-allocates
    n = lib.geom_init(R, DW, DO); A = lib.v_A()
    co = np.zeros((n, 3), np.int32); lib.v_coords(co.ctypes.data_as(VP))
    return lib, n, A, co


def hull_masks(co):
    H = 2 * (R + 3); c0 = H // 2; m = oracle.masks(H); ix = tuple((co + c0).T)
    cc = np.indices((H, H, H)) - c0; inside = (m[0] | m[1] | m[2]) & (np.abs(cc).sum(0) <= R)
    return H, m, ix, inside


def oracle_check(swap):
    lib, n, A, co = lib_geom(6, 3)
    H, m, ix, inside = hull_masks(co)
    assert int(inside.sum()) == n == 1386 and inside[ix].all() and A == 84
    faces = [np.where(co @ s == R)[0] for s in SIG]
    if swap:
        i = n // 2; lib.v_swap(i, 5, int((lib.v_nb(i, 5) + 7) % n))
    lanes = [0, 37, 511]; rng = np.random.default_rng(13013)
    lib.v_clear(); xs = []
    for lane in lanes:
        x = (inside & (rng.random((H, H, H)) < 0.35)).astype(np.int8); xs.append(x)
        lib.v_set(lane, np.ascontiguousarray(x[ix].astype(np.uint8)).ctypes.data_as(VP))
    buf = np.zeros(n, np.uint8)
    for g in range(1, GENS + 1):
        lib.v_step()
        for k, lane in enumerate(lanes):
            xs[k] = oracle.step(xs[k], m)
            lib.v_get(lane, buf.ctypes.data_as(VP)); ref = xs[k][ix].astype(np.uint8)
            if not (buf == ref).all():
                return f'state differs at generation {g}, lane {lane} ({int((buf != ref).sum())} cells)'
            if xs[k].sum() != ref.sum():
                return f'oracle has live cells outside the hull at generation {g}'
            if lib.v_pop(lane) != int(ref[:A].sum()):
                return f'watched-face population differs at generation {g}'
            empt = [not ref[faces[f]].any() for f in range(8)]
            if lib.v_od(lane) != int(any(empt[1:])) or lib.v_ndead(lane) != sum(empt):
                return f'empty-face bookkeeping differs at generation {g}'
    print(f'   ({GENS} generations, final live counts {[int(x.sum()) for x in xs]})')
    return None


def region_check(d, want):
    lib, n, A, co = lib_geom(d, d)
    nN = lib.v_nN(); Nc = np.zeros(nN, np.int32); lib.v_ncells(Nc.ctypes.data_as(VP))
    depth = np.stack([(R - co @ s) // 2 for s in SIG])
    ref = np.where((depth >= d).all(0))[0]
    if nN != want or set(Nc.tolist()) != set(ref.tolist()):
        return f'N has {nN} cells, definition {len(ref)}'
    return None


def full_check(d, bias, gens, trials=30, read_as=None):
    lib, n, A, co = lib_geom(d, d)
    lib.set_coin.argtypes = [ctypes.c_int, ctypes.c_double]
    for k in range(1, 30): lib.set_coin(k, bias)
    nN = lib.v_nN(); Nc = np.zeros(nN, np.int32); lib.v_ncells(Nc.ctypes.data_as(VP))
    inN = np.zeros(n, bool); inN[Nc] = True
    p = round(bias * 65536) / 65536
    lib.v_seed(97531); buf = np.zeros(n, np.uint8)
    ones = 0.0; cnt = 0; same = 0.0; both = 0
    for start in (0, 1):
        for t in range(trials):
            st = np.full(n, start, np.uint8); lib.v_clear()
            for lane in range(512): lib.v_set(lane, st.ctypes.data_as(VP))
            lib.v_noise_full(); snap = []
            for lane in range(0, 512, 3):
                lib.v_get(lane, buf.ctypes.data_as(VP))
                if (buf[~inN] != start).any(): return 'a cell outside N changed'
                ones += buf[inN].sum(); cnt += nN; snap.append(buf[inN].copy())
            lib.v_noise_full()
            for k, lane in enumerate(range(0, 512, 3)):
                lib.v_get(lane, buf.ctypes.data_as(VP)); same += (buf[inN] == snap[k]).sum(); both += nN
    q = read_as if read_as is not None else p
    f = ones / cnt; sd = np.sqrt(q * (1 - q) / cnt)
    if abs(f - q) > 5 * sd: return f'share alive {f:.5f}, bias {q:.5f} ({(f - q) / sd:+.1f} sigma)'
    want = q * q + (1 - q) * (1 - q); g = same / both; sd = np.sqrt(want * (1 - want) / both)
    if abs(g - want) > 5 * sd: return f'two calls agree {g:.5f}, independent {want:.5f}'
    msg = f'   d = {d}: share alive {f:.5f} against {q:.5f} ({(f - q) / np.sqrt(q * (1 - q) / cnt):+.2f} sigma, {cnt} coins)'
    H, m, ix, inside = hull_masks(co)
    rng = np.random.default_rng(55 + d); lib.v_clear()
    for lane in (0, 300):
        x = (inside & (rng.random((H, H, H)) < 0.35)).astype(np.int8)
        lib.v_set(lane, np.ascontiguousarray(x[ix].astype(np.uint8)).ctypes.data_as(VP))
    for g in range(gens):
        before = []
        for lane in (0, 300):
            lib.v_get(lane, buf.ctypes.data_as(VP)); x = np.zeros((H, H, H), np.int8); x[ix] = buf
            before.append(oracle.step(x, m)[ix])
        lib.v_step(); lib.v_noise_full()
        for k, lane in enumerate((0, 300)):
            lib.v_get(lane, buf.ctypes.data_as(VP))
            if not (buf[~inN] == before[k][~inN]).all(): return f'outside N the state differs from the oracle at generation {g + 1}'
    if read_as is None: print(msg)
    return None


report('1. coins off, R = 13: nzd = oracle', oracle_check(False))
report('1. one neighbour swapped', oracle_check(True), neg=True)
for d, want in ((4, 114), (5, 36), (6, 6)):
    report(f'2. region d = {d}: N = depth >= {d} under every face, {want} cells', region_check(d, want))
BIAS = {4: 0.4166, 5: 0.4155, 6: 0.41532}
for d in (4, 5, 6):
    report(f'3. full replacement d = {d}, bias {BIAS[d]}', full_check(d, BIAS[d], GENS // 2))
report('3. d = 5 coins read as bias + 0.02', full_check(5, 0.4155, 2, read_as=0.4155 + 0.02), neg=True)
print('ALL OK' if ok_all else 'SOMETHING FAILED')
