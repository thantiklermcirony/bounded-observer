import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Stable487

theorem midpoint (a b δ u m₁ m₂ d₁ d₂ : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h₁ : -δ ≤ d₁) (h₂ : d₂ ≤ δ) :
    (1-δ)*(1-a+b)+a*m₂-b*m₁-u + u + δ ≤
      1-a*((1-m₂+d₂)-2*δ)+b*(1-m₁+d₁) := by
  nlinarith [mul_nonneg ha (sub_nonneg.mpr h₂),mul_nonneg hb (show 0 ≤ δ+d₁ by linarith)]

theorem prune (mass excess deficit target : ℝ)
    (balance : mass-target = excess-deficit) :
    mass-2*excess = target-(excess+deficit) := by linarith

theorem combine (s t k a b δ : ℝ) (nonneg : 0 ≤ δ)
    (norm : s^2+t^2+δ ≤ a^2) (hk : k^2+1=b^2)
    (hb : 2 ≤ b) (ha : 0 ≤ a) (cap : a ≤ 1) :
    δ+s+k*t ≤ b*a := by
  have d : 0 ≤ b*a-δ := by nlinarith [sq_nonneg s,sq_nonneg t]
  have z : (s+k*t)^2 ≤ b^2*(s^2+t^2) := by
    rw [← hk]
    nlinarith [sq_nonneg (k*s-t)]
  have u := mul_le_mul_of_nonneg_left norm (sq_nonneg b)
  have v : 0 ≤ b^2 - 2*b*a := by nlinarith
  have w : (s+k*t)^2 ≤ (b*a-δ)^2 := by
    nlinarith [mul_nonneg nonneg v,sq_nonneg δ]
  by_contra! fail
  have e : s+k*t > b*a-δ := by linarith
  have j := mul_pos (sub_pos.mpr e) (show 0 < (s+k*t)+(b*a-δ) by linarith)
  nlinarith

theorem doubleCurve (a b d : ℝ) (start : a+b+d=0) (finish : a-b+d=0)
    (x : ℝ) : a + b*x + d*(2*x^2-1) = 2*a*(1-x^2) := by
  have hb : b = 0 := by linarith
  have hd : d = -a := by linarith
  rw [hb,hd]
  ring

end Stable487

#print axioms Stable487.midpoint
#print axioms Stable487.prune
#print axioms Stable487.combine
#print axioms Stable487.doubleCurve
