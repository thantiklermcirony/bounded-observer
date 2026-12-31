import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

namespace Inside539.Sectors

theorem envelope (y : ℝ) (a : 0 ≤ y) (b : y ≤ 1/2) :
    9 ≤ 1 + 8/(1+(1-y)^2+y^2) + 4/(1+2*y^2) := by
  have p : 0 < 1+(1-y)^2+y^2 := by positivity
  have q : 0 < 1+2*y^2 := by positivity
  have r : 0 ≤ y*(1-2*y)*(1-y+2*y^2) :=
    mul_nonneg (mul_nonneg a (by linarith)) (by nlinarith)
  field_simp
  linarith only [r]

theorem collision (W P off : ℝ) (lo : 9 ≤ W) (other : 0 ≤ off)
    (purity : W^2 * P + off = W) : P ≤ 1/9 := by
  apply le_of_mul_le_mul_left _ (show 0 < W^2 by nlinarith)
  nlinarith only [purity,other,lo]

theorem count (N P : ℝ) (nn : 0 ≤ N) (cap : P ≤ 1/9)
    (mass : 1 ≤ N*P) : 9 ≤ N := by
  nlinarith

theorem robustness (e : ℝ) (he : 0 ≤ e)
    (rate : 1/8 ≤ (1+e)^2/9 + e^2) : 1/20 ≤ e := by
  by_contra! h
  nlinarith only [rate, mul_pos (sub_pos.mpr h) (show 0 < 1/4+e by linarith)]

end Inside539.Sectors

#print axioms Inside539.Sectors.envelope
#print axioms Inside539.Sectors.collision
#print axioms Inside539.Sectors.count
#print axioms Inside539.Sectors.robustness
