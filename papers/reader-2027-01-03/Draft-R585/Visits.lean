import Mathlib

namespace Visits

open Finset

theorem parity_zero {ι : Type*} [Fintype ι] (p : ι → ℝ) :
    ∑ i, (p i + -p i) = 0 := by simp

theorem parity_odd {ι : Type*} (s : Finset ι) (f g : ι → ℝ) (a d : ℝ)
    (change : ∀ i ∈ s, g i - f i = -a*d) :
    ∑ i ∈ s, f i - ∑ i ∈ s, g i = s.card * a*d := by
  rw [← sum_sub_distrib]
  calc
    _ = ∑ _i ∈ s, a*d := by
      apply sum_congr rfl
      intro i hi
      linarith [change i hi]
    _ = _ := by simp [mul_assoc]

theorem full_gap : (16:ℝ)*(3/128)*1 = 3/8 := by norm_num

theorem timing {ι : Type*} (s : Finset ι) (loss : ι → ℝ)
    (hc : s.card = 10)
    (bound : ∀ i ∈ s, loss i ≤ 3.2*0.1^2/2) :
    0.84 ≤ Real.exp (-(∑ i ∈ s, loss i)) := by
  have h := sum_le_sum bound
  rw [sum_const, hc, nsmul_eq_mul] at h
  norm_num at h
  linarith [Real.add_one_le_exp (-(∑ i ∈ s, loss i))]

theorem margins (g x y d : ℝ) (low : 0.84 ≤ d)
    (h : |g - 1/2| ≤ 0.023) (small : |x-g| ≤ 0.01)
    (large : |y-(g+3/8*d)| ≤ 0.01) : x ≤ 0.54 ∧ 0.77 ≤ y := by
  rw [abs_le] at h small large
  constructor <;> linarith

theorem trace_product (Q U F : ℂ) (q : Q = U * F) :
    star Q * Q = (star U * U) * (star F * F) := by
  rw [q,star_mul]
  ring

end Visits
#print axioms Visits.parity_zero
#print axioms Visits.parity_odd
#print axioms Visits.full_gap
#print axioms Visits.timing
#print axioms Visits.margins
#print axioms Visits.trace_product
