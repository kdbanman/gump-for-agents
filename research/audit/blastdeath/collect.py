#!/usr/bin/env python3
"""ln tau of every row of rows.txt (runs of the same tag are pooled).

  python3 research/audit/blastdeath/collect.py [rows.txt]

  ln tau = ln(exposure / d0), d0 = the lives older than 200 generations that ended with the watched face empty;
  error 1 / sqrt(d0) (deaths of distinct lives; Poisson).  settled / frozen = hulls replaced by the guard.
  lives = d(all faces) + young + settled + frozen.  mean age = exposure of the AGE bins is not used here.
"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
rows = {}
order = []
for l in open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'rows.txt')):
    if not l.startswith('ROW'):
        continue
    tag, env, plan, res, age = [x.strip() for x in l[4:].split('|')]
    w = res.split()
    g = lambda k, m=1: [int(x) for x in w[w.index(k) + 1:w.index(k) + 1 + m]]
    r = rows.setdefault(tag, dict(n=0, exposure=0, d=[0] * 8, young=0, settled=0, frozen=0, gens=0, seeds=[], plan=plan, env=env, ties=0))
    if tag not in order:
        order.append(tag)
    r['n'] += 1; r['exposure'] += g('exposure')[0]; r['gens'] += g('gens')[0]; r['seeds'].append(g('seed')[0])
    r['d'] = [a + b for a, b in zip(r['d'], g('d', 8))]
    for k in ('young', 'settled', 'frozen', 'ties'):
        r[k] += g(k)[0]
print(f'{"tag":12s} {"runs":>4s} {"gens":>10s} {"seeds":18s} {"watched deaths":>14s} {"ln tau":>8s} {"+-":>7s} {"other faces":>11s} {"young":>8s} {"settled":>8s} {"frozen":>7s}  plan')
for tag in order:
    r = rows[tag]
    d0 = r['d'][0]
    lt = math.log(r['exposure'] / d0) if d0 else float('nan'); e = 1 / math.sqrt(d0) if d0 else float('nan')
    pl = r['plan'].split('groups')[0].replace('PLAN ', '') + '| ' + r['plan'].split('groups')[1].strip()[:60]
    print(f'{tag:12s} {r["n"]:4d} {r["gens"]:10d} {",".join(map(str, r["seeds"])):18s} {d0:14d} {lt:8.4f} {e:7.4f} {sum(r["d"][1:]):11d} {r["young"]:8d} {r["settled"]:8d} {r["frozen"]:7d}  {pl} {r["env"]}')
