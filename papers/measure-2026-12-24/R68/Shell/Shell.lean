import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace EnergySector

variable {V : Type*}

theorem timeBlind (read evolve : V → V) (p : V → ℝ) (x : V)
    (stable : ∀ v, p (evolve v) = p v)
    (commute : ∀ v, read (evolve v) = evolve (read v)) :
    p (read (evolve x)) = p (read x) := by
  rw [commute x, stable]

theorem commonRisk (a b c : ℝ) (norm : a+b+c≤1) :
    2/3 ≤ 1-a ∨ 2/3 ≤ 1-b ∨ 2/3 ≤ 1-c := by
  by_contra! h
  linarith

theorem discrepancy (s u h a b c : ℝ) (hn : 0 ≤ u) (hs : 3*u^2=1)
    (ha : 0≤a) (hb : 0≤b) (hc : 0≤c)
    (norm : a^2+b^2+c^2≤1)
    (pa : s≤a+h) (pb : s≤b+h) (pc : s≤c+h) : s-u ≤ h := by
  by_contra! hbad
  have ax : u<a := by linarith
  have bx : u<b := by linarith
  have cx : u<c := by linarith
  have qa : u^2<a^2 := by nlinarith
  have qb : u^2<b^2 := by nlinarith
  have qc : u^2<c^2 := by nlinarith
  linarith

theorem shift (e f b : ℝ) : f+(b+e-f)=e+b := by ring

theorem dilationLoss (n correct bad out : ℝ) (h : correct+bad+out=n) :
    n-correct=bad+out := by linarith

theorem totalLoss (q r d p : ℝ) (launch : q ≤ d^2)
    (read : r ≤ p^2) : q+r ≤ p^2+d^2 := by linarith

end EnergySector

#print axioms EnergySector.timeBlind
#print axioms EnergySector.commonRisk
#print axioms EnergySector.discrepancy
#print axioms EnergySector.shift
#print axioms EnergySector.dilationLoss
#print axioms EnergySector.totalLoss
