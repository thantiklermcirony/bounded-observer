import Mathlib.Data.Matrix.Mul
import Mathlib.Algebra.Ring.Basic

/-! R399. A word has a nearest and a farthest occupied layer.
    Changed letters lie within an interval of length one. A nonzero
    commutator leaves at least one site in that interval occupied on
    both sides. The trace argument for this premise is in Message.md. -/

namespace Twice399

def Step (l u L U : ℕ) : Prop :=
  ∃ j k : ℕ, j ≤ k ∧ k ≤ j + 1 ∧
    l ≤ k ∧ k ≤ u ∧ L ≤ k ∧ k ≤ U ∧
    (l < L → j ≤ l) ∧ (u < U → U ≤ j+1)

theorem advance {l u L U : ℕ} (h : Step l u L U) :
    L + U ≤ l + u + 1 := by
  obtain ⟨j,k,_,_,_,_,_,_,_,_⟩ := h
  omega

variable {ι R : Type*} [Fintype ι] [DecidableEq ι] [Ring R]

theorem span (X : Matrix ι ι R) (l u : ι → ℕ)
    (h : ∀ a b, X a b ≠ 0 → Step (l b) (u b) (l a) (u a))
    (n : ℕ) (a b : ι) (hne : (X^n) a b ≠ 0) :
    l a + u a ≤ l b + u b + n := by
  induction n generalizing a with
  | zero =>
    by_cases eq : a = b
    · subst a; omega
    · simp [eq] at hne
  | succ n ih =>
    rw [pow_succ', Matrix.mul_apply] at hne
    by_contra! bad
    apply hne
    apply Finset.sum_eq_zero
    intro k _
    by_cases ha : X a k = 0
    · rw [ha, zero_mul]
    by_cases hb : (X^n) k b = 0
    · rw [hb, mul_zero]
    have hw := advance (h a k ha)
    have hs := ih k hb
    omega

theorem silent (X : Matrix ι ι R) (l u : ι → ℕ)
    (h : ∀ a b, X a b ≠ 0 → Step (l b) (u b) (l a) (u a))
    (n d : ℕ) (a b : ι) (start : u b = 0) (ordered : l b ≤ u b)
    (finish : d ≤ l a) (ordered' : l a ≤ u a) (early : n < 2*d) :
    (X^n) a b = 0 := by
  by_contra hn
  have hs := span X l u h n a b hn
  omega

end Twice399

#print axioms Twice399.advance
#print axioms Twice399.span
#print axioms Twice399.silent
