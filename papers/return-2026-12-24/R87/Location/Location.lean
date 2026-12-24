import Observer
import Mathlib.Data.Fintype.Prod

/- A readable label can depend on history. The observer has to update it. -/
namespace Location
open Observer
variable {H I X O K M : Type}
variable (L : Lab H I X O)
def tagged (key : H → K) : Lab H I (X × K) O :=
  ⟨fun h => (L.outside h, key h), L.answer, L.step⟩

def pack (key : H → K) (D : Model (tagged L key) M) : Model L (K × M) where
  memory := fun h => (key h, D.memory h)
  read := fun p => D.read ((p.1,p.2.1),p.2.2)
  update := fun p a =>
    let v := D.update ((p.1,p.2.1),p.2.2) a
    (v.1.1, v.1.2,v.2)
  correct := D.correct
  next := by
    intro h i
    exact congrArg (fun v : (X × K) × M => (v.1.1,v.1.2,v.2)) (D.next h i)

def unpack (D : Model L (K × M)) :
    Model (tagged L (fun h => (D.memory h).1)) M where
  memory := fun h => (D.memory h).2
  read := fun p => D.read (p.1.1,p.1.2,p.2)
  update := fun p a =>
    let v := D.update (p.1.1,p.1.2,p.2) a
    ((v.1,v.2.1),v.2.2)
  correct := D.correct
  next := by
    intro h i
    exact congrArg (fun v : X × K × M => ((v.1,v.2.1),v.2.2)) (D.next h i)

theorem trade :
    (∃ key : H → K, Nonempty (Model (tagged L key) M)) ↔
    Nonempty (Model L (K × M)) := by
  constructor
  · rintro ⟨k,⟨d⟩⟩
    exact ⟨pack L k d⟩
  · rintro ⟨d⟩
    exact ⟨_,⟨unpack L d⟩⟩

theorem capacity [Nonempty H] [Fintype K] [Fintype M] [∀ x, Fintype (Family L x)] :
    (∃ key : H → K, Nonempty (Model (tagged L key) M)) ↔
    ∀ x, Fintype.card (Family L x) ≤ Fintype.card K * Fintype.card M := by
  rw [trade, count_iff, Fintype.card_prod]

def drop (text : X → K) (D : Model (tagged L (text ∘ L.outside)) M) : Model L M where
  memory := D.memory
  read := fun p => D.read ((p.1,text p.1),p.2)
  update := fun p a =>
    let v := D.update ((p.1,text p.1),p.2) a
    (v.1.1,v.2)
  correct := D.correct
  next := by
    intro h i
    exact congrArg (fun v : (X × K) × M => (v.1.1,v.2)) (D.next h i)

def publish (text : X → K) (D : Model L M) : Model (tagged L (text ∘ L.outside)) M where
  memory := D.memory
  read := fun p => D.read (p.1.1,p.2)
  update := fun p a =>
    let v := D.update (p.1.1,p.2) a
    ((v.1,text v.1),v.2)
  correct := D.correct
  next := by
    intro h i
    exact congrArg (fun v : X × M => ((v.1,text v.1),v.2)) (D.next h i)

theorem common (text : X → K) :
    Nonempty (Model (tagged L (text ∘ L.outside)) M) ↔ Nonempty (Model L M) := by
  exact ⟨fun ⟨d⟩ => ⟨drop L text d⟩,fun ⟨d⟩ => ⟨publish L text d⟩⟩

end Location
#print axioms Location.pack
#print axioms Location.unpack
#print axioms Location.trade
#print axioms Location.capacity
#print axioms Location.drop
#print axioms Location.publish
#print axioms Location.common
