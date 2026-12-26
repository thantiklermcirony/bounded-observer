import Mathlib.Analysis.SpecialFunctions.Arsinh
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Arctan
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Inverse
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Arc
open Real Finset
noncomputable section

theorem phase {a r R : ℝ} (ha : 0 < a) (hr : 0 ≤ r) (hrR : r ≤ R) :
    0 ≤ 2 * arctan (sinh r / a) ∧
      2 * arctan (sinh r / a) ≤ 2 * arctan (sinh R / a) := by
  have hs : 0 ≤ sinh r := by simpa using sinh_strictMono.monotone hr
  exact ⟨mul_nonneg (by norm_num) (arctan_nonneg.mpr (div_nonneg hs ha.le)),
    mul_le_mul_of_nonneg_left (arctan_strictMono.monotone
      (div_le_div_of_nonneg_right (sinh_strictMono.monotone hrR) ha.le)) (by norm_num)⟩

theorem span {k : ℕ} {T : ℝ} (d : Fin k → ℝ) (bound : ∀ j, |d j| ≤ T) :
    |∑ j, d j| ≤ (k : ℝ) * T := by
  apply (abs_sum_le_sum_abs _ _).trans
  simpa using sum_le_sum (s := univ) (fun j _ => bound j)

theorem point {x t : ℝ} (h : |x| ≤ t) (ht : t ≤ π/2) : cos t ≤ cos x := by
  rw [← Real.cos_abs x]
  exact cos_le_cos_of_nonneg_of_le_pi (abs_nonneg _) (by linarith [pi_pos]) h

theorem overlap {n : ℕ} {t : ℝ} (w x : Fin n → ℝ) (pos : ∀ i, 0 ≤ w i)
    (total : ∑ i, w i = 1) (arc : ∀ i, |x i| ≤ t) (ht : t ≤ π/2) :
    cos t ≤ ∑ i, w i * cos (x i) := by
  calc
    cos t = ∑ i, w i * cos t := by rw [← sum_mul, total, one_mul]
    _ ≤ _ := sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (point (arc i) ht) (pos i)

theorem decision {t x y d : ℝ} (lo : 0 ≤ t) (hi : t ≤ π/2)
    (hit : cos t ≤ x) (trace : d^2 ≤ 1 - (x^2 + y^2)) :
    (1 - sin t)/2 ≤ (1 - d)/2 := by
  have hc : 0 ≤ cos t := cos_nonneg_of_mem_Icc ⟨by linarith [pi_pos], hi⟩
  have hs : 0 ≤ sin t := sin_nonneg_of_mem_Icc ⟨lo, by linarith [pi_pos]⟩
  have hx := pow_le_pow_left₀ hc hit 2
  by_contra! hh
  nlinarith [sq_nonneg y, sin_sq_add_cos_sq t]

theorem converse {k n : ℕ} {T y d : ℝ} (w : Fin n → ℝ) (x : Fin n → Fin k → ℝ)
    (pos : ∀ i, 0 ≤ w i) (total : ∑ i, w i = 1) (arc : ∀ i j, |x i j| ≤ T)
    (lo : 0 ≤ T) (hi : (k : ℝ)*T ≤ π/2)
    (trace : d^2 ≤ 1 - ((∑ i, w i * cos (∑ j, x i j))^2 + y^2)) :
    (1 - sin ((k : ℝ)*T))/2 ≤ (1 - d)/2 := by
  exact decision (by positivity) hi
    (overlap w (fun i => ∑ j, x i j) pos total (fun i => span _ (arc i)) hi) trace

theorem threshold {k R a : ℝ} (hk : 1 ≤ k) (ha : 0 < a) :
    π/2 ≤ k * (2 * arctan (sinh R / a)) ↔ a * tan (π / (4*k)) ≤ sinh R := by
  have h : 0 < k := by linarith
  have hi : π / (4*k) < π/2 := by
    rw [div_lt_iff₀ (by positivity : 0 < 4*k)]
    nlinarith [pi_pos]
  have lo : -(π/2) < π / (4*k) := by
    have : 0 < π / (4*k) := by positivity
    linarith [pi_pos]
  rw [mul_comm a, ← le_div_iff₀ ha, ← arctan_strictMono.le_iff_le (a := tan (π / (4*k))),
    arctan_tan lo hi, div_le_iff₀ (by positivity : 0 < 4*k)]
  constructor <;> intro hh <;> linarith

theorem critical {k R a : ℝ} (hk : 1 ≤ k) (ha : 0 < a) :
    π/2 ≤ k * (2 * arctan (sinh R / a)) ↔ arsinh (a * tan (π / (4*k))) ≤ R := by
  rw [threshold hk ha, ← sinh_le_sinh (x := arsinh _), sinh_arsinh]

end
end Arc

#print axioms Arc.phase
#print axioms Arc.span
#print axioms Arc.point
#print axioms Arc.overlap
#print axioms Arc.decision
#print axioms Arc.converse
#print axioms Arc.threshold
#print axioms Arc.critical
