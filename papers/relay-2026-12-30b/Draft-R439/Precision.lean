import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Precision439

open Finset Real

-- Weighted tangent at the positive number s. Zero eigenvalues are allowed.
theorem tangent (x s : ℝ) (hx : 0 ≤ x) (hs : 0 < s) :
    s * (x * log x) ≤ s * log s * x + x^2 - s * x := by
  rcases hx.eq_or_lt with hz | hx
  · simp [← hz]
  · have h := mul_le_mul_of_nonneg_left
      (Real.log_le_sub_one_of_pos (div_pos hx hs)) hs.le
    rw [Real.log_div hx.ne' hs.ne', mul_sub s (x / s), mul_div_cancel₀ _ hs.ne',
      mul_one] at h
    linarith only [mul_le_mul_of_nonneg_left h hx.le]

variable {ι : Type*} [Fintype ι] (p : ι → ℝ)

theorem collisionPos (total : ∑ i, p i = 1) : 0 < ∑ i, (p i)^2 := by
  have h : 0 ≤ ∑ i, (p i)^2 := sum_nonneg fun i _ => sq_nonneg _
  rcases h.eq_or_lt with hz | hp
  · have allzero := (sum_eq_zero_iff_of_nonneg (fun i _ => sq_nonneg (p i))).mp hz.symm
    have hpzero (i : ι) : p i = 0 := sq_eq_zero_iff.mp (allzero i (mem_univ i))
    simp [hpzero] at total
  · exact hp

-- The Shannon entropy in nats dominates minus log collision probability.
theorem entropyCollision (hp : ∀ i, 0 ≤ p i) (total : ∑ i, p i = 1) :
    -log (∑ i, (p i)^2) ≤ -(∑ i, p i * log (p i)) := by
  have hs := collisionPos p total
  apply neg_le_neg
  apply le_of_mul_le_mul_left _ hs
  have h := sum_le_sum (s := univ) (fun i _ => tangent (p i) _ (hp i) hs)
  simpa only [sum_sub_distrib, sum_add_distrib, ← mul_sum, total, mul_one,
    add_sub_cancel_right] using h

-- Each entry of q is a Hilbert-Schmidt overlap, already real. The connection
-- between the averaged overlaps and the spectrum is a premise.
variable {X : Type*} [Fintype X] (q : X → X → ℝ) (c : ℝ)

theorem row (diag : ∀ x, q x x ≤ 1) (off : ∀ x y, x ≠ y → q x y ≤ c^2)
    (x : X) : ∑ y, q x y ≤ 1 - c^2 + (Fintype.card X : ℝ) * c^2 := by
  classical
  calc
    _ ≤ ∑ y, ((if y = x then 1 - c^2 else 0) + c^2) := by
      apply sum_le_sum
      intro y _
      by_cases h : y = x
      · subst y
        simpa using diag x
      · simpa only [ite_eq_right h, zero_add] using off x y (Ne.symm h)
    _ = _ := by simp [sum_add_distrib, nsmul_eq_mul]

variable [Nonempty X]

theorem collisionBound (diag : ∀ x, q x x ≤ 1) (off : ∀ x y, x ≠ y → q x y ≤ c^2)
    (avg : ∑ i, (p i)^2 = (∑ x, ∑ y, q x y) / (Fintype.card X : ℝ)^2) :
    ∑ i, (p i)^2 ≤ 1 / (Fintype.card X : ℝ) + (1 - 1 / (Fintype.card X : ℝ)) * c^2 := by
  have hN : 0 < (Fintype.card X : ℝ) := Nat.cast_pos.mpr Fintype.card_pos
  rw [avg]
  have h := sum_le_sum (s := univ) (fun x _ => row q c diag off x)
  rw [sum_const, card_univ, nsmul_eq_mul] at h
  refine le_trans (div_le_div_of_nonneg_right h (sq_nonneg _)) ?_
  apply le_of_eq
  field_simp
  ring

theorem entropyPrecision (hp : ∀ i, 0 ≤ p i) (total : ∑ i, p i = 1)
    (diag : ∀ x, q x x ≤ 1) (off : ∀ x y, x ≠ y → q x y ≤ c^2)
    (avg : ∑ i, (p i)^2 = (∑ x, ∑ y, q x y) / (Fintype.card X : ℝ)^2) :
    -log (1 / (Fintype.card X : ℝ) + (1 - 1 / (Fintype.card X : ℝ)) * c^2) ≤
      -(∑ i, p i * log (p i)) :=
  le_trans (neg_le_neg (log_le_log (collisionPos p total) (collisionBound p q c diag off avg)))
    (entropyCollision p hp total)

-- Any independent upper bound on entropy also bounds attainable precision.
theorem capacity (B : ℝ) (hp : ∀ i, 0 ≤ p i) (total : ∑ i, p i = 1)
    (diag : ∀ x, q x x ≤ 1) (off : ∀ x y, x ≠ y → q x y ≤ c^2)
    (avg : ∑ i, (p i)^2 = (∑ x, ∑ y, q x y) / (Fintype.card X : ℝ)^2)
    (cap : -(∑ i, p i * log (p i)) ≤ B) :
    exp (-B) ≤ 1 / (Fintype.card X : ℝ) + (1 - 1 / (Fintype.card X : ℝ)) * c^2 := by
  have h := (entropyPrecision p q c hp total diag off avg).trans cap
  have hpos := (collisionPos p total).trans_le (collisionBound p q c diag off avg)
  exact (le_log_iff_exp_le hpos).mp (by linarith only [h])

end Precision439

#print axioms Precision439.tangent
#print axioms Precision439.collisionPos
#print axioms Precision439.entropyCollision
#print axioms Precision439.row
#print axioms Precision439.collisionBound
#print axioms Precision439.entropyPrecision
#print axioms Precision439.capacity
