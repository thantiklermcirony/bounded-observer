import Mathlib.Algebra.Ring.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Plane

theorem commonScale {x y c det : ℝ} (pos : 0 < det)
    (h : x*det=c) (k : y*det=c) : x=y :=
  mul_right_cancel₀ pos.ne' (h.trans k.symm)

theorem lossOfSquare : ((1:ℝ)/9)^2 < 1/9 := by norm_num

section Brackets
variable {R : Type*} [Ring R]
def bracket (x y : R) := x*y-y*x

theorem jacobi (x y z : R) :
    bracket (bracket x y) z + bracket (bracket y z) x + bracket (bracket z x) y = 0 := by
  unfold bracket
  noncomm_ring

theorem clifford (x y g h : R)
    (sq : x*x=g) (sym : x*y+y*x=h+h)
    (gy : y*g=g*y) :
    bracket x (bracket x y) = 4*(g*y-h*x) := by
  have l : x*y*x=(h+h)*x-g*y := by
    rw [← sym, add_mul, mul_assoc y x x, sq, gy]
    noncomm_ring
  have r : x*y*x=(h+h)*x-g*y := l
  have eq : bracket x (bracket x y) = x*x*y-2*(x*y*x)+y*(x*x) := by
    unfold bracket
    noncomm_ring
  rw [eq,sq,gy,r]
  noncomm_ring

theorem addCommute (x y u v : R) (xv : x*v=v*x) (uy : u*y=y*u) :
    bracket (x+u) (y+v) = bracket x y + bracket u v := by
  unfold bracket
  rw [add_mul, add_mul, mul_add, mul_add, mul_add, mul_add, xv, uy]
  noncomm_ring

theorem addDouble (x y u v : R)
    (xu : x*u=u*x) (xv : x*v=v*x) (uy : u*y=y*u) :
    bracket (x+u) (bracket (x+u) (y+v)) =
      bracket x (bracket x y) + bracket u (bracket u v) := by
  rw [addCommute x y u v xv uy]
  apply addCommute
  · unfold bracket
    simp only [mul_sub,sub_mul,← mul_assoc]
    rw [xu,xv,mul_assoc u x v,mul_assoc v x u,xv,xu]
    noncomm_ring
  · unfold bracket
    simp only [mul_sub,sub_mul,← mul_assoc]
    rw [← xu,uy,mul_assoc x u y,mul_assoc y u x,uy,← xu]
    noncomm_ring

end Brackets

theorem angular (a b : ℝ) (n m : ℕ) :
    (a^(m+n), b^(m+n))=(a^m*a^n,b^m*b^n) := by simp only [pow_add]

theorem ladder (n j : ℝ) :
    j*(n-j+1)+(n-2*j)=(j+1)*(n-(j+1)+1) := by ring

end Plane
#print axioms Plane.commonScale
#print axioms Plane.lossOfSquare
#print axioms Plane.jacobi
#print axioms Plane.clifford
#print axioms Plane.addCommute
#print axioms Plane.addDouble
#print axioms Plane.angular
#print axioms Plane.ladder
