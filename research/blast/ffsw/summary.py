#!/usr/bin/env python3
"""Tables of research/blast/ffsw from the rows in data/.   python3 research/blast/ffsw/summary.py"""
import glob, math, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, 'data')
ANCHOR = {(1, 4, 21): (13.1622, 0.0007), (1, 4, 28): (17.5387, 0.0031), (1, 12, 28): (17.3175, 0.0031), (1, 17, 32): (19.7405, 0.0059),
          (1, 16, 36): (22.1557, 0.0121), (6, 0, 6): (22.5405, 0.0074)}
print('== plain running (BASIN lines): pooled per lattice and number of real layers (L = 8: gump, tau = 2 E / deaths) ==')
pool = {}
for f in sorted(glob.glob(os.path.join(D, '*brute*.txt'))):
    head = open(f).readline().split(); hkd = tuple(int(x) for x in head[1:4])
    for line in open(f):
        m = re.match(r'BASIN mode (\d) A (\d+) L (\d) exposure (\S+) deaths (\d+) \(layer0 (\d+) layer7 (\d+)\)', line)
        if m:
            L = int(m.group(3)); e = float(m.group(4)); d = int(m.group(6)) + int(m.group(7)); k = (hkd, L)
            pool[k] = (pool.get(k, (0, 0, 0))[0] + e, pool.get(k, (0, 0, 0))[1] + d, pool.get(k, (0, 0, 0))[2] + 1)
for (hkd, L), (e, d, nf) in sorted(pool.items()):
    lt = math.log((2 if L == 8 else 1) * e / d); er = 1 / math.sqrt(d); a = ANCHOR.get(hkd)
    print(f'  {hkd} A = {3 * hkd[0] * hkd[2]:3d} L = {L}: {nf} files, exposure {e:.4e}, deaths {d:6d}, ln tau = {lt:.4f} +- {er:.4f}' + (f'   minus anchor {a[0]:.4f}: {lt - a[0]:+.4f} +- {math.hypot(er, a[1]):.4f}' if a else ''))
print('== splitting estimates (RESULT lines) ==')
for f in sorted(glob.glob(os.path.join(D, 'ffs*.txt'))):
    txt = open(f).read().split('\n'); head = txt[0].split(); res = [l for l in txt if l.startswith('RESULT')]
    if not res: continue
    t = res[0].split(); hkd = tuple(int(x) for x in t[1:4]); L = int(t[7]); reps = int(t[9]); mean = float(t[13]); sd = float(t[15]); sem = float(t[17])
    bas = [l for l in txt if 'basin:' in l][0].split(); expo = float(bas[2]); cross = int(bas[4]); deaths = int(bas[8])
    roots = [l for l in txt if ' stage ' in l][-1].split()[-1]; a = ANCHOR.get(hkd)
    brute_sd = 1 / math.sqrt(expo / math.exp(mean))
    print(f'  {os.path.basename(f):38s} {head[0]:8s} L = {L} reps {reps:2d}: ln tau = {mean:.4f} +- {sem:.4f} (sd of one replication {sd:.3f}; plain running on the same exposure {expo:.2e} would give {brute_sd:.3f}; variance gain {(brute_sd / sd) ** 2:5.1f}); first replication: crossings {cross}, roots of deaths {roots}'
          + (f'; minus anchor {mean - a[0]:+.3f}' if a else ''))
print('== commitment (COMMIT tables) ==')
for f in sorted(glob.glob(os.path.join(D, 'commit*.txt'))):
    print(' ', os.path.basename(f)); print(''.join('    ' + l for l in open(f)))
