import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Sample495

theorem normalize (d a b : ℝ) (h : a+b=1) :
    (a+b+d)/2 + (a+b-d)/2=1 := by
  linarith

theorem support (d a m n u v : ℝ) :
    d + ((m*a+u*(1+d))+(n*a+v*(1-d)))/2 =
      (m+n)*a/2 + (u+v)/2 + (1+(u-v)/2)*d := by
  ring

theorem chord (t l x y : ℝ) (a : l ≤ x) (b : l ≤ y)
    (ht : 0 ≤ t) (hu : t ≤ 1) : l ≤ (1-t)*x+t*y := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr a),
    mul_nonneg ht (sub_nonneg.mpr b)]

theorem feasible (b f d m : ℝ) (h : m=b^2+f^2) (hd : d ≤ 2*b*f) :
    d ≤ m := by
  nlinarith [sq_nonneg (b-f)]

theorem gain (x y a v r : ℝ) (g : x=(a+v)*y)
    (f : r*a=a+v) : x=r*(a*y) := by
  rw [← mul_assoc,f,g]

theorem reverse (s p : ℝ) :
    p*(1-s)+(1-p)*(1-(1-s))=(1-p)*s+(1-(1-p))*(1-s) := by
  ring

end Sample495

#print axioms Sample495.normalize
#print axioms Sample495.support
#print axioms Sample495.chord
#print axioms Sample495.feasible
#print axioms Sample495.gain
#print axioms Sample495.reverse
