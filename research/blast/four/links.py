#!/usr/bin/env python3
"""Tables from the link diagnostics of ec.c (rows run with NZD_XC=1 and/or NZD_JT=1).

    python3 research/blast/four/links.py FILE [FILE2 ...]

JT lines: for a link class "k<-k'" (reader c at depth k, read cell q at depth k' in the core), delta = the change in
c's chance to be alive next generation if q were replaced by an independent coin of its own density, and its parts
(birth: c dead with 3 other live neighbours; survival: c alive with 2; crowd: 5 others, a live q kills), over all
counted hull-generations ("all") and over those with the watched face at <= 15 cells ("low").
XC lines: lagged correlations along a link; "c leads g" = corr(c(t - g), q(t)).
With two files: the ratio of the second file's delta to the first's, per class.
"""
import sys
def read(f):
    jt, xc, lagd = {}, {}, {}
    for l in open(f):
        t = l.split()
        if l.startswith('JT '):
            d = dict(pairs=int(t[6]), n=float(t[8]), dc=float(t[10]), dq=float(t[12]), delta=float(t[14]), birth=float(t[16]), surv=float(t[18]), crowd=float(t[20]))
            if t[4] == '0': jt[(t[1], t[2])] = d
            lagd.setdefault((t[1], t[2]), {})[int(t[4])] = d['delta']
        if l.startswith('XC '):
            i = t.index('c'); j = t.index('|')
            lead = [float(x.split(':')[1]) for x in t[i + 2:j]]; lag = [float(x.split(':')[1]) for x in t[j + 3:]]
            xc[t[1]] = dict(pairs=int(t[3]), dc=float(t[5]), dq=float(t[6]), lead=lead, lag=lag)
    return jt, xc, lagd
files = sys.argv[1:]
data = [read(f) for f in files]
for f, (jt, xc, lagd) in zip(files, data):
    print(f)
    if jt:
        print(f'  {"link":7s} {"reads":>5s} {"dens c":>7s} {"dens q":>7s} | {"delta":>9s} {"birth":>9s} {"survival":>9s} {"crowd":>9s} | {"delta, face <= 15":>18s} {"birth":>9s} {"survival":>9s} {"crowd":>9s} {"dens c":>7s} {"dens q":>7s}')
        for (cls, z), d in jt.items():
            if z != 'all': continue
            lo = jt.get((cls, 'low'))
            print(f'  {cls:7s} {d["pairs"]:5d} {d["dc"]:7.4f} {d["dq"]:7.4f} | {d["delta"]:+9.5f} {d["birth"]:+9.5f} {d["surv"]:+9.5f} {d["crowd"]:+9.5f} | ' +
                  (f'{lo["delta"]:+18.5f} {lo["birth"]:+9.5f} {lo["surv"]:+9.5f} {lo["crowd"]:+9.5f} {lo["dc"]:7.4f} {lo["dq"]:7.4f}' if lo else ''))
    if lagd:
        print('  delta with q as it was g generations ago, as a share of delta at g = 0 (all; face <= 15):')
        for (cls, z), d in lagd.items():
            if z == 'all' and d.get(0):
                lo = lagd.get((cls, 'low'), {})
                print(f'  {cls:7s} ' + ' '.join(f'{g}:{d[g] / d[0]:+.3f}' for g in sorted(d) if g) + '   ; ' + (' '.join(f'{g}:{lo[g] / lo[0]:+.3f}' for g in sorted(lo) if g) if lo.get(0) else ''))
    if xc:
        print(f'  {"link":6s} {"pairs":>5s} {"dens c":>7s} {"dens q":>7s} | corr(c(t-g), q(t)) g = 0..5' + ' ' * 22 + '| corr(q(t-g), c(t)) g = 1..5')
        for cls, d in xc.items():
            print(f'  {cls:6s} {d["pairs"]:5d} {d["dc"]:7.4f} {d["dq"]:7.4f} | ' + ' '.join(f'{x:+.4f}' for x in d['lead'][:6]) + ' | ' + ' '.join(f'{x:+.4f}' for x in d['lag'][1:6]))
if len(data) == 2 and data[0][0] and data[1][0]:
    print('ratio of delta (second file / first), all and face <= 15:')
    for key, d in data[0][0].items():
        if key[1] == 'all' and key in data[1][0] and d['delta']:
            lo0, lo1 = data[0][0].get((key[0], 'low')), data[1][0].get((key[0], 'low'))
            print(f'  {key[0]:7s} {data[1][0][key]["delta"] / d["delta"]:7.3f}' + (f' {lo1["delta"] / lo0["delta"]:7.3f}' if lo0 and lo1 and lo0['delta'] else ''))
