#!/usr/bin/env python3
"""Features of the states on real death paths, against their measured committor; a fitted score for a ladder.

    python3 research/blast/ffsw/qfeat.py H K D TXT STATES [B_L,B_L+1]

Reads `ffsw H K D qpath …` output (TXT) and its states (STATES). For every state X (k >= 1) it computes, with the
validated stepper (libffsw.so, built by validate.py), deterministic functions of X: populations of the real layers
0..4 now, of layers 0..2 one generation ahead, of the face two generations ahead (exact for L = 5: coins reach the face
after three generations), and the cluster score PHI (README: `ffsphi`) of the face one and two generations ahead.
Then: least squares of ln q on these features (states with k >= 3; a state with no dead clone counts as ln(0.5/run)),
the residual scatter overall and by band of the fitted score, and the coefficients (printed as a C initialiser).
"""
import ctypes, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(HERE, '..', '..', 'scratch', 'blast', 'ffsw')
H, K, D = map(int, sys.argv[1:4]); txt, stf = sys.argv[4], sys.argv[5]
bias = [float(x) for x in (sys.argv[6] if len(sys.argv) > 6 else '0.40564,0.43454').split(',')]
lib = ctypes.CDLL(os.path.join(S, 'libffsw.so')); lib.seed_all.argtypes = [ctypes.c_ulonglong]
n = lib.geom(H, K, D); A = lib.v_A()
f = open(stf, 'rb'); A2, L, nbits, nw, KB, nd = np.frombuffer(f.read(24), np.int32); assert A2 == A and L == 5
cfg = np.frombuffer(f.read(), np.uint64).reshape(nd, KB, nw)
bits = np.unpackbits(cfg.view(np.uint8), axis=-1, bitorder='little')[..., :nbits]
q = {}
for line in open(txt):
    if line.startswith('Q '):
        _, d, k, died, run = line.split(); q[int(d), int(k)] = (int(died), int(run))
lib.v_chain(5, int(round(bias[0] * 4096)), int(round(bias[1] * 4096))); lib.seed_all(1)
inl = [[lib.v_nb(c, t) for t in range(12) if lib.v_nb(c, t) < A] for c in range(A)]
fsc = [0, 0.105, 0.456, 1.29, 2.0, 2.55, 3.1, 4.0, 4.6, 5.3, 5.9, 6.5, 7.0]


def phi(face):
    seen = np.zeros(A, bool); tot = 0.0; big = 0
    for c in np.where(face)[0]:
        if seen[c]: continue
        st = [c]; seen[c] = True; sz = 0
        while st:
            x = st.pop(); sz += 1
            for y in inl[x]:
                if face[y] and not seen[y]: seen[y] = True; st.append(y)
        tot += fsc[sz] if sz <= 12 else 0.6 * sz; big = max(big, sz)
    return tot, big


keys = [(d, k) for d in range(nd) for k in range(1, KB) if (d, k) in q]
feat = np.zeros((len(keys), 13)); buf = np.zeros(n, np.uint8); pops = (ctypes.c_int * 512)()
for s0 in range(0, len(keys), 512):
    blk = keys[s0:s0 + 512]; lib.v_clear()
    for j, (d, k) in enumerate(blk):
        buf[:] = 0; buf[:nbits] = bits[d, k]; lib.v_set(j, buf.ctypes.data_as(ctypes.c_void_p))
    lib.coins()
    for y in range(5):
        lib.v_pops(y, pops); feat[s0:s0 + len(blk), y] = pops[:len(blk)]
    lib.step(); lib.coins()
    for y in range(3):
        lib.v_pops(y, pops); feat[s0:s0 + len(blk), 5 + y] = pops[:len(blk)]
    face1 = []
    for j in range(len(blk)):
        lib.v_get(j, buf.ctypes.data_as(ctypes.c_void_p)); face1.append(buf[:A].astype(bool).copy())
    lib.step(); lib.coins(); lib.v_pops(0, pops); feat[s0:s0 + len(blk), 8] = pops[:len(blk)]
    for j in range(len(blk)):
        lib.v_get(j, buf.ctypes.data_as(ctypes.c_void_p)); p2, b2 = phi(buf[:A].astype(bool)); p1, b1 = phi(face1[j])
        feat[s0 + j, 9:13] = (p1, b1, p2, b2)
names = ['n0', 'n1', 'n2', 'n3', 'n4', 'n0+', 'n1+', 'n2+', 'n0++', 'phi+', 'big+', 'phi++', 'big++']
died = np.array([q[x][0] for x in keys]); run = np.array([q[x][1] for x in keys]); kk = np.array([x[1] for x in keys])
lq = np.log(np.where(died > 0, died / run, 0.5 / run))
dd = np.array([x[0] for x in keys])
np.savez(os.path.join(S, f'qfeat_{H}_{K}_{D}.npz'), feat=feat, lq=lq, k=kk, d=dd, died=died, run=run, names=names, A=A)
sel = (kk >= 3) & (feat[:, 8] > 0)
X = feat[sel] / A; X = np.column_stack([np.ones(sel.sum()), X, X[:, :9] ** 2]); y = lq[sel]
coef, *_ = np.linalg.lstsq(X, y, rcond=None); fit = X @ coef; r = y - fit
print(f'({H},{K}),(0,{D}) A = {A}: {sel.sum()} states (k >= 3, face alive two generations ahead); ln q: sd {y.std():.3f}; residual sd {r.std():.3f}; R^2 {1 - r.var() / y.var():.3f}')
for lo, hi in [(-12, -8), (-8, -6), (-6, -4), (-4, -2), (-2, -1), (-1, 0.5)]:
    m = (fit >= lo) & (fit < hi)
    if m.sum(): print(f'  fitted ln q in [{lo}, {hi}): {m.sum():5d} states, mean measured ln q {y[m].mean():7.2f}, residual sd {r[m].std():.2f}')
print('features: 1, ' + ', '.join(names) + ', squares of the first nine (all populations / A)')
print('coef = {' + ', '.join(f'{c:.6g}' for c in coef) + '}')
for nm, col in zip(names, feat.T):
    print(f'  corr(ln q, {nm:6s}) = {np.corrcoef(col[sel], y)[0, 1]:+.3f}')
