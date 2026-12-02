#!/usr/bin/env python3
"""Validate toy4.c (the 2D relative with coin rows) against a numpy step written here from the rule's definition
(research/toy2d/README.md: B34/S234 on the cross (+-1,0), (+-2,0), (0,+-1), (0,+-2); strip periodic in x, rows
outside dead).

    python3 research/blast/four/validate_toy.py [GENS=300]

1. No coins: 3 lanes x GENS generations, every cell, on strips 20 x 16, 12 x 8, 16 x 6. Negative control: one
   neighbour read from x + 3 instead of x + 2.
2. Coins: from all-dead and all-alive states the coin rows take their bias (5 sigma) and no other row changes; two
   successive calls agree as independent draws do. Negative control: bias 0.42 checked as 0.40.
3. Chain: with rows >= d coins, step then coins, GENS generations: the real rows follow the reference stepped from
   the program's own previous state (coins included).
"""
import ctypes, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(HERE, '..', '..', 'scratch', 'blast', 'four'); os.makedirs(S, exist_ok=True)
so = os.path.join(S, 'libtoy4.so')
subprocess.check_call(['gcc', '-O3', '-march=native', '-shared', '-fPIC', '-DLIB', '-o', so, os.path.join(HERE, 'toy4.c'), '-lm'])
GENS = int(sys.argv[1]) if len(sys.argv) > 1 else 300
VP = ctypes.c_void_p; ok_all = True


def report(name, err, neg=False):
    global ok_all
    if neg:
        print(f'{name} (negative control): ' + ('NOT DETECTED (bad)' if err is None else 'fails as it must: ' + err), flush=True); ok_all &= err is not None
    else:
        print(f'{name}: ' + ('OK' if err is None else 'FAILED: ' + err), flush=True); ok_all &= err is None


def ref_step(x):                      # x[y, x], rows outside dead, periodic in x
    Y, X = x.shape; p = np.zeros((Y + 4, X), np.int16); p[2:-2] = x
    n = np.roll(p, 1, 1) + np.roll(p, -1, 1) + np.roll(p, 2, 1) + np.roll(p, -2, 1)
    n = n[2:-2] + p[1:-3] + p[3:-1] + p[0:-4] + p[4:]
    return np.where(x == 1, (n >= 2) & (n <= 4), (n == 3) | (n == 4)).astype(np.uint8)


def lib_for(X, Y):
    lib = ctypes.CDLL(so); lib.v_setcoin.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_double]
    lib.toy_init(X, Y); lib.v_negctl(0); lib.v_seed(1234 + X + Y); return lib


def u8(a): return np.ascontiguousarray(a.astype(np.uint8)).ctypes.data_as(VP)


def plain(X, Y, neg=False):
    lib = lib_for(X, Y); lib.v_negctl(1 if neg else 0); rng = np.random.default_rng(X * 100 + Y); lanes = [0, 37, 511]; xs = []
    for l in lanes:
        x = (rng.random((Y, X)) < 0.4).astype(np.uint8); xs.append(x); lib.v_set(l, u8(x))
    buf = np.zeros(X * Y, np.uint8)
    for g in range(1, GENS + 1):
        lib.v_step()
        for k, l in enumerate(lanes):
            xs[k] = ref_step(xs[k]); lib.v_get(l, buf.ctypes.data_as(VP))
            if not (buf.reshape(Y, X) == xs[k]).all(): return f'generation {g}, lane {l}: {(buf.reshape(Y, X) != xs[k]).sum()} cells differ'
        if g == GENS and not any(x.any() for x in xs): return 'every lane died: nothing was tested'
    return None


def coin_check(X, Y, bias, read_as=None, trials=40):
    lib = lib_for(X, Y)
    for r, p in bias.items(): lib.v_setcoin(r, 1, p)
    buf = np.zeros(X * Y, np.uint8); tot = np.zeros((2, Y)); n = 0; same = 0; prev = None
    for start in (0, 1):
        for t in range(trials):
            st = np.full((Y, X), start, np.uint8)
            for l in range(0, 512, 9): lib.v_set(l, u8(st))
            lib.v_coins(); cur = []
            for l in range(0, 512, 9):
                lib.v_get(l, buf.ctypes.data_as(VP)); x = buf.reshape(Y, X).copy(); cur.append(x)
                for r in range(Y):
                    if r not in bias and (x[r] != start).any(): return f'row {r} changed'
                tot[start] += x.mean(1)
            cur = np.array(cur)
            if prev is not None and start == 1: same += (cur[:, sorted(bias)] == prev[:, sorted(bias)]).mean()
            prev = cur; n += len(cur) if start == 0 else 0
    nl = len(range(0, 512, 9)) * trials
    for r, p in bias.items():
        q = round((read_as or bias)[r] * 65536) / 65536; sd = np.sqrt(q * (1 - q) / (nl * X))
        for start in (0, 1):
            f = tot[start][r] / nl
            if abs(f - q) > 5 * sd: return f'row {r} from all-{"alive" if start else "dead"}: density {f:.5f}, bias {q:.5f} +- {sd:.5f}'
    pv = np.array([bias[r] for r in sorted(bias)]); want = (pv ** 2 + (1 - pv) ** 2).mean(); got = same / trials        # the all-alive pass compares `trials` pairs of successive draws
    if abs(got - want) > 6 * 0.5 / np.sqrt(trials * 57 * X * len(bias)): return f'successive draws agree {got:.4f}, independent {want:.4f}'
    return None


def chain(X, Y, d):
    lib = lib_for(X, Y)
    for r in range(d, Y): lib.v_setcoin(r, 1, 0.37)
    rng = np.random.default_rng(5); lanes = [0, 37, 511]; buf = np.zeros(X * Y, np.uint8); cur = []
    for l in lanes:
        x = (rng.random((Y, X)) < 0.4).astype(np.uint8); cur.append(x); lib.v_set(l, u8(x))
    alive = 0
    for g in range(1, GENS + 1):
        lib.v_step(); lib.v_coins()
        for k, l in enumerate(lanes):
            want = ref_step(cur[k]); lib.v_get(l, buf.ctypes.data_as(VP)); got = buf.reshape(Y, X).copy()
            if not (got[:d] == want[:d]).all(): return f'generation {g}, lane {l}: real rows differ'
            cur[k] = got; alive += int(got[:d].any())
    return None if alive > GENS else 'the real rows died early: little was tested'


for X, Y in ((20, 16), (12, 8), (16, 6)):
    report(f'1. strip {X} x {Y}, {GENS} generations x 3 lanes', plain(X, Y))
report('1. one neighbour read from x + 3', plain(20, 16, neg=True), neg=True)
report('2. coin rows 3 (0.2), 5 (0.42), 9 (0.7)', coin_check(20, 12, {3: 0.2, 5: 0.42, 9: 0.7}))
report('2. bias 0.42 checked as 0.40', coin_check(20, 12, {5: 0.42}, read_as={5: 0.40}), neg=True)
for d in (1, 3, 4):
    report(f'3. chain, rows >= {d} coins, strip 20 x 8', chain(20, 8, d))
print('TOY VALIDATION', 'PASSED' if ok_all else 'FAILED')
sys.exit(0 if ok_all else 1)
