# Gump in Lean

Started 18:07 UTC, 2026-11-18, on the owner's word ("go ahead and install lean, and start work in its direction").
Lean 4.36.0, pinned in `lean-toolchain`. This directory is the core development and needs nothing but Lean;
`mathlib/` is a second package that adds Mathlib for the theorems that want sums, matrices and measures.

## The aim

**Every theorem of this project checked by Lean's kernel, and the measured laws turned into theorems and checked
too.** The summit is the open problem itself: a machine-checked law for how long a face of gump's hull lives, with
its constant, for gump and not only for a surrogate. Today nobody has a paper proof of that law. That is a fact
about today. It is not the size of the goal, and nothing below is written to shrink it.

Lean is used here in two ways. It is a judge: a statement counts as proved when `check.sh` passes with no
`sorry` and no axiom beyond Lean's standard three. And it is an instrument: exhaustive finite facts, exact
rational linear algebra and certificate checking are computations Lean can certify, so a bound found by a
program outside Lean becomes a theorem once Lean has checked its certificate.

## What is checked now

`sh research/blast/lean/check.sh` (`--long` adds the 4,218-generation log, the differential test and the census;
`--mathlib` builds and checks the Mathlib package, after `cd research/blast/lean/mathlib && lake exe cache get` once:
Mathlib v4.36.0, 7 GB on disk). **Last run, 2026-12-02 by the integration, in the shared tree with every module
already built and no other build running:** `--mathlib` from 11:08:39 UTC, 60 s wall; then `--long` from 11:09:48 UTC,
330 s (differential test 183 s, census 73 s). Both end `lean: all checks passed`: 57 core modules (`Gump/*.lean`) and
124 Mathlib modules (`mathlib/GumpMath/*.lean`, 31 of them `Skin*`, 18 `RowLife*`) build; `STATEMENTS.md` is current
(381 rows); 214 `#print axioms` lines in the core package (177 with `[propext, Classical.choice, Quot.sound]`, 6 with
`[propext, Quot.sound]`, 28 with `[propext]`, 3 with none) and 437 in the Mathlib package (432 with the three, 3 with
`[propext, Quot.sound]`, 2 with `[propext]`; 120 of them from `AxiomsSkin.lean`, 77 from `AxiomsRowLife.lean`), none
beyond the standard three; the 2012 logs of sides 8 to 11 identical; three soups equal to the oracle for 60
generations; the differential test passes with every mutant caught; 1,307 of 1,307 catalogue objects certified. A
referee's one-file `lake env lean` probe (`research/blast/ref-rowlife/RefRowEval.lean`, 11:10:47–11:10:58 by its file
times) overlapped the start of that `--long` run, so both were run again with no other Lean process alive (checked
every 5 s): `--mathlib` from 11:27:24 UTC, 44 s, and `--long` from 11:28:08 UTC, 380 s (differential test 203 s,
census 93 s, under load from referees' simulations), with the same final line and the same counts. The run of 2026-11-24 (193 s and 331 s; 52 core
and 73 Mathlib modules, 205 rows, 187 and 221 axiom lines) passed the same way. From an empty `.lake` the core check
took 852 s at load 12 to 14 on 4 cores (`notes/tape.md`, 14:15 UTC, before the tape agent's third task); the Dice
exit modules peak near 7 GB and must be built one at a time.

| statement (`docs/AUTOMATON.md`) | Lean name | file |
|---|---|---|
| The lattice, the twelve neighbours, B45/S345, one generation, n generations | `Pt`, `offsets`, `rule`, `step`, `run` | `Gump/Basic.lean` |
| The definitions restated in the oracle's terms: an offset is a neighbour iff it is ±2 on both other axes and 0 on the normal one, or ±1 on the normal axis and ±1 on exactly one other; a cell has exactly its axis coordinate odd; born with 4 or 5, stays with 3, 4 or 5; neighbours of cells are cells; the twelve offsets are distinct | `mem_offsets_iff`, `isCell_iff`, `axis_odd`, `rule_iff`, `nbrs_isCell`, `offsets_nodup` | `Gump/Spec.lean` |
| **T1**, layer histogram: 1, 2, 6, 2, 1 neighbours at Δs = −4, −2, 0, +2, +4, for every orientation and diagonal | `layer_histogram` | `Gump/Layers.lean` |
| A dead sealed set stays dead whatever happens elsewhere (opening of **T6**) | `Sealed.step_dead`, `Sealed.run_dead` | `Gump/Sealed.lean` |
| Unions of sealed sets are sealed (**T6**) | `Sealed.union` | `Gump/Sealed.lean` |
| Half-spaces across a body diagonal are sealed; bands of three layers are sealed | `above_sealed`, `band_sealed` | `Gump/Sealed.lean` |
| **T2**, octahedral confinement | `confinement` | `Gump/Sealed.lean` |
| A pattern stays inside its diagonal hull forever | `hull` | `Gump/Sealed.lean` |
| **T3**, firewall: three dead layers stay dead | `firewall` | `Gump/Sealed.lean` |
| **T3**, second half: the two sides never influence each other again | `firewall_separates` | `Gump/Sealed.lean` |
| **T4**, a pattern in the layers A ≤ s ≤ B stays in them | `slab_closed` | `Gump/Sealed.lean` |
| **T6 / Theorem 3**, no finite sealed set in the full lattice (any nonempty finite set of points) | `no_finite_sealed`, `not_sealed_of_finite`, `exists_six_outside` | `Gump/Thickness.lean` |
| **Theorem 3**, no finite set sealed in a slab of three or more layers | `slab_not_sealed_of_finite`, `layers_not_sealed_of_finite` | `Gump/Thickness.lean` |
| **Lemma 1**, both halves: a set of cells is sealed iff, dead, it stays dead whatever happens elsewhere (lattice, any vessel, slabs) | `exists_birth`, `sealed_iff_run_dead`, `sealedIn_iff_step_dead`, `sealedIn_slab_iff_run_dead` | `Gump/Thickness.lean` |
| **Theorem 3**, components: infinite in the lattice and in thick slabs; in a hull vessel each touches the outside | `sealed_component_infinite`, `slab_component_infinite`, `hull_component_touches`, `finite_closed_touches` | `Gump/Thickness.lean` |
| **Theorem 3**, torus clause, on the universal cover | `torus_slab_loop`, `torus_loop` | `Gump/ThickTorus.lean` |
| **Theorem 4 (i)**: every hexagon ring is sealed in its layer; no nonempty sealed set of five or fewer cells in any layer (the source had this by SAT in a patch; here it is proved for every layer) | `hexagon_sealed`; `layer_sealed_six`, `layer_no_sealed_le_five` | `Gump/ThickHex.lean`, `Gump/ThickSmall.lean` |
| **Theorem 4 (ii)**: half-planes of a layer are sealed; false in two layers | `halfPlane_sealed`, `layer_halfPlane_dead`, `two_layer_halfPlane_not_sealed` | `Gump/ThickSmall.lean` |
| **Proposition 5**, existence: a 36-cell set sealed in every two-layer slab | `set36_sealed`, `set36_all_sealed`, `two_layers_finite_sealed` | `Gump/ThickSmall.lean` |
| **T6, remark**: the largest sealed subset is the 9-core and the complement of the threshold-4 bootstrap closure; K(t) only grows | `sealed_iff_nine`, `core_nine`, `core_iff_not_bp`, `skeleton_mono`, `slabSkeleton_mono` | `Gump/ThickCore.lean` |
| Pockets of a dead sealed set evolve independently; a finite pocket is eventually periodic within t₀ + 2^N | `pocket_autonomous`, `finite_pocket_periodic`, `slab_finite_pocket_periodic` | `Gump/ThickPocket.lean` |
| **New**: for a primitive integer direction, the far side of a plane is sealed iff the direction is a body diagonal | `beyond_sealed_iff`, `axis_halfspace_not_sealed` | `Gump/ThickHalf.lean` |
| **New**: a nonempty sealed set is unbounded along every generic direction (lattice; in-plane in thick slabs) | `sealed_unbounded`, `slab_sealed_unbounded` | `Gump/ThickHalf.lean`, `Gump/ThickGeneric.lean` |
| The neighbourhood is symmetric on cells (and not off them) | `nbrs_symm`, `nbrs_not_symm_off_cells` | `Gump/Symm.lean` |
| **The executable stepper is `step`, and n steps of it are `run`**, with no hypothesis on the pattern: no birth is missed | `step_support`, `stepFin_config`, `runFin_config` | `Gump/FiniteCorrect.lean` |
| The hull holds finitely many cells; **every finite seed is eventually periodic** (cycle within 2^N + 1); **no spaceships** | `mem_hullCells`, `eventually_periodic`, `finite_eventually_periodic`, `no_spaceship` | `Gump/Periodic.lean` |
| Speed limit: a light cone of max-norm radius 2n; attained in one generation | `light_cone`, `dead_ball`, `live_near_seed`, `speed_two_attained` | `Gump/Speed.lean` |
| The 48 lattice symmetries and the even translations commute with the dynamics; a seed's symmetry is preserved forever | `offsets_sym`, `step_act`, `run_act`, `symmetry_preserved` | `Gump/Equivariance.lean` |
| Axis-aligned half-spaces do not confine; two dead layers are not a firewall | `axis_halfspace_not_confining`, `two_layers_not_firewall` | `Gump/Sharpness.lean` |
| The six faces of a cube are a still life; a bit-parallel stepper is `step`; a kernel-checkable certificate that a cell list is an oscillator of exactly period P | `cube_still`, `Bits.bstep_spec`, `Bits.oscCert_spec`, `Bits.evCert_spec` | `Gump/Certify.lean`, `Gump/Bits.lean` |
| The oracle's even-H array-index torus is `step` on the periodic configuration | `Torus.lift_tstep`, `Torus.lift_trun` | `Gump/Torus.lean` |
| line-C (cap, N units of wire C, rake gun) has exact period 4 from generation 2N, for N = 2, 3, 12, 13 | `Signals.lineC_N_period_four` | `Gump/Signals.lean` (written by `signals_gen.py`) |
| All 1,307 objects of `research/atlas/catalogue.jsonl` are oscillators of exactly their listed period (kernel-checked by a script; the generated theorems are not in the library) | `python3 research/blast/lean/census_check.py research/scratch/blast/lean/census` | scratch |
| **T5** for gump on a finite vessel: the energy step, ΔE = D − Q, the energy's bounds, period ≤ 2 within 26N generations once overcrowding events stop, every oscillator of period ≥ 3 has them, the window budget | `energy_step`, `energy_identity`, `energy_bounds`, `period_two_of_no_O1`, `oscillator_period_two`, `hull_period_two_of_no_O1`, `budget` | `mathlib/GumpMath/Threshold.lean` |
| Upper and lower certificates for a killed finite Markov chain: Q ≥ 0 and Qv ≤ λv give Qᵗv ≤ λᵗv and survival ≤ c·λᵗ·v; Qv ≥ μv gives survival ≥ μᵗ·v/C (first step of line 3 of the climb) | `pow_mulVec_le`, `le_pow_mulVec`, `survival_le`, `survival_ge` | `mathlib/GumpMath/Certificate.lean` |

All **[proved, machine-checked]**; axioms: `propext`, `Classical.choice`, `Quot.sound` only (`Axioms.lean`).
T2 and T3 are proved here as two instances of one lemma (a dead sealed set stays dead), which is how T6 says they
should be read. T2 and T3 are stated for every integer level C, not only for lattice layers; no parity is needed.

### Added on 2026-11-24 (the last-day blast)

Every row is **[proved, machine-checked]** (kernel tier: `decide +kernel` for every base run and certificate, no
`native_decide` anywhere, axioms within the standard three; `AxiomsTape.lean` in the core, `mathlib/AxiomsDice.lean`,
`AxiomsChain.lean`, `AxiomsLink.lean`). The last column says whether a referee has read the statement against its
source and attacked it (reviews in `research/blast/ref-tape/`, `ref-dice/`, `ref-chain/`); the authors' accounts are
`notes/tape.md`, `notes/dice.md`, `notes/chain.md`, `notes/link.md`, and every row's difference from its source is in
`STATEMENTS.md`.

**The catalogue's "for every N" laws** (core Lean; objects are the catalogue's cell lists, `research/signals/`):

| statement | Lean name | file | refereed |
|---|---|---|---|
| **The tape theorem**: every word over {B, C} on the wire moves one unit per two generations, on the whole lattice (signals §10) | `tape_run`, `tape_local_run` | `Gump/Tape.lean`, `Gump/TapeBase.lean` | yes (`ref-tape`, first review: same; `tape_local_run` says more) |
| **The gun's line**: line-C of N ≥ 2 units returns after p > 0 from generation s iff s ≥ 2N and 4 ∣ p (period exactly 4, preperiod exactly 2N) (§21) | `Line.line_orbit`, `line_period_four` | `Gump/Line.lean` | yes (same as the row, more than the source) |
| **A clock of every length**: a named state of capL + N units of wire C + capR has exact period 4N + 2, every N ≥ 1 (§11) | `Clock.clockOf_period`, `clock_cycle`, `lit_clock_small`, `X0_lit` (`clock_every_length`, an existential, says less) | `Gump/Clock.lean` | yes (first review's D1, repaired; second review: `clockOf_period` names its object) |
| **The clock from a single cell**: the one added cell lights the clock of N units into an oscillator of exact period 4N + 2, every N; for N ≥ 6 it is on the cycle at generation N − 2 and at no earlier one | `Clock.lit_clock`, `lit_word`, `lit_enters`, `lit_first`, `lit_enters_at`, `lit_clock_exact` | `Gump/ClockLit.lean`, `ClockLitFirst.lean`, `ClockLitOdd.lean` | yes (third review, at 40520c7: no defect; oracle N = 6–30, entry exactly at N − 2, exact period 4N + 2) |
| **Nine rigid signals** on the rake train, at every place and every time (§30–35) | `Tape.Signals.signal_run`, `train_step`, `train_shift` | `Gump/TapeSignals.lean` | yes (same) |
| **The unzip law, sharp**: for every k ≥ 1 push 8's count read is the tape of its k pulses at every even generation from 2k + 6 on, and not at 2k + 4 (push 8 §5; REVIEW-signals-8 §3) | `Unzip.unzip_law_sharp`, `unzip_law`, `stretch_stands` | `Gump/UnzipProof.lean`, `Gump/Unzip.lean` | yes (same) |
| **The call law, whole**: REVIEW-signals-9 §3 (a) the store wire and the free line evolve as a disjoint union at every generation, and (b) the wire carries the k pulses from 2k + 34 on, every k ≥ 1 | `Call.call_law : CallLaw` (`call_law_a`, `call_law_b`, `line_rest`); a second bit box `Call.Box.bstep_spec` | `Gump/CallProof.lean`, `CallBox.lean`, `CallLine.lean`, `CallUnion.lean`, `CallUnionLocal.lean` | yes ((b) in the first review, (a) and the box in the second) |
| **The readers**: capL of the clock eats every word and keeps no trace (§15); the call line's left cap (`call9.json`, another cap) eats every word too | `Clock.reader_run`, `reader_step`; `Reader.reader9_run`, `reader_run_gen` | `Gump/ClockReader.lean`, `Gump/CallReader.lean` | yes (third review; the finite cell, the call crossing it and the gluing to `call_law`'s V_k are not covered, as the row says) |
| **The beam**: gun, N units of train and absorber have period exactly 4, every N ≥ 1 (§21) | `Beam.beam_period` | `Gump/LineBeam.lean` | yes (third review; oracle N = 1–20, 30) |
| **The divider**: period exactly 8 from generation 2N − 3, every N ≥ 8, and not periodic from 2N − 4 (§21b) | `Divider.divider_period` | `Gump/LineDivider.lean` | yes (third review; oracle N = 8–20, 24, 30; N = 3–7 obey the same law on the oracle, so N ≥ 8 is the proof's limit, not the automaton's) |

**The dice surrogate's lifetime** (`mathlib/`; `Face.P` in `GumpMath/DiceDef.lean` is the one-layer surrogate of
`research/blast/rigour/`, gump's rule on a face with each cell's cells beneath replaced by its own coins, as a killed
chain with rational entries; the first theorems in the repository about a lifetime):

| statement | Lean name | file | refereed |
|---|---|---|---|
| The definition is the source's surrogate | `Face.P`, `hull`, `torus`, `strip`, `patch` | `GumpMath/DiceDef.lean` | yes (`ref-dice`: all 1,310,720 entries of the five 9-cell kernels equal its own, built from the oracle) |
| **Five 9-cell faces** (hull triangle R = 3, tori (1,0),(0,3) and (1,1),(0,3), strip 1×3, patch 1×3): for every QSD, λ in a 19-digit interval and −ln(1 − λ) to ten digits (hull: (2.4837157463, 2.4837157464)); λ > 0 assumed on the tori | `hull3_lifetime`, `hull3_tau`, `torus103_tau`, `torus113_tau`, `strip13_tau`, `patch13_tau` | `GumpMath/DiceHull3.lean`, `DiceTorus103.lean`, `DiceTorus113.lean`, `DiceStrip13.lean`, `DicePatch13.lean` | yes (λ bracketed by the referee's own exact enclosure; `*_lifetime` pins the decay rate with loose constants, 1384 against a true 1.63) |
| **Both exits at 9 cells**: the share of the death flux whose last six transitions hold a fall of ⌈A/2⌉ cells is in (0.017017, 0.017018) on the hull triangle and (0.936852, 0.936853) on the torus (1,1),(0,3), at every generation, for every QSD | `hull3_bust`, `torus113_bust`, `flux_share`, `death_flux`, `hull3_bust_flux`, `torus113_bust_flux` | `GumpMath/DiceHull3Exit.lean`, `DiceTorus113Exit.lean`, `DiceFlux.lean` | yes (the flux step a theorem since `flux_share`; second review) |
| **Theorem 1 at every size**: ln τ < 2.5095·A on every face with all its coins and on every hull face; < 2.2165·A on every hull face; < 1.9228·A on every wrapped face | `lntau_le_all`; `lntau_le_hull`; `lntau_le_hull_all` (with `hull_type`, `hull_balanced`); `torus_regular`, `lntau_le_torus` | `GumpMath/DiceBound.lean`, `DiceHull.lean`, `DiceHullAll.lean`, `DiceBound3.lean`, `DiceTorusReg.lean`, `DiceBound2.lean` | yes (true with room: 1.9228 is 4.1 to 6.4 times ln τ/A on tori up to 12 cells) |
| τ is the mean lifetime: P_μ(T > t) = λ^t and E_μ T = 1/(1 − λ) for every QSD, on every face whose empty state is absorbing | `qsd_survival`, `qsd_mean`, `qsd_mean_all`, `hull3_mean`, `qsd_mean_hull` | `GumpMath/DiceMean.lean` | yes (the proof is `ref-dice`'s, `QsdSurvival.lean`; the module read by `ref-chain`, fourth review) |

**The chain theory** (`mathlib/GumpMath/Chain*.lean`, 16 modules: `rigour/THEOREMS.md` on an abstract finite killed
chain, with Perron–Frobenius built here because Mathlib has none):

| statement | Lean name | file | refereed |
|---|---|---|---|
| **Theorem 2, the tilt identity**: ln τ = ∫₀¹⟨E⟩_s ds = Σ_i c_i, the tilted mean decreasing, ⟨E⟩₁ ≤ ln τ ≤ ⟨E⟩₀ = E_μ[E], for every QSD | `tilt_identity`, `neg_log_Z_one`, `IsQSD.lifetime_eq`, `price_mem` | `ChainTilt.lean` | yes |
| A dominant QSD on every finite killed chain (λ ≥ every QSD's, ≥ Q u u, the decay rate of the longest-lived start); Perron–Frobenius (Wielandt); one class ⇒ one QSD with λ > 0; equal prices along symmetries | `exists_qsd`, `tilt_identity_exists`; `exists_pos_eigenvector`, `left_eigen_unique`, `qsd_exists_unique`, `price_invariant` | `ChainExist.lean`, `ChainPerron.lean` | yes (first review's D2, the λ = 0 point mass, repaired by `IsDominantQSD`) |
| **Theorem 1**: ln τ ≤ 2.51·A on every face of the surrogate; ≤ 2.2412·A on the kagome layer over any finite torus | `upper_bound_coins`, `emax_main`, `kagome_sharp_bound` | `ChainCoins.lean`, `ChainSharp.lean` | yes |
| **Lemma 0 with its geometry on every wrapped face** (H,K),(0,D): one QSD with λ > 0, positive; one price per orientation, ln τ = HD(c_X + c_Y + c_Z); one price per cell on rotation-invariant tori | `kagome_lemma0`, `wrapped_lemma0`, `wrapped_one_price_HD`, `wrapped_rotation_HD`, `torus_card` | `ChainKagome.lean`, `ChainTorus.lean` | yes (D3, \|T\| = HD, repaired) |
| The rate from every start; Lemma R (routes); the seam identity (the modelling step a hypothesis) | `decay_bounds`, `lifetime_from_bounds_K`; `routes_first`, `routes_second`, `two_routes_step`; `seam_identity`, `seam_sharp` | `ChainRate.lean`, `ChainRoutes.lean`, `ChainSeam.lean` | yes |
| Theorem 3 from (SSM), as an implication; one price from pointwise (or almost-everywhere) convergence of the per-cell tilted energy, a jump along the tilt allowed; (SSM) forces a continuous limit; the price exists under gluing inequalities | `thm3a`–`thm3d`; `price_of_pointwise`, `price_of_ae`, `tilt_riemann_bounds`, `jump_refutes_SSM`; `price_exists_of_sub`, `price_interval` | `ChainSSM.lean`, `ChainTiltLimit.lean`, `ChainPrice.lean` | yes (D4: `price_of_ae` is the referee's, taken over) |

**The link: the chain theorems for `Face.P` itself** (`mathlib/GumpMath/Link*.lean`):

| statement | Lean name | file | refereed |
|---|---|---|---|
| **The five 9-cell faces, complete**: dominant QSD, the only one with λ > 0, positive; λ in the certified interval and ln τ (τ = E_μT) to ten digits; ln τ = Σ_i c_i with each cell's own death probability as its factor; equal prices within the classes of table automorphisms; two-sided decay at λ from every start that can survive | `hull3_full`, `torus103_full`, `torus113_full`, `strip13_full`, `patch13_full`; `hull3_complete` (adds survFrom = `Face.survival` and the dice bounds) | `LinkFaces.lean`, `LinkSurv.lean` | yes (second and third reviews; every price class as coarse as the numerics allow) |
| **The 12-cell torus (2,0),(0,2)**: unique dominant QSD, all twelve prices equal (ln τ = 12·c), ln τ < 1.9228·12; no λ interval | `torus202_full` | `LinkTorus202.lean` | yes |
| **Every wrapped face** (H,K),(0,D), H, D > 0, no hypothesis: all the clauses of the 9-cell theorems but the λ interval, ln τ = HD(c₀ + c₁ + c₂), one price per cell on rotation-invariant tori, ln τ < 1.9228·A | `torusNb_all`, `wrapped_full_all`, `wrapped_theorems_all`, `wrapped_area` | `LinkWrappedAll.lean`, `LinkWrappedArea.lean`, `LinkWrapped*.lean` | yes (third review: clean; checked on 208 tori and more) |
| **Every hull face** R, no hypothesis: dominant law, tilt identity with named factors, ln τ < 2.2165·A, survFrom = `Face.survival` | `cellsOK_hull`, `hull_theorems` | `LinkHull.lean` | yes (`ref-chain`, fourth review: clean; `hull R` has no cells for even R, so "every R" is every R with A > 0, i.e. odd R, as the rows say) |
| **Every hull face under `Lemma0F (hull R)`**: uniqueness, positivity, decay at λ, equal prices along every table automorphism; `Lemma0F` itself kernel-proved for R = 1, 3, …, 13 (3 to 84 cells), the triangle's rotation and reflection for R = 3, …, 13 | `hull_full_all`, `face_full_of`, `lemma0_of_cert`, `price_aut`, `hull_full_sym`; `hull1_lemma0` … `hull13_lemma0` | `LinkHull.lean`, `LinkFaceAut.lean`, `LinkHullCert.lean` | yes (fourth review: the certificates regenerate byte for byte from the referee's oracle-built tables; `autOK` rejects permutations that keep neighbours but not coins and the reverse; on hull 3 the prices are 0.0481050722 at the three corners and 0.3899000883 at the other six, as the classes claim) |

#### Added after the integration (2026-11-24)

| statement | Lean name | file | refereed |
|---|---|---|---|
| **Every hull face, no hypothesis**: `Lemma0F (hull R)` by a general proof for every R with A > 0, hence the dominant law unique among λ > 0, positive on every living state, decay at exactly λ, ln τ = Σ c_i, ln τ < 2.2165·A, survFrom = `Face.survival`, equal prices along every table automorphism | `hull_lemma0`, `hull_full_every` (`descent`, `enterT`, `walk_all`, `grow`, `step_TZ`, `step_U`, `aliveF_u`, `kc_le_four`, `stepN_mask`) | `LinkHullGen.lean` | `ref-chain`, fifth review |
| **The triangle's six symmetries on every hull face**: the rotation and the reflection are table automorphisms for every R; equal prices along them | `aut_general`, `rot_aut`, `refl_aut`, `hull_prices_sym` | `LinkHullSym.lean` | `ref-chain`, fifth review |
| **Superposition**: configurations farther apart than their light cones reach run independently; along a wire, two modifications of any background on either side of a seam run as their own runs glued | `run_or_far`, `superpose_units` | `Gump/TapeSuper.lean` | `ref-tape`, fourth review |
| **Meetings (§31), one per pair**: an up-signal and a down-signal at distance d + 2n are, after 2n generations, the pair at distance d moved n units | `Signals.pair_run`, `pair_step` | `Gump/TapeMeet.lean` | `ref-tape`, fourth review |
| **U meets K0: both vanish**, from every distance 3 + 2n: the plain train exactly from generation 2n + 4 | `Signals.meet_U_K0` | `Gump/TapeMeet.lean` | `ref-tape`, fourth review |
| **The fronts of §31, for ever, from every distance**: U–H and E–H give wire B between a lower edge running down and an upper edge running up; E–K0 gives the holed train behind an upward puncher; from generation 2n + g four generations move the configuration two units down below a seam and two units up above it, the medium holding at the seam (E–H's upper edge carries a three-unit inclusion that U–H's has not: the table's "the same two edges" is corrected) | `Signals.meet_UH`, `meet_EH`, `meet_EK`, `stateUH`/`EH`/`EK`, `rigid_front` | `Gump/TapeMeetFront.lean`, `TapeMeetFronts.lean`, `TapeMeetData.lean` (`tape_meet.py`) | `ref-tape`, fourth review |

### Added on 2026-12-02

**The skin chain: lifetime theorems about gump's own rule** (`mathlib/GumpMath/Skin*.lean`; d real layers evolving by
`Gump.step` itself over cells that are fresh independent coins every generation, the chain the measurements of
2026-11-24 identify with a face of gump; account in `notes/skin.md`, rows in `STATEMENTS.md`; kernel tier, axioms in
`mathlib/AxiomsSkin.lean`; refereed by `research/blast/ref-skin/REVIEW.md`, which rebuilt every certified kernel entry
from `reference/oracle.py` and broke no theorem; its defects D1–D6 are in "Refereed on 2026-12-02" below):

| statement | Lean name | file | refereed |
|---|---|---|---|
| The definition: P(x, y) = total weight of the coin patterns ω with `Gump.step (cfg x ω)` = y on the real cells; rows sum to 1; the coins are independent (every cylinder has the product of its coins' probabilities) | `Skin.P`, `Skin.next`, `Skin.cfg`; `skin_rows_sum_one`, `weight_cylinder`, `P_eq_filter`; entries are probabilities: `skin_kernel_nonneg` | `GumpMath/SkinDef.lean`, `SkinGeom.lean` | yes (`ref-skin`: every entry of the four certified kernels equals the oracle's; `weight_cylinder` is full independence) |
| The empty state is absorbing whenever each real cell has at most three coin neighbours; T2 and T3 for the skin: a state dead above a level stays so whatever the coins show; live cells more than three layers above the coins never feel them | `empty_of_three`, `Layered.dead_above`, `Layered.empty_absorbing`, `Layered.face_closed`, `Layered.next_of_firewall`, `Layered.still_of_firewall`; at most three coin neighbours above the coins' level: `Layered.coin_nbrs_le_three` | `GumpMath/SkinDef.lean`, `SkinGeom.lean` | yes (`ref-skin`) |
| The skin as a killed chain (killed at the face's death, or at the empty skin) with a dominant quasi-stationary law; certificates: the table stepper is `Gump.step`, an upper vector bounds every quasi-stationary λ and survival from every state, a lower vector bounds the dominant λ | `Skin.killed`, `exists_dominant`, `skin_face_death`; `Data.next_eq`, `qsd_le`, `surv_le`, `dominant_ge`, `Data.rate`, `Data.surv`; ln τ = −ln(1 − λ) when λ < 1: `log_lifetime` | `GumpMath/SkinChain.lean`, `SkinRate.lean` | yes (`ref-skin`; D4: at λ = 1 a point mass on debris is a quasi-stationary law and Lean's `lifetime` is 0 there) |
| **Under every hull face and every wrapped face, every depth d ≥ 1**: at most three coin neighbours per real cell, P(∅, ∅) = 1, a dead face stays dead | `ofHull_three`, `ofHull_empty`, `ofHull_face_closed`, `ofTorus_three`, `ofTorus_empty`, `ofTorus_face_closed` (`mem_octCells`, `ofHull_layered`, `ofTorus_layered`) | `GumpMath/SkinFaces.lean`, `SkinGeom.lean` | yes (`ref-skin`; D1: `ofHull R d` is not the hull chain that was measured, see below; D4: even R and H = 0 or D = 0 give an empty skin, so "every R" is every odd R) |
| **Death is not certain from depth four on**: under the hull face of every odd radius R ≥ 5 with d ≥ 4 real layers, a six-cell hexagon ring in the face (a still life of gump) is fixed by every coin pattern; from it the face never dies, and the dominant λ of the face chain is exactly 1 | `ring_still`, `ringCfg_iff`, `ofHull_ring_fixed`, `ofHull_ring_forever`, `ofHull_lambda_one`; the ring state has a live face cell: `ringState_living` | `GumpMath/SkinGeom.lean` | yes (`ref-skin`; D3: the theorem is about the one state "ring alive, every other real cell dead"; D2: it is not the only such debris, see the vertex cube below) |
| **Four certified rates** (coins of bias 21/50, killed at the face's death): thinnest wrapped face with d = 1, 2, 3 real layers, ln τ ∈ (0.9105163793, …94), (0.7879116403, …04), (0.9068830454, …55); the hull face of radius 1 with d = 1, ln τ ∈ (0.5991114581, …82); λ to 19 digits for every dominant law; survival ≤ C·r^t from every state (death certain) | `torus1011_rate`, `torus1012_rate`, `torus1013_rate`, `hull11_rate` | `GumpMath/SkinTorus1011.lean`, `SkinTorus1012.lean`, `SkinTorus1013.lean`, `SkinHull11.lean` (`skin_cert.py`) | yes (`ref-skin`: every certified digit agrees with its own 30-digit computation from the oracle's kernel; six corrupted certificates rejected) |
| The skin chain killed at any closed set of states: a `KilledChain` whose killing set is absorbing; the firewall set "the three real layers above the coins are dead" is closed whatever the coins and the cells above do, and behind it every coin pattern gives the same step; "face dead or band dead" is closed; a living state fixed by every coin pattern forces λ = 1; a kernel test for such states | `killedBy`, `ClosedBy`, `closed_absorbing`, `killedBy_death`, `Layered.band_closed`, `Layered.deaf`, `Layered.fw_closed`, `fixed_lambda_one`, `killedBy_fixed`, `frozen_spec` | `GumpMath/SkinKill.lean` (successor of `leanskin`, `notes/skin.md` §9) | yes (`ref-skin`, Part 2) |
| **Three real layers against four, every wrapped face and every hull face**: with d ≥ 4 the band (layers d − 3 … d − 1) lies below the face, stays dead once dead whatever the coins and the face do, and the skin then reads no coin; with d = 2, 3 no nonempty set of real layers below the face is closed (all coins heads: a birth in it from a state with it dead); a closed such set exists iff d ≥ 4 (hull: odd R ≥ 9 for the d ≤ 3 half) | `ofTorus_firewall`, `ofHull_firewall`, `ofTorus_fw_closed`, `ofHull_fw_closed`, `ofTorus_no_firewall`, `ofHull_no_firewall`, `ofTorus_firewall_iff`, `ofHull_firewall_iff`, `countP_offsets_dot` | `GumpMath/SkinDepth.lean` | yes (`ref-skin`, Part 2: witnesses re-checked on the oracle at R = 5, 7, 9, 11 and five tori) |
| **The firewall chain on the thin wrapped face, d = 4** (4,096 states, killed when the face is dead or the band is dead): λ ∈ [0.9287984539159817, 0.9287984539170896] for every dominant law, ln τ ∈ (2.6422407461, 2.6422407462), the killing set reached with probability 1 from every state; one kernel pass over the coin patterns for both vectors | `torus1014Fw_rate`, `Data.rateK` | `GumpMath/SkinTorus1014Fw.lean`, `SkinKillCert.lean` (`skin_fwcert.py`) | yes (`ref-skin`, Part 2: its own λ = 0.928798453916001212365 lies inside) |
| **On hull faces the firewall chain still has λ = 1**: coin-proof states with a live face and a live band, the six faces of the cube at the hull's vertex in `ofHull 5 4` and a hexagon ring on the adjacent hull face in `ofHull 7 5` (SAT finds such states for d = 4 … 7, not in Lean) | `hull54_fw_lambda_one`, `hull75_fw_lambda_one` | `GumpMath/SkinHullFrozen.lean` (`skin_frozen.py`) | yes (`ref-skin`, Part 2; found independently as its D2) |
| **At depth four, for every hull face**: for every odd R ≥ 5 the six faces of the cube at the hull's vertex (0, 0, R) are fixed by every coin pattern in `ofHull R 4` and alive in the face and the band, so the firewall chain has λ = 1 (R ≥ 7 by a proof in the vertex's frame and a kernel check on a box of 7³ points; R = 5 by the instance above) | `ofHull4_fw_lambda_one`, `vcube_fixed`, `vcube_living`, `local_check`; the vertex cube is a still life: `vcube_still` | `GumpMath/SkinCorner.lean` | yes (`ref-skin`, Part 2: exhaustive oracle check R = 5 … 17; not re-proved) |
| **One returning class ⇒ one quasi-stationary law with λ > 0** (any finite killed chain: one irreducible class C, the states it reaches never return, a rank dropping outside C; states leading into C allowed); the kernel certificate for skin chains | `OneClass.qsd_unique`, `OneClass.dominant`, `Data.oneClass_of` | `GumpMath/SkinUnique.lean` | yes (`ref-skin`, Part 2; one wording slip in rows 62 and 66 of `statements_skin.json`: the states outside C and outside the downstream set need not lead into C) |
| **Uniqueness for the five certified skin chains**: every quasi-stationary law with λ > 0 is the dominant one, so it has λ in the certified interval (thin wrapped face d = 1, 2, 3 and the firewall chain at d = 4; hull face R = 1) | `torus1011U_unique`, `torus1012U_unique`, `torus1013U_unique`, `hull11U_unique`, `torus1014FwU_unique` and their `_unique_lambda` | `GumpMath/SkinUniqueSmall.lean`, `SkinTorus1014FwUnique.lean` (`skin_unique.py`) | yes (`ref-skin`, Part 2: the class structure recounted by Tarjan) |
| **The skin at d = 1 against the dice surrogate**: for every skin the product of its one-cell marginals has its one-cell marginals; on the hull face of radius 1 and on the thinnest wrapped face that product is the dice arm's `Face.P` entry for entry, while the skin's own kernel differs (exact entries given) | `Pd_marg`, `Pd_rows`, `hull1_dice`, `hull1_ne`, `torus1_dice`, `torus1_ne` | `GumpMath/SkinDice.lean` | yes (`ref-skin`, Part 2: the four exact entries recomputed from the oracle) |
| **Equal one-cell marginals in general**: the heads among any set of coins of one bias are binomial; hence a skin cell whose coin neighbours are m distinct coins has the one-cell law of a dice cell with m private coins, which is the dice surrogate's `aliveProb` (every skin with checked tables) | `sum_heads`, `Data.marg_binom`, `aliveProb_eq`, `Data.marg_dice` | `GumpMath/SkinMarg.lean` | statements read by `ref-skin` (Part 2), not attacked |
| **The dice surrogate is the product of the skin's one-cell marginals** on the dice arm's 9-cell faces (hull triangle R = 3, tori (1,1),(0,3) and (1,0),(0,3)), at one bias 21/50 for both depths; general form under a kernel-checked table test | `pd_eq_faceP`, `hull3_pd_dice`, `torus113_pd_dice`, `torus103_pd_dice` | `GumpMath/SkinDiceAll.lean` | statements read by `ref-skin` (Part 2); in its final axiom sweep |
| **The dice arm's certified surrogate, at its own densities 11/25 and 21/50, is the product of gump's skin's one-cell marginals** on the 9-cell hull triangle and tori (coins of those densities one and two layers under the face): the chain of `hull3_tau` is the product chain of the one-layer skin | `sum_heads2`, `Data.marg_two`, `pd_eq_faceP2`, `hull3_pd_dice2`, `torus113_pd_dice2`, `torus103_pd_dice2`; also `hull5_pd_dice2`, `hull7_pd_dice2`, `torus202_pd_dice2` | `GumpMath/SkinMarg2.lean`, `SkinMarg2More.lean` | statements read by `ref-skin` (Part 2); the product kernel's ln τ from the oracle, 2.483715746333, lies inside `hull3_tau`'s interval |
| **The next closed set**: deaf states (the skin's whole future the same for every coin sequence) stay deaf; they contain the coin-proof states and the dead-band states; "face dead or deaf" is closed and contains the firewall chain's killing set; the vertex cube is deaf | `deaf_closed`, `deaf_of_fixed`, `Layered.deaf_of_band`, `deafKill_closed`, `fw_le_deaf`, `vcube_deaf`, `ring_deaf`, `hull54_deaf`, `hull75_deaf`; decidable: `deaf_iff_upTo`, `deafKillB_eq` | `GumpMath/SkinDeaf.lean`, `SkinDeafB.lean` | statements read by `ref-skin` (Part 2), not attacked; `ring_deaf`, `hull54_deaf`, `hull75_deaf` only in its final axiom sweep |
| Three real layers against four on the hull faces of radius 5 and 7 (completing the iff to every odd R ≥ 5) | `ofHull_firewall_iff5`, `ofHull_no_firewall_of`, `ofHull_band_levels` | `GumpMath/SkinDepthSmall.lean` | yes (`ref-skin`, Part 2: witness cells at R = 5, 7 born under all heads; false at R = 3 as the notes say, 0 of 262,144 pairs revive) |

Not proved for the skin chain: ~~uniqueness of its quasi-stationary law~~ (proved on 2026-12-02 for every chain with
one returning class, `OneClass.qsd_unique`, and for the five certified chains; not proved for any infinite family of
skins); that death is certain for d ≤ 3 beyond the four certified skins; the eigenvalue of the chaotic class for d ≥ 4
(the dominant one is 1); λ < 1 for the firewall chain on any wrapped face but the thinnest, and for the chain killed at
"face dead or deaf" on any hull skin; that `ofTorus`'s reduction is exactly the quotient by the period lattice; any rate
beyond 4,096 states (`notes/skin.md`, sections 4, 6 and 9.6). And `ofHull R d` is not the hull chain that was measured
(`ref-skin` D1; below).

**Exponential lifetime on the line face and the kagome row, machine-checked** (`mathlib/GumpMath/RowLife*.lean`, agent
`leanrow`; Theorems 1, 1′, 2 of `research/blast/b2free/PROOF.md`, no hole found, refereed on paper in `ref-b2/REVIEW.md`; account in `notes/rowlife.md`,
rows in `STATEMENTS.md` from `statements_rowlife.json`; kernel tier, axioms in `mathlib/AxiomsRowLife.lean`; the Lean
files refereed by `research/blast/ref-rowlife/REVIEW.md`, no theorem broken, defects D1–D3 in "Refereed on 2026-12-02"
below):

| statement | Lean name | file | refereed |
|---|---|---|---|
| The line of L cells of one orientation along a {111} line, closed by the single period (0, 2L, −2L) (the one-period quotient, not the oracle's array torus), coins the 3L cells beneath, as a skin; **Lemma 1 against `Gump.step`**: alive next iff x[j−1] + x[j] + x[j+1] + b_j ≥ 4, every L ≥ 1; (D), (O) | `line`, `line_step`, `line_next_testBit`, `coinPt_inj`, `dry_stays`, `open_lives`; `line_cfg_periodic`, `row_cfg_periodic` (the configurations repeat under the period); sites open independently with probability q = ρ1²ρ2: `weight_heads` | `GumpMath/RowLifeDef.lean`, `RowLifePeriodic.lean` | yes (`ref-rowlife`: the objects equal the oracle's cells, neighbours and `next` tables; D2 for the row's vessel, below) |
| **The Peierls bound as an induction over time**, for any ring process with (D) and (H): P(every arc of a list of distinct arcs is a maximal gap at time s) ≤ Π W_s(\|γ\|); the root (a cut outside E; then read from a parent, `RowLifeRoot.lean`); Lemma 4 (certificate) on partial sums | `pal`, `one_step`, `bound_all`, `root_le`, `death_le`, `Wseq_gf`, `Wseq_le`; distinct maximal gaps are disjoint (Lemma 2 (c)): `maxgap_overlap` | `GumpMath/RowLifePeierls.lean` | yes (`ref-rowlife`; the internal definitions `Wseq`, `Tf`, `shapesF`, `rootTerms`, `rootW` not re-derived) |
| (first version, superseded below) **The survival bound for gump's line**: ρ1²ρ2 ≥ 4/5, from the full line, P(alive at t, dead at t + 1) ≤ (5/2)·L·(2ε)^L at every t, every L ≥ 2 (the paper: (1 + L/4)(2ε)^L) | `line_hyps`, `line_peierls`, `dead_le`; the first, crude root: `line_death_le` | `GumpMath/RowLifeMain.lean`, `RowLifeQSD.lean` | yes (`ref-rowlife`) |
| (first version, superseded below) **Theorem 1, both sides, every quasi-stationary law**: L·ln(1/(2ε)) − ln((5/2)L) − ln(4 ln 2 + 4⌊L/2⌋L ln(1/q)) ≤ ln τ ≤ L·ln(1/β), L ≥ 5, 4/5 ≤ ρ1²ρ2, ρ1, ρ2 < 1, a dominant law exists: **the lifetime is exponential in L** | `lifetime_le`, `reach_full`, `lam_pow_ge`, `lntau_ge`, `line_lifetime`; P(every cell of S dead next) ≤ ε^\|S\|: `dead_set_le`; P(x, ∅) ≥ β^L: `P_empty_ge`; the killed kernel's powers: `killed_pow` | `GumpMath/RowLifeUpper.lean`, `RowLifeQSD.lean` | yes (`ref-rowlife`) |
| **Theorem 1 as stated in the paper**: the root read from a parent gives P(alive at t, dead at t + 1) ≤ (2ε)^L(1 + L/4) at every t (every L ≥ 1), and for every L ≥ 3 and every quasi-stationary law L·ln(1/(2ε)) − ln(1 + L/4) − ln(4 ln 2 + 2L² ln(1/q)) ≤ ln τ ≤ L·ln(1/β) (supersedes the two rows above) | `root2_le`, `death2_le`, `death2_gf`, `line_peierls2`, `dead_le2`, `lntau_of_dead`, `lntau_paper` | `GumpMath/RowLifeRoot.lean`, `RowLifeSharp.lean` | yes (`ref-rowlife`: the paper's constants, for rational densities only, D1) |
| **Theorem 1′ (sharper rates)**: with any certificate (z, f), P(alive at t, dead at t + 1) ≤ z^{−L}(u₀^L + L·Q·M₀) and ln τ ≥ L·ln z − ln(u₀^L + L·Q·M₀) − ln(4 ln 2 + 2L² ln(1/q)); instance: ρ1²ρ2 ≥ 9/10 gives ln τ ≥ L·ln 7.9 − ln(0.79^L + 0.3506·L) − ln(4 ln 2 + 2L² ln(1/q)) for every L ≥ 1 (the paper's rate 2.067) | `cert_mono`, `line_peierls_cert`, `lntau_cert`, `lntau_inst`, `lntau_3_20`, `lntau_tenth`, `lntau_1_20`, `lntau_1_50`, `lntau_1_100` (rates 1.504, 2.067, 2.885, 3.870, 4.575), `lntau_wide` (beyond the paper: ρ1²ρ2 ≥ 0.793 still gives ln τ ≥ L·ln 2 − O(ln L)); the arithmetic δ₁ ≤ 1/4: `delta_le` | `GumpMath/RowLifeCert.lean` | yes (`ref-rowlife`; rational densities, D1; D3: a stale sentence in the `lntau_tenth` row) |
| **The lifetime is exponential in L, as a limit**: L·ln(1/(2ε)) − 3 ln L − 2 ≤ ln τ for L ≥ 3 (0.916·L − 3 ln L − 2 at ε = 1/5), and for every η > 0, ln τ ≥ (ln(1/(2ε)) − η)·L for all large L | `lntau_simple`, `lntau_rate`; (1 + L/4)(4 ln 2 + 2L² ln(1/q)) ≤ e²L³: `log_terms_le` | `GumpMath/RowLifeCor.lean` | yes (`ref-rowlife`; rational densities, D1) |
| From the full line, E T ≥ (2ε)^{−L}/(8(1 + L/4)) (Theorem 1's last clause), L ≥ 3 | `surv_full_le`, `ET_full_ge`, `surv_full_eq` | `GumpMath/RowLifeET.lean` | yes (`ref-rowlife`) |
| **Oriented site percolation on a cylinder, any row law** with P(O misses S) ≤ ε^\|S\| (the paper's "remark on generality", Corollary 7's comparison process): from the full row, P(alive at t, empty at t + 1) ≤ (2ε)^N(1 + N/4), ε ≤ 1/5 | `osp_hyps`, `osp_peierls`; Corollary 7's residue-class step and threshold 1/125 for this chain: `I_of_classes`, `osp_cor7` | `GumpMath/RowLifeOSP.lean` | yes (`ref-rowlife`: the comparison chain only, as the row says) |
| **The quasi-stationary law is unique** and positive, for the line and for the row (Lemma 5 (a), (b) and `one_class`), 0 < ρ1, ρ2 < 1 | `full_to_all`, `line_qsd_unique`; the same for the row: `fullR_to_all`, `row_qsd_unique` | `GumpMath/RowLifeUnique.lean`, `RowLifeKagomeUnique.lean` | yes (`ref-rowlife`: absolute uniqueness) |
| **Theorem 2: the kagome row over gump's real shared coins** (pairs of cells of one cube share a coin): the row as a skin and Lemma 1 against `Gump.step`; independence of the pairs; identity (0); if ε̃ = (1 − 2ρ1²ρ2 + ρ1³ρ2²)^{1/2} ≤ 1/5, P(alive at t, dead at t + 1) ≤ (2ε̃)^L(1 + L/4) at every t; and **Theorem 2 as stated**: for every even L ≥ 4 and every quasi-stationary law, L·ln(1/(2ε̃)) − ln(1 + L/4) − ln(4 ln 2 + 2L² ln(1/q)) ≤ ln τ ≤ L·ln(1/β) | `Row.row`, `row_step_Y`, `row_step_X`, `coinR_inj`, `blocks`, `block_E`, `rowR_dead_le`, `prod_Ek_le`, `row_hyps`, `row_peierls2`, `reach_fullR`, `lntau_row`; Lemma 1, (D), (O) through `Skin.next`: `rowR_next`, `rowR_dry`, `rowR_open`; Theorem 1′ (i)–(iii) for the row: `dead_leR`, `lam_pow_geR`, `hazard_geR`, `lntau_of_deadR` | `GumpMath/RowLifeKagome.lean`, `RowLifeKagomeH.lean`, `RowLifeKagomeMain.lean`, `RowLifeKagomeQSD.lean` | yes (`ref-rowlife`; rational densities, D1; D2: the third face of each cube in the layer is held dead) |

### What is not proved (as of 2026-12-02; the list of 2026-11-24, with that day's and this day's changes marked)

- **The price per cell.** The limit of ln τ/A is proved to exist only under hypotheses (gluing inequalities with
  defects, `price_exists_of_sub`; or pointwise convergence of the per-cell tilted energy, `price_of_pointwise`); no
  gluing inequality is known for the surrogate. ~~**No lower bound** ln τ ≥ c·A (B2 of `THEOREMS.md`) for any infinite
  family~~ **(2026-12-02) The first lower bounds are proved, for one-row faces only**: the line and the kagome row of
  gump's own rule over coins, ln τ ≥ c·L − O(ln L) for every L, at coin densities with ρ1²ρ2 ≥ 4/5 (≥ 0.793 with
  `lntau_wide`) on the line and ε̃ ≤ 1/5 (ρ ≥ 0.9647 at equal densities) on the row (`lntau_paper`, `lntau_row`,
  `lntau_rate`; table above). For every face with more than two in-layer neighbours per cell there is still no lower
  bound, and the upper bounds above are all there is, well above the truth.
- **(2026-12-02) Any face with six in-layer neighbours per cell**, in Lean or on paper: no ln τ ≥ c·A and no
  ln τ ≥ c·L for any family of hull faces, wrapped faces or tubes, of gump or of the surrogate. The obstacles are
  facts, refereed on paper (`research/blast/ref-b2/REVIEW.md`) and not in Lean: every one-step comparison that
  certifies its own dead neighbours is subcritical on such a face at every coin density (`b2free` Proposition 6); return
  sets with bounded look-ahead, frequency sets and product test functions cannot give an area law (`b2drift` N1–N3);
  the tube's bound reduces to a finite game statement S (`b2tube` Theorem R, threshold 1/9 by Theorem B*, 0.135 by the
  unrefereed computer certificate B**), and no exactly solvable block (12, 18, 24 cells) satisfies S at any coin
  density scanned (`b2tube/PROOF2.md`, unrefereed beyond Lemma M and B*; at 24 cells by upper bounds, not a proof).
- **(2026-12-02) Gump's densities.** The row theorems need coin densities near 0.93 or above; at gump's 0.42–0.44 the
  line and the row die in O(1) generations (ln τ = 0.423 and 0.495 for L = 8 … 12, `b2free` claim 6 [measured]).
- **(2026-12-02) Irrational densities, and the row without its wall.** The RowLife theorems take rational ρ1, ρ2 only
  (`ref-rowlife` D1); no monotonicity or continuity in ρ is proved that would reach the rest. Theorem 2's row holds
  the third face of each cube dead (D2); whether the row with that face free under gump's rule still lives
  exponentially long is not known.
- **(2026-12-02) Corollary 7 of `b2free/PROOF.md` for arbitrary processes.** Formalised: its comparison process for
  any row law (`osp_peierls`) and its residue-class step and threshold (`I_of_classes`, `osp_cor7`). Missing: the
  domination of an arbitrary process by that comparison process (a coupling on path space) and the mean
  (5/2)^N/(8(1 + N/4)). The RowLife theorems are on the one-period quotient, not on the oracle's array torus
  (where L = 4 is not even realised, `ref-b2` F1).
- **(2026-12-02) The skin chain as measured, and its rate beyond the certified cases.** `ofHull R d` is not the hull chain behind the skin-depth
  measurements (its rim is coins and it has no other face; `ref-skin` D1); the measured chains A and B are not defined
  in Lean. λ < 1 for the chain killed at "face dead or deaf" is not proved on any hull skin (`ofHull 5 4` has 78 real
  cells, beyond enumeration), nor for the firewall chain on any wrapped face but the thinnest; on hull skins the
  firewall chain has λ = 1 for every odd R ≥ 5 at d = 4 (`ofHull4_fw_lambda_one`).
- ~~Uniqueness on hull faces beyond R = 13~~ **proved after the integration**: `HullGen.hull_lemma0` gives `Lemma0F (hull R)`
  for every R with A > 0 by a general argument, so `hull_full_every` has no hypothesis, and `rot_aut`, `refl_aut` give the
  triangle's symmetries for every R (table "Added after the integration" above; refereed, `ref-chain` fifth review).
  Uniqueness on strips is not proved.
- **λ intervals beyond the five 9-cell faces.** The 12-cell certificate was generated (with the 48-element symmetry
  reduction, `DiceSym.lean`) but its build was killed at 12 GB in one declaration and ran over 25 minutes split; it is
  not committed. 15 and 18 cells need the transfer product of `qsd.c` with a correctness proof, not written.
- ~~The meetings of signals~~ **proved after the integration** (`run_or_far`, `Signals.pair_run`, `meet_U_K0`, `meet_UH`,
  `meet_EH`, `meet_EK`; table above; refereed, `ref-tape` fourth review). Still not covered: same-direction pairs, the K3
  meetings, fronts at other placements (they follow from `pair_shift` but are not stated). When this list was first
  written the entry read: (§31; REVIEW-signals-6 §3): they need a superposition lemma for two far-apart signals
  and outcome runs wider than the 64-box (the 128-box of `CallBox` or a moving window). Also not covered: the finite
  cell during a call, other seed places, "at no earlier generation" for the call law; that the nine signals are all
  of the train's rigid signals is not claimed.
- **That the surrogate is gump.** `Face.P` gives each cell private coins; gump over coins on its own cells beneath
  shares each coin between face cells. From the full R = 3 hull face the one-step laws differ by total variation
  0.33 (`ref-dice`, defect 5, measured exactly), and 12 of the 15 cells beneath that face lie on the hull's other
  faces. Every Dice and Link theorem is about the surrogate. ~~Every lifetime theorem here is about the surrogate.~~
  Since 2026-12-02 the Skin and RowLife theorems are about gump's own rule over coins, and `pd_eq_faceP2`
  (`SkinMarg2.lean`) proves that the dice arm's certified 9-cell chains are the product of the one-cell marginals of
  gump's one-layer skin; the skin's own joint law differs (`hull1_ne`, `torus1_ne`).
- (SSM), the hypothesis of Theorem 3, is not proved (the chain agent's judgment, with reasons, is that it is false as
  stated: `notes/chain.md`). From 2026-11-18 and still open: T5 on tori; that 36 is the least two-layer sealed set;
  `gumpcheck`'s file parsing and printing.

**Is the Lean rule gump?** A proof in Lean is about Lean's definition of the rule. Two ties to the ground truth,
both run by `check.sh` [measured]:
- `gumpcheck cube` runs the Lean rule on the 2012 closed-cube seeds and prints the logs in `reference/golden/`
  line for line: sides 8, 9, 10, and side 11 through its 4,218 generations.
- `gumpcheck states` compares the Lean stepper with `reference/oracle.py` state for state: three soups, 60
  generations each, no mismatch; with one cell of one generation moved, it fails at that generation.
The stepper (`Gump/Finite.lean`) evaluates `Gump.step` itself, and **`stepFin_config` proves it equal to `step`**
(n steps equal to `run`), so what `gumpcheck` computes is the function the theorems are about; its file parsing
and printing are not proved. A wider differential test, `sh research/blast/lean/difftest.sh` (6 minutes) [measured]:
9,442 generations against the oracle with no mismatch, on every one of the 2^13 states of a cell and its twelve
neighbours for each orientation, 238 soups over nine densities, catalogued objects (a still life, two oscillators,
wire C, the rake gun), and the oracle's torus at seven sizes; 15 mutants of the rule (offsets, birth and survival
sets, parity tests) are each caught.

`STATEMENTS.md` (written by `statements.py`; 205 rows on 2026-11-24, 381 on 2026-12-02) puts each headline theorem's Lean statement,
verbatim, next to the sentence it is meant to be and says where the two differ in strength. `check.sh` fails if it is
stale (`python3 statements.py --check`: writes nothing, exits 1 on any difference; a referee had found it stale and
the check silent). Several proofs use `decide +kernel` (the kernel evaluates a decision procedure; no axiom is
added): `hex_check`, `cube_still`, an example in `Bits.lean`, the four `Signals` theorems, every census theorem, and
since 2026-11-24 every base run of the catalogue laws and every certificate of the Dice and Link modules. Nothing in
either package uses `native_decide`; there is no `*Native.lean` file.

**Refereed on 2026-11-24** (`research/blast/ref-lean/REVIEW.md`; the statements of 2026-11-18, not the proofs and
not the later files). No theorem broken: of the 50 rows, 36 say the same as their source, 7 say more and 7 say
less (three acknowledged; four T5 rows that did not say "no tori" and now do). Its own tests from the oracle
found no disagreement (55 checks), `collectAxioms` on all 1,782 core and 86 Mathlib constants found nothing
beyond the standard three, and a clean clone builds and passes. **What it did break was `check.sh`**: three of
its four comparisons with the oracle sat behind pipes and could not fail it, it did not run on a fresh clone,
and `gumpcheck states` passed on files that compared nothing. All three are repaired (the attacks are in
`research/blast/ref-lean/attack_gumpcheck.sh`).

Three more referees read the day's new files, each with its own code from `reference/oracle.py`:
- **`ref-tape`** (`research/blast/ref-tape/REVIEW.md`, three reviews, at 6be19d4, ba36f77, 40520c7). No theorem
  broken; the Lean objects are the catalogue's cell for cell; the laws hold on the oracle beyond the base cases, with
  their sharp boundaries; no axiom beyond the three in 3,556 constants. Defects and repairs: D1 `clock_every_length`
  is an existential that two short clocks side by side satisfy for N = 7 (repaired: `clockOf_period` names the
  object, the row says "less"); D2 `STATEMENTS.md` stale and `check.sh` blind to it (repaired: regenerated, and
  `statements.py --check` in `check.sh`); D3 three stale passages (repaired). The third review found one slip of
  prose: the odd-N base times of `lit_first` are 4, 8, 12, 16 in Lean's `Xb` convention (11, 15, 19, 23 counted
  from X0); corrected in the row and in `notes/tape.md`, still in the header comment of `Gump/ClockLitFirst.lean`.
  Not checked by it: the internal steps of the zone and base checks (`zonesLit_ok`, `smallOK_ok`, `oddCheck_ok`,
  `baseLitCheck_ok`, the readers' zone checks, the divider's `S`), the tape agent's scripts, sizes beyond N = 30
  and words beyond eight random words of 64 letters, `local_union`'s internal steps, k beyond 20 for the call law.
- **`ref-dice`** (`research/blast/ref-dice/REVIEW.md`, two reviews, at a65957b and 6f70d2d). Could not break the Dice
  modules: `Face.P` equals its own kernel on all 1,310,720 entries of the five 9-cell faces, its exact λ lie inside
  every certified interval, the checkers reject perturbed certificates. Defects and repairs: (1) the lemma cited for
  E_μT = 1/(1 − λ) did not exist (the referee proved it, `ref-dice/QsdSurvival.lean`; adopted as `DiceMean.lean`);
  (2) the bust share was the death flux's only through prose (now the theorem `flux_share`); (3) a reversed sentence
  in the notes (corrected); (4) the `hull3_lifetime` row overstated (it pins the decay rate, with constants 1384
  against a true 1.63; the row says so); (5) the surrogate is gump over *private* coins (said in the notes; total
  variation 0.33 from gump over shared coins); (6) `DiceSym` had no client in the Dice modules (said). Second review:
  no defect in the statements; two text slips (the `DiceBound3` header, the `torus113_bust_flux` row's 0.152, which
  is the hull's: on that torus from state 73 the share of all deaths is 0.934), corrected on 2026-11-24 by the
  integration. Not checked by it: no rebuild (the kernel checks are taken from the built oleans), no 12-cell or
  larger certificate, the agent's Python, `DiceMean.lean`.
- **`ref-chain`** (`research/blast/ref-chain/REVIEW.md`, three reviews, up to 55cf4a5). Proofs sound, hygiene clean,
  no number broke; the wrapped-face statements say what the source says, on a layer model confirmed against the
  oracle. Defects (first review) and repairs (f32bb82): D1 `bit_surrogate`'s local factorisation was existential, so
  "ln τ = Σ c_i" could hold with all prices but one zero (the factor is now named); D2 "some QSD" admitted the λ = 0
  point mass with ln τ = 0 (now `IsDominantQSD`); D3 |T| = HD unproved (`torus_card`); D4 `price_of_pointwise` asked
  convergence at the jump point itself (`price_of_ae`, the referee's, taken over); D5 the notes' list of the source's
  gaps overstated (corrected: none is a gap in the mathematics); D6 `lifetime_from_bounds` conditional on r < 1
  (`lifetime_from_bounds_K`); D7 rows (corrected; `kagome_sharp_bound` added). Second review: D1–D7 closed in the
  statements, the Link theorems say what their rows say about `Face.P` itself. Third review: clean; the generators
  rewrite the committed modules byte for byte. Not checked by it: the 19th digit of the λ intervals, a full kernel
  re-run of a reachability certificate (memory), `CellsOK` beyond 108 cells, tori above 12 cells for prices,
  `DiceMean.lean`. Fourth review (`LinkHull`, `LinkFaceAut`, `LinkHullCert` up to 5e8aa76, and `DiceMean`): clean.
  `Lemma0F` is true on every face checked and slightly stronger than uniqueness needs; false on a face where the law
  is not unique (`two_not_lemma0`). Not checked by it: prices on hull 5 (18 cells) and larger, `Lemma0F (hull R)` for
  R ≥ 15 (nobody claims it), `lntau_le_hull_all` (the dice referee's second review covers it), the rebuilt
  `LinkHullCert.olean` (it re-elaborated the source).

**Refereed on 2026-12-02** (`research/blast/ref-skin/REVIEW.md`: the Skin modules at d353469, the successor's at
2ceef39 and db46bdc, the axioms of all 31 Skin modules at 15bd178; everything rebuilt from `reference/oracle.py` and
the prose of `notes/skin.md`, the agents' Python not run). **No theorem broken; the Lean skin is gump's rule.** P is
`Gump.step` on `cfg x ω`: 38,880 (state, coin pattern) pairs, every pair of the four certified skins and 120 random
pairs on each of twelve larger skins, agree with `oracle.step` (a mutant with one doubled offset differs on 10,914);
every certified digit of the four rates and of the d = 4 firewall rate lies inside the referee's own 30-digit
computation; six corrupted certificates are rejected; 1,805 constants use no axiom beyond the standard three, and no
`sorry` or `native_decide` appears. Defects, ranked by the referee:
- **D1 (major, hull faces): `ofHull R d` is not the hull chain that was measured.** It makes every hull cell at depth
  d and d + 1 under the watched face a coin, rim included, and has no other face; the measured chains (`density/`,
  columns A and B) keep all eight faces real. Run by the referee, the Lean hull skin lives like gump at d = 4
  (−0.021 ± 0.011 at 45 cells, +0.041 ± 0.050 at 63) and unlike every measured chain at d ≤ 3 (−0.79, +0.21, +0.77
  against gump at d = 1, 2, 3, not monotone in d). A Lean rate for `ofHull R d` with d ≤ 3 must not be compared with
  the measured skin rows. `ofTorus` is the measured slab chain (identical neighbour lists under a lattice symmetry).
- **D2 (major, for the notes' reading): debris that no coin reaches does not need three dead layers.** The six faces
  of the cube at the hull's vertex (three cells in the face, three in the layer under it) are fixed by every coin
  pattern at d ≥ 4 and are reached from soups; so the notes' proposed repair (kill at "face dead or band dead", then
  λ < 1) is false on hull faces. Found independently by the successor (`SkinHullFrozen`, `SkinCorner`).
- D3 (minor): the ring theorem is about one state ("ring alive, every other real cell dead"); with random cells
  beneath, the ring was intact in 0 to 1 of 40 runs. D4 (minor): even R and degenerate tori give empty skins, so those
  instances are vacuous; at λ = 1 the point mass on the ring is a quasi-stationary law with Lean's `lifetime` = 0, so
  the ring row's "E T = ∞" in `statements_skin.json` is prose; the OneClass rows' word "upstream" is a slip. Neither
  row was corrected by the time of this integration. D5 (hygiene): two `.olean` files older than their sources; the
  committed sources re-check from scratch.
- **D6 (major, a defect of the measuring code, not of Lean): `research/blast/density/slab.c` has no guard against
  frozen lanes**, so the 45-cell wrapped-face rows of 2026-11-24 count exposure of lanes that never die. With the face
  guard the hull code uses, skin − gump at 45 cells is +0.245 (three real layers), +0.075 (four), +0.025 (five),
  against the +0.150, +0.003, −0.016 reported then; the 63-cell rows hold no frozen lane and stand
  (`research/blast/REPORT.md`, entry of 2026-12-02).
Not checked by it: D1 at 63 cells for d ≤ 3 and at other sizes; coin-proof oscillators; a kernel proof of D2 beyond
R = 5 (`SkinCorner` has it at d = 4); the proofs of `SkinMarg` and `SkinDeaf` (statements read only); that `red` is
the quotient in general; `ChainExist.lean` (refereed in `ref-chain/`).

**The RowLife modules** (`research/blast/ref-rowlife/REVIEW.md`, at 200fc4c; the files and their import closure
unchanged since; every script written from `reference/oracle.py` and the definitions). **No theorem broken.** The
objects are the paper's in the one-period quotient: Lean's cell lists, neighbours through `red` and full `next` tables
(line L ≤ 3, row N ≤ 2) equal the oracle's, and the closed form of Lemma 1 equals `oracle.step` exhaustively at
L ≤ 4, N ≤ 2 and on 3,000 random pairs up to L = 12, N = 6 (negative controls fail); every bound holds on exact chains
for L ≤ 12 at fifteen densities, far from binding; uniqueness is absolute; 879 constants use no axiom beyond the
standard three; the 77 names of `AxiomsRowLife.lean` and the 77 rows are the same set. Defects:
- **D1 (scope): every theorem is for rational densities only** (`Skin.P` takes biases in ℚ). The paper's own example
  ρ1 = ρ2 = (4/5)^{1/3} is not an instance of `lntau_paper`, and the rows of `lntau_paper` and `lntau_row` say "Same
  statement" without the restriction.
- **D2 (interpretation of Theorem 2): the row is gump's rule on a vessel with a dead wall that gump's rule would
  break.** The third face of each cube in the layer is held dead; gump's own step would make it alive whenever its
  four vessel neighbours are (5.58 of the 6 such cells per generation at N = 6, ρ = 0.965), and alive it would break
  Lemma 1. The line has no such wall (no outside cell has more than two vessel neighbours). The mathematics is
  unaffected; the rows and notes should say so.
- D3 (stale row): the `lntau_tenth` row says the paper's other rates are not instantiated; they are.
The repairs D1–D3 are wording in `statements_rowlife.json` and `notes/rowlife.md`; they were not made by the time of
this integration (the integrator may not edit those files). Not checked by it: the internal definitions of the
Peierls induction, `check.sh` (run by the integration above), numbers beyond L = 12, Corollary 7 and Proposition 6
(not formalised), and whether the row with the wall removed still lives exponentially long.

Not checked: the proofs are the kernel's. Every file of 2026-11-24 has been read by a referee. Nobody has checked these statements against the sources but their authors, the PI and the referees
named above. `set36` was found by a fresh SAT run; `ref-lean` compared it with `sealed.py minsat 2 7 36`'s set: the same up to the slab's
symmetries and even in-layer translations (`ref-lean/set36_compare.py`), not checked literally cell for cell.

## The climb

Each line is a goal at full size with a first move. Difficulty is a fact to be found out, not a reason to choose a
smaller goal; where a tool is missing from Lean's libraries, building it is part of the work.

1. **The rest of the structure theory.** Done on 2026-11-18: T6 in full, T5 on finite vessels, eventual periodicity,
   no spaceships, the speed limit, the symmetries, the stepper's correctness. Open: T5 on tori and the uncapped rule
   with its Goles–Olivos theorem; that 36 is the least two-layer sealed set; the torus clause of Theorem 3 on the
   torus itself; whether a set sealed in a thick slab can be bounded along a non-generic in-plane direction;
   `research/theory/thickness.md` §4 (thin slabs cannot sustain chaos: the percolation step).
2. **A certified census.** Still lifes, oscillators and sealed sets in bounded windows, found by SAT or search
   outside Lean and certified inside it (`decide`, `bv_decide` with its checked certificates). First move: the
   six faces of a cube are a still life; the 6-cell hexagon ring is sealed in one layer; the 36-cell set in two.
2b. **The catalogue's "for every N" laws as theorems** (proposed by the lead on pull request 39, with where each is
   stated most exactly; "a finite set of base runs plus an induction"). In the lead's order: (1) the tape theorem,
   `research/signals/README.md` §10; (2) a clock of every length, §11, `research/signals/prove_clock.py`; (3) the
   gun's line, period exactly 4 from generation 2N for every N ≥ 2, §21, `prove_line.py`, `prove_beam.py`; (4) nine
   rigid signals on the rake train, §30–35; (5) the unzip law, `research/signals/push8/README.md`,
   `prove_unzip8.py`, with `research/audit/REVIEW-signals-8.md` read first; (6) the call law,
   `research/audit/REVIEW-signals-9.md` §3, `research/audit/signals9/proof9.py`, which no referee has read: a
   formal proof would be its first. Objects are cell lists in `research/signals/objects/` and `push8/`, `push9/`.
   Foothold: `Signals.lineC_N_period_four` for N = 2, 3, 12, 13 and `Bits.oscCert_spec`; base runs of a few hundred
   cells are within the kernel's reach. Statements quantify over the whole lattice with finite support. If a base
   run is too long for the kernel, `native_decide` for base runs only, in a separate tier of the axioms table, each
   such run also in the differential test. First move: the tape theorem, then the gluing induction for (3).
   **Done on 2026-11-24, all six, in the kernel tier with no `native_decide`:** the tape theorem, the gun's line
   (preperiod exactly 2N), the clock of every length and from a single cell (exact period 4N + 2, entry exactly at
   N − 2), the nine signals, the unzip law in the review's sharp form (by a new argument, not the source's seam
   path), the call law whole (both parts, with a second bit box); and beyond the list the two readers, the beam and
   the divider. Open: the meetings of signals (§31: a superposition lemma for two far-apart signals, and outcome
   runs wider than the 64-box); the finite cell during a call; the divider for N = 3 … 7 (the oracle obeys the law
   there; the induction's base starts at 8).
3. **Finite vessels as Markov chains, with certified rates.** The dice surrogate and the noisy hull are finite
   chains with honest randomness. For a non-negative matrix Q and a positive vector v, Qv ≤ λv entrywise gives
   survival ≤ C·λᵗ, and Qv ≥ λv gives survival ≥ c·λᵗ: two inductions, no spectral theory. So a vector computed
   outside Lean certifies a two-sided bound on a death rate inside it, in exact rational arithmetic. First move: the 9-cell hull triangle of the
   one-layer dice surrogate, its rate in a proved interval set beside the exactly solved value (ln τ =
   2.4837157463, reproduced by the outside audit): the first theorem in the repository about a lifetime.
   **Done on 2026-11-24:** that theorem (`hull3_tau`, λ to 19 digits, ln τ in (2.4837157463, 2.4837157464)) and four
   more 9-cell faces. Next: 12 cells (the certificate exists; its symmetry check is the cost: check invariance under
   two or three generators rather than all 48 automorphisms), then the transfer product of `qsd.c` with its
   correctness proof for 15 and 18 cells, then the noisy hull.
4. **The blast's theorems** (`rigour/THEOREMS.md`): Lemma 0, Theorem 1 (ln τ ≤ 2.509·A), the tilt identity,
   Lemma R, the seam identity, and Theorem 3 with its hypothesis proved or refuted rather than assumed.
   **Done on 2026-11-24** on an abstract killed chain and then for `Face.P` itself: the tilt identity on every face;
   Theorem 1 at 2.51·A everywhere, 2.2165·A on every hull face, 2.2412·A and 1.9228·A on every wrapped face; Lemma 0
   with its geometry and one price per orientation on every wrapped face; on hull faces under `Lemma0F`,
   kernel-checked to R = 13; Lemma R; the seam identity (its modelling step a hypothesis); Theorem 3 as an
   implication, and a weaker hypothesis (pointwise convergence of the per-cell tilted energy) proved sufficient.
   Open: ~~`Lemma0F (hull R)` for every R (the certificate's construction is uniform in R; its formalisation is the
   next move)~~ (proved later on 2026-11-24, `hull_full_every`), Lemma 0 on strips, and (SSM) itself.
5. **Both exits as theorems.** That a wrapped face of the surrogate dies by the bust and a rimmed one by the fade
   is measured and exactly computed at small sizes. Prove it for all sizes: a lower bound on the bust's share on
   wrapped faces, an upper bound on rimmed ones.
   **Done on 2026-11-24 at 9 cells:** the bust carries 0.936852–0.936853 of the death flux on the torus (1,1),(0,3)
   and 0.017017–0.017018 on the hull triangle (`torus113_bust_flux`, `hull3_bust_flux`). All sizes: open.
6. **The price.** A proved interval for the cost per cell of a face's death, first for the surrogate (the limit
   exists by Theorem 2's local sum; pin it between certified bounds from finite strips), then for gump under
   noise at depth, then with the noise taken to zero.
   **State on 2026-11-24:** upper bounds only (Theorem 1's constants, all well above the truth); the limit exists
   under gluing inequalities with defects (`price_exists_of_sub`, `price_interval`) or under pointwise convergence of
   the tilted energy (`price_of_pointwise`), and no gluing inequality is known for the surrogate; the lower bound B2
   is open for every density. The surrogate of these theorems gives each cell private coins: it is not gump over
   shared coins (total variation 0.33 in one step from the full 9-cell hull face, `ref-dice`).
   **State on 2026-12-02:** gump's own rule is now in the lifetime theorems. The skin chain (d real layers of
   `Gump.step` over fresh coins) is defined, refereed as gump's rule, and has four certified rates and the d = 4
   firewall rate on small skins; on hull skins its dominant λ is 1 from depth four on (a ring, the vertex cube). The
   first lower bounds are kernel-checked, for one-row faces at rational coin densities near 0.93 and above
   (`lntau_paper`, `lntau_row`; refereed by `ref-rowlife`). The obstacle to the next step, a face with six in-layer neighbours per cell, is stated in "What is not
   proved" as facts proved on paper: one-step comparisons are subcritical there at every density, and the tube's bound
   reduces to a finite game that no exactly solvable block satisfies at any density scanned.
7. **The summit.** The face law for gump with its constant, and why a hull face and a wrapped face pay different
   prices at the sizes measured, as theorems.

## For a contributing agent

Pick a line above, or add one that is larger. State the theorem in Lean first, in the terms of `Gump/Basic.lean`,
and get the statement read by someone else before proving it. A result counts when `check.sh` passes: no
`sorry`, no `native_decide` unless the README says where and why, axioms printed in `Axioms.lean`. Say what was
not checked. If the libraries lack what the proof needs, write it.
