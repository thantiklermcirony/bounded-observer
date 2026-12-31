import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum


namespace Marks502

theorem residual (x y a b : ℝ) (hy : y^2 ≤ b)
    (hx : x^2 ≤ a) : (x+y)^2 ≤ 2*(a+b) := by
  nlinarith [sq_nonneg (x-y)]

theorem atomlessScale (a b clock : ℝ) (hb : b ≠ 0)
    (h : clock*a = b) (hc : 0 ≤ clock) : 0 < clock := by
  have hz : clock ≠ 0 := by
    intro he
    apply hb
    rw [← h, he, zero_mul]
  exact lt_of_le_of_ne hc (Ne.symm hz)

theorem sameScale (v r s : ℝ) (hv : v ≠ 0) (h : r*v = s*v) : r = s := by
  exact mul_right_cancel₀ hv h

theorem scoreBound (c a b d e u v w x h m : ℝ)
    (hc : c = 2-2*a+b-d+e/3)
    (hm : m = 2-2*u+v-w+x/3)
    (h1 : a-u ≤ h) (h2 : v-b ≤ h) (h3 : d-w ≤ h) (h4 : x-e ≤ h) :
    m ≤ c+13*h/3 := by
  linarith

theorem gap (s t T m n p : ℝ) (hp : 0 < p)
    (h : T*s+m*p ≤ T*t+n*p) (hshort : T*(t-s) < p) : m < n+1 := by
  by_contra! hlarge
  nlinarith [mul_le_mul_of_nonneg_right hlarge hp.le]

end Marks502

#print axioms Marks502.residual
#print axioms Marks502.atomlessScale
#print axioms Marks502.sameScale
#print axioms Marks502.scoreBound
#print axioms Marks502.gap
