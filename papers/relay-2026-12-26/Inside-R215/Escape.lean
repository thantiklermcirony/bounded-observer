import Mathlib.Analysis.SpecialFunctions.Pow.Continuity
import Mathlib.Topology.Algebra.Order.Field
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace Escape215
noncomputable section
open Filter Topology

variable {κ C σ E : ℝ}

def exponent (κ C : ℝ) := κ / (2*(C+κ))

theorem exponent_bounds (hk : 0 < κ) (hc : 0 < C) :
    0 < exponent κ C ∧ exponent κ C ≤ 1/2 ∧ C * exponent κ C ≤ κ/2 := by
  have hd : 0 < 2*(C+κ) := by positivity
  unfold exponent
  refine ⟨div_pos hk hd, (div_le_iff₀ hd).mpr (by linarith), ?_⟩
  rw [← mul_div_assoc]
  apply (div_le_iff₀ hd).mpr
  nlinarith [sq_nonneg κ]

-- The endpoint and integrated multiplier estimates are hypotheses.
-- Signs of C, T, η and E are not needed for this algebraic step.
theorem integrated_escape {I W T η J₀ J₁ : ℝ}
    (hk : 0 < κ) (hs : C*σ ≤ κ/2)
    (hi : 0 ≤ I) (hw : I/2 ≤ W)
    (h0 : |J₀| ≤ C*T*η*E) (h1 : |J₁| ≤ C*T*η*E)
    (hj : J₁-J₀ ≤ -κ*W + C*σ*W + C*T*η*E) :
    κ*I ≤ 12*C*T*η*E := by
  have hw0 : 0 ≤ W := by linarith only [hi, hw]
  have ha := mul_le_mul_of_nonneg_right hs hw0
  have hb := mul_le_mul_of_nonneg_left hw hk.le
  linarith only [(abs_le.mp h0).2, (abs_le.mp h1).1, hj, ha, hb]

theorem average_bound {I T η : ℝ} (ht : 0 < T) (hi : κ*I ≤ 12*C*T*η*E) :
    κ*(I/T) ≤ 12*C*η*E := by
  rw [← mul_div_assoc, div_le_iff₀ ht]
  linarith only [hi]

-- The argument works along any sequence with vanishing error factor.
theorem decay {f η : ℕ → ℝ} (hk : 0 < κ)
    (hf : ∀ n, 0 ≤ f n) (hb : ∀ n, κ*f n ≤ 12*C*η n*E)
    (hη : Tendsto η atTop (𝓝 0)) : Tendsto f atTop (𝓝 0) := by
  have hu : Tendsto (fun n => 12*C*η n*E/κ) atTop (𝓝 0) := by
    simpa using (((hη.const_mul (12*C)).mul_const E).div_const κ)
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds hu hf ?_
  intro n
  apply (le_div_iff₀ hk).mpr
  rw [mul_comm]
  exact hb n

-- R may grow with T. Only the vanishing ratio R/T matters.
theorem sublinear_tubes {I W R T J₀ J₁ : ℕ → ℝ}
    (hk : 0 < κ) (hc : 0 < C)
    (ht : ∀ n, 0 < T n) (hr : Tendsto (fun n => R n / T n) atTop (𝓝 0))
    (hi : ∀ n, 0 ≤ I n) (hw : ∀ n, I n/2 ≤ W n)
    (h0 : ∀ n, |J₀ n| ≤ C*T n*(R n/T n)^exponent κ C*E)
    (h1 : ∀ n, |J₁ n| ≤ C*T n*(R n/T n)^exponent κ C*E)
    (hj : ∀ n, J₁ n-J₀ n ≤ -κ*W n + C*exponent κ C*W n +
      C*T n*(R n/T n)^exponent κ C*E) :
    Tendsto (fun n => I n/T n) atTop (𝓝 0) := by
  obtain ⟨hs, _, ha⟩ := exponent_bounds hk hc
  refine decay (C := C) (E := E) hk (fun n => div_nonneg (hi n) (ht n).le)
    ?_ (hr.rpow_const_nhds_zero hs)
  exact fun n => average_bound (ht n)
    (integrated_escape hk ha (hi n) (hw n) (h0 n) (h1 n) (hj n))

theorem no_sustained_floor {f : ℕ → ℝ} {d : ℝ}
    (hf : Tendsto f atTop (𝓝 0)) (hd : 0 < d) :
    ¬ (∀ᶠ n in atTop, d ≤ f n) := by
  intro h
  exact hd.not_ge (ge_of_tendsto hf h)

end
end Escape215

#print axioms Escape215.exponent_bounds
#print axioms Escape215.integrated_escape
#print axioms Escape215.average_bound
#print axioms Escape215.decay
#print axioms Escape215.sublinear_tubes
#print axioms Escape215.no_sustained_floor
