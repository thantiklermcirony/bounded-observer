import Mathlib
namespace Bias

/-- a and b are square roots of lower and upper bounds on the ratio
of exit to entrance weight for each clock mode. -/
theorem upper {a b x y : ℝ} (pa : 0 < a) (ab : a ≤ b) (hx : 0 ≤ x) (hy : y ≤ 1)
    (odds : a^2*y*(1-x) ≤ b^2*x*(1-y)) :
    y-x ≤ (b-a)/(b+a) := by
  have l : 0 < b+a := by linarith
  rw [le_div_iff₀ l]
  have z : 0 ≤ b^2-a^2 := by nlinarith
  have c : 4*a^2*(y-x) ≤ (b^2-a^2)*(1-(y-x))^2 := by
    nlinarith [mul_nonneg z (sq_nonneg (x+y-1))]
  have q : 0 < (b+a)-(b-a)*(y-x) := by
    nlinarith [mul_le_mul_of_nonneg_left (show y-x ≤ 1 by linarith) (sub_nonneg.mpr ab)]
  apply le_of_sub_nonneg
  apply nonneg_of_mul_nonneg_right _ q
  linarith

theorem variation {a b x y c : ℝ} (pa : 0 < a) (ab : a ≤ b)
    (hx : 0 ≤ x ∧ x ≤ 1) (hy : 0 ≤ y ∧ y ≤ 1)
    (yes : a^2*x ≤ c*y ∧ c*y ≤ b^2*x)
    (no : a^2*(1-x) ≤ c*(1-y) ∧ c*(1-y) ≤ b^2*(1-x)) :
    |y-x| ≤ (b-a)/(b+a) := by
  rw [abs_le]
  constructor
  · have h : a^2*x*(1-y) ≤ b^2*y*(1-x) := by
      linarith [mul_le_mul_of_nonneg_right yes.1 (sub_nonneg.mpr hy.2),
        mul_le_mul_of_nonneg_right no.2 hy.1]
    linarith [upper pa ab hy.1 hx.2 h]
  · apply upper pa ab hx.1 hy.2
    linarith [mul_le_mul_of_nonneg_right no.1 hy.1,
      mul_le_mul_of_nonneg_right yes.2 (sub_nonneg.mpr hy.2)]

theorem sharp {a b : ℝ} (pa : 0 < a) (ab : a ≤ b) :
    let x := a/(b+a)
    let y := b/(b+a)
    a*b*y = b^2*x ∧ a*b*(1-y) = a^2*(1-x) ∧ y-x=(b-a)/(b+a) := by
  have l : 0 < b+a := by linarith
  dsimp only
  constructor
  · ring
  constructor
  · field_simp
    ring
  · ring

end Bias

#print axioms Bias.upper
#print axioms Bias.variation
#print axioms Bias.sharp
