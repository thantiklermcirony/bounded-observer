import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Ramp425

theorem compareSquare (L e h : ℝ) (h0 : 0 ≤ L) (h1 : L ≤ 2*e+h) :
    L^2 ≤ 8*e^2+2*h^2 := by
  have a := mul_self_le_mul_self h0 h1
  nlinarith [sq_nonneg (2*e-h)]

theorem completing (err flux c : ℝ) (h : err + flux/4 ≤ c) :
    8*err+2*flux ≤ 8*c := by linarith

theorem sharper (q w a s : ℝ) (hw : 0 ≤ w) (ha : 0 ≤ a) (hs : 0 < s)
    (he : s^2 = 1+2*a^2) (hq : q ≤ 4*w*a^2/s) :
    q ≤ 3*w*a := by
  have h : 4*a ≤ 3*s := by nlinarith [sq_nonneg a]
  apply le_trans hq
  rw [div_le_iff₀ hs]
  nlinarith [mul_le_mul_of_nonneg_left h (mul_nonneg hw ha)]

theorem separation (x y low high : ℝ)
    (h1 : 0 ≤ low) (h2 : low ≤ 1) (h3 : 0 ≤ high) (h4 : high ≤ 1) :
    |((1-x)*low+x*high)-((1-y)*low+y*high)| ≤ |x-y| := by
  rw [show ((1-x)*low+x*high)-((1-y)*low+y*high)=(x-y)*(high-low) by ring, abs_mul]
  have h : |high-low| ≤ 1 := by rw [abs_le]; constructor <;> linarith
  exact mul_le_of_le_one_right (abs_nonneg _) h

theorem needContrast (l r : ℝ) (a : 1-l ≤ 0.44) (b : r ≤ 0.44) :
    0.12 ≤ l-r := by linarith

theorem needCrossing (x y : ℝ) (a : 0 ≤ x) (b : 0 ≤ y) (c : 0.12 ≤ |x-y|) :
    0.12 ≤ max x y := by
  exact c.trans (abs_le.mpr ⟨by linarith [le_max_right x y],
    by linarith [le_max_left x y]⟩)

theorem cost (u v e t w : ℝ) (a : u ≤ v + e) (b : e ≤ u/2) (c : 0 ≤ u)
    (h : v^2 ≤ 3*w*t) : u^2 ≤ 12*w*t := by
  have hs : u/2 ≤ v := by linarith
  nlinarith [mul_self_le_mul_self (by linarith : 0 ≤ u/2) hs]

theorem decision (x y : ℝ) (hx : 0.30 ≤ x) (hy : y ≤ 0.09) :
    31/50*(1-x) < 0.44 ∧ 19/50+31/50*y < 0.44 := by
  constructor <;> linarith
theorem squareAlternative (D m d C : ℝ) (h : D^2 ≤ C*(m+d^2*m^2)) :
    D^2 ≤ 2*C*m ∨ D^2 ≤ 2*C*d^2*m^2 := by
  by_cases hp : D^2 ≤ 2*C*m
  · exact Or.inl hp
  · right
    nlinarith

theorem combinedScale (D m d K : ℝ) (hD : 0 ≤ D) (hd : 0 ≤ d)
    (hm : 0 ≤ m) (hK : 0 ≤ K)
    (alt : D^2 ≤ K*m ∨ D ≤ K*d*m) :
    D^2/(1+d*D) ≤ K*m := by
  rw [div_le_iff₀ (by positivity)]
  rcases alt with h|h
  · have : 0 ≤ K*m*d*D := by positivity
    nlinarith
  · have := mul_le_mul_of_nonneg_right h hD
    nlinarith [mul_nonneg hK hm]

theorem limitingMargin (κ v b : ℝ) (hk : 0 ≤ κ)
    (low : 0.04 ≤ v) : -b ≤ κ*v-(0.01*κ+b) := by nlinarith

theorem limitingMarginHigh (κ v b : ℝ) (hk : 0 ≤ κ)
    (high : v ≤ 0.0041) : κ*v-(0.01*κ+b) ≤ -b := by nlinarith

end Ramp425

#print axioms Ramp425.compareSquare
#print axioms Ramp425.completing
#print axioms Ramp425.sharper
#print axioms Ramp425.separation
#print axioms Ramp425.needContrast
#print axioms Ramp425.needCrossing
#print axioms Ramp425.cost
#print axioms Ramp425.decision
#print axioms Ramp425.squareAlternative
#print axioms Ramp425.combinedScale
#print axioms Ramp425.limitingMargin
#print axioms Ramp425.limitingMarginHigh
