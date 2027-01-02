import Mathlib
open Finset
namespace Room

theorem singularResidual (x : ℝ) (hx : 0 ≤ x) :
    |1 - x * (3 - x^2) / 2| ≤ (x^2 - 1)^2 := by
  have e : 1 - x * (3 - x^2) / 2 = (x-1)^2*(x+2)/2 := by ring
  rw [e, abs_of_nonneg (by positivity)]
  have h : 0 ≤ (x-1)^2 * (2*x^2+3*x) := by positivity
  nlinarith

theorem polynomialLift {ι : Type*} [Fintype ι] (x : ι → ℝ)
    (hx : ∀ i, 0 ≤ x i) (w : ι → ℝ) (hw : ∀ i, 0 ≤ w i) :
    ∑ i, w i * (1 - x i * (3 - x i ^ 2) / 2) ^ 2 ≤
    ∑ i, w i * (x i ^ 2 - 1) ^ 4 := by
  apply Finset.sum_le_sum
  intro i _
  apply mul_le_mul_of_nonneg_left _ (hw i)
  have h := pow_le_pow_left₀ (abs_nonneg _) (singularResidual (x i) (hx i)) 2
  rw [sq_abs] at h
  exact h.trans_eq (by ring)

theorem cubicCancel (x y : ℂ) :
    (7 * (1+x) - (1+8*x+y-x))/6 = 1-y/6 := by ring

theorem correctBoth (a b c d : ℂ) :
    (7*(1+a+b) - (1+8*a+c-a+d))/6 - 1 = (7*b-c-d)/6 := by ring

theorem amplification (x : ℝ) (hx : 0 ≤ x) (hx1 : x ≤ 1) :
    1/4 ≤ 1+x-7*x^2/4 := by nlinarith

theorem fixedAngle (x : ℝ) : (1-3*x/2)^2 + 4*x*(1-x) = 1+x-7*x^2/4 := by ring

end Room
#print axioms Room.singularResidual
#print axioms Room.polynomialLift
#print axioms Room.cubicCancel
#print axioms Room.correctBoth
#print axioms Room.amplification
#print axioms Room.fixedAngle
