import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/- An exact two-moment compression in a code of more than half dimension.
   Complex spaces can be viewed over the reals, doubling both dimensions. -/
namespace Repair
open Module
open scoped InnerProductSpace
variable {U V : Type*} [NormedAddCommGroup U] [InnerProductSpace ℝ U]
  [NormedAddCommGroup V] [InnerProductSpace ℝ V] [FiniteDimensional ℝ V]

theorem overlap (W : U →ₗ[ℝ] V) (L : V →ₗ[ℝ] U)
    (left : ∀ x, L (W x) = x) (F : U →ₗ[ℝ] V) (ker : ∀ x, L (F x) = 0)
    (high : finrank ℝ V < 2 * finrank ℝ U) :
    ∃ x, x ≠ 0 ∧ F x = 0 := by
  have hsur : Function.Surjective L := fun x => ⟨W x, left x⟩
  have hd := L.finrank_range_add_finrank_ker
  rw [LinearMap.range_eq_top.mpr hsur, finrank_top] at hd
  by_contra! h
  let f := F.codRestrict (LinearMap.ker L) (fun x => LinearMap.mem_ker.mpr (ker x))
  have hi : Function.Injective f := by
    intro x y e
    have eq : F x = F y := congrArg Subtype.val e
    by_contra ne
    exact h (x-y) (sub_ne_zero.mpr ne) (by rw [map_sub,eq,sub_self])
  have := LinearMap.finrank_le_finrank_of_injective hi
  omega

theorem two_moments (W : U →ₗ[ℝ] V) (L : V →ₗ[ℝ] U) (E : V →ₗ[ℝ] V)
    (adj : ∀ x y, ⟪W x,y⟫_ℝ = ⟪x,L y⟫_ℝ)
    (symm : ∀ x y, ⟪E x,y⟫_ℝ = ⟪x,E y⟫_ℝ)
    (left : ∀ x, L (W x) = x)
    (a b : ℝ) (m1 : ∀ x, L (E (W x)) = a • x)
    (m2 : ∀ x, L (E (E (W x))) = b • x)
    (high : finrank ℝ V < 2 * finrank ℝ U) :
    ∀ x, E (W x) = a • W x := by
  let F := E.comp W - a • W
  have act (x : U) : F x = E (W x) - a • W x := rfl
  have ker (x : U) : L (F x) = 0 := by
    rw [act, map_sub, map_smul, m1, left, sub_self]
  have var (x : U) : ⟪F x,F x⟫_ℝ = (b-a*a) * ⟪x,x⟫_ℝ := by
    calc
      _ = ⟪E (W x) - a • W x,F x⟫_ℝ := by rw [← act]
      _ = ⟪x,L (E (F x))⟫_ℝ := by
        rw [inner_sub_left, real_inner_smul_left, symm, adj, adj, ker, inner_zero_right,
          mul_zero, sub_zero]
      _ = _ := by
        rw [act, map_sub, map_smul, map_sub, map_smul, m2, m1, inner_sub_right,
          real_inner_smul_right, real_inner_smul_right, real_inner_smul_right]
        ring
  obtain ⟨u,hu,hz⟩ := overlap W L left F ker high
  have h0 := var u
  rw [hz,inner_zero_left] at h0
  have hcoef := (mul_eq_zero.mp h0.symm).resolve_right (inner_self_ne_zero.mpr hu)
  intro x
  have h := var x
  rw [hcoef,zero_mul] at h
  have f0 := inner_self_eq_zero.mp h
  rw [act] at f0
  exact sub_eq_zero.mp f0

end Repair
#print axioms Repair.overlap
#print axioms Repair.two_moments
