import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Recoil

theorem drift (F G E t r u : ℝ) :
    (F-u*(t+r))-(G-u*t)-(E-u*r) = F-G-E := by ring

/-- F is the initial top frequency, G the final top frequency, H the
    rest value. Here t = Q-r. Use the three-point convexity inequality. -/
theorem lower {F G H E t r M a : ℝ} (hr : 0 < r)
    (cvx : t*F ≥ (t+r)*G-r*H) (rest : H ≤ M) (slope : t*a-M ≤ G) :
    t*(r*a-E)-2*M*r ≤ t*(F-G-E) := by
  nlinarith [mul_le_mul_of_nonneg_left rest hr.le,
    mul_le_mul_of_nonneg_left slope hr.le]

/-- Arbitrarily large final momenta with no gain force the price floor.
    Feed in the secant bound, whose matrix inputs are proved on paper. -/
theorem price {M r E a : ℝ} (hM : 0 ≤ M) (hr : 0 < r)
    (h : ∀ L : ℝ, 0 < L → ∃ t : ℝ, L < t ∧ t*(r*a-E) ≤ 2*M*r) :
    r*a ≤ E := by
  by_contra! bad
  have hp := sub_pos.mpr bad
  obtain ⟨t,ht,hq⟩ := h ((2*M*r+1)/(r*a-E)) (by positivity)
  have step : 2*M*r+1 < t*(r*a-E) := (div_lt_iff₀ hp).mp ht
  linarith

theorem guarantee {M r E a t g : ℝ} (ht : 0 < t)
    (h : t*(r*a-E)-2*M*r ≤ t*g)
    (budget : 2*M*r < t*(r*a-E)) : 0 < g := by
  apply pos_of_mul_pos_right _ ht.le
  linarith

theorem centered (x a b r : ℝ) (hr : 0 ≤ r) (hab : b ≤ a)
    (gap : x ≥ r*a ∨ x ≤ r*b) :
    r*((a-b)/2) ≤ |x-r*((a+b)/2)| := by
  have h := mul_nonneg hr (sub_nonneg.mpr hab)
  rcases gap with g|g
  · nlinarith [le_abs_self (x-r*((a+b)/2))]
  · nlinarith [neg_le_abs (x-r*((a+b)/2))]

theorem converse (F G E a r : ℝ) (inc : F-G ≤ r*a) (cost : r*a ≤ E) :
    F-G-E ≤ 0 := by linarith

#print axioms drift
#print axioms lower
#print axioms price
#print axioms guarantee
#print axioms centered
#print axioms converse
end Recoil
