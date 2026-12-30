import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Returns435

open Finset
open scoped RealInnerProductSpace

variable {ι E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

-- A diagonal allowance and an off-diagonal allowance for two families.
theorem crossSum (s : Finset ι) (a d : ι → E) (β α : ℝ)
    (diag : ∀ i ∈ s, ⟪a i, d i⟫ ≤ β)
    (off : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → ⟪a i, d j⟫ ≤ α) :
    ⟪∑ i ∈ s, a i, ∑ j ∈ s, d j⟫ ≤
      (s.card : ℝ) * (β + (s.card - 1 : ℝ) * α) := by
  classical
  rw [sum_inner]
  calc
    _ ≤ ∑ _i ∈ s, (β + (s.card - 1 : ℝ) * α) := by
      apply sum_le_sum
      intro i hi
      rw [inner_sum]
      calc
        _ ≤ ∑ j ∈ s, ((if i = j then β - α else 0) + α) := by
          apply sum_le_sum
          intro j hj
          by_cases h : i = j
          · subst j
            simpa using diag i hi
          · simpa [h] using off i hi j hj h
        _ = _ := by
          rw [sum_add_distrib, sum_ite_eq, ite_eq_left hi, sum_const, nsmul_eq_mul]
          ring
    _ = _ := by rw [sum_const, nsmul_eq_mul]

theorem commonOverlap (s : Finset ι) (a : ι → E) (u : E) (c : ℝ)
    (hu : ‖u‖ = 1) (overlap : ∀ i ∈ s, ⟪a i, u⟫ = c) :
    ((s.card : ℝ) * c)^2 ≤ ‖∑ i ∈ s, a i‖^2 := by
  have hs : ⟪∑ i ∈ s, a i, u⟫ = (s.card : ℝ) * c := by
    rw [sum_inner, sum_congr rfl overlap, sum_const, nsmul_eq_mul]
  have h := real_inner_mul_inner_self_le (∑ i ∈ s, a i) u
  rw [hs, real_inner_self_eq_norm_sq, real_inner_self_eq_norm_sq, hu,
    one_pow, mul_one, ← pow_two] at h
  exact h

-- The normalized Hilbert-Schmidt vectors of translated projectors are one application.
theorem returns (s : Finset ι) (a : ι → E) (u : E) (c α : ℝ)
    (hs : s.Nonempty) (hu : ‖u‖ = 1)
    (size : ∀ i ∈ s, ‖a i‖^2 ≤ 1)
    (overlap : ∀ i ∈ s, ⟪a i, u⟫ = c)
    (off : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → ⟪a i, a j⟫ ≤ α) :
    (s.card : ℝ) * c^2 ≤ 1 + (s.card - 1 : ℝ) * α := by
  have hpos : 0 < (s.card : ℝ) := Nat.cast_pos.mpr (card_pos.mpr hs)
  have h := crossSum s a a 1 α (by
    intro i hi
    rw [real_inner_self_eq_norm_sq]
    exact size i hi) off
  rw [real_inner_self_eq_norm_sq] at h
  apply le_of_mul_le_mul_left _ hpos
  rw [← mul_assoc, ← pow_two, ← mul_pow]
  exact le_trans (commonOverlap s a u c hu overlap) h

theorem sumSquared (s : Finset ι) (x : ι → E) (δ : ℝ)
    (size : ∀ i ∈ s, ‖x i‖^2 ≤ δ) :
    ‖∑ i ∈ s, x i‖^2 ≤ (s.card : ℝ)^2 * δ := by
  have h := crossSum s x x δ δ (by
    intro i hi
    rw [real_inner_self_eq_norm_sq]
    exact size i hi) (by
    intro i hi j hj _
    have h₀ := sq_nonneg ‖x i - x j‖
    rw [norm_sub_sq_real] at h₀
    linarith only [h₀, size i hi, size j hj])
  rw [real_inner_self_eq_norm_sq] at h
  exact h.trans_eq (by ring)

-- Different launch and comparison families. The diagonal bound β can be
-- smaller than one. The cost δ is a bound on their squared separation.
theorem asymmetric (s : Finset ι) (a d : ι → E) (u : E) (c e β α δ : ℝ)
    (hs : s.Nonempty) (hu : ‖u‖ = 1)
    (left : ∀ i ∈ s, ⟪a i, u⟫ = c)
    (right : ∀ i ∈ s, ⟪d i, u⟫ = e)
    (close : ∀ i ∈ s, ‖a i - d i‖^2 ≤ δ)
    (diag : ∀ i ∈ s, ⟪a i, d i⟫ ≤ β)
    (off : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → ⟪a i, d j⟫ ≤ α) :
    (s.card : ℝ) * ((c + e)^2 - δ) ≤ 4 * (β + (s.card - 1 : ℝ) * α) := by
  have hpos : 0 < (s.card : ℝ) := Nat.cast_pos.mpr (card_pos.mpr hs)
  have h₁ := commonOverlap s (fun i => a i + d i) u (c + e) hu (by
    intro i hi
    rw [inner_add_left, left i hi, right i hi])
  have h₂ := sumSquared s (fun i => a i - d i) δ close
  rw [sum_add_distrib, norm_add_sq_real] at h₁
  rw [sum_sub_distrib, norm_sub_sq_real] at h₂
  apply le_of_mul_le_mul_left _ hpos
  linarith only [h₁, h₂, crossSum s a d β α diag off]

end Returns435

#print axioms Returns435.crossSum
#print axioms Returns435.commonOverlap
#print axioms Returns435.returns
#print axioms Returns435.sumSquared
#print axioms Returns435.asymmetric
