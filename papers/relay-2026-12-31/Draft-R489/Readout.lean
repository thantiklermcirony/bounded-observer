import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Readout489

theorem support (x a t r : ℝ) (feas : (x-a)^2+a*r ≤ t^2) :
    2*t*(x-(a+t)) ≤ -a*r := by
  nlinarith [sq_nonneg (x-a-t)]

theorem coefficient (w x b : ℝ) (hw : w ≤ 1/2) (hx : 0 ≤ x) (low : 4*x ≤ w)
    (hb : 0 ≤ b) (up : b ≤ x) :
    0 ≤ w-2*x+(w-4*x)*b ∧ w-2*x+(w-4*x)*b ≤ w := by
  constructor
  · nlinarith [mul_nonneg (sub_nonneg.mpr low) hb]
  · nlinarith [mul_le_mul_of_nonneg_right hw hb,mul_nonneg hx hb]

theorem optimum (x y w b r z R t : ℝ) (low : 4*x ≤ w)
    (cp : 0 ≤ w-2*x+(w-4*x)*b) (cu : w-2*x+(w-4*x)*b ≤ R)
    (pos : 0 < R) (rad : R^2=w^2+4*x^2)
    (active : w=4*x ∨ y-x ≤ -b*r)
    (tan : w*(w-(y-x)+r)+(-2*x)*(-2*y+r) ≤ R*z)
    (ar : r ≤ t) (al : -r ≤ t) :
    R ≤ z+t := by
  have h : 0 ≤ (w-4*x)*(x-y-b*r) := by
    rcases active with he|he
    · rw [he,sub_self,zero_mul]
    · exact mul_nonneg (by linarith) (by linarith)
  let c := w-2*x+(w-4*x)*b
  have ct : 0 ≤ c*r+R*t := by
    calc
      _ = c*(r+t)+(R-c)*t := by ring
      _ ≥ 0 := add_nonneg (mul_nonneg cp (by linarith))
        (mul_nonneg (sub_nonneg.mpr cu) (by linarith))
  dsimp [c] at ct
  apply le_of_mul_le_mul_left _ pos
  nlinarith

theorem crossover (d : ℝ) :
    (d/10)^2 ≤ ((1-d)/2)*(1/2+2*(d/10)) ↔ 11*d^2+15*d ≤ 25 := by
  constructor <;> intro h <;> linarith

end Readout489

#print axioms Readout489.support
#print axioms Readout489.coefficient
#print axioms Readout489.optimum
#print axioms Readout489.crossover
