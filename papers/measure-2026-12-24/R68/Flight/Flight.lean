import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace LiftedTrip

theorem stationary (q P t c a : ℝ) :
    c+1*(q-P)+a*t-q = c-P+a*t := by ring

theorem splitPhase (x q y u v e f : ℝ)
    (hx : x=q+5*(u-v)+e) (hy : y=q-5*(u-v)+f) :
    x-y=10*(u-v)+(e-f) := by rw [hx,hy]; ring

theorem differenceEnergy (q d m a h g : ℝ) (h0 : 0<h+g)
    (hp : h^2=(m+5)^2+q^2/a^2)
    (hm : g^2=(m-5)^2+(q+d)^2/a^2) :
    h-g=(20*m-d*(2*q+d)/a^2)/(h+g) := by
  apply (eq_div_iff h0.ne').mpr
  linear_combination hp-hm

theorem projection (p q r : ℝ) (hp : |p-q|≤r) :
    |(1-p)/2-(1-q)/2|≤r/2 := by
  rw [abs_le] at hp ⊢
  constructor <;> linarith

theorem contrast (inner dist : ℝ) (h : dist^2=2-2*inner) :
    1-inner=dist^2/2 := by linarith

theorem overlapBudget (x y r d c : ℝ) (ha : |x-y|≤2*r)
    (hb : |y-c|≤d^2/2) : |x-c|≤d^2/2+2*r := by
  rw [abs_le] at ha hb ⊢
  constructor <;> linarith

end LiftedTrip

#print axioms LiftedTrip.stationary
#print axioms LiftedTrip.splitPhase
#print axioms LiftedTrip.differenceEnergy
#print axioms LiftedTrip.projection
#print axioms LiftedTrip.contrast
#print axioms LiftedTrip.overlapBudget
