import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith

namespace Kinetic212
noncomputable section
open Finset

variable {A I : Type*}

abbrev Tensor (A I : Type*) := A → I → A → I → A → I → ℝ

-- Pair labels are (field, spacetime index). Two transpositions generate
-- the simultaneous permutation symmetry of all three pairs.
structure Symmetry (T : Tensor A I) : Prop where
  swap12 : ∀ a i b j c k, T a i b j c k = T b j a i c k
  swap23 : ∀ a i b j c k, T a i b j c k = T a i c k b j
  off : ∀ a i b j c k, i ≠ j → T a i b j c k + T a j b i c k = 0

variable {T : Tensor A I} {σ : I → ℝ} {dH : A → A → A → I → ℝ}

-- Swapping the first and third spacetime indices with i ≠ k gives one
-- sign change. Moving the three field labels cyclically gives no extra sign.
theorem cyclic_negation (h : Symmetry T) {i k : I} (hik : i ≠ k) (a b c : A) :
    T a i b i c k + T b i c i a k = 0 := by
  have off := h.off a i c k b i hik
  rw [h.swap23 a i c k b i, h.swap23 a k c i b i,
    h.swap12 a k b i c i, h.swap23 b i a k c i] at off
  exact off

theorem mixed_diagonal_zero (h : Symmetry T) {i k : I} (hik : i ≠ k) (a b c : A) :
    T a i b i c k = 0 := by
  linarith only [cyclic_negation h hik a b c, cyclic_negation h hik b c a,
    cyclic_negation h hik c a b]

-- For every differentiation index k, a different index i suffices.
-- Neither the magnitude nor the sign of its nonzero multiplier matters.
theorem derivative_zero [Nontrivial I] (h : Symmetry T) (hs : ∀ i, σ i ≠ 0)
    (diag : ∀ a i b c k, T a i b i c k = σ i * dH a b c k)
    (a b c : A) (k : I) : dH a b c k = 0 := by
  obtain ⟨i, hi⟩ := exists_ne k
  have hz := mixed_diagonal_zero h hi a b c
  rw [diag] at hz
  exact (mul_eq_zero.mp hz).resolve_left (hs i)

theorem all_diagonals_zero [Nontrivial I] (h : Symmetry T) (hs : ∀ i, σ i ≠ 0)
    (diag : ∀ a i b c k, T a i b i c k = σ i * dH a b c k)
    (a b c : A) (i k : I) : T a i b i c k = 0 := by
  rw [diag, derivative_zero h hs diag, mul_zero]

-- The four-eigenvalue case is I = Fin 4. Only the sign off the distinguished
-- index and the zero total are needed. A proper subset containing the index
-- has a strictly negative nonempty complement.
theorem proper_sum_nonzero [Fintype I] (e : I → ℝ) (p : I)
    (negative : ∀ i, i ≠ p → e i < 0) (total : ∑ i, e i = 0)
    (S : Finset I) (nonempty : S.Nonempty) (proper : S ≠ univ) :
    (∑ i ∈ S, e i) ≠ 0 := by
  classical
  by_cases hp : p ∈ S
  · have hne : Sᶜ.Nonempty :=
      ne_empty_iff_nonempty.mp (fun h => proper ((compl_eq_empty_iff S).mp h))
    have hn : (∑ i ∈ Sᶜ, e i) < 0 := by
      apply sum_neg _ hne
      intro i hi
      exact negative i (fun he => (mem_compl.mp hi) (he.symm ▸ hp))
    have hs := sum_add_sum_compl S e
    rw [total] at hs
    exact ne_of_gt (by linarith only [hn, hs])
  · apply ne_of_lt
    apply sum_neg _ nonempty
    intro i hi
    exact negative i (fun he => hp (he ▸ hi))

end
end Kinetic212

#print axioms Kinetic212.cyclic_negation
#print axioms Kinetic212.mixed_diagonal_zero
#print axioms Kinetic212.derivative_zero
#print axioms Kinetic212.all_diagonals_zero
#print axioms Kinetic212.proper_sum_nonzero
