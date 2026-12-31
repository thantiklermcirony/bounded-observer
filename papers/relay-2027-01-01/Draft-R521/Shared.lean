import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.LinearAlgebra.SesquilinearForm.Basic
import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.LinearAlgebra.Prod
import Mathlib.Tactic.Group
import Mathlib.Algebra.Group.ForwardDiff

namespace Inside521.Shared

open Module
open scoped InnerProductSpace

variable {V U W : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [AddCommGroup U] [Module ℝ U] [AddCommGroup W] [Module ℝ W]

/-- Lifting each latent coordinate by its square root weight makes the
observed second moment an ordinary inner product. Zero weights are allowed. -/
theorem weighted {ι : Type*} [Fintype ι] [DecidableEq ι]
    (e : ι → V) (orth : ∀ i j, ⟪e i, e j⟫_ℝ = if i = j then 1 else 0)
    (w f g : ι → ℝ) (hw : ∀ i, 0 ≤ w i) :
    ⟪∑ i, (Real.sqrt (w i) * f i) • e i,
      ∑ i, (Real.sqrt (w i) * g i) • e i⟫_ℝ = ∑ i, w i * f i * g i := by
  rw [sum_inner]
  apply Finset.sum_congr rfl
  intro i _
  rw [inner_sum, Finset.sum_eq_single i]
  · rw [real_inner_smul_left, real_inner_smul_right, orth, ite_eq_left rfl,
      mul_one, mul_mul_mul_comm, Real.mul_self_sqrt (hw i), mul_assoc]
  · intro j _ ne
    rw [real_inner_smul_left, real_inner_smul_right, orth, ite_eq_right (Ne.symm ne),
      mul_zero, mul_zero]
  · simp

theorem dimension (P Q : Submodule ℝ V) [FiniteDimensional ℝ P] [FiniteDimensional ℝ Q] :
    finrank ℝ (P ⊓ Q : Submodule ℝ V) + finrank ℝ (P ⊔ Q : Submodule ℝ V) =
      finrank ℝ P + finrank ℝ Q := by
  rw [add_comm, Submodule.finrank_sup_add_finrank_inf_eq]

/-- A Gram operator sends coefficients x to the functional
y ↦ ⟪A x, A y⟫. Its kernel is exactly the space of column relations. -/
theorem gramKernel (A : U →ₗ[ℝ] V) :
    LinearMap.ker ((innerₗ V).compl₁₂ A A) = LinearMap.ker A := by
  ext x
  rw [LinearMap.mem_ker, LinearMap.mem_ker]
  constructor
  · intro hx
    exact (inner_self_eq_zero (𝕜 := ℝ)).mp (LinearMap.congr_fun hx x)
  · intro hx
    apply LinearMap.ext
    intro y
    rw [LinearMap.compl₁₂_apply, hx, map_zero, LinearMap.zero_apply, LinearMap.zero_apply]

/-- The observed entries on a basis determine the entire Gram operator. -/
theorem columns {ι : Type*} (b : Basis ι ℝ U) (A : U →ₗ[ℝ] V)
    (G : U →ₗ[ℝ] U →ₗ[ℝ] ℝ)
    (table : ∀ i j, G (b i) (b j) = ⟪A (b i), A (b j)⟫_ℝ) :
    G = (innerₗ V).compl₁₂ A A := by
  apply b.ext
  intro i
  apply b.ext
  intro j
  exact table i j

variable [FiniteDimensional ℝ U]

theorem gramRank (A : U →ₗ[ℝ] V) :
    finrank ℝ (LinearMap.range ((innerₗ V).compl₁₂ A A)) = finrank ℝ (LinearMap.range A) := by
  have h := ((innerₗ V).compl₁₂ A A).finrank_range_add_finrank_ker
  rw [gramKernel] at h
  exact Nat.add_right_cancel (h.trans A.finrank_range_add_finrank_ker.symm)

/-- Intersection dimension from the two separate Gram ranks and the
joint Gram rank. The joint map concatenates the columns of A and B. -/
theorem threeRanks [FiniteDimensional ℝ W] (A : U →ₗ[ℝ] V) (B : W →ₗ[ℝ] V) :
    finrank ℝ (A.range ⊓ B.range : Submodule ℝ V) =
      finrank ℝ (LinearMap.range ((innerₗ V).compl₁₂ A A)) +
      finrank ℝ (LinearMap.range ((innerₗ V).compl₁₂ B B)) -
      finrank ℝ (LinearMap.range ((innerₗ V).compl₁₂ (A.coprod B) (A.coprod B))) := by
  rw [gramRank, gramRank, gramRank, LinearMap.range_coprod,
    ← dimension A.range B.range, Nat.add_sub_cancel]

end Inside521.Shared

#print axioms Inside521.Shared.weighted
#print axioms Inside521.Shared.dimension
#print axioms Inside521.Shared.gramKernel
#print axioms Inside521.Shared.columns
#print axioms Inside521.Shared.gramRank
#print axioms Inside521.Shared.threeRanks
