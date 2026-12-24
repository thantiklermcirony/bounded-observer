import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/- Algebra after weak integration. The field equations and calibration of
   the amplitudes are physical inputs, as are the regularity hypotheses. -/
namespace Shear

theorem matter (p g z B F xi : ℝ)
    (heq : p + F*xi*g = F*z) (hd : B = z - xi*g) : p = F*B := by
  rw [hd]
  linear_combination heq

theorem common (b c u v iso k J Q : ℝ)
    (h : b = k*(u + J*Q + iso)) (g : c = k*(v + iso)) :
    b-c = k*(u-v+J*Q) := by
  rw [h,g]
  ring

theorem two (a b x y k J : ℝ)
    (h : x=k*(a+J)) (g : y=k*(b+J)) :
    x-y=k*(a-b) ∧ a*y-b*x=k*J*(a-b) := by
  rw [h,g]
  constructor <;> ring

theorem identify (a b x y k J l I : ℝ) (hr : a ≠ b) (hp : k ≠ 0)
    (h : x=k*(a+J)) (g : y=k*(b+J))
    (f : x=l*(a+I)) (d : y=l*(b+I)) : k=l ∧ J=I := by
  have e : k=l := mul_right_cancel₀ (sub_ne_zero.mpr hr)
    ((two a b x y k J h g).1.symm.trans (two a b x y l I f d).1)
  subst l
  exact ⟨rfl, add_left_cancel (mul_left_cancel₀ hp (h.symm.trans f))⟩

theorem withheld (a b c x y z k J : ℝ)
    (h : x=k*(a+J)) (g : y=k*(b+J)) (u : z=k*(c+J)) :
    (a-b)*(z-x)=(c-a)*(x-y) := by
  rw [h,g,u]
  ring

theorem missed (a b x y k J : ℝ)
    (h : x=k*(a+J)) (g : y=k*(b+J)) (hr : a ≠ b)
    (hk : k ≠ 0) (hj : J ≠ 0) : a*y ≠ b*x := by
  apply sub_ne_zero.mp
  rw [(two a b x y k J h g).2]
  exact mul_ne_zero (mul_ne_zero hk hj) (sub_ne_zero.mpr hr)

#print axioms matter
#print axioms common
#print axioms two
#print axioms identify
#print axioms withheld
#print axioms missed
end Shear
