import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Cert423

theorem oneStepVariation (p q u v : ℝ) (hu : 0 ≤ u) (hu' : u ≤ 1)
    (hv : 0 ≤ v) (hv' : v ≤ 1) :
    |((1-p)*u+p*v)-((1-q)*u+q*v)| ≤ |p-q| := by
  rw [show ((1-p)*u+p*v)-((1-q)*u+q*v)=(p-q)*(v-u) by ring, abs_mul]
  have ha : |v-u| ≤ 1 := by rw [abs_le]; constructor <;> linarith
  exact mul_le_of_le_one_right (abs_nonneg _) ha

theorem gramError (t : ℝ) (ht : t ≤ 240) :
    (8/10^10:ℝ) * (1+t*1.00001) < 0.0000002 := by linarith

theorem phaseError (t a r : ℝ) (ht' : t ≤ 239)
    (ha : a ≤ t * (2.01 / 10^9))
    (hr : r ≤ (1+1/10^9)*a+2/10^9) :
    r ≤ (t+1)*(2.01/10^9) := by linarith

theorem crossingBudget :
    (7.15 * 0.00000071 + 2*0.00000112*1.00001^2 +
      0.00000155*1.00001 + 0.00000110 : ℝ) < 0.000011 := by norm_num

theorem countGram :
    ((2 + 0.000011)*0.000011 + 0.00000108 : ℝ) < 0.000024 := by norm_num

theorem polarBudget :
    ((3+0.000024)/2^17 : ℝ) < 0.000023 := by norm_num

theorem tailBudget :
    ((0.000024+0.000023)*7.15 + 255/(2*2^30) : ℝ) < 0.0004 := by norm_num

theorem meshAmplitude (p x : ℝ) (hp : p ≤ 0.0022+0.0004)
    (h : x^2 ≤ p) : x < 0.051 := by
  nlinarith

theorem intervalProbability (x y : ℝ) (hx : x < 0.051) (hy : 0 ≤ y)
    (h : y ≤ x + 0.15/8 + 240^2/(32*256^2)) :
    y^2 < 1/100 := by
  have lt : y < 0.1 := by linarith
  nlinarith

theorem uniformBound (p x y : ℝ) (hp : p ≤ 0.0022+0.0004)
    (h : x^2 ≤ p) (hy : 0 ≤ y)
    (inter : y ≤ x + 0.15/8 + 240^2/(32*256^2)) :
    y^2 < 1/100 := intervalProbability _ _ (meshAmplitude p x hp h) hy inter

theorem scaleSafety : 315*2^52 < (2^63 - 1 : ℕ) := by decide
theorem residualSafety : 2*51^2*(2^23)^2 < (2^63 - 1 : ℕ) := by decide

end Cert423

#print axioms Cert423.oneStepVariation
#print axioms Cert423.gramError
#print axioms Cert423.phaseError
#print axioms Cert423.crossingBudget
#print axioms Cert423.countGram
#print axioms Cert423.polarBudget
#print axioms Cert423.tailBudget
#print axioms Cert423.meshAmplitude
#print axioms Cert423.intervalProbability
#print axioms Cert423.uniformBound
#print axioms Cert423.scaleSafety
#print axioms Cert423.residualSafety
