import Mathlib.Analysis.InnerProductSpace.GramMatrix
import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.Tactic.Linarith

namespace RankTest
open Finset
open scoped InnerProductSpace

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

-- The recorded matrix need not be Hermitian. Charge every entry's uncertainty once.
def Pass (H : Matrix ι ι ℂ) (err : ι → ι → ℝ) : Prop :=
  ∀ i, (∑ j ∈ univ.erase i, ‖H i j‖) + (∑ j, err i j) < ‖H i i‖

theorem robust {G H : Matrix ι ι ℂ} {err : ι → ι → ℝ}
    (close : ∀ i j, ‖G i j - H i j‖ ≤ err i j) (pass : Pass H err) :
    G.det ≠ 0 := by
  apply det_ne_zero_of_sum_row_lt_diag
  intro i
  have diag : ‖H i i‖ - ‖G i i‖ ≤ err i i := by
    apply (norm_sub_norm_le _ _).trans
    rw [norm_sub_rev]
    exact close i i
  have off : ∑ j ∈ univ.erase i, ‖G i j‖ ≤
      (∑ j ∈ univ.erase i, ‖H i j‖) + ∑ j ∈ univ.erase i, err i j := by
    rw [← sum_add_distrib]
    exact sum_le_sum fun j _ => by
      linarith [(norm_sub_norm_le _ _).trans (close i j)]
  have row := pass i
  rw [← sum_erase_add _ (err i) (mem_univ i)] at row
  linarith

theorem uniform {G H : Matrix ι ι ℂ} {ε : ℝ}
    (close : ∀ i j, ‖G i j - H i j‖ ≤ ε)
    (pass : ∀ i, (∑ j ∈ univ.erase i, ‖H i j‖) + (Fintype.card ι : ℝ) * ε < ‖H i i‖) :
    G.det ≠ 0 := by
  apply robust (err := fun _ _ => ε) close
  simpa [Pass] using pass

-- Left multiplication allows preconditioning a table which is far from diagonal.
noncomputable def cost (L : Matrix ι ι ℂ) (err : ι → ι → ℝ) (i j : ι) : ℝ :=
  ∑ k, ‖L i k‖ * err k j

omit [DecidableEq ι] in
theorem propagation {G H : Matrix ι ι ℂ} {err : ι → ι → ℝ}
    (L : Matrix ι ι ℂ) (close : ∀ i j, ‖G i j - H i j‖ ≤ err i j) (i j : ι) :
    ‖(L * G) i j - (L * H) i j‖ ≤ cost L err i j := by
  rw [← Matrix.sub_apply, ← Matrix.mul_sub, Matrix.mul_apply]
  apply (norm_sum_le _ _).trans
  exact sum_le_sum fun k _ => by
    rw [norm_mul, Matrix.sub_apply]
    exact mul_le_mul_of_nonneg_left (close k j) (norm_nonneg _)

theorem precondition {G H : Matrix ι ι ℂ} {err : ι → ι → ℝ}
    (L : Matrix ι ι ℂ) (close : ∀ i j, ‖G i j - H i j‖ ≤ err i j)
    (pass : Pass (L * H) (cost L err)) : G.det ≠ 0 := by
  have h := robust (propagation L close) pass
  rw [Matrix.det_mul] at h
  exact right_ne_zero_of_mul h

variable {Y : Type*} [NormedAddCommGroup Y] [InnerProductSpace ℂ Y]

theorem modes {v : ι → Y} {H : Matrix ι ι ℂ} {err : ι → ι → ℝ}
    (L : Matrix ι ι ℂ) (close : ∀ i j, ‖⟪v i, v j⟫_ℂ - H i j‖ ≤ err i j)
    (pass : Pass (L * H) (cost L err)) :
    LinearIndependent ℂ v := by
  apply Matrix.linearIndependent_of_det_gram_ne_zero
  exact precondition L close pass

theorem count [FiniteDimensional ℂ Y] {v : ι → Y} {H : Matrix ι ι ℂ} {err : ι → ι → ℝ}
    (L : Matrix ι ι ℂ) (close : ∀ i j, ‖⟪v i, v j⟫_ℂ - H i j‖ ≤ err i j)
    (pass : Pass (L * H) (cost L err)) :
    Fintype.card ι ≤ Module.finrank ℂ Y :=
  (modes L close pass).fintype_card_le_finrank

theorem projected {X : Type*} [AddCommGroup X] [Module ℂ X]
    (P : X →ₗ[ℂ] Y) [FiniteDimensional ℂ (LinearMap.range P)]
    (v : ι → X) {H : Matrix ι ι ℂ} {ε : ℝ}
    (close : ∀ i j, ‖⟪P (v i), P (v j)⟫_ℂ - H i j‖ ≤ ε)
    (pass : ∀ i, (∑ j ∈ univ.erase i, ‖H i j‖) + (Fintype.card ι : ℝ) * ε < ‖H i i‖) :
    Fintype.card ι ≤ Module.finrank ℂ (LinearMap.range P) := by
  let w : ι → LinearMap.range P := P.rangeRestrict ∘ v
  have h : (Matrix.gram ℂ w).det ≠ 0 := uniform close pass
  exact (Matrix.linearIndependent_of_det_gram_ne_zero h).fintype_card_le_finrank

-- A one-sided compression gives the Gram of projected probes.
theorem projector (P : Y →ₗ[ℂ] Y) [FiniteDimensional ℂ (LinearMap.range P)]
    (symm : ∀ x y, ⟪P x, y⟫_ℂ = ⟪x, P y⟫_ℂ) (idem : ∀ x, P (P x) = P x)
    (v : ι → Y) {H : Matrix ι ι ℂ} {err : ι → ι → ℝ}
    (L : Matrix ι ι ℂ) (close : ∀ i j, ‖⟪v i, P (v j)⟫_ℂ - H i j‖ ≤ err i j)
    (pass : Pass (L * H) (cost L err)) :
    Fintype.card ι ≤ Module.finrank ℂ (LinearMap.range P) := by
  apply count (v := P.rangeRestrict ∘ v) L _ pass
  intro i j
  change ‖⟪P (v i), P (v j)⟫_ℂ - H i j‖ ≤ err i j
  rw [symm, idem]
  exact close i j

theorem exact_iff (v : ι → Y) :
    LinearIndependent ℂ v ↔ ∃ L : Matrix ι ι ℂ, Pass (L * Matrix.gram ℂ v) (cost L 0) := by
  constructor
  · intro h
    have inv := Matrix.nonsing_inv_mul (Matrix.gram ℂ v)
      (isUnit_iff_ne_zero.mpr (Matrix.det_gram_ne_zero_iff_linearIndependent.mpr h))
    refine ⟨(Matrix.gram ℂ v)⁻¹, ?_⟩
    rw [inv]
    intro i
    have off : ∑ j ∈ univ.erase i, ‖(1 : Matrix ι ι ℂ) i j‖ = 0 := by
      exact sum_eq_zero fun j hj => by
        simp [(mem_erase.mp hj).1.symm]
    rw [off]
    simp [cost]
  · rintro ⟨L,h⟩
    apply modes L _ h
    simp

end RankTest

#print axioms RankTest.robust
#print axioms RankTest.uniform
#print axioms RankTest.propagation
#print axioms RankTest.precondition
#print axioms RankTest.modes
#print axioms RankTest.count
#print axioms RankTest.projected
#print axioms RankTest.projector
#print axioms RankTest.exact_iff
