import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Exact scalar parts of the R563 threshold proof. The matrix, measure and
convergence hypotheses of the paper are not formalized by these statements. -/
namespace ThreeRecords

def rowProduct (c u : ℝ) : ℝ :=
  (150 - 44*c + 3*u)^2 - 16*(11 - 2*c)^2*u

theorem rowLoss (c u : ℝ) (hc : c ≤ 1) (hu : 0 ≤ u) (hv : u ≤ 25) :
    rowProduct c u + 435*u ≤ rowProduct c 0 := by
  have t : 0 ≤ (312*(1-c) + 64*(1-c)^2 + 9*(25-u))*u :=
    mul_nonneg (by nlinarith [sq_nonneg (1-c)]) hu
  unfold rowProduct
  linarith

def collision (a g : ℝ) : ℝ := -1 + 4*g + 24*max (a-g) 0

theorem collisionBound (a g : ℝ) (hg : 0 ≤ g) (hr : 4*g ≤ 1) :
    collision a g ≤ max (-1 + 24*a) 0 := by
  unfold collision
  by_cases h : 0 ≤ a-g
  · rw [max_eq_left h]
    exact le_trans (by linarith : -1 + 4*g + 24*(a-g) ≤ -1 + 24*a) (le_max_left _ _)
  · rw [max_eq_right (le_of_not_ge h)]
    exact le_trans (by linarith : -1 + 4*g + 24*0 ≤ 0) (le_max_right _ _)

theorem strictLoss (a g : ℝ) (hg : 0 ≤ g) (hr : 4*g < 1) (low : 24*a < 1) :
    collision a g < 0 := by
  unfold collision
  by_cases h : 0 ≤ a-g
  · rw [max_eq_left h]
    linarith
  · rw [max_eq_right (le_of_not_ge h)]
    linarith

theorem tripleSeparation (same upper test best : ℝ)
    (fifth : 6*test ≤ best) (strict : 4*upper + 2*same < 6*test) :
    4*upper + 2*same < best := by linarith

theorem thresholdWindow (low high best logTwo a : ℝ)
    (l : 0 < low) (b : low ≤ best) (h : best ≤ high)
    (defn : best*a = logTwo) (pos : 0 < logTwo) :
    low*a ≤ logTwo ∧ logTwo ≤ high*a := by
  have ap : 0 < a := by
    by_contra! q
    have := mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ best by linarith) q
    linarith
  exact ⟨by linarith [mul_le_mul_of_nonneg_right b ap.le],
         by linarith [mul_le_mul_of_nonneg_right h ap.le]⟩

end ThreeRecords
#print axioms ThreeRecords.rowLoss
#print axioms ThreeRecords.collisionBound
#print axioms ThreeRecords.strictLoss
#print axioms ThreeRecords.tripleSeparation
#print axioms ThreeRecords.thresholdWindow
