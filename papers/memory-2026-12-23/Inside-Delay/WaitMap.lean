import Sector

noncomputable section
open Module Sector
namespace WaitMap
variable {V : Type*} [AddCommGroup V] [Module ℂ V]

/-- K is the skew generator, in clock units. -/
def back (K : Op V) : Module.End ℂ (Op V) where
  toFun X := X - K*X + X*K
  map_add' X Y := by simp only [mul_add,add_mul]; abel
  map_smul' c X := by simp only [RingHom.id_apply,mul_smul_comm,smul_mul_assoc,smul_add,smul_sub]

def dark (P : Submodule ℂ V) : Submodule ℂ (Op V) where
  carrier := {X | ∀ v ∈ P, X v = 0}
  zero_mem' := by intro v _; rfl
  add_mem' := by
    intro X Y h l v hv
    rw [LinearMap.add_apply, h v hv, l v hv, add_zero]
  smul_mem' := by
    intro c X h v hv
    rw [LinearMap.smul_apply,h v hv,smul_zero]

variable {P : Submodule ℂ V} {X K H : Op V}

theorem stays (free : stable P K) (h : X ∈ dark P) : back K X ∈ dark P := by
  intro v hv
  change X v - K (X v) + X (K v) = 0
  rw [h v hv, h _ (free v hv),map_zero,sub_zero,add_zero]

theorem identity (X K H : Op V) (P : Submodule ℂ V) :
    back H X - back K X ∈ dark P ↔ acts P (K-H) X := by
  have e : back H X - back K X = (K-H)*X - X*(K-H) := by
    change X - H*X + X*H - (X - K*X + X*K) = _
    rw [sub_mul,mul_sub]
    abel
  rw [e]
  exact forall_congr' fun _ => forall_congr' fun _ => sub_eq_zero
variable [FiniteDimensional ℂ V]

theorem reflects (free : stable P K) (inj : Function.Injective (back K)) :
    back K X ∈ dark P ↔ X ∈ dark P := by
  let F : Module.End ℂ (dark P) := (back K).restrict (fun _ => stays free)
  have hf : Function.Injective F := by
    intro x y h
    exact Subtype.ext (inj (congrArg Subtype.val h))
  constructor
  · intro h
    obtain ⟨z,hz⟩ := (LinearMap.injective_iff_surjective.mp hf) ⟨_,h⟩
    have u : z.val = X := inj (congrArg Subtype.val hz)
    exact u ▸ z.property
  · exact stays free

theorem reads {R : Op V → Op V} (clock : ∀ Y, back K (R Y) = Y) (free : stable P K) :
    R (back H X) - X ∈ dark P ↔ acts P (K-H) X := by
  have onto : Function.Surjective (back K) := fun Y => ⟨R Y,clock Y⟩
  rw [← reflects free (LinearMap.injective_iff_surjective.mpr onto),map_sub,clock,identity]

end WaitMap

#print axioms WaitMap.stays
#print axioms WaitMap.identity
#print axioms WaitMap.reflects
#print axioms WaitMap.reads
