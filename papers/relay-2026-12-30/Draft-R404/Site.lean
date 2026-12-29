import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/-! Scalar steps in Site.md. Inputs are dimensionless, with squared root coupling one. -/
namespace Site404

theorem identity (a f w : ℝ) :
    a+(a^2+(1-a)-(f-a)^2/3-2*w/9)-1-f =
    (1-a)^2-(1+f-2*a)-(f-a)^2/3-2*w/9 := by ring

theorem bound (g b e r d z u : ℝ)
    (eg : g=b^2-e-d^2/3-2*z/9)
    (he : e ≤ u*r/2) (hd : d^2 ≤ b^2) (hz : z ≤ u*b/4) :
    2/3*b^2-u*r/2-u*b/18 ≤ g := by linarith

theorem half (g b a r : ℝ) (h : 7/8 ≤ a) (k : a ≤ 169/192)
    (e : b=1-a^2) (hr : r ≤ 1)
    (hg : 2/3*b^2-(1/2)^4*r/2-(1/2)^4*b/18 ≤ g) :
    1/600 < g := by
  have lo : 9/40 ≤ b := by nlinarith
  have hi : b ≤ 15/64 := by nlinarith
  nlinarith

theorem webs (g b a r : ℝ) (h : 7/9 ≤ a) (k : a ≤ 64/81)
    (e : b=1-a^2) (hr : r ≤ 1/2)
    (hg : 2/3*b^2-(2/3)^4*r/2-(2/3)^4*b/18 ≤ g) :
    1/30 < g ∧ (r ≤ 2/27 → 3/40 < g) := by
  have lo : 3/8 ≤ b := by nlinarith
  have hi : b ≤ 1 := by nlinarith
  constructor
  · nlinarith
  · intro
    nlinarith

end Site404

#print axioms Site404.identity
#print axioms Site404.bound
#print axioms Site404.half
#print axioms Site404.webs
