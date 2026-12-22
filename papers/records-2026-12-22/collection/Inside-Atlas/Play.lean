import Actual
noncomputable section
open InsideKernel.Reconstruction (QuantumWeb)
open Matrix QuietLift LocalMeter PathTime ConeOrbit LoopMap WordBasis Tags CrossTest FreeTick Directed Actual
namespace Play

variable {M L I R : Type*} [Monoid M] [StarMul M]
    {f : M → ℂ} {n : ℕ} {Q : QuantumWeb M n} {K : Kit M L I R} {w x : M} {i j : I}

def turn (K : Kit M L I R) (w : M) (s t : L) (v : R) := w * (star (K.p t) * (K.mix v * K.p s))

def run (K : Kit M L I R) (w : M) : List (L × L × R) → M
  | [] => 1
  | (s,t,v)::z => turn K w s t v * run K w z

def reads (Q : QuantumWeb M n) (K : Kit M L I R) (w x : M) (k : ℕ) (j : I) :=
  ∃ z q, List.length z = k ∧ K.port q j ∧
    changes (Q.act (run K w z)) (Q.act x) (Q.act (K.p q))

theorem singleStep (Q : QuantumWeb M n) (w x : M) (s t : L) (v : R) :
    Q.act (push w (change K s t v x)) = act (Q.act (turn K w s t v)) (Q.act x) := by
  simp only [change,LoopMap.image,compose,turn,map_mul]

theorem implement (Q : QuantumWeb M n) (K : Kit M L I R) (w x : M) (k : ℕ) (A : Sq (Fin n)) :
    (∃ y, program K w x k y ∧ Q.act y=A) ↔
    (∃ z, List.length z=k ∧ act (Q.act (run K w z)) (Q.act x)=A) := by
  induction k generalizing A with
  | zero => simp [program,run,act]
  | succ k ih =>
    constructor
    · rintro ⟨y,⟨u,s,t,v,p,rfl⟩,rfl⟩
      obtain ⟨z,a,b⟩ := (ih (Q.act u)).mp ⟨u,p,rfl⟩
      refine ⟨(s,t,v)::z,by simp [a],?_⟩
      rw [run,map_mul,← compose,b,singleStep]
    · rintro ⟨z,a,rfl⟩
      match z with
      | [] => simp at a
      | (s,t,v)::u =>
        obtain ⟨y,p,b⟩ := (ih _).mpr ⟨u,by simpa using a,rfl⟩
        refine ⟨_,⟨y,s,t,v,p,rfl⟩,?_⟩
        rw [run,map_mul,← compose,← b,singleStep]

variable [Fintype L] [DecidableEq L] (h : Shows f Q) (l : turns f w) (b : Cal f K)
include h l b

theorem legalRun (z : List (L × L × R)) : legal (Q.act (run K w z)) := by
  induction z with
  | nil => simp [run,legal]
  | cons y u ih =>
    obtain ⟨s,t,v⟩ := y
    rw [run,turn,map_mul,map_mul,map_mul,map_mul,Q.echo]
    exact combine (combine (tick h l) (combine (back (tick h (b.reversible t)))
      (combine (tick h (b.rotation v)) (tick h (b.reversible s))))) ih

theorem observable (a : turns f x) (k : ℕ) (j : I) :
    reads Q K w x k j ↔ reaches f K w x k j := by
  constructor
  · rintro ⟨z,q,r,p,e⟩
    obtain ⟨y,g,t⟩ := (implement Q K w x k _).mpr ⟨z,r,rfl⟩
    refine ⟨y,g,q,p,?_⟩
    rw [conflict h,t]
    exact (physical (legalRun h l b z) (tick h a)).mp e
  · rintro ⟨y,g,q,p,e⟩
    obtain ⟨z,r,t⟩ := (implement Q K w x k (Q.act y)).mp ⟨y,g,rfl⟩
    refine ⟨z,q,r,p,?_⟩
    rw [physical (legalRun h l b z) (tick h a),t]
    exact (conflict h _ _).mp e

theorem mapClock [Nonempty L] (a : turns f x) (u : Single f K x i) (k : ℕ) (j : I) :
    reads Q K w x k j ↔ path (edge f K w) k i j := by
  rw [observable h l b a,Directed.clock h l b u]

end Play

#print axioms Play.singleStep
#print axioms Play.implement
#print axioms Play.legalRun
#print axioms Play.observable
#print axioms Play.mapClock
