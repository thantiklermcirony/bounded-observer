import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace InsideMeeting

theorem properSpeed (a p E m : ℝ) (ha : 0<a) (he : 0<E)
    (shell : E^2 = m^2+p^2/a^2) :
    1-a^2*(p/(a^2*E))^2=(m/E)^2 := by
  field_simp at shell ⊢
  linear_combination 1 * shell

theorem driftPower (a p E H dE : ℝ) (ha : 0<a) (he : 0<E)
    (shell : 2*E*dE = -2*H*p^2/a^2) :
    dE = -H*p^2/(a^2*E) := by
  field_simp at shell ⊢
  linear_combination shell

theorem continuity (n Θ H E F v w : ℝ) :
    (-Θ*n)*(E+F)+n*((-H*v)+(-H*w)) =
    -Θ*(n*(E+F))-H*(n*(v+w)) := by ring

theorem tiltMetric (a v k : ℝ) (h : 0 < 1+k*v) :
    ((1-k*(v/(1+k*v)))^2 - a^2*(v/(1+k*v))^2)*(1+k*v)^2 =
    1-a^2*v^2 := by
  field_simp
  ring

theorem restRelative (u v : ℝ) (h : 0<1+u*v) :
    1-((u+v)/(1+u*v))^2 =
    (1-u^2)*(1-v^2)/(1+u*v)^2 := by
  field_simp
  ring

theorem ratioFloor (q a : ℝ) (h : 0 ≤ q) (hr : q^2*(1+4*a^2) = 4*(1+a^2))
    (ha : a^2 ≤ (101/100:ℝ)^2) : 126/100 < q := by
  by_contra! hn
  have hb : q^2 ≤ (126/100:ℝ)^2 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_right hb (show 0 ≤ 1+4*a^2 by nlinarith)]

end InsideMeeting

#print axioms InsideMeeting.properSpeed
#print axioms InsideMeeting.driftPower
#print axioms InsideMeeting.continuity
#print axioms InsideMeeting.tiltMetric
#print axioms InsideMeeting.restRelative
#print axioms InsideMeeting.ratioFloor
