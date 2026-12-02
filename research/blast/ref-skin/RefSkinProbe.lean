/-
ref-skin: probes of the Skin statements (d353469): degenerate instances, the law that `exists_dominant` gives when
λ = 1, and the junk value of `Real.log ∘ lifetime` there.

  cd research/blast/lean/mathlib && lake env lean /home/user/gump-for-agents/research/blast/ref-skin/RefSkinProbe.lean
-/
import GumpMath.SkinGeom

open Gump Gump.Skin Gump.Chain

/-! ### 1. Even radius: the "hull face" has no cell; every hull statement is about an empty skin -/

example : hFace 4 = 0 := by decide +kernel
example : (ofHull 4 3).A = 0 := by decide +kernel
example : (ofHull 6 2).A = 0 := by decide +kernel
/-- No living state of the face chain at even R: `ofHull_face_closed` etc. hold vacuously there. -/
example (x : (ofHull 4 3).Living (hFace 4)) : False := by
  have e : (2 : ℕ) ^ hFace 4 = 1 := by decide +kernel
  obtain ⟨⟨v, hv⟩, h⟩ := x
  exact h (by rw [e, Nat.mod_one])

/-! ### 2. H = 0 or D = 0: the wrapped skin is empty -/

example : (ofTorus 0 3 2 2).A = 0 := by decide +kernel
example : (ofTorus 2 1 0 2).A = 0 := by decide +kernel

/-! ### 3. The face chain of `ofHull R d` (odd R ≥ 5, d ≥ 4) has a quasi-stationary law with λ = 1 sitting on
the ring alone: a point mass on debris. -/

section Ring
variable (R d : ℕ) (hR : R % 2 = 1) (h5 : 5 ≤ R)

theorem ring_row (h4 : 4 ≤ d) (y : (ofHull R d).Living (hFace R)) (hy : y ≠ ringLiving R d hR h5) :
    ((ofHull R d).faceChain (hFace R)).Q (ringLiving R d hR h5) y = 0 := by
  set C := (ofHull R d).faceChain (hFace R)
  set u := ringLiving R d hR h5
  have huu : C.Q u u = 1 := by
    show (((ofHull R d).P bias (ringState R d) (ringState R d) : ℚ) : ℝ) = 1
    rw [(ofHull_ring_fixed R d hR h5 h4).2 bias]; norm_num
  have hs := C.sub u
  have hsplit := Finset.add_sum_erase Finset.univ (fun y => C.Q u y) (Finset.mem_univ u)
  have hz : ∑ y ∈ Finset.univ.erase u, C.Q u y = 0 := by
    have hnn : 0 ≤ ∑ y ∈ Finset.univ.erase u, C.Q u y := Finset.sum_nonneg fun y _ => C.nonneg u y
    simp only [huu] at hsplit; linarith
  exact (Finset.sum_eq_zero_iff_of_nonneg fun y _ => C.nonneg u y).mp hz y
    (Finset.mem_erase.mpr ⟨hy, Finset.mem_univ y⟩)

open Classical in
/-- The point mass on the ring state. -/
noncomputable def ringMass : (ofHull R d).Living (hFace R) → ℝ :=
  fun x => if x = ringLiving R d hR h5 then 1 else 0

theorem ringMass_qsd (h4 : 4 ≤ d) : ((ofHull R d).faceChain (hFace R)).IsQSD (ringMass R d hR h5) 1 := by
  classical
  set u := ringLiving R d hR h5
  have huu : ((ofHull R d).faceChain (hFace R)).Q u u = 1 := by
    show (((ofHull R d).P bias (ringState R d) (ringState R d) : ℚ) : ℝ) = 1
    rw [(ofHull_ring_fixed R d hR h5 h4).2 bias]; norm_num
  refine ⟨fun x => by unfold ringMass; split <;> norm_num, ?_, fun y => ?_⟩
  · simp [ringMass]
  · have e : ∑ x, ringMass R d hR h5 x * ((ofHull R d).faceChain (hFace R)).Q x y =
        ((ofHull R d).faceChain (hFace R)).Q u y := by
      rw [Finset.sum_eq_single u]
      · simp [ringMass, u]
      · intro b _ hb; simp [ringMass, u, hb]
      · intro h; exact absurd (Finset.mem_univ u) h
    rw [e]
    by_cases hy : y = u
    · subst hy; rw [huu]; simp [ringMass, u]
    · rw [ring_row R d hR h5 h4 y hy]; simp [ringMass, u, hy]

/-- Its "lifetime" (Σ_t P_μ(T > t), a `tsum` of the constant 1) is 0 in Lean, so `Real.log` of it is 0. -/
theorem ringMass_log_lifetime (h4 : 4 ≤ d) :
    Real.log (((ofHull R d).faceChain (hFace R)).lifetime (ringMass R d hR h5)) = 0 := by
  have hq := ringMass_qsd R d hR h5 h4
  have hl : ((ofHull R d).faceChain (hFace R)).lifetime (ringMass R d hR h5) = 0 := by
    unfold KilledChain.lifetime
    simp only [hq.survival_eq, one_pow]
    apply tsum_eq_zero_of_not_summable
    intro h
    have := h.tendsto_atTop_zero
    exact one_ne_zero (tendsto_nhds_unique tendsto_const_nhds this)
  rw [hl, Real.log_zero]

end Ring

/-- `ofHull_lambda_one` is not vacuous: a dominant law exists, and its λ is 1. -/
example : ∃ μ, ((ofHull 5 4).faceChain (hFace 5)).IsDominantQSD μ 1 := by
  have : Nonempty ((ofHull 5 4).Living (hFace 5)) := ⟨ringLiving 5 4 rfl le_rfl⟩
  obtain ⟨μ, lam, h⟩ := KilledChain.exists_qsd ((ofHull 5 4).faceChain (hFace 5))
  have := ofHull_lambda_one 5 4 rfl le_rfl (by norm_num) h
  subst this
  exact ⟨μ, h⟩

#print axioms ringMass_qsd
#print axioms ringMass_log_lifetime
