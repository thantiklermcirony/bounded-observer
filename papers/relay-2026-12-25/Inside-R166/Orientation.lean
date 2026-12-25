import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Basic.Real.Basic

namespace Orientation

noncomputable def reading (a : ℝ) := (1-2*a)^2

theorem difference (a b : ℝ) :
    reading b - reading a = 4*(a-b)*(1-a-b) := by
  unfold reading
  ring

theorem order {a b : ℝ} (other : a+b<1) :
    reading a < reading b ↔ b < a := by
  have h : 0 < 1-a-b := by linarith
  rw [← sub_pos, difference,mul_pos_iff_of_pos_right h,
    mul_pos_iff_of_pos_left (by norm_num : (0:ℝ)<4),sub_pos]

theorem exclude {a b c d : ℝ} (other : a+b<1) (more : b<a)
    (rest : c+d<1) (mirror : c≤d)
    (same : reading a = reading c) (equal : reading b = reading d) : False := by
  have h := (order other).mpr more
  rw [same,equal] at h
  exact (not_lt_of_ge mirror) ((order rest).mp h)

theorem robust {a b x y e : ℝ}
    (first : x ≤ reading a + e) (second : reading b ≤ y + e)
    (gap : 2*e < 4*(a-b)*(1-a-b)) : x<y := by
  rw [← difference] at gap
  linarith

noncomputable def mixed (d p : ℝ) := (1-2*p)*(1-2/d)

theorem mixedInjective {d p q : ℝ} (hd : 2<d) (e : mixed d p = mixed d q) : p=q := by
  have pos : (0:ℝ) < d := by linarith
  have h : (0:ℝ) < 1-2/d := sub_pos.mpr ((div_lt_iff₀ pos).mpr (by linarith))
  have eq := mul_right_cancel₀ h.ne' e
  linarith

noncomputable def test (t : ℝ) := 3/4*((1+t)/2)^2
noncomputable def ceiling (t : ℝ) := ((1+t)/2)^2

theorem thermalGap (t : ℝ) : test t - test (-t) = 3*t/4 := by
  unfold test
  ring

theorem fullGap (t : ℝ) : ceiling t - ceiling (-t) = t := by
  unfold ceiling
  ring

theorem exampleValues :
    test (4/5) = 243/400 ∧ test (-(4/5)) = 3/400 ∧ test 0 = 3/16 ∧
    ceiling (4/5) = 81/100 ∧ ceiling (-(4/5)) = 1/100 := by
  norm_num [test,ceiling]

theorem combined (a b c d : ℝ) :
    (a^2+b^2)*(c^2+d^2) - (a*c+b*d)^2 = (a*d-b*c)^2 := by
  ring

theorem lock {a b : ℝ} (u : a ≠ 0) (v : b ≠ 0) :
    (a+b)^2 ≠ (a-b)^2 := by
  intro h
  have e : 4*(a*b) = 0 := by
    rw [show 4*(a*b) = (a+b)^2 - (a-b)^2 by ring,h,sub_self]
  exact mul_ne_zero (by norm_num : (4:ℝ)≠0) (mul_ne_zero u v) e

end Orientation
#print axioms Orientation.difference
#print axioms Orientation.order
#print axioms Orientation.exclude
#print axioms Orientation.robust
#print axioms Orientation.mixedInjective
#print axioms Orientation.thermalGap
#print axioms Orientation.fullGap
#print axioms Orientation.exampleValues
#print axioms Orientation.combined
#print axioms Orientation.lock
