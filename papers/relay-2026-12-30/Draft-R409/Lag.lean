import InsideKernel.Law

namespace Lag409

variable {ι : Type*} [Fintype ι]

theorem oneHidden [Nonempty ι] (d : ι → ℝ) (b : ℝ)
    (h : ∑ i, d i ≤ b) :
    ∃ i, (Fintype.card ι : ℝ) * d i ≤ b := by
  by_contra! hall
  have w := Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty
    (fun i _ => hall i)
  rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, ← Finset.mul_sum] at w
  exact w.not_ge (mul_le_mul_of_nonneg_left h (by positivity))

theorem summedContacts (d c a : ι → ℝ) (k e : ℝ)
    (contact : ∑ i, c i ≤ k) (action : ∑ i, a i ≤ e)
    (localBound : ∀ i, d i ≤ 2 * (c i + a i)) :
    ∑ i, d i ≤ 2 * (k + e) := by
  refine (Finset.sum_le_sum (s := Finset.univ) (fun i _ => localBound i)).trans ?_
  rw [← Finset.mul_sum, Finset.sum_add_distrib]
  linarith

theorem phaseAverage (p q : ι → ℝ) (w : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i) (h : ∀ i, p i ≤ 3 * q i) :
    ∑ i, w i * p i ≤ 3 * ∑ i, w i * q i := by
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum (fun i _ => ?_)
  linarith [mul_le_mul_of_nonneg_left (h i) (hw i)]

theorem visible (change prob rate coverage : ℝ)
    (h : change^2 ≤ 4 * prob) (t : prob ≤ 3 * (coverage * rate)) :
    change^2 ≤ 12 * coverage * rate := by
  linarith

end Lag409

#print axioms Lag409.oneHidden
#print axioms Lag409.summedContacts
#print axioms Lag409.phaseAverage
#print axioms Lag409.visible
