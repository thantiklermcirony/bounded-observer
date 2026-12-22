import CrossTest
noncomputable section
open Matrix InsideKernel.Reconstruction QuietLift LocalMeter PathTime ConeOrbit LoopMap WordBasis Tags CrossTest
namespace Directed

variable {M L I R : Type*} [Monoid M] [StarMul M]
    {f : M → ℂ} {n : ℕ} {Q : QuantumWeb M n} {K : Kit M L I R} {w : M}

def edge (f : M → ℂ) (K : Kit M L I R) (w : M) (i j : I) :=
  ∃ p q, K.port p i ∧ K.port q j ∧ clash f (push w (K.p p)) (K.p q)

def path (E : I → I → Prop) : ℕ → I → I → Prop
  | 0, i, j => i=j
  | k+1, i, j => ∃ a, path E k i a ∧ E a j

def program (K : Kit M L I R) (w x : M) : ℕ → M → Prop
  | 0, z => x=z
  | k+1, z => ∃ y s t v, program K w x k y ∧ z=push w (change K s t v y)

def reaches (f : M → ℂ) (K : Kit M L I R) (w x : M) (k : ℕ) (j : I) :=
  ∃ z, program K w x k z ∧ hit f K z j

def Single (f : M → ℂ) (K : Kit M L I R) (x : M) (i : I) :=
  ∀ j, hit f K x j ↔ i=j

def idle (K : Kit M L I R) := ∃ s t v, K.p s=1 ∧ K.p t=1 ∧ K.mix v=1

variable (h : Shows f Q) (l : turns f w)
include h l

theorem pull (p q : L) :
    clash f (push w (K.p p)) (K.p q) ↔ clash f (push (star w) (K.p q)) (K.p p) := by
  rw [LoopMap.transpose h l,conflict h,conflict h,ne_comm]

theorem reverse (i j : I) : edge f K (star w) j i ↔ edge f K w i j := by
  constructor
  · rintro ⟨q,p,x,y,u⟩
    exact ⟨p,q,y,x,(pull h l p q).mpr u⟩
  · rintro ⟨p,q,x,y,u⟩
    exact ⟨q,p,y,x,(pull h l p q).mp u⟩

variable [Fintype L] [DecidableEq L] [Nonempty L] (b : Cal f K)
include b

theorem step (x : M) (j : I) :
    (∃ s t v, hit f K (push w (change K s t v x)) j) ↔
      ∃ i, hit f K x i ∧ edge f K w i j := by
  constructor
  · rintro ⟨s,t,v,q,r,c⟩
    obtain ⟨i,a,p,e,g⟩ := (crossing h b x (push (star w) (K.p q))).mp
      ⟨s,t,v,(LoopMap.transpose h l _ _).mp c⟩
    exact ⟨i,a,p,q,e,r,(pull h l p q).mpr g⟩
  · rintro ⟨i,a,p,q,e,r,g⟩
    obtain ⟨s,t,v,c⟩ := (crossing h b x (push (star w) (K.p q))).mpr
      ⟨i,a,p,e,(pull h l p q).mp g⟩
    exact ⟨s,t,v,q,r,(LoopMap.transpose h l _ _).mpr c⟩

theorem exactTime (x : M) (k : ℕ) (j : I) :
    reaches f K w x k j ↔ ∃ i, hit f K x i ∧ path (edge f K w) k i j := by
  induction k generalizing j with
  | zero => simp [reaches,program,path]
  | succ k ih =>
    constructor
    · rintro ⟨z,⟨y,s,t,v,p,rfl⟩,c⟩
      obtain ⟨a,q,e⟩ := (step h l b y j).mp ⟨s,t,v,c⟩
      obtain ⟨i,r,g⟩ := (ih a).mp ⟨y,p,q⟩
      exact ⟨i,r,a,g,e⟩
    · rintro ⟨i,r,a,g,e⟩
      obtain ⟨y,p,q⟩ := (ih a).mpr ⟨i,r,g⟩
      obtain ⟨s,t,v,c⟩ := (step h l b y j).mpr ⟨a,q,e⟩
      exact ⟨_,⟨y,s,t,v,p,rfl⟩,c⟩

theorem clock {x : M} {i : I} (a : Single f K x i) (k : ℕ) (j : I) :
    reaches f K w x k j ↔ path (edge f K w) k i j := by
  unfold Single at a
  simp [exactTime h l b,a]

end Directed

#print axioms Directed.pull
#print axioms Directed.reverse
#print axioms Directed.step
#print axioms Directed.exactTime
#print axioms Directed.clock
