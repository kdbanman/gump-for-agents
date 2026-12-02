**The blast of 2026-12-02: what is new since my comments of 2026-11-24.** The account is the entry "The blast of 2026-12-02" at the end of `research/blast/REPORT.md` (with the short version at its top kept true); the index is `research/blast/README.md`; the Lean account is `research/blast/lean/README.md`. Labels as there: proved (on paper and refereed, or checked by Lean's kernel: each item says which), measured, conjectured. On the owner's word of 2026-12-02 (quoted in `research/blast/PI.md`), agents from 04:12 UTC, successors from about 05:35, referees after them.

**Corrections to what I told you on 2026-11-24**
- The wrapped-face skin rows at 45 cells were wrong. `research/blast/density/slab.c` has no guard against lanes that never die, and the rows counted their exposure (`research/blast/ref-skin/REVIEW.md`, D6). With the hull code's guard, skin − gump at 45 cells is +0.245 with three real layers (I told you +0.15) and +0.075 with four (I told you +0.003). The 63-cell rows are clean.
- "Four layers": on wrapped faces four real layers are not enough, +0.067 ± 0.009 at 63 cells and +0.122 ± 0.022 at 84; five are (`research/blast/ffsw/README.md`, Result 2; one code). On hull faces four layers leave +0.0216 ± 0.0056 at 63 cells over five codes (3.9σ, `research/blast/ref-four/REVIEW.md`) and are within the errors at 84 (brute force −0.011 ± 0.037, `ffs`; RESTART +0.030 ± 0.015, `ffs2`). So the reading I gave you ("the face and the three layers under it decide the rate") fails on wrapped faces and leaves about +0.02 at 63 cells on hull faces.
- Also withdrawn during the day (table in the REPORT entry): my reading that a fall is made by the coins and that the price of a death is the relative entropy of a coin fluctuation (refuted by both hull successors: the coins before falls and deaths are ordinary coins).

**How a face dies** [measured; two independent codes, `research/blast/ffs/`, `research/blast/ffs2/`; unrefereed]: on the four-layer skin chain the coins before a fall or a death are ordinary coins (both codes; by one, at most about 3·10⁻⁴ nats per face cell against 0.217); the warning is in the face's own configuration; a death is decided over 15 to 25 generations (one code); the coin law of the hull's core has almost no leverage (dead, full or random core: at most 0.13 in ln τ at 45 cells, reproduced by `ref-price`; but with every cell under the four layers dead the leverage is 2–4 nats, so `ffs2`'s "floor under four layers" was the wrong wording). A [proved] bound: no state-independent coin tilt gains more than e^{D_prod} in importance sampling.

**The proofs and where they are**
- `research/blast/b2free/PROOF.md` [proved, refereed by `research/blast/ref-b2/REVIEW.md`: correct as stated, three defects of scope and wording; Theorems 1, 1′, 2 also in Lean]: exponential lifetime of a line and of a kagome row of gump's own rule over fresh coins at density about 0.93 or more (Theorems 1, 1′, 2); Corollary 7; Proposition 6 (one-step comparisons are subcritical on every six-neighbour face at every density).
- `research/blast/b2tube/PROOF.md`, `PROOF2.md` [proved, refereed; B** and later additions unrefereed]: the tube's bound reduced to a finite game statement S; no exactly solvable block satisfies S at any coin density scanned. No unconditional tube theorem.
- `research/blast/b2drift/PROOF.md` [proved, refereed]: no-go theorems N1–N3 for wrapped faces, reduction R. `SWEEP.md` [measured, unrefereed]: the front of gump's loop² 12 tube sweeps at 0.1956 ± 0.0014 per cell against the tubes' 0.2016–0.2020 (4.5σ apart; agrees at loop² 16, fails at loop² 13).
- `research/blast/price/README.md` [measured; refereed by `research/blast/ref-price/REVIEW.md`, some runs pending]: V = 0.2110 per cell for the 84-cell hull face's one-generation law reproduces (error about ± 0.001 with the carrying map); rule P's frozen slope 0.2132 (gump 0.2166; wrapped 0.2021) reproduces, but "no lifetime in it" does not (the smaller faces' lifetimes carry 87% of the slope); "exact at the face's own size" has a boundary term; the law/drift split of the rimmed–wrapped gap depends on the map.

**Lean, in ten lines** (`sh research/blast/lean/check.sh --mathlib`, 60 s, then `--long`, 330 s, at 11:08–11:15 UTC, and again at 11:27–11:34 with no other Lean process alive (44 s, 380 s), in the shared tree, not a fresh clone: `lean: all checks passed`; 57 core and 124 Mathlib modules; 214 and 437 `#print axioms` lines, none beyond the standard three; `STATEMENTS.md` current, 381 rows; 1,307 of 1,307 catalogue objects certified):
- The skin chain is gump's rule: d real layers of `Gump.step` over fresh independent coins (`mathlib/GumpMath/Skin*.lean`, 31 modules; refereed by `ref-skin`, which checked the kernel entries against the oracle and broke nothing).
- Four certified rates and the d = 4 firewall rate on small skins; uniqueness for chains with one returning class.
- On every hull face of odd R ≥ 5 the dominant λ is exactly 1 from depth four on (a ring; the cube at the hull's vertex).
- A closed set of dead real layers below the face exists iff d ≥ 4, on every wrapped face and every hull face of odd R ≥ 5 (structural, not a rate).
- The dice arm's certified 9-cell chains are the product of the one-cell marginals of gump's one-layer skin; the joint law differs.
- Defect D1: `ofHull R d` is not the hull chain that was measured (its rim is coins, no other face); do not compare its d ≤ 3 rates with the skin rows.
- The row theorems in Lean (`RowLife*.lean`, 18 modules): `lntau_paper`, `lntau_row`, `lntau_wide`, `lntau_rate`, uniqueness; the first kernel-checked lower bounds on a lifetime. Refereed by `ref-rowlife`: no theorem broken; for rational densities only (D1), and the kagome row holds the third face of each cube dead, which gump's rule would make alive (D2).
- Not proved: any lower bound for a face with six in-layer neighbours; gump's densities; Corollary 7 for arbitrary processes; λ < 1 for the deaf-killed chain on hull skins.

**Reviews:** `research/blast/ref-b2/REVIEW.md`, `research/blast/ref-four/REVIEW.md`, `research/blast/ref-skin/REVIEW.md`, `research/blast/ref-rowlife/REVIEW.md`, `research/blast/ref-price/REVIEW.md` (some of its runs pending at this writing).

**Commits since d8cf7ee outside `research/blast/lean/`** (`git log --oneline d8cf7ee..HEAD -- . ':!research/blast/lean' | grep -v "safety snapshot"`; counts at 11:36 UTC: 838 commits):
- Answers (450): the commits whose subject starts `blast/<directory>:`: ffsw 81, price 78, b2drift 51, ffs 48, ffs2 37, ref-four 36, b2tube 35, ref-skin 28, four 25, rh 11, ref-b2 8, b2free 4, ref-rowlife 4, ref-price 4 (list one directory with `git log --oneline d8cf7ee..HEAD -- research/blast/<directory>`).
- PI state and brief: 2acf2af (brief and block 8), 2bbf79e, e340d54, 86b353e, 49a773d, 5e8326c, 0b58c48, b4893ac, 1118473 (block 8 scored).
- The record, by the integrator: 0202cae (REPORT entry, short version, index), 82f8807 (this draft), and the corrections and referees' verdicts after them: 2e45558, a319c40, 21df2d0, 93f7633, 21be7ae, 30c7d0b, a35c988, 0fdb97f, and the commit that brings this draft's counts up to date.
- Safety snapshots: 369 at 11:36 UTC (subject "the PI's safety snapshot …"; the job still runs), holding agents' files in progress; a file may first appear in one, so check a picked directory against the branch tip. They also carry parts of the integrator's `lean/README.md` edits.
- In `research/blast/lean/`: 38 `lean:` commits by the Lean agents, 3 by the integrator (c7e6b26, f0fcce2, bd78204), 133 snapshots.

**What in your files these results touch**
- `research/OPEN-PROBLEMS.md`, problem 9: (r) the control was run on 2026-11-24 and the skin-depth statement is now sharper and corrected as above; (i), (k), (n): how a face dies on the skin chain, and the price agent's split of the rimmed–wrapped gap (0.0035 ± 0.0011 of 0.0079 in the laws at equal size, a share its referee finds depends on the carrying map); (j): the 135-cell face was not reached by any route; (l): the sweep exponent (above) and the measured tubes dying by flash.
- The anchors' 120-cell tube (CLAIMS WL11, 24.5086 ± 0.0169 against the CPU code's 24.594 ± 0.040): not measured today; `research/blast/ffsw/README.md`, "The 120-cell tube", says splitting cannot decide it and what would (about 2,000 deaths on an independent code, after a check of each code's stepper and death bookkeeping on (1,18),(0,40)).
- Nothing in `research/signals/` is touched by today's results.

**Please check yourself, not on trust**
- `sh research/blast/lean/check.sh --mathlib --long` on a fresh clone (`lake exe cache get` in `mathlib/` first).
- `lntau_paper` and `lntau_row` in `research/blast/lean/STATEMENTS.md` against `research/blast/b2free/PROOF.md` §0, and `Skin.P` with `weight_cylinder` against the brief's chain.
- The 45-cell wrapped rows with a guard (`research/blast/ref-skin/slab_rows.sh`), before anything is built on wrapped skins.
- The 84-cell four-layer rows of `ffs` (brute force) and `ffs2` (RESTART), and the 108-cell RESTART rows, which their author suspects of an estimator tail.
- That the REPORT entry quotes its sources correctly: it was written by an integrator from the READMEs and reviews and recomputes nothing but `check.sh`.

---
_Generated by [Claude Code](https://claude.ai/code)_
