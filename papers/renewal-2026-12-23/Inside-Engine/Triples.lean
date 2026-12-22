import Mathlib
import Counting

namespace Triples
open Spacing Selection Counting
open scoped Classical

theorem sumJ (a : ℕ → ℤ) (inc : StrictMono a) (m i k l : ℕ) (hl : l < m) :
    (∑ j ∈ Finset.range m, high a i l j k) =
      if i < k ∧ k < l ∧ Closes a i k l then (1:ℤ) else 0 := by
  by_cases h : i < k ∧ k < l ∧ Closes a i k l
  · obtain ⟨u,v,b⟩ := h
    obtain ⟨x,hx,gx,ex⟩ := b
    have he : Closes a i k l := ⟨x,hx,gx,ex⟩
    rw [Finset.sum_eq_single_of_mem x (Finset.mem_range.mpr (lt_trans gx hl))]
    · simp [high,u,v,hx,gx,ex,he]
    · intro j _ hj
      have z : a i+a l ≠ a j+a k := fun c => hj (inc.injective (by omega))
      simp [high,z]
  · have z : ∀ j, high a i l j k = 0 := by
      intro j
      unfold high
      split
      · next e => exact False.elim (h ⟨e.2.2.1,e.2.2.2.1,⟨j,e.1,e.2.1,by omega⟩⟩)
      · rfl
    simp [z,h]

theorem addMissing (a : ℕ → ℤ) (inc : StrictMono a) (m : ℕ) :
    box m (high a) + (missing a m:ℤ) = (triples m).card := by
  let good := fun t : ℕ × ℕ × ℕ => Closes a t.1 t.2.1 t.2.2
  have eq : box m (high a) = (((triples m).filter good).card:ℤ) := by
    rw [← Finset.sum_boole]
    unfold triples box
    rw [Finset.sum_filter,Finset.sum_product]
    apply Finset.sum_congr rfl
    intro i _
    rw [Finset.sum_product, Finset.sum_comm (s:=Finset.range m)
      (f:=fun k l => if i < k ∧ k < l then (if good (i,k,l) then (1:ℤ) else 0) else 0)]
    apply Finset.sum_congr rfl
    intro l hl
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro k _
    rw [sumJ a inc m i k l (Finset.mem_range.mp hl)]
    simp only [good, ← ite_and,and_assoc]
  rw [eq]
  unfold missing
  norm_cast
  exact Finset.card_filter_add_card_filter_not good

theorem restrict (m k : ℕ) (hk : k < m) (f : ℕ → ℤ) :
    ∑ i ∈ Finset.range m, (if i < k then f i else 0) = ∑ i ∈ Finset.range k, f i := by
  rw [←Finset.sum_filter]
  have he : (Finset.range m).filter (fun i => i < k) = Finset.range k := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_range]; omega
  rw [he]

theorem count (m : ℕ) :
    ((triples m).card:ℤ) = ∑ l ∈ Finset.range m, ∑ k ∈ Finset.range l, (k:ℤ) := by
  have e : ((triples m).card:ℤ) = ∑ _ ∈ triples m, (1:ℤ) := by simp
  rw [e,triples,Finset.sum_filter,Finset.sum_product]
  simp only [Finset.sum_product]
  rw [Finset.sum_comm]
  have sw : ∀ k : ℕ, (∑ i ∈ Finset.range m, ∑ l ∈ Finset.range m,
      if i < k ∧ k < l then (1:ℤ) else 0) =
      ∑ l ∈ Finset.range m, ∑ i ∈ Finset.range m,
      if i < k ∧ k < l then (1:ℤ) else 0 := fun _ => Finset.sum_comm
  simp_rw [sw]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl; intro l hl
  rw [←restrict m l (Finset.mem_range.mp hl)]
  apply Finset.sum_congr rfl; intro k hk
  by_cases u : k<l
  · simp only [u,and_true,↓reduceIte]
    rw [restrict m k (Finset.mem_range.mp hk) (fun _ => 1)]
    simp
  · simp [u]

theorem doubleSum (m : ℕ) : 2*(∑ k ∈ Finset.range m, (k:ℤ)) = m*((m:ℤ)-1) := by
  induction m with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ,mul_add,ih,Nat.cast_succ]; ring

theorem six (m : ℕ) :
    6*((triples m).card:ℤ) = (m:ℤ)*(m-1)*(m-2) := by
  rw [count]
  induction m with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ,mul_add,ih,Nat.cast_succ]
    linarith [doubleSum n]

theorem countLaw (a : ℕ → ℤ) (inc : StrictMono a) (m : ℕ) :
    3*box m (collision a) + 12*(missing a m:ℤ) = 2*(m:ℤ)^3+m := by
  rw [four a inc]
  linarith [addMissing a inc m, six m]

end Triples

#print axioms Triples.sumJ
#print axioms Triples.addMissing
#print axioms Triples.restrict
#print axioms Triples.count
#print axioms Triples.doubleSum
#print axioms Triples.six
#print axioms Triples.countLaw
