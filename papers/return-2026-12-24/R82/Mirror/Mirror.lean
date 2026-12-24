import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Mirror
noncomputable section

def d (x y z : ℝ) := (1+x^2)*(1+y^2)*(1+z^2)

def twoOrders (x y z : ℝ) :=
   (x*y*z-x-y+2*z)^2 + (x*y*z+2*x+2*y-z)^2 + 2*(x*y-2*x*z+y*z-1)^2

def rate (x y z : ℝ) :=
  (twoOrders x y z + twoOrders y x z)/(16*d x y z)

def base (x y z : ℝ) := 1/4 + 3*z^2*(|x|-|y|)^2/(8*d x y z)

theorem sum_squares (x y z : ℝ) :
    rate x y z = 1/4 + 3*((z-x-y)^2 + z^2*(x-y)^2)/(8*d x y z) := by
  unfold rate twoOrders d
  field_simp
  ring

theorem signed_defect (x y z : ℝ) :
    rate x y z - base x y z =
      3*((z-x-y)^2+2*z^2*(|x*y|-x*y))/(8*d x y z) := by
  rw [sum_squares,abs_mul]
  unfold base d
  field_simp
  ring_nf
  rw [sq_abs,sq_abs]
  ring

theorem every_packet (x y z : ℝ) :
    3*(z-x-y)^2 / d x y z ≤ 8*(rate x y z - base x y z) := by
  rw [signed_defect]
  have h := sub_nonneg.mpr (le_abs_self (x*y))
  have hs : 0 ≤ 2*z^2*(|x*y|-x*y) := by positivity
  unfold d
  field_simp
  linarith

theorem saturated {x y z : ℝ} (hz : z ≠ 0) :
    rate x y z = base x y z ↔ z = x+y ∧ 0 ≤ x*y := by
  rw [← sub_eq_zero, signed_defect]
  have hd : 0 < d x y z := by unfold d; positivity
  constructor
  · intro eq
    have a := (div_eq_zero_iff.mp eq).resolve_right (by positivity)
    have b := sub_nonneg.mpr (le_abs_self (x*y))
    have c : 0 ≤ 2*z^2*(|x*y|-x*y) := by positivity
    have sq := sq_nonneg (z-x-y)
    have e : z-x-y=0 := sq_eq_zero_iff.mp (by linarith)
    have p : 2*z^2*(|x*y|-x*y) = 0 := by linarith
    have q := (mul_eq_zero.mp p).resolve_left (by positivity)
    exact ⟨by linarith,abs_eq_self.mp (sub_eq_zero.mp q)⟩
  · rintro ⟨rfl,h⟩
    rw [abs_of_nonneg h]
    ring

theorem passive {x y z g : ℝ} (hg : 0 < g) :
    3*(z-x-y)^2 / d x y z * g ≤
    8*((1/4+g*(rate x y z-1/4))-(1/4+g*(base x y z-1/4))) := by
  linarith only [mul_le_mul_of_nonneg_right (every_packet x y z) hg.le]

theorem silent {x y z : ℝ} (e : rate x y z = base x y z) :
    z = x+y := by
  have h := every_packet x y z
  rw [e,sub_self,mul_zero] at h
  have hd : 0 < d x y z := by unfold d; positivity
  have t := (div_le_iff₀ hd).mp h
  have : z-x-y = 0 := sq_eq_zero_iff.mp (by nlinarith [sq_nonneg (z-x-y)])
  linarith

end
end Mirror

#print axioms Mirror.sum_squares
#print axioms Mirror.signed_defect
#print axioms Mirror.every_packet
#print axioms Mirror.saturated
#print axioms Mirror.passive
#print axioms Mirror.silent
