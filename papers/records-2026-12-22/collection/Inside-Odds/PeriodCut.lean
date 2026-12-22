import LapPrice
import NodeAverage

noncomputable section
open Real

namespace PeriodCut

/-- Mean exponential on the centred nodes. -/
def A (k : ℕ) (t : ℝ) : ℝ := Real.exp (LapPrice.price k t) / (k : ℝ)

/-- The necessary translation is positive but shorter than a half-spacing. -/
private lemma offset {u : ℝ} (hu : 0 < u) :
    0 < log (sinh u / u) ∧ log (sinh u / u) < u := by
  have hp := sinh_pos_iff.mpr hu
  refine ⟨log_pos ((one_lt_div hu).mpr (self_lt_sinh_iff.mpr hu)), ?_⟩
  apply (log_lt_iff_lt_exp (div_pos hp hu)).mpr
  apply (div_lt_iff₀ hu).mpr
  have e := mul_lt_mul_of_pos_left
    (add_one_lt_exp (by linarith : -2 * u ≠ 0)) (exp_pos u)
  rw [← exp_add, show u + -2 * u = -u by ring] at e
  rw [sinh_eq]
  linarith only [e]

/-- A single cut strictly contains every node in its open period and
    balances the exponential endpoint jump against the linear term. -/
theorem cut {k : ℕ} {t : ℝ} (hk : 0 < k) (ht : 0 < t) :
    ∃ a : ℝ, (∀ j : Fin k, NodeAverage.node k j ∈ Set.Ioo a (a + 2 * π)) ∧
      Real.exp (-(1/t) * (a + 2 * π)) - Real.exp (-(1/t) * a) +
        (1/t) * A k t * (2 * π) = 0 := by
  let u : ℝ := π / ((k : ℝ) * t)
  let d : ℝ := sinh u / u
  let a : ℝ := -π + t * log d
  have kpos : 0 < (k : ℝ) := by exact_mod_cast hk
  have hu : 0 < u := by unfold u; positivity
  have hp := sinh_pos_iff.mpr hu
  have hd : 0 < d := div_pos hp hu
  have step : t * u = π / (k : ℝ) := by unfold u; field_simp
  refine ⟨a, ?_, ?_⟩
  · obtain ⟨lo, hi⟩ := offset hu
    have l : 0 < t * log d := mul_pos ht lo
    have r : t * log d < π / (k : ℝ) := (mul_lt_mul_of_pos_left hi ht).trans_eq step
    intro j
    have left : -π + π / (k : ℝ) ≤ NodeAverage.node k j := by
      unfold NodeAverage.node
      apply (le_div_iff₀ kpos).mpr
      rw [add_mul, div_mul_cancel₀ _ kpos.ne']
      have jp : 0 ≤ (j.val : ℝ) * π := by positivity
      linarith only [jp]
    exact ⟨(add_lt_add_right r (-π)).trans_le left,
      (NodeAverage.interior k j).2.trans (by unfold a; linarith only [l])⟩
  · have av : A k t = sinh (π / t) / sinh u / (k : ℝ) := by
      unfold A LapPrice.price
      rw [exp_log (div_pos (sinh_pos_iff.mpr (by positivity : 0 < π / t)) hp)]
    have hi : -(1/t) * (a + 2 * π) = -(π/t) - log d := by
      unfold a
      field_simp
      ring
    have lo : -(1/t) * a = π/t - log d := by
      unfold a
      field_simp
      ring
    rw [hi, lo, exp_sub, exp_sub, exp_log hd, ← sub_div, av]
    rw [show exp (-(π/t)) - exp (π/t) = -2 * sinh (π/t) by rw [sinh_eq]; ring]
    unfold d
    rw [div_div_eq_mul_div]
    rw [show u = π / ((k : ℝ) * t) from rfl]
    unfold u at hp
    field_simp
    ring

end PeriodCut

#print axioms PeriodCut.cut


