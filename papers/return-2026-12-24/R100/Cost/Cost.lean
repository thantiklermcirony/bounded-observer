import Mathlib

namespace BO100.Cost
noncomputable section

theorem connector (p q a b : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) (total : p+q=1)
    (ha : a^2 = p*(45^2*p+36^2*q))
    (hb : b^2 = q*(45^2*q+36^2*p)) :
    (a+b)^2 ≤ (3321:ℝ) := by
  let x := (45:ℝ)^2*p+36^2*q
  let y := (45:ℝ)^2*q+36^2*p
  change a^2 = p*x at ha
  change b^2 = q*y at hb
  have sum : p*y+q*x ≥ 0 := by unfold x y; positivity
  have id : (p*y+q*x)^2-(2*a*b)^2 = (p*y-q*x)^2 := by
    rw [mul_pow, mul_pow, ha, hb]
    ring
  have bound : 2*a*b ≤ p*y+q*x := by nlinarith [sq_nonneg (p*y-q*x)]
  have add : (p+q)*(x+y) = 3321 := by rw [total]; unfold x y; linarith
  nlinarith

theorem two_levels (p q a b : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) (total : p+q=1)
    (ha : a^2 = p*(45^2*p+36^2*q))
    (hb : b^2 = q*(45^2*q+36^2*p)) :
    (1 + (45+a+b)/250)/2 < 89/125 := by
  have := connector p q a b hp hq total ha hb
  nlinarith

theorem three_levels :
    ((2:ℝ)*913/1250 + 17/25)/3 - 89/125 = 1/625 := by norm_num

#print axioms connector
#print axioms two_levels
#print axioms three_levels
end
end BO100.Cost
