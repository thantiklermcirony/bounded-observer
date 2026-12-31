import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Rate496

theorem cap (p q g : ℝ) (mass : p+q = 1) (positive : g^2 ≤ p*q) :
    g ≤ 1/2 := by
  nlinarith [sq_nonneg (q-p)]

theorem stationary (F u t j : ℝ) (hu : 0 < u) (deriv : t = -u*j) :
    10*F-j = 10*(F+t/(10*u)) := by
  have h : t/(10*u) = -j/10 := by
    apply (div_eq_iff (by linarith : (10:ℝ)*u ≠ 0)).mpr
    rw [deriv]
    ring
  rw [h]
  ring

theorem coefficient (m s q a b : ℝ) (hm : 0 ≤ m)
    (zero : q+m*s = 0) (cost : |s| ≤ a) (ceiling : a*m ≤ b) :
    |q| ≤ b := by
  have h : q = -(m*s) := by linarith
  rw [h, abs_neg, abs_mul, abs_of_nonneg hm, mul_comm]
  exact le_trans (mul_le_mul_of_nonneg_right cost hm) ceiling

theorem frequency (g a b : ℝ) (k n : ℕ) (degree : k ≤ 2*n)
    (hg : 0 ≤ g) (cap : g ≤ 1/2) (lead : 1 ≤ |a|)
    (peak : |a| *(g/2)^k ≤ b) :
    (g/2)^(2*n) ≤ b := by
  have hp : 0 ≤ g/2 := by linarith
  calc
    _ ≤ (g/2)^k := pow_le_pow_of_le_one hp (by linarith) degree
    _ ≤ _ := le_trans (le_mul_of_one_le_left (pow_nonneg hp _) lead) peak

theorem rate (g a δ : ℝ) (n : ℕ)
    (ha : 0 ≤ a) (he : 0 ≤ δ)
    (estimate : (g/2)^(2*n) ≤ (a^2)^n*(4*δ^2)) :
    g^n ≤ 2*(2*a)^n*δ := by
  have h : ((g/2)^n)^2 ≤ (2*a^n*δ)^2 := by
    rw [← pow_mul, Nat.mul_comm n 2]
    rw [mul_pow, mul_pow, ← pow_mul a, Nat.mul_comm n 2, pow_mul a]
    nlinarith only [estimate]
  have h₂ : (g/2)^n ≤ 2*a^n*δ :=
    by nlinarith only [h, mul_nonneg (mul_nonneg (show (0:ℝ) ≤ 2 by norm_num) (pow_nonneg ha n)) he]
  calc
    _ = (g/2)^n * 2^n := by rw [← mul_pow]; norm_num
    _ ≤ (2*a^n*δ) * 2^n := mul_le_mul_of_nonneg_right h₂ (pow_nonneg (by norm_num) n)
    _ = _ := by rw [mul_pow]; ring

end Rate496

#print axioms Rate496.cap
#print axioms Rate496.stationary
#print axioms Rate496.coefficient
#print axioms Rate496.frequency
#print axioms Rate496.rate
