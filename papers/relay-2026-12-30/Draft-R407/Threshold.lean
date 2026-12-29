import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

namespace Hierarchy407

open Finset

theorem sumOfEdges (v : ℕ → ℝ) (n : ℕ) :
    ∑ i ∈ range n, (v (i+1)-v i)/2 = (v n-v 0)/2 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih]
    ring

theorem parentResponse (v : ℕ → ℝ) (j n : ℕ) (opp : v n = -v 0) :
    2 * (∑ i ∈ range j, (v (i+1)-v i)/2) -
      (∑ i ∈ range n, (v (i+1)-v i)/2) = v j := by
  rw [sumOfEdges, sumOfEdges, opp]
  ring

theorem strictlyDifferent (a b c d : ℝ)
    (ha : 0 < a) (hb : 0 < b) (hlt : b < a)
    (hc : a*c = 1) (hd : b*d = 1) : c < d := by
  have pos : 0 < d := by
    by_contra! h
    nlinarith [mul_nonpos_of_nonneg_of_nonpos hb.le h]
  by_contra! h
  nlinarith [mul_pos (sub_pos.mpr hlt) pos, mul_le_mul_of_nonneg_left h ha.le]

theorem rotationMargin (c η g e x z t w : ℝ)
    (hh : η - c = g) (gp : 0 < g) (gl : g ≤ 1)
    (eh : e = g^2/64) (xl : x ≤ e)
    (zl : 1-z ≤ e) (et : 2*t^2 = 1-(1-x)*z)
    (hu : η ≤ 1) (hl : 0 ≤ η)
    (hw : η*(1-e)^2 ≤ w) :
    0 < w-c-2*t ∧ 23*g/32 ≤ w-c-2*t := by
  have ep : 0 ≤ e := by rw [eh]; positivity
  have ex : e ≤ g/64 := by nlinarith
  have lo : (1-e)*(1-e) ≤ (1-x)*z :=
    mul_le_mul (by linarith) (by linarith) (by linarith) (by linarith)
  have ht : t ≤ g/8 := by
    by_contra! ht
    nlinarith [mul_pos (show 0 < t - g/8 by linarith)
      (show 0 < t + g/8 by linarith), sq_nonneg e]
  have hw' : η-2*e ≤ w := by
    nlinarith [mul_nonneg hl (sq_nonneg e), mul_le_mul_of_nonneg_right hu ep]
  constructor <;> linarith

theorem angularDerivative (c s t : ℝ) (unit : c^2+s^2=1) :
    4*(t*(2*t-2*t*(c^2-s^2))-4*(t^2-4*t*s*c+4*s^2)) =
      -16*(t*c-2*s)^2 := by
  have h := congrArg (fun y => 8*t^2*y) unit
  change 8*t^2*(c^2+s^2) = 8*t^2*1 at h
  linarith

theorem pairForcesUnital (s b : ℝ) 
    (circ : b^2+s^2=1)
    (late : ∀ ε : ℝ, 0 < ε → ∃ f : ℝ, 1-ε < f ∧ f ≤ (1+b)/2) : s=0 := by
  by_contra h
  have h1 : b < 1 := by
    have h2 := sq_pos_of_ne_zero h
    nlinarith
  obtain ⟨f,lo,hi⟩ := late ((1-b)/2) (by linarith)
  linarith

end Hierarchy407

#print axioms Hierarchy407.sumOfEdges
#print axioms Hierarchy407.parentResponse
#print axioms Hierarchy407.strictlyDifferent
#print axioms Hierarchy407.rotationMargin
#print axioms Hierarchy407.angularDerivative
#print axioms Hierarchy407.pairForcesUnital
