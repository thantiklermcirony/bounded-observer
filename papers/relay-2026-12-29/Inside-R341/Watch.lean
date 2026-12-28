import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Analysis.InnerProductSpace.Orthonormal
import Mathlib.Data.Nat.Choose.Vandermonde

/-!
R341. A sharp layer record in an otherwise perfect transfer.

x is the state when the pointer is introduced. U is the remaining
isometry, y the target vector. Probabilities refer to unit x and y.
The branch identities use only symmetry and idempotence. An actual
sharp layer measurement takes a complete family of orthogonal
projections. The target probability uses the squared norm of its
remaining pointer amplitude.
-/

namespace Watch341
noncomputable section
open Finset
open scoped InnerProductSpace ComplexConjugate

variable {I H D : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    [NormedAddCommGroup D] [InnerProductSpace ℂ D]
    {x y : H} {U : H →ₗᵢ[ℂ] H} {z : ℂ}

/-- All branch amplitudes have the same phase z, even for layers
of rank greater than one. -/
theorem layer (Q : H →ₗ[ℂ] H)
    (symm : ∀ a b, ⟪a,Q b⟫_ℂ = ⟪Q a,b⟫_ℂ)
    (idem : ∀ a, Q (Q a) = Q a)
    (hit : U x = z • y) (phase : ‖z‖ = 1) :
    ⟪y,U (Q x)⟫_ℂ = z * (↑(‖Q x‖^2 : ℝ) : ℂ) := by
  have h : ⟪x,Q x⟫_ℂ = ⟪Q x,Q x⟫_ℂ := by rw [← symm x (Q x), idem]
  calc
    _ = z * ⟪U x,U (Q x)⟫_ℂ := by
      rw [hit, inner_smul_left, ← mul_assoc, Complex.mul_conj,
          Complex.normSq_eq_norm_sq, phase]
      simp
    _ = _ := by rw [U.inner_map_map, h, inner_self_eq_norm_sq_to_K]; simp

/-- The pointer retains a separate orthonormal label for each layer. -/
def marked (S : Finset I) (e : I → D) : Prop :=
  (∀ j ∈ S, ‖e j‖ = 1) ∧
  ∀ j ∈ S, ∀ k ∈ S, j ≠ k → ⟪e j,e k⟫_ℂ = 0

theorem separate (a : I → ℂ) (S : Finset I) {e : I → D}
    (labels : marked S e) :
    ‖∑ j ∈ S, a j • e j‖^2 = ∑ j ∈ S, ‖a j‖^2 := by
  classical
  apply Complex.ofReal_inj.mp
  have ih := (inner_self_eq_norm_sq_to_K (𝕜 := ℂ) (∑ j ∈ S, a j • e j))
  rw [Complex.ofReal_sum]
  have h : (↑(‖∑ j ∈ S, a j • e j‖^2 : ℝ) : ℂ) =
      ⟪∑ j ∈ S, a j • e j, ∑ j ∈ S, a j • e j⟫_ℂ := by rw [ih]; simp
  rw [h, sum_inner]
  refine sum_congr rfl fun j hj => ?_
  rw [inner_sum, sum_eq_single_of_mem j hj]
  · rw [inner_self_eq_norm_sq_to_K, norm_smul, labels.1 j hj]
    simp
  · intro k hk ne
    rw [inner_smul_left, inner_smul_right, labels.2 j hj k hk (Ne.symm ne)]
    simp

/-- Projection onto the target leaves a pointer vector. Ignoring the
pointer gives the squared norm of that vector, with no postselection. -/
theorem unread (S : Finset I) (P : I → H →ₗ[ℂ] H)
    (symm : ∀ j ∈ S, ∀ a b, ⟪a,P j b⟫_ℂ = ⟪P j a,b⟫_ℂ)
    (idem : ∀ j ∈ S, ∀ a, P j (P j a) = P j a)
    (hit : U x = z • y) (phase : ‖z‖ = 1)
    {e : I → D} (labels : marked S e) :
    ‖∑ j ∈ S, ⟪y,U (P j x)⟫_ℂ • e j‖^2 = ∑ j ∈ S, (‖P j x‖^2)^2 := by
  rw [separate _ _ labels]
  refine sum_congr rfl fun j hj => ?_
  rw [layer (P j) (symm j hj) (idem j hj) hit phase, norm_mul, phase]
  simp [Complex.norm_real]

/-- The midpoint collision probability for binomial weights.
Mathlib derives Nat.sum_range_choose_sq from Vandermonde's identity. -/
theorem binomial (n : ℕ) :
    ∑ j ∈ range (n+1), ((n.choose j:ℝ) / 2^n)^2 =
      ((2*n).choose n:ℝ) / 4^n := by
  have h : (∑ j ∈ range (n+1), (n.choose j:ℝ)^2) = ((2*n).choose n:ℝ) :=
    by exact_mod_cast Nat.sum_range_choose_sq n
  simp_rw [div_pow]
  rw [← sum_div, h, ← pow_mul, mul_comm n 2, pow_mul]
  norm_num

/-- The binomial layer law is an explicit hypothesis. No derivation
of the writer's spectrum, times or probabilities is assumed checked. -/
theorem midpoint (n : ℕ) (P : ℕ → H →ₗ[ℂ] H)
    (symm : ∀ j ∈ range (n+1), ∀ a b, ⟪a,P j b⟫_ℂ = ⟪P j a,b⟫_ℂ)
    (idem : ∀ j ∈ range (n+1), ∀ a, P j (P j a) = P j a)
    (hit : U x = z • y) (phase : ‖z‖ = 1)
    {e : ℕ → D} (labels : marked (range (n+1)) e)
    (law : ∀ j ∈ range (n+1), ‖P j x‖^2 = (n.choose j:ℝ) / 2^n) :
    ‖∑ j ∈ range (n+1), ⟪y,U (P j x)⟫_ℂ • e j‖^2 = ((2*n).choose n:ℝ) / 4^n := by
  rw [unread _ _ symm idem hit phase labels, ← binomial n]
  exact sum_congr rfl fun j hj => congrArg (fun t : ℝ => t^2) (law j hj)

end

#print axioms layer
#print axioms separate
#print axioms unread
#print axioms binomial
#print axioms midpoint

end Watch341
