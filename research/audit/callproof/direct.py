#!/usr/bin/env python3
"""direct: the whole call, run directly, compared with the law at every generation.

    python3 direct.py [--k 13,14,...] [--orc] [--nR 14] [--extra 40]

For each k: the capped wire 7^nL d^k f 7^nR (first d at unit w = c + 1; nL chosen so that the leading pulse stays 10
units from the left cap's collar to the last generation T = 2k + 34 + extra), the line of call9.json and the two cells
of the CALL in the state of generation 0.  Checked:
  (a)  X_k(t) = V_k(t) + Lf(t), disjoint, at every generation 0..T;
  (b)  at an even t <= T the whole state is [capped plain wire with k units b at c + 3 - (t - 28)/2 + 2j, j < k] + Lf(t)
       exactly when t >= 2k + 34; and it is that wire + the LINE AT REST exactly when t >= max(2k + 34, 42)
       (for k = 1, 2, 3 the train is exact at 36, 38, 40 while the pair is still on the line);
  W    V_k(t) is a word over {7, b} on every unit <= c + 5 at every even t in 44..T;
  the four end units of the wire on both sides are those of the standing object at every generation.
Stepper: cp.py (checked against the oracle by check_stepper.py).  With --orc the run of X_k is ALSO made by
reference/oracle.py's step on an array in which nothing wraps (cp.Box) and compared with cp at every generation.
"""
import sys, time
import cp
from cp import C, W, E1, T0, LINE, CALL, lead
import base

T = cp.Tally()


def one(k, orc=False, nR=14, extra=40):
    t0 = time.time()
    tend = 2 * k + 34 + extra
    nL = (tend - 28) // 2 + 14
    x, cx, first, last = base.vrun(k, tend, nL=nL, nR=nR, line=True)
    v, cv, _, _ = base.vrun(k, tend, nL=nL, nR=nR)
    Lf = base.lf(max(200, tend))
    a_bad = [t for t in range(tend + 1) if x[t] != v[t] | Lf[t] or (v[t] & Lf[t])]
    fin = []; fin2 = []
    for t in range(0, tend + 1, 2):
        tr = base.train_at(k, t, first, last)
        if tr is not None and x[t] == tr | Lf[t]:
            fin.append(t)
        if tr is not None and x[t] == tr | LINE:
            fin2.append(t)
    wk = [t for t in range(44, tend + 1, 2) if cp.tape_letters(v[t], first + 4, C + 5) is None]
    note = ''
    ok = not a_bad and fin == list(range(2 * k + 34, tend + 1, 2)) and fin2 == list(range(max(2 * k + 34, 42), tend + 1, 2)) and not wk and cx and cv
    if orc:
        b = cp.Box(x[0]); obad = []
        for t in range(tend + 1):
            if b.cells() != x[t]:
                obad.append(t); break
            if t < tend:
                b.step()
        ok &= not obad
        note = f'; reference/oracle.py step on array {b.shape} = cp at every generation: {not obad}'
    T.say(ok, f'k = {k} (7^{nL} d^{k} f 7^{nR}, {len(x[0])} cells, T = {tend}): (a) at every generation: {not a_bad}; exact train + Lf(t) at even t = '
          f'{fin[0] if fin else None}..{fin[-1] if fin else None} (2k + 34 = {2 * k + 34}) and at no earlier even t: {fin == list(range(2 * k + 34, tend + 1, 2))}; '
          f'exact train + line at rest from {fin2[0] if fin2 else None}; '
          f'W(k) on 44..T: {not wk}; end units standing: {cx and cv}{note}; {time.time() - t0:.1f} s')


if __name__ == '__main__':
    a = sys.argv[1:]
    ks = [int(s) for s in a[a.index('--k') + 1].split(',')] if '--k' in a else list(range(1, 65)) + [80, 100, 128]
    nR = int(a[a.index('--nR') + 1]) if '--nR' in a else 14
    extra = int(a[a.index('--extra') + 1]) if '--extra' in a else 40
    t0 = time.time()
    for k in ks:
        one(k, orc='--orc' in a, nR=nR, extra=extra)
    print(f'{time.time() - t0:.0f} s')
    sys.exit(T.end())
