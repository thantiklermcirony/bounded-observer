import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith

/-! R467. Consequences of charge saturation in a single mode. -/
noncomputable section
namespace Rigidity467
variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem pair_bound (a b : E) (hp : ‖a-b‖ ≤ 1) (hm : ‖a+b‖ ≤ 1) :
    ‖a‖^2 + ‖b‖^2 ≤ 1 := by
  have u := parallelogram_law_with_norm ℝ a b
  have h₁ := norm_nonneg (a+b)
  have h₂ := norm_nonneg (a-b)
  nlinarith

theorem half_turn (a b : E) (hp : ‖a-b‖ ≤ 1) (hm : ‖a+b‖ ≤ 1) :
    ‖(-2 : ℝ) • b‖^2 ≤ 4*(1-‖a‖^2) := by
  rw [norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
  linarith [pair_bound a b hp hm]

theorem saturated (a b : E) (hp : ‖a-b‖ ≤ 1) (hm : ‖a+b‖ ≤ 1)
    (he : ‖a‖ = 1) : b = 0 := by
  have h := pair_bound a b hp hm
  rw [he] at h
  exact norm_eq_zero.mp (by nlinarith [norm_nonneg b])

theorem nearly_saturated (a b : E) (hp : ‖a-b‖ ≤ 1) (hm : ‖a+b‖ ≤ 1)
    (he : 99/100 ≤ ‖a‖^2) : ‖(-2 : ℝ) • b‖^2 ≤ 1/25 := by
  linarith [half_turn a b hp hm, he]

theorem even_response (a b : E) (s t : ℝ) :
    (‖s • a + t • b‖^2 + ‖s • a - t • b‖^2)/2 =
      s^2 * ‖a‖^2 + t^2 * ‖b‖^2 := by
  have h := parallelogram_law_with_norm ℝ (s • a) (t • b)
  rw [norm_smul, norm_smul, Real.norm_eq_abs, Real.norm_eq_abs, mul_pow,
    mul_pow, sq_abs, sq_abs] at h
  linarith

theorem contrast (q z s c : ℝ) :
    (s^2*q + (-c-1)^2*z) - (s^2*q + (c-1)^2*z) = c*(4*z) := by ring

theorem coin_bound (p q r c : ℝ) (hr : 0 ≤ r) (hc : 7/10 ≤ c)
    (h : q-p = c*r) : (10*p+10*(1-q)+7*r)/27 ≤ 10/27 := by
  nlinarith

end Rigidity467

#print axioms Rigidity467.pair_bound
#print axioms Rigidity467.half_turn
#print axioms Rigidity467.saturated
#print axioms Rigidity467.nearly_saturated
#print axioms Rigidity467.even_response
#print axioms Rigidity467.contrast
#print axioms Rigidity467.coin_bound
