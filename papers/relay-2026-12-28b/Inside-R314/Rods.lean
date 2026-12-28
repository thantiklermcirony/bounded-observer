import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

open MeasureTheory
namespace Rods314
noncomputable section

/- Algebra and integral comparison only. The physical response formula,
the moment data and the integration-by-parts identity are hypotheses. -/

def mixed (e J K M : ℝ) : ℝ := e/24 + J/8 - (K+10*M)/16

theorem reduction (e J K M U Z : ℝ)
    (hM : 5*M = J-Z/4) (hU : 2*e/3-K = U) :
    mixed e J K M = U/16 + Z/32 := by
  unfold mixed
  linarith

theorem obstruction (e J K M U Z : ℝ)
    (hM : 5*M = J-Z/4) (hU : 2*e/3-K = U) (hp : 0 < U) (hz : 0 ≤ Z) :
    0 < mixed e J K M := by
  rw [reduction e J K M U Z hM hU]
  positivity

/-- The pointwise decomposition of the two nonnegative contributions. -/
theorem point_split (v r u : ℝ) (hu : 0 < u) :
    v^2*r/(16*u^3)*(1 + r/(2*u^2)) =
      (v^2*r/u^3)/16 + (v^2*r^2/u^5)/32 := by
  field_simp
  ring

theorem point_nonnegative (v r u : ℝ) (hr : 0 ≤ r) (hu : 0 < u) :
    0 ≤ v^2*r/(16*u^3)*(1 + r/(2*u^2)) := by
  positivity

theorem point_positive (v r u : ℝ) (hv : v ≠ 0) (hr : 0 < r) (hu : 0 < u) :
    0 < v^2*r/(16*u^3)*(1 + r/(2*u^2)) := by
  positivity

theorem moment_difference (v r u : ℝ) (hu : 0 < u) (hs : u^2 = v^2+r) :
    r/u - r^2/u^3 = v^2*r/u^3 := by
  field_simp
  rw [hs]
  ring

/-- Centered polarization extracts the full xy coefficient. -/
def polar (F : ℝ → ℝ → ℝ) : ℝ :=
  (F 1 1 - F 1 (-1) - F (-1) 1 + F (-1) (-1))/4

theorem polar_quadratic (a b c : ℝ) :
    polar (fun x y => a*x^2 + b*x*y + c*y^2) = b := by
  unfold polar
  ring

/-- Even arbitrary separate corrections cancel in the mixed response. -/
theorem polar_separate (F : ℝ → ℝ → ℝ) (f g : ℝ → ℝ) :
    polar (fun x y => F x y + f x + g y) = polar F := by
  unfold polar
  ring

theorem diagonal_correction (F : ℝ → ℝ → ℝ) (a c : ℝ) :
    polar (fun x y => F x y + a*x^2 + c*y^2) = polar F :=
  polar_separate F (fun x => a*x^2) (fun y => c*y^2)

section Average
variable {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) (v r u : Ω → ℝ)

/-- Reduce the first moment identity using the assumed dispersion and
the mean of r/u. The exceptional zero mode may have measure zero. -/
theorem average_difference (e : ℝ)
    (hu : ∀ᵐ x ∂μ, 0 < u x) (hs : ∀ᵐ x ∂μ, (u x)^2 = (v x)^2+r x)
    (hi : Integrable (fun x => r x/u x) μ)
    (hk : Integrable (fun x => (r x)^2/(u x)^3) μ)
    (he : (∫ x, r x/u x ∂μ) = 2*e/3) :
    2*e/3 - (∫ x, (r x)^2/(u x)^3 ∂μ) = ∫ x, (v x)^2*r x/(u x)^3 ∂μ := by
  rw [← he, ← integral_sub hi hk]
  refine integral_congr_ae ?_
  filter_upwards [hu, hs] with x hx hsx
  exact moment_difference _ _ _ hx hsx

/-- A positive lower bound using only an energy ceiling and one moment. -/
theorem average_lower
    (hr : ∀ᵐ x ∂μ, 0 ≤ r x)
    (hu : ∀ᵐ x ∂μ, 0 < u x ∧ u x ≤ Real.sqrt 12)
    (hi : Integrable (fun x => (v x)^2*r x) μ)
    (hj : Integrable (fun x => (v x)^2*r x/(u x)^3) μ)
    (h8 : (∫ x, (v x)^2*r x ∂μ) = 8) :
    8/(Real.sqrt 12)^3 ≤ ∫ x, (v x)^2*r x/(u x)^3 ∂μ := by
  rw [← h8, ← integral_div]
  refine integral_mono_ae (hi.div_const _) hj ?_
  filter_upwards [hr, hu] with x hx hux
  exact div_le_div_of_nonneg_left (mul_nonneg (sq_nonneg (v x)) hx)
    (pow_pos hux.1 3) (pow_le_pow_left₀ hux.1.le hux.2 3)

theorem average_second_nonnegative (hu : ∀ᵐ x ∂μ, 0 < u x) :
    0 ≤ ∫ x, (v x)^2*(r x)^2/(u x)^5 ∂μ := by
  apply integral_nonneg_of_ae
  filter_upwards [hu] with x hx
  exact div_nonneg (mul_nonneg (sq_nonneg _) (sq_nonneg _)) (pow_pos hx 5).le

end Average

theorem quantitative (e J K M U Z : ℝ)
    (hM : 5*M = J-Z/4) (hU : 2*e/3-K = U)
    (hp : 8/(Real.sqrt 12)^3 ≤ U) (hz : 0 ≤ Z) :
    1/(2*(Real.sqrt 12)^3) ≤ mixed e J K M := by
  rw [reduction e J K M U Z hM hU]
  calc
    _ = (8/(Real.sqrt 12)^3)/16 := by
      have ht : 0 < Real.sqrt 12 := by positivity
      field_simp
      ring
    _ ≤ _ := by linarith

/-- Combine the comparisons with the assumed shear moment identity.
The input hM is where the integration-by-parts argument is needed. -/
theorem integrated_lower {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω)
    (v r u : Ω → ℝ) (e J M : ℝ)
    (hr : ∀ᵐ x ∂μ, 0 ≤ r x)
    (hu : ∀ᵐ x ∂μ, 0 < u x ∧ u x ≤ Real.sqrt 12)
    (hs : ∀ᵐ x ∂μ, (u x)^2 = (v x)^2+r x)
    (hi : Integrable (fun x => r x/u x) μ)
    (hk : Integrable (fun x => (r x)^2/(u x)^3) μ)
    (hj : Integrable (fun x => (v x)^2*r x) μ)
    (he : (∫ x, r x/u x ∂μ) = 2*e/3)
    (h8 : (∫ x, (v x)^2*r x ∂μ) = 8)
    (hM : 5*M = J-(∫ x, (v x)^2*(r x)^2/(u x)^5 ∂μ)/4) :
    1/(2*(Real.sqrt 12)^3) ≤ mixed e J (∫ x, (r x)^2/(u x)^3 ∂μ) M := by
  have pos : ∀ᵐ x ∂μ, 0 < u x := hu.mono fun _ h => h.1
  have hU : Integrable (fun x => (v x)^2*r x/(u x)^3) μ := by
    refine (hi.sub hk).congr ?_
    filter_upwards [pos, hs] with x hx hsx
    exact moment_difference _ _ _ hx hsx
  exact quantitative _ _ _ _ _ _ hM (average_difference μ v r u e pos hs hi hk he)
    (average_lower μ v r u hr hu hj hU h8) (average_second_nonnegative μ v r u pos)

end

#print axioms reduction
#print axioms obstruction
#print axioms point_split
#print axioms point_nonnegative
#print axioms point_positive
#print axioms moment_difference
#print axioms polar_quadratic
#print axioms polar_separate
#print axioms diagonal_correction
#print axioms average_difference
#print axioms average_lower
#print axioms average_second_nonnegative
#print axioms quantitative
#print axioms integrated_lower

end Rods314
