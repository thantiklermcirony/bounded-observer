import Mathlib

noncomputable section
open Module
namespace Sector
variable {V : Type*} [AddCommGroup V] [Module ℂ V]
abbrev Op (V : Type*) [AddCommGroup V] [Module ℂ V] := Module.End ℂ V

/-- Vectors that remain in P under every laboratory operation. -/
def core (A : Subalgebra ℂ (Op V)) (P : Submodule ℂ V) : Submodule ℂ V where
  carrier := {v | ∀ X ∈ A, X v ∈ P}
  add_mem' := by
    intro u v hu hv X h
    rw [map_add]
    exact P.add_mem (hu X h) (hv X h)
  zero_mem' := by
    intro X _
    rw [map_zero]
    exact P.zero_mem
  smul_mem' := by
    intro c v hv X h
    rw [map_smul]
    exact P.smul_mem c (hv X h)

variable {A : Subalgebra ℂ (Op V)} {P : Submodule ℂ V}
  {K H X D : Op V} {v : V} {G : Set (Op V)}

theorem subset (A : Subalgebra ℂ (Op V)) (P : Submodule ℂ V) : core A P ≤ P := by
  intro v h
  exact h 1 A.one_mem

theorem closed (h : v ∈ core A P) (x : X ∈ A) : X v ∈ core A P := by
  intro Y y
  exact h (Y*X) (A.mul_mem y x)

def acts (P : Submodule ℂ V) (D X : Op V) := ∀ v ∈ P, D (X v) = X (D v)
def stable (P : Submodule ℂ V) (K : Op V) := ∀ v ∈ P, K v ∈ P

theorem extend (eq : A = Algebra.adjoin ℂ G) (h : ∀ X ∈ G, acts P D X)
    (x : X ∈ A) : acts (core A P) D X := by
  subst A
  induction x using Algebra.adjoin_induction with
  | mem Y y => exact fun u l => h Y y u (subset _ _ l)
  | algebraMap c =>
    intro u _
    change D (c • u) = c • D u
    rw [map_smul]
  | add Y Z _ _ y z =>
    intro u l
    simp only [LinearMap.add_apply, map_add, y u l, z u l]
  | mul Y Z _ hz y z =>
    intro u l
    rw [mul_apply_eq_comp, y _ (closed l hz), z u l, mul_apply_eq_comp]

theorem invariant (eq : A = Algebra.adjoin ℂ G) (h : ∀ X ∈ G, acts P (K-H) X)
    (lab : H ∈ A) (free : stable P K) : stable (core A P) K := by
  intro u l X x
  have a := extend eq h x u l
  simp only [LinearMap.sub_apply,map_sub] at a
  have b : X (K u) = K (X u) - H (X u) + X (H u) := by
    rw [a]
    abel
  rw [b]
  exact P.add_mem (P.sub_mem (free _ (l X x)) (l (H*X) (A.mul_mem lab x)))
    (l (X*H) (A.mul_mem x lab))

/-- P is the smallest K-invariant space generated from a laboratory-stable S. -/
def generated (S P : Submodule ℂ V) (K : Op V) :=
  S ≤ P ∧ stable P K ∧ ∀ Q : Submodule ℂ V, S ≤ Q → stable Q K → P ≤ Q

theorem fills {S : Submodule ℂ V} (initial : ∀ X ∈ A, stable S X)
    (free : generated S P K) (eq : A = Algebra.adjoin ℂ G)
    (lab : H ∈ A) (h : ∀ X ∈ G, acts P (K-H) X) : core A P = P := by
  apply le_antisymm (subset A P)
  apply free.2.2 _ _ (invariant eq h lab free.2.1)
  intro u l X x
  exact free.1 (initial X x u l)

/-- Agreement on generators propagates through the entire reachable algebra. -/
theorem inside {S : Submodule ℂ V} (initial : ∀ X ∈ A, stable S X)
    (free : generated S P K) (eq : A = Algebra.adjoin ℂ G)
    (lab : H ∈ A) (h : ∀ X ∈ G, acts P (K-H) X) :
    ∀ X ∈ A, stable P X ∧ acts P (K-H) X := by
  have u := fills initial free eq lab h
  intro Y y
  have c := extend eq h y
  rw [u] at c
  refine ⟨?_, c⟩
  intro w hw
  have r : w ∈ core A P := u.symm ▸ hw
  exact r Y y

end Sector

#print axioms Sector.subset
#print axioms Sector.closed
#print axioms Sector.extend
#print axioms Sector.invariant
#print axioms Sector.fills
#print axioms Sector.inside
