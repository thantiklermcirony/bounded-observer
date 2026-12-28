import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith

/-!
R343. Algebraic witness for two banks with nonnegative phase responses.
A Fourier reduction supplies the constant and top terms in each bank.
The bound does not assume equal bank means or real coefficients.
-/

namespace Banks343

open scoped ComplexConjugate

/-- Evaluate at a minimizing phase to convert a nonnegative response to
a bound on its complex amplitude. -/
theorem phase {x : ℝ} {a : ℂ}
    (h : ∀ u : ℂ, ‖u‖ = 1 → 0 ≤ x + 2 * (a * u).re) :
    2 * ‖a‖ ≤ x := by
  by_cases ha : a = 0
  · simpa [ha] using h 1 norm_one
  let u : ℂ := -(‖a‖ : ℂ) / a
  have hu : ‖u‖ = 1 := by
    unfold u
    rw [norm_div, norm_neg, Complex.norm_real, Real.norm_eq_abs,
        abs_of_nonneg (norm_nonneg _), div_self (norm_ne_zero_iff.mpr ha)]
  have au : a * u = -(‖a‖ : ℂ) := by
    unfold u
    rw [← mul_div_assoc, mul_comm, mul_div_cancel_right₀ _ ha]
  have p := h u hu
  rw [au, Complex.neg_re, Complex.ofReal_re] at p
  linarith only [p]

variable {ι : Type*} [Fintype ι]
variable {x y : ι → ℝ} {a b : ι → ℂ}

/-- No sign assumptions on the means are needed beyond the two amplitude
inequalities. Arbitrary nonnegative mixture weights can be absorbed into
either bank. -/
theorem convolution (hx : ∀ i, 2 * ‖a i‖ ≤ x i) (hy : ∀ i, 2 * ‖b i‖ ≤ y i) :
    4 * ‖∑ i, a i * conj (b i)‖ ≤ ∑ i, x i * y i := by
  apply le_trans (mul_le_mul_of_nonneg_left (norm_sum_le _ _) (by norm_num : (0:ℝ) ≤ 4))
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum ?_
  intro i _
  rw [norm_mul, Complex.norm_conj]
  have xp : 0 ≤ x i := le_trans (by positivity) (hx i)
  have h := mul_le_mul (hx i) (hy i) (by positivity) xp
  linarith only [h]

/-- The bound follows directly from pointwise positivity of the reduced
responses on the complex unit circle. -/
theorem nonnegative
    (hx : ∀ i, ∀ u : ℂ, ‖u‖ = 1 → 0 ≤ x i + 2 * (a i * u).re)
    (hy : ∀ i, ∀ u : ℂ, ‖u‖ = 1 → 0 ≤ y i + 2 * (b i * u).re) :
    4 * ‖∑ i, a i * conj (b i)‖ ≤ ∑ i, x i * y i :=
  convolution (fun i => phase (hx i)) (fun i => phase (hy i))

/-- The quoted decimal limits are exact rational inputs to this implication. -/
theorem exclusion {c dc : ℝ} (top : 0.06541990 ≤ c) (mean : dc ≤ 0.20191930) :
    dc < 4 * c := by
  linarith only [top, mean]

/-- No finite decomposition into such pairs reaches both limits. -/
theorem obstruction
    (hx : ∀ i, ∀ u : ℂ, ‖u‖ = 1 → 0 ≤ x i + 2 * (a i * u).re)
    (hy : ∀ i, ∀ u : ℂ, ‖u‖ = 1 → 0 ≤ y i + 2 * (b i * u).re)
    (top : 0.06541990 ≤ ‖∑ i, a i * conj (b i)‖)
    (mean : ∑ i, x i * y i ≤ 0.20191930) : False :=
  (exclusion top mean).not_ge (nonnegative hx hy)

#print axioms phase
#print axioms convolution
#print axioms nonnegative
#print axioms exclusion
#print axioms obstruction

end Banks343
