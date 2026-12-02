#!/usr/bin/env python3
"""The 84-cell hull (R = 13), d real layers under every face, eight faces counted: every row of both programs, pooled.

  python3 research/audit/blastskin84/pool.py

nzd  = the other session's chain (research/blast/density/nzd.c): rows.txt (the subagent's) and rows_lead.txt (the lead's).
sk   = the outside reviewer's chain (research/audit/blastskin/sk.c): research/audit/blastskin/rows.txt, and
       rows_sk_lead.txt (the lead's gump rows on new seeds) when it exists.
Two more programs have measured gump alone at this size (quoted from REVIEW-blast-skin.md, section 1):
nb.c 18.137 +- 0.009 and the lead's fd.c 18.141 +- 0.005.
ln tau = ln(8 * exposure / deaths), error 1/sqrt(deaths); pooling a row over runs adds exposures and deaths; pooling
programs is by inverse variance.  Written by the lead, 2026-12-02.
"""
import math, os, collections
H = os.path.dirname(os.path.abspath(__file__))
TAGS = ['gump_R13', 'B13_d4', 'B13_d5', 'B13_d6']

def nzd(*files):
    D = collections.defaultdict(lambda: [0.0, 0, 0])
    for f in files:
        if not os.path.exists(f): continue
        for l in open(f):
            t = l.split()
            if 'BRUTE' not in t or t[0] not in TAGS: continue
            D[t[0]][0] += float(t[t.index('exposure') + 1]); D[t[0]][1] += int(t[t.index('deaths_any') + 1]); D[t[0]][2] += 1
    return D

def sk(*files):
    D = collections.defaultdict(lambda: [0.0, 0, 0])
    for f in files:
        if not os.path.exists(f): continue
        for l in open(f):
            if not l.startswith('ROW '): continue
            tag = l.split()[1]
            if tag not in TAGS: continue
            t = l.split('|')[2].split()
            i = t.index('d')
            D[tag][0] += float(t[t.index('exposure') + 1]); D[tag][1] += sum(int(x) for x in t[i + 1:i + 9]); D[tag][2] += 1
    return D

def lt(v): return (math.log(8 * v[0] / v[1]), v[1] ** -0.5, v[1])
def pool(vs):
    w = [1 / e ** 2 for _, e in vs]; m = sum(x * wi for (x, _), wi in zip(vs, w)) / sum(w)
    return m, sum(w) ** -0.5, sum((x - m) ** 2 * wi for (x, _), wi in zip(vs, w))
def pm(x, e, n=4): return f"{x:.{n}f} +- {e:.{n}f}"
def dl(a, b): return f"{a[0] - b[0]:+.4f} +- {math.hypot(a[1], b[1]):.4f} ({(a[0] - b[0]) / math.hypot(a[1], b[1]):+.1f})"

N = {k: lt(v) for k, v in nzd(H + '/rows.txt', H + '/rows_lead.txt').items()}
Na = {k: lt(v) for k, v in nzd(H + '/rows.txt').items()}
Nl = {k: lt(v) for k, v in nzd(H + '/rows_lead.txt').items()}
S0 = {k: lt(v) for k, v in sk(H + '/../blastskin/rows.txt').items()}
S = {k: lt(v) for k, v in sk(H + '/../blastskin/rows.txt', H + '/rows_sk_lead.txt').items()}
Sl = {k: lt(v) for k, v in sk(H + '/rows_sk_lead.txt').items()}
print("row        nzd: subagent           nzd: lead               nzd: all                sk: review              sk: with the lead's rows")
for k in TAGS:
    f = lambda d: f"{pm(*d[k][:2])} ({d[k][2]:6d})" if k in d else ' ' * 26
    print(f"{k:9s}  {f(Na)}  {f(Nl)}  {f(N)}  {f(S0)}  {f(S) if k in Sl else ''}")
ctl = [('sk', S['gump_R13'][:2]), ('nb.c', (18.137, 0.009)), ('fd.c', (18.141, 0.005)), ('nzd', N['gump_R13'][:2])]
g = pool([v for _, v in ctl])
print("\ngump at 84 cells, four programs: " + '; '.join(f"{n} {pm(*v)}" for n, v in ctl))
print(f"  pooled {pm(g[0], g[1])}, chi2 {g[2]:.1f} on {len(ctl) - 1};  nzd - sk {dl(N['gump_R13'], S['gump_R13'])}")
print("\nexcess over gump, ln tau(d) - ln tau(gump); in brackets the number of errors")
print("d   sk, own control               nzd, own control              both programs pooled, all controls pooled     nzd - sk, the row")
both = {}
for k in TAGS[1:]:
    p = pool([S[k][:2], N[k][:2]]); both[k] = p
    print(f"{k[-1]}   {dl(S[k], S['gump_R13']):28s}  {dl(N[k], N['gump_R13']):28s}  {pm(p[0], p[1])}: {dl(p, g):28s}  {dl(N[k], S[k])}")
n56 = pool([N['B13_d5'][:2], N['B13_d6'][:2]]); s56 = pool([S['B13_d5'][:2], S['B13_d6'][:2]]); b56 = pool([n56[:2], s56[:2]])
print(f"5+6 {dl(s56, S['gump_R13']):28s}  {dl(n56, N['gump_R13']):28s}  {pm(b56[0], b56[1])}: {dl(b56, g):28s}  {dl(n56, s56)}")
c = sum(((N[k][0] - S[k][0]) / math.hypot(N[k][1], S[k][1])) ** 2 for k in TAGS)
print(f"\nthe two programs against each other over the four rows: chi2 {c:.1f} on 4")
own = (s56[0] - S['gump_R13'][0], math.hypot(s56[1], S['gump_R13'][1])), (n56[0] - N['gump_R13'][0], math.hypot(n56[1], N['gump_R13'][1]))
print(f"the excess at d = 5 and 6 by each program's own control: sk {pm(*own[0])}, nzd {pm(*own[1])}; their difference {dl(own[0], own[1])}")
