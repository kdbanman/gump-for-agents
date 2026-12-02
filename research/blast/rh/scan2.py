#!/usr/bin/env python3
"""scan2.py SRC: counts of the Prop-as-interface pattern.  Read-only."""
import os, re, sys, collections
src = sys.argv[1]
pats = {
 'def_Prop': re.compile(r'^\s*(?:noncomputable\s+)?def\s+\S+.*:\s*Prop\s*:=', re.M),
 'def_Prop_no_args': re.compile(r'^\s*def\s+\S+\s*:\s*Prop\s*:=', re.M),
 'structure_Prop': re.compile(r'^\s*structure\s+\S+.*:\s*Prop\s+where', re.M),
 'thm_statement_is_one_name': re.compile(r"^\s*theorem\s+\S+\s*:\s*[A-Za-z_][\w.'₀-₉]*\s*:=", re.M),
 'thm_takes_named_Prop_hyps_only': re.compile(r"^\s*theorem\s+\S+(?:\s*\(\w+\s*:\s*[A-Za-z_][\w.'₀-₉]*\))+\s*:\s*[A-Za-z_][\w.'₀-₉]*\s*:=", re.M),
 'first_exact_wrapper': re.compile(r'^\s*first \| exact @', re.M),
 'noncomputable_section': re.compile(r'^noncomputable section', re.M),
 'import_Mathlib_whole': re.compile(r'^import Mathlib\s*$', re.M),
 'goal1': re.compile(r'\bgoal1\b'),
 'sorry_free_marker_print_axioms': re.compile(r'#print axioms'),
}
c = collections.Counter(); f = collections.Counter()
for dp, dn, fn in os.walk(src):
    for x in fn:
        if not x.endswith('.lean'): continue
        with open(os.path.join(dp, x), encoding='utf-8', errors='replace') as fh: t = fh.read()
        for k, r in pats.items():
            n = len(r.findall(t))
            if n: c[k] += n; f[k] += 1
for k in pats: print(k, c[k], 'in', f[k], 'files')
