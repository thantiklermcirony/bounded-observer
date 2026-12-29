import Mathlib

/-! Finite moments and a bounded readout. -/
namespace Layers382
open Finset Real
noncomputable section

theorem moments (m d : ℕ) (b : ℝ) (h : d < m) :
    (∑ j ∈ range (m+1), (-1:ℝ)^(m-j) * (m.choose j : ℝ) * (b+2*j)^d) = 0 := by
  have hh := congrFun (fwdDiff_iter_pow_eq_zero_of_lt (R:=ℝ) h) (b/2)
  rw [fwdDiff_iter_eq_sum_shift] at hh
  change _ = (0:ℝ) at hh
  rw [← mul_zero ((2:ℝ)^d), ← hh, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _
  rw [show b+2*(j:ℝ) = 2*(b/2+(j:ℝ)) by ring, mul_pow, zsmul_eq_mul, nsmul_eq_mul]
  push_cast
  ring

theorem fourth (n p : ℝ) (hn : 4 ≤ n) (hp : 1 ≤ n*p) :
    (n-1)*(3*(n-2)-2*n*p)/(n*(n-3)) ≤ 3 := by
  rw [div_le_iff₀ (mul_pos (by linarith : 0 < n) (by linarith : 0 < n-3))]
  linarith only [hn, mul_le_mul_of_nonneg_left hp (show 0 ≤ n-1 by linarith)]

theorem absolute (x : ℝ) :
    9*x^2 - x^4 ≤ 6*√3*|x| := by
  have h := mul_nonneg (mul_nonneg (abs_nonneg x) (sq_nonneg (|x|-√3)))
    (show 0 ≤ |x|+2*√3 by positivity)
  have s : (√3)^2 = 3 := sq_sqrt (by norm_num)
  have key : |x|^4-9*|x|^2+6*√3*|x| =
      |x| * (|x|-√3)^2*(|x|+2*√3) := by
    linear_combination (3*|x|^2 - 2*√3*|x|)*s
  rw [show |x|^4 = x^4 by rw [show 4 = 2 * 2 from rfl, pow_mul, sq_abs, pow_mul], sq_abs] at key
  linarith

theorem mark {I : Type*} [Fintype I] (p x : I → ℝ)
    (hp : ∀ i, 0 ≤ p i) (h2 : ∑ i, p i * (x i)^2 = 1)
    (h4 : ∑ i, p i * (x i)^4 ≤ 3) :
    1 ≤ √3 * ∑ i, p i * |x i| := by
  have h : 9 * (∑ i, p i * (x i)^2) - (∑ i, p i * (x i)^4) ≤
      6*√3 * ∑ i, p i * |x i| := by
    simp only [Finset.mul_sum, ← Finset.sum_sub_distrib]
    apply Finset.sum_le_sum
    intro i _
    linarith only [mul_le_mul_of_nonneg_left (absolute (x i)) (hp i)]
  linarith

theorem signed_bound (d s e : ℝ) (hd : 1 ≤ √3*d) (hs : 995/1000 ≤ s)
    (he : e ≤ √3*(3/10)^2*√(1+(3/10)^2)) :
    18/100 ≤ 2*(3/10)*s*d - e := by
  have ha : √3 ≤ 1733/1000 := by
    apply le_of_sq_le_sq _ (by norm_num)
    rw [sq_sqrt (by norm_num)]
    norm_num
  have hb : √(1+(3/10)^2) ≤ 1045/1000 := by
    apply le_of_sq_le_sq _ (by norm_num)
    rw [sq_sqrt (by norm_num)]
    norm_num
  have dp : 0 ≤ d := by
    by_contra! h
    linarith [mul_nonpos_of_nonneg_of_nonpos (Real.sqrt_nonneg 3) h.le]
  have dl := mul_le_mul_of_nonneg_right ha dp
  have eu := mul_le_mul (mul_le_mul_of_nonneg_right ha (sq_nonneg ((3:ℝ)/10)))
    hb (by positivity) (by norm_num)
  linarith only [dl,hd,he,eu,mul_le_mul_of_nonneg_right hs dp]

end
end Layers382

#print axioms Layers382.moments
#print axioms Layers382.fourth
#print axioms Layers382.absolute
#print axioms Layers382.mark
#print axioms Layers382.signed_bound
