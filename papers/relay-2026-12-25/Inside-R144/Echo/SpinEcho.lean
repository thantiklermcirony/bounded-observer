import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace SpinEcho
variable {R : Type} [Ring R]

theorem start (x y : R) (xx : x*x=1) (anti : y*x= -(x*y)) :
    (-x*y)*x-x*(-x*y)=y+y := by
  rw [mul_assoc (-x) y x, anti, neg_mul_neg, ← mul_assoc, xx, one_mul,
      neg_mul, mul_neg, ← mul_assoc, xx, one_mul, sub_neg_eq_add]

theorem finish (x y : R) (yy : y*y=1) (anti : y*x= -(x*y)) :
    (-x*y)*y-y*(-x*y)= -(x+x) := by
  rw [mul_assoc (-x) y y, yy, mul_one, ← mul_assoc, mul_neg y x, anti,
      neg_neg, mul_assoc, yy, mul_one]
  noncomm_ring

theorem other (x y z : R) (a : z*x= -(x*z)) (b : z*y= -(y*z)) :
    (-x*y)*z-z*(-x*y)=0 := by
  rw [← mul_assoc z (-x) y, mul_neg z x, a, neg_neg, mul_assoc x z y, b]
  noncomm_ring

/-- Adjoint dynamics of an arbitrary finite set of active spin bonds. -/
theorem generator (c : ℕ → R) (edges : Finset ℕ) (k : ℕ)
    (sq : c k*c k=1)
    (bond : ∀ j ∈ edges, c (j+1)*c j= -(c j*c (j+1)))
    (anti : ∀ j ∈ edges, k ≠ j → k ≠ j+1 →
      c k*c j= -(c j*c k) ∧ c k*c (j+1)= -(c (j+1)*c k)) :
    (∑ j ∈ edges, -(c j)*c (j+1))*c k - c k*(∑ j ∈ edges, -(c j)*c (j+1)) =
      ∑ j ∈ edges, if k=j then c (j+1)+c (j+1)
        else if k=j+1 then -(c j+c j) else 0 := by
  rw [sum_mul, mul_sum, ← sum_sub_distrib]
  apply sum_congr rfl
  intro j hj
  split
  next h =>
    subst k
    exact start _ _ sq (bond _ hj)
  next h =>
    split
    next he =>
      subst k
      exact finish _ _ sq (bond _ hj)
    next he => exact other _ _ _ (anti j hj h he).1 (anti j hj h he).2

/-- Orthogonal weighted strings. Absorb the real coefficients into the summands. -/
theorem squared (s : Finset ℕ) (c : ℕ → R)
    (anti : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → c i*c j= -(c j*c i)) :
    (∑ i ∈ s, c i)*(∑ i ∈ s, c i) = ∑ i ∈ s, c i*c i := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have e : c a*(∑ i ∈ s, c i) = -((∑ i ∈ s, c i)*c a) := by
      rw [mul_sum, sum_mul, ← sum_neg_distrib]
      apply sum_congr rfl
      intro i hi
      exact anti a (by simp) i (by simp [hi]) (fun h => ha (h.symm ▸ hi))
    have small := ih (fun i hi j hj h => anti i (by simp [hi]) j (by simp [hj]) h)
    rw [sum_insert ha, sum_insert ha, add_mul, mul_add, mul_add, small, e, ← add_assoc,
        add_assoc (c a*c a), neg_add_cancel, add_zero]

theorem readout (p overlap e : ℝ) (rate : 2*p = 1+overlap)
    (residual : 2-2*overlap ≤ e^2) : 1-e^2/4 ≤ p := by
  linarith
end SpinEcho

#print axioms SpinEcho.start
#print axioms SpinEcho.finish
#print axioms SpinEcho.other
#print axioms SpinEcho.generator
#print axioms SpinEcho.squared
#print axioms SpinEcho.readout
