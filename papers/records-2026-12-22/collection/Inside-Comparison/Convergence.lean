import Factor
import Active
import Certify
noncomputable section
open Matrix Motion NormedSpace Physical Compare Evidence Fringe InsideKernel.Reconstruction
open ObserverClosure InsideCycle
open scoped Kronecker
namespace Together

set_option synthInstance.maxSize 4096
set_option maxHeartbeats 1800000

def bench (n m : ℕ) : Prop :=
  ∀ (H K I J X : Type) [Fintype H] [Fintype K] [Fintype I] [Fintype J] [Fintype X]
    [DecidableEq H] [DecidableEq K] (B : Sq H) (A : Sq K) (C : Matrix K H ℂ)
    (z : ℂ) (a b : Reuse.In n Unit I) (c d : Reuse.In m Unit J) (Y : Matrix H X ℂ),
    let F := place a b ⊗ₖ place c d
    let L := system n m B A C
    let out := exp (z • gen n m B A C) * blank K Y
    (Bᴴ = B → Aᴴ = A → Lᴴ = L) ∧
    exp (z • L) * (F ⊗ₖ blank K Y) = F ⊗ₖ out ∧
    ∀ (U : Matrix H X ℂ) (P Q : Matrix K X ℂ), out = fromRows U (fromRows P Q) →
      (n : ℂ) • P = (m : ℂ) • Q ∧
      mass P = fraction n m * (mass P + mass Q) ∧
      mass (P-Q) / 2 = darkRate n m * (mass P + mass Q)

theorem benchOK {n m : ℕ} (hn : 0 < n) (hm : 0 < m) : bench n m := by
  intro H K I J X _ _ _ _ _ _ _ B A C z a b c d Y
  dsimp only
  refine ⟨Physical.legal n m B A C, InsideRun.preserved hn hm B A C z a b c d _, ?_⟩
  intro U P Q t
  have h := Compare.silent hn hm B A C z (blank K Y) (Compare.start n m Y)
  rw [t] at h
  have p := Compare.ratio n m U P Q h
  exact ⟨p, Evidence.read hn P Q p, Fringe.rate hn hm P Q p⟩

variable {M T : Type*} [Monoid M] [StarMul M] [Monoid T] [StarMul T]
    {W : M → ℂ} {V : T → ℂ}

def stands (W : M → ℂ) (n : ℕ) : Prop :=
  0 < n ∧ W 1 = (n : ℂ) ∧ (∃ Q : QuantumWeb M n, ∀ g, (Q.act g).trace = W g) ∧
  world n ∧ localReader n Unit Unit ∧ Probe.built n

theorem extract (h : Law W) (nz : W 1 ≠ 0) : ∃ n, stands W n := by
  obtain ⟨n,Q,hn,e,tr,w,r,p,_⟩ := InsideCycle.oneBasis
    (Z := Unit) (X := Unit) (E := ℂ) h nz
  exact ⟨n,hn,e,⟨Q,tr⟩,w,r,p⟩

def mixture (n m : ℕ) : Prop :=
  ∀ (I : Type) [Fintype I] (w c x y : I → ℝ) (Y : ℝ),
    ∑ i, w i = 1 → (∀ i, 0 < w i) →
    ∑ i, w i*x i = overlap n m → ∑ i, w i*y i = Y →
    (∀ i, (c i)^2+(x i)^2+(y i)^2 ≤ 1) →
    ∑ i, w i*(c i)^2 = (bias n m)^2 → Y = 0 →
    ∑ i, w i*c i = 0 → ∀ f : ℝ → ℝ,
      ∑ i, w i * f (c i) = (f (bias n m) + f (-bias n m))/2

theorem recover {n m : ℕ} (hn : 0 < n) (hm : 0 < m) : mixture n m := by
  intro I _ w c x y Y tot pos mx my bound mc hY bal f
  rw [hY] at my
  have u : (bias n m)^2 + (overlap n m)^2 + (0:ℝ)^2 = 1 := by
    rw [Evidence.unity hn hm]; norm_num
  have two := Certify.rigidity w c x y _ _ tot pos mx my bound _ mc u
  exact Certify.allTests w c tot bal _ (fun i => (two i).2.2) f

def histories (n m : ℕ) : Prop :=
  let x := (m:ℝ)^2
  let y := (n:ℝ)^2
  Flow.calibrated x y (Flow.path x y) ∧
  (m ≠ n → ∀ (P : List Bool → ℝ), Flow.calibrated x y P →
    P = Flow.path x y ∧ ∀ w : List Bool,
      ((w.length.choose (w.count true) : ℝ) * P w =
        Peaks.mix x y w.length (w.count true) / (2*(x+y)^w.length)) ∧
      (2*Flow.post x y w - 1)^2 + Flow.radius x y (n*m) w ^ 2 = 1 ∧
      P w * Flow.radius x y (n*m) w = (overlap n m)^w.length / 2^w.length)

theorem historyLaw {n m : ℕ} (hn : 0 < n) (hm : 0 < m) : histories n m := by
  have hx : 0 < (m:ℝ)^2 := by positivity
  have hy : 0 < (n:ℝ)^2 := by positivity
  refine ⟨Flow.possible hx hy,?_⟩
  intro ne P c
  have h : (m:ℝ)^2 ≠ (n:ℝ)^2 := by
    intro e
    have a : (m:ℝ) = n := by nlinarith [show 0 < (m:ℝ) by positivity,show 0 < (n:ℝ) by positivity]
    exact ne (by exact_mod_cast a)
  refine ⟨Flow.forced hx hy h P c,fun w => ⟨Flow.counts hx hy h P c w,
    Flow.circle hx hy (by ring) w,?_⟩⟩
  rw [Flow.shrink hx hy h P c,overlap,add_comm ((m:ℝ)^2),← mul_assoc]

/-- Two exchange laws supply the sizes. The device, statistical hypotheses and
local consistency test are explicit. No statement assumes an observed peak. -/
theorem compare (h : Law W) (nz : W 1 ≠ 0) (g : Law V) (nv : V 1 ≠ 0) :
    ∃ n m, stands W n ∧ stands V m ∧ bench n m ∧ mixture n m ∧ histories n m ∧
    (let x := (m:ℝ)^2
     let y := (n:ℝ)^2
     ∀ u v, Flow.path x y (u ++ v) - Active.swap x y u v =
       2 * Flow.path x y u * Flow.path x y v * (2*Flow.post x y u-1) * (2*Flow.post x y v-1)) ∧
    (bias n m = Real.tanh (Real.log ((m:ℝ)/n)) ∧
      overlap n m = (Real.cosh (Real.log ((m:ℝ)/n)))⁻¹) ∧
    (∀ j k : ℕ, 0 < j → 0 < k →
      bias (n*j) (m*k) * (1 + bias n m * bias j k) = bias n m + bias j k) ∧
    (∀ r : ℕ, 0 < r →
      (Peaks.mix ((m:ℝ)^2) ((n:ℝ)^2) (2*r) r < Peaks.mix ((m:ℝ)^2) ((n:ℝ)^2) (2*r) (r+1) ↔
        1 < (2*(r:ℝ)+1)*(4 * darkRate n m * (1-darkRate n m)))) ∧
    (let v := overlap n m
     let P := Repair.penalty v
     (Pᵀ = P ∧ P * P = P) ∧
       ∀ d, P * diagonal (Repair.root v d) = diagonal (Repair.root v d) * Repair.loss v) ∧
    (m = n+1 →
      (∀ r : ℕ, 0 < r →
        (Peaks.mix ((n:ℝ)^2) ((m:ℝ)^2) (2*r) r < Peaks.mix ((n:ℝ)^2) ((m:ℝ)^2) (2*r) (r+1) ↔
          n*(n+1) ≤ 2*r)) ∧
      (let k : ℝ := (n:ℝ)*(n+1)
       darkRate n m = 1/(4*k+2) ∧ 1-Repair.align (overlap n m) = 1/(8*k^2+4*k+1))) := by
  obtain ⟨n,s⟩ := extract h nz
  obtain ⟨m,t⟩ := extract g nv
  have hn := s.1
  have hm := t.1
  refine ⟨n,m,s,t,benchOK hn hm,recover hn hm,historyLaw hn hm,
    Active.reversal (by positivity) (by positivity),Evidence.chart hn hm,
    fun _ _ => Evidence.product hn hm,Fringe.onset hn hm,
    ⟨Repair.projector _,Repair.conjugate _⟩,?_⟩
  intro e
  subst m
  have a := Repair.adjacent n hn
  refine ⟨?_,a.2.1,a.2.2.2⟩
  intro r hr
  push_cast
  exact Peaks.adjacent n r hn hr
end Together

#print axioms Together.benchOK
#print axioms Together.extract
#print axioms Together.recover
#print axioms Together.historyLaw
#print axioms Together.compare
