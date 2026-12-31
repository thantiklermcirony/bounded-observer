import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Loss499

theorem split (s a b e f : ℝ) :
    (s*(a+e)+(1-s)*(b+f))*((1-s)*(a+e)+s*(b+f))-a*b =
    e*b+a*f+e*f+s*(1-s)*(a+e-b-f)^2 := by
  ring

theorem cross (x y : ℝ) : (x+y)^2 ≤ 2*(x^2+y^2) := by
  nlinarith [sq_nonneg (x-y)]

theorem cost (s a b e f : ℝ) (hs : 0 ≤ s) (ht : s ≤ 1)
    (he : 0 ≤ e) (hf : 0 ≤ f) :
    e*b+a*f ≤ (s*(a+e)+(1-s)*(b+f))*((1-s)*(a+e)+s*(b+f))-a*b := by
  rw [split]
  have h := mul_nonneg (mul_nonneg hs (sub_nonneg.mpr ht)) (sq_nonneg (a+e-b-f))
  linarith [mul_nonneg he hf]

theorem step (d w r u p : ℝ) (hd : d^2 ≤ 2*w^2*r) (hu : u ≤ w^2*(1-r))
    :
    d^2 + 2*(u+p) ≤ 2*w^2 + 2*p := by
  linarith

end Loss499

#print axioms Loss499.split
#print axioms Loss499.cross
#print axioms Loss499.cost
#print axioms Loss499.step
