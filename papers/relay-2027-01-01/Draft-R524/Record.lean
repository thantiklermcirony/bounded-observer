import Upper

namespace Inside524.Record

open Real Finset

variable {Ω : Type*} [Fintype Ω]

/-- f and r are the future positive run and preceding negative run.
u i counts a shorter positive prefix. z is positive motion a step earlier. -/
theorem prefixLoss (f r z u : ℝ) (hr : r = 0 ∨ r = 1) (hz : z = 0 ∨ z = 1)
    (hrz : r*z = 0) (hu : 0 ≤ u) (incl : f ≤ u) : z*u+f*r ≤ u := by
  rcases hr with h|h <;> rcases hz with k|k <;> rw [h,k] at hrz ⊢ <;> nlinarith

theorem scarcity (π f r z : Ω → ℝ) (u : ℕ → Ω → ℝ)
    (pos : ∀ i, 0 < π i) (hr : ∀ i, r i = 0 ∨ r i = 1)
    (hz : ∀ i, z i = 0 ∨ z i = 1) (hrz : ∀ i, r i*z i = 0)
    (s : ℕ) (hu : ∀ k < s, ∀ i, 0 ≤ u k i) (incl : ∀ k < s, ∀ i, f i ≤ u k i)
    (stationary : ∀ k < s, (∑ i, π i * u (k+1) i) = ∑ i, π i * (z i*u k i)) :
    ∀ k < s, (∑ i, π i*u (k+1) i) + (∑ i, π i*(f i*r i)) ≤ ∑ i, π i * u k i := by
  intro k lt
  rw [stationary k lt,← sum_add_distrib]
  apply sum_le_sum
  intro i _
  rw [← mul_add]
  exact mul_le_mul_of_nonneg_left
    (prefixLoss _ _ _ _ (hr i) (hz i) (hrz i) (hu k lt i) (incl k lt i)) (pos i).le

/-- Finite window to the two finite-risk preparation bounds. -/
theorem arrow (μ π f r z : Ω → ℝ) (u : ℕ → Ω → ℝ)
    (nonneg : ∀ i, 0 ≤ μ i) (pos : ∀ i, 0 < π i)
    (total : ∑ i, μ i = 1) (norm : ∑ i, π i = 1)
    (hf : ∀ i, f i = 0 ∨ f i = 1) (hr : ∀ i, r i = 0 ∨ r i = 1)
    (hz : ∀ i, z i = 0 ∨ z i = 1) (hrz : ∀ i, r i*z i = 0)
    (s : ℕ) (hu : ∀ k < s, ∀ i, 0 ≤ u k i) (incl : ∀ k < s, ∀ i, f i ≤ u k i)
    (stationary : ∀ k < s, (∑ i, π i * u (k+1) i) = ∑ i, π i * (z i*u k i))
    (first : 2 * (∑ i, π i*u 0 i) ≤ 1)
    (p N : ℝ) (length : N = 2*((s:ℝ)+1))
    (a : ∑ i, μ i*f i = p) (b : ∑ i, μ i*r i = p)
    (c : (∑ i, π i*f i) = ∑ i, π i*u s i) (d : (∑ i, π i*r i) = ∑ i, π i*u s i) :
    (2*p-1)*log (N-1) ≤ ∑ i, μ i * log (μ i / π i) ∧
      (0 < p → p < 1 → N-1 ≤ N*p →
      p*log (N*p)+(1-p)*log (N*(1-p)/(N-1)) ≤ ∑ i, μ i * log (μ i / π i)) := by
  let P := fun k => ∑ i, π i*u k i
  have step := scarcity π f r z u pos hr hz hrz s hu incl stationary
  constructor
  · rw [length]
    exact Launch.middle μ π f r nonneg pos total norm hf hr p a b P s c d first step
  · exact Upper.ceiling μ π f r nonneg pos total norm hf hr p a b P s c d first step N length

end Inside524.Record

#print axioms Inside524.Record.prefixLoss
#print axioms Inside524.Record.scarcity
#print axioms Inside524.Record.arrow
