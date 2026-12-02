#!/usr/bin/env python3
"""base: the finite facts the proof of the call law rests on, re-derived with cp.py's stepper (not proof9.py's).

    python3 base.py [S A B C D E F G H]        (all parts by default; about 15 s)

Notation as in REVIEW-call-proof.md: c = 35 the crossing unit, w = c + 1, V_k = the capped wire 7^nL d^k f 7^nR alone
with E1 = (71, 2, -70) made live in the state of generation 29, Lf = the line alone with the two cells of the CALL in
the state of generation 0, X_k = wire + line + CALL, lead(t) = c + 3 - (t - 28)/2, tau = one unit towards +v.

S  standing.  The capped stores d^k f, k = 1..6, and the line have period exactly 2; the runs of five letters of
   7^inf d^k f 7^inf for every k (enumerated to k = 40) all occur inside those six capped words.  [lemma S]
A  tape.  For each of the 512 words over {7, b} on nine units of a capped plain wire: two generations later the whole
   state is the capped wire with the word one unit towards -v.  Also the ring of 32 units with every run of five
   (torus mode, side 64), 40 moves.  [tape theorem base; a different finite fact from proof9's ring alone]
B  line.  Lf is the line at rest from generation 41 (even generations: from 42); Lam = cells ever live in Lf; none in the tube; Q = cells with a
   closed neighbour in Lam and one in the tube; the units in which closed neighbourhoods of Q meet the tube.
C  lemma T.  512 words on units c-3..c+5 of a capped plain wire with the line at rest: after one and after two
   generations the state is the union of the wire alone and the line alone.
D  V_k direct, k = 1..KD (default 20): standing to 28; the train exactly at every even t from 2k + 34 to TEND and at no
   earlier even t; W(k) at every even t >= 44; the four end units as in the standing object at every generation.
E  the seam.  My own search for a path m(t), t = 31..TEND, in V_12 with the conditions of H(12); the smallest K0 for
   which a path with the conditions of H(K0) exists in V_K0; V_12 glued along the path = V_13 at every generation;
   the path is a seam of V_k for k = 13..KD as the induction says; continuation after TEND at both parities.
F  X_k(t) = V_k(t) + Lf(t), disjoint, t = 0..46, k = 1..18; E1 is born by the rule at generation 29 and V_k(t) = V_18(t)
   on units <= c + 3 for t <= 43 (k = 19..24, direct, although it is the speed limit).
G  the collar argument's own premise: units first+1..first+3 and last-3..last-1 of the standing capped object are
   those of plain wire at both phases.
H  the induction step at every k = 12..40 (not only at 12): the review's path, continued, is a seam of V_k and V_k
   glued along it is V_(k+1), every generation 31..2k + 60.
"""
import sys, time, itertools
import cp
from cp import C, W, E1, T0, LINE, CALL, lead

T = cp.Tally()
TEND = 124
KD = 20
K0 = 12
NL, NR = 62, 14


def vrun(k, tend=TEND, nL=NL, nR=NR, line=False):
    """states 0..tend of V_k (line=False) or X_k (line=True) on the capped wire; whether the four end units on both
    sides were those of the undisturbed object at every generation; first, last"""
    wc, first, last = cp.store(k, nL, nR)
    if line:
        lf()                                   # sets LINE_ALL, the cells ever live in Lf (taken out of the collar test)
        start = wc | LINE | frozenset(CALL)
        out = cp.orbit(start, tend)
    else:
        out = cp.orbit(wc, tend, events={T0: [E1]})
    s1 = cp.step(wc)
    stand = [wc, s1]
    collar = all(not any(cp.unit(q) <= first + 3 or cp.unit(q) >= last - 3
                         for q in ((x - LINE_ALL) if line else x) ^ stand[t % 2]) for t, x in enumerate(out))
    return out, collar, first, last


_LF = None
LINE_ALL = frozenset()


def lf(tend=200):
    global _LF, LINE_ALL
    if _LF is None or len(_LF) <= tend:
        _LF = cp.orbit(LINE | frozenset(CALL), tend)
        LINE_ALL = frozenset().union(*_LF)
    return _LF


THEIR_PATH = ('3 3 2 1 1 0 0 0 0 1 1 2 2 3 2 1 0 -1 -2 -3 -4 -5 -6 -7 -8 -9 -10 -11 -11 -12 -12 -13 -13 -14 -14 -15 -15 -16 -16 '
              '-17 -17 -18 -18 -19 -19 -20 -20 -21 -21 -22 -22 -23 -23 -24 -24 -25 -25 -26 -26 -27 -27 -28 -28 -29 -29 -30 -30 '
              '-31 -31 -32 -32 -33 -33 -34 -34 -35 -35 -36 -36 -37 -37 -38 -38 -39 -39 -40 -40 -41 -41 -42 -42 -43 -43 -43')

_V = {}


def V(k):
    if k not in _V:
        _V[k] = vrun(k)
    return _V[k]


def part_S():
    words = {}
    ok = True
    for k in range(1, 7):
        word = '7' * 8 + 'd' * k + 'f' + '7' * 8
        s0 = cp.wire(word, 0)
        s1 = cp.step(s0); s2 = cp.step(s1)
        ok &= s2 == s0 and s1 != s0
        words[k] = word
    have = {wd[i:i + 5] for wd in words.values() for i in range(len(wd) - 4)}
    need = set()
    for k in range(1, 41):
        inf = '7' * 6 + 'd' * k + 'f' + '7' * 6
        need |= {inf[i:i + 5] for i in range(len(inf) - 4)}
    l1 = cp.step(LINE); l2 = cp.step(l1)
    T.say(ok and need <= have and l2 == LINE and l1 != LINE,
          f'S  the capped stores 7^8 d^k f 7^8, k = 1..6, have period exactly 2; the {len(need)} runs of five letters of '
          f'7^inf d^k f 7^inf, k = 1..40, all occur in those six words ({len(have)} runs); the line alone has period exactly 2')


def part_A():
    t0 = time.time(); bad = []
    for bits in itertools.product('7b', repeat=9):
        wd = ''.join(bits)
        s = cp.wire('7' * 8 + wd + '7' * 8, 0)
        want = cp.wire('7' * 7 + wd + '7' * 9, 0)
        if cp.step(cp.step(s)) != want:
            bad.append(wd)
    T.say(not bad, f'A  tape, capped: each of the 512 words over {{7, b}} on nine units (7^8 before and after, caps) is two '
          f'generations later the same capped wire with the word one unit towards -v, whole state; exceptions {bad[:5]} ({len(bad)})')
    seq = '00000100011001010011101011011111'
    word = ''.join('7b'[int(ch)] for ch in seq)
    runs5 = {(word + word)[i:i + 5] for i in range(32)}
    H = 64
    ring = frozenset((q[0] % H, q[1] % H, q[2] % H) for q in cp.wire(word, 0, caps=False))
    k = cp.keys_of(ring); ok = len(runs5) == 32 and len(ring) == 32 * 5
    for j in range(1, 41):
        k = cp.step_keys(cp.step_keys(k, H), H)
        ok &= cp.cells_of(k) == frozenset(((q[0] - 2 * j) % H, q[1] % H, (q[2] + 2 * j) % H) for q in ring)
    T.say(ok, f'A  tape, ring: 32 units with all 32 runs of five over {{7, b}} on a cubic torus of side 64 (cp torus mode) '
          f'move one unit towards -v every 2 generations, 40 times; {time.time() - t0:.0f} s')


def part_B():
    o = lf(200)
    rest = next(t for t in range(len(o)) if o[t] == LINE)
    l1 = cp.step(LINE)
    ok_rest = all(o[t] == (LINE, l1)[t % 2] for t in range(41, 201)) and o[40] != LINE
    lam = frozenset().union(*o)
    Q = {q for p in lam for q in [p] + cp.nbrs(p) if any(cp.in_tube(n) for n in [q] + cp.nbrs(q))}
    U = sorted({cp.unit(n) for q in Q for n in [q] + cp.nbrs(q) if cp.in_tube(n)})
    # the wire's own cells and E1 are in the tube; the store wire's units are slabs x in {2u, 2u+1}
    tube_ok = all(cp.in_tube(q) for q in cp.wire('7dfb', 0, caps=False)) and cp.in_tube(E1)
    T.say(rest == 42 and ok_rest and not any(cp.in_tube(q) for q in lam) and U == list(range(C - 1, C + 4)) and tube_ok,
          f'B  Lf is the line at rest at every even generation from {rest} to 200 (in fact at every generation from 41: the odd phase at 41; '
          f'two cells differ at 40); {len(lam)} cells are ever live '
          f'in it, none in the tube 1 <= x+y+z <= 5, -1 <= x-y+z <= 5 (which holds the wire letters 7, d, f, b and E1); '
          f'{len(Q)} cells have a closed neighbour among them and one in the tube; their closed neighbourhoods meet the '
          f'tube in units {U} (c - 1 .. c + 3 = {C - 1}..{C + 3}); E1 in Q: {E1 in Q}; E1 in unit {cp.unit(E1)} = c')
    return lam, Q


def part_C():
    t0 = time.time(); bad = []
    line1 = cp.step(LINE)
    first = C - 14
    for bits in itertools.product('7b', repeat=9):
        wd = ''.join(bits)
        word = '7' * 11 + wd + '7' * 10          # units c-14 .. c+15; the nine letters on c-3 .. c+5
        wc = cp.wire(word, first)
        assert cp.tape_letters(wc, C - 3, C + 5) == wd
        a1 = cp.step(wc | LINE); b1 = cp.step(wc)
        a2 = cp.step(a1); b2 = cp.step(b1)
        if not (a1 == b1 | line1 and not (b1 & line1) and a2 == b2 | LINE and not (b2 & LINE)):
            bad.append(wd)
    T.say(not bad, f'C  lemma T: 512 words over {{7, b}} on units c-3..c+5 (capped plain wire c-14..c+15) with the line at rest: '
          f'after one and after two generations the state is the disjoint union of the wire alone and the line alone; '
          f'exceptions {bad[:5]} ({len(bad)}); {time.time() - t0:.0f} s')


def train_at(k, t, first, last):
    """the capped plain wire with k units b at lead(t) + 2j"""
    word = ['7'] * (last - first + 1)
    for j in range(k):
        i = lead(t) + 2 * j - first
        if not 0 <= i < len(word):
            return None
        word[i] = 'b'
    return cp.wire(''.join(word), first)


def part_D():
    for k in range(1, KD + 1):
        t0 = time.time()
        out, collar, first, last = V(k)
        wc = out[0]; s1 = cp.step(wc)
        standing = all(out[t] == (wc, s1)[t % 2] for t in range(29))
        fin = [t for t in range(0, TEND + 1, 2) if out[t] == train_at(k, t, first, last)] if lead(TEND) > first + 6 else None
        wk = [t for t in range(44, TEND + 1, 2) if cp.tape_letters(out[t], first + 4, C + 5) is None]
        T.say(standing and collar and fin == list(range(2 * k + 34, TEND + 1, 2)) and not wk,
              f'D  k = {k}: V_k is the standing store to generation 28; the whole state is the capped plain wire with {k} units b at '
              f'lead(t) + 2j at every even t from {fin[0] if fin else None} (2k + 34 = {2 * k + 34}) to {TEND} and at no earlier even t; '
              f'W(k) at every even t in 44..{TEND}; end units standing: {collar}; {time.time() - t0:.1f} s')


def agreement(out, first, last, t):
    """units u with V(t) = tau V(t-2) on the slabs u-1, u, u+1 (units first+5 .. last-5)"""
    a = cp.slabs(out[t], first + 3, last - 3); b = cp.slabs(out[t - 2], first + 2, last - 4)
    same = {u for u in range(first + 4, last - 3) if a[u] == b[u - 1]}
    return {u for u in range(first + 5, last - 4) if {u - 1, u, u + 1} <= same}


def seam(out, first, last, k0, tend=TEND, strict=True):
    """a path m(31..tend) with the conditions of H(k0), or None.  Forward search over the pairs (m(t-1), m(t))."""
    agree = {t: agreement(out, first, last, t) for t in range(T0 + 2, tend + 1)}

    def ok(t, m):
        if m not in agree[t]: return False
        if t == 31 and not (W + 3 <= m <= W + k0 - 5): return False
        if t == 44 and m < W + 3: return False
        if strict and t % 2 == 0 and t >= 2 * k0 + 36 and not (lead(t) + 2 <= m <= lead(t) + 2 * k0 - 2): return False
        if t == tend and m != lead(t) + 3: return False
        return True
    front = {(None, m): None for m in sorted(agree[31]) if ok(31, m)}
    hist = [front]
    for t in range(32, tend + 1):
        nxt = {}
        for (pp, p) in hist[-1]:
            for m in (p + 1, p, p - 1):
                if ok(t, m) and (pp is None or m <= pp + 1):
                    nxt.setdefault((p, m), (pp, p))
        hist.append(nxt)
        if not nxt:
            return None, agree
    st = next(iter(hist[-1])); path = {}
    for t in range(tend, 30, -1):
        path[t] = st[1]; st = hist[t - 31][st]
    return path, agree


def is_seam(out, first, last, path):
    return [t for t in sorted(path) if path[t] not in agreement(out, first, last, t)]


def part_E():
    out, collar, first, last = V(K0)
    path, agree = seam(out, first, last, K0)
    T.say(path is not None and collar,
          f'E  H({K0}): a path m(t), t = 31..{TEND}, exists in V_{K0} with |m(t+1) - m(t)| <= 1, m(t) <= m(t-2) + 1, '
          f'w + 3 <= m(31) <= w + {K0 - 5}, m(44) >= w + 3, lead + 2 <= m <= lead + {2 * K0 - 2} at even t >= {2 * K0 + 36}, m({TEND}) = lead + 3; '
          f'V_{K0}(t) = tau V_{K0}(t-2) on units m-1..m+1')
    if path is None:
        return
    chk = all(abs(path[t + 1] - path[t]) <= 1 for t in range(31, TEND)) and all(path[t] <= path[t - 2] + 1 for t in range(33, TEND + 1))
    print('      m(t) - w, t = 31..%d: ' % TEND + ' '.join(str(path[t] - W) for t in range(31, TEND + 1)))
    print('      path conditions rechecked: %s; agreement sets hold %d..%d of %d units' % (
        chk, min(map(len, agree.values())), max(map(len, agree.values())), last - 4 - (first + 5)))
    T.ok &= chk
    # the path printed by the review's own proof9.py (part E, re-run 2026-12-02), tested with my agreement sets
    theirs = dict(zip(range(31, TEND + 1), (W + int(v) for v in THEIR_PATH.split())))
    tb = is_seam(out, first, last, theirs)
    tc = (len(theirs) == TEND - 30 and all(abs(theirs[t + 1] - theirs[t]) <= 1 for t in range(31, TEND))
          and all(theirs[t] <= theirs[t - 2] + 1 for t in range(33, TEND + 1)) and W + 3 <= theirs[31] <= W + K0 - 5
          and theirs[44] >= W + 3 and theirs[TEND] == lead(TEND) + 3
          and all(lead(t) + 2 <= theirs[t] <= lead(t) + 2 * K0 - 2 for t in range(2 * K0 + 36, TEND + 1, 2)))
    T.say(not tb and tc, f'E  the path printed by proof9.py (m - w = 3 3 2 1 1 0 0 0 0 1 1 2 2 3 2 1 0 -1 ...) is a seam of V_{K0} by my '
          f'agreement sets and has every condition of H({K0}); it stays in w - 1 .. w + 3 for t <= 48: '
          f'{all(W - 1 <= theirs[t] <= W + 3 for t in range(31, 49))}; failures {tb[:3]}')
    # smallest K0
    res = {}
    for k0 in range(6, K0 + 1):
        o, cl, f, l = V(k0)
        p, _ = seam(o, f, l, k0)
        res[k0] = p is not None
    print('      a path with the conditions of H(K0) in V_K0: ' + ', '.join(f'K0 = {k}: {"yes" if v else "no"}' for k, v in res.items()))
    # glue test, and the path as a seam of V_k, k > K0
    o13, c13, f13, l13 = V(K0 + 1)
    bad = []
    for t in range(31, TEND + 1):
        m = path[t]
        a = cp.slabs(out[t], first + 4, last - 4); b = cp.slabs(out[t - 2], first + 3, last - 5); x = cp.slabs(o13[t], first + 4, last - 4)
        for u in range(first + 4, last - 3):
            if (a[u] if u <= m + 1 else b[u - 1]) != x[u]:
                bad.append((t, u)); break
    T.say(not bad and c13, f'E  V_{K0} glued along the path (V_{K0}(t) on units <= m + 1, tau V_{K0}(t-2) on units >= m) is V_{K0 + 1}(t) on every '
          f'unit from first + 4 to the last + 1 - 4 of V_{K0}\'s wire, t = 31..{TEND}; first differences {bad[:3]}')
    # control: a path that is not a seam (two units to the right from generation 40 to 50) does not glue to V_13
    wrong = {t: (path[t] + 2 if 40 <= t <= 50 else path[t]) for t in path}
    cbad = []
    for t in range(31, TEND + 1):
        m = wrong[t]
        a = cp.slabs(out[t], first + 4, last - 4); b = cp.slabs(out[t - 2], first + 3, last - 5); x = cp.slabs(o13[t], first + 4, last - 4)
        if any((a[u] if u <= m + 1 else b[u - 1]) != x[u] for u in range(first + 4, last - 3)):
            cbad.append(t)
    T.say(bool(cbad) and bool(is_seam(out, first, last, wrong)),
          f'E  control: the path moved two units to the right during generations 40..50 is not a seam of V_{K0} and the glued state '
          f'is not V_{K0 + 1} at generations {cbad[:4]}.. ({len(cbad)} generations): the test can fail')
    bads = {}
    for k in range(K0 + 1, KD + 1):
        o, cl, f, l = V(k)
        b = is_seam(o, f, l, path)
        if b: bads[k] = b[:3]
    T.say(not bads, f'E  the same path is a seam of V_k (V_k(t) = tau V_k(t-2) on m-1..m+1, t = 31..{TEND}) for k = {K0 + 1}..{KD}, as the induction says; failures {bads}')
    # continuation after TEND, both parities, on a longer wire
    T2 = 160
    o2, c2, f2, l2 = vrun(K0, T2, nL=96)
    ext = dict(path)
    for t in range(TEND + 1, T2 + 1):
        ext[t] = lead(t) + 3 if t % 2 == 0 else ext[t - 1]
    b = is_seam(o2, f2, l2, ext)
    cond = all(abs(ext[t + 1] - ext[t]) <= 1 for t in range(31, T2)) and all(ext[t] <= ext[t - 2] + 1 for t in range(33, T2 + 1))
    T.say(not b and cond and c2, f'E  continuation: with m(t) = lead(t) + 3 at even t > {TEND} and m(t) = m(t-1) at odd t the path stays a seam of V_{K0} '
          f'and keeps its conditions to generation {T2} (wire 7^96 ...), both parities; failures {b[:3]}')
    return path


def part_F():
    t0 = time.time()
    Lf = lf(200)
    for k in range(1, 19):
        x, cx, fx, lx = vrun(k, 46, nL=26, line=True)
        v, cv, fv, lv = vrun(k, 46, nL=26)
        bad = [t for t in range(47) if x[t] != v[t] | Lf[t] or (v[t] & Lf[t])]
        born = E1 in x[29] and E1 not in x[28] and E1 not in cp.step(v[28])
        T.say(not bad and cx and cv and born,
              f'F  k = {k}: X_k(t) = V_k(t) + Lf(t), disjoint, t = 0..46; E1 is born by the rule in X_k at generation 29 and is not '
              f'born in the wire alone; end units standing: {cx and cv}')
    v18 = vrun(18, 43, nL=26)[0]
    bad = []
    for k in range(19, 25):
        v = vrun(k, 43, nL=26)[0]
        for t in range(44):
            if any(cp.unit(q) <= C + 3 for q in v[t] ^ v18[t]):
                bad.append((k, t))
    T.say(not bad, f'F  V_k(t) = V_18(t) on all units <= c + 3 for t = 0..43, k = 19..24 (direct; it is the speed limit); failures {bad[:3]}; {time.time() - t0:.0f} s')


def part_G():
    plain = cp.wire('7' * 40, -20, caps=False)
    p = [plain, cp.step(plain)]
    ok = True
    for k in (1, 2, 5, 13):
        wc, first, last = cp.store(k, NL, NR)
        s = [wc, cp.step(wc)]
        for ph in (0, 1):
            for u in list(range(first + 1, first + 4)) + list(range(last - 3, last)):
                ok &= cp.slab(s[ph], u) == cp.slab(p[ph], 0)
    T.say(ok, 'G  in the standing capped object the units first+1..first+3 and last-3..last-1 are those of plain infinite wire '
          'at both phases (k = 1, 2, 5, 13); plain wire without caps has period 2 on the units away from its ends: %s' % (
              all(cp.slab(cp.step(p[1]), u) == cp.slab(plain, u) for u in range(-16, 16))))


def part_H():
    """the induction step itself, at every k = 12..40: V_k glued along the path (the review's, continued) is V_{k+1}"""
    t0 = time.time(); bad = []; seams = []
    for k in range(K0, 41):
        tend = 2 * k + 60
        nL = (tend - 28) // 2 + 14
        a, ca, first, last = vrun(k, tend, nL=nL)
        b, cb, f2, l2 = vrun(k + 1, tend, nL=nL)
        path = dict(zip(range(31, TEND + 1), (W + int(v) for v in THEIR_PATH.split())))
        for t in range(TEND + 1, tend + 1):
            path[t] = lead(t) + 3 if t % 2 == 0 else path[t - 1]
        if is_seam(a, first, last, {t: path[t] for t in range(31, tend + 1)}):
            seams.append(k)
        for t in range(31, tend + 1):
            m = path[t]
            x = cp.slabs(a[t], first + 4, last - 4); y = cp.slabs(a[t - 2], first + 3, last - 5); z = cp.slabs(b[t], first + 4, last - 4)
            if any((x[u] if u <= m + 1 else y[u - 1]) != z[u] for u in range(first + 4, last - 3)) or not (ca and cb):
                bad.append((k, t)); break
    T.say(not bad and not seams, f'H  for every k = {K0}..40: the review\'s path (continued by lead + 3) is a seam of V_k, and V_k glued along it is '
          f'V_(k+1) at every generation 31..2k + 60 on every unit compared; failures {bad[:3]} {seams[:3]}; {time.time() - t0:.0f} s')


if __name__ == '__main__':
    t00 = time.time()
    lf(200)
    parts = [a for a in sys.argv[1:] if a in 'SABCDEFGH'] or list('SABCDEFGH')
    for p in parts:
        globals()['part_' + p]()
    print(f'{time.time() - t00:.0f} s')
    sys.exit(T.end())
