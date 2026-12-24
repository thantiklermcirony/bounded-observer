import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Flight
noncomputable section

theorem spinBound (a b s t : ℝ) (hs : |Real.sin a| ≤ s)
    (ht : |Real.sin b| ≤ t) : |Real.sin (a-b)| ≤ s+t := by
  rw [Real.sin_sub]
  apply (abs_sub _ _).trans
  rw [abs_mul,abs_mul]
  exact add_le_add ((mul_le_of_le_one_right (abs_nonneg _) (Real.abs_cos_le_one _)).trans hs)
    ((mul_le_of_le_one_left (abs_nonneg _) (Real.abs_cos_le_one _)).trans ht)

theorem scaleContact (v hi d chi : ℝ) (hv : v ≤ hi)
    (h : |chi| ≤ 2*v*d) (hd : 0 ≤ d) : |chi|/2-hi*d ≤ 0 := by
  nlinarith [mul_le_mul_of_nonneg_right hv hd]

theorem slopeBudget (p a b f : ℝ) (hp : 314/100 ≤ p)
    (ha : p*a ≤ 2*(694/1000)-f) (hb : p*b ≤ p*a - 1)
    (hf : 711/931 ≤ f) : a+b ≤ 2/25 := by
  apply (mul_le_mul_iff_right₀ (show 0 < p by linarith)).mp
  linarith

theorem scaleTarget (v hi d : ℝ) 
    (hv : hi ≤ 5/4*v) (hp : 0 < hi)
    (h : v*d ≤ 2/25) : hi*d ≤ 1/10 := by
  rcases le_total 0 d with h'|h'
  · nlinarith [mul_le_mul_of_nonneg_right hv h']
  · linarith [mul_nonpos_of_nonneg_of_nonpos hp.le h']

theorem targetGap (chi weighted : ℝ) (h : 998/1000 ≤ chi)
    (hd : weighted ≤ 1/10) : 39/100 < |chi|/2-weighted := by
  linarith [le_abs_self chi]

theorem threshold (trueZ observed : ℝ) (err : |observed-trueZ| < 39/200) :
    (trueZ ≤ 0 → observed < 39/200) ∧
    (39/100 < trueZ → 39/200 < observed) := by
  have h := abs_lt.mp err
  constructor <;> intro <;> linarith

end
end Flight

#print axioms Flight.spinBound
#print axioms Flight.scaleContact
#print axioms Flight.slopeBudget
#print axioms Flight.scaleTarget
#print axioms Flight.targetGap
#print axioms Flight.threshold
