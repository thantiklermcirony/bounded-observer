import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Timing
noncomputable section

def score (w a y : ℝ) := w*(2*a-1)*(2*y-1)

theorem coin (w e l : ℝ) :
    (score w 1 e + score w 0 l)/2 = w*(e-l) := by
  unfold score
  ring

theorem compare (q f e l : ℝ) :
    (q*e+(1-q)*l) - (f*e+(1-f)*l) = (q-f)*(e-l) := by ring

-- y1 and y0 are the average early-minus-late effects in two recommendation groups.
theorem centered (f y1 y0 : ℝ) :
    f*(1-f)*y1 + (1-f)*(0-f)*y0 = f*(1-f)*(y1-y0) := by ring

theorem ceiling {f y1 y0 : ℝ} (lo : 0 ≤ f) (hi : f ≤ 1)
    (u : |y1| ≤ 1) (v : |y0| ≤ 1) :
    |f*(1-f)*(y1-y0)| ≤ 2*f*(1-f) ∧ 2*f*(1-f) ≤ 1/2 := by
  have h := mul_nonneg lo (sub_nonneg.mpr hi)
  have k : |y1-y0| ≤ 2 := by linarith [abs_sub y1 y0]
  rw [abs_mul,abs_of_nonneg h]
  constructor
  · linarith [mul_le_mul_of_nonneg_left k h]
  · nlinarith [sq_nonneg (f-1/2)]

theorem sharp (f : ℝ) : f*(1-f)*(1-(-1)) = 2*f*(1-f) := by ring

theorem squares (f : ℝ) :
    f*(1-f)^2+(1-f)*(0-f)^2 = f*(1-f) := by ring

theorem missing {a y : ℝ} (ha : a=0 ∨ a=1) (hy : y=0 ∨ y=1) (w : ℝ) :
    |score w a y| = |w| := by
  rcases ha with rfl|rfl <;> rcases hy with rfl|rfl <;> norm_num [score,abs_mul]

end
end Timing

#print axioms Timing.coin
#print axioms Timing.compare
#print axioms Timing.centered
#print axioms Timing.ceiling
#print axioms Timing.sharp
#print axioms Timing.squares
#print axioms Timing.missing
