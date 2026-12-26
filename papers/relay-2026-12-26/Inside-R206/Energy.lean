import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

namespace Energy
open Real
noncomputable section

theorem root {x : ℝ} (h : -1 ≤ x) :
    1 + x/2 - x^2/2 ≤ √(1+x) := by
  let y := √(1+x)
  have hy : 0 ≤ y := Real.sqrt_nonneg _
  have hx : x = y^2-1 := by
    rw [show y^2 = 1+x from Real.sq_sqrt (by linarith)]
    ring
  change 1+x/2-x^2/2 ≤ y
  rw [hx]
  have pos := mul_nonneg (mul_nonneg hy (sq_nonneg (y-1))) (by linarith : 0 ≤ y+2)
  linarith

theorem residual {δ : ℝ} (lo : -(π/2) ≤ δ) :
    sin δ ≤ δ + δ^2/π := by
  by_cases b : 0 ≤ δ
  · exact (Real.sin_le b).trans (le_add_of_nonneg_right (div_nonneg (sq_nonneg _) pi_pos.le))
  have h := Real.sin_ge_sub_cube (x := -δ) (by linarith)
  rw [Real.sin_neg] at h
  have p : π*(-δ) ≤ 6 := by
    have l := mul_le_mul_of_nonneg_left (show -δ ≤ π/2 by linarith) pi_pos.le
    nlinarith [pi_lt_d2, pi_pos]
  have q : (-δ)^3/6 ≤ δ^2/π := by
    apply (le_div_iff₀ pi_pos).mpr
    linarith [mul_le_mul_of_nonneg_right p (sq_nonneg δ)]
  linarith

theorem center {δ : ℝ} (lo : -(π/2) ≤ δ) (hi : δ ≤ π) :
    (1-cos (π+δ))/2 - sin (π+δ)/(2*π) ≤ √((π+δ)/π) := by
  rw [add_comm π δ, Real.cos_add_pi, Real.sin_add_pi, add_comm δ π]
  have b := Real.cos_le_one_sub_mul_cos_sq
    (show |δ| ≤ π from abs_le.mpr ⟨by linarith [pi_pos],hi⟩)
  have a := div_le_div_of_nonneg_right (residual lo) (show 0 ≤ 2*π by positivity)
  have e : (π+δ)/π = 1+δ/π := by rw [add_div, div_self pi_pos.ne']
  have h : -1 ≤ δ/π := (le_div_iff₀ pi_pos).mpr (by linarith [pi_pos])
  rw [e]
  apply le_trans _ (root h)
  have c : (1+(1-2/π^2 * δ^2))/2 + (δ+δ^2/π)/(2*π)
      = 1+δ/π/2-(δ/π)^2/2 := by
    field_simp
    ring
  rw [← c,neg_div]
  linarith

theorem low {t : ℝ} (ht : 0 ≤ t) (hi : t ≤ π/2) :
    (1-cos t)/2 - sin t/(2*π) ≤ √(t/π) := by
  have a : 0 ≤ t/π := div_nonneg ht pi_pos.le
  have b : t/π ≤ 1 := (div_le_iff₀ pi_pos).mpr (by linarith [pi_pos])
  have p : 0 ≤ sin t/(2*π) := div_nonneg
    (Real.sin_nonneg_of_nonneg_of_le_pi ht (by linarith [pi_pos])) (by positivity)
  have c := Real.one_sub_mul_le_cos ht hi
  rw [div_mul_eq_mul_div, mul_div_assoc] at c
  apply le_trans _ (Real.le_sqrt_of_sq_le (show (t/π)^2 ≤ t/π by nlinarith))
  linarith

theorem high {t : ℝ} (h : 2*π ≤ t) :
    (1-cos t)/2 - sin t/(2*π) ≤ √(t/π) := by
  have a : -1/4 ≤ sin t/(2*π) := by
    apply (le_div_iff₀ (by positivity : 0 < 2*π)).mpr
    linarith [pi_gt_three, Real.neg_one_le_sin t]
  have b : (5/4:ℝ)^2 ≤ t/π := (le_div_iff₀ pi_pos).mpr (by linarith [pi_pos])
  exact le_trans (by linarith [Real.neg_one_le_cos t]) (Real.le_sqrt_of_sq_le b)

theorem phase {t : ℝ} (ht : 0 ≤ t) :
    (1-cos t)/2 - sin t/(2*π) ≤ √(t/π) := by
  by_cases h : t ≤ π/2
  · exact low ht h
  by_cases k : 2*π ≤ t
  · exact high k
  have b := center (δ := t-π) (by linarith) (by linarith)
  rwa [show π+(t-π) = t by ring] at b

end
end Energy

#print axioms Energy.root
#print axioms Energy.residual
#print axioms Energy.center
#print axioms Energy.low
#print axioms Energy.high
#print axioms Energy.phase
