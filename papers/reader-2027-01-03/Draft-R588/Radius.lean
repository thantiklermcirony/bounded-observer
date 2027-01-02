import Mathlib

namespace LocalRadius
open Finset

/-- Layers in the same parity class cannot charge the same step. -/
theorem noDouble (i j : ℕ) (h : i%2 = j%2) (h₁ : i ≤ j+1) (h₂ : j ≤ i+1) : i=j := by
  omega

/-- A shell touched by an even positive number of steps needs two of them. -/
theorem restored (n : ℕ) (h : 0<n) (e : Even n) : 2≤n := by
  obtain ⟨k,rfl⟩ := e
  omega

/-- Count distinct steps on every second shell, beginning with shell r. -/
theorem shellCount (r m : ℕ) (charges : ℕ → Finset ℕ)
    (access : ∀ j ∈ range (r/2+1), charges j ⊆ range m)
    (disjoint : ∀ j ∈ range (r/2+1), ∀ k ∈ range (r/2+1), j ≠ k →
      Disjoint (charges j) (charges k))
    (funded : ∀ j ∈ range (r/2+1), (if 2*j = r then 1 else 2) ≤ (charges j).card) :
    r+1 ≤ m := by
  have h : (∑ j ∈ range (r/2+1), (charges j).card) ≤ m := by
    rw [← card_biUnion]
    · calc
        _ ≤ (range m).card := card_le_card (by
          intro i hi
          obtain ⟨j,hj,hij⟩ := mem_biUnion.mp hi
          exact access j hj hij)
        _ = _ := card_range _
    · exact fun i hi j hj ne => disjoint i hi j hj ne
  have z := le_trans (sum_le_sum funded) h
  rw [sum_range_succ] at z
  have e : (∑ j ∈ range (r/2), if 2*j = r then 1 else 2 : ℕ) = r/2 * 2 := by
    calc
      _ = ∑ _j ∈ range (r/2), (2:ℕ) := by
        refine sum_congr rfl ?_
        intro j hj
        rw [mem_range] at hj
        split <;> omega
      _ = _ := by simp
  rw [e] at z
  split at z <;> omega

theorem diameter {ι : Type*} (d : ι → ι → ℕ) (tri : ∀ a b c, d a c ≤ d a b+d b c)
    (l : ℕ) (x i p q j y : ι) (h1 : d x i ≤ l) (h2 : d i p ≤ l)
    (edge : d p q ≤ 1) (h3 : d q j ≤ l) (h4 : d j y ≤ l) :
    d x y ≤ 4*l+1 := by
  have e := tri x i p
  have f := tri q j y
  have g := tri x p q
  have h := tri x q y
  omega

theorem flux (a b : ℂ) (ha : a ≠ 0) (hb : b ≠ 0)
    (h : a*b = -(b*a)) : False := by
  rw [mul_comm b a] at h
  have zero : (2:ℂ)*(a*b) = 0 := by linear_combination h
  exact (mul_ne_zero (by norm_num) (mul_ne_zero ha hb)) zero

end LocalRadius
#print axioms LocalRadius.noDouble
#print axioms LocalRadius.restored
#print axioms LocalRadius.shellCount
#print axioms LocalRadius.diameter
#print axioms LocalRadius.flux
