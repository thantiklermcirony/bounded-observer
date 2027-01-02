import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- Scalar parts only. See the paper for compression and Section 4 of Window.md
   for the volume cancellation. -/
namespace StackWall
theorem tangent (x bnd : ℝ) (hx' : x ≤ 1)
    (hs : bnd^2 ≤ (15/4:ℝ)^2 + 3/8*(1-x^2)) :
    bnd ≤ 15/4 + (1-x)/10 := by
  apply le_of_not_gt
  intro bad
  have a : 0 < bnd + (15/4 + (1-x)/10) := by linarith
  have r := mul_pos (sub_pos.mpr bad) a
  nlinarith [sq_nonneg (1-x)]

theorem all_lengths (x bnd u b : ℝ)
    (hx' : x ≤ 1) (hu : (1:ℝ)/10 ≤ u)
    (h : 15/4 ≤ u*(4+b))
    (hs : bnd^2 ≤ (15/4:ℝ)^2 + 3/8*(1-x^2)) :
    bnd + u*x ≤ u*(5+b) := by
  have t := tangent x bnd hx' hs
  nlinarith [mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr hx')]

theorem parameter_bounds (u : ℝ) (hp : 0 ≤ u) (hu : u^2 = 5/8) :
    79/100 < u ∧ u < 791/1000 := by
  constructor <;> nlinarith

theorem repaired (u : ℝ) (hp : 0 ≤ u) (hu : u^2 = 5/8) :
    15/4 < u*(4+3/4) := by
  linarith [(parameter_bounds u hp hu).1]

theorem short_stack (u x : ℝ) (hp : 0 ≤ u) (hu : u^2 = 5/8)
    (hx : x ≤ 71/100) :
    15/4 + (1-x)/10 + u*x < u*(5+1/2) := by
  have l := (parameter_bounds u hp hu).1
  nlinarith [mul_nonneg (sub_nonneg.mpr (le_of_lt l)) (sub_nonneg.mpr hx)]

theorem fourth_layer (u x : ℝ) (hp : 0 ≤ u) (hu : u^2 = 5/8)
    (hx : 4/5 ≤ x) :
    u*(5+1/2) < 15/4 + u*x := by
  have h := (parameter_bounds u hp hu).2
  nlinarith [mul_nonneg hp (sub_nonneg.mpr hx)]

theorem cancelled (r e s : ℝ) (hr : 0 ≤ r) (he : 0 ≤ e)
    (hs : 0 ≤ s) (h : s^8 ≤ e^4) :
    (r+s)^8 ≤ (2:ℝ)^8 * (1+r^4)*(r+e)^4 := by
  by_cases le : s ≤ r
  · have a := pow_le_pow_left₀ (add_nonneg hr hs)
      (show r+s ≤ 2*r by linarith) 8
    have f := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hr
      (show r ≤ r+e by linarith) 4) (show (0:ℝ) ≤ 2^8*r^4 by positivity)
    linarith only [a, f, show (0:ℝ) ≤ 2^8*(r+e)^4 by positivity]
  · have a := pow_le_pow_left₀ (add_nonneg hr hs)
      (show r+s ≤ 2*s by linarith) 8
    have f := pow_le_pow_left₀ he (show e ≤ r+e by linarith) 4
    linarith only [a, f, h, show (0:ℝ) ≤ 2^8*r^4*(r+e)^4 by positivity]

end StackWall
#print axioms StackWall.tangent
#print axioms StackWall.all_lengths
#print axioms StackWall.parameter_bounds
#print axioms StackWall.repaired
#print axioms StackWall.short_stack
#print axioms StackWall.fourth_layer
#print axioms StackWall.cancelled
