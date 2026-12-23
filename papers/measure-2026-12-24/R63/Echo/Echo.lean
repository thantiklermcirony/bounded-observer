import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace ShearEcho
/-- Constant and position terms in the translated Schrödinger equation.
The terms with the spatial derivative cancel directly. -/
theorem translated (m a x d v b S j z : ℝ) (h : m*(b+a*d) = -j*z) :
    -m*b*x-(m/2*(a*d^2-v^2)+m*S*d)+m*a*(x-d)^2/2-m*S*(x-d)
     = m*v^2/2+m*a*x^2/2-m*S*x+j*z*x := by
  rw [show j*z = -m*(b+a*d) by linarith]
  ring

theorem return_path (m a p q j : ℝ) (hm : m ≠ 0) :
    m*((-j/m)*q+a*((-j/m)*p)) = -j*(q+a*p) := by field_simp; ring

theorem boundary (a p v b : ℝ) :
    a*p^2-v^2=p*(b+a*p)-(v*v+p*b) := by ring

theorem cancel (b₀ b₁ : ℝ) (hb : b₀ ≠ 0) :
    b₁-(b₁/b₀)*b₀=0 := by field_simp; ring

theorem response (x y m n k b e c : ℝ) (h : n-c*m=0) :
    -e^4*(k*y+b*n)-c*(-e^4*(k*x+b*m))= -e^4*k*(y-c*x) := by
  rw [show n=c*m by linarith]
  ring

theorem gain (R w e k pi : ℝ) (h : w*e^4*R=2*pi/3) :
    w*(-e^4*k*R)+2*pi*k/3=0 := by
  calc
    _ = -k*(w*e^4*R)+2*pi*k/3 := by ring
    _ = 0 := by rw [h]; ring

theorem same_shape (k b j z y : ℝ) (h : y=b*z) :
    k*y+j*z=(k*b+j)*z := by rw [h]; ring

end ShearEcho
#print axioms ShearEcho.translated
#print axioms ShearEcho.return_path
#print axioms ShearEcho.boundary
#print axioms ShearEcho.cancel
#print axioms ShearEcho.response
#print axioms ShearEcho.gain
#print axioms ShearEcho.same_shape
