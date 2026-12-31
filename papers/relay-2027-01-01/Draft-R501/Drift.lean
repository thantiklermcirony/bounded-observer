import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum


import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Positivity

namespace Drift501

theorem transport {R : Type} [Ring R] (A B C E : R) :
    (E*A + A*E)*B*C*E - A*(E*B+B*E)*C*E + A*B*(E*C+C*E)*E =
    E*A*B*C*E + A*B*C*E*E := by
  noncomm_ring

theorem recurrence (a b t : ℝ) (ht : t*(1-a) = a-b) :
    b+t*(1-a) = a ∧ a+t*(a-1) = b ∧
    1+2*t*(b-a)+2*t^2*(1-a) = 1 := by
  refine ⟨by linarith, by linarith, ?_⟩
  nlinarith [congrArg (fun x : ℝ => t*x) ht]

theorem projection (a b r p q : ℝ)
    (hp : p+q*a = a) (hq : p*a+q = b) (hr : r^2 = 1-p*a-q*b) :
    r^2*(1-a^2) = (1-b)*(1+b-2*a^2) := by
  have h1 : p*(1-a^2) = a*(1-b) := by nlinarith [congrArg (fun x : ℝ => a*x) hq]
  have h2 : q*(1-a^2) = b-a^2 := by nlinarith [congrArg (fun x : ℝ => a*x) hp]
  rw [hr]
  nlinarith [congrArg (fun x : ℝ => a*x) h1, congrArg (fun x : ℝ => b*x) h2]

theorem noise (u rho v r e s : ℝ)
    (hl : u*(1-rho)^2 ≤ (1-u)*v) (he : e^2 = 2*r^2*(1-rho))
    (hs : s^2 = r^4*v) : u*e^4 ≤ 4*(1-u)*s^2 := by
  calc
    _ = 4*r^4*(u*(1-rho)^2) := by rw [show e^4 = (e^2)^2 by ring, he]; ring
    _ ≤ 4*r^4*((1-u)*v) := by exact mul_le_mul_of_nonneg_left hl (by positivity)
    _ = _ := by rw [hs]; ring

theorem robust (h e p q z : ℝ) (hh : 0 < h) (hz : 0 ≤ z)
    (hp : h*e^2 ≤ p+e*q) (hb : z^2 = q^2+4*h*p) : 2*h*e ≤ q+z := by
  have hs : (2*h*e-q)^2 ≤ z^2 := by
    nlinarith [mul_le_mul_of_nonneg_left hp hh.le]
  by_contra! bad
  have h1 : 0 < (2*h*e-q)-z := by linarith
  have h2 : 0 < (2*h*e-q)+z := by linarith
  nlinarith [mul_pos h1 h2]

end Drift501

#print axioms Drift501.transport
#print axioms Drift501.recurrence
#print axioms Drift501.projection
#print axioms Drift501.noise
#print axioms Drift501.robust
