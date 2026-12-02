#!/usr/bin/env python3
"""wake.py FRONTFILE WAKEFILE CPU: the face density of the 4 units behind the front (r-4..r-1 at that generation)
k generations before a one-generation retreat of >= 3 units, against all generations (t >= 20 after the cut);
also the share of those states with density >= 0.65 (a "boom") against the share over all generations.
FRONTFILE from `sw front`, WAKEFILE from the same run with SW_WAKE set."""
import sys
import numpy as np
ff, wf, cpu = sys.argv[1], sys.argv[2], int(sys.argv[3])
raw = np.fromfile(ff, np.uint8); hdr = raw[:64].view(np.int32); REC = int(hdr[10])
r = raw[64:].reshape(-1, REC + 1, 512).astype(np.int16)
d = np.fromfile(wf, np.uint8).reshape(-1, REC + 1, 512) / (4.0 * cpu)
r = r[:, 20:]; d = d[:, 20:]
big = np.zeros(r.shape, bool); big[:, 1:] = (r[:, 1:] - r[:, :-1]) <= -3
print(f"all generations: mean density {d.mean():.4f} (sd {d.std():.4f}), share >= 0.65: {(d >= 0.65).mean():.4f}; events: {int(big.sum())}")
for k in range(1, 16):
    ev = big[:, k:]
    x = d[:, :-k][ev]
    print(f"k = {k:2d}: mean {x.mean():.4f} +- {x.std() / np.sqrt(len(x)):.4f}   share >= 0.65: {(x >= 0.65).mean():.4f}   ({len(x)} events)")
