import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Unit complex signals. Two records predict a third by repeating the phase step.
One record shared by two equally likely histories forces a common prediction.
The equations preparing, transporting and reading the records are external inputs.
-/

namespace Forecast
open scoped ComplexConjugate
noncomputable section

/-- Repeat the relative phase of the two retained records. -/
def forecast (u v : ℂ) : ℂ := v^2 * conj u

/-- The real overlap of the predicted and observed phases. -/
def alignment (f c : ℂ) : ℝ := (f * conj c).re

theorem forecast_unit {u v : ℂ} (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) :
    ‖forecast u v‖ = 1 := by
  rw [forecast, norm_mul, norm_pow, Complex.norm_conj, hv, hu, one_pow, one_mul]

/-- For unit phases the squared chord error fixes the score exactly. -/
theorem alignment_eq {f c : ℂ} (hf : ‖f‖ = 1) (hc : ‖c‖ = 1) :
    alignment f c = 1 - ‖f-c‖^2 / 2 := by
  rw [alignment, ← Complex.normSq_eq_norm_sq, Complex.normSq_sub,
    Complex.normSq_eq_norm_sq, Complex.normSq_eq_norm_sq, hf, hc]
  ring

/-- Rotation by a unit phase preserves lengths. The newer record occurs twice. -/
theorem record_error {u v a b : ℂ} (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) (hb : ‖b‖ = 1) :
    ‖forecast u v - forecast a b‖ ≤ 2 * ‖v-b‖ + ‖u-a‖ := by
  have sum_bound : ‖v+b‖ ≤ 2 := by
    have e := norm_add_le v b
    rw [hv, hb] at e
    linarith only [e]
  have decomp : forecast u v - forecast a b =
      (v+b)*(v-b)*conj u + b^2 * conj (u-a) := by
    rw [forecast, forecast, map_sub]
    ring
  rw [decomp]
  refine (norm_add_le _ _).trans ?_
  rw [norm_mul, norm_mul, norm_mul, norm_pow, Complex.norm_conj, Complex.norm_conj,
    hu, hb, mul_one, one_pow, one_mul]
  exact add_le_add_left (mul_le_mul_of_nonneg_right sum_bound (norm_nonneg _)) _

/-- Error combines imperfect records with the true failure of constant phase steps.
The latter need not vanish. The estimate also allows a nonunit earlier signal a. -/
theorem two_records {a b c u v : ℂ} (hb : ‖b‖ = 1) (hc : ‖c‖ = 1)
    (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) :
    1 - (2*‖v-b‖ + ‖u-a‖ + ‖b^2 * conj a - c‖)^2 / 2 ≤
      alignment (forecast u v) c := by
  have e : ‖forecast u v-c‖ ≤ 2*‖v-b‖ + ‖u-a‖ + ‖forecast a b-c‖ := by
    rw [← sub_add_sub_cancel (forecast u v) (forecast a b) c]
    exact (norm_add_le _ _).trans (add_le_add (record_error hu hv hb) le_rfl)
  rw [alignment_eq (forecast_unit hu hv) hc]
  exact sub_le_sub_left (div_le_div_of_nonneg_right
    (pow_le_pow_left₀ (norm_nonneg _) e 2) (by norm_num)) _

/-- No knowledge of which equally likely future will occur is available
to the common prediction. The inequality even holds for general p and q. -/
theorem one_record {f : ℂ} (hf : ‖f‖ = 1) (p q : ℂ) :
    (alignment f p + alignment f q) / 2 ≤ ‖p+q‖ / 2 := by
  have h := Complex.re_le_norm (f * conj (p+q))
  rw [norm_mul, Complex.norm_conj, hf, one_mul, map_add, mul_add, Complex.add_re] at h
  exact div_le_div_of_nonneg_right h (by norm_num)

/-- With opposite futures the two scores cancel for every common prediction. -/
theorem antipodal (f p : ℂ) :
    (alignment f p + alignment f (-p)) / 2 = 0 := by
  simp [alignment]

end
end Forecast

#print axioms Forecast.forecast_unit
#print axioms Forecast.alignment_eq
#print axioms Forecast.record_error
#print axioms Forecast.two_records
#print axioms Forecast.one_record
#print axioms Forecast.antipodal

