import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Posterior499

theorem factor (u : ℝ) :
    32/27 - (1-u)*(1+u)^2 = (u-1/3)^2*(u+5/3) := by
  ring

theorem envelope (u : ℝ) (h : 0 ≤ u) :
    (1-u)*(1+u)^2 ≤ 32/27 := by
  have hu : 0 ≤ u+5/3 := by linarith
  linarith [factor u, mul_nonneg (sq_nonneg (u-1/3)) hu]

theorem odds (r t z : ℝ) (h : z*(1+r*t)=r+t) :
    (z-r)*(1+r*t)=(1-r^2)*t := by
  linarith

theorem variance (p a b : ℝ) :
    p*a^2+(1-p)*b^2-(p*a+(1-p)*b)^2 = p*(1-p)*(a-b)^2 := by
  ring

theorem telescope (a b c g k d t : ℝ) (old : a+2*b ≤ 2*c+2*g)
    (next : d^2+2*t ≤ 2*b+2*k) :
    a+d^2+2*t ≤ 2*c+2*(g+k) := by
  linarith

theorem price (a g c : ℝ) (h : a ≤ 2*c+2*g) (hc : c ≤ 1) :
    a ≤ 2 + 2*g := by
  linarith

end Posterior499

#print axioms Posterior499.factor
#print axioms Posterior499.envelope
#print axioms Posterior499.odds
#print axioms Posterior499.variance
#print axioms Posterior499.telescope
#print axioms Posterior499.price
