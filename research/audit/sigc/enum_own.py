#!/usr/bin/env python3
"""An enumeration of the guns of the 3 x 3 tube at a bound C, written for this audit from the definition in
REVIEW-signals-7 section 3 (not from the push's or the review's code), to compare with the list their enumerators give.

    python3 enum_own.py C [--frame 5f|fb] [--compare LIST.json] [--minutes M] [--out F.json]

Unknowns: the cells of the tube 1 <= x+y+z, x-y+z <= 5 on units >= 6 inside the planes x+y-z <= C, x-y-z <= C, at
four generations (cyclic).  Below unit 6 the plain train of the frame ((5f) leaving a gun, (fb) arriving at a
receiving end) at that generation (its four states taken from my
stepper on a ring); everywhere else dead (T2: nothing outside the tube or beyond the planes is ever born).  Rule:
B45/S345 imposed on every unknown cell and on the train's cells of unit 5, at every generation, as a plain truth
table: one clause for every assignment of a cell and its unknown neighbours.  No counter, no auxiliary variable.
Solver: CaDiCaL through pysat; every model is blocked on its generation-0 cells until UNSAT.
"""
import sys, json, time, argparse, itertools
import tube as T, sg36

KS = 6


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('C', type=int); ap.add_argument('--compare'); ap.add_argument('--minutes', type=float, default=20)
    ap.add_argument('--out'); ap.add_argument('--frame', default='5f', help="5f: guns; fb: receiving ends")
    a = ap.parse_args(); t0 = time.time()
    from pysat.solvers import Solver
    P = sg36.train_patterns(a.frame)
    tb3 = [b for b in T.Tube(0, 2).base if T.in_tube(b, 1, 5)]
    region = sorted(c for u in range(KS, KS + 16) for c in (T.tr(b, u) for b in tb3)
                    if c[0] + c[1] - c[2] <= a.C and c[0] - c[1] - c[2] <= a.C)
    var = {(c, t): 1 + i * 4 + t for i, c in enumerate(region) for t in range(4)}
    rset = set(region)

    def lit(c, t):
        """an int variable, or True / False"""
        if not T.in_tube(c, 1, 5):
            return False
        u = T.unit(c)
        if u < KS:
            return T.tr(c, -u) in P[t % 4][u % 2]
        return var[(c, t % 4)] if c in rset else False

    sv = Solver(name='cadical153'); ncl = 0
    targets = region + [T.tr(b, KS - 1) for b in tb3]
    for c in targets:
        for t in range(4):
            xs = [lit(q, t) for q in T.nbrs(c)]
            k0 = sum(1 for x in xs if x is True); vs = [x for x in xs if not isinstance(x, bool)]
            cur, nxt = lit(c, t), lit(c, t + 1)
            for bits in itertools.product((0, 1), repeat=len(vs)):
                cnt = k0 + sum(bits)
                for cv in ((0, 1) if not isinstance(cur, bool) else (int(cur),)):
                    alive = cnt in ((3, 4, 5) if cv else (4, 5))
                    cl = [(-v if b else v) for v, b in zip(vs, bits)]
                    if not isinstance(cur, bool):
                        cl.append(-cur if cv else cur)
                    if isinstance(nxt, bool):
                        if alive == nxt:
                            continue
                    else:
                        cl.append(nxt if alive else -nxt)
                    sv.add_clause(cl); ncl += 1
    print(f'C = {a.C}: {len(region)} unknown cells, {4 * len(region)} variables, {ncl} clauses; {time.time() - t0:.0f} s to build', flush=True)
    sols = []; complete = False
    while time.time() - t0 < 60 * a.minutes:
        if not sv.solve():
            complete = True; break
        m = sv.get_model()
        on = [c for c in region if m[var[(c, 0)] - 1] > 0]
        sols.append(on)
        sv.add_clause([(-var[(c, 0)] if m[var[(c, 0)] - 1] > 0 else var[(c, 0)]) for c in region])
    print(f'{len(sols)} solutions, {"COMPLETE (UNSAT)" if complete else "NOT complete (time)"}; {time.time() - t0:.0f} s', flush=True)
    if a.out:
        json.dump(dict(frame=a.frame, C=a.C, complete=complete, list=[[list(c) for c in s] for s in sols]), open(a.out, 'w'))
    if a.compare:
        d = json.load(open(a.compare))
        A = {frozenset(tuple(c) for c in s) for s in sols}; B = {frozenset(tuple(c) for c in s) for s in d['list']}
        print(f'compared with {a.compare} ({len(B)} entries, complete {d["complete"]}): the same set of caps: {A == B}; only here {len(A - B)}, only there {len(B - A)}')


if __name__ == '__main__':
    main()
