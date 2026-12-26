import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Topology.Algebra.Order.Field
import Mathlib.Tactic.Linarith

namespace Reference209
noncomputable section
open Filter Topology

variable {f : ℝ → ℝ → ℝ} {c K : ℝ}

-- E is the carried energy, d the spatial dot product, q2 the invariant square.
theorem shift_bound {p E d q2 L : ℝ} (he : 0 ≤ E) (hp : p ≤ L)
    (hE : E ≤ L) (hd : |d| ≤ p * E) (hq : q2 ≤ E^2) :
    2 * (p * E - d) + q2 ≤ 5 * L * E := by
  nlinarith [(abs_le.mp hd).1]

theorem shift_bound_with_budget {p E d q2 L : ℝ} (he : 0 ≤ E)
    (budget : E ≤ L - p) (hd : |d| ≤ p * E) (hq : q2 ≤ E^2) :
    2 * (p * E - d) + q2 ≤ 4 * L * E := by
  nlinarith [(abs_le.mp hd).1, mul_le_mul_of_nonneg_right budget he]

theorem envelope (c K : ℝ) {δ : ℝ} (hδ : 0 < δ) :
    Tendsto (fun R : ℝ => c - K / (δ * R)) atTop (𝓝 c) := by
  have h : Tendsto (fun R : ℝ => K / (δ * R)) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_id.const_mul_atTop hδ)
  simpa only [sub_zero] using (tendsto_const_nhds (x := c)).sub h

theorem fixed_width {δ a : ℝ} (hδ : 0 < δ)
    (bound : ∀ R, 0 < R → c - K / (δ*R) ≤ f R δ)
    (lim : Tendsto (fun R => f R δ) atTop (𝓝 a)) : c ≤ a := by
  apply le_of_tendsto_of_tendsto (envelope c K hδ) lim
  exact (eventually_gt_atTop (0 : ℝ)).mono bound

-- The first iterated limit is determined even if the other order does not exist.
theorem limit_reversal {g h : ℝ → ℝ} {a : ℝ} (hc : 0 < c)
    (small : ∀ R, 0 < R → Tendsto (f R) (𝓝[>] 0) (𝓝 0))
    (bound : ∀ δ, 0 < δ → ∀ R, 0 < R → c - K / (δ*R) ≤ f R δ)
    (widthFirst : ∀ R, 0 < R → Tendsto (f R) (𝓝[>] 0) (𝓝 (g R)))
    (radiusFirst : ∀ δ, 0 < δ → Tendsto (fun R => f R δ) atTop (𝓝 (h δ)))
    (last : Tendsto h (𝓝[>] 0) (𝓝 a)) :
    Tendsto g atTop (𝓝 0) ∧ c ≤ a ∧ 0 < a := by
  have hg : Tendsto g atTop (𝓝 0) := by
    apply tendsto_const_nhds.congr'
    exact (eventually_gt_atTop (0 : ℝ)).mono fun R hR =>
      tendsto_nhds_unique (small R hR) (widthFirst R hR)
  have ha : c ≤ a := by
    apply ge_of_tendsto last
    exact (eventually_mem_nhdsWithin).mono fun δ hδ =>
      fixed_width hδ (bound δ hδ) (radiusFirst δ hδ)
  exact ⟨hg, ha, hc.trans_le ha⟩

-- No radius limit or monotonicity is needed for the minimax statement.
abbrev Positive := {t : ℝ // 0 < t}

theorem minimax_gap (hc : 0 < c)
    (range : ∀ R δ, 0 < R → 0 < δ → 0 ≤ f R δ ∧ f R δ ≤ 1)
    (small : ∀ R, 0 < R → Tendsto (f R) (𝓝[>] 0) (𝓝 0))
    (bound : ∀ δ, 0 < δ → ∀ R, 0 < R → c - K / (δ*R) ≤ f R δ) :
    (⨆ R : Positive, ⨅ δ : Positive, f R δ) = 0 ∧
    c ≤ (⨅ δ : Positive, ⨆ R : Positive, f R δ) ∧
    (⨆ R : Positive, ⨅ δ : Positive, f R δ) < (⨅ δ : Positive, ⨆ R : Positive, f R δ) := by
  let _ : Nonempty Positive := ⟨⟨1, zero_lt_one⟩⟩
  have lo (R : Positive) : (⨅ δ : Positive, f R δ) = 0 := by
    have lb : BddBelow (Set.range fun δ : Positive => f R δ) := by
      refine ⟨0, ?_⟩
      rintro _ ⟨δ, rfl⟩
      exact (range _ _ R.property δ.property).1
    apply le_antisymm
    · apply ge_of_tendsto (small R R.property)
      exact eventually_mem_nhdsWithin.mono fun δ hδ =>
        ciInf_le lb (⟨δ, hδ⟩ : Positive)
    · exact le_ciInf fun δ => (range _ _ R.property δ.property).1
  have left : (⨆ R : Positive, ⨅ δ : Positive, f R δ) = 0 := by
    simp only [lo, ciSup_const]
  have right : c ≤ (⨅ δ : Positive, ⨆ R : Positive, f R δ) := by
    apply le_ciInf
    intro δ
    have ub : BddAbove (Set.range fun R : Positive => f R δ) := by
      refine ⟨1, ?_⟩
      rintro _ ⟨R, rfl⟩
      exact (range _ _ R.property δ.property).2
    apply le_of_tendsto (envelope c K δ.property)
    exact (eventually_gt_atTop (0 : ℝ)).mono fun R hR =>
      (bound _ δ.property R hR).trans (le_ciSup ub (⟨R, hR⟩ : Positive))
  exact ⟨left, right, left.trans_lt (hc.trans_le right)⟩

end
end Reference209

#print axioms Reference209.shift_bound
#print axioms Reference209.shift_bound_with_budget
#print axioms Reference209.envelope
#print axioms Reference209.fixed_width
#print axioms Reference209.limit_reversal
#print axioms Reference209.minimax_gap
