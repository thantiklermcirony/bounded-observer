import Mathlib

/-! Scalar part of the uncalibrated position-test bound. -/
namespace DelayWitness

theorem overlap (x y e c : ℝ) (hc : 0 ≤ c) (h : e ≤ x^2+y^2+2*c*x*y) :
    e ≤ (1+c)*(x^2+y^2) := by
  nlinarith [mul_nonneg hc (sq_nonneg (x-y))]

theorem mixture (p c : ℝ) (hc : 0 ≤ c) (square : c^2=43/128)
    (test : 2*p ≤ 1+c) : p < 79/100 := by
  have ht : c < 58/100 := by
    by_contra! hh
    nlinarith
  linarith

theorem streak (a : ℕ → ℝ) (p : ℝ) (n : ℕ) (hp : 0 ≤ p)
    (start : a 0 ≤ 1) (step : ∀ j < n, a (j+1) ≤ a j * p) :
    a n ≤ p^n := by
  induction n with
  | zero => simpa
  | succ n ih =>
    have h := ih (fun j hj => step j (by omega))
    exact (step n (by omega)).trans ((mul_le_mul_of_nonneg_right h hp).trans_eq
      (pow_succ p n).symm)

theorem five (a : ℕ → ℝ) (start : a 0 ≤ 1)
    (step : ∀ j < 5, a (j+1) ≤ a j * (43/128)) :
    a 5 < 1/100 := by
  exact lt_of_le_of_lt (streak a (43/128) 5 (by norm_num) start step) (by norm_num)

theorem twenty (a : ℕ → ℝ) (start : a 0 ≤ 1)
    (step : ∀ j < 20, a (j+1) ≤ a j * (79/100)) :
    a 20 < 1/100 := by
  exact lt_of_le_of_lt (streak a (79/100) 20 (by norm_num) start step) (by norm_num)

end DelayWitness
#print axioms DelayWitness.overlap
#print axioms DelayWitness.mixture
#print axioms DelayWitness.streak
#print axioms DelayWitness.five
#print axioms DelayWitness.twenty
