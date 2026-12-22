import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Exposure
-- x and y are active-sector squared norms in the common and residual modes.
theorem early {x y e p : ℝ} (hy : 0 ≤ y) (total : x+y ≤ e)
    (cap : y ≤ p) (first : 2*p ≤ e) : x*y ≤ p*(e-p) := by
  nlinarith [mul_nonneg hy (sub_nonneg.mpr total),
    mul_nonneg (sub_nonneg.mpr cap) (show 0 ≤ e-p-y by linarith)]

theorem middle {x y e : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) (total : x+y ≤ e) :
    4*x*y ≤ e^2 := by
  nlinarith [sq_nonneg (x-y),mul_nonneg (sub_nonneg.mpr total)
    (show 0 ≤ e+(x+y) by linarith)]

theorem late {x y e p : ℝ} (hx : 0 ≤ x) (total : x+y ≤ e)
    (cap : x ≤ 1-p) (last : 2*(1-p) ≤ e) : x*y ≤ (1-p)*(e-1+p) := by
  have m := early hx (by linarith : y+x ≤ e) cap last
  linarith

theorem cap {x y e p v : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) (total : x+y ≤ e)
    (cx : x ≤ 1-p) (cy : y ≤ p) (flux : v^2 ≤ 4*x*y) :
    v^2 ≤ if 2*p ≤ e then 4*p*(e-p)
    else if 2*(1-p) ≤ e then 4*(1-p)*(e-1+p) else e^2 := by
  split
  · rename_i h
    linarith [early hy total cy h]
  · split
    · rename_i h
      linarith [late hx total cx h]
    · exact flux.trans (middle hx hy total)

theorem pulse {c s u v : ℝ} (h : c^2+s^2=1) :
    (u*c-v*s)^2+(v*c+u*s)^2=u^2+v^2 ∧
    (v*c+u*s)^2-v^2=(u^2-v^2)*s^2+2*u*v*s*c := by
  constructor
  · calc
      _ = (u^2+v^2)*(c^2+s^2) := by ring
      _ = _ := by rw [h,mul_one]
  · linarith [congrArg (fun k => v^2*k) h]

theorem equalParts {c s u : ℝ} (h : c^2+s^2=1) :
    (u*c+u*s)^2-u^2=2*u^2*s*c := by
  linarith [(pulse (u:=u) (v:=u) h).2]

theorem oneShot {q s p target : ℝ} (h : p=q*s^2) (hs : s^2 ≤ 1)
    (hq : 0 ≤ q) (g : target ≤ p) : target ≤ q := by
  nlinarith

end Exposure

#print axioms Exposure.early
#print axioms Exposure.middle
#print axioms Exposure.late
#print axioms Exposure.cap
#print axioms Exposure.pulse
#print axioms Exposure.equalParts
#print axioms Exposure.oneShot
