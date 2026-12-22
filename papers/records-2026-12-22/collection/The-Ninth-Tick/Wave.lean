import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/- Polynomial steps in Wave.md. Squared norms are separate real variables. -/
namespace Wave
noncomputable section

theorem pauli_identity (x y z a b c : ℝ) :
    (x*b*c)*(-a*y*z) + (a*y*c)*(x*b*z) + (a*b*z)*(-x*y*c)
    = -(a*b*c)*(x*y*z) := by ring

theorem four_probabilities (x y z a b c : ℝ) :
    (a*b*c)^2+(x*y*z)^2+
    ((x*b*c)^2+(a*y*c)^2+(a*b*z)^2)+
    ((-a*y*z)^2+(x*b*z)^2+(-x*y*c)^2) =
    (a^2+x^2)*(b^2+y^2)*(c^2+z^2) := by ring

theorem node_square {A B P Q c s : ℝ} (norm : A^2+B^2+P+Q=1)
    (circle : c^2+s^2=1) :
    (A^2+Q)*((1-c*A)^2-B^2-s^2*Q) =
    (A-c*(A^2+Q))^2+(P*Q-(A*B)^2) := by
  linear_combination -Q*norm - (A^2+Q)*Q*circle

theorem node_zero {A C c w : ℝ} (hw : 0 ≤ w)
    (h : (A-c*C)^2+w=0) : A=c*C ∧ w=0 := by
  have h1 : (A-c*C)^2=0 := by linarith [sq_nonneg (A-c*C)]
  exact ⟨sub_eq_zero.mp (sq_eq_zero_iff.mp h1), by linarith⟩

theorem velocity_bound {x y z b : ℝ}
    (hx : (1+b)*x+y+z ≤ 1+b) (hy : x+(1+b)*y+z ≤ 1+b)
    (hz : x+y+(1+b)*z ≤ 1+b) :
    (3+b)*(x+y+z) ≤ 3*(1+b) := by
  linarith only [hx,hy,hz]

theorem velocity_uniform {v b : ℝ} (h : (3+b)*v ≤ 3*(1+b))
    (lo : 0 ≤ b) (hi : b ≤ 1) : 2*v ≤ 3 := by
  by_contra! hbad
  linarith only [mul_pos (show 0 < 3+b by linarith) (sub_pos.mpr hbad), h, hi]

theorem corner_factor {c s : ℝ} (h : c^2+s^2=1) :
    (c+s)^2 ≤ 2 ∧ (c-s)^2 ≤ 2 := by
  constructor <;> linarith only [sq_nonneg (c-s),sq_nonneg (c+s),h]

theorem trace_variance (a b : ℝ) :
    (1+((2*a^2-1)+(2*b^2-1))/2)/2-((a+b)/2)^2=((a-b)/2)^2 := by
  ring

theorem clock_deficit (c d : ℝ) :
    (1-c^2*d^2) - c^2*(1-d^2) - (1-c^2)*d^2 =
      (1-c^2)*(1-d^2) := by ring

end
end Wave
