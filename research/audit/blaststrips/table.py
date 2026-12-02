#!/usr/bin/env python3
"""Review of research/blast/strips: the tables.   python3 research/audit/blaststrips/table.py
Reads runs.txt (one line a run of sf.c) beside this file; pools runs of a vessel by summing deaths and exposure.
THEIRS is copied from research/blast/strips/data/table_out.txt (commit 2acf2af): ln tau_face by all first deaths and
with no firewall before, each with its error, and the firewall share in per cent."""
import math, os, sys
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
THEIRS = {
    'prism_5_3': (6.6463, 0.0032, 6.6459, 0.0032, 0.3), 'prism_5_4': (8.5488, 0.0032, 8.6088, 0.0033, 6.1),
    'prism_5_5': (9.8501, 0.0032, 10.4316, 0.0042, 44.3), 'prism_5_6': (10.2111, 0.0032, 12.1464, 0.0084, 85.6),
    'prism_5_7': (10.1553, 0.0032, 13.8044, 0.0198, 97.4), 'prism_5_8': (10.0451, 0.0032, 15.3496, 0.0455, 99.5),
    'prism_7_3': (8.1451, 0.0013, 8.1451, 0.0013, 0.0), 'prism_7_4': (11.0852, 0.0035, 11.0853, 0.0035, 0.0),
    'prism_7_5': (13.8443, 0.0050, 13.8464, 0.0050, 0.2), 'prism_7_6': (16.4680, 0.0091, 16.4981, 0.0093, 3.0),
    'prism_7_7': (18.7164, 0.0196, 19.1106, 0.0239, 32.6),
    'prism_9_3': (9.6765, 0.0013, 9.6765, 0.0013, 0.0), 'prism_9_4': (13.4191, 0.0058, 13.4191, 0.0058, 0.0),
    'prism_9_5': (16.9241, 0.0096, 16.9241, 0.0096, 0.0), 'prism_9_6': (20.3003, 0.0216, 20.3003, 0.0216, 0.0),
    'prism_11_3': (11.2205, 0.0041, 11.2205, 0.0041, 0.0), 'prism_11_4': (15.7560, 0.0129, 15.7560, 0.0129, 0.0),
    'prism_11_5': (19.9156, 0.0328, 19.9156, 0.0328, 0.0),
    'slab_4_0_3': (7.3920, 0.0022, 7.3959, 0.0022, 0.5), 'slab_4_0_4': (9.9219, 0.0041, 9.9235, 0.0041, 0.2),
    'slab_5_0_3': (9.2467, 0.0032, 9.2672, 0.0032, 2.2), 'slab_7_0_3': (12.1799, 0.0050, 12.8519, 0.0071, 49.6),
    'hull_9': (9.8219, 0.0018, 9.8219, 0.0018, 0.0),
}
# closed tubes, no firewall before (the lead's research/constant/out/points.txt as quoted in their table.py), girth x length
LEAD = {(3, 6): (11.0824, 0.0004), (3, 8): (14.6209, 0.0029), (4, 4): (9.9324, 0.0020), (4, 5): (12.4865, 0.0009),
        (4, 6): (14.9710, 0.0016), (4, 7): (17.4645, 0.0047), (5, 5): (15.6614, 0.0026), (5, 6): (18.7862, 0.0112),
        (5, 7): (21.8897, 0.0402), (6, 6): (22.5684, 0.0411), (6, 7): (26.4045, 0.1043)}

runs = []
for line in open(os.path.join(HERE, 'runs.txt')):
    if not line.startswith('RUN '):
        continue
    d = dict(kv.split('=', 1) for kv in line.split()[1:] if '=' in kv)
    d['vessel'] = d['vessel'].replace('.bin', '')
    runs.append(d)
INT = ['D_all', 'E_all', 'D_t3', 'E_t3', 'D_k', 'E_k', 'same', 'walls', 'sealed_before_death_no_wall', 'sealed_periodic',
       'sealed_periodic_no_wall', 'multi', 'young', 'periodic', 'delay_n', 'gens']
pool = defaultdict(lambda: defaultdict(float))
poolk = defaultdict(lambda: defaultdict(float))      # for the sealed-set bookings: only runs that searched (pk > 0), if any
seeds = defaultdict(list)
searched = {d['vessel'] for d in runs if int(d['pk']) > 0}
for d in runs:
    tg = [pool[d['vessel']]]
    if int(d['pk']) > 0 or d['vessel'] not in searched:
        tg.append(poolk[d['vessel']])
    for p in tg:
        for k in INT:
            p[k] += int(d[k])
        p['delay_sum'] += float(d['delay_mean']) * int(d['delay_n'])
        p['secs'] += float(d['secs']); p['nf'] = int(d['nf']); p['A'] = int(d['A']); p['pk'] = max(p['pk'], int(d['pk']))
    seeds[d['vessel']].append(d)


def lt(p, b):
    D, E = p['D_' + b], p['E_' + b]
    return (math.log(p['nf'] * E / D), 1 / math.sqrt(D)) if D else None


def fm(v, nd=4):
    return '      --       ' if v is None else f'{v[0]:.{nd}f} ± {v[1]:.{nd}f}'


def comb(terms, scale=1.0):
    if any(v is None for _, v in terms):
        return None
    return (sum(c * v[0] for c, v in terms) / scale, math.sqrt(sum((c * v[1]) ** 2 for c, v in terms)) / scale)


def wmean(a, b):
    if a is None: return b
    if b is None: return a
    wa, wb = 1 / a[1] ** 2, 1 / b[1] ** 2
    return ((wa * a[0] + wb * b[0]) / (wa + wb), 1 / math.sqrt(wa + wb))


def order(v):
    t = v.split('_'); return (t[0], [int(x) for x in t[1:]])


names = sorted(pool, key=order)
print('== A. every vessel, mine (soup 0.4, T0 1000, walls looked for every generation) against theirs (soup 0.5)')
print('   booking "all": every first face death.  "wall": life censored at the first T3 wall, deaths with no wall before.')
print(f'{"vessel":11s} {"cells":>5s} {"mine all":>16s} {"deaths":>7s} {"theirs all":>16s} {"diff":>8s} {"sig":>5s} | '
      f'{"mine wall":>16s} {"deaths":>7s} {"theirs nofw":>16s} {"diff":>8s} {"sig":>5s} | walls% mine theirs')
chi = {'all': [0, 0], 'wall': [0, 0]}
chiex = {'all': [0, 0], 'wall': [0, 0]}
for v in names:
    p = pool[v]; a, w = lt(p, 'all'), lt(p, 't3'); th = THEIRS.get(v)
    share = 100 * p['walls'] / (p['walls'] + p['D_t3']) if p['D_t3'] else float('nan')
    s = f'{v:11s} {int(p["A"]):5d} {fm(a):>16s} {int(p["D_all"]):7d} '
    if th:
        da, dw = a[0] - th[0], w[0] - th[2]; ea, ew = math.hypot(a[1], th[1]), math.hypot(w[1], th[3])
        chi['all'][0] += (da / ea) ** 2; chi['all'][1] += 1
        if v.startswith('prism') or v.startswith('slab'):
            chi['wall'][0] += (dw / ew) ** 2; chi['wall'][1] += 1
        if v in ('prism_5_3', 'slab_4_0_3'):
            chiex['all'][0] += (da / ea) ** 2; chiex['all'][1] += 1
            chiex['wall'][0] += (dw / ew) ** 2; chiex['wall'][1] += 1
        s += (f'{th[0]:8.4f} ± {th[1]:.4f} {da:+8.4f} {da / ea:+5.1f} | {fm(w):>16s} {int(p["D_t3"]):7d} '
              f'{th[2]:8.4f} ± {th[3]:.4f} {dw:+8.4f} {dw / ew:+5.1f} | {share:6.1f} {th[4]:6.1f}')
    else:
        s += f'{"--":>16s} {"":>8s} {"":>5s} | {fm(w):>16s} {int(p["D_t3"]):7d} {"--":>16s} {"":>8s} {"":>5s} | {share:6.1f}'
    print(s)
for b in chi:
    print(f'   chi2 mine against theirs, booking {b}: {chi[b][0]:.1f} on {chi[b][1]} rows; without prism_5_3 and slab_4_0_3 '
          f'(theirs high by settled lanes, review section 1): {chi[b][0] - chiex[b][0]:.1f} on {chi[b][1] - chiex[b][1]}')
print('   (the two bookings of a row share most of their deaths: the two chi2 are not independent)')
off = [(lt(pool[v], 't3')[0] - THEIRS[v][2], lt(pool[v], 't3')[1] ** 2 + THEIRS[v][3] ** 2) for v in names
       if v in THEIRS and v not in ('prism_5_3', 'slab_4_0_3')]
print(f'   common offset, booking wall, without those two rows: mine - theirs = {sum(d / e for d, e in off) / sum(1 / e for d, e in off):+.4f} ± '
      f'{1 / math.sqrt(sum(1 / e for d, e in off)):.4f} (weighted mean); mine is the higher on {sum(d > 0 for d, e in off)} of {len(off)} rows')

# agent rim's nine strips (all first deaths), as quoted in strips/table.py
RIM = {'prism_7_3': (8.1447, 0.0015), 'prism_7_4': (11.0912, 0.0032), 'prism_7_5': (13.8608, 0.0082), 'prism_7_6': (16.4735, 0.0264),
       'prism_9_3': (9.6694, 0.0026), 'prism_9_4': (13.4383, 0.0076), 'prism_9_5': (16.8863, 0.0203), 'prism_11_3': (11.2277, 0.0037),
       'prism_11_4': (15.7736, 0.0247)}
print('\n== A2. three codes on rim\'s nine strips (all first deaths): mine - theirs, mine - rim, theirs - rim, in combined errors')
c = [0, 0, 0]
for v in sorted(RIM, key=order):
    if v not in pool: continue
    m, t, r = lt(pool[v], 'all'), THEIRS[v][:2], RIM[v]
    z = [(m[0] - t[0]) / math.hypot(m[1], t[1]), (m[0] - r[0]) / math.hypot(m[1], r[1]), (t[0] - r[0]) / math.hypot(t[1], r[1])]
    for i in range(3): c[i] += z[i] ** 2
    print(f'  {v:11s} mine {fm(m)}  theirs {t[0]:.4f} ± {t[1]:.4f}  rim {r[0]:.4f} ± {r[1]:.4f}   {z[0]:+.1f}  {z[1]:+.1f}  {z[2]:+.1f}')
print(f'   chi2 on these rows: mine - theirs {c[0]:.1f}, mine - rim {c[1]:.1f}, theirs - rim {c[2]:.1f}')

print('\n== B. seeds against each other (booking "wall")')
c2 = n2 = 0
for v in names:
    ss = seeds[v]
    if len(ss) < 2:
        continue
    vals = [(math.log(int(d['nf']) * int(d['E_t3']) / int(d['D_t3'])), 1 / math.sqrt(int(d['D_t3']))) for d in ss]
    m = sum(x / e ** 2 for x, e in vals) / sum(1 / e ** 2 for x, e in vals)
    c = sum(((x - m) / e) ** 2 for x, e in vals); c2 += c; n2 += len(vals) - 1
    print(f'  {v:11s} ' + '  '.join(f'seed {d["seed"]}: {x:.4f} ± {e:.4f}' for d, (x, e) in zip(ss, vals)) + f'   chi2 {c:.2f} on {len(vals) - 1}')
print(f'   total chi2 {c2:.1f} on {n2}')

print('\n== C. the firewall exit, rows where walls occur (age >= T0 throughout)')
print('   walls: lives whose first T3 wall came before any face death; same: face deaths whose first wall is in the generation of')
print('   the death; sealed/no wall: face deaths with a dead sealed set (T6) in the generation before and no T3 wall before;')
print('   delay: generations from the first wall to the face death; fwmin, ordmin: the smallest face population (cells) at the')
print('   first wall and in ordinary time; "k": the booking with any dead sealed set in place of the wall (searched every pk).')
for v in names:
    p = pool[v]
    if p['walls'] + p['sealed_before_death_no_wall'] + p['sealed_periodic_no_wall'] == 0:
        continue
    a, w = lt(p, 'all'), lt(p, 't3')
    dl = p['delay_sum'] / p['delay_n'] if p['delay_n'] else float('nan')
    d0 = seeds[v][0]
    print(f'  {v:11s} A {int(p["A"]):3d}: all {fm(a)}  wall {fm(w)}   (all runs of the vessel)')
    p = poolk[v]; w, k = lt(p, 't3'), lt(p, 'k')         # from here on: the runs that searched for sealed sets, if any
    print(f'              runs with the search (pk {int(p["pk"])}): wall {fm(w)}  sealed {fm(k)}  sealed - wall {k[0] - w[0]:+.4f} '
          f'(D_sealed {int(p["D_k"])}, D_wall {int(p["D_t3"])}: {100 * (1 - p["D_k"] / p["D_t3"]):.2f}% of the wall booking\'s deaths had a sealed set before)')
    print(f'              walls {int(p["walls"])}  clean deaths {int(p["D_t3"])}  share {100 * p["walls"] / (p["walls"] + p["D_t3"]):.1f}%  '
          f'same {int(p["same"])}  sealed/no wall before a death {int(p["sealed_before_death_no_wall"])}  '
          f'sealed found in the periodic search {int(p["sealed_periodic"])} (no wall yet: {int(p["sealed_periodic_no_wall"])})  '
          f'delay mean {dl:.0f} (n {int(p["delay_n"])})  periodic {int(p["periodic"])}')
    hd = defaultdict(int); hk = defaultdict(int); hw = defaultdict(int)
    for d in [x for x in seeds[v] if int(x['pk']) > 0 or v not in searched]:
        for nm, h in (('delay_log2', hd), ('kdelay_nowall_log2', hk), ('k2wall_log2', hw)):
            for t in d.get(nm, '').strip(',').split(','):
                if t: h[int(t.split(':')[0])] += int(t.split(':')[1])
    sh = lambda h: (f'{sum(c for j, c in h.items() if j <= 5)} of {sum(h.values())} under 32 generations, '
                    f'{sum(c for j, c in h.items() if j >= 9)} over 255') if h else 'none'
    Lr = int(v.split('_')[-1]) if v.startswith('prism') else None
    if Lr and p['walls']:
        r = p['walls'] / p['E_t3'] / Lr
        print(f'              wall rate per generation and unit of length: {r:.3e} ± {100 / math.sqrt(p["walls"]):.0f}%  (-ln = {-math.log(r):.2f})'
              + (f';  any sealed set (periodic search): {p["sealed_periodic"] / p["E_k"] / Lr:.3e}' if p['pk'] and p['sealed_periodic'] else ''))
    if p['pk']:
        late = sum(c for j, c in hk.items() if j >= 6)          # sealed set found >= 32 generations before the death, no wall ever
        D32 = p['D_t3'] - late
        if D32 > 0:
            v32 = (math.log(p['nf'] * p['E_k'] / D32), 1 / math.sqrt(D32)); p['lt_k32'] = v32
            print(f'              booking "cut": a life is censored at the first wall or at the first sealed set found by the search; a death counts unless a wall '
                  f'came before it or a sealed set was found 32 or more generations before it: {fm(v32)} ({int(D32)} deaths; {late} deaths moved); cut - wall {v32[0] - w[0]:+.4f}')
    print(f'              wall -> death delays: {sh(hd)};  sealed set (no wall) -> death with no wall ever: {sh(hk)};  sealed set -> first wall: {sh(hw)}')
    if p['pk'] and 'ksize_min' in d0 and Lr:
        print(f'              sealed sets found with no wall present, cells: least {d0["ksize_min"]}, q10 {d0["ksize_q10"]}, median {d0["ksize_q50"]} '
              f'(a straight wall of three layers: {3 * int(d0["n"]) // (2 * Lr)} cells)')
    print(f'              first seed: delay_log2 {d0["delay_log2"]}  fwmin mean {d0["fwmin_mean"]} q10 {d0["fwmin_q10"]} q50 {d0["fwmin_q50"]}; '
          f'ordmin mean {d0["ordmin_mean"]} q01 {d0["ordmin_q01"]} q10 {d0["ordmin_q10"]} q50 {d0["ordmin_q50"]}')

print('\n== D. hazard by age, booking "wall": ln tau_face in the age bins from T0 * 2^j (pooled over seeds)')
for v in names:
    bins = defaultdict(lambda: [0, 0])
    for d in seeds[v]:
        for t in d['age'].strip(',').split(','):
            lo, D, E = map(int, t.split(':')); bins[lo][0] += D; bins[lo][1] += E
    nf = pool[v]['nf']
    print(f'  {v:11s} ' + '  '.join(f'{lo}: {math.log(nf * E / D):.3f}±{1 / math.sqrt(D):.3f}' for lo, (D, E) in sorted(bins.items()) if D >= 20))


def S(w, L, which):
    """ln tau of strip (w rows, L): which = 'mine' | 'theirs' | 'pooled'; booking wall / no firewall before."""
    v = f'prism_{2 * w - 1}_{L}'
    m = lt(pool[v], 't3') if v in pool else None
    t = (THEIRS[v][2], THEIRS[v][3]) if v in THEIRS else None
    return {'mine': m, 'theirs': t, 'pooled': wmean(m, t)}[which]


print('\n== E. prices per cell, no wall before (mine | theirs | the two pooled)')
for name, f in [('width price w -> w+1 at L: [ln tau(w+1,L) - ln tau(w,L)] / 3L', lambda w, L, x: comb([(1, S(w + 1, L, x)), (-1, S(w, L, x))], 3 * L)),
                ('mixed difference (w -> w+1, L -> L+1) / 3', lambda w, L, x: comb([(1, S(w + 1, L + 1, x)), (-1, S(w + 1, L, x)), (-1, S(w, L + 1, x)), (1, S(w, L, x))], 3)),
                ('length price L -> L+1: [ln tau(w,L+1) - ln tau(w,L)] / 3w', lambda w, L, x: comb([(1, S(w, L + 1, x)), (-1, S(w, L, x))], 3 * w))]:
    print('  ' + name)
    for w in range(3, 7):
        for L in range(3, 8):
            vals = [f(w, L, x) for x in ('mine', 'theirs', 'pooled')]
            if vals[0] is None and vals[1] is None:
                continue
            print(f'    w = {w}, L = {L}: ' + ' | '.join(fm(x) for x in vals))
print('  depth test: width price (w+1 -> w+2) minus (w -> w+1) at the same L')
for w, L in [(4, 3), (5, 3), (4, 4), (4, 5)]:
    for x in ('mine', 'theirs', 'pooled'):
        t = comb([(1, S(w + 2, L, x)), (-2, S(w + 1, L, x)), (1, S(w, L, x))], 3 * L)
        if t:
            print(f'    w = {w}->{w + 1}->{w + 2}, L = {L}, {x:6s}: {t[0]:+.4f} ± {t[1]:.4f}  ({t[0] / t[1]:+.1f} sigma)')


def fit(pts, f):
    """weighted least squares p = pinf - b f(L); returns pinf, error, b, chi2"""
    Sw = sum(1 / e ** 2 for L, p, e in pts); Sx = sum(f(L) / e ** 2 for L, p, e in pts); Sy = sum(p / e ** 2 for L, p, e in pts)
    Sxx = sum(f(L) ** 2 / e ** 2 for L, p, e in pts); Sxy = sum(f(L) * p / e ** 2 for L, p, e in pts)
    det = Sw * Sxx - Sx ** 2
    a = (Sxx * Sy - Sx * Sxy) / det; s = (Sw * Sxy - Sx * Sy) / det
    return a, math.sqrt(Sxx / det), -s, sum(((p - a - s * f(L)) / e) ** 2 for L, p, e in pts)


print('\n== F. where does the width price go?  p(L) = p_inf - b f(L), weighted least squares (2 parameters)')
for x in ('theirs', 'pooled'):
    for w, Ls in [(4, (3, 4, 5, 6)), (4, (4, 5, 6)), (5, (3, 4, 5))]:
        pts = []
        for L in Ls:
            t = comb([(1, S(w + 1, L, x)), (-1, S(w, L, x))], 3 * L)
            if t: pts.append((L, t[0], t[1]))
        if len(pts) < 3: continue
        for nm, f in [('1/L', lambda L: 1 / L), ('1/L^2', lambda L: 1 / L ** 2), ('1/L^3', lambda L: 1 / L ** 3), ('exp(-L)', lambda L: math.exp(-L)), ('exp(-L/2)', lambda L: math.exp(-L / 2))]:
            a, ea, b, c = fit(pts, f)
            print(f'  {x:6s} rows {w}->{w + 1}, L = {Ls}: f = {nm:9s} p_inf = {a:.4f} ± {ea:.4f}  b = {b:.3f}  chi2 = {c:.1f} on {len(pts) - 2}')
print('  closed tubes of the same girth, row price (lead\'s table): '
      + '; '.join(f'girth {g}, {a}->{a + 1}: {(LEAD[tuple(sorted((g, a + 1)))][0] - LEAD[tuple(sorted((g, a)))][0]) / (3 * g):.4f} ± '
                  f'{math.hypot(LEAD[tuple(sorted((g, a + 1)))][1], LEAD[tuple(sorted((g, a)))][1]) / (3 * g):.4f}'
                  for g, a in [(4, 4), (4, 5), (4, 6), (5, 5), (5, 6), (6, 6)]))

def closedmix(a, b):
    """mixed difference of closed faces (a -> a+1, b -> b+1) / 3 from the lead's table, with its error"""
    co = {}
    for c, k in [(1, (a + 1, b + 1)), (-1, (a + 1, b)), (-1, (a, b + 1)), (1, (a, b))]:
        k = tuple(sorted(k)); co[k] = co.get(k, 0) + c
    return sum(c * LEAD[k][0] for k, c in co.items()) / 3, math.sqrt(sum((c * LEAD[k][1]) ** 2 for k, c in co.items())) / 3


print('  closed faces, mixed difference (lead\'s table): ' + '; '.join(f'({a}->{a + 1}, {b}->{b + 1}): {fm(closedmix(a, b))}' for a, b in [(4, 4), (4, 5), (5, 5)]))
for (w, L), (a, b) in [((4, 4), (4, 4)), ((4, 5), (4, 5)), ((5, 4), (4, 5))]:
    t = comb([(1, S(w + 1, L + 1, 'pooled')), (-1, S(w + 1, L, 'pooled')), (-1, S(w, L + 1, 'pooled')), (1, S(w, L, 'pooled'))], 3)
    c = closedmix(a, b)
    if t: print(f'    strip (rows {w}->{w + 1}, L {L}->{L + 1}) minus closed ({a}->{a + 1}, {b}->{b + 1}): {t[0] - c[0]:+.4f} ± {math.hypot(t[1], c[1]):.4f}')

print('\n== G. strips/PREDICTIONS.md (blocks A and B) against the rows: forecast | theirs | mine | pooled; miss in units of the forecast band')


def score(name, fc, band, f):
    out = f'  {name:58s} forecast {fc:.4f} ± {band:.4f} |'
    for x in ('theirs', 'mine', 'pooled'):
        t = f(x)
        out += f' {x} {t[0]:.4f} ± {t[1]:.4f} ({(t[0] - fc) / band:+.1f})' if t else f' {x} --'
    print(out)


def allb(v, x):          # booking "all": mine, theirs, pooled
    m = lt(pool[v], 'all') if v in pool else None
    t = (THEIRS[v][0], THEIRS[v][1]) if v in THEIRS else None
    return {'mine': m, 'theirs': t, 'pooled': wmean(m, t)}[x]


score('A2 (4 rows, L=7), all first deaths', 18.97, 0.10, lambda x: allb('prism_7_7', x))
score('A2 (4 rows, L=7), no wall before', 18.97, 0.10, lambda x: S(4, 7, x))
score('A2 length price 6->7, 4 rows, all first deaths', 0.208, 0.008, lambda x: comb([(1, allb('prism_7_7', x)), (-1, allb('prism_7_6', x))], 12))
score('A2 length price 6->7, 4 rows, no wall before', 0.208, 0.008, lambda x: comb([(1, S(4, 7, x)), (-1, S(4, 6, x))], 12))
score('A3 (5 rows, L=6)', 20.15, 0.12, lambda x: S(5, 6, x))
score('A3 width price 4->5 at L=6', 0.2045, 0.006, lambda x: comb([(1, S(5, 6, x)), (-1, S(4, 6, x))], 18))
score('A3 mixed difference (4->5, 5->6)', 0.218, 0.03, lambda x: comb([(1, S(5, 6, x)), (-1, S(5, 5, x)), (-1, S(4, 6, x)), (1, S(4, 5, x))], 3))
score('A6 closed 3x4, no wall before', 7.39, 0.03, lambda x: {'mine': lt(pool['slab_4_0_3'], 't3') if 'slab_4_0_3' in pool else None, 'theirs': THEIRS['slab_4_0_3'][2:4], 'pooled': None}[x])
score('A6 closed 3x5, no wall before', 9.27, 0.05, lambda x: {'mine': lt(pool['slab_5_0_3'], 't3') if 'slab_5_0_3' in pool else None, 'theirs': THEIRS['slab_5_0_3'][2:4], 'pooled': None}[x])
score('A6 closed 3x7, no wall before', 12.85, 0.15, lambda x: {'mine': lt(pool['slab_7_0_3'], 't3') if 'slab_7_0_3' in pool else None, 'theirs': THEIRS['slab_7_0_3'][2:4], 'pooled': None}[x])
score('B1 (6 rows, L=5)', 20.00, 0.06, lambda x: S(6, 5, x))
score('B1 width price 5->6 at L=5', 0.205, 0.004, lambda x: comb([(1, S(6, 5, x)), (-1, S(5, 5, x))], 15))
score('B2 mixed difference (5->6, 4->5)', 0.246, 0.015, lambda x: comb([(1, S(6, 5, x)), (-1, S(6, 4, x)), (-1, S(5, 5, x)), (1, S(5, 4, x))], 3))
if 'slab_4_0_4' in pool:
    m = lt(pool['slab_4_0_4'], 't3')
    print(f'  A6 closed 4x4 against the lead\'s 9.9324 ± 0.0020: theirs 9.9235 ± 0.0041 ({9.9235 - 9.9324:+.4f}), mine {fm(m)} ({m[0] - 9.9324:+.4f})')
print('  A5 wall shares: see section C (forecast: (4,4) < 2%, (4,6) < 10%, (3,6) > 50%)')

print('\n== H. the hull face as a stack of rows (arithmetic on anchors; a hull row of k units set beside a strip loop of k units)')
# ln tau_face of the octahedron face of k rows, 3k(k+1)/2 cells: 30 cells (theirs), 45, 63, 84, 108 (NOTEBOOK 2026-11-14, CLAIMS CN5)
HULL = {4: (6.8046, 0.0018), 5: (9.819, 0.003), 6: (13.6347, 0.0011), 7: (18.141, 0.005), 8: (23.3392, 0.0099)}
pts = []
for L in (3, 4, 5, 6):
    t = comb([(1, S(5, L, 'pooled')), (-1, S(4, L, 'pooled'))], 3 * L)
    if t: pts.append((L, t[0], t[1]))
if len(pts) == 4:
    a, ea, b, c = fit(pts, lambda L: 1 / L ** 2)
    print(f'  strip law from rows 4->5, pooled: p(L) = {a:.4f} - {b:.3f} / L^2  (chi2 {c:.1f} on 2)')
    for k in range(5, 9):
        q = (HULL[k][0] - HULL[k - 1][0]) / (3 * k); eq = math.hypot(HULL[k][1], HULL[k - 1][1]) / (3 * k)
        s45 = comb([(1, S(5, k, 'pooled')), (-1, S(4, k, 'pooled'))], 3 * k) if k <= 6 else None
        s56 = comb([(1, S(6, k, 'pooled')), (-1, S(5, k, 'pooled'))], 3 * k) if k <= 5 else None
        print(f'    k = {k}: hull, first difference per added cell {q:.4f} ± {eq:.4f} | strip law {a - b / k ** 2:.4f} | strip rows 4->5 {fm(s45) if s45 else "--"} | strip rows 5->6 {fm(s56) if s56 else "--"}')
    d8 = HULL[8][0] - HULL[7][0]; d7 = HULL[7][0] - HULL[6][0]; d6 = HULL[6][0] - HULL[5][0]
    print(f'  hull second differences per cell: {(d7 - d6) / 3:.4f}, {(d8 - d7) / 3:.4f}; the strip law gives p_inf + b / (k (k - 1)) = {a + b / 42:.4f}, {a + b / 56:.4f}; '
          f'with p_inf = 0.2087 and the same b: {0.2087 + b / 42:.4f}, {0.2087 + b / 56:.4f}')
    f9 = HULL[8][0] + 27 * (a - b / 81); f10 = f9 + 30 * (a - b / 100)
    r9 = HULL[8][0] + d8 + (d8 - d7); r10 = r9 + d8 + 2 * (d8 - d7)
    print(f'  faces of 135 and 165 cells: strip law {f9:.3f}, {f10:.3f} | the second difference repeats {r9:.3f}, {r10:.3f} | strips/README 29.20 ± 0.03, 35.72 ± 0.07')

print('\n== I. numbers the review derives from the rows (mine and theirs pooled unless said)')
P = lambda w, L, x='pooled': comb([(1, S(w + 1, L, x)), (-1, S(w, L, x))], 3 * L)
tube = lambda g, a: ((LEAD[tuple(sorted((g, a + 1)))][0] - LEAD[tuple(sorted((g, a)))][0]) / (3 * g),
                     math.hypot(LEAD[tuple(sorted((g, a + 1)))][1], LEAD[tuple(sorted((g, a)))][1]) / (3 * g))
dif = lambda u, v: (u[0] - v[0], math.hypot(u[1], v[1]))
sg = lambda t: f'{t[0]:+.4f} ± {t[1]:.4f} ({t[0] / t[1]:+.1f} sigma)'
if all(S(w, L, 'pooled') for w, L in [(4, 6), (5, 6), (6, 5), (5, 5), (4, 5)]):
    p46, p45, p44, p43, p55, p54, p53 = P(4, 6), P(4, 5), P(4, 4), P(4, 3), P(5, 5), P(5, 4), P(5, 3)
    print(f'  row price 4->5 at L = 6: {fm(p46)}; minus tube of girth 6 at lengths 5->6 ({fm(tube(6, 5))}): {sg(dif(p46, tube(6, 5)))}; '
          f'at lengths 4->5 ({fm(tube(6, 4))}): {sg(dif(p46, tube(6, 4)))}; minus wrapped 0.2086 ± 0.0001: {sg(dif(p46, (0.2086, 0.0001)))}')
    print(f'  tube minus strip: girth 4 (5->6) {sg(dif(tube(4, 5), p44))} and {sg(dif(tube(4, 5), p54))}; girth 5 (5->6) {sg(dif(tube(5, 5), p45))} and {sg(dif(tube(5, 5), p55))}')
    print(f'  steps of the 4->5 row price per unit of loop: {p44[0] - p43[0]:+.4f}, {p45[0] - p44[0]:+.4f}, {sg(dif(p46, p45))}; of the 5->6 row price: {p54[0] - p53[0]:+.4f}, {sg(dif(p55, p54))}')
    b2 = (p54[0] - p53[0]) / (1 / 9 - 1 / 16); a2 = p54[0] + b2 / 16
    k2 = (1 / 16 - 1 / 25) / (1 / 9 - 1 / 16); e2 = math.sqrt(p55[1] ** 2 + ((1 + k2) * p54[1]) ** 2 + (k2 * p53[1]) ** 2)
    print(f'  5->6 pair, 1/L^2 through L = 3, 4: {a2:.4f} - {b2:.3f} / L^2, at L = 5: {a2 - b2 / 25:.4f}; measured minus that: {sg((p55[0] - a2 + b2 / 25, e2))}')
    pts = [(L, P(4, L)[0], P(4, L)[1]) for L in (3, 4, 5, 6)]
    a, ea, b, c = fit(pts, lambda L: 1 / L ** 2)
    need = S(5, 5, 'pooled')[0] + 15 * (a - b / 25)
    for x in ('pooled', 'mine', 'theirs'):
        print(f'  if 5->6 rows cost the 4->5 law at L = 5 ({a - b / 25:.4f}), (6, 5) = {need:.4f}; {x}: {fm(S(6, 5, x))}, {sg((S(6, 5, x)[0] - need, math.hypot(S(6, 5, x)[1], S(5, 5, "pooled")[1])))}')
    t56 = S(5, 6, 'pooled')
    print(f'  (6 rows, L = 6) from (5, 6) = {fm(t56)}: 5->6 price levelled at its L = 5 value {t56[0] + 18 * p55[0]:.3f}; depth difference of L = 5 carried over '
          f'{t56[0] + 18 * (p46[0] + p55[0] - p45[0]):.3f}; rows alike {t56[0] + 18 * p46[0]:.3f}; 0.2087 a cell {t56[0] + 18 * 0.2087:.3f}')
    for x in ('pooled', 'mine', 'theirs'):
        m = comb([(1, S(6, 5, x)), (-1, S(6, 4, x)), (-1, S(5, 5, x)), (1, S(5, 4, x))], 3)
        print(f'  marginal price of the 5->6 pair (L 4->5), {x}: {fm(m)}; minus the hull 0.2307 ± 0.0047: {sg(dif(m, (0.2307, 0.0047)))}; minus 0.2087: {sg(dif(m, (0.2087, 0.0001)))}')
    for x in ('pooled', 'mine', 'theirs'):
        ls = [comb([(1, S(4, L + 1, x)), (-1, S(4, L, x))], 12) for L in (3, 4, 5, 6)]
        print(f'  4-row length price, {x}: ' + ', '.join(fm(t) for t in ls) + '; steps ' + ', '.join(f'{ls[i + 1][0] - ls[i][0]:+.4f}' for i in range(3))
              + f' (last ± {math.hypot(ls[3][1], ls[2][1]):.4f})')
    ls = [comb([(1, S(4, L + 1, 'pooled')), (-1, S(4, L, 'pooled'))], 12)[0] for L in (3, 4, 5, 6)]
    rr = (ls[3] - ls[2]) / (ls[2] - ls[1])
    print(f'  4-row length price, pooled: last step / the step before = {rr:.2f} (the one before: {(ls[2] - ls[1]) / (ls[1] - ls[0]):.2f}); '
          f'a geometric continuation ends at {ls[3] + (ls[3] - ls[2]) * rr / (1 - rr):.4f}')
    d65 = pool['prism_11_5']['D_t3'] + 927; d55 = pool['prism_9_5']['D_t3'] + 10768
    print(f'  deaths in hand: (6, 5) {int(d65)}, (5, 5) {int(d55)}; for ± 0.010 and ± 0.005: 10000 and 40000')
if all(f'prism_5_{L}' in poolk for L in (4, 5, 6, 7, 8)):
    k3 = {L: lt(poolk[f'prism_5_{L}'], 'k') for L in (4, 5, 6, 7, 8)}
    print('  3-row strip, any dead sealed set as the cut: ' + ', '.join(f'{k3[L][0]:.3f}' for L in k3) + ' at L = 4 ... 8; length prices '
          + ', '.join(f'{(k3[L + 1][0] - k3[L][0]) / 9:.4f}' for L in (4, 5, 6, 7)) + '; by their rule (theirs) '
          + ', '.join(f'{(THEIRS[f"prism_5_{L + 1}"][2] - THEIRS[f"prism_5_{L}"][2]) / 9:.4f}' for L in (4, 5, 6, 7)))
    line = lambda L, x: 2 * S(4, L, x)[0] - S(5, L, x)[0]
    print('  3-row strip minus the line through 4 and 5 rows (pooled): sealed booking ' + ', '.join(f'{k3[L][0] - line(L, "pooled"):+.2f}' for L in (4, 5, 6))
          + '; their rule, theirs ' + ', '.join(f'{THEIRS[f"prism_5_{L}"][2] - line(L, "theirs"):+.2f}' for L in (4, 5, 6)))
