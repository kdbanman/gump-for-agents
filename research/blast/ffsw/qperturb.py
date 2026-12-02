#!/usr/bin/env python3
"""How much the hidden layers carry: the committor of death-path states when real cells are perturbed at the clone.

    python3 research/blast/ffsw/qperturb.py H K D TXT STATES B_L,B_L+1 B_4 [R]

For each death of `ffsw … qpath` (TXT, STATES; chain L = 5) and j = generations before its boom (j = 0 … 4), the state
is cloned R times (default 2048) on fresh coins, as in qpath, but with real cells changed at the moment of cloning:
  'redraw4'  : layer 4 (the deepest real layer) replaced by independent coins of bias B_4 (one generation of the
               four-layer chain at the branch point);
  'flip1'    : one cell of layer 4, chosen at random per clone, flipped;
and q' = share of clones whose face is empty within k + 20 generations (the window of qpath). Printed per j: the
measured q (qpath), the mean of q' for each perturbation, and the ratio of means (what a splitting that perturbed real
cells at every branch would multiply its estimate by, per branching at that stage).
"""
import ctypes, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(HERE, '..', '..', 'scratch', 'blast', 'ffsw')
H, K, D = map(int, sys.argv[1:4]); txt, stf = sys.argv[4], sys.argv[5]
bias = [float(x) for x in sys.argv[6].split(',')]; b4 = float(sys.argv[7]); R = int(sys.argv[8]) if len(sys.argv) > 8 else 2048
lib = ctypes.CDLL(os.path.join(S, 'libffsw.so')); lib.seed_all.argtypes = [ctypes.c_ulonglong]
n = lib.geom(H, K, D); A = lib.v_A()
f = open(stf, 'rb'); A2, L, nbits, nw, KB, nd = np.frombuffer(f.read(24), np.int32); assert A2 == A and L == 5
cfg = np.frombuffer(f.read(), np.uint64).reshape(nd, KB, nw)
bits = np.unpackbits(cfg.view(np.uint8), axis=-1, bitorder='little')[..., :nbits]
q = {}
for line in open(txt):
    if line.startswith('Q '):
        _, d, k, died, run = line.split(); q[int(d), int(k)] = (int(died), int(run))
lib.v_chain(5, int(round(bias[0] * 4096)), int(round(bias[1] * 4096))); lib.seed_all(77)
rng = np.random.default_rng(78); buf = np.zeros(n, np.uint8); msk = np.zeros(512, np.uint8)
pop = bits[..., :A].sum(-1); kb = pop[:, 1:31].argmax(1) + 1


def run(state, k, mode):
    died = 0
    for b0 in range(0, R, 512):
        lib.v_clear()
        for lane in range(512):
            buf[:] = 0; buf[:nbits] = state
            if mode == 'redraw4': buf[4 * A:5 * A] = rng.random(A) < b4
            elif mode == 'flip1': c = 4 * A + rng.integers(A); buf[c] ^= 1
            lib.v_set(lane, buf.ctypes.data_as(ctypes.c_void_p))
        lib.coins(); dm = np.zeros(512, bool)
        for t in range(k + 20):
            lib.step(); lib.coins(); lib.v_lt(0, 1, msk.ctypes.data_as(ctypes.c_void_p)); dm |= msk.astype(bool)
        died += int(dm.sum())
    return died / R


print(f'({H},{K}),(0,{D}) A = {A}: {nd} deaths, {R} clones per state and perturbation; layer-4 coin bias {b4}')
print('  j   states   mean q (qpath)   mean q redraw4   ratio   mean q flip1   ratio')
for j in range(0, 5):
    rows = [(d, kb[d] + j) for d in range(nd) if (d, kb[d] + j) in q and kb[d] + j >= 3]
    qa = np.array([q[x][0] / q[x][1] for x in rows])
    qr = np.array([run(bits[d, k], k, 'redraw4') for d, k in rows]); qf = np.array([run(bits[d, k], k, 'flip1') for d, k in rows])
    print(f' {j:2d}   {len(rows):5d}     {qa.mean():.5f}         {qr.mean():.5f}       {qr.mean() / qa.mean():6.3f}    {qf.mean():.5f}      {qf.mean() / qa.mean():6.3f}', flush=True)
