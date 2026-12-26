import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.Normed.Module.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace Step
noncomputable section
variable {V : Type} [NormedAddCommGroup V] [NormedSpace ℝ V]

-- Only the forward stability test and the inverse causal test are required.
def Good (C P : Set V) (g : V ≃ₗ[ℝ] V) : Prop :=
  (∀ x ∈ P, g x ∈ P) ∧ (∀ x ∈ C, g.symm x ∈ C)

def Reach (C P : Set V) (e v : V) : Prop :=
  ∃ g : V ≃ₗ[ℝ] V, Good C P g ∧ g e = v

structure Tests (C P : Set V) (e : V) (r : ℝ) : Prop where
  plus : ∀ x ∈ C, ∀ y ∈ C, x+y ∈ C
  scale : ∀ x ∈ C, ∀ a : ℝ, 0 ≤ a → a • x ∈ C
  unit : ∀ x ∈ C, ∃ M : ℝ, 0 < M ∧ M • e - x ∈ C
  clock : e ∈ P
  cone : ∀ x ∈ P, ∀ a : ℝ, 0 < a → a • x ∈ P
  closed : IsClosed P
  radius : 0 < r
  localMove : ∀ u ∈ C, r • e - u ∈ C → Reach C P e (e+u)

variable {C P : Set V} {e v u : V} {r : ℝ}

theorem next (a : Tests C P e r) (atV : Reach C P e v)
    (hu : u ∈ C) (small : r • v - u ∈ C) : Reach C P e (v+u) := by
  obtain ⟨g,⟨gp,gc⟩,rfl⟩ := atV
  have d := gc _ small
  rw [map_sub,map_smul,g.symm_apply_apply] at d
  obtain ⟨h,⟨hp,hc⟩,eq⟩ := a.localMove _ (gc _ hu) d
  refine ⟨h.trans g,⟨fun x hx => gp _ (hp x hx),fun x hx => hc _ (gc x hx)⟩,?_⟩
  change g (h e) = _
  rw [eq,map_add,g.apply_symm_apply]

theorem repeatStep (a : Tests C P e r) (hu : u ∈ C) (small : r • e - u ∈ C)
    (n : ℕ) : Reach C P e (e+(n : ℝ) • u) := by
  induction n with
  | zero =>
    simp only [Nat.cast_zero,zero_smul,add_zero]
    exact ⟨LinearEquiv.refl ℝ V,⟨fun _ h => h,fun _ h => h⟩,rfl⟩
  | succ n ih =>
    have m := a.scale _ (a.scale _ hu n (Nat.cast_nonneg n)) r a.radius.le
    have h := a.plus _ m _ small
    rw [← add_sub_assoc,add_comm _ (r • e),← smul_add] at h
    rw [Nat.cast_succ,add_smul,one_smul,← add_assoc]
    exact next a ih hu h

theorem smallStable (a : Tests C P e r) (hu : u ∈ C)
    (small : r • e - u ∈ C) : u ∈ P := by
  have h := ((tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)).smul_const e).add_const u
  rw [zero_smul,zero_add] at h
  apply a.closed.mem_of_tendsto h
  apply Filter.Eventually.of_forall
  intro n
  obtain ⟨g,⟨gp,_⟩,eq⟩ := repeatStep a hu small (n+1)
  have p := gp _ a.clock
  rw [eq,Nat.cast_succ] at p
  have pos : 0 < (n : ℝ)+1 := add_pos_of_nonneg_of_pos (Nat.cast_nonneg n) zero_lt_one
  have res := a.cone _ p _ (inv_pos.mpr pos)
  rw [smul_add,inv_smul_smul₀ pos.ne'] at res
  simpa only [one_div] using res

theorem reachCone (a : Tests C P e r) : C ⊆ P := by
  intro x hx
  obtain ⟨M,hm,d⟩ := a.unit _ hx
  have pos := div_pos a.radius hm
  have small := a.scale _ d _ pos.le
  rw [smul_sub,smul_smul,div_mul_cancel₀ _ hm.ne'] at small
  have u := smallStable a (a.scale _ hx _ pos.le) small
  have back := a.cone _ u _ (inv_pos.mpr pos)
  rwa [inv_smul_smul₀ pos.ne'] at back

theorem equal (a : Tests C P e r) (slow : P ⊆ C) : P = C :=
  Set.Subset.antisymm slow (reachCone a)

theorem budget (a : Tests C P e r) (hu : u ∈ C) (small : r • e - u ∈ C)
    (p : V →ₗ[ℝ] ℝ) (spectral : ∀ v ∈ P, 0 ≤ p v) (n : ℕ) :
    (n : ℝ) * (-p u) ≤ p e := by
  obtain ⟨g,⟨gp,_⟩,eq⟩ := repeatStep a hu small n
  have d := spectral _ (gp _ a.clock)
  rw [eq,map_add,map_smul,smul_eq_mul] at d
  linarith

end
end Step

#print axioms Step.next
#print axioms Step.repeatStep
#print axioms Step.smallStable
#print axioms Step.reachCone
#print axioms Step.equal
#print axioms Step.budget
