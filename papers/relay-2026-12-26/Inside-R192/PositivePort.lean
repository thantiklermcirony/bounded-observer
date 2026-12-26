import Mathlib.Analysis.InnerProductSpace.Adjoint
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace PositivePort
noncomputable section
open scoped InnerProductSpace
variable {X Y : Type*} [NormedAddCommGroup X] [InnerProductSpace ℂ X]
    [NormedAddCommGroup Y] [InnerProductSpace ℂ Y]

/- The readout U sends coefficients X to the local record Y.  The measured
   current is the quadratic form of J.  Coefficients in ker U are dark. -/
theorem darkKernel (U : X →ₗ[ℂ] Y) (J : X →ₗ[ℂ] X)
    (sym : J.IsSymmetric) (C : ℝ) (bound : ∀ x, ‖⟪x, J x⟫_ℂ‖ ≤ C * ‖U x‖^2) :
    LinearMap.ker U ≤ LinearMap.ker J := by
  intro x hx
  change U x = 0 at hx
  change J x = 0
  have dark : ⟪x, J x⟫_ℂ = 0 := by
    have h := bound x
    simpa [hx] using h
  by_contra bad
  have hn : 0 < ‖⟪J x, J x⟫_ℂ‖ :=
    norm_pos_iff.mpr (fun h => bad (inner_self_eq_zero.mp h))
  let t := (C * ‖U (J x)‖^2 + 1) / ‖⟪J x, J x⟫_ℂ‖
  let z := J x + (t : ℂ) • x
  have hz : U z = U (J x) := by simp [z, hx]
  have e : ⟪z, J z⟫_ℂ - ⟪J x, J (J x)⟫_ℂ =
      (↑(2 * t) : ℂ) * ⟪J x, J x⟫_ℂ := by
    simp only [z, map_add, map_smul, inner_add_left, inner_add_right,
      inner_smul_left, inner_smul_right, Complex.conj_ofReal, dark,
      ← sym x (J x), Complex.ofReal_mul, Complex.ofReal_ofNat]
    ring
  have h := (norm_sub_le ⟪z, J z⟫_ℂ ⟪J x, J (J x)⟫_ℂ).trans
    (add_le_add (bound z) (bound (J x)))
  rw [hz, e, norm_mul, Complex.norm_real, Real.norm_eq_abs] at h
  have h' := (mul_le_mul_of_nonneg_right (le_abs_self (2*t)) hn.le).trans h
  have ht : t * ‖⟪J x, J x⟫_ℂ‖ = C * ‖U (J x)‖^2 + 1 := div_mul_cancel₀ _ hn.ne'
  linarith only [h', ht]

theorem currentFactor [FiniteDimensional ℂ X] [FiniteDimensional ℂ Y]
    (U : X →ₗ[ℂ] Y) (onto : Function.Surjective U) (J : X →ₗ[ℂ] X)
    (sym : J.IsSymmetric) (dark : LinearMap.ker U ≤ LinearMap.ker J) :
    ∃ A : Y →ₗ[ℂ] Y, A.IsSymmetric ∧
      (∀ x y, ⟪U x, A (U y)⟫_ℂ = ⟪x, J y⟫_ℂ) ∧
      (∀ D : Y →ₗ[ℂ] Y, (∀ x y, ⟪U x, D (U y)⟫_ℂ = ⟪x, J y⟫_ℂ) → D = A) := by
  obtain ⟨S,hS⟩ := U.exists_rightInverse_of_surjective
    (LinearMap.range_eq_top.mpr onto)
  have sect (x : Y) : U (S x) = x := DFunLike.congr_fun hS x
  have forget (x : X) : J (S (U x)) = J x := by
    have h : S (U x) - x ∈ LinearMap.ker U := by
      rw [LinearMap.mem_ker, map_sub, sect, sub_self]
    exact sub_eq_zero.mp (by rw [← map_sub]; exact dark h)
  let A := (LinearMap.adjoint S).comp (J.comp S)
  have pairing (x y : Y) : ⟪x, A y⟫_ℂ = ⟪S x, J (S y)⟫_ℂ :=
    LinearMap.adjoint_inner_right S x (J (S y))
  have acts (x y : X) : ⟪U x, A (U y)⟫_ℂ = ⟪x, J y⟫_ℂ := by
    rw [pairing, forget, ← sym, forget, sym]
  refine ⟨A, ?_, acts, ?_⟩
  · intro x y
    rw [pairing, ← sym]
    exact LinearMap.adjoint_inner_left S y (J (S x))
  · intro D h
    apply LinearMap.ext
    intro y
    obtain ⟨v,rfl⟩ := onto y
    apply ext_inner_left ℂ
    intro x
    obtain ⟨u,rfl⟩ := onto x
    rw [h, acts]

theorem pairingKernel (U W : X →ₗ[ℂ] Y) (onto : Function.Surjective U)
    (eq : ∀ x y, ⟪U x, W y⟫_ℂ = ⟪W x, U y⟫_ℂ) :
    LinearMap.ker U ≤ LinearMap.ker W := by
  intro y hy
  change U y = 0 at hy
  change W y = 0
  obtain ⟨x,hx⟩ := onto (W y)
  have e := eq x y
  rw [hx, hy, inner_zero_right] at e
  exact inner_self_eq_zero.mp e

theorem hermitianFactor (U W : X →ₗ[ℂ] Y) (onto : Function.Surjective U)
    (eq : ∀ x y, ⟪U x, W y⟫_ℂ = ⟪W x, U y⟫_ℂ) :
    ∃ B : Y →ₗ[ℂ] Y, B.IsSymmetric ∧ (∀ x, B (U x) = W x) ∧
      (∀ D : Y →ₗ[ℂ] Y, (∀ x, D (U x) = W x) → D = B) := by
  obtain ⟨S,hS⟩ := U.exists_rightInverse_of_surjective
    (LinearMap.range_eq_top.mpr onto)
  have sect (x : Y) : U (S x) = x := DFunLike.congr_fun hS x
  let B := W.comp S
  have acts (x : X) : B (U x) = W x := by
    have h : S (U x) - x ∈ LinearMap.ker U := by
      rw [LinearMap.mem_ker, map_sub, sect, sub_self]
    rw [show B (U x) = W (S (U x)) from rfl, ← sub_eq_zero, ← map_sub]
    exact pairingKernel U W onto eq h
  refine ⟨B, ?_, acts, ?_⟩
  · intro x y
    obtain ⟨u,rfl⟩ := onto x
    obtain ⟨v,rfl⟩ := onto y
    rw [acts, acts, eq]
  · intro D h
    apply LinearMap.ext
    intro x
    obtain ⟨u,rfl⟩ := onto x
    rw [h,acts]

variable {ι : Type*} [Fintype ι]

/- E and P act on wave coefficients.  In a basis of modes these are the
   diagonal multipliers by energies and momentum components.  The continuity
   equation below is the polarized coefficient identity, before descent. -/
def Continuity (U : X →ₗ[ℂ] Y) (J : ι → X →ₗ[ℂ] X)
    (E : X →ₗ[ℂ] X) (P : ι → X →ₗ[ℂ] X) : Prop :=
  ∀ x y, ⟪U x, U (E y)⟫_ℂ - ⟪U (E x), U y⟫_ℂ =
    ∑ j, (⟪x, J j (P j y)⟫_ℂ - ⟪P j x, J j y⟫_ℂ)

def residual (U : X →ₗ[ℂ] Y) (A : ι → Y →ₗ[ℂ] Y)
    (E : X →ₗ[ℂ] X) (P : ι → X →ₗ[ℂ] X) : X →ₗ[ℂ] Y :=
  U.comp E - ∑ j, (A j).comp (U.comp (P j))

theorem residualPairing (U : X →ₗ[ℂ] Y) (A : ι → Y →ₗ[ℂ] Y)
    (J : ι → X →ₗ[ℂ] X) (E : X →ₗ[ℂ] X) (P : ι → X →ₗ[ℂ] X)
    (sym : ∀ j, (A j).IsSymmetric)
    (pair : ∀ j x y, ⟪U x, A j (U y)⟫_ℂ = ⟪x, J j y⟫_ℂ)
    (carry : Continuity U J E P) (x y : X) :
    ⟪U x, residual U A E P y⟫_ℂ = ⟪residual U A E P x, U y⟫_ℂ := by
  have move (j : ι) : ⟪A j (U (P j x)), U y⟫_ℂ = ⟪P j x, J j y⟫_ℂ :=
    (sym j _ _).trans (pair j _ _)
  have h := carry x y
  rw [Finset.sum_sub_distrib] at h
  simp only [residual, LinearMap.sub_apply, LinearMap.comp_apply, LinearMap.sum_apply,
    inner_sub_left, inner_sub_right, inner_sum, sum_inner, move, pair]
  rw [sub_eq_iff_eq_add.mp h]
  ring

theorem eigenmode (U : X →ₗ[ℂ] Y) (A : ι → Y →ₗ[ℂ] Y)
    (B : Y →ₗ[ℂ] Y) (E : X →ₗ[ℂ] X) (P : ι → X →ₗ[ℂ] X)
    (acts : ∀ x, B (U x) = residual U A E P x)
    (x : X) (e : ℝ) (p : ι → ℝ)
    (energy : E x = (e : ℂ) • x) (mom : ∀ j, P j x = (p j : ℂ) • x) :
    (e : ℂ) • U x = B (U x) + ∑ j, (p j : ℂ) • A j (U x) := by
  simp only [acts, residual, LinearMap.sub_apply, LinearMap.comp_apply, LinearMap.sum_apply,
    energy, mom, map_smul, sub_add_cancel]

theorem portToPencil [FiniteDimensional ℂ X] [FiniteDimensional ℂ Y]
    (U : X →ₗ[ℂ] Y) (onto : Function.Surjective U)
    (J : ι → X →ₗ[ℂ] X) (E : X →ₗ[ℂ] X) (P : ι → X →ₗ[ℂ] X)
    (sym : ∀ j, (J j).IsSymmetric) (C : ι → ℝ)
    (bound : ∀ j x, ‖⟪x, J j x⟫_ℂ‖ ≤ C j * ‖U x‖^2)
    (carry : Continuity U J E P) :
    ∃ (A : ι → Y →ₗ[ℂ] Y) (B : Y →ₗ[ℂ] Y),
      (∀ j, (A j).IsSymmetric) ∧ B.IsSymmetric ∧
      (∀ j x y, ⟪U x, A j (U y)⟫_ℂ = ⟪x, J j y⟫_ℂ) ∧
      (∀ x, B (U x) = residual U A E P x) ∧
      (∀ x (e : ℝ) (p : ι → ℝ), E x = (e : ℂ) • x →
        (∀ j, P j x = (p j : ℂ) • x) →
        (e : ℂ) • U x = B (U x) + ∑ j, (p j : ℂ) • A j (U x)) ∧
      (∀ (D : ι → Y →ₗ[ℂ] Y) (F : Y →ₗ[ℂ] Y),
        (∀ j x y, ⟪U x, D j (U y)⟫_ℂ = ⟪x, J j y⟫_ℂ) →
        (∀ x, F (U x) = residual U D E P x) → D = A ∧ F = B) := by
  choose A hA using fun j =>
    currentFactor U onto (J j) (sym j) (darkKernel U (J j) (sym j) (C j) (bound j))
  have adj := fun j => (hA j).1
  have pair := fun j => (hA j).2.1
  obtain ⟨B,adjB,acts,uniq⟩ := hermitianFactor U (residual U A E P) onto
    (residualPairing U A J E P adj pair carry)
  refine ⟨A, B, adj, adjB, pair, acts, eigenmode U A B E P acts, ?_⟩
  intro D F q r
  have h : D = A := funext (fun j => (hA j).2.2 _ (q j))
  rw [h] at r
  exact ⟨h, uniq F r⟩

end

end PositivePort

#print axioms PositivePort.darkKernel
#print axioms PositivePort.currentFactor
#print axioms PositivePort.pairingKernel
#print axioms PositivePort.hermitianFactor
#print axioms PositivePort.residualPairing
#print axioms PositivePort.eigenmode
#print axioms PositivePort.portToPencil
