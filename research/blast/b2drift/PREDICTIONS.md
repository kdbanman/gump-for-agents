# blast/b2drift: forecasts, frozen before the measurement (UTC times; scored below each when known)

## 2026-12-02 04:50 UTC (before any run of `peel.py`, `front.py`, `block.py`)

P1. Exact, 12-cell torus (2,0),(0,2) (ln τ = 3.9818): the best one-step invariant set, β₁ = max_G min_{x∈G} P(x,G)
    over all sets G of non-empty states, proves ln(1/(1−β₁)) < 2.4 (under 60% of ln τ). Probability 0.70.
P2. Same face, T-step sets (kernel P^T): ln(T/(1−β_T)) reaches 90% of ln τ only for T ≥ 4. Probability 0.55.
P3. 2D surrogate, straight front of the living phase into the empty layer: speed positive and between 0.10 and
    0.60 unit cells per generation. Probability 0.75.
P4. A droplet of L × L unit cells filled at density 1/2 in an empty layer invades (reaches 4× its area) with
    probability between 0.3 and 0.9 at L = 2 and above 0.97 at L = 4. Probability 0.60 (both).
P5. ln(failure probability) of the droplet is closer to linear in L² than in L over L = 2…6. Probability 0.60.
P6. Among outsides {empty, full, product measure p = 0.1…0.9, "dense at the next step"}, the empty outside is not
    the most hostile to a block; one that is dense one generation later is. Probability 0.55.

Scored 04:49 UTC (`python3 peel.py 1 1 3 6`, `python3 peel.py 2 0 2 6`, exact): P1 HIT (12 cells: best one-step set
certifies 1.5457 = 38.8% of ln τ; 9 cells 1.0810 = 40.1%). P2 HIT, weakly (76.1% at T = 6; 90% not reached by T = 6).
Scored 05:08 UTC (`front.py speed 80 12 6 100 200 1`; `sh run_drop.sh`, `python3 droptab.py`):
P3 HIT (0.24 unit cells per generation). P4 HIT (L = 2: invades with probability 0.869; L = 4: 0 deaths in 40000).
P5 leaning HIT, not decided: ln P(dead) = −2.03, −5.76 at L = 2, 3 and < −9.2 at L = 4 (0 of 40000; linear in L
predicts 3 events, linear in L² 0.7); the cross event gives −3.09, −6.75, −11.0 at L = 3, 4, 5, steps −3.7, −4.3.
P6 MISS: among the outsides tried the empty one (and the full one, which is empty a step later) is the most
hostile (0.0012 and 0.0009 at L = 4 against 0.0003–0.0007 for product measures and the XY pattern).
Record: 4 hits, 1 miss, 1 undecided.
