import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/- Finite measurements, visibility and the width of a physical record.
   The positive response on each bin is stated as an expectation bound
   for unit directions, independently of the device model. -/
namespace Motion
open Finset Real

theorem disk (r b : ℝ)
    (test : ∀ u v : ℝ, u^2 + v^2 = 1 → u*r + v*b ≤ 1) :
    r^2 + b^2 ≤ 1 := by
  by_contra! bad
  let t := √(r^2+b^2)
  have t0 : 0 ≤ t := Real.sqrt_nonneg _
  have ht : t^2 = r^2+b^2 := Real.sq_sqrt (by linarith)
  have h : 1 < t := by nlinarith
  have ht0 : t ≠ 0 := by linarith
  have unit : (r/t)^2+(b/t)^2 = 1 := by
    rw [div_pow, div_pow, ← add_div, ← ht, div_self (pow_ne_zero 2 ht0)]
  have g := test (r/t) (b/t) unit
  rw [div_mul_eq_mul_div, div_mul_eq_mul_div, ← add_div] at g
  have k := (div_le_iff₀ (show 0 < t by linarith)).mp g
  nlinarith

theorem accumulate (u v x y a b t : ℝ)
    (h : u*x+v*a ≤ t) (g : -u*y+v*b ≤ 1-t) :
    u*(x-y)+v*(a+b) ≤ 1 := by
  linarith

variable {ι : Type} (s : Finset ι) (p : ι → ℝ)

theorem mean_square (x : ι → ℝ) (hp : ∀ i ∈ s, 0 ≤ p i)
    (one : ∑ i ∈ s, p i = 1) :
    (∑ i ∈ s, p i*x i)^2 ≤ ∑ i ∈ s, p i*(x i)^2 := by
  let c := ∑ i ∈ s, p i*x i
  have h : 0 ≤ ∑ i ∈ s, (p i*(x i)^2 - 2*c*(p i*x i) + c^2*p i) := by
    apply Finset.sum_nonneg
    intro i hi
    nlinarith [mul_nonneg (hp i hi) (sq_nonneg (x i-c))]
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, one] at h
  change c^2 ≤ _
  change 0 ≤ _ - 2*c*c + c^2*1 at h
  linarith

theorem visibility (r b : ι → ℝ) (hp : ∀ i ∈ s, 0 ≤ p i)
    (one : ∑ i ∈ s, p i = 1) (bin : ∀ i ∈ s, (r i)^2+(b i)^2 ≤ 1) :
    (∑ i ∈ s, p i*r i)^2 + (∑ i ∈ s, p i*(b i)^2) ≤ 1 := by
  apply le_trans (add_le_add_left (mean_square s p r hp one) _)
  rw [← sum_add_distrib]
  calc
    _ ≤ ∑ i ∈ s, p i := by
      apply Finset.sum_le_sum
      intro i hi
      nlinarith [mul_le_mul_of_nonneg_left (bin i hi) (hp i hi)]
    _ = 1 := one

theorem signed_square (a b : ι → ℝ) (hp : ∀ i ∈ s, 0 ≤ p i) :
    (∑ i ∈ s, p i*(a i*b i))^2 ≤
    (∑ i ∈ s, p i*(a i)^2) * (∑ i ∈ s, p i*(b i)^2) := by
  let u := ∑ i ∈ s, p i*(a i)^2
  let v := ∑ i ∈ s, p i*(b i)^2
  let w := ∑ i ∈ s, p i*(a i*b i)
  have aux (x y : ℝ) : 0 ≤ x^2*u - 2*x*y*w + y^2*v := by
    unfold u v w
    rw [mul_sum, mul_sum, mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
    apply Finset.sum_nonneg
    intro i hi
    nlinarith [mul_nonneg (hp i hi) (sq_nonneg (x*a i-y*b i))]
  change w^2 ≤ u*v
  have hv : 0 ≤ v := by nlinarith [aux 0 1]
  rcases hv.eq_or_lt with h | h
  · have hw : w = 0 := by
      by_contra hw
      have hww := sq_pos_of_ne_zero hw
      have hu : 0 ≤ u := by nlinarith [aux 1 0]
      have j := aux w (u+1)
      rw [← h] at j
      nlinarith [mul_nonneg hu hww.le]
    rw [hw, ← h]
    norm_num
  · apply le_of_mul_le_mul_left _ h
    nlinarith [aux v w]

theorem predictability (r b : ι → ℝ) (hp : ∀ i ∈ s, 0 ≤ p i)
    (one : ∑ i ∈ s, p i = 1) (bin : ∀ i ∈ s, (r i)^2+(b i)^2 ≤ 1) :
    (∑ i ∈ s, p i*r i)^2 + (∑ i ∈ s, p i*|b i|)^2 ≤ 1 := by
  have h := mean_square s p (fun i => |b i|) hp one
  simp only [sq_abs] at h
  linarith [visibility s p r b hp one bin]

theorem record (r b z : ι → ℝ) (hp : ∀ i ∈ s, 0 ≤ p i)
    (one : ∑ i ∈ s, p i = 1) (bin : ∀ i ∈ s, (r i)^2+(b i)^2 ≤ 1) :
    (∑ i ∈ s, p i*(z i*b i))^2 ≤
      (∑ i ∈ s, p i*(z i)^2) * (1-(∑ i ∈ s, p i*r i)^2) := by
  refine (signed_square s p z b hp).trans ?_
  apply mul_le_mul_of_nonneg_left
  · linarith [visibility s p r b hp one bin]
  · exact sum_nonneg fun i hi => mul_nonneg (hp i hi) (sq_nonneg _)

theorem contrast_width (d c v : ℝ)
    (h : (d/2)^2 ≤ (v+(d/2)^2)*(1-c^2)) :
    d^2*c^2 ≤ 4*v*(1-c^2) := by
  linarith

theorem binary_tight (a b c : ℝ) (h : b^2+c^2 = 1) :
    (2*a*b)^2*c^2 = 4*(a^2*(1-b^2))*(1-c^2) := by
  linear_combination 4*a^2*h

theorem recoil_cost (d c v : ℝ)
    (hd : 14.8 ≤ d) (hc : 0.98 ≤ c) (hv : 0 ≤ v)
    (h : d^2*c^2 ≤ 4*v*(1-c^2)) :
    36^2 < v := by
  have hc' : (0.98:ℝ)^2 ≤ c^2 := by nlinarith
  have hd' : (14.8:ℝ)^2 ≤ d^2 := by nlinarith
  have a := mul_le_mul_of_nonneg_left hc' hv
  have g := mul_le_mul hd' hc' (sq_nonneg _) (sq_nonneg d)
  linarith

theorem derivative (x a b c d : ℝ) :
    5*(3*a-3*x*b+x^2*c)-x*(-x*c+x^2*d)
    = 15*a-15*x*b+6*x^2*c-x^3*d := by ring

theorem rate_error (h e U m : ℝ) (hU : 0 ≤ U)
    (he : e ≤ 6*U*h) (hm : m ≤ 6*U*(2*e+h)) :
    m ≤ 72*U^2*h+6*U*h := by
  nlinarith [mul_le_mul_of_nonneg_left he hU]

theorem attraction (d e a : ℝ) (hd : 14.817 < d)
    (he : e ≤ 0.00001) (ha : d-2*e ≤ a) : 14.8 < a := by linarith

theorem separate_work (d e a : ℝ) (hd : 923/30720 ≤ d)
    (he : e ≤ 0.00001) (ha : d-2*e ≤ a) : 0.03 < a := by linarith

end Motion
