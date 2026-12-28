import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
R334 local note. A detour using two sides meeting at an angle has
bounded stretch given its half-angle sine. The length identity is an input.
-/
namespace Detour334

theorem chord {a b s d : ℝ} (h : d^2=(a-b)^2+4*a*b*s^2) :
    d^2 - (s*(a+b))^2 = (1-s^2)*(a-b)^2 := by rw [h]; ring

theorem detour {a b s d : ℝ} (hs : 0 < s) (hu : s ≤ 1) (hd : 0 ≤ d)
    (h : d^2=(a-b)^2+4*a*b*s^2) : a+b ≤ d/s := by
  have hq : 0 ≤ 1-s^2 := by nlinarith
  have hl : (s*(a+b))^2 ≤ d^2 := by
    have := mul_nonneg hq (sq_nonneg (a-b))
    linarith [chord h]
  rw [le_div_iff₀ hs,mul_comm]
  by_contra! he
  nlinarith [mul_pos (sub_pos.mpr he) (show 0 < s*(a+b)+d by linarith)]

#print axioms chord
#print axioms detour
end Detour334
