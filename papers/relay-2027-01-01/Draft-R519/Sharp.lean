import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.LinearAlgebra.SesquilinearForm.Basic
import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.LinearAlgebra.Prod
import Mathlib.Tactic.Group

namespace Inside519.Sharp

theorem ellipse (a b t : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : a+b ≤ 1)
    (ht : t^2 ≤ 2*a*b) :
    (-1/2+a+b/2+t)^2 + (-1/2+a+b/2-t)^2 ≤ 8/7 := by
  linarith only [ht, mul_nonneg (show 0 ≤ 1-b-a by linarith)
    (show 0 ≤ 2*a+4*b by linarith), sq_nonneg (7*b-3)]

theorem segment (w z : ℝ) (hw : 0 ≤ w) (hu : w ≤ 1) :
    w*(1-z^2) ≤ 1-(1-w+w*z)^2 := by
  linarith only [mul_nonneg (mul_nonneg hw (sub_nonneg.mpr hu)) (sq_nonneg (1-z))]

theorem weight (a b t w z y : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : a+b ≤ 1)
    (ht : t^2 ≤ 2*a*b) (hw : 0 ≤ w) (hu : w ≤ 1)
    (hz : z = 1-w+w*(-1/2+a+b/2+t)) (hy : y = 1-w+w*(-1/2+a+b/2-t)) :
    w ≤ (7/6)*(2-z^2-y^2) := by
  rw [hz, hy]
  linarith only [mul_le_mul_of_nonneg_left (ellipse a b t ha hb hab ht) hw,
    segment w (-1/2+a+b/2+t) hw hu, segment w (-1/2+a+b/2-t) hw hu]

theorem attained (t : ℝ) (h : t^2 = 24/49) :
    2-(2/7+t)^2-(2/7-t)^2 = 6/7 := by
  linarith

end Inside519.Sharp

#print axioms Inside519.Sharp.ellipse
#print axioms Inside519.Sharp.segment
#print axioms Inside519.Sharp.weight
#print axioms Inside519.Sharp.attained
