import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-!
# R327. How many new directions can a fixed linear map reach?

`history S L k` contains the first k images, counting S itself as image zero.
The empty history has dimension zero. The increments decrease weakly for
every linear endomorphism of a finite-dimensional vector space.
-/

namespace Grow327

open Module

variable {F V : Type*} [Field F] [AddCommGroup V] [Module F V]
variable (S : Submodule F V) (L : V →ₗ[F] V)

def history : ℕ → Submodule F V
  | 0 => ⊥
  | k + 1 => S ⊔ (history k).map L

theorem history_step (k : ℕ) :
    history S L (k + 1) = S ⊔ (history S L k).map L := by
  rw [history]

theorem history_one : history S L 1 = S := by
  simp [history]

/-- Appending the k-th image to the subspace already reached. -/
theorem history_succ (k : ℕ) :
    history S L (k + 1) = history S L k ⊔ S.map (L ^ k) := by
  induction k with
  | zero =>
    simp [history]
    exact (Submodule.map_id S).symm
  | succ k ih =>
    calc
      history S L (k + 2) = S ⊔ (history S L k ⊔ S.map (L ^ k)).map L := by
        rw [history_step S L (k + 1), ← ih]
      _ = history S L (k + 1) ⊔ S.map (L ^ (k + 1)) := by
        rw [Submodule.map_sup, ← sup_assoc, history_step S L k, ← Submodule.map_comp, pow_succ']
        rfl

theorem history_le_succ (k : ℕ) : history S L k ≤ history S L (k + 1) := by
  rw [history_succ]
  exact le_sup_left

variable [FiniteDimensional F V]

/-- Only the image of a complement of the previous history can add directions. -/
theorem increment_le (k : ℕ) :
    finrank F (history S L (k + 2)) - finrank F (history S L (k + 1)) ≤
    finrank F (history S L (k + 1)) - finrank F (history S L k) := by
  obtain ⟨C, hdis, hsum⟩ :=
    IsModularLattice.exists_disjoint_and_sup_eq (history_le_succ S L k)
  have hdim := Submodule.finrank_sup_add_finrank_inf_eq (history S L k) C
  rw [hsum, hdis.eq_bot, finrank_bot, add_zero] at hdim
  have hnext : history S L (k + 2) = history S L (k + 1) ⊔ C.map L := by
    calc
      history S L (k + 2) = S ⊔ (history S L k ⊔ C).map L := by
        rw [hsum, history_step S L (k + 1)]
      _ = history S L (k + 1) ⊔ C.map L := by
        rw [Submodule.map_sup, ← sup_assoc, history_step S L k]
  have hbound := Submodule.finrank_add_le_finrank_add_finrank
    (history S L (k + 1)) (C.map L)
  rw [← hnext] at hbound
  have himage := Submodule.finrank_map_le L C
  omega

/-- The increment counts exactly the image of the k-th power on the launch
subspace after quotienting out all earlier images. -/
theorem new_rank (k : ℕ) :
    finrank F (S.map ((history S L k).mkQ.comp (L ^ k))) =
    finrank F (history S L (k + 1)) - finrank F (history S L k) := by
  have h := ((history S L k).mkQ.domRestrict
    (history S L (k + 1))).finrank_range_add_finrank_ker
  rw [LinearMap.range_domRestrict, LinearMap.ker_domRestrict, Submodule.ker_mkQ,
    (Submodule.comapSubtypeEquivOfLe (history_le_succ S L k)).finrank_eq] at h
  have hmap : (history S L (k + 1)).map (history S L k).mkQ =
      S.map ((history S L k).mkQ.comp (L ^ k)) := by
    rw [history_succ, Submodule.map_sup, Submodule.mkQ_map_self, bot_sup_eq,
      Submodule.map_comp]
  rw [hmap] at h
  omega

#print axioms history_step
#print axioms history_one
#print axioms history_succ
#print axioms history_le_succ
#print axioms increment_le
#print axioms new_rank

end Grow327
