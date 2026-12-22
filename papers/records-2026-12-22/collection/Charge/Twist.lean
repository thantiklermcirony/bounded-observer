import Mathlib.Analysis.SpecialFunctions.Arsinh
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
The exponential comparison is an input. The logarithmic floor and the
optimal twist follow from scalar inequalities.
-/

namespace Twist

noncomputable def profile (K Q h : ℝ) : ℝ := h * Q - K * (Real.cosh h - 1)

/-- The logarithmic bound requires positivity only of the two eigenvalues. -/
theorem energy_floor {v s h K Q : ℝ} (hv : 0 < v) (hs : 0 < s)
    (bound : Real.exp (h * Q) * s ≤ Real.exp (K * (Real.cosh h - 1)) * v) :
    profile K Q h ≤ Real.log (v / s) := by
  rw [profile, Real.le_log_iff_exp_le (div_pos hv hs), Real.exp_sub,
    div_le_div_iff₀ (Real.exp_pos _) hs, mul_comm v]
  exact bound

/-- The two endpoint derivatives strictly bracket the secant slope. -/
theorem secant {a b : ℝ} (hab : a < b) :
    Real.sinh a * (b - a) < Real.cosh b - Real.cosh a ∧
    Real.cosh b - Real.cosh a < Real.sinh b * (b - a) := by
  obtain ⟨c, hc, eq⟩ := exists_hasDerivAt_eq_slope Real.cosh Real.sinh hab
    Real.continuous_cosh.continuousOn (fun x _ => Real.hasDerivAt_cosh x)
  have hd := sub_pos.mpr hab
  rw [← (eq_div_iff hd.ne').mp eq]
  exact ⟨mul_lt_mul_of_pos_right (Real.sinh_lt_sinh.mpr hc.1) hd,
    mul_lt_mul_of_pos_right (Real.sinh_lt_sinh.mpr hc.2) hd⟩

/-- Any solution of K sinh(h) = Q is the unique global maximizer. -/
theorem strict_max {K Q h : ℝ} (hK : 0 < K) (critical : K * Real.sinh h = Q)
    {t : ℝ} (ne : t ≠ h) : profile K Q t < profile K Q h := by
  unfold profile
  rw [← critical]
  rcases lt_or_gt_of_ne ne with ht | ht
  · linarith only [mul_lt_mul_of_pos_left (secant ht).2 hK]
  · linarith only [mul_lt_mul_of_pos_left (secant ht).1 hK]

theorem maximizer {K Q : ℝ} (hK : 0 < K) (hQ : 0 < Q) :
    0 < Real.arsinh (Q / K) ∧
    ∀ t : ℝ, t ≠ Real.arsinh (Q / K) →
      profile K Q t < profile K Q (Real.arsinh (Q / K)) := by
  refine ⟨Real.arsinh_pos_iff.mpr (div_pos hQ hK), fun _ ne => strict_max hK ?_ ne⟩
  rw [Real.sinh_arsinh, mul_div_cancel₀ _ hK.ne']

/-- Optimizing over admissible nonnegative twists gives a strictly positive floor. -/
theorem optimized {v s K Q : ℝ} (hv : 0 < v) (hs : 0 < s)
    (hK : 0 < K) (hQ : 0 < Q)
    (bound : ∀ h : ℝ, 0 ≤ h →
      Real.exp (h * Q) * s ≤ Real.exp (K * (Real.cosh h - 1)) * v) :
    0 < Real.arsinh (Q / K) * Q - K * (Real.sqrt (1 + (Q / K) ^ 2) - 1) ∧
    Real.arsinh (Q / K) * Q - K * (Real.sqrt (1 + (Q / K) ^ 2) - 1) ≤
      Real.log (v / s) := by
  obtain ⟨pos, best⟩ := maximizer hK hQ
  have h := best 0 pos.ne
  have floorBound := energy_floor hv hs (bound _ pos.le)
  simpa [profile, Real.cosh_arsinh] using And.intro h floorBound

end Twist

#print axioms Twist.energy_floor
#print axioms Twist.secant
#print axioms Twist.strict_max
#print axioms Twist.maximizer
#print axioms Twist.optimized
