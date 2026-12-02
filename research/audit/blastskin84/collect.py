#!/usr/bin/env python3
"""The table of research/audit/REVIEW-skin-84.md from research/audit/blastskin84/rows.txt (one line per nzd.c chunk).

    python3 research/audit/blastskin84/collect.py [rows.txt]

Chunks of one tag are pooled: ln tau = ln(8 * sum exposure / sum deaths_any) +- 1/sqrt(sum deaths_any) (all eight faces
counted; nzd's lntau_any8). chi2 = the chunks' ln tau against the pooled value, on (chunks - 1).
Delta against: the review's anchor 18.1386 +- 0.0040 (the value its 84-cell Deltas are taken from), the review's own
sk gump row 18.131 +- 0.010, and this directory's nzd gump row. At 63 cells: the review's sk gump 13.6337 +- 0.0021.
"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
f = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'rows.txt')
rows = {}
for line in open(f):
    t = line.split()
    if len(t) < 6 or t[5] != 'BRUTE': continue
    kv = dict(zip(t[5:], t[6:]))
    rows.setdefault(t[0], []).append((int(t[3]), int(t[4]), float(kv['exposure']), int(kv['deaths_any']), int(kv['settled'])))


def pool(tag):
    L = rows.get(tag, [])
    E = sum(r[2] for r in L); D = sum(r[3] for r in L)
    if not D: return None
    lt = math.log(8 * E / D); e = 1 / math.sqrt(D)
    chi = sum((math.log(8 * r[2] / r[3]) - lt) ** 2 * r[3] for r in L if r[3])
    return dict(lt=lt, e=e, D=D, n=len(L), gens=sum(r[1] for r in L), chi=chi, settled=sum(r[4] for r in L),
                seeds=f'{min(r[0] for r in L)}-{max(r[0] for r in L)}')


def d(a, ea, b, eb): return a - b, math.hypot(ea, eb)


REVIEW = {'B13_d4': (18.195, 0.010, 0.056, 0.011), 'B13_d5': (18.176, 0.010, 0.037, 0.011),
          'B13_d6': (18.168, 0.010, 0.029, 0.011), 'gump_R13': (18.131, 0.010, None, None),
          'gump_R11': (13.6337, 0.0021, None, None), 'B11_d3': (13.9518, 0.0043, 0.3181, 0.0047),
          'B11_d4': (13.6559, 0.0019, 0.0222, 0.0028)}
ANCHOR = (18.1386, 0.0040); SKG = (18.131, 0.010); G11 = (13.6337, 0.0021)
own = pool('gump_R13'); own11 = pool('gump_R11')
print('tag       chunks gens(M)  deaths  settled  chi2/dof   ln tau            vs review anchor 18.1386   vs sk gump 18.131   vs own nzd gump    review row          (here - review)/err')
for tag in ('gump_R11', 'B11_d3', 'B11_d4', 'gump_R13', 'B13_d4', 'B13_d5', 'B13_d6'):
    p = pool(tag)
    if not p: continue
    s = f'{tag:9s} {p["n"]:4d} {p["gens"] / 1e6:8.0f} {p["D"]:8d} {p["settled"]:6d}  {p["chi"]:5.1f}/{p["n"] - 1:<3d} {p["lt"]:8.4f} +- {p["e"]:.4f}'
    if tag.startswith('B13'):
        a = d(p['lt'], p['e'], *ANCHOR); b = d(p['lt'], p['e'], *SKG)
        c = d(p['lt'], p['e'], own['lt'], own['e']) if own else (float('nan'), float('nan'))
        s += f'   {a[0]:+.4f} +- {a[1]:.4f}         {b[0]:+.4f} +- {b[1]:.4f}   {c[0]:+.4f} +- {c[1]:.4f}'
    elif tag.startswith('B11'):
        a = d(p['lt'], p['e'], *G11); c = d(p['lt'], p['e'], own11['lt'], own11['e']) if own11 else (float('nan'),) * 2
        s += f'   (63 cells, vs 13.6337) {a[0]:+.4f} +- {a[1]:.4f}        {c[0]:+.4f} +- {c[1]:.4f}'
    else:
        s += ' ' * 80
    rv = REVIEW[tag]; x = d(p['lt'], p['e'], rv[0], rv[1])
    s += f'   {rv[0]:.4f} +- {rv[1]:.4f}   {x[0]:+.4f} +- {x[1]:.4f} = {x[0] / x[1]:+.1f}'
    print(s)
print('\nPooled with the review (sk) row, inverse-variance on ln tau; Delta against the review anchor 18.1386 +- 0.0040 and sk gump 18.131 +- 0.010:')
tot = []
for tag in ('B13_d4', 'B13_d5', 'B13_d6'):
    p = pool(tag)
    if not p: continue
    rv = REVIEW[tag]; w1, w2 = 1 / p['e'] ** 2, 1 / rv[1] ** 2
    m = (p['lt'] * w1 + rv[0] * w2) / (w1 + w2); e = (w1 + w2) ** -0.5
    a = d(m, e, *ANCHOR); b = d(m, e, *SKG)
    print(f'  {tag}: {m:.4f} +- {e:.4f}   Delta {a[0]:+.4f} +- {a[1]:.4f} ({a[0] / a[1]:.1f} errors)   vs 18.131: {b[0]:+.4f} +- {b[1]:.4f} ({b[0] / b[1]:.1f} errors)')
    if tag != 'B13_d4': tot.append((m, e))
if len(tot) == 2:
    w = [1 / e ** 2 for _, e in tot]; m = sum(x * wi for (x, _), wi in zip(tot, w)) / sum(w); e = sum(w) ** -0.5
    a = d(m, e, *ANCHOR)
    print(f'  d = 5 and 6, both programs: {m:.4f} +- {e:.4f}   Delta {a[0]:+.4f} +- {a[1]:.4f} ({a[0] / a[1]:.1f} errors)')
    p5, p6 = pool('B13_d5'), pool('B13_d6')
    w5, w6 = 1 / p5['e'] ** 2, 1 / p6['e'] ** 2; m = (p5['lt'] * w5 + p6['lt'] * w6) / (w5 + w6); e = (w5 + w6) ** -0.5
    a = d(m, e, *ANCHOR); c = d(m, e, own['lt'], own['e']) if own else (float('nan'),) * 2
    print(f'  d = 5 and 6, nzd only: {m:.4f} +- {e:.4f}   Delta {a[0]:+.4f} +- {a[1]:.4f} ({a[0] / a[1]:.1f} errors); vs own nzd gump {c[0]:+.4f} +- {c[1]:.4f}')
