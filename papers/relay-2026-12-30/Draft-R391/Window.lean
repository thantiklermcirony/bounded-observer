import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Window391

theorem triangular {z : ℝ} (h : z ≠ 0) :
    2 * (z - Real.sin z) / z^2 ≠ 0 := by
  have d : z ≠ Real.sin z := by
    rcases lt_or_gt_of_ne h with l|l
    · have s := Real.sin_lt (neg_pos.mpr l)
      rw [Real.sin_neg] at s
      linarith
    · exact (Real.sin_lt l).ne'
  exact div_ne_zero (mul_ne_zero (by norm_num) (sub_ne_zero.mpr d)) (pow_ne_zero _ h)

theorem inverse {R : Type*} [Monoid R] (A B M Y : R)
    (inv : Y * M = 1) (law : M * A = B) : Y * B = A := by
  rw [← law, ← mul_assoc, inv, one_mul]

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem certify {x y : ℝ → E} {T : ℝ} (tpos : 0 < T)
    (cx : Continuous x) (cy : Continuous y)
    (nx : ∀ t, ‖x t‖ = 1) (ny : ∀ t, ‖y t‖ = 1)
    (perfect : (∫ t in (0:ℝ)..T, (1 - inner ℝ (x t) (y t))) = 0) :
    ∀ t ∈ Set.Icc 0 T, x t = y t := by
  let f := fun t => 1 - inner ℝ (x t) (y t)
  have h (t : ℝ) : ‖x t - y t‖^2 = 2 * f t := by
    dsimp [f]
    rw [norm_sub_sq_real, nx, ny]
    ring
  have c : ContinuousOn f (Set.Icc 0 T) :=
    (continuous_const.sub (cx.inner cy)).continuousOn
  have nn (t) (_ : t ∈ Set.Ioc 0 T) : 0 ≤ f t := by
    linarith [h t, sq_nonneg ‖x t - y t‖]
  intro t ht
  by_contra hn
  have pos : 0 < f t := by
    have strict := sq_pos_of_ne_zero (norm_ne_zero_iff.mpr (sub_ne_zero.mpr hn))
    linarith [h t]
  have e := intervalIntegral.integral_pos tpos c nn ⟨t,ht,pos⟩
  exact (ne_of_gt e) perfect

end Window391
#print axioms Window391.triangular
#print axioms Window391.inverse
#print axioms Window391.certify
