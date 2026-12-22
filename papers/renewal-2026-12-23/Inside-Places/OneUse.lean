import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace OneUse

theorem blocks {c s u v : ℝ} (hc : 0 < c)
    (a : c + s*u = 0) (b : c + s*v = 0) (d : c+s*(u*v)=0)
    (hs : 0 ≤ s) : False := by
  have k : s ≠ 0 := by intro e; rw [e] at a; linarith
  have eq : u = v := mul_left_cancel₀ k (by linarith : s*u=s*v)
  rw [← eq] at d
  nlinarith [mul_nonneg hs (mul_self_nonneg u)]

theorem orthogonal {x y t u v : ℝ} (h : x^2+y^2=1) (p : t*y^2= -(x^2))
    (q : u^2+v^2=1) : x^2+y^2*t=0 ∧ (x*u+y*v)^2+(y*u-x*v)^2=1 := by
  constructor
  · linarith
  · calc
      _ = (x^2+y^2)*(u^2+v^2) := by ring
      _ = 1 := by rw [h,q]; norm_num

theorem bias {r : ℝ} (hr : 0 < r) :
    ((r-1)/(r+1))^2 + (4*r)/(r+1)^2 = 1 := by
  have hp : r+1 ≠ 0 := by linarith
  field_simp
  ring

theorem envelope {r : ℝ} (hr : 0 < r) :
    ((r - 1/r)/(r + 1/r)) =
      (2*((r-1)/(r+1)))/(1+((r-1)/(r+1))^2) := by
  have a : r + 1/r ≠ 0 := by positivity
  have b : r + 1 ≠ 0 := by linarith
  have c : 1+((r-1)/(r+1))^2 ≠ 0 := by positivity
  field_simp
  ring

theorem aligned {r t : ℝ} (hr : 0 < r) (ht : 0 < t) :
    (r*t-1)/(r*t+1) * (1 + (r-1)/(r+1)*((t-1)/(t+1))) =
    (r-1)/(r+1) + (t-1)/(t+1) := by
  have a : r*t+1 ≠ 0 := by positivity
  have b : r + 1 ≠ 0 := by linarith
  have c : t + 1 ≠ 0 := by linarith
  field_simp
  ring

end OneUse

#print axioms OneUse.blocks
#print axioms OneUse.orthogonal
#print axioms OneUse.bias
#print axioms OneUse.envelope
#print axioms OneUse.aligned
