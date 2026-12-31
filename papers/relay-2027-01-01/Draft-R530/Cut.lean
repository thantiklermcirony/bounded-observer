import Mathlib.Analysis.SpecialFunctions.Log.Basic
namespace Inside530.Cut
open Finset
variable {I : Type} [Fintype I]

theorem size (q t : I → ℝ) (p d n : ℝ)
    (read : ∀ i, q i ≤ t i) (full : ∑ i, t i = d)
    (rate : ∑ i, q i = n*p) : p*n ≤ d := by
  rw [mul_comm,← rate,← full]
  exact sum_le_sum (fun i _ => read i)

theorem total (a b c w : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (ab : w^2 ≤ a*b) (bc : w^2 ≤ b*c) (ac : w^2 ≤ a*c) :
    3*|w| ≤ a+b+c := by
  have step (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (xy : w^2 ≤ x*y) :
      2*|w| ≤ x+y := by
    nlinarith [sq_abs w, sq_nonneg (x-y)]
  linarith [step a b ha hb ab,step b c hb hc bc,step a c ha hc ac]

theorem first (e j : ℝ) (e0 : e < 1266/100000)
    (h : (1-2*e)^2 ≤ j) : 95/100 < j := by
  nlinarith [sq_nonneg (e-1266/100000)]

theorem adaptive (e : ℝ) (h : e ≤ 1) :
    (1-e)/(1-2*e/3)+e*(1/3)/(1-2*e/3)=1 := by
  have den : 0 < 1-2*e/3 := by linarith
  rw [← add_div,div_eq_iff den.ne']
  ring

theorem lag (e p q : ℝ)
    (h : (1-2*e)^2 ≤ p) (control : 1-q ≤ 4*(1-p)) :
    1-q ≤ 16*e := by nlinarith [sq_nonneg e]

theorem four (p q r J w : ℝ) (pw : 0 < w)
    (x : p=w) (y : q=w) (z : r=w)
    (j : J ≤ p) (h : w^4 ≤ J*p*q*r) : J=w := by
  subst p q r
  apply le_antisymm j
  apply le_of_mul_le_mul_right _ (show 0 < w^3 by positivity)
  linarith only [h]

end Inside530.Cut

#print axioms Inside530.Cut.size
#print axioms Inside530.Cut.total
#print axioms Inside530.Cut.first
#print axioms Inside530.Cut.adaptive
#print axioms Inside530.Cut.lag
#print axioms Inside530.Cut.four
