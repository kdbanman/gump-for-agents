# Forecasts (frozen before the measurement)

2026-12-02 11:27 UTC. "Freed row": the row of 2N cells plus the third face T_k = (2k, −2k, 1) of each cube as real
cells (gump's rule, n may exceed 5), the same 5N fresh coins, everything else dead; ρ1 = ρ2 = 0.965.

1. The freed vessel is itself closed (no further cell outside it has ≥ 4 vessel neighbours): p = 0.5.
2. ln τ(freed, 2N = 8) < 0.5 · ln τ(Theorem 2's row, 2N = 8) = 0.5 · 63.0: p = 0.6.
3. ln τ(freed) still increases with N over 2N = 4, 6, 8 (strictly, each step): p = 0.7.

## Scored 2026-12-02 11:41 UTC (`python3 freed.py check N`, `freed_check.out`; `python3 freed.py tau ρ ρ 4`, `freed_tau.out`)

1. Right: the freed vessel is closed (every non-vessel neighbour of a real cell has at most 2 vessel neighbours), N = 2, 3, 4.
2. Right: 5.085 < 0.5 × 52.512 (the forecast quoted 63.0 for the walled row at 2N = 8; that is the value at ρ = 0.98;
   the walled row at 0.965 is 52.51; the outcome is the same under either).
3. Right: 2.725 < 4.323 < 5.085.
