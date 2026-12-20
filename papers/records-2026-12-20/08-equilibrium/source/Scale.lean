import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
namespace ThermalScale

theorem two_radii (p r m q : ℝ) (hp : 0 < p)
    (x : p^2+2*m*p=q) (y : r^2+2*m*r=4*q) :
    r ≠ 4*p := by
  intro e
  rw [e] at y
  nlinarith [sq_pos_of_pos hp]

theorem rest_unique (p r m n q s : ℝ) (hp : 0 < p)
    (x : p^2+2*m*p=q) (y : r^2+2*m*r=4*q)
    (z : p^2+2*n*p=s) (w : r^2+2*n*r=4*s) : m=n := by
  have ne := two_radii p r m q hp x y
  have h : (m-n)*(r-4*p)=0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right (sub_ne_zero.mpr ne))

theorem correction (d m z : ℝ) (hz : z ≠ 0) :
    (z+d*(z-m)^2/z+2*d*m)*(1+d*(1-m^2/z^2))/z =
    (1+d)^2 - d^2*(m/z)^4 := by
  field_simp
  ring

theorem quadratic_form (x b q y : ℝ) (hb : b ≠ 0)
    (h : b^2*((1-q)*y+x^2)=x^2) :
    x^2*(1/b^2-1)=(1-q)*y := by
  field_simp
  linarith

theorem undo (q z : ℝ) (hq : q < 1) :
    (z/(1-q))/(1+q/(1-q))=z := by
  have h : 1-q ≠ 0 := by linarith
  have e : 1+q/(1-q)=1/(1-q) := by field_simp; ring
  rw [e]
  field_simp

#print axioms two_radii
#print axioms rest_unique
#print axioms correction
#print axioms quadratic_form
#print axioms undo
end ThermalScale
