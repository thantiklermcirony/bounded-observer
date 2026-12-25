import Mathlib.Algebra.Group.Defs
import Mathlib.Data.Fintype.Card

namespace SideRecord
variable {X S : Type*}

/-- Whichever position returns, the pair can be recovered. -/
def Exact (save : X → X → S) (withFirst withSecond : X → S → X) : Prop :=
  (∀ a b, withFirst a (save a b) = b) ∧ (∀ a b, withSecond b (save a b) = a)

theorem rows (save : X → X → S) (f g : X → S → X) (h : Exact save f g) :
    ∀ a, Function.Injective (save a) := by
  intro a b c e
  exact (h.1 a b).symm.trans ((congrArg (f a) e).trans (h.1 a c))

theorem cols (save : X → X → S) (f g : X → S → X) (h : Exact save f g) :
    ∀ b, Function.Injective (fun a => save a b) := by
  intro b a c e
  exact (h.2 a b).symm.trans ((congrArg (g b) e).trans (h.2 c b))

theorem atLeast [Fintype X] [Fintype S] (a : X) (save : X → X → S)
    (f g : X → S → X) (h : Exact save f g) : Fintype.card X ≤ Fintype.card S :=
  Fintype.card_le_of_injective _ (rows save f g h a)

theorem decoders (save : X → X → S)
    (r : ∀ a, Function.Bijective (save a))
    (c : ∀ b, Function.Bijective (fun a => save a b)) :
    ∃ f g, Exact save f g := by
  refine ⟨fun a => (Equiv.ofBijective _ (r a)).symm,
    fun b => (Equiv.ofBijective _ (c b)).symm, ?_, ?_⟩
  · exact fun a b => (Equiv.ofBijective _ (r a)).symm_apply_apply b
  · exact fun a b => (Equiv.ofBijective _ (c b)).symm_apply_apply a

theorem sumWorks [AddCommGroup X] :
    Exact (fun a b : X => a+b) (fun a s => s-a) (fun b s => s-b) := by
  constructor
  · intro a b
    change a+b-a=b
    rw [add_comm, add_sub_cancel_right]
  · intro a b
    change a+b-b=a
    rw [add_sub_cancel_right]
end SideRecord
#print axioms SideRecord.rows
#print axioms SideRecord.cols
#print axioms SideRecord.atLeast
#print axioms SideRecord.decoders
#print axioms SideRecord.sumWorks
