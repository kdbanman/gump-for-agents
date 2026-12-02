# Lean statements against their sources

Written by `python3 research/blast/lean/statements.py`; the Lean statements are copied from the files by the
script. A = `docs/AUTOMATON.md` §3; Th = `research/theory/thickness.md` §2. Every theorem here is in `Axioms.lean`
and `check.sh` fails if any rests on more than `propext`, `Classical.choice`, `Quot.sound`.

## Definitions against the oracle

### `mem_offsets_iff` (`Gump/Spec.lean`)

```lean
theorem mem_offsets_iff (a : Axis) (o : Pt) : o ∈ offsets a ↔ (o.get a = 0 ∧ (o.get a.others.1).natAbs = 2 ∧ (o.get a.others.2).natAbs = 2) ∨ ((o.get a).natAbs = 1 ∧ (((o.get a.others.1).natAbs = 1 ∧ o.get a.others.2 = 0) ∨ (o.get a.others.1 = 0 ∧ (o.get a.others.2).natAbs = 1)))
```

- **Meant to be:** A §2 and `reference/oracle.py` `offsets`: the 4 coplanar faces at ±2e_b ± 2e_c and the 8 perpendicular faces at ±e_a ± e_b, ±e_a ± e_c.
- **Difference:** Same.

### `isCell_iff` (`Gump/Spec.lean`)

```lean
theorem isCell_iff (p : Pt) : p.isCell = true ↔ ∃ a : Axis, p.get a % 2 = 1 ∧ p.get a.others.1 % 2 = 0 ∧ p.get a.others.2 % 2 = 0
```

- **Meant to be:** A §1: exactly one odd coordinate; `oracle.py` `masks`.
- **Difference:** Same.

### `rule_iff` (`Gump/Spec.lean`)

```lean
theorem rule_iff (alive : Bool) (n : Nat) : rule alive n = true ↔ (alive = false ∧ (n = 4 ∨ n = 5)) ∨ (alive = true ∧ (n = 3 ∨ n = 4 ∨ n = 5))
```

- **Meant to be:** A §2: a dead cell becomes live iff n ∈ {4,5}; a live cell stays live iff n ∈ {3,4,5}.
- **Difference:** Same.

### `nbrs_isCell` (`Gump/Spec.lean`)

```lean
theorem nbrs_isCell (p : Pt) (h : p.isCell = true) : ∀ q ∈ nbrs p, q.isCell = true
```

- **Meant to be:** (implicit in A §2) neighbours of a face are faces.
- **Difference:** Same.

## T1 to T4 and the hull

### `layer_histogram` (`Gump/Layers.lean`)

```lean
theorem layer_histogram (a : Axis) (d : Diag) : [-4, -2, 0, 2, 4].map (fun v => ((offsets a).map d.dot).count v) = [1, 2, 6, 2, 1]
```

- **Meant to be:** A, T1: for every cell and every d, its 12 neighbours are distributed over layers as Δs = −4: 1, −2: 2, 0: 6, +2: 2, +4: 1.
- **Difference:** Same (a statement about the offsets, for each orientation and diagonal).

### `Sealed.run_dead` (`Gump/Sealed.lean`)

```lean
theorem Sealed.run_dead {S : Pt → Bool} (hS : Sealed S) {c : Config} (hc : DeadOn c S) : ∀ n, DeadOn (run c n) S
```

- **Meant to be:** A, T6: a dead sealed set stays dead whatever happens elsewhere.
- **Difference:** Same. `Sealed` is defined on all points of Z³, cells or not.

### `Sealed.union` (`Gump/Sealed.lean`)

```lean
theorem Sealed.union {S T : Pt → Bool} (hS : Sealed S) (hT : Sealed T) : Sealed (fun p => S p || T p)
```

- **Meant to be:** A, T6: unions of sealed sets are sealed.
- **Difference:** Same, for two sets.

### `confinement` (`Gump/Sealed.lean`)

```lean
theorem confinement (d : Diag) (C : Int) (c : Config) (h : ∀ p, C < d.dot p → c p = false) : ∀ n p, C < d.dot p → run c n p = false
```

- **Meant to be:** A, T2: if every cell with s > C is dead, that stays true forever.
- **Difference:** Stronger: C is any integer, not only a lattice level.

### `hull` (`Gump/Sealed.lean`)

```lean
theorem hull (C : Diag → Int) (c : Config) (h : ∀ p, c p = true → ∀ d, d.dot p ≤ C d) : ∀ n p, run c n p = true → ∀ d, d.dot p ≤ C d
```

- **Meant to be:** A, T2: any finite pattern stays forever inside its diagonal hull, and the hull can only shrink.
- **Difference:** Stated for any intersection of half-spaces d·p ≤ C d that contains the pattern; finiteness is not needed.

### `firewall` (`Gump/Sealed.lean`)

```lean
theorem firewall (d : Diag) (C : Int) (c : Config) (h : ∀ p, C < d.dot p → d.dot p ≤ C + 6 → c p = false) : ∀ n p, C < d.dot p → d.dot p ≤ C + 6 → run c n p = false
```

- **Meant to be:** A, T3: if three consecutive layers C+2, C+4, C+6 are all dead, they stay dead forever.
- **Difference:** Stronger in the band (C < s ≤ C + 6 for any integer C); it holds for every configuration of the lattice, infinite ones included. The source adds "applies to toroidal patterns too": that is not stated as a theorem; it follows for even H from this row applied to the periodic lift (`Torus.lift_trun`).

### `firewall_separates` (`Gump/Sealed.lean`)

```lean
theorem firewall_separates (d : Diag) (C : Int) (c c' : Config) (hc : DeadOn c (band d C)) (hc' : DeadOn c' (band d C)) (hag : ∀ p, d.dot p ≤ C → c p = c' p) : ∀ n p, d.dot p ≤ C → run c n p = run c' n p
```

- **Meant to be:** A, T3: the two sides never influence each other again.
- **Difference:** Stated for the side below the band; the other side is the same theorem for the opposite diagonal.

### `slab_closed` (`Gump/Sealed.lean`)

```lean
theorem slab_closed (d : Diag) (A B : Int) (c : Config) (h : ∀ p, c p = true → A ≤ d.dot p ∧ d.dot p ≤ B) : ∀ n p, run c n p = true → A ≤ d.dot p ∧ d.dot p ≤ B
```

- **Meant to be:** A, T4: a pattern contained in m consecutive layers stays in those layers.
- **Difference:** Same, for any integers A ≤ s ≤ B.

## The bridge: the stepper, symmetries, finite seeds

### `nbrs_symm` (`Gump/Symm.lean`)

```lean
theorem nbrs_symm {p q : Pt} (hp : p.isCell = true) (hq : q.isCell = true) : q ∈ nbrs p ↔ p ∈ nbrs q
```

- **Meant to be:** (used by T5 and by the stepper) the neighbourhood is symmetric.
- **Difference:** For cells; `nbrs_not_symm_off_cells` shows the hypothesis is needed.

### `stepFin_config` (`Gump/FiniteCorrect.lean`)

```lean
theorem stepFin_config (live : Pattern) : (stepFin live).config = step live.config
```

- **Meant to be:** (the tie to the running automaton) the executable stepper misses no birth.
- **Difference:** Equal to `step` as functions, with no hypothesis on the pattern.

### `runFin_config` (`Gump/FiniteCorrect.lean`)

```lean
theorem runFin_config (live : Pattern) : ∀ n, (runFin live n).config = run live.config n
```

- **Meant to be:** the same for n generations.
- **Difference:** Same.

### `symmetry_preserved` (`Gump/Equivariance.lean`)

```lean
theorem symmetry_preserved (g : Sym) {v : Pt} (hv : v.even) (c : Config) (h : ∀ p, c (g.act v p) = c p) : ∀ n p, run c n (g.act v p) = run c n p
```

- **Meant to be:** A §2: the dynamics is invariant under translations by cube steps × O_h; a seed's symmetry is preserved forever.
- **Difference:** Every one of the 48 × even translations commutes with the dynamics. That these are all the symmetries of the lattice is not proved.

### `finite_eventually_periodic` (`Gump/Periodic.lean`)

```lean
theorem finite_eventually_periodic (c : Config) (L : List Pt) (hL : ∀ p, c p = true → p ∈ L) : ∃ μ T, 0 < T ∧ ∀ n, μ ≤ n → run c (n + T) = run c n
```

- **Meant to be:** A, T2 consequences: every finite seed is eventually periodic.
- **Difference:** Same; `eventually_periodic` adds the bound μ + T ≤ 2^N + 1 with N the number of hull cells.

### `no_spaceship` (`Gump/Periodic.lean`)

```lean
theorem no_spaceship (c : Config) (L : List Pt) (hL : ∀ p, c p = true → p ∈ L) (hne : ∃ p, c p = true) (T : Nat) (v : Pt) (h : ∀ p, c p = true → run c T (p + v) = true) : v = ⟨0, 0, 0⟩
```

- **Meant to be:** A, T2 consequences: no spaceships.
- **Difference:** Stronger: a later generation need only contain a translate of the seed.

### `light_cone` (`Gump/Speed.lean`)

```lean
theorem light_cone {c c' : Config} {p : Pt} : ∀ n r, (∀ q, Near (r + 2 * n) p q → c q = c' q) → ∀ q, Near r p q → run c n q = run c' n q
```

- **Meant to be:** A, speed limit: information moves at most 2 doubled units per generation in max-norm.
- **Difference:** Same; `speed_two_attained` shows the bound is reached in one generation. Tightness beyond one generation is not proved.

### `axis_halfspace_not_confining` (`Gump/Sharpness.lean`)

```lean
theorem axis_halfspace_not_confining : ¬ ∀ c : Config, (∀ p : Pt, 0 < p.x → c p = false) → ∀ p : Pt, 0 < p.x → step c p = false
```

- **Meant to be:** A, T2: axis-aligned half-spaces do not confine.
- **Difference:** One half-space (x > 0), with a witness.

### `two_layers_not_firewall` (`Gump/Sharpness.lean`)

```lean
theorem two_layers_not_firewall : ¬ ∀ c : Config, (∀ p : Pt, -1 < (⟨true, true, true⟩ : Diag).dot p → (⟨true, true, true⟩ : Diag).dot p ≤ 3 → c p = false) → ∀ p : Pt, -1 < (⟨true, true, true⟩ : Diag).dot p → (⟨true, true, true⟩ : Diag).dot p ≤ 3 → step c p = false
```

- **Meant to be:** A, T3: two dead layers are not enough.
- **Difference:** One diagonal and one level, with a four-cell witness.

### `cube_still` (`Gump/Certify.lean`)

```lean
theorem cube_still : run (lcfg [⟨1, 0, 0⟩, ⟨-1, 0, 0⟩, ⟨0, 1, 0⟩, ⟨0, -1, 0⟩, ⟨0, 0, 1⟩, ⟨0, 0, -1⟩]) 1 = lcfg [⟨1, 0, 0⟩, ⟨-1, 0, 0⟩, ⟨0, 1, 0⟩, ⟨0, -1, 0⟩, ⟨0, 0, 1⟩, ⟨0, 0, -1⟩]
```

- **Meant to be:** A: the 6 faces of a single cube are a still life.
- **Difference:** "Smallest" is not proved.

### `lift_tstep` (`Gump/Torus.lean`)

```lean
theorem lift_tstep (H : Nat) (hH : 0 < H) (heven : H % 2 = 0) (h : TState) : lift H (tstep H h) = step (lift H h)
```

- **Meant to be:** A §4: for even H the array-index torus is a proper torus.
- **Difference:** The oracle's torus step, transcribed, equals `step` on the periodic lift. Even H only; the odd-H seam is not modelled.

### `oscCert_spec` (`Gump/Bits.lean`)

```lean
theorem oscCert_spec (L : List Pt) (P : Nat) (h : oscCert L P = true) : 0 < P ∧ run (lcfg L) P = lcfg L ∧ ∀ k, 0 < k → k < P → run (lcfg L) k ≠ lcfg L
```

- **Meant to be:** (census) a cell list is an oscillator of exactly period P.
- **Difference:** A certificate the kernel evaluates; used for line-C and for the 1,307 catalogue objects.

## T5: the threshold lemma (Mathlib package)

### `energy_identity` (`mathlib/GumpMath/Threshold.lean`)

```lean
theorem energy_identity (hc : ∀ p, c p = true → p.isCell = true) (hV : ∀ t p, run c t p = true → p ∈ V) (t : ℕ) : F V c (t + 1) - F V c t = drive V c t - diss V c t
```

- **Meant to be:** A, T5: for gump ΔE = D − Q exactly.
- **Difference:** F = 2E, so drive and dissipation are doubled. The vessel is a finite set holding every live point of a run on the infinite lattice; tori are not covered.

### `energy_bounds` (`mathlib/GumpMath/Threshold.lean`)

```lean
theorem energy_bounds (hc : ∀ p, c p = true → p.isCell = true) (hV : ∀ t p, run c t p = true → p ∈ V) (t : ℕ) : -12 * (V.card : ℤ) ≤ F V c t ∧ F V c t ≤ 14 * V.card
```

- **Meant to be:** `research/theory/threshold.md`: −6N ≤ E ≤ 7N.
- **Difference:** Doubled. Says less than the source in one respect, like every T5 row here: the vessel is a finite set holding the run on the infinite lattice (a hull, or any region dead outside for ever); A, T5 also covers tori, which are not formalised.

### `period_two_of_no_O1` (`mathlib/GumpMath/Threshold.lean`)

```lean
theorem period_two_of_no_O1 (hc : ∀ p, c p = true → p.isCell = true) (hV : ∀ t p, run c t p = true → p ∈ V) (T : ℕ) (hO : ∀ t, T ≤ t → ∀ p, 6 ≤ count (run c (t + 1)) p → run c t p = false) : ∃ t₀, T ≤ t₀ ∧ t₀ ≤ T + 26 * V.card ∧ ∀ t, t₀ ≤ t → run c (t + 2) = run c t
```

- **Meant to be:** A, T5: an orbit with no such events from some time on has period ≤ 2 (reached within 26N + 1 further steps).
- **Difference:** The bound is 26N. "No such events" is the source's own condition, no O1 event (no overcrowded cell that was alive one generation earlier), which is weaker than no overcrowding. No tori (see `energy_bounds`).

### `oscillator_period_two` (`mathlib/GumpMath/Threshold.lean`)

```lean
theorem oscillator_period_two (hc : ∀ p, c p = true → p.isCell = true) (hV : ∀ t p, run c t p = true → p ∈ V) (μ P : ℕ) (hP : 0 < P) (hper : ∀ t, μ ≤ t → run c (t + P) = run c t) (hO : ∀ t, μ ≤ t → ∀ p, 6 ≤ count (run c (t + 1)) p → run c t p = false) : ∀ t, μ ≤ t → run c (t + 2) = run c t
```

- **Meant to be:** A, T5: every oscillator of period ≥ 3 has them.
- **Difference:** Contrapositive form: an eventually periodic orbit with no O1 events has period dividing 2. No tori.

### `budget` (`mathlib/GumpMath/Threshold.lean`)

```lean
theorem budget (hc : ∀ p, c p = true → p.isCell = true) (hV : ∀ t p, run c t p = true → p ∈ V) (T K : ℕ) : (∑ t ∈ Finset.range K, (mism V c (T + t) : ℤ)) ≤ 20 * ∑ t ∈ Finset.range K, (o1 V c (T + t) : ℤ) + 26 * V.card
```

- **Meant to be:** `threshold.md`: M/(N·T) ≤ 20·O1/(N·T) + 26/T.
- **Difference:** As a sum over any window. No tori. The uncapped rule U and the Goles–Olivos theorem for it are not formalised.

## T6 in full: sealed sets

### `sealed_iff_run_dead` (`Gump/Thickness.lean`)

```lean
theorem sealed_iff_run_dead (W : Pt → Bool) (hW : ∀ p, W p = true → p.isCell = true) : Sealed W ↔ ∀ c : Config, DeadOn c W → ∀ n, DeadOn (run c n) W
```

- **Meant to be:** Th, Lemma 1 with its converse: W is sealed iff, dead, it stays dead whatever happens elsewhere.
- **Difference:** Same, for sets of cells (points that are not cells are never alive).

### `exists_birth` (`Gump/Thickness.lean`)

```lean
theorem exists_birth (W : Pt → Bool) (p : Pt) (hp : p.isCell = true) (hW : W p = true) (h4 : 4 ≤ (nbrs p).countP (fun q => !W q)) : ∃ c : Config, DeadOn c W ∧ step c p = true
```

- **Meant to be:** Th, Lemma 1, converse: if some c ∈ W has out(c, W) ≥ 4, there is a configuration with W dead whose successor has c alive.
- **Difference:** Same.

### `no_finite_sealed` (`Gump/Thickness.lean`)

```lean
theorem no_finite_sealed (L : List Pt) (hne : L ≠ []) : ¬ Sealed (fun p => L.contains p)
```

- **Meant to be:** A, T6 and Th, Theorem 3: in the full lattice no finite set is sealed.
- **Difference:** Stronger: any nonempty finite set of points, cells or not.

### `exists_six_outside` (`Gump/Thickness.lean`)

```lean
theorem exists_six_outside (S : Pt → Bool) (L : List Pt) (hL : ∀ p, S p = true → p ∈ L) (hne : ∃ p, S p = true) : ∃ p, S p = true ∧ 6 ≤ (nbrs p).countP (fun q => !S q)
```

- **Meant to be:** Th, proof of Theorem 3: 6 of the 12 neighbours of the maximiser are outside W.
- **Difference:** Same.

### `slab_not_sealed_of_finite` (`Gump/Thickness.lean`)

```lean
theorem slab_not_sealed_of_finite (d : Diag) (A B : Int) (h3 : ∃ s, s % 2 = 1 ∧ A ≤ s ∧ s + 4 ≤ B) (S : Pt → Bool) (hSV : ∀ p, S p = true → slab d A B p = true) (L : List Pt) (hL : ∀ p, S p = true → p ∈ L) (hne : ∃ p, S p = true) : ¬ SealedIn (slab d A B) S
```

- **Meant to be:** A, T6 and Th, Theorem 3: in a slab of three or more layers no finite set is sealed.
- **Difference:** Same; "three layers" is the hypothesis that three odd levels s, s+2, s+4 lie in [A, B].

### `sealed_component_infinite` (`Gump/Thickness.lean`)

```lean
theorem sealed_component_infinite (W : Pt → Bool) (hW : Sealed W) (p : Pt) (hp : W p = true) : ¬ ∃ L : List Pt, ∀ q, Reach W p q → q ∈ L
```

- **Meant to be:** Th, Theorem 3 with Lemma 2: every component of a sealed set is infinite.
- **Difference:** Same (full lattice); `slab_component_infinite` is the slab version.

### `hull_component_touches` (`Gump/Thickness.lean`)

```lean
theorem hull_component_touches (C : Diag → Int) (W : Pt → Bool) (hW : SealedIn (hullV C) W) (hWV : ∀ p, W p = true → hullV C p = true) (p : Pt) (hp : W p = true) : ∃ q, Reach W p q ∧ 3 ≤ (nbrs q).countP (fun r => !hullV C r)
```

- **Meant to be:** A, T6 and Th, Theorem 3: in a diagonal-hull vessel every component of a sealed set is adjacent to the outside.
- **Difference:** Stronger: the cell found has at least three neighbours outside the vessel.

### `torus_slab_loop` (`Gump/ThickTorus.lean`)

```lean
theorem torus_slab_loop {α : Type} (d : Diag) (A B : Int) (h3 : ∃ s, s % 2 = 1 ∧ A ≤ s ∧ s + 4 ≤ B) (W : Pt → Bool) (hW : SealedIn (slab d A B) W) (hWV : ∀ p, W p = true → slab d A B p = true) (cls : Pt → α) (F : List α) (hF : ∀ q, W q = true → cls q ∈ F) (p : Pt) (hp : W p = true) : ∃ q q', Reach W p q ∧ Reach W q q' ∧ q ≠ q' ∧ cls q = cls q'
```

- **Meant to be:** Th, Theorem 3: on a torus slab every component of a nonempty sealed set contains a non-contractible loop.
- **Difference:** Stated on the universal cover: two different points of one component with the same image under any map with finitely many values on W. That "sealed on the torus" equals "the lift is sealed in the infinite slab" is not proved here.

### `hexagon_sealed` (`Gump/ThickHex.lean`)

```lean
theorem hexagon_sealed (d : Diag) (c0 c1 c2 c3 c4 c5 : Pt) (hc : c0.isCell = true) (h1 : c1 ∈ kagNbrs d c0) (h2 : c2 ∈ kagNbrs d c1) (h3 : c3 ∈ kagNbrs d c2) (h4 : c4 ∈ kagNbrs d c3) (h5 : c5 ∈ kagNbrs d c4) (h0 : c0 ∈ kagNbrs d c5) (hnd : [c0, c1, c2, c3, c4, c5].Nodup) : SealedIn (slab d (d.dot c0) (d.dot c0)) (fun q => [c0, c1, c2, c3, c4, c5].contains q)
```

- **Meant to be:** A, T6 and Th, Theorem 4 (i): the 6 cells of a kagome hexagon ring form a sealed set (in one layer).
- **Difference:** Every closed kagome walk of six distinct cells, in every layer of every diagonal. That such walks are exactly the hexagon rings is a modelling choice.

### `layer_sealed_six` (`Gump/ThickSmall.lean`)

```lean
theorem layer_sealed_six (d : Diag) (s : Int) (L : List Pt) (hne : L ≠ []) (hV : ∀ p ∈ L, slab d s s p = true) (hS : SealedIn (slab d s s) (fun p => L.contains p)) : 6 ≤ L.length
```

- **Meant to be:** Th, Theorem 4 (i): no sealed set has fewer cells.
- **Difference:** Stronger than the source, where minimality was a SAT search in a patch: here every nonempty finite set sealed in a layer has at least 6 cells, for every layer and diagonal.

### `halfPlane_sealed` (`Gump/ThickSmall.lean`)

```lean
theorem halfPlane_sealed (d : Diag) (s : Int) (v : Pt) (C : Int) : SealedIn (slab d s s) (halfPlane d s v C)
```

- **Meant to be:** A, T6 and Th, Theorem 4 (ii): every half-plane of a layer is sealed.
- **Difference:** Same, for any integer direction.

### `layer_halfPlane_dead` (`Gump/ThickSmall.lean`)

```lean
theorem layer_halfPlane_dead (d : Diag) (s : Int) (v : Pt) (C : Int) (c : Config) (hout : ∀ p, slab d s s p = false → c p = false) (hc : ∀ p, slab d s s p = true → C < dotv v p → c p = false) : ∀ n p, slab d s s p = true → C < dotv v p → run c n p = false
```

- **Meant to be:** Th, Theorem 4 (ii): a one-layer pattern never leaves the convex hull of its live cells.
- **Difference:** Weaker in form: stated half-plane by half-plane. That the complement of a convex hull of lattice points is a union of integer half-planes is not formalised.

### `set36_all_sealed` (`Gump/ThickSmall.lean`)

```lean
theorem set36_all_sealed (d : Diag) (t : Pt) (ht : t.IsEven) : SealedIn (slab d (1 + d.dot t) (3 + d.dot t)) (fun q => set36.contains (d.refl (q + t.neg)))
```

- **Meant to be:** A, T6 and Th, Proposition 5: in two layers a 36-cell set is sealed.
- **Difference:** Existence only, for every two-layer slab. The set is from a fresh SAT run; the referee compared it with `sealed.py`'s and found it the same up to the slab's symmetries (`ref-lean/REVIEW.md`, `set36_compare.py`). Minimality (36) is not in Lean.

### `sealed_iff_nine` (`Gump/ThickCore.lean`)

```lean
theorem sealed_iff_nine (S : Pt → Bool) : Sealed S ↔ ∀ p, S p = true → 9 ≤ (nbrs p).countP S
```

- **Meant to be:** A, T6 remark: "at most 3 neighbours outside" is "at least 9 inside".
- **Difference:** Same.

### `core_nine` (`Gump/ThickCore.lean`)

```lean
theorem core_nine (D : Pt → Bool) : (∀ p, core D p = true → D p = true ∧ 9 ≤ (nbrs p).countP (core D)) ∧ (∀ S : Pt → Bool, (∀ p, S p = true → D p = true) → (∀ p, S p = true → 9 ≤ (nbrs p).countP S) → ∀ p, S p = true → core D p = true)
```

- **Meant to be:** A, T6 remark: the largest dead sealed set is the 9-core of the graph induced on the dead cells.
- **Difference:** Same; `core D` is the union of the sealed subsets of D.

### `core_iff_not_bp` (`Gump/ThickCore.lean`)

```lean
theorem core_iff_not_bp (D : Pt → Bool) (p : Pt) : core D p = true ↔ ¬ BPClosure (fun q => !D q) p
```

- **Meant to be:** A, T6 remark: it is the set never reached when the live cells are closed under bootstrap percolation with threshold 4.
- **Difference:** Same; the closure is defined as the least closed superset, not by rounds.

### `skeleton_mono` (`Gump/ThickCore.lean`)

```lean
theorem skeleton_mono (c : Config) (t : Nat) : ∀ k p, skeleton c t p = true → skeleton c (t + k) p = true
```

- **Meant to be:** A, T6: the largest dead sealed set K(t) only grows.
- **Difference:** Same; `slabSkeleton_mono` is the version inside a slab.

### `pocket_autonomous` (`Gump/ThickPocket.lean`)

```lean
theorem pocket_autonomous (K P : Pt → Bool) (hP : ClosedUpTo K P) (c c' : Config) (hc : ∀ n, DeadOn (run c n) K) (hc' : ∀ n, DeadOn (run c' n) K) (hag : ∀ p, P p = true → c p = c' p) : ∀ n p, P p = true → run c n p = run c' n p
```

- **Meant to be:** Th §4, reduction: the pockets a dead sealed set encloses evolve independently.
- **Difference:** Same.

### `finite_pocket_periodic` (`Gump/ThickPocket.lean`)

```lean
theorem finite_pocket_periodic (K : Pt → Bool) (hK : Sealed K) (c : Config) (t₀ : Nat) (hdead : DeadOn (run c t₀) K) (p : Pt) (hp : p.isCell = true) (hpK : K p = false) (L : List Pt) (hL : ∀ q, Reach (fun q => q.isCell && !K q) p q → q ∈ L) : ∃ μ T, 0 < T ∧ μ + T ≤ t₀ + 2 ^ L.length ∧ ∀ n, μ ≤ n → run c (n + T) p = run c n p
```

- **Meant to be:** Th §4, reduction: a finite pocket is eventually periodic.
- **Difference:** With the bound: transient plus period at most t₀ + 2^N.

### `beyond_sealed_iff` (`Gump/ThickHalf.lean`)

```lean
theorem beyond_sealed_iff (u w : Pt) (hw : dotv u w = 1) (C : Int) : Sealed (beyond u C) ↔ (u.x.natAbs = u.y.natAbs ∧ u.y.natAbs = u.z.natAbs)
```

- **Meant to be:** (new; A, T2 says only that axis-aligned half-spaces do not confine) for a primitive integer direction, the far side of a plane is sealed iff the direction is a body diagonal.
- **Difference:** New. Primitivity is given by a witness w with u·w = 1; the reduction of a non-primitive direction is not proved.

### `sealed_unbounded` (`Gump/ThickHalf.lean`)

```lean
theorem sealed_unbounded (S : Pt → Bool) (hS : Sealed S) (hne : ∃ p, S p = true) (v : Pt) (hv : ∀ a, ∀ o ∈ offsets a, dotv v o ≠ 0) (M : Int) : ∃ p, S p = true ∧ M < dotv v p
```

- **Meant to be:** (new; sharpens Theorem 3) a nonempty sealed set is unbounded along every generic direction.
- **Difference:** New; `slab_sealed_unbounded` is the in-plane version in thick slabs.

## Theorem 2, the tilt identity, for a finite killed chain (rigour/THEOREMS.md; mathlib/GumpMath/Chain*.lean)

### `tilt_identity` (`mathlib/GumpMath/ChainTilt.lean`)

```lean
theorem tilt_identity {V : Type*} [Fintype V] (L : K.LocalDeath V) {μ : σ → ℝ} {lam : ℝ} (hμ : K.IsQSD μ lam) : log (K.lifetime μ) = ∫ s in (0:ℝ)..1, tiltMean μ L.energy s L.energy ∧ log (K.lifetime μ) = ∑ i, L.price μ i ∧ Antitone (fun s => tiltMean μ L.energy s L.energy) ∧ tiltMean μ L.energy 1 L.energy ≤ log (K.lifetime μ) ∧ log (K.lifetime μ) ≤ tiltMean μ L.energy 0 L.energy ∧ tiltMean μ L.energy 0 L.energy = ∑ x, μ x * L.energy x
```

- **Meant to be:** THEOREMS.md, Theorem 2: for S(G) under (K), with μ_s ∝ μ e^{-sE}: ln τ = ∫₀¹⟨E⟩_s ds = Σ_i c_i, c_i = ∫₀¹⟨ε_i⟩_s ds; s ↦ ⟨E⟩_s is non-increasing, so ⟨E⟩₁ ≤ ln τ ≤ ⟨E⟩₀.
- **Difference:** Stronger in scope: any finite killed chain whose one-step death probability is a product of local factors in (0, 1] (that is (K) with the product kernel), and any quasi-stationary law μ (a probability row vector with μQ = λμ). τ is defined as Σ_t P_μ(T > t) with P_μ(T > t) = Σ_y (μQ^t)_y; the path space is not constructed. The surrogate enters by instantiation (tilt_identity_product).

### `neg_log_Z_one` (`mathlib/GumpMath/ChainTilt.lean`)

```lean
theorem neg_log_Z_one {μ : σ → ℝ} (hμ : IsProb μ) (E : σ → ℝ) : -log (Z μ E 1) = ∫ s in (0:ℝ)..1, tiltMean μ E s E
```

- **Meant to be:** the analytic core of Theorem 2 (the referee's reading (i)): -ln E_μ e^{-E} = ∫₀¹ ⟨E⟩_s ds for any probability vector and any real E.
- **Difference:** Same. Z(s) is a finite sum of exponentials: no eigenvalue perturbation theory is needed.

### `IsQSD.lifetime_eq` (`mathlib/GumpMath/ChainTilt.lean`)

```lean
theorem IsQSD.lifetime_eq {μ : σ → ℝ} {lam : ℝ} (h : K.IsQSD μ lam) (hh : 0 < K.hazard μ) : K.lifetime μ = 1 / K.hazard μ
```

- **Meant to be:** Lemma 0 / Theorem 2's proof: τ = E_μ T = 1/h with h = Σ μ d = 1 - λ.
- **Difference:** Same, with E_μ T := Σ_t P_μ(T > t); IsQSD.survival_eq gives P_μ(T > t) = λ^t.

### `IsQSD.last_living_law` (`mathlib/GumpMath/ChainTilt.lean`)

```lean
theorem IsQSD.last_living_law {μ : σ → ℝ} {lam : ℝ} (h : K.IsQSD μ lam) (hh : 0 < K.hazard μ) (x : σ) : ∑' t, (μ ᵥ* (K.Q ^ t)) x * K.death x = μ x * K.death x / K.hazard μ
```

- **Meant to be:** Theorem 2: μ₁(x) = μ(x) d(x)/h is the law of the last living state X_{T-1} under P_μ.
- **Difference:** Same, with P_μ(X_{T-1} = x) written as Σ_t P_μ(X_t = x) d(x).

### `price_mem` (`mathlib/GumpMath/ChainTilt.lean`)

```lean
theorem price_mem {V : Type*} [Fintype V] (L : K.LocalDeath V) {μ : σ → ℝ} {lam : ℝ} (hμ : K.IsQSD μ lam) (emax : ℝ) (hmax : ∀ i x, L.cost i x ≤ emax) (i : V) : 0 ≤ L.price μ i ∧ L.price μ i ≤ emax
```

- **Meant to be:** Theorem 2: c_i ∈ [0, ε_max].
- **Difference:** Same.

### `exists_qsd` (`mathlib/GumpMath/ChainExist.lean`)

```lean
theorem exists_qsd [Nonempty σ] (K : KilledChain σ) : ∃ μ lam, K.IsDominantQSD μ lam
```

- **Meant to be:** (used silently by Theorem 2 on hull faces and strips, where Lemma 0 is not proved) a quasi-stationary law exists.
- **Difference:** New, and the law is identified (IsDominantQSD, repair D2): every finite killed chain on a nonempty set has a quasi-stationary law whose λ is maximal among all quasi-stationary laws, at least Q u u for every state u, and the exponential decay rate of the longest-lived start (P_x(T > t) ≤ C_ε(λ+ε)^t for all x, ≥ λ^t for some x at each t). So the λ = 0 point mass on a surely-dying state is excluded wherever a state can persist. That λ is the spectral radius is not stated beyond this.

### `tilt_identity_exists` (`mathlib/GumpMath/ChainExist.lean`)

```lean
theorem tilt_identity_exists [Nonempty σ] {V : Type*} [Fintype V] (K : KilledChain σ) (L : K.LocalDeath V) : ∃ μ lam, K.IsDominantQSD μ lam ∧ Real.log (K.lifetime μ) = ∫ s in (0:ℝ)..1, tiltMean μ L.energy s L.energy ∧ Real.log (K.lifetime μ) = ∑ i, L.price μ i ∧ Real.log (K.lifetime μ) ≤ ∑ x, μ x * L.energy x ∧ ∀ u, 1 / (1 - K.Q u u) ≤ K.lifetime μ
```

- **Meant to be:** Theorem 2 on every face, wrapped or rimmed.
- **Difference:** For the dominant law (IsDominantQSD); also ln τ ≤ E_μ[E] (Theorem 1) and τ ≥ 1/(1 − Q u u) for every u. Uniqueness is not claimed where Lemma 0 is not available (hull faces, strips).

### `tilt_identity_product` (`mathlib/GumpMath/ChainLemma0.lean`)

```lean
theorem tilt_identity_product [Nonempty V] : ∃ μ lam, G.toSubsetChain.killed.IsDominantQSD μ lam ∧ Real.log (G.toSubsetChain.killed.lifetime μ) = ∫ s in (0:ℝ)..1, tiltMean μ G.localDeath.energy s G.localDeath.energy ∧ Real.log (G.toSubsetChain.killed.lifetime μ) = ∑ i, G.localDeath.price μ i ∧ Real.log (G.toSubsetChain.killed.lifetime μ) ≤ ∑ x, μ x * G.localDeath.energy x ∧ ∀ u, 1 / (1 - G.toSubsetChain.killed.Q u u) ≤ G.toSubsetChain.killed.lifetime μ
```

- **Meant to be:** Theorem 2 for S(G): the surrogate's kernel is a product over cells with (K).
- **Difference:** For every product kernel P(x, y) = Π_i (a_i(x) if i ∈ y else 1 − a_i(x)) with 0 ≤ a_i < 1, for the dominant QSD, with the local factors the cells' own 1 − a_i (G.localDeath, named); also ln τ ≤ E_μ[E] and τ ≥ 1/(1 − Q u u). The surrogate's a_i (coins and B45/S345) is supplied by the instantiation; ChainCoins.lean has the one-cell law.

### `price_invariant` (`mathlib/GumpMath/ChainPerron.lean`)

```lean
theorem price_invariant {V : Type*} [Fintype V] {K : KilledChain σ} (L : K.LocalDeath V) {μ : σ → ℝ} {lam : ℝ} (hμ : K.IsQSD μ lam) (hlam : 0 < lam) (huniq : ∀ ν lam', K.IsQSD ν lam' → 0 < lam' → ν = μ) (g : σ ≃ σ) (hg : ∀ x y, K.Q (g x) (g y) = K.Q x y) (π : V ≃ V) (hc : ∀ i x, L.dc (π i) (g x) = L.dc i x) (i : V) : L.price μ (π i) = L.price μ i
```

- **Meant to be:** Theorem 2: on a wrapped face c_i depends only on the orientation of i; c_X = c_Y = c_Z on tori invariant under the rotation by 2π/3.
- **Difference:** For any permutation g of states preserving Q and π of cells carrying the local factors along, given that the quasi-stationary law with λ > 0 is unique. Discharged in Lean for the translations (kagome_one_price) and the rotation by 2π/3 (kagome_rotation).

### `kagome_one_price` (`mathlib/GumpMath/ChainKagome.lean`)

```lean
theorem kagome_one_price (hgen : AddSubgroup.closure ({e1, e2} : Set T) = ⊤) : ∃ μ lam, (kernel e1 e2 ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.IsQSD μ lam ∧ 0 < lam ∧ (∀ ν lam', (kernel e1 e2 ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam) ∧ (∀ (o : Orient) (p q : T), (kernel e1 e2 ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ (o, p) = (kernel e1 e2 ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ (o, q)) ∧ Real.log ((kernel e1 e2 ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.lifetime μ) = Fintype.card T * ∑ o : Orient, (kernel e1 e2 ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ (o, 0)
```

- **Meant to be:** THEOREMS.md, Theorem 2: on a wrapped face c_i depends only on the orientation of i, so ln τ(Λ) = (A/3)(c_X + c_Y + c_Z).
- **Difference:** Same, for the surrogate on the kagome layer over every finite abelian group generated by e1, e2 (A = 3|T|), for the unique QSD with λ > 0; proved from Lemma 0 (kagome_lemma0) and the translations. The rotation clause is kagome_rotation.

### `kagome_rotation` (`mathlib/GumpMath/ChainKagome.lean`)

```lean
theorem kagome_rotation (hgen : AddSubgroup.closure ({e1, e2} : Set T) = ⊤) : ∃ μ lam, (kernel e1 e2 ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.IsQSD μ lam ∧ 0 < lam ∧ (∀ c c' : Cell T, (kernel e1 e2 ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ c = (kernel e1 e2 ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ c') ∧ Real.log ((kernel e1 e2 ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.lifetime μ) = 3 * Fintype.card T * (kernel e1 e2 ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ (Orient.X, 0)
```

- **Meant to be:** THEOREMS.md, Theorem 2: c_X = c_Y = c_Z when Λ is invariant under the rotation by 2π/3 (equilateral tori): one price per cell.
- **Difference:** Same, with the invariance stated as an automorphism R of T with R e1 = -e2, R e2 = e1 - e2 (the rotation (x,y,z) ↦ (y,z,x) of the layer); then ln τ = 3|T|·c.

## Perron–Frobenius, built here (Mathlib has none)

### `exists_pos_eigenvector` (`mathlib/GumpMath/ChainPerron.lean`)

```lean
theorem exists_pos_eigenvector [Nonempty σ] {A : Matrix σ σ ℝ} (hA : ∀ i j, 0 ≤ A i j) (hirr : Irreducible A) : ∃ r : ℝ, 0 ≤ r ∧ ∃ v : σ → ℝ, (∀ i, 0 < v i) ∧ A *ᵥ v = r • v
```

- **Meant to be:** (the brief) a positive eigenvector of an irreducible non-negative matrix on a finite set.
- **Difference:** Same, with a non-negative eigenvalue (Wielandt's proof). That this eigenvalue is the spectral radius is not proved; left_eigenvalue_eq shows every probability row eigenvector has it.

### `left_eigen_unique` (`mathlib/GumpMath/ChainPerron.lean`)

```lean
theorem left_eigen_unique [Nonempty σ] {A : Matrix σ σ ℝ} (hA : ∀ i j, 0 ≤ A i j) (hirr : Irreducible A) {μ ν : σ → ℝ} {lam lam' : ℝ} (hμ : IsProb μ) (hν : IsProb ν) (he : μ ᵥ* A = lam • μ) (he' : ν ᵥ* A = lam' • ν) : lam = lam' ∧ μ = ν
```

- **Meant to be:** Darroch–Seneta's ingredient: the quasi-stationary law of an irreducible chain is unique.
- **Difference:** Same: two probability row eigenvectors of an irreducible non-negative matrix are equal and have the same eigenvalue.

### `qsd_exists_unique` (`mathlib/GumpMath/ChainPerron.lean`)

```lean
theorem qsd_exists_unique (K : KilledChain σ) (p : σ → Prop) [DecidablePred p] (hirr : Irreducible (K.block p)) (hout : ∀ y, ¬ p y → ∀ z, K.Q y z = 0) (hin : ∀ y, ¬ p y → ∃ x, p x ∧ 0 < K.Q x y) (hu : ∃ u, p u ∧ 0 < K.Q u u) : ∃ μ lam, K.IsQSD μ lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ ∀ ν lam', K.IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam
```

- **Meant to be:** Lemma 0 ⇒ the quasi-stationary law μ is unique and charges every non-empty state.
- **Difference:** Uniqueness among laws with λ > 0. Lean's IsQSD is only the eigen-equation μQ = λμ, under which the point mass at a surely-dying state (the all-alive wrapped face) is a solution with λ = 0; under the standard definition of a QSD (P_μ(T > t) > 0 for all t, i.e. λ > 0) the source's statement is right as written.

### `decay_bounds` (`mathlib/GumpMath/ChainRate.lean`)

```lean
theorem decay_bounds (K : KilledChain σ) (p : σ → Prop) [DecidablePred p] [Nonempty {x // p x}] (hirr : Irreducible (K.block p)) (hout : ∀ y, ¬ p y → ∀ z, K.Q y z = 0) : ∃ r m M : ℝ, 0 ≤ r ∧ 0 < m ∧ m ≤ M ∧ (∀ ν lam, K.IsQSD ν lam → 0 < lam → lam = r) ∧ (∀ t x, p x → m / M * r ^ t ≤ K.survFrom t x) ∧ (∀ t x, K.survFrom (t + 1) x ≤ M / m * r ^ t)
```

- **Meant to be:** Lemma 0 / Darroch–Seneta: from the quasi-stationary law the death time is geometric with ratio λ; the source's τ is meant as the lifetime of a face.
- **Difference:** New: from every state x of the living class, (m/M)λ^t ≤ P_x(T > t) and P_x(T > t+1) ≤ (M/m)λ^t, m ≤ w ≤ M the Perron column vector, and every QSD with λ > 0 has this λ. So the decay rate from every start is λ.

### `lifetime_from_bounds` (`mathlib/GumpMath/ChainRate.lean`)

```lean
theorem lifetime_from_bounds (K : KilledChain σ) (p : σ → Prop) [DecidablePred p] [Nonempty {x // p x}] (hirr : Irreducible (K.block p)) (hout : ∀ y, ¬ p y → ∀ z, K.Q y z = 0) : ∃ r m M : ℝ, 0 ≤ r ∧ 0 < m ∧ m ≤ M ∧ (∀ ν lam, K.IsQSD ν lam → 0 < lam → lam = r) ∧ (r < 1 → ∀ x, p x → m / M / (1 - r) ≤ K.lifetimeFrom x ∧ K.lifetimeFrom x ≤ 1 + M / m / (1 - r))
```

- **Meant to be:** (the tie between τ = E_μ T and a lifetime measured from a fair start)
- **Difference:** New: conditional on r < 1 (an implication in the theorem): (m/M)/(1−λ) ≤ E_x T ≤ 1 + (M/m)/(1−λ) for x in the class; ln E_x T = ln τ up to ln(M/m) + O(1). The spread M/m is not bounded. lifetime_from_bounds_K proves r < 1 from (K).

### `lifetime_from_bounds_K` (`mathlib/GumpMath/ChainRate.lean`)

```lean
theorem lifetime_from_bounds_K (K : KilledChain σ) (p : σ → Prop) [DecidablePred p] [Nonempty {x // p x}] (hirr : Irreducible (K.block p)) (hout : ∀ y, ¬ p y → ∀ z, K.Q y z = 0) (hK : ∀ x, 0 < K.death x) : ∃ r m M : ℝ, 0 ≤ r ∧ r < 1 ∧ 0 < m ∧ m ≤ M ∧ (∀ ν lam, K.IsQSD ν lam → 0 < lam → lam = r) ∧ (∀ x, p x → m / M / (1 - r) ≤ K.lifetimeFrom x ∧ K.lifetimeFrom x ≤ 1 + M / m / (1 - r))
```

- **Meant to be:** (the tie between τ and a lifetime from a start, unconditional)
- **Difference:** As lifetime_from_bounds with λ < 1 proved from (K): every state dies with positive probability.

## Theorem 1, the upper bound, with its constant

### `upper_bound` (`mathlib/GumpMath/ChainTilt.lean`)

```lean
theorem upper_bound {V : Type*} [Fintype V] (L : K.LocalDeath V) {μ : σ → ℝ} {lam : ℝ} (hμ : K.IsQSD μ lam) (emax : ℝ) (hmax : ∀ i x, L.cost i x ≤ emax) : log (K.lifetime μ) ≤ ∑ x, μ x * L.energy x ∧ ∑ x, μ x * L.energy x ≤ emax * Fintype.card V
```

- **Meant to be:** THEOREMS.md, Theorem 1: ln τ ≤ E_μ[E] ≤ ε_max · A.
- **Difference:** Same, for any finite killed chain with local death factors and any quasi-stationary law.

### `threeCoins_death_ge` (`mathlib/GumpMath/ChainCoins.lean`)

```lean
theorem threeCoins_death_ge {ρ1 ρ2 : ℝ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) (alive : Bool) (k : ℕ) (hk : k ≤ 6) : atomMin ρ1 ρ2 ≤ death3 ρ1 ρ2 alive k
```

- **Meant to be:** Theorem 1: with three coins ε_max = -ln min(ρ1²ρ2, (1-ρ1)²(1-ρ2)): every death of a cell needs b = 0 or b = 3.
- **Difference:** Same, for every state of the cell and k ≤ 6 live in-layer neighbours.

### `twoCoins_death_ge` (`mathlib/GumpMath/ChainCoins.lean`)

```lean
theorem twoCoins_death_ge {ρ1 ρ2 : ℝ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) (alive : Bool) (k : ℕ) (hk : k ≤ 2) : atomMin ρ1 ρ2 ≤ death2 ρ1 alive k
```

- **Meant to be:** (K) on hull faces: the corners have coins (2,0) and two neighbours.
- **Difference:** The same bound holds for them (k ≤ 2).

### `upper_bound_coins` (`mathlib/GumpMath/ChainCoins.lean`)

```lean
theorem upper_bound_coins {V : Type*} [Fintype V] (L : K.LocalDeath V) {μ : σ → ℝ} {lam : ℝ} (hμ : K.IsQSD μ lam) {ρ1 ρ2 : ℝ} (h1 : 0 < ρ1) (h1' : ρ1 < 1) (h2 : 0 < ρ2) (h2' : ρ2 < 1) (hdc : ∀ i x, atomMin ρ1 ρ2 ≤ L.dc i x) : log (K.lifetime μ) ≤ -log (atomMin ρ1 ρ2) * Fintype.card V
```

- **Meant to be:** Theorem 1 with its constant, for every face.
- **Difference:** Hypothesis: every local factor is at least the smallest atom, which the two lemmas above give for the surrogate's cells.

### `emax_main` (`mathlib/GumpMath/ChainCoins.lean`)

```lean
theorem emax_main : -log (atomMin 0.44 0.42) ≤ 2.51
```

- **Meant to be:** Theorem 1: ε_max = 2.509 at (0.44, 0.42).
- **Difference:** Proved ε_max ≤ 2.51; the exact value −ln(0.44²·0.42) = 2.50946… exceeds the printed 2.509 (rounding). On wrapped faces kagome_sharp_bound gives ln τ ≤ 2.2412·A, hence ≤ 2.509·A there; on hull faces only 2.51·A is proved.

### `emax_fair` (`mathlib/GumpMath/ChainCoins.lean`)

```lean
theorem emax_fair : -log (atomMin 0.5 0.5) ≤ 2.08
```

- **Meant to be:** Theorem 1: ε_max = 2.079 at (½, ½).
- **Difference:** Proved ε_max ≤ 2.08 (the exact value is ln 8).

### `kagome_upper_bound` (`mathlib/GumpMath/ChainKagome.lean`)

```lean
theorem kagome_upper_bound {ρ1 ρ2 : ℝ} (h1 : 0 < ρ1) (h1' : ρ1 < 1) (h2 : 0 < ρ2) (h2' : ρ2 < 1) {μ : Living (Cell T) → ℝ} {lam : ℝ} (hμ : (kernel e1 e2 ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.IsQSD μ lam) : Real.log ((kernel e1 e2 ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.lifetime μ) ≤ -Real.log (atomMin ρ1 ρ2) * (3 * Fintype.card T)
```

- **Meant to be:** THEOREMS.md, Theorem 1 on wrapped faces: ln τ ≤ 2.509·A.
- **Difference:** ln τ ≤ -ln min(ρ1²ρ2,(1-ρ1)²(1-ρ2))·A for every QSD of the surrogate on the kagome layer over T, A = 3|T|; with emax_main, ≤ 2.51·A at (0.44, 0.42).

### `kagome_sharp_bound` (`mathlib/GumpMath/ChainSharp.lean`)

```lean
theorem kagome_sharp_bound {μ : Living (Cell T) → ℝ} {lam : ℝ} (hμ : (kernel e1 e2 0.44 0.42 h1 h1' h2 h2').toSubsetChain.killed.IsQSD μ lam) : Real.log ((kernel e1 e2 0.44 0.42 h1 h1' h2 h2').toSubsetChain.killed.lifetime μ) ≤ 2.2412 * (3 * Fintype.card T)
```

- **Meant to be:** ref-chain/REVIEW.md D7 (the referee's paper proof): ln τ ≤ (2ε_max + ε₂)/3·A = 2.2411·A on wrapped faces.
- **Difference:** Same argument, for every QSD of the surrogate on the kagome layer over any finite T at (0.44, 0.42), proved as ≤ 2.2412·A (the constant is 2.241096). Ingredients: indeg (every cell is the neighbour of six slots), card_S_le (3|S| ≤ 2A), energy_le_sharp. Not for hull faces. The dice agent's Gump.Dice.lntau_le_regular (ln τ < 1.9228·A on its faces proved regular) is a separate theorem about Gump.Dice.Face.

## Lemma 0, one living class

### `kagome_lemma0` (`mathlib/GumpMath/ChainKagome.lean`)

```lean
theorem kagome_lemma0 (hgen : AddSubgroup.closure ({e1, e2} : Set T) = ⊤) : let C := (kernel e1 e2 ρ1 ρ2 h1 h1' h2 h2').toSubsetChain Irreducible (C.killed.block C.canLive) ∧ (∀ y, ¬ C.canLive y → ∀ z, C.killed.Q y z = 0) ∧ (∀ y : Living (Cell T), 0 < C.killed.Q ⟨uX, uX_nonempty⟩ y) ∧ (∃ μ lam, C.killed.IsQSD μ lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ ∀ ν lam', C.killed.IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam)
```

- **Meant to be:** THEOREMS.md, Lemma 0 (wrapped faces), geometry included: one living class, aperiodic at u = the X cells, the rest dies surely and is reachable from u; hence the QSD is unique and charges every non-empty state.
- **Difference:** For the surrogate with three coins per cell (0 < ρ1, ρ2 < 1) on the kagome layer over any finite abelian group T generated by e1, e2 (every wrapped face (H,K),(0,D) is T = ℤ²/⟨(H,K),(0,D)⟩), neighbours with multiplicity. The neighbour lists were checked against reference/oracle.py's offsets by a script (notes/chain.md), not in Lean; that this layer is the other agent's `torus` face is not proved. Uniqueness among λ > 0. Step (4) is proved by a different route (Y and Z detours) from the source's line growth.

### `one_class` (`mathlib/GumpMath/ChainInst.lean`)

```lean
theorem one_class (K : KilledChain σ) (u : σ) (hu : ∀ y, 0 < K.Q u y) (hreach : ∀ x, K.CanSurvive x → ∃ k, 0 < (K.Q ^ k) x u) : ∃ μ lam, K.IsQSD μ lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ ∀ ν lam', K.IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam
```

- **Meant to be:** THEOREMS.md, Lemma 0 and its consequence: one living class, so the quasi-stationary law is unique and charges every non-empty state.
- **Difference:** Abstract form, for any finite killed chain: if some living state u leads to every living state in one step (step (3): the X cells, every cell with k = 2) and every state that can survive one step leads to u (steps (1), (2), (4)), the law with λ > 0 is unique and positive. The two hypotheses are the geometric content, to be checked on each face.

### `lemma0` (`mathlib/GumpMath/ChainLemma0.lean`)

```lean
theorem lemma0 [Nonempty V] (hsing : ∀ i j : V, ReflTransGen C.Step {i} {j}) (u : Finset V) (hun : u.Nonempty) (hu : C.M u = univ) (hreach : ∃ i, ReflTransGen C.Step {i} u) : Irreducible (C.killed.block C.canLive) ∧ (∀ y, ¬ C.canLive y → ∀ z, C.killed.Q y z = 0) ∧ (∀ y : Living V, 0 < C.killed.Q ⟨u, hun⟩ y) ∧ C.canLive ⟨u, hun⟩
```

- **Meant to be:** THEOREMS.md, Lemma 0: on a wrapped face Q is irreducible and aperiodic on L, every state outside L dies surely, every state is reachable from L.
- **Difference:** The geometric steps of the proof are hypotheses: (2) singletons communicate, (3) a state u with M(u) = V, (4) u reachable from a singleton. Step (1) is the hypothesis of SubsetChain, proved for product kernels (ProductKernel.supp).

### `lemma0_qsd` (`mathlib/GumpMath/ChainLemma0.lean`)

```lean
theorem lemma0_qsd [Nonempty V] (hsing : ∀ i j : V, ReflTransGen C.Step {i} {j}) (u : Finset V) (hun : u.Nonempty) (hu : C.M u = univ) (hreach : ∃ i, ReflTransGen C.Step {i} u) : ∃ μ lam, C.killed.IsQSD μ lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ ∀ ν lam', C.killed.IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam
```

- **Meant to be:** Lemma 0: the quasi-stationary law is unique and charges every non-empty state.
- **Difference:** Among laws with λ > 0 (see qsd_exists_unique).

### `death_pos` (`mathlib/GumpMath/ChainLemma0.lean`)

```lean
theorem death_pos (a : Living V) : 0 < C.killed.death a
```

- **Meant to be:** (K) in the form used by Lemma 0's proof: from every state the face is empty one generation later with positive probability.
- **Difference:** Follows from step (1) (∅ ⊆ M(x)).

## Lemma R, routes

### `routes_first` (`mathlib/GumpMath/ChainRoutes.lean`)

```lean
theorem routes_first [Nonempty ι] (h c : ι → ℝ → ℝ) (A : ℝ) (hpos : ∀ r, 0 < h r A) (hd : ∀ r, HasDerivAt (h r) (-(c r A) * h r A) A) : HasDerivAt (fun B => -log (∑ r, h r B)) (meanPrice h c A) A
```

- **Meant to be:** Lemma R: d ln τ/dA = Σ_r p_r c_r.
- **Difference:** Same, for any finite partition into differentiable positive rates with h_r' = -c_r h_r.

### `routes_second` (`mathlib/GumpMath/ChainRoutes.lean`)

```lean
theorem routes_second [Nonempty ι] (h c c' : ι → ℝ → ℝ) (A : ℝ) (hpos : ∀ r, 0 < h r A) (hd : ∀ r, HasDerivAt (h r) (-(c r A) * h r A) A) (hc : ∀ r, HasDerivAt (c r) (c' r A) A) : HasDerivAt (meanPrice h c) (-(∑ r, share h r A * (c r A - meanPrice h c A) ^ 2) + ∑ r, share h r A * c' r A) A
```

- **Meant to be:** Lemma R: d² ln τ/dA² = -Var_p(c) + Σ_r p_r c_r'.
- **Difference:** Same, as the derivative of Σ p c.

### `log_odds` (`mathlib/GumpMath/ChainRoutes.lean`)

```lean
theorem log_odds (h1 h2 : ℝ → ℝ) (c1 c2 A : ℝ) (p1 : 0 < h1 A) (p2 : 0 < h2 A) (d1 : HasDerivAt h1 (-c1 * h1 A) A) (d2 : HasDerivAt h2 (-c2 * h2 A) A) : HasDerivAt (fun B => log (h1 B / h2 B)) (c2 - c1) A
```

- **Meant to be:** Lemma R: for two routes d ln(p₁/p₂)/dA = c₂ - c₁.
- **Difference:** Same.

### `routes_concave` (`mathlib/GumpMath/ChainRoutes.lean`)

```lean
theorem routes_concave [Nonempty ι] (a c : ι → ℝ) (ha : ∀ r, 0 < a r) : ConcaveOn ℝ Set.univ (fun B => -log (∑ r, a r * exp (-(c r * B))))
```

- **Meant to be:** Lemma R: two routes each exactly exponential in A give a concave ln τ.
- **Difference:** Any finite number of exponential routes.

### `two_routes_step` (`mathlib/GumpMath/ChainRoutes.lean`)

```lean
theorem two_routes_step (α β cb cs D : ℝ) (hα : 0 < α) (hβ : 0 < β) : -log (expRoute α cb (D + 1) + expRoute β cs (D + 1)) - (-log (expRoute α cb D + expRoute β cs D)) = cs - log (1 - expRoute α cb D / (expRoute α cb D + expRoute β cs D) * (1 - exp (-(cb - cs))))
```

- **Meant to be:** Lemma R's discrete form, as corrected by the referee (REVIEW.md A3): ln τ(D+1) - ln τ(D) = c_s - ln(1 - p(D)(1 - e^{-(c_b - c_s)})).
- **Difference:** Same; the source's c_s + p(c_b - c_s) is not this.

## The seam identity (blast/image)

### `seam_identity` (`mathlib/GumpMath/ChainSeam.lean`)

```lean
theorem seam_identity (hF : ∀ i j, 0 ≤ F i j) (M L' k : ℕ) (hk : 1 ≤ k) (hL : L' + 1 = k * (M + 1)) (a : B) (xs : Fin M → B) : PT F M a xs = (∑ ys : Fin L' → B, PC F M L' a xs a ys) * Matrix.trace (F ^ (M + 1 + (L' + 1))) / (Matrix.trace (F ^ (M + 1)) * (F ^ (L' + 1)) a a)
```

- **Meant to be:** image/README.md: a torus is its cover conditioned on the seam's whole history recurring one loop along, divided by how likely that is: P_T(s₀..s_{m-1}) = P_C(s₀..s_{m-1}, s_m = s₀)/[π(s₀) Z].
- **Difference:** The finite-K exact form, with (F^L)(s₀, s₀)/Tr F^N in place of π(s₀)·const, for F ≥ 0 and a cover a whole number of loops long. The factorisation of the history weight into a transfer matrix on bands two graph steps thick, and the cover having the same F, are the hypothesis (the ring weight), not derived from gump's rule. The referee measured that it also holds off multiples wherever (F^L)(a,a) > 0 (not formalised), and fails otherwise (2-cycle).

### `seam_identity_obs` (`mathlib/GumpMath/ChainSeam.lean`)

```lean
theorem seam_identity_obs (hF : ∀ i j, 0 ≤ F i j) (M L' k : ℕ) (hk : 1 ≤ k) (hL : L' + 1 = k * (M + 1)) (f : B → (Fin M → B) → ℝ) : ∑ a, ∑ xs, PT F M a xs * f a xs = ∑ a, ∑ xs, ∑ ys : Fin L' → B, PC F M L' a xs a ys * f a xs * (Matrix.trace (F ^ (M + 1 + (L' + 1))) / (Matrix.trace (F ^ (M + 1)) * (F ^ (L' + 1)) a a))
```

- **Meant to be:** (★): P_T(pattern on W) = P_C(pattern on W) · E_C[Q | pattern on W] / Z, for windows in the seam.
- **Difference:** For the mean of any observable of the torus's cut configuration.

### `seam_sharp` (`mathlib/GumpMath/ChainSeam.lean`)

```lean
theorem seam_sharp (M : ℕ) (h1 : Matrix.trace (F ^ (M + 1)) = 1) (h2 : Matrix.trace (F ^ (M + 1 + (M + 1))) = 1) (a : B) (xs : Fin M → B) : ∑ ys : Fin M → B, PC F M M a xs a ys = PT F M a xs * ∑ ys : Fin M → B, PT F M a ys
```

- **Meant to be:** REVIEW.md B, the sharp form for K = 2: P_C(seam = s₀, rest = s₁, image = s₀) = P_T(s₀, s₁) · P_T(seam = s₀).
- **Difference:** Under Tr F^m = Tr F^{2m} = 1 (the referee's Z = 1 for a deterministic rule from a normalised soup), which is assumed, not derived.

### `cover_marginal` (`mathlib/GumpMath/ChainSeam.lean`)

```lean
theorem cover_marginal (M L' : ℕ) (a : B) (xs : Fin M → B) : ∑ ys : Fin L' → B, coverW F M L' a xs a ys = torusW F M a xs * (F ^ (L' + 1)) a a
```

- **Meant to be:** image/README.md, "comparing the two products term by term".
- **Difference:** Same (Chapman–Kolmogorov, sum_pathF).

### `coverW_eq_ringL` (`mathlib/GumpMath/ChainSeam.lean`)

```lean
theorem coverW_eq_ringL (M L' : ℕ) (a : B) (xs : Fin M → B) (c : B) (ys : Fin L' → B) : coverW F M L' a xs c ys = ringL F (a :: (List.ofFn xs ++ c :: List.ofFn ys))
```

- **Meant to be:** (the modelling step) the cover's weight cut at the seam and its image is the product of F round the ring.
- **Difference:** Same.

## Theorem 3, conditional on (SSM)

### `thm3a` (`mathlib/GumpMath/ChainSSM.lean`)

```lean
theorem thm3a {F : ι → Face} {cinf K ξ K0 : ℝ} (hK0 : 0 ≤ K0) (h : IntSSM F cinf K ξ K0) (g : ι) : |(F g).logTau - cinf * (F g).area| ≤ K * ∑ i, exp (-((F g).r i / ξ)) + K0
```

- **Meant to be:** THEOREMS.md, Theorem 3 (a): under (SSM), |ln τ(G) - c_∞ A| ≤ K Σ_i e^{-r_i/ξ}.
- **Difference:** With the referee's repair (an additive K₀), and from the integrated hypothesis IntSSM (|c_i(G) - c_∞| ≤ K e^{-r_i/ξ} + K₀/A), which is all the proof uses and which (SSM) implies (SSM.toIntSSM). r_i is any number attached to each cell.

### `SSM.toIntSSM` (`mathlib/GumpMath/ChainSSM.lean`)

```lean
theorem SSM.toIntSSM {F : ι → Face} {einf : ℝ → ℝ} {K ξ K0 : ℝ} (h : SSM F einf K ξ K0) (hint : IntervalIntegrable einf MeasureTheory.volume 0 1) : IntSSM F (∫ s in (0:ℝ)..1, einf s) K ξ K0
```

- **Meant to be:** Theorem 3's hypothesis (SSM), uniform in s ∈ [0,1], with the referee's K₀/A.
- **Difference:** Needs e_∞ integrable; redundant for every family with arbitrarily small error terms (SSM.toIntSSM_of_small).

### `thm3b` (`mathlib/GumpMath/ChainSSM.lean`)

```lean
theorem thm3b {F : ι → Face} {cinf K ξ K0 ℓ : ℝ} (hK : 0 ≤ K) (hξ : 0 < ξ) (hK0 : 0 ≤ K0) (h : IntSSM F cinf K ξ K0) (g : ι) (hr : ∀ i, (ℓ - 2) / 2 ≤ (F g).r i) : |(F g).logTau - cinf * (F g).area| ≤ K * (F g).area * exp (-((ℓ - 2) / (2 * ξ))) + K0
```

- **Meant to be:** Theorem 3 (b): wrapped faces with shortest loop ℓ: |ln τ - c_∞ A| ≤ K A e^{-(ℓ-2)/2ξ}.
- **Difference:** Plus K₀; the geometric fact r_i ≥ (ℓ - 2)/2 is the hypothesis.

### `thm3c` (`mathlib/GumpMath/ChainSSM.lean`)

```lean
theorem thm3c {F : ι → Face} {cinf K ξ K0 C R : ℝ} (hK : 0 ≤ K) (hξ : 0 < ξ) (hK0 : 0 ≤ K0) (h : IntSSM F cinf K ξ K0) (g : ι) (d : (F g).V → ℕ) (hd : ∀ i, (F g).r i = d i) (hcount : ∀ r : ℕ, ((univ.filter (fun i => d i = r)).card : ℝ) ≤ C * R) (hCR : 0 ≤ C * R) : |(F g).logTau - cinf * (F g).area| ≤ K * (C * R / (1 - exp (-(1 / ξ)))) + K0
```

- **Meant to be:** Theorem 3 (c): polygons: |ln τ - c_∞ A| ≤ K Σ_r n_r e^{-r/ξ} ≤ K′·(rim length).
- **Difference:** Plus K₀; with integer distances and at most C·R cells at each distance as hypotheses, K′ = K C/(1 - e^{-1/ξ}).

### `thm3d` (`mathlib/GumpMath/ChainSSM.lean`)

```lean
theorem thm3d {F : ℕ → Face} {cinf K ξ K0 : ℝ} (hK0 : 0 ≤ K0) (h : IntSSM F cinf K ξ K0) (hA : Tendsto (fun n => ((F n).area : ℝ)) atTop atTop) (hloc : Tendsto (fun n => (∑ i, exp (-((F n).r i / ξ))) / (F n).area) atTop (𝓝 0)) : Tendsto (fun n => (F n).logTau / (F n).area) atTop (𝓝 cinf)
```

- **Meant to be:** Theorem 3 (d): along a sequence with rim/A → 0 and ℓ → ∞, ln τ / A → c_∞, the same number for rimmed and wrapped faces.
- **Difference:** Stated with A → ∞ and Σ_i e^{-r_i/ξ} = o(A) as the hypotheses.

### `tilt_riemann_bounds` (`mathlib/GumpMath/ChainTiltLimit.lean`)

```lean
theorem tilt_riemann_bounds (G : Face) (n : ℕ) (hn : 0 < n) : (1 / n) * ∑ k ∈ range n, tiltMean G.μ G.L.energy ((k + 1 : ℕ) / n) G.L.energy ≤ G.logTau ∧ G.logTau ≤ (1 / n) * ∑ k ∈ range n, tiltMean G.μ G.L.energy ((k : ℕ) / n) G.L.energy
```

- **Meant to be:** (new; THEOREMS.md Theorem 2's monotonicity, used quantitatively) ln τ from finitely many tilted means.
- **Difference:** New: (1/n)Σ_{k=1}^{n}⟨E⟩_{k/n} ≤ ln τ ≤ (1/n)Σ_{k=0}^{n-1}⟨E⟩_{k/n} on every face, a bracket of width ≤ ε_max A/n.

### `price_of_pointwise` (`mathlib/GumpMath/ChainTiltLimit.lean`)

```lean
theorem price_of_pointwise (F : ℕ → Face) (emax : ℝ) (hA : ∀ n, 0 < (F n).area) (hmax : ∀ n i x, (F n).L.cost i x ≤ emax) (f : ℝ → ℝ) (hlim : ∀ s ∈ Set.Ioc (0:ℝ) 1, Tendsto (fun n => tiltMean (F n).μ (F n).L.energy s (F n).L.energy / (F n).area) atTop (𝓝 (f s))) : Tendsto (fun n => (F n).logTau / (F n).area) atTop (𝓝 (∫ s in (0:ℝ)..1, f s))
```

- **Meant to be:** (new; replaces (SSM) in Theorem 3 (d)) the price per cell from a bulk limit at each tilt.
- **Difference:** New and weaker than (SSM): if ⟨E⟩_{s,G_n}/A_n → f(s) for every s ∈ (0,1] (no rate, no uniformity in s, no locality; jumps of f allowed), then ln τ/A → ∫₀¹ f. Two families have one price when their pointwise limits agree. Its hypothesis asks convergence at the jump point too; price_of_ae (the referee's) needs only almost every s.

### `SSM.einf_continuousOn` (`mathlib/GumpMath/ChainTiltLimit.lean`)

```lean
theorem SSM.einf_continuousOn {ι : Type*} {F : ι → Face} {einf : ℝ → ℝ} {K ξ K0 : ℝ} (h : SSM F einf K ξ K0) (hlarge : ∀ δ > 0, ∃ g, ∃ i : (F g).V, K * exp (-((F g).r i / ξ)) + K0 / (F g).area < δ) : ContinuousOn einf (Set.Icc 0 1)
```

- **Meant to be:** REVIEW.md A2.3 (the referee's argument): a jump of e_∞ makes (SSM) false, since every finite face's curve is continuous.
- **Difference:** Same, as a theorem: (SSM) on a family with arbitrarily small error terms forces e_∞ continuous on [0,1].

### `price_compare` (`mathlib/GumpMath/ChainTiltLimit.lean`)

```lean
theorem price_compare (G G' : Face) (hA : 0 < G.area) (hA' : 0 < G'.area) (n : ℕ) (hn : 0 < n) (δ w : ℝ) (hδ : ∀ k ≤ n, |tiltMean G.μ G.L.energy ((k : ℕ) / n) G.L.energy / G.area - tiltMean G'.μ G'.L.energy ((k : ℕ) / n) G'.L.energy / G'.area| ≤ δ) (hw : (tiltMean G.μ G.L.energy 0 G.L.energy - tiltMean G.μ G.L.energy 1 G.L.energy) / G.area ≤ w) (hw' : (tiltMean G'.μ G'.L.energy 0 G'.L.energy - tiltMean G'.μ G'.L.energy 1 G'.L.energy) / G'.area ≤ w) : |G.logTau / G.area - G'.logTau / G'.area| ≤ δ + w / n
```

- **Meant to be:** (new; the finite form of price_of_pointwise) two faces with the same per-cell tilted energy at finitely many tilts have nearly the same price.
- **Difference:** New: if the per-cell curves differ by ≤ δ at s = k/n and each falls by ≤ w over [0,1], then |ln τ/A − ln τ′/A′| ≤ δ + w/n.

### `price_of_ae` (`mathlib/GumpMath/ChainTiltLimit.lean`)

```lean
theorem price_of_ae (F : ℕ → Face) (emax : ℝ) (hA : ∀ n, 0 < (F n).area) (hmax : ∀ n i x, (F n).L.cost i x ≤ emax) (f : ℝ → ℝ) (hlim : ∀ᵐ s ∂volume, s ∈ Set.Ioc (0:ℝ) 1 → Tendsto (fun n => tiltMean (F n).μ (F n).L.energy s (F n).L.energy / (F n).area) atTop (𝓝 (f s))) : Tendsto (fun n => (F n).logTau / (F n).area) atTop (𝓝 (∫ s in (0:ℝ)..1, f s))
```

- **Meant to be:** (the referee's form of price_of_pointwise, taken over from ref-chain/RefChainVacuity.lean)
- **Difference:** ln τ/A → ∫₀¹f from convergence of ⟨E⟩_{s,G_n}/A_n for almost every s ∈ (0,1]: a first-order jump costs nothing even if the finite curves do not converge at the jump point.

### `SSM.toIntSSM_of_small` (`mathlib/GumpMath/ChainTiltLimit.lean`)

```lean
theorem SSM.toIntSSM_of_small {ι : Type*} {F : ι → Face} {einf : ℝ → ℝ} {K ξ K0 : ℝ} (h : SSM F einf K ξ K0) (hlarge : ∀ δ > 0, ∃ g, ∃ i : (F g).V, K * exp (-((F g).r i / ξ)) + K0 / (F g).area < δ) : IntSSM F (∫ s in (0:ℝ)..1, einf s) K ξ K0
```

- **Meant to be:** (taken over from the referee) (SSM) gives IntSSM with no integrability hypothesis.
- **Difference:** For families with arbitrarily small error terms. (Lean also has it under the referee's name SSM.toIntSSM'.)

### `SSM.tilt_limit` (`mathlib/GumpMath/ChainTiltLimit.lean`)

```lean
theorem SSM.tilt_limit {F : ℕ → Face} {einf : ℝ → ℝ} {K ξ K0 : ℝ} (h : SSM F einf K ξ K0) (hA : Tendsto (fun n => ((F n).area : ℝ)) atTop atTop) (hloc : Tendsto (fun n => (∑ i, exp (-((F n).r i / ξ))) / (F n).area) atTop (𝓝 0)) (s : ℝ) (hs : s ∈ Set.Icc (0:ℝ) 1) : Tendsto (fun n => tiltMean (F n).μ (F n).L.energy s (F n).L.energy / (F n).area) atTop (𝓝 (einf s))
```

- **Meant to be:** (taken over from the referee, RefChainSSM.lean) under (SSM) the per-cell tilted energy converges to e_∞ at every tilt.
- **Difference:** Along families with A → ∞ and Σ_i e^{-r_i/ξ} = o(A).

### `jump_refutes_SSM` (`mathlib/GumpMath/ChainTiltLimit.lean`)

```lean
theorem jump_refutes_SSM {F : ℕ → Face} {einf : ℝ → ℝ} {K ξ K0 : ℝ} (hA : Tendsto (fun n => ((F n).area : ℝ)) atTop atTop) (hloc : Tendsto (fun n => (∑ i, exp (-((F n).r i / ξ))) / (F n).area) atTop (𝓝 0)) (hlarge : ∀ δ > 0, ∃ g, ∃ i : (F g).V, K * exp (-((F g).r i / ξ)) + K0 / (F g).area < δ) (f : ℝ → ℝ) (hf : ∀ s ∈ Set.Icc (0:ℝ) 1, Tendsto (fun n => tiltMean (F n).μ (F n).L.energy s (F n).L.energy / (F n).area) atTop (𝓝 (f s))) (hjump : ¬ ContinuousOn f (Set.Icc 0 1)) : ¬ SSM F einf K ξ K0
```

- **Meant to be:** REVIEW.md A2.3 in full (taken over from the referee): a jump of the limiting per-cell tilted energy refutes (SSM).
- **Difference:** For families with large faces and arbitrarily small error terms, whatever e_∞, K, K₀.

## The price per cell (conditional on gluing inequalities)

### `price_exists_of_sub` (`mathlib/GumpMath/ChainPrice.lean`)

```lean
theorem price_exists_of_sub (a : ℕ → ℝ) (C : ℝ) (ha : ∀ n, 0 ≤ a n) (hsub : ∀ m n, a (m + n) ≤ a m + a n + C) : ∃ p, Tendsto (fun n => a n / n) atTop (𝓝 p) ∧ ∀ n, n ≠ 0 → p ≤ (a n + C) / n
```

- **Meant to be:** (README climb, line 6) the price per cell exists.
- **Difference:** Conditional: under a(m+n) ≤ a(m) + a(n) + C with a ≥ 0 (Fekete); then p ≤ (a n + C)/n for every n. The inequality is not proved for the surrogate.

### `price_exists_of_super` (`mathlib/GumpMath/ChainPrice.lean`)

```lean
theorem price_exists_of_super (a : ℕ → ℝ) (C' M : ℝ) (hM : ∀ n, n ≠ 0 → a n ≤ M * n) (hsup : ∀ m n, a m + a n - C' ≤ a (m + n)) : ∃ p, Tendsto (fun n => a n / n) atTop (𝓝 p) ∧ ∀ n, n ≠ 0 → (a n - C') / n ≤ p
```

- **Meant to be:** the same from the other side.
- **Difference:** Conditional: under a(m+n) ≥ a(m) + a(n) - C′ and a n ≤ M n; then p ≥ (a n - C′)/n. The inequality is the lower bound B2 in another form and is not proved.

### `price_interval` (`mathlib/GumpMath/ChainPrice.lean`)

```lean
theorem price_interval (a : ℕ → ℝ) (C C' : ℝ) (ha : ∀ n, 0 ≤ a n) (hsub : ∀ m n, a (m + n) ≤ a m + a n + C) (hsup : ∀ m n, a m + a n - C' ≤ a (m + n)) : ∃ p, Tendsto (fun n => a n / n) atTop (𝓝 p) ∧ ∀ n, n ≠ 0 → (a n - C') / n ≤ p ∧ p ≤ (a n + C) / n
```

- **Meant to be:** (README climb, line 6) a proved interval for the price from certified finite faces.
- **Difference:** Conditional on both gluing inequalities: p ∈ [(a n - C′)/n, (a n + C)/n] for every n ≥ 1.

## The instantiation interface (for GumpMath/Dice*.lean)

### `isQSD_of` (`mathlib/GumpMath/ChainInst.lean`)

```lean
theorem isQSD_of (P : Matrix S S ℝ) (o : S) (hP : ∀ x y, 0 ≤ P x y) (hrow : ∀ x, ∑ y, P x y = 1) (μ : S → ℝ) (lam : ℝ) (h0 : μ o = 0) (hnn : ∀ x, 0 ≤ μ x) (htot : ∑ x, μ x = 1) (heig : ∀ y, y ≠ o → ∑ x, μ x * P x y = lam * μ y) : (ofStochastic P o hP hrow).IsQSD (fun x => μ x) lam
```

- **Meant to be:** (the shape of Gump.Dice.IsQSD) a law on all states vanishing at the empty face and a left eigenvector on the others is a quasi-stationary law of the killed chain.
- **Difference:** Same.

### `surrogate_theorems` (`mathlib/GumpMath/ChainInst.lean`)

```lean
theorem surrogate_theorems {V : Type*} [Fintype V] (P : Matrix S S ℝ) (o : S) (hne : ∃ x, x ≠ o) (hP : ∀ x y, 0 ≤ P x y) (hrow : ∀ x, ∑ y, P x y = 1) (a : V → S → ℝ) (ha0 : ∀ i x, 0 ≤ a i x) (ha1 : ∀ i x, a i x < 1) (hprod : ∀ x, x ≠ o → P x o = ∏ i, (1 - a i x)) {ρ1 ρ2 : ℝ} (h1 : 0 < ρ1) (h1' : ρ1 < 1) (h2 : 0 < ρ2) (h2' : ρ2 < 1) (hatom : ∀ i x, atomMin ρ1 ρ2 ≤ 1 - a i x) : ∃ μ lam, (ofStochastic P o hP hrow).IsDominantQSD μ lam ∧ Real.log ((ofStochastic P o hP hrow).lifetime μ) = ∑ i, (ofStochastic_local P o hP hrow a ha0 ha1 hprod).price μ i ∧ Real.log ((ofStochastic P o hP hrow).lifetime μ) ≤ -Real.log (atomMin ρ1 ρ2) * Fintype.card V ∧ ∀ u, 1 / (1 - (ofStochastic P o hP hrow).Q u u) ≤ (ofStochastic P o hP hrow).lifetime μ
```

- **Meant to be:** Theorems 1 and 2 for S(G), from the surrogate's kernel as a stochastic matrix with the empty face absorbing.
- **Difference:** Hypotheses: P ≥ 0, rows sum to 1, P(x, ∅) = Π_i (1 − a_i(x)) with 0 ≤ a_i < 1, and 1 − a_i ≥ min(ρ1²ρ2, (1−ρ1)²(1−ρ2)). The law is the dominant QSD and the local factors are named (ofStochastic_local … a); also τ ≥ 1/(1 − Q u u).

### `bitP_row` (`mathlib/GumpMath/ChainBits.lean`)

```lean
theorem bitP_row (x : Fin (2 ^ A)) : ∑ y, bitP A a x y = 1
```

- **Meant to be:** (needed by the instantiation) the surrogate's kernel on bit masks is stochastic: Σ_y Π_{i<A}(a_i or 1 - a_i) = 1.
- **Difference:** For every a: a sum over bit masks of a product over bits factorises (sum_bits).

### `one_sub_aliveProbR_three` (`mathlib/GumpMath/ChainBits.lean`)

```lean
theorem one_sub_aliveProbR_three (ρ1 ρ2 : ℝ) (k : ℕ) (s : Bool) : 1 - aliveProbR ρ1 ρ2 2 1 k s = death3 ρ1 ρ2 s k
```

- **Meant to be:** (the instantiation) 1 - aliveProb with coins (2,1) is the death probability of ChainCoins.
- **Difference:** Same, for every k and state; aliveProbR is Gump.Dice.aliveProb transcribed over ℝ (by reading, not by a Lean proof).

### `bit_surrogate` (`mathlib/GumpMath/ChainBits.lean`)

```lean
theorem bit_surrogate (A : ℕ) (hA : 0 < A) (ρ1 ρ2 : ℝ) (h1 : 0 < ρ1) (h1' : ρ1 < 1) (h2 : 0 < ρ2) (h2' : ρ2 < 1) (m1 m2 : ℕ → ℕ) (k : ℕ → ℕ → ℕ) (hcell : ∀ (x : Fin (2 ^ A)) i, i < A → (m1 i = 2 ∧ m2 i = 1 ∧ k x i ≤ 6) ∨ (m1 i = 2 ∧ m2 i = 0 ∧ k x i ≤ 2)) : let a : ℕ → ℕ → ℝ := fun x i => aliveProbR ρ1 ρ2 (m1 i) (m2 i) (k x i) ((x : ℕ).testBit i) ∃ (hP : ∀ x y, 0 ≤ bitP A a x y) (μ : {x : Fin (2 ^ A) // x ≠ empty A} → ℝ) (lam : ℝ) (L : (ofStochastic (bitP A a) (empty A) hP bitP_row).LocalDeath (Fin A)), (ofStochastic (bitP A a) (empty A) hP bitP_row).IsDominantQSD μ lam ∧ (∀ (i : Fin A) (x : {x : Fin (2 ^ A) // x ≠ empty A}), L.dc i x = 1 - aliveProbR ρ1 ρ2 (m1 i) (m2 i) (k ((x : Fin (2 ^ A)) : ℕ) i) (((x : Fin (2 ^ A)) : ℕ).testBit i)) ∧ Real.log ((ofStochastic (bitP A a) (empty A) hP bitP_row).lifetime μ) = ∑ i, L.price μ i ∧ Real.log ((ofStochastic (bitP A a) (empty A) hP bitP_row).lifetime μ) ≤ -Real.log (atomMin ρ1 ρ2) * A ∧ ∀ u, 1 / (1 - (ofStochastic (bitP A a) (empty A) hP bitP_row).Q u u) ≤ (ofStochastic (bitP A a) (empty A) hP bitP_row).lifetime μ
```

- **Meant to be:** THEOREMS.md, Theorems 1 and 2 for S(G) on every face, in the bit-mask form of GumpMath/DiceDef.lean.
- **Difference:** Every face with A ≥ 1 cells whose cells have coins (2,1) and k ≤ 6, or (2,0) and k ≤ 2 (hull faces and strips included): the dominant QSD, the local factor of cell i named as 1 − aliveProbR(cell i) (repair D1: so ln τ = Σ_i c_i is about per-cell prices), ln τ ≤ ε_max·A, τ ≥ 1/(1 − Q u u). k is any function with those bounds, not tied to a neighbourhood; the face's m1, m2, k and the cast from ℚ are the remaining inputs.

### `bit_one_class` (`mathlib/GumpMath/ChainBits.lean`)

```lean
theorem bit_one_class (h0 : ∀ (x : Fin (2 ^ A)) i, i < A → 0 ≤ a x i) (h1 : ∀ (x : Fin (2 ^ A)) i, i < A → a x i < 1) (u : Fin (2 ^ A)) (hu0 : u ≠ empty A) (hu : ∀ i, i < A → 0 < a u i) (hreach : ∀ x, (ofStochastic (bitP A a) (empty A) (bitP_nonneg h0 (fun x i hi => (h1 x i hi).le)) bitP_row).CanSurvive x → ∃ k, 0 < ((ofStochastic (bitP A a) (empty A) (bitP_nonneg h0 (fun x i hi => (h1 x i hi).le)) bitP_row).Q ^ k) x ⟨u, hu0⟩) : ∃ μ lam, (ofStochastic (bitP A a) (empty A) (bitP_nonneg h0 (fun x i hi => (h1 x i hi).le)) bitP_row).IsQSD μ lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ ∀ ν lam', (ofStochastic (bitP A a) (empty A) (bitP_nonneg h0 (fun x i hi => (h1 x i hi).le)) bitP_row).IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam
```

- **Meant to be:** Lemma 0 on bit masks: the QSD is unique and charges every non-empty state.
- **Difference:** Hypotheses: a state u in which every cell can be alive next (on wrapped faces: one orientation, k = 2 everywhere), and every state that can survive reaches u (the geometric part, per face).

## Every wrapped face (H,K),(0,D) (rigour/geom.py `torus H K D`)

### `torus_finite` (`mathlib/GumpMath/ChainTorus.lean`)

```lean
theorem torus_finite (H K D : ℤ) (hH : 0 < H) (hD : 0 < D) : Finite (Torus H K D)
```

- **Meant to be:** (the setting) the translations of the wrapped face (H,K),(0,D) form a finite group.
- **Difference:** T = ℤ²/⟨(H,K),(0,D)⟩ in the basis E1, E2, for H, D > 0 (every class has a representative in [0,H)×[0,D)); torus_generated: generated by the images of (1,0) and (0,1).

### `wrapped_lemma0` (`mathlib/GumpMath/ChainTorus.lean`)

```lean
theorem wrapped_lemma0 : let C := (kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').toSubsetChain Irreducible (C.killed.block C.canLive) ∧ (∀ y, ¬ C.canLive y → ∀ z, C.killed.Q y z = 0) ∧ (∀ y : Living (Cell (Torus H K D)), 0 < C.killed.Q ⟨uX, uX_nonempty⟩ y) ∧ (∃ μ lam, C.killed.IsQSD μ lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ ∀ ν lam', C.killed.IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam)
```

- **Meant to be:** THEOREMS.md, Lemma 0, on every wrapped face.
- **Difference:** kagome_lemma0 on T = ℤ²/⟨(H,K),(0,D)⟩, for any Fintype and DecidableEq instances (one exists: torus_fintype).

### `wrapped_one_price` (`mathlib/GumpMath/ChainTorus.lean`)

```lean
theorem wrapped_one_price : ∃ μ lam, (kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.IsQSD μ lam ∧ 0 < lam ∧ (∀ (o : Orient) (p q : Torus H K D), (kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ (o, p) = (kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ (o, q)) ∧ Real.log ((kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.lifetime μ) = Fintype.card (Torus H K D) * ∑ o : Orient, (kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ (o, 0)
```

- **Meant to be:** THEOREMS.md, Theorem 2: one price per orientation on every wrapped face.
- **Difference:** Same, log τ = |T|·(c_X + c_Y + c_Z); |T| = HD is torus_card, and wrapped_one_price_HD states log τ = HD·(c_X + c_Y + c_Z).

### `wrapped_upper_bound` (`mathlib/GumpMath/ChainTorus.lean`)

```lean
theorem wrapped_upper_bound {μ : Living (Cell (Torus H K D)) → ℝ} {lam : ℝ} (hμ : (kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.IsQSD μ lam) : Real.log ((kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.lifetime μ) ≤ -Real.log (atomMin ρ1 ρ2) * (3 * Fintype.card (Torus H K D))
```

- **Meant to be:** THEOREMS.md, Theorem 1 on every wrapped face.
- **Difference:** ln τ ≤ ε_max·3|T| for every QSD.

### `wrapped_rotation` (`mathlib/GumpMath/ChainTorus.lean`)

```lean
theorem wrapped_rotation (H K D : ℤ) [Fintype (Torus H K D)] [DecidableEq (Torus H K D)] (hl1 : (K, -H - K) ∈ lattice H K D) (hl2 : (D, -D) ∈ lattice H K D) {ρ1 ρ2 : ℝ} (h1 : 0 < ρ1) (h1' : ρ1 < 1) (h2 : 0 < ρ2) (h2' : ρ2 < 1) : ∃ μ lam, (kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.IsQSD μ lam ∧ 0 < lam ∧ (∀ c c' : Cell (Torus H K D), (kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ c = (kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ c') ∧ Real.log ((kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.lifetime μ) = 3 * Fintype.card (Torus H K D) * (kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ (Orient.X, 0)
```

- **Meant to be:** THEOREMS.md, Theorem 2: c_X = c_Y = c_Z when Λ is invariant under the rotation by 2π/3.
- **Difference:** Invariance stated as (K, -H-K) ∈ Λ and (D, -D) ∈ Λ (the images of the two periods under (a,b) ↦ (b, -a-b)).

### `torus_2_0_2_one_price` (`mathlib/GumpMath/ChainTorus.lean`)

```lean
theorem torus_2_0_2_one_price [Fintype (Torus 2 0 2)] [DecidableEq (Torus 2 0 2)] {ρ1 ρ2 : ℝ} (h1 : 0 < ρ1) (h1' : ρ1 < 1) (h2 : 0 < ρ2) (h2' : ρ2 < 1) : ∃ μ lam, (kernel (te1 2 0 2) (te2 2 0 2) ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.IsQSD μ lam ∧ 0 < lam ∧ (∀ c c' : Cell (Torus 2 0 2), (kernel (te1 2 0 2) (te2 2 0 2) ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ c = (kernel (te1 2 0 2) (te2 2 0 2) ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ c') ∧ Real.log ((kernel (te1 2 0 2) (te2 2 0 2) ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.lifetime μ) = 3 * Fintype.card (Torus 2 0 2) * (kernel (te1 2 0 2) (te2 2 0 2) ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ (Orient.X, 0)
```

- **Meant to be:** (example) the 12-cell torus (2,0),(0,2) of rigour/data/exact.csv.
- **Difference:** Unique QSD and ln τ = 3|T|·c, one price per cell; torus_2_0_2_twelve states ln τ = 12·c. The number c is not computed in Lean.

### `torus_card` (`mathlib/GumpMath/ChainTorus.lean`)

```lean
theorem torus_card (H K D : ℤ) (hH : 0 < H) (hD : 0 < D) [Fintype (Torus H K D)] : (Fintype.card (Torus H K D) : ℤ) = H * D
```

- **Meant to be:** (rows wrapped_one_price, torus_2_0_2_one_price) |T| = HD.
- **Difference:** Same: |ℤ²/⟨(H,K),(0,D)⟩| = H·D for H, D > 0 (the representatives [0,H)×[0,D) are a bijection, torusRep_bijective).

### `wrapped_one_price_HD` (`mathlib/GumpMath/ChainTorus.lean`)

```lean
theorem wrapped_one_price_HD : ∃ μ lam, (kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.IsQSD μ lam ∧ 0 < lam ∧ (∀ ν lam', (kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam) ∧ (∀ (o : Orient) (p q : Torus H K D), (kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ (o, p) = (kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ (o, q)) ∧ Real.log ((kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.lifetime μ) = (H : ℝ) * D * ∑ o : Orient, (kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ (o, 0)
```

- **Meant to be:** THEOREMS.md, Theorem 2: ln τ(Λ) = (A/3)(c_X + c_Y + c_Z) on every wrapped face.
- **Difference:** Same, A = 3HD, for the unique QSD with λ > 0.

### `wrapped_rotation_HD` (`mathlib/GumpMath/ChainTorus.lean`)

```lean
theorem wrapped_rotation_HD (hl1 : (K, -H - K) ∈ lattice H K D) (hl2 : (D, -D) ∈ lattice H K D) : ∃ μ lam, (kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.IsQSD μ lam ∧ 0 < lam ∧ (∀ c c' : Cell (Torus H K D), (kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ c = (kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ c') ∧ Real.log ((kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.lifetime μ) = 3 * (H : ℝ) * D * (kernel (te1 H K D) (te2 H K D) ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ (Orient.X, 0)
```

- **Meant to be:** THEOREMS.md, Theorem 2: on rotation-invariant tori one price per cell, ln τ = A·c.
- **Difference:** Same, ln τ = 3HD·c.

### `torus_2_0_2_twelve` (`mathlib/GumpMath/ChainTorus.lean`)

```lean
theorem torus_2_0_2_twelve [Fintype (Torus 2 0 2)] [DecidableEq (Torus 2 0 2)] {ρ1 ρ2 : ℝ} (h1 : 0 < ρ1) (h1' : ρ1 < 1) (h2 : 0 < ρ2) (h2' : ρ2 < 1) : ∃ μ lam, (kernel (te1 2 0 2) (te2 2 0 2) ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.IsQSD μ lam ∧ 0 < lam ∧ (∀ c c' : Cell (Torus 2 0 2), (kernel (te1 2 0 2) (te2 2 0 2) ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ c = (kernel (te1 2 0 2) (te2 2 0 2) ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ c') ∧ Real.log ((kernel (te1 2 0 2) (te2 2 0 2) ρ1 ρ2 h1 h1' h2 h2').toSubsetChain.killed.lifetime μ) = 12 * (kernel (te1 2 0 2) (te2 2 0 2) ρ1 ρ2 h1 h1' h2 h2').localDeath.price μ (Orient.X, 0)
```

- **Meant to be:** (example) the 12-cell torus (2,0),(0,2): ln τ = 12·c.
- **Difference:** Same; c is not computed in Lean.

## The dice surrogate's lifetime: kernel-checked certificates (rigour/README.md, THEOREMS.md; mathlib/GumpMath/Dice*.lean)

### `hull3_lifetime` (`mathlib/GumpMath/DiceHull3.lean`)

```lean
theorem hull3_lifetime (t : ℕ) : (0.72 : ℚ) * 0.9165673655948901373 ^ t ≤ (hull 3).survival ρ1 ρ2 t (hull 3).full ∧ ∀ x, (hull 3).survival ρ1 ρ2 t x ≤ 1384 * 0.9165673655948901374 ^ t
```

- **Meant to be:** rigour/README.md claim 3: the 9-cell hull triangle R = 3 at (0.44, 0.42), ln τ = 2.4837157463 (h = 8.3432634405e-02, dense.py and qsd.c).
- **Difference:** Weaker than the README's number in one respect and different in kind: it pins the decay rate λ to 19 digits for every t, but its constants are loose (the true sup over t of P_x(T > t)/λ^t is about 1.63, against the stated 1384; ref-dice REVIEW.md). ln τ itself is hull3_tau. The chain is `Face.P` of DiceDef.lean (tied to dense.py by dice_tie.py and, exactly, by the referee's kernel).

### `hull3_tau` (`mathlib/GumpMath/DiceHull3.lean`)

```lean
theorem hull3_tau (μ : Fin (2 ^ (hull 3).A) → ℝ) (lam : ℝ) (hq : IsQSD (hull 3) ρ1 ρ2 μ lam) : (0.9165673655948901373 : ℝ) ≤ lam ∧ lam ≤ 0.9165673655948901374 ∧ 2.4837157463 < -Real.log (1 - lam) ∧ -Real.log (1 - lam) < 2.4837157464
```

- **Meant to be:** the same row: ln τ = 2.4837157463, τ := E_μ T = 1/h for the quasi-stationary law μ.
- **Difference:** For every quasi-stationary law (μ, λ) (IsQSD: a probability vector on the non-empty states with μQ = λμ), 0.9165673655948901373 ≤ λ ≤ 0.9165673655948901374 and 2.4837157463 < -ln(1-λ) < 2.4837157464. Existence and uniqueness of μ (Lemma 0) are not proved here; the statement is vacuous if no QSD exists.

### `torus103_tau` (`mathlib/GumpMath/DiceTorus103.lean`)

```lean
theorem torus103_tau (μ : Fin (2 ^ (torus 1 0 3).A) → ℝ) (lam : ℝ) (hq : IsQSD (torus 1 0 3) ρ1 ρ2 μ lam) (hlam : 0 < lam) : (0.9664099275695942426 : ℝ) ≤ lam ∧ lam ≤ 0.9664099275695942427 ∧ 3.3935247190 < -Real.log (1 - lam) ∧ -Real.log (1 - lam) < 3.3935247191
```

- **Meant to be:** README claim 3: wrapped face (1,0),(0,3), ln τ = 3.3935247191.
- **Difference:** 3.3935247190 < ln τ < 3.3935247191 for every QSD with λ > 0 (a QSD with λ = 0 exists here: the point mass on the full face, which dies surely).

### `torus113_tau` (`mathlib/GumpMath/DiceTorus113.lean`)

```lean
theorem torus113_tau (μ : Fin (2 ^ (torus 1 1 3).A) → ℝ) (lam : ℝ) (hq : IsQSD (torus 1 1 3) ρ1 ρ2 μ lam) (hlam : 0 < lam) : (0.9324323935928482210 : ℝ) ≤ lam ∧ lam ≤ 0.9324323935928482211 ∧ 2.6946266059 < -Real.log (1 - lam) ∧ -Real.log (1 - lam) < 2.6946266060
```

- **Meant to be:** README claim 3: wrapped face (1,1),(0,3), ln τ = 2.6946266059.
- **Difference:** 2.6946266059 < ln τ < 2.6946266060, every QSD with λ > 0.

### `strip13_tau` (`mathlib/GumpMath/DiceStrip13.lean`)

```lean
theorem strip13_tau (μ : Fin (2 ^ (strip 1 3).A) → ℝ) (lam : ℝ) (hq : IsQSD (strip 1 3) ρ1 ρ2 μ lam) : (0.9391216736592712685 : ℝ) ≤ lam ∧ lam ≤ 0.9391216736592712686 ∧ 2.7988780569 < -Real.log (1 - lam) ∧ -Real.log (1 - lam) < 2.7988780570
```

- **Meant to be:** README claim 3: free strip 1×3, ln τ = 2.7988780569.
- **Difference:** 2.7988780569 < ln τ < 2.7988780570, every QSD.

### `patch13_tau` (`mathlib/GumpMath/DicePatch13.lean`)

```lean
theorem patch13_tau (μ : Fin (2 ^ (patch 1 3).A) → ℝ) (lam : ℝ) (hq : IsQSD (patch 1 3) ρ1 ρ2 μ lam) : (0.8474738060566295030 : ℝ) ≤ lam ∧ lam ≤ 0.8474738060566295031 ∧ 1.8804189341 < -Real.log (1 - lam) ∧ -Real.log (1 - lam) < 1.8804189342
```

- **Meant to be:** README claim 3: patch 1×3, ln τ = 1.8804189341.
- **Difference:** Bounds as stated in the theorem, every QSD.

### `torus113_lifetime` (`mathlib/GumpMath/DiceTorus113.lean`)

```lean
theorem torus113_lifetime (t : ℕ) : (0.71 : ℚ) * 0.9324323935928482210 ^ t ≤ (torus 1 1 3).survival ρ1 ρ2 t ⟨73, by decide⟩ ∧ ∀ x, (torus 1 1 3).survival ρ1 ρ2 (t + 1) x ≤ 9.86 * 0.9324323935928482211 ^ (t + 1)
```

- **Meant to be:** the survival form for the wrapped face (1,1),(0,3).
- **Difference:** Lower bound from the state with the cells of orientation x alive (the full face dies surely); the upper bound from t+1 on, for every state.

## Both exits at 9 cells (rigour/README.md claim 4; mathlib/GumpMath/DiceExit*.lean)

### `torus113_bust` (`mathlib/GumpMath/DiceTorus113Exit.lean`)

```lean
theorem torus113_bust (μ : Fin (2 ^ (torus 1 1 3).A) → ℝ) (lam : ℝ) (hq : IsQSD (torus 1 1 3) ρ1 ρ2 μ lam) (hlam : 0 < lam) : 0.936852 < (torus 1 1 3).bustShare ρ1 ρ2 6 μ lam ∧ (torus 1 1 3).bustShare ρ1 ρ2 6 μ lam < 0.936853
```

- **Meant to be:** README claim 4: wrapped (1,1),(0,3), bust share 0.9369 (qsd.c halffall_share K=6: a fall of ≥ ⌈A/2⌉ cells in one generation among the last 6 transitions).
- **Difference:** bustShare 6 μ λ ∈ (0.936852, 0.936853) for every QSD with λ > 0. bustShare is defined as 1 - μ·noBust 6 / (λ^5 (1-λ)); that this is the share of the death flux is the stationarity argument in DiceExit.lean's header, in prose, not formalised (it is now a theorem in path form: `flux_share`, `torus113_bust_flux`). The share is the stationary share of the death flux (deaths from the quasi-stationary law), not the share of all deaths from a fixed start (on this torus, from state 73, that share is 0.934, ref-dice second review).

### `hull3_bust` (`mathlib/GumpMath/DiceHull3Exit.lean`)

```lean
theorem hull3_bust (μ : Fin (2 ^ (hull 3).A) → ℝ) (lam : ℝ) (hq : IsQSD (hull 3) ρ1 ρ2 μ lam) : 0.017017 < (hull 3).bustShare ρ1 ρ2 6 μ lam ∧ (hull 3).bustShare ρ1 ρ2 6 μ lam < 0.017018
```

- **Meant to be:** README claim 4: triangle R = 3, bust share 0.0170: a rimmed face dies by the fade.
- **Difference:** bustShare 6 ∈ (0.017017, 0.017018) for every QSD; same caveat. The share is the stationary share of the death flux (deaths from the quasi-stationary law), not the share of all deaths from a fixed start (from the full hull face it is about 0.152, ref-dice).

## Theorem 1 for every size (rigour/THEOREMS.md Theorem 1; mathlib/GumpMath/DiceBound.lean)

### `survival_le_all` (`mathlib/GumpMath/DiceBound.lean`)

```lean
theorem survival_le_all (F : Face) (ρ1 ρ2 : ℚ) (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) (hc : ∀ q, F.coin q = true) : ∀ (t : ℕ) (x : Fin (2 ^ F.A)), F.survival ρ1 ρ2 t x ≤ (1 - delta0 ρ1 ρ2 ^ F.A) ^ t
```

- **Meant to be:** THEOREMS.md Theorem 1 (B1): ln τ ≤ ε_max·A, ε_max = -ln min(ρ1²ρ2, (1-ρ1)²(1-ρ2)).
- **Difference:** Survival form, for every face whose points beneath all carry coins (every wrapped face and strip, every size) and all densities in [0,1]: P_x(T > t) ≤ (1 - δ₀^A)^t. The middle term E_μ[E] (Jensen) is not formalised; hull faces (corners with two coins) are not covered.

### `qsd_le_all` (`mathlib/GumpMath/DiceBound.lean`)

```lean
theorem qsd_le_all (F : Face) (ρ1 ρ2 : ℚ) (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) (hc : ∀ q, F.coin q = true) (μ : Fin (2 ^ F.A) → ℝ) (lam : ℝ) (hq : IsQSD F ρ1 ρ2 μ lam) : lam ≤ 1 - ((delta0 ρ1 ρ2 ^ F.A : ℚ) : ℝ)
```

- **Meant to be:** the same, eigenvalue form.
- **Difference:** λ ≤ 1 - δ₀^A for every QSD.

### `lntau_le_all` (`mathlib/GumpMath/DiceBound.lean`)

```lean
theorem lntau_le_all (F : Face) (hc : ∀ q, F.coin q = true) (μ : Fin (2 ^ F.A) → ℝ) (lam : ℝ) (hq : IsQSD F ρ1 ρ2 μ lam) (hA : 0 < F.A) : -Real.log (1 - lam) < 2.5095 * F.A
```

- **Meant to be:** THEOREMS.md: ε_max = 2.509 at (0.44, 0.42).
- **Difference:** ln τ < 2.5095·A for every QSD of every such face.

### `lntau_le_regular` (`mathlib/GumpMath/DiceBound2.lean`)

```lean
theorem lntau_le_regular (F : Face) (hc : ∀ q, F.coin q = true) (hr : F.regular) (μ : Fin (2 ^ F.A) → ℝ) (lam : ℝ) (hq : IsQSD F ρ1 ρ2 μ lam) (hA : 0 < F.A) : -Real.log (1 - lam) < 1.9228 * F.A
```

- **Meant to be:** THEOREMS.md Theorem 1, sharpened (not in the source): a finite local inequality that bounds every wrapped face at once.
- **Difference:** For every face with all its coins that is regular (six neighbour slots per cell, each cell in six slots: every wrapped face; `regular` is checked here for the tori (1,0),(0,3), (1,1),(0,3), (2,0),(0,2) only, not proved for the general torus), ln τ < 1.9228·A for every QSD (δ₁ = 0.1462 from a weight 152/125 on every live-dead edge; the weights cancel).

## Second task, 2026-11-24 14:00–15:30 UTC: the exits as path statements; Theorem 1 on every hull face (mathlib/GumpMath/DiceFlux.lean, DiceHull.lean, DiceBound3.lean, DiceHullAll.lean)

### `flux_share` (`mathlib/GumpMath/DiceFlux.lean`)

```lean
theorem flux_share (F : Face) (ρ1 ρ2 : ℚ) (μ : Fin (2 ^ F.A) → ℝ) (lam : ℝ) (hq : IsQSD F ρ1 ρ2 μ lam) (h0 : 0 < lam) (h1 : lam < 1) (K : ℕ) (hK : 1 ≤ K) (m : ℕ) : (∑ x, μ x * (F.pathE ρ1 ρ2 (m + K) (fun l => if (F.dies l && F.bustLast K l) = true then 1 else 0) x : ℝ)) / (∑ x, μ x * (F.pathE ρ1 ρ2 (m + K) (fun l => if F.dies l = true then 1 else 0) x : ℝ)) = F.bustShare ρ1 ρ2 K μ lam
```

- **Meant to be:** rigour/README.md claim 4 and qsd.c halffall_share: the share of the quasi-stationary death flux whose last K transitions contain a fall of at least half the face.
- **Difference:** Path form, every generation: for every QSD (μ, λ) with 0 < λ < 1, K ≥ 1, m ≥ 0, P_μ(T = m+K, bust in the last K) / P_μ(T = m+K) = bustShare K μ λ, with paths summed explicitly (pathE: every list of m+K states with the product of its transition probabilities). Replaces the prose step of DiceExit.lean. The sum over all generations is not formed (every generation has the same ratio). The share is the stationary share of the death flux (deaths from the quasi-stationary law), not the share of all deaths from a fixed start (from the full hull face it is about 0.152, ref-dice).

### `death_flux` (`mathlib/GumpMath/DiceFlux.lean`)

```lean
theorem death_flux (F : Face) (ρ1 ρ2 : ℚ) (μ : Fin (2 ^ F.A) → ℝ) (lam : ℝ) (hq : IsQSD F ρ1 ρ2 μ lam) (n : ℕ) : ∑ x, μ x * (F.pathE ρ1 ρ2 (n + 1) (fun l => if F.dies l = true then 1 else 0) x : ℝ) = lam ^ n * (1 - lam)
```

- **Meant to be:** From the QSD the death time is geometric: P_μ(T = n+1) = λ^n (1-λ).
- **Difference:** Same, on the explicit path sum.

### `hull3_bust_flux` (`mathlib/GumpMath/DiceFlux.lean`)

```lean
theorem hull3_bust_flux (μ : Fin (2 ^ (hull 3).A) → ℝ) (lam : ℝ) (hq : IsQSD (hull 3) ρ1 ρ2 μ lam) (m : ℕ) : 0.017017 < (∑ x, μ x * ((hull 3).pathE ρ1 ρ2 (m + 6) (fun l => if ((hull 3).dies l && (hull 3).bustLast 6 l) = true then 1 else 0) x : ℝ)) / (∑ x, μ x * ((hull 3).pathE ρ1 ρ2 (m + 6) (fun l => if (hull 3).dies l = true then 1 else 0) x : ℝ)) ∧ (∑ x, μ x * ((hull 3).pathE ρ1 ρ2 (m + 6) (fun l => if ((hull 3).dies l && (hull 3).bustLast 6 l) = true then 1 else 0) x : ℝ)) / (∑ x, μ x * ((hull 3).pathE ρ1 ρ2 (m + 6) (fun l => if (hull 3).dies l = true then 1 else 0) x : ℝ)) < 0.017018
```

- **Meant to be:** README claim 4: triangle R = 3, bust share 0.0170 (a rimmed face dies by the fade).
- **Difference:** For every QSD and every generation m+6, the path share is in (0.017017, 0.017018). The share is the stationary share of the death flux (deaths from the quasi-stationary law), not the share of all deaths from a fixed start (from the full hull face it is about 0.152, ref-dice).

### `torus113_bust_flux` (`mathlib/GumpMath/DiceFlux.lean`)

```lean
theorem torus113_bust_flux (μ : Fin (2 ^ (torus 1 1 3).A) → ℝ) (lam : ℝ) (hq : IsQSD (torus 1 1 3) ρ1 ρ2 μ lam) (hlam : 0 < lam) (m : ℕ) : 0.936852 < (∑ x, μ x * ((torus 1 1 3).pathE ρ1 ρ2 (m + 6) (fun l => if ((torus 1 1 3).dies l && (torus 1 1 3).bustLast 6 l) = true then 1 else 0) x : ℝ)) / (∑ x, μ x * ((torus 1 1 3).pathE ρ1 ρ2 (m + 6) (fun l => if (torus 1 1 3).dies l = true then 1 else 0) x : ℝ)) ∧ (∑ x, μ x * ((torus 1 1 3).pathE ρ1 ρ2 (m + 6) (fun l => if ((torus 1 1 3).dies l && (torus 1 1 3).bustLast 6 l) = true then 1 else 0) x : ℝ)) / (∑ x, μ x * ((torus 1 1 3).pathE ρ1 ρ2 (m + 6) (fun l => if (torus 1 1 3).dies l = true then 1 else 0) x : ℝ)) < 0.936853
```

- **Meant to be:** README claim 4: wrapped (1,1),(0,3), bust share 0.9369.
- **Difference:** For every QSD with λ > 0 and every generation m+6, in (0.936852, 0.936853). The share is the stationary share of the death flux (deaths from the quasi-stationary law), not the share of all deaths from a fixed start (on this torus the full face dies surely; from state 73 the share of all deaths is 0.934, ref-dice).

### `lntau_le_hull` (`mathlib/GumpMath/DiceHull.lean`)

```lean
theorem lntau_le_hull (R : ℕ) (μ : Fin (2 ^ (hull R).A) → ℝ) (lam : ℝ) (hq : IsQSD (hull R) ρ1 ρ2 μ lam) (hA : 0 < (hull R).A) : -Real.log (1 - lam) < 2.5095 * (hull R).A
```

- **Meant to be:** THEOREMS.md Theorem 1 (B1) on hull faces, whose corners have two coins.
- **Difference:** Every R: ln τ < 2.5095·A for every QSD of hull R (hull_cells: corners have coins (2,0) and degree ≤ 2, every other cell (2,1)); survival_le_hull for every state and t.

### `lntau_le_hull_all` (`mathlib/GumpMath/DiceHullAll.lean`)

```lean
theorem lntau_le_hull_all (R : ℕ) (μ : Fin (2 ^ (hull R).A) → ℝ) (lam : ℝ) (hq : IsQSD (hull R) ρ1 ρ2 μ lam) (hA : 0 < (hull R).A) : -Real.log (1 - lam) < 2.2165 * (hull R).A
```

- **Meant to be:** The weighted local inequality applied to hull faces (not in the source).
- **Difference:** Every R: ln τ < 2.2165·A for every QSD of hull R (weight 1341/1000 on live–dead slots; hull_balanced and hull_type: degrees 6/4/2 with coins (2,1)/(2,1)/(2,0), proved for every R; type_check by the kernel).

### `torus_regular` (`mathlib/GumpMath/DiceTorusReg.lean`)

```lean
theorem torus_regular (H K D : ℕ) (hH : 0 < H) (hD : 0 < D) : (torus H K D).regular
```

- **Meant to be:** (needed for the weighted bound on wrapped faces) every wrapped face has six neighbour slots per cell and every cell is in six slots.
- **Difference:** Every torus H K D with H, D > 0 (Face.regular), from the reduction modulo the period lattice (Tr_shift, Tr_sub, Tr_id) and the symmetry red_symm.

### `lntau_le_torus` (`mathlib/GumpMath/DiceTorusReg.lean`)

```lean
theorem lntau_le_torus (H K D : ℕ) (hH : 0 < H) (hD : 0 < D) (μ : Fin (2 ^ (torus H K D).A) → ℝ) (lam : ℝ) (hq : IsQSD (torus H K D) ρ1 ρ2 μ lam) (hA : 0 < (torus H K D).A) : -Real.log (1 - lam) < 1.9228 * (torus H K D).A
```

- **Meant to be:** The weighted local inequality on wrapped faces (not in the source).
- **Difference:** Every wrapped face (H, D > 0): ln τ < 1.9228·A for every QSD. Replaces the per-face checks of DiceRegular.lean.

### `qsd_mean` (`mathlib/GumpMath/DiceMean.lean`)

```lean
theorem qsd_mean (F : Face) (ρ1 ρ2 : ℚ) (h0 : ∀ y : Fin (2 ^ F.A), (y : ℕ) ≠ 0 → F.P ρ1 ρ2 F.empty y = 0) (μ : Fin (2 ^ F.A) → ℝ) (lam : ℝ) (hq : IsQSD F ρ1 ρ2 μ lam) (hl0 : 0 ≤ lam) (hl1 : lam < 1) : ∑' t : ℕ, ∑ x, μ x * (F.survival ρ1 ρ2 t x : ℝ) = 1 / (1 - lam)
```

- **Meant to be:** rigour/README.md: τ := E_μ T = 1/h, h = 1 − λ, for the quasi-stationary law μ.
- **Difference:** Same, as Σ_t P_μ(T > t) = 1/(1 − λ) for every QSD with 0 ≤ λ < 1 on any face whose ∅ is absorbing (qsd_survival: P_μ(T > t) = λ^t). Proved by the referee ref-dice (QsdSurvival.lean, 003cb73), taken over in DiceMean.lean; qsd_mean_all, hull3_mean, qsd_mean_hull instantiate it.

## The link: Theorems 1 and 2 and Lemma 0 for the dice agent's Face.P (GumpMath/Link*.lean)

### `P_cast` (`mathlib/GumpMath/LinkBridge.lean`)

```lean
theorem P_cast (F : Face) (ρ1 ρ2 : ℚ) (x y : Fin (2 ^ F.A)) : ((F.P ρ1 ρ2 x y : ℚ) : ℝ) = bitP F.A (aR F ρ1 ρ2) x y
```

- **Meant to be:** (the chain notes' instantiation step (1)) Face.P over ℝ is the chain arm's bitP.
- **Difference:** Same, for every Gump.Dice.Face and all ρ1, ρ2 (aliveProb_cast: the dice agent's binomial sums cast to ℝ are aliveProbR).

### `toDice` (`mathlib/GumpMath/LinkBridge.lean`)

```lean
theorem toDice (F : Face) {ρ1 ρ2 : ℚ} (hd : Dens ρ1 ρ2) {μ : {x : Fin (2 ^ F.A) // x ≠ F.empty} → ℝ} {lam : ℝ} (h : (chain F hd).IsQSD μ lam) : IsQSD F ρ1 ρ2 (extend F μ) lam
```

- **Meant to be:** (the bridge) the chain's quasi-stationary laws are the dice agent's Gump.Dice.IsQSD.
- **Difference:** Extension by 0 at the empty face; ofDice is the converse.

### `face_theorems` (`mathlib/GumpMath/LinkBridge.lean`)

```lean
theorem face_theorems (F : Face) {ρ1 ρ2 : ℚ} (hs : SDens ρ1 ρ2) (hc : CellsOK F) (hA : 0 < F.A) : ∃ μ lam, (chain F hs.dens).IsDominantQSD μ lam ∧ IsQSD F ρ1 ρ2 (extend F μ) lam ∧ (∀ i x, (localDeath F hs hc).dc i x = 1 - ((F.a ρ1 ρ2 x i : ℚ) : ℝ)) ∧ Real.log ((chain F hs.dens).lifetime μ) = ∑ i, (localDeath F hs hc).price μ i ∧ Real.log ((chain F hs.dens).lifetime μ) ≤ -Real.log (atomMin (ρ1 : ℝ) (ρ2 : ℝ)) * F.A ∧ ∀ u, 1 / (1 - (chain F hs.dens).Q u u) ≤ (chain F hs.dens).lifetime μ
```

- **Meant to be:** THEOREMS.md, Theorems 1 and 2, for Face.P itself: the dominant QSD, ln τ = Σ_i c_i with c_i the price of cell i's own death probability, ln τ ≤ ε_max·A.
- **Difference:** For every Face whose cells have coins (2,1), or (2,0) with at most two neighbours (CellsOK), at 0 < ρ1, ρ2 < 1; the chain is ofStochastic of (F.P : ℝ) at F.empty. face_theorems_allcoins: every face with all its coins.

### `aliveProbR_pos_iff` (`mathlib/GumpMath/LinkUnique.lean`)

```lean
theorem aliveProbR_pos_iff {ρ1 ρ2 : ℝ} (h0 : 0 < ρ1) (h1 : ρ1 < 1) (h2 : 0 < ρ2) (h3 : ρ2 < 1) (m1 m2 k : ℕ) (s : Bool) : 0 < aliveProbR ρ1 ρ2 m1 m2 k s ↔ canB m1 m2 k s = true
```

- **Meant to be:** (Lemma 0, step (1), for the coin law) a cell can be alive next iff some coin outcome puts k + heads in the window.
- **Difference:** For 0 < ρ1, ρ2 < 1, any coin counts.

### `face_class` (`mathlib/GumpMath/LinkUnique.lean`)

```lean
theorem face_class : ∃ hu' : u < 2 ^ F.A, (∀ y, 0 < (chain F hs.dens).Q ⟨⟨u, hu'⟩, u_ne F c htab hc u nxt dist huOK hR hu'⟩ y) ∧ ∀ x, (chain F hs.dens).CanSurvive x → ∃ k, 0 < ((chain F hs.dens).Q ^ k) x ⟨⟨u, hu'⟩, u_ne F c htab hc u nxt dist huOK hR hu'⟩
```

- **Meant to be:** THEOREMS.md, Lemma 0, face by face: u leads to every living state in one step and every state that can survive leads to u.
- **Difference:** From a certificate (u, nxt, dist) checked by the kernel against the dice agent's checked tables (uOK, reachOK).

### `face_lifetime` (`mathlib/GumpMath/LinkUnique.lean`)

```lean
theorem face_lifetime (F : Face) (c : Data) (htab : c.tabOK F = true) {ρ1 ρ2 : ℚ} (hs : SDens ρ1 ρ2) (hcd : cellsD c F.A = true) (hA : 0 < F.A) (u : ℕ) (nxt dist : List ℕ) (huOK : uOK c F.A u = true) (hR : reachOK c F.A u nxt dist = true) (lo hi a b : ℝ) (hτ : ∀ μ lam, IsQSD F ρ1 ρ2 μ lam → 0 < lam → lo ≤ lam ∧ lam ≤ hi ∧ a < -Real.log (1 - lam) ∧ -Real.log (1 - lam) < b) : ∃ μ lam, (chain F hs.dens).IsDominantQSD μ lam ∧ IsQSD F ρ1 ρ2 (extend F μ) lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ (∀ ν lam', (chain F hs.dens).IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam) ∧ lo ≤ lam ∧ lam ≤ hi ∧ a < Real.log ((chain F hs.dens).lifetime μ) ∧ Real.log ((chain F hs.dens).lifetime μ) < b ∧ (∀ i x, (localDeath F hs (cellsOK_of_tab F c htab hcd)).dc i x = 1 - ((F.a ρ1 ρ2 x i : ℚ) : ℝ)) ∧ Real.log ((chain F hs.dens).lifetime μ) = ∑ i, (localDeath F hs (cellsOK_of_tab F c htab hcd)).price μ i ∧ (∃ m M : ℝ, 0 < m ∧ m ≤ M ∧ (∀ t x, (chain F hs.dens).CanSurvive x → m / M * lam ^ t ≤ (chain F hs.dens).survFrom t x) ∧ (∀ t x, (chain F hs.dens).survFrom (t + 1) x ≤ M / m * lam ^ t))
```

- **Meant to be:** (the assembly) the lifetime theorem of a certified face.
- **Difference:** Given the tables, the reachability certificate and the dice agent's interval for λ for every QSD with λ > 0.

### `price_sym` (`mathlib/GumpMath/LinkSym.lean`)

```lean
theorem price_sym (htab : c.tabOK F = true) (hsym : c.symOK F.A σ I = true) {ρ1 ρ2 : ℚ} (hs : SDens ρ1 ρ2) (hρ1 : ρ1 = (c.n1 : ℚ) / c.d1) (hρ2 : ρ2 = (c.n2 : ℚ) / c.d2) (hc : CellsOK F) {μ : {x : Fin (2 ^ F.A) // x ≠ F.empty} → ℝ} {lam : ℝ} (hμ : (chain F hs.dens).IsQSD μ lam) (hlam : 0 < lam) (huniq : ∀ ν lam', (chain F hs.dens).IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam) (i : Fin F.A) : (localDeath F hs hc).price μ (cellPerm F c hsym i) = (localDeath F hs hc).price μ i
```

- **Meant to be:** THEOREMS.md, Theorem 2: equal prices for cells exchanged by a symmetry.
- **Difference:** For every permutation of the cells preserving the dice agent's tables (Data.symOK, DiceSym.lean), given uniqueness of the QSD with λ > 0.

### `hull3_full` (`mathlib/GumpMath/LinkFaces.lean`)

```lean
theorem hull3_full : ∃ μ lam, (chain (hull 3) sdens.dens).IsDominantQSD μ lam ∧ IsQSD (hull 3) ρ1 ρ2 (extend (hull 3) μ) lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ (∀ ν lam', (chain (hull 3) sdens.dens).IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam) ∧ (0.9165673655948901373 : ℝ) ≤ lam ∧ lam ≤ 0.9165673655948901374 ∧ 2.4837157463 < Real.log ((chain (hull 3) sdens.dens).lifetime μ) ∧ Real.log ((chain (hull 3) sdens.dens).lifetime μ) < 2.4837157464 ∧ (∀ i x, L.dc i x = 1 - (((hull 3).a ρ1 ρ2 x i : ℚ) : ℝ)) ∧ Real.log ((chain (hull 3) sdens.dens).lifetime μ) = ∑ i, L.price μ i ∧ (∀ i j : Fin (hull 3).A, cls.getD i 0 = cls.getD j 0 → L.price μ i = L.price μ j) ∧ (∃ m M : ℝ, 0 < m ∧ m ≤ M ∧ (∀ t x, (chain (hull 3) sdens.dens).CanSurvive x → m / M * lam ^ t ≤ (chain (hull 3) sdens.dens).survFrom t x) ∧ (∀ t x, (chain (hull 3) sdens.dens).survFrom (t + 1) x ≤ M / m * lam ^ t))
```

- **Meant to be:** rigour/README.md claim 3 and THEOREMS.md (Lemma 0, Theorems 1, 2) for the face (hull 3): its quasi-stationary law exists, is unique and charges every living state; ln τ = 2.4837157463…; ln τ is a sum of per-cell prices.
- **Difference:** One theorem about Gump.Dice.Face.P at (0.44, 0.42): the dominant QSD is unique among λ > 0 and positive on every living state; 0.9165673655948901373 ≤ λ ≤ 0.9165673655948901374 (the dice agent's certificate) and 2.4837157463 < ln τ < 2.4837157464; survival from every state that can survive is between (m/M)λ^t and (M/m)λ^(t−1); ln τ = Σ_i c_i with c_i the price of cell i's own death probability 1 − F.a x i; equal prices within the classes corners {0,3,8}, the other six cells. τ = E_μ T is defined through the killed chain's survival sums.

### `torus103_full` (`mathlib/GumpMath/LinkFaces.lean`)

```lean
theorem torus103_full : ∃ μ lam, (chain (torus 1 0 3) sdens.dens).IsDominantQSD μ lam ∧ IsQSD (torus 1 0 3) ρ1 ρ2 (extend (torus 1 0 3) μ) lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ (∀ ν lam', (chain (torus 1 0 3) sdens.dens).IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam) ∧ (0.9664099275695942426 : ℝ) ≤ lam ∧ lam ≤ 0.9664099275695942427 ∧ 3.3935247190 < Real.log ((chain (torus 1 0 3) sdens.dens).lifetime μ) ∧ Real.log ((chain (torus 1 0 3) sdens.dens).lifetime μ) < 3.3935247191 ∧ (∀ i x, L.dc i x = 1 - (((torus 1 0 3).a ρ1 ρ2 x i : ℚ) : ℝ)) ∧ Real.log ((chain (torus 1 0 3) sdens.dens).lifetime μ) = ∑ i, L.price μ i ∧ (∀ i j : Fin (torus 1 0 3).A, cls.getD i 0 = cls.getD j 0 → L.price μ i = L.price μ j) ∧ (∃ m M : ℝ, 0 < m ∧ m ≤ M ∧ (∀ t x, (chain (torus 1 0 3) sdens.dens).CanSurvive x → m / M * lam ^ t ≤ (chain (torus 1 0 3) sdens.dens).survFrom t x) ∧ (∀ t x, (chain (torus 1 0 3) sdens.dens).survFrom (t + 1) x ≤ M / m * lam ^ t))
```

- **Meant to be:** rigour/README.md claim 3 and THEOREMS.md (Lemma 0, Theorems 1, 2) for the face (torus 1 0 3): its quasi-stationary law exists, is unique and charges every living state; ln τ = 3.3935247190…; ln τ is a sum of per-cell prices.
- **Difference:** One theorem about Gump.Dice.Face.P at (0.44, 0.42): the dominant QSD is unique among λ > 0 and positive on every living state; 0.9664099275695942426 ≤ λ ≤ 0.9664099275695942427 (the dice agent's certificate) and 3.3935247190 < ln τ < 3.3935247191; survival from every state that can survive is between (m/M)λ^t and (M/m)λ^(t−1); ln τ = Σ_i c_i with c_i the price of cell i's own death probability 1 − F.a x i; equal prices within the classes {0,1,3,4,6,7} and {2,5,8} (c_X = c_Y ≠ c_Z, as the referee measured). τ = E_μ T is defined through the killed chain's survival sums.

### `torus113_full` (`mathlib/GumpMath/LinkFaces.lean`)

```lean
theorem torus113_full : ∃ μ lam, (chain (torus 1 1 3) sdens.dens).IsDominantQSD μ lam ∧ IsQSD (torus 1 1 3) ρ1 ρ2 (extend (torus 1 1 3) μ) lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ (∀ ν lam', (chain (torus 1 1 3) sdens.dens).IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam) ∧ (0.9324323935928482210 : ℝ) ≤ lam ∧ lam ≤ 0.9324323935928482211 ∧ 2.6946266059 < Real.log ((chain (torus 1 1 3) sdens.dens).lifetime μ) ∧ Real.log ((chain (torus 1 1 3) sdens.dens).lifetime μ) < 2.6946266060 ∧ (∀ i x, L.dc i x = 1 - (((torus 1 1 3).a ρ1 ρ2 x i : ℚ) : ℝ)) ∧ Real.log ((chain (torus 1 1 3) sdens.dens).lifetime μ) = ∑ i, L.price μ i ∧ (∀ i j : Fin (torus 1 1 3).A, cls.getD i 0 = cls.getD j 0 → L.price μ i = L.price μ j) ∧ (∃ m M : ℝ, 0 < m ∧ m ≤ M ∧ (∀ t x, (chain (torus 1 1 3) sdens.dens).CanSurvive x → m / M * lam ^ t ≤ (chain (torus 1 1 3) sdens.dens).survFrom t x) ∧ (∀ t x, (chain (torus 1 1 3) sdens.dens).survFrom (t + 1) x ≤ M / m * lam ^ t))
```

- **Meant to be:** rigour/README.md claim 3 and THEOREMS.md (Lemma 0, Theorems 1, 2) for the face (torus 1 1 3): its quasi-stationary law exists, is unique and charges every living state; ln τ = 2.6946266059…; ln τ is a sum of per-cell prices.
- **Difference:** One theorem about Gump.Dice.Face.P at (0.44, 0.42): the dominant QSD is unique among λ > 0 and positive on every living state; 0.9324323935928482210 ≤ λ ≤ 0.9324323935928482211 (the dice agent's certificate) and 2.6946266059 < ln τ < 2.6946266060; survival from every state that can survive is between (m/M)λ^t and (M/m)λ^(t−1); ln τ = Σ_i c_i with c_i the price of cell i's own death probability 1 − F.a x i; equal prices within the classes one class: all nine prices equal. τ = E_μ T is defined through the killed chain's survival sums.

### `strip13_full` (`mathlib/GumpMath/LinkFaces.lean`)

```lean
theorem strip13_full : ∃ μ lam, (chain (strip 1 3) sdens.dens).IsDominantQSD μ lam ∧ IsQSD (strip 1 3) ρ1 ρ2 (extend (strip 1 3) μ) lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ (∀ ν lam', (chain (strip 1 3) sdens.dens).IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam) ∧ (0.9391216736592712685 : ℝ) ≤ lam ∧ lam ≤ 0.9391216736592712686 ∧ 2.7988780569 < Real.log ((chain (strip 1 3) sdens.dens).lifetime μ) ∧ Real.log ((chain (strip 1 3) sdens.dens).lifetime μ) < 2.7988780570 ∧ (∀ i x, L.dc i x = 1 - (((strip 1 3).a ρ1 ρ2 x i : ℚ) : ℝ)) ∧ Real.log ((chain (strip 1 3) sdens.dens).lifetime μ) = ∑ i, L.price μ i ∧ (∀ i j : Fin (strip 1 3).A, cls.getD i 0 = cls.getD j 0 → L.price μ i = L.price μ j) ∧ (∃ m M : ℝ, 0 < m ∧ m ≤ M ∧ (∀ t x, (chain (strip 1 3) sdens.dens).CanSurvive x → m / M * lam ^ t ≤ (chain (strip 1 3) sdens.dens).survFrom t x) ∧ (∀ t x, (chain (strip 1 3) sdens.dens).survFrom (t + 1) x ≤ M / m * lam ^ t))
```

- **Meant to be:** rigour/README.md claim 3 and THEOREMS.md (Lemma 0, Theorems 1, 2) for the face (strip 1 3): its quasi-stationary law exists, is unique and charges every living state; ln τ = 2.7988780569…; ln τ is a sum of per-cell prices.
- **Difference:** One theorem about Gump.Dice.Face.P at (0.44, 0.42): the dominant QSD is unique among λ > 0 and positive on every living state; 0.9391216736592712685 ≤ λ ≤ 0.9391216736592712686 (the dice agent's certificate) and 2.7988780569 < ln τ < 2.7988780570; survival from every state that can survive is between (m/M)λ^t and (M/m)λ^(t−1); ln τ = Σ_i c_i with c_i the price of cell i's own death probability 1 − F.a x i; equal prices within the classes {0,2,3,5,6,8} and {1,4,7}. τ = E_μ T is defined through the killed chain's survival sums.

### `patch13_full` (`mathlib/GumpMath/LinkFaces.lean`)

```lean
theorem patch13_full : ∃ μ lam, (chain (patch 1 3) sdens.dens).IsDominantQSD μ lam ∧ IsQSD (patch 1 3) ρ1 ρ2 (extend (patch 1 3) μ) lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ (∀ ν lam', (chain (patch 1 3) sdens.dens).IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam) ∧ (0.8474738060566295030 : ℝ) ≤ lam ∧ lam ≤ 0.8474738060566295031 ∧ 1.8804189341 < Real.log ((chain (patch 1 3) sdens.dens).lifetime μ) ∧ Real.log ((chain (patch 1 3) sdens.dens).lifetime μ) < 1.8804189342 ∧ (∀ i x, L.dc i x = 1 - (((patch 1 3).a ρ1 ρ2 x i : ℚ) : ℝ)) ∧ Real.log ((chain (patch 1 3) sdens.dens).lifetime μ) = ∑ i, L.price μ i ∧ (∀ i j : Fin (patch 1 3).A, cls.getD i 0 = cls.getD j 0 → L.price μ i = L.price μ j) ∧ (∃ m M : ℝ, 0 < m ∧ m ≤ M ∧ (∀ t x, (chain (patch 1 3) sdens.dens).CanSurvive x → m / M * lam ^ t ≤ (chain (patch 1 3) sdens.dens).survFrom t x) ∧ (∀ t x, (chain (patch 1 3) sdens.dens).survFrom (t + 1) x ≤ M / m * lam ^ t))
```

- **Meant to be:** rigour/README.md claim 3 and THEOREMS.md (Lemma 0, Theorems 1, 2) for the face (patch 1 3): its quasi-stationary law exists, is unique and charges every living state; ln τ = 1.8804189341…; ln τ is a sum of per-cell prices.
- **Difference:** One theorem about Gump.Dice.Face.P at (0.44, 0.42): the dominant QSD is unique among λ > 0 and positive on every living state; 0.8474738060566295030 ≤ λ ≤ 0.8474738060566295031 (the dice agent's certificate) and 1.8804189341 < ln τ < 1.8804189342; survival from every state that can survive is between (m/M)λ^t and (M/m)λ^(t−1); ln τ = Σ_i c_i with c_i the price of cell i's own death probability 1 − F.a x i; equal prices within the classes {0,8}, {1,7}, {2,6}, {3,5}, {4}. τ = E_μ T is defined through the killed chain's survival sums.

### `face_unique` (`mathlib/GumpMath/LinkNoCert.lean`)

```lean
theorem face_unique (F : Face) (c : Data) (htab : c.tabOK F = true) {ρ1 ρ2 : ℚ} (hs : SDens ρ1 ρ2) (hc : CellsOK F) (hA : 0 < F.A) (u : ℕ) (nx ds : ℕ → ℕ) (huOK : uOK c F.A u = true) (hR : reachOKF c F.A u nx ds = true) : ∃ μ lam, (chain F hs.dens).IsDominantQSD μ lam ∧ IsQSD F ρ1 ρ2 (extend F μ) lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ (∀ ν lam', (chain F hs.dens).IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam) ∧ (∀ i x, (localDeath F hs hc).dc i x = 1 - ((F.a ρ1 ρ2 x i : ℚ) : ℝ)) ∧ Real.log ((chain F hs.dens).lifetime μ) = ∑ i, (localDeath F hs hc).price μ i ∧ (∃ m M : ℝ, 0 < m ∧ m ≤ M ∧ (∀ t x, (chain F hs.dens).CanSurvive x → m / M * lam ^ t ≤ (chain F hs.dens).survFrom t x) ∧ (∀ t x, (chain F hs.dens).survFrom (t + 1) x ≤ M / m * lam ^ t))
```

- **Meant to be:** (the assembly without a certified λ) Lemma 0, the decay rate and the tilt identity for a face.
- **Difference:** As face_lifetime without the λ interval; the certificate is given as functions (trees for 12 cells).

### `torus202_full` (`mathlib/GumpMath/LinkTorus202.lean`)

```lean
theorem torus202_full : ∃ μ lam, (chain (torus 2 0 2) sdens.dens).IsDominantQSD μ lam ∧ IsQSD (torus 2 0 2) ρ1 ρ2 (extend (torus 2 0 2) μ) lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ (∀ ν lam', (chain (torus 2 0 2) sdens.dens).IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam) ∧ (∀ i x, L.dc i x = 1 - (((torus 2 0 2).a ρ1 ρ2 x i : ℚ) : ℝ)) ∧ Real.log ((chain (torus 2 0 2) sdens.dens).lifetime μ) = ∑ i, L.price μ i ∧ (∀ i j : Fin (torus 2 0 2).A, L.price μ i = L.price μ j) ∧ Real.log ((chain (torus 2 0 2) sdens.dens).lifetime μ) = 12 * L.price μ ⟨0, hA⟩ ∧ Real.log ((chain (torus 2 0 2) sdens.dens).lifetime μ) < 1.9228 * 12 ∧ (∃ m M : ℝ, 0 < m ∧ m ≤ M ∧ (∀ t x, (chain (torus 2 0 2) sdens.dens).CanSurvive x → m / M * lam ^ t ≤ (chain (torus 2 0 2) sdens.dens).survFrom t x) ∧ (∀ t x, (chain (torus 2 0 2) sdens.dens).survFrom (t + 1) x ≤ M / m * lam ^ t))
```

- **Meant to be:** rigour/README.md claim 3 and THEOREMS.md (Lemma 0, Theorem 2: one price per cell on a rotation-invariant torus) for the 12-cell torus (2,0),(0,2).
- **Difference:** For Gump.Dice.Face.P at (0.44, 0.42): unique QSD among λ > 0, positive on every living state, all twelve prices equal, ln τ = 12·c, ln τ < 1.9228·12 (the dice agent's lntau_le_regular), the decay rate from every start. No certified interval for λ (the dice agent's 12-cell certificate was not built); the tables are mine, checked by Data.tabOK against Face.nb.

### `survFrom_cast` (`mathlib/GumpMath/LinkSurv.lean`)

```lean
theorem survFrom_cast (F : Face) {ρ1 ρ2 : ℚ} (hd : Dens ρ1 ρ2) (h : Absorbing F ρ1 ρ2) : ∀ t (x : {x : Fin (2 ^ F.A) // x ≠ F.empty}), (chain F hd).survFrom t x = ((F.survival ρ1 ρ2 t x : ℚ) : ℝ)
```

- **Meant to be:** (the question whether the chain's decay clause and the dice agent's hull3_lifetime are about one object) the chain's P_x(T > t) is Face.survival.
- **Difference:** Equal as functions, cast ℚ → ℝ, for every face whose empty state is absorbing (Absorbing): every hull face (absorbing_hull, from the dice agent's hull_P_empty_row) and every face with all its coins (absorbing_of_coins, from P_empty_row); also Face.survival t ∅ = 0 there.

### `hull3_complete` (`mathlib/GumpMath/LinkSurv.lean`)

```lean
theorem hull3_complete : ∃ μ lam, (chain (hull 3) sdens.dens).IsDominantQSD μ lam ∧ IsQSD (hull 3) ρ1 ρ2 (extend (hull 3) μ) lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ (∀ ν lam', (chain (hull 3) sdens.dens).IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam) ∧ (0.9165673655948901373 : ℝ) ≤ lam ∧ lam ≤ 0.9165673655948901374 ∧ 2.4837157463 < Real.log ((chain (hull 3) sdens.dens).lifetime μ) ∧ Real.log ((chain (hull 3) sdens.dens).lifetime μ) < 2.4837157464 ∧ (∀ i x, L.dc i x = 1 - (((hull 3).a ρ1 ρ2 x i : ℚ) : ℝ)) ∧ Real.log ((chain (hull 3) sdens.dens).lifetime μ) = ∑ i, L.price μ i ∧ (∀ i j : Fin (hull 3).A, cls.getD i 0 = cls.getD j 0 → L.price μ i = L.price μ j) ∧ (∃ m M : ℝ, 0 < m ∧ m ≤ M ∧ (∀ t x, (chain (hull 3) sdens.dens).CanSurvive x → m / M * lam ^ t ≤ (chain (hull 3) sdens.dens).survFrom t x) ∧ (∀ t x, (chain (hull 3) sdens.dens).survFrom (t + 1) x ≤ M / m * lam ^ t)) ∧ (∀ t x, (chain (hull 3) sdens.dens).survFrom t x = (((hull 3).survival ρ1 ρ2 t x : ℚ) : ℝ)) ∧ (∀ t, (hull 3).survival ρ1 ρ2 t (hull 3).empty = 0) ∧ (∀ t, (0.72 : ℝ) * 0.9165673655948901373 ^ t ≤ (chain (hull 3) sdens.dens).survFrom t full') ∧ (∀ t x, (chain (hull 3) sdens.dens).survFrom t x ≤ 1384 * (0.9165673655948901374 : ℝ) ^ t)
```

- **Meant to be:** rigour/README.md claim 3 for the face (hull 3), with the dice agent's explicit decay constants.
- **Difference:** Everything in hull3_full, and: survFrom = Face.survival; 0.72·λ₋^t ≤ P_full(T > t) and P_x(T > t) ≤ 1384·λ₊^t for every living x and every t (from hull3_lifetime), λ₋ = 0.9165673655948901373 ≤ λ ≤ λ₊ = …374 in the same theorem.

### `Q_eq` (`mathlib/GumpMath/LinkWrappedFull.lean`)

```lean
theorem Q_eq (x y : {x : Fin (2 ^ (torus H K D).A) // x ≠ (torus H K D).empty}) : (ker H K D hs).toSubsetChain.killed.Q (stateEquiv (torus H K D) (cellEquiv H K D hH hD hnb.1) x) (stateEquiv (torus H K D) (cellEquiv H K D hH hD hnb.1) y) = (chain (torus H K D) hs.dens).Q x y
```

- **Meant to be:** (the bijection, consequence) on a wrapped face Face.P is the chain arm's kagome kernel over Torus H K D.
- **Difference:** Entry by entry along the relabelling stateEquiv (live cells ↔ a subset of Orient × Torus H K D via cellEquiv, cell 3(aD+b)+o ↦ (o, (a,b))), at every 0 < ρ1, ρ2 < 1, under TorusNb H K D.

### `wrapped_full` (`mathlib/GumpMath/LinkWrappedFull.lean`)

```lean
theorem wrapped_full (H K D : ℕ) (hH : 0 < H) (hD : 0 < D) (hnb : TorusNb H K D) : ∃ μ lam, (chain (torus H K D) Hull3.sdens.dens).IsDominantQSD μ lam ∧ IsQSD (torus H K D) ρ1 ρ2 (extend (torus H K D) μ) lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ (∀ ν lam', (chain (torus H K D) Hull3.sdens.dens).IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam) ∧ (∀ i x, (LT H K D Hull3.sdens).dc i x = 1 - (((torus H K D).a ρ1 ρ2 x i : ℚ) : ℝ)) ∧ Real.log ((chain (torus H K D) Hull3.sdens.dens).lifetime μ) = ∑ i, (LT H K D Hull3.sdens).price μ i ∧ (∀ i j : Fin (torus H K D).A, (i : ℕ) % 3 = (j : ℕ) % 3 → (LT H K D Hull3.sdens).price μ i = (LT H K D Hull3.sdens).price μ j) ∧ Real.log ((chain (torus H K D) Hull3.sdens.dens).lifetime μ) < 1.9228 * (torus H K D).A ∧ (∃ m M : ℝ, 0 < m ∧ m ≤ M ∧ (∀ t x, (chain (torus H K D) Hull3.sdens.dens).CanSurvive x → m / M * lam ^ t ≤ (chain (torus H K D) Hull3.sdens.dens).survFrom t x) ∧ (∀ t x, (chain (torus H K D) Hull3.sdens.dens).survFrom (t + 1) x ≤ M / m * lam ^ t)) ∧ (∀ t x, (chain (torus H K D) Hull3.sdens.dens).survFrom t x = (((torus H K D).survival ρ1 ρ2 t x : ℚ) : ℝ)) ∧ (((K : ℤ), -(H : ℤ) - K) ∈ lattice (H : ℤ) K D → ((D : ℤ), -(D : ℤ)) ∈ lattice (H : ℤ) K D → ∀ i j, (LT H K D Hull3.sdens).price μ i = (LT H K D Hull3.sdens).price μ j)
```

- **Meant to be:** Lemma 0, Theorems 1 and 2 on a wrapped face, for Face.P itself, under the hypothesis TorusNb.
- **Difference:** The hypothesis form (kept: wrapped_full_all supplies TorusNb). At (ρ1, ρ2) = (0.44, 0.42).

### `torusNb_all` (`mathlib/GumpMath/LinkWrappedAll.lean`)

```lean
theorem torusNb_all (H K D : ℕ) (hH : 0 < H) (hD : 0 < D) : TorusNb H K D
```

- **Meant to be:** (the general bijection) the dice agent's torus H K D cell list is Orient × Torus H K D, Face.nb carried to Kagome.nbrs.
- **Difference:** For every H, D > 0 and every K: 3HD cells, and nb i is a permutation of kIdx i, whose image under phi is exactly Kagome.nbrs (phi i) (kIdx_map). Also kernel-checked (decide +kernel) on ten tori, torusNb_1_0_1 … torusNb_3_0_3, independently of the general proof.

### `wrapped_theorems_all` (`mathlib/GumpMath/LinkWrappedAll.lean`)

```lean
theorem wrapped_theorems_all (H K D : ℕ) (hH : 0 < H) (hD : 0 < D) {ρ1 ρ2 : ℚ} (hs : SDens ρ1 ρ2) : ∃ μ lam, (chain (torus H K D) hs.dens).IsDominantQSD μ lam ∧ IsQSD (torus H K D) ρ1 ρ2 (extend (torus H K D) μ) lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ (∀ ν lam', (chain (torus H K D) hs.dens).IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam) ∧ (∀ i x, (LT H K D hs).dc i x = 1 - (((torus H K D).a ρ1 ρ2 x i : ℚ) : ℝ)) ∧ Real.log ((chain (torus H K D) hs.dens).lifetime μ) = ∑ i, (LT H K D hs).price μ i ∧ (∀ i j : Fin (torus H K D).A, (i : ℕ) % 3 = (j : ℕ) % 3 → (LT H K D hs).price μ i = (LT H K D hs).price μ j) ∧ (∃ m M : ℝ, 0 < m ∧ m ≤ M ∧ (∀ t x, (chain (torus H K D) hs.dens).CanSurvive x → m / M * lam ^ t ≤ (chain (torus H K D) hs.dens).survFrom t x) ∧ (∀ t x, (chain (torus H K D) hs.dens).survFrom (t + 1) x ≤ M / m * lam ^ t)) ∧ (∀ t x, (chain (torus H K D) hs.dens).survFrom t x = (((torus H K D).survival ρ1 ρ2 t x : ℚ) : ℝ)) ∧ (((K : ℤ), -(H : ℤ) - K) ∈ lattice (H : ℤ) K D → ((D : ℤ), -(D : ℤ)) ∈ lattice (H : ℤ) K D → ∀ i j, (LT H K D hs).price μ i = (LT H K D hs).price μ j)
```

- **Meant to be:** Lemma 0, Theorems 1 and 2 on every wrapped face, for Face.P itself, every strict density.
- **Difference:** For every H, D > 0, K, and 0 < ρ1, ρ2 < 1: a dominant QSD (also the dice agent's IsQSD), λ > 0, μ > 0 on every living state, unique among λ > 0; ln τ = Σ_i c_i (c_i the price of cell i's own death probability); c_i = c_j when i ≡ j mod 3 (one price per orientation); one price per cell when (K, −H−K), (D, −D) are periods; decay at exactly λ from every state that can survive (constants m/M, M/m); survFrom = Face.survival. No hypothesis.

### `wrapped_full_all` (`mathlib/GumpMath/LinkWrappedAll.lean`)

```lean
theorem wrapped_full_all (H K D : ℕ) (hH : 0 < H) (hD : 0 < D) : ∃ μ lam, (chain (torus H K D) Hull3.sdens.dens).IsDominantQSD μ lam ∧ IsQSD (torus H K D) ρ1 ρ2 (extend (torus H K D) μ) lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ (∀ ν lam', (chain (torus H K D) Hull3.sdens.dens).IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam) ∧ (∀ i x, (LT H K D Hull3.sdens).dc i x = 1 - (((torus H K D).a ρ1 ρ2 x i : ℚ) : ℝ)) ∧ Real.log ((chain (torus H K D) Hull3.sdens.dens).lifetime μ) = ∑ i, (LT H K D Hull3.sdens).price μ i ∧ (∀ i j : Fin (torus H K D).A, (i : ℕ) % 3 = (j : ℕ) % 3 → (LT H K D Hull3.sdens).price μ i = (LT H K D Hull3.sdens).price μ j) ∧ Real.log ((chain (torus H K D) Hull3.sdens.dens).lifetime μ) < 1.9228 * (torus H K D).A ∧ (∃ m M : ℝ, 0 < m ∧ m ≤ M ∧ (∀ t x, (chain (torus H K D) Hull3.sdens.dens).CanSurvive x → m / M * lam ^ t ≤ (chain (torus H K D) Hull3.sdens.dens).survFrom t x) ∧ (∀ t x, (chain (torus H K D) Hull3.sdens.dens).survFrom (t + 1) x ≤ M / m * lam ^ t)) ∧ (∀ t x, (chain (torus H K D) Hull3.sdens.dens).survFrom t x = (((torus H K D).survival ρ1 ρ2 t x : ℚ) : ℝ)) ∧ (((K : ℤ), -(H : ℤ) - K) ∈ lattice (H : ℤ) K D → ((D : ℤ), -(D : ℤ)) ∈ lattice (H : ℤ) K D → ∀ i j, (LT H K D Hull3.sdens).price μ i = (LT H K D Hull3.sdens).price μ j)
```

- **Meant to be:** rigour/README.md claim 3 and THEOREMS.md (Lemma 0, Theorems 1, 2) on every wrapped face, with the sharpened Theorem 1.
- **Difference:** wrapped_theorems_all at (ρ1, ρ2) = (0.44, 0.42), and ln τ < 1.9228·A (the dice agent's lntau_le_torus, every wrapped face). No hypothesis. Not stated: a value of λ on any torus beyond the certified ones.

### `wrapped_area` (`mathlib/GumpMath/LinkWrappedArea.lean`)

```lean
theorem wrapped_area (H K D : ℕ) (hH : 0 < H) (hD : 0 < D) {ρ1 ρ2 : ℚ} (hs : SDens ρ1 ρ2) (μ : {x : Fin (2 ^ (torus H K D).A) // x ≠ (torus H K D).empty} → ℝ) (lam : ℝ) (hμ : (chain (torus H K D) hs.dens).IsQSD μ lam) (hlam : 0 < lam) : Real.log ((chain (torus H K D) hs.dens).lifetime μ) = (H : ℝ) * D * ((LT H K D hs).price μ (c3 H K D hH hD 0 (by norm_num)) + (LT H K D hs).price μ (c3 H K D hH hD 1 (by norm_num)) + (LT H K D hs).price μ (c3 H K D hH hD 2 (by norm_num))) ∧ (((K : ℤ), -(H : ℤ) - K) ∈ lattice (H : ℤ) K D → ((D : ℤ), -(D : ℤ)) ∈ lattice (H : ℤ) K D → Real.log ((chain (torus H K D) hs.dens).lifetime μ) = (torus H K D).A * (LT H K D hs).price μ (c3 H K D hH hD 0 (by norm_num)))
```

- **Meant to be:** Theorem 2 on the wrapped faces in area form: ln τ = H·D·(c_X + c_Y + c_Z), and ln τ = A·c on a rotation-invariant torus.
- **Difference:** For Face.P on torus H K D, every H, D > 0, K, 0 < ρ1, ρ2 < 1, every QSD with λ > 0 (it is the unique one): c_o is the price of cell o < 3 (orientation o at the origin); the second form when (K, −H−K) and (D, −D) are periods, A = 3HD. No hypothesis.

### `cellsOK_hull` (`mathlib/GumpMath/LinkHull.lean`)

```lean
theorem cellsOK_hull (R : ℕ) : CellsOK (Gump.Dice.hull R)
```

- **Meant to be:** (the PI's fourth task, step 1) every hull face has its coins: (2,1), or (2,0) with at most two neighbours.
- **Difference:** For every R, from the dice agent's hull_type (the three cell types (6,2,1), (4,2,1), (2,2,0)). No hypothesis.

### `hull_theorems` (`mathlib/GumpMath/LinkHull.lean`)

```lean
theorem hull_theorems (R : ℕ) (hA : 0 < (Gump.Dice.hull R).A) : ∃ μ lam, (chain (Gump.Dice.hull R) Hull3.sdens.dens).IsDominantQSD μ lam ∧ IsQSD (Gump.Dice.hull R) ρ1 ρ2 (extend (Gump.Dice.hull R) μ) lam ∧ (∀ i x, (LH R Hull3.sdens).dc i x = 1 - (((Gump.Dice.hull R).a ρ1 ρ2 x i : ℚ) : ℝ)) ∧ Real.log ((chain (Gump.Dice.hull R) Hull3.sdens.dens).lifetime μ) = ∑ i, (LH R Hull3.sdens).price μ i ∧ Real.log ((chain (Gump.Dice.hull R) Hull3.sdens.dens).lifetime μ) < 2.2165 * (Gump.Dice.hull R).A ∧ (∀ t x, (chain (Gump.Dice.hull R) Hull3.sdens.dens).survFrom t x = (((Gump.Dice.hull R).survival ρ1 ρ2 t x : ℚ) : ℝ))
```

- **Meant to be:** THEOREMS.md, Theorems 1 and 2, on every hull face for Face.P itself.
- **Difference:** For every R with A > 0, at (0.44, 0.42): the dominant QSD (also the dice agent's IsQSD), the tilt identity ln τ = Σ c_i with c_i the price of cell i's own death probability, ln τ < 2.2165·A (the dice agent's lntau_le_hull_all), survFrom = Face.survival. No hypothesis. hull_theorems_at: the same at every 0 < ρ1, ρ2 < 1 without the bound.

### `face_full_of` (`mathlib/GumpMath/LinkHull.lean`)

```lean
theorem face_full_of (hc : CellsOK F) (hA : 0 < F.A) (h0 : Lemma0F F) : ∃ μ lam, (chain F hs.dens).IsDominantQSD μ lam ∧ IsQSD F ρ1 ρ2 (extend F μ) lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ (∀ ν lam', (chain F hs.dens).IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam) ∧ (∀ i x, (localDeath F hs hc).dc i x = 1 - ((F.a ρ1 ρ2 x i : ℚ) : ℝ)) ∧ Real.log ((chain F hs.dens).lifetime μ) = ∑ i, (localDeath F hs hc).price μ i ∧ (∃ m M : ℝ, 0 < m ∧ m ≤ M ∧ (∀ t x, (chain F hs.dens).CanSurvive x → m / M * lam ^ t ≤ (chain F hs.dens).survFrom t x) ∧ (∀ t x, (chain F hs.dens).survFrom (t + 1) x ≤ M / m * lam ^ t))
```

- **Meant to be:** THEOREMS.md, Lemma 0 and its consequences, from Lemma 0 stated combinatorially.
- **Difference:** For every face with CellsOK and A > 0 and every 0 < ρ1, ρ2 < 1: Lemma0F F (a living u from which every cell can be alive next, reached by possible transitions from every living state some cell of which can be alive next; density-free) gives uniqueness among λ > 0, μ > 0 on every living state, decay at exactly λ from every state that can survive.

### `hull_full_all` (`mathlib/GumpMath/LinkHull.lean`)

```lean
theorem hull_full_all (R : ℕ) (hA : 0 < (Gump.Dice.hull R).A) (h0 : Lemma0F (Gump.Dice.hull R)) : ∃ μ lam, (chain (Gump.Dice.hull R) Hull3.sdens.dens).IsDominantQSD μ lam ∧ IsQSD (Gump.Dice.hull R) ρ1 ρ2 (extend (Gump.Dice.hull R) μ) lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ (∀ ν lam', (chain (Gump.Dice.hull R) Hull3.sdens.dens).IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam) ∧ (∀ i x, (LH R Hull3.sdens).dc i x = 1 - (((Gump.Dice.hull R).a ρ1 ρ2 x i : ℚ) : ℝ)) ∧ Real.log ((chain (Gump.Dice.hull R) Hull3.sdens.dens).lifetime μ) = ∑ i, (LH R Hull3.sdens).price μ i ∧ Real.log ((chain (Gump.Dice.hull R) Hull3.sdens.dens).lifetime μ) < 2.2165 * (Gump.Dice.hull R).A ∧ (∃ m M : ℝ, 0 < m ∧ m ≤ M ∧ (∀ t x, (chain (Gump.Dice.hull R) Hull3.sdens.dens).CanSurvive x → m / M * lam ^ t ≤ (chain (Gump.Dice.hull R) Hull3.sdens.dens).survFrom t x) ∧ (∀ t x, (chain (Gump.Dice.hull R) Hull3.sdens.dens).survFrom (t + 1) x ≤ M / m * lam ^ t)) ∧ (∀ t x, (chain (Gump.Dice.hull R) Hull3.sdens.dens).survFrom t x = (((Gump.Dice.hull R).survival ρ1 ρ2 t x : ℚ) : ℝ))
```

- **Meant to be:** rigour/README.md claim 3 and THEOREMS.md (Lemma 0, Theorems 1, 2) on every hull face, under the single named hypothesis Lemma0F (hull R).
- **Difference:** At (0.44, 0.42), every R with A > 0: unique law among λ > 0, positive on every living state, ln τ = Σ c_i, ln τ < 2.2165·A, decay at exactly λ, survFrom = Face.survival. Lemma0F (hull R) is proved by the kernel for R = 1, 3, …, 13 (hull<R>_lemma0, LinkHullCert*.lean) and not for general R.

### `lemma0_of_cert` (`mathlib/GumpMath/LinkHull.lean`)

```lean
theorem lemma0_of_cert (u c0 : ℕ) (common : List ℕ) (walks : List (List ℕ)) (h : certOK F u c0 common walks = true) : Lemma0F F
```

- **Meant to be:** (the hypothesis from a certificate) Lemma0F from a polynomial-size certificate.
- **Difference:** certOK F u c0 common walks: every cell can be alive next from u, a path of possible transitions from {c0} to u, and from every {i} to {c0}; any face.

### `price_aut` (`mathlib/GumpMath/LinkFaceAut.lean`)

```lean
theorem price_aut {ρ1 ρ2 : ℚ} (hs : SDens ρ1 ρ2) (hc : CellsOK F) {μ : {x : Fin (2 ^ F.A) // x ≠ F.empty} → ℝ} {lam : ℝ} (hμ : (chain F hs.dens).IsQSD μ lam) (hlam : 0 < lam) (huniq : ∀ ν lam', (chain F hs.dens).IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam) (i : Fin F.A) : (localDeath F hs hc).price μ (autPerm hπ i) = (localDeath F hs hc).price μ i
```

- **Meant to be:** THEOREMS.md, Theorem 2: equal prices for cells exchanged by a symmetry, for any automorphism of a face's tables.
- **Difference:** For every face with CellsOK, every π with autOK F π (π permutes the cells, carries each neighbour list to that of the image up to order, keeps m1 and m2; a Boolean), and the QSD unique among λ > 0: c_{π i} = c_i.

### `hull_full_sym` (`mathlib/GumpMath/LinkFaceAut.lean`)

```lean
theorem hull_full_sym (R : ℕ) (hA : 0 < (Gump.Dice.hull R).A) (h0 : Lemma0F (Gump.Dice.hull R)) : ∃ μ lam, (chain (Gump.Dice.hull R) Hull3.sdens.dens).IsDominantQSD μ lam ∧ IsQSD (Gump.Dice.hull R) ρ1 ρ2 (extend (Gump.Dice.hull R) μ) lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ (∀ ν lam', (chain (Gump.Dice.hull R) Hull3.sdens.dens).IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam) ∧ (∀ i x, (LH R Hull3.sdens).dc i x = 1 - (((Gump.Dice.hull R).a ρ1 ρ2 x i : ℚ) : ℝ)) ∧ Real.log ((chain (Gump.Dice.hull R) Hull3.sdens.dens).lifetime μ) = ∑ i, (LH R Hull3.sdens).price μ i ∧ Real.log ((chain (Gump.Dice.hull R) Hull3.sdens.dens).lifetime μ) < 2.2165 * (Gump.Dice.hull R).A ∧ (∃ m M : ℝ, 0 < m ∧ m ≤ M ∧ (∀ t x, (chain (Gump.Dice.hull R) Hull3.sdens.dens).CanSurvive x → m / M * lam ^ t ≤ (chain (Gump.Dice.hull R) Hull3.sdens.dens).survFrom t x) ∧ (∀ t x, (chain (Gump.Dice.hull R) Hull3.sdens.dens).survFrom (t + 1) x ≤ M / m * lam ^ t)) ∧ (∀ t x, (chain (Gump.Dice.hull R) Hull3.sdens.dens).survFrom t x = (((Gump.Dice.hull R).survival ρ1 ρ2 t x : ℚ) : ℝ)) ∧ (∀ (π : List ℕ) (hπ : autOK (Gump.Dice.hull R) π = true) (i : Fin (Gump.Dice.hull R).A), (LH R Hull3.sdens).price μ (autPerm hπ i) = (LH R Hull3.sdens).price μ i)
```

- **Meant to be:** rigour/README.md claim 3 on every hull face with the prices equal along the triangle's symmetries, under Lemma0F (hull R).
- **Difference:** hull_full_all plus c_{π i} = c_i for every autOK automorphism π of hull R; the rotation (x,y,z) ↦ (y,z,x) and the reflection (x,y,z) ↦ (y,x,z) are kernel-checked automorphisms for R = 3, …, 13 (hull<R>_rot, hull<R>_refl), not for general R.

### `hull_lemma0` (`mathlib/GumpMath/LinkHullGen.lean`)

```lean
theorem hull_lemma0 (R : ℕ) (hA : 0 < (Gump.Dice.hull R).A) : Lemma0F (Gump.Dice.hull R)
```

- **Meant to be:** THEOREMS.md, Lemma 0, on every hull face, by a general proof (the PI's fifth task).
- **Difference:** Lemma0F (hull R) for every R with A > 0 (R odd). R = 1: hull1_lemma0 (kernel). R ≥ 3: u = the cells whose normal is not z (aliveF_u); every cell of T (the non-corner x- and y-cells) but c0 = (0, 1, R − 1) has a neighbour in T of smaller φ = 3(R − 1 − z) + [stuck] (descent), every other cell one in T (enterT); a lone live cell walks to c0 (walk_all), {c0} grows through the sublevel sets of φ to T (grow; no z-cell alive keeps k ≤ 4, kc_le_four), then T with the two z-cells beside the x- and y-corners (step_TZ), then u (step_U).

### `hull_full_every` (`mathlib/GumpMath/LinkHullGen.lean`)

```lean
theorem hull_full_every (R : ℕ) (hA : 0 < (Gump.Dice.hull R).A) : ∃ μ lam, (chain (Gump.Dice.hull R) Hull3.sdens.dens).IsDominantQSD μ lam ∧ IsQSD (Gump.Dice.hull R) ρ1 ρ2 (extend (Gump.Dice.hull R) μ) lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ (∀ ν lam', (chain (Gump.Dice.hull R) Hull3.sdens.dens).IsQSD ν lam' → 0 < lam' → ν = μ ∧ lam' = lam) ∧ (∀ i x, (LH R Hull3.sdens).dc i x = 1 - (((Gump.Dice.hull R).a ρ1 ρ2 x i : ℚ) : ℝ)) ∧ Real.log ((chain (Gump.Dice.hull R) Hull3.sdens.dens).lifetime μ) = ∑ i, (LH R Hull3.sdens).price μ i ∧ Real.log ((chain (Gump.Dice.hull R) Hull3.sdens.dens).lifetime μ) < 2.2165 * (Gump.Dice.hull R).A ∧ (∃ m M : ℝ, 0 < m ∧ m ≤ M ∧ (∀ t x, (chain (Gump.Dice.hull R) Hull3.sdens.dens).CanSurvive x → m / M * lam ^ t ≤ (chain (Gump.Dice.hull R) Hull3.sdens.dens).survFrom t x) ∧ (∀ t x, (chain (Gump.Dice.hull R) Hull3.sdens.dens).survFrom (t + 1) x ≤ M / m * lam ^ t)) ∧ (∀ t x, (chain (Gump.Dice.hull R) Hull3.sdens.dens).survFrom t x = (((Gump.Dice.hull R).survival ρ1 ρ2 t x : ℚ) : ℝ)) ∧ (∀ (π : List ℕ) (hπ : autOK (Gump.Dice.hull R) π = true) (i : Fin (Gump.Dice.hull R).A), (LH R Hull3.sdens).price μ (autPerm hπ i) = (LH R Hull3.sdens).price μ i)
```

- **Meant to be:** rigour/README.md claim 3 and THEOREMS.md (Lemma 0, Theorems 1, 2) on every hull face, no hypothesis.
- **Difference:** hull_full_sym with hull_lemma0: at (0.44, 0.42), every R with A > 0: the dominant QSD (also the dice agent's IsQSD), unique among λ > 0, positive on every living state; ln τ = Σ c_i with named per-cell factors; ln τ < 2.2165·A; decay at exactly λ from every state that can survive; survFrom = Face.survival; c_{π i} = c_i for every autOK automorphism π.

### `aut_general` (`mathlib/GumpMath/LinkHullSym.lean`)

```lean
theorem aut_general (g : Pt → Pt) (hadd : ∀ p q, g (p + q) = g p + g q) (hdot : ∀ p, d111.dot (g p) = d111.dot p) (hmem : ∀ p, g p ∈ Gump.Dice.hullCells R ↔ p ∈ Gump.Dice.hullCells R) (hcor : ∀ p, corner (g p) ↔ corner p) (hinj : Function.Injective g) (hoff : ∀ p ∈ Gump.Dice.hullCells R, (offsets (g p).axis).Perm ((offsets p.axis).map g)) : autOK (Gump.Dice.hull R) (gList R g) = true
```

- **Meant to be:** (the symmetries) a map of points with the hull's symmetries acts as an automorphism of hull R's tables.
- **Difference:** For every R: g additive, keeping d111·p, hull membership and the corners, injective, and carrying each cell's twelve offsets to those of its image up to order gives autOK (hull R) (gList R g), gList R g = the cells' images by idxOf.

### `rot_aut` (`mathlib/GumpMath/LinkHullSym.lean`)

```lean
theorem rot_aut : autOK (Gump.Dice.hull R) (gList R rot) = true
```

- **Meant to be:** The triangle's symmetries are automorphisms of every hull face's tables.
- **Difference:** rot_aut: the rotation (x,y,z) ↦ (y,z,x); refl_aut: the reflection (x,y,z) ↦ (y,x,z); every R, from aut_general (the offset permutations decided per orientation).

### `hull_prices_sym` (`mathlib/GumpMath/LinkHullSym.lean`)

```lean
theorem hull_prices_sym (R : ℕ) (hA : 0 < (Gump.Dice.hull R).A) (μ : {x : Fin (2 ^ (Gump.Dice.hull R).A) // x ≠ (Gump.Dice.hull R).empty} → ℝ) (lam : ℝ) (hμ : (chain (Gump.Dice.hull R) Hull3.sdens.dens).IsQSD μ lam) (hlam : 0 < lam) (i j : Fin (Gump.Dice.hull R).A) (h : (Gump.Dice.hull R).cell j = HullGen.rot ((Gump.Dice.hull R).cell i) ∨ (Gump.Dice.hull R).cell j = HullGen.refl ((Gump.Dice.hull R).cell i)) : (LH R Hull3.sdens).price μ j = (LH R Hull3.sdens).price μ i
```

- **Meant to be:** THEOREMS.md, Theorem 2, on every hull face: equal prices along the triangle's six symmetries.
- **Difference:** Every R with A > 0, every QSD with λ > 0 (the unique one): c_j = c_i when cell j is the rotation or the reflection of cell i (they generate the six symmetries). No hypothesis.

## The line face: exponential lifetime of gump's rule over coins, machine-checked (research/blast/b2free/PROOF.md, Theorem 1; mathlib/GumpMath/RowLife*.lean)

### `line_step` (`mathlib/GumpMath/RowLifeDef.lean`)

```lean
theorem line_step {L : ℕ} (hL : 0 < L) (x ω : ℕ) {i : ℕ} (hi : i < L) : step ((line L).cfg x ω) (lcell i) = decide (4 ≤ bit x ((i + L - 1) % L) + bit x i + bit x ((i + 1) % L) + (bit ω (3 * i) + bit ω (3 * i + 1) + bit ω (3 * i + 2)))
```

- **Meant to be:** PROOF.md §1, Lemma 1: under gump's rule the next state of the line is x'_j = 1 iff x[j−1] + x[j] + x[j+1] + b_j ≥ 4, b_j the number of live cells beneath p_j.
- **Difference:** Proved against `Gump.step` itself, for every L ≥ 1 (the paper takes L ≥ 3). The realisation is the skin `line L`: the configuration of the whole lattice periodic under the one translation (0, 2L, −2L) (the one-period quotient), real cells p_0 … p_{L−1}, coins the 3L cells beneath (reduced), every other point dead. It is NOT the oracle's array torus H = 2L: the paper's referee found that at L = 4 the array torus H = 8 puts a coin above each line cell (ref-b2/REVIEW.md), and nothing here is about array tori.

### `line_cfg_periodic` (`mathlib/GumpMath/RowLifePeriodic.lean`)

```lean
theorem line_cfg_periodic (L x ω : ℕ) (p : Pt) : (line L).cfg x ω (p + ⟨0, 2 * L, -(2 * L)⟩) = (line L).cfg x ω p
```

- **Meant to be:** ref-b2/REVIEW.md F1 repair: the line is realised in the quotient of the lattice by the single period (0, 2L, −2L).
- **Difference:** The skin's configuration of the whole lattice repeats under (0, 2L, −2L) at every point; `row_cfg_periodic` the same for the row under (2N, −2N, 0). So `next` is `Gump.step` on a periodic configuration of the infinite lattice.

### `dry_stays` (`mathlib/GumpMath/RowLifeDef.lean`)

```lean
theorem dry_stays {L : ℕ} (hL : 0 < L) (x ω : ℕ) {i : ℕ} (hi : i < L) (h : ¬ nbLive L x i) : ((line L).next x ω).testBit i = false
```

- **Meant to be:** PROOF.md §1 (D): if X_{t−1} vanishes on {j−1, j, j+1} then X_t(j) = 0.
- **Difference:** Same, for every coin pattern.

### `open_lives` (`mathlib/GumpMath/RowLifeDef.lean`)

```lean
theorem open_lives {L : ℕ} (hL : 0 < L) (x ω : ℕ) {i : ℕ} (hi : i < L) (h : nbLive L x i) (h0 : ω.testBit (3 * i) = true) (h1 : ω.testBit (3 * i + 1) = true) (h2 : ω.testBit (3 * i + 2) = true) : ((line L).next x ω).testBit i = true
```

- **Meant to be:** PROOF.md §1 (O): if (j, t) is open and X_{t−1} does not vanish on {j−1, j, j+1} then X_t(j) = 1.
- **Difference:** Same.

### `weight_heads` (`mathlib/GumpMath/RowLifeDef.lean`)

```lean
theorem weight_heads (L : ℕ) (ρ1 ρ2 : ℚ) (A : Finset ℕ) (hA : A ⊆ range L) : ∑ ω ∈ range (2 ^ (line L).M), (line L).weight (bias ρ1 ρ2) ω * ∏ i ∈ A, heads3 ω i = (ρ1 ^ 2 * ρ2) ^ A.card
```

- **Meant to be:** PROOF.md §1: the sites are independent, each open with probability q = ρ1²ρ2.
- **Difference:** The probability that every cell of a set A has its three coins heads is q^|A|, from the skin's product weights (`Skin.weight`).

### `dead_set_le` (`mathlib/GumpMath/RowLifeUpper.lean`)

```lean
theorem dead_set_le {L : ℕ} (hL : 0 < L) {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) (x : ℕ) (S : Finset ℕ) (hS : S ⊆ range L) (hlive : ∀ i ∈ S, nbLive L x i) : ∑ ω ∈ range (2 ^ (line L).M), (line L).weight (bias ρ1 ρ2) ω * (if ∀ i ∈ S, ((line L).next x ω).testBit i = false then 1 else 0) ≤ (1 - ρ1 ^ 2 * ρ2) ^ S.card
```

- **Meant to be:** PROOF.md §2 (1) with Lemma 3's P(all of S closed) = ε^|S|: the sites of the line that must be closed have probability ε^|S|.
- **Difference:** Stated as used: from any state x and any set S of cells each with a live cell in its closed neighbourhood, P(every cell of S dead next) ≤ ε^|S|, ε = 1 − ρ1²ρ2.

### `lifetime_le` (`mathlib/GumpMath/RowLifeUpper.lean`)

```lean
theorem lifetime_le {L : ℕ} (hL : 0 < L) {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) (hβ : 0 < (1 - ρ1) ^ 2 * (1 - ρ2)) {μ : (line L).Living L → ℝ} {lam : ℝ} (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1' h2')).IsQSD μ lam) : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1' h2')).lifetime μ ≤ ((((1 - ρ1) ^ 2 * (1 - ρ2)) ^ L : ℚ) : ℝ)⁻¹ ∧ Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1' h2')).lifetime μ) ≤ L * Real.log (1 / (((1 - ρ1) ^ 2 * (1 - ρ2) : ℚ) : ℝ))
```

- **Meant to be:** PROOF.md Theorem 1′ (iii): for every quasi-stationary pair, 1 − λ ≥ β^L, i.e. ln τ ≤ L ln(1/β).
- **Difference:** Same, for every quasi-stationary law of `(line L).killed (bias ρ1 ρ2) L` (killed when all L cells are dead), with τ = E_μ T = the library's `lifetime`; β = (1−ρ1)²(1−ρ2) > 0 assumed.

### `pal` (`mathlib/GumpMath/RowLifePeierls.lean`)

```lean
theorem pal {ε : ℝ} (hε : 0 ≤ ε) (y : σ) : ∀ f (p : ZMod L) n, n ≤ f → n < L → ¬ inE live y (p - 1) → ¬ inE live y (p + n) → ε ^ cnt live y p n ≤ evalS live y (shapesF ε f p n)
```

- **Meant to be:** PROOF.md Lemma 2 (a), (b) and the encoding of §3, at one node: a gap is its own (closed) sites and the interiors of its parents, interiors separated by at least three own sites.
- **Difference:** Restated as a scanning lemma about one state y and one segment whose two neighbouring sites are outside E(y): ε^(own sites) ≤ the sum over shapes of the segment (`shapesF`) of ε^(own) × Π 1{parent is a maximal gap of y}. No genealogy tree is built: the induction is over time (`bound_all`).

### `maxgap_overlap` (`mathlib/GumpMath/RowLifePeierls.lean`)

```lean
theorem maxgap_overlap {y : σ} {a a' : ZMod L} {m m' : ℕ} (h : maxgap live y a m) (h' : maxgap live y a' m') {k k' : ℕ} (hk : k < m) (hk' : k' < m') (he : a + k = a' + k') : a = a' ∧ m = m'
```

- **Meant to be:** PROOF.md Lemma 2 (c): own sites of different nodes are different sites (distinct gaps are disjoint).
- **Difference:** Two maximal gaps of one state that share a site are the same arc.

### `one_step` (`mathlib/GumpMath/RowLifePeierls.lean`)

```lean
theorem one_step {ε : ℝ} (hε : 0 ≤ ε) (hε1 : ε ≤ 1) (hP0 : ∀ x y, 0 ≤ P x y) (hD : ∀ y x, P y x ≠ 0 → ∀ i, inE live y i → dry live x i) (hH : ∀ y (S : Finset (ZMod L)), (∀ i ∈ S, ¬ inE live y i) → ∑ x, P y x * ind (∀ i ∈ S, dry live x i) ≤ ε ^ S.card) (y : σ) (Γ : List (ZMod L × ℕ)) (hlen : ∀ γ ∈ Γ, γ.2 < L) (hdisj : Γ.Pairwise disj) : ∑ x, P y x * (Γ.map (fun γ => ind (maxgap live x γ.1 γ.2))).prod ≤ (Γ.map (fun γ => evalS live y (shapesF ε γ.2 γ.1 γ.2))).prod
```

- **Meant to be:** PROOF.md §2 (1) for a family of gaps: E(G_{t−1}) ⊂ G_t and every site of G_t ∖ E(G_{t−1}) is closed.
- **Difference:** From a fixed state y, for a list of pairwise disjoint arcs: P(all are maximal gaps next) ≤ Π (shape sums in y). Abstract: any kernel with (D) and (H).

### `bound_all` (`mathlib/GumpMath/RowLifePeierls.lean`)

```lean
theorem bound_all {ε : ℝ} (hε : 0 ≤ ε) (hε1 : ε ≤ 1) (hP0 : ∀ x y, 0 ≤ P x y) (hD : ∀ y x, P y x ≠ 0 → ∀ i, inE live y i → dry live x i) (hH : ∀ y (S : Finset (ZMod L)), (∀ i ∈ S, ¬ inE live y i) → ∑ x, P y x * ind (∀ i ∈ S, dry live x i) ≤ ε ^ S.card) (x₀ : σ) (hx₀ : ∀ i, live x₀ i = true) : ∀ s, Bound live (fun y => (P ^ s) x₀ y) (Wseq ε s)
```

- **Meant to be:** PROOF.md Lemma 3 below the root (with the weights W_d of §3): the probability that the genealogy of a gap has a given shape is bounded by its weight.
- **Difference:** Proved as an induction over time on families: from x₀ all alive, for every s and every list Γ of distinct arcs, P(every arc of Γ is a maximal gap at time s) ≤ Π W_s(|γ|), W_0 = 0, W_{s+1} = the shape sum with weights W_s (`Wseq`). This replaces the paper's union bound over genealogy encodings; it uses the Markov property one step at a time (matrix powers), no path space.

### `root_le` (`mathlib/GumpMath/RowLifePeierls.lean`)

```lean
theorem root_le {ε : ℝ} (hε : 0 ≤ ε) (hP0 : ∀ x y, 0 ≤ P x y) (hH : ∀ y (S : Finset (ZMod L)), (∀ i ∈ S, ¬ inE live y i) → ∑ x, P y x * ind (∀ i ∈ S, dry live x i) ≤ ε ^ S.card) (y : σ) (hy : ∃ i, live y i = true) : ∑ x, P y x * ind (∀ i, dry live x i) ≤ ε * ∑ b : ZMod L, evalS live y (shapesF ε (L - 1) (b + 1) (L - 1))
```

- **Meant to be:** PROOF.md Lemma 3, the root: either no parent (ε^L) or a chosen first parent read from its interior (L choices).
- **Difference:** Different root: the ring is cut at a site b outside E(y) (one exists when y has a live cell), giving P(all dead next) ≤ ε·Σ_b (shape sum of the L − 1 sites after b). This costs a constant: ε·L·W(L−1) instead of ε^L + L z^{−L} κf/(1 − κf).

### `death_le` (`mathlib/GumpMath/RowLifePeierls.lean`)

```lean
theorem death_le {ε : ℝ} (hε : 0 ≤ ε) (hε1 : ε ≤ 1) (hP0 : ∀ x y, 0 ≤ P x y) (hD : ∀ y x, P y x ≠ 0 → ∀ i, inE live y i → dry live x i) (hH : ∀ y (S : Finset (ZMod L)), (∀ i ∈ S, ¬ inE live y i) → ∑ x, P y x * ind (∀ i ∈ S, dry live x i) ≤ ε ^ S.card) (x₀ : σ) (hx₀ : ∀ i, live x₀ i = true) (t : ℕ) : ∑ y, (P ^ t) x₀ y * (ind (∃ i, live y i = true) * ∑ x, P y x * ind (∀ i, dry live x i)) ≤ ε * L * Wseq ε (t + 1) (L - 1)
```

- **Meant to be:** PROOF.md Proposition 2: from the full line, P(T = t) ≤ δ₁ for every t.
- **Difference:** With δ = ε·L·W_{t+1}(L − 1) (abstract ring process with (D) and (H)); P(T = t + 1) is written as P(alive at t, all dead at t + 1) with the unkilled kernel's powers.

### `Wseq_gf` (`mathlib/GumpMath/RowLifePeierls.lean`)

```lean
theorem Wseq_gf {ε z f : ℝ} (hε : 0 ≤ ε) (hz : 0 < z) (hf : 0 ≤ f) (hden : 0 < 1 - ε * z - f / z ^ 2 * (ε * z) ^ 3) (hcert : 1 + f / z ^ 2 * (1 + ε * z + (ε * z) ^ 2) ≤ (1 + f) * (1 - ε * z - f / z ^ 2 * (ε * z) ^ 3)) : ∀ s N, ∑ m ∈ range N, Wseq ε s (m + 1) * z ^ (m + 1) ≤ f
```

- **Meant to be:** PROOF.md Lemma 4 (certificate): if Ψ(f) ≤ f then F_d(z) ≤ f for every d.
- **Difference:** Same certificate condition in the form (1 + Q(1 + u + u²))/(1 − u − Qu³) ≤ 1 + f, u = εz, Q = f/z² (algebraically the paper's Ψ(f) ≤ f), for the partial sums Σ_{1 ≤ m ≤ N} W_s(m) z^m, every s and N. Proof by partial sums and a self-bounding inequality, no power series.

### `line_hyps` (`mathlib/GumpMath/RowLifeMain.lean`)

```lean
theorem line_hyps {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) : (∀ x y, 0 ≤ PL (L := L) ρ1 ρ2 x y) ∧ (∀ y x, PL (L := L) ρ1 ρ2 y x ≠ 0 → ∀ i, inE liveL y i → dry liveL x i) ∧ (∀ y (S : Finset (ZMod L)), (∀ i ∈ S, ¬ inE liveL y i) → ∑ x, PL ρ1 ρ2 y x * ind (∀ i ∈ S, dry liveL x i) ≤ ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ) ^ S.card)
```

- **Meant to be:** PROOF.md §1: (D) and the independence of the sites hold for the line.
- **Difference:** (D) and (H) for the line skin's kernel `PL` read on ℤ/L (`liveL`), from `dry_stays`, `dead_set_le`.

### `line_peierls` (`mathlib/GumpMath/RowLifeMain.lean`)

```lean
theorem line_peierls {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) (hq1 : ρ1 ^ 2 * ρ2 < 1) (hL2 : 2 ≤ L) (t : ℕ) : ∑ y, (PL (L := L) ρ1 ρ2 ^ t) (full L) y * (ind (∃ i, liveL y i = true) * ∑ x, PL ρ1 ρ2 y x * ind (∀ i, dry liveL x i)) ≤ 5 / 2 * L * (2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ)) ^ L
```

- **Meant to be:** PROOF.md Theorem 1: from the full line P(T = t) ≤ (2ε)^L (1 + L/4) for every t ≥ 1, if ρ1²ρ2 ≥ 4/5.
- **Difference:** Weaker constant: P(alive at t, dead at t + 1) ≤ (5/2)·L·(2ε)^L for every t, every L ≥ 2, 4/5 ≤ ρ1²ρ2 < 1 (same rate 2ε; the factor (5/2)L replaces (1 + L/4) because of the root cut, `root_le`).

### `dead_le` (`mathlib/GumpMath/RowLifeQSD.lean`)

```lean
theorem dead_le (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) (hq1 : ρ1 ^ 2 * ρ2 < 1) (hL2 : 2 ≤ L) (n : ℕ) : deadP (L := L) ρ1 ρ2 n ≤ n * (5 / 2 * L * (2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ)) ^ L)
```

- **Meant to be:** PROOF.md Theorem 1′ (i): from the full line P(T ≤ n) ≤ n δ₁.
- **Difference:** P(the line is dead at generation n) ≤ n·(5/2)·L·(2ε)^L (the dead line is absorbing: `dead_stays`).

### `reach_full` (`mathlib/GumpMath/RowLifeQSD.lean`)

```lean
theorem reach_full {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) (y : St L) (hy : ∃ i, liveL y i = true) : ((((ρ1 ^ 2 * ρ2) ^ L : ℚ)) : ℝ) ^ (L / 2) ≤ (PL ρ1 ρ2 ^ (L / 2)) y (full L)
```

- **Meant to be:** PROOF.md Lemma 5 (b): from every x ≠ ∅, P_x(X_{s₀} = full) ≥ q^{s₀ L}, s₀ = ⌊L/2⌋.
- **Difference:** Same (all coins heads for ⌊L/2⌋ generations spreads any live cell over the ring).

### `killed_pow` (`mathlib/GumpMath/RowLifeQSD.lean`)

```lean
theorem killed_pow : ∀ (n : ℕ) (x y : (line L).Living L), (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1' h2')).Q ^ n) x y = (PL ρ1 ρ2 ^ n) x.1 y.1
```

- **Meant to be:** (implicit in PROOF.md §4) the killed kernel Q is P on the non-empty states.
- **Difference:** The powers of `(line L).killed` equal those of the line kernel on living states.

### `lam_pow_ge` (`mathlib/GumpMath/RowLifeQSD.lean`)

```lean
theorem lam_pow_ge {μ : (line L).Living L → ℝ} {lam : ℝ} (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1' h2')).IsQSD μ lam) (n : ℕ) : ((((ρ1 ^ 2 * ρ2) ^ L : ℚ)) : ℝ) ^ (L / 2) * (1 - deadP (L := L) ρ1 ρ2 n) ≤ lam ^ (L / 2 + n)
```

- **Meant to be:** PROOF.md Theorem 1′ (ii), first display: λ^{s₀+n} ≥ Σ_x μ(x) P_x(X_{s₀} = full) P_full(T > n).
- **Difference:** λ^{⌊L/2⌋ + n} ≥ q^{L⌊L/2⌋}·(1 − P_full(dead at n)), every quasi-stationary law.

### `lntau_ge` (`mathlib/GumpMath/RowLifeQSD.lean`)

```lean
theorem lntau_ge {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1) (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) (hL5 : 5 ≤ L) {μ : (line L).Living L → ℝ} {lam : ℝ} (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) : (L : ℝ) * Real.log (1 / (2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) - Real.log (5 / 2 * L) - Real.log (4 * Real.log 2 + 4 * ((L / 2 : ℕ) : ℝ) * L * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤ Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ)
```

- **Meant to be:** PROOF.md Theorem 1, lower bound: L·ln(1/(2ε)) − ln(1 + L/4) − ln(4 ln 2 + 2L² ln(1/q)) ≤ ln τ for every L ≥ 3.
- **Difference:** For every L ≥ 5 (needed for (5/2)L(2/5)^L ≤ 1/4): L·ln(1/(2ε)) − ln((5/2)L) − ln(4 ln 2 + 4⌊L/2⌋L ln(1/q)) ≤ ln τ, every quasi-stationary law, 4/5 ≤ ρ1²ρ2, ρ1, ρ2 < 1. The second term is worse than the paper's by at most ln 10; the third is at least as good (4⌊L/2⌋L ≤ 2L²).

### `line_lifetime` (`mathlib/GumpMath/RowLifeQSD.lean`)

```lean
theorem line_lifetime {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1) (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) (hL5 : 5 ≤ L) : (∃ μ lam, ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsDominantQSD μ lam) ∧ ∀ {μ : (line L).Living L → ℝ} {lam : ℝ}, ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam → (L : ℝ) * Real.log (1 / (2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) - Real.log (5 / 2 * L) - Real.log (4 * Real.log 2 + 4 * ((L / 2 : ℕ) : ℝ) * L * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤ Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) ∧ Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) ≤ L * Real.log (1 / (((1 - ρ1) ^ 2 * (1 - ρ2) : ℚ) : ℝ))
```

- **Meant to be:** PROOF.md Theorem 1: both bounds, and 0 < ln(1/(2ε)) ≤ liminf ln τ/L ≤ limsup ln τ/L ≤ ln(1/β): the lifetime is exponential in the size of the face.
- **Difference:** Both bounds for every quasi-stationary law, with existence of a dominant one (`IsDominantQSD`). The liminf/limsup statement is not written as a limit; it follows from the two bounds.

### `root2_le` (`mathlib/GumpMath/RowLifeRoot.lean`)

```lean
theorem root2_le {ε : ℝ} (hε : 0 ≤ ε) (P : σ → σ → ℝ) (hP0 : ∀ x y, 0 ≤ P x y) [Fintype σ] (hH : ∀ y (S : Finset (ZMod L)), (∀ i ∈ S, ¬ inE live y i) → ∑ x, P y x * ind (∀ i ∈ S, dry live x i) ≤ ε ^ S.card) (y : σ) (hy : ∃ i, live y i = true) : ∑ x, P y x * ind (∀ i, dry live x i) ≤ ε ^ L + ∑ a : ZMod L, ∑ i ∈ range (L - 3), evalS live y (rootTerms ε a i)
```

- **Meant to be:** PROOF.md Lemma 3, the root: P(T = t) ≤ ε^L + L·Σ_{r ≥ 1} Σ Π ε^{c_i} W(ℓ_i + 2) (no parent, or a chosen first parent read from the start of its interior).
- **Difference:** Same reading of the ring: from a state y with a live cell, the ring is read from the start a of a run of inE y; the parent (a − 1, ℓ + 2) is a maximal gap of y, the three sites after the run and the three before a are own sites, and the L − ℓ − 6 sites between are a segment for `pal`. Bounds P(all dead next) by ε^L + Σ_a Σ_{i < L−3} (value of `rootTerms ε a i` in y). Sharper than the paper's sum in one respect: the last parent is followed by at least three own sites by construction, and the length of the part after the first parent is fixed (not summed over).

### `death2_le` (`mathlib/GumpMath/RowLifeRoot.lean`)

```lean
theorem death2_le {ε : ℝ} (hε : 0 ≤ ε) (hε1 : ε ≤ 1) (hP0 : ∀ x y, 0 ≤ P x y) (hD : ∀ y x, P y x ≠ 0 → ∀ i, inE live y i → dry live x i) (hH : ∀ y (S : Finset (ZMod L)), (∀ i ∈ S, ¬ inE live y i) → ∑ x, P y x * ind (∀ i ∈ S, dry live x i) ≤ ε ^ S.card) (x₀ : σ) (hx₀ : ∀ i, live x₀ i = true) (t : ℕ) : ∑ y, (P ^ t) x₀ y * (ind (∃ i, live y i = true) * ∑ x, P y x * ind (∀ i, dry live x i)) ≤ ε ^ L + L * ∑ i ∈ range (L - 3), Wseq ε t (i + 1 + 2) * rootW ε (Wseq ε t) L i
```

- **Meant to be:** PROOF.md Lemma 3 with the root, every t.
- **Difference:** P(alive at t, dead at t + 1) ≤ ε^L + L·Σ_{i < L−3} W_t(i + 3)·rootW_t(i) (abstract ring process with (D), (H)).

### `death2_gf` (`mathlib/GumpMath/RowLifeRoot.lean`)

```lean
theorem death2_gf {ε z f : ℝ} (hε : 0 ≤ ε) (hz : 0 < z) (hf : 0 ≤ f) (hu1 : ε * z ≤ 1) (hden : 0 < 1 - ε * z - f / z ^ 2 * (ε * z) ^ 3) (hcert : 1 + f / z ^ 2 * (1 + ε * z + (ε * z) ^ 2) ≤ (1 + f) * (1 - ε * z - f / z ^ 2 * (ε * z) ^ 3)) (t : ℕ) : (∑ i ∈ range (L - 3), Wseq ε t (i + 1 + 2) * rootW ε (Wseq ε t) L i) * z ^ L ≤ f / z ^ 2 * max ((ε * z) ^ 3) ((ε * z) ^ 6 * (1 + f))
```

- **Meant to be:** PROOF.md Proposition 2: the coefficient of z^L is at most z^{−L} times the value of the series.
- **Difference:** (Σ_{i < L−3} W_t(i + 3)·rootW_t(i))·z^L ≤ (f/z²)·max(u³, u⁶(1 + f)) under the certificate; at (1/(2ε), 5) this is 20ε²/8 (the paper's κf/(1 − κf) = 5ε²/(1 − 5ε²) is larger).

### `line_peierls2` (`mathlib/GumpMath/RowLifeSharp.lean`)

```lean
theorem line_peierls2 {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) (hq1 : ρ1 ^ 2 * ρ2 < 1) (t : ℕ) : ∑ y, (PL (L := L) ρ1 ρ2 ^ t) (full L) y * (ind (∃ i, liveL y i = true) * ∑ x, PL ρ1 ρ2 y x * ind (∀ i, dry liveL x i)) ≤ (2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ)) ^ L * (1 + L / 4)
```

- **Meant to be:** PROOF.md Corollary 3 / Theorem 1: from the full line P(T = t) ≤ (2ε)^L (1 + L/4) for every t ≥ 1, if ρ1²ρ2 ≥ 4/5.
- **Difference:** Same, for every L ≥ 1 (P(alive at t, dead at t + 1) with the line kernel's powers; 4/5 ≤ ρ1²ρ2 < 1). The proof gives the stronger ε^L + (5/2)ε²·L·(2ε)^L.

### `dead_le2` (`mathlib/GumpMath/RowLifeSharp.lean`)

```lean
theorem dead_le2 {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) (hq1 : ρ1 ^ 2 * ρ2 < 1) (n : ℕ) : deadP (L := L) ρ1 ρ2 n ≤ n * ((2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ)) ^ L * (1 + L / 4))
```

- **Meant to be:** PROOF.md Theorem 1′ (i): P(T ≤ n) ≤ nδ₁.
- **Difference:** P_full(dead at n) ≤ n·(2ε)^L·(1 + L/4).

### `lntau_of_dead` (`mathlib/GumpMath/RowLifeSharp.lean`)

```lean
theorem lntau_of_dead {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1) (hq : 0 < ρ1 ^ 2 * ρ2) {δ : ℝ} (hδ0 : 0 < δ) (hδ : δ ≤ 1 / 4) (hdead : ∀ n, deadP (L := L) ρ1 ρ2 n ≤ n * δ) {μ : (line L).Living L → ℝ} {lam : ℝ} (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) : -Real.log δ - Real.log (4 * Real.log 2 + 4 * ((L / 2 : ℕ) : ℝ) * L * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤ Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ)
```

- **Meant to be:** PROOF.md Theorem 1′ (ii): if δ₁ ≤ 1/4 then ln τ ≥ ln(1/δ₁) − ln(4 ln 2 + 4 s₀ L ln(1/q)).
- **Difference:** Same, for any δ ∈ (0, 1/4] with P_full(dead at n) ≤ nδ for all n, every quasi-stationary law (ρ1, ρ2 < 1, q > 0).

### `lntau_paper` (`mathlib/GumpMath/RowLifeSharp.lean`)

```lean
theorem lntau_paper {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1) (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) (hL3 : 3 ≤ L) : (∃ μ lam, ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsDominantQSD μ lam) ∧ ∀ {μ : (line L).Living L → ℝ} {lam : ℝ}, ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam → (L : ℝ) * Real.log (1 / (2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) - Real.log (1 + L / 4) - Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤ Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) ∧ Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) ≤ L * Real.log (1 / (((1 - ρ1) ^ 2 * (1 - ρ2) : ℚ) : ℝ))
```

- **Meant to be:** PROOF.md Theorem 1: if ρ1²ρ2 ≥ 4/5 then for every L ≥ 3, L·ln(1/(2ε)) − ln(1 + L/4) − ln(4 ln 2 + 2L² ln(1/q)) ≤ ln τ(Λ_L) ≤ L·ln(1/β).
- **Difference:** **Same statement for rational densities only** (ρ1, ρ2 are rationals in `SkinDef.lean`; the paper's own example ρ = (4/5)^{1/3} is irrational and is not covered; `ref-rowlife` D1), for every quasi-stationary law of the line killed at its death, with ρ1, ρ2 < 1 (β > 0; the paper takes 0 < ρ < 1), plus existence of a dominant law. τ = E_μ T. The realisation is the one-period quotient (see `line_step`).

### `cert_mono` (`mathlib/GumpMath/RowLifeCert.lean`)

```lean
theorem cert_mono {ε ε₀ z f : ℝ} (hε : 0 ≤ ε) (hεε : ε ≤ ε₀) (hz : 0 < z) (hf : 0 ≤ f) (hden : 0 < 1 - ε₀ * z - f / z ^ 2 * (ε₀ * z) ^ 3) (hcert : 1 + f / z ^ 2 * (1 + ε₀ * z + (ε₀ * z) ^ 2) ≤ (1 + f) * (1 - ε₀ * z - f / z ^ 2 * (ε₀ * z) ^ 3)) : 0 < 1 - ε * z - f / z ^ 2 * (ε * z) ^ 3 ∧ 1 + f / z ^ 2 * (1 + ε * z + (ε * z) ^ 2) ≤ (1 + f) * (1 - ε * z - f / z ^ 2 * (ε * z) ^ 3)
```

- **Meant to be:** (implicit in PROOF.md Theorem 1′: a certificate for ε works for smaller ε.)
- **Difference:** A certificate (z, f) at ε₀ is one at every ε ∈ [0, ε₀].

### `line_peierls_cert` (`mathlib/GumpMath/RowLifeCert.lean`)

```lean
theorem line_peierls_cert {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) {ε₀ z f : ℝ} (hz : 0 < z) (hf : 0 ≤ f) (hu₀ : ε₀ * z ≤ 1) (hden : 0 < 1 - ε₀ * z - f / z ^ 2 * (ε₀ * z) ^ 3) (hcert : 1 + f / z ^ 2 * (1 + ε₀ * z + (ε₀ * z) ^ 2) ≤ (1 + f) * (1 - ε₀ * z - f / z ^ 2 * (ε₀ * z) ^ 3)) (hε : ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ) ≤ ε₀) (t : ℕ) : ∑ y, (PL (L := L) ρ1 ρ2 ^ t) (full L) y * (ind (∃ i, liveL y i = true) * ∑ x, PL ρ1 ρ2 y x * ind (∀ i, dry liveL x i)) ≤ ((ε₀ * z) ^ L + L * (f / z ^ 2 * max ((ε₀ * z) ^ 3) ((ε₀ * z) ^ 6 * (1 + f)))) / z ^ L
```

- **Meant to be:** PROOF.md Theorem 1′ / Proposition 2 with a certificate (z, f) of Lemma 4: P(T = t) ≤ δ₁ = ε^L + L z^{−L} κf/(1 − κf).
- **Difference:** With this file's certificate condition (algebraically the paper's Ψ(f) ≤ f): P(alive at t, dead at t + 1) ≤ z^{−L}(u₀^L + L·(f/z²)·max(u₀³, u₀⁶(1 + f))), u₀ = ε₀z, for every ε ≤ ε₀ and L ≥ 1.

### `lntau_cert` (`mathlib/GumpMath/RowLifeCert.lean`)

```lean
theorem lntau_cert {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1) (hq : 0 < ρ1 ^ 2 * ρ2) {ε₀ z f : ℝ} (hz : 0 < z) (hf : 0 ≤ f) (hu₀ : ε₀ * z ≤ 1) (hden : 0 < 1 - ε₀ * z - f / z ^ 2 * (ε₀ * z) ^ 3) (hcert : 1 + f / z ^ 2 * (1 + ε₀ * z + (ε₀ * z) ^ 2) ≤ (1 + f) * (1 - ε₀ * z - f / z ^ 2 * (ε₀ * z) ^ 3)) (hε : ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ) ≤ ε₀) (hδ : ((ε₀ * z) ^ L + L * (f / z ^ 2 * max ((ε₀ * z) ^ 3) ((ε₀ * z) ^ 6 * (1 + f)))) / z ^ L ≤ 1 / 4) {μ : (line L).Living L → ℝ} {lam : ℝ} (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) : L * Real.log z - Real.log ((ε₀ * z) ^ L + L * (f / z ^ 2 * max ((ε₀ * z) ^ 3) ((ε₀ * z) ^ 6 * (1 + f)))) - Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤ Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ)
```

- **Meant to be:** PROOF.md Theorem 1′ (ii): ln τ ≥ L ln z − ln(L κf/(1−κf) + u^L) − ln(4 ln 2 + 2L² ln(1/q)).
- **Difference:** Same form with this file's δ: L·ln z − ln(u₀^L + L·Q·M₀) − ln(4 ln 2 + 2L² ln(1/q)) ≤ ln τ, if δ ≤ 1/4, every quasi-stationary law.

### `lntau_tenth` (`mathlib/GumpMath/RowLifeCert.lean`)

```lean
theorem lntau_tenth {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1) (hq : 9 / 10 ≤ ρ1 ^ 2 * ρ2) {μ : (line L).Living L → ℝ} {lam : ℝ} (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) : L * Real.log (79 / 10) - Real.log ((79 / 100 : ℝ) ^ L + L * (900 / 6241 * max ((79 / 100) ^ 3) ((79 / 100) ^ 6 * 10))) - Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤ Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ)
```

- **Meant to be:** PROOF.md Theorem 1′: certificates checked in exact arithmetic give the rate ln z = 2.067 at ε = 1/10.
- **Difference:** The instance (z, f) = (79/10, 9) at ε₀ = 1/10: for ρ1²ρ2 ≥ 9/10 and every L ≥ 1, ln τ ≥ L·ln(7.9) − ln((0.79)^L + 0.3506·L) − ln(4 ln 2 + 2L² ln(1/q)). ln 7.9 = 2.0669. The other rates of the paper are instantiated by `lntau_3_20`, `lntau_1_20`, `lntau_1_50`, `lntau_1_100` (1.504, 2.885, 3.870, 4.575; two slightly below the paper's 2.888 and 4.585, from coarser certificates); `python3` search over this condition reproduces them to the third digit (notes/rowlife.md).

### `lntau_simple` (`mathlib/GumpMath/RowLifeCor.lean`)

```lean
theorem lntau_simple {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1) (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) (hL3 : 3 ≤ L) {μ : (line L).Living L → ℝ} {lam : ℝ} (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) : (L : ℝ) * Real.log (1 / (2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) - 3 * Real.log L - 2 ≤ Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) ∧ Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ) ≤ L * Real.log (1 / (((1 - ρ1) ^ 2 * (1 - ρ2) : ℚ) : ℝ))
```

- **Meant to be:** PROOF.md Theorem 1, 'in particular': ln τ(Λ_L) ≥ 0.916·L − 3 ln L − 2 at ε = 1/5 (ln(1 + L/4) + ln(2.78 + 0.447L²) ≤ 3 ln L + 2 for L ≥ 3).
- **Difference:** Stronger in form: L·ln(1/(2ε)) − 3 ln L − 2 ≤ ln τ ≤ L·ln(1/β) for every ε ≤ 1/5, every L ≥ 3, every quasi-stationary law (at ε = 1/5, ln(1/(2ε)) = ln(5/2) = 0.9163).

### `lntau_rate` (`mathlib/GumpMath/RowLifeCor.lean`)

```lean
theorem lntau_rate {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1) (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) {η : ℝ} (hη : 0 < η) : ∃ L₀ : ℕ, ∀ (L : ℕ) [NeZero L], L₀ ≤ L → ∀ {μ : (line L).Living L → ℝ} {lam : ℝ}, ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam → (Real.log (1 / (2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) - η) * L ≤ Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ)
```

- **Meant to be:** PROOF.md Theorem 1: 0 < ln(1/(2ε)) ≤ liminf ln τ/L: the lifetime is exponential in the size of the face.
- **Difference:** As an explicit limit statement: for every η > 0 there is L₀ with ln τ ≥ (ln(1/(2ε)) − η)·L for all L ≥ L₀ and all quasi-stationary laws (L₀ > 144/η² + 4/η + 3). The limsup ≤ ln(1/β) half is `lntau_simple`'s upper bound.

### `full_to_all` (`mathlib/GumpMath/RowLifeUnique.lean`)

```lean
theorem full_to_all {ρ1 ρ2 : ℚ} (h1 : 0 < ρ1) (h1' : ρ1 < 1) (h2 : 0 < ρ2) (h2' : ρ2 < 1) (y : St L) : 0 < (line L).P (bias ρ1 ρ2) (full L) y
```

- **Meant to be:** PROOF.md Lemma 5 (a): from the full line every state has positive one-step probability.
- **Difference:** Same, for 0 < ρ1, ρ2 < 1 (coin 3i heads iff the target cell i is alive, all other coins tails).

### `line_qsd_unique` (`mathlib/GumpMath/RowLifeUnique.lean`)

```lean
theorem line_qsd_unique {ρ1 ρ2 : ℚ} (h1 : 0 < ρ1) (h1' : ρ1 < 1) (h2 : 0 < ρ2) (h2' : ρ2 < 1) : ∃ μ lam, ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1.le h2.le) (bias_le_one h1'.le h2'.le)).IsQSD μ lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ ∀ ν lam', ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1.le h2.le) (bias_le_one h1'.le h2'.le)).IsQSD ν lam' → ν = μ ∧ lam' = lam
```

- **Meant to be:** PROOF.md §4: the killed kernel is irreducible and aperiodic, so there is exactly one quasi-stationary law μ, and it charges every non-empty state (Darroch and Seneta; in this repository `KilledChain.one_class`).
- **Difference:** Same, for 0 < ρ1, ρ2 < 1: exactly one quasi-stationary law (the λ > 0 of `one_class` is shown for every law: all coins heads keeps a live cell), positive on every living state. The bounds of `lntau_paper` do not need it.

### `lntau_wide` (`mathlib/GumpMath/RowLifeCert.lean`)

```lean
theorem lntau_wide {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1) (hq : 793 / 1000 ≤ ρ1 ^ 2 * ρ2) {μ : (line L).Living L → ℝ} {lam : ℝ} (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) : L * Real.log 2 - Real.log ((207 / 500 : ℝ) ^ L + L * (9 / 8 * max ((207 / 500) ^ 3) ((207 / 500) ^ 6 * (11 / 2)))) - Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤ Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ)
```

- **Meant to be:** ref-b2/REVIEW.md (remark; F-R1): the certificate works for ε ≤ u(1 − u)/(1 + u²), i.e. up to ε = (√2 − 1)/2 ≈ 0.2071; the line is supercritical for ρ1²ρ2 > 0.79289.
- **Difference:** For ρ1²ρ2 ≥ 793/1000 (ε ≤ 0.207) and every L ≥ 1: ln τ ≥ L·ln 2 − ln((207/500)^L + L·(9/8)·max((207/500)³, (207/500)⁶·(11/2))) − ln(4 ln 2 + 2L² ln(1/q)); certificate (z, f) = (2, 9/2) at ε₀ = 207/1000. Beyond the paper's 4/5; not the referee's full range (0.79289).

### `lntau_inst` (`mathlib/GumpMath/RowLifeCert.lean`)

```lean
theorem lntau_inst {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1) (hq : 0 < ρ1 ^ 2 * ρ2) {ε₀ z f : ℝ} (hε : ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ) ≤ ε₀) (hε₀ : 0 ≤ ε₀) (hz : 1 ≤ z) (hf : 0 ≤ f) (hu₀ : ε₀ * z ≤ 1) (hden : 0 < 1 - ε₀ * z - f / z ^ 2 * (ε₀ * z) ^ 3) (hcert : 1 + f / z ^ 2 * (1 + ε₀ * z + (ε₀ * z) ^ 2) ≤ (1 + f) * (1 - ε₀ * z - f / z ^ 2 * (ε₀ * z) ^ 3)) (hc1 : 4 * (ε₀ * z) + 4 * (f / z ^ 2 * max ((ε₀ * z) ^ 3) ((ε₀ * z) ^ 6 * (1 + f))) ≤ z) (hc2 : 4 * (f / z ^ 2 * max ((ε₀ * z) ^ 3) ((ε₀ * z) ^ 6 * (1 + f))) ≤ z - 1) {μ : (line L).Living L → ℝ} {lam : ℝ} (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) : L * Real.log z - Real.log ((ε₀ * z) ^ L + L * (f / z ^ 2 * max ((ε₀ * z) ^ 3) ((ε₀ * z) ^ 6 * (1 + f)))) - Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤ Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ)
```

- **Meant to be:** PROOF.md Theorem 1′ with a certificate checked in exact arithmetic.
- **Difference:** `lntau_cert` with δ ≤ 1/4 reduced to two linear checks on the numbers (`delta_le`, Bernoulli), every L ≥ 1.

### `lntau_3_20` (`mathlib/GumpMath/RowLifeCert.lean`)

```lean
theorem lntau_3_20 {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1) (hq : 17 / 20 ≤ ρ1 ^ 2 * ρ2) {μ : (line L).Living L → ℝ} {lam : ℝ} (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) : L * Real.log (9 / 2) - Real.log ((3 / 20 * (9 / 2) : ℝ) ^ L + L * ((289 / 50) / (9 / 2) ^ 2 * max ((3 / 20 * (9 / 2)) ^ 3) ((3 / 20 * (9 / 2)) ^ 6 * (1 + 289 / 50)))) - Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤ Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ)
```

- **Meant to be:** PROOF.md Theorem 1′: rate ln z = 1.504 at ε = 3/20.
- **Difference:** Same rate (ln 4.5 = 1.5041), certificate (9/2, 289/50), every L ≥ 1, ρ1²ρ2 ≥ 17/20.

### `lntau_1_20` (`mathlib/GumpMath/RowLifeCert.lean`)

```lean
theorem lntau_1_20 {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1) (hq : 19 / 20 ≤ ρ1 ^ 2 * ρ2) {μ : (line L).Living L → ℝ} {lam : ℝ} (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) : L * Real.log (179 / 10) - Real.log ((1 / 20 * (179 / 10) : ℝ) ^ L + L * ((721 / 50) / (179 / 10) ^ 2 * max ((1 / 20 * (179 / 10)) ^ 3) ((1 / 20 * (179 / 10)) ^ 6 * (1 + 721 / 50)))) - Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤ Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ)
```

- **Meant to be:** PROOF.md Theorem 1′: rate 2.888 at ε = 1/20.
- **Difference:** Rate ln 17.9 = 2.8848 (slightly below the paper's 2.888: a coarser certificate), (179/10, 721/50), every L ≥ 1, ρ1²ρ2 ≥ 19/20.

### `lntau_1_100` (`mathlib/GumpMath/RowLifeCert.lean`)

```lean
theorem lntau_1_100 {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1) (hq : 99 / 100 ≤ ρ1 ^ 2 * ρ2) {μ : (line L).Living L → ℝ} {lam : ℝ} (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) : L * Real.log 97 - Real.log ((1 / 100 * 97 : ℝ) ^ L + L * ((747 / 20) / 97 ^ 2 * max ((1 / 100 * 97) ^ 3) ((1 / 100 * 97) ^ 6 * (1 + 747 / 20)))) - Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤ Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ)
```

- **Meant to be:** PROOF.md Theorem 1′: rate 4.585 at ε = 1/100.
- **Difference:** Rate ln 97 = 4.5747 (below the paper's 4.585: this file's certificate condition does not reach it on the grid searched), (97, 747/20), every L ≥ 1, ρ1²ρ2 ≥ 99/100.

### `lntau_1_50` (`mathlib/GumpMath/RowLifeCert.lean`)

```lean
theorem lntau_1_50 {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1) (hq : 49 / 50 ≤ ρ1 ^ 2 * ρ2) {μ : (line L).Living L → ℝ} {lam : ℝ} (hμ : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).IsQSD μ lam) : L * Real.log (959 / 20) - Real.log ((1 / 50 * (959 / 20) : ℝ) ^ L + L * ((199 / 5) / (959 / 20) ^ 2 * max ((1 / 50 * (959 / 20)) ^ 3) ((1 / 50 * (959 / 20)) ^ 6 * (1 + 199 / 5)))) - Real.log (4 * Real.log 2 + 2 * (L : ℝ) ^ 2 * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤ Real.log (((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime μ)
```

- **Meant to be:** PROOF.md Theorem 1′: rate 3.870 at ε = 1/50.
- **Difference:** Same rate (ln 47.95 = 3.8702), certificate (959/20, 199/5), every L ≥ 1, ρ1²ρ2 ≥ 49/50.

### `surv_full_le` (`mathlib/GumpMath/RowLifeET.lean`)

```lean
theorem surv_full_le (t : ℕ) : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1' h2')).survival (Pi.single fullL 1) t ≤ (1 - ((((1 - ρ1) ^ 2 * (1 - ρ2)) ^ L : ℚ) : ℝ)) ^ t
```

- **Meant to be:** (used for E T < ∞) from every non-empty state the line dies next with probability ≥ β^L.
- **Difference:** P_full(T > t) ≤ (1 − β^L)^t, the survival of the killed chain from the point mass at the full line.

### `ET_full_ge` (`mathlib/GumpMath/RowLifeET.lean`)

```lean
theorem ET_full_ge {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1) (hq : 4 / 5 ≤ ρ1 ^ 2 * ρ2) (hL3 : 3 ≤ L) : 1 / (8 * ((2 * ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ)) ^ L * (1 + L / 4))) ≤ ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1'.le h2'.le)).lifetime (Pi.single fullL 1)
```

- **Meant to be:** PROOF.md Theorem 1: from the full line … E T ≥ (2ε)^{−L}/(8(1 + L/4)).
- **Difference:** Same, for every L ≥ 3, 0 ≤ ρ1, ρ2 < 1, ρ1²ρ2 ≥ 4/5; E_full T is the killed chain's `lifetime` of the point mass at the full line (Σ_t P_full(T > t), summable by `surv_full_le`).

### `line_next_testBit` (`mathlib/GumpMath/RowLifeDef.lean`)

```lean
theorem line_next_testBit {L : ℕ} (hL : 0 < L) (x ω : ℕ) {i : ℕ} (hi : i < L) : ((line L).next x ω).testBit i = decide (4 ≤ bit x ((i + L - 1) % L) + bit x i + bit x ((i + 1) % L) + (bit ω (3 * i) + bit ω (3 * i + 1) + bit ω (3 * i + 2)))
```

- **Meant to be:** PROOF.md Lemma 1, for the chain's next state.
- **Difference:** `line_step` read through `Skin.next` (bit i of the next state).

### `P_empty_ge` (`mathlib/GumpMath/RowLifeUpper.lean`)

```lean
theorem P_empty_ge {L : ℕ} (hL : 0 < L) {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) (x : Fin (2 ^ (line L).A)) : ((1 - ρ1) ^ 2 * (1 - ρ2)) ^ L ≤ (line L).P (bias ρ1 ρ2) x ⟨0, by positivity⟩
```

- **Meant to be:** PROOF.md Theorem 1′ (iii): whatever the state, a cell is dead next when b = 0, so P(x, ∅) ≥ β^L.
- **Difference:** Same: P(x, ∅) ≥ ((1 − ρ1)²(1 − ρ2))^L from every state (the all-tails coin pattern).

### `Wseq_le` (`mathlib/GumpMath/RowLifePeierls.lean`)

```lean
theorem Wseq_le {ε z f : ℝ} (hε : 0 ≤ ε) (hz : 0 < z) (hf : 0 ≤ f) (hden : 0 < 1 - ε * z - f / z ^ 2 * (ε * z) ^ 3) (hcert : 1 + f / z ^ 2 * (1 + ε * z + (ε * z) ^ 2) ≤ (1 + f) * (1 - ε * z - f / z ^ 2 * (ε * z) ^ 3)) (s m : ℕ) : Wseq ε s (m + 1) * z ^ (m + 1) ≤ f
```

- **Meant to be:** PROOF.md Lemma 4 consequence: W_d(m) ≤ f z^{−m}.
- **Difference:** W_s(m + 1)·z^{m+1} ≤ f for every s, m, under the certificate.

### `line_death_le` (`mathlib/GumpMath/RowLifeMain.lean`)

```lean
theorem line_death_le {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) (t : ℕ) : ∑ y, (PL (L := L) ρ1 ρ2 ^ t) (full L) y * (ind (∃ i, liveL y i = true) * ∑ x, PL ρ1 ρ2 y x * ind (∀ i, dry liveL x i)) ≤ ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ) * L * Wseq ((1 - ρ1 ^ 2 * ρ2 : ℚ) : ℝ) (t + 1) (L - 1)
```

- **Meant to be:** PROOF.md Proposition 2 for the line, before the certificate.
- **Difference:** P(alive at t, dead at t + 1) ≤ ε·L·W_{t+1}(L − 1) (the first, crude root).

### `log_terms_le` (`mathlib/GumpMath/RowLifeCor.lean`)

```lean
theorem log_terms_le {q : ℝ} (hq : 4 / 5 ≤ q) (hq1 : q ≤ 1) {L : ℝ} (hL : 3 ≤ L) : Real.log (1 + L / 4) + Real.log (4 * Real.log 2 + 2 * L ^ 2 * Real.log (1 / q)) ≤ 3 * Real.log L + 2
```

- **Meant to be:** PROOF.md §5: ln(1 + L/4) + ln(2.78 + 0.447 L²) ≤ 3 ln L + 2 for L ≥ 3.
- **Difference:** Same inequality with ln(1/q) ≤ 1/4 (q ≥ 4/5) in place of 0.2231: (1 + L/4)(4 ln 2 + 2L² ln(1/q)) ≤ e²L³.

### `delta_le` (`mathlib/GumpMath/RowLifeCert.lean`)

```lean
theorem delta_le {u c z : ℝ} (hu0 : 0 ≤ u) (hu1 : u ≤ 1) (hc : 0 ≤ c) (hz : 1 ≤ z) (h1 : 4 * u + 4 * c ≤ z) (h2 : 4 * c ≤ z - 1) {L : ℕ} (hL : 1 ≤ L) : (u ^ L + L * c) / z ^ L ≤ 1 / 4
```

- **Meant to be:** (arithmetic for Theorem 1′) δ₁ ≤ 1/4.
- **Difference:** (u^L + L c)/z^L ≤ 1/4 for every L ≥ 1 when 4u + 4c ≤ z and 4c ≤ z − 1 (Bernoulli).

### `surv_full_eq` (`mathlib/GumpMath/RowLifeET.lean`)

```lean
theorem surv_full_eq (t : ℕ) : ((line L).killed (bias ρ1 ρ2) L (bias_nonneg h1 h2) (bias_le_one h1' h2')).survival (Pi.single fullL 1) t = 1 - deadP (L := L) ρ1 ρ2 t
```

- **Meant to be:** (definitions) P_full(T > t) = 1 − P_full(T ≤ t).
- **Difference:** The killed chain's survival from the point mass at the full line is 1 − P_full(dead at t).

## The kagome row over shared coins: Theorem 2 of research/blast/b2free/PROOF.md (mathlib/GumpMath/RowLifeKagome*.lean)

### `row_step_Y` (`mathlib/GumpMath/RowLifeKagome.lean`)

```lean
theorem row_step_Y {N : ℕ} (hN : 0 < N) (x ω : ℕ) {k : ℕ} (hk : k < N) : step ((row N).cfg x ω) (rc (2 * k : ℕ)) = decide (4 ≤ bit x ((2 * k + 2 * N - 1) % (2 * N)) + bit x (2 * k) + bit x ((2 * k + 1) % (2 * N)) + (bit ω (5 * k + 1) + bit ω (5 * k) + bit ω (5 * k + 2)))
```

- **Meant to be:** PROOF.md §1, the row: Lemma 1 holds verbatim (k ≤ 2, b ≤ 3) with b_m = the number of live cells among the three beneath p_m, two cells of one cube sharing one cell beneath.
- **Difference:** Proved against `Gump.step` for the y-oriented cells r_{2k} of the row r_m = (m, 1 − m, 0), every N ≥ 1 (L = 2N), in the one-period quotient by (2N, −2N, 0) (`redR`); the row is the paper's shifted by one cell, so the sharing pairs are (r_{2k}, r_{2k+1}). Coins 5k + r, r = 0 shared.

### `row_step_X` (`mathlib/GumpMath/RowLifeKagome.lean`)

```lean
theorem row_step_X {N : ℕ} (hN : 0 < N) (x ω : ℕ) {k : ℕ} (hk : k < N) : step ((row N).cfg x ω) (rc (2 * k + 1 : ℕ)) = decide (4 ≤ bit x (2 * k) + bit x (2 * k + 1) + bit x ((2 * k + 2) % (2 * N)) + (bit ω (5 * k + 3) + bit ω (5 * k) + bit ω (5 * k + 4)))
```

- **Meant to be:** The same for the x-oriented cells.
- **Difference:** r_{2k+1}: coins 5k + 3, 5k, 5k + 4.

### `coinR_inj` (`mathlib/GumpMath/RowLifeKagome.lean`)

```lean
theorem coinR_inj (N : ℕ) (hN : 0 < N) {j j' : ℕ} (hj : j < 5 * N) (hj' : j' < 5 * N) (h : coinR N j = coinR N j') : j = j'
```

- **Meant to be:** PROOF.md §1: 2.5·L distinct cells beneath; only one cell per pair shared.
- **Difference:** The 5N coins (2.5·L) are distinct cells; that each is beneath exactly the cells the formula says is `row_step_Y`/`row_step_X` (every one of the twelve neighbours computed).

### `rowR_open` (`mathlib/GumpMath/RowLifeKagomeH.lean`)

```lean
theorem rowR_open {N : ℕ} (hN : 0 < N) (x ω : ℕ) {m : ℕ} (hm : m < 2 * N) (h : nbLiveR N x m) (hh : headsR ω m = 1) : ((row N).next x ω).testBit m = true
```

- **Meant to be:** PROOF.md §1 (O) for the row.
- **Difference:** Same (headsR = all three coins of the cell heads).

### `blocks` (`mathlib/GumpMath/RowLifeKagomeH.lean`)

```lean
theorem blocks (W : ℕ → Bool → ℚ) (G : ℕ → (ℕ → Bool) → ℚ) (hG : ∀ k (f f' : ℕ → Bool), (∀ r < 5, f r = f' r) → G k f = G k f') : ∀ n : ℕ, ∑ ω ∈ range (2 ^ (5 * n)), (∏ j ∈ range (5 * n), W j (ω.testBit j)) * ∏ k ∈ range n, G k (fun r => ω.testBit (5 * k + r)) = ∏ k ∈ range n, ∑ v ∈ range (2 ^ 5), (∏ r ∈ range 5, W (5 * k + r) (v.testBit r)) * G k (fun r => v.testBit r)
```

- **Meant to be:** PROOF.md §1: the b_{m,t} are independent for different cubes.
- **Difference:** E[Π_k G_k(block k)] = Π_k E[G_k] for functions of the five coins of each pair, under the skin's product weights.

### `block_E` (`mathlib/GumpMath/RowLifeKagomeH.lean`)

```lean
theorem block_E (ρ1 ρ2 : ℚ) (S : Finset ℕ) (k : ℕ) : ∑ v ∈ range (2 ^ 5), (∏ r ∈ range 5, Wb ρ1 ρ2 r (v.testBit r)) * Gk S k (fun r => v.testBit r) = Ek ρ1 ρ2 S k
```

- **Meant to be:** PROOF.md (0): P(both closed) = 1 − 2q + ρ1³ρ2², P(one given site closed) = ε.
- **Difference:** Same: the expectation of the product of (1 − heads) over the cells of one pair that lie in S is 1, 1 − ρ1²ρ2 or 1 − 2ρ1²ρ2 + ρ1³ρ2².

### `rowR_dead_le` (`mathlib/GumpMath/RowLifeKagomeH.lean`)

```lean
theorem rowR_dead_le {N : ℕ} (hN : 0 < N) {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) (x : ℕ) (S : Finset ℕ) (hS : S ⊆ range (2 * N)) (hlive : ∀ m ∈ S, nbLiveR N x m) : ∑ ω ∈ range (2 ^ (row N).M), (row N).weight (biasR ρ1 ρ2) ω * (if ∀ m ∈ S, ((row N).next x ω).testBit m = false then 1 else 0) ≤ ∏ k ∈ range N, Ek ρ1 ρ2 S k
```

- **Meant to be:** PROOF.md (0) and the remark on dependent sites: P(all of S closed) ≤ ε̃^|S|.
- **Difference:** P(every cell of S dead next) ≤ Π_k E_k(S), for every S whose cells have a live cell in their closed neighbourhood.

### `prod_Ek_le` (`mathlib/GumpMath/RowLifeKagomeH.lean`)

```lean
theorem prod_Ek_le {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) (N : ℕ) (S : Finset ℕ) (hS : S ⊆ range (2 * N)) : ((∏ k ∈ range N, Ek ρ1 ρ2 S k : ℚ) : ℝ) ≤ epsT ρ1 ρ2 ^ S.card
```

- **Meant to be:** PROOF.md (0): hence P(all of S closed) ≤ ε̃^|S| (ε ≤ ε̃).
- **Difference:** Same, with ε̃ = `epsT` = Real.sqrt(1 − 2ρ1²ρ2 + ρ1³ρ2²).

### `row_hyps` (`mathlib/GumpMath/RowLifeKagomeMain.lean`)

```lean
theorem row_hyps {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) : (∀ x y, 0 ≤ PR (N := N) ρ1 ρ2 x y) ∧ (∀ y x, PR (N := N) ρ1 ρ2 y x ≠ 0 → ∀ i, inE liveR y i → dry liveR x i) ∧ (∀ y (S : Finset (ZMod (2 * N))), (∀ i ∈ S, ¬ inE liveR y i) → ∑ x, PR ρ1 ρ2 y x * ind (∀ i ∈ S, dry liveR x i) ≤ epsT ρ1 ρ2 ^ S.card)
```

- **Meant to be:** PROOF.md §6, proof of Theorem 2: Lemma 1, (D), (O), §2 and §3 do not involve the law of the coins; with (0), Proposition 2 holds with ε̃.
- **Difference:** (D) and (H) with ε̃ for the row's kernel `PR` read on ℤ/2N.

### `row_peierls2` (`mathlib/GumpMath/RowLifeKagomeMain.lean`)

```lean
theorem row_peierls2 {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) (hq1 : ρ1 ^ 2 * ρ2 < 1) (hε : epsT ρ1 ρ2 ≤ 1 / 5) (t : ℕ) : ∑ y, (PR (N := N) ρ1 ρ2 ^ t) (fullR N) y * (ind (∃ i, liveR y i = true) * ∑ x, PR ρ1 ρ2 y x * ind (∀ i, dry liveR x i)) ≤ (2 * epsT ρ1 ρ2) ^ (2 * N) * (1 + ((2 * N : ℕ) : ℝ) / 4)
```

- **Meant to be:** PROOF.md Theorem 2: if ε̃ ≤ 1/5 then from the full row P(T = t) ≤ (2ε̃)^L (1 + L/4) for every t ≥ 1, every even L ≥ 4.
- **Difference:** Same, for every L = 2N ≥ 2, with ρ1²ρ2 < 1 (so ε̃ > 0).

### `reach_fullR` (`mathlib/GumpMath/RowLifeKagomeQSD.lean`)

```lean
theorem reach_fullR {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) (y : StR N) (hy : ∃ i, liveR y i = true) : ((((ρ1 ^ 3 * ρ2 ^ 2) ^ N : ℚ)) : ℝ) ^ (N) ≤ (PR ρ1 ρ2 ^ (N)) y (fullR N)
```

- **Meant to be:** PROOF.md §6, Lemma 5 (b) for the row: by (0), P(all of a set of sites open) ≥ q^(number of sites).
- **Difference:** P(full row after N = L/2 generations) ≥ (ρ1³ρ2²)^(N·N) (all coins heads); ρ1³ρ2² ≥ q², so this is ≥ q^(L·L/2), the paper's bound.

### `hazard_geR` (`mathlib/GumpMath/RowLifeKagomeQSD.lean`)

```lean
theorem hazard_geR {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 ≤ 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 ≤ 1) {μ : (row N).Living (2 * N) → ℝ} {lam : ℝ} (hμ : ((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2) (biasR_le_one h1' h2')).IsQSD μ lam) : ((((1 - ρ1) ^ 3 * (1 - ρ2) ^ 2) ^ N : ℚ) : ℝ) ≤ ((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2) (biasR_le_one h1' h2')).hazard μ
```

- **Meant to be:** PROOF.md §6, (iii) for the row: when all coins are dead every cell is dead next, probability (1−ρ1)^{3L/2}(1−ρ2)^L ≥ β^L.
- **Difference:** The death rate from every quasi-stationary law is ≥ ((1−ρ1)³(1−ρ2)²)^N; `lntau_row` uses ≥ β^{2N}.

### `lntau_of_deadR` (`mathlib/GumpMath/RowLifeKagomeQSD.lean`)

```lean
theorem lntau_of_deadR {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1) (hq : 0 < ρ1 ^ 3 * ρ2 ^ 2) {δ : ℝ} (hδ0 : 0 < δ) (hδ : δ ≤ 1 / 4) (hdead : ∀ n, deadPR (N := N) ρ1 ρ2 n ≤ n * δ) {μ : (row N).Living (2 * N) → ℝ} {lam : ℝ} (hμ : ((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2) (biasR_le_one h1'.le h2'.le)).IsQSD μ lam) : -Real.log δ - Real.log (4 * Real.log 2 + 4 * (N : ℝ) * N * Real.log (1 / ((ρ1 ^ 3 * ρ2 ^ 2 : ℚ) : ℝ))) ≤ Real.log (((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2) (biasR_le_one h1'.le h2'.le)).lifetime μ)
```

- **Meant to be:** PROOF.md Theorem 1′ (ii) for the row.
- **Difference:** Same as `lntau_of_dead` with (ρ1³ρ2²)^(N·N) in place of q^(L·⌊L/2⌋).

### `lntau_row` (`mathlib/GumpMath/RowLifeKagomeQSD.lean`)

```lean
theorem lntau_row {ρ1 ρ2 : ℚ} (h1 : 0 ≤ ρ1) (h1' : ρ1 < 1) (h2 : 0 ≤ ρ2) (h2' : ρ2 < 1) (hε : epsT ρ1 ρ2 ≤ 1 / 5) (hq0 : 0 < ρ1 ^ 2 * ρ2) (hN2 : 2 ≤ N) : (∃ μ lam, ((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2) (biasR_le_one h1'.le h2'.le)).IsDominantQSD μ lam) ∧ ∀ {μ : (row N).Living (2 * N) → ℝ} {lam : ℝ}, ((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2) (biasR_le_one h1'.le h2'.le)).IsQSD μ lam → ((2 * N : ℕ) : ℝ) * Real.log (1 / (2 * epsT ρ1 ρ2)) - Real.log (1 + ((2 * N : ℕ) : ℝ) / 4) - Real.log (4 * Real.log 2 + 2 * ((2 * N : ℕ) : ℝ) ^ 2 * Real.log (1 / ((ρ1 ^ 2 * ρ2 : ℚ) : ℝ))) ≤ Real.log (((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2) (biasR_le_one h1'.le h2'.le)).lifetime μ) ∧ Real.log (((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2) (biasR_le_one h1'.le h2'.le)).lifetime μ) ≤ ((2 * N : ℕ) : ℝ) * Real.log (1 / (((1 - ρ1) ^ 2 * (1 - ρ2) : ℚ) : ℝ))
```

- **Meant to be:** PROOF.md Theorem 2: if ε̃ ≤ 1/5 then for every even L ≥ 4, L·ln(1/(2ε̃)) − ln(1 + L/4) − ln(4 ln 2 + 2L² ln(1/q)) ≤ ln τ(R_L) ≤ L·ln(1/β).
- **Difference:** **Same statement for rational densities only** (`ref-rowlife` D1), about a row whose third cube faces are HELD dead: gump's rule would make most of them alive, and with them free the lifetime collapses (ln τ 52.5 → 5.1 at 2N = 8, ρ = 0.965; `ref-rowlife` D2), so this is a theorem about the clamped row, not about gump's free dynamics, for every quasi-stationary law of the row killed at its death, L = 2N ≥ 4, with 0 ≤ ρ1, ρ2 < 1 and q > 0, plus existence of a dominant law; ε̃ = `epsT` = Real.sqrt(1 − 2ρ1²ρ2 + ρ1³ρ2²). Realisation: the one-period quotient by (2N, −2N, 0) (the paper's own check used the oracle's torus H = L).

### `fullR_to_all` (`mathlib/GumpMath/RowLifeKagomeUnique.lean`)

```lean
theorem fullR_to_all {ρ1 ρ2 : ℚ} (h1 : 0 < ρ1) (h1' : ρ1 < 1) (h2 : 0 < ρ2) (h2' : ρ2 < 1) (y : StR N) : 0 < (row N).P (biasR ρ1 ρ2) (fullR N) y
```

- **Meant to be:** PROOF.md §6, Lemma 5 (a) for the row: from the full row a cell is alive next iff one of its three coins is; for a pair of one cube all four patterns have positive probability.
- **Difference:** Same: every state of the row has positive one-step probability from the full row, 0 < ρ1, ρ2 < 1.

### `row_qsd_unique` (`mathlib/GumpMath/RowLifeKagomeUnique.lean`)

```lean
theorem row_qsd_unique {ρ1 ρ2 : ℚ} (h1 : 0 < ρ1) (h1' : ρ1 < 1) (h2 : 0 < ρ2) (h2' : ρ2 < 1) : ∃ μ lam, ((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1.le h2.le) (biasR_le_one h1'.le h2'.le)).IsQSD μ lam ∧ 0 < lam ∧ (∀ x, 0 < μ x) ∧ ∀ ν lam', ((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1.le h2.le) (biasR_le_one h1'.le h2'.le)).IsQSD ν lam' → ν = μ ∧ lam' = lam
```

- **Meant to be:** PROOF.md §4 and §6: the quasi-stationary law of the row is unique.
- **Difference:** Same, for 0 < ρ1, ρ2 < 1, positive on every living state.

### `rowR_next` (`mathlib/GumpMath/RowLifeKagomeH.lean`)

```lean
theorem rowR_next {N : ℕ} (hN : 0 < N) (x ω : ℕ) {m : ℕ} (hm : m < 2 * N) : ((row N).next x ω).testBit m = decide (4 ≤ bit x ((m + 2 * N - 1) % (2 * N)) + bit x m + bit x ((m + 1) % (2 * N)) + bR ω m)
```

- **Meant to be:** PROOF.md Lemma 1 for the row, for the chain's next state.
- **Difference:** `row_step_Y`/`row_step_X` read through `Skin.next`, one formula for every cell (b_m = `bR`).

### `rowR_dry` (`mathlib/GumpMath/RowLifeKagomeH.lean`)

```lean
theorem rowR_dry {N : ℕ} (hN : 0 < N) (x ω : ℕ) {m : ℕ} (hm : m < 2 * N) (h : ¬ nbLiveR N x m) : ((row N).next x ω).testBit m = false
```

- **Meant to be:** PROOF.md (D) for the row.
- **Difference:** Same, for every coin pattern.

### `dead_leR` (`mathlib/GumpMath/RowLifeKagomeQSD.lean`)

```lean
theorem dead_leR (hq1 : ρ1 ^ 2 * ρ2 < 1) (hε : epsT ρ1 ρ2 ≤ 1 / 5) (n : ℕ) : deadPR (N := N) ρ1 ρ2 n ≤ n * ((2 * epsT ρ1 ρ2) ^ (2 * N) * (1 + ((2 * N : ℕ) : ℝ) / 4))
```

- **Meant to be:** PROOF.md Theorem 1′ (i) for the row.
- **Difference:** P_full(dead at n) ≤ n·(2ε̃)^L(1 + L/4), L = 2N.

### `lam_pow_geR` (`mathlib/GumpMath/RowLifeKagomeQSD.lean`)

```lean
theorem lam_pow_geR {μ : (row N).Living (2 * N) → ℝ} {lam : ℝ} (hμ : ((row N).killed (biasR ρ1 ρ2) (2 * N) (biasR_nonneg h1 h2) (biasR_le_one h1' h2')).IsQSD μ lam) (n : ℕ) : ((((ρ1 ^ 3 * ρ2 ^ 2) ^ N : ℚ)) : ℝ) ^ (N) * (1 - deadPR (N := N) ρ1 ρ2 n) ≤ lam ^ (N + n)
```

- **Meant to be:** PROOF.md Theorem 1′ (ii), first display, for the row.
- **Difference:** λ^(N + n) ≥ (ρ1³ρ2²)^(N·N)·(1 − P_full(dead at n)) for every quasi-stationary law.

### `row_cfg_periodic` (`mathlib/GumpMath/RowLifePeriodic.lean`)

```lean
theorem row_cfg_periodic (N x ω : ℕ) (p : Pt) : (Row.row N).cfg x ω (p + ⟨2 * N, -(2 * N), 0⟩) = (Row.row N).cfg x ω p
```

- **Meant to be:** ref-b2 F1 repair for the row: the quotient by (L, −L, 0).
- **Difference:** The row skin's configuration repeats under (2N, −2N, 0) at every point.

## Oriented site percolation on a cylinder with a general row law (PROOF.md, 'Remark (generality)'; the comparison process of Corollary 7; mathlib/GumpMath/RowLifeOSP.lean)

### `osp_hyps` (`mathlib/GumpMath/RowLifeOSP.lean`)

```lean
theorem osp_hyps {w : (ZMod N → Bool) → ℝ} {ε : ℝ} (hw0 : ∀ O, 0 ≤ w O) (hI : ∀ S : Finset (ZMod N), ∑ O, w O * ind (∀ J ∈ S, O J = false) ≤ ε ^ S.card) : (∀ x y, 0 ≤ Pw w x y) ∧ (∀ y x, Pw w y x ≠ 0 → ∀ i, inE liveO y i → dry liveO x i) ∧ (∀ y (S : Finset (ZMod N)), (∀ i ∈ S, ¬ inE liveO y i) → ∑ x, Pw w y x * ind (∀ i ∈ S, dry liveO x i) ≤ ε ^ S.card)
```

- **Meant to be:** PROOF.md, Remark (generality): §2–§3 use only (D), (O) and P(all of S closed) ≤ ε^|S|.
- **Difference:** The chain ξ' = {J ∈ O : ξ meets {J−1, J, J+1}}, O drawn from any row law w with (I) row by row (P(O misses S) ≤ ε^|S| for every S), satisfies (D) and (H) with ε.

### `osp_peierls` (`mathlib/GumpMath/RowLifeOSP.lean`)

```lean
theorem osp_peierls {w : (ZMod N → Bool) → ℝ} {ε : ℝ} (hw0 : ∀ O, 0 ≤ w O) (hI : ∀ S : Finset (ZMod N), ∑ O, w O * ind (∀ J ∈ S, O J = false) ≤ ε ^ S.card) (hε : 0 < ε) (hε5 : ε ≤ 1 / 5) (t : ℕ) : ∑ y, (Pw w ^ t) (fun _ => true) y * (ind (∃ i, liveO y i = true) * ∑ x, Pw w y x * ind (∀ i, dry liveO x i)) ≤ (2 * ε) ^ N * (1 + N / 4)
```

- **Meant to be:** PROOF.md, Remark (generality): for oriented site percolation with three parents on a cylinder, P(no open path from row 0 to row t, some open path to row t − 1) ≤ δ₁; Corollary 7's comparison process ξ.
- **Difference:** From ξ₀ = ℤ/N, P(ξ_t ≠ ∅, ξ_{t+1} = ∅) ≤ (2ε)^N(1 + N/4) for every t, every N ≥ 1, ε ∈ (0, 1/5], every row law with (I). Corollary 7 itself (any dominated process; (I) from independence within residue classes mod 3) is not formalised.

### `I_of_classes` (`mathlib/GumpMath/RowLifeOSP.lean`)

```lean
theorem I_of_classes {w : (ZMod N → Bool) → ℝ} {ε : ℝ} (hw0 : ∀ O, 0 ≤ w O) (hε0 : 0 < ε) (hε1 : ε ≤ 1) (hIc : ∀ S : Finset (ZMod N), (∀ J ∈ S, ∀ J' ∈ S, J.val % 3 = J'.val % 3) → ∑ O, w O * ind (∀ J ∈ S, O J = false) ≤ ε ^ S.card) (S : Finset (ZMod N)) : ∑ O, w O * ind (∀ J ∈ S, O J = false) ≤ (ε ^ ((1 : ℝ) / 3)) ^ S.card
```

- **Meant to be:** PROOF.md Corollary 7: (I) holds with ε̃ = ε^{1/3} if … for each n the events O(J, n) with J in one residue class mod 3 are independent; in each time row at least a third of the sites of S lie in one residue class.
- **Difference:** Row by row: if P(O misses S) ≤ ε^|S| for every S inside one residue class mod 3 (val % 3), then P(O misses S) ≤ (ε^{1/3})^|S| for every S. 3 ∣ N is not needed for this step (it is needed in the paper for the independence of the blocks' events, which is here a hypothesis on w).

### `osp_cor7` (`mathlib/GumpMath/RowLifeOSP.lean`)

```lean
theorem osp_cor7 {w : (ZMod N → Bool) → ℝ} (hw0 : ∀ O, 0 ≤ w O) (hIc : ∀ S : Finset (ZMod N), (∀ J ∈ S, ∀ J' ∈ S, J.val % 3 = J'.val % 3) → ∑ O, w O * ind (∀ J ∈ S, O J = false) ≤ (1 / 125 : ℝ) ^ S.card) (t : ℕ) : ∑ y, (Pw w ^ t) (fun _ => true) y * (ind (∃ i, liveO y i = true) * ∑ x, Pw w y x * ind (∀ i, dry liveO x i)) ≤ (2 / 5 : ℝ) ^ N * (1 + N / 4)
```

- **Meant to be:** PROOF.md Corollary 7: ε ≤ 1/125 suffices; P(H_m = ∅ for some m ≤ n) ≤ n(2ε̃)^N(1 + N/4).
- **Difference:** For the comparison chain ξ itself: with P(O misses S) ≤ (1/125)^|S| on every S inside a residue class mod 3, P(ξ_t ≠ ∅, ξ_{t+1} = ∅) ≤ (2/5)^N(1 + N/4) at every t. The domination H ⊇ ξ of an arbitrary process and the mean (5/2)^N/(8(1 + N/4)) are not formalised.

## The skin chain: gump's own rule over fresh coins (BRIEF-2026-12-02 item 1; mathlib/GumpMath/SkinDef.lean, SkinChain.lean, SkinRate.lean)

### `weight_cylinder` (`mathlib/GumpMath/SkinDef.lean`)

```lean
theorem weight_cylinder (ρ : ℕ → ℚ) (c : ℕ → Option Bool) : ∑ ω ∈ range (2 ^ K.M), (if ∀ j ∈ range K.M, ∀ b, c j = some b → ω.testBit j = b then K.weight ρ ω else 0) = ∏ j ∈ range K.M, (match c j with | none => 1 | some b => bern (ρ j) b)
```

- **Meant to be:** The coin cells are independent coins, coin j heads with probability ρ_j, fresh every generation.
- **Difference:** Stated on the finite space of coin patterns (bit masks ω < 2^M) with weight(ω) = Π_j (ρ_j or 1 − ρ_j): for any choice of faces for any of the coins, the total weight of the patterns that agree is the product of those coins' probabilities. That is independence with the given one-coin laws; no measure-theoretic space is built (the patterns are a finite set with weights). 'Fresh every generation' is the Markov property, which is how the matrix P is used (powers of P); a path space is not constructed.

### `P_eq_filter` (`mathlib/GumpMath/SkinDef.lean`)

```lean
theorem P_eq_filter (ρ : ℕ → ℚ) (x y : Fin (2 ^ K.A)) : K.P ρ x y = ∑ ω ∈ (range (2 ^ K.M)).filter (fun ω => K.next x ω = y), K.weight ρ ω
```

- **Meant to be:** P(x, y) is the probability that the real cells are in state y one generation after x: the law of `Gump.step` on the real cells and the coins, read at the real cells.
- **Difference:** P(x, y) = the total weight of the coin patterns ω with `next x ω = y`, where `next x ω` is `Gump.step (cfg x ω)` read at the real cells and `cfg x ω` is the configuration of the whole lattice with real cell i alive iff bit i of x, coin j alive iff bit j of ω, everything else dead (a point is read through its representative `red`). Nothing is transcribed: the definition calls `Gump.step`. A state is a bit mask in the order of the list of real cells.

### `skin_rows_sum_one` (`mathlib/GumpMath/SkinGeom.lean`)

```lean
theorem skin_rows_sum_one (K : Skin) (ρ : ℕ → ℚ) (x : Fin (2 ^ K.A)) : ∑ y, K.P ρ x y = 1
```

- **Meant to be:** The rows of the kernel sum to 1.
- **Difference:** Same, for every skin (any two lists of points, any `red`) and any biases, in ℚ.

### `skin_kernel_nonneg` (`mathlib/GumpMath/SkinGeom.lean`)

```lean
theorem skin_kernel_nonneg (K : Skin) {ρ : ℕ → ℚ} (h0 : ∀ j, 0 ≤ ρ j) (h1 : ∀ j, ρ j ≤ 1) (x y : Fin (2 ^ K.A)) : 0 ≤ K.P ρ x y
```

- **Meant to be:** The entries are probabilities.
- **Difference:** Non-negative when every bias is in [0, 1].

### `empty_of_three` (`mathlib/GumpMath/SkinDef.lean`)

```lean
theorem empty_of_three (h : ∀ i < K.A, K.isCoin (K.red (K.cell i)) = false ∧ (nbrs (K.cell i)).countP (fun q => K.isCoin (K.red q)) ≤ 3) (ω : ℕ) : K.next 0 ω = 0
```

- **Meant to be:** The empty state is absorbing whenever every real cell has at most three coin neighbours (a birth needs four or five live neighbours).
- **Difference:** Same, with the hypothesis written out: no real cell's representative is a coin cell, and at most three of its twelve neighbours have a coin cell as representative (counted with multiplicity). Conclusion: every coin pattern sends ∅ to ∅.

### `Layered.coin_nbrs_le_three` (`mathlib/GumpMath/SkinGeom.lean`)

```lean
theorem Layered.coin_nbrs_le_three {K : Skin} {δ : Diag} {L : ℤ} (h : K.Layered δ L) {p : Pt} (hp : L < δ.dot p) : (nbrs p).countP (fun q => K.isCoin (K.red q)) ≤ 3
```

- **Meant to be:** The geometric fact: under a face, a real cell has at most three coin neighbours (two one layer down, one two layers down: T1).
- **Difference:** For every skin whose coins lie at or below a level L along a body diagonal (`Layered`) and every point above L, from `Gump.below_le_three`. The skins under hull and wrapped faces are instances (`ofHull_three`, `ofTorus_three`).

### `Layered.dead_above` (`mathlib/GumpMath/SkinDef.lean`)

```lean
theorem Layered.dead_above {δ : Diag} {L : ℤ} (h : K.Layered δ L) {C : ℤ} (hC : L ≤ C) {x : ℕ} (hx : ∀ i < K.A, x.testBit i = true → δ.dot (K.cell i) ≤ C) (ω : ℕ) : ∀ i < K.A, (K.next x ω).testBit i = true → δ.dot (K.cell i) ≤ C
```

- **Meant to be:** T2 for the skin: a state with no live real cell above a level has none above it one generation later, whatever the coins show.
- **Difference:** For any level C ≥ L (L the level of the highest coins). The proof is `Gump.above_sealed` and `Sealed.step_dead` applied to `cfg x ω`.

### `Layered.empty_absorbing` (`mathlib/GumpMath/SkinDef.lean`)

```lean
theorem Layered.empty_absorbing {δ : Diag} {L : ℤ} (h : K.Layered δ L) (hreal : ∀ i < K.A, L < δ.dot (K.cell i)) (ρ : ℕ → ℚ) : K.P ρ ⟨0, Nat.pos_of_ne_zero (by positivity)⟩ ⟨0, Nat.pos_of_ne_zero (by positivity)⟩ = 1
```

- **Meant to be:** P(∅, ∅) = 1.
- **Difference:** For every layered skin whose real cells lie above its coins, all biases.

### `Layered.face_closed` (`mathlib/GumpMath/SkinDef.lean`)

```lean
theorem Layered.face_closed {δ : Diag} {L : ℤ} (h : K.Layered δ L) {C : ℤ} (hC : L ≤ C) {F : ℕ} (hlow : ∀ i < K.A, F ≤ i → δ.dot (K.cell i) ≤ C) (hhigh : ∀ i < K.A, i < F → C < δ.dot (K.cell i)) {x : ℕ} (hx : x % 2 ^ F = 0) (ω : ℕ) : K.next x ω % 2 ^ F = 0
```

- **Meant to be:** A face that is empty stays empty (so 'the face dies' is an absorbing event).
- **Difference:** When the first F real cells are exactly the real cells above a level C ≥ L: x mod 2^F = 0 implies (next x ω) mod 2^F = 0 for every coin pattern.

### `Layered.next_of_firewall` (`mathlib/GumpMath/SkinDef.lean`)

```lean
theorem Layered.next_of_firewall {δ : Diag} {L : ℤ} (h : K.Layered δ L) (hreal : ∀ i < K.A, L < δ.dot (K.cell i)) {x : ℕ} (hx : ∀ i < K.A, x.testBit i = true → L + 6 < δ.dot (K.cell i)) (ω : ℕ) : K.next x ω = K.next x 0
```

- **Meant to be:** T3 for the skin: live cells more than three layers above the coins never feel the coins.
- **Difference:** If every live cell of x lies at δ·p > L + 6, then next x ω = next x 0 for every ω (the real cells in the band L < s ≤ L + 6 are dead and stay dead; the others have no coin within reach).

### `Layered.still_of_firewall` (`mathlib/GumpMath/SkinDef.lean`)

```lean
theorem Layered.still_of_firewall {δ : Diag} {L : ℤ} (h : K.Layered δ L) (hreal : ∀ i < K.A, L < δ.dot (K.cell i)) (x : Fin (2 ^ K.A)) (hx : ∀ i < K.A, (x : ℕ).testBit i = true → L + 6 < δ.dot (K.cell i)) (hfix : K.next x 0 = x) (ρ : ℕ → ℚ) : K.P ρ x x = 1
```

- **Meant to be:** A still life above a firewall is fixed with probability 1.
- **Difference:** If x is fixed when every coin shows tails and its live cells lie more than three layers above the coins, then P(x, x) = 1 for all biases.

### `exists_dominant` (`mathlib/GumpMath/SkinChain.lean`)

```lean
theorem exists_dominant (ρ : ℕ → ℚ) (F : ℕ) (h0 : ∀ j, 0 ≤ ρ j) (h1 : ∀ j, ρ j ≤ 1) [Nonempty (K.Living F)] : ∃ μ lam, (K.killed ρ F h0 h1).IsDominantQSD μ lam
```

- **Meant to be:** The chain is a killed chain in the sense of ChainTilt.lean, so `exists_qsd` gives a dominant quasi-stationary law for every skin.
- **Difference:** `Skin.killed ρ F` is the `KilledChain` on the states with a live cell among the first F real cells (F = the face's size: killed at the face's death; F = A: killed at the empty skin). `IsDominantQSD` is the chain arm's: λ maximal among quasi-stationary laws, λ ≥ Q u u, and λ the decay rate of the longest-lived start. Needs one living state. Uniqueness of the law is not proved.

### `skin_face_death` (`mathlib/GumpMath/SkinGeom.lean`)

```lean
theorem skin_face_death (K : Skin) (ρ : ℕ → ℚ) (F : ℕ) (h0 : ∀ j, 0 ≤ ρ j) (h1 : ∀ j, ρ j ≤ 1) (x : K.Living F) : (K.killed ρ F h0 h1).death x = ∑ y ∈ Finset.univ.filter (fun y : Fin (2 ^ K.A) => (y : ℕ) % 2 ^ F = 0), ((K.P ρ x.1 y : ℚ) : ℝ)
```

- **Meant to be:** The killing is the face's death.
- **Difference:** The killed chain's death probability from x equals the total probability of the states whose first F cells are dead.

### `log_lifetime` (`mathlib/GumpMath/SkinChain.lean`)

```lean
theorem log_lifetime {σ : Type*} [Fintype σ] [DecidableEq σ] {C : KilledChain σ} {μ : σ → ℝ} {lam : ℝ} (h : C.IsQSD μ lam) (hl : lam < 1) : Real.log (C.lifetime μ) = -Real.log (1 - lam)
```

- **Meant to be:** ln τ = −ln(1 − λ) for a quasi-stationary law, τ = E_μ T.
- **Difference:** τ is `KilledChain.lifetime` = Σ_t P_μ(T > t) (the chain arm's definition; the path space is not constructed). Needs λ < 1.

### `next_eq` (`mathlib/GumpMath/SkinChain.lean`)

```lean
theorem next_eq {K : Skin} (h : c.tabOK K = true) (x ω : ℕ) : K.next x ω = c.next K.A x ω
```

- **Meant to be:** (the tie of the certificates to gump) the stepper the kernel runs is the definition's.
- **Difference:** If `Data.tabOK` holds (decided by the kernel: each real cell is a cell of the lattice, is its own representative and no other real or coin cell; each neighbour's representative is at most one real or coin cell; the table lists them), then the table stepper `Data.next` equals `Skin.next`, i.e. `Gump.step` on `cfg x ω`, for every x and ω.

### `qsd_le` (`mathlib/GumpMath/SkinChain.lean`)

```lean
theorem qsd_le (v : σ → ℝ) (lamU : ℝ) (hv : ∀ x, 0 < v x) (h : ∀ x, (C.Q *ᵥ v) x ≤ lamU * v x) {μ : σ → ℝ} {lam : ℝ} (hq : C.IsQSD μ lam) : lam ≤ lamU
```

- **Meant to be:** An upper certificate: Q v ≤ λ v with v > 0 bounds every quasi-stationary eigenvalue.
- **Difference:** For any `KilledChain`; v must be positive on every living state.

### `surv_le` (`mathlib/GumpMath/SkinChain.lean`)

```lean
theorem surv_le (v : σ → ℝ) (lamU vmin : ℝ) (hlam : 0 ≤ lamU) (hmin : 0 < vmin) (hv : ∀ x, vmin ≤ v x) (h : ∀ x, (C.Q *ᵥ v) x ≤ lamU * v x) (t : ℕ) (x : σ) : C.survFrom t x ≤ v x / vmin * lamU ^ t
```

- **Meant to be:** The same vector bounds survival from every state for every t.
- **Difference:** P_x(T > t) ≤ (v(x)/v_min) λ^t, with `survFrom` = (Q^t 1)(x).

### `dominant_ge` (`mathlib/GumpMath/SkinChain.lean`)

```lean
theorem dominant_ge (w : σ → ℝ) (mu0 wmax : ℝ) (hmu : 0 ≤ mu0) (hw : ∀ x, 0 ≤ w x) (hmax : ∀ x, w x ≤ wmax) (h : ∀ x, mu0 * w x ≤ (C.Q *ᵥ w) x) (x0 : σ) (hx0 : 0 < w x0) {μ : σ → ℝ} {lam : ℝ} (hd : C.IsDominantQSD μ lam) : mu0 ≤ lam
```

- **Meant to be:** A lower certificate: Q w ≥ μ w with w ≥ 0, w(x₀) > 0 bounds the dominant eigenvalue below.
- **Difference:** For the dominant law only (through its decay clause); w may vanish on states that cannot reach the dominant class.

### `Data.rate` (`mathlib/GumpMath/SkinChain.lean`)

```lean
theorem Data.rate {K : Skin} (c : Data) (F : ℕ) (Vu Vl : ℕ → ℕ) (Lu Mu Ll Ml vmin wmax : ℕ) (h : c.tabOK K = true) (hup : ∀ x < 2 ^ K.A, c.rowUp F K.A K.M Lu Mu Vu x = true) (hlo : ∀ x < 2 ^ K.A, c.rowLo F K.A K.M Ll Ml Vl x = true) (hvu : ∀ x < 2 ^ K.A, Data.vecGe F Vu vmin x = true) (hvl : ∀ x < 2 ^ K.A, Data.vecLe F Vl wmax x = true) (hMu : 0 < Mu) (hMl : 0 < Ml) (hmin : 0 < vmin) (x0 : K.Living F) (hx0 : 0 < Vl x0.1) : (∀ μ lam, (c.chain F K h).IsQSD μ lam → lam ≤ (Lu : ℝ) / Mu) ∧ (∀ t x, (c.chain F K h).survFrom t x ≤ (Vu x.1 : ℝ) / vmin * ((Lu : ℝ) / Mu) ^ t) ∧ (∀ μ lam, (c.chain F K h).IsDominantQSD μ lam → (Ll : ℝ) / Ml ≤ lam ∧ lam ≤ (Lu : ℝ) / Mu)
```

- **Meant to be:** From a kernel-checked certificate to the rate of a skin.
- **Difference:** The three conclusions for the chain with every coin of bias n/D, from row checks over all 2^A states (given as ∀ x < 2^A, so that the kernel can check them in chunks).

### `Data.surv` (`mathlib/GumpMath/SkinRate.lean`)

```lean
theorem Data.surv {K : Skin} (c : Data) (F : ℕ) (Vs : ℕ → ℕ) (Ls Ms smin smax : ℕ) (h : c.tabOK K = true) (hs : ∀ x < 2 ^ K.A, c.rowUp F K.A K.M Ls Ms Vs x = true) (hG : ∀ x < 2 ^ K.A, Data.vecGe F Vs smin x = true) (hL : ∀ x < 2 ^ K.A, Data.vecLe F Vs smax x = true) (hMs : 0 < Ms) (hmin : 0 < smin) (t : ℕ) (x : K.Living F) : (c.chain F K h).survFrom t x ≤ (smax : ℝ) / smin * ((Ls : ℝ) / Ms) ^ t
```

- **Meant to be:** Survival from every state, with a readable constant.
- **Difference:** P_x(T > t) ≤ (smax/smin)(Ls/Ms)^t from a third vector.

## Skins under a hull face and under a wrapped face, every size and depth (mathlib/GumpMath/SkinFaces.lean, SkinGeom.lean)

### `mem_octCells` (`mathlib/GumpMath/SkinGeom.lean`)

```lean
theorem mem_octCells (R : ℕ) (p : Pt) : p ∈ octCells R ↔ p.isCell = true ∧ p.x.natAbs + p.y.natAbs + p.z.natAbs ≤ R
```

- **Meant to be:** The real and coin cells of `ofHull R d` are cells of the hull |x| + |y| + |z| ≤ R.
- **Difference:** The list `octCells R` holds exactly the cells with |x| + |y| + |z| ≤ R; layer j is its part with x + y + z = R − 2j (`mem_hLayer`). `ofHull R d` takes layers 0 … d − 1 as real (face first) and layers d, d + 1 as coins.

### `ofHull_layered` (`mathlib/GumpMath/SkinGeom.lean`)

```lean
theorem ofHull_layered (R d : ℕ) : (ofHull R d).Layered d111 ((R : ℤ) - 2 * (d : ℤ))
```

- **Meant to be:** Under a hull face the coins are the two layers beneath the real ones.
- **Difference:** `Layered` at L = R − 2d along (1,1,1), every R and d.

### `ofHull_empty` (`mathlib/GumpMath/SkinGeom.lean`)

```lean
theorem ofHull_empty (R d : ℕ) (hd : 1 ≤ d) (ρ : ℕ → ℚ) : (∀ ω, (ofHull R d).next 0 ω = 0) ∧ (ofHull R d).P ρ ⟨0, Nat.pos_of_ne_zero (by positivity)⟩ ⟨0, Nat.pos_of_ne_zero (by positivity)⟩ = 1
```

- **Meant to be:** The empty state is absorbing under every hull face, every depth.
- **Difference:** Every R, every d ≥ 1, all biases: every coin pattern sends ∅ to ∅ and P(∅, ∅) = 1. (For even R the face has no cells and the statement is about the deeper layers only.)

### `ofHull_face_closed` (`mathlib/GumpMath/SkinGeom.lean`)

```lean
theorem ofHull_face_closed (R d : ℕ) (hd : 1 ≤ d) {x : ℕ} (hx : x % 2 ^ hFace R = 0) (ω : ℕ) : (ofHull R d).next x ω % 2 ^ hFace R = 0
```

- **Meant to be:** A dead hull face stays dead.
- **Difference:** Every R, d ≥ 1: x mod 2^(face size) = 0 is preserved by every coin pattern.

### `ofHull_three` (`mathlib/GumpMath/SkinGeom.lean`)

```lean
theorem ofHull_three (R d : ℕ) (hd : 1 ≤ d) {i : ℕ} (hi : i < (ofHull R d).A) : (nbrs ((ofHull R d).cell i)).countP (fun q => (ofHull R d).isCoin ((ofHull R d).red q)) ≤ 3
```

- **Meant to be:** Every real cell under a hull face has at most three coin neighbours.
- **Difference:** Every R, d ≥ 1.

### `ofTorus_layered` (`mathlib/GumpMath/SkinGeom.lean`)

```lean
theorem ofTorus_layered (H K D d : ℕ) : (ofTorus H K D d).Layered d111 (1 - 2 * (d : ℤ))
```

- **Meant to be:** Under a wrapped face the coins are the two layers beneath the real ones.
- **Difference:** `ofTorus H K D d`: layer j is the dice arm's `gridCells H D` (the 3HD representatives of the layer x + y + z = 1 modulo the period lattice (H,K),(0,D)) moved by (−2j, 0, 0); a cell is read through `red`, the dice arm's `torus` reduction applied layer by layer. `Layered` at L = 1 − 2d, every H, K, D, d. Not proved here: that `red` identifies exactly the points that differ by the period lattice (the dice arm proves this for its layer, `DiceTorusReg.lean`), and no identification with the oracle's array torus.

### `ofTorus_empty` (`mathlib/GumpMath/SkinGeom.lean`)

```lean
theorem ofTorus_empty (H K D d : ℕ) (hd : 1 ≤ d) (ρ : ℕ → ℚ) : (∀ ω, (ofTorus H K D d).next 0 ω = 0) ∧ (ofTorus H K D d).P ρ ⟨0, Nat.pos_of_ne_zero (by positivity)⟩ ⟨0, Nat.pos_of_ne_zero (by positivity)⟩ = 1
```

- **Meant to be:** The empty state is absorbing under every wrapped face, every depth.
- **Difference:** Every H, K, D, every d ≥ 1, all biases.

### `ofTorus_face_closed` (`mathlib/GumpMath/SkinGeom.lean`)

```lean
theorem ofTorus_face_closed (H K D d : ℕ) (hd : 1 ≤ d) {x : ℕ} (hx : x % 2 ^ wFace H D = 0) (ω : ℕ) : (ofTorus H K D d).next x ω % 2 ^ wFace H D = 0
```

- **Meant to be:** A dead wrapped face stays dead.
- **Difference:** Every H, K, D, d ≥ 1.

### `ofTorus_three` (`mathlib/GumpMath/SkinGeom.lean`)

```lean
theorem ofTorus_three (H K D d : ℕ) (hd : 1 ≤ d) {i : ℕ} (hi : i < (ofTorus H K D d).A) : (nbrs ((ofTorus H K D d).cell i)).countP (fun q => (ofTorus H K D d).isCoin ((ofTorus H K D d).red q)) ≤ 3
```

- **Meant to be:** Every real cell under a wrapped face has at most three coin neighbours.
- **Difference:** Every H, K, D, d ≥ 1 (counted with multiplicity through `red`).

## Death is not certain from depth four on: a still life in the face that no coin reaches (mathlib/GumpMath/SkinGeom.lean)

### `ring_still` (`mathlib/GumpMath/SkinGeom.lean`)

```lean
theorem ring_still (R : ℕ) (hR : R % 2 = 1) : step (ringCfg R) = ringCfg R
```

- **Meant to be:** A hexagon ring of six cells in one {111} layer is a still life of gump.
- **Difference:** The six cells (R−5,1,4), (R−5,2,3), (R−4,0,4), (R−4,2,2), (R−3,0,3), (R−3,1,2) (`ringCfg_iff`), for every odd R, in the whole lattice: `Gump.step` fixes the configuration. By the kernel at R = 5 (`isOsc`) and `step_act`.

### `ringCfg_iff` (`mathlib/GumpMath/SkinGeom.lean`)

```lean
theorem ringCfg_iff (R : ℕ) (p : Pt) : ringCfg R p = true ↔ p = ⟨(R : ℤ) - 5, 1, 4⟩ ∨ p = ⟨(R : ℤ) - 5, 2, 3⟩ ∨ p = ⟨(R : ℤ) - 4, 0, 4⟩ ∨ p = ⟨(R : ℤ) - 4, 2, 2⟩ ∨ p = ⟨(R : ℤ) - 3, 0, 3⟩ ∨ p = ⟨(R : ℤ) - 3, 1, 2⟩
```

- **Meant to be:** The ring's cells.
- **Difference:** The configuration `ringCfg R` is alive exactly at the six listed points.

### `ofHull_ring_fixed` (`mathlib/GumpMath/SkinGeom.lean`)

```lean
theorem ofHull_ring_fixed (R d : ℕ) (hR : R % 2 = 1) (h5 : 5 ≤ R) (h4 : 4 ≤ d) : (∀ ω, (ofHull R d).next (ringState R d) ω = ringState R d) ∧ ∀ ρ : ℕ → ℚ, (ofHull R d).P ρ (ringState R d) (ringState R d) = 1
```

- **Meant to be:** If death is not certain for some skin (a still life in the top layers that no coin can reach), exhibit it.
- **Difference:** Exhibited for every odd R ≥ 5 and every d ≥ 4: in `ofHull R d` the state `ringState R d` (the ring's six face cells alive, every other real cell dead) is sent to itself by every coin pattern, and P(ring, ring) = 1 for all biases. Three dead real layers lie between the face and the coins; d = 4 is the least depth with room for them.

### `ringState_living` (`mathlib/GumpMath/SkinGeom.lean`)

```lean
theorem ringState_living (R d : ℕ) (hR : R % 2 = 1) (h5 : 5 ≤ R) : (ringState R d : ℕ) % 2 ^ hFace R ≠ 0
```

- **Meant to be:** The ring state has a live face cell.
- **Difference:** So it is a living state of the chain killed at the face's death.

### `ofHull_ring_forever` (`mathlib/GumpMath/SkinGeom.lean`)

```lean
theorem ofHull_ring_forever (R d : ℕ) (hR : R % 2 = 1) (h5 : 5 ≤ R) (h4 : 4 ≤ d) (t : ℕ) : ((ofHull R d).faceChain (hFace R)).survFrom t (ringLiving R d hR h5) = 1
```

- **Meant to be:** From the ring the face never dies.
- **Difference:** In the face chain (bias 21/50) P_ring(T > t) = 1 for every t. So 'death is certain' is false for these skins. (Lean does not state E T = ∞: at λ = 1 its `lifetime`, a `tsum`, evaluates to 0; `ref-skin`, minor.) The theorem covers one state: the ring with every other real cell dead.

### `ofHull_lambda_one` (`mathlib/GumpMath/SkinGeom.lean`)

```lean
theorem ofHull_lambda_one (R d : ℕ) (hR : R % 2 = 1) (h5 : 5 ≤ R) (h4 : 4 ≤ d) {μ : (ofHull R d).Living (hFace R) → ℝ} {lam : ℝ} (hd : ((ofHull R d).faceChain (hFace R)).IsDominantQSD μ lam) : lam = 1
```

- **Meant to be:** Hence λ = 1 for the dominant law.
- **Difference:** Every dominant quasi-stationary law of the face chain of `ofHull R d` (odd R ≥ 5, d ≥ 4) has λ = 1 exactly. The rate measured on such skins (BRIEF-2026-12-02 item 1, d = 4) is therefore not the dominant eigenvalue of this chain: it belongs to the chaotic class, which this file does not isolate.

## Certified rates of four small skins, coins of bias 21/50 (mathlib/GumpMath/SkinTorus1011.lean, SkinTorus1012.lean, SkinTorus1013.lean, SkinHull11.lean; skin_cert.py)

### `torus1011_rate` (`mathlib/GumpMath/SkinTorus1011.lean`)

```lean
theorem torus1011_rate : (∃ μ lam, ((ofTorus 1 0 1 1).faceChain 3).IsDominantQSD μ lam) ∧ (∀ μ lam, ((ofTorus 1 0 1 1).faceChain 3).IsDominantQSD μ lam → (0.5976835774988624412 : ℝ) ≤ lam ∧ lam ≤ 0.5976835774988624413 ∧ 0.9105163793 < Real.log (((ofTorus 1 0 1 1).faceChain 3).lifetime μ) ∧ Real.log (((ofTorus 1 0 1 1).faceChain 3).lifetime μ) < 0.9105163794) ∧ (∀ μ lam, ((ofTorus 1 0 1 1).faceChain 3).IsQSD μ lam → lam ≤ 0.5976835774988624413) ∧ (∀ t x, ((ofTorus 1 0 1 1).faceChain 3).survFrom t x ≤ 45 * (0.62 : ℝ) ^ t)
```

- **Meant to be:** The thinnest wrapped face (three cells a layer), one real layer: λ and ln τ.
- **Difference:** For the chain killed at the face's death: a dominant quasi-stationary law exists; every dominant law has 0.5976835774988624412 ≤ λ ≤ …413 and 0.9105163793 < ln τ < 0.9105163794; every quasi-stationary law has λ at most the upper bound; P_x(T > t) ≤ 45 · 0.62^t from every state with a live face cell. 'The' law: uniqueness is not proved, but λ is the same for every dominant law.

### `torus1012_rate` (`mathlib/GumpMath/SkinTorus1012.lean`)

```lean
theorem torus1012_rate : (∃ μ lam, ((ofTorus 1 0 1 2).faceChain 3).IsDominantQSD μ lam) ∧ (∀ μ lam, ((ofTorus 1 0 1 2).faceChain 3).IsDominantQSD μ lam → (0.5452064232196401457 : ℝ) ≤ lam ∧ lam ≤ 0.5452064232196401458 ∧ 0.7879116403 < Real.log (((ofTorus 1 0 1 2).faceChain 3).lifetime μ) ∧ Real.log (((ofTorus 1 0 1 2).faceChain 3).lifetime μ) < 0.7879116404) ∧ (∀ μ lam, ((ofTorus 1 0 1 2).faceChain 3).IsQSD μ lam → lam ≤ 0.5452064232196401458) ∧ (∀ t x, ((ofTorus 1 0 1 2).faceChain 3).survFrom t x ≤ 59 * (0.57 : ℝ) ^ t)
```

- **Meant to be:** The same face, two real layers (6 real cells, 64 states).
- **Difference:** Killed at the face's death (56 living states): 0.5452064232196401457 ≤ λ ≤ …458, 0.7879116403 < ln τ < 0.7879116404, same clauses. The brief's '64 states' chain killed at the empty skin has the d = 1 eigenvalue instead (measured, not proved: its dominant law sits on states whose face is already dead).

### `torus1013_rate` (`mathlib/GumpMath/SkinTorus1013.lean`)

```lean
theorem torus1013_rate : (∃ μ lam, ((ofTorus 1 0 1 3).faceChain 3).IsDominantQSD μ lam) ∧ (∀ μ lam, ((ofTorus 1 0 1 3).faceChain 3).IsDominantQSD μ lam → (0.5962191688977803352 : ℝ) ≤ lam ∧ lam ≤ 0.5962191688977803353 ∧ 0.9068830454 < Real.log (((ofTorus 1 0 1 3).faceChain 3).lifetime μ) ∧ Real.log (((ofTorus 1 0 1 3).faceChain 3).lifetime μ) < 0.9068830455) ∧ (∀ μ lam, ((ofTorus 1 0 1 3).faceChain 3).IsQSD μ lam → lam ≤ 0.5962191688977803353) ∧ (∀ t x, ((ofTorus 1 0 1 3).faceChain 3).survFrom t x ≤ 217 * (0.62 : ℝ) ^ t)
```

- **Meant to be:** The same face, three real layers (9 real cells, 512 states).
- **Difference:** Killed at the face's death (448 living states): 0.5962191688977803352 ≤ λ ≤ …353, 0.9068830454 < ln τ < 0.9068830455, survival ≤ 217 · 0.62^t from every state.

### `hull11_rate` (`mathlib/GumpMath/SkinHull11.lean`)

```lean
theorem hull11_rate : (∃ μ lam, ((ofHull 1 1).faceChain 3).IsDominantQSD μ lam) ∧ (∀ μ lam, ((ofHull 1 1).faceChain 3).IsDominantQSD μ lam → (0.4507005050804512386 : ℝ) ≤ lam ∧ lam ≤ 0.4507005050804512387 ∧ 0.5991114581 < Real.log (((ofHull 1 1).faceChain 3).lifetime μ) ∧ Real.log (((ofHull 1 1).faceChain 3).lifetime μ) < 0.5991114582) ∧ (∀ μ lam, ((ofHull 1 1).faceChain 3).IsQSD μ lam → lam ≤ 0.4507005050804512387) ∧ (∀ t x, ((ofHull 1 1).faceChain 3).survFrom t x ≤ 36 * (0.48 : ℝ) ^ t)
```

- **Meant to be:** The smallest skin under a hull face that is not trivial.
- **Difference:** `ofHull 1 1`: the three cells (1,0,0), (0,1,0), (0,0,1) of the face of the hull of radius 1 over the three cells of the opposite face as coins (the six faces of one cube). 0.4507005050804512386 ≤ λ ≤ …387, 0.5991114581 < ln τ < 0.5991114582. The 9-cell hull face (R = 3, d = 1) reads 15 coins: 2^15 coin patterns for each of 512 states is beyond what the kernel did here; not certified.

## The chain killed at a closed set; the firewall as a killing set; states no coin moves (2026-12-02, successor; mathlib/GumpMath/SkinKill.lean)

### `closed_absorbing` (`mathlib/GumpMath/SkinKill.lean`)

```lean
theorem closed_absorbing {kl : ℕ → Bool} (hc : K.ClosedBy kl) (ρ : ℕ → ℚ) (x y : Fin (2 ^ K.A)) (hx : kl x = true) (hy : kl y = false) : K.P ρ x y = 0
```

- **Meant to be:** The killing set of the chain for d ≥ 4 ('the face is dead OR the three real layers above the coins are dead') is absorbing, so the chain is a killed chain whose killing time is the first entrance into it.
- **Difference:** Stated for any skin and any killing set given by a Boolean test `kl` that is `ClosedBy` (no coin pattern leads out of it): P(x, y) = 0 from every killed x to every living y, for every bias. `killedBy ρ kl` is the `KilledChain` on the states with kl x = false (Q = P restricted). Closedness of the firewall set itself is `Layered.fw_closed`, `ofHull_fw_closed`, `ofTorus_fw_closed`.

### `killedBy_death` (`mathlib/GumpMath/SkinKill.lean`)

```lean
theorem killedBy_death (ρ : ℕ → ℚ) (kl : ℕ → Bool) (h0 : ∀ j, 0 ≤ ρ j) (h1 : ∀ j, ρ j ≤ 1) (x : K.LivingBy kl) : (K.killedBy ρ kl h0 h1).death x = ∑ y ∈ univ.filter (fun y : Fin (2 ^ K.A) => kl y = true), ((K.P ρ x.1 y : ℚ) : ℝ)
```

- **Meant to be:** The death probability of that chain is the probability of entering the killing set.
- **Difference:** Same, as a sum of P(x, y) over the killed y.

### `Layered.band_closed` (`mathlib/GumpMath/SkinKill.lean`)

```lean
theorem Layered.band_closed {δ : Diag} {L : ℤ} (h : K.Layered δ L) (hreal : ∀ i < K.A, L < δ.dot (K.cell i)) {x : ℕ} (hx : K.bandDead δ L x = true) (ω : ℕ) : K.bandDead δ L (K.next x ω) = true
```

- **Meant to be:** T3 for the skin: once the three real layers just above the coins are dead they stay dead, whatever the coins show and whatever the face does.
- **Difference:** For every layered skin whose real cells lie above the coins (δ·p > L): `bandDead δ L x` (every real cell with δ·p ≤ L + 6 dead) is preserved by every coin pattern; nothing is assumed about the cells above L + 6. Through `band_sealed` (T3's count).

### `Layered.deaf` (`mathlib/GumpMath/SkinKill.lean`)

```lean
theorem Layered.deaf {δ : Diag} {L : ℤ} (h : K.Layered δ L) (hreal : ∀ i < K.A, L < δ.dot (K.cell i)) {x : ℕ} (hx : K.bandDead δ L x = true) (ω : ℕ) : K.next x ω = K.next x 0
```

- **Meant to be:** Behind a dead band the skin no longer hears the coins.
- **Difference:** Every coin pattern gives the same next state as the all-tails pattern (`next_of_firewall`, restated with `bandDead`). So from then on the whole skin, the face included, evolves deterministically.

### `Layered.fw_closed` (`mathlib/GumpMath/SkinKill.lean`)

```lean
theorem Layered.fw_closed {δ : Diag} {L : ℤ} (h : K.Layered δ L) (hreal : ∀ i < K.A, L < δ.dot (K.cell i)) {C : ℤ} (hC : L ≤ C) {F : ℕ} (hlow : ∀ i < K.A, F ≤ i → δ.dot (K.cell i) ≤ C) (hhigh : ∀ i < K.A, i < F → C < δ.dot (K.cell i)) : K.ClosedBy (K.fwKill F δ L)
```

- **Meant to be:** The killing set 'face dead or band dead' is closed.
- **Difference:** For a layered skin whose first F real cells are exactly those above a level C ≥ L (the face): the union of the two closed sets (`face_closed`, `band_closed`).

### `fixed_lambda_one` (`mathlib/GumpMath/SkinKill.lean`)

```lean
theorem fixed_lambda_one {σ : Type*} [Fintype σ] [DecidableEq σ] (C : KilledChain σ) (u : σ) (huu : C.Q u u = 1) {μ : σ → ℝ} {lam : ℝ} (hd : C.IsDominantQSD μ lam) : lam = 1
```

- **Meant to be:** A living state that the chain never leaves forces λ = 1.
- **Difference:** For any killed chain: Q(u, u) = 1 at a living u implies that every dominant quasi-stationary law has λ = 1 (`fixed_survival`: P_u(T > t) = 1 for every t). `killedBy_fixed`: in a skin chain, a state that every coin pattern sends to itself has Q(u, u) = 1.

### `frozen_spec` (`mathlib/GumpMath/SkinKill.lean`)

```lean
theorem frozen_spec {K : Skin} (h : c.tabOK K = true) {x : ℕ} (hf : c.frozenOK K.A x = true) (ω : ℕ) : K.next x ω = x
```

- **Meant to be:** A kernel-checkable test that a state is sent to itself by every coin pattern.
- **Difference:** With the tables checked (`tabOK`), `frozenOK`: every real cell keeps its state for every number of heads h, 0 ≤ h ≤ (its number of coin neighbours, with multiplicity), on top of its live real neighbours. This is sufficient (every pattern gives some such h); on a wrapped skin where two neighbours are one coin it asks more than needed.

## Three real layers against four: the firewall as a theorem about depth (2026-12-02, successor; mathlib/GumpMath/SkinDepth.lean)

### `countP_offsets_dot` (`mathlib/GumpMath/SkinDepth.lean`)

```lean
theorem countP_offsets_dot (a : Axis) (f : ℤ → Bool) : (offsets a).countP (fun o => f (d111.dot o)) = bv (f (-4)) + 2 * bv (f (-2)) + 6 * bv (f 0) + 2 * bv (f 2) + bv (f 4)
```

- **Meant to be:** T1 used as a count: the neighbours of a cell lie 1, 2, 6, 2, 1 at Δs = −4, −2, 0, 2, 4.
- **Difference:** For any test f on the layer offset d111·o of the twelve neighbour offsets, the count is f(−4) + 2f(−2) + 6f(0) + 2f(2) + f(4); diagonal (1,1,1) only (the skins are layered along it). `count_layers`: hence the live-neighbour count of a configuration that depends only on the layer.

### `ofTorus_firewall` (`mathlib/GumpMath/SkinDepth.lean`)

```lean
theorem ofTorus_firewall (hd : 4 ≤ d) : (∀ i < wFace H D, 1 - 2 * (d : ℤ) + 6 < d111.dot ((ofTorus H K D d).cell i)) ∧ ∀ x, (ofTorus H K D d).bandDead d111 (1 - 2 * d) x = true → ∀ ω, (ofTorus H K D d).bandDead d111 (1 - 2 * d) ((ofTorus H K D d).next x ω) = true ∧ (ofTorus H K D d).next x ω = (ofTorus H K D d).next x 0
```

- **Meant to be:** With d ≥ 4, on every wrapped face: once real layers d − 3, d − 2, d − 1 are dead they stay dead whatever the coins and whatever the face does, and the face then evolves by a rule that reads no coin.
- **Difference:** Every H, K, D and every d ≥ 4: the face's cells lie strictly above the band (first clause), and for every x with `bandDead` and every coin pattern ω, `bandDead (next x ω)` and next x ω = next x 0. 'The face evolves by a rule that reads no coin' is stated for the whole skin (all real cells), which is more.

### `ofHull_firewall` (`mathlib/GumpMath/SkinDepth.lean`)

```lean
theorem ofHull_firewall (hd : 4 ≤ d) : (∀ i < hFace R, (R : ℤ) - 2 * (d : ℤ) + 6 < d111.dot ((ofHull R d).cell i)) ∧ ∀ x, (ofHull R d).bandDead d111 ((R : ℤ) - 2 * d) x = true → ∀ ω, (ofHull R d).bandDead d111 ((R : ℤ) - 2 * d) ((ofHull R d).next x ω) = true ∧ (ofHull R d).next x ω = (ofHull R d).next x 0
```

- **Meant to be:** The same for every hull face.
- **Difference:** Every R and every d ≥ 4, same clauses, level R − 2d.

### `ofTorus_fw_closed` (`mathlib/GumpMath/SkinDepth.lean`)

```lean
theorem ofTorus_fw_closed (hd : 1 ≤ d) : (ofTorus H K D d).ClosedBy ((ofTorus H K D d).fwKill (wFace H D) d111 (1 - 2 * d))
```

- **Meant to be:** The killing set of the firewall chain is closed on every wrapped face.
- **Difference:** Every H, K, D and d ≥ 1 (for d ≤ 3 the band contains the face and 'band dead' is the empty skin).

### `ofHull_fw_closed` (`mathlib/GumpMath/SkinDepth.lean`)

```lean
theorem ofHull_fw_closed (hd : 1 ≤ d) : (ofHull R d).ClosedBy ((ofHull R d).fwKill (hFace R) d111 ((R : ℤ) - 2 * d))
```

- **Meant to be:** The same for every hull face.
- **Difference:** Every R and d ≥ 1.

### `ofTorus_no_firewall` (`mathlib/GumpMath/SkinDepth.lean`)

```lean
theorem ofTorus_no_firewall (hH : 0 < H) (hD : 0 < D) (hd2 : 2 ≤ d) (hd3 : d ≤ 3) (S : ℤ → Prop) (hS : ∀ s, S s → ∃ j : ℕ, 1 ≤ j ∧ j < d ∧ s = 1 - 2 * (j : ℤ)) (hne : ∃ s, S s) : ∃ x < 2 ^ (ofTorus H K D d).A, (ofTorus H K D d).LayersDead S x ∧ ∃ ω, ¬ (ofTorus H K D d).LayersDead S ((ofTorus H K D d).next x ω)
```

- **Meant to be:** With d ≤ 3 there is no such closed set short of the empty skin; for d = 3, a state with every real layer below the face dead from which a coin pattern gives a birth.
- **Difference:** For d = 2, 3, every wrapped face with H, D ≥ 1, and EVERY nonempty set S of real layers strictly below the face (levels 1 − 2j, 1 ≤ j ≤ d − 1): a state x < 2^A with every layer of S dead and a coin pattern ω with a live cell of S in next x ω. The witnesses (all coins heads): if S holds the bottom layer, x = the whole face alive and every other real cell dead (a bottom cell then sees 1 live face cell and 3 heads at d = 3, 2 and 3 at d = 2: a birth); otherwise (d = 3, S = layer 1) x = face and layer 2 alive, layer 1 dead (2 + 2 + 1 = 5). The brief's d = 3 witness is the first case. For d = 1 there is no real layer below the face.

### `ofHull_no_firewall` (`mathlib/GumpMath/SkinDepth.lean`)

```lean
theorem ofHull_no_firewall (hR : R % 2 = 1) (h9 : 9 ≤ R) (hd2 : 2 ≤ d) (hd3 : d ≤ 3) (S : ℤ → Prop) (hS : ∀ s, S s → ∃ j : ℕ, 1 ≤ j ∧ j < d ∧ s = (R : ℤ) - 2 * (j : ℤ)) (hne : ∃ s, S s) : ∃ x < 2 ^ (ofHull R d).A, (ofHull R d).LayersDead S x ∧ ∃ ω, ¬ (ofHull R d).LayersDead S ((ofHull R d).next x ω)
```

- **Meant to be:** The same for hull faces.
- **Difference:** For every odd R ≥ 9 (the witness cell (R − 4 − 2j, 2, 2) must have all its neighbours at non-negative coordinates, i.e. away from the hull's other faces); R = 5, 7 are covered by `SkinDepthSmall.lean` (kernel witnesses, `ofHull_firewall_iff5`); at R = 3 the statement is false (argument in `notes/skin.md` §9.2).

### `ofTorus_firewall_iff` (`mathlib/GumpMath/SkinDepth.lean`)

```lean
theorem ofTorus_firewall_iff (hH : 0 < H) (hD : 0 < D) (hd : 1 ≤ d) : (∃ S : ℤ → Prop, (∃ s, S s) ∧ (∀ s, S s → ∃ j : ℕ, 1 ≤ j ∧ j < d ∧ s = 1 - 2 * (j : ℤ)) ∧ (ofTorus H K D d).LayersClosed S) ↔ 4 ≤ d
```

- **Meant to be:** The structural difference between three real layers and four.
- **Difference:** On every wrapped face (H, D ≥ 1) and every d ≥ 1: a nonempty set of real layers strictly below the face whose death is preserved by every coin pattern (`LayersClosed`; whatever the other cells do) exists iff d ≥ 4. Nothing here is about rates: the measured cliff in ln τ between d = 3 and d = 4 is not derived from it (`notes/skin.md`, section 9.2).

### `ofHull_firewall_iff` (`mathlib/GumpMath/SkinDepth.lean`)

```lean
theorem ofHull_firewall_iff (hR : R % 2 = 1) (h9 : 9 ≤ R) (hd : 1 ≤ d) : (∃ S : ℤ → Prop, (∃ s, S s) ∧ (∀ s, S s → ∃ j : ℕ, 1 ≤ j ∧ j < d ∧ s = (R : ℤ) - 2 * (j : ℤ)) ∧ (ofHull R d).LayersClosed S) ↔ 4 ≤ d
```

- **Meant to be:** The same for hull faces.
- **Difference:** Every odd R ≥ 9.

### `ofHull_firewall_iff5` (`mathlib/GumpMath/SkinDepthSmall.lean`)

```lean
theorem ofHull_firewall_iff5 {R d : ℕ} (hR : R % 2 = 1) (h5 : 5 ≤ R) (hd : 1 ≤ d) : (∃ S : ℤ → Prop, (∃ s, S s) ∧ (∀ s, S s → ∃ j : ℕ, 1 ≤ j ∧ j < d ∧ s = (R : ℤ) - 2 * (j : ℤ)) ∧ (ofHull R d).LayersClosed S) ↔ 4 ≤ d
```

- **Meant to be:** The same iff for the hull faces of radius 5 and 7.
- **Difference:** Every odd R ≥ 5 (`ofHull_firewall_iff` covers R ≥ 9; R = 5, 7 by the kernel at witness cells found by a script, through `ofHull_no_firewall_of`). False at R = 3: with d = 3, 'layers 1 and 2 dead' is closed there, the hull cutting the coin layers (measured, not stated in Lean).

### `ofHull_no_firewall_of` (`mathlib/GumpMath/SkinDepthSmall.lean`)

```lean
theorem ofHull_no_firewall_of {R d : ℕ} (hd2 : 2 ≤ d) (hd3 : d ≤ 3) (w1 : ∃ i < (ofHull R d).A, d111.dot ((ofHull R d).cell i) = (R : ℤ) - 2 * ((d - 1 : ℕ) : ℤ) ∧ ((ofHull R d).next (layerState (ofHull R d) (fun s => decide (s - R = 0))) (allHeads (ofHull R d))).testBit i = true) (w2 : d = 3 → ∃ i < (ofHull R d).A, d111.dot ((ofHull R d).cell i) = (R : ℤ) - 2 ∧ ((ofHull R d).next (layerState (ofHull R d) (fun s => decide (s - R = 0 ∨ s - R = -4))) (allHeads (ofHull R d))).testBit i = true) (S : ℤ → Prop) (hS : ∀ s, S s → ∃ j : ℕ, 1 ≤ j ∧ j < d ∧ s = (R : ℤ) - 2 * (j : ℤ)) (hne : ∃ s, S s) : ∃ x < 2 ^ (ofHull R d).A, (ofHull R d).LayersDead S x ∧ ∃ ω, ¬ (ofHull R d).LayersDead S ((ofHull R d).next x ω)
```

- **Meant to be:** The d ≤ 3 argument with its two witnesses as hypotheses.
- **Difference:** W1 (face alive, the rest dead, all heads: a birth in the bottom real layer) and, for d = 3, W2 (face and layer 2 alive, layer 1 dead, all heads: a birth in layer 1) imply the conclusion of `ofHull_no_firewall` for that R.

## The firewall chain: certified rate on the thin wrapped face at d = 4, and λ = 1 on hull faces (2026-12-02, successor; SkinKillCert.lean, SkinTorus1014Fw.lean, SkinHullFrozen.lean)

### `Data.rateK` (`mathlib/GumpMath/SkinKillCert.lean`)

```lean
theorem Data.rateK (h : c.tabOK K = true) (E Lu Mu Ll Ml vmin vmax wmax : ℕ) (gu gl : ℕ → ℕ) (hrows : ∀ x < 2 ^ K.A, c.rowK kl K.A K.M E Lu Mu Ll Ml gu gl x = true) (hent : ∀ x < 2 ^ K.A, Data.entK kl gu gl vmin vmax wmax x = true) (hE : c.D ^ K.M * wmax < 2 ^ E) (hMu : 0 < Mu) (hMl : 0 < Ml) (hmin : 0 < vmin) (x0 : K.LivingBy kl) (hx0 : 0 < gl x0.1) : (∀ μ lam, (c.chainK kl K h).IsQSD μ lam → lam ≤ (Lu : ℝ) / Mu) ∧ (∀ t x, (c.chainK kl K h).survFrom t x ≤ (vmax : ℝ) / vmin * ((Lu : ℝ) / Mu) ^ t) ∧ (∀ μ lam, (c.chainK kl K h).IsDominantQSD μ lam → (Ll : ℝ) / Ml ≤ lam ∧ lam ≤ (Lu : ℝ) / Mu)
```

- **Meant to be:** A certificate for the rate of a skin killed at any set, checked in one pass over the coin patterns.
- **Difference:** Like `Data.rate` (SkinChain.lean) for `killedBy` with any test kl: the summand U(y)·2^E + V(y) carries both vectors (rows `Data.rowK`, entries `Data.entK`); requires D^M·wmax < 2^E so that the two sums separate. Conclusions: every quasi-stationary law has λ ≤ Lu/Mu; every dominant one has Ll/Ml ≤ λ ≤ Lu/Mu; P_x(T > t) ≤ (vmax/vmin)(Lu/Mu)^t from every living state.

### `torus1014Fw_rate` (`mathlib/GumpMath/SkinTorus1014Fw.lean`)

```lean
theorem torus1014Fw_rate : (∃ μ lam, ((ofTorus 1 0 1 4).killedBy bias ((ofTorus 1 0 1 4).fwKill 3 d111 (1 - 2 * 4)) bias_nonneg bias_le_one).IsDominantQSD μ lam) ∧ (∀ μ lam, ((ofTorus 1 0 1 4).killedBy bias ((ofTorus 1 0 1 4).fwKill 3 d111 (1 - 2 * 4)) bias_nonneg bias_le_one).IsDominantQSD μ lam → (0.9287984539159817 : ℝ) ≤ lam ∧ lam ≤ 0.9287984539170896 ∧ 2.6422407461 < Real.log (((ofTorus 1 0 1 4).killedBy bias ((ofTorus 1 0 1 4).fwKill 3 d111 (1 - 2 * 4)) bias_nonneg bias_le_one).lifetime μ) ∧ Real.log (((ofTorus 1 0 1 4).killedBy bias ((ofTorus 1 0 1 4).fwKill 3 d111 (1 - 2 * 4)) bias_nonneg bias_le_one).lifetime μ) < 2.6422407462) ∧ (∀ μ lam, ((ofTorus 1 0 1 4).killedBy bias ((ofTorus 1 0 1 4).fwKill 3 d111 (1 - 2 * 4)) bias_nonneg bias_le_one).IsQSD μ lam → lam ≤ 0.9287984539170896) ∧ (∀ t x, ((ofTorus 1 0 1 4).killedBy bias ((ofTorus 1 0 1 4).fwKill 3 d111 (1 - 2 * 4)) bias_nonneg bias_le_one).survFrom t x ≤ 151574119278605159028246 * (0.9287984539170896 : ℝ) ^ t)
```

- **Meant to be:** d = 4 on the thin wrapped face (4,096 states): the certified rate of the chain of item 1 (killed when the face is dead or the band is dead).
- **Difference:** `ofTorus 1 0 1 4`, coins of bias 21/50, killed by `fwKill 3 d111 (1 − 2·4)` (3,577 living states): a dominant quasi-stationary law exists; every dominant law has 0.9287984539159817 ≤ λ ≤ 0.9287984539170896 and 2.6422407461 < ln τ < 2.6422407462 (τ = E_μ T, T = first entrance into the killing set); every quasi-stationary law has λ at most the upper end; P_x(T > t) ≤ 151574119278605159028246 · λ_up^t from every living state (the constant is the ratio of the upper vector's extreme entries, astronomically loose; it proves that the killing set is reached with probability 1 and E_x T < ∞). Twelve digits of λ, not nineteen: the second eigenvalue is 0.92697, so the float eigenvector was not refined further. numpy: λ = 0.928798453916, the same as the chain killed at the face alone (measured, both).

### `hull54_fw_lambda_one` (`mathlib/GumpMath/SkinHullFrozen.lean`)

```lean
theorem hull54_fw_lambda_one : (∀ ω, (ofHull 5 4).next Hull54Frozen.x ω = Hull54Frozen.x) ∧ (ofHull 5 4).fwKill (hFace 5) d111 (5 - 2 * 4) Hull54Frozen.x = false ∧ ∀ μ lam, ((ofHull 5 4).killedBy bias ((ofHull 5 4).fwKill (hFace 5) d111 (5 - 2 * 4)) bias_nonneg bias_le_one).IsDominantQSD μ lam → lam = 1
```

- **Meant to be:** If a still life or an oscillator survives even in the firewall chain (cells in layers 1 to 3 that no coin can change), exhibit it.
- **Difference:** Exhibited: in `ofHull 5 4` the six faces of the cube centred at (0, 0, 4), at the hull's vertex (0, 0, 5) (three cells in the face, three in layer 1, inside the band), are sent to themselves by every coin pattern; the state is living for `fwKill` (face alive, band alive); so every dominant quasi-stationary law of the firewall chain has λ = 1. By the kernel on the whole skin; every odd R ≥ 7 is `ofHull4_fw_lambda_one` (SkinCorner.lean), which uses this instance for R = 5.

### `hull75_fw_lambda_one` (`mathlib/GumpMath/SkinHullFrozen.lean`)

```lean
theorem hull75_fw_lambda_one : (∀ ω, (ofHull 7 5).next Hull75Frozen.x ω = Hull75Frozen.x) ∧ (ofHull 7 5).fwKill (hFace 7) d111 (7 - 2 * 5) Hull75Frozen.x = false ∧ ∀ μ lam, ((ofHull 7 5).killedBy bias ((ofHull 7 5).fwKill (hFace 7) d111 (7 - 2 * 5)) bias_nonneg bias_le_one).IsDominantQSD μ lam → lam = 1
```

- **Meant to be:** The same at depth 5.
- **Difference:** In `ofHull 7 5`: a hexagon ring in the hull's adjacent face −x + y + z = 7 crossing layers 0, 1, 2 (the band at d = 5 is layers 2 to 4). Only R = 7, d = 5 is kernel-checked; SAT finds such states at d = 6 (R = 9) and d = 7 (R = 11) as well (not checked in Lean).

## Item 4 of the brief and the vertex cube for every R (2026-12-02, successor; SkinCorner.lean, SkinUnique.lean, SkinUniqueSmall.lean, SkinTorus1014FwUnique.lean)

### `ofHull4_fw_lambda_one` (`mathlib/GumpMath/SkinCorner.lean`)

```lean
theorem ofHull4_fw_lambda_one (R : ℕ) (hR : R % 2 = 1) (h5 : 5 ≤ R) : ∀ μ lam, ((ofHull R 4).killedBy bias ((ofHull R 4).fwKill (hFace R) d111 ((R : ℤ) - 2 * 4)) bias_nonneg bias_le_one).IsDominantQSD μ lam → lam = 1
```

- **Meant to be:** If a still life survives even in the firewall chain, exhibit it (for every hull face, not one).
- **Difference:** For every odd R ≥ 5: in `ofHull R 4` the six faces of the cube centred at (0, 0, R − 1), at the hull's vertex (`vcube_fixed`: every coin pattern fixes it, R ≥ 7 by a proof in the frame of the vertex plus a kernel check on a 7 × 7 × 7 box, `local_check`; R = 5 by `hull54_fw_lambda_one`) is a living state of the firewall chain (`vcube_living`: alive in the face and in layer 1, which is in the band), so every dominant quasi-stationary law has λ = 1. d = 4 only: for d ≥ 5 the cube lies above the band, and other states do the same job (SAT, d = 5, 6, 7; `hull75_fw_lambda_one` in Lean).

### `vcube_fixed` (`mathlib/GumpMath/SkinCorner.lean`)

```lean
theorem vcube_fixed (R : ℕ) (hR : R % 2 = 1) (h7 : 7 ≤ R) (ω : ℕ) : (ofHull R 4).next (vcubeState R) ω = vcubeState R
```

- **Meant to be:** The vertex cube is untouched by every coin pattern.
- **Difference:** `(ofHull R 4).next (vcubeState R) ω = vcubeState R` for every ω and every odd R ≥ 7.

### `OneClass.qsd_unique` (`mathlib/GumpMath/SkinUnique.lean`)

```lean
theorem OneClass.qsd_unique (h : K.OneClass cl dn r) {ν ν' : σ → ℝ} {l l' : ℝ} (hν : K.IsQSD ν l) (hν' : K.IsQSD ν' l') (hl : 0 < l) (hl' : 0 < l') : ν = ν' ∧ l = l'
```

- **Meant to be:** Uniqueness of the quasi-stationary law on the chaotic class (KilledChain.one_class, generalised).
- **Difference:** For any finite killed chain with one irreducible class C, transitions out of C going to 'downstream' states that never return to C, and a rank that drops along every transition outside C: any two quasi-stationary laws with λ > 0 are equal (and have equal λ). States outside C that lead into C ('upstream') are allowed; `qsd_exists_unique` needed every state outside C to die in one step. `OneClass.dominant`: with a state of C that returns to itself in one step, the dominant law has λ > 0, is the only one with λ > 0, and is positive on C.

### `Data.oneClass_of` (`mathlib/GumpMath/SkinUnique.lean`)

```lean
theorem Data.oneClass_of (h : c.tabOK K = true) (cl dn : ℕ → Bool) (r dt df pr nt nf : ℕ → ℕ) (u : {x // q x}) (hu : cl u.1 = true) (hpair : ∀ x < 2 ^ K.A, c.pairOK kl K.A K.M cl dn r x = true) (htree : ∀ x < 2 ^ K.A, c.treeOK kl K.A K.M u.1 cl dt df pr nt nf x = true) : C.OneClass (fun x => cl x.1) (fun x => dn x.1) (fun x => r x.1)
```

- **Meant to be:** The skin-chain certificate for `OneClass`.
- **Difference:** For a skin chain whose living states are given by a test (face chains and `killedBy` chains alike) and whose matrix is P with coins of bias 21/50: the kernel checks `pairOK` (every pair (living x, coin pattern ω) with y = next x ω living satisfies the conditions on the class marks, downstream marks and ranks) and `treeOK` (two spanning trees of C at a root) give `OneClass`. The marks are data; the checks are against `Gump.step` through `tabOK`.

### `torus1011U_unique` (`mathlib/GumpMath/SkinUniqueSmall.lean`)

```lean
theorem torus1011U_unique : ∃ μ lam, ((ofTorus 1 0 1 1).faceChain 3).IsDominantQSD μ lam ∧ 0 < lam ∧ ∀ ν l, ((ofTorus 1 0 1 1).faceChain 3).IsQSD ν l → 0 < l → ν = μ ∧ l = lam
```

- **Meant to be:** Uniqueness for the thin wrapped face, d = 1 (face chain).
- **Difference:** Every quasi-stationary law with λ > 0 is the dominant one; the dominant one has λ > 0. `torus1011U_unique_lambda`: every such law has λ in the interval of `torus1011_rate`.

### `torus1012U_unique` (`mathlib/GumpMath/SkinUniqueSmall.lean`)

```lean
theorem torus1012U_unique : ∃ μ lam, ((ofTorus 1 0 1 2).faceChain 3).IsDominantQSD μ lam ∧ 0 < lam ∧ ∀ ν l, ((ofTorus 1 0 1 2).faceChain 3).IsQSD ν l → 0 < l → ν = μ ∧ l = lam
```

- **Meant to be:** The same, d = 2.
- **Difference:** Same clauses; C has 39 of the 56 living states.

### `torus1013U_unique` (`mathlib/GumpMath/SkinUniqueSmall.lean`)

```lean
theorem torus1013U_unique : ∃ μ lam, ((ofTorus 1 0 1 3).faceChain 3).IsDominantQSD μ lam ∧ 0 < lam ∧ ∀ ν l, ((ofTorus 1 0 1 3).faceChain 3).IsQSD ν l → 0 < l → ν = μ ∧ l = lam
```

- **Meant to be:** The same, d = 3.
- **Difference:** Same clauses; C has 192 of the 448 living states, 232 downstream, 24 outside the class of rank up to 2 (called "upstream" in the notes, though none of them leads into the class; `ref-skin`, minor).

### `hull11U_unique` (`mathlib/GumpMath/SkinUniqueSmall.lean`)

```lean
theorem hull11U_unique : ∃ μ lam, ((ofHull 1 1).faceChain 3).IsDominantQSD μ lam ∧ 0 < lam ∧ ∀ ν l, ((ofHull 1 1).faceChain 3).IsQSD ν l → 0 < l → ν = μ ∧ l = lam
```

- **Meant to be:** The same for the hull face of radius 1, d = 1.
- **Difference:** Same clauses; C has 4 of the 7 living states.

### `torus1014FwU_unique` (`mathlib/GumpMath/SkinTorus1014FwUnique.lean`)

```lean
theorem torus1014FwU_unique : ∃ μ lam, ((ofTorus 1 0 1 4).killedBy bias ((ofTorus 1 0 1 4).fwKill 3 d111 (1 - 2 * 4)) bias_nonneg bias_le_one).IsDominantQSD μ lam ∧ 0 < lam ∧ ∀ ν l, ((ofTorus 1 0 1 4).killedBy bias ((ofTorus 1 0 1 4).fwKill 3 d111 (1 - 2 * 4)) bias_nonneg bias_le_one).IsQSD ν l → 0 < l → ν = μ ∧ l = lam
```

- **Meant to be:** Uniqueness for the firewall chain of item 1 on the thin wrapped face, d = 4.
- **Difference:** The chain killed by `fwKill` (stated with it; the kernel checks use the cheap test, equal by `kl_eq`): every quasi-stationary law with λ > 0 is the dominant one; `torus1014FwU_unique_lambda`: its λ lies in the interval of `torus1014Fw_rate`.

### `Pd_marg` (`mathlib/GumpMath/SkinDice.lean`)

```lean
theorem Pd_marg (x : Fin (2 ^ K.A)) {i : ℕ} (hi : i < K.A) : ∑ y : Fin (2 ^ K.A), (if (y : ℕ).testBit i then K.Pd ρ x y else 0) = K.marg ρ x i
```

- **Meant to be:** The skin at d = 1 and the dice surrogate have equal one-cell marginals (first half).
- **Difference:** For every skin and every bias: the product `Pd` of the skin's one-cell marginals (each real cell alive next independently with its own marginal) has the skin's one-cell marginals. `Pd_rows`: its rows sum to 1. That `Pd` is the dice arm's surrogate is `hull1_dice`, for one face only.

### `hull1_dice` (`mathlib/GumpMath/SkinDice.lean`)

```lean
theorem hull1_dice : ∀ x y : Fin 8, (ofHull 1 1).Pd ρ42 ⟨x.1, by rw [hA11]; exact x.2⟩ ⟨y.1, by rw [hA11]; exact y.2⟩ = (Dice.hull 1).P (21 / 50) (21 / 50) ⟨x.1, by rw [hA1]; exact x.2⟩ ⟨y.1, by rw [hA1]; exact y.2⟩
```

- **Meant to be:** The dice surrogate is the product of the skin's one-cell marginals.
- **Difference:** Only for the hull face of radius 1 at d = 1, bias 21/50 at both depths: `Pd` = `Face.P (hull 1)` entry for entry (kernel). Not proved for any other face.

### `hull1_ne` (`mathlib/GumpMath/SkinDice.lean`)

```lean
theorem hull1_ne : (ofHull 1 1).P ρ42 ⟨7, by rw [hA11]; norm_num⟩ ⟨0, by rw [hA11]; norm_num⟩ = 24389 / 125000 ∧ (Dice.hull 1).P (21 / 50) (21 / 50) ⟨7, by rw [hA1]; norm_num⟩ ⟨0, by rw [hA1]; norm_num⟩ = 594823321 / 15625000000
```

- **Meant to be:** Different joint laws.
- **Difference:** On the same face, from the full face: P(face empty next) = 24389/125000 = (29/50)³ in the skin and 594823321/15625000000 = (29/50)⁶ in the dice surrogate (kernel, exact rationals).

### `deaf_closed` (`mathlib/GumpMath/SkinDeaf.lean`)

```lean
theorem deaf_closed {x : ℕ} (h : K.Deaf x) (ω : ℕ) : K.Deaf (K.next x ω)
```

- **Meant to be:** What the next closed set must be (the brief: 'say what the next closed set must be').
- **Difference:** `Deaf x`: along the all-tails orbit of x every coin pattern gives the all-tails step (the skin's whole future is the same for every coin sequence). Closed under every coin pattern; contains every state that every coin pattern fixes (`deaf_of_fixed`) and every state with a dead band (`Layered.deaf_of_band`); `deafKill F` = face dead or deaf is closed when a dead face stays dead (`deafKill_closed`) and contains `fwKill` (`fw_le_deaf`); the vertex cube (`vcube_deaf`), the predecessor's ring (`ring_deaf`, every odd R ≥ 5, d ≥ 4) and the frozen instances (`hull54_deaf`, `hull75_deaf`) are deaf. Whether λ < 1 for the chain killed at `deafKill` is not proved for any hull skin; `deafKill` is defined with classical decidability (it is not a kernel-checkable test).

### `torus1_dice` (`mathlib/GumpMath/SkinDice.lean`)

```lean
theorem torus1_dice : ∀ x y : Fin 8, (ofTorus 1 0 1 1).Pd ρ42 ⟨x.1, by rw [hAt]; exact x.2⟩ ⟨y.1, by rw [hAt]; exact y.2⟩ = (Dice.torus 1 0 1).P (21 / 50) (21 / 50) ⟨x.1, by rw [hAt1]; exact x.2⟩ ⟨y.1, by rw [hAt1]; exact y.2⟩
```

- **Meant to be:** The same relation on a wrapped face.
- **Difference:** The thinnest wrapped face (1,0),(0,1) at d = 1, bias 21/50: `Pd` = `Face.P (torus 1 0 1)` entry for entry (kernel). Each face cell is its own in-layer neighbour twice there; both definitions count it the same way.

### `torus1_ne` (`mathlib/GumpMath/SkinDice.lean`)

```lean
theorem torus1_ne : (ofTorus 1 0 1 1).P ρ42 ⟨1, by rw [hAt]; norm_num⟩ ⟨0, by rw [hAt]; norm_num⟩ = 2198936629 / 15625000000 ∧ (Dice.torus 1 0 1).P (21 / 50) (21 / 50) ⟨1, by rw [hAt1]; norm_num⟩ ⟨0, by rw [hAt1]; norm_num⟩ = 9125184567461 / 122070312500000
```

- **Meant to be:** Different joint laws there.
- **Difference:** From the state with only cell 0 alive: P(face empty next) = 2198936629/15625000000 ≈ 0.1407 in the skin, 9125184567461/122070312500000 ≈ 0.0748 in the dice surrogate (kernel, exact).

### `sum_heads` (`mathlib/GumpMath/SkinMarg.lean`)

```lean
theorem sum_heads (r : ℚ) : ∀ (M : ℕ) (S : Finset ℕ), S ⊆ range M → ∀ g : ℕ → ℚ, ∑ ω ∈ range (2 ^ M), wM r M ω * g (heads S ω) = ∑ h ∈ range (S.card + 1), Dice.bin S.card r h * g h
```

- **Meant to be:** (lemma) The number of heads among a set of independent coins of one bias is binomial.
- **Difference:** For coins of one bias r on bit masks of M coins and any S ⊆ {0, …, M − 1}: Σ_ω weight(ω) g(heads of ω in S) = Σ_h C(|S|, h) r^h (1 − r)^(|S| − h) g(h), every g.

### `Data.marg_binom` (`mathlib/GumpMath/SkinMarg.lean`)

```lean
theorem Data.marg_binom {K : Skin} (c : Data) (h : c.tabOK K = true) (x : Fin (2 ^ K.A)) {i : ℕ} (hi : i < K.A) (hcell : c.C.getD i false = true) (hnd : (c.N.getD i ([], [])).2.Nodup) : K.marg c.ρ x i = ∑ hh ∈ range ((c.N.getD i ([], [])).2.length + 1), Dice.bin (c.N.getD i ([], [])).2.length ((c.n : ℚ) / c.D) hh * (if rule ((x : ℕ).testBit i) (cnt x (c.N.getD i ([], [])).1 + hh) then 1 else 0)
```

- **Meant to be:** Equal one-cell marginals, in general: a skin cell's one-cell law is the dice surrogate's.
- **Difference:** For every skin with checked tables and coins of one bias r = n/D, and every real cell whose coin neighbours are distinct coins (m of them): the probability that it is alive next is Σ_h C(m, h) r^h (1 − r)^(m − h) [B45/S345 at k + h], k its live real neighbours: the law of a cell with m private coins. The dice arm's cell law is the same sum: `aliveProb_eq`, `Data.marg_dice`. The tables must be supplied (`tabOK`) for each skin.

### `aliveProb_eq` (`mathlib/GumpMath/DiceCert.lean`)

```lean
theorem aliveProb_eq (n1 d1 n2 d2 m1 m2 k : ℕ) (s : Bool) (h1 : 0 < d1) (hn1 : n1 ≤ d1) (h2 : 0 < d2) (hn2 : n2 ≤ d2) : aliveProb ((n1 : ℚ) / d1) ((n2 : ℚ) / d2) m1 m2 k s = (aliveNum n1 d1 n2 d2 m1 m2 k s : ℚ) / ((d1 : ℚ) ^ m1 * (d2 : ℚ) ^ m2)
```

- **Meant to be:** (lemma) The dice surrogate's cell law with both depths at one bias is binomial in all its coins.
- **Difference:** Dice.aliveProb r r m₁ m₂ k s = Σ_h C(m₁ + m₂, h) r^h (1 − r)^(m₁ + m₂ − h) [B45/S345 at k + h], every m₁, m₂, k, s (Pascal's rule, induction on m₂).

### `Data.marg_dice` (`mathlib/GumpMath/SkinMarg.lean`)

```lean
theorem Data.marg_dice {K : Skin} (c : Data) (h : c.tabOK K = true) (x : Fin (2 ^ K.A)) {i : ℕ} (hi : i < K.A) (hcell : c.C.getD i false = true) (hnd : (c.N.getD i ([], [])).2.Nodup) (m1 m2 : ℕ) (hm : (c.N.getD i ([], [])).2.length = m1 + m2) : K.marg c.ρ x i = Dice.aliveProb ((c.n : ℚ) / c.D) ((c.n : ℚ) / c.D) m1 m2 (cnt x (c.N.getD i ([], [])).1) ((x : ℕ).testBit i)
```

- **Meant to be:** Equal one-cell marginals: the skin at d = 1 and the dice surrogate (brief item 4), in general.
- **Difference:** For every skin with checked tables and coins of one bias r = n/D and every real cell whose coin neighbours are distinct coins, split in any way as m₁ + m₂: the probability that it is alive next equals the dice surrogate's `aliveProb r r m₁ m₂ k s`. Stated for any depth d, not only d = 1 (the cell's live real neighbours k may then include cells of other real layers). That the joint laws differ is `hull1_ne`, `torus1_ne` (two faces); 'the dice surrogate of the dice arm' is `Face.P` with that cell law, whose identification with the skin's face (cell lists, k and m₁, m₂ per cell) is proved by the kernel only for the hull of radius 1 and the thinnest torus (`hull1_dice`, `torus1_dice`).

### `pd_eq_faceP` (`mathlib/GumpMath/SkinDiceAll.lean`)

```lean
theorem pd_eq_faceP {K : Skin} (c : Data) (h : c.tabOK K = true) (F : Dice.Face) (hA : K.A = F.A) (hc : dcheck c K.A F = true) (x y : Fin (2 ^ K.A)) : K.Pd c.ρ x y = F.P ((c.n : ℚ) / c.D) ((c.n : ℚ) / c.D) ⟨x, hA ▸ x.2⟩ ⟨y, hA ▸ y.2⟩
```

- **Meant to be:** The dice surrogate is the product of the skin's one-cell marginals (general form).
- **Difference:** For a skin with checked tables (coins of one bias r) and a dice face with as many cells, if for every cell the skin's real neighbours are a permutation of the face's in-layer neighbours and its coin neighbours are distinct and as many as the face's m₁ + m₂ (`dcheck`, a Boolean test): `Pd` = `Face.P` at ρ₁ = ρ₂ = r, entry for entry. One bias for both depths: the dice arm's certified runs use ρ₁ = 11/25, ρ₂ = 21/50, which this does not cover.

### `hull3_pd_dice` (`mathlib/GumpMath/SkinDiceAll.lean`)

```lean
theorem hull3_pd_dice (x y : Fin (2 ^ (ofHull 3 1).A)) : (ofHull 3 1).Pd ρ42 x y = (Dice.hull 3).P (21 / 50) (21 / 50) ⟨x, hull3D.hA ▸ x.2⟩ ⟨y, hull3D.hA ▸ y.2⟩
```

- **Meant to be:** The same on the dice arm's 9-cell hull triangle.
- **Difference:** `ofHull 3 1` against `Dice.hull 3` at 21/50 (cells equal as lists, `hull3D.cells`; `dcheck` by the kernel). `torus113_pd_dice`, `torus103_pd_dice`: the tori (1,1),(0,3) and (1,0),(0,3).

### `sum_heads2` (`mathlib/GumpMath/SkinMarg2.lean`)

```lean
theorem sum_heads2 (ρ : ℕ → ℚ) (r1 r2 : ℚ) : ∀ (M : ℕ) (S1 S2 : Finset ℕ), S1 ⊆ range M → S2 ⊆ range M → Disjoint S1 S2 → (∀ j ∈ S1, ρ j = r1) → (∀ j ∈ S2, ρ j = r2) → ∀ g : ℕ → ℕ → ℚ, ∑ ω ∈ range (2 ^ M), wR ρ M ω * g (heads S1 ω) (heads S2 ω) = ∑ a ∈ range (S1.card + 1), Dice.bin S1.card r1 a * ∑ b ∈ range (S2.card + 1), Dice.bin S2.card r2 b * g a b
```

- **Meant to be:** (lemma) Heads among two disjoint sets of coins of two biases are independent binomials.
- **Difference:** Σ_ω weight_ρ(ω) g(heads in S₁, heads in S₂) = Σ_a C(|S₁|, a) r₁^a (1 − r₁)^(|S₁| − a) Σ_b C(|S₂|, b) r₂^b (1 − r₂)^(|S₂| − b) g(a, b), for ρ = r₁ on S₁ and r₂ on S₂ (any values elsewhere).

### `Data.marg_two` (`mathlib/GumpMath/SkinMarg2.lean`)

```lean
theorem Data.marg_two {K : Skin} (c : Data) (h : c.tabOK K = true) (ρ : ℕ → ℚ) (r1 r2 : ℚ) (B : ℕ) (hρ1 : ∀ j < B, ρ j = r1) (hρ2 : ∀ j, B ≤ j → ρ j = r2) (x : Fin (2 ^ K.A)) {i : ℕ} (hi : i < K.A) (hcell : c.C.getD i false = true) (hnd : (c.N.getD i ([], [])).2.Nodup) : K.marg ρ x i = Dice.aliveProb r1 r2 ((c.N.getD i ([], [])).2.filter (fun j => decide (j < B))).length ((c.N.getD i ([], [])).2.filter (fun j => decide (B ≤ j))).length (cnt x (c.N.getD i ([], [])).1) ((x : ℕ).testBit i)
```

- **Meant to be:** The skin's one-cell law with two coin densities is the dice surrogate's cell law.
- **Difference:** Coins below index B of bias r₁, the others of bias r₂: a real cell with distinct coin neighbours has the one-cell law `aliveProb r₁ r₂ m₁ m₂ k s`, m₁ and m₂ its coin neighbours below and from B. For a one-layer skin the coin list is the layer one down then the layer two down, so B separates the depths.

### `hull3_pd_dice2` (`mathlib/GumpMath/SkinMarg2.lean`)

```lean
theorem hull3_pd_dice2 (x y : Fin (2 ^ (ofHull 3 1).A)) : (ofHull 3 1).Pd (ρB 9 Dice.ρ1 Dice.ρ2) x y = (Dice.hull 3).P Dice.ρ1 Dice.ρ2 ⟨x, hull3D.hA ▸ x.2⟩ ⟨y, hull3D.hA ▸ y.2⟩
```

- **Meant to be:** The dice arm's certified surrogate is the product of gump's skin's one-cell marginals.
- **Difference:** `(ofHull 3 1).Pd (ρB 9 ρ₁ ρ₂)` = `(Dice.hull 3).P ρ₁ ρ₂` entry for entry at the dice arm's own densities ρ₁ = 11/25, ρ₂ = 21/50 (kernel test `dcheck2`, through `pd_eq_faceP2`). So the chain whose lifetime `hull3_tau` certifies (ln τ ∈ (2.4837157463, 2.4837157464)) is the product chain of the skin with coins of those densities; the skin's own kernel is a different matrix (`hull1_ne`, `torus1_ne` show the difference on 3-cell faces; not computed on 9 cells). `torus113_pd_dice2`, `torus103_pd_dice2`: the two 9-cell tori.

### `hull5_pd_dice2` (`mathlib/GumpMath/SkinMarg2More.lean`)

```lean
theorem hull5_pd_dice2 (x y : Fin (2 ^ (ofHull 5 1).A)) : (ofHull 5 1).Pd (ρB 18 Dice.ρ1 Dice.ρ2) x y = (Dice.hull 5).P Dice.ρ1 Dice.ρ2 ⟨x, hull5D.hA ▸ x.2⟩ ⟨y, hull5D.hA ▸ y.2⟩
```

- **Meant to be:** The same on larger faces.
- **Difference:** `ofHull 5 1` (18 cells) against `Dice.hull 5`, `ofHull 7 1` (30 cells) against `Dice.hull 7` (`hull7_pd_dice2`), and `ofTorus 2 0 2 1` (12 cells) against `Dice.torus 2 0 2` (`torus202_pd_dice2`), at ρ₁ = 11/25, ρ₂ = 21/50; kernel checks of the tables only (no sum over states or coin patterns is evaluated).

### `deaf_iff_upTo` (`mathlib/GumpMath/SkinDeafB.lean`)

```lean
theorem deaf_iff_upTo {x : ℕ} (hx : x < 2 ^ K.A) : K.Deaf x ↔ deafUpTo K (2 ^ K.A + 1) x = true
```

- **Meant to be:** The next closed set has a checkable test.
- **Difference:** For a state x < 2^A: `Deaf x` iff the first 2^A + 1 steps of its all-tails orbit are coin-proof for every coin pattern below 2^M (pigeonhole on the orbit; `next_mod`: the next state reads only the coin bits below M). `deafKillB_eq`: the Boolean test "face dead or deafUpTo" equals `deafKill` on the states. The bound 2^A + 1 is what the proof needs, not what a certificate should evaluate (a certificate would supply the orbit's period).

## The catalogue's "for every N" laws: the tape, the gun's line, the rake train's signals (tape files)

### `tape_run` (`Gump/Tape.lean`)

```lean
theorem tape_run (w : Int → Letter) (n : Nat) : run (tape w) (2 * n) = tape (fun u => w (u + n))
```

- **Meant to be:** `research/signals/README.md` §10, the tape: every pattern made of B units and C units moves towards −v at one unit per 2 generations; every infinite sequence over {B, C} is an exact solution moving at one unit per 2 generations (reviewed in `research/audit/REVIEW-signals-2.md` row 5; part A of `REVIEW-signals-9.md` §3 for wire B, the same letters `7`, `b`).
- **Difference:** Same, on the whole lattice, for every word w : ℤ → {B, C} (finite, one-sided and two-sided words alike). Stated at even generations; nothing is said about the odd ones (the source needs nothing there either).

### `tape_local_run` (`Gump/Tape.lean`)

```lean
theorem tape_local_run (w : Int → Letter) (a b : Int) : ∀ (n : Nat) (c : Config), (∀ q, a - 2 * n ≤ unitOf q → unitOf q ≤ b + 2 * n → c q = tape w q) → ∀ p, a ≤ unitOf p → unitOf p ≤ b → run c (2 * n) p = tape (fun u => w (u + n)) p
```

- **Meant to be:** The form the gluing arguments use (`REVIEW-signals-9.md` §3, W(k) 'by A both continue for ever'): what lies on a stretch of tape determines the stretch 2n generations later.
- **Difference:** Stronger than the source states: any configuration that is the tape of w on the units a − 2n .. b + 2n is, 2n generations later, the tape of the shifted word on a .. b, whatever lies outside.

### `line_orbit` (`Gump/Line.lean`)

```lean
theorem line_orbit (N : Nat) (hN : 2 ≤ N) (s p : Nat) (hp : 0 < p) : run (lineC N) (s + p) = run (lineC N) s ↔ 2 * N ≤ s ∧ p % 4 = 0
```

- **Meant to be:** §21: the line (capA + N units of bare wire C + the gun) has period exactly 4 from generation 2N on for every N ≥ 2; `verify_line.py` (D): and not from generation 2N − 1 (measured there for N = 2, 3, 12, 13, 30).
- **Difference:** Stronger: for every N ≥ 2 the state at s returns after p > 0 generations iff s ≥ 2N and 4 ∣ p, so the preperiod is exactly 2N for every N (the source proves period 4 from 2N by induction and measures the 2N − 1 clause). Object in the coordinates of `objects/line-C.json`; base runs S(4,1), N = 2, 3 by the kernel.

### `line_period_four` (`Gump/Line.lean`)

```lean
theorem line_period_four (N : Nat) (hN : 2 ≤ N) : run (lineC N) (2 * N + 4) = run (lineC N) (2 * N) ∧ (∀ k, 0 < k → k < 4 → run (lineC N) (2 * N + k) ≠ run (lineC N) (2 * N)) ∧ run (lineC N) (2 * N - 1 + 4) ≠ run (lineC N) (2 * N - 1)
```

- **Meant to be:** §21 in the form of `Gump.Signals.lineC_2_period_four`, `lineC_3_period_four`, `lineC_12_period_four`, `lineC_13_period_four` (N = 2, 3, 12, 13).
- **Difference:** Same as `line_orbit`, specialised: period 4 from 2N, no smaller, not from 2N − 1.

### `S_succ` (`Gump/Line.lean`)

```lean
theorem S_succ {N : Nat} {m : Int} (h : S N m) : S (N + 1) (m + 1) ∧ ∀ t, X (N + 1) t = glue m (L N t) (shiftC 1 (X N t))
```

- **Meant to be:** `research/signals/prove_line.py`'s induction S(N, m) → S(N+1, m+1): Y(t) = L_N(t) on units ≤ m and τX_N(t) on units > m is X_{N+1}.
- **Difference:** Same argument; the witness of 'not period 2' is carried at a unit > m and that of 'not from 2N − 1' at a unit ≤ m + 1, which the source does not need.

### `train_step` (`Gump/TapeSignals.lean`)

```lean
theorem train_step (t : Nat) : step (train t) = train (t + 1)
```

- **Meant to be:** §30, `echo6.check_train`: the plain rake train (rake5 on even units, rakef on odd at generation 0) is an orbit and moves one unit towards −v every 2 generations.
- **Difference:** Same, on the whole lattice (the train infinite along the wire); `train_shift` is the motion.

### `signal_run` (`Gump/TapeSignals.lean`)

```lean
theorem signal_run (K : Kind) (u : Int) (hu : u % 2 = K.par % 2) (n : Nat) : run (xorC (train 1) (lcfg (sig K u))) (2 * n) = xorC (train (1 + 2 * n)) (lcfg (sig K (u + K.dir * n)))
```

- **Meant to be:** §30 and `prove_echo.py` (E, U, H, K0), `REVIEW-signals-6.md` §2 and `research/audit/signals6/sig6.py` (K3, N1, N2, N3, N4): each of the nine signals rides the infinite train for ever, rigidly, one unit per 2 generations.
- **Difference:** Same, for every lowest unit of the kind's parity and every n: run (train 1 ⊕ sig K u) (2n) = train (1 + 2n) ⊕ sig K (u + dir·n). That these are all the train's signals is not claimed (nor by the source).

### `glue_run` (`Gump/TapeBase.lean`)

```lean
theorem glue_run (m : Int) (X Z : Nat → Config) (hX : ∀ t p, unitOf p ≤ m → step (X t) p = X (t + 1) p) (hZ : ∀ t p, m + 1 ≤ unitOf p → step (Z t) p = Z (t + 1) p) (hXZ : ∀ t p, m ≤ unitOf p → unitOf p ≤ m + 1 → X t p = Z t p) : ∀ t, run (glue m (X 0) (Z 0)) t = glue m (X t) (Z t)
```

- **Meant to be:** The gluing step of §11, §21, push 8 and `REVIEW-signals-9.md` §3: two orbits that agree on the units m, m + 1, one obeying the rule on units ≤ m and the other on units > m, glue to an orbit.
- **Difference:** Same, with a fixed seam; the moving seam is `glue_run_moving` (its own row).

### `orbit_classify` (`Gump/TapeBase.lean`)

```lean
theorem orbit_classify (c : Config) (μ : Nat) (hμ : 1 ≤ μ) (h4 : run c (μ + 4) = run c μ) (h2 : run c (μ + 2) ≠ run c μ) (ht : run c (μ + 3) ≠ run c (μ - 1)) : ∀ s p, 0 < p → (run c (s + p) = run c s ↔ μ ≤ s ∧ p % 4 = 0)
```

- **Meant to be:** (the meaning of 'period exactly 4 from generation μ, and not from μ − 1')
- **Difference:** A general lemma: the three facts X(μ+4) = X(μ), X(μ+2) ≠ X(μ), X(μ+3) ≠ X(μ−1) give: X(s+p) = X(s) iff s ≥ μ and 4 ∣ p.

### `clock_every_length` (`Gump/Clock.lean`)

```lean
theorem clock_every_length (N : Nat) (hN : 1 ≤ N) : ∃ c : Config, run c (4 * N + 2) = c ∧ (∀ k, 0 < k → k < 4 * N + 2 → run c k ≠ c) ∧ ∀ q, c q = true → -4 ≤ unitOf q ∧ unitOf q ≤ N + 3 ∧ -32 ≤ q.y ∧ q.y < 32 ∧ -64 ≤ q.x + q.z ∧ q.x + q.z < 64
```

- **Meant to be:** §11: a clock of period exactly 4N + 2 exists for every N ≥ 1 (`prove_clock.py`; REVIEW-signals-2 row 1).
- **Difference:** **Less than the claim**: an existential that does not name the clock (referee ref-tape D1: the lit clocks of 1 and 2 units side by side satisfy it for N = 7). The theorem that names the object is `clockOf_period`. Kept unchanged.

### `clock_cycle` (`Gump/Clock.lean`)

```lean
theorem clock_cycle (j : Nat) : run (clockY j) (4 * (6 + j) + 2) = clockY j ∧ (∀ k, 0 < k → k < 4 * (6 + j) + 2 → run (clockY j) k ≠ clockY j) ∧ ∀ q, clockY j q = true → -4 ≤ unitOf q ∧ unitOf q ≤ (6 + j : Nat) + 3 ∧ -32 ≤ q.y ∧ q.y < 32 ∧ -64 ≤ q.x + q.z ∧ q.x + q.z < 64
```

- **Meant to be:** §11's surgery: the base cycle (here the clock of 6 units, period 26) cut at unit m with j units inserted is an orbit of period exactly p + 4j.
- **Difference:** Same; the chart arithmetic (A), (B) is proved for every j, i, t by omega (the source enumerated j ≤ 40); base N0 = 6 instead of 8 or 12.

### `lit_clock_small` (`Gump/Clock.lean`)

```lean
theorem lit_clock_small (N : Nat) (h1 : 1 ≤ N) (h5 : N ≤ 5) : run (run (lcfg (litList N)) (N - 2)) (4 * N + 2) = run (lcfg (litList N)) (N - 2) ∧ ∀ k, 0 < k → k < 4 * N + 2 → run (run (lcfg (litList N)) (N - 2)) k ≠ run (lcfg (litList N)) (N - 2)
```

- **Meant to be:** §11, `verify_clock.py`: the lit clock (one added cell) has period 4N + 2; REVIEW-signals-2: it enters its cycle after max(N − 2, 0) generations.
- **Difference:** N = 1 .. 5 only: from generation max(N − 2, 0) an oscillator of exact period 4N + 2 (that it is not periodic earlier is not claimed).

### `unzip_law_sharp` (`Gump/UnzipProof.lean`)

```lean
theorem unzip_law_sharp : UnzipLawSharp
```

- **Meant to be:** push 8 §5 and `prove_unzip8.py`: the count read leaves exactly k pulses two units apart for every k; REVIEW-signals-8 §3: final from generation 2k + 6, not at 2k + 4.
- **Difference:** Same, on the whole lattice with the infinite store wire, the stretch's first unit at 0. `UnzipLawSharp` is a definition in `Gump/Unzip.lean`: ∀ k ≥ 1, (∀ n ≥ k + 3, run (countRead k) (2n) = tape (pulses k (2 − n))) ∧ run (countRead k) (2(k + 2)) ≠ tape (pulses k (2 − (k + 2))). Proved by an induction on time (the front `f 9`), not by the source's seam argument.

### `unzip_law` (`Gump/UnzipProof.lean`)

```lean
theorem unzip_law : UnzipLaw
```

- **Meant to be:** push 8 §5 as the push states it: from generation 4k + 8 on.
- **Difference:** Same (`UnzipLaw` in `Gump/Unzip.lean`: ∀ k ≥ 1, ∀ n ≥ 2k + 4, run (countRead k) (2n) = tape (pulses k (2 − n))); a corollary of `unzip_law_sharp`.

### `stretch_stands` (`Gump/Unzip.lean`)

```lean
theorem stretch_stands (k : Nat) (hk : 1 ≤ k) : ∀ n : Nat, run (store k) (2 * n) = store k
```

- **Meant to be:** push 8 §6: the memory cell holding k stands (period 2); here its infinite-wire form, wire B with d^k f.
- **Difference:** For the infinite wire, every k ≥ 1; the finite cell with its two caps is not covered.

### `glue_run_moving` (`Gump/Unzip.lean`)

```lean
theorem glue_run_moving (m : Nat → Int) (A Z : Nat → Config) (hm : ∀ t, m (t + 1) ≤ m t + 1 ∧ m t ≤ m (t + 1) + 1) (hA : ∀ t p, unitOf p ≤ m t → step (A t) p = A (t + 1) p) (hZ : ∀ t p, m t < unitOf p → step (Z t) p = Z (t + 1) p) (hAZ : ∀ t p, m t - 1 ≤ unitOf p → unitOf p ≤ m t + 1 → A t p = Z t p) : ∀ t, run (glue (m 0) (A 0) (Z 0)) t = glue (m t) (A t) (Z t)
```

- **Meant to be:** push 8's and the call law's gluing step: a seam that moves at most one unit per generation, with agreement on three units.
- **Difference:** Same; proved, not used by the unzip proof here.

### `call_law_b` (`Gump/CallProof.lean`)

```lean
theorem call_law_b (k : Nat) (hk : 1 ≤ k) (n : Nat) (hn : k + 17 ≤ n) : V k (2 * n) = tape (pulses k (cross + 3 - ((n : Int) - 14)))
```

- **Meant to be:** `research/audit/REVIEW-signals-9.md` §3 (b) and P1 of its proof (`proof9.py` parts D, E): for every k ≥ 1, at every even t ≥ 2k + 34, V_k(t) (the store wire alone, e1 = (1,2,0) of the crossing unit made live at generation 29) is plain wire B carrying exactly k units b at units c + 3 − (t − 28)/2 + 2j, j < k.
- **Difference:** Same, on the whole lattice with the infinite store wire, c = 35 as in call9.json; the second conjunct of `Gump.Call.CallLaw`. Proved by the time induction of the unzip law (front `f b 9`), not by the review's seam path. Part (a) of the call law (X_k = V_k ⊔ Lf) is not proved.

### `clockOf_period` (`Gump/Clock.lean`)

```lean
theorem clockOf_period (N : Nat) (hN : 1 ≤ N) : run (clockOf N) (4 * N + 2) = clockOf N ∧ (∀ k, 0 < k → k < 4 * N + 2 → run (clockOf N) k ≠ clockOf N) ∧ ∀ q, clockOf N q = true → -4 ≤ unitOf q ∧ unitOf q ≤ N + 3 ∧ -32 ≤ q.y ∧ q.y < 32 ∧ -64 ≤ q.x + q.z ∧ q.x + q.z < 64
```

- **Meant to be:** §11: a clock of period exactly 4N + 2 for every N ≥ 1, as a named object.
- **Difference:** `clockOf N` is the lit clock (capL + N units + capR + one cell) at generation max(N − 2, 0) for N ≤ 5, and the surgery's cycle `clockY (N − 6)` for N ≥ 6: exact period 4N + 2, support in units −4 .. N + 3. That `clockY j` is a state of the lit clock of 6 + j units is not proved (measured by the referee for j ≤ 6).

### `line_rest` (`Gump/CallLine.lean`)

```lean
theorem line_rest : LineRest
```

- **Meant to be:** `REVIEW-signals-9.md` §3 and `proof9.py` part B: the free call line (with the CALL) is at rest from generation 42.
- **Difference:** Same: `Lf (2n) = lcfg line` for n ≥ 21 (`LineRest`), by the kernel on the 128 × 128 × 16 box of `Gump/CallBox.lean`, whose stepper `Gump.Call.Box.bstep_spec` is proved equal to `Gump.step`.

### `call_law_a` (`Gump/CallUnionLocal.lean`)

```lean
theorem call_law_a (k : Nat) (hk : 1 ≤ k) : ∀ t, run (callStart k) t = fun p => V k t p || Lf t p
```

- **Meant to be:** `REVIEW-signals-9.md` §3 (a): X_k(t) = V_k(t) ⊔ Lf(t) at every generation, for every k ≥ 1.
- **Difference:** Same (disjointness in `V_Lf_disjoint`): supports by `confinement`/`hull`, the union law off the 44-cell interaction set by `step_or`, and at it by kernel checks at every generation (store, start, `VW` words, all 256 tape words for t ≥ 44).

### `call_law` (`Gump/CallUnionLocal.lean`)

```lean
theorem call_law : CallLaw
```

- **Meant to be:** `REVIEW-signals-9.md` §3, the whole call law: (a) and (b) for every k ≥ 1.
- **Difference:** Same: `CallLaw` (Gump/Call.lean) proved. The review's "what is left" (ii)–(iv) (the finite cell, other seed places, "at no earlier generation") are not covered.

### `X0_lit` (`Gump/Clock.lean`)

```lean
theorem X0_lit : run (lcfg (litList 6)) 41 = lcfg X0
```

- **Meant to be:** (referee ref-tape's observation) the surgery's base X0 is a state of the catalogue's lit clock.
- **Difference:** Same: the lit clock of six units at generation 41 is X0, so `clockY 0` is its state at generation 53 (`clockY_zero_lit`). For j ≥ 1 that `clockY j` is a state of the lit clock of 6 + j units is not proved.

### `lit_word` (`Gump/ClockLit.lean`)

```lean
theorem lit_word (N : Nat) (h6 : 6 ≤ N) : ∀ m, m ≤ mmax N → run (lcfg (litList N)) (2 * m) = ucfg (FL N m)
```

- **Meant to be:** (PI's brief, third task) the lit clock's transient as a word family for every N: from one cell the rake f runs from unit N/2 towards capR, shedding units of wire B (pulses p<) behind it.
- **Difference:** Same, for every N ≥ 6: at generation 2m (m ≤ mmax N = ⌈N/2⌉ − 1) the lit clock is `FL N m`: f at N/2 + m, wire B at N/2 − m + 2i (i < m), wire C elsewhere, caps untouched. Checked on the oracle for N = 6 .. 30 by `tape_lit.py`; proved by local double steps (tape windows, three zone families, `zonesLit_ok`) for N ≥ 16 and by whole-clock kernel steps (`smallOK_ok`) for 6 ≤ N ≤ 15.

### `lit_enters` (`Gump/ClockLit.lean`)

```lean
theorem lit_enters (N : Nat) (h6 : 6 ≤ N) : run (lcfg (litList N)) (2 * mmax N) = run (clockOf N) (2 * (N - 6) + 3)
```

- **Meant to be:** §11 and the owner's journal (2026-11-15, 10:30): one cell lights the clock of N units into the cycle `clockOf N`; matched at generation N − 2 with `clockY (N − 6)`.
- **Difference:** For even N: at generation N − 2 exactly (2 · mmax N = N − 2), the state of `clockOf N` at generation 2(N − 6) + 3, i.e. `Y_{N−6}` at surgery time 2(N − 6) + 8 (`FL_entry`). For odd N this theorem matches at N − 1 (2 · mmax N = N − 1); the match at N − 2 is `lit_odd_entry` (ClockLitOdd), and the whole claim with "at no earlier generation" is `lit_enters_at`.

### `lit_clock` (`Gump/ClockLit.lean`)

```lean
theorem lit_clock (N : Nat) (hN : 1 ≤ N) (g : Nat) (hg : litEntry N ≤ g) : (∃ s, run (lcfg (litList N)) g = run (clockOf N) s) ∧ run (run (lcfg (litList N)) g) (4 * N + 2) = run (lcfg (litList N)) g ∧ ∀ k, 0 < k → k < 4 * N + 2 → run (run (lcfg (litList N)) g) k ≠ run (lcfg (litList N)) g
```

- **Meant to be:** §11, `verify_clock.py`: the clock lit by one cell is an oscillator of period exactly 4N + 2, for every N ≥ 1.
- **Difference:** Same, for every N ≥ 1: from generation `litEntry N` (max(N − 2, 0) for N ≤ 5; N − 2 for even, N − 1 for odd N ≥ 6) every state of the lit clock is a state of the cycle of `clockOf N` and has exact period 4N + 2. With `lit_enters` this makes the journal's 4N + 2 clock a theorem from a single cell.

### `beam_period` (`Gump/LineBeam.lean`)

```lean
theorem beam_period (N : Nat) (hN : 1 ≤ N) : run (beam N) 4 = beam N ∧ ∀ k, 0 < k → k < 4 → run (beam N) k ≠ beam N
```

- **Meant to be:** §21, `prove_beam.py`: the beam (the mirror-image gun, N units of rake train, the SAT absorber of C = 31; `objects/beam-5f.json`) has period exactly 4 for every N ≥ 1.
- **Difference:** Same, for every N ≥ 1 (period 4, and no smaller period). The object is given unit by unit (`beamU`, `Gump/LineBeamData.lean` from `tape_beam.py`, which checks that it reassembles to the catalogue's Object(N) for N = 1 .. 30). Proved by the source's induction N → N + 2 (`S_step`, the gluing by `glue_run`) from kernel bases S 8, S 9, and N = 1 .. 9 directly. Not covered: the cell count 33 + 5N, the hull, the stream's one-cell pulses (the hole).

### `reader_run` (`Gump/ClockReader.lean`)

```lean
theorem reader_run (w : Int → Letter) : ∀ n : Nat, run (readerC w) (2 * n) = readerC (fun u => w (u + n))
```

- **Meant to be:** §15, `prove_reader.py`: capL of the clock eats every word of the B/C tape and remembers nothing: at every even generation, for every word, the state is capL and the tape moved on, cell for cell.
- **Difference:** Same, for every word w (any function from units to {B, C}; its letters on the units ≥ 0 are on the tape): `readerC w` (capL on the units < 0, `tape w` on the units ≥ 0) is at generation 2n `readerC` of w moved n units. One double step (`reader_step`) is tape windows on the units ≥ 2 and one kernel check per word on the units 0 .. 3 (`readerOK_ok`, the source's 16 closed states). The source's `--U 4` variant and other caps in the census (`readers.py`) are not covered.

### `reader9_run` (`Gump/CallReader.lean`)

```lean
theorem reader9_run (w : Int → Letter) (n : Nat) : run (readerCall w) (2 * n) = readerCall (fun u => w (u + n))
```

- **Meant to be:** `REVIEW-signals-9.md` §3, what is left (ii): whether the third push's reader theorem covers the call line's left cap (`call9.json` `capL`; that the cap takes a train of any length is measured to k = 40).
- **Difference:** Covered, by a new theorem: call9's capL (18 cells, not the clock's capL) eats every word too: capL9 on the units < 4 and any word on the units ≥ 4 is at generation 2n capL9 and the word moved n units (`readerCall`). Proved by `reader_run_gen` (`ClockReader`'s proof written for any cap passing 16 zone checks), `cap9OK_ok`. This is the cap at the end of a bare store wire: the finite cell of the call law (the cap during the call, with the call line across the cell) is not covered.

### `lit_enters_exact` (`Gump/ClockLitFirst.lean`)

```lean
theorem lit_enters_exact (N : Nat) (h6 : 6 ≤ N) (he : N % 2 = 0) : (∃ s, run (lcfg (litList N)) (N - 2) = run (clockOf N) s) ∧ ∀ g, g < N - 2 → ∀ k, run (lcfg (litList N)) g ≠ run (clockOf N) k
```

- **Meant to be:** (PI's brief, third task) the lit clock enters the cycle of `clockOf N` at generation N − 2, "at no earlier generation" if true.
- **Difference:** For even N ≥ 6: on the cycle at generation N − 2 and at no earlier generation (`lit_first_even`: no state before N − 2 is any state of the cycle; the witness is the left end at generation N − 3, one kernel-checked cell per base time).

### `lit_first` (`Gump/ClockLitFirst.lean`)

```lean
theorem lit_first (N : Nat) (h6 : 6 ≤ N) (g : Nat) (hg : g < N - 2) (k : Nat) : run (lcfg (litList N)) g ≠ run (clockOf N) k
```

- **Meant to be:** (PI's brief, third task) "at no earlier generation": the lit clock of N units is on no state of the cycle of `clockOf N` before generation N − 2.
- **Difference:** Same, for every N ≥ 6: even N by the left end at N − 3 (`lit_first_even`), odd N by the right end at N − 3 (`lit_first_odd`: C, f, C, capR is the right end of no base state; the left end would not do, it is that of the base at times 4, 8, 12, 16 in Lean's `Xb` convention, i.e. generations 11, 15, 19, 23 counted from X0, `Xb_nat`; ref-tape third review). With `lit_enters_at` the entry is exactly N − 2 for every N ≥ 6.

### `lit_enters_at` (`Gump/ClockLitOdd.lean`)

```lean
theorem lit_enters_at (N : Nat) (h6 : 6 ≤ N) : (∃ s, run (lcfg (litList N)) (N - 2) = run (clockOf N) s) ∧ ∀ g, g < N - 2 → ∀ k, run (lcfg (litList N)) g ≠ run (clockOf N) k
```

- **Meant to be:** (PI's brief, third task) one cell lights the clock of N units into the cycle `clockOf N`, matched at generation N − 2 with `clockY (N − 6)`, at no earlier generation; the owner's journal (2026-11-15, 10:30) on the 4N + 2 clock as a theorem from a single cell.
- **Difference:** Same, for every N ≥ 6: the state at N − 2 is a state of the cycle (even N: `clockY (N − 6)` at generation 2(N − 6) + 3, `lit_enters`; odd N: at 2(N − 6) + 2, `lit_odd_entry`, three local one-generation kernel checks against base times 7, 9, 11), and no earlier state is (`lit_first`). `lit_clock_exact`: from N − 2 on, exact period 4N + 2. N ≤ 5: `lit_clock_small` (from max(N − 2, 0); minimality there not claimed).

### `divider_period` (`Gump/LineDivider.lean`)

```lean
theorem divider_period (N : Nat) (hN : 8 ≤ N) : run (divC N) (2 * N - 3 + 8) = run (divC N) (2 * N - 3) ∧ (∀ k, 0 < k → k < 8 → run (divC N) (2 * N - 3 + k) ≠ run (divC N) (2 * N - 3)) ∧ run (divC N) (2 * N - 4 + 8) ≠ run (divC N) (2 * N - 4)
```

- **Meant to be:** §21b, `prove_divider.py`: the divider (line-C(N) and the oscillator `osc` of `objects/divider-C8.json`) has period exactly 8 from generation 2N − 3 for every N ≥ 8.
- **Difference:** Same, for every N ≥ 8: the state at 2N − 3 returns after 8 generations and after no fewer, and the state at 2N − 4 does not return after 8 (so it is on no cycle: the preperiod is exactly 2N − 3). Proved by the source's (and `Line.lean`'s) induction N → N + 1 with the oscillator in the right chart (`S_succ`), from the kernel base S 14 3 (`baseCheck_ok`, 37 generations) and N = 8 .. 13 directly (`directOK_ok`). capA, the wire unit and the gun are asserted equal to line-C's by `tape_divider.py`, which also checks the periods on the oracle for N = 8 .. 16. N = 3 .. 7 (direct runs in the catalogue) are not covered.

### `run_or_far` (`Gump/TapeSuper.lean`)

```lean
theorem run_or_far (c₁ c₂ : Config) (n : Nat) (h : ∀ p q, c₁ p = true → c₂ q = true → ¬ Near (4 * n) p q) : run (fun p => c₁ p || c₂ p) n = fun p => run c₁ n p || run c₂ n p
```

- **Meant to be:** (PI's brief, fourth task) superposition: two configurations whose supports are farther apart than the light cone reaches in n generations evolve independently for n generations.
- **Difference:** Same, on the whole lattice, from `light_cone` alone: if no live cell of c₁ is within max-norm distance 4n of a live cell of c₂, the run of their union for n generations is the union of their runs.

### `superpose_units` (`Gump/TapeSuper.lean`)

```lean
theorem superpose_units (X Y Z : Config) (a b m : Int) (n : Nat) (hY : ∀ q, a ≤ unitOf q → Y q = X q) (hZ : ∀ q, unitOf q ≤ b → Z q = X q) (hm1 : a + n ≤ m + 1) (hm2 : m + n ≤ b) : run (glue m Y Z) n = glue m (run Y n) (run Z n)
```

- **Meant to be:** (the same, along a wire and on a background) two modifications of a background X, one on the units < a and one on the units > b, run independently while their light cones do not meet.
- **Difference:** Same: if Y = X on the units ≥ a and Z = X on the units ≤ b, then for any seam a + n − 1 ≤ m ≤ b − n, n generations of Y-on-the-units-≤-m glued to Z-beyond are the runs of Y and Z glued at m. Any background, not only an orbit.

### `pair_run` (`Gump/TapeMeet.lean`)

```lean
theorem pair_run (A B : Kind) (hA : A.dir = 1) (hB : B.dir = -1) (a b : Int) (ha : a % 2 = A.par % 2) (hb : b % 2 = B.par % 2) (hab : a + A.top + 3 ≤ b) : ∀ n : Nat, run (pair A B a (b + 2 * n)) (2 * n) = shiftC n (pair A B a b)
```

- **Meant to be:** §31: each ordered pair of kinds moving in opposite directions has exactly one meeting (up to translation and time), because two generations lower the distance by 2.
- **Difference:** Same, for every pair of an up-signal and a down-signal of the nine (dir +1, −1): `pair A B a (b + 2n)` (train(1) with A at a and B at b + 2n) is after 2n generations `pair A B a b` moved n units, whenever b − a ≥ top(A) + 3. Proved by `superpose_units` for each double step (`pair_step`).

### `meet_U_K0` (`Gump/TapeMeet.lean`)

```lean
theorem meet_U_K0 (a : Int) (ha : a % 2 = 1) (n t : Nat) (ht : 4 ≤ t) : run (pair .U .K0 a (a + 3 + 2 * n)) (2 * n + t) = train (1 + 2 * n + t)
```

- **Meant to be:** §31 table: U meets K0: both vanish (the plain train, exactly, 20 generations after the start at offset 19).
- **Difference:** Same, from every distance 3 + 2n (n ≥ 0; offset 19 is n = 8): from generation 2n + 4 on the configuration is exactly train(1 + t). Base: one kernel run at distance 3 (`checkUK0_ok`).

### `meet_UH` (`Gump/TapeMeetFronts.lean`)

```lean
theorem meet_UH (n t : Nat) (ht : 12 ≤ t) : run (pair .U .H 1 (5 + 2 * n)) (2 * n + t + 4) = front (4 + n) (run (pair .U .H 1 (5 + 2 * n)) (2 * n + t)) ∧ ∀ q, 4 + n - 2 ≤ unitOf q → unitOf q ≤ 4 + n + 3 → run (pair .U .H 1 (5 + 2 * n)) (2 * n + t) q = wireB (t) q
```

- **Meant to be:** §31 table: U meets H: the stream turns into wire B between two edges, the lower running down with the stream, the upper running up and turning every rake into wire B.
- **Difference:** Same, exactly and for ever, from every distance 4 + 2n: from generation 2n + 12 on, four generations move the configuration two units down at and below unit 4 + n and two units up above it (`front`), and the units 2 + n .. 7 + n hold wire B (`wireB`); the states at 2n + 12 .. 2n + 16 are the kernel's (`stateUH`). The law: `rigid_front` (the chart argument as a theorem); the base chain by `chainUH_ok`, `factsUH_ok`.

### `meet_EH` (`Gump/TapeMeetFronts.lean`)

```lean
theorem meet_EH (n t : Nat) (ht : 22 ≤ t) : run (pair .E .H 0 (5 + 2 * n)) (2 * n + t + 4) = front (1 + n) (run (pair .E .H 0 (5 + 2 * n)) (2 * n + t)) ∧ ∀ q, 1 + n - 2 ≤ unitOf q → unitOf q ≤ 1 + n + 3 → run (pair .E .H 0 (5 + 2 * n)) (2 * n + t) q = wireB (t) q
```

- **Meant to be:** §31 table: E meets H: the stream turns into wire B between two edges ("U meets H: the same: wire B between the same two edges").
- **Difference:** Same law, from every distance 5 + 2n, from generation 2n + 22 (seam 1 + n, wire B on units n − 1 .. n + 4). **Correction to the table**: the edges are not the same as U–H's. The lower edges agree, but E–H's upper edge carries for ever a three-unit inclusion (two altered units around one unit of plain train) just below its four topmost units of wire B, moving up with the edge (pictures printed by `tape_meet.py`). The section's note that E–H's edge is "wider" at generation 56 is this inclusion.

### `meet_EK` (`Gump/TapeMeetFronts.lean`)

```lean
theorem meet_EK (n t : Nat) (ht : 12 ≤ t) : run (pair .E .K0 0 (4 + 2 * n)) (2 * n + t + 4) = front (1 + n) (run (pair .E .K0 0 (4 + 2 * n)) (2 * n + t)) ∧ ∀ q, 1 + n - 2 ≤ unitOf q → unitOf q ≤ 1 + n + 3 → run (pair .E .K0 0 (4 + 2 * n)) (2 * n + t) q = shiftC n (medC medEK (t)) q
```

- **Meant to be:** §31 table: E meets K0: E becomes a puncher; K0 is gone; an edge runs up behind which every rake has lost its hole cell (the train xor H at every odd unit).
- **Difference:** Same, from every distance 4 + 2n, from generation 2n + 12: the front law at the seam 1 + n, with the medium on the units n − 1 .. n + 4 the holed train (`medEK`: train(1) with H at every odd unit, its unit at each phase; `tape_meet.py` checks it is that orbit, period 4, two-unit periodic). The lower edge of the holed region is the lowest H, which runs down with the stream.
