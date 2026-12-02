#!/usr/bin/env python3
"""Import closure (within GumpMath / Gump) of the RowLife modules, and the git state of every file in it.
  python3 closure.py   (from anywhere)"""
import os, re, subprocess, glob
root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'lean'))
mroot = os.path.join(root, 'mathlib')
def path_of(mod):
    rel = mod.replace('.', '/') + '.lean'
    for base in (mroot, root):
        p = os.path.join(base, rel)
        if os.path.exists(p):
            return p
    return None
def imports(p):
    return re.findall(r'^import\s+(\S+)', open(p).read(), re.M)
start = sorted('GumpMath.' + os.path.basename(f)[:-5] for f in glob.glob(os.path.join(mroot, 'GumpMath', 'RowLife*.lean')))
seen, todo = set(), list(start)
while todo:
    m = todo.pop()
    if m in seen or not (m.startswith('GumpMath') or m.startswith('Gump')):
        continue
    p = path_of(m)
    if p is None:
        continue
    seen.add(m)
    todo += imports(p)
repo = os.path.abspath(os.path.join(root, '..', '..', '..'))
print(f"{len(start)} RowLife modules; import closure within GumpMath/Gump: {len(seen)} modules")
dirty = []
for m in sorted(seen):
    p = os.path.relpath(path_of(m), repo)
    st = subprocess.run(['git', 'status', '--porcelain', '--', p], cwd=repo, capture_output=True, text=True).stdout.strip()
    last = subprocess.run(['git', 'log', '-1', '--format=%h %cI %s', '--', p], cwd=repo, capture_output=True, text=True).stdout.strip()
    if st:
        dirty.append((m, st))
    if not m.startswith('GumpMath.RowLife') and (m.startswith('GumpMath.Skin') or m.startswith('GumpMath.Chain')):
        print(f"  {m:32s} last commit {last[:90]}")
skins = sorted(m for m in seen if m.startswith('GumpMath.Skin'))
print("Skin modules in the closure:", skins)
print("uncommitted changes in the closure:", dirty if dirty else "none")
paths = [os.path.relpath(path_of(m), repo) for m in sorted(seen)]
d = subprocess.run(['git', 'diff', '--stat', '200fc4c', 'HEAD', '--'] + paths, cwd=repo, capture_output=True,
                   text=True).stdout.strip()
print(f"diff of the {len(paths)} closure files between 200fc4c and HEAD:", d if d else "none")
