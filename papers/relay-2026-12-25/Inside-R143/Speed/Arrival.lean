import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Arrival
open Finset
noncomputable section

/-- Every position before k contributes at least the threshold deficit. -/
theorem deficit (j : ℕ) (w k M : ℝ) (hw : 0 ≤ w) :
    (if (j:ℝ) < k then w else 0) * (M^2-k^2) ≤
      w * M^2 - w * (j:ℝ)^2 + w * max 0 ((j:ℝ)^2-M^2) := by
  split
  next h =>
    have hs : (j:ℝ)^2 ≤ k^2 := by
      have hj : 0 ≤ (j:ℝ) := by positivity
      nlinarith
    have hv := mul_nonneg hw (le_max_left (0:ℝ) ((j:ℝ)^2-M^2))
    nlinarith [mul_le_mul_of_nonneg_left hs hw]
  next =>
    have hv := mul_le_mul_of_nonneg_left (le_max_right (0:ℝ) ((j:ℝ)^2-M^2)) hw
    linarith

/-- Tail bound from a lower second moment and a bound on the excess above M. -/
theorem before (L : ℕ) (w : ℕ → ℝ) (k M E F : ℝ)
    (hk : 0 < k) (hM : k < M)
    (hw : ∀ j ∈ range (L+1), 0 ≤ w j)
    (mass : ∑ j ∈ range (L+1), w j = 1)
    (second : M^2 - E ≤ ∑ j ∈ range (L+1), w j * (j:ℝ)^2)
    (excess : ∑ j ∈ range (L+1), w j * max 0 ((j:ℝ)^2-M^2) ≤ F) :
    (∑ j ∈ range (L+1), if (j:ℝ) < k then w j else 0) ≤ (E+F)/(M^2-k^2) := by
  rw [le_div_iff₀ (by nlinarith : 0 < M^2-k^2), sum_mul]
  refine (sum_le_sum (fun j hj => deficit j (w j) k M (hw j hj))).trans ?_
  rw [sum_add_distrib, sum_sub_distrib, ← sum_mul, mass]
  linarith

/-- Remove the unknown boundary occupation p from a supplied moment estimate. -/
theorem moment (g t p q L S : ℝ)
    (hg : 0 < g) (hu : g ≤ 1) (ht : 0 ≤ t)
    (hp : g^2 * p ≤ 1+q)
    (hs : (4-g^2)*t^2-4*(2-g^2)*t*p-4*(L+1)*t*q ≤ S) :
    (2*t)^2 - (g^2*t^2 + 4*(2-g^2)*t*((1+q)/g^2) + 4*(L+1)*t*q) ≤ S := by
  have h : p ≤ (1+q)/g^2 :=
    (le_div_iff₀ (by positivity : 0 < g^2)).2 (by rw [mul_comm]; exact hp)
  have hc : 0 ≤ 2-g^2 := by nlinarith
  have he := mul_le_mul_of_nonneg_left h (by positivity : 0 ≤ 4*(2-g^2)*t)
  linarith

/-- A single inequality for the probability that the excitation lies below k at inspection. -/
theorem late (L : ℕ) (w : ℕ → ℝ) (k g t p q F : ℝ)
    (hk : 0 < k) (hM : k < 2*t)
    (hw : ∀ j ∈ range (L+1), 0 ≤ w j)
    (mass : ∑ j ∈ range (L+1), w j = 1)
    (hg : 0 < g) (hu : g ≤ 1) (hp : g^2 * p ≤ 1+q)
    (hs : (4-g^2)*t^2-4*(2-g^2)*t*p-4*((L:ℝ)+1)*t*q ≤
      ∑ j ∈ range (L+1), w j * (j:ℝ)^2)
    (excess : ∑ j ∈ range (L+1), w j * max 0 ((j:ℝ)^2-(2*t)^2) ≤ F) :
    (∑ j ∈ range (L+1), if (j:ℝ) < k then w j else 0) ≤
      (g^2*t^2 + 4*(2-g^2)*t*((1+q)/g^2) + 4*((L:ℝ)+1)*t*q + F)/((2*t)^2-k^2) :=
  before L w k (2*t) _ F hk hM hw mass
    (moment g t p q L _ hg hu (by linarith) hp hs) excess

end
end Arrival

#print axioms Arrival.deficit
#print axioms Arrival.before
#print axioms Arrival.moment
#print axioms Arrival.late
