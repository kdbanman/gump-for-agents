#!/usr/bin/env python3
"""Run rows of toy4.c one after another (ONE process), skipping rows already present.

    python3 research/blast/four/toyrun.py BATCHFILE          lines: TAG X Y SEED GENS ROWS [BIAS]
Live output in research/scratch/blast/four/toy/, finished rows copied to research/blast/four/data/toy/TAG_sSEED.txt.
"""
import os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(HERE, '..', '..', 'scratch', 'blast', 'four'); os.makedirs(os.path.join(S, 'toy'), exist_ok=True)
OUT = os.path.join(HERE, 'data', 'toy'); os.makedirs(OUT, exist_ok=True)
BIN = os.path.join(S, 'toy4')
if not os.path.exists(BIN): subprocess.check_call(['gcc', '-O3', '-march=native', '-o', BIN, os.path.join(HERE, 'toy4.c'), '-lm'])
for line in open(sys.argv[1]):
    t = line.split('#')[0].split()
    if not t: continue
    out = os.path.join(OUT, f'{t[0]}_s{t[3]}.txt')
    if os.path.exists(out): continue
    live = os.path.join(S, 'toy', os.path.basename(out))
    with open(live, 'w') as f: subprocess.check_call(['nice', '-n', '10', BIN] + t[1:], stdout=f)
    shutil.copyfile(live, out); print('done', t[0], flush=True)
