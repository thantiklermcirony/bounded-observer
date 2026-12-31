import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.LinearAlgebra.SesquilinearForm.Basic
import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.LinearAlgebra.Prod
import Mathlib.Tactic.Group

namespace Inside519.Split

variable {𝕜 V : Type*} [Field 𝕜] [AddCommGroup V] [Module 𝕜 V]

/-- The plus space of the second involution. -/
def fixed (Z : V →ₗ[𝕜] V) : Submodule 𝕜 V := LinearMap.ker (Z - LinearMap.id)

theorem memFixed (Z : V →ₗ[𝕜] V) (v : V) : v ∈ fixed Z ↔ Z v = v := by
  rw [fixed, LinearMap.mem_ker, LinearMap.sub_apply, LinearMap.id_apply, sub_eq_zero]

theorem fixedPoint (Z : V →ₗ[𝕜] V) (u : fixed Z) : Z u = u := by
  exact (memFixed Z u).mp u.property

/-- Projection to the plus space, valid over any field of characteristic
different from two, in particular over both ℝ and ℂ. -/
def project (Z : V →ₗ[𝕜] V) (zz : ∀ v, Z (Z v) = v) : V →ₗ[𝕜] fixed Z :=
  ((2 : 𝕜)⁻¹ • (LinearMap.id + Z)).codRestrict (fixed Z) (by
    intro v
    rw [memFixed, LinearMap.smul_apply, LinearMap.add_apply, LinearMap.id_apply,
      map_smul, map_add, zz, add_comm (Z v)])

theorem projectValue (Z : V →ₗ[𝕜] V) (zz : ∀ v, Z (Z v) = v) (v : V) :
    (project Z zz v : V) = (2 : 𝕜)⁻¹ • (v + Z v) := by
  rfl

theorem plus [NeZero (2 : 𝕜)] (Z : V →ₗ[𝕜] V) (zz : ∀ v, Z (Z v) = v) (u : fixed Z) :
    project Z zz u = u := by
  apply Subtype.ext
  rw [projectValue, fixedPoint, ← two_smul 𝕜, inv_smul_smul₀ (NeZero.ne (2 : 𝕜))]

theorem minus (X Z : V →ₗ[𝕜] V) (zz : ∀ v, Z (Z v) = v)
    (anti : ∀ v, Z (X v) = -X (Z v)) (u : fixed Z) : project Z zz (X u) = 0 := by
  apply Subtype.ext
  rw [projectValue, anti, fixedPoint, add_neg_cancel, smul_zero]
  rfl

variable [NeZero (2 : 𝕜)]

/-- Two plus coordinates suffice to reconstruct the original vector.
No dimension or inner product is assumed. -/
def split (X Z : V →ₗ[𝕜] V) (xx : ∀ v, X (X v) = v) (zz : ∀ v, Z (Z v) = v)
    (anti : ∀ v, Z (X v) = -X (Z v)) : V ≃ₗ[𝕜] (fixed Z × fixed Z) where
  toLinearMap := (project Z zz).prod ((project Z zz).comp X)
  invFun := fun p => (p.1 : V) + X p.2
  left_inv := by
    intro v
    change (project Z zz v : V) + X (project Z zz (X v)) = v
    rw [projectValue, projectValue, map_smul, map_add, anti, map_neg,
      xx, xx, ← smul_add, show v + Z v + (v + -Z v) = v + v by abel,
      ← two_smul 𝕜, inv_smul_smul₀ (NeZero.ne (2 : 𝕜))]
  right_inv := by
    rintro ⟨u, w⟩
    change (project Z zz ((u : V) + X w), project Z zz (X ((u : V) + X w))) = (u, w)
    rw [map_add X, xx, map_add, map_add, plus, plus, minus X Z zz anti,
      minus X Z zz anti, add_zero, zero_add]

theorem coordinates (X Z : V →ₗ[𝕜] V) (xx : ∀ v, X (X v) = v) (zz : ∀ v, Z (Z v) = v)
    (anti : ∀ v, Z (X v) = -X (Z v)) (v : V) :
    split X Z xx zz anti v = (project Z zz v, project Z zz (X v)) := by
  rfl

theorem recover (X Z : V →ₗ[𝕜] V) (xx : ∀ v, X (X v) = v) (zz : ∀ v, Z (Z v) = v)
    (anti : ∀ v, Z (X v) = -X (Z v)) (p : fixed Z × fixed Z) :
    (split X Z xx zz anti).symm p = (p.1 : V) + X p.2 := by
  rfl

theorem swap (X Z : V →ₗ[𝕜] V) (xx : ∀ v, X (X v) = v) (zz : ∀ v, Z (Z v) = v)
    (anti : ∀ v, Z (X v) = -X (Z v)) (v : V) :
    split X Z xx zz anti (X v) = (split X Z xx zz anti v).swap := by
  rw [coordinates, coordinates, xx]
  rfl

theorem sign (X Z : V →ₗ[𝕜] V) (xx : ∀ v, X (X v) = v) (zz : ∀ v, Z (Z v) = v)
    (anti : ∀ v, Z (X v) = -X (Z v)) (v : V) :
    split X Z xx zz anti (Z v) =
      ((split X Z xx zz anti v).1, -(split X Z xx zz anti v).2) := by
  apply (split X Z xx zz anti).symm.injective
  rw [LinearEquiv.symm_apply_apply, recover]
  have h := congrArg Z ((split X Z xx zz anti).symm_apply_apply v)
  rw [recover, map_add, fixedPoint, anti, fixedPoint] at h
  simpa only [Submodule.coe_neg, map_neg] using h.symm

/-- A gate preserving both reference actions acts by the same linear
map on the two copies. It need not be invertible. -/
theorem gate (X Z : V →ₗ[𝕜] V) (xx : ∀ v, X (X v) = v) (zz : ∀ v, Z (Z v) = v)
    (anti : ∀ v, Z (X v) = -X (Z v)) (T : V →ₗ[𝕜] V)
    (tx : ∀ v, T (X v) = X (T v)) (tz : ∀ v, T (Z v) = Z (T v)) :
    ∃ S : fixed Z →ₗ[𝕜] fixed Z, ∀ v, split X Z xx zz anti (T v) =
      (S (split X Z xx zz anti v).1, S (split X Z xx zz anti v).2) := by
  have stable : ∀ v ∈ fixed Z, T v ∈ fixed Z := by
    intro v hv
    rw [memFixed, ← tz, (memFixed Z v).mp hv]
  refine ⟨T.restrict stable, ?_⟩
  intro v
  apply (split X Z xx zz anti).symm.injective
  rw [LinearEquiv.symm_apply_apply, recover]
  have h := congrArg T ((split X Z xx zz anti).symm_apply_apply v)
  rw [recover, map_add, tx] at h
  exact h.symm

end Inside519.Split

#print axioms Inside519.Split.memFixed
#print axioms Inside519.Split.fixedPoint
#print axioms Inside519.Split.projectValue
#print axioms Inside519.Split.plus
#print axioms Inside519.Split.minus
#print axioms Inside519.Split.coordinates
#print axioms Inside519.Split.recover
#print axioms Inside519.Split.swap
#print axioms Inside519.Split.sign
#print axioms Inside519.Split.gate
