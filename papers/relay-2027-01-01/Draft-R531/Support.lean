import Mathlib.LinearAlgebra.Dimension.RankNullity
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside531.Support
open Module Submodule

variable {F W : Type} [Field F]
    [AddCommGroup W] [Module F W] [FiniteDimensional F W]

theorem sectionSize (T : Submodule F W) (l : W →ₗ[F] F)
    (x : W) (hx : x ∈ T) (hn : l x ≠ 0) :
    finrank F (T ⊓ l.ker : Submodule F W) + 1 = finrank F T := by
  have ht : (T ⊓ l.ker : Submodule F W) < T := by
    refine lt_of_le_not_ge inf_le_left ?_
    intro bad
    exact hn (LinearMap.mem_ker.mp (bad hx).2)
  have gap := Submodule.finrank_lt_finrank_of_lt ht
  have sum := Submodule.finrank_sup_add_finrank_inf_eq T l.ker
  have upper := Submodule.finrank_le (T ⊔ l.ker : Submodule F W)
  have nullity := l.finrank_range_add_finrank_ker
  have one := Submodule.finrank_le l.range
  rw [Module.finrank_self] at one
  omega

variable {L : Type} [SemilatticeInf L] [OrderTop L]
    (height : L → ℕ) (strict : StrictMono height)
include strict

omit [OrderTop L] in
theorem count (J : W → L)
    (sep : ∀ x : W, x ≠ 0 → ∃ (l : W →ₗ[F] F) (D : L),
      l x ≠ 0 ∧ ¬ (J x ≤ D) ∧ (∀ y, l y = 0 → J y ≤ D))
    (T : Submodule F W) (H : L)
    (held : ∀ y ∈ T, J y ≤ H) :
    finrank F T + height (J 0) ≤ height H := by
  suffices ∀ k : ℕ, ∀ (S : Submodule F W) (B : L),
      finrank F S = k → (∀ y ∈ S, J y ≤ B) →
      finrank F S + height (J 0) ≤ height B from this _ T H rfl held
  intro k
  induction k with
  | zero =>
    intro S B h cover
    rw [h, zero_add]
    exact strict.monotone (cover 0 S.zero_mem)
  | succ k ih =>
    intro S B h cover
    have nz : S ≠ ⊥ := by
      intro he
      have z := Submodule.finrank_eq_zero.mpr he
      omega
    obtain ⟨x,hx,ne⟩ := Submodule.exists_mem_ne_zero_of_ne_bot nz
    obtain ⟨l,D,hn,outside,inside⟩ := sep x ne
    have dim := sectionSize S l x hx hn
    have smaller : (B ⊓ D : L) < B := by
      refine lt_of_le_not_ge inf_le_left ?_
      intro le
      exact outside ((cover x hx).trans (le.trans inf_le_right))
    have drop := strict smaller
    have prev := ih (S ⊓ l.ker) (B ⊓ D) (by omega)
      (fun y hy => le_inf (cover y hy.1) (inside y (LinearMap.mem_ker.mp hy.2)))
    omega

theorem allWords (J : W → L)
    (sep : ∀ x : W, x ≠ 0 → ∃ (l : W →ₗ[F] F) (D : L),
      l x ≠ 0 ∧ ¬ (J x ≤ D) ∧ (∀ y, l y = 0 → J y ≤ D)) :
    finrank F W + height (J 0) ≤ height (⊤ : L) := by
  simpa using count height strict J sep ⊤ ⊤ (fun _ _ => le_top)

theorem calibrated (J : W → L) (K : (W →ₗ[F] F) → F → L)
    (perfect : ∀ w (l : W →ₗ[F] F) b, l w ≠ b → J w ≤ K l b)
    (visible : ∀ w u, w ≠ u → ∃ l : W →ₗ[F] F, l w ≠ l u ∧ ¬ (J w ≤ K l (l w)))
    (u : W) :
    finrank F W + height (J u) ≤ height (⊤ : L) := by
  have h := allWords (F := F) height strict (fun x => J (u+x))
  simp only [add_zero] at h
  apply h
  intro x hx
  have ne : u+x ≠ u := by simpa using hx
  obtain ⟨l,diff,outside⟩ := visible (u+x) u ne
  have hn : l x ≠ 0 := by
    intro he
    apply diff
    rw [map_add,he,add_zero]
  refine ⟨l,K l (l (u+x)),hn,outside,?_⟩
  intro y hy
  apply perfect
  rw [map_add,hy,add_zero]
  exact Ne.symm diff

theorem rigid (J : W → L) (K : (W →ₗ[F] F) → F → L)
    (perfect : ∀ w (l : W →ₗ[F] F) b, l w ≠ b → J w ≤ K l b)
    (visible : ∀ w u, w ≠ u → ∃ l : W →ₗ[F] F, l w ≠ l u ∧ ¬ (J w ≤ K l (l w)))
    (cost : height (⊤ : L) ≤ finrank F W + 1)
    (u : W) (H : L) (member : H ≤ J u) (used : 0 < height H) : H = J u := by
  have h := calibrated height strict J K perfect visible u
  by_contra ne
  have lt := strict (lt_of_le_of_ne member ne)
  omega

theorem agreement {I : Type} (J : W → L) (K : (W →ₗ[F] F) → F → L)
    (perfect : ∀ w (l : W →ₗ[F] F) b, l w ≠ b → J w ≤ K l b)
    (visible : ∀ w u, w ≠ u → ∃ l : W →ₗ[F] F, l w ≠ l u ∧ ¬ (J w ≤ K l (l w)))
    (cost : height (⊤ : L) ≤ finrank F W + 1)
    (words : I → W) (H : L) (used : 0 < height H)
    (pass : ∀ i, H ≤ J (words i)) (i j : I) :
    H = J (words i) ∧ words i = words j := by
  have equal := fun k => rigid height strict J K perfect visible cost (words k) H (pass k) used
  refine ⟨equal i, ?_⟩
  by_contra ne
  obtain ⟨l,diff,miss⟩ := visible _ _ ne
  apply miss
  rw [← equal i]
  exact (pass j).trans (perfect _ _ _ (Ne.symm diff))

omit strict in
theorem oneLine (n r d : ℕ) (base : 0 < r)
    (bound : n+r ≤ d) (least : d ≤ n+1) : r=1 := by omega

end Inside531.Support

#print axioms Inside531.Support.sectionSize
#print axioms Inside531.Support.count
#print axioms Inside531.Support.allWords
#print axioms Inside531.Support.calibrated
#print axioms Inside531.Support.rigid
#print axioms Inside531.Support.agreement
#print axioms Inside531.Support.oneLine
