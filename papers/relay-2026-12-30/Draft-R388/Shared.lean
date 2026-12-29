import Mathlib

/-! Linear reduction of a common unresolved motion. -/
namespace Shared388
open scoped RealInnerProductSpace
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (b : V → V → V) (N : Submodule ℝ V)

/-- The component orthogonal to the hidden subspace commutes with it. -/
theorem residual
    (inv : ∀ x y z, ⟪b x y,z⟫ = ⟪x,b y z⟫)
    (sub : ∀ x y z, b (x-y) z = b x z - b y z)
    (closed : ∀ x ∈ N, ∀ y ∈ N, b x y ∈ N)
    (h q : V) (qN : q ∈ N) (stable : ∀ x ∈ N, b h x ∈ N)
    (orth : ∀ y ∈ N, ⟪h-q,y⟫ = 0) :
    ∀ x ∈ N, b (h-q) x = 0 := by
  intro x hx
  have hin : b (h-q) x ∈ N := by
    rw [sub]
    exact N.sub_mem (stable x hx) (closed q qN x hx)
  have ho : ⟪b (h-q) x,b (h-q) x⟫ = 0 := by
    rw [inv]
    exact orth _ (closed x hx _ hin)
  exact inner_self_eq_zero.mp ho

theorem unique_minimum (x : V) (orth : ∀ y ∈ N, ⟪x,y⟫ = 0)
    (y : V) (hy : y ∈ N) (nonzero : y ≠ 0) :
    ‖x‖^2 < ‖x+y‖^2 := by
  rw [norm_add_sq_real,orth _ hy]
  have pos : 0 < ‖y‖ := norm_pos_iff.mpr nonzero
  nlinarith

/-- Algebraic core of the projection into motions surviving repeated brackets. -/
def staying (L : V →ₗ[ℝ] V) : Submodule ℝ V where
  carrier := {x | ∀ j : ℕ, (L^j) x ∈ N}
  zero_mem' := by intro j; simp
  add_mem' := by
    intro x y hx hy j
    rw [map_add]
    exact N.add_mem (hx j) (hy j)
  smul_mem' := by
    intro c x hx j
    rw [map_smul]
    exact N.smul_mem c (hx j)

theorem invariant_space (L : V →ₗ[ℝ] V) :
    staying N L ≤ N ∧ ∀ x ∈ staying N L, L x ∈ staying N L := by
  constructor
  · intro x hx
    simpa using hx 0
  intro x hx j
  have e := hx (j+1)
  rw [pow_succ] at e
  exact e

theorem maximal_space (L : V →ₗ[ℝ] V) (W : Submodule ℝ V)
    (sub : W ≤ N) (stable : ∀ x ∈ W, L x ∈ W) : W ≤ staying N L := by
  intro x hx j
  apply sub
  induction j with
  | zero => simpa
  | succ j ih =>
    rw [pow_succ']
    exact stable _ ih

end Shared388
#print axioms Shared388.residual
#print axioms Shared388.unique_minimum
#print axioms Shared388.invariant_space
#print axioms Shared388.maximal_space
