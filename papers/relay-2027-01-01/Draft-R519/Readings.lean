import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.LinearAlgebra.SesquilinearForm.Basic
import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.LinearAlgebra.Prod
import Mathlib.Tactic.Group

namespace Inside519.Readings

/-- The computed return defect estimates the commutator norm.
The interval restriction comes from the lift trace. -/
theorem defect (z : ℝ) (hl : -1/2 ≤ z) (hu : z ≤ 1) :
    1-z^2 ≤ 2*(1-z) ∧ 2*(1-z) ≤ 4*(1-z^2) := by
  constructor
  · linarith [sq_nonneg (1-z)]
  · nlinarith [mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr hl)]

/-- Coordinates are squared lengths along the bisectors and the normal. -/
theorem axes (u v w : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) (hw : 0 ≤ w) :
    2*(u+v+w) ≤ 2*u + 4*v + 6*w ∧ 2*u + 4*v + 6*w ≤ 6*(u+v+w) := by
  constructor <;> linarith

theorem support (z t u v w : ℝ) (hz : -1/2 ≤ z) (hz' : z ≤ 1)
    (ht : -1/2 ≤ t) (ht' : t ≤ 1) (hu : 0 ≤ u) (hv : 0 ≤ v) (hw : 0 ≤ w)
    (h : 2*(1-z) + 2*(1-t) = 2*u + 4*v + 6*w) :
    (2-z^2-t^2)/6 ≤ u+v+w ∧ u+v+w ≤ 2*(2-z^2-t^2) := by
  obtain ⟨a,b⟩ := defect z hz hz'
  obtain ⟨c,d⟩ := defect t ht ht'
  obtain ⟨e,k⟩ := axes u v w hu hv hw
  constructor <;> linarith

theorem polar (x : ℝ) (h : 0 ≤ x) (k : x ≤ 1) : (1-x)^2 ≤ 1-x^2 := by
  nlinarith

/-- The two signs of the trace of the square must be separated. -/
theorem branch (m v : ℝ) (h : 2*v ≤ 1+m) (good : m^2 < (2*v-1)^2) :
    2*v < 1 := by
  by_contra! e
  nlinarith [mul_nonneg (sub_nonneg.mpr (show 2*v - 1 ≤ m by linarith))
    (show 0 ≤ m + (2*v - 1) by linarith)]

theorem chord (t : ℝ) (lo : -1/2 ≤ t) (hi : t ≤ 1) :
    2*t^2 ≤ 1+t := by
  nlinarith

/-- The error interval controls the strict decision, given exact returns. -/
theorem pass (u v x y e : ℝ) (uLo : x-e ≤ u) (vHi : v ≤ y+e)
    (gap : 1/20 + 2*e < x-y) : 1/20 < u-v := by
  linarith

end Inside519.Readings

#print axioms Inside519.Readings.defect
#print axioms Inside519.Readings.axes
#print axioms Inside519.Readings.support
#print axioms Inside519.Readings.polar
#print axioms Inside519.Readings.branch
#print axioms Inside519.Readings.chord
#print axioms Inside519.Readings.pass
