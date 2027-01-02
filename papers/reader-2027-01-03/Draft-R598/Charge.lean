import Mathlib

open Finset

namespace NetRecord
variable {ι : Type*} [Fintype ι]

theorem sameRate (u x a : ℂ) (hn : a ≠ 0)
    (h : u*a = x*a) : u=x := mul_right_cancel₀ hn h

theorem pairSpread (p x : ι → ℝ) (h : ∑ i, p i = 1) :
    ∑ i, ∑ j, p i*p j*(x i-x j)^2 =
    2*((∑ i, p i*x i^2)-(∑ i, p i*x i)^2) := by
  have split : ∀ i j, p i*p j*(x i-x j)^2 =
      p i*x i^2*p j+p i*(p j*x j^2)-2*(p i*x i)*(p j*x j) := by
    intro i j; ring
  simp_rw [split, sum_sub_distrib, sum_add_distrib, ← mul_sum, h, mul_one]
  rw [← sum_mul, ← sum_mul, ← mul_sum, h]
  ring

theorem failure (p x : ι → ℝ) (A : ι → ι → ℝ) (C N L : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hn : 0 < N) (hc : 0 ≤ C)
    (hm : ∀ i j, C*(x i-x j)^2 ≤ L)
    (norm : ∑ i, p i = 1)
    (cap : ∀ i j, A i j ≤ Real.exp (-(C*(x i-x j)^2/N))) :
    2*((∑ i, p i*x i^2)-(∑ i, p i*x i)^2)*C/(N+L) ≤
    1 - ∑ i, ∑ j, p i*p j*A i j := by
  rw [← pairSpread p x norm]
  have one : ∑ i, ∑ j, p i*p j = 1 := by
    simp_rw [← mul_sum, norm, mul_one]
    exact norm
  rw [← one]
  simp_rw [sum_mul, sum_div, ← sum_sub_distrib]
  refine sum_le_sum (fun i _ => sum_le_sum (fun j _ => ?_))
  let a := C*(x i-x j)^2
  have ha : 0 ≤ a := mul_nonneg hc (sq_nonneg _)
  have le : (Real.exp (a/N))⁻¹ ≤ (1+a/N)⁻¹ := by
    have lb : (1:ℝ)+a/N ≤ Real.exp (a/N) := by linarith [Real.add_one_le_exp (a/N)]
    simpa using one_div_le_one_div_of_le (by positivity : 0 < 1+a/N) lb
  have eq : 1-(1+a/N)⁻¹ = a/(N+a) := by field_simp; ring
  have u := div_le_div_of_nonneg_left ha (show 0 < N+a by positivity)
      (show N+a ≤ N+L by linarith [show a ≤ L from hm i j])
  have c : A i j ≤ Real.exp (-(a/N)) := cap i j
  rw [Real.exp_neg] at c
  have t := mul_le_mul_of_nonneg_left
    (show a/(N+L) ≤ 1-A i j by linarith) (mul_nonneg (hp i) (hp j))
  dsimp [a] at t
  rw [mul_sub, mul_one, ← mul_div_assoc] at t
  convert t using 1
  ring

end NetRecord
#print axioms NetRecord.sameRate
#print axioms NetRecord.pairSpread
#print axioms NetRecord.failure
