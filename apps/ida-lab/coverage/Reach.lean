import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Reach
noncomputable section

-- x and y are the counts assigned to each action in one eligible group.
-- a and b are the gains over two fixed policies.
theorem group (a b x y : ℝ) (ha : a ≤ x) (hb : b ≤ y) :
    min a b ≤ min x y := min_le_min ha hb

theorem half (a b x y : ℝ) (ha : a ≤ x) (hb : b ≤ y) :
    2 * min a b ≤ x+y := by
  linarith [min_le_left a b, min_le_right a b]

theorem gainLimit (a b c : ℝ) :
    a - max b c = min (a-b) (a-c) := by
  rcases le_total b c with h|h
  · rw [max_eq_right h,min_eq_right (by linarith : a-c ≤ a-b)]
  · rw [max_eq_left h,min_eq_left (by linarith : a-b ≤ a-c)]

theorem sharper (a b : ℕ) : min a b ≤ (a+b)/2 := by omega

theorem refine (a b c d : ℕ) :
    min a b + min c d ≤ min (a+c) (b+d) := by omega

theorem oddLoss (x y : ℕ) (h : x+y = 23) : min x y ≤ 11 := by omega

theorem roster (a b c d e f : ℕ)
    (ha : a ≤ 1/2) (hb : b ≤ 16/2) (hc : c ≤ 1/2)
    (hd : d ≤ 2/2) (he : e ≤ 2/2) (hf : f ≤ 1/2) :
    10 * (a+b+c+d+e+f) < 109 := by omega

theorem margin (p t h : ℝ) (hp : 2*(t+h) ≤ p) (ht : 1/10 ≤ t) :
    1/5 + 2*h ≤ p := by linarith

-- A signed outcome in [-1,1] is not covered without rescaling.
theorem rangeCost (l u a b x y : ℝ) (ha : a ≤ (u-l)*x) (hb : b ≤ (u-l)*y) :
    2 * min a b ≤ (u-l)*(x+y) := by
  linarith [min_le_left a b,min_le_right a b]

end
end Reach

#print axioms Reach.group
#print axioms Reach.half
#print axioms Reach.gainLimit
#print axioms Reach.sharper
#print axioms Reach.refine
#print axioms Reach.oddLoss
#print axioms Reach.roster
#print axioms Reach.margin
#print axioms Reach.rangeCost
