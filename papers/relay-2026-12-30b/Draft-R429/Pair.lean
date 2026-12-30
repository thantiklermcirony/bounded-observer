import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Pair429

open Finset

variable {ι : Type}

theorem elimination (pairSum singleSum singleton total n : ℝ)
    (h : pairSum = (n-1)*singleSum-total) :
    2*pairSum-singleSum+singleton = (2*n-3)*singleSum-2*total+singleton := by
  rw [h]
  ring

theorem degree (k x : ℝ) :
    2*(k*(k-1)/2*x)-k*x = k*(k-2)*x := by ring

theorem weightBounds (k n : ℝ) (hk : 3 ≤ k) (hn : k ≤ n) :
    3 ≤ k*(k-2) ∧ k*(k-2) ≤ n*(n-2) := by
  constructor
  · nlinarith
  · nlinarith [mul_nonneg (sub_nonneg.mpr hn) (show 0 ≤ n+k-2 by linarith)]

theorem aggregate (s : Finset ι) (k x : ι → ℝ) (n : ℝ)
    (hk : ∀ i ∈ s, 3 ≤ k i) (hn : ∀ i ∈ s, k i ≤ n) (hx : ∀ i ∈ s, 0 ≤ x i) :
    3*(∑ i ∈ s, x i) ≤ ∑ i ∈ s, k i*(k i-2)*x i ∧
    ∑ i ∈ s, k i*(k i-2)*x i ≤ n*(n-2)*(∑ i ∈ s, x i) := by
  rw [mul_sum, mul_sum]
  exact ⟨sum_le_sum fun i hi => mul_le_mul_of_nonneg_right
    (weightBounds (k i) n (hk i hi) (hn i hi)).1 (hx i hi),
    sum_le_sum fun i hi => mul_le_mul_of_nonneg_right
    (weightBounds (k i) n (hk i hi) (hn i hi)).2 (hx i hi)⟩

theorem noHigher (s : Finset ι) (k x : ι → ℝ) (n : ℝ)
    (hk : ∀ i ∈ s, 3 ≤ k i) (hn : ∀ i ∈ s, k i ≤ n) (hx : ∀ i ∈ s, 0 ≤ x i) :
    (∑ i ∈ s, k i*(k i-2)*x i) = 0 ↔ ∀ i ∈ s, x i = 0 := by
  constructor
  · intro h
    have lo := (aggregate s k x n hk hn hx).1
    have nonneg : 0 ≤ ∑ i ∈ s, x i := sum_nonneg hx
    exact (sum_eq_zero_iff_of_nonneg hx).mp (by linarith)
  · intro h
    exact sum_eq_zero fun i hi => by rw [h i hi,mul_zero]

theorem errorPropagation (a b c u v n : ℝ) (hn : 2 ≤ n) (ha : |a| ≤ u)
    (hb : |b| ≤ u) (hc : |c| ≤ v) :
    |n*(2*n-3)*a-n*(n-1)*b+c| ≤ n*(3*n-4)*u+v := by
  have x : 0 ≤ n*(2*n-3) := by nlinarith
  have y : 0 ≤ n*(n-1) := by nlinarith
  apply le_trans (abs_add_le _ _)
  apply add_le_add _ hc
  apply le_trans (abs_sub _ _)
  rw [abs_mul, abs_mul (n*(n-1)), abs_of_nonneg x, abs_of_nonneg y]
  linarith [mul_le_mul_of_nonneg_left ha x, mul_le_mul_of_nonneg_left hb y]

end Pair429

#print axioms Pair429.elimination
#print axioms Pair429.degree
#print axioms Pair429.weightBounds
#print axioms Pair429.aggregate
#print axioms Pair429.noHigher
#print axioms Pair429.errorPropagation
