import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/- Algebra and comparison steps. Operator convergence is in README.md. -/
namespace Curvature

theorem removes_time (x y z b t : ℝ) :
    (z-b-2*t)-2*(y-b-t)+(x-b)=z-2*y+x := by ring

theorem bent_gap (x y z r : ℝ)
    (a : y^2-x^2=r) (b : z^2-y^2=r) :
    (z-2*y+x)*(z+y)*(y+x)=r*(x-z) := by
  linear_combination -(z+y)*a+(y+x)*b

theorem lower_gap (x y z : ℝ) (a : x < y) (b : y < z)
    (p : 0 < x) (h : z^2-y^2=y^2-x^2) :
    z-y < y-x := by
  have e := bent_gap x y z (y^2-x^2) rfl h
  have r : 0 < y^2-x^2 := by nlinarith
  have d : (z-2*y+x)*(z+y)*(y+x) < 0 := by
    rw [e]
    exact mul_neg_of_pos_of_neg r (by linarith)
  by_contra k
  have w : 0 ≤ (z-2*y+x)*(z+y)*(y+x) :=
    mul_nonneg (mul_nonneg (by linarith) (by linarith)) (by linarith)
  exact (not_lt.mpr w) d

theorem form_identity (x d a w m : ℝ)
    (h : x^2=d^2+a+2*d*w*m) :
    2*d*(x-d-w*m)=a-(x-d)^2 := by linear_combination h

theorem mixed_control (a b c d : ℝ) :
    2*(a*b+c*d) ≤ a^2+b^2+c^2+d^2 := by
  nlinarith [sq_nonneg (a-b),sq_nonneg (c-d)]

theorem same_boundary (d : ℝ) (p : 0 < d) :
    (1-1/d=2/3) ↔ (d=3) := by
  constructor
  · intro h
    have t : 1/d=1/3 := by linarith
    have r := (div_eq_iff (ne_of_gt p)).mp t
    linarith
  · rintro rfl
    norm_num

theorem power_test (β w : ℝ) (h : 2*β=1-w) :
    (2-3*β < 0 ∧ 0 ≤ 1-β) ↔ (-1 ≤ w ∧ w < -1/3) := by
  constructor <;> rintro ⟨a,b⟩ <;> constructor <;> linarith

#print axioms removes_time
#print axioms bent_gap
#print axioms lower_gap
#print axioms form_identity
#print axioms mixed_control
#print axioms same_boundary
#print axioms power_test
end Curvature
