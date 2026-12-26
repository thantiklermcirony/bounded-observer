import Energy
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
namespace Budgets
open Finset Real
noncomputable section

-- Average the pointwise energy inequality, leaving explicit the
-- kinematic premise and the two output quadratures.
theorem resource {n : ℕ} {w t e : Fin n → ℝ} {B x y : ℝ}
    (hw : ∀ i, 0 ≤ w i) (wt : ∑ i, w i = 1) (ht : ∀ i, 0 ≤ t i)
    (ratio : ∀ i, √(t i/π) ≤ e i) (budget : ∑ i, w i*e i ≤ B)
    (hx : ∑ i, w i*cos (t i) = x) (hy : ∑ i, w i*sin (t i) = y) :
    (1-x)/2 - y/(2*π) ≤ B := by
  have a : (∑ i, w i*((1-cos (t i))/2 - sin (t i)/(2*π))) ≤ ∑ i, w i*e i :=
    sum_le_sum fun i _ => mul_le_mul_of_nonneg_left
      ((Energy.phase (ht i)).trans (ratio i)) (hw i)
  simp only [div_eq_mul_inv, mul_sub, ← mul_assoc, mul_one, sum_sub_distrib,
    ← sum_mul, wt, hx, hy] at a
  simp only [div_eq_mul_inv]
  exact a.trans budget

theorem invariant {n : ℕ} (u : Fin n → ℝ) :
    (∑ i, cosh (u i))^2 - (∑ i, sinh (u i))^2 =
    ∑ i, ∑ j, cosh (u i - u j) := by
  simp_rw [Real.cosh_sub, sum_sub_distrib, ← mul_sum, ← sum_mul, pow_two]

theorem residual {x : ℝ} (pos : 3 ≤ x) :
    x^2-3 < x*√(x^2-4) := by
  have hp : 0 ≤ x^2-4 := by nlinarith
  have hn : 0 ≤ x := by linarith
  have h : (x^2-3)^2 < (x*√(x^2-4))^2 := by
    rw [mul_pow, Real.sq_sqrt hp]
    nlinarith
  by_contra! bad
  exact (not_le_of_gt h) (pow_le_pow_left₀ (by positivity) bad 2)

theorem passes {T : ℕ} {h : ℝ} (ht : 0 < T) (hh : 0 ≤ h) :
    π/2 ≤ T*h^2 ↔ √(π/(2*T)) ≤ h := by
  have k : (0 : ℝ) < T := by exact_mod_cast ht
  rw [Real.sqrt_le_iff, div_le_iff₀ (by positivity : (0:ℝ) < 2*T)]
  constructor
  · intro a
    exact ⟨hh, by linarith⟩
  · rintro ⟨_,a⟩
    linarith

end
end Budgets

#print axioms Budgets.resource
#print axioms Budgets.invariant
#print axioms Budgets.residual
#print axioms Budgets.passes
