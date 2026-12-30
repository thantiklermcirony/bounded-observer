import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Pulse432

theorem commutatorStep (J r b : ℝ) (a : ℝ) (h : 0 ≤ J) (hr : 0 ≤ r)
    (ha : a ≤ b) : (2*r*J)*a ≤ 2*J*(r*b) := by
  calc
    _ ≤ (2*r*J)*b := mul_le_mul_of_nonneg_left ha
      (mul_nonneg (mul_nonneg (show (0:ℝ) ≤ 2 by linarith) hr) h)
    _ = _ := by ring

theorem coefficientGrowth (J : ℝ) (hJ : 0 ≤ J) (b : ℕ → ℝ)
    (base : b 0 ≤ 1)
    (step : ∀ k : ℕ, b (k+1) ≤ (2*((k:ℝ)+1)*J)*b k) :
    ∀ d : ℕ, b d ≤ (2*J)^d * (Nat.factorial d : ℝ) := by
  intro d
  induction d with
  | zero => simpa using base
  | succ d ih =>
    have hd : 0 ≤ (d : ℝ) + 1 := add_nonneg (Nat.cast_nonneg _) zero_le_one
    refine le_trans (step d) (le_trans (commutatorStep J _ _ _ hJ hd ih) ?_)
    rw [Nat.factorial_succ, Nat.cast_mul, Nat.cast_add, Nat.cast_one, pow_succ]
    exact le_of_eq (by ring)

theorem mass (m n : ℝ) (hn : 0 ≤ n) (hm : 1 ≤ m) :
    3*n*(6*m+18*m^2)+6*n*m ≤ 78*n*m^2 := by
  have h : 0 ≤ n*m*(m-1) := mul_nonneg
    (mul_nonneg hn (le_trans zero_le_one hm)) (sub_nonneg.mpr hm)
  linarith

theorem calibrationPass (a q t : ℝ) (h : q ≤ t/4) (e : a-q ≤ t/4) : a ≤ t/2 := by
  linarith

theorem sound (a q t : ℝ) (h : a ≤ t/2) (e : q-a ≤ t/4) : q ≤ 3*t/4 := by
  linarith

theorem localError (u r d : ℝ) :
    (u*r)^2+(u*(d+1)*r/2)^2=(u*r)^2*(1+(d+1)^2/4) := by
  ring

end Pulse432

#print axioms Pulse432.commutatorStep
#print axioms Pulse432.coefficientGrowth
#print axioms Pulse432.mass
#print axioms Pulse432.calibrationPass
#print axioms Pulse432.sound
#print axioms Pulse432.localError
