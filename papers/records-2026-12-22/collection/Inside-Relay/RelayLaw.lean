import Slice
import PairGap
noncomputable section
open InsideKernel.Reconstruction (QuantumWeb)
open scoped InnerProductSpace
open Real FiniteBill ClockFrame ReadingTime BlankCost BandEdge Immediate MustMeet Writer
open PhaseWindow RefTable OrbitRack

namespace RelayLaw
variable {M : Type*} [Monoid M] [StarMul M] {f : M → ℂ} {n : ℕ} {Q : QuantumWeb M n}

def signature (p : Fin n → ℝ) {ι : Type} [Fintype ι] (X : ι → Space n) (K : ℕ) (t : ℝ) : Prop :=
  ∀ (i : ι) (s : ℝ), ⟪X i, roll (cost p) s X 1 i⟫_ℂ =
    ∑ j : Fin K, ((1/(K:ℝ):ℝ):ℂ) * phase 1 s (Slice.level K t (average p X i) j)

def predictions (p : Fin n → ℝ) {ι : Type} [Fintype ι] (X : ι → Space n)
    (q : ι → ℝ) (h R F : ℕ) (t W : ℝ) : Prop :=
  2 * half (h*R) t ≤ W ∧
  minimum (h*R) F t W ≤ bill q (average p X) ∧
  (0 < F → LapPrice.price (h*R) t < bill q (average p X)) ∧
  (minimum (h*R) F t W = bill q (average p X) →
    Returns p X (h*R) t ∧ signature p X (h*R) t) ∧
  (Returns p X (h*R) t → t*W < 2*π → signature p X (h*R) t) ∧
  (∀ (k : 1 < h*R), h*R = 2 → ∀ (Y : Type) [Fintype Y] (y : Y) (g : ι → Y)
    (B : Ports ι Y (h*R) n), runs p X t B (latch (h:=h) (R:=R) y g) →
    ∀ i j, g j ≠ g i →
      (minimum (h*R) F t W = bill q (average p X) →
        ∀ (G : Space n → Space n) (d : ℝ), (∀ x, ‖x‖ = 1 → ‖generator p x - G x‖ ≤ d) →
        (let e := ThreePorts.entry B G ⟨1,k⟩ ⟨0,Nat.zero_lt_of_lt k⟩ (g i) y
         ‖e i‖ = ‖e j‖) → π/4 ≤ t*d) ∧
      ∀ s : ℝ,
      (minimum (h*R) F t W = bill q (average p X) →
        TwoRead.delta p X t B k (g i) i j s = Subtick.line s) ∧
      (Returns p X (h*R) t → t*W ≤ 2*π → TwoRead.matchEntry B p k y (g i) i j →
        TwoRead.delta p X t B k (g i) i j s = Subtick.line s ^ 2)) ∧
  (1 < h*R → ∀ (Y α : Type) [Fintype Y] [Fintype α] (y : Y) (g : ι → Y)
    (B : Ports ι Y (h*R) n), runs p X t B (latch (h:=h) (R:=R) y g) →
    ∀ i j, y ≠ g i → g j ≠ g i → ∀ L : α → Space n →ₗ[ℂ] Space n,
    (∀ v, generator p v = ∑ m, L m v) → (∀ m, ThreePorts.blind B (L m)) →
    minimum (h*R) F t W < bill q (average p X) ∧
    (Returns p X (h*R) t → 2*π ≤ t*W))

theorem limits {ι : Type} [Fintype ι] {X : ι → Space n} {q : ι → ℝ}
    {p : Fin n → ℝ} {h R F : ℕ} {t b W : ℝ}
    (room : Room p X q h R F t b W) : predictions p X q h R F t W := by
  refine ⟨width room,bound room,fun hF => lt_of_lt_of_le (strict _ hF _ _) (bound room),?_,?_,?_,?_⟩
  · intro equal
    have support := contact room equal
    refine ⟨?_,Slice.readings room.device support⟩
    intro i
    obtain ⟨z,_,w⟩ := ReturnPhase.cycle
      (Nat.mul_pos room.device.read.period_pos room.device.read.turns_pos) p X t support i
    exact ⟨z,w⟩
  · exact fun ret cap => Slice.readings room.device (Threshold.rigid room ret cap)
  · intro k two Y _ y g B a i j diff
    refine ⟨PairGap.distance room k two a i j diff,?_⟩
    intro s
    exact TwoRead.curves room k two a i j diff s
  · intro k Y α _ _ y g B a i j r z L u v
    exact ⟨ThreePorts.necessary room k a i j r z L u v,
      fun ret => Threshold.fullTurn room k ret a i j r z L u v⟩

/-- A fixed list of reference weights and a fixed preparation in energy
    coordinates allow every finite table. The port embedding can depend
    on the table, never on the realized input. -/
def sharp : Prop :=
  ∀ (ι Y : Type) [Fintype ι] [Nonempty ι] [Fintype Y], Y →
  ∀ h R : ℕ, ∀ t W : ℝ, 0 < h → 0 < R → 0 < t → 2*half (h*R) t ≤ W →
    ∃ (n : ℕ) (p : Fin n → ℝ) (X : ι → Space n) (b : ℝ),
      (∃ z, WordClock.marked (Matrix.trace : WordClock.Mat n → ℂ) (WordClock.full n) z p) ∧
      Room p X (fair ι) h R (waste (h*R) (Fintype.card Y)) t b W ∧
      bill (fair ι) (average p X) = minimum (h*R) (waste (h*R) (Fintype.card Y)) t W ∧
      (∀ a : ι → Fin (h*R) → Y, ∃ B : Ports ι Y (h*R) n, runs p X t B a)

theorem existsWriter : sharp := by
  intro ι Y _ _ _ y h R t W u v z c
  obtain ⟨n,p,X,b,r,a,g⟩ := Writer.solutions (ι:=ι) y u v z c
  exact ⟨n,p,X,b,OddsLaw.realized r.device.pos r.device.unit,r,a,g⟩

def report (f : M → ℂ) (Q : QuantumWeb M n) : Prop :=
  OddsLaw.report f Q ∧ sharp ∧
  ∀ (z : M) (p H : Fin n → ℝ), WordClock.marked f Q z p →
    (∃ i j, p j < p i ∧ H i < H j) → QuietOdds.quiet p H →
    ∃ c d : ℝ, 0 < c ∧ (∀ j, H j = d - c * log (p j)) ∧
      ∀ (ι : Type) [Fintype ι] (X : ι → Space n) (q : ι → ℝ)
        (h R F : ℕ) (τ b W : ℝ), 0 < τ →
        (∀ i, 0 < q i) → ∑ i, q i = 1 → CyclicReads.Dial (roll H τ X) h R →
        (h*R+F)*Fintype.card ι ≤ n → (∀ j, b ≤ cost p j ∧ cost p j ≤ b+W) →
        predictions p X q h R F (c*τ) W

theorem summary (a : OddsLaw.report f Q) : report f Q := by
  refine ⟨a,existsWriter,?_⟩
  intro z p H m gap quiet
  obtain ⟨c,d,u,e,_⟩ := a.2.2.2 z p H m gap quiet
  refine ⟨c,d,u,e,?_⟩
  intro ι _ X q h R F τ b W v pos total s size width
  exact limits (b:=b) ⟨⟨m.2.1,WordClock.normal a.1.1 m,pos,total,mul_pos u v,
    WordClock.move e s⟩,size,width⟩

theorem one (hf : InsideKernel.Reconstruction.Law f) : ∃ n, ∃ Q : QuantumWeb M n, report f Q := by
  obtain ⟨n,Q,e⟩ := OddsLaw.one hf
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
  obtain ⟨n,m,a,c,⟨U,t⟩,⟨V,z⟩,q⟩ := OddsLaw.joint hf nf hg ng
  exact ⟨n,m,a,c,⟨U,summary t⟩,⟨V,summary z⟩,q⟩

end RelayLaw

#print axioms RelayLaw.limits
#print axioms RelayLaw.existsWriter
#print axioms RelayLaw.summary
#print axioms RelayLaw.one
#print axioms RelayLaw.joint
