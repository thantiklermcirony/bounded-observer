import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace Clock
noncomputable section

theorem scaled_error (a b e : ℝ) (he : 0 ≤ e) (hu : e < 1)
    (ha : |a-1| ≤ e) (hb : |b-1| ≤ e) :
    |a/b-1| ≤ (2*e)/(1-e) := by
  have pos : 0 < b := by linarith [(abs_le.mp hb).1]
  rw [show a/b-1 = (a-b)/b by field_simp, abs_div,abs_of_pos pos]
  have H : |a-b| ≤ 2*e := by
    rw [abs_le]
    constructor <;> linarith [(abs_le.mp hb).1,(abs_le.mp hb).2,(abs_le.mp ha).1,(abs_le.mp ha).2]
  rw [div_le_div_iff₀ pos (by linarith : 0 < 1-e)]
  exact mul_le_mul H (by linarith [(abs_le.mp hb).1]) (by linarith) (by linarith)

theorem simple_ratio (g f a b x y : ℝ) (hg : g ≠ 0) (hf : f ≠ 0)
    (ha : a ≠ 0) (hb : b ≠ 0) (hx : x ≠ 0) :
    ((g*a)*(f*b*y))/((f*a)*(g*b*x))=y/x := by
  field_simp

theorem double_ratio (g f a b z : ℝ) (hg : g ≠ 0) (hf : f ≠ 0)
    (ha : a ≠ 0) (hb : b ≠ 0) (hz : z ≠ 0) :
    (g*a)*(f*b)/((f*a)*(g*b/z)) = z := by
  field_simp

theorem endpoint_error (a b x y e : ℝ) (ha : |a-x| ≤ e) (hb : |b-y| ≤ e) :
    |(a-b)-(x-y)| ≤ 2*e := by
  rw [show (a-b)-(x-y)=(a-x)-(b-y) by ring]
  exact (abs_sub _ _).trans (by linarith)

theorem distinguish (a b c : ℝ) (ha : 1402/1000 ≤ a)
    (hb : 1718/1000 ≤ b) (hc : c ≤ 2017/1000) :
    c-b-a+1 < -(1/10) := by linarith

theorem overlap (a b p e f : ℝ) (h : |a-p| ≤ e) (k : |b-p| ≤ f) :
    |a-b| ≤ e+f := by
  rw [show a-b=(a-p)-(b-p) by ring]
  exact (abs_sub _ _).trans (add_le_add h k)

end
end Clock

#print axioms Clock.scaled_error
#print axioms Clock.simple_ratio
#print axioms Clock.double_ratio
#print axioms Clock.endpoint_error
#print axioms Clock.distinguish
#print axioms Clock.overlap
