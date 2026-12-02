# ref-b2: referee of b2free, b2tube, b2drift (2026-12-02)

The report is `REVIEW.md`: a verdict per result, the defects ranked with the command that shows each, what was
checked and what was not. Verdicts in one line each:

- b2free Theorems 1, 1′, 2, Corollary 7, Proposition 6: correct as stated for the closed-form chains; the line of
  L = 4 cells is not realised in the oracle's torus (repair named); the "threshold 0.66–0.70" is [conjectured];
  the certificate reaches ε < (√2 − 1)/2.
- b2tube Theorems B, R (and B*, R* of `PROOF2.md`), Lemma A, Lemma P, Proposition L, Lemma M: correct as stated;
  S is unproved and out of reach of exact computation.
- b2drift Lemma C, N1, N2, N3: correct as stated; Theorem R correct given the quoted planar fact.

Scripts (all written from `reference/oracle.py` and the proofs' definitions, not from the authors' code):

- `geom.py` — the line and the kagome row from `oracle.offsets`; closed form vs `oracle.step` (exhaustive /
  sampled, negative controls); realisability in the cubic torus and in one-period quotients.
- `gen.py` — b2free's genealogy of gaps (Lemmas 2–3): every admissible dry-set sequence (`enum`), random long
  rings (`rand`), Lemma 3's right-hand side by an independent recursion.
- `exact.py` — exact kernels (floats; Fractions for small L) of the line, row, percolation and pair-percolation
  chains: P_full(T = t) against the bounds, quasi-stationary ln τ against Theorems 1 and 2.
- `cert.py` — Lemma 4 certificates and constants in exact rationals; `cert.py range`: the certificate's exact range.
- `lemma4.py` — Lemma 4 checked by summing abstract-tree weights directly.
- `prop6.py` — Proposition 6.
- `vB.py` — b2tube's Theorem B (minimal histories, exhaustive; exact chain) and Theorem B* (`bstar`).
- `tubegame.py` — the tube (1,1) from `oracle.offsets`; the 12-cell adversarial game (Proposition L; `nec`).
- `lemmaP.py` — b2drift's Lemma P, deterministic part (exhaustive; random and adversarial at s_1 = 8n).
- `facecheck.py` — b2drift §2's small-face table (ln τ, best return-set certificates by peeling).

Outputs in `data/`.
