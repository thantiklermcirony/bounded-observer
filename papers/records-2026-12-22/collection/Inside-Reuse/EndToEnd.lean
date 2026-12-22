import CostLaw
import MirrorBand
noncomputable section
open Matrix QuietLift LocalMeter TwoLabs RemoteRead PairMotion PathTime Copies
namespace EndToEnd
variable {F X : Type*} [Fintype F] [Fintype X] [DecidableEq F] [DecidableEq X]
  {M : Matrix F Space ℂ} {W P Z : Sq F} {C : Prefix F} {n d : ℕ}

def seen (W : Sq F) (M : Matrix F Space ℂ) (i : Bool) :=
  dot (M*prep i i) (W^2*(M*prep i true)) / 2

theorem budget (m : Mᴴ*M=1) (w : Wᴴ*W=1) (h : accepts M P) :
    (seen W M false)^2 + (seen W M true)^2 ≤ 1 + contrast M W P := by
  have a : (W^2)ᴴ * W^2 = 1 := by
    rw [sq,conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc Wᴴ W,w,Matrix.one_mul,w]
  have q (i k : Bool) : dot (M * prep i k) (M * prep i k) = 2 := by
    rw [LocalMeter.iso m,TwoLabs.norm]
  obtain ⟨e,b,c⟩ := h
  have g : (1-P)*(M*prep false false) = M*prep false false := by
    rw [Matrix.sub_mul,Matrix.one_mul,c,sub_zero]
  have u := catches (other e) _ (W^2*(M*prep false true)) (q _ _) g
  rw [LocalMeter.split e,LocalMeter.iso a,q] at u
  have v := catches e _ (W^2*(M*prep true true)) (q true true) (b _)
  unfold seen contrast readout
  linarith

theorem forced {J : Matrix F X ℂ} {D : Matrix X Space ℂ} {a b : ℝ}
    (s : Returns J W) (e : Band (block J W) D a b) (m : accepts (J*D) P)
    (q : 0 < advantage a b) (h : circuit C n W) (z : flip (J*D) Z)
    (u : C.near 0 Z) (v : far C d P) : d ≤ 2*n := by
  have g := detect s e m
  apply depth h z u v
  unfold advantage at q
  unfold contrast
  linarith [g.1,g.2]

def error (W : Sq F) (M : Matrix F Space ℂ) (a : ℝ) :=
  (seen W M false - (1-a^2))^2 + (seen W M true - (a^2*(1+a^2)-1))^2

theorem broken {a : ℝ} (t : 3/4 < win a)
    (m : Mᴴ*M=1) (e : accepts M P) (h : circuit C n W) (z : flip M Z)
    (u : C.near 0 Z) (v : far C d P) (short : 2*n<d) : 1/20 < error W M a := by
  have p := budget m (rangeBound h u).1.1 e
  rw [PathTime.commute h z u v (by omega),add_zero] at p
  unfold win advantage low high at t
  unfold error
  linarith [sq_nonneg (5*seen W M false - 4*(1-a^2)),
    sq_nonneg (5*seen W M true - 4*(a^2*(1+a^2)-1))]

def obstruction (a : ℝ) : Prop :=
  ∀ (I : Type) [Fintype I] [DecidableEq I] (B : Matrix I Space ℂ) (V Q Y : Sq I)
    (T : Prefix I) (k l : ℕ), Bᴴ*B=1 → accepts B Q → circuit T k V → flip B Y →
    T.near 0 Y → far T l Q → 2*k<l → 1/20 < error V B a

theorem must {a : ℝ} (t : 3/4 < win a) : obstruction a :=
  fun _ _ _ _ _ _ _ _ _ _ => broken t

open MirrorBand HeatSpace
def paired (v : ℝ) : Prop :=
  ∃ (hb : 0 < coupling v) (hc : 0 < Supply.accept v) (lc : Supply.accept v ≤ 1),
  ∀ (I : Type) [Fintype I] [DecidableEq I] [Nonempty I] (G : SimpleGraph I),
    let μ := mass G (coupling v)
    let w := (rule G hb hc lc).w
    weighted (companion μ) w (odds v) +
      MirrorBand.sign I * weighted μ w (odds v) * MirrorBand.sign I =
      (1+odds v) • (1 : Matrix (Passage.State I) (Passage.State I) ℝ)

theorem symmetry {v : ℝ} (h : 0 < v) (q : v < 1) : paired v := by
  obtain ⟨u,e,l,_⟩ := parameters h q
  exact ⟨u,e,l,fun _ _ _ _ G =>
    MirrorBand.dual (HeatSpace.legal G u e l).pos _ _ (rule G u e l).total⟩

open Contact Evidence InsideKernel.Reconstruction ObserverClosure Together
variable {A T : Type*} [Monoid A] [StarMul A] [Monoid T] [StarMul T]
  {f : A → ℂ} {g : T → ℂ}

/-- Both the exact architecture and a lower bound for any too-short local circuit.
    Distances and durations are defined by the layer and support hypotheses. -/
theorem joint (hf : InsideKernel.Reconstruction.Law f) (nf : f 1 ≠ 0)
    (hg : InsideKernel.Reconstruction.Law g) (ng : g 1 ≠ 0) :
    ∃ n m, stands f n ∧ stands g m ∧ bench n m ∧ histories n m ∧
      Fringe.darkRate n m = b (overlap n m) ∧ SharedLaw.population (overlap n m) ∧
      SharedLaw.coherent n m ∧ SharedLaw.reversible ∧
      (n ≠ m → BranchLaw.response (overlap n m) ∧ BranchLaw.fast (overlap n m) ∧
        BranchLaw.geometry (overlap n m) ∧ BranchLaw.bothTests (overlap n m) ∧
        SignalLaw.network (overlap n m) ∧ CostLaw.coupled (overlap n m) ∧
        paired (overlap n m) ∧ obstruction (mode (overlap n m) 8)) := by
  obtain ⟨n,m,a,c,device,story,rate,pop,waveLaw,rev,e⟩ := CostLaw.joint hf nf hg ng
  refine ⟨n,m,a,c,device,story,rate,pop,waveLaw,rev,?_⟩
  intro ne
  obtain ⟨lo,hi⟩ := BranchLaw.inside a.1 c.1 ne
  obtain ⟨p,q,r,h,grid,coupled⟩ := e ne
  exact ⟨p,q,r,h,grid,coupled,symmetry lo hi,must (eight lo hi).1⟩

end EndToEnd
#print axioms EndToEnd.budget
#print axioms EndToEnd.forced
#print axioms EndToEnd.broken
#print axioms EndToEnd.must
#print axioms EndToEnd.symmetry
#print axioms EndToEnd.joint
