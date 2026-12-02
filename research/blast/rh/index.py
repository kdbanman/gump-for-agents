#!/usr/bin/env python3
"""One pass over a Lean source tree: writes, into OUT/,
  files.tsv   module, lines, bytes, n_decls, n_imports
  imports.tsv module, imported module (one edge per line)
  decls.tsv   module, line, kind, name (name as written; namespaces in ns.tsv)
  ns.tsv      module, line, 'namespace'|'section'|'end'|'open', argument
  opts.tsv    module, line, option, value
  misc.tsv    module, line, tag, text   (syntax/macro/elab/attribute/comment-header lines)
Reads only; never executes anything from the tree.  Usage: python3 -I index.py SRC OUT
"""
import os, re, sys
src, out = sys.argv[1], sys.argv[2]
imp = re.compile(r'^\s*(?:public\s+|meta\s+)*import\s+(?:all\s+)?(\S+)')
decl = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|nonrec|partial|scoped|local)\s+)*'
                  r'(theorem|lemma|def|abbrev|instance|structure|class|inductive|alias|opaque|axiom)\b\s*(?:\(priority[^)]*\)\s*)?([^\s:({\[]*)')
nsre = re.compile(r'^\s*(namespace|section|end|open)\b\s*(.*)')
opt = re.compile(r'set_option\s+(\S+)\s+(\S+)')
miscre = re.compile(r'^\s*(?:local\s+|scoped\s+)?(notation|macro|macro_rules|syntax|elab|elab_rules|infixl?|infixr|prefix|postfix|declare_syntax_cat|notation3|attribute|initialize|run_cmd|#\w+|/-[-!]|variable|universe|termination_by|decreasing_by)')
F = {n: open(os.path.join(out, n + '.tsv'), 'w', encoding='utf-8') for n in ('files', 'imports', 'decls', 'ns', 'opts', 'misc')}
n = 0
for dp, dn, fn in os.walk(src):
    dn.sort()
    for f in sorted(fn):
        if not f.endswith('.lean'): continue
        p = os.path.join(dp, f); mod = os.path.relpath(p, src)[:-5].replace(os.sep, '.')
        with open(p, encoding='utf-8', errors='replace') as fh: txt = fh.read()
        lines = txt.split('\n'); nd = ni = 0
        for i, ln in enumerate(lines, 1):
            m = imp.match(ln)
            if m: F['imports'].write(f'{mod}\t{m.group(1)}\n'); ni += 1; continue
            m = decl.match(ln)
            if m: F['decls'].write(f'{mod}\t{i}\t{m.group(1)}\t{m.group(2)}\n'); nd += 1
            m = nsre.match(ln)
            if m: F['ns'].write(f'{mod}\t{i}\t{m.group(1)}\t{m.group(2).strip()[:120]}\n')
            for m in opt.finditer(ln): F['opts'].write(f'{mod}\t{i}\t{m.group(1)}\t{m.group(2)}\n')
            m = miscre.match(ln)
            if m: F['misc'].write(f'{mod}\t{i}\t{m.group(1)}\t{ln.strip()[:160]}\n')
        F['files'].write(f'{mod}\t{len(lines)}\t{len(txt.encode("utf-8"))}\t{nd}\t{ni}\n')
        n += 1
for f in F.values(): f.close()
print(n, 'files')
