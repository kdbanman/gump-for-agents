#!/usr/bin/env python3
"""Order-of-magnitude estimate of when nucleate-and-sweep beats the flash on loop^2 12 tubes, from measured parts only.

    python3 crossover.py ../../scratch/blast/b2drift/s2/plain12_1*.txt

Sweep route of a ring of l units (6 cells a unit): a band of 3 units is cut somewhere (rate per position and generation
= rho(18 cells) / 3 generations, its life before its fronts close it; -ln rho(18) extrapolated from ffsw's static band
table: -ln rho(30) = 9.670, marginal 0.236 at 24-30 cells, assumed 0.245 at 18-24); its edges are fresh (FRESH lines:
factor ~0.5); the band's width then grows from 3 to l units with the measured two-front curve psi2 (PSI2 lines, pooled;
continued beyond the last level with >= 20 events at the slope of the last 4 levels). l positions. So
    ln tau_sweep(l) = -ln l + [-ln rho(18) + ln 3] + ln 2 - ln psi2(l - 3).
Flash: the measured lifetimes (54-132 cells) continued at 0.2018 per cell. Prints both and the sweep's share.
Every assumption here is labelled in SWEEP.md section 7.6; the result is uncertain by e^(+-2) in the rate.
"""
import sys
import numpy as np

P2 = None
for fn in sys.argv[1:]:
    for line in open(fn):
        if line.startswith('PSI2 '):
            v = np.array([int(x) for x in line.split(':')[1].split()])
            P2 = v if P2 is None else P2 + v
n = P2[0]; c = P2[2:]
lp = np.log(np.maximum(c, 1e-9) / n)                      # lp[x-1] = ln psi2(x)
good = [x for x in range(1, len(c) + 1) if c[x - 1] >= 20]
xl = good[-1]
sl = (lp[xl - 5] - lp[xl - 1]) / 4
def lnpsi2(x):
    return lp[x - 1] if x <= xl else lp[xl - 1] - sl * (x - xl)
lnrho18 = -(9.670 - 6 * 0.236 - 6 * 0.245)
lifet = {54: 11.1935, 60: 12.4219, 66: 13.6459, 72: 14.8755, 78: 16.0932, 84: 17.3190, 96: 19.7446, 108: 22.1599,
         120: 24.5086, 126: 25.7572, 132: 26.9057}
print('two-front curve: ln psi2(1..%d) = %s; continued at %.3f per unit (%.4f per cell); -ln rho(18 cells) = %.2f'
      % (xl, ' '.join('%.2f' % lp[x - 1] for x in range(1, xl + 1)), sl, sl / 6, -lnrho18))
for A in (84, 108, 132, 162, 198, 240, 300, 360, 420):
    l = A // 6
    sweep = -np.log(l) - lnrho18 + np.log(3) + np.log(2) - lnpsi2(l - 3)
    flash = lifet[A] if A in lifet else lifet[132] + 0.2018 * (A - 132)
    print('A = %3d cells: ln tau_sweep %.2f   ln tau_flash %.2f%s   sweep share of the rate %.3f'
          % (A, sweep, flash, ' (measured)' if A in lifet else ' (continued at 0.2018)', 1 / (1 + np.exp(sweep - flash))))
