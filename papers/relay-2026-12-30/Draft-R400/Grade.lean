import Mathlib.Data.Matrix.Mul
import Mathlib.Algebra.Ring.Basic
import Mathlib.Data.Finset.Card

/-! R400. A layer can be occupied by many letters. All altered layers
lie in one adjacent pair, with one layer still occupied on both sides. -/

namespace Grade400

def Near (A B : Finset ℕ) :=
  ∃ j k : ℕ, j ≤ k ∧ k ≤ j+1 ∧ k ∈ A ∧ k ∈ B ∧
    (∀ i ∈ A, i ∉ B → j ≤ i ∧ i ≤ j+1) ∧
    (∀ i ∈ B, i ∉ A → j ≤ i ∧ i ≤ j+1)

def First (A : Finset ℕ) (l : ℕ) := l ∈ A ∧ ∀ i ∈ A, l ≤ i

theorem grade {A B : Finset ℕ} {l L : ℕ}
    (ha : First A l) (hb : First B L) (h : Near A B) :
    2*L + B.card ≤ 2*l + A.card + 1 := by
  obtain ⟨j,k,hj,hk,memA,memB,minus,plus⟩ := h
  by_cases hi : l < L
  · have he : l ∉ B := fun m => (not_le.mpr hi) (hb.2 _ m)
    have hv := minus l ha.1 he
    have low := hb.2 k memB
    have hs : B ⊆ A := by
      intro i hm
      by_contra hne
      have hh := plus i hm hne
      have neq : i ≠ k := by intro e; subst i; exact hne memA
      have hi' := hb.2 i hm
      omega
    have hlt := Finset.card_lt_card (show B ⊂ A from
      ⟨hs, fun sub => he (sub ha.1)⟩)
    omega
  · have hs : B ⊆ insert (2*j+1-k) A := by
      intro i hm
      by_cases hm' : i ∈ A
      · exact Finset.mem_insert_of_mem hm'
      have hh := plus i hm hm'
      have neq : i ≠ k := by intro e; subst i; exact hm' memA
      exact Finset.mem_insert.mpr (Or.inl (by omega))
    have h1 := Finset.card_le_card hs
    have h2 := Finset.card_insert_le (2*j+1-k) A
    omega

variable {ι R : Type*} [Fintype ι] [DecidableEq ι] [Ring R]

theorem distance (X : Matrix ι ι R) (A : ι → Finset ℕ) (l : ι → ℕ)
    (ordered : ∀ i, First (A i) (l i))
    (hop : ∀ a b, X a b ≠ 0 → Near (A b) (A a))
    (n : ℕ) (a b : ι) (hne : (X^n) a b ≠ 0) :
    2*l a + (A a).card ≤ 2*l b + (A b).card + n := by
  induction n generalizing a with
  | zero =>
    by_cases e : a = b
    · subst a; omega
    · simp [e] at hne
  | succ n ih =>
    rw [pow_succ', Matrix.mul_apply] at hne
    by_contra! h
    apply hne
    apply Finset.sum_eq_zero
    intro k _
    by_cases ha : X a k = 0
    · rw [ha, zero_mul]
    by_cases hb : (X^n) k b = 0
    · rw [hb, mul_zero]
    have g := grade (ordered k) (ordered a) (hop a k ha)
    have h' := ih k hb
    omega

theorem silent (X : Matrix ι ι R) (A : ι → Finset ℕ) (l : ι → ℕ)
    (ordered : ∀ i, First (A i) (l i))
    (hop : ∀ a b, X a b ≠ 0 → Near (A b) (A a))
    (n d r : ℕ) (a b : ι) (start : l b = 0) (cost : (A b).card ≤ 1+r)
    (finish : l a = d) (low : n + r < 2*d) :
    (X^n) a b = 0 := by
  by_contra hne
  have h := distance X A l ordered hop n a b hne
  have pos := Finset.card_pos.mpr (show (A a).Nonempty from ⟨_,(ordered a).1⟩)
  omega

end Grade400

#print axioms Grade400.grade
#print axioms Grade400.distance
#print axioms Grade400.silent
