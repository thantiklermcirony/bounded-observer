import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A common nonnegative cross term for three planar unit phasors.
The dimensional and broadcasting assumptions are explicit. -/

namespace Phase335

theorem gram (a b c d e f : ℝ) :
    (a^2+b^2)*(c^2+d^2)*(e^2+f^2) +
      2*(a*c+b*d)*(c*e+d*f)*(e*a+f*b)
    - (a^2+b^2)*(c*e+d*f)^2 - (c^2+d^2)*(e*a+f*b)^2
    - (e^2+f^2)*(a*c+b*d)^2 = 0 := by ring

theorem alternatives {a b c d e f I : ℝ}
    (hu : a^2+b^2=1) (hv : c^2+d^2=1) (hw : e^2+f^2=1)
    (uv : a*c+b*d=I) (vw : c*e+d*f=I) (wu : e*a+f*b=I) :
    I=1 ∨ I= -1/2 := by
  have h := gram a b c d e f
  rw [hu,hv,hw,uv,vw,wu] at h
  have hz : (1-I)^2*(1+2*I) = 0 := by linarith
  rcases mul_eq_zero.mp hz with h1|h1
  · left
    have hh := eq_zero_of_pow_eq_zero h1
    linarith
  · right
    linarith

theorem broadcast {a b c d e f I : ℝ}
    (hu : a^2+b^2=1) (hv : c^2+d^2=1) (hw : e^2+f^2=1)
    (uv : a*c+b*d=I) (vw : c*e+d*f=I) (wu : e*a+f*b=I)
    (hi : 0 ≤ I) : I=1 := by
  rcases alternatives hu hv hw uv vw wu with h|h
  · exact h
  · linarith

theorem same {a b c d : ℝ}
    (hu : a^2+b^2=1) (hv : c^2+d^2=1) (uv : a*c+b*d=1) :
    a=c ∧ b=d := by
  constructor
  · nlinarith [sq_nonneg (b-d)]
  · nlinarith [sq_nonneg (a-c)]

#print axioms gram
#print axioms alternatives
#print axioms broadcast
#print axioms same

end Phase335
