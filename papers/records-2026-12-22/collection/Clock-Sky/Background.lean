import Mathlib

namespace Background

theorem requiredShift (u v : ℝ) :
    2*v^2-u^2 + 2*(v-u)^2 = (2*v-u)^2 := by ring

theorem determinant (u w l : ℝ) :
    (u^2+l)*(w^2+l)-(u*w+l)^2 = l*(u-w)^2 := by ring

theorem positiveAfter (u v w l A B C : ℝ)
    (hl : l > 0) (hneq : u ≠ w) (mid : u+w = 2*v)
    (ha : A > 0) (hc : C > 0)
    (a : A^2 = u^2+l) (b : B^2 = v^2+l) (c : C^2 = w^2+l) :
    A+C > 2*B := by
  have hpos : l*(u-w)^2 > 0 := mul_pos hl (sq_pos_of_ne_zero (sub_ne_zero.mpr hneq))
  have determinant' : (A*C)^2 - (u*w+l)^2 > 0 := by
    rw [mul_pow,a,c,determinant]
    exact hpos
  have dot : A*C > u*w+l := by
    by_contra! he
    have h₁ : 0 ≤ A*C := by positivity
    have h₂ := pow_le_pow_left₀ h₁ he 2
    linarith
  have sumSq : (A+C)^2 > (2*B)^2 := by
    have h := congrArg (fun t : ℝ => t^2) mid
    nlinarith
  by_contra! he
  have h₁ : 0 ≤ A+C := by positivity
  have h₂ := pow_le_pow_left₀ h₁ he 2
  linarith

#print axioms requiredShift
#print axioms determinant
#print axioms positiveAfter
end Background
