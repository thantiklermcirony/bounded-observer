import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Amplitude318
noncomputable section

theorem shell (j : ℝ) (h : 1 ≤ j) : (j+1)^3 - j^3 ≤ 7*j^2 := by
  nlinarith [mul_nonneg (show 0 ≤ j-1 by linarith) (show 0 ≤ 4*j+1 by linarith)]

theorem hard_pin (variance m mean energy : ℝ) (hm : 0 ≤ m)
    (hv : variance ≤ m * energy) (ha : mean ≤ 112 * energy) :
    variance + m*mean ≤ 113*m*energy := by
  nlinarith [mul_le_mul_of_nonneg_left ha hm]

theorem two_or_more (n m e : ℝ) (hn : 1 < n) (hm : 0 < m)
    (h : n*(n-1) ≤ 113*m*(n-1)*e) : n/(113*m) ≤ e := by
  rw [div_le_iff₀ (by positivity)]
  apply le_of_mul_le_mul_right _ (show 0 < n-1 by linarith)
  linarith

theorem box_cost (n m r e : ℝ) (hm : 0 < m) (hr : m ≤ 8*r)
    (he : 0 ≤ e) (hn : n ≤ 1 ∨ n/(113*m) ≤ e) :
    n-1 ≤ 904*r*e := by
  rcases hn with h|h
  · have : 0 < r := by linarith
    linarith [show 0 ≤ 904*r*e by positivity]
  · rw [div_le_iff₀ (by positivity)] at h
    nlinarith [mul_le_mul_of_nonneg_right hr he]

theorem partition {ι : Type*} [Fintype ι] (n e : ι → ℝ) (r : ℝ)
    (h : ∀ i, n i - 1 ≤ 904*r*e i) :
    (∑ i, n i) - ∑ _i : ι, (1:ℝ) ≤ 904*r*(∑ i, e i) := by
  rw [← Finset.sum_sub_distrib, Finset.mul_sum]
  exact Finset.sum_le_sum fun i _ => h i

theorem density (ρ r e boxes : ℝ) (he : 0 ≤ e) (hr : 0 ≤ ρ)
    (hs : ρ*r ≤ 16) (hb : boxes ≤ ρ/2) (h : ρ-boxes ≤ 904*r*e) :
    ρ^2 / (256*113) ≤ e := by
  have h₀ : ρ/2 ≤ 904*r*e := by linarith
  nlinarith [mul_le_mul_of_nonneg_right h₀ hr, mul_le_mul_of_nonneg_right hs he]

theorem low_density (ρ e volume : ℝ) (hp : 0 ≤ ρ) (he : 0 ≤ e)
    (h : ρ*volume ≤ 2) (hs : ρ ≤ 226*volume*e) :
    ρ^2/(256*113) ≤ e := by
  nlinarith [mul_le_mul_of_nonneg_right hs hp, mul_le_mul_of_nonneg_right h he]

theorem fourth_gap (c u w : ℝ) :
    3*c*w^4/2 - (2*c*w^3*u-c*u^4/2) =
    c/2*(u-w)^2*((u+w)^2+2*w^2) := by ring

theorem quartic_bound (c u w s : ℝ) (hc : 0 < c) (h : c*w^3 = 3*s) :
    6*s*u-c*u^4/2 ≤ 9*s*w/2 := by
  have h₀ := fourth_gap c u w
  have h₁ : 0 ≤ c/2*(u-w)^2*((u+w)^2+2*w^2) := by positivity
  linarith [congrArg (fun a : ℝ => a*u) h, congrArg (fun a : ℝ => a*w) h]

theorem total_gain (D P g s w : ℝ)
    (h : D ≤ 32*P^2*g^2+4*(9*s*w/2)) : D ≤ 32*P^2*g^2+18*s*w := by
  linarith

theorem reciprocal (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    (1/a+1/b)/2-1/((a+b)/2) = (a-b)^2/(4*a*b*((a+b)/2)) := by
  have h : 0 < a+b := by positivity
  field_simp
  ring

theorem trial_constant (z : ℝ) (hz : 0 < z) (h : z^2 = 7) :
    1/16 < 7*z/(16*8) - (33:ℝ)/(8*8^2) - 9/8^4 := by
  have h₁ : 5/2 < z := by
    by_contra! hs
    nlinarith
  linarith

theorem scaled_ratio (s r : ℝ) (hr : 0 < r) (hs : s = r^3) (g : ℝ) :
    g*r^4/s^2 = g/r^2 := by
  rw [hs]
  field_simp

theorem crossover (r g : ℝ)
    (h : g^3 ≤ (r^3)^2) : g ≤ r^2 := by
  by_contra! hf
  have h₁ := pow_lt_pow_left₀ hf (sq_nonneg r) (show 3 ≠ 0 by decide)
  nlinarith

end

#print axioms shell
#print axioms hard_pin
#print axioms two_or_more
#print axioms box_cost
#print axioms partition
#print axioms density
#print axioms low_density
#print axioms fourth_gap
#print axioms quartic_bound
#print axioms total_gain
#print axioms reciprocal
#print axioms trial_constant
#print axioms scaled_ratio
#print axioms crossover

end Amplitude318
