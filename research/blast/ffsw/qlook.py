#!/usr/bin/env python3
"""The bound of Result 6 for the predecessor's look-ahead coordinate, as a check against its measured gain.

    python3 research/blast/ffsw/qlook.py H K D TXT STATES B_L,B_L+1 LK LAMA LAM0 [SEEDS]

U(X) = smallest face population met by ONE clone of X (fresh coins) over LK generations (-1 once dead); a crossing is
U <= LAM0 after a visit to U >= LAMA (the `ffslook` estimator's rule). For every death path of `ffsw … qpath` the last
such crossing is found, with a fresh clone for every state, and G = 1/E_d[q] is printed (mean and spread over SEEDS
independent sets of clones).
"""
import ctypes, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(HERE, '..', '..', 'scratch', 'blast', 'ffsw')
H, K, D = map(int, sys.argv[1:4]); txt, stf = sys.argv[4], sys.argv[5]; bias = [float(x) for x in sys.argv[6].split(',')]
LK, LA, L0 = int(sys.argv[7]), int(sys.argv[8]), int(sys.argv[9]); NS = int(sys.argv[10]) if len(sys.argv) > 10 else 8
lib = ctypes.CDLL(os.path.join(S, 'libffsw.so')); lib.seed_all.argtypes = [ctypes.c_ulonglong]
n = lib.geom(H, K, D); A = lib.v_A()
f = open(stf, 'rb'); A2, L, nbits, nw, KB, nd = np.frombuffer(f.read(24), np.int32)
cfg = np.frombuffer(f.read(), np.uint64).reshape(nd, KB, nw)
bits = np.unpackbits(cfg.view(np.uint8), axis=-1, bitorder='little')[..., :nbits]
q = np.full((nd, KB), np.nan)
for line in open(txt):
    if line.startswith('Q '):
        _, d, k, died, run = line.split(); q[int(d), int(k)] = max(int(died), 0.5) / int(run)
lib.v_chain(int(L), int(round(bias[0] * 4096)), int(round(bias[1] * 4096)))
keys = [(d, k) for d in range(nd) for k in range(1, KB)]; buf = np.zeros(n, np.uint8); pops = (ctypes.c_int * 512)()
Gs = []
for s in range(NS):
    lib.seed_all(1000 + s); U = np.full((nd, KB), np.nan)
    for s0 in range(0, len(keys), 512):
        blk = keys[s0:s0 + 512]; lib.v_clear()
        for j, (d, k) in enumerate(blk):
            buf[:] = 0; buf[:nbits] = bits[d, k]; lib.v_set(j, buf.ctypes.data_as(ctypes.c_void_p))
        lib.coins(); um = np.full(len(blk), 10 ** 6)
        for t in range(LK):
            lib.step(); lib.coins(); lib.v_pops(0, pops); um = np.minimum(um, np.array(pops[:len(blk)]))
        for j, (d, k) in enumerate(blk):
            U[d, k] = um[j] if bits[d, k, :A].any() else -1
    qs = []
    for i in range(nd):
        armed = False; last = None
        for k in range(KB - 1, 0, -1):
            if U[i, k] >= LA: armed = True
            elif armed and U[i, k] <= L0: last = k; armed = False
        if last is not None: qs.append(q[i, last])
    Gs.append((1 / np.mean(qs), len(qs)))
G = np.array([g for g, _ in Gs])
print(f'({H},{K}),(0,{D}) look-ahead LK = {LK}, arm U >= {LA}, cross U <= {L0}: paths with a crossing {np.mean([m for _, m in Gs]):.0f} of {nd}; G = 1/E_d[q] = {G.mean():.2f} (spread over {NS} clone sets {G.std():.2f})')
