import SignedRead
noncomputable section
open Matrix QuietLift PairMotion TwoLabs PathTime PhaseTest SignedRead Copies EndToEnd
namespace OnePair

def target (a : ℝ) := (1+(1-a^2)*(1-a^2))/2

theorem floorBound {a : ℝ} (s : 0 ≤ a) (t : a ≤ 7/8) :
    4321/8192 ≤ target a := by
  have h : a^2 ≤ 49/64 := by nlinarith
  unfold target
  nlinarith [sq_nonneg (1-a^2-15/64)]

theorem benchmark : 99088/100000 < target (odds (Evidence.overlap 3 4)) := by
  rw [Copies.benchmark.1,target]
  norm_num

def transfer (a : ℝ) : Prop :=
  ∀ (I X : Type) [Fintype I] [Fintype X] [DecidableEq I] [DecidableEq X]
    (J : Matrix I X ℂ) (W P : Sq I) (D : Matrix X Space ℂ),
    Returns J W → Band (block J W) D a a → accepts (J*D) P →
    diff (J*D) W P 2 - 4*a^2*a*diff (J*D) W P 1 = 2*(1-a^2)*(1-a^2) ∧
    ∀ (C : Prefix I) (n d : ℕ), circuit C n W → sender C (J*D) → far C d P →
    d ≤ 2*n ∧ (n < d → score (J*D) W P 2 = target a)

theorem always {a : ℝ} (s : 0 ≤ a) (t : a ≤ 7/8) : transfer a := by
  intro I X _ _ _ _ J W P D ok e m
  have l : a^2 < 1 := by nlinarith
  refine ⟨PhaseTest.identity ok e m,?_⟩
  intro C n d h z g
  exact ⟨SignedRead.depth ok e m h z g l l,exactScore ok e m h z g⟩

open ReaderPair
open scoped Kronecker
theorem realized (p : Lab) :
    let J := p.J ⊗ₖ p.J
    let D := p.D ⊗ₖ p.D
    Returns J (mix p p) ∧ Band (block J (mix p p)) D p.a p.a ∧
    accepts (J*D) (PaidStep.meter p p) := by
  refine ⟨(globalStep p p).1,(globalStep p p).2,?_⟩
  rw [← mul_kronecker_mul]
  exact RemoteRead.measure _ (encoded p)

open Contact Evidence InsideKernel.Reconstruction ObserverClosure Together
variable {A T : Type*} [Monoid A] [StarMul A] [Monoid T] [StarMul T]
  {f : A → ℂ} {g : T → ℂ}

/-- The readings and timing for a single pair. The graph, operation and localized
    experiment remain specified inputs. No ambient spatial metric is used. -/
theorem joint (hf : InsideKernel.Reconstruction.Law f) (nf : f 1 ≠ 0)
    (hg : InsideKernel.Reconstruction.Law g) (ng : g 1 ≠ 0) :
    ∃ n m, stands f n ∧ stands g m ∧ bench n m ∧ histories n m ∧
      Fringe.darkRate n m = b (overlap n m) ∧ SharedLaw.population (overlap n m) ∧
      SharedLaw.coherent n m ∧ SharedLaw.reversible ∧
      (n ≠ m → BranchLaw.response (overlap n m) ∧ BranchLaw.fast (overlap n m) ∧
        BranchLaw.geometry (overlap n m) ∧ BranchLaw.bothTests (overlap n m) ∧
        SignalLaw.network (overlap n m) ∧ CostLaw.coupled (overlap n m) ∧
        paired (overlap n m) ∧ obstruction (mode (overlap n m) 8) ∧
        transfer (odds (overlap n m)) ∧ 4321/8192 ≤ target (odds (overlap n m))) := by
  obtain ⟨n,m,a,c,device,story,rate,pop,waveLaw,rev,e⟩ := EndToEnd.joint hf nf hg ng
  refine ⟨n,m,a,c,device,story,rate,pop,waveLaw,rev,?_⟩
  intro ne
  obtain ⟨lo,hi⟩ := BranchLaw.inside a.1 c.1 ne
  obtain ⟨p,q,r,h,grid,coupled,pair,ob⟩ := e ne
  obtain ⟨s,t⟩ := Copies.rate lo hi
  exact ⟨p,q,r,h,grid,coupled,pair,ob,always s t,floorBound s t⟩

end OnePair

#print axioms OnePair.floorBound
#print axioms OnePair.benchmark
#print axioms OnePair.always
#print axioms OnePair.realized
#print axioms OnePair.joint
