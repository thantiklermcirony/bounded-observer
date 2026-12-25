import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Module
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Frozen

theorem weighted {d y f t : ℝ} (h : y ≤ t) (g : t ≤ 1-f) :
    max d 0 * y - max (-d) 0 * (1-f) ≤ d*t ∧
    d*t ≤ max d 0 * (1-f) - max (-d) 0 * y := by
  rcases le_total 0 d with k|k
  · rw [max_eq_left k, max_eq_right (by linarith : -d ≤ 0)]
    constructor <;> nlinarith
  · rw [max_eq_right k, max_eq_left (by linarith : 0 ≤ -d)]
    constructor <;> nlinarith

/-- Failure of a lower limit for the minimum implies failure at a population minimizer. -/
theorem onlyOne {ι : Type*} (g l : ι → ℝ) (i : ι) (m : ℝ)
    (below : ∀ j, m ≤ l j) (best : ∀ j, g i ≤ g j)
    (fail : ∃ j, g j < m) : g i < l i := by
  obtain ⟨j,h⟩ := fail
  exact lt_of_le_of_lt (best j) (lt_of_lt_of_le h (below i))

/-- Any prespecified convex mixture bounds the gain over the better rule. -/
theorem mix {x y t : ℝ} (p : 0 ≤ t) (q : t ≤ 1) :
    min x y ≤ t*x+(1-t)*y := by
  rcases le_total x y with h|h
  · rw [min_eq_left h]
    nlinarith
  · rw [min_eq_right h]
    nlinarith

theorem ambiguous (d : ℝ) : (1:ℝ)/2 * (10+d) + (1-1/2) * (10-d) = 10 := by ring

end Frozen
#print axioms Frozen.weighted
#print axioms Frozen.onlyOne
#print axioms Frozen.mix
#print axioms Frozen.ambiguous
