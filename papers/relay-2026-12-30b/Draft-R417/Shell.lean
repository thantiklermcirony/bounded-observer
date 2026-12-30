import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open scoped RealInnerProductSpace
namespace Shell417

variable {ι E : Type*} [Fintype ι] [NormedAddCommGroup E]

theorem minimum (x : ι → E) :
    ‖∑ i, x i‖^2 ≤ (Fintype.card ι : ℝ) * ∑ i, ‖x i‖^2 := by
  have h := norm_sum_le Finset.univ x
  apply (sq_le_sq' ((neg_nonpos.mpr ((norm_nonneg _).trans h)).trans (norm_nonneg _)) h).trans
  simpa using Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun _ : ι => (1 : ℝ)) (fun i => ‖x i‖)

variable [InnerProductSpace ℝ E]

theorem variance (x : ι → E) (v : E) (hv : ∑ i, x i = (Fintype.card ι : ℝ) • v) :
    (∑ i, ‖x i - v‖^2) = (∑ i, ‖x i‖^2) - (Fintype.card ι : ℝ) * ‖v‖^2 := by
  simp only [norm_sub_sq_real, Finset.sum_sub_distrib, Finset.sum_add_distrib,
    ← Finset.mul_sum, ← sum_inner, hv, real_inner_smul_left, real_inner_self_eq_norm_sq,
    Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  ring

theorem saturation (x : ι → E) (v : E) (hv : ∑ i, x i = (Fintype.card ι : ℝ) • v)
    (he : ∑ i, ‖x i‖^2 = (Fintype.card ι : ℝ) * ‖v‖^2) (j : ι) :
    x j = v := by
  have h := (Finset.single_le_sum (f := fun i => ‖x i - v‖^2)
    (fun _ _ => sq_nonneg _) (Finset.mem_univ j))
  rw [variance x v hv, he, sub_self] at h
  have h0 : ‖x j - v‖ = 0 := by nlinarith
  exact sub_eq_zero.mp (norm_eq_zero.mp h0)

end Shell417

#print axioms Shell417.minimum
#print axioms Shell417.variance
#print axioms Shell417.saturation
