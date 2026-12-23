import Mathlib
namespace JointGeometry
open LinearMap Module
variable {E : Type} [AddCommGroup E] [Module ℝ E] [FiniteDimensional ℝ E]

theorem rankDichotomy
    (C : E →ₗ[ℝ] E →ₗ[ℝ] E) (comm : ∀ a b, C a b = C b a)
    (dim : finrank ℝ E = 6)
    (size : ∀ z, z ≠ 0 → finrank ℝ (ker (C z)) ≤ 3)
    (thin : ∀ W : Submodule ℝ E, (∀ z ∈ W, 3 ≤ finrank ℝ (ker (C z))) →
      finrank ℝ W ≤ 1)
    (U V : E →ₗ[ℝ] E) (a d : E)
    (momentum : ∀ x, C d (U x) - C a (V x) = (-2:ℝ) • x)
    (cross : ∀ x y, C (V x) (U y) = C (V y) (U x)) :
    U = 0 ∨ Function.Bijective U := by
  by_cases hu : U = 0
  · exact Or.inl hu
  right
  suffices inj : Function.Injective U from ⟨inj, LinearMap.injective_iff_surjective.mp inj⟩
  by_contra bad
  have ne : ker U ≠ ⊥ := fun h => bad (LinearMap.ker_eq_bot.mp h)
  let v : ker U →ₗ[ℝ] E := V.comp (ker U).subtype
  have hv : Function.Injective v := by
    intro x y eq
    change V x.val = V y.val at eq
    have z := momentum (x.val-y.val)
    simp only [map_sub, eq, mem_ker.mp x.property, mem_ker.mp y.property, map_zero, sub_self] at z
    exact Subtype.ext (sub_eq_zero.mp ((smul_eq_zero.mp z.symm).resolve_left (by norm_num)))
  have ann : ∀ z ∈ range v, range U ≤ ker (C z) := by
    rintro z ⟨x,rfl⟩ w ⟨y,rfl⟩
    rw [mem_ker]
    change C (V x.val) (U y) = 0
    rw [cross, mem_ker.mp x.property, map_zero]
  obtain ⟨x,hx,x0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot ne
  let x' : ker U := ⟨x,hx⟩
  have vx : v x' ≠ 0 := by
    intro h
    have ex : x' = 0 := hv (by rw [h,map_zero])
    exact x0 (congrArg Subtype.val ex)
  have small := (Submodule.finrank_mono (ann (v x') ⟨x',rfl⟩)).trans (size _ vx)
  have yex : ∃ y, U y ≠ 0 := by
    by_contra! no
    exact hu (LinearMap.ext no)
  obtain ⟨y,hy⟩ := yex
  have swap : range v ≤ ker (C (U y)) := by
    intro z hz
    rw [mem_ker, comm]
    exact mem_ker.mp (ann z hz (show U y ∈ range U from ⟨y,rfl⟩))
  have small₂ := (Submodule.finrank_mono swap).trans (size _ hy)
  have eqv : finrank ℝ (ker U) = finrank ℝ (range v) :=
    (LinearEquiv.ofInjective v hv).finrank_eq
  have tot := U.finrank_range_add_finrank_ker
  have big : 3 ≤ finrank ℝ (range U) := by omega
  have tiny := thin (range v) (fun z hz =>
    big.trans (Submodule.finrank_mono (ann z hz)))
  omega

#print axioms rankDichotomy
end JointGeometry
