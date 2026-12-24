import Observer
import Mathlib.Data.Fintype.BigOperators

/- A family of dynamic examples. Outside evidence is fixed. An intervention
reverses a specified subset of components, then the same question is asked. -/
namespace Questions
open Observer
variable {ι M : Type}
abbrev State (ι : Type) := ι → Bool
def flip (x a : State ι) : State ι := fun i => xor (x i) (a i)

def device (f : State ι → Bool) : Lab (State ι) (State ι) Unit Bool :=
  ⟨fun _ => (), f, flip⟩
def Relevant (f : State ι → Bool) : Prop :=
  ∀ i, ∃ a b : State ι, a i = false ∧ b i = true ∧
    (∀ j, j ≠ i → a j = b j) ∧ f a = false ∧ f b = true

theorem distinguish (f : State ι → Bool) (hm : Monotone f) (hr : Relevant f)
    (x y : State ι) (hall : ∀ q, f (flip x q) = f (flip y q)) : x=y := by
  funext i
  by_contra h
  obtain ⟨a,b,ha,hb,eq,hfa,hfb⟩ := hr i
  have inv (v : State ι) : flip x (flip x v) = v := by
    funext j
    simp only [flip]
    cases x j <;> cases v j <;> rfl
  have le : flip y (flip x b) ≤ flip y (flip x a) := by
    intro j
    by_cases t : j=i
    · subst j
      simp only [flip,ha,hb]
      cases ex : x i <;> cases ey : y i <;> simp_all
    · simp only [flip,eq j t,le_refl]
  have p := hm le
  rw [← hall,← hall,inv,inv,hfb,hfa] at p
  contradiction

theorem memoryInjective (f : State ι → Bool) (hm : Monotone f) (hr : Relevant f)
    (D : Model (device f) M) : Function.Injective D.memory := by
  intro x y same
  apply distinguish f hm hr
  intro q
  have h := enough (device f) D (h:=x) (k:=y) (Prod.ext rfl same)
  exact congrArg Prod.snd (congrFun h [q])

theorem sharpLower (f : State ι → Bool) [Fintype ι] [Fintype M]
    (hm : Monotone f) (hr : Relevant f) (D : Model (device f) M) :
    2 ^ Fintype.card ι ≤ Fintype.card M := by
  classical
  have e := Fintype.card_le_of_injective _ (memoryInjective f hm hr D)
  simpa [State, Fintype.card_fun] using e

def exactModel (f : State ι → Bool) : Model (device f) (State ι) where
  memory := id
  read := fun x => f x.2
  update := fun x q => ((),flip x.2 q)
  correct := fun _ => rfl
  next := fun _ _ => rfl

theorem five [Fintype M] (f : State (Fin 5) → Bool)
    (hm : Monotone f) (hr : Relevant f) (D : Model (device f) M) :
    32 ≤ Fintype.card M := by
  simpa using sharpLower f hm hr D

end Questions
#print axioms Questions.distinguish
#print axioms Questions.memoryInjective
#print axioms Questions.sharpLower
#print axioms Questions.exactModel
#print axioms Questions.five
