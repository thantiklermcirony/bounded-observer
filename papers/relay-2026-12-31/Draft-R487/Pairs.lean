import Mathlib.Combinatorics.Hall.Finite
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace Pairs487

open Finset
variable {I J : Type} [Fintype I] [Fintype J] [DecidableEq J]

theorem capacity (w : I → J → ℝ) (e : I → Finset J) (s : Finset I)
    (pos : ∀ i j, 0 ≤ w i j) (edges : ∀ i j, j ∉ e i → w i j = 0)
    (col : ∀ j, ∑ i, w i j ≤ 1) :
    ∑ i ∈ s, ∑ j, w i j ≤ ((s.biUnion e).card : ℝ) := by
  have row (i : I) (hi : i ∈ s) : ∑ j, w i j = ∑ j ∈ s.biUnion e, w i j := by
    symm
    apply sum_subset (subset_univ _)
    intro j _ hj
    exact edges i j (fun he => hj (mem_biUnion.mpr ⟨i,hi,he⟩))
  calc
    _ = ∑ i ∈ s, ∑ j ∈ s.biUnion e, w i j := sum_congr rfl row
    _ = ∑ j ∈ s.biUnion e, ∑ i ∈ s, w i j := sum_comm
    _ ≤ ∑ _j ∈ s.biUnion e, (1 : ℝ) := by
      apply sum_le_sum
      intro j _
      exact le_trans (sum_le_sum_of_subset_of_nonneg (subset_univ s)
        (fun i _ _ => pos i j)) (col j)
    _ = _ := by simp

theorem pair (w : I → J → ℝ) (e : I → Finset J)
    (pos : ∀ i j, 0 ≤ w i j) (edges : ∀ i j, j ∉ e i → w i j = 0)
    (row : ∀ i, ∑ j, w i j = 1) (col : ∀ j, ∑ i, w i j ≤ 1) :
    ∃ f : I → J, Function.Injective f ∧ ∀ i, f i ∈ e i := by
  apply (Finset.all_card_le_biUnion_card_iff_existsInjective' e).mp
  intro s
  have h := capacity w e s pos edges col
  simp only [row, sum_const, nsmul_eq_mul, mul_one] at h
  exact_mod_cast h

theorem moment (x u : I → ℝ) (c a b z : ℝ)
    (p : ∀ i, 0 ≤ u i)
    (z0 : a*(1-c)^2 = 1) (b0 : b = 4*c*a)
    (one : ∑ i, u i*(1-x i) = (1-c)/2)
    (two : ∑ i, u i*(1-(2*(x i)^2-1)) = 1-c^2)
    (t : I → ℝ) (support : ∀ i, 1+t i ≤ 2*a*(x i-c)^2)
    (limit : ∑ i, u i*(1-t i) = z) (cap : z ≤ 1) :
    z = 1 ∧ ∀ i, 0 < u i → 1+t i = 2*a*(x i-c)^2 := by
  have e (i : I) : u i*(2*a*(x i-c)^2 - (1+t i)) =
      u i*(1-t i) - a*(u i*(1-(2*(x i)^2-1))) + b*(u i*(1-x i)) := by
    rw [b0]
    linear_combination 2*u i*z0
  have ne (i : I) (_ : i ∈ univ) : 0 ≤ u i*(2*a*(x i-c)^2 - (1+t i)) :=
    mul_nonneg (p i) (sub_nonneg.mpr (support i))
  have hn := sum_nonneg ne
  have eq : (∑ i, u i*(2*a*(x i-c)^2 - (1+t i))) = z - 1 := by
    simp only [e, sum_add_distrib, sum_sub_distrib, ← mul_sum, limit, one, two]
    rw [b0]
    linear_combination -z0
  have zz : z = 1 := by linarith
  refine ⟨zz, ?_⟩
  intro i hi
  have h := (sum_eq_zero_iff_of_nonneg ne).mp (eq.trans (by linarith)) i (mem_univ i)
  linarith [(mul_eq_zero.mp h).resolve_left hi.ne']

end Pairs487

#print axioms Pairs487.capacity
#print axioms Pairs487.pair
#print axioms Pairs487.moment
