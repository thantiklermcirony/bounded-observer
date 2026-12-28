import Mathlib.Analysis.InnerProductSpace.Projection.Basic
import Mathlib.Tactic.Linarith

open scoped RealInnerProductSpace
namespace Corner309

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable (S : Submodule ℝ E) [S.HasOrthogonalProjection]
variable (f b : E) {L : ℝ}

local notation "D" => S.starProjection

/-- The deficit splits into two discarded components and the visible sum. -/
theorem deficit (hf : ‖f‖ ^ 2 = L) (hb : ‖b‖ ^ 2 = L) :
    L + ⟪D f, D b⟫ =
      (‖f - D f‖ ^ 2 + ‖b - D b‖ ^ 2 + ‖D f + D b‖ ^ 2) / 2 := by
  have h₁ := S.norm_sq_eq_add_norm_sq_starProjection f
  have h₂ := S.norm_sq_eq_add_norm_sq_starProjection b
  rw [Submodule.starProjection_orthogonal_val] at h₁ h₂
  linarith only [hf, hb, h₁, h₂, norm_add_sq_real (D f) (D b)]

/-- The projected real inner product cannot be smaller than minus the energy. -/
theorem lower (hf : ‖f‖ ^ 2 = L) (hb : ‖b‖ ^ 2 = L) :
    -L ≤ ⟪D f, D b⟫ := by
  linarith only [deficit S f b hf hb, sq_nonneg ‖f - D f‖, sq_nonneg ‖b - D b‖,
    sq_nonneg ‖D f + D b‖]

/-- Attainment requires both vectors to be fully visible and opposite. -/
theorem equality_iff (hf : ‖f‖ ^ 2 = L) (hb : ‖b‖ ^ 2 = L) :
    ⟪D f, D b⟫ = -L ↔ f = D f ∧ b = D b ∧ f = -b := by
  have h := deficit S f b hf hb
  constructor
  · intro he
    have h₁ : ‖f - D f‖ ^ 2 = 0 := by
      linarith only [h, he, sq_nonneg ‖f - D f‖, sq_nonneg ‖b - D b‖, sq_nonneg ‖D f + D b‖]
    have h₂ : ‖b - D b‖ ^ 2 = 0 := by
      linarith only [h, he, sq_nonneg ‖f - D f‖, sq_nonneg ‖b - D b‖, sq_nonneg ‖D f + D b‖]
    have h₃ : ‖D f + D b‖ ^ 2 = 0 := by linarith only [h, he, h₁, h₂]
    have ef : f = D f := sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp h₁))
    have eb : b = D b := sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp h₂))
    have ez := norm_eq_zero.mp (sq_eq_zero_iff.mp h₃)
    rw [← ef, ← eb] at ez
    exact ⟨ef, eb, eq_neg_of_add_eq_zero_left ez⟩
  · rintro ⟨ef, eb, en⟩
    rw [← ef, ← eb, en, inner_neg_left, real_inner_self_eq_norm_sq, hb]

/-- Quantitative stability of the opposite-vector conclusion. -/
theorem stability (hf : ‖f‖ ^ 2 = L) (hb : ‖b‖ ^ 2 = L) :
    ‖f + b‖ ^ 2 ≤ 4 * (L + ⟪D f, D b⟫) := by
  have hs := S.norm_sq_eq_add_norm_sq_starProjection (f + b)
  rw [map_add, map_add] at hs
  have hp := parallelogram_law_with_norm ℝ (Sᗮ.starProjection f) (Sᗮ.starProjection b)
  simp only [Submodule.starProjection_orthogonal_val] at hs hp
  linarith only [hs, hp, deficit S f b hf hb, sq_nonneg ‖D f + D b‖,
    sq_nonneg ‖(f - D f) - (b - D b)‖]

#print axioms deficit
#print axioms lower
#print axioms equality_iff
#print axioms stability

end Corner309
