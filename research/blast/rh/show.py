#!/usr/bin/env python3
"""show.py SRC IDX name [name...] [-n LINES] [-m MODULE_SUBSTR]: print declarations whose written name ends with the
given dotted suffix (from full.tsv), with LINES lines of source each.  Reads only."""
import sys, os, subprocess
src, idx = sys.argv[1], sys.argv[2]
args = sys.argv[3:]; n = 12; msub = None; names = []
i = 0
while i < len(args):
    if args[i] == '-n': n = int(args[i+1]); i += 2
    elif args[i] == '-m': msub = args[i+1]; i += 2
    else: names.append(args[i]); i += 1
pat = '|'.join(r'\t(.*\.)?' + nm.replace('.', r'\.') + '$' for nm in names)
r = subprocess.run(['grep', '-E', pat, os.path.join(idx, 'full.tsv')], capture_output=True, text=True).stdout
for row in r.splitlines():
    mod, ln, kind, name = row.split('\t')
    if msub and msub not in mod: continue
    p = os.path.join(src, mod.replace('.', os.sep) + '.lean')
    with open(p, encoding='utf-8', errors='replace') as fh: L = fh.read().split('\n')
    ln = int(ln)
    print(f'### {mod}:{ln}  [{kind} {name}]  (file {len(L)} lines)')
    for k in range(ln - 1, min(len(L), ln - 1 + n)): print(f'{k+1:5d}  {L[k][:400]}')
    print()
