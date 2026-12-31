import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside529.Witness

open Finset

theorem pointwise (a b c u : ℝ) :
    4*u^3*(a*b*c) ≤ (a*b*c)^2+u^4*(a^2+b^2+c^2) := by
  rcases le_total 0 (b*c) with h|h
  · have p := mul_nonneg (sq_nonneg u) (mul_nonneg h (sq_nonneg (a-u)))
    linarith only [p,sq_nonneg (a*b*c-u^2*a),sq_nonneg (u^2*(b-c))]
  · have p := mul_nonpos_of_nonpos_of_nonneg h (mul_nonneg (sq_nonneg u) (sq_nonneg (a+u)))
    linarith only [p,sq_nonneg (a*b*c+u^2*a),sq_nonneg (u^2*(b+c))]

variable {I : Type} [Fintype I]

theorem agreement (w a b c : I → ℝ) (u : ℝ) (hw : ∀ i, 0 ≤ w i)
    (bound : ∑ i, w i*(a i^2+b i^2+c i^2) ≤ 3)
    (mean : ∑ i, w i*(a i*b i*c i)=u) :
    u^4 ≤ ∑ i, w i*(a i*b i*c i)^2 := by
  have h : 4*u^3*(∑ i, w i*(a i*b i*c i)) ≤
      (∑ i, w i*(a i*b i*c i)^2)+u^4*(∑ i, w i*(a i^2+b i^2+c i^2)) := by
    rw [mul_sum,mul_sum,← sum_add_distrib]
    apply sum_le_sum
    intro i _
    linarith only [mul_le_mul_of_nonneg_left (pointwise (a i) (b i) (c i) u) (hw i)]
  rw [mean] at h
  linarith only [h,mul_le_mul_of_nonneg_left bound (by positivity : 0 ≤ u^4)]

theorem ceiling (x y z : ℝ) (h : z^2 ≤ 1) :
    x*y*z ≤ (x^2+y^2)/2 := by
  linarith only [sq_nonneg (x-y*z),mul_le_mul_of_nonneg_left h (sq_nonneg y)]

theorem dimension (a b c : I → ℝ) (d f q : ℝ)
    (nn : ∀ i, 0 ≤ b i*c i)
    (mass : ∑ i, b i*c i ≤ 1)
    (dim : ∑ i, a i^2 ≤ d)
    (m : ∑ i, a i*(b i*c i)=f)
    (energy : ∑ i, (a i*(b i*c i))^2=q) :
    f^4 ≤ d*q := by
  let t := fun i => Real.sqrt (b i*c i)
  have ht (i : I) : t i^2=b i*c i := Real.sq_sqrt (nn i)
  have hm : ∑ i, (a i*t i)*t i=f := by
    simp_rw [mul_assoc,← sq,ht]
    exact m
  have h1 := sum_mul_sq_le_sq_mul_sq (univ : Finset I) (fun i => a i*t i) t
  rw [hm] at h1
  have ht' : ∑ i, t i^2 ≤ 1 := by simp_rw [ht]; exact mass
  have h2 : f^2 ≤ ∑ i, a i*(a i*(b i*c i)) := by
    have h3 := h1.trans (mul_le_mul_of_nonneg_left ht'
      (sum_nonneg (fun _ _ => sq_nonneg _)))
    rw [mul_one] at h3
    simp_rw [mul_pow, ht] at h3
    simpa only [sq, mul_assoc] using h3
  have h4 := sum_mul_sq_le_sq_mul_sq (univ : Finset I) a (fun i => a i*(b i*c i))
  rw [energy] at h4
  have hq : 0 ≤ q := energy ▸ (sum_nonneg (fun _ _ => sq_nonneg _))
  have h5 := (pow_le_pow_left₀ (sq_nonneg f) h2 2).trans (h4.trans (mul_le_mul_of_nonneg_right dim hq))
  linarith only [h5]

end Inside529.Witness

#print axioms Inside529.Witness.pointwise
#print axioms Inside529.Witness.agreement
#print axioms Inside529.Witness.ceiling
#print axioms Inside529.Witness.dimension
