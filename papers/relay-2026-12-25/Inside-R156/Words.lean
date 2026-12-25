import Mathlib.Data.List.Chain
import Mathlib.Data.Fin.Basic

/-!
# Sorting words with one exceptional letter

Spatial letters have values below d. The last letter stands for B.
The rightmost letter acts on the root first. The intended predicate Good
says that a word's state lies in a shorter span. Only the three local
rules for that predicate enter the argument.
-/

namespace Words

variable {d : ℕ}

/-- A larger letter costs more farther to the left. -/
def weight : List (Fin (d + 1)) → ℕ
  | [] => 0
  | x :: xs => (xs.length + 1) * x.val + weight xs

/-- Removing an adjacent inversion strictly lowers the weight. -/
theorem swap_decreases (p q : List (Fin (d + 1))) (x y : Fin (d + 1))
    (h : y.val < x.val) :
    weight (p ++ y :: x :: q) < weight (p ++ x :: y :: q) := by
  induction p with
  | nil =>
    simp only [List.nil_append, weight, List.length_cons, Nat.add_mul, Nat.one_mul]
    omega
  | cons a p ih =>
    simp only [List.cons_append, weight, List.length_append, List.length_cons]
    omega

/-- In a sorted word without spatial squares, only B can repeat. -/
def step (x y : Fin (d + 1)) : Prop :=
  x.val < y.val ∨ (x.val = d ∧ y.val = d)

/-- Such a word reaches B by index d if it has that many letters. -/
theorem index_bound {w : List (Fin (d + 1))} (hs : w.IsChain step)
    (i : ℕ) (hi : i < w.length) : min i d ≤ w[i].val := by
  induction i with
  | zero => omega
  | succ i ih =>
    have prev := ih (by omega)
    have h := List.isChain_iff_getElem.mp hs i hi
    unfold step at h
    omega

/-- Every letter remaining after the first d positions must be B. -/
theorem final_block {w : List (Fin (d + 1))} {r : ℕ}
    (hs : w.IsChain step) (hl : w.length = d + r) :
    w.drop d = List.replicate r (Fin.last d) := by
  apply List.ext_getElem
  · simp [hl]
  intro i hi _
  rw [List.getElem_drop, List.getElem_replicate]
  apply Fin.ext
  rw [Fin.val_last]
  simp only [List.length_drop] at hi
  have h := index_bound hs (d + i) (by omega)
  omega

/-- The rules apply only at the cutoff length. An inverted pair may be
swapped in the premise, an adjacent spatial square suffices, and the final
2s copies of B may be reduced at the root. No confluence assumption is used. -/
theorem all_words (d s : ℕ) (Good : List (Fin (d + 1)) → Prop)
    (swap : ∀ (p q : List (Fin (d + 1))) (x y : Fin (d + 1)),
      (p ++ x :: y :: q).length = d + 2 * s → y.val < x.val →
      Good (p ++ y :: x :: q) → Good (p ++ x :: y :: q))
    (square : ∀ (p q : List (Fin (d + 1))) (x : Fin (d + 1)),
      (p ++ x :: x :: q).length = d + 2 * s → x.val < d → Good (p ++ x :: x :: q))
    (tail : ∀ p : List (Fin (d + 1)), p.length = d →
      Good (p ++ List.replicate (2 * s) (Fin.last d)))
    (w : List (Fin (d + 1))) (hl : w.length = d + 2 * s) : Good w := by
  induction w using (measure weight).wf.induction with
  | h w ih =>
    by_contra bad
    have sorted : w.IsChain step := by
      apply List.isChain_iff_forall_rel_of_append_cons_cons.mpr
      intro x y p q hw
      subst w
      by_cases inv : y.val < x.val
      · have reduced := ih (p ++ y :: x :: q) (swap_decreases p q x y inv)
        have len : (p ++ y :: x :: q).length = d + 2 * s := by
          simpa only [List.length_append, List.length_cons] using hl
        exact (bad (swap p q x y hl inv (reduced len))).elim
      by_cases eq : x = y
      · subst y
        by_cases spatial : x.val < d
        · exact (bad (square p q x hl spatial)).elim
        exact Or.inr ⟨by omega, by omega⟩
      exact Or.inl (by omega)
    have reduced := tail (w.take d) (by simp [hl])
    rw [← final_block sorted hl, List.take_append_drop] at reduced
    exact bad reduced


/-- Enumerate a preferred spatial letter first. A strictly increasing full list starts there. -/
theorem first_zero {w : List (Fin (d + 1))}
    (hs : w.IsChain (fun a b => a.val < b.val))
    (hl : w.length = d+1) : ∃ t, w = 0 :: t := by
  have atIndex (i : ℕ) (hi : i < w.length) :
      (w[0]'(by omega)).val + i ≤ w[i].val := by
    induction i with
    | zero => simp
    | succ i ih =>
      have h := List.isChain_iff_getElem.mp hs i hi
      have prev := ih (by omega)
      omega
  have last := atIndex d (by omega)
  have small := (w[d]'(by omega)).isLt
  have h0 : (w[0]'(by omega)).val = 0 := by omega
  cases w with
  | nil => simp at hl
  | cons x t =>
    have hx : x = 0 := by
      apply Fin.ext
      exact h0
    exact ⟨t,by rw [hx]⟩

/-- The sharp-depth argument. Here every letter is spatial, including the last. -/
theorem leading (d : ℕ) (Good : List (Fin (d+1)) → Prop)
    (swap : ∀ (p q : List (Fin (d+1))) (x y : Fin (d+1)),
      (p ++ x :: y :: q).length = d+1 → y.val < x.val →
      Good (p ++ y :: x :: q) → Good (p ++ x :: y :: q))
    (square : ∀ (p q : List (Fin (d+1))) (x : Fin (d+1)),
      (p ++ x :: x :: q).length = d+1 → Good (p ++ x :: x :: q))
    (start : ∀ t, t.length = d → Good (0 :: t))
    (w : List (Fin (d+1))) (hl : w.length = d+1) : Good w := by
  induction w using (measure weight).wf.induction with
  | h w ih =>
    by_contra bad
    have sorted : w.IsChain (fun a b => a.val < b.val) := by
      apply List.isChain_iff_forall_rel_of_append_cons_cons.mpr
      intro x y p q hw
      subst w
      by_cases inv : y.val < x.val
      · have reduced := ih (p ++ y :: x :: q) (swap_decreases p q x y inv)
        have len : (p ++ y :: x :: q).length = d+1 := by
          simpa only [List.length_append,List.length_cons] using hl
        exact (bad (swap p q x y hl inv (reduced len))).elim
      by_cases eq : x = y
      · subst y
        exact (bad (square p q x hl)).elim
      omega
    obtain ⟨t,rfl⟩ := first_zero sorted hl
    exact bad (start t (by simpa using hl))

end Words
#print axioms Words.swap_decreases
#print axioms Words.index_bound
#print axioms Words.final_block
#print axioms Words.all_words
#print axioms Words.first_zero
#print axioms Words.leading
