import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Module

/-!
Two fixed forecasts in an observation space after whitening. Free additive
nuisance shifts lie in a common real linear subspace S. The error bound is
deterministic in this norm. The statements assume no distribution of noise.
-/

namespace Forest

open scoped RealInnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable (S : Submodule ℝ E) [S.HasOrthogonalProjection]

/-- The part of the difference that survives removal of the nuisance. -/
noncomputable def residual (a b : E) : E := Sᗮ.starProjection (a - b)

/-- Squared error after fitting all allowed additive shifts of a. -/
noncomputable def profile (a y : E) : ℝ := ‖residual S y a‖ ^ 2

/-- A reading y can come from a with a free shift in S and bounded error. -/
def admits (a y : E) (ε : ℝ) : Prop := ∃ u ∈ S, ‖y - (a + u)‖ ≤ ε

theorem residual_orthogonal (a b : E) : residual S a b ∈ Sᗮ :=
  Sᗮ.starProjection_apply_mem (a - b)

theorem zero_iff (a b : E) : residual S a b = 0 ↔ a - b ∈ S := by
  rw [residual, Submodule.starProjection_orthogonal_val,
      sub_eq_zero, eq_comm, Submodule.starProjection_eq_self_iff]

theorem shift_invariance (a b : E) {u v : E} (hu : u ∈ S) (hv : v ∈ S) :
    residual S (a + u) (b + v) = residual S a b := by
  have h : Sᗮ.starProjection (u - v) = 0 := (zero_iff S u v).mpr (S.sub_mem hu hv)
  unfold residual
  rw [add_sub_add_comm, map_add, h, add_zero]

theorem least_error (a y : E) {u : E} (hu : u ∈ S) :
    ‖residual S y a‖ ≤ ‖y - (a + u)‖ := by
  have h := shift_invariance S y a (S.zero_mem) hu
  rw [add_zero] at h
  rw [← h]
  exact Sᗮ.norm_starProjection_apply_le _

theorem attains_minimum (a y : E) :
    y - (a + S.starProjection (y - a)) = residual S y a := by
  rw [residual, Submodule.starProjection_orthogonal_val, sub_add_eq_sub_sub]

theorem admits_iff (a y : E) (ε : ℝ) :
    admits S a y ε ↔ ‖residual S y a‖ ≤ ε := by
  constructor
  · rintro ⟨u, hu, h⟩
    exact (least_error S a y hu).trans h
  · intro h
    exact ⟨_, S.starProjection_apply_mem (y - a), by rw [attains_minimum]; exact h⟩

omit [S.HasOrthogonalProjection] in
/-- Orthogonal linear readouts are insensitive to all nuisance shifts. -/
theorem contrast_shift {w u : E} (hw : w ∈ Sᗮ) (hu : u ∈ S) (y : E) :
    ⟪w, y + u⟫ = ⟪w, y⟫ := by
  rw [inner_add_right, Submodule.inner_left_of_mem_orthogonal hu hw, add_zero]

theorem contrast_residual {w : E} (hw : w ∈ Sᗮ) (a b : E) :
    ⟪w, residual S a b⟫ = ⟪w, a - b⟫ := by
  rw [residual, Submodule.starProjection_orthogonal_val, inner_sub_right,
      Submodule.inner_left_of_mem_orthogonal (S.starProjection_apply_mem _) hw, sub_zero]

theorem unit_contrast_bound {w : E} (hw : w ∈ Sᗮ) (hn : ‖w‖ ≤ 1) (a b : E) :
    |⟪w, a - b⟫| ≤ ‖residual S a b‖ := by
  rw [← contrast_residual S hw]
  exact (abs_real_inner_le_norm _ _).trans (mul_le_of_le_one_left (norm_nonneg _) hn)

/-- The bound is sharp, even if no distinction survives. -/
theorem optimal_contrast (a b : E) :
    ∃ w ∈ Sᗮ, ‖w‖ ≤ 1 ∧ ⟪w, a - b⟫ = ‖residual S a b‖ := by
  by_cases h : residual S a b = 0
  · exact ⟨0, Sᗮ.zero_mem, by simp, by simp [h]⟩
  have hn := norm_ne_zero_iff.mpr h
  refine ⟨‖residual S a b‖⁻¹ • residual S a b,
    Sᗮ.smul_mem _ (residual_orthogonal S a b), ?_, ?_⟩
  · rw [norm_smul_of_nonneg (inv_nonneg.mpr (norm_nonneg _)), inv_mul_cancel₀ hn]
  · rw [real_inner_smul_left, ← contrast_residual S (residual_orthogonal S a b),
        real_inner_self_eq_norm_sq, sq, ← mul_assoc, inv_mul_cancel₀ hn, one_mul]

/-- The score difference is a single affine readout of y. -/
theorem profile_gap (a b y : E) :
    profile S b y - profile S a y =
      ‖residual S a b‖ ^ 2 + 2 * ⟪residual S a b, y - a⟫ := by
  have h : residual S y b = residual S a b + residual S y a := by
    unfold residual
    rw [← map_add, show a - b + (y - a) = y - b by abel]
  rw [profile, profile, h, norm_add_sq_real, contrast_residual S (residual_orthogonal S a b)]
  ring

/-- Below half the surviving separation, every admitted observation
selects its own forecast by the smaller profiled squared error. -/
theorem correct_choice (a b y : E) {ε : ℝ} (hy : admits S a y ε)
    (h : 2 * ε < ‖residual S a b‖) : profile S a y < profile S b y := by
  have he := (admits_iff S a y ε).mp hy
  have hd : 0 < ‖residual S a b‖ := by linarith [norm_nonneg (residual S y a)]
  have hc := (abs_le.mp (abs_real_inner_le_norm (residual S a b) (residual S y a))).1
  rw [contrast_residual S (residual_orthogonal S a b)] at hc
  have ht : 2 * ‖residual S y a‖ < ‖residual S a b‖ := by linarith
  linarith only [profile_gap S a b y, hc, mul_lt_mul_of_pos_left ht hd]

theorem reverse_residual (a b : E) : residual S b a = -residual S a b := by
  unfold residual
  rw [← map_neg, neg_sub]

/-- A sharp limit on any decision rule. At equality the midpoint is
consistent with both forecasts, even with exact nuisance removal. -/
theorem overlap_iff (a b : E) (ε : ℝ) :
    (∃ y, admits S a y ε ∧ admits S b y ε) ↔ ‖residual S a b‖ ≤ 2 * ε := by
  constructor
  · rintro ⟨y, ha, hb⟩
    by_contra! h
    have h' : 2 * ε < ‖residual S b a‖ := by
      rw [reverse_residual, norm_neg]
      exact h
    exact (correct_choice S a b y ha h).not_ge (correct_choice S b a y hb h').le
  · intro h
    refine ⟨(1/2 : ℝ) • (a + b), ?_, ?_⟩
    · rw [admits_iff, residual, show (1/2 : ℝ) • (a+b) - a = (1/2 : ℝ) • (b-a) by module,
          map_smul, norm_smul_of_nonneg (by norm_num : (0 : ℝ) ≤ 1/2)]
      change (1/2 : ℝ) * ‖residual S b a‖ ≤ ε
      rw [reverse_residual, norm_neg]
      linarith
    · rw [admits_iff, residual, show (1/2 : ℝ) • (a+b) - b = (1/2 : ℝ) • (a-b) by module,
          map_smul, norm_smul_of_nonneg (by norm_num : (0 : ℝ) ≤ 1/2)]
      change (1/2 : ℝ) * ‖residual S a b‖ ≤ ε
      linarith

/-- Every observation gives tied scores exactly when the difference
can be absorbed by the nuisance. -/
theorem tied_iff (a b : E) : (∀ y, profile S b y = profile S a y) ↔ a - b ∈ S := by
  constructor
  · intro h
    have h₀ := profile_gap S a b a
    rw [h, sub_self, sub_self, inner_zero_right, mul_zero, add_zero] at h₀
    exact (zero_iff S a b).mp (norm_eq_zero.mp (sq_eq_zero_iff.mp h₀.symm))
  · intro h y
    apply sub_eq_zero.mp
    rw [profile_gap, (zero_iff S a b).mpr h]
    simp

/-- Extra free nuisance directions can only lower the recoverable gap. -/
theorem more_nuisance (T : Submodule ℝ E) [T.HasOrthogonalProjection]
    (hst : S ≤ T) (a b : E) : ‖residual T a b‖ ≤ ‖residual S a b‖ := by
  have h := least_error T b a (hst (S.starProjection_apply_mem (a - b)))
  rwa [attains_minimum S] at h

/-- How much the comparison changes under an unmodelled error.
Only the part of the error outside S enters the bound. -/
theorem score_stability (a b y e : E) :
    |(profile S b (y + e) - profile S a (y + e)) - (profile S b y - profile S a y)| ≤
      2 * ‖residual S a b‖ * ‖Sᗮ.starProjection e‖ := by
  have h : ⟪residual S a b, Sᗮ.starProjection e⟫ = ⟪residual S a b, e⟫ := by
    rw [← Sᗮ.inner_starProjection_left_eq_right,
        Submodule.starProjection_eq_self_iff.mpr (residual_orthogonal S a b)]
  rw [profile_gap, profile_gap, show y + e - a = (y - a) + e by abel, inner_add_right]
  ring_nf
  have hc := abs_real_inner_le_norm (residual S a b) (Sᗮ.starProjection e)
  rw [h] at hc
  rw [abs_mul, abs_of_nonneg (by norm_num : (0:ℝ) ≤ 2)]
  linarith

end Forest

#print axioms Forest.residual_orthogonal
#print axioms Forest.zero_iff
#print axioms Forest.shift_invariance
#print axioms Forest.least_error
#print axioms Forest.attains_minimum
#print axioms Forest.admits_iff
#print axioms Forest.contrast_shift
#print axioms Forest.contrast_residual
#print axioms Forest.unit_contrast_bound
#print axioms Forest.optimal_contrast
#print axioms Forest.profile_gap
#print axioms Forest.correct_choice
#print axioms Forest.reverse_residual
#print axioms Forest.overlap_iff
#print axioms Forest.tied_iff
#print axioms Forest.more_nuisance
#print axioms Forest.score_stability
