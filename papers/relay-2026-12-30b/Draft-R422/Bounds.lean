import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Bounds422

theorem twoBands (d t r : ℝ) (hd : |d| ≤ r) (ht : |t| ≤ r) :
    |(1+d)*(1+t)-1| ≤ (2+r)*r := by
  have hr : 0 ≤ r := (abs_nonneg d).trans hd
  rw [show (1+d)*(1+t)-1 = d+t+d*t by ring]
  calc
    _ ≤ |d+t| + |d*t| := abs_add_le _ _
    _ ≤ r+r+r*r := by
      rw [abs_mul]
      exact add_le_add ((abs_add_le d t).trans (add_le_add hd ht))
        (mul_le_mul hd ht (abs_nonneg _) hr)
    _ = _ := by ring

theorem bandWidth (r : ℝ) (hr : 0 ≤ r) (ht : r ≤ 1/8) :
    (2+r)*r ≤ 17/64 := by
  nlinarith

theorem interpolationCost (x y A : ℝ) (hx : 0 ≤ x) (ha : 1 ≤ A)
    (h : 1-x ≤ A*x+y) (hy : y ≤ 1/4) :
    1/(4*A) ≤ x := by
  rw [div_le_iff₀ (by linarith : 0 < 4*A)]
  nlinarith [mul_le_mul_of_nonneg_right ha hx]

theorem signalWindow (T w delta : ℝ) (ht : 0 < T) (hd : 0 < delta) :
    w/(2*T) ≤ delta ↔ w/(2*delta) ≤ T := by
  rw [div_le_iff₀ (by positivity), div_le_iff₀ (by positivity)]
  constructor <;> intro h <;> nlinarith

theorem linkSquare (x n : ℝ) : x*(n+1-x) ≤ ((n+1)/2)^2 := by
  nlinarith [sq_nonneg (2*x-n-1)]

end Bounds422

#print axioms Bounds422.twoBands
#print axioms Bounds422.bandWidth
#print axioms Bounds422.interpolationCost
#print axioms Bounds422.signalWindow
#print axioms Bounds422.linkSquare
