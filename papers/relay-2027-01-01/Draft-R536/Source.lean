import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Inside536.Source

theorem twoCeiling (p x : ℝ) (p0 : 0 ≤ p) (x0 : 0 ≤ x)
    (budget : p * (5/27 + (4/9) * x) ≤ 1/6) : p ≤ 9/10 := by
  nlinarith [mul_nonneg p0 x0]

theorem threeCeiling (p x : ℝ) (p0 : 0 ≤ p) (x0 : 0 ≤ x)
    (budget : p * (19/81 + (8/27) * x) ≤ 1/6) : p ≤ 27/38 := by
  nlinarith [mul_nonneg p0 x0]

theorem twoAttained :
    ((9:ℝ)/10)*(5/27) = 1/6 ∧ ((9:ℝ)/10)*(11/27)+1/20 = 5/12 := by
  constructor <;> norm_num

theorem threeAttained :
    ((27:ℝ)/38)*(19/81) = 1/6 ∧ ((27:ℝ)/38)*(31/81)+11/76 = 5/12 := by
  constructor <;> norm_num

theorem positiveThree :
    (1:ℝ)/4 = (8/27)*(27/32) ∧ (0:ℝ) ≤ 27/32 ∧ (27:ℝ)/32 ≤ 1 := by
  norm_num

end Inside536.Source

#print axioms Inside536.Source.twoCeiling
#print axioms Inside536.Source.threeCeiling
#print axioms Inside536.Source.twoAttained
#print axioms Inside536.Source.threeAttained
#print axioms Inside536.Source.positiveThree
