import Launch

namespace Inside524.Upper

open Real Finset

variable {Ω : Type*} [Fintype Ω]

theorem ceiling (μ π f r : Ω → ℝ) (nonneg : ∀ i, 0 ≤ μ i) (pos : ∀ i, 0 < π i)
    (total : ∑ i, μ i = 1) (norm : ∑ i, π i = 1)
    (hf : ∀ i, f i = 0 ∨ f i = 1) (hr : ∀ i, r i = 0 ∨ r i = 1)
    (p : ℝ) (a : ∑ i, μ i*f i = p) (b : ∑ i, μ i*r i = p)
    (P : ℕ → ℝ) (s : ℕ)
    (c : ∑ i, π i*f i = P s) (d : ∑ i, π i*r i = P s)
    (first : 2 * P 0 ≤ 1)
    (step : ∀ k < s, P (k+1) + (∑ i, π i*(f i*r i)) ≤ P k)
    (N : ℝ) (length : N = 2*((s:ℝ)+1))
    (pp : 0 < p) (hp : p < 1) (high : N-1 ≤ N*p) :
    p * log (N*p) + (1-p) * log (N*(1-p)/(N-1)) ≤ ∑ i, μ i * log (μ i / π i) := by
  have hn : 2 ≤ N := by linarith [Nat.cast_nonneg (α := ℝ) s]
  apply Launch.top N p _ hn pp hp high
  intro y hy
  have lo : 1 ≤ y := by linarith
  have good : 0 < 1+(y^2-1)/N := by
    have num : 0 ≤ y^2-1 := by nlinarith
    have den : 0 < N := by linarith
    positivity
  apply Score.dual μ π f r nonneg pos total norm hf hr p (P s) y _ lo good a b c d
  apply Window.rare _ _ _ _ (by linarith) _ _ lo hy
  · rw [length]
    exact Launch.count P s _ first step
  · rw [← c]
    apply sum_le_sum
    intro i _
    apply mul_le_mul_of_nonneg_left _ (pos i).le
    rcases hf i with h|h <;> rcases hr i with g|g <;> simp [h,g]

theorem sixteen (D : ℝ) (h : Real.log (2*((15:ℝ)+1)) ≤ D) :
    5 * Real.log 2 ≤ D := by
  rw [show (2:ℝ)*((15:ℝ)+1) = 2^5 by norm_num,Real.log_pow] at h
  norm_num at h
  exact h

end Inside524.Upper

#print axioms Inside524.Upper.ceiling
#print axioms Inside524.Upper.sixteen
