import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Scalar steps of the single-component angular readout problem. -/

namespace Readout
open Real

theorem contrast_eq (x y : ℝ) :
    sin x ^ 2 - sin y ^ 2 = sin (x + y) * sin (x - y) := by
  rw [sin_add, sin_sub]
  linear_combination sin x ^ 2 * (sin_sq_add_cos_sq y).symm +
    sin y ^ 2 * sin_sq_add_cos_sq x

theorem pair_bound {x y h : ℝ} (hx : x ∈ Set.Icc 0 (π / 2)) (hy : y ∈ Set.Icc 0 (π / 2))
    (hd : |x - y| ≤ h) :
    |sin x ^ 2 - sin y ^ 2| ≤ sin (min h (π / 2)) := by
  have hb : |x - y| ≤ π / 2 :=
    abs_le.mpr ⟨by linarith [hy.2, hx.1], by linarith [hx.2, hy.1]⟩
  rw [contrast_eq, abs_mul]
  apply le_trans (mul_le_of_le_one_left (abs_nonneg _) (abs_sin_le_one _))
  rw [abs_sin_eq_sin_abs_of_abs_le_pi (by linarith [pi_pos] : |x - y| ≤ π)]
  exact sin_le_sin_of_le_of_le_pi_div_two (by linarith [abs_nonneg (x-y), pi_pos])
    (min_le_right _ _) (le_min hd hb)

theorem centered (d : ℝ) :
    sin (π / 4 + d / 2) ^ 2 - sin (π / 4 - d / 2) ^ 2 = sin d := by
  rw [contrast_eq, show π / 4 + d / 2 + (π / 4 - d / 2) = π / 2 by ring,
    show π / 4 + d / 2 - (π / 4 - d / 2) = d by ring, sin_pi_div_two, one_mul]

theorem rotation (x d : ℝ) :
    (-sin x * d) ^ 2 + (cos x * d) ^ 2 = d ^ 2 := by
  rw [mul_pow, mul_pow, neg_sq, ← add_mul, sin_sq_add_cos_sq, one_mul]

theorem shape_penalty {u W : ℝ} (hu : 0 < u) (hw : 0 < W) (x : ℝ) :
    u * x ^ 2 - 2 * x / W + 1 / (u * W ^ 2) = u * (x - 1 / (u * W)) ^ 2 := by
  field_simp
  ring

theorem proper_cost {t W volume : ℝ} (hvol : volume = t * W) (η L H : ℝ) :
    η ^ 2 * L ^ 2 / (2 * t * H ^ 2 * W) = η ^ 2 * L ^ 2 / (2 * volume * H ^ 2) := by
  rw [hvol, show 2 * t * H ^ 2 * W = 2 * (t * W) * H ^ 2 by ring]

#print axioms contrast_eq
#print axioms pair_bound
#print axioms centered
#print axioms rotation
#print axioms shape_penalty
#print axioms proper_cost
end Readout
