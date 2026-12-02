#!/usr/bin/env python3
"""Validate the edge images of ec.c (research/blast/four). Run validate_base.py first (density's validate.py on ec.c).

    python3 research/blast/four/validate_edge.py [GENS=300]

Reference: a Python step written here from reference/oracle.py's offsets and rule only. For a spec "a-b:c-d:j:jr" a
reader i (depth a..b under the watched face, >= jr under the others) counts, for each neighbour q at depth c..d and
>= j under the other faces, the IMAGE of q instead of its state.
1. One step from random states and random images (3 lanes x 40 draws per spec), every cell, eight specs.
   Negative controls: the reference given another spec; one neighbour swapped in the program.
2. A run of GENS generations with the program's own coin images (source 0): the image is read back and the reference
   steps with it; every cell, every generation. The images' statistics: bias per depth (and per cell with a cell-bias
   table), no image outside the listed cells, successive images and neighbouring cells uncorrelated, NZD_HOLD.
   Negative control: bias + 0.01 must fail.
3. Delay sources: the image of generation t is the real state of t - g (source 1), of t - g_k per cell (source 3), of
   lane - 1 at t - g (source 4), of one common t - g with g in the stated window, varying (source 2).
   Negative control: a delay of 5 checked as 6. NZD_EPOP: the delayed state in the lanes whose population is in the
   window, the current state elsewhere (negative control: the complement).
4. Source 1 with delay 0 prints gump's own BRUTE and REC lines (same seed) for three specs; delay 1 does not.
5. NZD_PROP: the core cells of the chosen depth are set alive (dead) with the stated probability, nothing else
   changes (negative control: another probability).
"""
import ctypes, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
sys.path.insert(0, os.path.join(ROOT, 'reference'))
import oracle

GENS = int(sys.argv[1]) if len(sys.argv) > 1 else 300
S = os.path.join(ROOT, 'research', 'scratch', 'blast', 'four'); os.makedirs(S, exist_ok=True)
so = os.path.join(S, 'libec_e.so'); exe = os.path.join(S, 'ec_val_e')
subprocess.check_call(['gcc', '-O3', '-march=native', '-shared', '-fPIC', '-DLIB', '-o', so, os.path.join(HERE, 'ec.c'), '-lm'])
subprocess.check_call(['gcc', '-O3', '-march=native', '-o', exe, os.path.join(HERE, 'ec.c'), '-lm'])
VP = ctypes.c_void_p
SIG = [np.array((1 - 2 * (f & 1), 1 - 2 * ((f >> 1) & 1), 1 - 2 * ((f >> 2) & 1))) for f in range(8)]
ok_all = True


def report(name, err, neg=False):
    global ok_all
    if neg:
        print(f'{name} (negative control): ' + ('NOT DETECTED (bad)' if err is None else 'fails as it must: ' + err), flush=True)
        ok_all &= err is not None
    else:
        print(f'{name}: ' + ('OK' if err is None else 'FAILED: ' + err), flush=True)
        ok_all &= err is None


class Hull:
    """The program's cell order; everything else from the oracle's offsets."""
    def __init__(self, R, DO=3):
        self.lib = lib = ctypes.CDLL(so)
        lib.set_coin.argtypes = [ctypes.c_int, ctypes.c_double]
        self.R = R; self.n = n = lib.geom_init(R, 4, DO); self.DO = DO
        lib.v_set_cellbias(None); lib.v_epop(0, 0, 0)        # the library is loaded once: clear what an earlier check set
        co = np.zeros((n, 3), np.int32); lib.v_coords(co.ctypes.data_as(VP)); self.co = co
        index = {tuple(p): i for i, p in enumerate(co)}
        assert len(index) == n and all((abs(p).sum() <= R) and ((p % 2).sum() == 1) for p in co)
        cnt = sum(1 for x in range(-R, R + 1) for y in range(-R, R + 1) for z in range(-R, R + 1)
                  if (x % 2) + (y % 2) + (z % 2) == 1 and abs(x) + abs(y) + abs(z) <= R)
        assert cnt == n
        self.nbr = [[index[tuple(p + np.array(o))] for o in oracle.offsets(int(np.argmax(p % 2))) if tuple(p + np.array(o)) in index] for p in co]
        self.dep = (R - co @ SIG[0]) // 2
        self.dmo = np.min([(R - co @ SIG[f]) // 2 for f in range(1, 8)], 0)

    def sel(self, spec):
        """set of (reader, read cell) pairs of a spec string"""
        out = set()
        for item in spec.split(','):
            t = item.split(':'); ra, rb = map(int, t[0].split('-')); ca, cb = map(int, t[1].split('-'))
            j = int(t[2]) if len(t) > 2 else self.DO; jr = int(t[3]) if len(t) > 3 else 0
            for i in range(self.n):
                if not (ra <= self.dep[i] <= rb and self.dmo[i] >= jr): continue
                for q in self.nbr[i]:
                    if ca <= self.dep[q] <= cb and self.dmo[q] >= j: out.add((i, q))
        return out

    def step(self, st, img, pairs):
        new = np.zeros_like(st)
        for i in range(self.n):
            c = sum(int(img[q]) if (i, q) in pairs else int(st[q]) for q in self.nbr[i])
            new[i] = (c in oracle.BIRTH) if st[i] == 0 else (c in oracle.SURVIVE)
        return new

    def program_spec(self, spec):
        lib = self.lib; lib.v_edge_reset()
        for item in spec.split(','):
            t = item.split(':'); ra, rb = map(int, t[0].split('-')); ca, cb = map(int, t[1].split('-'))
            j = int(t[2]) if len(t) > 2 else self.DO; jr = int(t[3]) if len(t) > 3 else 0
            lib.edge_add(ra, rb, ca, cb, j, jr)


def u8(x): return np.ascontiguousarray(x.astype(np.uint8)).ctypes.data_as(VP)


def one_step_check(R, spec, ref_spec=None, swap=False, draws=40):
    h = Hull(R); lib = h.lib; h.program_spec(spec); lib.v_edge_cfg(0, 1, 0, 1, 1); lib.v_edge_finish()
    pairs = h.sel(ref_spec or spec)
    if not pairs: return 'empty spec'
    if swap:
        i = h.n // 2; lib.v_swap(i, 5, int((lib.v_nb(i, 5) + 7) % h.n))
    rng = np.random.default_rng(hash((R, spec)) % 2**32); buf = np.zeros(h.n, np.uint8); lanes = [0, 37, 511]
    for d in range(draws):
        lib.v_clear(); sts = []; ims = []
        for lane in lanes:
            st = (rng.random(h.n) < 0.42).astype(np.uint8); im = (rng.random(h.n) < 0.5).astype(np.uint8)
            lib.v_set(lane, u8(st)); lib.v_set_img(lane, u8(im)); sts.append(st); ims.append(im)
        lib.v_step_only()
        for k, lane in enumerate(lanes):
            lib.v_get(lane, buf.ctypes.data_as(VP)); ref = h.step(sts[k], ims[k], pairs)
            if not (buf == ref).all():
                return f'draw {d}, lane {lane}: {int((buf != ref).sum())} cells differ'
    return None


def coin_run_check(R, spec, biases, gens, cellbias=False, read_shift=0.0, hold=1):
    h = Hull(R); lib = h.lib
    for d, p in biases.items(): lib.set_coin(d, p)
    rng = np.random.default_rng(77)
    cb = None
    if cellbias:
        cb = 0.2 + 0.6 * rng.random(h.n); lib.v_set_cellbias(cb.ctypes.data_as(VP))
    h.program_spec(spec); lib.v_edge_cfg(0, hold, 0, 1, 1); lib.v_edge_finish(); lib.v_seed(4242)
    pairs = h.sel(spec); read = sorted({q for _, q in pairs})
    ncc = lib.v_ncc(); cc = np.zeros(ncc, np.int32); lib.v_cclist(cc.ctypes.data_as(VP))
    if sorted(cc.tolist()) != read: return 'the image cells are not the cells the spec reads'
    lanes = [0, 37, 511]; lib.v_clear(); sts = []
    for lane in lanes:
        st = (rng.random(h.n) < 0.35).astype(np.uint8); lib.v_set(lane, u8(st)); sts.append(st)
    buf = np.zeros(h.n, np.uint8); im = np.zeros(h.n, np.uint8)
    ones = np.zeros(h.n); prev = None; same = 0; pairs11 = 0; nbsame = 0; tot = 0; changes = []
    statl = list(range(0, 512, 5))
    for g in range(gens):
        lib.v_edge_image()
        allim = []
        for lane in statl:
            lib.v_get_img(lane, im.ctypes.data_as(VP)); allim.append(im.copy())
        allim = np.array(allim)
        if allim[:, [i for i in range(h.n) if i not in set(read)]].any(): return 'an image outside the listed cells'
        ones += allim.sum(0); tot += len(statl)
        if prev is not None:
            same += (allim[:, read] == prev[:, read]).mean(); changes.append(bool((allim != prev).any()))
        prev = allim
        a_, b_ = read[0], read[1]
        nbsame += (allim[:, a_] == allim[:, b_]).mean()
        if g < min(gens, 120):
            lib.v_step_only()
            for k, lane in enumerate(lanes):
                lib.v_get_img(lane, im.ctypes.data_as(VP))
                sts[k] = h.step(sts[k], im, pairs); lib.v_get(lane, buf.ctypes.data_as(VP))
                if not (buf == sts[k]).all(): return f'generation {g}, lane {lane}: the run differs from the reference'
    if hold > 1:
        want = [((g + 1) % hold) == 0 for g in range(gens - 1)]
        return None if changes == want else 'the image does not change exactly every HOLD generations'
    for d in sorted(set(h.dep[read])):
        cells = [q for q in read if h.dep[q] == d]
        for q in (cells if cellbias else [None]):
            grp = [q] if cellbias else cells
            p = (cb[q] if cellbias else biases.get(d, 0.5)); p = round(p * 65536) / 65536 + read_shift
            f = ones[grp].sum() / (tot * len(grp)); sd = np.sqrt(p * (1 - p) / (tot * len(grp)))
            if abs(f - p) > 5 * sd: return f'depth {d} cell {q}: image density {f:.5f}, expected {p:.5f} +- {sd:.5f}'
    # successive images: P(same) = sum over cells of p^2 + (1-p)^2
    pv = np.array([(cb[q] if cellbias else biases.get(int(h.dep[q]), 0.5)) for q in read])
    want = (pv ** 2 + (1 - pv) ** 2).mean(); got = same / (gens - 1); sd = 0.5 / np.sqrt((gens - 1) * len(statl) * len(read))
    if abs(got - want) > 6 * sd: return f'successive images agree on {got:.5f} of cells, independent {want:.5f} +- {sd:.5f}'
    pa, pb = pv[0], pv[1]; want = pa * pb + (1 - pa) * (1 - pb); got = nbsame / gens; sd = 0.5 / np.sqrt(gens * len(statl))
    if abs(got - want) > 6 * sd: return f'two image cells agree {got:.5f}, independent {want:.5f} +- {sd:.5f}'
    return None


def delay_check(R, spec, src, delay, span, stride, gens, check_delay=None):
    h = Hull(R); lib = h.lib; h.program_spec(spec); lib.v_edge_cfg(src, 1, delay, span, stride); lib.v_edge_finish(); lib.v_seed(99)
    if check_delay is not None: delay = check_delay
    lib.v_clear()
    for lane in range(512): lib.v_soup(lane)
    ncc = lib.v_ncc(); cc = np.zeros(ncc, np.int32); lib.v_cclist(cc.ctypes.data_as(VP))
    lanes = [0, 1, 37, 38, 63, 64]; hist = []; buf = np.zeros(h.n, np.uint8); gs = []
    for t in range(gens):
        cur = []
        for lane in lanes:
            lib.v_get(lane, buf.ctypes.data_as(VP)); cur.append(buf.copy())
        hist.append(np.array(cur))
        lib.v_edge_image()
        img = []
        for lane in lanes:
            lib.v_get_img(lane, buf.ctypes.data_as(VP)); img.append(buf.copy())
        img = np.array(img)
        if t >= delay + span:
            if src == 1:
                if not (img[:, cc] == hist[t - delay][:, cc]).all(): return f'generation {t}: image is not the state {delay} generations ago'
            elif src == 3:
                for k, c in enumerate(cc):
                    g = delay + (k * stride) % span
                    if not (img[:, c] == hist[t - g][:, c]).all(): return f'generation {t}: cell {c} is not its state {g} generations ago'
            elif src == 4:
                for a_, b_ in ((1, 0), (3, 2), (5, 4), (0, None)):     # lanes 1 <- 0, 38 <- 37, 64 <- 63 (must fail: other word)
                    if b_ is None: continue
                    eq = (img[a_, cc] == hist[t - delay][b_, cc]).all()
                    if (a_, b_) == (5, 4):
                        if eq and hist[t - delay][b_, cc].any(): pass     # lane 64 takes lane 127, not 63: equality only by chance
                    elif not eq: return f'generation {t}: lane image is not the neighbouring lane\'s state'
                if (img[1, cc] == hist[t - delay][1, cc]).all() and t > 50 and hist[t - delay][1, cc].any() and not (hist[t - delay][0, cc] == hist[t - delay][1, cc]).all():
                    return 'the image is the lane\'s own state'
            elif src == 2:
                found = [g for g in range(delay, delay + span) if (img[:, cc] == hist[t - g][:, cc]).all()]
                if not found: return f'generation {t}: the image is no single past state in the window'
                gs.append(found[0])
        lib.v_step_only()
    if src == 2 and len(set(gs)) < min(span, 8): return f'the random delay takes only {len(set(gs))} values'
    return None


def epop_check(R, spec, delay, lo, hi, gens, wrong=False):
    """source 1 with NZD_EPOP: lanes whose population is in lo..hi get the delayed state, the others the current one"""
    h = Hull(R); lib = h.lib; h.program_spec(spec); lib.v_edge_cfg(1, 1, delay, 1, 1); lib.v_edge_finish(); lib.v_seed(98)
    lib.v_clear()
    for lane in range(512): lib.v_soup(lane)
    ncc = lib.v_ncc(); cc = np.zeros(ncc, np.int32); lib.v_cclist(cc.ctypes.data_as(VP)); lib.v_epop(1, lo, hi)
    lanes = [0, 1, 37, 38, 63, 64, 300, 511]; hist = []; buf = np.zeros(h.n, np.uint8); rng = np.random.default_rng(5); seen = [0, 0]
    for t in range(gens):
        cur = []
        for lane in lanes:
            lib.v_get(lane, buf.ctypes.data_as(VP)); cur.append(buf.copy())
        hist.append(np.array(cur))
        pops = rng.integers(0, 46, 512)
        for lane in range(512): lib.v_set_pop(lane, int(pops[lane]))
        lib.v_edge_image()
        for k, lane in enumerate(lanes):
            lib.v_get_img(lane, buf.ctypes.data_as(VP))
            inside = (lo <= pops[lane] <= hi) != wrong
            if t >= delay:
                want = hist[t - delay][k] if inside else hist[t][k]; seen[int(inside)] += 1
                if not (buf[cc] == want[cc]).all(): return f'generation {t}, lane {lane}, population {pops[lane]}: wrong image'
        lib.v_step_only()
    return None if min(seen) > 20 else 'too few cases'


def prop_check(R, j, eps, mode, read_eps=None, trials=30):
    """NZD_PROP: from all-dead (mode 1) or all-alive (mode 0) the core cells of depth j change with probability eps, nothing else changes"""
    h = Hull(R); lib = h.lib; lib.v_prop.argtypes = [ctypes.c_int, ctypes.c_double, ctypes.c_int]; lib.v_seed(321); lib.v_prop(j, eps, mode)
    core = (h.dep == j) & (h.dmo >= h.DO); buf = np.zeros(h.n, np.uint8); hits = 0; nl = 0
    for t in range(trials):
        st = np.full(h.n, 1 - mode, np.uint8)
        for lane in range(0, 512, 3): lib.v_set(lane, u8(st))
        lib.v_prop_apply()
        for lane in range(0, 512, 3):
            lib.v_get(lane, buf.ctypes.data_as(VP))
            if (buf[~core] != 1 - mode).any(): lib.v_prop(-1, 0.0, 1); return 'a cell outside the core of the layer changed'
            hits += int((buf[core] == mode).sum()); nl += int(core.sum())
    lib.v_prop(-1, 0.0, 1)
    q = round((read_eps or eps) * 65536) / 65536; f = hits / nl; sd = np.sqrt(q * (1 - q) / nl)
    return None if abs(f - q) < 5 * sd else f'share changed {f:.5f}, expected {q:.5f} +- {sd:.5f}'


def brute(env, args):
    e = dict(os.environ); e.update(env)
    return [l for l in subprocess.check_output([exe] + [str(a) for a in args], env=e).decode().splitlines() if not l.startswith('EDGE')]


SPECS = ['0-99:3-99', '0-99:4-99', '0-2:3-3', '1-1:3-3', '2-2:4-4', '0-99:2-2', '3-99:0-2:0', '0-2:3-99,3-3:1-2:0:3']
for spec in SPECS:
    report(f'1. one step, R = 9, spec {spec}', one_step_check(9, spec))
report('1. one step, R = 11, spec 0-2:3-99', one_step_check(11, '0-2:3-99', draws=10))
report('1. reference given 0-2:3-3 for program 0-2:3-99', one_step_check(9, '0-2:3-99', ref_spec='0-2:3-3'), neg=True)
report('1. reference given 0-99:3-99:2 for program 0-99:3-99', one_step_check(9, '0-99:3-99', ref_spec='0-99:3-99:2'), neg=True)
report('1. one neighbour swapped', one_step_check(9, '0-99:3-99', swap=True), neg=True)
B9 = {1: 0.42799, 2: 0.41040, 3: 0.41451, 4: 0.41679, 5: 0.41679, 6: 0.41451}
report(f'2. coin images, 0-99:3-99, biases by depth, {GENS} generations', coin_run_check(9, '0-99:3-99', B9, GENS))
report('2. coin images, 0-2:3-99,3-99:0-2:0, a bias per cell', coin_run_check(9, '0-2:3-99,3-99:0-2:0', B9, GENS, cellbias=True))
report('2. coin images, biases 0.1 / 0.9 / 0.3 by depth', coin_run_check(9, '0-99:1-3', {1: 0.1, 2: 0.9, 3: 0.3}, GENS))
report('2. coin images checked against bias + 0.01', coin_run_check(9, '0-99:3-99', B9, GENS, read_shift=0.01), neg=True)
report('2. NZD_HOLD = 3', coin_run_check(9, '0-99:3-99', B9, 60, hold=3))
report('3. source 1, delay 5', delay_check(9, '0-2:3-99', 1, 5, 1, 1, 80))
report('3. source 1, delay 64', delay_check(9, '0-2:3-99', 1, 64, 1, 1, 160))
report('3. source 3, delays 8 + (37 k mod 16)', delay_check(9, '0-2:3-99', 3, 8, 16, 37, 80))
report('3. source 4 (the neighbouring lane), delay 0', delay_check(9, '0-2:3-99', 4, 0, 1, 1, 80))
report('3. source 4, delay 3', delay_check(9, '0-2:3-99', 4, 3, 1, 1, 80))
report('3. source 2, delay 4..19', delay_check(9, '0-2:3-99', 2, 4, 16, 1, 120))
report('3. source 1, delay 5 checked as delay 6', delay_check(9, '0-2:3-99', 1, 5, 1, 1, 80, check_delay=6), neg=True)
report('3. NZD_EPOP 0-15 on source 1, delay 3', epop_check(9, '0-2:3-99', 3, 0, 15, 80))
report('3. NZD_EPOP 16-99 on source 1, delay 3', epop_check(9, '0-2:3-99', 3, 16, 99, 80))
report('3. NZD_EPOP 0-15 checked as its complement', epop_check(9, '0-2:3-99', 3, 0, 15, 80, wrong=True), neg=True)
report('5. NZD_PROP 3:0.02:1 (set alive)', prop_check(9, 3, 0.02, 1))
report('5. NZD_PROP 1:0.05:0 (set dead)', prop_check(9, 1, 0.05, 0))
report('5. NZD_PROP 0.02 checked as 0.03', prop_check(9, 3, 0.02, 1, read_eps=0.03), neg=True)
g0 = brute({}, [9, 'brute', 777, 20000, 0, 4, 3])
for spec in ('0-99:3-99', '0-2:3-3', '3-99:0-2:0'):
    report(f'4. source 1, delay 0, spec {spec}: gump\'s own lines', None if brute({'NZD_EDGE': spec, 'NZD_ESRC': '1', 'NZD_DELAY': '0'}, [9, 'brute', 777, 20000, 0, 4, 3]) == g0 else 'lines differ')
report('4. source 1, delay 1', None if brute({'NZD_EDGE': '0-2:3-99', 'NZD_ESRC': '1', 'NZD_DELAY': '1'}, [9, 'brute', 777, 20000, 0, 4, 3]) == g0 else 'lines differ', neg=True)
print('EDGE VALIDATION', 'PASSED' if ok_all else 'FAILED')
sys.exit(0 if ok_all else 1)
