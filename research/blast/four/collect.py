#!/usr/bin/env python3
"""Table of the rows in data/rows (ec.c's output files TAG_sSEED.txt).

    python3 research/blast/four/collect.py [TAGPREFIX ...]
    python3 research/blast/four/collect.py --pool R TAG TAG ...     (weighted mean of the rows' Delta, chi-square)

ln tau = ln(exposure / deaths of the watched face) +- 1/sqrt(deaths); Delta = against the pooled rows whose tag starts
with "gump" at the same R (same program, same estimator); rows of one tag (different seeds) are pooled.
dips = descents of the face from >= H to < H per hull-generation, deadliness = share of them ending in the face's
death before it is back at H, P1 = share of descents to <= 1 cell that end in death (REC line; H = round(A/4)).
"""
import glob, math, os, re, sys
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
rows = defaultdict(lambda: dict(E=0.0, D=0, N=defaultdict(int), Dk=defaultdict(int), seeds=[], spec=''))
for f in sorted(glob.glob(os.path.join(HERE, 'data', 'rows', '*.txt'))):
    tag, seed = re.match(r'(.*)_s(\d+)\.txt', os.path.basename(f)).groups()
    txt = open(f).read().splitlines()
    b = [l for l in txt if l.startswith('BRUTE')][0].split(); R = int(b[2])
    r = rows[(R, tag)]; r['E'] += float(b[b.index('exposure') + 1]); r['D'] += int(b[b.index('watched') + 1]); r['seeds'].append(seed)
    e = [l for l in txt if l.startswith('EDGE')]
    if e: r['spec'] = ' '.join(e[0].split(':')[0].split()[2:]) if ' spec - ' not in e[0] else '(' + [l for l in txt if l.startswith('BIAS')][0].split(' : ')[0].split('seed')[0] + ')'
    if e: r['spec'] = e[0].split(' : ')[0].replace('EDGE spec ', '').replace(' hold 1', '').replace(' cellbias 0', '').replace(' epop -1--1', '').replace(' prop -1:0.00000:1', '').replace(' span 1 stride 1', '').replace(' delay 0', '') if ' spec - ' not in e[0] else 'no edges; full ' + b[b.index('DW') + 1] + '/' + b[b.index('DO') + 1]
    rec = [l for l in txt if l.startswith('REC')][0].split(); r['H'] = int(rec[2])
    for tok in rec[4:]:
        k, v = tok.split(':'); n_, d_, c_ = map(int, v.split('/')); r['N'][int(k)] += n_; r['Dk'][int(k)] += d_
ref = {}
for (R, tag), r in rows.items():
    if tag.startswith('gump'):
        g = ref.setdefault(R, dict(E=0.0, D=0, N=defaultdict(int), Dk=defaultdict(int), H=r['H']))
        g['E'] += r['E']; g['D'] += r['D']
        for k in r['N']: g['N'][k] += r['N'][k]; g['Dk'][k] += r['Dk'][k]
pref = sys.argv[1:]
if pref and pref[0] == '--pool':       # collect.py --pool R TAG TAG ...: weighted mean of the listed rows' Delta and its chi-square
    R = int(pref[1]); g = ref[R]; lg = math.log(g['E'] / g['D']); vals = []
    for tag in pref[2:]:
        r = rows[(R, tag)]; vals.append((math.log(r['E'] / r['D']) - lg, 1 / r['D']))
    w = sum(1 / v for _, v in vals); m = sum(d / v for d, v in vals) / w; chi = sum((d - m) ** 2 / v for d, v in vals)
    print(f'{len(vals)} rows: weighted mean Delta {m:+.4f} +- {math.sqrt(1 / w + 1 / g["D"]):.4f} (reference error included), chi2 {chi:.1f} on {len(vals) - 1}, min {min(d for d, _ in vals):+.4f}, max {max(d for d, _ in vals):+.4f}')
    sys.exit(0)
print(f'{"R":>2s} {"tag":14s} {"deaths":>8s} {"ln tau":>8s} {"Delta":>8s} {"+-":>6s} {"dlnDips":>8s} {"dlnDeadl":>8s} {"P1":>6s}  spec')
for (R, tag), r in sorted(rows.items(), key=lambda x: (x[0][0], x[0][1])):
    if pref and not any(tag.startswith(p) for p in pref): continue
    if not r['D']: continue
    lt = math.log(r['E'] / r['D']); g = ref.get(R)
    if g:
        d = lt - math.log(g['E'] / g['D']); e = math.sqrt(1 / r['D'] + (0 if tag.startswith('gump') else 1 / g['D'])); k = r['H'] - 1
        dd = math.log(r['N'][k] / r['E']) - math.log(g['N'][k] / g['E']); dl = math.log(r['Dk'][k] / r['N'][k]) - math.log(g['Dk'][k] / g['N'][k])
        print(f'{R:2d} {tag:14s} {r["D"]:8d} {lt:8.4f} {d:+8.4f} {e:6.4f} {dd:+8.4f} {dl:+8.4f} {r["Dk"][1] / r["N"][1]:6.4f}  {r["spec"]}  seeds {",".join(r["seeds"])}')
    else:
        print(f'{R:2d} {tag:14s} {r["D"]:8d} {lt:8.4f}  (no gump row)  {r["spec"]}')
for R, g in ref.items(): print(f'gump reference R = {R}: ln tau {math.log(g["E"] / g["D"]):.4f} +- {1 / math.sqrt(g["D"]):.4f} ({g["D"]} deaths)')
