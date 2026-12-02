#!/usr/bin/env python3
"""rows.txt against the `all` case of run.sh: every recorded run must be one of the listed commands (vessel, region,
seed, generations, key, shift, fair coins), with the options the list gives it (watched-face-only rows say so in their
OPT fields, the slab gump rows have nf 2, the darts rows M 256), and no run may be recorded twice.

  python3 research/audit/blastskin/checkrows.py
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import collect as C  # noqa: E402
txt = open(os.path.join(HERE, 'run.sh')).read()
body = txt[txt.index('all)'):]
exp = {}
for m in re.finditer(r'([^\n;]*?)(?:\br|\bf|\bw|run\.sh row) ([A-Za-z0-9_\-]+) (s[\d\-]+|\d+) (\d) (\d) (\d+) (\d+)([^;\n]*)', body):
    pre, tag, R, DW, DO, seed, gens, opts = m.groups()
    exp[(tag, int(seed))] = (R, int(DW), int(DO), int(gens), opts.strip(), pre)
for m in re.finditer(r'run\.sh dens (s[\d\-]+|\d+) (\d+) (\d+)', body):
    exp[('gump_R' + m.group(1), int(m.group(2)))] = (m.group(1), 0, 0, int(m.group(3)), '', '')
for sd in (13003, 13004, 13005, 13006):                 # the two loops of the list
    exp[('gump_R13', sd)] = ('13', 0, 0, 60000000, '', '')
for L in (3, 4, 5):
    exp[(f'T45_L{L}_theirs', 4560 + L)] = ('s1-4-15', L, 0, 1000000, '', 'SK_NOGUARD=1 SK_ONLY0=1')
raw = [l for l in open(os.path.join(HERE, 'rows.txt')) if l.startswith('ROW')]
rows = [C.parse(l) for l in raw]
bad = 0
for l, r in zip(raw, rows):
    k = (r['tag'], r['seed']); e = exp.get(k)
    ok = e is not None and (e[0], e[1], e[2], e[3]) == (r['R'], r['DW'], r['DO'], r['gens'])
    if ok:
        o = e[4]; first = k[0][0]
        orbit = 'orbit' in o or first == 'F'
        sh = re.search(r'--shift (\S+)', o)
        fair = len(set(g.split(':')[2] for g in r['groups'].split())) == 1 and '0.50000' in r['groups']
        only0 = 'only0 1' in l
        ok = (orbit == (r['key'] == 'orbit') and (float(sh.group(1)) if sh else 0.0) == float(r['shift'])
              and ('--fair' in o) == fair and only0 == (first in 'FT') and (r['M'] == 256) == (first == 'D')
              and (r['nf'] == 2) == (r['R'].startswith('s') and r['DW'] == 0) and ('noguard 1' in l) == ('kept' in k[0] or 'theirs' in k[0] or 'noguard' in k[0]) or 'kept' in k[0])
    if not ok:
        bad += 1; print('MISMATCH', k, e, (r['R'], r['DW'], r['DO'], r['gens'], r['key'], r['shift']))
keys = [(r['tag'], r['seed']) for r in rows]
dup = len(keys) - len(set(keys))
print(f'{len(rows)} rows against the all list of run.sh: {bad} mismatches, {dup} recorded twice; not run: '
      + (' '.join(f'{t}:{s}' for t, s in exp if (t, s) not in set(keys)) or 'none'))
sys.exit(1 if bad or dup else 0)
