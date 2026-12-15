import Mathlib
import BoundedObserver.Law

/-!
# The present is the sum of the past

Capstone v2.1, Theorem 9 and Proposition 6, for every law that has a chart (`Einstein.lean` proves
the same two statements for the Einstein law by hand).

Main results:

* `Chart.foldr_mem_and_sum`: any finite sequence of changes, combined from the neutral state, stays
  inside the set of states, and its rapidity is the sum of the rapidities of the changes.
* `Chart.foldr_perm`: the result does not depend on the order of the changes.

So a single lawful scalar keeps the net effect of its history and nothing else. A system whose
present does depend on the order of the same changes is not described by one such scalar. That is
a statement about what a measured order effect rules out, and it is a theorem. Whether a given
system shows an order effect is a measurement.
-/

namespace BoundedObserver

/-- Capstone Theorem 9: the state after a finite sequence of changes is inside the set of states,
and its rapidity is the sum of the rapidities of the changes. -/
theorem Chart.foldr_mem_and_sum {I : Set ℝ} {op : ℝ → ℝ → ℝ} {ψ : ℝ → ℝ} (h : Chart I op ψ)
    {e : ℝ} (he : e ∈ I) (he0 : ψ e = 0) (l : List ℝ) (hl : ∀ a ∈ l, a ∈ I) :
    l.foldr op e ∈ I ∧ ψ (l.foldr op e) = (l.map ψ).sum := by
  induction l with
  | nil =>
    show e ∈ I ∧ ψ e = 0
    exact ⟨he, he0⟩
  | cons a t ih =>
    have ha : a ∈ I := hl a (List.mem_cons.mpr (Or.inl rfl))
    have ht : ∀ w ∈ t, w ∈ I := fun w hw => hl w (List.mem_cons.mpr (Or.inr hw))
    obtain ⟨h1, h2⟩ := ih ht
    rw [List.foldr_cons, List.map_cons, List.sum_cons]
    refine ⟨h.closed a ha _ h1, ?_⟩
    rw [h.additive a ha _ h1, h2]

/-- Capstone Proposition 6, one-dimensional case: the state after a sequence of changes does not
depend on the order of the changes. -/
theorem Chart.foldr_perm {I : Set ℝ} {op : ℝ → ℝ → ℝ} {ψ : ℝ → ℝ} (h : Chart I op ψ) {e : ℝ}
    (he : e ∈ I) (he0 : ψ e = 0) {l₁ l₂ : List ℝ} (hp : l₁.Perm l₂) (h₁ : ∀ a ∈ l₁, a ∈ I) :
    l₁.foldr op e = l₂.foldr op e := by
  have h₂ : ∀ a ∈ l₂, a ∈ I := fun a ha => h₁ a (hp.mem_iff.mpr ha)
  obtain ⟨a1, a2⟩ := h.foldr_mem_and_sum he he0 l₁ h₁
  obtain ⟨b1, b2⟩ := h.foldr_mem_and_sum he he0 l₂ h₂
  have hs : (l₁.map ψ).sum = (l₂.map ψ).sum := (hp.map ψ).sum_eq
  apply h.injOn a1 b1
  rw [a2, b2, hs]

end BoundedObserver
