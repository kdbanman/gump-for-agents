#!/usr/bin/env python3
"""ref-four: is the d = 4 chain's excess "four layers by a near-cancellation" or a small number that grows with the face?

  python3 research/blast/ref-four/scale.py [A4_45 ERR]      (default: theirs, +0.0046 ± 0.0028)

Counts (exact, fit.py's hull graph): core cells of layer 4 (n4) and those among them at the tip of a face cell's
two-generation cone (tips) for the hull faces of 45 and 63 cells; a 63-cell wrapped face has 63 of each.
Measured excess of the d = 4 chain (BRIEF-2026-12-02 item 1 and the brief of this review): 45-cell hull (argument),
63-cell hull (four codes, pooled here by inverse variance), 63-cell wrapped face.
Prints the excess per core cell and per tip cell, the inverse-variance mean of each rate and its χ², and the
agent's own forecast (+0.0005 per core cell of layer 4) at each vessel.
"""
import math, sys

a45 = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (0.0046, 0.0028)
codes63 = [(0.016, 0.012), (0.013, 0.018), (0.026, 0.012), (0.026, 0.020)]
if len(sys.argv) > 4:   # a fifth 63-cell value (mine: A4R11_s43005 against the anchor 13.633)
    codes63.append((float(sys.argv[3]), float(sys.argv[4])))
w = [1 / e ** 2 for _, e in codes63]
a63 = (sum(v * wi for (v, _), wi in zip(codes63, w)) / sum(w), 1 / math.sqrt(sum(w)))
wr63 = (0.067, 0.009)
vessels = [("hull 45", a45, 9, 3), ("hull 63", a63, 18, 9), ("wrapped 63", wr63, 63, 63)]
print(f"63-cell hull, {len(codes63)} codes pooled: {a63[0]:+.4f} ± {a63[1]:.4f}")
for name, idx in (("per core cell of layer 4", 2), ("per tip cell", 3)):
    rates = [(v[0] / x[idx], v[1] / x[idx]) for x in vessels for v in [x[1]]]
    ww = [1 / e ** 2 for _, e in rates]
    m = sum(r * wi for (r, _), wi in zip(rates, ww)) / sum(ww)
    chi2 = sum(((r - m) / e) ** 2 for r, e in rates)
    print(f"{name:26s}: " + "; ".join(f"{x[0]} {r:.5f} ± {e:.5f}" for x, (r, e) in zip(vessels, rates)) +
          f"; mean {m:.5f}, χ² {chi2:.1f} on 2; predicted then: " + ", ".join(f"{x[0]} {m * x[idx]:+.4f}" for x in vessels))
print("the agent's forecast, +0.0005 per core cell of layer 4: " +
      "; ".join(f"{x[0]} {0.0005 * x[2]:+.4f} against {x[1][0]:+.4f} ± {x[1][1]:.4f} ({(x[1][0] - 0.0005 * x[2]) / x[1][1]:+.1f} σ)" for x in vessels))
