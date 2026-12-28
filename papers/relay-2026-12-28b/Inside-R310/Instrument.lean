import Mathlib.Analysis.InnerProductSpace.Projection.Basic
import Mathlib.Tactic.Linarith

open scoped RealInnerProductSpace
namespace Instrument310

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable (S : Submodule ℝ E) [S.HasOrthogonalProjection]
variable (f b : E) {L : ℝ}

local notation "D" => S.starProjection

/-- Exact identity for any reference energy. The five terms are nonnegative
when both vectors obey the energy cap. -/
theorem deficit (L : ℝ) :
    2 * (L + ⟪D f, D b⟫) =
      (L - ‖f‖ ^ 2) + (L - ‖b‖ ^ 2) + ‖f - D f‖ ^ 2 +
      ‖b - D b‖ ^ 2 + ‖D f + D b‖ ^ 2 := by
  have h₁ := S.norm_sq_eq_add_norm_sq_starProjection f
  have h₂ := S.norm_sq_eq_add_norm_sq_starProjection b
  rw [Submodule.starProjection_orthogonal_val] at h₁ h₂
  linarith only [h₁, h₂, norm_add_sq_real (D f) (D b)]

theorem lower (hf : ‖f‖ ^ 2 ≤ L) (hb : ‖b‖ ^ 2 ≤ L) :
    -L ≤ ⟪D f, D b⟫ := by
  linarith only [deficit S f b L, hf, hb, sq_nonneg ‖f - D f‖,
    sq_nonneg ‖b - D b‖, sq_nonneg ‖D f + D b‖]

/-- Every individual shortfall has the same observable upper bound. -/
theorem controls (hf : ‖f‖ ^ 2 ≤ L) (hb : ‖b‖ ^ 2 ≤ L) :
    L - ‖f‖ ^ 2 ≤ 2 * (L + ⟪D f, D b⟫) ∧
    L - ‖b‖ ^ 2 ≤ 2 * (L + ⟪D f, D b⟫) ∧
    ‖f - D f‖ ^ 2 ≤ 2 * (L + ⟪D f, D b⟫) ∧
    ‖b - D b‖ ^ 2 ≤ 2 * (L + ⟪D f, D b⟫) ∧
    ‖D f + D b‖ ^ 2 ≤ 2 * (L + ⟪D f, D b⟫) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  all_goals
    linarith only [deficit S f b L, hf, hb, sq_nonneg ‖f - D f‖,
      sq_nonneg ‖b - D b‖, sq_nonneg ‖D f + D b‖]

/-- A sharper bound on the combined losses on one side needs only the
opposite side's cap. The undivided form also covers zero reference energy. -/
theorem one_side (hb : ‖b‖ ^ 2 ≤ L) :
    ((L - ‖f‖ ^ 2) + ‖f - D f‖ ^ 2) * L ≤
      (L + ⟪D f, D b⟫) * (L - ⟪D f, D b⟫) := by
  have h₁ := S.norm_sq_eq_add_norm_sq_starProjection f
  have h₂ := S.norm_sq_eq_add_norm_sq_starProjection b
  rw [Submodule.starProjection_orthogonal_val] at h₁ h₂
  have h₃ : ‖D b‖ ^ 2 ≤ L := by linarith only [h₂, hb, sq_nonneg ‖b - D b‖]
  have hc := pow_le_pow_left₀ (abs_nonneg _) (abs_real_inner_le_norm (D f) (D b)) 2
  rw [sq_abs, mul_pow] at hc
  rw [h₁]
  linarith only [hc, mul_le_mul_of_nonneg_left h₃ (sq_nonneg ‖D f‖)]

/-- The lower endpoint requires saturation of both caps, no projection
loss on either side and opposite vectors. These conditions also suffice. -/
theorem equality_iff (hf : ‖f‖ ^ 2 ≤ L) (hb : ‖b‖ ^ 2 ≤ L) :
    ⟪D f, D b⟫ = -L ↔
      ‖f‖ ^ 2 = L ∧ ‖b‖ ^ 2 = L ∧ f = D f ∧ b = D b ∧ f = -b := by
  constructor
  · intro he
    obtain ⟨hf', hb', hfD, hbD, hsum⟩ := controls S f b hf hb
    have hf₀ : ‖f - D f‖ ^ 2 = 0 := by linarith only [he, hfD, sq_nonneg ‖f - D f‖]
    have hb₀ : ‖b - D b‖ ^ 2 = 0 := by linarith only [he, hbD, sq_nonneg ‖b - D b‖]
    have hs₀ : ‖D f + D b‖ ^ 2 = 0 := by linarith only [he, hsum, sq_nonneg ‖D f + D b‖]
    have ef := sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp hf₀))
    have eb := sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp hb₀))
    have ez := norm_eq_zero.mp (sq_eq_zero_iff.mp hs₀)
    rw [← ef, ← eb] at ez
    exact ⟨by linarith only [hf, hf', he], by linarith only [hb, hb', he],
      ef, eb, eq_neg_of_add_eq_zero_left ez⟩
  · rintro ⟨_, eb₂, ef, eb, en⟩
    rw [← ef, ← eb, en, inner_neg_left, real_inner_self_eq_norm_sq, eb₂]

/-- The exact remainder in the bound for the full sum. -/
theorem stability_identity (L : ℝ) :
    4 * (L + ⟪D f, D b⟫) =
      ‖f + b‖ ^ 2 + ‖D f + D b‖ ^ 2 + ‖(f - D f) - (b - D b)‖ ^ 2 +
      2 * ((L - ‖f‖ ^ 2) + (L - ‖b‖ ^ 2)) := by
  have hs := S.norm_sq_eq_add_norm_sq_starProjection (f + b)
  rw [map_add, map_add] at hs
  have hp := parallelogram_law_with_norm ℝ (Sᗮ.starProjection f) (Sᗮ.starProjection b)
  simp only [Submodule.starProjection_orthogonal_val] at hs hp
  linarith only [hs, hp, deficit S f b L]

theorem stability (hf : ‖f‖ ^ 2 ≤ L) (hb : ‖b‖ ^ 2 ≤ L) :
    ‖f + b‖ ^ 2 ≤ 4 * (L + ⟪D f, D b⟫) := by
  linarith only [stability_identity S f b L, hf, hb, sq_nonneg ‖D f + D b‖,
    sq_nonneg ‖(f - D f) - (b - D b)‖]

/-- The shortfall from one quarter is exactly the squared bias. -/
theorem path_deficit (x : ℝ) :
    1 / 4 - (1 - x) * x = (x - 1 / 2) ^ 2 := by
  linarith

theorem path_bound (x : ℝ) : (1 - x) * x ≤ 1 / 4 := by
  linarith only [path_deficit x, sq_nonneg (x - 1 / 2)]

theorem path_equality_iff (x : ℝ) : (1 - x) * x = 1 / 4 ↔ x = 1 / 2 := by
  rw [eq_comm, ← sub_eq_zero, path_deficit, sq_eq_zero_iff, sub_eq_zero]

#print axioms deficit
#print axioms lower
#print axioms controls
#print axioms one_side
#print axioms equality_iff
#print axioms stability_identity
#print axioms stability
#print axioms path_deficit
#print axioms path_bound
#print axioms path_equality_iff

end Instrument310
