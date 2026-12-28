import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R345. A witness from two launches on a path.

The determinant rule and the common one-particle transfer matrix are
physical hypotheses. The measured bounds are rational inputs. Conversion
of plot coordinates to probabilities is separate from these implications.
-/

namespace Witness345

open Complex
open scoped ComplexConjugate

/-- The two retained rows of the one-particle columns. -/
theorem gram (a b c d : ℂ) :
    normSq (a*d - b*c) + normSq (conj a*c + conj b*d) =
      (normSq a + normSq b) * (normSq c + normSq d) := by
  simp only [normSq_apply, sub_re, sub_im, add_re, add_im,
    mul_re, mul_im, conj_re, conj_im]
  ring

/-- Projection of the second column onto the two selected rows has
squared length at most one. No equality of the two marginal rates is used. -/
theorem minor (a b c d : ℂ) (bound : normSq c + normSq d ≤ 1) :
    normSq (a*d - b*c) ≤ normSq a + normSq b := by
  have m := mul_le_of_le_one_right
    (add_nonneg (normSq_nonneg a) (normSq_nonneg b)) bound
  rw [← gram] at m
  exact le_trans (le_add_of_nonneg_right (normSq_nonneg _)) m

variable {L R Y Lhat Rhat Yhat ε : ℝ}

/-- Within the one-particle sector the two occupation events are disjoint. -/
theorem sum_limit (null : Y ≤ L + R) : 1 - L - R + Y ≤ 1 := by
  linarith

theorem min_limit (null : Y ≤ L + R) : min (1 - L - R) Y ≤ 1/2 := by
  linarith only [sum_limit null, min_le_left (1 - L - R) Y, min_le_right (1 - L - R) Y]

/-- Worst-case perturbations of the three separate readings. -/
theorem tolerance (null : Y ≤ L + R) (ey : |Yhat - Y| ≤ ε)
    (el : |Lhat - L| ≤ ε) (er : |Rhat - R| ≤ ε) :
    Yhat - Lhat - Rhat ≤ 3*ε := by
  linarith only [null, (abs_le.mp ey).2, (abs_le.mp el).1, (abs_le.mp er).1]

/-- Directed bounds at sample 19. -/
theorem sample_gap (y : 9515/10000 ≤ Yhat) (l : Lhat ≤ 495/10000)
    (r : Rhat ≤ 294/10000) :
    8726/10000 ≤ Yhat - Lhat - Rhat ∧ 8725/10000 < Yhat - Lhat - Rhat := by
  constructor <;> linarith

/-- A common null model would need more than 0.29 absolute error. -/
theorem sample_error (null : Y ≤ L + R) (ey : |Yhat - Y| ≤ ε)
    (el : |Lhat - L| ≤ ε) (er : |Rhat - R| ≤ ε)
    (y : 9515/10000 ≤ Yhat) (l : Lhat ≤ 495/10000) (r : Rhat ≤ 294/10000) :
    29/100 < ε := by
  linarith only [(sample_gap y l r).1, tolerance null ey el er]

/-- The full implication under the common-column amplitude hypothesis. -/
theorem column_error (a b c d : ℂ) (bound : normSq c + normSq d ≤ 1)
    (ey : |Yhat - normSq (a*d - b*c)| ≤ ε)
    (el : |Lhat - normSq a| ≤ ε) (er : |Rhat - normSq b| ≤ ε)
    (y : 9515/10000 ≤ Yhat) (l : Lhat ≤ 495/10000) (r : Rhat ≤ 294/10000) :
    29/100 < ε :=
  sample_error (minor a b c d bound) ey el er y l r

/-- For consistent probabilities the union bound works even if both
outer sites can be occupied in the first launch. -/
theorem joint_floor {empty : ℝ} (union : 1 - Lhat - Rhat ≤ empty)
    (y : 9515/10000 ≤ Yhat) (l : Lhat ≤ 495/10000) (r : Rhat ≤ 294/10000) :
    9211/10000 ≤ min empty Yhat := by
  apply le_min <;> linarith

end Witness345

#print axioms Witness345.gram
#print axioms Witness345.minor
#print axioms Witness345.sum_limit
#print axioms Witness345.min_limit
#print axioms Witness345.tolerance
#print axioms Witness345.sample_gap
#print axioms Witness345.sample_error
#print axioms Witness345.column_error
#print axioms Witness345.joint_floor
