import WordClock
import ExactSpend
import ReturnPhase
import Attainment
noncomputable section
open Matrix LoopMap ClockFrame WordClock LapPrice ReadingTime FiniteBill
open InsideKernel.Reconstruction (QuantumWeb)
namespace OddsLaw

variable {M : Type*} [Monoid M] [StarMul M] {f : M → ℂ} {n : ℕ} {Q : QuantumWeb M n}
  {ι : Type*} [Fintype ι] {h R : ℕ} {X : ι → Space n} {p : Fin n → ℝ} {q : ι → ℝ} {t : ℝ}

def result (p H : Fin n → ℝ) (X : ι → Space n) (q : ι → ℝ) (h R : ℕ) (t τ : ℝ) :=
  h*R*Fintype.card ι ≤ n ∧
  price (h*R) t = price h t + price R (h*t) ∧
  price (h*R) t ≤ bill q (average p X) ∧
  (1 < R → price h t + Real.log (R:ℝ) < bill q (average p X)) ∧
  (price (h*R) t = bill q (average p X) →
    ∀ i, ∃ z : ℂ, ‖z‖ = 1 ∧ roll H τ X (h*R) i = z • X i)

theorem exactPrice {H : Fin n → ℝ} {c d τ : ℝ} (e : ∀ j, H j = d - c * Real.log (p j))
    (a : Device p X q h R (c*τ)) : result p H X q h R (c*τ) τ := by
  have u := a.read.period_pos
  have v := a.read.turns_pos
  have l := Envelope.priceOfRecords a
  refine ⟨(ReadingTime.together a).1,telescope u v a.time,l,fun r => lapBudget u r a.time l,?_⟩
  intro sat i
  obtain ⟨z,hz,cy⟩ := ReturnPhase.cycle (Nat.mul_pos u v) p X (c*τ) (ExactSpend.tight a sat) i
  exact ⟨phase (h*R) τ d * z,by rw [norm_mul,normPhase,hz,one_mul],
    by rw [scalar e,cy,smul_smul]⟩

theorem realized (pos : ∀ j, 0 < p j) (unit : ∑ j, p j = 1) :
    ∃ z, marked (trace : Mat n → ℂ) (WordClock.full n) z p := by
  let z : Mat n := diagonal (fun j => ((Real.sqrt (p j) : ℝ) : ℂ))
  have st : star z = z := by
    ext i j
    by_cases u : i = j
    · subst j
      simp [z]
    · simp [z,u,Ne.symm u]
  have nz : z * star z = diagonal (fun j => (p j : ℂ)) := by
    rw [st]
    unfold z
    rw [diagonal_mul_diagonal]
    congr 1
    funext j
    rw [← Complex.ofReal_mul,Real.mul_self_sqrt (pos j).le]
  have v : trace (z * star z) = 1 := by
    rw [nz,trace_diagonal]
    exact_mod_cast unit
  refine ⟨z,by rw [v]; exact one_ne_zero,pos,?_⟩
  change z * star z = _
  simp only [v,mul_one]
  exact nz

/-- Every positive combination is attained on a finite matrix web. -/
def attainable : Prop :=
  ∀ h R : ℕ, ∀ t : ℝ, 0 < h → 0 < R → 0 < t →
    ∃ p : Fin (h*R) → ℝ, ∃ X : Unit → Space (h*R), ∃ z,
      marked (trace : Mat (h*R) → ℂ) (WordClock.full _) z p ∧
      Device p X (fun _ => 1) h R t ∧
      bill (fun _ => 1) (average p X) = price (h*R) t

theorem attained : attainable := by
  intro h R t hh hr ht
  obtain ⟨a,e⟩ := Attainment.attains hh hr ht
  obtain ⟨z,m⟩ := realized a.pos a.unit
  exact ⟨_,_,z,m,a,e⟩

/-- The clock and the previous response theorem use the same finite space.
    A full matrix operation is not necessarily offered by the marked words. -/
def report (f : M → ℂ) (Q : QuantumWeb M n) : Prop :=
  AtlasLaw.report f Q ∧ AtlasLaw.report trace (WordClock.full n) ∧ attainable ∧
  ∀ (z : M) (p H : Fin n → ℝ), marked f Q z p →
    (∃ i j, p j < p i ∧ H i < H j) → QuietOdds.quiet p H →
    ∃ c d : ℝ, 0 < c ∧ (∀ j, H j = d - c * Real.log (p j)) ∧
    ∀ τ : ℝ, 0 < τ →
      turns (trace : Mat n → ℂ) (step H τ) ∧
      ∀ (ι : Type) [Fintype ι] (X : ι → Space n) (q : ι → ℝ) (h R : ℕ),
        (∀ i, 0 < q i) → ∑ i, q i = 1 → CyclicReads.Dial (roll H τ X) h R →
        result p H X q h R (c*τ) τ

theorem summary (s : AtlasLaw.report f Q) : report f Q := by
  refine ⟨s,AtlasLaw.summary (fun _ => rfl),attained,?_⟩
  rintro z p H m ⟨i,j,l,r⟩ w
  obtain ⟨c,d,u,e⟩ := (QuietOdds.select m.2.1 l r).mp w
  refine ⟨c,d,u,e,fun τ v => ⟨rotate H τ,?_⟩⟩
  intro ι _ X q h R pos total a
  exact exactPrice e ⟨m.2.1,normal s.1 m,pos,total,mul_pos u v,WordClock.move e a⟩

theorem one (hf : InsideKernel.Reconstruction.Law f) : ∃ n, ∃ Q : QuantumWeb M n, report f Q := by
  obtain ⟨n,Q,e⟩ := AtlasLaw.one hf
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
  obtain ⟨n,m,a,c,⟨U,t⟩,⟨V,z⟩,q⟩ := AtlasLaw.joint hf nf hg ng
  exact ⟨n,m,a,c,⟨U,summary t⟩,⟨V,summary z⟩,q⟩

end OddsLaw

#print axioms OddsLaw.exactPrice
#print axioms OddsLaw.realized
#print axioms OddsLaw.attained
#print axioms OddsLaw.summary
#print axioms OddsLaw.one
#print axioms OddsLaw.joint
