import PaidStep
noncomputable section
open Matrix QuietLift ReaderPair RemoteRead SignalLaw Copies Passage HeatSpace
open Filter Topology
namespace CostLaw
variable {V : Type} [Fintype V] [DecidableEq V] [Nonempty V]
  {G : SimpleGraph V} {t : Rule G} {μ : Pay V}

def physical (t : Rule G) (μ : Pay V) (s : certified t μ) : Lab :=
  let d := s.2.2.2.1
  { X := State V
    F := State V × State V
    J := TwinGate.start (WeightedRun.kernel t)
    U := TwinGate.reverse (State V)
    D := WholeSign.basisPair μ
    a := t.a
    iso := d.iso
    herm := d.herm
    invol := d.invol
    code := WholeSign.iso s.1.pos s.2.1
    band := WholeSign.action s.1 d }

def tests (v : ℝ) (p : Lab) : Prop :=
  p.a = odds v ∧
  (∀ k, (copies p k).a = mode v (k+1)) ∧
  (∀ k, 0 < advantage (mode v (k+1)) (mode v (k+1)) →
    PaidStep.fork (copies p k) (copies p k)) ∧
  PaidStep.fork (copies p 7) (copies p 7) ∧
  (3/4 < win (mode v 8)) ∧
  Tendsto (fun k : ℕ => win (mode v k)) atTop (𝓝 1) ∧
  (v = Evidence.overlap 3 4 → 98168/100000 < win p.a ∧ PaidStep.fork p p)

theorem test {v : ℝ} (h : 0 < v) (q : v < 1) {p : Lab} (a : p.a = odds v) :
    tests v p := by
  have f (k : ℕ) : (copies p k).a = mode v (k+1) := by rw [powers,a,mode]
  have g (k : ℕ) (d : 0 < advantage (mode v (k+1)) (mode v (k+1))) :
      PaidStep.fork (copies p k) (copies p k) := by
    apply PaidStep.divide
    rwa [f]
  obtain ⟨x,y⟩ := eight h q
  refine ⟨a,f,g,g 7 y,x,boost h q,?_⟩
  intro r
  have b : 98168/100000 < win p.a := by rw [a,r];exact benchmark.2
  refine ⟨b,PaidStep.divide p p ?_⟩
  unfold win at b
  linarith

def coupled (v : ℝ) : Prop :=
  ∃ (hb : 0 < coupling v) (hc : 0 < Supply.accept v) (lc : Supply.accept v ≤ 1),
    ∀ (I : Type) [Fintype I] [DecidableEq I] [Nonempty I] (G : SimpleGraph I),
    ∃ s : certified (rule G hb hc lc) (mass G (coupling v)),
      tests v (physical _ _ s)

theorem realize {v : ℝ} (h : 0 < v) (q : v < 1) (a : network v) : coupled v := by
  obtain ⟨hb,hc,lc,_,s⟩ := a
  refine ⟨hb,hc,lc,fun I _ _ _ G => ⟨s I G,?_⟩⟩
  exact test h q rfl

open Contact Evidence InsideKernel.Reconstruction ObserverClosure Together
variable {M T : Type*} [Monoid M] [StarMul M] [Monoid T] [StarMul T]
  {W : M → ℂ} {B : T → ℂ}

/-- The last implication compares independent local steps with a joint reflection.
    Its time bound is conditional on local layers and local preparation and reading. -/
theorem joint (hw : InsideKernel.Reconstruction.Law W) (nw : W 1 ≠ 0)
    (hv : InsideKernel.Reconstruction.Law B) (nv : B 1 ≠ 0) :
    ∃ n m, stands W n ∧ stands B m ∧ bench n m ∧ histories n m ∧
      Fringe.darkRate n m = b (overlap n m) ∧ SharedLaw.population (overlap n m) ∧
      SharedLaw.coherent n m ∧ SharedLaw.reversible ∧
      (n ≠ m → BranchLaw.response (overlap n m) ∧ BranchLaw.fast (overlap n m) ∧
        BranchLaw.geometry (overlap n m) ∧ BranchLaw.bothTests (overlap n m) ∧
        network (overlap n m) ∧ coupled (overlap n m)) := by
  obtain ⟨n,m,a,c,device,story,rate,pop,waveLaw,rev,e⟩ := SignalLaw.joint hw nw hv nv
  refine ⟨n,m,a,c,device,story,rate,pop,waveLaw,rev,?_⟩
  intro ne
  obtain ⟨lo,hi⟩ := BranchLaw.inside a.1 c.1 ne
  obtain ⟨f,g,h,l,grid⟩ := e ne
  exact ⟨f,g,h,l,grid,realize lo hi grid⟩

end CostLaw
#print axioms CostLaw.test
#print axioms CostLaw.realize
#print axioms CostLaw.joint
