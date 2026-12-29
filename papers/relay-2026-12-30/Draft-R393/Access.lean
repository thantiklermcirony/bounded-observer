import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.LinearMap
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic.Linarith

/-! Core rank and positive-space argument behind Access (3). -/
namespace Access393
open Module LinearMap
variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]
local notation "Op" => V →ₗ[K] V

theorem sumBound (f g : Op) :
    finrank K ↥(range (f+g)) ≤ finrank K ↥(range f) + finrank K ↥(range g) := by
  have h := Submodule.finrank_mono (range_add_le f g)
  have t := Submodule.finrank_sup_add_finrank_inf_eq (range f) (range g)
  omega

theorem step (f g a b : Op) :
    finrank K ↥(range (f.comp a - g.comp b)) ≤
    finrank K ↥(range (f-g)) + finrank K ↥(range (a-b)) := by
  have h : f.comp a - g.comp b = (f-g).comp a + g.comp (a-b) := by
    rw [LinearMap.sub_comp, LinearMap.comp_sub]
    abel
  rw [h]
  apply (sumBound _ _).trans
  apply Nat.add_le_add
  · exact Submodule.finrank_mono (range_comp_le_range a (f-g))
  · rw [range_comp]
    exact Submodule.finrank_map_le g (range (a-b))

def flow (f : ℕ → Op) : ℕ → Op
  | 0 => LinearMap.id
  | n + 1 => (f n).comp (flow f n)

theorem rounds (f g : ℕ → Op) (r : ℕ)
    (cost : ∀ j, finrank K ↥(range (f j - g j)) ≤ r) (m : ℕ) :
    finrank K ↥(range (flow f m - flow g m)) ≤ m*r := by
  induction m with
  | zero => rw [flow, flow, sub_self, LinearMap.range_zero, finrank_bot]; exact Nat.zero_le _
  | succ n ih =>
    simp only [flow, Nat.succ_mul, Nat.add_comm (n*r)]
    exact (step _ _ _ _).trans (Nat.add_le_add (cost n) ih)

/-- A subspace on which some event gives a strictly different
value for every nonzero input avoids the kernel of f - g. -/
theorem visible (f g : Op) (s : Submodule K V) {α : Type*}
    (event : V → α) (test : ∀ x ∈ s, x ≠ 0 → event (f x) ≠ event (g x)) :
    finrank K s ≤ finrank K ↥(range (f - g)) := by
  have hi : s ⊓ ker (f-g) = ⊥ := by
    apply le_bot_iff.mp
    intro x hx
    obtain ⟨h1,h2⟩ := Submodule.mem_inf.mp hx
    have he : f x = g x := sub_eq_zero.mp (mem_ker.mp h2)
    rw [Submodule.mem_bot]
    by_contra hn
    exact test x h1 hn (congrArg event he)
  have h := Submodule.finrank_sup_add_finrank_inf_eq s (ker (f-g))
  rw [hi] at h
  simp only [finrank_bot, Nat.add_zero] at h
  have t := (s ⊔ ker (f-g)).finrank_le
  have r := (f-g).finrank_range_add_finrank_ker
  omega

theorem budget (f g : ℕ → Op) (d r m : ℕ)
    (cost : ∀ j, finrank K ↥(range (f j - g j)) ≤ d*r)
    (s : Submodule K V) {α : Type*} (event : V → α)
    (test : ∀ x ∈ s, x ≠ 0 → event (flow f m x) ≠ event (flow g m x)) :
    finrank K s ≤ m*(d*r) :=
  (visible _ _ s event test).trans (rounds f g _ cost m)

end Access393

#print axioms Access393.sumBound
#print axioms Access393.step
#print axioms Access393.rounds
#print axioms Access393.visible
#print axioms Access393.budget
