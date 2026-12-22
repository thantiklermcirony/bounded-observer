import Play
noncomputable section
open InsideKernel.Reconstruction (QuantumWeb)
open LoopMap WordBasis Tags CrossTest FreeTick Directed Actual Play
namespace Cells

variable {M L D R : Type*} [Monoid M] [StarMul M] {f : M → ℂ} {n : ℕ}
  {Q : QuantumWeb M n} {w : M}

structure Raw (M L D R : Type*) where
  p : L → M
  atom : D → L
  mix : R → M
  phase : L → L → ℂ
  dual : L → L → ℂ

def direct (f : M → ℂ) (A : Raw M L D R) (i j : D) :=
  clash f (A.p (A.atom i)) (A.p (A.atom j))

def active (f : M → ℂ) (A : Raw M L D R) := ∀ i, ∃ j, direct f A i j

def join (f : M → ℂ) (A : Raw M L D R) : Setoid D where
  r := Relation.EqvGen (direct f A)
  iseqv := ⟨Relation.EqvGen.refl,fun h => Relation.EqvGen.symm _ _ h,fun h g => Relation.EqvGen.trans _ _ _ h g⟩

abbrev Place (f : M → ℂ) (A : Raw M L D R) := Quotient (join f A)
def site (f : M → ℂ) (A : Raw M L D R) (d : D) : Place f A := Quotient.mk _ d

def assemble (f : M → ℂ) (A : Raw M L D R) : Kit M L (Place f A) R :=
  ⟨A.p,fun p i => ∃ d, A.atom d=p ∧ site f A d=i,A.mix,A.phase,A.dual⟩

variable {A : Raw M L D R} {d e : D}

theorem together (h : direct f A d e) : site f A d = site f A e :=
  Quotient.sound (Relation.EqvGen.rel _ _ h)

theorem finest {J : Type*} (g : D → J) (p : ∀ a b, direct f A a b → g a=g b)
    (h : site f A d=site f A e) : g d=g e := by
  have a : Relation.EqvGen (direct f A) d e := Quotient.exact h
  clear h
  induction a with
  | rel i j r => exact p i j r
  | refl _ => rfl
  | symm _ _ _ ih => exact ih.symm
  | trans _ _ _ _ _ ih jh => exact ih.trans jh

theorem oneSite (a : active f A) (d : D) :
    Single f (assemble f A) (A.p (A.atom d)) (site f A d) := by
  intro j
  constructor
  · rintro ⟨p,⟨e,rfl,rfl⟩,u⟩
    exact together u
  · intro t
    obtain ⟨e,z⟩ := a d
    exact ⟨A.atom e,⟨e,rfl,(together z).symm.trans t⟩,z⟩

theorem ports (a : active f A) : ReturnRoute.distinctPorts f (assemble f A) := by
  rintro p i ⟨d,rfl,rfl⟩
  exact oneSite a d

variable [Fintype L] [Nonempty L] [DecidableEq L]

def predicts (f : M → ℂ) (Q : QuantumWeb M n) (w : M) (A : Raw M L D R) : Prop :=
  let K := assemble f A
  (∀ d k j, Play.reads Q K w (A.p (A.atom d)) k j ↔
    path (edge f K w) k (site f A d) j) ∧
  (Directed.idle K → ∀ i j, i ≠ j → edge f K w i j →
    ∃ t, 0<t ∧ t+1≤n*n ∧ path (edge f K w) t j i)

theorem infer (h : Shows f Q) (l : turns f w) (a : active f A) (b : Cal f (assemble f A)) :
    predicts f Q w A := by
  exact ⟨fun d => Play.mapClock h l b (b.reversible (A.atom d)) (oneSite a d),
    fun t _ _ q r => ReturnRoute.loop h b t l (ports a) q r⟩

end Cells

#print axioms Cells.together
#print axioms Cells.finest
#print axioms Cells.oneSite
#print axioms Cells.ports
#print axioms Cells.infer
