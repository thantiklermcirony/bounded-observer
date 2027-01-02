import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar part of the four-block argument. The physical distance bounds
and the reduction through a quantum instrument are on paper. -/
namespace PrefixTest
open Finset

/-- The chance of output j on input j is tail j j minus tail j (j+1).
The only coupling used is the one-sided difference on the separating tail. -/
theorem tail_bound (K : ℕ) (s : ℝ) (tail : ℕ → ℕ → ℝ)
    (first : tail 0 0 ≤ 1)
    (adj : ∀ j, j < K → tail (j+1) (j+1) - tail j (j+1) ≤ s) :
    (∑ j ∈ range (K+1), (tail j j - tail j (j+1))) + tail K (K+1)
      ≤ 1 + K*s := by
  induction K with
  | zero => simp; linarith
  | succ K ih =>
    have prev := ih (fun j hj => adj j (by omega))
    have next := adj K (by omega)
    rw [sum_range_succ, Nat.cast_succ]
    linarith

theorem chance (K : ℕ) (s : ℝ) (tail : ℕ → ℕ → ℝ)
    (first : tail 0 0 ≤ 1)
    (last : 0 ≤ tail K (K+1))
    (adj : ∀ j, j < K → tail (j+1) (j+1) - tail j (j+1) ≤ s) :
    (∑ j ∈ range (K+1), (tail j j - tail j (j+1))) / (K+1 : ℝ)
      ≤ (1 + K*s) / (K+1 : ℝ) := by
  have b := tail_bound K s tail first adj
  exact div_le_div_of_nonneg_right (by linarith) (by positivity)

/-- Sub-POVM trace budget gives a dimension bound once each success term
is dominated by the trace of its corresponding effect. -/
theorem readout_budget {α : Type*} [Fintype α] (success weight : α → ℝ)
    (p d : ℝ) (worst : ∀ x, p ≤ success x)
    (local_bound : ∀ x, success x ≤ weight x) (budget : ∑ x, weight x ≤ d) :
    Fintype.card α * p ≤ d := by
  calc
    _ = ∑ _x : α, p := by simp
    _ ≤ ∑ x, weight x := sum_le_sum fun x _ => (worst x).trans (local_bound x)
    _ ≤ _ := budget

/-- Contributions of the two edge outcomes and K-1 interior outcomes. -/
theorem attained (K : ℕ) (s : ℝ) :
    2 * ((1+s)/2) + ((K : ℝ)-1)*s = 1 + K*s := by ring

end PrefixTest

#print axioms PrefixTest.tail_bound
#print axioms PrefixTest.chance
#print axioms PrefixTest.readout_budget
#print axioms PrefixTest.attained
