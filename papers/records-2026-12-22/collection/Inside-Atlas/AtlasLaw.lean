import Cells
import Entangled
noncomputable section
open InsideKernel.Reconstruction (QuantumWeb Law one_law_iff_quantum)
open Matrix QuietLift LocalMeter PathTime ConeOrbit LoopMap WordBasis Tags CrossTest FreeTick Directed Actual Play
namespace AtlasLaw

variable {M : Type*} [Monoid M] [StarMul M] {f : M → ℂ} {n : ℕ} {Q : QuantumWeb M n}

/-- Everything in this certificate uses the same representation of the same words. -/
def report (f : M → ℂ) (Q : QuantumWeb M n) : Prop :=
  Shows f Q ∧ Faithful.loopLimit f Q ∧
  ∀ w : M, turns f w →
    (∀ x, ∃ r, r ≤ n*n ∧ LagTest.test (FreeTick.echo f w x) r) ∧
    (∀ x y : M, ∀ r, turns f x → turns f y → ¬clash f x y →
      LagTest.test (FreeTick.echo f w x) r →
      (∃ k, changes (Q.act w ^ k) (Q.act x) (Q.act y)) →
      ∃ d e, 0<d ∧ 0<e ∧ d+e≤r ∧ changes (Q.act w ^ d) (Q.act x) (Q.act y) ∧
        changes (Q.act w ^ e) (Q.act y) (Q.act x)) ∧
    (∀ (L D R : Type) [Fintype L] [Nonempty L] [DecidableEq L] (A : Cells.Raw M L D R),
      Cells.active f A → Cal f (Cells.assemble f A) → Cells.predicts f Q w A) ∧
    ∀ (L I R : Type) [Fintype L] [DecidableEq L] [Nonempty L] (K : Kit M L I R), Cal f K →
      (∀ i j, edge f K (star w) j i ↔ edge f K w i j) ∧
      (∀ x i, turns f x → Single f K x i → ∀ k j,
        Play.reads Q K w x k j ↔ path (edge f K w) k i j) ∧
      (Directed.idle K → ReturnRoute.distinctPorts f K →
        ∀ i j, i ≠ j → edge f K w i j → ∃ d, 0<d ∧ d+1≤n*n ∧ path (edge f K w) d j i)

theorem summary (h : Shows f Q) : report f Q := by
  refine ⟨h,Faithful.byLoops Q h,fun w l => ⟨RoundTrip.finite h l,?_,?_,?_⟩⟩
  · intro x y r a b q p z
    exact Actual.reply h l a b q p z
  · intro L D R _ _ _ A active cert
    exact Cells.infer h l active cert
  · intro L I R _ _ _ K c
    exact ⟨Directed.reverse h l,fun _ _ a u => Play.mapClock h l c a u,
      fun t d _ _ neq e => ReturnRoute.loop h c t l d neq e⟩

theorem one (hf : Law f) : ∃ n, ∃ Q : QuantumWeb M n, report f Q := by
  obtain ⟨n,Q,e⟩ := (one_law_iff_quantum f).mp hf
  exact ⟨n,Q,summary e⟩

open ReaderPair SiteLaw SignalLaw HeatSpace CostLaw ReachLaw
open EndToEnd OnePair Copies EveryPulse
open Contact Evidence InsideKernel.Reconstruction ObserverClosure Together
variable {A T : Type*} [Monoid A] [StarMul A] [Monoid T] [StarMul T]
  {F : A → ℂ} {g : T → ℂ}

/-- The two representations are the ones supplied by the comparison theorem.
    The report for each also holds on the equal-size branch. -/
theorem joint (hf : InsideKernel.Reconstruction.Law F) (nf : F 1 ≠ 0)
    (hg : InsideKernel.Reconstruction.Law g) (ng : g 1 ≠ 0) :
    ∃ n m, stands F n ∧ stands g m ∧
      (∃ U : QuantumWeb A n, report F U) ∧ (∃ V : QuantumWeb T m, report g V) ∧
      Entangled.distanceTest ∧ Faithful.distanceTest ∧ bench n m ∧ histories n m ∧
      Fringe.darkRate n m = b (overlap n m) ∧ SharedLaw.population (overlap n m) ∧
      SharedLaw.coherent n m ∧ SharedLaw.reversible ∧
      (n ≠ m → BranchLaw.response (overlap n m) ∧ BranchLaw.fast (overlap n m) ∧
        BranchLaw.geometry (overlap n m) ∧ BranchLaw.bothTests (overlap n m) ∧
        SignalLaw.network (overlap n m) ∧ CostLaw.coupled (overlap n m) ∧
        paired (overlap n m) ∧ obstruction (mode (overlap n m) 8) ∧
        transfer (odds (overlap n m)) ∧ 4321/8192 ≤ target (odds (overlap n m)) ∧
        prediction (odds (overlap n m)) ∧ limited (overlap n m) ∧ distanceTest) := by
  obtain ⟨n,m,a,c,q⟩ := ReachLaw.joint hf nf hg ng
  obtain ⟨U,t⟩ := a.2.2.1
  obtain ⟨V,z⟩ := c.2.2.1
  exact ⟨n,m,a,c,⟨U,summary t⟩,⟨V,summary z⟩,Entangled.cost,Faithful.cost,q⟩

end AtlasLaw

#print axioms AtlasLaw.summary
#print axioms AtlasLaw.one
#print axioms AtlasLaw.joint
