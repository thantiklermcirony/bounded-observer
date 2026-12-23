import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace DifferenceClock

theorem sameShift (x y z w : ℝ) : w*((x+z)-(y+z))=w*(x-y) := by ring

theorem sameRest (m n w : ℝ) :
    (m+w/2)+(n-w/2)=(m-w/2)+(n+w/2) := by ring

theorem split (m d r e f : ℝ)
    (he : e^2=(m+d)^2+r^2) (hf : f^2=(m-d)^2+r^2)
    (h : 0<e+f) : e-f=4*m*d/(e+f) := by
  apply (eq_div_iff h.ne').mpr
  linear_combination he-hf

theorem invisiblePhase (m n a b c : ℝ) (h : m≠n) (comm : m*c = n*c) :
    a+b+2*c=a+b := by
  have z : (m-n)*c=0 := by linear_combination comm
  rw [(mul_eq_zero.mp z).resolve_left (sub_ne_zero.mpr h)]
  ring

theorem visibility (a b value : ℝ) :
    (a^2+b^2-2*a*b*value)/4 =
    (a-b)^2/4+a*b*(1-value)/2 := by ring

theorem phaseLoss (t c : ℝ) (hc : -1≤c) (hc' : c≤1) (ht : t≤1) :
    |(1-t*c)/2-(1-c)/2| ≤ (1-t)/2 := by
  rw [abs_le]
  constructor <;> nlinarith

end DifferenceClock

#print axioms DifferenceClock.sameShift
#print axioms DifferenceClock.sameRest
#print axioms DifferenceClock.split
#print axioms DifferenceClock.invisiblePhase
#print axioms DifferenceClock.visibility
#print axioms DifferenceClock.phaseLoss
