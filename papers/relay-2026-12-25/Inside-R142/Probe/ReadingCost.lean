import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace ReadingCost
noncomputable section

/-- Intermediate sites combine as series resistances in each real coordinate. -/
theorem join (r s a b x : ℝ) (hr : 0 < r) (hs : 0 < s) :
    (x-a)^2/r+(b-x)^2/s =
    (b-a)^2/(r+s)+((r+s)*x-(s*a+r*b))^2/(r*s*(r+s)) := by
  have h : 0 < r+s := by positivity
  field_simp
  ring

/-- The optimal loop potential and cost, one real quadrature at a time. -/
theorem minimize (r g b u x : ℝ) (hr : 0 < r) (hg : 0 < g) (hb : 0 ≤ b) :
    (x-u)^2/g+b*x^2/r =
    b*u^2/(r+g*b)+((r+g*b)*x-r*u)^2/(g*r*(r+g*b)) := by
  have h : 0 < r+g*b := by positivity
  field_simp
  ring

/-- Pointwise chord, with equality at both endpoints. -/
theorem chord (r g b : ℝ) (hr : 0 < r) (hg : 0 < g) (hb : 0 ≤ b) (hu : b ≤ 4) :
    b/(r+4*g) ≤ b/(r+g*b) := by
  apply div_le_div_of_nonneg_left hb (by positivity)
  linarith [mul_le_mul_of_nonneg_left hu hg.le]

/-- Pointwise supporting line at the mean. -/
theorem tangent (r g b d : ℝ) (hr : 0 < r) (hg : 0 < g) (hb : 0 ≤ b) (hd : 0 ≤ d) :
    d/(r+g*d)+r*(b-d)/(r+g*d)^2-b/(r+g*b) =
    r*g*(b-d)^2/((r+g*b)*(r+g*d)^2) := by
  have h : 0 < r+g*b := by positivity
  have k : 0 < r+g*d := by positivity
  field_simp
  ring

theorem sixSettings :
    (((1:ℝ)/16)^4+((1:ℝ)/16)^6)/(1-((1:ℝ)/16)^6) < 0.00001532 := by
  norm_num

/-- A pair of independent arrivals toggles the bit in either order. -/
theorem toggle (a b q : Bool) :
    ((q ^^ a) ^^ b) = ((q ^^ b) ^^ a) := by
  cases a <;> cases b <;> cases q <;> rfl

/-- The residual bound after sampling a truncated response. -/
theorem schedule (e h c k v : ℝ) (hc : 0 < c)
    (time : 90*c*h=e) (power : ℝ)
    (replay : power*e*k ≤ c*(v+45*k*power*h)) :
    power*e*k/(2*c) ≤ v := by
  rw [div_le_iff₀ (by positivity : 0 < 2*c)]
  rw [← time] at replay ⊢
  linarith

theorem tagLoss (p q a : ℝ) (hd : p^2 + q^2 ≤ 1) (ha : a = (1+q)/2) :
    p^2+(2*a-1)^2 ≤ 1 := by
  rw [ha]
  linarith

end
end ReadingCost

#print axioms ReadingCost.join
#print axioms ReadingCost.minimize
#print axioms ReadingCost.chord
#print axioms ReadingCost.tangent
#print axioms ReadingCost.sixSettings
#print axioms ReadingCost.toggle
#print axioms ReadingCost.schedule
#print axioms ReadingCost.tagLoss
