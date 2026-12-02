#!/usr/bin/env python3
"""The "in step" reading against the rows: what gump's own joint law (NZD_JT on gump, no coins anywhere) says a
stale read should cost, and the cost of a coin read per unit of delta.

    python3 research/blast/four/theory.py [JTFILE = data/rows/jtgump_s4301.txt]

delta(c <- q), lag g: the change in the reader c's chance to be alive next generation if the neighbour q, taken as it
was g generations ago, were replaced by an independent coin of q's density (links.py prints the table).
share r_g = delta_g / delta_0: what a read that is g generations late keeps of the dependence, to first order.
1. Stale reads: predicted Delta(g) = Delta(coins) x (1 - r_g), per link, against the rows; for layers 0-2 reading the
   whole core of layers >= 3 the three links are weighted by their single-link coin rows (E13, E23, E24).
2. Cost of a coin read per read and per unit delta, link by link.
"""
import glob, math, os, re, sys
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
jtf = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'data', 'rows', 'jtgump_s4301.txt')
delta = defaultdict(dict); reads = {}
for l in open(jtf):
    if l.startswith('JT '):
        t = l.split()
        if t[2] == 'all': delta[t[1]][int(t[4])] = float(t[14]); reads[t[1]] = int(t[6])
rows = defaultdict(lambda: [0.0, 0])
for f in glob.glob(os.path.join(HERE, 'data', 'rows', '*.txt')):
    tag = re.match(r'(.*)_s\d+\.txt', os.path.basename(f)).group(1)
    b = [l for l in open(f) if l.startswith('BRUTE')][0].split()
    if b[2] != '9': continue
    rows[tag][0] += float(b[b.index('exposure') + 1]); rows[tag][1] += int(b[b.index('watched') + 1])
g0 = math.log(rows['gump'][0] / rows['gump'][1])
def D(tag):
    if tag not in rows: return None, None
    return math.log(rows[tag][0] / rows[tag][1]) - g0, math.sqrt(1 / rows[tag][1] + 1 / rows['gump'][1])
r = {k: {g: v[g] / v[0] for g in v if g} for k, v in delta.items()}
print('shares r_g = delta_g / delta_0 in gump:')
for k in ('1<-3', '2<-3', '2<-4', '0<-1', '0<-2', '1<-2', '3<-4', '3<-5'):
    if k in r: print(f'  {k}: delta_0 {delta[k][0]:+.5f}   ' + '  '.join(f'g={g}: {r[k][g]:+.3f}' for g in sorted(r[k])))
print('\n1. stale reads: predicted = coin row x (1 - r_g)')
for link, coin in (('1<-3', 'E13'), ('2<-3', 'E23')):
    c, ce = D(coin)
    for g in (1, 2):
        m, me = D(f'{coin}del{g}')
        print(f'  {coin} read {g} generation(s) late: predicted {c * (1 - r[link][g]):+.4f} (coins {c:+.4f} +- {ce:.4f}); measured ' + (f'{m:+.4f} +- {me:.4f}' if m is not None else 'not run'))
w = {k: D(t)[0] for k, t in (('1<-3', 'E13'), ('2<-3', 'E23'), ('2<-4', 'E24'))}; tot = sum(w.values()); u3, u3e = D('U3')
print(f'  layers 0-2 reading the core of layers >= 3 (coins {u3:+.4f} +- {u3e:.4f}; link weights ' + ', '.join(f'{k} {v / tot:.2f}' for k, v in w.items()) + '):')
for g in (1, 2, 3, 4):
    rg = sum(w[k] / tot * r[k][g] for k in w); m, me = D(f'U3del{g}')
    print(f'    g = {g}: weighted r {rg:+.3f}, predicted {u3 * (1 - rg):+.4f}, measured {m:+.4f} +- {me:.4f}  (the row implies r = {1 - m / u3:+.3f})')
print('\n2. cost of a coin read, per read and per unit delta (rows with coins on one link class):')
for tag, link, n in (('E01', '0<-1', 6), ('E02', '0<-2', 3), ('E12', '1<-2', 6), ('E13', '1<-3', 9), ('E23', '2<-3', 18), ('E24', '2<-4', 9), ('E34', '3<-4', 18), ('D31', '3<-1', 9), ('D32', '3<-2', 18)):
    d, e = D(tag)
    if d is None or link not in delta: continue
    print(f'  {tag:4s} {link}: {n:2d} reads, Delta {d:+.4f} +- {e:.4f}, per read {d / n:+.5f}, delta {delta[link][0]:+.5f}, per read and unit delta {d / n / delta[link][0]:6.2f}')
