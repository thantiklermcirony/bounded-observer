import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace Register
open Finset
variable {S J : Type*} [Fintype S] [Fintype J]

theorem memory (w : S → J → ℝ) (e : ℝ)
    (test : ∀ s, 1-e ≤ ∑ j, w s j)
    (bessel : ∀ j, ∑ s, w s j ≤ 1) :
    (Fintype.card S : ℝ)*(1-e) ≤ (Fintype.card J : ℝ) := by
  calc
    _ = ∑ _ : S, (1-e) := by simp [mul_sub]
    _ ≤ ∑ s, ∑ j, w s j := sum_le_sum (fun s _ => test s)
    _ = ∑ j, ∑ s, w s j := sum_comm
    _ ≤ ∑ _ : J, (1:ℝ) := sum_le_sum (fun j _ => bessel j)
    _ = _ := by simp

theorem exact (w : S → J → ℝ) (e : ℝ)
    (test : ∀ s, 1-e ≤ ∑ j, w s j)
    (bessel : ∀ j, ∑ s, w s j ≤ 1)
    (small : Fintype.card S * e < 1) :
    Fintype.card S ≤ Fintype.card J := by
  have h := memory w e test bessel
  by_contra! r
  have v : (Fintype.card J : ℝ)+1 ≤ Fintype.card S := by
    exact_mod_cast (show Fintype.card J + 1 ≤ Fintype.card S by omega)
  linarith

theorem finiteCost (a : ℝ) (h : 0 ≤ a) (dt q delta : J → ℝ)
    (cap : ∀ j, delta j ≤ a*(dt j*q j)) (target : ℝ)
    (goal : target ≤ ∑ j, delta j) (pos : 0 < target) :
    target ≤ a * ∑ j, dt j * q j ∧ 0 < a := by
  have k : target ≤ a * ∑ j, dt j * q j := by
    rw [mul_sum]
    exact goal.trans (sum_le_sum (fun j _ => cap j))
  refine ⟨k,lt_of_le_of_ne h ?_⟩
  intro eq
  rw [← eq,zero_mul] at k
  linarith

end Register

#print axioms Register.memory
#print axioms Register.exact
#print axioms Register.finiteCost
