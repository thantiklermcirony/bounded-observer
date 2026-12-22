import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
Forecast transfer and the dynamics of a reversible meter reading.
The expansion envelope, calibration and equations of motion are hypotheses.
All rate comparisons are at the same value of the integration coordinate.
-/

open Set MeasureTheory

namespace Forecast

/-- Elapsed time on a common interval in scale (weight 1/y) or log scale (weight 1). -/
noncomputable def elapsed (w H : ℝ → ℝ) (s t : ℝ) : ℝ := ∫ u in s..t, w u / H u

/-- The pointwise expansion envelope controls both sides of the elapsed-time ratio. -/
theorem elapsed_bounds {w D H : ℝ → ℝ} {s t δ : ℝ} (hst : s ≤ t)
    (hδ : 0 ≤ δ) (hδ' : δ < 1)
    (cw : ContinuousOn w (Icc s t)) (cD : ContinuousOn D (Icc s t))
    (cH : ContinuousOn H (Icc s t)) (hw : ∀ u ∈ Icc s t, 0 ≤ w u)
    (hD : ∀ u ∈ Icc s t, 0 < D u)
    (env : ∀ u ∈ Icc s t, (1 - δ) * D u ≤ H u ∧ H u ≤ (1 + δ) * D u) :
    elapsed w D s t / (1 + δ) ≤ elapsed w H s t ∧
    elapsed w H s t ≤ elapsed w D s t / (1 - δ) := by
  have lo : 0 < 1 - δ := sub_pos.mpr hδ'
  have hi : 0 < 1 + δ := by positivity
  have hH : ∀ u ∈ Icc s t, 0 < H u :=
    fun u hu => (mul_pos lo (hD u hu)).trans_le (env u hu).1
  have iD : IntervalIntegrable (fun u => w u / D u) volume s t := by
    apply ContinuousOn.intervalIntegrable
    rw [uIcc_of_le hst]
    exact cw.div cD (fun u hu => (hD u hu).ne')
  have iH : IntervalIntegrable (fun u => w u / H u) volume s t := by
    apply ContinuousOn.intervalIntegrable
    rw [uIcc_of_le hst]
    exact cw.div cH (fun u hu => (hH u hu).ne')
  unfold elapsed
  constructor
  · rw [div_le_iff₀ hi, mul_comm, ← intervalIntegral.integral_const_mul]
    apply intervalIntegral.integral_mono_on hst iD (iH.const_mul _)
    intro u hu
    rw [← mul_div_assoc, div_le_div_iff₀ (hD u hu) (hH u hu), mul_comm (1 + δ), mul_assoc]
    exact mul_le_mul_of_nonneg_left (env u hu).2 (hw u hu)
  · rw [le_div_iff₀ lo, mul_comm, ← intervalIntegral.integral_const_mul]
    apply intervalIntegral.integral_mono_on hst (iH.const_mul _) iD
    intro u hu
    rw [← mul_div_assoc, div_le_div_iff₀ (hH u hu) (hD u hu), mul_comm (1 - δ), mul_assoc]
    exact mul_le_mul_of_nonneg_left (env u hu).1 (hw u hu)

/-- A normalized calibration for U = D p and K = D T transfers to the true time J.
Here D denotes just the positive reference rate at readout. -/
theorem forecast_bounds {D p T J lo hi δ : ℝ} (hD : 0 < D) (hT : 0 < T)
    (hl : 0 ≤ lo) (hδ : 0 ≤ δ) (hδ' : δ < 1)
    (cal : lo ≤ D * p / (D * T) ∧ D * p / (D * T) ≤ hi)
    (time : T / (1 + δ) ≤ J ∧ J ≤ T / (1 - δ)) :
    lo * (1 - δ) ≤ p / J ∧ p / J ≤ hi * (1 + δ) := by
  rw [mul_div_mul_left _ _ hD.ne'] at cal
  have plus : 0 < 1 + δ := by positivity
  have hJ := (div_pos hT plus).trans_le time.1
  have hlo := (le_div_iff₀ (sub_pos.mpr hδ')).mp time.2
  have hhi := (div_le_iff₀ plus).mp time.1
  have hh := hl.trans (cal.1.trans cal.2)
  constructor
  · rw [le_div_iff₀ hJ, mul_assoc, mul_comm (1 - δ)]
    exact (mul_le_mul_of_nonneg_left hlo hl).trans ((le_div_iff₀ hT).mp cal.1)
  · rw [div_le_iff₀ hJ, mul_assoc, mul_comm (1 + δ)]
    exact ((div_le_iff₀ hT).mp cal.2).trans (mul_le_mul_of_nonneg_left hhi hh)

/-- Reversing the reading at fixed coordinate preserves the meter energy but
predicts a negative duration for every positive true duration. -/
theorem reverse_reading {p J : ℝ} (β W : ℝ) (hp : 0 < p) (hJ : 0 < J) :
    β ^ 2 * ((-p) ^ 2 / 2 + W) = β ^ 2 * (p ^ 2 / 2 + W) ∧
    -p / J < 0 ∧ 1 < |(-p / J) - 1| := by
  have hr := div_neg_of_neg_of_pos (neg_neg_of_pos hp) hJ
  refine ⟨by ring, hr, ?_⟩
  rw [abs_of_neg (by linarith : -p / J - 1 < 0)]
  linarith

/-- Exact cancellation of the dilution term, with a strictly positive derivative
when both the scale and the drive are positive. -/
theorem meter_derivative {a p : ℝ → ℝ} {t H f : ℝ}
    (ha : HasDerivAt a (H * a t) t) (hp : HasDerivAt p (f - 3 * H * p t) t) :
    HasDerivAt (fun u => a u ^ 3 * p u) (a t ^ 3 * f) t ∧
    (0 < a t → 0 < f → 0 < a t ^ 3 * f) := by
  constructor
  · convert (ha.pow 3).mul hp using 1
    simp only [Pi.pow_apply]
    ring
  · exact fun h hf => mul_pos (pow_pos h _) hf

/-- Total drive, weighted by the physical volume, equals the change of the
volume-weighted reading. No monotonicity of a or f is required. -/
theorem meter_impulse {a p H f : ℝ → ℝ} {s t : ℝ}
    (ha : ∀ u ∈ uIcc s t, HasDerivAt a (H u * a u) u)
    (hp : ∀ u ∈ uIcc s t, HasDerivAt p (f u - 3 * H u * p u) u)
    (hf : IntervalIntegrable (fun u => a u ^ 3 * f u) volume s t) :
    (∫ u in s..t, a u ^ 3 * f u) = a t ^ 3 * p t - a s ^ 3 * p s :=
  intervalIntegral.integral_eq_sub_of_hasDerivAt (f := fun u => a u ^ 3 * p u)
    (fun u hu => (meter_derivative (ha u hu) (hp u hu)).1) hf

/-- Exact sign-repair criterion. Strictly positive drive can still miss this
threshold before a specified deadline. Sign repair alone does not imply calibration. -/
theorem repair_iff {a p H f : ℝ → ℝ} {s t : ℝ} (ht : 0 < a t)
    (ha : ∀ u ∈ uIcc s t, HasDerivAt a (H u * a u) u)
    (hp : ∀ u ∈ uIcc s t, HasDerivAt p (f u - 3 * H u * p u) u)
    (hf : IntervalIntegrable (fun u => a u ^ 3 * f u) volume s t) :
    0 < p t ↔ -(a s ^ 3 * p s) < ∫ u in s..t, a u ^ 3 * f u := by
  rw [meter_impulse ha hp hf, ← mul_lt_mul_iff_right₀ (pow_pos ht 3), mul_zero]
  constructor <;> intro h <;> linarith

/-- Dilution alone cannot change a reversed reading to zero or a positive reading. -/
theorem dilution_only {a p H : ℝ → ℝ} {s t : ℝ}
    (hs : 0 < a s) (ht : 0 < a t) (rev : p s < 0)
    (ha : ∀ u ∈ uIcc s t, HasDerivAt a (H u * a u) u)
    (hp : ∀ u ∈ uIcc s t, HasDerivAt p (-(3 * H u * p u)) u) :
    a t ^ 3 * p t = a s ^ 3 * p s ∧ p t < 0 := by
  have h := meter_impulse (f := fun _ => 0) (p := p) ha
    (by simpa only [zero_sub] using hp)
    (by simp only [mul_zero]; exact intervalIntegrable_const)
  simp only [mul_zero, intervalIntegral.integral_zero] at h
  have eq := sub_eq_zero.mp h.symm
  refine ⟨eq, neg_of_mul_neg_right (a := a t ^ 3) ?_ (pow_pos ht 3).le⟩
  rw [eq]
  exact mul_neg_of_pos_of_neg (pow_pos hs 3) rev

/-- Variation of constants for a scalar linear equation with supplied integrating
factor m. The bounds L and U may vary throughout the step. -/
theorem scalar_enclosure {m y b F L U : ℝ → ℝ} {s t : ℝ} (hst : s ≤ t)
    (hm : ∀ u ∈ uIcc s t, HasDerivAt m (b u * m u) u)
    (hy : ∀ u ∈ uIcc s t, HasDerivAt y (F u - b u * y u) u)
    (pos : ∀ u ∈ Icc s t, 0 < m u)
    (box : ∀ u ∈ Icc s t, L u ≤ F u ∧ F u ≤ U u)
    (iL : IntervalIntegrable (fun u => m u * L u) volume s t)
    (iF : IntervalIntegrable (fun u => m u * F u) volume s t)
    (iU : IntervalIntegrable (fun u => m u * U u) volume s t) :
    (m s * y s + ∫ u in s..t, m u * L u) / m t ≤ y t ∧
    y t ≤ (m s * y s + ∫ u in s..t, m u * U u) / m t := by
  have h : (∫ u in s..t, m u * F u) = m t * y t - m s * y s := by
    apply intervalIntegral.integral_eq_sub_of_hasDerivAt (f := fun u => m u * y u) _ iF
    intro u hu
    convert (hm u hu).mul (hy u hu) using 1
    ring
  have lo := intervalIntegral.integral_mono_on hst iL iF
    (fun u hu => mul_le_mul_of_nonneg_left (box u hu).1 (pos u hu).le)
  have hi := intervalIntegral.integral_mono_on hst iF iU
    (fun u hu => mul_le_mul_of_nonneg_left (box u hu).2 (pos u hu).le)
  rw [h] at lo hi
  have mt := pos t ⟨hst, le_rfl⟩
  rw [div_le_iff₀ mt, le_div_iff₀ mt, mul_comm (y t)]
  constructor <;> linarith

end Forecast

#print axioms Forecast.elapsed_bounds
#print axioms Forecast.forecast_bounds
#print axioms Forecast.reverse_reading
#print axioms Forecast.meter_derivative
#print axioms Forecast.meter_impulse
#print axioms Forecast.repair_iff
#print axioms Forecast.dilution_only
#print axioms Forecast.scalar_enclosure
