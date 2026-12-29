import Mathlib

/-! R378. Deterministic exchange of two wait lengths and equal-rate thresholds. -/
namespace Wait378
noncomputable section

theorem exchange {z : ℝ} (hz : 0 < z) (hu : z < 1) {a b : ℕ} (hab : b < a) :
    (1+z^a)*(1+z^(b+1)) < (1+z^(a+1))*(1+z^b) := by
  have h := pow_lt_pow_right_of_lt_one₀ hz hu hab
  have hp := mul_pos (sub_pos.mpr hu) (sub_pos.mpr h)
  rw [pow_succ, pow_succ]
  linarith only [hp]

theorem twelve :
    (1:ℝ)/20 < 1/2 * ((1+(1/2)^3)/2)^4 := by
  norm_num

theorem thirteen :
    (1:ℝ)/2 * ((1+(1/2)^3)/2)^3 * ((1+(1/2)^4)/2) < 1/20 := by
  norm_num

#print axioms exchange
#print axioms twelve
#print axioms thirteen
end
end Wait378
