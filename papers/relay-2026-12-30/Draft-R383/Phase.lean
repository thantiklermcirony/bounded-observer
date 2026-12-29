import Mathlib

/-! Finite spectral spread and readout inequalities. -/
namespace Phase383
open Real Finset
noncomputable section

theorem spread {I : Type*} [Fintype I] (w x y z : I → ℝ)
    (pos : ∀ i, 0 ≤ w i) (per : ∀ i, 2*z i ≤ x i+y i)
    (h1 : ∑ i, (x i + y i) ≤ 2)
    (h2 : ∑ i, w i ^ 2 * (x i + y i) ≤ 2+2/1024)
    (h3 : 99095/100000 ≤ ∑ i, w i * z i) :
    ∑ i, (w i - 1)^2 * (x i + y i) ≤ 382/10000 := by
  have g : ∑ i, (w i - 1)^2 * (x i + y i) ≤
      (∑ i, w i ^ 2 * (x i + y i)) + (∑ i, (x i + y i)) - 4 * ∑ i, w i * z i := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    apply Finset.sum_le_sum
    intro i _
    linarith only [mul_le_mul_of_nonneg_left (per i) (pos i)]
  linarith

theorem offDiagonal (a b c d u v : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (hv : 0 < v)
    (form : ∀ t : ℝ, 0 < t →
        2*t*u^2 ≤ (a^2+t*b^2)*(c^2+t*d^2))
    (balance : a*c = v*(b*d)) :
    √2*u ≤ a*d+b*c := by
  apply le_of_sq_le_sq _ (by positivity)
  rw [mul_pow, sq_sqrt (by norm_num)]
  apply le_of_mul_le_mul_left _ hv
  have eq : v*(2*u^2-(a*d+b*c)^2) =
      2*v*u^2-(a^2+v*b^2)*(c^2+v*d^2)+(a*c-v*(b*d))^2 := by ring
  rw [sub_eq_zero.mpr balance] at eq
  linarith only [eq, form v hv]

theorem timed (m c d r v u : ℝ) (hm : 981/1000 ≤ m)
    (hc : 3/2 ≤ c) (hd : -(1/50) ≤ d) (hr : 0 ≤ r) (hr' : r ≤ 262/100)
    (hv : v ≤ 382/10000) (hu : 0 ≤ u) (hu' : u ≤ 262/100) :
    1287/1000 ≤ c*m+r*d-u^2*v/2 := by
  have h1 := mul_le_mul hc hm (by norm_num) (by linarith)
  have h2 := mul_le_mul_of_nonneg_left hd hr
  have h3 := mul_le_mul_of_nonneg_left hv (sq_nonneg u)
  have h4 := pow_le_pow_left₀ hu hu' 2
  linarith

theorem fast (p k a : ℝ) (hk : 1287/1000 ≤ k) (ha : a ≤ 3072/1000)
    (h : k/20-a/100 ≤ 708/1000*p) : 225/100000 ≤ p^2 := by
  have hp : 4744/100000 ≤ p := by linarith
  have hh := pow_le_pow_left₀ (by norm_num) hp 2
  linarith

theorem slow (p u q : ℝ) (hu : 0 ≤ u) (hu' : u ≤ 262/100)
    (hq : q ≤ 448/1024000) (h : p ≤ u^2*q/100) : p ≤ 31/1000000 := by
  linarith only [h, mul_le_mul_of_nonneg_left hq (sq_nonneg u), pow_le_pow_left₀ hu hu' 2]

end
end Phase383
#print axioms Phase383.spread
#print axioms Phase383.offDiagonal
#print axioms Phase383.timed
#print axioms Phase383.fast
#print axioms Phase383.slow
