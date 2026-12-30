import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Copies436

open Finset
open scoped RealInnerProductSpace

-- In the application, U₀ is the orthogonal projection of U onto the
-- spectator-only subspace in the real Hilbert space of complex matrices.
variable {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [NormedAddCommGroup F] [NormedSpace ℝ F]

theorem residual (U U₀ : E) (orth : ⟪U - U₀, U₀⟫ = 0) :
    ‖U - U₀‖^2 = ‖U‖^2 - ‖U₀‖^2 := by
  rw [inner_sub_left, real_inner_self_eq_norm_sq] at orth
  rw [norm_sub_sq_real]
  linarith only [orth]

-- The commutator with an active contraction is one such map.
theorem responseSquare (U U₀ : E) (L : E →ₗ[ℝ] F)
    (unit : ‖U‖ = 1) (orth : ⟪U - U₀, U₀⟫ = 0)
    (invisible : L U₀ = 0) (bound : ∀ X, ‖L X‖ ≤ 2 * ‖X‖) :
    ‖L U‖^2 ≤ 4 * (1 - ‖U₀‖^2) := by
  have h := bound (U - U₀)
  rw [map_sub, invisible, sub_zero] at h
  have h' := pow_le_pow_left₀ (norm_nonneg _) h 2
  rw [mul_pow, residual U U₀ orth, unit, one_pow] at h'
  linarith only [h']

theorem copyMiss (N : ℕ) (p ε : ℝ) (hp : p ∈ Set.Icc (0 : ℝ) 1)
    (signal : ε^2 ≤ 4*p) :
    (1-p)^N ≤ (1-ε^2/4)^N := by
  apply pow_le_pow_left₀ (sub_nonneg.mpr hp.2)
  linarith only [signal]

theorem projectedMiss (N : ℕ) (U U₀ : E) (L : E →ₗ[ℝ] F) (ε : ℝ)
    (unit : ‖U‖ = 1) (orth : ⟪U - U₀, U₀⟫ = 0)
    (invisible : L U₀ = 0) (bound : ∀ X, ‖L X‖ ≤ 2 * ‖X‖)
    (hε : 0 ≤ ε) (bad : ε ≤ ‖L U‖) :
    (‖U₀‖^2)^N ≤ (1-ε^2/4)^N := by
  have h := residual U U₀ orth
  rw [unit, one_pow] at h
  have hp : 1 - ‖U₀‖^2 ∈ Set.Icc (0 : ℝ) 1 :=
    ⟨h ▸ sq_nonneg _, sub_le_self _ (sq_nonneg _)⟩
  have result := copyMiss N _ ε hp (le_trans (pow_le_pow_left₀ hε bad 2)
    (responseSquare U U₀ L unit orth invisible bound))
  rwa [sub_sub_cancel] at result

theorem labelCriterion (q r α : ℝ) (hr : r < 1) :
    q + (1-q)*r ≤ α ↔ q ≤ (α-r)/(1-r) := by
  rw [le_div_iff₀ (sub_pos.mpr hr)]
  constructor <;> intro h <;> linarith only [h]

theorem labelMiss (N : ℕ) (p ε q α : ℝ)
    (hp : p ∈ Set.Icc (0 : ℝ) 1) (signal : ε^2 ≤ 4*p)
    (hq : q ∈ Set.Icc (0 : ℝ) 1) (hr : (1-ε^2/4)^N < 1)
    (choice : q ≤ (α-(1-ε^2/4)^N)/(1-(1-ε^2/4)^N)) :
    q + (1-q)*(1-p)^N ≤ α := by
  have h := mul_le_mul_of_nonneg_left (copyMiss N p ε hp signal) (sub_nonneg.mpr hq.2)
  exact le_trans (add_le_add_right h q) ((labelCriterion q _ α hr).mpr choice)

-- A finite sector mixture. All mass on sectors with no possible red
-- outcome contributes to the miss, whatever the test does elsewhere.
theorem cleanMixture {ι : Type*} (s clean : Finset ι) (weight red : ι → ℝ)
    (subset : clean ⊆ s) (positive : ∀ i ∈ s, 0 ≤ weight i)
    (total : ∑ i ∈ s, weight i = 1) (cap : ∀ i ∈ s, red i ≤ 1)
    (dark : ∀ i ∈ clean, red i = 0) :
    ∑ i ∈ clean, weight i ≤ 1 - ∑ i ∈ s, weight i * red i := by
  calc
    _ = ∑ i ∈ clean, (weight i - weight i * red i) := by
      apply sum_congr rfl
      intro i hi
      rw [dark i hi, mul_zero, sub_zero]
    _ ≤ ∑ i ∈ s, (weight i - weight i * red i) := by
      apply sum_le_sum_of_subset_of_nonneg subset
      intro i hi _
      exact sub_nonneg.mpr (mul_le_of_le_one_right (positive i hi) (cap i hi))
    _ = _ := by rw [sum_sub_distrib, total]

theorem necessaryMiss {ι : Type*} (s clean : Finset ι) (weight red : ι → ℝ)
    (N : ℕ) (w α : ℝ)
    (subset : clean ⊆ s) (positive : ∀ i ∈ s, 0 ≤ weight i)
    (total : ∑ i ∈ s, weight i = 1) (cap : ∀ i ∈ s, red i ≤ 1)
    (dark : ∀ i ∈ clean, red i = 0)
    (mass : ∑ i ∈ clean, weight i = (1-w)^N)
    (detection : 1-α ≤ ∑ i ∈ s, weight i * red i) :
    (1-w)^N ≤ α := by
  linarith only [mass, detection, cleanMixture s clean weight red subset positive total cap dark]

-- For independent binary flags the all-clean mass can be computed directly.
noncomputable def flagWeight (N : ℕ) (w : ℝ) (z : Fin N → Bool) : ℝ :=
  ∏ i, if z i then w else 1-w

theorem flagTotal (N : ℕ) (w : ℝ) :
    ∑ z, flagWeight N w z = 1 := by
  let f : Fin N → Bool → ℝ := fun _ z => if z then w else 1-w
  have h : ∀ i, ∑ z, f i z = 1 := by
    intro i
    rw [Fintype.sum_bool]
    simp [f]
  calc
    _ = ∏ i, ∑ z, f i z := (Fintype.prod_sum f).symm
    _ = 1 := prod_eq_one fun i _ => h i

theorem independentFlags (N : ℕ) (w α : ℝ) (red : (Fin N → Bool) → ℝ)
    (hw : w ∈ Set.Icc (0 : ℝ) 1) (cap : ∀ z, red z ≤ 1)
    (dark : red (fun _ => false) = 0)
    (detection : 1-α ≤ ∑ z, flagWeight N w z * red z) :
    (1-w)^N ≤ α := by
  classical
  apply necessaryMiss univ {fun _ => false} (flagWeight N w) red N w α
  · exact subset_univ _
  · intro z _
    apply prod_nonneg
    intro i _
    split
    · exact hw.1
    · exact sub_nonneg.mpr hw.2
  · exact flagTotal N w
  · exact fun z _ => cap z
  · intro z hz
    rw [mem_singleton.mp hz]
    exact dark
  · simp [flagWeight]
  · exact detection

theorem necessaryCopies (N : ℕ) (w α : ℝ) (hw : w ∈ Set.Ioo (0 : ℝ) 1)
    (miss : (1-w)^N ≤ α) :
    (-Real.log α) / (-Real.log (1-w)) ≤ (N : ℝ) := by
  have h₀ := sub_pos.mpr hw.2
  have h₁ := Real.log_neg h₀ (sub_lt_self 1 hw.1)
  have h₂ := Real.log_le_log (pow_pos h₀ N) miss
  rw [Real.log_pow] at h₂
  rw [div_le_iff₀ (neg_pos.mpr h₁)]
  linarith only [h₂]

end Copies436

#print axioms Copies436.residual
#print axioms Copies436.responseSquare
#print axioms Copies436.copyMiss
#print axioms Copies436.projectedMiss
#print axioms Copies436.labelCriterion
#print axioms Copies436.labelMiss
#print axioms Copies436.cleanMixture
#print axioms Copies436.necessaryMiss
#print axioms Copies436.flagTotal
#print axioms Copies436.independentFlags
#print axioms Copies436.necessaryCopies
