import Mathlib

/-! A local square condition propagates to the whole record graph.
    Apply in the dual order as well, with reversed transitions. -/
namespace Diamonds387
open Relation Function
variable {α : Type*} [SemilatticeSup α] {r : α → α → Prop}
variable (inc : ∀ {x y}, r x y → x ≤ y)
    (square : ∀ {x y z}, r x y → r x z → r y (y ⊔ z))

include inc square in
theorem strip {x y z : α} (h : ReflTransGen r x y) (e : r x z) :
    ReflTransGen r z (y ⊔ z) ∧ r y (y ⊔ z) := by
  induction h with
  | refl => rw [sup_eq_right.mpr (inc e)]; exact ⟨.refl,e⟩
  | @tail b c _ g ih =>
    have j : c ⊔ (b ⊔ z) = c ⊔ z := by rw [← sup_assoc,sup_eq_left.mpr (inc g)]
    have k := square ih.2 g
    rw [sup_comm (b ⊔ z) c,j] at k
    have l := square g ih.2
    rw [j] at l
    exact ⟨ih.1.tail k,l⟩

include inc square in
theorem grid {x y z : α} (h : ReflTransGen r x y) (g : ReflTransGen r x z) :
    ReflTransGen r z (y ⊔ z) := by
  induction g with
  | refl =>
    have le : x ≤ y := by
      induction h with
      | refl => exact le_rfl
      | tail _ e ih => exact ih.trans (inc e)
    rw [sup_eq_left.mpr le]
    exact h
  | @tail b c _ e ih =>
    have v := (strip inc square ih e).1
    rwa [sup_assoc,sup_eq_right.mpr (inc e)] at v

include inc square in
theorem to_top {t z : α} (top : ∀ y, r t y → y = t)
    (path : ReflTransGen (fun x y => r x y ∨ r y x) t z) :
    ReflTransGen r z t := by
  induction path with
  | refl => exact .refl
  | tail _ e ih =>
    rcases e with h | h
    · have v := strip inc square ih h
      rw [top _ v.2] at v
      exact v.1
    · exact .head h ih

theorem no_gap {x y : α} (e : ReflTransGen r x y)
    (mon : ∀ {a b}, r a b → a ≤ b)
    (cov : ∀ z, x ≤ z → z ≤ y → z = x ∨ z = y) (ne : x ≠ y) : r x y := by
  have path : ∀ {a b}, ReflTransGen r a b → a ≤ b := by
    intro a b h
    induction h with
    | refl => exact le_rfl
    | tail _ f ih => exact ih.trans (mon f)
  induction e with
  | refl => contradiction
  | @tail b c f g ih =>
    rcases cov b (path f) (mon g) with eq|eq
    · rwa [eq] at g
    · subst b
      exact ih cov ne

theorem complete_square {a b c d : ℂ} (match_edge : a * star b = c * star d) :
    a ≠ 0 ∧ b ≠ 0 ↔ c ≠ 0 ∧ d ≠ 0 := by
  simpa [mul_eq_zero] using
    (show a * star b ≠ 0 ↔ c * star d ≠ 0 by rw [match_edge])

end Diamonds387
#print axioms Diamonds387.strip
#print axioms Diamonds387.grid
#print axioms Diamonds387.to_top
#print axioms Diamonds387.no_gap
#print axioms Diamonds387.complete_square
