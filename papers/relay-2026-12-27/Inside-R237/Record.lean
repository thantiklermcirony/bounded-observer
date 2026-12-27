import Mathlib.Analysis.InnerProductSpace.Projection.Basic
import Mathlib.Analysis.Convex.Deriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FinCases
import Mathlib.Algebra.BigOperators.Fin

namespace Record237
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000



open scoped RealInnerProductSpace

/- One record has two optimal descriptions. The squared length of the projected
mean difference is both the least norm cost of matching the accessible means
and the best possible squared signal per variance. -/
section Records
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable (K : Submodule ℝ E) [K.HasOrthogonalProjection] (d : E)

theorem same_record (u : E) (hu : u ∈ K) :
    ⟪d, u⟫ = ⟪K.starProjection d, u⟫ := by
  have h := K.starProjection_inner_eq_zero d u hu
  rw [inner_sub_left, sub_eq_zero] at h
  exact h

theorem best_signal (u : E) (hu : u ∈ K) :
    ⟪d, u⟫ ^ 2 ≤ ‖K.starProjection d‖ ^ 2 * ‖u‖ ^ 2 := by
  rw [same_record K d u hu, pow_two]
  simpa only [real_inner_self_eq_norm_sq] using
    real_inner_mul_inner_self_le (K.starProjection d) u

theorem optimal_reading :
    ⟪d, K.starProjection d⟫ = ‖K.starProjection d‖ ^ 2 := by
  rw [same_record K d _ (K.starProjection_apply_mem d), real_inner_self_eq_norm_sq]

theorem sharp_constant :
    IsLeast {c : ℝ | 0 ≤ c ∧ ∀ u ∈ K, ⟪d, u⟫ ^ 2 ≤ c * ‖u‖ ^ 2}
      (‖K.starProjection d‖ ^ 2) := by
  refine ⟨⟨sq_nonneg _, best_signal K d⟩, ?_⟩
  intro c hc
  have h := hc.2 _ (K.starProjection_apply_mem d)
  rw [optimal_reading K d] at h
  by_cases hz : ‖K.starProjection d‖ ^ 2 = 0
  · rw [hz]
    exact hc.1
  exact le_of_mul_le_mul_right (by simpa only [sq (‖K.starProjection d‖ ^ 2)] using h)
    (lt_of_le_of_ne (sq_nonneg _) (Ne.symm hz))

theorem minimum_completion :
    IsLeast {c : ℝ | ∃ v : E, c = ‖v‖ ^ 2 ∧ ∀ u ∈ K, ⟪d, u⟫ = ⟪v, u⟫}
      (‖K.starProjection d‖ ^ 2) := by
  refine ⟨⟨K.starProjection d, rfl, same_record K d⟩, ?_⟩
  rintro c ⟨v, rfl, hv⟩
  apply (sharp_constant K d).2
  refine ⟨sq_nonneg _, ?_⟩
  intro u hu
  rw [hv u hu, pow_two]
  simpa only [real_inner_self_eq_norm_sq] using real_inner_mul_inner_self_le v u

theorem more_records (L : Submodule ℝ E) [L.HasOrthogonalProjection]
    (h : K ≤ L) : ‖K.starProjection d‖ ^ 2 ≤ ‖L.starProjection d‖ ^ 2 := by
  apply (sharp_constant K d).2
  exact ⟨sq_nonneg _, fun u hu => best_signal L d u (h hu)⟩

end Records
/- Scalar steps in the two decision curves. -/
theorem parity_identity (a : ℝ) :
    ((1+a)/2)^2 - a = ((1-a)/2)^2 := by ring

theorem hidden_distance (a : ℝ) (h : a ≤ 1) :
    (1-a)/2 + Real.sqrt (((1+a)/2)^2-a) = 1-a := by
  rw [parity_identity, Real.sqrt_sq (by linarith : 0 ≤ (1-a)/2)]
  ring

theorem known_threshold (a : ℝ) (h : a ≤ 1) :
    (3:ℝ)/4 ≤ (1+Real.sqrt (1-a))/2 ↔ a ≤ 3/4 := by
  have hs := Real.sq_sqrt (by linarith : 0 ≤ 1-a)
  have hn := Real.sqrt_nonneg (1-a)
  constructor
  · intro ha
    nlinarith
  · intro ha
    by_contra! hc
    nlinarith

theorem hidden_threshold (a : ℝ) :
    (3:ℝ)/4 ≤ 1-a/2 ↔ a ≤ 1/2 := by constructor <;> intro <;> linarith

theorem reference_gap (a : ℝ) (ha : 0 < a) (hb : a < 1) :
    1-a/2 < (1+Real.sqrt (1-a))/2 := by
  have hs := Real.sq_sqrt (by linarith : 0 ≤ 1-a)
  have hn := Real.sqrt_nonneg (1-a)
  by_contra! hc
  nlinarith [mul_pos ha (sub_pos.mpr hb)]

theorem overlap_merge (x y : ℝ) :
    Real.exp (-x/2) * Real.exp (-y/2) = Real.exp (-(x+y)/2) := by
  rw [← Real.exp_add]
  congr 1
  ring

theorem spectral_leak (r z : ℝ) (hr : 1 ≤ r) (hz : r^2 = 1+z) :
    (r + 1/r - 2)/4 ≤ z/8 := by
  have h : 1/r ≤ 1 := (div_le_iff₀ (by linarith : 0 < r)).2 (by linarith)
  nlinarith [sq_nonneg (r-1)]

theorem cell_leak (n D M a : ℝ) (hM : 0 ≤ M) (h : a ≤ D / (8*n^2)) :
    2*M*a ≤ M*D/(4*n^2) := by
  calc
    _ ≤ 2*M*(D/(8*n^2)) := mul_le_mul_of_nonneg_left h (by linarith)
    _ = _ := by ring

/- A resource bound after the causal restriction and overlap comparison. -/
theorem required_exposure (p dist k B h n : ℝ)
    (hp : (3:ℝ)/4 ≤ p) (ha : p ≤ 1/2 + dist)
    (hcost : h*n^2*dist^2 ≤ 2*k*B) (hh : 0 ≤ h) :
    h*n^2 ≤ 32*k*B := by
  have hd : 1/4 ≤ dist := by linarith
  have hd2 : 1/16 ≤ dist^2 := by nlinarith
  nlinarith only [hcost, mul_le_mul_of_nonneg_left hd2 (mul_nonneg hh (sq_nonneg n))]

theorem cone_budget (k E B n h : ℝ) (hk : 0 ≤ k)
    (hcap : B ≤ 1009/1000*E) (hneed : h*n^2 ≤ 32*k*B) :
    h*n^2 ≤ 32*k*(1009/1000*E) := by
  exact hneed.trans (mul_le_mul_of_nonneg_left hcap (by linarith))

theorem gate_41 (n k : ℝ) (hn : 41 ≤ n) (hk : k ≤ 16*(22/7)) :
    32*k*(1009/1000*1) < 1*n^2 := by nlinarith

theorem carrier_form (n y K k t b : ℝ) (ht : 0 < t) (hb : 0 < b)
    (hn : 0 < n) (hk : K ≤ k) :
    y^2*K/(2*t*b) ≤ k/n^2 * (n^2*y^2/(2*t*b)) := by
  field_simp
  nlinarith [mul_le_mul_of_nonneg_left hk (sq_nonneg y)]

theorem time_weight (t : ℝ) (ht : 0 < t) :
    (2-t)^3/t^2 = 8/t^2 - 12/t + 6 - t := by
  field_simp
  ring

theorem rate_phase (D C D' C' r T : ℝ) (hD : 0 < D) (hC : 0 < C) :
    r*(T-1)*(C'*D-D'*C)/(8*C*D) =
    -(r*(T-1)/4)*((D'/D-C'/C)/2) := by
  field_simp
  ring

theorem dyadic_margin (x : ℝ) (hx : 2 ≤ x) :
    3/4 ≤ (x - 1/x)/2*(2/x) := by
  have h : 0 < x := by linarith
  field_simp
  nlinarith

end

#print axioms same_record
#print axioms best_signal
#print axioms optimal_reading
#print axioms sharp_constant
#print axioms minimum_completion
#print axioms more_records
#print axioms parity_identity
#print axioms hidden_distance
#print axioms known_threshold
#print axioms hidden_threshold
#print axioms reference_gap
#print axioms overlap_merge
#print axioms spectral_leak
#print axioms cell_leak
#print axioms required_exposure
#print axioms cone_budget
#print axioms gate_41
#print axioms carrier_form
#print axioms time_weight
#print axioms rate_phase
#print axioms dyadic_margin
end Record237
