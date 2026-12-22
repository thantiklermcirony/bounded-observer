import Mathlib
import ClockLaw
namespace Release
variable {E : Type*} [NormedAddCommGroup E]

theorem outcome (x y : E) (e : ℝ) (hx : ‖x‖ ≤ 1) (hy : ‖y‖ ≤ 1)
    (h : ‖x-y‖ ≤ e) : |‖x‖^2-‖y‖^2| ≤ 2*e := by
  have d := (abs_norm_sub_norm_le x y).trans h
  rw [sq_sub_sq,abs_mul,abs_of_nonneg (show 0 ≤ ‖x‖+‖y‖ by positivity)]
  nlinarith [abs_nonneg (‖x‖-‖y‖)]

theorem allowance (u : ℝ) (hi : u ≤ 32) :
    2*(4*(u+1)/262144) ≤ 33/32768 := by linarith

theorem allStarts (score average : ℝ)
    (err : |score-average| ≤ 33/32768)
    (bound : (43/64-average)*8^3 ≤
      15*(1/3)^2+2*(1/3)*(1/1000000)*64+(1/1000000)^2*344) :
    2/3 < score := by
  linarith [(abs_le.mp err).1]

theorem allSparse (score average : ℝ) (err : |score-average| ≤ 33/32768)
    (bound : average ≤ 21/64) : score < 1/3 := by
  linarith [(abs_le.mp err).2]

theorem identify (a : ℕ → ℤ) (inc : StrictMono a) (prim : Selection.Primitive a 8)
    (symm : a 7+a 0= -1) (score average : ℝ) (bound : average ≤ ClockLaw.probability a 8)
    (err : |score-average| ≤ 33/32768) (lower : 2/3 ≤ score) :
    ∀ j < 8, 2*a j + 1 = 2*(j:ℤ)+1-8 := by
  have h := ClockLaw.chooseSpectrum a inc 8 (by decide) prim symm average bound
    (by norm_num [ClockLaw.limit];linarith [(abs_le.mp err).2])
  simpa using h

end Release

#print axioms Release.outcome
#print axioms Release.allowance
#print axioms Release.allStarts
#print axioms Release.allSparse
#print axioms Release.identify
