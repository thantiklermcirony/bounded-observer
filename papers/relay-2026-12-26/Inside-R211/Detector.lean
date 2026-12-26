import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

namespace Detector211
noncomputable section
open MeasureTheory

-- One F-to-B displacement. Either sign of the axial coordinate is allowed.
structure Pair where
  u : ℝ
  v : ℝ
  w : ℝ
  t : ℝ
  axial_lo : 99/100 ≤ |u|
  axial_hi : |u| ≤ 101/100
  transverse : v^2 + w^2 ≤ 1/10000
  time : |t| ≤ 1/100

def D1 (a : Pair) := a.u^2 + a.v^2 + a.w^2 / 4 - a.t^2
def D3 (a : Pair) := a.u^2 / 4 + a.v^2 + a.w^2 - a.t^2

def first (a b : Pair) := 1 / (D1 a * D1 b)^2
def third (a b : Pair) := 1 / (D3 a * D3 b)^2

theorem coordinate_bounds (a : Pair) :
    (99/100 : ℝ)^2 ≤ a.u^2 ∧ a.u^2 ≤ (101/100 : ℝ)^2 ∧ a.t^2 ≤ (1/100 : ℝ)^2 := by
  have h₁ := pow_le_pow_left₀ (by norm_num : (0 : ℝ) ≤ 99/100) a.axial_lo 2
  have h₂ := pow_le_pow_left₀ (abs_nonneg _) a.axial_hi 2
  have h₃ := pow_le_pow_left₀ (abs_nonneg _) a.time 2
  simpa only [sq_abs] using And.intro h₁ (And.intro h₂ h₃)

theorem denominator_bounds (a : Pair) :
    0.98 ≤ D1 a ∧ 0.244925 ≤ D3 a ∧ D3 a ≤ 0.255125 := by
  obtain ⟨lo, hi, ht⟩ := coordinate_bounds a
  unfold D1 D3
  refine ⟨?_, ?_, ?_⟩ <;>
    linarith [a.transverse, sq_nonneg a.v, sq_nonneg a.w, sq_nonneg a.t]

theorem denominators_positive (a : Pair) : 0 < D1 a ∧ 0 < D3 a := by
  obtain ⟨h, k, _⟩ := denominator_bounds a
  constructor <;> linarith

theorem product_bounds (a b : Pair) :
    (0.98 * 0.98 : ℝ)^2 ≤ (D1 a * D1 b)^2 ∧
    (D3 a * D3 b)^2 ≤ (0.255125 * 0.255125 : ℝ)^2 := by
  obtain ⟨ha, _, ka⟩ := denominator_bounds a
  obtain ⟨hb, _, kb⟩ := denominator_bounds b
  obtain ⟨pa, qa⟩ := denominators_positive a
  obtain ⟨pb, qb⟩ := denominators_positive b
  exact ⟨pow_le_pow_left₀ (by positivity) (mul_le_mul ha hb (by positivity) pa.le) 2,
    pow_le_pow_left₀ (by positivity) (mul_le_mul ka kb qb.le (by positivity)) 2⟩

theorem product_gap (a b : Pair) :
    217 * (D3 a * D3 b)^2 < (D1 a * D1 b)^2 := by
  obtain ⟨h, k⟩ := product_bounds a b
  linarith

theorem readings_positive (a b : Pair) : 0 < first a b ∧ 0 < third a b := by
  obtain ⟨pa, qa⟩ := denominators_positive a
  obtain ⟨pb, qb⟩ := denominators_positive b
  unfold first third
  constructor <;> positivity

-- A uniform additive margin makes strictness survive integration.
theorem reading_margin (a b : Pair) : 217 * first a b + 3/4 ≤ third a b := by
  obtain ⟨h, k⟩ := product_bounds a b
  obtain ⟨_, qa⟩ := denominators_positive a
  obtain ⟨_, qb⟩ := denominators_positive b
  have A := one_div_le_one_div_of_le (by positivity) h
  have B := one_div_le_one_div_of_le (by positivity) k
  unfold first third
  linarith only [A, B]

theorem reading_gap (a b : Pair) : 217 * first a b < third a b := by
  linarith [reading_margin a b]

-- Any finite, nonzero positive smearing measure common to both orientations
-- suffices. In particular the two displacements may share a random centre.
theorem averaged_gap {X : Type*} [MeasurableSpace X] (μ : Measure X) [IsFiniteMeasure μ]
    (pos : 0 < μ.real Set.univ) (a b : X → Pair)
    (h₁ : Integrable (fun x => first (a x) (b x)) μ)
    (h₃ : Integrable (fun x => third (a x) (b x)) μ) :
    217 * (∫ x, first (a x) (b x) ∂μ) < ∫ x, third (a x) (b x) ∂μ := by
  have hf := h₁.const_mul (217 : ℝ)
  have hc : Integrable (fun _ : X => (3/4 : ℝ)) μ := integrable_const _
  have h : (∫ x, 217 * first (a x) (b x) + 3/4 ∂μ) ≤ ∫ x, third (a x) (b x) ∂μ :=
    integral_mono_ae (hf.add hc) h₃ (Filter.Eventually.of_forall fun x =>
      reading_margin (a x) (b x))
  rw [integral_add hf hc, integral_const_mul, integral_const, smul_eq_mul] at h
  linarith only [pos, h]

end
end Detector211

#print axioms Detector211.coordinate_bounds
#print axioms Detector211.denominator_bounds
#print axioms Detector211.denominators_positive
#print axioms Detector211.product_bounds
#print axioms Detector211.product_gap
#print axioms Detector211.readings_positive
#print axioms Detector211.reading_margin
#print axioms Detector211.reading_gap
#print axioms Detector211.averaged_gap
