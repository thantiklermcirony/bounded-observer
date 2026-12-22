import ReaderPair
noncomputable section
open Matrix QuietLift ReturnTest PortMoment LocalMeter PairMotion TwoLabs RemoteRead ReadBack
  ReaderPair PathTime
open scoped Kronecker
namespace PaidStep

variable (p q : Lab)
def meter := receiver p.F (encode q)
def states := encode p ⊗ₖ encode q
def observed (W : Sq (p.F × q.F)) := contrast (states p q) W (meter p q)
def first := block (p.J ⊗ₖ q.J) (p.U ⊗ₖ q.U)

theorem still : observed p q (separate p q) = 0 := by
  have a := TwoRotors.reflect p.iso p.herm p.invol
  let U := step p.J p.U
  let V := step q.J q.U
  have e : (U^2)ᴴ * U^2 = 1 := by
    rw [sq,conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc Uᴴ U,
      show Uᴴ * U = 1 from a.1.l,Matrix.one_mul]
    exact a.1.l
  have s : ∃ B : Sq q.F, pulled (separate p q) (meter p q) = (1:Sq p.F) ⊗ₖ B := by
    refine ⟨(V^2)ᴴ*((encode q * plus)*(encode q)ᴴ)*V^2,?_⟩
    change ((U ⊗ₖ V)^2)ᴴ * ((1:Sq p.F) ⊗ₖ _) * (U ⊗ₖ V)^2 = _
    rw [PairMotion.square,conjTranspose_kronecker,← mul_kronecker_mul,Matrix.mul_one,
      ← mul_kronecker_mul,e]
  unfold observed contrast meter states
  rw [silent (encoded p) (encoded q) s,sub_self]

theorem stepFirst : block (p.J ⊗ₖ q.J) (mix p q) = first p q :=
  (TwoRotors.reflect (join p q).iso (join p q).herm (join p q).invol).2

def transmits : Prop :=
  ∀ W : Sq (p.F × q.F), Returns (p.J ⊗ₖ q.J) W →
    block (p.J ⊗ₖ q.J) W = first p q →
    (advantage p.a q.a ≤ observed p q W ∧ outside W (encode q)) ∧
    ∀ (C : Prefix (p.F × q.F)) (X : Sq (p.F × q.F)) (n d : ℕ),
      circuit C n W → flip (states p q) X → C.near 0 X → far C d (meter p q) → d ≤ 2*n

theorem forces (a : 0 < advantage p.a q.a) : transmits p q := by
  intro W ok m
  have e := productBand p q
  have b : Band (block (p.J ⊗ₖ q.J) W) (p.D ⊗ₖ q.D) p.a q.a := by rw [m];exact e
  have v := loud ok b (encoded p) (encoded q) (by rw [← mul_kronecker_mul];rfl) a
  exact ⟨v,fun _ _ _ _ c z u h => depth c z u h (lt_of_lt_of_le a v.1)⟩

def fork : Prop :=
  recordAt (p.J ⊗ₖ q.J) (separate p q) 1 = recordAt (p.J ⊗ₖ q.J) (mix p q) 1 ∧
  Returns (p.J ⊗ₖ q.J) (mix p q) ∧ block (p.J ⊗ₖ q.J) (mix p q) = first p q ∧
  observed p q (separate p q) = 0 ∧
  advantage p.a q.a ≤ observed p q (mix p q) ∧
  ¬ Returns (p.J ⊗ₖ q.J) (separate p q) ∧ transmits p q

theorem divide (a : 0 < advantage p.a q.a) : fork p q := by
  have m := equalFirst p q
  have s := (globalStep p q).1
  have f := forces p q a
  have d := (f (mix p q) s (stepFirst p q)).1.1
  refine ⟨m,s,stepFirst p q,still p q,d,?_,f⟩
  intro h
  rw [once,once,stepFirst] at m
  have g := (f (separate p q) h m).1.1
  rw [still p q] at g
  exact (not_le_of_gt a) g

end PaidStep
#print axioms PaidStep.still
#print axioms PaidStep.stepFirst
#print axioms PaidStep.forces
#print axioms PaidStep.divide
