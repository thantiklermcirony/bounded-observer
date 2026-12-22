import TwinGate
import MemoryLaw
noncomputable section
open Matrix QuietLift ReadBack FixedFlow Passage Delay WaveTrace ConeTime HeatSpace
namespace SignalLaw

variable {V F : Type*} [Fintype V] [DecidableEq V] [Fintype F] [DecidableEq F]
  {G : SimpleGraph V} {t : Rule G} {μ : Pay V} {K : Sq (State V)}
  {p : Matrix Unit (State V) ℂ} {J : Matrix F (State V) ℂ} {U : Sq F} {E : State V → Sq F}

omit [Fintype V] [DecidableEq V] in
theorem nonzero {i j : V} (e : i ≠ j) (q : G.Walk i j) : 1 ≤ q.length := by
  cases q with
  | nil => contradiction
  | cons h q => simp

omit [Fintype V] [DecidableEq V] in
theorem distant {i j : V} (e : i ≠ j) (h : ¬ G.Adj i j) (q : G.Walk i j) : 2 ≤ q.length := by
  cases q with
  | nil => contradiction
  | @cons i a j g q =>
    have f : a ≠ j := fun r => h (r ▸ g)
    rw [SimpleGraph.Walk.length_cons]
    exact Nat.succ_le_succ (nonzero f q)

set_option maxHeartbeats 1300000 in
theorem recover (stat : Delay.Law t μ) (law : runs t K) (s : Calibrated J U E p K)
    (m : ∀ x, (p () x)^2 = (μ x : ℂ)) (i j : V) (e : i ≠ j) :
    G.Adj i j ↔ (wave J U p i j 2).re < (wave J U p i j 0).re := by
  have k0 : wave J U p i j 0 = (corr t μ i j 0 : ℂ) := by
    rw [reading s m]
    exact constantUntil _ _ _ (fun a ha => by
      rw [moments law,Nat.eq_zero_of_le_zero ha])
  rw [k0,Complex.ofReal_re]
  constructor
  · intro g
    let q : G.Walk i j := .cons g .nil
    exact (flight stat law s m q (fun z => nonzero e z)).2.2
  · contrapose!
    intro h
    rw [reading s m]
    have f := constantUntil (r:=row (bit j)) (c:=column μ i)
      (K:=K) 2 0 (corr t μ i j 0) (by
        intro a ha
        rw [moments law,same stat i j a (fun z => le_trans ha (distant e h z))])
    rw [f,Complex.ofReal_re]

def reports (t : Rule G) (μ : Pay V) (K : Sq (State V))
    (p : Matrix Unit (State V) ℂ) (J : Matrix F (State V) ℂ) (U : Sq F) : Prop :=
  (∀ n, amplitudes p * (Jᴴ * (step J U ^ n * J)) = poly K n * amplitudes p) ∧
  ((driver J U)ᴴ = driver J U ∧ driver J U * (J*pᴴ) = 0) ∧
  (∀ n, amplitudes p * (Jᴴ * (driver J U ^ (2*n) * J)) = (loss K)^n * amplitudes p) ∧
  PortMoment.fixed J U ∧ ReturnTest.determined J U ∧ MemoryLaw.choice J U ∧
  (∀ i j, i ≠ j → (G.Adj i j ↔ (wave J U p i j 2).re < (wave J U p i j 0).re)) ∧
  (∀ i j, ∀ q : G.Walk i j, (∀ z : G.Walk i j, q.length ≤ z.length) →
    (∀ n, n ≤ q.length → wave J U p i j n = (corr t μ i j 0 : ℂ)) ∧
    (wave J U p i j (q.length+1) - (corr t μ i j 0 : ℂ) =
      2^q.length * ((corr t μ i j (q.length+1) : ℂ) - (corr t μ i j 0 : ℂ))) ∧
    (wave J U p i j (q.length+1)).re < corr t μ i j 0)

theorem forecast (stat : Delay.Law t μ) (law : runs t K) (s : Calibrated J U E p K)
    (m : ∀ x, (p () x)^2 = (μ x : ℂ)) : reports t μ K p J U :=
  ⟨predict s, FixedFlow.legal s, force s, PortMoment.result s, ReturnTest.enough s, MemoryLaw.choose s, recover stat law s m,
    fun _ _ q h => flight stat law s m q h⟩

def certified (t : Rule G) (μ : Pay V) : Prop :=
  let L := WeightedRun.kernel t
  let K := WeightedRun.complexK t
  let p := TwinGate.root μ
  let J := TwinGate.start L
  let U := TwinGate.reverse (State V)
  Delay.Law t μ ∧ (∑ x, μ x = 1) ∧ runs t K ∧
  Calibrated J U TwinGate.sensor p K ∧ reports t μ K p J U ∧
  ∀ (F : Type) [Fintype F] [DecidableEq F] (R : Matrix F (State V) ℂ) (B : Sq F)
    (C : State V → Sq F), Calibrated R B C p K →
    block R B = block J U ∧ reports t μ K p R B

set_option maxHeartbeats 1500000 in
theorem exampleOf (stat : Delay.Law t μ) (norm : ∑ x, μ x = 1) : certified t μ := by
  let p := TwinGate.root μ
  have q := WeightedRun.runs t
  have m : ∀ x, (p () x)^2 = (μ x : ℂ) := by
    intro x
    simp [p,TwinGate.root,← Complex.ofReal_pow,Real.sq_sqrt (stat.pos x).le]
  have a : ∀ x, p () x ≠ 0 := by
    intro x
    have z := stat.pos x
    unfold p TwinGate.root
    exact_mod_cast (Real.sqrt_pos.mpr z).ne'
  have s := TwinGate.realize (μ:=μ) (L:=WeightedRun.kernel t) (fun i j => WeightedRun.nonnegative t j i) (WeightedRun.total t)
    (WeightedRun.detailed stat)
  exact ⟨stat,norm,q,s,forecast stat q s m,fun _ _ _ _ _ _ d =>
    ⟨alone s a _ (intertwine d),forecast stat q d m⟩⟩

def network (v : ℝ) : Prop :=
  ∃ (hb : 0 < coupling v) (hc : 0 < Supply.accept v) (lc : Supply.accept v ≤ 1),
    Real.exp (2*coupling v) = (1+v)/(1-v) ∧
    ∀ (I : Type) [Fintype I] [DecidableEq I] [Nonempty I] (G : SimpleGraph I),
    certified (rule G hb hc lc) (mass G (coupling v))

theorem realize {v : ℝ} (lo : 0 < v) (hi : v < 1) : network v := by
  obtain ⟨hb,hc,lc,r⟩ := parameters lo hi
  exact ⟨hb,hc,lc,r,fun _ _ _ _ G => exampleOf (HeatSpace.legal G hb hc lc) (normalized G _)⟩

open Contact Evidence InsideKernel.Reconstruction ObserverClosure Together
variable {M T : Type*} [Monoid M] [StarMul M] [Monoid T] [StarMul T]
  {W : M → ℂ} {B : T → ℂ}

/-- The topology, heat-bath rule, embedding and return readout are specified.
    No coordinates or spacetime dimension occur in the reconstruction test. -/
theorem joint (hw : InsideKernel.Reconstruction.Law W) (nw : W 1 ≠ 0) (hv : InsideKernel.Reconstruction.Law B) (nv : B 1 ≠ 0) :
    ∃ n m, stands W n ∧ stands B m ∧ bench n m ∧ histories n m ∧
      Fringe.darkRate n m = b (overlap n m) ∧ SharedLaw.population (overlap n m) ∧
      SharedLaw.coherent n m ∧ SharedLaw.reversible ∧
      (n ≠ m → BranchLaw.response (overlap n m) ∧ BranchLaw.fast (overlap n m) ∧
        BranchLaw.geometry (overlap n m) ∧ BranchLaw.bothTests (overlap n m) ∧
        network (overlap n m)) := by
  obtain ⟨n,m,a,c,device,story,rate,pop,waveLaw,rev,e⟩ := BranchLaw.joint hw nw hv nv
  refine ⟨n,m,a,c,device,story,rate,pop,waveLaw,rev,?_⟩
  intro ne
  obtain ⟨⟨lo,hi⟩,f,g,h,l,_⟩ := e ne
  exact ⟨f,g,h,l,realize lo hi⟩

end SignalLaw

#print axioms SignalLaw.nonzero
#print axioms SignalLaw.distant
#print axioms SignalLaw.recover
#print axioms SignalLaw.forecast
#print axioms SignalLaw.exampleOf
#print axioms SignalLaw.realize
#print axioms SignalLaw.joint
