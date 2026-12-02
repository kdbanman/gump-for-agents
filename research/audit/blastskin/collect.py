#!/usr/bin/env python3
"""Every number of research/audit/REVIEW-blast-skin.md, from rows.txt (one line per run; run.sh writes them).

  python3 research/audit/blastskin/collect.py [rows.txt]

Per tag (seeds pooled: exposures and deaths summed):
  ln tau_w  = ln(exposure / d0) +- 1/sqrt(d0)            the watched face (lives ended with it empty, alone or tied)
  ln tau_8  = ln(8 exposure / sum d_f) +- 1/sqrt(sum)    all eight faces; the same quantity only where the eight
                                                         faces are equivalent (gump; DW = DO with key orbit), marked *
                                                         (a slab s<h>-<k>-<d>, SK_NF=2: its two faces, 2 exposure / sum)
  Delta     = ln tau - gump's ln tau_8 of the same hull (in gump the eight faces are equivalent, so tau_8 is tau_w
              with eight times the deaths); errors in quadrature; "chi2 seeds" = the scatter of the seeds' own ln tau about the pooled value (dof = seeds - 1)
  dips      = descents of the watched face from >= H to < H per unit exposure; deadl = d0 / dips;
  P1        = d0 / hit1 (descents to <= 1 cell that end in the face's death; the claim's convention, cut ones kept);
  P1c       = d0 / (hit1 - chit1) (descents cut short by another face's death left out);  pop = mean watched population
ANCHOR lines: the 84-cell gump value quoted by research/blast (18.141 +- 0.005) and the lead's two rows of 2026-11-18
(research/audit/blastnoisy/data/brute/b13_M0_s130{0,4}.txt, another program) pooled with this directory's gump rows.
"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'rows.txt')


def parse(line):
    tag = line.split('|')[0].split()[1]
    plan = line.split('|')[1].split()
    res = line.split('|')[2].split()
    age = line.split('|')[3].split()[1:]
    g = lambda w, k, m=1: [int(x) for x in w[w.index(k) + 1:w.index(k) + 1 + m]]
    r = dict(tag=tag, R=plan[plan.index('R') + 1], nf=(g(res, 'nf')[0] if 'nf' in res else 8), DW=g(plan, 'DW')[0], DO=g(plan, 'DO')[0], nN=g(plan, 'nN')[0],
             key=plan[plan.index('key') + 1], shift=plan[plan.index('shift') + 1],
             groups=' '.join(plan[plan.index('groups') + 1:]), seed=g(res, 'seed')[0], gens=g(res, 'gens')[0],
             E=g(res, 'exposure')[0], d=g(res, 'd', 8), A=g(res, 'A')[0], M=g(res, 'M')[0])
    for k in ('ties', 'young', 'settled', 'frozen', 'dips', 'cdip', 'hit1', 'chit1', 'popsum', 'H'):
        r[k] = g(res, k)[0]
    r['age'] = [[int(x) for x in a.split(':')] for a in age]
    return r


rows = [parse(l) for l in open(path) if l.startswith('ROW')]
tags = []
for r in rows:
    if r['tag'] not in tags:
        tags.append(r['tag'])
pool = {}
for t in tags:
    rs = [r for r in rows if r['tag'] == t]
    p = dict(rs[0]); p['seeds'] = [r['seed'] for r in rs]; p['n'] = len(rs)
    for k in ('E', 'ties', 'young', 'settled', 'frozen', 'dips', 'cdip', 'hit1', 'chit1', 'popsum', 'gens'):
        p[k] = sum(r[k] for r in rs)
    p['d'] = [sum(r['d'][f] for r in rs) for f in range(8)]
    ages = {}
    for r in rs:
        for a in r['age']:
            x = ages.setdefault(a[0], [0, 0, 0]); x[0] += a[1]; x[1] += a[2]; x[2] += a[3]
    p['age'] = ages
    p['rs'] = rs
    pool[t] = p


def sym(p):
    return p['nf'] > 1 and (p['DW'] == 0 or (p['DW'] == p['DO'] and p['key'] == 'orbit'))


def lt(p, all8):
    dd = sum(p['d'][:p['nf']]) if all8 else p['d'][0]
    return (math.log((p['nf'] if all8 else 1) * p['E'] / dd), 1 / math.sqrt(dd), dd) if dd else (float('nan'), float('nan'), 0)


def chi2(p, all8):
    v, e, dd = lt(p, all8)
    c = 0.0
    for r in p['rs']:
        x, ex, _ = lt(r, all8)
        c += ((x - v) / ex) ** 2 if ex == ex else 0
    return c


gump = {p['R']: p for p in pool.values() if p['DW'] == 0 and p['M'] == 0 and p['tag'].startswith('gump')}
print('tag                 R       DW DO key   |N|  seeds  gens(M)  deaths   ln tau          Delta            chi2 seeds  '
      'dln dips  dln deadl  P1      P1c     pop    young settled frozen')
for t in tags:
    p = pool[t]; s = sym(p)
    for all8 in ([True, False] if s else [False]):
        v, e, dd = lt(p, all8)
        gp = gump.get(p['R'])
        if gp and gp is not p:
            gv, ge, _ = lt(gp, True)            # gump's eight faces are equivalent: tau_8 is its tau_w, eight times the deaths
            dl = f'{v - gv:+.4f} +- {math.hypot(e, ge):.4f}'
            gd = gp['dips'] / gp['E']; gk = gp['d'][0] / gp['dips']
            dd1 = f'{math.log(p["dips"] / p["E"] / gd):+.4f}'; dd2 = f'{math.log(p["d"][0] / p["dips"] / gk):+.4f}' if p['d'][0] else 'nan'
        else:
            dl = '(control)       '; dd1 = dd2 = '       '
        h = p['hit1']; p1 = p['d'][0] / h if h else float('nan'); p1c = p['d'][0] / (h - p['chit1']) if h else float('nan')
        e1 = math.sqrt(p1 * (1 - p1) / h) if h else float('nan')
        print(f'{t:19s} {p["R"]:>7s} {p["DW"]:2d} {p["DO"]:2d} {p["key"]:5s} {p["nN"]:4d} {p["n"]:3d}  {p["gens"] / 1e6:8.1f} '
              f'{dd:8d}  {v:.4f} +- {e:.4f}{"*" if all8 else " "} {dl:18s} {chi2(p, all8):5.1f}/{p["n"] - 1}  {dd1:9s} {dd2:9s} '
              f'{p1:.4f}+-{e1:.4f} {p1c:.4f} {p["popsum"] / p["E"]:6.3f} {p["young"]:6d} {p["settled"]:3d} {p["frozen"]:3d}')
print()
print('Hazard by the age of the hull (rate in the age bin / pooled rate; watched face, or all eight for the * rows):')
for t in tags:
    p = pool[t]; s = sym(p)
    tot = (sum(p['d'][:p['nf']]) if s else p['d'][0]) / p['E']
    out = []
    for a in sorted(p['age']):
        E, d0, da = p['age'][a]
        dd = da if s else d0
        if dd >= 20:
            out.append(f'{a:.0e}: {dd / E / tot:.3f}+-{1 / math.sqrt(dd):.3f}')
    print(f'  {t:19s}{"*" if s else " "} ' + '  '.join(out))
print()
if '13' in gump:
    g = gump['13']; d1 = sum(g['d']); E1 = g['E']
    v1 = math.log(8 * E1 / d1)
    # the lead's rows of 2026-11-18 (nb.c, another generator): exposure, deaths over the eight faces
    E2 = 23039384793 + 23039416791; d2 = 334 + 345 + 325 + 315 + 309 + 314 + 317 + 305 + 360 + 259 + 312 + 292 + 320 + 267 + 313 + 281
    v2 = math.log(8 * E2 / d2); v3 = math.log(8 * (E1 + E2) / (d1 + d2))
    w = [(v1, 1 / math.sqrt(d1)), (v2, 1 / math.sqrt(d2)), (18.141, 0.005)]
    ws = sum(1 / e ** 2 for v, e in w); wm = sum(v / e ** 2 for v, e in w) / ws
    print(f'ANCHOR 84 cells: this directory {v1:.4f} +- {1 / math.sqrt(d1):.4f} ({d1} deaths); the lead\'s nb.c rows {v2:.4f} +- '
          f'{1 / math.sqrt(d2):.4f} ({d2}); both {v3:.4f} +- {1 / math.sqrt(d1 + d2):.4f}; quoted by research/blast 18.141 +- 0.005; '
          f'weighted mean of the three {wm:.4f} +- {1 / math.sqrt(ws):.4f}')
    for t in tags:
        p = pool[t]
        if p['R'] == '13' and p is not g:
            v, e, dd = lt(p, sym(p))
            print(f'  {t:19s} against the weighted anchor: {v - wm:+.4f} +- {math.hypot(e, 1 / math.sqrt(ws)):.4f}')
