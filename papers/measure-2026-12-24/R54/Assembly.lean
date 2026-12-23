import Mathlib

/-! R54. Algebra underlying the finite causal reader and certified mode bounds.
The analytic steps and mechanical assumptions are stated in Device.md and Wave/README.md. -/

namespace Assembled
noncomputable section

def smooth (u : ℝ) := 1-10*u^3+15*u^4-6*u^5

theorem split (u : ℝ) : smooth u + smooth (1-u) = 1 := by
  unfold smooth
  ring

theorem positive_split {u : ℝ} (hu : 0 ≤ u) (hv : u ≤ 1) : 0 ≤ smooth u := by
  have e : smooth u = (1-u)^3*(1+3*u+6*u^2) := by unfold smooth; ring
  rw [e]
  have h : 0 ≤ 1-u := by linarith
  positivity

theorem collect {ι : Type*} [Fintype ι] (f : ι → ℝ) (q a : ℝ)
    (hf : ∑ i, f i = 1) : ∑ i, (q * f i) * a = q*a := by
  rw [← Finset.sum_mul, ← Finset.mul_sum, hf, mul_one]

-- On a single stationary code block the smoothstep flight has a bounded rate.
theorem flight_bound (u : ℝ) : 6*u*(1-u) ≤ 3/2 := by
  nlinarith [sq_nonneg (u-1/2)]

-- Control phase from a single integer eigenvalue of the sum of commuting flips.
theorem reflection (k : ℕ) :
    Complex.exp (-((k:ℂ) * Real.pi * Complex.I)) = (-1 : ℂ)^k := by
  rw [mul_assoc, ← mul_neg, Complex.exp_natCast_mul]
  rw [Complex.exp_neg, Complex.exp_pi_mul_I]
  simp

-- Derivative of g²+(p/C)² for a real phase projection in the scale variable.
theorem energy_loss {g u k a c : ℝ} (hc : 0 ≤ c) :
    2*g*(k*a*u) + 2*u*(-k*a*g - c*u) ≤ 0 := by
  nlinarith only [mul_nonneg hc (sq_nonneg u)]

-- Real coordinate form of the residual work estimate.
theorem defect_work (g u r t : ℝ) :
    (g*r+u*t)^2 ≤ (g^2+u^2)*(r^2+t^2) := by
  nlinarith only [sq_nonneg (g*t-u*r)]

theorem derivative_source (k a g p dg dp c : ℝ) :
    2*dg*(k*a*dp+a*p)+2*dp*(-k*a*dg-c*dp-a*g) =
      -2*c*dp^2+2*a*(dg*p-dp*g) := by ring

theorem omitted_shell {ι : Type*} (S : Finset ι) (w k : ι → ℝ)
    (h : ∀ i ∈ S, 0 ≤ w i) {K : ℝ} (hk : 0 < K)
    (high : ∀ i ∈ S, K ≤ k i) :
    K * ∑ i ∈ S, w i * k i ^ 3 ≤ ∑ i ∈ S, w i * k i ^ 4 := by
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum ?_
  intro i hi
  have l := h i hi
  have d := high i hi
  have r : 0 < k i := hk.trans_le d
  have e := mul_le_mul_of_nonneg_right d (show 0 ≤ w i * k i ^ 3 by positivity)
  linarith only [e]

theorem decode_bound {p q : ℝ} (ideal : 99952/100000 < p)
    (err : |q-p| ≤ 2/10000000) : 999519/1000000 < q := by
  linarith [(abs_le.mp err).1]

-- A fair decision on every proper subset changes by at most the same trace error.
theorem missing_share_stability {p e : ℝ} (h : |p-1/2| ≤ e) : p ≤ 1/2 + e := by
  linarith [(abs_le.mp h).2]

#print axioms split
#print axioms positive_split
#print axioms collect
#print axioms flight_bound
#print axioms reflection
#print axioms energy_loss
#print axioms defect_work
#print axioms derivative_source
#print axioms omitted_shell
#print axioms decode_bound
#print axioms missing_share_stability
end
end Assembled
