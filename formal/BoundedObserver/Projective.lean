import Mathlib
import BoundedObserver.Tactics
import BoundedObserver.Einstein

/-!
# Scale-blind observation and the cross-ratio

Capstone v2.1, Theorem 6 and its corollary. An observer who reads only the ratio of two channels
that update linearly sees a fractional-linear law. Every fractional-linear map preserves the
cross-ratio of four states, so the cross-ratio is a fingerprint that survives the observer's
choice of coordinate.

Main results:

* `ratio_update`: two channels updated by a matrix, read as a ratio, update by a fractional-linear
  map (Theorem 6, item 1).
* `mob_sub`: the difference of two values of a fractional-linear map.
* `crossRatio_mob`: a fractional-linear map leaves every cross-ratio unchanged.
* `crossRatio_eadd`: composing with a fixed change under the Einstein law leaves every cross-ratio
  unchanged. Four readings before a change and the same four after it must have the same
  cross-ratio, with nothing fitted.

The last statement is a test that data can fail. It is a theorem about the law, and says nothing
about which systems obey the law.
-/

noncomputable section

namespace BoundedObserver

/-- A fractional-linear map. -/
def mob (a b c d x : ℝ) : ℝ := (a * x + b) / (c * x + d)

/-- The cross-ratio of four numbers. -/
def crossRatio (x₁ x₂ x₃ x₄ : ℝ) : ℝ := (x₁ - x₃) * (x₂ - x₄) / ((x₁ - x₄) * (x₂ - x₃))

/-- Capstone Theorem 6, item 1 (observation projection). Two channels that update linearly, read
only through their ratio, update by a fractional-linear map. -/
theorem ratio_update (a b c d : ℝ) {z₁ z₂ : ℝ} (hz : z₂ ≠ 0) :
    (a * z₁ + b * z₂) / (c * z₁ + d * z₂) = mob a b c d (z₁ / z₂) := by
  unfold mob
  have k : z₁ / z₂ * z₂ = z₁ := div_mul_cancel₀ _ hz
  have n : a * (z₁ / z₂) + b = (a * z₁ + b * z₂) / z₂ := by
    rw [eq_div_iff hz]
    linear_combination a * k
  have m : c * (z₁ / z₂) + d = (c * z₁ + d * z₂) / z₂ := by
    rw [eq_div_iff hz]
    linear_combination c * k
  rw [n, m, div_div_div_cancel_right₀ hz]

/-- The difference of two values of a fractional-linear map. -/
theorem mob_sub (a b c d : ℝ) {x y : ℝ} (hx : c * x + d ≠ 0) (hy : c * y + d ≠ 0) :
    mob a b c d x - mob a b c d y =
      (a * d - b * c) * (x - y) / ((c * x + d) * (c * y + d)) := by
  unfold mob
  rw [div_sub_div _ _ hx hy]
  ring

/-- The fingerprint. A fractional-linear map with nonzero determinant leaves the cross-ratio of any
four states unchanged. -/
theorem crossRatio_mob (a b c d : ℝ) {x₁ x₂ x₃ x₄ : ℝ} (hdet : a * d - b * c ≠ 0)
    (h₁ : c * x₁ + d ≠ 0) (h₂ : c * x₂ + d ≠ 0) (h₃ : c * x₃ + d ≠ 0) (h₄ : c * x₄ + d ≠ 0) :
    crossRatio (mob a b c d x₁) (mob a b c d x₂) (mob a b c d x₃) (mob a b c d x₄) =
      crossRatio x₁ x₂ x₃ x₄ := by
  unfold crossRatio
  rw [mob_sub a b c d h₁ h₃, mob_sub a b c d h₂ h₄, mob_sub a b c d h₁ h₄, mob_sub a b c d h₂ h₃]
  generalize a * d - b * c = Δ at hdet ⊢
  generalize c * x₁ + d = D₁ at h₁ ⊢
  generalize c * x₂ + d = D₂ at h₂ ⊢
  generalize c * x₃ + d = D₃ at h₃ ⊢
  generalize c * x₄ + d = D₄ at h₄ ⊢
  alg

/-- Composing with a fixed change under the Einstein law is a fractional-linear map. -/
theorem eadd_eq_mob (m x : ℝ) : eadd m x = mob 1 m m 1 x := by
  unfold eadd mob
  congr 1 <;> ring

/-- The cross-ratio fingerprint of the two-horizon law: applying the same change to four states
leaves their cross-ratio unchanged. -/
theorem crossRatio_eadd {m x₁ x₂ x₃ x₄ : ℝ} (hm1 : -1 < m) (hm2 : m < 1)
    (h₁ : -1 < x₁ ∧ x₁ < 1) (h₂ : -1 < x₂ ∧ x₂ < 1) (h₃ : -1 < x₃ ∧ x₃ < 1)
    (h₄ : -1 < x₄ ∧ x₄ < 1) :
    crossRatio (eadd m x₁) (eadd m x₂) (eadd m x₃) (eadd m x₄) = crossRatio x₁ x₂ x₃ x₄ := by
  have hdet : (1 : ℝ) * 1 - m * m ≠ 0 := by
    have hpos : (0 : ℝ) < 1 * 1 - m * m := by
      nlinarith [mul_pos (sub_pos.mpr hm2) (by linarith : (0 : ℝ) < 1 + m)]
    exact hpos.ne'
  have d₁ : m * x₁ + 1 ≠ 0 := by
    have hp := one_add_mul_pos hm1 hm2 h₁.1 h₁.2
    exact (by linarith : (0 : ℝ) < m * x₁ + 1).ne'
  have d₂ : m * x₂ + 1 ≠ 0 := by
    have hp := one_add_mul_pos hm1 hm2 h₂.1 h₂.2
    exact (by linarith : (0 : ℝ) < m * x₂ + 1).ne'
  have d₃ : m * x₃ + 1 ≠ 0 := by
    have hp := one_add_mul_pos hm1 hm2 h₃.1 h₃.2
    exact (by linarith : (0 : ℝ) < m * x₃ + 1).ne'
  have d₄ : m * x₄ + 1 ≠ 0 := by
    have hp := one_add_mul_pos hm1 hm2 h₄.1 h₄.2
    exact (by linarith : (0 : ℝ) < m * x₄ + 1).ne'
  simp only [eadd_eq_mob]
  exact crossRatio_mob 1 m m 1 hdet d₁ d₂ d₃ d₄

end BoundedObserver
