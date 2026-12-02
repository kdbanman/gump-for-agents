#!/usr/bin/env python3
"""shape.py IDX: directory sizes, import-depth profile, cross-directory imports, size quantiles.  Reads the index only."""
import sys, os, collections
idx = sys.argv[1]
files = {}
for ln in open(os.path.join(idx, 'files.tsv'), encoding='utf-8'):
    m, l, b, nd, ni = ln.rstrip('\n').split('\t'); files[m] = (int(l), int(b), int(nd), int(ni))
imps = collections.defaultdict(list); mathlib_all = set()
for ln in open(os.path.join(idx, 'imports.tsv'), encoding='utf-8'):
    a, b = ln.rstrip('\n').split('\t')
    if b in files: imps[a].append(b)
    elif b == 'Mathlib': mathlib_all.add(a)
top = lambda m: m.split('.')[0]
def tab(key, title, minfiles=0, limit=None):
    c = collections.defaultdict(lambda: [0, 0, 0])
    for m, (l, b, nd, ni) in files.items():
        k = key(m)
        if k is None: continue
        c[k][0] += 1; c[k][1] += l; c[k][2] += nd
    print('##', title); rows = sorted(c.items(), key=lambda kv: -kv[1][0])
    for k, (n, l, nd) in rows[:limit]:
        if n >= minfiles: print(f'{k}\t{n}\t{l}\t{nd}\t{l/n:.0f}')
tab(top, 'top: files lines decls lines/file')
tab(lambda m: '.'.join(m.split('.')[:2]) if m.count('.') >= 1 else None, 'second level', limit=80)
tab(lambda m: '.'.join(m.split('.')[:3]) if m.count('.') >= 2 else None, 'third level (top 150)', limit=150)
# depth = longest chain of project imports below a module
depth = {}
order = []
state = {}
for root in files:
    if root in state: continue
    st = [(root, iter(imps.get(root, ())))]; state[root] = 1
    while st:
        m, it = st[-1]
        for n in it:
            if n not in state: state[n] = 1; st.append((n, iter(imps.get(n, ())))); break
        else:
            st.pop(); depth[m] = 1 + max((depth[n] for n in imps.get(m, ())), default=-1)
print('## depth of Main', depth['Main'], 'max depth', max(depth.values()))
bins = collections.defaultdict(collections.Counter)
for m, d in depth.items(): bins[d // 25][top(m)] += 1
print('## depth profile (bins of 25): bin, total, by top dir')
for b in sorted(bins): print(b * 25, sum(bins[b].values()), dict(bins[b].most_common(8)))
print('## leaves (depth 0):', sum(1 for d in depth.values() if d == 0), 'by top', collections.Counter(top(m) for m, d in depth.items() if d == 0).most_common())
for t in sorted(set(map(top, files))):
    ds = sorted(d for m, d in depth.items() if top(m) == t)
    print('depth range', t, ds[0], ds[len(ds)//2], ds[-1])
# a longest chain from Main
m = 'Main'; chain = [m]
while imps.get(m):
    m = max(imps[m], key=lambda n: depth[n]); chain.append(m)
print('## longest chain from Main: length', len(chain))
for i in list(range(0, len(chain), max(1, len(chain)//60))) + [len(chain)-1]: print(i, depth[chain[i]], chain[i])
open(os.path.join(idx, 'chain.txt'), 'w').write('\n'.join(chain))
open(os.path.join(idx, 'depth.tsv'), 'w').write('\n'.join(f'{m}\t{d}' for m, d in depth.items()))
# cross imports
x = collections.Counter()
for a, bs in imps.items():
    for b in bs: x[(top(a), top(b))] += 1
print('## cross-directory import edges (from -> to)')
for (a, b), n in sorted(x.items(), key=lambda kv: -kv[1]): print(a, b, n)
print('## files importing all of Mathlib', len(mathlib_all), 'of', len(files))
def q(v, ps=(0.1, 0.25, 0.5, 0.75, 0.9, 0.99, 1.0)):
    v = sorted(v); return [v[min(len(v)-1, int(p*len(v)))] for p in ps]
print('## quantiles lines/file', q([f[0] for f in files.values()]))
print('## quantiles decls/file', q([f[2] for f in files.values()]))
print('## quantiles project imports/file', q([len(imps.get(m, ())) for m in files]))
indeg = collections.Counter(b for bs in imps.values() for b in bs)
print('## quantiles in-degree', q([indeg.get(m, 0) for m in files]), 'most imported:', indeg.most_common(12))
print('## files with 0 decls', sum(1 for f in files.values() if f[2] == 0), '; with exactly 1 decl', sum(1 for f in files.values() if f[2] == 1))
big = sorted(files.items(), key=lambda kv: -kv[1][0])[:12]
print('## largest files', [(m, v[0]) for m, v in big])
