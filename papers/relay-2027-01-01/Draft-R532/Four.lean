import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside532.Four
open Finset

theorem envelope (a b c : ℝ) (h : |c| ≤ 1) :
    2* |a*b*c| ≤ a^2+b^2 := by
  rw [abs_mul]
  have ht := mul_le_of_le_one_right (abs_nonneg (a*b)) h
  have base : 2* |a*b| ≤ a^2+b^2 := by
    rw [abs_mul]
    nlinarith [sq_nonneg (|a|-|b|),sq_abs a,sq_abs b]
  linarith

theorem deficit (a b c : ℝ) :
    4* |a*b*c| ≤ (a*b*c)^2+a^2+b^2+c^2 := by
  have h : (|a| * |b| * |c| - |a|)^2 + (|b|-|c|)^2 +
      2* |b| * |c| * (|a|-1)^2 =
      (|a| * |b| * |c|)^2+|a|^2+|b|^2+|c|^2 - 4* |a| * |b| * |c| := by ring
  have pos : 0 ≤ 2* |b| * |c| * (|a|-1)^2 := by positivity
  rw [← sq_abs (a*b*c),abs_mul,abs_mul]
  linarith [sq_abs a,sq_abs b,sq_abs c,
    sq_nonneg (|a| * |b| * |c| - |a|),sq_nonneg (|b|-|c|)]

variable {I : Type} [Fintype I]
theorem weightedSquare (p x : I → ℝ) (pos : ∀ i, 0 ≤ p i)
    (one : ∑ i, p i = 1) :
    (∑ i, p i*x i)^2 ≤ ∑ i, p i*x i^2 := by
  let z := ∑ i, p i*x i
  have q : 0 ≤ ∑ i, (p i*x i^2 - (p i*x i)*(2*z) + p i*z^2) := by
    apply sum_nonneg
    intro i _
    nlinarith [mul_nonneg (pos i) (sq_nonneg (x i-z))]
  rw [sum_add_distrib,sum_sub_distrib,← sum_mul,← sum_mul,one] at q
  dsimp [z] at q
  nlinarith

theorem bitCost (p b e : I → ℝ) (pos : ∀ i, 0 ≤ p i)
    (one : ∑ i, p i = 1) (est : ∀ i, b i^2 ≤ 1-2*e i) :
    (∑ i, p i*b i)^2 ≤ 1-2*∑ i, p i*e i := by
  apply le_trans (weightedSquare p b pos one)
  have h := sum_le_sum (s := (univ : Finset I))
    (fun i _ => mul_le_mul_of_nonneg_left (est i) (pos i))
  simp only [mul_sub,mul_one,← mul_assoc] at h
  simp_rw [mul_comm _ (2:ℝ), mul_assoc (2:ℝ)] at h
  rw [sum_sub_distrib,← mul_sum,one] at h
  exact h

theorem comparison (d r w e fail : ℝ) (mass : 0 < r)
    (dist : d*fail ≤ r*e)
    (bit : (w/r)^2 ≤ 1-2*e) :
    d*fail ≤ r-w := by
  have h : w^2 ≤ (1-2*e)*r^2 := by
    rw [div_pow] at bit
    exact (div_le_iff₀ (by positivity : 0 < r^2)).mp bit
  apply dist.trans
  apply le_of_mul_le_mul_left _ mass
  nlinarith [sq_nonneg (r-w)]

theorem whole (d c r w g fail : ℝ) (dpos : 0 < d) (dc : 1 ≤ c*d)
    (price : 4 ≤ c) (total : r ≤ 1) (score : w ≤ r)
    (word : d*fail ≤ r-w) (three : 4*r-3 ≤ g+fail) :
    1-c*(1-w) ≤ g := by
  have h : fail ≤ c*(r-w) := by
    apply le_of_mul_le_mul_left _ dpos
    nlinarith [mul_le_mul_of_nonneg_right dc (sub_nonneg.mpr score)]
  nlinarith [mul_le_mul_of_nonneg_right price (sub_nonneg.mpr total)]

theorem fixed64 (r w g fail : ℝ) (total : r ≤ 1) (score : w ≤ r)
    (word : (11/32)*fail ≤ r-w) (three : 4*r-3 ≤ g+fail)
    (observed : 99/100 ≤ w) : 24/25 ≤ g := by
  have h := whole (11/32) 4 r w g fail (by norm_num) (by norm_num)
    (by norm_num) total score word three
  linarith

end Inside532.Four

#print axioms Inside532.Four.envelope
#print axioms Inside532.Four.deficit
#print axioms Inside532.Four.weightedSquare
#print axioms Inside532.Four.bitCost
#print axioms Inside532.Four.comparison
#print axioms Inside532.Four.whole
#print axioms Inside532.Four.fixed64
