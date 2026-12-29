import Mathlib

/-! R379 pilot. The order of the quantifiers in a binary test. -/
namespace Order379

theorem sign_parseval (a b : ℝ) : ((a+b)^2 + (a-b)^2)/2 = a^2+b^2 := by
  ring

theorem endpoint_pair {X : Type*} [TopologicalSpace X] [PreconnectedSpace X]
    (p : X → ℝ) (hp : Continuous p) (a b : X) (q : ℝ)
    (mix : p a + p b = 2*q) : ∃ x, p x = q := by
  rcases le_total (p a) (p b) with h | h
  · obtain ⟨x, _, hx⟩ := isPreconnected_univ.intermediate_value
      (Set.mem_univ a) (Set.mem_univ b) hp.continuousOn
      (show q ∈ Set.Icc (p a) (p b) from ⟨by linarith, by linarith⟩)
    exact ⟨x, hx⟩
  · obtain ⟨x, _, hx⟩ := isPreconnected_univ.intermediate_value
      (Set.mem_univ b) (Set.mem_univ a) hp.continuousOn
      (show q ∈ Set.Icc (p b) (p a) from ⟨by linarith, by linarith⟩)
    exact ⟨x, hx⟩

theorem best_setting {ι : Type*} [Fintype ι] [Nonempty ι]
    (p w : ι → ℝ) (c : ℝ) (hw : ∀ i, 0 < w i) (hn : ∑ i, w i = 1)
    (h : c ≤ ∑ i, w i * p i ^ 2) : ∃ i, c ≤ p i ^ 2 := by
  by_contra! hx
  have hle : (∑ i, w i * p i ^ 2) < ∑ i, w i * c :=
    Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty
      (fun i _ => mul_lt_mul_of_pos_left (hx i) (hw i))
  rw [← Finset.sum_mul, hn, one_mul] at hle
  exact not_lt.mpr h hle

theorem twins (p : ℝ) :
    p*p + (1-p)*(1-p) - 1/2 = (2*p-1)^2/2 := by
  ring

theorem no_single_binary {X Y : Type*} (wins : X → Y → Prop)
    (h : ∀ x, ∃ y, ¬wins x y) : ¬∃ x, ∀ y, wins x y := by
  rintro ⟨x, hx⟩
  obtain ⟨y, hy⟩ := h x
  exact hy (hx y)

#print axioms sign_parseval
#print axioms endpoint_pair
#print axioms best_setting
#print axioms twins
#print axioms no_single_binary

end Order379
