import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Basic.Real.Basic
namespace Lifts

theorem span {B R μ r d l h u v : ℝ}
    (ends : d ≤ h-l) (size : r ≤ d) (pos : 0 ≤ μ)
    (low : u ≤ l+μ*r) (high : R+h-μ*r ≤ v)
    (width : B = v-u) :
    R+(1-2*μ)*d ≤ B := by
  nlinarith [mul_le_mul_of_nonneg_left size pos]

theorem gap {B R μ d : ℝ} (small : μ < 1/2) (counts : d = 0 ∨ 1 ≤ d)
    (band : R+(1-2*μ)*d ≤ B) (budget : B < R+1-2*μ) : d = 0 := by
  rcases counts with e|e
  · exact e
  exfalso
  nlinarith [mul_nonneg (show 0 ≤ 1-2*μ by linarith) (sub_nonneg.mpr e)]

theorem ready {B R μ d l h c : ℝ} (small : μ ≤ 1/2)
    (band : R+(1-2*μ)*d ≤ B) (size : h-l = d)
    (a : c ≤ h) (b : l ≤ c-R) : R+(1-2*μ)*R ≤ B := by
  nlinarith [mul_le_mul_of_nonneg_left (show R ≤ d by linarith)
    (show 0 ≤ 1-2*μ by linarith)]

end Lifts
#print axioms Lifts.span
#print axioms Lifts.gap
#print axioms Lifts.ready
