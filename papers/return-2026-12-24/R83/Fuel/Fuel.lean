import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Fuel
noncomputable section
open Complex

-- (1 + i*x) is the denominator of (i*x Identity + Swap).
theorem exchange_pair (x y : ℂ) :
    ((x*I)*(y*I)+1 = 0 ∧ x*I+y*I = (1+x*I)*(1+y*I)) ↔ x*y=1 := by
  have q : (x*I)*(y*I) = -(x*y) := by
    rw [mul_mul_mul_comm, I_mul_I]; ring
  rw [q]
  constructor
  · intro h
    linear_combination -h.1
  · intro h
    constructor
    · rw [h]; ring
    · linear_combination -q + h

def readZ (x z a : ℝ) := (x^2*a+z)/(1+x^2)

theorem one_touch (x z : ℝ) (hx : 0 < x) :
    0 < readZ x z 1 - readZ x z (-1) := by
  unfold readZ
  field_simp
  nlinarith [sq_pos_of_pos hx]

-- A reset forces equal endpoint responses to opposite local preparations.
-- Apply to archive inputs in the forward circuit, sink inputs in its inverse.
theorem gate_count (n g : ℕ) (deg : Fin (4*n) → ℕ)
    (inc : ∑ i, deg i = 2*g)
    (response : Fin (4*n) → ℝ → ℝ)
    (constant : ∀ i, response i 1 = response i (-1))
    (untouched : ∀ i, deg i = 0 → ∀ a, response i a = a)
    (single : ∀ i, deg i = 1 → ∃ x z, 0 < x ∧ ∀ a, response i a = readZ x z a) :
    4*n ≤ g := by
  have lower (i) : 2 ≤ deg i := by
    have e := constant i
    by_contra h
    have d : deg i = 0 ∨ deg i = 1 := by omega
    rcases d with d|d
    · rw [untouched i d, untouched i d] at e
      norm_num at e
    · obtain ⟨x,z,hx,hz⟩ := single i d
      rw [hz, hz] at e
      linarith [one_touch x z hx]
  have h : (∑ _i : Fin (4*n), (2 : ℕ)) ≤ ∑ i, deg i :=
    Finset.sum_le_sum (fun i _ => lower i)
  rw [inc] at h
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul] at h
  omega

def base (q : ℝ) := q*(1+q)/2

theorem noisy_reset (q p : ℝ) :
    q^2 + 2*q*(1-q)/4 + (1-q)^2*p = base q + (1-q)^2*p := by
  unfold base
  ring

theorem two_flags (q x y xy : ℝ) :
    (base q)^2 + base q*(1-q)^2*(x+y) + (1-q)^4*xy -
      (base q+(1-q)^2*x)*(base q+(1-q)^2*y) = (1-q)^4*(xy-x*y) := by
  ring

end
end Fuel

#print axioms Fuel.exchange_pair
#print axioms Fuel.one_touch
#print axioms Fuel.gate_count
#print axioms Fuel.noisy_reset
#print axioms Fuel.two_flags
