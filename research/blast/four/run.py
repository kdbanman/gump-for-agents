#!/usr/bin/env python3
"""Run rows of ec.c one after another (ONE process), skipping rows already present.

    python3 research/blast/four/run.py BATCHFILE

A batch file has one row per line:  TAG R SEED GENS DW DO BIAS [ENV=VALUE ...]      (# comments; M is always 0)
Output: research/scratch/blast/four/rows/TAG_sSEED.txt while the row runs, copied to research/blast/four/data/rows/
when it has finished (nothing is written into the tracked directory by a running job).
"""
import os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(HERE, '..', '..', 'scratch', 'blast', 'four'); os.makedirs(S, exist_ok=True)
OUT = os.path.join(HERE, 'data', 'rows'); os.makedirs(OUT, exist_ok=True)
BIN = os.path.join(S, os.environ.get('EC_BIN', 'ec'))
if not os.path.exists(BIN):
    subprocess.check_call(['gcc', '-O3', '-march=native', '-o', BIN, os.path.join(HERE, 'ec.c'), '-lm'])
for line in open(sys.argv[1]):
    line = line.split('#')[0].strip()
    if not line: continue
    t = line.split()
    tag, R, seed, gens, dw, do, bias = t[:7]
    env = dict(os.environ); env.update(dict(x.split('=', 1) for x in t[7:]))
    out = os.path.join(OUT, f'{tag}_s{seed}.txt')
    if os.path.exists(out) and 'REC' in open(out).read(): continue
    if os.path.exists(os.path.join(S, 'STOP')): break
    live = os.path.join(S, 'rows', f'{tag}_s{seed}.txt'); os.makedirs(os.path.dirname(live), exist_ok=True)
    with open(live, 'w') as f:        # live output stays in scratch; the finished file is copied into data/rows
        subprocess.check_call(['nice', '-n', '10', BIN, R, 'brute', seed, gens, '0', dw, do, bias], stdout=f, env=env)
    shutil.copyfile(live, out)
    print('done', tag, flush=True)
