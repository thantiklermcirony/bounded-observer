import Mathlib

namespace Inside91.Certificate
open Finset
open scoped RealInnerProductSpace

variable {ι : Type*} [Fintype ι]

theorem projectionSum {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (x u v : V) (s : ℝ) (hs : 0 ≤ s)
    (hu : ⟪x, u⟫ = ‖u‖^2) (hv : ⟪x, v⟫ = ‖v‖^2)
    (hb : ⟪u, v⟫ ≤ s * ‖u‖ * ‖v‖) :
    ‖u‖^2 + ‖v‖^2 ≤ (1+s)*‖x‖^2 := by
  have h := sq_nonneg ‖(1+s) • x - (u+v)‖
  rw [norm_sub_sq_real, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs, inner_smul_left,
      RCLike.conj_to_real, inner_add_right, hu, hv, norm_add_sq_real] at h
  apply le_of_mul_le_mul_left _ (show 0 < 1+s by positivity)
  nlinarith [mul_nonneg hs (sq_nonneg (‖u‖-‖v‖))]

theorem recovery (g d δ Δ : ℝ) (hg : 0 < g) (hd : 0 ≤ d)
    (w e : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hs : ∑ i, w i = 1)
    (he : ∑ i, w i * e i = δ)
    (A : ℝ) (L : ι → ℝ) (hL : ∀ i, L i ≤ d * (2*e i - (e i)^2))
    (hgap : g * A ≤ ∑ i, w i * L i)
    (hΔ : 2*Δ ≤ A) :
    Δ ≤ d * (2*δ - δ^2) / (2*g) := by
  have h₁ : (∑ i, w i * L i) ≤
      ∑ i, ((d*(2-2*δ)) * (w i * e i) + (d*δ^2) * w i) := by
    apply sum_le_sum
    intro i _
    refine le_trans (mul_le_mul_of_nonneg_left (hL i) (hw i)) ?_
    nlinarith only [mul_nonneg (mul_nonneg (hw i) hd) (sq_nonneg (e i - δ))]
  rw [sum_add_distrib, ← mul_sum, ← mul_sum, hs, he] at h₁
  apply (le_div_iff₀ (by positivity : 0 < 2*g)).mpr
  linarith [mul_le_mul_of_nonneg_left hΔ hg.le]

theorem damping (p q Δ : ℝ) (hp : 0 ≤ p) (h₁ : q ≤ Δ) (h₂ : p*(1-q) ≤ Δ) :
    p/(1+p) ≤ Δ := by
  apply (div_le_iff₀ (by positivity : 0 < 1+p)).mpr
  nlinarith

theorem oneUse {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (x y : V) (a p : ℝ) :
    p * (2*a*⟪x,y⟫ - p*‖y‖^2) ≤ a^2*‖x‖^2 := by
  have h := sq_nonneg ‖a • x - p • y‖
  rw [norm_sub_sq_real, norm_smul, norm_smul, Real.norm_eq_abs, Real.norm_eq_abs,
    mul_pow, mul_pow, sq_abs, sq_abs, inner_smul_left, inner_smul_right,
    RCLike.conj_to_real] at h
  linarith only [h]

theorem adaptive (n : ℕ) (H q : ℕ → ι → ℝ) (a p b : ℝ)
    (hp : 0 < p) (h0 : ∀ i, H 0 i = 0)
    (step : ∀ t < n, ∀ i, p * (H (t+1) i - H t i) ≤ a^2*q t i)
    (budget : ∀ t < n, ∑ i, q t i ≤ 1) (last : ∀ i, b ≤ H n i) :
    (Fintype.card ι:ℝ)*p*b ≤ n*a^2 := by
  have h (t : ℕ) (ht : t < n) :
      (p * ∑ i, H (t+1) i) - (p * ∑ i, H t i) ≤ a^2 := by
    rw [← mul_sub, ← sum_sub_distrib, mul_sum]
    refine le_trans (sum_le_sum (fun i _ => step t ht i)) ?_
    rw [← mul_sum]
    exact mul_le_of_le_one_right (sq_nonneg a) (budget t ht)
  have hh := sum_le_sum (s := range n) (fun t ht => h t (mem_range.mp ht))
  rw [sum_range_sub (fun t => p * ∑ i, H t i)] at hh
  simp [h0] at hh
  have hb := sum_le_sum (s := univ) (fun i _ => last i)
  simp at hb
  nlinarith [mul_le_mul_of_nonneg_left hb hp.le]

end Inside91.Certificate
open Inside91.Certificate
#print axioms projectionSum
#print axioms recovery
#print axioms damping
#print axioms oneUse
#print axioms adaptive
