import Window
import Score

namespace Inside524.Launch

open Real Finset

variable {Ω : Type*} [Fintype Ω]

theorem count (P : ℕ → ℝ) (s : ℕ) (g : ℝ) (first : 2 * P 0 ≤ 1)
    (step : ∀ k < s, P (k+1) + g ≤ P k) :
    2 * P s + (2*((s:ℝ)+1)-2)*g ≤ 1 := by
  linarith only [Window.scarcity P s g first step]

theorem certain (μ π e : Ω → ℝ) (nonneg : ∀ i, 0 ≤ μ i)
    (pos : ∀ i, 0 < π i) (he : ∀ i, 0 ≤ e i) (safe : ∀ i, 0 < μ i → e i = 1)
    (total : ∑ i, μ i = 1) (P : ℕ → ℝ) (s : ℕ) (first : 2 * P 0 ≤ 1)
    (step : ∀ k < s, P (k+1) + (∑ i, π i*e i) ≤ P k)
    (same : (∑ i, π i*e i) ≤ P s) :
    log (2*((s:ℝ)+1)) ≤ ∑ i, μ i * log (μ i / π i) := by
  exact Entropy.support μ π e nonneg pos he safe total _ (by positivity)
    (Window.turn _ _ _ (count P s _ first step) same)

theorem middle (μ π f r : Ω → ℝ) (nonneg : ∀ i, 0 ≤ μ i) (pos : ∀ i, 0 < π i)
    (total : ∑ i, μ i = 1) (norm : ∑ i, π i = 1)
    (hf : ∀ i, f i = 0 ∨ f i = 1) (hr : ∀ i, r i = 0 ∨ r i = 1)
    (p : ℝ) (a : ∑ i, μ i*f i = p) (b : ∑ i, μ i*r i = p)
    (P : ℕ → ℝ) (s : ℕ)
    (c : ∑ i, π i*f i = P s) (d : ∑ i, π i*r i = P s)
    (first : 2 * P 0 ≤ 1)
    (step : ∀ k < s, P (k+1) + (∑ i, π i*(f i*r i)) ≤ P k) :
    (2*p-1)*log (2*((s:ℝ)+1)-1) ≤ ∑ i, μ i * log (μ i / π i) := by
  apply Window.middle _ _ _ (by linarith [Nat.cast_nonneg (α := ℝ) s])
  intro y lo hi
  apply Score.dual μ π f r nonneg pos total norm hf hr p (P s) y y lo (by linarith) a b c d
  have hz (i : Ω) : 0 ≤ π i*(f i*r i) := by
    rcases hf i with h|h <;> rcases hr i with g|g <;> simp [h,g,(pos i).le]
  exact Window.linear _ _ _ _ (count P s _ first step)
    (sum_nonneg (fun i _ => hz i)) lo hi

theorem top (N p D : ℝ) (hn : 2 ≤ N) (pp : 0 < p) (hp : p < 1)
    (high : N-1 ≤ N*p)
    (dual : ∀ y : ℝ, N-1 ≤ y → 2*p*log y - log (1+(y^2-1)/N) ≤ D) :
    p * log (N*p) + (1-p) * log (N*(1-p)/(N-1)) ≤ D := by
  let y := Real.sqrt ((N-1)*p/(1-p))
  have h1 : 0 < N-1 := by linarith
  have hn' : 0 < N := by linarith
  have h2 : 0 < 1-p := by linarith
  have square : y^2 = (N-1)*p/(1-p) := Real.sq_sqrt (by positivity)
  have ge : N-1 ≤ y := by
    have a : (N-1)^2 ≤ y^2 := by
      rw [square,le_div_iff₀ h2]
      nlinarith only [mul_nonneg h1.le (sub_nonneg.mpr high)]
    nlinarith only [a,show 0 ≤ y from Real.sqrt_nonneg _,h1]
  have yy : 0 < y := lt_of_lt_of_le h1 ge
  have m : (1+(y^2-1)/N)*(N*(1-p)/(N-1)) = 1 := by
    rw [square]
    field_simp
    ring
  have t : y^2 * (N*(1-p)/(N-1)) = N*p := by
    rw [square]
    field_simp
  have logm := congrArg Real.log m
  have lg := congrArg Real.log t
  have b : 0 < N*(1-p)/(N-1) := by positivity
  rw [Real.log_mul (left_ne_zero_of_mul (by rw [m]; exact one_ne_zero)) b.ne',
    Real.log_one] at logm
  rw [Real.log_mul (by positivity) b.ne',Real.log_pow,Nat.cast_ofNat] at lg
  linarith only [dual y ge,congrArg (fun x : ℝ => p*x) lg,logm]

end Inside524.Launch

#print axioms Inside524.Launch.count
#print axioms Inside524.Launch.certain
#print axioms Inside524.Launch.middle
#print axioms Inside524.Launch.top
