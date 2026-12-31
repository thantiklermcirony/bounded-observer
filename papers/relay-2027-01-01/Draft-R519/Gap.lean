import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.LinearAlgebra.SesquilinearForm.Basic
import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.LinearAlgebra.Prod
import Mathlib.Tactic.Group

namespace Inside519.Gap

open scoped InnerProductSpace
open Module

variable {V W : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [NormedAddCommGroup W] [NormedSpace ℝ W]

/-- A uniform residual bound on the unit vectors of a candidate subspace
extends homogeneously, including the zero vector. -/
theorem homogeneous (A : V →ₗ[ℝ] W) (C : Submodule ℝ V) (ε : ℝ)
    (test : ∀ u ∈ C, ‖u‖ = 1 → ‖A u‖ ≤ ε) (x : V) (hx : x ∈ C) :
    ‖A x‖ ≤ ε * ‖x‖ := by
  by_cases zero : x = 0
  · simp [zero]
  have pos : 0 < ‖x‖ := norm_pos_iff.mpr zero
  have h := test _ (C.smul_mem ‖x‖⁻¹ hx) (norm_smul_inv_norm (𝕜 := ℝ) zero)
  rw [map_smul, norm_smul, Real.norm_eq_abs, abs_of_pos (inv_pos.mpr pos)] at h
  rw [mul_comm]
  exact (inv_mul_le_iff₀ pos).mp h

/-- The gap controls the entire orthogonal error, even in an infinite
ambient space. Only annihilation on F and the gap on its complement enter. -/
theorem orthogonalLeak (A : V →ₗ[ℝ] W) (F : Submodule ℝ V)
    [F.HasOrthogonalProjection] (k : F ≤ LinearMap.ker A)
    (g : ℝ) (hg : 0 < g) (gap : ∀ v ∈ Fᗮ, g * ‖v‖ ≤ ‖A v‖) (x : V) :
    ‖Fᗮ.starProjection x‖ ≤ ‖A x‖ / g := by
  have van : A (F.starProjection x) = 0 := k (F.starProjection_apply_mem x)
  have h := gap _ (F.sub_starProjection_mem_orthogonal x)
  rw [map_sub, van, sub_zero] at h
  rw [F.starProjection_orthogonal_val, le_div_iff₀ hg, mul_comm]
  exact h

theorem leakage (A : V →ₗ[ℝ] W) (F C : Submodule ℝ V)
    [F.HasOrthogonalProjection] (k : F ≤ LinearMap.ker A)
    (g ε : ℝ) (hg : 0 < g) (gap : ∀ v ∈ Fᗮ, g * ‖v‖ ≤ ‖A v‖)
    (test : ∀ u ∈ C, ‖u‖ = 1 → ‖A u‖ ≤ ε) (x : V) (hx : x ∈ C) :
    ‖Fᗮ.starProjection x‖ ≤ ε / g * ‖x‖ := by
  rw [div_mul_eq_mul_div]
  exact (orthogonalLeak A F k g hg gap x).trans
    (div_le_div_of_nonneg_right (homogeneous A C ε test x hx) hg.le)

/-- At zero residual the kernel and equal finite rank already give
uniqueness, even without any quantitative gap. -/
theorem unique (A : V →ₗ[ℝ] W) (F C : Submodule ℝ V) [FiniteDimensional ℝ F]
    (k : F = LinearMap.ker A) (rank : finrank ℝ C = finrank ℝ F)
    (test : ∀ u ∈ C, ‖u‖ = 1 → ‖A u‖ ≤ 0) : C = F := by
  apply Submodule.eq_of_le_of_finrank_eq _ rank
  intro x hx
  have h := homogeneous A C 0 test x hx
  rw [zero_mul] at h
  rw [k, LinearMap.mem_ker]
  exact norm_eq_zero.mp (le_antisymm h (norm_nonneg _))

/-- Below unit leakage, the projection from the candidate onto the
protected space is injective, hence surjective in equal finite rank. -/
theorem lift (F C : Submodule ℝ V) [FiniteDimensional ℝ F] [FiniteDimensional ℝ C]
    (rank : finrank ℝ C = finrank ℝ F) (δ : ℝ) (small : δ < 1)
    (leak : ∀ x ∈ C, ‖Fᗮ.starProjection x‖ ≤ δ * ‖x‖) (y : V) (hy : y ∈ F) :
    ∃ x ∈ C, F.starProjection x = y := by
  let P : C →ₗ[ℝ] F := F.orthogonalProjectionOnto.toLinearMap.comp C.subtype
  have inj : Function.Injective P := by
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro x hx
    have van : F.starProjection x = 0 := congrArg Subtype.val hx
    have h := leak x x.property
    rw [F.starProjection_orthogonal_val, van, sub_zero] at h
    apply Subtype.ext
    change (x : V) = 0
    by_contra nz
    have t := mul_lt_mul_of_pos_right small (norm_pos_iff.mpr nz)
    rw [one_mul] at t
    exact (not_lt_of_ge h) t
  have onto := (LinearMap.injective_iff_surjective_of_finrank_eq_finrank rank).mp inj
  obtain ⟨x, hx⟩ := onto ⟨y, hy⟩
  exact ⟨x, x.property, congrArg Subtype.val hx⟩

/-- Equal rank gives the same leakage bound in the opposite direction,
with no loss of constant. -/
theorem reverseLeak (F C : Submodule ℝ V) [FiniteDimensional ℝ F] [FiniteDimensional ℝ C]
    (rank : finrank ℝ C = finrank ℝ F) (δ : ℝ)
    (leak : ∀ x ∈ C, ‖Fᗮ.starProjection x‖ ≤ δ * ‖x‖) (y : V) (hy : y ∈ F) :
    ‖Cᗮ.starProjection y‖ ≤ δ * ‖y‖ := by
  by_cases small : δ < 1
  · obtain ⟨x, hx, proj⟩ := lift F C rank δ small leak y hy
    by_cases z : x = 0
    · rw [← proj, z]
      simp
    have prod : ‖y‖^2 ≤ ‖x‖ * ‖C.starProjection y‖ := by
      have h := F.starProjection_inner_eq_zero x y hy
      rw [proj, inner_sub_left, real_inner_self_eq_norm_sq, sub_eq_zero] at h
      rw [← h, ← C.starProjection_eq_self_iff.mpr hx, C.inner_starProjection_left_eq_right,
        C.starProjection_eq_self_iff.mpr hx]
      exact real_inner_le_norm _ _
    have psq := pow_le_pow_left₀ (sq_nonneg _) prod 2
    rw [mul_pow] at psq
    have px := F.norm_sq_eq_add_norm_sq_starProjection x
    rw [proj] at px
    have py := C.norm_sq_eq_add_norm_sq_starProjection y
    have cross : ‖Cᗮ.starProjection y‖ * ‖x‖ ≤ ‖Fᗮ.starProjection x‖ * ‖y‖ := by
      apply (sq_le_sq₀ (mul_nonneg (norm_nonneg _) (norm_nonneg _))
        (mul_nonneg (norm_nonneg _) (norm_nonneg _))).mp
      rw [mul_pow, mul_pow]
      have hx' := congrArg (fun a => a * ‖y‖^2) px
      have hy' := congrArg (fun a => a * ‖x‖^2) py
      linarith only [psq, hx', hy']
    apply le_of_mul_le_mul_right _ (norm_pos_iff.mpr z)
    rw [mul_right_comm δ]
    exact cross.trans (mul_le_mul_of_nonneg_right (leak x hx) (norm_nonneg _))
  · exact (Cᗮ.norm_starProjection_apply_le y).trans
      (le_mul_of_one_le_left (norm_nonneg _) (le_of_not_gt small))

/-- Passing to orthogonal complements reverses the direction of the
bound. This part does not require finite rank. -/
theorem dualLeak (F C : Submodule ℝ V) [F.HasOrthogonalProjection]
    [C.HasOrthogonalProjection] (δ : ℝ) (hδ : 0 ≤ δ)
    (rev : ∀ y ∈ F, ‖Cᗮ.starProjection y‖ ≤ δ * ‖y‖) (v : V) (hv : v ∈ Cᗮ) :
    ‖F.starProjection v‖ ≤ δ * ‖v‖ := by
  have h0 := F.starProjection_inner_eq_zero v _ (F.starProjection_apply_mem v)
  rw [inner_sub_left, real_inner_self_eq_norm_mul_norm, sub_eq_zero] at h0
  have h1 := (C.mem_orthogonal v).mp hv _ (C.starProjection_apply_mem (F.starProjection v))
  have h2 : ‖F.starProjection v‖ * ‖F.starProjection v‖ ≤
      ‖Cᗮ.starProjection (F.starProjection v)‖ * ‖v‖ := by
    rw [← h0, real_inner_comm, C.starProjection_orthogonal_val]
    have s := real_inner_le_norm (F.starProjection v - C.starProjection (F.starProjection v)) v
    rwa [inner_sub_left, h1, sub_zero] at s
  have h3 := h2.trans (mul_le_mul_of_nonneg_right
    (rev _ (F.starProjection_apply_mem v)) (norm_nonneg v))
  by_cases z : F.starProjection v = 0
  · rw [z, norm_zero]
    exact mul_nonneg hδ (norm_nonneg _)
  apply le_of_mul_le_mul_right _ (norm_pos_iff.mpr z)
  rwa [mul_right_comm δ] at h3

/-- The two complementary error terms are orthogonal. Equal finite rank
therefore upgrades directional leakage to the same operator norm bound. -/
theorem projectionBound (F C : Submodule ℝ V) [FiniteDimensional ℝ F]
    [FiniteDimensional ℝ C] (rank : finrank ℝ C = finrank ℝ F)
    (δ : ℝ) (hδ : 0 ≤ δ) (leak : ∀ x ∈ C, ‖Fᗮ.starProjection x‖ ≤ δ * ‖x‖) :
    ‖C.starProjection - F.starProjection‖ ≤ δ := by
  have dual := dualLeak F C δ hδ (reverseLeak F C rank δ leak)
  apply ContinuousLinearMap.opNorm_le_bound _ hδ
  intro v
  let a := Fᗮ.starProjection (C.starProjection v)
  let b := F.starProjection (Cᗮ.starProjection v)
  have ha : ‖a‖ ≤ δ * ‖C.starProjection v‖ := leak _ (C.starProjection_apply_mem v)
  have hb : ‖b‖ ≤ δ * ‖Cᗮ.starProjection v‖ := dual _ (Cᗮ.starProjection_apply_mem v)
  have h0 : ⟪a, b⟫_ℝ = 0 := by
    rw [real_inner_comm]
    exact (F.mem_orthogonal a).mp (Fᗮ.starProjection_apply_mem _) _ (F.starProjection_apply_mem _)
  have diff : (C.starProjection - F.starProjection) v = a-b := by
    change C.starProjection v - F.starProjection v = _
    unfold a b
    rw [F.starProjection_orthogonal_val,
      C.starProjection_orthogonal_val, map_sub]
    abel
  apply (sq_le_sq₀ (norm_nonneg _) (mul_nonneg hδ (norm_nonneg _))).mp
  rw [diff, norm_sub_sq_real, h0, mul_zero, sub_zero, mul_pow,
    C.norm_sq_eq_add_norm_sq_starProjection v, mul_add, ← mul_pow, ← mul_pow]
  exact add_le_add (pow_le_pow_left₀ (norm_nonneg _) ha 2)
    (pow_le_pow_left₀ (norm_nonneg _) hb 2)

/-- The observable residual and the gap certify the entire projection. -/
theorem certify (A : V →ₗ[ℝ] W) (F C : Submodule ℝ V) [FiniteDimensional ℝ F]
    [FiniteDimensional ℝ C] (k : F ≤ LinearMap.ker A)
    (rank : finrank ℝ C = finrank ℝ F) (g ε : ℝ) (hg : 0 < g) (he : 0 ≤ ε)
    (gap : ∀ v ∈ Fᗮ, g * ‖v‖ ≤ ‖A v‖)
    (test : ∀ u ∈ C, ‖u‖ = 1 → ‖A u‖ ≤ ε) :
    ‖C.starProjection - F.starProjection‖ ≤ ε/g := by
  exact projectionBound F C rank _ (div_nonneg he hg.le)
    (leakage A F C k g ε hg gap test)

/-- Two competing equal-rank candidates cannot disagree by more than
the sum of their certified errors. -/
theorem twoCandidates (A : V →ₗ[ℝ] W) (F C D : Submodule ℝ V)
    [FiniteDimensional ℝ F] [FiniteDimensional ℝ C] [FiniteDimensional ℝ D]
    (k : F ≤ LinearMap.ker A) (rc : finrank ℝ C = finrank ℝ F)
    (rd : finrank ℝ D = finrank ℝ F) (g ε η : ℝ)
    (hg : 0 < g) (he : 0 ≤ ε) (hn : 0 ≤ η)
    (gap : ∀ v ∈ Fᗮ, g * ‖v‖ ≤ ‖A v‖)
    (tc : ∀ u ∈ C, ‖u‖ = 1 → ‖A u‖ ≤ ε)
    (td : ∀ u ∈ D, ‖u‖ = 1 → ‖A u‖ ≤ η) :
    ‖C.starProjection - D.starProjection‖ ≤ (ε+η)/g := by
  have hc := certify A F C k rc g ε hg he gap tc
  have hd := certify A F D k rd g η hg hn gap td
  rw [norm_sub_rev] at hd
  rw [← sub_add_sub_cancel C.starProjection F.starProjection D.starProjection, add_div]
  exact (norm_add_le _ _).trans (add_le_add hc hd)

end Inside519.Gap

#print axioms Inside519.Gap.homogeneous
#print axioms Inside519.Gap.orthogonalLeak
#print axioms Inside519.Gap.leakage
#print axioms Inside519.Gap.unique
#print axioms Inside519.Gap.lift
#print axioms Inside519.Gap.reverseLeak
#print axioms Inside519.Gap.dualLeak
#print axioms Inside519.Gap.projectionBound
#print axioms Inside519.Gap.certify
#print axioms Inside519.Gap.twoCandidates
