import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R64. Scalar parts of the volume comparison in README.md. The dynamics,
calculus, positivity of the kernel and the interval bounds are separate.
-/
namespace Transfer

/-- Remove the pulse using the time derivative D of q · v. -/
theorem virial (v2 q2 A c u x F grad D : ℝ)
    (hD : D = v2 - A*q2 - c*u/2 - x*grad/4) :
    v2 + A*q2 + c*u + x*F/2 =
    3*v2 - A*q2 + x*(F-grad)/2 - 2*D := by
  rw [hD]
  ring

/-- Convert the square-root factor h to a linear term and a square loss. -/
theorem volume (f h ψ J : ℝ) (hh : h^2 = 1+2*ψ*J) :
    f*(h-1) = (f*ψ)*J - f*(h-1)^2/2 := by
  linarith only [congrArg (fun z => f*z) hh]

/-- The loss estimate at the end of the weighted integration by parts. -/
theorem integrand {P V Q b val : ℝ}
    (hp : 24/100 ≤ P) (hu : P ≤ 8/15)
    (hv : 0 ≤ V) (hq : 0 ≤ Q) (hb : b ≤ 325/1000)
    (h : P*(2*V-(9+b)*Q) - 25/1000*(V+Q) ≤ val) :
    45/100*V - 5*Q ≤ val := by
  have hP : 0 ≤ P := by linarith
  have h1 := mul_le_mul_of_nonneg_right hp hv
  have h2 := mul_le_mul_of_nonneg_right hu hq
  have h3 := mul_le_mul_of_nonneg_right hb (mul_nonneg hP hq)
  linarith only [h,h1,h2,h3,hv,hq]

/-- Cost at either a displacement or momentum return on the driven axis. -/
theorem clock {Q E d : ℝ} (he : 0 < E) (hq : Q ≤ 8/100*E)
    (hd : 45/100*E - 5*Q - Q/100 ≤ d) :
    49/1000*E < d := by linarith

/-- Stronger bound when both displacements vanish. -/
theorem closedClock {Q E d : ℝ} (hq : Q < 4/100*E)
    (hd : 45/100*E - 5*Q ≤ d) :
    E/4 < d := by linarith

/-- Complete the square in the weighted quadratic action. -/
theorem chirpSquare (v z a b : ℝ) :
    2*v^2-(a+b^2)*z^2 ≤ 3*v^2+2*b*z*v-a*z^2 := by
  linarith only [sq_nonneg (v+b*z)]

/-- Consequence of integrating that estimate against rho. -/
theorem chirp {E Q C : ℝ} (he : 0 < E) (hq : Q ≤ E/25)
    (hc : 2*E-(4/3*(2+1/5)+6)*Q ≤ C) :
    8/5*E < C := by linarith

#print axioms virial
#print axioms volume
#print axioms integrand
#print axioms clock
#print axioms closedClock
#print axioms chirpSquare
#print axioms chirp
end Transfer
