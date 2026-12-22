import Mathlib.Analysis.Convex.SpecificFunctions.Deriv
import Mathlib.Analysis.Convex.Slope
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
A global quadratic minorant for cosine. The proof actually works
for every tangent point between 0 and π, with no bound on the probe.
-/

namespace Tangent
open Real
noncomputable section

/-- Strict concavity of sine orders its secants from the origin. -/
theorem secant {a b : ℝ} (ha : 0 < a) (hab : a < b) (hb : b ≤ π) :
    sin b * a < sin a * b := by
  have h := strictConcaveOn_sin_Icc.secant_strict_mono
    (a := 0) (x := a) (y := b) ⟨le_rfl, pi_pos.le⟩
    ⟨ha.le, hab.le.trans hb⟩ ⟨(ha.trans hab).le, hb⟩ ha.ne' (ha.trans hab).ne' hab
  rw [sin_zero, sub_zero, sub_zero, sub_zero, sub_zero] at h
  exact (div_lt_div_iff₀ (ha.trans hab) ha).mp h

def profile (u x : ℝ) := 2*u*cos x + sin u * x^2

theorem profile_min {u x : ℝ} (hu : 0 < u) (hp : u ≤ π) (hx : 0 ≤ x)
    (hxp : x ≤ π) : profile u u ≤ profile u x := by
  have hd (y : ℝ) : HasDerivAt (profile u) (2*(sin u*y-sin y*u)) y := by
    unfold profile
    convert ((Real.hasDerivAt_cos y).const_mul (2*u)).add
      (((hasDerivAt_id' y).pow 2).const_mul (sin u)) using 1
    ring
  have hc : Continuous (profile u) := continuous_iff_continuousAt.mpr
    fun y => (hd y).continuousAt
  rcases lt_trichotomy x u with h|h|h
  · obtain ⟨y, hy, eq⟩ := exists_hasDerivAt_eq_slope (profile u)
      (fun t => 2*(sin u*t-sin t*u)) h hc.continuousOn (fun t _ => hd t)
    have hs := secant (hx.trans_lt hy.1) hy.2 hp
    have hn : 2*(sin u*y-sin y*u) ≤ 0 := by linarith only [hs]
    rw [← sub_nonpos, ← (eq_div_iff (sub_pos.mpr h).ne').mp eq]
    exact mul_nonpos_of_nonpos_of_nonneg hn (sub_nonneg.mpr h.le)
  · rw [h]
  · obtain ⟨y, hy, eq⟩ := exists_hasDerivAt_eq_slope (profile u)
      (fun t => 2*(sin u*t-sin t*u)) h hc.continuousOn (fun t _ => hd t)
    have hs := secant hu hy.1 (hy.2.le.trans hxp)
    have hn : 0 ≤ 2*(sin u*y-sin y*u) := by linarith only [hs]
    rw [← sub_nonneg, ← (eq_div_iff (sub_pos.mpr h).ne').mp eq]
    exact mul_nonneg hn (sub_nonneg.mpr h.le)

/-- Outside [-π,π], cosine is at least its value at π and the
quadratic term is at least its value there as well. -/
theorem global_min {u : ℝ} (hu : 0 < u) (hp : u ≤ π) (z : ℝ) :
    profile u u ≤ profile u z := by
  rcases le_total |z| π with h|h
  · simpa only [profile, cos_abs, sq_abs] using profile_min hu hp (abs_nonneg z) h
  refine (profile_min hu hp pi_pos.le le_rfl).trans ?_
  unfold profile
  rw [cos_pi]
  apply add_le_add
  · exact mul_le_mul_of_nonneg_left (neg_one_le_cos z) (by linarith only [hu])
  · have hs := pow_le_pow_left₀ pi_pos.le h 2
    rw [sq_abs] at hs
    exact mul_le_mul_of_nonneg_left hs (sin_nonneg_of_nonneg_of_le_pi hu.le hp)

/-- Tangent to t ↦ cos(√t) at t = u², evaluated at t = z². -/
theorem cos_tangent {u : ℝ} (hu : 0 < u) (hp : u ≤ π) (z : ℝ) :
    cos u + sin u / (2*u) * (u^2-z^2) ≤ cos z := by
  have h := global_min hu hp z
  unfold profile at h
  rw [← le_sub_iff_add_le', div_mul_eq_mul_div, div_le_iff₀ (by linarith only [hu] : 0 < 2*u)]
  linarith only [h]

/-- A finite probability law needs only a second moment bound. -/
theorem weighted {u : ℝ} (hu : 0 < u) (hp : u ≤ π) {ι : Type*}
    (s : Finset ι) (w z : ι → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i)
    (norm : ∑ i ∈ s, w i = 1) (moment : ∑ i ∈ s, w i * (z i)^2 ≤ u^2) :
    cos u ≤ ∑ i ∈ s, w i * cos (z i) := by
  have hcoef := div_nonneg (sin_nonneg_of_nonneg_of_le_pi hu.le hp)
    (show 0 ≤ 2*u by linarith only [hu])
  calc
    cos u ≤ cos u + sin u / (2*u) * (u^2 - ∑ i ∈ s, w i * (z i)^2) :=
      le_add_of_nonneg_right (mul_nonneg hcoef (sub_nonneg.mpr moment))
    _ = ∑ i ∈ s, w i * (cos u + sin u / (2*u) * (u^2 - (z i)^2)) := by
      conv_rhs =>
        arg 2
        ext i
        rw [mul_add, mul_left_comm (w i), mul_sub]
      rw [Finset.sum_add_distrib, ← Finset.sum_mul, ← Finset.mul_sum,
        Finset.sum_sub_distrib, ← Finset.sum_mul, norm, one_mul, one_mul]
    _ ≤ _ := Finset.sum_le_sum fun i hi =>
      mul_le_mul_of_nonneg_left (cos_tangent hu hp _) (hw i hi)

end
end Tangent

#print axioms Tangent.secant
#print axioms Tangent.profile_min
#print axioms Tangent.global_min
#print axioms Tangent.cos_tangent
#print axioms Tangent.weighted

