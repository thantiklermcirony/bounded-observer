import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace ReturnChoice
noncomputable section

/-- Workload saving on a fixed row from selectively withholding the cue. -/
theorem savingBound (none nextCue : ℝ) (offer : Bool) :
    nextCue - (if offer then nextCue else none) ≤ max (nextCue - none) 0 := by
  cases offer
  · exact le_max_left _ _
  · simp

/-- The saving bound is sharp with hindsight. -/
theorem bestAfter (none nextCue : ℝ) :
    nextCue - min nextCue none = max (nextCue - none) 0 := by
  rcases le_total nextCue none with h|h
  · rw [min_eq_left h, max_eq_right (sub_nonpos.mpr h), sub_self]
  · rw [min_eq_right h, max_eq_left (sub_nonneg.mpr h)]

/-- Quadratic witness for a tie or a loss on either of two outcomes. -/
theorem oneMiss (a b : ℝ) (h : a ≤ b ∨ a ≤ -b) :
    481*(43/20:ℝ)^2 ≤ 50*(13*(a-43/20)^2+37*b^2) := by
  rcases h with h|h
  · nlinarith [sq_nonneg (13*(a-43/20)+37*b), sq_nonneg (a-b)]
  · nlinarith [sq_nonneg (13*(a-43/20)-37*b), sq_nonneg (a+b)]

/-- Upper bound from the rounded correlation box. -/
theorem costBox (s d r : ℝ) (h : 1.65 ≤ s) (k : s ≤ 1.67)
    (u : -0.03 ≤ d) (v : d ≤ 0.03) (hr : 0.905 ≤ r) :
    13*(1+r+s^2/2-2*(43/20)*s+(43/20)^2)+37*(1-r+d^2/2)
      ≤ 13*(0.79375:ℝ)+37*0.09545 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr k),
             mul_nonneg (sub_nonneg.mpr u) (sub_nonneg.mpr v)]

/-- Fewer than 195 unsuccessful ordered cross-group comparisons. -/
theorem failedPairs (f : ℕ) (q : ℝ)
    (hb : q ≤ 13*(0.79375:ℝ)+37*0.09545)
    (hc : (f:ℝ)*481*(43/20:ℝ)^2 ≤ 625*50*q) :
    f < 195 := by
  by_contra h
  have h' : (195:ℝ) ≤ (f:ℝ) := by exact_mod_cast le_of_not_gt h
  linarith

theorem roster (a b : ℝ) (total : a+b = 58) :
    a*b ≤ 841 ∧ a*b < 2*431 := by
  constructor <;> nlinarith [sq_nonneg (a-b), congrArg (fun x : ℝ => x^2) total]

end
end ReturnChoice

#print axioms ReturnChoice.savingBound
#print axioms ReturnChoice.bestAfter
#print axioms ReturnChoice.oneMiss
#print axioms ReturnChoice.costBox
#print axioms ReturnChoice.failedPairs
#print axioms ReturnChoice.roster
