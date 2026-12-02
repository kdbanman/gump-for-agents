#!/usr/bin/env python3
"""phase: OUTSIDE the theorem's hypotheses: the other relative phase of store wire and line.

    python3 phase.py            (about 15 s)

Wire and line are two objects of period 2 that do not interact while they stand, so the pair (wire, line) stands at
two relative phases.  call9.json (and the theorem) has the wire as a word of letters and the line as stored, both at
generation 0.  Here the wire is one generation on at generation 0: start = step(S_k) + LINE + CALL.
Result: nothing is released.  At every generation 0..200 the state is the standing store (at its phase) + Lf(t).
k = 1, 2, 3, 5, 8 with cp; k = 3 also with reference/oracle.py's step, every generation 0..120.
"""
import sys
import cp, base
from cp import LINE, CALL, E1

T = cp.Tally()
Lf = base.lf(200)
for k in (1, 2, 3, 5, 8):
    wc, first, last = cp.store(k, 30, 14)
    w1 = cp.step(wc)
    stand = [w1, wc]                                    # the wire's states at generations 0, 1, 0, 1, ..
    x = cp.orbit(w1 | LINE | frozenset(CALL), 200)
    bad = [t for t in range(201) if x[t] != stand[t % 2] | Lf[t]]
    note = ''
    if k == 3:
        b = cp.Box(x[0]); ob = []
        for t in range(121):
            if b.cells() != x[t]:
                ob.append(t); break
            if t < 120:
                b.step()
        bad += ob; note = f'; oracle.step = cp at every generation 0..120: {not ob}'
    T.say(not bad and cp.step(w1) == wc and not any(E1 in s for s in x),
          f'k = {k}: with the wire one generation on, X(t) = [the standing store] + Lf(t) at every generation 0..200: the pair '
          f'passes, E1 is never born, nothing is released{note}')
sys.exit(T.end())
