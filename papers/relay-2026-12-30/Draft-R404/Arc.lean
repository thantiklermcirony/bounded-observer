import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/-! Real scalar part of Arc.md. Costs multiplied by m^2 in identities. -/
namespace Arc404

theorem split (m c : ℝ) :
    m^2-(m-1+c)^2 = m*(1-c^2)+(m-1)*(1-c)^2 := by ring

theorem smallJump (m b k t s u v : ℝ) (hm : 3 ≤ m)
    (hb : 0 ≤ b) (hk : 0 ≤ k) (ht : t ≤ s)
    (hu : v ≤ u) (hv : 1 ≤ (m+1)*v)
    (tu : u^2=1-t^2) (sv : v^2=1-s^2) :
    -(m*(k+b*s))^2 + b^2*(m^2-(m-1+v)^2) ≤
    -(m*(k+b*t))^2 + b^2*(m^2-(m-1+u)^2) := by
  have u1 : 2 ≤ (m+1)*(u+v) := by
    nlinarith [mul_nonneg (show 0 ≤ m+1 by linarith) (sub_nonneg.mpr hu)]
  have h1 : 0 ≤ 2*m^2*k*b*(s-t) := by
    have : 0 ≤ s-t := sub_nonneg.mpr ht
    positivity
  have h2 : 0 ≤ b^2*(m-1)*(u-v)*((m+1)*(u+v)-2) := by
    have : 0 ≤ m-1 := by linarith
    have : 0 ≤ u-v := sub_nonneg.mpr hu
    have : 0 ≤ (m+1)*(u+v)-2 := sub_nonneg.mpr u1
    positivity
  have h3 := congrArg (fun z : ℝ => m^2*b^2*z) tu
  have h4 := congrArg (fun z : ℝ => m^2*b^2*z) sv
  linarith only [h1,h2,h3,h4]

theorem capCost (a h : ℝ) (ha : 15/16 ≤ a) (hh : 15/16 ≤ h) :
    (15/16:ℝ)^2 ≤ a*h := by nlinarith

theorem detour (c : ℝ) (h : 0 ≤ c) (hs : c^2=1/2) :
    1/2+1/4+1/2*(1-((2+c)/3)^2) < (15/16:ℝ)^2 := by
  have cc : 7/10 ≤ c := by nlinarith
  nlinarith

theorem twoPulse (m z : ℝ) :
    m^2*z^2 + m^2*(1-z^2)^2 + z^2*(m^2-(m-1+z)^2) =
    m^2*(1+z^4)-z^2*(m-1+z)^2 := by ring

theorem qubitMinimum (x z : ℝ) (hz : 0 ≤ z)
    (rs : 8*x^2-3*x-2=0) (hx : 0 ≤ x) :
    9*(1+x^4)-x^2*(2+x)^2 ≤ 9*(1+z^4)-z^2*(2+z)^2 := by
  have h : 2/3 ≤ x := by nlinarith
  have t : 0 ≤ 8*z^2+(16*x-4)*z+24*x^2-8*x-4 := by
    nlinarith [mul_nonneg (show 0 ≤ 16*x-4 by linarith) hz]
  have e := congrArg (fun a : ℝ => 4*x*(z-x)*a) rs
  linarith only [mul_nonneg (sq_nonneg (z-x)) t,e]

end Arc404

#print axioms Arc404.split
#print axioms Arc404.smallJump
#print axioms Arc404.capCost
#print axioms Arc404.detour
#print axioms Arc404.twoPulse
#print axioms Arc404.qubitMinimum
