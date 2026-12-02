#!/usr/bin/env python3
"""ref-skin: SkinMarg2.lean says the dice arm's surrogate on the hull face R = 3 (rho1 = 11/25 one layer down,
rho2 = 21/50 two layers down) is the product of the one-cell marginals of gump's one-layer skin `ofHull 3 1` with
those coin biases. Here: the marginals from oracle.step (each face cell under every pattern of its own <= 3 coins),
their product kernel, and its lifetime killed at the empty face, against the dice arm's certified
hull3_tau: ln tau in (2.4837157463, 2.4837157464).
  python3 research/blast/ref-skin/marg2_check.py"""
import os, sys
from fractions import Fraction
from decimal import Decimal, getcontext
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from skin_ref import hull_skin, HullStepper, orient, oracle, perron_hp, sccs  # noqa: E402
getcontext().prec = 50
real, coin = hull_skin(3, 1)
face = sorted(real[0]); c1 = sorted(coin[0]); c2 = sorted(coin[1]); C = c1 + c2
st = HullStepper(3, face, C)
r1, r2 = Fraction(11, 25), Fraction(21, 50)
bias = [r1] * len(c1) + [r2] * len(c2)
cidx = {p: j for j, p in enumerate(C)}
nbc = [[cidx[q] for q in (tuple(p[i] + o[i] for i in range(3)) for o in oracle.offsets(orient(p))) if q in cidx]
       for p in face]
A = len(face)
marg = []
for x in range(1 << A):
    row = []
    for i in range(A):
        tot = Fraction(0)
        k = len(nbc[i])
        for b in range(1 << k):
            w = sum(1 << nbc[i][t] for t in range(k) if (b >> t) & 1)
            pr = Fraction(1)
            for t in range(k):
                pr *= bias[nbc[i][t]] if (b >> t) & 1 else 1 - bias[nbc[i][t]]
            if (st.next(x, w) >> i) & 1:
                tot += pr
        row.append(tot)
    marg.append(row)
den = 1
for x in range(1 << A):
    for a in marg[x]:
        den = den * a.denominator // __import__('math').gcd(den, a.denominator)
P = []
for x in range(1 << A):
    row = {}
    for y in range(1 << A):
        v = Fraction(1)
        for i in range(A):
            v *= marg[x][i] if (y >> i) & 1 else 1 - marg[x][i]
        if v:
            row[y] = v
    P.append(row)
D = den ** A
Pi = [{y: int(v * D) for y, v in row.items()} for row in P]
assert all(v * D == int(v * D) for row in P for v in row.values())
living = list(range(1, 1 << A)); L = set(living)
succ = {x: [y for y in Pi[x] if y in L] for x in living}
cyc = [c for c in sccs(living, succ) if len(c) > 1 or c[0] in succ[c[0]]]
best = max(cyc, key=len)
lam, res, _ = perron_hp(Pi, D, sorted(best), iters=3)
lamD = Decimal(lam.numerator) / Decimal(lam.denominator)
print(f"hull 3, one real layer, coins 11/25 and 21/50: product of the skin's one-cell marginals, killed at the empty "
      f"face: lambda = {str(lamD)[:22]}, ln tau = {str(-(Decimal(1) - lamD).ln())[:14]} (dice arm's hull3_tau: "
      f"(2.4837157463, 2.4837157464)); residual {res:.1e}; cyclic classes {len(cyc)}, largest {len(best)}")
