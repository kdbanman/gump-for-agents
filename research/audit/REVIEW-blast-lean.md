# Review: the Lean proofs of the blast branch, read and not built

*2026-12-02. Reviewer: a subagent of the lead with no part in the work. Object: `research/blast/lean/` at commit
`2acf2af` of the other session's branch (read-only checkout `research/scratch/blast-wt3`): the core package `Gump/`
(57 modules, 11,695 lines, Lean core only) and `mathlib/GumpMath/` (75 modules, 13,284 lines, on Mathlib v4.36.0),
`README.md`, `STATEMENTS.md`, `check.sh` and the scripts beside them.*

**This is a reading audit. No Lean was installed, built or run here** (there is no `lean`, `lake` or `elan` on this
machine). Every sentence below of the form "the theorem says" is about the text of a signature; whether the proofs
are accepted by Lean's kernel rests on the other session's own builds (section 6). What was run here is Python:
the oracle's half of their tie, and the reviewer's own transliteration of the Lean definitions (section 2, section 9).

## Verdict

1. **The object is gump.** `Gump/Basic.lean` defines the face lattice, the twelve neighbours and B45/S345 as
   `docs/AUTOMATON.md` §1–2 and `reference/oracle.py` do (section 1).
2. **The headline statements say what the README's tables say**, with the corrections of scope in section 3. None
   has a hypothesis that cannot be met or that assumes its conclusion; none is made true by a definition; no "for
   every N" has a hidden bound. The corrections that matter for the record: T5 is in the Mathlib package, not in
   core Lean, and not for tori; the three meeting *fronts* are proved at one placement each; every number about a
   lifetime is about the dice surrogate `Face.P` at coin densities (0.44, 0.42) only; "unique quasi-stationary law"
   is unique among laws with λ > 0; `hull R` has cells only for odd R.
3. **The unzip law and the call law in Lean are the ledger's SG34 and SG38 statements** for the infinite store wire,
   as the ledger words them, and no more (section 4).
4. **The library sources contain no `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`,
   `extern`, `opaque`, `partial`, `@[csimp]`, custom syntax, or option that weakens checking** (section 5).
   `check.sh` as it stands cannot print success with a selected check failing, but without `--mathlib` and `--long`
   it prints the same last line having checked neither the Mathlib package nor the census nor the differential test.
5. **"1,307 of 1,307 certified"** means: for each row of `research/atlas/catalogue.jsonl` a Python script writes a
   Lean theorem that the row's cell list has exactly the row's period, Lean's kernel checks it, and the script
   counts the files that Lean accepted. The theorems are not in the library and nothing else about an object is
   certified (section 5).
6. On the reviewer's own reading of the definitions, run against the oracle's rule, every catalogue law tried holds
   at small sizes with its stated boundary (section 2). That is evidence that the statements are true of gump; it
   is not a check of any proof.

## 1. Is the object right?

| item | Lean (`Gump/Basic.lean`) | `docs/AUTOMATON.md`, `reference/oracle.py` | same |
|---|---|---|---|
| point, cell | `Pt` = ℤ³ (l.15); `Pt.isCell` (l.33): exactly one odd coordinate | §1 doubled coordinates; `masks` | yes |
| orientation | `Pt.axis` (l.39): the odd coordinate | the normal axis | yes on cells (on a non-cell the value is arbitrary and unused) |
| neighbours | `offsets` (l.43): 12 triples per axis; `nbrs p` = `p + offsets p.axis` | `offsets(axis)`: ±2e_b ± 2e_c and ±e_a ± e_b, ±e_a ± e_c | yes: the 36 triples parsed from the file equal `oracle.offsets` as sets, 12 distinct per axis (`rule_tie.py`) |
| rule | `rule` (l.64): alive → 3 ≤ n ≤ 5, dead → n = 4 or 5 | B45/S345 | yes |
| generation | `step c p = p.isCell && rule (c p) (count c p)` (l.68), synchronous; `run` | `oracle.step` | yes |

Differences that are not errors. A Lean configuration is any function ℤ³ → Bool on the **infinite lattice**; the
oracle is an H³ array with wrap-around. Points that are not cells may be "alive" in a Lean configuration; `step`
kills them and no cell ever reads one (`nbrs_isCell`, `Gump/Spec.lean:88`). The oracle's torus is a separate
theorem for even H (`Torus.lift_tstep`, `Gump/Torus.lean:45`: `tstep`, a transcription of `oracle.step`, equals
`step` on the periodic configuration; the transcription is right by reading). The odd-H legacy seam is not modelled.
`Gump/Spec.lean` restates the definitions in the oracle's terms as four theorems (`mem_offsets_iff` l.29,
`isCell_iff` l.58, `rule_iff` l.83, `offsets_nodup` l.54); they say what the table says.

## 2. The tie to `reference/oracle.py`: what it is, and which half was run

No theorem mentions `oracle.py`; Lean cannot. The tie has three parts.

- **A proof inside Lean** that the executable stepper is the rule the theorems are about: `stepFin_config`
  (`Gump/FiniteCorrect.lean:119`), `(stepFin live).config = step live.config` with no hypothesis.
- **Tests of the compiled stepper against the oracle** (the Lean compiler is trusted for these tests only, never
  for a theorem). `check.sh`: populations of the 2012 closed-cube logs, sides 8, 9, 10 (23, 71, 65 generations;
  side 11's 4,218 with `--long`), populations only; three soups, 60 generations each, state for state.
  `difftest.py`: all 3 × 2^13 states of a cell and its twelve neighbours for one generation; 238 soups (25 with
  `--quick`, which is what `check.sh --long` runs) to 60 generations; seven catalogue objects; the oracle's torus
  at seven even sizes (three with `--quick`) through the interpreted `TorusCheck.lean`; 15 mutants of the rule as
  negative controls. The local test is exhaustive over the inputs of the rule at one cell, so with translation
  invariance (built into both codes) it leaves no room for a different rule; it is still a test of compiled code.
- **A text check**: `difftest.py` parses the offsets out of `Basic.lean` and asserts they equal `oracle.offsets`.

So the tie is a test, on the numbers of states above, joined to the theorems by one proof. It is not a proof about
the Python.

Run here (Python only, one core):

| what | result |
|---|---|
| `oracle_states.py` for `check.sh`'s three soups (seeds 1–3, half-widths 5–7) | 61 generations each written; 167→353, 348→830, 455→994 cells |
| `difftest.py` imported (its text check and seed builders) | offsets assertion passes; local seed 159,744 live cells; 238/25 soups, 56/9 tori, 7 objects, 15 mutants |
| **in place of the Lean half**: the reviewer's transliteration of `Basic.lean` (`blastlean/leanlib.py`) against `oracle.step` (`rule_tie.py`) | 24,576 neighbourhood states, 0 mismatches at the centre; 10 soups, 310 generations state for state, 0 mismatches |
| the same transliteration on the three `oracle_states.py` files (what `gumpcheck states` does) | 180 generations, 0 mismatches |

Not run: `gumpcheck` (both modes), `TorusCheck.lean`, the mutant controls, anything that needs Lean.

**The statements on the oracle's rule** (`blastlean/laws_oracle.py`, under 15 s; objects rebuilt from the Lean definitions
as read, data lists parsed from the Lean files; infinite wires cut and compared only where the cut cannot have
reached). All pass:

| theorem | sizes tried | sharpness seen |
|---|---|---|
| `tape_run` | 12 random words, generations 2..12 | |
| `unzip_law_sharp` (and `stretch_stands`) | k = 1..8, n up to k + 7 | first n is k + 3 for every k; false at k + 2 |
| `line_orbit` | N = 2..10, s ≤ 2N + 8, p ≤ 12 | the iff holds at every (s, p); 33 + 5N cells |
| `lit_clock_small`, `lit_clock_exact`, `lit_first` | N = 1..14 | exact period 4N + 2 from max(N − 2, 0); for N ≥ 6 no earlier generation on the cycle |
| `call_law` (a), (b), `line_rest` | k = 1, 2, 3, 5, every generation to 2(k + 17) + 10 | (b) first holds at n = k + 17; rest first at n = 21 |
| `signal_run`, `train_step` | nine kinds, two places, n = 1..6 | |
| `meet_U_K0` | a = 1, 3, n = 0..3 | first t is 4 |
| `meet_UH`, `meet_EH`, `meet_EK` | n = 0, 1, 2, ten generations each | U–H: none of the four generations before t = 12 satisfies both clauses; E–H and E–K0: one and two of them do, so 22 and 12 are sufficient, not claimed minimal |
| `beam_period` | N = 1..14 | `beam N` equals the catalogue's Object(N) |
| `divider_period` | N = 8..12 | not from 2N − 4 |
| `reader_run`, `reader9_run` | ten random words each, generations 2..16 | |

`blastlean/object_tie.py`: the Lean cell lists are the catalogue's, as sets (`line-C.json` capA, gun, unit;
`clock-C.json` capL, capR, unit, ignition cell; `divider-C8.json` osc; `call9.json` run 0 `extra` = `Call.line`,
162 cells, `ops[3]` = `Call.callCells`, crossing unit 35; stators and sites = `Unzip.hexCells`).

## 3. Do the theorems say what the README says?

Signatures were read in the sources; `STATEMENTS.md` (217 rows) was used as an index after
`python3 statements.py --check` confirmed here that it is what the script copies from the sources at this commit.
The core package has no `variable` line at all, so every core signature is complete as printed. In the Mathlib
package section variables carry hypotheses in twelve files (`ChainKagome`, `ChainSharp`, `ChainTorus`, `DiceCert`,
`DiceHull`, `DiceHullAll`, `DiceSym`, `LinkHull`, `LinkNoCert`, `LinkUnique`, `LinkWrapped`, `LinkWrappedFull`); the
headline theorems below were each located against the `section` … `end` lines of their file, lie outside those
sections, and were read whole. A theorem of those files that is *not* in the table should be read with its section's
`variable` lines before it is quoted.

"Faithful" compares the Lean statement with the README's row (and with the abridged report given to the lead).

### Core Lean: gump itself

| claim | Lean name, file:line | faithful | issues |
|---|---|---|---|
| T1, layer histogram | `layer_histogram`, `Layers.lean:39` | yes | a statement about the offsets, each axis and diagonal |
| T2 and the hull | `confinement`, `Sealed.lean:93`; `hull`, `:140` | yes | any integer level C; "the hull only shrinks" is the theorem applied again from a later generation |
| T3, firewall | `firewall`, `Sealed.lean:101`; `firewall_separates`, `:177` | yes, with a correction | AUTOMATON's "applies to toroidal patterns too" is not a theorem; separation is stated for the side below the band |
| T4 | `slab_closed`, `Sealed.lean:111` | yes | that a layer is a kagome lattice is not a theorem |
| **T5** | `energy_identity`, `period_two_of_no_O1`, `hull_period_two_of_no_O1`, `budget`: `mathlib/GumpMath/Threshold.lean:220, 294, 366, 432` | **with a correction** | **in the Mathlib package, not core Lean.** The vessel is a finite set holding every live point of a run on the infinite lattice (a hull); **tori are not covered**; the uncapped rule and its period-2 theorem are not formalised; the bound is 26N; F = 2E. The README and `STATEMENTS.md` say all of this; a summary that lists "T1 to T6" under core Lean does not |
| T6, sealed sets | `Sealed.run_dead`, `Sealed.union` (`Sealed.lean:34, 40`); `no_finite_sealed`, `slab_not_sealed_of_finite`, `sealed_iff_run_dead` (`Thickness.lean:199, 271, 386`); `core_iff_not_bp`, `skeleton_mono` (`ThickCore.lean:91, 156`); `ThickSmall`, `ThickHex`, `ThickTorus` | yes, with corrections the README states | the torus clause is on the universal cover; the 36-cell set is existence only; hexagon rings are "closed kagome walks of six distinct cells" |
| the stepper is `step` | `stepFin_config`, `FiniteCorrect.lean:119` | yes | |
| the torus lift | `lift_tstep`, `lift_trun`, `Torus.lean:45, 71` | yes | even H > 0 only |
| light cone, superposition | `light_cone`, `Speed.lean:42`; `run_or_far`, `TapeSuper.lean:19` | yes | supports farther apart than 4n in max-norm run independently for n generations |
| eventual periodicity, no spaceships | `eventually_periodic`, `no_spaceship`, `Periodic.lean:161, 255` | yes | |
| the tape theorem | `tape_run`, `Tape.lean:165` | yes | every word ℤ → {B, C}; even generations only |
| the gun's line | `line_orbit`, `Line.lean:364` | yes | N ≥ 2: returns after p > 0 from s iff s ≥ 2N and 4 ∣ p |
| the clock, exact period 4N + 2 | `lit_clock_exact`, `ClockLitOdd.lean:235` | yes, with a note | that theorem is N ≥ 6; N = 1..5 is `lit_clock_small` (`Clock.lean:462`); `lit_clock` (`ClockLit.lean:558`) joins them. All three are stated on `run (lcfg (litList N))`, the catalogue's object, so they do not depend on how `clockOf` is defined |
| nine signals | `signal_run`, `TapeSignals.lean:317` | yes | that these are all the signals is not claimed |
| the unzip law | `unzip_law_sharp`, `UnzipProof.lean:407`; definitions `Unzip.lean:49–71` | yes | section 4 |
| the call law | `call_law`, `CallUnionLocal.lean:458`; definitions `Call.lean:23–48`; `line_rest`, `CallLine.lean:131` | yes | section 4 |
| both readers | `reader_run`, `ClockReader.lean:97`; `reader9_run`, `CallReader.lean:139` | yes | a cap and a half-infinite word; the finite cell is not covered |
| the beam | `beam_period`, `LineBeam.lean:234` | yes | N ≥ 1 |
| the divider | `divider_period`, `LineDivider.lean:376` | yes | **N ≥ 8 only**, as the README says |
| four meetings | `meet_U_K0`, `TapeMeet.lean:154`; `meet_UH`, `meet_EH`, `meet_EK`, `TapeMeetFronts.lean:72, 159, 236` | **with a correction** | U–K0 is for every odd place a and every distance 3 + 2n. **Each of the three fronts is proved at one placement** (U at unit 1, or E at unit 0; the partner at 5 + 2n or 4 + 2n), and its conclusion is a recursion, "four generations later the configuration is `front seam` of itself" (the part at and below the seam moved two units down, the part above two units up) together with the medium on six units round the seam; the edges are not described by a formula, only by kernel-checked base states. Other placements, same-direction pairs and K3 are not stated (the README says so) |

### Mathlib package: the dice surrogate `Face.P`, not gump

`Face.P` (`DiceDef.lean:93`) applies `Gump.rule` to each cell of one layer with its in-layer neighbours and, in
place of the cells beneath, private coins; neighbours above are dead. The README says in so many words that it is
not gump (total variation 0.33 from gump over shared coins in one step). No Lean docstring or name presents it as gump.

| claim | Lean name, file:line | faithful | issues |
|---|---|---|---|
| Perron–Frobenius on a finite killed chain | `exists_pos_eigenvector`, `left_eigen_unique`, `qsd_exists_unique`, `ChainPerron.lean:72, 210, 292` | with a correction | what is proved: an irreducible non-negative matrix has a positive right eigenvector with eigenvalue r ≥ 0, and two probability left eigenvectors coincide. That r is the spectral radius is not proved. `Irreducible` here is `Gump.Chain.Irreducible` (`ChainPerron.lean:32`, some power positive at every pair), not Mathlib's algebraic `Irreducible`; every use is inside the namespace or written `Chain.Irreducible` |
| a unique quasi-stationary law on every hull and wrapped face | `hull_full_every`, `LinkHullGen.lean:684`; `wrapped_full_all`, `LinkWrappedAll.lean:193` | **with corrections** | **unique among laws with λ > 0** (`IsQSD` is only μQ = λμ, which a point mass on a surely-dying state satisfies with λ = 0); **at (ρ1, ρ2) = (0.44, 0.42)** (`wrapped_theorems_all`, `:172`, has every 0 < ρ1, ρ2 < 1 without the numeric bound; the hull theorem is at the fixed densities); `hull R` needs `0 < A`, which holds for odd R only; a wrapped face is `torus H K D`, H, D > 0, neighbours counted with multiplicity on small tori |
| ln τ a sum of per-cell prices | the same two theorems; `tilt_identity`, `ChainTilt.lean:308` | yes, with a note | price_i is defined as ∫₀¹⟨ε_i⟩_s ds under the tilt by the *whole* energy, so the sum is linearity plus the identity ln τ = ∫₀¹⟨E⟩_s ds. It is exact; it is not a statement that a price is local |
| ln τ < 2.2165·A (hull), < 1.9228·A (wrapped) | `lntau_le_hull_all`, `DiceHullAll.lean:272`; `lntau_le_torus`, `DiceTorusReg.lean:307` | **with a correction** | **only at (0.44, 0.42)**: `ρ1`, `ρ2` in these signatures are the constants of `DiceDef.lean:174`. ln τ is −ln(1 − λ) for any `IsQSD` law; A is the number of cells |
| five 9-cell faces to ten digits | `hull3_tau` (`DiceHull3.lean:59`) and its four siblings; `hull3_full` … `patch13_full`, `LinkFaces.lean:20–112` | yes | at (0.44, 0.42); the two tori for λ > 0 |
| no lower bound ln τ ≥ c·A | | confirmed by reading | the only lower bounds found are ⟨E⟩₁ ≤ ln τ (`tilt_identity`) and τ ≥ 1/(1 − Q u u) (`tilt_identity_exists`, `ChainExist.lean:193`) |
| Theorem 3; the price per cell | `thm3a`–`thm3d`, `ChainSSM.lean:101`; `price_of_pointwise`, `ChainTiltLimit.lean:80`; `price_exists_of_sub`, `ChainPrice.lean:34` | conditional, as the README says | implications whose hypotheses are proved for no family of faces; the README records that its author thinks (SSM) false as stated; `price_exists_of_sub` is Fekete's lemma about a real sequence |

## 4. The unzip law and the call law against the ledger

**SG34** (`research/CLAIMS.md`): "removing one stator beside a stretch `d^k f` at an even generation dissolves it into
exactly k pulses two units apart and leaves the wire plain from generation 2k + 6, for every k".

Lean (`Unzip.lean:49–71`): `store k` is wire B with `d^k f` on the units 0..k, infinite both ways; `countRead k` is
`store k` without the stator (0,1,2) of unit −1; `UnzipLawSharp` is: for every k ≥ 1, for every n ≥ k + 3,
`run (countRead k) (2n) = tape (pulses k (2 − n))`, and at n = k + 2 the two differ. `pulses k lead` puts wire C on
the units lead, lead + 2, …, lead + 2k − 2 and wire B everywhere else.

- The same statement, made exact: which stator (the ledger says "one stator beside"), where the pulses are (the
  leading one at unit 2 − t/2), k ≥ 1, the infinite wire in empty space, even generations only.
- It adds the sharpness (not at 2k + 4), which the ledger row does not state and the review did.
- "At an even generation": Lean removes the stator from the standing store; `stretch_stands` (`Unzip.lean:187`)
  gives period 2 on the infinite wire, so every even generation is the same case.
- Not in Lean: the second store that catches the pulses, the seven other release laws, the negative result in the
  tube, the finite memory cell with its caps.
- The ledger's parenthesis "(chart gluing on the tape theorem; refereed …)" describes the Python proof. The Lean
  proof is said to be a different argument (an induction on time). If the build is confirmed, SG34's first sentence
  has two independent proofs.

**SG38**: "the call's whole effect on the store wire is one cell made live at one generation, and the call law is
proved for every k ≥ 1 on the infinite store wire for the line and seed place of `call9.json` (proof not refereed …)".

Lean (`Call.lean:23–48`): `callStart k` is the store wire with the stretch on the units 36..36 + k, the 162-cell
line of `call9.json` across unit 35, and the two cells of the CALL. `Lf t` is the run of the line and the CALL
alone. `V k t` is the run of the store wire alone in which the cell e1 = (1,2,0) of unit 35 is made live at
generation 29. `CallLaw`: for every k ≥ 1, (a) at every t, `run (callStart k) t` is the union of `V k t` and `Lf t`,
and the two are disjoint; (b) for every n ≥ k + 17, `V k (2n) = tape (pulses k (35 + 3 − (n − 14)))`.
`LineRest`: `Lf (2n)` is the line at rest for n ≥ 21.

- This is the ledger's sentence, in the scope the ledger gives it: that line, that seed place, the infinite store
  wire, every k ≥ 1. (a) is a statement about the true run of the whole object; the intervention is only in the
  definition of the comparison orbit V, which is how the review states the law.
- "Pass on unchanged … line as it was" is `line_rest`: the line is back at rest from generation 42.
- Not in Lean, and the README says so: the finite cell and its cap during a call, other seed places, "at no earlier
  generation", reuse, the catch by another store, chain, bus, the review's three corrections, the six-cell still life.
- The ledger's verification column says the proof was "read by nobody but its author". A confirmed build of
  `call_law` would replace that for parts (a) and (b) exactly. Until a build is confirmed outside the other
  session, the honest entry is "Lean statement read and faithful; proof not built here".

## 5. What the checking rests on

Searched: every `.lean` file under `research/blast/lean/` (both packages, `Check.lean`, `TorusCheck.lean`, the six
`Axioms*.lean`) and the lakefiles.

| searched for | found in the two packages | what for |
|---|---|---|
| `sorry`, `admit`, `stop` | none (the word occurs once, in a comment of `Axioms.lean`) | |
| `axiom` declarations | none | |
| `native_decide`, `Lean.ofReduceBool` | none (the name occurs once, in the same comment) | |
| `unsafe`, `implemented_by`, `extern`, `opaque`, `partial`, `@[csimp]` | none | they occur only in the referees' audit programs under `ref-*`, which walk the environment and plant a `sorry` and a `native_decide` as controls |
| `macro`, `elab`, `syntax`, `notation`, `macro_rules` | none | |
| `set_option` | `linter.unusedSectionVars false` (28), `linter.unusedSimpArgs false` (2), `maxRecDepth 100000` (25), `maxHeartbeats 4000000` / `1000000` (21) | linters and resource limits; nothing that touches the kernel |
| `decide +kernel` | 27 in core, 194 in the Mathlib package | the kernel evaluates a closed Boolean check (base runs on the bit-parallel steppers, certificates). No axiom is added; the trust is in the kernel and its built-in arithmetic on natural numbers |
| `instance` declarations | 13: eleven `Decidable`/`DecidablePred`, each `unfold …; infer_instance` (`CallUnion.lean:27, 34`; seven in `LinkHullGen.lean`), `Finset.decidableNonempty` (`ChainLemma0.lean:76`) or `Classical.decPred` (`ChainInst.lean:128`); `Add Pt` (`Basic.lean:21`); `Fintype Orient` (`ChainKagome.lean:36`) | ordinary |
| `attribute [instance]` | one (`ChainSSM.lean:45`, three structure fields) | ordinary |
| lakefile options | none; toolchain pinned `leanprover/lean4:v4.36.0`, Mathlib pinned by revision in the manifest | |

The axioms tables (`Axioms.lean` 75 lines, `AxiomsTape.lean` 139, `mathlib/Axioms*.lean` 12 + 98 + 46 + 84) name
every one of the 217 `STATEMENTS.md` theorems and every headline quoted to the lead. Ten theorem names in the
README's tables have no line of their own (`Sealed.step_dead`, `axis_odd`, `finite_closed_touches`,
`layer_no_sealed_le_five`, `live_near_seed`, `nbrs_not_symm_off_cells`, `not_sealed_of_finite`, `offsets_nodup`,
`offsets_sym`, `sealedIn_iff_step_dead`); with no `sorry` or axiom anywhere in the text this is cosmetic.

**`check.sh`: what makes it print `lean: all checks passed`.** In order: `statements.py --check`; `lake build` of
the root, every `Gump/*.lean` module and `gumpcheck`; no "declaration uses 'sorry'" in the build log and no
"sorry" or "native_decide" in the sources; every line printed by the `Axioms*.lean` files is one of the allowed
forms (a whitelist: a wrapped line, a warning or an extra axiom fails it) and at least one line is printed; the
2012 logs of sides 8, 9, 10 equal line for line; three soups, 60 generations each, with the count checked. With
`--long`: side 11, `difftest.sh --quick`, the census. With `--mathlib`: the same build, grep and whitelist for the
Mathlib package. Each step's exit status reaches the verdict (the three defects its referee found on 2026-11-24:
checks behind pipes, a start that failed on a fresh clone, and `gumpcheck states` passing an empty file, are
repaired in this version, by reading).

Could it print success without the build having checked everything it names?

- **Yes, by its flags**: run plain, it prints the same last line without having built the Mathlib package (every
  lifetime theorem, T5), run the census, the differential test or the side-11 log.
- `check.sh --long` runs the *quick* differential test (25 soups, three torus sizes); the README's 9,442
  generations and 238 soups are the full `difftest.sh`, a separate command.
- `lake build` re-checks only modules whose sources changed; a pass on a warm `.lake` rests on Lake's bookkeeping.
  The other session reports one run from an empty `.lake` (852 s) for an earlier state of the tree.
- Mathlib's own proofs come as compiled files from `lake exe cache get`; they are not rebuilt.
- The number of axioms lines is printed, not compared with an expected number; a shortened `Axioms*.lean` passes.
- Standalone `difftest.sh` builds `gumpcheck` behind a pipe (`lake build gumpcheck 2>&1 | tail -1`), so a failed
  build would leave an old binary to be tested; inside `check.sh` the build has already been checked.
- No independent checker (lean4checker or another kernel) is used anywhere.

**"Certified", for the 1,307 catalogue objects.** `census_check.py` reads `research/atlas/catalogue.jsonl` (1,307
rows; the file in the branch is identical to this repository's). For each row it writes, into a scratch directory
that git ignores, `def L_<id> : List Pt := [the row's cells]` and

    theorem cat_<id> : 0 < P ∧ run (lcfg L_<id>) P = lcfg L_<id> ∧ ∀ k, 0 < k → k < P → run (lcfg L_<id>) k ≠ lcfg L_<id> :=
      Gump.Bits.oscCert_spec L_<id> P (by decide +kernel)

with P the row's period, 100 to a file, and runs `lake env lean` on each file. The kernel evaluates the orbit on
the bit-parallel stepper in a 64³ box (`Bits.bstep_spec`, `Bits.lean:379`, proves that stepper equal to `step`
while the pattern stays in the box's core, and the certificate checks that it does). The Python script then counts
the objects whose file Lean accepted (exit status 0 and no "error" in the output), re-checks a failed file object
by object, and requires five wrong certificates (a non-minimal period, a period that does not return, a removed
cell) to be rejected.

So: the *property* is kernel-checked, the *tally* is Python's. The property is exactly "this cell list, alone on
the infinite lattice, returns to itself after P generations and after no fewer" (a still life for P = 1). Not
certified: anything else the catalogue says about an object, that two rows are different objects, that the
catalogue is complete. The theorems are not in the library, are not in any axioms table (the script prints the
axioms of the first and last theorem of each file and does not act on them; every theorem has the same one-line
proof), and exist only while the scratch directory does: the figure is re-derived by each `check.sh --long`.

## 6. What was not built

Nothing was compiled in this review. The following therefore rest on the other session's own environment (its
`check.sh --mathlib` and `--long`, and its referees' rebuilds and environment-wide axiom sweeps under
`research/blast/ref-*`), and should be marked **read, not built here**:

- every theorem of the core package: T1–T4, T6, the hull, the stepper's correctness, the torus lift, the light
  cone, superposition, periodicity, the symmetries; the tape theorem, the line, the clock, the nine signals, the
  unzip law, the call law, the readers, the beam, the divider, the meetings; every `decide +kernel` base run;
- every theorem of the Mathlib package: T5, the certificate lemmas, the chain theory with Perron–Frobenius, the
  dice bounds and intervals, the exits, the link theorems for `Face.P`;
- that no theorem uses an axiom beyond `propext`, `Classical.choice`, `Quot.sound` (here: only that the sources
  contain nothing that could introduce one);
- the census of 1,307 objects;
- the Lean half of the oracle tie: `gumpcheck cube` against the 2012 logs, `gumpcheck states`, `difftest.py`,
  `TorusCheck.lean`, the 15 mutant controls.

What this review adds to that: the definitions are gump's; the statements are faithful with the corrections above;
on an independent reading of the definitions the catalogue laws hold on the oracle's rule at the sizes of section 2.

## 7. Stale or inexact prose found (none changes a theorem)

- The README's "Last run" paragraph describes 2026-11-24 (52 core and 73 Mathlib modules, 187 and 221 axioms
  lines, 205 rows). The tree at `2acf2af` has 57 and 75 modules, 214 and 240 `#print axioms` lines, 217 rows. That
  the present tree passes is asserted by the commit message of `22928cf` and the session's report only.
- `Gump/Call.lean`'s header (l.3–5) and the `call_law_b` row of `STATEMENTS.md` say part (a) of the call law is
  not proved; `call_law_a` and `call_law` (`CallUnionLocal.lean:421, 458`) state it as proved.
- The `clockOf_period` row says that `clockY j` being a state of the lit clock is not proved; `lit_enters` and
  `lit_enters_at` state it.
- `check.sh`'s header says two minutes from nothing; the README says 852 s.
- The header comment of `Axioms.lean` names `Lean.ofReduceBool` as the trace of `native_decide`; the whitelist does
  not depend on the name.

## 8. Not checked

- Any proof. Whether a single file compiles. The counts of axioms lines as printed by Lean.
- The Mathlib-side statements beyond those in section 3's table: the exits (`flux_share`, `*_bust_flux`), Lemma R,
  the seam identity, the kagome and torus modules, the symmetry theorems were read in `STATEMENTS.md` only, not
  against their definitions. The certificates' data files were not opened.
- That `Face.P` is the Python surrogate of `research/blast/rigour/` (their `dice_tie.py` and referee).
- The generators (`tape_*.py`, `dice_*.py`, `link_*.py`, `signals_gen.py`) and the referees' reviews, beyond
  `ref-lean/REVIEW.md` §1, §5–7.
- `laws_oracle.py` tries small sizes only (the table in section 2), on the reviewer's reading; the pair theorem
  `pair_run`, `superpose_units`, `tape_local_run`, the structure theorems T1–T6 and the stepper theorems were not
  tried on the oracle here.
- The odd-H torus; the 2012 logs.

## 9. Reproduce

    cd research/audit/blastlean
    python3 -B rule_tie.py        # 10 s: Basic.lean, as read, against reference/oracle.py
    python3 -B object_tie.py      # the Lean cell lists against the catalogue's JSON
    L=../../scratch/blast-wt3/research/blast/lean; S=../../scratch/audit_lean; mkdir -p $S
    for s in 1 2 3; do python3 -B $L/oracle_states.py $S/soup$s.txt $s 60 $((4+s)) 0.4; done
    python3 -B laws_oracle.py     # under 15 s: the statements at small sizes ("states" needs the three files above)
    (cd $L && python3 -B statements.py --check)
    python3 -B refs_check.py      # the file:line references of this review are where it says (76, all found)

`run.log` holds the output of the first, second and fourth command as run for this review. The scripts read the
Lean files from the checkout named in `leanlib.py` (`BLAST_LEAN` overrides it).
