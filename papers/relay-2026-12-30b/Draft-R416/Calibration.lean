import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Calibration416

/-- A signed change of averaging rule has its largest absolute effect
    on a mixture no larger than on its most affected clock component. -/
theorem oneFrequency {ι : Type*} [Fintype ι] (w g : ι → ℝ) (M : ℝ)
    (p : ∀ i, 0 ≤ w i) (tot : ∑ i, w i = 1)
    (lim : ∀ i, |g i| ≤ M) : |∑ i, w i*g i| ≤ M := by
  calc
    _ ≤ ∑ i, |w i*g i| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ i, w i*M := Finset.sum_le_sum fun i _ => by
      rw [abs_mul,abs_of_nonneg (p i)]
      exact mul_le_mul_of_nonneg_left (lim i) (p i)
    _ = M := by rw [← Finset.sum_mul,tot,one_mul]

/-- Signed differences with small suffix sums can still be amplified
    by a trace whose successive readings oscillate. -/
theorem variation {ι : Type*} [Fintype ι] (s y : ι → ℝ) (M : ℝ)
    (lim : ∀ i, |s i| ≤ M) : |∑ i, s i*y i| ≤ M * ∑ i, |y i| := by
  rw [Finset.mul_sum]
  apply (Finset.abs_sum_le_sum_abs _ _).trans
  exact Finset.sum_le_sum fun i _ => by
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_right (lim i) (abs_nonneg _)

theorem splitLoss (a b u v : ℝ) (ha : 0 < a) (hb : 0 < b) :
    (u+v)^2 ≤ (1/a+1/b)*(a*u^2+b*v^2) := by
  apply le_of_mul_le_mul_left _ (mul_pos ha hb)
  field_simp
  nlinarith [sq_nonneg (a*u-b*v)]

theorem opposite (z : ℂ) (j q : ℕ) (hz : ‖z‖ = 1) (a b : ℝ)
    (ha : 0 < a) (hb : 0 < b) :
    ‖1+z^q‖^2 ≤ (1/a+1/b)*(a*‖1-z^j‖^2+b*‖1+z^(j+q)‖^2) := by
  have step : ‖1+z^q‖ ≤ ‖1-z^j‖ + ‖1+z^(j+q)‖ := by
    have h : z^j * (1+z^q) = -(1-z^j) + (1+z^(j+q)) := by
      rw [pow_add]
      ring
    have e := norm_add_le (-(1-z^j)) (1+z^(j+q))
    rw [← h, norm_mul, norm_pow, hz, one_pow, one_mul, norm_neg] at e
    exact e
  exact (pow_le_pow_left₀ (norm_nonneg _) step 2).trans (splitLoss _ _ _ _ ha hb)

theorem twice (u : ℂ) (hu : ‖u‖ = 1) : ‖1-u^2‖^2 ≤ 4*‖1+u‖^2 := by
  have s : ‖1-u‖ ≤ 2 := by
    have h := norm_sub_le (1 : ℂ) u
    rw [norm_one,hu] at h
    linarith
  rw [show 1-u^2=(1-u)*(1+u) by ring, norm_mul, mul_pow]
  exact mul_le_mul_of_nonneg_right (by nlinarith [norm_nonneg (1-u)]) (sq_nonneg _)

theorem parityFloor {ι : Type*} [Fintype ι] (w e f : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hf : ∀ i, |e i| ≤ f i) :
    |∑ i, w i*e i| ≤ ∑ i, w i*f i := by
  apply (Finset.abs_sum_le_sum_abs _ _).trans
  apply Finset.sum_le_sum
  intro i _
  rw [abs_mul,abs_of_nonneg (hw i)]
  exact mul_le_mul_of_nonneg_left (hf i) (hw i)

end Calibration416

#print axioms Calibration416.oneFrequency
#print axioms Calibration416.variation
#print axioms Calibration416.splitLoss
#print axioms Calibration416.opposite
#print axioms Calibration416.twice
#print axioms Calibration416.parityFloor
