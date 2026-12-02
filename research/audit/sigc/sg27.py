#!/usr/bin/env python3
"""SG27 with the audit's sparse stepper (sparse.py): oscillators beside the running line, each sent a hole.

    python3 sg27.py divider [N]                 the divider's oscillator at every place and phase (the definitions of
                                                research/signals/divgap.py, rewritten): standing placements, gap runs,
                                                healed / destroys / kills the gun / listener
    python3 sg27.py sample --K 16 --seed 11 [--zone 4,7] [--rakes 4] [--part i/n] [--out F.jsonl]
                                                a NEW sample of placements of the 99 catalogue oscillators beside the
                                                line N = 12 (own sampler, own seed), each sent a hole on each of up to
                                                `rakes` consecutive rakes

    python3 sg27.py replay --K 150 --seed 3 [--zone 4,7]
                                                the PRODUCER's sample again, placement for placement (the random
                                                stream of gapstream.py reproduced), with my stepper

    python3 sg27.py recheck F.jsonl ...         the runs of `sample` that did not heal, judged again with a stricter
                                                test of the gun (the free line's stream on units 9..11)
    python3 sg27.py dup --K 40 --seed 9         are gapstream.py's two gaps the same run for odd periods?

Read from committed files, cells only: research/signals/objects/line-C.json (capA, unit, gun, hole_start),
research/signals/objects/divider-C8.json (capA, unit, gun, osc), research/clockwork/objects/C*.cells.
Reused as definitions (research/signals/gapstream.py, divgap.py): the line as capA + N units + gun; a placement = a
lattice symmetry, a phase and an even translation of the oscillator that does not overlap the line's cycle and whose
halo (cells and their neighbours) meets the halo of the zone's units and of nothing else; kept if after 2P + 8
generations beside the plain stream the oscillator is its free orbit on its support; a hole = the one cell hole_start
of a rake removed at an odd generation; healed = the holed run equal to the plain run within 200 generations.

Differences from gapstream.py, on purpose: another seed and another random stream (numpy's), so other placements; the
hole is put on each of up to four consecutive rakes at unit 11 (four arrival times 4 generations apart; gapstream
used two detections); and the gun counts as alive only if rakes still reach unit 11 (the README's own correction).
"""
import sys, os, json, glob, time, math, argparse, itertools
from collections import Counter
import numpy as np
import tube as T, sparse as S

SIG = os.path.join(T.ROOT, 'research', 'signals', 'objects')
M, B = S.M, S.B
ux = lambda K: ((K // (M * M)) - B) >> 1            # unit of each key
shift = lambda d: d[0] * M * M + d[1] * M + d[2]
trk = lambda K, u: K + shift((2 * u, 0, -2 * u))


def halo(K):
    ax = np.where((K // (M * M)) & 1 == 1, 0, np.where((K // M) & 1 == 1, 1, 2))
    return np.unique(np.concatenate([K, (K[:, None] + S.OFFK[ax]).ravel()]))


def meets(A, C):
    return bool(np.isin(A, C, assume_unique=True).any())


def read_cells(fn):
    out = []
    for line in open(fn):
        line = line.split('#')[0].split()
        if len(line) == 3:
            out.append(tuple(map(int, line)))
    return out


def line_cycle(ob, N, settle):
    T_ = lambda k: [tuple(c) for c in ob[k]]
    x = S.enc(T_('capA') + [T.tr(c, k) for c in T_('unit') for k in range(N)] + [T.tr(c, N) for c in T_('gun')])
    return x


# --------------------------------------------------------------------------------------------------------------
def divider(N):
    ob = json.load(open(os.path.join(SIG, 'divider-C8.json')))
    base = line_cycle(ob, N, 0); hs0 = (0, 0, 5); t0 = time.time()
    orb = [S.enc([tuple(c) for c in ob['osc']])]
    for _ in range(7):
        orb.append(S.step(orb[-1]))
    assert S.same(S.step(orb[-1]), orb[0])
    res = Counter(); stands = []
    for j in range(-20, 6):
        for k in range(8):
            fo = [trk(orb[(k + i) % 8], N + j) for i in range(8)]
            sup = np.unique(np.concatenate(fo)); us = ux(sup)
            if us.min() < 3 or us.max() > N + 3 or meets(sup, base):
                continue
            gz = lambda s: s[(((s // (M * M)) - B) >= 2 * N) & ~np.isin(s, sup, assume_unique=True)]
            ophase = lambda s: next((i for i in range(8) if np.array_equal(s[np.isin(s, sup, assume_unique=True)], fo[i])), None)
            x = S.union(base, fo[0]); xs = [x]; G = 2 * N + 100; kept = True
            for t in range(1, G + 1):
                x = S.step(x); xs.append(x)
                if not np.array_equal(x[np.isin(x, sup, assume_unique=True)], fo[t % 8]):
                    kept = False; break
            if not kept:
                res['placement: oscillator changed'] += 1; continue
            g = [gz(xs[G - i]) for i in range(5)]
            if not (np.array_equal(g[0], g[4]) and not np.array_equal(g[0], g[2])):
                res['placement: gun not period 4'] += 1; continue
            stands.append((j, k)); lo_u = int(us.min()); hi_u = int(us.max())
            for t in range(2 * N + 41, 2 * N + 48, 2):
                for u in range(lo_u - 1, N):
                    q = S.enc([T.tr(hs0, u)])
                    if not S.has(xs[t], q):
                        continue
                    p_, g_ = xs[t], S.minus(xs[t], q); out = None
                    for s in range(400):
                        p_ = S.step(p_); g_ = S.step(g_)
                        if np.array_equal(p_, g_):
                            out = 'healed'; break
                    if out is None:
                        p_ = S.step(p_, 1200); g_ = S.step(g_, 1200)
                        ph_p, ph_g, gp, gg = [], [], [], []
                        for s in range(16):
                            ph_p.append(ophase(p_)); ph_g.append(ophase(g_)); gp.append(gz(p_)); gg.append(gz(g_))
                            p_ = S.step(p_); g_ = S.step(g_)
                        alive = lambda ph: all(v is not None for v in ph)
                        gun = lambda G_: all(np.array_equal(G_[i], G_[i % 4]) for i in range(16)) and not np.array_equal(G_[0], G_[2])
                        out = 'destroys oscillator' if not alive(ph_g) else ('kills gun, oscillator kept' if not gun(gg) else 'LISTENER?')
                        if out == 'LISTENER?':
                            print(f'  LISTENER? shift {j} phase {k}: gap at unit {u} generation {t}', flush=True)
                    res[('upstream' if u > hi_u else 'beside/downstream', out)] += 1
    print(f'N = {N}: {len(stands)} standing placements (shift, phase): {stands}')
    tot = Counter()
    for k_, v in sorted(res.items(), key=str):
        print(' ', k_, v)
        if isinstance(k_, tuple):
            tot[k_[1]] += v
    print(f'  gap runs: {sum(tot.values())}: {dict(tot)}; {time.time() - t0:.0f} s')


# --------------------------------------------------------------------------------------------------------------
PERMS = [(p, s) for p in itertools.permutations(range(3)) for s in itertools.product((1, -1), repeat=3)]


def sample(a):
    pi, pn = map(int, a.part.split('/')); N = 12
    ln = json.load(open(os.path.join(SIG, 'line-C.json'))); hs0 = tuple(ln['hole_start'])
    x = S.step(line_cycle(ln, N, 0), 2 * N + 8)
    TG = [x]
    for _ in range(3):
        TG.append(S.step(TG[-1]))
    assert S.same(S.step(TG[3]), TG[0]) and not S.same(TG[2], TG[0])
    allT = np.unique(np.concatenate(TG))
    za, zb_ = map(int, a.zone.split(','))
    u = ux(allT); zmask = ((u >= za) & (u <= zb_)) | ((u < 0) if za == 0 else False)
    zone, rest = allT[zmask], allT[~zmask]
    Hz, Hr = halo(zone), halo(rest)
    hzc = np.array(list(S.dec(Hz))); zbox = [(int(hzc[:, i].min()), int(hzc[:, i].max())) for i in range(3)]
    hole11 = S.enc([T.tr(hs0, 11)]); hole10 = S.enc([T.tr(hs0, 10)])
    gunc = lambda s: s[ux(s) >= N]
    files = sorted(glob.glob(os.path.join(T.ROOT, 'research', 'clockwork', 'objects', 'C*.cells')))[pi::pn]
    rng = np.random.default_rng(a.seed * 7919 + pi); t0 = time.time(); tot = Counter(); nplace = 0
    out = open(a.out, 'w') if a.out else None
    for fn in files:
        O = read_cells(fn); name = os.path.basename(fn)[:-6]
        K0 = S.enc(O); y = K0; P = 0
        for k in range(1, 400):
            y = S.step(y)
            if S.same(y, K0):
                P = k; break
        if not P:
            print(f'{name}: no period under 400, skipped'); continue
        pick = []; seen = set(); tries = 0
        while len(pick) < a.K and tries < 400 * a.K:
            tries += 1
            p, s = PERMS[rng.integers(48)]
            o = S.step(S.enc([(s[0] * q[p[0]], s[1] * q[p[1]], s[2] * q[p[2]]) for q in O]), int(rng.integers(P)))
            oc = np.array(list(S.dec(o))); obox = [(int(oc[:, i].min()), int(oc[:, i].max())) for i in range(3)]
            d = [2 * int(rng.integers((zbox[i][0] - obox[i][1] - 2) // 2, (zbox[i][1] - obox[i][0] + 2) // 2 + 1)) for i in range(3)]
            Sk = o + shift(d)
            key = Sk.tobytes()
            if key in seen:
                continue
            hS = halo(Sk)
            if meets(Sk, allT) or not meets(hS, Hz) or meets(hS, Hr):
                continue
            seen.add(key); pick.append(Sk)
        res = Counter(); nplace += len(pick)
        for Sk in pick:
            orb = [Sk]
            for _ in range(P - 1):
                orb.append(S.step(orb[-1]))
            sup = np.unique(np.concatenate(orb)); supx = S.minus(sup, allT)
            orbx = [o_[~np.isin(o_, allT, assume_unique=True)] for o_ in orb]
            phase = lambda s: next((k for k in range(P) if np.array_equal(s[np.isin(s, supx, assume_unique=True)], orbx[k])), None)
            tw = 2 * P + 8
            y = S.step(S.union(Sk, TG[0]), tw)
            if phase(y) != tw % P:
                res['plain lost early'] += 1; continue
            # the plain run on from tw: the odd generations at which a rake's hole cell is live at unit 11 (else 10)
            t = tw; plain = {tw: y}
            for t in range(tw + 1, tw + 64):
                plain[t] = S.step(plain[t - 1])
            odd = [t for t in range(tw + 1, tw + 64) if t % 2 == 1]
            tgs = [(t, hole11) for t in odd if S.has(plain[t], hole11)] or [(t, hole10) for t in odd if S.has(plain[t], hole10)]
            if not tgs:
                res['plain: no rake upstream (gun disturbed)'] += a.rakes; continue
            for k, (tg, q) in enumerate(tgs[:a.rakes]):
                p_, g_ = plain[tg], S.minus(plain[tg], q); healed = None
                for s in range(1, 201):
                    p_ = S.step(p_); g_ = S.step(g_)
                    if np.array_equal(p_, g_):
                        healed = s; break
                if healed is not None:
                    res['healed'] += 1; continue
                p_ = S.step(p_, 1200); g_ = S.step(g_, 1200)
                L = 2 * (4 * P // math.gcd(4, P))
                pp, gp, pg, gg, pr, gr = [], [], [], [], False, False
                for s in range(L):
                    pp.append(phase(p_)); gp.append(phase(g_)); pg.append(gunc(p_)); gg.append(gunc(g_))
                    pr |= S.has(p_, hole11) or S.has(p_, hole10); gr |= S.has(g_, hole11) or S.has(g_, hole10)
                    p_ = S.step(p_); g_ = S.step(g_)
                plive = all(v is not None for v in pp); glive = all(v is not None for v in gp)
                pgun = pr and all(np.array_equal(pg[i], pg[i % 4]) for i in range(L)) and not np.array_equal(pg[2], pg[0])
                ggun = gr and all(np.array_equal(gg[i], gg[i % 4]) for i in range(L)) and not np.array_equal(gg[2], gg[0])
                v = 'plain lost later' if not plive else ('gap destroys the oscillator' if not glive else ('plain: gun dead later' if not pgun else
                    ('gap kills the gun, oscillator kept' if not ggun else ('LISTENER?' if not np.array_equal(p_, g_) else 'healed after 200'))))
                res[v] += 1
                rec = dict(osc=name, P=P, cells=sorted(S.dec(Sk)), rake=k, tg=tg, verdict=v, pop=(len(p_), len(g_)),
                           shift=((gp[0] - pp[0]) % P if plive and glive else None))
                if v == 'LISTENER?':
                    print('  LISTENER?', json.dumps({k_: rec[k_] for k_ in rec if k_ != 'cells'}), flush=True)
                if out:
                    out.write(json.dumps(rec) + '\n'); out.flush()
        tot.update(res)
        print(f'{name}: P={P}, {len(pick)} placements: {dict(res)} [{time.time() - t0:.0f}s]', flush=True)
    runs = sum(v for k, v in tot.items() if k != 'plain lost early')
    print(f'zone {a.zone}, part {a.part}, K={a.K}, seed {a.seed}, up to {a.rakes} rakes: {len(files)} oscillators, {nplace} placements, {tot["plain lost early"]} lost early, '
          f'{runs} gap runs: {dict(tot)}; {time.time() - t0:.0f}s')


def replay(a):
    """The producer's own sample, placement for placement: gapstream.py's random stream (random.Random(seed * 1000 +
    part), the same draws in the same order, the same acceptance test) and its two gaps per placement, with my
    stepper and my code for everything else.  Totals are then comparable number for number with the README's."""
    import random
    pi, pn = map(int, a.part.split('/')); N = 12
    ln = json.load(open(os.path.join(SIG, 'line-C.json'))); hs0 = tuple(ln['hole_start'])
    x = S.step(line_cycle(ln, N, 0), 2 * N + 8)
    TG = [x]
    for _ in range(3):
        TG.append(S.step(TG[-1]))
    assert S.same(S.step(TG[3]), TG[0]) and not S.same(TG[2], TG[0])
    allT = np.unique(np.concatenate(TG))
    za, zb_ = map(int, a.zone.split(','))
    u = ux(allT); zmask = ((u >= za) & (u <= zb_)) | ((u < 0) if za == 0 else False)
    zone, rest = allT[zmask], allT[~zmask]
    Hz, Hr = halo(zone), halo(rest)
    hzc = np.array(list(S.dec(Hz))); zb = [(int(hzc[:, i].min()), int(hzc[:, i].max())) for i in range(3)]
    hole = {uu: S.enc([T.tr(hs0, uu)]) for uu in (10, 11)}
    gunc = lambda s: s[ux(s) >= N]
    files = sorted(glob.glob(os.path.join(T.ROOT, 'research', 'clockwork', 'objects', 'C*.cells')))[pi::pn]
    rng = random.Random(a.seed * 1000 + pi); t0 = time.time(); tot = Counter(); nplace = 0
    out = open(a.out, 'w') if a.out else None
    for fn in files:
        O = read_cells(fn); name = os.path.basename(fn)[:-6]
        K0 = S.enc(O); y = K0; P = 0
        for k in range(1, 400):
            y = S.step(y)
            if S.same(y, K0):
                P = k; break
        if not P:
            continue
        gis = list(range(48)); cache = {}

        def image(gi, r):
            if (gi, r) not in cache:
                if r == 0:
                    p, s = PERMS[gi]; o = S.enc([tuple(s[k] * q[p[k]] for k in range(3)) for q in O])
                else:
                    o = S.step(image(gi, r - 1)[0])
                oc = np.array(list(S.dec(o)))
                cache[(gi, r)] = (o, [(int(oc[:, i].min()), int(oc[:, i].max())) for i in range(3)])
            return cache[(gi, r)]
        pick = []; seen = set(); tries = 0
        while len(pick) < a.K and tries < 400 * a.K:
            tries += 1
            gi = rng.choice(gis)
            o, ob = image(gi, rng.randrange(P))
            d = [2 * rng.randrange((zb[i][0] - ob[i][1] - 2) // 2, (zb[i][1] - ob[i][0] + 2) // 2 + 1) for i in range(3)]
            Sk = o + shift(d); key = Sk.tobytes()
            if key in seen:
                continue
            hS = halo(Sk)
            if meets(Sk, allT) or not meets(hS, Hz) or meets(hS, Hr):
                continue
            seen.add(key); pick.append(Sk)
        res = Counter(); nplace += len(pick)
        for Sk in pick:
            orb = [Sk]
            for _ in range(P - 1):
                orb.append(S.step(orb[-1]))
            sup = np.unique(np.concatenate(orb)); supx = S.minus(sup, allT)
            orbx = [o_[~np.isin(o_, allT, assume_unique=True)] for o_ in orb]
            phase = lambda s: next((k for k in range(P) if np.array_equal(s[np.isin(s, supx, assume_unique=True)], orbx[k])), None)
            tw = 2 * P + 8
            y = S.step(S.union(Sk, TG[0]), tw)
            if phase(y) != tw % P:
                res['plain lost early'] += 1; continue
            for k in range(2):
                plain = S.step(y); tt = tw + 1; cnt = 0; us = []
                while tt < tw + 60:
                    us = [uu for uu in (10, 11) if S.has(plain, hole[uu])]
                    if us:
                        if cnt == k:
                            break
                        cnt += 1
                    plain = S.step(plain, 2); tt += 2
                if tt >= tw + 60:
                    res['plain: no rake upstream (gun disturbed)'] += 1; continue
                p_, g_ = plain, S.minus(plain, hole[us[0]]); healed = None
                for s in range(1, 201):
                    p_ = S.step(p_); g_ = S.step(g_)
                    if np.array_equal(p_, g_):
                        healed = s; break
                if healed is not None:
                    res['healed'] += 1; continue
                p_ = S.step(p_, 1200); g_ = S.step(g_, 1200)
                L = 2 * (4 * P // math.gcd(4, P))
                pp, gp, pg, gg, pr, gr = [], [], [], [], False, False
                for s in range(L):
                    pp.append(phase(p_)); gp.append(phase(g_)); pg.append(gunc(p_)); gg.append(gunc(g_))
                    pr |= S.has(p_, hole[10]) or S.has(p_, hole[11]); gr |= S.has(g_, hole[10]) or S.has(g_, hole[11])
                    p_ = S.step(p_); g_ = S.step(g_)
                plive = all(v is not None for v in pp); glive = all(v is not None for v in gp)
                pgun = all(np.array_equal(pg[i], pg[i % 4]) for i in range(L)) and not np.array_equal(pg[2], pg[0])
                ggun = all(np.array_equal(gg[i], gg[i % 4]) for i in range(L)) and not np.array_equal(gg[2], gg[0])
                # the README's tally (gapstream.py --summary): the gapped run's gun is tested before the plain run's
                v = 'plain lost later' if not plive else ('gap destroys the oscillator' if not glive else ('oscillator kept, gun dead in the gapped run' if not ggun else
                    ('plain: gun dead later' if not pgun else 'LISTENER? (by gapstream.py\'s test)')))
                res[v] += 1
                if v.startswith('LISTENER') and pr and gr:
                    res['   of these with rakes still reaching unit 10/11 in both runs'] += 1
                if v.startswith('oscillator kept') and not pgun:
                    res['   of these with the gun dead in the plain run too'] += 1
                if out:
                    out.write(json.dumps(dict(osc=name, P=P, cells=sorted(S.dec(Sk)), gap_k=k, tg=tt, verdict=v, plain_gun=pgun, gap_gun=ggun, rakes=(pr, gr), pop=(len(p_), len(g_)))) + '\n'); out.flush()
        tot.update(res)
        print(f'{name}: P={P}, {len(pick)} placements: {dict(res)} [{time.time() - t0:.0f}s]', flush=True)
    runs = sum(v for k, v in tot.items() if k != 'plain lost early' and not k.startswith('   '))
    print(f'REPLAY of gapstream.py --K {a.K} --seed {a.seed} --zone {a.zone} --part {a.part}: {len(files)} oscillators, {nplace} placements, {tot["plain lost early"]} lost early, '
          f'{runs} gap runs: {dict(tot)}; {time.time() - t0:.0f}s')


def dup(a):
    """gapstream.py's two gaps per placement, for the oscillators of odd period: the first is hole_start removed at
    unit 11 at generation 2P + 9, the second hole_start removed at unit 10 two generations later.  Are the two runs
    the same run?  Tested on placements drawn as in `sample`: the state of the first, four generations after its gap,
    against the state of the second, two generations after its gap."""
    N = 12; ln = json.load(open(os.path.join(SIG, 'line-C.json'))); hs0 = tuple(ln['hole_start'])
    x = S.step(line_cycle(ln, N, 0), 2 * N + 8); TG = [x]
    for _ in range(3):
        TG.append(S.step(TG[-1]))
    allT = np.unique(np.concatenate(TG)); u = ux(allT); zmask = (u >= 4) & (u <= 7)
    Hz, Hr = halo(allT[zmask]), halo(allT[~zmask])
    hzc = np.array(list(S.dec(Hz))); zbox = [(int(hzc[:, i].min()), int(hzc[:, i].max())) for i in range(3)]
    h11, h10 = S.enc([T.tr(hs0, 11)]), S.enc([T.tr(hs0, 10)])
    rng = np.random.default_rng(a.seed); n = same = odd = lost = 0; t0 = time.time()
    for fn in sorted(glob.glob(os.path.join(T.ROOT, 'research', 'clockwork', 'objects', 'C*.cells'))):
        O = read_cells(fn); K0 = S.enc(O); y = K0; P = 0
        for k in range(1, 400):
            y = S.step(y)
            if S.same(y, K0):
                P = k; break
        if P % 2 == 0:
            continue
        odd += 1; got = 0; tries = 0
        while got < a.K and tries < 400 * a.K:
            tries += 1
            p, s = PERMS[rng.integers(48)]
            o = S.step(S.enc([(s[0] * q[p[0]], s[1] * q[p[1]], s[2] * q[p[2]]) for q in O]), int(rng.integers(P)))
            oc = np.array(list(S.dec(o))); obox = [(int(oc[:, i].min()), int(oc[:, i].max())) for i in range(3)]
            Sk = o + shift([2 * int(rng.integers((zbox[i][0] - obox[i][1] - 2) // 2, (zbox[i][1] - obox[i][0] + 2) // 2 + 1)) for i in range(3)])
            hS = halo(Sk)
            if meets(Sk, allT) or not meets(hS, Hz) or meets(hS, Hr):
                continue
            got += 1
            orb = [Sk]
            for _ in range(P - 1):
                orb.append(S.step(orb[-1]))
            supx = S.minus(np.unique(np.concatenate(orb)), allT)
            tw = 2 * P + 8; y = S.step(S.union(Sk, TG[0]), tw)
            if not np.array_equal(y[np.isin(y, supx, assume_unique=True)], orb[tw % P][~np.isin(orb[tw % P], allT, assume_unique=True)]):
                lost += 1; continue                                               # 'plain lost early': not a kept placement
            plain = S.step(y)                                                     # generation 2P + 9: 3 mod 4
            if not S.has(plain, h11):
                continue
            p2 = S.step(plain, 2)
            if not S.has(p2, h10):
                continue
            n += 1
            same += np.array_equal(S.step(S.minus(plain, h11), 4), S.step(S.minus(p2, h10), 2))
    print(f'{odd} oscillators of odd period, {lost} placements lost early, {n} kept placements with both gaps available: the two gapped runs are the same state 4 generations after the first gap in {same} of {n}; {time.time() - t0:.0f} s')


def recheck(files):
    """Every run of `sample` that did not heal, again, with a test that cannot be fooled by debris: the gun counts as
    alive only if units 9..11 (between every oscillator and the gun) are, cell for cell, the free line's at that
    generation, over 2 lcm(4, P) generations.  A listener = oscillator on its free orbit and gun alive in both runs,
    and the two states different."""
    N = 12; ln = json.load(open(os.path.join(SIG, 'line-C.json'))); hs0 = tuple(ln['hole_start'])
    x = S.step(line_cycle(ln, N, 0), 2 * N + 8); TG = [x]
    for _ in range(3):
        TG.append(S.step(TG[-1]))
    allT = np.unique(np.concatenate(TG)); h11, h10 = S.enc([T.tr(hs0, 11)]), S.enc([T.tr(hs0, 10)])
    up = lambda s: s[(ux(s) >= 9) & (ux(s) <= 11)]
    UP = [up(t_) for t_ in TG]
    for fn in files:
        tot = Counter(); t0 = time.time(); look = []
        for line in open(fn):
            r = json.loads(line); Sk = S.enc([tuple(c) for c in r['cells']]); P = r['P']; tg = r['tg']
            orb = [Sk]
            for _ in range(P - 1):
                orb.append(S.step(orb[-1]))
            supx = S.minus(np.unique(np.concatenate(orb)), allT)
            orbx = [o_[~np.isin(o_, allT, assume_unique=True)] for o_ in orb]
            phase = lambda s_: next((k for k in range(P) if np.array_equal(s_[np.isin(s_, supx, assume_unique=True)], orbx[k])), None)
            p_ = S.step(S.union(Sk, TG[0]), tg)
            q = h11 if S.has(p_, h11) else h10
            assert S.has(p_, q)
            g_ = S.minus(p_, q)
            p_ = S.step(p_, 1400); g_ = S.step(g_, 1400); t = tg + 1400
            L = 2 * (4 * P // math.gcd(4, P)); plive = glive = pgun = ggun = True; ps = gs = None
            for s_ in range(L):
                a, b = phase(p_), phase(g_)
                plive &= a is not None; glive &= b is not None
                pgun &= np.array_equal(up(p_), UP[t % 4]); ggun &= np.array_equal(up(g_), UP[t % 4])
                if s_ == 0:
                    ps, gs = a, b
                p_ = S.step(p_); g_ = S.step(g_); t += 1
            eq = np.array_equal(p_, g_)
            v = ('healed after more than 200 generations' if eq else
                 'plain run: oscillator lost' if not plive else
                 'plain run: no stream at units 9..11 (the line is already burnt or the gun dead)' if not pgun else
                 'the gap destroys the oscillator' if not glive else
                 'the gap kills the stream (oscillator kept)' if not ggun else
                 'LISTENER: oscillator and stream alive in both runs, states different')
            tot[v] += 1
            if v.startswith('LISTENER'):
                look.append((r['osc'], r['tg'], (gs - ps) % P, len(p_), len(g_)))
        print(f'{os.path.basename(fn)}: {sum(tot.values())} runs that did not heal within 200 generations: {dict(tot)}; listeners: {look}; {time.time() - t0:.0f} s', flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'recheck':
        recheck(sys.argv[2:])
    elif sys.argv[1] == 'divider':
        divider(int(sys.argv[2]) if len(sys.argv) > 2 else 16)
    else:
        ap = argparse.ArgumentParser(); ap.add_argument('mode')
        ap.add_argument('--K', type=int, default=16); ap.add_argument('--seed', type=int, default=11); ap.add_argument('--zone', default='4,7')
        ap.add_argument('--rakes', type=int, default=4); ap.add_argument('--part', default='0/1'); ap.add_argument('--out')
        a = ap.parse_args()
        {'replay': replay, 'dup': dup}.get(a.mode, sample)(a)
