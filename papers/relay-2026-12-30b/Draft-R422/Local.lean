import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.InnerProductSpace.Basic

namespace Local422

theorem supportBound (s k m n : ℕ) (hs : s ≤ m) (hk : k ≤ m+1) :
    s+n*(k-1) ≤ (n+1)*m := by
  have h : k-1 ≤ m := by omega
  nlinarith [Nat.mul_le_mul_left n h]

theorem initialDifference (p a b : ℝ) :
    |a-b|/2 ≤ max |p-a| |p-b| := by
  have h := abs_sub_le a p b
  rw [abs_sub_comm a p] at h
  linarith [le_max_left |p-a| |p-b|,le_max_right |p-a| |p-b|]

theorem propagate (earlier later rem budget scale : ℝ)
    (h : earlier ≤ scale*later+rem)
    (e : budget ≤ earlier) (r : rem ≤ budget/2)
    (s : 0 < scale) :
    budget/(2*scale) ≤ later := by
  rw [div_le_iff₀ (by positivity : 0 < 2*scale)]
  linarith

theorem constantCeiling (a b : ℝ) (x : ℝ)
    (l : a ≤ x) (u : x ≤ b) :
    |x-(a+b)/2| ≤ (b-a)/2 := by
  rw [abs_le]
  constructor <;> linarith

end Local422

#print axioms Local422.supportBound
#print axioms Local422.initialDifference
#print axioms Local422.propagate
#print axioms Local422.constantCeiling
