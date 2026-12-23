import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace GridLimit

-- The incoming neighbour causes momentum impulses. Here a and b
-- denote r times those impulses, and g is the local angular derivative.
theorem splitLag (u free a b beta g : ℝ) :
    u+free - (u+beta*(free-a)+(1-beta)*(free-a+b^2*g))
      = a - (1-beta)*b^2*g := by ring

theorem initialHalf (s c : ℝ) :
    (1/2)*(s*c/2) - (1/2)*(1/2)^2*s*c = s*c/8 := by ring

theorem cancelForce (D s c y : ℝ) :
    D+s*c*y^2/2-(1/2)*(s*c*y^2) = D := by ring

-- First-order coefficient from the time ratio, the shifted split
-- and the derivative of S'/S^3 at the midpoint.
theorem radialCoefficient (D s c q v y k : ℝ) :
    -(D+s*c*y^2/2)/2 + (k+1/2)*s*c*y^2 -
      (1/2)*(v/2)*(-q*s^2-3*c^2)*y^2 =
    -D/2 + y^2*((1+4*k)*s*c + v*(q*s^2+3*c^2))/4 := by ring

theorem turnCoefficient (s c v y : ℝ) (hs : s ≠ 0) :
    -y/2 - (2*(v/2)*s*c*y)/s^2 = -(1/2+v*c/s)*y := by
  field_simp
  ring

theorem conservedTurn (s c v y w : ℝ) (hs : s ≠ 0) :
    w/2*s*y + w*v*c*y + w*s*(-(1/2+v*c/s)*y) = 0 := by
  field_simp
  ring

theorem scoreEvolution (s c q v y k D : ℝ) (hs : s ≠ 0) (hy : y ≠ 0) :
    (-D/2 + y^2*((1+4*k)*s*c + v*(q*s^2+3*c^2))/4)/y^2
       - 2*D*(-(1/2+v*c/s)*y)/y^3 =
    (1/2+2*v*c/s)*(D/y^2) + ((1+4*k)*s*c + v*(q*s^2+3*c^2))/4 := by
  field_simp
  ring

theorem coefficientMatch (x y t : ℝ) (hy : y ≠ 0) (h : x / y^2 = t) :
    x = t*y^2 := by
  exact (div_eq_iff (pow_ne_zero 2 hy)).mp h

theorem twoStations (a s u v w z : ℝ) (ha : a ≠ 0) (hs : s ≠ 0)
    (hu : u ≠ 0) (hv : v ≠ 0) (hw : w ≠ 0) (hz : z ≠ 0) :
    (a*s/(2*z*v))/(a*s/(2*w*u)) = (w/z)*(u/v) := by
  field_simp

theorem amplitudeDegeneracy (a b g : ℝ) (hb : b ≠ 0) :
    (a/b)*b*g = a*g := by
  field_simp

theorem recoverRatio (s c v dy y : ℝ) (hs : s ≠ 0) (hc : c ≠ 0)
    (hv : v ≠ 0) (hy : y ≠ 0) (ode : dy = -(1/2+v*c/s)*y) :
    -v/(1/2+dy/y) = s/c := by
  rw [ode]
  have e : (1:ℝ)/2 + -(1/2+v*c/s)*y/y = -v*c/s := by
    field_simp
    ring
  rw [e]
  field_simp

theorem hyperbolicTest (s c d : ℝ) (hs : s ≠ 0) (hc : c ≠ 0)
    (law : (c^2-s*d)/c^2 = 1-(s/c)^2) : d = s := by
  field_simp at law
  apply mul_left_cancel₀ hs
  linarith

end GridLimit

#print axioms GridLimit.splitLag
#print axioms GridLimit.initialHalf
#print axioms GridLimit.cancelForce
#print axioms GridLimit.radialCoefficient
#print axioms GridLimit.turnCoefficient
#print axioms GridLimit.conservedTurn
#print axioms GridLimit.scoreEvolution
#print axioms GridLimit.coefficientMatch
#print axioms GridLimit.twoStations
#print axioms GridLimit.amplitudeDegeneracy
#print axioms GridLimit.recoverRatio
#print axioms GridLimit.hyperbolicTest
