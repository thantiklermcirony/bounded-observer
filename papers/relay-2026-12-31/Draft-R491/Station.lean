import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Station491

theorem preserved {I : Type} [Fintype I] {M : Type} [AddCommMonoid M]
    (step : M →+ M) (σ : I → M) (shift : Equiv.Perm I)
    (move : ∀ j, step (σ j) = σ (shift j)) :
    step (∑ j, σ j) = ∑ j, σ j := by
  rw [map_sum]
  simp_rw [move]
  exact Equiv.sum_comp shift σ

theorem spread {p r q e : ℝ} (po : p ≤ 1) (he : 0 ≤ e)
    (rp : 0 ≤ r) (rq : r ≤ 1) (quality : p - e ≤ q) :
    p - (r+e) ≤ (1-r)*q := by
  nlinarith [mul_nonneg (sub_nonneg.mpr rq) (sub_nonneg.mpr quality),
    mul_nonneg rp (sub_nonneg.mpr po), mul_nonneg rp he]

theorem cell {J : Type} (s : Finset J) (n : ℝ) (p t : J → ℝ)
    (ht : (∑ j ∈ s, t j) = n)
    (upper : ∀ j ∈ s, p j ≤ n * t j) :
    (∑ j ∈ s, p j) ≤ n^2 := by
  have g := Finset.sum_le_sum upper
  rw [← Finset.mul_sum, ht] at g
  nlinarith

theorem clusters {I J : Type} (u : Finset I) (s : Finset J)
    (n : I → ℝ) (p t : I → J → ℝ)
    (ht : ∀ i ∈ u, (∑ j ∈ s, t i j) = n i)
    (upper : ∀ i ∈ u, ∀ j ∈ s, p i j ≤ n i * t i j) :
    (∑ i ∈ u, ∑ j ∈ s, p i j) ≤ ∑ i ∈ u, (n i)^2 := by
  exact Finset.sum_le_sum fun i hi => cell s _ _ _ (ht i hi) (upper i hi)

theorem equalized (x y : ℝ) (h : x = y) : (x+(1-y))/2 = 1/2 := by
  linarith

end Station491

#print axioms Station491.preserved
#print axioms Station491.spread
#print axioms Station491.cell
#print axioms Station491.clusters
#print axioms Station491.equalized
