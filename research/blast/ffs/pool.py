#!/usr/bin/env python3
"""Pool replications of ffs.c.

    python3 research/blast/ffs/pool.py FILE [FILE ...]

Every RESULT line is one independent replication (its own seed, basin run, levels and trials) and one unbiased
estimate of the watched face's death rate. Per group (R, DW, DO, K, and the file's tag = its name up to the first
"_s<seed>" or extension):
  ln tau = -ln(mean of the rates); error = (standard error of that mean) / mean, from the scatter of the replications
  (no formula for the estimator's variance is used); also the mean of the single ln tau (biased low by half the
  variance, quoted as a check on skewness), the s.d. of a single replication, and a jackknife error of ln(mean).
  brute = sum of watched deaths / sum of exposure over the basin runs of the same replications (when there are any).
"""
import math, os, re, sys
from collections import defaultdict

def parse(files):
    G = defaultdict(lambda: dict(rates=[], lnt=[], E=0.0, n0=0, sec=0.0, lg=0, anc=[], deaths=[], mism=0, stages=[], flux=[], lam=set()))
    for f in files:
        tag = re.sub(r'(_s\d+)?(\.txt)?$', '', os.path.basename(f))
        for l in open(f):
            t = l.split()
            if not t: continue
            kv = {t[i]: t[i + 1] for i in range(1, len(t) - 1, 2)} if t[0] in ('RESULT', 'BASIN') else {}
            if t[0] == 'BASIN':
                key = (tag, int(kv['R']), int(kv['DW']))
                G[key]['E'] += float(kv['exposure']); G[key]['n0'] += int(kv['watched'])
            if t[0] == 'RESULT':
                key = (tag, int(kv['R']), int(kv['DW']))
                g = G[key]; g['A'] = int(kv['A']); g['K'] = int(kv['K'])
                r = float(kv['rate']); g['rates'].append(r)
                if r > 0: g['lnt'].append(-math.log(r))
                g['sec'] += float(kv['sec']); g['lg'] += int(kv['lanegens']); g['anc'].append(int(kv['ancestors'])); g['deaths'].append(int(kv['deaths']))
                g['mism'] += int(kv.get('mismatch', 0)); g['stages'].append(int(kv['stages'])); g['flux'].append(float(kv['flux'])); g['lam'].add((float(kv['lamA']), float(kv['lam0'])))
    return G

def summarize(g):
    r = g['rates']; n = len(r); m = sum(r) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in r) / (n - 1)) if n > 1 else float('nan')
    sem = sd / math.sqrt(n)
    lnt = -math.log(m); err = sem / m
    jk = [-math.log((m * n - x) / (n - 1)) for x in r] if n > 1 else [lnt]
    jm = sum(jk) / len(jk); jerr = math.sqrt((n - 1) / n * sum((x - jm) ** 2 for x in jk)) if n > 1 else float('nan')
    L = g['lnt']; ml = sum(L) / len(L); sl = math.sqrt(sum((x - ml) ** 2 for x in L) / (len(L) - 1)) if len(L) > 1 else float('nan')
    return dict(n=n, lnt=lnt, err=err, jerr=jerr, meanln=ml, sdln=sl, zeros=n - len(L))

if __name__ == '__main__':
    G = parse(sys.argv[1:])
    print(f'{"tag":28s} {"R":>2s} {"A":>3s} {"d":>2s} {"reps":>4s}  {"ln tau (ln of mean rate)":>26s} {"jackknife":>9s}  {"mean of ln tau":>14s} {"sd(1 rep)":>9s}  {"brute of the basin runs":>26s}  {"anc":>5s} {"stg":>4s} {"cpu s":>7s} {"lane-gens":>10s}')
    for key in sorted(G, key=lambda k: (k[1], k[2], k[0])):
        g = G[key]
        if not g['rates']: continue
        s = summarize(g)
        br = f'{math.log(g["E"] / g["n0"]):8.4f} +- {1 / math.sqrt(g["n0"]):.4f} ({g["n0"]})' if g['n0'] > 0 else f'none (E {g["E"]:.2e})'
        print(f'{key[0]:28s} {key[1]:2d} {g["A"]:3d} {key[2]:2d} {s["n"]:4d}  {s["lnt"]:12.4f} +- {s["err"]:.4f}      {s["jerr"]:9.4f}  {s["meanln"]:14.4f} {s["sdln"]:9.4f}  {br:>26s}  {sum(g["anc"]) / len(g["anc"]):5.0f} {sum(g["stages"]) / len(g["stages"]):4.1f} {g["sec"]:7.0f} {g["lg"]:10.3g}'
              + (f'  MISMATCH {g["mism"]}' if g['mism'] else '') + (f'  zero-rate reps {s["zeros"]}' if s['zeros'] else ''))
