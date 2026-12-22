import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

open Finset
namespace Swap

theorem pair_choices (b t : ℕ) : b*t+1 ≤ (b+1)^t := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [pow_succ]
    apply le_trans _ (Nat.mul_le_mul_right (b+1) ih)
    nlinarith [Nat.zero_le (b*t*b)]

theorem choice_product {ι : Type} (s : Finset ι) (b : ℕ) (t : ι → ℕ) :
    ∏ i ∈ s, (b*t i+1) ≤ (b+1)^(∑ i ∈ s, t i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s h ih =>
    rw [prod_insert h,sum_insert h,pow_add]
    exact Nat.mul_le_mul (pair_choices _ _) ih

theorem width_count {α β ι : Type} [Fintype α] [Fintype β] (s : Finset ι)
    (f : α → β) (sep : Function.Injective f) (b K : ℕ) (t : ι → ℕ)
    (size : Fintype.card β ≤ ∏ i ∈ s, (b*t i+1))
    (degree : ∑ i ∈ s, t i ≤ K) :
    Fintype.card α ≤ (b+1)^K := by
  apply le_trans (Fintype.card_le_of_injective f sep)
  apply le_trans size
  apply le_trans (choice_product s b t)
  exact Nat.pow_le_pow_right (by omega) degree

theorem block_size (k d j m : ℕ) (h : j ≤ m) :
    d*j*k + k*(m-j)*d = m*(d*k) := by
  have eq : m = m-j+j := by omega
  calc
    _ = (m-j+j)*(d*k) := by ring
    _ = _ := congrArg (fun x => x*(d*k)) eq.symm

end Swap
#print axioms Swap.pair_choices
#print axioms Swap.choice_product
#print axioms Swap.width_count
#print axioms Swap.block_size
