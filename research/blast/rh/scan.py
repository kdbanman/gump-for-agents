#!/usr/bin/env python3
"""scan.py SRC OUT.json: one read-only pass.  Counts identifiers of interest (with sample hits), comment lines,
declaration lengths (lines from one top-level declaration keyword to the next), `by`-proof first tactics, tactic words."""
import os, re, sys, json, collections
src, out = sys.argv[1], sys.argv[2]
words = ['plugAll', 'plugWin', 'every_character_of_green_v_win', 'kcopy', 'kexactB', 'kc%', 'kq%', 'kd%', 'cpt_copy_thms', 'Stepanov', 'stepanov', 'Vandiver', 'vandiver',
         'respectTransparency', 'decide', 'native_decide', 'omega', 'linarith', 'nlinarith', 'positivity', 'simp', 'aesop', 'grind', 'exact?', 'apply?',
         'norm_num', 'ring', 'field_simp', 'gcongr', 'fun_prop', 'tauto', 'bound', 'polyrith', 'linear_combination', 'first |', 'erw', 'convert', 'calc', 'classical',
         'Classical.choice', 'HEq', 'cast', 'sorry', 'TODO', 'Claude', 'GPT', 'Bost', 'Behrend', 'Iwasawa', 'Subsingleton.elim', 'trivial', 'rfl', 'show', 'change',
         'private', 'noncomputable', 'open Classical', 'unfold', 'delta', 'with_reducible', 'set_option maxHeartbeats 1000000 in', 'omit', 'include', 'variable',
         'UnusedSlot', 'True', 'False.elim', 'absurd', 'exfalso', 'Nonempty', 'Fact', 'IsEmpty']
wre = {w: re.compile(r'(?<![A-Za-z0-9_.\'])' + re.escape(w) + r'(?![A-Za-z0-9_\'])') for w in words}
cnt = collections.Counter(); files = collections.Counter(); hits = collections.defaultdict(list)
comment = 0; blockc = 0; lens = collections.Counter(); thm_lens = collections.Counter(); term_proofs = 0; by_proofs = 0
declre = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)*(?:set_option \S+ \S+ in\s*)*(?:(?:private|protected|noncomputable|nonrec|scoped|local)\s+)*(theorem|lemma|def|abbrev|instance|structure|class|inductive)\b')
optin = collections.Counter(); linelen = collections.Counter(); first = collections.Counter(); nfiles = 0
for dp, dn, fn in os.walk(src):
    for f in fn:
        if not f.endswith('.lean'): continue
        p = os.path.join(dp, f); rel = os.path.relpath(p, src); nfiles += 1
        with open(p, encoding='utf-8', errors='replace') as fh: txt = fh.read()
        for w, r in wre.items():
            if w in txt:
                k = len(r.findall(txt))
                if k:
                    cnt[w] += k; files[w] += 1
                    if len(hits[w]) < 25:
                        m = r.search(txt); ln = txt.count('\n', 0, m.start()) + 1
                        hits[w].append((rel, ln, txt[txt.rfind('\n', 0, m.start()) + 1: txt.find('\n', m.end())][:200]))
        lines = txt.split('\n'); cur = None; curkind = None
        for i, ln in enumerate(lines):
            s = ln.strip()
            if s.startswith('--'): comment += 1
            if '/-' in s: blockc += 1
            L = len(ln); linelen[min(L // 50, 20)] += 1
            if s.startswith('set_option') and s.endswith(' in'): optin[' '.join(s.split()[1:3])] += 1
            m = declre.match(ln)
            if m or s.startswith(('end ', 'namespace ', 'section', 'open ', 'variable', 'set_option', 'attribute', 'import')) and not ln.startswith(' '):
                if cur is not None:
                    n = i - cur
                    b = 0 if n <= 1 else 1 if n <= 3 else 2 if n <= 10 else 3 if n <= 30 else 4 if n <= 100 else 5 if n <= 300 else 6 if n <= 1000 else 7
                    lens[b] += 1
                    if curkind in ('theorem', 'lemma'): thm_lens[b] += 1
                cur = i if m else None; curkind = m.group(1) if m else None
                if m and m.group(1) in ('theorem', 'lemma'):
                    j = i
                    while j < len(lines) and j < i + 40 and ':=' not in lines[j]: j += 1
                    if j < len(lines) and ':=' in lines[j]:
                        tail = lines[j].split(':=', 1)[1].strip()
                        if tail.startswith('by'):
                            by_proofs += 1; t = tail[2:].strip() or (lines[j + 1].strip() if j + 1 < len(lines) else '')
                            first[t.split(' ')[0][:20]] += 1
                        else: term_proofs += 1
json.dump({'nfiles': nfiles, 'cnt': cnt, 'files': files, 'hits': hits, 'comment_lines': comment, 'block_comment_lines': blockc,
           'decl_len_bins(<=1,3,10,30,100,300,1000,more)': sorted(lens.items()), 'thm_len_bins': sorted(thm_lens.items()), 'term_proofs': term_proofs, 'by_proofs': by_proofs,
           'set_option_in': optin.most_common(30), 'line_len_bins_of_50': sorted(linelen.items()), 'first_tactic': first.most_common(40)}, open(out, 'w'), indent=1)
print('done', nfiles)
