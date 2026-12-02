#!/usr/bin/env python3
"""SG36 re-derived with the audit's own stepper (tube.py): the guns at C <= 39 that the echo E leaves standing.

    python3 sg36.py stream               the stream S (the (5f) train with the kind H put on every rake at generation
                                         1): period, rigidity, and what it differs from the train by
    python3 sg36.py survive [G]          each of the review's 34 guns, each of E, N1, EE (and U): watched to
                                         generation G (default 1000) on a train long enough to be exact for the
                                         semi-infinite one; and the exact-orbit test of the changed gun on S
    python3 sg36.py orbit                the exact-orbit test of the 34 changed guns on reference/oracle.py itself
    python3 sg36.py places               the 34 guns with E put on at other units and generations
    python3 sg36.py list LIST.json       own dedup key on a list of gun caps (the output of the review's enum7.py)
    python3 sg36.py all LIST.json [G] [SIGNALS]
                                         every distinct gun of the list, each signal (default E,N1,EE,U), classified
                                         at generations G-12..G (default G = 600); writes all_G_SIGNALS.json to the scratch
    python3 sg36.py late LIST.json G2    the guns that `all` left unsettled under E, run to generation G2
    python3 sg36.py clock [N ...]        the line gun 723 + N units + end 70 with E alone: least period of the whole
                                         array and its onset (states compared); default: every even N from 80 to 120
    python3 sg36.py clockguns            N = 80: each of the 34 guns with end 70; gun 723 with the 125 caps
    python3 sg36.py ends37 LIST.json     N = 80: gun 723 with every distinct end of a list of receiving ends
    python3 sg36.py cross LIST.json      N = 80: each of the other 33 guns with 24 healing ends of the list at random

A gun is given as its cells of units >= 6 at generation 0 with the (5f) train on units < 6.  Signals are put on at
generation 1 at unit -18 (24 units down the stream), as the push and the review did.  The train is cut at unit ulo and
the array ends there, so a unit u is exact for the semi-infinite train at generation t when u >= ulo + t + 3 (one unit
per generation); every comparison is made on exact units only.
"""
import sys, os, json, time
from collections import Counter
import numpy as np
import tube as T, objs

KS = objs.KS
SCR = os.path.join(T.ROOT, 'research', 'scratch', 'audit_sigc')
os.makedirs(SCR, exist_ok=True)
SIG_UNIT = KS - 24
UB = 24                                   # the array's top unit (asserted dead: nothing reaches it, T2 on x+-y-z <= 39)


def ring_patterns(cells1, flips=(), down=True):
    """A 2-unit-periodic state given at generation 1 on a ring of 96 units -> P[t % 4][parity] = cells of one unit
    relative to that unit, after checking period 4 in time, period 2 in space, and the rigid motion."""
    R = T.Tube(0, 96, ring=True)
    s = R.arr(cells1); R.flip(s, flips)
    seq = {1: s}
    for g in range(2, 10):
        seq[g] = R.step(seq[g - 1])
    assert np.array_equal(seq[5], seq[1]) and np.array_equal(seq[9], seq[5]), 'not of period 4'
    least = min(p for p in (1, 2, 4) if np.array_equal(seq[1 + p], seq[1]))
    P = {}
    for g in range(1, 5):
        U = R.units(seq[g])
        assert all(np.array_equal(U[k], U[k % 2]) for k in range(96)), 'not of period 2 units'
        assert np.array_equal(np.roll(U, -1 if down else 1, axis=0), R.units(seq[g + 2])), 'two generations are not one unit along'
        P[g % 4] = [frozenset(R.base[i] for i in np.nonzero(U[par])[0]) for par in (0, 1)]
    return P, least


_pat = {}


def patterns():
    """Train and S, as [units parity] cell sets per generation mod 4."""
    if not _pat:
        R = T.Tube(0, 96, ring=True)
        tr1 = R.cells(R.step(R.arr(objs.train0('5f', 0, 96))))
        H = objs.kinds5f()['H']
        _pat['train'], _pat['train_period'] = ring_patterns(tr1)
        _pat['S'], _pat['S_period'] = ring_patterns(tr1, [T.tr(c, 2 * k) for k in range(48) for c in H])
    return _pat


def train_patterns(frame):
    """P[t % 4][parity] for the plain train of a frame ('5f': moving down the units, 'fb': moving up)."""
    R = T.Tube(0, 96, ring=True)
    return ring_patterns(R.cells(R.step(R.arr(objs.train0(frame, 0, 96)))), down=frame == '5f')[0]


def pat_arr(tb, name, t, ua, ub):
    """[ub - ua, nc] array of the pattern on units ua..ub-1 at generation t."""
    P = patterns()[name][t % 4]
    rows = []
    for par in (0, 1):
        r = np.zeros(tb.nc, np.uint8)
        for c in P[par]:
            r[tb.bi[c]] = 1
        rows.append(r)
    return np.array([rows[u % 2] for u in range(ua, ub)])


def stream():
    p = patterns()
    print(f'train: least period {p["train_period"]}; S: least period {p["S_period"]}; both of period 2 units and rigid (two generations = one unit down), ring of 96 units')
    for t in (1, 2, 3, 0):
        tr_, S_ = p['train'][t], p['S'][t]
        print(f'   generation {t} mod 4: train {len(tr_[0])}+{len(tr_[1])} cells per two units, S {len(S_[0])}+{len(S_[1])}; '
              f'S minus train: even unit {sorted(S_[0] - tr_[0])}, odd unit {sorted(S_[1] - tr_[1])}; train minus S: even {sorted(tr_[0] - S_[0])}, odd {sorted(tr_[1] - S_[1])}')
    # one H on one rake of the plain train: what it is, locally, where it has got to
    R = T.Tube(0, 96, ring=True); H = objs.kinds5f()['H']
    a = R.step(R.arr(objs.train0('5f', 0, 96))); b = a.copy(); R.flip(b, [T.tr(c, 40) for c in H])
    for g in range(2, 42):
        a = R.step(a); b = R.step(b)
    d = np.nonzero((R.units(a) != R.units(b)).any(1))[0]
    print(f'   a single H put on at unit 40 at generation 1: at generation 41 the run differs from the train on units {list(map(int, d))} '
          f'({int((R.units(a) != R.units(b)).sum())} cell(s)): one hole, moving with the train')


def setup(G, margin=44):
    """Units >= -(margin - 4) are exact at generation G."""
    ulo = -(G + margin); ulo -= ulo % 2
    tb = T.Tube(ulo, UB)
    base = tb.arr(objs.train0('5f', ulo, KS))
    return tb, base, ulo


def run_gun(tb, base, cap, sig, G, keep_from, unit=SIG_UNIT, tgen=1):
    """The gun on the cut train, the signal's cells flipped at generation tgen (1 mod 4) at an even unit; returns
    {t: units array} for t >= keep_from, and the undisturbed generation-0 state."""
    s0 = base.copy()
    for c in cap:
        s0[tb.idx(tuple(c))] = 1
    s = tb.step(s0)
    seq = {}
    t = 1
    while True:
        if sig is not None and t == tgen:
            tb.flip(s, [T.tr(c, unit) for c in objs.kinds5f()[sig]])
        if t >= keep_from:
            seq[t] = tb.units(s).copy()
        if t == G:
            break
        s = tb.step(s); t += 1
    assert not tb.units(s)[-2:].any(), 'something reached the top of the array'
    return seq, s0


def places(G=460):
    """The 34 guns, E put on at other places and times than unit -18, generation 1."""
    guns = objs.guns34(); tb, base, ulo = setup(G, 84); o = -tb.ua; t0 = time.time()
    for unit, tgen in ((-10, 1), (-30, 1), (-44, 1), (-60, 1), (-18, 5), (-18, 9), (-18, 13), (-18, 41)):
        n = 0
        for i, cap in guns:
            seq, _ = run_gun(tb, base, cap, 'E', G, G - 12, unit, tgen)
            n += gun_region(seq, o, G) == 'period 4' and below(seq, o, G, tb) == 'the stream S'
        print(f'E at unit {unit} at generation {tgen}: standing with period 4 and S on the 36 units below at generations {G - 12}..{G}: {n} of {len(guns)}', flush=True)
    print(f'{time.time() - t0:.0f} s')


def survive(G):
    guns = objs.guns34(); tb, base, ulo = setup(G, G // 2 + 80); o = -tb.ua; t0_ = time.time(); ok = True
    kept = 60
    states = Counter(); onsets = []; lens = []; difs = []
    for i, cap in guns:
        res = {}
        und, _ = run_gun(tb, base, cap, None, 8, 1)
        for sig in ('E', 'N1', 'EE', 'U'):
            seq, _ = run_gun(tb, base, cap, sig, G, kept)
            # (1) first generation t1 from which, at every generation up to G: units >= 0 repeat after 4 generations and
            #     the 40 units below are S, cell for cell
            good = {}
            for t in range(kept + 4, G + 1):
                per = np.array_equal(seq[t][o:], seq[t - 4][o:])
                isS = np.array_equal(seq[t][o - 40:o], pat_arr(tb, 'S', t, -40, 0))
                good[t] = per and isS
            bad = [t for t in good if not good[t]]
            t1 = (max(bad) + 1) if bad else kept + 4
            alive = t1 <= G - 200
            # (2) at generation G: how far down S reaches, and what is below it down to the exact horizon
            ex = ulo + G + 3
            U = seq[G]; S = pat_arr(tb, 'S', G, ex, 0); TR = pat_arr(tb, 'train', G, ex, 0)
            eqS = (U[ex + o:o] == S).all(1); eqT = (U[ex + o:o] == TR).all(1)
            k = len(eqS)
            while k > 0 and eqS[k - 1]:
                k -= 1
            sbot = ex + k                                    # S on units sbot..-1
            below_train = bool(eqT[:max(k - 4, 0)].all())    # the plain train, in step, from the horizon to 4 units below S
            gunG = tb_cells(tb, seq[G - G % 4][o:], 0)
            # changed: the gun region differs from the undisturbed gun at every phase
            dif = [int((seq[G][o + KS:] != und[1 + j][o + KS:]).sum()) for j in range(4)]
            changed = min(dif) > 0
            res[sig] = dict(alive=alive, t1=t1, sbot=sbot, below=below_train, gun=gunG, changed=changed, dif=min(dif))
            # (3) exact orbit: the changed gun (units >= 0 at t*) on S cut at unit -60: after 4 generations units >= -24 are equal
            if alive:
                ts = G - G % 4
                R = T.Tube(-64, UB)
                a = R.zeros(); R.units(a)[4:64] = pat_arr(R, 'S', ts, -60, 0); R.units(a)[64:] = seq[ts][o:]
                b = R.step(a, 4)
                res[sig]['orbit'] = bool(np.array_equal(R.units(a)[40:], R.units(b)[40:])) and not R.units(b)[-2:].any()
        three = [res[s] for s in ('E', 'N1', 'EE')]
        same = len({r['gun'] for r in three}) == 1
        good = all(r['alive'] and r.get('orbit') and r['changed'] and r['below'] for r in three) and same
        ok &= good
        states[(len(cap), len(three[0]['gun']))] += 1; difs.append(three[0]['dif']); onsets += [r['t1'] for r in three]; lens += [-r['sbot'] for r in three]
        print(('PASS' if good else 'FAIL') + f' gun {i} ({len(cap)} cells): ' + '; '.join(
            f'{s}: gun of period 4 with S on the 40 units below at every generation {res[s]["t1"]}..{G}, S on units {res[s]["sbot"]}..-1 at {G} with the plain train below it: {res[s]["below"]}, '
            f'exact orbit {res[s].get("orbit")}, differs from the gun before at every phase {res[s]["changed"]} (least {res[s]["dif"]} cells on units >= 6)' for s in ('E', 'N1', 'EE'))
            + f'; the same changed gun for the three: {same} ({len(three[0]["gun"])} cells on units >= 0 at generation {G - G % 4})'
            + f'; U: {"standing, firing S" if res["U"]["alive"] else "not"}', flush=True)
    print(('ALL PASS' if ok else 'SOME FAIL') + f': {len(guns)} guns x (E, N1, EE) watched to generation {G} (train cut at unit {ulo}); onset of "gun of period 4, S below" '
          f'{min(onsets)}..{max(onsets)}; S is {min(lens)}..{max(lens)} units long at generation {G} (= {min(lens) // 2}..{max(lens) // 2} rakes, each with its hole); '
          f'(cells of the gun on units >= 6, cells of the changed gun on units >= 0): {dict(states)}; least difference from the gun before, units >= 6, over the four phases: {dict(sorted(Counter(difs).items()))} cells; {time.time() - t0_:.0f} s')


def tb_cells(tb, U, ua):
    return frozenset(T.tr(tb.base[i], int(k) + ua) for k, i in zip(*np.nonzero(U)))


# ---------------------------------------------------------------------------------------------------------------
def canon(tb, base, cap, tp):
    """Own key: the gun's orbit over the four generations, moved so that the lowest unit that ever differs from the
    plain train is unit 0 (a move by u units goes with a shift of 2u generations)."""
    s = base.copy()
    for c in cap:
        s[tb.idx(tuple(c))] = 1
    S = []
    for t in range(4):
        S.append(tb.units(s).copy()); s = tb.step(s)
    o = -tb.ua; lo = -30
    u0 = min(int(np.nonzero((S[t][lo + o:] != tp[t][lo + o:]).any(1))[0][0]) for t in range(4)) + lo
    return tuple(frozenset(T.tr(tb.base[i], int(k) + lo - u0) for k, i in zip(*np.nonzero(S[(t + 2 * u0) % 4][lo + o:])) if k + lo >= u0)
                 for t in range(4))


CMIN = []


def distinct(listfile, verbose=True):
    d = json.load(open(listfile)); assert d['complete'] and d['frame'] == '5f'
    tb = T.Tube(-60, UB); base = tb.arr(objs.train0('5f', -60, KS))
    tp = [pat_arr(tb, 'train', t, tb.ua, tb.ub) for t in range(4)]
    seen = {}; out = []; del CMIN[:]
    for cap in d['list']:
        k = canon(tb, base, cap, tp)
        if k not in seen:
            seen[k] = len(out); out.append([tuple(c) for c in cap])
            # the least bound C at which the gun fits when its first unit that ever differs from the train is unit 6:
            # every cell of its orbit inside x+y-z <= C and x-y-z <= C
            CMIN.append(max(max(c[0] + c[1] - c[2], c[0] - c[1] - c[2]) for g in k for c in (T.tr(q, KS) for q in g)))
    mine = {canon(tb, base, cap, tp): i for i, cap in objs.guns34()}
    ids34 = {seen[k]: i for k, i in mine.items() if k in seen}
    if verbose:
        print(f'{len(d["list"])} list entries at C <= {d["C"]}, {len(out)} distinct guns by the own key; the review\'s 34 guns are {len(ids34)} distinct guns of the list '
              f'(positions {min(ids34)}..{max(ids34)} in order of first appearance); distinct guns by the least bound C they fit in: {dict(sorted(Counter(CMIN).items()))}; '
              f'the 34 fit at C = {sorted(set(CMIN[n] for n in ids34))}')
    return out, ids34


def below(seq, o, G, tb, a=-36, b=0):
    """What is on units a..b-1 over generations G-12..G."""
    F = [seq[t][o + a:o + b] for t in range(G - 12, G + 1)]
    if not any(f.any() for f in F):
        return 'nothing'
    for name in ('train', 'S'):
        for dt in range(4):
            if all(np.array_equal(F[j], pat_arr(tb, name, G - 12 + j + dt, a, b)) for j in range(13)):
                return ('the plain train' if name == 'train' else 'the stream S') + ('' if dt == 0 else f', {dt} generations out of step')
    p = next((p for p in (1, 2, 4, 8, 12) if all(np.array_equal(F[j], F[j + p]) for j in range(13 - p))), None)
    if p is None:
        return 'not periodic'
    uni = all(np.array_equal(F[0][k], F[0][k % 2]) for k in range(b - a))
    moving = p > 2 and any(np.array_equal(np.roll(F[0], dd, axis=0)[2:-2], F[2][2:-2]) for dd in (1, -1)) and not np.array_equal(F[0], F[2])
    if moving:
        return f'ANOTHER MOVING STREAM (period {p})'
    return f'standing, period {p}, ' + ('uniform (period 2 units)' if uni else 'not uniform')


def gun_region(seq, o, G):
    F = [seq[t][o:] for t in range(G - 12, G + 1)]
    if not any(f.any() for f in F):
        return 'empty'
    p = next((p for p in (1, 2, 4, 8, 12) if all(np.array_equal(F[j], F[j + p]) for j in range(13 - p))), None)
    return 'not periodic' if p is None else f'period {p}'


def classify_all(listfile, G, sigs, only=None, tag=None):
    guns, ids34 = distinct(listfile)
    tb, base, ulo = setup(G, 84); o = -tb.ua; t0_ = time.time()
    rows = []
    for n, cap in enumerate(guns):
        if only is not None and n not in only:
            continue
        u8, _ = run_gun(tb, base, cap, None, 8, 4)             # the gun alone has period 4 (asserted) on the exact units
        assert np.array_equal(u8[4][o - 40:], u8[8][o - 40:])
        und = {t: u8[4 + t % 4] for t in range(G - 12, G + 1)}
        r = dict(n=n, review_id=ids34.get(n), cells=len(cap), out={})
        for sig in sigs:
            seq, _ = run_gun(tb, base, cap, sig, G, G - 12)
            restored = all(np.array_equal(seq[t][o - 40:], und[t][o - 40:]) for t in range(G - 12, G + 1))
            r['out'][sig] = dict(restored=restored, gun=gun_region(seq, o, G), below=below(seq, o, G, tb),
                                 far=below(seq, o, G, tb, a=-40 - 36, b=-40), cells_gun=int(seq[G][o:].sum()))
        rows.append(r)
        if len(rows) % 100 == 0:
            print(f'   {len(rows)} guns, {time.time() - t0_:.0f} s', flush=True)
    out = os.path.join(SCR, tag or f'all_{G}_{"-".join(sigs)}.json')
    json.dump(dict(list=listfile, G=G, ulo=ulo, rows=rows), open(out, 'w'))
    print(f'{len(rows)} guns x {sigs} at generations {G - 12}..{G} (train cut at unit {ulo}; units >= -76 exact); {time.time() - t0_:.0f} s; {out}')
    report(rows, sigs)
    return rows


def late(listfile, G2, sig='E', src='all_600_E.json'):
    """The guns whose row in `src` is not settled (gun region or the units below it not periodic), run to G2."""
    guns, ids34 = distinct(listfile, False)
    rows = json.load(open(os.path.join(SCR, src)))['rows']
    todo = [r['n'] for r in rows if 'not periodic' in (r['out'][sig]['gun'], r['out'][sig]['below'], r['out'][sig]['far'])]
    tb, base, ulo = setup(G2, 84); o = -tb.ua; t0_ = time.time(); W = 1300; res = Counter(); ex = {}; out = []
    for n in todo:
        seq, _ = run_gun(tb, base, guns[n], sig, G2, G2 - W)
        V = {t: seq[t][o - 76:] for t in seq}
        p = next((p for p in range(1, W // 2 + 1) if all(np.array_equal(V[t], V[t - p]) for t in range(G2, G2 - W // 2, -1))), None)
        gun = 'empty' if not seq[G2][o:].any() else f'{int(seq[G2][o:].sum())} cells'
        bel = below(seq, o, G2, tb, a=-76, b=0)
        k = ('units >= -76 periodic' if p else f'units >= -76: no period up to {W // 2}') \
            + '; units >= 0 ' + ('empty' if gun == 'empty' else 'not empty') + '; units -76..-1: ' + bel.split(',')[0]
        res[k] += 1; ex.setdefault(k, n); out.append(dict(n=n, period=p, gun=gun, below=bel))
    json.dump(dict(G=G2, sig=sig, rows=out), open(os.path.join(SCR, f'late_{sig}_{G2}.json'), 'w'))
    print(f'{len(todo)} guns not settled under {sig} in {src}, run to generation {G2} (train cut at unit {ulo}; units >= -76 exact; period sought over the last {W // 2} generations); {time.time() - t0_:.0f} s')
    for k, v in sorted(res.items(), key=lambda kv: -kv[1]):
        print(f'   {v:4d}  {k}   (e.g. gun {ex[k]})')
    print('   least periods of the units >= -76:', dict(sorted(Counter(r['period'] for r in out if r['period']).items())))


def c37(listfile, src='all_600_E.json'):
    guns, ids34 = distinct(listfile, False)
    d = json.load(open(os.path.join(SCR, src))); rows = d['rows']
    small = [r for r in rows if CMIN[r['n']] <= 37]
    print(f'{len(small)} distinct guns fit at C <= 37 (of {len(rows)}); of the 34: {sum(1 for r in small if r["review_id"] is not None)}')
    for sig in rows[0]['out']:
        ct = Counter(('RESTORED' if r['out'][sig]['restored'] else 'not restored') + '; below the gun: ' + r['out'][sig]['below'].split(',')[0] for r in small)
        print(f'   {sig}: ' + '; '.join(f'{v} {k}' for k, v in sorted(ct.items(), key=lambda kv: -kv[1])))


def report(rows, sigs):
    for sig in sigs:
        ct = Counter(); ex = {}
        for r in rows:
            x = r['out'][sig]
            k = 'RESTORED (the plain train, the gun as before)' if x['restored'] else f'gun region {x["gun"]}; below it: {x["below"]}'
            ct[k] += 1; ex.setdefault(k, []).append(r['n'])
        print(f' {sig}:')
        for k, v in sorted(ct.items(), key=lambda kv: -kv[1]):
            print(f'   {v:5d}  {k}   (e.g. gun {ex[k][0]})')
        surv = [r for r in rows if r['out'][sig]['below'] == 'the stream S' and r['out'][sig]['gun'] == 'period 4']
        ids = sorted(r['review_id'] for r in surv if r['review_id'] is not None)
        notin = [r['n'] for r in surv if r['review_id'] is None]
        missing = sorted(set(i for r in rows for i in [r['review_id']] if i is not None) - set(ids))
        print(f'   standing (period 4) with S below: {len(surv)} guns; of the review\'s 34: {len(ids)}; survivors not in the review\'s list: {notin}; of the review\'s list not survivors here: {missing}')


# ---------------------------------------------------------------------------------------------------------------
def run_line(cells, flips, N, G=None, ua=-8, top=20):
    """Least period P of the whole array at the end of the run (states compared) and the first generation g0 with
    state(t + P) = state(t) for every t from g0 to G - P.  (None, None) if no period up to 6N + 40."""
    G = G or 16 * N + 400; W = 6 * N + 40
    tb = T.Tube(ua, N + top); s = tb.arr(cells); hist = []
    for t in range(G + 1):
        if t in flips:
            tb.flip(s, flips[t])
        hist.append(s)
        assert tb.ends_dead(s), 'the line reached the end of the array'
        if t < G:
            s = tb.step(s)
    P = next((p for p in range(1, W) if np.array_equal(hist[G], hist[G - p])), None)
    if P is None:
        return None, None, None, tb, hist
    g0 = G - P
    while g0 > 0 and np.array_equal(hist[g0 - 1], hist[g0 - 1 + P]):
        g0 -= 1
    pops = [int(h.sum()) for h in hist[G - P + 1:G + 1]]
    return g0, P, (min(pops), max(pops)), tb, hist


def gun_at(cap, N):
    """The gun with its first free unit at N: for odd N the gun two generations on (one unit of the train)."""
    if N % 2 == 0:
        return frozenset(T.tr(tuple(c), N - KS) for c in cap)
    tb = T.Tube(-40, UB); s = tb.step(tb.arr(objs.train0('5f', -40, KS) | frozenset(tuple(c) for c in cap)), 2)
    return frozenset(T.tr(c, N - KS) for c in tb.ucells(s, KS, UB))


def make_line(cap, N, end=None):
    cells, utop = end or objs.push_line_end()
    return frozenset(cells) | objs.train0('5f', utop + 1, N) | gun_at(cap, N)


def clock(Ns):
    i, cap = objs.guns34()[0]; E = objs.kinds5f()['E']; t0 = time.time(); ok = True
    for N in Ns:
        y0 = make_line(cap, N)
        a0, Pa, pa, _, _ = run_line(y0, {}, N, G=6 * N + 100)
        g0, P, pops, tb, hist = run_line(y0, {1: [T.tr(c, 32) for c in E]}, N)
        good = (a0, Pa) == (0, 4) and P == 4 * N - 12; ok &= good
        print(('PASS' if good else 'FAIL') + f' gun {i}, end 70, N = {N}: alone: period {Pa} from generation {a0}, {pa[0]}..{pa[1]} cells; E alone at unit 32: least period {P} '
              f'(4N - 12 = {4 * N - 12}) from generation {g0} (4N - 72 = {4 * N - 72}), {pops[0]}..{pops[1]} cells', flush=True)
    print(('ALL PASS' if ok else 'SOME FAIL') + f': {len(Ns)} lengths; {time.time() - t0:.0f} s')


def M(c):
    return (c[2] - 4, c[1], c[0] + 4)


def mirrored_end(cap, how='train4'):
    """A receiving end (absorber frame: the (fb) train on units < 6, cap = cells of units >= 6 at generation 0) as an
    end at the low end of the (5f) train at its generation 0: mirror, then the generation and the place at which ten
    units above it are train0('5f'), searched.  Two generations fit, one unit apart.  how='train4': the one whose
    train starts at an even unit, moved so that the train starts at unit 4 (every end then has the same number of
    train units for a given N).  how='low0': the one whose lowest unit is even, moved so that the lowest unit is 0
    (the review's placement: the train starts where the end stops).  Returns (cells, utop): the train starts at utop + 1."""
    tb = T.Tube(-70, 40)
    s = tb.arr(objs.train0('fb', -60, KS) | frozenset(tuple(c) for c in cap)); found = []
    for t in range(4):
        m0 = frozenset(M(c) for c in tb.ucells(s, -40, 40))         # the cut tail at -60 cannot reach -40 in 3 steps
        for sh in (0, 1):                                           # the mirror image as it is, and moved one unit
            m = frozenset(T.tr(c, sh) for c in m0)
            lo = min(T.unit(c) for c in m)
            for a in range(lo + 1, lo + 14):                        # first unit of the train: units a..a+9 are train0
                if frozenset(c for c in m if a <= T.unit(c) < a + 10) == objs.train0('5f', a, a + 10) \
                        and frozenset(c for c in m if T.unit(c) == a - 1) != objs.train0('5f', a - 1, a):
                    found.append((a, lo, frozenset(c for c in m if T.unit(c) < a))); break
        s = tb.step(s)
    assert len(found) == 2, 'alignment'
    if how == 'train4':
        a, lo, cells = next(f for f in found if f[0] % 2 == 0)
        return frozenset(T.tr(c, 4 - a) for c in cells), 3
    assert found[0][1] % 2 != found[1][1] % 2
    a, lo, cells = next(f for f in found if f[1] % 2 == 0)
    return frozenset(T.tr(c, -lo) for c in cells), a - 1 - lo


FAM_ST = [(0, 1, 2), (0, 1, 4)]; FAM_SITES = [(1, 0, 0), (1, 0, 2), (1, 0, 4), (0, 2, 3)]


def code(tb, U):
    """The review's family code per unit: both stators on and nothing else but the four sites -> a hex digit."""
    st = [tb.bi[c] for c in FAM_ST]; si = [tb.bi[c] for c in FAM_SITES]; fam = np.zeros(tb.nc, bool); fam[st + si] = True
    return ''.join('_' if not u.any() else ('%x' % sum(int(u[si[k]]) << k for k in range(4)) if u[st].all() and not u[~fam].any() else '#') for u in U)


def after_E(cap, end, N):
    E = objs.kinds5f()['E']
    y0 = make_line(cap, N, end)
    a0, Pa, pa, _, _ = run_line(y0, {}, N, G=6 * N + 100)
    if not (a0 == 0 and Pa is not None and Pa <= 4):
        return 'the line alone is not periodic from generation 0'
    g0, P, pops, tb, hist = run_line(y0, {1: [T.tr(c, 32) for c in E]}, N)
    if P is None:
        return f'no period up to {6 * N + 40} by generation {16 * N + 400}'
    if P > 8:
        return f'CLOCK of period {P} = 4N - {4 * N - P}'
    c = code(tb, tb.units(hist[-1])[8 - tb.ua:N - 6 - tb.ua])
    if set(c) <= set('7df'):
        return 'wire B between the caps' + ('' if set(c) == {'7'} else ', with units of B-prime')
    if pops[1] < 100:
        return 'debris (under 100 cells)'
    return f'another standing object (period {P})'


def heals(cap, end, N):
    """One hole (the kind H at unit 40, generation 1) on the line: is the run equal to the line alone within 300 generations?"""
    y0 = make_line(cap, N, end); tb = T.Tube(-8, N + 20); a = tb.step(tb.arr(y0)); b = a.copy()
    tb.flip(b, [T.tr(c, 40) for c in objs.kinds5f()['H']])
    for g in range(300):
        a = tb.step(a); b = tb.step(b)
        if np.array_equal(a, b):
            return True
    return False


def clockguns(N=80):
    t0 = time.time(); guns = objs.guns34(); w = objs.caps()['receiving']
    e70 = mirrored_end(next(e['cap'] for e in w if e['i'] == 70))
    assert e70 == objs.push_line_end() and e70 == mirrored_end(next(e['cap'] for e in w if e['i'] == 70), 'low0'), 'my mirrored end 70 is not the end of the push\'s line record'
    res = Counter(r for r in (after_E(cap, e70, N) for i, cap in guns))
    print(f'N = {N}, E alone at unit 32, the 34 guns with end 70 (my mirrored end 70 is cell for cell the end of the push\'s line record): {dict(res)}')
    for how, txt in (('train4', 'every end placed so that the train starts at unit 4: N - 4 units of train'),
                     ('low0', 'the review\'s placement, the end\'s lowest unit at 0: N - (length of the end) units of train')):
        res = Counter()
        for e in w:
            end = mirrored_end(e['cap'], how)
            heal = 'heals a hole' if e['out'][0] == 'healed' else 'does not heal a hole'
            assert heals(guns[0][1], end, N) == (e['out'][0] == 'healed'), 'the push\'s census column and my hole test disagree'
            res[(heal, f'end {end[1] + 1} units long' if how == 'low0' else '', after_E(guns[0][1], end, N))] += 1
        print(f'gun {guns[0][0]} with the {len(w)} caps of wireB_caps.json, {txt} ("heals a hole": the push\'s census column, equal to my own test on the line for every cap):')
        for k, v in sorted(res.items()):
            print(f'   {v:4d}  cap that {k[0]}{", " + k[1] if k[1] else ""}: {k[2]}')
    print(f'{time.time() - t0:.0f} s')


def train_units(y0, N):
    """How many units below the gun's first unit N are the plain train at all four generations of the line alone."""
    tb = T.Tube(-8, N + 20); s = tb.arr(y0); n = N + 8
    for t in range(4):
        eq = (tb.units(s)[:N + 8] == pat_arr(tb, 'train', t, -8, N)).all(1)
        k = 0
        while k < len(eq) and eq[len(eq) - 1 - k]:
            k += 1
        n = min(n, k); s = tb.step(s)
    return n


def ends37(listfile, N=80):
    """Gun 723 with every distinct receiving end of a list (the output of the review's enum7.py fb 37), E alone.  Ends
    in the review's placement (lowest unit at 0)."""
    d = json.load(open(listfile)); assert d['complete'] and d['frame'] == 'fb'
    t0 = time.time(); i, cap = objs.guns34()[0]; ends = {}
    for e in d['list']:
        end = mirrored_end(e, 'low0')
        ends.setdefault(end[0], end)
    capset = {mirrored_end(e['cap'], 'low0')[0] for e in objs.caps()['receiving']}
    res = Counter(); n_heal = 0; n_clock = 0; law = Counter(); notp = 0
    for cells, end in ends.items():
        y0 = make_line(cap, N, end)
        a0, Pa, pa, _, _ = run_line(y0, {}, N, G=6 * N + 100)
        if not (a0 == 0 and Pa is not None and Pa <= 4):
            notp += 1; continue
        h = heals(cap, end, N); out = after_E(cap, end, N); n = train_units(y0, N)
        res[('heals a hole' if h else 'does not heal a hole', 'in wireB_caps.json' if cells in capset else 'not in wireB_caps.json', out)] += 1
        if h:
            n_heal += 1; n_clock += out.startswith('CLOCK')
            law[(f'end {end[1] + 1} units long, {n} units of the line are the plain train at all four generations', out + (f' = 4 x {n} + {int(out.split()[3]) - 4 * n}' if out.startswith('CLOCK') else ''))] += 1
    print(f'{len(d["list"])} list entries at C <= {d["C"]}, {len(ends)} distinct ends (as mirrored cell sets, lowest unit at 0); lines not of period 4 from generation 0: {notp}; gun {i}, N = {N}, E alone at unit 32:')
    for k, v in sorted(res.items()):
        print(f'   {v:4d}  end that {k[0]}, {k[1]}: {k[2]}')
    print(f'ends that heal a hole: {n_heal}; of them a clock after E alone: {n_clock}')
    print('the healing ends by length:')
    for k, v in sorted(law.items()):
        print(f'   {v:4d}  {k[0]}: {k[1]}')
    print(f'{time.time() - t0:.0f} s')


def cross(listfile, K=24, N=80, seed=5):
    """Each of the 34 guns with K healing ends drawn at random from the list (gun 723 excepted: ends37 ran all)."""
    import random
    d = json.load(open(listfile)); t0 = time.time(); guns = objs.guns34(); ends = {}
    for e in d['list']:
        end = mirrored_end(e, 'low0'); ends.setdefault(end[0], end)
    ends = [ends[k] for k in sorted(ends, key=sorted)]
    heal = [e for e in ends if heals(guns[0][1], e, N)]
    rng = random.Random(seed); res = Counter(); bad = []
    for i, cap in guns[1:]:
        for e in rng.sample(heal, K):
            y0 = make_line(cap, N, e); out = after_E(cap, e, N); n = train_units(y0, N)
            ok = out.startswith('CLOCK') and int(out.split()[3]) == 4 * n + 4
            res[out if not ok else f'a clock of period 4 x (units of plain train) + 4 (n = {n})'] += 1
            if not ok:
                bad.append((i, sorted(e[0])[:3], out))
    print(f'{len(guns) - 1} guns x {K} of the {len(heal)} healing ends at C <= {d["C"]} (random, seed {seed}), N = {N}, E alone: {dict(res)}; exceptions: {bad[:5]}; {time.time() - t0:.0f} s')


def orbit_oracle():
    """The exact-orbit statement on reference/oracle.py itself: for each of the 34 guns, the changed gun (units >= 0
    at generation 240 after E, from my stepper) on S cut at unit -60, four generations of oracle.step on an array
    where nothing wraps: the units >= -24 are cell for cell what they were, and my stepper equals the oracle at each
    of the four generations."""
    import validate as V
    guns = objs.guns34(); tb, base, ulo = setup(240, 84); o = -tb.ua; t0 = time.time(); ok = True
    R = T.Tube(-64, UB); bx = V.Box(R)
    for i, cap in guns:
        seq, _ = run_gun(tb, base, cap, 'E', 240, 240)
        a = R.zeros(); R.units(a)[4:64] = pat_arr(R, 'S', 240, -60, 0); R.units(a)[64:] = seq[240][o:]
        h = bx.arr(R.cells(a)); s = a; same = True
        for g in range(4):
            h = V.oracle.step(h, bx.m); s = R.step(s)
            assert bx.margin_dead(h)
            same &= bx.same(h, s)
        orbit = np.array_equal(R.units(a)[40:], R.units(s)[40:]) and np.array_equal(h[bx.ix[0], bx.ix[1], bx.ix[2]].reshape(R.nu, R.nc)[40:], R.units(a)[40:])
        ok &= same and orbit
        print(('PASS' if same and orbit else 'FAIL') + f' gun {i}: oracle.step x 4 on the array {bx.shape}: units >= -24 unchanged: {orbit}; my stepper = oracle at each generation: {same}')
    print(('ALL PASS' if ok else 'SOME FAIL') + f': {len(guns)} guns; {time.time() - t0:.0f} s')


def main():
    mode = sys.argv[1]
    if mode == 'stream':
        stream()
    elif mode == 'survive':
        survive(int(sys.argv[2]) if len(sys.argv) > 2 else 1000)
    elif mode == 'list':
        distinct(sys.argv[2])
    elif mode == 'all':
        G = int(sys.argv[3]) if len(sys.argv) > 3 else 600
        sigs = sys.argv[4].split(',') if len(sys.argv) > 4 else ['E', 'N1', 'EE', 'U']
        classify_all(sys.argv[2], G, sigs)
    elif mode == 'late':
        late(sys.argv[2], int(sys.argv[3]), *(sys.argv[4:6]))
    elif mode == 'c37':
        c37(sys.argv[2], *(sys.argv[3:4]))
    elif mode == 'clock':
        clock([int(x) for x in sys.argv[2:]] or list(range(80, 122, 2)))
    elif mode == 'clockguns':
        clockguns()
    elif mode == 'places':
        places()
    elif mode == 'cross':
        cross(sys.argv[2])
    elif mode == 'orbit':
        orbit_oracle()
    elif mode == 'ends37':
        ends37(sys.argv[2])


if __name__ == '__main__':
    main()
