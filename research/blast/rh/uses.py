#!/usr/bin/env python3
"""uses.py SRC IDX: a name-level USE graph, as opposed to the import graph.

File A "may use" file B if A's text contains an identifier token equal to the last component of a declaration of B
and depth(B) < depth(A) in the import graph (necessary for B to be imported by A).  Reachability from Main along
these edges OVER-estimates real term dependency (homonyms all count), so the files NOT reached are a lower bound
on files that are imported by Main but whose declarations no chain of mentions from Main ever names.
Implicit use cannot be seen in names, so every file that declares an instance, an attribute (@[...], attribute
[...]), a notation, macro, syntax, elab or `deriving` is treated as a root (conservative variant).  The second
variant ("distinctive") keeps only names declared in at most 3 files and has no implicit roots: an indication, not
a bound.  Reads only.  Needs IDX/full.tsv, files.tsv, depth.tsv (index.py, fullnames.py, shape.py)."""
import os, re, sys, collections, array
src, idx = sys.argv[1], sys.argv[2]
mods = [l.split('\t')[0] for l in open(os.path.join(idx, 'files.tsv'), encoding='utf-8')]
lines = {l.split('\t')[0]: int(l.split('\t')[1]) for l in open(os.path.join(idx, 'files.tsv'), encoding='utf-8')}
mid = {m: i for i, m in enumerate(mods)}
depth = [0] * len(mods)
for l in open(os.path.join(idx, 'depth.tsv'), encoding='utf-8'):
    m, d = l.rstrip('\n').split('\t'); depth[mid[m]] = int(d)
definers = collections.defaultdict(set)
for l in open(os.path.join(idx, 'full.tsv'), encoding='utf-8'):
    m, ln, kind, name = l.rstrip('\n').split('\t')
    lc = name.split('.')[-1]
    if lc: definers[lc].add(mid[m])
tokid = {t: i for i, t in enumerate(definers)}
deflist = [None] * len(tokid)
for t, i in tokid.items(): deflist[i] = sorted(definers[t])
tok = re.compile(r"[^\W\d][\w'₀-₉]*")
implicit = re.compile(r"@\[|^\s*(?:local |scoped )?(?:attribute|instance|notation|notation3|macro|macro_rules|syntax|elab|infixl?|infixr|prefix|postfix)\b|\bderiving\b", re.M)
used = [None] * len(mods); imp_root = bytearray(len(mods))
keys = tokid.keys()
for m, i in mid.items():
    with open(os.path.join(src, m.replace('.', os.sep) + '.lean'), encoding='utf-8', errors='replace') as fh: txt = fh.read()
    ts = set(tok.findall(txt)) & keys
    used[i] = array.array('I', (tokid[t] for t in ts))
    if implicit.search(txt): imp_root[i] = 1
order = sorted(range(len(mods)), key=lambda i: -depth[i])
def run(maxdef, implicit_roots):
    reached = bytearray(len(mods)); reached[mid['Main']] = 1
    if implicit_roots:
        for i in range(len(mods)):
            if imp_root[i]: reached[i] = 1
    expanded = bytearray(len(tokid))
    for f in order:
        if not reached[f]: continue
        d = depth[f]
        for t in used[f]:
            if expanded[t]: continue
            ds = deflist[t]
            if maxdef and len(ds) > maxdef: continue
            expanded[t] = 1
            for m in ds:
                if depth[m] < d: reached[m] = 1
    return reached
for name, maxdef, ir in (('conservative', 0, True), ('conservative without implicit roots', 0, False), ('distinctive (names with <= 3 defining files), no implicit roots', 3, False)):
    r = run(maxdef, ir)
    un = [i for i in range(len(mods)) if not r[i]]
    by = collections.Counter(mods[i].split('.')[0] for i in un)
    by2 = collections.Counter('.'.join(mods[i].split('.')[:2]) for i in un)
    ul = sum(lines[mods[i]] for i in un)
    print(f'## {name}: unreached files {len(un)} of {len(mods)} ({100*len(un)/len(mods):.1f}%), lines {ul} ({100*ul/sum(lines.values()):.1f}%)')
    print('   by top dir', by.most_common(8)); print('   by second level', by2.most_common(8))
    st = sum(1 for i in un if mods[i].endswith('Statement'))
    print('   of which *Statement modules', st, '; Imports* hubs', sum(1 for i in un if mods[i].split('.')[-1].startswith('Imports')))
    for probe in ('Development.AutomorphicArithmetic.CharacterBoxes.EveryCharacter', 'Development.AutomorphicArithmetic.ThetaCorrespondence.FockModels.EveryCharacterE',
                  'Development.AbelianVarietyTheory.Definitions.GlobalTwisting.APerTw', 'Development.AbelianVarietyTheory.Definitions.GlobalTwisting.DRS',
                  'Development.AutomorphicArithmetic.ThetaCorrespondence.ThetaPairLifts.ThirdPlaceSeries.TopPlug', 'Formalism.BehrendSets.Statement', 'Formalism.Statement'):
        print('   reached?', probe.split('.')[-2] + '.' + probe.split('.')[-1], bool(r[mid[probe]]))
    open(os.path.join(idx, 'unreached_' + name.split()[0] + ('_noimp' if 'without' in name else '') + '.txt'), 'w').write('\n'.join(mods[i] for i in un))
print('files treated as implicit roots', sum(imp_root))
