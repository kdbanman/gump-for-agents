#!/usr/bin/env python3
"""Every number of research/audit/REVIEW-blast-skin.md, from rows.txt (one line per run; run.sh writes them).

  python3 research/audit/blastskin/collect.py [rows.txt]

Per tag (seeds pooled: exposures and deaths summed):
  ln tau_w  = ln(exposure / d0) +- 1/sqrt(d0)            the watched face (lives ended with it empty, alone or tied)
  ln tau_8  = ln(8 exposure / sum d_f) +- 1/sqrt(sum)    all eight faces; the same quantity only where the eight
                                                         faces are equivalent (gump; DW = DO with key orbit), marked *
                                                         (a slab s<h>-<k>-<d>, SK_NF=2: its two faces, 2 exposure / sum)
  Delta     = ln tau - gump's ln tau_8 of the same vessel (in gump the faces are equivalent, so tau_8 is tau_w with
              eight times the deaths); errors in quadrature.  At 84 cells (R 13) the control is the ANCHOR: the
              weighted mean of this directory's gump rows pooled with the five rows of another program (nb.c,
              research/audit/blastnoisy/data/brute/*b13_M0_s13*.txt, 2026-11-18) and of the project's 18.141 +- 0.005
              (the lead's, from a third program, fd.c); "indep" = against the first two only.
  chi2      = the scatter of the seeds' own ln tau about the pooled value (dof = seeds - 1)
  dips      = descents of the watched face from >= H to < H per unit exposure; deadl = d0 / dips;
  P1        = d0 / hit1 (descents to <= 1 cell that end in the face's death; the claim's convention, cut ones kept);
  P1c       = d0 / (hit1 - chit1) (descents cut short by another face's death left out);  pop = mean watched population
"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
# research/audit/blastnoisy/data/brute/{b13_M0_s1300,b13_M0_s1304,lead_b13_M0_s1311,lead_b13_M0_s1312,lead_b13_M0_s1313}.txt:
# plain gump on the 84-cell hull by nb.c, 45,000,000 generations each (exposure, deaths of all eight faces)
LEAD13 = (23039384793 + 23039416791 + 23039419995 + 23039417375 + 23039400194, 2564 + 2404 + 2388 + 2401 + 2487)
QUOTED13 = (18.141, 0.005)


def parse(line):
    tag = line.split('|')[0].split()[1]
    plan = line.split('|')[1].split()
    res = line.split('|')[2].split()
    age = line.split('|')[3].split()[1:]
    g = lambda w, k, m=1: [int(x) for x in w[w.index(k) + 1:w.index(k) + 1 + m]]
    r = dict(tag=tag, R=plan[plan.index('R') + 1], nf=(g(res, 'nf')[0] if 'nf' in res else 8), DW=g(plan, 'DW')[0],
             DO=g(plan, 'DO')[0], nN=g(plan, 'nN')[0],
             key=plan[plan.index('key') + 1], shift=plan[plan.index('shift') + 1],
             groups=' '.join(plan[plan.index('groups') + 1:]), seed=g(res, 'seed')[0], gens=g(res, 'gens')[0],
             E=g(res, 'exposure')[0], d=g(res, 'd', 8), A=g(res, 'A')[0], M=g(res, 'M')[0])
    for k in ('ties', 'young', 'settled', 'frozen', 'dips', 'cdip', 'hit1', 'chit1', 'popsum', 'H'):
        r[k] = g(res, k)[0]
    r['age'] = [[int(x) for x in a.split(':')] for a in age]
    return r


def load(path=os.path.join(HERE, 'rows.txt')):
    rows = []
    for l in open(path):                     # a run recorded twice (same tag, seed, generations) counts once
        if l.startswith('ROW'):
            r = parse(l)
            if not any((q['tag'], q['seed'], q['gens']) == (r['tag'], r['seed'], r['gens']) for q in rows):
                rows.append(r)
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
    return tags, pool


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


def control(pool, R, indep=False):
    """(ln tau, error) of gump on vessel R; at R = 13 the anchor (see the head of this file)."""
    g = pool.get('gump_R' + R)
    if R != '13':
        return lt(g, True)[:2] if g else None
    E1, d1 = (g['E'], sum(g['d'])) if g else (0, 0)
    w = [(math.log(8 * (E1 + LEAD13[0]) / (d1 + LEAD13[1])), 1 / math.sqrt(d1 + LEAD13[1]))]
    if not indep:
        w.append(QUOTED13)
    ws = sum(1 / e ** 2 for v, e in w)
    return sum(v / e ** 2 for v, e in w) / ws, 1 / math.sqrt(ws)


def delta(pool, p, all8, indep=False):
    c = control(pool, p['R'], indep)
    v, e, dd = lt(p, all8)
    return (v - c[0], math.hypot(e, c[1])) if c and dd else None


def main():
    tags, pool = load(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'rows.txt'))
    print('tag                 R       DW DO key   |N|  seeds  gens(M)  deaths   ln tau          Delta            chi2 seeds  '
          'dln dips  dln deadl  P1      P1c     pop    young settled frozen')
    for t in tags:
        p = pool[t]; s = sym(p)
        for all8 in ([True, False] if s else [False]):
            v, e, dd = lt(p, all8)
            gp = pool.get('gump_R' + p['R'])
            dl = delta(pool, p, all8)
            if gp is p or dl is None:
                ds = '(control)       '; dd1 = dd2 = '       '
            else:
                ds = f'{dl[0]:+.4f} +- {dl[1]:.4f}'
                dd1 = dd2 = '       '
                if gp:
                    gd = gp['dips'] / gp['E']; gk = gp['d'][0] / gp['dips']
                    dd1 = f'{math.log(p["dips"] / p["E"] / gd):+.4f}'
                    dd2 = f'{math.log(p["d"][0] / p["dips"] / gk):+.4f}' if p['d'][0] else 'nan'
            h = p['hit1']; p1 = p['d'][0] / h if h else float('nan'); p1c = p['d'][0] / (h - p['chit1']) if h else float('nan')
            e1 = math.sqrt(p1 * (1 - p1) / h) if h else float('nan')
            print(f'{t:19s} {p["R"]:>7s} {p["DW"]:2d} {p["DO"]:2d} {p["key"]:5s} {p["nN"]:4d} {p["n"]:3d}  {p["gens"] / 1e6:8.1f} '
                  f'{dd:8d}  {v:.4f} +- {e:.4f}{"*" if all8 else " "} {ds:18s} {chi2(p, all8):5.1f}/{p["n"] - 1}  {dd1:9s} {dd2:9s} '
                  f'{p1:.4f}+-{e1:.4f} {p1c:.4f} {p["popsum"] / p["E"]:6.3f} {p["young"]:6d} {p["settled"]:3d} {p["frozen"]:3d}')
    print()
    print('Hazard by the age of the hull (rate in the age bin / pooled rate; watched face, or all faces for the * rows):')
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
    g = pool.get('gump_R13')
    if g:
        d1 = sum(g['d']); v1 = math.log(8 * g['E'] / d1)
        v2 = math.log(8 * LEAD13[0] / LEAD13[1])
        ci = control(pool, '13', True); ca = control(pool, '13')
        print(f'ANCHOR 84 cells: this directory {v1:.4f} +- {1 / math.sqrt(d1):.4f} ({d1} deaths); the five nb.c rows {v2:.4f} +- '
              f'{1 / math.sqrt(LEAD13[1]):.4f} ({LEAD13[1]}); both (indep) {ci[0]:.4f} +- {ci[1]:.4f}; the project\'s (fd.c) '
              f'{QUOTED13[0]} +- {QUOTED13[1]}; weighted mean of indep and quoted {ca[0]:.4f} +- {ca[1]:.4f}')
        for t in tags:
            p = pool[t]
            if p['R'] == '13' and p is not g:
                for all8 in ([True, False] if sym(p) else [False]):
                    a = delta(pool, p, all8); b = delta(pool, p, all8, True)
                    print(f'  {t:12s}{"*" if all8 else " "} against the anchor {a[0]:+.4f} +- {a[1]:.4f}; against indep only {b[0]:+.4f} +- {b[1]:.4f}')


if __name__ == '__main__':
    main()
