import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/- Scalar consequences of the local symbol with the volume factor absorbed.
   The field variation, analytic integrals and spectral theory are external. -/
namespace SwitchCone

theorem direct_split (s a z : ℝ) :
    (s*z-(s-a))*(z-1)-a*z = s*(z-1)^2-a := by
  ring

theorem direct_luminal (s h d a : ℝ) (ha : 0 < a) :
    ((s+h)*1-d)*(1-1)-a*1 < 0 := by
  linarith

theorem null_test (s x y a k ev ez ezv : ℝ) :
    ((s-x+ev)-(s+x+y-a-4*k/3)) -
      2*(-2*x+a+ev+ezv)+(ev+2*ezv+ez) =
        2*x-y+4*k/3-(a-ez) := by
  ring

theorem local_cost (s x y a k ez : ℝ)
    (hu : 0 < s-k) (he : ez ≤ a)
    (hc : 0 ≤ 2*x-y+4*k/3-(a-ez)) :
    2*y-4*x < 8*s/3 := by
  linarith

theorem free_cost (s a k ez : ℝ)
    (hd : 0 < s-a-4*k/3) (he : ez ≤ a)
    (hc : 0 ≤ 4*k/3-(a-ez)) :
    a < s := by
  linarith

theorem integrated_factor (b t : ℝ) :
    4*b*((t^3-1)/2-3*(t^2-1)/4) = b*(t-1)^2*(2*t+1) := by
  ring

theorem completion_margin (s x y a m : ℝ) :
    ((s-x+m/2)-(s/3+x+y-a))-(2*a-4*x+m/2) =
      2*s/3+2*x-y-a := by
  ring

theorem sufficient (s x y a m X Y : ℝ) (hx : -X ≤ x) (gx : x ≤ X)
    (hy : -Y ≤ y) (gy : y ≤ Y) (ha : 0 ≤ a) (hm : 0 ≤ m)
    (hs : 3*(X+Y+a) < s) :
    0 < s/2 ∧ s/2 < s-x+m/2 ∧ 0 < s/3+x+y-a ∧ 0 < 2*s/3+2*x-y-a := by
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem follower_square (z m b : ℝ) :
    0 ≤ m^2-8*b*(-m*z/2-b*z^2) := by
  nlinarith only [sq_nonneg (m+4*b*z)]

#print axioms direct_split
#print axioms direct_luminal
#print axioms null_test
#print axioms local_cost
#print axioms free_cost
#print axioms integrated_factor
#print axioms completion_margin
#print axioms sufficient
#print axioms follower_square
end SwitchCone
