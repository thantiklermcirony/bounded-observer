import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-!
A fixed proper longitudinal aperture of length L may span a nonconstant
metric factor. Bounds on that factor suffice for both threshold limits.
The geometric bounds and the detector model remain hypotheses.
-/
noncomputable section
open Filter
open scoped Topology
namespace ApertureLength

/-- A proper length trapped between two rescalings of a coordinate width
gives upper and lower bounds for the logarithm of the reciprocal width. -/
theorem width_bounds {w L lo hi : ℝ} (hw : 0 < w) (hL : 0 < L)
    (hl : Real.exp lo * w ≤ L) (hh : L ≤ Real.exp hi * w) :
    lo - Real.log L ≤ Real.log (1/w) ∧ Real.log (1/w) ≤ hi - Real.log L := by
  have h₁ := Real.log_le_log (mul_pos (Real.exp_pos lo) hw) hl
  have h₂ := Real.log_le_log hL hh
  rw [Real.log_mul (Real.exp_pos lo).ne' hw.ne', Real.log_exp] at h₁
  rw [Real.log_mul (Real.exp_pos hi).ne' hw.ne', Real.log_exp] at h₂
  rw [one_div, Real.log_inv]
  constructor <;> linarith

/-- Uniform control on a whole aperture transfers the growth coefficient
of the metric exponent to the log of the reciprocal width at any diverging scale. -/
theorem width_rate {w lo hi scale : ℝ → ℝ} {L a : ℝ}
    (hL : 0 < L) (hs : Tendsto scale atTop atTop)
    (hw : ∀ᶠ t in atTop, 0 < w t ∧ Real.exp (lo t) * w t ≤ L ∧ L ≤ Real.exp (hi t) * w t)
    (hl : Tendsto (fun t => lo t / scale t) atTop (𝓝 a))
    (hh : Tendsto (fun t => hi t / scale t) atTop (𝓝 a)) :
    Tendsto (fun t => Real.log (1/w t) / scale t) atTop (𝓝 a) := by
  have hc : Tendsto (fun t => Real.log L / scale t) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop hs
  have lower := hl.sub hc
  have upper := hh.sub hc
  rw [sub_zero] at lower upper
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' lower upper ?_ ?_
  · filter_upwards [hw, hs.eventually (eventually_gt_atTop 0)] with t h ht
    rw [← sub_div]
    exact div_le_div_of_nonneg_right (width_bounds h.1 hL h.2.1 h.2.2).1 ht.le
  · filter_upwards [hw, hs.eventually (eventually_gt_atTop 0)] with t h ht
    rw [← sub_div]
    exact div_le_div_of_nonneg_right (width_bounds h.1 hL h.2.1 h.2.2).2 ht.le

/-- The squared log divided by time tends to zero through positive values. -/
theorem log_sq_over_time {T : ℝ} (hT : 0 < T) :
    Tendsto (fun t : ℝ => Real.log (t/T)^2 / t) atTop (𝓝[>] 0) := by
  have ht : Tendsto (fun t : ℝ => t/T) atTop atTop := tendsto_id.atTop_div_const hT
  refine tendsto_nhdsWithin_iff.mpr ⟨?_, ?_⟩
  · refine ((Real.tendsto_pow_log_div_mul_add_atTop T 0 2 hT.ne').comp ht).congr' ?_
    filter_upwards with t
    simp [mul_div_cancel₀ _ hT.ne']
  · filter_upwards [eventually_gt_atTop T] with t h
    exact div_pos (pow_pos (Real.log_pos ((one_lt_div hT).mpr h)) 2) (hT.trans h)

/-- Any finite linear growth coefficient gives a vanishing ratio. -/
theorem linear {T a : ℝ} {w : ℝ → ℝ} (hT : 0 < T)
    (h : Tendsto (fun t => Real.log (1/w t) / t) atTop (𝓝 a)) :
    Tendsto (fun t => Real.log (1/w t) / (t * Real.log (t/T)^2)) atTop (𝓝 0) := by
  have ht : Tendsto (fun t : ℝ => t/T) atTop atTop := tendsto_id.atTop_div_const hT
  have hs : Tendsto (fun t => Real.log (t/T)^2) atTop atTop :=
    (tendsto_pow_atTop (by decide : (2:ℕ) ≠ 0)).comp (Real.tendsto_log_atTop.comp ht)
  simpa only [div_div] using h.div_atTop hs

/-- Any strictly positive quadratic coefficient gives divergence. -/
theorem quadratic {T a : ℝ} {w : ℝ → ℝ} (hT : 0 < T) (ha : 0 < a)
    (h : Tendsto (fun t => Real.log (1/w t) / t^2) atTop (𝓝 a)) :
    Tendsto (fun t => Real.log (1/w t) / (t * Real.log (t/T)^2)) atTop atTop := by
  refine (h.pos_mul_atTop ha (log_sq_over_time hT).inv_tendsto_nhdsGT_zero).congr' ?_
  filter_upwards [eventually_gt_atTop T] with t ht
  have hp := hT.trans ht
  have hl := Real.log_pos ((one_lt_div hT).mpr ht)
  simp only [Pi.inv_apply]
  field_simp

/-- At fixed proper length, two uniform metric envelopes with leading
coefficient 1/4 suffice for the wound-marker threshold. -/
theorem wound {T L : ℝ} {w lo hi : ℝ → ℝ} (hT : 0 < T) (hL : 0 < L)
    (hw : ∀ᶠ t in atTop, 0 < w t ∧ Real.exp (lo t) * w t ≤ L ∧ L ≤ Real.exp (hi t) * w t)
    (hl : Tendsto (fun t => lo t / t^2) atTop (𝓝 (1/4)))
    (hh : Tendsto (fun t => hi t / t^2) atTop (𝓝 (1/4))) :
    Tendsto (fun t => Real.log (1/w t) / (t * Real.log (t/T)^2)) atTop atTop := by
  exact quadratic hT (by norm_num : (0:ℝ) < 1/4)
    (width_rate hL (tendsto_pow_atTop (by decide : (2:ℕ) ≠ 0)) hw hl hh)

#print axioms width_bounds
#print axioms width_rate
#print axioms log_sq_over_time
#print axioms linear
#print axioms quadratic
#print axioms wound
end ApertureLength
