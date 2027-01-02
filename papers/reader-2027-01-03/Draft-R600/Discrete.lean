import Mathlib

namespace LocalRecord
open Finset

def k2 (m n b : ℤ) := m - 4*n + 9*b
def k9 (m n b : ℤ) := m + n - 2*b

theorem exact_net (m n b : ℤ) :
    2*(k2 m n b - m) + 9*(k9 m n b - m) = n := by
  unfold k2 k9
  ring

theorem route_a (m n b : ℤ) :
    k2 m (n+1) b = k2 m n b - 4 ∧ k9 m (n+1) b = k9 m n b + 1 := by
  unfold k2 k9
  constructor <;> ring

theorem route_b (m n b : ℤ) :
    k2 m (n+1) (b+1) = k2 m n b + 5 ∧ k9 m (n+1) (b+1) = k9 m n b - 1 := by
  unfold k2 k9
  constructor <;> ring

theorem linear_combination (u v : ℝ) :
    689*(-4*u + v) + 697*(5*u - v) = 729*u - 8*v := by ring

theorem first_and_third :
    (729:ℝ)*2-8*9=1386 ∧ (729:ℝ)*2^3-8*9^3=0 := by norm_num

theorem odd_product (x y : ℝ) :
    729^2*2^6*x + (8:ℝ)^2*9^6*x - 2*729*8*(2*9)^3*y =
    5832^2 * (2*x - 2*y) := by ring

theorem triangular (j : ℝ) (hj : 1 ≤ j) :
    (2*j^3+j)/3 * (3/j^2) ≥ 2*j := by
  have hp : 0 < j := by linarith
  field_simp
  nlinarith

theorem indicator_variance (n k p : ℝ) (hn : 4 ≤ n) (hk : n/4 ≤ k)
    (hk' : k ≤ n) (hp : 0 ≤ p) :
    (n-k)/(k*(n-1)) * (1-p) ≤ 4/n := by
  have hk0 : 0 < k := by linarith
  have hn0 : 0 < n := by linarith
  have h1 : 0 < n-1 := by linarith
  rw [div_mul_eq_mul_div]
  apply (div_le_div_iff₀ (by positivity) hn0).mpr
  have hh := mul_nonneg (sub_nonneg.mpr hk') (mul_nonneg hp hn0.le)
  nlinarith [mul_nonneg (sub_nonneg.mpr hk) (show 0 ≤ 5*n-4 by linarith)]

theorem moments {ι : Type*} (s : Finset ι) (a b f : ι → ℝ) (m : ℝ) :
    (∑ i ∈ s, (a i ^ 2 - b i ^ 2) * (f i - m))^2 ≤
    (∑ i ∈ s, (a i - b i)^2) * (∑ i ∈ s, ((a i + b i)*(f i - m))^2) := by
  have e := Finset.sum_mul_sq_le_sq_mul_sq s (fun i => a i - b i)
    (fun i => (a i + b i)*(f i - m))
  convert e using 2
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem overlap (d v b : ℝ) (hv : 0 < v)
    (h : d^2 ≤ 4*(1-b)*(2*v+d^2/2)) :
    d^2/(8*v+2*d^2) ≤ 1-b := by
  apply (div_le_iff₀ (by positivity)).mpr
  linarith

end LocalRecord
#print axioms LocalRecord.exact_net
#print axioms LocalRecord.route_a
#print axioms LocalRecord.route_b
#print axioms LocalRecord.linear_combination
#print axioms LocalRecord.first_and_third
#print axioms LocalRecord.odd_product
#print axioms LocalRecord.triangular
#print axioms LocalRecord.indicator_variance
#print axioms LocalRecord.moments
#print axioms LocalRecord.overlap
