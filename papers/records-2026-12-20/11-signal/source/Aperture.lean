import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Aperture

/-- Momentum Hessian trace in three dimensions. -/
theorem trace (E m x y z : ℝ) (h : 0 < E) (shell : E^2 = m^2+x^2+y^2+z^2) :
    3/E-(x^2+y^2+z^2)/E^3 = 2/E + m^2/E^3 := by
  field_simp
  nlinarith

/-- Combine three directional Robertson bounds without sqrt. -/
theorem combine (a b c x y z h k l : ℝ)
    (h1 : h≤2*a*x) (h2 : k≤2*b*y) (h3 : l≤2*c*z)
    (A : ℝ) (start : a^2+b^2+c^2≤A) (finish : x^2+y^2+z^2≤A) :
    h+k+l≤2*A := by
  nlinarith [sq_nonneg (a-x),sq_nonneg (b-y),sq_nonneg (c-z)]

theorem radius (E T A inv : ℝ) (he : 0<E) (ht : 0<T)
    (mom : 1 ≤ E*inv) (spread : 2*T*inv ≤ 2*A) : T ≤ E*A := by
  have hs : T*inv ≤ A := by linarith
  nlinarith [mul_le_mul_of_nonneg_left hs he.le,mul_le_mul_of_nonneg_left mom ht.le]

theorem tail (d mass E cutoff : ℝ)
    (hc : 0<cutoff) (val : cutoff*d^2=4*E)
    (est : mass*cutoff≤E) : mass≤(d/2)^2 := by
  apply le_of_mul_le_mul_right _ hc
  nlinarith

theorem disk (d x y : ℝ) (hx : 0≤x)
    (h : d/2 ≤ 4*x+4*x^2) (root : y^2=1+d/2) :
    (y-1)/2≤x := by nlinarith

#print axioms trace
#print axioms combine
#print axioms radius
#print axioms tail
#print axioms disk
end Aperture

