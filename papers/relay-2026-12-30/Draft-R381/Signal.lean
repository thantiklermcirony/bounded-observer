import Mathlib

/-! R381. The finite response identity and the inference from its asymptotic errors.
The network estimates that license these hypotheses are paper proofs. -/
namespace Signal381
open Filter Topology

theorem relax {m : ℕ} (L C : Matrix (Fin m) (Fin m) ℝ)
    (x u : Fin m → ℝ) (balance : L.mulVec u = -(C.mulVec (x + u))) :
    u ⬝ᵥ (L.mulVec u) + (x + u) ⬝ᵥ (C.mulVec (x + u)) =
    -(x ⬝ᵥ (L.mulVec u)) := by
  rw [balance, add_dotProduct, dotProduct_neg, dotProduct_neg]
  ring

theorem neutral {m : ℕ} (C : Matrix (Fin m) (Fin m) ℝ)
    (z : Fin m → ℝ) (h : ∀ j, ∑ i, C i j = 0) :
    (∑ i, (C.mulVec z) i) = 0 := by
  simp only [Matrix.mulVec, dotProduct]
  rw [Finset.sum_comm]
  simp_rw [← Finset.sum_mul, h, zero_mul, Finset.sum_const_zero]

theorem response (p t m a b field direct shift data e₁ e₂ : ℝ)
    (hp : 0 < p) (ht : 0 ≤ t)
    (source : (p + t) * field = m)
    (vol : direct = a * field + e₁) (move : shift = b * field + e₂)
    (reading : data = p * (direct + shift) / 8) :
    data = (a + b) * m / 8 * (p / (p + t)) + p * (e₁ + e₂) / 8 := by
  rw [reading, vol, move, ← source]
  have hpt : p+t ≠ 0 := by positivity
  field_simp
  ring

theorem transfer {p t err read : ℕ → ℝ} {a b m z : ℝ}
    (h : ∀ n, read n = (a+b)*m/8 * (p n / (p n+t n)) + err n)
    (he : Tendsto err atTop (𝓝 0))
    (hz : Tendsto (fun n => p n / (p n+t n)) atTop (𝓝 z)) :
    Tendsto read atTop (𝓝 ((a+b)*m/8 * z)) := by
  simpa only [← funext h, add_zero] using
    ((tendsto_const_nhds (x := (a+b)*m/8)).mul hz).add he

theorem screened {p t : ℕ → ℝ} {c : ℝ}
    (hp : Tendsto p atTop (𝓝 0)) (ht : Tendsto t atTop (𝓝 c)) (hc : 0 < c) :
    Tendsto (fun n => p n / (p n+t n)) atTop (𝓝 0) := by
  have h0 : (0:ℝ) + c ≠ 0 := by positivity
  have h := hp.div (hp.add ht) h0
  rw [zero_div] at h
  exact h

theorem scaled {p t : ℕ → ℝ} {c : ℝ} (hp : ∀ n, 0 < p n)
    (ht : Tendsto (fun n => t n / p n) atTop (𝓝 c)) (hc : 0 ≤ c) :
    Tendsto (fun n => p n / (p n + t n)) atTop (𝓝 (1/(1+c))) := by
  have h0 : (1:ℝ)+c ≠ 0 := by positivity
  have h := (tendsto_const_nhds (x := (1:ℝ))).div
    ((tendsto_const_nhds (x := (1:ℝ))).add ht) h0
  apply h.congr'
  filter_upwards with n
  change 1 / (1 + t n / p n) = p n / (p n + t n)
  rw [← div_self (ne_of_gt (hp n))] -- both ones
  rw [← add_div, div_div_div_cancel_right₀ (ne_of_gt (hp n))]

theorem lost (a b m z : ℝ) :
    (a+b)*m/8*z=0 ↔ a+b=0 ∨ m=0 ∨ z=0 := by
  simp [div_eq_mul_inv, or_assoc]

theorem compact_pair {m : ℕ} (s w : Fin m → ℝ) (c A : ℝ)
    (hs : ∑ i, s i = 0) (hw : ∀ i, |w i - c| ≤ A) :
    |∑ i, s i * w i| ≤ (∑ i, |s i|) * A := by
  have h : ∑ i, s i * w i = ∑ i, s i * (w i - c) := by
    simp_rw [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, hs, zero_mul, sub_zero]
  rw [h, Finset.sum_mul]
  apply le_trans (Finset.abs_sum_le_sum_abs _ _)
  refine Finset.sum_le_sum (fun i _ => ?_)
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (hw i) (abs_nonneg _)

theorem flow_cost {m n : ℕ} (w s : Fin n → ℝ) (j : Fin m → ℝ)
    (a b : Fin m → Fin n) (h : ∀ i, s i =
      (∑ e, if a e = i then j e else 0) - (∑ e, if b e = i then j e else 0))
    (K : ℝ) (hw : ∀ e, |w (a e) - w (b e)| ≤ K) :
    |∑ i, s i * w i| ≤ (∑ e, |j e|) * K := by
  have hb (g : Fin m → Fin n) :
      (∑ i, (∑ e, if g e = i then j e else 0) * w i) = ∑ e, j e * w (g e) := by
    simp_rw [Finset.sum_mul]
    rw [Finset.sum_comm]
    simp [ite_mul]
  have ha : (∑ i, s i * w i) = ∑ e, j e * (w (a e) - w (b e)) := by
    simp_rw [h, sub_mul, Finset.sum_sub_distrib, hb, mul_sub, Finset.sum_sub_distrib]
  rw [ha, Finset.sum_mul]
  apply le_trans (Finset.abs_sum_le_sum_abs _ _)
  refine Finset.sum_le_sum (fun e _ => ?_)
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (hw e) (abs_nonneg _)

theorem compensation {n : ℕ} (r f u : Fin n → ℝ) (t l : ℝ)
    (h : ∀ i, u i + l * r i = f i) (ht : ∑ i, u i = 0)
    (hr : ∑ i, r i = t) (hp : 0 < t) :
    l = (∑ i, f i) / t := by
  have z := Finset.sum_congr (s₁ := Finset.univ) (s₂ := Finset.univ) rfl
    (fun i _ => h i)
  rw [Finset.sum_add_distrib, ht, zero_add, ← Finset.mul_sum, hr] at z
  exact (eq_div_iff (ne_of_gt hp)).mpr z

end Signal381

#print axioms Signal381.relax
#print axioms Signal381.neutral
#print axioms Signal381.response
#print axioms Signal381.transfer
#print axioms Signal381.screened
#print axioms Signal381.scaled
#print axioms Signal381.lost

#print axioms Signal381.compact_pair
#print axioms Signal381.flow_cost
#print axioms Signal381.compensation
