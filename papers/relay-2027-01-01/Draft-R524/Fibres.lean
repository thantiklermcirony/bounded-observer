import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Linarith

namespace Inside524.Fibres

open Finset

variable {X : Type*}

theorem growth (T : ℕ) (r : ℕ → X → ℕ) (s : Finset X)
    (init : ∀ x, 1 ≤ r 0 x)
    (step : ∀ t < T, ∀ y, (∑ x ∈ s, r t x) ≤ r (t+1) y)
    (y : X) : s.card ^ T ≤ r T y := by
  induction T generalizing y with
  | zero => simpa using init y
  | succ t ih =>
    rw [pow_succ, Nat.mul_comm]
    have h := sum_le_sum (s := s) (fun x _ => ih (fun i lt z => step i (by omega) z) x)
    simp only [sum_const,smul_eq_mul] at h
    exact h.trans (step t (by omega) y)

theorem capacity [Fintype X] (T : ℕ) (r : ℕ → X → ℕ) (s : Finset X)
    (init : ∀ x, 1 ≤ r 0 x)
    (step : ∀ t < T, ∀ y, (∑ x ∈ s, r t x) ≤ r (t+1) y)
    (n : ℕ) (fit : (∑ y, r T y) ≤ n) :
    Fintype.card X * s.card ^ T ≤ n := by
  have h := sum_le_sum (s := univ) (fun x _ => growth T r s init step x)
  simp only [sum_const,card_univ,smul_eq_mul] at h
  exact h.trans fit

end Inside524.Fibres

#print axioms Inside524.Fibres.growth
#print axioms Inside524.Fibres.capacity
