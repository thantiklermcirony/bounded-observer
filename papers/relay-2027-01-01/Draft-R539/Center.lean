import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Inside539.Center

open Finset

theorem head {I : Type*} (s : Finset I) (w x : I → ℝ) (hi : ℝ)
    (sorted : ∀ i ∈ s, hi ≤ x i) (four : ∀ i ∈ s, w i ≤ 4) :
    ∑ i ∈ s, w i * x i ≤ 4 * ∑ i ∈ s, x i - (4 * s.card - ∑ i ∈ s, w i) * hi := by
  have cap : ∑ i ∈ s, w i * x i ≤ ∑ i ∈ s, (4*x i - (4-w i)*hi) := by
    apply sum_le_sum
    intro i h
    nlinarith only [mul_nonneg (sub_nonneg.mpr (four i h)) (sub_nonneg.mpr (sorted i h))]
  rw [sum_sub_distrib, ← mul_sum, ← sum_mul, sum_sub_distrib, sum_const, nsmul_eq_mul] at cap
  convert cap using 1
  ring

theorem transfer {I : Type*} [Fintype I] (s : Finset I) (w x : I → ℝ)
    (hi lo d : ℝ) (cut : lo ≤ hi) (pos : 0 ≤ lo)
    (sorted : ∀ i ∈ s, hi ≤ x i) (tail : ∀ i ∉ s, x i ≤ lo)
    (four : ∀ i ∈ s, w i ≤ 4) (nonneg : ∀ i, 0 ≤ w i)
    (inside : ∑ i ∈ s, w i ≤ 4 * s.card - d) (mass : ∑ i, w i ≤ 4 * s.card) :
    ∑ i, w i * x i ≤ 4 * ∑ i ∈ s, x i - d * (hi-lo) := by
  classical
  have h : ∑ i ∈ univ \ s, w i * x i ≤ (∑ i ∈ univ \ s, w i) * lo := by
    rw [sum_mul]
    exact sum_le_sum fun i g => mul_le_mul_of_nonneg_left (tail i (mem_sdiff.mp g).2) (nonneg i)
  rw [← sum_sdiff (subset_univ s)] at mass ⊢
  have top := head s w x hi sorted four
  nlinarith only [top, h, mul_le_mul_of_nonneg_right mass pos,
    mul_le_mul_of_nonneg_right inside (sub_nonneg.mpr cut)]

theorem recurrence (a b c d : ℝ) :
    4*b - d*((b-a)-(c-b)) = d*a+(4-2*d)*b+d*c := by ring

theorem propagate (d a b c A B C : ℝ) (pos : 0 ≤ d) (maxd : d ≤ 2)
    (ha : a ≤ A) (hb : b ≤ B) (hc : c ≤ C) :
    d*a+(4-2*d)*b+d*c ≤ d*A+(4-2*d)*B+d*C := by
  exact add_le_add (add_le_add (mul_le_mul_of_nonneg_left ha pos)
    (mul_le_mul_of_nonneg_left hb (by linarith))) (mul_le_mul_of_nonneg_left hc pos)

theorem allSteps (h : ℕ) (d : ℕ → ℝ) (a b : ℕ → ℕ → ℝ)
    (pos : ∀ i, 0 ≤ d i) (cap : ∀ i, d i ≤ 2) (start : ∀ i, i ≤ h → a 0 i ≤ b 0 i)
    (step : ∀ t i, i ≤ h → a (t+1) i ≤ d i*a t (i-1)+(4-2*d i)*a t i+d i*a t (min (i+1) h))
    (exactStep : ∀ t i, i ≤ h → d i*b t (i-1)+(4-2*d i)*b t i+d i*b t (min (i+1) h) ≤ b (t+1) i) :
    ∀ t i, i ≤ h → a t i ≤ b t i := by
  intro t
  induction t with
  | zero => exact start
  | succ t ih =>
    intro i hi
    exact (step t i hi).trans ((propagate _ _ _ _ _ _ _ (pos i) (cap i)
      (ih (i-1) (Nat.le_trans (Nat.sub_le _ _) hi)) (ih i hi)
      (ih (min (i+1) h) (min_le_right _ _))).trans (exactStep t i hi))

end Inside539.Center

#print axioms Inside539.Center.head
#print axioms Inside539.Center.transfer
#print axioms Inside539.Center.recurrence
#print axioms Inside539.Center.propagate
#print axioms Inside539.Center.allSteps
