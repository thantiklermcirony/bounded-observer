import Mathlib
namespace Horizon
open Finset

theorem series_tail {ι : Type*} (s : Finset ι) (c : ι → ℕ) (w : ι → ℝ) (D : ℕ)
    (h : ∀ i ∈ s, 0 ≤ w i) (hb : ∀ i ∈ s, D ≤ c i) :
    2^D * ∑ i ∈ s, w i ≤ ∑ i ∈ s, (2:ℝ)^(c i) * w i := by
  rw [mul_sum]
  exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_right
    (pow_le_pow_right₀ (by norm_num) (hb i hi)) (h i hi)

theorem measurements (a b c e d : ℝ) (he : e ≤ 1) (hd : 0 ≤ d)
    (h : d ≤ e/8) (u : |a-c| ≤ 2*d+d^2) (v : |b-c| ≤ 2*d+d^2) :
    |a-b| ≤ e := by
  rw [abs_le] at u v ⊢
  constructor <;> nlinarith

theorem flat_compare {ι : Type*} (s : Finset ι) (E p : ι → ℝ)
    (h : ∀ i ∈ s, ∀ j ∈ s, (E i-E j)*(p i-p j) ≤ 0) :
    (s.card:ℝ)*(∑ i ∈ s, E i*p i) ≤ (∑ i ∈ s, E i)*(∑ i ∈ s, p i) := by
  have hh : ∑ i ∈ s, ∑ j ∈ s, (E i-E j)*(p i-p j) ≤ 0 :=
    sum_nonpos fun i hi => sum_nonpos fun j hj => h i hi j hj
  have eq (i j : ι) : (E i-E j)*(p i-p j) =
    E i*p i - E i*p j - E j*p i + E j*p j := by ring
  simp_rw [eq,sum_add_distrib,sum_sub_distrib,sum_const,nsmul_eq_mul,← Finset.mul_sum,
    ← Finset.sum_mul] at hh
  rw [← Finset.mul_sum] at hh
  linarith

theorem cap {ι : Type*} (s : Finset ι) (E p u : ι → ℝ) (a : ℝ)
    (h : ∀ i ∈ s, 0 ≤ (E i-a)*(p i-u i))
    (mass : ∑ i ∈ s, p i = ∑ i ∈ s, u i) :
    ∑ i ∈ s, E i*u i ≤ ∑ i ∈ s, E i*p i := by
  have hh := sum_nonneg h
  simp_rw [sub_mul,mul_sub,sum_sub_distrib,← Finset.mul_sum,mass] at hh
  linarith

theorem accessible (g x y R M : ℝ)
    (h : x ≤ 2*g*R) (h' : y ≤ x) (h'' : M ≤ 1)
    (he : 0 ≤ y) : M*y ≤ 2*g*R :=
  (mul_le_of_le_one_left he h'').trans (h'.trans h)

end Horizon
#print axioms Horizon.series_tail
#print axioms Horizon.measurements
#print axioms Horizon.flat_compare
#print axioms Horizon.cap
#print axioms Horizon.accessible
