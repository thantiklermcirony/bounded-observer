import Mathlib.Algebra.Ring.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Resource487

theorem together {R : Type} [Monoid R] (T V S J : R)
    (tick : V*T = T*V) (prep : T*J = J*T) :
    J*V*T*S*J = T*(J*V*S*J) := by
  rw [mul_assoc J V T,tick,← mul_assoc J T V,← prep]
  simp only [mul_assoc]

theorem budget (q p w e f : ℝ)
    (e1 : q^2 ≤ w^2*e) (e2 : q^2 ≤ w^2*f)
    (both : e+f ≤ 8*p) :
    q^2 ≤ 4*w^2*p := by
  nlinarith [mul_le_mul_of_nonneg_left both (sq_nonneg w)]

theorem size (p r q m : ℝ) (hq : 0 ≤ q)
    (en : q^2 ≤ m^2*p) (signal : r^2 ≤ 4*q) :
    r^4 ≤ 16*m^2*p := by
  have h := mul_le_mul_of_nonneg_right signal (sq_nonneg r)
  have g := mul_le_mul_of_nonneg_right signal hq
  nlinarith

end Resource487

#print axioms Resource487.together
#print axioms Resource487.budget
#print axioms Resource487.size
