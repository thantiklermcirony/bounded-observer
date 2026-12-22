import SiteLaw
noncomputable section
open Matrix QuietLift LocalMeter PathTime ConeOrbit LocalCycle TwoCycles FarRead LagTest
open ReaderPair SiteLaw SignalLaw HeatSpace CostLaw
namespace ReachLaw

def limited (v : ℝ) : Prop :=
  ∃ (hb : 0 < coupling v) (hc : 0 < Supply.accept v) (lc : Supply.accept v ≤ 1),
    ∀ (I : Type) [Fintype I] [DecidableEq I] [Nonempty I] (G : SimpleGraph I),
    ∃ s : certified (rule G hb hc lc) (mass G (coupling v)),
      let p := physical _ _ s
      p.a = Copies.odds v ∧ checked p p

theorem realize {v : ℝ} (t : coupled v) : limited v := by
  obtain ⟨hb,hc,lc,g⟩ := t
  refine ⟨hb,hc,lc,?_⟩
  intro I _ _ _ G
  obtain ⟨s,f⟩ := g I G
  exact ⟨s,f.1,meet _ _⟩

def distanceTest : Prop :=
  ∀ (I : Type) [Fintype I] [DecidableEq I] (C B : Prefix I) (n d : ℕ)
    (V L R P : Sq I) (o : Vec I) (r s : ℕ),
    Spread C n V → Spread B n V → apart C B d → ready C B o d →
    C.near 0 L → B.near 0 R → B.near 0 P → V*o=o → (L*o)ᴴ*(L*o)=1 →
    test (LagTest.read V (L*o)) r → test (LagTest.read V (R*o)) s →
    (∃ k : ℕ, look P (V^k*(L*(R*o))) ≠ look P (V^k*(R*o))) →
    d ≤ ((r+s)/2)*n ∧ 2*d ≤ (r+s)*n

theorem cost : distanceTest := by
  intro I _ _ C B n d V L R P o r s f h g m u v b z x p q a
  have t := LagTest.bound f h g u v z p q m x b a
  refine ⟨t,?_⟩
  apply le_trans (Nat.mul_le_mul_left 2 t)
  rw [← Nat.mul_assoc]
  exact Nat.mul_le_mul_right _ (by omega)

open EndToEnd OnePair Copies EveryPulse
open Contact Evidence InsideKernel.Reconstruction ObserverClosure Together
variable {A T : Type*} [Monoid A] [StarMul A] [Monoid T] [StarMul T]
  {f : A → ℂ} {g : T → ℂ}

/-- In the same comparison family, the first two isolated returns also
    limit the reach of a local realization, however long the experiment runs. -/
theorem joint (hf : InsideKernel.Reconstruction.Law f) (nf : f 1 ≠ 0)
    (hg : InsideKernel.Reconstruction.Law g) (ng : g 1 ≠ 0) :
    ∃ n m, stands f n ∧ stands g m ∧ bench n m ∧ histories n m ∧
      Fringe.darkRate n m = b (overlap n m) ∧ SharedLaw.population (overlap n m) ∧
      SharedLaw.coherent n m ∧ SharedLaw.reversible ∧
      (n ≠ m → BranchLaw.response (overlap n m) ∧ BranchLaw.fast (overlap n m) ∧
        BranchLaw.geometry (overlap n m) ∧ BranchLaw.bothTests (overlap n m) ∧
        SignalLaw.network (overlap n m) ∧ CostLaw.coupled (overlap n m) ∧
        paired (overlap n m) ∧ obstruction (mode (overlap n m) 8) ∧
        transfer (odds (overlap n m)) ∧ 4321/8192 ≤ target (odds (overlap n m)) ∧
        prediction (odds (overlap n m)) ∧ limited (overlap n m) ∧ distanceTest) := by
  obtain ⟨n,m,a,c,device,story,rate,pop,waveLaw,rev,e⟩ := EveryPulse.joint hf nf hg ng
  refine ⟨n,m,a,c,device,story,rate,pop,waveLaw,rev,?_⟩
  intro ne
  obtain ⟨p,q,r,h,grid,ct,pair,ob,twice,bd,pred⟩ := e ne
  exact ⟨p,q,r,h,grid,ct,pair,ob,twice,bd,pred,ReachLaw.realize ct,cost⟩

end ReachLaw

#print axioms ReachLaw.realize
#print axioms ReachLaw.cost
#print axioms ReachLaw.joint
