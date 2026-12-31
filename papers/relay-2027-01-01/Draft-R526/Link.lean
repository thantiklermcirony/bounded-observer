import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside526.Link

open Finset
variable {I : Type} [Fintype I]

theorem edge (P : I → I → ℝ) (h : I → ℝ) (b : ℝ)
    (pos : ∀ i j, 0 ≤ P i j)
    (rng : ∀ i j, |h i - h j| ≤ b) :
    |(∑ i, (∑ j, P i j) * h i) - ∑ j, (∑ i, P i j) * h j| ≤
    b * ∑ i, ∑ j, (if h i = h j then 0 else P i j) := by
  simp_rw [sum_mul]
  rw [sum_comm (f := fun j i => P i j * h j), ← sum_sub_distrib, mul_sum]
  refine le_trans (abs_sum_le_sum_abs _ _) (sum_le_sum fun i _ => ?_)
  rw [← sum_sub_distrib, mul_sum]
  refine le_trans (abs_sum_le_sum_abs _ _) (sum_le_sum fun j _ => ?_)
  rw [← mul_sub, abs_mul, abs_of_nonneg (pos i j)]
  split
  · rename_i eq
    simp [eq]
  · rw [mul_comm b]
    exact mul_le_mul_of_nonneg_left (rng i j) (pos i j)

theorem walk (x e : ℕ → ℝ) (b : ℝ) (n : ℕ)
    (step : ∀ j < n, |x j - x (j+1)| ≤ b * e j) :
    |x 0 - x n| ≤ b * ∑ j ∈ range n, e j := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, mul_add]
    have ha := ih (fun j H => step j (Nat.lt_succ_of_lt H))
    have hb := step n (Nat.lt_succ_self n)
    exact (abs_sub_le (x 0) (x n) (x (n+1))).trans (add_le_add ha hb)

theorem centered (p h g f : I → ℝ) (a b C : ℝ)
    (norm : ∑ i, p i = 1) (dif : ∀ i, h i - g i = f i - a)
    (test : |(∑ i, p i * h i) - ∑ i, p i * g i| ≤ b * C) :
    |(∑ i, p i * f i) - a| ≤ b * C := by
  rw [← sum_sub_distrib] at test
  simp_rw [← mul_sub, dif, mul_sub] at test
  rw [sum_sub_distrib, ← sum_mul, norm, one_mul] at test
  exact test

theorem diagnostic (p C : ℝ) (bound : |p - 17/20| ≤ 19/20*C)
    (low : p ≤ 3/4) : 2 ≤ 19*C := by
  have H := (abs_le.mp bound).1
  linarith

theorem swivel (x C : ℝ) (bd : |x - (-x)| ≤ 2*C) :
    |x| ≤ C := by
  apply abs_le.mpr
  obtain ⟨ha,hb⟩ := abs_le.mp bd
  constructor <;> linarith

end Inside526.Link

#print axioms Inside526.Link.edge
#print axioms Inside526.Link.walk
#print axioms Inside526.Link.centered
#print axioms Inside526.Link.diagnostic
#print axioms Inside526.Link.swivel
