import Mathlib

/-! Scalar core of the global work comparison. The spectral and locality
reductions producing the hypotheses are separate arguments on paper. -/
namespace Common
open Finset

theorem transfer_price {ι : Type*} (s : Finset ι) (b w f : ι → ℝ)
    (c p L m W δ g : ℝ)
    (pos : ∀ i ∈ s, 0 ≤ b i) (tot : ∑ i ∈ s, b i = 1)
    (width : ∀ i ∈ s, w i ≤ W)
    (cap : ∀ i ∈ s, L * f i - m * w i ≤ g)
    (hp : p ≤ ∑ i ∈ s, b i * f i)
    (hc : (m-1)*W + ∑ i ∈ s, b i * w i - W*δ ≤ c)
    (hl : 0 ≤ L) (hm : 1 ≤ m) : L*p-c ≤ g+W*δ := by
  have bound : L * (∑ i ∈ s, b i * f i) - m * (∑ i ∈ s, b i * w i) ≤ g := by
    rw [mul_sum, mul_sum, ← sum_sub_distrib]
    calc
      _ ≤ ∑ i ∈ s, b i * g := by
        apply sum_le_sum
        intro i hi
        convert mul_le_mul_of_nonneg_left (cap i hi) (pos i hi) using 1
        ring
      _ = g := by rw [← sum_mul, tot, one_mul]
  have avg : ∑ i ∈ s, b i * w i ≤ W := by
    calc
      _ ≤ ∑ i ∈ s, b i * W := sum_le_sum fun i hi =>
        mul_le_mul_of_nonneg_left (width i hi) (pos i hi)
      _ = W := by rw [← sum_mul, tot, one_mul]
  linarith [mul_le_mul_of_nonneg_left hp hl, mul_le_mul_of_nonneg_left avg (sub_nonneg.mpr hm)]

theorem variance (s lo hi b : ℝ) (h : s ≤ (b-lo)*(hi-b)) :
    4*s ≤ (hi-lo)^2 := by
  nlinarith [sq_nonneg (2*b-lo-hi)]

theorem flip_average {ι : Type*} (s : Finset ι) (w flips : ι → ℝ)
    (b W q n p : ℝ) (hb : 0 ≤ b) (hw : ∀ i ∈ s, 0 ≤ w i)
    (hf : ∀ i ∈ s, flips i ≤ 2*b)
    (var : 4 * (∑ i ∈ s, w i) ≤ W^2)
    (d : 2*n*q*p ≤ ∑ i ∈ s, w i * flips i) :
    4*n*q*p ≤ b*W^2 := by
  have h : ∑ i ∈ s, w i * flips i ≤ (∑ i ∈ s, w i) * (2*b) := by
    rw [sum_mul]
    exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hf i hi) (hw i hi)
  linarith [mul_le_mul_of_nonneg_left var hb]

theorem positive_order (b n q p W L c m : ℝ)
    (hn : 0 < n) (hq : 0 < q) (hp : 0 ≤ p) (h1 : p ≤ 1)
    (hm : 1 < m) (hW : 0 ≤ W) (hL : 0 < L)
    (cap : 4*n*q*p ≤ b*W^2)
    (hc : (m-1)*W ≤ c) (gain : 0 < L*p-c) :
    4*n*q*(m-1)^2 < b*L^2 := by
  have hm' : 0 < m-1 := sub_pos.mpr hm
  have A : (m-1)*W < L*p := by linarith
  have B : ((m-1)*W)^2 < (L*p)^2 := by
    exact pow_lt_pow_left₀ A (mul_nonneg hm'.le hW) (by decide)
  have J : 0 < W := by
    by_contra! h
    have : W = 0 := le_antisymm h hW
    rw [this] at A cap
    have pos : 0 < p := pos_of_mul_pos_right (by linarith : 0 < L*p) hL.le
    have hh : 0 < 4*n*q*p := by positivity
    linarith
  have E : p^2 ≤ p := by nlinarith
  rw [mul_pow, mul_pow] at B
  have D := lt_of_lt_of_le B (mul_le_mul_of_nonneg_left E (sq_nonneg L))
  apply lt_of_mul_lt_mul_right _ (show 0 ≤ W^2 from sq_nonneg W)
  linarith [mul_lt_mul_of_pos_left D (show 0 < 4*n*q by positivity),
    mul_le_mul_of_nonneg_left cap (sq_nonneg L)]

theorem swap_gain (L m y f η d p c : ℝ)
    (hL : 0 ≤ L) (hp : (1-η)*f ≤ p) (hc : c ≤ m*y+d) :
    L*f-m*y-(L*f*η+d) ≤ L*p-c := by
  linarith [mul_le_mul_of_nonneg_left hp hL]

end Common
#print axioms Common.transfer_price
#print axioms Common.variance
#print axioms Common.flip_average
#print axioms Common.positive_order
#print axioms Common.swap_gain
