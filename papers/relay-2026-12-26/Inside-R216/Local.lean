import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Local216
noncomputable section

-- Derivative of the attraction in the common squared-amplitude scale.
def gain (x y : ℝ) := x*y*(2+x+y)/(1+x+y)^2

theorem cap {x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) :
    gain x y ≤ y := by
  have h : 0 < 1+x+y := by linarith
  unfold gain
  rw [div_le_iff₀ (pow_pos h 2)]
  linarith only [hy,sq_nonneg y,mul_nonneg hx (sq_nonneg y),
    mul_nonneg hy (sq_nonneg y)]

theorem product {x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) :
    gain x y ≤ 2*x*y := by
  have h : 0 < 1+x+y := by linarith
  unfold gain
  rw [div_le_iff₀ (pow_pos h 2)]
  have t : 2+x+y ≤ 2*(1+x+y)^2 := by nlinarith only [hx,hy,sq_nonneg (x+y)]
  linarith only [mul_le_mul_of_nonneg_left t (mul_nonneg hx hy)]

theorem control {x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) :
    gain x y ≤ min (2*x) 1 * y := by
  rcases le_total (2*x) 1 with h|h
  · rw [min_eq_left h]
    exact product hx hy
  · rw [min_eq_right h,one_mul]
    exact cap hx hy

theorem mass {x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) :
    4 * gain x y ≤ x+y := by
  have h : 0 < 1+x+y := by linarith
  unfold gain
  rw [← mul_div_assoc,div_le_iff₀ (pow_pos h 2)]
  linarith only [hx,hy,mul_nonneg (show 0 ≤ 2+x+y by linarith) (sq_nonneg (x-y))]

theorem subthreshold {q τ ω g B M F : ℝ}
    (hq : 0 < q) (hw : ω ≤ τ) (hg : 0 < g) (hl : g < 1/2)
    (stationary : F - ω*q = g*B) (hb : 4*B ≤ M) (hm : 0 ≤ M) (hf : M/2 ≤ F) :
    F-τ*q ≤ g*B ∧ 3*M/8 ≤ τ*q := by
  have tw := mul_le_mul_of_nonneg_right hw hq.le
  constructor
  · linarith only [tw,stationary]
  · linarith only [tw,stationary,hf,mul_le_mul_of_nonneg_left hb hg.le,
      mul_le_mul_of_nonneg_right hl.le hm]

theorem negative_test {F Q ω : ℝ} (hq : 0 < Q) (h : F/Q < ω) :
    F-ω*Q<0 := by
  exact sub_neg.mpr ((div_lt_iff₀ hq).mp h)

end
end Local216

#print axioms Local216.cap
#print axioms Local216.product
#print axioms Local216.control
#print axioms Local216.mass
#print axioms Local216.subthreshold
#print axioms Local216.negative_test
