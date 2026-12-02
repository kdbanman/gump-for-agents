#!/usr/bin/env python3
"""The committor along real death paths, from `ffsw H K D qpath ... OUTFILE > TXT`.

    python3 research/blast/ffsw/qpath.py TXT [STATES]

q_d(k) = share of clones of the state k generations before death d (fresh coins) whose face is empty within k + WIN
generations. With STATES (the OUTFILE) the face population of each death path is read too, and the table is also
given relative to the largest population of the last 30 generations (the boom).
Prints: (1) per k: deaths with q measured, mean q, quantiles of ln q (a state with no dead clone counts as
ln(0.5/run)), the share of deaths with q >= 0.9, 0.1 < q < 0.9, q <= 0.1; (2) per death: the commitment time
k* = largest k with q >= 1/2, the number of generations with 0.1 < q < 0.9, and the largest one-generation rise of
ln q along the path (from k+1 to k), its k and its share of the whole rise from the deepest k to k = 1;
(3) the same rise relative to the boom.
"""
import sys
import numpy as np
txt = sys.argv[1]
rows = []
for line in open(txt):
    if line.startswith('QPATH'):
        head = line.split(); A = int(head[2]); L = int(head[4])
    elif line.startswith('Q '):
        _, d, k, died, run = line.split(); rows.append((int(d), int(k), int(died), int(run)))
rows = np.array(rows)
nd = rows[:, 0].max() + 1
# keep only complete deaths
cnt = np.bincount(rows[:, 0], minlength=nd); KB = rows[:, 1].max() + 1; full = np.where(cnt == KB - 1)[0]
q = np.full((nd, KB), np.nan); died = np.zeros((nd, KB), int); run = np.zeros((nd, KB), int)
for d, k, dd, r in rows:
    q[d, k] = dd / r; died[d, k] = dd; run[d, k] = r
q, died, run = q[full], died[full], run[full]; nd = len(full)
lq = np.log(np.where(died > 0, q, 0.5 / np.maximum(run, 1)))
print(f'{txt}: A = {A}, L = {L}, {nd} complete death paths, k = 1 .. {KB - 1}')
print('  k   mean_q   ln q quantiles (10 25 50 75 90)            share q>=0.9  0.1<q<0.9  q<=0.1   no clone died')
for k in range(1, KB):
    x = q[:, k]; l = lq[:, k]
    print(f' {k:2d}  {x.mean():.4f}   ' + ' '.join(f'{v:7.2f}' for v in np.percentile(l, [10, 25, 50, 75, 90]))
          + f'      {np.mean(x >= 0.9):.3f}     {np.mean((x > 0.1) & (x < 0.9)):.3f}    {np.mean(x <= 0.1):.3f}    {np.mean(died[:, k] == 0):.3f}')
mid = ((q[:, 1:] > 0.1) & (q[:, 1:] < 0.9)).sum(1)
kstar = np.array([max([k for k in range(1, KB) if q[d, k] >= 0.5] or [0]) for d in range(nd)])
rise = lq[:, 1:-1] - lq[:, 2:]                       # rise of ln q from k+1 to k, k = 1 .. KB-2
jmax = rise.max(1); kj = rise.argmax(1) + 1; tot = lq[:, 1] - lq[:, KB - 1]
qs = lambda v: ' '.join(f'{x:.2f}' for x in np.percentile(v, [10, 25, 50, 75, 90]))
print(f'per death (quantiles 10 25 50 75 90): commitment time k* (largest k with q >= 1/2): {qs(kstar)}')
print(f'   generations with 0.1 < q < 0.9: {qs(mid)}; mean {mid.mean():.2f}')
print(f'   largest one-generation rise of ln q: {qs(jmax)}; at k = {qs(kj)}; whole rise k = {KB - 1} -> 1: {qs(tot)}; largest / whole: {qs(jmax / np.maximum(tot, 1e-9))}')
print('   mean rise of ln q per generation, by k (from k+1 to k): ' + ' '.join(f'{k}:{rise[:, k - 1].mean():.2f}' for k in range(1, KB - 1)))
if len(sys.argv) > 2:
    f = open(sys.argv[2], 'rb'); hd = np.frombuffer(f.read(24), np.int32); A2, L2, nbits, nw, KB2, nd2 = hd
    cfg = np.frombuffer(f.read(), np.uint64).reshape(nd2, KB2, nw)[full]
    bits = np.unpackbits(cfg.view(np.uint8), axis=-1, bitorder='little')[..., :nbits]
    pop = bits[..., :A].sum(-1)                          # face population, [death, k]
    W = 30; seg = pop[:, 1:W + 1]; kb = seg.argmax(1) + 1
    print(f'boom = largest face population at k = 1 .. {W}: quantiles of its k: {qs(kb)}; of its size: {qs(seg.max(1))} (A = {A})')
    print('relative to the boom (j = k - k_boom; j < 0: after the boom): deaths, median ln q, share q >= 0.5, mean rise of ln q into this generation')
    for j in range(-8, 16):
        sel = [(d, kb[d] + j) for d in range(nd) if 1 <= kb[d] + j < KB]
        if len(sel) < 10: continue
        v = np.array([lq[d, k] for d, k in sel]); h = np.array([q[d, k] >= 0.5 for d, k in sel])
        r = np.array([lq[d, k] - lq[d, k + 1] for d, k in sel if k + 1 < KB])
        print(f'  {j:+3d}  {len(sel):4d}  {np.median(v):7.2f}  {h.mean():.3f}  {r.mean():6.2f}')
    print('largest one-generation rise, relative to the boom (k_jump - k_boom): ' + qs(kj - kb))
