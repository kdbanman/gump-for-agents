#!/usr/bin/env python3
"""Coin plans for fd.c (the plan format of research/audit/blastskin/skgeom.py: n; T[n], T < 0 a real cell).

  python3 mkplan.py R DW DO BIAS OUT
      N = cells at depth >= DW under face 0 and >= DO under each of faces 1..7 (skgeom.region).
      BIAS: 'dens'  the mean of gump's per-cell density (research/audit/blastskin/dens/dens_R<R>.txt) over the cells of
                    N at the same depth under face 0 (the convention of research/blast: "column A"),
            'orbit' the same averaged over the cells with the same sorted tuple of eight depths,
            'dens+X' / 'dens-X' / 'orbit+X' ...: the same with X added to every bias,
            a number b in [0, 1]: every cell of N at bias b (T = round(65536 b); b = 0 never alive, b = 1 always).
  Prints one PLAN line.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'blastskin'))
import skgeom  # noqa: E402

R, DW, DO, bias, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5]
if not os.path.exists(os.path.join(skgeom.SCR, f'hull_{R}.bin')):
    skgeom.write_vessel(R)
if bias.startswith('dens') or bias.startswith('orbit'):
    key = 'depth' if bias.startswith('dens') else 'orbit'
    shift = float(bias[len('dens' if key == 'depth' else 'orbit'):] or 0)
    dens = skgeom.read_dens(os.path.join(HERE, '..', 'blastskin', 'dens', f'dens_R{R}.txt'))
    cells, dep, inN, T, rows = skgeom.plan(R, DW, DO, dens, key, shift)
    desc = ' '.join((f'{k}' if isinstance(k, int) else 'o' + ''.join(map(str, k))) + f':{m}:{b:.5f}' for k, m, b, t in rows)
else:
    cells, nb, dep = skgeom.get(R)
    inN = skgeom.region(dep, DW, DO)
    b = float(bias)
    t = int(round(b * 65536))
    T = -np.ones(len(cells), np.int32); T[inN] = t
    desc = f'*:{int(inN.sum())}:{t / 65536:.5f}'
skgeom.write_plan(out, T)
print(f'PLAN R {R} DW {DW} DO {DO} nN {int(inN.sum())} bias {bias} groups {desc}')
