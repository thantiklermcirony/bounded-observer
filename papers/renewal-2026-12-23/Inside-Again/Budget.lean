import Mathlib
namespace Budget
variable {ι : Type*} [Fintype ι]

/-- Linear form of the eigenvalue allocation bound with a threshold. -/
theorem allocate (w x y : ι → ℝ) (b : ℝ) (mass : ∑ i, x i = ∑ i, y i)
    (above : ∀ i, b ≤ w i → x i ≤ y i)
    (below : ∀ i, w i < b → y i ≤ x i) :
    ∑ i, w i*x i ≤ ∑ i, w i*y i := by
  have h : ∑ i, (w i-b)*x i ≤ ∑ i, (w i-b)*y i := by
    apply Finset.sum_le_sum
    intro i _
    rcases le_or_gt b (w i) with hi|hi
    · exact mul_le_mul_of_nonneg_left (above i hi) (sub_nonneg.mpr hi)
    · exact mul_le_mul_of_nonpos_left (below i hi) (sub_nonpos.mpr hi.le)
  simp_rw [sub_mul,Finset.sum_sub_distrib, ←Finset.mul_sum,mass] at h
  linarith

theorem threshold (w x : ι → ℝ) (b : ℝ) (lo : ∀ i, 0 ≤ x i) (hi : ∀ i, x i ≤ 1)
    (k : ℝ) (hx : ∑ i, x i = k) :
    ∑ i, w i*x i ≤ b*k + ∑ i, max (w i-b) 0 := by
  have h : ∑ i, (w i-b)*x i ≤ ∑ i, max (w i-b) 0 := by
    apply Finset.sum_le_sum
    intro i _
    rcases le_or_gt b (w i) with h|h
    · exact (mul_le_of_le_one_right (sub_nonneg.mpr h) (hi i)).trans (le_max_left _ _)
    · exact (mul_nonpos_of_nonpos_of_nonneg (by linarith) (lo i)).trans (le_max_right _ _)
  simp_rw [sub_mul,Finset.sum_sub_distrib,←Finset.mul_sum,hx] at h
  linarith

theorem flat (m h R k : ℝ) (hh : 0 < h) (hr : 0 < R)
    (s : k=m/h) : h * (min k R / R) = min h (m/R) := by
  rw [s]
  rcases le_or_gt (m/h) R with u|u
  · rw [min_eq_left u, min_eq_right ((div_le_iff₀ hr).mpr (by
      linarith [(div_le_iff₀ hh).mp u]))]
    field_simp
  · rw [min_eq_right u.le,min_eq_left ((le_div_iff₀ hr).mpr (by
      linarith [(lt_div_iff₀ hh).mp u])),div_self hr.ne',mul_one]

theorem memoryCost (M n rank : ℕ) (div : n ∣ M)
    (necessary : rank ≤ M/n) : rank*n ≤ M := by
  exact (Nat.mul_le_mul_right n necessary).trans (le_of_eq (Nat.div_mul_cancel div))

theorem commonBlock (n R M : ℝ) (le : R ≤ M) :
    0 ≤ (M - R)/n^2 := div_nonneg (sub_nonneg.mpr le) (sq_nonneg _)

theorem strictGap (n u : ℝ) (hn : 0 < n) (hu : u < 1) :
    0 < (1-u)/n := div_pos (sub_pos.mpr hu) hn

end Budget

#print axioms Budget.allocate
#print axioms Budget.threshold
#print axioms Budget.flat
#print axioms Budget.memoryCost
#print axioms Budget.commonBlock
#print axioms Budget.strictGap
