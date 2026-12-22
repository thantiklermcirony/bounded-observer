import Mathlib

namespace HarmonicTest
open Finset

/-- The pairing of positive and negative frequencies gives this
scalar weight for the zero coefficient. -/
theorem positiveWeight (N : ℕ) (t : ℕ → ℂ) (hN : 0 < N) (ht : t N ≠ 0) :
    0 < ∑ m ∈ range (N+1), (m:ℝ) * ‖t m‖^2 := by
  apply sum_pos'
  · intro i _
    positivity
  · refine ⟨N, mem_range.mpr (by omega), ?_⟩
    have hn : 0 < ‖t N‖ := norm_pos_iff.mpr ht
    positivity

/-- Entrywise recovery. The uniform tests set B(1) through B(N) to
zero. After the mixed and negative sums in the spatial rows are
removed by these tests, the remaining rows have this triangular form. -/
theorem finiteRecovery (N : ℕ) (hN : 0 < N) (t B : ℕ → ℂ) (ht : t N ≠ 0)
    (uniform : ∀ j, 1 ≤ j → j ≤ N → B j = 0)
    (mixed : ((∑ m ∈ range (N+1), (m:ℝ) * ‖t m‖^2) : ℂ) * B 0 = 0)
    (rows : ∀ j, 1 ≤ j → j < N →
      (∑ m ∈ range N, ((m:ℂ)-j)*t m*B (j+m)) + ((N:ℂ)-j)*t N*B (N+j) = 0) :
    ∀ k, k < 2*N → B k = 0 := by
  intro k
  induction k using Nat.strong_induction_on with
  | ind k ih =>
    intro hk
    by_cases h0 : k = 0
    · subst k
      have hn := (positiveWeight N t hN ht).ne'
      exact (mul_eq_zero.mp mixed).resolve_left (by exact_mod_cast hn)
    by_cases hl : k ≤ N
    · exact uniform k (by omega) hl
    let j := k-N
    have hj : 1 ≤ j := by unfold j; omega
    have hjn : j < N := by unfold j; omega
    have he : N+j = k := by unfold j; omega
    have hsum : (∑ m ∈ range N, ((m:ℂ)-j)*t m*B (j+m)) = 0 := by
      apply sum_eq_zero
      intro m hm
      have hm' := mem_range.mp hm
      rw [ih (j+m) (by omega) (by omega),mul_zero]
    have eq := rows j hj hjn
    rw [hsum,zero_add,he] at eq
    have ne : (N:ℂ) ≠ (j:ℂ) := by exact_mod_cast (Nat.ne_of_gt hjn)
    exact (mul_eq_zero.mp eq).resolve_left (mul_ne_zero (sub_ne_zero.mpr ne) ht)

#print axioms positiveWeight
#print axioms finiteRecovery
end HarmonicTest
