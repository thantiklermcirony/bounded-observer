import Mathlib.MeasureTheory.Measure.Map
import Mathlib.Tactic.Linarith

/-!
Records use only a restricted state. Equality of restricted laws is a
premise. The covariance statements below concern second moments alone.
The separation function does not require a particular spatial geometry.
-/

namespace Domain

open MeasureTheory

section Records

variable {X Y R : Type*} [MeasurableSpace X] [MeasurableSpace Y] [MeasurableSpace R]
    (μ ν : Measure X) (r : X → Y) (h : Y → R) (H : X → R)

/-- R may represent an entire joint record. -/
theorem record_law (hr : Measurable r) (hh : Measurable h) (hf : H = h ∘ r)
    (he : μ.map r = ν.map r) : μ.map H = ν.map H := by
  rw [hf, ← Measure.map_map hh hr, ← Measure.map_map hh hr, he]

theorem event_law (hr : Measurable r) (hh : Measurable h) (hf : H = h ∘ r)
    (he : μ.map r = ν.map r) (B : Set R) (hb : MeasurableSet B) :
    μ (H ⁻¹' B) = ν (H ⁻¹' B) := by
  have hm : Measurable H := hf.symm ▸ hh.comp hr
  rw [← Measure.map_apply hm hb, ← Measure.map_apply hm hb, record_law μ ν r h H hr hh hf he]

end Records

section Region

variable {Ω ι : Type*} (D : Set Ω) (ρ : Ω → Ω → ℝ) (d : ℝ)
    (C C' : ℝ → ℝ) (s : Finset ι) (x : ι → Ω)

/-- Every finite weighted sum of accessible covariance entries agrees. -/
theorem weighted_entries (hd : ∀ p ∈ D, ∀ q ∈ D, ρ p q ∈ Set.Icc 0 d)
    (hc : ∀ t ∈ Set.Icc 0 d, C t = C' t) (hx : ∀ i ∈ s, x i ∈ D) (w : ι → ι → ℝ) :
    (∑ i ∈ s, ∑ j ∈ s, w i j * C (ρ (x i) (x j))) =
    (∑ i ∈ s, ∑ j ∈ s, w i j * C' (ρ (x i) (x j))) := by
  refine Finset.sum_congr rfl fun i hi => Finset.sum_congr rfl fun j hj => ?_
  rw [hc _ (hd _ (hx i hi) _ (hx j hj))]

theorem quadratic_form (hd : ∀ p ∈ D, ∀ q ∈ D, ρ p q ∈ Set.Icc 0 d)
    (hc : ∀ t ∈ Set.Icc 0 d, C t = C' t) (hx : ∀ i ∈ s, x i ∈ D) (a : ι → ℝ) :
    (∑ i ∈ s, ∑ j ∈ s, a i * a j * C (ρ (x i) (x j))) =
    (∑ i ∈ s, ∑ j ∈ s, a i * a j * C' (ρ (x i) (x j))) :=
  weighted_entries D ρ d C C' s x hd hc hx (fun i j => a i * a j)

end Region

/-- A uniform positive margin with the stated decimal coefficients. -/
theorem positive_margin (A u v w : ℝ) (ha : 0 < A)
    (hu : |u| ≤ 1.01) (hv : |v| ≤ 1.01) (hw : |w| ≤ 1.01) :
    0.15 * A < A * (1 - 0.108 * u - 0.498 * v - 0.228 * w) := by
  rw [mul_comm 0.15]
  apply mul_lt_mul_of_pos_left _ ha
  linarith only [(abs_le.mp hu).2, (abs_le.mp hv).2, (abs_le.mp hw).2]

end Domain

#print axioms Domain.record_law
#print axioms Domain.event_law
#print axioms Domain.weighted_entries
#print axioms Domain.quadratic_form
#print axioms Domain.positive_margin
