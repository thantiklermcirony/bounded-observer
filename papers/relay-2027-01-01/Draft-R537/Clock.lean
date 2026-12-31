import InsideKernel.Law
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

open scoped RealInnerProductSpace
open Finset

namespace Inside537.Clock

theorem squares (a b : ℝ) :
    4*(a*b/(a+b)) + (a-b)^2/(a+b) = a+b := by
  by_cases h : a+b = 0
  · simp [h]
  have hp : a+b ≠ 0 := h
  rw [← mul_div_assoc,← add_div,div_eq_iff hp]
  ring

theorem estimate {I : Type*} [Fintype I] (u v : I → ℝ)
    (moment : ∑ i, u i * v i = 1) :
    1 ≤ (∑ i, (u i)^2)*(∑ i, (v i)^2) := by
  have h := Finset.sum_mul_sq_le_sq_mul_sq (univ : Finset I) u v
  simpa only [moment,one_pow] using h

theorem floorBound {I : Type*} [Fintype I] (u v : I → ℝ) (w V : ℝ)
    (moment : ∑ i, u i * v i = 1)
    (variance : ∑ i, (v i)^2 = 2*V+1/2)
    (wrong : w = 1/4 + 3/8 * ∑ i, (u i)^2) :
    3 ≤ (4*w-1)*(4*V+1) := by
  have h := estimate u v moment
  rw [variance] at h
  rw [wrong]
  linarith only [h]

theorem trine (a b : ℝ) :
    (a - b/2)^2 + 3/4*b^2 = (a+b)^2-3*a*b := by
  ring

theorem distinctReadings (p q : ℝ) (a : p = 213448949/412234920)
    (b : q = 1) : 48/100 < q-p := by
  linarith

theorem gap (a p : ℝ) (p1 : p ≤ 1)
    (orth : p^2+(1-p)^2 = a) (hi : 1/2 ≤ p) :
    0 ≤ p-a ∧ p-a = (2*p-1)*(1-p) := by
  constructor
  · nlinarith [mul_nonneg (show 0 ≤ 2*p-1 by linarith) (sub_nonneg.mpr p1)]
  · linarith

theorem boundReturn (p a b : ℝ) (hi : 1/2 ≤ p)
    (pos : 0 ≤ b) (cap : a+b ≤ 1) :
    p*a+(1-p)*b ≤ p := by
  nlinarith [mul_nonneg (show 0 ≤ 2*p-1 by linarith) pos,
    mul_nonneg (show 0 ≤ p by linarith) (sub_nonneg.mpr cap)]

theorem budget (p r g c : ℝ) (low : (2*r-1)^2 = 1-4*p*(1-p)*(1-c^2))
    (out : (2*g-1)^2 = 1-4*p*(1-p)*c^2) :
    (2*r-1)^2 + (2*g-1)^2 = 1+(2*p-1)^2 := by
  linarith

end Inside537.Clock

#print axioms Inside537.Clock.squares
#print axioms Inside537.Clock.estimate
#print axioms Inside537.Clock.floorBound
#print axioms Inside537.Clock.trine
#print axioms Inside537.Clock.distinctReadings
#print axioms Inside537.Clock.gap

#print axioms Inside537.Clock.boundReturn
#print axioms Inside537.Clock.budget
