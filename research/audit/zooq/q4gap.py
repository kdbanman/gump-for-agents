#!/usr/bin/env python3
"""Q4 on a torus: a soup slab next to a vacuum slab across {111}.

    python3 research/audit/zooq/q4gap.py        # ~30 s

Cubic array torus H = 48 (oracle.step).  s = x + y + z changes by H under every wrap, so 'layer class' s mod H is
well defined; cells with s mod 48 in [0, 24) (12 layers) are a soup of density 0.4, cells with s mod 48 in [24, 48) (12
layers) are empty.  Reported: the number of live cells in the vacuum slab and its deepest live layer (in layers from
the nearer face) at generations 10, 20, 40.  Under gump the vacuum stays empty by T3 (at least 3 dead layers).
"""
import os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..', '..')
sys.path.insert(0, os.path.join(ROOT, 'reference'))
import oracle  # noqa: E402
from q4 import RULES  # noqa: E402

H = 48


def main():
    t0 = time.time(); m = oracle.masks(H); valid = m[0] | m[1] | m[2]
    s = np.indices((H, H, H)).sum(0) % H
    soup_zone = s < 24; gap = ~soup_zone
    depth = np.minimum((s - 23) // 2, (49 - s) // 2)     # layers counted from the nearer soup face (1 = first layer)
    for name, B in RULES:
        rng = np.random.default_rng(7)
        h = (valid & soup_zone & (rng.random((H, H, H)) < 0.4)).astype(np.int8)
        row = []
        for g in range(1, 41):
            h = oracle.step(h, m, birth=B, survive=(3, 4, 5))
            if g in (10, 20, 40):
                live = (h == 1) & gap
                row.append((g, int(live.sum()), int(depth[live].max()) if live.any() else 0))
        print(f'{name:18s} (gen, live cells in the 12-layer vacuum slab, deepest layer reached): {row}', flush=True)
    print(f'done in {time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
