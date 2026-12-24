import Mathlib

namespace BO100.Reuse
open Finset
noncomputable section

theorem word (n j : ℕ) (hj : j ≤ n) (z : ℝ) :
    (2^j*z)^2 ≤ 4^n*(2^(n-j)*z)^2 := by
  rw [mul_pow,mul_pow,← pow_mul,← pow_mul, Nat.mul_comm j 2,Nat.mul_comm (n-j) 2,
    pow_mul,pow_mul,← mul_assoc,show (2:ℝ)^2 = 4 by norm_num, ← pow_add]
  exact mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) (by omega)) (sq_nonneg _)

theorem robust {p q r s δ : ℝ} (lo : q-δ ≤ s) (hi : r ≤ p+δ)
    (ratio : s ≤ 4*r) : q ≤ 4*p+5*δ := by linarith

theorem score {p q δ : ℝ} (h : q ≤ 4*p+5*δ) :
    (4/5:ℝ)*(4/5*(1-p)+1/5*p)+1/5*(1/5*(1-q)+4/5*q) ≤ 17/25+3/5*δ := by
  linarith

theorem simulate {ι : Type*} [Fintype ι] (p q : ι → ℝ)
    (hp : ∑ i, p i=1) (hq : ∑ i, q i=1)
    (a : ∀ i, p i ≤ 4*q i) (b : ∀ i, q i ≤ 4*p i) :
    ∃ u v : ι → ℝ, (∀ i, 0 ≤ u i ∧ 0 ≤ v i) ∧
      (∑ i, u i)=1 ∧ (∑ i, v i)=1 ∧
      ∀ i, p i = (4*u i+v i)/5 ∧ q i = (u i+4*v i)/5 := by
  refine ⟨fun i => (4*p i-q i)/3,fun i => (4*q i-p i)/3,?_,?_,?_,?_⟩
  · intro i
    constructor <;> linarith [a i,b i]
  · rw [← sum_div,sum_sub_distrib,← mul_sum,hp,hq]
    norm_num
  · rw [← sum_div,sum_sub_distrib,← mul_sum,hp,hq]
    norm_num
  · intro i
    constructor <;> ring

#print axioms word
#print axioms robust
#print axioms score
#print axioms simulate
end
end BO100.Reuse
