#!/usr/bin/env python3
"""fullnames.py IDX: from decls.tsv and ns.tsv write full.tsv (module, line, kind, namespace-qualified name).
Approximate: tracks `namespace X` / `section` / `end`; ignores `open ... in` and `_root_` is honoured."""
import sys, os, collections
idx = sys.argv[1]
ev = collections.defaultdict(list)
for ln in open(os.path.join(idx, 'ns.tsv'), encoding='utf-8'):
    m, l, k, a = ln.rstrip('\n').split('\t')
    if k in ('namespace', 'section', 'end'): ev[m].append((int(l), 0, k, a))
out = open(os.path.join(idx, 'full.tsv'), 'w', encoding='utf-8')
cur = None; buf = []
def flush(mod, rows):
    items = sorted(ev.get(mod, []) + rows)
    st = []
    for l, o, k, a in items:
        if o == 0:
            if k == 'namespace': st.append(('n', a.split()[0] if a.split() else ''))
            elif k == 'section': st.append(('s', ''))
            elif k == 'end' and st: st.pop()
        else:
            name = a
            if name.startswith('_root_.'): full = name[7:]
            else: full = '.'.join([x for t, x in st if t == 'n' and x] + ([name] if name else []))
            out.write(f'{mod}\t{l}\t{k}\t{full}\n')
for ln in open(os.path.join(idx, 'decls.tsv'), encoding='utf-8'):
    m, l, k, a = ln.rstrip('\n').split('\t')
    if m != cur:
        if cur is not None: flush(cur, buf)
        cur, buf = m, []
    buf.append((int(l), 1, k, a))
flush(cur, buf); out.close()
# plain lists used by where.py
with open(os.path.join(idx, 'mods.txt'), 'w', encoding='utf-8') as f:
    for ln in open(os.path.join(idx, 'files.tsv'), encoding='utf-8'): f.write(ln.split('\t')[0] + '\n')
with open(os.path.join(idx, 'names.txt'), 'w', encoding='utf-8') as f:
    for ln in open(os.path.join(idx, 'full.tsv'), encoding='utf-8'): f.write(ln.rstrip('\n').split('\t')[3] + '\n')
