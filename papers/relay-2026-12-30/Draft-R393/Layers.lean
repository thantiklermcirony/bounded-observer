import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The characteristic-function comparison and lower side of the
thermal likelihood estimate used for the two R393 observation models. -/
namespace Layers393

theorem propagation (z : ℂ) (hz : ‖z‖ = 1) (f : ℕ → ℂ) (a m : ℕ) (b : ℝ)
    (step : ∀ j, a ≤ j → j < a + m → ‖f j - z * f (j+1)‖ ≤ b) :
    ‖f a - z^m * f (a+m)‖ ≤ (m:ℝ) * b := by
  induction m with
  | zero => simp
  | succ n ih =>
    have h := ih (fun j lo hi => step j lo (by omega))
    have e := step (a+n) (by omega) (by omega)
    rw [show f a - z^(n+1) * f (a+(n+1)) =
         (f a - z^n * f (a+n)) + z^n * (f (a+n) - z * f (a+n+1)) by
          rw [Nat.add_assoc a n 1, pow_succ]; ring]
    have t := norm_add_le (f a - z^n * f (a+n)) (z^n * (f (a+n) - z * f (a+n+1)))
    apply t.trans
    rw [norm_mul, norm_pow, hz, one_pow, one_mul, Nat.cast_succ, add_mul, one_mul]
    exact add_le_add h e

theorem negativeCost (x : ℝ) : |x| ≤ x + 2 * Real.exp (-x) := by
  apply abs_le.mpr
  constructor
  · linarith [Real.add_one_le_exp (-x)]
  · linarith [Real.exp_pos (-x)]

variable {ι : Type*} [Fintype ι]

theorem absoluteCost (p L : ι → ℝ) (hp : ∀ i, 0 ≤ p i)
    (mass : (∑ i, p i * Real.exp (-L i)) ≤ 1) :
    (∑ i, p i * |L i|) ≤ (∑ i, p i * L i) + 2 := by
  have r : (∑ i, p i * |L i|) ≤ ∑ i, (p i * L i + 2 * (p i * Real.exp (-L i))) := by
    apply Finset.sum_le_sum
    intro i _
    have h := mul_le_mul_of_nonneg_left (negativeCost (L i)) (hp i)
    linarith
  rw [Finset.sum_add_distrib, ← Finset.mul_sum] at r
  linarith

theorem tangent (x c : ℝ) : Real.exp c * (x-c+1) ≤ Real.exp x := by
  have h := mul_le_mul_of_nonneg_left (Real.add_one_le_exp (x-c)) (Real.exp_pos c).le
  rw [← Real.exp_add, add_sub_cancel] at h
  exact h

theorem compare (p L : ι → ℝ) (hp : ∀ i, 0 ≤ p i)
    (unit : ∑ i, p i = 1)
    (mass : (∑ i, p i * Real.exp (-L i)) ≤ 1)
    (s : ℝ) (hs : 0 ≤ s) :
    Real.exp (-s * ((∑ i, p i * L i) + 2)) ≤
      ∑ i, p i * Real.exp (-s * |L i|) := by
  let c := -s * ((∑ i, p i * L i) + 2)
  have t : (∑ i, p i * Real.exp (-s * |L i|)) ≥
      Real.exp c * (-s * (∑ i, p i * |L i|) + (1-c) * ∑ i, p i) := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i _
    have h := mul_le_mul_of_nonneg_left (tangent (-s * |L i|) c) (hp i)
    linarith
  rw [unit, mul_one] at t
  have h : c ≤ -s * ∑ i, p i * |L i| :=
    mul_le_mul_of_nonpos_left (absoluteCost p L hp mass) (neg_nonpos.mpr hs)
  apply le_trans _ t
  change Real.exp c ≤ _
  nlinarith [Real.exp_pos c]

end Layers393
#print axioms Layers393.propagation
#print axioms Layers393.negativeCost
#print axioms Layers393.absoluteCost
#print axioms Layers393.tangent
#print axioms Layers393.compare
