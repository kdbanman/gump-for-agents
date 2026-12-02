#!/usr/bin/env python3
"""The coins under real death paths, from `ffsw H K D cpath SEED GENS L BIASES NDEATH STATES`.

    python3 research/blast/ffsw/cpath.py STATES B_L,B_L+1

Each stored state holds the real layers 0..L-1 and the coin layers L, L+1 drawn with it (the coins the next step
reads). Aligned on the boom (largest face population at k = 1..30), j = generations before it: the mean over deaths
of z = (density of a layer - its bias or living mean) / its standard deviation over the paths' states k >= 20, for
the coin layers and the real layers. For the coins, sum over j of mean(z)^2 / 2 is the information (nats) that the
coin densities carry about the death: a uniform tilt of the coin bias can raise the death rate by a factor of about
e^(that sum) at most [a Gaussian heuristic, not a theorem].
"""
import sys
import numpy as np
f = open(sys.argv[1], 'rb'); A, L, nbits, nw, KB, nd = np.frombuffer(f.read(24), np.int32)
bias = [float(x) for x in sys.argv[2].split(',')]
cfg = np.frombuffer(f.read(), np.uint64).reshape(nd, KB, nw)
bits = np.unpackbits(cfg.view(np.uint8), axis=-1, bitorder='little')[..., :nbits]
nl = nbits // A; pops = bits.reshape(nd, KB, nl, A).sum(-1).astype(float)          # [death, k, layer]
kb = pops[:, 1:31, 0].argmax(1) + 1
ref = pops[:, 20:, :].reshape(-1, nl); mu, sd = ref.mean(0), ref.std(0)
for c in range(L, nl):
    p = bias[c - L]; print(f'coin layer {c}: bias {p:.5f}, density over k >= 20 {mu[c] / A:.5f}; sd of its population {sd[c]:.3f} (binomial {np.sqrt(A * p * (1 - p)):.3f})')
print(f'A = {A}, L = {L}, {nd} deaths; mean z (standard error {1 / np.sqrt(nd):.3f}) by j = generations before the boom')
print('   j  ' + '  '.join(f'layer{c}' + ('(coin)' if c >= L else '      ') for c in range(nl)))
info = 0.0
for j in range(8, -3, -1):
    rows = [(d, kb[d] + j) for d in range(nd) if 0 <= kb[d] + j < KB]
    z = np.array([(pops[d, k] - mu) / sd for d, k in rows]).mean(0)
    if j >= 0: info += (z[L:] ** 2).sum() / 2
    print(f' {j:+3d}  ' + '  '.join(f'{v:+11.3f}' for v in z))
print(f'information in the coin densities, j = 0 .. 8: sum of mean(z)^2/2 = {info:.3f} nats (pure noise would give about {(nl - L) * 9 / (2 * nd):.3f})')
