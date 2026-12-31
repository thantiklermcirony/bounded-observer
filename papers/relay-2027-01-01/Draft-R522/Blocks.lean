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

namespace Inside522.Blocks

open Module

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V] (T : Module.End K V)

/-- The images of successive powers form a descending filtration. -/
theorem descending (i j : ℕ) (le : i ≤ j) :
    LinearMap.range (T^j) ≤ LinearMap.range (T^i) := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le le
  rw [pow_add, Module.End.mul_eq_comp]
  exact LinearMap.range_comp_le_range _ _

variable [FiniteDimensional K V]

/-- If the current image contains the entire kernel, applying T to
that image lowers its dimension by precisely the original nullity. -/
theorem step (i : ℕ) (inside : T.ker ≤ LinearMap.range (T^i)) :
    finrank K (LinearMap.range (T^(i+1))) + finrank K T.ker =
      finrank K (LinearMap.range (T^i)) := by
  have h := (T.comp (LinearMap.range (T^i)).subtype).finrank_range_add_finrank_ker
  rw [LinearMap.ker_comp, (Submodule.comapSubtypeEquivOfLe inside).finrank_eq,
    LinearMap.range_comp, Submodule.range_subtype] at h
  rw [pow_succ', Module.End.mul_eq_comp, LinearMap.range_comp]
  exact h

/-- A terminal kernel inclusion gives the rank at every earlier step,
even without assuming nilpotence. -/
theorem filtration (n : ℕ) (inside : T.ker ≤ LinearMap.range (T^(n-1)))
    (i : ℕ) (le : i ≤ n) :
    finrank K (LinearMap.range (T^i)) + i * finrank K T.ker = finrank K V := by
  induction i with
  | zero =>
    rw [pow_zero, Module.End.one_eq_id, LinearMap.range_id, finrank_top, zero_mul, add_zero]
  | succ i ih =>
    have sub := inside.trans (descending T i (n-1) (by omega))
    rw [Nat.succ_mul, add_comm (i * finrank K T.ker), ← add_assoc, step T i sub]
    exact ih (by omega)

/-- For a nilpotent endomorphism the last image vanishes, so the whole
space has dimension n times the kernel dimension. This holds in every
characteristic, including characteristic three. -/
theorem dimension (n : ℕ) (nil : T^n = 0) (inside : T.ker ≤ LinearMap.range (T^(n-1))) :
    finrank K V = n * finrank K T.ker := by
  have h := filtration T n inside n le_rfl
  rw [nil, LinearMap.range_zero, finrank_bot, zero_add] at h
  exact h.symm

theorem divides (n : ℕ) (nil : T^n = 0) (inside : T.ker ≤ LinearMap.range (T^(n-1))) :
    n ∣ finrank K V := by
  exact ⟨finrank K T.ker, dimension T n nil inside⟩

end Inside522.Blocks

#print axioms Inside522.Blocks.descending
#print axioms Inside522.Blocks.step
#print axioms Inside522.Blocks.filtration
#print axioms Inside522.Blocks.dimension
#print axioms Inside522.Blocks.divides
