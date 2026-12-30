import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Selector434

open Finset

theorem oneRate (E c C η r p : ℝ)
    (hC : 0 ≤ C) (hr : 0 ≤ r) (hc : c ≤ C)
    (predict : E^2 ≤ c * η^2) (detect : η^2 * r ≤ 16 * p) :
    E^2 * r ≤ 16 * C * p := by
  calc
    _ ≤ (C * η^2) * r := mul_le_mul_of_nonneg_right
      (le_trans predict (mul_le_mul_of_nonneg_right hc (sq_nonneg η))) hr
    _ = C * (η^2 * r) := by ring
    _ ≤ C * (16 * p) := mul_le_mul_of_nonneg_left detect hC
    _ = _ := by ring

theorem weightedGate {ι : Type*} (t : Finset ι) (w c η r p : ι → ℝ)
    (γ E C : ℝ) (hC : 0 ≤ C) (hw : ∀ j ∈ t, 0 ≤ w j)
    (hr : ∀ j ∈ t, 0 ≤ r j) (hc : ∀ j ∈ t, c j ≤ C)
    (predict : ∀ j ∈ t, E^2 ≤ c j * (η j)^2)
    (detect : ∀ j ∈ t, (η j)^2 * r j ≤ 16 * p j)
    (ready : γ ≤ ∑ j ∈ t, w j * r j) :
    γ * E^2 ≤ 16 * C * ∑ j ∈ t, w j * p j := by
  refine le_trans (mul_le_mul_of_nonneg_right ready (sq_nonneg E)) ?_
  rw [Finset.sum_mul, Finset.mul_sum]
  refine Finset.sum_le_sum ?_
  intro j hj
  have h := oneRate E (c j) C (η j) (r j) (p j) hC (hr j hj)
    (hc j hj) (predict j hj) (detect j hj)
  linarith only [mul_le_mul_of_nonneg_left h (hw j hj)]

theorem singleExcitation {ι : Type*} [DecidableEq ι] (t : Finset ι)
    (g : ι → ℝ) (k : ι) (hk : k ∈ t) :
    (∑ i ∈ t, g i * (if i = k then (1 : ℝ) else 0)) = g k := by
  simp [mul_ite, hk]

theorem selectedAction {ι V : Type*} [DecidableEq ι] [AddCommMonoid V] [Module ℝ V]
    (t : Finset ι) (g : ι → ℝ) (k : ι) (hk : k ∈ t) (v : V) :
    (∑ i ∈ t, g i • ((if i = k then (1 : ℝ) else 0) • v)) = g k • v := by
  simp only [smul_smul, ← Finset.sum_smul, singleExcitation t g k hk]

theorem redlessIdentity (p : ℝ) (mass : ℕ → ℝ) (base : mass 0 = 1)
    (step : ∀ n, mass (n+1) = mass n * (1-p)) (N : ℕ) :
    mass N = (1-p)^N := by
  induction N with
  | zero => simpa using base
  | succ n ih => rw [step, ih, pow_succ]

theorem freshDraws {ι : Type*} (t : Finset ι) (w p : ι → ℝ)
    (total : ∑ j ∈ t, w j = 1) (mass : ℕ → ℝ) (base : mass 0 = 1)
    (step : ∀ n, mass (n+1) = mass n * ∑ j ∈ t, w j * (1-p j))
    (N : ℕ) : mass N = (1 - ∑ j ∈ t, w j * p j)^N := by
  apply redlessIdentity _ mass base _ N
  intro n
  rw [step]
  simp only [mul_sub, mul_one, Finset.sum_sub_distrib, total]

theorem redlessUpper (q : ℝ) (hq : q ≤ 1) (mass : ℕ → ℝ) (base : mass 0 ≤ 1)
    (step : ∀ n, mass (n+1) ≤ mass n * (1-q)) (N : ℕ) :
    mass N ≤ (1-q)^N := by
  induction N with
  | zero => simpa using base
  | succ n ih =>
    rw [pow_succ]
    exact le_trans (step n) (mul_le_mul_of_nonneg_right ih (sub_nonneg.mpr hq))

theorem fixedTrials (γ E C q : ℝ) (p mass : ℕ → ℝ)
    (hC : 0 < C) (hq : q ≤ 1) (gap : 16*C*q ≤ γ*E^2)
    (test : ∀ n, γ*E^2 ≤ 16*C*p n)
    (hm : ∀ n, 0 ≤ mass n) (base : mass 0 ≤ 1)
    (step : ∀ n, mass (n+1) ≤ mass n * (1-p n)) (N : ℕ) :
    mass N ≤ (1-q)^N := by
  apply redlessUpper q hq mass base _ N
  intro n
  have h : q ≤ p n :=
    le_of_mul_le_mul_left (le_trans gap (test n)) (show 0 < 16*C by linarith)
  exact le_trans (step n) (mul_le_mul_of_nonneg_left (sub_le_sub_left h 1) (hm n))

end Selector434

#print axioms Selector434.oneRate
#print axioms Selector434.weightedGate
#print axioms Selector434.singleExcitation
#print axioms Selector434.selectedAction
#print axioms Selector434.redlessIdentity
#print axioms Selector434.freshDraws
#print axioms Selector434.redlessUpper
#print axioms Selector434.fixedTrials
