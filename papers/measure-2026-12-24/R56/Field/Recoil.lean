import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Algebraic part of the field recoil estimate. The coherent-state statistics,
radial integrals and covariance estimates are supplied separately in README.md.
-/
namespace Recoil

/-- Translating a centered vector by its mean. Here x and m are squared
lengths and y is the scalar product. -/
theorem translate (x m y : ℝ) :
    (x + 2*y + m)^2 =
      x^2 + 4*x*y + 2*x*m + 4*y^2 + 4*m*y + m^2 := by ring

/-- For independent centered summands, the mixed second-moment terms
combine to the trace and squared-covariance terms of the sum. -/
theorem merge (u v q r c d h : ℝ) :
    (q+u^2+2*c) + (r+v^2+2*d) + 2*u*v + 4*h =
      q+r+(u+v)^2+2*(c+d+2*h) := by ring

/-- m = mean length, w = contraction with third cumulant, s = covariance
trace, c = trace of squared covariance, d = covariance on the mean,
f = contracted fourth cumulant. -/
theorem fourth_bound (m w s c d f U V B D : ℝ)
    (hm : 0 ≤ m) (hs : 0 ≤ s) (hd : 0 ≤ D)
    (hb : m ≤ B) (hu : s ≤ U) (hv : f ≤ V) (hw : w ≤ m*D)
    (hc : 3*c ≤ U*s) (hq : 3*d ≤ U*m^2) :
    m^4 + 4*w + 2*m^2*s + 4*d + f + s^2 + 2*c ≤
    B^4 + 4*B*D + 10/3*B^2*U + V + 5/3*U^2 := by
  have hU := hs.trans hu
  have hw' : m*D ≤ B*D := by gcongr
  have hc' : U*s ≤ U*U := by gcongr
  have hq' : U*m^2 ≤ U*B^2 := by gcongr
  have h1 : m^4 ≤ B^4 := by gcongr
  have h2 : m^2*s ≤ B^2*U := by gcongr
  have h3 : s^2 ≤ U^2 := by gcongr
  linarith

theorem numeric_cap :
    (151000:ℝ)^4 + 4*151000*21400000000 +
      10/3*151000^2*4530000000000 + 578000000000000000 +
      5/3*4530000000000^2 < 5880000000000^2 := by norm_num

theorem recoil_cost (p mass : ℝ) (hp : p^2 < 5880000000000^2)
    (hm : 10^24 ≤ mass) :
    p / (2*mass) < 294 / 10^14 := by
  have h : p < 5880000000000 := by nlinarith
  apply (div_lt_iff₀ (show 0 < 2*mass by linarith)).mpr
  linarith

#print axioms translate
#print axioms merge
#print axioms fourth_bound
#print axioms numeric_cap
#print axioms recoil_cost
end Recoil
