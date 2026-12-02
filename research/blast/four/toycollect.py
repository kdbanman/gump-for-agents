#!/usr/bin/env python3
"""Table of the 2D relative's rows (data/toy): ln tau of the watched edge and Delta against the reference rows
(tags starting with "ref": no coins; both edges of the strip pooled, ln tau = ln(2 exposure / (deaths of both edges))).

    python3 research/blast/four/toycollect.py
"""
import glob, math, os, re
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
rows = defaultdict(lambda: dict(E=0.0, D=0, O=0, cuts=0, pop=0.0, n=0, N=defaultdict(int), Dk=defaultdict(int)))
for f in sorted(glob.glob(os.path.join(HERE, 'data', 'toy', '*.txt'))):
    tag = re.match(r'(.*)_s\d+\.txt', os.path.basename(f)).group(1); txt = open(f).read().splitlines()
    if not txt: continue
    t = txt[0].split(); r = rows[(int(t[2]), tag)]
    r['E'] += float(t[t.index('exposure') + 1]); r['D'] += int(t[t.index('watched') + 1]); r['O'] += int(t[t.index('other_edge') + 1]); r['cuts'] += int(t[t.index('cuts') + 1])
    r['pop'] += float([l for l in txt if l.startswith('POP')][0].split()[2]); r['n'] += 1
    rec = [l for l in txt if l.startswith('REC')][0].split(); r['H'] = int(rec[2])
    for tok in rec[4:]:
        k, v = tok.split(':'); a, b = map(int, v.split('/')); r['N'][int(k)] += a; r['Dk'][int(k)] += b
ref = {}
for (X, tag), r in rows.items():
    if tag.startswith('ref'):
        g = ref.setdefault(X, dict(E=0.0, D=0, N=defaultdict(int), Dk=defaultdict(int), EN=0.0)); g['E'] += 2 * r['E']; g['D'] += r['D'] + r['O']; g['EN'] += r['E']
        for k in r['N']: g['N'][k] += r['N'][k]; g['Dk'][k] += r['Dk'][k]
print(f'{"X":>3s} {"tag":10s} {"deaths":>8s} {"ln tau":>8s} {"Delta":>8s} {"+-":>6s} {"dlnDips":>8s} {"dlnDeadl":>8s} {"P1":>6s} {"mean pop":>8s} {"other":>7s} {"cuts":>6s}')
for (X, tag), r in sorted(rows.items()):
    lt = math.log(r['E'] / r['D']); g = ref.get(X); s = f'{X:3d} {tag:10s} {r["D"]:8d} {lt:8.4f}'
    if g:
        k = r['H'] - 1; d = lt - math.log(g['E'] / g['D']); e = math.sqrt(1 / r['D'] + 1 / g['D'])
        dd = math.log(r['N'][k] / r['E']) - math.log(g['N'][k] / g['EN']); dl = math.log(r['Dk'][k] / r['N'][k]) - math.log(g['Dk'][k] / g['N'][k])
        s += f' {d:+8.4f} {e:6.4f} {dd:+8.4f} {dl:+8.4f} {r["Dk"][1] / r["N"][1]:6.4f}'
    print(s + f' {r["pop"] / r["n"]:8.3f} {r["O"]:7d} {r["cuts"]:6d}')
for X, g in ref.items(): print(f'reference, edge length {X}: ln tau {math.log(g["E"] / g["D"]):.4f} +- {1 / math.sqrt(g["D"]):.4f} ({g["D"]} deaths of either edge)')
