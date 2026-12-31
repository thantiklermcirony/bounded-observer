import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.LinearAlgebra.SesquilinearForm.Basic
import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.LinearAlgebra.Prod
import Mathlib.Tactic.Group
import Mathlib.Algebra.Group.ForwardDiff

namespace Inside520.Routes

variable {V W : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    [NormedAddCommGroup W] [NormedSpace ℝ W]
    (T : V →ₗ[ℝ] W) (E Ea : V →ₗ[ℝ] V) (F Fa : W →ₗ[ℝ] W) (a b L : ℝ)
    (src : ∀ x, ‖Ea x - E x‖ ≤ a * ‖x‖) (tgt : ∀ y, ‖Fa y - F y‖ ≤ b * ‖y‖)
    (upper : ∀ x, ‖T x‖ ≤ L * ‖x‖)

include src tgt upper

/-- Two-sided uncertainty in the measured defect. The target error is
weighted by the actual output size, even if this particular input shrinks. -/
theorem uncertainty (x : V) :
    |‖T (E x) - F (T x)‖ - ‖T (Ea x) - Fa (T x)‖| ≤
      L*a*‖x‖ + b*‖T x‖ := by
  by_cases zero : x = 0
  · simp [zero]
  have hl : 0 ≤ L := nonneg_of_mul_nonneg_left
    ((norm_nonneg _).trans (upper x)) (norm_pos_iff.mpr zero)
  apply (abs_norm_sub_norm_le _ _).trans
  rw [show T (E x) - F (T x) - (T (Ea x) - Fa (T x)) =
    T (E x - Ea x) + (Fa (T x) - F (T x)) by rw [map_sub]; abel]
  apply (norm_add_le _ _).trans
  refine add_le_add ((upper _).trans ?_) (tgt (T x))
  rw [norm_sub_rev, mul_assoc]
  exact mul_le_mul_of_nonneg_left (src x) hl

/-- A single discrepancy larger than its error budget excludes exact
intertwining at that input. -/
theorem exclude (x : V) (large : L*a*‖x‖ + b*‖T x‖ < ‖T (Ea x) - Fa (T x)‖) :
    T (E x) ≠ F (T x) := by
  intro eq
  have h := uncertainty T E Ea F Fa a b L src tgt upper x
  rw [eq, sub_self, norm_zero, zero_sub, abs_neg, abs_of_nonneg (norm_nonneg _)] at h
  exact (not_lt_of_ge h) large

variable (ε : ℝ) (test : ∀ x, ‖T (Ea x) - Fa (T x)‖ ≤ ε * ‖x‖)

include test

theorem pointwise (x : V) :
    ‖T (E x) - F (T x)‖ ≤ (ε + L*a)*‖x‖ + b*‖T x‖ := by
  have h := (abs_le.mp (uncertainty T E Ea F Fa a b L src tgt upper x)).2
  linarith only [h, test x]

/-- The uniform bound follows by applying the upper gain a second time. -/
theorem transfer (hb : 0 ≤ b) (x : V) :
    ‖T (E x) - F (T x)‖ ≤ (ε + L*(a+b))*‖x‖ := by
  apply (pointwise T E Ea F Fa a b L src tgt upper ε test x).trans
  linarith only [mul_le_mul_of_nonneg_left (upper x) hb]

/-- For a fixed input the error on the target side costs b directly.
The lower gain is needed only on this input. -/
theorem fixed (x : V) (hx : E x = x) (g : ℝ) (hg : 0 < g)
    (gain : g * ‖x‖ ≤ ‖T x‖) :
    ‖T x - F (T x)‖ ≤ (b + (ε + L*a)/g)*‖T x‖ := by
  by_cases zero : x = 0
  · simp [zero]
  have pos := norm_pos_iff.mpr zero
  have hl : 0 ≤ L := nonneg_of_mul_nonneg_left ((norm_nonneg _).trans (upper x)) pos
  have ha : 0 ≤ a := nonneg_of_mul_nonneg_left ((norm_nonneg _).trans (src x)) pos
  have he : 0 ≤ ε := nonneg_of_mul_nonneg_left ((norm_nonneg _).trans (test x)) pos
  have h := pointwise T E Ea F Fa a b L src tgt upper ε test x
  rw [hx] at h
  apply h.trans
  rw [add_mul b, add_comm (b * ‖T x‖)]
  apply add_le_add_left
  have bound := mul_le_mul_of_nonneg_left gain (div_nonneg (add_nonneg he (mul_nonneg hl ha)) hg.le)
  rwa [← mul_assoc, div_mul_cancel₀ _ hg.ne'] at bound

end Inside520.Routes

#print axioms Inside520.Routes.uncertainty
#print axioms Inside520.Routes.exclude
#print axioms Inside520.Routes.pointwise
#print axioms Inside520.Routes.transfer
#print axioms Inside520.Routes.fixed
