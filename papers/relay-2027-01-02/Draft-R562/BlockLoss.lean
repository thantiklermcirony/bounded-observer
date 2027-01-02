import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Integer multiplicity counts for a unital inclusion of matrix algebras.
The operator representation and quantum interpretation are in the paper. -/
namespace BlockLoss
open Finset
variable {I J : Type*} [Fintype I] [Fintype J]

theorem accounting (a : I → ℤ) (b : J → ℤ) (r : I → J → ℤ)
    (dim : ∀ i, a i = ∑ j, r i j * b j) :
    (∑ i, (a i - 1)) - (∑ j, (b j - 1)) =
    (∑ i, ((∑ j, r i j) - 1)) +
    ∑ j, ((∑ i, r i j) - 1) * (b j - 1) := by
  have row (i : I) : a i - 1 = ((∑ j, r i j) - 1) + ∑ j, r i j * (b j - 1) := by
    simp only [dim, mul_sub, mul_one, sum_sub_distrib]
    ring
  simp_rw [row]
  rw [sum_add_distrib, sum_comm (f := fun i j => r i j * (b j - 1))]
  simp only [sub_mul, one_mul, sum_mul, sum_sub_distrib]
  ring

theorem no_loss (a : I → ℤ) (b : J → ℤ) (r : I → J → ℤ)
    (dim : ∀ i, a i = ∑ j, r i j * b j)
    (size : ∀ j, 1 ≤ b j)
    (rows : ∀ i, 1 ≤ ∑ j, r i j)
    (cols : ∀ j, 1 ≤ ∑ i, r i j)
    (plateau : (∑ i, (a i - 1)) ≤ ∑ j, (b j - 1)) :
    (∀ i, (∑ j, r i j) = 1) ∧ (∀ j, 1 < b j → (∑ i, r i j) = 1) := by
  have ia := accounting a b r dim
  have h (i : I) : 0 ≤ (∑ j, r i j)-1 := sub_nonneg.mpr (rows i)
  have k (j : J) : 0 ≤ ((∑ i, r i j)-1)*(b j-1) :=
    mul_nonneg (sub_nonneg.mpr (cols j)) (sub_nonneg.mpr (size j))
  have u := sum_nonneg (s := univ) (fun i _ => h i)
  have v := sum_nonneg (s := univ) (fun j _ => k j)
  constructor
  · intro i
    have p := single_le_sum (fun t _ => h t) (mem_univ i)
    linarith [h i]
  · intro j hj
    have p := single_le_sum (fun t _ => k t) (mem_univ j)
    by_contra ne
    have lt : 0 < (∑ i, r i j)-1 := sub_pos.mpr (lt_of_le_of_ne (cols j) (Ne.symm ne))
    have lt' := mul_pos lt (sub_pos.mpr hj)
    linarith

theorem resource (p : ℕ → ℕ) (d : ℕ) (initial : p 0 + 1 = d)
    (decay : ∀ n, p (n+1) ≤ p n - 1) (n : ℕ) :
    p n ≤ d - 1 - n := by
  induction n with
  | zero => omega
  | succ n ih => have h := decay n; omega

theorem joint (d n k c p : ℕ) (_pos : 2 ≤ d)
    (kr : k ≤ p+1) (pc : p ≤ d-1-n)
    (total : c+p ≤ 2*d-1-n ∨ c+p = 1) (codim : c ≤ d) :
    k ≤ max 1 (d-n) ∧ c ≤ min d (max 1 (2*d-1-n)) ∧ k+c ≤ max 2 (2*d-n) := by
  omega

end BlockLoss
#print axioms BlockLoss.accounting
#print axioms BlockLoss.no_loss
#print axioms BlockLoss.resource
#print axioms BlockLoss.joint
