import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.FieldSimp

namespace Rates420

theorem square (x y : ℝ) :
    x^2+y^2+(-(x+y))^2 = 2*(x^2+x*y+y^2) := by ring

theorem cube (x y : ℝ) :
    x^3+y^3+(-(x+y))^3 = -3*x*y*(x+y) := by ring

theorem moments (x y z : ℝ) :
    (z-x)*(z-y)*(z+(x+y)) =
    z^3-(x^2+y^2+(-(x+y))^2)*z/2-(x^3+y^3+(-(x+y))^3)/3 := by ring

theorem ratioLimit (x y : ℝ) :
    (x^2+y^2+(-(x+y))^2)^3-6*(x^3+y^3+(-(x+y))^3)^2 =
    2*(x-y)^2*(x+2*y)^2*(2*x+y)^2 := by ring

theorem strictPower (x y : ℝ) (hx : 0<x) (hy : 0<y)
    (n : ℕ) : x^(n+2)+y^(n+2)<(x+y)^(n+2) := by
  have py := pow_le_pow_left₀ hy.le (show y ≤ x+y by linarith) (n+1)
  have xy : x^(n+1)<(x+y)^(n+1) :=
    pow_lt_pow_left₀ (by linarith : x < x+y) hx.le (by omega)
  rw [pow_succ _ (n+1),pow_succ y (n+1),pow_succ (x+y) (n+1),mul_add]
  exact add_lt_add_of_lt_of_le (mul_lt_mul_of_pos_right xy hx)
    (mul_le_mul_of_nonneg_right py hy.le)

theorem binary (a b c : ℝ) (ha : a≠0) (hc : c≠0)
    (m m' r : ℝ) (eq : a*(b+c*m+r)=a*(b+c*m'+r)) : m=m' := by
  have h := mul_left_cancel₀ ha eq
  apply mul_left_cancel₀ hc
  linarith

theorem extraction (a b u : ℂ) (ha : a ≠ 0) (hu : u ≠ 0) :
    (b*u^3)^2/(a*u^2)^3=b^2/a^3 := by
  field_simp

end Rates420

#print axioms Rates420.square
#print axioms Rates420.cube
#print axioms Rates420.moments
#print axioms Rates420.ratioLimit
#print axioms Rates420.strictPower
#print axioms Rates420.binary
#print axioms Rates420.extraction
