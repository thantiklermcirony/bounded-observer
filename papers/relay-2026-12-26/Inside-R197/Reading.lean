import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Reading

theorem best {X Y L : ℝ} (hl : 0 ≤ L) (hx : L ≤ X) :
    (1+X)/(Y^2+(1+X)^2) ≤ 1/(1+L) := by
  have p : 0 < 1+X := by linarith
  have q : 0 < 1+L := by linarith
  rw [div_le_div_iff₀ (add_pos_of_nonneg_of_pos (sq_nonneg _) (pow_pos p 2)) q]
  nlinarith [mul_le_mul_of_nonneg_left hx p.le,sq_nonneg Y]

theorem mass {m t r w x : ℝ} (hm : 0 < m) (ht : 0 < t)
    (bound : r*w ≤ m*(m+t)*x) : r*w/(m*(m+t)) ≤ x :=
  (div_le_iff₀ (mul_pos hm (by linarith : 0 < m+t))).mpr (by linarith)

theorem curvature {a b c u v w x y z : ℝ}
    (affine : a-2*b+c=0) (l : |a-u| ≤ x) (m : |b-v| ≤ y) (r : |c-w| ≤ z) :
    |u-2*v+w| ≤ x+2*y+z := by
  rw [abs_le] at l m r ⊢
  constructor <;> linarith

theorem difference {a b c u v w x y z : ℝ}
    (affine : a-2*b+c=0) (l : |a-u| ≤ x) (m : |b-v| ≤ y) (r : |c-w| ≤ z)
    (required : x+2*y+z < |u-2*v+w|) : False :=
  (not_lt_of_ge (curvature affine l m r)) required

theorem drift {d e i j r H : ℝ} (eq : d = e + i - j)
    (peak : |e| ≤ r) (slope : |i-j| ≤ H*r) : |d| ≤ r*(1+H) := by
  rw [abs_le] at peak slope ⊢
  constructor <;> linarith

end Reading

#print axioms Reading.best
#print axioms Reading.mass
#print axioms Reading.curvature
#print axioms Reading.difference
#print axioms Reading.drift
