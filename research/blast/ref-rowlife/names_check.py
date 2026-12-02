#!/usr/bin/env python3
"""Every name of AxiomsRowLife.lean and statements_rowlife.json resolves to exactly one RowLife constant
(rowlife_names.txt, written by RowAxiomSweep.lean); and the two lists agree."""
import json, os, re
here = os.path.dirname(os.path.abspath(__file__))
lean = os.path.join(here, '..', 'lean')
names = [l.strip() for l in open(os.path.join(here, 'rowlife_names.txt')) if l.strip()]
ax = re.findall(r'#print axioms (\S+)', open(os.path.join(lean, 'mathlib', 'AxiomsRowLife.lean')).read())
js = [r[0] for s in json.load(open(os.path.join(lean, 'statements_rowlife.json'))) for r in s['rows']]
def resolve(n):
    return [c for c in names if c == n or c.endswith('.' + n)]
bad = 0
for src, lst in (('AxiomsRowLife', ax), ('statements_rowlife.json', js)):
    for n in lst:
        r = resolve(n)
        if len(r) != 1:
            bad += 1
            print(f"{src}: {n} resolves to {r}")
short = lambda n: n.split('.')[-1]
print(f"AxiomsRowLife: {len(ax)} names ({len(set(ax))} distinct); statements_rowlife.json: {len(js)} rows "
      f"({len(set(js))} distinct)")
print("in Axioms, not in json:", sorted(set(map(short, ax)) - set(js)))
print("in json, not in Axioms:", sorted(set(js) - set(map(short, ax))))
print("unresolved or ambiguous:", bad)
