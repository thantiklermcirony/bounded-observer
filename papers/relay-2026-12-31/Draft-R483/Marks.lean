import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.FieldTheory.Finite.Basic
namespace Marks483
open LinearMap Submodule
abbrev Bit := ZMod 2
variable {I E : Type} [AddCommGroup E] [Module Bit E]
def Hidden (L : I → E →ₗ[Bit] Bit) (K : E →ₗ[Bit] Bit) :=
  ∀ x, (∀ i, L i x = 0) → K x = 0
theorem stationChanges (L : I → E →ₗ[Bit] Bit) (K : E →ₗ[Bit] Bit)
    (h : K ∈ span Bit (Set.range L)) : Hidden L K := by
  intro x w
  induction h using Submodule.span_induction with
  | mem f h =>
    obtain ⟨i,rfl⟩ := h
    exact w i
  | zero => rfl
  | add f g _ _ u v => simp [u,v]
  | smul a f _ u => simp [u]
theorem noOtherChanges [Finite I] (L : I → E →ₗ[Bit] Bit) (K : E →ₗ[Bit] Bit)
    (h : Hidden L K) : K ∈ span Bit (Set.range L) := by
  apply mem_span_of_iInf_ker_le_ker
  intro x hx
  exact h x (fun i => (iInf_le (fun j => LinearMap.ker (L j)) i : (⨅ j, LinearMap.ker (L j)) ≤ LinearMap.ker (L i)) hx)
theorem exactClass [Finite I] (L : I → E →ₗ[Bit] Bit) (K : E →ₗ[Bit] Bit) :
    Hidden L K ↔ K ∈ span Bit (Set.range L) :=
  ⟨noOtherChanges L K, stationChanges L K⟩

theorem absent (P : Submodule Bit E) (v : E) (hv : v ∉ P) :
    ∃ g : E →ₗ[Bit] Bit, (∀ x ∈ P, g x = 0) ∧ g v = 1 := by
  obtain ⟨g,h,e⟩ := LinearMap.exists_extend_of_notMem (0 : P →ₗ[Bit] Bit) hv 1
  refine ⟨g, ?_,e⟩
  intro x hx
  exact DFunLike.congr_fun h ⟨x,hx⟩

theorem reference (P : Submodule Bit E) (v : E) :
    v ∈ P ↔ ∀ g : E →ₗ[Bit] Bit, (∀ x ∈ P, g x = 0) → g v = 0 := by
  refine ⟨fun hv _ h => h v hv, ?_⟩
  intro h
  by_contra n
  obtain ⟨g,u,p⟩ := absent P v n
  exact one_ne_zero (p.symm.trans (h g u))
end Marks483

#print axioms Marks483.stationChanges
#print axioms Marks483.noOtherChanges
#print axioms Marks483.exactClass
#print axioms Marks483.absent
#print axioms Marks483.reference
