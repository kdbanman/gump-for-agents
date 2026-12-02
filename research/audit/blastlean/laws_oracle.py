#!/usr/bin/env python3
"""Do the Lean *statements* of the catalogue laws hold for gump at small sizes? (No Lean is run.)

    python3 -B research/audit/blastlean/laws_oracle.py [section ...]     (about 3 minutes, one core)

Each section rebuilds the objects from the Lean definitions as the auditor reads them (leanlib.py: data lists
parsed from the Lean files, the constructions by hand) and runs them with the Lean-reading step, which
rule_tie.py ties to reference/oracle.py. A pass says: the statement, read this way, is true of gump at the sizes
tried. It says nothing about the proofs, and nothing beyond the sizes tried.

Infinite wires are cut to a finite stretch and compared only on the units the cut ends cannot have reached
(a neighbour moves x by at most 2, so one unit per generation: Gump.Tape.near_unitOf).

Sections: states tape unzip line clock call signals meetUK0 divider fronts beam readers
"""
import os, random, re, sys
import leanlib as L

ok = True


def report(name, good, text):
    global ok
    ok &= bool(good)
    print(f'{name}: {"ok" if good else "FAIL"} -- {text}', flush=True)


def states():
    """A stand-in for `gumpcheck states`: the files oracle_states.py wrote (check.sh's three soups)."""
    d = os.path.join(L.ROOT, 'research', 'scratch', 'audit_lean')
    for s in (1, 2, 3):
        path = os.path.join(d, f'soup{s}.txt')
        if not os.path.exists(path):
            report(f'states soup {s}', False, f'{path} missing: run oracle_states.py first (see the review)')
            continue
        gens, cur = [], None
        for l in open(path):
            if l.startswith('G'):
                cur = set(); gens.append(cur)
            elif l.strip():
                cur.add(tuple(map(int, l.split())))
        bad = sum(1 for i in range(1, len(gens)) if L.step(frozenset(gens[i - 1])) != frozenset(gens[i]))
        report(f'states soup {s}', bad == 0 and len(gens) == 61,
               f'{len(gens) - 1} oracle generations, Lean-reading step differs at {bad}')


def tape():
    rnd = random.Random(7)
    bad = 0; n_words = 12; n = 6
    for _ in range(n_words):
        M = 2 * n + 14
        w = {u: rnd.choice('BC') for u in range(-M, M + 1)}
        c = L.tape(lambda u: w[u], -M, M)
        for g in range(1, n + 1):
            c = L.run(c, 2)
            lo, hi = -M + 2 * g, M - 2 * g - g
            want = L.tape(lambda u: w[u + g], lo, hi)
            bad += L.window(c, lo, hi) != want
    report('tape_run', bad == 0, f'{n_words} random words over {{B, C}}, generations 2..{2 * n}: run (tape w) (2n) = tape (w shifted n) '
                                 f'on the uncontaminated units; mismatches {bad}')


def count_read(k, lo, hi):
    store = L.ucfg(lambda u: L.hex_cells(L.store_word(k)(u)), lo, hi)
    stator = L.shift_pt(-1, (0, 1, 2))
    assert stator in store
    return store - {stator}


def unzip():
    res = []
    for k in range(1, 9):
        nmax = k + 7
        lo, hi = 2 - 3 * nmax - 6, k + 2 * nmax + 8
        # the store stands (stretch_stands), on the uncontaminated units
        st = L.ucfg(lambda u: L.hex_cells(L.store_word(k)(u)), lo, hi)
        stands = L.window(L.run(st, 4), lo + 4, hi - 4) == L.window(st, lo + 4, hi - 4)
        c = count_read(k, lo, hi)
        eq = {}
        for n in range(1, nmax + 1):
            c = L.run(c, 2)
            a, b = lo + 2 * n, hi - 2 * n
            eq[n] = L.window(c, a, b) == L.tape(L.pulses(k, 2 - n), a, b)
            assert a <= 2 - n and 2 - n + 2 * k <= b
        first = min([n for n in eq if all(eq[m] for m in eq if m >= n)], default=None)
        res.append((k, first, stands))
    good = all(first == k + 3 and stands for k, first, stands in res)
    report('unzip_law_sharp', good, 'k = 1..8: run (countRead k) (2n) = tape (pulses k (2 - n)) for every n from the first '
           f'listed up to k + 7, false at the n before it; (k, first n, store stands): {res}; the law says first n = k + 3')


def line_list(N):
    capA, gun = L.lean_list('LineData.lean', 'capA'), L.lean_list('LineData.lean', 'gun')
    return frozenset(capA) | L.tape(lambda u: 'C', 0, N - 1) | frozenset(L.shift_pt(N, p) for p in gun)


def orbit_table(c, smax, pmax):
    orb = [frozenset(c)]
    for _ in range(smax + pmax):
        orb.append(L.step(orb[-1]))
    return orb


def line():
    bad = 0; sizes = {}
    for N in range(2, 11):
        c = line_list(N)
        sizes[N] = len(c)
        orb = orbit_table(c, 2 * N + 8, 12)
        for s in range(0, 2 * N + 9):
            for p in range(1, 13):
                bad += (orb[s + p] == orb[s]) != (2 * N <= s and p % 4 == 0)
    report('line_orbit', bad == 0 and all(sizes[N] == 33 + 5 * N for N in sizes),
           f'N = 2..10, s ≤ 2N + 8, p ≤ 12: run (lineC N) (s + p) = run (lineC N) s iff 2N ≤ s and 4 | p; '
           f'violations {bad}; cells 33 + 5N: {all(sizes[N] == 33 + 5 * N for N in sizes)}')


def lit_list(N):
    capL, capR = L.lean_list('ClockData.lean', 'capL'), L.lean_list('ClockData.lean', 'capR')
    return frozenset(capL) | L.tape(lambda u: 'C', 0, N - 1) | frozenset(L.shift_pt(N, p) for p in capR) | \
        {L.shift_pt(N // 2, (1, 0, 4))}


def clock():
    res = []
    for N in range(1, 15):
        P = 4 * N + 2
        g0 = max(N - 2, 0)
        c = L.run(lit_list(N), g0)
        cyc = [c]
        for _ in range(P):
            cyc.append(L.step(cyc[-1]))
        first = next(k for k in range(1, P + 1) if cyc[k] == c)
        cycle = set(cyc)
        early = [g for g in range(g0) if L.run(lit_list(N), g) in cycle]
        res.append((N, first == P, early))
    good = all(e for _, e, _ in res) and all(not early for N, _, early in res if N >= 6)
    report('lit_clock', good, 'N = 1..14: the lit clock at generation max(N - 2, 0) returns first after exactly 4N + 2; '
           f'for N ≥ 6 no earlier generation is on that cycle; (N, exact, earlier generations on the cycle): {res}')


def call():
    line_ = frozenset(L.lean_list('CallData.lean', 'line'))
    callc = frozenset(L.lean_list('CallData.lean', 'callCells'))
    cross = 35
    e1 = L.shift_pt(cross, (1, 2, 0))
    assert len(line_) == 162 and len(callc) == 2 and not (callc & line_)
    ulo, uhi = min(map(L.unit_of, line_)), max(map(L.unit_of, line_))
    res = []
    for k in (1, 2, 3, 5):
        T = 2 * (k + 17) + 10
        lo, hi = min(ulo, cross - (T // 2 - 14) - 2) - T - 4, max(uhi, cross + k + 4) + T + 4
        store = L.ucfg(lambda u: L.hex_cells(L.store_word(k)(u - (cross + 1))), lo, hi)
        X = store | line_ | callc                       # callStart k (the wire cut to lo .. hi)
        Lf = line_ | callc
        V = store
        bad_a = bad_dis = 0; b_from = None; b_eq = {}; rest = {}
        for t in range(0, T + 1):
            a, b = lo + t, hi - t
            if t == 29:
                assert e1 not in V
                V = V | {e1}
            wX, wV = L.window(X, a, b), L.window(V, a, b)
            assert L.window(Lf, a, b) == Lf             # the line is finite and stays inside the window
            bad_a += wX != (wV | Lf)
            bad_dis += bool(wV & Lf)
            if t % 2 == 0:
                n = t // 2
                b_eq[n] = wV == L.tape(L.pulses(k, cross + 3 - (n - 14)), a, b)
                rest[n] = Lf == line_
            X, V, Lf = L.step(X), L.step(V), L.step(Lf)
        first_b = min(n for n in b_eq if all(b_eq[m] for m in b_eq if m >= n))
        first_rest = min(n for n in rest if all(rest[m] for m in rest if m >= n))
        res.append((k, bad_a, bad_dis, first_b, first_rest))
    good = all(a == 0 and d == 0 and fb <= k + 17 and fr <= 21 for k, a, d, fb, fr in res)
    report('call_law', good, 'k = 1, 2, 3, 5, every generation to 2(k + 17) + 10: (a) run (callStart k) t = V k t ∪ Lf t and '
           'disjoint, (b) V k (2n) = tape (pulses k (cross + 3 - (n - 14))) from n = k + 17, LineRest from n = 21; '
           f'(k, generations where (a) fails, where V and Lf meet, first n from which (b) holds, first n of rest): {res}')


def kinds():
    s = L.src('TapeSignalsData.lean')
    def table(name):
        blk = s[s.index(f'def Kind.{name}'):]
        blk = blk[:blk.index('\n\n')]
        return dict(re.findall(r'\|\s*\.(\w+)\s*=>\s*(.*)', blk))
    par = {k: int(v) for k, v in table('par').items()}
    dr = {k: int(v) for k, v in table('dir').items()}
    cells = {k: [tuple(map(int, t)) for t in L.PT.findall(v)] for k, v in table('cells').items()}
    blk = s[s.index('def trainBase'):s.index('| _, _ => []')]
    tb = {(int(a), int(b)): [tuple(map(int, t)) for t in L.PT.findall(v)]
          for a, b, v in re.findall(r'\|\s*(\d),\s*(\d)\s*=>\s*(.*)', blk)}
    assert len(par) == len(dr) == len(cells) == 9 and len(tb) == 8
    return par, dr, cells, tb


def train(tb, t, lo, hi):
    return L.ucfg(lambda u: tb[(t % 4, u % 2)], lo, hi)


def sig(cells, K, u):
    return frozenset(L.shift_pt(u, c) for c in cells[K])


def signals():
    par, dr, cells, tb = kinds()
    bad = 0; nmax = 6; M = 2 * nmax + 12
    tr = train(tb, 1, -M, M)
    tbad = 0
    for t in range(1, 9):                                    # train_step
        tbad += L.window(L.step(train(tb, t, -M, M)), -M + 1, M - 1) != train(tb, t + 1, -M + 1, M - 1)
    for K in par:
        for u in (par[K], par[K] + 2):                       # u % 2 = K.par % 2
            c = tr ^ sig(cells, K, u)
            for n in range(1, nmax + 1):
                c = L.run(c, 2)
                a, b = -M + 2 * n, M - 2 * n
                want = train(tb, 1 + 2 * n, a, b) ^ L.window(sig(cells, K, u + dr[K] * n), a, b)
                bad += L.window(c, a, b) != want
    report('signal_run', bad == 0 and tbad == 0, f'nine kinds, two places each, n = 1..{nmax}: run (train 1 xor sig K u) (2n) = '
           f'train (1 + 2n) xor sig K (u + dir n); mismatches {bad}; train_step mismatches {tbad}')


def meetUK0():
    par, dr, cells, tb = kinds()
    res = []
    for a_ in (1, 3):
        for n in range(0, 4):
            T = 2 * n + 9
            M = T + 12
            lo, hi = a_ - M, a_ + 3 + 2 * n + M
            c = train(tb, 1, lo, hi) ^ (sig(cells, 'U', a_) | sig(cells, 'K0', a_ + 3 + 2 * n))
            eq = {}
            for g in range(1, T + 1):
                c = L.step(c)
                eq[g] = L.window(c, lo + g, hi - g) == train(tb, 1 + g, lo + g, hi - g)
            first = min(g for g in eq if all(eq[m] for m in eq if m >= g))
            res.append((a_, n, first - 2 * n))
    report('meet_U_K0', all(f <= 4 for _, _, f in res), 'a = 1, 3, n = 0..3: run (pair U K0 a (a + 3 + 2n)) (2n + t) = '
           f'train (1 + 2n + t) for t ≥ 4; (a, n, first t from which it holds): {res}')


def divider():
    osc = L.lean_list('LineDividerData.lean', 'osc')
    res = []
    for N in range(8, 13):
        c = line_list(N) | frozenset(L.shift_pt(N, p) for p in osc)
        orb = orbit_table(c, 2 * N - 3, 8)
        s = 2 * N - 3
        ret = orb[s + 8] == orb[s]
        minimal = all(orb[s + k] != orb[s] for k in range(1, 8))
        notbefore = orb[s - 1 + 8] != orb[s - 1]
        res.append((N, ret, minimal, notbefore))
    report('divider_period', all(a and b and c for _, a, b, c in res),
           f'N = 8..12: (N, returns after 8 from 2N - 3, no smaller period, not from 2N - 4): {res}')


def fronts():
    """meet_UH, meet_EH, meet_EK: from 2n + t0 on, four generations are `front seam` of the configuration, and the
    units seam - 2 .. seam + 3 hold the medium."""
    par, dr, cells, tb = kinds()
    BOc = [(0, 0, 1), (0, 0, 5), (0, 1, 2), (0, 1, 4), (1, 2, 2)]            # TapeMeetFront.BOc, BEc (by hand)
    BEc = [(0, 1, 2), (0, 1, 4), (1, 0, 0), (1, 0, 2), (1, 0, 4)]
    sd = L.src('TapeMeetData.lean')
    blk = sd[sd.index('def medEK'):]
    blk = blk[:blk.index('| _, _ => []')]
    med = {(int(a), int(b)): [tuple(map(int, t)) for t in L.PT.findall(v)]
           for a, b, v in re.findall(r'\|\s*(\d),\s*(\d)\s*=>\s*(.*)', blk)}
    assert len(med) == 8

    def wireB(t, lo, hi):
        return L.ucfg(lambda u: BOc if t % 2 == 0 else BEc, lo, hi)

    def medC(t, n, lo, hi):                 # shiftC n (medC medEK t): unit u holds med (t % 4) ((u - n) % 2)
        return L.ucfg(lambda u: med[(t % 4, (u - n) % 2)], lo, hi)

    def front(m, C, lo, hi):                # glue m (shiftC (-2) C) (shiftC 2 C), on the units lo .. hi
        return frozenset(p for p in (L.shift_pt(-2, q) for q in C) if lo <= L.unit_of(p) <= min(m, hi)) | \
            frozenset(p for p in (L.shift_pt(2, q) for q in C) if max(m + 1, lo) <= L.unit_of(p) <= hi)

    cases = [('meet_UH', 'U', 'H', 1, 5, 4, 12, 'B'), ('meet_EH', 'E', 'H', 0, 5, 1, 22, 'B'),
             ('meet_EK', 'E', 'K0', 0, 4, 1, 12, 'EK')]
    for name, A, B, a_, b0, seam0, t0, medium in cases:
        res = []
        for n in range(0, 3):
            tmax = t0 + 9
            T = 2 * n + tmax + 4
            M = T + 16
            lo, hi = a_ - M, b0 + 2 * n + M
            c = train(tb, 1, lo, hi) ^ (sig(cells, A, a_) | sig(cells, B, b0 + 2 * n))
            orb = [c]
            for _ in range(T):
                orb.append(L.step(orb[-1]))
            m = seam0 + n
            bad_f = bad_m = early = 0
            for t in range(t0 - 4, tmax + 1):
                g = 2 * n + t
                a, b = lo + g + 4, hi - g - 4
                f_ok = L.window(orb[g + 4], a, b) == front(m, orb[g], a, b)
                want = wireB(t, m - 2, m + 3) if medium == 'B' else medC(t, n, m - 2, m + 3)
                m_ok = L.window(orb[g], m - 2, m + 3) == want
                if t >= t0:
                    bad_f += not f_ok; bad_m += not m_ok
                else:
                    early += (f_ok and m_ok)
            res.append((n, bad_f, bad_m, early))
        report(name, all(f == 0 and mm == 0 for _, f, mm, _ in res),
               f'n = 0, 1, 2, t = {t0}..{t0 + 9}: (n, failures of the front law, failures of the medium clause, '
               f'how many of the 4 generations before t = {t0} satisfy both): {res}')


def beam():
    import json
    sd = L.src('LineBeamData.lean')

    def table(name):
        blk = sd[sd.index(f'def {name} : Int → List Pt'):]
        blk = blk[:blk.index('| _ => []')]
        return {int(a): [tuple(map(int, t)) for t in L.PT.findall(v)] for a, v in re.findall(r'\|\s*(-?\d+)\s*=>\s*(.*)', blk)}
    leftU, evenU, oddU = table('leftU'), table('evenU'), table('oddU')
    b0, b1 = L.lean_list('LineBeamData.lean', 'b0'), L.lean_list('LineBeamData.lean', 'b1')
    j = json.load(open(os.path.join(L.ROOT, 'research', 'signals', 'objects', 'beam-5f.json')))
    res = []
    for N in range(1, 15):
        RU = evenU if N % 2 == 0 else oddU

        def beamU(u):                        # Beam.beamU N
            return leftU.get(u, []) if u < 0 else ((b0 if u % 2 == 0 else b1) if u < N else RU.get(u - N, []))
        c = L.ucfg(beamU, -8, N + 8)
        obj = set(map(tuple, j['left'])) | {L.shift_pt(k, tuple(p)) for k in range(N) for p in (j['b0'] if k % 2 == 0 else j['b1'])} | \
            {L.shift_pt(N, tuple(p)) for p in (j['R_even'] if N % 2 == 0 else j['R_odd'])}
        orb = orbit_table(c, 0, 4)
        res.append((N, orb[4] == orb[0], all(orb[k] != orb[0] for k in (1, 2, 3)), c == obj))
    report('beam_period', all(a and b and c for _, a, b, c in res),
           f'N = 1..14: (N, run (beam N) 4 = beam N, no smaller period, beam N = the catalogue\'s Object(N)): {res}')


def readers():
    rnd = random.Random(11)
    capL = frozenset(L.lean_list('ClockData.lean', 'capL'))
    capL9 = frozenset(L.lean_list('CallReaderData.lean', 'capL9'))
    out = []
    for name, cap, first in (('reader_run', capL, 0), ('reader9_run', capL9, 4)):
        assert all(L.unit_of(p) < first for p in cap)
        bad = 0; n = 8; words = 10
        for _ in range(words):
            hi = first + 3 * n + 20
            w = {u: rnd.choice('BC') for u in range(first, hi + n + 1)}
            c = cap | L.tape(lambda u: w[u], first, hi)
            for g in range(1, n + 1):
                c = L.run(c, 2)
                b = hi - 2 * g
                want = cap | L.tape(lambda u: w[u + g], first, b)
                bad += frozenset(p for p in c if L.unit_of(p) <= b) != want
        out.append((name, len(cap), bad))
    report('readers', all(b == 0 for _, _, b in out), 'ten random words each, generations 2..16: the cap unchanged and the word '
           f'moved n units, cell for cell; (theorem, cap cells, mismatches): {out}')


SECTIONS = dict(states=states, tape=tape, unzip=unzip, line=line, clock=clock, call=call, signals=signals,
                meetUK0=meetUK0, divider=divider, fronts=fronts, beam=beam, readers=readers)
if __name__ == '__main__':
    for name in (sys.argv[1:] or list(SECTIONS)):
        SECTIONS[name]()
    print('laws_oracle:', 'PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)
