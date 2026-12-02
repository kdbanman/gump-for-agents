#!/usr/bin/env python3
"""Condense lifenum_run12.out: for each density, at L = 12 (line) and L = 12 (row), ln tau against every lower and
upper bound that applies, and the largest truth/bound ratio of the probability bounds over L = 1..12."""
import re, sys, collections
rows = [l for l in open(sys.argv[1] if len(sys.argv) > 1 else 'lifenum_run12.out') if l.startswith(('line', 'row '))]
maxr = collections.defaultdict(float)
for l in rows:
    kind = l.split()[0]
    name = l[5:17].strip()
    for k, v in re.findall(r'(\w+):r=([0-9.e+-]+)', l):
        if k.startswith('cert_') or 'peierls' in k:
            maxr[(kind, name, k)] = max(maxr[(kind, name, k)], float(v))
for l in rows:
    if ' L=12 ' not in l:
        continue
    kind = l.split()[0]
    name = l[5:17].strip()
    lt = float(re.search(r'lntau=\s*([0-9.]+)', l).group(1))
    los = re.findall(r'(paper_lo|simple_lo|lncert_\w+|lo):(-?[0-9.]+)\(m=', l)
    hi = re.search(r'hi:([0-9.]+)', l).group(1)
    pr = ', '.join(f"{k} {v:.1e}" for (kk, nm, k), v in maxr.items()
                   if kk == kind and nm == name)
    print(f"{kind:4s} {name:11s} L=12: ln tau {lt:7.3f}; lower bounds " +
          ', '.join(f"{k} {float(v):.3f}" for k, v in los) + f"; upper {hi}; max truth/bound over L<=12: {pr}")
