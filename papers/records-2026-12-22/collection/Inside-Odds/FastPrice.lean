import AtlasLaw

noncomputable section

namespace FastPrice

private lemma phaseLoss (t x : ℝ) (ht : 0 < t) :
    1 - Real.cos (t * x) ≤ 2 * t * max (-x) 0 + t * x := by
  have e := Real.abs_cos_sub_cos_le 0 (t * x)
  rw [Real.cos_zero, zero_sub, abs_neg, abs_mul, abs_of_pos ht] at e
  refine ((le_abs_self _).trans e).trans ?_
  rcases le_total 0 x with hx | hx
  · rw [abs_of_nonneg hx, max_eq_right (neg_nonpos.mpr hx)]
    simp
  · rw [abs_of_nonpos hx, max_eq_left (neg_nonneg.mpr hx)]
    exact le_of_eq (by ring)

private lemma contact (a y : ℝ) : Real.exp a * (y - a + 1) ≤ Real.exp y := by
  have e := mul_le_mul_of_nonneg_left (Real.add_one_le_exp (y - a)) (Real.exp_pos a).le
  rwa [← Real.exp_add, add_sub_cancel] at e

private lemma support (a x : ℝ) :
    (Real.exp a - a) + (Real.exp a - 1) * (max (-x) 0 - a) - x ≤ Real.exp (-x) := by
  rcases le_total 0 x with hx | hx
  · rw [max_eq_right (neg_nonpos.mpr hx)]
    have e := contact a 0
    rw [Real.exp_zero] at e
    linarith [Real.add_one_le_exp (-x)]
  · rw [max_eq_left (neg_nonneg.mpr hx)]
    linarith [contact a (-x)]

/-- A one-sided upper limit on the real overlap already suffices.
    Energies are centered and expressed in inverse-temperature units. -/
theorem robust {κ : Type*} [Fintype κ] (w x : κ → ℝ) (t a : ℝ)
    (ht : 0 < t) (ha : 0 ≤ a) (hw : ∀ j, 0 ≤ w j) (hs : ∑ j, w j = 1)
    (hc : ∑ j, w j * x j = 0)
    (hm : 2 * t * a ≤ 1 - ∑ j, w j * Real.cos (t * x j)) :
    Real.exp a - a ≤ ∑ j, w j * Real.exp (-x j) := by
  have phase : (∑ j, (w j - w j * Real.cos (t * x j))) ≤
      ∑ j, (2 * t * (w j * max (-x j) 0) + t * (w j * x j)) := by
    refine Finset.sum_le_sum fun j _ => ?_
    linarith only [mul_le_mul_of_nonneg_left (phaseLoss t (x j) ht) (hw j)]
  rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum,
    hs, hc, mul_zero, add_zero] at phase
  have enough := (mul_le_mul_iff_right₀ (by positivity : 0 < 2 * t)).mp (hm.trans phase)
  have price : (∑ j, ((Real.exp a - a) * w j +
      (Real.exp a - 1) * (w j * max (-x j) 0 - a * w j) - w j * x j)) ≤
      ∑ j, w j * Real.exp (-x j) := by
    refine Finset.sum_le_sum fun j _ => ?_
    linarith only [mul_le_mul_of_nonneg_left (support a (x j)) (hw j)]
  simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
    hs, hc, mul_one, sub_zero] at price
  exact (le_add_of_nonneg_right
    (mul_nonneg (sub_nonneg.mpr (Real.one_le_exp ha)) (sub_nonneg.mpr enough))).trans price

/-- An exactly vanishing real overlap imposes an exponential price at small times. -/
theorem exponential {κ : Type*} [Fintype κ] (w x : κ → ℝ) (t : ℝ)
    (ht : 0 < t) (hw : ∀ j, 0 ≤ w j) (hs : ∑ j, w j = 1)
    (hc : ∑ j, w j * x j = 0) (hm : ∑ j, w j * Real.cos (t * x j) = 0) :
    Real.exp (1 / (2 * t)) - 1 / (2 * t) ≤ ∑ j, w j * Real.exp (-x j) := by
  apply robust w x t _ ht (by positivity) hw hs hc
  rw [hm, sub_zero]
  exact le_of_eq (by field_simp)

/-- A quadratic consequence valid at every positive time. -/
theorem faster {κ : Type*} [Fintype κ] (w x : κ → ℝ) (t : ℝ)
    (ht : 0 < t) (hw : ∀ j, 0 ≤ w j) (hs : ∑ j, w j = 1)
    (hc : ∑ j, w j * x j = 0) (hm : ∑ j, w j * Real.cos (t * x j) = 0) :
    1 + 1 / (8 * t ^ 2) ≤ ∑ j, w j * Real.exp (-x j) := by
  refine le_trans ?_ (exponential w x t ht hw hs hc hm)
  have e := Real.quadratic_le_exp_of_nonneg (by positivity : 0 ≤ 1 / (2 * t))
  rw [show 1 / (8 * t ^ 2) = (1 / (2 * t)) ^ 2 / 2 by field_simp; ring]
  linarith only [e]

theorem speed {κ : Type*} [Fintype κ] (w x : κ → ℝ) (t : ℝ)
    (ht : 0 < t) (hw : ∀ j, 0 ≤ w j) (hs : ∑ j, w j = 1)
    (hc : ∑ j, w j * x j = 0) (hm : ∑ j, w j * Real.cos (t * x j) = 0) :
    1 + 1 / (64 * t ^ 2) ≤ ∑ j, w j * Real.exp (-x j) := by
  refine le_trans ?_ (faster w x t ht hw hs hc hm)
  exact add_le_add_right (one_div_le_one_div_of_le (by positivity)
    (mul_le_mul_of_nonneg_right (by norm_num : (8 : ℝ) ≤ 64) (sq_nonneg t))) 1

end FastPrice

#print axioms FastPrice.robust
#print axioms FastPrice.exponential
#print axioms FastPrice.faster
#print axioms FastPrice.speed

