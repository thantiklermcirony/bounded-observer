import Mathlib
namespace Reset

/-! The variable w is the weight of all h=1 blocks. The event is that the
reported answer is correct. Conditional independence would make both strata
carry the same success probability. -/

theorem first (p q w : ℝ) : |w*q-w*p|+|(p-w*q)-(1-w)*p| = 2*|w*(p-q)| := by
  rw [show w*q-w*p = -(w*(p-q)) by ring,
      show p-w*q-(1-w)*p = w*(p-q) by ring,abs_neg,two_mul]

theorem cost (score base w ε : ℝ)
    (observed : |w*base-w*score|+|(score-w*base)-(1-w)*score| ≤ ε) :
    2*w*(score-base) ≤ ε := by
  rw [first] at observed
  linarith [le_abs_self (w*(score-base))]

theorem independent (score base w : ℝ) (hw : 0 < w)
    (observed : |w*base-w*score|+|(score-w*base)-(1-w)*score| ≤ 0) :
    score = base := by
  rw [first] at observed
  have h : |w*(score-base)|=0 := by linarith [abs_nonneg (w*(score-base))]
  exact sub_eq_zero.mp ((mul_eq_zero.mp (abs_eq_zero.mp h)).resolve_left hw.ne')

theorem upper (score base w ε : ℝ) (hw : 0 < w)
    (h : 2*w*(score-base) ≤ ε) : score ≤ base + ε/(2*w) := by
  rw [←sub_le_iff_le_add',le_div_iff₀ (by positivity)]
  linarith

theorem straight (base α : ℝ) : (1-base)*base+base*(α+(1-α)*base) =
    base + α*base*(1-base) := by ring

theorem achieved (base α : ℝ) :
    (1-base)*(α*base*(1-base)) + base*(α*(1-base)^2) =
    2*(1-base)*((base+α*base*(1-base))-base) := by ring

theorem straightEight (score ε : ℝ)
    (h : 2*(7/8)*(score-1/8) ≤ ε) (s : score = 15/64) :
    49/256 ≤ ε := by linarith

theorem positiveEvent (p q v : ℝ) (a : v*p=v*q) (hv : 0 < v) :
    p=q := mul_left_cancel₀ hv.ne' a

end Reset

#print axioms Reset.first
#print axioms Reset.cost
#print axioms Reset.independent
#print axioms Reset.upper
#print axioms Reset.straight
#print axioms Reset.achieved
#print axioms Reset.straightEight
#print axioms Reset.positiveEvent
