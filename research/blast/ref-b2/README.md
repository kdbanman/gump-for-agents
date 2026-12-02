# ref-b2: referee of b2free, b2tube, b2drift (2026-12-02)

The report is `REVIEW.md` (verdict per result, defects ranked with the command that shows each, what was checked,
what was not). Scripts, all written from `reference/oracle.py` and the proofs' definitions:

- `geom.py` — the line and the kagome row rebuilt from `oracle.offsets`; closed form vs `oracle.step`
  (exhaustive / sampled, negative controls); realisability in the cubic torus and in one-period quotients.
- `gen.py` — exhaustive check of b2free's genealogy of gaps (Lemmas 2–3): every admissible dry-set sequence,
  encoding, decoding, counts against Lemma 3's right-hand side (independent recursion).
- `exact.py` — exact kernels (floats; Fractions for small L) of the line, row, percolation and pair-percolation
  chains: P_full(T = t) against the bounds, quasi-stationary ln τ against Theorems 1 and 2.
- `cert.py` — Lemma 4 certificates and the constants, exact rationals.
- `prop6.py` — Proposition 6: the α constants on a density grid; ζ ⊂ X and its decay by simulation.

Outputs in `data/`.
