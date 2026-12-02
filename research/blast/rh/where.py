#!/usr/bin/env python3
"""where.py IDX REGEX [-d DEPTH] [-k N]: where do declaration or module names matching REGEX (case-insensitive) live?
Prints the top directories (first DEPTH path components) with counts, and sample names."""
import sys, os, re, collections
idx, rx = sys.argv[1], re.compile(sys.argv[2], re.I)
d = 4; k = 8
a = sys.argv[3:]
for i in range(0, len(a), 2):
    if a[i] == '-d': d = int(a[i+1])
    if a[i] == '-k': k = int(a[i+1])
dm = collections.Counter(); dn = collections.Counter(); ex = collections.defaultdict(list)
for ln in open(os.path.join(idx, 'mods.txt'), encoding='utf-8'):
    m = ln.strip()
    if rx.search(m.split('.')[-1]) or rx.search('.'.join(m.split('.')[d:-1])):
        key = '.'.join(m.split('.')[:d]); dm[key] += 1
        if len(ex[key]) < 4: ex[key].append('M:' + '.'.join(m.split('.')[d:]))
for ln in open(os.path.join(idx, 'full.tsv'), encoding='utf-8'):
    m, l, kind, name = ln.rstrip('\n').split('\t')
    if rx.search(name):
        key = '.'.join(m.split('.')[:d]); dn[key] += 1
        if len(ex[key]) < 8: ex[key].append(f'{kind} {name} @{m.split(".")[-1]}:{l}')
tot = collections.Counter(); tot.update(dm); tot.update(dn)
print(f'== /{sys.argv[2]}/ modules {sum(dm.values())} decls {sum(dn.values())}')
for key, n in tot.most_common(k):
    print(f'  {key}: modules {dm[key]}, decls {dn[key]}')
    for e in ex[key][:6]: print('      ', e[:170])
