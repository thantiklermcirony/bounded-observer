import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

namespace Words406

variable {A : Type*} [Ring A]

theorem involutions (R S T : A) (φ : A →+* A)
    (step : φ R = S) (same : R = T) (inv : T * R = 1) (odd : S * R = -(T * S)) :
    R * R = 1 ∧ S * S = 1 ∧ S * R = -(R * S) := by
  subst T
  have h := congrArg φ inv
  rw [map_mul, step, map_one] at h
  exact ⟨inv, h, odd⟩

theorem fourthHistory (R S T : A)
    (same : R = T) (inv : T * R = 1) (odd : S * R = -(T * S)) :
    T * S * R = -S := by
  subst T
  rw [mul_assoc, odd, mul_neg, ← mul_assoc, inv, one_mul]

theorem flipOfSign (R S x : A)
    (odd : S * R = -(R * S)) (plus : R * x = x) :
    R * (S * x) = -(S * x) := by
  have h := congrArg (fun z => z * x) odd
  change S * R * x = -(R * S) * x at h
  rw [mul_assoc, plus, neg_mul, mul_assoc] at h
  exact (neg_eq_iff_eq_neg.mp h.symm)

theorem swappedGenerators (R S : A) (sqR : R * R = 1) (sqS : S * S = 1)
    (odd : S * R = -(R * S)) :
    (R + S) * (R + S) = 1 + 1 ∧
    (R + S) * R = S * (R + S) ∧ (R + S) * S = R * (R + S) := by
  simp only [add_mul, mul_add, sqR, sqS, odd]
  constructor
  · rw [add_assoc, ← add_assoc (-(R * S)), neg_add_cancel, zero_add]
  · exact ⟨add_comm _ _, add_comm _ _⟩

theorem spectator (R S G H : A) (gr : R * G = G * S) (gs : S * G = G * R)
    (hr : R * H = H * S) (hs : S * H = H * R) :
    R * (G * H) = G * H * R ∧ S * (G * H) = G * H * S := by
  constructor
  · rw [← mul_assoc, gr, mul_assoc, hs, mul_assoc]
  · rw [← mul_assoc, gs, mul_assoc, hr, mul_assoc]

theorem biasHistory (p : ℝ) (a b : ℕ → ℝ)
    (init : a 0 - b 0 = 1)
    (nextA : ∀ k, a (k+1) = (1-p)*a k + p*b k)
    (nextB : ∀ k, b (k+1) = (1-p)*b k + p*a k)
    (k : ℕ) : a k - b k = (1-2*p)^k := by
  induction k with
  | zero => simpa using init
  | succ n ih =>
    rw [nextA, nextB, pow_succ, ← ih]
    ring

end Words406

#print axioms Words406.involutions
#print axioms Words406.fourthHistory
#print axioms Words406.flipOfSign
#print axioms Words406.swappedGenerators
#print axioms Words406.spectator
#print axioms Words406.biasHistory
