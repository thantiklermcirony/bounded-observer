import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card

namespace ReturnCode
open Finset

/-- Hold the promised note and all side information fixed.
Each retained state can yield one answer. Even a set of targets on which
some allowed encoding works cannot be larger than the state space. -/
theorem ceiling {X S : Type*} [Fintype S] [DecidableEq X]
    (read : S → X) (correct : Finset X)
    (possible : ∀ x ∈ correct, ∃ s, read s = x) :
    correct.card ≤ Fintype.card S := by
  have sub : correct ⊆ univ.image read := by
    intro x hx
    obtain ⟨s, hs⟩ := possible x hx
    exact mem_image.mpr ⟨s, mem_univ _, hs⟩
  exact (card_le_card sub).trans (card_image_le.trans (le_of_eq card_univ))

/-- A codebook of states with a left inverse covers its whole image. -/
theorem codebook {X S : Type*} [Fintype S] [DecidableEq X]
    (read : S → X) (store : X → S) (h : Function.LeftInverse store read) :
    (univ.image read).card = Fintype.card S ∧
    ∀ x ∈ univ.image read, read (store x) = x := by
  constructor
  · rw [card_image_of_injective _ h.injective, card_univ]
  · intro x hx
    obtain ⟨s, _, rfl⟩ := mem_image.mp hx
    rw [h s]

/-- Every residual target is possible on a perfect return. -/
theorem perfect {X S : Type*} [Fintype X] [Fintype S] [DecidableEq X]
    (read : S → X) (store : X → S) (h : Function.LeftInverse read store) :
    Fintype.card X ≤ Fintype.card S := by
  simpa using ceiling read univ (fun x _ => ⟨store x, h x⟩)

end ReturnCode
#print axioms ReturnCode.ceiling
#print axioms ReturnCode.codebook
#print axioms ReturnCode.perfect
