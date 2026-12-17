import FromInside.FromAfar

/-!
# No outside

Small, obvious things, said with a straight face and checked by machine. Whoever is in the world is in the world. And the list of facts that a view from outside would hold cannot be written, while a lawful world does what no list can.
The second part is the argument of Greenberger, Horne and Zeilinger (1989), in the form of Mermin (1990).
-/

open Matrix
open scoped Kronecker

namespace InsideKernel.NoOutside

open AllRound

/-- **Nobody stands outside of everything.** It is as obvious as it looks: whoever there is belongs to all that there is. -/
theorem nobody_stands_outside {World : Type*} : ¬ ∃ you : World, you ∉ (Set.univ : Set World) := fun ⟨you, h⟩ => h (Set.mem_univ you)

/-- And if all there is sits in a larger box, then the box is there too, and it was not all. -/
theorem the_box_is_there_too {World : Type*} (box : World → Prop) (all : ∀ x, box x) : ¬ ∃ you, ¬ box you := fun ⟨you, h⟩ => h (all you)

/-- **The list of facts cannot be written.** Three people are each asked one of two questions, and each answer is yes or no. Say that a list holds all six answers beforehand. Then it cannot get all four of these counts right. -/
theorem no_list_of_facts : ¬ ∃ x₁ y₁ x₂ y₂ x₃ y₃ : Bool, (x₁ ^^ y₂ ^^ y₃) = true ∧ (y₁ ^^ x₂ ^^ y₃) = true ∧ (y₁ ^^ y₂ ^^ x₃) = true ∧ (x₁ ^^ x₂ ^^ x₃) = false := by decide

/-- The record that three people share: all of one kind, or all of the other. -/
def shared : Fin 2 × Fin 2 × Fin 2 → ℂ := fun p => if p.1 = p.2.1 ∧ p.2.1 = p.2.2 then 1 else 0

/-- What the three ask together. -/
noncomputable def together (i j k : Fin 3) : Matrix (Fin 2 × Fin 2 × Fin 2) (Fin 2 × Fin 2 × Fin 2) ℂ := ways i ⊗ₖ (ways j ⊗ₖ ways k)

/-- **A lawful world does what no list can.** Three smallest records, held together, get all four counts right, every time. -/
theorem a_lawful_world_does_it : together 0 1 1 *ᵥ shared = -shared ∧ together 1 0 1 *ᵥ shared = -shared ∧ together 1 1 0 *ᵥ shared = -shared ∧ together 0 0 0 *ᵥ shared = shared ∧ shared ≠ 0 := by
  refine ⟨?_, ?_, ?_, ?_, fun h => ?_⟩
  · funext p; obtain ⟨i, j, k⟩ := p; fin_cases i <;> fin_cases j <;> fin_cases k <;> simp [together, shared, ways, mulVec, dotProduct, Fintype.sum_prod_type]
  · funext p; obtain ⟨i, j, k⟩ := p; fin_cases i <;> fin_cases j <;> fin_cases k <;> simp [together, shared, ways, mulVec, dotProduct, Fintype.sum_prod_type]
  · funext p; obtain ⟨i, j, k⟩ := p; fin_cases i <;> fin_cases j <;> fin_cases k <;> simp [together, shared, ways, mulVec, dotProduct, Fintype.sum_prod_type]
  · funext p; obtain ⟨i, j, k⟩ := p; fin_cases i <;> fin_cases j <;> fin_cases k <;> simp [together, shared, ways, mulVec, dotProduct, Fintype.sum_prod_type]
  · have := congrFun h (0, 0, 0); simp [shared] at this

end InsideKernel.NoOutside