import Rank
import Mathlib.Analysis.Normed.Operator.Basic
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Tactic.Ring

namespace Readings
open scoped InnerProductSpace
variable {H Y : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [NormedAddCommGroup Y] [InnerProductSpace ℂ Y]
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem bias {P D : H →L[ℂ] H} {u v : H} {e : ℝ}
    (op : ‖P-D‖ ≤ e) (a : ‖u‖ ≤ 1) (b : ‖v‖ ≤ 1) :
    ‖⟪u,P v⟫_ℂ-⟪u,D v⟫_ℂ‖ ≤ e := by
  rw [← inner_sub_right]
  change ‖⟪u,(P-D) v⟫_ℂ‖ ≤ e
  apply (norm_inner_le_norm _ _).trans
  apply (mul_le_of_le_one_left (norm_nonneg _) a).trans
  exact ((P-D).le_of_opNorm_le op v).trans
    (mul_le_of_le_one_right ((norm_nonneg _).trans op) b)

theorem certify [FiniteDimensional ℂ Y] (P D : H →L[ℂ] H) (X : H →ₗ[ℂ] Y)
    (factor : ∀ u v, ⟪u,P v⟫_ℂ = ⟪X u,X v⟫_ℂ)
    (u : ι → H) (unit : ∀ i, ‖u i‖ ≤ 1)
    (M L : Matrix ι ι ℂ) {e : ℝ} (op : ‖P-D‖ ≤ e)
    (err : ι → ι → ℝ) (sample : ∀ i j, ‖⟪u i,D (u j)⟫_ℂ - M i j‖ ≤ err i j)
    (pass : RankTest.Pass (L * M) (RankTest.cost L (fun i j => e+err i j))) :
    Fintype.card ι ≤ Module.finrank ℂ Y := by
  apply RankTest.count (v := X ∘ u) L _ pass
  intro i j
  simp only [Function.comp_apply, ← factor]
  exact (norm_sub_le_norm_sub_add_norm_sub _ ⟪u i,D (u j)⟫_ℂ _).trans
    (add_le_add (bias op (unit i) (unit j)) (sample i j))

-- A square full-rank family of amplitudes. Z will be X*.
theorem pencil (X Z M : Matrix ι ι ℂ) (a : ℂ) :
    (Z*M*X-a • (Z*X)).det = (Z*X).det*(M-a • (1 : Matrix ι ι ℂ)).det := by
  have h : Z*(M-a • (1 : Matrix ι ι ℂ))*X = Z*M*X-a • (Z*X) := by
    rw [Matrix.mul_sub, Matrix.mul_smul, Matrix.mul_one, Matrix.sub_mul, Matrix.smul_mul]
  rw [← h, Matrix.det_mul, Matrix.det_mul, Matrix.det_mul]
  ring

theorem masses (X Z M : Matrix ι ι ℂ) (span : (Z*X).det ≠ 0) (a : ℂ) :
    (Z*M*X-a • (Z*X)).det = 0 ↔ (M-a • (1 : Matrix ι ι ℂ)).det = 0 := by
  rw [pencil, mul_eq_zero, or_iff_right span]

end Readings

#print axioms Readings.bias
#print axioms Readings.certify
#print axioms Readings.pencil
#print axioms Readings.masses
