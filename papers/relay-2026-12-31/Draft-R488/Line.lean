import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Line488
open Finset

def slot (p k i : ℕ) : ℕ := if i ≤ p then i else i+2*k

theorem spread (n p k : ℕ) (hp : p < n)
    (r h : ℕ → ℕ)
    (localCost : ∀ i < n, ∀ j, i ≤ j → j ≤ i+2*k → r i ≤ h j) :
    ∑ i ∈ range n, r i + 2*k*r p ≤ ∑ j ∈ range (n+2*k), h j := by
  let A := (range n).image (slot p k)
  let B := (range (2*k)).image (fun j => p+1+j)
  have s : Function.Injective (slot p k) := by
    intro i j eq
    unfold slot at eq
    split_ifs at eq <;> omega
  have t : Function.Injective (fun j : ℕ => p+1+j) := by
    intro i j eq
    exact Nat.add_left_cancel eq
  have a : ∑ i ∈ range n, r i ≤ ∑ i ∈ A, h i := by
    unfold A
    rw [sum_image s.injOn]
    apply sum_le_sum
    intro i hi
    apply localCost i (mem_range.mp hi)
    · unfold slot; split <;> omega
    · unfold slot; split <;> omega
  have b : 2*k*r p ≤ ∑ i ∈ B, h i := by
    unfold B
    rw [sum_image t.injOn]
    calc
      _ = ∑ _j ∈ range (2*k), r p := by simp
      _ ≤ _ := by
        apply sum_le_sum
        intro j hj
        have := mem_range.mp hj
        exact localCost p hp (p+1+j) (by omega) (by omega)
  have dis : Disjoint A B := by
    apply disjoint_left.mpr
    intro i hi hj
    obtain ⟨x,_,rfl⟩ := mem_image.mp hi
    obtain ⟨y,hy,e⟩ := mem_image.mp hj
    have := mem_range.mp hy
    unfold slot at e
    split at e <;> omega
  have sub : A ∪ B ⊆ range (n+2*k) := by
    intro i hi
    apply mem_range.mpr
    rcases mem_union.mp hi with ha | hb
    · obtain ⟨x,hx,rfl⟩ := mem_image.mp ha
      have := mem_range.mp hx
      unfold slot; split <;> omega
    · obtain ⟨y,hy,rfl⟩ := mem_image.mp hb
      have := mem_range.mp hy
      omega
  calc
    _ ≤ (∑ i ∈ A, h i) + ∑ i ∈ B, h i := Nat.add_le_add a b
    _ = ∑ i ∈ A ∪ B, h i := (sum_union dis).symm
    _ ≤ _ := sum_le_sum_of_subset_of_nonneg sub (fun _ _ _ => Nat.zero_le _)

theorem fraction (n k s d peak : ℕ) (cap : s ≤ n * peak)
    (spreadCost : s+2*k*peak ≤ d) :
    (n+2*k)*s ≤ n*d := by
  have a := Nat.mul_le_mul_left (2*k) cap
  have b := Nat.mul_le_mul_left n spreadCost
  nlinarith

end Line488

#print axioms Line488.spread
#print axioms Line488.fraction
