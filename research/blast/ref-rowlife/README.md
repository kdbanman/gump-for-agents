# ref-rowlife: referee of the Lean RowLife modules (exponential lifetime of the line and the kagome row)

Referee report: `REVIEW.md` (verdict per group, defects D1–D3 ranked, remarks, checks, not checked).

## Results (2026-12-02)

- [proved, kernel; checked by reading every headline statement as elaborated] `lntau_paper`, `lntau_row` are Theorems
  1 and 2 of `b2free/PROOF.md` with their constants, for every quasi-stationary law of the ring killed at its death,
  τ = E_μ T; uniqueness is absolute; `lntau_rate`'s L₀ depends on η only. **Only for rational densities** (D1).
- [measured, exhaustive at small sizes] Lean's objects are the paper's: Lean's lists, neighbours and `next` tables equal
  `oracle.step` on the periodic configuration (`objects.out`, `lean_compare.out`: PASS); the array torus H = 2L fails
  at L = 2, 4 and for the row at N = 2 (ref-b2 F1), the quotient never.
- [proved by enumeration] The line's dead complement is invariant under gump's step (no non-vessel cell has more than
  2 vessel neighbours); **the row's is not**: the third face (2k, −2k, 1) of every cube has 4 vessel neighbours, and
  gump's rule would bear 5.58 of 6 of them per generation along the chain at ρ = 0.965 (N = 6, one seed, 2,000 steps)
  [measured] (D2). With those faces freed under gump's rule (a closed vessel of 3N cells), ln τ falls from 52.51 to
  5.09 at 2N = 8, ρ = 0.965 [measured, exact chain, `freed_tau.out`]: the wall carries most of Theorem 2's lifetime.
- [measured, L ≤ 12, 15 rational densities incl. q = 4/5 and 0.793 exactly] No inequality of any headline theorem is
  violated; all are loose (truth/bound ≤ 1.5·10⁻³ for the probability bounds; ln τ − lower bound ≥ 17.8).
- [proved, kernel] Hygiene: 879 RowLife constants, standard axioms only; names of `AxiomsRowLife.lean` and
  `statements_rowlife.json` resolve; the Skin modules RowLife uses are the ones `ref-skin` reviewed, unchanged.
- [proved, kernel, here] `line_step_periodic`, `row_step_periodic` (`RefRowPeriodic.lean`); non-vacuity at the
  thresholds (`RefRowInstances.lean`).

## Reproduce (from this directory; Lean from `research/blast/lean/mathlib` with `lake env lean <abs path>`)

    ./run_objects.sh                     # objects.out   (oracle vs closed form; a few minutes)
    ./run_vessel.sh                      # vessel.out    (what the vessel holds dead)
    python3 objects.py lean RefRowEval.out   # lean_compare.out (after RefRowEval.lean -> RefRowEval.out)
    python3 lifenum.py run 12            # lifenum_run12.out (about a minute); python3 summary.py
    python3 lifenum.py mp 3 0; python3 lifenum.py mp 4 11; python3 lifenum.py neg
    python3 freed.py check 4; for r in 0.965 0.98 0.995; do python3 freed.py tau $r $r 4; done  # freed_tau.out
    python3 closure.py; python3 names_check.py   # after RowAxiomSweep.lean (writes rowlife_names.txt)
    Lean: RefRowEval.lean, RefRowStatements.lean, RefRowPeriodic.lean, RefRowInstances.lean, RowAxiomSweep.lean

Forecasts: `PREDICTIONS.md` (three, on the freed row; all three right). The other measurements check proved
statements and definitions.

## Not checked

See `REVIEW.md`, "Not checked".
