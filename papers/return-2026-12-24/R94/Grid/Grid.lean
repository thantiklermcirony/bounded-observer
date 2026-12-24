import Mathlib
namespace BO94.Grid
open Finset
/-! Let d denote the difference of two symmetrized pair tables, zero
outside the finite energy grid. Record their marginal, distributions
of pair sums and all pairs separated by at least three steps. -/
theorem recover (d : ℕ → ℕ → ℝ) (n : ℕ)
    (symm : ∀ i j, d i j = d j i)
    (supp : ∀ i j, n ≤ j → d i j = 0)
    (row : ∀ i, (∑ j ∈ range n, d i j) = 0)
    (total : ∀ s, (∑ j ∈ range (s+1), d j (s-j)) = 0)
    (far : ∀ i j, i+3 ≤ j → d i j = 0) :
    ∀ i j, d i j = 0 := by
  intro i
  induction i using Nat.strong_induction_on with
  | ind i ih =>
    have diag : d i i = 0 := by
      have hd := total (2*i)
      rw [sum_eq_single_of_mem i (mem_range.mpr (by omega))] at hd
      · rwa [show 2*i-i=i by omega] at hd
      · intro j hj hji
        have hlt := mem_range.mp hj
        by_cases hj' : j < i
        · exact ih j hj' _
        · rw [symm]
          exact ih _ (by omega) _
    have near : d i (i+1) = 0 := by
      let r := range (2*i+1+1)
      have h₀ : i ∈ r := mem_range.mpr (by omega)
      have h₁ : i+1 ∈ r.erase i :=
        mem_erase.mpr ⟨by omega, mem_range.mpr (by omega)⟩
      have hd := total (2*i+1)
      rw [← add_sum_erase r _ h₀, sum_eq_single_of_mem (i+1) h₁] at hd
      · rw [show 2*i+1-i=i+1 by omega,show 2*i+1-(i+1)=i by omega,symm (i+1) i] at hd
        linarith
      · intro j hj hji
        have hji' := (mem_erase.mp hj).1
        have hlt : j < 2*i+1+1 := mem_range.mp (mem_erase.mp hj).2
        by_cases hj' : j < i
        · exact ih j hj' _
        · rw [symm]
          exact ih _ (by omega) _
    have rest : ∀ j, j ≠ i+2 → d i j = 0 := by
      intro j hne
      by_cases hj : j < i
      · rw [symm]
        exact ih j hj i
      by_cases hj' : j = i
      · rw [hj']; exact diag
      by_cases hj'' : j = i+1
      · rw [hj'']; exact near
      exact far i j (by omega)
    intro j
    by_cases hji : j = i+2
    · subst j
      by_cases hm : i+2 < n
      · have hr := row i
        rw [sum_eq_single_of_mem (i+2) (mem_range.mpr hm) (fun j _ h => rest j h)] at hr
        exact hr
      · exact supp _ _ (by omega)
    · exact rest _ hji

#print axioms recover
end BO94.Grid
