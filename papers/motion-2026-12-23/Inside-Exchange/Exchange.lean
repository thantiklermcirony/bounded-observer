import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Basic.Real.Basic

namespace Exchange

-- Count differences between two strings of four copies of each of three modes.
theorem small (a x y z : ℤ) (design : a = 7 ∨ a = 9)
    (balance : a*x + 6*y + 4*z = 0) (touch : |x| + |y| + |z| ≤ 4) :
    x = 0 ∧ y = 0 ∧ z = 0 := by
  have hx := le_abs_self x
  have hy := le_abs_self y
  have hz := le_abs_self z
  have hx' := neg_le_abs x
  have hy' := neg_le_abs y
  have hz' := neg_le_abs z
  have h : x = -4 ∨ x = -2 ∨ x = 0 ∨ x = 2 ∨ x = 4 := by
    rcases design with rfl | rfl <;> omega
  rcases h with rfl | rfl | rfl | rfl | rfl <;> omega

theorem threshold (x y z : ℤ) (balance : 7*x + 6*y + 4*z = 0)
    (touch : |x| + |y| + |z| ≤ 5) (change : x ≠ 0) :
    (x = 2 ∧ y = -1 ∧ z = -2) ∨ (x = -2 ∧ y = 1 ∧ z = 2) := by
  have hx := le_abs_self x
  have hy := le_abs_self y
  have hz := le_abs_self z
  have hx' := neg_le_abs x
  have hy' := neg_le_abs y
  have hz' := neg_le_abs z
  omega

theorem odd (x y z : ℤ) (balance : 7*x + 6*y + 4*z = 31)
    (hx : 0 ≤ x ∧ x ≤ 4) : x = 1 ∨ x = 3 := by omega

theorem twoSteps : 7 = 4 + 3 ∧ 7 + 3 = 6 + 4 := by decide
theorem threeSteps : 7 = 4 + 3 ∧ 3 + 3 = 6 := by decide

-- A binary helper can have at most one occupation change at a fixed gap
-- if its flip can be accompanied by at most two clock flips.
theorem uniqueMove (a x y z u v w : ℤ) (design : a = 7 ∨ a = 9)
    (left : |x| + |y| + |z| ≤ 2) (right : |u| + |v| + |w| ≤ 2)
    (h : a*x + 6*y + 4*z = a*u + 6*v + 4*w) : x = u ∧ y = v ∧ z = w := by
  have same : a*(x-u)+6*(y-v)+4*(z-w) = 0 := by rw [mul_sub]; omega
  have bound : |x-u| + |y-v| + |z-w| ≤ 4 := by
    have hi := abs_sub_le x 0 u
    have hj := abs_sub_le y 0 v
    have hk := abs_sub_le z 0 w
    simp only [sub_zero, zero_sub, abs_neg] at hi hj hk
    omega
  obtain ⟨h₁,h₂,h₃⟩ := small a (x-u) (y-v) (z-w) design same bound
  omega

-- Effective diagonal density bound after resolving the two occupation counts.
theorem flatCap {r t x y score : ℝ} (hr : 0 < r)
    (part1 : r*x ≤ 4*16*t) (part2 : r*y ≤ 6*8*t)
    (total : 112*score ≤ x+y) : score ≤ t/r := by
  apply (le_div_iff₀ hr).mpr
  nlinarith [mul_le_mul_of_nonneg_left total hr.le]

theorem hitCost (hit pass err : ℝ) (hp : pass ≤ 1/2)
    (hu : hit ≤ pass + err) (hs : 5/7 ≤ hit) : 3/14 ≤ err := by linarith

theorem partialSwap (q e : ℝ) (hq : q < 1) (he : 0 ≤ e) (hh : e ≤ 1-q) :
    ∃ t : ℝ, 0 ≤ t ∧ t ≤ 1 ∧ q + (1-q)*t = q + e := by
  have pos : 0 < 1-q := by linarith
  exact ⟨e/(1-q), div_nonneg he pos.le, (div_le_one pos).mpr hh,
    by rw [mul_div_cancel₀ _ pos.ne']⟩

-- If the good amplitude splits into a bounded diagonal part and a transfer part,
-- the latter has positive squared norm whenever the score exceeds the cap.
theorem protectedHit (hit cap cross a b : ℝ)
    (ha : a ^ 2 ≤ cap) (hb : b ^ 2 ≤ cross) (ht : hit ≤ (a+b)^2)
    (h0 : cross = 0) : hit ≤ cap := by
  have h : b = 0 := by nlinarith [sq_nonneg b]
  exact ht.trans (by simpa [h] using ha)

theorem transferFloor (a b : ℝ) (ha : a ^ 2 ≤ 1/2) (hb : 0 ≤ b)
    (h : (5:ℝ)/7 ≤ (a+b)^2) : (19:ℝ)/1000 < b^2 := by
  by_contra! hh
  have ha' : a ≤ 7072/10000 := by nlinarith
  have hb' : b ≤ 1379/10000 := by nlinarith
  nlinarith [mul_nonneg (sub_nonneg.mpr ha') hb,
    mul_le_mul_of_nonneg_left hb' (show (0:ℝ) ≤ 7072/10000 by norm_num)]

theorem scores :
    (45:ℚ)/128 < 23/64 ∧ (45:ℚ)/128 + 7/128*(5/7-1/2) = 93/256 ∧
    (93:ℚ)/256 > 23/64 ∧ (5:ℚ)/7 - 1/2 = 3/14 := by norm_num

-- Reduction from a bound on the retained amplitude to a trace distance
-- estimate. 'escaped' bounds the mass in the discarded helper sector.
theorem timingCost {d escaped deviation variance dt : ℝ}
    (hd : 2*d ≤ 2*deviation + escaped)
    (ha : 2*deviation ≤ variance*dt^2)
    (he : escaped ≤ variance*dt^2) :
    d ≤ variance*dt^2 := by linarith

theorem timingMargin {q dt : ℝ} (he : (5:ℝ)/7 - q ≤ 27/12*dt^2)
    (ht : dt^2 < 2/21) : 1/2 < q := by linarith

theorem timingExample : (5:ℚ)/7 - 27/12*(3/10)^2 = 1433/2800 ∧
    (1433:ℚ)/2800 > 1/2 := by norm_num

end Exchange

#print axioms Exchange.small
#print axioms Exchange.threshold
#print axioms Exchange.odd
#print axioms Exchange.twoSteps
#print axioms Exchange.threeSteps
#print axioms Exchange.uniqueMove
#print axioms Exchange.flatCap
#print axioms Exchange.hitCost
#print axioms Exchange.partialSwap
#print axioms Exchange.protectedHit
#print axioms Exchange.transferFloor
#print axioms Exchange.scores
#print axioms Exchange.timingCost
#print axioms Exchange.timingMargin
#print axioms Exchange.timingExample
