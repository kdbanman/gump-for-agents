# research/blast/price: where the hull face's constant comes from (agent `price`, 2026-12-02)

INTERIM (06:11 UTC; 30 and 45 cells only; 63, 84, 108 cells and wrapped faces are running). Labels **[proved]**,
**[measured]**, **[conjectured]**. Forecasts and scores: `PREDICTIONS.md`.

## The formula under test

A face's population p_t (live cells of the face) is followed alone. K_A(p'|p) = the law of the next population given
the present one, in the running hull (`pk.c`: gump itself, all 8 faces, histograms of 4 consecutive populations).
- **[measured, 45 cells]** One generation is a Gaussian step: skewness of p' given p within ±0.12 for every p, the
  share below −3 s.d. 0.9–2.2 × 10⁻³ (Gaussian 1.35 × 10⁻³); the population before explains 1–10% of the variance.
- **[measured, 30 and 45 cells]** The chain "p' given p is Gaussian with mean A·m(p/A), variance A·v(p/A)" has ln τ
  6.725 and 9.886 against 6.636 and 9.801 for the measured kernel (`fw.py gauss 9 45`): two functions of the density
  x = p/A carry the lifetime to +0.09.
- **Price.** For fixed m, v that chain has ln τ = V·A + C with a constant slope (0.1828–0.1846 from 45 to 165 cells
  for the 45-cell functions; V = 0.1848), V = min over x_0 = x*, x_1, …, x_n = 0 of Σ (x_{i+1} − m(x_i))²/(2 v(x_i))
  ≈ ∫_0^{x*} θ(x) dx, **θ(x) = 2 (m(x) − x)/v(x)** = the Cramér–Lundberg root of the one-generation increment of
  the population at density x (x* = fixed point of m). On a thin face θ = λ = 2(g − 1)/w, g and w the mean and
  variance of next-generation cells per live cell (45 cells: g = 1.19, w = 0.72, λ = 0.52).
- **[measured, 45 cells]** The kill is that ruin problem: h(p) = P(0 before the living mean | p) of the measured kernel
  falls by 0.55, 0.53, 0.49, 0.44 per cell at p = 5, 7, 9, 11 against θ(p) = 0.56, 0.55, 0.52, 0.49, and the chain's
  q(k) is within 0.95–1.18 of the measured q(k) for every k (`fw.py ruin 9`).
- **[measured]** m and v are NOT the same functions at 30 and 45 cells (plateau of θ 0.454 against 0.529; the
  30-cell kernel scaled to 45 cells gives 8.64 against 9.80).

Reproduce: `sh research/blast/price/run_hull.sh` (20 min), then `python3 research/blast/price/fw.py tab|theta|quasi|gauss|ruin …`.
