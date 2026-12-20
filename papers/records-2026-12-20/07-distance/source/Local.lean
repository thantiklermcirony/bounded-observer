import Mathlib

/-! Finite identities only. A, B, C are diagonal Hessian entries and
D,E,F the entries 12,13,23 of one symmetric Hessian. The contribution
of each hidden label is multiplied by its positive weight in the paper. -/
namespace LocalTest

theorem nine (a b d : ℝ) :
    4*(a^2/8+b^2/8-(a-b)^2/8)-2*((2*d)^2/8) = a*b-d^2 := by ring

theorem eight (a b c d e f : ℝ) :
    8*(a^2/8+b^2/8+c^2/8)-6*((a-b)^2/8)-
    4*((((a+b)/2+d)-c)^2/8+(((a+b)/2-d)-c)^2/8)-
    2*((2*e)^2/8+(2*f)^2/8) =
    a*b-d^2+(a*c-e^2)+(b*c-f^2) := by ring

theorem concentric (a s : ℝ) :
    (a-s^2*a)^2/8 = (1-s^2)^2*(a^2/8) := by ring

theorem reunion (t u a b l : ℝ)
    (ht : t^2 = a^2 + l) (hu : u^2 = b^2 + l) :
    ((t+u)^2-(a+b)^2)*((t+u)^2-(a-b)^2) = 4*(t+u)^2*l := by
  calc
    _ = ((t+u)^2-a^2-b^2)^2-4*a^2*b^2 := by ring
    _ = _ := by
      rw [show a^2 = t^2-l by linarith, show b^2 = u^2-l by linarith]
      ring

#print axioms nine
#print axioms eight
#print axioms concentric
#print axioms reunion
end LocalTest
