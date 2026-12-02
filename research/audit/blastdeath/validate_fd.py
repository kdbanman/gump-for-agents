#!/usr/bin/env python3
"""fd.c against reference/oracle.py, with the outside reviewer's harness (research/audit/blastskin/validate.py,
trace_check): the same checks as its items 2, 3 and 3b, run on the fd binary instead of sk.

  python3 research/audit/blastdeath/validate_fd.py            (about a minute)

 - coins off: fd's states = oracle.step's, every cell, 4 hulls, 1,200 generations, R = 9, 11; a swapped neighbour
   entry must fail.
 - coins on: fd's states = oracle.step followed by the coins (U < T) of a re-implemented generator, R = 9 and 11,
   DW = 4, DO = 3 (the chain of the review) and DW = DO = 4; three negative controls must fail.
 - watched face only, coins on the cells of N with a real neighbour (SK_ONLY0, SK_RELEVANT), R = 9, DW = 4, DO = 0.
 - the two constant coins: T = 0 is never alive, T = 65536 always (fd's addition to sk.c), by `trace`.
"""
import os, struct, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'blastskin'))
import validate as V   # noqa: E402   (builds sk if needed; nothing runs on import)
import skgeom          # noqa: E402
SCR = os.path.join(HERE, '..', '..', 'scratch', 'audit_death')
os.makedirs(SCR, exist_ok=True)
FD = os.path.join(SCR, 'fd_validate')     # its own binary: runs in progress keep theirs
subprocess.check_call(['gcc', '-O3', '-march=native', '-o', FD, os.path.join(HERE, 'fd.c'), '-lm'])
V.SK = FD
ok = True
for R in (9, 11):
    ok &= V.trace_check(R, 0, 0, 1200, 1)
ok &= not V.trace_check(11, 0, 0, 1200, 1, neg='nbr')
ok &= V.trace_check(9, 4, 3, 300, 2)
ok &= V.trace_check(11, 4, 3, 300, 3)
ok &= V.trace_check(11, 4, 4, 300, 4, key='orbit')
for neg in ('thr', 'before', 'swapN'):
    ok &= not V.trace_check(11, 4, 3, 60, 5, neg=neg)
ok &= V.trace_check(9, 4, 0, 300, 6, key='orbit', opt=True)
ok &= V.trace_check(11, 4, 3, 200, 7, opt=True)

# constant coins: with T = 0 (65536) every cell of N is dead (alive) after every generation, and the real cells are the
# oracle's with those cells held: checked as "fd with T = 0 == fd with coins off on a vessel whose N cells are outside"
# is not available, so the direct statement is checked: N cells constant, in all four traced hulls.
cells, nb, dep = skgeom.hull(9)
n = len(cells)
vp = skgeom.write_vessel(9, nb, 'v_hull_9')[0]
inN = skgeom.region(dep, 4, 3)
for T, want in ((0, 0), (65536, 1)):
    plan = -np.ones(n, np.int32); plan[inN] = T
    pp = os.path.join(SCR, 'v_const.plan'); skgeom.write_plan(pp, plan)
    ini = os.path.join(SCR, 'v_const.ini'); tr = os.path.join(SCR, 'v_const.tr')
    rng = np.random.default_rng(5)
    live = rng.random((4, n)) < 0.35
    with open(ini, 'w') as f:
        for q in range(4):
            for c in np.nonzero(live[q])[0]:
                f.write(f'{V.TR[q]} {c}\n')
    subprocess.check_call([FD, vp, pp, 'trace', ini, '200', tr, '9'])
    ct = np.unpackbits(np.fromfile(tr, np.uint8).reshape(201, 4, -1), axis=2, bitorder='little')[:, :, :n]
    good = bool((ct[1:, :, inN] == want).all())
    # and the real cells follow the oracle with N held at the constant
    H = 2 * (9 + 6); H += H % 4
    flat = np.array([np.ravel_multi_index(tuple(c + H // 2 for c in p), (H, H, H)) for p in cells])
    m = V.oracle.masks(H)
    for q in range(4):
        g = np.zeros(H ** 3, np.int8); g[flat[live[q]]] = 1; g = g.reshape(H, H, H)
        for t in range(1, 201):
            g = V.oracle.step(g, m); g.reshape(-1)[flat[inN]] = want
            if not (ct[t, q] == g.reshape(-1)[flat]).all():
                good = False; break
    print(f'constant coins T = {T}: N cells always {want} and the real cells equal the oracle with N held, 4 hulls, 200 generations: {"MATCH" if good else "MISMATCH"}')
    ok &= good
print('VALIDATION PASSED' if ok else 'VALIDATION FAILED')
sys.exit(0 if ok else 1)
